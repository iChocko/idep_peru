# NOTICE — Atribución y origen de los datos

## Propiedad y origen

Los datos geoespaciales a los que accede esta herramienta **no son obra del autor
de este repositorio**. Pertenecen al:

> **Instituto Geográfico Nacional del Perú (IGN)**
> y se distribuyen a través de la
> **Infraestructura de Datos Espaciales del Perú (IDEP)** —
> <https://www.idep.gob.pe/>

El geovisor oficial se encuentra en
<https://www.idep.gob.pe/geovisor/GobiernoNacional/> y expone los servicios
REST en <https://www.idep.gob.pe/geoportal/rest/services>.

## Licencia del código vs. licencia de los datos

| Ámbito                               | Régimen                                                                                                   |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------- |
| Código fuente de `idep-peru-scraper` | **MIT** (ver `LICENSE`)                                                                                    |
| Datos geoespaciales descargados       | Propiedad del **IGN** bajo los términos del portal IDEP. **Revísalos antes de redistribuir.**              |

Este repositorio:

- **No redistribuye** los datos. Los archivos generados se guardan en `./data/`,
  que está excluido del control de versiones vía `.gitignore`.
- **No modifica** los datos: respeta el CRS original y sólo los convierte a
  GeoJSON, GeoPackage o Shapefile como contenedores.
- Incluye en cada `metadata.json` el campo:

  ```json
  "attribution": "© Instituto Geográfico Nacional del Perú (IGN) — Datos obtenidos vía IDEP (https://www.idep.gob.pe)"
  ```

## Cómo citar los datos

Al usar los datos descargados por esta herramienta, por favor cita al IGN/IDEP
como fuente. Ejemplo sugerido:

> Fuente: Instituto Geográfico Nacional del Perú (IGN), consultado vía la
> Infraestructura de Datos Espaciales del Perú (IDEP), <https://www.idep.gob.pe/>,
> accedido el AAAA-MM-DD.

## Exención de responsabilidad

Este proyecto es un cliente independiente. **No está afiliado, auspiciado ni
respaldado por el IGN ni por el IDEP.** El autor del repositorio no se
responsabiliza por:

- Cambios en las APIs oficiales que rompan la herramienta.
- La exactitud, integridad o vigencia de los datos descargados.
- Usos del software o los datos que violen los términos del portal IDEP o la
  legislación aplicable.

Si detectas un uso incorrecto de la atribución, abre un *issue* en el
repositorio.
