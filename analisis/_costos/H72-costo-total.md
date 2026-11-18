# H72 — costo total de la renovada (de las REFS a la entrega)

Medido 2026-11-11 18:56 con `scripts/analisis/costo_total_renovada.py` · 1 % semanal ≈ 14 M EQ_MODELO (ESTIMADO) · directo 79 % · 06-11 11:12 → 11-11 18:55

| etapa | % semanal | EQ_MODELO | coordinador | agentes | pasos |
|---|---|---|---|---|---|
| REFS | 0.59 % | 8.3 M | 6.8 M | 1.5 M | 534 |
| DOCS | 0.72 % | 10.0 M | 9.3 M | 0.7 M | 672 |
| FLOW | 4.37 % | 61.1 M | 19.3 M | 41.8 M | 2590 |
| EDICION | 1.88 % | 26.3 M | 13.9 M | 12.4 M | 1229 |
| ENTREGA | 0.03 % | 0.4 M | 0.4 M | 0.0 M | 11 |
| SISTEMA | 0.60 % | 8.4 M | 1.7 M | 6.7 M | 650 |
| OTRO | 0.02 % | 0.3 M | 0.1 M | 0.2 M | 21 |
| **TOTAL** | **8.2 %** | **114.8 M** | | | |

## Clips y tropiezos (`costo_clips_tropiezos.py`)

### H72 — clips y tropiezos (pasos desde 2026-11-10 13:22; 1 % semanal ≈ 14 M EQ, ESTIMADO)

**Clips (CERTERO: conteo de doc + bitácora + disco)**

| | video a-roll | video b-roll | imagen | total clips |
|---|---|---|---|---|
| necesarios (doc: envíos → clips) | 43 → 86 | 105 → 105 | 127 → 254 | 445 |
| pegados (PEGAR → clips) | 49 → 98 | 129 → 129 | 132 → 264 | 491 |
| etiquetas distintas pegadas | 43 → 86 | 105 → 105 | 124 → 248 | 439 |
| reenvíos (PEGAR − distintas) | 6 | 24 | 8 | 38 |

LISTO 151 · DESCARGA 153 · mp4 en bajadas 103 · a-roll usado (takes del timeline) 43 · desperdicio pegados/distintas = 1.12× · pegados/necesarios = 1.10× · distintas/necesarios = 99% (< 100 % = parte se generó antes de la bitácora o sigue en curso)

**Costo (tokens MEDIDOS; % semanal DEDUCIDO)**

| concepto | real | óptimo | tropiezo | dato |
|---|---|---|---|---|
| FLOW | 4.27 % | 3.45 % | | MEDIDO |
| ↳ óptimo FLOW = envíos (43 a-roll · 105 b-roll · 124 imagen × mediana) 1.28 % + arranques (2 encargos) 0.03 % + descargas (191 videos) 0.91 % + coordinación 1.11 % + pre-bitácora 0.12 % | | | | DEDUCIDO (medianas × conteos) |
| EDICION | 1.66 % | 1.30 % | | MEDIDO |
| SISTEMA (a mitad de tanda) | 0.09 % | 0 | 0.09 % | MEDIDO |
| REFS·DOCS·ENTREGA·OTRO | 0.16 % | 0.16 % | | MEDIDO (tal cual) |
| ↳ edición: rojo del cierre | | | 0.31 % | MEDIDO · causa DEDUCIDA |
| ↳ manejo de AVISO (coordinador) | | | 0.22 % | MEDIDO · causa DEDUCIDA |
| ↳ relevo · AVISO actividad inusual | | | 0.18 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · repegado (pegado fallido) | | | 0.09 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · imagen rehecha (calidad) | | | 0.06 % | DEDUCIDO (palabra/herencia) |
| ↳ error de herramienta Chrome | | | 0.06 % | MEDIDO · causa herramienta |
| ↳ reenvío · AVISO actividad inusual | | | 0.05 % | DEDUCIDO (palabra/herencia) |
| ↳ edición: coordinador sobre rojos | | | 0.05 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · Veo: sin audio | | | 0.05 % | DEDUCIDO (palabra/herencia) |
| ↳ relevo · contexto largo (corte) | | | 0.04 % | DEDUCIDO (palabra/herencia) |
| ↳ AVISO actividad inusual | | | 0.03 % | MEDIDO · causa bitácora |
| ↳ imagen rehecha (calidad) | | | 0.03 % | MEDIDO · causa bitácora (palabra) |
| ↳ reenvío · cupo cerrado (otro) | | | 0.02 % | DEDUCIDO (palabra/herencia) |
| ↳ relevo · pestaña colgada / timeout | | | 0.01 % | DEDUCIDO (palabra/herencia) |
| ↳ Veo: sin audio | | | 0.01 % | MEDIDO · causa bitácora |
| ↳ portapapeles: sin turno / freno | | | 0.01 % | MEDIDO · causa script |
| ↳ reenvío · sin causa anotada | | | 0.01 % | DEDUCIDO (palabra/herencia) |
| ↳ contexto largo (corte) | | | 0.01 % | MEDIDO · causa bitácora (palabra) |
| ↳ cupo cerrado (otro) | | | 0.01 % | MEDIDO · causa script |
| ↳ timeout de captura (Chrome) | | | 0.01 % | MEDIDO · causa herramienta |
| ↳ falla de UI (predicción) | | | 0.01 % | MEDIDO · causa script |
| ↳ error operativo del agente | | | 0.01 % | MEDIDO · causa bitácora (palabra) |
| ↳ reenvío · ajuste «sin sonido» | | | 0.00 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · error operativo del agente | | | 0.00 % | DEDUCIDO (palabra/herencia) |
| ↳ error de comando (scripts de Flow) | | | 0.00 % | MEDIDO · causa script |
| ↳ activo no encontrado (avatar/imagen) | | | 0.00 % | MEDIDO · causa bitácora |
| variación (no asignable) | | | -0.08 % | resto: real − óptimo − tropiezos |
| **TOTAL** | **6.19 %** (86.6 M) | **4.91 %** (68.7 M) | **1.36 %** | |

⚠ 0.12 % de FLOW es PRE-BITÁCORA (antes de la 1.ª fila): entra tal cual en real y óptimo.

**Edición por pieza** (MEDIDO; rojo = pasos entre un cierre rojo y el verde)

| pieza | seg | editores | verde 1.er cierre | cierres rojos | base | rojo | corrección | relevo |
|---|---|---|---|---|---|---|---|---|
| ad1 | 47 | 1 | no | 7 | 0.03 % | 0.06 % | 0.00 % | 0.00 % |
| ad2 | 47 | 1 | no | 4 | 0.05 % | 0.07 % | 0.00 % | 0.00 % |
| ad4 | 43 | 1 | no | 4 | 0.02 % | 0.05 % | 0.00 % | 0.00 % |
| ad5 | 46 | 1 | no | 6 | 0.09 % | 0.07 % | 0.00 % | 0.00 % |
| ad6 | 46 | 1 | no | 4 | 0.04 % | 0.02 % | 0.00 % | 0.00 % |
| ad7 | 45 | 1 | no | 3 | 0.18 % | 0.04 % | 0.00 % | 0.00 % |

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
