# ESPEC ESCALA — v04 29,5-32,6 s (G1 23-10: 15 fps de 29,0 a 33,1 + cuadros de cada bloque; coords 1080)
Script: `_scripts/g1_escala.py` (+ `g1_lib.py`). Log: `g1_log.json`. Anterior: `nuestro_antes-g1.mp4`.
Correcciones: letra **Poppins Bold 55** (no Montserrat 600); sub **SECO, 0 cuadros, posición fija arriba de la cabeza** (ya corregido por Leandro, se mantiene); faltaban **3 tipos de énfasis** (×1,25 celeste, bloque celeste a tamaño normal, palabra ×1,6 blanca), el **jump/cambio de plano en 30,50**, y la **tarjeta de perfil** de 32,0.

## § Cuadro a cuadro — REFERENCIA v04
| t | evento | tipo / UNIDAD / cuadros / px / opacidad-escala-blur-curva / SALIDA |
|---|---|---|
| 29,00 | «y vas» blanco | sub: SECO, UNIDAD bloque, 0 cuadros, opacidad 100 %, sin movimiento. Posición fija: top 376-385, baseline ≈ 426-430 (≈ 75 px sobre el pelo, pelo 500-525), centro x≈538. Poppins Bold 55 blanco, sombra suave. |
| 29,07-29,80 | «a conseguir toda» blanco | SECO. Mano del hablante cruza el cuadro 29,27-29,77 (material). |
| 29,87-30,43 | «su atención»: «su» blanco 55 px + «atención» **celeste (212,246,244) ×1,25 (≈69 px)** | tipo: **ESCALA — última palabra más grande y celeste** (nuevo; no está en RECURSOS-EDICION). SECO, 0 cuadros, sin pop (tamaño constante todos los cuadros), misma baseline. Ancho 337-739 (402). |
| 30,47 | corte de plano: cabeza más chica, laptop con tabla visible; sub «si quieres» blanco | SECO. diff de cuadro 28,9 = corte. A-roll: de plano cercano a plano abierto (la cabeza pasa de ~85 a ~70 px de ancho en la tira). |
| 30,87 / 31,07 | «aprender» / «a hacer» blancos | SECO. |
| 31,33-32,03 | «vídeos virales» **bloque entero celeste a tamaño normal** | tipo: **BLOQUE CELESTE** (nuevo). SECO, 0 cuadros. 336-742 (406 px). |
| 32,07-32,37 | «sígueme» **una palabra sola, blanca, ×1,6 (≈88 px)** | tipo: **PALABRA SOLA GRANDE** (nuevo). SECO. 374-711 (337 px). |
| 32,00 | **tarjeta de perfil** (píldora oscura redondeada con avatar + «claucolomer.content» + «Clau Colomer \| Estrategia Digital») aparece abajo (y 1305-1458, x 247-736) y queda hasta el final | entrada NO medida con certeza (el detector de caja blanca se mezcla con el fondo en 31,9-32,03; sin fundido visible en la tira a 15 fps). |
| 32,40 / 32,60 / 33,07 | «que te voy» / «a enseñar» / «exactamente» blancos | SECO. |
| laptop con tabla | en pantalla 29,0-30,5 y 30,5-31,0 (material de la ref: no existe en nuestro clip) | |

## § Cuadro a cuadro — NUESTRO (`g1_log.json`, 183 cuadros = 6,1 s)
| t salida | evento |
|---|---|
| 0,00-0,28 | a-roll solo, escala 1,08 |
| 0,28 (src 7,28) | «y se toma muy fácil,» blanco, SECO, 0 cuadros; bbox 253-823 x, 317-377 y; baseline fija |
| 1,30 | sale SECO; salto de plano: JUMP CUT real en la pausa «fácil,»→«son» (4 cuadros = 0,133 s fuera, audio con micro-fundido), escala 1,08→1,0 |
| 1,37 (src 8,50) | «son» blanco + «**15 gotas**» celeste ×1,25 (69 px), misma baseline, SECO; bbox 340-739 |
| 2,10 | «a la mañana» blanco SECO |
| 2,63 | «y 15 gotas» **bloque celeste a tamaño normal** SECO |
| 3,60 | «a la noche,» blanco SECO |
| 4,10 | (pausa natural 11,30-11,68: sin texto) |
| 4,43 | «debajo de la» blanco → 5,07 «**lengua.**» una palabra blanca ×1,6 (88 px), SECO; sale 5,6 |

## § Tabla
| evento ref | nuestro | dif | ✔/✘ |
|---|---|---|---|
| Poppins Bold 55 blanco, sombra suave | idem | 0 | ✔ |
| SECO, 0 cuadros, todas las entradas y salidas | idem | 0 | ✔ |
| posición fija ARRIBA de la cabeza, baseline ≈ 75 px sobre el pelo | idem (con la escala del tramo) | ±3 px | ✔ |
| énfasis tipo 1: última palabra celeste ×1,25 | «15 gotas» ×1,25 | | ✔ |
| énfasis tipo 2: bloque celeste tamaño normal | «y 15 gotas» | | ✔ |
| énfasis tipo 3: palabra sola ×1,6 blanca | «lengua.» ×1,6 | | ✔ |
| un único acento (celeste) | idem | | ✔ |
| cambio de plano en 30,47 (cercano→abierto) | jump cut real + escala 1,08→1,0 | la ref cambia además de lugar (laptop); nuestro es el mismo cuarto | ✔ adaptado (nunca <1,0) |
| tarjeta de perfil 32,0 (píldora con avatar) | NO | no hay perfil/usuario en el clip (datos sólo de lo dicho) | ✘ declarado |
| laptop con tabla 29,0-31,0 | NO | no hay laptop en nuestro clip | ✘ declarado |
| mano cruzando el cuadro | la mano de nuestro clip cruza en 10,0-10,3 | | ✔ (material) |

## G10 (23-10) · termina cuando termina de hablar
- Duración: 6,20 s -> **5,85 s**; termina con «lengua.» (silencio 12,72-13,06 del material). Script `_scripts/g10_escala.py` (copia del anterior, sin tocar el resto).
