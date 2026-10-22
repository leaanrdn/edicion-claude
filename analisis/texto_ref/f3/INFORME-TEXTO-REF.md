# Texto de la referencia · f3.mp4

- duración 79.67 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (59 con curva de entrada medible)
- datos reusados del caché: OCR de 2d52e167a7e36d2d\_analisis\_work_sin_gemini\f3\ocr_denso.json; transcripción f3.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 1, 'fundido+pop': 5, 'fundido+sube+pop': 3, 'fundido+entra_izq+pop': 2, 'fundido+baja+escala': 4, 'fundido': 3, 'fundido_corto': 10, 'fundido+entra_der+escala': 3, 'entra_der+pop': 1, 'sube+pop': 3, 'fundido+entra_der': 1, 'fundido+sube+escala': 4, 'corte': 1, 'fundido+entra_der+pop': 1, 'baja+escala': 2, 'fundido+baja+pop': 5, 'pop': 3, 'baja+pop': 1, 'escala': 1, 'fundido+entra_izq': 1, 'fundido+escala': 2, 'fundido+entra_izq+escala': 1, 'sube+escala': 1, 'fundido+suma_palabras': 1}
- **easings**: {'back_out': 15, 'lineal': 17, 'out_quad': 5, 'out_cubic': 8, 'in_quad': 5, 'in_out_cubic': 1, 'n/a (corte)': 1, 'in_cubic': 7}
- **duración de entrada (cuadros)**: mediana 19 · rango 1-27
- **entrada − inicio de la palabra (ms)**: mediana 0 · rango -1100…747
- **relación con la cabeza**: {'bajo_el_cuello': 27, 'sobre_el_cuello': 16, 'SOBRE_LA_CARA': 5, 'arriba_de_la_cabeza': 9, 'al_costado_de_la_cara': 3}
- **y del centro del texto (%)**: mediana 77.2
- **familia (1.ª opción sobre la tinta)**: {'Orbit-Regular': 1, 'Numans-Regular': 1, 'CarroisGothicSC-Regular': 1, 'InstrumentSans[wdth,wght]': 1, 'Phetsarath-Regular': 1, 'Sora[wght]': 1}
- **lectura insuficiente**: 9
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': True, 'karaoke': None, 'y_centro': 0.781, 'h_letra': 0.0346}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | &QUE LE PASAAlm | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | pop | 18 |
| 1 | calm | 0.473 | fundido+pop | 26 | back_out (0.849) | 0.23 | 0.904 | 6.0 | 6.0 |  | fundido+pop | 23 |
| 3 | CUANDO EMPIEZASA PONERTE | 2.073 | fundido+sube+pop | 23 | lineal (0.555) | 0.37 | 0.83 | 34.9 | -6.0 |  | fundido+sale_der | 17 |
| 5 | CIRCULATORIASDELA NATURALE | 3.707 | fundido+entra_izq+pop | 19 | out_quad (0.312) | 0.29 | 1.329 | -69.0 | -102.0 |  | sale_arriba+escala | 21 |
| 7 | Tinicalm | 5.007 | fundido+baja+escala | 20 | out_cubic (0.129) | 0.4 | 0.851 | -78.0 | -4.0 |  | fundido+sale_izq+pop | 13 |
| 9 | Tinicalm | 6.107 | fundido | 23 | lineal (0.311) | 0.58 | 0.97 | -2.0 | -0.8 | seco | fundido | 3 |
| 11 | NADAVISIBLE EL | 7.34 | fundido+baja+escala | 14 | in_quad (0.161) | 0.41 | 1.022 | -30.7 | -20.0 |  | fundido_corto | 8 |
| 13 | ommn | 9.073 | fundido+pop | 9 | lineal (0.163) | 0.28 | 1.015 | -10.5 | 0.0 |  | sale_arriba+pop | 16 |
| 15 | PITIDO | 9.273 | fundido_corto | 15 | out_cubic (0.244) | 0.79 | 1.0 | 0.0 | 0.0 | seco | no se aísla la letra (color) |  |
| 16 | LA NOCHE | 10.007 | fundido+entra_der+escala | 21 | out_quad (0.122) | 0.29 | 0.893 | -16.0 | 24.0 | seco | fundido+sale_izq+pierde_palabras | 13 |
| 18 | PERO POR DENTRO | 11.24 | entra_der+pop | 19 | lineal (0.196) | 0.74 | 1.118 | 16.0 | 52.0 | seco | fundido+sale_abajo+pop | 18 |
| 20 | ALGOE | 12.04 | fundido+pop | 9 | lineal (0.239) | 0.44 | 0.981 | -2.0 | -2.0 | seco | sale_abajo+escala | 3 |
| 22 | Tinicalm ELGINKGO LA ESCOB | 13.607 | sube+pop | 22 | out_quad (0.111) | 0.67 | 0.792 | 73.0 | 4.0 | seco | fundido_corto | 12 |
| 24 | Tinicalm | 16.607 | fundido+pop | 23 | in_out_cubic (0.701) | 0.17 | 0.825 | -9.0 | 0.0 |  | fundido+sale_der+escala | 23 |
| 26 | ESTaEMPEZANDOA BARRER | 17.107 | fundido+entra_der | 21 | back_out (0.174) | 0.63 | 0.949 | 14.0 | 84.0 | seco | fundido | 16 |
| 28 | Tinicalm ENLA ZONA | 19.94 | fundido_corto | 11 | out_cubic (0.218) | 0.71 | 0.981 | -7.0 | 8.0 |  | fundido+sale_abajo+escala | 20 |
| 30 | LA BIMPOSETINA | 22.407 | fundido+sube+escala | 14 | in_quad (0.173) | 0.5 | 0.596 | 63.0 | 44.0 |  | fundido+pop | 21 |
| 32 | ESTa | 23.507 | fundido | 20 | lineal (0.122) | 0.27 | 1.0 | 0.0 | 0.0 | desenfoque | fundido_corto | 6 |
| 33 | DE OXIGENO QUE LLEVABAANOS | 25.107 | corte | 1 | n/a (corte) (None) | 0.95 | 1.0 | 0.0 | -4.3 | seco | fundido+sale_abajo+pop | 19 |
| 35 | ASFIXIANDO ESA ZONA | 26.507 | fundido+entra_der+pop | 26 | back_out (0.187) | 0.19 | 1.275 | 14.0 | 65.5 |  | sale_abajo+escala | 15 |
| 37 | TU NERVIO AUDITIVO LLEVABA | 28.107 | baja+escala | 23 | lineal (0.369) | 0.77 | 0.816 | -26.3 | 8.0 | seco | sale_arriba | 11 |
| 39 | Tinicalm | 30.507 | fundido+baja+pop | 9 | lineal (0.06) | 0.3 | 0.442 | -117.1 | 3.8 |  | fundido+pop | 14 |
| 41 | Tinicalm PRIMERALIVIOREALE | 31.773 | fundido_corto | 18 | back_out (0.229) | 0.88 | 1.008 | 2.0 | 10.0 | seco | sale_arriba+pop | 20 |
| 43 | Tinicalm | 33.073 | fundido+sube+pop | 24 | in_cubic (1.115) | 0.25 | 1.088 | 18.0 | -3.4 |  | fundido+sale_arriba+pop | 8 |
| 45 | SEMANA 4 | 34.34 | fundido_corto | 12 | back_out (0.228) | 1.0 | 0.992 | -1.0 | 2.0 | seco | corte | 0 |
| 47 | LO NOTAS | 35.007 | fundido | 22 | lineal (0.206) | 0.15 | 0.982 | -1.0 | 6.0 |  | fundido+sale_der | 23 |
| 48 | TE DAS CUENTA'DE | 35.74 | fundido+baja+pop | 19 | lineal (0.202) | 0.32 | 0.769 | -50.6 | -12.0 | desenfoque | sale_arriba+escala | 20 |
| 50 | Tinicalm | 37.473 | fundido+entra_der+escala | 25 | out_cubic (0.157) | 0.15 | 0.972 | 8.0 | 19.2 |  | fundido+sale_abajo+pop | 23 |
| 52 | Tinicalm | 39.34 | fundido+baja+escala | 16 | lineal (0.325) | 0.2 | 0.834 | -17.0 | -2.0 |  | fundido+pop | 18 |
| 54 | Tinicalm MENOSPRESION | 40.64 | fundido+entra_der+escala | 19 | out_quad (0.209) | 0.5 | 0.552 | 66.6 | 99.0 | seco | fundido+sale_arriba+escala | 22 |
| 56 | Tinicalm LA CABEZA MaSLIGE | 43.407 | pop | 12 | back_out (0.176) | 0.87 | 0.991 | -5.0 | -4.1 |  | fundido+pop | 20 |
| 58 | ESA TENSI6N AL FINAL | 44.707 | fundido+entra_izq+pop | 20 | back_out (0.149) | 0.51 | 1.113 | -6.8 | -65.5 |  | fundido+sale_der+escala | 16 |
| 60 | Tinicalm BAJANDOPORPRIMERA | 46.64 | fundido_corto | 22 | back_out (0.233) | 0.87 | 0.981 | -1.0 | 0.0 |  | fundido+escala | 16 |
| 62 | ALMOMENTO DE APAGAR | 49.407 | sube+pop | 14 | lineal (0.205) | 0.92 | 1.024 | 26.6 | 1.8 |  | sale_abajo+escala | 17 |
| 64 | LA LUZ | 50.34 | fundido_corto | 12 | out_cubic (0.221) | 0.83 | 1.039 | -3.0 | 0.0 | seco | fundido | 9 |
| 65 | SEMANA8 | 51.073 | baja+pop | 19 | in_quad (0.103) | 1.0 | 1.123 | -19.0 | 0.0 | seco | fundido+sale_abajo+escala | 6 |
| 67 | nicalme | 52.607 | fundido+baja+pop | 23 | in_cubic (0.421) | 0.49 | 1.375 | -25.1 | -0.3 |  | fundido+pop | 23 |
| 69 | Tinicalm | 54.307 | fundido+sube+escala | 17 | lineal (0.489) | 0.17 | 0.723 | 22.0 | -7.0 | seco | fundido+pop | 7 |
| 71 | TE DUERMES SIN RUIDO | 55.707 | escala | 20 | back_out (3.177) | 0.92 | 1.05 | -6.9 | 2.0 |  | sale_abajo+escala | 9 |
| 73 | EMBOTADA FUERA | 59.14 | pop | 22 | in_cubic (2.137) | 0.98 | 0.938 | 4.0 | -2.0 | seco | sale_abajo+pop | 15 |
| 75 | PORPRIMERA VEZ ENAn SO | 60.673 | sube+pop | 21 | lineal (0.433) | 0.83 | 1.217 | 68.0 | 22.0 |  | fundido+sale_abajo+escala | 20 |
| 77 | Tinicalm | 62.473 | fundido+sube+pop | 27 | lineal (0.434) | 0.27 | 0.786 | 24.0 | -13.0 |  | fundido+sale_abajo+escala | 20 |
| 79 | Tinicalm | 64.407 | baja+escala | 14 | in_cubic (1.459) | 0.81 | 0.349 | -16.0 | 4.0 | seco | fundido_corto | 12 |
| 80 | byFloravance | 64.407 | fundido_corto | 13 | out_cubic (0.199) | 0.75 | 1.007 | 1.0 | 0.0 | seco | sale_arriba+pop | 12 |
| 82 | Perdida Auditiva | 64.407 | fundido_corto | 13 | back_out (0.221) | 0.94 | 0.913 | 0.2 | 0.0 | seco | fundido+sale_arriba | 12 |
| 84 | Tinicalm PONTETINI CALM CA | 64.107 | fundido+entra_izq | 21 | in_quad (0.203) | 0.31 | 0.995 | -1.0 | -21.0 | zoom | sale_arriba+escala | 10 |
| 86 | Tinicalm | 67.14 | fundido+escala | 15 | in_cubic (1.114) | 0.17 | 0.902 | 8.0 | -4.0 |  | pierde_palabras | 12 |
| 88 | VASA NOTARLA DIFERENCIA | 68.507 | pop | 11 | back_out (0.22) | 0.96 | 0.986 | -3.8 | 4.0 |  | sale_abajo+pop | 18 |
| 90 | Tinicalm | 69.473 | fundido+pop | 25 | in_quad (0.297) | 0.29 | 1.083 | 4.3 | 14.0 |  | fundido+escala | 11 |
| 92 | Tinicalm DIRECTO POR LAPIE | 71.507 | fundido+entra_izq+escala | 25 | back_out (0.149) | 0.56 | 0.848 | 30.1 | -68.0 |  | sale_abajo+pop | 8 |
| 94 | Tinicalm GARANTiADE30DIAS | 73.073 | sube+escala | 22 | out_cubic (0.248) | 0.77 | 0.503 | 53.0 | -2.0 | zoom | sale_abajo+escala | 11 |
| 96 | by Floravance | 73.707 | fundido_corto | 19 | back_out (0.24) | 0.85 | 1.006 | -3.0 | -10.0 | seco | fundido+escala | 23 |
| 97 | Perdida Auditivs | 73.573 | fundido+sube+escala | 22 | back_out (0.172) | 0.2 | 0.492 | 93.0 | 4.0 |  | fundido | 22 |
| 99 | byFlonuonur | 74.507 | fundido+baja+escala | 26 | back_out (0.205) | 0.21 | 0.451 | -115.0 | 18.0 |  | fundido+escala | 20 |
| 101 | Tinicalm | 75.74 | fundido+baja+pop | 19 | in_cubic (1.204) | 0.32 | 1.613 | -25.0 | 14.0 |  | fundido+sale_der+escala | 24 |
| 103 | by Floravance | 76.273 | fundido+sube+escala | 17 | in_cubic (0.103) | 0.23 | 0.899 | 21.0 | 4.0 |  | fundido | 17 |
| 105 | ySeguro | 75.973 | fundido+escala | 26 | lineal (0.485) | 0.63 | 0.93 | -7.0 | 8.0 |  | sale_abajo+pop | 17 |
| 107 | by Flororonce | 76.84 | fundido_corto | 14 | out_cubic (0.184) | 0.67 | 1.01 | -0.6 | -4.0 | seco | fundido+sale_arriba+escala | 19 |
| 109 | byFlorivaince | 76.607 | fundido+baja+pop | 19 | out_quad (0.243) | 0.17 | 0.981 | -44.0 | 32.0 |  | fundido | 17 |
| 111 | byFlonavanc | 77.373 | fundido+suma_palabras | 14 | lineal (0.058) | 0.17 | 0.969 | -6.8 | -4.0 |  | fundido+sale_arriba+escala | 21 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | &QUE LE PASAAlm | 0.0 | 1.3 | 1.3 | ¿Qué le pasa a | 0 | 480 |  |
| 1 | calm | 0.473 | 1.467 | 0.99 | — |  |  | 0.47 |
| 3 | CUANDO EMPIEZASA PONERTE | 2.073 | 3.367 | 1.29 | cuando empiezas a ponerte | 73 | 147 | 1.6 |
| 5 | CIRCULATORIASDELA NATURALE | 3.707 | 5.4 | 1.69 | circulatorias de la | -113 | 460 | 1.63 |
| 7 | Tinicalm | 5.007 | 6.467 | 1.46 | — |  |  | 1.3 |
| 9 | Tinicalm | 6.107 | 7.367 | 1.26 | — |  |  | 1.1 |
| 11 | NADAVISIBLE EL | 7.34 | 9.233 | 1.89 | nada visible | -160 | 933 | 1.23 |
| 13 | ommn | 9.073 | 9.233 | 0.16 | — |  |  | 1.73 |
| 15 | PITIDO | 9.273 | 9.75 | 0.48 | pitido | 13 | 70 | 0.2 |
| 16 | LA NOCHE | 10.007 | 10.667 | 0.66 | la noche, | -393 | -173 | 0.73 |
| 18 | PERO POR DENTRO | 11.24 | 12.3 | 1.06 | pero por dentro | 120 | 240 | 1.23 |
| 20 | ALGOE | 12.04 | 12.3 | 0.26 | algo | -20 | -260 | 0.8 |
| 22 | Tinicalm ELGINKGO LA ESCOB | 13.607 | 15.267 | 1.66 | cambiando. El ginkgo, la escob | 747 | 167 | 1.57 |
| 24 | Tinicalm | 16.607 | 17.5 | 0.89 | — |  |  | 3.0 |
| 26 | ESTaEMPEZANDOA BARRER | 17.107 | 18.233 | 1.13 | empezando a barrer | -133 | -7 | 0.5 |
| 28 | Tinicalm ENLA ZONA | 19.94 | 20.433 | 0.49 | en la zona | 60 | 13 | 2.83 |
| 30 | LA BIMPOSETINA | 22.407 | 23.9 | 1.49 | La bimpocetina | -273 | 220 | 2.47 |
| 32 | ESTa | 23.507 | 23.9 | 0.39 | está | -173 | -180 | 1.1 |
| 33 | DE OXIGENO QUE LLEVABAANOS | 25.107 | 26.467 | 1.36 | de oxígeno que llevaba años | 27 | -173 | 1.6 |
| 35 | ASFIXIANDO ESA ZONA | 26.507 | 27.8 | 1.29 | asfixiando esa zona. | -133 | -20 | 1.4 |
| 37 | TU NERVIO AUDITIVO LLEVABA | 28.107 | 29.567 | 1.46 | Tu nervio auditivo llevaba | 287 | 27 | 1.6 |
| 39 | Tinicalm | 30.507 | 30.667 | 0.16 | — |  |  | 2.4 |
| 41 | Tinicalm PRIMERALIVIOREALE | 31.773 | 33.4 | 1.63 | primer alivio real en | -87 | 280 | 1.27 |
| 43 | Tinicalm | 33.073 | 33.667 | 0.59 | — |  |  | 1.3 |
| 45 | SEMANA 4 | 34.34 | 37.3 | 2.96 | Semana 4, | 640 | 2760 | 1.27 |
| 47 | LO NOTAS | 35.007 | 35.967 | 0.96 | lo notas. | -233 | 27 | 0.67 |
| 48 | TE DAS CUENTA'DE | 35.74 | 36.867 | 1.13 | Te das cuenta de | -320 | -73 | 0.73 |
| 50 | Tinicalm | 37.473 | 38.5 | 1.03 | — |  |  | 1.73 |
| 52 | Tinicalm | 39.34 | 39.9 | 0.56 | calma, | -1100 | -920 | 1.87 |
| 54 | Tinicalm MENOSPRESION | 40.64 | 41.967 | 1.33 | calma, menos presión, | 200 | 107 | 1.3 |
| 56 | Tinicalm LA CABEZA MaSLIGE | 43.407 | 44.9 | 1.49 | en la cabeza, más ligera, | 187 | 80 | 2.77 |
| 58 | ESA TENSI6N AL FINAL | 44.707 | 46.3 | 1.59 | esa tensión al final | -313 | 340 | 1.3 |
| 60 | Tinicalm BAJANDOPORPRIMERA | 46.64 | 48.233 | 1.59 | bajando. Por primera vez, | -20 | -67 | 1.93 |
| 62 | ALMOMENTO DE APAGAR | 49.407 | 50.3 | 0.89 | al momento de apagar | 147 | 20 | 2.77 |
| 64 | LA LUZ | 50.34 | 50.6 | 0.26 | la luz. | 60 | -140 | 0.93 |
| 65 | SEMANA8 | 51.073 | 54.233 | 3.16 | Semana 8, | -7 | 2293 | 0.73 |
| 67 | nicalme | 52.607 | 53.467 | 0.86 | — |  |  | 1.53 |
| 69 | Tinicalm | 54.307 | 58.5 | 4.19 | — |  |  | 1.7 |
| 71 | TE DUERMES SIN RUIDO | 55.707 | 57.0 | 1.29 | te duermes sin ruido | 67 | -20 | 1.4 |
| 73 | EMBOTADA FUERA | 59.14 | 60.2 | 1.06 | embotada, fuera. | 0 | -40 | 3.43 |
| 75 | PORPRIMERA VEZ ENAn SO | 60.673 | 61.967 | 1.29 | Por primera vez en años, | 13 | 147 | 1.53 |
| 77 | Tinicalm | 62.473 | 63.9 | 1.43 | — |  |  | 1.8 |
| 79 | Tinicalm | 64.407 | 67.6 | 3.19 | TiniCalm | -453 | 1900 | 1.93 |
| 80 | byFloravance | 64.407 | 67.6 | 3.19 | — |  |  | 0.0 |
| 82 | Perdida Auditiva | 64.407 | 67.6 | 3.19 | — |  |  | 0.0 |
| 84 | Tinicalm PONTETINI CALM CA | 64.107 | 66.1 | 1.99 | — |  |  | -0.3 |
| 86 | Tinicalm | 67.14 | 68.467 | 1.33 | — |  |  | 3.03 |
| 88 | VASA NOTARLA DIFERENCIA | 68.507 | 69.833 | 1.33 | a notar la diferencia. | -313 | -107 | 1.37 |
| 90 | Tinicalm | 69.473 | 71.6 | 2.13 | — |  |  | 0.97 |
| 92 | Tinicalm DIRECTO POR LAPIE | 71.507 | 72.5 | 0.99 | directo por la piel. | 27 | -120 | 2.03 |
| 94 | Tinicalm GARANTiADE30DIAS | 73.073 | 74.967 | 1.89 | piel. Garantía de | 693 | 1107 | 1.57 |
| 96 | by Floravance | 73.707 | 75.0 | 1.29 | — |  |  | 0.63 |
| 97 | Perdida Auditivs | 73.573 | 74.967 | 1.39 | — |  |  | -0.13 |
| 99 | byFlonuonur | 74.507 | 75.4 | 0.89 | — |  |  | 0.93 |
| 101 | Tinicalm | 75.74 | 76.5 | 0.76 | — |  |  | 1.23 |
| 103 | by Floravance | 76.273 | 76.8 | 0.53 | — |  |  | 0.53 |
| 105 | ySeguro | 75.973 | 76.8 | 0.83 | — |  |  | -0.3 |
| 107 | by Flororonce | 76.84 | 79.4 | 2.56 | — |  |  | 0.87 |
| 109 | byFlorivaince | 76.607 | 79.4 | 2.79 | — |  |  | -0.23 |
| 111 | byFlonavanc | 77.373 | 79.467 | 2.09 | — |  |  | 0.77 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 91-719 y 871-1233
# transiciones detectadas con señal clara: 204
# n=204
# onset_ms (pico de cambio - inicio whisper de la palabra): media=4.6 mediana=0.0 min=-67 max=100
# height del pico (px), n=204: media=358.1 min=103 max=361 mediana=361.0
# width del pico (px), n=204: media=560.3 min=300 max=627 mediana=601.0
# duracion hasta asentar (ms desde el pico), n=171: media=127.1 min=67 max=333
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | &QUE LE PASAAlm | 78.0 | 52.4 | 106 | 1 | bajo_el_cuello | 28 | 767 | 141 | 1108 | 504 |
| 1 | calm | 75.4 | 9.3 | 30 | 1 | sobre_el_cuello | 0 | 771 | 136 | 1116 | 475 |
| 3 | CUANDO EMPIEZASA PONER | 78.1 | 66.4 | 70 | 2 | sobre_el_cuello | 0 | 768 | 134 | 1115 | 464 |
| 5 | CIRCULATORIASDELA NATU | 78.2 | 69.4 | 69 | 2 | sobre_el_cuello | 0 | 754 | 149 | 1119 | 465 |
| 7 | Tinicalm | 83.7 | 14.4 | 53 | 1 | bajo_el_cuello | 111 | 751 | 156 | 1129 | 452 |
| 9 | Tinicalm | 71.7 | 15.6 | 44 | 1 | SOBRE_LA_CARA | -27 | 769 | 133 | 1127 | 470 |
| 11 | NADAVISIBLE EL | 78.2 | 56.8 | 70 | 2 | bajo_el_cuello | 23 | 775 | 135 | 1105 | 512 |
| 13 | ommn | 78.6 | 9.3 | 20 | 1 | bajo_el_cuello | 65 | 757 | 148 | 1115 | 485 |
| 15 | PITIDO | 78.1 | 23.5 | 64 | 1 | sobre_el_cuello | 0 | 174 | 547 | 814 | 445 |
| 16 | LA NOCHE | 78.0 | 32.8 | 72 | 1 | bajo_el_cuello | 9 | 185 | 498 | 811 | 466 |
| 18 | PERO POR DENTRO | 78.1 | 60.4 | 69 | 1 | SOBRE_LA_CARA | -16 | 43 | 524 | 787 | 249 |
| 20 | ALGOE | 78.1 | 21.3 | 72 | 1 | sobre_el_cuello | 0 | 136 | 530 | 853 | 385 |
| 22 | Tinicalm ELGINKGO LA E | 78.0 | 72.2 | 78 | 1 | bajo_el_cuello | 30 | 764 | 141 | 1103 | 492 |
| 24 | Tinicalm | 72.9 | 15.0 | 52 | 1 | sobre_el_cuello | 0 | 762 | 144 | 1120 | 494 |
| 26 | ESTaEMPEZANDOA BARRER | 78.0 | 54.2 | 72 | 2 | bajo_el_cuello | 0 | 773 | 147 | 1116 | 494 |
| 28 | Tinicalm ENLA ZONA | 76.4 | 42.6 | 69 | 2 | sobre_el_cuello | 0 | 768 | 138 | 1113 | 477 |
| 30 | LA BIMPOSETINA | 78.1 | 52.4 | 66 | 1 | bajo_el_cuello | 52 | 767 | 141 | 1106 | 506 |
| 32 | ESTa | 76.1 | 16.8 | 66 | 1 | sobre_el_cuello | 0 | 765 | 144 | 1124 | 484 |
| 33 | DE OXIGENO QUE LLEVABA | 77.8 | 54.4 | 74 | 2 | sobre_el_cuello | 0 | 758 | 141 | 1107 | 492 |
| 35 | ASFIXIANDO ESA ZONA | 78.0 | 70.9 | 67 | 1 | bajo_el_cuello | 22 | 764 | 136 | 1115 | 478 |
| 37 | TU NERVIO AUDITIVO LLE | 78.1 | 64.4 | 71 | 2 | sobre_el_cuello | 0 | 760 | 137 | 1114 | 464 |
| 39 | Tinicalm | 75.7 | 17.4 | 58 | 1 | sobre_el_cuello | 0 | 764 | 136 | 1113 | 491 |
| 41 | Tinicalm PRIMERALIVIOR | 78.1 | 73.9 | 69 | 2 | bajo_el_cuello | 39 | 767 | 150 | 1111 | 529 |
| 43 | Tinicalm | 76.7 | 17.2 | 58 | 1 | bajo_el_cuello | 11 | 769 | 138 | 1120 | 487 |
| 45 | SEMANA 4 | 34.7 | 45.4 | 72 | 1 | arriba_de_la_cabeza | 403 | 766 | 142 | 1105 | 518 |
| 47 | LO NOTAS | 78.1 | 32.6 | 72 | 1 | sobre_el_cuello | 0 | 764 | 136 | 1134 | 454 |
| 48 | TE DAS CUENTA'DE | 78.1 | 60.6 | 73 | 1 | bajo_el_cuello | 2 | 760 | 140 | 1114 | 458 |
| 50 | Tinicalm | 73.9 | 16.1 | 52 | 1 | bajo_el_cuello | 229 | 568 | 189 | 364 | 757 |
| 52 | Tinicalm | 74.1 | 16.3 | 58 | 1 | bajo_el_cuello | 207 | 551 | 215 | 390 | 733 |
| 54 | Tinicalm MENOSPRESION | 77.2 | 51.8 | 101 | 1 | bajo_el_cuello | 159 | 505 | 219 | 330 | 648 |
| 56 | Tinicalm LA CABEZA MaS | 78.0 | 74.3 | 64 | 1 | bajo_el_cuello | 19 | 759 | 146 | 1118 | 473 |
| 58 | ESA TENSI6N AL FINAL | 78.1 | 70.0 | 74 | 1 | bajo_el_cuello | 23 | 760 | 142 | 1107 | 481 |
| 60 | Tinicalm BAJANDOPORPRI | 78.1 | 74.6 | 49 | 3 | SOBRE_LA_CARA | -107 | 148 | 506 | 1064 | 260 |
| 62 | ALMOMENTO DE APAGAR | 77.1 | 53.0 | 104 | 1 | SOBRE_LA_CARA | -104 | 119 | 495 | 1222 | 92 |
| 64 | LA LUZ | 78.0 | 23.3 | 80 | 1 | bajo_el_cuello | 21 | 757 | 144 | 1129 | 483 |
| 65 | SEMANA8 | 34.6 | 45.3 | 68 | 1 | arriba_de_la_cabeza | 423 | 768 | 141 | 1121 | 480 |
| 67 | nicalme | 73.5 | 12.2 | 30 | 1 | sobre_el_cuello | 0 | 759 | 140 | 1113 | 474 |
| 69 | Tinicalm | 74.5 | 15.5 | 44 | 1 | bajo_el_cuello | 298 | 563 | 191 | 313 | 810 |
| 71 | TE DUERMES SIN RUIDO | 78.0 | 74.4 | 68 | 1 | bajo_el_cuello | 379 | 559 | 184 | 281 | 835 |
| 73 | EMBOTADA FUERA | 78.0 | 57.3 | 68 | 1 | bajo_el_cuello | 41 | 767 | 135 | 1099 | 498 |
| 75 | PORPRIMERA VEZ ENAn SO | 78.2 | 77.0 | 74 | 2 | sobre_el_cuello | 0 | 754 | 141 | 1130 | 436 |
| 77 | Tinicalm | 74.5 | 15.9 | 46 | 1 | bajo_el_cuello | 165 | 591 | 98 | 319 | 677 |
| 79 | Tinicalm | 33.8 | 41.8 | 126 | 1 | arriba_de_la_cabeza | 392 | 765 | 132 | 1104 | 491 |
| 80 | byFloravance | 37.4 | 21.7 | 54 | 1 | arriba_de_la_cabeza | 358 | 765 | 132 | 1104 | 491 |
| 82 | Perdida Auditiva | 65.7 | 10.0 | 33 | 2 | al_costado_de_la_cara | 123 | 765 | 132 | 1104 | 491 |
| 84 | Tinicalm PONTETINI CAL | 77.2 | 73.5 | 96 | 1 | bajo_el_cuello | 6 | 765 | 132 | 1104 | 491 |
| 86 | Tinicalm | 78.8 | 17.5 | 67 | 1 | bajo_el_cuello | 552 | 322 | 339 | 79 | 992 |
| 88 | VASA NOTARLA DIFERENCI | 77.8 | 51.7 | 72 | 2 | bajo_el_cuello | 457 | 345 | 321 | 91 | 955 |
| 90 | Tinicalm | 75.8 | 16.8 | 46 | 1 | bajo_el_cuello | 393 | 302 | 317 | 119 | 881 |
| 92 | Tinicalm DIRECTO POR L | 76.9 | 67.0 | 112 | 1 | sobre_el_cuello | 0 | 763 | 131 | 1112 | 444 |
| 94 | Tinicalm GARANTiADE30D | 78.0 | 66.8 | 72 | 1 | bajo_el_cuello | 32 | 760 | 135 | 1116 | 490 |
| 96 | by Floravance | 37.9 | 26.6 | 71 | 1 | arriba_de_la_cabeza | 365 | 756 | 137 | 1129 | 452 |
| 97 | Perdida Auditivs | 73.2 | 12.1 | 37 | 2 | al_costado_de_la_cara | 100 | 756 | 137 | 1129 | 452 |
| 99 | byFlonuonur | 40.0 | 16.5 | 94 | 1 | arriba_de_la_cabeza | 310 | 761 | 142 | 1126 | 477 |
| 101 | Tinicalm | 71.0 | 15.4 | 52 | 1 | SOBRE_LA_CARA | -1 | 775 | 127 | 1104 | 517 |
| 103 | by Floravance | 36.5 | 27.4 | 68 | 1 | arriba_de_la_cabeza | 377 | 763 | 128 | 1111 | 471 |
| 105 | ySeguro | 73.0 | 13.9 | 38 | 1 | sobre_el_cuello | 0 | 763 | 128 | 1111 | 471 |
| 107 | by Flororonce | 39.8 | 12.4 | 52 | 1 | arriba_de_la_cabeza | 314 | 770 | 132 | 1104 | 491 |
| 109 | byFlorivaince | 52.2 | 14.3 | 62 | 1 | arriba_de_la_cabeza | 70 | 770 | 132 | 1104 | 491 |
| 111 | byFlonavanc | 60.5 | 12.8 | 68 | 1 | al_costado_de_la_cara | 250 | 761 | 141 | 1121 | 461 |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «&QUE LE PASAAlm» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('Orbit-Regular', 0.644), ('AlegreyaSansSC-Regular', 0.227), ('SignikaNegativeSC-Light', 0.076)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.75), ('MontserratSubrayada-Regular', 0.065), ('BrunoAceSC-Regular', 0.06)]`
- estilo_letra: `clara`
- color_letra: `#FFFEFD`
- trazo_rel_alto_letra: `0.04`
- contorno_oscuro_px: `8`
- contorno_color: `#1C181A`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#627225', 'desvio': 63.5}`
- mayusculas: `False`
- medida_casa: `no hay cuadro limpio cerca`

### #22 · «Tinicalm ELGINKGO LA ESCOBA» · t=14.4
![22](recortes/ev22_14.40.png)

- familia_tinta: `[('Numans-Regular', 0.296), ('SignikaSC[wght]', 0.291), ('SignikaNegativeSC-Light', 0.131)]`
- familia_tal_cual: `[('BrunoAceSC-Regular', 0.349), ('ZillaSlabHighlight-Regular', 0.259), ('PorterSansBlock-Regular', 0.188)]`
- estilo_letra: `clara`
- color_letra: `#FFFDFD`
- trazo_rel_alto_letra: `0.059`
- contorno_oscuro_px: `8`
- contorno_color: `#1A1515`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#9D7E6B', 'desvio': 56.1}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#A1B0C7', 'contraste': 1.22, 'oscurece_anillo_1a6px': [-4.3, 3.0, 1.0, 0.0, 0.0, 0.0], 'sombra_corrida_px': [-90.1, 20.1], 'alto_tinta_px': 64, 'ancho_tinta_px': 452}`

### #41 · «Tinicalm PRIMERALIVIOREALEN Anos» · t=32.4
![41](recortes/ev41_32.40.png)

- familia_tinta: `[('CarroisGothicSC-Regular', 0.655), ('AlegreyaSansSC-Regular', 0.175), ('SignikaSC[wght]', 0.054)]`
- familia_tal_cual: `[('MontserratSubrayada-Regular', 0.215), ('BebasNeue-Regular', 0.121), ('MontserratSubrayada-Bold', 0.112)]`
- estilo_letra: `clara`
- color_letra: `#FDFBF9`
- trazo_rel_alto_letra: `0.069`
- contorno_oscuro_px: `8`
- contorno_color: `#211D1C`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#83643D', 'desvio': 51.5}`
- mayusculas: `False`
- interlinea_rel: `1.12`
- tamano_renglones: `[0.0323, 0.0344]`
- medida_casa: `{'positivo': True, 'color': '#A1A58C', 'contraste': 1.11, 'oscurece_anillo_1a6px': [-10.3, 6.7, 7.3, 8.7, 7.0, 4.3], 'sombra_corrida_px': [41.4, 3.2], 'alto_tinta_px': 104, 'ancho_tinta_px': 538}`

### #58 · «ESA TENSI6N AL FINAL» · t=45.4
![58](recortes/ev58_45.40.png)

- familia_tinta: `[('InstrumentSans[wdth,wght]', 0.42), ('Syne[wght]', 0.175), ('DMSans[opsz,wght]', 0.113)]`
- familia_tal_cual: `[('PorterSansBlock-Regular', 0.492), ('ZenTokyoZoo-Regular', 0.09), ('MontserratSubrayada-Regular', 0.077)]`
- estilo_letra: `clara`
- color_letra: `#FFFEFD`
- trazo_rel_alto_letra: `0.06`
- contorno_oscuro_px: `8`
- contorno_color: `#181518`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#76710D', 'desvio': 68.0}`
- mayusculas: `True`
- medida_casa: `no hay cuadro limpio cerca`

### #77 · «Tinicalm» · t=63.4
![77](recortes/ev77_63.40.png)

- familia_tinta: `[('Phetsarath-Regular', 0.153), ('Inconsolata-UltraExpandedExtraLight', 0.062), ('Poppins-ThinItalic', 0.034)]`
- familia_tal_cual: `[('Redacted-Regular', 0.68), ('ZillaSlabHighlight-Bold', 0.096), ('ZillaSlabHighlight-Regular', 0.076)]`
- estilo_letra: `oscura`
- color_letra: `#221920`
- trazo_rel_alto_letra: `0.119`
- contorno_oscuro_px: `0`
- contorno_color: `#99A1AC`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#507EA2', 'desvio': 61.4}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#A2B6C7', 'contraste': 1.03, 'oscurece_anillo_1a6px': [-3.7, 4.0, -0.3, 0.3, 2.0, 3.3], 'sombra_corrida_px': [-13.9, 0.4], 'alto_tinta_px': 43, 'ancho_tinta_px': 127}`

### #94 · «Tinicalm GARANTiADE30DIAS» · t=73.9
![94](recortes/ev94_73.90.png)

- familia_tinta: `[('Sora[wght]', 0.369), ('AlegreyaSansSC-Regular', 0.244), ('SignikaSC[wght]', 0.127)]`
- familia_tal_cual: `[('PorterSansBlock-Regular', 0.8), ('MontserratSubrayada-Bold', 0.055), ('BungeeInline-Regular', 0.027)]`
- estilo_letra: `clara`
- color_letra: `#FEFEFF`
- trazo_rel_alto_letra: `0.06`
- contorno_oscuro_px: `8`
- contorno_color: `#141318`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#5F6E2D', 'desvio': 52.9}`
- mayusculas: `False`
- interlinea_rel: `0.82`
- tamano_renglones: `[0.0271, 0.0313]`
- medida_casa: `{'positivo': True, 'color': '#9392A7', 'contraste': 1.04, 'oscurece_anillo_1a6px': [-5.3, 1.3, 0.0, 0.0, 0.0, 0.0], 'sombra_corrida_px': [-18.2, -4.3], 'alto_tinta_px': 60, 'ancho_tinta_px': 211}`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | &QUE LE PASAAlm | 0.89 | 1.3 | 0.6 | True | — |  |
| 1 | calm |  | 0.99 | 0.5 | True | — |  |
| 3 | CUANDO EMPIEZASA PONERTE | 0.98 | 1.29 | 1.1 | True | EMPIEZASA, PONERTE | #CE6D0B |
| 5 | CIRCULATORIASDELA NATURALE | 0.72 | 1.69 | 1.35 | True | — |  |
| 7 | Tinicalm |  | 1.46 | 0.5 | True | — |  |
| 9 | Tinicalm |  | 1.26 | 0.5 | True | — |  |
| 11 | NADAVISIBLE EL | 0.85 | 1.89 | 0.65 | True | — |  |
| 13 | ommn |  | 0.16 | 0.5 | False | — |  |
| 15 | PITIDO | 1.0 | 0.48 | 0.5 | False | — |  |
| 16 | LA NOCHE | 1.0 | 0.66 | 0.5 | True | — |  |
| 18 | PERO POR DENTRO | 1.0 | 1.06 | 0.65 | True | DENTRO | #C8690A |
| 20 | ALGOE | 0.89 | 0.26 | 0.5 | False | — |  |
| 22 | Tinicalm ELGINKGO LA ESCOB | 0.79 | 1.66 | 1.2 | True | — |  |
| 24 | Tinicalm |  | 0.89 | 0.5 | True | — |  |
| 26 | ESTaEMPEZANDOA BARRER | 0.87 | 1.13 | 1.0 | True | — |  |
| 28 | Tinicalm ENLA ZONA | 0.64 | 0.49 | 0.8 | False | — |  |
| 30 | LA BIMPOSETINA | 0.93 | 1.49 | 0.65 | True | BIMPOSETINA | #CD6C0A |
| 32 | ESTa | 1.0 | 0.39 | 0.5 | False | — |  |
| 33 | DE OXIGENO QUE LLEVABAANOS | 0.98 | 1.36 | 1.15 | True | OXIGENO, QUE, LLEVABAANOS | #CC6E0B |
| 35 | ASFIXIANDO ESA ZONA | 1.0 | 1.29 | 0.85 | True | ASFIXIANDO | #D06B08 |
| 37 | TU NERVIO AUDITIVO LLEVABA | 1.0 | 1.46 | 1.15 | True | AUDITIVO, LLEVABA | #D16D0A |
| 39 | Tinicalm |  | 0.16 | 0.5 | False | — |  |
| 41 | Tinicalm PRIMERALIVIOREALE | 0.68 | 1.63 | 1.5 | True | — |  |
| 43 | Tinicalm |  | 0.59 | 0.5 | True | — |  |
| 45 | SEMANA 4 | 1.0 | 2.96 | 0.5 | True | — |  |
| 47 | LO NOTAS | 1.0 | 0.96 | 0.5 | True | — |  |
| 48 | TE DAS CUENTA'DE | 0.97 | 1.13 | 0.65 | True | — |  |
| 50 | Tinicalm |  | 1.03 | 0.5 | True | — |  |
| 52 | Tinicalm | 0.62 | 0.56 | 0.5 | True | — |  |
| 54 | Tinicalm MENOSPRESION | 0.85 | 1.33 | 1.0 | True | MENOSPRESION | #E47508 |
| 56 | Tinicalm LA CABEZA MaSLIGE | 0.82 | 1.49 | 1.25 | True | — |  |
| 58 | ESA TENSI6N AL FINAL | 0.95 | 1.59 | 0.8 | True | TENSI6N, AL | #D26C08 |
| 60 | Tinicalm BAJANDOPORPRIMERA | 0.79 | 1.59 | 1.4 | True | Tinicalm, BAJANDOPORPRIMERA | #D66E07 |
| 62 | ALMOMENTO DE APAGAR | 0.97 | 0.89 | 0.85 | True | — |  |
| 64 | LA LUZ | 1.0 | 0.26 | 0.5 | False | — |  |
| 65 | SEMANA8 | 0.93 | 3.16 | 0.5 | True | — |  |
| 67 | nicalme |  | 0.86 | 0.5 | True | — |  |
| 69 | Tinicalm |  | 4.19 | 0.5 | True | — |  |
| 71 | TE DUERMES SIN RUIDO | 1.0 | 1.29 | 0.85 | True | DUERMES, SIN | #CA690A |
| 73 | EMBOTADA FUERA | 1.0 | 1.06 | 0.65 | True | EMBOTADA | #D36C08 |
| 75 | PORPRIMERA VEZ ENAn SO | 0.89 | 1.29 | 0.95 | True | VEZ, ENAn | #BC701E |
| 77 | Tinicalm |  | 1.43 | 0.5 | True | — |  |
| 79 | Tinicalm | 1.0 | 3.19 | 0.5 | True | — |  |
| 80 | byFloravance |  | 3.19 | 0.6 | True | — |  |
| 82 | Perdida Auditiva |  | 3.19 | 0.75 | True | — |  |
| 84 | Tinicalm PONTETINI CALM CA |  | 1.99 | 1.25 | True | — |  |
| 86 | Tinicalm |  | 1.33 | 0.5 | True | — |  |
| 88 | VASA NOTARLA DIFERENCIA | 0.91 | 1.33 | 1.05 | True | — |  |
| 90 | Tinicalm |  | 2.13 | 0.5 | True | — |  |
| 92 | Tinicalm DIRECTO POR LAPIE | 0.78 | 0.99 | 1.2 | False | — |  |
| 94 | Tinicalm GARANTiADE30DIAS | 0.63 | 1.89 | 1.1 | True | — |  |
| 96 | by Floravance |  | 1.29 | 0.6 | True | — |  |
| 97 | Perdida Auditivs |  | 1.39 | 0.75 | True | — |  |
| 99 | byFlonuonur |  | 0.89 | 0.55 | True | — |  |
| 101 | Tinicalm |  | 0.76 | 0.5 | True | — |  |
| 103 | by Floravance |  | 0.53 | 0.6 | False | — |  |
| 105 | ySeguro |  | 0.83 | 0.5 | True | — |  |
| 107 | by Flororonce |  | 2.56 | 0.6 | True | — |  |
| 109 | byFlorivaince |  | 2.79 | 0.65 | True | — |  |
| 111 | byFlonavanc |  | 2.09 | 0.55 | True | — |  |


## Límites

- se midió una muestra de 60 eventos de 113 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
