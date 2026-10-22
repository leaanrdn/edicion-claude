# MENTRA — R32 SÁBADO · 10 creativos

> **Brief:** `Downloads/MENTRA_INFO_EDITOR_R31_v2.md` · **SÁBADO 1** (el doc del cliente llama R31 a la
> semana entera; acá se numera **R32** para no pisar la tanda R31 DOMINGO ya entregada).
> **Público:** mujeres de **65 años o más** — el segmento que más compra (23 % de las ventas) y el que
> más barato convierte. **Avatares en pantalla: 50 a 58** (más jóvenes que el público, como pide el brief).
> **Ángulo del día:** *que te digan que te resignes no es un diagnóstico*.
>
> **Dispositivo del día — LA FRASE QUE TE DIJERON.** Cada creativo arranca de una frase textual de
> resignación y la desarma. Ninguna frase se repite entre piezas. Es el hilo que une la tanda sin que
> los guiones se parezcan.
>
> **QA corrido:** `variedad.py --registro` **OK** (4 bases · 8 dinámicas · 0 pares gemelos) ·
> `fonemas.py`: **2 bloques fuera de rango, los dos en el c7** (HOOK 86 · LA FRASE 134). Escribí
> los guiones en rango; el texto de acá es el que **realmente se dice en los clips**, después de los
> cambios al promptear (ver *§Cambios al promptear* al final). Se deja así a propósito: el video ya
> está editado y el doc tiene que decir lo que se escucha, no lo que se planeó.

## Matriz del día

| # | Público (avatar del brief) | Base + condimentos | Dinámica | Hook (≤7 pal.) | La frase que desarma | Música | Subs |
|---|---|---|---|---|---|---|---|
| 1 | 1 · Mujer 55 que convive con el zumbido desde hace más de diez años | UGC talking-head · living de casa, luz de tarde | **CRONOLÓGICA** | "Hace diez años que escucho un pitido." | «acostumbrate» | Yehezkel Raz - Ballerina.mp3 | estáticos |
| 2 | 2 · Fonoaudióloga 52 que en la cabina le muestra a la paciente que el pitido se puede reducir | DUALCAST · cabina de audiometría (VO paciente pregunta, ella responde) | **DEMOSTRATIVA** | "¿Esto se puede reducir?" | — | Inspiring Upbeat Positive Corporate.WAV | estáticos |
| 3 | 3 · Mujer 58 a la que le dijeron que a su edad el zumbido es esperable | UGC talking-head · cocina de casa | **COMPARATIVA** | "A mi edad el zumbido es esperable." | «a tu edad es esperable» | SweetMoments.WAV | karaoke |
| 4 | 4 · Mujer 54 que dejó de ir a las juntadas del domingo porque el pitido no la deja seguir la charla | VOX-POP 3 mujeres · juntada del domingo, micrófono lavalier en mano del entrevistador | **CONVERGENCIA** | "¿Tenés pitido nivel que…?" | «acostumbrate» / «es la edad» | Ran Raiten - Homeward.mp3 | estáticos |
| 5 | 5 · Otorrina 50 explicando que resignarse no es la única opción | DUALCAST · consultorio con póster anatómico del oído detrás | **COMPARATIVA** | "Euge, ¿cómo se cura el zumbido?" | «aprendé a convivir» | Background Inspiration Music.WAV | estáticos |
| 6 | 6 · Mujer 56 jubilada que nota el zumbido más fuerte desde que dejó de trabajar | UGC talking-head · galería / jardín de casa · CARTEL DE TÍTULO | **ENUMERATIVA** | "Cinco cosas se pusieron más ruidosas." | «es normal cuando uno se jubila» | Corporate VP, sense of speed, cheerfulness.WAV | estáticos + cartel |
| 7 | 7 · Marido 58 que cuenta cómo su esposa volvió a dormir cuando el zumbido empezó a bajar | DUALCAST · comedor (VO mujer —la esposa— pregunta, él responde) | **QA** | "¿Qué fue lo que más te preocupa?" | «ya está, es así» | Guy Manor - Longing.mp3 | karaoke |
| 8 | 8 · Enfermera 51 explicando por qué el pitido pasa a segundo plano cuando vuelve el riego | PIZARRA (faceless VO) · 7 clips, cámara estática · MONO-ACTIVO GINKGO | **MONO-TEMA** | "El Ginkgo es la hoja más estudiada." | — | Summit Regrace.WAV | estáticos · mv 470 |
| 9 | 9 · Mujer 53 que aprendió a taparlo con la radio encendida todo el día | FACELESS · VO sobre b-roll mudo (sin cara) | **COMPARATIVA** | "Tapar el pitido lo alimenta." | «tapalo con algo y listo» | Sci-fi ambient with a desolate and lonely.WAV | estáticos |
| 10 | 10 · Mujer 52 que se despierta a las tres de la madrugada con el pitido y ya no vuelve a dormir | UGC talking-head · dormitorio, luz de velador | **DESPIECE** | "Me despierto tres y diez todas las madrugadas." | «tomate algo para dormir» | Peter Cavallo - Motionless.mp3 | karaoke |

### Por qué esta matriz cumple la regla madre
**4 bases** (talking-head 4 · dualcast 3 · faceless 2 · vox-pop 1) y **8 dinámicas distintas**, ninguna
repetida más de dos veces. La tanda anterior (R31 domingo) usó solo CONFESIONAL · DEMOSTRATIVA · QA —
y R27 a R31 usaron esas mismas tres. **Acá entran cinco dinámicas que la cuenta nunca usó:**
CRONOLÓGICA · COMPARATIVA · CONVERGENCIA · ENUMERATIVA · MONO-TEMA · DESPIECE.

| Novedad | Dónde | De dónde sale |
|---|---|---|
| **VOX-POP** (base sin usar desde R26) | c4 | `TAXONOMIA` §6 la marcaba como base desaprovechada |
| **CRONOLÓGICA** | c1 | pedida por Gonza ("cuatro semanas, tres razones, al fallo con todo") |
| **ENUMERATIVA con cartel de título** | c6 | el listicle ganador + "siempre títulos" |
| **DESPIECE** | c10 | la señal "el sueño" del listicle ganador, sola |
| **MONO-TEMA (mono-activo Ginkgo)** | c8 | regla nueva: si abre con un activo, es ese activo hasta el final |
| **COMPARATIVA** | c3, c5, c9 | ángulo nuevo "lo tapan vs. no lo tapamos" |

---

# PARTE 1 — Los 10 guiones

## 1 · Mujer 55 — diez años conviviendo
> **Avatar del brief:** 1 · Mujer 55 que convive con el zumbido desde hace más de diez años
> **Base × dinámica:** UGC talking-head · living de casa, luz de tarde × **CRONOLÓGICA**
> **La frase que desarma:** «acostumbrate»
> **Picos (norma de /edicion-aroll):** 4 carteles de año (AÑO 1 · AÑO 5 · AÑO 10) + 3 b-roll de época

`[HOOK]` Tengo cincuenta y cinco y hace diez años que escucho un pitido. Y en todo ese tiempo la única frase que me dijeron fue que me acostumbrara.
`[AÑO UNO]` El primer año lo escuchaba solo de noche, cuando apagaba todo. Me parecía una molestia chica y pensaba que en algún momento se me iba a ir sola.
`[AÑO CINCO]` Para el quinto año ya lo tenía de día también, con la casa en silencio. Ahí empecé a dejar la radio prendida todo el tiempo para no escucharlo.
`[AÑO DIEZ]` Y a los diez años me di cuenta de algo mucho peor, que ya no me molestaba tanto el ruido, me molestaba haberme acostumbrado a vivir con él.
`[MECANISMO]` Recién ahora alguien me explicó que el pitido sale del riego, de unos vasitos finísimos del oído interno a los que les llega muy poca sangre.
`[PRODUCTO]` Y que el Ginkgo trabaja justo en ese riego tan finito de adentro. Son unas gotas abajo de la lengua, quince a la mañana y quince a la noche.
`[OFERTA]` Diez años tardé en que alguien me lo explicara. El link te queda acá abajo.

## 2 · Fonoaudióloga 52 en cabina de audiometría
> **Avatar del brief:** 2 · Fonoaudióloga 52 que en la cabina le muestra a la paciente que el pitido se puede reducir
> **Base × dinámica:** DUALCAST · cabina de audiometría (VO paciente pregunta, ella responde) × **DEMOSTRATIVA**
> **La frase que desarma:** —
> **Picos (norma de /edicion-aroll):** la curva en la pantalla del audiómetro cambia 3 veces + señala con el dedo

`[HOOK]` VO: ¿Esto se puede reducir? / A: A ver, sentate acá que te lo muestro en la cabina, porque en la pantalla se ve muchísimo mejor que si yo te lo cuento.
`[DEMO 1]` Mirá esta curva. Acá está lo que vos escuchás desde afuera. Y esta otra línea de abajo es lo que tu oído está generando solo, por adentro.
`[VO+DEMO 2]` VO: ¿Y por qué lo genera? / A: Porque a las células de acá adentro les está llegando poca sangre, y cuando les falta riego se ponen a hacer ruido solas.
`[DEMO 3]` Por eso ningún aparato que amplifica te lo baja. El aparato trabaja sobre lo que entra, y este ruido no entra: está saliendo de adentro.
`[PRODUCTO]` Lo que sí se puede trabajar es el riego. El Ginkgo va justo a esos vasos finitos, y en gotas abajo de la lengua entra directo a la sangre.
`[PRUEBA]` VO: ¿Entonces no me tengo que resignar? / A: Que te digan que te resignes no es un diagnóstico. Es apenas una manera de cerrar la consulta más rápido.
`[OFERTA]` Fijate abajo, ahí está toda la información. Leela con tiempo.

## 3 · Mujer 58 — a tu edad es esperable
> **Avatar del brief:** 3 · Mujer 58 a la que le dijeron que a su edad el zumbido es esperable
> **Base × dinámica:** UGC talking-head · cocina de casa × **COMPARATIVA**
> **La frase que desarma:** «a tu edad es esperable»
> **Picos (norma de /edicion-aroll):** cartel ESPERABLE vs cartel INEVITABLE + b-roll de las canas

`[HOOK]` Me dijeron que a mi edad el zumbido es esperable. Tengo cincuenta y ocho años, y esa palabra me la quedé pensando bastante tiempo después.
`[EL RECORTE]` Porque esperable quiere decir que pasa seguido. No quiere decir que no se pueda hacer nada. Y a mí me lo dijeron como si fueran la misma cosa.
`[COMPARACIÓN]` A mi marido las canas también le son esperables y se las tiñe igual. Que algo sea común no lo convierte automáticamente en algo definitivo.
`[MECANISMO]` Y el zumbido tiene una causa concreta. Al oído le llegan unos vasos más finos que un pelo, y cuando pasa menos sangre esas células hacen ruido.
`[PRODUCTO]` Eso sí se puede trabajar. El Ginkgo se estudia hace décadas por la circulación, y en gotas abajo de la lengua no pasa por el estómago.
`[PRUEBA]` No empecé porque me prometieran nada. Empecé porque por primera vez alguien me explicó de dónde sale, en vez de decirme que era la edad.
`[OFERTA]` Si a vos te dijeron lo mismo que a mí, abajo está todo explicado.

## 4 · Vox-pop 3 mujeres — la mesa del domingo
> **Avatar del brief:** 4 · Mujer 54 que dejó de ir a las juntadas del domingo porque el pitido no la deja seguir la charla
> **Base × dinámica:** VOX-POP 3 mujeres · juntada del domingo, micrófono lavalier en mano del entrevistador × **CONVERGENCIA**
> **La frase que desarma:** «acostumbrate» / «es la edad»
> **Picos (norma de /edicion-aroll):** 3 rondas × 3 mujeres = 9 cambios de encuadre; el mic entra en cuadro en cada pregunta

`[RONDA 1 · A]` VO: ¿Tenés pitido nivel que…? / A: Nivel que uso auriculares para irme a dormir. Todas las noches, porque en silencio no me duermo.
`[RONDA 1 · B]` B: Nivel que en la mesa del domingo me siento siempre en la punta de la mesa, así puedo enganchar algo a la conversación.
`[RONDA 1 · C]` C: Nivel que no puedo tener la casa en silencio, porque si no aparece el zumbido insoportable todo el día.
`[RONDA 2 · A]` VO: ¿Y qué les dijeron cuando fueron a consultar? / A: Que me acostumbrara. Así, tal cual, con esas mismas palabras. Y me fui de ahí sin entender nada, con muchas dudas.
`[RONDA 2 · B]` B: A mí que era la edad, nada más. Ninguna de las dos veces que fui me explicaron de dónde sale ese ruido ni por qué justo ahora se me apareció.
`[RONDA 2 · C]` C: A mí una fonoaudióloga sí me lo explicó. Me dijo que al oído le llega poca sangre por unos vasos finitos y que por eso hace todo ese ruido.
`[RONDA 3 · A]` VO: ¿Y qué le recomendarían a alguien que está igual? / A: Que se fije en el Ginkgo, que es lo único que me explicaron que trabaja sobre el riego del oído.
`[RONDA 3 · B]` B: Yo le diría que lo busque en gotas, abajo de la lengua. Algo natural, que le entre directo a la sangre y no se le pierda todo en el estómago.
`[RONDA 3 · C]` C: Hay un gotero buenísimo que me pasó Marce. Es el que estoy tomando hace un tiempo, quince gotas a la mañana y quince a la noche, y ya estoy tranquila.

## 5 · Otorrina 50 — resignarse no es un diagnóstico
> **Avatar del brief:** 5 · Otorrina 50 explicando que resignarse no es la única opción
> **Base × dinámica:** DUALCAST · consultorio con póster anatómico del oído detrás × **COMPARATIVA**
> **La frase que desarma:** «aprendé a convivir»
> **Picos (norma de /edicion-aroll):** señala el póster 2 veces + 2 cortes a 3D anatómico

`[HOOK]` VO: Euge, ¿cómo se cura el zumbido en el oído? / A: No se cura, se reduce. Pero para eso primero hay que entender bien cómo se produce este pitido.
`[DÓNDE NACE]` A: Ese pitido no nace en el oído mismo, como todos piensan. Nace en el riego: en unos vasos finísimos que le llevan sangre al oído por dentro.
`[LA SEÑAL FALSA]` A: Esas células de adentro necesitan riego constante. Cuando les llega poco mandan una señal falsa y el cerebro la escucha como un pitido.
`[POR QUÉ NO LO VEN]` VO: ¿Y por qué el estudio no lo encuentra? / A: Porque mide si el sonido entra bien: el tímpano, la cera, la presión. Todo eso puede estar perfecto igual.
`[LA FRASE]` A: Por eso cuando te dicen que aprendas a convivir, no te están dando un diagnóstico: te están diciendo que ahí adentro no encontraron nada.
`[PRODUCTO]` VO: ¿Y entonces qué se puede hacer? / A: El activo más estudiado para esa circulación es el Ginkgo. En gotas abajo de la lengua llega a la sangre.
`[OFERTA]` A: Tenés la información en el link. Leela antes de que empeore.

## 6 · Mujer 56 jubilada — cinco cosas más ruidosas
> **Avatar del brief:** 6 · Mujer 56 jubilada que nota el zumbido más fuerte desde que dejó de trabajar
> **Base × dinámica:** UGC talking-head · galería / jardín de casa · CARTEL DE TÍTULO × **ENUMERATIVA**
> **La frase que desarma:** «es normal cuando uno se jubila»
> **Picos (norma de /edicion-aroll):** 1 b-roll por ítem (5) + cartel de título + cartel numerado por ítem

`[HOOK]` Cinco cosas se pusieron más ruidosas desde que me jubilé. Y ninguna hace ruido de verdad. Tengo cincuenta y seis y recién ahora lo entendí.
`[UNO]` La primera, la casa a la mañana. Antes a esa hora yo estaba saliendo para el trabajo. Ahora me quedo en la cocina y el pitido está ahí, esperándome.
`[DOS]` La segunda, la siesta. Me acuesto un rato, no hay nadie en casa, no suena nada, y entonces lo único que se escucha en toda la casa es ese ruido mío.
`[TRES]` La tercera, la lectura. Me compré los libros que no pude leer en cuarenta años y me cuesta pasar de la primera página sin distraerme.
`[CUATRO Y CINCO]` La cuarta, el teléfono con mis nietos. Y la quinta, el silencio de la noche, que antes me gustaba y ahora directamente lo evito prendiendo la tele.
`[PRODUCTO]` El Ginkgo trabaja en el riego de ese oído interno. Yo tomo quince gotas a la mañana y quince a la noche, abajo de la lengua, y sigo con lo mío.
`[OFERTA]` Abajo te dejo dónde lo leí. Fijate si te suena parecido.

## 7 · Marido 58 — la esposa que volvió a dormir
> **Avatar del brief:** 7 · Marido 58 que cuenta cómo su esposa volvió a dormir cuando el zumbido empezó a bajar
> **Base × dinámica:** DUALCAST · comedor (VO mujer —la esposa— pregunta, él responde) × **QA**
> **La frase que desarma:** «ya está, es así»
> **Picos (norma de /edicion-aroll):** b-roll de la cama a las 3 AM + él comprando en el celular + ella durmiendo

`[HOOK]` VO: ¿Qué fue lo que más te preocupa? / A: Que en tres años te compré cinco cosas distintas y ninguna te ayudó al zumbido.
`[DOLOR]` A: Ella se quedaba quieta para no despertarme. Y esa quietud era justo la que me avisaba que no estaba durmiendo, lo hacía para no decirme nada.
`[LA FRASE]` VO: ¿Y qué nos habían dicho en el consultorio? ¿Te acordás? / A: Que ya estaba, que era soportarlo día a día. Iba volviendo y cuando me acordaba esa frase me agarraba una bronca bárbara.
`[MECANISMO]` A: Después leí que ese ruido nace en la circulación del oído, en unos vasos finitos, y que de noche se nota mucho más porque no hay nada que lo tape.
`[PRODUCTO]` A: Ahí encontré el gotero con Ginkgo, que es justo lo que trabaja en ese riego. Se lo compré yo. Son quince gotas a la mañana y quince a la noche.
`[PRUEBA]` VO: ¿Y ahora cómo está? / A: Y ahora se duerme bastante antes. No te voy a decir mucho más que eso, pero para mí que ella se duerma antes ya es un cambio enorme.
`[OFERTA]` A: Si tenés a alguien que pasa por lo mismo, mirá el link de abajo.

## 8 · Enfermera 51 — PIZARRA mono-activo Ginkgo
> **Avatar del brief:** 8 · Enfermera 51 explicando por qué el pitido pasa a segundo plano cuando vuelve el riego
> **Base × dinámica:** PIZARRA (faceless VO) · 7 clips, cámara estática · MONO-ACTIVO GINKGO × **MONO-TEMA**
> **La frase que desarma:** —
> **Picos (norma de /edicion-aroll):** el río se completa pizarra a pizarra (7 clips, el dibujo pasa por 6 estados)

`[HOOK]` El Ginkgo es la hoja más estudiada del mundo para la circulación. Y este es el único dibujo que necesitás para entender por qué sirve acá.
`[EL RÍO]` Mirá este río. Acá arriba baja con toda el agua, y por eso los primeros brazos anchos nunca tienen problema, siempre les llega de sobra.
`[EL OÍDO]` Y en el arroyito más fino de todo el mapa está el oído interno. Por eso es el primero que avisa apenas el caudal de sangre le baja un poquito.
`[QUÉ HACE]` Lo que hace el Ginkgo es ensanchar esos arroyitos para que vuelva a pasar agua. No trabaja sobre el ruido: trabaja sobre el caudal que falta.
`[POR QUÉ SUBLINGUAL]` Y va abajo de la lengua por una sola razón: si lo tragás, se pierde casi todo en el estómago. Así entra directo a la sangre y llega entero.
`[REMATE]` Esa es toda la explicación del Ginkgo. Después, junto con los otros activos, es lo que ayuda a que el pitido vaya pasando a segundo plano.
`[OFERTA]` El mapa completo está explicado en el link de acá abajo.

## 9 · Mujer 53 — la radio prendida todo el día
> **Avatar del brief:** 9 · Mujer 53 que aprendió a taparlo con la radio encendida todo el día
> **Base × dinámica:** FACELESS · VO sobre b-roll mudo (sin cara) × **COMPARATIVA**
> **La frase que desarma:** «tapalo con algo y listo»
> **Picos (norma de /edicion-aroll):** fundido a negro entre bloques + cada aparato con su cartel

`[HOOK]` Tapar el pitido lo alimenta. Yo tardé cuatro años en darme cuenta de eso, con la radio prendida en mi casa desde que me levantaba a la mañana.
`[EL MÉTODO]` Primero fue la radio de la cocina. Después la tele del living aunque no la mirara. Y al final el ventilador de noche, todo el año, hasta en invierno.
`[LO QUE PASA]` Y funciona, en el momento funciona. El problema es que cada vez necesitás un poco más de ruido afuera para tapar el mismo ruido de adentro.
`[EL VUELCO]` Hasta que un día se corta la luz, se apaga todo junto de golpe, y ahí te das cuenta de que ya no podés estar ni un rato en una casa en silencio.
`[MECANISMO]` Porque taparlo no toca la causa. El pitido sale del riego del oído, de unos vasos finísimos a los que les está llegando muy poca sangre.
`[PRODUCTO]` Eso es justo lo que trabaja el Ginkgo en gotas, abajo de la lengua. No tapa el ruido desde afuera: trabaja adentro, que es donde arranca todo.
`[OFERTA]` Hace un mes que no prendo la radio para dormir. El link, abajo.

## 10 · Mujer 52 — las tres y diez de la madrugada
> **Avatar del brief:** 10 · Mujer 52 que se despierta a las tres de la madrugada con el pitido y ya no vuelve a dormir
> **Base × dinámica:** UGC talking-head · dormitorio, luz de velador × **DESPIECE**
> **La frase que desarma:** «tomate algo para dormir»
> **Picos (norma de /edicion-aroll):** el reloj marca 3:10 · techo · vaso de agua · 5:30 en el reloj

`[HOOK]` Me despierto tres y diez todas las madrugadas. Siempre a la misma hora, tengo cincuenta y dos, y hace años que no llego a la mañana de corrido.
`[EL DETALLE]` Y no me despierta un ruido de afuera. Abro los ojos y el pitido ya está sonando, como si hubiera estado ahí toda la noche esperándome a mí.
`[LO QUE SIGUE]` Después vienen las dos horas peores. Miro el techo, hago cuentas, me levanto a tomar agua, y recién a las cinco y media me duermo de nuevo.
`[LA FRASE]` Fui al médico y me dijo que me tomara algo para dormir. Y el problema es que dormida el pitido igual me sigue sonando, no era ese el asunto.
`[MECANISMO]` De noche el cuerpo baja el riego y esas células del oído se quedan más cortas de sangre todavía. Por eso a esa hora se escucha más fuerte.
`[PRODUCTO]` Lo que estoy tomando trabaja justo ahí, en el riego. Son gotas con Ginkgo abajo de la lengua, quince a la mañana y quince a la noche, nada más.
`[PRUEBA]` Lo primero que noté no fue el ruido. Fue que dejé de mirar la hora en el celular a las tres y diez de la madrugada, y para mí eso ya es un montón.
`[OFERTA]` Si te despertás siempre a la misma hora, abajo te dejo el link.

---

# PARTE 2 — B-roll por creativo

| # | Clips que pide el guión |
|---|---|
| 1 | radio de cocina prendida · casa en silencio de noche · vasitos finos del oído (3D) · gotero |
| 2 | pantalla del audiómetro con la curva · auricular de cabina · 3D de células ciliadas · gotero |
| 3 | ella tiñéndose las canas frente al espejo · vaso capilar más fino que un pelo (3D) · gotero |
| 4 | auriculares sobre la almohada · mesa larga del domingo (ella en la punta) · casa a oscuras en silencio · gotero en la mesa. SIN CTA: cierra con las 3 recomendaciones |
| 5 | lámina anatómica rotulada del oído (3D) · tímpano y cera (3D) · capilar de la cóclea (3D) · gotero |
| 6 | cocina vacía a la mañana · siesta con persiana baja · libro abierto sin avanzar · videollamada con nietos · tele prendida de noche · gotero |
| 7 | ella dando vueltas en la cama (silueta, noche) · él mirando el techo · compra en el celular · gotero en la mesita |
| 8 | NINGUNO (formato pizarra) — solo los 7 clips de pizarra + 1 de producto |
| 9 | radio de cocina (cartel RADIO) · tele del living (cartel TELE) · ventilador de noche (cartel VENTILADOR) · corte de luz · casa en silencio · 3D del riego · gotero |
| 10 | despertador digital 3:10 · techo del dormitorio · vaso de agua en la cocina a oscuras · reloj 5:30 · 3D del riego que baja de noche · gotero |

### B-roll NUEVO que hay que generar (no está en el banco)
- **cabina de audiometría**: pantalla con curva, auricular, la mano que señala (c2) — no existe nada de cabina.
- **lámina anatómica rotulada del oído** (c5) — la más creíble del corpus winners y el banco no la tiene.
- **mesa larga del domingo con ocho personas + silla vacía** (c4) — R31 ya lo pidió y sigue faltando.
- **radio de cocina / tele de living / ventilador de noche, cada uno con su cartel** (c9).
- **despertador digital marcando 3:10 y 5:30** (c10).
- **cocina vacía a la mañana · siesta con persiana baja · videollamada con nietos** (c6).
- **toma correcta del gotero** (todos): cabeza derecha, boca apenas abierta, el gotero entra y descarga
  bajo la lengua, **cero gotas cayendo**. El banco quedó sin ninguna usable.

---

# PARTE 3 — Notas de edición

- **Norma de picos:** talking-head 1 pico cada 4 s · enumerativo 1 por ítem · pizarra 1 cada 5 s ·
  dualcast 1 por pregunta. **Nunca más de 6 s sin que cambie nada en pantalla.**
- **c6 lleva CARTEL DE TÍTULO** al abrir: «5 COSAS QUE SE PUSIERON MÁS RUIDOSAS DESDE QUE ME JUBILÉ».
  Estático, safe zone, fuente 140, sin tapar la cara.
- **c8 (pizarra):** 7 clips, cámara estática, **sin b-roll**, subs a `mv 470`. El **río** es el
  **dibujo-constante**: arranca solo el tronco y se completa pizarra a pizarra hasta el oído en la punta.
- **c9 (faceless):** VO sobre b-roll mudo — pipeline `/ugc-broll-ad`, no `/edicion-aroll`.
  Fundido a negro entre bloques (separador de capítulo, robado a NUEVO del corpus winners).
- **c5 (autoridad):** copiar la palanca de R3-C1 — **música rápida sobre montaje lento** y cámara que
  nunca queda fija (paneo/drift permanente). El frasco en la mano en todos los planos.
- **Subs:** amarillo+blanco en las piezas de venta (1, 3, 6, 7, 10) · **blanco puro con sombra** en las
  de autoridad y testimonio (2, 4, 5, 8, 9). El color es decisión de registro, no de gusto.
- **QA obligatorio antes de editar:** escuchar cada clip y descartar el que salga en español neutro;
  y revisar continuidad de voz entre clips del mismo personaje (nunca corte seco donde salta el timbre).

## Estado de edición

**10/10 editados y entregados** en `Downloads/FINAL CLAUDE/` (clips fuente en `Downloads/SAB1 MENTRA/adN/`,
proyectos por capas en `adN/edit/`: `job.json` → `av_nosubs.mp4` → `final.mp4` → `final_fx.mp4`).

| # | Archivo entregado | Dur | B-roll | Música | Subs |
|---|---|---|---|---|---|
| 1 | `mentra_th-cronologica_r32-c1_mujer55.mp4` | 45,9 s | 5 (6,5/min) | Ballerina | blancos |
| 2 | `mentra_dualcast-cabina_r32-c2_fono52.mp4` | 46,4 s | 3 | Inspiring Upbeat | blancos |
| 3 | `mentra_th-comparativa_r32-c3_mujer58.mp4` | 45,4 s | 3 (3,9/min) | SweetMoments | karaoke |
| 4 | `mentra_voxpop_r32-c4_juntada54.mp4` | 57,0 s | 1 (solo ginkgo) | Homeward | blancos |
| 5 | `mentra_dualcast-autoridad_r32-c5_otorrina50.mp4` | 44,9 s | 3 | Background Inspiration | blancos |
| 6 | `mentra_th-enumerativa_r32-c6_jubilada56.mp4` | 45,6 s | 6 (7,8/min) | Corporate VP | blancos + **cartel** |
| 7 | `mentra_dualcast_r32-c7_marido58.mp4` | 44,6 s | 3 | Guy Manor – Longing | karaoke |
| 8 | `mentra_pizarra-ginkgo_r32-c8_enfermera51.mp4` | 45,6 s | **0** (norma pizarra) | Summit Regrace | blancos |
| 9 | `mentra_faceless_r32-c9_mujer53.mp4` | 50,6 s | 12 planos (todo b-roll) | Sci-fi ambient | blancos |
| 10 | `mentra_th-confesional_r32-c10_mujer52.mp4` | 50,7 s | 6 (7,1/min) | Peter Cavallo – Motionless | karaoke |

Karaoke en 3/10 (c3, c7, c10) — el tercio de norma. FX pass estándar en las 10: zoom-out de apertura
1,20x en 4 frames + whoosh, y light-leak 1,8x cada 2 cortes (cada 3 en el c9, que es lento a propósito).

**Las 9 piezas de a-roll se re-renderizaron el 2-ago con el motor de corte nuevo** (fin de voz por
VAD en lugar del timestamp de Whisper): se fueron **11,6 s de cola muerta**, de −0,53 s en el c5 a
−1,83 s en el c2. Guión, subs, b-roll y música quedaron idénticos. El c9 no cambia porque es VO
sobre b-roll y no pasa por `build.py`. Detalle abajo, en *§El corte de cola salía de Whisper*.

### Lo que salió mal y cómo se resolvió
- **c9 (faceless):** el VO de ElevenLabs se montó con una copia parametrizada del builder
  (`SAB1 MENTRA/_build_av9.py`). El `build_av.py` de la skill recorta silencios con `silencedetect
  d=0.25` y en un VO limpio eso **se come la respiración** y la locución sale apurada. Se agregó
  `silence_d` al config (acá va en **1.2**, o sea no corta nada) y un `in` explícito por beat: sin
  eso, un clip que vuelve entra por casi el mismo punto y el segundo pase se lee como repetición.
- **c8:** los clips vienen en **720×1280**, no en 1080×1920 — el build los escala, se pierde algo de
  nitidez. Pedir la pizarra en vertical full desde el motor.
- **c6/c10:** los b-roll de personas del banco son **otra persona** que la avatar (en el c6 la que lee
  es rubia de ~45 contra una avatar canosa de 56). Funciona como ilustración, pero es la costura más
  visible de las dos piezas.

### Dos bloques que se cayeron y quedan caídos (decisión, no faltante)
- **c6 · sin `[MECANISMO]`.** En un enumerativo la lista **ya es** el argumento; explicar por qué se
  puso más ruidoso frena el ritmo justo antes del producto. Va de la quinta al Ginkgo. **7 bloques.**
- **c8 · sin `[LOS ARROYOS]`.** Decía dos veces lo mismo que `[EL OÍDO]`. La pizarra P3 igual se
  dibuja: los arroyitos aparecen mientras corre el bloque siguiente. **7 bloques.**

### Lo que quedó pendiente (necesita clips nuevos, no re-edición)
- **c9 · falta el b-roll B7, la toma correcta del gotero.** Se cubrió con producto del banco
  (ginkgo + frasco con tazas, que además cierra el círculo en la cocina donde arranca la pieza).
- **«treinta gotas por día»:** los bloques de toma dicen «quince a la mañana y quince a la noche»
  pero **nunca el total**. La dosis textual de marca es «30 gotas, 15 a la mañana y 15 a la noche».
  Afecta a c6 y c10 de esta parte de la tanda — se arregla al regenerar esos bloques.
- **El banco sigue sin ninguna toma sublingual que cumpla el molde** (las 12 tienen lengua afuera,
  cabeza atrás o gotas cayendo). Bloqueante para todas las tandas siguientes.

---

## Cambios al promptear (Leandro, sobre el guión escrito)

Los bloques de arriba son los que **realmente se dicen en los clips**. Ocho frases se cambiaron al
generar, todas en **c4, c5 y c7**; el resto de la tanda salió textual. Se sacaron por diff entre los
transcripts de los 73 clips y el guión, filtrando los errores de Whisper (*jingo · arrollito ·
fonoodióloga · apuesto*), que no son cambios.

| # | Bloque | Escrito | Dicho |
|---|---|---|---|
| c4 | RONDA 1 · B | «me siento siempre en la punta, así **engancho la mitad de la conversación**» | «en la punta **de la mesa**, así **puedo enganchar algo** a la conversación» |
| c4 | RONDA 2 · A | «…y me fui de ahí sin entender nada.» | «…sin entender nada, **con muchas dudas**.» |
| c4 | RONDA 3 · C | «**Yo lo tengo con nombre: Mentra Labs.** … y ya **no busqué nada más**.» | «**Hay un gotero buenísimo que me pasó Marce.** … y ya **estoy tranquila**.» |
| c5 | OFERTA | «Leela antes de **resignarte**.» | «Leela antes de **que empeore**.» |
| c7 | HOOK | «¿Qué **fue** lo que más te **preocupó**? / Que en tres años **le** compré cinco cosas y ninguna **le tocó el pitido. Cinco. Y las fui comprando yo.**» | «¿Qué fue lo que más te **preocupa**? / …**te** compré cinco cosas y ninguna **te ayudó al zumbido**.» |
| c7 | DOLOR | «…que no estaba durmiendo, **después de cuarenta años al lado**.» | «…que no estaba durmiendo, **lo hacía para no decirme nada**.» |
| c7 | LA FRASE | «¿Y qué **le** habían dicho **a ella** en el consultorio? / …que era **así nomás. Volvió y me repitió** esa frase» | «¿Y qué **nos** habían dicho en el consultorio? **¿Te acordás?** / …que era **soportarlo día a día**…» |
| c7 | OFERTA | «Si tenés a alguien **así durmiendo al lado**» | «Si tenés a alguien **que pasa por lo mismo**» |

### Los cuatro ejes del cambio

**1 · De frase escrita a frase hablada.** *«engancho la mitad de la conversación»* y *«le tocó el
pitido»* son construcciones que se leen bien y **nadie dice en voz alta**. Se cambiaron por
*«puedo enganchar algo»* y *«te ayudó»*. La medida rara («la mitad de») y el verbo forzado («tocar»
un pitido) son la marca de que el bloque lo escribió alguien, no lo dijo nadie.

**2 · El dualcast del c7 dejó de ser entrevista y pasó a ser conversación de pareja — porque el
encuadre ya lo había decidido.** Tres cambios apuntan al mismo lugar: *le → te*, *«a ella» → «nos»*,
y el *«¿Te acordás?»* agregado. La voz en off ya no es una entrevistadora neutra: **es la esposa**.

Y no fue una elección de copy: **la escena lo obligaba.** El c7 pasa en el living, el hombre tomando
de una taza, filmado en mano **desde un poco más arriba** —alguien parado grabando a alguien
sentado—, sin trípode ni composición. Ese plano dice que **quien sostiene el teléfono es alguien de
la casa**, y quien sostiene el teléfono *es* la voz en off. Yo escribí la imagen como casa y el
diálogo como entrevista; el arreglo salió del lado del audio porque la imagen ya estaba generada.

**Regla que sale de acá (ya en `/prompteo` §2 FASE 0):** encuadre y vínculo son **una sola decisión**
y se toma antes del primer bloque. Casa + cámara en mano + leve picado → la VO es un íntimo (tutea,
dice *«nos»*, no explica nada que el otro ya sepa). Consultorio/cabina + `eye level` + sujeto
compuesto → la VO viene de afuera y ahí sí el dato entra por la pregunta. Corolario técnico: **el
picado hay que promptearlo** — las 10 imágenes de esta tanda salieron con `medium shot at eye level`
por default, que compone el plano y contradice la casa.

**Lo que no se negocia es otra cosa: el CONTRASTE DE VOZ.** El motor genera **timbres casi idénticos
dentro del mismo género y la misma franja etaria**; dos voces que no se distinguen se leen como una
sola persona haciendo dos voces, y ahí se cae la pieza entera. Se cumple por **una de dos vías**:

| Vía | Condición |
|---|---|
| **A · género opuesto** (default) | VO del género contrario al avatar — así van el c2, el c5 y el c7 |
| **B · mismo género con escalón** | **20 años de diferencia como mínimo.** 5 o 10 no alcanzan: dentro de la misma década el timbre es el mismo |

La vía B **abre vínculos que la A no permite** (la hija que entrevista a la madre, el hijo al padre),
así que no es una excepción — es media familia de dualcast que estaba cerrada.

**Lo mismo vale entre las tres personas de un vox-pop, y el c4 de esta tanda no lo cumple:**
mujeres de **54, 57 y 51**, seis años de rango. Las tres suenan igual y el corte entre una y otra no
se lee como cambio de persona — se pierde justo lo que hace fuerte al formato, que son tres personas
distintas coincidiendo. En el próximo vox-pop las tres van escalonadas **30-40 años** (ej. 38 · 55 ·
70), que además suma prueba social por rango etario.

**3 · Fuera el dato que delata el guión.** *«Mentra Labs»* en boca de una entrevistada de vox-pop
convierte la entrevista en publicidad plantada — se sacó y quedó *«un gotero que me pasó Marce»*,
que es como funciona una recomendación real: boca a boca, con nombre de persona, sin marca.
*«después de cuarenta años al lado»* se cayó por lo mismo: nadie le aclara a su propia mujer cuántos
años llevan juntos. Ese dato era para el espectador y se notaba.

**4 · Los dos CTA se movieron.** *«antes de resignarte»* → *«antes de que empeore»* (de identidad
abstracta a consecuencia concreta y con reloj) y *«alguien así durmiendo al lado»* → *«alguien que
pasa por lo mismo»* (de pareja a cualquier vínculo: hijo, hermana, amiga).

### Lo que esto le rompió al sistema

- **El gate de fonemas quedó en rojo en el c7** (HOOK 86 · LA FRASE 134) porque el hook perdió
  *«Cinco. Y las fui comprando yo»* y la frase ganó el *«¿Te acordás?»*. Y acá aparece algo que el
  gate no sabía: **el motor no alarga el clip, acelera el habla.** El bloque de 134 fonemas duró
  7,33 s y el de 86 duró 6,20 s → 18,3 fonemas/s contra 13,9. **El rango 105-112 no controla
  duración: controla ritmo.** Pasarse por arriba atropella, quedarse corto arrastra, y las dos cosas
  en la misma pieza se escuchan como dos personas distintas.
- **La regla de «información concreta» puede pelearse con la verosimilitud.** Los dos datos que se
  cayeron (*cuarenta años*, *Mentra Labs*) los había puesto yo justamente por concretos. El dato
  suma cuando el personaje **tiene razón para decirlo**; en un diálogo entre dos que ya comparten la
  historia, el dato delata. Regla derivada, ya escrita en `/estructura-guion-lalanne`: **en diálogo,
  el dato sale de la boca de quien NO lo sabe (o sea, de la pregunta) o no sale.**

---

## El corte de cola salía de Whisper (fix del motor, 2-ago)

Leandro escuchó una cola mal cortada en el c6 y preguntó por qué el corte dependía de lo que dijera
Whisper en vez de mirar la energía del audio. Tenía razón, y era **un defecto del motor**:

```python
sp_s,_ = speech_bounds(f)     # la función devuelve (start, END) y el END se TIRABA
lead   = sp_s ...             # el ARRANQUE se medía sobre el audio   ✅
a1     = lw + PAD             # el FINAL se medía con el transcript   ❌
```

La herramienta precisa ya existía y ya corría (energía en dB cada 10 ms + planitud espectral, que
separa voz de respiración). El motor la llamaba y descartaba el final.

**Medido sobre los 66 takes de esta tanda:**

| | |
|---|---|
| error medio absoluto (VAD vs Whisper en el final) | **240 ms** |
| peor caso | **640 ms** |
| dentro de ±100 ms | **18 de 66** |

El `PAD` fijo de 160 ms era el parche, y **no puede absorber un error que va de −360 a +640 ms**.
El bloque que Leandro marcó a oído medía **−360 ms**: pidió cortar 400 y le erró por 40.

**El fix necesitó dos vueltas.** La v1 —usar el fin del VAD directo— *alargó* el hook del c6 de 227 a
240 frames. Mirando el perfil de energía apareció por qué: después de la última palabra hay **pulsos
vocálicos de 40-60 ms separados por silencio a −30 dB** (7,24 · 7,33 · 7,49 · 7,68 · 7,89) que no son
habla sino restos del motor. Pasaban el filtro viejo de 60 ms. Dos guardas lo resuelven:

1. **VAD limitado a la ventana previa al ancla `Corte`** — si no, oye el «Corte» hablado como voz.
2. **El último tramo tiene que durar ≥200 ms** — lo que dura una sílaba real de cierre.

Whisper queda de red de seguridad: si los dos discrepan más de 800 ms, el VAD está alucinando
(música, ruido, dos voces) y gana el transcript. Todo en la memoria `corte-fin-por-vad-no-whisper`
y en `/edicion-aroll` §2 regla 4 — donde había una nota vieja que decía *«no uses el VAD end, se
dispara con el room-tone»*: el síntoma era real, la causa no era el room-tone.
