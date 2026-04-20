"""Exportadores a distintos formatos de salida.

Cada exportador recibe un iterable de *payloads* (tal como los emite
``pagination``) y escribe un archivo en disco. El CRS original se preserva.
"""

from __future__ import annotations

from .geojson import GeoJSONExporter
from .geopackage import GeoPackageExporter
from .shapefile import ShapefileExporter, is_ogr2ogr_available

__all__ = [
    "GeoJSONExporter",
    "GeoPackageExporter",
    "ShapefileExporter",
    "is_ogr2ogr_available",
]
