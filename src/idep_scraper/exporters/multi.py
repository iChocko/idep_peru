"""Exportadores adicionales (CSV y FlatGeobuf) vía pyogrio/geopandas.

Ambos formatos permiten consumir los datos en software no-GIS (hojas de
cálculo, dashboards) o en stacks modernos (FlatGeobuf es streaming-friendly).
"""

from __future__ import annotations

from pathlib import Path

from ..logging_utils import get_logger

logger = get_logger(__name__)


class CSVExporter:
    """Exporta atributos + coordenadas (WKT) a CSV UTF-8."""

    def __init__(self, csv_path: Path) -> None:
        self.csv_path = csv_path

    def write_from_geojson(self, geojson_path: Path) -> int:
        try:
            import geopandas as gpd
        except ImportError as exc:  # pragma: no cover
            raise RuntimeError("geopandas no está instalado") from exc

        self.csv_path.parent.mkdir(parents=True, exist_ok=True)
        gdf = gpd.read_file(geojson_path)
        if gdf.crs is None:
            gdf = gdf.set_crs("EPSG:4326")
        # WKT en columna 'geometry_wkt' para preservar forma en CSV.
        df = gdf.copy()
        df["geometry_wkt"] = df.geometry.to_wkt()
        df = df.drop(columns=["geometry"])
        df.to_csv(self.csv_path, index=False, encoding="utf-8")
        count = len(df)
        logger.info("CSV escrito: %s (%s filas)", self.csv_path, count)
        return count


class FlatGeobufExporter:
    """Exporta a FlatGeobuf (``.fgb``), spatial-indexed y streaming-friendly."""

    def __init__(self, fgb_path: Path) -> None:
        self.fgb_path = fgb_path

    def write_from_geojson(self, geojson_path: Path) -> int:
        try:
            import geopandas as gpd
        except ImportError as exc:  # pragma: no cover
            raise RuntimeError("geopandas no está instalado") from exc

        self.fgb_path.parent.mkdir(parents=True, exist_ok=True)
        gdf = gpd.read_file(geojson_path)
        if gdf.crs is None:
            gdf = gdf.set_crs("EPSG:4326")
        gdf.to_file(self.fgb_path, driver="FlatGeobuf")
        logger.info("FlatGeobuf escrito: %s (%s features)", self.fgb_path, len(gdf))
        return len(gdf)
