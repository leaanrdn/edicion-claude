# Texto de la referencia · f1.mp4

- duración 65.77 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (58 con curva de entrada medible)
- datos reusados del caché: OCR de 65099ba98567e8c9\_analisis\_work_sin_gemini\f1\ocr_denso.json; transcripción f1.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 2, 'entra_izq+escala': 1, 'fundido+entra_der+pop': 3, 'entra_der+pop': 1, 'fundido+sube+pop': 3, 'baja+pop': 1, 'fundido+sube+escala': 5, 'entra_der+escala': 3, 'fundido': 8, 'fundido+baja+escala': 5, 'fundido+entra_der+escala': 1, 'sube+escala': 3, 'entra_izq+pop': 1, 'entra_der': 1, 'baja+escala': 2, 'entra_izq+suma_palabras': 1, 'fundido_corto': 6, 'fundido+escala': 3, 'sube+pop': 1, 'entra_izq': 1, 'escala': 1, 'fundido+entra_izq+pop': 2, 'fundido+entra_izq+escala': 1, 'fundido+pop': 2, 'corte': 1, 'fundido+baja+pop': 1}
- **easings**: {'in_cubic': 15, 'in_out_cubic': 7, 'out_cubic': 9, 'in_quad': 8, 'n/a (≤3 cuadros)': 2, 'lineal': 5, 'out_quad': 5, 'back_out': 6, 'n/a (corte)': 1}
- **duración de entrada (cuadros)**: mediana 17 · rango 1-27
- **entrada − inicio de la palabra (ms)**: mediana -73 · rango -1300…1693
- **relación con la cabeza**: {'sin_cara': 46, 'SOBRE_LA_CARA': 4, 'bajo_el_cuello': 7, 'sobre_el_cuello': 3}
- **y del centro del texto (%)**: mediana 54.4
- **familia (1.ª opción sobre la tinta)**: {'Arvo-BoldItalic': 1, 'Scada-Italic': 1, 'IBMPlexMono-MediumItalic': 1, 'QuattrocentoSans-BoldItalic': 1, 'Cantarell-Italic': 1, 'RobotoMono-Italic[wght]': 1}
- **lectura insuficiente**: 13
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.544, 'h_letra': 0.0552}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | BAJALOS ZUMBIDOS | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido | 5 |
| 1 | usted tiene los | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+pop | 19 |
| 3 | de la naturaleza | 2.64 | entra_izq+escala | 20 | in_cubic (0.158) | 0.68 | 1.0 | 18.0 | -52.0 | seco | fundido+sale_der+pierde_palabras | 16 |
| 4 | en estas 4 | 3.207 | fundido+entra_der+pop | 18 | in_out_cubic (0.21) | 0.52 | 1.231 | -6.0 | 82.0 |  | fundido+sale_izq | 20 |
| 6 | se llaman ginkgo | 4.673 | entra_der+pop | 10 | out_cubic (0.215) | 0.72 | 2.71 | -157.0 | 328.0 |  | fundido | 14 |
| 8 | yzinc | 8.207 | fundido+sube+pop | 17 | in_quad (0.119) | 0.23 | 1.082 | 15.0 | 0.0 |  | fundido+sale_arriba | 19 |
| 9 | yesta dejando | 8.673 | baja+pop | 21 | in_out_cubic (0.11) | 0.73 | 0.992 | -64.5 | -16.0 | seco | sale_abajo+pop | 19 |
| 11 | coman los bichos | 9.473 | fundido+entra_der+pop | 27 | out_cubic (0.221) | 0.46 | 0.26 | 94.0 | 105.0 |  | fundido+sale_der+pop | 18 |
| 12 | esa television encendida | 10.807 | fundido+sube+escala | 12 | in_cubic (0.159) | 0.34 | 0.706 | 111.0 | 10.0 |  | fundido_corto | 12 |
| 14 | esas conversaciones donde | 13.173 | fundido+sube+escala | 7 | in_cubic (0.271) | 0.33 | 0.632 | 114.0 | 56.0 |  | sale_abajo+escala | 20 |
| 16 | asientes sin haber | 14.573 | entra_der+escala | 23 | in_cubic (0.104) | 0.79 | 0.602 | 105.0 | 114.0 |  | sale_izq+pop | 13 |
| 17 | entendido nada | 15.573 | fundido | 21 | out_cubic (0.157) | 0.26 | 0.975 | -5.0 | 0.0 |  | sale_izq+pop | 15 |
| 19 | que aparece | 17.04 | fundido | 20 | in_quad (0.134) | 0.2 | 1.043 | -1.0 | 8.0 |  | fundido+sale_arriba+escala | 13 |
| 20 | justo cuando todo | 17.507 | fundido+baja+escala | 23 | in_out_cubic (0.234) | 0.25 | 0.561 | -95.0 | 14.0 | seco | sale_arriba+escala | 13 |
| 22 | silencio | 19.307 | fundido+baja+escala | 17 | n/a (≤3 cuadros) (None) | 0.41 | 0.772 | -50.0 | 14.0 |  | fundido+sale_abajo+escala | 16 |
| 24 | edad | 20.307 | fundido+entra_der+escala | 7 | in_cubic (0.297) | 0.5 | 0.849 | -10.0 | 22.7 | seco | fundido | 7 |
| 25 | son los primeros | 20.54 | fundido | 25 | in_quad (0.288) | 0.39 | 1.047 | 6.0 | 1.0 | seco | fundido_corto | 10 |
| 27 | nervio auditivo | 22.04 | sube+escala | 24 | in_cubic (0.148) | 0.73 | 0.267 | 56.0 | -34.0 |  | no se aísla la letra (color) |  |
| 28 | inflamandose por dentro | 22.907 | fundido | 7 | out_cubic (0.116) | 0.41 | 0.948 | 1.0 | 6.0 |  | fundido+sale_abajo+pop | 12 |
| 30 | actuan sobre el | 25.573 | entra_izq+pop | 23 | lineal (0.488) | 0.86 | 1.07 | 67.5 | -86.0 |  | sale_izq | 4 |
| 32 | devolviendole el riego | 27.273 | fundido+baja+escala | 15 | in_cubic (0.212) | 0.42 | 0.868 | -38.0 | -10.1 |  | sale_abajo+escala | 12 |
| 33 | riego | 28.64 | entra_der+escala | 7 | in_out_cubic (0.199) | 0.96 | 0.882 | -24.6 | 96.0 | seco | fundido+escala | 23 |
| 35 | tu inflamaci6n baja | 29.04 | fundido | 20 | lineal (0.161) | 0.29 | 0.942 | -6.0 | 0.0 |  | fundido+sale_der+escala | 22 |
| 36 | zumbido se calma | 30.773 | fundido+sube+escala | 17 | in_cubic (0.296) | 0.48 | 0.517 | 57.9 | -30.0 | seco | fundido+pop | 12 |
| 38 | ese pitido siga | 32.84 | entra_der | 10 | out_quad (0.124) | 0.93 | 0.996 | 1.0 | 25.2 | zoom | sale_abajo+escala | 18 |
| 40 | la concentraci6n | 35.107 | baja+escala | 23 | in_cubic (0.175) | 0.86 | 0.319 | -44.0 | 31.0 | seco | sale_arriba+pop | 19 |
| 41 | conversaciones | 36.273 | entra_izq+suma_palabras | 11 | in_out_cubic (0.12) | 0.82 | 0.967 | -5.0 | -20.0 |  | fundido | 18 |
| 43 | son medicina | 37.74 | entra_der+escala | 19 | out_cubic (0.208) | 0.69 | 0.883 | -14.0 | 80.0 |  | fundido+pop | 23 |
| 44 | Tinicaln | 37.873 | fundido_corto | 14 | back_out (0.23) | 0.97 | 1.012 | 1.0 | 0.0 | seco | no se aísla la letra (color) |  |
| 46 | calmar | 38.373 | fundido+baja+escala | 15 | in_quad (0.275) | 0.38 | 0.578 | -58.0 | 0.0 |  | fundido_corto | 17 |
| 48 | llevar un | 40.307 | fundido+sube+escala | 16 | back_out (0.177) | 0.29 | 0.588 | 89.0 | 12.0 | desenfoque | fundido+sale_abajo+pop | 16 |
| 49 | tinnitus bajo | 40.707 | fundido+sube+pop | 19 | in_quad (0.184) | 0.31 | 0.614 | 57.2 | 0.0 |  | fundido+pop | 20 |
| 51 | este tinicalm de | 42.073 | fundido+escala | 22 | in_cubic (0.595) | 0.43 | 0.878 | -13.0 | 0.0 | zoom | pop | 16 |
| 52 | Tinicalm | 42.673 | fundido_corto | 19 | out_cubic (0.228) | 0.77 | 0.995 | 3.0 | 8.0 | seco | sale_izq+pop | 16 |
| 54 | 12Piozas | 42.673 | fundido | 20 | lineal (0.212) | 0.46 | 0.992 | 1.0 | 0.0 | seco | fundido_corto | 14 |
| 56 | Dolorde Oido | 42.673 | sube+pop | 20 | in_cubic (0.223) | 0.77 | 1.0 | 16.0 | 1.0 | seco | fundido+pop | 13 |
| 57 | Efectivo ySeguro | 42.673 | fundido_corto | 19 | out_cubic (0.204) | 0.68 | 1.012 | 2.0 | 0.0 | seco | fundido_corto | 15 |
| 59 | son las4 | 44.24 | fundido+entra_der+pop | 16 | out_cubic (0.126) | 0.25 | 0.227 | 17.0 | 38.0 | deslizamiento | sale_arriba+pop | 16 |
| 60 | Tinicalm | 44.273 | entra_izq | 15 | in_out_cubic (0.123) | 0.76 | 0.959 | 2.4 | -16.0 | seco | fundido_corto | 8 |
| 62 | plantas que miles | 44.773 | escala | 16 | in_quad (0.062) | 0.9 | 0.855 | 0.0 | 0.0 | zoom | fundido | 15 |
| 64 | calmar su zumbido | 46.64 | fundido_corto | 21 | back_out (0.214) | 0.79 | 0.988 | -2.0 | 0.0 |  | sale_arriba+pop | 13 |
| 65 | gracias a su | 48.24 | fundido+escala | 15 | in_cubic (0.337) | 0.22 | 0.505 | 13.0 | 0.0 |  | escala | 15 |
| 67 | tu cuerpo las | 50.073 | fundido+sube+pop | 24 | in_quad (0.182) | 0.47 | 0.641 | 135.0 | -15.1 | fundido | fundido+sale_abajo+escala | 23 |
| 68 | hasta 9 veces | 51.507 | fundido+entra_izq+pop | 26 | in_cubic (0.318) | 0.25 | 1.074 | -9.0 | -128.0 |  | sale_abajo+escala | 16 |
| 70 | hoy es tu | 53.707 | fundido+escala | 15 | back_out (0.185) | 0.24 | 0.177 | 3.0 | -2.0 | seco | sale_izq+pierde_palabras | 14 |
| 72 | hay una promoci on | 55.44 | fundido_corto | 11 | back_out (0.21) | 0.89 | 0.946 | 11.3 | 0.0 |  | fundido+pop | 17 |
| 73 | compra dos y Tinicalm | 57.107 | fundido_corto | 19 | back_out (0.198) | 0.72 | 1.0 | 0.0 | 0.0 | seco | sale_arriba+pierde_palabras | 17 |
| 75 | Illévate dos gratis Tinica | 57.707 | fundido+entra_izq+pop | 20 | out_cubic (0.316) | 0.18 | 1.041 | 28.0 | -33.0 |  | fundido+sale_arriba+pop | 16 |
| 76 | si todavia Tinicalm | 58.607 | fundido+entra_izq+escala | 23 | in_cubic (0.853) | 0.2 | 1.031 | 9.0 | -18.0 |  | fundido+sale_abajo+escala | 23 |
| 78 | el enlace hacia Tinicalm | 60.007 | fundido | 10 | out_quad (0.134) | 0.52 | 0.965 | -13.0 | 5.0 | zoom | sale_arriba+pop | 15 |
| 80 | Tinicalm | 60.173 | fundido+sube+escala | 8 | lineal (0.075) | 0.48 | 0.657 | 34.0 | 0.0 | seco | no se aísla la letra (color) |  |
| 81 | byFloravance | 60.173 | sube+escala | 8 | out_quad (0.142) | 0.94 | 0.836 | 26.0 | 2.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 83 | Efectivo | 60.173 | sube+escala | 9 | lineal (0.088) | 0.71 | 0.196 | 41.0 | 1.7 | fundido | fundido+escala | 5 |
| 84 | Compra 2unidadesy llevate  | 60.173 | fundido | 14 | out_quad (0.173) | 0.61 | 1.002 | -1.0 | 0.0 | seco | corte | 2 |
| 86 | abajo | 60.807 | fundido+pop | 14 | in_quad (0.234) | 0.53 | 1.259 | -7.0 | -4.0 | seco | fundido | 20 |
| 88 | consigue el tuyo | 61.073 | fundido+baja+escala | 24 | in_cubic (0.419) | 0.21 | 0.402 | -76.0 | 0.0 | zoom | sale_arriba+escala | 15 |
| 89 | Auditiva | 61.84 | corte | 1 | n/a (corte) (None) | 0.57 | 0.934 | -4.0 | 0.0 |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 91 | antes de que | 62.373 | fundido+pop | 11 | in_out_cubic (0.183) | 0.52 | 1.153 | 9.2 | -4.0 | seco | fundido+pierde_palabras | 11 |
| 92 | agoten otra | 62.74 | baja+escala | 19 | n/a (≤3 cuadros) (None) | 0.95 | 0.531 | -44.3 | 7.8 | seco | fundido | 7 |
| 94 | Eectno | 63.473 | fundido+baja+pop | 12 | out_quad (0.143) | 0.16 | 0.933 | -18.0 | 0.0 | seco | fundido+escala | 4 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | BAJALOS ZUMBIDOS | 0.0 | 4.7 | 4.7 | de zumbidos | -1300 | 2840 |  |
| 1 | usted tiene los | 0.0 | 1.367 | 1.37 | Usted tiene los | 0 | 547 | 0.0 |
| 3 | de la naturaleza | 2.64 | 3.267 | 0.63 | de la naturaleza | 140 | -13 | 2.64 |
| 4 | en estas 4 | 3.207 | 3.933 | 0.73 | en estas | -73 | 253 | 0.57 |
| 6 | se llaman ginkgo | 4.673 | 6.467 | 1.79 | Se llaman ginkgo | -107 | 607 | 1.47 |
| 8 | yzinc | 8.207 | 8.9 | 0.69 | y zinc, | 67 | 320 | 3.53 |
| 9 | yesta dejando | 8.673 | 9.433 | 0.76 | y está dejando | -87 | 33 | 0.47 |
| 11 | coman los bichos | 9.473 | 10.833 | 1.36 | coman los bichos. | -427 | 93 | 0.8 |
| 12 | esa television encendida | 10.807 | 12.233 | 1.43 | Esa televisión encendida | -113 | 73 | 1.33 |
| 14 | esas conversaciones donde | 13.173 | 14.367 | 1.19 | esas conversaciones donde | -207 | -193 | 2.37 |
| 16 | asientes sin haber | 14.573 | 15.633 | 1.06 | asientes sin haber | 13 | -27 | 1.4 |
| 17 | entendido nada | 15.573 | 16.233 | 0.66 | entendido nada, | -87 | -87 | 1.0 |
| 19 | que aparece | 17.04 | 17.9 | 0.86 | que aparece | -200 | 200 | 1.47 |
| 20 | justo cuando todo | 17.507 | 18.667 | 1.16 | justo cuando todo | -193 | -73 | 0.47 |
| 22 | silencio | 19.307 | 19.8 | 0.49 | silencio. | -33 | 60 | 1.8 |
| 24 | edad | 20.307 | 20.5 | 0.19 | edad, | 27 | -40 | 1.0 |
| 25 | son los primeros | 20.54 | 21.333 | 0.79 | son los primeros | -140 | -147 | 0.23 |
| 27 | nervio auditivo | 22.04 | 22.75 | 0.71 | nervio auditivo | -60 | -150 | 1.5 |
| 28 | inflamandose por dentro | 22.907 | 24.267 | 1.36 | inflamándose por dentro. | 7 | 187 | 0.87 |
| 30 | actuan sobre el | 25.573 | 26.367 | 0.79 | actúan sobre el | -87 | -133 | 2.67 |
| 32 | devolviendole el riego | 27.273 | 28.6 | 1.33 | devolviéndole el riego | -67 | 120 | 1.7 |
| 33 | riego | 28.64 | 29.0 | 0.36 | riego | 400 | 520 | 1.37 |
| 35 | tu inflamaci6n baja | 29.04 | 30.933 | 1.89 | tu inflamación baja, | -40 | 393 | 0.4 |
| 36 | zumbido se calma | 30.773 | 32.1 | 1.33 | zumbido se calma | -307 | -120 | 1.73 |
| 38 | ese pitido siga | 32.84 | 33.8 | 0.96 | ese pitido siga | -20 | 20 | 2.07 |
| 40 | la concentraci6n | 35.107 | 35.867 | 0.76 | la concentración | -33 | -53 | 2.27 |
| 41 | conversaciones | 36.273 | 37.833 | 1.56 | conversaciones. | -387 | 453 | 1.17 |
| 43 | son medicina | 37.74 | 38.467 | 0.73 | Son medicina | -160 | 7 | 1.47 |
| 44 | Tinicaln | 37.873 | 39.75 | 1.88 | — |  |  | 0.13 |
| 46 | calmar | 38.373 | 39.4 | 1.03 | calmar | -707 | 0 | 0.5 |
| 48 | llevar un | 40.307 | 40.8 | 0.49 | llevar un | -153 | -100 | 1.93 |
| 49 | tinnitus bajo | 40.707 | 42.4 | 1.69 | tinitus bajo | -193 | 860 | 0.4 |
| 51 | este tinicalm de | 42.073 | 43.233 | 1.16 | Tinicalm de | -507 | 53 | 1.37 |
| 52 | Tinicalm | 42.673 | 44.233 | 1.56 | Tinicalm | 93 | 1193 | 0.6 |
| 54 | 12Piozas | 42.673 | 44.233 | 1.56 | — |  |  | 0.0 |
| 56 | Dolorde Oido | 42.673 | 44.233 | 1.56 | — |  |  | 0.0 |
| 57 | Efectivo ySeguro | 42.673 | 44.233 | 1.56 | — |  |  | 0.0 |
| 59 | son las4 | 44.24 | 44.733 | 0.49 | son las | 260 | 213 | 1.57 |
| 60 | Tinicalm | 44.273 | 45.533 | 1.26 | Tinicalm | 1693 | 2493 | 0.03 |
| 62 | plantas que miles | 44.773 | 45.933 | 1.16 | plantas que miles | -7 | 373 | 0.5 |
| 64 | calmar su zumbido | 46.64 | 47.733 | 1.09 | calmar su zumbido. | -80 | 253 | 1.87 |
| 65 | gracias a su | 48.24 | 48.7 | 0.46 | Gracias a su | 40 | -40 | 1.6 |
| 67 | tu cuerpo las | 50.073 | 51.467 | 1.39 | tu cuerpo las | -467 | 307 | 1.83 |
| 68 | hasta 9 veces | 51.507 | 52.267 | 0.76 | hasta nueve veces | -13 | -33 | 1.43 |
| 70 | hoy es tu | 53.707 | 54.167 | 0.46 | Hoy es tu | -73 | -53 | 2.2 |
| 72 | hay una promoci on | 55.44 | 56.333 | 0.89 | hay una promoción | 20 | 133 | 1.73 |
| 73 | compra dos y Tinicalm | 57.107 | 57.867 | 0.76 | Compra dos y | 387 | -93 | 1.67 |
| 75 | Illévate dos gratis Tinica | 57.707 | 58.733 | 1.03 | llévate dos gratis. Si | -253 | -747 | 0.6 |
| 76 | si todavia Tinicalm | 58.607 | 59.967 | 1.36 | Si todavía | -773 | 167 | 0.9 |
| 78 | el enlace hacia Tinicalm | 60.007 | 60.767 | 0.76 | el enlace hacia | 27 | 47 | 1.4 |
| 80 | Tinicalm | 60.173 | 65.25 | 5.08 | — |  |  | 0.17 |
| 81 | byFloravance | 60.173 | 65.25 | 5.08 | — |  |  | 0.0 |
| 83 | Efectivo | 60.173 | 65.267 | 5.09 | — |  |  | 0.0 |
| 84 | Compra 2unidadesy llevate  | 60.173 | 64.967 | 4.79 | — |  |  | 0.0 |
| 86 | abajo | 60.807 | 61.433 | 0.63 | abajo, | 87 | 253 | 0.63 |
| 88 | consigue el tuyo | 61.073 | 62.333 | 1.26 | consigue el tuyo | -627 | 33 | 0.27 |
| 89 | Auditiva | 61.84 | 62.75 | 0.91 | — |  |  | 0.77 |
| 91 | antes de que | 62.373 | 62.7 | 0.33 | antes de que | 73 | -120 | 0.53 |
| 92 | agoten otra | 62.74 | 63.733 | 0.99 | agoten otra | -240 | 213 | 0.37 |
| 94 | Eectno | 63.473 | 63.567 | 0.09 | — |  |  | 0.73 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-719 y 413-1280
# transiciones detectadas con señal clara: 175
# n=175
# onset_ms (pico de cambio - inicio whisper de la palabra): media=13.1 mediana=0.0 min=-67 max=100
# height del pico (px), n=175: media=732.6 min=49 max=866 mediana=841
# width del pico (px), n=175: media=652.3 min=253 max=718 mediana=715
# duracion hasta asentar (ms desde el pico), n=87: media=116.1 min=67 max=300
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | BAJALOS ZUMBIDOS | 18.4 | 43.3 | 92 | 2 | sin_cara |  |  |  |  |  |
| 1 | usted tiene los | 54.1 | 65.9 | 98 | 1 | sin_cara |  |  |  |  |  |
| 3 | de la naturaleza | 54.1 | 71.5 | 96 | 1 | sin_cara |  |  |  |  |  |
| 4 | en estas 4 | 54.2 | 46.1 | 92 | 1 | sin_cara |  |  |  |  |  |
| 6 | se llaman ginkgo | 54.4 | 77.2 | 126 | 1 | sin_cara |  |  |  |  |  |
| 8 | yzinc | 54.6 | 27.8 | 116 | 1 | sin_cara |  |  |  |  |  |
| 9 | yesta dejando | 54.4 | 66.3 | 124 | 1 | sin_cara |  |  |  |  |  |
| 11 | coman los bichos | 54.1 | 77.4 | 98 | 1 | sin_cara |  |  |  |  |  |
| 12 | esa television encendi | 54.0 | 60.9 | 101 | 2 | sin_cara |  |  |  |  |  |
| 14 | esas conversaciones do | 53.2 | 68.5 | 114 | 2 | SOBRE_LA_CARA | -66 | 882 | -9 | 487 | 813 |
| 16 | asientes sin haber | 54.4 | 52.1 | 98 | 2 | bajo_el_cuello | 36 | 256 | 597 | 468 | 1009 |
| 17 | entendido nada | 54.2 | 70.0 | 92 | 1 | sobre_el_cuello | 0 | 213 | 617 | 580 | 912 |
| 19 | que aparece | 54.8 | 55.6 | 102 | 1 | sin_cara |  |  |  |  |  |
| 20 | justo cuando todo | 54.0 | 60.2 | 102 | 2 | sin_cara |  |  |  |  |  |
| 22 | silencio | 54.0 | 34.4 | 98 | 1 | sin_cara |  |  |  |  |  |
| 24 | edad | 54.0 | 24.6 | 114 | 1 | sin_cara |  |  |  |  |  |
| 25 | son los primeros | 54.4 | 76.3 | 112 | 1 | sin_cara |  |  |  |  |  |
| 27 | nervio auditivo | 54.1 | 67.6 | 100 | 1 | sin_cara |  |  |  |  |  |
| 28 | inflamandose por dentr | 54.5 | 60.4 | 107 | 2 | sin_cara |  |  |  |  |  |
| 30 | actuan sobre el | 54.0 | 68.9 | 102 | 1 | sin_cara |  |  |  |  |  |
| 32 | devolviendole el riego | 54.7 | 72.6 | 111 | 2 | sin_cara |  |  |  |  |  |
| 33 | riego | 57.3 | 25.9 | 126 | 1 | sin_cara |  |  |  |  |  |
| 35 | tu inflamaci6n baja | 54.6 | 64.8 | 108 | 2 | sin_cara |  |  |  |  |  |
| 36 | zumbido se calma | 54.2 | 51.5 | 98 | 2 | sin_cara |  |  |  |  |  |
| 38 | ese pitido siga | 54.4 | 56.2 | 123 | 1 | sin_cara |  |  |  |  |  |
| 40 | la concentraci6n | 54.0 | 74.4 | 102 | 1 | SOBRE_LA_CARA | -102 | 426 | 365 | 738 | 720 |
| 41 | conversaciones | 57.0 | 68.1 | 78 | 1 | SOBRE_LA_CARA | -42 | 399 | 368 | 700 | 714 |
| 43 | son medicina | 54.2 | 60.0 | 96 | 1 | bajo_el_cuello | 49 | 503 | 358 | 552 | 977 |
| 44 | Tinicaln | 85.2 | 13.1 | 75 | 1 | bajo_el_cuello | 656 | 503 | 358 | 552 | 977 |
| 46 | calmar | 57.0 | 31.9 | 93 | 1 | bajo_el_cuello | 87 | 504 | 354 | 545 | 960 |
| 48 | llevar un | 54.4 | 40.0 | 116 | 1 | sobre_el_cuello | 0 | 392 | 518 | 773 | 923 |
| 49 | tinnitus bajo | 51.7 | 57.6 | 136 | 1 | SOBRE_LA_CARA | -23 | 392 | 523 | 773 | 926 |
| 51 | este tinicalm de | 54.1 | 70.9 | 98 | 1 | sin_cara |  |  |  |  |  |
| 52 | Tinicalm | 32.7 | 45.6 | 124 | 1 | sin_cara |  |  |  |  |  |
| 54 | 12Piozas | 58.4 | 12.2 | 34 | 1 | sin_cara |  |  |  |  |  |
| 56 | Dolorde Oido | 65.0 | 11.1 | 33 | 2 | sin_cara |  |  |  |  |  |
| 57 | Efectivo ySeguro | 66.4 | 10.6 | 32 | 2 | sin_cara |  |  |  |  |  |
| 59 | son las4 | 54.2 | 41.1 | 106 | 1 | bajo_el_cuello | 14 | 445 | 395 | 505 | 946 |
| 60 | Tinicalm | 60.2 | 14.8 | 56 | 1 | bajo_el_cuello | 154 | 445 | 395 | 505 | 946 |
| 62 | plantas que miles | 54.1 | 53.8 | 102 | 2 | sobre_el_cuello | 0 | 447 | 392 | 509 | 950 |
| 64 | calmar su zumbido | 54.2 | 44.0 | 100 | 2 | bajo_el_cuello | 20 | 440 | 378 | 302 | 999 |
| 65 | gracias a su | 54.4 | 54.8 | 130 | 1 | sin_cara |  |  |  |  |  |
| 67 | tu cuerpo las | 54.4 | 59.8 | 115 | 1 | sin_cara |  |  |  |  |  |
| 68 | hasta 9 veces | 54.3 | 60.4 | 110 | 1 | sin_cara |  |  |  |  |  |
| 70 | hoy es tu | 54.5 | 43.0 | 142 | 1 | sin_cara |  |  |  |  |  |
| 72 | hay una promoci on | 53.0 | 77.4 | 176 | 1 | sin_cara |  |  |  |  |  |
| 73 | compra dos y Tinicalm | 59.3 | 62.8 | 160 | 2 | sin_cara |  |  |  |  |  |
| 75 | Illévate dos gratis Ti | 57.9 | 76.7 | 130 | 2 | sin_cara |  |  |  |  |  |
| 76 | si todavia Tinicalm | 59.4 | 45.0 | 181 | 1 | sin_cara |  |  |  |  |  |
| 78 | el enlace hacia Tinica | 56.4 | 65.5 | 180 | 1 | sin_cara |  |  |  |  |  |
| 80 | Tinicalm | 43.0 | 27.4 | 106 | 1 | sin_cara |  |  |  |  |  |
| 81 | byFloravance | 45.6 | 13.5 | 36 | 1 | sin_cara |  |  |  |  |  |
| 83 | Efectivo | 65.8 | 6.3 | 20 | 1 | sin_cara |  |  |  |  |  |
| 84 | Compra 2unidadesy llev | 82.2 | 51.7 | 86 | 4 | sin_cara |  |  |  |  |  |
| 86 | abajo | 54.5 | 25.9 | 110 | 1 | sin_cara |  |  |  |  |  |
| 88 | consigue el tuyo | 54.4 | 73.2 | 114 | 1 | sin_cara |  |  |  |  |  |
| 89 | Auditiva | 66.5 | 5.5 | 18 | 1 | sin_cara |  |  |  |  |  |
| 91 | antes de que | 54.4 | 58.0 | 106 | 1 | sin_cara |  |  |  |  |  |
| 92 | agoten otra | 54.6 | 53.7 | 104 | 1 | sin_cara |  |  |  |  |  |
| 94 | Eectno | 67.2 | 6.1 | 18 | 1 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «BAJALOS ZUMBIDOS» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('Arvo-BoldItalic', 0.635), ('GFSNeohellenicBoldItalic', 0.337), ('AtkinsonHyperlegible-BoldItalic', 0.007)]`
- familia_tal_cual: `[('MontserratSubrayada-Regular', 0.074), ('IBMPlexSans-SemiBoldItalic', 0.056), ('Ranga-Regular', 0.045)]`
- estilo_letra: `clara`
- color_letra: `#FEFDFC`
- trazo_rel_alto_letra: `0.086`
- contorno_oscuro_px: `8`
- contorno_color: `#2A2724`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#B3A588', 'desvio': 50.2}`
- mayusculas: `True`
- medida_casa: `no hay cuadro limpio cerca`

### #16 · «asientes sin haber» · t=15.4
![16](recortes/ev16_15.40.png)

- familia_tinta: `[('Scada-Italic', 0.687), ('KoHo-MediumItalic', 0.122), ('Cantarell-Italic', 0.112)]`
- familia_tal_cual: `[('ChivoMono-Italic[wght]', 0.252), ('Roboto-MediumItalic', 0.247), ('Chivo-Italic[wght]', 0.101)]`
- estilo_letra: `clara`
- color_letra: `#FFFBF4`
- trazo_rel_alto_letra: `0.058`
- contorno_oscuro_px: `8`
- contorno_color: `#1E1A25`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#7C7979', 'desvio': 48.4}`
- mayusculas: `False`
- interlinea_rel: `1.01`
- tamano_renglones: `[0.0479, 0.0531]`
- medida_casa: `no hay cuadro limpio cerca`

### #32 · «devolviendole el riego» · t=27.9
![32](recortes/ev32_27.90.png)

- familia_tinta: `[('IBMPlexMono-MediumItalic', 0.306), ('AnonymousPro-BoldItalic', 0.206), ('Cousine-Italic', 0.117)]`
- familia_tal_cual: `[('BaiJamjuree-SemiBoldItalic', 0.248), ('Roboto-MediumItalic', 0.055), ('Sansation-BoldItalic', 0.041)]`
- estilo_letra: `clara`
- color_letra: `#FFFFFF`
- trazo_rel_alto_letra: `0.053`
- contorno_oscuro_px: `8`
- contorno_color: `#0E0E10`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#2F7085', 'desvio': 63.5}`
- mayusculas: `False`
- interlinea_rel: `0.91`
- tamano_renglones: `[0.05, 0.0646]`
- medida_casa: `{'positivo': False, 'color': '#F6FF00', 'contraste': 9.05, 'oscurece_anillo_1a6px': [1.0, -1.3, -2.0, -1.3, -0.3, 1.7], 'sombra_corrida_px': [-25.5, 47.3], 'alto_tinta_px': 160, 'ancho_tinta_px': 443}`

### #49 · «tinnitus bajo» · t=41.4
![49](recortes/ev49_41.40.png)

- familia_tinta: `[('QuattrocentoSans-BoldItalic', 0.472), ('Kanit-Italic', 0.109), ('AnonymousPro-BoldItalic', 0.099)]`
- familia_tal_cual: `[('TitilliumWeb-SemiBoldItalic', 0.524), ('Ysabeau-Italic[wght]', 0.084), ('Cousine-BoldItalic', 0.056)]`
- estilo_letra: `clara`
- color_letra: `#FFFFFD`
- trazo_rel_alto_letra: `0.045`
- contorno_oscuro_px: `8`
- contorno_color: `#070503`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#5A392B', 'desvio': 56.7}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#715446', 'contraste': 1.02, 'oscurece_anillo_1a6px': [-26.0, 1.2, 4.7, 3.3, 2.3, 1.0], 'sombra_corrida_px': [-2.9, -35.2], 'alto_tinta_px': 71, 'ancho_tinta_px': 88}`

### #64 · «calmar su zumbido» · t=47.4
![64](recortes/ev64_47.40.png)

- familia_tinta: `[('Cantarell-Italic', 0.299), ('Scada-Italic', 0.259), ('Prompt-Italic', 0.147)]`
- familia_tal_cual: `[('BaiJamjuree-SemiBoldItalic', 0.1), ('LilyScriptOne-Regular', 0.077), ('K2D-SemiBoldItalic', 0.061)]`
- estilo_letra: `clara`
- color_letra: `#FFFAF2`
- trazo_rel_alto_letra: `0.061`
- contorno_oscuro_px: `8`
- contorno_color: `#120F18`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#A18785', 'desvio': 35.9}`
- mayusculas: `False`
- interlinea_rel: `1.0`
- tamano_renglones: `[0.0479, 0.0521]`
- medida_casa: `no hay cuadro limpio cerca`

### #78 · «el enlace hacia Tinicalm» · t=60.4
![78](recortes/ev78_60.40.png)

- familia_tinta: `[('RobotoMono-Italic[wght]', 0.23), ('IBMPlexMono-MediumItalic', 0.189), ('KarlaTamilUpright-Bold', 0.163)]`
- familia_tal_cual: `[('BaiJamjuree-SemiBoldItalic', 0.569), ('TitilliumWeb-SemiBoldItalic', 0.066), ('Roboto-MediumItalic', 0.058)]`
- estilo_letra: `clara`
- color_letra: `#FEFCFB`
- trazo_rel_alto_letra: `0.033`
- contorno_oscuro_px: `8`
- contorno_color: `#0F0D12`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#607647', 'desvio': 65.8}`
- mayusculas: `False`
- medida_casa: `no hay cuadro limpio cerca`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | BAJALOS ZUMBIDOS | 0.67 | 4.7 | 0.75 | True | — |  |
| 1 | usted tiene los | 1.0 | 1.37 | 0.65 | True | usted | #F4FF13 |
| 3 | de la naturaleza | 1.0 | 0.63 | 0.7 | False | la, naturaleza | #CF9842 |
| 4 | en estas 4 | 0.89 | 0.73 | 0.5 | True | estas, 4 | #CE914E |
| 6 | se llaman ginkgo | 1.0 | 1.79 | 0.7 | True | — |  |
| 8 | yzinc | 0.91 | 0.69 | 0.5 | True | — |  |
| 9 | yesta dejando | 0.96 | 0.76 | 0.6 | True | dejando | #F5FF1E |
| 11 | coman los bichos | 1.0 | 1.36 | 0.7 | True | los | #F5FF1D |
| 12 | esa television encendida | 1.0 | 1.43 | 1.1 | True | television, encendida | #F4FF1A |
| 14 | esas conversaciones donde | 1.0 | 1.19 | 1.15 | True | — |  |
| 16 | asientes sin haber | 1.0 | 1.06 | 0.8 | True | haber | #F2FF1E |
| 17 | entendido nada | 1.0 | 0.66 | 0.65 | True | — |  |
| 19 | que aparece | 1.0 | 0.86 | 0.5 | True | — |  |
| 20 | justo cuando todo | 1.0 | 1.16 | 0.75 | True | cuando, todo | #F6FF1A |
| 22 | silencio | 1.0 | 0.49 | 0.5 | False | — |  |
| 24 | edad | 1.0 | 0.19 | 0.5 | False | — |  |
| 25 | son los primeros | 1.0 | 0.79 | 0.7 | True | — |  |
| 27 | nervio auditivo | 1.0 | 0.71 | 0.7 | True | auditivo | #F8FF17 |
| 28 | inflamandose por dentro | 1.0 | 1.36 | 1.05 | True | — |  |
| 30 | actuan sobre el | 1.0 | 0.79 | 0.65 | True | sobre, el | #E8F13C |
| 32 | devolviendole el riego | 1.0 | 1.33 | 1.0 | True | — |  |
| 33 | riego | 1.0 | 0.36 | 0.5 | False | — |  |
| 35 | tu inflamaci6n baja | 0.95 | 1.89 | 0.8 | True | — |  |
| 36 | zumbido se calma | 1.0 | 1.33 | 0.7 | True | — |  |
| 38 | ese pitido siga | 1.0 | 0.96 | 0.65 | True | pitido, siga | #F5FF18 |
| 40 | la concentraci6n | 0.94 | 0.76 | 0.7 | True | concentraci6n | #F5FF1B |
| 41 | conversaciones | 1.0 | 1.56 | 0.7 | True | — |  |
| 43 | son medicina | 1.0 | 0.73 | 0.55 | True | — |  |
| 44 | Tinicaln |  | 1.88 | 0.5 | True | — |  |
| 46 | calmar | 1.0 | 1.03 | 0.5 | True | — |  |
| 48 | llevar un | 1.0 | 0.49 | 0.5 | False | llevar | #F8FF0F |
| 49 | tinnitus bajo | 0.96 | 1.69 | 0.6 | True | tinnitus | #F7FF0F |
| 51 | este tinicalm de | 0.81 | 1.16 | 0.7 | True | este, tinicalm | #F3FF16 |
| 52 | Tinicalm | 1.0 | 1.56 | 0.5 | True | — |  |
| 54 | 12Piozas |  | 1.56 | 0.5 | True | — |  |
| 56 | Dolorde Oido |  | 1.56 | 0.55 | True | — |  |
| 57 | Efectivo ySeguro |  | 1.56 | 0.75 | True | — |  |
| 59 | son las4 | 0.93 | 0.49 | 0.5 | False | son | #F3FF18 |
| 60 | Tinicalm | 1.0 | 1.26 | 0.5 | True | — |  |
| 62 | plantas que miles | 1.0 | 1.16 | 0.75 | True | miles | #DCEA39 |
| 64 | calmar su zumbido | 1.0 | 1.09 | 0.75 | True | — |  |
| 65 | gracias a su | 1.0 | 0.46 | 0.5 | False | — |  |
| 67 | tu cuerpo las | 1.0 | 1.39 | 0.55 | True | — |  |
| 68 | hasta 9 veces | 0.8 | 0.76 | 0.5 | True | — |  |
| 70 | hoy es tu | 1.0 | 0.46 | 0.5 | False | hoy, es | #F4FF15 |
| 72 | hay una promoci on | 0.97 | 0.89 | 0.75 | True | promoci, on | #F6FF1A |
| 73 | compra dos y Tinicalm | 0.73 | 0.76 | 0.9 | False | — |  |
| 75 | Illévate dos gratis Tinica | 0.82 | 1.03 | 1.25 | False | — |  |
| 76 | si todavia Tinicalm | 0.69 | 1.36 | 0.85 | True | todavia, Tinicalm | #0D91C3 |
| 78 | el enlace hacia Tinicalm | 0.77 | 0.76 | 1.05 | False | enlace, hacia, Tinicalm | #EDF72F |
| 80 | Tinicalm |  | 5.08 | 0.5 | True | — |  |
| 81 | byFloravance |  | 5.08 | 0.6 | True | — |  |
| 83 | Efectivo |  | 5.09 | 0.5 | True | — |  |
| 84 | Compra 2unidadesy llevate  |  | 4.79 | 3.45 | True | — |  |
| 86 | abajo | 1.0 | 0.63 | 0.5 | True | — |  |
| 88 | consigue el tuyo | 1.0 | 1.26 | 0.7 | True | — |  |
| 89 | Auditiva |  | 0.91 | 0.5 | True | — |  |
| 91 | antes de que | 1.0 | 0.33 | 0.5 | False | antes, de | #EEFE2B |
| 92 | agoten otra | 1.0 | 0.99 | 0.5 | True | — |  |
| 94 | Eectno |  | 0.09 | 0.5 | False | — |  |


## Límites

- se midió una muestra de 60 eventos de 96 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
