# H75 — costo total de la renovada (de las REFS a la entrega)

Medido 2026-11-12 20:01 con `scripts/analisis/costo_total_renovada.py` · 1 % semanal ≈ 14 M EQ_MODELO (ESTIMADO) · directo 88 % · 12-11 16:56 → 12-11 19:58

| etapa | % semanal | EQ_MODELO | coordinador | agentes | pasos |
|---|---|---|---|---|---|
| REFS | 0.01 % | 0.1 M | 0.1 M | 0.0 M | 2 |
| DOCS | 0.03 % | 0.5 M | 0.5 M | 0.0 M | 17 |
| FLOW | 1.28 % | 18.0 M | 3.2 M | 14.7 M | 828 |
| EDICION | 0.48 % | 6.7 M | 2.9 M | 3.9 M | 310 |
| ENTREGA | 0.00 % | 0.0 M | 0.0 M | 0.0 M | 1 |
| SISTEMA | 0.01 % | 0.1 M | 0.1 M | 0.0 M | 3 |
| **TOTAL** | **1.8 %** | **25.4 M** | | | |

## Clips y tropiezos (`costo_clips_tropiezos.py`)

### H75 — clips y tropiezos (pasos desde 2026-11-10 13:22; 1 % semanal ≈ 14 M EQ, ESTIMADO)

**Clips (CERTERO: conteo de doc + bitácora + disco)**

| | video a-roll | video b-roll | imagen | total clips |
|---|---|---|---|---|
| necesarios (doc: envíos → clips) | 0 → 0 | 0 → 0 | 0 → 0 | 0 |
| pegados (PEGAR → clips) | 21 → 42 | 25 → 25 | 31 → 62 | 129 |
| etiquetas distintas pegadas | 18 → 36 | 22 → 22 | 29 → 58 | 116 |
| reenvíos (PEGAR − distintas) | 3 | 3 | 2 | 8 |

LISTO 47 · DESCARGA 58 · mp4 en bajadas 60 · a-roll usado (takes del timeline) 18 · desperdicio pegados/distintas = 1.11× · 

**Costo (tokens MEDIDOS; % semanal DEDUCIDO)**

| concepto | real | óptimo | tropiezo | dato |
|---|---|---|---|---|
| FLOW | 1.28 % | 0.71 % | | MEDIDO |
| ↳ óptimo FLOW = envíos (12 a-roll · 14 b-roll · 20 imagen × mediana) 0.22 % + arranques (1 encargos) 0.02 % + descargas (38 videos) 0.19 % + coordinación 0.25 % + pre-bitácora 0.04 % | | | | DEDUCIDO (medianas × conteos) |
| EDICION | 0.48 % | 0.37 % | | MEDIDO |
| SISTEMA (a mitad de tanda) | 0.01 % | 0 | 0.01 % | MEDIDO |
| REFS·DOCS·ENTREGA·OTRO | 0.04 % | 0.04 % | | MEDIDO (tal cual) |
| ↳ edición: rojo del cierre | | | 0.06 % | MEDIDO · causa DEDUCIDA |
| ↳ edición: coordinador sobre rojos | | | 0.05 % | DEDUCIDO (palabra/herencia) |
| ↳ manejo de AVISO (coordinador) | | | 0.04 % | MEDIDO · causa DEDUCIDA |
| ↳ relevo · AVISO actividad inusual | | | 0.02 % | DEDUCIDO (palabra/herencia) |
| ↳ Veo: sin audio | | | 0.01 % | MEDIDO · causa bitácora |
| ↳ reenvío · repegado (pegado fallido) | | | 0.01 % | DEDUCIDO (palabra/herencia) |
| ↳ relevo · contexto largo (corte) | | | 0.01 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · ajuste «sin sonido» | | | 0.01 % | DEDUCIDO (palabra/herencia) |
| ↳ error de herramienta Chrome | | | 0.01 % | MEDIDO · causa herramienta |
| ↳ activo no encontrado (avatar/imagen) | | | 0.00 % | MEDIDO · causa bitácora |
| ↳ reenvío · AVISO actividad inusual | | | 0.00 % | DEDUCIDO (palabra/herencia) |
| ↳ AVISO actividad inusual | | | 0.00 % | MEDIDO · causa bitácora |
| ↳ contexto largo (corte) | | | 0.00 % | MEDIDO · causa bitácora (palabra) |
| ↳ error operativo del agente | | | 0.00 % | MEDIDO · causa bitácora (palabra) |
| variación (no asignable) | | | 0.44 % | resto: real − óptimo − tropiezos |
| **TOTAL** | **1.82 %** (25.4 M) | **1.13 %** (15.8 M) | **0.25 %** | |

⚠ 0.04 % de FLOW es PRE-BITÁCORA (antes de la 1.ª fila): entra tal cual en real y óptimo.

**Mensajes por envío** (MEDIDO; envíos limpios. Cada mensaje relee todo el contexto del agente: costo de un envío = mensajes × contexto. Meta BRIEF-FLOW-COMUN 12-11: a-roll 2 · b-roll 3)

| tipo | mensajes (mediana) | costo por envío | envíos | dentro de la meta | todas las tandas |
|---|---|---|---|---|---|
| video a-roll | 4 | 69 k | 5 | meta 2: 1/5 | 3 msgs · 78 k · 168 envíos |
| video b-roll | 3 | 78 k | 12 | meta 3: 7/12 | 3 msgs · 80 k · 239 envíos |
| imagen | 4 | 61 k | 11 | sin meta | 3 msgs · 54 k · 305 envíos |

Contexto que suma cada envío (MEDIDO, mediana de 33 saltos por agente): **4.9 k** · todas las tandas 4.7 k · objetivo ~3 k (ESTIMADO 12-11: zoom en vez de captura, BRIEF punto 7)

**Edición por pieza** (MEDIDO; rojo = pasos entre un cierre rojo y el verde)

| pieza | seg | editores | verde 1.er cierre | cierres rojos | base | rojo | corrección | relevo |
|---|---|---|---|---|---|---|---|---|
| ad1 | 42 | 1 | no | 1 | 0.04 % | 0.01 % | 0.00 % | 0.00 % |
| ad2 | 40 | 1 | sí | 0 | 0.07 % | 0.00 % | 0.00 % | 0.00 % |
| ad3 | 43 | 1 | no | 1 | 0.05 % | 0.01 % | 0.00 % | 0.00 % |
| ad4 | 40 | 1 | no | 3 | 0.06 % | 0.04 % | 0.00 % | 0.00 % |

**Costo óptimo por unidad** (mediana de ventanas limpias; MEDIDO, todas las tandas con bitácora)

| unidad | mediana | % semanal | n limpias | n con tropiezo |
|---|---|---|---|---|
| envío de video a-roll (×2) | 78 k | 0.006 % | 168 | 21 |
| envío de video b-roll (×1) | 80 k | 0.006 % | 239 | 35 |
| envío de imagen (×2) | 54 k | 0.004 % | 305 | 36 |
| arranque + cierre de un agente de Flow (por encargo) | 219 k | 0.016 % | 19 agentes | |
| encargos (agentes sin falla) por pieza | 0.43 | | (mediana de tandas) | |
| descarga por video | 69 k | 0.005 % | 7 tandas | |
| coordinación FLOW por etiqueta | 76 k | 0.005 % | 7 tandas | |
| EDICION base por pieza editada (editor + coordinador, sin rojos/correcciones/relevos) | 2.52 M | 0.18 % | 7 tandas | |
| sólo el editor, piezas verdes al 1.er cierre | 0.74 M | 0.05 % | 7 piezas | |
| editor por segundo de video | 16 k | 0.001 % | 7 piezas | |
| coordinador EDICION por pieza | 2.21 M | 0.16 % | 7 tandas | |

**Renovada tipo (7 piezas; clips promedio por pieza de 31 piezas con doc: 6.4 video a-roll · 7.9 video b-roll · 10.1 imagen)**

| | FLOW | EDICION | REFS·DOCS·ENTREGA·OTRO | **TOTAL óptimo** |
|---|---|---|---|---|
| renovada tipo | 2.53 % | 1.26 % | 1.37 % | **5.16 %** (72.2 M) |

(REFS·DOCS·ENTREGA·OTRO = mediana de costo-total-renovadas.json (renovada entera); clips: 89 video a-roll · 55 video b-roll · 142 imagen)
