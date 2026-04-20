"""Paginación de capas FeatureServer.

Dos estrategias:

1. ``iter_features_offset`` — iterativa con ``resultOffset``/``resultRecordCount``.
   Funciona para la mayoría de capas del IDEP.
2. ``iter_features_by_oid_range`` — por rangos de ``OBJECTID``. Se activa
   como *fallback* automático cuando:
      * El servidor reporta ``exceededTransferLimit`` persistentemente
        (más de 3 páginas seguidas).
      * La capa tiene ``> OID_RANGE_FALLBACK_THRESHOLD`` *features*.
"""

from __future__ import annotations

from collections.abc import Iterator
from typing import Any, cast

from .client import IdepClient
from .config import (
    DEFAULT_OID_BATCH_SIZE,
    DEFAULT_PAGE_SIZE,
    OID_RANGE_FALLBACK_THRESHOLD,
)
from .logging_utils import get_logger

logger = get_logger(__name__)


class PaginationError(RuntimeError):
    """Error irrecuperable durante la paginación de una capa."""


def count_features(
    client: IdepClient,
    layer_url: str,
    *,
    where: str = "1=1",
) -> int:
    """Obtiene el total de *features* (``returnCountOnly=true``)."""
    payload = client.get_json(
        f"{layer_url}/query",
        params={
            "where": where,
            "returnCountOnly": "true",
            "f": "json",
        },
    )
    count = payload.get("count")
    if not isinstance(count, int):
        raise PaginationError(f"Respuesta sin 'count' en {layer_url}/query: {payload}")
    return count


def get_object_ids(
    client: IdepClient,
    layer_url: str,
    *,
    where: str = "1=1",
    oid_field: str | None = None,
) -> tuple[str, list[int]]:
    """Devuelve ``(oid_field, sorted_object_ids)``.

    Usa ``returnIdsOnly=true``. Para capas muy grandes algunos servidores
    devuelven también ``exceededTransferLimit``; el IGN/IDEP en general
    devuelve todos los OIDs.
    """
    payload = client.get_json(
        f"{layer_url}/query",
        params={
            "where": where,
            "returnIdsOnly": "true",
            "f": "json",
        },
    )
    field = payload.get("objectIdFieldName") or oid_field or "OBJECTID"
    ids = payload.get("objectIds") or []
    if not isinstance(ids, list):
        raise PaginationError(f"Respuesta sin 'objectIds' en {layer_url}/query: {payload}")
    return str(field), sorted(int(x) for x in ids)


def iter_features_offset(
    client: IdepClient,
    layer_url: str,
    *,
    where: str = "1=1",
    out_fields: str = "*",
    out_sr: int = 4326,
    page_size: int = DEFAULT_PAGE_SIZE,
    fmt: str = "geojson",
) -> Iterator[dict[str, Any]]:
    """Itera respuestas paginadas por ``resultOffset``.

    Emite cada *página* cruda (``dict`` con ``features``/``properties``).

    :raises PaginationError: si el servidor no retorna ``features`` ni indica
        el fin de los datos.
    """
    offset = 0
    exceeded_streak = 0
    while True:
        payload = client.get_json(
            f"{layer_url}/query",
            params={
                "where": where,
                "outFields": out_fields,
                "outSR": out_sr,
                "resultOffset": offset,
                "resultRecordCount": page_size,
                "returnGeometry": "true",
                "f": fmt,
            },
        )
        features = payload.get("features") or []
        if not features:
            return
        logger.debug(
            "Página offset=%s size=%s features=%s (url=%s)",
            offset,
            page_size,
            len(features),
            layer_url,
        )
        yield payload

        exceeded = bool(payload.get("exceededTransferLimit"))
        if exceeded:
            exceeded_streak += 1
        else:
            exceeded_streak = 0
        if exceeded_streak >= 3:
            raise PaginationError("exceededTransferLimit persistente; usar estrategia por OBJECTID")

        if len(features) < page_size and not exceeded:
            return
        offset += len(features)


def iter_features_by_oid_range(
    client: IdepClient,
    layer_url: str,
    oid_field: str,
    object_ids: list[int],
    *,
    out_fields: str = "*",
    out_sr: int = 4326,
    batch_size: int = DEFAULT_OID_BATCH_SIZE,
    fmt: str = "geojson",
) -> Iterator[dict[str, Any]]:
    """Itera respuestas agrupando ``object_ids`` en lotes de ``batch_size``."""
    if not object_ids:
        return
    for i in range(0, len(object_ids), batch_size):
        chunk = object_ids[i : i + batch_size]
        lo, hi = chunk[0], chunk[-1]
        where = f"{oid_field} >= {lo} AND {oid_field} <= {hi}"
        payload = client.get_json(
            f"{layer_url}/query",
            params={
                "where": where,
                "outFields": out_fields,
                "outSR": out_sr,
                "returnGeometry": "true",
                "f": fmt,
            },
        )
        features = payload.get("features") or []
        logger.debug(
            "Rango %s-%s size=%s features=%s (url=%s)",
            lo,
            hi,
            len(chunk),
            len(features),
            layer_url,
        )
        yield payload


def choose_strategy_and_iterate(
    client: IdepClient,
    layer_url: str,
    *,
    where: str = "1=1",
    out_fields: str = "*",
    out_sr: int = 4326,
    page_size: int = DEFAULT_PAGE_SIZE,
    fmt: str = "geojson",
    force_oid: bool = False,
) -> tuple[str, Iterator[dict[str, Any]], int | None]:
    """Selecciona automáticamente la mejor estrategia.

    Devuelve ``(nombre_estrategia, generador, total_esperado)``. ``total_esperado``
    es el conteo cuando se activa la estrategia OID; ``None`` en modo offset.
    """
    if not force_oid:
        try:
            total = count_features(client, layer_url, where=where)
        except Exception as exc:
            logger.warning("No se pudo obtener count en %s: %s", layer_url, exc)
            total = -1
        if 0 <= total < OID_RANGE_FALLBACK_THRESHOLD:
            return (
                "offset",
                iter_features_offset(
                    client,
                    layer_url,
                    where=where,
                    out_fields=out_fields,
                    out_sr=out_sr,
                    page_size=page_size,
                    fmt=fmt,
                ),
                total if total >= 0 else None,
            )

    oid_field, ids = get_object_ids(client, layer_url, where=where)
    logger.info(
        "Capa grande o forzada a OID: %s ids en %s (campo=%s)",
        len(ids),
        layer_url,
        oid_field,
    )
    return (
        "object_id_range",
        iter_features_by_oid_range(
            client,
            layer_url,
            oid_field,
            ids,
            out_fields=out_fields,
            out_sr=out_sr,
            fmt=fmt,
        ),
        len(ids),
    )


def offset_fallback_to_oid(
    client: IdepClient,
    layer_url: str,
    *,
    where: str = "1=1",
    out_fields: str = "*",
    out_sr: int = 4326,
    fmt: str = "geojson",
) -> Iterator[dict[str, Any]]:
    """Cae a OID cuando ``iter_features_offset`` lanza :class:`PaginationError`."""
    oid_field, ids = get_object_ids(client, layer_url, where=where)
    yield from iter_features_by_oid_range(
        client,
        layer_url,
        oid_field,
        ids,
        out_fields=out_fields,
        out_sr=out_sr,
        fmt=fmt,
    )


def count_features_in_payload(payload: dict[str, Any]) -> int:
    """Cuenta *features* en un payload GeoJSON/esriJSON."""
    features = payload.get("features")
    if isinstance(features, list):
        return len(features)
    return 0


def payload_is_geojson(payload: dict[str, Any]) -> bool:
    """Heurística: ``True`` si el payload parece GeoJSON (``type=FeatureCollection``)."""
    return cast(str, payload.get("type", "")) == "FeatureCollection"
