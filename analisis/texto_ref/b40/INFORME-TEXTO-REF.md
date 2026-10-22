# Texto de la referencia · b40.mp4

- duración 57.8 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (58 con curva de entrada medible)
- datos reusados del caché: OCR propio (138 s, CPU); transcripción b40.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 2, 'fundido': 6, 'fundido+baja+escala': 7, 'corte': 4, 'fundido+baja+pop': 3, 'fundido_corto': 4, 'fundido+sube': 2, 'fundido+entra_der': 3, 'sube+escala': 1, 'pop': 3, 'baja+pop': 1, 'fundido+entra_der+pop': 1, 'entra_izq+pop': 1, 'fundido+entra_izq+pop': 1, 'fundido+escala': 6, 'fundido+entra_izq+escala': 3, 'suma_palabras': 1, 'fundido+sube+pop': 4, 'fundido+sube+escala': 3, 'fundido+pop': 1, 'fundido+entra_der+escala': 2, 'fundido+suma_palabras': 1}
- **easings**: {'out_cubic': 8, 'n/a (corte)': 4, 'n/a (≤3 cuadros)': 1, 'back_out': 7, 'in_cubic': 11, 'in_quad': 8, 'lineal': 5, 'in_out_cubic': 4, 'out_quad': 10}
- **duración de entrada (cuadros)**: mediana 18 · rango 0-27
- **entrada − inicio de la palabra (ms)**: mediana -7 · rango -507…1040
- **relación con la cabeza**: {'bajo_el_cuello': 17, 'sin_cara': 38, 'SOBRE_LA_CARA': 4, 'sobre_el_cuello': 1}
- **y del centro del texto (%)**: mediana 71.1
- **familia (1.ª opción sobre la tinta)**: {'KarlaTamilInclined-Bold': 1, 'RubikPixels-Regular': 1, 'HanaleiFill-Regular': 2, 'AlegreyaSansSC-ExtraBold': 1, 'Frijole-Regular': 1}
- **lectura insuficiente**: 22
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': True, 'karaoke': None, 'y_centro': 0.716, 'h_letra': 0.0375}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | MENOPAUSIA | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido | 18 |
| 2 | Mdeante) | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 4 | USIA | 0.773 | fundido | 13 | out_cubic (0.098) | 0.26 | 0.99 | -1.0 | 0.0 |  | fundido+pop | 5 |
| 6 | neno | 2.04 | fundido+baja+escala | 9 | out_cubic (0.171) | 0.37 | 0.726 | -50.0 | 4.0 |  | fundido+sale_arriba+pop | 11 |
| 8 | Bookmarks focus_planning M | 3.407 | corte | 0 | n/a (corte) (None) | 0.98 | 0.998 | 3.0 | 0.0 | seco | fundido+sale_abajo+escala | 16 |
| 10 | View | 3.407 | corte | 0 | n/a (corte) (None) | 0.97 | 0.992 | 1.0 | 0.0 | seco | corte | 0 |
| 12 | oyos-OutlookWeb QOutiook.c | 3.34 | fundido+baja+pop | 2 | n/a (≤3 cuadros) (None) | 0.15 | 1.228 | -89.0 | -2.0 | seco | sale_arriba+pierde_palabras | 1 |
| 14 | ahook | 3.407 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 16 | legrees | 3.407 | fundido_corto | 9 | back_out (0.205) | 0.94 | 1.0 | 0.0 | 0.0 | seco | fundido+pierde_palabras | 24 |
| 18 | Manifestl | 3.573 | fundido+baja+escala | 21 | back_out (0.191) | 0.15 | 0.61 | -92.2 | 2.0 | seco | fundido | 13 |
| 20 | DESCONOCID | 3.673 | fundido+baja+escala | 19 | in_cubic (0.471) | 0.58 | 0.768 | -33.0 | 0.0 |  | fundido+sale_arriba+pop | 12 |
| 22 | foficity drace face ty sky | 4.44 | fundido+sube | 12 | in_quad (0.105) | 0.17 | 0.967 | 25.3 | 0.0 |  | fundido+sale_abajo+escala | 14 |
| 24 | Outlook.com | 5.173 | fundido+sube | 5 | in_cubic (0.123) | 0.16 | 0.923 | 22.0 | 4.0 |  | fundido+sale_abajo+escala | 20 |
| 26 | DEFACEBOO | 4.907 | fundido | 14 | in_quad (0.126) | 0.16 | 1.013 | 2.0 | 0.0 | desenfoque | fundido | 20 |
| 28 | faceb | 4.473 | fundido+entra_der | 26 | in_cubic (0.475) | 0.21 | 0.969 | 5.0 | 32.0 |  | fundido_corto | 18 |
| 30 | meno | 5.34 | sube+escala | 12 | in_cubic (5.503) | 0.98 | 0.928 | 17.8 | -8.0 | seco | fundido+sale_arriba+pop | 19 |
| 32 | ASi QUELOPEDi VAMOSA | 6.107 | fundido+baja+pop | 23 | in_cubic (0.378) | 0.16 | 0.223 | -93.0 | -4.0 |  | fundido+pop | 21 |
| 34 | PAQUETE | 8.307 | pop | 17 | lineal (0.258) | 0.88 | 1.65 | -2.0 | 2.0 |  | fundido+pop | 21 |
| 36 | CAPSULAS MENOPAUSIA Regula | 9.207 | baja+pop | 20 | in_cubic (0.374) | 0.82 | 1.041 | -35.0 | 4.0 | seco | fundido+pop | 24 |
| 38 | Antojos y Sofocos Energia  | 9.207 | fundido_corto | 17 | back_out (0.227) | 0.85 | 0.998 | -1.0 | -6.0 | seco | fundido+sale_abajo | 24 |
| 40 | CAPSULAS ADELGAZANTES MENO | 9.807 | fundido+entra_der+pop | 17 | in_out_cubic (0.195) | 0.15 | 0.981 | -20.0 | 21.0 |  | fundido+sale_izq | 19 |
| 42 | ADENTRO VIENEEL FRASCO | 11.707 | entra_izq+pop | 19 | out_quad (0.124) | 0.74 | 0.354 | 13.0 | -110.0 | seco | sale_arriba+pop | 18 |
| 44 | MENOPAUSIA | 13.473 | fundido+baja+pop | 27 | in_cubic (1.001) | 0.42 | 1.315 | -22.0 | -5.7 |  | fundido+escala | 17 |
| 46 | PREMIUM | 14.64 | fundido+entra_izq+pop | 22 | in_quad (0.286) | 0.17 | 0.667 | 11.0 | -96.0 | zoom | fundido+sale_arriba+pop | 22 |
| 48 | QUE TE DURAN DOS MESES | 16.573 | fundido+escala | 23 | out_quad (0.21) | 0.55 | 0.977 | 3.0 | 0.5 |  | sale_abajo+escala | 18 |
| 50 | COMPI | 17.94 | fundido | 7 | out_cubic (0.165) | 0.65 | 0.997 | -0.6 | 0.0 | seco | escala | 22 |
| 52 | BASTANTEBIEN | 18.473 | fundido+entra_izq+escala | 26 | out_quad (0.209) | 0.37 | 0.694 | -41.0 | -54.0 | seco | sale_arriba+pop | 8 |
| 54 | Ingredientes Objetivos: Eq | 19.34 | fundido_corto | 3 | back_out (0.11) | 0.92 | 1.007 | 2.0 | 4.0 | seco | fundido_corto | 7 |
| 56 | ENLAE | 19.807 | suma_palabras | 15 | out_cubic (0.187) | 0.66 | 1.032 | 5.0 | 10.0 | seco | fundido+sale_der+pierde_palabras | 14 |
| 58 | TODOFORMULADOP | 21.073 | fundido | 22 | out_quad (0.176) | 0.51 | 0.989 | 0.0 | 0.0 | seco | fundido | 13 |
| 61 | REACTIVA ELMETABOLISMO | 23.007 | pop | 26 | in_cubic (0.287) | 0.81 | 0.559 | -9.0 | -4.0 | zoom | escala | 15 |
| 63 | GRASA REBELDE | 25.607 | fundido+escala | 21 | in_cubic (1.071) | 0.5 | 0.869 | 8.0 | -4.0 | zoom | fundido+sale_izq+escala | 22 |
| 65 | MENOPAUSIA | 27.207 | fundido_corto | 10 | back_out (0.21) | 0.96 | 0.993 | -1.0 | -2.0 | seco | sale_der | 7 |
| 67 | MAGNESIO VITAMINA B6 | 28.573 | fundido+sube+pop | 22 | lineal (0.125) | 0.18 | 0.204 | 139.6 | 80.9 | seco | fundido+sale_der+escala | 16 |
| 69 | MACA | 29.973 | fundido+sube+escala | 26 | in_quad (0.167) | 0.31 | 0.172 | 54.6 | 0.0 | seco | corte | 1 |
| 71 | MENOPAUSIA Capsulas devita | 31.24 | corte | 0 | n/a (corte) (None) | 0.96 | 1.0 | 0.0 | -1.0 | seco | corte | 0 |
| 73 | TODO NATURAL | 31.14 | fundido | 22 | back_out (0.212) | 0.46 | 1.011 | -2.0 | -0.5 | seco | corte | 1 |
| 75 | ESTIMULA | 31.473 | fundido+escala | 26 | in_out_cubic (0.16) | 0.15 | 0.122 | 13.0 | -10.4 |  | fundido | 13 |
| 77 | UNA CAPSU | 33.04 | fundido+pop | 25 | in_cubic (0.255) | 0.41 | 1.101 | 1.5 | 8.0 | seco | fundido+escala | 13 |
| 79 | ELDESAYL | 34.207 | fundido+escala | 18 | in_quad (0.204) | 0.59 | 0.743 | -7.0 | 2.0 | desenfoque | fundido+sale_arriba+pop | 18 |
| 81 | EL DESAYUNO Y LISTO ASi | 34.573 | fundido+entra_der+escala | 24 | back_out (0.162) | 0.21 | 0.824 | -50.0 | 162.0 | seco | sale_arriba+escala | 20 |
| 83 | MENOPASIA | 37.04 | fundido+baja+escala | 25 | out_quad (0.145) | 0.25 | 0.845 | -36.0 | 2.0 |  | fundido_corto | 11 |
| 85 | LA TIENDA | 38.04 | fundido+sube+pop | 24 | out_quad (0.283) | 0.63 | 0.378 | 42.0 | 2.0 | seco | fundido | 16 |
| 87 | LA TIENDA OFICIAL TARDO | 38.773 | fundido+sube+escala | 15 | out_quad (0.21) | 0.17 | 0.584 | 87.0 | 2.0 |  | sale_abajo+escala | 21 |
| 89 | enopaudio nuericiono | 41.507 | fundido | 21 | out_cubic (0.049) | 0.19 | 0.903 | 13.0 | 0.0 |  | fundido+sale_arriba+pop | 16 |
| 91 | MENOPAUSIA | 41.507 | fundido+escala | 20 | lineal (0.116) | 0.18 | 0.892 | 11.0 | 5.0 |  | fundido+sale_arriba+escala | 12 |
| 93 | PASARON EL SEGUIMIENTO | 41.473 | fundido+sube+pop | 25 | out_quad (0.277) | 0.51 | 0.154 | 70.0 | 3.0 | seco | escala | 8 |
| 95 | MENOPAUSIA | 43.573 | fundido+entra_der+escala | 23 | in_quad (0.158) | 0.16 | 0.898 | -16.7 | 21.0 |  | fundido+sale_izq+pierde_palabras | 16 |
| 97 | MENOPAUSIA | 44.607 | fundido+entra_der | 18 | out_cubic (0.101) | 0.25 | 0.994 | -1.0 | 106.0 |  | fundido+sale_der | 19 |
| 99 | LA DEVO | 45.807 | fundido+baja+escala | 16 | in_quad (0.079) | 0.51 | 0.857 | -16.0 | -12.0 |  | fundido+escala | 18 |
| 101 | MENOPAUSIA | 46.673 | fundido+entra_izq+escala | 20 | out_cubic (0.131) | 0.27 | 0.824 | 26.6 | -76.0 |  | fundido | 22 |
| 103 | MENOPAUSIA | 48.807 | fundido+entra_izq+escala | 12 | in_out_cubic (0.156) | 0.15 | 0.638 | -45.0 | -54.0 |  | fundido+sale_abajo+escala | 23 |
| 105 | Cipsulas de vitenfis | 49.007 | fundido+suma_palabras | 6 | lineal (0.064) | 0.21 | 0.944 | 7.0 | -2.2 |  | fundido+sale_arriba+escala | 23 |
| 107 | SIN INTERES CON MERCADO | 48.973 | fundido+baja+escala | 26 | out_quad (0.237) | 0.46 | 0.15 | -91.0 | -4.0 |  | fundido_corto | 12 |
| 109 | menc | 50.273 | fundido+baja+escala | 17 | in_quad (0.536) | 0.25 | 0.672 | -95.0 | 10.0 | deslizamiento | fundido+sale_arriba+escala | 21 |
| 111 | Equlllorio hornzonel Greca | 49.973 | fundido+entra_der | 27 | lineal (0.101) | 0.2 | 0.993 | -2.7 | 16.0 |  | fundido+sale_izq | 22 |
| 113 | PAGO | 50.273 | pop | 14 | out_quad (0.355) | 0.93 | 0.993 | -1.0 | -11.8 | seco | fundido+pop | 11 |
| 115 | AHORA A PROBARLO EN UNA | 51.207 | fundido+sube+escala | 18 | out_cubic (0.076) | 0.21 | 0.661 | 58.0 | -2.0 | seco | fundido+sale_izq+escala | 18 |
| 117 | MEFUE | 53.273 | fundido+sube+pop | 18 | in_cubic (0.186) | 0.16 | 0.649 | 53.0 | -6.0 | seco | fundido+sale_der+escala | 21 |
| 119 | LOCO | 55.34 | fundido+escala | 16 | in_out_cubic (0.254) | 0.57 | 0.192 | 7.4 | -2.0 | seco | fundido+sale_arriba+pop | 16 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | MENOPAUSIA | 0.0 | 2.8 | 2.8 | — |  |  |  |
| 2 | Mdeante) | 0.0 | 0.25 | 0.25 | — |  |  | 0.0 |
| 4 | USIA | 0.773 | 0.9 | 0.13 | — |  |  | 0.77 |
| 6 | neno | 2.04 | 2.067 | 0.03 | — |  |  | 1.27 |
| 8 | Bookmarks focus_planning M | 3.407 | 4.833 | 1.43 | — |  |  | 1.37 |
| 10 | View | 3.407 | 5.3 | 1.89 | — |  |  | 0.0 |
| 12 | oyos-OutlookWeb QOutiook.c | 3.34 | 5.333 | 1.99 | — |  |  | -0.07 |
| 14 | ahook | 3.407 | 3.367 | -0.04 | — |  |  | 0.07 |
| 16 | legrees | 3.407 | 4.5 | 1.09 | — |  |  | 0.0 |
| 18 | Manifestl | 3.573 | 5.333 | 1.76 | — |  |  | 0.17 |
| 20 | DESCONOCID | 3.673 | 4.1 | 0.43 | desconocida | -7 | -200 | 0.1 |
| 22 | foficity drace face ty sky | 4.44 | 4.9 | 0.46 | — |  |  | 0.77 |
| 24 | Outlook.com | 5.173 | 5.5 | 0.33 | — |  |  | 0.73 |
| 26 | DEFACEBOO | 4.907 | 5.5 | 0.59 | de Facebook. | 147 | 180 | -0.27 |
| 28 | faceb | 4.473 | 5.3 | 0.83 | Facebook. | -507 | -20 | -0.43 |
| 30 | meno | 5.34 | 7.367 | 2.03 | en | 1040 | 2907 | 0.87 |
| 32 | ASi QUELOPEDi VAMOSA | 6.107 | 6.9 | 0.79 | que lo pedí. Vamos | 307 | 40 | 0.77 |
| 34 | PAQUETE | 8.307 | 8.933 | 0.63 | paquete. | -33 | 153 | 2.2 |
| 36 | CAPSULAS MENOPAUSIA Regula | 9.207 | 10.0 | 0.79 | — |  |  | 0.9 |
| 38 | Antojos y Sofocos Energia  | 9.207 | 10.0 | 0.79 | — |  |  | 0.0 |
| 40 | CAPSULAS ADELGAZANTES MENO | 9.807 | 10.367 | 0.56 | — |  |  | 0.6 |
| 42 | ADENTRO VIENEEL FRASCO | 11.707 | 13.333 | 1.63 | Adentro viene el frasco | -33 | 13 | 1.9 |
| 44 | MENOPAUSIA | 13.473 | 15.467 | 1.99 | — |  |  | 1.77 |
| 46 | PREMIUM | 14.64 | 15.433 | 0.79 | premium. | 40 | 253 | 1.17 |
| 48 | QUE TE DURAN DOS MESES | 16.573 | 17.9 | 1.33 | que te duran dos meses | 53 | 40 | 1.93 |
| 50 | COMPI | 17.94 | 18.433 | 0.49 | — |  |  | 1.37 |
| 52 | BASTANTEBIEN | 18.473 | 19.5 | 1.03 | bastante bien. | -347 | 0 | 0.53 |
| 54 | Ingredientes Objetivos: Eq | 19.34 | 22.733 | 3.39 | — |  |  | 0.87 |
| 56 | ENLAE | 19.807 | 20.233 | 0.43 | En la | -33 | 73 | 0.47 |
| 58 | TODOFORMULADOP | 21.073 | 21.7 | 0.63 | todo formulado | 93 | -240 | 1.27 |
| 61 | REACTIVA ELMETABOLISMO | 23.007 | 24.233 | 1.23 | Reactiva al metabolismo, | -53 | 113 | 1.93 |
| 63 | GRASA REBELDE | 25.607 | 26.933 | 1.33 | grasa rebelde. | -113 | 273 | 2.6 |
| 65 | MENOPAUSIA | 27.207 | 28.267 | 1.06 | — |  |  | 1.6 |
| 67 | MAGNESIO VITAMINA B6 | 28.573 | 29.767 | 1.19 | magnesio, vitamina B6, | -167 | 87 | 1.37 |
| 69 | MACA | 29.973 | 30.333 | 0.36 | maca | -507 | -267 | 1.4 |
| 71 | MENOPAUSIA Capsulas devita | 31.24 | 32.733 | 1.49 | — |  |  | 1.27 |
| 73 | TODO NATURAL | 31.14 | 31.233 | 0.09 | Todo natural, | 20 | -387 | -0.1 |
| 75 | ESTIMULA | 31.473 | 32.267 | 0.79 | estimulantes | -367 | -33 | 0.33 |
| 77 | UNA CAPSU | 33.04 | 33.7 | 0.66 | una cápsula | -160 | 0 | 1.57 |
| 79 | ELDESAYL | 34.207 | 34.8 | 0.59 | el desayuno | 67 | 140 | 1.17 |
| 81 | EL DESAYUNO Y LISTO ASi | 34.573 | 35.433 | 0.86 | el desayuno y listo. Así | 433 | -67 | 0.37 |
| 83 | MENOPASIA | 37.04 | 38.867 | 1.83 | MENOARGENTINA | -60 | 1107 | 2.47 |
| 85 | LA TIENDA | 38.04 | 38.867 | 0.83 | la tienda | -480 | 27 | 1.0 |
| 87 | LA TIENDA OFICIAL TARDO | 38.773 | 39.967 | 1.19 | la tienda oficial. Tardó | 253 | -133 | 0.73 |
| 89 | enopaudio nuericiono | 41.507 | 43.467 | 1.96 | — |  |  | 2.73 |
| 91 | MENOPAUSIA | 41.507 | 43.833 | 2.33 | me pasaron | 247 | 2093 | 0.0 |
| 93 | PASARON EL SEGUIMIENTO | 41.473 | 42.5 | 1.03 | pasaron el seguimiento | 33 | 80 | -0.03 |
| 95 | MENOPAUSIA | 43.573 | 44.8 | 1.23 | — |  |  | 2.1 |
| 97 | MENOPAUSIA | 44.607 | 46.9 | 2.29 | — |  |  | 1.03 |
| 99 | LA DEVO | 45.807 | 46.367 | 0.56 | la devolución | -133 | -93 | 1.2 |
| 101 | MENOPAUSIA | 46.673 | 48.967 | 2.29 | — |  |  | 0.87 |
| 103 | MENOPAUSIA | 48.807 | 51.0 | 2.19 | — |  |  | 2.13 |
| 105 | Cipsulas de vitenfis | 49.007 | 51.0 | 1.99 | — |  |  | 0.2 |
| 107 | SIN INTERES CON MERCADO | 48.973 | 50.233 | 1.26 | sin interés con Mercado | -27 | -7 | -0.03 |
| 109 | menc | 50.273 | 50.933 | 0.66 | — |  |  | 1.3 |
| 111 | Equlllorio hornzonel Greca | 49.973 | 50.967 | 0.99 | — |  |  | -0.3 |
| 113 | PAGO | 50.273 | 50.567 | 0.29 | Pago. | 33 | 87 | 0.3 |
| 115 | AHORA A PROBARLO EN UNA | 51.207 | 52.367 | 1.16 | Ahora a probarlo. En unas | 607 | 127 | 0.93 |
| 117 | MEFUE | 53.273 | 53.933 | 0.66 | me fue. | -7 | 193 | 2.07 |
| 119 | LOCO | 55.34 | 55.833 | 0.49 | lo | 0 | 253 | 2.07 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-359 y 336-466
# transiciones detectadas con señal clara: 176
# n=176
# onset_ms (pico de cambio - inicio whisper de la palabra): media=16.1 mediana=0.0 min=-67 max=100
# height del pico (px), n=176: media=122.0 min=13 max=129 mediana=129.0
# width del pico (px), n=176: media=295.4 min=69 max=358 mediana=326.5
# duracion hasta asentar (ms desde el pico), n=133: media=115.8 min=67 max=300
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | MENOPAUSIA | 82.2 | 17.2 | 36 | 1 | bajo_el_cuello | 611 | 445 | 239 | 123 | 971 |
| 2 | Mdeante) | 81.8 | 8.6 | 21 | 1 | bajo_el_cuello | 611 | 445 | 239 | 123 | 971 |
| 4 | USIA | 82.3 | 8.1 | 27 | 1 | bajo_el_cuello | 515 | 407 | 257 | 94 | 869 |
| 6 | neno | 93.6 | 7.2 | 204 | 1 | bajo_el_cuello | 403 | 321 | 267 | 148 | 628 |
| 8 | Bookmarks focus_planni | 48.5 | 37.2 | 156 | 3 | sin_cara |  |  |  |  |  |
| 10 | View | 45.4 | 13.6 | 84 | 1 | sin_cara |  |  |  |  |  |
| 12 | oyos-OutlookWeb QOutio | 56.4 | 58.5 | 166 | 2 | sin_cara |  |  |  |  |  |
| 14 | ahook | 67.7 | 13.9 | 69 | 1 | sin_cara |  |  |  |  |  |
| 16 | legrees | 98.0 | 16.9 | 69 | 1 | sin_cara |  |  |  |  |  |
| 18 | Manifestl | 56.9 | 28.6 | 127 | 1 | sin_cara |  |  |  |  |  |
| 20 | DESCONOCID | 71.1 | 28.9 | 54 | 1 | sin_cara |  |  |  |  |  |
| 22 | foficity drace face ty | 87.7 | 46.9 | 116 | 4 | sin_cara |  |  |  |  |  |
| 24 | Outlook.com | 60.9 | 26.4 | 111 | 1 | bajo_el_cuello | 107 | 458 | 240 | 143 | 914 |
| 26 | DEFACEBOO | 71.4 | 27.8 | 84 | 1 | bajo_el_cuello | 323 | 458 | 240 | 143 | 914 |
| 28 | faceb | 98.3 | 13.9 | 60 | 1 | bajo_el_cuello | 851 | 458 | 240 | 143 | 914 |
| 30 | meno | 81.9 | 7.8 | 207 | 1 | bajo_el_cuello | 503 | 447 | 242 | 118 | 955 |
| 32 | ASi QUELOPEDi VAMOSA | 71.6 | 53.9 | 84 | 1 | bajo_el_cuello | 374 | 456 | 262 | 202 | 962 |
| 34 | PAQUETE | 71.6 | 20.8 | 87 | 1 | bajo_el_cuello | 314 | 424 | 271 | 232 | 902 |
| 36 | CAPSULAS MENOPAUSIA Re | 38.7 | 46.9 | 103 | 8 | sin_cara |  |  |  |  |  |
| 38 | Antojos y Sofocos Ener | 55.4 | 39.4 | 155 | 2 | sin_cara |  |  |  |  |  |
| 40 | CAPSULAS ADELGAZANTES  | 11.3 | 39.2 | 83 | 3 | sin_cara |  |  |  |  |  |
| 42 | ADENTRO VIENEEL FRASCO | 71.5 | 56.4 | 75 | 1 | sin_cara |  |  |  |  |  |
| 44 | MENOPAUSIA | 41.4 | 14.2 | 42 | 1 | SOBRE_LA_CARA | -42 | 410 | 197 | 140 | 887 |
| 46 | PREMIUM | 71.1 | 20.3 | 66 | 1 | sin_cara |  |  |  |  |  |
| 48 | QUE TE DURAN DOS MESES | 71.5 | 43.2 | 81 | 1 | sin_cara |  |  |  |  |  |
| 50 | COMPI | 71.1 | 14.4 | 66 | 1 | bajo_el_cuello | 218 | 454 | 155 | 166 | 806 |
| 52 | BASTANTEBIEN | 71.6 | 27.5 | 60 | 1 | sin_cara |  |  |  |  |  |
| 54 | Ingredientes Objetivos | 57.7 | 41.7 | 74 | 5 | sin_cara |  |  |  |  |  |
| 56 | ENLAE | 71.1 | 14.7 | 60 | 1 | sin_cara |  |  |  |  |  |
| 58 | TODOFORMULADOP | 71.4 | 45.6 | 84 | 1 | sin_cara |  |  |  |  |  |
| 61 | REACTIVA ELMETABOLISMO | 71.7 | 50.8 | 70 | 1 | bajo_el_cuello | 325 | 87 | 864 | 798 | 904 |
| 63 | GRASA REBELDE | 71.7 | 29.7 | 63 | 1 | sin_cara |  |  |  |  |  |
| 65 | MENOPAUSIA | 45.1 | 16.3 | 51 | 1 | SOBRE_LA_CARA | -51 | 460 | 153 | 144 | 806 |
| 67 | MAGNESIO VITAMINA B6 | 71.6 | 41.0 | 72 | 1 | sin_cara |  |  |  |  |  |
| 69 | MACA | 71.0 | 14.2 | 57 | 1 | sin_cara |  |  |  |  |  |
| 71 | MENOPAUSIA Capsulas de | 36.5 | 45.6 | 86 | 2 | sin_cara |  |  |  |  |  |
| 73 | TODO NATURAL | 71.3 | 33.3 | 81 | 1 | sin_cara |  |  |  |  |  |
| 75 | ESTIMULA | 71.1 | 20.8 | 60 | 1 | sin_cara |  |  |  |  |  |
| 77 | UNA CAPSU | 70.8 | 23.9 | 60 | 1 | sin_cara |  |  |  |  |  |
| 79 | ELDESAYL | 70.9 | 21.4 | 48 | 1 | bajo_el_cuello | 228 | 456 | 160 | 111 | 810 |
| 81 | EL DESAYUNO Y LISTO AS | 71.7 | 53.6 | 102 | 1 | bajo_el_cuello | 208 | 449 | 155 | 109 | 802 |
| 83 | MENOPASIA | 10.5 | 50.6 | 144 | 1 | sin_cara |  |  |  |  |  |
| 85 | LA TIENDA | 71.0 | 21.1 | 51 | 1 | sin_cara |  |  |  |  |  |
| 87 | LA TIENDA OFICIAL TARD | 71.6 | 53.3 | 89 | 1 | bajo_el_cuello | 233 | 455 | 154 | 109 | 823 |
| 89 | enopaudio nuericiono | 28.6 | 11.7 | 39 | 2 | sin_cara |  |  |  |  |  |
| 91 | MENOPAUSIA | 44.0 | 21.9 | 49 | 1 | sin_cara |  |  |  |  |  |
| 93 | PASARON EL SEGUIMIENTO | 71.8 | 57.2 | 65 | 1 | sin_cara |  |  |  |  |  |
| 95 | MENOPAUSIA | 45.6 | 16.3 | 48 | 1 | SOBRE_LA_CARA | -42 | 443 | 157 | 139 | 821 |
| 97 | MENOPAUSIA | 52.8 | 18.9 | 59 | 1 | SOBRE_LA_CARA | -59 | 414 | 146 | 187 | 635 |
| 99 | LA DEVO | 71.2 | 18.9 | 63 | 1 | bajo_el_cuello | 87 | 425 | 149 | 218 | 672 |
| 101 | MENOPAUSIA | 46.2 | 15.8 | 57 | 1 | sobre_el_cuello | 0 | 482 | 154 | 61 | 849 |
| 103 | MENOPAUSIA | 46.1 | 25.8 | 48 | 1 | sin_cara |  |  |  |  |  |
| 105 | Cipsulas de vitenfis | 48.7 | 25.6 | 33 | 1 | sin_cara |  |  |  |  |  |
| 107 | SIN INTERES CON MERCAD | 71.6 | 47.2 | 72 | 1 | sin_cara |  |  |  |  |  |
| 109 | menc | 52.3 | 12.5 | 741 | 1 | sin_cara |  |  |  |  |  |
| 111 | Equlllorio hornzonel G | 57.5 | 23.3 | 39 | 2 | sin_cara |  |  |  |  |  |
| 113 | PAGO | 72.1 | 12.8 | 51 | 1 | sin_cara |  |  |  |  |  |
| 115 | AHORA A PROBARLO EN UN | 71.7 | 60.2 | 63 | 1 | sin_cara |  |  |  |  |  |
| 117 | MEFUE | 71.9 | 16.1 | 66 | 1 | sin_cara |  |  |  |  |  |
| 119 | LOCO | 71.1 | 14.7 | 72 | 1 | bajo_el_cuello | 209 | 464 | 143 | 126 | 800 |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «MENOPAUSIA» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('KarlaTamilInclined-Bold', 0.005), ('BarlowCondensed-MediumItalic', 0.005), ('AdobeBlank-Regular', 0.003)]`
- familia_tal_cual: `[('Redacted-Regular', 0.592), ('FlowBlock-Regular', 0.155), ('FlowCircular-Regular', 0.155)]`
- estilo_letra: `oscura`
- mayusculas: `True`

### #22 · «foficity drace face ty sky083 francis baker hionitvnewzea» · t=4.9
![22](recortes/ev22_4.90.png)

- familia_tinta: `[('RubikPixels-Regular', 0.291), ('IBMPlexSerif-SemiBold', 0.052), ('jsMath-cmbx10', 0.049)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.622), ('Redacted-Regular', 0.204), ('ZillaSlabHighlight-Bold', 0.026)]`
- estilo_letra: `clara`
- color_letra: `#C7CCC8`
- trazo_rel_alto_letra: `0.163`
- contorno_oscuro_px: `0`
- contorno_color: `#C5CAC4`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#C6CAC6', 'desvio': 35.0}`
- mayusculas: `False`
- interlinea_rel: `0.73`
- tamano_renglones: `[0.0719, 0.0812, 0.0734, 0.0718]`
- medida_casa: `{'positivo': True, 'color': '#C6CBC5', 'contraste': 1.01, 'oscurece_anillo_1a6px': [-5.0, 7.0, 2.0, 0.0, 0.0, 0.0], 'sombra_corrida_px': [12.7, 53.3], 'alto_tinta_px': 161, 'ancho_tinta_px': 131}`

### #42 · «ADENTRO VIENEEL FRASCO» · t=12.4
![42](recortes/ev42_12.40.png)

- familia_tinta: `[('HanaleiFill-Regular', 0.58), ('SignikaNegativeSC-Bold', 0.102), ('Frijole-Regular', 0.097)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.846), ('ZillaSlabHighlight-Regular', 0.144), ('Redacted-Regular', 0.007)]`
- estilo_letra: `clara`
- color_letra: `#FFEFFF`
- trazo_rel_alto_letra: `0.092`
- contorno_oscuro_px: `8`
- contorno_color: `#997EDA`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#9470E2', 'desvio': 4.2}`
- mayusculas: `True`
- medida_casa: `no hay cuadro limpio cerca`

### #63 · «GRASA REBELDE» · t=26.4
![63](recortes/ev63_26.40.png)

- familia_tinta: `[('HanaleiFill-Regular', 0.263), ('AlegreyaSansSC-ExtraBold', 0.201), ('Arvo-Bold', 0.18)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.985), ('ZillaSlabHighlight-Regular', 0.015), ('Redacted-Regular', 0.0)]`
- estilo_letra: `clara`
- color_letra: `#FFEFFF`
- trazo_rel_alto_letra: `0.105`
- contorno_oscuro_px: `6`
- contorno_color: `#A182D5`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#9A6FDB', 'desvio': 5.4}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#F6E2FF', 'contraste': 1.03, 'oscurece_anillo_1a6px': [0.7, 7.0, 2.3, 1.0, 0.7, 0.0], 'sombra_corrida_px': [-1.7, -7.3], 'alto_tinta_px': 13, 'ancho_tinta_px': 27}`

### #81 · «EL DESAYUNO Y LISTO ASi» · t=35.4
![81](recortes/ev81_35.40.png)

- familia_tinta: `[('AlegreyaSansSC-ExtraBold', 0.201), ('ZillaSlab-Bold', 0.161), ('Pridi-Bold', 0.135)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.981), ('MontserratSubrayada-Bold', 0.01), ('ZillaSlabHighlight-Regular', 0.008)]`
- estilo_letra: `clara`
- color_letra: `#FFF4FF`
- trazo_rel_alto_letra: `0.067`
- contorno_oscuro_px: `8`
- contorno_color: `#A88DE4`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#A989DD', 'desvio': 26.1}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#A78CF2', 'contraste': 1.36, 'oscurece_anillo_1a6px': [3.0, 4.3, 1.7, 1.5, 1.0, 0.7], 'sombra_corrida_px': [0.2, -8.7], 'alto_tinta_px': 42, 'ancho_tinta_px': 204}`

### #97 · «MENOPAUSIA» · t=45.4
![97](recortes/ev97_45.40.png)

- familia_tinta: `[('Frijole-Regular', 0.268), ('Shojumaru-Regular', 0.115), ('RubikStorm-Regular', 0.101)]`
- familia_tal_cual: `[('Redacted-Regular', 0.832), ('ZillaSlabHighlight-Regular', 0.144), ('ZillaSlabHighlight-Bold', 0.022)]`
- estilo_letra: `clara`
- color_letra: `#E6DDFF`
- trazo_rel_alto_letra: `0.105`
- contorno_oscuro_px: `5`
- contorno_color: `#B0A4E2`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#AB9CEE', 'desvio': 16.1}`
- mayusculas: `True`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | MENOPAUSIA |  | 2.8 | 0.5 | True | — |  |
| 2 | Mdeante) |  | 0.25 | 0.5 | False | — |  |
| 4 | USIA |  | 0.13 | 0.5 | False | — |  |
| 6 | neno |  | 0.03 | 0.5 | False | — |  |
| 8 | Bookmarks focus_planning M |  | 1.43 | 1.5 | False | — |  |
| 10 | View |  | 1.89 | 0.5 | True | — |  |
| 12 | oyos-OutlookWeb QOutiook.c |  | 1.99 | 1.25 | True | — |  |
| 14 | ahook |  | -0.04 | 0.5 | False | — |  |
| 16 | legrees |  | 1.09 | 0.5 | True | — |  |
| 18 | Manifestl |  | 1.76 | 0.5 | True | — |  |
| 20 | DESCONOCID | 0.95 | 0.43 | 0.5 | False | — |  |
| 22 | foficity drace face ty sky |  | 0.46 | 2.35 | False | — |  |
| 24 | Outlook.com |  | 0.33 | 0.5 | False | — |  |
| 26 | DEFACEBOO | 0.9 | 0.59 | 0.5 | True | — |  |
| 28 | faceb | 0.77 | 0.83 | 0.5 | True | — |  |
| 30 | meno | 0.67 | 2.03 | 0.5 | True | — |  |
| 32 | ASi QUELOPEDi VAMOSA | 0.81 | 0.79 | 0.9 | False | — |  |
| 34 | PAQUETE | 1.0 | 0.63 | 0.5 | True | — |  |
| 36 | CAPSULAS MENOPAUSIA Regula |  | 0.79 | 3.2 | False | — |  |
| 38 | Antojos y Sofocos Energia  |  | 0.79 | 1.4 | False | — |  |
| 40 | CAPSULAS ADELGAZANTES MENO |  | 0.56 | 1.5 | False | — |  |
| 42 | ADENTRO VIENEEL FRASCO | 0.98 | 1.63 | 1.0 | True | — |  |
| 44 | MENOPAUSIA |  | 1.99 | 0.5 | True | — |  |
| 46 | PREMIUM | 1.0 | 0.79 | 0.5 | True | — |  |
| 48 | QUE TE DURAN DOS MESES | 1.0 | 1.33 | 0.9 | True | — |  |
| 50 | COMPI |  | 0.49 | 0.5 | False | — |  |
| 52 | BASTANTEBIEN | 0.96 | 1.03 | 0.6 | True | — |  |
| 54 | Ingredientes Objetivos: Eq |  | 3.39 | 4.25 | False | — |  |
| 56 | ENLAE | 0.8 | 0.43 | 0.5 | False | — |  |
| 58 | TODOFORMULADOP | 0.93 | 0.63 | 0.7 | False | — |  |
| 61 | REACTIVA ELMETABOLISMO | 0.93 | 1.23 | 1.05 | True | — |  |
| 63 | GRASA REBELDE | 1.0 | 1.33 | 0.6 | True | — |  |
| 65 | MENOPAUSIA |  | 1.06 | 0.5 | True | — |  |
| 67 | MAGNESIO VITAMINA B6 | 1.0 | 1.19 | 0.85 | True | MAGNESIO | #936FDA |
| 69 | MACA | 1.0 | 0.36 | 0.5 | False | — |  |
| 71 | MENOPAUSIA Capsulas devita |  | 1.49 | 1.35 | True | — |  |
| 73 | TODO NATURAL | 1.0 | 0.09 | 0.55 | False | — |  |
| 75 | ESTIMULA | 0.8 | 0.79 | 0.5 | True | — |  |
| 77 | UNA CAPSU | 0.9 | 0.66 | 0.5 | True | — |  |
| 79 | ELDESAYL | 0.74 | 0.59 | 0.5 | True | — |  |
| 81 | EL DESAYUNO Y LISTO ASi | 1.0 | 0.86 | 0.95 | False | — |  |
| 83 | MENOPASIA | 0.64 | 1.83 | 0.5 | True | — |  |
| 85 | LA TIENDA | 1.0 | 0.83 | 0.5 | True | — |  |
| 87 | LA TIENDA OFICIAL TARDO | 1.0 | 1.19 | 1.0 | True | — |  |
| 89 | enopaudio nuericiono |  | 1.96 | 0.95 | True | — |  |
| 91 | MENOPAUSIA | 0.6 | 2.33 | 0.5 | True | — |  |
| 93 | PASARON EL SEGUIMIENTO | 1.0 | 1.03 | 1.0 | True | — |  |
| 95 | MENOPAUSIA |  | 1.23 | 0.5 | True | — |  |
| 97 | MENOPAUSIA |  | 2.29 | 0.5 | True | — |  |
| 99 | LA DEVO | 0.7 | 0.56 | 0.5 | True | — |  |
| 101 | MENOPAUSIA |  | 2.29 | 0.5 | True | — |  |
| 103 | MENOPAUSIA |  | 2.19 | 0.5 | True | — |  |
| 105 | Cipsulas de vitenfis |  | 1.99 | 0.9 | True | — |  |
| 107 | SIN INTERES CON MERCADO | 1.0 | 1.26 | 1.0 | True | — |  |
| 109 | menc |  | 0.66 | 0.5 | True | — |  |
| 111 | Equlllorio hornzonel Greca |  | 0.99 | 1.65 | False | — |  |
| 113 | PAGO | 1.0 | 0.29 | 0.5 | False | — |  |
| 115 | AHORA A PROBARLO EN UNA | 0.98 | 1.16 | 0.95 | True | — |  |
| 117 | MEFUE | 0.91 | 0.66 | 0.5 | True | — |  |
| 119 | LOCO | 0.67 | 0.49 | 0.5 | False | — |  |


## Límites

- se midió una muestra de 60 eventos de 122 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
