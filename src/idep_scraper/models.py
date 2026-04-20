"""Modelos Pydantic que representan las entidades descubiertas en el API REST.

Intencionalmente permisivos (``extra='ignore'``, casi todos los campos
opcionales) porque el ArcGIS REST responde con variaciones mínimas entre
versiones y servicios.
"""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

SupportedType = Literal[
    "MapServer",
    "FeatureServer",
    "ImageServer",
    "GPServer",
    "GeocodeServer",
    "GeometryServer",
    "SceneServer",
    "VectorTileServer",
]


class ArcGISModel(BaseModel):
    """Modelo base con ``extra='ignore'`` para sobrevivir cambios del API."""

    model_config = ConfigDict(extra="ignore", populate_by_name=True, arbitrary_types_allowed=True)


class ServiceRef(ArcGISModel):
    """Referencia a un servicio tal como aparece en una carpeta."""

    name: str
    type: str

    @property
    def folder(self) -> str:
        """Nombre de la carpeta implícito en ``name`` (vacío si es raíz)."""
        return self.name.rsplit("/", 1)[0] if "/" in self.name else ""

    @property
    def short_name(self) -> str:
        """Último segmento de ``name``."""
        return self.name.rsplit("/", 1)[-1]


class FolderListing(ArcGISModel):
    """Respuesta de ``/rest/services?f=json`` o de una carpeta específica."""

    current_version: float | None = Field(default=None, alias="currentVersion")
    folders: list[str] = Field(default_factory=list)
    services: list[ServiceRef] = Field(default_factory=list)
    folder_detail: dict[str, Any] | None = Field(default=None, alias="folderDetail")


class LayerField(ArcGISModel):
    """Campo de una capa."""

    name: str
    type: str
    alias: str | None = None
    sql_type: str | None = Field(default=None, alias="sqlType")
    length: int | None = None
    domain: dict[str, Any] | None = None
    nullable: bool | None = None
    default_value: Any | None = Field(default=None, alias="defaultValue")


class Extent(ArcGISModel):
    xmin: float | None = None
    ymin: float | None = None
    xmax: float | None = None
    ymax: float | None = None
    spatial_reference: dict[str, Any] | None = Field(default=None, alias="spatialReference")


class LayerSummary(ArcGISModel):
    """Resumen de capa proveniente del *service listing*."""

    id: int
    name: str
    type: str | None = None
    parent_layer_id: int | None = Field(default=None, alias="parentLayerId")
    default_visibility: bool | None = Field(default=None, alias="defaultVisibility")
    sub_layer_ids: list[int] | None = Field(default=None, alias="subLayerIds")
    min_scale: float | None = Field(default=None, alias="minScale")
    max_scale: float | None = Field(default=None, alias="maxScale")
    geometry_type: str | None = Field(default=None, alias="geometryType")


class LayerDetail(ArcGISModel):
    """Detalle completo de una capa (``/FeatureServer/{id}?f=json``)."""

    id: int
    name: str
    type: str | None = None
    geometry_type: str | None = Field(default=None, alias="geometryType")
    description: str | None = None
    copyright_text: str | None = Field(default=None, alias="copyrightText")
    display_field: str | None = Field(default=None, alias="displayField")
    min_scale: float | None = Field(default=None, alias="minScale")
    max_scale: float | None = Field(default=None, alias="maxScale")
    extent: Extent | None = None
    fields: list[LayerField] = Field(default_factory=list)
    object_id_field: str | None = Field(default=None, alias="objectIdField")
    global_id_field: str | None = Field(default=None, alias="globalIdField")
    max_record_count: int | None = Field(default=None, alias="maxRecordCount")
    supports_pagination: bool | None = Field(default=None, alias="supportsPagination")
    supported_query_formats: str | None = Field(default=None, alias="supportedQueryFormats")
    capabilities: str | None = None


class ServiceInfo(ArcGISModel):
    """Respuesta de un endpoint de servicio (``/<Service>/<Type>?f=json``)."""

    current_version: float | None = Field(default=None, alias="currentVersion")
    service_description: str | None = Field(default=None, alias="serviceDescription")
    map_name: str | None = Field(default=None, alias="mapName")
    description: str | None = None
    copyright_text: str | None = Field(default=None, alias="copyrightText")
    supports_pagination: bool | None = Field(default=None, alias="supportsPagination")
    max_record_count: int | None = Field(default=None, alias="maxRecordCount")
    capabilities: str | None = None
    supported_export_formats: str | None = Field(default=None, alias="supportedExportFormats")
    spatial_reference: dict[str, Any] | None = Field(default=None, alias="spatialReference")
    initial_extent: Extent | None = Field(default=None, alias="initialExtent")
    full_extent: Extent | None = Field(default=None, alias="fullExtent")
    layers: list[LayerSummary] = Field(default_factory=list)
    tables: list[LayerSummary] = Field(default_factory=list)


class DiscoveredService(BaseModel):
    """Servicio localizado con URL resuelta."""

    model_config = ConfigDict(extra="ignore")

    folder: str
    name: str
    short_name: str
    type: str
    url: str


class DiscoveredLayer(BaseModel):
    """Capa localizada (combinación de servicio + ``LayerSummary``)."""

    model_config = ConfigDict(extra="ignore")

    service: DiscoveredService
    id: int
    name: str
    geometry_type: str | None = None
    type: str | None = None
    url: str
