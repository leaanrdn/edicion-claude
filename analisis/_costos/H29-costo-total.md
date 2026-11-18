# H29 — costo total de la renovada (de las REFS a la entrega)

Medido 2026-11-11 21:01 con `scripts/analisis/costo_total_renovada.py` · 1 % semanal ≈ 14 M EQ_MODELO (ESTIMADO) · directo 58 % · 14-10 22:30 → 11-11 21:01

| etapa | % semanal | EQ_MODELO | coordinador | agentes | pasos |
|---|---|---|---|---|---|
| REFS | 1.20 % | 16.8 M | 15.5 M | 1.4 M | 532 |
| DOCS | 1.02 % | 14.3 M | 11.8 M | 2.5 M | 486 |
| FLOW | 5.93 % | 83.0 M | 46.3 M | 36.6 M | 2727 |
| EDICION | 6.71 % | 93.9 M | 81.9 M | 12.0 M | 3061 |
| ENTREGA | 0.15 % | 2.2 M | 2.2 M | 0.0 M | 73 |
| SISTEMA | 11.77 % | 164.7 M | 5.5 M | 159.2 M | 4310 |
| OTRO | 0.09 % | 1.2 M | 0.8 M | 0.4 M | 45 |
| **TOTAL** | **26.9 %** | **376.1 M** | | | |

## Clips y tropiezos (`costo_clips_tropiezos.py`)

### H29 — clips y tropiezos (pasos desde 2026-11-10 13:22; 1 % semanal ≈ 14 M EQ, ESTIMADO)

**Clips (CERTERO: conteo de doc + bitácora + disco)**

| | video a-roll | video b-roll | imagen | total clips |
|---|---|---|---|---|
| necesarios (doc: envíos → clips) | 21 → 42 | 58 → 58 | 62 → 124 | 224 |
| pegados (PEGAR → clips) | 22 → 44 | 70 → 70 | 65 → 130 | 244 |
| etiquetas distintas pegadas | 21 → 42 | 56 → 56 | 58 → 116 | 214 |
| reenvíos (PEGAR − distintas) | 1 | 14 | 7 | 22 |

LISTO 73 · DESCARGA 97 · mp4 en bajadas 97 · a-roll usado (takes del timeline) 48 · desperdicio pegados/distintas = 1.14× · pegados/necesarios = 1.09× · distintas/necesarios = 96% (< 100 % = parte se generó antes de la bitácora o sigue en curso)

**Costo (tokens MEDIDOS; % semanal DEDUCIDO)**

| concepto | real | óptimo | tropiezo | dato |
|---|---|---|---|---|
| FLOW | 2.42 % | 1.79 % | | MEDIDO |
| ↳ óptimo FLOW = envíos (21 a-roll · 56 b-roll · 58 imagen × mediana) 0.64 % + arranques (3 encargos) 0.04 % + descargas (98 videos) 0.47 % + coordinación 0.56 % + pre-bitácora 0.08 % | | | | DEDUCIDO (medianas × conteos) |
| EDICION | 1.87 % | 1.38 % | | MEDIDO |
| SISTEMA (a mitad de tanda) | 0.04 % | 0 | 0.04 % | MEDIDO |
| REFS·DOCS·ENTREGA·OTRO | 0.17 % | 0.17 % | | MEDIDO (tal cual) |
| ↳ edición: corrección | | | 0.30 % | MEDIDO · causa DEDUCIDA |
| ↳ edición: coordinador sobre rojos | | | 0.13 % | DEDUCIDO (palabra/herencia) |
| ↳ relevo · pestaña colgada / timeout | | | 0.07 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · Veo: sin audio | | | 0.07 % | DEDUCIDO (palabra/herencia) |
| ↳ edición: rojo del cierre | | | 0.06 % | MEDIDO · causa DEDUCIDA |
| ↳ reenvío · AVISO actividad inusual | | | 0.06 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · repegado (pegado fallido) | | | 0.05 % | DEDUCIDO (palabra/herencia) |
| ↳ relevo · contexto largo (corte) | | | 0.05 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · ajuste «sin sonido» | | | 0.04 % | DEDUCIDO (palabra/herencia) |
| ↳ AVISO actividad inusual | | | 0.03 % | MEDIDO · causa bitácora |
| ↳ manejo de AVISO (coordinador) | | | 0.02 % | MEDIDO · causa DEDUCIDA |
| ↳ error de herramienta Chrome | | | 0.02 % | MEDIDO · causa herramienta |
| ↳ timeout de captura (Chrome) | | | 0.01 % | MEDIDO · causa herramienta |
| ↳ ajuste «sin sonido» | | | 0.01 % | MEDIDO · causa bitácora (palabra) |
| ↳ reenvío · política (rechazo) | | | 0.01 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · error operativo del agente | | | 0.00 % | DEDUCIDO (palabra/herencia) |
| ↳ cupo cerrado (otro) | | | 0.00 % | MEDIDO · causa script |
| ↳ activo no encontrado (avatar/imagen) | | | 0.00 % | MEDIDO · causa bitácora |
| ↳ contexto largo (corte) | | | 0.00 % | MEDIDO · causa bitácora (palabra) |
| ↳ pestaña colgada / timeout | | | 0.00 % | MEDIDO · causa bitácora+herramienta |
| ↳ portapapeles: sin turno / freno | | | 0.00 % | MEDIDO · causa script |
| ↳ error operativo del agente | | | 0.00 % | MEDIDO · causa bitácora (palabra) |
| ↳ Veo: sin audio | | | 0.00 % | MEDIDO · causa bitácora |
| variación (no asignable) | | | 0.18 % | resto: real − óptimo − tropiezos |
| **TOTAL** | **4.50 %** (63.0 M) | **3.34 %** (46.7 M) | **0.98 %** | |

⚠ 0.08 % de FLOW es PRE-BITÁCORA (antes de la 1.ª fila): entra tal cual en real y óptimo.

**Edición por pieza** (MEDIDO; rojo = pasos entre un cierre rojo y el verde)

| pieza | seg | editores | verde 1.er cierre | cierres rojos | base | rojo | corrección | relevo |
|---|---|---|---|---|---|---|---|---|
| ad1 | 86 | 2 | sí | 0 | 0.05 % | 0.00 % | 0.03 % | 0.00 % |
| ad2 | 60 | 1 | no | 2 | 0.00 % | 0.00 % | 0.02 % | 0.00 % |
| ad3 | 53 | 2 | no | 6 | 0.06 % | 0.02 % | 0.03 % | 0.00 % |
| ad4 | 45 | 1 | sí | 1 | 0.00 % | 0.00 % | 0.04 % | 0.00 % |
| ad5 | 55 | 2 | no | 5 | 0.03 % | 0.04 % | 0.04 % | 0.00 % |
| ad6 | 42 | 1 | no | 3 | 0.00 % | 0.00 % | 0.02 % | 0.00 % |
| ad7 | 60 | 1 | no | 4 | 0.00 % | 0.00 % | 0.12 % | 0.00 % |

**Costo óptimo por unidad** (mediana de ventanas limpias; MEDIDO, todas las tandas con bitácora)

| unidad | mediana | % semanal | n limpias | n con tropiezo |
|---|---|---|---|---|
| envío de video a-roll (×2) | 82 k | 0.006 % | 128 | 16 |
| envío de video b-roll (×1) | 79 k | 0.006 % | 207 | 30 |
| envío de imagen (×2) | 49 k | 0.004 % | 259 | 29 |
| arranque + cierre de un agente de Flow (por encargo) | 193 k | 0.014 % | 15 agentes | |
| encargos (agentes sin falla) por pieza | 0.60 | | (mediana de tandas) | |
| descarga por video | 67 k | 0.005 % | 5 tandas | |
| coordinación FLOW por etiqueta | 58 k | 0.004 % | 5 tandas | |
| EDICION base por pieza editada (editor + coordinador, sin rojos/correcciones/relevos) | 2.61 M | 0.19 % | 5 tandas | |
| sólo el editor, piezas verdes al 1.er cierre | 0.74 M | 0.05 % | 3 piezas | |
| editor por segundo de video | 16 k | 0.001 % | 3 piezas | |
| coordinador EDICION por pieza | 2.50 M | 0.18 % | 5 tandas | |

**Renovada tipo (7 piezas; clips promedio por pieza de 31 piezas con doc: 6.4 video a-roll · 7.9 video b-roll · 10.1 imagen)**

| | FLOW | EDICION | REFS·DOCS·ENTREGA·OTRO | **TOTAL óptimo** |
|---|---|---|---|---|
| renovada tipo | 2.27 % | 1.30 % | 1.39 % | **4.97 %** (69.6 M) |

(REFS·DOCS·ENTREGA·OTRO = mediana de costo-total-renovadas.json (renovada entera); clips: 89 video a-roll · 55 video b-roll · 142 imagen)
