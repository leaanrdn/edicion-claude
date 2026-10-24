---
name: mentra-doc-de-produccion
description: "Manual para construir el DOC DE PRODUCCIÓN de Mentra Labs: el entregable con prompts de imagen, bloques de audioline y b-roll, pieza por pieza, listo para pegar en Nanobanana Pro y Veo 3.1. Activar SIEMPRE que el usuario pida armar, escribir, revisar o cerrar un doc de producción, una tanda o las piezas de una tanda; cuando pase un guión ya escrito y necesite convertirlo en prompts y bloques; cuando pida medir fonemas o dispersión, repartir imágenes madre y derivadas, escribir el b-roll de una pieza, armar la matriz de variedad, la medición por pieza o la checklist final. También activar ante las palabras 'doc de producción', 'tanda', 'bloque', 'audioline', 'relleno del hook', 'imagen madre', 'derivada', 'dualcast', 'NO-TALKING', 'Corte.', 'matriz de variedad', 'CONTEXTO VISUAL', o ante un pedido de prompts para una pieza de Mentra. Esta skill NO decide el copy, el hook, el ángulo ni el nivel de consciencia: entra guión escrito y sale el doc. Si el texto que llega tiene un problema de guión, se reporta, no se reescribe."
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
| 2 | **Formato de cada pieza** (talking-head · dualcast · animado · pizarra · faceless · demostración) | decide cuántas imágenes lleva |
| 3 | **Avatar de cada pieza**: género, edad, lugar | va en la cabecera de voz y en el prompt |
| 4 | **Qué se ve en cada pieza** (escenario, props) | es el prompt de imagen |
| 5 | **Qué formatos usó la tanda anterior** | para la matriz de variedad |

Si falta el 2, el 3 o el 4, **se pregunta**. Sin eso no se puede promptear.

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
Expresiones: tono tranquilo, gesticula activamente con manos.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
> 38 vocales · **80 fonemas**  ·  audioline **101** (con relleno)

[... el resto de los bloques ...]

**Medición:** cuerpo **94-106 fonemas** · dispersión **12,8 %** ✓ (tope 20 %)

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
| **Ficha** | avatar: edad, lugar, momento del día | el momento **siempre de día** — ver §5.9 |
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
Expresiones: tono tranquilo, gesticula activamente con manos.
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
Expresiones: tono tranquilo, gesticula activamente con manos.
```

⛔ No se varía por bloque, ni por avatar, ni por lo que diga el texto. Dirigir el tono bloque por
bloque es coreografía, y el motor la interpreta distinto cada vez: la misma persona cambia de
energía entre clips y la continuidad se rompe. Y `gesticula activamente con manos` no es
decorativo — sin eso el motor entrega manos quietas, y una persona hablando sin manos en un
vertical se lee como leída.

**⑤ El ACCENT** — línea fija también. En un bloque de dos voces se le agrega el `NO-TALKING`.

### 4.3 · El bloque de DOS VOCES (dualcast)

```
**[LO GENERA TU OÍDO]** `[UGC, FEMALE, 46, ARGENTINIAN.] Audioline: hombre argentino de 55 años(no-lipsync) DICE: "¿Por qué el pitido lo escucho solo yo?" mujer argentina de 46 años(perfect lipsync): "Porque ese sonido lo genera tu propio oído interno. No es un ruido de afuera común. Corte."
Expresiones: tono tranquilo, gesticula activamente con manos.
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
**Medición:** cuerpo **94-106 fonemas** · dispersión **12,8 %** ✓ (tope 20 %)
```

⚠ **Si un bloque del guión se pasa de 112, no se reescribe acá: se reporta.** El texto viene
decidido. Lo que corresponde es decir cuál es, cuánto mide y que va a salir acelerado.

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

| Formato | Imágenes | Regla |
|---|---|---|
| **Talking-head / dualcast** | **1** para toda la pieza | el avatar habla, nada cambia |
| **Animado** | **1 por bloque** | es un elenco: cada bloque suma un personaje |
| **Pizarra / pizarrón** | 1 cada 2 bloques | el dibujo tiene que seguir a la voz |
| **Faceless** | según los estados del dibujo | ídem |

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

### 5.8 · El caso ANIMADO

⛔ **Animado = render 3D estilo pixar CON PERSONAJE.** Un esquema 3D de un órgano es el otro
formato (mecanismo) y se cuela porque el tema es el mismo.

- **El personaje ES la cosa real** —la venita, el nervio, la hoja— no una mascota al lado.
- **Es un elenco que habla:** una imagen y un personaje por bloque, en `perfect lipsync`. Nada de
  voz en off.
- ⛔ **El fondo es un LUGAR, no un vacío.** El elenco tiene un espacio común donde vive, y ése es el
  escenario.
- **El encuadre deja de ser cerrado:** si el fondo argumenta, tiene que verse — personaje adelante,
  lugar detrás con profundidad.
- **Cada personaje lleva SU voz** (`[UGC, MALE, 50, …]` distinto por personaje). Un elenco de seis
  hablando todos con la misma voz se deshace en el primer corte.

### 5.9 · Ninguna escena de noche

⛔ **Ningún prompt de escena real se ambienta de noche** — fuera el dormitorio de noche, la cocina
de madrugada, la mesa de luz con velador, «a oscuras». Una escena oscura da imagen sucia, ruidosa y
con la cara mal iluminada, que es lo contrario del UGC que funciona.

Si el guión habla de la noche, **se cuenta, no se filma**: el avatar habla desde el después. El
texto no cambia una palabra, cambia la luz.

⚠ **El 3D queda EXENTO.** «Penumbra y dorado» es un estilo de render sobre fondo oscuro, no una
escena nocturna. La distinción es **escena vs. render**, no «oscuro vs. claro».

---

## 6 · EL B-ROLL

### 6.1 · Dónde vive

**Adentro de la pieza, al final de su sección.** Cada clip declara **en qué bloque entra**:

```markdown
**B-ROLL**
**▸ 1a · esquema de los tres factores** — entra en `[LAS TRES A LA VEZ]`
> estilo: **3D DIGITAL**
`Nanobanana Pro:` `ilustración 3D médica, limpia y legible. plano cerrado. corte del oído interno sobre fondo claro, y tres flechas que convergen en la cóclea. nadie en cuadro. no text. no ui. no blur.`
`Veo 3.1:` `Slow push-in on the cochlea while the three arrows pulse one after the other. Silent b-roll, no dialogue. no text. no ui.`
```

⛔ **La etiqueta a la que apunta tiene que existir.** Es el error más fácil de cometer y el que
nadie ve: se renombra un bloque y el b-roll queda apuntando a un nombre muerto. Al cerrar el doc,
**cruzar la lista de b-roll contra la lista de etiquetas.**

### 6.2 · Los cuatro estilos — la lista es CERRADA

| # | estilo | qué es | cuándo |
|---|---|---|---|
| 1 | **3D DIGITAL REPRESENTATION** | render 3D limpio, legible, tipo esquema | el mecanismo. **Se impone** en toda pieza de autoridad |
| 2 | **3D CINEMATIC GOLDEN** | penumbra + dorado, profundidad, partículas | el mismo mecanismo cuando tiene que emocionar |
| 3 | **PRODUCT (REAL)** | el producto filmado | close-up llenando el cuadro; **cierra toda pieza** |
| 4 | **LA MISMA PERSONA usando el producto** | el avatar **de esa pieza** | nunca un actor genérico ni manos sueltas |

⛔ **SALEN de la lista** el selfie orgánico, el acting documental y **toda escena real de
ambiente** — la mesada, el depósito, la calle por la ventana, el ventilador en el placard. Es lo
que más se escribe por reflejo (el guión nombra un lugar y uno lo filma) y es justo lo que no
funciona pegado a un a-roll.

**Cómo se combinan:** PRODUCT es transversal y cierra toda pieza · 1 vs. 2 se elige por lo que el
bloque tiene que hacer (explicar vs. emocionar) · 4 es el único que muestra gente. **Una pieza no
mezcla 1 con 2.**

### 6.3 · Cuándo entra

Entra **cuando la voz nombra algo VISIBLE**, y el corte va **0,3-0,4 s antes de la palabra**.

⚠ **El gatillo inverso, que es el que se olvida:** cuando una oración **da algo por obvio y no lo
cuenta**. En «me llegó este gotero…» no se dice ni qué frasco es ni para qué sirve: ahí va el
close-up del producto —la IDENTIDAD— y el *para qué* queda en tensión para el resto del video.

**Y el último b-roll de toda pieza es el producto.**

### 6.4 · Cuánto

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
| 7 | talking-head | pizarra | pizarra | marcador |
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
- [x] Ninguna etiqueta repetida dentro de una pieza
- [x] Ningún b-roll apunta a una etiqueta que no existe
- [x] Todos los prompts en 40 palabras o menos
- [x] Todos los prompts de escena real, de día
- [x] B-roll dentro de los 4 estilos · el último de cada pieza es producto
- [x] Todo prompt con rótulo lleva la guarda literal
- [x] Cada dualcast con el rótulo de persona y el `NO-TALKING`
- [~] Reparto de imágenes: la pieza 7 comparte el primer bloque, a propósito (§E)
- [ ] Bloques de cuerpo bajo 105 — amarillo, no rojo. Listados en §E
```

⛔ **Un ítem tildado que es falso es peor que uno sin tildar.** Si no se verificó, va `[ ]`.

---

## 10 · EL ORDEN DE TRABAJO

1. **Leer el guión entero** y confirmar que está partido en bloques. Si no, partirlo por clip.
2. **Medir los fonemas** de todos los bloques. Los que se pasen de 112 o rompan la dispersión se
   anotan para reportar — **no se reescriben**.
3. **Armar la matriz de variedad** en borrador. Ahí se ve si dos piezas van a salir iguales antes
   de gastar prompts.
4. **Decidir el reparto de imágenes** de cada pieza (cuántas, y qué bloques cubre cada una).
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
| **Falta el `NO-TALKING`** | la persona en cuadro mueve la boca mientras habla otro | va al final del ACCENT |
| **Una imagen para 4 bloques** | el dibujo dice una cosa y la voz otra | tope de 2 bloques por imagen |
| **B-roll a una etiqueta muerta** | el clip generado no entra en ningún lado | cruzar las dos listas al cerrar |
| **Escena real como b-roll** | no pega con el a-roll | los 4 estilos, lista cerrada |
| **Rótulo con sinónimo** | se pidió PITIDO y dice SILBIDO | guarda literal + **mirar la imagen** |
| **Prompt de avatar con posiciones** | el generador ignora la composición | elementos, no posiciones |
| **Un objeto nombrado de más** | se come el protagonismo de lo que importaba | el ambiente lo trae el lugar |
| **Prompt de 60 palabras** | el motor ignora la cola | nombres de imagen de una palabra |
| **Escena de noche** | imagen sucia y cara mal iluminada | lo nocturno se cuenta, no se filma |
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
Expresiones: tono tranquilo, gesticula activamente con manos.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
> 30 vocales · **64 fonemas**  ·  audioline **104** (con relleno)

▸ a-roll: **Neuróloga**
**[EL TRAMO QUE DEJÓ DE MANDAR]** `[UGC, FEMALE, 51, ARGENTINIAN.] Audioline: "Tu oído le manda señales al cerebro todo el día. Cuando una parte deja de mandar bien, el cerebro no se queda callado. La inventa. Corte."
Expresiones: tono tranquilo, gesticula activamente con manos.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
> 50 vocales · **106 fonemas**

▸ a-roll: **Neuróloga**
**[POR ESO SOLO VOS]** `[UGC, FEMALE, 51, ARGENTINIAN.] Audioline: "Por eso lo escuchás solo vos y nadie más. No hay nada prendido, ni la pava, ni un silbido del viento. Es una reacción del oído. Corte."
Expresiones: tono tranquilo, gesticula activamente con manos.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
> 51 vocales · **108 fonemas**

▸ a-roll: **Neuróloga**
**[POR QUÉ DEJA DE MANDAR]** `[UGC, FEMALE, 51, ARGENTINIAN.] Audioline: "¿Y por qué no manda señal? Porque a esa zona del oído le llega menos sangre de la que necesita. Los canales que la alimentan son finitos. Corte."
Expresiones: tono tranquilo, gesticula activamente con manos.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
> 50 vocales · **105 fonemas**

▸ a-roll: **Neuróloga**
**[LO QUE INDICO]** `[UGC, FEMALE, 51, ARGENTINIAN.] Audioline: "Lo que indico es devolverle a esa zona lo que necesita: un gotero con Ginkgo biloba y seis activos más, que ayudan a reducir el pitido. Corte."
Expresiones: tono tranquilo, gesticula activamente con manos.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
> 51 vocales · **110 fonemas**

▸ a-roll: **Neuróloga**
**[CIERRE · OFERTA]** `[UGC, FEMALE, 51, ARGENTINIAN.] Audioline: "Si entendiste de dónde sale, ya sabés por dónde agarrarlo. Link acá abajo, sesenta días de garantía. Corte. Fijate con tranquilidad cuando tengas un rato."
Expresiones: tono tranquilo, gesticula activamente con manos.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
> 32 vocales · **68 fonemas**  ·  audioline **107** (con relleno)

**Medición:** cuerpo **105-110 fonemas** · dispersión **4,8 %** ✓ (tope 20 %)

**B-ROLL**
**▸ 3a · el cable cortado** — entra en `[EL TRAMO QUE DEJÓ DE MANDAR]`
> estilo: **3D DIGITAL**
`Nanobanana Pro:` `ilustración 3D médica limpia. plano cerrado. un oído interno a la izquierda y una silueta de cerebro a la derecha, unidos por un cable de luz cortado a mitad de camino. nadie en cuadro. no text. no ui. no blur.`
`Veo 3.1:` `Slow push-in on the cut section of the cable while the brain pulses on its own. Silent b-roll, no dialogue. no text. no ui.`

**▸ 3b · el capilar del oído** — entra en `[POR QUÉ DEJA DE MANDAR]`
> estilo: **3D DIGITAL**
`Nanobanana Pro:` `ilustración 3D médica limpia. plano cerrado. corte de un capilar del oído interno con glóbulos rojos avanzando lento por un tramo angosto. nadie en cuadro. no text. no ui. no blur.`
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
- Los tres b-roll están **dentro de los cuatro estilos**, ninguno mezcla 3D DIGITAL con GOLDEN, y
  **el último es el producto**, en close-up llenando el cuadro.
- Todos los prompts cierran en `no text. no ui. no blur.` y ninguno pasa de 40 palabras.
