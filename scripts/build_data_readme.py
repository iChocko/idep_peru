#!/usr/bin/env python3
"""Genera ``data/README.md`` con el inventario de capas descargadas.

Recorre ``data/`` leyendo cada ``metadata.json`` y combina la información
con ``catalog.json`` (descubrimiento) para marcar qué capas del geoportal
están incluidas y cuáles faltan aún.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog.json"
DATA = ROOT / "data"
OUT = DATA / "README.md"

ATTRIBUTION = (
    "© Instituto Geográfico Nacional del Perú (IGN) — "
    "Datos obtenidos vía IDEP (https://www.idep.gob.pe)"
)


def human(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.1f} {unit}" if unit != "B" else f"{n} B"
        n /= 1024
    return f"{n:.1f} GB"


def size_of(path: Path) -> str:
    return human(path.stat().st_size) if path.exists() else "—"


def load_downloads() -> dict[tuple[str, str, int], dict]:
    """Indexa los metadata.json reales."""
    index: dict[tuple[str, str, int], dict] = {}
    for meta_path in DATA.rglob("metadata.json"):
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        source = meta.get("source", {})
        folder = source.get("folder", "")
        svc = source.get("service_short_name", "")
        lid = source.get("layer_id")
        if isinstance(lid, int):
            index[(folder, svc, lid)] = {
                "meta": meta,
                "dir": meta_path.parent,
                "rel": meta_path.parent.relative_to(ROOT).as_posix(),
            }
    return index


def main() -> None:
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    downloads = load_downloads()

    lines: list[str] = []
    lines.append("# Capas descargadas del geoportal IDEP\n\n")
    lines.append(f"> **Atribución**: {ATTRIBUTION}\n\n")
    lines.append(
        "Este directorio contiene las capas geoespaciales del geoportal "
        "IDEP descargadas con `idep-scraper pull`. Los archivos "
        "`features.gpkg` y `features.geojson` se almacenan vía **Git LFS** "
        "(ejecuta `git lfs pull` tras el `git clone`).\n\n"
    )
    lines.append("## Cómo usarlas\n\n")
    lines.append(
        "```python\n"
        "# Python + GeoPandas\n"
        "import geopandas as gpd\n"
        'gdf = gpd.read_file("data/datos_geoespaciales/peru_500k/3_volcan/features.gpkg")\n'
        "```\n\n"
        "```r\n"
        "# R + sf\n"
        "library(sf)\n"
        'volcanes <- st_read("data/datos_geoespaciales/peru_500k/3_volcan/features.gpkg")\n'
        "```\n\n"
        "```bash\n"
        "# QGIS / ArcGIS Pro: arrastra el .gpkg al canvas\n"
        "```\n\n"
    )
    lines.append(
        "**Capas omitidas**: las que superan 20 000 *features* no se "
        "almacenan en el repo (para mantener el tamaño razonable). Se "
        "pueden regenerar en cualquier momento con:\n\n"
        "```bash\n"
        'uv run idep-scraper pull --folder <F> --service <S> --layer-id <L>\n'
        "```\n\n"
    )

    included = 0
    missing = 0
    total_features = 0
    size_total = 0

    for folder in catalog.get("folders", []):
        services = folder.get("services", [])
        if not services:
            continue
        lines.append(f"## 📁 {folder['name']}\n\n")
        for svc in services:
            layers = svc.get("layers", [])
            if not layers:
                continue
            short = svc.get("short_name", svc.get("name", ""))
            # Contamos incluidas para decidir si vale la pena la sección
            n_incl = sum(
                1 for lay in layers
                if (folder["name"], short, lay.get("id")) in downloads
            )
            if n_incl == 0:
                # Nada descargado en este servicio; lo omitimos del README
                # para no llenar de "—" el archivo.
                missing += len(layers)
                continue
            lines.append(f"### {short}\n\n")
            lines.append(
                "| ID | Nombre | Geometría | Features | GPKG | GeoJSON |\n"
                "|---:|--------|-----------|---------:|------|---------|\n"
            )
            for lay in layers:
                lid = lay.get("id")
                name = lay.get("name", "")
                geom = lay.get("geometry_type") or "-"
                key = (folder["name"], short, lid)
                entry = downloads.get(key)
                if entry is None:
                    missing += 1
                    lines.append(
                        f"| {lid} | {name} | {geom} | — | _no incluida_ | _no incluida_ |\n"
                    )
                    continue
                included += 1
                meta = entry["meta"]
                fc = meta.get("output", {}).get("feature_count", 0)
                if isinstance(fc, int) and fc > 0:
                    total_features += fc
                rel = entry["rel"]
                gpkg = ROOT / rel / "features.gpkg"
                gj = ROOT / rel / "features.geojson"
                if gpkg.exists():
                    size_total += gpkg.stat().st_size
                if gj.exists():
                    size_total += gj.stat().st_size
                gpkg_link = (
                    f"[`{size_of(gpkg)}`]({rel}/features.gpkg)" if gpkg.exists() else "—"
                )
                gj_link = (
                    f"[`{size_of(gj)}`]({rel}/features.geojson)" if gj.exists() else "—"
                )
                lines.append(
                    f"| {lid} | {name} | {geom} | {fc:,} | {gpkg_link} | {gj_link} |\n"
                )
            lines.append("\n")

    summary = (
        f"## Resumen\n\n"
        f"- **Capas incluidas**: {included}\n"
        f"- **Capas no incluidas (demasiado grandes o errores)**: {missing}\n"
        f"- **Total de features**: {total_features:,}\n"
        f"- **Tamaño acumulado**: {human(size_total)}\n\n"
    )
    lines.insert(3, summary)

    OUT.write_text("".join(lines), encoding="utf-8")
    print(f"Escrito: {OUT} ({included} capas incluidas, {missing} faltantes)")


if __name__ == "__main__":
    main()
