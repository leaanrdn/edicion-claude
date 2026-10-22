# MENTRA — Calendario editorial: los 12 REELS PENDIENTES

> **Fuente:** `Downloads/Calendario Editorial Mentra Labs.xlsx` (32 filas · 16 ENTREGADO · 16
> pendientes, de las cuales **12 tienen contenido** y 4 están vacías).
> **Los 12 pendientes son TODOS Reels** (`Editor (video)`). Ningún Post quedó sin entregar.
> **Esto es contenido ORGÁNICO, no una renovación de ads:** tono de valor, sin CTA de venta, sin
> precios, cierre de marca sutil. El caption del calendario **no se toca** — es el pie del posteo,
> no el guión. Lo que va acá es lo que se **dice a cámara**.

## La cola, en orden de calendario

| # | Fecha | Archivo | Pilar | Guión |
|---|---|---|---|---|
| 1 | 24/07 | `S1-Dom-Educacion.mp4` | Educación | **EDITADO Y ENTREGADO** 🎬 21,4 s · clips en `Downloads/o1/` · karaoke **azul** |
| 2 | 27/07 | `S2-Mie-Testimonios.mp4` | Testimonios | **entregado abajo** ✅ |
| 3 | 29/07 | `S2-Vie-Autoridad.mp4` | Autoridad | **entregado abajo** ✅ |
| 4 | 31/07 | `S2-Dom-Comunidad.mp4` | Comunidad | **entregado abajo** ✅ |
| 5 | 01/08 | `S3-Lun-Educacion.mp4` | Educación | **entregado abajo** ✅ |
| 6 | 03/08 | `S3-Mie-Testimonios.mp4` | Testimonios | **entregado abajo** ✅ |
| 7 | 05/08 | `S3-Vie-DetrasEscena.mp4` | Detrás de escena | **entregado abajo** ✅ ⚠ ver nota |
| 8 | 07/08 | `S3-Dom-Comunidad.mp4` | Comunidad | **entregado abajo** ✅ |
| 9 | 08/08 | `S4-Lun-Educacion.mp4` | Educación | **entregado abajo** ✅ |
| 10 | 10/08 | `S4-Mie-Testimonios.mp4` | Testimonios | **entregado abajo** ✅ |
| 11 | 12/08 | `S4-Vie-Bienestar.mp4` | Bienestar | **entregado abajo** ✅ |
| 12 | 14/08 | `S4-Dom-Comunidad.mp4` | Comunidad | **entregado abajo** ✅ |

## Reparto — doce caras, doce ambientes

| # | Pieza | Quién | Ambiente | Registro | Bloques |
|---|---|---|---|---|---|
| 1 | Educación | Otorrino 50 | consultorio clínico | mito / verdad | 3 |
| 2 | Testimonios | Mujer 46 | home office de tarde | antes / ahora | 3 |
| 3 | Autoridad | Psicóloga 52 | consultorio de sillones | corrección de creencia | 3 |
| 4 | Comunidad | Hombre 40 | living, domingo | pregunta abierta | 2 |
| 5 | Educación | Mujer 30 | comedor de día | tres hábitos, sin bata | 3 |
| 6 | Testimonios | Mujer 60 | patio con plantas | la pregunta que le hacen | 3 |
| 7 | Detrás de escena | **sin cara** — manos + VO | mesa de trabajo | qué hay adentro | 3 |
| 8 | Comunidad | Mujer 50 | balcón de tarde | pedido directo | 2 |
| 9 | Educación | Fonoaudióloga 38 | box de audiometría | temporal vs crónico | 3 |
| 10 | Testimonios | Hombre 57 | banco de trabajo | tardé dos años | 3 |
| 11 | Bienestar | Mujer 44 | living de noche | ritual de dormir | 3 |
| 12 | Comunidad | Mujer 34 | escritorio con la caja | cierre de mes | 2 |

**Doce caras distintas, doce ambientes, de 30 a 60 años, y una pieza sin cara.** Las tres de
Educación no comparten nada (un profesional desarmando un mito · una persona común listando
hábitos · una fonoaudióloga distinguiendo dos cuadros). Las tres de Comunidad tampoco.

> ⚠ **El 7 (Detrás de escena) va SIN fábrica** — está escrito abajo con ese criterio. El caption
> dice *«cada lote se prepara acá: se pesa cada activo, se controla la formulación y se envasa uno
> por uno»*, y filmar una planta que no tenemos es **fabricar evidencia** (la trampa que marcó la
> auditoría del 9/8). Quedó resuelto como **qué hay adentro del frasco**, que es la parte
> verdadera: los activos, el ámbar, el gotero, la sublingual.

## Qué cambió desde que se escribieron los primeros (30/07)

Del 1 al 5 ya había guión en `mentra-reels-7-bloques.md`. Entraron cinco reglas después, y **las
doce piezas de abajo van con todas aplicadas**:

1. **`Audioline:` en vez de `Diálogo:`** — es la clave que leen `sync_bloques.py` y el motor.
2. **`Expresiones: tono tranquilo.` SIEMPRE** — el default en los treinta bloques. Las direcciones
   de actuación descriptivas el motor las sobreactúa, y ahí deja de parecer una persona contando
   algo. Lo corta `qa_prompts_imagen.py`.
3. **No asegurar la solución** (2026-08-09): fuera *«no fue nada inmediato»*, *«acá no hay magia»*.
   El resultado se **afirma** — baja · se achicó · pasó a segundo plano · valió la pena.
4. **El síntoma en palabras llanas al abrir** — «el zumbido en el oído», «el pitido». *Tinnitus*
   queda para el mecanismo, no para la primera frase.
5. **Todo prompt de imagen declara POSE · MIRADA · ENCUADRE · MANOS** y cierra en `no text. no ui.`

---

# 1 · EDUCACIÓN — `S1-Dom-Educacion.mp4`

**Formato:** autoridad · otorrino ~50 en consultorio. Mito / verdad: enuncia el mito con distancia
y lo desarma. **3 bloques · ~21 s.**

**Prompt de imagen:**
```
ugc, iphone shot. Otorrinolaringólogo argentino de unos cincuenta años, canas prolijas, guardapolvo blanco sobre camisa celeste, SENTADO en su consultorio clínico cálido con un negatoscopio encendido y suave detrás, MIRANDO A CÁMARA con gesto sereno y didáctico. Tiene las dos manos apoyadas sobre el escritorio, sin nada en las manos. plano medio, de la cintura para arriba, camera at eye level, subject centred, luz natural de tarde. no text. no ui. no blur.
```

```
[UGC, MALE, 50, ARGENTINIAN.]
Audioline: "Mito: el zumbido en el oído siempre empeora con el tiempo. Y la verdad es que no, porque en la mayoría de los casos se puede trabajar y acompañar. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(112 fonemas)*
```
[UGC, MALE, 50, ARGENTINIAN.]
Audioline: "Eso significa combinar hábitos de sueño, manejo del estrés y, en muchos casos, sostener un protocolo en el tiempo sin saltearse días. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(106 fonemas)*
```
[UGC, MALE, 50, ARGENTINIAN.]
Audioline: "Así que no es una sentencia de por vida que solo va a empeorar, y tenés bastante más margen del que te imaginás para poder trabajarlo bien. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(108 fonemas)*

> **Cambió el bloque 1:** decía *«el tinnitus siempre empeora»*. En la primera frase va el síntoma
> en palabras que se entienden solas; la palabra *tinnitus* puede aparecer después, no al abrir.
> **B-roll:** 1 inserto de mecanismo en el bloque 2 (la zona del oído y su riego).

---

# 2 · TESTIMONIOS — `S2-Mie-Testimonios.mp4`

**Formato:** testimonial · mujer ~46, profesional, en su home office al final de la tarde.
Antes / ahora. **3 bloques · ~21 s.**

**Prompt de imagen:**
```
ugc, iphone shot. Mujer argentina de unos cuarenta y seis años, pelo recogido simple, blusa neutra, SENTADA en el escritorio de su casa al final de la tarde con luz cálida y una notebook cerrada al costado, MIRANDO A CÁMARA con gesto sincero, tranquilo y descansado. Tiene una mano apoyada en el escritorio y la otra suelta sobre la falda. plano medio, de la cintura para arriba, camera at eye level, leve cámara en mano. no text. no ui. no blur.
```

```
[UGC, FEMALE, 46, ARGENTINIAN.]
Audioline: "Antes llegaba agotada por el zumbido todos los días, me costaba concentrarme en el trabajo y también dormir de corrido toda la noche. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(106 fonemas)*
```
[UGC, FEMALE, 46, ARGENTINIAN.]
Audioline: "Ahora es distinto, duermo mejor y me cuesta bastante menos seguir el hilo en una reunión, que era justo lo que peor me estaba jugando a mí. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(105 fonemas)*
```
[UGC, FEMALE, 46, ARGENTINIAN.]
Audioline: "Fue cambiando de a poco, semana a semana, y a los dos meses ya era otra cosa. Y para mí sostenerlo la verdad que valió muchísimo la pena. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(104 fonemas)*

> **Cambió el bloque 3:** decía *«fue un cambio bien gradual, no fue nada inmediato de un día para
> el otro»*. Eso es el disclaimer que ya sacamos de los ads — el que está por comprar escucha
> *quizá no funcione*. La gradualidad se cuenta **afirmando el recorrido**: «de a poco, semana a
> semana, y a los dos meses ya era otra cosa».
> **El avatar va DESCANSADA:** la pieza testimonia un cambio ya conseguido, así que la cara del
> antes no va en el a-roll. Si querés el antes, entra por b-roll en selfie.

---

# 3 · AUTORIDAD — `S2-Vie-Autoridad.mp4`

**Formato:** autoridad · psicóloga clínica ~52, consultorio de dos sillones (no clínico). Cambia
género, edad, profesión y ambiente respecto del otorrino del reel 1, así que las dos piezas de
autoridad no se pisan. **3 bloques · ~21 s.**

**Prompt de imagen:**
```
ugc, iphone shot. Psicóloga clínica argentina de unos cincuenta y dos años, pelo recogido, blazer liviano sobre remera lisa, SENTADA en su consultorio de dos sillones con biblioteca baja y luz cálida, y detrás en la pared una lámina anatómica del oído interno SIN NINGÚN TEXTO NI RÓTULO: solo el dibujo de la cóclea y los capilares que la rodean. MIRANDO A CÁMARA con gesto sereno y didáctico. Tiene las manos entrelazadas sobre las piernas. plano medio, de la cintura para arriba, camera at eye level, subject centred. no text. no ui. no blur.
```

```
[UGC, FEMALE, 52, ARGENTINIAN.]
Audioline: "El estrés no causa el pitido, pero sí lo potencia. Por eso trabajar la ansiedad importa tanto como cualquier otra cosa que estés haciendo. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(109 fonemas)*
```
[UGC, FEMALE, 52, ARGENTINIAN.]
Audioline: "Cuando el sistema nervioso está más regulado, el zumbido se percibe con menos intensidad. Acá es todo fisiología, y se puede trabajar. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(109 fonemas)*
```
[UGC, FEMALE, 52, ARGENTINIAN.]
Audioline: "Y es algo que se puede trabajar de manera sostenida, sin apuro: al final, lo que hacés todos los días es lo que de verdad termina sumando más. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(106 fonemas)*

> **Dos cambios.** El bloque 1 decía *«no causa el tinnitus»* → va **el pitido**, que es la palabra
> que la gente usa. El bloque 2 decía *«acá no hay magia, es fisiología»*: «no hay magia» es de la
> misma familia que «no fue mágico» y baja la expectativa justo donde hay que afirmar — queda
> **«acá es todo fisiología, y se puede trabajar»**.
> **La lámina de atrás va SIN NINGÚN TEXTO.** Escribir los rótulos en español no alcanza: falló
> tres tandas seguidas y el motor los escribe igual, y en inglés.
> **B-roll:** 1 inserto de mecanismo en el bloque 2.

---

# 4 · COMUNIDAD — `S2-Dom-Comunidad.mp4`

**Formato:** hombre ~40, living de su casa con el mate al lado, tarde de domingo. Pregunta de
verdad y espera respuesta: es el único reel que **pide comentario** en vez de cerrar con marca.
**2 bloques · ~15 s** (el copy es corto y estirarlo a tres lo llenaría de relleno).

**Prompt de imagen:**
```
ugc, iphone shot. Hombre argentino de unos cuarenta años, barba corta, buzo liviano, SENTADO en el sillón del living de su casa una tarde de domingo con un mate apoyado al lado y luz natural que entra de costado, MIRANDO A CÁMARA con gesto abierto y conversacional. Tiene una mano sobre la rodilla y la otra sosteniendo el mate. plano medio, de la cintura para arriba, camera at eye level, leve cámara en mano. no text. no ui. no blur.
```

```
[UGC, MALE, 40, ARGENTINIAN.]
Audioline: "Che, ¿hace cuánto que convivís con el zumbido? Un año, cinco, toda la vida. Contame ahí abajo en los comentarios, quiero saber cuántos somos. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(105 fonemas)*
```
[UGC, MALE, 40, ARGENTINIAN.]
Audioline: "Y contame también qué fue lo que más te costó al principio, porque a veces ayuda un poco saber que no sos el único que lidia con esto cada día. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(107 fonemas)*

---

# 5 · EDUCACIÓN — `S3-Lun-Educacion.mp4`

**Formato:** mujer ~30, mesa del comedor de día, con los auriculares y una taza de café sobre la
mesa. Es educación **sin bata**: los tres hábitos se muestran con los objetos que ya están ahí.
**3 bloques · ~21 s.**

**Prompt de imagen:**
```
ugc, iphone shot. Mujer argentina de unos treinta años, pelo suelto, buzo oversize, SENTADA a la mesa del comedor de su casa de día con luz natural, unos auriculares grandes y una taza de café apoyados sobre la mesa delante de ella, MIRANDO A CÁMARA con gesto cercano y resuelto. Tiene las dos manos alrededor de la taza, apoyadas sobre la mesa. plano medio, de la cintura para arriba, camera at eye level, subject centred. no text. no ui. no blur.
```

```
[UGC, FEMALE, 30, ARGENTINIAN.]
Audioline: "Subir mucho el volumen de los auriculares, tomar café de más o dormir poco pueden empeorar el zumbido que ya venís teniendo hace rato. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(106 fonemas)*
```
[UGC, FEMALE, 30, ARGENTINIAN.]
Audioline: "Son hábitos simples pero hacen bastante diferencia: bajá el volumen unos pocos decibeles y moderá la cafeína después del mediodía. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(107 fonemas)*
```
[UGC, FEMALE, 30, ARGENTINIAN.]
Audioline: "Y cuidá las horas de sueño, que es la que más pesa de las tres. Son ajustes chiquitos y, sostenidos, todos juntos suman bastante a mediano plazo. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(109 fonemas)*

> **Cambió el bloque 3:** decía *«ninguno te cambia el día de golpe»*. Es la misma familia del
> disclaimer: descuenta antes de afirmar. Ahora nombra cuál de los tres pesa más y cierra sumando.

---

# 6 · TESTIMONIOS — `S3-Mie-Testimonios.mp4`

**Formato:** mujer ~60 en el patio de su casa, entre plantas, media tarde. **No es un testimonio
de resultado: es la pregunta que le hacen.** Responde una objeción (efectos secundarios) como la
responde una usuaria, no como la responde una marca. **3 bloques · ~21 s.**

**Prompt de imagen:**
```
ugc, iphone shot. Mujer argentina de unos sesenta años, pelo canoso corto, camisa liviana estampada, SENTADA en una silla del patio de su casa entre macetas con plantas, media tarde con luz cálida, MIRANDO A CÁMARA con gesto tranquilo y de buen humor. Tiene una mano apoyada en el apoyabrazos y la otra suelta sobre la falda. plano medio, de la cintura para arriba, camera at eye level, subject centred. no text. no ui. no blur.
```

```
[UGC, FEMALE, 60, ARGENTINIAN.]
Audioline: "Me preguntan siempre lo mismo: si esto tiene efectos secundarios. Y no, es una fórmula natural, sin cafeína, sin azúcar y apta para veganos. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(111 fonemas)*
```
[UGC, FEMALE, 60, ARGENTINIAN.]
Audioline: "Yo tomo treinta gotas por día, quince a la mañana y quince a la noche, debajo de la lengua, y la verdad que no cambié nada más de mi rutina. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(103 fonemas)*
```
[UGC, FEMALE, 60, ARGENTINIAN.]
Audioline: "Igual, como con cualquier suplemento, si estás tomando alguna medicación para algo, consultalo primero con tu médico y quedate tranquila. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(111 fonemas)*

> ⚠ **El caption del calendario dice «pensada para tomarse una vez al día»: eso es la dosis vieja
> y quedó invalidada el 1/8.** El bloque 2 va con la textual — **treinta gotas por día, quince a
> la mañana y quince a la noche**. Conviene corregir también el caption antes de publicar.
> **B-roll:** 1 inserto de producto en el bloque 2 (la toma bajo la lengua).

---

# 7 · DETRÁS DE ESCENA — `S3-Vie-DetrasEscena.mp4`

**Formato:** **sin cara.** Manos sobre una mesa de trabajo y voz en off. **3 bloques · ~21 s.**

> ⚠ **Por qué no hay planta ni línea de producción.** El caption dice *«cada lote se prepara acá:
> se pesa cada activo, se controla la formulación y se envasa uno por uno»*. Filmar un galpón que
> no tenemos es **fabricar evidencia** — es exactamente lo que marcó la auditoría del 9/8 con el
> fondo de la fábrica. Lo que sí es verdad y se puede mostrar es **el producto**: los activos, el
> frasco ámbar, el gotero, la vía sublingual. El «detrás de escena» pasa a ser **qué hay adentro
> del frasco**, que es la parte honesta de la promesa. Si querés el otro enfoque, hay que
> conseguir material real del fabricante — no se resuelve con un prompt.

**Prompts de imagen (3 escenas, sin cara):**
```
ugc, iphone shot. CLOSE-UP de las manos de una persona adulta sobre una mesa de trabajo de madera clara, sosteniendo un frasco de gotero Mentra cerrado que LLENA el cuadro y es lo único en foco, con luz de ventana lateral. NADIE EN CUADRO: solo las manos, ninguna cara. plano detalle, cámara al frente a la altura de la mesa. no text. no ui. no blur.
```
```
ugc, iphone shot. CLOSE-UP del gotero de vidrio saliendo del frasco de gotero Mentra, sostenido por una mano adulta, con la pipeta cargada de líquido de COLOR ROSA y el frasco apenas fuera de foco detrás, sobre la misma mesa de madera clara. NADIE EN CUADRO. plano macro, cámara al frente. no text. no ui. no blur.
```
```
ugc, iphone shot. CLOSE-UP cenital de la misma mesa de madera clara con el frasco de gotero Mentra apoyado en el centro y su caja abierta al lado, luz de ventana. NADIE EN CUADRO, sin manos. plano detalle cenital, cámara desde arriba. no text. no ui. no blur.
```

```
VO (ElevenLabs, voz femenina 35-45, tono cercano y tranquilo)
Audioline: "Esto es lo que hay adentro del frasco: son siete activos, medidos uno por uno, en un frasco ámbar, que es el que los cuida de la luz. Corte."
```
*(97 fonemas)*
```
VO (ElevenLabs)
Audioline: "Va con gotero y se toma abajo de la lengua: así se absorbe apenas toca la mucosa, sin tener que pasar antes por toda la digestión. Corte."
```
*(101 fonemas)*
```
VO (ElevenLabs)
Audioline: "Treinta gotas por día, quince a la mañana y quince a la noche. Nada de rutinas raras: es el mismo gesto, dos veces al día, y ya está. Corte."
```
*(97 fonemas)*

> **Es VO sobre b-roll mudo** — pipeline `/ugc-broll-ad`, no a-roll. Los tres clips van
> `Silent b-roll, no dialogue.` en Veo.

---

# 8 · COMUNIDAD — `S3-Dom-Comunidad.mp4`

**Formato:** mujer ~50 en el balcón de su casa, tarde. Pedido directo, sin vender nada.
**2 bloques · ~15 s.**

**Prompt de imagen:**
```
ugc, iphone shot. Mujer argentina de unos cincuenta años, pelo castaño a los hombros, remera lisa y camisa abierta encima, PARADA apoyada en la baranda del balcón de su casa a la tarde, con plantas y la calle desenfocada detrás, MIRANDO A CÁMARA con gesto cálido y directo. Tiene las dos manos apoyadas en la baranda. plano medio, de la cintura para arriba, camera at eye level, subject centred. no text. no ui. no blur.
```

```
[UGC, FEMALE, 50, ARGENTINIAN.]
Audioline: "Etiquetá a alguien que también tenga zumbido en los oídos. En serio, le sirve un montón saber que no es el único al que le pasa esto. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(99 fonemas)*
```
[UGC, FEMALE, 50, ARGENTINIAN.]
Audioline: "Porque al principio lo que más ayuda es encontrar información clara y gente que entienda de verdad por lo que estás pasando vos. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(101 fonemas)*

---

# 9 · EDUCACIÓN — `S4-Lun-Educacion.mp4`

**Formato:** fonoaudióloga ~38 en su box de audiometría. Distingue dos cuadros —temporal y
crónico— y cierra en que el crónico igual se trabaja. Cambia edad, profesión y ambiente respecto
del otorrino del 1 y de la psicóloga del 3. **3 bloques · ~21 s.**

**Prompt de imagen:**
```
ugc, iphone shot. Fonoaudióloga argentina de unos treinta y ocho años, pelo recogido, ambo celeste claro, SENTADA en su box de audiometría de paredes acolchadas claras, con unos auriculares de audiometría apoyados en la mesa al lado, MIRANDO A CÁMARA con gesto didáctico y amable. Tiene las dos manos apoyadas sobre la mesa, sin nada en las manos. plano medio, de la cintura para arriba, camera at eye level, luz pareja de box. no text. no ui. no blur.
```

```
[UGC, FEMALE, 38, ARGENTINIAN.]
Audioline: "El zumbido temporal dura horas o a lo sumo días, y casi siempre aparece después de una exposición puntual a un ruido muy fuerte. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(103 fonemas)*
```
[UGC, FEMALE, 38, ARGENTINIAN.]
Audioline: "El crónico es el que persiste más de tres meses. Y ahí ya no alcanza con esperar a que se vaya: conviene entender de dónde sale. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(97 fonemas)*
```
[UGC, FEMALE, 38, ARGENTINIAN.]
Audioline: "Igual se puede trabajar, con hábitos sostenidos y un protocolo, para que con el tiempo se perciba con bastante menos intensidad. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(103 fonemas)*

> **B-roll:** 1 inserto de mecanismo en el bloque 2.

---

# 10 · TESTIMONIOS — `S4-Mie-Testimonios.mp4`

**Formato:** hombre ~57 en su banco de trabajo / garage, de día. El arrepentimiento de haber
tardado: es el ángulo que le habla al que está dando vueltas. **3 bloques · ~21 s.**

**Prompt de imagen:**
```
ugc, iphone shot. Hombre argentino de unos cincuenta y siete años, pelo canoso corto, camisa de trabajo arremangada, SENTADO en un taburete frente a su banco de trabajo en el garage de su casa, con herramientas ordenadas y la persiana abierta detrás dejando entrar luz de día, MIRANDO A CÁMARA con gesto franco y descansado. Tiene las manos apoyadas sobre las piernas. plano medio, de la cintura para arriba, camera at eye level, subject centred. no text. no ui. no blur.
```

```
[UGC, MALE, 57, ARGENTINIAN.]
Audioline: "Conviví con el zumbido casi dos años enteros antes de animarme a probar algo distinto. Ojalá lo hubiera hecho bastante antes. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(100 fonemas)*
```
[UGC, MALE, 57, ARGENTINIAN.]
Audioline: "Sostuve el protocolo unas semanas y ahí empecé a notar cambios de verdad, sobre todo en cómo dormía y en cómo me levantaba. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(98 fonemas)*
```
[UGC, MALE, 57, ARGENTINIAN.]
Audioline: "Hoy me despierto descansado y el ruido quedó bastante atrás. Si estás dando vueltas hace rato, no esperes dos años como esperé yo. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(102 fonemas)*

> **El avatar va DESCANSADO** — la pieza testimonia un cambio ya conseguido.

---

# 11 · BIENESTAR — `S4-Vie-Bienestar.mp4`

**Formato:** mujer ~44 en el living de su casa de noche, con luz baja. Ritual de dormir: un hábito
que se puede probar hoy. **3 bloques · ~21 s.**

**Prompt de imagen:**
```
ugc, iphone shot. Mujer argentina de unos cuarenta y cuatro años, pelo suelto, ropa cómoda de entrecasa, SENTADA en el sillón del living de su casa de noche con una lámpara de luz cálida encendida al lado y el resto del ambiente en penumbra, MIRANDO A CÁMARA con gesto sereno y de sobremesa. Tiene las dos manos alrededor de una taza apoyada sobre las piernas. plano medio, de la cintura para arriba, camera at eye level, subject centred. no text. no ui. no blur.
```

```
[UGC, FEMALE, 44, ARGENTINIAN.]
Audioline: "Tomarte unos minutos antes de dormir hace toda la diferencia, aunque suene a poco: bajás el ritmo y el cuerpo entero lo registra. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(102 fonemas)*
```
[UGC, FEMALE, 44, ARGENTINIAN.]
Audioline: "Apagá las pantallas un rato antes y dale al cuerpo la señal de que el día ya terminó. Con eso solo el sueño se pone más profundo. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(99 fonemas)*
```
[UGC, FEMALE, 44, ARGENTINIAN.]
Audioline: "Probalo esta noche y fijate mañana cómo te levantás. Es gratis, no te lleva nada, y se nota bastante más rápido de lo que pensás. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(98 fonemas)*

---

# 12 · COMUNIDAD — `S4-Dom-Comunidad.mp4`

**Formato:** mujer ~34 en un escritorio con la caja de Mentra al costado. Es la voz de la marca
agradeciendo el mes — la única pieza donde habla alguien de adentro. **2 bloques · ~15 s.**

**Prompt de imagen:**
```
ugc, iphone shot. Mujer argentina de unos treinta y cuatro años, pelo suelto, remera lisa, SENTADA en un escritorio prolijo con una caja de producto y un frasco de gotero Mentra apoyados al costado y una pared clara detrás, MIRANDO A CÁMARA con gesto agradecido y cercano. Tiene los antebrazos apoyados sobre el escritorio, las manos entrelazadas. plano medio, de la cintura para arriba, camera at eye level, subject centred, luz natural de día. no text. no ui. no blur.
```

```
[UGC, FEMALE, 34, ARGENTINIAN.]
Audioline: "Así fue este mes con la comunidad de Mentra: gracias por sumarte, por contar tu experiencia y por bancar a los que recién arrancan. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(104 fonemas)*
```
[UGC, FEMALE, 34, ARGENTINIAN.]
Audioline: "Contame ahí abajo en los comentarios qué te gustaría ver el mes que viene, que esto lo armamos entre todos y de verdad se nota. Corte."
Expresiones: tono tranquilo.
ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.
```
*(97 fonemas)*

---

## Producción — vale para las doce

- **Un clip de 8 s por bloque**, y **un solo prompt de imagen por pieza** (mismo encuadre y fondo
  en los tres): la pieza entera sale de una imagen. Excepción: el **7**, que son tres escenas sin
  cara y va con VO de ElevenLabs sobre b-roll mudo.
- **Total a generar: 11 imágenes de avatar + 3 escenas de producto + 31 clips.**
- **Sin CTA de venta.** Es contenido de marca: cierra en la idea, no en el link. Las tres de
  Comunidad (4, 8, 12) cierran pidiendo comentario, que es su CTA propio.
- **Edición:** el pipeline de siempre — `armar_job.py` → `build.py` → `subs.py` → `fx_pass.py`.
  Transición rápida en cada corte y luz cálida intercalada; subs estáticos (mv 520), karaoke solo
  si querés diferenciar alguna.
- **Fonemas:** las doce piezas quedaron con **dispersión interna del 0 al 11 %** (el gate corta en
  20). En valor absoluto varias caen en 96-104, un poco abajo de la guía 105-112: **es a propósito**
  — el copy del calendario es corto y llegar al número pedía relleno, que es justo lo que la guía
  quiere evitar. Un bloque corto deja al motor con aire al final del clip de 8 s, así que
  **`normalizar_ancla.py` antes de editar**, siempre.
- **La dosis, donde aparezca, va textual:** **30 gotas por día, 15 a la mañana y 15 a la noche**
  (pieza 6 y pieza 7). ⚠ El calendario todavía tiene captions con la vieja —*«2 a 3 gotas, una vez
  al día»*, *«3 gotas, una vez al día»*, *«pensada para tomarse una vez al día»*—, que quedó
  invalidada el 1/8: **conviene corregir esos captions antes de publicar**, incluso en los posteos
  que ya figuran como ENTREGADO.
