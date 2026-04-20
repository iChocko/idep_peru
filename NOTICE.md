# NOTICE — Atribución y origen de los datos

## Propiedad y origen

Los datos geoespaciales incluidos en el directorio [`data/`](data/) de este
repositorio **no son obra del autor**. Pertenecen al:

> **Instituto Geográfico Nacional del Perú (IGN)**
> y se distribuyen a través de la
> **Infraestructura de Datos Espaciales del Perú (IDEP)** —
> <https://www.idep.gob.pe/>

El geovisor oficial se encuentra en
<https://www.idep.gob.pe/geovisor/GobiernoNacional/> y expone los servicios
REST en <https://www.idep.gob.pe/geoportal/rest/services>. Los datos fueron
descargados desde esos endpoints públicos, sin autenticación y respetando
un *rate limit* respetuoso (≤ 5 req/s por host).

## Licencia del código vs. licencia de los datos

| Ámbito                               | Régimen                                                                                                   |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------- |
| Código fuente de `idep-peru-scraper` | **MIT** (ver `LICENSE`) — © 2026 José Luis (iChocko)                                                       |
| Datos geoespaciales en `data/`       | Propiedad del **IGN**, publicados por el **IDEP**. Consulta los términos del portal antes de redistribuir. |

**Este repositorio redistribuye los datos** con fines de acceso público y
preservación, por tres razones:

1. Los datos se descargan sin autenticación desde endpoints **públicos** de
   una institución gubernamental peruana.
2. El portal IDEP opera bajo políticas de **datos abiertos** del Estado
   Peruano.
3. Mantener una copia versionada facilita su uso en investigación, docencia
   y proyectos de software GIS.

Si el IGN/IDEP solicita remover los datos, abre un *issue* en el
repositorio y serán eliminados.

## Cómo citar los datos

Al usar los datos de este repositorio, por favor cita al IGN/IDEP como
fuente. Ejemplo sugerido:

> Fuente: Instituto Geográfico Nacional del Perú (IGN), consultado vía la
> Infraestructura de Datos Espaciales del Perú (IDEP),
> <https://www.idep.gob.pe/>, datos descargados el 2026-04-20.

Cada carpeta de capa incluye un `metadata.json` con la atribución exacta:

```json
"attribution": "© Instituto Geográfico Nacional del Perú (IGN) — Datos obtenidos vía IDEP (https://www.idep.gob.pe)"
```

## Exención de responsabilidad

Este proyecto es un cliente independiente. **No está afiliado, auspiciado
ni respaldado por el IGN ni por el IDEP.** El autor del repositorio no se
responsabiliza por:

- Cambios en las APIs oficiales que rompan la herramienta.
- La exactitud, integridad o vigencia de los datos descargados.
- Usos del software o los datos que violen los términos del portal IDEP
  o la legislación aplicable.

Si detectas un uso incorrecto de la atribución, abre un *issue* en el
repositorio.
