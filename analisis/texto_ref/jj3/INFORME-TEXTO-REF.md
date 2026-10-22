# Texto de la referencia · jj3.mp4

- duración 144.57 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (59 con curva de entrada medible)
- datos reusados del caché: OCR propio (160 s, CPU); transcripción jj3.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 1, 'fundido': 4, 'fundido+pop': 1, 'fundido+entra_der+pop': 1, 'fundido+entra_izq+pop': 1, 'fundido+sube+escala': 5, 'fundido+entra_izq+escala': 2, 'fundido_corto': 10, 'fundido+entra_der+suma_palabras': 1, 'fundido+baja+escala': 7, 'fundido+entra_izq': 1, 'fundido+escala': 2, 'corte': 5, 'baja+pop': 1, 'fundido+sube+pop': 2, 'baja+escala': 5, 'pop': 1, 'fundido+entra_izq+suma_palabras': 1, 'escala': 2, 'sube+pop': 1, 'fundido+baja+pop': 3, 'sube+escala': 3}
- **easings**: {'lineal': 6, 'in_out_cubic': 5, 'in_cubic': 15, 'out_cubic': 9, 'out_quad': 3, 'back_out': 9, 'in_quad': 7, 'n/a (corte)': 5}
- **duración de entrada (cuadros)**: mediana 15 · rango 0-26
- **entrada − inicio de la palabra (ms)**: mediana -47 · rango -313…267
- **relación con la cabeza**: {'sin_cara': 38, 'bajo_el_cuello': 16, 'sobre_el_cuello': 5, 'arriba_de_la_cabeza': 1}
- **y del centro del texto (%)**: mediana 70.2
- **familia (1.ª opción sobre la tinta)**: {'MontserratSubrayada-Bold': 4, 'AlegreyaSansSC-ExtraBold': 1, 'Staatliches-Regular': 1}
- **lectura insuficiente**: 15
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': True, 'karaoke': None, 'y_centro': 0.702, 'h_letra': 0.0375}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | MIRA ATENTAMENTE LO QUE | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | sale_abajo+escala | 19 |
| 3 | PITIDOS EN ELOIDO | 1.773 | fundido | 4 | lineal (0.193) | 0.57 | 1.0 | -2.0 | 0.0 |  | fundido | 14 |
| 6 | FOROSDE | 4.34 | fundido+pop | 15 | in_out_cubic (1.231) | 0.59 | 0.927 | 4.9 | -2.0 | seco | fundido+sale_izq+pop | 14 |
| 9 | USAR UN PARCHE | 5.673 | fundido+entra_der+pop | 19 | in_cubic (2.127) | 0.16 | 5.229 | -6.0 | 28.0 | seco | fundido+sale_abajo+pop | 24 |
| 12 | LATIDOS EN TU ODO | 9.84 | fundido+entra_izq+pop | 14 | out_cubic (0.212) | 0.37 | 1.727 | 58.4 | -160.0 |  | fundido | 3 |
| 15 | LO QUE DICE LA GENTE | 13.24 | fundido+sube+escala | 18 | in_out_cubic (0.207) | 0.59 | 0.556 | 54.0 | -12.0 | zoom | fundido_corto | 11 |
| 18 | HAS LEDO | 16.573 | fundido+entra_izq+escala | 18 | out_quad (0.23) | 0.16 | 0.264 | 2.0 | -51.0 | zoom | fundido+pierde_palabras | 17 |
| 21 | "ESPARA SIEMPRE" | 18.807 | fundido_corto | 14 | back_out (0.226) | 0.91 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_izq+pop | 20 |
| 24 | CIENTOS DE COMENTARIOS | 22.007 | fundido+entra_der+suma_palabras | 26 | back_out (0.171) | 0.2 | 0.967 | 11.0 | 122.0 | seco | fundido_corto | 9 |
| 27 | DE GENTE RESIGNADA DICIEND | 23.107 | fundido_corto | 11 | back_out (0.208) | 0.91 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 30 | QUENOPIERDAS TIEMPO | 24.54 | fundido+baja+escala | 24 | in_cubic (0.301) | 0.62 | 0.546 | -75.0 | 39.0 | zoom | fundido+sale_abajo+escala | 10 |
| 33 | CON ELLO | 27.14 | fundido+baja+escala | 22 | in_quad (0.103) | 0.18 | 0.717 | -43.0 | 38.0 | seco | fundido+pierde_palabras | 10 |
| 36 | Vitamins | 29.24 | fundido_corto | 4 | back_out (0.134) | 0.91 | 0.977 | -3.0 | 1.6 | seco | corte | 0 |
| 39 | ES QUE ESTaN LLENOS | 31.04 | fundido+entra_izq+escala | 21 | out_quad (0.144) | 0.49 | 0.817 | -36.0 | -50.0 | seco | escala | 20 |
| 42 | LA MAYORiA DE LA GENTE | 36.607 | fundido+entra_izq | 16 | out_cubic (0.151) | 0.59 | 0.951 | -1.0 | -154.0 |  | corte | 2 |
| 45 | NO PORQUE NO QUIERAN SABER | 40.107 | fundido+baja+escala | 23 | in_quad (0.079) | 0.3 | 0.797 | -40.0 | 0.0 |  | fundido+sale_abajo+escala | 21 |
| 48 | LA EVOLUCIN DE ESTA | 43.473 | fundido+escala | 26 | in_cubic (0.383) | 0.38 | 0.424 | -6.0 | -4.0 |  | sale_arriba+pop | 18 |
| 51 | Pharmaton | 45.44 | corte | 0 | n/a (corte) (None) | 0.94 | 0.993 | 3.0 | 0.0 | seco | corte | 0 |
| 54 | oharn | 47.74 | fundido+baja+escala | 11 | lineal (0.141) | 0.28 | 0.923 | -25.0 | 2.0 |  | pop | 22 |
| 57 | EL SIGUIENTE QUE LLEGA | 51.007 | fundido_corto | 10 | back_out (0.204) | 0.9 | 1.0 | 0.0 | 0.0 | seco | fundido_corto | 18 |
| 60 | ELDETALLE | 54.307 | fundido_corto | 10 | out_cubic (0.267) | 0.76 | 1.024 | 0.0 | -1.0 |  | fundido+pop | 22 |
| 63 | PASTILLAS DE GINCO QUE | 56.14 | baja+pop | 22 | out_cubic (0.11) | 0.94 | 1.626 | -129.1 | 0.0 | seco | pop | 17 |
| 66 | Tintles Sound Therapy App | 58.873 | fundido_corto | 9 | out_cubic (0.157) | 0.71 | 1.0 | 0.0 | 0.0 | seco | fundido_corto | 17 |
| 69 | TERAPIAS DE SONIDO QUE | 58.607 | fundido+sube+escala | 13 | in_quad (0.243) | 0.57 | 0.324 | 78.0 | -47.0 |  | sale_abajo+escala | 14 |
| 72 | NADIE ESTABA TRATANDO EL | 62.44 | fundido_corto | 8 | back_out (0.192) | 0.92 | 0.964 | 6.0 | 0.0 | seco | corte | 0 |
| 75 | YELE | 66.14 | fundido+sube+pop | 21 | in_cubic (0.184) | 0.58 | 4.095 | 74.6 | 4.7 |  | fundido+pop | 13 |
| 78 | 85%DE LOS CASOS | 67.673 | baja+escala | 11 | in_cubic (0.247) | 0.99 | 0.321 | -53.0 | 0.0 | seco | fundido | 9 |
| 81 | ESTENALERTA PERMANENTE | 71.807 | pop | 17 | in_cubic (3.011) | 0.98 | 1.082 | -7.0 | 0.0 | seco | fundido | 5 |
| 84 | ELD NERVIO SE INFLAMA | 76.073 | fundido_corto | 16 | back_out (0.219) | 0.86 | 0.978 | 0.5 | 0.0 |  | fundido_corto | 15 |
| 87 | ZUMBIDOS QUE NADIE MaSESCU | 79.84 | corte | 0 | n/a (corte) (None) | 0.98 | 1.0 | 0.0 | 0.0 |  | fundido_corto | 8 |
| 90 | COMENTARIOS | 84.173 | fundido+escala | 17 | out_cubic (0.131) | 0.49 | 0.235 | -6.0 | 9.0 | seco | fundido | 7 |
| 93 | ESTABA ATACANDO | 86.407 | baja+escala | 7 | in_cubic (0.165) | 0.92 | 0.667 | -19.0 | -4.0 |  | fundido | 14 |
| 96 | Pnol | 87.34 | corte | 0 | n/a (corte) (None) | 1.02 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 99 | Tinicalm INIL | 88.54 | fundido+sube+pop | 9 | in_out_cubic (0.027) | 0.15 | 1.296 | 82.0 | 12.0 |  | fundido+sale_arriba+pop | 20 |
| 102 | DISEnADO PARA COLOCARSEJUS | 89.94 | fundido+entra_izq+suma_palabras | 12 | back_out (0.191) | 0.42 | 0.953 | 9.0 | -72.0 |  | fundido | 8 |
| 105 | PRECISA DE EXTRACTOS NATUR | 93.507 | fundido+baja+escala | 20 | out_quad (0.144) | 0.38 | 0.461 | -111.0 | 0.0 |  | fundido+sale_arriba+pop | 14 |
| 108 | SORPRENDENTEMENTE POSITIVO | 99.273 | fundido+sube+escala | 18 | in_cubic (0.432) | 0.46 | 0.36 | 104.7 | -0.7 |  | fundido+sale_izq+pop | 23 |
| 111 | LA RELAJACION AUDITIVA | 103.34 | baja+escala | 15 | in_out_cubic (0.227) | 0.85 | 0.742 | -129.0 | 12.0 | seco | fundido | 14 |
| 114 | SUPLEMENTOS QUE SOLO | 105.673 | fundido | 6 | in_cubic (0.127) | 0.15 | 1.011 | -1.0 | 0.0 | seco | corte | 0 |
| 117 | TINCALM | 109.107 | corte | 0 | n/a (corte) (None) | 0.97 | 1.0 | 0.0 | 0.0 |  | corte | 1 |
| 120 | AYUDA A REDUCIR | 112.64 | escala | 17 | in_cubic (0.18) | 0.9 | 0.207 | 4.0 | -0.1 |  | sale_arriba+escala | 17 |
| 123 | INTERNO | 115.44 | fundido | 2 | lineal (0.146) | 0.4 | 1.0 | 0.0 | 0.0 |  | fundido+sale_abajo+escala | 17 |
| 126 | ZONA AUDITIVA | 117.473 | fundido_corto | 10 | back_out (0.2) | 0.9 | 0.995 | 3.0 | -2.0 | seco | fundido | 9 |
| 129 | GENERA LOS RUIDOS | 120.54 | escala | 25 | in_quad (0.09) | 0.69 | 0.521 | 5.0 | 4.0 | seco | fundido | 17 |
| 132 | byFloravance | 122.273 | fundido | 18 | lineal (0.108) | 0.33 | 1.014 | 2.0 | 0.0 | seco | fundido+sale_izq+escala | 18 |
| 135 | Eteina | 122.707 | fundido+baja+escala | 19 | in_cubic (0.338) | 0.2 | 0.667 | -49.0 | -14.0 |  | fundido+pop | 22 |
| 138 | oidu | 123.073 | fundido+sube+escala | 24 | in_quad (0.284) | 0.23 | 0.496 | 34.0 | 1.0 |  | fundido+sale_abajo+pop | 20 |
| 141 | Pledids | 123.54 | fundido+baja+escala | 24 | out_cubic (0.103) | 0.26 | 0.397 | -50.0 | -3.8 | seco | fundido+pop | 4 |
| 144 | Pirdka | 124.607 | fundido+sube+escala | 6 | in_cubic (0.639) | 0.46 | 0.836 | 27.0 | -4.0 |  | fundido+pop | 20 |
| 147 | DUERMES O HACES TU DIA | 127.873 | sube+pop | 9 | in_cubic (0.178) | 0.93 | 1.66 | 113.9 | 0.0 | zoom | sale_abajo+escala | 22 |
| 150 | QUELO APLICAS | 131.473 | baja+escala | 12 | in_quad (0.181) | 0.93 | 0.255 | -30.0 | 0.0 | seco | fundido | 6 |
| 153 | PARA CONTAR TU PROPIA | 134.207 | baja+escala | 19 | lineal (0.179) | 0.88 | 0.747 | -23.0 | -10.1 | seco | sale_der+escala | 7 |
| 156 | by Flonuvobeo | 135.04 | fundido+baja+pop | 20 | lineal (0.316) | 0.2 | 0.879 | -15.6 | -2.0 |  | fundido_corto | 13 |
| 159 | Y SIENTE.LA DIFERENCIA | 137.407 | sube+escala | 8 | in_cubic (0.178) | 0.96 | 0.397 | 91.0 | 0.0 | seco | sale_abajo+pop | 21 |
| 162 | Tinicalm | 139.807 | corte | 0 | n/a (corte) (None) | 0.94 | 1.0 | 0.0 | 0.0 | seco | fundido_corto | 14 |
| 165 | ySeguro | 139.807 | fundido+baja+pop | 17 | in_cubic (0.097) | 0.46 | 1.542 | -32.0 | 2.0 |  | fundido | 8 |
| 168 | Eleetiva ySegura | 140.073 | sube+escala | 22 | in_out_cubic (0.136) | 0.93 | 0.675 | 34.0 | -14.0 | seco | fundido+sale_abajo+escala | 18 |
| 171 | by Floravance | 142.04 | fundido+baja+pop | 25 | out_cubic (0.341) | 0.29 | 1.007 | -15.0 | -10.0 |  | fundido_corto | 15 |
| 174 | Efeeti ySeguto | 142.74 | fundido_corto | 9 | out_cubic (0.178) | 0.77 | 0.983 | 6.0 | 4.0 | seco | corte | 0 |
| 177 | Tinicalm | 143.873 | sube+escala | 15 | in_quad (0.081) | 0.79 | 0.82 | 71.0 | 4.0 | seco | fin del video |  |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | MIRA ATENTAMENTE LO QUE | 0.0 | 0.9 | 0.9 | Mira atentamente lo que | 0 | -80 |  |
| 3 | PITIDOS EN ELOIDO | 1.773 | 2.8 | 1.03 | pitidos en el oído | -107 | 60 | 1.77 |
| 6 | FOROSDE | 4.34 | 4.767 | 0.43 | foros de | -100 | -53 | 2.57 |
| 9 | USAR UN PARCHE | 5.673 | 7.0 | 1.33 | usar un parche. | -307 | 0 | 1.33 |
| 12 | LATIDOS EN TU ODO | 9.84 | 11.1 | 1.26 | latidos en tu oído | -120 | 100 | 4.17 |
| 15 | LO QUE DICE LA GENTE | 13.24 | 14.2 | 0.96 | lo que dice la gente, | -100 | -380 | 3.4 |
| 18 | HAS LEDO | 16.573 | 17.4 | 0.83 | has leído, | -247 | -160 | 3.33 |
| 21 | "ESPARA SIEMPRE" | 18.807 | 19.433 | 0.63 | es para siempre, | -193 | -347 | 2.23 |
| 24 | CIENTOS DE COMENTARIOS | 22.007 | 22.833 | 0.83 | Cientos de comentarios | -173 | -247 | 3.2 |
| 27 | DE GENTE RESIGNADA DICIEND | 23.107 | 24.5 | 1.39 | de gente resignada diciéndote | 27 | 60 | 1.1 |
| 30 | QUENOPIERDAS TIEMPO | 24.54 | 25.467 | 0.93 | pierdas el tiempo, | -200 | 47 | 1.43 |
| 33 | CON ELLO | 27.14 | 27.767 | 0.63 | con ello. | -260 | -193 | 2.6 |
| 36 | Vitamins | 29.24 | 33.567 | 4.33 | — |  |  | 2.1 |
| 39 | ES QUE ESTaN LLENOS | 31.04 | 32.433 | 1.39 | es que están llenos | -260 | 93 | 1.8 |
| 42 | LA MAYORiA DE LA GENTE | 36.607 | 37.667 | 1.06 | La mayoría de la gente | -313 | -93 | 5.57 |
| 45 | NO PORQUE NO QUIERAN SABER | 40.107 | 41.433 | 1.33 | no porque no quieran saberlo, | -53 | 13 | 3.5 |
| 48 | LA EVOLUCIN DE ESTA | 43.473 | 44.3 | 0.83 | la evolución de esta | -47 | 0 | 3.37 |
| 51 | Pharmaton | 45.44 | 48.467 | 3.03 | — |  |  | 1.97 |
| 54 | oharn | 47.74 | 48.467 | 0.73 | — |  |  | 2.3 |
| 57 | EL SIGUIENTE QUE LLEGA | 51.007 | 51.9 | 0.89 | el siguiente que llega, | -133 | -220 | 3.27 |
| 60 | ELDETALLE | 54.307 | 54.967 | 0.66 | el detalle, | 107 | 187 | 3.3 |
| 63 | PASTILLAS DE GINCO QUE | 56.14 | 57.3 | 1.16 | Pastillas de ginkgo que | -20 | 60 | 1.83 |
| 66 | Tintles Sound Therapy App | 58.873 | 60.933 | 2.06 | — |  |  | 2.73 |
| 69 | TERAPIAS DE SONIDO QUE | 58.607 | 59.667 | 1.06 | terapias de sonido que | -173 | -13 | -0.27 |
| 72 | NADIE ESTABA TRATANDO EL | 62.44 | 63.433 | 0.99 | nadie estaba tratando el | 0 | -127 | 3.83 |
| 75 | YELE | 66.14 | 66.633 | 0.49 | y el | 200 | 333 | 3.7 |
| 78 | 85%DE LOS CASOS | 67.673 | 69.633 | 1.96 | 85 de los casos | 153 | 53 | 1.53 |
| 81 | ESTENALERTA PERMANENTE | 71.807 | 73.167 | 1.36 | en alerta permanente, | -273 | -93 | 4.13 |
| 84 | ELD NERVIO SE INFLAMA | 76.073 | 77.333 | 1.26 | el nervio se inflama | -27 | -7 | 4.27 |
| 87 | ZUMBIDOS QUE NADIE MaSESCU | 79.84 | 81.367 | 1.53 | zumbidos que nadie más escucha | 100 | -393 | 3.77 |
| 90 | COMENTARIOS | 84.173 | 84.7 | 0.53 | comentarios | -27 | 40 | 4.33 |
| 93 | ESTABA ATACANDO | 86.407 | 87.467 | 1.06 | estaba atacando. | 7 | 167 | 2.23 |
| 96 | Pnol | 87.34 | 87.3 | -0.04 | — |  |  | 0.93 |
| 99 | Tinicalm INIL | 88.54 | 88.9 | 0.36 | TinCalm, un | 220 | -380 | 1.2 |
| 102 | DISEnADO PARA COLOCARSEJUS | 89.94 | 91.4 | 1.46 | diseñado para colocarse justo | 40 | 280 | 1.4 |
| 105 | PRECISA DE EXTRACTOS NATUR | 93.507 | 95.467 | 1.96 | precisa de extractos naturales | -73 | 7 | 3.57 |
| 108 | SORPRENDENTEMENTE POSITIVO | 99.273 | 101.0 | 1.73 | sorprendentemente positivos | -47 | 60 | 5.77 |
| 111 | LA RELAJACION AUDITIVA | 103.34 | 104.433 | 1.09 | la relajación auditiva. | 0 | 53 | 4.07 |
| 114 | SUPLEMENTOS QUE SOLO | 105.673 | 106.6 | 0.93 | suplementos que solo | -287 | -140 | 2.33 |
| 117 | TINCALM | 109.107 | 109.9 | 0.79 | TinCalm | -273 | 220 | 3.43 |
| 120 | AYUDA A REDUCIR | 112.64 | 113.4 | 0.76 | Ayuda a reducir | -140 | 0 | 3.53 |
| 123 | INTERNO | 115.44 | 115.967 | 0.53 | interno, | 60 | -13 | 2.8 |
| 126 | ZONA AUDITIVA | 117.473 | 118.3 | 0.83 | zona auditiva | -27 | 80 | 2.03 |
| 129 | GENERA LOS RUIDOS | 120.54 | 121.4 | 0.86 | genera los ruidos | 60 | 160 | 3.07 |
| 132 | byFloravance | 122.273 | 124.833 | 2.56 | — |  |  | 1.73 |
| 135 | Eteina | 122.707 | 123.467 | 0.76 | TinCalm | 267 | 587 | 0.43 |
| 138 | oidu | 123.073 | 123.9 | 0.83 | — |  |  | 0.37 |
| 141 | Pledids | 123.54 | 123.833 | 0.29 | — |  |  | 0.47 |
| 144 | Pirdka | 124.607 | 124.9 | 0.29 | — |  |  | 1.07 |
| 147 | DUERMES O HACES TU DIA | 127.873 | 128.967 | 1.09 | duermes o haces tu día | -147 | -113 | 3.27 |
| 150 | QUELO APLICAS | 131.473 | 132.1 | 0.63 | que lo aplicas, | 113 | -20 | 3.6 |
| 153 | PARA CONTAR TU PROPIA | 134.207 | 135.033 | 0.83 | para contar tu propia | 147 | -107 | 2.73 |
| 156 | by Flonuvobeo | 135.04 | 136.8 | 1.76 | — |  |  | 0.83 |
| 159 | Y SIENTE.LA DIFERENCIA | 137.407 | 138.4 | 0.99 | y siente la diferencia | 67 | 60 | 2.37 |
| 162 | Tinicalm | 139.807 | 143.833 | 4.03 | — |  |  | 2.4 |
| 165 | ySeguro | 139.807 | 140.033 | 0.23 | — |  |  | 0.0 |
| 168 | Eleetiva ySegura | 140.073 | 140.933 | 0.86 | — |  |  | 0.27 |
| 171 | by Floravance | 142.04 | 143.833 | 1.79 | — |  |  | 1.97 |
| 174 | Efeeti ySeguto | 142.74 | 143.833 | 1.09 | — |  |  | 0.7 |
| 177 | Tinicalm | 143.873 | 144.25 | 0.38 | — |  |  | 1.13 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-359 y 422-474
# transiciones detectadas con señal clara: 386
# n=386
# onset_ms (pico de cambio - inicio whisper de la palabra): media=18.6 mediana=33.3 min=-67 max=100
# height del pico (px), n=386: media=45.7 min=19 max=51 mediana=51.0
# width del pico (px), n=386: media=256.9 min=53 max=358 mediana=267.0
# duracion hasta asentar (ms desde el pico), n=316: media=98.0 min=67 max=300
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | MIRA ATENTAMENTE LO QU | 70.3 | 80.3 | 72 | 2 | sin_cara |  |  |  |  |  |
| 3 | PITIDOS EN ELOIDO | 70.0 | 66.4 | 78 | 1 | sin_cara |  |  |  |  |  |
| 6 | FOROSDE | 70.2 | 35.8 | 81 | 1 | bajo_el_cuello | 114 | 605 | 304 | 846 | 725 |
| 9 | USAR UN PARCHE | 70.2 | 58.8 | 76 | 1 | sin_cara |  |  |  |  |  |
| 12 | LATIDOS EN TU ODO | 70.0 | 70.0 | 72 | 1 | sin_cara |  |  |  |  |  |
| 15 | LO QUE DICE LA GENTE | 70.2 | 79.6 | 81 | 1 | sin_cara |  |  |  |  |  |
| 18 | HAS LEDO | 69.9 | 37.2 | 93 | 1 | bajo_el_cuello | 160 | 335 | 389 | 449 | 784 |
| 21 | "ESPARA SIEMPRE" | 70.5 | 44.2 | 81 | 2 | sobre_el_cuello | 0 | 329 | 455 | 740 | 593 |
| 24 | CIENTOS DE COMENTARIOS | 70.1 | 49.4 | 70 | 2 | sin_cara |  |  |  |  |  |
| 27 | DE GENTE RESIGNADA DIC | 70.0 | 72.8 | 69 | 2 | sin_cara |  |  |  |  |  |
| 30 | QUENOPIERDAS TIEMPO | 70.3 | 57.5 | 72 | 2 | bajo_el_cuello | 411 | 486 | 503 | 704 | 1053 |
| 33 | CON ELLO | 70.2 | 36.1 | 81 | 1 | bajo_el_cuello | 389 | 512 | 480 | 769 | 1001 |
| 36 | Vitamins | 87.9 | 12.8 | 45 | 1 | bajo_el_cuello | 698 | 403 | 303 | 316 | 953 |
| 39 | ES QUE ESTaN LLENOS | 70.0 | 75.7 | 77 | 1 | bajo_el_cuello | 314 | 438 | 273 | 320 | 928 |
| 42 | LA MAYORiA DE LA GENTE | 70.3 | 65.7 | 73 | 2 | sin_cara |  |  |  |  |  |
| 45 | NO PORQUE NO QUIERAN S | 70.2 | 62.5 | 71 | 2 | sin_cara |  |  |  |  |  |
| 48 | LA EVOLUCIN DE ESTA | 70.0 | 79.4 | 72 | 1 | bajo_el_cuello | 187 | 891 | 25 | 788 | 799 |
| 51 | Pharmaton | 60.1 | 15.0 | 51 | 1 | sin_cara |  |  |  |  |  |
| 54 | oharn | 44.4 | 8.6 | 54 | 1 | sin_cara |  |  |  |  |  |
| 57 | EL SIGUIENTE QUE LLEGA | 70.3 | 56.5 | 73 | 2 | sin_cara |  |  |  |  |  |
| 60 | ELDETALLE | 70.2 | 40.0 | 84 | 1 | bajo_el_cuello | 297 | 442 | 306 | 405 | 912 |
| 63 | PASTILLAS DE GINCO QUE | 70.3 | 71.0 | 74 | 2 | sin_cara |  |  |  |  |  |
| 66 | Tintles Sound Therapy  | 35.1 | 27.9 | 55 | 2 | sin_cara |  |  |  |  |  |
| 69 | TERAPIAS DE SONIDO QUE | 70.2 | 71.2 | 73 | 2 | sin_cara |  |  |  |  |  |
| 72 | NADIE ESTABA TRATANDO  | 70.3 | 48.3 | 72 | 2 | sin_cara |  |  |  |  |  |
| 75 | YELE | 70.0 | 19.7 | 78 | 1 | bajo_el_cuello | 39 | 427 | 359 | 734 | 654 |
| 78 | 85%DE LOS CASOS | 70.2 | 69.0 | 84 | 1 | sin_cara |  |  |  |  |  |
| 81 | ESTENALERTA PERMANENTE | 70.2 | 54.4 | 71 | 2 | sin_cara |  |  |  |  |  |
| 84 | ELD NERVIO SE INFLAMA | 70.3 | 78.1 | 68 | 1 | sin_cara |  |  |  |  |  |
| 87 | ZUMBIDOS QUE NADIE MaS | 70.0 | 73.6 | 72 | 2 | bajo_el_cuello | 126 | 121 | 496 | 125 | 774 |
| 90 | COMENTARIOS | 70.2 | 50.6 | 72 | 1 | sin_cara |  |  |  |  |  |
| 93 | ESTABA ATACANDO | 70.3 | 65.7 | 70 | 1 | sin_cara |  |  |  |  |  |
| 96 | Pnol | 90.9 | 7.2 | 24 | 1 | sin_cara |  |  |  |  |  |
| 99 | Tinicalm INIL | 68.4 | 36.1 | 116 | 2 | sobre_el_cuello | 0 | 234 | 308 | 233 | 567 |
| 102 | DISEnADO PARA COLOCARS | 70.2 | 65.6 | 69 | 2 | sin_cara |  |  |  |  |  |
| 105 | PRECISA DE EXTRACTOS N | 70.2 | 40.6 | 69 | 3 | sin_cara |  |  |  |  |  |
| 108 | SORPRENDENTEMENTE POSI | 70.3 | 73.3 | 69 | 2 | sin_cara |  |  |  |  |  |
| 111 | LA RELAJACION AUDITIVA | 70.2 | 53.5 | 74 | 2 | sin_cara |  |  |  |  |  |
| 114 | SUPLEMENTOS QUE SOLO | 70.2 | 65.4 | 74 | 2 | sin_cara |  |  |  |  |  |
| 117 | TINCALM | 70.3 | 31.4 | 78 | 1 | sin_cara |  |  |  |  |  |
| 120 | AYUDA A REDUCIR | 70.3 | 61.4 | 72 | 1 | sobre_el_cuello | 0 | 140 | 479 | 355 | 567 |
| 123 | INTERNO | 70.3 | 29.4 | 78 | 1 | bajo_el_cuello | 51 | 248 | 457 | 424 | 660 |
| 126 | ZONA AUDITIVA | 70.2 | 54.0 | 84 | 1 | sin_cara |  |  |  |  |  |
| 129 | GENERA LOS RUIDOS | 70.2 | 70.3 | 75 | 1 | sin_cara |  |  |  |  |  |
| 132 | byFloravance | 37.7 | 21.1 | 54 | 1 | sin_cara |  |  |  |  |  |
| 135 | Eteina | 64.5 | 9.2 | 36 | 1 | sin_cara |  |  |  |  |  |
| 138 | oidu | 64.5 | 6.7 | 30 | 1 | sin_cara |  |  |  |  |  |
| 141 | Pledids | 66.7 | 9.5 | 42 | 1 | sin_cara |  |  |  |  |  |
| 144 | Pirdka | 65.5 | 9.7 | 39 | 1 | bajo_el_cuello | 353 | 364 | 479 | 372 | 1034 |
| 147 | DUERMES O HACES TU DIA | 70.2 | 74.7 | 77 | 2 | bajo_el_cuello | 161 | 386 | 379 | 387 | 810 |
| 150 | QUELO APLICAS | 70.2 | 56.5 | 69 | 1 | sobre_el_cuello | 0 | 354 | 227 | 431 | 489 |
| 153 | PARA CONTAR TU PROPIA | 70.3 | 60.3 | 74 | 2 | bajo_el_cuello | 162 | 145 | 573 | 361 | 806 |
| 156 | by Flonuvobeo | 52.2 | 20.6 | 48 | 1 | sobre_el_cuello | 0 | 135 | 566 | 361 | 832 |
| 159 | Y SIENTE.LA DIFERENCIA | 70.4 | 39.9 | 70 | 2 | bajo_el_cuello | 275 | 507 | 336 | 494 | 914 |
| 162 | Tinicalm | 32.0 | 54.6 | 177 | 1 | arriba_de_la_cabeza | 115 | 412 | 436 | 817 | 615 |
| 165 | ySeguro | 73.2 | 13.3 | 33 | 1 | bajo_el_cuello | 83 | 412 | 436 | 817 | 615 |
| 168 | Eleetiva ySegura | 72.5 | 12.8 | 39 | 2 | sin_cara |  |  |  |  |  |
| 171 | by Floravance | 36.8 | 26.9 | 57 | 1 | sin_cara |  |  |  |  |  |
| 174 | Efeeti ySeguto | 74.4 | 13.9 | 40 | 2 | sin_cara |  |  |  |  |  |
| 177 | Tinicalm | 53.2 | 27.8 | 105 | 1 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «MIRA ATENTAMENTE LO QUE» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('MontserratSubrayada-Bold', 0.804), ('Staatliches-Regular', 0.063), ('Koulen-Regular', 0.036)]`
- familia_tal_cual: `[('MontserratSubrayada-Bold', 0.609), ('MontserratSubrayada-Regular', 0.385), ('DiplomataSC-Regular', 0.001)]`
- estilo_letra: `clara`
- color_letra: `#FBFAFC`
- trazo_rel_alto_letra: `0.126`
- contorno_oscuro_px: `8`
- contorno_color: `#352E29`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#242729', 'desvio': 72.2}`
- mayusculas: `True`
- medida_casa: `no hay cuadro limpio cerca`

### #27 · «DE GENTE RESIGNADA DICIENDOTE» · t=23.9
![27](recortes/ev27_23.90.png)

- familia_tinta: `[('MontserratSubrayada-Bold', 0.628), ('RedditSans-Bold', 0.055), ('AlegreyaSansSC-Bold', 0.042)]`
- familia_tal_cual: `[('MontserratSubrayada-Bold', 0.802), ('ZillaSlabHighlight-Bold', 0.117), ('MontserratSubrayada-Regular', 0.04)]`
- estilo_letra: `clara`
- color_letra: `#FFFDFE`
- trazo_rel_alto_letra: `0.123`
- contorno_oscuro_px: `8`
- contorno_color: `#151011`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#222226', 'desvio': 46.9}`
- mayusculas: `True`
- interlinea_rel: `1.11`
- tamano_renglones: `[0.0375, 0.0328]`

### #57 · «EL SIGUIENTE QUE LLEGA» · t=51.4
![57](recortes/ev57_51.40.png)

- familia_tinta: `[('MontserratSubrayada-Bold', 0.437), ('PixelifySans[wght]', 0.13), ('Righteous-Regular', 0.036)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.801), ('ZillaSlabHighlight-Bold', 0.166), ('MontserratSubrayada-Bold', 0.011)]`
- estilo_letra: `clara`
- color_letra: `#FFFDF8`
- trazo_rel_alto_letra: `0.117`
- contorno_oscuro_px: `8`
- contorno_color: `#1F120D`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#150F0C', 'desvio': 42.3}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#CE6A0F', 'contraste': 3.17, 'oscurece_anillo_1a6px': [-6.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'sombra_corrida_px': [-76.5, 5.4], 'alto_tinta_px': 34, 'ancho_tinta_px': 140}`

### #90 · «COMENTARIOS» · t=84.9
![90](recortes/ev90_84.90.png)

- familia_tinta: `[('AlegreyaSansSC-ExtraBold', 0.212), ('MontserratSubrayada-Bold', 0.13), ('Staatliches-Regular', 0.097)]`
- familia_tal_cual: `[('MontserratSubrayada-Bold', 0.64), ('MontserratSubrayada-Regular', 0.226), ('ZillaSlabHighlight-Regular', 0.087)]`
- estilo_letra: `clara`
- color_letra: `#FFFBFF`
- trazo_rel_alto_letra: `0.118`
- contorno_oscuro_px: `8`
- contorno_color: `#1B0D0C`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#393004', 'desvio': 51.9}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#745D3D', 'contraste': 1.56, 'oscurece_anillo_1a6px': [-0.7, 0.3, 0.0, 0.0, 0.0, 0.0], 'sombra_corrida_px': [25.0, -9.5], 'alto_tinta_px': 36, 'ancho_tinta_px': 103}`

### #120 · «AYUDA A REDUCIR» · t=113.4
![120](recortes/ev120_113.40.png)

- familia_tinta: `[('Staatliches-Regular', 0.795), ('MontserratSubrayada-Bold', 0.111), ('Koulen-Regular', 0.016)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.816), ('MontserratSubrayada-Regular', 0.121), ('MontserratSubrayada-Bold', 0.011)]`
- estilo_letra: `clara`
- color_letra: `#FBFCFC`
- trazo_rel_alto_letra: `0.121`
- contorno_oscuro_px: `8`
- contorno_color: `#2D2929`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#6CA8A9', 'desvio': 67.2}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#EBB0AE', 'contraste': 1.02, 'oscurece_anillo_1a6px': [-5.3, -3.3, 0.0, 0.3, 0.0, 0.7], 'sombra_corrida_px': [15.7, 11.6], 'alto_tinta_px': 36, 'ancho_tinta_px': 225}`

### #150 · «QUELO APLICAS» · t=131.9
![150](recortes/ev150_131.90.png)

- familia_tinta: `[('MontserratSubrayada-Bold', 0.793), ('Righteous-Regular', 0.085), ('RedditSans-Bold', 0.061)]`
- familia_tal_cual: `[('MontserratSubrayada-Regular', 0.782), ('MontserratSubrayada-Bold', 0.147), ('BrunoAceSC-Regular', 0.021)]`
- estilo_letra: `clara`
- color_letra: `#FEFDFE`
- trazo_rel_alto_letra: `0.122`
- contorno_oscuro_px: `8`
- contorno_color: `#281711`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#B06624', 'desvio': 35.1}`
- mayusculas: `True`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | MIRA ATENTAMENTE LO QUE | 1.0 | 0.9 | 1.0 | False | ATENTAMENTE, LO | #D47318 |
| 3 | PITIDOS EN ELOIDO | 0.97 | 1.03 | 0.75 | True | EN, ELOIDO | #C7621A |
| 6 | FOROSDE | 0.93 | 0.43 | 0.5 | False | — |  |
| 9 | USAR UN PARCHE | 1.0 | 1.33 | 0.6 | True | PARCHE | #D16D07 |
| 12 | LATIDOS EN TU ODO | 0.97 | 1.26 | 0.7 | True | — |  |
| 15 | LO QUE DICE LA GENTE | 1.0 | 0.96 | 0.8 | True | DICE | #DB6803 |
| 18 | HAS LEDO | 0.94 | 0.83 | 0.5 | True | LEDO | #CD6E13 |
| 21 | "ESPARA SIEMPRE" | 0.97 | 0.63 | 0.65 | False | — |  |
| 24 | CIENTOS DE COMENTARIOS | 1.0 | 0.83 | 1.0 | False | — |  |
| 27 | DE GENTE RESIGNADA DICIEND | 1.0 | 1.39 | 1.3 | True | RESIGNADA, DICIENDOTE | #CD6B0C |
| 30 | QUENOPIERDAS TIEMPO | 0.78 | 0.93 | 0.9 | True | — |  |
| 33 | CON ELLO | 1.0 | 0.63 | 0.5 | True | — |  |
| 36 | Vitamins |  | 4.33 | 0.5 | True | — |  |
| 39 | ES QUE ESTaN LLENOS | 1.0 | 1.39 | 0.8 | True | ESTaN, LLENOS | #C7660B |
| 42 | LA MAYORiA DE LA GENTE | 1.0 | 1.06 | 0.9 | True | MAYORiA, DE, LA, GENTE | #C26612 |
| 45 | NO PORQUE NO QUIERAN SABER | 1.0 | 1.33 | 1.2 | True | — |  |
| 48 | LA EVOLUCIN DE ESTA | 0.97 | 0.83 | 0.8 | True | LA, EVOLUCIN | #C56C1A |
| 51 | Pharmaton |  | 3.03 | 0.5 | True | — |  |
| 54 | oharn |  | 0.73 | 0.5 | True | — |  |
| 57 | EL SIGUIENTE QUE LLEGA | 1.0 | 0.89 | 0.95 | False | SIGUIENTE, QUE | #CE6A06 |
| 60 | ELDETALLE | 0.95 | 0.66 | 0.5 | True | — |  |
| 63 | PASTILLAS DE GINCO QUE | 0.93 | 1.16 | 0.95 | True | — |  |
| 66 | Tintles Sound Therapy App |  | 2.06 | 1.1 | True | — |  |
| 69 | TERAPIAS DE SONIDO QUE | 1.0 | 1.06 | 0.95 | True | — |  |
| 72 | NADIE ESTABA TRATANDO EL | 1.0 | 0.99 | 1.05 | False | — |  |
| 75 | YELE | 0.75 | 0.49 | 0.5 | False | — |  |
| 78 | 85%DE LOS CASOS | 0.97 | 1.96 | 0.5 | True | — |  |
| 81 | ESTENALERTA PERMANENTE | 0.9 | 1.36 | 1.05 | True | — |  |
| 84 | ELD NERVIO SE INFLAMA | 0.98 | 1.26 | 0.9 | True | INFLAMA | #C86515 |
| 87 | ZUMBIDOS QUE NADIE MaSESCU | 0.98 | 1.53 | 1.3 | True | — |  |
| 90 | COMENTARIOS | 1.0 | 0.53 | 0.55 | False | — |  |
| 93 | ESTABA ATACANDO | 1.0 | 1.06 | 0.7 | True | ATACANDO | #D4730C |
| 96 | Pnol |  | -0.04 | 0.5 | False | — |  |
| 99 | Tinicalm INIL | 0.78 | 0.36 | 0.6 | False | — |  |
| 102 | DISEnADO PARA COLOCARSEJUS | 0.98 | 1.46 | 1.3 | True | DISEnADO, PARA | #C37013 |
| 105 | PRECISA DE EXTRACTOS NATUR | 1.0 | 1.96 | 1.35 | True | — |  |
| 108 | SORPRENDENTEMENTE POSITIVO | 1.0 | 1.73 | 1.3 | True | — |  |
| 111 | LA RELAJACION AUDITIVA | 1.0 | 1.09 | 1.0 | True | — |  |
| 114 | SUPLEMENTOS QUE SOLO | 1.0 | 0.93 | 0.9 | True | — |  |
| 117 | TINCALM | 1.0 | 0.79 | 0.5 | True | — |  |
| 120 | AYUDA A REDUCIR | 1.0 | 0.76 | 0.65 | True | — |  |
| 123 | INTERNO | 1.0 | 0.53 | 0.5 | True | — |  |
| 126 | ZONA AUDITIVA | 1.0 | 0.83 | 0.6 | True | — |  |
| 129 | GENERA LOS RUIDOS | 1.0 | 0.86 | 0.75 | True | — |  |
| 132 | byFloravance |  | 2.56 | 0.6 | True | — |  |
| 135 | Eteina | 0.62 | 0.76 | 0.5 | True | — |  |
| 138 | oidu |  | 0.83 | 0.5 | True | — |  |
| 141 | Pledids |  | 0.29 | 0.5 | False | — |  |
| 144 | Pirdka |  | 0.29 | 0.5 | False | — |  |
| 147 | DUERMES O HACES TU DIA | 1.0 | 1.09 | 0.9 | True | — |  |
| 150 | QUELO APLICAS | 0.96 | 0.63 | 0.6 | True | APLICAS | #CF761B |
| 153 | PARA CONTAR TU PROPIA | 1.0 | 0.83 | 0.9 | False | — |  |
| 156 | by Flonuvobeo |  | 1.76 | 0.6 | True | — |  |
| 159 | Y SIENTE.LA DIFERENCIA | 0.98 | 0.99 | 0.95 | True | DIFERENCIA | #D0700E |
| 162 | Tinicalm |  | 4.03 | 0.5 | True | — |  |
| 165 | ySeguro |  | 0.23 | 0.5 | False | — |  |
| 168 | Eleetiva ySegura |  | 0.86 | 0.75 | True | — |  |
| 171 | by Floravance |  | 1.79 | 0.6 | True | — |  |
| 174 | Efeeti ySeguto |  | 1.09 | 0.65 | True | — |  |
| 177 | Tinicalm |  | 0.38 | 0.5 | False | — |  |


## Límites

- se midió una muestra de 60 eventos de 181 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
