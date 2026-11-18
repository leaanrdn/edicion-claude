# H29 — clips y tropiezos

Medido 2026-11-11 18:55 con `scripts/analisis/costo_clips_tropiezos.py`.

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
| FLOW | 2.36 % | 1.79 % | | MEDIDO |
| ↳ óptimo FLOW = envíos (21 a-roll · 56 b-roll · 58 imagen × mediana) 0.64 % + arranques (3 encargos) 0.04 % + descargas (98 videos) 0.47 % + coordinación 0.55 % + pre-bitácora 0.08 % | | | | DEDUCIDO (medianas × conteos) |
| EDICION | 1.23 % | 1.12 % | | MEDIDO |
| SISTEMA (a mitad de tanda) | 0.03 % | 0 | 0.03 % | MEDIDO |
| REFS·DOCS·ENTREGA·OTRO | 0.14 % | 0.14 % | | MEDIDO (tal cual) |
| ↳ edición: coordinador sobre rojos | | | 0.07 % | DEDUCIDO (palabra/herencia) |
| ↳ relevo · pestaña colgada / timeout | | | 0.07 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · Veo: sin audio | | | 0.07 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · AVISO actividad inusual | | | 0.06 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · repegado (pegado fallido) | | | 0.05 % | DEDUCIDO (palabra/herencia) |
| ↳ relevo · contexto largo (corte) | | | 0.05 % | DEDUCIDO (palabra/herencia) |
| ↳ edición: rojo del cierre | | | 0.04 % | MEDIDO · causa DEDUCIDA |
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
| variación (no asignable) | | | 0.12 % | resto: real − óptimo − tropiezos |
| **TOTAL** | **3.76 %** (52.6 M) | **3.04 %** (42.5 M) | **0.59 %** | |

⚠ 0.08 % de FLOW es PRE-BITÁCORA (antes de la 1.ª fila): entra tal cual en real y óptimo.

**Edición por pieza** (MEDIDO; rojo = pasos entre un cierre rojo y el verde)

| pieza | seg | editores | verde 1.er cierre | cierres rojos | base | rojo | corrección | relevo |
|---|---|---|---|---|---|---|---|---|
| ad1 | 86 | 1 | — (sin cierre) | 0 | 0.03 % | 0.00 % | 0.00 % | 0.00 % |
| ad3 | 53 | 1 | — (sin cierre) | 0 | 0.01 % | 0.00 % | 0.00 % | 0.00 % |
| ad5 | 55 | 1 | no | 5 | 0.03 % | 0.04 % | 0.00 % | 0.00 % |

**Piezas (CERTERO)**

| pieza | necesarios a/b/i | pegados a/b/i | distintas a/b/i | LISTO | DESCARGA | mp4 | a-roll usado |
|---|---|---|---|---|---|---|---|
| ad1 | 1/0/0 | 1/0/0 | 1/0/0 | 2 | 2 | 2 | 13 |
| ad3 | 0/21/21 | 0/24/21 | 0/21/21 | 18 | 21 | 21 | 8 |
| ad5 | 11/16/18 | 11/26/19 | 11/16/17 | 26 | 37 | 37 | 11 |
| ad6 | 0/3/3 | 0/1/1 | 0/1/1 | 1 | 1 | 1 | 7 |
| ad7 | 9/18/20 | 10/19/24 | 9/18/19 | 26 | 36 | 36 | 9 |

**Agentes de Flow**

| agente | pestaña | rol | PEGAR | costo | |
|---|---|---|---|---|---|
| aea1824f Map H73 Flow+edit pipeline scripts | ? | descargas | 0 | 0.03 % | pre-bitácora |
| a9c36afd Flow H29 pestaña 1 | p1 | base | 25 | 0.27 % |  |
| a59fec56 Flow H29 pestaña 2 | p2 | base | 26 | 0.15 % |  |
| a7782f9a Editor H29 ad2 | ? | ajeno (editor con etapa FLOW por su pedido) | 0 | 0.06 % |  |
| ac5c3f9e Editor H29 ad4 | ? | ajeno (editor con etapa FLOW por su pedido) | 0 | 0.03 % |  |
| ac4a8d5b Flow H29 descargas pestaña 3 | p3 | descargas | 0 | 0.11 % |  |
| abb3644e Flow H29 p2 relevo ad7 b-roll | p2 | encargo nuevo | 21 | 0.13 % |  |
| a02a7cdf Flow H29 p1 relevo ad5 b-roll | p1 | relevo · contexto largo (corte) | 39 | 0.27 % |  |
| af8e98d6 Flow H29 descargas relevo | p3 | descargas | 0 | 0.04 % |  |
| ae53cad3 Flow H29 p2 videos ad7 | p2 | relevo · contexto largo (corte) | 19 | 0.14 % |  |
| a3ca7d87 Flow H29 descargas b-roll | p3 | descargas | 0 | 0.11 % |  |
| a781fa01 Flow H29 descargas r3 | tab771534488 | descargas | 0 | 0.05 % |  |
| a40a473b Flow H29 p1 ad5 sin sonido | p1 | relevo · pestaña colgada / timeout | 3 | 0.05 % |  |
| a0ce5a9a Flow p1: ad1 b1 + downloads | p1 | relevo · pestaña colgada / timeout | 2 | 0.08 % |  |
| a658a917 Flow p2: ad3 misma persona | p2 | relevo · pestaña colgada / timeout | 22 | 0.21 % |  |

**Las 10 ventanas con más extra**

| hora (UTC) | agente | etiqueta | costo | extra | tipo |
|---|---|---|---|---|---|
| 11-11T16:08:18 | a59fec56 | ad7 B3-imagen | 0.05 % | 0.05 % | reenvío · AVISO actividad inusual |
| 11-11T21:14:48 | a0ce5a9a | ad3 B19-video | 0.04 % | 0.04 % | reenvío · ajuste «sin sonido» |
| 11-11T16:07:30 | a9c36afd | ad7 b1 | 0.04 % | 0.03 % | AVISO actividad inusual |
| 11-11T21:32:21 | a658a917 | ad3 B21-video | 0.03 % | 0.02 % | relevo · pestaña colgada / timeout |
| 11-11T20:00:09 | a02a7cdf | ad5 B12-video | 0.02 % | 0.02 % | reenvío · Veo: sin audio |
| 11-11T19:49:42 | ae53cad3 | ad7 B18-video | 0.02 % | 0.01 % | relevo · contexto largo (corte) |
| 11-11T19:17:33 | a9c36afd | ad5 B1-imagen | 0.01 % | 0.01 % | reenvío · repegado (pegado fallido) |
| 11-11T20:11:59 | a40a473b | ad5 B12-video | 0.01 % | 0.01 % | reenvío · Veo: sin audio |
| 11-11T19:56:47 | a02a7cdf | ad5 B6-video | 0.01 % | 0.01 % | reenvío · Veo: sin audio |
| 11-11T16:03:35 | a9c36afd | ad5 img1 | 0.03 % | 0.01 % | ajuste «sin sonido» |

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
