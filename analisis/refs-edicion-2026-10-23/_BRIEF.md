# Brief — análisis de 16 referencias de EDICIÓN (23-10-2026)

Pedido de Leandro: «ANALIZÁ minuciosamente CADA UNO de estos videos: uso de subtítulos, TEXTOS EVENTUALES, INSERTS,
PLACAS, B-ROLLS, ZOOMS, FORMATOS VISUALES, APERTURAS/ANIMACIONES (incluí SIEMPRE la relación con los ESPACIOS y el
CONTEXTO), y cuáles son los CRITERIOS de los recursos de edición. Hay videos que hablan de editar con Claude: podés
interpretar cómo se hace porque ya lo hacés vos. Siempre que veas algo parecido a otro que ya viste o conocés,
preguntate: ¿EN QUÉ SE DIFERENCIAN? Es muy necesario involucrar la inteligencia de Claude: lo mecánico no interpreta.
Tené en cuenta cuando un recurso se coloca DETRÁS DE LA CABEZA.»

Vos sos el «ojo que interpreta». Las medidas mecánicas ya están hechas (TIMELINE); tu trabajo es ver, nombrar,
explicar el PORQUÉ y comparar. Sin inventar: lo que no viste, «no confirmado».

## Material (por video `vNN`; carpeta base `R` = la que te pasan en el pedido)
- `R/vNN/TIMELINE.md` — habla con tiempos (Whisper), cortes de plano, persona por tramo (pelo/ojos/mentón/hombros en
  px), zoom estimado, y TODOS los textos que el OCR leyó (t0–t1, centro x,y, alto de renglón, ancho, zona vs cabeza,
  si la voz lo dice). Lienzo 1080x1920 (el nuestro). LEELO ENTERO PRIMERO.
  ⚠ Es mecánico: el OCR junta/parte palabras y lee también texto de capturas/UI; «zona vs cabeza» usa la persona MÁS
  GRANDE (falla en split, pip o b-roll con gente); el zoom ORB se confunde con texto animado o movimiento rápido;
  «dudosos» de corte = zoom seco, flash, whip o corte suave. Confirmá con los ojos.
- `R/vNN/sheets/sNN.jpg` — 1 cuadro por segundo, 12 por hoja (6x2), con el segundo arriba de cada cuadro. Miralas
  TODAS, en tandas en paralelo (varias Read en el mismo turno).
- `TIRA` (ruta en el pedido) — cuadros densos donde 1/s no alcanza (animación de entrada, corte, zoom, detrás de la cabeza):
  `"C:/Program Files/Python312/python.exe" TIRA vNN 12.0 13.2 --fps 10` (≤12 cuadros; `--fps 30` para contar cuadros) ·
  `... --recorte 0.55-0.85` (sólo esa franja vertical, más grande, para leer estilo de letra) ·
  `... vNN 12.4 --cuadro` (un cuadro 540x960). Imprime la ruta del .jpg → Read.
  Tope: ~8 tiras por video. Elegí bien: entradas de texto eventual, 1.er cuadro de cada insert/b-roll/placa,
  saltos de zoom, cualquier sospecha de recurso detrás de la cabeza, el arranque (0-3 s).
- Al final del TIMELINE: «Tipografía por ESTILO» con RECORTES CERRADOS (.png chicos, ~50 tokens c/u) de cada estilo de
  texto. Miralos (Read en paralelo) y decidí vos la familia (el modelo local falla con texto de color o fondo movido).
- No leas el .mp4 ni los .json; no uses Gemini. Todo lo que hace falta está en TIMELINE + hojas + tiras + recortes.

## ⛔⛔ Regla de la casa (21-10): todo análisis de texto trae 5 ejes, cada uno MEDIDO — sin los 5 no se entrega
1. **APERTURAS** — tipo de entrada/salida de cada texto (corte, sube, pop, escala, fundido, máquina de escribir,
   barrido…) + curva (lineal / frena al final / rebote) + duración en CUADROS (tira a 30 fps sobre la entrada).
2. **TEMPOS** — entrada vs el ataque de SU palabra (± cuadros: tiempo de la palabra en «Habla» vs primer cuadro con
   el texto), duración en pantalla, palabras por bloque, cadencia de cambio, huecos sin texto.
3. **ESPACIO** — alto de letra (px y % del cuadro), ancho del bloque, y RELACIÓN CON LA PERSONA: dónde queda vs
   cabeza/cuello/boca/manos, si la sigue, si cambia con el encuadre o el b-roll.
4. **TIPOGRAFÍA** — del recorte cerrado: familia (o la más parecida), peso, ancho (normal/condensada), caja
   (MAYÚS/minús), interletra, interlínea, borde (grosor) / sombra (difusa o dura), color exacto aproximado.
5. **CONTEXTO CON EL AUDIO/GUIÓN** (el más importante) — qué palabra se destaca y POR QUÉ (gancho, cifra, objeción,
   producto, CTA, emoción), qué se escribe vs qué se dice (literal, resumen, palabra suelta), qué pasa en las pausas,
   cómo acompaña la intención de cada bloque. Tabla por tramo: tiempo · lo que se DICE · lo que se LEE · apertura ·
   posición vs persona · por qué.
Para el subtítulo corriente: medí 3 ejemplos (inicio, medio, final) en vez de todos; para cada texto eventual y cada
cartel, todos.

## Vocabulario de la casa (usalo para nombrar; si algo NO entra en ninguno → «NUEVO: <nombre descriptivo>»)
- **3 clases de texto** (no se mezclan): **SUBTÍTULO** = lo que se dice, corre todo el video con UN estilo ·
  **CARTEL** (= texto en pantalla) = FIJO, no sigue la voz, con o sin caja · **TEXTO EVENTUAL** = aparece SÓLO un
  momento para dar ÉNFASIS a una palabra/frase clave que se está diciendo; ROMPE el estilo del sub (tipografía,
  tamaño, color, posición, apertura), lo reemplaza un instante y vuelve el sub; puede resumir. Vara: ¿fijo, no sigue
  la voz? → cartel · ¿énfasis puntual de lo dicho? → eventual.
- **Modo del sub**: 2 RENGLONES · 1 RENGLÓN · PALABRA POR ENCUADRE. **Animación del sub**: REVELA (palabras aparecen
  al decirse, con opacidad) · REVELA SECO (entran duras) · KARAOKE (frase entera, la dicha se pinta) · K-BOLD (caja de
  color detrás de la dicha) · POP · SECO · APERTURA que sube. **Tamaño**: SUB GRANDE ≈ 85 px de altura de letra ·
  SUB CHICO ≈ 63 px (lienzo 1920). Retoques: palabra en color de acento, sombra, contorno, mayúsculas, interletrado.
- **Cartel**: con caja (negra, blanca, amarilla, roja, verde, lavanda, invertida) o sin caja (sombra, nube = halo
  difuso, contorno, mayúscula apretada). Variantes: DOS LETRAS (sans MAYÚS + 2.º renglón serif cursiva), palabra en
  color, bajada, flecha.
- **Placas animadas**: contador, comparación, lista/oferta, línea de tiempo, título, producto, barras, conteo.
- **Insert / formatos de imagen**: FULL (b-roll a pantalla completa) · SPLIT (pantalla dividida) · VENTANA (recuadro
  sobre el a-roll) · FLOTANTE · PIP (persona chica sobre otro fondo) · CROMA (persona recortada sobre fondo) · MARCO ·
  REDONDO. Cómo entra: corte seco · luz · whip · asienta (escala que se acomoda) · cortina · pop · golpe.
- **Elementos**: card de comentario, cards escalonadas, captura/reseña resaltada, sticker de pregunta IG, chat,
  rótulo de día, flecha/círculo, logo.
- **Cuadro**: apertura del video (agresiva/suave/sin) · transición (corte, whip, golpe, luz) · zoom PROGRESIVO
  (lento, continuo) · PUNCH/SECO (salto de escala en un cuadro; EFÍMERO = vuelve enseguida · MANTENIDO = se queda) ·
  UNZOOM · REENCUADRE · ESCALONES.
- **Espacios**: ARRIBA (hueco entre borde superior y pelo) · CABEZA (cara/ojos/frente: nada encima) · ABAJO (debajo
  de cuello/mentón: sub pegado, insert pegado) · LADO CON AIRE · regla de cercanía (cartel → cabeza → sub → insert
  apilados, sin huecos grandes) · UNA sola zona de lectura por tramo.
- **Detrás de la cabeza** = un texto, gráfico o ventana que queda TAPADO por la persona (la silueta recortada pasa
  por delante). Señales: letras cortadas por el pelo/hombros siguiendo el contorno; si la persona se mueve, el corte
  la sigue. Decí: qué recurso, cuándo, cuánto tapa, si el recorte es limpio o con halo, y qué se gana (profundidad,
  el texto «vive» en la escena, se lee igual).

## Qué escribir — UN archivo por video: `analisis/refs-edicion-2026-10-23/vNN.md` (escribilo apenas termines ESE video)
```
# vNN — <título corto>
**De qué habla** (2-3 renglones). Si ENSEÑA edición / Claude / IA / guión: el MÉTODO que explica, en pasos
numerados, y cómo lo traduciríamos nosotros (qué herramienta nuestra lo haría).
**Formato visual**: tipo (talking head, split, pip, grabación de pantalla, faceless, mixto…) · encuadre (cuánto ocupa
la persona, dónde está la cabeza en px) · fondo · cuántos formatos distintos usa y cuándo cambia.

## Línea de tiempo de recursos
| t (s) | qué se dice | recurso (CLASE · nombre casa o NUEVO) | dónde (vs cabeza / espacio libre, px) | cómo entra/sale (apertura, duración) | por qué ahí (criterio) |
(una fila por recurso que aparece o cambia; el sub corriente NO va fila por fila: va en su sección)

## Subtítulo (los 5 ejes)
modo · animación (apertura: tipo, curva, cuadros) · tempos (entrada vs palabra ± cuadros en 3 ejemplos, palabras por
bloque, cadencia, huecos) · espacio (altura de letra px y %, ancho, posición vs cabeza: ¿pegado? ¿a cuántos px del
mentón? ¿del lado con aire?) · tipografía (del recorte: familia, peso, ancho, caja, interletra, borde/sombra, color) ·
acentos (qué palabras van en color y POR QUÉ esas) · ¿se corre, desaparece o cambia cuando entra otra cosa?

## Textos eventuales (los 5 ejes, uno por uno)
| t | se DICE | se LEE | cómo rompe el estilo del sub | apertura (tipo · curva · cuadros) | entrada vs palabra (± cuadros) · duración | posición vs persona | tipografía | por qué ahí |
+ ¿alguno detrás de la cabeza?

## Contexto con el guión (eje 5, tabla por tramo del guión: hook / desarrollo / cierre-CTA)
| tramo (t) | intención | lo que se DICE | lo que se LEE | recursos visuales | por qué funcionan juntos |

## Carteles · placas · inserts · b-roll
cada uno: t · qué es · formato (full/split/ventana/pip…) · tamaño y posición vs cabeza · cómo entra/sale · duración ·
qué palabra lo dispara · ¿ilustra literal o metáfora?

## Zooms, cortes y ritmo
duración media de plano · zooms (progresivo vs seco; efímero vs mantenido; en qué palabra caen; cuánto) ·
cambios de formato · transiciones · ¿cada cuántos segundos «pasa algo»?

## Detrás de la cabeza
qué, cuándo, cómo (o «no hay», habiendo mirado).

## Criterios que se desprenden
3-8 reglas inferidas, cada una con el momento que la prueba («en 12,4 s …»).

## Contra lo que ya tenemos
¿qué recursos ya están en el catálogo de la casa (nombre)? ¿qué es NUEVO? Para cada parecido: ¿EN QUÉ SE
DIFERENCIA del nuestro? (tamaño, posición, timing, animación, cuándo se usa).

## Dudas
lo que no se pudo confirmar.
```
Al terminar los DOS videos, `analisis/refs-edicion-2026-10-23/par-<vA>-<vB>.md` (≤25 renglones): en qué se
parecen y EN QUÉ SE DIFERENCIAN tus dos videos recurso por recurso.

## Disciplina de costo
Imágenes en tandas paralelas; nunca releer una hoja; tiras sólo donde 1/s no alcanza. Marcá la fuente de cada dato:
[medido] (TIMELINE) o [visto] (hoja/tira). Tiempos con 2 decimales. Respuesta final (a quien te lanzó): 1 renglón por
video + «hojas miradas N · tiras M» + lo más NUEVO que encontraste (≤5 viñetas). Nada más.
