# Capas descargadas del geoportal IDEP

> **Atribución**: © Instituto Geográfico Nacional del Perú (IGN) — Datos obtenidos vía IDEP (https://www.idep.gob.pe)

Este directorio contiene las capas geoespaciales del geoportal IDEP descargadas con `idep-scraper pull`. Los archivos `features.gpkg` y `features.geojson` se almacenan vía **Git LFS** (ejecuta `git lfs pull` tras el `git clone`).

## Resumen

- **Capas incluidas**: 185
- **Capas no incluidas (demasiado grandes o errores)**: 124
- **Total de features**: 170,456
- **Tamaño acumulado**: 1.4 GB

## Cómo usarlas

```python
# Python + GeoPandas
import geopandas as gpd
gdf = gpd.read_file("data/datos_geoespaciales/peru_500k/3_volcan/features.gpkg")
```

```r
# R + sf
library(sf)
volcanes <- st_read("data/datos_geoespaciales/peru_500k/3_volcan/features.gpkg")
```

```bash
# QGIS / ArcGIS Pro: arrastra el .gpkg al canvas
```

**Capas omitidas**: las que superan 20 000 *features* no se almacenan en el repo (para mantener el tamaño razonable). Se pueden regenerar en cualquier momento con:

```bash
uv run idep-scraper pull --folder <F> --service <S> --layer-id <L>
```

## 📁 DATOS_GEOESPACIALES

### CARTOGRAFIA_BINACIONAL

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 1 | ESCALA 1: 25 000 | esriGeometryPolygon | 42 | [`108.0 KB`](data/datos_geoespaciales/cartografia_binacional/1_escala_1_25_000/features.gpkg) | [`27.0 KB`](data/datos_geoespaciales/cartografia_binacional/1_escala_1_25_000/features.geojson) |
| 2 | ESCALA 1:10 000 | esriGeometryPolygon | 111 | [`124.0 KB`](data/datos_geoespaciales/cartografia_binacional/2_escala_1_10_000/features.gpkg) | [`46.4 KB`](data/datos_geoespaciales/cartografia_binacional/2_escala_1_10_000/features.geojson) |

### CARTOGRAFIA_DISPONIBLE

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 0 | ESCALA 1: 500 000 | esriGeometryPolygon | 37 | [`108.0 KB`](data/datos_geoespaciales/cartografia_disponible/0_escala_1_500_000/features.gpkg) | [`23.5 KB`](data/datos_geoespaciales/cartografia_disponible/0_escala_1_500_000/features.geojson) |
| 1 | ESCALA 1: 100 000ACT | esriGeometryPolygon | 107 | [`132.0 KB`](data/datos_geoespaciales/cartografia_disponible/1_escala_1_100_000act/features.gpkg) | [`66.4 KB`](data/datos_geoespaciales/cartografia_disponible/1_escala_1_100_000act/features.geojson) |
| 2 | ESCALA 1: 100 000 | esriGeometryPolygon | 501 | [`288.0 KB`](data/datos_geoespaciales/cartografia_disponible/2_escala_1_100_000/features.gpkg) | [`366.6 KB`](data/datos_geoespaciales/cartografia_disponible/2_escala_1_100_000/features.geojson) |
| 3 | ESCALA 1: 50 000 | esriGeometryPolygon | 387 | [`1.6 MB`](data/datos_geoespaciales/cartografia_disponible/3_escala_1_50_000/features.gpkg) | [`3.0 MB`](data/datos_geoespaciales/cartografia_disponible/3_escala_1_50_000/features.geojson) |
| 4 | ESCALA 1:25 000 | esriGeometryPolygon | 1,960 | [`4.0 MB`](data/datos_geoespaciales/cartografia_disponible/4_escala_1_25_000/features.gpkg) | [`8.5 MB`](data/datos_geoespaciales/cartografia_disponible/4_escala_1_25_000/features.geojson) |
| 5 | ESCALA 1: 5 000 | esriGeometryPolygon | 404 | [`244.0 KB`](data/datos_geoespaciales/cartografia_disponible/5_escala_1_5_000/features.gpkg) | [`274.7 KB`](data/datos_geoespaciales/cartografia_disponible/5_escala_1_5_000/features.geojson) |
| 6 | ESCALA 1: 1 000 | esriGeometryPolygon | 977 | [`448.0 KB`](data/datos_geoespaciales/cartografia_disponible/6_escala_1_1_000/features.gpkg) | [`655.1 KB`](data/datos_geoespaciales/cartografia_disponible/6_escala_1_1_000/features.geojson) |

### CENTROS_POBLADOS_DISPERSOS

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 0 | CENTROS POBLADOS INEI | esriGeometryPoint | — | _no incluida_ | _no incluida_ |
| 1 | CENTROS POBLADOS SDOT | esriGeometryPoint | 2,054 | [`1.1 MB`](data/datos_geoespaciales/centros_poblados_dispersos/1_centros_poblados_sdot/features.gpkg) | [`1.9 MB`](data/datos_geoespaciales/centros_poblados_dispersos/1_centros_poblados_sdot/features.geojson) |

### CENTROS_POBLADOS

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 0 | Capital  Departamental | esriGeometryPoint | 25 | [`96.0 KB`](data/datos_geoespaciales/centros_poblados/0_capital_departamental/features.gpkg) | [`8.1 KB`](data/datos_geoespaciales/centros_poblados/0_capital_departamental/features.geojson) |
| 1 | Capital Provincial | esriGeometryPoint | 194 | [`132.0 KB`](data/datos_geoespaciales/centros_poblados/1_capital_provincial/features.gpkg) | [`62.6 KB`](data/datos_geoespaciales/centros_poblados/1_capital_provincial/features.geojson) |
| 2 | Capital Distrital | esriGeometryPoint | 1,830 | [`488.0 KB`](data/datos_geoespaciales/centros_poblados/2_capital_distrital/features.gpkg) | [`810.0 KB`](data/datos_geoespaciales/centros_poblados/2_capital_distrital/features.geojson) |

### CUADRO_DE_EMPALMES

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 2 | ESCALA 1: 250 000 | esriGeometryPolygon | 105 | [`128.0 KB`](data/datos_geoespaciales/cuadro_de_empalmes/2_escala_1_250_000/features.gpkg) | [`53.9 KB`](data/datos_geoespaciales/cuadro_de_empalmes/2_escala_1_250_000/features.geojson) |
| 3 | ESCALA 1: 100 000 | esriGeometryPolygon | 501 | [`288.0 KB`](data/datos_geoespaciales/cuadro_de_empalmes/3_escala_1_100_000/features.gpkg) | [`366.6 KB`](data/datos_geoespaciales/cuadro_de_empalmes/3_escala_1_100_000/features.geojson) |
| 4 | ESCALA 1: 50 000 | esriGeometryPolygon | 1,877 | [`7.6 MB`](data/datos_geoespaciales/cuadro_de_empalmes/4_escala_1_50_000/features.gpkg) | [`14.7 MB`](data/datos_geoespaciales/cuadro_de_empalmes/4_escala_1_50_000/features.geojson) |
| 5 | ESCALA 1: 25 000 | esriGeometryPolygon | 7,189 | [`14.6 MB`](data/datos_geoespaciales/cuadro_de_empalmes/5_escala_1_25_000/features.gpkg) | [`31.2 MB`](data/datos_geoespaciales/cuadro_de_empalmes/5_escala_1_25_000/features.geojson) |
| 6 | ESCALA 1:5 000 | esriGeometryPolygon | — | _no incluida_ | _no incluida_ |

### LÍMITES

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 1 | Límites | esriGeometryPolyline | 1,241 | [`5.0 MB`](data/datos_geoespaciales/limites/1_limites/features.gpkg) | [`11.0 MB`](data/datos_geoespaciales/limites/1_limites/features.geojson) |
| 3 | Límite Departamental | esriGeometryPolygon | 26 | [`5.2 MB`](data/datos_geoespaciales/limites/3_limite_departamental/features.gpkg) | [`13.6 MB`](data/datos_geoespaciales/limites/3_limite_departamental/features.geojson) |
| 4 | Límite Provincial | esriGeometryPolygon | 196 | [`11.5 MB`](data/datos_geoespaciales/limites/4_limite_provincial/features.gpkg) | [`30.0 MB`](data/datos_geoespaciales/limites/4_limite_provincial/features.geojson) |
| 5 | Límite Distrital | esriGeometryPolygon | — | _no incluida_ | _no incluida_ |

### PERU_1k

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 3 | COTA FOTOGRAMETRICA | esriGeometryPoint | 95 | [`116.0 KB`](data/datos_geoespaciales/peru_1k/3_cota_fotogrametrica/features.gpkg) | [`29.1 KB`](data/datos_geoespaciales/peru_1k/3_cota_fotogrametrica/features.geojson) |
| 6 | POSTE ALUMBRADO PUBLICO 1 FOCOS | esriGeometryPoint | 382 | [`168.0 KB`](data/datos_geoespaciales/peru_1k/6_poste_alumbrado_publico_1_focos/features.gpkg) | [`137.5 KB`](data/datos_geoespaciales/peru_1k/6_poste_alumbrado_publico_1_focos/features.geojson) |
| 7 |  SEMAFORO | esriGeometryPolyline | 9 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/7_semaforo/features.gpkg) | [`8.1 KB`](data/datos_geoespaciales/peru_1k/7_semaforo/features.geojson) |
| 8 |  POSTE ALTA TENSION | esriGeometryPoint | 6 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/8_poste_alta_tension/features.gpkg) | [`2.1 KB`](data/datos_geoespaciales/peru_1k/8_poste_alta_tension/features.geojson) |
| 9 | POSTE DE MEDIA TENSION | esriGeometryPoint | 75 | [`112.0 KB`](data/datos_geoespaciales/peru_1k/9_poste_de_media_tension/features.gpkg) | [`25.2 KB`](data/datos_geoespaciales/peru_1k/9_poste_de_media_tension/features.geojson) |
| 10 | POSTE CAJA TRANSFORMADOR | esriGeometryPoint | 1 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/10_poste_caja_transformador/features.gpkg) | [`456 B`](data/datos_geoespaciales/peru_1k/10_poste_caja_transformador/features.geojson) |
| 11 | POSTE DE TELEFONO | esriGeometryPoint | 49 | [`104.0 KB`](data/datos_geoespaciales/peru_1k/11_poste_de_telefono/features.gpkg) | [`16.3 KB`](data/datos_geoespaciales/peru_1k/11_poste_de_telefono/features.geojson) |
| 13 | AREA LIBRE | esriGeometryPolyline | 1,042 | [`452.0 KB`](data/datos_geoespaciales/peru_1k/13_area_libre/features.gpkg) | [`794.2 KB`](data/datos_geoespaciales/peru_1k/13_area_libre/features.geojson) |
| 14 | AREA CONSTRUIDA | esriGeometryPolyline | — | _no incluida_ | _no incluida_ |
| 15 | AREA CONSTRUIDA PRECARIA | esriGeometryPolyline | 7,149 | [`1.5 MB`](data/datos_geoespaciales/peru_1k/15_area_construida_precaria/features.gpkg) | [`3.0 MB`](data/datos_geoespaciales/peru_1k/15_area_construida_precaria/features.geojson) |
| 16 | LOTE  | esriGeometryPolygon | 731 | [`388.0 KB`](data/datos_geoespaciales/peru_1k/16_lote/features.gpkg) | [`620.1 KB`](data/datos_geoespaciales/peru_1k/16_lote/features.geojson) |
| 17 | MANZANA | esriGeometryPolygon | 70 | [`140.0 KB`](data/datos_geoespaciales/peru_1k/17_manzana/features.gpkg) | [`106.7 KB`](data/datos_geoespaciales/peru_1k/17_manzana/features.geojson) |
| 19 | TEXTO | esriGeometryPoint | 2,652 | [`456.0 KB`](data/datos_geoespaciales/peru_1k/19_texto/features.gpkg) | [`799.9 KB`](data/datos_geoespaciales/peru_1k/19_texto/features.geojson) |
| 20 | ASTA | esriGeometryPoint | 4 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/20_asta/features.gpkg) | [`1.4 KB`](data/datos_geoespaciales/peru_1k/20_asta/features.geojson) |
| 21 | BUZON | esriGeometryPoint | 73 | [`104.0 KB`](data/datos_geoespaciales/peru_1k/21_buzon/features.gpkg) | [`23.3 KB`](data/datos_geoespaciales/peru_1k/21_buzon/features.geojson) |
| 22 | MURO | esriGeometryPolyline | 620 | [`240.0 KB`](data/datos_geoespaciales/peru_1k/22_muro/features.gpkg) | [`278.5 KB`](data/datos_geoespaciales/peru_1k/22_muro/features.geojson) |
| 23 | ESCALERA | esriGeometryPolyline | 568 | [`228.0 KB`](data/datos_geoespaciales/peru_1k/23_escalera/features.gpkg) | [`266.2 KB`](data/datos_geoespaciales/peru_1k/23_escalera/features.geojson) |
| 24 | CERCA | esriGeometryPolyline | 124 | [`128.0 KB`](data/datos_geoespaciales/peru_1k/24_cerca/features.gpkg) | [`60.7 KB`](data/datos_geoespaciales/peru_1k/24_cerca/features.geojson) |
| 25 | PILETA | esriGeometryPolyline | 2 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/25_pileta/features.gpkg) | [`1.9 KB`](data/datos_geoespaciales/peru_1k/25_pileta/features.geojson) |
| 26 | BANCA | esriGeometryPolyline | 11 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/26_banca/features.gpkg) | [`8.3 KB`](data/datos_geoespaciales/peru_1k/26_banca/features.geojson) |
| 27 | ESTRUCTURA | esriGeometryPolyline | 5 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/27_estructura/features.gpkg) | [`3.0 KB`](data/datos_geoespaciales/peru_1k/27_estructura/features.geojson) |
| 28 | CAMPO DEPORTIVO | esriGeometryPolyline | 4 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/28_campo_deportivo/features.gpkg) | [`2.2 KB`](data/datos_geoespaciales/peru_1k/28_campo_deportivo/features.geojson) |
| 29 | CAMPO DEPORTIVO | esriGeometryPolygon | 5 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/29_campo_deportivo/features.gpkg) | [`2.8 KB`](data/datos_geoespaciales/peru_1k/29_campo_deportivo/features.geojson) |
| 30 | ESCALERA | esriGeometryPolygon | 368 | [`204.0 KB`](data/datos_geoespaciales/peru_1k/30_escalera/features.gpkg) | [`229.3 KB`](data/datos_geoespaciales/peru_1k/30_escalera/features.geojson) |
| 31 | CAMPO DEPORTIVO GRASS | esriGeometryPolygon | 1 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/31_campo_deportivo_grass/features.gpkg) | [`651 B`](data/datos_geoespaciales/peru_1k/31_campo_deportivo_grass/features.geojson) |
| 34 | SARDINEL | esriGeometryPolyline | 17 | [`108.0 KB`](data/datos_geoespaciales/peru_1k/34_sardinel/features.gpkg) | [`21.6 KB`](data/datos_geoespaciales/peru_1k/34_sardinel/features.geojson) |
| 35 | CARRETERA PAVIMENTADA | esriGeometryPolyline | 36 | [`108.0 KB`](data/datos_geoespaciales/peru_1k/35_carretera_pavimentada/features.gpkg) | [`22.5 KB`](data/datos_geoespaciales/peru_1k/35_carretera_pavimentada/features.geojson) |
| 36 | CAMINO DE HERRADURA | esriGeometryPolyline | 4 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/36_camino_de_herradura/features.gpkg) | [`4.9 KB`](data/datos_geoespaciales/peru_1k/36_camino_de_herradura/features.geojson) |
| 37 | BERMA | esriGeometryPolyline | 10 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/37_berma/features.gpkg) | [`6.9 KB`](data/datos_geoespaciales/peru_1k/37_berma/features.geojson) |
| 38 | CUNETA | esriGeometryPolyline | 2 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/38_cuneta/features.gpkg) | [`1.1 KB`](data/datos_geoespaciales/peru_1k/38_cuneta/features.geojson) |
| 39 | VEREDA | esriGeometryPolyline | 279 | [`184.0 KB`](data/datos_geoespaciales/peru_1k/39_vereda/features.gpkg) | [`190.8 KB`](data/datos_geoespaciales/peru_1k/39_vereda/features.geojson) |
| 42 | ACEQUIA | esriGeometryPolyline | 4 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/42_acequia/features.gpkg) | [`2.1 KB`](data/datos_geoespaciales/peru_1k/42_acequia/features.geojson) |
| 43 | CANAL | esriGeometryPolyline | 1 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/43_canal/features.gpkg) | [`593 B`](data/datos_geoespaciales/peru_1k/43_canal/features.geojson) |
| 44 | ALCANTARILLA | esriGeometryPolyline | 2 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/44_alcantarilla/features.gpkg) | [`1.1 KB`](data/datos_geoespaciales/peru_1k/44_alcantarilla/features.geojson) |
| 47 | CURVA NIVEL INDICE | esriGeometryPolyline | 94 | [`376.0 KB`](data/datos_geoespaciales/peru_1k/47_curva_nivel_indice/features.gpkg) | [`609.1 KB`](data/datos_geoespaciales/peru_1k/47_curva_nivel_indice/features.geojson) |
| 48 | CURVA NIVEL INTERMEDIA | esriGeometryPolyline | 385 | [`1.1 MB`](data/datos_geoespaciales/peru_1k/48_curva_nivel_intermedia/features.gpkg) | [`2.4 MB`](data/datos_geoespaciales/peru_1k/48_curva_nivel_intermedia/features.geojson) |
| 49 | CURVA DEPRESION | esriGeometryPolyline | 0 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/49_curva_depresion/features.gpkg) | [`107 B`](data/datos_geoespaciales/peru_1k/49_curva_depresion/features.geojson) |
| 52 | ARBOL AISLADO | esriGeometryPoint | 399 | [`156.0 KB`](data/datos_geoespaciales/peru_1k/52_arbol_aislado/features.gpkg) | [`134.1 KB`](data/datos_geoespaciales/peru_1k/52_arbol_aislado/features.geojson) |
| 54 | JARDIN | esriGeometryPolyline | 20 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/54_jardin/features.gpkg) | [`8.9 KB`](data/datos_geoespaciales/peru_1k/54_jardin/features.geojson) |
| 55 | TERRENO CULTIVO | esriGeometryPolyline | 4 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/55_terreno_cultivo/features.gpkg) | [`4.8 KB`](data/datos_geoespaciales/peru_1k/55_terreno_cultivo/features.geojson) |
| 56 | JARDIN | esriGeometryPolygon | 4 | [`96.0 KB`](data/datos_geoespaciales/peru_1k/56_jardin/features.gpkg) | [`3.8 KB`](data/datos_geoespaciales/peru_1k/56_jardin/features.geojson) |

### PERU

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 0 | PERÚ | esriGeometryPolygon | 1 | [`1.8 MB`](data/datos_geoespaciales/peru/0_peru/features.gpkg) | [`4.5 MB`](data/datos_geoespaciales/peru/0_peru/features.geojson) |
| 1 | LAGO TITICACA | esriGeometryPolygon | 1 | [`552.0 KB`](data/datos_geoespaciales/peru/1_lago_titicaca/features.gpkg) | [`1.2 MB`](data/datos_geoespaciales/peru/1_lago_titicaca/features.geojson) |

### PERÚ_500K

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 3 | Volcán | esriGeometryPolyline | 12 | [`96.0 KB`](data/datos_geoespaciales/peru_500k/3_volcan/features.gpkg) | [`4.4 KB`](data/datos_geoespaciales/peru_500k/3_volcan/features.geojson) |
| 4 | Nevado | esriGeometryPolyline | 501 | [`220.0 KB`](data/datos_geoespaciales/peru_500k/4_nevado/features.gpkg) | [`194.5 KB`](data/datos_geoespaciales/peru_500k/4_nevado/features.geojson) |
| 5 | Loma | esriGeometryPolyline | 319 | [`164.0 KB`](data/datos_geoespaciales/peru_500k/5_loma/features.gpkg) | [`119.6 KB`](data/datos_geoespaciales/peru_500k/5_loma/features.geojson) |
| 6 | Cordillera | esriGeometryPolyline | 27 | [`104.0 KB`](data/datos_geoespaciales/peru_500k/6_cordillera/features.gpkg) | [`16.2 KB`](data/datos_geoespaciales/peru_500k/6_cordillera/features.geojson) |
| 7 | Cerro | esriGeometryPolyline | 533 | [`212.0 KB`](data/datos_geoespaciales/peru_500k/7_cerro/features.gpkg) | [`196.8 KB`](data/datos_geoespaciales/peru_500k/7_cerro/features.geojson) |
| 8 | Abra | esriGeometryPolyline | 11 | [`96.0 KB`](data/datos_geoespaciales/peru_500k/8_abra/features.gpkg) | [`4.0 KB`](data/datos_geoespaciales/peru_500k/8_abra/features.geojson) |
| 10 | Capital Departamental | esriGeometryPoint | 25 | [`96.0 KB`](data/datos_geoespaciales/peru_500k/10_capital_departamental/features.gpkg) | [`7.8 KB`](data/datos_geoespaciales/peru_500k/10_capital_departamental/features.geojson) |
| 11 | Capital Provincial | esriGeometryPoint | 195 | [`132.0 KB`](data/datos_geoespaciales/peru_500k/11_capital_provincial/features.gpkg) | [`69.3 KB`](data/datos_geoespaciales/peru_500k/11_capital_provincial/features.geojson) |
| 12 | Capital Distrital | esriGeometryPoint | 1,833 | [`400.0 KB`](data/datos_geoespaciales/peru_500k/12_capital_distrital/features.gpkg) | [`579.9 KB`](data/datos_geoespaciales/peru_500k/12_capital_distrital/features.geojson) |
| 13 | Centros Poblados | esriGeometryPoint | 4,265 | [`988.0 KB`](data/datos_geoespaciales/peru_500k/13_centros_poblados/features.gpkg) | [`1.8 MB`](data/datos_geoespaciales/peru_500k/13_centros_poblados/features.geojson) |
| 14 | Restos Arqueológicos | esriGeometryPoint | 283 | [`148.0 KB`](data/datos_geoespaciales/peru_500k/14_restos_arqueologicos/features.gpkg) | [`95.5 KB`](data/datos_geoespaciales/peru_500k/14_restos_arqueologicos/features.geojson) |
| 15 | Faro | esriGeometryPoint | 26 | [`96.0 KB`](data/datos_geoespaciales/peru_500k/15_faro/features.gpkg) | [`8.0 KB`](data/datos_geoespaciales/peru_500k/15_faro/features.geojson) |
| 16 | Área Urbana | esriGeometryPolygon | 24 | [`244.0 KB`](data/datos_geoespaciales/peru_500k/16_area_urbana/features.gpkg) | [`368.8 KB`](data/datos_geoespaciales/peru_500k/16_area_urbana/features.geojson) |
| 18 | Señal Geodesica | esriGeometryPoint | 1,296 | [`304.0 KB`](data/datos_geoespaciales/peru_500k/18_senal_geodesica/features.gpkg) | [`410.9 KB`](data/datos_geoespaciales/peru_500k/18_senal_geodesica/features.geojson) |
| 19 | Cota | esriGeometryPoint | 6,327 | [`936.0 KB`](data/datos_geoespaciales/peru_500k/19_cota/features.gpkg) | [`1.6 MB`](data/datos_geoespaciales/peru_500k/19_cota/features.geojson) |
| 20 | Curvas de Nivel | esriGeometryPolyline | — | _no incluida_ | _no incluida_ |
| 22 | Rocas Flor Agua | esriGeometryPoint | 520 | [`184.0 KB`](data/datos_geoespaciales/peru_500k/22_rocas_flor_agua/features.gpkg) | [`152.7 KB`](data/datos_geoespaciales/peru_500k/22_rocas_flor_agua/features.geojson) |
| 23 | Ríos y Quebradas | esriGeometryPolyline | 3,787 | [`6.1 MB`](data/datos_geoespaciales/peru_500k/23_rios_y_quebradas/features.gpkg) | [`13.2 MB`](data/datos_geoespaciales/peru_500k/23_rios_y_quebradas/features.geojson) |
| 24 | Rio Navegables | esriGeometryPolygon | — | _no incluida_ | _no incluida_ |
| 25 | Lagos y Lagunas | esriGeometryPolygon | 4,217 | [`6.1 MB`](data/datos_geoespaciales/peru_500k/25_lagos_y_lagunas/features.gpkg) | [`13.6 MB`](data/datos_geoespaciales/peru_500k/25_lagos_y_lagunas/features.geojson) |
| 26 | Isla | esriGeometryPolygon | 4,145 | [`4.1 MB`](data/datos_geoespaciales/peru_500k/26_isla/features.gpkg) | [`8.9 MB`](data/datos_geoespaciales/peru_500k/26_isla/features.geojson) |
| 28 | Centro Minero | esriGeometryPoint | 953 | [`272.0 KB`](data/datos_geoespaciales/peru_500k/28_centro_minero/features.gpkg) | [`347.7 KB`](data/datos_geoespaciales/peru_500k/28_centro_minero/features.geojson) |
| 29 | Linea de Gasoducto | esriGeometryPolyline | 4 | [`120.0 KB`](data/datos_geoespaciales/peru_500k/29_linea_de_gasoducto/features.gpkg) | [`52.6 KB`](data/datos_geoespaciales/peru_500k/29_linea_de_gasoducto/features.geojson) |
| 30 | Oleoducto | esriGeometryPolyline | 36 | [`120.0 KB`](data/datos_geoespaciales/peru_500k/30_oleoducto/features.gpkg) | [`46.2 KB`](data/datos_geoespaciales/peru_500k/30_oleoducto/features.geojson) |
| 32 | Muelle | esriGeometryPoint | 7 | [`96.0 KB`](data/datos_geoespaciales/peru_500k/32_muelle/features.gpkg) | [`2.7 KB`](data/datos_geoespaciales/peru_500k/32_muelle/features.geojson) |
| 33 | Puerto | esriGeometryPoint | 33 | [`96.0 KB`](data/datos_geoespaciales/peru_500k/33_puerto/features.gpkg) | [`12.7 KB`](data/datos_geoespaciales/peru_500k/33_puerto/features.geojson) |
| 34 | Aeropuerto | esriGeometryPoint | 34 | [`104.0 KB`](data/datos_geoespaciales/peru_500k/34_aeropuerto/features.gpkg) | [`16.9 KB`](data/datos_geoespaciales/peru_500k/34_aeropuerto/features.geojson) |
| 35 | Aerodromo | esriGeometryPoint | 3 | [`96.0 KB`](data/datos_geoespaciales/peru_500k/35_aerodromo/features.gpkg) | [`1.6 KB`](data/datos_geoespaciales/peru_500k/35_aerodromo/features.geojson) |
| 36 | Campo de Aterrizaje | esriGeometryPoint | 99 | [`124.0 KB`](data/datos_geoespaciales/peru_500k/36_campo_de_aterrizaje/features.gpkg) | [`48.3 KB`](data/datos_geoespaciales/peru_500k/36_campo_de_aterrizaje/features.geojson) |
| 37 | Helipuerto | esriGeometryPoint | 4 | [`96.0 KB`](data/datos_geoespaciales/peru_500k/37_helipuerto/features.gpkg) | [`1.6 KB`](data/datos_geoespaciales/peru_500k/37_helipuerto/features.geojson) |
| 38 | Vias de Transportes | esriGeometryPolyline | 4,125 | [`21.0 MB`](data/datos_geoespaciales/peru_500k/38_vias_de_transportes/features.gpkg) | [`49.6 MB`](data/datos_geoespaciales/peru_500k/38_vias_de_transportes/features.geojson) |

### PROYECCIONES_25K

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 0 | ANCASH | esriGeometryPolygon | 234 | [`156.0 KB`](data/datos_geoespaciales/proyecciones_25k/0_ancash/features.gpkg) | [`114.8 KB`](data/datos_geoespaciales/proyecciones_25k/0_ancash/features.geojson) |
| 1 | HUANCAVELICA | esriGeometryPolygon | 153 | [`192.0 KB`](data/datos_geoespaciales/proyecciones_25k/1_huancavelica/features.gpkg) | [`211.8 KB`](data/datos_geoespaciales/proyecciones_25k/1_huancavelica/features.geojson) |
| 2 | ICA | esriGeometryPolygon | 155 | [`144.0 KB`](data/datos_geoespaciales/proyecciones_25k/2_ica/features.gpkg) | [`91.5 KB`](data/datos_geoespaciales/proyecciones_25k/2_ica/features.geojson) |
| 3 | LA LIBERTAD | esriGeometryPolygon | 181 | [`156.0 KB`](data/datos_geoespaciales/proyecciones_25k/3_la_libertad/features.gpkg) | [`113.0 KB`](data/datos_geoespaciales/proyecciones_25k/3_la_libertad/features.geojson) |
| 4 | LAMBAYEQUE | esriGeometryPolygon | 112 | [`128.0 KB`](data/datos_geoespaciales/proyecciones_25k/4_lambayeque/features.gpkg) | [`48.6 KB`](data/datos_geoespaciales/proyecciones_25k/4_lambayeque/features.geojson) |
| 5 | LIMA | esriGeometryPolygon | 240 | [`160.0 KB`](data/datos_geoespaciales/proyecciones_25k/5_lima/features.gpkg) | [`132.3 KB`](data/datos_geoespaciales/proyecciones_25k/5_lima/features.geojson) |
| 6 | MOQUEGUA | esriGeometryPolygon | 116 | [`128.0 KB`](data/datos_geoespaciales/proyecciones_25k/6_moquegua/features.gpkg) | [`58.0 KB`](data/datos_geoespaciales/proyecciones_25k/6_moquegua/features.geojson) |
| 7 | PIURA | esriGeometryPolygon | 239 | [`768.0 KB`](data/datos_geoespaciales/proyecciones_25k/7_piura/features.gpkg) | [`1.1 MB`](data/datos_geoespaciales/proyecciones_25k/7_piura/features.geojson) |
| 8 | TACNA | esriGeometryPolygon | 116 | [`128.0 KB`](data/datos_geoespaciales/proyecciones_25k/8_tacna/features.gpkg) | [`58.6 KB`](data/datos_geoespaciales/proyecciones_25k/8_tacna/features.geojson) |
| 9 | TUMBES | esriGeometryPolygon | 40 | [`112.0 KB`](data/datos_geoespaciales/proyecciones_25k/9_tumbes/features.gpkg) | [`30.5 KB`](data/datos_geoespaciales/proyecciones_25k/9_tumbes/features.geojson) |

## 📁 INSTITUCIONALES

### ANA_WMS

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 0 | Cochas | esriGeometryPolygon | 5,829 | [`6.4 MB`](data/institucionales/ana_wms/0_cochas/features.gpkg) | [`13.9 MB`](data/institucionales/ana_wms/0_cochas/features.geojson) |
| 1 | Humedales Costeros | esriGeometryPolygon | 53 | [`264.0 KB`](data/institucionales/ana_wms/1_humedales_costeros/features.gpkg) | [`392.3 KB`](data/institucionales/ana_wms/1_humedales_costeros/features.geojson) |
| 2 | Manantial | esriGeometryPoint | 9,941 | [`3.6 MB`](data/institucionales/ana_wms/2_manantial/features.gpkg) | [`8.2 MB`](data/institucionales/ana_wms/2_manantial/features.geojson) |
| 3 | Glaciares | esriGeometryPolygon | 2,610 | [`11.3 MB`](data/institucionales/ana_wms/3_glaciares/features.gpkg) | [`25.2 MB`](data/institucionales/ana_wms/3_glaciares/features.geojson) |
| 4 | Hidrometeorológica | esriGeometryPoint | 2,266 | [`496.0 KB`](data/institucionales/ana_wms/4_hidrometeorologica/features.gpkg) | [`989.8 KB`](data/institucionales/ana_wms/4_hidrometeorologica/features.geojson) |
| 5 | Autoridad Adiministrativa del Agua | esriGeometryPolygon | 14 | [`7.1 MB`](data/institucionales/ana_wms/5_autoridad_adiministrativa_del_agua/features.gpkg) | [`18.4 MB`](data/institucionales/ana_wms/5_autoridad_adiministrativa_del_agua/features.geojson) |
| 7 | Unidades Hidrográficas | esriGeometryPolygon | — | _no incluida_ | _no incluida_ |
| 8 | Unidades Hidrográficas | esriGeometryPolygon | — | _no incluida_ | _no incluida_ |
| 9 | Consejo de Recursos Hídricos de Cuenca | esriGeometryPolygon | 11 | [`2.2 MB`](data/institucionales/ana_wms/9_consejo_de_recursos_hidricos_de_cuenca/features.gpkg) | [`5.6 MB`](data/institucionales/ana_wms/9_consejo_de_recursos_hidricos_de_cuenca/features.geojson) |
| 10 | Administración local de Agua | esriGeometryPolygon | 71 | [`12.6 MB`](data/institucionales/ana_wms/10_administracion_local_de_agua/features.gpkg) | [`33.2 MB`](data/institucionales/ana_wms/10_administracion_local_de_agua/features.geojson) |
| 11 | Marino Costero | esriGeometryPolygon | 133 | [`2.2 MB`](data/institucionales/ana_wms/11_marino_costero/features.gpkg) | [`5.4 MB`](data/institucionales/ana_wms/11_marino_costero/features.geojson) |

### CAPAS_IGN

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 0 | POLIDUCTO | esriGeometryPolyline | 1 | [`124.0 KB`](data/institucionales/capas_ign/0_poliducto/features.gpkg) | [`76.1 KB`](data/institucionales/capas_ign/0_poliducto/features.geojson) |
| 1 | GASEODUCTO | esriGeometryPolyline | 1 | [`96.0 KB`](data/institucionales/capas_ign/1_gaseoducto/features.gpkg) | [`8.3 KB`](data/institucionales/capas_ign/1_gaseoducto/features.geojson) |
| 2 | OLEODUCTO | esriGeometryPolyline | 1 | [`116.0 KB`](data/institucionales/capas_ign/2_oleoducto/features.gpkg) | [`62.0 KB`](data/institucionales/capas_ign/2_oleoducto/features.geojson) |
| 3 | TAMBOPATA | esriGeometryPolygon | 1 | [`196.0 KB`](data/institucionales/capas_ign/3_tambopata/features.gpkg) | [`271.8 KB`](data/institucionales/capas_ign/3_tambopata/features.geojson) |

### CO_FFAA

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 0 | PUESTOS DE VIGILANCIA FRONTERIZO | esriGeometryPoint | 80 | [`116.0 KB`](data/institucionales/co_ffaa/0_puestos_de_vigilancia_fronterizo/features.gpkg) | [`30.8 KB`](data/institucionales/co_ffaa/0_puestos_de_vigilancia_fronterizo/features.geojson) |
| 1 | HITOS DE FRONTERA | esriGeometryPoint | 853 | [`288.0 KB`](data/institucionales/co_ffaa/1_hitos_de_frontera/features.gpkg) | [`394.2 KB`](data/institucionales/co_ffaa/1_hitos_de_frontera/features.geojson) |
| 2 | BRIGADAS | esriGeometryPoint | 51 | [`96.0 KB`](data/institucionales/co_ffaa/2_brigadas/features.gpkg) | [`11.0 KB`](data/institucionales/co_ffaa/2_brigadas/features.geojson) |
| 3 | OPERACIÓN ARMAGEDÓN | esriGeometryPolygon | 1 | [`108.0 KB`](data/institucionales/co_ffaa/3_operacion_armagedon/features.gpkg) | [`33.1 KB`](data/institucionales/co_ffaa/3_operacion_armagedon/features.geojson) |
| 5 | COMPONENTES | esriGeometryPolygon | 3 | [`96.0 KB`](data/institucionales/co_ffaa/5_componentes/features.gpkg) | [`4.6 KB`](data/institucionales/co_ffaa/5_componentes/features.geojson) |
| 6 | PROYECTO TÍA MARÍA | esriGeometryPolygon | 1 | [`96.0 KB`](data/institucionales/co_ffaa/6_proyecto_tia_maria/features.gpkg) | [`2.8 KB`](data/institucionales/co_ffaa/6_proyecto_tia_maria/features.geojson) |

### COMUNIDADES_NATIVAS

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 0 | COMUNIDADES NATIVAS | esriGeometryPolygon | 1,949 | [`19.1 MB`](data/institucionales/comunidades_nativas/0_comunidades_nativas/features.gpkg) | [`47.2 MB`](data/institucionales/comunidades_nativas/0_comunidades_nativas/features.geojson) |
| 1 | COMUNIDADES CAMPESINAS | esriGeometryPolygon | 4,141 | [`33.0 MB`](data/institucionales/comunidades_nativas/1_comunidades_campesinas/features.gpkg) | [`79.6 MB`](data/institucionales/comunidades_nativas/1_comunidades_campesinas/features.geojson) |

### ESTADIOS_IPD

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 0 | INFRAESTRUCTURA DEPORTIVA | esriGeometryPoint | 217 | [`164.0 KB`](data/institucionales/estadios_ipd/0_infraestructura_deportiva/features.gpkg) | [`119.5 KB`](data/institucionales/estadios_ipd/0_infraestructura_deportiva/features.geojson) |

### EVENTOS_EP

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 0 | EVENTOS | esriGeometryPoint | 98 | [`136.0 KB`](data/institucionales/eventos_ep/0_eventos/features.gpkg) | [`64.0 KB`](data/institucionales/eventos_ep/0_eventos/features.geojson) |

### IDER_AMAZONICOS

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 1 | Árboles DEGBFS | esriGeometryPoint | — | _no incluida_ | _no incluida_ |
| 2 | Autorización DEGBFS | esriGeometryPolygon | 3 | [`96.0 KB`](data/institucionales/ider_amazonicos/2_autorizacion_degbfs/features.gpkg) | [`6.1 KB`](data/institucionales/ider_amazonicos/2_autorizacion_degbfs/features.geojson) |
| 3 | Permisos Forestales | esriGeometryPolygon | 110 | [`236.0 KB`](data/institucionales/ider_amazonicos/3_permisos_forestales/features.gpkg) | [`249.8 KB`](data/institucionales/ider_amazonicos/3_permisos_forestales/features.geojson) |
| 4 | Cuerpos de Agua | esriGeometryPolygon | 58 | [`136.0 KB`](data/institucionales/ider_amazonicos/4_cuerpos_de_agua/features.gpkg) | [`90.7 KB`](data/institucionales/ider_amazonicos/4_cuerpos_de_agua/features.geojson) |
| 5 | Concesiones de Conservación | esriGeometryPolygon | 7 | [`140.0 KB`](data/institucionales/ider_amazonicos/5_concesiones_de_conservacion/features.gpkg) | [`87.5 KB`](data/institucionales/ider_amazonicos/5_concesiones_de_conservacion/features.geojson) |
| 6 | Áreas Urbanas | esriGeometryPolygon | 84 | [`156.0 KB`](data/institucionales/ider_amazonicos/6_areas_urbanas/features.gpkg) | [`117.4 KB`](data/institucionales/ider_amazonicos/6_areas_urbanas/features.geojson) |
| 7 | Límite Político Administrativo | esriGeometryPolyline | 1,966 | [`2.4 MB`](data/institucionales/ider_amazonicos/7_limite_politico_administrativo/features.gpkg) | [`4.9 MB`](data/institucionales/ider_amazonicos/7_limite_politico_administrativo/features.geojson) |
| 8 | Área Político Administrativo | esriGeometryPolygon | 92 | [`1.8 MB`](data/institucionales/ider_amazonicos/8_area_politico_administrativo/features.gpkg) | [`4.3 MB`](data/institucionales/ider_amazonicos/8_area_politico_administrativo/features.geojson) |
| 10 | Lugares Poblados | esriGeometryPoint | 2,615 | [`2.0 MB`](data/institucionales/ider_amazonicos/10_lugares_poblados/features.gpkg) | [`4.1 MB`](data/institucionales/ider_amazonicos/10_lugares_poblados/features.geojson) |
| 11 | Instalaciones Portuarias | esriGeometryPoint | 44 | [`112.0 KB`](data/institucionales/ider_amazonicos/11_instalaciones_portuarias/features.gpkg) | [`32.1 KB`](data/institucionales/ider_amazonicos/11_instalaciones_portuarias/features.geojson) |
| 12 | Instalaciones Aeroportuarias | esriGeometryPoint | 36 | [`116.0 KB`](data/institucionales/ider_amazonicos/12_instalaciones_aeroportuarias/features.gpkg) | [`35.7 KB`](data/institucionales/ider_amazonicos/12_instalaciones_aeroportuarias/features.geojson) |
| 13 | Puntos de Referencia de Límites | esriGeometryPoint | 719 | [`404.0 KB`](data/institucionales/ider_amazonicos/13_puntos_de_referencia_de_limites/features.gpkg) | [`591.9 KB`](data/institucionales/ider_amazonicos/13_puntos_de_referencia_de_limites/features.geojson) |
| 14 | Curvas de Nivel | esriGeometryPolyline | — | _no incluida_ | _no incluida_ |
| 15 | Área Urbana Capitales | esriGeometryPolygon | 42 | [`172.0 KB`](data/institucionales/ider_amazonicos/15_area_urbana_capitales/features.gpkg) | [`163.0 KB`](data/institucionales/ider_amazonicos/15_area_urbana_capitales/features.geojson) |
| 16 | Cuerpos de Agua en Reposo | esriGeometryPolygon | 6,093 | [`14.2 MB`](data/institucionales/ider_amazonicos/16_cuerpos_de_agua_en_reposo/features.gpkg) | [`29.2 MB`](data/institucionales/ider_amazonicos/16_cuerpos_de_agua_en_reposo/features.geojson) |
| 17 | Límite Político Administrativo | esriGeometryPolyline | 906 | [`10.4 MB`](data/institucionales/ider_amazonicos/17_limite_politico_administrativo/features.gpkg) | [`26.1 MB`](data/institucionales/ider_amazonicos/17_limite_politico_administrativo/features.geojson) |
| 18 | Área Político Administrativo | esriGeometryPolygon | 62 | [`9.7 MB`](data/institucionales/ider_amazonicos/18_area_politico_administrativo/features.gpkg) | [`25.2 MB`](data/institucionales/ider_amazonicos/18_area_politico_administrativo/features.geojson) |
| 20 | Ecosistemas Frágiles | esriGeometryPolygon | 28 | [`472.0 KB`](data/institucionales/ider_amazonicos/20_ecosistemas_fragiles/features.gpkg) | [`930.9 KB`](data/institucionales/ider_amazonicos/20_ecosistemas_fragiles/features.geojson) |
| 21 | Especies Forestales | esriGeometryPoint | 18,855 | [`4.1 MB`](data/institucionales/ider_amazonicos/21_especies_forestales/features.gpkg) | [`7.5 MB`](data/institucionales/ider_amazonicos/21_especies_forestales/features.geojson) |
| 22 | Puesto de Control y Monitoreo | esriGeometryPoint | 4 | [`96.0 KB`](data/institucionales/ider_amazonicos/22_puesto_de_control_y_monitoreo/features.gpkg) | [`3.7 KB`](data/institucionales/ider_amazonicos/22_puesto_de_control_y_monitoreo/features.geojson) |
| 23 | ANP | esriGeometryPolygon | 14 | [`560.0 KB`](data/institucionales/ider_amazonicos/23_anp/features.gpkg) | [`1.2 MB`](data/institucionales/ider_amazonicos/23_anp/features.geojson) |
| 24 | BPP | esriGeometryPolygon | 14 | [`240.0 KB`](data/institucionales/ider_amazonicos/24_bpp/features.gpkg) | [`339.7 KB`](data/institucionales/ider_amazonicos/24_bpp/features.geojson) |
| 25 | Casco Urbano | esriGeometryPolygon | 683 | [`1.6 MB`](data/institucionales/ider_amazonicos/25_casco_urbano/features.gpkg) | [`3.1 MB`](data/institucionales/ider_amazonicos/25_casco_urbano/features.geojson) |
| 26 | Hábitat Críticos | esriGeometryPolygon | 16 | [`184.0 KB`](data/institucionales/ider_amazonicos/26_habitat_criticos/features.gpkg) | [`196.2 KB`](data/institucionales/ider_amazonicos/26_habitat_criticos/features.geojson) |
| 27 | Zonificación Forestal | esriGeometryPolygon | — | _no incluida_ | _no incluida_ |
| 28 | ZEE | esriGeometryPolygon | 2,426 | [`17.9 MB`](data/institucionales/ider_amazonicos/28_zee/features.gpkg) | [`43.4 MB`](data/institucionales/ider_amazonicos/28_zee/features.geojson) |
| 29 | ZEE Cumbaza | esriGeometryPolygon | 25 | [`560.0 KB`](data/institucionales/ider_amazonicos/29_zee_cumbaza/features.gpkg) | [`1.1 MB`](data/institucionales/ider_amazonicos/29_zee_cumbaza/features.geojson) |
| 30 | ZEE Picota | esriGeometryPolygon | 665 | [`1.6 MB`](data/institucionales/ider_amazonicos/30_zee_picota/features.gpkg) | [`3.5 MB`](data/institucionales/ider_amazonicos/30_zee_picota/features.geojson) |
| 31 | ZEE Altomayo | esriGeometryPolygon | 554 | [`4.3 MB`](data/institucionales/ider_amazonicos/31_zee_altomayo/features.gpkg) | [`10.0 MB`](data/institucionales/ider_amazonicos/31_zee_altomayo/features.geojson) |
| 32 | Límite Político Admistrativo | esriGeometryPolyline | 151 | [`1.4 MB`](data/institucionales/ider_amazonicos/32_limite_politico_admistrativo/features.gpkg) | [`3.0 MB`](data/institucionales/ider_amazonicos/32_limite_politico_admistrativo/features.geojson) |
| 33 | Área Político Administrativo | esriGeometryPolygon | 10 | [`1.1 MB`](data/institucionales/ider_amazonicos/33_area_politico_administrativo/features.gpkg) | [`2.7 MB`](data/institucionales/ider_amazonicos/33_area_politico_administrativo/features.geojson) |
| 35 | Lugares Poblados | esriGeometryMultipoint | 240 | [`216.0 KB`](data/institucionales/ider_amazonicos/35_lugares_poblados/features.gpkg) | [`191.9 KB`](data/institucionales/ider_amazonicos/35_lugares_poblados/features.geojson) |
| 36 | Infraestructura Aeroportuaria | esriGeometryMultipoint | 7 | [`96.0 KB`](data/institucionales/ider_amazonicos/36_infraestructura_aeroportuaria/features.gpkg) | [`4.4 KB`](data/institucionales/ider_amazonicos/36_infraestructura_aeroportuaria/features.geojson) |
| 37 | Infraestructura Portuaria | esriGeometryMultipoint | 14 | [`96.0 KB`](data/institucionales/ider_amazonicos/37_infraestructura_portuaria/features.gpkg) | [`5.7 KB`](data/institucionales/ider_amazonicos/37_infraestructura_portuaria/features.geojson) |
| 38 | Infraestructura Terraportuarias | esriGeometryMultipoint | 1 | [`100.0 KB`](data/institucionales/ider_amazonicos/38_infraestructura_terraportuarias/features.gpkg) | [`669 B`](data/institucionales/ider_amazonicos/38_infraestructura_terraportuarias/features.geojson) |
| 39 | Concesiones No Maderables (Castañas) | esriGeometryPolygon | 1,170 | [`2.0 MB`](data/institucionales/ider_amazonicos/39_concesiones_no_maderables_castanas/features.gpkg) | [`4.1 MB`](data/institucionales/ider_amazonicos/39_concesiones_no_maderables_castanas/features.geojson) |
| 40 | Concesiones Forestal | esriGeometryPolygon | 245 | [`296.0 KB`](data/institucionales/ider_amazonicos/40_concesiones_forestal/features.gpkg) | [`436.9 KB`](data/institucionales/ider_amazonicos/40_concesiones_forestal/features.geojson) |
| 41 | Ríos | esriGeometryPolyline | 4,490 | [`6.2 MB`](data/institucionales/ider_amazonicos/41_rios/features.gpkg) | [`13.8 MB`](data/institucionales/ider_amazonicos/41_rios/features.geojson) |
| 42 | ZEE | esriGeometryPolygon | 3,599 | [`13.1 MB`](data/institucionales/ider_amazonicos/42_zee/features.gpkg) | [`29.4 MB`](data/institucionales/ider_amazonicos/42_zee/features.geojson) |
| 43 | Límite Político Administrativo | esriGeometryPolyline | 94 | [`2.1 MB`](data/institucionales/ider_amazonicos/43_limite_politico_administrativo/features.gpkg) | [`5.3 MB`](data/institucionales/ider_amazonicos/43_limite_politico_administrativo/features.geojson) |
| 44 | Área Político Administrativo | esriGeometryPolygon | 15 | [`2.1 MB`](data/institucionales/ider_amazonicos/44_area_politico_administrativo/features.gpkg) | [`5.2 MB`](data/institucionales/ider_amazonicos/44_area_politico_administrativo/features.geojson) |
| 48 | Unidades Ofertadas | esriGeometryPolygon | 118 | [`372.0 KB`](data/institucionales/ider_amazonicos/48_unidades_ofertadas/features.gpkg) | [`573.4 KB`](data/institucionales/ider_amazonicos/48_unidades_ofertadas/features.geojson) |
| 49 | Unidades de Aprovechamiento | esriGeometryPolygon | 497 | [`1.1 MB`](data/institucionales/ider_amazonicos/49_unidades_de_aprovechamiento/features.gpkg) | [`2.1 MB`](data/institucionales/ider_amazonicos/49_unidades_de_aprovechamiento/features.geojson) |
| 50 | Permisos Aprovechamiento Forestal | esriGeometryPolygon | 133 | [`552.0 KB`](data/institucionales/ider_amazonicos/50_permisos_aprovechamiento_forestal/features.gpkg) | [`994.1 KB`](data/institucionales/ider_amazonicos/50_permisos_aprovechamiento_forestal/features.geojson) |
| 51 | Concesiones Forestales | esriGeometryPolygon | 134 | [`684.0 KB`](data/institucionales/ider_amazonicos/51_concesiones_forestales/features.gpkg) | [`1.2 MB`](data/institucionales/ider_amazonicos/51_concesiones_forestales/features.geojson) |
| 53 | Arboles | esriGeometryPoint | — | _no incluida_ | _no incluida_ |
| 54 | Bloques Quinquenales | esriGeometryPolygon | 450 | [`840.0 KB`](data/institucionales/ider_amazonicos/54_bloques_quinquenales/features.gpkg) | [`1.6 MB`](data/institucionales/ider_amazonicos/54_bloques_quinquenales/features.geojson) |
| 55 | Parcelas de Corta | esriGeometryPolygon | 1,884 | [`1.4 MB`](data/institucionales/ider_amazonicos/55_parcelas_de_corta/features.gpkg) | [`2.9 MB`](data/institucionales/ider_amazonicos/55_parcelas_de_corta/features.geojson) |
| 57 | Comunidades Reconocidas | esriGeometryPoint | 24 | [`104.0 KB`](data/institucionales/ider_amazonicos/57_comunidades_reconocidas/features.gpkg) | [`22.0 KB`](data/institucionales/ider_amazonicos/57_comunidades_reconocidas/features.geojson) |
| 58 | Hitos | esriGeometryPoint | 938 | [`372.0 KB`](data/institucionales/ider_amazonicos/58_hitos/features.gpkg) | [`632.7 KB`](data/institucionales/ider_amazonicos/58_hitos/features.geojson) |
| 59 | Linderos | esriGeometryPolyline | 868 | [`3.0 MB`](data/institucionales/ider_amazonicos/59_linderos/features.gpkg) | [`7.3 MB`](data/institucionales/ider_amazonicos/59_linderos/features.geojson) |
| 60 | Área del Territorio Comunal | esriGeometryPolygon | 209 | [`9.6 MB`](data/institucionales/ider_amazonicos/60_area_del_territorio_comunal/features.gpkg) | [`24.6 MB`](data/institucionales/ider_amazonicos/60_area_del_territorio_comunal/features.geojson) |
| 61 | Área Inmatriculada | esriGeometryPolygon | 128 | [`3.4 MB`](data/institucionales/ider_amazonicos/61_area_inmatriculada/features.gpkg) | [`8.6 MB`](data/institucionales/ider_amazonicos/61_area_inmatriculada/features.geojson) |
| 62 | Clasificación de tierras por capacidad de uso mayor | esriGeometryPolygon | 253 | [`12.3 MB`](data/institucionales/ider_amazonicos/62_clasificacion_de_tierras_por_capacidad_de_uso_mayor/features.gpkg) | [`31.5 MB`](data/institucionales/ider_amazonicos/62_clasificacion_de_tierras_por_capacidad_de_uso_mayor/features.geojson) |
| 64 | Capitales | esriGeometryPoint | 14 | [`104.0 KB`](data/institucionales/ider_amazonicos/64_capitales/features.gpkg) | [`12.9 KB`](data/institucionales/ider_amazonicos/64_capitales/features.geojson) |
| 65 | Clasificacion de centros poblados | esriGeometryPoint | 907 | [`512.0 KB`](data/institucionales/ider_amazonicos/65_clasificacion_de_centros_poblados/features.gpkg) | [`831.9 KB`](data/institucionales/ider_amazonicos/65_clasificacion_de_centros_poblados/features.geojson) |
| 66 | Vía Terrestre | esriGeometryPolyline | 422 | [`2.8 MB`](data/institucionales/ider_amazonicos/66_via_terrestre/features.gpkg) | [`6.5 MB`](data/institucionales/ider_amazonicos/66_via_terrestre/features.geojson) |
| 68 | Áreas Costeras o Ribereñas | esriGeometryPolygon | 742 | [`3.2 MB`](data/institucionales/ider_amazonicos/68_areas_costeras_o_riberenas/features.gpkg) | [`6.7 MB`](data/institucionales/ider_amazonicos/68_areas_costeras_o_riberenas/features.geojson) |
| 69 | Flujo de Agua | esriGeometryPolygon | 123 | [`4.3 MB`](data/institucionales/ider_amazonicos/69_flujo_de_agua/features.gpkg) | [`10.9 MB`](data/institucionales/ider_amazonicos/69_flujo_de_agua/features.geojson) |
| 70 | Flujo de Agua Línea | esriGeometryPolyline | — | _no incluida_ | _no incluida_ |
| 71 | Curvas de Nivel | esriGeometryPolyline | 15,294 | [`61.4 MB`](data/institucionales/ider_amazonicos/71_curvas_de_nivel/features.gpkg) | [`151.3 MB`](data/institucionales/ider_amazonicos/71_curvas_de_nivel/features.geojson) |
| 73 | Situación de Límites | esriGeometryPolyline | 28 | [`1.2 MB`](data/institucionales/ider_amazonicos/73_situacion_de_limites/features.gpkg) | [`2.8 MB`](data/institucionales/ider_amazonicos/73_situacion_de_limites/features.geojson) |
| 74 | Límites Políticos Administrativo | esriGeometryPolyline | 28 | [`1.2 MB`](data/institucionales/ider_amazonicos/74_limites_politicos_administrativo/features.gpkg) | [`2.8 MB`](data/institucionales/ider_amazonicos/74_limites_politicos_administrativo/features.geojson) |
| 75 | Área Político Administrativa | esriGeometryPolygon | 17 | [`1.7 MB`](data/institucionales/ider_amazonicos/75_area_politico_administrativa/features.gpkg) | [`4.3 MB`](data/institucionales/ider_amazonicos/75_area_politico_administrativa/features.geojson) |

### INDECI_FONDES

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 1 | SEGUIMIENTO FONDES | esriGeometryPoint | 176 | [`192.0 KB`](data/institucionales/indeci_fondes/1_seguimiento_fondes/features.gpkg) | [`128.9 KB`](data/institucionales/indeci_fondes/1_seguimiento_fondes/features.geojson) |

### INFRAESTRUCTURA_SOCIAL

| ID | Nombre | Geometría | Features | GPKG | GeoJSON |
|---:|--------|-----------|---------:|------|---------|
| 0 | COMISARIAS | esriGeometryPoint | 2,283 | [`1.4 MB`](data/institucionales/infraestructura_social/0_comisarias/features.gpkg) | [`2.0 MB`](data/institucionales/infraestructura_social/0_comisarias/features.geojson) |
| 1 | EDUCACION | esriGeometryPoint | — | _no incluida_ | _no incluida_ |
| 2 | SALUD | esriGeometryPoint | — | _no incluida_ | _no incluida_ |
| 3 | BOMBEROS | esriGeometryPoint | — | _no incluida_ | _no incluida_ |

## 📁 PROYECTOS_ESPECIALES

