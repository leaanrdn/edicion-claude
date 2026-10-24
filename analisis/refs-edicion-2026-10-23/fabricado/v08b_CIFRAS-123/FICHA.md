# FICHA v08b · CIFRAS «1 2 3» detrás de la cabeza

## Recursos independientes (se usan solos o juntos)
- **CIFRAS GIGANTES «1 2 3» DETRÁS** · tres cifras serif (cap 27,5 % del alto, apretadas) que caen girando con 0,15 s de diferencia (ease-out-back 7 cuadros, giro −28°→0); el «2» (verde) queda ~47 % visible tras la cabeza · enumeración anunciada («tres razones»). Requiere recorte de persona. ⚠ ≤1 acento (verde: único).
- **TEXTO EVENTUAL EN CONJUNTO (etiqueta)** · «LA TELE PRENDIDA» palabra por palabra, Inter 700, DELANTE de la persona sobre el torso (y 1250); uno por encuadre · rotular lo enumerado. Independiente de las cifras.
- **Qué es:** tres cifras serif gigantes que caen girando con 0,15 s de diferencia; el «2» (verde) queda a medias tras la cabeza.
- **Cuándo:** una enumeración que se anuncia («tres razones» en la ref). En A no hay lista: el gatillo es «entre» (1,48 s), declarado.
- **Dónde:** baseline y=371 (pelo y=291 +80), cap 286 px, x=200/540/880. La cabeza tapa el 2.
- **Tiempos:** «1» a 1,48-0,07 s, «2» +0,15, «3» +0,30; caída ease-out-back 7 cuadros, giro -28° → 0, fundido 3 cuadros; salen a 3,55 s (4 cuadros). Etiqueta «TELE → TELE PRENDIDA» palabra por palabra.
- **Letra:** Instrument Serif Regular, crema #F3ECE0 (el 2 verde #2F6E4E), sombra 22 px/0,5. Etiqueta Inter 700 44 px.
- **Cómo se hizo:** `_scripts/lote4.py v08b` (`Line` por letra + `xf` rotación/escala + persona delante).
- **Regla/gate que toca:** `broll_vs_reglas` n/a; ≤1 acento de color (verde: único); una sola lectura por tramo (sub y etiqueta son capas distintas: la etiqueta es eventual arriba).
- **Costo:** 26 s CPU, 0 GPU.
- **Diferencia con la ref:** cifras 14,9 % vs 21-24 % de alto (hueco); «2» 61 % visible (ref: parte verde tapada); sin interletra +15 % en la etiqueta; la enumeración no es real en A (declarado).

## G10 (23-10) · termina cuando termina de hablar
- Duración: 3,00 s -> **3,40 s**; termina con «mirando» (silencio 4,20-4,32). Script `_scripts/g10_v08b.py` (copia del anterior, sin tocar el resto).
- CIFRAS rehechas: cap 27,5 % del alto (521 px, ref 340/1280 = 26,6 %), APRETADAS (huecos 93/61 px = 0,18/0,12 cap, ref 60/40 px de 340), centros a 0,59 cap, DETRÁS de la cabeza (visible «1» 100 %, «2» 47 %, «3» 92 %; ref «2» ≈60-65 %: nuestra cabeza es más alta y ancha). Se quita el tope «hueco sobre el pelo». Eventual «LA TELE PRENDIDA» pasa delante de la persona sobre el torso (y 1250).

## G12 (23-10) · fin de ORACIÓN + revisión del coordinador
- Fin en ORACIÓN (Whisper medium sobre nuestro.mp4): termina en «...el pitido en el oído». 3,40 -> 7,20 s; las cifras + el eventual viven ~3 s y salen SECOS en 4,40; sub karaoke extendido. Script `g12_v08b.py`.

## G13 (23-10) · revisión del coordinador
- Cifras enteras: cuerpo achicado de 528 a 377 px de cap (19,6 % del alto) para cumplir las dos reglas a la vez (≥ 24 px al techo y cabeza tapando ≤ 1/3 de abajo): base = pelo (285) + cap/3 (125) = 410; tope de la cifra = 33 px al techo. Cabeza tapa 125 px de 377 = 33 % de la altura (visible medio por cifra 0,99 / 0,57 / 0,87: el «2» pierde más área porque su base es ancha y el pelo ocupa el centro). Tinta 1: x256-377, 2: x445-632, 3: x675-842.
- Contraste: verde (31,64,50) → (8,26,17) «casi negro». WCAG medido sobre el fondo real (madera, píxel a píxel bajo la tinta visible): p10 ≥ 4,88, mediana ≥ 5,91 (antes 3,1 / 4,1). Sólo el 1 % más brillante (el foco de la lámpara bajo el «1») baja a 1,9. Script `g13_v08b.py`.
