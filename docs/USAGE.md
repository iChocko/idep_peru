# Guía de uso

Todos los ejemplos asumen que instalaste el proyecto con `uv sync --extra dev`
o `pip install -e ".[dev]"`. Reemplaza `uv run` por nada si ya tienes el
`.venv` activado.

> **Aviso**: los datos descargados son propiedad del IGN/IDEP.
> Ver [`NOTICE.md`](../NOTICE.md).

## 1. Descubrimiento del catálogo

```bash
# Inventario completo (carpetas, FeatureServer y sus capas)
uv run idep-scraper discover --out catalog.json

# Incluir también MapServer (sólo informativo, no se descargan tiles)
uv run idep-scraper discover --include-map-servers --out catalog.json

# Sin consultar detalle de capas (mucho más rápido)
uv run idep-scraper discover --no-layers --out catalog.json

# Generar además una tabla Markdown legible
uv run idep-scraper discover --out catalog.json --markdown docs/catalog.md
```

## 2. Descargar una capa específica

```bash
uv run idep-scraper pull \
    --folder DATOS_GEOESPACIALES \
    --service "PERÚ_500K" \
    --layer-id 3 \
    --format geojson,gpkg \
    --out ./data
```

Esto escribe en
`./data/datos_geoespaciales/peru_500k/3_volcan/`:

- `features.geojson`
- `features.gpkg`
- `metadata.json`

> **Tip — tildes**: recuerda entrecomillar `"PERÚ_500K"`. La herramienta
> hace URL-encode internamente.

## 3. Descargar todas las capas de un servicio

Omite `--layer-id`:

```bash
uv run idep-scraper pull \
    --folder DATOS_GEOESPACIALES \
    --service "PERÚ_500K" \
    --format geojson,gpkg \
    --out ./data
```

## 4. Descargar toda una carpeta

Omite `--service`:

```bash
uv run idep-scraper pull --folder DATOS_GEOESPACIALES --out ./data
```

## 5. Plan de descarga sin ejecutar (`--dry-run`)

```bash
uv run idep-scraper pull --folder DATOS_GEOESPACIALES --dry-run
```

Emite:

```
[dry-run] DATOS_GEOESPACIALES/PERÚ_500K layer=3 → ./data/datos_geoespaciales/peru_500k/3_volcan
```

## 6. Incluir Shapefile y guardar respuestas crudas

```bash
uv run idep-scraper pull \
    --folder DATOS_GEOESPACIALES --service "PERÚ_500K" --layer-id 3 \
    --format geojson,gpkg,shp \
    --keep-raw
```

Si `ogr2ogr` no está en `PATH`, Shapefile se omite con un *warning*; el
resto continúa.

## 7. Reanudar una corrida interrumpida

El `state.sqlite` se escribe automáticamente. Al volver a lanzar el mismo
comando, las capas ya terminadas se saltan:

```bash
# Reintenta todo lo que quedó pending/running/failed
uv run idep-scraper resume --state ./state.sqlite --out ./data
```

Para forzar la redescarga de una capa concreta:

```bash
uv run idep-scraper pull --folder ... --service ... --layer-id 3 --force
```

## 8. Exportar un catálogo Markdown desde un `catalog.json`

```bash
uv run idep-scraper export-catalog --in catalog.json --out docs/catalog.md
```

## 9. Variables de entorno

| Variable           | Significado                                        | Default                             |
| ------------------ | -------------------------------------------------- | ----------------------------------- |
| `IDEP_BASE_URL`    | URL raíz del geoportal ArcGIS.                     | `https://www.idep.gob.pe/geoportal` |
| `IDEP_RATE`        | Máx. req/s por host (token bucket).                | `5.0`                               |
| `IDEP_CONCURRENCY` | Nº de *workers* (reservado para paralelismo).      | `4`                                 |
| `IDEP_TIMEOUT`     | Timeout HTTP por request (segundos).               | `60.0`                              |
| `IDEP_PAGE_SIZE`   | `resultRecordCount` por página.                    | `1000`                              |
| `IDEP_OUT_SR`      | SR de salida por default (`outSR`).                | `4326`                              |
| `IDEP_OUT_DIR`     | Directorio raíz de salida.                         | `./data`                            |
| `IDEP_STATE_PATH`  | Ruta del SQLite de estado.                         | `./state.sqlite`                    |
| `IDEP_USER_AGENT`  | User-Agent enviado al servidor.                    | `idep-peru-scraper/<versión>`       |
| `HTTPS_PROXY` /`HTTP_PROXY` | Proxy HTTP/HTTPS (respetados por httpx). | —                                   |

## 10. Uso como librería

```python
from idep_scraper.client import IdepClient
from idep_scraper.config import ScraperConfig
from idep_scraper.discovery import discover_all

with IdepClient(ScraperConfig()) as client:
    catalog = discover_all(client, include_layers=False)
print(catalog["folders"][0]["name"])
```

## 11. Buenas prácticas

- Empieza con `--dry-run` para validar filtros sobre nombres con tildes.
- Guarda el `catalog.json` con `--catalog` en tus descargas masivas: así
  obtienes un inventario enriquecido en la misma corrida.
- Si vas a descargar muchas capas, ejecuta `discover` una sola vez y
  apóyate en `state.sqlite` para reanudar.
