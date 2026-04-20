"""Exportador a GeoJSON (RFC 7946 / esriGeoJSON compatible).

Escribe en *streaming*: no carga la colección completa en memoria. Si los
*payloads* vienen en formato esriJSON (``features[*].attributes`` /
``features[*].geometry``), se convierten a GeoJSON puro al vuelo.
"""

from __future__ import annotations

import json
from collections.abc import Iterable
from pathlib import Path
from typing import Any

from ..logging_utils import get_logger

logger = get_logger(__name__)


class GeoJSONExporter:
    """Escribe un ``FeatureCollection`` GeoJSON en disco."""

    def __init__(self, path: Path, *, crs: str | None = None) -> None:
        self.path = path
        self.crs = crs
        self._count = 0

    def write(self, payloads: Iterable[dict[str, Any]]) -> int:
        """Vuelca todos los ``payloads`` al archivo.

        Devuelve el número total de *features* escritas.
        """
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(self.path.suffix + ".partial")
        first_written = False
        with tmp.open("w", encoding="utf-8") as fh:
            fh.write('{"type": "FeatureCollection"')
            if self.crs:
                fh.write(
                    ',"crs": {"type": "name", "properties": {"name": '
                    + json.dumps(self.crs, ensure_ascii=False)
                    + "}}"
                )
            fh.write(',"features": [')
            for payload in payloads:
                for feat in _iter_geojson_features(payload):
                    if first_written:
                        fh.write(",\n")
                    else:
                        fh.write("\n")
                        first_written = True
                    fh.write(json.dumps(feat, ensure_ascii=False))
                    self._count += 1
            fh.write("\n]}\n")
        tmp.replace(self.path)
        logger.info("GeoJSON escrito: %s (%s features)", self.path, self._count)
        return self._count

    @property
    def count(self) -> int:
        return self._count


def _iter_geojson_features(payload: dict[str, Any]) -> Iterable[dict[str, Any]]:
    """Normaliza un payload a features GeoJSON.

    Soporta tanto ``type=FeatureCollection`` como el formato esriJSON con
    ``features[*].attributes``/``geometry``.
    """
    if payload.get("type") == "FeatureCollection":
        yield from payload.get("features") or []
        return

    # Fallback esriJSON: convertimos on-the-fly.
    for f in payload.get("features") or []:
        yield _esri_feature_to_geojson(f, payload.get("geometryType"))


def _esri_feature_to_geojson(feature: dict[str, Any], geometry_type: str | None) -> dict[str, Any]:
    """Convierte un feature esriJSON a GeoJSON. Soporte básico de tipos."""
    attrs = feature.get("attributes") or {}
    geom = feature.get("geometry")
    geo = _esri_geometry_to_geojson(geom, geometry_type) if geom else None
    return {
        "type": "Feature",
        "properties": attrs,
        "geometry": geo,
    }


def _esri_geometry_to_geojson(
    geom: dict[str, Any], geometry_type: str | None
) -> dict[str, Any] | None:
    gt = (geometry_type or "").lower()
    if "point" in gt and "points" not in gt:
        return {"type": "Point", "coordinates": [geom.get("x"), geom.get("y")]}
    if "multipoint" in gt or "points" in gt:
        return {"type": "MultiPoint", "coordinates": geom.get("points") or []}
    if "polyline" in gt or "line" in gt:
        paths = geom.get("paths") or []
        if len(paths) == 1:
            return {"type": "LineString", "coordinates": paths[0]}
        return {"type": "MultiLineString", "coordinates": paths}
    if "polygon" in gt:
        rings = geom.get("rings") or []
        return {"type": "Polygon", "coordinates": rings}
    # Fallback: intentar detectar por las propias claves.
    if "x" in geom and "y" in geom:
        return {"type": "Point", "coordinates": [geom["x"], geom["y"]]}
    if "paths" in geom:
        return {"type": "MultiLineString", "coordinates": geom["paths"]}
    if "rings" in geom:
        return {"type": "Polygon", "coordinates": geom["rings"]}
    return None
