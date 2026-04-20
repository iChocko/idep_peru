#!/usr/bin/env bash
# Post-procesa el directorio data/ después de una descarga masiva:
# - Regenera catalog.json con los downloads registrados.
# - Genera docs/catalog.md (inventario plano).
# - Genera data/README.md (inventario por carpeta, estado, archivos).
# - Reporta tamaño y distribución.

set -euo pipefail
cd "$(dirname "$0")/.."

echo ">> Regenerando docs/catalog.md desde catalog.json…"
uv run idep-scraper export-catalog --in catalog.json --out docs/catalog.md

echo ">> Generando data/README.md…"
uv run python scripts/build_data_readme.py

echo ""
echo ">> Estadísticas:"
TOTAL_LAYERS=$(find data -name features.geojson 2>/dev/null | wc -l | tr -d ' ')
GPKG_COUNT=$(find data -name features.gpkg 2>/dev/null | wc -l | tr -d ' ')
TOTAL_SIZE=$(du -sh data | awk '{print $1}')
echo "  capas con GeoJSON: $TOTAL_LAYERS"
echo "  capas con GPKG:    $GPKG_COUNT"
echo "  tamaño total:      $TOTAL_SIZE"
echo ""
echo ">> Top 10 capas más grandes:"
find data -name features.gpkg -exec du -m {} \; | sort -rn | head -10 | awk '{printf "  %5d MB  %s\n", $1, $2}'
