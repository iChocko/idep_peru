"""Tests adicionales para cerrar brechas de cobertura en módulos puros."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from idep_scraper.catalog import catalog_to_markdown, update_catalog_with_download
from idep_scraper.client import ArcGISError, IdepClient, TokenBucket
from idep_scraper.config import ScraperConfig
from idep_scraper.discovery import describe_layer, list_layers, service_url
from idep_scraper.pagination import PaginationError, count_features

BASE = "https://www.idep.gob.pe/geoportal"


def _client() -> IdepClient:
    return IdepClient(ScraperConfig(base_url=BASE, rate=1000.0))


def test_token_bucket_rejects_invalid_rate():
    with pytest.raises(ValueError):
        TokenBucket(0)
    with pytest.raises(ValueError):
        TokenBucket(-1)


def test_token_bucket_acquire_does_not_hang():
    bucket = TokenBucket(rate=10000.0, capacity=5.0)
    for _ in range(3):
        bucket.acquire()


def test_arcgis_error_payload_dict(httpx_mock):
    httpx_mock.add_response(
        url=re.compile(r".*"),
        json={"error": {"code": 400, "message": "Bad request", "details": ["whatever"]}},
    )
    with _client() as c, pytest.raises(ArcGISError) as excinfo:
        c.get_json(f"{BASE}/rest/services")
    assert "Bad request" in str(excinfo.value)
    assert excinfo.value.payload["code"] == 400


def test_service_url_root_without_folder():
    with _client() as c:
        url = service_url(c, "", "OnlyService", "FeatureServer")
    assert url.endswith("/rest/services/OnlyService/FeatureServer")


def test_describe_layer_url(httpx_mock, peru500k_layer3_payload):
    url = f"{BASE}/rest/services/DATOS_GEOESPACIALES/PER%C3%9A_500K/FeatureServer"
    httpx_mock.add_response(url=f"{url}/3?f=json", json=peru500k_layer3_payload)
    with _client() as c:
        layer = describe_layer(c, url, 3)
    assert layer.name == "Volcán"
    assert len(layer.fields) == 3


def test_list_layers_handles_individual_failure(
    httpx_mock, peru500k_service_payload, peru500k_layer3_payload
):
    url = f"{BASE}/rest/services/DATOS_GEOESPACIALES/PER%C3%9A_500K/FeatureServer"
    httpx_mock.add_response(url=f"{url}?f=json", json=peru500k_service_payload)
    # layers 0,1,2 devuelven detalle mínimo; capa 3 falla.
    for lid in (0, 1, 2):
        httpx_mock.add_response(
            url=f"{url}/{lid}?f=json",
            json={"id": lid, "name": f"L{lid}"},
        )
    httpx_mock.add_response(
        url=f"{url}/3?f=json",
        status_code=500,
        is_reusable=True,
        json={"error": {"message": "boom"}},
    )
    with _client() as c:
        result = list_layers(c, url)
    ids = {r.id for r in result}
    # Capa 3 falló pero las otras sí están.
    assert {0, 1, 2}.issubset(ids)


def test_count_features_invalid_payload(httpx_mock):
    httpx_mock.add_response(url=re.compile(r".*returnCountOnly=true.*"), json={"foo": "bar"})
    with _client() as c, pytest.raises(PaginationError):
        count_features(c, f"{BASE}/rest/services/F/S/FeatureServer/0")


def test_catalog_markdown_handles_empty_folder():
    cat = {
        "rest_url": f"{BASE}/rest/services",
        "folders": [{"name": "VACIO", "services": []}],
    }
    md = catalog_to_markdown(cat)
    assert "_Sin servicios indexados._" in md


def test_update_catalog_for_missing_entry_adds_fallback(tmp_path):
    cat = {"folders": [{"name": "OTRO", "services": []}]}
    update_catalog_with_download(
        cat,
        folder="NO_EXISTE",
        service_short="S",
        layer_id=1,
        feature_count=1,
        pagination_strategy="offset",
        formats=["geojson"],
        root_dir=Path("/tmp/x"),
    )
    assert "downloads_without_catalog_entry" in cat
    assert cat["downloads_without_catalog_entry"][0]["service_short"] == "S"


def test_client_retries_on_5xx(httpx_mock):
    httpx_mock.add_response(status_code=503, content=b"")
    httpx_mock.add_response(json={"ok": True})
    with _client() as c:
        data = c.get_json(f"{BASE}/retry-me")
    assert data == {"ok": True}


def test_client_stream(httpx_mock):
    httpx_mock.add_response(content=b'{"type":"FeatureCollection","features":[]}')
    with _client() as c, c.stream(f"{BASE}/something") as resp:
        assert resp.status_code == 200
        # lee algo para drenar el stream
        body = b"".join(resp.iter_bytes())
    assert body.startswith(b"{")
