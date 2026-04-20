"""Logging estructurado con soporte opcional de Rich."""

from __future__ import annotations

import logging
import sys

_CONFIGURED = False


def setup_logging(level: int | str = logging.INFO, *, use_rich: bool = True) -> logging.Logger:
    """Configura el logger raíz del paquete.

    :param level: nivel estándar de ``logging`` (``INFO``, ``DEBUG``, …).
    :param use_rich: si es ``True`` y ``rich`` está disponible, usa el handler
        de Rich. En caso contrario cae a ``StreamHandler`` plano.
    """
    global _CONFIGURED
    logger = logging.getLogger("idep_scraper")
    if _CONFIGURED:
        logger.setLevel(level)
        return logger

    logger.setLevel(level)
    logger.handlers.clear()

    handler: logging.Handler
    if use_rich:
        try:
            from rich.logging import RichHandler

            handler = RichHandler(
                show_time=True,
                show_level=True,
                show_path=False,
                markup=False,
                rich_tracebacks=True,
            )
            handler.setFormatter(logging.Formatter("%(message)s"))
        except ImportError:  # pragma: no cover - rich es dep. declarada
            handler = logging.StreamHandler(sys.stderr)
            handler.setFormatter(
                logging.Formatter("%(asctime)s %(levelname)-8s %(name)s: %(message)s")
            )
    else:
        handler = logging.StreamHandler(sys.stderr)
        handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)-8s %(name)s: %(message)s"))

    logger.addHandler(handler)
    logger.propagate = False
    _CONFIGURED = True
    return logger


def get_logger(name: str | None = None) -> logging.Logger:
    """Obtiene un logger hijo. Siempre bajo el namespace ``idep_scraper``."""
    if name is None or name == "idep_scraper":
        return logging.getLogger("idep_scraper")
    if name.startswith("idep_scraper."):
        return logging.getLogger(name)
    return logging.getLogger(f"idep_scraper.{name}")
