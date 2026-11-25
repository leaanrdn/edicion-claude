# PROMPTS-E-IMAGENES — reglas PISADAS (archivo)

Sacadas por `scripts/sistema/archivar_pisadas.py`. NO son vigentes: la vigente está en `reglas/PROMPTS-E-IMAGENES.md`.

### PDF de producción: prompts COPIABLES (19-10) — era la línea 704

⚠ PISADA 03-11 en lo del prefijo (Leandro: b-roll REALISTA siempre con «ugc, iphone shot.» o similar → § 03-11 «B-roll realista»). ⛔⛔ (19-10, Leandro, H39 chat 11) Prompts de IMAGEN para INSERT y B-ROLL que genera Leandro: SÓLO LO QUE SE DEBE VER — los elementos que hay en el cuadro y cómo se relacionan entre sí (p. ej. «Una oreja en el centro. La mano de una mujer argentina de 45 años la tapa. Ella está acostada, despierta, con cara de cansancio.»). ~~SIN «ugc, iphone shot»~~ (PISADO 03-11), sin estilo de cámara ni muletillas, sin describir el fondo (ni paredes, ni luz de ventana, ni mar y arena, ni muebles); a lo sumo UNA palabra de lugar si la frase la necesita («de noche», «en una reposera»). (Leandro 19-10, 2.º mensaje: «unicamente poniendo lo que se debe ver. sin "ugc iphone shot" ni nada de más. solo viendo los elementos que hay y como se relaciona») · ❓ pendiente de Leandro: si se sacan también «no text» (choca con «b-roll sin texto en pantalla» 12-10) y «Vertical 9:16». Pendiente de Leandro: si vale también para los prompts del AVATAR (choca con «el fondo es un lugar, no un vacío» 20-08 y «misma persona, otro fondo → se describe» 27-09). (Leandro 19-10: «las imagenes que sean sencillas. no describir fondos») (Leandro 19-10: «las imagenes que sean sencillas. no describir fondos»)

### PROMPTS E IMAGENES — era la línea 225

- (PISADO 08-10, quitada) ~~**⛔ NINGUNA ESCENA SE AMBIENTA DE NOCHE**~~ (Leandro, 2026-08-18 — *«prohibido guiones en la
  noche»*; QUITADA 08-10). Valía para el a-roll y para todo b-roll de escena real: fuera el dormitorio de noche,
  la cocina de madrugada, la mesa de luz con velador, «a oscuras». **Lo nocturno se CUENTA, no se
  filma** — el avatar habla desde el DESPUÉS y describe lo que le pasaba de noche; el guión no
  cambia una palabra, cambia la luz. Una escena oscura da imagen sucia, ruidosa y con la cara mal
  iluminada, que es lo contrario del UGC que funciona, y encima obliga a fabricar un momento que
  ninguna pieza necesita.
  ⚠ **El 3D queda EXENTO**: *«penumbra y dorado»* es el estilo **3D CINEMATIC GOLDEN** (un render
  sobre fondo oscuro), no una escena nocturna — marcarlo rompería uno de los cuatro estilos de
  b-roll. La distinción es **escena vs. render**, no «oscuro vs. claro».
  Lo corta `qa_prompts_imagen.py`; al darlo de alta marcó 1-2 prompts por tanda en R40, R42, R43,
  R44 y el c8 de R45 (dormitorio de noche → **de día**). ⚠ El **c9 de R45 ya está filmado** con el
  escritorio de noche: si la regla aplica hacia atrás hay que regenerarlo entero.
  Memoria `prohibido-escenas-de-noche`.

### Prompts de b-roll: sin texto en pantalla (12-10) — era la línea 641

(PISADO 17-10 → los objetos también pueden ir en 3D) ~~(16-10)~~ ⛔ **ANULADA el 17-10 por la de abajo** (los objetos también pueden ir en 3D) — queda como historial: (16-10, Leandro, H30) «RENDER 3D» SÓLO para lo que pasa ADENTRO del organismo (cóclea, células ciliadas, nervio, capilares, la gota bajo la lengua, el corte del oído): lo que no se puede filmar. Un OBJETO físico ya conocido (frasco Mentra, reloj, ecualizador, hoja de ginkgo, copas, un vidrio, una oreja de afuera) NO va en render 3d: va REAL («ugc, iphone shot.», foto de producto realista). Si se quiere un look distinto del real, se CAMBIA LA REPRESENTACIÓN: radiografía (rayos X), mapa de calor / cámara térmica, resonancia, osciloscopio o pantalla de un equipo. Vale para rehooks, FOUNDER y docs de b-roll (la «lluvia de ideas» del 16-10 proponía 3D de objetos: corregido). (Leandro 16-10: «no me gusta que pongas render 3d pero de objetos físicos realistas/tangibles/ya conocidos. no es lo mismo un render 3d de representaciones de cosas dentro del organismo q cosas que ya conocemos y no es necesario hacerles 3d render. tal vez un cambio de representación como por ejemplo una vez me trajiste un xray raro de persona, o mapa de calor de algo o no se.»)
