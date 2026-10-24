# ESPEC TARJETA — v06 0-5 s (G1 23-10: 15 fps todo el tramo + 30 fps en los 2 cortes; medido en coords 1080)
Script: `_scripts/g1_tarjeta.py` (+ `g1_lib.py`). Log: `g1_log.json`. Anterior: `nuestro_antes-g1.mp4`.
Correcciones: la letra es **Montserrat Bold ~50 px** (no Poppins); la ref tiene **2 jump cuts (2,467 y 4,667) donde la tarjeta cambia en el mismo cuadro**; el ancho de las 3 tarjetas es 822/579/876 (no 636); alto 186 en las 3; **centro y=1217 fijo, no sigue la cabeza**.

## § Cuadro a cuadro — REFERENCIA v06
| t | evento | tipo / UNIDAD / cuadros / px / opacidad-escala-blur-curva / SALIDA |
|---|---|---|
| 0,000 | tarjeta 1 «Cómo Cambiar Tu Identidad / ABSURDAMENTE Rápido» ya en pantalla | tipo: **TARJETA BLANCA** (≈ cartel BLANCA de RECURSOS-EDICION, pero con 2 renglones y SIN fondo propio de cartel: es el SUB entero). UNIDAD: bloque. ENTRADA no visible (está desde el cuadro 1 del tramo). Opacidad 100 %, escala 1,0, sin blur, sin sombra ni borde. Caja x 129-951 (822 = 76 %), y 1124-1309 (186), radio 45, fondo (255,255,255). Centro (540, 1217) FIJO durante todo el tramo (no sigue la cabeza). |
| 0,000-2,433 | tarjeta estática | texto 2 renglones centrados: renglón 1 Title Case = 742 px; renglón 2 «ABSURDAMENTE» MAYÚS + «Rápido»; interlínea 64; negro; padding lateral 40. |
| 2,433→2,467 | **JUMP CUT** (otra pose, cuadro algo más abierto: escala ≈ ×0,95) y la tarjeta cambia a «este método es de / Psycho-Cybernetics» en ese mismo cuadro | SECO, 0 cuadros, sin fundido. Caja 250-829 (579), mismo y, 186 alto. minúscula. |
| 4,000-4,033 | tarjeta 2 tapada 1 cuadro por la mano del hablante | (material) |
| 4,633→4,667 | **JUMP CUT** #2 (pose y encuadre nuevos, escala ≈ ×0,95) y tarjeta 3 «un libro escrito por el cirujano / plástico Maxwell Maltz» | SECO. Caja 102-978 (876 = 81 %). |
| a-roll | selfie cerca, cabeza completa (no sólo mentón: la tira anterior estaba mal recortada); 3 planos separados por 2 jump cuts; cambios de escala ≈ ×0,95 en cada corte; entre cortes, movimiento de mano suave | |
| otros textos / inserts / música | ninguno en el tramo | |

## § Cuadro a cuadro — NUESTRO (`g1_log.json`, 204 cuadros = 6,8 s, clip D)
| t salida | evento |
|---|---|
| 0,00-0,40 | a-roll solo, escala 1,10 (0,4 s antes de la tarjeta). |
| 0,40 (src 4,40) | tarjeta 1 «Al Oído / DESDE Adentro.» (Title Case + 1 MAYÚS, como la ref) aparece SECA; caja 287-793 (506), y 1000-1186 (186), radio 45, blanca, sin sombra; centro y=1093 fijo; Montserrat Bold 50, interlínea 64. |
| 2,10 | JUMP CUT real en la pausa «adentro.»→«Y» (se sacaron 34 cuadros = 1,13 s de video y audio, micro-fundidos 8 ms); escala 1,10→1,045 (×0,95); tarjeta 2 «y se toma muy fácil, / son 15 gotas a la mañana» en el MISMO cuadro: caja 172-907 (735), SECO. |
| 4,53 (src 9,77) | corte de plano SIN pausa (la voz sigue: «mañana y 15») : escala 1,045→1,0 (×0,957) y tarjeta 3 «y 15 gotas / a la noche,» en el mismo cuadro, caja 358-721. |
| 6,8 | fin; tarjeta 3 hasta el final. |

## § Tabla
| evento ref | nuestro | dif | ✔/✘ |
|---|---|---|---|
| tarjeta blanca radio 45, alto 186, sin sombra | idem | 0 | ✔ |
| 2 renglones siempre | 2 renglones en las 3 | 0 | ✔ |
| centro fijo, no sigue la cabeza | y=1093 fijo | centro 1217→1093 (nuestra persona: mentón en 940, tope de tarjeta 1000 = 60 px bajo el mentón) | ✔ adaptado |
| Montserrat Bold ~50 negro, interlínea 64, padding 40 | idem | 0 | ✔ |
| Title Case + 1 palabra MAYÚS en la 1.ª; resto minúscula | idem | | ✔ |
| ancho 76 % / 54 % / 81 % | 47 % / 68 % / 34 % | nuestras frases son más cortas | ✘ declarado (otra frase) |
| cambio de tarjeta SECO en el mismo cuadro del corte | idem (2 veces) | 0 | ✔ |
| jump cut #1 en pausa, cambio de pose | jump cut real en pausa (1,13 s) | | ✔ |
| jump cut #2 | corte de escala sin quitar tiempo (no hay pausa en el clip; la voz es continua) | no hay salto de pose | ✘ declarado (material) |
| escala ≈ ×0,95 por corte | ×0,95 y ×0,957, partiendo de 1,10 (nunca <1,0) | | ✔ |
| tapar la mano / producto | la tarjeta cubre el microfonito de solapa (y≈1100-1180) y no el producto | | ✔ |
| sin otros textos ni inserts | idem | | ✔ |

## G10 (23-10) · termina cuando termina de hablar
- Duración: 7,90 (fuente) s -> **8,84 (fuente; 7,71 s de video por el jump cut) s**; termina con «lengua.» (silencio 12,72-13,06). Script `_scripts/g10_tarjeta.py` (copia del anterior, sin tocar el resto).
- la 3.ª tarjeta queda hasta el final.
