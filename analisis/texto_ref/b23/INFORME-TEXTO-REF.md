# Texto de la referencia · b23.mp4

- duración 82.68 s · 25.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (59 con curva de entrada medible)
- datos reusados del caché: OCR propio (166 s, CPU); transcripción b23.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 1, 'fundido+baja+pop': 6, 'fundido+suma_palabras': 8, 'fundido+sube+escala': 5, 'fundido+baja+escala': 5, 'corte': 4, 'entra_izq': 2, 'fundido_corto': 5, 'sube+pop': 1, 'fundido': 4, 'fundido+entra_der+escala': 4, 'entra_der': 1, 'fundido+baja': 1, 'fundido+pop': 5, 'fundido+entra_der+pop': 2, 'pop': 1, 'fundido+baja+suma_palabras': 1, 'escala': 1, 'fundido+escala': 1, 'suma_palabras': 1, 'fundido+entra_izq+pop': 1}
- **easings**: {'lineal': 8, 'out_cubic': 5, 'back_out': 13, 'in_quad': 5, 'n/a (corte)': 3, 'in_cubic': 10, 'out_quad': 9, 'in_out_cubic': 6}
- **duración de entrada (cuadros)**: mediana 22 · rango 0-28
- **entrada − inicio de la palabra (ms)**: mediana 7 · rango -6013…1473
- **relación con la cabeza**: {'sobre_el_cuello': 10, 'bajo_el_cuello': 19, 'sin_cara': 27, 'arriba_de_la_cabeza': 1, 'SOBRE_LA_CARA': 3}
- **y del centro del texto (%)**: mediana 67.2
- **familia (1.ª opción sobre la tinta)**: {'RubikPixels-Regular': 1, 'Frijole-Regular': 1, 'Splash-Regular': 1, 'Blaka-Regular': 1, 'RubikGemstones-Regular': 1, 'KarlaTamilInclined-Bold': 1}
- **lectura insuficiente**: 23
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': True, 'karaoke': None, 'y_centro': 0.762, 'h_letra': 0.0258}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | MENORAUSIA | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido | 16 |
| 2 | YLO QUIERO COMPARARCONLOQU | 1.033 | fundido+baja+pop | 23 | lineal (0.206) | 0.58 | 1.216 | -24.0 | -5.1 | seco | sale_abajo+pop | 13 |
| 4 | PORQUECREOQUEESTOLOCAMBIA | 2.967 | fundido+suma_palabras | 22 | out_cubic (0.129) | 0.52 | 0.982 | -0.3 | -4.0 | seco | fundido | 4 |
| 6 | TODOVAMOSAVERLO | 4.553 | fundido+sube+escala | 22 | back_out (0.526) | 0.15 | 0.179 | 63.6 | -6.0 |  | sale_arriba+pop | 21 |
| 8 | ESTE | 7.267 | fundido+baja+escala | 6 | in_quad (0.297) | 0.57 | 0.448 | -32.0 | 0.0 |  | fundido+pop | 6 |
| 10 | ESTEESELGENERICODEFARMACIA | 7.553 | fundido+baja+pop | 23 | lineal (0.501) | 0.15 | 5.688 | -75.0 | -4.0 |  | corte | 0 |
| 12 | Geen | 9.387 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | sale_arriba+escala | 1 |
| 14 | CAPSULAS ADELGAZANTES MENO | 9.52 | entra_izq | 26 | in_quad (0.155) | 0.99 | 1.021 | 12.0 | -56.0 | seco | fundido+sale_arriba+pop | 23 |
| 16 | Quema Graa | 9.52 | fundido_corto | 26 | back_out (0.368) | 1.26 | 1.001 | 4.4 | -6.0 | seco | fundido | 15 |
| 18 | AOIm | 9.52 | fundido+sube+escala | 26 | in_cubic (1.097) | 0.24 | 0.779 | 36.0 | 2.0 |  | fundido | 18 |
| 21 | MENO QUEMELLEGO HOYPRIMERO | 9.967 | sube+pop | 26 | out_quad (0.211) | 0.66 | 1.523 | 51.0 | -2.0 |  | sale_abajo+pop | 23 |
| 23 | MEND | 12.487 | fundido | 27 | lineal (0.29) | 0.54 | 1.0 | 0.0 | -3.5 |  | fundido+sale_der+pop | 24 |
| 25 | MENO | 12.967 | fundido+entra_der+escala | 27 | in_out_cubic (0.115) | 0.29 | 0.462 | 3.0 | 42.0 |  | fundido+pop | 18 |
| 27 | SEVE | 13.967 | fundido+baja+pop | 25 | in_cubic (0.255) | 0.32 | 1.124 | -50.0 | 4.0 | zoom | fundido | 17 |
| 29 | OPAUSIA | 16.22 | corte | 2 | back_out (0.094) | 0.92 | 0.997 | -1.0 | 0.0 | seco | sale_arriba+pop | 13 |
| 31 | MENOPAUSIA | 19.953 | entra_der | 12 | in_quad (0.221) | 0.99 | 0.987 | 2.0 | 24.0 | seco | fundido_corto | 8 |
| 33 | ELDEFARMACIATRAE30YDURA | 20.687 | fundido+suma_palabras | 21 | lineal (0.07) | 0.16 | 1.026 | -2.0 | -2.0 |  | escala | 18 |
| 35 | ulasde | 22.3 | fundido | 17 | back_out (0.254) | 0.18 | 1.036 | 5.0 | 2.0 | seco | fundido+sale_izq+escala | 12 |
| 37 | sulasdevan | 22.553 | fundido+suma_palabras | 16 | in_out_cubic (0.176) | 0.18 | 1.028 | 2.0 | -2.0 |  | fundido+pierde_palabras | 3 |
| 39 | lilibriohome 50abdom trold | 22.487 | fundido+baja | 12 | out_quad (0.277) | 0.15 | 0.919 | -26.4 | 4.0 | seco | fundido+pierde_palabras | 3 |
| 42 | sulasdle | 23.067 | fundido+suma_palabras | 24 | out_quad (0.234) | 0.28 | 1.021 | 3.0 | 6.0 |  | fundido | 20 |
| 44 | CAPSULAS ADELGAZANTE MENOP | 23.487 | fundido+pop | 27 | out_cubic (0.13) | 0.22 | 1.008 | 4.0 | -8.0 |  | fundido+pierde_palabras | 22 |
| 46 | Roduce Antojnsy Sate | 23.487 | fundido | 24 | back_out (0.186) | 0.46 | 0.949 | 12.0 | -4.0 |  | fundido+pierde_palabras | 25 |
| 48 | MENOPR | 24.487 | fundido+entra_der+pop | 22 | back_out (0.113) | 0.3 | 1.093 | -19.8 | 32.0 |  | fundido | 24 |
| 50 | AHORALOSINGREDIENTES | 25.6 | pop | 5 | in_cubic (0.705) | 1.0 | 1.037 | 2.0 | 0.0 | seco | sale_abajo+escala | 10 |
| 52 | MENOR | 26.487 | fundido+baja+pop | 27 | in_cubic (0.444) | 0.34 | 1.284 | -25.8 | -18.0 |  | fundido+pop | 24 |
| 54 | menc | 28.1 | fundido+baja+pop | 23 | in_cubic (0.516) | 0.32 | 1.186 | -55.0 | 18.0 | seco | fundido+sale_arriba | 10 |
| 56 | TIENECALCIO,MAGNESIO,VITAM | 28.487 | fundido+entra_der+escala | 22 | out_quad (0.257) | 0.17 | 0.862 | -28.0 | 42.0 |  | sale_arriba+pop | 16 |
| 58 | MACA | 32.167 | fundido+pop | 17 | out_cubic (0.321) | 0.49 | 0.781 | 3.4 | 0.0 | seco | fundido | 7 |
| 60 | TODOFORMULADO | 33.587 | fundido+pop | 23 | in_cubic (0.128) | 0.25 | 1.265 | -6.0 | 2.0 |  | fundido | 15 |
| 63 | MENOPAUSIA NOESUN | 35.787 | fundido+sube+escala | 18 | in_out_cubic (0.215) | 0.17 | 0.167 | 63.0 | 62.0 |  | sale_abajo+pop | 20 |
| 65 | GENERICO | 37.553 | fundido+baja+escala | 24 | in_cubic (0.441) | 0.51 | 0.268 | -60.1 | 28.0 | seco | fundido+sale_der | 7 |
| 67 | PARA ESTA | 38.653 | fundido+suma_palabras | 19 | out_quad (0.124) | 0.38 | 0.929 | 1.0 | 2.0 |  | fundido | 5 |
| 69 | ENLA | 40.72 | fundido+suma_palabras | 8 | out_cubic (0.113) | 0.58 | 1.042 | -4.6 | 0.0 |  | fundido+pop | 6 |
| 71 | bICE | 41.367 | fundido+suma_palabras | 6 | in_quad (0.111) | 0.17 | 0.938 | 1.0 | -2.0 |  | fundido | 7 |
| 73 | Ingredientes Objetivos: Eq | 41.653 | fundido_corto | 20 | back_out (0.228) | 0.84 | 1.0 | 0.0 | -0.4 | seco | fundido+sale_abajo+escala | 9 |
| 75 | MENOPAUSIA | 42.933 | fundido+entra_der+escala | 27 | back_out (0.099) | 0.2 | 0.496 | 7.0 | 42.0 |  | fundido+escala | 21 |
| 77 | Control de antojos* Aument | 44.487 | fundido+baja+suma_palabras | 27 | in_out_cubic (0.181) | 0.27 | 0.943 | -19.0 | 1.1 |  | fundido+sale_arriba+escala | 23 |
| 79 | Suplin | 44.853 | escala | 13 | out_cubic (0.199) | 0.91 | 0.838 | 13.0 | 2.0 | seco | fundido | 10 |
| 81 | REBELDE | 45.0 | fundido+escala | 18 | in_cubic (0.372) | 0.53 | 0.6 | -14.0 | -4.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 84 | FARMACIANODICENADA | 45.967 | fundido+baja+escala | 27 | lineal (0.226) | 0.45 | 0.373 | -66.0 | 2.0 | seco | fundido+sale_arriba+pop | 21 |
| 86 | POIQUE | 47.267 | fundido+baja+escala | 18 | in_cubic (0.632) | 0.34 | 0.644 | -50.0 | 3.1 |  | fundido | 9 |
| 88 | Certrildeotrin | 48.933 | fundido+sube+escala | 28 | out_quad (0.25) | 0.55 | 0.619 | 36.0 | 0.0 |  | fundido+sale_abajo | 23 |
| 90 | SINESTIMULANTESAGRESIVOS | 51.067 | fundido+pop | 24 | in_out_cubic (0.346) | 0.17 | 1.355 | -13.0 | -10.0 |  | fundido | 12 |
| 92 | MENOPAUSIA | 55.267 | suma_palabras | 2 | back_out (0.067) | 0.97 | 1.006 | 1.0 | -12.0 | seco | fundido_corto | 12 |
| 94 | menc | 57.2 | fundido+pop | 18 | lineal (0.329) | 0.42 | 1.006 | 0.0 | 0.0 |  | fundido+sale_arriba+escala | 21 |
| 96 | QUEESLATIENDAOFICIAL | 58.453 | fundido | 13 | out_quad (0.151) | 0.44 | 1.04 | -3.0 | 0.0 | seco | escala | 12 |
| 98 | UNOSDIASENLLEGARMEMEPASARO | 60.453 | fundido+sube+escala | 27 | back_out (0.112) | 0.63 | 0.671 | 46.0 | 2.0 |  | pop | 17 |
| 100 | MENCPAUSA | 62.753 | fundido+entra_der+pop | 19 | out_quad (0.217) | 0.15 | 0.94 | 6.0 | 70.0 |  | fundido | 3 |
| 102 | MENOPAUSH | 63.687 | corte | 0 | n/a (corte) (None) | 1.03 | 1.0 | 0.0 | 2.0 | seco | fundido+pierde_palabras | 17 |
| 105 | Ingtedlluus Ol | 63.687 | corte | 0 | n/a (corte) (None) | 1.04 | 1.008 | -1.0 | 0.0 | seco | fundido+pierde_palabras | 9 |
| 107 | Equlbriohomt Equiibioharin | 63.687 | fundido_corto | 9 | back_out (0.271) | 1.14 | 0.989 | -2.0 | 0.0 | seco | fundido+sale_izq+pierde_palabras | 20 |
| 109 | MENOPAUSA | 64.4 | fundido+suma_palabras | 14 | lineal (0.075) | 0.19 | 1.024 | 0.0 | 2.0 |  | fundido+sale_izq+pierde_palabras | 18 |
| 111 | TENES30 DiASPARAPEDIRLA DE | 65.587 | fundido+entra_izq+pop | 21 | in_out_cubic (0.206) | 0.17 | 3.359 | 41.7 | -248.2 |  | corte | 0 |
| 113 | OLFRO | 66.553 | fundido+baja+escala | 25 | in_quad (0.109) | 0.15 | 0.602 | -35.0 | 14.0 |  | sale_arriba+escala | 22 |
| 115 | meno | 67.533 | fundido_corto | 3 | back_out (0.113) | 0.9 | 0.995 | -1.0 | 0.0 | seco | corte | 2 |
| 117 | MENOPAUSIA | 67.52 | entra_izq | 25 | lineal (0.127) | 0.8 | 1.0 | 0.0 | -24.0 | seco | sale_abajo+pop | 24 |
| 119 | MENOPAUSIA | 71.0 | fundido+entra_der+escala | 24 | out_quad (0.219) | 0.61 | 0.585 | 60.0 | 62.0 |  | fundido+sale_der+escala | 19 |
| 121 | MENOPAUSIA | 74.853 | fundido_corto | 15 | back_out (0.243) | 1.01 | 1.0 | 0.0 | 0.0 | seco | fundido | 18 |
| 123 | AHORAAPROBARLOENUNAS SEMAN | 75.553 | fundido+baja+pop | 25 | in_cubic (0.266) | 0.21 | 1.696 | -38.0 | -36.0 |  | sale_arriba+escala | 19 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | MENORAUSIA | 0.0 | 1.013 | 1.01 | — |  |  |  |
| 2 | YLO QUIERO COMPARARCONLOQU | 1.033 | 2.813 | 1.78 | lo quiero comparar con lo | -27 | 673 | 1.03 |
| 4 | PORQUECREOQUEESTOLOCAMBIA | 2.967 | 4.133 | 1.17 | — |  |  | 1.93 |
| 6 | TODOVAMOSAVERLO | 4.553 | 5.913 | 1.36 | todo. Vamos | 473 | 1193 | 1.59 |
| 8 | ESTE | 7.267 | 7.413 | 0.15 | Este | -153 | -107 | 2.71 |
| 10 | ESTEESELGENERICODEFARMACIA | 7.553 | 9.813 | 2.26 | — |  |  | 0.29 |
| 12 | Geen | 9.387 | 9.4 | 0.01 | — |  |  | 1.83 |
| 14 | CAPSULAS ADELGAZANTES MENO | 9.52 | 10.5 | 0.98 | — |  |  | 0.13 |
| 16 | Quema Graa | 9.52 | 10.5 | 0.98 | — |  |  | 0.0 |
| 18 | AOIm | 9.52 | 10.5 | 0.98 | — |  |  | 0.0 |
| 21 | MENO QUEMELLEGO HOYPRIMERO | 9.967 | 11.98 | 2.01 | me llegó hoy. Primero el | -273 | 540 | 0.45 |
| 23 | MEND | 12.487 | 13.533 | 1.05 | Menno | 567 | 1393 | 2.52 |
| 25 | MENO | 12.967 | 14.367 | 1.4 | Menno | 1047 | 2227 | 0.48 |
| 27 | SEVE | 13.967 | 14.78 | 0.81 | se ve | -173 | 420 | 1.0 |
| 29 | OPAUSIA | 16.22 | 16.2 | -0.02 | — |  |  | 2.25 |
| 31 | MENOPAUSIA | 19.953 | 22.333 | 2.38 | — |  |  | 3.73 |
| 33 | ELDEFARMACIATRAE30YDURA | 20.687 | 22.333 | 1.65 | farmacia trae | 107 | 1133 | 0.73 |
| 35 | ulasde | 22.3 | 22.647 | 0.35 | — |  |  | 1.61 |
| 37 | sulasdevan | 22.553 | 22.833 | 0.28 | — |  |  | 0.25 |
| 39 | lilibriohome 50abdom trold | 22.487 | 22.833 | 0.35 | — |  |  | -0.07 |
| 42 | sulasdle | 23.067 | 23.913 | 0.85 | — |  |  | 0.58 |
| 44 | CAPSULAS ADELGAZANTE MENOP | 23.487 | 24.433 | 0.95 | — |  |  | 0.42 |
| 46 | Roduce Antojnsy Sate | 23.487 | 24.533 | 1.05 | — |  |  | 0.0 |
| 48 | MENOPR | 24.487 | 26.013 | 1.53 | — |  |  | 1.0 |
| 50 | AHORALOSINGREDIENTES | 25.6 | 25.547 | -0.05 | los ingredientes. | 720 | -333 | 1.11 |
| 52 | MENOR | 26.487 | 27.533 | 1.05 | — |  |  | 0.89 |
| 54 | menc | 28.1 | 28.547 | 0.45 | Menno | -80 | 27 | 1.61 |
| 56 | TIENECALCIO,MAGNESIO,VITAM | 28.487 | 31.847 | 3.36 | calcio, magnesio, vitamina | -373 | 1247 | 0.39 |
| 58 | MACA | 32.167 | 32.48 | 0.31 | maca | -113 | -20 | 3.68 |
| 60 | TODOFORMULADO | 33.587 | 34.433 | 0.85 | Todo formulado | 327 | 453 | 1.42 |
| 63 | MENOPAUSIA NOESUN | 35.787 | 37.4 | 1.61 | menopausia. No es | 307 | 880 | 2.2 |
| 65 | GENERICO | 37.553 | 38.0 | 0.45 | genérico. | 213 | 200 | 1.77 |
| 67 | PARA ESTA | 38.653 | 39.38 | 0.73 | para esta | -7 | 40 | 1.1 |
| 69 | ENLA | 40.72 | 40.933 | 0.21 | En la | -20 | -27 | 2.07 |
| 71 | bICE | 41.367 | 41.513 | 0.15 | dice | 87 | 13 | 0.65 |
| 73 | Ingredientes Objetivos: Eq | 41.653 | 45.88 | 4.23 | — |  |  | 0.29 |
| 75 | MENOPAUSIA | 42.933 | 43.913 | 0.98 | — |  |  | 1.28 |
| 77 | Control de antojos* Aument | 44.487 | 45.5 | 1.01 | — |  |  | 1.55 |
| 79 | Suplin | 44.853 | 45.913 | 1.06 | — |  |  | 0.37 |
| 81 | REBELDE | 45.0 | 45.74 | 0.74 | rebelde. | 0 | 220 | 0.15 |
| 84 | FARMACIANODICENADA | 45.967 | 47.433 | 1.47 | farmacia no | 107 | 1073 | 0.97 |
| 86 | POIQUE | 47.267 | 47.513 | 0.25 | porque | 7 | 13 | 1.3 |
| 88 | Certrildeotrin | 48.933 | 49.98 | 1.05 | — |  |  | 1.67 |
| 90 | SINESTIMULANTESAGRESIVOS | 51.067 | 52.333 | 1.27 | estimulantes agresivos. | 527 | 93 | 2.13 |
| 92 | MENOPAUSIA | 55.267 | 63.647 | 8.38 | me pasaron | -6013 | 1927 | 4.2 |
| 94 | menc | 57.2 | 58.88 | 1.68 | en | 180 | 1640 | 1.93 |
| 96 | QUEESLATIENDAOFICIAL | 58.453 | 60.3 | 1.85 | tienda oficial. | -407 | 720 | 1.25 |
| 98 | UNOSDIASENLLEGARMEMEPASARO | 60.453 | 62.88 | 2.43 | pasaron el seguimiento | -967 | 560 | 2.0 |
| 100 | MENCPAUSA | 62.753 | 62.833 | 0.08 | me pasaron | 1473 | 1113 | 2.3 |
| 102 | MENOPAUSH | 63.687 | 65.533 | 1.85 | — |  |  | 0.93 |
| 105 | Ingtedlluus Ol | 63.687 | 64.533 | 0.85 | — |  |  | 0.0 |
| 107 | Equlbriohomt Equiibioharin | 63.687 | 64.88 | 1.19 | — |  |  | 0.0 |
| 109 | MENOPAUSA | 64.4 | 64.88 | 0.48 | — |  |  | 0.71 |
| 111 | TENES30 DiASPARAPEDIRLA DE | 65.587 | 67.233 | 1.65 | para pedir la devolución | 107 | 713 | 1.19 |
| 113 | OLFRO | 66.553 | 67.5 | 0.95 | — |  |  | 0.97 |
| 115 | meno | 67.533 | 67.48 | -0.05 | en | -667 | -1040 | 0.98 |
| 117 | MENOPAUSIA | 67.52 | 71.013 | 3.49 | — |  |  | -0.01 |
| 119 | MENOPAUSIA | 71.0 | 72.913 | 1.91 | — |  |  | 3.48 |
| 121 | MENOPAUSIA | 74.853 | 78.3 | 3.45 | — |  |  | 3.85 |
| 123 | AHORAAPROBARLOENUNAS SEMAN | 75.553 | 78.367 | 2.81 | — |  |  | 0.7 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-359 y 276-432
# transiciones detectadas con señal clara: 253
# n=253
# onset_ms (pico de cambio - inicio whisper de la palabra): media=12.8 mediana=0.0 min=-80 max=120
# height del pico (px), n=253: media=154.0 min=90 max=155 mediana=155
# width del pico (px), n=253: media=327.8 min=123 max=358 mediana=353
# duracion hasta asentar (ms desde el pico), n=135: media=160.9 min=80 max=400
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | MENORAUSIA | 53.0 | 17.4 | 50 | 1 | sobre_el_cuello | 0 | 333 | 274 | 139 | 821 |
| 2 | YLO QUIERO COMPARARCON | 76.2 | 61.1 | 48 | 1 | bajo_el_cuello | 368 | 365 | 252 | 115 | 848 |
| 4 | PORQUECREOQUEESTOLOCAM | 78.0 | 56.7 | 46 | 1 | bajo_el_cuello | 395 | 319 | 302 | 126 | 840 |
| 6 | TODOVAMOSAVERLO | 78.0 | 39.8 | 45 | 1 | bajo_el_cuello | 402 | 335 | 287 | 79 | 848 |
| 8 | ESTE | 76.2 | 11.1 | 54 | 1 | sin_cara |  |  |  |  |  |
| 10 | ESTEESELGENERICODEFARM | 77.1 | 60.4 | 85 | 1 | sin_cara |  |  |  |  |  |
| 12 | Geen | 48.8 | 18.3 | 156 | 1 | sin_cara |  |  |  |  |  |
| 14 | CAPSULAS ADELGAZANTES  | 19.4 | 42.2 | 88 | 3 | sin_cara |  |  |  |  |  |
| 16 | Quema Graa | 39.5 | 29.5 | 144 | 1 | sin_cara |  |  |  |  |  |
| 18 | AOIm | 54.0 | 9.7 | 57 | 1 | sin_cara |  |  |  |  |  |
| 21 | MENO QUEMELLEGO HOYPRI | 76.2 | 52.2 | 48 | 1 | sin_cara |  |  |  |  |  |
| 23 | MEND | 49.7 | 8.3 | 36 | 1 | sobre_el_cuello | 0 | 364 | 247 | 39 | 833 |
| 25 | MENO | 52.7 | 11.7 | 51 | 1 | sobre_el_cuello | 0 | 352 | 246 | 71 | 838 |
| 27 | SEVE | 76.2 | 11.9 | 54 | 1 | sin_cara |  |  |  |  |  |
| 29 | OPAUSIA | 40.9 | 21.4 | 231 | 1 | sin_cara |  |  |  |  |  |
| 31 | MENOPAUSIA | 52.1 | 17.2 | 57 | 1 | sobre_el_cuello | 0 | 355 | 275 | 110 | 868 |
| 33 | ELDEFARMACIATRAE30YDUR | 76.2 | 45.3 | 45 | 1 | bajo_el_cuello | 338 | 343 | 269 | 130 | 818 |
| 35 | ulasde | 54.7 | 8.6 | 48 | 1 | sin_cara |  |  |  |  |  |
| 37 | sulasdevan | 46.4 | 13.9 | 54 | 1 | sin_cara |  |  |  |  |  |
| 39 | lilibriohome 50abdom t | 63.7 | 14.2 | 61 | 3 | sin_cara |  |  |  |  |  |
| 42 | sulasdle | 45.9 | 14.2 | 48 | 1 | sin_cara |  |  |  |  |  |
| 44 | CAPSULAS ADELGAZANTE M | 37.5 | 27.0 | 48 | 3 | arriba_de_la_cabeza | 46 | 562 | 390 | 838 | 854 |
| 46 | Roduce Antojnsy Sate | 58.3 | 23.3 | 45 | 2 | bajo_el_cuello | 8 | 562 | 390 | 838 | 854 |
| 48 | MENOPR | 44.5 | 9.2 | 64 | 1 | SOBRE_LA_CARA | -64 | 347 | 270 | 155 | 826 |
| 50 | AHORALOSINGREDIENTES | 78.0 | 53.9 | 45 | 1 | bajo_el_cuello | 394 | 358 | 269 | 120 | 838 |
| 52 | MENOR | 40.3 | 8.6 | 42 | 1 | SOBRE_LA_CARA | -42 | 365 | 255 | 106 | 825 |
| 54 | menc | 70.8 | 13.6 | 318 | 1 | sobre_el_cuello | 0 | 346 | 246 | 151 | 694 |
| 56 | TIENECALCIO,MAGNESIO,V | 76.2 | 64.4 | 54 | 1 | bajo_el_cuello | 159 | 317 | 230 | 169 | 642 |
| 58 | MACA | 78.0 | 14.2 | 54 | 1 | bajo_el_cuello | 369 | 368 | 278 | 152 | 819 |
| 60 | TODOFORMULADO | 78.0 | 39.7 | 48 | 1 | bajo_el_cuello | 544 | 147 | 472 | -1 | 991 |
| 63 | MENOPAUSIA NOESUN | 76.2 | 41.4 | 45 | 1 | bajo_el_cuello | 409 | 375 | 257 | 111 | 889 |
| 65 | GENERICO | 78.0 | 21.4 | 48 | 1 | bajo_el_cuello | 448 | 339 | 286 | 112 | 895 |
| 67 | PARA ESTA | 78.1 | 17.6 | 49 | 1 | bajo_el_cuello | 400 | 342 | 264 | 105 | 845 |
| 69 | ENLA | 76.2 | 12.2 | 54 | 1 | bajo_el_cuello | 387 | 351 | 264 | 89 | 870 |
| 71 | bICE | 76.5 | 11.7 | 45 | 1 | sin_cara |  |  |  |  |  |
| 73 | Ingredientes Objetivos | 56.8 | 41.1 | 68 | 5 | sin_cara |  |  |  |  |  |
| 75 | MENOPAUSIA | 35.0 | 46.1 | 72 | 1 | sin_cara |  |  |  |  |  |
| 77 | Control de antojos* Au | 61.7 | 41.1 | 72 | 2 | sin_cara |  |  |  |  |  |
| 79 | Suplin | 75.4 | 6.4 | 44 | 1 | sin_cara |  |  |  |  |  |
| 81 | REBELDE | 78.0 | 17.8 | 45 | 1 | bajo_el_cuello | 395 | 340 | 279 | 126 | 839 |
| 84 | FARMACIANODICENADA | 78.0 | 38.1 | 45 | 1 | bajo_el_cuello | 213 | 306 | 235 | 167 | 659 |
| 86 | POIQUE | 76.2 | 16.4 | 54 | 1 | sin_cara |  |  |  |  |  |
| 88 | Certrildeotrin | 87.6 | 17.8 | 81 | 1 | sin_cara |  |  |  |  |  |
| 90 | SINESTIMULANTESAGRESIV | 78.0 | 50.7 | 41 | 1 | sin_cara |  |  |  |  |  |
| 92 | MENOPAUSIA | 53.8 | 16.8 | 66 | 1 | sobre_el_cuello | 0 | 359 | 268 | 110 | 857 |
| 94 | menc | 60.9 | 8.2 | 228 | 1 | sobre_el_cuello | 0 | 365 | 268 | 101 | 858 |
| 96 | QUEESLATIENDAOFICIAL | 78.0 | 53.1 | 45 | 1 | bajo_el_cuello | 380 | 344 | 269 | 105 | 824 |
| 98 | UNOSDIASENLLEGARMEMEPA | 76.1 | 65.3 | 53 | 1 | bajo_el_cuello | 380 | 355 | 276 | 88 | 864 |
| 100 | MENCPAUSA | 52.3 | 15.8 | 81 | 1 | sobre_el_cuello | 0 | 343 | 277 | 107 | 859 |
| 102 | MENOPAUSH | 40.7 | 35.0 | 87 | 1 | sin_cara |  |  |  |  |  |
| 105 | Ingtedlluus Ol | 52.0 | 19.2 | 33 | 1 | sin_cara |  |  |  |  |  |
| 107 | Equlbriohomt Equiibioh | 62.6 | 26.8 | 52 | 7 | sin_cara |  |  |  |  |  |
| 109 | MENOPAUSA | 42.0 | 34.7 | 69 | 1 | sin_cara |  |  |  |  |  |
| 111 | TENES30 DiASPARAPEDIRL | 76.1 | 60.6 | 60 | 1 | sin_cara |  |  |  |  |  |
| 113 | OLFRO | 72.5 | 7.0 | 24 | 1 | sin_cara |  |  |  |  |  |
| 115 | meno | 84.1 | 20.0 | 102 | 1 | bajo_el_cuello | 490 | 349 | 272 | 83 | 847 |
| 117 | MENOPAUSIA | 52.3 | 16.5 | 53 | 1 | sobre_el_cuello | 0 | 347 | 259 | 114 | 864 |
| 119 | MENOPAUSIA | 44.6 | 16.1 | 45 | 1 | SOBRE_LA_CARA | -24 | 377 | 248 | 126 | 862 |
| 121 | MENOPAUSIA | 51.8 | 17.2 | 63 | 1 | sobre_el_cuello | 0 | 335 | 295 | 110 | 843 |
| 123 | AHORAAPROBARLOENUNAS S | 76.2 | 61.4 | 48 | 1 | bajo_el_cuello | 371 | 343 | 293 | 78 | 851 |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «MENORAUSIA» · t=0.66
![0](recortes/ev00_0.66.png)

- familia_tinta: `[('RubikPixels-Regular', 0.901), ('Codystar-Regular', 0.052), ('Silkscreen-Regular', 0.012)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.881), ('ZillaSlabHighlight-Bold', 0.105), ('Redacted-Regular', 0.014)]`
- estilo_letra: `clara`
- color_letra: `#E2D8FF`
- trazo_rel_alto_letra: `0.127`
- contorno_oscuro_px: `6`
- contorno_color: `#B3A8E2`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#A496DF', 'desvio': 18.2}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#E0D9FF', 'contraste': 1.13, 'oscurece_anillo_1a6px': [-13.5, 2.2, 0.0, 0.3, 0.0, -0.3], 'sombra_corrida_px': [10.8, 3.5], 'alto_tinta_px': 13, 'ancho_tinta_px': 71}`

### #21 · «MENO QUEMELLEGO HOYPRIMERO EL» · t=10.88
![21](recortes/ev21_10.88.png)

- familia_tinta: `[('Frijole-Regular', 0.422), ('FreckleFace-Regular', 0.265), ('RubikMarkerHatch-Regular', 0.043)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.812), ('ZillaSlabHighlight-Regular', 0.187), ('Redacted-Regular', 0.001)]`
- estilo_letra: `clara`
- color_letra: `#FFE9FF`
- trazo_rel_alto_letra: `0.144`
- contorno_oscuro_px: `8`
- contorno_color: `#A378BB`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#A165BC', 'desvio': 10.2}`
- mayusculas: `True`
- medida_casa: `no hay cuadro limpio cerca`

### #44 · «CAPSULAS ADELGAZANTE MENOPAUSIA» · t=24.4
![44](recortes/ev44_24.40.png)

- familia_tinta: `[('Splash-Regular', 0.135), ('Redacted-Regular', 0.102), ('RubikBubbles-Regular', 0.035)]`
- familia_tal_cual: `[('Redacted-Regular', 0.478), ('FlowBlock-Regular', 0.191), ('ZillaSlabHighlight-Regular', 0.059)]`
- estilo_letra: `oscura`
- color_letra: `#40315B`
- trazo_rel_alto_letra: `1.833`
- contorno_oscuro_px: `0`
- contorno_color: `#524079`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#443262', 'desvio': 33.0}`
- mayusculas: `True`
- interlinea_rel: `1.16`
- tamano_renglones: `[0.0266, 0.0235, 0.0203]`
- medida_casa: `no hay cuadro limpio cerca`

### #67 · «PARA ESTA» · t=39.4
![67](recortes/ev67_39.40.png)

- familia_tinta: `[('Blaka-Regular', 0.138), ('HanaleiFill-Regular', 0.117), ('BungeeColor-Regular', 0.101)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.478), ('ZillaSlabHighlight-Regular', 0.384), ('Redacted-Regular', 0.129)]`
- estilo_letra: `clara`
- color_letra: `#FFE8FF`
- trazo_rel_alto_letra: `0.142`
- contorno_oscuro_px: `5`
- contorno_color: `#BA89CA`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#B97BCE', 'desvio': 8.9}`
- mayusculas: `True`

### #86 · «POIQUE» · t=47.88
![86](recortes/ev86_47.88.png)

- familia_tinta: `[('RubikGemstones-Regular', 0.174), ('NewRocker-Regular', 0.14), ('RubikStorm-Regular', 0.075)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.868), ('ZillaSlabHighlight-Regular', 0.113), ('Redacted-Regular', 0.017)]`
- estilo_letra: `clara`
- color_letra: `#FFEDFF`
- trazo_rel_alto_letra: `0.129`
- contorno_oscuro_px: `8`
- contorno_color: `#B78CDB`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#B579E1', 'desvio': 9.4}`
- mayusculas: `True`
- medida_casa: `no hay cuadro limpio cerca`

### #105 · «Ingtedlluus Ol» · t=64.4
![105](recortes/ev105_64.40.png)

- familia_tinta: `[('KarlaTamilInclined-Bold', 0.005), ('BarlowCondensed-MediumItalic', 0.005), ('AdobeBlank-Regular', 0.003)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.616), ('Redacted-Regular', 0.259), ('ZillaSlabHighlight-Bold', 0.116)]`
- estilo_letra: `oscura`
- mayusculas: `False`
- medida_casa: `no hay cuadro limpio cerca`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | MENORAUSIA |  | 1.01 | 0.5 | True | — |  |
| 2 | YLO QUIERO COMPARARCONLOQU | 0.79 | 1.78 | 1.5 | True | — |  |
| 4 | PORQUECREOQUEESTOLOCAMBIA |  | 1.17 | 1.25 | False | — |  |
| 6 | TODOVAMOSAVERLO | 0.72 | 1.36 | 0.75 | True | — |  |
| 8 | ESTE | 1.0 | 0.15 | 0.5 | False | — |  |
| 10 | ESTEESELGENERICODEFARMACIA |  | 2.26 | 2.05 | True | ESTEESELGENERICODEFARMACIA | #B56AD1 |
| 12 | Geen |  | 0.01 | 0.5 | False | — |  |
| 14 | CAPSULAS ADELGAZANTES MENO |  | 0.98 | 1.5 | False | — |  |
| 16 | Quema Graa |  | 0.98 | 0.5 | True | — |  |
| 18 | AOIm |  | 0.98 | 0.5 | True | — |  |
| 21 | MENO QUEMELLEGO HOYPRIMERO | 0.85 | 2.01 | 1.3 | True | QUEMELLEGO, HOYPRIMERO | #975FBA |
| 23 | MEND | 0.67 | 1.05 | 0.5 | True | — |  |
| 25 | MENO | 0.89 | 1.4 | 0.5 | True | — |  |
| 27 | SEVE | 0.89 | 0.81 | 0.5 | True | — |  |
| 29 | OPAUSIA |  | -0.02 | 0.5 | False | — |  |
| 31 | MENOPAUSIA |  | 2.38 | 0.5 | True | — |  |
| 33 | ELDEFARMACIATRAE30YDURA | 0.67 | 1.65 | 1.05 | True | — |  |
| 35 | ulasde |  | 0.35 | 0.5 | False | — |  |
| 37 | sulasdevan |  | 0.28 | 0.5 | False | — |  |
| 39 | lilibriohome 50abdom trold |  | 0.35 | 1.3 | False | — |  |
| 42 | sulasdle |  | 0.85 | 0.5 | True | — |  |
| 44 | CAPSULAS ADELGAZANTE MENOP |  | 0.95 | 1.45 | False | — |  |
| 46 | Roduce Antojnsy Sate |  | 1.05 | 0.9 | True | — |  |
| 48 | MENOPR |  | 1.53 | 0.5 | True | — |  |
| 50 | AHORALOSINGREDIENTES | 0.83 | -0.05 | 1.0 | False | — |  |
| 52 | MENOR |  | 1.05 | 0.5 | True | — |  |
| 54 | menc | 0.67 | 0.45 | 0.5 | False | — |  |
| 56 | TIENECALCIO,MAGNESIO,VITAM | 0.71 | 3.36 | 1.8 | True | TIENECALCIO,MAGNESIO,VITAMINAB | #B06FD9 |
| 58 | MACA | 1.0 | 0.31 | 0.5 | False | — |  |
| 60 | TODOFORMULADO | 0.96 | 0.85 | 0.65 | True | — |  |
| 63 | MENOPAUSIA NOESUN | 0.91 | 1.61 | 0.8 | True | — |  |
| 65 | GENERICO | 1.0 | 0.45 | 0.5 | False | — |  |
| 67 | PARA ESTA | 1.0 | 0.73 | 0.5 | True | — |  |
| 69 | ENLA | 0.89 | 0.21 | 0.5 | False | — |  |
| 71 | bICE | 0.75 | 0.15 | 0.5 | False | — |  |
| 73 | Ingredientes Objetivos: Eq |  | 4.23 | 4.25 | False | — |  |
| 75 | MENOPAUSIA |  | 0.98 | 0.5 | True | — |  |
| 77 | Control de antojos* Aument |  | 1.01 | 1.6 | False | — |  |
| 79 | Suplin |  | 1.06 | 0.5 | True | — |  |
| 81 | REBELDE | 1.0 | 0.74 | 0.5 | True | — |  |
| 84 | FARMACIANODICENADA | 0.69 | 1.47 | 0.9 | True | — |  |
| 86 | POIQUE | 0.83 | 0.25 | 0.5 | False | — |  |
| 88 | Certrildeotrin |  | 1.05 | 0.7 | True | — |  |
| 90 | SINESTIMULANTESAGRESIVOS | 0.91 | 1.27 | 1.2 | True | — |  |
| 92 | MENOPAUSIA | 0.6 | 8.38 | 0.5 | True | — |  |
| 94 | menc | 0.67 | 1.68 | 0.5 | True | — |  |
| 96 | QUEESLATIENDAOFICIAL | 0.76 | 1.85 | 1.0 | True | — |  |
| 98 | UNOSDIASENLLEGARMEMEPASARO | 0.67 | 2.43 | 2.0 | True | — |  |
| 100 | MENCPAUSA | 0.63 | 0.08 | 0.5 | False | — |  |
| 102 | MENOPAUSH |  | 1.85 | 0.5 | True | — |  |
| 105 | Ingtedlluus Ol |  | 0.85 | 0.65 | True | — |  |
| 107 | Equlbriohomt Equiibioharin |  | 1.19 | 4.6 | False | — |  |
| 109 | MENOPAUSA |  | 0.48 | 0.5 | False | — |  |
| 111 | TENES30 DiASPARAPEDIRLA DE | 0.71 | 1.65 | 1.7 | False | TENES30, DiASPARAPEDIRLA | #9B5FBC |
| 113 | OLFRO |  | 0.95 | 0.5 | True | — |  |
| 115 | meno | 0.67 | -0.05 | 0.5 | False | — |  |
| 117 | MENOPAUSIA |  | 3.49 | 0.5 | True | — |  |
| 119 | MENOPAUSIA |  | 1.91 | 0.5 | True | — |  |
| 121 | MENOPAUSIA |  | 3.45 | 0.5 | True | — |  |
| 123 | AHORAAPROBARLOENUNAS SEMAN |  | 2.81 | 2.0 | True | — |  |


## Límites

- se midió una muestra de 60 eventos de 126 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
