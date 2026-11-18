# H70 — clips y tropiezos

Medido 2026-11-11 18:55 con `scripts/analisis/costo_clips_tropiezos.py`.

### H70 — clips y tropiezos (pasos desde 2026-11-10 13:22; 1 % semanal ≈ 14 M EQ, ESTIMADO)

**Clips (CERTERO: conteo de doc + bitácora + disco)**

| | video a-roll | video b-roll | imagen | total clips |
|---|---|---|---|---|
| necesarios (doc: envíos → clips) | 42 → 84 | 24 → 24 | 38 → 76 | 184 |
| pegados (PEGAR → clips) | 34 → 68 | 42 → 42 | 46 → 92 | 202 |
| etiquetas distintas pegadas | 15 → 30 | 24 → 24 | 31 → 62 | 116 |
| reenvíos (PEGAR − distintas) | 19 | 18 | 15 | 52 |

LISTO 73 · DESCARGA 4 · mp4 en bajadas 29 · a-roll usado (takes del timeline) 42 · desperdicio pegados/distintas = 1.74× · pegados/necesarios = 1.10× · distintas/necesarios = 63% (< 100 % = parte se generó antes de la bitácora o sigue en curso)

**Costo (tokens MEDIDOS; % semanal DEDUCIDO)**

| concepto | real | óptimo | tropiezo | dato |
|---|---|---|---|---|
| FLOW | 2.33 % | 1.28 % | | MEDIDO |
| ↳ óptimo FLOW = envíos (15 a-roll · 24 b-roll · 31 imagen × mediana) 0.33 % + arranques (4 encargos) 0.06 % + descargas (54 videos) 0.26 % + coordinación 0.29 % + pre-bitácora 0.35 % | | | | DEDUCIDO (medianas × conteos) |
| EDICION | 1.26 % | 1.17 % | | MEDIDO |
| SISTEMA (a mitad de tanda) | 0.11 % | 0 | 0.11 % | MEDIDO |
| REFS·DOCS·ENTREGA·OTRO | 0.24 % | 0.24 % | | MEDIDO (tal cual) |
| ↳ reenvío · Veo: sin audio | | | 0.17 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · AVISO actividad inusual | | | 0.14 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · imagen rehecha (calidad) | | | 0.09 % | DEDUCIDO (palabra/herencia) |
| ↳ manejo de AVISO (coordinador) | | | 0.08 % | MEDIDO · causa DEDUCIDA |
| ↳ reenvío · repegado (pegado fallido) | | | 0.07 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · sin causa anotada | | | 0.07 % | DEDUCIDO (palabra/herencia) |
| ↳ edición: coordinador sobre rojos | | | 0.06 % | DEDUCIDO (palabra/herencia) |
| ↳ edición: rojo del cierre | | | 0.02 % | MEDIDO · causa DEDUCIDA |
| ↳ reenvío · política (rechazo) | | | 0.02 % | DEDUCIDO (palabra/herencia) |
| ↳ política (rechazo) | | | 0.01 % | MEDIDO · causa bitácora |
| ↳ AVISO actividad inusual | | | 0.01 % | MEDIDO · causa bitácora |
| ↳ relevo · ajuste «sin sonido» | | | 0.01 % | DEDUCIDO (palabra/herencia) |
| ↳ imagen rehecha (calidad) | | | 0.01 % | MEDIDO · causa bitácora (palabra) |
| ↳ Veo: sin audio | | | 0.01 % | MEDIDO · causa bitácora |
| ↳ timeout de captura (Chrome) | | | 0.00 % | MEDIDO · causa herramienta |
| ↳ error operativo del agente | | | 0.00 % | MEDIDO · causa bitácora (palabra) |
| ↳ error de herramienta Chrome | | | 0.00 % | MEDIDO · causa herramienta |
| variación (no asignable) | | | 0.35 % | resto: real − óptimo − tropiezos |
| **TOTAL** | **3.94 %** (55.2 M) | **2.70 %** (37.7 M) | **0.89 %** | |

⚠ 0.35 % de FLOW es PRE-BITÁCORA (antes de la 1.ª fila): entra tal cual en real y óptimo.

**Edición por pieza** (MEDIDO; rojo = pasos entre un cierre rojo y el verde)

| pieza | seg | editores | verde 1.er cierre | cierres rojos | base | rojo | corrección | relevo |
|---|---|---|---|---|---|---|---|---|
| ad2 | 45 | 1 | sí | 0 | 0.05 % | 0.00 % | 0.00 % | 0.00 % |
| ad4 | 42 | 1 | no | 4 | 0.12 % | 0.01 % | 0.00 % | 0.00 % |
| ad5 | 50 | 1 | no | 1 | 0.04 % | 0.01 % | 0.00 % | 0.00 % |
| ad7 | 42 | 1 | sí | 0 | 0.08 % | 0.00 % | 0.00 % | 0.00 % |

**Piezas (CERTERO)**

| pieza | necesarios a/b/i | pegados a/b/i | distintas a/b/i | LISTO | DESCARGA | mp4 | a-roll usado |
|---|---|---|---|---|---|---|---|
| ad1 | 7/0/1 | 0/0/0 | 0/0/0 | 0 | 0 | 0 | 7 |
| ad2 | 6/0/0 | 4/0/0 | 3/0/0 | 3 | 3 | 3 | 6 |
| ad3 | 7/0/1 | 0/0/0 | 0/0/0 | 0 | 0 | 0 | 7 |
| ad4 | 7/9/16 | 22/13/20 | 7/9/16 | 31 | 0 | 8 | 7 |
| ad5 | 0/15/15 | 0/29/26 | 0/15/15 | 32 | 1 | 18 | 0 |
| ad6 | 8/0/3 | 0/0/0 | 0/0/0 | 0 | 0 | 0 | 8 |
| ad7 | 7/0/2 | 8/0/0 | 5/0/0 | 7 | 0 | 0 | 7 |

**Agentes de Flow**

| agente | pestaña | rol | PEGAR | costo | |
|---|---|---|---|---|---|
| ab75b590 Sonnet drives Flow: ad6 downloads + ad7 | tab771534078 | base | 8 | 0.17 % | pre-bitácora |
| aa40f4a8 Flow: generar H70 ad4 (Pixar) | tab771534090 | base | 43 | 0.49 % |  |
| aea9989c Flow: b-roll H70 ad5 (Pixar) | tab771534117 | base | 35 | 0.31 % |  |
| ad7efbca Flow: completar y bajar H70 ad5 | tab771534128 | base | 17 | 0.36 % |  |
| aeb54c17 Flow H70 ad2 Omni + ad5 B7 | tab771534128 | encargo nuevo | 7 | 0.08 % |  |
| a0074b4f Flow H71 ad4+ad6 images+aroll | tab771534128 | relevo · ajuste «sin sonido» | 18 | 0.08 % |  |

**Las 10 ventanas con más extra**

| hora (UTC) | agente | etiqueta | costo | extra | tipo |
|---|---|---|---|---|---|
| 11-10T22:58:43 | ad7efbca | ad5 B9-video | 0.06 % | 0.06 % | reenvío · Veo: sin audio |
| 11-10T19:45:35 | aa40f4a8 | ad4 B1-video | 0.05 % | 0.05 % | reenvío · AVISO actividad inusual |
| 11-10T20:32:51 | aa40f4a8 | ad4 b2 | 0.05 % | 0.05 % | reenvío · AVISO actividad inusual |
| 11-10T22:40:27 | ad7efbca | ad5 B17-video | 0.05 % | 0.05 % | reenvío · Veo: sin audio |
| 11-10T22:49:11 | ad7efbca | ad5 B17-imagen | 0.03 % | 0.03 % | reenvío · repegado (pegado fallido) |
| 11-10T21:41:43 | aea9989c | ad5 B2-video | 0.02 % | 0.02 % | reenvío · sin causa anotada |
| 11-10T22:55:13 | ad7efbca | ad5 B17-video | 0.02 % | 0.02 % | reenvío · imagen rehecha (calidad) |
| 11-10T22:24:16 | ad7efbca | ad5 B7-imagen | 0.02 % | 0.02 % | reenvío · Veo: sin audio |
| 11-10T18:35:32 | ab75b590 | ad7 b3 | 0.02 % | 0.02 % | reenvío · AVISO actividad inusual |
| 11-10T22:46:19 | ad7efbca | ad5 B16-imagen | 0.02 % | 0.02 % | reenvío · imagen rehecha (calidad) |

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
