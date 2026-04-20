# Arquitectura de `idep-peru-scraper`

El scraper se organiza como una *pipeline* lineal con componentes intercambiables:

```
                 +----------------+     +------------------+     +------------------+
                 |                |     |                  |     |                  |
/rest/services  →|   Discovery    | →   |     Planner      | →   |    Fetcher       |
(HTTP JSON)      | (folders,      |     | (filtros CLI,    |     | (paginación      |
                 |  services,     |     |  resolución de   |     |  offset u OID)   |
                 |  layers)       |     |  rutas, slugify) |     |                  |
                 +----------------+     +------------------+     +---------+--------+
                                                                            |
                                                                            v
                  +--------------+     +---------------+     +------------+---------+
                  |   Catalog    | ←   |  Metadata     | ←   |  Exporters          |
                  | (catalog.json|     |  (metadata.   |     |  (GeoJSON,          |
                  |  + .md)      |     |   json/ capa) |     |   GeoPackage,       |
                  +------+-------+     +---------------+     |   Shapefile opt.)   |
                         |                                    +----------+----------+
                         v                                               |
                                                                         v
                  +--------------+                                +------+--------+
                  |  State store | ←———————————————————————————— |  Disk (./data)|
                  | (SQLite, wal)|     upsert / mark_done           |               |
                  +--------------+                                  +---------------+
```

## Responsabilidades por módulo

| Módulo                        | Responsabilidad                                                   |
| ----------------------------- | ------------------------------------------------------------------ |
| `idep_scraper.client`         | `httpx.Client`, reintentos, *rate limit* (token bucket).           |
| `idep_scraper.config`         | Configuración resuelta desde entorno y *flags*.                    |
| `idep_scraper.discovery`      | `list_folders`, `list_services`, `describe_service`, `discover_all`. |
| `idep_scraper.pagination`     | `iter_features_offset`, `iter_features_by_oid_range`, selección auto. |
| `idep_scraper.exporters.*`    | GeoJSON (stream), GeoPackage (GeoPandas+pyogrio), Shapefile (ogr2ogr). |
| `idep_scraper.metadata`       | Slugify, `LayerPaths`, `build_metadata`, `write_metadata`.         |
| `idep_scraper.catalog`        | Persistencia del catálogo y *render* Markdown.                     |
| `idep_scraper.state`          | SQLite con tabla `jobs` para reanudación idempotente.              |
| `idep_scraper.pipeline`       | Orquesta el flujo `describe → fetch → export → metadata → state`.  |
| `idep_scraper.cli`            | Interfaz Typer (`discover`, `pull`, `resume`, `export-catalog`).   |

## Principios de diseño

- **Respetuoso con el servidor**: *token bucket* global por cliente con tope
  configurable (default 5 req/s). `tenacity` para *backoff* exponencial
  con *jitter* en errores 5xx, 429, 408, 425.
- **Sin estado global**: cada módulo expone funciones puras o clases
  instanciables, facilitando tests.
- **Reanudable**: una corrida interrumpida se retoma porque los artefactos
  finales se escriben atómicamente (``features.geojson.partial → .geojson``)
  y el `state.sqlite` registra ``done`` sólo al terminar cada capa.
- **Inspeccionable**: con `--keep-raw` las respuestas paginadas crudas se
  guardan en `_raw/` por capa para auditoría.
- **Independiente del CRS de salida**: default EPSG:4326 (WGS84), pero
  configurable con `IDEP_OUT_SR` o variantes por servicio.

## Flujo típico de `pull --folder F --service S --layer-id L`

1. **Discovery puntual**: `list_services(F)` → `service_url(F, S, FeatureServer)`.
2. **`describe_layer`**: para obtener `LayerDetail` (campos, extent, OID).
3. **`choose_strategy_and_iterate`**:
   - Si `count_features` < `OID_RANGE_FALLBACK_THRESHOLD` → `iter_features_offset`.
   - Si no → `get_object_ids` + `iter_features_by_oid_range`.
4. **Streaming a GeoJSON** (`features.geojson.partial`), rename atómico.
5. **GPKG** (si se pidió) vía `geopandas.read_file` + `to_file(driver="GPKG")`.
6. **Shapefile** (si se pidió y `ogr2ogr` está en `PATH`).
7. **`metadata.json`** con atribución IGN/IDEP + campos, extent, estrategia.
8. **`catalog.json`** enriquecido con `download` (si se pasó `--catalog`).
9. **`state.sqlite`** → `mark_done`.
