# CEREBRO DE EDICIÓN — guión → plan de decisiones (06-10)

> Leandro 06-10: «necesito crear/encontrar un cerebro de edición. para que aplique de manera correcta decisiones de qué
> debe suceder en el video a partir del guión» → «listo. implementa todos los pasos».
> Por qué: las reglas existen (prosa en `reglas/`) y cada capa tiene su script (`zoom_tramos`, `cartel_auto`, `sfx_cama`,
> `placas_auto`, `alinear_modos_a_subs`…), pero cada script decide su capa SOLO; los errores caros salen del choque
> ENTRE capas y hoy el único que integra es Opus leyendo reglas (R68: 93 M de 210 M de los agentes = leer y diagnosticar).
> El cerebro = un archivo intermedio único por pieza, `edit/decisiones.json`, donde cada decisión dice qué regla la dio.

## Las tres capas

| capa | script | qué hace | tokens de Claude |
|---|---|---|---|
| 1 · LECTURA | `scripts/cerebro/leer_guion.py <T> <pieza>` → `<pieza>/edit/_lectura.json` | parte el guión en oraciones alineadas a las palabras del timeline y etiqueta cada una (bloque del arco, tramos de TENSIÓN, remate con cara, lo visible que nombra, enumeración) | 0 — Gemini texto (rotación de claves de `scripts/comun/gemini.py`), respaldo Gemma local; caché por contenido |
| 2 · REGLAS | `scripts/cerebro/reglas.json` (tabla) + `scripts/cerebro/motor_reglas.py` | cada regla = una fila: condición → acción → prioridad → fuente | 0 |
| 3 · LÍNEA DE TIEMPO | `scripts/cerebro/plan_edicion.py <T> <pieza>` → `<pieza>/edit/decisiones.json` | ubica b-roll y zooms en UNA línea de tiempo, resuelve choques, deja el «por qué» | 0 |
| aplicar | `scripts/cerebro/aplicar_decisiones.py <T> <pieza>` | traduce `decisiones.json` al formato del motor (inserts del job / capa de b-roll / `zooms.json`) sin que el `snap` de `build.py` mueva los bordes | 0 |
| medir | `scripts/verificar/broll_vs_reglas.py <T> [pieza…]` | mide un ENTREGABLE contra las reglas (sirve para lo ya entregado y como gate) | 0 |
| común | `scripts/cerebro/linea_tiempo.py` | palabras con tiempos de SALIDA, modos de cuadro (full / split / PIP / b-roll), b-roll entregado | 0 |

Opus sólo revisa `_lectura.json` cuando quiere pisar una marca (`<pieza>/edit/_lectura_override.json`, mismas claves).

## Esquema `_lectura.json` (capa 1)

```json
{"pieza": "R68/ad1", "modelo": "gemini-…", "fuente_palabras": "edit/timeline.json",
 "oraciones": [
  {"i": 0, "texto": "…", "w0": 0, "w1": 11, "t0": 0.00, "t1": 3.42,
   "bloque": "HOOK|DOLOR|SEMILLA|PRODUCTO|PRUEBA|OFERTA|CTA|OTRO",
   "tension": [{"w0": 0, "w1": 6, "por": "bucle abierto: anticipa sin decir"}],
   "remate_con_cara": true, "por_remate": "resultado en 1.ª persona",
   "visibles": [{"w": 8, "texto": "frasco", "gatillo": 3, "peso": "producto"}],
   "enumeracion": null}
 ]}
```
`w0/w1` = índices (inclusive) en la lista de palabras del timeline; `t0/t1` = segundos de SALIDA.
`peso` ∈ identidad · prueba · mecanismo · demo · producto · dato · sintoma · objeto (orden de «gana el lugar el que más agrega»).
`gatillo` = número de los 8 gatillos de `/edicion-aroll` §3 (`~/.claude/skills/edicion-aroll/SKILL.md`).

## Tabla de reglas v1 (capa 2) — fuente entre paréntesis

| id | condición | acción | fuente |
|---|---|---|---|
| B1 | b-roll a pantalla completa sobre a-roll que habla | sólo 3 posiciones en la oración: **INICIO** (entra con la 1.ª palabra) · **DELAY** (entra justo después de la 1.ª o 2.ª palabra) · **FINAL** (termina con la última palabra) | Leandro 06-10 |
| B2 | todo borde de b-roll | ENTRE dos palabras: «justo antes» = cuadro anterior al ataque; «justo después» = apenas termina lo audible. Nunca a mitad de palabra | Leandro 06-10 |
| B3 | todo clip | ≤ 2,5 s (tolerancia +0,1) · piso 0,8 s · si el tramo pide más → 2.º clip consecutivo, corte entre palabras | Leandro 06-10 |
| B4 | oración con `remate_con_cara` | no admite FINAL (sólo INICIO o DELAY) | Leandro 06-10 |
| B5 | palabras dentro de `tension` | sin b-roll: queda la persona | Leandro 06-10 |
| B6 | oración sin `visibles` | sin b-roll (no hay gatillo: el b-roll entra cuando la voz nombra algo visible) | CLAUDE.md B-ROLL «Gatillos» |
| B7 | dos candidatos por el mismo lugar | gana el de mayor `peso` | CLAUDE.md «gana el lugar el que más agrega» |
| B8 | posición | la ventana debe contener el `visible` y entrar 0,3-0,4 s antes de él cuando el borde-entre-palabras lo permite; repartir INICIO/DELAY/FINAL en la pieza (todo INICIO = ansioso) | CLAUDE.md «corte 0,3-0,4 s antes» + BROLL.md |
| B9 | `enumeracion` | un clip por ítem, consecutivos | CLAUDE.md «un clip por ítem si enumera» |
| B10 | bloque HOOK | sin b-roll por keyword | CLAUDE.md «nunca en el HOOK» |
| B11 | último b-roll de la pieza | producto | CLAUDE.md «último b-roll = producto» |
| B12 | modo ≠ talking-head a pantalla completa (split, PIP, b-roll ya puesto) | el cerebro no pone b-roll ni zoom ahí | CLAUDE.md espacio/PIP |
| Z1 | «zoom» | PROGRESIVO (rampa del encuadre normal a uno más cerrado sobre la persona); «zoom-out» = al revés | Leandro 06-10 vocabulario |
| Z2 | dónde | sólo talking-head full; bordes entre palabras; ≥ 0,5 s lejos de un corte/luz/b-roll; ~1 cada 10-15 s de talking-head; alterna zoom / zoom-out | `zoom_tramos.py` (29-09) + /ritmo |
| Z3 | tramo de `tension` (sin b-roll) | candidato a zoom progresivo (la cara carga la tensión) | ⚠ PROPUESTA de Opus 06-10, NO dictada: se imprime como propuesta hasta que Leandro la confirme |
| B13 | clips elegidos de la pieza | ≥ 70 % SIN persona (producto, objeto, 3D, lugar, manos sin cara); el 30 % con persona para lo que sólo una persona cuenta (emoción del síntoma, el «antes») | Leandro 07-10 (BROLL.md) |
| B14 | elección del clip | 1.º los clips propios de la pieza (`job.broll`), después el banco por DESCRIPCIÓN (`_INDICE_LOCAL.json`, `clip_info.py`); en el video ningún clip dos veces y ≤ 1 por video de origen; primeros 9 s sin banco; banco ≤ 24 % de la duración; pipeta a la boca → 3D sublingual | CLAUDE.md B-ROLL (banco, 04-10) |
| M1 | pieza RÉPLICA (mapeada a una referencia) | v1: el cerebro NO reemplaza el plan de la referencia (manda la regla vigente «réplica copia cortes y largos»); corre en modo AUDITAR y lista cada choque regla-nueva vs referencia para Leandro | pregunta abierta a Leandro 06-10 |
| R1 | todo el plan | máx. 2 estímulos ALTOS en 0,5 s y 3 en 1 s (corte de b-roll = ALTO); si se pasa, se descarta el de menor peso | /ritmo |

Cada decisión y cada descarte llevan sus `regla_ids`. Regla nueva de Leandro → fila nueva acá + en `reglas.json`.

## Esquema `decisiones.json` (capa 3)

```json
{"pieza": "R68/ad1", "generado": "2026-10-06T20:00", "lectura": "edit/_lectura.json", "reglas_version": 1,
 "decisiones": [
  {"tipo": "broll", "t0": 4.12, "t1": 6.40, "oracion": 2, "posicion": "DELAY",
   "entra_tras": "me", "sale_antes": "y", "visible": "frasco", "que_mostrar": "frasco de gotero Mentra en mano",
   "clip": null, "clip_candidatos": ["frasco/real/…mp4"], "regla_ids": ["B1","B2","B3","B8"], "por": "…"},
  {"tipo": "zoom", "t0": 9.80, "t1": 12.10, "f": 1.10, "oracion": 4, "regla_ids": ["Z1","Z2","Z3"], "propuesta": true, "por": "…"}
 ],
 "descartes": [{"oracion": 1, "motivo": "tensión: queda la persona", "regla_ids": ["B5"]}]}
```

## Estado
- 06-10 HECHO: `linea_tiempo.py` + `broll_vs_reglas.py` (R68: 34 b-rolls, 11 MEDIO, 8 a mitad de palabra, 11 > 2,5 s) · `zoom_tramos.py` progresivo default (+ `medir_zoom.py`) · `leer_guion.py` escrito, agente cortado a mitad de prueba (R68 ad1/ad3 con `_lectura.json`, sin validar).
- 07-10: fase 2 (Leandro: «implementalo todo»). Piloto = R64/c1 (13 inserts full) y R65/ad4 (10), talking-head propio, no réplica.
- 06-10: diseño + reglas B1-B5 dictadas por Leandro; construcción con agentes Sonnet (capa 1 · linea_tiempo + verificador · zoom progresivo → después capa 2/3 + aplicar).
