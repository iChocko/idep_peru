"""CLI principal del scraper.

Comandos:

* ``idep-scraper discover`` — recorre el directorio REST y persiste el catálogo.
* ``idep-scraper pull``     — descarga capas (por folder / service / layer-id).
* ``idep-scraper resume``   — re-ejecuta jobs pendientes según el ``state.sqlite``.
* ``idep-scraper export-catalog`` — convierte ``catalog.json`` a tabla Markdown.
"""

from __future__ import annotations

import logging
from pathlib import Path

import typer
from rich.console import Console

from . import ATTRIBUTION, __version__
from .catalog import catalog_to_markdown, load_catalog, save_catalog
from .client import IdepClient
from .config import ScraperConfig
from .discovery import (
    describe_service,
    discover_all,
    list_services,
    service_url,
)
from .logging_utils import setup_logging
from .models import DiscoveredService
from .pipeline import pull_layer
from .state import StateStore

app = typer.Typer(
    name="idep-scraper",
    help=(
        "Descargador masivo de capas del geovisor IDEP (IGN Perú). "
        "Proyecto cliente de código abierto. "
        "Los datos son propiedad del IGN/IDEP — ver NOTICE.md."
    ),
    rich_markup_mode="markdown",
    no_args_is_help=True,
    add_completion=False,
)

console = Console()


def _version_callback(value: bool) -> None:
    if value:
        typer.echo(f"idep-peru-scraper {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: bool = typer.Option(
        False,
        "--version",
        "-V",
        callback=_version_callback,
        is_eager=True,
        help="Muestra la versión y sale.",
    ),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Log en nivel DEBUG."),
    quiet: bool = typer.Option(False, "--quiet", "-q", help="Log sólo WARNING+."),
) -> None:
    """Parámetros globales de la CLI."""
    level = logging.INFO
    if verbose:
        level = logging.DEBUG
    elif quiet:
        level = logging.WARNING
    setup_logging(level=level)


# --------------------------------------------------------------------------
# discover
# --------------------------------------------------------------------------
@app.command("discover")
def cmd_discover(
    out: Path = typer.Option(Path("catalog.json"), "--out", "-o", help="Ruta del JSON."),
    markdown: Path | None = typer.Option(
        None, "--markdown", help="Si se indica, también escribe una tabla Markdown."
    ),
    include_map_servers: bool = typer.Option(
        False, "--include-map-servers", help="Incluye MapServer además de FeatureServer."
    ),
    no_layers: bool = typer.Option(
        False, "--no-layers", help="Saltar consulta de detalle de capas (más rápido)."
    ),
    rate: float = typer.Option(5.0, "--rate", help="Máx. req/s por host."),
) -> None:
    """Descubre todo el catálogo REST y lo guarda en JSON."""
    console.print(
        "[bold cyan]Descubriendo[/bold cyan] servicios en https://www.idep.gob.pe/geoportal"
    )
    console.print(f"[dim]{ATTRIBUTION}[/dim]")
    config = ScraperConfig(rate=rate)
    types = ("FeatureServer", "MapServer") if include_map_servers else ("FeatureServer",)
    with IdepClient(config) as client:
        catalog = discover_all(client, only_types=types, include_layers=not no_layers)
    save_catalog(out, catalog)
    if markdown is not None:
        markdown.parent.mkdir(parents=True, exist_ok=True)
        markdown.write_text(catalog_to_markdown(catalog), encoding="utf-8")
        console.print(f"[green]Markdown escrito en[/green] {markdown}")
    console.print(f"[green]Catálogo guardado en[/green] {out}")


# --------------------------------------------------------------------------
# pull
# --------------------------------------------------------------------------
@app.command("pull")
def cmd_pull(
    folder: str | None = typer.Option(
        None, "--folder", help="Carpeta REST (p.ej. DATOS_GEOESPACIALES)."
    ),
    service: str | None = typer.Option(
        None, "--service", help="Nombre corto del servicio (p.ej. PERÚ_500K)."
    ),
    layer_id: int | None = typer.Option(
        None, "--layer-id", help="Id de capa dentro del servicio. Si se omite, baja todas."
    ),
    fmt: str = typer.Option(
        "geojson,gpkg",
        "--format",
        help="Formatos coma-separados: geojson, gpkg, shp, csv, fgb.",
    ),
    out: Path = typer.Option(Path("./data"), "--out", help="Directorio raíz de salida."),
    max_workers: int = typer.Option(4, "--max-workers", help="Paralelismo por capa (reservado)."),
    rate: float = typer.Option(5.0, "--rate", help="Máx. req/s por host."),
    force: bool = typer.Option(False, "--force", help="Sobrescribe archivos existentes."),
    dry_run: bool = typer.Option(False, "--dry-run", help="No descarga nada, imprime el plan."),
    keep_raw: bool = typer.Option(
        False, "--keep-raw", help="Guarda las respuestas crudas paginadas en _raw/."
    ),
    state_path: Path = typer.Option(
        Path("./state.sqlite"), "--state", help="Archivo de estado para reanudación."
    ),
    catalog_path: Path | None = typer.Option(
        None, "--catalog", help="Enriquecer este catalog.json con los resultados."
    ),
    service_type: str = typer.Option(
        "FeatureServer", "--service-type", help="Tipo de servicio a usar."
    ),
    max_features: int | None = typer.Option(
        None,
        "--max-features",
        help="Si se indica, omite capas con más de N features (reporta skipped-too-large).",
    ),
) -> None:
    """Descarga capas según filtros. Si no se pasa ``--service`` recorre la carpeta completa."""
    console.print(f"[dim]{ATTRIBUTION}[/dim]")
    config = ScraperConfig(
        rate=rate,
        concurrency=max_workers,
        out_dir=out,
        state_path=state_path,
        max_features=max_features,
        force=force,
        dry_run=dry_run,
        keep_raw=keep_raw,
    )
    formats = [f.strip().lower() for f in fmt.split(",") if f.strip()]

    catalog = load_catalog(catalog_path) if catalog_path and catalog_path.exists() else None

    with IdepClient(config) as client, StateStore(config.state_path) as state:
        targets = list(
            _resolve_targets(client, folder=folder, service=service, service_type=service_type)
        )
        if not targets:
            console.print("[yellow]No se encontraron servicios que coincidan.[/yellow]")
            raise typer.Exit(code=1)

        for svc in targets:
            layer_ids = _resolve_layer_ids(client, svc, layer_id)
            if not layer_ids:
                console.print(f"[yellow]Sin capas para {svc.url}[/yellow]")
                continue
            for lid in layer_ids:
                try:
                    result = pull_layer(
                        client,
                        svc,
                        lid,
                        formats=formats,
                        config=config,
                        state=state,
                        catalog=catalog,
                    )
                except Exception as exc:
                    console.print(f"[red]Error[/red] descargando {svc.short_name}[{lid}]: {exc}")
                    continue
                _report_result(result)

    if catalog is not None and catalog_path is not None:
        save_catalog(catalog_path, catalog)
        console.print(f"[green]Catálogo actualizado[/green] en {catalog_path}")


# --------------------------------------------------------------------------
# resume
# --------------------------------------------------------------------------
@app.command("resume")
def cmd_resume(
    state_path: Path = typer.Option(
        Path("./state.sqlite"), "--state", help="Archivo de estado existente."
    ),
    out: Path = typer.Option(Path("./data"), "--out", help="Directorio raíz de salida."),
    rate: float = typer.Option(5.0, "--rate"),
    force: bool = typer.Option(False, "--force"),
) -> None:
    """Reintenta los jobs que quedaron en estado running/failed/pending."""
    if not state_path.exists():
        console.print(f"[red]No existe state:[/red] {state_path}")
        raise typer.Exit(code=1)
    config = ScraperConfig(rate=rate, out_dir=out, state_path=state_path, force=force)
    with IdepClient(config) as client, StateStore(state_path) as state:
        pendings = state.pending_jobs()
        if not pendings:
            console.print("[green]No hay jobs pendientes.[/green]")
            return
        console.print(f"Reanudando [bold]{len(pendings)}[/bold] jobs…")
        for row in pendings:
            svc = _reconstruct_service(client, row["folder"], row["service"])
            formats = row["formats"].split(",") if row["formats"] else ["geojson", "gpkg"]
            try:
                result = pull_layer(
                    client, svc, int(row["layer_id"]), formats=formats, config=config, state=state
                )
            except Exception as exc:
                console.print(f"[red]{svc.short_name}[{row['layer_id']}]: {exc}")
                continue
            _report_result(result)


# --------------------------------------------------------------------------
# export-catalog
# --------------------------------------------------------------------------
@app.command("export-catalog")
def cmd_export_catalog(
    inp: Path = typer.Option(Path("catalog.json"), "--in", help="Catálogo JSON de entrada."),
    out: Path = typer.Option(Path("docs/catalog.md"), "--out", help="Markdown a escribir."),
) -> None:
    """Convierte ``catalog.json`` en una tabla Markdown legible."""
    catalog = load_catalog(inp)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(catalog_to_markdown(catalog), encoding="utf-8")
    console.print(f"[green]Escrito[/green] {out}")


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------
def _resolve_targets(
    client: IdepClient,
    *,
    folder: str | None,
    service: str | None,
    service_type: str,
):
    """Yield de :class:`DiscoveredService` según filtros."""
    if folder is None:
        # Sin folder: resolvemos todas las carpetas.
        from .discovery import list_folders

        root = list_folders(client)
        folders = root.folders
    else:
        folders = [folder]

    for f in folders:
        listing = list_services(client, f)
        for svc in listing.services:
            if svc.type != service_type:
                continue
            if service is not None and svc.short_name != service:
                continue
            yield DiscoveredService(
                folder=f,
                name=svc.name,
                short_name=svc.short_name,
                type=svc.type,
                url=service_url(client, f, svc.name, svc.type),
            )


def _resolve_layer_ids(
    client: IdepClient, svc: DiscoveredService, layer_id: int | None
) -> list[int]:
    if layer_id is not None:
        return [layer_id]
    info = describe_service(client, svc.url)
    return [layer.id for layer in info.layers]


def _reconstruct_service(client: IdepClient, folder: str, service_short: str) -> DiscoveredService:
    listing = list_services(client, folder)
    for svc in listing.services:
        if svc.short_name == service_short:
            return DiscoveredService(
                folder=folder,
                name=svc.name,
                short_name=svc.short_name,
                type=svc.type,
                url=service_url(client, folder, svc.name, svc.type),
            )
    raise RuntimeError(f"No se encontró {service_short} en {folder}")


def _report_result(result) -> None:
    if result.dry_run:
        console.print(
            f"[cyan][dry-run][/cyan] {result.service.folder}/{result.service.short_name}"
            f" layer={result.layer.id} → {result.paths.root}"
        )
        return
    if result.skipped:
        console.print(
            f"[yellow]saltado[/yellow] {result.service.folder}/{result.service.short_name}"
            f" layer={result.layer.id}"
        )
        return
    console.print(
        f"[green]ok[/green] {result.service.folder}/{result.service.short_name}"
        f" layer={result.layer.id} "
        f"count={result.feature_count} via={result.pagination_strategy} → {result.paths.root}"
    )
    for warn in result.warnings or []:
        console.print(f"  [yellow]!! {warn}[/yellow]")


if __name__ == "__main__":
    app()
