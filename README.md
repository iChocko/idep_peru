# idep-peru-scraper

[![CI](https://github.com/iChocko/idep_peru/actions/workflows/ci.yml/badge.svg)](https://github.com/iChocko/idep_peru/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue.svg)](https://www.python.org/)

Descargador masivo, organizado y estructurado de **todas las capas
geoespaciales** publicadas por el geovisor **IDEP** del Instituto Geográfico
Nacional del Perú (IGN). `idep-peru-scraper` recorre el directorio REST del
geoportal, enumera `FeatureServer`s y guarda las capas en **GeoJSON**,
**GeoPackage** y **Shapefile** (y opcionalmente CSV y FlatGeobuf), conservando
el CRS original y un `metadata.json` de auditoría por cada capa.

> **Este repositorio ya incluye las capas descargadas** en [`data/`](data/),
> listas para consumir en QGIS, ArcGIS Pro, R (sf), GeoPandas, Leaflet,
> MapLibre, o cualquier software compatible. Ver [`data/`](data/) y
> [`docs/catalog.md`](docs/catalog.md) para el inventario completo.

> **Proyecto personal de código abierto, sin afiliación con el IGN ni con
> el IDEP.** El código es MIT; los datos pertenecen al **IGN** y se
> redistribuyen aquí con atribución (ver [`NOTICE.md`](NOTICE.md)).

## Créditos y fuente oficial

> Los datos son propiedad del **Instituto Geográfico Nacional del Perú (IGN)**
> y se distribuyen a través de la **Infraestructura de Datos Espaciales del
> Perú (IDEP)**. Este repositorio es solo una herramienta cliente para
> consumir sus APIs públicas.

Enlaces oficiales:

- IDEP — <https://www.idep.gob.pe/>
- Geovisor Gobierno Nacional — <https://www.idep.gob.pe/geovisor/GobiernoNacional/>
- Directorio de servicios REST — <https://www.idep.gob.pe/geoportal/rest/services>
- IGN — <https://www.ign.gob.pe/>

## Instalación

### Con [`uv`](https://docs.astral.sh/uv/) (recomendado)

```bash
git clone https://github.com/iChocko/idep_peru.git
cd idep_peru
uv sync --extra dev
```

### Con `pip`

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Uso rápido

```bash
# 1) Descubrir el catálogo completo
uv run idep-scraper discover --out catalog.json

# 2) Descargar una capa específica en GeoJSON y GeoPackage
uv run idep-scraper pull \
    --folder DATOS_GEOESPACIALES \
    --service "PERÚ_500K" \
    --layer-id 3 \
    --format geojson,gpkg \
    --out ./data

# 3) Ver primero el plan sin bajar nada
uv run idep-scraper pull --folder DATOS_GEOESPACIALES --dry-run
```

Más ejemplos y todos los *flags* disponibles en [`docs/USAGE.md`](docs/USAGE.md).

## Estructura de salida

Los datos se guardan bajo [`data/`](data/) con esta jerarquía:

```
data/
└── <folder>/
    └── <service_name>/
        └── <layer_id>_<slug_layer_name>/
            ├── features.geojson      # siempre
            ├── features.gpkg         # recomendado para QGIS / ArcGIS
            ├── features.shp + .dbf + .shx + .prj   # compatibilidad universal
            ├── features.csv          # si --format incluye csv
            ├── features.fgb          # si --format incluye fgb (FlatGeobuf)
            ├── metadata.json         # atribución, campos, extent, fuente
            └── _raw/                 # opcional con --keep-raw (no versionado)
```

`slug_layer_name` es snake_case ASCII. La ruta original (con tildes) se
preserva en `metadata.json` bajo el campo `source_url`.

### Consumir los datos

| Software         | Cómo abrirlos                                                    |
| ---------------- | ---------------------------------------------------------------- |
| **QGIS**         | Arrastra el `.gpkg` o `.shp` al canvas.                          |
| **ArcGIS Pro**   | *Add Data* → navega hasta `.gpkg` (elige capa) o `.shp`.          |
| **GeoPandas**    | `gpd.read_file("data/.../features.gpkg")`                         |
| **R / sf**       | `sf::st_read("data/.../features.gpkg")`                           |
| **Leaflet / MapLibre** | Sirve el `.geojson` como estático o cárgalo con `fetch`.     |
| **DuckDB** + spatial | `SELECT * FROM ST_Read('data/.../features.gpkg')`             |
| **FlatGeobuf** (web) | `flatgeobuf.deserialize(url)` — streaming por tile.            |

## Inventario disponible

El catálogo completo de capas descargadas (con rutas, tipos de geometría,
número de features y URL de origen) está en
[`docs/catalog.md`](docs/catalog.md) y en [`catalog.json`](catalog.json).

Carpetas incluidas:

- `DATOS_GEOESPACIALES` — cartografía base del Perú a distintas escalas
  (PERÚ_500K, PERU_100K, PERU_1k, límites, centros poblados…).
- `INSTITUCIONALES` — capas de ANA, OEFA, SERNANP, MTC, INGEMMET,
  INDECI, MINEM, IDER_AMAZONICOS y otras dependencias.
- `PROYECTOS_ESPECIALES` — expediciones antárticas, Landsat, datos de
  drones.
- `SERVICIOS_IGN` — servicios compartidos del IGN.

## Limitaciones conocidas

- `maxRecordCount` de cada FeatureServer es típicamente **1000**. Se pagina
  automáticamente por `resultOffset` y, si se detecta `exceededTransferLimit`
  persistente o volumen mayor a 50 k *features*, por rangos de `OBJECTID`.
- **WFS está deshabilitado** en el geoportal (responde 400). Sólo se
  implementa descubrimiento informativo de los WMS.
- Algunos nombres de servicios contienen **tildes** (`PERÚ_500K`, `LÍMITES`,
  `MI_PERÚ1K`): la herramienta hace URL-encode automático, pero si los
  escribes en la CLI, recuerda entrecomillarlos.
- Los **GPServers asincrónicos** (`ExtractPERU100K`, `ExtractDEMPERU12Task`)
  no están implementados por defecto en v0.1.0.
- Exportación a **Shapefile** usa el driver de `pyogrio` (GDAL embebido,
  sin dependencia externa). El Shapefile trunca nombres de campo a 10
  caracteres y no soporta tipos complejos (usa GPKG si necesitas fidelidad).
- La herramienta respeta un máximo de **5 req/s por host**. No incluye ni
  incluirá técnicas de *bypass* de *rate limits*.

## Licencia

El **código** de este repositorio se publica bajo la licencia [MIT](LICENSE).

Los **datos** descargados con esta herramienta son propiedad del IGN/IDEP
y **no se redistribuyen** desde este repositorio. Revisa los términos de
uso en <https://www.idep.gob.pe/> antes de redistribuirlos.

Detalles completos en [`NOTICE.md`](NOTICE.md).

## Roadmap

- [ ] Soporte al **GPServer** `ExtractPERU100K/ExtractDataTask` (jobs
      asincrónicos con *polling*).
- [ ] Soporte al **GPServer** `ExtractDEMPERU12Task` para MDT por AOI.
- [ ] Export a **GeoParquet** con `geoarrow` para datasets grandes.
- [ ] Publicación en **PyPI** (`pip install idep-peru-scraper`).
- [ ] Modo `watch` que detecte capas nuevas o cambios de esquema.
- [ ] Conector opcional a **STAC** para catalogar imágenes satelitales del
      folder `IMAGENES`.

## Contribuir

Ver [CONTRIBUTING.md](CONTRIBUTING.md) y el
[Código de Conducta](CODE_OF_CONDUCT.md).
