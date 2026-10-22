# R35 MARTES — B-ROLL, PROMPTS DE IMAGEN Y BLOQUES DE VIDEO

> **Público:** hombres de 55 a 64 · **avatares en pantalla 45 a 52**. Todos argentinos.
> **Orden de este doc:** primero **todo el b-roll que hay que generar** (esta tanda se apoya en un
> prop que el banco no tiene), y después, por creativo, **cada imagen con los bloques que abren
> con ella**. Veo 3.1 arranca cada clip desde una imagen: un bloque sin imagen declarada no se
> genera bien — **y eso vale también para el b-roll**, así que cada clip de b-roll viene en
> **par**: `Nanobanana Pro` (el opening frame) + `Veo 3.1` (lo que pasa durante).

## ⚠ TRES REGLAS DE FORMA QUE VALEN PARA TODOS LOS BLOQUES

**1 · `Expresiones: tono tranquilo.` SIEMPRE.** Es el default de la casa y va en **todos** los
bloques con `Audioline`, no solo en los dualcast. Si un bloque necesita otra cosa, se agrega
**después** del tono tranquilo, nunca en su lugar.

**2 · Los rótulos describen a la PERSONA, no un alias**, y el bloque de dos voces cierra en
`<SEXO> <EDAD> NO-TALKING.` — sin eso el motor le hace lipsync a las dos voces y el que está en
cámara mueve la boca mientras habla el otro.

```
[UGC, MALE, 46, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync) DICE: "<pregunta>"
hombre argentino de 46 años(perfect lipsync): "<respuesta> Corte." Expresiones: tono tranquilo.
ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 46 NO-TALKING.
```

**3 · Altura de cámara en los DUALCAST:** si el avatar mira **fuera de cuadro** (le contesta a la
voz en off) va **`high-angle camera`**; `camera at eye level` el motor lo lee como *mirando al
lente* y pelea con la mirada declarada. Acá aplica al **c3** y al **c5**.

---

# B-ROLL — todo lo que hay que generar

> **El banco no tiene UN SOLO clip de audífono.** `MENTRALABS B-ROLL/` se construyó alrededor del
> gotero, el oído y la vida doméstica; el prop central de esta tanda no existe.
>
> **Cada clip va en PAR: `Nanobanana Pro` (la imagen) + `Veo 3.1` (el clip).** La imagen es el
> **opening frame** [[imagen-es-opening-frame]] y por eso describe un **ESTADO**, nunca un proceso:
> dónde está cada cosa en el primer cuadro. El prompt de Veo dice **qué pasa durante** y **cómo se
> mueve la cámara**. Si la acción se escribe en la imagen, Nanobanana la congela a mitad de camino
> y el clip arranca de un cuadro raro.
>
> **Si el clip es ULTRAREALISTA —una toma que podría estar grabada con el celular— la imagen abre
> en `ugc, iphone shot.`** Es lo que separa un b-roll que se lee como parte del anuncio de uno que
> se lee como stock: sin eso el motor entrega una foto de catálogo, iluminada de estudio, y al lado
> del a-roll canta. Van así los **13 clips reales** (AUD, ETI, LOG, DOR, MER).
> **Los 7 del oído NO lo llevan**: son renders 3D médicos, no una toma de teléfono.
> *(A diferencia del avatar, el b-roll no distingue `selfie` de `tripod`: es `iphone shot` a secas.)*
>
> ## ⚠ EL B-ROLL MUESTRA EL ARGUMENTO, NO EL OBJETO
>
> Un objeto quieto con una mano al lado **no transmite nada**. *«Una factura apoyada en la mesa»*
> es un papel; **un fajo de facturas que una mano suelta y se desparraman** es «mirá cuánto gasté».
> Es el mismo prop y cuesta lo mismo generarlo.
>
> **Las dos palancas, y son baratas:**
> · **CANTIDAD** — uno es una cosa, muchos son una cifra. Un blíster de pilas no dice nada;
>   un montón de blísteres vacíos dice *«esto lo vengo pagando hace años»*.
> · **GESTO** — soltar, apartar, cerrar de golpe, sacar de cuadro. El gesto es el verbo de la frase:
>   una mano que **corre el estuche fuera de cuadro y deja el frasco** dice lo que el bloque dice.
>
> **Y el vacío también argumenta:** el mostrador del consultorio queda **pelado** después de que se
> lleva el folleto, porque el punto es que *fue lo único que le dieron*.
>
> ## ⚠ TODO TEXTO QUE SE VE EN CUADRO SE ESCRIBE EN EL PROMPT
>
> No alcanza con *«la lista de ingredientes legible»*: **el motor la inventa**, y queda un frasco de
> otra marca con activos que no existen. Si algo se lee en cuadro, va **transcripto y en orden** en
> el prompt de imagen — es contenido gráfico y se resuelve ahí, nunca en Veo
> [[imagen-es-opening-frame]].
>
> | El texto… | Qué va en el prompt |
> |---|---|
> | **se lee** (etiqueta, pantalla, cartel, pizarra) | **el contenido exacto, entre comillas y en orden**, sacado de [[marcas]] cuando son los activos |
> | **no se lee** (facturas de fondo, un folleto de utilería) | **«el texto queda ilegible, sin ninguna palabra reconocible»** — declararlo es una decisión, no declararlo es un descuido |
>
> Los siete activos, en el orden real de la etiqueta: **Ginkgo Biloba 120 mg · L-Teanina 200 mg ·
> Hesperidina 80 mg · Fosfatidilserina liposomal 50 mg · Zinc picolinato 15 mg · Vitamina B12
> 1000 mcg · Ácido Fólico 400 mcg.** No se inventa ni uno.
>
> **Todos van sin pies en cuadro y con movimiento de cámara declarado.**
> Cada uno es un micro-evento único: ninguna acción se repite entre clips.

## Familia AUDÍFONO — el prop del día

**AUD1 · el aparato en la palma**
`Nanobanana Pro:` `ugc, iphone shot. Macro cenital de la palma abierta de un hombre argentino de unos 50 años, con un audífono retroauricular color beige apoyado en el centro de la mano, quieto. Mesa de madera desenfocada debajo. Sin cara en cuadro. plano detalle, luz de ventana lateral. no text. no ui.`
`Veo 3.1:` `La mano se cierra despacio hasta tapar el audífono por completo. La cámara hace un push-in lento y muy corto sobre la mano. sin pies en cuadro.`

**AUD2 · se lo saca de la oreja**
`Nanobanana Pro:` `ugc, iphone shot. Plano cercano del perfil de un hombre argentino de 52 años SENTADO en el borde de su cama en un dormitorio de noche, MIRANDO HACIA ABAJO. Tiene una mano sobre la oreja, con los dedos en el audífono beige que lleva puesto. Mesa de luz con velador encendido, desenfocada al fondo. encuadre cercano, camera at eye level. no text. no ui.`
`Veo 3.1:` `Se quita el audífono con dos dedos y lo apoya en la mesa de luz. La cámara acompaña el gesto con un travelling corto, de la oreja a la mesa de luz. sin pies en cuadro.`

**AUD3 · el estuche que se cierra**
`Nanobanana Pro:` `ugc, iphone shot. Plano detalle de un estuche rígido de audífono ABIERTO sobre la mesa del comedor, con el aparato beige adentro y una mano de hombre apoyada sobre la tapa levantada. Al costado, fuera de foco, un frasco gotero ámbar. Sin cara en cuadro. plano detalle, luz de tarde. no text. no ui.`
`Veo 3.1:` `La mano baja la tapa, el broche cierra con un click seco y después empuja el estuche fuera de cuadro; el frasco gotero queda solo sobre la mesa. La cámara desciende unos centímetros y se queda con el frasco. sin pies en cuadro.`

**AUD4 · el montón de blísteres gastados**
`Nanobanana Pro:` `ugc, iphone shot. Macro de un montón de blísteres de pilas botón para audífono, todos vacíos y amontonados sobre una mesa de madera; al lado, un blíster nuevo sin abrir con el dedo de un hombre apoyado encima. Sin cara en cuadro. macro, luz fría de cocina. no text. no ui.`
`Veo 3.1:` `El dedo empuja una pila del blíster nuevo hasta sacarla y la deja caer arriba del montón de vacíos. La cámara orbita muy poco alrededor del montón. sin pies en cuadro.`

**AUD5 · el fajo de facturas que cae**
`Nanobanana Pro:` `ugc, iphone shot. Plano cenital de la mesa del comedor casi vacía, con un fajo grueso de presupuestos y tickets impresos sostenido en el aire por la mano de un hombre, a un palmo de la madera. Los papeles se ven impresos pero el texto queda ilegible, sin ninguna palabra reconocible. Sin cara en cuadro. plano cenital, luz de mañana. no ui.`
`Veo 3.1:` `La mano suelta el fajo de golpe y los papeles caen sobre la mesa y se desparraman. La cámara se mantiene cenital y fija. sin pies en cuadro.`

**AUD6 · adentro del cajón, desde arriba**
`Nanobanana Pro:` `ugc, iphone shot. Plano cenital mirando directo hacia adentro de un cajón de cómoda abierto, encuadrando solo el interior del cajón de borde a borde. Adentro, apoyados sobre un papel de forro viejo: un estuche de audífono cerrado, un par de tapones de goma amarillos, un frasco chico de pastillas para dormir y un cable enrollado. Entrando por arriba del cuadro, la mano de un hombre sostiene un segundo estuche de audífono a un palmo de altura, quieta. Sin cara en cuadro. plano cenital, luz cálida de tarde entrando de costado. El texto del frasco queda ilegible, sin ninguna palabra reconocible. no ui.`
`Veo 3.1:` `La mano suelta el estuche, que cae adentro del cajón encima de las otras cosas y queda ahí. La cámara se mantiene cenital y fija, mirando dentro del cajón. sin pies en cuadro.`

> **Cambió el plano, no la idea** (Leandro, 2026-08-05): el 3/4 de la cómoda con la mano en el
> tirador salía mal —el interior queda oscuro y la geometría del mueble se deforma—. El cenital
> **hacia adentro del cajón** es un plano plano y gráfico, como el del fajo de facturas: se lee
> todo lo que hay, y el gesto de **soltar el estuche encima del montón** dice *«ahí terminó»*.

**AUD7 · el mostrador con un solo folleto**
`Nanobanana Pro:` `ugc, iphone shot. Plano detalle de un mostrador de consultorio completamente vacío, con un único folleto de audífonos apoyado en el medio y la mano de un hombre apoyada al lado, quieta. El folleto muestra la foto de un audífono retroauricular y el texto queda ilegible, sin ninguna palabra reconocible. Sala de espera desenfocada al fondo. Sin cara en cuadro. plano detalle, luz fría de tubo. no ui.`
`Veo 3.1:` `La mano agarra el folleto y sale de cuadro con él; el mostrador queda vacío y así se queda. La cámara se mantiene fija sobre el mostrador. sin pies en cuadro.`

> **Es lo único que le dieron**, y por eso el mostrador queda pelado. Un folleto solo sobre una
> mesa llena no dice nada; el vacío que deja, sí.

## Familia OÍDO 3D — son el cuerpo entero del creativo 6

> **Los siete planos del c6 son b-roll**, no a-roll: es 3D con voz en off y nadie modula la boca en
> cuadro [[vo-nunca-en-video]]. **OID1 es la madre y las otras seis son derivadas de su IMAGEN** —
> nunca un prompt nuevo desde cero, o el oído 3D cambia de forma de un plano al otro.
> **Generar OID1 primero**, y recién después las derivadas.

**OID1 (madre) · el oído en corte, con el audífono puesto**
`Nanobanana Pro:` `Render 3D médico de un corte de oído humano visto de perfil, limpio y realista, sobre fondo oscuro con luz dorada suave. En la entrada del canal, un audífono retroauricular beige puesto. Se ve el canal, el tímpano y, al fondo, la caracola del oído interno. Nadie en cuadro. plano medio del corte, cámara a la altura del canal, sujeto centrado. no text. no ui.`
`Veo 3.1:` `La cámara hace un push-in muy lento hacia la entrada del canal; el corte se mantiene quieto y solo cambia la profundidad.`

**OID2 (derivada ← OID1) · el sonido que entra y frena**
`Nanobanana Pro:` `Sobre «OID1»: el MISMO corte de oído, misma luz y mismo encuadre, ahora con ondas de sonido claras naciendo en el audífono y entrando por el canal.`
`Veo 3.1:` `Las ondas avanzan por el canal y se frenan contra el tímpano, sin pasar más allá. La cámara las sigue hacia adentro con un travelling corto.`

**OID3 (derivada ← OID1) · el viaje hasta la caracola**
`Nanobanana Pro:` `Sobre «OID1»: el MISMO oído, misma luz, ahora encuadrando la caracola del oído interno, del tamaño de una arveja, aislada y sin el audífono a la vista.`
`Veo 3.1:` `La cámara hace un push-in continuo hacia la caracola, que se mantiene quieta en el centro del cuadro.`

**OID4 (derivada ← OID3) · los conductos finos, con poca sangre**
`Nanobanana Pro:` `Sobre «OID3»: la MISMA caracola, misma luz, ahora rodeada de conductos finísimos con muy poco flujo rojo adentro y la superficie de la caracola apagada.`
`Veo 3.1:` `El poco flujo rojo avanza a duras penas por los conductos, casi detenido. La cámara orbita despacio alrededor de la caracola.`

**OID5 (derivada ← OID4) · la queja**
`Nanobanana Pro:` `Sobre «OID4»: la MISMA caracola con los conductos casi secos, misma luz, y un punto de luz tenue encendido en su interior.`
`Veo 3.1:` `El punto de luz late de manera repetida y cansada, como una alarma que nadie atiende. La cámara se mantiene fija y el pulso es lo único que se mueve.`

**OID6 (derivada ← OID1) · el oído a oscuras, sin el aparato**
`Nanobanana Pro:` `Sobre «OID1»: el MISMO corte de oído, mismo encuadre, ahora SIN el audífono en la entrada del canal y con la luz bajada a penumbra azulada; el único punto luminoso es el que sale de la caracola al fondo.`
`Veo 3.1:` `El punto luminoso del fondo late despacio en la penumbra. La cámara retrocede muy lentamente.`

**OID7 (derivada ← OID4) · la sangre que vuelve a entrar**
`Nanobanana Pro:` `Sobre «OID4»: los MISMOS conductos finos alrededor de la caracola, misma luz, ahora llenos de flujo rojo parejo y con la superficie de la caracola recuperando brillo.`
`Veo 3.1:` `El flujo rojo corre lleno y continuo por los conductos y el brillo de la caracola va subiendo. La cámara hace un push-in suave sobre los conductos.`

## Familia ETIQUETA Y ENVÍO — el creativo 8

**ETI1 · girar el frasco**
`Nanobanana Pro:` `ugc, iphone shot. Plano cercano de dos manos de hombre sobre la mesa del comedor sosteniendo un frasco gotero ámbar con la etiqueta de ADELANTE hacia la cámara, quietas. En esa etiqueta se lee «MENTRA LABS» y debajo, más chico, «Gotas sublinguales». Sin cara en cuadro. plano cercano, luz de ventana. texto solo en español, nunca traducir al inglés. no ui.`
`Veo 3.1:` `Las manos giran el frasco hasta dejar la etiqueta de atrás enfrentada a la cámara. Las dos etiquetas ya están escritas en el primer cuadro y no cambian. La cámara acompaña el giro con un arco corto. sin pies en cuadro.`

**ETI2 · el dedo que recorre la lista hasta el Ginkgo**
`Nanobanana Pro:` `ugc, iphone shot. Macro de la etiqueta trasera de un frasco gotero ámbar, con el dedo de un hombre apoyado en el borde de abajo de la etiqueta, debajo del último renglón, quieto. Arriba dice «INGREDIENTES» y debajo, en columna, con letra chica pero perfectamente legible y EN ESTE ORDEN: «Ginkgo Biloba 120 mg», «L-Teanina 200 mg», «Hesperidina 80 mg», «Fosfatidilserina liposomal 50 mg», «Zinc picolinato 15 mg», «Vitamina B12 1000 mcg», «Ácido Fólico 400 mcg». Sin cara en cuadro. macro, luz pareja. texto solo en español y exactamente el de esa lista, nunca traducir al inglés ni inventar otros ingredientes. no ui.`
`Veo 3.1:` `El dedo sube despacio recorriendo la lista y se detiene sobre el primer renglón, el del Ginkgo Biloba. La etiqueta ya está escrita en el primer cuadro y NO cambia: el dedo solo recorre y señala, nunca escribe. La cámara hace un push-in lento sobre el dedo. sin pies en cuadro.`

> **Los siete activos van escritos, con su dosis y en el orden real** ([[marcas]]): si el prompt
> dice «lista de ingredientes legible» a secas, el motor **inventa** los ingredientes y queda un
> frasco de otra marca. Y el Ginkgo tiene que ir **primero**, porque el bloque dice *«Ginkgo,
> primero en la lista»* — por eso el dedo sube y frena ahí.

**LOG1 · la caja que se abre**
`Nanobanana Pro:` `ugc, iphone shot. Plano cenital de una caja de cartón chica cerrada sobre la mesa del comedor, con una etiqueta de correo pegada arriba y las dos manos de un hombre apoyadas en los bordes de la tapa. Sin cara en cuadro. plano cenital, luz de tarde. no text. no ui.`
`Veo 3.1:` `Las manos abren la solapa de un tirón y adentro aparece el frasco gotero envuelto en papel. La cámara desciende unos centímetros hacia la caja abierta. sin pies en cuadro.`

**LOG2 · el seguimiento en el teléfono**
`Nanobanana Pro:` `ugc, iphone shot. Plano cercano de la mano de un hombre de unos 50 años sosteniendo un teléfono en la cocina. En la pantalla, una página de seguimiento de envío donde se lee arriba «TU PEDIDO ESTÁ EN CAMINO» y debajo, en lista, «Preparado», «Despachado» y «En reparto», con los dos primeros tildados. La otra mano apoyada sobre la mesada y la cara fuera de foco al fondo, MIRANDO LA PANTALLA, nunca a cámara. plano cercano, luz de mañana. texto solo en español y exactamente ese, nunca traducir al inglés. no ui.`
`Veo 3.1:` `El pulgar desliza la pantalla hacia arriba una sola vez. La cámara hace un tilt corto del teléfono hacia la cara desenfocada. sin pies en cuadro.`

## Familia ESCENARIO

**DOR1 · el velador que se apaga**
`Nanobanana Pro:` `ugc, iphone shot. Plano general de un dormitorio de matrimonio de noche visto desde los pies de la cama, con un velador encendido sobre la mesa de luz y un audífono beige apoyado al lado. Nadie en cuadro. plano general, cámara fija a la altura de la cama. no text. no ui.`
`Veo 3.1:` `El velador se apaga y la pieza queda en penumbra azul. La cámara se mantiene fija: el apagón es lo único que cambia.`

**MER1 · la mesa de la merienda** — ⚠ **HUÉRFANO desde el 2026-08-05.** Era del c9, que dejó de
ser la merienda y pasó a ser un talking-head en el garaje. **Está generado y en el banco
(`r35-MER1_mesa-merienda.mp4`) sin pieza que lo use.** No se genera de nuevo; queda disponible
para cualquier creativo futuro que necesite una sobremesa.
`Nanobanana Pro:` `ugc, iphone shot. Plano cenital de una mesa de comedor de casa argentina a media tarde, con dos tazas servidas, una tetera, facturas en un plato y un mantel claro. Tres pares de manos apoyadas alrededor de la mesa. Sin caras en cuadro. plano cenital, luz cálida de ventana. no text. no ui.`
`Veo 3.1:` `Una de las manos acerca su taza y otra parte una factura por la mitad. La cámara hace un travelling lateral muy corto sobre la mesa. sin pies en cuadro.`

## Del banco (no se generan)

Producto y ginkgo salen de `MENTRALABS B-ROLL/`, tomando **solo los `[sin usar]`** de
`banco.py buscar`. Se necesitan: **frasco/gotero** para los cierres del 1, 3, 7 y 10, y **hoja de
ginkgo** para el 7. Ninguno que ya se haya usado en otra renovación.

---

# LOS 10 CREATIVOS

| Creativo | Imágenes de a-roll | Base |
|---|---|---|
| 1 · la prueba de esta noche | **1** — Hombre del dormitorio | talking-head |
| 2 · el aguinaldo | **1** — Hombre de la mesa | talking-head |
| 3 · lo que no decimos | **1** — Audiólogo del consultorio | dualcast |
| 4 · el pizarrón de los tachados | **5** — 4 pizarras + 1 de producto | pizarra |
| 5 · las cuatro preguntas | **1** — Hombre del living | dualcast |
| 6 · lo que pasa adentro | **1** — el otorrino, **solo para la voz** (se tira el video) | animado |
| 7 · un solo activo | **1** — Hombre de la cocina | talking-head |
| 8 · la etiqueta | **1** — el que narra, **solo para la voz** (o ElevenLabs) | faceless |
| 9 · no fue la plata | **1** — Hombre del garaje | talking-head |
| 10 · la otra pregunta | **1** — Hombre de la vereda | talking-head |

---

## 1 · Hombre 52 — la prueba de esta noche

### ▸ Imagen **Hombre del dormitorio** (madre) — la única del creativo

`Nanobanana Pro:` `ugc, iphone selfie shot. Hombre argentino de 52 años, pelo corto entrecano y cara afeitada, remera lisa gris de dormir, SENTADO en el borde de su cama de noche, con la mesa de luz y un velador encendido detrás, MIRANDO A CÁMARA. Tiene el audífono beige entre los dedos de la mano libre, a la altura del pecho. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz cálida de velador. no text. no ui. no blur.`

▸ **a-roll: Hombre del dormitorio**
**[HOOK]** `[UGC, MALE, 52, ARGENTINIAN.] Audioline: "Sacate el audífono esta noche y fijate si el ruido sigue. Tengo cincuenta y dos e hice esa prueba hace un mes en mi propia pieza. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del dormitorio**
**[LA PRUEBA]** `[UGC, MALE, 52, ARGENTINIAN.] Audioline: "Apagá todo y hacé silencio un rato: sin tele, sin ventilador y sin el aire prendido. Si el pitido sigue ahí igual, el problema viene de otro lado. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del dormitorio**
**[EL APARATO]** `[UGC, MALE, 52, ARGENTINIAN.] Audioline: "El audífono solo te sube el ruido de afuera, y se lo descarga a un oído que ya viene mal. El pitido con eso no te baja: te sube más. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del dormitorio**
**[ADENTRO]** `[UGC, MALE, 52, ARGENTINIAN.] Audioline: "Adentro del oído es la cosa. Pasa que ahí llega poca sangre, y cuando a esa parte del oído le llega poca, empieza a hacer ruido sola. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del dormitorio**
**[EL GINKGO]** `[UGC, MALE, 52, ARGENTINIAN.] Audioline: "El Ginkgo ayuda a que la sangre sí llegue hasta ahí adentro. La B12 va por otro lado: trabaja el nervio, que es el cable que lleva el sonido. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del dormitorio**
**[OFERTA]** `[UGC, MALE, 52, ARGENTINIAN.] Audioline: "Son treinta gotas por día, quince a la mañana y quince a la noche. Se ponen debajo de la lengua y se esperan unos segunditos antes de tragar. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del dormitorio**
**[CTA]** `[UGC, MALE, 52, ARGENTINIAN.] Audioline: "Hacé la prueba esta noche, y si el ruido te sigue, mirá acá abajo. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> **B-roll del 1:** AUD2 en `[HOOK]` · DOR1 en `[LA PRUEBA]` · AUD1 en `[EL APARATO]` ·
> OID4 en `[ADENTRO]` · OID7 en `[EL GINKGO]` · producto del banco en `[OFERTA]`.

---

## 2 · Hombre 53 — el aguinaldo

### ▸ Imagen **Hombre de la mesa** (madre) — la única del creativo

`Nanobanana Pro:` `ugc, iphone tripod shot. Hombre argentino de 53 años, pelo canoso peinado al costado y bigote fino, camisa celeste arremangada, SENTADO a la mesa del comedor de su casa, con un aparador de madera y una ventana desenfocada detrás, MIRANDO A CÁMARA. Sobre la mesa, delante suyo, un papel de presupuesto y un estuche rígido de audífono; tiene las dos manos apoyadas a los costados del papel. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz de mañana por la ventana. no text. no ui. no blur.`

> **El papel y el estuche tienen que estar en el primer frame:** son la cuenta de la que habla.

▸ **a-roll: Hombre de la mesa**
**[HOOK]** `[UGC, MALE, 53, ARGENTINIAN.] Audioline: "Puse un aguinaldo entero en audífonos. Tengo cincuenta y tres y el pitido de la noche está exactamente igual que el día que los compré. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la mesa**
**[LA CUENTA]** `[UGC, MALE, 53, ARGENTINIAN.] Audioline: "Te hago la cuenta completa: el aparato, el molde a medida, las pilas cada dos semanas y tres consultas más para que me lo calibraran bien. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la mesa**
**[LO QUE COMPRÉ]** `[UGC, MALE, 53, ARGENTINIAN.] Audioline: "Y lo que compré fue escuchar más fuerte. Escuchar más fuerte no es lo mismo que dejar de escuchar el pitido, son dos cosas distintas. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la mesa**
**[NADIE ME LAS SEPARÓ]** `[UGC, MALE, 53, ARGENTINIAN.] Audioline: "Nadie me separó esas dos cosas en el consultorio. Yo entré preguntando por el ruido que escucho y salí con un aparato para la sordera. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la mesa**
**[ADENTRO]** `[UGC, MALE, 53, ARGENTINIAN.] Audioline: "La cosa está adentro del oído. Ahí llega poca sangre, y por eso te suena igual aunque tengas el aparato bien puesto y bien calibrado. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la mesa**
**[OFERTA]** `[UGC, MALE, 53, ARGENTINIAN.] Audioline: "Lo que ayuda a que esa sangre llegue hasta ahí adentro es el Ginkgo. Son treinta gotas por día, quince a la mañana y quince a la noche. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la mesa**
**[CTA]** `[UGC, MALE, 53, ARGENTINIAN.] Audioline: "Fijate acá abajo qué es lo que sí apunta adentro del oído. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> **B-roll del 2:** AUD5 en `[LA CUENTA]` · AUD4 en `[LA CUENTA]` · AUD3 en `[LO QUE COMPRÉ]` ·
> OID4 en `[ADENTRO]` · producto del banco en `[OFERTA]`.

---

## 3 · Audiólogo 46 — lo que no decimos

### ▸ Imagen **Audiólogo del consultorio** (madre) — la única del creativo

`Nanobanana Pro:` `ugc, iphone tripod shot. Hombre argentino de 46 años, pelo oscuro corto y barba prolija, ambo celeste claro, SENTADO en su escritorio de consultorio de audiología, con una lámina anatómica del oído en la pared y un audiómetro desenfocado detrás, MIRANDO HACIA FUERA DE CUADRO A SU DERECHA, a alguien que no se ve. Tiene un audífono beige apoyado entre los dedos de una mano, sobre el escritorio. close-up framing, head and shoulders fill the frame, high-angle camera, subject centred, luz fría de tubo y una lámpara de escritorio encendida. no text. no ui. no blur.`

> **La lámina de atrás es ANATÓMICA porque el lugar es un consultorio**: corte del oído con la
> caracola y los conductos rotulados. Nunca conceptual ni de texto [[formato-autoridad-poster]].
> **Va en `high-angle camera`**: mira fuera de cuadro, no al lente.

▸ **a-roll: Audiólogo del consultorio**
**[HOOK]** `[UGC, MALE, 46, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync) DICE: "Sos audiólogo. ¿Qué es lo que no le dicen al paciente?" hombre argentino de 46 años(perfect lipsync): "Que el audífono no toca el pitido. Eso, en el consultorio, no se lo decimos casi nunca. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 46 NO-TALKING.`

▸ **a-roll: Audiólogo del consultorio**
**[POR QUÉ IGUAL]** `[UGC, MALE, 46, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync): "¿Y por qué se lo venden igual?" hombre argentino de 46 años(perfect lipsync): "Porque el tipo entra pidiendo escuchar mejor y eso el aparato lo da. Nadie vuelve a preguntarle cómo le quedó el ruido. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 46 NO-TALKING.`

▸ **a-roll: Audiólogo del consultorio**
**[SON DOS COSAS]** `[UGC, MALE, 46, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync): "¿Y cómo le queda?" hombre argentino de 46 años(perfect lipsync): "A muchos, peor. Le estás mandando más sonido a la parte del oído que ya estaba sufriendo, y esa parte se queja más fuerte. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 46 NO-TALKING.`

▸ **a-roll: Audiólogo del consultorio**
**[ADENTRO]** `[UGC, MALE, 46, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync): "¿Y qué pasa ahí adentro?" hombre argentino de 46 años(perfect lipsync): "Que llega poca sangre. Cuando a esa parte le llega poca, se queja, y esa queja es el ruido que vos escuchás de noche. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 46 NO-TALKING.`

▸ **a-roll: Audiólogo del consultorio**
**[EL GINKGO]** `[UGC, MALE, 46, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync): "¿Y eso se puede trabajar?" hombre argentino de 46 años(perfect lipsync): "Con Ginkgo, que ayuda a que la sangre llegue hasta esa parte. Y con B12, que le da una mano al nervio del oído. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 46 NO-TALKING.`

▸ **a-roll: Audiólogo del consultorio**
**[OFERTA]** `[UGC, MALE, 46, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync): "¿Y a alguien que ya gastó, qué le decís?" hombre argentino de 46 años(perfect lipsync): "Que vuelva, y que esta vez pregunte por el ruido, no por la sordera. Es otra pregunta. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 46 NO-TALKING.`

> **B-roll del 3:** AUD1 en `[HOOK]` · AUD7 en `[POR QUÉ IGUAL]` · OID2 en `[SON DOS COSAS]` ·
> OID4 en `[ADENTRO]` · OID7 en `[EL GINKGO]` · producto del banco en `[OFERTA]`.

---

## 4 · Fonoaudiólogo 45 — el pizarrón de los tachados

> **7 clips, cámara ESTÁTICA, SIN b-roll, subs a `mv 470`.** La pizarra va siempre **detrás** del
> que habla, y el dibujo **avanza de una imagen a la otra**: lo que pasa durante el clip lo hace
> Veo, pero cada bloque abre con la pizarra en el estado que le toca.
> **El dibujo es un MAPA, no un texto:** rótulos sueltos de 1 a 3 palabras, máximo cinco por
> pizarra. El árbol de vasos de R29 y el río de R32 no se tocan.

### ▸ Imagen **Pizarra 1 · las tres cosas escritas** (madre)

`Nanobanana Pro:` `ugc, iphone tripod shot. Hombre argentino de 45 años, pelo oscuro corto y anteojos de marco fino, ambo verde agua, PARADO de costado delante de un pizarrón verde de tiza grande, MIRANDO A CÁMARA, con un fibrón blanco en la mano derecha a la altura del pecho. En el pizarrón, escrito a mano con letra despareja, el título «QUÉ APUNTA ADÓNDE» arriba y debajo, en columna, tres dibujos simples con su rótulo: un audífono con la palabra «AUDÍFONO», un ventilador con la palabra «RUIDO BLANCO» y una pastilla con la palabra «PASTILLA». El lado derecho del pizarrón está vacío. medium shot, camera at eye level, subject centred, luz pareja de aula. no text overlay. no ui. no blur.`

▸ **a-roll: Pizarra 1**
**[HOOK]** `[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Hay tres cosas que no apuntan ahí. Te las tacho de una en el pizarrón y después te dibujo al lado la única que sí apunta al lugar. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

### ▸ Imagen **Pizarra 2 · el audífono tachado** (derivada ← Pizarra 1)

`Nanobanana Pro:` `Sobre «Pizarra 1»: el MISMO hombre, mismo ambo, misma pose y mismo pizarrón, con el dibujo del audífono ahora TACHADO con una cruz de fibrón blanco. Los otros dos dibujos siguen sin tachar y el lado derecho sigue vacío. Mismo encuadre, misma luz. no text overlay. no ui. no blur.`

▸ **a-roll: Pizarra 2**
**[TACHO UNO]** `[UGC, MALE, 45, ARGENTINIAN.] Audioline: "El audífono. Agarra todo lo que suena afuera y se lo manda entero a un oído que ya está cansado. El pitido con eso no baja, crece. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

### ▸ Imagen **Pizarra 3 · los tres tachados** (derivada ← Pizarra 1)

`Nanobanana Pro:` `Sobre «Pizarra 1»: el MISMO hombre, mismo ambo, misma pose y mismo pizarrón, con los TRES dibujos tachados con cruces de fibrón blanco. El lado derecho del pizarrón sigue vacío. Mismo encuadre, misma luz. no text overlay. no ui. no blur.`

▸ **a-roll: Pizarra 3**
**[TACHO DOS]** `[UGC, MALE, 45, ARGENTINIAN.] Audioline: "El ruido blanco, el ventilador, la radio bajita. Eso lo tapa un rato nomás, y cuando lo apagás vuelve igual o más fuerte que antes. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Pizarra 3** *(repetida)*
**[TACHO TRES]** `[UGC, MALE, 45, ARGENTINIAN.] Audioline: "La pastilla para dormir. Te duerme a vos, no le baja el volumen al ruido. Al otro día está esperándote igual, y encima te levantás pesado. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

### ▸ Imagen **Pizarra 4 · la cuarta vía dibujada** (derivada ← Pizarra 3)

`Nanobanana Pro:` `Sobre «Pizarra 3»: el MISMO hombre, mismo ambo, mismo pizarrón con los tres dibujos tachados, y ahora en el lado derecho, antes vacío, un dibujo nuevo a mano: un corte simple de oído con unos conductos finos entrando, y al lado el rótulo «POCA SANGRE». Una flecha une los conductos con el oído. Mismo encuadre, misma luz. no text overlay. no ui. no blur.`

▸ **a-roll: Pizarra 4**
**[LA CUARTA]** `[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Acá al lado está la cuarta. Adentro del oído llega poca sangre, y esa parte, mal alimentada, empieza a sonar sola aunque afuera no haya nada. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Pizarra 4** *(repetida)*
**[EL GINKGO]** `[UGC, MALE, 45, ARGENTINIAN.] Audioline: "El Ginkgo destapa el paso de la sangre hasta esa parte del oído. Es lo más estudiado que hay para ahí, y se usa hace treinta años. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

### ▸ Imagen **Él con el frasco** (derivada ← Pizarra 1)

`Nanobanana Pro:` `Sobre «Pizarra 1»: el MISMO hombre, mismo ambo, ahora SIN el fibrón y sosteniendo un frasco gotero ámbar con las dos manos a la altura del pecho, MIRANDO A CÁMARA, con el pizarrón desenfocado detrás. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, misma luz de aula. no text overlay. no ui. no blur.`

▸ **a-roll: Él con el frasco**
**[OFERTA]** `[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Treinta gotas por día, quince a la mañana y quince a la noche. Van debajo de la lengua, y por ahí entran mucho más rápido al cuerpo. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

---

## 5 · Hombre 50 — las cuatro preguntas

### ▸ Imagen **Hombre del living** (madre) — la única del creativo

`Nanobanana Pro:` `ugc, iphone tripod shot. Hombre argentino de 50 años, pelo castaño con canas en las sienes y cara redonda, buzo gris liso, SENTADO en el sillón de su living con una biblioteca baja y una lámpara de pie desenfocadas detrás, MIRANDO HACIA FUERA DE CUADRO A SU IZQUIERDA, a alguien que no se ve. Tiene el audífono beige apoyado en la palma abierta, sobre la rodilla. close-up framing, head and shoulders fill the frame, high-angle camera, subject centred, luz de tarde por la ventana lateral. no text. no ui. no blur.`

> **`high-angle camera`**: le contesta a la voz en off, no mira al lente.

▸ **a-roll: Hombre del living**
**[HOOK]** `[UGC, MALE, 50, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync) DICE: "Tengo cuatro preguntas y son de sí o no. ¿Escuchás el pitido más fuerte de noche?" hombre argentino de 50 años(perfect lipsync): "Sí, siempre. Tengo cincuenta y ya me lo conozco de memoria. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 50 NO-TALKING.`

▸ **a-roll: Hombre del living**
**[DOS]** `[UGC, MALE, 50, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync): "¿Te cuesta quedarte dormido?" hombre argentino de 50 años(perfect lipsync): "Una hora dando vueltas, mínimo. Y eso que me saco el aparato y apago todo lo que haga ruido en la casa. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 50 NO-TALKING.`

▸ **a-roll: Hombre del living**
**[TRES]** `[UGC, MALE, 50, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync): "¿Terminás el día cansado de estar escuchando?" hombre argentino de 50 años(perfect lipsync): "Cansado de la cabeza. Es estar atento todo el día a algo que no para nunca, ni un minuto. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 50 NO-TALKING.`

▸ **a-roll: Hombre del living**
**[CUATRO]** `[UGC, MALE, 50, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync): "¿Te dijeron alguna vez que era la edad?" hombre argentino de 50 años(perfect lipsync): "Me lo dijeron dos veces, y las dos veces me fui del consultorio con un aparato nuevo puesto. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 50 NO-TALKING.`

▸ **a-roll: Hombre del living**
**[EL RECUENTO]** `[UGC, MALE, 50, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync): "Cuatro de cuatro, y ninguna de esas cuatro cosas la arregla un audífono." hombre argentino de 50 años(perfect lipsync): "Eso nadie me lo había explicado nunca de esa manera. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 50 NO-TALKING.`

▸ **a-roll: Hombre del living**
**[ADENTRO]** `[UGC, MALE, 50, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync): "El aparato sube lo de afuera. Lo tuyo está adentro, donde llega poca sangre." hombre argentino de 50 años(perfect lipsync): "¿Y a esa parte de adentro se le puede hacer algo? Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 50 NO-TALKING.`

▸ **a-roll: Hombre del living**
**[OFERTA]** `[UGC, MALE, 50, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync): "El Ginkgo ayuda a que llegue: treinta gotas por día, quince a la mañana y quince a la noche." hombre argentino de 50 años(perfect lipsync): "Si contestaste que sí a tres, fijate acá abajo. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 50 NO-TALKING.`

> **B-roll del 5:** AUD1 en `[TRES]` · OID4 en `[ADENTRO]` · producto del banco en `[OFERTA]`.

---

## 6 · Otorrino 48 — lo que pasa adentro

> **Es 3D con voz en off: los siete planos son B-ROLL** (OID1 a OID7, arriba). De este clip de
> avatar se usa **solo el .mp3** [[vo-nunca-en-video]], pero la imagen hace falta igual porque es
> de donde el motor saca la voz.

### ▸ Imagen **El otorrino que narra** (madre) — **solo para la voz, el video se descarta**

`Nanobanana Pro:` `ugc, iphone tripod shot. Hombre argentino de 48 años, pelo canoso corto y cara afeitada, ambo azul oscuro, SENTADO en su escritorio de consultorio, con estantes de libros desenfocados detrás, MIRANDO A CÁMARA. Tiene las dos manos apoyadas sobre el escritorio, sin nada en ellas. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz de lámpara de escritorio. no text. no ui. no blur.`

▸ **a-roll: El otorrino que narra**
**[HOOK]** `[UGC, MALE, 48, ARGENTINIAN.] Audioline: "Mirá lo que le pasa a un oído con el audífono puesto. Esto es lo que yo veo todos los días en el consultorio y casi nadie lo explica. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> **plano: OID1**

▸ **a-roll: El otorrino que narra**
**[LO QUE HACE EL APARATO]** `[UGC, MALE, 48, ARGENTINIAN.] Audioline: "El aparato agarra el sonido de la pieza y lo empuja para adentro más fuerte. Hasta acá llega, y hasta acá hace bien su trabajo. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> **plano: OID2**

▸ **a-roll: El otorrino que narra**
**[MÁS ADENTRO]** `[UGC, MALE, 48, ARGENTINIAN.] Audioline: "Pero el pitido no nace acá. Nace más atrás, en esta parte del oído que es del tamaño de una arveja y que no la toca ningún aparato. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> **plano: OID3**

▸ **a-roll: El otorrino que narra**
**[LA SANGRE]** `[UGC, MALE, 48, ARGENTINIAN.] Audioline: "A esa parte la alimentan unos conductos muy finos. Cuando por ahí pasa poca sangre, esa zona protesta, y la protesta es el pitido que vos escuchás. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> **planos: OID4 → OID5**

▸ **a-roll: El otorrino que narra**
**[POR ESO DE NOCHE]** `[UGC, MALE, 48, ARGENTINIAN.] Audioline: "Por eso de noche lo escuchás más fuerte: te sacás el aparato, apagás todo, y queda sonando lo único que nunca venía de afuera. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> **plano: OID6**

▸ **a-roll: El otorrino que narra**
**[EL GINKGO]** `[UGC, MALE, 48, ARGENTINIAN.] Audioline: "El Ginkgo empuja para que la sangre llegue hasta acá adentro. Y la B12 trabaja este nervio, que es el que le lleva el sonido al cerebro. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> **plano: OID7**

▸ **a-roll: El otorrino que narra**
**[OFERTA]** `[UGC, MALE, 48, ARGENTINIAN.] Audioline: "Abajo te dejo lo único que sí llega hasta esta parte de acá. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> **plano: producto del banco**

---

## 7 · Hombre 49 — un solo activo

### ▸ Imagen **Hombre de la cocina** (madre) — la única del creativo

`Nanobanana Pro:` `ugc, iphone selfie shot. Hombre argentino de 49 años, pelo oscuro corto y barba de tres días, remera azul lisa, PARADO apoyado contra la mesada de su cocina, MIRANDO A CÁMARA. Sobre la mesada, al lado suyo, un estuche de audífono abierto y un frasco gotero ámbar; tiene la mano libre apoyada en el borde de la mesada. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz de mañana por la ventana de atrás. no text. no ui. no blur.`

▸ **a-roll: Hombre de la cocina**
**[HOOK]** `[UGC, MALE, 49, ARGENTINIAN.] Audioline: "Hace tres semanas que se me achicó el pitido. Y fue con un solo activo, así que te cuento cuál es y por qué me importó ese. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la cocina**
**[EL GINKGO]** `[UGC, MALE, 49, ARGENTINIAN.] Audioline: "Se llama Ginkgo. Es una hoja, se usa hace treinta años en Europa, y es lo más estudiado que hay para la parte de adentro del oído. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la cocina**
**[QUÉ HACE]** `[UGC, MALE, 49, ARGENTINIAN.] Audioline: "Lo que hace es ayudar a que la sangre llegue adentro del oído. Nada más que eso, pero justo eso era lo que a mí me estaba faltando. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la cocina**
**[LO QUE PROBÉ ANTES]** `[UGC, MALE, 49, ARGENTINIAN.] Audioline: "Yo antes probé con audífonos. El aparato me subió el mundo entero y el ruido mío quedó igual, porque el mío sale de adentro, no de afuera. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la cocina**
**[LO QUE CAMBIÓ]** `[UGC, MALE, 49, ARGENTINIAN.] Audioline: "A las dos semanas me empecé a dormir más rápido. A la tercera me pasó algo raro: estuve un buen rato sin acordarme del ruido. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la cocina**
**[EL REMATE]** `[UGC, MALE, 49, ARGENTINIAN.] Audioline: "Viene junto con otros activos, pero el que apunta ahí es este. Es lo primero que busco cuando doy vuelta un frasco y leo la etiqueta. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la cocina**
**[OFERTA]** `[UGC, MALE, 49, ARGENTINIAN.] Audioline: "Treinta gotas por día, quince a la mañana y quince a la noche. Y si vas a comprar, buscá la palabra Ginkgo en la etiqueta, acá abajo. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> **B-roll del 7:** hoja de ginkgo del banco en `[EL GINKGO]` · OID7 en `[QUÉ HACE]` ·
> AUD1 en `[LO QUE PROBÉ ANTES]` · ETI2 en `[EL REMATE]` · producto del banco en `[OFERTA]`.
> **MONO-ACTIVO:** ningún b-roll de otro activo en toda la pieza.

---

## 8 · Hombre 52 — la etiqueta

> **TALKING-HEAD, ya no faceless** (Leandro, 2026-08-05). El guión quedó igual: las siete líneas
> funcionan en primera persona a cámara y `[GIRAR EL FRASCO]` funciona **mejor** si él lo hace
> mientras habla. Lo que era el plano único pasa a ser **b-roll de apoyo**.
> **`ugc, iphone tripod shot`**, no selfie: manipula el frasco con las dos manos y necesita las dos
> libres ([[tipo-de-toma-declarado]]).
> **Es un AVATAR EXTRA** — los diez del brief ya están repartidos. Va de **52** y tiene que verse
> claramente distinto del 52 del c1: aquel es moreno, sin barba y en un dormitorio; este va canoso,
> con anteojos, **afuera, en el patio**.
> **El patio no es un capricho:** con la mesa del comedor el c8 quedaba **gemelo del c2** y el gate
> de variedad lo cortaba. Afuera cambia escenario, luz y prop de una sola vez.

### ▸ Imagen **Hombre de la etiqueta** (madre) — la única del creativo

`Nanobanana Pro:` `ugc, iphone tripod shot. Hombre argentino de 52 años, pelo canoso corto y anteojos de marco fino, camisa a cuadros arremangada, SENTADO a una mesa de patio en el fondo de su casa, con plantas y una pared de ladrillo desenfocadas detrás, MIRANDO A CÁMARA. Sobre la mesa, delante suyo, una caja de cartón chica abierta con papel de relleno adentro; tiene las dos manos sobre la mesa, la derecha levantada a la altura del pecho como sosteniendo algo chico. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz de tarde al aire libre. no text. no ui. no blur.`

> **El estuche del audífono está en el primer frame** —es lo que compró antes— y **el frasco no**:
> lo agrega Leandro con su imagen de referencia, por eso la mano derecha ya viene en posición de
> sostenerlo [[avatar-sin-gotero]].

▸ **a-roll: Hombre de la etiqueta**
**[HOOK]** `[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Les voy a ser sincero: pensé que me iban a estafar, pero menos mal que confié. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> b-roll de apoyo: **ETI1**

▸ **a-roll: Hombre de la etiqueta**
**[LO DE ANTES]** `[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Cuando compré el aparato no pregunté nada. Pagué, me lo puse, y recién en casa escuché que el pitido seguía sonando exactamente igual. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> b-roll de apoyo: **AUD3 → AUD1**

▸ **a-roll: Hombre de la etiqueta**
**[GIRAR EL FRASCO]** `[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Así que ahora hago esto: lo doy vuelta y leo lo de atrás antes de pagar nada. Ginkgo, primero en la lista de lo que trae adentro. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> b-roll de apoyo: **ETI2**

▸ **a-roll: Hombre de la etiqueta**
**[POR QUÉ ESE]** `[UGC, MALE, 50, ARGENTINIAN.] Audioline: "El aparato me subía el ruido de afuera. Esto trabaja al revés: adentro entra poca sangre, y el Ginkgo empuja para que entre más. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> b-roll de apoyo: **OID4 → OID7**

▸ **a-roll: Hombre de la etiqueta**
**[DE DÓNDE VINO]** `[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Lo pedí en la tienda oficial, me pasaron el seguimiento y llegó en cinco días. Sin vueltas, sin farmacia y sin salir de casa. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> b-roll de apoyo: **LOG2 → LOG1**

▸ **a-roll: Hombre de la etiqueta**
**[OFERTA]** `[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Treinta gotas por día, quince a la mañana y quince a la noche. No se tragan: se dejan un rato y entran directo. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> b-roll de apoyo: **producto del banco**

▸ **a-roll: Hombre de la etiqueta**
**[CTA]** `[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Abajo tenés más info. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> **plano: ETI1** *(segundo tramo del clip, otra parte del giro)*

---

## 9 · Hombre 51 — no fue la plata

> **Reemplaza a la merienda.** Lo que había eran tres personas en cuadro sin entrevistador, con un
> avatar extra fuera del brief y los dos hombres obligados a compartir plano porque con 51 y 47 el
> motor les daba el mismo timbre. Ahora es **una sola persona a cámara**, la forma más probada de
> la cuenta: **una imagen, siete bloques, cero complicaciones de reparto.**
> **`ugc, iphone selfie shot`**: se está filmando él, en su garaje, contando lo suyo — el registro
> lo pide y le deja una sola mano ocupada, que es lo que hay que declarar.

### ▸ Imagen **Hombre del garaje** (madre) — la única del creativo

`Nanobanana Pro:` `ugc, iphone selfie shot. Hombre argentino de 51 años, pelo canoso corto y bigote, buzo polar azul sobre remera, SENTADO en un banco alto delante de la mesa de trabajo de su garaje, con herramientas colgadas en un tablero de madera desenfocado detrás, MIRANDO A CÁMARA. Sobre la mesa, a su lado, un estuche rígido de audífono abierto y un papel doblado de la obra social; tiene la mano libre apoyada sobre la mesa de trabajo. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz fría de tubo del garaje. no text. no ui. no blur.`

> **El estuche y el papel están en el primer frame:** son las dos cosas de las que habla —el
> aparato y que se lo cubrieron— y no hace falta que las levante.

▸ **a-roll: Hombre del garaje**
**[HOOK]** `[UGC, MALE, 51, ARGENTINIAN.] Audioline: "La obra social me cubrió el audífono. Tengo cincuenta y uno, no me salió un peso, y de noche el pitido suena exactamente igual que antes. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> b-roll de apoyo: **AUD6** (el cajón cenital)

▸ **a-roll: Hombre del garaje**
**[NO FUE LA PLATA]** `[UGC, MALE, 51, ARGENTINIAN.] Audioline: "Y ahí entendí una cosa. Si esto fuera cuestión de plata, con el aparato gratis se me tendría que haber arreglado, y no se arregló. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del garaje**
**[DÓNDE VA EL APARATO]** `[UGC, MALE, 51, ARGENTINIAN.] Audioline: "El aparato trabaja en la puerta del oído: agarra lo que suena afuera y me lo mete más fuerte. Y mi ruido no está afuera. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> b-roll de apoyo: **AUD3** (el estuche que se cierra) — todavía falta generar.

▸ **a-roll: Hombre del garaje**
**[ADENTRO]** `[UGC, MALE, 51, ARGENTINIAN.] Audioline: "Está más adentro, en una zona que se queda sin suficiente sangre. Y cuando esa zona no recibe lo que necesita, arranca a sonar por su cuenta. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del garaje**
**[EL GINKGO]** `[UGC, MALE, 51, ARGENTINIAN.] Audioline: "El Ginkgo es lo que empuja la sangre hasta ahí. Y la B12 se ocupa del nervio auditivo, que es por donde el sonido termina llegando arriba. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del garaje**
**[OFERTA]** `[UGC, MALE, 51, ARGENTINIAN.] Audioline: "Treinta gotas por día, quince a la mañana y quince a la noche, debajo de la lengua. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> b-roll de apoyo: **producto del banco**

▸ **a-roll: Hombre del garaje**
**[CTA]** `[UGC, MALE, 51, ARGENTINIAN.] Audioline: "Si a vos también te lo cubrieron y seguís igual, mirá acá abajo. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

---

## 10 · Hombre 45 — la otra pregunta

### ▸ Imagen **Hombre de la sala de espera** (madre) — la única del creativo

`Nanobanana Pro:` `ugc, iphone selfie shot. Hombre argentino de 45 años, pelo oscuro corto y barba de tres días, campera liviana gris sobre remera, SENTADO en una silla de la sala de espera de un consultorio de barrio, con una hilera de sillas vacías y un dispenser de agua desenfocados detrás, MIRANDO A CÁMARA. Tiene un folleto doblado en la mano libre, apoyado sobre la pierna. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz fría de tubo. no text. no ui. no blur.`

> **Interior, no la vereda** (Leandro, 2026-08-05): el avatar hablando va **siempre en interior**
> —hogar, consultorio, oficina—, la calle es solo para b-roll [[avatar-no-calle-solo-broll]].
> Y la sala de espera es **donde pasa lo que cuenta**: es el lugar al que volvió a los tres meses.
> No choca con el consultorio del c3: aquel es el profesional en su escritorio, este es el paciente
> del otro lado de la puerta.

▸ **a-roll: Hombre de la sala de espera**
**[HOOK]** `[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Estoy acá en el consultorio porque ando con un problema del oído y no me deja dormir. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la sala de espera**
**[PREGUNTÉ MAL]** `[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Yo entré preguntando que tenía una molestia y me pasaron un audífono para sordos. Nadie me avisó que meterle más volumen a un oído así me dejaba el ruido peor. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la sala de espera**
**[LA OTRA PREGUNTA]** `[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Volví a los tres meses y ahora sí pregunté bien: ¿por qué me suena adentro? Porque parece que tengo una sirena de policía. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la sala de espera**
**[LA RESPUESTA]** `[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Ahí recién me lo explicaron: que en mi oído adentro circula poca sangre, y esa zona, cuando le falta sangre, intensifica el ruido exterior. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la sala de espera**
**[POR QUÉ NO LLEGABA]** `[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Ahora me quedó clarito por qué el audífono me empeoraba. O sea, nada que ver a lo que tenía que usar. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la sala de espera**
**[OFERTA]** `[UGC, MALE, 45, ARGENTINIAN.] Audioline: "El Ginkgo hace que entre más sangre justo ahí adentro, que era donde me faltaba. Treinta gotas por día, quince a la mañana y quince a la noche. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la sala de espera**
**[CTA]** `[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Abajo, si quieren, les dejo más info. Corte." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

> **B-roll del 10:** AUD7 en `[HOOK]` · AUD1 en `[PREGUNTÉ MAL]` · OID4 en `[LA RESPUESTA]` ·
> OID2 en `[POR QUÉ NO LLEGABA]` · producto del banco en `[OFERTA]`.
