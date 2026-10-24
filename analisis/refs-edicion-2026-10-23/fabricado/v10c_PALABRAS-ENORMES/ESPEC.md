# ESPEC v10c · PALABRAS ENORMES («pillar/theme/topic/format» → «melisa/ginkgo/biloba/b6») — ref v10 9,2-12,8 · nuestro = clip C ad1/02 (20,9-24,5)
Revisión a fondo G7 (23-10): barrido a 15 fps de TODO el tramo de la ref (9,0-12,95) + tiras a 30 fps de cada entrada y salida + recortes a resolución nativa + bbox por cuadro. Script: `_scripts/eventual_lote1c.py v10c` (reemplaza a `eventual_lote1b.py::v10c`). Tiempos de la ref en s del archivo (30 fps reales); los de nuestro en s del crudo C.

## § Cuadro a cuadro REF (30 fps)
- 9,20 (≈) plano abierto con el texto previo «el sistema que yo uso» + tabla (fuera de la muestra).
- **9,667 corte a plano CERRADO ×1,32** (cara 190 px, pelo y 657). 9,70 sólo un tick izquierdo del marco («[» a medias). **9,733 marco de selección VACÍO**: velo blanco ≈25 % + 4 esquinas en L (≈27 px de brazo, 3 px de grosor; caja 775×270 px en lienzo 1080, 58 px de aire a cada lado de la palabra). **9,767 «pillar» 40 %** (+marco+velo 18 %). **9,80 «pillar» 85 %** (velo 10 %, esquinas visibles). **9,833 «pillar» 100 %**, sin velo; las esquinas se apagan a 80/60/40 % hasta 9,87. Sin movimiento, escala 1, sin desenfoque, curva lineal. Palabra Whisper «Pillar» 9,72.
- **10,20 último cuadro de «pillar»; 10,233 corte a plano ABIERTO ×0,80 y NADA en pantalla.** **10,267 «theme» (lima) entra DESLIZANDO desde la IZQUIERDA con opacidad**: 8 cuadros hasta 10,467; desplazamiento respecto de la posición final (px lienzo 1080): −689 · −590 · −366 · −228 · −120 · −45 · −6 · 0; opacidad ≈ 25/40/55/70/85/95/100 %; leve desenfoque de movimiento en los 4 primeros. Ancho final 533 px del archivo = 800 px en 1080. Whisper «Theme» 10,24. (NO es un fantasma con blur: lo de la pasada anterior estaba mal.)
- **10,633 último de «theme»; 10,667 corte a plano CERRADO ×1,20** y «topic» (blanco) arranca EN ESE CUADRO: **POP de escala en 7 cuadros** 10,667→10,867: 0,12 / 0,25 / 0,56 / 0,97 / 1,20 / 1,05 / 1,0; opacidad 20 % → 85 % → 100 %; en los 3 primeros las letras se ven chicas y muy espaciadas (letra ≈0,55-0,9 de la escala de la palabra). Whisper «Topic» 10,68.
- **11,20 corte a plano ABIERTO ×0,83; «topic» sigue UN cuadro más (11,20) y 11,233 queda vacío.** **11,267-11,333 «format» (lima): letras por grupos**: grupo A (f, m) escala 0,68 → 1,0 → 1,05 → 1,01; grupo B (o, a) escala 0,25 con +22 px hacia abajo → 0,85 con +38 px → 1,05 → 1,01; grupo C (r, t) ausente → 1,0. Pleno 11,333. Whisper «Format» 11,34.
- 11,80 → 11,83 corte a plano B/N con marco REC y eventual «pero…» + «espérate» ×2 (NO se replica: otro recurso, sin material).
- Cuerpo de letra: pillar 289 · theme 302 · topic 296 · format 298 px → **un mismo cuerpo ≈297 px** (Fraunces 800 minúscula, opsz 144), anchos distintos porque las palabras son distintas.
- Posición: centro x = 540; centro y ≈ pelo − 147 a −180 px (ARRIBA de la cabeza, sobre el estante).
- Sub: la ref NO tiene sub en este tramo.

## § Cuadro a cuadro NUESTRO (30 fps, s0 = 20,9; cuadro n = (t − 20,9)·30; palabras Whisper de C: melisa 21,54 = cuadro 19 · ginkgo 22,12 = 37 · biloba 22,64 = 52 · b6 23,14 = 67)
- 0-16 plano 1,0, sub «activos» SECO. **17 corte ×1,3** (2 cuadros antes de la palabra, como la ref −2). 18 tick izquierdo. **19 marco vacío** + velo 26 %. 20 «melisa» 40 % · 21 85 % · 22 100 % (velo 18/10/0 %, esquinas 100/100/80/60/40 %). 
- **37 corte ×1,0** (0 cuadros respecto de la palabra, como la ref); «melisa» sale en el cuadro 36; 37 vacío. **38 «ginkgo» entra deslizando desde la izquierda** (−689 … 0 px, 8 cuadros, opacidad 25→100 %, blur 4 en los 4 primeros) = 1 cuadro tras el corte, como la ref.
- **52 corte ×1,3 y «biloba» arranca en ese cuadro**: pop 0,12/0,25/0,56/0,97/1,20/1,05/1,0 (7 cuadros), opacidad 20/85/100 %, letra 0,55/0,75/0,92 en los 3 primeros.
- **63 corte ×1,0** (4 cuadros antes de la palabra «b6», como la ref); «biloba» sigue 1 cuadro (63); 64 vacío; **65 «b6» entra** (+2 cuadros del corte, como la ref): letra «b» grupo A, «6» grupo B (tabla de arriba), pleno en 67.
- 91 vuelve el sub «b9» SECO (hasta 24,54).
- Cuerpo 297 px, centro y = pelo del plano − 150 (310 en 1,0 / 238 en 1,3). Sombra suave, sin caja. Colores blanco/lima/blanco/lima.

## § Tabla evento por evento
| evento ref (s) | nuestro (cuadro) | dif. | ✔/✘ |
|---|---|---|---|
| 9,667 corte ×1,32; palabra 9,72 (−1,6 cuadros) | 17 corte ×1,3; palabra 19 (−2) | 0 | ✔ |
| 9,70 tick · 9,733 marco+velo vacío · 9,767/9,80/9,833 texto 40/85/100 % | 18 tick · 19 marco vacío · 20/21/22 texto 40/85/100 % | 0 cuadros; esquinas L y velo medidos | ✔ (el «marco 1 cuadro» de la pasada anterior era el cuadro VACÍO; el marco real dura 4-6 cuadros: corregido) |
| 10,233 corte ×0,80, vacío; 10,267 «theme» desliza desde la izq. 8 cuadros | 37 corte ×1,0, vacío; 38 «ginkgo» desliza desde la izq. 8 cuadros | 0 | ✔ (apertura corregida: era «fundido + blur») |
| 10,667 corte ×1,20 = arranque «topic»; pop 7 cuadros 0,12→1,20→1,0 | 52 corte ×1,3 = arranque «biloba»; mismo pop | 0 | ✔ (eran 5 cuadros: corregido) |
| 11,20 corte ×0,83; topic +1 cuadro; vacío; 11,267 «format» por letras (A/B/C) | 63 corte ×1,0; biloba +1; 64 vacío; 65 «b6» por letras (A/B) | 0 | ✔ |
| alterna cerrado/abierto, cara 144↔190 px, cara corrida en x (500↔626) | 1,0↔1,3, cara ≈360↔470; cerrado +60 px en x | misma razón 1,3; abierto sin traslación | ✔ / ✘ declarado (no se puede bajar de 1,0) |
| centro y = pelo − 147…180 | pelo − 150 | −30 px en el peor caso | ✔ |
| cuerpo ≈297 px igual en las 4 | 297 px | 0 | ✔ |
| sub en el tramo: ninguno | «activos» (0-16) y «b9» (91+) SECOS, copiados del sub de la ref 37-47 s | agregado | ✔ declarado |
| 11,80 plano B/N + REC + «pero… espérate» | no se replica | — | ✘ declarado (otro recurso, sin material) |
| «ginkgo biloba» partido en 2 palabras | cada palabra dicha = 1 golpe | cambio de material | ✔ declarado |

## G10 (23-10) · termina cuando termina de hablar
- Duración: 3,60 s -> **5,80 s**; termina con «selenio» (silencio 26,60-27,04). Script `_scripts/g10_v10c.py` (copia del anterior, sin tocar el resto).
- sub agrega «b12», «vitamina C», «y selenio».
