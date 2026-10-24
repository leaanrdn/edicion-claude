# ESPEC v01d — ref v01 1,6-5,1 (placa UI detrás de las manos + eventual de 3 renglones + sub palabra por palabra) · REHECHA G6 23-10
Ref: `capas_tramo.py v01 1.6 5.1` + tiras 10 fps (1,1-5,4) + 30 fps en la salida del eventual y la entrada de la placa (1,77-2,30). Nuestro: clip A tramo 1,10-4,70 s, `_scripts/g6_v01d.py`. Cuadro = t×30.

## § Cuadro a cuadro — REF (v01). tipo · UNIDAD · cuadros · dirección/px (1080) · opacidad/escala/blur/curva · SALIDA
| t (cuadro) | capa | evento |
|---|---|---|
| todo el tramo | cámara | `capas_tramo`: sin corte; los «zoom» marcados son movimiento de la cabeza (persona de pie, se mueve). Plano fijo |
| ≤1,1 → 1,84 (56) | EVENTUAL 3 renglones | tipo: TEXTO EVENTUAL apilado, SIN animación en el tramo (ya está puesto) · UNIDAD bloque de 3 renglones: «No puedo creer / los **RESULTADOS** / de esta marca» · sans bold blanco (≈62 px) con 2 pesos (medio / negro), la palabra clave sobre CAJA índigo (#5B4FC4-like) de esquinas ≈10 px; y 1080-1230 (sobre el pecho), centrado · opacidad 100 %, sombra suave · SALIDA: SECA en el cuadro 56 (1,87), 0 cuadros, en el mismo cuadro que arranca la 1.ª palabra del sub |
| 1,87 (56) | SUB | tipo SECO (PALABRA) · UNIDAD palabra, una a la vez, **minúscula** («el», «mes», «pasado», «facturó»…), sans medio blanco ≈62 px (sin MAYÚSCULA), sombra suave, y≈1010 · cada palabra entra 0-5 cuadros antes de decirse y reemplaza a la anterior sin hueco; sin animación, sin acento de color |
| 2,10 (63) | PLACA | tipo: PLACA (UI card, tabla «EVIDENCIA · META ADS») ENTRA SECA · UNIDAD placa · **0 cuadros**: opacidad 100 % y posición final desde el cuadro 63 (no sube, no escala, no desenfoque) · x 220-860 (59 % del ancho), y 1080-1570, esquinas ≈10 px, sombra suave · las manos pasan DELANTE (matte) · 0,23 s después de que arranca el sub |
| 2,10-5,0 | PLACA | queda fija ≈2,9 s; SALIDA cortada ≈5,0 |

## § Cuadro a cuadro — NUESTRO (`nuestro.mp4`, 108 cuadros)
| cuadro | capa | evento |
|---|---|---|
| 0-21 | EVENTUAL 3 renglones | «Hay una / **DIFERENCIA** / enorme entre» (las palabras dichas 0,0-1,84 de A): Inter 600 / 800, 62 px, blanco, la clave sobre caja índigo (88,76,196) radio 10, y 1010/1085/1160, sombra suave; sin animación (ya puesto) · SALIDA SECA en el cuadro 22 (1,84) |
| 22 | SUB | SECO, palabra a palabra, **minúscula** Inter 600 62 px blanco, sombra, y=945 (mentón + 95), sin hueco entre palabras, sin acento (antes: MAYÚSCULA 43 px 800 con interletra) |
| 29 (2,07) | PLACA | ENTRA SECA (opacidad 100 % y sitio final desde el primer cuadro; antes subía 40 px en 6 cuadros) · card índigo+blanca 640 px (59 %), esquinas 14 px, y 1050-1282, sombra suave |
| 29-… | manos delante | máscara de piel dentro del recorte y de la caja de la placa: manos que tapan la placa ≈5,1 % medio, 26,3 % máx |
| 59 | PLACA fila 2 | la 2.ª fila entra seca en «porque» (3,10) |

## Tabla evento por evento
| # | evento | ref | nuestro | diferencia | ✔/✘ |
|---|---|---|---|---|---|
| 1 | eventual de 3 renglones con palabra clave en caja índigo | sí (1,1-1,84) | sí (0-1,84) | frase propia (la dicha en A); caja índigo igual | ✔ |
| 2 | eventual sale SECO en el cuadro en que entra el sub | 56 | 22 (1,84) | = | ✔ |
| 3 | sub palabra por palabra, **minúscula**, ≈62 px, sans medio | sí | sí (Inter 600 62) | = (antes MAYÚSCULA 43 px) | ✔ |
| 4 | sub seco sin acento, y fijo | y≈1010 | y=945 | nuestro torso es más corto: la placa va debajo del sub | ✔ (adaptado) |
| 5 | placa entra seca, sin desplazamiento | 63 | 29 | = (antes subía 40 px) | ✔ |
| 6 | placa 59 % del ancho, bajo el mentón | y 1080 | y 1050 | = | ✔ |
| 7 | manos delante de la placa | sí | sí (piel) | antebrazo/manga NO delante (declarado) | ✘ declarado |
| 8 | contenido de la placa | tabla real | texto sólo de A (dicho) | = regla «datos sólo de lo que se dice» | ✔ |
| 9 | salida de la placa cortada ≈5,0 | sí | fin del tramo 4,70 | tramo más corto | ✔ |
| 10 | zoom/reencuadre | ninguno | ninguno | — | ✔ |

**Rol:** la placa ilustra lo dicho; el eventual resume lo recién dicho; el sub vuelve palabra por palabra.

## G10 (23-10) · termina cuando termina de hablar
- Duración: 3,60 s -> **4,48 s**; termina con «prendida» (silencio 5,46-5,60). Script `_scripts/g10_v01d.py` (copia del anterior, sin tocar el resto).
- CAPA NUEVA círculo rojo a mano alzada: ref v01 empieza 3,40 (trazo corto arriba a la derecha), se DIBUJA en 0,60 s por escalones de 0,1 s (la ref actualiza a 10 fps), sentido ANTIHORARIO (arriba hacia la izquierda, baja por la izquierda, cierra por abajo hacia la derecha), solape final de ≈37 px (óvalo abierto, espiral hacia afuera), se queda 0,57 s y sale SECO en 4,60. Bbox 172x53 px (720) = óvalo 3,2:1, color RGB(220,14,19), trazo ≈4 px (≈6 a 1080). Nuestro: alrededor de «la estás mirando» (placa fila 1), empieza 3,35 (con «la»), 0,60 s, sale 4,58; rojo (220,14,19), 5-7 px, DETRÁS de las manos (va sobre la placa).
