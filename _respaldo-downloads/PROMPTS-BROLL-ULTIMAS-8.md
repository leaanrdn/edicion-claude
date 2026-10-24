# Prompts de b-roll de las últimas 8 renovadas — dónde empezaron a fallar

> Medido con un script (cuenta palabras y busca composición, «9:16», «In the first N seconds», sonido, «no ui/no blur» y más de una acción en el Veo). Los prompts están copiados tal cual de los documentos de producción. Nada se editó ni se generó.

## RESUMEN

1. **Dónde cambió el formato: H39 FOUNDER (16-10, doc de las 19:10).** Hasta H29 (16-10, 14:07) los prompts eran del formato R74/R75: 31.5-33.2 palabras de imagen, una acción, nada de composición. Desde H39 pasaron a 59.5 palabras y 30 de 34 traen «Vertical 9:16, cuadro completo. no ui. no blur.».
2. **Qué cambió:** (a) casi el doble de palabras (33 → 56-72); (b) se agregó composición («cuadro completo», «el tercio de arriba queda despejado para el texto», «sólo la mano… en cuadro»); (c) «Vertical 9:16» en la imagen; (d) en el Veo, «In the first 2 seconds» en 30 de 34 y «room tone»/sonido; (e) el Veo pasó a 2-3 acciones (de 11 % a 71 %); (f) el frasco del banco cayó de 35 % a 9 %.
3. **Qué se mantuvo mal después:** H30 REHOOK (16-10 22:00), H35 arranques v2 (17-10) y H40 (17-10) siguen el molde nuevo; H35 es el peor (72 palabras) y H50 v3 (19-10, rechazada) llegó a 75.
4. **ANTES (R75, imagen):** «ugc, iphone shot. Mujer argentina 48 años sentada en el borde de una cama hecha, se estira con los brazos arriba, aliviada, de perfil, no mira a cámara. Dormitorio luminoso de día, sábanas claras. no text.»
   **ANTES (R75, Veo):** «Static camera. She stretches her arms up, breathes in and smiles softly. No dialogue.»
   **DESPUÉS (H39, imagen):** «ugc, iphone shot. Close-up de un calendario de pared de papel en una cocina, luz de mañana de verano; el título dice exactamente «DICIEMBRE» y la grilla muestra los números de los días del 1 al 31, ningún otro texto. Una mano con un fibrón rojo grueso ya tachó casi todos los días y está por tachar el siguiente. Vertical 9:16, cuadro completo. no ui. no blur.»
   **DESPUÉS (H39, Veo):** «Static camera, very slight push-in. In the first 2 seconds the hand draws a firm red cross over one more day of December, then slides the marker toward the 31. Natural room tone. No dialogue.»
5. **LÍNEA CORRECTA PARA RETOMAR: R75 (H19) y H29 REF (v3)** — los dos con ~32 palabras, cero composición/9:16/sonido y producto en 1 de cada 3 clips. Para FOUNDER, la única tanda reciente buena es **H50 + H53 v6 / CUERPO v3** (19-10), que ya vuelve al formato; de las anteriores sirve de modelo de contenido **H32 MADRE v2** (13-10, 37 palabras, ver la tabla). **No retomar:** H39, H30, H35, H40 (ni la H50 v3 rechazada).
6. La tabla de abajo muestra la evolución (con R74 del 9-10 y H32 MADRE v2 del 13-10 como contexto previo).

| tanda (fecha) | prompts de imagen | palabras prom. | mín-máx | Veo >1 acción | con «9:16» | con «In the first N s» | con composición | con frasco |
|---|---|---|---|---|---|---|---|---|
| R74 (09-10) | 131 | 32.8 | 5-40 | 25/131 | 1/131 | 0/131 | 1 | 21 % |
| H32 MADRE v2 (13-10) | 20 | 37.2 | 35-41 | 0/20 | 0/20 | 0/20 | 0 | 5 % |
| R75 (15-10) | 69 | 33.2 | 19-46 | 8/71 | 0/71 | 0/71 | 0 | 35 % |
| H29 v1 (16-10 14:07) | 90 | 31.5 | 18-40 | 13/91 | 0/91 | 0/91 | 0 | 36 % |
| H29 v3 (18-10) | 81 | 32.0 | 18-40 | 12/82 | 0/82 | 0/82 | 0 | 36 % |
| **H39 (16-10 19:10)** | 34 | 59.5 | 18-77 | 24/34 | 30/34 | 30/34 | 9 | 9 % |
| H30 REHOOK (16-10 22:00) | 8 | 45.2 | 41-50 | 8/8 | 8/8 | 1/8 | 5 | 12 % |
| H35 arranques v2 (17-10) | 6 | 72.2 | 67-82 | 6/6 | 6/6 | 6/6 | 6 | 50 % |
| H40 (17-10) | 31 | 56.4 | 19-83 | 26/31 | 28/31 | 31/31 | 13 | 13 % |
| H50 arranques v3 (19-10, RECHAZADA) | 12 | 75.4 | 47-98 | 12/12 | 12/12 | 12/12 | 12 | 0 % |
| H50+H53 arranques v6 (19-10) | 10 | 29.4 | 22-37 | 1/10 | 0/10 | 0/10 | 0 | 0 % |
| H50+H53 cuerpo v3 (19-10) | 6 | 27.8 | 18-35 | 1/6 | 0/6 | 0/6 | 0 | 0 % |

Cómo se mide: «más de 1 acción» = más de una oración de acción en el Veo (sin contar la cámara ni «No dialogue.») o un «then»; «composición» = zona libre, cuadro completo, tercio despejado, encuadre, margen; «sonido» = room tone, ambient, hum, music, silent. Es un conteo por palabras: sirve para comparar tandas, no para juzgar un prompt suelto. Las endcards recicladas («no se genera») no cuentan.

Las 8 renovadas elegidas son las 8 más recientes con prompts de b-roll generados, por fecha del documento de producción. H31/H32 (13-10) y R74 (9-10) quedan sólo como contexto en la tabla.

---

## 1. R75 (H19) — RÉPLICA (3D · selfie · POV)

**Diagnóstico medido:** 69 prompts de imagen (+71 de Veo) · imagen 33.2 palabras promedio (mín 19 – máx 46), Veo 15.2 · fuera de 25-35 palabras: 28 · Veo con más de 1 acción: 8 de 71 · con composición/encuadre: 0 · con «Vertical 9:16»: 0 · con «In the first N seconds»: 0 · con sonido (room tone/hum/silent): 0 · con «no ui. no blur.»/extras: 0 · con frasco/producto en la imagen: 24 (35 %)

**Veredicto: BUENA** — lista cerrada, 33 palabras, una acción, cero composición/9:16/sonido: es el formato que Leandro aprobó.

Fecha: 15-10 (doc reformado)

Archivo de origen: `Downloads/PRODUCCIÓN/R75-H19/MENTRA-R75-PRODUCCION.md`

**1. R75 · c1 · B-ROLL 1 · mujer que se estira descansada en la cama de día · va en el BLOQUE 6**

- Imagen: ugc, iphone shot. Mujer argentina 48 años sentada en el borde de una cama hecha, se estira con los brazos arriba, aliviada, de perfil, no mira a cámara. Dormitorio luminoso de día, sábanas claras. no text.
- Veo: Static camera. She stretches her arms up, breathes in and smiles softly. No dialogue.

**2. R75 · c1 · B-ROLL 2 · pareja charlando en el living, ella sigue la conversación · va en el BLOQUE 7**

- Imagen: ugc, iphone shot. Mujer argentina 48 años sentada en el sillón del living charlando con su marido de 52, sonriente y relajada, de perfil, no mira a cámara. Luz cálida de día, plano medio. no text.
- Veo: Static camera. She listens to him, nods and laughs lightly without asking him to repeat. No dialogue.

**3. R75 · c1 · B-ROLL 3 · manos de mujer alisando las sábanas de una cama hecha · va en el BLOQUE 8**

- Imagen: ugc, iphone shot. Close-up manos de mujer de pie alisando las sábanas claras de una cama hecha, tranquila; no mira a cámara, sólo las manos en cuadro. Dormitorio con luz de día. no text.
- Veo: Static camera. The hands smooth the sheet and plump the pillow slowly. No dialogue.

**4. R75 · c1 · B-ROLL 4 · manos de mujer con una taza en la mesada, relajadas · va en el BLOQUE 8**

- Imagen: ugc, iphone shot. Close-up manos de mujer de pie sosteniendo una taza de té en la mesada de una cocina, relajada; no mira a cámara, sólo las manos en cuadro. Luz de ventana de día. no text.
- Veo: Static camera. The hands lift the cup, hold it warm against the chest and breathe out. No dialogue.

**5. R75 · c1 · B-ROLL 5 · dos amigas conversando, una le pregunta a la otra · va en el BLOQUE 8**

- Imagen: ugc, iphone shot. Dos mujeres argentinas de 48 y 50 años sentadas en una mesa de cocina, una le pregunta a la otra con curiosidad, la otra sonriente; ninguna mira a cámara. Plano medio, luz de día. no text.
- Veo: Static camera. One woman leans in asking something; the other smiles and shrugs. No dialogue.

**6. R75 · c1 · B-ROLL 6 · mujer de pie en el living mostrando el frasco de gotero Mentra · va en el BLOQUE 9**

- Imagen: ugc, iphone shot. Mujer argentina 48 años de pie en un living luminoso, sostiene un frasco de gotero Mentra en la mano izquierda a la altura del hombro, sonriente, mira a cámara. Plano medio, cardigan verde, luz de día.
- Veo: Static camera. She raises the bottle slightly, smiles and gives a small nod. No dialogue.

**7. R75 · c1 · B-ROLL 7 · mujer frente al espejo de cuerpo entero, satisfecha · va en el BLOQUE 10**

- Imagen: ugc, iphone shot. Mujer argentina 55 años de pie frente a un espejo de cuerpo entero en un dormitorio de día, manos en las caderas, sonriente, mira su reflejo, no mira a cámara. Remera verde oliva, jean. no text.
- Veo: Static camera. She smooths her shirt, tilts her head and smiles at her reflection. No dialogue.

**8. R75 · c1 · B-ROLL 8 · mano abierta con el frasco de gotero Mentra en la mesada de la cocina · va en el BLOQUE 11**

- Imagen: ugc, iphone shot. Close-up mano de mujer, palma abierta junto al frasco de gotero Mentra sobre una mesada de cocina, taza de café y tostada con palta; frasco llena medio cuadro; no mira a cámara. Luz de ventana de día.
- Veo: Static camera. The open hand stays still beside the bottle while soft sunlight shifts across the counter. No dialogue.

**9. R75 · c1 · B-ROLL 9 · endcard: placa de oferta (se recicla) · va en el BLOQUE 14**

- Veo: — **IMAGEN fija**, no se anima

**10. R75 · c2 · B-ROLL 1 · mujer preocupada de pie en la cocina con los anteojos en la mano · va en el BLOQUE 1**

- Imagen: ugc, iphone shot. Mujer argentina 50 años, pelo castaño a los hombros, suéter beige, de pie en la puerta de una cocina de día, mirando los anteojos en la mano, de frente, preocupada. Plano medio.
- Veo: Static camera. She turns the glasses in her hand and sighs, worried. No dialogue.

**11. R75 · c2 · B-ROLL 2 · insert: la misma mujer del a-roll, selfie con el frasco junto a la ventana · va en el BLOQUE 3**

- Imagen: ugc, iphone selfie shot. Mujer argentina 48 años, pelo castaño con canas, aros dorados, remera verde azulada, sentada en un living junto a una ventana, frasco de gotero Mentra en la mano izquierda. Mira a cámara, boca cerrada.
- Veo: Static camera. Selfie framing, she lifts the Mentra dropper bottle slightly toward the lens. Mouth closed. No dialogue.

**12. R75 · c2 · B-ROLL 3 · insert: la misma mujer, más cerca, gesticulando con el frasco · va en el BLOQUE 3**

- Imagen: ugc, iphone selfie shot. Mujer argentina 48 años, pelo castaño con canas, aros dorados, remera verde azulada, sentada en el comedor, plano muy cercano al rostro, frasco de gotero Mentra a la izquierda del cuadro. Mira a cámara, sonriente.
- Veo: Static camera. Selfie framing, she tilts her head and smiles, the Mentra dropper bottle still in her hand. Mouth closed. No dialogue.

**13. R75 · c2 · B-ROLL 4 · render 3d: siete activos convergen en un gotero dentro del cuerpo · va en el BLOQUE 5**

- Imagen: Render 3D del torso translúcido de una mujer, siete chorros de líquido de colores distintos que convergen en un gotero de vidrio con líquido rosa al centro, fondo ámbar cálido. Nadie más en cuadro. no text.
- Veo: Slow push-in. The colored liquid streams spiral toward the glass dropper at the center. No dialogue.

**14. R75 · c2 · B-ROLL 5 · se vuelcan cápsulas de un pote blanco en el pastillero semanal · va en el BLOQUE 7**

- Imagen: ugc, iphone shot. Close-up manos: una mano vuelca un pote blanco de cápsulas azules y blancas en un pastillero semanal de plástico sobre una mesa de madera clara; luz de ventana. Sólo las manos en cuadro. no text.
- Veo: Static camera. The hand tips the white bottle and capsules fall into the pill organizer. No dialogue.

**15. R75 · c2 · B-ROLL 6 · se vuelcan pastillas de un pote ámbar en el mismo pastillero · va en el BLOQUE 7**

- Imagen: Sobre «B-ROLL 5»: la mano vuelca ahora un pote ámbar de pastillas amarillas, el pote blanco queda al fondo.
- Veo: Static camera. The hand tips the amber bottle and yellow pills fall toward the pill organizer. No dialogue.

**16. R75 · c3 · B-ROLL 1 · POV manos apoyadas sobre la caja ya cargada · va en el BLOQUE 1**

- Imagen: Sobre «BLOQUE 1»: las manos apoyadas sobre una caja de cartón en una pila; ahora un camión al fondo por el portón abierto. Mismo depósito, misma luz.
- Veo: Handheld POV. The hands pat the top of the box twice, as if closing the day's last load. No dialogue.

**17. R75 · c3 · B-ROLL 2 · pallet con la pila de cajas del día · va en el BLOQUE 1**

- Imagen: ugc, iphone shot. Pallet alto de cajas de cartón apiladas envueltas en film transparente en un depósito de envíos, plano general de frente, sin personas; estantes y escritorio al fondo, portón abierto con luz de noche. no text.
- Veo: Static camera. The wrapped pallet stands still; dust floats in the night light from the open door. No dialogue.

**18. R75 · c3 · B-ROLL 3 · NO VA · manos embalando una caja en la mesa del comedor · va en el BLOQUE 2**

- Imagen: ugc, POV: close-up manos de hombre argentino 45 años sentado cerrando con cinta una caja de cartón sobre la mesa de un comedor; no mira a cámara, sólo las manos. Comedor, luz de noche de lámpara. no text.
- Veo: Static camera. The hands pull packing tape across the top of the box and press it flat. No dialogue.

**19. R75 · c3 · B-ROLL 4 · NO VA · manos pegando una etiqueta de envío en una caja de goteros · va en el BLOQUE 3**

- Imagen: Sobre «BLOQUE 1»: las manos pegan una etiqueta de envío en una caja sobre un pallet. Mismo depósito, misma luz.
- Veo: Handheld POV. The hands smooth a shipping label onto the box and slide it toward the next one. No dialogue.

**20. R75 · c3 · B-ROLL 5 · split abajo: render 3d del oído con poca sangre llegando · va en el BLOQUE 4**

- Imagen: Render 3d macro del oído interno, vasos capilares finos y casi vacíos, apenas un hilo de sangre rojo oscuro que llega, textura seca y tensa, fondo oscuro liso. Nadie más en cuadro. Sin texto.
- Veo: Slow push-in. A thin thread of dark red blood barely moves through the narrow vessels, which stay tense and dry. No dialogue.

**21. R75 · c3 · B-ROLL 6 · render 3d del cerebro con una zona naranja que se instala · va en el BLOQUE 5**

- Imagen: Render 3d de un cerebro humano de perfil con una zona naranja luminosa que crece y se fija en el área auditiva, fondo oscuro liso. Nadie más en cuadro. Sin texto.
- Veo: Slow push-in. The orange zone pulses and widens slowly, locking into the auditory area. No dialogue.

**22. R75 · c3 · B-ROLL 7 · render 3d de siete esferas de luz entrando a un capilar · va en el BLOQUE 6**

- Imagen: Render 3d de siete esferas de luz de distintos colores que entran una a una a un vaso capilar translúcido y lo iluminan por dentro, fondo oscuro liso. Nadie más en cuadro. Sin texto.
- Veo: Slow push-in. Seven glowing spheres flow one by one into the translucent vessel, lighting it from inside. No dialogue.

**23. R75 · c3 · B-ROLL 8 · 3D sublingual: las gotas se absorben debajo de la lengua · va en el BLOQUE 7**

- Imagen: Render 3d de dos gotas rosas que caen sobre el tejido bajo la lengua y se absorben hacia los vasos finos, corte anatómico, fondo oscuro liso. Nadie más en cuadro. Sin texto.
- Veo: Slow push-in. Two pink drops land on the tissue under the tongue and sink into the tiny vessels. No dialogue.

**24. R75 · c3 · B-ROLL 9 · render 3d del mapa de Argentina con miles de puntos de luz · va en el BLOQUE 7**

- Imagen: Render 3d del mapa de Argentina hecho de miles de puntos de luz cálidos que se encienden desde varias ciudades, fondo oscuro liso. Nadie más en cuadro. Sin texto.
- Veo: Slow push-in. Thousands of warm points of light switch on across the map one after another. No dialogue.

**25. R75 · c3 · B-ROLL 10 · NO VA · manos que golpean los dedos sobre una caja esperando · va en el BLOQUE 8**

- Imagen: Sobre «BLOQUE 1»: las manos apoyadas en una caja de cartón, los dedos golpean la tapa con impaciencia. Mismo depósito, misma luz.
- Veo: Static camera. The fingers tap on the box lid slowly, restless, then stop. No dialogue.

**26. R75 · c3 · B-ROLL 11 · POV manos que entregan la caja cerrada · va en el BLOQUE 9**

- Imagen: Sobre «BLOQUE 1»: las manos ofrecen hacia cámara una caja cerrada; una la sostiene y la otra señala. Mismo depósito, misma luz.
- Veo: Handheld POV. The hands extend the closed box toward the camera, then one hand makes a small reassuring gesture. No dialogue.

**27. R75 · c4 · B-ROLL 1 · abajo: render 3d de hojas de ginkgo y melisa flotando · va en el BLOQUE 2**

- Imagen: Render 3d de hojas de ginkgo y melisa flotando sobre fondo oscuro liso, con partículas verdes luminosas alrededor, vista cercana. Ultrarrealista, sin personas. no text.
- Veo: Slow push-in. The leaves rotate gently and the green particles drift upward. No dialogue.

**28. R75 · c4 · B-ROLL 2 · abajo: render 3d de gotas apagadas, sin brillo · va en el BLOQUE 3**

- Imagen: Render 3d de una gota de líquido opaco y grisáceo cayendo de un gotero a un fondo oscuro liso, sin brillo, vista cercana. Ultrarrealista, sin personas. no text.
- Veo: Slow push-in. The dull grey drop swells and falls without any glow. No dialogue.

**29. R75 · c4 · B-ROLL 3 · frasco de gotero Mentra sobre madera junto a la ventana · va en el BLOQUE 3**

- Imagen: ugc, iphone shot. Frasco de gotero Mentra de frente, apoyado, llenando medio cuadro, sobre un estante de madera junto a una ventana con luz de día; otro frasco desenfocado detrás. Primer plano a la altura del frasco.
- Veo: Static camera. The bottle stays still while soft daylight shifts across the label. No dialogue.

**30. R75 · c4 · B-ROLL 4 · dos frascos de gotero Mentra en el estante, ángulo lateral · va en el BLOQUE 3**

- Imagen: ugc, iphone shot. Dos frascos de gotero Mentra apoyados sobre un estante de madera, vistos de tres cuartos desde la derecha, luz de día cálida de ventana. Primer plano bajo, el frasco de adelante llena medio cuadro.
- Veo: Static camera. Dust motes float slowly in the window light. No dialogue.

**31. R75 · c4 · B-ROLL 5 · abajo: render 3d del oído con pocos capilares finos · va en el BLOQUE 4**

- Imagen: Render 3d en corte del oído interno con capilares finos y pálidos, casi sin sangre fluyendo, tonos fríos azulados, vista cercana. Ultrarrealista, sin personas. no text.
- Veo: Slow push-in. The thin capillaries barely pulse with a weak trickle of blood. No dialogue.

**32. R75 · c4 · B-ROLL 6 · abajo: render 3d del oído con un halo naranja que se instala · va en el BLOQUE 5**

- Imagen: Render 3d de una cabeza humana de perfil, oído con un halo naranja pulsante y ondas finas alrededor, fondo oscuro liso, vista cercana. Ultrarrealista. no text.
- Veo: Slow push-in. The orange halo pulses and the waves spread wider. No dialogue.

**33. R75 · c4 · B-ROLL 7 · hojas reales de ginkgo y ramita de melisa sobre madera · va en el BLOQUE 6**

- Imagen: ugc, iphone shot. Hojas verdes reales de ginkgo y una ramita de melisa sobre una mesa de madera, junto a un frasco de gotero Mentra, luz de ventana de día. Primer plano cenital.
- Veo: Static camera. Soft daylight moves slowly across the leaves. No dialogue.

**34. R75 · c4 · B-ROLL 8 · mujer durmiendo tranquila en la cama de noche · va en el BLOQUE 6**

- Imagen: ugc, iphone shot. Mujer argentina 50 años, acostada de lado en una cama con sábanas claras, ojos cerrados, tranquila y relajada, no mira a cámara. Dormitorio de noche, velador cálido tenue que le ilumina la cara.
- Veo: Static camera. She breathes slowly and settles deeper into the pillow. No dialogue.

**35. R75 · c4 · B-ROLL 9 · render 3d de esferas luminosas de vitaminas y selenio · va en el BLOQUE 7**

- Imagen: Render 3d de cinco esferas luminosas de distintos colores cálidos que se unen en una sola, fondo oscuro liso, brillo suave, vista cercana. Ultrarrealista, sin personas. no text.
- Veo: Slow push-in. The spheres drift together and merge into a single glowing sphere. No dialogue.

**36. R75 · c4 · B-ROLL 10 · render 3d de gotas absorbiéndose debajo de la lengua · va en el BLOQUE 8**

- Imagen: Render 3d en corte de la zona debajo de la lengua: gotas rosas que se absorben en el tejido y los vasos finos se iluminan, vista cercana. Ultrarrealista, sin personas. no text.
- Veo: Slow push-in. The pink drops sink into the tissue and the thin vessels glow. No dialogue.

**37. R75 · c4 · B-ROLL 11 · filas de frascos de gotero Mentra alineados en la mesa, vista alta · va en el BLOQUE 8**

- Imagen: ugc, iphone shot. Vista alta de muchas filas de frascos de gotero Mentra alineados sobre una mesa de acero de envasado, luz de techo de taller de día. Plano abierto, frascos en cuadro hasta los bordes.
- Veo: Static camera. The rows of bottles stay still while the light flickers slightly. No dialogue.

**38. R75 · c5 · B-ROLL 1 · hojas reales de ginkgo sobre la mesa · HOOK**

- Imagen: ugc, iphone shot. Vista cenital de hojas reales de ginkgo en forma de abanico, esparcidas sobre una mesa de madera clara, luz de ventana de día. Nadie en cuadro. no text.
- Veo: Handheld POV. The camera drifts slowly over the scattered ginkgo leaves. No dialogue.

**39. R75 · c5 · B-ROLL 2 · ramita de melisa sobre la mesada · HOOK**

- Imagen: ugc, iphone shot. Primer plano de una ramita de melisa con hojas verdes y florcitas blancas sobre la mesada de una cocina, luz de día de ventana, fondo desenfocado. Nadie en cuadro. no text.
- Veo: Static camera. A soft breeze moves the melisa leaves slightly. No dialogue.

**40. R75 · c5 · B-ROLL 3 · frasco de gotero Mentra de frente sobre la mesa · HOOK + DOLOR**

- Imagen: ugc, iphone shot. Frasco de gotero Mentra de frente sobre una mesa de madera junto a la ventana de un living, llena medio cuadro, de día, ventana desenfocada al fondo. Primer plano a la altura del frasco.
- Veo: Static camera, the Mentra dropper bottle stays still; the window light shifts slightly. No dialogue.

**41. R75 · c5 · B-ROLL 4 · render 3d: el oído con ondas rojas que no paran · HOOK + DOLOR**

- Imagen: Render 3D de una cabeza humana de perfil, translúcida, con el oído interno resaltado en rojo y ondas rojas que salen sin parar, fondo oscuro liso. Nadie más en cuadro. no text.
- Veo: Slow push-in. The red ear pulses and rings of sound waves ripple outward. No dialogue.

**42. R75 · c5 · B-ROLL 5 · placa: el frasco Mentra llena el cuadro · SEMILLA DE CONSECUENCIA + PRODUCTO**

- Imagen: ugc, iphone shot. Frasco de gotero Mentra de frente muy cerca de la cámara, ocupa casi todo el cuadro, sobre una mesada de cocina, luz de día, fondo desenfocado. Primer plano.
- Veo: Static camera. The Mentra dropper bottle stays still, light shifts slightly. No dialogue.

**43. R75 · c5 · B-ROLL 6 · render 3d: la espiral del pitido que crece · SEMILLA DE CONSECUENCIA + PRODUCTO**

- Imagen: Render 3D de un primer plano del oído interno translúcido con una espiral naranja luminosa que va creciendo y ocupando más espacio, fondo oscuro liso. Nadie más en cuadro. no text.
- Veo: Slow push-in. The orange spiral slowly grows and fills more of the inner ear. No dialogue.

**44. R75 · c5 · B-ROLL 7 · manos de mujer con el frasco Mentra · SEMILLA DE CONSECUENCIA + PRODUCTO**

- Imagen: ugc, iphone shot. Close-up manos de mujer de pie sosteniendo un frasco de gotero Mentra frente a ella, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro. Cocina de día.
- Veo: Static camera. The hands turn the Mentra dropper bottle slightly toward the light. No dialogue.

**45. R75 · c5 · B-ROLL 8 · render 3d: la sangre fluye hacia el oído (ginkgo) y calma (melisa) · SEMILLA DE CONSECUENCIA + PROD**

- Imagen: Render 3D de capilares y vasos translúcidos con sangre roja que fluye hacia el oído interno, brillo cálido que se vuelve verde suave al llegar, fondo oscuro liso. Nadie más en cuadro. no text.
- Veo: Slow push-in. Red blood flows along the vessels toward the ear and a soft green glow spreads. No dialogue.

**46. R75 · c5 · B-ROLL 9 · mujer de perfil lee el frasco en la cocina · PRODUCTO**

- Imagen: ugc, iphone shot. Mujer argentina 45 años, de pie en una cocina de día, de perfil, mira el frasco de gotero Mentra que sostiene en la mano; no mira a cámara, serena. Plano medio.
- Veo: Static camera. She looks closely at the Mentra dropper bottle in her hand and nods slightly. No dialogue.

**47. R75 · c5 · B-ROLL 10 · render 3d: gota dorada con partículas de nutrientes · PRODUCTO**

- Imagen: Render 3D de una gota dorada translúcida suspendida, con cinco partículas de colores distintos girando adentro, fondo oscuro liso con brillo cálido. Nadie en cuadro. no text.
- Veo: Slow push-in. The golden drop rotates slowly while the colored particles orbit inside. No dialogue.

**48. R75 · c5 · B-ROLL 11 · mujer de pie de perfil, frasco en la mano · PRODUCTO**

- Imagen: ugc, iphone shot. Mujer argentina 42 años, de pie en un living de día, de perfil, sostiene un frasco de gotero Mentra a la altura del pecho; no mira a cámara, tranquila. Plano medio, luz de ventana.
- Veo: Static camera. She holds the Mentra dropper bottle and breathes out, relaxing her shoulders. No dialogue.

**49. R75 · c5 · B-ROLL 12 · 3D sublingual: las gotas se absorben debajo de la lengua · PRODUCTO**

- Imagen: Render 3D de corte de la boca: gotas rosas que se absorben debajo de la lengua y pasan a los vasos de sangre, fondo oscuro liso. Nadie más en cuadro. no text.
- Veo: Slow push-in. The pink drops are absorbed under the tongue and flow into the blood vessels. No dialogue.

**50. R75 · c5 · B-ROLL 13 · hombre de perfil con el frasco, por la mañana · PRODUCTO + PRUEBA SOCIAL**

- Imagen: ugc, iphone shot. Hombre argentino 45 años, con gorra, de pie en una cocina de mañana con luz de ventana, de perfil, sostiene el frasco de gotero Mentra; no mira a cámara, serio. Plano medio.
- Veo: Static camera. He looks at the Mentra dropper bottle and puts it on the counter. No dialogue.

**51. R75 · c5 · B-ROLL 14 · mujer mayor sentada, aliviada · PRODUCTO + PRUEBA SOCIAL**

- Imagen: ugc, iphone shot. Mujer argentina 60 años, sentada en un sillón del living de día con una taza, de perfil, no mira a cámara, aliviada y sonriente. Plano medio, luz de ventana.
- Veo: Static camera. She smiles softly and takes a sip from the cup. No dialogue.

**52. R75 · c5 · B-ROLL 15 · manos de mujer que se tapan el oído en la cama · OFERTA 1/2**

- Imagen: ugc, iphone shot. Close-up manos de mujer sentada en el borde de la cama de día que se tapan el oído; no mira a cámara, sólo las manos en cuadro, agobiada.
- Veo: Static camera. The hands press against the ear and then slowly drop. No dialogue.

**53. R75 · c5 · B-ROLL 16 · dos frascos Mentra sobre la mesa de madera · OFERTA 1/2**

- Imagen: ugc, iphone shot. Dos frascos de gotero Mentra juntos, de frente, sobre una mesa de madera rústica de un taller luminoso de día, llenan medio cuadro. Primer plano a la altura de los frascos.
- Veo: Static camera, the two Mentra dropper bottles stay still. No dialogue.

**54. R75 · c5 · B-ROLL 17 · hombre recibe el paquete en la puerta de casa · OFERTA 2/2**

- Imagen: ugc, iphone shot. Hombre argentino 45 años, de pie en la puerta de su casa de día, de perfil, recibe una caja de cartón; no mira a cámara, contento. Plano medio.
- Veo: Static camera. He takes the cardboard box and smiles. No dialogue.

**55. R75 · c6 · B-ROLL 1 · hombre con la caja en el pasillo · HOOK**

- Imagen: ugc, iphone shot. Hombre argentino 45 años, remera azul oscuro, de pie en el pasillo de su casa de día con una caja de cartón lisa bajo el brazo; de perfil, no mira a cámara, tranquilo. no text.
- Veo: Static camera. He walks a few steps along the hallway carrying the box. No dialogue.

**56. R75 · c6 · B-ROLL 2 · dos frascos sobre fondo oscuro · HOOK**

- Imagen: Dos frascos de gotero Mentra uno junto al otro sobre una superficie de piedra oscura, foco de luz lateral que marca el borde, fondo negro. Primer plano frontal, los frascos llenan el cuadro.
- Veo: Static camera. Soft light slowly sweeps across the two bottles. No dialogue.

**57. R75 · c6 · B-ROLL 3 · se levanta con el zumbido · DOLOR + SEMILLA DE CONSECUENCIA**

- Imagen: ugc, iphone shot. Hombre argentino 50 años, pijama gris, sentado al borde de la cama de día con luz de ventana, de perfil, se toca la oreja, no mira a cámara, agobiado. no text.
- Veo: Static camera. He presses two fingers behind his ear and frowns slightly. No dialogue.

**58. R75 · c6 · B-ROLL 4 · mano en la oreja en la cocina · DOLOR + SEMILLA DE CONSECUENCIA**

- Imagen: ugc, iphone shot. Mujer argentina 50 años, buzo gris, de pie en la cocina de día junto a la ventana, de perfil, con una mano en la oreja, no mira a cámara, agobiada. no text.
- Veo: Static camera. She lowers her hand from her ear and sighs. No dialogue.

**59. R75 · c6 · B-ROLL 5 · dos frascos en las manos · PRODUCTO 1/2**

- Imagen: ugc, iphone shot. Close-up manos de hombre sentado a una mesa de madera, sostienen un frasco de gotero Mentra y otro igual apoyado al lado; no mira a cámara, sólo las manos en cuadro.
- Veo: Static camera. The hands lift the first bottle slightly and set it down. No dialogue.

**60. R75 · c6 · B-ROLL 6 · el segundo va de regalo · PRODUCTO 1/2**

- Imagen: ugc, iphone shot. Close-up manos de mujer de pie en la mesada de la cocina, apoyan un segundo frasco de gotero Mentra junto al primero; no mira a cámara, sólo las manos en cuadro.
- Veo: Static camera. One hand places the second bottle next to the first. No dialogue.

**61. R75 · c6 · B-ROLL 7 · el primer mes: la molestia afloja · PRODUCTO 1/2**

- Imagen: ugc, iphone shot. Hombre argentino 50 años, camisa a cuadros, de pie junto a la ventana de la cocina de día, de perfil, no mira a cámara, con los hombros relajados y una leve sonrisa de alivio; la mano ya lejos de la oreja. no text.
- Veo: Static camera. He lowers his hand from his ear, exhales and relaxes his shoulders with a small smile. No dialogue.

**62. R75 · c6 · B-ROLL 8 · durmiendo en calma · PRODUCTO 1/2**

- Imagen: ugc, iphone shot. Mujer argentina 55 años, dormida de costado en su cama, dormitorio en calma con luz suave de mañana por la ventana, expresión serena; plano general desde los pies de la cama, no mira a cámara. no text.
- Veo: Static camera. She breathes slowly, asleep and peaceful, while the morning light grows softly. No dialogue.

**63. R75 · c6 · B-ROLL 9 · el segundo frasco en la mesada · PRODUCTO 2/2**

- Imagen: Frasco de gotero Mentra solo sobre una mesada de mármol claro de día, luz de ventana, pared de azulejos desenfocada atrás; primer plano frontal, el frasco llena medio cuadro.
- Veo: Static camera. Soft daylight moves slowly over the bottle. No dialogue.

**64. R75 · c6 · B-ROLL 10 · gotas debajo de la lengua (3D) · PRODUCTO 2/2**

- Imagen: Render 3d de la boca en corte, gotas de líquido rosa que caen debajo de la lengua y se absorben en los vasos de la zona, fondo oscuro con brillo dorado. no text.
- Veo: Slow push-in. Pink drops fall under the tongue and are absorbed. No dialogue.

**65. R75 · c6 · B-ROLL 11 · frasco y taza a la mañana · PRODUCTO 2/2**

- Imagen: ugc, iphone shot. Close-up manos de hombre de pie en la mesada de la cocina de mañana sostienen un frasco de gotero Mentra junto a una taza de café; no mira a cámara, sólo las manos en cuadro.
- Veo: Static camera. One hand sets the bottle down beside the cup. No dialogue.

**66. R75 · c6 · B-ROLL 12 · dos frascos desde arriba · PRODUCTO + PRUEBA SOCIAL + OFERTA**

- Imagen: Dos frascos de gotero Mentra sobre una mesa de madera clara en plano cenital, junto a una libreta cerrada, luz de día de ventana; los frascos llenan medio cuadro.
- Veo: Static camera. Gentle daylight shifts over the table. No dialogue.

**67. R75 · c6 · B-ROLL 13 · cajas de envío apiladas · PRODUCTO + PRUEBA SOCIAL + OFERTA**

- Imagen: Pila de cajas de cartón lisas selladas con cinta, apiladas en el pasillo de un depósito de día con luz de ventana, plano general frontal. Nadie en cuadro. no text.
- Veo: Static camera. Dust floats slowly in the window light over the stacked boxes. No dialogue.

**68. R75 · c6 · B-ROLL 14 · el mismo pitido mañana · PRODUCTO + PRUEBA SOCIAL + OFERTA**

- Imagen: ugc, iphone shot. Hombre argentino 55 años, suéter gris, sentado en el sillón del living de día, de perfil, mano en la oreja, no mira a cámara, resignado. no text.
- Veo: Static camera. He keeps his hand on his ear and looks down, resigned. No dialogue.

**69. R75 · c6 · B-ROLL 15 · reciben la caja en la puerta · OFERTA**

- Imagen: ugc, iphone shot. Close-up manos de mujer de pie en la puerta de su casa reciben una caja de cartón lisa que otra mano entrega; no mira a cámara, sólo las manos en cuadro. no text.
- Veo: Static camera. The hands take the box from the other hand. No dialogue.

**70. R75 · c6 · B-ROLL 16 · se abre la caja: dos frascos · OFERTA**

- Imagen: ugc, iphone shot. Close-up manos de hombre sentado a la mesa del comedor abren una caja de cartón y dentro hay dos frascos de gotero Mentra; no mira a cámara, sólo las manos en cuadro.
- Veo: Static camera. The hands open the flaps of the box and reveal the two bottles. No dialogue.

**71. R75 · c6 · B-ROLL 17 · endcard · OFERTA**


---

## 2. H29 REF — RÉPLICA (7 winners de Meno)

**Diagnóstico medido:** 81 prompts de imagen (+82 de Veo) · imagen 32.0 palabras promedio (mín 18 – máx 40), Veo 15.6 · fuera de 25-35 palabras: 36 · Veo con más de 1 acción: 12 de 82 · con composición/encuadre: 0 · con «Vertical 9:16»: 0 · con «In the first N seconds»: 0 · con sonido (room tone/hum/silent): 0 · con «no ui. no blur.»/extras: 0 · con frasco/producto en la imagen: 29 (36 %)

**Veredicto: BUENA** — igual que R75 (32 palabras, sin composición ni 9:16, 36 % con frasco): formato aprobado.

Fecha: 16-10 (v1) · reformado 18-10 (v3, el vigente)

Archivo de origen: `Downloads/PRODUCCIÓN/H29 REF/MENTRA-H29-PRODUCCION-v3.md`

**1. H29 · c1 · B-ROLL 1 · mano con el pote genérico de farmacia · va en el BLOQUE 2**

- Imagen: ugc, iphone shot. Close-up de la mano de una mujer sosteniendo un pote blanco de cápsulas con etiqueta lisa, sobre una mesa de madera; no mira a cámara, sólo la mano en cuadro. Luz de día. no text.
- Veo: Static camera. The hand tilts the white bottle slightly toward the lens, then holds still. No dialogue.

**2. H29 · c1 · B-ROLL 2 · manos mostrando la caja sellada de Mentra · va en el BLOQUE 3**

- Imagen: ugc, iphone shot. Close-up manos de mujer sentada a la mesa de madera sosteniendo la caja de cartón del frasco de gotero Mentra, sellada, de frente; no mira a cámara, sólo las manos en cuadro. Luz de día.
- Veo: Static camera. The hands turn the sealed box slightly to show its front, then hold still. No dialogue.

**3. H29 · c1 · B-ROLL 3 · manos abren la caja y sacan el frasco · va en el BLOQUE 4**

- Imagen: ugc, iphone shot. Close-up manos de mujer sentada sacando de una caja de cartón abierta el frasco de gotero Mentra; no mira a cámara, sólo las manos en cuadro, el frasco llena medio cuadro. Mesa de madera, luz de día.
- Veo: Static camera. The hands lift the dropper bottle out of the open box and hold it up. No dialogue.

**4. H29 · c1 · B-ROLL 4 · render 3d del frasco Mentra con gota rosa · va en el BLOQUE 4**

- Imagen: Render 3d de un frasco de gotero Mentra flotando sobre fondo oscuro liso, el gotero afuera con una gota rosa en la punta, reflejos dorados suaves, iluminación de estudio, de frente.
- Veo: Slow push-in. The bottle rotates slowly while a pink drop swells at the dropper tip. No dialogue.

**5. H29 · c1 · B-ROLL 5 · dos frascos Mentra junto a la ventana con sol · va en el BLOQUE 5**

- Imagen: ugc, iphone shot. Close-up de dos frascos de gotero Mentra apoyados uno al lado del otro sobre el alféizar de una ventana, luz solar de día entrando de costado, de frente; los frascos llenan medio cuadro.
- Veo: Static camera. Sunlight shifts slowly across the two bottles; dust motes drift in the beam. No dialogue.

**6. H29 · c1 · B-ROLL 6 · otra mujer sonríe y muestra el frasco a cámara · va en el BLOQUE 7**

- Imagen: ugc, iphone shot. Selfie: mujer argentina 42 años de pelo castaño oscuro y camisa a cuadros, de pie en un pasillo claro, sonríe y muestra a cámara el frasco de gotero Mentra; mira a cámara.
- Veo: Handheld POV. She smiles and raises the bottle toward the lens, then tilts it slightly. No dialogue.

**7. H29 · c1 · B-ROLL 7 · frasco Mentra sobre un pedestal de yeso · va en el BLOQUE 8**

- Imagen: ugc, iphone shot. Close-up del frasco de gotero Mentra apoyado sobre un pedestal redondo de yeso crema, fondo liso beige suave, luz de estudio cálida, de frente; el frasco llena medio cuadro.
- Veo: Macro static shot. Soft light glides over the bottle's surface; nothing else moves. No dialogue.

**8. H29 · c1 · B-ROLL 8 · pasillo de depósito con pallets de cajas Mentra · va en el BLOQUE 11**

- Imagen: ugc, iphone shot. Close-up de pallets de cajas de cartón del frasco de gotero Mentra apiladas en un pasillo de depósito con estantes metálicos, las cajas llenan el cuadro, luz de tubos blanca, nadie en cuadro.
- Veo: Static camera. Dust drifts in the fluorescent light; the stacked boxes stay still. No dialogue.

**9. H29 · c1 · B-ROLL 9 · palma abierta con el frasco Mentra, cenital · va en el BLOQUE 13**

- Imagen: ugc, iphone shot. Close-up cenital: la palma abierta de una mujer con el frasco de gotero Mentra apoyado, sobre un mantel de lino claro; no mira a cámara, sólo la mano en cuadro, el frasco llena medio cuadro.
- Veo: Static camera. The fingers curl slowly around the bottle. No dialogue.

**10. H29 · c1 · B-ROLL 10 · endcard reciclada · va en el BLOQUE 13**

- Veo: — **IMAGEN fija**, no se anima

**11. H29 · c2 · B-ROLL 1 · POV manos abren la caja del frasco · va en el BLOQUE 2**

- Imagen: ugc, POV: close-up manos de mujer argentina 45 años sentada abriendo la caja de cartón del frasco de gotero Mentra sobre la mesa; no mira a cámara, sólo las manos. Comedor, luz de día.
- Veo: Handheld POV. Her hands lift the flaps of the cardboard box and open it slowly. No dialogue.

**12. H29 · c2 · B-ROLL 2 · el frasco sobre la mesa del comedor · va en el BLOQUE 3**

- Imagen: Close-up del frasco de gotero Mentra de pie sobre la mesa de un comedor, luz de día, fondo desenfocado con heladera plateada; el frasco llena medio cuadro.
- Veo: Static camera. Soft daylight shifts slowly across the glass of the bottle. No dialogue.

**13. H29 · c2 · B-ROLL 3 · frasco recostado con el gotero afuera · va en el BLOQUE 3**

- Imagen: Close-up del frasco de gotero Mentra recostado sobre una mesa de madera clara, el gotero afuera con líquido rosa en la punta; el frasco llena medio cuadro, luz de día.
- Veo: Static camera. The pink liquid glistens at the dropper tip while the bottle stays still. No dialogue.

**14. H29 · c2 · B-ROLL 4 · fila de cajas del frasco en una estantería · va en el BLOQUE 4**

- Imagen: Primer plano frontal de una estantería iluminada de una tienda con una fila de cajas de cartón del frasco de gotero Mentra apiladas, fondo desenfocado; las cajas llenan el cuadro.
- Veo: Static camera. Soft shop light flickers slightly along the row of boxes. No dialogue.

**15. H29 · c2 · B-ROLL 5 · render 3d del oído con la circulación · va en el BLOQUE 4**

- Imagen: Render 3d ultrarrealista del oído interno en corte: sangre con glóbulos rojos fluyendo por los capilares hacia la cóclea, luz cálida, fondo oscuro. no text.
- Veo: Slow push-in. Red blood cells flow steadily through the capillaries toward the cochlea. No dialogue.

**16. H29 · c2 · B-ROLL 6 · render 3d del oído: las ondas rojas se apagan · va en el BLOQUE 4**

- Imagen: Render 3d ultrarrealista del oído con ondas rojas del zumbido que se apagan y la cóclea pasando a un tono azul calmo, fondo oscuro. no text.
- Veo: Slow push-in. The red waves around the ear fade away and the cochlea glows a calm blue. No dialogue.

**17. H29 · c2 · B-ROLL 7 · ráfaga: hojas de ginkgo en un cuenco · va en el BLOQUE 5**

- Imagen: Hojas reales de ginkgo amarillo-verdosas cayendo dentro de un cuenco de cerámica blanca sobre una mesa, plano cenital, luz natural. no text.
- Veo: Static camera. Ginkgo leaves fall into the ceramic bowl one by one. No dialogue.

**18. H29 · c2 · B-ROLL 8 · ráfaga: manos pelan una banana (B6) · va en el BLOQUE 5**

- Imagen: ugc, POV: close-up manos de mujer argentina 45 años de pie pelando una banana madura; no mira a cámara, sólo las manos. Cocina, luz de día. no text.
- Veo: Handheld POV. Her hands peel back the banana skin slowly. No dialogue.

**19. H29 · c2 · B-ROLL 9 · ráfaga: legumbres (B9) · va en el BLOQUE 5**

- Imagen: Lentejas y garbanzos crudos en montoncitos sobre una mesa de madera rústica, luz natural, plano cenital. no text.
- Veo: Static camera. A few lentils roll gently across the rustic wooden table. No dialogue.

**20. H29 · c2 · B-ROLL 10 · ráfaga: huevos (B12) · va en el BLOQUE 5**

- Imagen: Primer plano de dos huevos marrones enteros sobre una tabla de madera rústica, luz natural lateral, fondo de cocina desenfocado. no text.
- Veo: Static camera. One egg rolls slightly and settles against the other. No dialogue.

**21. H29 · c2 · B-ROLL 11 · ráfaga: naranja y nueces de Brasil (C y selenio) · va en el BLOQUE 5**

- Imagen: Una naranja cortada por la mitad y nueces de Brasil sobre una tabla de madera, luz natural, plano cenital. no text.
- Veo: Static camera, subtle motion. A drop of juice slides down the orange half. No dialogue.

**22. H29 · c2 · B-ROLL 12 · manos desenroscan el frasco · va en el BLOQUE 6**

- Imagen: ugc, iphone shot. Close-up manos de mujer de pie desenroscando la tapa del frasco de gotero Mentra en una cocina; no mira a cámara, sólo las manos en cuadro; el frasco llena medio cuadro.
- Veo: Static camera. Her hands twist off the cap of the bottle and lift the dropper slightly. No dialogue.

**23. H29 · c2 · B-ROLL 13 · POV manos con el frasco en el desayuno · va en el BLOQUE 6**

- Imagen: ugc, POV: close-up manos de mujer argentina 45 años sentada sosteniendo el frasco de gotero Mentra junto a una taza de té y una tostada; no mira a cámara, sólo las manos. Mesa del desayuno, luz de mañana.
- Veo: Handheld POV. Her hands set the bottle down beside the cup and tostada. No dialogue.

**24. H29 · c2 · B-ROLL 14 · caja y frasco junto a lavanda con destellos · va en el BLOQUE 7**

- Imagen: Primer plano de la caja de cartón y el frasco de gotero Mentra sobre una mesa blanca junto a ramitas de lavanda, destellos de luz suaves, fondo claro desenfocado.
- Veo: Static camera. Soft sparkles of light drift over the box, the bottle and the lavender. No dialogue.

**25. H29 · c2 · B-ROLL 15 · frasco recostado sobre el paquete de envío · va en el BLOQUE 7**

- Imagen: Close-up del frasco de gotero Mentra recostado sobre un paquete de envío de cartón, el gotero al lado con líquido rosa; el frasco llena medio cuadro, luz de día.
- Veo: Static camera. The bottle stays still while the pink liquid glistens at the dropper tip. No dialogue.

**26. H29 · c3 · B-ROLL 1 · mujer acostada despierta, mano al oído · va en el BLOQUE 1**

- Imagen: ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, acostada de costado en la cama, mano junto al oído, no mira a cámara, cansada. Dormitorio, luz suave de mañana. no text.
- Veo: Static camera. She shifts on the pillow and touches her ear, eyes tired. No dialogue.

**27. H29 · c3 · B-ROLL 2 · manos apagando el despertador · va en el BLOQUE 1**

- Imagen: ugc, iphone shot. Close-up manos de mujer sentada apagando un despertador sobre la mesita de luz, junto a un vaso de agua; no mira a cámara, sólo las manos en cuadro. Luz de mañana. no text.
- Veo: Static camera. A hand reaches in, switches off the alarm clock and rests on the nightstand. No dialogue.

**28. H29 · c3 · B-ROLL 3 · POV desde la cama mirando el techo · va en el BLOQUE 1**

- Imagen: ugc, POV desde la cama, plano abierto: se ve el techo del dormitorio y la persiana entreabierta, una mano sobre la sábana arrugada. Luz gris de mañana, almohada hundida. no text.
- Veo: Handheld POV. The view drifts slightly toward the blinds while the hand tightens on the sheet. No dialogue.

**29. H29 · c3 · B-ROLL 4 · manos acomodando la almohada · va en el BLOQUE 2**

- Imagen: ugc, iphone shot. Close-up manos de mujer de pie acomodando la almohada y alisando el acolchado de una cama, dormitorio ordenado; no mira a cámara, sólo las manos en cuadro. Luz cálida de tarde. no text.
- Veo: Static camera. The hands plump the pillow and smooth the quilt. No dialogue.

**30. H29 · c3 · B-ROLL 5 · POV sentada en el borde de la cama · va en el BLOQUE 2**

- Imagen: ugc, POV, plano abierto, de una mujer sentada en el borde de la cama: manos sobre los muslos, pies descalzos en la alfombra, mirando hacia abajo. Dormitorio, luz de día. no text.
- Veo: Handheld POV. The hands press on the knees, a tired sigh makes the frame sink slightly. No dialogue.

**31. H29 · c3 · B-ROLL 6 · render 3d del oído con poca sangre llegando · va en el BLOQUE 3**

- Imagen: Render 3d ultrarrealista: corte del oído humano de perfil con el oído interno, vasos finos casi vacíos de sangre y un resplandor rojo tenue del zumbido; fondo oscuro. no text.
- Veo: Slow push-in. Render 3d: a few red blood cells trickle through the thin vessels toward the inner ear while a faint red glow pulses. No dialogue.

**32. H29 · c3 · B-ROLL 7 · mujer en bata frente al espejo del baño · va en el BLOQUE 3**

- Imagen: ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, en bata de baño, de pie en el baño frente al espejo, mano junto al oído, no mira a cámara, preocupada. Luz de mañana. no text.
- Veo: Static camera. She studies herself in the mirror and presses her fingers near the ear. No dialogue.

**33. H29 · c3 · B-ROLL 8 · cafetera goteando café · va en el BLOQUE 4**

- Imagen: ugc, iphone shot. Close-up de una cafetera de filtro goteando café en la jarra, sobre la mesada de una cocina, sin personas en cuadro. Luz de tarde, tono cálido. no text.
- Veo: Static camera. Coffee drips steadily into the glass pot as steam rises. No dialogue.

**34. H29 · c3 · B-ROLL 9 · mujer durmiendo con la lámpara encendida · va en el BLOQUE 4**

- Imagen: ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, acostada en la cama durmiendo, ojos cerrados, no mira a cámara, cansada. Lámpara de mesita encendida, luz cálida en la cara. no text.
- Veo: Static camera, subtle motion. Her chest rises slowly while the lamp glows. No dialogue.

**35. H29 · c3 · B-ROLL 10 · manos tomando una taza junto a un vaso de agua · va en el BLOQUE 4**

- Imagen: ugc, iphone shot. Close-up manos de mujer agarrando una taza de café junto a un vaso de agua sobre la mesa del comedor; no mira a cámara, sólo las manos en cuadro. Luz de día. no text.
- Veo: Static camera. The hand slides the cup away from the glass of water. No dialogue.

**36. H29 · c3 · B-ROLL 11 · render 3d de glóbulos rojos hacia el oído · va en el BLOQUE 5**

- Imagen: Render 3d: pocos glóbulos rojos circulan lentamente por un capilar fino hacia el oído interno, con partículas doradas de cortisol alrededor; fondo oscuro azulado. no text.
- Veo: Slow push-in. Render 3d: red blood cells drift slowly through the capillary while golden particles swirl around them. No dialogue.

**37. H29 · c3 · B-ROLL 12 · mujer de pie en la cocina con una taza · va en el BLOQUE 5**

- Imagen: ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, de pie en la cocina sosteniendo una taza con ambas manos, no mira a cámara, resignada. Luz de día. no text.
- Veo: Static camera. She lifts the cup, hesitates and lowers it again. No dialogue.

**38. H29 · c3 · B-ROLL 13 · manos sirviendo té de una tetera · va en el BLOQUE 5**

- Imagen: ugc, iphone shot. Close-up manos de mujer sirviendo té de una tetera de vidrio en una taza sobre la mesa de la cocina; no mira a cámara, sólo las manos en cuadro. Luz de día. no text.
- Veo: Static camera. Tea pours into the cup and steam curls upward. No dialogue.

**39. H29 · c3 · B-ROLL 14 · mujer resignada en el sillón · va en el BLOQUE 5**

- Imagen: ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, recostada en el sillón del living, se incorpora con esfuerzo, no mira a cámara, resignada. Luz de tarde. no text.
- Veo: Static camera. She pushes herself up from the couch with a heavy sigh. No dialogue.

**40. H29 · c3 · B-ROLL 15 · render 3d de arteria con poco flujo hacia el oído · va en el BLOQUE 6**

- Imagen: Render 3d: interior de una arteria fina que lleva al oído, pocos glóbulos rojos pasando despacio, paredes rosadas, luz suave desde el fondo. no text.
- Veo: Slow push-in. Render 3d: the camera glides inside the vessel as only a few red cells pass by. No dialogue.

**41. H29 · c3 · B-ROLL 16 · mujer en el borde de la cama tapándose el oído · va en el BLOQUE 6**

- Imagen: ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, sentada en el borde de la cama, se tapa el oído con la mano, no mira a cámara, angustiada. Luz de día. no text.
- Veo: Static camera. She presses her hand over her ear and lowers her head. No dialogue.

**42. H29 · c3 · B-ROLL 17 · mujer despertando tranquila y estirándose · va en el BLOQUE 7**

- Imagen: ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, acostada en la cama estirándose al despertar, sonriente, no mira a cámara, tranquila. Luz de ventana, dormitorio. no text.
- Veo: Static camera. She stretches her arms, smiles and relaxes into the pillow. No dialogue.

**43. H29 · c3 · B-ROLL 18 · frasco Mentra en toma de estudio · va en el BLOQUE 7**

- Imagen: ugc, iphone shot. Close-up del frasco de gotero Mentra apoyado sobre fondo oscuro con luz lateral suave, de frente, el frasco llena medio cuadro.
- Veo: Macro static shot. Soft light slides across the bottle while it stays still. No dialogue.

**44. H29 · c3 · B-ROLL 19 · manos mostrando la caja del frasco · va en el BLOQUE 7**

- Imagen: ugc, iphone shot. Close-up manos de mujer sosteniendo la caja de cartón del frasco de gotero Mentra, girándola de frente; no mira a cámara, sólo las manos en cuadro. Mesa de madera.
- Veo: Handheld POV. The hands tilt the box toward the camera and turn it slowly. No dialogue.

**45. H29 · c4 · B-ROLL 1 · selfie en el espejo, se toca el oído cansada · va en el BLOQUE 2**

- Imagen: ugc, iphone shot, selfie mirror shot. Mujer argentina 45 años, pelo oscuro, remera gris, de pie frente al espejo con un celular, se toca el oído; no mira a cámara, cansada. no text.
- Veo: Static camera. She presses two fingers against her ear and sighs, eyes on her own reflection. No dialogue.

**46. H29 · c4 · B-ROLL 2 · mujer en bata se toca la cara frente al espejo del baño · va en el BLOQUE 4**

- Imagen: ugc, iphone shot. Mujer argentina 60 años de pelo castaño oscuro hacia atrás, en bata blanca de toalla, de pie en un baño de azulejos frente al espejo, se toca la cara; no mira a cámara, angustiada. no text.
- Veo: Static camera. She touches her cheek and then her ear, studying her reflection with a worried look. No dialogue.

**47. H29 · c4 · B-ROLL 3 · frasco Mentra sobre la mesa junto a un florero · va en el BLOQUE 5**

- Imagen: ugc, iphone shot. Close-up del frasco de gotero Mentra sobre una mesa de madera junto a un florero de vidrio con flores blancas, de frente, luz de ventana de día; el frasco llena medio cuadro.
- Veo: Macro static shot. Window light softly shifts across the bottle and the flowers. No dialogue.

**48. H29 · c4 · B-ROLL 4 · mujer tranquila frente al espejo de cuerpo entero · va en el BLOQUE 6**

- Imagen: ugc, iphone shot. Mujer argentina 48 años, pelo castaño con canas, remera blanca, de pie frente al espejo de un dormitorio, se acomoda el pelo tras la oreja; no mira a cámara, serena. no text.
- Veo: Static camera. She tucks her hair behind her ear and breathes out with a calm smile. No dialogue.

**49. H29 · c5 · B-ROLL 1 · mujer rubia de perfil con la mano en el oído · va en el BLOQUE 1**

- Imagen: ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie y de perfil junto a la ventana del dormitorio, mano en el oído, no mira a cámara, cansada. no text.
- Veo: Static camera. She stands in profile and presses her fingers against her ear, tired. No dialogue.

**50. H29 · c5 · B-ROLL 2 · mujer rubia sentada en la cama, descansada · va en el BLOQUE 1**

- Imagen: ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, sentada en el borde de la cama, estira los brazos, sonriente, no mira a cámara, tranquila. Dormitorio, luz de mañana. no text.
- Veo: Static camera. She stretches her arms, smiles and exhales, rested. No dialogue.

**51. H29 · c5 · B-ROLL 3 · mujer rubia de frente tapándose los oídos · va en el BLOQUE 2**

- Imagen: ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie y de frente en el dormitorio, se tapa ambos oídos con las manos, no mira a cámara, agobiada. no text.
- Veo: Static camera. She presses both hands over her ears and squeezes her eyes shut. No dialogue.

**52. H29 · c5 · B-ROLL 4 · POV mesita de luz con ruido blanco y un pote · va en el BLOQUE 3**

- Imagen: ugc, iphone shot. Close-up POV: parlante redondo de ruido blanco apoyado sobre una mesita de luz, una mano lo enciende, junto a un pote de cápsulas sin marca y una lámpara de mimbre. Luz tenue. no text.
- Veo: Handheld POV. The hand sets the speaker down beside the tub of capsules. No dialogue.

**53. H29 · c5 · B-ROLL 5 · selfie en espejo de cuerpo entero, mano en el oído · va en el BLOQUE 3**

- Imagen: ugc, iphone shot, selfie mirror shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie frente a un espejo de cuerpo entero, mano en el oído, no mira a cámara, cansada. no text.
- Veo: Static camera. She studies her reflection and touches her ear, defeated. No dialogue.

**54. H29 · c5 · B-ROLL 6 · mujer rubia de perfil frotándose las sienes · va en el BLOQUE 4**

- Imagen: ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie y de perfil frente al ropero, se frota las sienes, no mira a cámara, molesta. Dormitorio de día. no text.
- Veo: Static camera. She rubs her temples and shakes her head, irritated. No dialogue.

**55. H29 · c5 · B-ROLL 7 · mujer rubia con la mano en el pecho, aliviada · va en el BLOQUE 6**

- Imagen: ugc, iphone shot. Plano medio: mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie en el dormitorio, mano en el pecho, no mira a cámara, aliviada. Luz de día. no text.
- Veo: Static camera. She lets out a long breath, hand on her chest, relieved. No dialogue.

**56. H29 · c5 · B-ROLL 8 · mujer rubia durmiendo serena de costado · va en el BLOQUE 8**

- Imagen: ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, acostada de costado en la cama durmiendo, ojos cerrados, no mira a cámara, serena. Dormitorio con lámpara de mimbre apagada. no text.
- Veo: Static camera, subtle motion. Her breathing is slow and steady as the morning light grows. No dialogue.

**57. H29 · c5 · B-ROLL 9 · mujer rubia de perfil escuchando el silencio · va en el BLOQUE 9**

- Imagen: ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, remera deportiva azul, de pie y de perfil en el living, ojos cerrados, no mira a cámara, serena. Luz de día. no text.
- Veo: Static camera. She closes her eyes and breathes in, a calm smile forming. No dialogue.

**58. H29 · c5 · B-ROLL 10 · mujer rubia sonriendo a cámara en el living · va en el BLOQUE 9**

- Imagen: ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, remera deportiva azul, de pie junto a la ventana del living, sonriente, mira a cámara, tranquila. Luz de día. no text.
- Veo: Static camera, subtle motion. She smiles softly to the camera and nods slightly. No dialogue.

**59. H29 · c5 · B-ROLL 11 · mujer rubia leyendo en el sillón, living silencioso · va en el BLOQUE 9**

- Imagen: ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, remera deportiva azul, sentada en el sillón de un living leyendo un libro, no mira a cámara, relajada. Luz suave de tarde. no text.
- Veo: Static camera. She turns a page and looks up with a calm smile. No dialogue.

**60. H29 · c5 · B-ROLL 12 · mujer rubia con una taza mirando por la ventana · va en el BLOQUE 10**

- Imagen: ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, remera deportiva azul, de pie en la cocina con una taza de té, mirando por la ventana, no mira a cámara, tranquila. Luz de día. no text.
- Veo: Static camera. She sips from the cup and gazes out the window, at ease. No dialogue.

**61. H29 · c5 · B-ROLL 13 · manos abriendo las cortinas del dormitorio · va en el BLOQUE 10**

- Imagen: ugc, iphone shot. Close-up manos de mujer de pie abriendo las cortinas de un dormitorio por la mañana, luz entrando; no mira a cámara, sólo las manos en cuadro. no text.
- Veo: Static camera. The hands draw the curtains open and sunlight floods in. No dialogue.

**62. H29 · c6 · B-ROLL 1 · mujer a la mesa de la cocina, mano junto al oído · va en el BLOQUE 1**

- Imagen: ugc, iphone shot. Mujer argentina 52 años de pelo canoso recogido y blusa beige, sentada a la mesa de madera de una cocina, mano junto al oído; no mira a cámara, resignada. no text.
- Veo: Static camera. She rubs the area near her ear, then lowers her hand with a tired sigh. No dialogue.

**63. H29 · c6 · B-ROLL 2 · mujer en el sillón se tapa el oído por el zumbido · va en el BLOQUE 3**

- Imagen: ugc, iphone shot. Mujer argentina 55 años, pelo canoso, blusa blanca, sentada en un sillón, ojos cerrados, se tapa el oído con la mano; no mira a cámara, molesta. no text.
- Veo: Static camera. She covers her ear with her palm and winces, eyes closed. No dialogue.

**64. H29 · c6 · B-ROLL 3 · render 3d del oído con los nervios que se calman · va en el BLOQUE 4**

- Imagen: Render 3d del oído interno en corte, con los nervios resaltados en celeste suave y ondas rojas del zumbido que se apagan; fondo oscuro liso, vista de frente. no text.
- Veo: Slow push-in. The red sound waves fade as the nerves glow a calm blue. No dialogue.

**65. H29 · c7 · B-ROLL 1 · celular con un grupo de Facebook de mujeres que recomiendan · va en el BLOQUE 1**

- Imagen: ugc, iphone shot. Close-up de pantalla de celular con un grupo de Facebook, mensajes de mujeres recomendando, sostenido por una mano en una cocina; sin cara en cuadro. Luz de día. no text.
- Veo: Static camera. A thumb scrolls slowly through the group feed on the phone. No dialogue.

**66. H29 · c7 · B-ROLL 2 · POV manos abriendo la caja del frasco · va en el BLOQUE 3**

- Imagen: ugc, POV: close-up manos de mujer argentina 46 años sentada abriendo la caja de cartón del frasco de gotero Mentra; no mira a cámara, sólo las manos. Mesa de madera de cocina-comedor, luz de día.
- Veo: Handheld POV. Her hands lift the lid of the cardboard box and open it to reveal the bottle inside. No dialogue.

**67. H29 · c7 · B-ROLL 3 · POV manos girando el frasco para mostrar el tamaño · va en el BLOQUE 3**

- Imagen: Sobre «B-ROLL 2»: la caja ya está abierta y las manos sostienen el frasco de gotero Mentra sacado de la caja, a la altura del pecho.
- Veo: Handheld POV. Her hands slowly turn the bottle to show its size, then set it on the wooden table. No dialogue.

**68. H29 · c7 · B-ROLL 4 · plano detalle publicitario del frasco · va en el BLOQUE 4**

- Imagen: ugc, iphone shot. Primer plano publicitario del frasco de gotero Mentra de frente sobre una mesa blanca iluminada, fondo suave desenfocado de cocina; el frasco llena medio cuadro. Luz de estudio cálida.
- Veo: Macro static shot. The bottle stays still while a soft light slides across its label. No dialogue.

**69. H29 · c7 · B-ROLL 5 · render 3d de una silueta de mujer con el oído en calma · va en el BLOQUE 4**

- Imagen: Render 3d de una silueta de mujer de frente, semitransparente, con la zona de los oídos iluminada en azul tranquilo y los hombros relajados, fondo oscuro. no text.
- Veo: Slow push-in. The ear areas glow softly and the silhouette's shoulders relax slightly. No dialogue.

**70. H29 · c7 · B-ROLL 6 · ráfaga: hojas de melisa · va en el BLOQUE 5**

- Imagen: ugc, iphone shot. Close-up de hojas frescas de melisa sobre una tabla de madera, de frente, luz de día de cocina. no text.
- Veo: Static camera. The leaves tremble slightly in the light. No dialogue.

**71. H29 · c7 · B-ROLL 7 · ráfaga: hojas de ginkgo · va en el BLOQUE 5**

- Imagen: ugc, iphone shot. Close-up de hojas verdes de ginkgo en forma de abanico sobre una mesa rústica, luz de día suave, de arriba. no text.
- Veo: Static camera. A fan-shaped leaf quivers slightly. No dialogue.

**72. H29 · c7 · B-ROLL 8 · ráfaga: bananas (vitamina B6) · va en el BLOQUE 5**

- Imagen: ugc, iphone shot. Close-up de dos bananas maduras sobre una mesada de cocina, de frente, luz de día. no text.
- Veo: Static camera. The bananas stay still while the light shifts slightly. No dialogue.

**73. H29 · c7 · B-ROLL 9 · ráfaga: lentejas en cuenco (vitamina B9) · va en el BLOQUE 5**

- Imagen: ugc, iphone shot. Close-up de un cuenco de cerámica lleno de lentejas crudas sobre una mesa de madera clara, de arriba, luz de día. no text.
- Veo: Static camera. A hand drags a spoon through the lentils. No dialogue.

**74. H29 · c7 · B-ROLL 10 · ráfaga: huevos en un cuenco (vitamina B12) · va en el BLOQUE 5**

- Imagen: ugc, iphone shot. Close-up de huevos marrones dentro de un cuenco de cerámica sobre una mesa de cocina, de frente, luz de día. no text.
- Veo: Static camera. A hand sets one more egg gently into the bowl. No dialogue.

**75. H29 · c7 · B-ROLL 11 · ráfaga: naranja y nueces de Brasil (vitamina C y selenio) · va en el BLOQUE 5**

- Imagen: ugc, iphone shot. Close-up de una naranja partida al medio junto a nueces de Brasil sobre una tabla de cocina, de frente, luz de día. no text.
- Veo: Static camera. The cut orange glistens while the light shifts slightly. No dialogue.

**76. H29 · c7 · B-ROLL 12 · render 3d del frasco girando · va en el BLOQUE 5**

- Imagen: Render 3d publicitario del frasco de gotero Mentra girando sobre una superficie reflectante, fondo degradé oscuro con luz suave; el frasco llena medio cuadro.
- Veo: Slow push-in. The bottle rotates slowly, light gliding over its glass. No dialogue.

**77. H29 · c7 · B-ROLL 13 · mujer desayunando con el frasco junto a la taza · va en el BLOQUE 6**

- Imagen: ugc, iphone shot. Mujer argentina 46 años sentada a la mesa de la cocina, desayuna con una taza de café, frasco de gotero Mentra junto a la taza, no mira a cámara, tranquila. Luz de día.
- Veo: Static camera. She sips her coffee calmly and sets the cup down beside the bottle. No dialogue.

**78. H29 · c7 · B-ROLL 14 · frasco con el gotero afuera sobre la mesa, de arriba · va en el BLOQUE 6**

- Imagen: ugc, iphone shot. Plano cenital del frasco de gotero Mentra sobre una mesa de madera con el gotero afuera, apoyado en un plato blanco, líquido rosa; el frasco llena medio cuadro. Luz de día.
- Veo: Static camera. The bottle stays still while soft daylight shifts across the table. No dialogue.

**79. H29 · c7 · B-ROLL 15 · caja y frasco sobre la mesa iluminada del comedor · va en el BLOQUE 7**

- Imagen: ugc, iphone shot. Close-up de la caja de cartón del frasco de gotero Mentra y el frasco al lado, sobre la mesa de madera de un comedor con ventanal; el frasco llena medio cuadro. Luz de día.
- Veo: Static camera. Daylight shifts slowly across the box and the bottle, which stay still. No dialogue.

**80. H29 · c7 · B-ROLL 16 · dos frascos y caja sobre un podio (2x1) · va en el BLOQUE 8**

- Imagen: Close-up, render publicitario de dos frascos de gotero Mentra y su caja de cartón sobre un podio de piedra clara, fondo liso suave, luz de estudio; los frascos llenan medio cuadro.
- Veo: Static camera. A soft light sweeps slowly across the two bottles on the pedestal. No dialogue.

**81. H29 · c7 · B-ROLL 17 · mujer tranquila con un vaso de agua y el frasco en la mesa · va en el BLOQUE 9**

- Imagen: ugc, iphone shot. Close-up manos de mujer sentada a la mesa sosteniendo un vaso de agua, frasco de gotero Mentra sobre la mesa, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro. Luz de día.
- Veo: Static camera. She lifts the glass of water slowly, glancing at the bottle on the table. No dialogue.

**82. H29 · c7 · B-ROLL 18 · POV manos enroscando el gotero del frasco · va en el BLOQUE 9**

- Imagen: Sobre «B-ROLL 2»: las manos sostienen el frasco de gotero Mentra y enroscan el gotero, a la altura del pecho, sin la caja.
- Veo: Handheld POV. Her hands screw the dropper back onto the bottle and hold it toward the camera. No dialogue.

---

## 3. H39 FOUNDER (FIN DE AÑO) — FOUNDER

**Diagnóstico medido:** 34 prompts de imagen (+34 de Veo) · imagen 59.5 palabras promedio (mín 18 – máx 77), Veo 28.5 · fuera de 25-35 palabras: 32 · Veo con más de 1 acción: 24 de 34 · con composición/encuadre: 9 · con «Vertical 9:16»: 30 · con «In the first N seconds»: 30 · con sonido (room tone/hum/silent): 8 · con «no ui. no blur.»/extras: 30 · con frasco/producto en la imagen: 3 (9 %)

**Veredicto: EMPIEZA A FALLAR** — primera tanda donde cada prompt trae «Vertical 9:16, cuadro completo. no ui. no blur.», «In the first 2 seconds» y «room tone», casi el doble de palabras y el frasco cae a 9 %.

Fecha: 16-10

Archivo de origen: `Downloads/PRODUCCIÓN/H39 FOUNDER - FIN DE AÑO/MENTRA-H39-FOUNDER-BROLL.md`

**1. HOOK 01 · 1 · Otro fin de año · 5.00 s · H01-a**

- Imagen: ugc, iphone shot. Close-up de un calendario de pared de papel en una cocina, luz de mañana de verano; el título dice exactamente «DICIEMBRE» y la grilla muestra los números de los días del 1 al 31, ningún otro texto. Una mano con un fibrón rojo grueso ya tachó casi todos los días y está por tachar el siguiente. Vertical 9:16, cuadro completo. no ui. no blur.
- Veo: Static camera, very slight push-in. In the first 2 seconds the hand draws a firm red cross over one more day of December, then slides the marker toward the 31. Natural room tone. No dialogue.

**2. HOOK 02 · 2 · Se termina el 2026 · 8.17 s · H02-a**

- Imagen: ugc, iphone shot. Globos metalizados dorados con forma de número que forman 2026 (dígitos 2, 0, 2, 6) flotando frente a una pared lisa clara en una fiesta de verano, el último globo (el 6) ya blando y caído, luces cálidas de fiesta. Nadie en cuadro. Los dígitos son el único texto. Vertical 9:16, cuadro completo. no ui. no blur.
- Veo: Static camera. In the first 2 seconds the gold balloon '6' visibly deflates, folds over and drops to the floor while the other three balloons stay up. Soft party room tone. No dialogue.

**3. HOOK 02 · 2 · Se termina el 2026 · 8.17 s · H02-b**

- Imagen: ugc, iphone shot. Close-up de un reloj de arena de vidrio sobre una mesa de madera, casi toda la arena ya cayó al bulbo de abajo, luz de día brillante de verano, poca profundidad de campo. Nadie en cuadro. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera, very slow push-in. In the first 2 seconds the last stream of sand keeps falling grain by grain into the full bottom bulb, sunlight glinting on the glass. No dialogue.

**4. HOOK 03 · 3 · Ocho años más · 4.33 s · H03-a**

- Imagen: ugc, iphone shot. Plano abierto de un dormitorio de noche, iluminado sólo por un velador cálido. Un hombre argentino de 55 años sentado al borde de la cama, una mano apretada contra la cabeza, ojos cerrados, con dolor. Una onda sonora roja brillante sale de su oído y llena el cuarto. Noche de verano, ventana apenas abierta. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera, very slow push-in. In the first 2 seconds the red sound wave pulses outward from his ear in expanding rings across the room while he squeezes his temple. Faint high-pitched ringing ambience. No dialogue.

**5. HOOK 04 · 4 · Diciembre el peor mes · 10.73 s · H04-a**

- Imagen: ugc, iphone shot. Cielo nocturno sobre los techos de un barrio residencial argentino, varios fuegos artificiales estallando a la vez en dorado, rojo y verde, ventanas cálidas abajo, noche de verano. Nadie en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
- Veo: Static camera. In the first 2 seconds a big firework bursts in the center of the sky followed by two more, light flashing on the rooftops. Distant firework booms and crackles. No dialogue.

**6. HOOK 04 · 4 · Diciembre el peor mes · 10.73 s · H04-b**

- Imagen: ugc, iphone shot. Close-up de una mano que enciende la mecha de un volcán de pirotecnia chico apoyado en las baldosas de un patio de noche, la llama recién prende, guirnalda de luces cálidas desenfocada atrás. Sólo la mano y la pirotecnia en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
- Veo: Static camera. In the first 2 seconds the fuse sparks and the firework fountain erupts into a column of golden sparks while the hand pulls away fast. Loud crackling and hissing. No dialogue.

**7. HOOK 05 · 5 · Se vienen las fiestas · 7.40 s · H05-a**

- Imagen: ugc, iphone shot. Living decorado para Navidad al atardecer en un verano argentino: arbolito encendido a la izquierda, guirnaldas y luces titilando alrededor de una ventana abierta con luz dorada cálida, un ventilador de pie en la esquina. Nadie en cuadro. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no text. no ui. no blur.
- Veo: Static camera, slow push-in. In the first 2 seconds the fairy lights on the garland and the tree start blinking in sequence while the sheer curtain moves in the warm breeze. No dialogue.

**8. HOOK 05 · 5 · Se vienen las fiestas · 7.40 s · H05-b**

- Imagen: ugc, iphone shot. Macro de un despertador digital sobre una mesa de luz de noche que marca 03:14 en números blancos, un velador chico encendido al lado, el resto del dormitorio oscuro y desenfocado. Nadie en cuadro. Los dígitos son el único texto. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no ui. no blur.
- Veo: Static camera, very slow push-in. In the first 2 seconds the digits flip from 03:14 to 03:15 and the lamp flickers once. Silent room with a faint high ringing tone. No dialogue.

**9. HOOK 06 · 6 · Cansado y estresado · 5.37 s · H06-a**

- Imagen: ugc, iphone shot. Punto de vista desde el asiento del conductor, dos manos aferradas al volante, el parabrisas muestra un embotellamiento con luces de freno rojas adelante en una tarde calurosa de verano, aire vibrando sobre los autos, anteojos de sol sobre el tablero. No se ven caras. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera. In the first 2 seconds the fingers drum impatiently on the wheel while the brake lights ahead flash red and the line of cars barely moves. Muffled car horns and engine idle. No dialogue.

**10. HOOK 07 · 7 · Mesa de Navidad · 8.13 s · H07-a**

- Imagen: ugc, iphone shot. Plano abierto de una mesa larga de cena de Navidad en el patio, de noche, en un verano argentino, guirnalda de luces arriba, una familia argentina numerosa de distintas edades hablando y riendo alrededor de la mesa, fuentes de comida, nadie levanta copas. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera, slow push-in. In the first 2 seconds people talk animatedly and two hands pass a large platter across the table while others laugh. Lively overlapping conversation and soft crickets. No dialogue.

**11. HOOK 07 · 7 · Mesa de Navidad · 8.13 s · H07-b**

- Imagen: ugc, iphone shot. Close-up de una única silla vacía en la punta de una mesa de fiesta al aire libre de noche, un plato con cubiertos intacto delante, guirnalda de luces y el brillo desenfocado de la fiesta atrás, nadie en cuadro. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera, slow push-in on the chair. In the first 2 seconds the string lights flicker softly and a paper napkin on the plate lifts and settles in the breeze. Distant party chatter fading to a faint high ringing. No dialogue.

**12. HOOK 08 · 8 · Lo que sí cumplas · 5.70 s · H08-a**

- Imagen: ugc, iphone shot. Close-up cenital de una mano con una lapicera sobre una libreta abierta en una mesa de madera; la página dice a mano exactamente «Propósitos» y debajo un solo renglón escrito a mano que dice exactamente «bajar el pitido», la lapicera por subrayarlo; el resto de la página en blanco. Ningún otro texto. Vertical 9:16, cuadro completo. no ui. no blur.
- Veo: Static top-down camera. In the first 2 seconds the pen draws a steady underline beneath the line already written. Soft pen-on-paper sound. No dialogue.

**13. HOOK 09 · 9 · Brindaste con el pitido · 5.30 s · H09-a**

- Imagen: ugc, iphone shot. Primerísimo primer plano de dos copas de sidra chocando de noche, sidra dorada con burbujas que suben, luces cálidas de fiesta desenfocadas atrás, sólo las copas y los dedos desenfocados en las bases, sin caras. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera. In the first 2 seconds the two glasses clink and a few drops of cider splash up while bubbles race to the surface. Crisp glass clink and festive murmur. No dialogue.

**14. HOOK 10 · 10 · Vacaciones · 10.99 s · H10-a**

- Imagen: ugc, iphone shot. Playa de la costa atlántica argentina en enero: filas de sombrillas de colores sobre la arena, mar calmo, figuras diminutas lejanas caminando en la orilla, cielo soleado. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
- Veo: Static camera. In the first 2 seconds gentle waves roll in and foam slides up the sand while the umbrellas flutter in the breeze. Waves and distant seagulls. No dialogue.

**15. HOOK 10 · 10 · Vacaciones · 10.99 s · H10-b**

- Imagen: ugc, iphone shot. Dormitorio de una cabaña frente al mar de noche, cama tendida con la almohada intacta, ventilador de techo girando arriba, velador encendido, cortina entreabierta sobre una ventana oscura. Nadie en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
- Veo: Static camera, slow push-in. In the first 2 seconds the ceiling fan keeps turning and the curtain sways while the bed stays untouched. Fan hum and a faint high ringing tone. No dialogue.

**16. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C01**

- Imagen: ugc, iphone shot. Escritorio de oficina de noche con pilas altas de carpetas y papeles al lado de un monitor encendido y una lámpara de escritorio, oficina vacía desenfocada atrás, noche de verano. Nadie en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
- Veo: Static camera, slow push-in. In the first 2 seconds a top folder slides and the whole stack of papers shifts and settles, the monitor light flickers. Quiet office hum. No dialogue.

**17. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C02**

- Imagen: ugc, iphone shot. Close-up de una mano apretando una pelota antiestrés roja sobre un escritorio, nudillos tensos, una taza de café frío y un teclado desenfocados atrás. Sólo la mano en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
- Veo: Static camera. In the first 2 seconds the fingers squeeze the stress ball hard and release, the ball deforming each time. No dialogue.

**18. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C03**

- Imagen: Render 3d: corte transversal del oído humano, las ondas de sonido en el canal auditivo y el oído interno brillan en rojo, fondo azul oscuro. no text.
- Veo: Slow push-in. Red sound waves inside the inner ear grow bigger and brighter, pulsing faster. No dialogue.

**19. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C04**

- Imagen: ugc, iphone shot. Close-up cenital de una mano que sirve con una cuchara rodajas de vitel toné en un plato sobre un mantel de fiesta, una ensaladera de ensalada rusa y una panera en los bordes. Sólo la mano en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
- Veo: Static top-down camera. In the first 2 seconds the spoon lowers two slices of vitel toné onto the plate and sauce drips slowly. No dialogue.

**20. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C05**

- Imagen: ugc, iphone shot. Close-up de una botella de sidra sostenida por una mano sobre una mesa de patio de noche, el corcho a punto de saltar, guirnalda de luces desenfocada atrás. Sin caras. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
- Veo: Static camera. In the first 2 seconds the cork shoots out with a pop, foam gushes over the neck of the bottle. Loud cork pop and fizzing. No dialogue.

**21. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C06**

- Imagen: ugc, iphone shot. Un celular boca arriba sobre una mesa junto a platos sucios y copas vacías de una fiesta, la pantalla encendida marca 23:40, la fiesta desenfocada atrás. Nadie en cuadro. Los dígitos son el único texto. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no ui. no blur.
- Veo: Static camera, slow push-in. In the first 2 seconds the screen's digits change from 23:40 to 23:41. Muffled party noise. No dialogue.

**22. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C07**

- Imagen: ugc, iphone shot. Pileta de la cocina de noche, llena de platos sucios y copas después de una fiesta, una canilla que gotea, una única luz tenue arriba, todo quieto. Nadie en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
- Veo: Static camera, very slow push-in. In the first 2 seconds a single drop falls from the tap into the sink and ripples through the water. Total silence with only the drip. No dialogue.

**23. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C08**

- Imagen: Render 3d: oído interno en un espacio oscuro y silencioso, ondas sonoras rojas finas que siguen pulsando desde la cóclea, fondo oscuro. no text.
- Veo: Slow push-in. Thin red sound waves keep pulsing from the cochlea in the dark, never fading. No dialogue.

**24. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C09**

- Imagen: ugc, iphone shot. Close-up de dos manos cerrando la tapa de una caja de cartón llena de adornos navideños y luces enredadas, un rollo de cinta al lado, el estante de un placard atrás. Sólo las manos en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
- Veo: Static camera. In the first 2 seconds the hands fold the lid shut and press a strip of tape across it. No dialogue.

**25. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C10**

- Imagen: ugc, iphone shot. Close-up de una mano que corta un pan dulce con un cuchillo de pan sobre una tabla de madera, se ven las frutas abrillantadas en la rodaja, luz brillante de mañana de verano. Sólo la mano y el pan dulce en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
- Veo: Static camera. In the first 2 seconds the knife cuts a slow, clean slice through the pan dulce and the slice falls over on the board. No dialogue.

**26. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C11**

- Imagen: Render 3d: corte de la boca, gotas rosadas que caen bajo la lengua y se absorben en los vasos sanguíneos pequeños, fondo oscuro. Sin cara. no text.
- Veo: Slow push-in. Pink drops fall under the tongue, sink in and merge into the bloodstream. No dialogue.

**27. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C12**

- Imagen: Render 3d: oído interno con grandes ondas sonoras rojas dentro de la cóclea, fondo azul oscuro. no text.
- Veo: Slow push-in. The big red sound waves shrink step by step and turn from red to soft calm blue. No dialogue.

**28. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C13**

- Imagen: ugc, iphone shot. Close-up de la perilla de volumen de un amplificador hi-fi vintage casi al máximo, luz indicadora cálida, metal cepillado. Nadie en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
- Veo: Static camera. In the first 2 seconds the knob turns down smoothly to a low but not zero position and the indicator glow dims slightly. No dialogue.

**29. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C14**

- Imagen: ugc, iphone shot. Close-up de una botella de sidra que sirve sidra dorada en una copa flauta, burbujas que suben, luces cálidas de fiesta desenfocadas atrás, sólo el pico de la botella y la copa. Sin caras. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
- Veo: Static camera. In the first 2 seconds cider pours into the flute and foam climbs to the rim as bubbles rise. Pouring and fizzing sound. No dialogue.

**30. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C15**

- Imagen: ugc, iphone shot. Close-up de tres frascos de gotero Mentra idénticos en fila sobre una mesada oscura de cocina, tal cual la imagen de referencia del producto adjunta, etiqueta hacia la cámara, luz suave de día. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no ui. no blur.
- Veo: Static camera, slow push-in. In the first 2 seconds light slowly sweeps across the three bottles from left to right. Veo should keep the bottle labels unchanged. No dialogue.

**31. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C16**

- Imagen: ugc, iphone shot. Una caja de cartón de envío con el logo Mentra (tomá el logo de la imagen de referencia del producto adjunta) en el umbral de una casa en un día soleado de verano, puerta de entrada y plantas atrás. Nadie en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no ui. no blur.
- Veo: Static camera, slow push-in on the box. In the first 2 seconds a light breeze moves the leaves of the potted plant next to the box. No dialogue.

**32. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C17**

- Imagen: ugc, iphone shot. Close-up de un frasco de gotero Mentra, tal cual la imagen de referencia del producto adjunta, de pie sobre una mesa de madera clara, luz suave de día. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no ui. no blur.
- Veo: Static camera, slow push-in on the bottle. In the first 2 seconds daylight shifts softly across the glass. Veo should keep the label unchanged. No dialogue.

**33. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C18**

- Imagen: ugc, iphone shot. Close-up de una mano que desliza hacia la cámara un sobre lleno de billetes de pesos argentinos sobre una mesa de madera, luz de día brillante, nada más en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
- Veo: Static camera. In the first 2 seconds the hand pushes the envelope forward across the table and lifts away. No dialogue.

**34. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C19**

- Imagen: ugc, iphone shot. Close-up de una mano que sostiene en alto hacia la cámara un frasco de gotero Mentra, tal cual la imagen de referencia del producto adjunta, un ambiente luminoso desenfocado atrás. Sólo la mano y el frasco en cuadro. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no ui. no blur.
- Veo: Static camera. In the first 2 seconds the hand gently turns the bottle so the label faces the lens. Veo should keep the label unchanged. No dialogue.

---

## 4. H30 REHOOK — REHOOK 3D (primeros 3 s)

**Diagnóstico medido:** 8 prompts de imagen (+8 de Veo) · imagen 45.2 palabras promedio (mín 41 – máx 50), Veo 41.8 · fuera de 25-35 palabras: 8 · Veo con más de 1 acción: 8 de 8 · con composición/encuadre: 5 · con «Vertical 9:16»: 8 · con «In the first N seconds»: 1 · con sonido (room tone/hum/silent): 3 · con «no ui. no blur.»/extras: 8 · con frasco/producto en la imagen: 1 (12 %)

**Veredicto: MALA** — rehook 3D con tiempos («by 2 seconds», «from the first frame»), 9:16, no ui/no blur y «amp hum»: 45 palabras y 2-3 acciones por Veo.

Fecha: 16-10

Archivo de origen: `Downloads/PRODUCCIÓN/H30 REHOOK/MENTRA-H30-REHOOK-3D.md`

**1. h1 · h1 · «¿El tinitus crónico se puede revertir?» · h1-a**

- Imagen: Radiografía (rayos X) en azul y blanco de una cabeza humana de perfil, sólo cráneo y silueta, sin rasgos de cara reconocibles; el oído interno brilla en rojo intenso, inflamado, en el centro del cuadro. Vertical 9:16. no text. no ui. no blur.
- Veo: Static camera, X-ray look. From the first frame the red glow inside the ear pulses and then fades out steadily, turning from red to cool blue-white, until the ear looks clean and healthy by 2 seconds. Skull silhouette stays still. Silent, no dialogue, no people, no text.

**2. h2 · h2 · «Doc, ¿el pitido se puede frenar o me te · h2-a**

- Imagen: ugc, iphone shot. Close-up de un ecualizador de LED de un equipo de audio negro, todas las columnas de LED encendidas al tope en rojo, cuarto con luz tenue de día. Sin letras ni números a la vista. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera. From the first frame the red LED bars drop all at once, falling fast down to the bottom of the display, where only the lowest LEDs stay lit, and they are green by 1.8 seconds. Faint amp hum. No dialogue, no people.

**3. h2 · h2 · «Doc, ¿el pitido se puede frenar o me te · h2-b**

- Imagen: ugc, iphone shot. Close-up de la pantalla de un osciloscopio sobre un banco de trabajo, grilla oscura sin números ni letras, una línea roja aguda y continua en picos finos que cruza toda la pantalla. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera, very slight push-in. The sharp red trace keeps scrolling across the oscilloscope screen from the first frame, one continuous unbroken line that never stops or flattens. No dialogue, no people.

**4. h3 · h3 · «¿El tinnitus crónico se puede revertir? · h3-a**

- Imagen: Render 3d: macro de un campo de pelitos sensoriales del oído, finos, rosa pálido y erguidos como pasto alto, sobre tejido verde azulado; estelas de viento rojo recién entrando por la derecha; franja de arriba vacía y desenfocada. Vertical 9:16. no text. no ui. no blur.
- Veo: Static camera, very slow push-in. In the first half second a strong red wind sweeps in from the right and bends the whole field of hairs over, flattening them to the left, and by 2 seconds they lie crushed and flat. No dialogue, no people, no text.

**5. h4 · h4 · «El suplemento más importante para el ti · h4-a**

- Imagen: ugc, iphone shot. Foto realista de producto, no render: un frasco de gotero Mentra, tal cual la imagen de referencia del producto adjunta, de pie sobre una mesa de madera clara, luz suave de día, mucho espacio libre arriba. Vertical 9:16, cuadro completo. no ui. no blur.
- Veo: Static camera. From the first frame dozens of identical real bottles fall from above the frame onto the wooden table, bouncing and settling into a loose pile by 2 seconds. Veo should keep every bottle label unchanged. Soft clinking. No dialogue, no people.

**6. h4 · h4 · «El suplemento más importante para el ti · h4-b**

- Imagen: ugc, iphone shot. Macro de una hoja de ginkgo real, verde, sostenida a contraluz con el sol detrás pero tapado, la hoja apagada y oscura, nervaduras apenas visibles, jardín desenfocado atrás. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static macro camera. From the first frame the sun breaks through and light passes through the ginkgo leaf, and its veins glow bright like blood vessels, fully lit by 1.1 seconds. No dialogue, no people, no text.

**7. h6 · h6 · «Si el pitido en los oídos no te da treg · h6-a**

- Imagen: Imagen de cámara térmica (mapa de calor) de una cabeza humana de perfil, sólo silueta sin rasgos de cara reconocibles, en azul y violeta; el oído brilla naranja. La cabeza en el centro y la mitad de abajo. Sin escala ni números. Vertical 9:16. no text. no ui. no blur.
- Veo: Static thermal camera. From the first frame the ear pulses like a heartbeat, three beats, each hotter than the last, going from orange to red to white-hot and saturating by 1.4 seconds, with heat spreading around the ear. Silent, no dialogue, no text.

**8. h6 · h6 · «Si el pitido en los oídos no te da treg · h6-b**

- Imagen: Render 3d: una cóclea (caracol del oído interno) de marfil mate, grande y centrada, con cinco pequeñas luces redondas apagadas a lo largo de su espiral, fondo verde petróleo oscuro, franja de arriba libre. Vertical 9:16. no text. no ui. no blur.
- Veo: Static camera, slight push-in. From the first frame the lights along the spiral flash red like an alarm, blinking fast in rapid sequence, three or four flashes in the first second and a half, nonstop. No dialogue, no people, no text.

---

## 5. H35 FOUNDER (EVALUACIÓN) · 6 arranques v2 — FOUNDER

**Diagnóstico medido:** 6 prompts de imagen (+6 de Veo) · imagen 72.2 palabras promedio (mín 67 – máx 82), Veo 34.7 · fuera de 25-35 palabras: 6 · Veo con más de 1 acción: 6 de 6 · con composición/encuadre: 6 · con «Vertical 9:16»: 6 · con «In the first N seconds»: 6 · con sonido (room tone/hum/silent): 5 · con «no ui. no blur.»/extras: 6 · con frasco/producto en la imagen: 3 (50 %)

**Veredicto: MALA** — 72 palabras promedio: escenas armadas con composición («solo la mano, los billetes y la billetera en cuadro»), 9:16, «In the first 2 seconds» y «room tone».

Fecha: 17-10

Archivo de origen: `Downloads/MENTRA-H35-FOUNDER-ARRANQUES-V2.md`

**1. HOOK 03 · Te devolvemos todo el dinero · arranque  · H03-a**

- Imagen: ugc, iphone shot. Primer plano cerrado sobre una mesa de madera de cocina: una mano adulta guarda un fajo de billetes doblados dentro de una billetera de cuero marrón abierta. Los billetes se ven doblados y de canto, sin números ni letras legibles. Sólo la mano, los billetes y la billetera en cuadro. Luz de día cálida. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera, very slight push-in. In the first 2 seconds the hand slides the folded bills fully into the open wallet and taps them flat once. Soft kitchen room tone. No dialogue.

**2. HOOK 04 · Otro humo más · arranque 0 → 1.ª minipau · H04-a**

- Imagen: ugc, iphone shot. Plano abierto frontal de un botiquín de baño con las dos puertas abiertas, repleto de frascos de suplementos, goteros, blísters y cajitas de remedios a medio usar, amontonados y desordenados en todos los estantes, de arriba abajo y de punta a punta. Baño de casa argentina con azulejos blancos, luz de día. Ningún envase con letras legibles. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Slow push-in toward the cabinet. In the first 2 seconds one small bottle on the top shelf tips over and knocks a blister pack into the sink below. Quiet bathroom room tone. No dialogue.

**3. HOOK 05 · 3 meses pagando 2 · arranque 0 → 2,0 s · H05-a**

- Imagen: ugc, iphone shot. Plano cerrado a la altura de la mesa: dos frascos goteros Mentra (iguales a la foto de referencia) parados en fila sobre una mesa de madera clara, y una mano adulta apoyando el tercero al lado, completando la fila de tres. Los tres frascos centrados a lo ancho y a media altura del cuadro, con aire arriba y abajo. Luz de día suave. Vertical 9:16, cuadro completo. no ui. no blur.
- Veo: Static camera. In the first 1.5 seconds the hand sets the third dropper bottle down next to the other two and pulls away, leaving three bottles in a row. Soft tap of glass on wood. No dialogue.

**4. HOOK 06 · Imaginate dormir en silencio · arranque  · H06-a**

- Imagen: ugc, iphone shot. Plano abierto de un dormitorio de casa argentina de noche: cama matrimonial con las sábanas revueltas y la almohada hundida, sin nadie; la lámpara de la mesa de luz encendida da una luz cálida baja y entra luz azul de luna por la persiana. El tercio de arriba del cuadro queda oscuro y despejado. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera, very slow push-in toward the bed. In the first 2 seconds the sheet slides slightly off the edge of the bed and the lamp light flickers once. Quiet night room tone. No dialogue.

**5. HOOK 07 · Alguien en tu casa con pitido · arranque · H07-a**

- Imagen: ugc, iphone shot. Plano cerrado de perfil de una mujer argentina de unos 65 años en la cocina de su casa, de día, que se lleva la mano a la oreja con gesto de molestia, los ojos entrecerrados; junto a su oído salen ondas rojas finas y brillantes, como un pitido que la molesta. Cabeza y mano centradas a media altura del cuadro, con aire arriba y abajo. No mira a cámara. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera. In the first 2 seconds she presses her palm against her ear and squeezes her eyes shut while the thin red waves pulse out from her ear. Faint high-pitched ringing, kitchen room tone. No dialogue.

**6. HOOK 08 · Siempre les faltaba un frasco · arranque · H08-a**

- Imagen: ugc, iphone shot. Plano abierto desde arriba en diagonal de una mesa larga de despacho llena de cajas de cartón marrón abiertas, sin etiquetas ni letras, cada una con dos frascos goteros Mentra (iguales a la foto de referencia) sobre papel de relleno; las cajas ocupan toda la mesa de punta a punta y siguen fuera de cuadro. Luz de día de un pequeño depósito. Vertical 9:16, cuadro completo. no ui. no blur.
- Veo: Slow lateral camera slide along the table. In the first 2 seconds a hand enters from the edge and closes the flaps of one box. Soft cardboard rustle, warehouse room tone. No dialogue.

---

## 6. H40 FOUNDER (TAPA VS BAJA) — FOUNDER

**Diagnóstico medido:** 31 prompts de imagen (+31 de Veo) · imagen 56.4 palabras promedio (mín 19 – máx 83), Veo 33.0 · fuera de 25-35 palabras: 29 · Veo con más de 1 acción: 26 de 31 · con composición/encuadre: 13 · con «Vertical 9:16»: 28 · con «In the first N seconds»: 31 · con sonido (room tone/hum/silent): 8 · con «no ui. no blur.»/extras: 17 · con frasco/producto en la imagen: 4 (13 %)

**Veredicto: MALA** — mismo molde que H39 con aún más composición («el tercio de arriba queda despejado para el texto»): 56 palabras, 28 de 31 con 9:16.

Fecha: 17-10

Archivo de origen: `Downloads/PRODUCCIÓN/H40 FOUNDER - TAPA VS BAJA/MENTRA-H40-FOUNDER-BROLL.md`

**1. HOOK 01 · 1 · Todo lo que aprendí · 5.97 s · H01-a**

- Imagen: ugc, iphone shot. Plano abierto de un dormitorio de día con luz de mañana de primavera: una mujer argentina de unos 50 años sentada al borde de la cama deshecha, se frota los ojos, cansada, no durmió. El tercio de arriba del cuadro queda tranquilo y despejado (ahí la edición pone la pregunta en texto grande). Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera, very slight push-in. In the first 2 seconds she rubs her eyes with both hands, lets out a tired breath and drops her hands to her lap. Soft morning room tone. No dialogue.

**2. HOOK 01 · 1 · Todo lo que aprendí · 5.97 s · H01-b**

- Imagen: ugc, iphone shot. Plano cenital cerrado de una gradilla con tres tubos de ensayo de vidrio sobre una mesada blanca de laboratorio, con líquidos transparentes; un gotero sostenido por una mano sobre el tubo del medio, con una gota rosa por caer. Sólo la mano y los tubos en cuadro. Luz de día. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static top-down camera. In the first 2 seconds the pink drop falls into the middle tube and blooms into soft pink swirls while the hand pulls away. Quiet lab room tone. No dialogue.

**3. HOOK 02 · 2 · Te sube cuando volvés a casa · 6.70  · H02-a**

- Imagen: ugc, iphone shot. Plano cerrado desde ADENTRO de la casa: la puerta de entrada se abre hacia el hall y una mano con un llavero entra sosteniendo las llaves, el brazo y la mochila de trabajo al hombro en el borde del cuadro, luz cálida del atardecer de primavera entrando desde afuera. Sin caras. El tercio de arriba del cuadro queda tranquilo y despejado (ahí la edición pone la pregunta en texto grande). Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera, slight handheld feel. In the first 2 seconds the door swings open into the hall and the hand with the keys comes in and drops them on the hall table, warm dusk light spilling in behind. Door creak, quiet house. No dialogue.

**4. HOOK 02 · 2 · Te sube cuando volvés a casa · 6.70  · H02-b**

- Imagen: ugc, iphone shot. Primer plano de un interruptor de luz blanco en una pared de un pasillo, una mano apoyada sobre él; al fondo desenfocado un living vacío y en penumbra con un sillón. Sólo la mano en cuadro. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera, very slow push-in. In the first 2 seconds the finger presses the switch and the empty living room lights up warm behind it; the house stays completely quiet. Faint high ringing tone. No dialogue.

**5. HOOK 03 · 3 · Te lo digo de frente · 3.70 s · H03-a**

- Imagen: ugc, iphone shot. Plano abierto de la sala de espera de un consultorio de día: una mujer argentina de unos 35 años sola, sentada en una silla, mirando el celular con gesto resignado (la pantalla no se ve), sillas vacías a los lados. El tercio de arriba del cuadro queda tranquilo y despejado (ahí la edición pone la pregunta en texto grande). Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera, very slight push-in. In the first 2 seconds she scrolls slowly with her thumb, sighs and lets her shoulders drop. Quiet waiting-room ambience. No dialogue.

**6. HOOK 04 · 4 · Las tres cosas lo tapan · 4.77 s · H04-a**

- Imagen: ugc, iphone shot. Plano cenital cerrado de una mesa de luz de madera de día: dos manos empujan con bronca hacia los costados un parlante cilíndrico negro, un audífono para sordera retroauricular color beige y una caja de pastillas blanca lisa, sin ningún texto. Sólo las manos y los tres objetos. El tercio de arriba del cuadro queda tranquilo y despejado (ahí la edición pone la pregunta en texto grande). Vertical 9:16, cuadro completo. no ui. no blur.
- Veo: Static top-down camera. In the first 2 seconds both hands shove the speaker, the hearing aid and the pill box sharply to the sides, the box tumbling, leaving the table empty. No dialogue.

**7. HOOK 05 · 5 · No es tarde · 5.30 s · H05-a**

- Imagen: ugc, iphone shot. Plano cerrado de un hombre argentino de unos 70 años, pelo canoso, sentado en un sillón de living con luz dorada de la tarde de primavera por una ventana; la mano arrugada apoyada contra su oreja, mirada perdida. El tercio de arriba del cuadro queda tranquilo y despejado (ahí la edición pone la pregunta en texto grande). Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera, very slow push-in. In the first 2 seconds he presses his fingertips against his ear, closes his eyes for a moment and slowly lowers his hand. Quiet afternoon room tone. No dialogue.

**8. HOOK 05 · 5 · No es tarde · 5.30 s · H05-b**

- Imagen: ugc, iphone shot. Plano cenital cerrado de una pila de sobres de carta de papel crema, todos cerrados y sin ningún texto ni sellos, sobre una mesa de madera clara con luz de ventana de primavera; una mano apoya un sobre más sobre la pila. Sólo la mano y los sobres. Vertical 9:16, cuadro completo. no ui. no blur.
- Veo: Static top-down camera. In the first 2 seconds a hand lays one more envelope on top of the stack, the pile shifts a little and settles. Soft paper sound. No dialogue.

**9. HOOK 06 · 6 · Nadie te lo explicó · 5.03 s · H06-a**

- Imagen: Render 3d: corte transversal del oído humano visto de lado, una onda roja brillante del pitido pulsa fuerte en el canal auditivo, fondo azul oscuro. no text.
- Veo: Slow push-in. In the first 2 seconds the red wave pulses strongly, then calms ring by ring and fades out completely, leaving the ear in soft calm blue. No dialogue.

**10. HOOK 07 · 7 · No es así · 4.50 s · H07-a**

- Imagen: ugc, iphone shot. Plano abierto de una cocina de noche, a oscuras salvo la luz de la heladera abierta que le ilumina la cara: un hombre argentino de unos 50 años apoyado en la mesada con la mano en el oído; una onda sonora roja sutil sale de su oído. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera, very slow push-in. In the first 2 seconds a faint red wave ripples out of his ear in slow rings while he presses his ear, the fridge light on his face. Quiet kitchen night and a faint high ringing. No dialogue.

**11. HOOK 08 · 8 · Bajale el volumen · 4.27 s · H08-a**

- Imagen: ugc, iphone shot. Close-up de la perilla de volumen lisa, sin números ni texto, de un amplificador de audio de metal cepillado, casi al máximo, luz indicadora cálida; una mano apoyada en ella. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no text. no ui. no blur.
- Veo: Static camera. In the first 2 seconds the hand turns the knob down smoothly, the indicator glow dims slightly and the hand lets go. Soft electronic hum fading. No dialogue.

**12. HOOK 09 · 9 · Más dependés del ruido · 5.43 s · H09-a**

- Imagen: ugc, iphone shot. Plano abierto de un dormitorio de noche, cama deshecha vacía; en la mesa de luz un parlante de ruido blanco redondo con una lucecita blanca encendida, única luz del cuarto además del azul tenue de la ventana. Nadie en cuadro. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera, very slow push-in. In the first 2 seconds the speaker's small light fades out and the room sinks into darkness except the faint blue of the window; the white noise stops. Faint high ringing tone appears. No dialogue.

**13. HOOK 09 · 9 · Más dependés del ruido · 5.43 s · H09-b**

- Imagen: ugc, iphone shot. Primer plano de una vela de cumpleaños sobre el borde de una torta lisa en una mesa de cocina de día, la llama recién apagada con un hilo de humo y la mecha todavía al rojo vivo. Sólo la vela en cuadro. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera. In the first 2 seconds the thread of smoke rises, then the wick glows brighter and the flame ignites again by itself back to full height. No dialogue.

**14. HOOK 10 · 10 · Sin audífonos ni pastillas · 5.91 s · H10-a**

- Imagen: ugc, iphone shot. Plano abierto del patio de una casa argentina a la tarde de primavera: un hombre argentino de unos 55 años leyendo un libro tranquilo en una reposera, sin audífonos ni auriculares, plantas en macetas y paredes encaladas atrás, luz suave. Vertical 9:16, cuadro completo. no text. no ui. no blur.
- Veo: Static camera, very slow push-in. In the first 2 seconds he turns a page, a light breeze moves the potted plants and he looks up and relaxes his shoulders. Gentle patio ambience. No dialogue.

**15. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C01**

- Imagen: Render 3d: una cápsula dorada brillante y perfecta, flotando sola y girando lento, con un reflejo de luz como si fuera milagrosa, fondo azul oscuro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text.
- Veo: Slow orbit. In the first 2 seconds the golden capsule splits open into two halves: it is completely empty inside, only a few specks of dust drift out and its glow dims. No dialogue.

**16. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C02**

- Imagen: Render 3d: un hilo fino de metal incandescente, blanco y tenso, que vibra suspendido en el aire como la cuerda de un instrumento; arriba, a punto de caer, una manta gruesa de lana gris, fondo azul oscuro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text.
- Veo: Static camera. In the first 2 seconds the heavy wool blanket drops over the glowing wire and covers it, but the wire keeps vibrating underneath: the fabric trembles and its light still shines through the weave. Muffled high-pitched hum. No dialogue.

**17. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C03**

- Imagen: Render 3d: corte del oído interno, la cóclea en espiral con una onda sonora roja fina adentro, cubierta por una nube densa de granos grises de estática, como arena suspendida, fondo azul oscuro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text.
- Veo: Slow push-in. In the first 2 seconds the grey static grains swirl and cover the red wave completely; then the static thins out and the red wave is still there, pulsing exactly the same. Soft white-noise hiss. No dialogue.

**18. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C04**

- Imagen: Render 3d: corte lateral del oído, el canal auditivo con el tímpano al fondo y, más adentro, la cóclea en espiral; anillos grandes de ondas sonoras doradas entrando desde afuera por el canal, fondo azul oscuro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text.
- Veo: Slow lateral travelling. In the first 2 seconds bigger and bigger golden sound rings rush in from outside through the canal and slam against the eardrum, which shakes hard, but the rings stop there and never reach the cochlea deeper inside. No dialogue.

**19. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C05**

- Imagen: Render 3d: un cerebro translúcido azul visto de perfil, con muchas luces cálidas pequeñas encendidas en sus redes, flotando sobre un fondo azul oscuro. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no text.
- Veo: Slow push-in. In the first 2 seconds the warm lights across the brain dim one by one, like a city going to sleep, until it rests in a soft dark blue. No dialogue.

**20. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C06**

- Imagen: Render 3d: primer plano de la cóclea con una onda sonora roja fina que sigue pulsando, fondo azul oscuro. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no text.
- Veo: Slow orbit around the cochlea. The thin red wave keeps pulsing at the same strength from the first second to the last; it never fades. No dialogue.

**21. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C07**

- Imagen: Render 3d: corte de un capilar del oído interno con glóbulos rojos avanzando lento por un tramo angosto y muy pocos pasando, fondo azul oscuro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text.
- Veo: Slow travelling along the narrow section. In the first 2 seconds the red cells slow down and bunch up at the narrowing, only a few squeezing through. No dialogue.

**22. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C08**

- Imagen: Render 3d: vista desde el canal auditivo hacia el oído interno, la cóclea en espiral al fondo de un túnel tenue, fondo azul oscuro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text.
- Veo: Slow forward travelling. In the first 2 seconds the camera glides through the ear canal and the spiral cochlea grows larger ahead. No dialogue.

**23. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C09**

- Imagen: Render 3d: corte de la boca vista de lado, gotas rosadas que caen bajo la lengua y se absorben en los vasos sanguíneos pequeños, fondo oscuro. Sin cara. no text.
- Veo: Slow push-in. In the first 2 seconds pink drops fall under the tongue, sink in and merge into the tiny blood vessels. No dialogue.

**24. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C10**

- Imagen: Render 3d: una hoja de ginkgo biloba en abanico y una ramita de melisa, translúcidas, con las nervaduras brillando en dorado, flotando sobre un fondo azul oscuro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text.
- Veo: Slow push-in. In the first 2 seconds the ginkgo leaf and the melissa sprig dissolve into tiny golden particles that flow down into a glowing blood vessel below and travel along it. No dialogue.

**25. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C11**

- Imagen: Render 3d: una superficie de terciopelo azul noche que ondula en olas anchas y lentas, como una respiración tranquila, con un brillo cálido suave sobre las crestas. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no text.
- Veo: Very gentle slow orbit. In the first 2 seconds the velvet waves slow down and grow smoother and wider, like breathing settling into deep sleep. No dialogue.

**26. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C12**

- Imagen: Render 3d: una cinta de onda sonora roja, de grandes picos, flotando sobre un fondo azul oscuro. no text.
- Veo: Slow push-in. In the first 2 seconds the big peaks of the red wave shrink step by step from the inside, the ribbon turning from red to soft calm blue; the wave never disappears, it just gets small. No dialogue.

**27. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C13**

- Imagen: Render 3d: corte de un capilar del oído interno con un tramo angosto y glóbulos rojos que pasan con dificultad, fondo azul oscuro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text.
- Veo: Slow travelling along the vessel. In the first 2 seconds the narrow section widens in three clear steps, a soft pulse of light at each step, and the red cells start flowing freely through it. No dialogue.

**28. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C14**

- Imagen: ugc, iphone shot. Close-up de un frasco de gotero Mentra, tal cual la imagen de referencia del producto adjunta, de pie sobre una mesa de madera clara, luz suave de día. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no ui. no blur.
- Veo: Static camera, slow push-in on the bottle. In the first 2 seconds daylight shifts softly across the glass. Veo should keep the label unchanged. No dialogue.

**29. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C15**

- Imagen: ugc, iphone shot. Close-up de una mano que apoya sobre un mostrador de madera un sobre abierto con billetes de pesos argentinos y lo desliza hacia la cámara. Sólo la mano, el sobre y los billetes, luz de día. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
- Veo: Static camera. In the first 2 seconds the hand slides the open envelope across the counter toward the lens and lifts away, the bills fanning slightly. No dialogue.

**30. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C16**

- Imagen: ugc, iphone shot. Close-up de tres frascos de gotero Mentra idénticos en fila sobre una mesada oscura de cocina, tal cual la imagen de referencia del producto adjunta, etiqueta hacia la cámara, luz suave de día. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no ui. no blur.
- Veo: Static camera, slow push-in. In the first 2 seconds light slowly sweeps across the three bottles from left to right. Veo should keep the bottle labels unchanged. No dialogue.

**31. CUERPO · CUERPO (el mismo en los 10 videos) · C01  · C17**

- Imagen: ugc, iphone shot. Close-up de una mano que sostiene en alto hacia la cámara un frasco de gotero Mentra, tal cual la imagen de referencia del producto adjunta, un ambiente luminoso desenfocado atrás. Sólo la mano y el frasco. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no ui. no blur.
- Veo: Static camera. In the first 2 seconds the hand gently turns the bottle so the label faces the lens. Veo should keep the label unchanged. No dialogue.

---

## 7. H50 FOUNDER (RENOVADA 1) — FOUNDER

**Diagnóstico medido:** 10 prompts de imagen (+10 de Veo) · imagen 29.3 palabras promedio (mín 18 – máx 37), Veo 17.9 · fuera de 25-35 palabras: 3 · Veo con más de 1 acción: 2 de 10 · con composición/encuadre: 0 · con «Vertical 9:16»: 0 · con «In the first N seconds»: 0 · con sonido (room tone/hum/silent): 0 · con «no ui. no blur.»/extras: 0 · con frasco/producto en la imagen: 0 (0 %)

**Veredicto: BUENA** — rehecha el 19-10 tras el rechazo (v3 tenía 75 palabras y todo lo prohibido): 29 palabras, estilo de la lista cerrada, una acción, sin composición.

Fecha: 19-10 (v6 arranques + cuerpo v3)

Archivo de origen: `Downloads/PRODUCCIÓN/H50 FOUNDER - RENOVADA 1/MENTRA-H50-H53-FOUNDER-ARRANQUES-v6.md  +  Downloads/PRODUCCIÓN/H53 FOUNDER - RENOVADA 2/MENTRA-H50-H53-FOUNDER-CUERPO-BROLL-v3.md`

Nota: H50-01 y H50-04 ya estaban generados (se quedan) y el documento no trae su prompt. Los CUERPO-01 a 06 sirven a H50 y a H53.

**1. H50-02 · 3D DORADO**

- Imagen: Render 3d cinematográfico: silueta de una cabeza humana de perfil en penumbra, del oído salen anillos de luz dorada que vibran, partículas doradas flotando, fondo negro. no text.
- Veo: Slow push-in. Golden rings keep pulsing out of the ear into the dark while the particles drift. No dialogue.

**2. H50-03 · SELFIE**

- Imagen: ugc, iphone selfie shot. Mujer argentina 50 años acostada en la cama de madrugada, la cara iluminada por el celular, ojeras, se señala el oído, cansada. Mira a cámara, boca cerrada. no text.
- Veo: Handheld selfie, slight shake. She points at her ear, shakes her head slowly and sighs, mouth closed, no talking. No dialogue.

**3. H50-05 · SELFIE**

- Imagen: ugc, iphone selfie shot. Hombre argentino 72 años canoso en el patio de su casa, sostiene el celular con el brazo estirado, niega con la cabeza, fastidiado. Mira a cámara, boca cerrada. Luz de día. no text.
- Veo: Handheld selfie, slight shake. He shakes his head slowly, raises his eyebrows in disbelief, mouth closed, no talking. No dialogue.

**4. H50-06 · 3D DORADO**

- Imagen: Render 3d cinematográfico: recorrido por dentro de la cóclea en espiral, en penumbra, ondas de luz dorada que rebotan en las paredes sin parar, partículas doradas. no text.
- Veo: Slow forward movement through the spiral. Golden waves keep bouncing off the walls ahead. No dialogue.

**5. CUERPO-01 · ACTING**

- Imagen: ugc, iphone shot. Mujer argentina 50 años acostada de costado con los ojos bien abiertos, la tele prendida frente a la cama la ilumina, insomne, no mira a cámara. Dormitorio de noche. no text.
- Veo: Static camera. She blinks, stays awake staring ahead while the TV light flickers on her face. No dialogue.

**6. CUERPO-02 · ACTING**

- Imagen: ugc, iphone shot. Hombre argentino 55 años sentado en la cocina con auriculares grandes puestos, igual frunce la cara, molesto, de perfil, no mira a cámara. Cocina de día. no text.
- Veo: Static camera. He presses the headphones tighter, frowns, then pulls them off in frustration. No dialogue.

**7. CUERPO-03 · 3D DIGITAL**

- Imagen: Render 3d: una onda de sonido roja, alta y filosa flotando en el espacio, fondo negro. no text.
- Veo: Slow push-in. The tall sharp red wave flattens into a low gentle blue wave. No dialogue.

**8. CUERPO-04 · ACTING**

- Imagen: ugc, iphone shot. Hombre argentino 60 años sentado en el borde de la cama, se frota la cara, cansado, sin poder dormir, de perfil, no mira a cámara. Dormitorio de noche, velador cálido. no text.
- Veo: Static camera. He lies down, pulls up the blanket, his face relaxes and he falls asleep. No dialogue.

**9. CUERPO-05 · 3D DIGITAL**

- Imagen: Render 3d: cabeza humana translúcida de perfil, ondas rojas fuertes que salen del oído, fondo oscuro. no text.
- Veo: Slow push-in. The red waves around the ear shrink to half their size and slow down. No dialogue.

**10. CUERPO-06 · ACTING**

- Imagen: ugc, iphone shot. Mujer argentina 62 años en la mesa de la cocina charlando con su marido, se ríe relajada, de perfil, no mira a cámara. Cocina de mañana. no text.
- Veo: Static camera. She listens to him, laughs and answers easily without asking him to repeat. No dialogue.

---

## 8. H53 FOUNDER (RENOVADA 2) — FOUNDER

**Diagnóstico medido:** 6 prompts de imagen (+6 de Veo) · imagen 28.0 palabras promedio (mín 22 – máx 33), Veo 18.5 · fuera de 25-35 palabras: 2 · Veo con más de 1 acción: 0 de 6 · con composición/encuadre: 0 · con «Vertical 9:16»: 0 · con «In the first N seconds»: 0 · con sonido (room tone/hum/silent): 0 · con «no ui. no blur.»/extras: 0 · con frasco/producto en la imagen: 0 (0 %)

**Veredicto: BUENA** — igual que H50 v6: corta, un estilo por clip, una acción, sin 9:16 ni sonido.

Fecha: 19-10 (v6 arranques)

Archivo de origen: `Downloads/PRODUCCIÓN/H50 FOUNDER - RENOVADA 1/MENTRA-H50-H53-FOUNDER-ARRANQUES-v6.md  (el cuerpo es el mismo que el de H50, ver arriba)`

Nota: el cuerpo de H53 es el mismo que el de H50 (CUERPO-01 a 06, ver la sección anterior).

**1. H53-01 · SELFIE**

- Imagen: ugc, iphone selfie shot. Mujer argentina 55 años sentada en el auto estacionado, apoya la cabeza en el respaldo, ojos cansados, decepcionada. Mira a cámara, boca cerrada. Luz de día. no text.
- Veo: Handheld selfie, slight shake. She leans her head back, closes her eyes for a second and looks back at the lens, mouth closed, no talking. No dialogue.

**2. H53-02 · ACTING**

- Imagen: ugc, iphone shot. Hombre argentino 60 años parado en el pasillo de una clínica con una carpeta bajo el brazo, se frota la sien, frustrado, de perfil, no mira a cámara. no text.
- Veo: Static camera. He stops in the hallway, rubs his temple and lets out a long breath. No dialogue.

**3. H53-03 · 3D DIGITAL**

- Imagen: Render 3d: cerebro humano de perfil en azul tenue, la zona auditiva al costado encendida en rojo intenso, fondo oscuro. no text.
- Veo: Slow push-in. The red auditory zone flickers brighter and brighter on the side of the brain. No dialogue.

**4. H53-04 · ACTING**

- Imagen: ugc, iphone shot. Hombre argentino 60 años dentro de una cabina de audiometría con auriculares puestos, concentrado, levanta la mano al oír un tono, de perfil, no mira a cámara. no text.
- Veo: Static camera. He listens carefully and raises his hand when he hears the tone. No dialogue.

**5. H53-05 · 3D DIGITAL**

- Imagen: Render 3d: el tímpano visto de cerca dentro del canal auditivo, una onda de sonido roja lo empuja y lo hace vibrar, fondo oscuro. no text.
- Veo: Slow push-in. A red sound wave hits the eardrum again and again, making it shake. No dialogue.

**6. H53-06 · 3D DORADO**

- Imagen: Render 3d cinematográfico: el nervio auditivo en penumbra, recorrido por chispas doradas que no se detienen, partículas doradas alrededor, fondo negro. no text.
- Veo: Slow push-in. Golden sparks race along the nerve one after another, never stopping. No dialogue.

---
