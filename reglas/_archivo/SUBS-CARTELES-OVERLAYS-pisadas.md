# SUBS-CARTELES-OVERLAYS — reglas PISADAS (archivo)

Sacadas por `scripts/sistema/archivar_pisadas.py`. NO son vigentes: la vigente está en `reglas/SUBS-CARTELES-OVERLAYS.md`.

### ⛔⛔⛔ Uso del espacio — la regla de la que salen las demás (Leandro 01-10, «esto es fundamental») — era la línea 187

- (PISADO 20-10 → sub sin estándar, se VARÍA por video) ⛔ **Pieza SIN b-roll → subtítulo KARAOKE, naranja (`2`) o amarillo (`1`)** (Leandro, 2026-09-27:
  *«los que no tienen b-roll quiero que sean karaoke (naranja o amarillo)»*). El karaoke es el
  estímulo que reemplaza al corte de b-roll. Alternar el color dentro de la tanda. Se declara
  `"estilo"` a nivel pieza en `_edicion.json` antes de quemar subs (si no, `qa_contraste_render` mide
  contra montserrat2). R66: c1 y c2 → naranja.

### ⛔⛔⛔ Uso del espacio — la regla de la que salen las demás (Leandro 01-10, «esto es fundamental») — era la línea 463

⛔ **PISADO el 20-10 por «SUBTÍTULO PEGADO A LA CABEZA»** (§ Uso del espacio, arriba: lado con más aire, justo debajo del cuello o justo arriba de la cabeza). Queda como historia. **SUBTÍTULO AL MEDIO (Gonza vía Leandro 05-10):** el subtítulo va SIEMPRE en la banda del MEDIO del cuadro, en vertical. Excepción: que en esa banda esté la CABEZA o el CUELLO del que habla; entonces baja al espacio libre más cercano al medio, abajo del cuello. **Pisa** «persona centrada a su tamaño → sub ABAJO (piso y≈1460)» y la lectura del encuadre que mandaba los subs arriba o abajo según el aire. Sigue rigiendo: no tapar cabeza ni cuello del que habla; sobre una persona de B-ROLL no importa; una sola zona de lectura por tramo; en pantalla dividida, sobre la costura. Los ejemplos de Gonza: (1) médico de plano medio con bata, el sub en caja sobre el pecho a media altura; (2) 3D del oído arriba y la doctora en PIP abajo, el sub blanco en el centro. Los rehooks R72/R73 entregados el 05-10 quedan como están (copian la posición del winner). ⚠ Pendiente: pasar esto al DEFAULT del motor de subs (`sub_zonas` / `mv`), para que no dependa de que el modelo se acuerde. (Leandro (corrección de Gonza) 05-10: «el subtitulo siempre al medio · para futuro los subtitulos siempre van a ir al medio siempre y cuando no haya una cabeza/cuello en medio») ⚠ PISADO 22-10 noche: zona segura fuera del sistema

### Cartel del hook: alternancia y posición fija (10-10) — era la línea 577

(PISADO 29-10 → cartel/texto estático en TODOS los videos) ⛔⛔ (20-10, Leandro — PISA como OBLIGACIÓN el «si el guión trae “Texto para hook en el video”, el cartel es ESE» del 26/28-09) El doc madre suele traer texto arriba en TODOS los guiones: eso NO obliga a poner cartel. Si un video lleva cartel lo decide la RECETA de su primer fragmento (todo lo que va antes del cuerpo), que VARÍA de un video a otro; cuando la receta lleva cartel, el texto sí es el del guión, verbatim. En la MAYORÍA de los videos el primer fragmento NO arranca en a-roll: hay muchos formatos más (b-roll, pantalla dividida, PIP, croma, gráficos). (Leandro 20-10: «No. pasa que normalmente el doc madre tiene texto arriba EN TODOS los guiones, y la idea es variar, y en su mayoría que no arranque A-ROLL teniendo un montón de formatos más.»)

### Subtítulo SIN estándar: se varía por video (20-10) — era la línea 682

⚠ PISADO 22-10 (Leandro: REVELA y REVELA SECO son DOS animaciones válidas → § Subtítulo: 7 animaciones y 2 tamaños). ⛔⛔ (21-10, Leandro) REVELA (cada palabra aparece con opacidad PROGRESIVA) NO se usa más. En su lugar va REVELA SECO: la misma mecánica (las palabras del renglón van apareciendo a medida que se dicen) pero cada palabra entra DURA/SECA, sin fundido de opacidad. Animaciones válidas del sub: APERTURA · PALABRA · REVELA SECO. (Leandro 21-10: «quiero que no hagas REVELA… lo mismo que hace REVELA pero no opacidad progresiva, sino dura/seco») (Leandro 21-10: «quiero que no hagas REVELA. quiero que hagas uno distinto que sea lo mismo que hace REVELA pero no opacidad progresiva, sino dura/seco.»)

### Cartel del hook: fs 70 fijo (20-10) — ⚠ PISADO 22-10 → § CARTEL por caracteres (75 % del ancho) — era la línea 714

(PISADO 22-10 → sin fases: largo se reescribe) ⛔⛔ (21-10, Leandro) NINGÚN CARTEL de 4 renglones o más: TOPE 3 renglones (todos los videos). PISA el «más renglones si no entra» del cartel ≥ sub (21-10). Si con la letra ≥ sub el texto no entra en 3 renglones, NO se achica la letra ni se ensancha sobre la cara: se parte en FASES de ≤3 renglones (idealmente 2) que se reemplazan a la misma altura, cada una con su lectura mínima (pregunta 33 abierta para el caso que tapa la cara). Gate: `cartel_max_renglones` (cuenta los renglones REALES del cartel quemado, no los del texto). (Leandro 21-10: «ningun cartel debe ser de 4 renglones») (Leandro 21-10: «ningun cartel debe ser de 4 renglones»)
