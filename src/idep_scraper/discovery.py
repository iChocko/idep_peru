"""Descubrimiento del catálogo REST del IGN/IDEP.

Funciones clave:

* :func:`list_folders` — carpetas de primer nivel bajo ``/rest/services``.
* :func:`list_services` — servicios (MapServer/FeatureServer/…) dentro de una carpeta.
* :func:`describe_service` — metadatos de un servicio individual (incluye ``layers``).
* :func:`list_layers` — capas (``LayerSummary``) de un servicio.
* :func:`discover_all` — recorrido completo (todas las carpetas, servicios y capas).
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Any
from urllib.parse import quote

from .client import IdepClient
from .logging_utils import get_logger
from .models import (
    DiscoveredLayer,
    DiscoveredService,
    FolderListing,
    LayerDetail,
    ServiceInfo,
)

logger = get_logger(__name__)

FEATURE_TYPES: tuple[str, ...] = ("FeatureServer",)
MAP_TYPES: tuple[str, ...] = ("MapServer",)


def _encode_path(part: str) -> str:
    """URL-encode un segmento preservando ``/`` (por si ``part`` es ``folder/service``)."""
    return quote(part, safe="/")


def list_folders(client: IdepClient) -> FolderListing:
    """Lista carpetas y servicios de la raíz ``/rest/services``."""
    url = client.rest_url
    data = client.get_json(url)
    return FolderListing.model_validate(data)


def list_services(client: IdepClient, folder: str) -> FolderListing:
    """Lista servicios dentro de ``folder``.

    ``folder`` puede contener tildes; se codifica automáticamente.
    """
    url = f"{client.rest_url}/{_encode_path(folder)}"
    data = client.get_json(url)
    return FolderListing.model_validate(data)


def service_url(client: IdepClient, folder: str, service_name: str, service_type: str) -> str:
    """URL canónica de un servicio (``{rest}/<folder>/<name>/<type>``)."""
    short = service_name.rsplit("/", 1)[-1]
    if folder:
        return f"{client.rest_url}/{_encode_path(folder)}/{_encode_path(short)}/{service_type}"
    return f"{client.rest_url}/{_encode_path(short)}/{service_type}"


def describe_service(client: IdepClient, url: str) -> ServiceInfo:
    """Obtiene ``ServiceInfo`` consultando el endpoint del servicio."""
    data = client.get_json(url)
    return ServiceInfo.model_validate(data)


def describe_layer(client: IdepClient, service_url_: str, layer_id: int) -> LayerDetail:
    """Detalle completo (``fields``, ``extent``, …) de una capa."""
    url = f"{service_url_}/{layer_id}"
    data = client.get_json(url)
    return LayerDetail.model_validate(data)


def list_layers(client: IdepClient, service_url_: str) -> list[LayerDetail]:
    """Devuelve ``LayerDetail`` para cada capa del servicio."""
    info = describe_service(client, service_url_)
    details: list[LayerDetail] = []
    for summary in info.layers:
        try:
            details.append(describe_layer(client, service_url_, summary.id))
        except Exception as exc:
            logger.warning(
                "No se pudo describir capa id=%s en %s: %s", summary.id, service_url_, exc
            )
    return details


def _walk_folders(client: IdepClient, folder: str = "") -> Iterable[tuple[str, FolderListing]]:
    """Itera recursivamente sobre carpetas y subcarpetas."""
    listing = list_folders(client) if folder == "" else list_services(client, folder)
    yield folder, listing
    for child in listing.folders:
        # El API devuelve subcarpetas como ``padre/hija`` o sólo ``hija``.
        sub = child if child.startswith(folder + "/") or folder == "" else f"{folder}/{child}"
        yield from _walk_folders(client, sub)


def discover_all(
    client: IdepClient,
    *,
    only_types: tuple[str, ...] = FEATURE_TYPES,
    include_layers: bool = True,
) -> dict[str, Any]:
    """Recorre todo el directorio REST y devuelve un inventario serializable.

    :param only_types: tipos de servicio a incluir entre los que exponen capas.
        Por defecto sólo ``FeatureServer``. Pasa
        ``("FeatureServer", "MapServer")`` para incluir también los MapServer.
    :param include_layers: si ``True``, consulta cada servicio para obtener
        el detalle de sus capas. Para un simple inventario rápido, usa ``False``.
    """
    inventory: dict[str, Any] = {
        "base_url": client.base_url,
        "rest_url": client.rest_url,
        "folders": [],
    }
    for folder, listing in _walk_folders(client):
        if folder == "":
            # La raíz también puede publicar servicios sueltos.
            services = [s for s in listing.services if s.type in only_types]
            inventory["root_services"] = [
                _build_discovered(client, "", s).model_dump() for s in services
            ]
            inventory["folders"] = [{"name": f, "services": []} for f in listing.folders]
            continue

        entry = next((f for f in inventory["folders"] if f["name"] == folder), None)
        if entry is None:
            entry = {"name": folder, "services": []}
            inventory["folders"].append(entry)

        for svc in listing.services:
            if svc.type not in only_types:
                continue
            discovered = _build_discovered(client, folder, svc)
            svc_payload: dict[str, Any] = discovered.model_dump()
            if include_layers:
                try:
                    info = describe_service(client, discovered.url)
                    svc_payload["service_info"] = info.model_dump(by_alias=True)
                    svc_payload["layers"] = [
                        _build_discovered_layer(discovered, layer).model_dump()
                        for layer in info.layers
                    ]
                except Exception as exc:
                    logger.warning("No se pudo describir servicio %s: %s", discovered.url, exc)
                    svc_payload["layers"] = []
                    svc_payload["error"] = str(exc)
            entry["services"].append(svc_payload)
    return inventory


def _build_discovered(client: IdepClient, folder: str, svc: Any) -> DiscoveredService:
    short_name = svc.short_name if hasattr(svc, "short_name") else svc.name.rsplit("/", 1)[-1]
    return DiscoveredService(
        folder=folder,
        name=svc.name,
        short_name=short_name,
        type=svc.type,
        url=service_url(client, folder, svc.name, svc.type),
    )


def _build_discovered_layer(service: DiscoveredService, layer: Any) -> DiscoveredLayer:
    return DiscoveredLayer(
        service=service,
        id=layer.id,
        name=layer.name,
        geometry_type=getattr(layer, "geometry_type", None),
        type=getattr(layer, "type", None),
        url=f"{service.url}/{layer.id}",
    )
