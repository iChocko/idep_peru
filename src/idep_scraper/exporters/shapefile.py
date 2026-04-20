"""Exportador a Shapefile usando ``pyogrio`` (GDAL embebido).

El Shapefile tiene limitaciones conocidas (10 chars en nombres de campo,
2 GB por archivo, no soporta campos Date separados de DateTime, etc.),
pero sigue siendo un formato ubicuo en software GIS.

Si ``pyogrio`` no expone el driver ``ESRI Shapefile``, la escritura se
salta con una :class:`ShapefileUnavailableError` para que la CLI
reporte un *warning* sin abortar el *pull*.
"""

from __future__ import annotations

from pathlib import Path

from ..logging_utils import get_logger

logger = get_logger(__name__)


class ShapefileUnavailableError(RuntimeError):
    """El driver ESRI Shapefile no está disponible en el entorno."""


def is_ogr2ogr_available() -> bool:
    """``True`` si podemos escribir Shapefile (pyogrio con driver ``ESRI Shapefile``)."""
    try:
        import pyogrio

        drivers = pyogrio.list_drivers()
    except ImportError:
        return False
    mode = drivers.get("ESRI Shapefile", "")
    return "w" in mode


class ShapefileExporter:
    """Convierte un GeoJSON a Shapefile vía ``pyogrio`` (GDAL embebido)."""

    def __init__(self, shp_path: Path) -> None:
        self.shp_path = shp_path

    def write_from_geojson(self, geojson_path: Path) -> int:
        if not is_ogr2ogr_available():
            raise ShapefileUnavailableError(
                "Driver 'ESRI Shapefile' no disponible en pyogrio/GDAL; se omite Shapefile"
            )
        try:
            import geopandas as gpd
        except ImportError as exc:  # pragma: no cover - dep. declarada
            raise RuntimeError("geopandas no está instalado") from exc

        self.shp_path.parent.mkdir(parents=True, exist_ok=True)
        gdf = gpd.read_file(geojson_path)
        if gdf.crs is None:
            gdf = gdf.set_crs("EPSG:4326")
        gdf.to_file(self.shp_path, driver="ESRI Shapefile", encoding="UTF-8")
        logger.info("Shapefile escrito: %s (%s features)", self.shp_path, len(gdf))
        return len(gdf)
