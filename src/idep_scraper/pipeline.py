"""Orquestador de alto nivel entre discovery, paginación y exportadores."""

from __future__ import annotations

import json
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .catalog import update_catalog_with_download
from .client import IdepClient
from .config import ScraperConfig
from .discovery import describe_layer
from .exporters import (
    CSVExporter,
    FlatGeobufExporter,
    GeoJSONExporter,
    GeoPackageExporter,
    ShapefileExporter,
    is_ogr2ogr_available,
)
from .exporters.shapefile import ShapefileUnavailableError
from .logging_utils import get_logger
from .metadata import LayerPaths, build_metadata, write_metadata
from .models import DiscoveredService, LayerDetail
from .pagination import (
    PaginationError,
    choose_strategy_and_iterate,
    count_features_in_payload,
    offset_fallback_to_oid,
)
from .state import StateStore

logger = get_logger(__name__)

SUPPORTED_FORMATS = ("geojson", "gpkg", "shp", "csv", "fgb")


@dataclass(slots=True)
class PullResult:
    """Resultado de una descarga puntual."""

    service: DiscoveredService
    layer: LayerDetail
    paths: LayerPaths
    feature_count: int
    pagination_strategy: str
    formats: list[str]
    skipped: bool = False
    dry_run: bool = False
    warnings: list[str] | None = None


def plan_pull(
    service: DiscoveredService,
    layer: LayerDetail,
    formats: list[str],
    config: ScraperConfig,
) -> LayerPaths:
    """Calcula sólo las rutas (útil para ``--dry-run``)."""
    return LayerPaths.build(config.out_dir, service.folder, service.short_name, layer)


def pull_layer(
    client: IdepClient,
    service: DiscoveredService,
    layer_id: int,
    *,
    formats: Iterable[str],
    config: ScraperConfig,
    state: StateStore | None = None,
    catalog: dict[str, Any] | None = None,
) -> PullResult:
    """Descarga una capa a los formatos solicitados.

    :param service: servicio ya descubierto.
    :param layer_id: id de la capa dentro del servicio.
    :param formats: subconjunto de ``{"geojson", "gpkg", "shp"}``.
    :param config: configuración global.
    :param state: store de reanudación (opcional).
    :param catalog: catálogo global a enriquecer (opcional).
    """
    formats_list = _normalize_formats(formats)
    layer = describe_layer(client, service.url, layer_id)
    paths = LayerPaths.build(config.out_dir, service.folder, service.short_name, layer)
    warnings: list[str] = []

    if config.dry_run:
        logger.info(
            "[dry-run] %s/%s/%s → %s (formats=%s)",
            service.folder,
            service.short_name,
            layer.name,
            paths.root,
            ",".join(formats_list),
        )
        return PullResult(
            service=service,
            layer=layer,
            paths=paths,
            feature_count=-1,
            pagination_strategy="n/a",
            formats=formats_list,
            skipped=False,
            dry_run=True,
            warnings=[],
        )

    if (
        state is not None
        and not config.force
        and state.is_done(service.folder, service.short_name, layer.id, formats_list)
    ):
        logger.info(
            "Saltando (ya hecho): %s/%s/%s",
            service.folder,
            service.short_name,
            layer.name,
        )
        return PullResult(
            service=service,
            layer=layer,
            paths=paths,
            feature_count=0,
            pagination_strategy="cached",
            formats=formats_list,
            skipped=True,
            warnings=[],
        )

    paths.root.mkdir(parents=True, exist_ok=True)
    if config.keep_raw:
        paths.raw_dir.mkdir(parents=True, exist_ok=True)

    if _outputs_exist(paths, formats_list) and not config.force:
        logger.info("Destinos existentes, se omite descarga (usa --force): %s", paths.root)
        return PullResult(
            service=service,
            layer=layer,
            paths=paths,
            feature_count=0,
            pagination_strategy="existing",
            formats=formats_list,
            skipped=True,
            warnings=[],
        )

    job_id = (
        state.upsert_running(service.folder, service.short_name, layer.id, formats_list)
        if state
        else -1
    )

    try:
        strategy, features_iter, expected = choose_strategy_and_iterate(
            client,
            service.url + f"/{layer.id}",
            out_sr=config.out_sr,
            page_size=config.page_size,
            fmt="geojson",
        )
        if (
            config.max_features is not None
            and expected is not None
            and expected > config.max_features
        ):
            msg = (
                f"Capa con {expected} features excede --max-features"
                f" ({config.max_features}); se omite"
            )
            logger.warning(msg)
            if state is not None and job_id > 0:
                state.mark_failed(job_id, error=msg)
            return PullResult(
                service=service,
                layer=layer,
                paths=paths,
                feature_count=expected,
                pagination_strategy=f"{strategy}:skipped-too-large",
                formats=formats_list,
                skipped=True,
                warnings=[msg],
            )
        raw_sink = _raw_sink_factory(paths.raw_dir) if config.keep_raw else None
        geojson_exporter = GeoJSONExporter(paths.geojson, crs=f"EPSG:{config.out_sr}")
        feature_count = _write_with_fallback(
            client,
            layer_url=f"{service.url}/{layer.id}",
            strategy=strategy,
            iterator=features_iter,
            config=config,
            exporter=geojson_exporter,
            raw_sink=raw_sink,
        )

        if "gpkg" in formats_list:
            GeoPackageExporter(paths.gpkg, layer_name=paths.root.name).write_from_geojson(
                paths.geojson
            )
        if "shp" in formats_list:
            if is_ogr2ogr_available():
                try:
                    ShapefileExporter(paths.shp).write_from_geojson(paths.geojson)
                except ShapefileUnavailableError as exc:
                    warnings.append(str(exc))
                    logger.warning(str(exc))
            else:
                msg = "driver Shapefile no disponible: se omite"
                warnings.append(msg)
                logger.warning(msg)
        if "csv" in formats_list:
            CSVExporter(paths.csv).write_from_geojson(paths.geojson)
        if "fgb" in formats_list:
            FlatGeobufExporter(paths.fgb).write_from_geojson(paths.geojson)

        metadata = build_metadata(
            service=service,
            layer=layer,
            source_url=f"{service.url}/{layer.id}",
            feature_count=feature_count,
            pagination_strategy=strategy,
            out_sr=config.out_sr,
            formats=formats_list,
            paths=paths,
        )
        write_metadata(paths.metadata, metadata)

        if catalog is not None:
            update_catalog_with_download(
                catalog,
                folder=service.folder,
                service_short=service.short_name,
                layer_id=layer.id,
                feature_count=feature_count,
                pagination_strategy=strategy,
                formats=formats_list,
                root_dir=paths.root,
            )

        if state is not None and job_id > 0:
            state.mark_done(
                job_id,
                feature_count=feature_count,
                root_dir=paths.root,
                pagination=strategy,
            )

        if expected is not None and expected != feature_count:
            warnings.append(f"Esperadas {expected} features, obtenidas {feature_count}")

        return PullResult(
            service=service,
            layer=layer,
            paths=paths,
            feature_count=feature_count,
            pagination_strategy=strategy,
            formats=formats_list,
            skipped=False,
            warnings=warnings,
        )
    except Exception as exc:
        if state is not None and job_id > 0:
            state.mark_failed(job_id, error=str(exc))
        raise


def _outputs_exist(paths: LayerPaths, formats: list[str]) -> bool:
    mapping = {"geojson": paths.geojson, "gpkg": paths.gpkg, "shp": paths.shp}
    return all(mapping[fmt].exists() for fmt in formats if fmt in mapping)


def _normalize_formats(formats: Iterable[str]) -> list[str]:
    normalized: list[str] = []
    for f in formats:
        value = f.strip().lower()
        if value in SUPPORTED_FORMATS and value not in normalized:
            normalized.append(value)
    if not normalized:
        normalized = ["geojson", "gpkg"]
    return normalized


def _raw_sink_factory(raw_dir: Path):
    counter = {"n": 0}

    def sink(payload: dict[str, Any]) -> None:
        raw_dir.mkdir(parents=True, exist_ok=True)
        fp = raw_dir / f"page_{counter['n']:05d}.json"
        fp.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        counter["n"] += 1

    return sink


def _write_with_fallback(
    client: IdepClient,
    *,
    layer_url: str,
    strategy: str,
    iterator: Iterator[dict[str, Any]],
    config: ScraperConfig,
    exporter: GeoJSONExporter,
    raw_sink,
) -> int:
    """Escribe con ``exporter`` y reintenta vía OID si ``iterator`` falla."""
    try:
        return _consume_into_exporter(iterator, exporter, raw_sink)
    except PaginationError as exc:
        logger.warning("Fallo de paginación offset (%s); reintentando por OBJECTID", exc)
        fallback = offset_fallback_to_oid(
            client,
            layer_url,
            out_sr=config.out_sr,
        )
        # Rescribimos desde cero con la nueva estrategia.
        return _consume_into_exporter(
            fallback, GeoJSONExporter(exporter.path, crs=exporter.crs), raw_sink
        )


def _consume_into_exporter(
    iterator: Iterator[dict[str, Any]], exporter: GeoJSONExporter, raw_sink
) -> int:
    def tapped() -> Iterator[dict[str, Any]]:
        for payload in iterator:
            if raw_sink is not None:
                raw_sink(payload)
            yield payload
            # Log de progreso ligero.
            if exporter.count % 5000 < count_features_in_payload(payload):
                logger.info("Progreso: %s features escritas", exporter.count)

    return exporter.write(tapped())
