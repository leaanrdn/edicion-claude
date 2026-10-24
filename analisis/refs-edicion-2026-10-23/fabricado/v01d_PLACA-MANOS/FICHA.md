# FICHA v01d · PLACA detrás de las manos

## Recursos independientes (se usan solos o juntos)
- **PLACA DETRÁS DE LAS MANOS** · placa UI (cabecera índigo + pastilla, 640×232) en el torso que sube 40 px en 7 cuadros, con la piel de las manos por DELANTE · ilustrar una palabra cuando las manos cruzan el pecho. Solo.
- **CÍRCULO ROJO A MANO ALZADA** · óvalo (220,14,19) 5-7 px que se dibuja en 0,60 s por escalones de 0,1 s, antihorario, queda ~0,57 s y sale SECO · señalar un dato dentro de una placa o card. Se usa solo sobre cualquier card.
- **SUB INTER 800 MAYÚS** · 43 px, a +95 px del mentón, no pisa la placa · tramo con placa.
- **Qué es:** placa UI en el torso con las manos de la persona POR DELANTE (la placa «vive» en la escena).
- **Cuándo:** 1-3 cuadros antes de la palabra que ilustra («dejar», 1,84 s). Sólo si las manos cruzan el pecho.
- **Dónde:** centrada, 640x232 px (59 % ancho), y 1050-1282; mentón ≈851 (≥200 px bajo el mentón; la ref ≥350: nuestro torso es corto).
- **Tiempos:** entra 1,77 s, sube 40 px en 7 cuadros (ease-out-cubic) con fundido 2 cuadros; queda hasta el final (4,7 s). Sin salida en el tramo.
- **Letra/colores:** cabecera índigo #4B4FE8, Inter 800 29 px blanco; pastilla #ECEDFC, Inter 700 30 px; sombra 14 px/0,35. Sub Inter 800 43 px MAYÚS.
- **Cómo se hizo:** `_scripts/lote4.py v01d`: capa placa sobre el cuadro, luego `delante = piel (YCrCb Cr 135-175, Cb 80-128, cierre 9 px, erosión 3) ∩ alfa de A ∩ caja de la placa` pegando el cuadro original encima.
- **Regla/gate que toca:** `parche_integridad` n/a; sub no pisa la placa; cara nunca tapada (placa bajo el mentón).
- **Costo:** 17 s CPU, 0 GPU.
- **Diferencia con la ref:** sólo la PIEL pasa delante (la manga queda detrás: no hay máscara de brazo sin GPU); sub a +95 px del mentón y no +270; placa más corta (un solo renglón de contenido).

## G10 (23-10) · termina cuando termina de hablar
- Duración: 3,60 s -> **4,48 s**; termina con «prendida» (silencio 5,46-5,60). Script `_scripts/g10_v01d.py` (copia del anterior, sin tocar el resto).
- CAPA NUEVA círculo rojo a mano alzada: ref v01 empieza 3,40 (trazo corto arriba a la derecha), se DIBUJA en 0,60 s por escalones de 0,1 s (la ref actualiza a 10 fps), sentido ANTIHORARIO (arriba hacia la izquierda, baja por la izquierda, cierra por abajo hacia la derecha), solape final de ≈37 px (óvalo abierto, espiral hacia afuera), se queda 0,57 s y sale SECO en 4,60. Bbox 172x53 px (720) = óvalo 3,2:1, color RGB(220,14,19), trazo ≈4 px (≈6 a 1080). Nuestro: alrededor de «la estás mirando» (placa fila 1), empieza 3,35 (con «la»), 0,60 s, sale 4,58; rojo (220,14,19), 5-7 px, DETRÁS de las manos (va sobre la placa).

## G12 (23-10) · fin de ORACIÓN + revisión del coordinador
- Fin en ORACIÓN (Whisper medium sobre nuestro.mp4): termina en «...el pitido en el oído». 4,48 -> 7,00 s; la placa sale SECA a los 2,9 s de vida (como la ref: 2,10-5,0), el sub sigue. Script `g12_v01d.py`.
