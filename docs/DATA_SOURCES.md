# Fuentes de datos

> **Atribución obligatoria**: *© Instituto Geográfico Nacional del Perú — IGN.*
> Datos obtenidos vía la Infraestructura de Datos Espaciales del Perú
> (<https://www.idep.gob.pe/>).

La lista de abajo refleja el estado observado del geoportal al momento de
redactar esta documentación. El catálogo exacto (capas, URLs, extents)
debe obtenerse con `idep-scraper discover`, que consulta el API REST en
tiempo real.

## Directorio raíz

- API REST: <https://www.idep.gob.pe/geoportal/rest/services>
- Geovisor: <https://www.idep.gob.pe/geovisor/GobiernoNacional/>
- Portal: <https://www.idep.gob.pe/>
- IGN: <https://www.ign.gob.pe/>

## Carpetas documentadas

| Carpeta                 | URL                                                                                   | Tipo principal        | Observaciones                                                      |
| ----------------------- | ------------------------------------------------------------------------------------- | --------------------- | ------------------------------------------------------------------ |
| `DATOS_GEOESPACIALES`   | <https://www.idep.gob.pe/geoportal/rest/services/DATOS_GEOESPACIALES>                 | FeatureServer + MapServer + GPServer | Incluye `PERÚ_500K`, `PERÚ_100K`, `ExtractPERU100K`, `ExtractDEMPERU12Task`. |
| `IMAGENES`              | <https://www.idep.gob.pe/geoportal/rest/services/IMAGENES>                            | ImageServer / MapServer | Mosaicos raster.                                                   |
| `INSTITUCIONALES`       | <https://www.idep.gob.pe/geoportal/rest/services/INSTITUCIONALES>                     | FeatureServer         | Capas institucionales del IGN.                                     |
| `MAPA_BASE`             | <https://www.idep.gob.pe/geoportal/rest/services/MAPA_BASE>                           | MapServer             | Mapas base cartográficos (no FeatureServer).                       |
| `PROYECTOS_ESPECIALES`  | <https://www.idep.gob.pe/geoportal/rest/services/PROYECTOS_ESPECIALES>                | FeatureServer         | Proyectos temáticos.                                               |
| `SERVICIOS_IGN`         | <https://www.idep.gob.pe/geoportal/rest/services/SERVICIOS_IGN>                       | FeatureServer + MapServer | Servicios compartidos del IGN.                                     |
| `Utilities`             | <https://www.idep.gob.pe/geoportal/rest/services/Utilities>                           | GeometryServer / GPServer | Servicios de apoyo (no se descargan).                              |

## Servicios verificados al momento de escribir

### `DATOS_GEOESPACIALES/PERÚ_500K` (FeatureServer)

- URL:
  <https://www.idep.gob.pe/geoportal/rest/services/DATOS_GEOESPACIALES/PER%C3%9A_500K/FeatureServer>
- `maxRecordCount`: 1000
- `supportsPagination`: true
- `supportedExportFormats`: sqlite, filegdb, shapefile, csv, geojson
- `spatialReference`: EPSG 4326
- Capas típicas: capitales provinciales, localidades, lagunas, volcanes,
  hidrografía, red vial, entre otras.

### `DATOS_GEOESPACIALES/ExtractPERU100K` (GPServer)

- Endpoint asincrónico que acepta un AOI (polígono) y devuelve un ZIP.
- **No soportado en v0.1.0.** Roadmap: integrar `ExtractDataTask` con
  *polling* de job hasta estado `esriJobSucceeded`.

### `DATOS_GEOESPACIALES/ExtractDEMPERU12Task` (GPServer)

- Extracción de modelo digital de elevaciones por AOI.
- **No soportado en v0.1.0.**

## Servicios WMS

Los `MapServer` exponen WMS 1.3.0 en:

```
https://www.idep.gob.pe/geoportal/services/<folder>/<service>/MapServer/WMSServer?service=WMS&request=GetCapabilities
```

El **WFS** fue probado y responde 400 (deshabilitado). Por eso la
herramienta se apoya en el API REST (FeatureServer) para vector.

## Actualización del catálogo

El listado anterior es meramente indicativo. Para obtener la versión
autoritativa del catálogo:

```bash
uv run idep-scraper discover --out catalog.json --markdown docs/catalog.md
```

El Markdown generado en `docs/catalog.md` lleva la tabla completa con
todas las capas indexadas en tiempo real.
