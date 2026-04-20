"""Catálogo global ``catalog.json`` + render a Markdown.

Incluye:

* :func:`save_catalog` — persiste el dict producido por
  :func:`idep_scraper.discovery.discover_all`.
* :func:`catalog_to_markdown` — convierte el catálogo en una tabla legible
  para ``docs/catalog.md``.
* :func:`update_catalog_with_download` — enriquece un catálogo existente con
  los archivos de una descarga puntual (rutas de ``features.*``, nº de
  features, estrategia usada…).
"""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from . import ATTRIBUTION, __version__
from .logging_utils import get_logger

logger = get_logger(__name__)


def save_catalog(path: Path, catalog: dict[str, Any]) -> None:
    """Guarda el catálogo (``discovered`` o enriquecido) a disco."""
    path.parent.mkdir(parents=True, exist_ok=True)
    envelope: dict[str, Any] = {
        "schema_version": "1.0",
        "generator": {"name": "idep-peru-scraper", "version": __version__},
        "attribution": ATTRIBUTION,
        "generated_at": datetime.now(UTC).isoformat(),
        **catalog,
    }
    path.write_text(json.dumps(envelope, ensure_ascii=False, indent=2), encoding="utf-8")
    logger.info("Catálogo escrito en %s", path)


def load_catalog(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def catalog_to_markdown(catalog: dict[str, Any]) -> str:
    """Convierte el catálogo a una tabla Markdown por carpeta."""
    lines: list[str] = []
    lines.append("# Catálogo IDEP — servicios detectados\n")
    lines.append(f"> **Atribución**: {ATTRIBUTION}\n")
    lines.append(f"> Generado: `{catalog.get('generated_at', '')}`\n")
    lines.append(f"> Base REST: <{catalog.get('rest_url', '')}>\n")

    for folder in catalog.get("folders", []):
        lines.append(f"\n## {folder['name']}\n")
        services = folder.get("services", [])
        if not services:
            lines.append("_Sin servicios indexados._\n")
            continue
        lines.append(
            "| # | Servicio | Tipo | # capas | URL |\n|---|----------|------|---------|-----|\n"
        )
        for i, svc in enumerate(services, 1):
            n_layers = len(svc.get("layers", []))
            url = svc.get("url", "")
            short = svc.get("short_name") or svc.get("name", "")
            lines.append(f"| {i} | `{short}` | {svc.get('type', '')} | {n_layers} | <{url}> |\n")
        # Capas anidadas (colapsadas por servicio)
        for svc in services:
            layers = svc.get("layers", [])
            if not layers:
                continue
            lines.append(f"\n### Capas de `{svc.get('short_name') or svc.get('name')}`\n")
            lines.append("| id | Nombre | Geometría | URL |\n|---:|--------|-----------|-----|\n")
            for layer in layers:
                lines.append(
                    f"| {layer.get('id')} | {layer.get('name')} | "
                    f"{layer.get('geometry_type') or '-'} | <{layer.get('url')}> |\n"
                )

    return "".join(lines)


def update_catalog_with_download(
    catalog: dict[str, Any],
    *,
    folder: str,
    service_short: str,
    layer_id: int,
    feature_count: int,
    pagination_strategy: str,
    formats: list[str],
    root_dir: Path,
) -> dict[str, Any]:
    """Anota en el catálogo que una capa ya fue descargada."""
    for folder_entry in catalog.get("folders", []):
        if folder_entry["name"] != folder:
            continue
        for svc in folder_entry.get("services", []):
            if (svc.get("short_name") or svc.get("name")) != service_short:
                continue
            for layer in svc.get("layers", []):
                if layer.get("id") != layer_id:
                    continue
                layer["download"] = {
                    "feature_count": feature_count,
                    "pagination_strategy": pagination_strategy,
                    "formats": formats,
                    "root_dir": str(root_dir),
                    "downloaded_at": datetime.now(UTC).isoformat(),
                }
                return catalog
    # Si no estaba indexada, agregamos una entrada liviana para no perder el registro.
    downloads = catalog.setdefault("downloads_without_catalog_entry", [])
    downloads.append(
        {
            "folder": folder,
            "service_short": service_short,
            "layer_id": layer_id,
            "feature_count": feature_count,
            "pagination_strategy": pagination_strategy,
            "formats": formats,
            "root_dir": str(root_dir),
            "downloaded_at": datetime.now(UTC).isoformat(),
        }
    )
    return catalog
