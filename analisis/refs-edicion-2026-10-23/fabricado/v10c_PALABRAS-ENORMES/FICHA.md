# FICHA v10c · PALABRAS ENORMES

## Recursos independientes (se usan solos o juntos)
- **TEXTO EVENTUAL EN CONJUNTO (palabras enormes)** · serie de palabras de 1 por golpe, Fraunces 800 minúscula ~297 px (blanco / lima alternados), arriba de la cabeza (pelo−150), cada una reemplaza a la anterior y al sub con 1 cuadro vacío entre palabras, cada una con su entrada (marco con velo, desliza, pop, letras por grupos); al terminar vuelve el sub · enumeración dicha en golpes. Sin caja. ⚠ ≤1 acento (lima).
- **CORTE CON REENCUADRE ×1,0↔×1,3** · un corte seco con cambio de escala por palabra (−2/0/0/−4 cuadros de la palabra); nunca <1,0 · ritmo en la enumeración. Se usa solo.
- **SUB SECO** · Poppins SemiBold 58 px sobre el pelo · tramo que vuelve tras el conjunto.
- **Qué es**: serie de TEXTOS EVENTUALES de una palabra, enormes, una por palabra dicha; cada una reemplaza a la anterior y al sub; en cada una cae un corte con reencuadre (1,0 ↔ ×1,3); al terminar vuelve el sub.
- **Cuándo**: enumeración dicha en golpes: «melisa, ginkgo, biloba, B6…» (crudo C 21,54-23,92). Ref: «pillar, theme, topic, format».
- **Dónde**: ARRIBA de la cabeza, centro x 540, centro y = pelo del plano − 150 (310 en 1,0 / 238 en ×1,3; ref −147…−180). Sub previo sobre el pelo.
- **Tiempos** (30 fps, relativos a la palabra Whisper como en la ref): cortes −2 / 0 / 0 / −4 cuadros. «melisa» marco vacío con velo en la palabra, texto 40/85/100 % en 3 cuadros · «ginkgo» desliza desde la izquierda 8 cuadros (+1 tras el corte) · «biloba» pop de 7 cuadros 0,12→1,20→1,0 con el corte · «b6» letras por grupos 3+2 cuadros (+2 tras el corte). 1 cuadro vacío entre palabras.
- **Letra**: Fraunces 800 (opsz 144) minúscula 297 px (media medida en las 4 palabras de la ref); blanco / lima (214,230,115) / blanco / lima; sombra (blur 10, 45 %); sin caja. Sub: Poppins SemiBold 58 px SECO.
- **Cómo se hizo**: `_scripts/eventual_lote1c.py v10c` (PIL + numpy, capas por letra, esquinas en L con cv2); reusa `eventual_lote1`/`1b` (mk, place, zoom).
- **Regla/gate**: eventual que rompe el estilo del sub ✔; ≤1 acento ✔; sin caja ✔; `aroll_escala` ✔ (nunca <1,0); `cartel_contraste`: sombra sostiene lima/blanco sobre madera, sin gate real.
- **Costo**: 4 s de CPU (3,6 s de video); sin GPU.
- **Difiere de la ref**: a-roll más cerrado (cara ≈360-470 px vs 144-190); cara corrida en x sólo en el cerrado (+60 px); «ginkgo biloba» en 2 palabras; sin el plano B/N «pero… espérate»; sub copiado de otro tramo de la ref.

## G10 (23-10) · termina cuando termina de hablar
- Duración: 3,60 s -> **5,80 s**; termina con «selenio» (silencio 26,60-27,04). Script `_scripts/g10_v10c.py` (copia del anterior, sin tocar el resto).
- sub agrega «b12», «vitamina C», «y selenio».
