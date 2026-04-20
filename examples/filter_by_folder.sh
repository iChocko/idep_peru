#!/usr/bin/env bash
# Ejemplo de descarga filtrada por carpeta, con plan (dry-run) previo.
#
# Los datos son © Instituto Geográfico Nacional del Perú (IGN),
# distribuidos vía IDEP (https://www.idep.gob.pe/).

set -euo pipefail

FOLDER="${1:-DATOS_GEOESPACIALES}"
OUT="${2:-./data}"

echo ">> Plan de descarga (no toca la red):"
uv run idep-scraper pull --folder "$FOLDER" --out "$OUT" --dry-run

echo ""
read -r -p "¿Ejecutar la descarga real? [y/N] " response
case "$response" in
  [yY][eE][sS]|[yY])
    uv run idep-scraper pull \
        --folder "$FOLDER" \
        --format geojson,gpkg \
        --out "$OUT" \
        --rate 3 \
        --state ./state.sqlite
    ;;
  *)
    echo "Cancelado."
    ;;
esac
