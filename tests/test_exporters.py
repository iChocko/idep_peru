"""Tests de exportadores, metadata y catálogo."""

from __future__ import annotations

import json
from pathlib import Path

from idep_scraper.catalog import (
    catalog_to_markdown,
    load_catalog,
    save_catalog,
    update_catalog_with_download,
)
from idep_scraper.exporters import (
    GeoJSONExporter,
    GeoPackageExporter,
    is_ogr2ogr_available,
)
from idep_scraper.metadata import LayerPaths, build_metadata, slugify, write_metadata
from idep_scraper.models import DiscoveredService, LayerDetail
from idep_scraper.state import StateStore


def test_slugify_strips_accents_and_symbols():
    assert slugify("PERÚ_500K") == "peru_500k"
    assert slugify("Volcán — IGN") == "volcan_ign"
    assert slugify("   ") == "layer"


def test_geojson_exporter_streaming(tmp_path, peru500k_layer3_query_geojson):
    out = tmp_path / "features.geojson"
    exporter = GeoJSONExporter(out, crs="EPSG:4326")
    total = exporter.write(iter([peru500k_layer3_query_geojson]))
    assert total == 12
    data = json.loads(out.read_text(encoding="utf-8"))
    assert data["type"] == "FeatureCollection"
    assert data["crs"]["properties"]["name"] == "EPSG:4326"
    assert len(data["features"]) == 12


def test_geojson_exporter_converts_esri(tmp_path):
    esri_payload = {
        "geometryType": "esriGeometryPoint",
        "features": [
            {"attributes": {"OBJECTID": 1, "NAME": "A"}, "geometry": {"x": 1.0, "y": 2.0}},
            {"attributes": {"OBJECTID": 2, "NAME": "B"}, "geometry": {"x": 3.0, "y": 4.0}},
        ],
    }
    out = tmp_path / "features.geojson"
    GeoJSONExporter(out).write([esri_payload])
    data = json.loads(out.read_text(encoding="utf-8"))
    assert data["features"][0]["geometry"] == {"type": "Point", "coordinates": [1.0, 2.0]}
    assert data["features"][1]["properties"]["NAME"] == "B"


def test_geopackage_exporter(tmp_path, peru500k_layer3_query_geojson):
    geojson = tmp_path / "features.geojson"
    GeoJSONExporter(geojson).write([peru500k_layer3_query_geojson])
    gpkg = tmp_path / "features.gpkg"
    count = GeoPackageExporter(gpkg, layer_name="volcan").write_from_geojson(geojson)
    assert count == 12
    assert gpkg.exists()


def test_metadata_build(tmp_path, peru500k_layer3_payload):
    layer = LayerDetail.model_validate(peru500k_layer3_payload)
    svc = DiscoveredService(
        folder="DATOS_GEOESPACIALES",
        name="DATOS_GEOESPACIALES/PERÚ_500K",
        short_name="PERÚ_500K",
        type="FeatureServer",
        url="https://www.idep.gob.pe/geoportal/rest/services/DATOS_GEOESPACIALES/PER%C3%9A_500K/FeatureServer",
    )
    paths = LayerPaths.build(tmp_path, svc.folder, svc.short_name, layer)
    metadata = build_metadata(
        service=svc,
        layer=layer,
        source_url=f"{svc.url}/{layer.id}",
        feature_count=12,
        pagination_strategy="offset",
        out_sr=4326,
        formats=["geojson", "gpkg"],
        paths=paths,
    )
    out = paths.metadata
    write_metadata(out, metadata)
    parsed = json.loads(out.read_text(encoding="utf-8"))
    assert parsed["output"]["feature_count"] == 12
    assert parsed["attribution"].startswith("© Instituto Geográfico Nacional")
    assert parsed["source"]["service_short_name"] == "PERÚ_500K"
    assert parsed["source"]["source_url"].endswith("/FeatureServer/3")


def test_catalog_roundtrip_and_markdown(tmp_path):
    cat = {
        "base_url": "https://www.idep.gob.pe/geoportal",
        "rest_url": "https://www.idep.gob.pe/geoportal/rest/services",
        "folders": [
            {
                "name": "DATOS_GEOESPACIALES",
                "services": [
                    {
                        "folder": "DATOS_GEOESPACIALES",
                        "name": "DATOS_GEOESPACIALES/PERÚ_500K",
                        "short_name": "PERÚ_500K",
                        "type": "FeatureServer",
                        "url": "https://x/FeatureServer",
                        "layers": [
                            {
                                "id": 3,
                                "name": "Volcán",
                                "geometry_type": "esriGeometryPoint",
                                "url": "https://x/FeatureServer/3",
                            }
                        ],
                    }
                ],
            }
        ],
    }
    path = tmp_path / "catalog.json"
    save_catalog(path, cat)
    loaded = load_catalog(path)
    assert loaded["folders"][0]["name"] == "DATOS_GEOESPACIALES"
    md = catalog_to_markdown(loaded)
    assert "DATOS_GEOESPACIALES" in md
    assert "`PERÚ_500K`" in md
    assert "Volcán" in md


def test_catalog_update_with_download(tmp_path):
    cat = {
        "folders": [
            {
                "name": "X",
                "services": [
                    {
                        "short_name": "S",
                        "name": "X/S",
                        "layers": [{"id": 1, "name": "L"}],
                    }
                ],
            }
        ]
    }
    update_catalog_with_download(
        cat,
        folder="X",
        service_short="S",
        layer_id=1,
        feature_count=10,
        pagination_strategy="offset",
        formats=["geojson"],
        root_dir=Path("/tmp/x"),
    )
    assert cat["folders"][0]["services"][0]["layers"][0]["download"]["feature_count"] == 10


def test_state_store(tmp_path):
    path = tmp_path / "state.sqlite"
    with StateStore(path) as store:
        jid = store.upsert_running("F", "S", 1, ["geojson", "gpkg"])
        assert jid > 0
        assert not store.is_done("F", "S", 1, ["geojson", "gpkg"])
        store.mark_done(jid, feature_count=5, root_dir=Path("/tmp"), pagination="offset")
        assert store.is_done("F", "S", 1, ["geojson", "gpkg"])


def test_shapefile_optional(tmp_path, peru500k_layer3_query_geojson):
    if not is_ogr2ogr_available():
        # Entorno sin GDAL: sólo aseguramos que la bandera dice False.
        assert is_ogr2ogr_available() is False
        return
    from idep_scraper.exporters.shapefile import ShapefileExporter

    geojson = tmp_path / "features.geojson"
    GeoJSONExporter(geojson).write([peru500k_layer3_query_geojson])
    shp = tmp_path / "features.shp"
    ShapefileExporter(shp).write_from_geojson(geojson)
    assert shp.exists()
