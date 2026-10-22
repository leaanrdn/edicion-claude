# R68 — referencias visuales (RENOVADA nueva tanda)

Método: ffprobe (duración) + `select='gt(scene,0.3)'` (cortes, sólo tiempos) + hoja de contacto de imagen (12 frames, `fps=`+`tile=4x3`) en `%TEMP%\refs_r68\` — nada de transcripción de audio (ya está el guión del cliente en el .docx.md). Frames NO se re-miran más de lo necesario: una hoja "overview" (toda la duración) para los 3 videos con duración rara + una hoja "detalle" de los primeros 40-70s donde vive el guión.

⚠️ **Los 7 videos son de la competencia**: "Tinicalm by Floravance" (parche detrás/cerca de la oreja, absorción TRANSDÉRMICA, floravances.com), no Mentra. La caja/parche aparece EN CUADRO en jj1, jj2, jj4, jj6, jj7 (slideshow) — al prompt de imagen no se copia el envase ni el parche: se reemplaza por "frasco de gotero Mentra" + vía sublingual (así lo pide el propio .docx.md, que reemplaza "parche detrás de la oreja"→"gotas debajo de la lengua" y "transdérmica"→"sublingual").

⚠️ **Duración real vs. guión de ~57s** (medido con ffprobe, verificado con `-count_frames`, no es error de metadata): jj1 = 333s (5,8×) · jj3 = 144,5s (2,5×) · jj6 = 301s (5,3×) — los tres siguen con contenido DISTINTO (no freeze/loop) mucho más allá de los 57s: son el video LARGO original, el guión de Leandro condensa sólo una porción. jj2 = 25,6s y jj4 = 37,7s son más CORTOS que el guión (versión recortada o el guión le agrega material). jj5 = 87,7s (1,5×, más largo). jj7 (slideshow) = 30,1s, sin guión formal, coincide con un slideshow corto. Server de referencia de FORMATO/estructura, plano a plano no mapea 1:1.

## jj1
Dur. 333s (medido con `-count_frames`, no metadata rota) · 13 cortes en los primeros 66s (≈1 cada 5s) y overview a lo largo de todo el video sigue mostrando contenido nuevo (no freeze) · **talking-head con cutaways** — señales: NÚMEROS (corte moderado, no cada 1-3s) + FRAMES (mismo plano fijo todo el tiempo, cutaways breves) + VOZ (guión 1 = otorrino enumerando 4 soluciones, calza con la estructura "22 años tratando…", "las 4 soluciones que veo a pacientes probar").
AVATAR: mujer ~50-60, pelo canoso recogido en rodete, anteojos de marco oscuro, ambo/scrubs celeste bajo guardapolvo blanco, sentada, gesticula con las manos (a veces con una lapicera), mira a cámara todo el tiempo, tono firme-didáctico.
LUGAR/LUZ: consultorio de día, luz artificial cálida pareja; detrás lámina anatómica del oído en la pared (sin marca, sin rótulos legibles a esta resolución), estantería con frascos/libros, microscopio y ventana con persiana a un costado.
ENCUADRE: plano medio (torso-cabeza), cámara fija a la altura de los ojos, filmada por otro (no selfie).
B-ROLL: ⚠ SUPERADO 01-10 — NO es «todo a pantalla completa»: medido con `caja_sobre_aroll.py`, jj1 alterna PANTALLA DIVIDIDA (b-roll en la franja de abajo, costura y≈58-61 %, médica arriba sin reencuadrar), un INSERT-IMAGEN con apertura en 4,0-5,4 s y b-roll a pantalla completa; el plano a plano vigente es `_referencias/_PREFLIGHT.md` + `guiones/R68/_raw/broll-planos.json`. Lectura vieja (28-09, sobre el minuto 1 en adelante): foto b/n de médico viejo sentado, silueta con halo rojo "tinnitus sigue igual", 3D microcirculación (glóbulos rojos en vaso), 3D estómago disolviendo una pastilla de Ginkgo, animación "manguera rota" regando jardín, hombre de noche con laptop y auriculares (única toma de noche, es B-ROLL no el avatar).
TEXTO: caption blanco redondeado con texto negro, UNA frase por vez, centrado bajo el mentón, sin resaltar palabra clave, sin karaoke.
CHOQUES: duración 5,8× el guión (contenido real, no error) · toma de b-roll NOCTURNA (hombre con laptop) · nada de producto de competencia en los frames muestreados de este video.

## jj2
Dur. 25,6s (más CORTO que el guión de 57s) · 7 cortes detectados (≈1 cada 3,7s) · **testimonio 1ª persona tipo diario, selfie + b-roll 3D** — señales: NÚMEROS (corte rápido, típico de VO/diario) + VOZ (guión 2 = diario Día 0/7/20, avatar que lo sufre) + FRAMES (mismo hombre en escenarios distintos: gimnasio, camión — coincide con saltos de día marcados por VOZ, no sólo por cara).
AVATAR: hombre ~35-45, pelo corto oscuro, contextura media, mira a cámara, sostiene él mismo el celular (selfie común, NO espejo — se ve el celular en su propia mano en el gym, no hay reflejo).
LUGAR/LUZ: gimnasio de día (buzo con capucha), interior de camioneta de día (chaleco reflectante, sugiere trabajo), living de casa de día — todos interiores/exteriores diurnos.
PROPS: caja/parche del competidor en la mano en varias tomas (mesa de madera, dentro de la camioneta, en el living) — reemplazar por frasco Mentra.
ENCUADRE: selfie mano extendida, primer plano-medio primer plano, altura de cara, con el típico temblor de cámara en mano.
B-ROLL: personaje 3D estilo Pixar (piel celeste, sin remera) sosteniendo el producto de frente a cámara, PANTALLA COMPLETA sobre fondo celeste liso (no PIP); 3D de obrero con casco y ondas de calor rojo saliendo de la cabeza (fábrica/industria) x2; 3D silueta con halo rojo en cabeza/cuello "Día 20"; placa de cierre "Recupera tu silencio" sobre fondo de bosque con checklist de oferta.
TEXTO: caption blanco redondeado, texto negro, frase por frase, mismo estilo simple que jj1/jj6 (sin resaltar keyword).
CHOQUES: producto competidor en mano en 3 tomas · duración más corta que el guión (revisar si el guión le agrega contenido al editar) · nada de noche ni calle.

## jj3
Dur. 144,5s (2,5× el guión) · 47 cortes a lo largo de TODO el metraje (≈1 cada 3s, parejo, no se concentra al principio) · **faceless, VO sobre b-roll variado** (mezcla real + animado/ilustrado) — señales: NÚMEROS (corte cada 1-3s todo el largo, firma típica de VO/b-roll) + VOZ (guión 3 = "foros de gente resignada", sin avatar fijo) + FRAMES (ningún rostro se repite como protagonista fijo; varios hombres distintos en escenas sueltas).
AVATAR: NO hay un avatar único a cámara en lo muestreado — es un hombre (o varios) siempre de perfil/espaldas o sin mirar a cámara: acostado de noche con el celular, sentado con la cabeza en las manos en cocina, tomando agua con pastillas en la mesada, mirando por la ventana, sosteniendo un frasco de Ginkgo Biloba.
LUGAR/LUZ: dormitorio de NOCHE (celular en la cama, en b/n tenue), cocina/living de día, oficina de día — mezcla noche/día.
PROPS: frasco de Ginkgo Biloba real en mano (close-up), frascos de pastillas variados sobre mesada, celular con notificaciones/comentarios en pantalla (referencia a "foros").
B-ROLL 2D/3D (todo PANTALLA COMPLETA): silueta con espiral naranja concéntrica en la cabeza ("pitidos en el oído"), ilustración 2D de chicharras/grillos dentro de una oreja (estilo caricatura, colores cálidos — vocabulario prohibido en la casa, no copiar), hombre reventando en papeles volando bajo cielo tormentoso (dramatización "cientos de comentarios"), 3D estómago disolviendo Ginkgo.
ENCUADRE: variado, todo filmado por otro, planos medios y primeros planos, sin selfie.
TEXTO: MAYÚSCULA blanca con la palabra clave resaltada en un recuadro naranja sólido (karaoke por palabra, distinto del estilo simple de jj1/jj6).
CHOQUES: escena de NOCHE (celular en la cama) · ilustración de chicharra/cigarra en el oído (justo lo que la casa tiene prohibido) · duración 2,5× el guión con corte parejo en todo el largo (no es cola muerta, es contenido real adicional).

## jj4
Dur. 37,7s (más CORTO que el guión de 57s) · 13 cortes (≈1 cada 2,9s) · **faceless, voz en off + animación/mecanismo, sin avatar a cámara** — señales: VOZ (guión 4 = "mecanismo, voz en off + animación") + FRAMES (ningún rostro habla a cámara, todo son manos/b-roll/3D) + NÚMEROS (corte rápido típico de VO sobre b-roll).
AVATAR: no hay avatar hablante; aparecen manos de un profesional (guantes, aplicando el parche detrás de la oreja de un paciente) y una mujer con los ojos cerrados recibiendo el producto — ninguno mira a cámara ni tiene lipsync.
LUGAR/LUZ: consultorio de día (aplicación del parche), interior hogareño de día (mujer con aretes), todo diurno.
B-ROLL/animación (TODO pantalla completa, sin recuadro): ilustración de genio/lámpara mágica derramando líquido en un oído (estilo fantástico, cartel "Mirá lo que le ocurre a tu oído" — mismo asset que abre el slideshow jj7), 3D anatómico de cabeza con trayecto de luz resaltado en rojo ("sistema de liberación avanzada"), portal/halo abstracto brillante, corte transversal 3D del oído interno con recorrido de color, streaks dorados tipo torrente sanguíneo, bandeja de avión con el producto (viaje), mujer sonriendo en jardín con el producto, mano sosteniendo el parche cerca de la piel.
TEXTO: MAYÚSCULA blanca con la palabra clave en ROJO negrita (siempre "TINICALM" o el término técnico resaltado), estilo distinto del naranja de jj3.
CHOQUES: producto del competidor en mano y en bandeja de avión · mecanismo transdérmico explícito ("se absorbe a través de la piel") a reemplazar por sublingual · duración más corta que el guión.

## jj5
Dur. 87,7s (1,5× el guión) · sólo 5 cortes, TODOS en los primeros 2,5s, después NINGÚN corte detectado en 85s restantes · **talking-head puro, un solo plano sostenido** — señales: NÚMEROS (0 cortes/10s = firma de a-roll) + FRAMES (overview de toda la duración muestra al MISMO hombre, mismo fondo, mismo encuadre, boca articulando distinto en cada muestra — es un plano único real, no freeze) + VOZ (guión 5 = "educativo con conteo en pantalla", pero el conteo/placas de síntomas NO aparecen en las 12 muestras — "no en lo muestreado", puede estar en un tramo no sampleado).
AVATAR: hombre ~30-40, pelo oscuro rulado, barba corta, ambo/scrub celeste, sentado, mira a cámara, gestos de manos moderados, tono calmo-explicativo.
LUGAR/LUZ: interior liso, pared clara lisa de día, puerta blanca y un equipo médico (¿carrito de otoscopio?) apenas visible al fondo — fondo poco detallado, no protagonista.
ENCUADRE: plano medio-corto fijo, filmada por otro, cámara a la altura de los ojos, sin movimiento en las 12 muestras.
B-ROLL: ninguno detectado en el muestreo de 87,7s completo (limitación del muestreo, no se puede afirmar "sin b-roll" con 12 frames sobre 87s).
TEXTO: no se ve caption en los frames muestreados (podría ser texto corto que cae entre frames — "no en lo muestreado").
CHOQUES: ninguno visual evidente en el muestreo · duración 1,5× el guión, sin señal de qué se agrega (posible tramo con conteo 1-5 que no cayó en las 12 muestras).

## jj6
Dur. 301s (medido con `-count_frames`) · 9 cortes en los primeros 40s (≈1 cada 4,4s), overview confirma contenido nuevo bien pasado ese punto (no freeze) · **talking-head con lámina + insert de flashback** — señales: NÚMEROS (corte moderado) + FRAMES (mismo plano fijo, cutaways puntuales) + VOZ (guión 6 = otorrino 40 años, "manguera rota", calza con "soy otorrinolaringólogo 40 años tratando el tinnitus").
AVATAR: hombre ~60-70, pelo y bigote canoso/blanco, anteojos, ambo azul bajo guardapolvo blanco, sentado a un escritorio de madera con equipo (parece carrito de audiometría/otoscopio) adelante, gesticula con las manos, mira a cámara.
LUGAR/LUZ: consultorio de día, biblioteca con estantes de libros detrás, mesa de madera.
LÁMINA: pizarra/lámina grande DETRÁS del avatar, título "INFLAMACIÓN DEL NERVIO AUDITIVO", diagrama de oído en corte con flechas rojas (daño) y verdes (solución), varios rótulos chicos (ilegibles a esta resolución) y — choque — el envase del competidor DIBUJADO dentro de la lámina misma (marca dentro del prop educativo).
B-ROLL/insert: flashback en BLANCO Y NEGRO de una consulta más joven (médico revisando el oído de un paciente con otoscopio) — único insert con foto/video de otra escena; comparación 3D roja/verde "Células Dañadas" vs "Células Reparadas" en split simple, pantalla completa.
ENCUADRE: plano medio fijo, filmada por otro, altura de ojos.
TEXTO: caption blanco redondeado, texto negro, frase por frase, mismo estilo simple que jj1 (sin resaltar keyword).
CHOQUES: marca del competidor dibujada DENTRO de la lámina educativa (no copiar ese rótulo, la lámina de la casa va sin marca) · duración 5,3× el guión con contenido real más allá de los 40s muestreados.

## jj7 — VIDEO VISUAL (slideshow, confirmado sin guión hablado)
Dur. 30,1s · 6 cortes detectados (crossfades suaves entre placas, el detector subcuenta disolves) · **slideshow puro de placas con texto**, sin voz — confirma la nota del .docx.md ("NO lleva guion, lleva TEXTOS EN PANTALLA"). Orden observado (≈2,5-3s por placa, coincide con los 10 ítems del doc):
1. 0-3s: genio/figura encapuchada derramando líquido en el oído de un hombre — cartel "Mira lo que le ocurre a tu oído" (mismo asset que abre jj4).
2. 3-6s: médico con guantes colocando el parche detrás/cerca de la oreja de un paciente — cartel "Tinicalm de Floravance" → en la réplica reemplaza por "15 gotas debajo de la lengua".
3. 6-9s: mujer con los ojos cerrados recibiendo el producto — cartel "Al colocar este pequeño y discreto parche en la piel" → reemplaza por gotas sublinguales.
4. 9-12s: 3D anatómico cabeza/oído con trayecto iluminado — cartel "Se activa un sistema de liberación avanzada".
5. 12-15s: portal/halo abstracto brillante — cartel "Se absorbe de forma directa a través de la piel" → reemplaza por "entra directo a la sangre".
6. 15-18s: corte transversal 3D del oído interno con color — cartel "Viajan de inmediato hacia la zona afectada".
7. 18-21s: streaks dorados tipo torrente sanguíneo — cartel "Sanguíneos que alimentan el oído interno" → "riego del oído" en la versión Mentra.
8. 21-24s: bandeja de avión con el producto — cartel "Al ordenar dos cajas de parches Tinicalm" (oferta 2+2).
9. 24-27s: mujer sonriente en jardín con el producto + hand-hold del parche + envase en detalle — cartels de garantía/envío gratis.
10. 27-30s: placa de cierre sobre fondo de bosque "Recupera tu silencio" + logo + checklist (garantía 30 días · 2+2 · envío gratis) + botón "MÁS INFORMACIÓN".
TEXTO: MAYÚSCULA blanca negrita, UNA o dos palabras clave resaltadas en ROJO por placa (mismo estilo que jj4 — probablemente misma producción).
CHOQUES: parche/envase del competidor visible en 3 placas · "absorción a través de la piel" y "parche" son justo lo que el guión pide reemplazar por sublingual · sirve de referencia de RITMO y estructura de placas, no de contenido literal ni de marca.
