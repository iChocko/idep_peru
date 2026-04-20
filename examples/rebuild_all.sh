#!/usr/bin/env bash
# Regenera TODAS las capas descargando desde el geoportal IDEP.
# Útil cuando se añaden nuevas capas al portal, o cuando quieres
# rehacer el snapshot local desde cero.
#
# Los datos son © Instituto Geográfico Nacional del Perú (IGN),
# distribuidos vía IDEP (https://www.idep.gob.pe/).

set -euo pipefail

OUT="${1:-./data}"
FORMATS="${2:-geojson,gpkg}"
RATE="${3:-5}"

echo ">> Limpiando $OUT y state.sqlite…"
rm -rf "$OUT" state.sqlite
mkdir -p "$OUT"

echo ">> Descubriendo catálogo…"
uv run idep-scraper discover --out catalog.json --markdown docs/catalog.md --rate "$RATE"

echo ">> Descargando TODAS las capas (formatos: $FORMATS)…"
uv run idep-scraper pull \
    --format "$FORMATS" \
    --rate "$RATE" \
    --out "$OUT" \
    --catalog catalog.json \
    --state state.sqlite

echo ">> Resumen:"
find "$OUT" -name features.geojson | wc -l | xargs echo "  capas descargadas:"
du -sh "$OUT" | awk '{print "  tamaño total: " $1}'
