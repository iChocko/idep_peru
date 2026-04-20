# Changelog

Todos los cambios relevantes de este proyecto se documentan aquí.

El formato se basa en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/)
y este proyecto sigue [Semantic Versioning](https://semver.org/lang/es/).

## [Unreleased]

### Añadido
- Flag `--max-features N` para omitir capas con más de N *features* y
  mantener el tamaño del repositorio bajo control.
- Exportadores a **Shapefile** (vía `pyogrio`, sin depender de
  `ogr2ogr` externo), **CSV** (geometría como WKT) y **FlatGeobuf**.
- Snapshot de las capas del IGN/IDEP en [`data/`](data/), almacenado
  vía **Git LFS** y listo para consumirse con `git lfs pull`.
- `data/README.md` con el inventario por carpeta y estado de cada capa
  (incluida / omitida).

### Cambiado
- El repositorio ahora **redistribuye** los datos descargados con
  atribución clara al IGN/IDEP (ver `NOTICE.md`).

## [0.1.0] — 2026-04-20

### Añadido
- Descubrimiento automático de carpetas, servicios y capas bajo
  `/geoportal/rest/services` del IGN/IDEP.
- Descarga paginada de entidades por `resultOffset` o por rangos de
  `OBJECTID` (fallback automático).
- Exportadores a **GeoJSON** y **GeoPackage** vía `pyogrio`.
- Exportador opcional a **Shapefile** cuando GDAL/`ogr2ogr` está disponible.
- CLI basada en `typer` con los comandos:
  - `idep-scraper discover`
  - `idep-scraper pull`
  - `idep-scraper resume`
  - `idep-scraper export-catalog`
- Modo `--dry-run` que imprime el plan de descarga sin tocar la red.
- Reanudación basada en `state.sqlite` con archivos `.partial`/`.lock`.
- Sidecar `metadata.json` por capa y `catalog.json` global.
- Atribución automática al **IGN/IDEP** en todo metadato generado.
- Backoff exponencial respetuoso (máx. 5 req/s por host, configurable).
- Documentación: `README.md`, `NOTICE.md`, `docs/ARCHITECTURE.md`,
  `docs/USAGE.md`, `docs/DATA_SOURCES.md`, `docs/FAQ.md`.
- CI en GitHub Actions (ruff + mypy + pytest) para Python 3.11 y 3.12.

### Conocido
- El servicio WFS del geoportal no está habilitado; sólo se soportan
  FeatureServer REST y WMS (para descubrimiento).
- Los GPServers de extracción asincrónica (`ExtractPERU100K`,
  `ExtractDEMPERU12Task`) no están implementados en esta versión.

[Unreleased]: https://github.com/iChocko/idep_peru/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/iChocko/idep_peru/releases/tag/v0.1.0
