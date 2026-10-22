# Texto de la referencia · h1.mp4

- duración 58.8 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (49 con curva de entrada medible)
- datos reusados del caché: OCR propio (228 s, CPU); transcripción h1.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 11, 'fundido+entra_der+pop': 4, 'fundido+sube+escala': 4, 'corte': 2, 'pop': 2, 'fundido_corto': 4, 'fundido+sube+pop': 3, 'fundido+baja+pop': 2, 'fundido+entra_izq+pop': 3, 'fundido+pop': 3, 'fundido+entra_izq': 2, 'baja+pop': 1, 'fundido+escala': 2, 'fundido+baja+escala': 2, 'fundido': 8, 'fundido+entra_izq+suma_palabras': 1, 'fundido+suma_palabras': 1, 'fundido+sube': 1, 'fundido+entra_der+escala': 1, 'fundido+entra_der+suma_palabras': 1, 'entra_izq+pop': 1, 'entra_der+escala': 1}
- **easings**: {'in_cubic': 11, 'out_cubic': 7, 'n/a (corte)': 2, 'n/a (≤3 cuadros)': 1, 'out_quad': 5, 'in_quad': 6, 'in_out_cubic': 6, 'back_out': 2, 'lineal': 9}
- **duración de entrada (cuadros)**: mediana 20 · rango 0-26
- **entrada − inicio de la palabra (ms)**: mediana -66 · rango -16200…1433
- **relación con la cabeza**: {'arriba_de_la_cabeza': 24, 'bajo_el_cuello': 20, 'al_costado_de_la_cara': 15, 'SOBRE_LA_CARA': 1}
- **y del centro del texto (%)**: mediana 30.6
- **familia (1.ª opción sobre la tinta)**: {'KarlaTamilInclined-Bold': 3, 'ZillaSlabHighlight-Bold': 1, 'MyanmarSansPro-Regular': 1, 'Codystar-Light': 1}
- **lectura insuficiente**: 19
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.189, 'h_letra': 0.0177}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | OIDO INTERNO | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido | 8 |
| 5 | Cioies | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | sale_abajo+pop | 1 |
| 10 | ELTINITUS | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+sale_izq+pierde_palabras | 3 |
| 15 | CRONICO SE | 0.573 | fundido+entra_der+pop | 24 | in_cubic (2.567) | 0.27 | 0.852 | 4.0 | 32.0 |  | sale_arriba+escala | 20 |
| 21 | D   s t  r | 2.5 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 26 | LO QUE SE | 2.773 | fundido+sube+escala | 14 | out_cubic (0.145) | 0.57 | 0.584 | 85.0 | -4.0 |  | fundido+pop | 14 |
| 31 | D  In s | 4.34 | corte | 0 | n/a (corte) (None) | 2.27 |  | 0.0 | 0.0 | seco | fundido_corto | 9 |
| 36 | [ gd] o (pp Indtecibn pert | 4.34 | pop | 1 | n/a (≤3 cuadros) (None) | 1.03 | 1.116 | 7.0 | -8.0 | seco | fundido+sale_der+pop | 19 |
| 42 | Dediu cleesa tn ostgera oe | 4.34 | corte | 1 | n/a (corte) (None) | 1.07 | 0.992 | 1.0 | -11.0 | seco | corte | 0 |
| 47 | semcicalores | 4.973 | pop | 10 | out_quad (0.463) | 0.86 | 1.079 | -5.4 | 0.0 | seco | fundido | 19 |
| 52 | Stedle | 4.973 | fundido_corto | 16 | out_cubic (0.204) | 0.73 | 1.0 | 0.0 | 0.0 | seco | fundido+escala | 15 |
| 57 | HAY CELULAS | 5.573 | fundido+sube+pop | 23 | in_quad (0.156) | 0.3 | 1.026 | 20.0 | -1.6 |  | fundido+sale_der+escala | 18 |
| 63 | Projes del combide (pestru | 7.073 | fundido+sube+pop | 23 | in_quad (0.222) | 0.19 | 0.308 | 107.0 | 8.0 |  | fundido+sale_abajo+escala | 19 |
| 68 | nolscon pertense pemtdo | 7.673 | fundido+baja+pop | 21 | in_cubic (1.032) | 0.18 | 0.469 | -34.0 | 2.0 |  | fundido+sale_abajo+escala | 18 |
| 73 | Dolio torta es oigera cenc | 8.107 | fundido+entra_izq+pop | 21 | in_cubic (0.221) | 0.16 | 1.397 | 27.0 | -134.0 |  | fundido+sale_arriba+escala | 22 |
| 78 | melesbe perteres pemado | 9.107 | fundido+pop | 23 | in_out_cubic (1.737) | 0.16 | 1.098 | 11.0 | 2.8 |  | fundido+sale_abajo+pop | 21 |
| 84 | DE LOS PACIENTES | 9.573 | fundido+entra_izq | 23 | in_cubic (0.292) | 0.19 | 0.91 | -23.0 | -25.7 |  | fundido+sale_izq | 22 |
| 89 | ESAS | 10.507 | baja+pop | 10 | in_cubic (1.223) | 0.76 | 0.815 | -16.0 | 14.0 |  | fundido+pop | 20 |
| 94 | [ ppd opiqu ap ta | 11.14 | fundido+entra_der+pop | 20 | in_out_cubic (0.269) | 0.2 | 1.255 | 24.7 | 40.5 |  | fundido+sale_abajo+escala | 20 |
| 99 | JDOMR | 11.64 | fundido+escala | 18 | in_cubic (0.22) | 0.22 | 0.486 | -2.0 | 0.0 |  | fundido+sale_arriba+escala | 17 |
| 105 | Deille ciea en crdgara cne | 12.607 | fundido+pop | 23 | in_out_cubic (1.134) | 0.15 | 0.925 | -9.0 | 0.4 |  | fundido_corto | 11 |
| 110 | Nartio venitalar | 13.54 | fundido_corto | 23 | out_cubic (0.22) | 0.69 | 1.0 | 0.0 | 0.0 | seco | fundido+pierde_palabras | 18 |
| 115 | Nafla mdena es erigeto eem | 13.54 | fundido_corto | 23 | back_out (0.245) | 0.78 | 1.0 | 0.0 | 2.0 | seco | fundido+pop | 18 |
| 120 | Mocla ndara es cnigeta cmt | 14.14 | fundido+baja+escala | 22 | in_cubic (0.806) | 0.25 | 0.848 | -17.7 | 1.2 |  | fundido+pierde_palabras | 20 |
| 126 | venitalar | 16.273 | fundido | 16 | lineal (0.086) | 0.15 | 1.022 | -0.4 | 0.0 |  | fundido+sale_arriba+escala | 23 |
| 131 | DE FONDO | 17.54 | fundido+entra_izq+suma_palabras | 25 | lineal (0.299) | 0.26 | 1.0 | 0.0 | -196.0 |  | fundido+sale_abajo+escala | 24 |
| 136 | ta mdena en cnigeta metal | 19.073 | fundido+suma_palabras | 21 | lineal (0.132) | 0.16 | 1.02 | 2.0 | 1.3 |  | fundido+sale_arriba+escala | 16 |
| 141 | ESAS CELULAS | 20.173 | fundido+sube | 14 | lineal (0.105) | 0.57 | 1.0 | 16.0 | 4.0 |  | fundido+sale_izq+escala | 16 |
| 147 | LAS COSAS Si | 21.507 | fundido+entra_der+escala | 26 | back_out (0.121) | 0.27 | 0.204 | -24.0 | 46.0 | zoom | fundido+sale_abajo+escala | 18 |
| 152 | OIDO INTERNO | 23.473 | fundido+baja+pop | 12 | in_quad (0.209) | 0.18 | 0.418 | -20.2 | 0.9 |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 157 | Cecisa | 23.507 | fundido | 3 | out_quad (0.069) | 0.45 | 1.008 | 0.8 | 0.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 162 | BILOBA | 24.207 | fundido_corto | 16 | out_cubic (0.197) | 0.69 | 0.921 | -12.0 | 0.0 | zoom | corte | 0 |
| 168 | Nenio vernnntar | 26.5 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 173 | ALOIDO INTERNO | 28.14 | fundido+entra_izq+pop | 21 | in_quad (0.112) | 0.55 | 0.934 | 8.0 | -58.0 |  | fundido+sale_arriba+pop | 22 |
| 178 | VUELVEN | 30.473 | fundido+entra_der+pop | 24 | lineal (0.338) | 0.49 | 1.0 | 0.0 | 112.0 |  | fundido+sale_arriba+pop | 22 |
| 183 | Nermio wetindar | 33.0 | no se aísla la letra (color) |  |  |  |  |  |  |  | fundido+sale_arriba+escala | 11 |
| 189 | Nervio crelor | 33.307 | fundido | 16 | lineal (0.063) | 0.15 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba+escala | 16 |
| 194 | Caroles cenluraceres. | 33.84 | fundido | 13 | out_quad (0.087) | 0.19 | 0.942 | -6.0 | -2.0 |  | fundido+pierde_palabras | 17 |
| 199 | Carelas | 34.873 | fundido+pop | 14 | in_out_cubic (2.054) | 0.21 | 0.92 | 3.5 | 0.0 |  | fundido | 13 |
| 204 | CLARIDAD | 35.007 | fundido+entra_der+suma_palabras | 26 | lineal (0.185) | 0.3 | 0.93 | 6.7 | 16.0 |  | fundido | 15 |
| 210 | Nerrio | 37.073 | fundido+baja+escala | 21 | out_cubic (0.181) | 0.16 | 0.763 | -25.2 | 0.0 |  | fundido+sale_arriba+escala | 20 |
| 215 | condutaciones | 38.573 | fundido+sube+escala | 24 | in_cubic (0.412) | 0.24 | 0.745 | 30.0 | -14.0 |  | fundido+sale_arriba+escala | 18 |
| 220 | COSAS QUE HACiA | 40.373 | entra_izq+pop | 13 | in_cubic (1.488) | 0.73 | 0.914 | -8.0 | -16.0 |  | fundido+sale_der+pop | 20 |
| 225 | Coolos | 41.84 | fundido | 2 | in_out_cubic (0.134) | 0.32 | 1.0 | 2.0 | -2.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 231 | od ed uy | 41.973 | fundido | 18 | out_cubic (0.146) | 0.39 | 1.008 | 1.0 | -2.0 | seco | fundido+pop | 14 |
| 236 | Nenda teehar | 42.573 | fundido+sube+pop | 21 | in_cubic (0.774) | 0.34 | 0.833 | 16.0 | 0.0 |  | no se aísla la letra (color) |  |
| 241 | fecuciln penersal penetro | 43.14 | fundido+sube+escala | 21 | in_cubic (0.279) | 0.17 | 0.034 | 111.0 | 20.0 |  | fundido+sale_abajo+escala | 19 |
| 246 | ESSUBLINGUAL | 44.54 | entra_der+escala | 24 | out_quad (0.095) | 0.71 | 0.685 | -40.4 | 60.0 | seco | fundido | 20 |
| 252 | DEBAJO DE | 45.607 | fundido+entra_izq | 21 | out_cubic (0.09) | 0.3 | 1.006 | -3.0 | -40.8 |  | fundido+sale_arriba+pop | 17 |
| 257 | Hapa dldo triTMI od jd uga | 47.0 | no se aísla la letra (color) |  |  |  |  |  |  |  | fundido+escala | 20 |
| 262 | Urmodlo | 47.5 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 267 | comul | 48.5 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 273 | aes ceneial I y tl epetoto | 49.0 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 278 | Umsdo | 49.44 | fundido+sube+escala | 7 | in_quad (0.165) | 0.17 | 0.649 | 38.0 | 2.0 |  | fundido | 10 |
| 283 | DEBERIAPROBARLO | 50.307 | fundido+entra_der+pop | 16 | in_out_cubic (0.262) | 0.59 | 1.145 | -23.0 | 176.0 |  | fundido+sale_der+pop | 13 |
| 288 | Utncalo | 51.14 | fundido | 20 | out_quad (0.117) | 0.17 | 1.043 | 0.0 | 2.0 |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 294 | Rrspacdn peruertras pemecl | 52.04 | fundido+escala | 16 | in_quad (0.337) | 0.27 | 0.831 | 0.0 | -2.0 |  | fundido+sale_abajo+escala | 12 |
| 299 | MIS PACIENTES | 53.073 | fundido | 22 | lineal (0.212) | 0.45 | 0.996 | -0.7 | 8.3 |  | fundido+pop | 16 |
| 304 | El edperten | 55.0 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 309 | ENViO GRATIS | 56.04 | fundido+entra_izq+pop | 17 | lineal (0.335) | 0.5 | 1.142 | -13.4 | -20.0 |  | fundido+sale_arriba+escala | 12 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | OIDO INTERNO | 0.0 | 23.0 | 23.0 | sonido externo, | -16200 | 6080 |  |
| 5 | Cioies | 0.0 | 4.333 | 4.33 | — |  |  | 0.0 |
| 10 | ELTINITUS | 0.0 | 0.633 | 0.63 | ¿El tinitus | 0 | -87 | 0.0 |
| 15 | CRONICO SE | 0.573 | 1.367 | 0.79 | crónico se | -147 | -53 | 0.57 |
| 21 | D   s t  r | 2.5 | 2.75 | 0.25 | — |  |  | 1.93 |
| 26 | LO QUE SE | 2.773 | 3.2 | 0.43 | lo que sea | 33 | 0 | 0.27 |
| 31 | D  In s | 4.34 | 4.3 | -0.04 | — |  |  | 1.57 |
| 36 | [ gd] o (pp Indtecibn pert | 4.34 | 4.933 | 0.59 | — |  |  | 0.0 |
| 42 | Dediu cleesa tn ostgera oe | 4.34 | 4.3 | -0.04 | — |  |  | 0.0 |
| 47 | semcicalores | 4.973 | 23.367 | 18.39 | — |  |  | 0.63 |
| 52 | Stedle | 4.973 | 5.8 | 0.83 | — |  |  | 0.0 |
| 57 | HAY CELULAS | 5.573 | 6.3 | 0.73 | hay células | -227 | -20 | 0.6 |
| 63 | Projes del combide (pestru | 7.073 | 8.9 | 1.83 | — |  |  | 1.5 |
| 68 | nolscon pertense pemtdo | 7.673 | 8.4 | 0.73 | — |  |  | 0.6 |
| 73 | Dolio torta es oigera cenc | 8.107 | 9.933 | 1.83 | — |  |  | 0.43 |
| 78 | melesbe perteres pemado | 9.107 | 9.9 | 0.79 | — |  |  | 1.0 |
| 84 | DE LOS PACIENTES | 9.573 | 10.467 | 0.89 | de los pacientes | -167 | 107 | 0.47 |
| 89 | ESAS | 10.507 | 10.933 | 0.43 | esas | 147 | 333 | 0.93 |
| 94 | [ ppd opiqu ap ta | 11.14 | 11.867 | 0.73 | — |  |  | 0.63 |
| 99 | JDOMR | 11.64 | 12.333 | 0.69 | — |  |  | 0.5 |
| 105 | Deille ciea en crdgara cne | 12.607 | 13.5 | 0.89 | — |  |  | 0.97 |
| 110 | Nartio venitalar | 13.54 | 17.367 | 3.83 | — |  |  | 0.93 |
| 115 | Nafla mdena es erigeto eem | 13.54 | 15.433 | 1.89 | — |  |  | 0.0 |
| 120 | Mocla ndara es cnigeta cmt | 14.14 | 14.9 | 0.76 | — |  |  | 0.6 |
| 126 | venitalar | 16.273 | 23.5 | 7.23 | — |  |  | 2.13 |
| 131 | DE FONDO | 17.54 | 18.5 | 0.96 | de fondo. | -260 | 280 | 1.27 |
| 136 | ta mdena en cnigeta metal | 19.073 | 19.767 | 0.69 | — |  |  | 1.53 |
| 141 | ESAS CELULAS | 20.173 | 20.867 | 0.69 | esas células. | 13 | 267 | 1.1 |
| 147 | LAS COSAS Si | 21.507 | 22.933 | 1.43 | las cosas. Sí, | -293 | 353 | 1.33 |
| 152 | OIDO INTERNO | 23.473 | 58.25 | 34.78 | oído interno, | -4767 | 29430 | 1.97 |
| 157 | Cecisa | 23.507 | 24.75 | 1.24 | — |  |  | 0.03 |
| 162 | BILOBA | 24.207 | 24.533 | 0.33 | Biloba | -33 | -7 | 0.7 |
| 168 | Nenio vernnntar | 26.5 | 27.25 | 0.75 | — |  |  | 2.29 |
| 173 | ALOIDO INTERNO | 28.14 | 28.933 | 0.79 | al oído interno, | 40 | 113 | 1.64 |
| 178 | VUELVEN | 30.473 | 31.433 | 0.96 | vuelven | -467 | 133 | 2.33 |
| 183 | Nermio wetindar | 33.0 | 33.433 | 0.43 | — |  |  | 2.53 |
| 189 | Nervio crelor | 33.307 | 36.267 | 2.96 | — |  |  | 0.31 |
| 194 | Caroles cenluraceres. | 33.84 | 41.933 | 8.09 | — |  |  | 0.53 |
| 199 | Carelas | 34.873 | 35.4 | 0.53 | — |  |  | 1.03 |
| 204 | CLARIDAD | 35.007 | 35.733 | 0.73 | claridad. | -333 | 13 | 0.13 |
| 210 | Nerrio | 37.073 | 37.9 | 0.83 | — |  |  | 2.07 |
| 215 | condutaciones | 38.573 | 39.4 | 0.83 | conversaciones | 1433 | 1740 | 1.5 |
| 220 | COSAS QUE HACiA | 40.373 | 41.367 | 0.99 | cosas que hacía | 13 | 287 | 1.8 |
| 225 | Coolos | 41.84 | 55.25 | 13.41 | — |  |  | 1.47 |
| 231 | od ed uy | 41.973 | 42.7 | 0.73 | — |  |  | 0.13 |
| 236 | Nenda teehar | 42.573 | 43.25 | 0.68 | — |  |  | 0.6 |
| 241 | fecuciln penersal penetro | 43.14 | 45.4 | 2.26 | — |  |  | 0.57 |
| 246 | ESSUBLINGUAL | 44.54 | 45.367 | 0.83 | Es sublingual, | -100 | 67 | 1.4 |
| 252 | DEBAJO DE | 45.607 | 46.267 | 0.66 | debajo de | -253 | 27 | 1.07 |
| 257 | Hapa dldo triTMI od jd uga | 47.0 | 47.367 | 0.37 | — |  |  | 1.39 |
| 262 | Urmodlo | 47.5 | 48.25 | 0.75 | — |  |  | 0.5 |
| 267 | comul | 48.5 | 48.75 | 0.25 | — |  |  | 1.0 |
| 273 | aes ceneial I y tl epetoto | 49.0 | 50.25 | 1.25 | — |  |  | 0.5 |
| 278 | Umsdo | 49.44 | 51.433 | 1.99 | — |  |  | 0.44 |
| 283 | DEBERIAPROBARLO | 50.307 | 51.333 | 1.03 | debería probarlo. | 67 | 313 | 0.87 |
| 288 | Utncalo | 51.14 | 58.25 | 7.11 | — |  |  | 0.83 |
| 294 | Rrspacdn peruertras pemecl | 52.04 | 56.367 | 4.33 | — |  |  | 0.9 |
| 299 | MIS PACIENTES | 53.073 | 53.767 | 0.69 | mis pacientes | 13 | 167 | 1.03 |
| 304 | El edperten | 55.0 | 55.25 | 0.25 | — |  |  | 1.93 |
| 309 | ENViO GRATIS | 56.04 | 57.4 | 1.36 | Envío gratis | 80 | 160 | 1.04 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-719 y 793-854
# transiciones detectadas con señal clara: 196
# n=196
# onset_ms (pico de cambio - inicio whisper de la palabra): media=5.3 mediana=0.0 min=-67 max=100
# height del pico (px), n=196: media=57.3 min=37 max=60 mediana=60.0
# width del pico (px), n=196: media=508.8 min=105 max=718 mediana=500.0
# duracion hasta asentar (ms desde el pico), n=169: media=106.7 min=67 max=300
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | OIDO INTERNO | 6.2 | 24.3 | 54 | 1 | arriba_de_la_cabeza | 377 | 455 | 370 | 522 | 907 |
| 5 | Cioies | 24.1 | 5.4 | 26 | 1 | arriba_de_la_cabeza | 47 | 455 | 370 | 522 | 907 |
| 10 | ELTINITUS | 64.4 | 37.0 | 64 | 1 | bajo_el_cuello | 191 | 455 | 370 | 522 | 907 |
| 15 | CRONICO SE | 64.2 | 43.2 | 72 | 1 | bajo_el_cuello | 163 | 463 | 368 | 516 | 887 |
| 21 | D   s t  r | 36.7 | 18.9 | 24 | 1 | al_costado_de_la_cara | 62 | 473 | 362 | 525 | 883 |
| 26 | LO QUE SE | 64.5 | 38.3 | 82 | 1 | bajo_el_cuello | 157 | 467 | 369 | 537 | 879 |
| 31 | D  In s | 36.7 | 18.9 | 24 | 1 | al_costado_de_la_cara | 51 | 502 | 351 | 391 | 1038 |
| 36 | [ gd] o (pp Indtecibn  | 14.5 | 21.5 | 26 | 2 | arriba_de_la_cabeza | 102 | 493 | 354 | 406 | 1053 |
| 42 | Dediu cleesa tn ostger | 30.7 | 18.0 | 20 | 2 | al_costado_de_la_cara | 70 | 493 | 354 | 406 | 1053 |
| 47 | semcicalores | 10.2 | 9.3 | 21 | 2 | arriba_de_la_cabeza | 153 | 505 | 325 | 369 | 1042 |
| 52 | Stedle | 26.6 | 4.4 | 20 | 1 | al_costado_de_la_cara | 140 | 504 | 320 | 366 | 1056 |
| 57 | HAY CELULAS | 64.3 | 48.3 | 68 | 1 | bajo_el_cuello | 324 | 494 | 331 | 355 | 1044 |
| 63 | Projes del combide (pe | 12.9 | 23.1 | 28 | 2 | arriba_de_la_cabeza | 98 | 485 | 351 | 373 | 1048 |
| 68 | nolscon pertense pemtd | 13.5 | 17.6 | 30 | 1 | arriba_de_la_cabeza | 81 | 492 | 341 | 355 | 1053 |
| 73 | Dolio torta es oigera  | 30.1 | 20.7 | 20 | 2 | al_costado_de_la_cara | 65 | 484 | 339 | 360 | 1032 |
| 78 | melesbe perteres pemad | 13.3 | 17.8 | 32 | 1 | arriba_de_la_cabeza | 81 | 491 | 334 | 353 | 1042 |
| 84 | DE LOS PACIENTES | 64.3 | 73.5 | 100 | 1 | bajo_el_cuello | 318 | 496 | 341 | 351 | 1053 |
| 89 | ESAS | 64.4 | 19.1 | 60 | 1 | bajo_el_cuello | 355 | 493 | 348 | 353 | 1069 |
| 94 | [ ppd opiqu ap ta | 11.9 | 23.5 | 40 | 1 | arriba_de_la_cabeza | 102 | 493 | 328 | 350 | 1049 |
| 99 | JDOMR | 61.8 | 5.6 | 32 | 1 | bajo_el_cuello | 292 | 489 | 327 | 347 | 1042 |
| 105 | Deille ciea en crdgara | 29.8 | 21.1 | 22 | 2 | al_costado_de_la_cara | 65 | 483 | 333 | 349 | 1019 |
| 110 | Nartio venitalar | 11.0 | 6.5 | 21 | 2 | arriba_de_la_cabeza | 140 | 487 | 348 | 371 | 1047 |
| 115 | Nafla mdena es erigeto | 30.6 | 20.2 | 22 | 2 | al_costado_de_la_cara | 68 | 487 | 348 | 371 | 1047 |
| 120 | Mocla ndara es cnigeta | 30.6 | 20.4 | 23 | 2 | al_costado_de_la_cara | 81 | 478 | 355 | 355 | 1052 |
| 126 | venitalar | 9.8 | 7.2 | 28 | 1 | arriba_de_la_cabeza | 127 | 447 | 370 | 329 | 1013 |
| 131 | DE FONDO | 64.4 | 36.3 | 58 | 1 | bajo_el_cuello | 301 | 430 | 367 | 340 | 1013 |
| 136 | ta mdena en cnigeta me | 29.0 | 18.3 | 30 | 1 | al_costado_de_la_cara | 65 | 454 | 355 | 313 | 1046 |
| 141 | ESAS CELULAS | 64.2 | 51.7 | 76 | 1 | bajo_el_cuello | 324 | 432 | 380 | 342 | 1050 |
| 147 | LAS COSAS Si | 64.2 | 48.4 | 82 | 1 | bajo_el_cuello | 303 | 473 | 361 | 377 | 1032 |
| 152 | OIDO INTERNO | 12.2 | 24.8 | 53 | 1 | arriba_de_la_cabeza | 277 | 541 | 278 | 538 | 846 |
| 157 | Cecisa | 24.1 | 5.5 | 24 | 1 | arriba_de_la_cabeza | 60 | 541 | 275 | 534 | 856 |
| 162 | BILOBA | 64.4 | 25.4 | 58 | 1 | bajo_el_cuello | 140 | 535 | 278 | 529 | 852 |
| 168 | Nenio vernnntar | 18.1 | 6.4 | 20 | 2 | arriba_de_la_cabeza | 157 | 495 | 319 | 525 | 881 |
| 173 | ALOIDO INTERNO | 64.4 | 61.9 | 64 | 1 | bajo_el_cuello | 141 | 501 | 321 | 533 | 857 |
| 178 | VUELVEN | 64.3 | 33.5 | 62 | 1 | bajo_el_cuello | 169 | 528 | 302 | 522 | 885 |
| 183 | Nermio wetindar | 18.2 | 6.3 | 21 | 2 | arriba_de_la_cabeza | 166 | 457 | 371 | 536 | 891 |
| 189 | Nervio crelor | 30.9 | 5.4 | 22 | 2 | al_costado_de_la_cara | 302 | 440 | 385 | 527 | 891 |
| 194 | Caroles cenluraceres. | 14.6 | 10.5 | 24 | 2 | arriba_de_la_cabeza | 218 | 476 | 357 | 521 | 867 |
| 199 | Carelas | 16.2 | 5.5 | 20 | 1 | arriba_de_la_cabeza | 178 | 431 | 378 | 500 | 884 |
| 204 | CLARIDAD | 64.4 | 35.2 | 58 | 1 | bajo_el_cuello | 146 | 452 | 368 | 496 | 858 |
| 210 | Nerrio | 14.7 | 5.4 | 20 | 1 | arriba_de_la_cabeza | 182 | 455 | 350 | 474 | 859 |
| 215 | condutaciones | 14.7 | 11.1 | 34 | 1 | arriba_de_la_cabeza | 192 | 445 | 347 | 492 | 834 |
| 220 | COSAS QUE HACiA | 64.3 | 65.5 | 85 | 1 | bajo_el_cuello | 142 | 438 | 357 | 461 | 869 |
| 225 | Coolos | 23.1 | 5.5 | 26 | 1 | arriba_de_la_cabeza | 55 | 454 | 371 | 511 | 856 |
| 231 | od ed uy | 19.4 | 17.4 | 30 | 1 | arriba_de_la_cabeza | 112 | 470 | 341 | 500 | 847 |
| 236 | Nenda teehar | 30.5 | 4.8 | 21 | 2 | al_costado_de_la_cara | 232 | 485 | 326 | 503 | 859 |
| 241 | fecuciln penersal pene | 19.3 | 17.4 | 30 | 1 | arriba_de_la_cabeza | 111 | 480 | 321 | 497 | 869 |
| 246 | ESSUBLINGUAL | 64.4 | 54.8 | 64 | 1 | bajo_el_cuello | 146 | 485 | 320 | 513 | 862 |
| 252 | DEBAJO DE | 64.4 | 40.0 | 68 | 1 | bajo_el_cuello | 137 | 485 | 317 | 514 | 855 |
| 257 | Hapa dldo triTMI od jd | 18.8 | 22.2 | 27 | 2 | arriba_de_la_cabeza | 109 | 463 | 346 | 497 | 858 |
| 262 | Urmodlo | 31.8 | 4.8 | 21 | 1 | al_costado_de_la_cara | 109 | 455 | 363 | 509 | 849 |
| 267 | comul | 17.0 | 4.4 | 24 | 1 | arriba_de_la_cabeza | 157 | 474 | 333 | 495 | 857 |
| 273 | aes ceneial I y tl epe | 36.5 | 8.6 | 17 | 2 | al_costado_de_la_cara | 149 | 479 | 324 | 499 | 855 |
| 278 | Umsdo | 31.1 | 5.3 | 20 | 1 | SOBRE_LA_CARA | -20 | 469 | 336 | 506 | 845 |
| 283 | DEBERIAPROBARLO | 64.3 | 71.0 | 60 | 1 | bajo_el_cuello | 122 | 454 | 351 | 517 | 837 |
| 288 | Utncalo | 28.6 | 6.3 | 24 | 1 | al_costado_de_la_cara | 59 | 456 | 331 | 486 | 848 |
| 294 | Rrspacdn peruertras pe | 15.0 | 19.4 | 30 | 1 | arriba_de_la_cabeza | 161 | 446 | 310 | 465 | 839 |
| 299 | MIS PACIENTES | 64.3 | 53.9 | 68 | 1 | bajo_el_cuello | 111 | 454 | 320 | 447 | 831 |
| 304 | El edperten | 34.3 | 7.4 | 18 | 1 | al_costado_de_la_cara | 82 | 411 | 356 | 453 | 852 |
| 309 | ENViO GRATIS | 64.2 | 50.1 | 79 | 1 | bajo_el_cuello | 115 | 463 | 305 | 457 | 841 |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «OIDO INTERNO» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('KarlaTamilInclined-Bold', 0.005), ('BarlowCondensed-MediumItalic', 0.005), ('AdobeBlank-Regular', 0.003)]`
- familia_tal_cual: `[('Redacted-Regular', 0.862), ('ZillaSlabHighlight-Regular', 0.104), ('ZillaSlabHighlight-Bold', 0.022)]`
- estilo_letra: `oscura`
- mayusculas: `True`

### #57 · «HAY CELULAS» · t=6.4
![57](recortes/ev57_6.40.png)

- familia_tinta: `[('ZillaSlabHighlight-Bold', 0.207), ('VastShadow-Regular', 0.151), ('MontserratSubrayada-Bold', 0.149)]`
- familia_tal_cual: `[('MontserratSubrayada-Bold', 0.522), ('MontserratSubrayada-Regular', 0.141), ('ZillaSlabHighlight-Bold', 0.095)]`
- estilo_letra: `oscura`
- color_letra: `#242D3F`
- trazo_rel_alto_letra: `0.163`
- contorno_oscuro_px: `0`
- contorno_color: `#C5AF3F`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#304C5E', 'desvio': 35.9}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#F3C10C', 'contraste': 1.0, 'oscurece_anillo_1a6px': [20.7, 13.7, 5.3, 3.2, 0.3, 0.0], 'sombra_corrida_px': [-31.1, 0.5], 'alto_tinta_px': 57, 'ancho_tinta_px': 360}`

### #115 · «Nafla mdena es erigeto eemetal reesradrs de ls ciobs y el equtiela» · t=14.4
![115](recortes/ev115_14.40.png)

- familia_tinta: `[('KarlaTamilInclined-Bold', 0.005), ('BarlowCondensed-MediumItalic', 0.005), ('AdobeBlank-Regular', 0.003)]`
- familia_tal_cual: `[('Redacted-Regular', 0.505), ('ZillaSlabHighlight-Regular', 0.212), ('FlowBlock-Regular', 0.137)]`
- estilo_letra: `oscura`
- mayusculas: `False`
- interlinea_rel: `0.55`
- tamano_renglones: `[0.0146, 0.0156]`
- medida_casa: `{'positivo': True, 'color': '#D1CDC8', 'contraste': None, 'oscurece_anillo_1a6px': [-13.0, 3.7, 1.0, 1.0, 1.0, 0.3], 'sombra_corrida_px': [2.8, -3.3], 'alto_tinta_px': 21, 'ancho_tinta_px': 137}`

### #162 · «BILOBA» · t=24.9
![162](recortes/ev162_24.90.png)

- familia_tinta: `[('MyanmarSansPro-Regular', 0.2), ('Yinmar-Regular', 0.194), ('RubikDoodleShadow-Regular', 0.118)]`
- familia_tal_cual: `[('MontserratSubrayada-Regular', 0.569), ('MontserratSubrayada-Bold', 0.298), ('IMFeFCsc28P', 0.02)]`
- estilo_letra: `oscura`
- color_letra: `#272615`
- trazo_rel_alto_letra: `0.063`
- contorno_oscuro_px: `0`
- contorno_color: `#A37E58`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#426183', 'desvio': 27.5}`
- mayusculas: `True`

### #210 · «Nerrio» · t=37.9
![210](recortes/ev210_37.90.png)

- familia_tinta: `[('Codystar-Light', 0.781), ('Codystar-Regular', 0.096), ('RalewayDots-Regular', 0.011)]`
- familia_tal_cual: `[('Redacted-Regular', 0.894), ('ZillaSlabHighlight-Regular', 0.078), ('ZillaSlabHighlight-Bold', 0.02)]`
- estilo_letra: `oscura`
- mayusculas: `False`
- interlinea_rel: `0.56`
- tamano_renglones: `[0.0104, 0.0156]`

### #257 · «Hapa dldo triTMI od jd uga» · t=47.4
![257](recortes/ev257_47.40.png)

- familia_tinta: `[('KarlaTamilInclined-Bold', 0.005), ('BarlowCondensed-MediumItalic', 0.005), ('AdobeBlank-Regular', 0.003)]`
- familia_tal_cual: `[('Redacted-Regular', 0.442), ('ZillaSlabHighlight-Regular', 0.376), ('ZillaSlabHighlight-Bold', 0.101)]`
- estilo_letra: `oscura`
- mayusculas: `False`
- interlinea_rel: `0.93`
- tamano_renglones: `[0.0198, 0.0156, 0.0115]`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | OIDO INTERNO | 0.77 | 23.0 | 0.55 | True | — |  |
| 5 | Cioies |  | 4.33 | 0.5 | True | — |  |
| 10 | ELTINITUS | 0.95 | 0.63 | 0.5 | True | — |  |
| 15 | CRONICO SE | 1.0 | 0.79 | 0.5 | True | SE | #F3CA0F |
| 21 | D   s t  r |  | 0.25 | 0.5 | False | — |  |
| 26 | LO QUE SE | 0.95 | 0.43 | 0.5 | False | — |  |
| 31 | D  In s |  | -0.04 | 0.5 | False | — |  |
| 36 | [ gd] o (pp Indtecibn pert |  | 0.59 | 1.45 | False | — |  |
| 42 | Dediu cleesa tn ostgera oe |  | -0.04 | 1.55 | False | — |  |
| 47 | semcicalores |  | 18.39 | 0.6 | True | — |  |
| 52 | Stedle |  | 0.83 | 0.5 | True | — |  |
| 57 | HAY CELULAS | 1.0 | 0.73 | 0.5 | True | — |  |
| 63 | Projes del combide (pestru |  | 1.83 | 2.4 | False | — |  |
| 68 | nolscon pertense pemtdo |  | 0.73 | 1.05 | False | — |  |
| 73 | Dolio torta es oigera cenc |  | 1.83 | 2.85 | False | — |  |
| 78 | melesbe perteres pemado |  | 0.79 | 1.05 | False | — |  |
| 84 | DE LOS PACIENTES | 1.0 | 0.89 | 0.7 | True | LOS, PACIENTES | #F4CA0C |
| 89 | ESAS | 1.0 | 0.43 | 0.5 | False | — |  |
| 94 | [ ppd opiqu ap ta |  | 0.73 | 0.6 | True | — |  |
| 99 | JDOMR |  | 0.69 | 0.5 | True | — |  |
| 105 | Deille ciea en crdgara cne |  | 0.89 | 2.7 | False | — |  |
| 110 | Nartio venitalar |  | 3.83 | 0.75 | True | — |  |
| 115 | Nafla mdena es erigeto eem |  | 1.89 | 2.75 | False | — |  |
| 120 | Mocla ndara es cnigeta cmt |  | 0.76 | 2.25 | False | — |  |
| 126 | venitalar |  | 7.23 | 0.5 | True | — |  |
| 131 | DE FONDO | 1.0 | 0.96 | 0.5 | True | DE | #F4CA0E |
| 136 | ta mdena en cnigeta metal |  | 0.69 | 1.05 | False | — |  |
| 141 | ESAS CELULAS | 1.0 | 0.69 | 0.55 | True | ESAS | #F2CA0D |
| 147 | LAS COSAS Si | 1.0 | 1.43 | 0.5 | True | Si | #F3CB11 |
| 152 | OIDO INTERNO | 1.0 | 34.78 | 0.55 | True | — |  |
| 157 | Cecisa |  | 1.24 | 0.5 | True | — |  |
| 162 | BILOBA | 1.0 | 0.33 | 0.5 | False | — |  |
| 168 | Nenio vernnntar |  | 0.75 | 0.7 | True | — |  |
| 173 | ALOIDO INTERNO | 0.97 | 0.79 | 0.65 | True | — |  |
| 178 | VUELVEN | 1.0 | 0.96 | 0.5 | True | — |  |
| 183 | Nermio wetindar |  | 0.43 | 0.7 | False | — |  |
| 189 | Nervio crelor |  | 2.96 | 0.6 | True | — |  |
| 194 | Caroles cenluraceres. |  | 8.09 | 0.95 | True | — |  |
| 199 | Carelas |  | 0.53 | 0.5 | True | — |  |
| 204 | CLARIDAD | 1.0 | 0.73 | 0.5 | True | — |  |
| 210 | Nerrio |  | 0.83 | 0.5 | True | — |  |
| 215 | condutaciones | 0.74 | 0.83 | 0.65 | True | — |  |
| 220 | COSAS QUE HACiA | 1.0 | 0.99 | 0.65 | True | HACiA | #F1CA12 |
| 225 | Coolos |  | 13.41 | 0.5 | True | — |  |
| 231 | od ed uy |  | 0.73 | 0.5 | True | — |  |
| 236 | Nenda teehar |  | 0.68 | 0.55 | True | — |  |
| 241 | fecuciln penersal penetro |  | 2.26 | 1.15 | True | — |  |
| 246 | ESSUBLINGUAL | 0.96 | 0.83 | 0.6 | True | — |  |
| 252 | DEBAJO DE | 1.0 | 0.66 | 0.5 | True | — |  |
| 257 | Hapa dldo triTMI od jd uga |  | 0.37 | 1.05 | False | — |  |
| 262 | Urmodlo |  | 0.75 | 0.5 | True | — |  |
| 267 | comul |  | 0.25 | 0.5 | False | — |  |
| 273 | aes ceneial I y tl epetoto |  | 1.25 | 1.05 | True | — |  |
| 278 | Umsdo |  | 1.99 | 0.5 | True | — |  |
| 283 | DEBERIAPROBARLO | 0.97 | 1.03 | 0.75 | True | — |  |
| 288 | Utncalo |  | 7.11 | 0.5 | True | — |  |
| 294 | Rrspacdn peruertras pemecl |  | 4.33 | 1.25 | True | — |  |
| 299 | MIS PACIENTES | 1.0 | 0.69 | 0.6 | True | — |  |
| 304 | El edperten |  | 0.25 | 0.5 | False | — |  |
| 309 | ENViO GRATIS | 1.0 | 1.36 | 0.55 | True | GRATIS | #F3CA0F |


## Límites

- se midió una muestra de 60 eventos de 315 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
