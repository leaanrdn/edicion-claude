# ESPEC STICKER_MARCA · ref v16 3,0-4,6 s (720x1280 → ×1,5 al lienzo 1080)
Medido sobre cuadros de la ref (crops 1:1, tira 10 fps).
| capa | REF v16 | NUESTRO | copia / adapta |
|---|---|---|---|
| a-roll | talking head fijo, plano medio, mentón y≈1000 | founder (ad8/01 H46), plano medio | igual |
| SUB renglón 1 | «la primera es» Montserrat SemiBold minúscula, blanco, sombra suave, ancho 462 px (≈58 px de letra), y≈1208 (≈200 px bajo el mentón), blur-in 5 cuadros | «estas son tres» / «para probar», Montserrat 600 ajustado a 462 px (`px_l1` en medidas.json), mentón+205 px, blur-in 5 | copia |
| SUB renglón 2 | «CleanPNG» **Montserrat ExtraBold AMARILLO #FFD21A**, +10 % de tamaño (435 px de ancho), y≈1290, entra 0,3 s después | «razones» y «Mentra.» ExtraBold #FFD21A, 435 px | copia (palabra clave del 2.º renglón = la marca) |
| PASTILLA | blanca redondeada, 548×150 px (51 % del ancho), radio ≈ 42, sombra suave, texto «CleanPNG» (oscuro, PNG verde) centrada y≈1480, DEBAJO del sub; aparece 3 cuadros después del 2.º renglón como fantasma→sólida (6 cuadros, escala 0,93→1), vive ≈ 0,87 s, sale con fundido 7 cuadros | pastilla 548×150 blanca con el frasco Mentra + «Mentra» (ExtraBold oscuro), a +3 cuadros de la palabra (5,82 s), mismas curvas y vida 0,90 s + 7 cuadros | copia; contenido = marca nuestra |
| acento | amarillo solo en el 2.º renglón | idem; pastilla sin color | copia |
| transición/música | sin luz en este tramo | — | — |
## § Cuadro a cuadro G2 (23-10; ref v16 2,4-6,6 s a 10 fps + escala del fondo a 30 fps con ORB)
✘ ENCONTRADO→✔ CORREGIDO: **faltaba el zoom «respirando» de la ref** (no es un salto: lo vio ningún detector). Medido sobre el fondo (cuadro de pinturas): escala 1,000 (2,85) → 1,185 (3,95) [ease-in-out, 1,1 s] → 0,99 (4,65) [0,65 s] → 1,000 (4,95) → 1,16 (6,2) [1,35 s] → vuelve. Origen ≈ (540, 800) (el pelo sube 26 px al ×1,10). Los picos coinciden con el cambio de frase del sub. Nuestro: mismo recorrido recortado en 1,0 (el a-roll NUNCA baja de 1,0): empuje 1 hasta el cambio de frase (4,96 del clip), vuelve a 1,0 en 0,65 s, empuje 2 sobre «Mentra.» (`replica_placas.py` `zoom_frame`).
LOG REF (APERTURA): 2,6-2,8 luz cálida + corte con reencuadre ×0,89 (antes del tramo) · 2,90 «la primera es» (1 renglón, blanco semibold) **blur-in ~5 cuadros** (desenfoque ~7 px→0, opacidad 0→1, sin movimiento) · 3,33 «CleanPNG» 2.º renglón amarillo ExtraBold, blur-in 5 cuadros, +10 % tamaño · 3,40-3,50 píldora fantasma→sólida (6 cuadros, escala 0,93→1) bajo el sub · 3,90 SECO ambos renglones → «que tiene» (1 renglón, blur-in 3-4 cuadros; la píldora sigue 0,3 s) · 4,10-4,20 píldora sale con fundido ~7 cuadros · 4,30 SECO «imágenes» · 4,80 «de alta calidad» blur-in · 5,50 «sin fondo» 2.º renglón amarillo, blur-in · 6,40 «y listas» blur-in · todo el sub y=1170-1290, el 1.er renglón fijo en su altura al sumarse el 2.º.
LOG NUESTRO (10 fps; 30 fps en entradas): 0,40 «estas son tres» blur-in 5 cuadros · 0,90 «razones» (#FFD21A ExtraBold) blur-in 5 · 1,66 SECO ambos → «para probar» blur-in 5 · 2,52 «Mentra.» amarillo blur-in 5 · 2,61 píldora 548×150 fantasma→sólida 6 cuadros (esc. 0,93→1) · vida 0,90 s · salida 7 cuadros · cola congelada 0,45 s · **zoom 1,00→1,185 (pico a 1,66 s) → 1,00 (2,31) → 1,16 (≥3,5)**.
| evento ref | evento nuestro | ✔/✘ |
|---|---|---|
| blur-in 5 cuadros en cada renglón nuevo | igual | ✔ |
| reemplazo SECO de la frase | igual (1,66) | ✔ |
| 2.º renglón amarillo ExtraBold +10 % | igual | ✔ |
| píldora +3 cuadros, fantasma→sólida 6 cuadros, sale fundido 7 | igual | ✔ |
| zoom respirando 1,00-1,185-0,99-1,16 | 1,00-1,185-1,00-1,16 | ✔ (corregido; ref baja a 0,99, nuestro recorta en 1,0) |
| reencuadre con luz cálida 2,6-2,8 | no (antes del tramo; la casa: sin luz) | ✘ declarado |
| 5 frases (que tiene / imágenes / de alta calidad / sin fondo / y listas) | 2 frases (el audio dice menos) | ✘ declarado |

## g11 (23-10): SIN cola congelada
Leandro: «ese freeze al final jamás debe ir». Se quitó el hold de 0,45 s (`HOLD = 0.0`). Como no hay clip siguiente (ad8 sólo tiene 01.mp4), la pastilla se acortó: entra 6 cuadros, sólida 0,1 s, sale 5 cuadros = 0,47 s (ref 0,87 s). Muestra 3,133 s, `freezedetect` sobre recorte de la cara: 0 tramos. Las menciones de «cola congelada» más arriba son del render anterior.

## Checklist (hoja.jpg)
✔ sub 2 renglones, 1.º blanco / 2.º amarillo ExtraBold · ✔ blur-in · ✔ pastilla blanca DEBAJO, centrada, 51 % · ✔ +3 cuadros · ✔ vida < 1 s con fundido · ✔ sub ≈ 200 px bajo el mentón · ✘→declarado: la ref ya tiene «de alta calidad / sin fondo» después; el tramo nuestro es más corto (clip de 6,4 s) y se congeló 0,45 s el último cuadro para que la pastilla viva entera · ✘→declarado: no hay recorte/oclusión de la pastilla por las manos (la ref tampoco).
