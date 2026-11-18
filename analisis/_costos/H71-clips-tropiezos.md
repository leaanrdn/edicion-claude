# H71 — clips y tropiezos

Medido 2026-11-11 18:55 con `scripts/analisis/costo_clips_tropiezos.py`.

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

**Piezas (CERTERO)**

| pieza | necesarios a/b/i | pegados a/b/i | distintas a/b/i | LISTO | DESCARGA | mp4 | a-roll usado |
|---|---|---|---|---|---|---|---|
| ad1 | 8/0/2 | 9/0/3 | 8/0/2 | 10 | 8 | 0 | 8 |
| ad2 | 7/1/3 | 9/1/3 | 7/1/3 | 5 | 10 | 1 | 8 |
| ad3 | 8/1/7 | 11/1/7 | 8/1/7 | 7 | 9 | 1 | 8 |
| ad4 | 8/1/2 | 8/2/4 | 8/1/2 | 11 | 9 | 1 | 8 |
| ad5 | 7/14/15 | 8/14/17 | 7/14/15 | 26 | 22 | 14 | 7 |
| ad6 | 7/14/15 | 7/17/18 | 7/14/15 | 36 | 21 | 14 | 7 |
| ad7 | 8/0/5 | 15/0/9 | 8/0/5 | 20 | 14 | 0 | 8 |

**Agentes de Flow**

| agente | pestaña | rol | PEGAR | costo | |
|---|---|---|---|---|---|
| a184e05b Flow H71 ad1 images+aroll | tab771534128 | base | 12 | 0.11 % | pre-bitácora |
| a0074b4f Flow H71 ad4+ad6 images+aroll | tab771534128 | relevo · ajuste «sin sonido» | 18 | 0.08 % |  |
| a16938b7 Flow H71 b-roll ad4 B1 + ad6 | tab771534128 | relevo · ajuste «sin sonido» | 38 | 0.25 % |  |
| afe5dcab Flow H71 ad7 Horacio pizarra | tab771534128 | encargo nuevo | 15 | 0.18 % |  |
| a9b6f813 Flow H71 ad7 redo white board | tab771534128 | relevo · pestaña colgada / timeout | 9 | 0.14 % |  |
| a230d064 Flow H71 ad2+ad3 generation | tab771534128 | encargo nuevo | 30 | 0.39 % |  |
| aab948f3 Flow H71 ad5 Jorge generation | tab771534195 | base | 41 | 0.45 % |  |

**Las 10 ventanas con más extra**

| hora (UTC) | agente | etiqueta | costo | extra | tipo |
|---|---|---|---|---|---|
| 11-11T01:43:01 | afe5dcab | ad7 b8 | 0.03 % | 0.02 % | timeout de captura (Chrome) |
| 11-11T01:26:05 | afe5dcab | ad7 img1 | 0.02 % | 0.02 % | reenvío · repegado (pegado fallido) |
| 11-11T02:35:47 | a230d064 | ad3 b3 | 0.02 % | 0.02 % | AVISO actividad inusual |
| 11-10T23:56:31 | a184e05b | ad1 img1 | 0.02 % | 0.02 % | reenvío · sin causa anotada |
| 11-11T00:33:31 | a0074b4f | ad6 b7 | 0.02 % | 0.02 % | relevo · ajuste «sin sonido» |
| 11-11T04:00:02 | aab948f3 | ad2 b5 | 0.01 % | 0.01 % | reenvío · AVISO actividad inusual |
| 11-11T02:03:02 | a9b6f813 | ad7 img4 | 0.01 % | 0.01 % | reenvío · imagen rehecha (calidad) |
| 11-11T02:41:03 | a230d064 | ad3 b2 | 0.01 % | 0.01 % | reenvío · AVISO actividad inusual |
| 11-11T00:53:56 | a16938b7 | ad4 B1-imagen | 0.01 % | 0.01 % | reenvío · repegado (pegado fallido) |
| 11-11T02:01:23 | a9b6f813 | ad7 img2 | 0.01 % | 0.01 % | reenvío · pestaña colgada / timeout |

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
