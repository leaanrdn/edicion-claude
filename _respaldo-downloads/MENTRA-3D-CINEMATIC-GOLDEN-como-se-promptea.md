# MENTRA — el estilo **3D CINEMATIC GOLDEN**, cómo se promptea

> **Para qué es este doc.** Enseñar a escribir los prompts del estilo **3D cinematográfico en
> penumbra con dorado incandescente**: la fórmula, las reglas que lo sostienen, los 20 prompts de
> la pieza que salió mejor, y las trampas donde se rompe. **Autosuficiente**: no hace falta el
> repo ni ningún otro doc.
>
> **Marca:** Mentra Labs, un **gotero sublingual para el tinnitus** (el pitido/zumbido en el
> oído), público 30+. El estilo se usa como **b-roll de mecanismo** dentro de un anuncio vertical,
> o como pieza entera sin cara.

---

# 0 · Lo primero: hay DOS estilos 3D y se confunden todo el tiempo

Esta es la causa número uno de un prompt mal escrito. Son estilos **distintos**, con plantilla
distinta, y hasta en **idioma distinto**:

| | **3D CINEMATIC GOLDEN** | **3D DIGITAL REPRESENTATION** |
|---|---|---|
| **qué es** | render cinematográfico: penumbra, dorado incandescente, profundidad de campo | render limpio y legible, **tipo esquema** |
| **para qué** | el mecanismo cuando tiene que **emocionar** | el mecanismo cuando tiene que **explicar** |
| **fondo** | negro / penumbra | clínico, claro o neutro |
| **idioma del prompt** | **español** | **inglés** |
| **cabecera** | ninguna | `3d digital representation.` |
| **cola** | la cola fija larga (§2) | `no ui. no text` |
| **se impone en** | cronologías, piezas sin cara, remates emocionales | toda pieza de AUTORIDAD y todo bloque de MECANISMO explicativo |

Ejemplo real de **DIGITAL REPRESENTATION** (el otro, para que no se mezcle):

```
3d digital representation. Macro of a tiny blood vessel inside the inner ear narrowing and
restricting the blood flow, red cells struggling to pass through. no ui. no text
```

Ejemplo real de **CINEMATIC GOLDEN** (el de este doc):

```
Un corte de vaso sanguíneo azulado abriéndose, macro, con el flujo dorado avanzando hacia una
cóclea al fondo. Nadie en cuadro. Render 3D cinematográfico vertical 9:16, fondo en penumbra,
dorado incandescente que resalta el elemento clave, profundidad de campo, atmósfera médica
premium. Sin texto.
```

⚠ **Y ninguno de los dos es el ANIMADO.** El animado es **3D pixar con PERSONAJE** —la venita con
ojos y boca, hablando en lipsync—. Si el prompt no tiene un personaje con cara, no es animado.

---

# 1 · La fórmula

Todo prompt de este estilo es **exactamente dos partes**:

```
[QUÉ SE VE, en una oración] + [LA COLA FIJA, palabra por palabra]
```

**La cola no se reescribe nunca.** Es lo único que hace que veinte clips se lean como una sola
pieza. Escribir veinte prompts libres da veinte estéticas distintas, aunque cada uno esté bien.

En producción los prompts se **generan por código** —una constante con la cola y una lista con los
cuerpos—, no a mano. Así no hay deriva entre el clip 3 y el 18.

## 1.1 · La cola fija

```
Render 3D cinematográfico vertical 9:16, fondo en penumbra, dorado incandescente que resalta el
elemento clave, profundidad de campo, atmósfera médica premium. Sin texto.
```

**23 palabras.**

⛔ **Y acá hay una corrección importante que el corpus original no cumple.** La casa tiene un tope
de **40 palabras por prompt de imagen** (lo que se pega en el motor). Medidos los 20 prompts de
referencia: cuerpo de **14 a 41 palabras, media 24** → prompt completo de **media 47**. **Sólo 1
de los 20 entra en 40.** El corpus es **anterior** a la regla del tope.

**Si aplicás el tope —y hay que aplicarlo—, la cola va comprimida:**

```
Render 3D cinematográfico 9:16, penumbra, dorado incandescente sobre el elemento clave,
profundidad de campo. Sin texto.
```

**16 palabras**, y deja **24 para el cuerpo** — exactamente la media real de los cuerpos que
funcionaron. Se sacan `vertical` (el 9:16 ya lo dice), `que resalta` (redundante con `sobre`) y
`atmósfera médica premium` (lo produce la penumbra + el dorado). Lo que **no se toca** es
`Sin texto.`

## 1.2 · El prompt de VIDEO va aparte, y en inglés

La imagen es el **primer frame** del clip; el motor de video la anima. Son dos prompts distintos:

| | imagen | video |
|---|---|---|
| idioma | **español** | **inglés** |
| dice | qué se ve, en estado | **un solo movimiento** |
| cierra en | `Sin texto.` | `No text, no dialogue.` |

```
Slow push-in toward the ear while the golden wave pulses once. No text, no dialogue.
```

**Un movimiento por clip, no dos.** `Slow push-in` · `slow orbit` · `rack focus` ·
`lateral dolly` · `very slow pull-back` · `macro push-in`. La cámara es lenta **siempre**: es un
render médico premium, no un tráiler.

---

# 2 · Las seis reglas

### ⛔ 2.1 · UN solo elemento clave por cuadro

La cola promete que el dorado *resalta el elemento clave* — así que tiene que haber **uno**. El
capilar, la hoja, el frasco, la cóclea, la puerta. Un cuadro con dos cosas igual de importantes
**deja al motor decidir, y decide distinto cada vez**.

Cuando hay varios objetos, uno se enciende y **los demás quedan apagados y fuera de foco**:

> *«Una puerta cerrada al fondo de un pasillo en penumbra, plano general, con el marco encendido
> en dorado; los tres objetos quedan adelante, apagados y fuera de foco.»*

### ⛔ 2.2 · El par A/B: **A establece, B remata**

El formato pide **dos clips de 3-4 s por bloque de voz**. Lo que lo hace funcionar es que el
segundo **paga** al primero — no que sea otro ángulo del mismo plano. Dos ángulos de lo mismo son
un plano estirado.

| A establece | B remata |
|---|---|
| los tres objetos descartados sobre la mesa negra | **la puerta que ninguno abre** |
| la onda que baja de nivel escalón por escalón | **la charla en la cocina que ahora se entiende** |
| el oído que late en el sillón | **el calendario que frena en el día marcado** |
| la cóclea que se aquieta | **el living sin una sola onda en el aire** |

Test: si B se puede describir como «lo mismo desde otro lado», está mal.

### ⛔ 2.3 · Ninguna imagen escribe NADA

Todo prompt cierra en **`Sin texto.`** y todo prompt de video en **`No text, no dialogue.`**

Los carteles —`DÍA 1`, `DÍA 30`, títulos— **se queman en la EDICIÓN**, nunca se pidan al motor.
El motivo está medido: cuando el motor escribe, escribe **en inglés y con palabras inventadas**
(salieron «THE INNER'L EAR», «ENFOGEE», «INDUSTRIA ARGENTINA» sobre un producto argentino).
**Si el motor no escribe, no puede escribir mal.**

### ⛔ 2.4 · «Nadie en cuadro» se declara explícito

Si la escena no lleva gente, el prompt lo **dice**: `Nadie en cuadro.` Si la lleva, dice quién y
que no hay nadie más: `Nadie más en cuadro.` Sin eso el motor puebla el fondo.

En este estilo la figura humana, cuando aparece, es un **hombre-radiografía**: torso anatómico
translúcido, nunca una persona fotorrealista. Eso lo mantiene del lado del render y no de la
escena filmada.

### ⛔ 2.5 · El frasco se NOMBRA, no se describe

Va **«frasco de gotero Mentra»** y nada más. **Sin** *ámbar*, **sin** *etiqueta clara*, **sin**
*texto demasiado chico para leerse*. Describir la etiqueta es lo que le da al motor material para
inventarla — y además cada tanda salía con un frasco distinto.

Lo que **sí** se declara es el **estado**: cerrado, empezado, todavía en la caja.

Y el producto va **close-up llenando el cuadro**, siempre: *«el frasco llena el cuadro y es lo
único en foco»*. El inserto de producto existe para que se **vea** el producto.

### ⛔ 2.6 · Si la pipeta sale del frasco, el líquido es **ROSA**

Adentro del vidrio ámbar no se ve; apenas la pipeta sale, el color queda a la vista y **el motor
lo inventa**. Se declara literal:

> *«el líquido que se ve adentro de la pipeta es de COLOR ROSA»*

Y la toma del gotero tiene su propia forma: **cabeza derecha, boca CERRADA, cero gotas cayendo**.
Nunca lengua afuera, nunca cabeza hacia atrás, nunca una gota suspendida en el aire.

---

# 3 · Los 20 prompts de referencia

Pieza sin cara: 10 bloques de voz × 2 clips = **20 clips mudos de 3-4 s** + una sola lectura de
voz en off encima. Cada línea es el **cuerpo**; la cola fija se le pega a todas.

| # | A/B | bloque | cuerpo del prompt | video |
|---|---|---|---|---|
| 01 | A | HOOK | Un hombre-radiografía sentado en un sillón, torso anatómico translúcido, plano medio, quieto y de perfil; el oído interno late con una onda dorada. Nadie más en cuadro. | Slow push-in toward the ear while the golden wave pulses once. |
| 02 | B | HOOK | Un calendario de pared en penumbra, close-up, con las hojas girando; la última queda marcada por un halo dorado. Nadie en cuadro. | Pages spin fast and stop dead on the marked day, golden halo settling. |
| 03 | A | LOS DESCARTES | Un audífono, un parlante chico y un blíster de pastillas alineados sobre una superficie negra reflectante, plano general corto, con un dorado tenue que apenas los roza. Nadie en cuadro. | Slow lateral dolly across the three objects, their reflections sliding underneath. |
| 04 | B | LOS DESCARTES | Una puerta cerrada al fondo de un pasillo en penumbra, plano general, con el marco encendido en dorado; los tres objetos quedan adelante, apagados y fuera de foco. Nadie en cuadro. | Rack focus from the dim objects to the glowing door frame. |
| 05 | A | DÍAS 1 A 3 | Una hoja de Ginkgo dorada suspendida sobre fondo negro, close-up, con las nervaduras encendidas. Nadie en cuadro. | Slow orbit around the leaf as the veins light up one by one. |
| 06 | B | DÍAS 1 A 3 | Un corte de vaso sanguíneo azulado abriéndose, macro, con el flujo dorado avanzando hacia una cóclea al fondo. Nadie en cuadro. | Camera travels inside the vessel following the golden flow toward the cochlea. |
| 07 | A | DÍAS 4 A 7 | Una cabeza de perfil en penumbra con el nervio auditivo trazado en rojo intenso, plano cercano, que va bajando a un dorado tibio. Nadie más en cuadro. | Slow push-in on the nerve as the red cools into warm gold. |
| 08 | B | DÍAS 4 A 7 | Un hombre-radiografía acostado de costado durmiendo, torso anatómico translúcido, plano medio, con ondas lentas y doradas alrededor de la cabeza. | Gentle overhead drift while the waves stretch and slow down. |
| 09 | A | DÍAS 8 A 12 | Una cóclea dorada en espiral, macro, con las ondas de su interior perdiendo amplitud. Nadie en cuadro. | Slow spiral orbit as the inner waves flatten out. |
| 10 | B | DÍAS 8 A 12 | Un living en penumbra con un hombre-radiografía sentado y quieto, plano general, y el aire alrededor completamente liso, sin una sola onda. | Very slow pull-back opening from the figure to the still room. |
| 11 | A | DÍAS 13 A 21 | Una onda sonora dorada suspendida sobre negro, close-up, bajando escalón por escalón de amplitud. Nadie en cuadro. | Lateral tracking shot as the wave steps down level by level. |
| 12 | B | DÍAS 13 A 21 | Dos personas conversando en una cocina en penumbra, plano medio, con las ondas de voz nítidas y doradas entre las dos. | Slow dolly-in between the two as the voice waves sharpen. |
| 13 | A | EL PRODUCTO | Close-up del frasco de gotero Mentra, cerrado, junto a su caja sobre una superficie negra reflectante; el frasco llena el cuadro y es lo único en foco, con un filo de luz dorada. Nadie en cuadro. | Slow orbit around the bottle, the golden rim light sweeping across it. |
| 14 | B | EL PRODUCTO | Macro de la cara inferior de una lengua y una pipeta que entra y descarga debajo; el líquido que se ve adentro de la pipeta es de COLOR ROSA. Ni una gota cae. Estela dorada que se aleja hacia el torrente. | Macro push-in following the golden trail away from the tongue. |
| 15 | A | EL MECANISMO | Macro de un campo de células ciliadas doradas meciéndose en penumbra. Nadie en cuadro. | Slow drift over the field as the cilia sway in sequence. |
| 16 | B | EL MECANISMO | Un haz de fibras del nervio auditivo saliendo de la base de la cóclea, plano cerrado, encendiéndose de punta a punta en dorado. Nadie en cuadro. | Camera follows the light travelling along the fibres end to end. |
| 17 | A | DÍA 30 | Una silla vacía junto a una ventana, plano general, con la luz dorada del atardecer entrando y el cuarto en penumbra. Nadie en cuadro. | Very slow push-in toward the window as the light warms. |
| 18 | B | DÍA 30 | Un corte del oído interno, macro, con una única onda dorada quieta y estable. Nadie en cuadro. | Almost imperceptible drift; the wave holds perfectly still. |
| 19 | A | OFERTA | Close-up del frasco de gotero Mentra junto a su caja sobre superficie negra reflectante, con un sello circular dorado apoyado al lado; el frasco llena el cuadro. Nadie en cuadro. | Slow push-in until the bottle and the seal fill the frame. |
| 20 | B | OFERTA | Close-up de la caja de Mentra girando lento sobre una superficie negra reflectante, con el filo dorado recorriendo los cantos. | Continuous slow rotation, golden edge sweeping the corners. |

⚠ Todos los de video cierran en **`No text, no dialogue.`** (se omite arriba para que la tabla se
lea).

## 3.1 · Lo que se ve leyendo la lista entera

- **La escala se declara siempre**: `macro` · `close-up` · `plano cerrado` · `plano medio` ·
  `plano general` · `plano general corto`. Nunca se deja implícita.
- **El dorado tiene grados y son intencionales**: `dorado tenue que apenas los roza` (lo
  descartado) · `filo de luz dorada` (el producto) · `dorado incandescente` (el mecanismo vivo).
  El dorado es **la atención**, no una capa de color: lo que está apagado está apagado a propósito.
- **El arco emocional está en la LUZ, no en el texto**: rojo intenso → dorado tibio (el nervio que
  se calma), ondas que pierden amplitud, el aire que queda liso. Nadie escribe «mejoró».
- **El último clip es siempre producto.** La pieza cierra mostrando el frasco.

---

# 4 · Cómo se escribe uno nuevo, paso a paso

1. **Escribí el bloque de voz primero.** El prompt ilustra una idea que ya existe; al revés salen
   imágenes lindas que no dicen nada.
2. **Elegí EL elemento clave** de ese bloque. Uno. Si dudás entre dos, ese bloque son dos clips
   (A y B), no un cuadro con las dos cosas.
3. **Escribí el cuerpo en una oración**, en este orden: *qué objeto · en qué estado · con qué
   escala · qué hace el dorado* — y cerrá con `Nadie en cuadro.` (o `Nadie más en cuadro.`).
4. **Pegá la cola.** Sin cambiarle una palabra. Si aplicás el tope de 40, la comprimida.
5. **Escribí el video en inglés: un movimiento lento.** Termina en `No text, no dialogue.`
6. **Revisá la checklist de §6.**

**Plantilla lista para copiar:**

```
[objeto] [estado], [escala], [qué hace el dorado]. Nadie en cuadro. Render 3D cinematográfico
9:16, penumbra, dorado incandescente sobre el elemento clave, profundidad de campo. Sin texto.
```

```
[Un solo movimiento lento de cámara] as [lo que cambia en el cuadro]. No text, no dialogue.
```

---

# 5 · Lo que NO se copia

- ⛔ **No le pidas texto al motor.** Ni `DÍA 1`, ni un rótulo, ni una etiqueta legible, ni «letras
  demasiado chicas para leerse» — eso último es peor: el motor las escribe igual, y en inglés.
- ⛔ **No describas la etiqueta del frasco.** «frasco de gotero Mentra», punto.
- ⛔ **No mezcles los dos estilos 3D en una misma pieza.** Uno explica y el otro emociona; juntos
  se leen como dos videos pegados. Se elige uno por pieza.
- ⛔ **No pongas dos movimientos de cámara en un clip de 4 s.**
- ⛔ **No uses este estilo para un bloque que necesita que se entienda un esquema.** Ahí va el
  `3d digital representation`: la penumbra es justamente lo que le saca legibilidad.
- ⛔ **No repitas el mismo elemento clave en A y B.** Es la falla más común y la más invisible.
- ⚠ **El estilo NO es una escena nocturna.** «Penumbra y dorado» es un **render**; la casa tiene
  prohibidas las escenas de noche y el 3D está exento **porque es un render, no una escena**. La
  distinción es *render vs. escena*, no *oscuro vs. claro*. No lo uses como excusa para ambientar
  una escena real de noche.

---

# 6 · Checklist antes de mandar a generar

- [ ] ¿La cola está **idéntica** en todos los prompts de la pieza?
- [ ] ¿Cada cuadro tiene **un** elemento clave, y el resto está apagado o fuera de foco?
- [ ] ¿B **paga** a A, o es el mismo plano desde otro lado?
- [ ] ¿Todos cierran en `Sin texto.` / `No text, no dialogue.`?
- [ ] ¿Está declarado `Nadie en cuadro.`?
- [ ] ¿El frasco se **nombra** y no se describe? ¿Está en **close-up llenando el cuadro**?
- [ ] Si la pipeta sale del frasco: ¿declaraste el líquido **ROSA**? ¿Cero gotas cayendo?
- [ ] ¿La escala está dicha en cada prompt (macro / close-up / medio / general)?
- [ ] ¿El movimiento de video es **uno solo** y lento?
- [ ] ¿El prompt completo entra en **40 palabras**?
- [ ] ¿El último clip de la pieza es **producto**?
