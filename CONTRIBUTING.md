# Guía para colaborar

¡Gracias por tu interés en mejorar `idep-peru-scraper`! Este proyecto es un
cliente abierto para las APIs públicas del IGN/IDEP y se beneficia mucho de las
contribuciones de la comunidad.

## Antes de empezar

1. Lee el [NOTICE.md](NOTICE.md) y entiende la distinción entre la licencia del
   **código** (MIT) y la propiedad de los **datos** (IGN/IDEP).
2. Revisa los *issues* abiertos para ver si tu idea ya está siendo discutida.
3. Para cambios grandes, abre primero un *issue* describiendo la propuesta.

## Entorno de desarrollo

Requisitos:

- Python 3.11 o superior.
- [`uv`](https://docs.astral.sh/uv/) (recomendado) o `pip` con un *virtualenv*.
- Opcional: `GDAL` / `ogr2ogr` si deseas trabajar el exportador a Shapefile.

Instalación:

```bash
git clone https://github.com/iChocko/idep_peru.git
cd idep_peru
uv sync --extra dev
uv run pre-commit install
```

## Flujo de trabajo

1. Crea una rama a partir de `main`:
   ```bash
   git checkout -b feat/mi-cambio
   ```
2. Haz cambios pequeños y atómicos.
3. Ejecuta localmente:
   ```bash
   uv run ruff check .
   uv run ruff format --check .
   uv run mypy src/
   uv run pytest
   ```
4. Commits en formato [Conventional Commits](https://www.conventionalcommits.org/es/v1.0.0/)
   (`feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`).
5. Abre un *pull request* contra `main` con una descripción clara.

## Estilo y convenciones

- Identificadores en **inglés** (`fetch_layer`, `FeatureServer`).
- Documentación y mensajes orientados al usuario en **español**.
- Docstrings en formato Google o *reStructuredText*, lo que sea consistente con
  el módulo modificado.
- Mantén la cobertura ≥ 80 % en los módulos puros (`discovery`, `pagination`,
  `metadata`, `catalog`, `state`).
- No introduzcas dependencias nuevas sin justificarlo en el *pull request*.

## Tests en vivo

Los tests marcados con `@pytest.mark.live` contactan la API real del IGN/IDEP
y están desactivados por defecto. Para ejecutarlos:

```bash
uv run pytest -m live
```

Úsalos con moderación y respetando los límites de tasa (`--rate`).

## Reportar bugs

Al abrir un *issue* de bug incluye:

- Versión de `idep-peru-scraper` (`idep-scraper --version`).
- Sistema operativo y versión de Python.
- Comando ejecutado y salida completa (puedes redactar rutas sensibles).
- URL del servicio/capa afectada, si aplica.

## Código de conducta

Al participar en este proyecto aceptas cumplir el
[Código de Conducta](CODE_OF_CONDUCT.md).
