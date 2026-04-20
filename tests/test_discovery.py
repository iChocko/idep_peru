"""Tests del módulo ``discovery``."""

from __future__ import annotations

from idep_scraper.client import IdepClient
from idep_scraper.config import ScraperConfig
from idep_scraper.discovery import (
    describe_service,
    discover_all,
    list_folders,
    list_services,
    service_url,
)

BASE = "https://www.idep.gob.pe/geoportal"
REST = f"{BASE}/rest/services"


def _make_client(rate: float = 1000.0) -> IdepClient:
    return IdepClient(ScraperConfig(base_url=BASE, rate=rate))


def test_list_folders(httpx_mock, root_services_payload):
    httpx_mock.add_response(url=REST + "?f=json", json=root_services_payload)
    with _make_client() as client:
        listing = list_folders(client)
    assert "DATOS_GEOESPACIALES" in listing.folders
    assert len(listing.folders) == 7
    assert listing.services == []


def test_list_services_in_folder(httpx_mock, folder_services_payload):
    httpx_mock.add_response(url=f"{REST}/DATOS_GEOESPACIALES?f=json", json=folder_services_payload)
    with _make_client() as client:
        listing = list_services(client, "DATOS_GEOESPACIALES")
    types = {s.type for s in listing.services}
    assert {"FeatureServer", "MapServer", "GPServer"}.issubset(types)
    assert listing.services[0].short_name == "PERÚ_500K"


def test_service_url_encodes_tildes():
    with _make_client() as client:
        url = service_url(
            client, "DATOS_GEOESPACIALES", "DATOS_GEOESPACIALES/PERÚ_500K", "FeatureServer"
        )
    assert "PER%C3%9A_500K" in url
    assert url.endswith("/FeatureServer")


def test_describe_service(httpx_mock, peru500k_service_payload):
    url = f"{REST}/DATOS_GEOESPACIALES/PER%C3%9A_500K/FeatureServer"
    httpx_mock.add_response(url=url + "?f=json", json=peru500k_service_payload)
    with _make_client() as client:
        info = describe_service(client, url)
    assert info.max_record_count == 1000
    assert len(info.layers) == 4
    assert info.layers[3].name == "Volcán"


def test_discover_all_feature_only(
    httpx_mock,
    root_services_payload,
    folder_services_payload,
    peru500k_service_payload,
    peru500k_layer3_detail_payload_noop=None,
):
    # Raíz + una carpeta con servicios + describe para el único FeatureServer
    httpx_mock.add_response(url=REST + "?f=json", json=root_services_payload)
    for folder in [
        "DATOS_GEOESPACIALES",
        "IMAGENES",
        "INSTITUCIONALES",
        "MAPA_BASE",
        "PROYECTOS_ESPECIALES",
        "SERVICIOS_IGN",
        "Utilities",
    ]:
        payload = (
            folder_services_payload
            if folder == "DATOS_GEOESPACIALES"
            else {"currentVersion": 11.2, "folders": [], "services": []}
        )
        httpx_mock.add_response(url=f"{REST}/{folder}?f=json", json=payload)
    httpx_mock.add_response(
        url=f"{REST}/DATOS_GEOESPACIALES/PER%C3%9A_500K/FeatureServer?f=json",
        json=peru500k_service_payload,
    )

    with _make_client() as client:
        catalog = discover_all(client, include_layers=True)
    datos = next(f for f in catalog["folders"] if f["name"] == "DATOS_GEOESPACIALES")
    # Sólo FeatureServer, no MapServer ni GPServer
    assert len(datos["services"]) == 1
    svc = datos["services"][0]
    assert svc["type"] == "FeatureServer"
    assert len(svc["layers"]) == 4
    # Y la URL incluye el encoding de la tilde
    assert "PER%C3%9A_500K" in svc["url"]
