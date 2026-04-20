"""Construcción del sidecar ``metadata.json`` por capa."""

from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from . import ATTRIBUTION, __version__
from .models import DiscoveredService, LayerDetail


def slugify(value: str) -> str:
    """Convierte ``value`` a ``snake_case`` ASCII (sin tildes ni espacios).

    >>> slugify("PERÚ_500K — Volcán")
    'peru_500k_volcan'
    """
    normalized = unicodedata.normalize("NFKD", value)
    ascii_only = normalized.encode("ascii", "ignore").decode("ascii")
    ascii_only = ascii_only.lower()
    ascii_only = re.sub(r"[^a-z0-9]+", "_", ascii_only)
    ascii_only = ascii_only.strip("_")
    return ascii_only or "layer"


@dataclass(slots=True)
class LayerPaths:
    """Rutas resueltas para los artefactos de una capa."""

    root: Path
    geojson: Path
    gpkg: Path
    shp: Path
    csv: Path
    fgb: Path
    metadata: Path
    raw_dir: Path

    @classmethod
    def build(
        cls, out_dir: Path, folder: str, service_short: str, layer: LayerDetail
    ) -> LayerPaths:
        folder_slug = slugify(folder) or "_root"
        service_slug = slugify(service_short)
        layer_slug = slugify(layer.name)
        root = out_dir / folder_slug / service_slug / f"{layer.id}_{layer_slug}"
        return cls(
            root=root,
            geojson=root / "features.geojson",
            gpkg=root / "features.gpkg",
            shp=root / "features.shp",
            csv=root / "features.csv",
            fgb=root / "features.fgb",
            metadata=root / "metadata.json",
            raw_dir=root / "_raw",
        )


def build_metadata(
    *,
    service: DiscoveredService,
    layer: LayerDetail,
    source_url: str,
    feature_count: int,
    pagination_strategy: str,
    out_sr: int,
    formats: list[str],
    paths: LayerPaths,
) -> dict[str, Any]:
    """Construye el diccionario metadata.json."""
    fields = [
        {
            "name": f.name,
            "type": f.type,
            "alias": f.alias,
            "length": f.length,
            "nullable": f.nullable,
            "domain": f.domain,
        }
        for f in layer.fields
    ]
    return {
        "schema_version": "1.0",
        "attribution": ATTRIBUTION,
        "generator": {
            "name": "idep-peru-scraper",
            "version": __version__,
        },
        "downloaded_at": datetime.now(UTC).isoformat(),
        "source": {
            "folder": service.folder,
            "service_name": service.name,
            "service_short_name": service.short_name,
            "service_type": service.type,
            "service_url": service.url,
            "layer_id": layer.id,
            "layer_name": layer.name,
            "layer_url": f"{service.url}/{layer.id}",
            "source_url": source_url,
            "copyright_text": layer.copyright_text,
            "geometry_type": layer.geometry_type,
            "object_id_field": layer.object_id_field,
            "global_id_field": layer.global_id_field,
            "max_record_count": layer.max_record_count,
            "min_scale": layer.min_scale,
            "max_scale": layer.max_scale,
            "extent": layer.extent.model_dump(by_alias=True) if layer.extent else None,
            "fields": fields,
        },
        "output": {
            "crs": f"EPSG:{out_sr}",
            "feature_count": feature_count,
            "pagination_strategy": pagination_strategy,
            "formats": formats,
            "files": {
                "geojson": paths.geojson.name if "geojson" in formats else None,
                "gpkg": paths.gpkg.name if "gpkg" in formats else None,
                "shapefile": paths.shp.name if "shp" in formats else None,
                "csv": paths.csv.name if "csv" in formats else None,
                "flatgeobuf": paths.fgb.name if "fgb" in formats else None,
                "raw_dir": paths.raw_dir.name,
            },
        },
    }


def write_metadata(path: Path, metadata: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
