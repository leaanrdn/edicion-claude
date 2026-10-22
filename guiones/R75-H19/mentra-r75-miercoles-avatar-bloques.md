# R75 MIERCOLES 6 — imágenes y bloques

> **Guión:** `mentra-r75-miercoles-6.md`.

## Cómo se llama cada cosa

| nombre | qué es | se pide así |
|---|---|---|
| **bloque Lalanne** | el tramo del arco (HOOK MIEDO · DOLOR · SEMILLA · PRODUCTO · PRUEBA · OFERTA). Puede abarcar **varios** clips. | «el bloque Lalanne de DOLOR» |
| **bloque de guión** | una línea `` `[ETIQUETA]` texto `` del `.md` del guión: **sólo lo que se dice**. Un bloque de guión = **un clip**. | «el bloque de guión de HOOK 1/2» |
| **bloque de producción** · *bloque Veo* · *bloque Veo 3.1* | el pegable completo: `[UGC, …]` + `Audioline:` + `Expresiones:` + `ACCENT:` (+ `At '…'` si lleva acción). **Los tres nombres son lo mismo.** | «el bloque de producción de c5» |
| **prompt de imagen** · *prompt Nanobanana* | el `ugc, iphone shot. …` que genera el **opening frame** del clip. | «el prompt de imagen de la c2» |
| **prompt de Veo** | el **movimiento** del clip, aparte del bloque de producción. | «el prompt de Veo del hook» |
| **audioline** | sólo la línea `Audioline: "…"` de adentro del bloque de producción. | «el audioline del CTA» |
| **relleno** | lo que va **después del `Corte.`** dentro del audioline: el motor lo dice y el trim lo corta. | «el relleno de PRUEBA SOCIAL» |

Doc de bloques de **R75** — RÉPLICAS de 6 winners de OTRAS marcas (`t8`–`t13`: LIPO, Tierra Fértil, Humedex) con el TEXTO DEL CLIENTE verbatim (`MENTRA_RENOVADA_H19.docx`). Parte 2 de 2: la parte 1 (t1–t7) es R74.

De la referencia se copia la FORMA (orden de planos, estilo, encuadre, toma, ritmo, cortes, carteles, música); el contenido de cada plano es lo que dice NUESTRO guión ahí. El producto de la ref pasa a **frasco de gotero Mentra**; la pipeta nunca entra a la boca (3D sublingual). Toda escena de NOCHE pasa a DÍA.

**Piezas 3-6 son VOZ EN OFF sobre b-roll:** c3 y c4 son POV del dueño — la voz la genera Veo SÓLO en los planos A-ROLL (el POV de la imagen madre y sus derivadas: audioline + accent en su prompt de Veo, tramos de 6/8 s, sin lipsync); el resto (splits, 3D, inserts) es b-roll mudo; c5 y c6 — la voz se baja de ElevenLabs en UNA lectura (sección «EL VO»). En ninguna hay avatar a cámara ni bloques de avatar.

Marcadores del docx (Leandro 07-10): `«___»` queda literal en el audioline — **completalo al generar** (c3 DOLOR 1/3: años y pedidos por día · c2 OFERTA 2/2: el código del cupón).


---

## 1 · de t8 (LIPO) — Médico responde: «¿Cuánto tiempo tengo que tomarlo?» (talking-head)

> Referencia `t8` (73 s): **el médico HABLA a cámara sentado a su escritorio** (planos 1, 2, 3, 5, 6, 8, 12, 13, 15, 17 = nuestro a-roll; desde el 15, con el frasco). B-rolls en pantalla completa de 2-4 s: c1-P04 (3D del oído) · P07/P07b · P09/P09b/P09c · P10 (otra mujer con el frasco) · P11 · P14 (mano con el frasco en la cocina); los planos 7 y 11 pueden ser recuadro: medir con `caja_sobre_aroll.py` al editar. **Card del comentario** 0-5,0 s (caja blanca redondeada, casi todo el ancho, y 61-77 %, sin tapar cara ni subtítulo) con el comentario del cliente [EJEMPLO – reemplazar por comentario real]. Cortes SECOS. Subtítulo = el ESTÁNDAR de la casa. Música de su referencia. Endcard (plano 16, 63,9-67,6 s) = RECICLADA.


### ▸ Imagen **Consultorio** (madre)

`Nanobanana Pro:` `ugc, iphone shot. Médico argentino 40 años, barba corta canosa, bata blanca sobre ambo negro, estetoscopio, sentado tras un escritorio de madera, ventana atrás; de frente, mira a cámara, sonriente. Luz de día. Plano medio. no text.`


### ▸ Imagen **ConsultorioFrasco** (derivada)

`Nanobanana Pro:` `Sobre «Consultorio»: frasco de gotero Mentra en la mano izquierda, a la altura del pecho.`


▸ **a-roll: Consultorio**
**[HOOK]** `[UGC, MALE, 40, ARGENTINIAN.] Audioline: "¿Cuánto tiempo tengo que tomar Mentra para ver resultados? No me baja el pitido en el oído con nada. Esto lo tendría que saber todo el mundo. Así es." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.`

▸ **a-roll: Consultorio**
**[HOOK + DOLOR]** `[UGC, MALE, 40, ARGENTINIAN.] Audioline: "La respuesta es tres meses, y te explico por qué. Y también te cuento qué pasa después, así matamos dos pájaros de un tiro. Tenelo muy en cuenta." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.`

▸ **a-roll: Consultorio**
**[DOLOR + SEMILLA DE CONSECUENCIA]** `[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Pero antes: si probaste de todo y nada te lo bajó, no es culpa tuya. Lo que pasa es que el zumbido tiene más de una cosa que lo sostiene. Así de simple." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.`

▸ **a-roll: Consultorio**
**[SEMILLA DE CONSECUENCIA + PRODUCTO]** `[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Atacás una y el resto lo sigue sosteniendo. Y mientras tanto se instala, y cada mes cuesta más bajarlo. El primer mes es el mes del riego y de la calma." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.`

▸ **a-roll: Consultorio**
**[PRODUCTO 1/6]** `[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Las gotas van debajo de la lengua y entran directo a la sangre: el ginkgo mejora la circulación que le llega al oído, y la melisa te baja la ansiedad." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.`

▸ **a-roll: Consultorio**
**[PRODUCTO 2/6]** `[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Por eso lo primero que vas a notar, ya en las primeras dos semanas, es que dormís mejor y el pitido te tiene menos pendiente. Y al mes, la molestia afloja." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.`

▸ **a-roll: Consultorio**
**[PRODUCTO 3/6]** `[UGC, MALE, 40, ARGENTINIAN.] Audioline: "El segundo mes vas a notar que seguís las charlas sin pedir que te repitan, y que el zumbido pasa a segundo plano durante el día. Te lo digo en serio." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.`

▸ **a-roll: Consultorio**
**[PRODUCTO 4/6]** `[UGC, MALE, 40, ARGENTINIAN.] Audioline: "El tercer mes el pitido pesa cada vez menos, dormís de corrido, y la gente te pregunta qué estás haciendo distinto. Mirá lo que te estoy diciendo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.`

▸ **a-roll: Consultorio**
**[PRODUCTO 5/6]** `[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Después tenés dos caminos: podés mantener con buenos hábitos, o cada tanto lo volvés a tomar para sostener. Es algo que casi nadie te explica." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.`

▸ **a-roll: Consultorio**
**[PRODUCTO 6/6]** `[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Son siete activos naturales, melisa, ginkgo, B6, B9, B12, vitamina C y selenio, y se puede sostener en el tiempo. Es un punto clave." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.`

▸ **a-roll: Consultorio**
**[PRODUCTO + PRUEBA SOCIAL]** `[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Quince gotas a la mañana y quince a la noche. Más de 5.000 personas en Argentina ya lo usan para bajarlo. Es una de esas cosas que conviene saber." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.`

▸ **a-roll: ConsultorioFrasco**
**[OFERTA 1/3]** `[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido. Y te lo digo con conocimiento de causa. Es importante que lo sepas." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.`

▸ **a-roll: ConsultorioFrasco**
**[OFERTA 2/3]** `[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Tiene 60 días de garantía: si no notás que baja, te devuelven todo el dinero. Eso es lo que quiero que entiendas. Lo repito porque importa mucho." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.`

▸ **a-roll: ConsultorioFrasco**
**[OFERTA 3/3]** `[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Te dejo acá abajo el link de la tienda oficial: hoy está dos por uno con envío gratis. Y esto le pasa a muchísima gente. Es más común de lo que parece." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.`

### B-ROLL de la pieza (10)

**▸ c1-P04-OIDO-CIRCULACION · render 3d del oído con la circulación que se enciende** (madre) — entra en [PRODUCTO 1/6]

> **estilo:** 3D DIGITAL

> 🏦 **DEL BANCO (no se genera):** `oido/circulacion/r66-c3_blood-vessels-lighting-up.mp4` (6.0 s) — Una animación 3D del oído interno con una hoja de ginkgo que flota y sale del encuadre hacia la derecha.

> ⚠ t8 plano 4 · 13,0-16,9 s · pantalla completa · VIDEO. En la ref es render 3d de células con luz naranja (AMPK) con el médico en off; acá cubre «entran directo a la sangre: el ginkgo mejora la circulación que le llega al oído». Sin rótulo escrito.

**▸ c1-P07-MUJER-DESPIERTA · mujer que se estira descansada en la cama de día** (madre) — entra en [PRODUCTO 2/6]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina 48 años sentada en el borde de una cama hecha, se estira con los brazos arriba, aliviada, de perfil, no mira a cámara. Dormitorio luminoso de día, sábanas claras. no text.`

`Veo 3.1:` `Static camera. She stretches her arms up, breathes in and smiles softly. No dialogue.`

> ⚠ t8 plano 7 · 23,6-27,1 s · insert según el JSON de la ref (el cuadro del medio se ve a pantalla completa: confirmar con caja_sobre_aroll.py antes de editar) · VIDEO. En la ref: mujer de 45 que sonríe mirando sus jeans con un hombre sonriendo atrás, luz cálida; acá cubre «dormís mejor». La ref dura 6,9 s: dos clips (P07 y P07b).

**▸ c1-P07b-CHARLA · pareja charlando en el living, ella sigue la conversación** (madre) — entra en [PRODUCTO 3/6]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina 48 años sentada en el sillón del living charlando con su marido de 52, sonriente y relajada, de perfil, no mira a cámara. Luz cálida de día, plano medio. no text.`

`Veo 3.1:` `Static camera. She listens to him, nods and laughs lightly without asking him to repeat. No dialogue.`

> ⚠ t8 plano 7 (2.ª parte) · 27,1-30,5 s · insert según el JSON de la ref (confirmar con caja_sobre_aroll.py) · VIDEO. Cubre «seguís las charlas sin pedir que te repitan». Misma mujer que P07 (misma ropa).

**▸ c1-P09-MANOS-ALMOHADA · manos de mujer alisando las sábanas de una cama hecha** (madre) — entra en [PRODUCTO 4/6]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Close-up manos de mujer de pie alisando las sábanas claras de una cama hecha, tranquila; no mira a cámara, sólo las manos en cuadro. Dormitorio con luz de día. no text.`

`Veo 3.1:` `Static camera. The hands smooth the sheet and plump the pillow slowly. No dialogue.`

> ⚠ t8 plano 9 · 32,9-36,0 s · pantalla completa · VIDEO. En la ref son manos acomodando el botón del jean (close-up de manos); acá cubre «el pitido pesa cada vez menos, dormís de corrido». La ref dura 9,3 s: tres clips (P09, P09b, P09c).

**▸ c1-P09b-MANOS-TAZA · manos de mujer con una taza en la mesada, relajadas** (madre) — entra en [PRODUCTO 4/6]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Close-up manos de mujer de pie sosteniendo una taza de té en la mesada de una cocina, relajada; no mira a cámara, sólo las manos en cuadro. Luz de ventana de día. no text.`

`Veo 3.1:` `Static camera. The hands lift the cup, hold it warm against the chest and breathe out. No dialogue.`

> ⚠ t8 plano 9 · 36,0-39,1 s · pantalla completa · VIDEO. Cubre «dormís de corrido» (mañana tranquila). Otra habitación que P09 (cocina), mismas manos.

**▸ c1-P09c-AMIGAS · dos amigas conversando, una le pregunta a la otra** (madre) — entra en [PRODUCTO 4/6]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Dos mujeres argentinas de 48 y 50 años sentadas en una mesa de cocina, una le pregunta a la otra con curiosidad, la otra sonriente; ninguna mira a cámara. Plano medio, luz de día. no text.`

`Veo 3.1:` `Static camera. One woman leans in asking something; the other smiles and shrugs. No dialogue.`

> ⚠ t8 plano 9 · 39,1-42,2 s · pantalla completa · VIDEO. Cubre «la gente te pregunta qué estás haciendo distinto». La mujer de la derecha = misma mujer de P07 (misma ropa).

**▸ c1-P10-MUJER-FRASCO · mujer de pie en el living mostrando el frasco de gotero Mentra** (madre) — entra en [PRODUCTO 5/6]

> **estilo:** SELFIE

`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina 48 años de pie en un living luminoso, sostiene un frasco de gotero Mentra en la mano izquierda a la altura del hombro, sonriente, mira a cámara. Plano medio, cardigan verde, luz de día.`

`Veo 3.1:` `Static camera. She raises the bottle slightly, smiles and gives a small nod. No dialogue.`

> ⚠ t8 plano 10 · 42,2-44,7 s · pantalla completa · VIDEO. La ref lo marca a-roll pero es OTRA persona (mujer de cardigan verde con el frasco LIPO, living con sillón gris y plantas) mientras sigue la voz del médico: se trata como b-roll. Boca cerrada o casi. Sin «no text.» por el producto en cuadro.

**▸ c1-P11-ESPEJO · mujer frente al espejo de cuerpo entero, satisfecha** (madre) — entra en [PRODUCTO 6/6]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina 55 años de pie frente a un espejo de cuerpo entero en un dormitorio de día, manos en las caderas, sonriente, mira su reflejo, no mira a cámara. Remera verde oliva, jean. no text.`

`Veo 3.1:` `Static camera. She smooths her shirt, tilts her head and smiles at her reflection. No dialogue.`

> ⚠ t8 plano 11 · 44,7-48,7 s · insert según el JSON de la ref (el cuadro se ve a pantalla completa: confirmar con caja_sobre_aroll.py) · VIDEO. Cubre «siete activos naturales… se puede sostener en el tiempo». Otra mujer que P07/P10.

**▸ c1-P14-MANOS-FRASCO-COCINA · mano abierta con el frasco de gotero Mentra en la mesada de la cocina** (madre) — entra en [PRODUCTO + PRUEBA SOCIAL]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ugc, iphone shot. Close-up mano de mujer, palma abierta junto al frasco de gotero Mentra sobre una mesada de cocina, taza de café y tostada con palta; frasco llena medio cuadro; no mira a cámara. Luz de ventana de día.`

`Veo 3.1:` `Static camera. The open hand stays still beside the bottle while soft sunlight shifts across the counter. No dialogue.`

> ⚠ t8 plano 14 · 59,8-62,0 s · pantalla completa · VIDEO. En la ref la mano muestra una cápsula rosa y el frasco LIPO; acá no hay cápsula: la mano abierta y el frasco Mentra (gotero cerrado, sin gotas). Cubre «quince gotas a la mañana». Sin «no text.» por el producto en cuadro.

**▸ c1-P16-ENDCARD · endcard: placa de oferta (se recicla)** (madre) — entra en [OFERTA 3/3]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ENDCARD RECICLADA (no se genera)`

> ⚠ t8 plano 16 · 63,9-67,6 s · pantalla completa · endcard animada (dos frascos sobre pedestal con rayos dorados y placas 2x1 / ENVÍO GRATIS / 3 CUOTAS SIN INTERÉS / GARANTÍA 30 DÍAS). Se recicla una placa Mentra ya hecha (R68/ad7 animar_endcard_* con 60 días · 2x1 · envío gratis); declarar en diferencias_declaradas.json. Cubre «te dejo acá abajo el link de la tienda oficial: hoy está dos por uno con envío gratis».


---

## 2 · de t9 (LIPO) — «¿Y si lo pido y no me baja?» (talking-head, objeción + garantía)

> Referencia `t9` (46 s): **la mujer HABLA a cámara en selfie, sentada a la mesa del comedor, con el frasco en la mano** (planos 1, 2, 7, 10, 11, 12 = nuestro a-roll). B-rolls: c2-P03 (otra mujer en la puerta de la cocina, preocupada) · c2-P04/P04b (ella misma en otro rincón del living, = MISMA MUJER DEL A-ROLL) · c2-P05, P06, P08, P09 (manos). Sellos y carteles en edición como la ref (23,3-26,8 s caja verde y caja amarilla; 30,3 y 43,3 s blanco sin caja) con texto del cliente. Cortes SECOS. Subtítulo = el ESTÁNDAR de la casa. Música de su referencia. Sin endcard (la ref cierra con el a-roll).

### ▸ Imagen **ComedorFrasco** (madre) — la única del creativo

`Nanobanana Pro:` `ugc, iphone selfie shot. Mujer argentina 48 años, pelo castaño con canas, remera verde azulada, sentada a la mesa del comedor; frasco de gotero Mentra en mano izquierda; de frente, mira a cámara, sonriente. Luz de día. Plano cercano.`


▸ **a-roll: ComedorFrasco**
**[HOOK]** `[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Seguro antes de comprar Mentra dijiste: "¿Y si lo pido y no me baja el pitido en el oído?". Te lo contesto en treinta segundos. Pensalo un segundo." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.`

▸ **a-roll: ComedorFrasco**
**[DOLOR 1/2]** `[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Escuchá: todavía no compraste por la única duda que te frena. Ya probaste cosas que no te hicieron nada, y no querés tirar la plata otra vez. Te juro." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.`

▸ **a-roll: ComedorFrasco**
**[DOLOR 2/2]** `[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Para eso tenés 60 días de garantía: si no notás que el zumbido baja, te devuelven todo el dinero. Esto lo tendría que saber todo el mundo. Así es." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.`

▸ **a-roll: ComedorFrasco**
**[DOLOR + SEMILLA DE CONSECUENCIA]** `[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Ahora que sacamos esa duda, vamos a lo importante. Y mientras dudás, el pitido sigue ahí, y cada mes que pasa se instala un poco más. Es un punto clave." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.`

▸ **a-roll: ComedorFrasco**
**[PRODUCTO 1/3]** `[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Son siete activos en un gotero que va debajo de la lengua: melisa, ginkgo, B6, B9, B12, vitamina C y selenio. Te lo cuento tal cual es." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.`

▸ **a-roll: ComedorFrasco**
**[PRODUCTO 2/3]** `[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Quince gotas a la mañana y quince a la noche. Es una de esas cosas que conviene saber. Y te lo digo con conocimiento de causa. No lo tomes a la ligera." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.`

▸ **a-roll: ComedorFrasco**
**[PRODUCTO 3/3]** `[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Las cápsulas de farmacia no te movieron la aguja porque traen un activo solo, y el zumbido tiene más de una cosa que lo sostiene. Así de simple." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.`

▸ **a-roll: ComedorFrasco**
**[PRODUCTO + PRUEBA SOCIAL + OFERTA]** `[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Este los junta todos. Ya lo usan más de 5.000 personas en Argentina para bajarlo. Lo peor que te puede pasar es seguir igual. Es así, de verdad." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.`

▸ **a-roll: ComedorFrasco**
**[OFERTA 1/2]** `[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Y te lo llevás así: dos por uno, envío gratis a todo el país, y los 60 días de garantía. Es algo que casi nadie te explica. Fijate bien en esto." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.`

▸ **a-roll: ComedorFrasco**
**[OFERTA 2/2]** `[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Y atento a este cupón: con el código ______ tenés un descuento extra arriba de todo. Sí, te lo estoy regalando para que lo uses ahora. El link está acá abajo." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.`

### B-ROLL de la pieza (7)

**▸ c2-P03-MUJER-DUDA · mujer preocupada de pie en la cocina con los anteojos en la mano** (madre) — entra en [HOOK]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina 50 años, pelo castaño a los hombros, suéter beige, de pie en la puerta de una cocina de día, mirando los anteojos en la mano, de frente, preocupada. Plano medio.`

`Veo 3.1:` `Static camera. She turns the glasses in her hand and sighs, worried. No dialogue.`

> ⚠ t9 plano 3 · 9,3-10,93 s · pantalla completa · VIDEO. Es OTRA mujer, filmada por otro (no el avatar del a-roll). En la ref mira de frente, sin hablar, con luz cálida tenue; el subtítulo es el estándar de la casa. Nota: ACTING con persona de otra pieza SELFIE, mezcla de 4 y 5 que la ref hace.

**▸ c2-P04-SELFIE-FRASCO · insert: la misma mujer del a-roll, selfie con el frasco junto a la ventana** (madre) — entra en [DOLOR 2/2]

> **estilo:** SELFIE

`Nanobanana Pro:` `ugc, iphone selfie shot. Mujer argentina 48 años, pelo castaño con canas, aros dorados, remera verde azulada, sentada en un living junto a una ventana, frasco de gotero Mentra en la mano izquierda. Mira a cámara, boca cerrada.`

`Veo 3.1:` `Static camera. Selfie framing, she lifts the Mentra dropper bottle slightly toward the lens. Mouth closed. No dialogue.`

> ⚠ t9 plano 4 (primera parte) · 10,93-14,35 s · insert sobre el a-roll, recuadro con la mujer · VIDEO. = MISMA MUJER DEL A-ROLL, pero en OTRO lugar (living con ventana en vez del comedor). En la ref es la misma selfie hablando; acá va mudo y el audio es el del a-roll.

**▸ c2-P04b-SELFIE-CERCA · insert: la misma mujer, más cerca, gesticulando con el frasco** (madre) — entra en [DOLOR 2/2]

> **estilo:** SELFIE

`Nanobanana Pro:` `ugc, iphone selfie shot. Mujer argentina 48 años, pelo castaño con canas, aros dorados, remera verde azulada, sentada en el comedor, plano muy cercano al rostro, frasco de gotero Mentra a la izquierda del cuadro. Mira a cámara, sonriente.`

`Veo 3.1:` `Static camera. Selfie framing, she tilts her head and smiles, the Mentra dropper bottle still in her hand. Mouth closed. No dialogue.`

> ⚠ t9 plano 4 (segunda parte) · 14,35-17,77 s · insert sobre el a-roll · VIDEO. = MISMA MUJER DEL A-ROLL. Segundo clip para cubrir los 6,8 s del plano (tope 4 s por clip).

**▸ c2-P05-RENDER-ACTIVOS · render 3d: siete activos convergen en un gotero dentro del cuerpo** (madre) — entra en [PRODUCTO 1/3]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3D del torso translúcido de una mujer, siete chorros de líquido de colores distintos que convergen en un gotero de vidrio con líquido rosa al centro, fondo ámbar cálido. Nadie más en cuadro. no text.`

`Veo 3.1:` `Slow push-in. The colored liquid streams spiral toward the glass dropper at the center. No dialogue.`

> ⚠ t9 plano 5 · 17,77-18,97 s · pantalla completa · VIDEO. En la ref un cartel dentro de la imagen dice «8 INGREDIENTES TRABAJANDO JUNTOS» (cápsulas): acá no se genera texto; si va un cartel con «siete activos», va en edición.

**▸ c2-P06-MANOS-GOTERO · manos de mujer con el frasco Mentra en la mesada** (madre) — entra en [PRODUCTO 2/3]

> **estilo:** PRODUCT

> 🏦 **DEL BANCO (no se genera):** `frasco/real/r69-ad1_hand-turning-dropper-bottle.mp4` (6.0 s) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina

> ⚠ t9 plano 6 · 18,97-20,23 s · pantalla completa · VIDEO. En la ref: dos dedos sostienen una cápsula blanca sobre una mesada con luz de sol. Para «quince gotas a la mañana y quince a la noche».

**▸ c2-P08-PASTILLERO-BLANCO · se vuelcan cápsulas de un pote blanco en el pastillero semanal** (madre) — entra en [PRODUCTO 3/3]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ugc, iphone shot. Close-up manos: una mano vuelca un pote blanco de cápsulas azules y blancas en un pastillero semanal de plástico sobre una mesa de madera clara; luz de ventana. Sólo las manos en cuadro. no text.`

`Veo 3.1:` `Static camera. The hand tips the white bottle and capsules fall into the pill organizer. No dialogue.`

> ⚠ t9 plano 8 · 23,07-25,23 s · pantalla completa · VIDEO. Es el producto de farmacia (sin marca, no es Mentra). En la ref sí hay un sello encima en 23,25-26,75 s (caja verde con texto oscuro) y otro de caja amarilla en 25,25-26,25 s; su texto no se lee en el análisis: se decide en edición.

**▸ c2-P09-PASTILLERO-AMBAR · se vuelcan pastillas de un pote ámbar en el mismo pastillero** (derivada de c2-P08-PASTILLERO-BLANCO) — entra en [PRODUCTO 3/3]

> **estilo:** PRODUCT

`Nanobanana Pro:` `Sobre «c2-P08-PASTILLERO-BLANCO»: la mano vuelca ahora un pote ámbar de pastillas amarillas, el pote blanco queda al fondo.`

`Veo 3.1:` `Static camera. The hand tips the amber bottle and yellow pills fall toward the pill organizer. No dialogue.`

> ⚠ t9 plano 9 · 25,23-26,57 s · pantalla completa · VIDEO. Mismo pastillero y misma mesa que plano 8; cambia el pote (ámbar) y las pastillas (amarillas).


---

## 3 · de t10 (Tierra Fértil) — POV dueño: «8 de la noche, este es el último que sale hoy» (VO sobre b-roll)

> Referencia `t10` (51 s): **VOZ EN OFF del dueño sobre POV de sus manos en el depósito** (nadie habla en cuadro). POV del dueño: la voz la genera Veo (audioline + accent en su prompt de Veo, sin lipsync); sin avatar ni imagen de a-roll. 9 BLOQUES A-ROLL (= el POV de la imagen MADRE c3-P01 y sus derivadas; TODOS de 8 s: Veo 3.1 genera de 8 s y en la ref algunas tomas se ven más cortas porque se recortaron en edición), cada uno con SU audioline: ninguno repartido en dos. TODO otro plano de la ref (pallet, comedor, el macro de abajo del split, renders 3D, POV extra) vuelve como B-ROLL MUDO («No dialogue.», sin audioline) con «entra en [bloque]»; en el split del plano 6 arriba habla el a-roll y abajo va el 3D mudo (costura en degradé). Sin texto en pantalla en ningún prompt. Subtítulo = el ESTÁNDAR de la casa. Música de su referencia (parcial). ⚠ `«___»` del DOLOR 1/3 (años · pedidos por día): completarlo al generar.


### B-ROLL de la pieza (21) — 9 bloques A-ROLL con audioline + 12 b-roll MUDO

**▸ c3-P01-MANOS-CAJA · hook: POV manos levantando una caja del pallet** (madre) — entra en [HOOK]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, POV: close-up manos de hombre argentino 45 años de pie levantando una caja de cartón de una pila en un depósito; no mira a cámara, sólo las manos. Portón abierto, luz de noche. no text.`

`Veo 3.1:` `Handheld POV. The hands lift the cardboard box slightly from the stack and steady it. Audioline: hombre argentino de 45 años(no-lipsync): "Ocho de la noche. Este es el último que sale hoy. Todo lo que ves acá atrás ya está cargado y se va. Mañana arrancamos de cero con la pila de hoy. De verdad." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Ocho de' hasta 'hoy.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 1/9 · [HOOK] · 1 plano de 8 s con SU audioline (112 fonemas) · voz de Veo (POV, sin lipsync). t10 plano 1 · 0,0-2,4 s · pantalla completa · VIDEO. POV de manos y antebrazos con manga negra, depósito con camión al fondo (la ref es de noche y el plano también: luz de noche). En edición: cartel del hook arriba (texto del cliente, estilo de la ref: blanco con contorno negro, sin caja, 0-5,2 s).

**▸ c3-P04-MANOS-GESTO · POV manos sosteniendo una caja y abriendo una mano** (derivada de c3-P01-MANOS-CAJA) — entra en [DOLOR 1/3]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c3-P01-MANOS-CAJA»: una mano sostiene una caja y la otra se abre palma arriba en gesto de 'somos muchos'. Mismo depósito, misma luz.`

`Veo 3.1:` `Handheld POV. One hand holds the box while the other opens palm-up in a small gesture. Audioline: hombre argentino de 45 años(no-lipsync): "Y te cuento algo: hace ___ años esto era yo solo, embalando en el comedor de mi casa, con ___ pedidos por día. Hoy somos un equipo y no damos abasto. Tal cual." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Y te' hasta 'abasto.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 2/9 · [DOLOR 1/3] · 1 plano de 8 s con SU audioline (112 fonemas) · voz de Veo (POV, sin lipsync). t10 plano 4 · 7,6-11,4 s · pantalla completa · VIDEO. A-ROLL del tramo [DOLOR 1/3]; encima entra c3-P04b-COMEDOR (mudo, 2.ª mitad del plano de la ref).

**▸ c3-P05-FRASCO-MANO · mano sosteniendo el frasco de gotero Mentra en el depósito** (derivada de c3-P01-MANOS-CAJA) — entra en [DOLOR 2/3]

> **estilo:** PRODUCT

`Nanobanana Pro:` `Sobre «c3-P01-MANOS-CAJA»: una mano sostiene ahora un frasco de gotero Mentra que llena medio cuadro, de frente; pallets borrosos atrás. Misma luz.`

`Veo 3.1:` `Handheld POV. The hand holds the bottle steady and tilts it slightly toward the camera. Audioline: hombre argentino de 45 años(no-lipsync): "No cambió el marketing: cambió que la gente lo probó y le bajó el pitido. Y es por algo que casi nadie sabe. Esto lo tendría que saber todo el mundo." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'No cambió' hasta 'sabe.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 3/9 · [DOLOR 2/3] · 1 plano de 8 s con SU audioline (112 fonemas) · voz de Veo (POV, sin lipsync). t10 plano 5 · 15,2-19,0 s · pantalla completa · VIDEO. A-ROLL del tramo [DOLOR 2/3]; en la ref la mano sostiene el pote TierraFertil con el depósito atrás: el frasco de gotero Mentra entra acá porque la ref muestra el producto (regla réplica 02-10). Sin «no text.» por el producto en cuadro. Encima entra c3-P05b-ETIQUETA (mudo).

**▸ c3-P06-ARRIBA-OREJA · POV mano que se toca la oreja en el depósito** (derivada de c3-P01-MANOS-CAJA) — entra en [DOLOR 3/3]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c3-P01-MANOS-CAJA»: una mano se aprieta la oreja, cansado; sólo la mano y el antebrazo, pallets borrosos atrás. Misma luz.`

`Veo 3.1:` `Handheld POV. The hand presses behind the ear, rubs once, and drops. Audioline: hombre argentino de 45 años(no-lipsync): "El pitido en el oído casi siempre nace en la poca sangre que le llega al oído. Y desde ahí, por más que pruebes cosas, el zumbido sigue sonando. Así es." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'El pitido' hasta 'sonando.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 4/9 · [DOLOR 3/3] · 1 plano de 8 s con SU audioline (112 fonemas) · voz de Veo (POV, sin lipsync). SPLIT arriba-abajo 22,9-26,9 s de la ref: ARRIBA = este a-roll (el que habla) · ABAJO = c3-P06-ABAJO-SANGRE (mudo), costura en degradé. t10 plano 6 · 22,9-26,9 s · VIDEO. A-ROLL del tramo [DOLOR 3/3] = mitad de ARRIBA del split de la ref (arriba una mano con tierra seca, abajo un macro): acá arriba la mano en la oreja (habla) y abajo c3-P06-ABAJO-SANGRE (mudo). El tramo sigue con c3-P06c-CEREBRO (mudo, full).

**▸ c3-P07-GINKGO-CAJA · POV manos con una caja de envío abierta y hojas de ginkgo** (derivada de c3-P01-MANOS-CAJA) — entra en [SEMILLA DE CONSECUENCIA + PRODUCTO]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c3-P01-MANOS-CAJA»: las manos sostienen una caja de cartón abierta con hojas frescas de ginkgo biloba adentro. Mismo depósito, misma luz.`

`Veo 3.1:` `Handheld POV. The hands tilt the open box so the green ginkgo leaves catch the light. Audioline: hombre argentino de 45 años(no-lipsync): "Y si no vas a eso, se instala: el cerebro se acostumbra a escucharlo y cada mes cuesta más bajarlo. El ginkgo mejora el riego que le llega al oído. Posta." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Y si' hasta 'oído.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 5/9 · [SEMILLA DE CONSECUENCIA + PRODUCTO] · 1 plano de 8 s con SU audioline (116 fonemas) · voz de Veo (POV, sin lipsync). t10 plano 7 · 29,9-31,9 s · pantalla completa · VIDEO. A-ROLL del tramo [SEMILLA DE CONSECUENCIA + PRODUCTO]. Ginkgo nombrado: las hojas deben ser REALES (si no sale, usar clip real del banco `ingredientes/real/r20-ginkgo_*`). El render 3D de neuronas (c3-P08) entra encima, mudo.

**▸ c3-P08c-MANOS-FRASCO-SIETE · POV manos con el frasco de gotero Mentra y una caja contra el pecho** (derivada de c3-P01-MANOS-CAJA) — entra en [PRODUCTO]

> **estilo:** PRODUCT

`Nanobanana Pro:` `Sobre «c3-P01-MANOS-CAJA»: las manos sostienen ahora un frasco de gotero Mentra y una caja cerrada contra el pecho. Mismo depósito, misma luz.`

`Veo 3.1:` `Handheld POV. The hands turn the Mentra bottle slowly so the front of the bottle faces the lens. Audioline: hombre argentino de 45 años(no-lipsync): "La melisa te baja la ansiedad y te ayuda a dormir. Y la B6, la B9, la B12, la vitamina C y el selenio completan los siete. Clarísimo." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'La melisa' hasta 'siete.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 6/9 · [PRODUCTO] · 1 plano de 8 s con SU audioline (112 fonemas) · voz de Veo (POV, sin lipsync). POV GEMELO (a-roll) para llevar la voz del tramo [PRODUCTO] (la melisa y los siete activos): en la ref el plano 8 (31,9-36,8 s) es un render 3d, que acá vuelve como b-roll mudo (c3-P08, c3-P08b) encima de este audio. Mismas manos y mismo depósito que c3-P01 · VIDEO.

**▸ c3-P10b-MANOS-GOTERO-5000 · POV manos con el frasco de gotero Mentra frente a una pila de cajas** (derivada de c3-P01-MANOS-CAJA) — entra en [PRODUCTO + PRUEBA SOCIAL]

> **estilo:** PRODUCT

`Nanobanana Pro:` `Sobre «c3-P01-MANOS-CAJA»: las manos sostienen ahora un frasco de gotero Mentra frente a una pila de cajas de envío. Mismo depósito, misma luz.`

`Veo 3.1:` `Handheld POV. One hand lifts the bottle toward the lens while the other rests on a stack of shipping boxes. Audioline: hombre argentino de 45 años(no-lipsync): "Quince gotas debajo de la lengua a la mañana y quince a la noche. Hoy son más de 5.000 personas en Argentina las que lo usan para bajarlo. Es así." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Quince gotas' hasta 'bajarlo.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 7/9 · [PRODUCTO + PRUEBA SOCIAL] · 1 plano de 8 s con SU audioline (112 fonemas) · voz de Veo (POV, sin lipsync). POV GEMELO (a-roll) para llevar la voz del tramo [PRODUCTO + PRUEBA SOCIAL] (las quince gotas y las 5.000 personas): en la ref los planos 9-10 (36,8-40,9 s) son POV manos + render 3d, que acá vuelven como b-roll mudo (c3-P09 sublingual, c3-P10 Argentina) encima de este audio · VIDEO.

**▸ c3-P11-PILA-MANANA · POV manos apoyando una caja arriba de la pila de mañana** (derivada de c3-P01-MANOS-CAJA) — entra en [OFERTA 1/2]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c3-P01-MANOS-CAJA»: las manos apoyan una caja arriba de una pila de cajas. Mismo depósito, misma luz.`

`Veo 3.1:` `Handheld POV. The hands set the box on top of the stack and press it into place. Audioline: hombre argentino de 45 años(no-lipsync): "Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido. Si comprás ahora, entrás en la pila de mañana. Tenelo muy en cuenta." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Si seguís' hasta 'mañana.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 8/9 · [OFERTA 1/2] · 1 plano de 8 s con SU audioline (112 fonemas) · voz de Veo (POV, sin lipsync). t10 plano 11 · 40,9-48,2 s · pantalla completa · VIDEO. A-ROLL del tramo [OFERTA 1/2]; encima entra c3-P11c-ESPERANDO (mudo).

**▸ c3-P11b-DOS-FRASCOS · POV manos con una caja abierta y dos frascos de gotero Mentra** (derivada de c3-P01-MANOS-CAJA) — entra en [OFERTA 2/2]

> **estilo:** PRODUCT

`Nanobanana Pro:` `Sobre «c3-P01-MANOS-CAJA»: las manos sostienen una caja de cartón abierta con dos frascos de gotero Mentra iguales adentro, que llenan medio cuadro. Mismo depósito, misma luz.`

`Veo 3.1:` `Handheld POV. The hands hold the open box steady so the two bottles stay in view. Audioline: hombre argentino de 45 años(no-lipsync): "El link está acá abajo: dos por uno con envío gratis, y 60 días de garantía. Si vos no notás que baja, te vamos a devolver todo el dinero, sin excusas." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'El link' hasta 'excusas.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 9/9 · [OFERTA 2/2] · 1 plano de 8 s con SU audioline (119 fonemas) · voz de Veo (POV, sin lipsync). t10 plano 11 (cola) / 12 · pantalla completa · VIDEO. A-ROLL del tramo [OFERTA 2/2]: cubre «dos por uno con envío gratis». Sin «no text.» por el producto en cuadro. Encima entra c3-P12-DEVUELVO (mudo, último plano de la ref).

**▸ c3-P02-MANOS-APOYADAS · POV manos apoyadas sobre la caja ya cargada** (derivada de c3-P01-MANOS-CAJA) — entra en [HOOK]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c3-P01-MANOS-CAJA»: las manos apoyadas sobre una caja de cartón en una pila; ahora un camión al fondo por el portón abierto. Mismo depósito, misma luz.`

`Veo 3.1:` `Handheld POV. The hands pat the top of the box twice, as if closing the day's last load. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t10 plano 2 · 2,4-5,3 s · pantalla completa · VIDEO. Mismo depósito que P01, otro encuadre (más bajo, manos abiertas sobre la caja). El cartel del hook sigue encima (0-5,2 s).

**▸ c3-P03-PILA · pallet con la pila de cajas del día** (madre) — entra en [HOOK]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Pallet alto de cajas de cartón apiladas envueltas en film transparente en un depósito de envíos, plano general de frente, sin personas; estantes y escritorio al fondo, portón abierto con luz de noche. no text.`

`Veo 3.1:` `Static camera. The wrapped pallet stands still; dust floats in the night light from the open door. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t10 plano 3 · 5,3-7,6 s · pantalla completa · VIDEO. Plano general del pallet, sin manos ni personas (la ref muestra la pila a la derecha, camión al fondo).

**▸ c3-P04b-COMEDOR · manos embalando una caja en la mesa del comedor** (madre) — entra en [DOLOR 1/3]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, POV: close-up manos de hombre argentino 45 años sentado cerrando con cinta una caja de cartón sobre la mesa de un comedor; no mira a cámara, sólo las manos. Comedor, luz de noche de lámpara. no text.`

`Veo 3.1:` `Static camera. The hands pull packing tape across the top of the box and press it flat. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t10 plano 4 (2.ª mitad) · 11,4-15,2 s · pantalla completa · VIDEO. Cubre «esto era yo solo, embalando en el comedor de mi casa»; en la ref este tramo sigue siendo el depósito, acá se agrega el comedor porque nuestro guión lo dice. Mismo hombre (manos, manga negra).

**▸ c3-P05b-ETIQUETA · manos pegando una etiqueta de envío en una caja de goteros** (derivada de c3-P01-MANOS-CAJA) — entra en [DOLOR 2/3]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c3-P01-MANOS-CAJA»: las manos pegan una etiqueta de envío en una caja sobre un pallet. Mismo depósito, misma luz.`

`Veo 3.1:` `Handheld POV. The hands smooth a shipping label onto the box and slide it toward the next one. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t10 plano 5 (2.ª mitad) · 19,0-22,9 s · pantalla completa · VIDEO. Cubre «la gente lo probó y le bajó el pitido» (más pedidos); en la ref el plano es un solo tramo de 7,7 s con el pote.

**▸ c3-P06-ABAJO-SANGRE · split abajo: render 3d del oído con poca sangre llegando** (madre) — entra en [DOLOR 3/3]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3d macro del oído interno, vasos capilares finos y casi vacíos, apenas un hilo de sangre rojo oscuro que llega, textura seca y tensa, fondo oscuro liso. Nadie más en cuadro. Sin texto.`

`Veo 3.1:` `Slow push-in. A thin thread of dark red blood barely moves through the narrow vessels, which stay tense and dry. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo) · SPLIT: MITAD DE ABAJO bajo el a-roll c3-P06-ARRIBA-OREJA (que habla), costura en degradé. t10 plano 6 · 22,9-26,9 s · pantalla dividida arriba-abajo (mitad de abajo, macro) · VIDEO. En la ref abajo hay el macro de tierra agrietada; acá el 3D del oído con poca sangre. Costura: degradé (regla del split).

**▸ c3-P06c-CEREBRO · render 3d del cerebro con una zona naranja que se instala** (madre) — entra en [SEMILLA DE CONSECUENCIA + PRODUCTO]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3d de un cerebro humano de perfil con una zona naranja luminosa que crece y se fija en el área auditiva, fondo oscuro liso. Nadie más en cuadro. Sin texto.`

`Veo 3.1:` `Slow push-in. The orange zone pulses and widens slowly, locking into the auditory area. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t10 plano 6 (cola) · 26,9-29,9 s · pantalla completa · VIDEO. Cubre «se instala: el cerebro se acostumbra a escucharlo». La ref no tiene un clip propio en este tramo (sigue el macro de la tierra); se agrega para cubrir nuestro guión más largo.

**▸ c3-P08-NEURONAS · render 3d de neuronas que se calman con luz azul** (madre) — entra en [PRODUCTO]

> **estilo:** 3D DIGITAL

> 🏦 **DEL BANCO (no se genera):** `otros/varios/r66-c3_red-pulse-fades-to-blue.mp4` (6.0 s) — Una representación 3D de un cerebro humano muestra una zona de inflamación roja que cambia gradualmente a púrpura y finalmente a un azul calmante.

> ⚠ t10 plano 8 · 31,9-34,4 s · pantalla completa · VIDEO. Render 3d como el plano 8 de la ref (raíz con microorganismos); acá cubre «la melisa te baja la ansiedad y te ayuda a dormir». Se acelera a 1,07× si la acción no entra.

**▸ c3-P08b-SIETE · render 3d de siete esferas de luz entrando a un capilar** (madre) — entra en [PRODUCTO]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3d de siete esferas de luz de distintos colores que entran una a una a un vaso capilar translúcido y lo iluminan por dentro, fondo oscuro liso. Nadie más en cuadro. Sin texto.`

`Veo 3.1:` `Slow push-in. Seven glowing spheres flow one by one into the translucent vessel, lighting it from inside. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t10 plano 8 (2.ª parte) · 34,4-36,8 s · pantalla completa · VIDEO. Cubre «B6, B9, B12, vitamina C y selenio completan los siete» sin enumerar los activos en imagen.

**▸ c3-P09-SUBLINGUAL · 3D sublingual: las gotas se absorben debajo de la lengua** (madre) — entra en [PRODUCTO + PRUEBA SOCIAL]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3d de dos gotas rosas que caen sobre el tejido bajo la lengua y se absorben hacia los vasos finos, corte anatómico, fondo oscuro liso. Nadie más en cuadro. Sin texto.`

`Veo 3.1:` `Slow push-in. Two pink drops land on the tissue under the tongue and sink into the tiny vessels. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t10 plano 9 · 36,8-38,7 s · pantalla completa · VIDEO. o DEL BANCO sublingual/ (p. ej. the_drops_absorb_und_*). La ref es POV con la caja; «debajo de la lengua» pide el 3D sublingual (la pipeta nunca va a la boca).

**▸ c3-P10-ARGENTINA · render 3d del mapa de Argentina con miles de puntos de luz** (madre) — entra en [PRODUCTO + PRUEBA SOCIAL]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3d del mapa de Argentina hecho de miles de puntos de luz cálidos que se encienden desde varias ciudades, fondo oscuro liso. Nadie más en cuadro. Sin texto.`

`Veo 3.1:` `Slow push-in. Thousands of warm points of light switch on across the map one after another. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t10 plano 10 · 38,7-40,9 s · pantalla completa · VIDEO. Render 3d como el plano 10 de la ref (planta con líquido negro); cubre «más de 5.000 personas en Argentina». Sin número escrito en imagen.

**▸ c3-P11c-ESPERANDO · manos que golpean los dedos sobre una caja esperando** (derivada de c3-P01-MANOS-CAJA) — entra en [OFERTA 1/2]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c3-P01-MANOS-CAJA»: las manos apoyadas en una caja de cartón, los dedos golpean la tapa con impaciencia. Mismo depósito, misma luz.`

`Veo 3.1:` `Static camera. The fingers tap on the box lid slowly, restless, then stop. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t10 plano 11 (parte) · 43,5-46,0 s · pantalla completa · VIDEO. Cubre «si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido»; plano agregado, la ref no lo tiene.

**▸ c3-P12-DEVUELVO · POV manos que entregan la caja cerrada** (derivada de c3-P01-MANOS-CAJA) — entra en [OFERTA 2/2]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c3-P01-MANOS-CAJA»: las manos ofrecen hacia cámara una caja cerrada; una la sostiene y la otra señala. Mismo depósito, misma luz.`

`Veo 3.1:` `Handheld POV. The hands extend the closed box toward the camera, then one hand makes a small reassuring gesture. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t10 plano 12 · 48,2-50,7 s · pantalla completa · VIDEO. Último plano de la ref (no hay endcard en t10): cubre «te vamos a devolver todo el dinero, sin excusas». Un clip ≤ 2,6 s; si la VO sigue después, queda este plano o una placa Mentra reciclada declarada.


---

## 4 · de t11 (Tierra Fértil) — POV: «Despachamos más rápido de lo que fabricamos» (VO sobre b-roll)

> Referencia `t11` (51 s): **VOZ EN OFF del mismo dueño sobre POV de la producción**: mesa de envasado, frascos, cajas; pantallas DIVIDIDAS arriba-abajo en los planos 7-10 y 12 (arriba el POV/el dueño, abajo un render 3d). POV del dueño: la voz la genera Veo (audioline + accent en su prompt de Veo, sin lipsync). 9 BLOQUES A-ROLL (= el POV de la imagen MADRE c4-P01 y sus derivadas; TODOS de 8 s: Veo 3.1 genera de 8 s y en la ref algunas tomas se ven más cortas porque se recortaron en edición), cada uno con SU audioline: ninguno repartido en dos. Las pantallas DIVIDIDAS de la ref vuelven como en la ref: ARRIBA = el a-roll que habla, ABAJO = el render 3D mudo (costura en degradé); todo otro plano (cutaways, 3D, inserts, otro lugar/persona) es B-ROLL MUDO («No dialogue.») con «entra en [bloque]». Sin texto en pantalla en ningún prompt. Sin música (la ref no tiene). Subtítulo = el ESTÁNDAR de la casa, en la costura del split. Sin endcard (la ref cierra con el producto).


### B-ROLL de la pieza (36) — 9 bloques A-ROLL con audioline + 27 b-roll MUDO

**▸ c4-P01-MESA-IZQ · POV manos abiertas señalando una bandeja de frascos sobre la mesa de acero** (madre) — entra en [HOOK + DOLOR]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, POV: close-up manos de hombre argentino 45 años de pie, palmas arriba, señalando una bandeja de frascos de gotero Mentra sobre una mesa de acero; no mira a cámara, sólo las manos. Taller, luz de día.`

`Veo 3.1:` `Static camera. The open hands sway slightly toward the tray of bottles. Audioline: hombre argentino de 45 años(no-lipsync): "Esta pila es lo que sale hoy, y esta otra es lo que tenemos hecho. Y acá está el problema. Despachamos más rápido de lo que podemos producir. Clarísimo." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Esta pila' hasta 'producir.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 1/9 · [HOOK + DOLOR] · 1 plano de 8 s con SU audioline (112 fonemas) · voz de Veo (POV, sin lipsync). t11 plano 1 · 0,0-1,5 s · pantalla completa · VIDEO. POV filmado por el dueño, sector PRODUCCIÓN/ENVASADO (c3 es la pila de envíos). Sin «no text.» por el producto en cuadro. En edición: cartel «POV: …» redondeado blanco arriba, estilo de la ref.

**▸ c4-P07-FRASCO-MANO · POV manos sosteniendo un frasco de gotero Mentra al pecho** (derivada de c4-P01-MESA-IZQ) — entra en [DOLOR 1/3]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: las manos sostienen un frasco de gotero Mentra al pecho; cajas de cartón detrás. Mismo taller, misma luz.`

`Veo 3.1:` `Static camera. The hands turn the bottle slightly in the light. Audioline: hombre argentino de 45 años(no-lipsync): "Y no es por vender más: es porque esto lleva tiempo hacerlo. Cada tanda lleva los siete activos en su dosis, y eso no se acelera. Pensalo un segundo." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Y no' hasta 'acelera.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 2/9 · [DOLOR 1/3] · 1 plano de 8 s con SU audioline (112 fonemas) · voz de Veo (POV, sin lipsync). SPLIT arriba-abajo 9,8-13,1 s de la ref: ARRIBA = este a-roll (el que habla) · ABAJO = c4-P07b-ACTIVOS-3D (mudo), costura en degradé. t11 plano 7 · 9,8-16,5 s · VIDEO. A-ROLL del tramo [DOLOR 1/3] = mitad de ARRIBA del split de la ref (arriba el POV, abajo un render 3d). El cartel de palabras clave de la ref va como subtítulo estándar.

**▸ c4-P10b-MANOS-TAPA · POV manos cerrando la tapa de un frasco de gotero Mentra** (derivada de c4-P01-MESA-IZQ) — entra en [DOLOR 2/3]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: las manos cierran con fuerza la tapa de un frasco de gotero Mentra sobre la mesa de acero; plano a la altura del pecho. Mismo taller.`

`Veo 3.1:` `Static camera. The hands press the cap of the bottle down firmly and let it rest on the steel table. Audioline: hombre argentino de 45 años(no-lipsync): "Si lo apurás, te queda un frasco que no sirve, y eso no lo vamos a mandar. Preferimos ir atrasados antes que mandarte algo que no te baje el pitido. Así es." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Si lo' hasta 'pitido.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 3/9 · [DOLOR 2/3] · 1 plano de 8 s con SU audioline (116 fonemas) · voz de Veo (POV, sin lipsync). POV GEMELO (a-roll) para llevar la voz del tramo [DOLOR 2/3]: en la ref los planos 9-10 (17,53-19,0 s) son un split con el dueño sellando el frasco de perfil (c4-P09, c4-P10, mudos) y abajo c4-P09b (3D) · VIDEO.

**▸ c4-P12-HOJAS-SECAS · POV mano desmenuzando hojas de ginkgo secas** (derivada de c4-P01-MESA-IZQ) — entra en [DOLOR 3/3]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: una mano sostiene hojas de ginkgo secas y quebradizas sobre la mesa de acero; la otra apoyada al borde. Mismo taller.`

`Veo 3.1:` `Static camera. The fingers crumble the dry leaves slowly. Audioline: hombre argentino de 45 años(no-lipsync): "¿Y para qué sirve? El pitido en el oído casi siempre nace en la poca sangre que le llega al oído. Esto lo tendría que saber todo el mundo. Ojo con esto." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde '¿Y para' hasta 'oído.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 4/9 · [DOLOR 3/3] · 1 plano de 8 s con SU audioline (112 fonemas) · voz de Veo (POV, sin lipsync). SPLIT arriba-abajo 26,0-29,9 s de la ref: ARRIBA = este a-roll (el que habla) · ABAJO = c4-P12b-OIDO-POCA-SANGRE-3D (mudo), costura en degradé. t11 plano 12 · 26,0-33,9 s · VIDEO. A-ROLL del tramo [DOLOR 3/3] = mitad de ARRIBA del split de la ref (arriba la mano con tierra seca, abajo un macro).

**▸ c4-P13-ESTO-VA-AHI · POV manos abiertas hacia la mesa con frascos apilados** (derivada de c4-P01-MESA-IZQ) — entra en [DOLOR + SEMILLA DE CONSECUENCIA + PRODUCTO]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: manos abiertas, palmas arriba, hacia la mesa con frascos de gotero Mentra apilados y una caja de cartón debajo. Mismo taller.`

`Veo 3.1:` `Static camera. The open hands present the table of bottles. Audioline: hombre argentino de 45 años(no-lipsync): "Y desde ahí, por más que te cuides, el zumbido no baja. Y cuanto más lo dejás, más se instala, y más cuesta bajarlo. Esto va justo ahí. Es un punto clave." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Y desde' hasta 'ahí.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 5/9 · [DOLOR + SEMILLA DE CONSECUENCIA + PRODUCTO] · 1 plano de 8 s con SU audioline (112 fonemas) · voz de Veo (POV, sin lipsync). t11 plano 13 · 33,87-35,8 s · pantalla completa · VIDEO. Plano del bloque; cubre «Esto va justo ahí».

**▸ c4-P14g-MANOS-HOJAS-FRASCO · POV manos con un frasco de gotero Mentra junto a hojas de ginkgo y melisa** (derivada de c4-P01-MESA-IZQ) — entra en [PRODUCTO]

> **estilo:** PRODUCT

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: las manos sostienen un frasco de gotero Mentra junto a hojas verdes de ginkgo y una ramita de melisa sobre la mesa de acero. Mismo taller.`

`Veo 3.1:` `Static camera. The hands set the bottle down beside the green leaves and open one palm toward them. Audioline: hombre argentino de 45 años(no-lipsync): "El ginkgo mejora el riego del oído, la melisa te baja la ansiedad y te ayuda a dormir, y las vitaminas B6, B9, B12, Es así, de verdad." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'El ginkgo' hasta 'B12,'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 6/9 · [PRODUCTO] · 1 plano de 8 s con SU audioline (112 fonemas) · voz de Veo (POV, sin lipsync). t11 plano 14 · 39,0-41,6 s · pantalla completa · [PRODUCTO] (ginkgo, melisa, vitaminas) · VIDEO.

**▸ c4-P14h-MANOS-FRASCO-FILAS · POV manos con un frasco de gotero Mentra frente a filas de frascos** (derivada de c4-P01-MESA-IZQ) — entra en [PRODUCTO + PRUEBA SOCIAL]

> **estilo:** PRODUCT

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: las manos sostienen un frasco de gotero Mentra al pecho frente a varias filas de frascos alineados sobre la mesa de acero. Mismo taller.`

`Veo 3.1:` `Static camera. The hands hold the bottle steady while the rows of bottles stay behind it. Audioline: hombre argentino de 45 años(no-lipsync): "C y el selenio completan la fórmula. Quince gotas debajo de la lengua a la mañana y quince a la noche. Ya lo usan más de 5.000 personas en Argentina." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'C y' hasta 'Argentina.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 7/9 · [PRODUCTO + PRUEBA SOCIAL] · 1 plano de 8 s con SU audioline (117 fonemas) · voz de Veo (POV, sin lipsync). t11 plano 14 · 35,8-39,0 s · pantalla completa · [PRODUCTO + PRUEBA SOCIAL] (quince gotas y más de 5.000 personas) · VIDEO.

**▸ c4-P15-FABRICADO-SALE · POV manos abiertas hacia los frascos terminados** (derivada de c4-P01-MESA-IZQ) — entra en [OFERTA 1/2]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: manos abiertas hacia la mesa con frascos de gotero Mentra apilados en tres filas; al fondo, tanques de acero. Mismo taller.`

`Veo 3.1:` `Static camera. The open hands gesture toward the finished bottles. Audioline: hombre argentino de 45 años(no-lipsync): "Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido. Lo que está hecho sale; lo demás tiene que esperar a la próxima tanda." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Si seguís' hasta 'tanda.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 8/9 · [OFERTA 1/2] · 1 plano de 8 s con SU audioline (112 fonemas) · voz de Veo (POV, sin lipsync). t11 plano 15 · 41,6-45,1 s · pantalla completa · VIDEO. Cubre «lo que está hecho sale; lo demás tiene que esperar a la próxima tanda».

**▸ c4-P15c-LINK-ABAJO · POV mano que señala el piso y mesa con frascos a la derecha** (derivada de c4-P01-MESA-IZQ) — entra en [OFERTA 2/2]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: una mano señala el piso de cemento y la otra se abre; a la derecha, la mesa con frascos de gotero Mentra. Mismo taller.`

`Veo 3.1:` `Static camera. The hand points downward twice. Audioline: hombre argentino de 45 años(no-lipsync): "El link está acá abajo: dos por uno con envío gratis, y 60 días de garantía. Si vos no notás que baja, te vamos a devolver todo el dinero, sin excusas." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'El link' hasta 'excusas.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC`

> ⚠ 🎙 BLOQUE 9/9 · [OFERTA 2/2] · 1 plano de 8 s con SU audioline (119 fonemas) · voz de Veo (POV, sin lipsync). t11 plano 15 · 45,1-48,97 s · pantalla completa · VIDEO. Plano del bloque [OFERTA 2/2]; cubre «el link está acá abajo».

**▸ c4-P02-MESA-DER · POV manos hacia la mesa con los frascos terminados** (derivada de c4-P01-MESA-IZQ) — entra en [HOOK + DOLOR]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: las manos se abren ahora hacia una mesa de acero con cinco frascos de gotero Mentra apilados y cajas de cartón debajo. Mismo taller, misma luz.`

`Veo 3.1:` `Static camera. The hands gesture slowly toward the bottles on the steel table. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t11 plano 2 · 1,5-3,57 s · pantalla completa · VIDEO. Mismo POV que P01 pero cámara girada a la mesa de frascos (diferenciar encuadre y acción).

**▸ c4-P03-PROBLEMA · POV manos abiertas ante la línea de envasado** (derivada de c4-P01-MESA-IZQ) — entra en [HOOK + DOLOR]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: manos abiertas, palmas arriba, frente a una línea de envasado con frascos de gotero Mentra alineados en una cinta. Mismo taller.`

`Veo 3.1:` `Static camera. Both open hands lift slightly as if asking. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t11 plano 3 · 3,57-4,33 s · pantalla completa · VIDEO. Plano corto (0,8 s): manos abiertas, cámara a la altura del pecho.

**▸ c4-P04-DESPACHAMOS · POV manos señalan la mesa de frascos y el fondo del taller** (derivada de c4-P01-MESA-IZQ) — entra en [HOOK + DOLOR]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: manos abiertas hacia una mesa de acero con cuatro frascos de gotero Mentra; al fondo, tanques y dos operarios envasando. Mismo taller, misma luz.`

`Veo 3.1:` `Static camera. The hands open wider toward the workshop. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t11 plano 4 · 4,33-6,93 s · pantalla completa · VIDEO. Plano más abierto: se ve el taller entero.

**▸ c4-P05-NO-VENDER · POV una mano señala los frascos en la mesa** (derivada de c4-P01-MESA-IZQ) — entra en [HOOK + DOLOR]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: caminando, la mano derecha señala frascos de gotero Mentra apilados sobre la mesa; un rollo de cinta al lado. Mismo taller.`

`Veo 3.1:` `Static camera. The right hand points toward the stacked bottles. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t11 plano 5 · 6,93-8,03 s · pantalla completa · VIDEO. Se camina hacia la mesa; una sola mano señala.

**▸ c4-P06-LLEVA-TIEMPO · POV la mano señala de cerca los frascos de la mesa** (derivada de c4-P01-MESA-IZQ) — entra en [HOOK + DOLOR]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: la mano señala de cerca dos frascos de gotero Mentra en primer plano; taller de envasado desenfocado al fondo. Misma luz.`

`Veo 3.1:` `Static camera. The pointing hand taps the air toward the bottles. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t11 plano 6 · 8,03-9,77 s · pantalla completa · VIDEO. Más cerca de la mesa que P05: los frascos ocupan el borde derecho del cuadro.

**▸ c4-P07b-ACTIVOS-3D · abajo: render 3d de hojas de ginkgo y melisa flotando** (madre) — entra en [DOLOR 1/3]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3d de hojas de ginkgo y melisa flotando sobre fondo oscuro liso, con partículas verdes luminosas alrededor, vista cercana. Ultrarrealista, sin personas. no text.`

`Veo 3.1:` `Slow push-in. The leaves rotate gently and the green particles drift upward. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo) · SPLIT: MITAD DE ABAJO bajo el a-roll c4-P07-FRASCO-MANO (que habla), costura en degradé. t11 plano 7 · 9,8-13,1 s · MITAD DE ABAJO de la pantalla dividida (en la ref: bacterias/esferas en render 3d). VIDEO. Copia el estilo de la ref (render 3d); acá son los activos.

**▸ c4-P07c-FRASCO-MANO-2 · arriba: mano gira el frasco de gotero Mentra** (derivada de c4-P01-MESA-IZQ) — entra en [DOLOR 1/3]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: una mano gira un frasco de gotero Mentra cerca de la cámara; mesa de envasado y tanques desenfocados. Mismo taller.`

`Veo 3.1:` `Static camera. The hand lifts the bottle a little toward the lens. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo) · SPLIT: MITAD DE ARRIBA (mudo, 2.º clip del plano 7 de la ref) · ABAJO = c4-P07d-ACTIVOS-3D-2. t11 plano 7 · 13,1-16,5 s · pantalla dividida arriba-abajo: MITAD DE ARRIBA, segundo clip del plano 7 (≤4 s por clip). VIDEO. Abajo va P07d.

**▸ c4-P07d-ACTIVOS-3D-2 · abajo: render 3d de siete esferas luminosas (los activos)** (madre) — entra en [DOLOR 1/3]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3d de siete esferas luminosas de colores cálidos flotando juntas sobre fondo oscuro liso, brillo suave, vista cercana. Ultrarrealista, sin personas. no text.`

`Veo 3.1:` `Slow push-in. The seven spheres orbit slowly around each other. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo) · SPLIT: MITAD DE ABAJO del 2.º clip del plano 7 · ARRIBA = c4-P07c-FRASCO-MANO-2, costura en degradé. t11 plano 7 · 13,1-16,5 s · MITAD DE ABAJO de la pantalla dividida, segundo clip. VIDEO.

**▸ c4-P08-ESO-NO-SE-ACELERA · arriba: mano muestra el frasco de gotero Mentra a cámara** (derivada de c4-P01-MESA-IZQ) — entra en [DOLOR 1/3]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: una mano muestra un frasco de gotero Mentra de frente a cámara; mesa de envasado desenfocada. Mismo taller.`

`Veo 3.1:` `Static camera. The hand holds the bottle steady in front of the lens. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo) · SPLIT: MITAD DE ARRIBA (mudo) · ABAJO repite c4-P07d-ACTIVOS-3D-2, costura en degradé. t11 plano 8 · 16,53-17,53 s · pantalla dividida arriba-abajo: MITAD DE ARRIBA. VIDEO. Abajo repite el render 3d de P07d.

**▸ c4-P09-SELLAR-FRASCO · arriba: el dueño de perfil sella un frasco** (madre) — entra en [DOLOR 2/3]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Hombre argentino 45 años, barba corta, buzo azul, de pie, de perfil, no mira a cámara, serio, cierra con las manos la tapa de un frasco de gotero Mentra sobre una mesa de acero. Taller de día.`

`Veo 3.1:` `Static camera. He presses the cap of the bottle down firmly with both hands. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo) · SPLIT: MITAD DE ARRIBA (mudo) · ABAJO = c4-P09b-GOTERO-APAGADO-3D, costura en degradé. t11 plano 9 · 17,53-18,33 s · pantalla dividida arriba-abajo: MITAD DE ARRIBA. VIDEO. = MISMO HOMBRE DEL A-ROLL (misma ropa: buzo oscuro). Abajo va P09b.

**▸ c4-P09b-GOTERO-APAGADO-3D · abajo: render 3d de gotas apagadas, sin brillo** (madre) — entra en [DOLOR 2/3]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3d de una gota de líquido opaco y grisáceo cayendo de un gotero a un fondo oscuro liso, sin brillo, vista cercana. Ultrarrealista, sin personas. no text.`

`Veo 3.1:` `Slow push-in. The dull grey drop swells and falls without any glow. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo) · SPLIT: MITAD DE ABAJO bajo c4-P09 y c4-P10 (planos 9-10 de la ref), costura en degradé. t11 planos 9 y 10 (de 17,53 a 19,0) · MITAD DE ABAJO de la pantalla dividida (en la ref: render 3d de un cúmulo de bacterias). VIDEO. Cubre «si lo apurás… te queda un frasco que no sirve».

**▸ c4-P10-TE-QUEDA · arriba: el dueño sella el frasco, plano más cercano** (derivada de c4-P09-SELLAR-FRASCO) — entra en [DOLOR 2/3]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c4-P09-SELLAR-FRASCO»: sostiene un frasco de gotero Mentra y lo aprieta con la otra mano, plano más cercano. Mismo hombre, mismo taller.`

`Veo 3.1:` `Static camera. He tightens the cap and lets go of the bottle. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo) · SPLIT: MITAD DE ARRIBA (mudo) · ABAJO sigue c4-P09b-GOTERO-APAGADO-3D, costura en degradé. t11 plano 10 · 18,33-19,0 s · pantalla dividida arriba-abajo: MITAD DE ARRIBA. VIDEO. = MISMO HOMBRE DEL A-ROLL; encuadre más cercano que P09.

**▸ c4-P11-FRASCO-VENTANA · frasco de gotero Mentra sobre madera junto a la ventana** (madre) — entra en [DOLOR 2/3]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ugc, iphone shot. Frasco de gotero Mentra de frente, apoyado, llenando medio cuadro, sobre un estante de madera junto a una ventana con luz de día; otro frasco desenfocado detrás. Primer plano a la altura del frasco.`

`Veo 3.1:` `Static camera. The bottle stays still while soft daylight shifts across the label. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t11 plano 11 · 19,0-22,5 s · pantalla completa · VIDEO. En la ref es una foto de producto de IA con partículas en el aire. En edición: cartel «QUE NO FUNCIONE» tipo placa blanca sin caja (ref 24,25-25,75 s).

**▸ c4-P11b-FRASCO-VENTANA-2 · dos frascos de gotero Mentra en el estante, ángulo lateral** (madre) — entra en [DOLOR 2/3]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ugc, iphone shot. Dos frascos de gotero Mentra apoyados sobre un estante de madera, vistos de tres cuartos desde la derecha, luz de día cálida de ventana. Primer plano bajo, el frasco de adelante llena medio cuadro.`

`Veo 3.1:` `Static camera. Dust motes float slowly in the window light. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t11 plano 11 · 22,5-26,0 s · pantalla completa · VIDEO. Segundo clip del plano 11 (≤4 s por clip), ángulo distinto al P11.

**▸ c4-P12b-OIDO-POCA-SANGRE-3D · abajo: render 3d del oído con pocos capilares finos** (madre) — entra en [DOLOR 3/3]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3d en corte del oído interno con capilares finos y pálidos, casi sin sangre fluyendo, tonos fríos azulados, vista cercana. Ultrarrealista, sin personas. no text.`

`Veo 3.1:` `Slow push-in. The thin capillaries barely pulse with a weak trickle of blood. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo) · SPLIT: MITAD DE ABAJO bajo el a-roll c4-P12-HOJAS-SECAS (que habla), costura en degradé. t11 plano 12 · 26,0-29,9 s · MITAD DE ABAJO de la pantalla dividida (en la ref: tierra seca agrietada en una maceta). VIDEO. Cubre «nace en la poca sangre que le llega al oído».

**▸ c4-P12c-HOJAS-SECAS-2 · arriba: la mano deja caer el polvo de hojas secas** (derivada de c4-P01-MESA-IZQ) — entra en [DOLOR + SEMILLA DE CONSECUENCIA + PRODUCTO]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: una mano deja caer polvo de hojas secas sobre la mesa de acero; cajas de cartón a un lado. Mismo taller.`

`Veo 3.1:` `Static camera. The dust falls from the open hand onto the table. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo) · SPLIT: MITAD DE ARRIBA (mudo, 2.º clip del plano 12 de la ref) · ABAJO = c4-P12d-ZUMBIDO-3D. t11 plano 12 · 29,9-33,87 s · pantalla dividida arriba-abajo: MITAD DE ARRIBA, segundo clip. VIDEO. Abajo va P12d.

**▸ c4-P12d-ZUMBIDO-3D · abajo: render 3d del oído con un halo naranja que se instala** (madre) — entra en [DOLOR + SEMILLA DE CONSECUENCIA + PRODUCTO]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3d de una cabeza humana de perfil, oído con un halo naranja pulsante y ondas finas alrededor, fondo oscuro liso, vista cercana. Ultrarrealista. no text.`

`Veo 3.1:` `Slow push-in. The orange halo pulses and the waves spread wider. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo) · SPLIT: MITAD DE ABAJO del 2.º clip del plano 12 · ARRIBA = c4-P12c-HOJAS-SECAS-2, costura en degradé. t11 plano 12 · 29,9-33,87 s · MITAD DE ABAJO de la pantalla dividida, segundo clip. VIDEO. Cubre «el zumbido no baja… más se instala».

**▸ c4-P14-OIDO-FLUJO-3D · render 3d del oído interno con la sangre volviendo a fluir** (madre) — entra en [PRODUCTO]

> **estilo:** 3D DIGITAL

> 🏦 **DEL BANCO (no se genera):** `oido/circulacion/r66-c3_blood-vessels-lighting-up.mp4` (6.0 s) — Una animación 3D del oído interno con una hoja de ginkgo que flota y sale del encuadre hacia la derecha.

> ⚠ t11 plano 14 · 35,8-39,0 s · pantalla completa · VIDEO. En la ref: corte de suelo con raíces (render 3d). Cubre «El ginkgo mejora el riego del oído».

**▸ c4-P14b-GINKGO-MELISA-REAL · hojas reales de ginkgo y ramita de melisa sobre madera** (madre) — entra en [PRODUCTO]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ugc, iphone shot. Hojas verdes reales de ginkgo y una ramita de melisa sobre una mesa de madera, junto a un frasco de gotero Mentra, luz de ventana de día. Primer plano cenital.`

`Veo 3.1:` `Static camera. Soft daylight moves slowly across the leaves. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t11 plano 14 · 39,0-41,6 s · pantalla completa · VIDEO. Ginkgo real (hojas), nunca 3D dorado. Cubre «el ginkgo… la melisa te baja la ansiedad».

**▸ c4-P14c-MELISA-DORMIR · mujer durmiendo tranquila en la cama de noche** (madre) — entra en [PRODUCTO]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina 50 años, acostada de lado en una cama con sábanas claras, ojos cerrados, tranquila y relajada, no mira a cámara. Dormitorio de noche, velador cálido tenue que le ilumina la cara.`

`Veo 3.1:` `Static camera. She breathes slowly and settles deeper into the pillow. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). EXTRA para cubrir el guión («la melisa… te ayuda a dormir»). Estilo del plano 14, ref 35,8-41,6 s · pantalla completa · VIDEO. Persona de otra edad que el a-roll.

**▸ c4-P14d-VITAMINAS-3D · render 3d de esferas luminosas de vitaminas y selenio** (madre) — entra en [PRODUCTO]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3d de cinco esferas luminosas de distintos colores cálidos que se unen en una sola, fondo oscuro liso, brillo suave, vista cercana. Ultrarrealista, sin personas. no text.`

`Veo 3.1:` `Slow push-in. The spheres drift together and merge into a single glowing sphere. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). EXTRA para cubrir el guión («las vitaminas B6, B9, B12, C y el selenio completan la fórmula»). Estilo del plano 14, ref 35,8-41,6 s · pantalla completa · VIDEO.

**▸ c4-P14e-SUBLINGUAL-3D · render 3d de gotas absorbiéndose debajo de la lengua** (madre) — entra en [PRODUCTO + PRUEBA SOCIAL]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3d en corte de la zona debajo de la lengua: gotas rosas que se absorben en el tejido y los vasos finos se iluminan, vista cercana. Ultrarrealista, sin personas. no text.`

`Veo 3.1:` `Slow push-in. The pink drops sink into the tissue and the thin vessels glow. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). EXTRA para cubrir «quince gotas debajo de la lengua» (la pipeta nunca va a la boca). Estilo del plano 14, ref 35,8-41,6 s · pantalla completa · VIDEO. O DEL BANCO sublingual/.

**▸ c4-P14f-FRASCOS-5000 · filas de frascos de gotero Mentra alineados en la mesa, vista alta** (madre) — entra en [PRODUCTO + PRUEBA SOCIAL]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ugc, iphone shot. Vista alta de muchas filas de frascos de gotero Mentra alineados sobre una mesa de acero de envasado, luz de techo de taller de día. Plano abierto, frascos en cuadro hasta los bordes.`

`Veo 3.1:` `Static camera. The rows of bottles stay still while the light flickers slightly. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). EXTRA para cubrir «ya lo usan más de 5.000 personas en Argentina». Estilo del plano 15, ref 41,6-45,1 s · pantalla completa · VIDEO.

**▸ c4-P15b-MISMO-PITIDO · hombre sentado en el borde de la cama, se toca el oído** (madre) — entra en [OFERTA 1/2]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Hombre argentino 55 años, sentado en el borde de la cama, se toca la oreja con dos dedos, resignado, no mira a cámara. Dormitorio de día con luz de ventana.`

`Veo 3.1:` `Static camera. He presses his ear with two fingers and sighs. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). EXTRA para cubrir «si seguís esperando… mañana te levantás con el mismo pitido». Estilo del plano 15, ref 41,6-45,1 s · pantalla completa · VIDEO. Otro hombre que el a-roll.

**▸ c4-P15d-DOS-POR-UNO · dos frascos de gotero Mentra junto a una caja de envío** (madre) — entra en [OFERTA 2/2]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ugc, iphone shot. Dos frascos de gotero Mentra juntos sobre una mesa de acero, junto a una caja de cartón cerrada con cinta, primer plano. Taller de día, luz de techo.`

`Veo 3.1:` `Static camera. A hand sets the closed shipping box next to the bottles. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). EXTRA para cubrir «dos por uno con envío gratis». Estilo del plano 15, ref 45,1-48,97 s · pantalla completa · VIDEO.

**▸ c4-P16-SI-NO-FUNCIONA · POV manos abiertas, gesto de «si no funciona»** (derivada de c4-P01-MESA-IZQ) — entra en [OFERTA 2/2]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: ambas manos abiertas, palmas arriba, ante la mesa con frascos de gotero Mentra; al fondo, un operario envasando. Mismo taller.`

`Veo 3.1:` `Static camera. Both open hands lift slightly, as if shrugging. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t11 plano 16 · 48,97-50,5 s · pantalla completa · VIDEO. Cubre «si vos no notás que baja, te vamos a devolver todo el dinero».

**▸ c4-P17-LA-PLATA · POV la mano se retira, quedan los frascos en la mesa** (derivada de c4-P01-MESA-IZQ) — entra en [OFERTA 2/2]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c4-P01-MESA-IZQ»: una mano sale del cuadro por la derecha; queda la mesa con frascos de gotero Mentra apilados y cajas debajo. Mismo taller.`

`Veo 3.1:` `Static camera. The hand withdraws from the frame, leaving the bottles still. No dialogue.`

> ⚠ 🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo). t11 plano 17 · 50,5-50,92 s · pantalla completa · VIDEO. Plano final de 0,4 s, sin endcard en la ref (se recicla una placa Mentra si el cierre lo pide).


---

## 5 · de t12 (Humedex) — «El ginkgo y la melisa en un solo gotero» (VO sobre b-roll)

> Referencia `t12` (29 s): **VOZ EN OFF masculina sobre 12 b-rolls** (nadie habla en cuadro). La voz se baja de ElevenLabs en UNA lectura (sección «EL VO»); sin a-roll ni bloques de avatar; en cuadro va SÓLO el b-roll c5-P…. El plano 4 de la ref es una placa (producto chico sobre el grande): se arma en edición con el clip del frasco. Subtítulo = el ESTÁNDAR de la casa. Música de su referencia. Sin endcard (la ref cierra con un b-roll).

### ▸ **EL VO — una sola lectura, corrida**

```
Seguro conocés el ginkgo para el pitido en el oído. Seguro conocés la melisa para dormir.

Bueno, nosotros te traemos los dos en un solo gotero. Y si probaste uno solo, ya sabés que no alcanza: el zumbido sigue ahí.

Y cuanto más lo dejás, más se instala. Mentra junta lo mejor de cada uno: el riego que el ginkgo le da al oído y la calma de la melisa.

Y le suma lo que ninguno tiene solo: la B6, la B9, la B12, la vitamina C y el selenio, en gotas debajo de la lengua que entran directo a la sangre.

Quince gotas a la mañana, quince a la noche, y listo. Ya lo usan más de 5.000 personas en Argentina.

Si no hacés nada, mañana te levantás con el mismo pitido. Tiene 60 días de garantía, y el segundo frasco te llega gratis a la puerta.

Tocá acá abajo: dos por uno y envío gratis a todo el país.
```


### B-ROLL de la pieza (17)

**▸ c5-P01-GINKGO-HOJAS · hojas reales de ginkgo sobre la mesa** (madre) — entra en [HOOK]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ugc, iphone shot. Vista cenital de hojas reales de ginkgo en forma de abanico, esparcidas sobre una mesa de madera clara, luz de ventana de día. Nadie en cuadro. no text.`

`Veo 3.1:` `Handheld POV. The camera drifts slowly over the scattered ginkgo leaves. No dialogue.`

> ⚠ t12 plano 1 · 0,0-1,5 s · pantalla completa · VIDEO. En la ref es un POV cenital de una escoba esparciendo membrana gris; acá hojas de ginkgo REAL (nunca el 3D dorado). Subtítulo de una palabra en la ref = subtítulo estándar de la casa.

**▸ c5-P02-MELISA-RAMITA · ramita de melisa sobre la mesada** (madre) — entra en [HOOK]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ugc, iphone shot. Primer plano de una ramita de melisa con hojas verdes y florcitas blancas sobre la mesada de una cocina, luz de día de ventana, fondo desenfocado. Nadie en cuadro. no text.`

`Veo 3.1:` `Static camera. A soft breeze moves the melisa leaves slightly. No dialogue.`

> ⚠ t12 plano 2 · 1,5-2,97 s · pantalla completa · VIDEO. En la ref: close-up de un rodillo aplicando membrana (sin manos); acá la melisa.

**▸ c5-P03-FRASCO-MESA · frasco de gotero Mentra de frente sobre la mesa** (madre) — entra en [HOOK + DOLOR]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ugc, iphone shot. Frasco de gotero Mentra de frente sobre una mesa de madera junto a la ventana de un living, llena medio cuadro, de día, ventana desenfocada al fondo. Primer plano a la altura del frasco.`

`Veo 3.1:` `Static camera, the Mentra dropper bottle stays still; the window light shifts slightly. No dialogue.`

> ⚠ t12 plano 3 · 2,97-6,03 s · pantalla completa · VIDEO. La ref muestra el balde del producto de frente en una terraza (el balde llena el cuadro); acá el frasco Mentra puertas adentro. Dura 3 s: un solo clip.

**▸ c5-P03b-OIDO-ZUMBIDO · render 3d: el oído con ondas rojas que no paran** (madre) — entra en [HOOK + DOLOR]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3D de una cabeza humana de perfil, translúcida, con el oído interno resaltado en rojo y ondas rojas que salen sin parar, fondo oscuro liso. Nadie más en cuadro. no text.`

`Veo 3.1:` `Slow push-in. The red ear pulses and rings of sound waves ripple outward. No dialogue.`

> ⚠ t12 plano 3 (clip extra para cubrir «si probaste uno solo… el zumbido sigue ahí») · 2,97-6,03 s · pantalla completa · VIDEO. Va después de P03; nuestro guión es más largo que el de la ref.

**▸ c5-P04-FRASCO-GRANDE · placa: el frasco Mentra llena el cuadro** (madre) — entra en [SEMILLA DE CONSECUENCIA + PRODUCTO]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ugc, iphone shot. Frasco de gotero Mentra de frente muy cerca de la cámara, ocupa casi todo el cuadro, sobre una mesada de cocina, luz de día, fondo desenfocado. Primer plano.`

`Veo 3.1:` `Static camera. The Mentra dropper bottle stays still, light shifts slightly. No dialogue.`

> ⚠ t12 plano 4 · 6,03-9,27 s · pantalla completa · VIDEO. En la ref es una placa: el balde llena el cuadro y encima aparece ese mismo balde chico (zoom en edición). Acá: el frasco grande; en edición se superpone el frasco chico centrado arriba. Dura 3,2 s.

**▸ c5-P04b-ESPIRAL-SE-INSTALA · render 3d: la espiral del pitido que crece** (madre) — entra en [SEMILLA DE CONSECUENCIA + PRODUCTO]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3D de un primer plano del oído interno translúcido con una espiral naranja luminosa que va creciendo y ocupando más espacio, fondo oscuro liso. Nadie más en cuadro. no text.`

`Veo 3.1:` `Slow push-in. The orange spiral slowly grows and fills more of the inner ear. No dialogue.`

> ⚠ t12 plano 4 (clip extra para «cuanto más lo dejás, más se instala») · 6,03-9,27 s · pantalla completa · VIDEO. Va antes de P04 en la lectura del guión.

**▸ c5-P05-MANOS-FRASCO · manos de mujer con el frasco Mentra** (madre) — entra en [SEMILLA DE CONSECUENCIA + PRODUCTO]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ugc, iphone shot. Close-up manos de mujer de pie sosteniendo un frasco de gotero Mentra frente a ella, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro. Cocina de día.`

`Veo 3.1:` `Static camera. The hands turn the Mentra dropper bottle slightly toward the light. No dialogue.`

> ⚠ t12 plano 5 · 9,27-11,47 s · pantalla completa · VIDEO. En la ref: hombre con guante lleva el balde (manos y balde). Acá las manos con el frasco.

**▸ c5-P05b-SANGRE-OIDO · render 3d: la sangre fluye hacia el oído (ginkgo) y calma (melisa)** (madre) — entra en [SEMILLA DE CONSECUENCIA + PRODUCTO]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3D de capilares y vasos translúcidos con sangre roja que fluye hacia el oído interno, brillo cálido que se vuelve verde suave al llegar, fondo oscuro liso. Nadie más en cuadro. no text.`

`Veo 3.1:` `Slow push-in. Red blood flows along the vessels toward the ear and a soft green glow spreads. No dialogue.`

> ⚠ t12 plano 5 (clip extra para «el riego que el ginkgo le da al oído y la calma de la melisa») · 9,27-11,47 s · pantalla completa · VIDEO.

**▸ c5-P06-MUJER-ETIQUETA · mujer de perfil lee el frasco en la cocina** (madre) — entra en [PRODUCTO]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina 45 años, de pie en una cocina de día, de perfil, mira el frasco de gotero Mentra que sostiene en la mano; no mira a cámara, serena. Plano medio.`

`Veo 3.1:` `Static camera. She looks closely at the Mentra dropper bottle in her hand and nods slightly. No dialogue.`

> ⚠ t12 plano 6 · 11,47-13,2 s · pantalla completa · VIDEO. En la ref: hombre ~30 de pie de perfil aplicando con rodillo. Persona distinta en cada plano.

**▸ c5-P06b-NUTRIENTES-3D · render 3d: gota dorada con partículas de nutrientes** (madre) — entra en [PRODUCTO]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3D de una gota dorada translúcida suspendida, con cinco partículas de colores distintos girando adentro, fondo oscuro liso con brillo cálido. Nadie en cuadro. no text.`

`Veo 3.1:` `Slow push-in. The golden drop rotates slowly while the colored particles orbit inside. No dialogue.`

> ⚠ t12 plano 6 (clip extra para «la B6, la B9, la B12, la vitamina C y el selenio») · 11,47-13,2 s · pantalla completa · VIDEO.

**▸ c5-P07-MUJER-PERFIL · mujer de pie de perfil, frasco en la mano** (madre) — entra en [PRODUCTO]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina 42 años, de pie en un living de día, de perfil, sostiene un frasco de gotero Mentra a la altura del pecho; no mira a cámara, tranquila. Plano medio, luz de ventana.`

`Veo 3.1:` `Static camera. She holds the Mentra dropper bottle and breathes out, relaxing her shoulders. No dialogue.`

> ⚠ t12 plano 7 (primera mitad) · 13,2-15,3 s · pantalla completa · VIDEO. En la ref: mujer 40 años de pie de perfil rodillando una terraza con el balde al lado. Persona distinta de P06 (otra edad, otro cuarto).

**▸ c5-P07b-SUBLINGUAL-3D · 3D sublingual: las gotas se absorben debajo de la lengua** (madre) — entra en [PRODUCTO]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3D de corte de la boca: gotas rosas que se absorben debajo de la lengua y pasan a los vasos de sangre, fondo oscuro liso. Nadie más en cuadro. no text.`

`Veo 3.1:` `Slow push-in. The pink drops are absorbed under the tongue and flow into the blood vessels. No dialogue.`

> ⚠ t12 plano 7 (segunda mitad, para «gotas debajo de la lengua que entran directo a la sangre») · 15,3-17,43 s · pantalla completa · VIDEO. O DEL BANCO sublingual/. La pipeta NUNCA entra a la boca.

**▸ c5-P08-HOMBRE-MANANA · hombre de perfil con el frasco, por la mañana** (madre) — entra en [PRODUCTO + PRUEBA SOCIAL]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Hombre argentino 45 años, con gorra, de pie en una cocina de mañana con luz de ventana, de perfil, sostiene el frasco de gotero Mentra; no mira a cámara, serio. Plano medio.`

`Veo 3.1:` `Static camera. He looks at the Mentra dropper bottle and puts it on the counter. No dialogue.`

> ⚠ t12 plano 8 · 17,43-19,73 s · pantalla completa · VIDEO. En la ref: hombre con gorra y mameluco rodillando una terraza. Para «quince gotas a la mañana, quince a la noche».

**▸ c5-P09-MUJER-ALIVIADA · mujer mayor sentada, aliviada** (madre) — entra en [PRODUCTO + PRUEBA SOCIAL]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina 60 años, sentada en un sillón del living de día con una taza, de perfil, no mira a cámara, aliviada y sonriente. Plano medio, luz de ventana.`

`Veo 3.1:` `Static camera. She smiles softly and takes a sip from the cup. No dialogue.`

> ⚠ t12 plano 9 · 19,73-21,3 s · pantalla completa · VIDEO. En la ref: hombre joven de perfil rodillando una chapa. Para «ya lo usan más de 5.000 personas en Argentina».

**▸ c5-P10-MANOS-OIDO · manos de mujer que se tapan el oído en la cama** (madre) — entra en [OFERTA 1/2]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Close-up manos de mujer sentada en el borde de la cama de día que se tapan el oído; no mira a cámara, sólo las manos en cuadro, agobiada.`

`Veo 3.1:` `Static camera. The hands press against the ear and then slowly drop. No dialogue.`

> ⚠ t12 plano 10 · 21,3-22,73 s · pantalla completa · VIDEO. En la ref: close-up de manos con un cepillo aplicando membrana. Para «si no hacés nada, mañana te levantás con el mismo pitido».

**▸ c5-P11-DOS-FRASCOS · dos frascos Mentra sobre la mesa de madera** (madre) — entra en [OFERTA 1/2]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ugc, iphone shot. Dos frascos de gotero Mentra juntos, de frente, sobre una mesa de madera rústica de un taller luminoso de día, llenan medio cuadro. Primer plano a la altura de los frascos.`

`Veo 3.1:` `Static camera, the two Mentra dropper bottles stay still. No dialogue.`

> ⚠ t12 plano 11 · 22,73-25,53 s · pantalla completa · VIDEO. En la ref: el balde sobre un banco de taller con herramientas (placa de producto; la ref lo anima con un cartel). Para «60 días de garantía y el segundo frasco gratis a la puerta».

**▸ c5-P12-HOMBRE-PAQUETE · hombre recibe el paquete en la puerta de casa** (madre) — entra en [OFERTA 2/2]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Hombre argentino 45 años, de pie en la puerta de su casa de día, de perfil, recibe una caja de cartón; no mira a cámara, contento. Plano medio.`

`Veo 3.1:` `Static camera. He takes the cardboard box and smiles. No dialogue.`

> ⚠ t12 plano 12 · 25,53-29,28 s · pantalla completa · VIDEO. En la ref: hombre rodillando una pared con el balde al lado. Para «tocá acá abajo: dos por uno y envío gratis». La ref no trae endcard: el último plano es éste.


---

## 6 · de t13 (Humedex) — «Dos frascos llegan a tu casa, uno solo se cobra» (VO sobre b-roll + placas, promo 2x1)

> Referencia `t13` (29 s): **VOZ EN OFF masculina sobre b-rolls + placas de producto** de la promo 2x1. La voz = una lectura de ElevenLabs («EL VO»); en edición va SÓLO su audio sobre los clips c6-P…; los textos de las placas («LLEGAN», «PROMO 2x1»…) son carteles de EDICIÓN con el estilo de la ref, sobre fondos generados sin texto. 3 transiciones de LUZ como la ref. Endcard = RECICLADA (`R68/ad7/animar_endcard_*.mp4`). Subtítulo = el ESTÁNDAR de la casa. Música de su referencia.

### ▸ **EL VO — una sola lectura, corrida**

```
Dos frascos llegan a tu casa. Uno solo se cobra. Es la promo del gotero para el pitido en el oído, Mentra.

Para el que se levanta con el zumbido y se acuesta con el zumbido. Y cada mes que lo dejás pasar, se instala un poco más.

Comprás un frasco y el segundo va de regalo. El primero es tu primer mes: en dos semanas ya lo notás, y al mes la molestia afloja.

El segundo es el que te lleva a que el zumbido pese cada vez menos. Siete activos, quince gotas debajo de la lengua a la mañana y quince a la noche.

Dos meses al precio de uno. Ya lo usan más de 5.000 personas en Argentina. Si seguís esperando, mañana te levantás con el mismo pitido.

Tocá acá abajo y pedí el tuyo: envío gratis a todo el país y 60 días de garantía. Si no notás que baja, te devuelven todo el dinero.
```


### B-ROLL de la pieza (17)

**▸ c6-P01-HOMBRE-CAJA · hombre con la caja en el pasillo** (madre) — entra en [HOOK]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Hombre argentino 45 años, remera azul oscuro, de pie en el pasillo de su casa de día con una caja de cartón lisa bajo el brazo; de perfil, no mira a cámara, tranquilo. no text.`

`Veo 3.1:` `Static camera. He walks a few steps along the hallway carrying the box. No dialogue.`

> ⚠ t13 plano 1 · 0,0-1,9 s · pantalla completa · VIDEO. Placa «LLEGAN» y demás palabras = cartel de edición.

**▸ c6-P02-DOS-FRASCOS-OSCURO · dos frascos sobre fondo oscuro** (madre) — entra en [HOOK]

> **estilo:** PRODUCT

`Nanobanana Pro:` `Dos frascos de gotero Mentra uno junto al otro sobre una superficie de piedra oscura, foco de luz lateral que marca el borde, fondo negro. Primer plano frontal, los frascos llenan el cuadro.`

`Veo 3.1:` `Static camera. Soft light slowly sweeps across the two bottles. No dialogue.`

> ⚠ t13 plano 2 · 1,9-5,4 s · pantalla completa · VIDEO. Fondo con frascos SIN texto; «PROMO · 2x1» va en edición.

**▸ c6-P04b-HOMBRE-CAMA · se levanta con el zumbido** (madre) — entra en [DOLOR + SEMILLA DE CONSECUENCIA]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Hombre argentino 50 años, pijama gris, sentado al borde de la cama de día con luz de ventana, de perfil, se toca la oreja, no mira a cámara, agobiado. no text.`

`Veo 3.1:` `Static camera. He presses two fingers behind his ear and frowns slightly. No dialogue.`

> ⚠ t13 plano 4 (estilo, extra para cubrir el guión) · pantalla completa · VIDEO. ≤ 4 s.

**▸ c6-P07b-MUJER-OREJA-COCINA · mano en la oreja en la cocina** (madre) — entra en [DOLOR + SEMILLA DE CONSECUENCIA]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina 50 años, buzo gris, de pie en la cocina de día junto a la ventana, de perfil, con una mano en la oreja, no mira a cámara, agobiada. no text.`

`Veo 3.1:` `Static camera. She lowers her hand from her ear and sighs. No dialogue.`

> ⚠ t13 plano 7 (estilo, extra para cubrir el guión) · pantalla completa · VIDEO. ≤ 4 s.

**▸ c6-P03-MANOS-DOS-FRASCOS · dos frascos en las manos** (madre) — entra en [PRODUCTO 1/2]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ugc, iphone shot. Close-up manos de hombre sentado a una mesa de madera, sostienen un frasco de gotero Mentra y otro igual apoyado al lado; no mira a cámara, sólo las manos en cuadro.`

`Veo 3.1:` `Static camera. The hands lift the first bottle slightly and set it down. No dialogue.`

> ⚠ t13 plano 3 · 5,4-7,7 s · pantalla completa · VIDEO.

**▸ c6-P03b-MANOS-SEGUNDO-REGALO · el segundo va de regalo** (madre) — entra en [PRODUCTO 1/2]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ugc, iphone shot. Close-up manos de mujer de pie en la mesada de la cocina, apoyan un segundo frasco de gotero Mentra junto al primero; no mira a cámara, sólo las manos en cuadro.`

`Veo 3.1:` `Static camera. One hand places the second bottle next to the first. No dialogue.`

> ⚠ t13 plano 3 · 7,7-10,0 s · pantalla completa · VIDEO.

**▸ c6-P04-HOMBRE-PRIMER-FRASCO · el primero, tu primer mes** (madre) — entra en [PRODUCTO 1/2]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Hombre argentino 50 años, camisa a cuadros, de pie junto a la mesada de la cocina de día, de perfil, mira el frasco de gotero Mentra en su mano, no mira a cámara, tranquilo.`

`Veo 3.1:` `Static camera. He turns the bottle slowly in his hand, calm. No dialogue.`

> ⚠ t13 plano 4 · 10,0-12,13 s · pantalla completa · VIDEO.

**▸ c6-P05-TECHO-CALMA · el techo en calma** (madre) — entra en [PRODUCTO 1/2]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Techo blanco liso de un living con cornisa y luz suave de ventana, contrapicado desde abajo mirando hacia arriba, ambiente en calma. Nadie en cuadro. no text.`

`Veo 3.1:` `Static camera. The window light shifts very gently across the ceiling. No dialogue.`

> ⚠ t13 plano 5 · 12,13-15,3 s · pantalla completa · VIDEO. Sin persona.

**▸ c6-P08-FRASCO-MESADA · el segundo frasco en la mesada** (madre) — entra en [PRODUCTO 2/2]

> **estilo:** PRODUCT

`Nanobanana Pro:` `Frasco de gotero Mentra solo sobre una mesada de mármol claro de día, luz de ventana, pared de azulejos desenfocada atrás; primer plano frontal, el frasco llena medio cuadro.`

`Veo 3.1:` `Static camera. Soft daylight moves slowly over the bottle. No dialogue.`

> ⚠ t13 plano 8 · 21,43-24,4 s · pantalla completa · VIDEO.

**▸ c6-P06-SUBLINGUAL-3D · gotas debajo de la lengua (3D)** (madre) — entra en [PRODUCTO 2/2]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3d de la boca en corte, gotas de líquido rosa que caen debajo de la lengua y se absorben en los vasos de la zona, fondo oscuro con brillo dorado. no text.`

`Veo 3.1:` `Slow push-in. Pink drops fall under the tongue and are absorbed. No dialogue.`

> ⚠ t13 plano 6 · 15,3-18,37 s · pantalla completa · VIDEO. La pipeta NUNCA a la boca: 3D sublingual, o DEL BANCO sublingual/.

**▸ c6-P03c-MANOS-FRASCO-TAZA · frasco y taza a la mañana** (madre) — entra en [PRODUCTO 2/2]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ugc, iphone shot. Close-up manos de hombre de pie en la mesada de la cocina de mañana sostienen un frasco de gotero Mentra junto a una taza de café; no mira a cámara, sólo las manos en cuadro.`

`Veo 3.1:` `Static camera. One hand sets the bottle down beside the cup. No dialogue.`

> ⚠ t13 plano 3 (estilo, extra para cubrir el guión) · pantalla completa · VIDEO. ≤ 4 s.

**▸ c6-P02b-DOS-FRASCOS-CENITAL · dos frascos desde arriba** (madre) — entra en [PRODUCTO + PRUEBA SOCIAL + OFERTA]

> **estilo:** PRODUCT

`Nanobanana Pro:` `Dos frascos de gotero Mentra sobre una mesa de madera clara en plano cenital, junto a una libreta cerrada, luz de día de ventana; los frascos llenan medio cuadro.`

`Veo 3.1:` `Static camera. Gentle daylight shifts over the table. No dialogue.`

> ⚠ t13 plano 2 (estilo, extra para cubrir el guión) · pantalla completa · VIDEO. ≤ 4 s.

**▸ c6-P01b-CAJAS-APILADAS · cajas de envío apiladas** (madre) — entra en [PRODUCTO + PRUEBA SOCIAL + OFERTA]

> **estilo:** PRODUCT

`Nanobanana Pro:` `Pila de cajas de cartón lisas selladas con cinta, apiladas en el pasillo de un depósito de día con luz de ventana, plano general frontal. Nadie en cuadro. no text.`

`Veo 3.1:` `Static camera. Dust floats slowly in the window light over the stacked boxes. No dialogue.`

> ⚠ t13 plano 1 (estilo, extra para cubrir el guión) · pantalla completa · VIDEO. Sin persona. ≤ 4 s.

**▸ c6-P09-HOMBRE-SILLON · el mismo pitido mañana** (madre) — entra en [PRODUCTO + PRUEBA SOCIAL + OFERTA]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Hombre argentino 55 años, suéter gris, sentado en el sillón del living de día, de perfil, mano en la oreja, no mira a cámara, resignado. no text.`

`Veo 3.1:` `Static camera. He keeps his hand on his ear and looks down, resigned. No dialogue.`

> ⚠ t13 plano 9 · 24,4-26,47 s · pantalla completa · VIDEO.

**▸ c6-P01c-MANOS-RECIBEN-CAJA · reciben la caja en la puerta** (madre) — entra en [OFERTA]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Close-up manos de mujer de pie en la puerta de su casa reciben una caja de cartón lisa que otra mano entrega; no mira a cámara, sólo las manos en cuadro. no text.`

`Veo 3.1:` `Static camera. The hands take the box from the other hand. No dialogue.`

> ⚠ t13 plano 1 (estilo, extra para cubrir el guión) · pantalla completa · VIDEO. ≤ 4 s.

**▸ c6-P03d-MANOS-ABREN-CAJA · se abre la caja: dos frascos** (madre) — entra en [OFERTA]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ugc, iphone shot. Close-up manos de hombre sentado a la mesa del comedor abren una caja de cartón y dentro hay dos frascos de gotero Mentra; no mira a cámara, sólo las manos en cuadro.`

`Veo 3.1:` `Static camera. The hands open the flaps of the box and reveal the two bottles. No dialogue.`

> ⚠ t13 plano 3 (estilo, extra para cubrir el guión) · pantalla completa · VIDEO. ≤ 4 s.

**▸ c6-P10-ENDCARD · endcard** (madre) — entra en [OFERTA]

> **estilo:** PRODUCT

`Nanobanana Pro:` `ENDCARD RECICLADA (no se genera)`

> ⚠ t13 plano 10 · 26,47-28,68 s · pantalla completa · ENDCARD RECICLADA: placa Mentra ya hecha (R68/ad7/animar_endcard_*.mp4 o R68/ad4/Placa_publicitaria_*.mp4).


**Qué se genera:** c1 14 bloques (médico) · c2 10 bloques (mujer con el frasco) · c3 9 y c4 9 bloques A-ROLL (el dueño, UN plano POV por bloque con SU audioline de Veo) + b-roll MUDO aparte (c3 12 · c4 27: splits, 3D, cutaways) · c5 7 y c6 6 bloques (MISMA imagen «Locutor»: sólo la voz) + el b-roll de cada pieza (VIDEO). Endcard: siempre RECICLADA (no se genera).

**Edición:** música de su referencia salvo c4 (la ref no tiene). Subtítulo = el ESTÁNDAR de la casa en todas.
