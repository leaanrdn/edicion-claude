# H77 — costo total de la renovada (de las REFS a la entrega)

Medido 2026-11-18 17:22 con `scripts/analisis/costo_total_renovada.py` · 1 % semanal ≈ 12 M EQ_MODELO (ESTIMADO) · directo 55 % · 13-11 18:47 → 18-11 17:21

| etapa | % semanal | EQ_MODELO | coordinador | agentes | pasos |
|---|---|---|---|---|---|
| REFS | 0.53 % | 6.3 M | 6.2 M | 0.0 M | 158 |
| DOCS | 0.13 % | 1.6 M | 1.5 M | 0.0 M | 41 |
| FLOW | 1.43 % | 16.8 M | 15.3 M | 1.5 M | 491 |
| EDICION | 4.53 % | 53.0 M | 36.5 M | 16.4 M | 2049 |
| ENTREGA | 0.04 % | 0.5 M | 0.5 M | 0.0 M | 13 |
| SISTEMA | 0.10 % | 1.2 M | 1.2 M | 0.0 M | 29 |
| OTRO | 0.09 % | 1.1 M | 0.9 M | 0.1 M | 26 |
| **TOTAL** | **6.9 %** | **80.3 M** | | | |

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
| FLOW | 1.43 % | 0.00 % | | MEDIDO |
| ↳ óptimo FLOW = envíos (0 a-roll · 0 b-roll · 0 imagen × mediana) 0.00 % + arranques (0 encargos) 0.00 % + descargas (0 videos) 0.00 % + coordinación 0.00 % + pre-bitácora 0.00 % | | | | DEDUCIDO (medianas × conteos) |
| EDICION | 4.53 % | 3.71 % | | MEDIDO |
| SISTEMA (a mitad de tanda) | 0.10 % | 0 | 0.10 % | MEDIDO |
| REFS·DOCS·ENTREGA·OTRO | 0.80 % | 0.80 % | | MEDIDO (tal cual) |
| ↳ edición: corrección | | | 0.62 % | MEDIDO · causa DEDUCIDA |
| ↳ edición: coordinador sobre rojos | | | 0.14 % | DEDUCIDO (palabra/herencia) |
| ↳ edición: rojo del cierre | | | 0.04 % | MEDIDO · causa DEDUCIDA |
| ↳ edición: relevo de editor | | | 0.02 % | MEDIDO · causa DEDUCIDA |
| variación (no asignable) | | | 1.43 % | resto: real − óptimo − tropiezos |
| **TOTAL** | **6.87 %** (80.3 M) | **4.52 %** (52.9 M) | **0.91 %** | |

**Edición por pieza** (MEDIDO; rojo = pasos entre un cierre rojo y el verde)

| pieza | seg | editores | verde 1.er cierre | cierres rojos | base | rojo | corrección | relevo |
|---|---|---|---|---|---|---|---|---|
| ad1 | 48 | 2 | no | 2 | 0.08 % | 0.01 % | 0.06 % | 0.00 % |
| ad2 | 57 | 2 | sí | 1 | 0.07 % | 0.00 % | 0.07 % | 0.00 % |
| ad3 | 53 | 4 | sí | 1 | 0.06 % | 0.00 % | 0.23 % | 0.00 % |
| ad4 | 48 | 2 | no | 2 | 0.06 % | 0.01 % | 0.04 % | 0.00 % |
| ad5 | 51 | 2 | no | 1 | 0.08 % | 0.00 % | 0.07 % | 0.00 % |
| ad6 | 55 | 4 | sí | 2 | 0.14 % | 0.01 % | 0.15 % | 0.02 % |

**Costo óptimo por unidad** (mediana de ventanas limpias; MEDIDO, todas las tandas con bitácora)

| unidad | mediana | % semanal | n limpias | n con tropiezo |
|---|---|---|---|---|
| envío de video a-roll (×2) | 78 k | 0.007 % | 168 | 21 |
| envío de video b-roll (×1) | 80 k | 0.007 % | 239 | 35 |
| envío de imagen (×2) | 54 k | 0.005 % | 305 | 36 |
| arranque + cierre de un agente de Flow (por encargo) | 219 k | 0.019 % | 19 agentes | |
| encargos (agentes sin falla) por pieza | 0.43 | | (mediana de tandas) | |
| descarga por video | 73 k | 0.006 % | 7 tandas | |
| coordinación FLOW por etiqueta | 73 k | 0.006 % | 7 tandas | |
| EDICION base por pieza editada (editor + coordinador, sin rojos/correcciones/relevos) | 3.48 M | 0.30 % | 8 tandas | |
| sólo el editor, piezas verdes al 1.er cierre | 0.74 M | 0.06 % | 7 piezas | |
| editor por segundo de video | 16 k | 0.001 % | 7 piezas | |
| coordinador EDICION por pieza | 3.59 M | 0.31 % | 8 tandas | |

**Renovada tipo (7 piezas; clips promedio por pieza de 31 piezas con doc: 6.4 video a-roll · 7.9 video b-roll · 10.1 imagen)**

| | FLOW | EDICION | REFS·DOCS·ENTREGA·OTRO | **TOTAL óptimo** |
|---|---|---|---|---|
| renovada tipo | 3.03 % | 2.08 % | 1.39 % | **6.50 %** (76.1 M) |

(REFS·DOCS·ENTREGA·OTRO = mediana de costo-total-renovadas.json (renovada entera); clips: 89 video a-roll · 55 video b-roll · 142 imagen)
