# DESENFOQUE — el fondo se desenfoca y oscurece al entrar una ventana grande

## Recursos independientes (se usan solos o juntos)
- **DESENFOQUE+OSCURECIDO DE FONDO** · el a-roll (persona incluida) se desenfoca σ7 y oscurece ×0,66 en rampa de 4 cuadros y se suelta de golpe en 1 cuadro · mientras vive una ventana/card grande que hay que leer. ⚠ choca con: la casa no oscurece/desenfoca el a-roll como recurso permanente.
- **VENTANA QUE SUBE** · card real de comentario 760 px que sube 600 px en 16 cuadros (ease-out, tabla medida), fundido 6 y blur 6→0, queda bajo los textos · mostrar un comentario/captura. Sirve sin el desenfoque (con card de comentario normal).
- **TEXTO EVENTUAL EN CONJUNTO (palabra por palabra)** · Bebas 150 px blanco condensado, cada palabra se funde EN SU LUGAR (.25/.5/.8/1 en 4 cuadros, +1 tras la voz), bloques que se cortan de golpe, línea 3 con fundido 7 + resplandor; sin caja; uno por encuadre · frase corta con remate.
- **CLAVE CORAL GRANDE** · palabra clave 238 px coral con resplandor que entra ×3,2→1 en 4 cuadros con blur y se asienta debajo de los eventuales · remate de la frase. ⚠ ≤1 acento (coral: ok).
- **ÓVALO DIBUJADO** · trazo coral 4 px que se dibuja en 5 cuadros alrededor de un dato de la card · señalar una cifra. Solo.
- **Qué es:** el a-roll se desenfoca (σ7) y oscurece (×0,66) en 4 cuadros mientras vive la ventana; los textos eventuales condensados se funden palabra por palabra EN SU LUGAR; la clave coral entra grande y se asienta; todo se suelta de golpe.
- **Cuándo:** la ventana asoma en «probaron» (crudo 02 del clip C, 7,64 s): «ya probaron de todo y les dijeron que el tinnitus no tiene cura».
- **Dónde:** card real 760 px, centro x 540, y final 642 (sobre la cabeza desenfocada); eventuales en el torso y=1163/1287; clave y=1325 al 98 % del ancho.
- **Tiempos:** rampa 4 cuadros desde la palabra; ventana sube 600 px con la tabla medida (16 cuadros), fundido 6; palabras .25/.5/.8/1 en 4 cuadros +1 tras la voz; óvalo 5 cuadros; clave ×3,2->1 en 4; liberación en 1 cuadro (3,50).
- **Letra:** Bebas Neue 150 px (cap 105) blanco, sombra 10 px/0,7; clave 238 px coral (255,92,92) + resplandor σ20; óvalo CORAL 4 px.
- **Cómo se hizo:** `_scripts/g5_desenfoque.py` (prof_lib + tabla de `g5_card_track.py`; nitidez/luz de `g5_ramp.py`; cámara con `g5_cam.py`).
- **Gates que toca:** `aroll_escala` OK; sin sub corriente; eventuales sin caja; la casa prohíbe oscurecer/desenfocar el a-roll como recurso permanente: acá es el recurso (choque declarado); ≤1 acento = coral.
- **Costo:** 28 s CPU, 0 GPU.
- **Difiere de la ref:** card de comentario horizontal real (la ref un reel 9:16 con chips y «1.2M»); óvalo alrededor de «20 años»; sin whip final (no hay 2.ª toma).
