# R33 DOMINGO — PAQUETE DE PRODUCCIÓN

> Todo lo necesario para generar y editar las 10 piezas. Compañero de
> `mentra-r33-domingo-10.md` (guiones) y `mentra-r33-domingo-avatar-bloques.md` (bloques de avatar).
> **Los bloques de avatar y las voces en off NO están acá: están en el de bloques, listos para pegar.**
> Acá está lo otro: **b-roll a generar, b-roll que ya existe con su ruta, overlays, música y el
> orden de trabajo.**

---

# 1 · EL ORDEN

| Paso | Qué | Dónde |
|---|---|---|
| **1** | Generar **TODAS las opening frames**: la imagen de avatar de los talking-head + el mapa bloque→imagen de c4, c7, c8 y c9 | bloques §opening frames |
| **2** | Generar los **80 bloques de video**, cada uno **desde la imagen que su bloque declara** | bloques §bloques de video |
| **3** | **QA de acento por clip** — escuchar cada uno, descartar el que salga neutro | — |
| **4** | Generar el **b-roll que falta** (§3 de este doc) | §3 |
| **5** | Generar los **4 overlays de comentario** (imagen fija) | §4 |
| **6** | Editar: `build.py` → `subs.py` → `fx_pass.py` | §6 |

**TIPO DE TOMA — se declara en los seis prompts de imagen** (los otros cuatro son faceless o animado):

| Creativo | Toma | Por qué |
|---|---|---|
| **c1** · cuestionario | **SELFIE SHOT** | se graba sola en la cocina; el brazo estirado da el primer plano solo |
| **c3** · doctora | **TRIPOD SHOT** | una doctora no se graba selfie en su consultorio, y necesita las manos |
| **c5** · unboxing | **TRIPOD SHOT** | **necesita las DOS manos** para abrir la caja — con selfie es imposible |
| **c6** · docente | **SELFIE SHOT** | aviso rápido a una amiga |
| **c9** · discusión | **SELFIE SHOT** | de noche, en el borde de la cama |
| **c10** · yoga | **TRIPOD SHOT** | explica compuesta, con las manos libres |

> **Trípode y handheld se contradicen.** En c3, c5 y c10 los 22 bloques de video van con
> `static camera on tripod, no handheld` — no con `handheld with almost no drift`.
> Y ojo: **el selfie ya trae el encuadre cercano**; en trípode el primer plano hay que pedirlo aparte.

**Antes de generar, releer las tres del encuadre:** los talking-head van en **primer plano**
(`close-up framing, head and shoulders fill the frame`), cámara **a la altura de los ojos**, y
**cámara en mano casi quieta, sin push-in**. El movimiento está en el b-roll, no en la cara.

---

# 2 · B-ROLL QUE YA EXISTE — ruta exacta, no hay que buscar

> Verificado contra el banco el 2026-08-02. Todos **sin usar** salvo donde se aclara.
> Antes de montar: mirar la hoja de contactos de la carpeta (`_CONTACTOS/<carpeta>.jpg`).

| Creativo | Bloque | Clip | Ruta |
|---|---|---|---|
| **c1** | DOS | despertador 3:10 | `1_PROBLEMA/INSOMNIO_NOCHE/Clock_flips_from_3_10_to_202608020527.mp4` |
| **c1** | TRES | la casa en silencio | `1_PROBLEMA/PITIDO/Woman_tilts_head_mirror_reflection_202608020510.mp4` |
| **c1** | PRODUCTO | el gotero entre los activos | `4_PRODUCTO/PRODUCTO_FRASCO/Orbital_dolly_around_bottle_202608020458.mp4` |
| **c2** | SEMANA CUATRO | apaga la radio | `5_BIENESTAR/BIENESTAR_ALIVIO/Woman_turns_radio_knob_202608020605.mp4` |
| **c2** | SEMANA DOS | despertador 5:30 | `1_PROBLEMA/INSOMNIO_NOCHE/Dawn_light_strengthens_window_blind_202608020528.mp4` |
| **c2** | DÍA SESENTA | la mesa del domingo | `1_PROBLEMA/AISLAMIENTO_SOCIAL/Woman_leans_forward_smiles_202608020549.mp4` |
| **c2** | PRODUCTO | la gota dorada | `4_PRODUCTO/PRODUCTO_FRASCO/Drop_hits_surface_golden_threads_202608020500.mp4` |
| **c3** | EFECTO DOS | ventilador quieto | `1_PROBLEMA/INSOMNIO_NOCHE/Fan_drifts_toward_sleeping_woman_202608020613.mp4` |
| **c3** | EFECTO CUATRO | la mesa larga | `5_BIENESTAR/BIENESTAR_ALIVIO/Woman_laughing_gesturing_with_hand_202608020616.mp4` |
| **c3** | PRODUCTO | gotero en consultorio | `4_PRODUCTO/PRODUCTO_FRASCO/r20-gotero_escritorio.mp4` *(5×)* |
| **c4** | LA NOCHE | ventilador en dormitorio | `_EXCLUSIVOS/r32-/Fan_spinning_in_dark_bedroom_202608012042.mp4` |
| **c4** | EL SILENCIO | el pasillo a oscuras | `1_PROBLEMA/INSOMNIO_NOCHE/CCTV-Z5_pasillo-a-las-tres.mp4` |
| **c4** | SI LO USÁS | capilar del oído *(el plano fijo, como el «antes y después» de A06)* | `2_MECANISMO/OIDO_MICROCIRCULACION/Capillary_cross-section_red_bloo…_202608020520.mp4` |
| **c5** | EL UNBOXING | la caja abriéndose | `4_PRODUCTO/UNBOXING/Hands_lift_dropper_from_box_202608020633.mp4` |
| **c5** | LA TOMA | el gotero en la mesada | `4_PRODUCTO/PRODUCTO_FRASCO/Push-in_on_bottle_lamp_dims_202608020632.mp4` |
| **c6** | QUÉ ES | frasco en mano | `4_PRODUCTO/PRODUCTO_FRASCO/Gotero_apoyado_en_mesa_202607152324.mp4` *(6×)* |
| **c7** | LA PRIMERA | glóbulos que se frenan | `2_MECANISMO/MICROCIRCULACION_SANGRE/Red_cells_slow_down_vessel_202608020502.mp4` |
| **c7** | LOS ACTIVOS DOS | nervio auditivo | `2_MECANISMO/NEURONAS_NERVIO_VIAJAN/Neural_dendrites_growing_back_to…_202606152135.mp4` |
| **c7** | SEMANA TRES | cóclea en espiral | `2_MECANISMO/OIDO_MICROCIRCULACION/PTS-O2_espiral-coclea-t2.mp4` |
| **c7** | POR QUÉ | el punto rojo que suena | `1_PROBLEMA/PITIDO/Orbit_around_spiral_red_point_202608020521.mp4` |
| **c7** | EL DETALLE | la mesa larga | `5_BIENESTAR/BIENESTAR_ALIVIO/Woman_laughing_gesturing_with_hand_202608020616.mp4` *(2×)* |
| **c8** | ¿LO VES? | la mujer despierta en la cama *(b-roll real MUDO)* | `1_PROBLEMA/INSOMNIO_NOCHE/Bedside_clock_turning_3_00_202607181135.mp4` *(4×)* |
| **c9** | LA NOCHE | despertador de mesa de luz | `1_PROBLEMA/INSOMNIO_NOCHE/Bedside_clock_turning_3_00_202607181135.mp4` *(4×)* |
| **c10** | POR QUÉ SUBLINGUAL | hojas de ginkgo + frasco | `4_PRODUCTO/PRODUCTO_FRASCO/r20-gotero_hojas_ginkgo.mp4` *(5×)* |

**Cómo buscar más, sin abrir carpetas:**
```bash
python banco.py buscar despertador noche
python banco.py buscar gotero ginkgo
```
Devuelve rutas listas para el `job.json` y **pone primero lo que nunca se usó** (34 % del banco).

---

# 3 · B-ROLL A GENERAR — pares listos para pegar

> Reglas: movimiento de cámara nombrado siempre · micro-evento con remate · **ningún pie en cuadro** ·
> cierre en `no text. no ui.` · producto como `Gotero MentraLabs(imagen de referencia)`.

## 3.1 · BLOQUEANTE — la toma del gotero (tercer intento) · **c4 · «Toma del gotero»**

Los dos intentos anteriores salieron con la boca abierta y la lengua a la vista. **El motor tira al
gesto de propaganda aunque el prompt diga lo contrario**, así que esta vez va reforzado:

`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina de 50 años DE PIE en la cocina de su casa, sosteniendo el Gotero MentraLabs(imagen de referencia) a la altura del pecho, cabeza derecha MIRANDO A CÁMARA, boca cerrada, gesto cotidiano y relajado, luz natural de ventana. Plano cercano: cabeza, hombros y la mano con el frasco entran en cuadro. no text. no ui.`

`Veo 3.1:` `head upright and still, the dropper tip is INSIDE the mouth with the lips almost closed around it, jaw barely opens, tongue never visible, no drops falling or spilling, quick everyday gesture of two seconds, then closes the mouth and lowers the hand. Slow push-in. Silent b-roll, no dialogue. no text. no ui.`

> **Verificar por frame entre los 3 y los 5 segundos** — el frame de portada a 2,5 s se ve bien y
> engaña; ahí es donde fallaron los dos anteriores.

## 3.2 · c8 — 1 madre + 7 derivadas *(el mapa bloque→imagen está en el .md de bloques, §8)*
«Gotero principal» (contando con los dedos) es la madre; de ahí salen «Gotero con el Ginkgo»,
«…con la Hesperidina», «…con la B12», «…con la L-Teanina», «Gotero con los cuatro», «Los cuatro
entrando al frasco» y «Gotero y frasco de farmacia». **Todas sobre la misma mesada de mármol y con
la misma luz**, y **el que habla siempre en cuadro**. Ocho imágenes para nueve bloques: la OFERTA
repite «Gotero principal» y cierra el círculo.
Aparte van los dos inserts mudos, **«Oído por dentro»** y **«Mujer despierta en la cama»** — no
abren ningún bloque. Entran igual que en A10: anatomía y una persona real callada
bajo la voz de los personajes.
**Si alguien real habla o le contesta a un dibujo, está mal.** Mudos siempre.

## 3.3 · c9 — 2 madres + 4 derivadas + 1 ya creada *(el mapa está en el .md de bloques, §9)*
Dos madres: **«Mujer principal»** (ella, selfie en su cocina) y **«Riego personaje»** (el 3D al
frente, el riego de fondo). De «Riego personaje» salen **«Riego con el vaso angostado»**, **«…con
el vaso abierto»**, **«…con la pared rígida»** y **«Riego de noche»** — en todas cambia SOLO el
fondo, el personaje y su posición quedan igual.
**«Riego con MentraLabs»** (el personaje con el producto en la mano) **ya está creada**: no hay que
generarla, entra desde el bloque LOS CUATRO en adelante.

## 3.4 · Los que faltan y no están en ningún doc

**c1 · los calores de noche**
`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina de 48 años SENTADA en el borde de la cama en un dormitorio a oscuras, abanicándose con la mano y MIRANDO HACIA EL PISO (no a cámara), ventana abierta detrás con la cortina quieta, remera de dormir. Plano cerrado, de la cintura para arriba. no text. no ui.`
`Veo 3.1:` `She fans herself twice with her hand and pushes the sheet away from her legs. Handheld micro-movement. Silent b-roll, no dialogue. no text. no ui.`

**c1 · el consultorio donde le dijeron que era la edad**
`Nanobanana Pro:` `ugc, iphone shot. Consultorio médico vacío visto desde la silla del paciente, cámara a la altura de quien está sentado: escritorio con una computadora apagada, un recetario y una silla vacía del otro lado, luz fría de la tarde. Plano general, nadie en cuadro. no text. no ui.`
`Veo 3.1:` `Very slow push-in toward the empty chair across the desk. Silent b-roll, no dialogue. no text. no ui.`

**c2 · la almohada hundida**
`Nanobanana Pro:` `ugc, iphone shot. Almohada hundida y sábanas revueltas en un dormitorio con la persiana entrecerrada, luz gris de la mañana. Plano cerrado cenital sobre la almohada, nadie en cuadro. no text. no ui.`
`Veo 3.1:` `Slow drift to the right across the empty bed. Silent b-roll, no dialogue. no text. no ui.`

**c2 · el techo del dormitorio**
`Nanobanana Pro:` `ugc, iphone shot. Techo de un dormitorio a oscuras con la sombra de la ventana proyectada, visto desde la cama. Plano general contrapicado, cámara quieta, nadie en cuadro. no text. no ui.`
`Veo 3.1:` `Very slow push-in toward the ceiling shadow. Silent b-roll, no dialogue. no text. no ui.`

**c5 · las cuatro almohadas**
`Nanobanana Pro:` `ugc, iphone shot. Cuatro almohadas distintas APILADAS en el piso al lado de una cama: una cervical de espuma, una viscoelástica, una de plumas y una común, dormitorio de casa argentina. Plano medio en diagonal desde arriba, nadie en cuadro. no text. no ui.`
`Veo 3.1:` `A woman's hand enters frame and pushes the top pillow off the pile; it falls out of frame. Slow push-in. Silent b-roll, no dialogue. no text. no ui.`

**c7 · Pasillo de hospital · el pasillo de hospital de noche** *(abre EL ECO)*
`Nanobanana Pro:` `ugc, iphone shot. Pasillo de hospital de noche con luz fluorescente fría, camillas vacías contra la pared y una puerta doble al fondo. Plano general centrado en el pasillo, cámara a la altura del pecho, nadie en cuadro. no text. no ui.`
`Veo 3.1:` `Slow forward travelling down the empty corridor toward the double door. Silent b-roll, no dialogue. no text. no ui.`

**c7 · Enfermera saliendo de guardia ← Enfermera con el mate · la salida de guardia al amanecer** *(segundo plano del REMATE)*
`Nanobanana Pro:` `ugc, iphone shot. La MISMA mujer argentina de 48 años de la imagen de referencia —misma cara, mismo pelo, mismo ambo de enfermera—, de espaldas saliendo por la puerta de un hospital con un bolso al hombro, cielo celeste del amanecer al fondo. Encuadre de la cintura para arriba, sin mostrar los pies. no text. no ui.`
`Veo 3.1:` `She walks away from camera and slows down, tilting her head back toward the sky for a beat. Handheld micro-movement. Silent b-roll, no dialogue. no text. no ui.`

**c4 · Mujer de espaldas con la tele · la mujer de espaldas con la tele prendida** *(abre el HOOK y vuelve en EL ESPEJO)*
`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina de 50 años SENTADA en el borde de la cama y DE ESPALDAS a cámara (no se le ve la cara), en un dormitorio a oscuras, la luz azulada de un televisor encendido iluminándole la espalda. Plano cerrado, de la cintura para arriba. no text. no ui.`
`Veo 3.1:` `She lowers her head slightly and rubs the back of her neck once. Handheld micro-movement. Silent b-roll, no dialogue. no text. no ui.`

**c4 · Mano apagando la tele ← Enfermera con el mate · la mano apagando la tele**
`Nanobanana Pro:` `ugc, iphone shot. Mano de una mujer de 50 años sosteniendo un control remoto y apuntando a un televisor encendido, en un dormitorio a oscuras donde la luz azulada del televisor es la única fuente, la cama desarmada desenfocada al costado. Primer plano cerrado de la mano, sin cara en cuadro. no text. no ui.`
`Veo 3.1:` `The thumb presses the button and the television goes black; the room falls dark. Slow push-in. Silent b-roll, no dialogue. no text. no ui.`

**c4 · Caja con los frascos · la caja con los frascos** *(último plano, igual que el cierre de A06)*
`Nanobanana Pro:` `ugc, iphone shot. Caja de cartón abierta sobre una mesa con varios Gotero MentraLabs(imagen de referencia) PARADOS adentro, luz de depósito. Plano cerrado cenital en diagonal, nadie en cuadro. no text. no ui.`
`Veo 3.1:` `A hand enters and lifts one bottle out of the box. Slow tilt down over the remaining bottles. Silent b-roll, no dialogue. no text. no ui.`

**c7 · Calendario tachado · el calendario tachado** *(cruza por debajo del HOOK y del ECO; no abre bloque)*
`Nanobanana Pro:` `ugc, iphone shot. Calendario de pared de papel con los días del mes, colgado y de frente, y una mano de mujer entrando desde la derecha con un plumón rojo sobre la cuadrícula, cocina argentina desenfocada al fondo, luz de mañana. Plano macro cerrado sobre la cuadrícula, sin cara en cuadro. no text. no ui.`
`Veo 3.1:` `The hand draws a red cross over one day, then another, then another, fast. Macro push-in following the marker. Silent b-roll, no dialogue. no text. no ui.`

**c7 · Cartel de la semana uno · el cartel de la semana** *(abre SEMANA UNO; I4.b y I4.c salen de él)*
`Nanobanana Pro:` `3d render, minimal. Reloj de números tipo flip-clock APOYADO de frente sobre fondo negro, mostrando un único número grande en blanco, luz cálida lateral y reflejo suave en la base. Plano cerrado y centrado sobre el cartel, cámara fija, nadie en cuadro. texto solo en español, nunca traducir al inglés. no ui.`
`Veo 3.1:` `The flap turns over once and settles on the number. Static camera, no movement. Silent b-roll, no dialogue. no ui.`

**I4.b ← Cartel de la semana uno** `3d render, minimal. Reloj de números tipo flip-clock APOYADO de frente sobre fondo negro, mostrando un único número grande en blanco, el número dos, luz cálida lateral y reflejo suave en la base. Plano cerrado y centrado sobre el cartel, cámara fija, nadie en cuadro. texto solo en español, nunca traducir al inglés. no ui.` · **I4.c ← Cartel de la semana uno** `3d render, minimal. Reloj de números tipo flip-clock APOYADO de frente sobre fondo negro, mostrando un único número grande en blanco, el número tres, luz cálida lateral y reflejo suave en la base. Plano cerrado y centrado sobre el cartel, cámara fija, nadie en cuadro. texto solo en español, nunca traducir al inglés. no ui.`

**c7 · Naranja cortada · la naranja cortada** *(abre LOS ACTIVOS UNO; la Hesperidina como fruta, igual que la naranja amarga del original)*
`Nanobanana Pro:` `ugc, iphone shot. Naranja recién cortada al medio, APOYADA sobre una tabla de madera en la mesada de una cocina argentina, gotas de jugo sobre la tabla, luz natural de ventana. Plano macro cerrado y cenital, sin manos ni caras en cuadro. no text. no ui.`
`Veo 3.1:` `A hand presses down on the half orange and a drop of juice runs onto the board. Slow macro push-in. Silent b-roll, no dialogue. no text. no ui.`

**c7 · Enfermera con el mate · el mate antes de salir** *(abre el HOOK)*
`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina de 48 años con ambo de enfermera SENTADA en la mesa de su cocina de noche, cebándose un mate y MIRANDO EL MATE (no a cámara), bolso apoyado en la silla de al lado, luz cálida de la lámpara. Plano cerrado, de la cintura para arriba. no text. no ui.`
`Veo 3.1:` `She takes one sip and sets the mate down on the table. Handheld micro-movement. Silent b-roll, no dialogue. no text. no ui.`

**c7 · Enfermera durmiendo de día ← Enfermera con el mate · dormir de día** *(abre EL REMATE)*
`Nanobanana Pro:` `ugc, iphone shot. La MISMA mujer argentina de 48 años de la imagen de referencia —misma cara, mismo pelo—, dormida en su cama a media mañana, con la persiana baja y una franja de luz cruzando la sábana, sin el ambo puesto, dormitorio de casa argentina. no text. no ui.`
`Veo 3.1:` `The strip of light widens slowly across the sheet. Static camera. Silent b-roll, no dialogue. no text. no ui.`

**c8 · Oído por dentro · el oído por dentro** *(insert mudo, no abre bloque)*
`Nanobanana Pro:` `3d medical animation. Corte del oído interno translúcido, centrado sobre fondo negro, la zona de los capilares encendida en verde y glóbulos rojos avanzando lento por el vaso. Plano cerrado del corte, cámara fija. no text. no ui.`
`Veo 3.1:` `The green glow travels along the capillary from the entrance toward the cochlea. Slow orbit. Silent b-roll, no dialogue. no text. no ui.`

**c8 · Mujer despierta en la cama · la mujer despierta en la cama** *(insert real MUDO bajo la voz de los personajes)*
`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina de 55 años ACOSTADA de costado en la cama a la noche, despierta, los ojos abiertos MIRANDO EL TECHO (nunca a cámara), la lámpara del pasillo entrando por la puerta entreabierta. Plano cerrado desde el costado, de la cintura para arriba. no text. no ui.`
`Veo 3.1:` `She blinks once and turns her head slightly toward the door. She never speaks. Very slow push-in. Silent b-roll, no dialogue. no text. no ui.`

**c10 · la góndola de suplementos**
`Nanobanana Pro:` `ugc, iphone shot. Estante de farmacia visto de frente, con varias cajas y frascos de suplementos de distintas marcas PARADOS en fila, etiquetas genéricas sin texto legible, luz de local. Plano medio a la altura de los ojos, nadie en cuadro. no text. no ui.`
`Veo 3.1:` `Slow lateral dolly along the shelf; a hand enters at the end and takes one box out. Silent b-roll, no dialogue. no text. no ui.`

**c10 · la etiqueta en primer plano**
`Nanobanana Pro:` `ugc, iphone shot. Etiqueta del Gotero MentraLabs(imagen de referencia) sostenido por dos manos a la altura del pecho, con la lista de ingredientes visible, fondo de cocina desenfocado. Primer plano macro de la etiqueta, sin cara en cuadro. texto solo en español, nunca traducir al inglés. no ui.`
`Veo 3.1:` `The thumb slides down the ingredient list and stops. Slow macro push-in. Silent b-roll, no dialogue. no ui.`

**c10 y c8 · genérico vs Mentra en un solo plano**
`Nanobanana Pro:` `ugc, iphone shot. Dos frascos PARADOS uno al lado del otro sobre la mesada de una cocina: a la izquierda un frasco blanco de farmacia con etiqueta simple que dice «GINKGO», a la derecha el Gotero MentraLabs(imagen de referencia) en vidrio ámbar. Luz natural lateral. Plano cerrado a la altura de las etiquetas, nadie en cuadro. texto solo en español, nunca traducir al inglés. no ui.`
`Veo 3.1:` `Slow lateral dolly from the white generic bottle to the amber dropper, which ends centred in frame. Silent b-roll, no dialogue. no text. no ui.`

---

## c7 · RÉPLICA PLANO A PLANO DE A09

> **A09: 49 planos en 74,8 s** — media **1,53 s**, mediana **1,30 s**, y **28 de los 49**
> duran menos de 1,5 s. **39 cortes/min.** El ritmo ES el formato: con planos de 2,5 s la
> pieza se cae aunque el guión sea el mismo.
> **Un clip de 6-8 s del banco rinde 3-4 planos**, así que estos 46 planos no son 46 clips.

| Bloque | # | seg | Qué se ve | De dónde sale |
|---|---|---|---|---|
| HOOK · *«…el oído de una mujer que hace guardias de noche…»* | 1 | 0,0 | ella se ceba un mate en la cocina, de noche, con el ambo | ✅ A `Woman_sips_mate` t1 |
|  | 2 | 1,5 | cerrado de la mano cebando | ✅ A t2 |
|  | 3 | 2,9 | el gotero saliendo de la caja | BANCO/4_PRODUCTO/UNBOXING |
|  | 4 | 4,4 | la mano tacha un día en el calendario | **GENERAR · B** t1 |
|  | 5 | 5,8 | tacha el siguiente | **B** t2 |
|  | 6 | 7,2 | tacha el tercero | **B** t3 |
| EL ECO · *«…una mujer que duerme de día…»* | 7 | 8,7 | pasillo de hospital de noche, vacío | ✅ C `Travelling_down_empty_corridor` |
|  | 8 | 10,3 | ella durmiendo de día, persiana baja | ✅ K `Strip_of_light_widens_…707` t1 |
|  | 9 | 12,2 | el oído por dentro, la zona del capilar encendida | BANCO/2_MECANISMO/OIDO_MICROCIRCULACION |
| LAS PRIMERAS · *«…las primeras quince gotas…»* | 10 | 14,3 | la toma del gotero bajo la lengua | ✅ BANCO/4_PRODUCTO/PRODUCTO_FRASCO/**`Gotero_bajo_la_lengua_toma_correcta_r33.mp4`** |
|  | 11 | 16,1 | capilar del oído en corte | BANCO/2_MECANISMO/MICROCIRCULACION_SANGRE |
| EL RIEGO · *«…recibe algo que le venía faltando»* | 12 | 18,2 | glóbulos avanzando lento | BANCO/2_MECANISMO/MICROCIRCULACION_SANGRE |
|  | 13 | 19,6 | el vaso estrecho, el flujo trabado | BANCO/2_MECANISMO/MICROCIRCULACION_SANGRE |
|  | 14 | 21,0 | el flujo que retoma | BANCO/2_MECANISMO/MICROCIRCULACION_SANGRE |
| LOS ACTIVOS UNO · *«El Ginkgo y la Hesperidina…»* | 15 | 22,3 | hoja de ginkgo sobre madera + rótulo «GINKGO» | ✅ D `Leaves_drifting_slowly_turning` |
|  | 16 | 24,0 | naranja cortada + rótulo «HESPERIDINA» | ✅ E `Slow_macro_push-in_silent` |
|  | 17 | 25,7 | el vaso que se abre | BANCO/2_MECANISMO/MICROCIRCULACION_SANGRE |
| LA CABEZA · *«…la cabeza más liviana desde el primer día»* | 18 | 27,7 | ella apoya la nuca en el respaldo y respira | **GENERAR · O** t1 |
|  | 19 | 29,1 | cerrado de su cara relajada | **O** t2 |
| SEMANA UNO · *«Después de una semana…»* | 20 | 31,0 | cartel del día, queda en **7** | ✅ F `Card_showing_number_7` |
|  | 21 | 32,3 | apoya la cabeza en la almohada | **GENERAR · P** t1 |
|  | 22 | 34,0 | ella en la cama, se da vuelta y sigue durmiendo | ✅ G `Strip_of_light_widens_…706` t1 |
|  | 23 | 35,8 | el despertador que no la despierta | BANCO/1_PROBLEMA/INSOMNIO_NOCHE |
| POR QUÉ · *«…les está llegando más sangre…»* | 24 | 38,1 | la sangre que vuelve a fluir | BANCO/2_MECANISMO/MICROCIRCULACION_SANGRE |
|  | 25 | 39,6 | el nervio auditivo, la señal que sube | BANCO/2_MECANISMO/NEURONAS_NERVIO_VIAJAN |
|  | 26 | 41,1 | la cóclea en espiral | BANCO/2_MECANISMO/OIDO_MICROCIRCULACION |
|  | 27 | 42,6 | la señal viajando por el nervio | BANCO/2_MECANISMO/NEURONAS_NERVIO_VIAJAN |
|  | 28 | 44,0 | el cerebro recibiendo la señal limpia | BANCO/2_MECANISMO/CEREBRO |
| SEMANA DOS · *«A las dos semanas…»* | 29 | 45,6 | cartel del día, queda en **14** | ✅ F `Card_showing_number_14` |
|  | 30 | 46,9 | ella saliendo de la guardia al amanecer, de espaldas | ✅ H `Woman_walks_away_tilts_head` t1 |
|  | 31 | 48,8 | se aleja y ladea la cabeza hacia el cielo | ✅ H t2 |
|  | 32 | 50,5 | ella durmiendo de día, persiana baja | ✅ K t2 |
| LOS ACTIVOS DOS · *«La Vitamina B12… la L-Teanina…»* | 33 | 52,7 | frutos rojos y carne magra + rótulo «VITAMINA B12» | **GENERAR · I** |
|  | 34 | 54,4 | el nervio recuperando la vaina | BANCO/2_MECANISMO/NEURONAS_NERVIO_VIAJAN |
|  | 35 | 56,1 | hojas de té verde + rótulo «L-TEANINA» | **GENERAR · J** |
|  | 36 | 57,8 | las neuronas conectando | BANCO/2_MECANISMO/NEURONAS_NERVIO_VIAJAN |
| SEMANA TRES · *«…el silencio de la casa dejó de molestarle»* | 37 | 60,0 | cartel del día, queda en **21** | ✅ F `Card_showing_number_21` |
|  | 38 | 61,3 | ella en la ventana del living, de mañana, con una taza | **GENERAR · Q** t1 |
|  | 39 | 63,2 | cerrado de ella, tranquila, la casa en silencio | **Q** t2 |
| EL DETALLE · *«…una mesa larga sin perderse la mitad…»* | 40 | 66,0 | ella en una mesa larga, escuchando al que habla | **GENERAR · R** t1 |
|  | 41 | 67,7 | se ríe con lo que dicen y contesta | **R** t2 |
|  | 42 | 69,4 | la mano pasa de largo la radio de la mesita | **GENERAR · S** t1 |
|  | 43 | 71,0 | apaga el velador, el cuadro queda a oscuras | **S** t2 |
| EL REMATE · *«…descansa mejor… con más ganas de todo»* | 44 | 72,5 | ella durmiendo de corrido | ✅ G t2 |
|  | 45 | 74,2 | se despierta con luz de día y se estira | **GENERAR · T** t1 |
|  | 46 | 76,0 | cerrado de su cara descansada | **T** t2 |
|  | 47 | 77,5 | sale de casa con el bolso al hombro | ✅ H t3 |
| OFERTA · *«Probalo sesenta días sin riesgo»* | 48 | 78,4 | el gotero en la mano, girándolo | BANCO/4_PRODUCTO/PRODUCTO_FRASCO |
|  | 49 | 79,4 | las gotas bajo la lengua | BANCO/4_PRODUCTO/PRODUCTO_FRASCO |
| CIERRE · *«…el link está acá abajo»* | 50 | 80,6 | **la tienda real, en scroll**: frasco → título y estrellas → los tres packs | ✅ `ad7/cierre-tienda-scroll.mp4` (3,1 s) |

**51 planos · 83,1 s · 1,63 s de media · 37 cortes/min** — contra los **1,53 s y 39 cortes/min** de A09.
Del banco: **19** (todos de mecanismo y producto, sin personas: nadie más que ella aparece en la pieza).
Propios ya generados: **11 clips → 18 planos.** **A generar: 9 clips → 17 planos.**

> **El VO se acortó a 83,1 s** (era 84,0): se le quitó *«los sesenta días»* de la oferta, que
> contradecía la garantía de **30 días** que declara la tienda. Ahora dice **«Probalo sin riesgo»**,
> que es cierto con cualquiera de las dos. Audio corregido: **`ad7/vo-sofia-fix.mp3`** — es el que
> hay que usar, no el original.

> **El VO real dura 83,7 s, no los 64 s que estimé** al escribir la réplica: por eso la tabla pasó de
> 46 a 53 planos. Estirar los 46 a 84 s daba planos de 1,83 s y el ritmo se caía a 33 cortes/min.


### Los clips que faltan — fieles a la réplica

> **Ninguno se reemplaza con banco.** Los 19 del banco son mecanismo y producto (sangre, cóclea,
> nervio, cerebro, frasco): ahí no hay personas. **En toda la pieza no aparece nadie más que ella**,
> así que cada plano con persona sale de la madre **«Enfermera con el mate»** o no va.

**O · la cabeza más liviana** *(planos 18-19)*
`Nanobanana Pro:` `Sobre «Enfermera con el mate»: la misma mujer SENTADA en la misma silla de su cocina, con la espalda apoyada en el respaldo y la nuca echada hacia atrás, los ojos cerrados y la cara relajada, el mate apoyado en la mesa. MIRANDO hacia ningún lado, ojos cerrados, no a cámara. Plano cerrado, de la cintura para arriba. Mismo encuadre, misma cocina, misma lámpara, misma luz cálida. no text. no ui.`
`Veo 3.1:` `She breathes in once, slowly, and her shoulders drop. Slow push-in, handheld micro-movement. Silent b-roll, no dialogue. no text. no ui.`

**P · apoyar la cabeza en la almohada** *(plano 21)*
`Nanobanana Pro:` `Sobre «Enfermera con el mate»: la misma mujer, sin el ambo, con remera gris de dormir, ACOSTADA de costado en su cama con la cabeza recién apoyada en la almohada blanca y los ojos cerrados. MIRANDO hacia ningún lado, ojos cerrados, no a cámara. Dormitorio de noche, persiana baja, una franja fina de luz de la calle. Plano cercano: la cabeza y el hombro llenan el cuadro. Misma cara, mismo pelo, misma luz cálida y suave. no text. no ui.`
`Veo 3.1:` `Her face settles into the pillow and stays still. Very slow push-in, handheld micro-movement. Silent b-roll, no dialogue. no text. no ui.`

**Q · la casa en silencio, de mañana** *(planos 38-39)*
`Nanobanana Pro:` `Sobre «Enfermera con el mate»: la misma mujer, con ropa de entrecasa, PARADA junto a la ventana de su living con una taza en la mano, MIRANDO hacia afuera por la ventana, no a cámara. Luz de mañana entrando de costado, la casa ordenada y en silencio detrás. Plano cerrado, de la cintura para arriba. Misma cara, mismo pelo. no text. no ui.`
`Veo 3.1:` `She takes a sip and lowers the cup, still looking out. Slow lateral drift, handheld micro-movement. Silent b-roll, no dialogue. no text. no ui.`

**R · la mesa larga** *(planos 40-41)*
`Nanobanana Pro:` `Sobre «Enfermera con el mate»: la misma mujer SENTADA en el medio de una mesa larga de almuerzo familiar, con cuatro personas más alrededor, MIRANDO a la persona que habla a su izquierda, no a cámara, inclinada apenas hacia ella y riéndose. Comedor de día, luz natural de ventana. Plano cerrado, de la cintura para arriba, ella centrada. Misma cara, mismo pelo. no text. no ui.`
`Veo 3.1:` `She laughs at what the other person says, answers with a small nod, then turns to the other side. Handheld micro-movement. Silent b-roll, no dialogue. no text. no ui.`

**S · la radio que no se prende** *(planos 42-43)*
`Nanobanana Pro:` `ugc, iphone shot. Mesita de luz de un dormitorio de noche, con un velador encendido, una radio despertador vieja apagada y un vaso de agua. Una mano de mujer entrando desde la derecha, APOYADA sobre la perilla del velador, sin tocar la radio. Plano macro cerrado sobre la mesita, sin cara en cuadro. no text. no ui.`
`Veo 3.1:` `The hand passes over the radio without touching it and turns the lamp off; the frame goes dark and holds. Static camera, slight handheld drift. Silent b-roll, no dialogue. no text. no ui.`

**T · despertarse descansada** *(planos 45-46)*
`Nanobanana Pro:` `Sobre «Enfermera con el mate»: la misma mujer, con remera gris de dormir, ACOSTADA boca arriba en su cama, recién despierta, estirando los brazos hacia arriba, con los ojos entreabiertos y MIRANDO al techo, no a cámara. Dormitorio con luz de día entrando por la persiana entreabierta. Plano cerrado, de la cintura para arriba, visto desde arriba de la cama. Misma cara, mismo pelo. no text. no ui.`
`Veo 3.1:` `She finishes the stretch, lowers her arms and smiles faintly. Slow push-in, handheld micro-movement. Silent b-roll, no dialogue. no text. no ui.`

### Los clips a generar


**A · ella con el mate** — ✅ **YA GENERADO:** `ad7/Woman_sips_mate_sets_down_202608030655.mp4`

**B · el calendario tachado**
`Nanobanana Pro:` `ugc, iphone shot. Calendario de pared de papel COLGADO de frente, con los días del mes, y una mano de mujer entrando desde la derecha con un plumón rojo. Plano macro cerrado sobre la cuadrícula, sin cara en cuadro. no text. no ui.`
`Veo 3.1:` `The hand draws a red cross over one day, pauses, crosses the next, pauses, crosses a third. Three clean marks with a beat between them. Macro push-in. Silent b-roll, no dialogue. no text. no ui.`

**C · el pasillo de hospital** — ✅ **YA GENERADO:** `ad7/Travelling_down_empty_corridor_202608030656.mp4`

**D · hojas de ginkgo** — ✅ **YA GENERADO:** `ad7/Leaves_drifting_slowly_turning_202608030812.mp4` · vino sin rótulo, como corresponde (el rótulo va en la edición)

**E · la naranja cortada** — ✅ **YA GENERADO:** `ad7/Slow_macro_push-in_silent_202608030700.mp4` ⚠ **vino SIN el rótulo** — se le pone en la edición, ver la nota de abajo

**F · el cartel del día — los tres** — ✅ **YA GENERADOS**, y **verificados por el último frame**:
`Card_showing_number_7_202608030814` · `…_14_202608030812` · `…_21_202608030813`.

> **Quedan en 7, 14 y 21** — el truco de arrancar la imagen en el número ANTERIOR (6, 13 y 20) y
> dejar que el flip lo pase al que va **funcionó en los tres**. Si la imagen hubiera arrancado ya
> en el número final, el flip lo pasaba al siguiente. Se verifica con el **último** frame, no con
> uno del medio: a mitad del clip la hoja está en pleno giro y no se lee.
>
> *Nota:* en A09 los números **no coinciden** con lo que dice la voz (muestra 4, 13 y 18 para «una
> semana», «dos semanas» y «tres semanas») — el calendario ahí es solo sensación de tiempo pasando.
> Acá los hacemos coincidir: no cuesta nada y el cartel confirma lo que se está escuchando.

**G · ella se da vuelta y sigue durmiendo** — ✅ **YA GENERADO:** `ad7/Strip_of_light_widens_202608030706.mp4`

**H · la salida de guardia** — ✅ **YA GENERADO:** `ad7/Woman_walks_away_tilts_head_202608030756.mp4` · rinde 3 planos (30, 31 y 47)

**I · frutos rojos y carne magra**
`Nanobanana Pro:` `ugc, iphone shot. Frutos rojos y un trozo de carne magra APOYADOS sobre una tabla de madera, luz natural de ventana, fondo de cocina desenfocado. Plano macro cerrado y cenital, nadie en cuadro. **Dejar la mitad inferior del cuadro despejada** para el rótulo que se agrega en la edición. no text. no ui.`
`Veo 3.1:` `A slow lateral drift across the board. Silent b-roll, no dialogue. no text. no ui.`

**J · hojas de té verde**
`Nanobanana Pro:` `ugc, iphone shot. Hojas de té verde sueltas APOYADAS sobre una tabla de madera junto a una taza humeante, luz cálida de fin de tarde, fondo de cocina desenfocado. Plano macro cerrado y cenital, nadie en cuadro. **Dejar la mitad inferior del cuadro despejada** para el rótulo que se agrega en la edición. no text. no ui.`
`Veo 3.1:` `The steam rises slowly across the frame. Silent b-roll, no dialogue. no text. no ui.`

**K · dormir de día** — ✅ **YA GENERADO:** `ad7/Strip_of_light_widens_202608030707.mp4`

### El rótulo del activo — ficha completa (va en la EDICIÓN, no en el prompt)

**Medido sobre A09** (el original es 360×640, así que todo se da en % del cuadro y convertido a
1080×1920, que es nuestro formato):

| | Valor | Cómo se obtuvo |
|---|---|---|
| **Fuente** | **Poppins Light** en MAYÚSCULAS | *criterio*: el matcher no concluye (IoU 0,43 sobre una fuente borrosa de 360 px) pero los trazos son visiblemente finos y geométricos. Poppins es la fuente de la casa y tenemos el peso Light |
| **Tamaño** | **108 px** de altura de mayúscula (5,6 % del alto del cuadro) | medido |
| **Tracking** | **muy amplio**: las 8 letras de «MAGNESIO» ocupan el **82 % del ancho** → ≈ 14 % del cuerpo entre letras | medido |
| **Posición** | **centrado horizontalmente**, línea base a **y ≈ 1420** (74 % desde arriba) | medido |
| **Color** | **blanco** `#FFFFFF` | medido (RGB 237-246 con el tinte del fondo) |
| **Caja de fondo** | **NINGUNA** — texto directo sobre la imagen, sin caja ni padding | medido: 8 % de píxeles claros alrededor |
| **Legibilidad** | **sombra suave** en vez de caja | *criterio nuestro*: el original se apoya en que el fondo es oscuro; con un fondo claro se pierde. Va la sombra «suave» de `subs.py` (una capa, bord16 blur40 alpha00) |
| **Bajada** | misma fuente, **≈ 60 px** (55 % del rótulo), sentence-case, a **y ≈ 1500** | medido |
| **Animación** | **ninguna**, estático de punta a punta | regla de la casa |

**Los cuatro rótulos:**

| Clip | Rótulo | Bajada |
|---|---|---|
| D · hojas de ginkgo | **GINKGO** | Abre el riego del oído |
| E · naranja cortada | **HESPERIDINA** | Cuida la pared de los vasos |
| I · frutos rojos | **VITAMINA B12** | Sostiene el nervio del oído |
| J · hojas de té | **L-TEANINA** | Baja la alerta de la noche |

> **Safe zone:** y 1420 y 1500 quedan dentro del rango permitido de IG (230-1460) para el rótulo,
> **pero la bajada a 1500 se pasa**. Se sube el par: rótulo a **y 1330** y bajada a **y 1410**,
> manteniendo la separación relativa del original. En estos clips no hay caras, así que no hay
> conflicto por ese lado.

> **Ojo, no confundir con el subtítulo.** El rótulo es texto blanco sin caja a media altura; el
> subtítulo sigue siendo el nuestro de siempre —Poppins Bold, sombra nube, `mv 470`—. En el
> original conviven los dos, y en pantalla se distinguen por peso y por altura.

### El cierre de tienda — ✅ **RESUELTO CON LA TIENDA REAL** (2026-08-03)

**No se genera nada: el cierre es la landing viva, grabada.** Leandro pasó una captura de pantalla
del scroll (`DOM2 MENTRA/1785762610826/screen_1785762610827.mp4`, 446×820) y de ahí sale el clip:

> **`ad7/cierre-tienda-scroll.mp4`** — 3,1 s · 1080×1920 · también en el banco como
> `_EXCLUSIVOS/r33-cierre-tienda-scroll.mp4`
> Recorte **0,10 → 3,20 s** del original, escalado 2,42x con lanczos. **El texto se lee nítido**
> pese al reescalado. Recorre exactamente lo mismo que A09: el frasco arriba → título, estrellas
> y bullets → los tres packs con precio → el botón de compra.

**Reemplaza a los planos 50, 51 y 52** (que estaban pensados como tres capturas fijas): va como
**un solo plano de 3,1 s**, igual que A09, que en su cierre baja el ritmo y se queda en la ficha.
La tabla de planos queda entonces en **51 planos**.

**Por qué la real y no un mockup:** Veo y Nanobanana **deforman las letras** —el mismo motivo por el
que todos los rótulos se pasaron a la edición— y un mockup obliga a reescribir textos que en el
sitio ya están aprobados. Además el cierre gana algo que un mockup nunca tiene: **es verificable**,
el que entra al link ve esa misma pantalla. **Regla nueva: si la landing existe, se captura, no se
prompted.**

<details>
<summary>Plan B — los prompts de mockup, solo si la tienda no se puede capturar</summary>

### (plan B) La ficha como mockup — **UNA ficha que scrollea, no tres capturas**

**Corregido el 2026-08-03 mirando A09 frame a frame** (72,7 → 74,6 s, frames de referencia en
`_ref-ficha-tienda/`). No son tres pantallas distintas: es **una sola ficha de producto que baja
en scroll continuo** durante ~2 s. El recorrido es siempre el mismo:

| | A qué altura de la página | Qué entra en cuadro |
|---|---|---|
| **L** | arriba | el frasco sobre fondo claro + los logos de prensa · asoma el carrusel de miniaturas |
| **M** | medio | miniaturas · **★ 4,8 · N reseñas** · el título · los primeros bullets |
| **N** | abajo | el resto de los bullets · **los packs con precio, el badge «Más elegido» y ENVÍO GRATIS** |

**Por eso las tres se generan ANCLADAS entre sí** —misma tipografía, mismo fondo, mismos colores,
mismo ancho de columna—: si salen como tres diseños distintos, el scroll se lee como tres sitios
distintos y se cae el efecto. **L es la madre; M y N son derivadas.**

> **La excepción del `no ui.`:** acá el grafismo **ES** una interfaz, así que estos tres prompts son
> los únicos del doc que **no** llevan `no ui.` [[image-prompt-no-ui]].

> **Precios: en pantalla SÍ, en el VO NO.** Es lo que hace el original. La línea hablada sigue
> siendo *«el link está acá abajo»*.

> ⚠ **FALTA UN DATO DE MARCA: la cantidad de reseñas y la calificación.** A09 pone «4,8 · 1.322
> reseñas», pero `/marcas` no trae ese número para Mentra y **no se inventa**. Los prompts lo dejan
> como `<CALIF>` y `<N>` — hay que pedírselo al cliente antes de generar. Si no aparece, la ficha
> va **sin la línea de reseñas** (el resto funciona igual).

**L · la ficha, arriba** *(madre)*
`Nanobanana Pro:` `Captura de pantalla de la ficha de producto de una tienda online argentina, vista en celular. Fondo blanco. Arriba, la foto de un frasco gotero de vidrio ámbar con etiqueta color crema que dice «MENTRA LABS · SUPLEMENTO ALIMENTARIO LÍQUIDO · BIENESTAR CLARIDAD ENERGÍA · 60 ml», centrado sobre fondo gris muy claro y ocupando el tercio superior. En la esquina superior derecha, dos logos de prensa chicos en negro. Debajo, un carrusel horizontal de cinco miniaturas cuadradas con borde gris y flechas ‹ › a los costados. Abajo asoman cinco estrellas naranjas y el texto gris «<CALIF> · <N> reseñas». Tipografía sans serif limpia, mucho espacio en blanco, sin sombras. Encuadre vertical 9:16, plano frontal de pantalla, nadie en cuadro. texto solo en español, nunca traducir al inglés.`

**M · el título y los beneficios** *(derivada ← L)*
`Nanobanana Pro:` `Sobre «L · la ficha, arriba»: la MISMA ficha, scrolleada hacia abajo. Ahora arriba se ven el carrusel de miniaturas y las cinco estrellas naranjas con «<CALIF> · <N> reseñas», debajo el título en negro grande en tres líneas «Mentra Labs™ – Ayuda a reducir el pitido en el oído, desde el riego del oído interno», y debajo una lista de beneficios, cada uno con un tilde rojo circular a la izquierda y el texto en gris con algunas palabras en negro y negrita: «Ginkgo Biloba 120 mg. Abre la microcirculación del oído interno.» · «L-Teanina 200 mg. Calma el sistema nervioso y baja el cortisol de la noche.» · «Hesperidina 80 mg. Fortalece los capilares del oído.» · «Vitamina B12 1000 mcg. Regenera la mielina del nervio auditivo.» Mismo fondo blanco, misma tipografía, mismo ancho de columna, mismos colores. Encuadre vertical 9:16, plano frontal de pantalla, nadie en cuadro. texto solo en español, nunca traducir al inglés.`

**N · los packs** *(derivada ← L)*
`Nanobanana Pro:` `Sobre «L · la ficha, arriba»: la MISMA ficha, scrolleada hasta el final. Arriba quedan los últimos dos beneficios con tilde rojo —«Sublingual: pasa directo al torrente sin pasar por el estómago» y «Industria argentina. Sin azúcar, sin gluten, sin cafeína. Apto vegano»— y debajo tres cajas de compra apiladas con borde gris y un círculo de selección a la izquierda. Primera caja: «1 Frasco», etiqueta chica «60 ml», subtexto gris «Para 30 días», y a la derecha «$51.990». Segunda caja: «2 Frascos», «120 ml», «Para 60 días», «$63.990». Tercera caja, seleccionada y con borde negro más grueso y una etiqueta roja «Más elegido» en su esquina superior derecha: «Pack 3x2», etiqueta roja «180 ml», subtexto gris «Para 90 días + ENVÍO GRATIS», a la derecha «$75.990» y debajo tachado y en gris «$155.970», más una etiqueta roja «51% OFF». Al pie, una línea gris chica: «Garantía de 60 días. Si no funciona, te devolvemos cada peso.» Mismo fondo blanco, misma tipografía, mismo ancho de columna, mismos colores. Encuadre vertical 9:16, plano frontal de pantalla, nadie en cuadro. texto solo en español, nunca traducir al inglés.`

**Cómo se montan** — no son inserts fijos: van con **scroll**, que es lo que hace el original.
Cada una entra ~1,5 s con un **pan vertical lento de arriba hacia abajo** (la imagen escalada a
1,15x para tener recorrido), encadenadas sin corte duro entre M y N para que se lea como una sola
página bajando. El subtítulo del VO va por encima, como en A09.

</details>

### ⚠ LO QUE LA TIENDA REAL DESMINTIÓ — verificar con el cliente antes de generar

Al leer la landing aparecieron **tres diferencias con la ficha `/marcas`**. No las resuelvo yo: son
dato de cliente.

| | `/marcas` (nuestra ficha) | La landing, hoy |
|---|---|---|
| **Garantía** | 60 días | **30 días** — *«Si no notás resultados… devolvemos cada peso. 100% libre de riesgo.»* |
| **Activos** | 7 (Ginkgo · L-Teanina · **Hesperidina** · Fosfatidilserina · **Zinc** · B12 · B9) | **9**: L-Teanina · **Alpha-GPC** · **Bacopa** · **L-Tirosina** · Ginkgo · Fosfatidilserina · **B6** · B9 · B12 |
| **Pack destacado** | el 3x2 | **MÁS ELEGIDO = 2 Frascos**; el 3x2 es **MAYOR AHORRO** |

**Lo urgente es la garantía:** el VO del c7 **ya está grabado** diciendo *«Probalo sesenta días sin
riesgo»*. Si son 30, es un claim falso y hay que regenerar ese tramo.

**Y los activos:** el c7 nombra **Hesperidina**, que la landing no lista; el c8 es el elenco 3D de
cuatro activos. Si la fórmula cambió, los guiones nombran algo que el frasco ya no trae.

**Datos buenos confirmados de la landing** (para cualquier pieza que los use):
**+300 reseñas** en la barra superior y **(47)** en la ficha · prensa: **Infobae · TN · C5N** ·
1 Frasco **$51.990** (13% OFF, antes $59.990) · 2 Frascos **$63.990** (38% OFF, antes $103.980) ·
PROMO 3X2 **$75.990** (51% OFF, antes $155.970) · los tres con **envío gratis** y **3 cuotas sin
interés** · *«Quedan solo 12 unidades al precio actual»* · **Certificados por Mercado Pago ·
Vendedores Premium** · título real: **«Volvé a sentirte vos — El gotero sublingual que regula tu
organismo»**.

---

# 4 · LOS CUATRO OVERLAYS DE COMENTARIO

> Imagen fija que se pega en edición sobre el primer plano, **0 a 4 segundos**. Estático, arriba del
> centro, **dentro del safe zone de IG (nunca sobre y 230)**, sin tapar la cara.
> **El mismo molde, cambiando solo el texto y el nombre de usuario.**

`Nanobanana Pro:` `Captura de pantalla de un comentario de Instagram sobre fondo blanco, con foto de perfil circular de una mujer de unos 60 años, nombre de usuario en gris «<USUARIO>», la marca de tiempo «<TIEMPO>», el texto del comentario en negro y el botón «Responder» debajo. El texto del comentario dice: «<TEXTO>». Estilo limpio, sin bordes. texto solo en español, nunca traducir al inglés. no ui.`

| Creativo | Usuario | Tiempo | Texto |
|---|---|---|---|
| **c1** | `graciela.m.58` | 3 h | «¿el zumbido es por la menopausia?» |
| **c2** | `norma_kk61` | 1 h | «¿en cuánto tiempo se nota?» |
| **c3** | `susana.perez.57` | 5 h | «¿da sueño o el cuerpo se acostumbra?» |
| **c5** | `mirta.g59` | 2 h | «¿todavía hay stock?» |

---

# 5 · MÚSICA — ruta por creativo

Todas en `EdicionClaude/MUSIC/`. El bed va a **−37 LUFS** (`music_lufs: -37` en el job.json).

| # | Track | Por qué |
|---|---|---|
| 1 | `Background Inspiration Music.WAV` | el bed neutro, no compite con las cuatro preguntas |
| 2 | `Corporate VP, sense of speed, cheerfulness.WAV` | empuja la cronología sin dramatizar |
| 3 | `Summit Regrace.WAV` | autoridad, el de los pizarrones |
| 4 | `SweetMoments.WAV` | la ironía de la prohibición necesita calidez |
| 5 | `Ran Raiten - Homeward.mp3` | unboxing, íntimo |
| 6 | `Inspiring Upbeat Positive Corporate.WAV` | urgencia sin sonar a rebaja |
| 7 | `Sci-fi ambient with a desolate and lonely.WAV` | la simulación clínica |
| 8 | `Yehezkel Raz - Ballerina.mp3` | los personajes animados piden algo liviano |
| 9 | `Peter Cavallo - Motionless.mp3` | la discusión nocturna |
| 10 | `Guy Manor - Longing.mp3` | la instructora, sereno |

**Ninguna se repite dentro de la tanda**, y ninguna coincide con lo que usó R32 en el mismo puesto.

---

# 6 · EDICIÓN — los parámetros por pieza

| # | Base | Subs | `mv` | karaoke | Ritmo objetivo |
|---|---|---|---|---|---|
| 1 | talking-head | blancos | 520 | no | 1 pico cada 4 s |
| 2 | **faceless** | **cartel blanco, texto negro** | 470 | no | **27+ cortes/min** |
| 3 | dualcast | blancos | 520 | no | 1 pico por pregunta |
| 4 | **faceless** | blancos | 520 | no | **30 cortes/min · ≈25 s, la más corta** |
| 5 | talking-head | blancos | 470 | **sí** | el unboxing en continuo, 4-5 cortes |
| 6 | talking-head | blancos | 470 | **sí** | 1 pico cada 4 s |
| 7 | **faceless** | **cartel blanco, texto negro** | 470 | no | **39 cortes/min · ≈70 s, la más larga** |
| 8 | animado | **amarillo sobre caja negra** | 470 | no | 1 pico por activo |
| 9 | animado | blancos | 520 | no | 1 pico por intercambio |
| 10 | talking-head | blancos | 520 | no | 1 pico cada 4 s |

**Karaoke en 2 de 10** (c5 y c6). El resto estáticos.

**El pipeline, sin cambios:**
```bash
python ~/.claude/skills/edicion-aroll/build.py edit/job.json
python ~/.claude/skills/edicion-aroll/subs.py edit/job.json
python ~/.claude/skills/edicion-aroll/scripts/fx_pass.py edit/final.mp4 edit/final_fx.mp4 --cuts-from-timeline edit/timeline.json
```
Los tres faceless (2, 4, 7) van por el **otro** pipeline: `_build_av9.py` + `subs.py`, con
`silence_d: 1.2` en el storyboard y `in` explícito en cada beat que repita clip.

**Recordatorios que se rompen en silencio:**
- `transitions: false` en el job.json cuando hay inserts (con `true` rompe el xfade).
- Fix dict antes del build: *Ginkgo · L-Teanina · Hesperidina · Mentra* los escribe mal Whisper.
- Al terminar: `_ledger.py` para registrar los clips usados, y los b-roll nuevos al banco
  (`_EXCLUSIVOS/r33-`) + `python banco.py indice`.

---

# 7 · CHECKLIST DE CIERRE

- [ ] **Todas las opening frames generadas ANTES que los bloques** — ningún bloque se genera sin
      su imagen declarada — **madres primero, derivadas después**
      (c4: 3 madres + 1 derivada · c7: 4 + 3 · c8: 1 + 7 y 2 inserts · c9: 2 + 4, y «Riego
      con MentraLabs» ya está creada)
- [ ] Imágenes de avatar **sin el gotero en la mano**, todas cierran en `no ui.`
- [ ] 80 bloques generados, todos con `Corte.` al final
- [ ] **QA de acento por clip** — ninguno en español neutro
- [ ] **QA de continuidad de voz** entre clips del mismo personaje
- [ ] Encuadre verificado: los talking-head en **primer plano**, no plano medio
- [ ] La toma del gotero **verificada por frame entre 3 y 5 s**
- [ ] Los 4 overlays dentro del safe zone, sin tapar caras
- [ ] `python qa_tanda.py guiones/R33-DOMINGO/mentra-r33-domingo-10.md` en verde
- [ ] `python sync_bloques.py guiones/R33-DOMINGO/mentra-r33-domingo-10.md` sin diferencias
- [ ] Videos a `FINAL CLAUDE/` con el naming `mentra_<formato>_r33-cN_<publico>.mp4`
- [ ] Sección *Estado de edición* completada en el .md
