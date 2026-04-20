"""Exportador opcional a Shapefile.

Requiere ``ogr2ogr`` de GDAL en el ``PATH``. Si no está disponible, el
método de escritura lanza :class:`ShapefileUnavailableError`, y la CLI
avisa con un *warning* y sigue adelante.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from ..logging_utils import get_logger

logger = get_logger(__name__)


class ShapefileUnavailableError(RuntimeError):
    """GDAL/ogr2ogr no está disponible en el entorno."""


def is_ogr2ogr_available() -> bool:
    """Devuelve ``True`` si ``ogr2ogr`` está en el ``PATH``."""
    return shutil.which("ogr2ogr") is not None


class ShapefileExporter:
    """Convierte un GeoJSON a Shapefile vía ``ogr2ogr``."""

    def __init__(self, shp_path: Path) -> None:
        self.shp_path = shp_path

    def write_from_geojson(self, geojson_path: Path) -> None:
        if not is_ogr2ogr_available():
            raise ShapefileUnavailableError(
                "ogr2ogr (GDAL) no está disponible en PATH; omito Shapefile"
            )
        self.shp_path.parent.mkdir(parents=True, exist_ok=True)
        cmd = [
            "ogr2ogr",
            "-f",
            "ESRI Shapefile",
            str(self.shp_path),
            str(geojson_path),
            "-lco",
            "ENCODING=UTF-8",
        ]
        logger.info("Ejecutando: %s", " ".join(cmd))
        try:
            subprocess.run(cmd, check=True, capture_output=True)
        except subprocess.CalledProcessError as exc:
            stderr = exc.stderr.decode("utf-8", errors="replace") if exc.stderr else ""
            raise RuntimeError(f"ogr2ogr falló: {stderr}") from exc
