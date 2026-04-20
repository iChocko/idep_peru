# Preguntas frecuentes

## ¿Puedo redistribuir los datos descargados?

Los datos son propiedad del **Instituto Geográfico Nacional del Perú (IGN)**
y se distribuyen a través de la IDEP (<https://www.idep.gob.pe/>). Antes de
redistribuirlos, revisa los términos de uso del portal y atribuye
correctamente la fuente. El código de este repositorio (MIT) **no** otorga
derechos sobre los datos. Consulta [`NOTICE.md`](../NOTICE.md) para el
detalle.

## ¿Por qué algunos nombres tienen tildes (`PERÚ_500K`, `LÍMITES`)?

Así los publica el propio IGN/IDEP. El scraper URL-encodea automáticamente
los caracteres no-ASCII al construir las URLs. Cuando los uses en la CLI,
recuerda entrecomillar:

```bash
--service "PERÚ_500K"
```

La ruta en disco se genera en `snake_case` ASCII (`peru_500k`). La URL
original se preserva en `metadata.json` bajo `source_url`.

## ¿Por qué no usan WFS?

El endpoint WFS del geoportal responde HTTP 400 con `UnsupportedService`.
Por eso usamos **FeatureServer** (API REST de ArcGIS), que sí está activo
y soporta paginación, `outFields`, filtros `where`, etc.

## ¿Qué pasa si una capa tiene > 50 000 features?

`choose_strategy_and_iterate` detecta el volumen mediante
`returnCountOnly=true` y, si supera el umbral (`OID_RANGE_FALLBACK_THRESHOLD`,
default 50 000), pide el listado de `objectIds` y consulta por rangos
(`OBJECTID BETWEEN lo AND hi`). También cae a esa estrategia si detecta
`exceededTransferLimit=true` en tres páginas consecutivas.

## ¿Cómo limito la tasa de requests?

Con el *flag* `--rate` o la variable `IDEP_RATE`. El default es 5 req/s
por host. **No implementamos ni implementaremos técnicas de *bypass* de
*rate limits*.**

## ¿Puedo usar un proxy corporativo?

Sí. Respeta `HTTPS_PROXY`/`HTTP_PROXY` del entorno (comportamiento
estándar de `httpx`).

## ¿Qué pasa si se cae la red a la mitad?

El GeoJSON se escribe a `features.geojson.partial` y se renombra al
finalizar. El SQLite (`state.sqlite`) marca el *job* como `running` al
empezar y `done` al completar. Ejecuta:

```bash
uv run idep-scraper resume --state ./state.sqlite --out ./data
```

y el proceso continúa.

## ¿Cómo descargo todo el geoportal?

```bash
uv run idep-scraper discover --out catalog.json
uv run idep-scraper pull --out ./data        # sin filtros → todas las carpetas
```

Hazlo con paciencia y respeto por el servidor; considera usar `--rate 2`
si vas a estar muchas horas.

## ¿Cómo reporto un bug?

Abre un *issue* en <https://github.com/iChocko/idep_peru/issues> con:

- Versión (`idep-scraper --version`).
- SO y Python.
- Comando ejecutado y salida (puedes redactar rutas sensibles).
- URL del servicio/capa afectada.

## ¿Este proyecto está afiliado al IGN o al IDEP?

**No.** Es un proyecto personal de código abierto, sin afiliación, que
consume APIs públicas del IGN/IDEP. Cualquier atribución equivocada
debe reportarse al mantenedor.

## ¿Puedo publicar un fork?

Sí, con los términos de la licencia MIT. Para los datos, vuelve a revisar
[`NOTICE.md`](../NOTICE.md).
