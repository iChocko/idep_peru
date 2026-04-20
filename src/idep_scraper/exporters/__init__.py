"""Exportadores a distintos formatos de salida.

Cada exportador recibe un iterable de *payloads* (tal como los emite
``pagination``) o un GeoJSON ya persistido y escribe un archivo en disco.
El CRS original se preserva.
"""

from __future__ import annotations

from .geojson import GeoJSONExporter
from .geopackage import GeoPackageExporter
from .multi import CSVExporter, FlatGeobufExporter
from .shapefile import ShapefileExporter, is_ogr2ogr_available

__all__ = [
    "CSVExporter",
    "FlatGeobufExporter",
    "GeoJSONExporter",
    "GeoPackageExporter",
    "ShapefileExporter",
    "is_ogr2ogr_available",
]
