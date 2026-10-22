# OPTIMIZAR — framework para cambiar el sistema sin equivocarse

> Leandro 28-09: *«siempre al querer optimizar, te voy a pedir cuánto ahorro de tokens y tiempo se traduce. para
> esto debe ser certero… armate un framework o ALGO PRECISO para que no te pierdas de nada y no decidir hacer
> cambios de sistema que terminan siendo erróneos.»*
> Prioridad fija: **NO FALLO > tokens > tiempo.** Ningún ahorro justifica tocar un control de calidad.

## 1 · Qué número es CERTERO y cuál no

| nivel | qué es | de dónde sale | cómo se dice |
|---|---|---|---|
| **MEDIDO** | pasó, está en los registros | `costo_edicion.py` (tokens, pasos, minutos, corridas por pieza) · `time` sobre material real (segundos de máquina) · VMAF / gates / `test_cortes` (calidad) | «medido: X» + la fuente |
| **DERIVADO** | cuenta sobre lo medido, con un supuesto explícito | fórmula del §3 sobre la base medida | «derivado: X, suponiendo Y» |
| **ESTIMADO** | juicio, sin datos propios | experiencia, docs | «estimado, sin medir» — nunca como argumento principal |
| **DESCONOCIDO** | no hay cómo saberlo todavía | — | «no lo sé; se sabe midiendo Z» |

⛔ **Un ahorro de un cambio de COMPORTAMIENTO (agente, flujo) nunca es MEDIDO antes de hacerlo**: como máximo es
DERIVADO. Pasa a MEDIDO sólo con el ANTES/DESPUÉS del §4. Un ahorro de MÁQUINA (codec, GPU) sí se puede medir
antes, con `time` sobre el mismo material.

## 2 · La base — medir ANTES de proponer

```
python scripts/analisis/costo_edicion.py --desde <fecha> --piezas --json analisis/_costos/base-<fecha>.json
```
Da por agente `editor`: pasos · tokens reales · costo equivalente · minutos · corridas de `editar.py` · reparto por
categoría (PIPELINE, CONTROL, LEER_DOC, CONFIG…) y el **TIPO DE TAREA** (del comienzo del pedido).
⛔ **Se compara sólo dentro del mismo tipo** (`--tarea EDICION`): una corrección, un PDF o una herramienta no son una
edición. **Base del 28-09** (16→28-09, medianas por agente):

| tarea | n | pasos | tokens | min | corridas editar.py |
|---|---|---|---|---|---|
| EDICION | 36 | 89 | 16,6 M | 29 | 7 |
| CORRECCION | 21 | 91 | 16,9 M | 33 | 10 |
| PDF | 7 | 187 | 52,9 M | 49 | 7 |
| HERRAMIENTA | 4 | 104 | 22,6 M | 45 | 9 |
| ANALISIS | 19 | 11 | 1,6 M | 2 | 0 |
| OTRA (sin clasificar) | 31 | 33 | 6,6 M | 10 | 0 |

⛔ **Desde el 28-09 todo pedido a un agente empieza con `[TAREA: <TIPO> · <pieza>]`** (CLAUDE.md, Protocolo): con
etiqueta la clasificación es EXACTA. Los registros se guardan 90 días (`cleanupPeriodDays` en
`~/.claude/settings.json`; el default de 30 borraba la base vieja) y cada base se congela en `analisis/_costos/`.
⚠ Sin etiqueta (agentes anteriores) la clasificación es por texto: **verificarla con `--piezas` antes de creerle**. El 28-09, buscando en todo el
pedido, 18 de 20 «TRANSCRIBIR» eran ediciones que nombraban un paso de transcripción; mirando sólo el comienzo
quedaron 0. «OTRA» (31) incluye trabajo de FOUNDER que el patrón no reconoce: revisar si pesa en lo que se mide.

⚠ Trampas del instrumento (ya corregidas en el script; si se mide a mano, se repiten):
- Contar por LÍNEA del transcript infla 1,5-3×: una respuesta ocupa varias líneas con el mismo `usage` → agrupar
  por `message.id` (error cometido el 28-09).
- La sesión en curso termina en una línea truncada → saltearla, no abortar.
- Comparar piezas de distinto TIPO (talking-head vs. PIP vs. dualcast), distinta TAREA (edición vs. corrección vs.
  PDF) o n=1 no prueba nada.
- Clasificar por palabras sueltas del pedido miente (ver arriba): se mira el comienzo y se verifica a mano.
- La mediana, no el promedio: una pieza rara (R66-c5: 160 M) arrastra el promedio.

## 3 · Cómo se DERIVA un ahorro (antes de hacerlo)

**Tokens de un paso = el contexto que relee en ese paso.** Entonces:
- Quitar *k* pasos ≈ *k* × contexto medio de esos pasos (se lee de la base, por categoría).
- Sacar un texto de *t* tokens que entra en el paso *i* de *n* ≈ *t* × (*n* − *i*) (lo que se deja de releer).
- Bajar el arranque en *a* tokens ≈ *a* × pasos por pieza (vale para TODAS las llamadas).
- **Tiempo** = pasos quitados × segundos por paso (medir en la base: minutos / pasos) + segundos de máquina (`time`).

Cada derivado lleva el supuesto a la vista: «si una pieza pasa de 14 a 3 corridas y cada corrida con su
arreglo son ~6 pasos…».

## 4 · El protocolo — 7 pasos, en orden, sin saltear

1. **BASE:** `costo_edicion.py` del período reciente (o `time` si es de máquina). Sin base no hay propuesta.
2. **HIPÓTESIS:** qué cambia, por qué mecanismo, qué categoría de la base ataca, cuánto (DERIVADO, con rango) y
   el costo de hacerlo (tiempo y tokens, una vez).
3. **GUARDA DE CALIDAD** (si una respuesta es «sí», se frena y se pregunta a Leandro):
   - ¿Quita, saltea o afloja algún gate, control, paso de `editar.py` o regla de la casa?
   - ¿Cambia algún criterio (cortes, costuras, subs, cartel, b-roll, transiciones, niveles)?
   - ¿Cambia el RESULTADO visual/sonoro? (si es de máquina: medir calidad antes, VMAF/gates, como NVENC).
   - ¿Toca algo que Leandro cambió hace poco por calidad? (él avisó el 28-09: cuidado).
   - ¿Es irreversible? (sin respaldo o sin forma de volver → no se hace).
4. **PROPUESTA A LEANDRO** con la tabla del §5. Se hace sólo con su OK.
5. **PILOTO:** aplicar en 1-3 piezas (o el material de prueba), con `test_cortes` en verde si toca el motor.
6. **DESPUÉS:** `costo_edicion.py --corte "<fecha-hora del cambio>"` sobre piezas del mismo tipo. Resultado
   MEDIDO contra lo DERIVADO. n chico → decirlo.
7. **DECISIÓN Y REGISTRO:** adoptar si mejoró y la calidad quedó igual; si no, revertir. Siempre una fila en
   `analisis/OPTIMIZACIONES-LEDGER.md` (predicho vs. real): así la próxima derivación se calibra con lo que
   pasó de verdad.

## 5 · Formato fijo de toda propuesta

| campo | contenido |
|---|---|
| qué | el cambio en una línea |
| ataca | la categoría/paso de la base y su peso medido (p. ej. «corridas de editar.py: mediana 7, p75 14») |
| 🪙 tokens | por pieza y por tanda de 10 — MEDIDO / DERIVADO (supuesto) / ESTIMADO |
| ⏱ tiempo | ídem |
| costo de hacerlo | tiempo y tokens, una vez |
| guarda de calidad | las 5 preguntas del §4.3 respondidas |
| cómo se verifica | qué medición del §4.6 y cuándo |
| reversible | cómo se vuelve atrás |

## 6 · Lo que NO se hace nunca por ahorrar
- Quitar o aflojar un control, un gate o un paso de la ruta.
- Bajar de modelo al agente sin medir antes que no falla más (Leandro: «no fallar»).
- Presentar un ESTIMADO como si fuera MEDIDO, o un ahorro de comportamiento como certero antes del §4.6.
