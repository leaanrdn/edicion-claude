# H77 — costo total de la renovada (de las REFS a la entrega)

Medido 2026-11-16 01:21 con `scripts/analisis/costo_total_renovada.py` · 1 % semanal ≈ 12 M EQ_MODELO (ESTIMADO) · directo 51 % · 13-11 18:47 → 16-11 01:21

| etapa | % semanal | EQ_MODELO | coordinador | agentes | pasos |
|---|---|---|---|---|---|
| REFS | 0.47 % | 5.5 M | 5.5 M | 0.0 M | 132 |
| DOCS | 0.06 % | 0.7 M | 0.7 M | 0.0 M | 12 |
| FLOW | 1.19 % | 13.9 M | 13.9 M | 0.0 M | 391 |
| EDICION | 2.08 % | 24.3 M | 18.0 M | 6.3 M | 876 |
| ENTREGA | 0.04 % | 0.4 M | 0.4 M | 0.0 M | 11 |
| SISTEMA | 1.27 % | 14.9 M | 1.1 M | 13.8 M | 400 |
| **TOTAL** | **5.1 %** | **59.7 M** | | | |

## Clips y tropiezos (`costo_clips_tropiezos.py`)

### H77 — clips y tropiezos (pasos desde 2026-11-10 13:22; 1 % semanal ≈ 12 M EQ, ESTIMADO)

**Clips (CERTERO: conteo de doc + bitácora + disco)**

| | video a-roll | video b-roll | imagen | total clips |
|---|---|---|---|---|
| necesarios (doc: envíos → clips) | 0 → 0 | 0 → 0 | 0 → 0 | 0 |
| pegados (PEGAR → clips) | 0 → 0 | 0 → 0 | 0 → 0 | 0 |
| etiquetas distintas pegadas | 0 → 0 | 0 → 0 | 0 → 0 | 0 |
| reenvíos (PEGAR − distintas) | 0 | 0 | 0 | 0 |

LISTO 0 · DESCARGA 0 · mp4 en bajadas 0 · a-roll usado (takes del timeline) 0 · 

**Costo (tokens MEDIDOS; % semanal DEDUCIDO)**

| concepto | real | óptimo | tropiezo | dato |
|---|---|---|---|---|
| FLOW | 1.19 % | 0.00 % | | MEDIDO |
| ↳ óptimo FLOW = envíos (0 a-roll · 0 b-roll · 0 imagen × mediana) 0.00 % + arranques (0 encargos) 0.00 % + descargas (0 videos) 0.00 % + coordinación 0.00 % + pre-bitácora 0.00 % | | | | DEDUCIDO (medianas × conteos) |
| EDICION | 2.08 % | 2.00 % | | MEDIDO |
| SISTEMA (a mitad de tanda) | 1.29 % | 0 | 1.29 % | MEDIDO |
| REFS·DOCS·ENTREGA·OTRO | 0.56 % | 0.56 % | | MEDIDO (tal cual) |
| ↳ edición: rojo del cierre | | | 0.04 % | MEDIDO · causa DEDUCIDA |
| ↳ edición: coordinador sobre rojos | | | 0.02 % | DEDUCIDO (palabra/herencia) |
| ↳ edición: relevo de editor | | | 0.02 % | MEDIDO · causa DEDUCIDA |
| variación (no asignable) | | | 1.19 % | resto: real − óptimo − tropiezos |
| **TOTAL** | **5.12 %** (60.0 M) | **2.57 %** (30.0 M) | **1.37 %** | |

**Edición por pieza** (MEDIDO; rojo = pasos entre un cierre rojo y el verde)

| pieza | seg | editores | verde 1.er cierre | cierres rojos | base | rojo | corrección | relevo |
|---|---|---|---|---|---|---|---|---|
| ad1 | 49 | 1 | no | 2 | 0.08 % | 0.01 % | 0.00 % | 0.00 % |
| ad2 | 60 | 1 | sí | 0 | 0.07 % | 0.00 % | 0.00 % | 0.00 % |
| ad3 | 54 | 1 | sí | 0 | 0.06 % | 0.00 % | 0.00 % | 0.00 % |
| ad4 | 49 | 1 | no | 2 | 0.06 % | 0.01 % | 0.00 % | 0.00 % |
| ad5 | 52 | 1 | no | 1 | 0.08 % | 0.00 % | 0.00 % | 0.00 % |
| ad6 | 53 | 2 | sí | 1 | 0.14 % | 0.01 % | 0.00 % | 0.02 % |

**Costo óptimo por unidad** (mediana de ventanas limpias; MEDIDO, todas las tandas con bitácora)

| unidad | mediana | % semanal | n limpias | n con tropiezo |
|---|---|---|---|---|
| envío de video a-roll (×2) | 78 k | 0.007 % | 168 | 21 |
| envío de video b-roll (×1) | 80 k | 0.007 % | 239 | 35 |
| envío de imagen (×2) | 54 k | 0.005 % | 305 | 36 |
| arranque + cierre de un agente de Flow (por encargo) | 219 k | 0.019 % | 19 agentes | |
| encargos (agentes sin falla) por pieza | 0.43 | | (mediana de tandas) | |
| descarga por video | 73 k | 0.006 % | 7 tandas | |
| coordinación FLOW por etiqueta | 77 k | 0.007 % | 7 tandas | |
| EDICION base por pieza editada (editor + coordinador, sin rojos/correcciones/relevos) | 3.12 M | 0.27 % | 8 tandas | |
| sólo el editor, piezas verdes al 1.er cierre | 0.74 M | 0.06 % | 9 piezas | |
| editor por segundo de video | 14 k | 0.001 % | 9 piezas | |
| coordinador EDICION por pieza | 2.79 M | 0.24 % | 8 tandas | |

**Renovada tipo (7 piezas; clips promedio por pieza de 31 piezas con doc: 6.4 video a-roll · 7.9 video b-roll · 10.1 imagen)**

| | FLOW | EDICION | REFS·DOCS·ENTREGA·OTRO | **TOTAL óptimo** |
|---|---|---|---|---|
| renovada tipo | 3.09 % | 1.86 % | 1.62 % | **6.57 %** (76.9 M) |

(REFS·DOCS·ENTREGA·OTRO = mediana de costo-total-renovadas.json (renovada entera); clips: 89 video a-roll · 55 video b-roll · 142 imagen)
