#!/usr/bin/env python3
"""Genera ``data/README.md`` con el inventario de capas descargadas.

Lee el ``catalog.json`` y enumera por carpeta/servicio las capas y sus
archivos disponibles, marcando las omitidas por ``--max-features``.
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


def human_size(path: Path) -> str:
    if not path.exists():
        return "—"
    size = path.stat().st_size
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024 or unit == "GB":
            return f"{size:.1f} {unit}" if unit != "B" else f"{size} B"
        size /= 1024
    return f"{size:.1f} GB"


def main() -> None:
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    lines: list[str] = []
    lines.append("# Capas descargadas\n")
    lines.append(f"> **Atribución**: {ATTRIBUTION}\n\n")
    lines.append(
        "Este directorio contiene las capas geoespaciales del geoportal "
        "IDEP, descargadas con `idep-scraper pull`. Los archivos "
        "`features.gpkg` y `features.geojson` se almacenan vía **Git LFS** "
        "(requiere `git lfs pull` tras el `git clone`).\n\n"
    )
    lines.append(
        "Capas con más de **20 000 features** no se incluyen en el repo "
        "para mantener su tamaño razonable. Están marcadas como *omitida* "
        "y se pueden regenerar con:\n\n"
        "```bash\n"
        'uv run idep-scraper pull --folder <F> --service <S> --layer-id <L>\n'
        "```\n\n"
    )

    total_layers = 0
    total_included = 0
    total_skipped = 0
    total_features = 0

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
            lines.append(f"### {short}\n\n")
            lines.append(
                "| ID | Nombre | Geometría | Features | Estado | Archivos |\n"
                "|---:|--------|-----------|---------:|--------|----------|\n"
            )
            for layer in layers:
                total_layers += 1
                lid = layer.get("id")
                name = layer.get("name", "")
                geom = layer.get("geometry_type") or "-"
                download = layer.get("download") or {}
                count = download.get("feature_count", "—")
                strat = download.get("pagination_strategy", "")
                root_dir = download.get("root_dir")
                status = "—"
                files = "—"
                if download:
                    if "skipped-too-large" in str(strat):
                        status = "⚠️ omitida (muy grande)"
                        total_skipped += 1
                    else:
                        status = "✅ incluida"
                        total_included += 1
                        if isinstance(count, int):
                            total_features += count
                        if root_dir:
                            rel = Path(root_dir).resolve().relative_to(ROOT.resolve())
                            formats = download.get("formats", [])
                            pretty = [
                                f"[`{f}`]({rel.as_posix()}/features.{f if f != 'shp' else 'shp'})"
                                for f in formats
                            ]
                            files = " · ".join(pretty)
                lines.append(
                    f"| {lid} | {name} | {geom} | {count} | {status} | {files} |\n"
                )
            lines.append("\n")

    # Header resumen al inicio
    summary = (
        f"\n**Resumen**: {total_included} capas incluidas · "
        f"{total_skipped} omitidas por tamaño · "
        f"{total_layers} total · "
        f"{total_features:,} features descargadas.\n\n"
    )
    lines.insert(3, summary)

    OUT.write_text("".join(lines), encoding="utf-8")
    print(f"Escrito: {OUT}")


if __name__ == "__main__":
    main()
