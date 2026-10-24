# Prompts de ejemplo · OMNI 4 s · frame inicial · Ingredients · imágenes del lugar

Son los ejemplos que te pasé en el chat el 21-10, juntos y listos para copiar. Cada prompt va dos veces: arriba, para leerlo; abajo, en un solo renglón chico, para copiarlo con triple clic. **Naranja = Nanobanana Pro · morado = Veo 3.1 (Ingredients) · gris = OMNI.**

Todavía son EJEMPLOS: los documentos de b-roll de H36, H45, H46 y H49 se rehacen en el formato que elijas.

## 1 · OMNI de 4 s (un solo prompt de imagen y video, 2 planos de 2 s)

Cada clip te da 2 b-rolls. Siempre: 2 planos con corte duro, en inglés · la persona descrita entera en cada plano (edad, «argentine», ropa) para que no cambie · cámara fija (UGC) · una sola acción por plano · cierre «Silent b-roll…» · sin «no text» cuando sale el producto.

### Ejemplo 1 · acting · H36 «en tu casa nadie te cree»

OMNI · acting

```
UGC iPhone footage, vertical 9:16. 2 shots and hard cuts. SHOT 1 (0-2 s): close-up of the hands of an Argentine woman, 60 years old, blue sweater, setting a plate on the family dinner table, warm evening light. HARD CUT. SHOT 2 (2-4 s): the same Argentine woman, 60 years old, same blue sweater, seated at the table while her family laughs around her; she looks down and presses her left ear. Static camera. Silent b-roll, no dialogue, no text, no ui.
```

### Ejemplo 2 · acting · H36 «cuando volvés del trabajo»

OMNI · acting

```
UGC iPhone footage, vertical 9:16. 2 shots and hard cuts. SHOT 1 (0-2 s): an Argentine man, 50 years old, gray work shirt, opens his front door and drops his keys in a bowl, dim hallway light. HARD CUT. SHOT 2 (2-4 s): the same Argentine man, 50 years old, same gray shirt, sits on the edge of his sofa, eyes closed, rubbing his temple in the quiet living room. Static camera. Silent b-roll, no dialogue, no text, no ui.
```

### Ejemplo 3 · producto (sin «no text», porque sale Mentra)

OMNI · producto (con la foto del frasco Mentra de referencia)

```
UGC iPhone footage, vertical 9:16. 2 shots and hard cuts. SHOT 1 (0-2 s): close-up of the hands of an Argentine woman, 65 years old, beige cardigan, taking the closed Mentra dropper bottle from the reference image out of her handbag, soft morning light. HARD CUT. SHOT 2 (2-4 s): close-up of the same woman's hands, same beige cardigan, placing the closed Mentra dropper bottle on her nightstand next to her reading glasses. Static camera. Silent b-roll, no dialogue, no ui.
```

## 2 · Frame inicial (Nanobanana Pro) + Ingredients (Veo 3.1)

**Cómo se escribe un prompt de Ingredients** (guía oficial de Google para Veo 3.1):

- **Referencias:** hasta 3 imágenes (personaje, objeto, lugar o estilo). El prompt las nombra al principio: «Using the provided images for…».
- **Qué describir:** la imagen ya define cómo se ve cada cosa; el prompt describe la ACCIÓN y el PLANO, no la apariencia.
- **2 planos en una generación:** con tiempos `[00:00-00:02] … [00:02-00:04]` (equivale a los «2 shots and hard cuts» del OMNI).
- **Orden de cada plano:** cámara y plano → sujeto → acción → lugar → estilo y luz.

### Ejemplo 1 · acting · H36 «en tu casa nadie te cree»

① Frame inicial · Nanobanana Pro

```
ugc, iphone shot. Plano medio cerrado de una mujer argentina de unos 60 años con un suéter azul, sentada en la mesa de una cena familiar, con la mano apoyada en la oreja izquierda y la mirada baja; su cara y su mano ocupan más de la mitad del cuadro. De fondo, su familia riendo, desenfocada, luz cálida de noche. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

② Ingredients · Veo 3.1 · ingredientes: el frame ① (+ el lugar de la sección 3)

```
Using the provided image for the woman and the dining room, create a 4-second UGC iPhone sequence with a hard cut, static camera. [00:00-00:02] Close-up of the woman's hands setting a plate on the family dinner table, warm evening light, relatives' arms moving in the soft-focus background. [00:02-00:04] Medium close-up of the same woman, same blue sweater, seated at the table while her family laughs around her; she looks down and presses her palm against her left ear. Realistic, natural home lighting. No dialogue, no music, no text, no ui.
```

### Ejemplo 2 · producto

① Frame inicial · Nanobanana Pro · con la foto del frasco Mentra de referencia, sin «no text» (el frasco tiene etiqueta)

```
ugc, iphone shot. Plano cerrado de las manos de una mujer argentina de unos 65 años con un saco de lana beige, sacando el gotero cerrado de Mentra de la imagen de referencia de su cartera; las manos y el frasco ocupan más de la mitad del cuadro. De fondo, un dormitorio luminoso desenfocado, luz suave de mañana. Vertical 9:16, cuadro completo. no ui. no blur.
```

② Ingredients · Veo 3.1 · ingredientes: el frame ① + la foto del frasco Mentra (+ el lugar de la sección 3)

```
Using the provided images for the woman's hands and the Mentra dropper bottle, create a 4-second UGC iPhone sequence with a hard cut, static camera. [00:00-00:02] Close-up of the woman's hands, beige wool cardigan, taking the closed Mentra dropper bottle out of her handbag, soft morning light. [00:02-00:04] Close-up of the same hands placing the closed Mentra dropper bottle on her nightstand next to her reading glasses, the label facing the camera. Realistic, natural light. No dialogue, no music, no ui.
```

- **Duración:** si Flow no deja elegir 4 s en Ingredients (puede dar sólo 8 s), generá 8 s igual: los dos planos van en 0-4 s y en edición se usa sólo eso.
- **Audio:** Ingredients genera audio; el «No dialogue, no music» es para que no invente voces. En edición el b-roll va sin sonido igual.
- **Aviso:** sale de la guía, no está probado en Flow. Si el corte duro no sale limpio con los tiempos, probá el mismo prompt con «2 shots and hard cuts» en lugar de los tiempos.

## 3 · Imágenes necesarias para Ingredients: el LUGAR (3.er ingrediente)

Persona y frasco ya son los otros ingredientes; falta el lugar. Va vacío y nítido (así Veo pone ahí a la persona y al frasco), con lugar libre en primer plano donde pasa la acción, y con la MISMA luz que el frame inicial.

### Ejemplo 1 · la cena familiar (lugar = el comedor)

Lugar · Nanobanana Pro

```
ugc, iphone shot. Comedor de una casa argentina de clase media a la noche, mesa de madera puesta para una cena familiar: platos blancos, vasos, una fuente con comida casera y una panera en el centro, sillas alrededor, sin personas. Luz cálida de una lámpara colgante sobre la mesa, el resto del ambiente en penumbra suave. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### Ejemplo 2 · el producto (lugar = la mesa de luz)

Lugar · Nanobanana Pro

```
ugc, iphone shot. Mesa de luz de madera clara al lado de una cama con sábanas blancas en un dormitorio argentino luminoso, encima unos anteojos de lectura plegados y una lámpara apagada, con espacio libre en primer plano para apoyar un objeto, sin personas. Luz suave de mañana entrando por una ventana a un costado. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### Ejemplo 2 sin la persona · el 3.er ingrediente puede ser la cartera

Objeto · Nanobanana Pro

```
ugc, iphone shot. Cartera de cuero marrón de mujer abierta sobre una cama con sábanas blancas, se ven adentro una billetera y unas llaves, con lugar libre en la abertura, sin personas. Luz suave de mañana. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

## Fuentes

- Ultimate prompting guide for Veo 3.1 (Google Cloud): https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1
- How to Use Veo 3.1 Ingredients to Video (Atlas Cloud): https://www.atlascloud.ai/blog/guides/how-to-use-veo-3-1-ingredients-to-video-transforming-static-photos-into-cinematic-ai-clips
- Google Veo 3.1 Video Prompt Guide (Akool): https://akool.com/blog-posts/google-veo-3-1-video-prompt-guide
