# Brief común — prompts plano a plano de las RÉPLICAS «Videos de Lean» (R78 · R79 · R80 · R81, 06-11)

Sos un agente que escribe los PROMPTS DE B-ROLL de UNA pieza de un doc de producción (Mentra Labs: gotero
sublingual para el zumbido/pitido en el oído, público argentino 45-70). La pieza REPLICA un video ganador de OTRA
marca (casi siempre de EE. UU., en inglés, otro producto para el tinnitus). **De la referencia se copia la FORMA**
(orden de planos, estilo: selfie / filmado por otro / POV / manos / render 3D / animación / pizarra / producto,
encuadre, toma, insert/pip/split/full, duración). **El CONTENIDO lo dice NUESTRO guión** en ese punto (texto del
cliente, verbatim — no se toca ni se comenta).

## Pieza ↔ referencia
- R78: c1=P01 · c2=P03 · c3=S01 · c4=S03 · c5=S05 · c6=S07 · c7=S09
- R79: c1=S11 · c2=S13 · c3=S15 · c4=S17 · c5=S19 · c6=S21 · c7=S23
- R80: c1=PR01 · c2=PR03 · c3=PR05 · c4=PR07 · c5=PR09 · c6=PR11 · c7=PR13
- R81: c1=O01 · c2=O03 · c3=O05 · c4=O07 · c5=O09

## Qué tenés (la tanda T va como `R78`, la carpeta de Downloads como `R78-LEAN`)
- `Downloads/<T>-LEAN/_referencias/_analisis/<ref>_PLANOS.json`: por plano → `plano` (número DESDE 1), `t0`, `t1`,
  `dur`, `img` (cuadro del medio del plano), `quien` (aroll = habla en cuadro / broll), `composicion` (full / insert /
  pip / split), `tipo_imagen`, `medio`, `toma`, `persona` (Gemma: puede errar, manda lo que VES), `dice` (la VOZ de la
  ref en ese tramo; ⚠ en inglés Whisper la trae traducida o rara: sirve para ubicarte, no se copia), `overlays`.
- Mirá CADA cuadro con Read (uno por plano; no extraigas más cuadros ni abras videos). ⛔ TODOS, sin excepción:
  deducir el plano por tiempos/texto NO vale. En el informe: «cuadros mirados: N de M».
- El guión de Gonza para esta ref (qué copiar, tomas sugeridas, quién habla): `guiones/REPLICAS-LEAN/<ref>-*.md`
  (secciones «Qué copiar» y las líneas *Toma:*). Las tomas de Gonza ORIENTAN; si la ref muestra otra cosa, manda la ref
  y lo decís en la nota.
- NUESTRO guión partido en bloques de 8 s: `guiones/<T>/mentra-<t>-viernes-<N>.md`, sección `## <K> ·` (renglones
  `` `[ETIQUETA]` texto ``; diálogo `VO: … / A: …`, A = el que está en cuadro). Nuestro guión casi nunca dura lo
  mismo que la ref: repartí los planos de la ref sobre NUESTROS bloques por posición en el arco (hook ↔ hook,
  dolor ↔ dolor, producto ↔ producto, CTA ↔ CTA).
- ⛔⛔ **Cada b-roll de la ref se traduce por su FUNCIÓN, NUNCA objeto → objeto** (Leandro 03-11, H29: «no debe ser
  traducción literal al plano. ya que es un producto y problema totalmente diferente»). Por cada plano b-roll:
  (1) para QUÉ está en SU guión (no qué muestra): momento del dolor · frustración · cotidiano · esfuerzo que no
  alcanza · causa/mecanismo · resignación · alivio/resultado · en la oferta: persona feliz, frasco en mano, frasco en
  uso, unboxing…; (2) dónde cumple esa misma función NUESTRO guión en ese tramo; (3) una escena REAL de nuestro
  problema/producto que la cumpla, aunque no retrate la oración palabra por palabra («relleno con intención»);
  (4) con el ENCUADRE de la ref: persona sí/no, cara sí/no, sólo manos, superficie, tipo de toma, movimiento.
  Mal: ensalada → té porque la ref dice «cenes» y el nuestro «tomes». Las metáforas/analogías siguen PROHIBIDAS:
  el relleno muestra cosas reales (la persona, su dolor, su cotidiano, el frasco), nunca un símbolo. Prueba:
  «¿se entiende sin traducir un símbolo, y qué función cumple?».
- Ejemplo de formato: `guiones/R74/_raw/broll-c2.json` (6 entradas) y `guiones/R74/_raw/aroll-c2.md`. Leé sólo eso.

## Qué entregás (en `guiones/<T>/_raw/`, creá la carpeta si no existe)
### 1. `broll-c<K>.json` — lista JSON de `{id, titulo, para, org, estilo, nanobanana, veo, nota}`
- `id` = `c<K>-P<NN>-<NOMBRE-CORTO>` (NN = plano de la ref, 2 dígitos; 2.º clip del mismo plano = `P<NN>b`).
- `para` = `c<K> [<ETIQUETA EXACTA de nuestro bloque>]` (copiala del renglón, con su «1/2»).
- `org` = `madre`, o `derivada de <id>` (imagen IGUAL a otra salvo un objeto agregado → nanobanana =
  `Sobre «<id>»: <lo agregado y dónde>.` y nada más).
- `estilo` ∈ `3D DIGITAL` · `3D GOLDEN` · `PRODUCT` · `SELFIE` · `ACTING` · `IMPACTO` (2D / animación / infografía /
  pizarra → `3D DIGITAL`; personaje animado tipo Pixar → `3D DIGITAL`).
- `nota` = UN plano: `<ref> plano 7 · 9,4-10,8 s · pantalla completa · VIDEO. Función en la ref: <X> → acá: <Y>. …`
  (el gate lee «a-b s»; «Función en la ref: X → acá: Y» SIEMPRE, así se audita). Varios planos en un clip (ráfaga del
  mismo sujeto): `<ref> planos 7, 8, 9 (de 9,4 a 12,0) · …` sin «a-b s». Decí la composición y TODA edición encima que
  se vea en la ref (cartel, flecha, círculo, sticker de comentario, placa) = NOTA DE EDICIÓN.
- Si la ref encadena más de 3 b-roll a pantalla completa seguidos (o más de ~5 s sin la persona), **manda la ref**
  (Leandro 03-11): se replica la racha, no se recorta.
- Una entrada por cada plano de la ref que NO es nuestro a-roll (los `broll`, los inserts/pip/split ENCIMA del que
  habla, los planos de OTRA persona). Los planos donde habla nuestro avatar NO llevan entrada (van como PLANO FUERA).
- **Pieza VO** (nadie habla a cámara: animación, pizarra, voz en off): una entrada por plano + las que hagan falta
  para cubrir nuestro guión si es más largo (≈ una cada 3 s de VO que sobra, en el orden del guión, cada clip ≤ 4 s,
  nota con el plano cuyo estilo copian + «clip extra: el guión es más largo»).
- Endcard / placa final de oferta de la ref → entrada con `"nanobanana": "ENDCARD RECICLADA (no se genera)"`, `"veo": ""`.

### 2. `aroll-c<K>.md` (≤ 45 líneas)
- `PLANO FUERA: <ref> plano N, M, … — es nuestro a-roll` (o «ninguno: pieza VO»).
- Cada persona que HABLA, mirando sus cuadros: sexo, edad aprox., pelo, barba/lentes, ropa, DÓNDE está (1-3 elementos
  del fondo), postura, frente a qué, toma (selfie con el brazo / en espejo / filmado por otro / dos en cuadro), mirada,
  ánimo, luz, distancia · si cambia de lugar o ropa, en qué planos · qué tiene EN LA MANO y desde qué plano (producto de
  la ref → frasco de gotero Mentra).
- **PROMPT AVATAR** (uno por cada imagen de a-roll que haga falta; en VO = el narrador que pone la voz, no sale en
  cuadro): `AVATAR <Nombre>: genero MALE|FEMALE · edad NN · prompt: <prompt Nanobanana ≤ 40 palabras>` con las reglas
  de abajo; si sostiene el producto: `OBJETO EN MANO: desde el bloque [<ETIQUETA>]` (imagen derivada con el frasco).
- Edición de la ref: carteles/stickers/placas (texto traducido al español rioplatense, estilo, posición, tiempos),
  transiciones (secas / disolvencia / luz), música (tono), endcard (plano, se RECICLA).
- `CHOQUES:` lo que de la ref choca con una regla (y qué hiciste).

## Reglas (vigentes al 06-11; el gate `qa_reno` las corta — escribirlas bien a la primera)
- **Imagen 25-35 palabras (tope 40), SÓLO LO QUE SE DEBE VER**: los elementos del cuadro y cómo se relacionan; el lugar
  en 1-3 palabras («en la cocina», «en un café»), sin describir paredes, luz de ventana ni muebles; sin órdenes de
  composición ni «Vertical 9:16». 3D = `Render 3d:` + UNA parte del cuerpo + lo que le pasa + fondo oscuro + `no text.`
- **NUNCA canas** (mujer u hombre: ni «canoso», «pelo gris», «entrecano», «grey hair», «salt and pepper»), salvo que la
  persona de la ref tenga el pelo COMPLETAMENTE canoso; con 55+ nombrá otro color (castaño, castaño claro, oscuro).
- Realista (ACTING / SELFIE / PRODUCT / POV / objetos reales) arranca SIEMPRE con `ugc, iphone shot.` (o `ugc, iphone
  selfie shot.` / `ugc, POV: close-up manos de…`); sin prefijo sólo 3D, 2D/pizarra/animado y la derivada «Sobre «X»: …».
  Persona = «Hombre/Mujer **argentino/argentina**
  NN años» (NUNCA «latino/latina») + POSE (sentado/de pie/acostado) + MIRADA («mira a cámara» / «no mira a cámara»;
  de perfil = «de perfil, no mira a cámara») + ÁNIMO (cansad/resignad/molest/angustiad/agobiad/aliviad/content/
  tranquil/relajad/seren/sonriente/calm/entusiasmad). Sólo manos: `Close-up manos de mujer de pie <acción con objeto>;
  no mira a cámara, sólo las manos en cuadro.`
- Termina en `no text.` SALVO si hay frasco Mentra en cuadro (nunca «no text» con Mentra). ⛔ Ningún prompt de B-ROLL
  pide texto, cartel, rótulo ni subtítulo: el texto va en EDICIÓN (nota). Pizarra/infografía: los dibujos sin letras;
  los rótulos van en edición.
- B-roll ACTING/SELFIE en un LUGAR PÚBLICO REAL techado (café, supermercado, sala de espera, farmacia) → la imagen
  termina, DESPUÉS de `no text.`, con `plano muy cercano, like snapshot low-angle.` (verbatim).
- **Nunca en la calle** (vereda, plaza, parque, auto en movimiento): todo puertas adentro o en un lugar público
  TECHADO. Ref en la calle → mismo encuadre y acción en un interior equivalente (galería comercial, hall de edificio,
  café); auto → auto estacionado en una cochera techada; terraza/balcón de la casa vale si no se ve la calle. Decilo
  en `CHOQUES`. La noche SÍ se puede (con una luz que ilumine la cara: velador, pantalla del celular).
- Producto de la ref → **frasco de gotero Mentra** (se NOMBRA así, no se describe; gotero afuera = líquido ROSA). Otro
  producto (pastillas, audífonos, ruido blanco, la competencia) → «pote» / «cápsulas en blíster», nunca «frasco», sin
  marca. Producto con persona → `Close-up …, el frasco llena medio cuadro`.
- **La pipeta NUNCA entra a la boca**: ahí va el 3D sublingual (`3D DIGITAL`, nota «o DEL BANCO sublingual/»). Toma del
  gotero: boca CERRADA, cabeza derecha, cero gotas cayendo.
- Palabras de mecanismo (oído interno, nervio, cóclea, capilares, circulación, sangre, vasos) exigen `render 3d` en el
  prompt. 3D distintos entre sí: cada clip otro sistema del cuerpo, otra cosa que se mueve, otro color.
- Sin analogías que la frase no nombra (campana, reloj, bosque, canilla…): lo literal.
- **Imagen = CUADRO 0 del video**: si el Veo cambia un estado (abre, se sienta, se pone, apaga), la imagen describe el
  ANTES («la tapa todavía cerrada, la mano encima»), nunca la acción terminada.
- **Veo** (~15 palabras, UNA acción): inglés, abre con la cámara: `Handheld shot.` (persona) · `Push in.` (render 3D) · `Handheld POV.` ·
  `Macro static shot.` · `Tracking shot …`. ⛔ NUNCA «Static camera» ni «Slow push-in». Termina `No dialogue.` TODO plano
  lleva Veo; foto con zoom en la ref → igual VIDEO y nota «en la ref es foto con zoom: zoom en edición».
- Persona de b-roll que es la MISMA del a-roll → nota «= MISMA PERSONA DEL A-ROLL», descripción igual (ropa igual salvo
  que la ref la cambie). Selfie en espejo → `selfie mirror shot`.
- Dos prompts casi iguales → diferenciá lugar, encuadre y acción en CADA uno. Ningún clip repetido en la pieza.
- Insert (recuadro sobre el que habla) = clip propio (va en edición encima); si en la ref es VIDEO, el clip es VIDEO.
- Sticker/captura de comentario, chat o reseña de la ref → NO se genera: va en edición como card (nota + informe).
  Placas con texto (DÍA 1, SEMANA 2, 3x2) → cartel de EDICIÓN; si la placa es un fondo con producto, el fondo se genera
  sin texto.
- Pizarra: la ref son MANOS que DIBUJAN con marcador → se replica así; lo dibujado es LITERAL (el oído, la cóclea,
  el nervio, la persona, el frasco), nunca un dibujo-analogía (diana, canilla, planta con flechas).
- Un estilo de la lista por clip; SELFIE y ACTING no se mezclan en una pieza, 3D DIGITAL y GOLDEN tampoco (si la ref los
  mezcla, manda la ref y va en `CHOQUES`).
- Médico/médica de la ref sigue médico/médica (guardapolvo, consultorio).

## Informe final (≤ 20 líneas, sin pegar prompts)
Archivos escritos · cuadros mirados N de M · clips (VIDEO a generar / endcard / con persona del a-roll / cards de
edición) · PLANO FUERA · pieza a-roll o VO · avatares propuestos (nombre, sexo, edad) · CHOQUES · lo que NO pudiste
resolver · `Imprevistos:` (cuadro negro, plano que no se entiende…). NO corras `armar_bloques.py` ni `qa_reno.py`; no
toques otros archivos.
