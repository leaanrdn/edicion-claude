# Texto de la referencia · h3.mp4

- duración 63.6 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (58 con curva de entrada medible)
- datos reusados del caché: OCR propio (82 s, CPU); transcripción h3.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 2, 'fundido+baja+escala': 4, 'fundido+entra_der+pop': 5, 'fundido+sube+escala': 5, 'fundido': 9, 'fundido_corto': 6, 'fundido+suma_palabras': 1, 'baja+pop': 2, 'fundido+pop': 3, 'pop': 2, 'fundido+entra_izq+pop': 2, 'sube+pop': 2, 'fundido+sube+pop': 1, 'fundido+entra_izq+suma_palabras': 2, 'corte': 2, 'escala': 1, 'fundido+baja+suma_palabras': 1, 'fundido+baja+pop': 5, 'entra_izq+escala': 1, 'sube+escala': 1, 'entra_der+suma_palabras': 1, 'fundido+entra_der+escala': 1, 'fundido+escala': 1}
- **easings**: {'lineal': 6, 'back_out': 6, 'in_quad': 6, 'out_cubic': 12, 'in_cubic': 13, 'in_out_cubic': 6, 'out_quad': 7, 'n/a (corte)': 2}
- **duración de entrada (cuadros)**: mediana 20 · rango 0-27
- **entrada − inicio de la palabra (ms)**: mediana -104 · rango -560…140
- **relación con la cabeza**: {'SOBRE_LA_CARA': 1, 'bajo_el_cuello': 47, 'sin_cara': 11, 'sobre_el_cuello': 1}
- **y del centro del texto (%)**: mediana 65.7
- **familia (1.ª opción sobre la tinta)**: {'IstokWeb-Bold': 1, 'Redacted-Regular': 1, 'AoboshiOne-Regular': 1, 'ZillaSlabHighlight-Bold': 1, 'Codystar-Light': 1, 'ZenTokyoZoo-Regular': 1}
- **lectura insuficiente**: 6
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': True, 'karaoke': None, 'y_centro': 0.657, 'h_letra': 0.0302}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | "Fonoaudiologa explica a l | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido_corto | 5 |
| 1 | ELTINNITUS | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+sale_abajo+pop | 13 |
| 3 | REVERTIR | 1.14 | fundido+baja+escala | 10 | lineal (0.087) | 0.56 | 0.851 | -20.5 | 12.0 |  | fundido+sale_izq+pop | 11 |
| 4 | SABIENDO | 2.107 | fundido+entra_der+pop | 23 | back_out (0.136) | 0.61 | 0.669 | 33.6 | 49.0 | seco | fundido | 21 |
| 6 | AHORA | 3.073 | fundido+sube+escala | 23 | back_out (0.166) | 0.46 | 0.551 | 39.1 | -8.8 |  | fundido | 22 |
| 8 | AADENTRO | 4.207 | fundido | 12 | in_quad (0.173) | 0.17 | 1.0 | 0.0 | 2.0 | zoom | fundido | 16 |
| 9 | DEL OIDO | 4.473 | fundido_corto | 20 | out_cubic (0.236) | 0.83 | 1.0 | 0.0 | 0.0 | seco | fundido | 18 |
| 11 | MICROSCOPICAS | 6.173 | fundido_corto | 13 | back_out (0.222) | 0.84 | 1.0 | 0.0 | 0.0 |  | fundido+sale_izq | 11 |
| 13 | QUE PROCESAN | 7.04 | fundido+suma_palabras | 22 | in_cubic (0.241) | 0.45 | 1.011 | -2.0 | -2.0 |  | fundido+sale_arriba+escala | 17 |
| 14 | EL SONIDO | 7.74 | fundido | 18 | in_cubic (0.343) | 0.3 | 1.007 | 3.0 | -2.0 |  | fundido | 20 |
| 16 | MENTRA | 8.34 | baja+pop | 5 | in_cubic (0.115) | 1.48 | 1.127 | -15.0 | 0.0 | fundido | sale_arriba+pop | 2 |
| 17 | LOS CINCUENTA | 8.573 | fundido | 10 | lineal (0.089) | 0.17 | 1.007 | -3.0 | 0.0 | seco | fundido+sale_arriba+pop | 24 |
| 19 | DELAS PACIENTES | 9.573 | fundido+sube+escala | 23 | out_cubic (0.238) | 0.42 | 0.88 | 15.0 | 14.0 |  | fundido+sale_arriba+pop | 14 |
| 21 | ESTAN DANADAS | 11.14 | fundido+baja+escala | 22 | in_quad (0.057) | 0.42 | 0.61 | -72.0 | -42.0 |  | fundido+pop | 21 |
| 22 | POR DECADAS | 11.54 | fundido+baja+escala | 20 | out_cubic (0.13) | 0.15 | 0.756 | -45.0 | 10.0 |  | fundido+sale_arriba+pop | 21 |
| 24 | MICROCIRCULACION | 12.54 | fundido+pop | 25 | back_out (0.495) | 0.26 | 0.85 | -9.1 | -2.0 |  | fundido+sale_abajo+escala | 9 |
| 26 | NO SIRVEN | 14.34 | pop | 12 | in_cubic (0.694) | 0.67 | 1.035 | -3.0 | -2.0 |  | fundido+escala | 20 |
| 27 | AMPLIFICAN | 15.373 | fundido+pop | 15 | in_out_cubic (0.215) | 0.37 | 1.196 | 11.3 | -4.0 |  | fundido+sale_arriba+pop | 21 |
| 29 | EXTERNO NO TOCAN | 16.007 | fundido+entra_izq+pop | 26 | out_cubic (0.173) | 0.25 | 0.725 | -47.0 | -142.0 |  | fundido+sale_der+pierde_palabras | 18 |
| 31 | DE FONDO | 17.64 | sube+pop | 21 | in_cubic (0.526) | 0.85 | 1.336 | 52.0 | -22.5 |  | fundido+escala | 18 |
| 32 | DE HECHO | 18.273 | fundido+sube+escala | 14 | out_cubic (0.239) | 0.3 | 0.553 | 73.0 | 8.0 |  | fundido | 19 |
| 34 | DANA MAS | 19.64 | fundido+sube+pop | 17 | in_out_cubic (0.417) | 0.55 | 0.486 | 37.0 | -23.0 | seco | fundido+sale_arriba+escala | 20 |
| 35 | ESAS CELULAS | 20.207 | fundido_corto | 7 | out_quad (0.228) | 0.66 | 0.988 | 2.0 | 6.0 | seco | fundido+sale_abajo+escala | 22 |
| 37 | PODiAN EMPEORAR | 21.64 | fundido+entra_der+pop | 22 | out_quad (0.221) | 0.27 | 1.069 | -17.0 | 18.0 |  | fundido+sale_abajo+escala | 23 |
| 39 | Si EN | 22.873 | fundido+entra_izq+suma_palabras | 12 | out_quad (0.163) | 0.41 | 1.009 | -1.0 | -72.0 |  | escala | 15 |
| 40 | ALGUNOS CASOS Si | 23.273 | pop | 16 | out_cubic (0.208) | 0.75 | 1.014 | -2.0 | 2.0 |  | fundido | 14 |
| 42 | GINKGO | 24.34 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | fundido+pop | 16 |
| 44 | BILOBA | 25.14 | escala | 22 | in_cubic (0.382) | 0.71 | 0.845 | 0.0 | 8.0 | zoom | corte | 0 |
| 45 | SUBLINGUAL QUE | 25.54 | fundido+entra_der+pop | 24 | in_cubic (0.227) | 0.34 | 1.17 | 5.4 | 64.0 |  | pierde_palabras | 13 |
| 47 | GINKGO | 26.707 | fundido+baja+suma_palabras | 18 | lineal (0.088) | 0.17 | 0.911 | -15.9 | -2.0 |  | corte | 0 |
| 49 | DEL MUNDO PARA | 27.607 | fundido+baja+pop | 23 | in_cubic (0.483) | 0.15 | 4.341 | -45.5 | 28.0 |  | sale_abajo+pop | 16 |
| 50 | MICROCIRCULACION | 28.173 | fundido+baja+pop | 21 | in_quad (0.449) | 0.21 | 1.681 | -37.9 | -29.9 |  | fundido | 17 |
| 52 | AL OidO INTerNO | 29.273 | entra_izq+escala | 18 | out_quad (0.269) | 0.79 | 0.825 | -28.0 | -34.0 |  | fundido | 20 |
| 53 | ·DE CINCUENTA | 30.073 | baja+pop | 24 | lineal (0.196) | 0.68 | 1.02 | -15.0 | 4.0 | fundido | sale_abajo+pop | 14 |
| 55 | ESTUDIOS | 31.173 | fundido+baja+pop | 16 | in_out_cubic (0.119) | 0.2 | 1.286 | -35.0 | -2.0 |  | fundido+sale_abajo+pop | 14 |
| 57 | LAS CELULAS | 32.573 | sube+escala | 24 | back_out (0.201) | 0.69 | 0.711 | 41.0 | 14.0 | seco | fundido+sale_izq+pierde_palabras | 16 |
| 58 | VUELVENA | 33.44 | entra_der+suma_palabras | 11 | in_cubic (0.324) | 0.65 | 1.0 | 0.0 | 66.0 | zoom | fundido+sale_arriba+pop | 18 |
| 60 | REGENERAR | 35.273 | sube+pop | 17 | out_quad (0.126) | 0.94 | 1.128 | 17.6 | 0.0 | seco | fundido+sale_abajo+escala | 20 |
| 62 | A LASEMANA | 37.54 | fundido+sube+escala | 24 | in_quad (0.392) | 0.15 | 0.545 | 59.5 | -20.0 |  | fundido+sale_der+escala | 22 |
| 63 | UNO YA NOTAS | 38.607 | fundido+entra_der+pop | 22 | out_quad (0.206) | 0.53 | 1.1 | -15.0 | 22.0 |  | fundido+sale_abajo+pop | 20 |
| 65 | A LASEMANA | 39.54 | fundido+entra_der+escala | 23 | in_cubic (0.258) | 0.15 | 0.938 | 9.0 | 48.0 |  | fundido+sale_arriba+pop | 23 |
| 66 | CONVERSACIONES | 40.673 | fundido+entra_izq+pop | 21 | in_out_cubic (0.411) | 0.16 | 0.927 | 11.0 | -28.0 |  | fundido+sale_izq+pop | 20 |
| 68 | MEJOR | 42.24 | fundido+sube+escala | 19 | in_cubic (0.315) | 0.45 | 0.533 | 77.0 | -2.0 | seco | fundido+sale_abajo+pop | 19 |
| 70 | ESCUCHAS | 43.973 | corte | 1 | n/a (corte) (None) | 0.29 | 1.0 | 0.0 | 0.0 | seco | fundido | 13 |
| 71 | COSAS QUE HACiA | 44.007 | fundido_corto | 12 | out_cubic (0.237) | 0.8 | 1.0 | 0.0 | 0.0 | seco | pop | 12 |
| 73 | CARO | 46.14 | fundido_corto | 21 | out_cubic (0.267) | 0.77 | 1.006 | 1.0 | 0.0 | seco | pop | 17 |
| 75 | SELLAMA | 47.74 | fundido+entra_izq+suma_palabras | 14 | back_out (0.249) | 0.51 | 0.969 | -3.0 | -23.0 |  | fundido+pop | 13 |
| 76 | MENTRA LABS | 47.973 | fundido | 27 | in_quad (0.163) | 0.23 | 1.0 | 0.0 | 0.0 |  | fundido+sale_der+pop | 14 |
| 78 | ESSUBLINGUAL | 49.107 | fundido | 23 | out_cubic (0.059) | 0.24 | 1.007 | -0.0 | -1.3 | seco | fundido+escala | 15 |
| 80 | DELALENGUA | 50.64 | fundido | 17 | lineal (0.13) | 0.32 | 1.002 | -2.3 | 6.0 |  | fundido | 14 |
| 81 | AL TORRENTE | 51.64 | fundido+escala | 20 | in_out_cubic (0.175) | 0.18 | 0.909 | -0.1 | 2.0 |  | fundido+pierde_palabras | 21 |
| 83 | MINUTOS | 52.773 | fundido+baja+pop | 18 | in_quad (0.157) | 0.4 | 1.718 | -46.0 | -8.0 | seco | fundido+sale_abajo+pop | 23 |
| 84 | QUIEN TENGA MAS | 53.273 | fundido+entra_der+pop | 18 | in_cubic (0.213) | 0.6 | 4.974 | -3.8 | 92.0 |  | fundido+pierde_palabras | 20 |
| 86 | COMPETITIVO | 54.173 | fundido+pop | 21 | out_quad (0.323) | 0.57 | 0.216 | 13.0 | -8.0 |  | fundido+sale_arriba+pop | 19 |
| 88 | RECOMENDAS | 56.04 | fundido | 8 | lineal (0.098) | 0.2 | 1.012 | 2.0 | -2.0 | seco | fundido+sale_izq+pop | 23 |
| 89 | MEHIRE | 56.673 | fundido | 17 | in_out_cubic (0.147) | 0.16 | 1.026 | -1.0 | -1.0 |  | fundido+pop | 22 |
| 91 | MIS PACIENTES | 57.54 | fundido+baja+escala | 21 | in_cubic (0.891) | 0.17 | 0.661 | -15.5 | 0.0 |  | fundido+sale_abajo+pop | 11 |
| 93 | TENES EL LINK | 59.273 | fundido | 15 | out_cubic (0.197) | 0.5 | 1.019 | 3.0 | -13.5 | seco | fundido+sale_arriba+escala | 22 |
| 94 | ABAJO DELVIDEO | 60.14 | fundido_corto | 21 | out_cubic (0.19) | 0.68 | 1.011 | -1.6 | 14.0 |  | fundido_corto | 13 |
| 96 | "Y TRES CUOTAS | 62.073 | fundido+baja+pop | 24 | out_cubic (0.367) | 0.51 | 0.485 | -73.0 | 4.0 |  | sale_arriba+escala | 15 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | "Fonoaudiologa explica a l | 0.0 | 4.433 | 4.43 | — |  |  |  |
| 1 | ELTINNITUS | 0.0 | 0.667 | 0.67 | ¿El tinnitus | 0 | -73 | 0.0 |
| 3 | REVERTIR | 1.14 | 2.233 | 1.09 | revertir? | -300 | 33 | 1.14 |
| 4 | SABIENDO | 2.107 | 2.933 | 0.83 | Sabiendo | -213 | 233 | 0.97 |
| 6 | AHORA | 3.073 | 4.0 | 0.93 | ahora | -227 | 380 | 0.97 |
| 8 | AADENTRO | 4.207 | 4.967 | 0.76 | Adentro | -433 | -53 | 1.13 |
| 9 | DEL OIDO | 4.473 | 5.933 | 1.46 | del oído | -547 | 413 | 0.27 |
| 11 | MICROSCOPICAS | 6.173 | 7.133 | 0.96 | microscópicas | -7 | 133 | 1.7 |
| 13 | QUE PROCESAN | 7.04 | 7.767 | 0.73 | que procesan | 40 | 47 | 0.87 |
| 14 | EL SONIDO | 7.74 | 8.367 | 0.63 | el sonido. | 20 | 67 | 0.7 |
| 16 | MENTRA | 8.34 | 24.3 | 15.96 | — |  |  | 0.6 |
| 17 | LOS CINCUENTA | 8.573 | 9.5 | 0.93 | — |  |  | 0.23 |
| 19 | DELAS PACIENTES | 9.573 | 10.8 | 1.23 | de las pacientes | -327 | 220 | 1.0 |
| 21 | ESTAN DANADAS | 11.14 | 11.9 | 0.76 | están dañadas | 60 | 100 | 1.57 |
| 22 | POR DECADAS | 11.54 | 12.4 | 0.86 | por décadas | -260 | -20 | 0.4 |
| 24 | MICROCIRCULACION | 12.54 | 13.9 | 1.36 | microcirculación. | -220 | 340 | 1.0 |
| 26 | NO SIRVEN | 14.34 | 14.867 | 0.53 | no sirven? | 20 | 187 | 1.8 |
| 27 | AMPLIFICAN | 15.373 | 15.9 | 0.53 | amplifican | 13 | 0 | 1.03 |
| 29 | EXTERNO NO TOCAN | 16.007 | 17.3 | 1.29 | externo, no tocan | -313 | 160 | 0.63 |
| 31 | DE FONDO | 17.64 | 18.367 | 0.73 | de fondo. | 40 | 247 | 1.63 |
| 32 | DE HECHO | 18.273 | 18.867 | 0.59 | De hecho | -107 | 227 | 0.63 |
| 34 | DANA MAS | 19.64 | 20.4 | 0.76 | daña más | 60 | 240 | 1.37 |
| 35 | ESAS CELULAS | 20.207 | 20.933 | 0.73 | esas células. | 47 | 53 | 0.57 |
| 37 | PODiAN EMPEORAR | 21.64 | 22.467 | 0.83 | podían empeorar | -100 | 127 | 1.43 |
| 39 | Si EN | 22.873 | 23.233 | 0.36 | Sí, en | 53 | -147 | 1.23 |
| 40 | ALGUNOS CASOS Si | 23.273 | 24.367 | 1.09 | algunos casos sí, | -107 | 167 | 0.4 |
| 42 | GINKGO | 24.34 | 27.833 | 3.49 | ginkgo | -540 | 2633 | 1.07 |
| 44 | BILOBA | 25.14 | 25.5 | 0.36 | biloba | -60 | 0 | 0.8 |
| 45 | SUBLINGUAL QUE | 25.54 | 26.2 | 0.66 | sublingual que | 40 | -40 | 0.4 |
| 47 | GINKGO | 26.707 | 30.033 | 3.33 | — |  |  | 1.17 |
| 49 | DEL MUNDO PARA | 27.607 | 28.267 | 0.66 | del mundo para | 27 | -93 | 0.9 |
| 50 | MICROCIRCULACION | 28.173 | 29.4 | 1.23 | microcirculación | -187 | 180 | 0.57 |
| 52 | AL OidO INTerNO | 29.273 | 30.433 | 1.16 | al oído interno. | 53 | 233 | 1.1 |
| 53 | ·DE CINCUENTA | 30.073 | 31.167 | 1.09 | — |  |  | 0.8 |
| 55 | ESTUDIOS | 31.173 | 31.667 | 0.49 | estudios | -67 | -13 | 1.1 |
| 57 | LAS CELULAS | 32.573 | 33.4 | 0.83 | las células | -127 | 100 | 1.4 |
| 58 | VUELVENA | 33.44 | 34.367 | 0.93 | vuelven a | 140 | 247 | 0.87 |
| 60 | REGENERAR | 35.273 | 36.367 | 1.09 | regenerar | -227 | 247 | 1.83 |
| 62 | A LASEMANA | 37.54 | 38.933 | 1.39 | a la semana | -420 | 413 | 2.27 |
| 63 | UNO YA NOTAS | 38.607 | 39.367 | 0.76 | 1 ya notas | 87 | 7 | 1.07 |
| 65 | A LASEMANA | 39.54 | 40.967 | 1.43 | a la semana | -560 | 327 | 0.93 |
| 66 | CONVERSACIONES | 40.673 | 41.867 | 1.19 | conversaciones | -467 | 187 | 1.13 |
| 68 | MEJOR | 42.24 | 42.833 | 0.59 | mejor | 20 | 213 | 1.57 |
| 70 | ESCUCHAS | 43.973 | 44.367 | 0.39 | escuchas | 73 | -33 | 1.73 |
| 71 | COSAS QUE HACiA | 44.007 | 45.1 | 1.09 | cosas que hacía | -393 | 0 | 0.03 |
| 73 | CARO | 46.14 | 46.8 | 0.66 | caro? | -280 | 120 | 2.13 |
| 75 | SELLAMA | 47.74 | 48.133 | 0.39 | se llama | 0 | -7 | 1.6 |
| 76 | MENTRA LABS | 47.973 | 49.3 | 1.33 | MENTRA Labs, | -167 | 360 | 0.23 |
| 78 | ESSUBLINGUAL | 49.107 | 50.3 | 1.19 | es sublingual. | -133 | 340 | 1.13 |
| 80 | DELALENGUA | 50.64 | 51.9 | 1.26 | la lengua, | -440 | 360 | 1.53 |
| 81 | AL TORRENTE | 51.64 | 52.4 | 0.76 | al torrente | -160 | 160 | 1.0 |
| 83 | MINUTOS | 52.773 | 53.467 | 0.69 | minutos. | 73 | 287 | 1.13 |
| 84 | QUIEN TENGA MAS | 53.273 | 53.9 | 0.63 | Quien tenga más | -27 | 40 | 0.5 |
| 86 | COMPETITIVO | 54.173 | 55.333 | 1.16 | compitido | -307 | 333 | 0.9 |
| 88 | RECOMENDAS | 56.04 | 56.967 | 0.93 | recomendás? | -320 | 27 | 1.87 |
| 89 | MEHIRE | 56.673 | 57.5 | 0.83 | — |  |  | 0.63 |
| 91 | MIS PACIENTES | 57.54 | 58.633 | 1.09 | mis pacientes | -340 | 153 | 0.87 |
| 93 | TENES EL LINK | 59.273 | 60.467 | 1.19 | Tenés el link | -87 | 367 | 1.73 |
| 94 | ABAJO DELVIDEO | 60.14 | 61.233 | 1.09 | abajo del video. | 40 | 173 | 0.87 |
| 96 | "Y TRES CUOTAS | 62.073 | 62.7 | 0.63 | y tres cuotas | 13 | -20 | 1.93 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 1-714 y 814-865
# transiciones detectadas con señal clara: 195
# n=195
# onset_ms (pico de cambio - inicio whisper de la palabra): media=6.7 mediana=0.0 min=-67 max=100
# height del pico (px), n=195: media=48.7 min=31 max=50 mediana=50
# width del pico (px), n=195: media=528.8 min=180 max=712 mediana=555
# duracion hasta asentar (ms desde el pico), n=128: media=118.0 min=67 max=300
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | "Fonoaudiologa explica | 20.5 | 61.3 | 59 | 2 | SOBRE_LA_CARA | -58 | 407 | 352 | 394 | 933 |
| 1 | ELTINNITUS | 65.7 | 36.1 | 54 | 1 | bajo_el_cuello | 217 | 411 | 336 | 409 | 903 |
| 3 | REVERTIR | 65.8 | 29.3 | 54 | 1 | bajo_el_cuello | 231 | 426 | 322 | 398 | 915 |
| 4 | SABIENDO | 65.6 | 31.5 | 58 | 1 | bajo_el_cuello | 253 | 450 | 302 | 360 | 943 |
| 6 | AHORA | 65.7 | 22.6 | 58 | 1 | bajo_el_cuello | 236 | 452 | 296 | 348 | 924 |
| 8 | AADENTRO | 65.8 | 35.5 | 54 | 1 | sin_cara |  |  |  |  |  |
| 9 | DEL OIDO | 65.6 | 29.0 | 66 | 1 | sin_cara |  |  |  |  |  |
| 11 | MICROSCOPICAS | 65.6 | 49.4 | 56 | 1 | sin_cara |  |  |  |  |  |
| 13 | QUE PROCESAN | 65.6 | 48.0 | 74 | 1 | sin_cara |  |  |  |  |  |
| 14 | EL SONIDO | 65.7 | 32.0 | 54 | 1 | bajo_el_cuello | 425 | 429 | 370 | 274 | 1111 |
| 16 | MENTRA | 83.3 | 9.6 | 40 | 1 | bajo_el_cuello | 739 | 413 | 370 | 251 | 1079 |
| 17 | LOS CINCUENTA | 65.6 | 47.6 | 52 | 1 | bajo_el_cuello | 374 | 426 | 356 | 246 | 1060 |
| 19 | DELAS PACIENTES | 65.6 | 56.3 | 55 | 1 | bajo_el_cuello | 382 | 444 | 333 | 245 | 1069 |
| 21 | ESTAN DANADAS | 65.5 | 52.2 | 66 | 1 | bajo_el_cuello | 403 | 451 | 337 | 222 | 1099 |
| 22 | POR DECADAS | 65.5 | 44.3 | 66 | 1 | bajo_el_cuello | 355 | 464 | 323 | 223 | 1051 |
| 24 | MICROCIRCULACION | 65.5 | 60.1 | 67 | 1 | bajo_el_cuello | 361 | 448 | 343 | 257 | 1056 |
| 26 | NO SIRVEN | 65.7 | 33.7 | 58 | 1 | bajo_el_cuello | 380 | 425 | 361 | 242 | 1068 |
| 27 | AMPLIFICAN | 65.6 | 36.3 | 52 | 1 | bajo_el_cuello | 390 | 415 | 364 | 231 | 1076 |
| 29 | EXTERNO NO TOCAN | 65.6 | 62.2 | 56 | 1 | bajo_el_cuello | 421 | 427 | 366 | 237 | 1109 |
| 31 | DE FONDO | 65.7 | 31.5 | 54 | 1 | bajo_el_cuello | 384 | 427 | 359 | 251 | 1070 |
| 32 | DE HECHO | 65.6 | 31.3 | 60 | 1 | bajo_el_cuello | 378 | 425 | 362 | 246 | 1068 |
| 34 | DANA MAS | 65.4 | 33.1 | 68 | 1 | bajo_el_cuello | 381 | 435 | 353 | 252 | 1079 |
| 35 | ESAS CELULAS | 65.5 | 44.8 | 64 | 1 | bajo_el_cuello | 379 | 442 | 353 | 261 | 1073 |
| 37 | PODiAN EMPEORAR | 65.6 | 59.3 | 70 | 1 | bajo_el_cuello | 369 | 440 | 349 | 258 | 1065 |
| 39 | Si EN | 77.8 | 18.0 | 84 | 1 | bajo_el_cuello | 613 | 423 | 368 | 247 | 1081 |
| 40 | ALGUNOS CASOS Si | 78.0 | 58.8 | 61 | 1 | bajo_el_cuello | 629 | 403 | 380 | 258 | 1082 |
| 42 | GINKGO | 85.8 | 48.5 | 98 | 1 | sin_cara |  |  |  |  |  |
| 44 | BILOBA | 78.1 | 23.2 | 70 | 1 | sin_cara |  |  |  |  |  |
| 45 | SUBLINGUAL QUE | 78.2 | 53.1 | 68 | 1 | sin_cara |  |  |  |  |  |
| 47 | GINKGO | 86.7 | 49.1 | 167 | 1 | sin_cara |  |  |  |  |  |
| 49 | DEL MUNDO PARA | 78.1 | 54.6 | 60 | 1 | sin_cara |  |  |  |  |  |
| 50 | MICROCIRCULACION | 77.9 | 60.0 | 65 | 1 | sin_cara |  |  |  |  |  |
| 52 | AL OidO INTerNO | 77.8 | 53.9 | 74 | 1 | sin_cara |  |  |  |  |  |
| 53 | ·DE CINCUENTA | 78.0 | 47.7 | 60 | 1 | bajo_el_cuello | 608 | 418 | 353 | 246 | 1061 |
| 55 | ESTUDIOS | 78.1 | 30.0 | 58 | 1 | bajo_el_cuello | 605 | 438 | 343 | 249 | 1055 |
| 57 | LAS CELULAS | 77.9 | 40.7 | 68 | 1 | bajo_el_cuello | 614 | 448 | 336 | 221 | 1072 |
| 58 | VUELVENA | 78.0 | 34.4 | 57 | 1 | bajo_el_cuello | 637 | 441 | 340 | 227 | 1087 |
| 60 | REGENERAR | 78.0 | 37.3 | 52 | 1 | bajo_el_cuello | 623 | 442 | 347 | 247 | 1071 |
| 62 | A LASEMANA | 65.6 | 41.3 | 54 | 1 | bajo_el_cuello | 382 | 429 | 362 | 247 | 1069 |
| 63 | UNO YA NOTAS | 65.6 | 45.9 | 58 | 1 | bajo_el_cuello | 382 | 436 | 342 | 231 | 1072 |
| 65 | A LASEMANA | 65.6 | 41.3 | 55 | 1 | bajo_el_cuello | 405 | 435 | 351 | 219 | 1092 |
| 66 | CONVERSACIONES | 65.7 | 55.1 | 50 | 1 | bajo_el_cuello | 399 | 424 | 352 | 218 | 1083 |
| 68 | MEJOR | 65.7 | 20.7 | 56 | 1 | bajo_el_cuello | 411 | 434 | 330 | 204 | 1097 |
| 70 | ESCUCHAS | 65.4 | 32.8 | 72 | 1 | bajo_el_cuello | 362 | 241 | 532 | 275 | 1062 |
| 71 | COSAS QUE HACiA | 65.6 | 55.8 | 77 | 1 | bajo_el_cuello | 363 | 243 | 537 | 273 | 1061 |
| 73 | CARO | 65.6 | 17.8 | 60 | 1 | bajo_el_cuello | 409 | 386 | 425 | 316 | 1099 |
| 75 | SELLAMA | 65.6 | 29.8 | 60 | 1 | bajo_el_cuello | 452 | 475 | 332 | 295 | 1142 |
| 76 | MENTRA LABS | 65.7 | 42.8 | 56 | 1 | bajo_el_cuello | 228 | 416 | 328 | 308 | 915 |
| 78 | ESSUBLINGUAL | 65.6 | 46.8 | 55 | 1 | bajo_el_cuello | 256 | 433 | 319 | 299 | 944 |
| 80 | DELALENGUA | 65.7 | 43.6 | 54 | 1 | bajo_el_cuello | 246 | 441 | 302 | 303 | 932 |
| 81 | AL TORRENTE | 65.7 | 41.9 | 58 | 1 | bajo_el_cuello | 289 | 417 | 318 | 278 | 977 |
| 83 | MINUTOS | 65.7 | 28.0 | 54 | 1 | bajo_el_cuello | 294 | 419 | 329 | 287 | 980 |
| 84 | QUIEN TENGA MAS | 65.6 | 56.7 | 80 | 1 | bajo_el_cuello | 249 | 426 | 319 | 307 | 949 |
| 86 | COMPETITIVO | 65.7 | 40.3 | 52 | 1 | bajo_el_cuello | 279 | 434 | 323 | 308 | 963 |
| 88 | RECOMENDAS | 65.6 | 43.3 | 64 | 1 | bajo_el_cuello | 253 | 405 | 325 | 289 | 945 |
| 89 | MEHIRE | 52.0 | 9.1 | 28 | 1 | sobre_el_cuello | 0 | 414 | 305 | 292 | 916 |
| 91 | MIS PACIENTES | 65.7 | 46.0 | 54 | 1 | bajo_el_cuello | 225 | 421 | 297 | 292 | 911 |
| 93 | TENES EL LINK | 65.6 | 44.3 | 62 | 1 | bajo_el_cuello | 219 | 414 | 327 | 307 | 911 |
| 94 | ABAJO DELVIDEO | 65.7 | 54.5 | 56 | 1 | bajo_el_cuello | 227 | 416 | 340 | 323 | 914 |
| 96 | "Y TRES CUOTAS | 65.6 | 51.1 | 90 | 1 | bajo_el_cuello | 215 | 438 | 317 | 331 | 921 |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «"Fonoaudiologa explica a la paciente"» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('IstokWeb-Bold', 0.592), ('IBMPlexSans-SemiBold', 0.094), ('IBMPlexSansArabic-SemiBold', 0.071)]`
- familia_tal_cual: `[('BricolageGrotesque[opsz,wdth,wght]', 0.225), ('KonkhmerSleokchher-Regular', 0.097), ('AtkinsonHyperlegible-Bold', 0.075)]`
- estilo_letra: `oscura`
- color_letra: `#010101`
- trazo_rel_alto_letra: `0.078`
- contorno_oscuro_px: `0`
- contorno_color: `#FBFBFB`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 0.8}`
- mayusculas: `False`

### #16 · «MENTRA» · t=8.9
![16](recortes/ev16_8.90.png)

- familia_tinta: `[('Redacted-Regular', 0.395), ('Codystar-Regular', 0.169), ('FlowBlock-Regular', 0.075)]`
- familia_tal_cual: `[('Redacted-Regular', 0.049), ('MontserratAlternates-Black', 0.026), ('FlowBlock-Regular', 0.013)]`
- estilo_letra: `clara`
- color_letra: `#D3CBC1`
- trazo_rel_alto_letra: `0.209`
- contorno_oscuro_px: `0`
- contorno_color: `#C4B9B4`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#C7BFB3', 'desvio': 20.7}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#A49A8E', 'contraste': None, 'oscurece_anillo_1a6px': [-14.0, 12.7, 1.0, 0.0, 1.0, 1.0], 'sombra_corrida_px': [3.0, 0.4], 'alto_tinta_px': 13, 'ancho_tinta_px': 58}`

### #31 · «DE FONDO» · t=18.4
![31](recortes/ev31_18.40.png)

- familia_tinta: `[('AoboshiOne-Regular', 0.732), ('NosiferCaps-Regular', 0.071), ('Shojumaru-Regular', 0.063)]`
- familia_tal_cual: `[('BungeeInline-Regular', 0.234), ('BrunoAceSC-Regular', 0.143), ('MontserratSubrayada-Regular', 0.135)]`
- estilo_letra: `clara`
- color_letra: `#FAFBF8`
- trazo_rel_alto_letra: `0.128`
- contorno_oscuro_px: `8`
- contorno_color: `#6F6259`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#B3A9A2', 'desvio': 38.6}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#FBFCFA', 'contraste': 1.45, 'oscurece_anillo_1a6px': [-3.0, -0.7, 1.0, 1.7, 2.0, 1.7], 'sombra_corrida_px': [-103.9, 0.7], 'alto_tinta_px': 40, 'ancho_tinta_px': 232}`

### #49 · «DEL MUNDO PARA» · t=28.4
![49](recortes/ev49_28.40.png)

- familia_tinta: `[('ZillaSlabHighlight-Bold', 0.99), ('MontserratSubrayada-Bold', 0.004), ('ZillaSlabHighlight-Regular', 0.003)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.613), ('MontserratSubrayada-Bold', 0.171), ('ZillaSlabHighlight-Regular', 0.124)]`
- estilo_letra: `oscura`
- color_letra: `#160E03`
- trazo_rel_alto_letra: `0.231`
- contorno_oscuro_px: `0`
- contorno_color: `#E3C523`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#191104', 'desvio': 42.3}`
- mayusculas: `True`
- medida_casa: `no hay cuadro limpio cerca`

### #63 · «UNO YA NOTAS» · t=39.4
![63](recortes/ev63_39.40.png)

- familia_tinta: `[('Codystar-Light', 0.328), ('Codystar-Regular', 0.214), ('RubikPixels-Regular', 0.091)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.321), ('ZillaSlabHighlight-Bold', 0.109), ('IMFeFCsc28P', 0.044)]`
- estilo_letra: `clara`
- color_letra: `#DAD3D7`
- trazo_rel_alto_letra: `0.163`
- contorno_oscuro_px: `0`
- contorno_color: `#B6B0AA`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#B9B3AC', 'desvio': 34.9}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#CB957F', 'contraste': 1.53, 'oscurece_anillo_1a6px': [-33.3, -19.2, -8.3, -4.0, -1.7, -0.3], 'sombra_corrida_px': [-68.8, 26.6], 'alto_tinta_px': 39, 'ancho_tinta_px': 142}`

### #81 · «AL TORRENTE» · t=52.4
![81](recortes/ev81_52.40.png)

- familia_tinta: `[('ZenTokyoZoo-Regular', 0.351), ('VastShadow-Regular', 0.14), ('Diplomata-Regular', 0.122)]`
- familia_tal_cual: `[('ZenTokyoZoo-Regular', 0.719), ('PorterSansBlock-Regular', 0.207), ('VastShadow-Regular', 0.015)]`
- estilo_letra: `clara`
- color_letra: `#F6F1EF`
- trazo_rel_alto_letra: `0.153`
- contorno_oscuro_px: `8`
- contorno_color: `#7E7871`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#BDB0A4', 'desvio': 38.8}`
- mayusculas: `True`
- medida_casa: `{'positivo': False, 'color': '#37241D', 'contraste': 12.65, 'oscurece_anillo_1a6px': [25.7, 7.0, 1.3, 0.0, 0.0, 0.0], 'sombra_corrida_px': [121.6, 16.7], 'alto_tinta_px': 51, 'ancho_tinta_px': 309}`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | "Fonoaudiologa explica a l |  | 4.43 | 1.55 | True | — |  |
| 1 | ELTINNITUS | 0.95 | 0.67 | 0.5 | True | — |  |
| 3 | REVERTIR | 1.0 | 1.09 | 0.5 | True | — |  |
| 4 | SABIENDO | 1.0 | 0.83 | 0.5 | True | — |  |
| 6 | AHORA | 1.0 | 0.93 | 0.5 | True | — |  |
| 8 | AADENTRO | 0.93 | 0.76 | 0.5 | True | — |  |
| 9 | DEL OIDO | 1.0 | 1.46 | 0.5 | True | OIDO | #F0CB17 |
| 11 | MICROSCOPICAS | 1.0 | 0.96 | 0.65 | True | — |  |
| 13 | QUE PROCESAN | 1.0 | 0.73 | 0.55 | True | — |  |
| 14 | EL SONIDO | 1.0 | 0.63 | 0.5 | True | — |  |
| 16 | MENTRA |  | 15.96 | 0.5 | True | — |  |
| 17 | LOS CINCUENTA |  | 0.93 | 0.6 | True | CINCUENTA | #EEC913 |
| 19 | DELAS PACIENTES | 0.97 | 1.23 | 0.7 | True | PACIENTES | #F0CC16 |
| 21 | ESTAN DANADAS | 1.0 | 0.76 | 0.6 | True | ESTAN | #EECA13 |
| 22 | POR DECADAS | 1.0 | 0.86 | 0.5 | True | DECADAS | #EFCA15 |
| 24 | MICROCIRCULACION | 1.0 | 1.36 | 0.8 | True | — |  |
| 26 | NO SIRVEN | 1.0 | 0.53 | 0.5 | True | NO | #EECA13 |
| 27 | AMPLIFICAN | 1.0 | 0.53 | 0.5 | True | — |  |
| 29 | EXTERNO NO TOCAN | 1.0 | 1.29 | 0.7 | True | NO | #F0CB13 |
| 31 | DE FONDO | 1.0 | 0.73 | 0.5 | True | — |  |
| 32 | DE HECHO | 1.0 | 0.59 | 0.5 | True | HECHO | #EFCA13 |
| 34 | DANA MAS | 1.0 | 0.76 | 0.5 | True | DANA | #EFC913 |
| 35 | ESAS CELULAS | 1.0 | 0.73 | 0.55 | True | CELULAS | #EFCB14 |
| 37 | PODiAN EMPEORAR | 1.0 | 0.83 | 0.7 | True | — |  |
| 39 | Si EN | 1.0 | 0.36 | 0.5 | False | Si | #EFCA11 |
| 40 | ALGUNOS CASOS Si | 1.0 | 1.09 | 0.7 | True | CASOS | #EDCA15 |
| 42 | GINKGO | 1.0 | 3.49 | 0.5 | True | — |  |
| 44 | BILOBA | 1.0 | 0.36 | 0.5 | False | — |  |
| 45 | SUBLINGUAL QUE | 1.0 | 0.66 | 0.65 | True | — |  |
| 47 | GINKGO |  | 3.33 | 0.5 | True | — |  |
| 49 | DEL MUNDO PARA | 1.0 | 0.66 | 0.6 | True | — |  |
| 50 | MICROCIRCULACION | 1.0 | 1.23 | 0.8 | True | — |  |
| 52 | AL OidO INTerNO | 1.0 | 1.16 | 0.65 | True | OidO, INTerNO | #EEC915 |
| 53 | ·DE CINCUENTA |  | 1.09 | 0.55 | True | CINCUENTA | #EECB15 |
| 55 | ESTUDIOS | 1.0 | 0.49 | 0.5 | False | — |  |
| 57 | LAS CELULAS | 1.0 | 0.83 | 0.5 | True | CELULAS | #EECA11 |
| 58 | VUELVENA | 0.94 | 0.93 | 0.5 | True | — |  |
| 60 | REGENERAR | 1.0 | 1.09 | 0.5 | True | — |  |
| 62 | A LASEMANA | 0.95 | 1.39 | 0.5 | True | LASEMANA | #EFCB18 |
| 63 | UNO YA NOTAS | 0.82 | 0.76 | 0.5 | True | — |  |
| 65 | A LASEMANA | 0.95 | 1.43 | 0.5 | True | LASEMANA | #F0CB16 |
| 66 | CONVERSACIONES | 1.0 | 1.19 | 0.7 | True | — |  |
| 68 | MEJOR | 1.0 | 0.59 | 0.5 | True | — |  |
| 70 | ESCUCHAS | 1.0 | 0.39 | 0.5 | False | — |  |
| 71 | COSAS QUE HACiA | 1.0 | 1.09 | 0.65 | True | HACiA | #EFCA15 |
| 73 | CARO | 1.0 | 0.66 | 0.5 | True | — |  |
| 75 | SELLAMA | 0.93 | 0.39 | 0.5 | False | — |  |
| 76 | MENTRA LABS | 1.0 | 1.33 | 0.5 | True | LABS | #ECCA14 |
| 78 | ESSUBLINGUAL | 0.96 | 1.19 | 0.6 | True | — |  |
| 80 | DELALENGUA | 0.84 | 1.26 | 0.5 | True | — |  |
| 81 | AL TORRENTE | 1.0 | 0.76 | 0.5 | True | — |  |
| 83 | MINUTOS | 1.0 | 0.69 | 0.5 | True | — |  |
| 84 | QUIEN TENGA MAS | 1.0 | 0.63 | 0.65 | False | — |  |
| 86 | COMPETITIVO | 0.8 | 1.16 | 0.55 | True | — |  |
| 88 | RECOMENDAS | 1.0 | 0.93 | 0.5 | True | — |  |
| 89 | MEHIRE |  | 0.83 | 0.5 | True | — |  |
| 91 | MIS PACIENTES | 1.0 | 1.09 | 0.6 | True | PACIENTES | #EFCB14 |
| 93 | TENES EL LINK | 1.0 | 1.19 | 0.55 | True | LINK | #F1CC14 |
| 94 | ABAJO DELVIDEO | 0.97 | 1.09 | 0.65 | True | DELVIDEO | #EFCC15 |
| 96 | "Y TRES CUOTAS | 1.0 | 0.63 | 0.55 | True | — |  |


## Límites

- se midió una muestra de 60 eventos de 98 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
