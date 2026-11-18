# H73 — clips y tropiezos

Medido 2026-11-11 18:55 con `scripts/analisis/costo_clips_tropiezos.py`.

### H73 — clips y tropiezos (pasos desde 2026-11-10 13:22; 1 % semanal ≈ 14 M EQ, ESTIMADO)

**Clips (CERTERO: conteo de doc + bitácora + disco)**

| | video a-roll | video b-roll | imagen | total clips |
|---|---|---|---|---|
| necesarios (doc: envíos → clips) | 39 → 78 | 26 → 26 | 38 → 76 | 180 |
| pegados (PEGAR → clips) | 50 → 100 | 32 → 32 | 66 → 132 | 264 |
| etiquetas distintas pegadas | 39 → 78 | 26 → 26 | 38 → 76 | 180 |
| reenvíos (PEGAR − distintas) | 11 | 6 | 28 | 45 |

LISTO 70 · DESCARGA 104 · mp4 en bajadas 104 · a-roll usado (takes del timeline) 39 · desperdicio pegados/distintas = 1.47× · pegados/necesarios = 1.47× · distintas/necesarios = 100% (< 100 % = parte se generó antes de la bitácora o sigue en curso)

**Costo (tokens MEDIDOS; % semanal DEDUCIDO)**

| concepto | real | óptimo | tropiezo | dato |
|---|---|---|---|---|
| FLOW | 2.53 % | 1.54 % | | MEDIDO |
| ↳ óptimo FLOW = envíos (39 a-roll · 26 b-roll · 38 imagen × mediana) 0.51 % + arranques (3 encargos) 0.04 % + descargas (104 videos) 0.49 % + coordinación 0.42 % + pre-bitácora 0.07 % | | | | DEDUCIDO (medianas × conteos) |
| EDICION | 0.88 % | 0.70 % | | MEDIDO |
| SISTEMA (a mitad de tanda) | 0.15 % | 0 | 0.15 % | MEDIDO |
| REFS·DOCS·ENTREGA·OTRO | 0.06 % | 0.06 % | | MEDIDO (tal cual) |
| ↳ reenvío · material rehecho (madres) | | | 0.22 % | DEDUCIDO (palabra/herencia) |
| ↳ edición: rojo del cierre | | | 0.14 % | MEDIDO · causa DEDUCIDA |
| ↳ reenvío · sin causa anotada | | | 0.09 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · activo no encontrado (avatar/imagen) | | | 0.09 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · repegado (pegado fallido) | | | 0.08 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · imagen rehecha (calidad) | | | 0.05 % | DEDUCIDO (palabra/herencia) |
| ↳ Veo: sin audio | | | 0.04 % | MEDIDO · causa bitácora |
| ↳ edición: coordinador sobre rojos | | | 0.04 % | DEDUCIDO (palabra/herencia) |
| ↳ error de herramienta Chrome | | | 0.03 % | MEDIDO · causa herramienta |
| ↳ reenvío · ajuste «sin sonido» | | | 0.01 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · Veo: sin audio | | | 0.01 % | DEDUCIDO (palabra/herencia) |
| ↳ timeout de captura (Chrome) | | | 0.01 % | MEDIDO · causa herramienta |
| ↳ cupo cerrado (otro) | | | 0.01 % | MEDIDO · causa script |
| ↳ manejo de AVISO (coordinador) | | | 0.01 % | MEDIDO · causa DEDUCIDA |
| ↳ relevo · freno/paro del agente | | | 0.00 % | DEDUCIDO (palabra/herencia) |
| ↳ Veo: falla de generación | | | 0.00 % | MEDIDO · causa bitácora |
| ↳ ajuste «sin sonido» | | | 0.00 % | MEDIDO · causa bitácora (palabra) |
| ↳ freno/paro del agente | | | 0.00 % | MEDIDO · causa bitácora (palabra) |
| ↳ descarga repetida | | | 0.00 % | MEDIDO · causa bitácora (palabra) |
| ↳ portapapeles: sin turno / freno | | | 0.00 % | MEDIDO · causa script |
| ↳ activo no encontrado (avatar/imagen) | | | 0.00 % | MEDIDO · causa bitácora |
| variación (no asignable) | | | 0.33 % | resto: real − óptimo − tropiezos |
| **TOTAL** | **3.62 %** (50.6 M) | **2.30 %** (32.1 M) | **0.99 %** | |

⚠ 0.07 % de FLOW es PRE-BITÁCORA (antes de la 1.ª fila): entra tal cual en real y óptimo.

**Edición por pieza** (MEDIDO; rojo = pasos entre un cierre rojo y el verde)

| pieza | seg | editores | verde 1.er cierre | cierres rojos | base | rojo | corrección | relevo |
|---|---|---|---|---|---|---|---|---|
| ad1 | 40 | 1 | no | 3 | 0.07 % | 0.02 % | 0.00 % | 0.00 % |
| ad2 | 40 | 1 | no | 5 | 0.04 % | 0.02 % | 0.00 % | 0.00 % |
| ad3 | 48 | 1 | no | 5 | 0.03 % | 0.02 % | 0.00 % | 0.00 % |
| ad4 | 52 | 1 | no | 3 | 0.03 % | 0.06 % | 0.00 % | 0.00 % |
| ad5 | 38 | 1 | no | 2 | 0.05 % | 0.03 % | 0.00 % | 0.00 % |

**Piezas (CERTERO)**

| pieza | necesarios a/b/i | pegados a/b/i | distintas a/b/i | LISTO | DESCARGA | mp4 | a-roll usado |
|---|---|---|---|---|---|---|---|
| ad1 | 8/4/5 | 16/4/10 | 8/4/5 | 15 | 20 | 20 | 8 |
| ad2 | 7/8/9 | 7/11/12 | 7/8/9 | 15 | 21 | 22 | 7 |
| ad3 | 9/8/11 | 11/11/17 | 9/8/11 | 18 | 26 | 26 | 9 |
| ad4 | 9/6/11 | 10/6/22 | 9/6/11 | 16 | 24 | 24 | 9 |
| ad5 | 6/0/2 | 6/0/5 | 6/0/2 | 6 | 13 | 12 | 6 |

**Agentes de Flow**

| agente | pestaña | rol | PEGAR | costo | |
|---|---|---|---|---|---|
| ad32540c Flow H73 p2 ad1 ad3 ad5 | p2 | base | 72 | 0.75 % |  |
| a0c075aa Flow H73 p1 ad2 ad4 | p1 | base | 51 | 0.49 % |  |
| afb5589a Flow H73 p1 continuación | p1 | encargo nuevo | 17 | 0.18 % |  |
| a5c55d91 Flow H73 p2 descargas | p2 | descargas | 0 | 0.02 % |  |
| a5df55c7 Flow H73 p1 reenvío+descargas | p1 | relevo · freno/paro del agente | 1 | 0.02 % |  |
| a91c1aa7 Flow H73 p2 descargas v2 | p2 | descargas | 0 | 0.15 % |  |
| a721cc37 Flow H73 p1 B4+descargas v2 | p1 | descargas | 0 | 0.04 % |  |
| a27ac181 Flow H73 p1 B4+descargas v3 | p1 | relevo · freno/paro del agente | 3 | 0.20 % |  |
| aea1824f Map H73 Flow+edit pipeline scripts | ? | descargas | 0 | 0.03 % | pre-bitácora |

**Las 10 ventanas con más extra**

| hora (UTC) | agente | etiqueta | costo | extra | tipo |
|---|---|---|---|---|---|
| 11-11T11:54:42 | a27ac181 | ad3 B4-video | 0.06 % | 0.06 % | reenvío · activo no encontrado (avatar/imagen) |
| 11-11T10:56:42 | a0c075aa | ad4 img2 | 0.04 % | 0.04 % | reenvío · imagen rehecha (calidad) |
| 11-11T10:56:55 | ad32540c | ad5 img2 | 0.03 % | 0.03 % | reenvío · material rehecho (madres) |
| 11-11T10:47:53 | ad32540c | ad5 img1 | 0.03 % | 0.03 % | reenvío · sin causa anotada |
| 11-11T10:54:12 | ad32540c | ad3 img3 | 0.03 % | 0.03 % | reenvío · material rehecho (madres) |
| 11-11T10:51:26 | ad32540c | ad3 img2 | 0.03 % | 0.03 % | reenvío · repegado (pegado fallido) |
| 11-11T11:37:44 | afb5589a | ad4 B6-video | 0.03 % | 0.03 % | Veo: sin audio |
| 11-11T10:45:19 | ad32540c | ad3 img1 | 0.02 % | 0.02 % | reenvío · material rehecho (madres) |
| 11-11T10:50:07 | a0c075aa | ad2 img1 | 0.02 % | 0.02 % | reenvío · sin causa anotada |
| 11-11T10:48:52 | a0c075aa | ad2 img1 | 0.02 % | 0.02 % | reenvío · material rehecho (madres) |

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
