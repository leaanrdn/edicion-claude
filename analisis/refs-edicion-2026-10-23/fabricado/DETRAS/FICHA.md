# DETRAS — rótulo en 3 renglones detrás de la silueta

## Recursos independientes (se usan solos o juntos)
- **TEXTO DETRÁS DE LA CABEZA** · «PITIDO» (6 caracteres, 1 renglón, 88 % del ancho, fila sobre los ojos, ~74 % visible) entre el fondo y la persona recortada, entra con la palabra (fundido lineal 7 cuadros, −2 cuadros) · palabra clave de la frase. Requiere recorte de persona; regla ≤8 caracteres detrás.
- **FONDO OSCURECIDO** · zoom-out ×1,52→1,0 en 3 cuadros + fondo oscuro seco (hasta el final) · dar contraste al texto detrás. ⚠ choca con: la casa prohíbe oscurecer el fondo sin motivo (acá es el recurso).
- **SUB PALABRA POR ENCUADRE** · Poppins Bold 54 blanco, SECO 1 cuadro antes de la voz, debajo · mientras vive el rótulo. ⚠ una sola lectura (convive, como la ref).
- **Qué es:** rótulo gigante MAYÚS que pasa por DETRÁS del pelo/cabeza (capas fondo oscurecido → texto → persona recortada), con sub palabra por encuadre debajo.
- **Cuándo:** la frase clave del guión («escuchar el pitido en el oído»), entra con «escuchar» (6,64 s medido con Whisper sobre la voz del tramo).
- **Dónde:** renglones centrados en x=540 a pelo+146/+348/+523 px (419/621/796); anchos 98/96/98 % del lienzo; pelo en y=273; sub y=1099 (pelo+826).
- **Tiempos:** entra en el cuadro de «escuchar» (0 cuadros), fundido gris→blanco 6 cuadros (smoothstep), vida 1,16 s, salida seca (la ref corta de composición). El sub entra +2 cuadros tras cada palabra, seco.
- **Letra:** Inter ExtraBold (wght 800), 187/217/190 px, gris-blanco (236) con alfa 0,35→0,92, sombra 14 px/0,35. Sub Poppins Bold 54 px blanco, sombra 10 px.
- **Cómo se hizo:** `_scripts/replica.py detras` (PIL + OpenCV cuadro a cuadro, ffmpeg por pipe) sobre `video_concat.mp4` + `video_concat_alfa.mp4` (recorte ya hecho). Composición: `bg*0,4 + texto`, luego `*(1-m) + original*m`.
- **Gates que toca:** `aroll_escala` (OK: escala 1,0); `sub_vs_cabeza_pip`/una sola lectura (el sub sigue debajo mientras vive el rótulo: la ref también); `cartel_contraste` (gris-blanco sobre fondo ×0,4 ≥ 4,5); `cartel_hook_una_altura` NO aplica (rótulo de 3 renglones, choque declarado). La casa prohíbe fondo oscurecido sin motivo: acá es el recurso.
- **Costo:** 16 s CPU (91 cuadros); recorte ya existía (0 GPU).
- **Difiere de la ref:** renglones al 98 % en vez de 88/80/86 (con cabeza más angosta de la ref el pelo nos tapaba la palabra clave «PITIDO»); frase propia; fondo propio (madera).
- **G4 (23-10):** rehecha a 30 fps: zoom-out ×1,52→1,0 en 3 cuadros + fondo oscuro seco (p30 59), fundido LINEAL 7 cuadros, sub SECO 1 cuadro antes de la voz, «EL PITIDO» fuera de la cabeza (renglones 1-2 encima, 3.º detrás). Script `g4_detras.py`; detalle en ESPEC.

## G10 (23-10) · termina cuando termina de hablar
- Duración: 3,03 (sin cambio) s -> **3,03 s**; termina con «oído». Script `_scripts/g10_detras.py` (copia del anterior, sin tocar el resto).
- REGLA 23-10: «ESCUCHAR / EL PITIDO / EN EL OÍDO» (8/9/10) -> «PITIDO» (6 caracteres, 1 renglón, ancho 88 %, fila a -0,55 anchos de cara sobre los ojos, 74 % visible); entra con «pitido» (-2 cuadros, fundido lineal 7 cuadros); el fondo oscuro sigue hasta el final.
