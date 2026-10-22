# R64 / R65 — el B-ROLL de cada referencia, y con qué clip del banco se reemplaza

> Sacado de **hojas de contacto de 15 frames con timecode quemado** sobre los 14 videos de
> referencia del Drive. Dos entregables en un doc porque salen de mirar lo mismo:
> **§1 calibración del encuadre** (qué domina el cuadro en cada referencia → cómo pesar el prompt
> del avatar) y **§2 el b-roll, plano por plano**, con su reemplazo del banco.
>
> ⚠ El nombre del banco alcanza para **elegir candidato**, no para colocar: el frame se mira antes
> (texto quemado · género del avatar · qué muestra de verdad) — `insert-nunca-en-el-hook-ni-contra-el-avatar`.

---

## §1 · CALIBRACIÓN DE ENCUADRE — qué domina el cuadro en la referencia

El disparador fue el A/B de R64·c1: con la lámina descrita en detalle **la pizarra se volvió la
protagonista** y el dibujo salió garabateado. Revisadas las 14, el patrón es claro y **la casa lo
venía escribiendo al revés**.

| referencia | qué domina de verdad | mi prompt estaba… |
|---|---|---|
| **tinn 1** | el **médico**; la pizarra va clarita arriba-derecha, sin peso | ✗ la describí entera → corregido a «near off-screen, discreta» |
| **tinn 2** | el **médico y la bandeja**; el «EAR ANATOMY» es chico, a la izquierda | ✗ ídem → corregido |
| **vid 3** | la **doctora**; la lámina está pero descolorida y a un costado | ✗ ídem → corregido |
| **vid 4** | el **médico**; las láminas enmarcadas son decorado sepia, fuera de foco | ✗ ídem → corregido |
| **vid 7** | **la maqueta del oído en primer plano** y el micrófono; el póster es pared | ✗ ídem → corregido |
| **vid 1** | ⚠ **el póster SÍ domina** (media pantalla) — pero trae producto de la competencia y muros de texto | ✓ no lo copié: bien |
| **vid 5** | la **doctora** y la **maqueta del oído** abajo a la derecha, en foco | ✓ ya la nombraba |
| **vid 6** | **sólo la cara** — selfie a 20 cm, sin fondo legible | ⚠ ver abajo |

⛔ **La regla que sale de acá:** en 7 de 8 referencias con lámina, **la lámina no es protagonista
— es textura de pared**. El default pasa a ser `near off-screen, discreta` y se describe **sólo si
la referencia le da peso real**. Nombrar un objeto es pedirlo, y describirlo en detalle es pedir
que sea el sujeto.

✅ **R65·c6 (vid 6) va como OTORRINO — decidido y cerrado** (Leandro). La referencia es un hombre
sin remera al borde de una pileta filmándose de cerca, o sea testimonial; **el formato lo manda el
GUIÓN, no la referencia**, y el guión de esta pieza es de autoridad. El exterior y el torso
tampoco se copiarían (regla de la calle). **No volver a plantearlo.**

---

## §2 · EL B-ROLL, PLANO POR PLANO

⛔ **SUPERADO el 2026-09-23 por `analisis/composicion/`** (un archivo por pieza, composición +
b-roll medidos por subagente). Las tablas de abajo se contaron con el método viejo y varias están
mal (conteos, formato, tramos corridos). **Al editar, leer `composicion/<pieza>.md`.**

### Dos familias, y no se parecen en nada

| | **R64 · las `tinn`** | **R65 · los `vid`** |
|---|---|---|
| duración | 21 – 95 s | 158 – 302 s |
| b-roll | **denso**: 3 a 13 inserts | **casi nulo**: 0 a 6 |
| forma | montaje 3D + situación | talking-head continuo |

⚠ **Eso cambia el trabajo de edición**: las de R65 **no traen b-roll que copiar**, así que su
coreografía la elegimos nosotros desde cero con los 8 gatillos. Las de R64 sí traen plan.

---

### R64 · c1 — de `tinn 1` · 91 s · **13 tramos de b-roll · 30,8 s · 34 % del video**

⛔ **CORREGIDO DOS VECES el 2026-09-22, y la segunda corrección es la que importa.**
Primero dije **3** (hoja de 15 frames en 91 s: un insert de 2 s cae entre dos muestras y no
aparece). Después **14**, detectando los cortes y **emparejándolos de a dos** — y eso también
estaba mal: **presupone que la referencia alterna a-roll → b-roll → a-roll, y no alterna.**
También tiene **jump-cuts de a-roll contra a-roll** (el doctor cambia de pose sin cambiar de
plano), así que «cortes ÷ 2» no es «inserts», y el emparejado se corre entero con sólo mover el
umbral: 30 cortes pasaron a 43 al bajarlo. Con ese método daba por insert el tramo de **0:50**,
que es el doctor con un paciente — a-roll.
⭐ **El método que sí sirve: clasificar por CONTENIDO, no por cortes.** El a-roll es siempre el
mismo consultorio (mismo fondo, misma luz, misma ropa), así que se compara cada 0,25 s contra la
**mediana** de los histogramas del video —el plano que más se repite en un talking-head es el
talking-head— y el b-roll se despega solo. `scratchpad/tramos_broll.py`. Verificado por frame: en
los 13 tramos no aparece el doctor.
⚠ **Y la misma duda cae sobre las otras 13 referencias de este doc**: todas se contaron con el
método viejo, así que sus números **no son un piso ni un techo — son otra medición**.

| # | entra → sale | dur | qué es (frame verificado) | reemplazo del banco |
|---|---|---|---|---|
| 1 | 0:01.8 → 0:03.3 | 1,50 s | oído 3D azul con onda, bajo «médico otorrinolaringólogo» | ✅ **puesto** — `oido/ciencia` `CIENCIA_ESTUDIOS__Plano_detalle_close_…` (pantalla de audiometría) |
| 2 | 0:10.8 → 0:13.5 | 2,75 s | oreja 3D sobre negro, onda + brillo rojo | ✅ **puesto** — `pitido/3d` `PTS-Z2_onda-que-nace-adentro-t1` |
| 3 | 0:17.5 → 0:18.5 | 1,00 s | hombre con la mano en el oído, halo rojo | `pitido/ugc` |
| 4 | 0:21.5 → 0:23.5 | 2,00 s | hombre con las dos manos en los oídos | `pitido/ugc` |
| 5 | 0:25.3 → 0:27.5 | 2,25 s | mujer **manejando**, mano en el oído | ⛔ **la referencia va en auto: prohibido.** ✅ puesto `adulto-mayor__Man_cups_his_ear_…` (interior) |
| 6 | 0:33.3 → 0:36.5 | 3,25 s | oreja roja en blanco y negro, «queda todo en silencio» | `pitido/3d` |
| 7 | 0:39.8 → 0:43.5 | 3,75 s | **su producto** en la mano (reveal) | `frasco/real` close-up |
| 8 | 0:56.0 → 1:01.0 | 5,00 s | collage de causas sobre el hombre + oído | ⛔ es un mosaico de claims; se parte en 2 de `oido/circulacion` — ✅ uno **puesto** en «circulación» |
| 9 | 1:03.3 → 1:04.8 | 1,50 s | 3D cerebro con el oído en rojo | `oido/cerebro-nervio` |
| 10 | 1:05.8 → 1:07.5 | 1,75 s | oído 3D azul con onda | `pitido/3d` |
| 11 | 1:09.8 → 1:11.5 | 1,75 s | oreja b/n con onda | `pitido/3d` |
| 12 | 1:15.5 → 1:17.5 | 2,00 s | **su producto** otra vez, con la promo | `frasco/real` + cartel nuestro |
| 13 | 1:26.8 → 1:29.0 | 2,25 s | hombre con las dos manos en los oídos | `pitido/ugc` |

⛔ **Lo que el método viejo daba por insert y NO lo es:** el tramo de **0:50** (el doctor
colocándole el parche a un paciente) es **a-roll** — cambia la escena, no el rol del plano. Era el
único «acting» del catálogo y no existía.

**Densidad de la referencia: 8,6 tramos/min · 34 % del video en b-roll.** Nuestra c1 va en
**2,7/min y ~9 %**. El target de la casa son 5-7/min, así que el punto medio —**8-9 tramos**— es
lo que entra en el estándar sin copiar el 34 %.
⚠ **Y la columna «reemplazo» de los 9 sin poner es una CATEGORÍA, no un clip elegido**: no pasó
por el ledger ni por el frame. De 22 clips de `pitido/3d` quedaban **4 libres** y dos tienen
defecto (uno trae «LOUD» quemado, otro un audífono), así que el cupo real hay que contarlo al
elegir, no al planificar.

### R64 · c2 — de `tinn 4` · 70 s · **4 inserts** (+ las 2 PIP de croma)

⛔ **LA COMPOSICIÓN, medida sobre `tinn4` el 2026-09-23** (faltaba: el doc sólo tenía el b-roll, y
c2 se entregó como talking-head pelado — Leandro: *«ni utilizas el hook, ni la persona
reaccionando»*). Presencia medida por color de cada zona a 4 fps, no a ojo:

| capa | dónde | cuándo | clip nuestro |
|---|---|---|---|
| fondo | la mujer de **blazer rojo**, en un panel sobre **textura de madera** (bordes ~RGB 90·45·22) | toda la pieza, salvo los inserts | los takes de `Charla` (job) |
| **PIP 1 · la que dice el HOOK** | abajo-izquierda, ~30 % del ancho, **su voz es la del hook** | **0 → 6,75 s** (sólo el hook) | `MUJER PIPCROMA HOOK.mp4` (croma) |
| **PIP 2 · el que reacciona** | abajo-derecha, pegado al borde, mudo | **0 → 66,5 s** (toda la pieza, también sobre los 3D) | `hombre PIPCROMA reaccionando.mp4` (croma) |
| cartel de arriba | blanco, sobre el pecho: «¿Tinnitus? ¿Zumbido en los oídos? Esto podría salvarte la vida 😳😱» + «Escucha con atención 👂» | **0 → 6,75 s** | a adaptar |
| cartel del hombre | blanco, sobre su cabeza: «Ella no está mintiendo 😢» | **0 → 66,5 s** | a adaptar |
| inserts 3D | pantalla completa, el hombre sigue encima | ver tabla de abajo | banco |

| t | qué es | reemplazo del banco |
|---|---|---|
| 0:10 | cuello/columna 3D con vía dorada (transdérmica) | `sublingual/3d` — `Pink_drop_sinking_into_vessels_…` ⭐ (la vía es la nuestra, no la transdérmica) |
| 0:20 | cerebro 3D negro con cortocircuito naranja | `oido/cerebro-nervio` — `Brain_visualization_calming_chao…` |
| 1:05 | cabeza/cuello 3D con nervio iluminado | `oido/cerebro-nervio` — `3D_head_spinning_neural_connecti…` |
| 1:10 | cartel de cierre con producto y oferta | `frasco/real` close-up + cartel nuestro |

### R64 · c3 — de `tinn 5` · 95 s · **13 inserts** ⭐ el más rico

La doctora 3D va en **PIP abajo-izquierda** sobre b-roll a pantalla completa casi todo el video.

| t | qué es | reemplazo del banco |
|---|---|---|
| 0:07 | megáfonos 3D alrededor de un oído | `pitido/3d` — `Las_ondas_violentas__…` |
| 0:14 | mujer en la notebook, mano en la sien | `niebla-fatiga/ugc` — `White_woman_forgetting_words_…` |
| 0:20 | señora en el sillón, manos en los oídos | `pitido/ugc` — `adulto-mayor__…` |
| 0:27 | señor frente a la tele, mano en el oído | `pitido/ugc` — `Televisor_encendido_en_living_vacío_…` ⭐ |
| 0:34 | señor haciendo bocina con la mano | `pitido/ugc` — `adulto-mayor__Man_cups_his_ear_…` ⭐ |
| 0:41 | hombre en la puerta mirando la fiesta | `aislamiento/ugc` — `Empty_chair_with_talking_family_…` ⭐ |
| 0:48 | hombre en el espejo del baño | `pitido/ugc` — `Woman_tilts_head_mirror_reflection_…` |
| 0:55 | mujer en la cama de noche, manos en los oídos | `insomnio/ugc` — `Dim_bedroom_with_pulsing_glow_…` |
| 1:01 | hombre sentado en la cama de noche | `insomnio/ugc` — `Bedside_clock_turning_3_00_…` |
| 1:08 | close-up del parche detrás de la oreja | ⛔ **es el producto del competidor** → `frasco/real` — `Dropper_inside_mouth_gesture_…` |
| 1:15 | cerebro 3D con alertas rojas | `oido/cerebro-nervio` — `Brain_with_dripping_liquid_…` |
| 1:22 | hombre con el producto en la mano | `frasco/unboxing` — `Hands_lift_dropper_from_box_…` |
| 1:35 | hombre aliviado en el parque | `alivio/ugc` — `Golden_sunset_light__…` |

### R64 · c4 — de `tinn 6` · 66,3 s · **b-roll puro con VO — 24 planos** (decía 13)

⛔ **Acá el truco de c1 no sirve**: clasificar por histograma separa b-roll de a-roll, y en ésta
**todo es b-roll**. Hay que detectar cortes — pero el umbral **se valida**: se corre a dos
umbrales y la diferencia se mira (`scripts/verificar/tramos_broll.py <video> --puro`). 24 planos, 2 frames por
plano verificados.

| # | entra | dur | qué es en la referencia | reemplazo del banco |
|---|---|---|---|---|
| 1 | 0:00.0 | 2,93 | dos hombres **al aire libre**, VFX de oreja deforme | ⛔ grotesco **y** exterior → `pitido/ugc` `adulto__Person_presses_hand_to_ear_…` |
| 2 | 0:02.9 | 3,20 | hombre con oreja deforme frente al televisor | ⛔ grotesco → `pitido/ugc` `CCTV-Z1_se-apaga-la-tele` ⭐ |
| 3-4 | 0:06.1 | 2,10+2,20 | señora con las manos en los oídos (2 tramos) | `pitido/ugc` `adulto-mayor__Woman_stopping_and_listening_…` — 2 tramos del mismo clip |
| 5 | 0:10.4 | 3,84 | 3D vasos finísimos con destellos | `oido/circulacion` `MICROCIRCULACION_SANGRE__Plano_macro_o_animac_…` |
| 6-7 | 0:14.3 | 0,83+1,40 | 3D cóclea dorada + arteria (2 tramos) | `oido/circulacion` `OIDO_MICROCIRCULACION__PTS-O2_espiral-coclea-t1` — 2 tramos |
| 8 | 0:16.5 | 3,80 | 3D arteria obstruida | `oido/circulacion` `MICROCIRCULACION_SANGRE__PTS-C3_atasco-en-bifurcacion` ⭐ |
| 9 | 0:20.3 | 2,60 | 3D cerebro rojo irritado | `oido/cerebro-nervio` `CEREBRO__3D_medical_visualization_brain_…` |
| 10 | 0:22.9 | 4,00 | 3D estómago, cápsula disolviéndose | `pastillas/genericas` **`NEW22_3d_digital_represent_…`** ⭐ (⛔ NO `the_capsule_dissolve`: trae **«70 %» quemado**, ni `NEW09`: «0 %/2 % ABSORPTION») |
| 11-12 | 0:26.9 | 3,30+1,90 | vía **TRANSDÉRMICA** por la piel | ⛔ es el mecanismo del competidor → `sublingual/3d` `Droplet_dissolving_under_tongue_…_2_2` + `Pink_drop_sinking_into_vessels_…` |
| 13-15 | 0:32.1 | 0,73+0,97+0,70 | moléculas: «ginkgo, vinpocetina, magnesio, zinc» | ⛔ **vinpocetina no es nuestra fórmula** → `ingredientes/3d` `Vitaminas_3d_digital_representation_…` en 3 tramos |
| 16 | 0:34.5 | 2,23 | capilar con moléculas entrando | `ingredientes/3d` **`OIDO_MICROCIRCULACION__r20-ginkgo_capilar`** ⭐ (el ginkgo en el capilar: es exactamente nuestro mecanismo) |
| 17 | 0:36.7 | 2,04 | fibras del nervio, cálidas | `oido/cerebro-nervio` `NEURONAS_NERVIO_VIAJAN__Gentle_drift_along_nerve_…` |
| 18 | 0:38.8 | 5,10 | dos cuerpos térmicos | `oido/circulacion` `MICROCIRCULACION_SANGRE__Human_silhouette_cardiovascular_…` |
| 19 | 0:43.9 | 2,13 | vaso con glóbulos volviendo a fluir | `oido/circulacion` `MICROCIRCULACION_SANGRE__blood_flows_back_int_…` ⭐ |
| 20 | 0:46.0 | 5,00 | cabeza/cerebro cian, se calma | `oido/cerebro-nervio` `CEREBRO__Brain_visualization_calming_chao…` ⭐ |
| 21 | 0:51.0 | 4,20 | fibras nerviosas en reposo | `oido/cerebro-nervio` `NEURONAS_NERVIO_VIAJAN__Neural_dendrites_growing_back_to…` |
| 22 | 0:55.2 | 3,50 | hombre mayor **al aire libre** con la caja | ⛔ exterior → `alivio/ugc` `adulto-mayor__Man_smiling_at_family_…` (interior) |
| 23 | 0:58.7 | 4,73 | mano con la caja, parque de fondo | ⛔ exterior + producto ajeno → `frasco/real` `Hand_rotating_bottle_for_label_…` close-up |
| 24 | 1:03.4 | 2,90 | cartel de cierre con producto | cartel nuestro + `frasco/real` `Woman_turning_bottle_in_hands_…` |

**Clips distintos del banco: 18** (seis planos son tramos de un clip que ya entró).

### R64 · c5 — de `tinn 2` · 21 s · **0 inserts**

Son dos planos de a-roll pegados (médico con bandeja → mujer en la cocina). **No hay b-roll que
reemplazar**; el nuestro se elige libre. Candidato obvio para el reveal: `frasco/unboxing`.

### R64 · c6 — de `tinn 3` · 89 s · **SPLIT**, ~8 inserts en la mitad de abajo

| t | qué es | reemplazo del banco |
|---|---|---|
| 0:00 | anillos naranjas en cabeza 3D | `pitido/3d` — `Los_anillos_brotan_u_…` ⭐ |
| 0:13 | hombre de perfil, nervio verde al oído | `oido/cerebro-nervio` |
| 0:19 | cuerpo 3D, sistema digestivo iluminado | `pastillas/genericas` |
| 0:25 | hombre **manejando**, cerebro verde | ⛔ auto: prohibido → `alivio/ugc` |
| 0:31 | cóclea 3D dorada | `oido/circulacion` — `3D_ear_with_blood_flow_…` ⭐ |
| 0:38 | mano con frascos de pastillas | `pastillas/genericas` — `Fingers_separate_pills_in_palm_…` ⭐ |
| 0:44 | cerebro 3D con flujo cian | `oido/cerebro-nervio` |
| 1:03 | hombre durmiendo tranquilo | `insomnio/ugc` — `Fan_drifts_toward_sleeping_woman_…` |

### R64 · c7 — de `tinn 7` · 56,1 s · **b-roll puro con VO — 22 planos** (decía 13)

| # | entra | dur | qué es en la referencia | reemplazo del banco |
|---|---|---|---|---|
| 1-2 | 0:00.0 | 1,63+2,67 | obrero/soldador en fábrica, ondas rojas en los oídos | `aislamiento/ugc` (24 libres) — 2 tramos |
| 3 | 0:04.3 | 3,43 | ⚠ **son DOS**: joven con la caja · médico revisando un oído | `frasco/unboxing` `Man_lifting_bottle_from_box_…` + `oido/ciencia` |
| 4 | 0:07.7 | 1,37 | consultorio: médico y paciente sentados | ⛔ **el banco no lo tiene** — ver la nota de abajo |
| 5 | 0:09.1 | 3,07 | mano volcando pastillas de un frasco | `pastillas/genericas` **`Fingers_separate_pills_in_palm_…`** ⭐ |
| 6 | 0:12.2 | 2,70 | dos cuerpos térmicos, la presión | `oido/circulacion` `MICROCIRCULACION_SANGRE__Silhouettes_with_glowing_cardiov…` |
| 7 | 0:14.9 | 2,43 | cabeza dorada de perfil, ondas concéntricas | `pitido/3d` **`PTS-Z2_onda-que-nace-adentro-t2`** ⭐ |
| 8 | 0:17.3 | 2,40 | hombre con ondas naranjas en los dos oídos | ⛔ ~~`pitido/3d` `NEW24`~~ — **trae «LOUD» + perilla quemados** (re-verificado 2026-09-23) → generar |
| 9 | 0:19.7 | 0,97 | estómago 3D con cápsula | `pastillas/genericas` `Hand_closing_organiser_lid_…` (el estómago ya va en c4) |
| 10 | 0:20.7 | 2,46 | oído en corte, irritado | `oido/circulacion` `OIDO_MICROCIRCULACION__r19-inner_ear_irritated_6` |
| 11 | 0:23.1 | 2,67 | capilares colapsados por la presión | `oido/circulacion` `MICROCIRCULACION_SANGRE__TER-O4_riego-que-se-corta-t1` ⭐ |
| 12 | 0:25.8 | 3,47 | mujer mayor **en un parque** con la caja | ⛔ exterior + producto ajeno → `frasco/real` `Woman_handing_bottle_to_man_…` |
| 13 | 0:29.3 | 4,03 | transdérmica penetrando detrás de la oreja | ⛔ mecanismo del competidor → `sublingual/3d` `Droplet_dissolving_under_tongue_…_3` |
| 14 | 0:33.4 | 4,00 | moléculas de colores concentrándose | `ingredientes/3d` `Vitaminas_3d_digital_representation_…(2)` |
| 15 | 0:37.4 | 2,43 | vasos abriéndose, glóbulos | `oido/circulacion` `MICROCIRCULACION_SANGRE__Los_gl_bulos_se_amon_…` |
| 16 | 0:39.9 | 2,94 | perfil con cerebro cian encendido | `oido/cerebro-nervio` `CEREBRO__Human_silhouette_with_glowing_brain_…` |
| 17 | 0:42.7 | 3,63 | fibras nerviosas doradas, se apagan | `oido/cerebro-nervio` `NEURONAS_NERVIO_VIAJAN__Signal_pulses_upward_along_nerve_…` |
| 18 | 0:46.3 | 2,60 | médico en consultorio con la caja | ⛔ **el banco no lo tiene** — ver la nota |
| 19 | 0:49.0 | 1,33 | la caja apoyada sobre una superficie | `frasco/real` `Young_hand_placing_bottle_into_…` |
| 20 | 0:50.4 | 1,10 | médico con un aro rojo (gráfico de garantía) | ⛔ grafismo del competidor → cartel nuestro |
| 21 | 0:51.3 | 1,94 | médico sosteniendo la caja | ⛔ ver la nota |
| 22 | 0:53.3 | 2,86 | cartel de cierre | cartel nuestro + `frasco/real` `Woman_tilting_bottle_…` |

⛔ **EL AGUJERO REAL: `medico/ugc` está vacío para esta pieza.** Figuran 3 libres y **ninguno
sirve** — mirado por frame: dos son `Empty_chair_across_desk` (**un escritorio y una silla
vacíos**, sin nadie) y el tercero, `the_doctor_shrugs_an_…`, es un **render 3D estilo pixar**, no
un consultorio real. tinn 7 apoya **4 planos** en la figura del médico (3 · 4 · 18 · 21), o sea
~9 s de los 56. **Esos 4 hay que generarlos**, no elegirlos: es el único faltante de material de
las dos piezas.

**Clips distintos del banco: 17 + 4 a generar.**

### R65 · c1 — de `vid 1` · 302 s · pocos inserts
Talking-head de laboratorio. El peso visual lo lleva **el póster gigante**, no inserts. Nuestro
b-roll va libre: `oido/circulacion` para el mecanismo, `frasco/real` para cerrar.

### R65 · c2 — de `vid 2` · 62 s · **4 inserts**

| t | qué es | reemplazo del banco |
|---|---|---|
| 0:13 | cabeza 3D dorada con anillos naranjas en el oído | `pitido/3d` — `Los_anillos_brotan_u_…` ⭐ |
| 0:26 | B&N: consulta con otoscopio | `medico/ugc` — `El_m_dico_niega_con__…` ⭐ |
| 0:39 | mujer en la cocina tocándose la oreja | `pitido/ugc` |
| 0:44 | mano con el control remoto a oscuras | `pitido/ugc` — `CCTV-Z1_se-apaga-la-tele.mp4` ⭐ |

### R65 · c3 — de `vid 3` · 158 s · **1 insert**
0:11 — ella revisando a un paciente. → `medico/ugc`. El resto es cara.

### R65 · c4 — de `vid 4` · 205 s · **6 inserts**, todos en el último tercio

| t | qué es | reemplazo del banco |
|---|---|---|
| 0:00 | recuadro 1:1 arriba con cabeza 3D + cartel | `oido/cerebro-nervio` recortado 1:1 (`imagen-en-hook-chica-1x1`) |
| 1:57 | hombre en la cama de noche, glow rojo | `insomnio/ugc` — `Dim_bedroom_with_pulsing_glow_…` ⭐ |
| 2:12 | cabeza transparente, vía de nutrientes | `sublingual/3d` ⭐ |
| 2:26 | dentro de un vaso, moléculas | `ingredientes/3d` ⭐ |
| 2:41 | oído en corte con flujo brillante | `oido/circulacion` ⭐ |
| 2:56 | señor en el sillón con el producto | `frasco/unboxing` |

### R65 · c5 — de `vid 5` · 215 s · **0 inserts**
3:34 de plano fijo. Sin b-roll que copiar.

### R65 · c6 — de `vid 6` · 220 s · **0 inserts**
3:40 de selfie. Sin b-roll que copiar. Ver el desajuste de formato en §1.

### R65 · c7 — de `vid 7` · 233 s · **1 insert**
0:16 — ella con el otoscopio, virado cálido. → `medico/ugc`.

---

## §3 · LO QUE NO SE COPIA DE NINGUNA

1. **El producto.** Las 14 muestran **Tinicalm de Floravance** (parche transdérmico). Nuestro
   producto es un **gotero sublingual**: donde la referencia muestra el parche va `frasco/real` o
   `sublingual/3d`, y **el mecanismo cambia** — no «penetra la piel detrás de la oreja» sino
   «abajo de la lengua, va por la sangre».
2. **Las dos escenas en auto** (tinn 1 @0:26 · tinn 3 @0:25) — `prohibido-escenas-en-la-calle`.
3. **Los cartelones de cierre** con «Recupera tu silencio» + oferta + dominio.
4. **Las orejas deformes con VFX** de tinn 6.
5. **El collage de causas** de tinn 1 — es un muro de claims sin respaldo.

## §4 · LO QUE FALTA

### El inventario real del banco (2026-09-23, cruzado contra el ledger)

**713 clips · 559 ya usados · 278 libres.** Las carpetas que c4 y c7 necesitan:

| carpeta | libres/total | estado |
|---|---|---|
| `oido/circulacion` | 30 / 178 | holgado |
| `aislamiento/ugc` · `insomnio/ugc` · `alivio/ugc` | 24 · 23 · 22 | holgado |
| `oido/cerebro-nervio` | 22 / 63 | holgado |
| `pitido/ugc` | 13 / 16 | alcanza |
| `frasco/real` · `frasco/unboxing` | 12 · 11 | alcanza |
| `pastillas/genericas` | 6 / 17 | **3 usables**: `NEW09` y `the_capsule_dissolve` traen **texto quemado** |
| `ingredientes/3d` | 5 / 39 | **4 usables**: `Vitaminas_B6_B9_B12_…` trae los rótulos «B12» quemados |
| `sublingual/3d` | 4 / 4 | **3 usables**: `Capsule_dissolving_and_dust_…` es una cápsula en agua, no la vía |
| `pitido/3d` | 4 / 22 | **3 usables** — `NEW06` trae un **audífono** (la solución de la competencia) |
| `medico/ugc` | 3 / 9 | ⛔ **0 usables** — dos son un escritorio vacío y el tercero es un render pixar |

⛔ **RE-CORREGIDO el 2026-09-23 (noche): `pitido/3d NEW24` SÍ trae «LOUD» quemado** y una perilla
de volumen sobre la oreja, **en todo el clip** (mirado al 10·30·50·70·90 %). La «verificación con 8
frames» de abajo estaba mal. Descartado. Un descarte —y una rehabilitación— se sostiene con el frame.
~~Corrección: yo había descartado `pitido/3d NEW24` por un «LOUD» quemado. Verificado con 8 frames:
no tiene texto.~~

- **El banco está descrito en 25 de 749 clips.** Este mapeo elige por **nombre de archivo y
  carpeta**, que en este banco son descriptivos — pero cada clip elegido **se mira antes de
  colocar**, y en las carpetas con menos de 7 libres ya se miraron todos
  (`scratchpad/hoja_escasos.py`). Terminar `_QUE-HAY-EN-CADA-CLIP.md` haría verificable el resto.
- Faltan los **timestamps de colocación** (la duración la decide la voz:
  `broll-duracion-la-decide-la-voz`) — se calculan sobre el `timeline.json` cuando lleguen los
  clips de a-roll.
