---
name: mentra-doc-de-produccion
description: "Manual para construir el DOC DE PRODUCCION de Mentra Labs: prompts de imagen, bloques de audioline y b-roll, pieza por pieza, listos para Nanobanana Pro y Veo 3.1. Activar SIEMPRE que el usuario pida armar, escribir, revisar o cerrar un doc de produccion, una tanda o sus piezas; cuando pase un guion ya escrito y necesite convertirlo en prompts y bloques; cuando pida medir fonemas, repartir imagenes madre y derivadas, escribir el b-roll de una pieza, armar la matriz de variedad, la medicion o la checklist final. Tambien ante 'doc de produccion', 'tanda', 'bloque', 'audioline', 'relleno del hook', 'imagen madre', 'derivada', 'dualcast', 'NO-TALKING', 'Corte.', 'matriz de variedad', 'CONTEXTO VISUAL', 'estilo de b-roll', '3D representacion', 'PRODUCT', 'SELFIE', 'ACTING', 'GOLDEN', 'antes y despues', o ante un pedido de prompts para una pieza de Mentra. NO decide copy, hook, angulo ni nivel de consciencia: entra guion escrito y sale el doc. Si el guion tiene un problema, se reporta, no se reescribe."
---

# CÓMO SE ESCRIBE UN DOC DE PRODUCCIÓN — MENTRA LABS

> **Qué es esto.** El manual completo para armar el documento que se le entrega al equipo de
> generación: **prompts de imagen + bloques de audioline + b-roll**, pieza por pieza. Está escrito
> para que un modelo sin acceso al repo ni a los scripts produzca el mismo entregable a mano.
>
> **Dónde empieza y dónde termina.** Entra un **guión ya escrito** —el texto que cada pieza dice—
> y sale el documento listo para que alguien pegue los prompts en Nanobanana y en Veo.
>
> ⛔ **Esto NO decide qué dice el guión.** El copy, los hooks, el ángulo, el arco y el nivel de
> consciencia vienen resueltos de antes y **no se tocan acá**. Si el texto que llega tiene un
> problema de guión, se **reporta**, no se reescribe.

---

## 0 · EL PRINCIPIO QUE ORDENA TODO LO DEMÁS

**Cada bloque del doc es UN CLIP de 8 segundos que un motor de video va a generar.** No es un
párrafo, no es una escena, no es una idea: es un archivo que va a existir. Todo lo demás sale de
ahí.

De ese hecho salen las tres consecuencias que más se olvidan:

1. **El bloque tiene un techo físico.** Ocho segundos son ~112 fonemas. Un bloque de 130 no sale
   más largo: sale **acelerado**, y se escucha como otra persona.
2. **La imagen es el primer frame del clip.** El motor de video no dibuja ni escribe nada nuevo:
   sostiene lo que la imagen le da. Un rótulo mal escrito en la imagen queda mal los 8 segundos.
   Un cuello torcido queda torcido los 8 segundos.
3. **Lo que pasa DURANTE el clip no es una imagen nueva.** Que la persona levante el frasco, que
   un personaje entre en cuadro, que la mano señale — eso lo resuelve el motor de video. Se pide
   una imagen nueva sólo cuando cambia el **estado inicial**.

---

## 1 · QUÉ HACE FALTA ANTES DE EMPEZAR

| # | Insumo | Para qué |
|---|---|---|
| 1 | **El guión**, partido en bloques, pieza por pieza | es el contenido del doc |
| 2 | **Formato de cada pieza** (talking-head · dualcast · QA-comentario · animado · pizarra · faceless · demostración) | decide cuántas imágenes lleva |
| 3 | **Avatar de cada pieza**: género, edad, lugar | va en la cabecera de voz y en el prompt |
| 4 | **Qué se ve en cada pieza** (escenario, props) | es el prompt de imagen |
| 5 | **Qué formatos usó la tanda anterior** | para la matriz de variedad |

Si falta el 2, el 3 o el 4, **se pregunta**. Sin eso no se puede promptear.

⛔ **Y con el insumo 2 en la mano se abre `formatos/`**: hay un archivo por formato y **manda sobre
cualquier otra skill del estudio** en lo que toca a este documento. El índice está en
`formatos/_COMO-SE-LEE.md`.

⛔ **Y antes de escribir un solo prompt se pasa `coherencia.md`** — los ocho ejes que verifican que
lo que el guión dice se corresponda con lo que la imagen muestra. Es el error más caro del
documento, porque **recién se ve con los clips generados**, cuando el guión ya está congelado.

⚠ **Si el guión llega sin partir en bloques, partirlo es la primera tarea** — y el corte no es por
oración sino **por clip**: cada bloque tiene que poder decirse en 8 segundos y cerrar una idea.

---

## 2 · EL ESQUELETO DEL DOCUMENTO

```
# <MARCA> — TANDA <N> · <PÚBLICO>

## A · DECISIONES DE PRODUCCIÓN   ← lo que se resolvió y por qué
## B · LAS PIEZAS                 ← el grueso: una sección por pieza
## C · MATRIZ DE VARIEDAD         ← la tabla que prueba que no se repiten
## D · CHECKLIST                  ← lo que se verificó, con marca
## E · LO QUE QUEDA ABIERTO       ← lo que NO se resolvió, dicho
```

Las secciones A, C, D y E son **cortas**. La B es el 85 % del doc.

⚠ **La sección E no es opcional.** Un doc sin «lo que queda abierto» está mintiendo: siempre hay
algo que no cerró. Escribirlo es lo que evita que se descubra con los clips ya generados.

---

## 3 · LA SECCIÓN DE UNA PIEZA — ANATOMÍA COMPLETA

Este es el orden literal. **No se altera**: quien lo lee para generar busca siempre en el mismo
lugar.

```markdown
### 4 · TALKING-HEAD · «pensé que era la heladera»
**Mujer 50, cocina de día**
CONTEXTO VISUAL: cocina limpia, sin producto en cuadro.

**Imágenes: 1**

**▸ Imagen «Mujer 50 en la cocina» (madre)**
`Nanobanana Pro:` `ugc, iphone shot. mujer de 50 años argentina apoyada en la mesada de la cocina, luz pareja de día. no text. no ui. no blur.`

▸ a-roll: **Mujer 50 en la cocina**
**[NO ERA LA HELADERA]** `[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Durante dos años pensé que era la heladera. Después me di cuenta de que también lo escuchaba afuera. Corte. Y ahí recién lo entendí un poco."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
> 38 vocales · **80 fonemas**  ·  audioline **101** (con relleno)

[... el resto de los bloques ...]

**Medición:** cuerpo **94-106 fonemas** · dispersión **12,8 %** ✓ (tope 20 %) · **7 bloques ≈ 46 s** (familia corta)

**B-ROLL**
**▸ 4a · el frasco Mentra** — entra en `[CIERRE · OFERTA]`
> estilo: **PRODUCT** · close-up llenando el cuadro
`Nanobanana Pro:` `close-up llenando el cuadro. un frasco de gotero Mentra cerrado sobre una mesada de madera, luz de día pareja. nadie en cuadro. no text. no ui. no blur.`
`Veo 3.1:` `Slow push-in on the bottle as the daylight shifts across the glass. Silent b-roll, no dialogue. no text. no ui.`
```

### Los renglones de cabecera

| Renglón | Qué lleva | Trampa |
|---|---|---|
| **Título** | `### N · FORMATO · «frase que la identifica»` | la frase es para hablar de la pieza, no va en el video |
| **Ficha** | avatar: edad, lugar, momento del día | **siempre de día y puertas adentro** — ver §5.9 |
| **CONTEXTO VISUAL** | qué se ve en cuadro | ver §7 — es el renglón que más se salta |
| **Imágenes: N** | el número exacto | tiene que coincidir con las que están abajo |
| **B-ROLL** | al final, dentro de la pieza | nunca en una sección aparte |

⛔ **Cada pieza se lee sola.** No existe una «PARTE A de b-roll» al principio del doc con todos los
clips juntos: quien genera la pieza 4 tiene que encontrar en la sección 4 **todo** lo que la pieza
4 necesita. Un doc partido en «parte de imágenes / parte de bloques / parte de b-roll» obliga a
saltar entre tres lugares, y es donde se pierden clips.

---

## 4 · EL BLOQUE

### 4.1 · La plantilla literal

```
**[ETIQUETA]** `[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "<lo que dice> Corte. <relleno>"
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
> <N> vocales · **<M> fonemas**  ·  audioline **<K>** (con relleno)
```

### 4.2 · Los cinco componentes

**① La ETIQUETA** — entre corchetes, MAYÚSCULAS, sin comillas. Nombra en dos o tres palabras **de
qué es ese bloque**, y es el identificador con el que después se le apunta un b-roll, se lo mapea
contra su clip y se lo nombra en cualquier corrección. **Tiene que ser única dentro de la pieza.**

**② La CABECERA de voz** — `[UGC, FEMALE, 47, ARGENTINIAN.]`. Formato, género, edad, acento.
Idéntica en todos los bloques de la misma pieza.

**③ El AUDIOLINE** — el texto del guión, entre comillas, terminado en **`Corte.`**

> ⛔ **`Corte.` va SIEMPRE y va UNA SOLA VEZ.** Es el ancla que el recorte usa para saber dónde
> termina lo que sirve. Si la palabra aparece dos veces —una en el guión y otra en el relleno— el
> recorte puede engancharse en la equivocada y dejar material de más en el video.

**④ Las EXPRESIONES** — **línea fija, sin excepción**:

```
Expresiones: tono tranquilo, gesticula activamente con una mano.
```

⛔ No se varía por bloque, ni por avatar, ni por lo que diga el texto. Dirigir el tono bloque por
bloque es coreografía, y el motor la interpreta distinto cada vez: la misma persona cambia de
energía entre clips y la continuidad se rompe. Y `gesticula activamente con una mano` no es
decorativo — sin eso el motor entrega manos quietas, y una persona hablando sin manos en un
vertical se lee como leída. **Va UNA mano, no las dos**: con las dos el motor gesticula de más y
la persona termina moviéndose como si estuviera dando una charla, que es justo lo que un UGC no
puede parecer.

**⑤ El ACCENT** — línea fija también. En un bloque de dos voces se le agrega el `NO-TALKING`.

### 4.3 · El bloque de DOS VOCES (dualcast)

```
**[LO GENERA TU OÍDO]** `[UGC, FEMALE, 46, ARGENTINIAN.] Audioline: hombre argentino de 55 años(no-lipsync) DICE: "¿Por qué el pitido lo escucho solo yo?" mujer argentina de 46 años(perfect lipsync): "Porque ese sonido lo genera tu propio oído interno. No es un ruido de afuera común. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 46 NO-TALKING.`
```

Tres cosas que sólo pasan acá:

1. ⛔ **El rótulo describe a la PERSONA, no un alias.** Va `hombre argentino de 55 años(no-lipsync)`
   — **nunca `VO:`**. El motor lee ese texto y necesita saber a quién le está poniendo la voz.
2. ⛔ **`NO-TALKING` al final del ACCENT**, nombrando a quien NO habla durante el tramo de la otra
   voz. Sin eso el motor le hace lipsync a las dos y la persona en cuadro mueve la boca mientras
   habla el de afuera.
3. **El que pregunta no aparece nunca en cámara** y por eso **no lleva imagen**. Si la pieza cruza
   géneros (paciente hombre, profesional mujer), se declara en la ficha.

### 4.4 · El RELLENO del hook y del CTA

⛔ **El primer y el último bloque llevan texto de relleno DESPUÉS del `Corte.`**

**Por qué.** El motor **no ajusta la duración del clip al texto**. Medido: 134 fonemas dieron
7,33 s y 86 fonemas dieron 6,20 s — el texto creció 56 % y el clip 18 %. Un bloque de 41 fonemas se
entrega a menos de la mitad de la cadencia natural: no sale corto, **sale arrastrado**.

**Cómo.** El relleno va después del ancla, el motor lo dice —y por eso entrega el texto real a
cadencia normal— y el recorte lo elimina. **No queda en el video.**

```
Audioline: "Tenés el link acá abajo. Sesenta días de garantía: si no notás que baja, se te
devuelve. Corte. Fijate cuando puedas, con tranquilidad, que ahí está explicado."
```

**Cuánto.** Hasta que el audioline completo quede al nivel del cuerpo de esa pieza (~105), no a un
número fijo. Techo: **116**.

**Qué sirve de relleno.** Parafrasear lo ya dicho, o una coda neutra. **Nunca información nueva** —
si aporta algo, va antes del ancla. Y nada que sea un problema si el ancla falla y se cuela.

⚠ **En un bloque de DOS VOCES el relleno se calcula sobre el audioline completo**, no sobre la
línea del avatar. Las dos voces van en el mismo clip, así que lo que fija la cadencia es la suma.
Un bloque dualcast de 33 + 66 = 99 fonemas **ya está en nivel de cuerpo y no lleva relleno**;
agregárselo lo llevaría a 164 y se pasa del techo de 8 s.

### 4.5 · Los fonemas — cómo se miden a mano

El doc anota dos números por bloque: **vocales** y **fonemas**. Las vocales se cuentan; los
fonemas se estiman a partir de ellas.

⛔ **Éste es el único método válido dentro de un doc de producción.** No se transcribe fonémicamente
ni se cuenta sonido por sonido: los rangos y la dispersión de este manual están calibrados sobre
esta estimación, así que medir con otra vara da números que no se pueden comparar contra los topes.

**Contar vocales:**
- Cada letra vocal cuenta una: `a e i o u` (con o sin tilde).
- **No cuenta** la `u` muda de `que · qui · gue · gui`.
- La `y` cuenta sólo cuando es la conjunción («y») o hace de vocal sola.
- Un diptongo cuenta **dos** (`cuando` = u, a, o = 3).

**Estimar fonemas:** `fonemas ≈ vocales × 2,1`

Verificado sobre bloques reales: 19→41 · 52→109 · 51→112 · 49→102 · 48→101 · 54→110 · 32→66. El
error queda dentro de ±5 %, suficiente para trabajar.

**Los rangos:**

| | Rango | Nota |
|---|---|---|
| **Cuerpo — estándar** | **105-112** | el default (≈ 50-53 vocales) |
| **Cuerpo — alternativo** | **102-107** | sólo si el cliente lo pide; se declara en el doc |
| **Primer y último bloque** | **44-70** | el mínimo baja a 44 |
| **Techo físico** | **112** | por encima el clip sale acelerado, sin excepción |

⛔ **Lo único que CORTA es la dispersión**, no el rango: dentro de una misma pieza,
`(máx − mín) / mín ≤ 20 %`, **contando sólo los bloques de cuerpo** (el primero y el último quedan
afuera). El motor no alarga el clip: **acelera al locutor**, así que dos bloques muy distintos de
la misma pieza se escuchan como dos personas.

Al final de cada pieza va el renglón de medición:

```
**Medición:** cuerpo **94-106 fonemas** · dispersión **12,8 %** ✓ (tope 20 %) · **7 bloques ≈ 46 s** (familia corta)
```

⚠ **Si un bloque del guión se pasa de 112, no se reescribe acá: se reporta.** El texto viene
decidido. Lo que corresponde es decir cuál es, cuánto mide y que va a salir acelerado.

### 4.6 · Cuántos bloques lleva una pieza, y cuánto dura

⛔ **Los fonemas NO controlan la duración de la pieza: controlan el ritmo dentro del bloque.** La
duración la da **la cantidad de bloques**, y es la cuenta que hay que hacer antes de escribirlos.

**La regla:** cada bloque aporta **~6,5 segundos** al entregable. El clip generado es de 8 s, pero se
recorta al final de la voz: lo que queda es eso.

*(medido sobre 13 piezas entregadas: media **6,54 s** por bloque, rango 5,1-7,3)*

### La prioridad — de más winner a menos

Los 18 winners, convertidos a bloques y ordenados por **cuántos winners tienen esa cantidad**:

| prioridad | bloques | dura ≈ | winners | cuáles |
|---|---|---|---|---|
| **1º** | **6** | **39 s** | **5** | v07 36s · v05 38s · v06 39s · v14 39s · v02 40s |
| **2º** | **10** | **65 s** | **4** | v04 62s · v11 64s · v01 64s · v17 67s |
| **3º** | **7** | **46 s** | **4** | v12 42s · v16 45s · v09 46s · v13 48s |
| 4º | 8 | 52 s | 2 | v15 51s · v08 52s |
| 5º | 9 | 59 s | 1 | v10 59s |
| — | 11 · 13 | 73 · 83 s | 1 c/u | v03 · v18 |

⛔ **NO hay un molde único: hay DOS familias.** Una **corta** —6-7 bloques, 36-48 s— con **9 de los
18 winners**, y una **larga** —10 bloques, 62-67 s— con **4 más**. Entre las dos, casi nada.

> ⚠ **Por eso el promedio miente.** La media de los 18 da 52,7 s ≈ **8 bloques**, y 8 es justamente
> **la cantidad menos frecuente del corpus**: es el valle entre los dos picos, no el centro de nada.
> Una pieza de 8 bloques no se parece a ningún winner — se parece al promedio de dos cosas
> distintas.

**Se elige la familia, no el promedio.** Y la elige el **FORMATO**. Cruzando los 18 winners con su
concepto fichado:

| formato | bloques | winners | qué dice el dato |
|---|---|---|---|
| **UNBOXING** | **6** | v02 · v07 · v06 (6) · v08 (8) | **3 de 4 en 6**. El más consistente de todos: se abre la caja y se termina |
| **FACELESS** | **6-7** | v14 (6) · v12 · v16 (7) | el dibujo **se agota cuando está completo**; estirarlo obliga a inventar estados |
| **QA-DUALCAST** | **10** | v09 (7) · v10 (9) · v04 · v11 (10) | los cuatro son **autoridad**. Un ida y vuelta **necesita turnos**: con 6 no hay conversación |
| **ANIMADO** | **10** | v01 (10) | un solo dato: cada personaje necesita su bloque |
| **CRONOLÓGICA** | **11** | v03 (11) | un solo dato: cada tramo de tiempo es un bloque |
| **TALKING-HEAD** | **6-13** | v05 (6) · v13 (7) · v15 (8) · v17 (10) · v18 (13) | **no tiene número propio** — es la base, y lo fija el condimento |

⚠ **Talking-head es el disperso a propósito.** Va de 6 a 13 bloques porque el número no lo pone la
base: lo pone lo que la pieza hace encima. La **enumerativa** es la que más estira —v18 son **13
bloques** porque enumera siete activos, uno por bloque— y la **confesional** la que menos (v05, 6).

⚠ **Sin data propia en el corpus:** QA-comentario · checklist · tier list · pantalla dividida ·
vox-pop · EGC. Los cuatro primeros vienen de **moldes externos** y su número está en su archivo
(`checklist.md` N+4 · `tier-list.md` 9); **vox-pop y EGC no tienen ninguna referencia** — ahí el
número se elige por familia y se anota como decisión, no como calco.

⚠ **Nuestras 13 entregas caen casi todas en 6-9**, o sea en la familia corta y en el valle. **La
familia larga está sin explotar**: cuatro winners viven ahí y nosotros casi no entregamos piezas de
10 bloques.

**El techo práctico son 10.** Hay winners de 73 y 83 s, pero cada bloque de más es un clip más para
generar, mapear y editar.

**El piso son 6.** El bloque de CTA **no es obligatorio**: si el penúltimo ya trae la oferta —la
garantía, la devolución—, la pieza cierra ahí y no hay nada que agregar. Un bloque escrito *sólo*
para decir el link no tiene contenido propio, se llena con una frase de identidad tibia y suena a
que la pieza ya terminó.

⚠ **Pero 6 es el piso, no el objetivo.** Cerrar en 6 es una decisión sobre *esa* pieza —el CTA no
aportaba—, no una forma de escribir más corto.

⚠ **Algunos formatos traen su propio número y manda el formato:** `checklist.md` va **N+4** bloques
(uno por ítem, más los cuatro fijos) y `tier-list.md` va **9**. Están en su archivo.

⚠ **Y el número se decide ANTES de escribir**, no se descubre al final: es lo que dice cuántas
imágenes hay que repartir (§5.2) y cuántos clips va a tener que generar el equipo.

---

## 5 · LOS PROMPTS DE IMAGEN

### 5.1 · Madre y derivada

Una pieza tiene **una imagen madre** y, si necesita más estados, **derivadas** que cuelgan de ella.

```markdown
**▸ Imagen «Glóbulo» (madre)** — entra en `[SE LLAMA TINNITUS]`
`Nanobanana Pro:` `render 3d pixar. almohada con luz de mañana, y al lado la oreja de alguien que duerme. UN GLÓBULO ROJO personificado, con ojos y boca, apoyado, mirando a cámara. perfect lipsync. no text. no ui. no blur.`

**▸ Derivada «Cóclea»** (← «Glóbulo», cambio MÍNIMO) — entra en `[CUÁNTA GENTE LO TIENE]`
> *Sobre «Glóbulo»: misma almohada, los anteriores igual, nada se redibuja. Se suma LA CÓCLEA personificada, caracola nacarada con ojos y boca, asomándose del conducto de la oreja. Habla ella. perfect lipsync. no text. no ui. no blur.*
```

**La derivada se escribe como MODIFICACIÓN ANCLADA**, no como una descripción nueva: el generador
de imágenes **re-genera en vez de editar**, así que hay que decirle explícitamente qué NO se toca.
La fórmula: *«Sobre «X»: mismo encuadre, mismo fondo, misma luz. Se suma SOLO esto: …»*

⛔ **El cambio es MÍNIMO o TOTAL, nunca intermedio.**
- **Mínimo:** se agrega un solo elemento y el resto queda congelado.
- **Total:** el contenido cambia entero (misma pizarra, mismo marco, mismo encuadre; se borró todo
  y hay otro dibujo).
- **Intermedio** —redibujar más grande, remarcar, borrar a medias— le da permiso al motor de tocar
  las constantes, y la serie se desarma.

**Y siempre describe un ESTADO, nunca un proceso.** «La mano está levantando el frasco» es un
proceso; «tiene el frasco en la mano, a la altura del pecho» es un estado.

### 5.2 · Cuántas imágenes y cómo se reparten

⛔ **Cada formato tiene su archivo en `formatos/`, y se lee ANTES de escribir los prompts de esa
pieza.** Acá está sólo el número; lo que ese número arrastra —los bloques, el b-roll, la línea fija
que hay que cerrar, lo que se resuelve en edición— está allá.

| Formato | Imágenes | archivo |
|---|---|---|
| **Talking-head** | **1** para toda la pieza | `talking-head.md` |
| **Autoridad** | **1** (lo que cambia está adentro de la imagen) | `autoridad.md` |
| **QA-dualcast** | **1** — el que pregunta no lleva imagen | `dualcast.md` |
| **QA-comentario** | **1** de avatar **+ 1 del comentario, superpuesta** | `qa-comentario.md` |
| **Animado** | **1 por bloque** | `animado.md` |
| **Pizarra / pizarrón** | 1 cada 2 bloques (1 por bloque si enumera) | `pizarra.md` |
| **Faceless** | según los estados del dibujo | `faceless.md` |
| **Unboxing** | **1** — la caja está en cuadro desde el frame 0 | `unboxing.md` |
| **Pantalla dividida** | **2** — el a-roll y el b-roll de la otra mitad | `pantalla-dividida.md` |
| **Checklist** | **N+2** — una por ítem | `checklist.md` |
| **Tier list** | 1 de avatar + el tablero por derivadas | `tier-list.md` |
| **Vox-pop** | **1 por persona** (3) | `vox-pop.md` |
| **EGC** | **1** | `egc.md` |

**Tres reglas de reparto que no se ven hasta que están en pantalla.** Aplican a los formatos que
**reparten** —animado, pizarra, faceless—; en talking-head y dualcast la pieza entera va con una
sola imagen y las tres quedan en `n/a`:

1. **Tope: 2 bloques por imagen.** Una pizarra congelada 3-4 bloques **deja de explicar** — el
   dibujo dice una cosa mientras la voz ya está en otra.
2. **El primer bloque no comparte imagen.** Siempre la suya.
3. **El último tampoco.** Es la única con el producto a la vista; si se comparte, el producto
   aparece dos bloques antes de que la pieza lo nombre.

Queda `1 · 2 · 2 · … · 2 · 1`.

⚠ **Este reparto no lo verifica nada automáticamente.** Se cuenta a mano, pieza por pieza, y el
total se anota en la matriz.

### 5.3 · El prompt del que HABLA (avatar)

⛔ **Nombra ELEMENTOS, no explica POSICIONES.** Lleva **la persona · EL elemento que la pieza
necesita que se vea · la luz**, y el orden ES la prioridad.

✓ `ugc, iphone shot. mujer de 47 años argentina sentada en el sillón del living, luz pareja de día. no text. no ui. no blur.`

✗ Fuera: «de la cintura para arriba», los tercios, `subject a la izquierda`, `camera at eye level`,
«a la altura de la cabeza». El generador **no compone por instrucción**.

⛔ **Los elementos físicos COMPITEN.** Nombrar un objeto ES pedirlo: si se escribe «agarrado de
otra silla» o «gran ventana», el generador les da lugar importante y lo que sí importaba queda
chico. El ambiente lo trae **el lugar** («en una cabina de audiometría»), y lo secundario que
importe de verdad va como **b-roll**.

⚠ **La luz NO compite.** Describirla es válido mientras sea mínima (`luz de cabina pareja y fría`,
`luz de mañana cálida`). Lo único prohibido es nombrar su **fuente como objeto** («entrando por un
ventanal»). Es objeto vs. cualidad, no cantidad de texto.

⛔ **El torso va hacia cámara.** El motor sostiene el primer frame, así que un cuello torcido queda
torcido los 8 segundos. Nada de «por encima del hombro» ni «girando la cabeza». Si la pieza
necesita que mire un prop, el prop **se nombra al lado** (`sentada junto al audiómetro`); si es
chico, va **en la mano**.

### 5.4 · El prompt de lo que NO habla (b-roll, producto, 3D)

Otra vara: **POSE · MIRADA · ENCUADRE · MANOS**.

- *sentado / parado / apoyado*
- *mirando a cámara* o adónde — y si no hay nadie, **«nadie en cuadro»**
- el encuadre: general · medio · **cerrado** · cercano · macro
- qué hay en las manos

### 5.5 · El tope de 40 palabras

⛔ **Todo prompt de imagen entra en 40 palabras.** Se cuenta lo que se pega en el motor: en la
madre, lo de adentro de los backticks; en una derivada, el texto entero **con su «Sobre «X»:»**.

⚠ **Lo que empuja un prompt arriba del tope casi nunca es lo que se ve.** Son dos cosas:
- **Las GUARDAS** — «rótulos que dicen exactamente X, sin reemplazar ninguna palabra por un
  sinónimo y sin comillas» son 17 palabras. Se **comprimen, nunca se eliminan**: son lo que impide
  que el motor escriba otra cosa.
- **La CONTABILIDAD** — un nombre de imagen de siete palabras se paga en **cada derivada** que
  cuelgue de él. Con nombres de imagen de **una palabra** el presupuesto vuelve solo al contenido.
  Ése es el arreglo estructural; recortar adjetivos no alcanza.

**Orden al escribir:** estilo · lugar · personaje · quién habla · acento de color · los cierres
`no text. no ui. no blur.` — y recién ahí el ambiente, que es lo primero que se cae.

### 5.6 · El TEXTO dentro de una imagen

⛔ **O el texto va escrito ENTERO y en el idioma correcto, o se declara SIN NINGÚN TEXTO NI
RÓTULO.** «Rótulos demasiado chicos para leerse» no funciona: el motor los escribe igual y **en
inglés**.

Cuando la imagen lleva rótulos, van con guarda literal:

```
Los rótulos dicen exactamente esas palabras, SIN comillas angulares, sin reemplazar ninguna
por un sinónimo. Ninguna otra palabra en la imagen. texto solo en español.
```

⚠ **Aun con la guarda el motor reemplaza por sinónimos.** Casos medidos: se pidió `PITIDO` y
escribió `SILBIDO`; se pidió `CIRCULACION` y escribió `CIRCULATION`. Cuando el rótulo importa,
**hay que mirar la imagen generada** — el prompt correcto no alcanza.

⚠ **El motor también escribe las comillas.** Si el prompt pone `«GINKGO»`, la etiqueta sale con las
comillas dibujadas. Por eso la guarda dice «sin comillas».

### 5.7 · El producto

- **El frasco se NOMBRA, no se describe:** «frasco de gotero Mentra» y nada más. Sin *ámbar*, sin
  *etiqueta clara*. Describir la etiqueta es lo que le da al motor material para inventarla. Lo que
  sí se declara es el **estado**: empezado, cerrado, todavía en la caja.
- **En un plano de producto, close-up llenando el cuadro.** El inserto existe para que se VEA el
  producto. Ojo con el orden: si el prompt arranca describiendo la mesa, el `close-up` de la cola
  no alcanza.
- **Con el gotero AFUERA del frasco, el líquido se declara ROSA.** Adentro del ámbar no se ve, pero
  apenas la pipeta sale el color queda a la vista y el motor lo inventa. Con el frasco cerrado no
  aplica.

### 5.8 · Los prompts que dependen del FORMATO

Tres formatos cambian tanto el prompt que tienen archivo propio, y **se leen antes de escribir una
sola imagen de esa pieza**:

| si la pieza es | leer | lo que cambia |
|---|---|---|
| **ANIMADO** | `formatos/animado.md` | render pixar **con personaje**, 1 imagen por bloque, el fondo es un lugar, `slow push-in hacia <el personaje>` al cierre de cada bloque |
| **PIZARRA / FACELESS** | `formatos/pizarra.md` · `formatos/faceless.md` | la mano **señala**, no escribe · el color es argumento · `encuadre fijo.` al cierre del ACCENT |
| **QA-COMENTARIO** | `formatos/qa-comentario.md` | la captura del comentario es una imagen aparte, superpuesta, y se pide con un prompt de formato |

⛔ **Un formato no se promptea de memoria.** Cada uno de esos archivos trae una línea fija que el
bloque tiene que cerrar y que ningún gate reclama si falta.

### 5.9 · Ninguna escena de noche, ninguna en la calle

⛔ **Ningún prompt de escena real se ambienta de noche** — fuera el dormitorio de noche, la cocina
de madrugada, la mesa de luz con velador, «a oscuras». Una escena oscura da imagen sucia, ruidosa y
con la cara mal iluminada, que es lo contrario del UGC que funciona.

⛔ **Y ninguna en la CALLE.** Fuera la vereda, la plaza, el parque, la parada del colectivo, el auto
en movimiento, «caminando por». **Todo pasa PUERTAS ADENTRO** — la casa, el consultorio, el
trabajo. Tres motivos, y los tres se rompen solos:
- **El exterior es un fondo que no se controla.** El motor lo llena de transeúntes, autos y
  **carteles** —y los carteles vienen con texto inventado, en inglés (§5.6)—: entra gente y letras
  que nadie pidió, justo donde el cuadro tenía que tener una cosa sola.
- **Deja de parecer casero.** Un plano en la vereda se lee como rodaje; la casa se lee como que lo
  grabó ella. El UGC vive de eso.
- **Es donde el problema NO se vive.** El pitido se escucha en el silencio de adentro: la calle es
  ruidosa, y ambientar ahí el clip contradice lo que el guión está diciendo.

Si el guión habla de la noche o de la calle, **se cuenta, no se filma**: el avatar habla desde el
después, y el b-roll lo muestra puertas adentro. El texto no cambia una palabra — cambian la luz y
el lugar.

⚠ **El 3D queda EXENTO.** Un render puede vivir en penumbra sin ser una escena nocturna: el
dormitorio en penumbra del animado es un escenario dibujado, no una filmación a oscuras. La
distinción es **escena vs. render**, no «oscuro vs. claro».

### 5.10 · Pizarra y pizarrón → `formatos/pizarra.md` · `formatos/faceless.md`

Dos reglas que se rompen en silencio y por eso viven también acá; **el porqué y el resto del
formato, en su archivo**:

- ⛔ **Ningún prompt de pizarra pone tiza ni marcador en la mano** — va **la mano señalando** el
  dibujo hecho. Con algo con qué escribir, el motor escribe, y lo que escribe es texto inventado en
  inglés encima de un dibujo que estaba bien.
- ⛔ **Todo bloque de pizarra o pizarrón cierra con `encuadre fijo.`**, pegado al final del ACCENT.
  Sin eso el plano deriva y la parte que la voz está nombrando se va de cuadro a mitad del clip.

### 5.11 · La imagen del comentario → `formatos/qa-comentario.md`

Cuando la pieza arranca con un **comentario de Instagram**, la captura es **una imagen aparte,
superpuesta** — no es el a-roll del bloque: el primer frame del clip es la persona que contesta,
porque ella habla en lipsync los 8 segundos.

No se describe la captura ni se pide «un comentario de Instagram»: se parte de una **captura de
referencia** real y el prompt es literalmente éste:

```
Quiero que hagas el mismo formato de comentario pero que diga tal cual esto:
"*comentario*"
```

⚠ **Es la única imagen del sistema que se pide con texto adentro a propósito**, así que arrastra
todo §5.6: entero, en español, y **se mira la imagen generada**.

**Lo demás del formato** —single o dualcast según cuántas veces interviene la otra voz, el
comentario nombrado en la primera oración, cuánto vive la card— está en su archivo.

---

## 6 · EL B-ROLL

### 6.1 · Dónde vive

**Adentro de la pieza, al final de su sección.** Cada clip declara **en qué bloque entra**:

```markdown
**B-ROLL**
**▸ 1a · esquema de los tres factores** — entra en `[LAS TRES A LA VEZ]`
> estilo: **3D DIGITAL**
`Nanobanana Pro:` `3D representación gráfica. plano cerrado. corte del oído interno y tres flechas que convergen en la cóclea. nadie en cuadro. no text. no ui. no blur.`
`Veo 3.1:` `Slow push-in on the cochlea while the three arrows pulse one after the other. Silent b-roll, no dialogue. no text. no ui.`
```

Los tres renglones son obligatorios: **en qué bloque entra** · **el `> estilo:`** (§6.2) · **el par
de prompts** Nanobanana + Veo.

⛔ **La etiqueta a la que apunta tiene que existir.** Es el error más fácil de cometer y el que
nadie ve: se renombra un bloque y el b-roll queda apuntando a un nombre muerto. Al cerrar el doc,
**cruzar la lista de b-roll contra la lista de etiquetas.**

### 6.2 · Los cuatro estilos — la lista es CERRADA

| # | estilo | qué es | cuándo | abre con |
|---|---|---|---|---|
| 1 | **3D DIGITAL REPRESENTATION** | render 3D limpio, legible, tipo esquema | el mecanismo — **se impone** | `3D representación gráfica.` |
| 2 | **PRODUCT (REAL)** | el producto filmado | **cierra toda pieza** | `close-up llenando el cuadro.` |
| 3 | **SELFIE / MIRROR SELFIE** | la persona **filmándose ella**: handheld, mirando a cámara | la toma del producto · **antes y después** · testimonial | `ugc, iphone selfie shot.` |
| 4 | **ACTING** | la persona **filmada por otro**: cámara estable, **sin mirar a cámara** | testimonial — el bloque que tiene **emoción**, no dato | `escena real, cámara estable.` |

⛔ **Cada clip declara el suyo** en el renglón `> estilo:`, arriba de los prompts. No es
decoración: es lo único que distingue un b-roll de mecanismo de una ilustración cualquiera, y sin
ese renglón el clip se escribe con la vara equivocada.

⛔ **El 3 y el 4 son OPUESTOS y no se mezclan dentro de una pieza.** Es la distinción que ordena
los dos: **quién sostiene la cámara**.

| | **3 · SELFIE** | **4 · ACTING** |
|---|---|---|
| la cámara | **en la mano de ella** — handheld, brazo estirado, temblor mínimo | **estable** — apoyada, trípode; el movimiento es suave y motivado |
| la mirada | **a cámara** | **nunca a cámara** — mira lo que hace, o fuera de cuadro |
| quién filma | ella, para ella | alguien más; ella no sabe que la miran |
| qué hace | **muestra** — el producto, cómo lo toma, cómo está hoy | **vive** — la escena que el bloque siente |
| para qué | prueba: *pasó de verdad y lo grabó* | emoción: *así se siente lo que está contando* |

**Cómo se combinan:** PRODUCT es transversal y **cierra toda pieza** · todo lo que explique
mecanismo va en 1, sin excepción · el 3 y el 4 son los dos que muestran gente, y siempre **la
persona de esa pieza**. Lo que no puede pasar es que **la misma pieza mezcle los dos registros de
cámara**: un handheld a cámara y un plano estable observándola, uno detrás del otro, se leen como
dos videos distintos pegados.

⛔ **LOS DOS VAN EN OTRA HABITACIÓN Y CON OTRA ROPA — es OTRO MOMENTO.** Vale igual para el 3 y
para el 4, y **las dos cosas juntas**: no alcanza con cambiar de cuarto, porque la misma ropa lo
devuelve al mismo rato. **Otra habitación es otro INTERIOR** —el baño, el dormitorio, el comedor—:
**nunca la calle** (§5.9), que es la salida fácil cuando se acabaron los ambientes.

Si el insert comparte lugar, luz, encuadre y ropa con el a-roll, se lee como **un plano más de la
misma escena** —y ahí el que mira compara los dos cuadros: la cara no sale exactamente igual entre
dos generaciones y el salto queda a la vista. Con el momento cambiado **no hay contra qué
comparar**, y encima el insert dice lo que la pieza está diciendo: que esto pasó **otro día**.

> Habla en la cocina con una remera → se lo toma en el baño con otra (3) · cuenta desde el después
> y el clip del dolor es ella en la pieza, con otra ropa, otra mañana (4).

#### Lo que vale para los cuatro

1. **El par de prompts, siempre.** `Nanobanana Pro:` es el primer frame; `Veo 3.1:` es lo que se
   mueve durante los segundos que dura el insert.
2. **Nanobanana cierra en `no text. no ui. no blur.`** · **Veo cierra en `Silent b-roll, no
   dialogue. no text. no ui.`** El b-roll es **MUDO**: la voz es el a-roll, así que la línea de Veo
   no lleva diálogo ni voz en off nunca.
3. ⛔ **La línea de Veo lleva SIEMPRE movimiento**, y **el estilo dice de qué tipo**: `slow
   push-in` / `slow orbit` / `slow travelling` con la cámara quieta en el 1, el 2 y el 4 —
   **handheld** en el 3, que es el único donde el temblor es la firma. Un plano fijo con algo
   quieto adentro no es un insert: es una foto pegada, y en la pieza se lee como que el video se
   colgó.
4. ⛔ **En el 3 y en el 4, la persona NO HABLA.** El b-roll es mudo: si el motor le mueve la boca,
   el insert se lee como un a-roll al que le sacaron el sonido. Se declara en la línea de Veo
   (`she does not speak`).
4. **Un micro-evento único con remate**, no un estado. `los glóbulos avanzan lento por el tramo
   angosto` es un evento; `un capilar del oído` es un vibe. El insert dura menos de 2 s: si no pasa
   una cosa, no pasa nada.
5. **UN solo elemento clave por cuadro.** Dos cosas igual de importantes dejan que el motor
   elija, y elige distinto cada vez.
6. **El fondo no se declara** (§6.3) y **el texto tampoco** (§5.6): si hay que rotular, se quema en
   edición.

---

#### ESTILO 1 · 3D DIGITAL REPRESENTATION

> **Qué es.** Un render 3D limpio y legible, tipo esquema: la cosa de la que habla el guión —la
> cóclea, el capilar, el nervio, la vía— dibujada para que se entienda, no para que impresione.

**Cuándo.** **No se elige: se impone.** Va en **todo bloque de mecanismo** y en **toda pieza de
autoridad**, sin excepción. Un mecanismo filmado como escena real no explica nada —se ve un objeto
sobre una mesa— y a un profesional explicando se le corta el registro si el inserto es la cocina de
alguien.

⛔ **El prompt abre literal con `3D representación gráfica.`** Es la nomenclatura que define el tipo
de imagen; **no se reemplaza** por «ilustración 3D médica», «render anatómico» ni ninguna otra
fórmula que suene mejor. Cambiar el opener cambia el estilo del clip.

**La fórmula:**

```
3D representación gráfica. <tamaño de plano>. <UNA cosa> <lo que le pasa>. nadie en cuadro.
no text. no ui. no blur.
```

**Ejemplo:**

```markdown
**▸ 3b · el capilar del oído** — entra en `[POR QUÉ DEJA DE MANDAR]`
> estilo: **3D DIGITAL**
`Nanobanana Pro:` `3D representación gráfica. plano cerrado. corte de un capilar del oído interno con glóbulos rojos avanzando lento por un tramo angosto. nadie en cuadro. no text. no ui. no blur.`
`Veo 3.1:` `Slow travelling along the narrow section as the red cells slow down. Silent b-roll, no dialogue. no text. no ui.`
```

**Las trampas:**
- ⚠ **Anatomía sin `3D representación gráfica.` = rojo.** Cóclea, oído interno, capilares, nervio
  auditivo o microcirculación descritos en cualquier otro registro se marcan. Las dos excepciones:
  la **lámina colgada en la pared** de una escena real (ahí la anatomía es escenografía) y lo que
  el avatar **dice** en un bloque de diálogo.
- ⚠ **Nada de dorado, penumbra ni partículas** — eso es el GOLDEN, y está afuera (§6.2.bis).
- ⚠ **Nada de rótulos.** Es el estilo donde más tienta poner «CÓCLEA» al lado del dibujo, y es
  donde el motor más escribe en inglés y con sinónimos.

---

#### ESTILO 2 · PRODUCT (REAL)

> **Qué es.** El frasco filmado de verdad, solo, llenando el cuadro. Es el único estilo que
> aparece en **todas** las piezas.

**Cuándo.** **Cierra toda pieza**, en el último bloque. Y entra antes cuando el guión **da el
producto por obvio y no lo cuenta** —«me llegó este gotero…»—: ahí el close-up pone la IDENTIDAD y
el *para qué* queda en tensión (§6.4).

**La fórmula:**

```
close-up llenando el cuadro. un frasco de gotero Mentra <estado> sobre <superficie>,
<luz>. nadie en cuadro. no text. no ui. no blur.
```

- **El frasco se NOMBRA, no se describe:** «frasco de gotero Mentra» y nada más (§5.7). Sin
  *ámbar*, sin *etiqueta clara*. Lo que sí se declara es el **estado**: cerrado · empezado ·
  todavía en la caja.
- **La superficie sí va; el fondo no** (§6.3). «Sobre una mesada de madera» dice dónde está
  apoyado; «sobre fondo claro» le regala el plano de atrás al motor.
- ⚠ **El orden importa:** si el prompt arranca describiendo la mesa, el `close-up` de la cola no
  alcanza y el frasco sale chico.
- ⚠ **Con la pipeta AFUERA del frasco, el líquido se declara ROSA** — apenas sale, el color queda a
  la vista y el motor lo inventa. Con el frasco cerrado no aplica.

**Ejemplo:**

```markdown
**▸ 3c · el frasco** — entra en `[CIERRE · OFERTA]`
> estilo: **PRODUCT** · close-up llenando el cuadro
`Nanobanana Pro:` `close-up llenando el cuadro. un frasco de gotero Mentra cerrado sobre una mesada de madera, luz de día pareja. nadie en cuadro. no text. no ui. no blur.`
`Veo 3.1:` `Slow push-in on the bottle as the daylight shifts across the glass. Silent b-roll, no dialogue. no text. no ui.`
```

⚠ **La etiqueta es el defecto crónico de este estilo.** El motor la inventa —salieron «ENFOGEE»,
«DA/BOLE EAOKOZOI», «LABS» deformado— y **el prompt correcto no lo evita**: hay que **mirar la
etiqueta en el clip generado**, con zoom, y descartar el que salió mal. Se generan varios y se
elige por frame.

---

#### ESTILO 3 · SELFIE / MIRROR SELFIE

> **Qué es.** La persona **de esa misma pieza** filmándose ella: **handheld**, brazo estirado o
> frente al espejo, encuadre imperfecto, temblor mínimo, **mirando a cámara**. Como si el video lo
> hubiera grabado ella para tenerlo o para mandárselo a alguien.

**Cuándo.** Tres usos, y los tres se apoyan en lo mismo —que **se nota que lo grabó ella**:
- **la toma del producto**, en el bloque donde la pieza la nombra;
- ⭐ **el ANTES y el DESPUÉS**: dos clips del mismo tipo de encuadre, con **otra ropa y otro
  lugar** en cada uno. El formato entero vive de que se lean como dos días distintos;
- **el testimonial**, cuando el bloque necesita mostrar **cómo está hoy**, no explicarlo.

**Nunca un actor genérico ni un par de manos sueltas:** si la cara que habló durante 40 segundos no
es la que aparece, el insert deja de ser prueba y pasa a ser stock.

⛔ **Otra habitación y otra ropa**, como todo b-roll con gente (§6.2). Acá pesa doble: en un **antes
y después** el cambio de momento **es** el formato — dos clips que comparten ropa y lugar no son dos
días, son dos tomas.

⛔ **Mira a cámara, y NO habla.** La mirada al lente es la firma del formato —es lo que dice *me
estoy filmando yo*—, pero el b-roll es mudo: la boca queda quieta. Se declara en la línea de Veo.

⛔ **La toma correcta del gotero, que se declara entera en los dos prompts:**

```
cabeza derecha · boca apenas entreabierta · el gotero ENTRA y descarga debajo de la lengua ·
CERO gotas cayendo · gesto rápido
```

Nunca la lengua afuera, nunca la cabeza hacia atrás. Y **el líquido de la pipeta va declarado
ROSA** —en el de imagen **y** en el de video—, porque la pipeta está afuera del frasco.

**Ejemplo:**

```markdown
**▸ 6a · ella toma el gotero** — entra en `[LO QUE HAGO AHORA]`
> estilo: **SELFIE**
`Nanobanana Pro:` `ugc, iphone selfie shot. la misma mujer de 47, ahora en el baño, con otra ropa, mirando a cámara, cabeza derecha, boca apenas entreabierta, el gotero Mentra bajo la lengua, líquido ROSA. no text. no ui. no blur.`
`Veo 3.1:` `Handheld selfie, slight shake, she looks into the lens and places the dropper under her tongue in one quick motion. No drops falling. She does not speak. Silent b-roll, no dialogue. no text. no ui.`
```

> El a-roll de esa pieza es la cocina (§3): por eso la toma va **en el baño y con otra ropa**. Y el
> prompt dice **`la misma mujer de 47`** —no la describe de nuevo—: describirla otra vez es pedirle
> al motor que la reinvente.

**Las trampas:**
- ⛔ **El motor ignora el prompt de la toma.** Medido: **tres tandas seguidas** salieron con la
  lengua afuera y la cabeza atrás teniendo el prompt escrito literal. **No se arregla escribiendo
  mejor** — se genera de a varias y se elige por frame.
- ⛔ **Acá la cara se ve de frente, y es el único estilo donde no se puede esquivar** — mira a
  cámara por definición. Es donde más se nota si el motor la cambió: **se compara contra el a-roll
  antes de dar el clip por bueno**.
- ⚠ **El handheld se pide, no se supone.** Sin `handheld` y `slight shake` en la línea de Veo el
  motor entrega un plano limpio y estable, y el clip deja de parecer grabado por ella.
- ⚠ **De día y puertas adentro** (§5.9). Un selfie a oscuras es exactamente la imagen sucia que la
  regla evita, y uno en la vereda deja de parecer grabado en su casa.

---

#### ESTILO 4 · ACTING

> **Qué es.** La persona **de esa misma pieza** filmada **por otro**: cámara estable, movimiento
> suave, **sin mirar a cámara**. Ella no sabe que la miran — está viviendo la escena, no
> mostrándola.

**Cuándo.** El **testimonial**, en el bloque que tiene **emoción y no dato**: el dolor, la
consecuencia vivida, lo que el problema le hacía hacer. Es el estilo que pone en pantalla **lo que
el guión hace sentir**, no lo que dice.

⛔ **El b-roll tiene que transmitir la emoción del bloque, no ilustrar sus palabras.** Si el bloque
dice *«dejé de ir a las cenas»*, el clip no es una cena: es ella **quedándose** — la silla que no
usa, el abrigo que vuelve a colgar. La prueba es tapar el audio: si el clip solo, mudo, no
transmite nada, es ambiente y hay que rehacerlo.

⛔ **NO handheld y NO mira a cámara.** Son las dos marcas que lo separan del estilo 3, y las dos se
declaran en el prompt: la cámara va apoyada —el movimiento existe, pero es suave y motivado— y la
mirada va **a lo que hace o fuera de cuadro**. Un acting con temblor de mano se lee como selfie mal
hecho; un acting mirando al lente rompe la ilusión de que alguien la está observando.

⛔ **Otra habitación y otra ropa**, igual que el selfie (§6.2). Acá el motivo se suma al de siempre:
el acting casi siempre muestra **el ANTES** —el a-roll es el después, la persona cuenta desde el
otro lado—, así que compartir ropa y lugar con el plano que habla borra justo la distancia
temporal que el bloque necesita.

**El registro es SOBRIO: el tono es del VIDEO, no de la persona.** Nadie sobreactúa, nadie llora a
cámara, nadie se agarra la cabeza. Luz natural, plano cerrado, un solo gesto contenido — la emoción
la pone el montaje contra la voz, no la actuación.

**Ejemplo:**

```markdown
**▸ 2a · la mañana que no arranca** — entra en `[LO QUE ME SACÓ]`
> estilo: **ACTING**
`Nanobanana Pro:` `escena real, cámara estable. plano cerrado de la nariz para abajo. la misma mujer de 47, con otra ropa, sentada en la cama de día, la mano apretando la oreja, los hombros caídos. no text. no ui. no blur.`
`Veo 3.1:` `Slow push-in on her hand as her shoulders drop and she goes still. Camera on a tripod, no handheld, she never looks at the lens. She does not speak. Silent b-roll, no dialogue. no text. no ui.`
```

**Las trampas:**
- ⛔ **Se confunde con la ESCENA REAL DE AMBIENTE, que sigue prohibida** (§6.2.bis). La diferencia
  es que acá **hay una persona haciendo algo con una emoción**. Si en el cuadro no hay nadie —la
  mesada, el placard, la calle por la ventana—, no es acting: es ambiente, y sale.
- ⚠ **La continuidad de cara se esquiva con el encuadre**, y acá sí se puede porque no mira a
  cámara: de la nariz para abajo, de perfil, de espaldas, detalle de manos. **No hay continuidad
  que sostener** —la ropa y el lugar cambian a propósito—, así que la identidad la sostienen el
  encuadre y que el prompt la nombre **«la misma mujer de 47»**, sin volver a describirla.
- ⚠ **De día y puertas adentro, siempre** (§5.9). El bloque emocional tira a la noche y a la calle
  por reflejo —la madrugada, el velador, «caminando solo»— y es justo lo que no se filma: **eso se
  cuenta**, y el clip va con luz de mañana y adentro.
- ⚠ **Un micro-evento con remate**, igual que los otros tres: los hombros que caen y **se quedan
  quietos**. Un plano de alguien triste sin que pase nada es un vibe, no un insert.

---

### 6.2.bis · Los estilos que NO entran, y por qué

Están acá porque **son los que se escriben solos**: nadie los elige, aparecen. Reconocerlos por
nombre es lo que permite sacarlos antes de generar.

| estilo | qué es | por qué sale |
|---|---|---|
| **3D CINEMATIC GOLDEN** | el 3D de galería: **penumbra + dorado incandescente + partículas**, profundidad de campo, atmósfera médica premium | **se lee como publicidad** y rompe la cadena con el a-roll. El mecanismo va en representación gráfica **aunque el bloque tenga que emocionar** — para eso está el ACTING, que emociona con una persona y no con un render |
| **ESCENA REAL DE AMBIENTE** | la mesada, el depósito, la calle por la ventana, el ventilador en el placard — **un lugar sin nadie adentro** | **el reflejo número uno**: el guión nombra un lugar y uno lo filma. Un objeto quieto no argumenta nada, y pegado a una cara que habla se lee como relleno |
| **ACTOR GENÉRICO / MANOS SUELTAS** | alguien que no es la persona de la pieza usando el producto | deja de ser prueba y pasa a ser stock — el 3 y el 4 son **siempre** el avatar de esa pieza |

⚠ **El SELFIE y el ACTING salieron de esta lista** (2026-08-24): dejaron de estar prohibidos y
pasaron a ser los estilos 3 y 4. Lo que se prohibía en ellos era la escena de ambiente sin persona,
no la persona.

⚠ **Lo que sigue afuera es el LENGUAJE DE CINE, no la escena real.** Los dos estilos con gente
entran crudos —el selfie por handheld y el acting por sobrio y observacional—; lo que no entra es
el render de galería. Por eso el dorado salió y estos dos no.

⚠ **Esto vale para una pieza CON CARA.** Una pieza que es **VO sobre b-roll mudo de punta a punta**
—sin a-roll, sin cara— juega otro campeonato: ahí el b-roll no tiene que sobrevivir al corte contra
una persona real y el catálogo de estilos es otro. **No es lo que este manual arma.** Si el guión
que llega es de ese tipo, se reporta antes de promptear.

### 6.3 · El fondo NO se declara

⛔ **Ningún prompt de b-roll nombra el fondo.** Fuera `sobre fondo claro`, `fondo liso`, `fondo
oscuro`, `fondo blanco`.

El b-roll es un plano cerrado sobre una sola cosa. Nombrar el fondo es **pedirlo**, igual que
cualquier otro elemento físico: el motor le da lugar y le inventa contenido, y lo que tenía que
llenar el cuadro —la cóclea, el capilar, el frasco— queda chico. Sin fondo declarado, el motor
resuelve el vacío solo y el objeto queda al frente, que es lo único que el clip necesita.

✓ `3D representación gráfica. plano cerrado. un capilar del oído interno con glóbulos rojos avanzando por un tramo angosto. nadie en cuadro. no text. no ui. no blur.`
✗ `… un capilar del oído interno **sobre fondo claro**, con glóbulos rojos …`

⚠ **Una superficie no es un fondo.** «Un frasco sobre una mesada de madera» declara dónde está
apoyado el producto, y eso sí va. Lo que sale es el plano de atrás.

⚠ En una **derivada**, la fórmula de encadenado tampoco dice «mismo fondo»: alcanza con `mismo
corte, misma luz, nada se redibuja`.

### 6.4 · Cuándo entra

Entra **cuando la voz nombra algo VISIBLE**, y el corte va **0,3-0,4 s antes de la palabra**.
⚠ **El gatillo inverso, que es el que se olvida:** cuando una oración **da algo por obvio y no lo
cuenta**. En «me llegó este gotero…» no se dice ni qué frasco es ni para qué sirve: ahí va el
close-up del producto —la IDENTIDAD— y el *para qué* queda en tensión para el resto del video.

**Y el último b-roll de toda pieza es el producto.**

### 6.5 · Cuánto

- **A-roll con inserts:** 5-7 por minuto es el objetivo. Más es una decisión, no un accidente.
- **Formato pizarra/pizarrón:** **sin b-roll**. El dispositivo es que el dibujo se construye, y
  cada corte afuera se lleva el estado que la pieza está mostrando. La única excepción es el
  bloque donde la voz nombra algo que **no está en el pizarrón**.
- **Dos piezas de la misma tanda no comparten un mismo clip.** Un inserto compartido las hace ver
  como una sola pieza, y esa fatiga no aparece en ningún reporte.

---

## 7 · EL RENGLÓN `CONTEXTO VISUAL`

Es el renglón que dice **qué se ve en cuadro** en esa pieza, y existe porque el cuadro comunica
tanto como el audio. Un escenario elegido bien dice de qué se trata **sin una palabra y durante
toda la pieza**, no tres segundos.

⭐ **Ejemplo medido:** una fonoaudióloga sentada frente al audiómetro, con los auriculares de
audiometría en la mesa, guardapolvo y lámina anatómica detrás, dice *oído · consulta · autoridad*
sin audio y sin un solo cartel. Sale del prompt del avatar y no cuesta un paso de edición.

Por eso el renglón se escribe siempre, y dice dos cosas:

```
CONTEXTO VISUAL: consultorio con lámina anatómica del oído detrás y maqueta sobre el escritorio.
CONTEXTO VISUAL: cocina limpia, sin producto en cuadro. El cuadro no argumenta.
```

⚠ **La segunda forma también es información.** Declarar que el cuadro NO comunica nada es lo que
le avisa al editor que esa pieza probablemente necesite un cartel.

---

## 8 · LA MATRIZ DE VARIEDAD

Se escribe **después** de las piezas y sirve para probar que no se repiten.

```markdown
| # | base | dinámica | escena | prop |
|---|---|---|---|---|
| 1 | talking-head | pausa + sonido | living | — |
| 5 | animado | personificación | cama · almohada + oreja dormida | — |
| 7 | talking-head | pizarra | pizarra | — |
| 10 | dualcast | pregunta-respuesta | living | dos sillas |

**Bases distintas: 4** — mínimo 3 ✓
**No-talking-head: 3 de 10** — mínimo 1 cada 4 ✓
**Dinámicas:** ninguna repetida ✓
```

**Lo que corta:**
- **Una dinámica por pieza, ninguna repetida.**
- **Mínimo 3 bases distintas.**
- **≥1 pieza sin cara cada 4.**
- **Cada pieza difiere de cada otra en ≥2 de 4 ejes** (base · dinámica · escena · prop).

⚠ **Testimonial, unboxing y autoridad NO son bases** — son condimentos sobre talking-head. Las
bases que se olvidan son **vox-pop** y **animado**.

⚠ **La repetición de talking-head no importa** por sí sola: importa que las piezas se vean
distintas.

Debajo de la matriz va el **conteo de imágenes y de b-roll**, y el **reparto pieza por pieza**:

```markdown
**Imágenes de A-ROLL: 20** — 9 madres de avatar · 1 madre 3D · 10 derivadas
**Clips de B-ROLL: 25**

| # | formato | reparto | ¿el primer bloque tiene imagen propia? |
|---|---|---|---|
| 1, 2, 3, 4, 6, 8, 10 | talking-head / dualcast | **1 imagen** para toda la pieza | n/a |
| 5 | animado | **1 por bloque** (7) | sí ✓ |
| 7 | pizarra | **2 · 2 · 2 · 2 · 1** | no — declarado en §E |
```

⚠ Ese total **se desactualiza solo** cada vez que se toca el reparto de una pieza. Al cambiar
cualquier pieza, **recontar acá**.

---

## 9 · LA CHECKLIST

Se escribe al final, con marca real. Cuatro estados: `[x]` verificado · `[ ]` pendiente ·
`[~]` parcial · `[—]` no aplica (con el motivo).

```markdown
- [x] Los N bloques con `Corte.`, `Expresiones:` y `ACCENT:` — listos para pegar
- [x] `Corte.` una sola vez por bloque
- [x] El primer y el último bloque de cada pieza, con relleno
- [x] Ninguno se pasa de 112 fonemas · dispersión de cuerpo ≤ 20 % en todas las piezas
- [x] Cada pieza con su cantidad de bloques y su duración estimada (bloques × 6,5 s) — §4.6
- [x] Ninguna etiqueta repetida dentro de una pieza
- [x] Ningún b-roll apunta a una etiqueta que no existe
- [x] Todos los prompts en 40 palabras o menos
- [x] Todos los prompts de escena real, **de día y puertas adentro** — ninguno en la calle
- [x] B-roll dentro de los 4 estilos · ningún GOLDEN · el último de cada pieza es producto
- [x] Ninguna pieza mezcla SELFIE con ACTING · en los dos, la persona **no habla**
- [x] Cada clip de b-roll declara su `> estilo:` · todo mecanismo abre en `3D representación gráfica.`
- [x] Toda línea de Veo con movimiento de cámara y cerrada en `Silent b-roll, no dialogue.`
- [x] Todo prompt con la pipeta afuera declara el líquido **ROSA**, en imagen y en video
- [x] Todo SELFIE y todo ACTING van en **otra habitación y con otra ropa** que el a-roll de su pieza
- [x] Todo ACTING va con **cámara estable** y **sin mirar a cámara**, y transmite la emoción del bloque
- [x] Todo prompt con rótulo lleva la guarda literal
- [x] Se leyó el archivo de `formatos/` de cada formato de la tanda, antes de promptear
- [x] Los **8 ejes de coherencia** pasados pieza por pieza (`coherencia.md`), antes de promptear
- [x] Todo prop que el guión nombra está en una imagen o en la lista de b-roll de su pieza
- [x] Todo deíctico («este frasco», «esta línea») tiene su cosa en cuadro en ese bloque
- [x] Cada pieza cierra sus bloques con la línea fija de su formato (`encuadre fijo.` · `slow push-in hacia …`)
- [x] En un QA-comentario, la imagen del comentario va con el prompt de formato de §5.11
- [x] Cada dualcast con el rótulo de persona y el `NO-TALKING`
- [x] Cada bloque de pizarra o pizarrón cierra con `encuadre fijo.`
- [~] Reparto de imágenes: la pieza 7 comparte el primer bloque, a propósito (§E)
- [ ] Bloques de cuerpo bajo 105 — amarillo, no rojo. Listados en §E
```

⛔ **Un ítem tildado que es falso es peor que uno sin tildar.** Si no se verificó, va `[ ]`.

---

## 10 · EL ORDEN DE TRABAJO

1. **Leer el guión entero** y confirmar que está partido en bloques. Si no, partirlo por clip.
   **Contar cuántos bloques tiene cada pieza y anotar su duración** (§4.6): la familia **corta** son
   6-7 bloques (39-46 s) y la **larga** son 10 (65 s) — no hay molde en el medio.
2. **Medir los fonemas** de todos los bloques. Los que se pasen de 112 o rompan la dispersión se
   anotan para reportar — **no se reescriben**.
3. **Armar la matriz de variedad** en borrador. Ahí se ve si dos piezas van a salir iguales antes
   de gastar prompts.
3.bis **Leer el archivo de `formatos/` de cada formato que la tanda usa.** Si son seis formatos, son
   seis archivos — y se leen ahora, no cuando el prompt ya está escrito.
4. **Decidir el reparto de imágenes** de cada pieza (cuántas, y qué bloques cubre cada una).
4.bis ⛔ **Pasar los OCHO EJES DE COHERENCIA — `coherencia.md`.** Que lo que el guión **dice** se
   corresponda con lo que la imagen va a **mostrar**: quién habla · quién pregunta · el género · el
   antecedente · quién más hay · el momento y el estado del producto · los deícticos · los props
   dichos que todavía no están en ninguna imagen. **Va acá y no después**: con los clips generados
   el guión está congelado, y corregirlo cuesta la tanda.
5. **Escribir los prompts de imagen**: madre primero, derivadas después, encadenadas.
6. **Escribir los bloques** con las tres líneas fijas.
7. **Agregar el relleno** al primero y al último de cada pieza.
8. **Escribir el b-roll**, dentro de cada pieza, verificando que cada etiqueta exista.
9. **Cerrar** la matriz, la medición por pieza y la checklist con los números finales.
10. **Escribir §E — lo que queda abierto.**

⚠ **Una vez entregados los prompts, el guión se CONGELA.** Cambiar una línea mientras el motor
genera invalida los clips ya hechos.

---

## 11 · LOS ERRORES QUE MÁS SE REPITEN

| Error | Cómo se ve | Cómo se evita |
|---|---|---|
| **Bloque de 130 fonemas** | el clip sale acelerado y suena a otra persona | medir antes de promptear |
| **Dispersión >20 %** | dos bloques de la misma pieza suenan distinto | mirar mín y máx del cuerpo |
| **Primer bloque sin relleno** | el clip sale arrastrado | relleno hasta ~105 |
| **`Corte.` dos veces** | el recorte engancha en la equivocada | una sola vez, siempre |
| **`VO:` en un dualcast** | el motor no sabe a quién ponerle la voz | rótulo que describe a la persona |
| **Dualcast por una sola intervención** | todo el costo del formato para un clip, y una voz que no vuelve | contar las veces, no las personas (§5.11) |
| **Falta el `NO-TALKING`** | la persona en cuadro mueve la boca mientras habla otro | va al final del ACCENT |
| **Una imagen para 4 bloques** | el dibujo dice una cosa y la voz otra | tope de 2 bloques por imagen |
| **B-roll a una etiqueta muerta** | el clip generado no entra en ningún lado | cruzar las dos listas al cerrar |
| **Un lugar sin nadie adentro como b-roll** | un objeto quieto no argumenta; pegado a una cara se lee como relleno | los 4 estilos, lista cerrada (§6.2.bis) |
| **3D cinematográfico dorado** | se lee como publicidad y corta la cadena con el a-roll | `3D representación gráfica.` siempre |
| **Clip sin `> estilo:` declarado** | se escribe con la vara equivocada y nadie lo nota | el renglón va arriba de los prompts (§6.2) |
| **Veo con cámara fija** | el insert se lee como una foto pegada | movimiento de cámara siempre |
| **Insert que muestra un estado, no un evento** | dura 2 s y no pasa nada | micro-evento único con remate |
| **Manos genéricas tomando el gotero** | deja de ser prueba y pasa a ser stock | el avatar **de esa pieza** (§6.2 · estilo 3) |
| **Gotero con la lengua afuera** | tres tandas seguidas, con el prompt bien escrito | generar de a varias y **elegir por frame** |
| **Selfie o acting con el mismo lugar y la misma ropa que el a-roll** | se lee como un plano más de la misma escena y delata el salto de cara | otra habitación **y otra ropa** — es otro momento (§6.2) |
| **Selfie sin `handheld` en la línea de Veo** | sale un plano limpio y deja de parecer grabado por ella | el temblor se pide (§6.2 · estilo 3) |
| **Acting mirando a cámara, o en handheld** | se lee como un selfie mal hecho | cámara estable, mirada fuera (§6.2 · estilo 4) |
| **Acting que ilustra las palabras** | el clip mudo no transmite nada | la emoción del bloque, no su literal (§6.2 · estilo 4) |
| **Selfie y acting en la misma pieza** | dos registros de cámara seguidos = dos videos pegados | uno de los dos por pieza |
| **La boca en movimiento en un b-roll con gente** | se lee como un a-roll sin sonido | `she does not speak` en la línea de Veo |
| **Pipeta afuera sin declarar el líquido** | el motor le inventa el color | ROSA, en los dos prompts |
| **Fondo declarado en un b-roll** | el objeto queda chico y el motor llena el plano de atrás | el fondo no se nombra (§6.3) |
| **Rótulo con sinónimo** | se pidió PITIDO y dice SILBIDO | guarda literal + **mirar la imagen** |
| **Comentario de IG descrito con palabras** | sale una captura falsa que no engaña a nadie | captura de referencia + el prompt de §5.11 |
| **Prompt de avatar con posiciones** | el generador ignora la composición | elementos, no posiciones |
| **Un objeto nombrado de más** | se come el protagonismo de lo que importaba | el ambiente lo trae el lugar |
| **Prompt de 60 palabras** | el motor ignora la cola | nombres de imagen de una palabra |
| **Escena de noche** | imagen sucia y cara mal iluminada | lo nocturno se cuenta, no se filma |
| **Escena en la calle** | el motor mete gente, autos y carteles con texto inventado | todo puertas adentro (§5.9) |
| **Tiza o marcador en la mano** | el motor escribe texto inventado sobre el dibujo | la mano **señala**, no escribe (§5.10) |
| **Pizarra sin `encuadre fijo.`** | el plano deriva y el dibujo se va de cuadro | la línea al final del ACCENT (§5.10) |
| **Checklist tildada de mentira** | se descubre con los clips generados | `[ ]` si no se verificó |

---

## 12 · UNA PIEZA COMPLETA, DE EJEMPLO

```markdown
### 3 · TALKING-HEAD · AUTORIDAD · «el sonido que inventa el cerebro»
**Neuróloga 51, consultorio claro de día**
CONTEXTO VISUAL: consultorio con lámina anatómica del oído detrás y maqueta del oído sobre el
escritorio.

**Imágenes: 1** (talking-head)

**▸ Imagen «Neuróloga» (madre)**
`Nanobanana Pro:` `ugc, iphone shot. mujer de 51 años argentina con guardapolvo, sentada al escritorio de un consultorio junto a una maqueta del oído, lámina anatómica detrás, luz pareja de día. no text. no ui. no blur.`

▸ a-roll: **Neuróloga**
**[LO CREA TU CEREBRO]** `[UGC, FEMALE, 51, ARGENTINIAN.] Audioline: "Ese pitido que tenés no está fuera. Lo está creando tu cerebro. Corte. Y te lo voy a contar despacio, porque conviene entenderlo bien de una vez."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
> 30 vocales · **64 fonemas**  ·  audioline **104** (con relleno)

▸ a-roll: **Neuróloga**
**[EL TRAMO QUE DEJÓ DE MANDAR]** `[UGC, FEMALE, 51, ARGENTINIAN.] Audioline: "Tu oído le manda señales al cerebro todo el día. Cuando una parte deja de mandar bien, el cerebro no se queda callado. La inventa. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
> 50 vocales · **106 fonemas**

▸ a-roll: **Neuróloga**
**[POR ESO SOLO VOS]** `[UGC, FEMALE, 51, ARGENTINIAN.] Audioline: "Por eso lo escuchás solo vos y nadie más. No hay nada prendido, ni la pava, ni un silbido del viento. Es una reacción del oído. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
> 51 vocales · **108 fonemas**

▸ a-roll: **Neuróloga**
**[POR QUÉ DEJA DE MANDAR]** `[UGC, FEMALE, 51, ARGENTINIAN.] Audioline: "¿Y por qué no manda señal? Porque a esa zona del oído le llega menos sangre de la que necesita. Los canales que la alimentan son finitos. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
> 50 vocales · **105 fonemas**

▸ a-roll: **Neuróloga**
**[LO QUE INDICO]** `[UGC, FEMALE, 51, ARGENTINIAN.] Audioline: "Lo que indico es devolverle a esa zona lo que necesita: un gotero con Ginkgo biloba y seis activos más, que ayudan a reducir el pitido. Corte."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
> 51 vocales · **110 fonemas**

▸ a-roll: **Neuróloga**
**[CIERRE · OFERTA]** `[UGC, FEMALE, 51, ARGENTINIAN.] Audioline: "Si entendiste de dónde sale, ya sabés por dónde agarrarlo. Link acá abajo, sesenta días de garantía. Corte. Fijate con tranquilidad cuando tengas un rato."
Expresiones: tono tranquilo, gesticula activamente con una mano.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
> 32 vocales · **68 fonemas**  ·  audioline **107** (con relleno)

**Medición:** cuerpo **105-110 fonemas** · dispersión **4,8 %** ✓ (tope 20 %) · **6 bloques ≈ 39 s** (familia corta)

**B-ROLL**
**▸ 3a · el cable cortado** — entra en `[EL TRAMO QUE DEJÓ DE MANDAR]`
> estilo: **3D DIGITAL**
`Nanobanana Pro:` `3D representación gráfica. plano cerrado. un oído interno a la izquierda y una silueta de cerebro a la derecha, unidos por un cable de luz cortado a mitad de camino. nadie en cuadro. no text. no ui. no blur.`
`Veo 3.1:` `Slow push-in on the cut section of the cable while the brain pulses on its own. Silent b-roll, no dialogue. no text. no ui.`

**▸ 3b · el capilar del oído** — entra en `[POR QUÉ DEJA DE MANDAR]`
> estilo: **3D DIGITAL**
`Nanobanana Pro:` `3D representación gráfica. plano cerrado. corte de un capilar del oído interno con glóbulos rojos avanzando lento por un tramo angosto. nadie en cuadro. no text. no ui. no blur.`
`Veo 3.1:` `Slow travelling along the narrow section as the red cells slow down. Silent b-roll, no dialogue. no text. no ui.`

**▸ 3c · el frasco** — entra en `[CIERRE · OFERTA]`
> estilo: **PRODUCT** · close-up llenando el cuadro
`Nanobanana Pro:` `close-up llenando el cuadro. un frasco de gotero Mentra cerrado sobre una mesada de madera, luz de día pareja. nadie en cuadro. no text. no ui. no blur.`
`Veo 3.1:` `Slow push-in on the bottle as the daylight shifts across the glass. Silent b-roll, no dialogue. no text. no ui.`
```

**Por qué esta sección está bien armada, punto por punto:**

- El `CONTEXTO VISUAL` declara que el cuadro comunica — la lámina y la maqueta duran toda la pieza,
  no tres segundos.
- **Una sola imagen**, que es lo que corresponde a un talking-head, y el prompt nombra elementos
  (guardapolvo, maqueta, lámina) sin explicar ninguna posición.
- Los seis bloques tienen las **tres líneas fijas** y `Corte.` una sola vez.
- El primero va **64 fonemas** y el último **68** (rango 44-70), y **los dos llevan relleno** hasta
  ~105.
- El cuerpo va **105-110**, dispersión **4,8 %**, muy por debajo del tope.
- **Ninguna etiqueta se repite** y las tres que usa el b-roll existen.
- Los tres b-roll están **dentro de los cuatro estilos**, los de mecanismo abren con `3D
  representación gráfica.`, y
  **el último es el producto**, en close-up llenando el cuadro.
- Todos los prompts cierran en `no text. no ui. no blur.` y ninguno pasa de 40 palabras.
