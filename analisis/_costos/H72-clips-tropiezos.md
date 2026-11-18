# H72 — clips y tropiezos

Medido 2026-11-11 18:55 con `scripts/analisis/costo_clips_tropiezos.py`.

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

**Piezas (CERTERO)**

| pieza | necesarios a/b/i | pegados a/b/i | distintas a/b/i | LISTO | DESCARGA | mp4 | a-roll usado |
|---|---|---|---|---|---|---|---|
| ad1 | 0/27/28 | 0/36/28 | 0/27/27 | 27 | 30 | 27 | 0 |
| ad2 | 9/0/2 | 9/0/2 | 9/0/2 | 9 | 9 | 0 | 9 |
| ad3 | 0/32/33 | 0/39/36 | 0/32/32 | 31 | 32 | 31 | 0 |
| ad4 | 7/5/7 | 7/5/8 | 7/5/7 | 12 | 12 | 5 | 7 |
| ad5 | 8/11/13 | 12/11/13 | 8/11/13 | 19 | 19 | 11 | 8 |
| ad6 | 8/4/11 | 8/4/11 | 8/4/11 | 12 | 12 | 4 | 8 |
| ad7 | 11/26/33 | 13/34/34 | 11/26/32 | 41 | 39 | 25 | 11 |

**Agentes de Flow**

| agente | pestaña | rol | PEGAR | costo | |
|---|---|---|---|---|---|
| adb7e6c4 Flow H72 c4+c5+c6 | tab771534195 | base | 26 | 0.18 % | pre-bitácora |
| a65919ad Flow H72 downloads only | tab771534195 | descargas | 0 | 0.04 % |  |
| a37405cc Flow H72 c4-c6 continuation | tab771534195 | relevo · AVISO actividad inusual | 53 | 0.41 % |  |
| aaa4342c Flow H72 pestaña 2 imágenes | p2 | base | 42 | 0.29 % |  |
| aa82328b Flow pestaña 2: c7 + c2 | p2 | relevo · AVISO actividad inusual | 11 | 0.15 % |  |
| ad0e9f42 Flow pestaña 1: c1 + c3 + descargas | p1 | base | 15 | 0.13 % |  |
| accf927b Flow pestaña 1: seguir c1 | p1 | relevo · contexto largo (corte) | 0 | 0.02 % |  |
| a0eb2562 Flow pestaña 1: c1 B8–B27 | p1 | relevo · contexto largo (corte) | 19 | 0.12 % |  |
| aa223a8e Flow pestaña 2: c7 + c2 sigue | p2 | relevo · pestaña colgada / timeout | 6 | 0.09 % |  |
| a1eae1fb Flow H72 p1 c1 sigue | p1 | relevo · AVISO actividad inusual | 26 | 0.28 % |  |
| adcdfba9 Flow H72 p2 c7+c3 | p2 | relevo · AVISO actividad inusual | 30 | 0.19 % |  |
| a2d949ff Flow H72 p2 c3 | p2 | relevo · contexto largo (corte) | 27 | 0.21 % |  |
| abd2c945 Flow H72 descargas p1 | p1 | descargas | 0 | 0.08 % |  |
| a5f4e872 Flow H72 p2 c3 sigue | p2 | relevo · AVISO actividad inusual | 1 | 0.02 % |  |
| a429c84e Flow H72 descargas p1 b-roll | p1 | descargas | 0 | 0.14 % |  |
| af098d30 Flow H72 p2 c3 sigue | p2 | relevo · AVISO actividad inusual | 38 | 0.32 % |  |
| adc5bf6d Flow H72 p1 descargas ronda 3 | p1 | relevo · AVISO actividad inusual | 1 | 0.02 % |  |
| a47918c5 Flow H72 p2 c3 sigue 0655 | p2 | relevo · AVISO actividad inusual | 15 | 0.11 % |  |
| a358bd11 Flow H72 p1 descargas ronda 4 | p1 | descargas | 0 | 0.09 % |  |
| a1a9b4fe Flow H72 p1 descargas ronda 5 | p1 | descargas | 0 | 0.03 % |  |

**Las 10 ventanas con más extra**

| hora (UTC) | agente | etiqueta | costo | extra | tipo |
|---|---|---|---|---|---|
| 11-11T06:19:34 | a37405cc | ad6 B4-video | 0.03 % | 0.03 % | relevo · AVISO actividad inusual |
| 11-11T09:26:36 | af098d30 | ad3 B32-imagen | 0.09 % | 0.03 % | imagen rehecha (calidad) |
| 11-11T08:22:36 | a1eae1fb | ad1 B17-video | 0.02 % | 0.02 % | reenvío · Veo: sin audio |
| 11-11T09:39:45 | af098d30 | ad1 B24-video | 0.02 % | 0.02 % | reenvío · imagen rehecha (calidad) |
| 11-11T10:06:42 | a47918c5 | ad3 B20-video | 0.02 % | 0.02 % | reenvío · AVISO actividad inusual |
| 11-11T08:26:10 | a2d949ff | ad3 B5-imagen | 0.02 % | 0.02 % | error de herramienta Chrome |
| 11-11T07:01:24 | aa82328b | ad7 B16-imagen | 0.02 % | 0.02 % | reenvío · cupo cerrado (otro) |
| 11-11T09:37:19 | af098d30 | ad7 B17-video | 0.01 % | 0.01 % | reenvío · imagen rehecha (calidad) |
| 11-11T08:24:50 | a1eae1fb | ad1 B24-video | 0.01 % | 0.01 % | reenvío · Veo: sin audio |
| 11-11T09:39:03 | af098d30 | ad1 B17-video | 0.01 % | 0.01 % | reenvío · imagen rehecha (calidad) |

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
