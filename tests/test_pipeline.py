"""Tests de integración del pipeline completo (sin red)."""

from __future__ import annotations

import json
import re
from pathlib import Path

from idep_scraper.client import IdepClient
from idep_scraper.config import ScraperConfig
from idep_scraper.models import DiscoveredService
from idep_scraper.pipeline import plan_pull, pull_layer
from idep_scraper.state import StateStore

BASE = "https://www.idep.gob.pe/geoportal"
SVC_URL = f"{BASE}/rest/services/DATOS_GEOESPACIALES/PER%C3%9A_500K/FeatureServer"


def _svc() -> DiscoveredService:
    return DiscoveredService(
        folder="DATOS_GEOESPACIALES",
        name="DATOS_GEOESPACIALES/PERÚ_500K",
        short_name="PERÚ_500K",
        type="FeatureServer",
        url=SVC_URL,
    )


def test_plan_pull_dry_run_paths(tmp_path, peru500k_layer3_payload):
    from idep_scraper.models import LayerDetail

    layer = LayerDetail.model_validate(peru500k_layer3_payload)
    config = ScraperConfig(out_dir=tmp_path, dry_run=True)
    paths = plan_pull(_svc(), layer, ["geojson", "gpkg"], config)
    assert "datos_geoespaciales" in str(paths.root)
    assert "peru_500k" in str(paths.root)
    assert paths.root.name == "3_volcan"


def test_pull_layer_full_flow(
    tmp_path,
    httpx_mock,
    peru500k_layer3_payload,
    peru500k_layer3_query_geojson,
):
    # describe_layer
    httpx_mock.add_response(url=f"{SVC_URL}/3?f=json", json=peru500k_layer3_payload)
    # count_features
    httpx_mock.add_response(
        url=re.compile(r".*/FeatureServer/3/query\?.*returnCountOnly=true.*"),
        json={"count": 12},
    )
    # query geojson (una página)
    httpx_mock.add_response(
        url=re.compile(r".*/FeatureServer/3/query\?.*resultOffset=0.*"),
        json=peru500k_layer3_query_geojson,
    )

    config = ScraperConfig(
        base_url=BASE,
        rate=1000.0,
        out_dir=tmp_path,
        state_path=tmp_path / "state.sqlite",
    )
    with IdepClient(config) as client, StateStore(config.state_path) as state:
        result = pull_layer(
            client,
            _svc(),
            3,
            formats=["geojson", "gpkg"],
            config=config,
            state=state,
        )
        assert result.feature_count == 12
        assert result.pagination_strategy == "offset"
        assert result.paths.geojson.exists()
        assert result.paths.gpkg.exists()
        metadata = json.loads(result.paths.metadata.read_text(encoding="utf-8"))
        assert metadata["output"]["feature_count"] == 12
        assert metadata["attribution"].startswith("© Instituto")
        assert state.is_done("DATOS_GEOESPACIALES", "PERÚ_500K", 3, ["geojson", "gpkg"])


def test_pull_layer_dry_run_no_writes(tmp_path, httpx_mock, peru500k_layer3_payload):
    httpx_mock.add_response(url=f"{SVC_URL}/3?f=json", json=peru500k_layer3_payload)
    config = ScraperConfig(base_url=BASE, rate=1000.0, out_dir=tmp_path, dry_run=True)
    with IdepClient(config) as client:
        result = pull_layer(client, _svc(), 3, formats=["geojson"], config=config)
    assert result.dry_run
    assert not result.paths.geojson.exists()
    assert not list(Path(tmp_path).rglob("features.geojson"))


def test_pull_layer_respects_max_features(tmp_path, httpx_mock, peru500k_layer3_payload):
    httpx_mock.add_response(url=f"{SVC_URL}/3?f=json", json=peru500k_layer3_payload)
    httpx_mock.add_response(
        url=re.compile(r".*/FeatureServer/3/query\?.*returnCountOnly=true.*"),
        json={"count": 25000},
    )
    config = ScraperConfig(
        base_url=BASE,
        rate=1000.0,
        out_dir=tmp_path,
        state_path=tmp_path / "state.sqlite",
        max_features=20_000,
    )
    with IdepClient(config) as client, StateStore(config.state_path) as state:
        result = pull_layer(
            client,
            _svc(),
            3,
            formats=["geojson", "gpkg"],
            config=config,
            state=state,
        )
    assert result.skipped
    assert result.feature_count == 25000
    assert "skipped-too-large" in result.pagination_strategy
    assert not result.paths.geojson.exists()
