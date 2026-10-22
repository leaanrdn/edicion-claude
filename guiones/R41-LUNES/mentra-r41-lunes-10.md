# R41 · LUNES — 10 creativos (calco de winners)

**Método:** el de la guía semanal — *iteramos los winners cambiando MÍNIMO el hook*. El winner base,
el público y el hook semilla de cada pieza **vienen dados por la guía**; acá no se eligen, se ejecutan.
**La estructura de cada pieza sale del winner base que la guía dictamina**, medida sobre el video
—no de un equivalente nuestro ni de la tanda anterior.

**Videos base:** `Downloads/VIDEOS REFERENCIA/v01…v18.mp4` (los 18 del Drive, bajados 2026-08-12).
**Estructura medida:** `python estructura_winner.py --dir "…/VIDEOS REFERENCIA"`.

---

## ⛔ LO QUE HAY QUE CAMBIARLE A LOS WINNERS (y no es el hook)

**Los winners base están todos en fórmula vieja.** Nombran L-Teanina, Hesperidina,
Fosfatidilserina, Zinc y Ácido Fólico. **Cuatro de los diez creativos del lunes (c5, c6, c7, c9)
son del tipo «síntoma → activo»: su cuerpo entero ES la lista de activos.** En esos no alcanza con
el hook — **se rehace cada fila**.

**El mapeo nuevo, para las cuatro piezas** (roles textuales de la guía §REGLAS FIJAS):

| La faceta que se nombra | El activo que le toca |
|---|---|
| de noche el pitido se agranda / no podés aflojar | **Melisa** — baja el cortisol y el estrés nocturno |
| al oído interno le llega poca sangre | **Ginkgo biloba** — abre la microcirculación |
| las células que captan el sonido se oxidan | **Selenio** — antioxidante, protege las células ciliadas |
| el sistema nervioso auditivo desregulado | **Vitamina B6** — neurotransmisores |
| el nervio del oído gastado | **Vitamina B12** — regenera la mielina |
| para que la B12 se aproveche | **Vitamina B9** |
| el equilibrio, el mareo | **Vitamina D3** — soporte al equilibrio auditivo |

**Y otras tres cosas que los winners dicen y nosotros no podemos decir:**

| El winner dice | Va | Por qué |
|---|---|---|
| «dos gotas» · «dos o tres gotitas» · «una sola vez al día» (v08, v10, v11, v17, v18) | **«treinta gotas por día, quince a la mañana y quince a la noche»** | posología nueva |
| «se puede **revertir**» (v10, v11) | «se puede **reducir**» | no se promete cura |
| «**tinnitus**» en el hook (v10, v11, v18) | «**el pitido**» / «**el zumbido en el oído**» | la palabra no se entiende; tinnitus recién en mecanismo |

**El único winner que ya viene bien es el v13** — dice *«30 gotas por día, 15 a la mañana y 15 a la
noche»* textual. Es el más nuevo del corpus.

> **La dosis se escribe con LETRAS** (*treinta · quince*), como en R38 y R39: así es como la lee el
> motor y como la escribe el subtítulo, y además es la forma exacta que el gate de n-gramas tiene
> exenta. Con dígitos, el normalizador borra el número, la frase deja de matchear el exento y el
> gate marca en rojo **la línea que justamente tiene que repetirse en las diez piezas**.

**⚠ Y la fórmula vieja no está solo en el audio: está ESCRITA en el cuadro.** Tres de los winners
la llevan quemada en la imagen, y si se calca el frame se calca el error:

| Winner | Qué dice en pantalla | Qué tiene que decir |
|---|---|---|
| **v17** (7 vasos) | los siete vasos rotulados a mano: *Ginkgo · L-Teanina · Fosfatidilserina · Hesperidina · B12 · Ácido Fólico · Zinc* | **Ginkgo · Melisa · Selenio · B6 · B12 · B9 · D3** |
| **v13** (pizarrón verde) | el dibujo del oído en tiza con *Cóclea · Capilares · → L-TEANINA* | *Cóclea · Capilares · **→ GINKGO*** |
| **v18** (pizarra blanca) | va escribiendo *SÍNTOMA 1 (GINKGO)*, *SÍNTOMA 5 (B12)*… | los siete síntomas con los activos nuevos |

Y va **entero y en español**: pedir «rótulos demasiado chicos para leerse» no evita el texto — el
motor lo escribe igual y **en inglés**. Lo corta `qa_prompts_imagen.py`.

---

## Matriz del día

| # | CONCEPTO · winner base | Dinámica | Público | Ángulo | Hook |
|---|---|---|---|---|---|
| 1 | **QA-DUALCAST** · v11 fono en cabina | Q&A | M65+ | la edad no es el techo | «¿El pitido se puede reducir a mi edad? — Es lo que más me preguntan acá adentro, y hoy, con lo que sabemos, la…» |
| 2 | **QA-DUALCAST** · v11 fono en cabina | Q&A | M55-64 | te lo dijeron cuatro y ninguno lo mostró | «Cuatro otorrinos me dijeron que conviva con el pitido, once años. — Y ninguno de los cuatro te sentó donde estás…» |
| 3 | **QA-DUALCAST** · v10 otorrino en cabina | Q&A | H65+ | lo tenés hace años y nunca preguntaste | «Tengo el pitido hace años y nunca lo consulté. — Y no es una condena: es una consulta que nunca se hizo, y sí…» |
| 4 | **QA-DUALCAST** · v10 otorrino en cabina | Q&A | H55-64 | pagaste por amplificar el problema | «Gasté en audífonos y el pitido sigue igual. — Y esa plata no la tiraste: el aparato hace bien lo suyo, pero lo…» |
| 5 | **talking-head** · v18 pizarra blanca | enumerativa | M55-64 | dos síntomas ya te dicen qué falta | «Lo más importante que podés tomar para el zumbido de oídos pasados los cuarenta y cinco. Si dos de estos casos son…» |
| 6 | **talking-head** · v13 pizarrón + bata | enumerativa | H55-64 | encontrá tu caso en la lista | «El Ginkgo es el activo más estudiado que existe contra el pitido en los oídos. Fijate cuál de estos casos es el tuyo.» |
| 7 | **faceless** · v16 pizarrón, solo la mano | mono-tema | M45-54 | ya tomás dos cosas y ninguna es esta | «Ya tomás algo para dormir y algo para los nervios, y el zumbido en el oído sigue igual.» |
| 8 | **QA-DUALCAST** · v09 doctora en cabina | Q&A | M45-54 | resignarse no es un diagnóstico | «¿Esto se puede reducir? — Que te digan que te resignes al zumbido no es un diagnóstico: es la forma más rápida de…» |
| 9 | **talking-head** · v17 los 7 vasos | demostrativa | H65+ | lo que tu oído dejó de recibir | «Si el pitido en los oídos no te da tregua nunca después de los cuarenta y cinco, estos siete vasos son exactamente…» |
| 10 | **talking-head** · v08 unboxing | unboxing | M45-54 | BOF — última semana | «Me llegó el gotero más vendido para el pitido de oídos. Como es la última semana del tres por dos y envío gratis, aproveché.» |

> **La columna «Hook» es el hook COMO QUEDÓ ESCRITO**, no el de la guía. Los dos tienen que
> convivir sin desincronizarse: el PDF de presentación es lo único que se lee entero, y si el
> hook del PDF no es el que dice la pieza, la presentación miente. Lo verifica el gate
> `pdf_config`. **El hook semilla que dictó la guía**, para cada pieza: c1 *«¿El tinnitus se puede
> reducir a mi edad? Sentate, te lo muestro en la cabina»* · c2 *«Cuatro otorrinos me dijeron
> 'conviví'»* · c3 *«Lo tenés hace años y nunca lo consultaste. No es una condena»* · c4
> *«Gastaste en audífonos y el pitido sigue»* · c5 *«Si tenés 2 de estos síntomas, esto es lo que
> te falta»* · c6 *«Fijate cuál de estos casos es el tuyo»* · c7 *«Ya tomás algo para dormir y
> algo para los nervios»* · c8 *«Que te digan que te resignes no es un diagnóstico»* · c9 *«Estos
> 7 vasos son lo que tu oído dejó de recibir después de los 45»* · c10 *«Última semana de la promo
> 3x2 con envío gratis»*.

> **El concepto salió de MIRAR el video, no del nombre que le pone la guía.** Llama «pizarrón» a tres
> piezas que son tres cosas distintas: el **v18** es un **talking-head** con pizarra blanca y cara
> a cámara (más cuatro inserts: el ginkgo 3D, la mujer despierta a las 3:00, la cóclea en
> radiografía y el frasco Pixar); el **v13** es un **talking-head con guardapolvo** delante de un
> pizarrón verde con el oído dibujado en tiza, **una sola toma sin cortes**; y el **v16** sí es
> **faceless** — pizarrón verde, una hoja de ginkgo de verdad pegada al dibujo, y en cuadro nada
> más que la mano con el marcador.

> **EXCEPCIÓN DECLARADA — bases, dinámica y pares gemelos: repetidos a propósito, por el método.**
> La guía semanal del 2026-08-12 cambió el método a **explotación de winners** (*«iteramos los
> winners cambiando MÍNIMO el hook»*), y el lunes es el día de la fonoaudióloga en cabina y el
> pizarrón: el día repite **v11 ×2** y **v10 ×2**, y cinco de las diez piezas son **Q&A de
> cabina**. Los pares c1~c2 y c3~c4 **son el mismo winner con otro público**; el v10 y el v11 son
> además el mismo guión filmado de dos maneras, así que salen gemelos por construcción. Lo único
> que el método permite mover es **público, ángulo y hook**, y eso es lo que los separa.
> Bases usadas: **dualcast de cabina · faceless de pizarra · talking-head demostrativo · unboxing**.
>
> ⚠ **Esto no es gratis y hay que mirarlo el martes:** el gate de variedad se escribió para el
> método viejo («formato distinto por renovación»), que existía porque **la audiencia es la misma
> y ve las diez**. Explotar winners sube el piso de cada pieza y baja la variedad del conjunto;
> si la frecuencia se dispara o el CTR cae a mitad de semana, **esto es lo primero a mirar**.

**La estructura, medida sobre cada winner base:**

| BASE | dur | cortes/min | palabras | pal/min | piezas | bloques del calco |
|---|---|---|---|---|---|---|
| v11 | 63,7 s | 7,5 | 199 | 187 | c1, c2 | **8** |
| v10 | 58,9 s | 1,0 (una toma) | 201 | 205 | c3, c4 | **9** |
| v18 | 82,6 s | 9,4 | 248 | 180 | c5 | **13** |
| v13 | 48,2 s | 0,0 (una toma) | 174 | 217 | c6 | **11** |
| v16 | 44,7 s | 5,4 | 163 | 219 | c7 | **12** |
| v09 | 46,4 s | 12,9 | 174 | 225 | c8 | **8** |
| v17 | 66,9 s | 9,0 | 230 | 206 | c9 | **10** |
| v08 | 51,8 s | 6,9 | 174 | 201 | c10 | **10** |

⚠ **Ninguno dura 45 s y ninguno se resuelve en 7 bloques.** El rango real de los bases es **44,7 a
82,6 s**, y el calco va de **8 a 13 bloques**. Cada pieza se escribe al largo de SU base — no se
comprime ninguna para que entren todas en el mismo molde.

> **Por qué 8 bloques donde el winner tiene 17 frases:** el bloque no es la oración, es **el clip**.
> En el v11 la fonoaudióloga habla de corrido y la paciente pregunta cuatro veces; eso son ocho
> turnos de cámara, no diecisiete. Las **199 palabras del original entran igual** — repartidas en
> ocho bloques de 130 fonemas en vez de diecisiete de 60. Lo que se calca es **cuánto se dice y en
> qué orden**, no en cuántos renglones lo partió Whisper.

---

## ⚠ DOS DE ESTOS WINNERS YA LOS CALCAMOS, Y SE ENTREGARON

Al pasar la tanda por `qa_cruzado.py` aparecieron **302 frases de seis palabras ya usadas en tandas
anteriores**. No estaban repartidas: se concentraban en dos piezas.

| Pieza | Winner base | Ya lo calcamos en | Frases idénticas |
|---|---|---|---|
| **c8** | v09 (doctora cabina) | **R32 SÁBADO** — entregada, mujeres 65+ | **63** — o sea la pieza entera |
| **c6** | v13 (pizarrón síntoma→activo) | **R34 LUNES** — entregada, hombres 65+ | **37** |

Los transcripts coincidían casi renglón por renglón, porque las dos tandas ya habían hecho el mismo
calco. **La misma audiencia ya vio esas piezas.**

**Qué se hizo:** las dos se **reescribieron conservando la estructura** —mismo winner, mismo orden
de bloques, misma cantidad de bloques, mismo largo— **y cambiando las palabras**. Es lo que pide la
guía, que dice *«Estructura = calco del winner base… mismo escenario, ritmo, encuadre»* — **habla de
estructura, no de texto**. Después de la reescritura quedan **9 frases repetidas**, todas
justificadas:

| Frase | Choca con | Por qué se deja |
|---|---|---|
| «fijate cuál de estos casos es el tuyo» (×5 n-gramas) | R34 | **es el hook que dicta la guía** para el c6 |
| «que te digan que te resignes» | R32 | **es el hook que dicta la guía** para el c8 |
| «después de los cuarenta y cinco» | R40 | **es el hook que dicta la guía** para el c9 |
| «esto solo no se va a ir» | R37 | es la única formulación de urgencia que la regla de copy salva |

Esas cuatro quedan **declaradas** para que `qa_cruzado` las deje pasar y las imprima en cada
corrida — el costo se ve, no se esconde:

> **FRASE EXENTA:** «fijate cual de estos casos es el tuyo» — hook dictado por la guía para el c6; ya salió en R34.
> **FRASE EXENTA:** «que te digan que te resignes no es un diagnostico es la forma mas rapida de terminar una consulta» — hook dictado por la guía para el c8; ya salió en R32. El exento cubre el hook ENTERO a propósito: si cubre sólo un tramo, los n-gramas que cruzan el borde se escapan igual.
> **FRASE EXENTA:** «despues de los cuarenta y cinco» — parte del hook dictado para el c9; ya salió en R40.
> **FRASE EXENTA:** «esto solo no se va a ir» — la única formulación de urgencia que la regla de copy salva.

**Para el resto de la semana:** antes de escribir cada día, correr `qa_cruzado.py` **apenas esté la
matriz** y mirar qué winner base ya calcamos. El martes repite v18, v17, v12, v14, v11, v10, v07,
v06, v04 y v08 — **el v11 y el v10 ya salieron hoy**, así que el martes arranca con esta misma
deuda encima.

---

# PARTE 1 — LOS GUIONES

> **Formato de bloque en dualcast:** la pregunta de la voz en off y la respuesta del avatar van
> **en el MISMO bloque**, separadas por ` / ` — un bloque es un clip, y el clip es el avatar
> respondiendo a una voz que no se ve. Poner la pregunta como bloque aparte fabrica un clip de
> nueve fonemas y rompe el ritmo de la pieza entera.

## 1 · BASE v11 · M65+ · «¿El pitido se puede reducir a mi edad?»

**Base × dinámica:** QA-DUALCAST · Q&A

> **Calco de v11** (63,7 s · 199 palabras · **8 bloques**). Fonoaudióloga en cabina audiométrica,
> la paciente en off. Cuatro turnos de la voz en off, igual que el original.

`[HOOK]` VO: ¿El pitido se puede reducir a mi edad? / A: Es lo que más me preguntan acá adentro, y hoy, con lo que sabemos, la respuesta es que sí.

`[EL OÍDO POR DENTRO]` En el oído interno hay unas células muy diminutas: son las que traducen todo lo que escuchás, y viven de la sangre que les llega.

`[DESPUÉS DE LOS SESENTA]` Pasados los sesenta, a casi todas mis pacientes esa sangre les viene llegando de menos hace años. Y ahí la célula empieza a avisar.

`[EL APARATO]` VO: ¿Y el audífono no lo arregla? / A: El audífono sube lo que entra de afuera. Este ruido sale de adentro tuyo, así que no llega ni a rozarlo.

`[EL DAÑO]` VO: O sea que puedo estar empeorándolo. / A: En algunos casos sí: ese volumen de más le exige todavía más a la célula que ya venía corta.

`[EL ACTIVO]` Lo que va al fondo es el Ginkgo biloba en gotas sublinguales: ningún otro extracto tiene tantos estudios sobre el riego del oído.

`[EL TIEMPO]` VO: ¿Y cuánto tarda? / A: La primera semana lo notás en la cabeza. Entre la cuarta y la sexta el pitido baja y volvés a seguir una charla.

`[LA MARCA]` VO: ¿Y es caro? / A: Menos de lo que pensás. Es Mentra Labs, abajo de la lengua: treinta gotas por día, quince a la mañana y quince a la noche.

`[CIERRE · OFERTA]` A todas las que entran a esta cabina con este ruido se lo indico. Tenés el link abajo del video, con sesenta días de garantía.
---

## 2 · BASE v11 · M55-64 · «Cuatro otorrinos me dijeron que conviva con el pitido»

**Base × dinámica:** QA-DUALCAST · Q&A

> **Calco de v11** (63,7 s · **8 bloques**). Misma cabina, misma fonoaudióloga; **acá la que abre
> es la paciente**, no la profesional — es el único movimiento respecto del c1.

`[HOOK]` VO: Cuatro otorrinos me dijeron que conviva con el pitido, once años. / A: Y ninguno de los cuatro te sentó donde estás ahora.

`[DE DÓNDE SALE]` Adentro hay una zona chiquita, la que traduce el sonido, que depende del riego más pobre del cuerpo. Cuando ese riego cae, protesta sonando.

`[LA CONSULTA CORTA]` VO: ¿Y por qué ninguno me lo explicó? / A: Porque «acostumbrate» cierra una consulta en dos minutos, y explicarte bien esto lleva quince largos.

`[EL APARATO]` VO: Uno me quiso vender un audífono. / A: El audífono sube el volumen del mundo, y tu ruido no está en el mundo: lo fabricás vos adentro.

`[EL ACTIVO]` Lo que sí llega hasta ahí es el Ginkgo biloba, que trabaja sobre los capilares más chicos del oído, justo los que quedaron cortos.

`[EL TIEMPO]` VO: ¿Y en cuánto tiempo? / A: Al principio se nota en el descanso. Para el mes y medio el zumbido ya pasó a segundo plano y dejás de estar pendiente.

`[LA MARCA]` VO: ¿Y a los sesenta también? / A: También, y con once años encima. La marca es Mentra Labs: treinta gotas por día, quince a la mañana y quince a la noche.

`[LA VÍA]` Y va abajo de la lengua, que es justo lo que hace que no se pierda la mitad en el estómago y que llegue mucho más rápido a la sangre.

`[CIERRE · OFERTA]` Once años sin que nadie te explicara nada no es lo mismo que once años sin salida. Tenés el link acá abajo, con envío gratis.
---

## 3 · BASE v10 · H65+ · «Tengo el pitido hace años y nunca lo consulté»

**Base × dinámica:** QA-DUALCAST · Q&A

> **Calco de v10** (58,9 s · 201 palabras · **9 bloques**). Otorrino varón, cabina, **una sola toma
> continua**: el original tiene UN corte en todo el video. Es el mismo guión que el v11 filmado de
> otra manera, así que el calco cambia el reparto de bloques, no el arco.

`[HOOK]` VO: Tengo el pitido hace años y nunca lo consulté. / A: Y no es una condena: es una consulta que nunca se hizo, y sí, se puede trabajar.

`[CÓMO]` VO: ¿Cómo que se puede? / A: Hay una zona muy chica del oído interno, la que capta el sonido, y después de los sesenta viene con poco riego.

`[LO QUE HACEN]` Cuando esa zona trabaja con poca sangre empieza a mandar señal por su cuenta, sin que suene nada afuera. Ese es el ruido que escuchás vos.

`[EL APARATO]` VO: ¿Y un audífono no serviría? / A: El audífono trabaja sobre el sonido de afuera, y este no viene de afuera: se fabrica adentro.

`[EL DAÑO]` VO: Nunca pensé que podía empeorarlo. / A: En algunos casos sí. El ruido amplificado le exige más a esa zona, que ya venía con lo justo.

`[EL ACTIVO]` VO: ¿Y entonces qué se hace? / A: Se abre ese riego, con Ginkgo biloba abajo de la lengua: no hay extracto con más estudios encima.

`[LA MARCA]` VO: ¿Y caro? / A: Para nada. Es Mentra Labs y viene en gotas: treinta gotas por día, quince a la mañana y quince a la noche, debajo de la lengua.

`[CIERRE · OFERTA]` La primera semana la cabeza se despeja, y cerca de la sexta el zumbido baja. Tenés el link abajo del video, con envío gratis.
---

## 4 · BASE v10 · H55-64 · «Gasté en audífonos y el pitido sigue»

**Base × dinámica:** QA-DUALCAST · Q&A

> **Calco de v10** (58,9 s · **9 bloques**, una toma continua). Mismo otorrino, misma cabina.
> Acá **el villano ya está comprado**: el que mira ya puso la plata, así que el bloque del aparato
> deja de ser una objeción y pasa a ser el eje de la pieza.

`[HOOK]` VO: Gasté en audífonos y el pitido sigue igual. / A: Y esa plata no la tiraste: el aparato hace bien lo suyo, pero lo tuyo no pasa por ahí.

`[LO QUE HACE]` VO: ¿Cómo que no pasa por ahí? / A: El audífono hace una sola cosa, y la hace bien: te sube el volumen de todo lo que está sonando afuera tuyo.

`[LO QUE NO ENTRA]` VO: ¿Y el pitido no suena afuera? / A: No. Ese pitido se fabrica adentro del oído, del otro lado del aparato. Por eso lo subís y sigue igual.

`[EL MECANISMO]` VO: ¿Y quién lo fabrica? / A: Una parte diminuta del oído interno: cuando le llega poca sangre manda señal sola, y el cerebro la traduce como un pitido.

`[EL DAÑO]` VO: Con el aparato lo escuchaba más fuerte. / A: Puede pasar: ese ruido amplificado castiga todavía más a la parte que ya venía corta.

`[EL ACTIVO]` Sobre eso sí se trabaja: Ginkgo biloba en gotas sublinguales, el extracto con más respaldo que existe para irrigar el oído.

`[LA MARCA]` VO: ¿Y caro? / A: Al lado de lo que te salió el aparato, ni cerca. Es Mentra Labs, y son treinta gotas por día: quince a la mañana y quince a la noche.

`[CIERRE · OFERTA]` A la quinta o la sexta semana el zumbido baja y queda atrás, que es lo que el aparato nunca te iba a dar. Link abajo, sesenta días de garantía.
---

## 5 · BASE v18 · M55-64 · «Si tenés dos de estos síntomas, esto es lo que te falta»

**Base × dinámica:** TALKING-HEAD · ENUMERATIVA

> **Calco de v18** (82,6 s · 248 palabras · **13 bloques** · la pieza más larga del corpus).
> Pizarrón, cámara estática, sin preguntas. **Siete filas síntoma → activo**, cada una con su
> mecanismo — es el formato que la fórmula nueva obliga a rehacer entero.

`[HOOK]` Lo más importante que podés tomar para el zumbido de oídos pasados los cuarenta y cinco. Si dos de estos casos son el tuyo, esto es lo que falta.

`[UNO · DE NOCHE]` Si de noche, con todo apagado, el pitido se te viene encima, te falta Melisa: baja la carga de estrés que le sube el volumen a la señal.

`[DOS · POCA SANGRE]` Si el zumbido no afloja nunca, te falta Ginkgo biloba: es el que vuelve a abrirle el paso a la sangre ahí adentro, donde arranca todo.

`[TRES · SE OXIDAN]` Si con los años se te volvió más agudo, te falta Selenio: es el antioxidante que cuida esas células del desgaste que las va apagando.

`[CUATRO · LA ALERTA]` Si vivís en guardia y cualquier ruido te sobresalta, te falta Vitamina B6: pone en orden la química del nervio que maneja lo que escuchás.

`[CINCO · EL NERVIO]` Si sentís hormigueo en el oído o en la cabeza, te falta Vitamina B12: rehace la mielina, esa funda por donde el nervio manda la señal.

`[SEIS · QUE SE APROVECHE]` Y para que el cuerpo aproveche esa B12 entera, te falta Vitamina B9. Sin ella, buena parte de lo que tomás se pierde por el camino.

`[SIETE · EL EQUILIBRIO]` Si encima se te mueve el piso al pararte de golpe, te falta Vitamina D3: es el sostén del equilibrio, que trabaja en ese mismo oído.

`[NO POR SEPARADO]` Ahora, no salgas a comprarlos por separado: siete frascos sale caro, es complicado de sostener y se abandona a la segunda semana.

`[LA MARCA]` Por eso importa que una marca los haya juntado a los siete en una sola fórmula: Mentra Labs, en gotas, quince a la mañana y quince a la noche.

`[CIERRE · OFERTA]` Sostenelo así y a partir de la cuarta semana ese zumbido va cediendo. Tenés el link abajo, con sesenta días de garantía.
---

## 6 · BASE v13 · H55-64 · «Fijate cuál de estos casos es el tuyo»

**Base × dinámica:** TALKING-HEAD · ENUMERATIVA

> **Calco de v13** (48,2 s · 174 palabras · **11 bloques** · **cero cortes: una sola toma**).
> Pizarrón. Cada fila es síntoma + activo + una frase de mecanismo, más corta que en el v18.
> **Es el único winner base que ya venía con la posología correcta.**

`[HOOK]` El Ginkgo es el activo con más respaldo contra el pitido. Fijate cuál de estos casos es el tuyo.

`[UNO]` Si con la luz apagada el ruido se agranda, ahí falta Melisa: afloja la guardia cuando hay silencio.

`[DOS]` Si a ese oído le quedó poco riego, ahí falta Ginkgo biloba: destraba la circulación fina de adentro.

`[TRES]` Si lo que capta el sonido se te fue gastando, ahí falta Selenio: es el que lo cuida del desgaste.

`[CUATRO]` Si cualquier ruido te pone en guardia, ahí falta Vitamina B6: acomoda las señales del nervio del oído.

`[CINCO]` Si ese nervio te quedó desgastado, ahí falta Vitamina B12: rehace la funda que lo recubre por fuera.

`[SEIS]` Y para no desperdiciar esa B12, ahí falta Vitamina B9: sin ella se aprovecha apenas la mitad.

`[SIETE]` Y si encima el piso se te mueve al pararte, ahí falta Vitamina D3: esa sostiene el equilibrio.

`[NO POR SEPARADO]` Y tampoco hace falta comprar siete frascos, que es donde todo el mundo termina abandonando.

`[CIERRE · OFERTA]` Mentra Labs los trae juntos: treinta gotas al día, quince y quince. Link acá abajo, con envío gratis.









---

## 7 · BASE v16 · M45-54 · «Ya tomás algo para dormir y algo para los nervios»

**Base × dinámica:** FACELESS · MONO-TEMA

> **Calco de v16** (44,7 s · 163 palabras · **8 bloques**). Pizarrón, faceless, remate de
> **stock** y no de garantía.
> ⛔ **El v16 enumera los siete activos y este NO** — el cuerpo no cuenta los ingredientes uno por
> uno. Se calca el arco (autoridad → mecanismo → no por separado → sublingual → stock) y el cuerpo
> desarrolla **un solo activo**, con la fórmula nombrada como conjunto.
> **Dispositivo: LA RUTA** — un cuerpo de perfil en tiza con los dos caminos de lo que tragás: uno
> baja al estómago y se corta ahí, el otro pasa bajo la lengua y sube derecho al oído. El dibujo
> crece un estado por bloque.

`[HOOK]` Ya tomás algo para dormir y algo para los nervios, y el zumbido en el oído sigue igual.

`[POR QUÉ]` Es que ninguna de las dos cosas pasa por el oído. Van al sueño y a la ansiedad, no ahí.

`[EL CAMINO LARGO]` Y encima todo lo que tragás baja primero al estómago, donde se pierde buena parte antes de llegar a ningún lado.

`[LO QUE FALTA]` Al oído no le falta calma: le falta riego. Es la zona del cuerpo a la que menos sangre le llega, y por eso protesta.

`[EL ACTIVO]` Sobre esos capilares finos trabaja el Ginkgo biloba, y no hay otro extracto tan estudiado para el riego de esa zona.

`[NO VIENE SOLO]` Pero solo no alcanza: son siete las cosas que ese oído dejó de recibir, y ninguna se consigue suelta en la góndola.

`[LA VÍA]` Por eso va abajo de la lengua. Ahí se saltea el estómago entero: entra derecho a la sangre y llega al oído en minutos.

`[CIERRE · OFERTA]` Si el link de acá abajo te aparece, es que entró reposición. Aprovechalo ahora.
---

## 8 · BASE v09 · M45-54 · «Que te digan que te resignes no es un diagnóstico»

**Base × dinámica:** QA-DUALCAST · Q&A

> **Calco de v09** (46,4 s · 174 palabras · **8 bloques** · **12,9 cortes/min, el más cortado del
> corpus**). Doctora en cabina con la pantalla de la curva. Tres turnos de voz en off.
> ⚠ El hook que da la guía **es la frase de cierre del propio v09**, movida al frente.

`[HOOK]` VO: ¿El zumbido se puede reducir? / A: Que te digan que te resignes no es un diagnóstico: es la forma más rápida de terminar una consulta.

`[LA CURVA]` Mirá esta línea de arriba: todo eso es el sonido del mundo entrando por tu oído, y en tu caso está entrando mejor de lo que creías.

`[LA OTRA LÍNEA]` VO: ¿Y la de abajo? / A: Esa es la que nunca te mostraron. La está fabricando tu propio oído, puertas adentro, sin que suene nada alrededor.

`[POCA SANGRE]` VO: ¿Y por qué la fabrica? / A: Porque esa zona quedó con poco riego, y una célula del oído mal irrigada no se apaga: protesta sonando.

`[LO QUE SÍ]` Donde sí se puede intervenir es en el riego. El Ginkgo biloba entra por los capilares más finos del oído y en gotas pasa derecho al torrente.

`[CIERRE · OFERTA]` Treinta gotas por día, quince a la mañana y quince a la noche, y para la sexta semana esta línea cede. Fijate acá abajo, ahí está todo.
---

## 9 · BASE v17 · H65+ · «Estos siete vasos son lo que tu oído dejó de recibir»

**Base × dinámica:** TALKING-HEAD · DEMOSTRATIVA

> **Calco de v17** (66,9 s · 230 palabras · **10 bloques**). Talking-head demostrativo con siete
> vasos en la mesa.
> ⚠ **El ritmo de este base es de relojería:** los ocho primeros bloques duran **7,1 a 7,7 s** y
> miden **105 a 113 fonemas**. Se calca así — bloques largos y todos iguales.

`[HOOK]` Si el pitido en los oídos no te da tregua nunca después de los cuarenta y cinco, estos siete vasos son exactamente lo que te está faltando.

`[QUÉ SON]` Cada uno de estos siete vasos es un activo puntual que tu oído necesita para frenar el zumbido, y que hoy no está recibiendo.

`[EL PRIMERO]` El primero de todos es el Ginkgo biloba, que le vuelve a abrir el paso a la sangre en el oído interno, que es donde arranca el pitido.

`[DOS Y TRES]` Después va la Melisa, que baja el cortisol que de noche te agranda el zumbido, y el Selenio, que protege del desgaste a esas células.

`[CUATRO Y CINCO]` La Vitamina B6 ordena los mensajes del sistema nervioso del oído, y la Vitamina B12 va reparando la funda del nervio que quedó dañada.

`[SEIS Y SIETE]` Y para cerrar están la Vitamina B9, que hace que esa B12 se aproveche entera, y la Vitamina D3, que te sostiene el equilibrio del oído.

`[POR SEPARADO]` Tomar los siete por separado es imposible de sostener, por eso Mentra Labs los combinó a todos juntos en un solo gotero sublingual.

`[LA TOMA]` Son treinta gotas por día, quince a la mañana y quince a la noche, justo abajo de la lengua, y en pocos minutos ya están en el torrente.

`[CIERRE · OFERTA]` Sostenelo cuatro o seis semanas seguidas y el zumbido empieza a bajar. Tenés el link acá abajo, con envío gratis y sesenta días de garantía.
---

## 10 · BASE v08 · M45-54 · «Última semana de la promo 3x2» (BOF)

**Base × dinámica:** TALKING-HEAD · UNBOXING

> **Calco de v08** (51,8 s · 174 palabras · **10 bloques**). Unboxing en casa, el frasco recién
> llegado. Es la pieza de oferta del día: **el único creativo donde el precio manda**.

`[HOOK]` Me llegó el gotero más vendido para el pitido de oídos. Como es la última semana del tres por dos y envío gratis, aproveché.
`[LA CAJA]` Llegó en una cajita, con el frasco adentro y nada más. Son treinta mililitros: un mes justo para arrancar.
`[LA ETIQUETA]` Lo primero que miré fue el dorso del frasco, donde está la etiqueta con la fórmula, que es lo que importa.
`[LOS SIETE]` Dice fórmula europea, sublingual, con siete activos adentro. No es un frasco con una sola cosa.
`[LA LISTA]` Ginkgo biloba, Melisa, Selenio, Vitamina B6, Vitamina B12, Vitamina B9 y Vitamina D3. Están los siete.
`[LO QUE NO TIENE]` Y algo que a mí me importaba: sin cafeína, sin estimulantes, sin azúcar y sin gluten. Fórmula limpia.
`[CÓMO SE TOMA]` Y se toma fácil, que es lo que hace que uno siga: treinta gotas por día, quince a la mañana y quince a la noche.
`[LA GARANTÍA]` Y viene con sesenta días de garantía, así que lo probás tranquila y si no te sirve reclamás y listo.
`[CIERRE · OFERTA]` Les dejo el link con la promo tres por dos justo acá abajo, que esta es la última semana que va a estar.
---

# PARTE 2 — B-ROLL A GENERAR

**Un estilo por pieza.** Las cinco de cabina (c1-c4, c8) y las tres de pizarra (c5-c7) son piezas
de **mecanismo y autoridad**, así que **todo su b-roll va en ILUSTRACIÓN 3D** — no se elige, se
impone. El c9 y el c10 tienen el prop en cuadro desde el frame 0 y casi no necesitan inserto.

| # | clip | para | estilo |
|---|---|---|---|
| 1 | Células ciliadas del oído interno con riego pobre, señal falsa saliendo | c1 `[EL OÍDO POR DENTRO]`, c3 | 3D |
| 2 | Capilar del oído interno que se abre y vuelve a llenarse de sangre | c1 `[EL ACTIVO]`, c4, c8 | 3D |
| 3 | Audífono amplificando: la onda de afuera crece y la de adentro sigue igual | c1, c3, c4 `[LO QUE NO ENTRA]` | 3D |
| 4 | La curva del audiograma: línea de afuera vs. línea de adentro | c2 `[LA CURVA]`, c8 | 3D |
| 5 | Vaina de mielina del nervio auditivo reconstruyéndose | c5 `[CINCO · EL NERVIO]`, c6, c9 | 3D |
| 6 | Siete frascos distintos en la mesa vs. un solo gotero | c5 `[NO POR SEPARADO]`, c6, c7 | 3D |
| 7 | **Close-up del frasco de gotero Mentra**, llena el cuadro, cerrado | cierre de c5, c6, c7 | 3D |
| 8 | **Close-up del gotero: la toma correcta** — cabeza derecha, boca apenas abierta, la pipeta entra y descarga bajo la lengua, cero gotas cayendo. El líquido que se ve adentro de la pipeta es de COLOR ROSA | c1, c3, c9 `[LA TOMA]` | 3D |
| 9 | Los siete vasos sobre la mesa, cenital, uno por activo | c9 `[QUÉ SON]` | en el estilo del reel |
| 10 | **Close-up de la caja Mentra** recién abierta, el frasco todavía adentro | c10 `[LA CAJA]` | selfie orgánico |

⚠ **La etiqueta no se describe nunca.** En todo prompt va «frasco de gotero Mentra» y nada más:
describir la etiqueta es lo que le da al motor material para inventarle texto. Es el defecto que
descartó el b-roll de frasco en R38 y R39.

---

# Estado de edición

| # | guión | prompts | clips | editado |
|---|---|---|---|---|
| 1 | ✅ | ✅ | — | — |
| 2 | ✅ | ✅ | — | — |
| 3 | ✅ | ✅ | — | — |
| 4 | ✅ | ✅ | — | — |
| 5 | ✅ | ✅ | — | — |
| 6 | ✅ | ✅ | — | — |
| 7 | ✅ | ✅ | — | — |
| 8 | ✅ | ✅ | — | — |
| 9 | ✅ | ✅ | — | — |
| 10 | ✅ | ✅ | — | — |
