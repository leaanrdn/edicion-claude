# H79 c7 (ref glov2) — a-roll y edición

PLANO FUERA: glov2 plano 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 — es nuestro a-roll (cada plano = UN personaje animado que habla en cuadro; en nuestro spec cada bloque trae su imagen madre y su voz: HINCHAZÓN, TÉ DE MANZANILLA, LAXANTE, PROBIÓTICO, AGUA CON LIMÓN, ACHICORIA, ANÍS, REGALIZ, BERBERINA, QUERCETINA+RESVERATROL, EMMA / EMMALINK).
PLANO FUERA: glov2 plano 2 — no es a-roll: es el villano hablando OFF mientras se ve a su víctima; tiene entrada en broll-c7.json (P02).
(Todos los planos de la ref salen marcados «broll / render_3d»: el detector no ve boca humana. Mirados los 12 cuadros: en cada uno hay un personaje con ojos y boca al frente hablando, salvo P02.)

## Pieza: ANIMADA con personajes que hablan (no hay persona realista)
- Estilo: 3D Pixar, ojos grandes, escenario = intestino por dentro (en la ref, el cuero cabelludo con folículos como columnas). Un personaje por frase, corte cada 5-10 s. Cámara baja a la altura del personaje, fondo desenfocado con profundidad, luz cálida dorada.
- Los 12 personajes de la ref y su equivalente (imágenes ya en el spec, `imagenes` de la pieza 7):
  P01 DHT (esfera marrón con átomos, cara de canchero) → HINCHAZÓN (burbuja gris verdosa, villano) [HOOK, DOLOR 1/5]
  P03 biotina (cristal) → TÉ DE MANZANILLA · P04 romero (hojitas) con el villano atrás → LAXANTE · P05 gota azul con humo → PROBIÓTICO · P06 bolita marrón asustada → AGUA CON LIMÓN
  P08 fruta amarilla → ACHICORIA · P07 dos frutas verdes con DHT en medio → ANÍS · P09 tres personajes juntos con destello → REGALIZ/BERBERINA y dúo QUERCETINA+RESVERATROL
  P10 envase con cara y bracitos junto a un chorro dorado → FRASCO EMMA · P11 = MISMO CLIP que P10 (mismo_clip, sin espejo) → no se genera dos veces · P12 envase más grande con sticker «2+1 FREE» y flecha → EMMA LINK.
- Choque de conteo: la ref tiene 12 planos y nuestro guión 14 bloques (HOOK y DOLOR 1/5 comparten HINCHAZÓN; PRUEBA SOCIAL 1/2 y 2/2 comparten Emma). Se resuelve con el `mapa` del spec; no hace falta imagen nueva.

## PROMPT AVATAR
AVATAR: ninguno nuevo. Narrador = voces del spec (`voces`), no sale ninguna persona en cuadro. Prompts de personajes: ver `imagenes` del creativo "7" en `_bloques-h79.json` (todos «Render 3d … perfect lipsync. no text.»). Sin OBJETO EN MANO: el frasco Emma es el personaje, no se sostiene.

## Edición de la ref
- Subtítulo: caja-less, blanco grueso con contorno negro, palabra clave en amarillo, 2-4 palabras por vez, sobre el tercio inferior (≈ y 1370 de 1920); es el sub de casa, no se copia.
- Oferta (P12): sticker redondo rosa-naranja arriba a la derecha «2+1 FREE» → «2x1» (y «60 DÍAS DE GARANTÍA» como segundo sticker redondo, mismo lugar, sucesivos); flecha blanca curva abajo a la izquierda apuntando al personaje → flecha «↓ TOCÁ ABAJO ↓» según casa; texto «BUY 2 GET 1 FREE SALE» de la ref NO va (se traduce al sticker «2x1»). Sin nombrar país ni precios.
- Whip zoom a los ~2 s (mencionado en la guía E07), cortes secos entre personajes, música suave de fondo. Endcard: no hay; si el sistema pide una, RECICLADA.

## CHOQUES
1. La ref reusa el clip de P10 en P11 (mismo_clip): se copia; PRUEBA SOCIAL 1/2 y 2/2 usan la misma imagen de Emma y el mismo clip base del spec.
2. Ref con envase de marca GLOV con texto «PUMPKIN SEED OIL» → el frasco Emma lleva su etiqueta real (foto oficial `productoEmma.png`), el prompt del spec no pide texto.
3. P02 es plano de víctima con el villano en OFF: lo cubrimos con UN b-roll (intestino triste) de ≤ 4 s sobre HINCHAZÓN en DOLOR 1/5; en el spec dice «sin b-roll que tape su lipsync»: el corte es sólo cobertura corta, el coordinador puede descartarlo si prefiere el a-roll puro.
4. Detector: espacios E1-E4 son todos «intestino» con distinto personaje; no se usan como espacio común (3D sin personas, `lugar` único «dentro de un intestino por dentro»).
