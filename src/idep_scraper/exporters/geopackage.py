"""Exportador a GeoPackage (``.gpkg``) usando ``pyogrio``.

Lee el ``FeatureCollection`` recién escrito con ``geopandas`` y lo vuelca
a GeoPackage. Mantener el pipeline GeoJSON → GPKG en dos pasos permite
soportar tanto capas pequeñas como grandes sin cargar todo en memoria
durante la descarga.
"""

from __future__ import annotations

from pathlib import Path

from ..logging_utils import get_logger

logger = get_logger(__name__)


class GeoPackageExporter:
    """Escribe un GeoPackage a partir de un GeoJSON ya persistido."""

    def __init__(self, gpkg_path: Path, layer_name: str) -> None:
        self.gpkg_path = gpkg_path
        self.layer_name = layer_name

    def write_from_geojson(self, geojson_path: Path) -> int:
        """Convierte el GeoJSON en ``geojson_path`` a GPKG.

        Devuelve el número de *features* escritas.
        """
        try:
            import geopandas as gpd
        except ImportError as exc:  # pragma: no cover - dep. declarada
            raise RuntimeError("geopandas no está instalado") from exc

        self.gpkg_path.parent.mkdir(parents=True, exist_ok=True)
        gdf = gpd.read_file(geojson_path)
        # geopandas preserva el CRS declarado; si no hay, asumimos EPSG:4326
        # porque es el default de salida de la CLI.
        if gdf.crs is None:
            gdf = gdf.set_crs("EPSG:4326")
        gdf.to_file(self.gpkg_path, layer=self.layer_name, driver="GPKG")
        count = len(gdf)
        logger.info(
            "GeoPackage escrito: %s (layer=%s, %s features)", self.gpkg_path, self.layer_name, count
        )
        return count
