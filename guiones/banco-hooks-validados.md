# MENTRA — Banco de HOOKS validados

> Hooks que ya corrieron con plata y arquetipos reutilizables. Se **eligen de acá** antes de
> escribir uno nuevo. Reglas de forma en `/estructura-guion-lalanne` §1.
> Métricas y veredictos en `MENTRA-METRICAS.md`.

## Las reglas de forma — ⚠ RELAJADAS EL 2026-08-13

> **Leandro, con el banco de hooks virales en la mano:** *«si hay condiciones que te había dado
> previamente para hooks, y van en contra de muchos de estos hooks, quiero que
> remuevas/modifiques las condiciones porque estos hooks sí son virales (eso sí, hay que dar un
> mínimo de contexto en el primer bloque)»*.

**Lo que CORTA quedó en una sola cosa:**

1. ⛔ **MÍNIMO DE CONTEXTO en el primer bloque** — tiene que entenderse **de qué habla**. Da
   igual en qué oración aparezca. Si en todo el bloque no hay ni síntoma ni salida, va en rojo.
   Lo corta `qa_tanda.py` gate 4/7.
2. ⛔ **Dice "el pitido" / "el zumbido en el oído"** — nunca "el tinnitus" (gate LÉXICO).
3. ⛔ **Nunca suena vendido** ni presenta el producto en el hook ([[copy-hook-sin-vender-ancla-externa]]).

**Lo que pasó a GUÍA — orienta, ya no corta:**

- **≤7 palabras la primera frase.** Sigue siendo lo que mejor pega y el default al escribir, pero
  **un hook viral de 10-12 palabras ya no es un error**: media docena de moldes del banco externo
  no entran en siete y funcionan igual.
- **Las tres patas — SÍNTOMA · SITUACIÓN · SALIDA.** Siguen siendo la forma más completa cuando el
  molde las admite, y el gate las **informa en amarillo**. Pero ya no son requisito: estaba medido
  que en rojo duro caían **37 de los 39 hooks de R34-R37**, y la corrida del 2026-08-13 sobre R41
  y R42 muestra que **las 19 piezas entregadas tienen al menos una pata floja**. Una regla que
  ninguna pieza cumple no es una regla.
- **El síntoma en la PRIMERA oración.** Degradado a amarillo: **hay familias virales que demoran
  el tema a propósito y ese retardo ES el gancho** (*«Hace tres años…, hoy…»*, *«No sos el único.
  Yo también lo escucho»*). Cuando el molde lo admite, adelante sigue siendo mejor.
- Si es **causal**, conviene nombrar **causa + síntoma** con la palabra dicha.

**Lo que NO se tocó, y por qué** — no son reglas de estilo:

- **Nunca pide que se queden** (*«dame 30 segundos»*, *«no sigas scrolleando»*). El propio corpus
  viral trae la evidencia en contra: el comentario más votado de un reel *sobre hooks que siempre
  funcionan* es **«"don't scroll" makes me instantly scroll»**, 224 likes
  ([[hooks-sin-retencion-bait]]).
- **Autoridad fabricada** (*«Harvard confirmó»*, *«un estudio con 10.000 personas»*) y **framing
  conspirativo**. En un suplemento para la salud eso no es un tic de copy: es evidencia inventada
  y terreno de moderación de Meta. Si se quiere abrir, es una decisión aparte y explícita.

Banco externo de construcciones: **`banco-hooks-virales.md`**.

---

## El hook ESCRIBE el público (2026-08-13)

De los seis bloques del guión, **el hook es el único que escribe sobre el público; los otros cinco
leen.** Meta no recibe el público configurado: lo deduce del creativo, y la retención de los
primeros segundos es lo que reconstruye a quién buscar mañana (memoria
`meta-el-creativo-es-el-targeting`). Tres consecuencias al escribir uno:

- **No es una compuerta, es un SELECTOR.** No decide *cuántos* pasan, decide **quiénes** — y todo
  lo que se mide después (retención, ROAS, el veredicto sobre el cuerpo) queda condicionado a esa
  selección. Ningún cuerpo arregla a la persona equivocada.
- **Capturar no alcanza: también hay que DESCARTAR.** El `r26m-c9_seguridad52` capturó **66 %** y
  retuvo **7,48 %**: el hook más capturador de la cuenta perdió plata. La métrica no es captura,
  es **captura calificada** (`MENTRA-METRICAS.md` §1.bis). Y un hook que trae al que no es, además
  de no vender, **ensucia el dato del cuerpo** — la curva de retención te miente sobre un cuerpo
  que nunca tuvo al público que le correspondía.
- **La escalera de edad (§C) hace trabajo de TARGETING, no de identificación.** Decir la edad en
  el hook es, literalmente, el mecanismo por el que la pieza elige a quién se le muestra.

---

## A · Las dos FAMILIAS

### A1 · HOOK MIEDO (la de siempre)
Va al miedo real: que empeore, quedarse sordo, aislarse, no dormir más.

### A2 · HOOK RESULTADO (nueva, 2026-08-01 — regla de Tommy vía Gonza)
**Dice el resultado ideal ya conseguido.**
> *"Que ya el hook tire la situación ideal que el cliente quiere."*
- *"Mirá cómo se me achicó el zumbido."*
- *"Hace tres semanas que duermo enseguida."*
- *"Me alegré tanto cuando bajó el pitido."*
- ⚠️ **reduje / bajó / se me achicó / pasó a segundo plano** — NUNCA *se me fue* ni *me curé*.

### A3 · HOOK DE ACTIVO — «ACTIVO = RESULTADO» (nueva, 2026-08-09 — Loom de Gonza)
**Abre por el ingrediente nombrado + lo que produce.** Es la primera familia que entra por la
química y no por el síntoma ni por la escena.
> *«Ginkgo biloba más L-Teanina… L-Teanina es igual zumbido afuera.»*
- *«¿Vos sabías que el Ginkgo y la L-Teanina bajan el pitido?»* — combina con el arquetipo
  **«¿VOS SABÍAS QUE…?»**, ya validado.
- Sigue valiendo **mono-activo**: si la pieza abre nombrando dos activos, esos dos son los de
  toda la pieza (y el remate de conjunto al final).
- ⚠️ **SIN CIFRA DE EFICACIA.** Gonza lo tanteó como *«tu zumbido va a disminuir un 50 %»*: eso es
  un número sin estudio detrás, dicho como promesa del producto — lo que la regla de marca no
  permite y lo que más rápido levanta una revisión de Meta en salud.
  **Un número de resultado entra en boca del que lo vivió y con su escala en el mismo bloque**,
  nunca en boca de la marca: *«la primera semana lo anotaba en ocho de diez; la última, en
  cuatro»*, *«a los dos meses me acuerdo de que estaba, no lo escucho»*.

**En una tanda entran las dos familias.** No hacer 12 piezas de una sola.

---

## B · ARQUETIPOS validados (se re-repiten con otro ángulo)

| Arquetipo | Plantilla | Estado |
|---|---|---|
| **¿Vos sabías que…?** | *"¿Vos sabías que los turnos noche pueden agrandar el zumbido?"* | ✅ *"lo podemos re-repetir con otros ángulos también, literal"* |
| **Dormís cortado** | *"¿Dormís cortado todas las noches por el pitido?"* | ✅ *"esto puede ser muy ganador"* |
| **Me llegó algo** (unboxing) | *"Me llegó esto para el pitido."* | ✅ validado en tandas previas |
| **Por edad** | *"Si tenés más de 55, esto te va a pasar."* | ✅ escalera **50 · 55 · 60 · 65+** |
| **Causal** | *"Me agarró COVID y me quedó el pitido."* | ✅ ángulo COVID validado |
| **Superlativo del ingrediente** | *"Este es el suplemento más comprado del mundo para el pitido."* | ✅ ROAS 4,01 |
| **Razón concreta** | *"Ese pitido de la noche tiene una razón concreta."* | ✅ ROAS 4,61 |
| **Enumerativo** | *"5 cosas que te agrandan el pitido sin que te des cuenta."* | ✅ mejor retención del lote |

Los 10 arquetipos generales de Meta siguen vigentes: ver memoria `hooks-meta-ads-10`.

---

## C · La ESCALERA DE EDAD (herramienta, NO obligatoria — 2026-08-13)

> *"En el hook mismo podemos tirar videos: 'si tenés 30 años', 'si tenés 40', 'si tenés 50'.
> Acá lo que más está funcionando: 55 años, 50 años, 60 años, más de 65."*

⚠ **Nombrar la edad NO es obligatorio** (Leandro, 2026-08-13). La escalera es una **herramienta
de targeting** —la edad dicha selecciona y descarta ([[hook-escribe-el-publico]])— y se usa
**cuando suma al argumento**, no como requisito de todo hook: en R42-c1 la edad ES el argumento
(«a los sesenta y cinco ya te hiciste todos los estudios»), y ahí vale; un hook que funciona sin
edad no se estira para meterla.

**Peso hoy:** `50` · `55` · `60` · `65+` ← acá está el volumen.
**A probar:** `30` · `40` (menos peso, pero abren públicos nuevos).

---

## D · HOOKS a NO repetir

| ✗ | Por qué |
|---|---|
| *"Me contagié en la primera ola y quedé con tinnitus."* | capturó al 46 % y **nadie entendió de qué hablaba** |
| Cualquiera con la palabra **"tinnitus"** en la primera frase | *"le pregunto a la gente lo del tinnitus y no entiende nada"* |
| Cualquiera que pida tiempo (*"dame 30 segundos", "quedate"*) | retención-bait, memoria `hooks-sin-retencion-bait` |
| Cualquiera que suene vendido | memoria `copy-hook-sin-vender-ancla-externa` |
| Hook sobre **estrógeno / hormonas** | ángulo muerto (2026-08-01) |
