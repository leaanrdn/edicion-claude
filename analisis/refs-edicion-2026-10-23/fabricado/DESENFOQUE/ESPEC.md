# ESPEC DESENFOQUE — ref v13 10,73-13,47 (revisión a fondo G5, 23-10). Scripts `_scripts/g5_desenfoque.py`, `g5_card_track.py`, `g5_ramp.py`, `g5_cam.py`
## § Cuadro a cuadro (ref, 30 fps)
- 10,73 corte seco a la persona. Cámara: ORB escala 1,000 en todo el tramo (sin zoom ni reencuadre; sólo deriva de mano ≤19 px). La «cara que crece» del detector es ruido.
- Eventual 1, PALABRA POR PALABRA, cada una se funde EN SU LUGAR (REVELA por palabra) en 4 cuadros, opacidad .25/.5/.8/1, sin mover ni desenfocar; +1 cuadro tras la voz: «PARA» 10,77 · «QUE» 10,97 · «CADA» 11,07 (renglón 1, y≈1163) · «PUBLICACIÓN» 11,30 (renglón 2, y≈1290). Bebas-condensada bold blanca, cap ≈105, sombra suave. Sale de golpe en 11,70.
- 11,05-11,17 rampa de desenfoque+oscurecido: 4 cuadros, smoothstep (luz 153->93 = ×0,61; 143,5/124/103,5/93). Persona incluida, el texto queda nítido.
- 11,07 asoma la VENTANA (reel 522 px): x fija 544, escala 1,00, SOLO sube (centro y 1026 -> 642, medido: 384/306/243/191/147/113/84/60/42/27/17/8/3/0 px, ease-out), fundido ≈6 cuadros desde .15, desenfoque 6->0; queda debajo de los textos. Contenido interno del reel (chips MALO/BUENO/VIRAL, «+90 seg») es del creador ajeno.
- Eventual 2: 11,73 «TENGA», 11,97 «TIEMPO» (palabra por palabra, mismo 4 cuadros, y≈1163). 12,10-12,17 ÓVALO blanco que se DIBUJA en ~5 cuadros alrededor de «1.2M» (trazo ≈3 px). 
- Eventual 3: 12,30 «DE GANAR ALCANCE» línea entera: fundido ≈7 cuadros con desenfoque que se asienta + resplandor blanco que queda.
- 13,03 «ORGÁNICO» CORAL con resplandor rojo, entra desde ≈×3,2 -> ×1,2 -> ×1,04 -> ×1 en 4 cuadros con desenfoque, y≈1325, 100 % ancho, DEBAJO de la línea 3.
- 13,32 LIBERACIÓN DE GOLPE (1 cuadro: luz 93->149 y nitidez); overlays 4 cuadros más; 13,45 corte con whip (2.ª toma, no replicable).
## Tabla evento por evento (nuestro = `nuestro.mp4`, clip C)
| evento ref | nuestro | ✔/✘ |
|---|---|---|
| eventual 1 palabra por palabra 4 cuadros, en su lugar, +1 cuadro | «YA PROBARON / DE TODO», cada palabra .25/.5/.8/1, +1 cuadro tras su voz | ✔ |
| rampa 4 cuadros smoothstep ×0,61, texto nítido | N_RAMP=4, DARK .34 (×0,66), σ7; arranca el mismo cuadro que la ventana | ✔ |
| ventana sube (tabla DY medida), fundido 6, blur 6->0, bajo los textos | misma tabla, card real `comments/_sin_fondo` 760 px (horizontal, otra forma), centro y=642 | ✔ (forma ≠) |
| bloque 2 palabra por palabra, corta el 1 de golpe | «Y LES DIJERON» (1,49/1,67/1,83) | ✔ |
| óvalo dibujado 5 cuadros | óvalo alrededor de «20 años» de la card, 5 cuadros, 4 px, CORAL (card blanca: la ref lo traza blanco sobre reel oscuro) | ✔ (color adaptado) |
| línea 3 con fundido 7 + desenfoque + resplandor blanco | «QUE EL TINNITUS», 7 cuadros, blur 6->0, glow σ8 | ✔ |
| ORGÁNICO coral ×3,2->1 en 4 cuadros con blur | «NO TIENE CURA» coral, mismos 4 pasos ×3,2/1,2/1,04/1, 98 % ancho, y=1325 | ✔ |
| liberación en 1 cuadro, overlays +4, corte | liberación en 3,50, overlays se van en 3,63 (corte). **Whip a 2.ª toma: no hay**. Antes era rampa de 5: corregido | ✔ / whip ✘ declarado |
| chips del reel, «1.2M» | contenido del reel ajeno: no se inventa | ✘ declarado |
| cámara sin zoom | sin zoom | ✔ |
Fin: la muestra sigue hasta el fin de la frase del clip C (5,12 s, «cura no hay»), fade de audio 80 ms, sin cuadro congelado.
