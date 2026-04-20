"""Tests del módulo ``pagination``."""

from __future__ import annotations

import re

import pytest

from idep_scraper.client import IdepClient
from idep_scraper.config import ScraperConfig
from idep_scraper.pagination import (
    PaginationError,
    choose_strategy_and_iterate,
    count_features,
    get_object_ids,
    iter_features_by_oid_range,
    iter_features_offset,
)

BASE = "https://www.idep.gob.pe/geoportal"
LAYER_URL = f"{BASE}/rest/services/DATOS_GEOESPACIALES/PER%C3%9A_500K/FeatureServer/3"


def _client() -> IdepClient:
    return IdepClient(ScraperConfig(base_url=BASE, rate=1000.0))


def test_count_features(httpx_mock):
    httpx_mock.add_response(
        url=re.compile(r".*/query\?.*returnCountOnly=true.*"),
        json={"count": 42},
    )
    with _client() as c:
        assert count_features(c, LAYER_URL) == 42


def test_iter_features_offset_single_page(httpx_mock, peru500k_layer3_query_geojson):
    httpx_mock.add_response(
        url=re.compile(r".*/query\?.*resultOffset=0.*"),
        json=peru500k_layer3_query_geojson,
    )
    with _client() as c:
        pages = list(iter_features_offset(c, LAYER_URL, page_size=1000))
    assert len(pages) == 1
    assert len(pages[0]["features"]) == 12


def test_iter_features_offset_two_pages(httpx_mock):
    # Primera página llena (1000), segunda con 3 features.
    page1 = {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "properties": {"OBJECTID": i},
                "geometry": {"type": "Point", "coordinates": [0, 0]},
            }
            for i in range(1000)
        ],
        "exceededTransferLimit": True,
    }
    page2 = {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "properties": {"OBJECTID": i},
                "geometry": {"type": "Point", "coordinates": [0, 0]},
            }
            for i in range(1000, 1003)
        ],
        "exceededTransferLimit": False,
    }
    httpx_mock.add_response(url=re.compile(r".*resultOffset=0.*"), json=page1)
    httpx_mock.add_response(url=re.compile(r".*resultOffset=1000.*"), json=page2)
    with _client() as c:
        pages = list(iter_features_offset(c, LAYER_URL, page_size=1000))
    assert len(pages) == 2
    assert sum(len(p["features"]) for p in pages) == 1003


def test_iter_features_offset_persistent_exceeded(httpx_mock):
    """Tres páginas seguidas con ``exceededTransferLimit`` → ``PaginationError``."""
    page = {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "properties": {"OBJECTID": i},
                "geometry": {"type": "Point", "coordinates": [0, 0]},
            }
            for i in range(100)
        ],
        "exceededTransferLimit": True,
    }
    for _ in range(3):
        httpx_mock.add_response(url=re.compile(r".*resultOffset=.*"), json=page)

    with _client() as c, pytest.raises(PaginationError):
        list(iter_features_offset(c, LAYER_URL, page_size=100))


def test_get_object_ids(httpx_mock):
    httpx_mock.add_response(
        url=re.compile(r".*returnIdsOnly=true.*"),
        json={"objectIdFieldName": "OBJECTID", "objectIds": [3, 1, 2]},
    )
    with _client() as c:
        field, ids = get_object_ids(c, LAYER_URL)
    assert field == "OBJECTID"
    assert ids == [1, 2, 3]


def test_iter_features_by_oid_range(httpx_mock):
    payload = {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "properties": {"OBJECTID": 1},
                "geometry": {"type": "Point", "coordinates": [0, 0]},
            }
        ],
    }
    httpx_mock.add_response(url=re.compile(r".*OBJECTID.*"), json=payload)
    httpx_mock.add_response(url=re.compile(r".*OBJECTID.*"), json=payload)
    with _client() as c:
        pages = list(
            iter_features_by_oid_range(c, LAYER_URL, "OBJECTID", [1, 2, 3, 4], batch_size=2)
        )
    assert len(pages) == 2


def test_choose_strategy_small_uses_offset(httpx_mock, peru500k_layer3_query_geojson):
    httpx_mock.add_response(url=re.compile(r".*returnCountOnly=true.*"), json={"count": 12})
    httpx_mock.add_response(
        url=re.compile(r".*resultOffset=0.*"), json=peru500k_layer3_query_geojson
    )
    with _client() as c:
        strategy, it, total = choose_strategy_and_iterate(c, LAYER_URL)
        pages = list(it)
    assert strategy == "offset"
    assert total == 12
    assert sum(len(p["features"]) for p in pages) == 12


def test_choose_strategy_large_uses_oid(httpx_mock):
    # 60k features → por encima del umbral de OID_RANGE_FALLBACK_THRESHOLD
    httpx_mock.add_response(url=re.compile(r".*returnCountOnly=true.*"), json={"count": 60_000})
    httpx_mock.add_response(
        url=re.compile(r".*returnIdsOnly=true.*"),
        json={"objectIdFieldName": "OBJECTID", "objectIds": list(range(1, 60_001))},
    )
    httpx_mock.add_response(
        url=re.compile(r".*OBJECTID.*"),
        json={
            "type": "FeatureCollection",
            "features": [{"type": "Feature", "properties": {}, "geometry": None}],
        },
        is_reusable=True,
    )
    with _client() as c:
        strategy, it, total = choose_strategy_and_iterate(c, LAYER_URL)
        # No consumimos todos los 120 batches; basta con confirmar la estrategia.
        first_page = next(it)
    assert strategy == "object_id_range"
    assert total == 60_000
    assert "features" in first_page
