# H71 — costo total de la renovada (de las REFS a la entrega)

Medido 2026-11-11 18:56 con `scripts/analisis/costo_total_renovada.py` · 1 % semanal ≈ 14 M EQ_MODELO (ESTIMADO) · directo 75 % · 06-11 11:12 → 11-11 18:55

| etapa | % semanal | EQ_MODELO | coordinador | agentes | pasos |
|---|---|---|---|---|---|
| REFS | 0.68 % | 9.5 M | 6.1 M | 3.3 M | 582 |
| DOCS | 0.64 % | 9.0 M | 7.8 M | 1.2 M | 670 |
| FLOW | 2.60 % | 36.4 M | 13.0 M | 23.4 M | 1599 |
| EDICION | 1.67 % | 23.3 M | 15.7 M | 7.7 M | 1179 |
| ENTREGA | 0.05 % | 0.6 M | 0.6 M | 0.0 M | 18 |
| SISTEMA | 0.52 % | 7.3 M | 1.1 M | 6.2 M | 625 |
| OTRO | 0.03 % | 0.4 M | 0.1 M | 0.3 M | 28 |
| **TOTAL** | **6.2 %** | **86.6 M** | | | |

## Clips y tropiezos (`costo_clips_tropiezos.py`)

### H71 — clips y tropiezos (pasos desde 2026-11-10 13:22; 1 % semanal ≈ 14 M EQ, ESTIMADO)

**Clips (CERTERO: conteo de doc + bitácora + disco)**

| | video a-roll | video b-roll | imagen | total clips |
|---|---|---|---|---|
| necesarios (doc: envíos → clips) | 53 → 106 | 31 → 31 | 49 → 98 | 235 |
| pegados (PEGAR → clips) | 67 → 134 | 35 → 35 | 61 → 122 | 291 |
| etiquetas distintas pegadas | 53 → 106 | 31 → 31 | 49 → 98 | 235 |
| reenvíos (PEGAR − distintas) | 14 | 4 | 12 | 30 |

LISTO 115 · DESCARGA 93 · mp4 en bajadas 31 · a-roll usado (takes del timeline) 54 · desperdicio pegados/distintas = 1.24× · pegados/necesarios = 1.24× · distintas/necesarios = 100% (< 100 % = parte se generó antes de la bitácora o sigue en curso)

**Costo (tokens MEDIDOS; % semanal DEDUCIDO)**

| concepto | real | óptimo | tropiezo | dato |
|---|---|---|---|---|
| FLOW | 2.49 % | 1.97 % | | MEDIDO |
| ↳ óptimo FLOW = envíos (53 a-roll · 31 b-roll · 49 imagen × mediana) 0.66 % + arranques (3 encargos) 0.04 % + descargas (137 videos) 0.65 % + coordinación 0.54 % + pre-bitácora 0.08 % | | | | DEDUCIDO (medianas × conteos) |
| EDICION | 1.42 % | 1.21 % | | MEDIDO |
| SISTEMA (a mitad de tanda) | 0.08 % | 0 | 0.08 % | MEDIDO |
| REFS·DOCS·ENTREGA·OTRO | 0.14 % | 0.14 % | | MEDIDO (tal cual) |
| ↳ edición: rojo del cierre | | | 0.13 % | MEDIDO · causa DEDUCIDA |
| ↳ edición: coordinador sobre rojos | | | 0.08 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · repegado (pegado fallido) | | | 0.08 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · pestaña colgada / timeout | | | 0.07 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · AVISO actividad inusual | | | 0.04 % | DEDUCIDO (palabra/herencia) |
| ↳ timeout de captura (Chrome) | | | 0.04 % | MEDIDO · causa herramienta |
| ↳ reenvío · sin causa anotada | | | 0.03 % | DEDUCIDO (palabra/herencia) |
| ↳ relevo · ajuste «sin sonido» | | | 0.03 % | DEDUCIDO (palabra/herencia) |
| ↳ relevo · pestaña colgada / timeout | | | 0.02 % | DEDUCIDO (palabra/herencia) |
| ↳ AVISO actividad inusual | | | 0.02 % | MEDIDO · causa bitácora |
| ↳ error operativo del agente | | | 0.02 % | MEDIDO · causa bitácora (palabra) |
| ↳ error de herramienta Chrome | | | 0.02 % | MEDIDO · causa herramienta |
| ↳ reenvío · imagen rehecha (calidad) | | | 0.01 % | DEDUCIDO (palabra/herencia) |
| ↳ manejo de AVISO (coordinador) | | | 0.01 % | MEDIDO · causa DEDUCIDA |
| ↳ pestaña colgada / timeout | | | 0.01 % | MEDIDO · causa bitácora+herramienta |
| ↳ error de comando (scripts de Flow) | | | 0.00 % | MEDIDO · causa script |
| ↳ descarga repetida | | | 0.00 % | MEDIDO · causa bitácora (palabra) |
| variación (no asignable) | | | 0.12 % | resto: real − óptimo − tropiezos |
| **TOTAL** | **4.14 %** (57.9 M) | **3.32 %** (46.5 M) | **0.70 %** | |

⚠ 0.08 % de FLOW es PRE-BITÁCORA (antes de la 1.ª fila): entra tal cual en real y óptimo.

**Edición por pieza** (MEDIDO; rojo = pasos entre un cierre rojo y el verde)

| pieza | seg | editores | verde 1.er cierre | cierres rojos | base | rojo | corrección | relevo |
|---|---|---|---|---|---|---|---|---|
| ad1 | 47 | 1 | no | 2 | 0.02 % | 0.07 % | 0.00 % | 0.00 % |
| ad2 | 42 | 1 | no | 2 | 0.04 % | 0.01 % | 0.00 % | 0.00 % |
| ad5 | 44 | 1 | no | 10 | 0.03 % | 0.05 % | 0.00 % | 0.00 % |
| ad7 | 40 | 1 | sí | 1 | 0.04 % | 0.00 % | 0.00 % | 0.00 % |

**Costo óptimo por unidad** (mediana de ventanas limpias; MEDIDO, todas las tandas con bitácora)

| unidad | mediana | % semanal | n limpias | n con tropiezo |
|---|---|---|---|---|
| envío de video a-roll (×2) | 82 k | 0.006 % | 128 | 16 |
| envío de video b-roll (×1) | 79 k | 0.006 % | 207 | 30 |
| envío de imagen (×2) | 49 k | 0.004 % | 259 | 29 |
| arranque + cierre de un agente de Flow (por encargo) | 193 k | 0.014 % | 15 agentes | |
| encargos (agentes sin falla) por pieza | 0.60 | | (mediana de tandas) | |
| descarga por video | 67 k | 0.005 % | 5 tandas | |
| coordinación FLOW por etiqueta | 57 k | 0.004 % | 5 tandas | |
| EDICION base por pieza editada (editor + coordinador, sin rojos/correcciones/relevos) | 2.42 M | 0.17 % | 5 tandas | |
| sólo el editor, piezas verdes al 1.er cierre | 0.74 M | 0.05 % | 3 piezas | |
| editor por segundo de video | 16 k | 0.001 % | 3 piezas | |
| coordinador EDICION por pieza | 2.59 M | 0.18 % | 5 tandas | |

**Renovada tipo (7 piezas; clips promedio por pieza de 31 piezas con doc: 6.4 video a-roll · 7.9 video b-roll · 10.1 imagen)**

| | FLOW | EDICION | REFS·DOCS·ENTREGA·OTRO | **TOTAL óptimo** |
|---|---|---|---|---|
| renovada tipo | 2.27 % | 1.21 % | 1.39 % | **4.87 %** (68.1 M) |

(REFS·DOCS·ENTREGA·OTRO = mediana de costo-total-renovadas.json (renovada entera); clips: 89 video a-roll · 55 video b-roll · 142 imagen)
