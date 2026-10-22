# Texto de la referencia · h6.mp4

- duración 66.87 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (54 con curva de entrada medible)
- datos reusados del caché: OCR propio (151 s, CPU); transcripción h6.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 6, 'fundido+entra_der+escala': 3, 'fundido+entra_izq+escala': 2, 'fundido+baja+escala': 2, 'fundido_corto': 7, 'fundido+sube+pop': 3, 'fundido+escala': 5, 'fundido+suma_palabras': 2, 'corte': 7, 'sube+escala': 3, 'fundido': 5, 'entra_der+suma_palabras': 1, 'fundido+sube+escala': 4, 'fundido+entra_izq+pop': 1, 'entra_izq+escala': 1, 'fundido+entra_der+pop': 2, 'fundido+pop': 3, 'escala': 1, 'pop': 1, 'baja': 1}
- **easings**: {'in_cubic': 17, 'in_quad': 4, 'out_cubic': 4, 'in_out_cubic': 3, 'back_out': 10, 'lineal': 4, 'out_quad': 5, 'n/a (corte)': 6, 'n/a (≤3 cuadros)': 1}
- **duración de entrada (cuadros)**: mediana 14 · rango 0-27
- **entrada − inicio de la palabra (ms)**: mediana -127 · rango -1433…860
- **relación con la cabeza**: {'bajo_el_cuello': 51, 'arriba_de_la_cabeza': 1, 'sin_cara': 8}
- **y del centro del texto (%)**: mediana 74.8
- **familia (1.ª opción sobre la tinta)**: {'ZillaSlabHighlight-Bold': 2, 'Almarai-ExtraBold': 1, 'Tomorrow-SemiBold': 1, 'SpaceMono-Bold': 1, 'RubikPixels-Regular': 1}
- **lectura insuficiente**: 7
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.75, 'h_letra': 0.048}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Feafatidilson | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+sale_der+escala | 9 |
| 2 | Hesperidina | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+sale_abajo | 2 |
| 5 | Zinc | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 7 | "7 vasospara frenar el pit | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 10 | tregua nunca | 1.807 | fundido+entra_der+escala | 16 | in_cubic (7.512) | 0.16 | 0.647 | -8.0 | 32.0 |  | fundido | 21 |
| 13 | Zinc | 5.0 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 15 | a estos 7 | 4.973 | fundido+entra_izq+escala | 25 | in_quad (0.137) | 0.2 | 0.221 | 88.0 | -134.0 |  | sale_abajo+escala | 10 |
| 18 | tengo aca | 6.64 | fundido+baja+escala | 21 | in_quad (0.288) | 0.23 | 0.69 | -86.0 | 0.0 |  | fundido+sale_abajo+pop | 14 |
| 20 | estos 7 vasos | 7.673 | fundido_corto | 13 | out_cubic (0.207) | 0.75 | 1.0 | 0.0 | 0.0 |  | fundido | 15 |
| 23 | AcidoFolia | 8.673 | fundido+baja+escala | 16 | in_out_cubic (0.201) | 0.16 | 0.557 | -60.7 | 0.0 |  | fundido+sale_abajo+pop | 22 |
| 26 | Zinc | 8.973 | fundido_corto | 8 | back_out (0.181) | 0.85 | 0.981 | -4.0 | 0.0 |  | fundido+pierde_palabras | 17 |
| 28 | puntual que | 8.973 | fundido+sube+pop | 22 | lineal (0.121) | 0.26 | 1.082 | 15.0 | 0.0 |  | fundido+sale_der+escala | 15 |
| 31 | para | 11.407 | fundido_corto | 9 | back_out (0.189) | 0.82 | 0.939 | -11.0 | 2.0 |  | fundido+sale_abajo+pop | 23 |
| 33 | Zumbido y que | 12.04 | fundido+escala | 21 | out_quad (0.085) | 0.31 | 0.174 | -3.0 | 13.2 |  | sale_arriba+escala | 21 |
| 36 | paranada | 13.473 | fundido+escala | 24 | back_out (0.073) | 0.53 | 0.239 | 12.7 | 8.6 |  | fundido+sale_abajo+escala | 12 |
| 39 | todos es el | 15.54 | fundido+suma_palabras | 19 | lineal (0.313) | 0.54 | 0.958 | -6.2 | 2.0 |  | fundido_corto | 5 |
| 41 | Refobdilends | 16.807 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | -2.0 | 0.0 |  | sale_arriba+pop | 6 |
| 44 | AaldoFola | 16.807 | sube+escala | 5 | in_cubic (0.203) | 1.0 | 0.847 | 18.0 | 0.0 |  | fundido+sale_abajo+escala | 11 |
| 46 | Zinc | 16.573 | fundido | 7 | in_quad (0.158) | 0.17 | 1.0 | 0.0 | 0.0 |  | fundido+sale_abajo+pop | 3 |
| 49 | sangre al | 18.973 | entra_der+suma_palabras | 12 | in_cubic (0.328) | 0.72 | 0.906 | -17.0 | 108.0 |  | fundido+sale_izq+pierde_palabras | 17 |
| 52 | donde arranca | 21.073 | fundido+sube+escala | 20 | in_out_cubic (0.085) | 0.63 | 0.299 | 82.0 | 4.0 |  | sale_izq+pop | 13 |
| 54 | Despues va la | 22.473 | fundido+entra_izq+escala | 10 | out_cubic (0.212) | 0.5 | 0.141 | -3.0 | -148.0 |  | fundido | 17 |
| 57 | L-Teanina | 24.14 | fundido | 7 | in_cubic (0.151) | 0.17 | 0.968 | -0.8 | 0.0 |  | sale_arriba+escala | 3 |
| 59 | Ginkgo | 24.207 | fundido | 5 | in_cubic (0.143) | 0.15 | 1.0 | 0.0 | 0.0 |  | sale_arriba+escala | 1 |
| 62 | Cortisol que | 24.107 | fundido+entra_izq+pop | 11 | in_cubic (1.171) | 0.33 | 1.393 | 9.8 | -28.0 |  | fundido+sale_abajo+pop | 24 |
| 65 | profundo de | 28.84 | entra_izq+escala | 14 | out_quad (0.21) | 0.76 | 0.271 | 64.0 | -123.1 |  | fundido+sale_der+pop | 18 |
| 67 | destapa esa | 30.507 | fundido_corto | 11 | back_out (0.221) | 1.0 | 1.038 | -8.2 | 0.0 |  | fundido_corto | 5 |
| 70 | L-Teanina | 31.607 | corte | 0 | n/a (corte) (None) | 1.0 | 1.001 | 0.2 | 0.0 |  | fundido+sale_abajo+pop | 15 |
| 72 | AaidoFola | 31.607 | corte | 0 | n/a (corte) (None) | 1.0 | 0.994 | 0.8 | -2.0 |  | fundido+escala | 18 |
| 75 | Oido tapado y | 32.0 | no se aísla la letra (color) |  |  |  |  |  |  |  | sale_abajo+escala | 19 |
| 78 | a poco la | 34.573 | fundido+sube+pop | 15 | in_cubic (0.292) | 0.54 | 1.028 | 15.0 | 0.0 |  | fundido | 19 |
| 80 | nervio auditivo | 35.573 | fundido+entra_der+pop | 23 | in_cubic (0.191) | 0.56 | 0.544 | 17.0 | 74.4 |  | fundido+sale_izq+pop | 19 |
| 83 | hefabddene | 37.04 | fundido | 10 | out_cubic (0.184) | 0.6 | 0.992 | -1.0 | 0.0 |  | fundido+sale_abajo+pop | 14 |
| 85 | del todo esta | 37.707 | fundido+sube+escala | 19 | in_cubic (0.311) | 0.42 | 1.046 | 18.2 | 12.0 |  | fundido | 19 |
| 88 | L-Teanina | 38.573 | fundido+sube+pop | 16 | in_cubic (0.112) | 0.19 | 1.33 | 37.0 | 16.0 |  | corte | 1 |
| 91 | AcidoFolus | 38.673 | fundido | 6 | in_cubic (0.178) | 0.17 | 0.992 | 1.0 | 0.0 |  | corte | 1 |
| 93 | folico y el | 38.573 | fundido+entra_der+escala | 19 | out_quad (0.253) | 0.15 | 0.254 | 91.1 | 201.7 |  | sale_abajo+escala | 12 |
| 96 | Frefatdilson Oido necesita | 41.34 | fundido+sube+escala | 16 | in_cubic (0.567) | 0.5 | 0.166 | 130.0 | 3.2 |  | fundido+escala | 16 |
| 98 | bien cada | 42.807 | fundido+pop | 14 | in_quad (0.314) | 0.47 | 1.0 | 0.0 | 2.0 |  | sale_der+pop | 14 |
| 101 | Tomar los 7 | 44.107 | fundido+entra_der+escala | 22 | in_cubic (0.434) | 0.22 | 0.185 | 0.0 | 26.0 |  | sale_abajo+pop | 11 |
| 104 | Fusfatidilsenn | 46.44 | escala | 11 | in_cubic (0.296) | 0.66 | 0.862 | 9.0 | 0.0 |  | fundido+sale_abajo+escala | 14 |
| 106 | Hesperidine | 46.44 | fundido_corto | 10 | back_out (0.196) | 0.78 | 0.992 | -5.0 | 0.0 |  | fundido+sale_abajo+escala | 20 |
| 109 | Zinc | 46.44 | fundido_corto | 10 | back_out (0.199) | 0.93 | 0.982 | -7.9 | 0.0 |  | fundido_corto | 15 |
| 111 | ICNTO | 46.973 | fundido+escala | 26 | in_cubic (0.333) | 0.15 | 0.861 | 13.0 | -2.0 |  | fundido | 23 |
| 114 | loscombino | 48.573 | fundido+sube+escala | 23 | out_cubic (0.191) | 0.43 | 0.281 | 32.0 | 24.0 |  | fundido+sale_abajo+escala | 21 |
| 117 | en un solo | 49.507 | fundido+pop | 25 | in_out_cubic (0.31) | 0.17 | 1.17 | -3.9 | 4.7 |  | fundido+sale_arriba+escala | 15 |
| 119 | Fosfatidilserina | 50.973 | corte | 0 | n/a (corte) (None) | 0.93 | 1.0 | 0.0 | 0.0 |  | fundido+sale_der+pierde_palabras | 2 |
| 122 | Pones unas | 51.707 | fundido+escala | 15 | back_out (0.175) | 0.46 | 0.12 | 2.0 | 2.0 |  | sale_der+pierde_palabras | 14 |
| 124 | debajo de la | 52.607 | fundido+entra_der+pop | 20 | out_quad (0.237) | 0.26 | 1.05 | 2.0 | 22.0 |  | fundido+sale_arriba+pop | 20 |
| 127 | Hesperidine | 53.607 | pop | 11 | back_out (0.206) | 0.94 | 1.0 | -2.0 | 0.0 |  | fundido_corto | 3 |
| 130 | Ginkgo | 53.607 | corte | 2 | back_out (0.089) | 0.93 | 1.0 | 0.0 | 0.0 |  | fundido | 6 |
| 132 | "ehita | 53.973 | fundido+escala | 27 | out_quad (0.333) | 0.56 | 0.8 | -0.9 | 0.0 |  | fundido+sale_abajo+pop | 22 |
| 135 | sentra | 54.473 | baja | 27 | lineal (0.141) | 0.73 | 0.963 | -49.5 | 2.0 |  | fundido+escala | 17 |
| 137 | pocos minutos | 55.94 | fundido_corto | 9 | back_out (0.215) | 0.83 | 0.977 | 4.6 | 0.0 |  | fundido+sale_izq+pop | 23 |
| 140 | torrente sanguineo | 58.207 | sube+escala | 12 | in_cubic (0.151) | 0.75 | 0.389 | 76.5 | -47.2 |  | fundido | 2 |
| 143 | 6 semanas | 59.74 | fundido+suma_palabras | 18 | lineal (0.262) | 0.57 | 0.985 | 0.9 | -10.1 |  | fundido+sale_der+escala | 18 |
| 145 | Feafahidilscasi | 61.24 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 |  | fundido+sale_arriba+escala | 7 |
| 148 | AcidoFolie | 61.24 | sube+escala | 1 | n/a (≤3 cuadros) (None) | 1.0 | 0.867 | 16.0 | 0.0 |  | corte | 0 |
| 150 | Zinc | 61.24 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 1.9 |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 153 | aca abajo | 63.64 | fundido+pop | 15 | in_cubic (0.344) | 0.23 | 1.3 | 9.0 | 14.0 |  | fundido+escala | 16 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | Feafatidilson | 0.0 | 7.367 | 7.37 | — |  |  |  |
| 2 | Hesperidina | 0.0 | 7.133 | 7.13 | — |  |  | 0.0 |
| 5 | Zinc | 0.0 | 3.25 | 3.25 | — |  |  | 0.0 |
| 7 | "7 vasospara frenar el pit | 0.0 | 7.2 | 7.2 | — |  |  | 0.0 |
| 10 | tregua nunca | 1.807 | 3.0 | 1.19 | tregua nunca | -233 | 160 | 1.81 |
| 13 | Zinc | 5.0 | 5.25 | 0.25 | — |  |  | 3.19 |
| 15 | a estos 7 | 4.973 | 6.1 | 1.13 | a estos 7 | -547 | -180 | -0.03 |
| 18 | tengo aca | 6.64 | 7.3 | 0.66 | tengo acá. | -80 | 160 | 1.67 |
| 20 | estos 7 vasos | 7.673 | 8.9 | 1.23 | estos 7 vasos | -127 | 40 | 1.03 |
| 23 | AcidoFolia | 8.673 | 12.467 | 3.79 | — |  |  | 1.0 |
| 26 | Zinc | 8.973 | 14.967 | 5.99 | — |  |  | 0.3 |
| 28 | puntual que | 8.973 | 10.4 | 1.43 | puntual que | -587 | 220 | 0.0 |
| 31 | para | 11.407 | 12.467 | 1.06 | para | -273 | 327 | 2.43 |
| 33 | Zumbido y que | 12.04 | 13.433 | 1.39 | zumbido y que | -580 | -107 | 0.63 |
| 36 | paranada | 13.473 | 14.233 | 0.76 | para nada | -467 | -147 | 1.43 |
| 39 | todos es el | 15.54 | 16.133 | 0.59 | todos es el | -120 | -167 | 2.07 |
| 41 | Refobdilends | 16.807 | 22.5 | 5.69 | — |  |  | 1.27 |
| 44 | AaldoFola | 16.807 | 22.833 | 6.03 | — |  |  | 0.0 |
| 46 | Zinc | 16.573 | 22.567 | 5.99 | — |  |  | -0.23 |
| 49 | sangre al | 18.973 | 19.9 | 0.93 | sangre al | -187 | 120 | 2.4 |
| 52 | donde arranca | 21.073 | 21.7 | 0.63 | donde arranca | -107 | -100 | 2.1 |
| 54 | Despues va la | 22.473 | 23.333 | 0.86 | Después va la | -127 | 53 | 1.4 |
| 57 | L-Teanina | 24.14 | 29.733 | 5.59 | L -teanina, | 860 | 5833 | 1.67 |
| 59 | Ginkgo | 24.207 | 29.733 | 5.53 | — |  |  | 0.07 |
| 62 | Cortisol que | 24.107 | 25.5 | 1.39 | cortisol que | -473 | 260 | -0.1 |
| 65 | profundo de | 28.84 | 29.4 | 0.56 | profundo de | -100 | -140 | 4.73 |
| 67 | destapa esa | 30.507 | 31.067 | 0.56 | destapa esa | -33 | -93 | 1.67 |
| 70 | L-Teanina | 31.607 | 37.467 | 5.86 | la vitamina | -1433 | 3967 | 1.1 |
| 72 | AaidoFola | 31.607 | 36.333 | 4.73 | — |  |  | 0.0 |
| 75 | Oido tapado y | 32.0 | 32.933 | 0.93 | oído tapado y | 140 | -107 | 0.39 |
| 78 | a poco la | 34.573 | 35.4 | 0.83 | a poco la | -107 | 200 | 2.57 |
| 80 | nervio auditivo | 35.573 | 36.467 | 0.89 | nervio auditivo | -67 | 167 | 1.0 |
| 83 | hefabddene | 37.04 | 37.433 | 0.39 | — |  |  | 1.47 |
| 85 | del todo esta | 37.707 | 38.4 | 0.69 | del todo están | -73 | 0 | 0.67 |
| 88 | L-Teanina | 38.573 | 44.533 | 5.96 | — |  |  | 0.87 |
| 91 | AcidoFolus | 38.673 | 44.533 | 5.86 | ácido fólico | 73 | 5153 | 0.1 |
| 93 | folico y el | 38.573 | 39.6 | 1.03 | fólico y el | -307 | -180 | -0.1 |
| 96 | Frefatdilson Oido necesita | 41.34 | 41.833 | 0.49 | tu oído necesita | 100 | -247 | 2.77 |
| 98 | bien cada | 42.807 | 43.233 | 0.43 | bien cada | -113 | -207 | 1.47 |
| 101 | Tomar los 7 | 44.107 | 45.1 | 0.99 | Tomar los 7 | -573 | -200 | 1.3 |
| 104 | Fusfatidilsenn | 46.44 | 48.2 | 1.76 | — |  |  | 2.33 |
| 106 | Hesperidine | 46.44 | 47.9 | 1.46 | — |  |  | 0.0 |
| 109 | Zinc | 46.44 | 50.933 | 4.49 | — |  |  | 0.0 |
| 111 | ICNTO | 46.973 | 47.967 | 0.99 | — |  |  | 0.53 |
| 114 | loscombino | 48.573 | 49.4 | 0.83 | los combinó | -27 | 100 | 1.6 |
| 117 | en un solo | 49.507 | 50.933 | 1.43 | en un solo | -593 | 93 | 0.93 |
| 119 | Fosfatidilserina | 50.973 | 51.733 | 0.76 | — |  |  | 1.47 |
| 122 | Pones unas | 51.707 | 52.167 | 0.46 | Pones unas | -193 | -153 | 0.73 |
| 124 | debajo de la | 52.607 | 53.467 | 0.86 | debajo de la | -433 | -113 | 0.9 |
| 127 | Hesperidine | 53.607 | 59.2 | 5.59 | — |  |  | 1.0 |
| 130 | Ginkgo | 53.607 | 59.2 | 5.59 | — |  |  | 0.0 |
| 132 | "ehita | 53.973 | 54.967 | 0.99 | — |  |  | 0.37 |
| 135 | sentra | 54.473 | 58.833 | 4.36 | — |  |  | 0.5 |
| 137 | pocos minutos | 55.94 | 56.467 | 0.53 | pocos minutos | -100 | -173 | 1.47 |
| 140 | torrente sanguineo | 58.207 | 59.167 | 0.96 | torrente sanguíneo. | -93 | 7 | 2.27 |
| 143 | 6 semanas | 59.74 | 60.3 | 0.56 | 6 semanas | -160 | -160 | 1.53 |
| 145 | Feafahidilscasi | 61.24 | 66.333 | 5.09 | — |  |  | 1.5 |
| 148 | AcidoFolie | 61.24 | 65.7 | 4.46 | — |  |  | 0.0 |
| 150 | Zinc | 61.24 | 66.25 | 5.01 | — |  |  | 0.0 |
| 153 | aca abajo | 63.64 | 64.367 | 0.73 | acá abajo, | -360 | -193 | 2.4 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-719 y 1172-1194
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Feafatidilson | 70.1 | 10.4 | 36 | 1 | bajo_el_cuello | 556 | 466 | 425 | 372 | 1148 |
| 2 | Hesperidina | 70.3 | 10.0 | 46 | 1 | bajo_el_cuello | 554 | 466 | 425 | 372 | 1148 |
| 5 | Zinc | 70.8 | 6.5 | 45 | 1 | bajo_el_cuello | 564 | 466 | 425 | 372 | 1148 |
| 7 | "7 vasospara frenar el | 12.8 | 70.7 | 58 | 1 | arriba_de_la_cabeza | 94 | 470 | 420 | 368 | 1147 |
| 10 | tregua nunca | 75.3 | 57.3 | 95 | 1 | bajo_el_cuello | 653 | 454 | 440 | 357 | 1175 |
| 13 | Zinc | 70.8 | 6.5 | 42 | 1 | bajo_el_cuello | 567 | 480 | 417 | 388 | 1149 |
| 15 | a estos 7 | 74.8 | 35.3 | 86 | 1 | bajo_el_cuello | 642 | 481 | 415 | 364 | 1169 |
| 18 | tengo aca | 75.2 | 42.4 | 106 | 1 | sin_cara |  |  |  |  |  |
| 20 | estos 7 vasos | 74.8 | 55.2 | 81 | 1 | sin_cara |  |  |  |  |  |
| 23 | AcidoFolia | 72.3 | 11.5 | 44 | 1 | bajo_el_cuello | 683 | 486 | 413 | 306 | 1237 |
| 26 | Zinc | 74.2 | 6.2 | 47 | 1 | bajo_el_cuello | 718 | 486 | 413 | 306 | 1237 |
| 28 | puntual que | 75.2 | 51.3 | 98 | 1 | bajo_el_cuello | 683 | 507 | 384 | 319 | 1207 |
| 31 | para | 75.2 | 20.9 | 81 | 1 | bajo_el_cuello | 683 | 463 | 415 | 292 | 1200 |
| 33 | Zumbido y que | 75.0 | 62.9 | 105 | 1 | bajo_el_cuello | 626 | 457 | 408 | 306 | 1158 |
| 36 | paranada | 75.0 | 43.0 | 92 | 1 | bajo_el_cuello | 691 | 458 | 433 | 312 | 1218 |
| 39 | todos es el | 74.8 | 43.9 | 80 | 1 | sin_cara |  |  |  |  |  |
| 41 | Refobdilends | 70.2 | 10.4 | 42 | 1 | bajo_el_cuello | 620 | 442 | 468 | 355 | 1214 |
| 44 | AaldoFola | 70.4 | 9.8 | 36 | 1 | bajo_el_cuello | 628 | 442 | 468 | 355 | 1214 |
| 46 | Zinc | 70.7 | 6.5 | 44 | 1 | bajo_el_cuello | 630 | 442 | 468 | 355 | 1214 |
| 49 | sangre al | 75.3 | 39.8 | 98 | 1 | bajo_el_cuello | 696 | 447 | 453 | 347 | 1220 |
| 52 | donde arranca | 75.0 | 62.0 | 92 | 1 | bajo_el_cuello | 662 | 469 | 427 | 359 | 1188 |
| 54 | Despues va la | 75.0 | 57.4 | 87 | 1 | sin_cara |  |  |  |  |  |
| 57 | L-Teanina | 70.4 | 9.4 | 40 | 1 | bajo_el_cuello | 615 | 474 | 431 | 364 | 1203 |
| 59 | Ginkgo | 70.7 | 8.5 | 38 | 1 | bajo_el_cuello | 621 | 474 | 431 | 364 | 1203 |
| 62 | Cortisol que | 75.0 | 50.4 | 103 | 1 | bajo_el_cuello | 672 | 474 | 431 | 364 | 1203 |
| 65 | profundo de | 75.0 | 51.3 | 104 | 1 | bajo_el_cuello | 680 | 468 | 431 | 358 | 1212 |
| 67 | destapa esa | 75.2 | 52.3 | 104 | 1 | sin_cara |  |  |  |  |  |
| 70 | L-Teanina | 70.2 | 9.8 | 40 | 1 | bajo_el_cuello | 579 | 468 | 427 | 351 | 1171 |
| 72 | AaidoFola | 70.4 | 10.6 | 46 | 1 | bajo_el_cuello | 579 | 468 | 427 | 351 | 1171 |
| 75 | Oido tapado y | 75.0 | 58.9 | 108 | 1 | bajo_el_cuello | 637 | 468 | 427 | 351 | 1171 |
| 78 | a poco la | 75.2 | 37.6 | 94 | 1 | bajo_el_cuello | 700 | 470 | 426 | 352 | 1224 |
| 80 | nervio auditivo | 74.7 | 62.6 | 82 | 1 | bajo_el_cuello | 702 | 472 | 429 | 352 | 1228 |
| 83 | hefabddene | 70.1 | 10.4 | 36 | 1 | sin_cara |  |  |  |  |  |
| 85 | del todo esta | 74.8 | 53.5 | 84 | 1 | sin_cara |  |  |  |  |  |
| 88 | L-Teanina | 70.3 | 9.4 | 39 | 1 | bajo_el_cuello | 591 | 498 | 391 | 359 | 1181 |
| 91 | AcidoFolus | 70.4 | 10.2 | 46 | 1 | bajo_el_cuello | 589 | 498 | 391 | 359 | 1181 |
| 93 | folico y el | 74.9 | 39.4 | 104 | 1 | bajo_el_cuello | 647 | 498 | 391 | 359 | 1181 |
| 96 | Frefatdilson Oido nece | 72.7 | 56.7 | 80 | 2 | bajo_el_cuello | 609 | 493 | 402 | 345 | 1213 |
| 98 | bien cada | 74.8 | 41.1 | 90 | 1 | bajo_el_cuello | 705 | 471 | 426 | 319 | 1233 |
| 101 | Tomar los 7 | 74.8 | 47.4 | 81 | 1 | sin_cara |  |  |  |  |  |
| 104 | Fusfatidilsenn | 71.9 | 11.0 | 47 | 1 | bajo_el_cuello | 651 | 445 | 448 | 339 | 1215 |
| 106 | Hesperidine | 71.8 | 10.6 | 43 | 1 | bajo_el_cuello | 651 | 445 | 448 | 339 | 1215 |
| 109 | Zinc | 74.0 | 6.1 | 44 | 1 | bajo_el_cuello | 693 | 445 | 448 | 339 | 1215 |
| 111 | ICNTO | 50.5 | 4.1 | 16 | 1 | bajo_el_cuello | 272 | 457 | 431 | 295 | 1230 |
| 114 | loscombino | 74.8 | 50.9 | 72 | 1 | bajo_el_cuello | 693 | 446 | 431 | 304 | 1213 |
| 117 | en un solo | 74.8 | 41.5 | 74 | 1 | bajo_el_cuello | 715 | 445 | 433 | 290 | 1235 |
| 119 | Fosfatidilserina | 98.7 | 18.9 | 46 | 1 | bajo_el_cuello | 1060 | 395 | 361 | 175 | 1108 |
| 122 | Pones unas | 74.8 | 48.0 | 80 | 1 | bajo_el_cuello | 212 | 66 | 761 | 671 | 736 |
| 124 | debajo de la | 75.0 | 50.2 | 92 | 1 | bajo_el_cuello | 212 | 65 | 769 | 672 | 738 |
| 127 | Hesperidine | 71.2 | 10.9 | 46 | 1 | bajo_el_cuello | 593 | 476 | 410 | 357 | 1169 |
| 130 | Ginkgo | 71.5 | 8.1 | 34 | 1 | bajo_el_cuello | 605 | 476 | 410 | 357 | 1169 |
| 132 | "ehita | 43.1 | 4.1 | 14 | 1 | bajo_el_cuello | 77 | 470 | 415 | 354 | 1177 |
| 135 | sentra | 45.9 | 5.2 | 18 | 1 | bajo_el_cuello | 126 | 468 | 420 | 352 | 1174 |
| 137 | pocos minutos | 75.0 | 62.0 | 98 | 1 | bajo_el_cuello | 701 | 461 | 438 | 324 | 1229 |
| 140 | torrente sanguineo | 75.2 | 80.6 | 92 | 1 | bajo_el_cuello | 697 | 452 | 431 | 309 | 1219 |
| 143 | 6 semanas | 75.0 | 46.1 | 92 | 1 | bajo_el_cuello | 359 | 644 | 310 | 840 | 885 |
| 145 | Feafahidilscasi | 70.1 | 10.5 | 36 | 1 | bajo_el_cuello | 635 | 456 | 451 | 333 | 1227 |
| 148 | AcidoFolie | 70.4 | 10.0 | 36 | 1 | bajo_el_cuello | 641 | 456 | 451 | 333 | 1227 |
| 150 | Zinc | 70.7 | 6.5 | 44 | 1 | bajo_el_cuello | 643 | 456 | 451 | 333 | 1227 |
| 153 | aca abajo | 75.0 | 42.2 | 98 | 1 | bajo_el_cuello | 668 | 462 | 436 | 358 | 1196 |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «Feafatidilson» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('ZillaSlabHighlight-Bold', 0.44), ('ZillaSlabHighlight-Regular', 0.195), ('Redacted-Regular', 0.102)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.7), ('Redacted-Regular', 0.247), ('ZillaSlabHighlight-Bold', 0.042)]`
- estilo_letra: `oscura`
- color_letra: `#6A0E12`
- trazo_rel_alto_letra: `0.146`
- contorno_oscuro_px: `0`
- contorno_color: `#A6746A`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#910814', 'desvio': 42.3}`
- mayusculas: `False`

### #28 · «puntual que» · t=9.9
![28](recortes/ev28_9.90.png)

- familia_tinta: `[('Almarai-ExtraBold', 0.462), ('SpaceMono-Bold', 0.154), ('IBMPlexMono-Bold', 0.081)]`
- familia_tal_cual: `[('BM-HANNA', 0.453), ('ZillaSlabHighlight-Bold', 0.154), ('Almarai-ExtraBold', 0.063)]`
- estilo_letra: `clara`
- color_letra: `#FFFDFD`
- trazo_rel_alto_letra: `0.074`
- contorno_oscuro_px: `8`
- contorno_color: `#221816`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#704834', 'desvio': 50.7}`
- mayusculas: `False`

### #57 · «L-Teanina» · t=24.9
![57](recortes/ev57_24.90.png)

- familia_tinta: `[('ZillaSlabHighlight-Bold', 0.427), ('Redacted-Regular', 0.396), ('ZillaSlabHighlight-Regular', 0.15)]`
- familia_tal_cual: `[('Redacted-Regular', 0.681), ('ZillaSlabHighlight-Regular', 0.284), ('ZillaSlabHighlight-Bold', 0.021)]`
- estilo_letra: `oscura`
- color_letra: `#6F080E`
- trazo_rel_alto_letra: `0.195`
- contorno_oscuro_px: `0`
- contorno_color: `#A86F65`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#8E010E', 'desvio': 35.8}`
- mayusculas: `False`

### #78 · «a poco la» · t=35.4
![78](recortes/ev78_35.40.png)

- familia_tinta: `[('Tomorrow-SemiBold', 0.397), ('ChakraPetch-Bold', 0.113), ('Niramit-Bold', 0.081)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.823), ('Almarai-ExtraBold', 0.054), ('Poppins-ExtraBold', 0.049)]`
- estilo_letra: `clara`
- color_letra: `#FEFEFD`
- trazo_rel_alto_letra: `0.081`
- contorno_oscuro_px: `8`
- contorno_color: `#0A0300`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#581616', 'desvio': 30.4}`
- mayusculas: `False`

### #101 · «Tomar los 7» · t=44.9
![101](recortes/ev101_44.90.png)

- familia_tinta: `[('SpaceMono-Bold', 0.654), ('CourierPrime-Bold', 0.237), ('KirangHaerang-Regular', 0.08)]`
- familia_tal_cual: `[('MontserratSubrayada-Regular', 0.651), ('MontserratSubrayada-Bold', 0.322), ('VastShadow-Regular', 0.009)]`
- estilo_letra: `clara`
- color_letra: `#FFFBFA`
- trazo_rel_alto_letra: `0.091`
- contorno_oscuro_px: `8`
- contorno_color: `#13070D`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#772C24', 'desvio': 44.8}`
- mayusculas: `False`

### #127 · «Hesperidine» · t=54.4
![127](recortes/ev127_54.40.png)

- familia_tinta: `[('RubikPixels-Regular', 0.139), ('Codystar-Regular', 0.016), ('REM[wght]', 0.013)]`
- familia_tal_cual: `[('Redacted-Regular', 0.181), ('ZillaSlabHighlight-Bold', 0.044), ('BrunoAceSC-Regular', 0.038)]`
- estilo_letra: `clara`
- color_letra: `#E2C7C2`
- trazo_rel_alto_letra: `0.078`
- contorno_oscuro_px: `0`
- contorno_color: `#C1A8A2`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#CA9A96', 'desvio': 60.4}`
- mayusculas: `False`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | Feafatidilson |  | 7.37 | 0.65 | True | — |  |
| 2 | Hesperidina |  | 7.13 | 0.55 | True | — |  |
| 5 | Zinc |  | 3.25 | 0.5 | True | — |  |
| 7 | "7 vasospara frenar el pit |  | 7.2 | 1.15 | True | — |  |
| 10 | tregua nunca | 1.0 | 1.19 | 0.55 | True | — |  |
| 13 | Zinc |  | 0.25 | 0.5 | False | — |  |
| 15 | a estos 7 | 1.0 | 1.13 | 0.5 | True | — |  |
| 18 | tengo aca | 1.0 | 0.66 | 0.5 | True | — |  |
| 20 | estos 7 vasos | 1.0 | 1.23 | 0.5 | True | vasos | #F8FE0E |
| 23 | AcidoFolia |  | 3.79 | 0.5 | True | — |  |
| 26 | Zinc |  | 5.99 | 0.5 | True | — |  |
| 28 | puntual que | 1.0 | 1.43 | 0.5 | True | — |  |
| 31 | para | 1.0 | 1.06 | 0.5 | True | — |  |
| 33 | Zumbido y que | 1.0 | 1.39 | 0.55 | True | — |  |
| 36 | paranada | 0.94 | 0.76 | 0.5 | True | — |  |
| 39 | todos es el | 1.0 | 0.59 | 0.5 | True | — |  |
| 41 | Refobdilends |  | 5.69 | 0.6 | True | — |  |
| 44 | AaldoFola |  | 6.03 | 0.5 | True | — |  |
| 46 | Zinc |  | 5.99 | 0.5 | True | — |  |
| 49 | sangre al | 1.0 | 0.93 | 0.5 | True | — |  |
| 52 | donde arranca | 1.0 | 0.63 | 0.6 | True | — |  |
| 54 | Despues va la | 1.0 | 0.86 | 0.55 | True | — |  |
| 57 | L-Teanina | 0.94 | 5.59 | 0.5 | True | — |  |
| 59 | Ginkgo |  | 5.53 | 0.5 | True | — |  |
| 62 | Cortisol que | 1.0 | 1.39 | 0.55 | True | — |  |
| 65 | profundo de | 1.0 | 0.56 | 0.5 | True | — |  |
| 67 | destapa esa | 1.0 | 0.56 | 0.5 | True | destapa | #FAFD06 |
| 70 | L-Teanina | 0.63 | 5.86 | 0.5 | True | — |  |
| 72 | AaidoFola |  | 4.73 | 0.5 | True | — |  |
| 75 | Oido tapado y | 1.0 | 0.93 | 0.55 | True | tapado | #F8FC0D |
| 78 | a poco la | 1.0 | 0.83 | 0.5 | True | a, poco | #F9FC08 |
| 80 | nervio auditivo | 1.0 | 0.89 | 0.7 | True | — |  |
| 83 | hefabddene |  | 0.39 | 0.5 | False | — |  |
| 85 | del todo esta | 0.96 | 0.69 | 0.55 | True | — |  |
| 88 | L-Teanina |  | 5.96 | 0.5 | True | — |  |
| 91 | AcidoFolus | 0.73 | 5.86 | 0.5 | True | — |  |
| 93 | folico y el | 1.0 | 1.03 | 0.5 | True | folico, y | #F9FC0D |
| 96 | Frefatdilson Oido necesita | 0.71 | 0.49 | 1.2 | False | — |  |
| 98 | bien cada | 1.0 | 0.43 | 0.5 | False | — |  |
| 101 | Tomar los 7 | 1.0 | 0.99 | 0.5 | True | — |  |
| 104 | Fusfatidilsenn |  | 1.76 | 0.7 | True | — |  |
| 106 | Hesperidine |  | 1.46 | 0.55 | True | — |  |
| 109 | Zinc |  | 4.49 | 0.5 | True | — |  |
| 111 | ICNTO |  | 0.99 | 0.5 | True | — |  |
| 114 | loscombino | 0.95 | 0.83 | 0.5 | True | — |  |
| 117 | en un solo | 1.0 | 1.43 | 0.5 | True | — |  |
| 119 | Fosfatidilserina |  | 0.76 | 0.8 | False | — |  |
| 122 | Pones unas | 1.0 | 0.46 | 0.5 | False | Pones | #F8FD08 |
| 124 | debajo de la | 1.0 | 0.86 | 0.5 | True | de | #F9FE07 |
| 127 | Hesperidine |  | 5.59 | 0.55 | True | — |  |
| 130 | Ginkgo |  | 5.59 | 0.5 | True | — |  |
| 132 | "ehita |  | 0.99 | 0.5 | True | — |  |
| 135 | sentra |  | 4.36 | 0.5 | True | — |  |
| 137 | pocos minutos | 1.0 | 0.53 | 0.6 | False | — |  |
| 140 | torrente sanguineo | 1.0 | 0.96 | 0.85 | True | — |  |
| 143 | 6 semanas | 1.0 | 0.56 | 0.5 | True | — |  |
| 145 | Feafahidilscasi |  | 5.09 | 0.75 | True | — |  |
| 148 | AcidoFolie |  | 4.46 | 0.5 | True | — |  |
| 150 | Zinc |  | 5.01 | 0.5 | True | — |  |
| 153 | aca abajo | 1.0 | 0.73 | 0.5 | True | — |  |


## Límites

- se midió una muestra de 60 eventos de 156 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
