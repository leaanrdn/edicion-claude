# Texto de la referencia · h4.mp4

- duración 82.5 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (59 con curva de entrada medible)
- datos reusados del caché: OCR propio (210 s, CPU); transcripción h4.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 1, 'fundido+baja+pop': 8, 'fundido+baja': 1, 'fundido+baja+escala': 4, 'fundido+pop': 7, 'fundido+entra_izq': 1, 'fundido_corto': 3, 'fundido+entra_izq+escala': 3, 'fundido+sube+escala': 4, 'fundido+entra_der+pop': 1, 'fundido+sube+pop': 3, 'fundido+escala': 4, 'fundido': 8, 'fundido+suma_palabras': 4, 'corte': 3, 'fundido+entra_izq+suma_palabras': 1, 'fundido+entra_der+suma_palabras': 2, 'fundido+sube': 1, 'sube+escala': 1}
- **easings**: {'out_quad': 13, 'out_cubic': 5, 'in_out_cubic': 6, 'lineal': 7, 'back_out': 12, 'in_quad': 4, 'n/a (corte)': 3, 'in_cubic': 9}
- **duración de entrada (cuadros)**: mediana 19 · rango 0-27
- **entrada − inicio de la palabra (ms)**: mediana -140 · rango -4153…1547
- **relación con la cabeza**: {'SOBRE_LA_CARA': 5, 'bajo_el_cuello': 43, 'sin_cara': 11, 'al_costado_de_la_cara': 1}
- **y del centro del texto (%)**: mediana 59.2
- **familia (1.ª opción sobre la tinta)**: {'IBMPlexSansJP-Bold': 1, 'RubikGemstones-Regular': 1, 'MontserratSubrayada-Bold': 1, 'Redacted-Regular': 1, 'ZillaSlabHighlight-Regular': 1, 'Phetsarath-Regular': 1}
- **lectura insuficiente**: 9
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': True, 'karaoke': None, 'y_centro': 0.592, 'h_letra': 0.0302}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | "7 sintomas del tinnitus,  | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 2 | MAS IMPORTANTE | 0.54 | fundido+baja+pop | 21 | out_quad (0.224) | 0.18 | 0.599 | -37.2 | 2.0 |  | fundido+escala | 15 |
| 5 | CUARENTA | 2.507 | fundido+baja | 25 | out_cubic (0.101) | 0.29 | 0.946 | -18.0 | 2.0 |  | fundido+sale_abajo+pop | 18 |
| 7 | TE LO ESCRIBO | 3.607 | fundido+baja+escala | 15 | out_cubic (0.126) | 0.54 | 0.753 | -39.0 | 0.0 | seco | fundido+pop | 14 |
| 10 | SI TE PASAN | 5.507 | fundido+baja+pop | 26 | in_out_cubic (0.185) | 0.36 | 0.737 | -23.6 | -2.0 |  | pop | 19 |
| 12 | ES-LO QUE | 7.973 | fundido+pop | 21 | lineal (0.206) | 0.59 | 1.0 | 6.0 | -6.0 |  | fundido+sale_abajo+escala | 13 |
| 15 | SI ELZUMBIDO | 9.173 | fundido+entra_izq | 21 | out_quad (0.095) | 0.43 | 1.0 | 0.0 | -28.0 | seco | fundido+sale_izq+escala | 23 |
| 17 | GINKGO | 10.94 | fundido_corto | 4 | back_out (0.13) | 0.91 | 1.0 | 0.0 | 0.0 | seco | fundido | 15 |
| 20 | BILOBA | 12.14 | fundido+entra_izq+escala | 19 | in_quad (0.167) | 0.54 | 0.553 | 8.0 | -141.4 | seco | fundido+sale_abajo+escala | 10 |
| 22 | MILIGRAMOS | 13.007 | fundido+sube+escala | 19 | out_quad (0.153) | 0.28 | 0.736 | 40.5 | 2.0 | seco | fundido+sale_abajo+escala | 24 |
| 25 | MICROCIRCULACION | 14.04 | fundido+entra_der+pop | 24 | back_out (0.312) | 0.32 | 0.968 | -5.0 | 70.0 | seco | sale_abajo+escala | 13 |
| 27 | SIN EL | 15.807 | fundido+sube+pop | 17 | back_out (0.165) | 0.44 | 1.301 | 45.9 | 8.0 | seco | fundido+sale_abajo+escala | 14 |
| 30 | SIGUEN MANDANDO | 17.173 | fundido+pop | 21 | out_quad (0.138) | 0.54 | 0.157 | 4.0 | 6.0 | seco | sale_izq+pierde_palabras | 10 |
| 32 | SI EL PITIDO | 18.673 | fundido+escala | 17 | out_cubic (0.117) | 0.16 | 1.006 | 1.0 | -10.0 | seco | fundido+sale_der+escala | 23 |
| 35 | NECESITASL | 20.773 | fundido | 15 | back_out (0.109) | 0.15 | 0.984 | 2.0 | -2.0 | seco | fundido+pierde_palabras | 12 |
| 37 | L-Teanina 200 mg | 20.74 | fundido+suma_palabras | 12 | back_out (0.071) | 0.33 | 0.969 | -11.0 | -4.0 | seco | fundido+pierde_palabras | 4 |
| 40 | SINTOMA2 | 23.673 | fundido_corto | 3 | back_out (0.174) | 1.22 | 1.004 | -3.0 | -2.0 | fundido | corte | 0 |
| 42 | BAJA EL CORTISOL | 23.673 | fundido | 20 | out_cubic (0.136) | 0.4 | 1.013 | 0.0 | 2.0 | fundido | fundido+sale_abajo+pop | 16 |
| 45 | DE AMPLIFICAR | 26.207 | fundido+sube+escala | 18 | out_quad (0.313) | 0.44 | 0.846 | 23.7 | 2.0 |  | fundido | 24 |
| 47 | SI TE DESPIERTA | 27.507 | fundido+pop | 16 | in_out_cubic (0.022) | 0.23 | 7.7 | -4.0 | 10.0 |  | fundido_corto | 18 |
| 50 | DE LAMADRUGADA | 29.54 | fundido+baja+escala | 21 | in_quad (0.145) | 0.63 | 0.778 | -46.0 | -8.0 |  | sale_der+escala | 22 |
| 52 | FOSFATIDILSERINA | 31.307 | corte | 0 | n/a (corte) (None) | 0.97 | 1.0 | 0.0 | 0.0 | seco | corte | 1 |
| 55 | BAJA EL CORTISOL | 33.107 | fundido | 13 | out_quad (0.1) | 0.23 | 1.032 | 3.0 | 0.0 | fundido | fundido+sale_abajo+escala | 23 |
| 57 | QUE EL CUERPO | 34.607 | fundido+sube+pop | 23 | out_quad (0.274) | 0.28 | 0.449 | 81.2 | -1.0 |  | fundido+sale_arriba+pop | 21 |
| 60 | SI SENTiS | 36.64 | fundido+baja+pop | 21 | in_out_cubic (0.052) | 0.19 | 1.315 | -29.0 | -1.5 |  | fundido+sale_der+pierde_palabras | 18 |
| 62 | NECESITAS | 38.507 | fundido+entra_izq+escala | 25 | lineal (0.456) | 0.25 | 0.164 | 1.0 | -24.0 | seco | fundido+escala | 21 |
| 65 | MILIGRAMOS | 40.373 | fundido_corto | 4 | back_out (0.148) | 0.9 | 1.0 | 0.0 | 0.0 | desenfoque | fundido_corto | 19 |
| 67 | LOS CAPILARES | 41.773 | fundido+suma_palabras | 18 | in_cubic (0.283) | 0.43 | 1.0 | 0.0 | 0.0 |  | fundido | 18 |
| 70 | LA INFLAMACION | 43.54 | fundido+entra_izq+suma_palabras | 16 | in_cubic (1.99) | 0.25 | 1.0 | 0.0 | -20.3 |  | fundido | 9 |
| 72 | SINTOMA 5 | 45.84 | corte | 0 | n/a (corte) (None) | 1.19 | 0.994 | 0.0 | 0.0 | fundido | corte | 0 |
| 75 | CABEZA | 47.007 | fundido+sube+escala | 23 | back_out (0.202) | 0.34 | 0.377 | 99.0 | 8.2 |  | fundido | 11 |
| 77 | MENTRA | 48.107 | fundido+sube+escala | 7 | in_cubic (0.263) | 0.23 | 0.611 | 101.0 | 21.4 |  | fundido+escala | 6 |
| 80 | COBALAMINA | 49.607 | fundido+escala | 22 | out_quad (0.157) | 0.41 | 0.973 | 4.0 | -2.0 | seco | fundido_corto | 8 |
| 82 | SINTOMAS6y7 | 51.573 | corte | 1 | n/a (corte) (None) | 1.25 | 1.004 | 1.0 | 4.0 | fundido | fundido+sale_arriba+pop | 12 |
| 85 | DEL NERVIO | 52.673 | fundido+baja+pop | 11 | back_out (0.131) | 0.45 | 1.067 | -44.0 | -24.0 |  | fundido+sale_izq+pierde_palabras | 8 |
| 87 | YLA SENAL | 53.773 | fundido+baja+pop | 18 | lineal (0.277) | 0.5 | 1.093 | -20.0 | 4.0 | seco | fundido+sale_der+pop | 18 |
| 90 | YPARAMEMORIA | 55.573 | fundido | 13 | out_cubic (0.112) | 0.31 | 0.975 | -6.0 | 2.0 |  | sale_abajo+pop | 12 |
| 92 | PITIDO | 57.34 | fundido+entra_izq+escala | 15 | out_quad (0.271) | 0.15 | 0.83 | -3.4 | -58.0 |  | fundido+pierde_palabras | 17 |
| 95 | MICROGRAMOS | 59.573 | fundido+suma_palabras | 17 | in_cubic (0.213) | 0.21 | 1.0 | -2.0 | -6.0 | seco | fundido+sale_izq+pop | 16 |
| 97 | PICOLIONATO | 61.007 | fundido+escala | 26 | in_cubic (2.657) | 0.27 | 0.908 | 8.0 | -13.7 | seco | fundido+pop | 16 |
| 100 | HCTIVOS | 63.107 | fundido+baja+pop | 23 | in_out_cubic (0.16) | 0.26 | 1.451 | -27.9 | -2.0 |  | fundido+pop | 23 |
| 102 | POR SEPARADO | 63.54 | fundido | 9 | lineal (0.133) | 0.27 | 0.959 | -9.0 | 2.0 |  | fundido+sale_izq+pop | 13 |
| 105 | DISTINTOS | 65.173 | fundido+pop | 21 | back_out (1.669) | 0.51 | 0.896 | -2.9 | 4.0 |  | fundido+sale_arriba+pop | 21 |
| 107 | ES CARO | 65.573 | fundido+entra_der+suma_palabras | 22 | in_cubic (0.253) | 0.44 | 1.0 | 0.0 | 20.0 |  | fundido+sale_abajo+pop | 17 |
| 110 | NADIE | 66.907 | fundido+suma_palabras | 11 | lineal (0.162) | 0.38 | 1.0 | 0.0 | 14.0 |  | fundido+sale_abajo+escala | 13 |
| 112 | SOAILSH | 67.473 | fundido+pop | 27 | out_quad (0.613) | 0.23 | 1.043 | 7.0 | 0.0 |  | fundido+pop | 24 |
| 115 | LABS LIQUIDO UNASOLA MARCA | 68.24 | fundido+sube | 16 | back_out (0.23) | 0.29 | 0.926 | 33.0 | -3.0 | seco | fundido | 15 |
| 117 | 60ml MOUSTAIAACCENTNA | 68.273 | fundido+sube+pop | 17 | out_quad (0.215) | 0.32 | 1.417 | 66.0 | 0.0 | seco | fundido+sale_abajo+pop | 14 |
| 120 | LABS DENNGKTYOU | 68.973 | fundido | 26 | out_quad (0.09) | 0.15 | 1.015 | -1.0 | -4.0 |  | fundido | 5 |
| 122 | AAEENTN | 69.307 | fundido+baja+escala | 16 | in_cubic (0.086) | 0.2 | 0.64 | -46.6 | -6.0 |  | fundido | 5 |
| 125 | MENTRALABSLOS | 70.073 | fundido+entra_der+suma_palabras | 24 | in_quad (0.35) | 0.18 | 0.986 | 4.0 | 48.8 |  | fundido+sale_izq+pop | 20 |
| 127 | MENTRA | 71.907 | fundido | 13 | back_out (0.178) | 0.17 | 1.043 | -7.0 | -8.0 |  | fin del video |  |
| 130 | 7ACTivoS 1FORMULA | 72.573 | fundido+pop | 21 | in_cubic (0.49) | 0.15 | 1.033 | -5.0 | 10.0 |  | fin del video |  |
| 132 | DEBAJO | 72.973 | fundido+escala | 25 | out_quad (0.279) | 0.39 | 1.0 | 0.0 | 0.0 |  | fundido+sale_izq | 17 |
| 135 | SEISSEMANAS | 74.573 | fundido+baja+escala | 24 | lineal (0.179) | 0.17 | 0.849 | -23.0 | -3.5 |  | fundido+sale_der+escala | 13 |
| 137 | 1FORMULA | 76.04 | fundido+baja+pop | 19 | in_cubic (0.779) | 0.18 | 1.667 | -66.0 | 38.0 |  | fundido | 14 |
| 140 | A UN TRES | 77.107 | sube+escala | 22 | in_out_cubic (0.283) | 0.88 | 0.847 | 21.0 | 18.0 |  | fundido+pop | 20 |
| 142 | GRATISTRES | 78.173 | fundido+pop | 21 | in_out_cubic (3.101) | 0.44 | 0.912 | 7.6 | 8.0 |  | sale_abajo+pop | 18 |
| 145 | DEGARANTIA | 79.607 | fundido+baja+pop | 23 | in_quad (0.187) | 0.5 | 0.474 | -60.0 | -10.0 | seco | fundido+sale_abajo+pop | 23 |
| 147 | ESTE VIDEO | 80.54 | fundido | 22 | lineal (0.24) | 0.22 | 0.994 | -3.0 | -2.0 |  | fundido+sale_abajo+pop | 22 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | "7 sintomas del tinnitus,  | 0.0 | 5.4 | 5.4 | — |  |  |  |
| 2 | MAS IMPORTANTE | 0.54 | 1.7 | 1.16 | más importante | -180 | 180 | 0.54 |
| 5 | CUARENTA | 2.507 | 3.3 | 0.79 | — |  |  | 1.97 |
| 7 | TE LO ESCRIBO | 3.607 | 4.2 | 0.59 | Te lo escribo | -13 | 120 | 1.1 |
| 10 | SI TE PASAN | 5.507 | 6.333 | 0.83 | Si te pasan | -13 | -27 | 1.9 |
| 12 | ES-LO QUE | 7.973 | 8.633 | 0.66 | es lo que | -347 | 113 | 2.47 |
| 15 | SI ELZUMBIDO | 9.173 | 9.967 | 0.79 | Si el zumbido | -87 | 127 | 1.2 |
| 17 | GINKGO | 10.94 | 13.9 | 2.96 | ginkgo | -800 | 1700 | 1.77 |
| 20 | BILOBA | 12.14 | 12.967 | 0.83 | biloba | -60 | 447 | 1.2 |
| 22 | MILIGRAMOS | 13.007 | 14.0 | 0.99 | miligramos. | -193 | 160 | 0.87 |
| 25 | MICROCIRCULACION | 14.04 | 15.133 | 1.09 | microcirculación | -420 | 13 | 1.03 |
| 27 | SIN EL | 15.807 | 16.2 | 0.39 | sin él, | 47 | 60 | 1.77 |
| 30 | SIGUEN MANDANDO | 17.173 | 17.767 | 0.59 | siguen mandando | 33 | -33 | 1.37 |
| 32 | SI EL PITIDO | 18.673 | 19.467 | 0.79 | Si el pitido | -247 | -33 | 1.5 |
| 35 | NECESITASL | 20.773 | 22.4 | 1.63 | necesitas l | -547 | 380 | 2.1 |
| 37 | L-Teanina 200 mg | 20.74 | 23.767 | 3.03 | l -etanina 200 | -960 | 847 | -0.03 |
| 40 | SINTOMA2 | 23.673 | 27.567 | 3.89 | — |  |  | 2.93 |
| 42 | BAJA EL CORTISOL | 23.673 | 24.733 | 1.06 | Baja el cortisol | -187 | 53 | 0.0 |
| 45 | DE AMPLIFICAR | 26.207 | 27.5 | 1.29 | de amplificar | -193 | 420 | 2.53 |
| 47 | SI TE DESPIERTA | 27.507 | 28.467 | 0.96 | Si te despierta | -93 | -13 | 1.3 |
| 50 | DE LAMADRUGADA | 29.54 | 30.467 | 0.93 | de la madrugada, | 40 | -53 | 2.03 |
| 52 | FOSFATIDILSERINA | 31.307 | 32.333 | 1.03 | fosfatidilcerina | 47 | -27 | 1.77 |
| 55 | BAJA EL CORTISOL | 33.107 | 33.967 | 0.86 | Baja el cortisol | -93 | 7 | 1.8 |
| 57 | QUE EL CUERPO | 34.607 | 35.4 | 0.79 | que el cuerpo | -353 | -100 | 1.5 |
| 60 | SI SENTiS | 36.64 | 37.3 | 0.66 | Si sentís | -180 | -40 | 2.03 |
| 62 | NECESITAS | 38.507 | 39.4 | 0.89 | necesitas | -433 | 120 | 1.87 |
| 65 | MILIGRAMOS | 40.373 | 40.967 | 0.59 | miligramos. | 33 | -13 | 1.87 |
| 67 | LOS CAPILARES | 41.773 | 42.333 | 0.56 | los capilares | 33 | -47 | 1.4 |
| 70 | LA INFLAMACION | 43.54 | 44.9 | 1.36 | la inflamación | -400 | 240 | 1.77 |
| 72 | SINTOMA 5 | 45.84 | 48.3 | 2.46 | — |  |  | 2.3 |
| 75 | CABEZA | 47.007 | 48.333 | 1.33 | cabeza, | -653 | 253 | 1.17 |
| 77 | MENTRA | 48.107 | 51.667 | 3.56 | mielina | -4153 | -973 | 1.1 |
| 80 | COBALAMINA | 49.607 | 50.567 | 0.96 | metilcobalamina | 7 | -53 | 1.5 |
| 82 | SINTOMAS6y7 | 51.573 | 63.133 | 11.56 | — |  |  | 1.97 |
| 85 | DEL NERVIO | 52.673 | 53.0 | 0.33 | del nervio | 33 | -100 | 1.1 |
| 87 | YLA SENAL | 53.773 | 54.333 | 0.56 | y la señal | 213 | -47 | 1.1 |
| 90 | YPARAMEMORIA | 55.573 | 56.6 | 1.03 | para memoria, | -247 | -20 | 1.8 |
| 92 | PITIDO | 57.34 | 57.867 | 0.53 | pitido | -240 | -93 | 1.77 |
| 95 | MICROGRAMOS | 59.573 | 60.967 | 1.39 | microgramos | -387 | 207 | 2.23 |
| 97 | PICOLIONATO | 61.007 | 62.367 | 1.36 | picolinato | -373 | 347 | 1.43 |
| 100 | HCTIVOS | 63.107 | 65.467 | 2.36 | — |  |  | 2.1 |
| 102 | POR SEPARADO | 63.54 | 64.867 | 1.33 | por separado. | -140 | 467 | 0.43 |
| 105 | DISTINTOS | 65.173 | 65.967 | 0.79 | distintos | -107 | 367 | 1.63 |
| 107 | ES CARO | 65.573 | 66.267 | 0.69 | es caro | -27 | 167 | 0.4 |
| 110 | NADIE | 66.907 | 67.133 | 0.23 | Nadie | -93 | -7 | 1.33 |
| 112 | SOAILSH | 67.473 | 68.5 | 1.03 | — |  |  | 0.57 |
| 115 | LABS LIQUIDO UNASOLA MARCA | 68.24 | 69.233 | 0.99 | meses. Una sola marca | 360 | 173 | 0.77 |
| 117 | 60ml MOUSTAIAACCENTNA | 68.273 | 69.167 | 0.89 | — |  |  | 0.03 |
| 120 | LABS DENNGKTYOU | 68.973 | 69.4 | 0.43 | — |  |  | 0.7 |
| 122 | AAEENTN | 69.307 | 69.4 | 0.09 | — |  |  | 0.33 |
| 125 | MENTRALABSLOS | 70.073 | 71.367 | 1.29 | Mentra Labs. | -287 | 487 | 0.77 |
| 127 | MENTRA | 71.907 | 82.25 | 10.34 | Mentra | 1547 | 11590 | 1.83 |
| 130 | 7ACTivoS 1FORMULA | 72.573 | 82.25 | 9.68 | 7 activos en | 1373 | 10310 | 0.67 |
| 132 | DEBAJO | 72.973 | 73.767 | 0.79 | debajo | -547 | -33 | 0.4 |
| 135 | SEISSEMANAS | 74.573 | 75.667 | 1.09 | semanas | -467 | 267 | 1.6 |
| 137 | 1FORMULA | 76.04 | 76.667 | 0.63 | — |  |  | 1.47 |
| 140 | A UN TRES | 77.107 | 77.867 | 0.76 | a un 3. | 7 | 287 | 1.07 |
| 142 | GRATISTRES | 78.173 | 78.8 | 0.63 | gratis, | -47 | 140 | 1.07 |
| 145 | DEGARANTIA | 79.607 | 80.5 | 0.89 | de garantías. | -153 | 180 | 1.43 |
| 147 | ESTE VIDEO | 80.54 | 81.467 | 0.93 | este video, | -80 | 327 | 0.93 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-719 y 732-783
# transiciones detectadas con señal clara: 228
# n=228
# onset_ms (pico de cambio - inicio whisper de la palabra): media=4.7 mediana=0.0 min=-67 max=100
# height del pico (px), n=228: media=47.8 min=29 max=50 mediana=50.0
# width del pico (px), n=228: media=443.9 min=123 max=718 mediana=444.0
# duracion hasta asentar (ms desde el pico), n=159: media=115.5 min=67 max=333
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | "7 sintomas del tinnit | 14.4 | 79.8 | 73 | 2 | SOBRE_LA_CARA | -6 | 599 | 222 | 344 | 1081 |
| 2 | MAS IMPORTANTE | 59.1 | 55.4 | 75 | 1 | bajo_el_cuello | 220 | 591 | 231 | 359 | 1042 |
| 5 | CUARENTA | 59.2 | 33.3 | 58 | 1 | bajo_el_cuello | 234 | 583 | 252 | 366 | 1046 |
| 7 | TE LO ESCRIBO | 59.2 | 45.4 | 58 | 1 | bajo_el_cuello | 257 | 581 | 270 | 399 | 1069 |
| 10 | SI TE PASAN | 59.1 | 38.0 | 62 | 1 | bajo_el_cuello | 267 | 569 | 277 | 377 | 1083 |
| 12 | ES-LO QUE | 59.3 | 32.6 | 70 | 1 | bajo_el_cuello | 242 | 593 | 245 | 354 | 1058 |
| 15 | SI ELZUMBIDO | 59.2 | 44.4 | 54 | 1 | bajo_el_cuello | 96 | 553 | 259 | 475 | 906 |
| 17 | GINKGO | 85.7 | 48.6 | 97 | 1 | sin_cara |  |  |  |  |  |
| 20 | BILOBA | 59.3 | 22.0 | 56 | 1 | sin_cara |  |  |  |  |  |
| 22 | MILIGRAMOS | 59.2 | 38.1 | 54 | 1 | sin_cara |  |  |  |  |  |
| 25 | MICROCIRCULACION | 59.1 | 60.2 | 63 | 1 | bajo_el_cuello | 83 | 528 | 297 | 488 | 899 |
| 27 | SIN EL | 59.1 | 20.6 | 78 | 1 | bajo_el_cuello | 91 | 562 | 256 | 483 | 915 |
| 30 | SIGUEN MANDANDO | 59.2 | 60.7 | 56 | 1 | bajo_el_cuello | 97 | 552 | 269 | 476 | 909 |
| 32 | SI EL PITIDO | 59.2 | 36.3 | 58 | 1 | bajo_el_cuello | 117 | 531 | 276 | 453 | 929 |
| 35 | NECESITASL | 59.2 | 38.1 | 54 | 1 | sin_cara |  |  |  |  |  |
| 37 | L-Teanina 200 mg | 90.6 | 41.9 | 66 | 1 | sin_cara |  |  |  |  |  |
| 40 | SINTOMA2 | 36.7 | 40.6 | 146 | 1 | al_costado_de_la_cara | 42 | 558 | 258 | 475 | 923 |
| 42 | BAJA EL CORTISOL | 59.1 | 56.5 | 61 | 1 | bajo_el_cuello | 108 | 558 | 258 | 475 | 923 |
| 45 | DE AMPLIFICAR | 59.2 | 46.6 | 58 | 1 | bajo_el_cuello | 127 | 570 | 234 | 446 | 939 |
| 47 | SI TE DESPIERTA | 59.2 | 49.8 | 54 | 1 | bajo_el_cuello | 39 | 288 | 296 | 459 | 849 |
| 50 | DE LAMADRUGADA | 59.2 | 58.9 | 60 | 1 | bajo_el_cuello | 242 | 361 | 333 | 256 | 1056 |
| 52 | FOSFATIDILSERINA | 59.2 | 56.0 | 54 | 1 | bajo_el_cuello | 254 | 432 | 263 | 224 | 1064 |
| 55 | BAJA EL CORTISOL | 59.1 | 56.3 | 62 | 1 | bajo_el_cuello | 222 | 586 | 253 | 385 | 1038 |
| 57 | QUE EL CUERPO | 59.2 | 48.0 | 72 | 1 | bajo_el_cuello | 256 | 594 | 250 | 363 | 1076 |
| 60 | SI SENTiS | 59.0 | 29.3 | 70 | 1 | bajo_el_cuello | 180 | 568 | 266 | 409 | 1002 |
| 62 | NECESITAS | 59.1 | 34.1 | 62 | 1 | bajo_el_cuello | 257 | 560 | 239 | 283 | 1073 |
| 65 | MILIGRAMOS | 59.2 | 38.5 | 58 | 1 | bajo_el_cuello | 210 | 546 | 259 | 342 | 1022 |
| 67 | LOS CAPILARES | 59.2 | 47.4 | 64 | 1 | sin_cara |  |  |  |  |  |
| 70 | LA INFLAMACION | 59.2 | 51.6 | 60 | 1 | sin_cara |  |  |  |  |  |
| 72 | SINTOMA 5 | 40.9 | 48.3 | 176 | 1 | SOBRE_LA_CARA | -119 | 580 | 237 | 409 | 992 |
| 75 | CABEZA | 59.2 | 25.0 | 54 | 1 | bajo_el_cuello | 108 | 582 | 215 | 430 | 918 |
| 77 | MENTRA | 70.4 | 23.3 | 81 | 2 | sin_cara |  |  |  |  |  |
| 80 | COBALAMINA | 59.2 | 40.0 | 55 | 1 | sin_cara |  |  |  |  |  |
| 82 | SINTOMAS6y7 | 36.7 | 42.4 | 116 | 1 | SOBRE_LA_CARA | -116 | 538 | 274 | 416 | 953 |
| 85 | DEL NERVIO | 59.2 | 36.5 | 58 | 1 | bajo_el_cuello | 134 | 536 | 264 | 413 | 946 |
| 87 | YLA SENAL | 59.1 | 33.1 | 70 | 1 | bajo_el_cuello | 187 | 571 | 246 | 412 | 1007 |
| 90 | YPARAMEMORIA | 59.1 | 53.7 | 59 | 1 | bajo_el_cuello | 132 | 563 | 255 | 447 | 947 |
| 92 | PITIDO | 59.2 | 20.7 | 54 | 1 | bajo_el_cuello | 182 | 541 | 314 | 441 | 992 |
| 95 | MICROGRAMOS | 59.2 | 45.8 | 54 | 1 | bajo_el_cuello | 135 | 552 | 274 | 447 | 945 |
| 97 | PICOLIONATO | 59.2 | 40.6 | 54 | 1 | bajo_el_cuello | 183 | 554 | 282 | 426 | 993 |
| 100 | HCTIVOS | 52.9 | 7.3 | 25 | 1 | bajo_el_cuello | 139 | 616 | 143 | 210 | 1056 |
| 102 | POR SEPARADO | 59.2 | 48.2 | 61 | 1 | bajo_el_cuello | 271 | 609 | 179 | 232 | 1085 |
| 105 | DISTINTOS | 59.2 | 31.9 | 62 | 1 | bajo_el_cuello | 262 | 593 | 185 | 239 | 1076 |
| 107 | ES CARO | 59.2 | 27.6 | 64 | 1 | bajo_el_cuello | 259 | 610 | 159 | 220 | 1075 |
| 110 | NADIE | 59.2 | 20.4 | 64 | 1 | bajo_el_cuello | 261 | 582 | 196 | 221 | 1077 |
| 112 | SOAILSH | 54.7 | 7.0 | 32 | 1 | bajo_el_cuello | 194 | 580 | 198 | 246 | 1080 |
| 115 | LABS LIQUIDO UNASOLA M | 57.2 | 54.9 | 67 | 2 | bajo_el_cuello | 229 | 224 | 686 | 567 | 1119 |
| 117 | 60ml MOUSTAIAACCENTNA | 67.5 | 16.9 | 47 | 2 | bajo_el_cuello | 448 | 224 | 686 | 567 | 1119 |
| 120 | LABS DENNGKTYOU | 52.0 | 18.0 | 47 | 2 | bajo_el_cuello | 156 | 598 | 328 | 557 | 1124 |
| 122 | AAEENTN | 67.8 | 7.2 | 38 | 1 | bajo_el_cuello | 486 | 598 | 328 | 557 | 1124 |
| 125 | MENTRALABSLOS | 59.2 | 54.2 | 54 | 1 | sin_cara |  |  |  |  |  |
| 127 | MENTRA | 49.9 | 7.0 | 32 | 1 | sin_cara |  |  |  |  |  |
| 130 | 7ACTivoS 1FORMULA | 28.7 | 45.2 | 182 | 2 | SOBRE_LA_CARA | -348 | 586 | 183 | 223 | 1067 |
| 132 | DEBAJO | 59.2 | 25.2 | 64 | 1 | bajo_el_cuello | 232 | 612 | 144 | 214 | 1048 |
| 135 | SEISSEMANAS | 59.2 | 45.0 | 57 | 1 | bajo_el_cuello | 261 | 624 | 143 | 204 | 1073 |
| 137 | 1FORMULA | 35.2 | 42.8 | 118 | 1 | SOBRE_LA_CARA | -93 | 596 | 171 | 212 | 1075 |
| 140 | A UN TRES | 59.2 | 32.2 | 54 | 1 | bajo_el_cuello | 296 | 611 | 162 | 198 | 1106 |
| 142 | GRATISTRES | 59.2 | 38.7 | 54 | 1 | bajo_el_cuello | 293 | 589 | 189 | 206 | 1103 |
| 145 | DEGARANTIA | 59.1 | 41.1 | 58 | 1 | bajo_el_cuello | 251 | 575 | 196 | 248 | 1065 |
| 147 | ESTE VIDEO | 59.2 | 36.9 | 64 | 1 | bajo_el_cuello | 235 | 549 | 228 | 254 | 1051 |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «"7 sintomas del tinnitus, 7 activos que los atacan"» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('IBMPlexSansJP-Bold', 0.689), ('IBMPlexSansKR-Bold', 0.077), ('IBMPlexSansDevanagari-Bold', 0.055)]`
- familia_tal_cual: `[('MuktaVaani-Bold', 0.177), ('Mukta-Bold', 0.124), ('Lato-Black', 0.102)]`
- estilo_letra: `oscura`
- color_letra: `#000000`
- trazo_rel_alto_letra: `0.085`
- contorno_oscuro_px: `0`
- contorno_color: `#FCFCFC`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 0.4}`
- mayusculas: `False`

### #22 · «MILIGRAMOS» · t=13.9
![22](recortes/ev22_13.90.png)

- familia_tinta: `[('RubikGemstones-Regular', 0.092), ('RubikBubbles-Regular', 0.057), ('Splash-Regular', 0.047)]`
- familia_tal_cual: `[('Redacted-Regular', 0.991), ('FlowBlock-Regular', 0.005), ('ZillaSlabHighlight-Regular', 0.001)]`
- estilo_letra: `oscura`
- color_letra: `#C7CED4`
- trazo_rel_alto_letra: `2.74`
- contorno_oscuro_px: `7`
- contorno_color: `#A69E9D`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#C7CDD4', 'desvio': 26.4}`
- mayusculas: `True`
- medida_casa: `no hay cuadro limpio cerca`

### #50 · «DE LAMADRUGADA» · t=30.4
![50](recortes/ev50_30.40.png)

- familia_tinta: `[('MontserratSubrayada-Bold', 0.584), ('YsabeauSC[wght]', 0.11), ('AlegreyaSansSC-Bold', 0.097)]`
- familia_tal_cual: `[('MontserratSubrayada-Regular', 0.216), ('MontserratSubrayada-Bold', 0.204), ('ZillaSlabHighlight-Bold', 0.178)]`
- estilo_letra: `clara`
- color_letra: `#FFFDFD`
- trazo_rel_alto_letra: `0.099`
- contorno_oscuro_px: `8`
- contorno_color: `#473D3D`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#AB9595', 'desvio': 53.2}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#977F7E', 'contraste': 2.61, 'oscurece_anillo_1a6px': [-25.3, -8.2, -1.3, -0.3, 0.0, 0.0], 'sombra_corrida_px': [155.3, -31.7], 'alto_tinta_px': 42, 'ancho_tinta_px': 149}`

### #75 · «CABEZA» · t=47.9
![75](recortes/ev75_47.90.png)

- familia_tinta: `[('Redacted-Regular', 0.445), ('ZillaSlabHighlight-Regular', 0.329), ('ZillaSlabHighlight-Bold', 0.17)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.549), ('ZillaSlabHighlight-Regular', 0.37), ('Redacted-Regular', 0.056)]`
- estilo_letra: `clara`
- color_letra: `#C5C9D0`
- trazo_rel_alto_letra: `0.153`
- contorno_oscuro_px: `2`
- contorno_color: `#AA9F6F`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#C5C8CF', 'desvio': 35.1}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#B5ABAE', 'contraste': 1.44, 'oscurece_anillo_1a6px': [-15.0, -0.2, -1.5, -2.0, -0.7, 0.0], 'sombra_corrida_px': None, 'alto_tinta_px': 48, 'ancho_tinta_px': 8}`

### #97 · «PICOLIONATO» · t=61.9
![97](recortes/ev97_61.90.png)

- familia_tinta: `[('ZillaSlabHighlight-Regular', 0.733), ('ZillaSlabHighlight-Bold', 0.237), ('Redacted-Regular', 0.021)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.457), ('ZillaSlabHighlight-Bold', 0.376), ('Redacted-Regular', 0.023)]`
- estilo_letra: `clara`
- color_letra: `#CCCBCE`
- trazo_rel_alto_letra: `0.157`
- contorno_oscuro_px: `2`
- contorno_color: `#968B66`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#C9CACD', 'desvio': 33.3}`
- mayusculas: `True`
- medida_casa: `{'positivo': False, 'color': '#626158', 'contraste': 8.5, 'oscurece_anillo_1a6px': [10.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'sombra_corrida_px': None, 'alto_tinta_px': 48, 'ancho_tinta_px': 98}`

### #125 · «MENTRALABSLOS» · t=70.9
![125](recortes/ev125_70.90.png)

- familia_tinta: `[('Phetsarath-Regular', 0.546), ('Inconsolata-UltraExpandedBlack', 0.064), ('Inconsolata-UltraExpandedBold', 0.041)]`
- familia_tal_cual: `[('MyanmarSansPro-Regular', 0.927), ('Yinmar-Regular', 0.053), ('MontserratSubrayada-Regular', 0.01)]`
- estilo_letra: `clara`
- color_letra: `#FFFCFA`
- trazo_rel_alto_letra: `0.112`
- contorno_oscuro_px: `8`
- contorno_color: `#6A4C28`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#D08825', 'desvio': 22.2}`
- mayusculas: `True`
- medida_casa: `no hay cuadro limpio cerca`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | "7 sintomas del tinnitus,  |  | 5.4 | 1.9 | True | — |  |
| 2 | MAS IMPORTANTE | 1.0 | 1.16 | 0.65 | True | IMPORTANTE | #F0CB12 |
| 5 | CUARENTA |  | 0.79 | 0.5 | True | — |  |
| 7 | TE LO ESCRIBO | 1.0 | 0.59 | 0.55 | True | ESCRIBO | #F1CC13 |
| 10 | SI TE PASAN | 1.0 | 0.83 | 0.5 | True | SI | #EFCA11 |
| 12 | ES-LO QUE | 0.94 | 0.66 | 0.5 | True | ES-LO | #F1C911 |
| 15 | SI ELZUMBIDO | 0.96 | 0.79 | 0.55 | True | — |  |
| 17 | GINKGO | 1.0 | 2.96 | 0.5 | True | — |  |
| 20 | BILOBA | 1.0 | 0.83 | 0.5 | True | — |  |
| 22 | MILIGRAMOS | 1.0 | 0.99 | 0.5 | True | — |  |
| 25 | MICROCIRCULACION | 1.0 | 1.09 | 0.8 | True | — |  |
| 27 | SIN EL | 1.0 | 0.39 | 0.5 | False | — |  |
| 30 | SIGUEN MANDANDO | 1.0 | 0.59 | 0.7 | False | SIGUEN | #F1CA10 |
| 32 | SI EL PITIDO | 1.0 | 0.79 | 0.5 | True | PITIDO | #F0CA0E |
| 35 | NECESITASL | 0.95 | 1.63 | 0.5 | True | — |  |
| 37 | L-Teanina 200 mg | 0.79 | 3.03 | 0.5 | True | — |  |
| 40 | SINTOMA2 |  | 3.89 | 0.5 | True | — |  |
| 42 | BAJA EL CORTISOL | 1.0 | 1.06 | 0.7 | True | EL, CORTISOL | #EFCA13 |
| 45 | DE AMPLIFICAR | 1.0 | 1.29 | 0.6 | True | AMPLIFICAR | #F1CA10 |
| 47 | SI TE DESPIERTA | 1.0 | 0.96 | 0.65 | True | DESPIERTA | #F1CA11 |
| 50 | DE LAMADRUGADA | 0.97 | 0.93 | 0.65 | True | LAMADRUGADA | #F3CA0E |
| 52 | FOSFATIDILSERINA | 0.94 | 1.03 | 0.8 | True | — |  |
| 55 | BAJA EL CORTISOL | 1.0 | 0.86 | 0.7 | True | CORTISOL | #EFCB13 |
| 57 | QUE EL CUERPO | 1.0 | 0.79 | 0.55 | True | EL, CUERPO | #F0CB12 |
| 60 | SI SENTiS | 1.0 | 0.66 | 0.5 | True | — |  |
| 62 | NECESITAS | 1.0 | 0.89 | 0.5 | True | — |  |
| 65 | MILIGRAMOS | 1.0 | 0.59 | 0.5 | True | — |  |
| 67 | LOS CAPILARES | 1.0 | 0.56 | 0.6 | False | — |  |
| 70 | LA INFLAMACION | 1.0 | 1.36 | 0.65 | True | — |  |
| 72 | SINTOMA 5 |  | 2.46 | 0.5 | True | — |  |
| 75 | CABEZA | 1.0 | 1.33 | 0.5 | True | — |  |
| 77 | MENTRA | 0.62 | 3.56 | 0.5 | True | — |  |
| 80 | COBALAMINA | 0.8 | 0.96 | 0.5 | True | — |  |
| 82 | SINTOMAS6y7 |  | 11.56 | 0.5 | True | — |  |
| 85 | DEL NERVIO | 1.0 | 0.33 | 0.5 | False | — |  |
| 87 | YLA SENAL | 0.95 | 0.56 | 0.5 | True | SENAL | #F2C910 |
| 90 | YPARAMEMORIA | 0.92 | 1.03 | 0.6 | True | — |  |
| 92 | PITIDO | 1.0 | 0.53 | 0.5 | True | — |  |
| 95 | MICROGRAMOS | 1.0 | 1.39 | 0.55 | True | — |  |
| 97 | PICOLIONATO | 0.95 | 1.36 | 0.55 | True | — |  |
| 100 | HCTIVOS |  | 2.36 | 0.5 | True | — |  |
| 102 | POR SEPARADO | 1.0 | 1.33 | 0.55 | True | — |  |
| 105 | DISTINTOS | 1.0 | 0.79 | 0.5 | True | — |  |
| 107 | ES CARO | 1.0 | 0.69 | 0.5 | True | — |  |
| 110 | NADIE | 1.0 | 0.23 | 0.5 | False | — |  |
| 112 | SOAILSH |  | 1.03 | 0.5 | True | — |  |
| 115 | LABS LIQUIDO UNASOLA MARCA | 0.65 | 0.99 | 1.15 | False | UNASOLA, MARCA | #D9A619 |
| 117 | 60ml MOUSTAIAACCENTNA |  | 0.89 | 0.9 | False | — |  |
| 120 | LABS DENNGKTYOU |  | 0.43 | 0.7 | False | — |  |
| 122 | AAEENTN |  | 0.09 | 0.5 | False | — |  |
| 125 | MENTRALABSLOS | 0.83 | 1.29 | 0.65 | True | — |  |
| 127 | MENTRA | 1.0 | 10.34 | 0.5 | True | — |  |
| 130 | 7ACTivoS 1FORMULA | 0.62 | 9.68 | 0.7 | True | — |  |
| 132 | DEBAJO | 1.0 | 0.79 | 0.5 | True | — |  |
| 135 | SEISSEMANAS | 0.78 | 1.09 | 0.55 | True | — |  |
| 137 | 1FORMULA |  | 0.63 | 0.5 | True | — |  |
| 140 | A UN TRES | 0.67 | 0.76 | 0.5 | True | TRES | #F0C912 |
| 142 | GRATISTRES | 0.75 | 0.63 | 0.5 | True | — |  |
| 145 | DEGARANTIA | 0.91 | 0.89 | 0.5 | True | — |  |
| 147 | ESTE VIDEO | 1.0 | 0.93 | 0.5 | True | — |  |


## Límites

- se midió una muestra de 60 eventos de 150 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
