# ESPEC v08b — ref v08 4,9-7,9 («1 2 3» serif gigante, el 2 detrás de la gorra) · REHECHA G6 23-10
Ref: `capas_tramo.py v08 4.9 7.9` + tiras 15 fps (4,4-8,4) + 30 fps de cada entrada (4,97-5,60) + ORB de cámara. Nuestro: clip A tramo 0,90-3,90 s, `_scripts/g6_v08b.py`. Cuadro = t×30 (tiempos de la ref en su reloj).

## § Cuadro a cuadro — REF (v08). Campos: tipo · UNIDAD · cuadros · dirección/px (1080) · opacidad/escala/blur/curva · SALIDA
| t (cuadro) | capa | evento |
|---|---|---|
| 4,43-4,70 (fuera de t0 = 4,9) | cámara | corte con ZOOM-OUT + DESENFOQUE: escala ×1,085 → 1,000 en ≈8 cuadros, blur fuerte a 4,47 que se afloja a 4,60. Queda **antes del tramo** |
| 4,9-7,8 | cámara | ORB: escala 1,000 ± 0,001 todo el tramo (la cara «crece» porque el presentador se inclina, no hay zoom); **no hay reencuadre**. Corte duro en 7,80 (cuadro 234) |
| 5,04 (151) | CIFRA «1» | tipo: CIFRA que CAE · UNIDAD cifra · 4 cuadros (151-155) · cae recta desde arriba del cuadro (≈ −420 px) y rebota ≈ 25 px · opacidad 100 %, escala 1,0, blur 0, ease-out con leve rebote · 2-3 cuadros antes de «three» (5,12) · serif alto contraste (Instrument-like), cap ≈528 px (27,5 % del alto), centro x≈230 |
| 5,30 (159) | CIFRA «2» | igual pero GIRA: arranca −25° y apoya a 0° en 5 cuadros (161-164); entra por arriba, 2 cuadros antes de «main» (5,36); centro x≈550 |
| 5,47 (164) | CIFRA «3» | cae girando (≈ +22° → 0) en 4 cuadros, entra por arriba-derecha, 3 cuadros antes de «reasons» (5,56); centro x≈860 |
| 5,04-7,80 | color de las cifras | color POR PÍXEL según la luz del fondo (crema sobre pared oscura, verde oscuro #1F4032 sobre el cielorraso): el filo cielorraso/pared corta cada cifra en dos colores (la base del «1» queda verde sobre el cuadro claro). **El «2» NO es verde fijo** |
| 5,04-7,80 | detrás de la cabeza | la gorra (y≈700) tapa la base del «2» (≈40 % de la cifra) y roza la base del «1»; «3» libre. Cifras en y 312-840 |
| 6,67 (200) | EVENTUAL «SO» | tipo: TEXTO EVENTUAL palabra por palabra, caja NO · UNIDAD palabra · 4 cuadros (200-204): cae ≈88 px desde y≈160 a y≈248 (anclada a la izq. en x≈352) · opacidad sube en los 2 primeros cuadros, escala 1,0, blur 0 · 2 cuadros antes de «so» (6,74) · sans mediano versal, interletra +20 %, cap ≈28 px, verde oscuro sobre cielorraso |
| 6,93 (208) | EVENTUAL «DAMN» | idem, se asienta a la derecha de «SO» (7,00) · 3 cuadros antes de «damn» (7,04) |
| 7,13 (214) | EVENTUAL «GOOD» | idem, se asienta en 7,27 · 5 cuadros antes de «good» (7,30); línea final «SO DAMN GOOD» centrada (x 352-728) · SALIDA: se queda hasta el corte 7,80 |
| 4,67→ | SUB | tipo KARAOKE en CAJA verde #1F4032, UNIDAD frase (1 renglón), y 1360, palabra pintada en 1 cuadro SECO · frases: «And there's three main» → (5,50) «reasons why my videos» → (6,43) «are so damn good.» → (7,57) «If you want to» · swap SECO 0 cuadros, la frase nueva entra ≈2 cuadros antes de su 1.ª palabra |

## § Cuadro a cuadro — NUESTRO (`nuestro.mp4`, 90 cuadros)
| cuadro | capa | evento |
|---|---|---|
| 0-… | cámara | sin zoom/corte (el clip A es una toma). La transición blur-zoom de 4,43 y el corte de 7,80 quedan **fuera de lo posible** (una sola toma; el a-roll nunca baja de 1,0) |
| 15 (1,40) | CIFRA «1» | cae RECTA 4 cuadros desde −420 px, out-back leve · 2 cuadros antes de «entre» (1,48) · Instrument Serif cap 286 px (14,9 %), centro x=200 |
| 23 (1,66) | CIFRA «2» | cae girando −25° → 0 en 5 cuadros · centro x=540 |
| 28 (1,83) | CIFRA «3» | cae girando +22° → 0 en 4 cuadros · 1 cuadro antes de «dejar» (1,84) · x=880 |
| 15-… | color | por píxel (luz del fondo σ14 >128 → verde #1F4032, si no crema): nuestro fondo es madera clara → las 3 cifras salen verdes. Sin sombra (como la ref) |
| 15-… | detrás | medido (máscara): «1» 100 %, «2» 61 % visible (mín 54 %), «3» 100 % |
| 20 (1,60 cuadro 20) y siguientes | EVENTUAL «LA TELE PRENDIDA» | palabra por palabra: «LA» cuadro 33 (2,11), «TELE» 39 (2,31), «PRENDIDA» 47 (2,54): cada una CAE 88 px en 4 cuadros con fundido de 2 cuadros, se asienta en su lugar (la línea queda centrada al final, como «SO DAMN GOOD»); Inter 600, interletra +20 %, cap 29 px, y=62, sin caja · 2-3 cuadros antes de cada palabra dicha · se queda hasta el final |
| 0-… | SUB | KARAOKE en caja, 1 renglón, palabra pintada 1 cuadro antes (−0,03 s), swap seco |
| fin | salida | las cifras y el eventual quedan hasta el último cuadro (la ref los corta con el cambio de plano 7,80, que acá no existe) |

## Tabla evento por evento
| # | evento | ref | nuestro | diferencia | ✔/✘ |
|---|---|---|---|---|---|
| 1 | zoom/reencuadre en el tramo | ninguno (medido) | ninguno | — | ✔ |
| 2 | blur-zoom de entrada de la toma | 4,43-4,70, ANTES de t0 | no | fuera del tramo; a-roll una sola toma, no baja de 1,0 | ✘ declarado (material) |
| 3 | «1» cae recta 4 cuadros, 2-3 antes de la palabra | 151 | 15 (1 antes de la palabra) | = | ✔ |
| 4 | «2» cae girando −25° 5 cuadros | 159 | 23 | = | ✔ |
| 5 | «3» cae girando +22° 4 cuadros | 164 | 28 | = (0,17 s entre 2 y 3 como la ref) | ✔ |
| 6 | color de cifra por luz del fondo | crema/verde | misma regla | fondo claro ⇒ todo verde | ✔ (misma regla) |
| 7 | tamaño | cap 27,5 % | cap 14,9 % | el hueco sobre el pelo (≈290 px) lo limita | ✔ (adaptado, declarado) |
| 8 | la gorra tapa la base del «2» | ≈40 % | 39 % | = | ✔ |
| 9 | eventual 3 palabras que caen y se asientan | 200 / 208 / 214 | 33 / 39 / 47 | textos propios (lo que se dice) | ✔ |
| 10 | interletra +20 %, cap ≈28 px, sin caja | sí | sí (29 px) | = | ✔ |
| 11 | sub karaoke caja, swap seco | sí | sí | = | ✔ |
| 12 | corte duro de salida (7,80) | sí | no | la toma de A no tiene corte | ✘ declarado (material) |

**Semántica:** «1 2 3» sin enumeración en A (declarado; el gatillo es «entre dejar»). Datos sólo de lo que dice A: «la tele prendida».

## G10 (23-10) · termina cuando termina de hablar
- Duración: 3,00 s -> **3,40 s**; termina con «mirando» (silencio 4,20-4,32). Script `_scripts/g10_v08b.py` (copia del anterior, sin tocar el resto).
- CIFRAS rehechas: cap 27,5 % del alto (521 px, ref 340/1280 = 26,6 %), APRETADAS (huecos 93/61 px = 0,18/0,12 cap, ref 60/40 px de 340), centros a 0,59 cap, DETRÁS de la cabeza (visible «1» 100 %, «2» 47 %, «3» 92 %; ref «2» ≈60-65 %: nuestra cabeza es más alta y ancha). Se quita el tope «hueco sobre el pelo». Eventual «LA TELE PRENDIDA» pasa delante de la persona sobre el torso (y 1250).
