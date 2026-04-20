"""idep-peru-scraper: cliente público para el geoportal IDEP del IGN (Perú).

Los datos descargados son propiedad del **Instituto Geográfico Nacional del
Perú (IGN)** y se distribuyen a través de la **Infraestructura de Datos
Espaciales del Perú (IDEP)**. Este paquete es solamente una herramienta
cliente: no redistribuye los datos y no modifica su contenido.
"""

from __future__ import annotations

__all__ = ["ATTRIBUTION", "__version__"]

__version__ = "0.1.0"

ATTRIBUTION = (
    "© Instituto Geográfico Nacional del Perú (IGN) — "
    "Datos obtenidos vía IDEP (https://www.idep.gob.pe)"
)
