# H74 — costo total de la renovada (de las REFS a la entrega)

Medido 2026-11-12 18:16 con `scripts/analisis/costo_total_renovada.py` · 1 % semanal ≈ 14 M EQ_MODELO (ESTIMADO) · directo 85 % · 07-11 19:47 → 12-11 18:15

| etapa | % semanal | EQ_MODELO | coordinador | agentes | pasos |
|---|---|---|---|---|---|
| REFS | 0.04 % | 0.6 M | 0.6 M | 0.0 M | 17 |
| DOCS | 0.35 % | 5.0 M | 5.0 M | 0.0 M | 126 |
| FLOW | 2.65 % | 37.0 M | 11.6 M | 25.5 M | 1474 |
| EDICION | 1.14 % | 16.0 M | 11.4 M | 4.6 M | 587 |
| ENTREGA | 0.02 % | 0.3 M | 0.3 M | 0.0 M | 7 |
| SISTEMA | 2.08 % | 29.1 M | 1.6 M | 27.5 M | 993 |
| **TOTAL** | **6.3 %** | **88.0 M** | | | |

## Clips y tropiezos (`costo_clips_tropiezos.py`)

### H74 — clips y tropiezos (pasos desde 2026-11-10 13:22; 1 % semanal ≈ 14 M EQ, ESTIMADO)

**Clips (CERTERO: conteo de doc + bitácora + disco)**

| | video a-roll | video b-roll | imagen | total clips |
|---|---|---|---|---|
| necesarios (doc: envíos → clips) | 0 → 0 | 0 → 0 | 0 → 0 | 0 |
| pegados (PEGAR → clips) | 65 → 130 | 35 → 35 | 52 → 104 | 269 |
| etiquetas distintas pegadas | 38 → 76 | 23 → 23 | 39 → 78 | 177 |
| reenvíos (PEGAR − distintas) | 27 | 12 | 13 | 52 |

LISTO 73 · DESCARGA 110 · mp4 en bajadas 92 · a-roll usado (takes del timeline) 38 · desperdicio pegados/distintas = 1.52× · 

**Costo (tokens MEDIDOS; % semanal DEDUCIDO)**

| concepto | real | óptimo | tropiezo | dato |
|---|---|---|---|---|
| FLOW | 2.65 % | 1.61 % | | MEDIDO |
| ↳ óptimo FLOW = envíos (38 a-roll · 23 b-roll · 39 imagen × mediana) 0.49 % + arranques (3 encargos) 0.05 % + descargas (99 videos) 0.52 % + coordinación 0.51 % + pre-bitácora 0.04 % | | | | DEDUCIDO (medianas × conteos) |
| EDICION | 1.14 % | 1.06 % | | MEDIDO |
| SISTEMA (a mitad de tanda) | 2.08 % | 0 | 2.08 % | MEDIDO |
| REFS·DOCS·ENTREGA·OTRO | 0.37 % | 0.37 % | | MEDIDO (tal cual) |
| ↳ reenvío · repegado (pegado fallido) | | | 0.09 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · error operativo del agente | | | 0.06 % | DEDUCIDO (palabra/herencia) |
| ↳ edición: rojo del cierre | | | 0.04 % | MEDIDO · causa DEDUCIDA |
| ↳ error de herramienta Chrome | | | 0.04 % | MEDIDO · causa herramienta |
| ↳ edición: coordinador sobre rojos | | | 0.03 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · ajuste «sin sonido» | | | 0.03 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · cupo cerrado (otro) | | | 0.02 % | DEDUCIDO (palabra/herencia) |
| ↳ reenvío · sin causa anotada | | | 0.01 % | DEDUCIDO (palabra/herencia) |
| ↳ Veo: sin audio | | | 0.01 % | MEDIDO · causa bitácora |
| ↳ Veo: falla de generación | | | 0.01 % | MEDIDO · causa bitácora |
| ↳ reenvío · Veo: sin audio | | | 0.01 % | DEDUCIDO (palabra/herencia) |
| ↳ ajuste «sin sonido» | | | 0.01 % | MEDIDO · causa bitácora (palabra) |
| ↳ portapapeles: sin turno / freno | | | 0.00 % | MEDIDO · causa script |
| variación (no asignable) | | | 0.75 % | resto: real − óptimo − tropiezos |
| **TOTAL** | **6.23 %** (87.2 M) | **3.04 %** (42.6 M) | **2.44 %** | |

⚠ 0.04 % de FLOW es PRE-BITÁCORA (antes de la 1.ª fila): entra tal cual en real y óptimo.

**Mensajes por envío** (MEDIDO; envíos limpios. Cada mensaje relee todo el contexto del agente: costo de un envío = mensajes × contexto. Meta BRIEF-FLOW-COMUN 12-11: a-roll 2 · b-roll 3)

| tipo | mensajes (mediana) | costo por envío | envíos | dentro de la meta | todas las tandas |
|---|---|---|---|---|---|
| video a-roll | 3 | 65 k | 35 | meta 2: 10/35 | 3 msgs · 78 k · 168 envíos |
| video b-roll | 6 | 141 k | 20 | meta 3: 4/20 | 3 msgs · 80 k · 239 envíos |
| imagen | 3 | 70 k | 35 | sin meta | 3 msgs · 54 k · 305 envíos |

Contexto que suma cada envío (MEDIDO, mediana de 116 saltos por agente): **4.4 k** · todas las tandas 4.7 k · objetivo ~3 k (ESTIMADO 12-11: zoom en vez de captura, BRIEF punto 7)

**Edición por pieza** (MEDIDO; rojo = pasos entre un cierre rojo y el verde)

| pieza | seg | editores | verde 1.er cierre | cierres rojos | base | rojo | corrección | relevo |
|---|---|---|---|---|---|---|---|---|
| ad1 | 40 | 1 | sí | 0 | 0.04 % | 0.00 % | 0.00 % | 0.00 % |
| ad3 | 60 | 1 | no | 1 | 0.05 % | 0.01 % | 0.00 % | 0.00 % |
| ad4 | 5 | 1 | sí | 5 | 0.07 % | 0.03 % | 0.00 % | 0.00 % |
| ad5 | 60 | 1 | sí | 0 | 0.04 % | 0.00 % | 0.00 % | 0.00 % |
| ad6 | 46 | 1 | no | 1 | 0.07 % | 0.00 % | 0.00 % | 0.00 % |

**Costo óptimo por unidad** (mediana de ventanas limpias; MEDIDO, todas las tandas con bitácora)

| unidad | mediana | % semanal | n limpias | n con tropiezo |
|---|---|---|---|---|
| envío de video a-roll (×2) | 78 k | 0.006 % | 168 | 21 |
| envío de video b-roll (×1) | 80 k | 0.006 % | 239 | 35 |
| envío de imagen (×2) | 54 k | 0.004 % | 305 | 36 |
| arranque + cierre de un agente de Flow (por encargo) | 219 k | 0.016 % | 19 agentes | |
| encargos (agentes sin falla) por pieza | 0.43 | | (mediana de tandas) | |
| descarga por video | 73 k | 0.005 % | 7 tandas | |
| coordinación FLOW por etiqueta | 71 k | 0.005 % | 7 tandas | |
| EDICION base por pieza editada (editor + coordinador, sin rojos/correcciones/relevos) | 2.48 M | 0.18 % | 7 tandas | |
| sólo el editor, piezas verdes al 1.er cierre | 0.66 M | 0.05 % | 6 piezas | |
| editor por segundo de video | 15 k | 0.001 % | 6 piezas | |
| coordinador EDICION por pieza | 2.17 M | 0.16 % | 7 tandas | |

**Renovada tipo (7 piezas; clips promedio por pieza de 31 piezas con doc: 6.4 video a-roll · 7.9 video b-roll · 10.1 imagen)**

| | FLOW | EDICION | REFS·DOCS·ENTREGA·OTRO | **TOTAL óptimo** |
|---|---|---|---|---|
| renovada tipo | 2.51 % | 1.24 % | 1.39 % | **5.14 %** (72.0 M) |

(REFS·DOCS·ENTREGA·OTRO = mediana de costo-total-renovadas.json (renovada entera); clips: 89 video a-roll · 55 video b-roll · 142 imagen)
