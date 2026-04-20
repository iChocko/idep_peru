"""Configuración global del scraper.

Valores por defecto pensados para ser respetuosos con el portal IDEP. Se
pueden sobreescribir vía variables de entorno o *flags* de la CLI:

- ``IDEP_BASE_URL``      (default: https://www.idep.gob.pe/geoportal)
- ``IDEP_RATE``          (default: 5.0 req/s por host)
- ``IDEP_CONCURRENCY``   (default: 4)
- ``IDEP_TIMEOUT``       (default: 60.0 segundos)
- ``IDEP_USER_AGENT``    (default: idep-peru-scraper/<version>)
- ``HTTPS_PROXY`` / ``HTTP_PROXY``  (respetados automáticamente por httpx)
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

from . import __version__

DEFAULT_BASE_URL = "https://www.idep.gob.pe/geoportal"
DEFAULT_USER_AGENT = f"idep-peru-scraper/{__version__} (+https://github.com/iChocko/idep_peru)"
DEFAULT_RATE = 5.0
DEFAULT_CONCURRENCY = 4
DEFAULT_TIMEOUT = 60.0
DEFAULT_PAGE_SIZE = 1000  # maxRecordCount típico
DEFAULT_OID_BATCH_SIZE = 500
OID_RANGE_FALLBACK_THRESHOLD = 50_000
DEFAULT_OUT_SR = 4326


def _env_float(name: str, default: float) -> float:
    raw = os.environ.get(name)
    if raw is None or raw.strip() == "":
        return default
    try:
        return float(raw)
    except ValueError:
        return default


def _env_int(name: str, default: int) -> int:
    raw = os.environ.get(name)
    if raw is None or raw.strip() == "":
        return default
    try:
        return int(raw)
    except ValueError:
        return default


@dataclass(slots=True)
class ScraperConfig:
    """Configuración resuelta del scraper."""

    base_url: str = field(
        default_factory=lambda: os.environ.get("IDEP_BASE_URL", DEFAULT_BASE_URL).rstrip("/")
    )
    user_agent: str = field(
        default_factory=lambda: os.environ.get("IDEP_USER_AGENT", DEFAULT_USER_AGENT)
    )
    rate: float = field(default_factory=lambda: _env_float("IDEP_RATE", DEFAULT_RATE))
    concurrency: int = field(
        default_factory=lambda: _env_int("IDEP_CONCURRENCY", DEFAULT_CONCURRENCY)
    )
    timeout: float = field(default_factory=lambda: _env_float("IDEP_TIMEOUT", DEFAULT_TIMEOUT))
    page_size: int = field(default_factory=lambda: _env_int("IDEP_PAGE_SIZE", DEFAULT_PAGE_SIZE))
    out_sr: int = field(default_factory=lambda: _env_int("IDEP_OUT_SR", DEFAULT_OUT_SR))
    out_dir: Path = field(default_factory=lambda: Path(os.environ.get("IDEP_OUT_DIR", "./data")))
    state_path: Path = field(
        default_factory=lambda: Path(os.environ.get("IDEP_STATE_PATH", "./state.sqlite"))
    )
    force: bool = False
    dry_run: bool = False
    keep_raw: bool = False
    max_features: int | None = None

    @property
    def rest_url(self) -> str:
        """URL base del directorio REST."""
        return f"{self.base_url}/rest/services"
