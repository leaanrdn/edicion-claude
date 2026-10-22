# Texto de la referencia · b24.mp4

- duración 51.1 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (59 con curva de entrada medible)
- datos reusados del caché: OCR propio (77 s, CPU); transcripción b24.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 1, 'fundido+entra_izq+escala': 1, 'fundido+baja+pop': 3, 'fundido+pop': 4, 'fundido': 5, 'fundido+baja+escala': 3, 'baja+pop': 2, 'corte': 4, 'fundido+sube+pop': 2, 'pop': 5, 'fundido_corto': 9, 'escala': 2, 'sube+pop': 2, 'fundido+entra_der+pop': 3, 'suma_palabras': 1, 'sube+escala': 4, 'baja+escala': 1, 'entra_der+escala': 1, 'fundido+escala': 1, 'fundido+sube+escala': 2, 'fundido+entra_der': 2, 'baja': 1, 'sube': 1}
- **easings**: {'in_out_cubic': 3, 'lineal': 9, 'in_cubic': 9, 'back_out': 15, 'out_quad': 9, 'n/a (corte)': 4, 'out_cubic': 6, 'in_quad': 2, 'n/a (≤3 cuadros)': 2}
- **duración de entrada (cuadros)**: mediana 18 · rango 0-26
- **entrada − inicio de la palabra (ms)**: mediana -97 · rango -1553…1240
- **relación con la cabeza**: {'bajo_el_cuello': 21, 'sobre_el_cuello': 6, 'sin_cara': 32, 'arriba_de_la_cabeza': 1}
- **y del centro del texto (%)**: mediana 74.0
- **familia (1.ª opción sobre la tinta)**: {'Frijole-Regular': 1, 'Blaka-Regular': 1, 'RubikGemstones-Regular': 2, 'AlegreyaSansSC-ExtraBold': 1, 'Phetsarath-Regular': 1}
- **lectura insuficiente**: 12
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': True, 'karaoke': None, 'y_centro': 0.741, 'h_letra': 0.025}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | DURANTEANOSMELEVANTE | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+sale_abajo+escala | 8 |
| 1 | LO QUE PENSABA ANTES LO QU | 0.607 | fundido+entra_izq+escala | 23 | in_out_cubic (0.195) | 0.32 | 0.784 | -15.0 | -16.0 |  | fundido+sale_arriba+pop | 21 |
| 2 | AHORA | 0.607 | fundido+baja+pop | 23 | lineal (0.285) | 0.21 | 0.741 | -44.0 | -2.0 |  | fundido+sale_abajo+pop | 9 |
| 3 | LO QUE PENSABA | 1.373 | fundido+pop | 15 | in_cubic (0.852) | 0.29 | 1.126 | -13.0 | -2.0 |  | fundido_corto | 16 |
| 4 | ANTES | 1.24 | fundido | 19 | back_out (0.127) | 0.24 | 1.044 | -3.0 | 2.0 |  | fundido+sale_izq+escala | 19 |
| 5 | ANTES LO QUE SE AHORA | 1.04 | fundido+baja+escala | 24 | out_quad (0.077) | 0.16 | 0.741 | -95.0 | -28.0 |  | pop | 22 |
| 7 | LOMISMO | 2.207 | baja+pop | 10 | lineal (0.294) | 0.84 | 1.39 | -24.0 | 19.0 | seco | fundido+sale_izq+pop | 23 |
| 8 | DEBOHABERCOMIDO ALGO | 2.74 | fundido+pop | 18 | back_out (0.436) | 0.22 | 0.812 | 1.0 | 2.0 | seco | corte | 0 |
| 9 | ANTES | 4.107 | corte | 1 | n/a (corte) (None) | 0.19 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 10 | AYERCOMI MUCHA SAL | 4.107 | fundido+sube+pop | 22 | lineal (0.402) | 0.54 | 1.39 | 16.0 | -4.0 | seco | escala | 16 |
| 11 | PORESO ESTOYHINCHADA | 5.54 | fundido+pop | 25 | out_cubic (0.259) | 0.65 | 0.647 | 0.0 | 0.0 | seco | pop | 10 |
| 13 | LIVIANO HOY | 7.873 | pop | 12 | out_quad (0.311) | 0.76 | 0.613 | -12.0 | 0.0 | seco | sale_arriba+pop | 15 |
| 14 | AHORA | 8.707 | fundido_corto | 9 | back_out (0.275) | 1.48 | 0.983 | 5.0 | 2.0 | seco | sale_abajo+pop | 16 |
| 15 | LA SAL NO TIENE | 9.107 | escala | 23 | lineal (0.266) | 0.75 | 0.684 | 0.0 | 0.0 | seco | fundido+sale_izq+pop | 22 |
| 16 | NECESARIAMENTEQUESERLA | 10.107 | pop | 21 | back_out (11.126) | 0.74 | 0.776 | -0.5 | 0.7 | seco | fundido+sale_der+escala | 22 |
| 17 | DURANTELAMENOPAUSIA | 11.607 | escala | 20 | out_quad (0.276) | 0.83 | 0.577 | 1.6 | -0.3 | seco | pop | 17 |
| 18 | ELCUERPO | 12.807 | sube+pop | 17 | in_quad (0.174) | 2.01 | 0.757 | 64.6 | 1.0 |  | fundido+pop | 18 |
| 20 | RESPUESTADEEMERGENCIA | 14.673 | fundido+entra_der+pop | 20 | out_quad (0.226) | 0.52 | 1.95 | -13.1 | 36.0 | seco | pop | 11 |
| 21 | PORESOAPARECELA | 16.073 | suma_palabras | 20 | back_out (0.247) | 0.98 | 0.984 | 1.0 | 3.0 | seco | pop | 18 |
| 22 | HINCHAZON AL DESPERTAR | 16.873 | sube+escala | 13 | back_out (0.188) | 0.9 | 0.138 | 68.4 | 28.0 | seco | fundido_corto | 9 |
| 23 | ANTES | 18.107 | fundido | 3 | out_quad (0.167) | 0.65 | 0.988 | 2.0 | 2.0 | seco | fundido | 4 |
| 24 | VOYATOMAR MENOS | 18.107 | baja+escala | 20 | in_out_cubic (0.219) | 1.26 | 0.49 | -58.0 | -18.7 | desenfoque | pop | 18 |
| 26 | AHORA | 20.873 | fundido | 4 | lineal (0.201) | 0.6 | 1.0 | 0.0 | 0.0 | seco | sale_arriba+pop | 7 |
| 27 | TAMPOCO ESSIMPLEMENTEEL | 20.973 | entra_der+escala | 1 | n/a (≤3 cuadros) (None) | 0.83 | 0.412 | 5.0 | 109.6 | seco | pop | 13 |
| 28 | LACAUSAPUEDEESTAR | 22.973 | fundido_corto | 7 | back_out (0.18) | 0.85 | 1.016 | 1.0 | -1.1 | seco | fundido+sale_izq+escala | 16 |
| 29 | RELACIONADA CON LO QUE | 24.107 | pop | 22 | back_out (0.454) | 0.84 | 0.8 | -1.0 | 2.0 | seco | pop | 10 |
| 30 | PASAADENTRO | 25.773 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | sale_arriba+escala | 15 |
| 31 | TRASELCORTISOL.SIGUE | 26.007 | fundido_corto | 11 | back_out (0.182) | 0.88 | 0.935 | 2.0 | -0.0 | seco | fundido+sale_izq+pop | 22 |
| 33 | DENOCHEPUEDEFAVORECER | 27.573 | fundido+sube+pop | 22 | in_quad (0.341) | 0.15 | 0.875 | 54.0 | -2.0 |  | sale_abajo+escala | 15 |
| 34 | LA RETENCION DE LIQUIDOS | 28.773 | fundido_corto | 12 | back_out (0.191) | 0.82 | 0.984 | 1.0 | 0.0 | seco | fundido+sale_abajo+pop | 24 |
| 35 | INDEPENDIENTEMENTEDELO QUE | 30.04 | fundido+escala | 25 | in_cubic (0.35) | 0.21 | 0.085 | 2.0 | -2.0 | seco | pop | 10 |
| 36 | CENES | 31.673 | fundido_corto | 3 | back_out (0.105) | 0.94 | 0.965 | 5.0 | 0.0 | seco | corte | 0 |
| 37 | ANTES | 32.107 | fundido+sube+escala | 6 | in_cubic (0.377) | 0.57 | 0.806 | 40.0 | 6.0 |  | fundido+sale_izq+pop | 14 |
| 39 | EDAD | 33.14 | corte | 0 | n/a (corte) (None) | 1.0 | 0.984 | 1.0 | 0.0 | zoom | pop | 12 |
| 40 | YHAYQUEACEPTARLO | 33.907 | fundido | 8 | out_quad (0.177) | 0.16 | 1.0 | 2.0 | 2.0 | seco | fundido+sale_der+pop | 22 |
| 41 | AHORA | 35.573 | fundido+sube+escala | 18 | out_quad (0.098) | 0.17 | 0.837 | 33.0 | 0.0 | seco | sale_abajo+escala | 5 |
| 42 | LOSCAMBIOSHORMONALES | 36.007 | fundido+entra_der+pop | 26 | lineal (0.321) | 0.19 | 1.077 | 2.0 | 38.0 |  | fundido+sale_der+escala | 12 |
| 43 | PUEDENINFLUIR EN LA | 37.54 | fundido+entra_der | 21 | out_cubic (0.296) | 0.55 | 1.043 | -6.0 | 20.0 |  | fundido+sale_der+pop | 21 |
| 44 | INFLAMACION Y LA RETENCION | 38.707 | pop | 18 | in_cubic (0.209) | 0.9 | 8.39 | -7.0 | 0.0 | seco | fundido+sale_der+pop | 15 |
| 46 | MELEVANTO DIFERENTE | 41.073 | sube+escala | 22 | in_cubic (0.689) | 0.73 | 0.107 | 18.2 | 0.0 | seco | fundido_corto | 10 |
| 47 | MENOPAUSA | 42.44 | fundido_corto | 8 | back_out (0.191) | 0.85 | 1.008 | 1.0 | 0.0 | seco | corte | 0 |
| 48 | LACARA | 42.107 | fundido+pop | 15 | lineal (0.24) | 0.48 | 1.0 | 0.0 | -10.0 |  | fundido+sale_arriba+escala | 22 |
| 49 | ALDESPERTARVOLVIOA | 42.607 | sube+escala | 11 | out_cubic (0.208) | 0.87 | 0.154 | 60.0 | 2.0 | seco | fundido+sale_arriba+pop | 19 |
| 50 | SENTIRSEMAS COMO LA | 43.707 | sube+escala | 12 | in_cubic (2.022) | 0.7 | 0.706 | 23.0 | -6.0 | zoom | fundido+sale_izq+pop | 18 |
| 52 | Capsulns de vitamines | 44.107 | corte | 0 | n/a (corte) (None) | 0.98 | 1.007 | -1.0 | 0.0 | seco | fundido_corto | 10 |
| 53 | Inen sllemes Oblsaivee Squ | 44.107 | baja | 18 | lineal (0.232) | 0.95 | 0.948 | -18.0 | 0.0 | seco | fundido_corto | 12 |
| 54 | neno | 44.107 | fundido_corto | 10 | back_out (0.207) | 0.97 | 0.977 | -11.0 | -0.6 | seco | fundido+sale_abajo+pop | 17 |
| 55 | DESIEMPRE | 44.707 | fundido+baja+pop | 19 | lineal (0.253) | 0.22 | 1.092 | -32.0 | -2.0 | seco | fundido+sale_abajo+pop | 21 |
| 56 | UNA CAPSULA POR DIA | 45.073 | fundido+entra_der+pop | 21 | back_out (0.206) | 0.59 | 0.902 | 20.0 | 84.0 | seco | pop | 14 |
| 57 | CAPSILAS MENOPAUSIA Regula | 46.74 | sube | 19 | in_cubic (0.51) | 1.13 | 0.956 | 17.0 | -2.0 | seco | fundido+sale_abajo | 24 |
| 59 | Reduce Mejora | 46.74 | fundido_corto | 19 | out_cubic (0.266) | 0.75 | 1.005 | 2.0 | 2.0 | seco | fundido+sale_abajo+pop | 19 |
| 60 | Antojosy Sofocos Energia y | 46.74 | fundido_corto | 19 | back_out (0.247) | 0.96 | 0.989 | 0.0 | 0.0 | seco | fundido | 19 |
| 61 | NATURALSINHORMONASSINTETIC | 46.74 | sube+pop | 19 | out_cubic (0.225) | 0.93 | 0.607 | 80.0 | 4.0 | seco | sale_arriba+pop | 9 |
| 62 | ADELGAZANTES | 47.34 | fundido+baja+pop | 16 | in_cubic (0.536) | 0.16 | 1.179 | -30.0 | -14.9 |  | fundido | 20 |
| 63 | Activa | 47.407 | fundido | 14 | out_quad (0.128) | 0.33 | 0.996 | 5.0 | -1.2 |  | fundido_corto | 23 |
| 65 | GARANTIA DE30 DiAS | 48.54 | pop | 23 | in_out_cubic (0.22) | 0.85 | 0.27 | -1.0 | 8.0 |  | pop | 16 |
| 66 | MENOPAUSIA | 49.073 | fundido+baja+escala | 2 | n/a (≤3 cuadros) (None) | 0.61 | 0.536 | -68.0 | 68.0 |  | fin del video |  |
| 67 | menc | 48.973 | fundido+baja+escala | 15 | out_quad (0.43) | 0.33 | 0.472 | -151.0 | -2.0 |  | fundido+sale_arriba+escala | 18 |
| 68 | pmoelr | 49.84 | fundido+entra_der | 15 | out_cubic (0.2) | 0.18 | 1.018 | 0.0 | 32.0 |  | fundido+escala | 17 |
| 69 | LINKACA | 50.073 | baja+pop | 24 | in_cubic (0.292) | 0.89 | 1.045 | -20.4 | 0.0 | seco | fin del video |  |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | DURANTEANOSMELEVANTE | 0.0 | 1.333 | 1.33 | Durante años | 0 | 653 |  |
| 1 | LO QUE PENSABA ANTES LO QU | 0.607 | 1.4 | 0.79 | — |  |  | 0.61 |
| 2 | AHORA | 0.607 | 1.5 | 0.89 | — |  |  | 0.0 |
| 3 | LO QUE PENSABA | 1.373 | 2.967 | 1.59 | — |  |  | 0.77 |
| 4 | ANTES | 1.24 | 2.333 | 1.09 | Durante | 1240 | 1893 | -0.13 |
| 5 | ANTES LO QUE SE AHORA | 1.04 | 2.967 | 1.93 | — |  |  | -0.2 |
| 7 | LOMISMO | 2.207 | 2.967 | 0.76 | lo mismo. | 47 | 287 | 1.17 |
| 8 | DEBOHABERCOMIDO ALGO | 2.74 | 3.767 | 1.03 | haber comido algo. | -200 | -133 | 0.53 |
| 9 | ANTES | 4.107 | 8.667 | 4.56 | — |  |  | 1.37 |
| 10 | AYERCOMI MUCHA SAL | 4.107 | 5.233 | 1.13 | Ayer comí mucha sal. | -173 | -127 | 0.0 |
| 11 | PORESO ESTOYHINCHADA | 5.54 | 6.567 | 1.03 | eso estoy hinchada. | -240 | -113 | 1.43 |
| 13 | LIVIANO HOY | 7.873 | 8.767 | 0.89 | liviano hoy. | -87 | 167 | 2.33 |
| 14 | AHORA | 8.707 | 13.233 | 4.53 | — |  |  | 0.83 |
| 15 | LA SAL NO TIENE | 9.107 | 10.433 | 1.33 | La sal no tiene | -13 | 393 | 0.4 |
| 16 | NECESARIAMENTEQUESERLA | 10.107 | 11.467 | 1.36 | necesariamente que | 67 | 567 | 1.0 |
| 17 | DURANTELAMENOPAUSIA | 11.607 | 12.767 | 1.16 | la menopausia, | -293 | 47 | 1.5 |
| 18 | ELCUERPO | 12.807 | 13.3 | 0.49 | el cuerpo | -153 | 20 | 1.2 |
| 20 | RESPUESTADEEMERGENCIA | 14.673 | 15.633 | 0.96 | de emergencia. | -347 | -167 | 1.87 |
| 21 | PORESOAPARECELA | 16.073 | 16.833 | 0.76 | eso aparece | -167 | 33 | 1.4 |
| 22 | HINCHAZON AL DESPERTAR | 16.873 | 18.067 | 1.19 | hinchazón al despertar. | -107 | -53 | 0.8 |
| 23 | ANTES | 18.107 | 20.967 | 2.86 | antes | -1553 | 947 | 1.23 |
| 24 | VOYATOMAR MENOS | 18.107 | 19.333 | 1.23 | a tomar menos | -433 | 13 | 0.0 |
| 26 | AHORA | 20.873 | 25.967 | 5.09 | — |  |  | 2.77 |
| 27 | TAMPOCO ESSIMPLEMENTEEL | 20.973 | 22.133 | 1.16 | Tampoco es simplemente | 33 | 113 | 0.1 |
| 28 | LACAUSAPUEDEESTAR | 22.973 | 24.267 | 1.29 | causa puede | -207 | 427 | 2.0 |
| 29 | RELACIONADA CON LO QUE | 24.107 | 25.1 | 0.99 | relacionada con lo que | 27 | -120 | 1.13 |
| 30 | PASAADENTRO | 25.773 | 25.733 | -0.04 | pasa adentro. | 553 | -407 | 1.67 |
| 31 | TRASELCORTISOL.SIGUE | 26.007 | 27.467 | 1.46 | cortisol siga | -493 | 227 | 0.23 |
| 33 | DENOCHEPUEDEFAVORECER | 27.573 | 28.733 | 1.16 | puede favorecer | -527 | -47 | 1.57 |
| 34 | LA RETENCION DE LIQUIDOS | 28.773 | 30.0 | 1.23 | la retención de líquidos | -7 | 200 | 1.2 |
| 35 | INDEPENDIENTEMENTEDELO QUE | 30.04 | 31.167 | 1.13 | independientemente de lo | 240 | 87 | 1.27 |
| 36 | CENES | 31.673 | 31.633 | -0.04 | cenes. | 433 | -207 | 1.63 |
| 37 | ANTES | 32.107 | 35.7 | 3.59 | cenes. | 867 | 3860 | 0.43 |
| 39 | EDAD | 33.14 | 33.1 | -0.04 | edad | 220 | -900 | 1.03 |
| 40 | YHAYQUEACEPTARLO | 33.907 | 35.433 | 1.53 | que aceptarlo. | -513 | 213 | 0.77 |
| 41 | AHORA | 35.573 | 40.767 | 5.19 | — |  |  | 1.67 |
| 42 | LOSCAMBIOSHORMONALES | 36.007 | 37.6 | 1.59 | cambios hormonales | -593 | 20 | 0.43 |
| 43 | PUEDENINFLUIR EN LA | 37.54 | 38.9 | 1.36 | pueden influir en la | -40 | 180 | 1.53 |
| 44 | INFLAMACION Y LA RETENCION | 38.707 | 40.267 | 1.56 | inflamación y la retención | -13 | 187 | 1.17 |
| 46 | MELEVANTO DIFERENTE | 41.073 | 42.4 | 1.33 | Me levanto diferente. | -67 | 240 | 2.37 |
| 47 | MENOPAUSA | 42.44 | 44.067 | 1.63 | — |  |  | 1.37 |
| 48 | LACARA | 42.107 | 42.967 | 0.86 | La cara | -293 | 267 | -0.33 |
| 49 | ALDESPERTARVOLVIOA | 42.607 | 43.833 | 1.23 | despertar volvió | -253 | 233 | 0.5 |
| 50 | SENTIRSEMAS COMO LA | 43.707 | 44.833 | 1.13 | sentirse más como la | -73 | 133 | 1.1 |
| 52 | Capsulns de vitamines | 44.107 | 46.7 | 2.59 | — |  |  | 0.4 |
| 53 | Inen sllemes Oblsaivee Squ | 44.107 | 46.7 | 2.59 | — |  |  | 0.0 |
| 54 | neno | 44.107 | 46.367 | 2.26 | — |  |  | 0.0 |
| 55 | DESIEMPRE | 44.707 | 45.433 | 0.73 | de siempre. | 7 | 233 | 0.6 |
| 56 | UNA CAPSULA POR DIA | 45.073 | 46.7 | 1.63 | Una cápsula por día. | -407 | 200 | 0.37 |
| 57 | CAPSILAS MENOPAUSIA Regula | 46.74 | 48.0 | 1.26 | — |  |  | 1.67 |
| 59 | Reduce Mejora | 46.74 | 47.333 | 0.59 | — |  |  | 0.0 |
| 60 | Antojosy Sofocos Energia y | 46.74 | 47.333 | 0.59 | — |  |  | 0.0 |
| 61 | NATURALSINHORMONASSINTETIC | 46.74 | 48.5 | 1.76 | hormonas sintéticas. | -720 | 0 | 0.0 |
| 62 | ADELGAZANTES | 47.34 | 47.867 | 0.53 | — |  |  | 0.6 |
| 63 | Activa | 47.407 | 48.0 | 0.59 | — |  |  | 0.07 |
| 65 | GARANTIA DE30 DiAS | 48.54 | 49.733 | 1.19 | Garantía de 30 días. | -220 | -167 | 1.13 |
| 66 | MENOPAUSIA | 49.073 | 50.75 | 1.68 | — |  |  | 0.53 |
| 67 | menc | 48.973 | 49.8 | 0.83 | — |  |  | -0.1 |
| 68 | pmoelr | 49.84 | 50.367 | 0.53 | — |  |  | 0.87 |
| 69 | LINKACA | 50.073 | 50.75 | 0.68 | Link acá | -47 | -10 | 0.23 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-359 y 461-487
# transiciones detectadas con señal clara: 76
# n=76
# onset_ms (pico de cambio - inicio whisper de la palabra): media=14.0 mediana=16.7 min=-67 max=100
# height del pico (px), n=76: media=24.4 min=12 max=25 mediana=25.0
# width del pico (px), n=76: media=278.3 min=57 max=358 mediana=323.5
# duracion hasta asentar (ms desde el pico), n=54: media=110.5 min=67 max=300
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | DURANTEANOSMELEVANTE | 74.0 | 58.8 | 50 | 1 | bajo_el_cuello | 557 | 262 | 538 | 254 | 1080 |
| 1 | LO QUE PENSABA ANTES L | 48.0 | 83.3 | 138 | 3 | sobre_el_cuello | 0 | 260 | 481 | 143 | 1089 |
| 2 | AHORA | 60.4 | 35.0 | 99 | 1 | bajo_el_cuello | 279 | 260 | 481 | 143 | 1089 |
| 3 | LO QUE PENSABA | 40.8 | 83.6 | 138 | 1 | sobre_el_cuello | 0 | 200 | 514 | 81 | 1072 |
| 4 | ANTES | 45.6 | 32.1 | 99 | 1 | sobre_el_cuello | 0 | 200 | 514 | 81 | 1072 |
| 5 | ANTES LO QUE SE AHORA | 57.3 | 50.8 | 108 | 2 | bajo_el_cuello | 145 | 200 | 514 | 81 | 1072 |
| 7 | LOMISMO | 74.2 | 21.4 | 48 | 1 | sin_cara |  |  |  |  |  |
| 8 | DEBOHABERCOMIDO ALGO | 74.1 | 56.8 | 45 | 1 | sin_cara |  |  |  |  |  |
| 9 | ANTES | 16.8 | 25.3 | 69 | 1 | sin_cara |  |  |  |  |  |
| 10 | AYERCOMI MUCHA SAL | 74.1 | 49.2 | 51 | 1 | sin_cara |  |  |  |  |  |
| 11 | PORESO ESTOYHINCHADA | 74.1 | 55.3 | 45 | 1 | bajo_el_cuello | 199 | 284 | 272 | 91 | 717 |
| 13 | LIVIANO HOY | 74.1 | 27.4 | 46 | 1 | sin_cara |  |  |  |  |  |
| 14 | AHORA | 16.8 | 26.7 | 75 | 1 | sin_cara |  |  |  |  |  |
| 15 | LA SAL NO TIENE | 74.1 | 33.9 | 48 | 1 | sin_cara |  |  |  |  |  |
| 16 | NECESARIAMENTEQUESERLA | 74.2 | 61.0 | 43 | 1 | bajo_el_cuello | 198 | 504 | 102 | 168 | 716 |
| 17 | DURANTELAMENOPAUSIA | 74.1 | 53.9 | 42 | 1 | bajo_el_cuello | 196 | 503 | 76 | 159 | 715 |
| 18 | ELCUERPO | 74.2 | 23.1 | 54 | 1 | bajo_el_cuello | 1071 | 418 | 400 | -30 | 1593 |
| 20 | RESPUESTADEEMERGENCIA | 74.2 | 57.4 | 42 | 1 | bajo_el_cuello | 193 | 510 | 89 | 225 | 709 |
| 21 | PORESOAPARECELA | 74.1 | 43.9 | 48 | 1 | sin_cara |  |  |  |  |  |
| 22 | HINCHAZON AL DESPERTAR | 74.0 | 56.4 | 51 | 1 | sin_cara |  |  |  |  |  |
| 23 | ANTES | 16.8 | 25.3 | 69 | 1 | sin_cara |  |  |  |  |  |
| 24 | VOYATOMAR MENOS | 74.1 | 45.8 | 46 | 1 | sin_cara |  |  |  |  |  |
| 26 | AHORA | 16.8 | 26.4 | 69 | 1 | sin_cara |  |  |  |  |  |
| 27 | TAMPOCO ESSIMPLEMENTEE | 74.1 | 61.4 | 42 | 1 | sin_cara |  |  |  |  |  |
| 28 | LACAUSAPUEDEESTAR | 74.1 | 48.9 | 45 | 1 | bajo_el_cuello | 383 | 407 | 282 | 206 | 902 |
| 29 | RELACIONADA CON LO QUE | 74.2 | 56.0 | 46 | 1 | bajo_el_cuello | 393 | 405 | 285 | 194 | 912 |
| 30 | PASAADENTRO | 74.1 | 32.8 | 51 | 1 | sin_cara |  |  |  |  |  |
| 31 | TRASELCORTISOL.SIGUE | 74.1 | 50.3 | 45 | 1 | sin_cara |  |  |  |  |  |
| 33 | DENOCHEPUEDEFAVORECER | 74.1 | 60.8 | 48 | 1 | bajo_el_cuello | 609 | 421 | 503 | 494 | 1130 |
| 34 | LA RETENCION DE LIQUID | 74.0 | 56.8 | 57 | 1 | bajo_el_cuello | 499 | 340 | 562 | 584 | 1027 |
| 35 | INDEPENDIENTEMENTEDELO | 74.2 | 67.9 | 48 | 1 | bajo_el_cuello | 678 | -4 | 999 | 575 | 1197 |
| 36 | CENES | 74.1 | 13.9 | 51 | 1 | sin_cara |  |  |  |  |  |
| 37 | ANTES | 16.8 | 25.6 | 69 | 1 | arriba_de_la_cabeza | 595 | 361 | 580 | 952 | 768 |
| 39 | EDAD | 74.1 | 12.5 | 57 | 1 | bajo_el_cuello | 257 | 365 | 586 | 949 | 782 |
| 40 | YHAYQUEACEPTARLO | 74.1 | 47.5 | 45 | 1 | bajo_el_cuello | 241 | 368 | 561 | 932 | 760 |
| 41 | AHORA | 16.8 | 26.2 | 69 | 1 | sin_cara |  |  |  |  |  |
| 42 | LOSCAMBIOSHORMONALES | 74.2 | 58.6 | 42 | 1 | sin_cara |  |  |  |  |  |
| 43 | PUEDENINFLUIR EN LA | 74.1 | 44.9 | 51 | 1 | sin_cara |  |  |  |  |  |
| 44 | INFLAMACION Y LA RETEN | 74.0 | 63.6 | 57 | 1 | sin_cara |  |  |  |  |  |
| 46 | MELEVANTO DIFERENTE | 74.2 | 48.6 | 43 | 1 | bajo_el_cuello | 163 | 428 | 333 | 835 | 680 |
| 47 | MENOPAUSA | 52.0 | 13.6 | 33 | 1 | sobre_el_cuello | 0 | 390 | 313 | 285 | 873 |
| 48 | LACARA | 74.1 | 19.2 | 57 | 1 | bajo_el_cuello | 348 | 390 | 313 | 285 | 873 |
| 49 | ALDESPERTARVOLVIOA | 74.1 | 50.3 | 57 | 1 | bajo_el_cuello | 357 | 410 | 317 | 289 | 882 |
| 50 | SENTIRSEMAS COMO LA | 74.1 | 50.1 | 53 | 1 | sin_cara |  |  |  |  |  |
| 52 | Capsulns de vitamines | 50.2 | 28.3 | 57 | 1 | sin_cara |  |  |  |  |  |
| 53 | Inen sllemes Oblsaivee | 61.6 | 25.5 | 49 | 5 | sin_cara |  |  |  |  |  |
| 54 | neno | 56.3 | 11.9 | 458 | 1 | sin_cara |  |  |  |  |  |
| 55 | DESIEMPRE | 74.1 | 24.4 | 45 | 1 | sin_cara |  |  |  |  |  |
| 56 | UNA CAPSULA POR DIA | 74.0 | 46.9 | 51 | 1 | sin_cara |  |  |  |  |  |
| 57 | CAPSILAS MENOPAUSIA Re | 29.4 | 58.6 | 109 | 7 | sin_cara |  |  |  |  |  |
| 59 | Reduce Mejora | 55.1 | 21.4 | 127 | 2 | sin_cara |  |  |  |  |  |
| 60 | Antojosy Sofocos Energ | 56.7 | 42.5 | 168 | 2 | sin_cara |  |  |  |  |  |
| 61 | NATURALSINHORMONASSINT | 74.1 | 77.6 | 46 | 1 | sin_cara |  |  |  |  |  |
| 62 | ADELGAZANTES | 8.4 | 40.3 | 213 | 1 | sin_cara |  |  |  |  |  |
| 63 | Activa | 27.8 | 15.5 | 114 | 1 | sin_cara |  |  |  |  |  |
| 65 | GARANTIA DE30 DiAS | 73.9 | 45.6 | 59 | 1 | bajo_el_cuello | 169 | 328 | 293 | 250 | 698 |
| 66 | MENOPAUSIA | 61.5 | 17.5 | 45 | 1 | sobre_el_cuello | 0 | 327 | 297 | 231 | 707 |
| 67 | menc | 70.1 | 6.1 | 297 | 1 | sobre_el_cuello | 0 | 327 | 297 | 231 | 707 |
| 68 | pmoelr | 63.3 | 12.5 | 30 | 1 | bajo_el_cuello | 2 | 334 | 290 | 216 | 722 |
| 69 | LINKACA | 73.9 | 21.1 | 60 | 1 | bajo_el_cuello | 163 | 333 | 293 | 298 | 694 |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «DURANTEANOSMELEVANTE» · t=0.9
![0](recortes/ev00_0.90.png)

- familia_tinta: `[('Frijole-Regular', 0.971), ('HanaleiFill-Regular', 0.009), ('RaviPrakash-Regular', 0.004)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.464), ('MontserratSubrayada-Bold', 0.318), ('ZillaSlabHighlight-Regular', 0.176)]`
- estilo_letra: `clara`
- color_letra: `#FAE8FF`
- trazo_rel_alto_letra: `0.144`
- contorno_oscuro_px: `7`
- contorno_color: `#AE92EA`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#A687EF', 'desvio': 6.1}`
- mayusculas: `True`
- medida_casa: `no hay cuadro limpio cerca`

### #13 · «LIVIANO HOY» · t=8.4
![13](recortes/ev13_8.40.png)

- familia_tinta: `[('Blaka-Regular', 0.35), ('RubikStorm-Regular', 0.097), ('BlakaInk-Regular', 0.089)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.6), ('ZillaSlabHighlight-Bold', 0.381), ('Redacted-Regular', 0.017)]`
- estilo_letra: `clara`
- color_letra: `#FDEDFF`
- trazo_rel_alto_letra: `0.149`
- contorno_oscuro_px: `6`
- contorno_color: `#9780CE`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#8F72D2', 'desvio': 5.6}`
- mayusculas: `True`

### #24 · «VOYATOMAR MENOS» · t=18.9
![24](recortes/ev24_18.90.png)

- familia_tinta: `[('RubikGemstones-Regular', 0.577), ('RubikBeastly-Regular', 0.143), ('RubikBubbles-Regular', 0.141)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.577), ('ZillaSlabHighlight-Regular', 0.416), ('Redacted-Regular', 0.006)]`
- estilo_letra: `clara`
- color_letra: `#FFE8FF`
- trazo_rel_alto_letra: `0.148`
- contorno_oscuro_px: `6`
- contorno_color: `#9676CC`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#8C66CC', 'desvio': 4.5}`
- mayusculas: `True`

### #35 · «INDEPENDIENTEMENTEDELO QUE» · t=30.9
![35](recortes/ev35_30.90.png)

- familia_tinta: `[('AlegreyaSansSC-ExtraBold', 0.692), ('AlegreyaSansSC-ExtraBoldItalic', 0.131), ('MontserratSubrayada-Bold', 0.031)]`
- familia_tal_cual: `[('MontserratSubrayada-Bold', 0.843), ('ZillaSlabHighlight-Bold', 0.114), ('ZillaSlabHighlight-Regular', 0.016)]`
- estilo_letra: `clara`
- color_letra: `#FFEEFF`
- trazo_rel_alto_letra: `0.148`
- contorno_oscuro_px: `8`
- contorno_color: `#A789D5`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#A47EDA', 'desvio': 9.6}`
- mayusculas: `True`
- medida_casa: `no hay cuadro limpio cerca`

### #49 · «ALDESPERTARVOLVIOA» · t=43.4
![49](recortes/ev49_43.40.png)

- familia_tinta: `[('RubikGemstones-Regular', 0.3), ('RubikStorm-Regular', 0.196), ('Flavors-Regular', 0.068)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.984), ('ZillaSlabHighlight-Regular', 0.016), ('Redacted-Regular', 0.0)]`
- estilo_letra: `clara`
- color_letra: `#F1EDFF`
- trazo_rel_alto_letra: `0.124`
- contorno_oscuro_px: `8`
- contorno_color: `#8C83D4`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#847ADC', 'desvio': 6.7}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#E0E3FF', 'contraste': 1.5, 'oscurece_anillo_1a6px': [-9.5, 1.7, 0.7, -0.3, 0.0, 0.3], 'sombra_corrida_px': None, 'alto_tinta_px': 17, 'ancho_tinta_px': 57}`

### #60 · «Antojosy Sofocos Energia yAnimo.» · t=47.4
![60](recortes/ev60_47.40.png)

- familia_tinta: `[('Phetsarath-Regular', 0.325), ('KarlaTamilUpright-Regular', 0.294), ('Redacted-Regular', 0.137)]`
- familia_tal_cual: `[('Redacted-Regular', 0.993), ('FlowBlock-Regular', 0.005), ('Content-Bold', 0.001)]`
- estilo_letra: `oscura`
- color_letra: `#593C51`
- trazo_rel_alto_letra: `0.105`
- contorno_oscuro_px: `0`
- contorno_color: `#604358`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#603D5A', 'desvio': 5.6}`
- mayusculas: `False`
- interlinea_rel: `0.07`
- tamano_renglones: `[0.089, 0.0468, 0.0875, 0.0485]`
- medida_casa: `no hay cuadro limpio cerca`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | DURANTEANOSMELEVANTE | 0.69 | 1.33 | 1.0 | True | — |  |
| 1 | LO QUE PENSABA ANTES LO QU |  | 0.79 | 1.2 | False | PENSABA, ANTES, LO | #A553B6 |
| 2 | AHORA |  | 0.89 | 0.5 | True | — |  |
| 3 | LO QUE PENSABA |  | 1.59 | 0.6 | True | — |  |
| 4 | ANTES | 0.67 | 1.09 | 0.5 | True | — |  |
| 5 | ANTES LO QUE SE AHORA |  | 1.93 | 0.85 | True | LO, QUE, SE, AHORA | #BD7762 |
| 7 | LOMISMO | 0.93 | 0.76 | 0.5 | True | — |  |
| 8 | DEBOHABERCOMIDO ALGO | 0.86 | 1.03 | 0.95 | True | — |  |
| 9 | ANTES |  | 4.56 | 0.5 | True | — |  |
| 10 | AYERCOMI MUCHA SAL | 0.97 | 1.13 | 0.8 | True | AYERCOMI, MUCHA | #9879EC |
| 11 | PORESO ESTOYHINCHADA | 0.89 | 1.03 | 0.95 | True | — |  |
| 13 | LIVIANO HOY | 1.0 | 0.89 | 0.5 | True | LIVIANO | #8D6BD4 |
| 14 | AHORA |  | 4.53 | 0.5 | True | — |  |
| 15 | LA SAL NO TIENE | 1.0 | 1.33 | 0.6 | True | — |  |
| 16 | NECESARIAMENTEQUESERLA | 0.85 | 1.36 | 1.1 | True | — |  |
| 17 | DURANTELAMENOPAUSIA | 0.75 | 1.16 | 0.95 | True | — |  |
| 18 | ELCUERPO | 0.94 | 0.49 | 0.5 | False | — |  |
| 20 | RESPUESTADEEMERGENCIA | 0.71 | 0.96 | 1.05 | False | — |  |
| 21 | PORESOAPARECELA | 0.77 | 0.76 | 0.75 | True | — |  |
| 22 | HINCHAZON AL DESPERTAR | 1.0 | 1.19 | 1.0 | True | — |  |
| 23 | ANTES | 1.0 | 2.86 | 0.5 | True | — |  |
| 24 | VOYATOMAR MENOS | 0.86 | 1.23 | 0.7 | True | — |  |
| 26 | AHORA |  | 5.09 | 0.5 | True | — |  |
| 27 | TAMPOCO ESSIMPLEMENTEEL | 0.93 | 1.16 | 1.1 | True | — |  |
| 28 | LACAUSAPUEDEESTAR | 0.71 | 1.29 | 0.85 | True | — |  |
| 29 | RELACIONADA CON LO QUE | 1.0 | 0.99 | 0.95 | True | — |  |
| 30 | PASAADENTRO | 0.96 | -0.04 | 0.55 | False | — |  |
| 31 | TRASELCORTISOL.SIGUE | 0.69 | 1.46 | 0.95 | True | — |  |
| 33 | DENOCHEPUEDEFAVORECER | 0.78 | 1.16 | 1.05 | True | — |  |
| 34 | LA RETENCION DE LIQUIDOS | 1.0 | 1.23 | 1.05 | True | — |  |
| 35 | INDEPENDIENTEMENTEDELO QUE | 0.88 | 1.13 | 1.25 | False | INDEPENDIENTEMENTEDELO | #9B6BD4 |
| 36 | CENES | 1.0 | -0.04 | 0.5 | False | — |  |
| 37 | ANTES | 0.6 | 3.59 | 0.5 | True | — |  |
| 39 | EDAD | 1.0 | -0.04 | 0.5 | False | — |  |
| 40 | YHAYQUEACEPTARLO | 0.83 | 1.53 | 0.8 | True | — |  |
| 41 | AHORA |  | 5.19 | 0.5 | True | — |  |
| 42 | LOSCAMBIOSHORMONALES | 0.89 | 1.59 | 1.0 | True | — |  |
| 43 | PUEDENINFLUIR EN LA | 0.97 | 1.36 | 0.85 | True | EN, LA | #8E6DD5 |
| 44 | INFLAMACION Y LA RETENCION | 1.0 | 1.56 | 1.15 | True | — |  |
| 46 | MELEVANTO DIFERENTE | 0.97 | 1.33 | 0.9 | True | — |  |
| 47 | MENOPAUSA |  | 1.63 | 0.5 | True | — |  |
| 48 | LACARA | 0.92 | 0.86 | 0.5 | True | — |  |
| 49 | ALDESPERTARVOLVIOA | 0.88 | 1.23 | 0.9 | True | — |  |
| 50 | SENTIRSEMAS COMO LA | 0.97 | 1.13 | 0.85 | True | — |  |
| 52 | Capsulns de vitamines |  | 2.59 | 0.95 | True | — |  |
| 53 | Inen sllemes Oblsaivee Squ |  | 2.59 | 4.2 | False | Control, deantoloe*, Aumento | #7759B4 |
| 54 | neno |  | 2.26 | 0.5 | True | — |  |
| 55 | DESIEMPRE | 0.95 | 0.73 | 0.5 | True | — |  |
| 56 | UNA CAPSULA POR DIA | 1.0 | 1.63 | 0.8 | True | — |  |
| 57 | CAPSILAS MENOPAUSIA Regula |  | 1.26 | 3.25 | False | — |  |
| 59 | Reduce Mejora |  | 0.59 | 0.6 | False | — |  |
| 60 | Antojosy Sofocos Energia y |  | 0.59 | 1.4 | False | — |  |
| 61 | NATURALSINHORMONASSINTETIC | 0.77 | 1.76 | 1.4 | True | — |  |
| 62 | ADELGAZANTES |  | 0.53 | 0.6 | False | — |  |
| 63 | Activa |  | 0.59 | 0.5 | True | — |  |
| 65 | GARANTIA DE30 DiAS | 0.97 | 1.19 | 0.7 | True | GARANTIA, DE30 | #8675E0 |
| 66 | MENOPAUSIA |  | 1.68 | 0.5 | True | — |  |
| 67 | menc |  | 0.83 | 0.5 | True | — |  |
| 68 | pmoelr |  | 0.53 | 0.5 | True | — |  |
| 69 | LINKACA | 0.93 | 0.68 | 0.5 | True | — |  |


## Límites

- se midió una muestra de 60 eventos de 71 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
