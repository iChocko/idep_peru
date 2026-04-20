"""Fixtures compartidas para la suite de tests."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

FIXTURES = Path(__file__).parent / "fixtures"


def load_fixture(name: str) -> dict[str, Any]:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


@pytest.fixture()
def root_services_payload() -> dict[str, Any]:
    return load_fixture("root_services.json")


@pytest.fixture()
def folder_services_payload() -> dict[str, Any]:
    return load_fixture("folder_datos_geoespaciales.json")


@pytest.fixture()
def peru500k_service_payload() -> dict[str, Any]:
    return load_fixture("peru500k_featureserver.json")


@pytest.fixture()
def peru500k_layer3_payload() -> dict[str, Any]:
    return load_fixture("peru500k_layer3_detail.json")


@pytest.fixture()
def peru500k_layer3_count_payload() -> dict[str, Any]:
    return load_fixture("peru500k_layer3_count.json")


@pytest.fixture()
def peru500k_layer3_query_geojson() -> dict[str, Any]:
    return load_fixture("peru500k_layer3_query_geojson.json")
