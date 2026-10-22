# MENTRA — 3 creativos (2 Dualcast Q&A autoridad + 1 UGC single) · paquete completo

**Reparto:** C1 y C2 = **dualcast Q&A** (dos voces en la misma toma: voz en off pregunta no-lipsync + avatar responde
a cámara), autoridad con **póster anatómico** detrás. C3 = **UGC single**: una sola voz que responde una **pregunta
de Instagram** y desarrolla (sin voz en off).
Reglas de motor = `/ugc-avatar-prompts`; edición = `/ugc-aroll-ad`; b-roll = `/mentra-broll-choreo`.
Copy: sin cura, sin inglés (salvo podcast/link/pack), sin precios en VO, dolor indirecto por mecanismo,
y **siempre explicar fácil, sin vocabulario súper técnico**.

**Fonemas:** cada bloque con VO apunta a **105–112 fonemas SUMANDO pregunta + respuesta**; los bloques
avatar-solo, 105–112 él solo. Están calibrados por extensión (~26–30 palabras/bloque); **el conteo fino
de fonemas es el último QA** (skill `fonemas-rioplatense`) antes de generar.

**Cartel de autoridad (1 y 2):** en autoridad el póster de fondo es **anatómico** (oído interno / cóclea / capilares),
generado **con su título dentro de la imagen, en español** ("MICROCIRCULACIÓN AL OÍDO" / "ANATOMÍA DEL OÍDO INTERNO"),
agregando en el prompt la orden
`texto solo en español, nunca traducir al inglés`. El presentador lo señala en el bloque de mecanismo.
**Regla general:** cualquier palabra prompteada para una imagen (nanobanana pro / avatar) lleva esa misma
orden — el texto va en español y NUNCA se traduce al inglés.

**Caja de pregunta:** sticker de pregunta de Instagram sobre el bloque 1, mientras el avatar ESCUCHA
(reacción en cámara). El primer clip va **sin b-roll** (regla de cajas).

---

# CREATIVO 1 · AUTORIDAD OTORRINO + cartel detrás

**Avatar:** hombre argentino ~55, otorrino, consultorio. **VO:** mujer (paciente que pregunta).
**Caja de pregunta (bloque 1):** *"Doc, ¿el pitido se puede frenar o me tengo que resignar?"*
**Cadencia (tipo R4-C3):** VO habla en bloques 1·2·3·4·7·8 · avatar solo en 5·6.

**Prompt de avatar (imagen):**
`ugc, iphone shot. Hombre argentino de unos cincuenta y cinco años, pelo canoso corto, anteojos, camisa clínica celeste, sentado en un consultorio ordenado; en la pared detrás un póster anatómico del oído interno con vasos sanguíneos y el título "MICROCIRCULACIÓN AL OÍDO" arriba. Texto solo en español, nunca traducir al inglés. Mira a cámara. no ui.`
*(El póster lleva su título en español dentro de la imagen; lo señala en el bloque 2.)*

**Bloques:**

["UGC", "MALE", 55, "ARGENTINIAN".] Voz en off mujer argentina(no-lipsync): "Doc, el pitido se puede frenar o me tengo que resignar?" Hombre(perfect lipsync): "Resignarte es lo que más caro te sale, porque en la mayoría de los casos el zumbido no es una condena." Expresiones: Escucha atento y sereno, después responde con autoridad tranquila. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.

["UGC", "MALE", 55, "ARGENTINIAN".] Voz en off mujer argentina(no-lipsync): "Y qué es lo que falla adentro del oído?" Hombre(perfect lipsync): "El oído interno vive del riego de sangre, y cuando le llega menos de la que necesita, sus células empiezan a fallar." Expresiones: Asiente mientras escucha, luego explica con calma didáctica. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído. señala cartel de atrás.

["UGC", "MALE", 55, "ARGENTINIAN".] Voz en off mujer argentina(no-lipsync): "Y por eso aparece el pitido?" Hombre(perfect lipsync): "Claro, esas células quedan sin oxígeno y mandan una señal falsa que el cerebro termina escuchando como un zumbido constante." Expresiones: Escucha un instante y responde con seguridad pausada. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.

["UGC", "MALE", 55, "ARGENTINIAN".] Voz en off mujer argentina(no-lipsync): "Pero yo probé audífonos y no pasó nada." Hombre(perfect lipsync): "Es que el audífono sube el volumen de afuera, nunca toca el riego de adentro, por eso seguís escuchando lo mismo." Expresiones: Escucha comprensivo, después aclara con firmeza amable. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.

["UGC", "MALE", 55, "ARGENTINIAN".] Hombre(perfect lipsync): "Por eso la clave no está en amplificar el mundo, sino en devolverle sangre, calma y reparación al oído que dejó de recibirlas." Expresiones: Tono explicativo, convencido y sereno. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.

["UGC", "MALE", 55, "ARGENTINIAN".] Hombre(perfect lipsync): "Mentra Labs es un gotero sublingual con Ginkgo que abre la circulación, L-Teanina que calma el cortisol y vitamina B doce que repara el nervio auditivo." Expresiones: Presenta el producto con naturalidad y confianza clínica. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído. Mentra Labs siempre en mano.

["UGC", "MALE", 55, "ARGENTINIAN".] Voz en off mujer argentina(no-lipsync): "Y por qué en gotas bajo la lengua?" Hombre(perfect lipsync): "Porque así los activos entran directo al torrente, sin que el estómago los destruya como pasa con una cápsula común." Expresiones: Escucha y responde didáctico, seguro. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído. Mentra Labs siempre en mano.

["UGC", "MALE", 55, "ARGENTINIAN".] Voz en off mujer argentina(no-lipsync): "Y funciona de verdad?" Hombre(perfect lipsync): "No es magia, es pura fisiología. Tenés el link abajo, con sesenta días de garantía y devolución total si no notás cambios." Expresiones: Cierra con calma honesta y cercana. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído. Mentra Labs siempre en mano.

---

# CREATIVO 2 · AUTORIDAD FONOAUDIÓLOGA + cartel detrás

**Avatar:** mujer argentina ~40, fonoaudióloga, box de audiología. **VO:** hombre (paciente que pregunta).
**Caja de pregunta (bloque 1):** *"¿Por qué gasté en audífonos y el zumbido sigue igual?"*
**Cadencia (tipo R4-C3):** VO habla en bloques 1·2·3·4·7·8 · avatar solo en 5·6.

**Prompt de avatar (imagen):**
`ugc, iphone shot. Mujer argentina de unos cuarenta años, pelo recogido, ambo clínico, en un box de audiología con equipos; en la pared detrás un póster anatómico del oído interno y la cóclea con sus capilares, y el título "ANATOMÍA DEL OÍDO INTERNO" arriba. Texto solo en español, nunca traducir al inglés. Mira a cámara. no ui.`
*(El póster lleva su título en español dentro de la imagen; lo señala en el bloque 2.)*

**Bloques:**

["UGC", "FEMALE", 40, "ARGENTINIAN".] Voz en off hombre argentino(no-lipsync): "Por qué gasté en audífonos y el zumbido sigue igual?" Mujer(perfect lipsync): "Porque te dieron una solución para el problema equivocado, y esa es la parte que más frustra de todo esto." Expresiones: Escucha con empatía, luego responde clara y directa. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.

["UGC", "FEMALE", 40, "ARGENTINIAN".] Voz en off hombre argentino(no-lipsync): "Entonces para qué sirve el audífono?" Mujer(perfect lipsync): "Sirve para escuchar mejor lo de afuera, pero el pitido no viene de afuera, nace dentro de tu propio oído." Expresiones: Asiente y explica con seguridad amable. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído. señala cartel de atrás.

["UGC", "FEMALE", 40, "ARGENTINIAN".] Voz en off hombre argentino(no-lipsync): "Y de dónde nace exactamente?" Mujer(perfect lipsync): "De unos capilares finitos que alimentan la cóclea y se van cerrando con los años, dejando a esas células sin oxígeno." Expresiones: Escucha un momento y responde didáctica. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.

["UGC", "FEMALE", 40, "ARGENTINIAN".] Voz en off hombre argentino(no-lipsync): "Y ahí empieza el ruido?" Mujer(perfect lipsync): "Exacto, esas células con hambre de oxígeno disparan una señal fantasma, y el cerebro la interpreta como un zumbido constante." Expresiones: Escucha y responde con convicción, clara. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.

["UGC", "FEMALE", 40, "ARGENTINIAN".] Mujer(perfect lipsync): "Por eso, mientras solo amplifiques sonido, el fondo sigue intacto, y con el tiempo cuesta más seguir una charla con varias voces." Expresiones: Tono explicativo, sereno y firme. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.

["UGC", "FEMALE", 40, "ARGENTINIAN".] Mujer(perfect lipsync): "Mentra Labs suma Hesperidina que fortalece esos capilares, Zinc que baja la inflamación de adentro y Fosfatidilserina que protege las neuronas del nervio." Expresiones: Presenta los activos con naturalidad profesional. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído. Mentra Labs siempre en mano.

["UGC", "FEMALE", 40, "ARGENTINIAN".] Voz en off hombre argentino(no-lipsync): "Y cómo se toma?" Mujer(perfect lipsync): "Son dos o tres gotas bajo la lengua por día, sublinguales, así entran directo al torrente sin pasar por el estómago." Expresiones: Escucha y responde práctica, cercana. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído. Mentra Labs siempre en mano.

["UGC", "FEMALE", 40, "ARGENTINIAN".] Voz en off hombre argentino(no-lipsync): "Y hay respaldo de todo esto?" Mujer(perfect lipsync): "El Ginkgo para circulación es de los más estudiados que existen. Tenés el link abajo, con sesenta días de garantía." Expresiones: Cierra con confianza honesta. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído. Mentra Labs siempre en mano.

---

# CREATIVO 3 · UGC SINGLE — responde una pregunta de Instagram

**Avatar:** hombre argentino ~55, ex-trabajo con ruido, en su casa. **Una sola voz, sin voz en off**: responde una pregunta de Instagram y ahí desarrolla. **Lenguaje fácil, sin vocabulario técnico.**
Sin cartel: UGC íntimo, cámara en mano. **Caja de pregunta (hook):** sticker de pregunta de Instagram en pantalla → *"¿Qué hiciste para poder dormir con el pitido?"*

**Prompt de avatar (imagen):**
`ugc, iphone shot. Hombre argentino de unos cincuenta y cinco años, canas, remera casual, en el living de su casa con luz natural de ventana, sostiene el teléfono como para grabarse un video selfie. Mira a cámara. no text. no ui.`

**Bloques** (todos avatar, una sola voz — 105–112 fonemas cada uno):

["UGC", "MALE", 55, "ARGENTINIAN".] Hombre(perfect lipsync): "Me preguntan por acá qué hago para poder dormir con el pitido en los oídos, así que te cuento lo que a mí me funcionó." Expresiones: Arranca cercano, como respondiendo un mensaje a un amigo. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.

["UGC", "MALE", 55, "ARGENTINIAN".] Hombre(perfect lipsync): "Durante años, apenas apagaba la luz, ese zumbido era lo único que escuchaba, y así no había forma de agarrar el sueño." Expresiones: Tono honesto, recordando algo que lo tenía cansado. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.

["UGC", "MALE", 55, "ARGENTINIAN".] Hombre(perfect lipsync): "Un médico me lo explicó re fácil: de noche el cuerpo se acelera por el estrés, y el cerebro le sube el volumen al pitido." Expresiones: Explica simple, como quien al fin entendió el porqué. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.

["UGC", "MALE", 55, "ARGENTINIAN".] Hombre(perfect lipsync): "Y con los años, al oído le llega menos sangre de la que necesita, así que las gotas para dormir me tapaban el sueño, no el ruido." Expresiones: Sigue explicando tranquilo, con claridad. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.

["UGC", "MALE", 55, "ARGENTINIAN".] Hombre(perfect lipsync): "Ahí arranqué con Mentra Labs, unas gotitas abajo de la lengua con L-Teanina, que me baja esa aceleración de la noche, y Ginkgo, que le devuelve sangre al oído." Expresiones: Se entusiasma un poco al contar lo que le sirvió. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído. Mentra Labs siempre en mano.

["UGC", "MALE", 55, "ARGENTINIAN".] Hombre(perfect lipsync): "Como van bajo la lengua, entran derecho a la sangre sin que el estómago las arruine, que es lo que pasa con una pastilla común." Expresiones: Explica el detalle con naturalidad, convencido. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído. Mentra Labs siempre en mano.

["UGC", "MALE", 55, "ARGENTINIAN".] Hombre(perfect lipsync): "A las pocas semanas volví a dormir de un tirón. No te prometo un milagro, te dejo el link abajo, con sesenta días de garantía." Expresiones: Cierra sincero y cálido, mirando a cámara. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído. Mentra Labs siempre en mano.

---

# EDICIÓN (los 3) — deltas dualcast sobre /ugc-aroll-ad

1. **Spine:** concatenar los clips en orden (C1/C2 = 8 · C3 = 7). En **C1 y C2 NUNCA cortar la pausa interna pregunta→respuesta** (si el beat Q→A queda >0.8s, acortar a ~0.4s, no eliminar); el trim va solo en cabeza/cola. **C3 es una sola voz**: no hay pausa Q→A, solo trim de cabeza/cola de cada toma.
2. **Subs u7 karaoke** (mismo estilo/highlight naranja de casa, fs 134 · MarginV 470) — en C1/C2 sobre las DOS voces por igual. Fix dict antes del build: "L-Teanina, Ginkgo, Hesperidina, Fosfatidilserina, Zinc, Mentra".
3. **Caja de pregunta** (sticker IG): en C1/C2 sobre el bloque 1 mientras el avatar ESCUCHA; en **C3 la pregunta es de Instagram** y el avatar la responde de frente (queda en pantalla el arranque). Primer clip **sin b-roll**.
4. **B-roll** (`/mentra-broll-choreo` → `suggest_broll.py` sobre el transcript): nunca tapar al avatar mientras ESCUCHA la pregunta del hook; cutaways 0.3–0.4s antes de la keyword; **último b-roll = producto**; producto en la oración que nombra la marca (bloques 6 de C1/C2, bloque 5 de C3).
5. **Cartel de autoridad** (C1 y C2): un solo bloque lleva `señala cartel de atrás.` (**C1 bloque 2 · C2 bloque 2**). El póster ya lleva su título **en español dentro de la imagen** (avatar-prompt, con la orden `texto solo en español, nunca traducir al inglés`); el gesto de señalar entra en ese bloque.
6. **Audio:** música bed (`_CATALOGO.md`, bed ≈ −37 LUFS) + `amix normalize=0` + `alimiter=limit=0.95:level=false`. QA: que ninguna pregunta quede pisada por la respuesta anterior; sin doble respiración en empalmes.

# PENDIENTE antes de generar
- **Conteo fino de fonemas** (105–112 por bloque) con `fonemas-rioplatense` y ajuste. Ahora están calibrados por extensión.
- Fonema-split ok → generar avatar imagen (una por creativo) → imagen a video lip-sync por bloque → ensamblar.
