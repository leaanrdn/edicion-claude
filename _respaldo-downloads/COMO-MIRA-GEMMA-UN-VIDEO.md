# Cómo mira Gemma un video

Explicado desde cero · qué fotos saca, cuántas, cuánto detalle ve y dónde se equivoca · 24-10-2026
(gemelo en texto de `COMO-MIRA-GEMMA-UN-VIDEO.pdf`; el PDF trae además 6 dibujos)

> **La idea en una frase:** Gemma **no ve videos**. Ve **fotos sueltas**. El sistema saca unas pocas fotos del video, se las muestra junto con una pregunta, y Gemma contesta con texto. Es como mostrarle a alguien 4 fotos de una escena y preguntarle «¿qué está pasando?».

## La respuesta corta a «¿cada cuántos cuadros mira?»

**No tiene un número fijo:** depende de para qué la estemos usando.

| Para qué se usa | Cuántas fotos mira | De qué momento |
|---|---|---|
| Describir un clip del banco de b-roll | 4 por clip, pegadas en 1 imagen | al 10, 37, 63 y 90 % del clip |
| Qué tipo de imagen es un plano de una referencia (3D, selfie, producto…) | 3 por plano | al 25, 50 y 75 % del plano |
| Quién aparece (hombre/mujer, mirada, postura) | 1 por plano | la del medio del plano |
| Qué hace la persona en el plano | 3 por plano, chiquitas | al 25, 50 y 75 % del plano |
| Si un cambio de plano dudoso es una disolvencia | 8 por cambio | de 0,2 s antes a 0,2 s después |
| Flechas y círculos dibujados | 1 por segundo | todo el video |
| Una pregunta suelta (`leer_frames.py`) | las que le pasen | lo decide quien pregunta |

Un video nuestro tiene **30 fotos por segundo**. Un b-roll de 4 s tiene 120 fotos y Gemma mira 4: **1 de cada 30**.

## 1. Primero, 6 palabras

- **Cuadro (frame):** una foto del video.
- **fps:** cuadros por segundo. Nuestros videos van a 30.
- **Plano:** un tramo sin cortes, desde que empieza una toma hasta que corta a otra.
- **ffmpeg:** el programa que saca la foto de un video en el segundo exacto que le pidas.
- **Token:** la unidad en la que lee el modelo. Una foto = 70, 140 o 280 tokens: más tokens = más detalle.
- **GPU (placa de video):** donde corre Gemma. Un programa por vez (hay un «candado»).

## 2. ¿Qué es Gemma? ¿Y quién más mira fotos?

Gemma es un modelo de Google que entiende imágenes y texto. La versión que usamos (Gemma-4-E4B) corre **en tu PC, sin internet y gratis**. Ocupa ~5,7 GB de la placa; necesita 6 GB libres.

| Quién | Dónde corre | Cuándo se usa |
|---|---|---|
| Gemma local (E4B) | tu placa de video | lo repetitivo: banco, referencias, preguntas simples (`--local`) |
| Gemini Flash | internet (Google, con tope de pedidos) | preguntas más finas; el default de `leer_frames.py` sin `--local` |
| Gemma grande (26B) | internet (Google) | respaldo cuando Gemini Flash no contesta |
| Claude | Anthropic | no mira fotos: lee sólo el texto; mira un cuadro sólo si Gemma no puede |

Si Gemini se cuelga → Gemma. Gemma local nunca salta sola a internet: si no hay lugar en la placa, lo dice y frena.

## 3. El viaje de un video hasta Gemma

1. **El video** = muchas fotos (30 por segundo).
2. **ffmpeg saca sólo algunas**, en los momentos que la tarea necesita.
3. **Las achica** a 512–540 px de ancho (el video real tiene 1080).
4. **Gemma recibe fotos + una pregunta** («¿Qué tipo de imagen es? A = render 3D, C = selfie, F = producto…»).
5. **Contesta con texto** (una letra o una ficha JSON). Se guarda en disco; a Claude le llega sólo eso.

Dato: el modelo trae un modo «video» de fábrica (32 fotos a 70 tokens). El sistema de la casa **no lo usa**: siempre saca sus propias fotos con ffmpeg.

## 4. Caso por caso

### 4.1 Banco de b-roll: 4 fotos pegadas en una
Gemma escribe la ficha del clip (qué se ve, qué acción pasa, real o 3D, si hay persona, si se ve el gotero, si es endcard, etiquetas). Saca 4 fotos al 10/37/63/90 % (clip de 4 s → 0,4 · 1,47 · 2,53 · 3,6 s; de 2 s → 0,2 · 0,73 · 1,27 · 1,8 s) y las pega en un **mosaico 2×2**: Gemma mira **una sola imagen** (280 tokens).
Por qué: con 4 sueltas la placa se llenaba (7,45 de 8,2 GB) y cada clip tardaba 273 s (07-10); con el mosaico, pico 6,3 GB y 5–30 s por clip según el motor.

### 4.2 Una referencia
Primero **otras herramientas encuentran los cortes**; después Gemma pregunta por plano:
- Tipo de imagen: 3 fotos (25/50/75 %).
- Quién aparece (sexo, mirada, postura, ánimo): 1 foto, la del medio.
- Qué hace (máx. 10 palabras): las mismas 3 fotos a 70 tokens.
- Si la persona está en un recuadro (pip), primero recorta esa parte.

### 4.3 Cambio de plano dudoso
Cortes secos, luces, barras y zooms se detectan sin Gemma. A Gemma le llegan sólo los cambios dudosos: **8 fotos** de 0,2 s antes a 0,2 s después. La 1 = plano A, la 8 = plano B; a cada una de las 6 del medio le muestra A + B + esa foto y pregunta si ve las dos mezcladas. Con esas respuestas el sistema decide si fue una disolvencia.

### 4.4 Flechas y círculos
**1 foto por segundo** de todo el video (30 s = 30 fotos), «¿hay flecha?» y «¿hay círculo?». Es lo que peor sale: queda marcado **dudoso**.

### 4.5 Pregunta suelta: `leer_frames.py`
No saca fotos: mira las que le pasan, **de a una**. Ejemplos:

| Pregunta | Fotos que se le pasan |
|---|---|
| Sexo, edad, ¿mira a cámara? (réplica) | 1 foto del medio de un plano |
| ¿Hay un plano distinto de 1-8 cuadros en la costura o es el destello? | tira de 20 cuadros seguidos (0,67 s) en grilla 10×2 |
| ¿Hay un hombre en primer plano? (pip en la cola del hook) | 3 fotos: 0,03 · 0,10 · 0,17 s tras el fin del hook |
| ¿Se lee el cartel? | 1 foto del momento del cartel |

Lo contestado se guarda en `_leer_frames.json` al lado de las fotos: no se repite.

## 5. ¿Con cuánto detalle ve cada foto?

Gemma corta la foto en **cuadraditos** (cada uno resume 48 × 48 px) y cada cuadradito es **un token**. Si la foto no entra, primero la achica.

| Nivel | La ve como (aprox.) | Se usa para |
|---|---|---|
| 70 tokens | ~300 × 530 px, miniatura | «¿qué hace la persona?» |
| 140 tokens | ~430 × 760 px | tipo de imagen con 3 fotos, sexo |
| 280 tokens | ~540 × 960 px, casi entera | foto sola, mosaico del banco, flechas, disolvencias |

El video real es 1080 × 1920: nunca lo ve en ese tamaño. **Ojo con el mosaico:** las 4 fotos comparten 280 tokens → cada una se ve como miniatura (~290 × 530 px). Alcanza para «una mujer se toca la oreja en la cocina»; no para leer un texto chico. (Tamaños = cuenta propia desde la configuración del modelo; Gemini achica a su manera.)

## 6. Cómo contesta

| Manera | Cómo funciona | Tiempo |
|---|---|---|
| Pregunta cerrada (letras) | no escribe: el sistema mira qué tan probable le parece cada letra y se queda con la más alta (guarda el %) | ~0,25–0,5 s |
| Pregunta abierta | escribe la respuesta palabra por palabra, con tope de largo | ~0,1 s por token |

Casi todo el análisis de referencias va con preguntas cerradas: 0,25–0,5 s en vez de 1,5–5 s.

## 7. Lo que Gemma NO mira

Gemma **no ve el movimiento**: lo que pasa entre una foto y la siguiente no existe para ella.

| Qué | Quién lo mide | Cuántas fotos |
|---|---|---|
| Dónde corta cada plano | detector de cortes (TransNetV2 + otras) | todo el video |
| Luz, barras, zoom | medición automática | todo el video |
| Persona, cara, si mira a cámara | YOLO + MediaPipe | 3 por segundo |
| Boca y volumen de la voz | MediaPipe + audio | 20 por segundo |
| Textos en pantalla | OCR | 2 por segundo |
| Blanco y negro | color de cada foto | 5 por segundo |

Gemma queda para «¿qué es esto?»: tipo de imagen, quién, qué hace, disolvencia, flecha.

## 8. Dónde se equivoca

| Error conocido | Qué se hace |
|---|---|
| Render 3D oscuro → «noche» (Flash no) | preguntas finas con Gemini Flash |
| Lee OTRO texto del cuadro (el afiche en vez del cartel) | preguntar por el texto concreto o mirar el OCR |
| Foto mal recortada → contesta sobre lo que ve («boca cerrada» en 16 cuadros sin boca) | revisar el recorte; la boca se mide con otra herramienta |
| Posiciones en píxeles: números que no son píxeles (escala 0-1000) | convertir ×1,08 ancho, ×1,92 alto, o medir con otra herramienta |
| «% que ocupa la persona» inconsistente | no se usa; se mide con máscara |
| «¿Real o generada?» → «generada» a personas reales | pregunta sacada |
| Pregunta que nombra otras fotos → mezcla respuestas (Gemini) | una foto por pregunta |
| Flechas y círculos | quedan «dudosos» |

## 9. Resumen

1. Gemma no ve videos: ve **fotos sueltas** que saca ffmpeg.
2. Cuántas depende de la tarea: 4 por clip del banco · 1-3 por plano · 8 por cambio dudoso · 1 por segundo para flechas.
3. Fotos a ~540 px → 70/140/280 tokens: más tokens = más detalle.
4. Banco: 4 fotos en un mosaico → rápido, pero cada una como miniatura.
5. No ve movimiento ni mide: cortes, caras, boca y textos los miden otras herramientas.
6. Corre en tu PC, gratis y sin internet; a Claude le llega sólo el texto.

Código: `scripts/verificar/leer_frames.py` · `scripts/banco/indexar_gemma_local.py` · `scripts/analisis/banco_c_aplicar.py` · `scripts/analisis/banco_c_gemma_modelo.py` · `scripts/analisis/sin_gemini.py`.
