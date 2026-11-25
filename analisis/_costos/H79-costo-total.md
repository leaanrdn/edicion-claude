# H79 — costo total de la renovada (de las REFS a la entrega)

Medido 2026-11-24 21:37 con `scripts/analisis/costo_total_renovada.py` · 1 % semanal ≈ 12 M EQ_MODELO (ESTIMADO) · directo 63 % · 20-08 17:04 → 24-11 21:35

| etapa | % semanal | EQ_MODELO | coordinador | agentes | pasos |
|---|---|---|---|---|---|
| REFS | 0.45 % | 5.3 M | 2.2 M | 3.1 M | 166 |
| DOCS | 0.50 % | 5.9 M | 5.2 M | 0.7 M | 161 |
| FLOW | 5.49 % | 64.3 M | 26.8 M | 37.4 M | 2848 |
| EDICION | 4.00 % | 46.7 M | 30.4 M | 16.3 M | 1413 |
| ENTREGA | 0.43 % | 5.0 M | 5.0 M | 0.0 M | 79 |
| SISTEMA | 0.06 % | 0.7 M | 0.7 M | 0.0 M | 20 |
| OTRO | 0.05 % | 0.6 M | 0.0 M | 0.6 M | 10 |
| **TOTAL** | **11.0 %** | **128.5 M** | | | |

## Clips y tropiezos (`costo_clips_tropiezos.py`)

### H79 — clips y tropiezos (pasos desde 2026-11-10 13:22; 1 % semanal ≈ 12 M EQ, ESTIMADO)

**Clips (CERTERO: conteo de doc + bitácora + disco)**

| | video a-roll | video b-roll | imagen | total clips |
|---|---|---|---|---|
| necesarios (doc: envíos → clips) | 0 → 0 | 0 → 0 | 0 → 0 | 0 |
| pegados (PEGAR → clips) | 0 → 0 | 0 → 0 | 0 → 0 | 0 |
| etiquetas distintas pegadas | 0 → 0 | 0 → 0 | 0 → 0 | 0 |
| reenvíos (PEGAR − distintas) | 0 | 0 | 0 | 0 |

LISTO 0 · DESCARGA 0 · mp4 en bajadas 332 · a-roll usado (takes del timeline) 0 · 

**Costo (tokens MEDIDOS; % semanal DEDUCIDO)**

| concepto | real | óptimo | tropiezo | dato |
|---|---|---|---|---|
| FLOW | 5.49 % | 0.00 % | | MEDIDO |
| ↳ óptimo FLOW = envíos (0 a-roll · 0 b-roll · 0 imagen × mediana) 0.00 % + arranques (0 encargos) 0.00 % + descargas (0 videos) 0.00 % + coordinación 0.00 % + pre-bitácora 0.00 % | | | | DEDUCIDO (medianas × conteos) |
| EDICION | 3.78 % | 3.64 % | | MEDIDO |
| SISTEMA (a mitad de tanda) | 0.06 % | 0 | 0.06 % | MEDIDO |
| REFS·DOCS·ENTREGA·OTRO | 1.05 % | 1.05 % | | MEDIDO (tal cual) |
| ↳ edición: coordinador sobre rojos | | | 0.13 % | DEDUCIDO (palabra/herencia) |
| ↳ error de herramienta Chrome | | | 0.06 % | MEDIDO · causa herramienta |
| ↳ edición: relevo de editor | | | 0.02 % | MEDIDO · causa DEDUCIDA |
| ↳ error de comando (scripts de Flow) | | | 0.00 % | MEDIDO · causa script |
| variación (no asignable) | | | 5.43 % | resto: real − óptimo − tropiezos |
| **TOTAL** | **10.39 %** (121.6 M) | **4.69 %** (54.9 M) | **0.27 %** | |

**Edición por pieza** (MEDIDO; rojo = pasos entre un cierre rojo y el verde)

| pieza | seg | editores | verde 1.er cierre | cierres rojos | base | rojo | corrección | relevo |
|---|---|---|---|---|---|---|---|---|
| ad1 | 0 | 2 | — (sin cierre) | 0 | 0.48 % | 0.00 % | 0.00 % | 0.01 % |
| ad2 | 0 | 1 | — (sin cierre) | 0 | 0.19 % | 0.00 % | 0.00 % | 0.00 % |
| ad4 | 0 | 1 | — (sin cierre) | 0 | 0.21 % | 0.00 % | 0.00 % | 0.00 % |
| ad5 | 0 | 2 | — (sin cierre) | 0 | 0.41 % | 0.00 % | 0.00 % | 0.01 % |
| ad6 | 0 | 1 | — (sin cierre) | 0 | 0.01 % | 0.00 % | 0.00 % | 0.00 % |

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
| EDICION base por pieza editada (editor + coordinador, sin rojos/correcciones/relevos) | 3.54 M | 0.30 % | 8 tandas | |
| sólo el editor, piezas verdes al 1.er cierre | 0.74 M | 0.06 % | 7 piezas | |
| editor por segundo de video | 16 k | 0.001 % | 7 piezas | |
| coordinador EDICION por pieza | 3.64 M | 0.31 % | 8 tandas | |

**Renovada tipo (7 piezas; clips promedio por pieza de 31 piezas con doc: 6.4 video a-roll · 7.9 video b-roll · 10.1 imagen)**

| | FLOW | EDICION | REFS·DOCS·ENTREGA·OTRO | **TOTAL óptimo** |
|---|---|---|---|---|
| renovada tipo | 3.04 % | 2.12 % | 1.44 % | **6.59 %** (77.1 M) |

(REFS·DOCS·ENTREGA·OTRO = mediana de costo-total-renovadas.json (renovada entera); clips: 89 video a-roll · 55 video b-roll · 142 imagen)
