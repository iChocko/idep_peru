"""Cliente HTTP respetuoso para la API REST del IGN/IDEP.

Combina:

* ``httpx.Client`` con HTTP/2 y timeouts configurables.
* ``tenacity`` para reintentos exponenciales en errores transitorios.
* *Token bucket* thread-safe para limitar la tasa de requests por host.
* User-Agent descriptivo y respeto de variables de proxy del entorno.
"""

from __future__ import annotations

import threading
import time
from collections.abc import Iterator
from contextlib import contextmanager
from typing import Any

import httpx
from tenacity import (
    RetryError,
    retry,
    retry_if_exception_type,
    stop_after_attempt,
    wait_exponential,
    wait_random,
)

from .config import ScraperConfig
from .logging_utils import get_logger

logger = get_logger(__name__)

RETRYABLE_STATUS = {408, 425, 429, 500, 502, 503, 504}


class TokenBucket:
    """Token bucket simple para *rate limiting* por cliente.

    :param rate: tokens generados por segundo.
    :param capacity: capacidad máxima (por defecto igual al rate, ráfagas de 1 s).
    """

    def __init__(self, rate: float, capacity: float | None = None) -> None:
        if rate <= 0:
            raise ValueError("rate debe ser > 0")
        self.rate = rate
        self.capacity = capacity if capacity is not None else max(rate, 1.0)
        self._tokens = self.capacity
        self._last = time.monotonic()
        self._lock = threading.Lock()

    def acquire(self, amount: float = 1.0) -> None:
        """Bloquea hasta que haya ``amount`` tokens disponibles."""
        while True:
            with self._lock:
                now = time.monotonic()
                elapsed = now - self._last
                self._last = now
                self._tokens = min(self.capacity, self._tokens + elapsed * self.rate)
                if self._tokens >= amount:
                    self._tokens -= amount
                    return
                missing = amount - self._tokens
                wait = missing / self.rate
            time.sleep(wait)


class IdepClient:
    """Wrapper de ``httpx.Client`` con reintentos y *rate limit*.

    Uso::

        with IdepClient(config) as client:
            data = client.get_json(client.rest_url, params={"f": "json"})
    """

    def __init__(
        self,
        config: ScraperConfig | None = None,
        *,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        self.config = config or ScraperConfig()
        self._bucket = TokenBucket(self.config.rate)
        self._client = httpx.Client(
            timeout=httpx.Timeout(self.config.timeout, connect=min(self.config.timeout, 15.0)),
            http2=True,
            follow_redirects=True,
            headers={
                "User-Agent": self.config.user_agent,
                "Accept": "application/json, */*;q=0.8",
                "Accept-Language": "es-PE,es;q=0.9,en;q=0.7",
            },
            transport=transport,
        )

    # ---- lifecycle ---------------------------------------------------
    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> IdepClient:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    # ---- URLs convenientes -------------------------------------------
    @property
    def base_url(self) -> str:
        return self.config.base_url

    @property
    def rest_url(self) -> str:
        return self.config.rest_url

    # ---- requests ----------------------------------------------------
    def get_json(self, url: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        """``GET url`` pidiendo ``f=json`` (si no se forzó otro valor)."""
        merged = {"f": "json"}
        if params:
            merged.update({k: v for k, v in params.items() if v is not None})
        return self._request_json("GET", url, params=merged)

    def post_json(self, url: str, data: dict[str, Any]) -> dict[str, Any]:
        """``POST url`` pidiendo ``f=json`` (si no se forzó otro valor)."""
        merged = {"f": "json"}
        merged.update({k: v for k, v in data.items() if v is not None})
        return self._request_json("POST", url, data=merged)

    @contextmanager
    def stream(self, url: str, params: dict[str, Any] | None = None) -> Iterator[httpx.Response]:
        """Abre una respuesta *streaming* (útil para GeoJSON grande)."""
        self._bucket.acquire()
        with self._client.stream("GET", url, params=params) as resp:
            resp.raise_for_status()
            yield resp

    # ---- internals ---------------------------------------------------
    def _request_json(
        self,
        method: str,
        url: str,
        *,
        params: dict[str, Any] | None = None,
        data: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        try:
            return self._retrying_request(method, url, params=params, data=data)
        except RetryError as exc:
            last = exc.last_attempt.exception()
            raise (last or exc) from exc

    @retry(
        reraise=False,
        stop=stop_after_attempt(5),
        wait=wait_exponential(multiplier=0.5, min=0.5, max=30) + wait_random(0, 1),
        retry=retry_if_exception_type((httpx.TransportError, httpx.HTTPStatusError)),
    )
    def _retrying_request(
        self,
        method: str,
        url: str,
        *,
        params: dict[str, Any] | None,
        data: dict[str, Any] | None,
    ) -> dict[str, Any]:
        self._bucket.acquire()
        logger.debug("HTTP %s %s params=%s", method, url, params)
        if method == "GET":
            resp = self._client.get(url, params=params)
        else:
            resp = self._client.post(url, data=data)
        if resp.status_code in RETRYABLE_STATUS:
            logger.warning("Status %s reintentable en %s", resp.status_code, url)
            resp.raise_for_status()
        resp.raise_for_status()
        try:
            payload = resp.json()
        except ValueError as exc:
            raise ValueError(f"Respuesta no-JSON desde {url}: {resp.text[:200]}") from exc
        if isinstance(payload, dict) and isinstance(payload.get("error"), dict):
            err = payload["error"]
            msg = err.get("message") or err.get("details") or "Error ArcGIS REST desconocido"
            raise ArcGISError(f"{msg} (url={url})", payload=err)
        return payload


class ArcGISError(RuntimeError):
    """Error lógico devuelto por el servidor ArcGIS REST (HTTP 200 con ``error``)."""

    def __init__(self, message: str, *, payload: dict[str, Any] | None = None) -> None:
        super().__init__(message)
        self.payload = payload or {}
