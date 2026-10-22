# Texto de la referencia · b37.mp4

- duración 58.13 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (58 con curva de entrada medible)
- datos reusados del caché: OCR propio (155 s, CPU); transcripción b37.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 2, 'fundido+sube+pop': 4, 'fundido+sube+escala': 5, 'sube+escala': 1, 'fundido+baja+pop': 4, 'sube+pop': 1, 'baja+pop': 2, 'corte': 5, 'fundido_corto': 6, 'entra_izq': 1, 'fundido+suma_palabras': 2, 'fundido+pop': 8, 'fundido+sube': 1, 'fundido+entra_der+escala': 2, 'fundido': 4, 'fundido+entra_izq+pop': 4, 'fundido+entra_izq': 1, 'fundido+escala': 2, 'fundido+entra_der+suma_palabras': 2, 'fundido+sube+suma_palabras': 1, 'fundido+baja+escala': 2}
- **easings**: {'lineal': 7, 'in_cubic': 15, 'in_out_cubic': 6, 'n/a (corte)': 5, 'back_out': 12, 'in_quad': 3, 'out_quad': 5, 'out_cubic': 5}
- **duración de entrada (cuadros)**: mediana 21 · rango 0-26
- **entrada − inicio de la palabra (ms)**: mediana -60 · rango -900…1187
- **relación con la cabeza**: {'bajo_el_cuello': 13, 'sin_cara': 43, 'sobre_el_cuello': 3, 'al_costado_de_la_cara': 1}
- **y del centro del texto (%)**: mediana 71.8
- **familia (1.ª opción sobre la tinta)**: {'RubikPixels-Regular': 1, 'DotGothic16-Regular': 1, 'Codystar-Regular': 1, 'Blaka-Regular': 1, 'KarlaTamilInclined-Bold': 1, 'Arbutus-Regular': 1}
- **lectura insuficiente**: 16
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': True, 'karaoke': None, 'y_centro': 0.723, 'h_letra': 0.027}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | MENOPAUSIA Clptuias de vit | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+pop | 15 |
| 1 | USTEDESMEPREGUNTARON1O00 V | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | sale_arriba+escala | 17 |
| 3 | MENOPAUSIA Clpsuias de vit | 1.107 | fundido+sube+pop | 23 | lineal (0.186) | 0.2 | 1.07 | 73.0 | 4.0 | seco | fundido+sale_abajo+pop | 21 |
| 5 | MENOPAUSIA Clpsuias devita | 2.14 | fundido+sube+escala | 9 | in_cubic (0.13) | 0.24 | 0.561 | 95.0 | 1.7 |  | fundido | 5 |
| 7 | CAPSULAS ADELGAZANTES MENO | 4.073 | sube+escala | 24 | in_cubic (0.427) | 0.7 | 0.94 | 55.0 | 0.0 | seco | fundido+sale_arriba+pop | 22 |
| 9 | Reduce Mejora | 4.073 | fundido+baja+pop | 24 | in_cubic (0.934) | 0.61 | 0.95 | -19.0 | 0.0 | seco | fundido+sale_arriba+escala | 22 |
| 11 | ESTO | 4.207 | sube+pop | 20 | lineal (0.319) | 0.67 | 1.115 | 37.0 | 0.0 | seco | pop | 7 |
| 13 | Regula Activa | 4.74 | fundido+sube+pop | 19 | in_cubic (0.208) | 0.2 | 1.813 | 158.0 | -10.0 |  | fundido+sale_abajo+escala | 16 |
| 15 | BUENO ACA | 6.34 | baja+pop | 14 | in_out_cubic (0.184) | 0.73 | 2.541 | -73.0 | 2.0 |  | fundido+sale_abajo+pop | 4 |
| 17 | BIENSINGOLPESYSELLADO | 7.973 | fundido+sube+pop | 25 | in_cubic (0.671) | 0.56 | 0.317 | 23.0 | -4.0 |  | fundido+pop | 18 |
| 19 | MENOPAUSIA Capsulas de vit | 10.34 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_abajo+escala | 12 |
| 21 | Control de antojos* Aument | 10.34 | fundido_corto | 8 | back_out (0.194) | 0.98 | 1.024 | 5.0 | -2.0 | seco | fundido+sale_arriba+escala | 24 |
| 23 | 60 capsulas veganas. | 10.34 | fundido_corto | 8 | back_out (0.193) | 0.97 | 1.017 | -4.0 | -2.0 | seco | corte | 2 |
| 25 | SEVEPREMIUM | 13.007 | baja+pop | 26 | in_quad (0.306) | 0.72 | 4.294 | -58.0 | -4.0 | seco | fundido+pop | 24 |
| 27 | MENOPAUSIA | 16.14 | entra_izq | 22 | lineal (0.157) | 0.7 | 0.995 | -1.0 | -16.0 | seco | sale_abajo+escala | 14 |
| 29 | BASTANTEBIEN | 17.107 | fundido+baja+pop | 22 | in_cubic (0.144) | 0.25 | 1.048 | -67.0 | 4.0 | seco | escala | 8 |
| 31 | CAPSULAS ADELGAZANTES MENO | 18.707 | fundido_corto | 14 | back_out (0.218) | 0.83 | 1.013 | -11.0 | 0.0 | seco | fundido+sale_abajo+escala | 24 |
| 33 | Sofogos | 18.707 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | fundido | 20 |
| 35 | 50clpawy | 18.707 | fundido_corto | 18 | back_out (0.248) | 0.97 | 1.0 | 0.0 | 0.0 | seco | fundido+pierde_palabras | 21 |
| 37 | Retiva | 19.507 | fundido+suma_palabras | 26 | out_quad (0.112) | 0.16 | 0.993 | 0.9 | -11.0 |  | fundido | 10 |
| 39 | FORMULADOPARAMUJERES | 20.073 | fundido+pop | 24 | back_out (0.609) | 0.44 | 0.875 | 2.0 | -8.0 | seco | pop | 10 |
| 41 | Mejora | 20.507 | fundido+sube | 23 | out_cubic (0.222) | 0.27 | 0.921 | 19.0 | -6.0 |  | fundido | 15 |
| 43 | Agruila | 21.173 | fundido+entra_der+escala | 21 | in_cubic (0.117) | 0.19 | 0.696 | -21.0 | 66.0 |  | fundido+sale_arriba+pop | 23 |
| 45 | Rieciwa | 21.173 | fundido | 21 | out_quad (0.12) | 0.16 | 1.012 | -2.0 | 2.0 |  | fundido | 22 |
| 47 | Rerers Anorgiay Aejova | 21.04 | fundido+pop | 25 | in_cubic (0.27) | 0.17 | 1.056 | -2.0 | 0.0 |  | fundido+escala | 22 |
| 49 | REACTIVAELMETABOLISMO | 22.173 | fundido+entra_izq+pop | 20 | back_out (0.148) | 0.26 | 1.053 | 2.0 | -85.0 |  | sale_abajo+pop | 19 |
| 51 | APOYA LA ELIMINACIONDEGRAS | 23.573 | fundido+entra_izq | 23 | in_cubic (0.162) | 0.15 | 0.994 | 1.1 | -34.0 |  | fundido | 7 |
| 53 | ACATE | 25.773 | fundido+pop | 18 | back_out (1.09) | 0.53 | 0.812 | -3.0 | -4.0 |  | sale_arriba+escala | 1 |
| 55 | ADENTRO CALCIO | 26.54 | fundido+baja+pop | 19 | in_cubic (0.184) | 0.2 | 1.785 | -56.0 | 5.4 |  | sale_arriba+escala | 1 |
| 57 | MACAYREISHI | 30.54 | fundido | 22 | out_cubic (0.191) | 0.26 | 1.0 | 0.0 | 12.0 | seco | fundido+sale_arriba+pop | 15 |
| 59 | TODONATURAL | 31.573 | fundido+baja+pop | 24 | out_cubic (0.091) | 0.6 | 5.118 | -42.0 | 4.0 | seco | corte | 1 |
| 61 | SE TOMA UNA CAPSULAPOR DIA | 33.473 | fundido+entra_der+escala | 25 | out_cubic (0.294) | 0.34 | 0.63 | -8.7 | 52.6 |  | fundido+sale_arriba+pop | 21 |
| 63 | ASIBE | 35.54 | fundido+pop | 23 | in_out_cubic (0.439) | 0.19 | 0.789 | 0.0 | 0.0 |  | fundido+escala | 21 |
| 65 | MENOPAUSIA | 37.207 | fundido+escala | 20 | in_cubic (3.786) | 0.3 | 0.946 | 11.5 | -0.9 |  | fundido | 15 |
| 67 | QUEESLA | 38.14 | fundido+entra_izq+pop | 18 | lineal (0.177) | 0.26 | 0.944 | -2.3 | -20.0 |  | fundido+sale_abajo+pop | 16 |
| 69 | MeNcgausia menicional | 39.073 | fundido+suma_palabras | 13 | lineal (0.086) | 0.18 | 0.974 | -6.3 | 2.0 |  | fundido+sale_abajo+pop | 20 |
| 71 | Reduia ho Hom | 39.04 | fundido | 9 | out_quad (0.106) | 0.29 | 0.995 | 1.0 | 0.0 |  | fundido+sale_abajo+escala | 16 |
| 73 | Reduce | 39.107 | fundido+entra_der+suma_palabras | 22 | in_cubic (0.341) | 0.15 | 1.007 | 0.9 | 16.2 |  | sale_izq | 22 |
| 75 | Reguie tto Hormonas | 39.607 | fundido+entra_der+suma_palabras | 22 | out_quad (0.212) | 0.15 | 1.016 | 1.1 | 26.0 |  | sale_arriba+pop | 22 |
| 77 | ausia jeuc | 39.973 | fundido+escala | 24 | in_out_cubic (0.171) | 0.16 | 0.83 | -4.9 | 0.0 |  | fundido | 16 |
| 79 | MENOPAUSIA Capediae dsvege | 40.573 | fundido+sube+escala | 23 | in_out_cubic (0.17) | 0.18 | 0.723 | 62.0 | -6.8 |  | fundido+sale_izq+pierde_palabras | 24 |
| 81 | Equil Gres Canfi Anine | 40.507 | fundido+pop | 25 | out_cubic (0.094) | 0.26 | 0.983 | 10.5 | -2.0 |  | fundido+pop | 23 |
| 83 | Ingredientes Objetivo Equi | 41.007 | fundido+sube+suma_palabras | 25 | in_quad (0.165) | 0.17 | 0.927 | 24.0 | -16.0 |  | fundido+sale_arriba+escala | 7 |
| 85 | PASARON | 42.24 | fundido | 17 | lineal (0.179) | 0.2 | 1.008 | -1.0 | -2.0 |  | fundido+pop | 21 |
| 87 | PASARONELSEGUIMIENTOYTODO | 42.64 | fundido+entra_izq+pop | 21 | lineal (0.193) | 0.16 | 1.062 | -1.0 | -16.0 |  | fundido+sale_der+pop | 21 |
| 89 | MENOPAUSIA | 45.173 | fundido+baja+escala | 21 | out_quad (0.164) | 0.21 | 0.774 | -38.0 | -19.5 |  | fundido+escala | 20 |
| 91 | DEVOLUCIONDELAPLATA | 46.607 | fundido+sube+escala | 21 | in_cubic (0.165) | 0.19 | 0.187 | 74.0 | -2.0 |  | sale_arriba+pop | 16 |
| 93 | YLO PAGUEEN | 48.807 | corte | 1 | n/a (corte) (None) | 0.93 | 0.968 | -3.0 | 0.0 |  | pop | 16 |
| 95 | CUOTAS | 48.94 | fundido+pop | 13 | back_out (0.398) | 0.57 | 0.824 | -1.0 | 2.0 |  | fundido | 13 |
| 97 | CAPSULAS ADELGAZANTES MENO | 49.84 | fundido+sube+pop | 16 | in_cubic (0.221) | 0.28 | 1.136 | 27.0 | 2.0 | seco | fundido+sale_abajo+escala | 13 |
| 99 | PAGO | 50.84 | corte | 0 | n/a (corte) (None) | 0.95 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba+escala | 8 |
| 101 | CAPSULAS AOEGUANTSI | 50.473 | fundido+sube+escala | 26 | back_out (0.159) | 0.23 | 0.857 | 26.1 | -8.0 |  | fundido+sale_izq | 23 |
| 103 | Meab | 50.507 | fundido+pop | 26 | in_cubic (0.167) | 0.16 | 1.083 | -12.0 | 2.0 |  | fundido+pierde_palabras | 22 |
| 105 | MENOPAUSIA | 51.807 | fundido_corto | 14 | back_out (0.259) | 0.96 | 0.993 | -1.0 | 8.0 | seco | fundido+sale_der | 17 |
| 107 | ENUNASSEMANASLESCUENTOCOMO | 52.007 | fundido+entra_izq+pop | 26 | in_quad (0.199) | 0.16 | 1.0 | 0.0 | -38.0 |  | fundido+sale_der+pop | 24 |
| 109 | MENOPAUSIA Capsulas de vit | 53.807 | fundido_corto | 7 | back_out (0.175) | 0.9 | 1.0 | 2.0 | 0.0 | seco | corte | 0 |
| 111 | 60 capsulas veganas. Suplu | 53.807 | corte | 0 | n/a (corte) (None) | 0.94 | 1.004 | -1.0 | 0.0 | seco | corte | 0 |
| 113 | MENOPAUSIA | 54.54 | fundido+baja+escala | 24 | back_out (0.18) | 0.22 | 0.708 | -25.0 | 2.0 |  | fundido+sale_abajo+escala | 22 |
| 115 | CONT | 54.673 | fundido+sube+escala | 21 | in_out_cubic (0.209) | 0.15 | 0.44 | 59.0 | -9.8 |  | corte | 1 |
| 117 | CONTENIDO NETO. | 55.04 | fundido+pop | 25 | in_out_cubic (0.236) | 0.3 | 1.057 | 5.5 | -14.0 |  | fundido_corto | 15 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | MENOPAUSIA Clptuias de vit | 0.0 | 1.233 | 1.23 | — |  |  |  |
| 1 | USTEDESMEPREGUNTARON1O00 V | 0.0 | 1.767 | 1.77 | Ustedes me preguntaron | 0 | 527 | 0.0 |
| 3 | MENOPAUSIA Clpsuias de vit | 1.107 | 2.4 | 1.29 | — |  |  | 1.11 |
| 5 | MENOPAUSIA Clpsuias devita | 2.14 | 2.867 | 0.73 | — |  |  | 1.03 |
| 7 | CAPSULAS ADELGAZANTES MENO | 4.073 | 4.967 | 0.89 | — |  |  | 1.93 |
| 9 | Reduce Mejora | 4.073 | 4.967 | 0.89 | — |  |  | 0.0 |
| 11 | ESTO | 4.207 | 4.433 | 0.23 | Esto | -213 | -147 | 0.13 |
| 13 | Regula Activa | 4.74 | 5.5 | 0.76 | — |  |  | 0.53 |
| 15 | BUENO ACA | 6.34 | 6.367 | 0.03 | Bueno, acá | 20 | -393 | 1.6 |
| 17 | BIENSINGOLPESYSELLADO | 7.973 | 10.3 | 2.33 | — |  |  | 1.63 |
| 19 | MENOPAUSIA Capsulas de vit | 10.34 | 12.3 | 1.96 | — |  |  | 2.37 |
| 21 | Control de antojos* Aument | 10.34 | 12.0 | 1.66 | — |  |  | 0.0 |
| 23 | 60 capsulas veganas. | 10.34 | 12.033 | 1.69 | — |  |  | 0.0 |
| 25 | SEVEPREMIUM | 13.007 | 14.0 | 0.99 | ve premium. | -253 | 0 | 2.67 |
| 27 | MENOPAUSIA | 16.14 | 18.667 | 2.53 | — |  |  | 3.13 |
| 29 | BASTANTEBIEN | 17.107 | 18.133 | 1.03 | Bastante bien. | -193 | -27 | 0.97 |
| 31 | CAPSULAS ADELGAZANTES MENO | 18.707 | 21.5 | 2.79 | — |  |  | 1.6 |
| 33 | Sofogos | 18.707 | 19.967 | 1.26 | — |  |  | 0.0 |
| 35 | 50clpawy | 18.707 | 19.5 | 0.79 | — |  |  | 0.0 |
| 37 | Retiva | 19.507 | 20.1 | 0.59 | — |  |  | 0.8 |
| 39 | FORMULADOPARAMUJERES | 20.073 | 21.1 | 1.03 | formulado para | 53 | 260 | 0.57 |
| 41 | Mejora | 20.507 | 21.2 | 0.69 | muestra | 1187 | 1560 | 0.43 |
| 43 | Agruila | 21.173 | 21.967 | 0.79 | — |  |  | 0.67 |
| 45 | Rieciwa | 21.173 | 21.933 | 0.76 | — |  |  | 0.0 |
| 47 | Rerers Anorgiay Aejova | 21.04 | 21.933 | 0.89 | — |  |  | -0.13 |
| 49 | REACTIVAELMETABOLISMO | 22.173 | 22.9 | 0.73 | al metabolismo. | 73 | 60 | 1.13 |
| 51 | APOYA LA ELIMINACIONDEGRAS | 23.573 | 25.767 | 2.19 | la eliminación de grasa rebeld | -27 | 47 | 1.4 |
| 53 | ACATE | 25.773 | 25.767 | -0.01 | Acá te | -107 | -393 | 2.2 |
| 55 | ADENTRO CALCIO | 26.54 | 28.867 | 2.33 | adentro. Calcio, | -240 | 687 | 0.77 |
| 57 | MACAYREISHI | 30.54 | 31.767 | 1.23 | y reishi. | -420 | 247 | 4.0 |
| 59 | TODONATURAL | 31.573 | 31.733 | 0.16 | Todo natural, | -27 | -387 | 1.03 |
| 61 | SE TOMA UNA CAPSULAPOR DIA | 33.473 | 34.9 | 1.43 | Se toma una cápsula por día | 53 | 260 | 1.9 |
| 63 | ASIBE | 35.54 | 36.433 | 0.89 | Así | -520 | 233 | 2.07 |
| 65 | MENOPAUSIA | 37.207 | 39.0 | 1.79 | MENOARGENTINA | -473 | 640 | 1.67 |
| 67 | QUEESLA | 38.14 | 38.733 | 0.59 | que es | -900 | -407 | 0.93 |
| 69 | MeNcgausia menicional | 39.073 | 40.367 | 1.29 | — |  |  | 0.93 |
| 71 | Reduia ho Hom | 39.04 | 39.733 | 0.69 | — |  |  | -0.03 |
| 73 | Reduce | 39.107 | 43.467 | 4.36 | — |  |  | 0.07 |
| 75 | Reguie tto Hormonas | 39.607 | 43.467 | 3.86 | — |  |  | 0.5 |
| 77 | ausia jeuc | 39.973 | 40.733 | 0.76 | — |  |  | 0.37 |
| 79 | MENOPAUSIA Capediae dsvege | 40.573 | 43.5 | 2.93 | — |  |  | 0.6 |
| 81 | Equil Gres Canfi Anine | 40.507 | 41.467 | 0.96 | — |  |  | -0.07 |
| 83 | Ingredientes Objetivo Equi | 41.007 | 43.5 | 2.49 | — |  |  | 0.5 |
| 85 | PASARON | 42.24 | 42.9 | 0.66 | pasaron | -100 | 220 | 1.23 |
| 87 | PASARONELSEGUIMIENTOYTODO | 42.64 | 43.933 | 1.29 | el seguimiento | -40 | 513 | 0.4 |
| 89 | MENOPAUSIA | 45.173 | 48.0 | 2.83 | — |  |  | 2.53 |
| 91 | DEVOLUCIONDELAPLATA | 46.607 | 47.767 | 1.16 | devolución de | -273 | 387 | 1.43 |
| 93 | YLO PAGUEEN | 48.807 | 48.767 | -0.04 | lo pagué en | 687 | -33 | 2.2 |
| 95 | CUOTAS | 48.94 | 49.2 | 0.26 | cuotas | -60 | -80 | 0.13 |
| 97 | CAPSULAS ADELGAZANTES MENO | 49.84 | 51.767 | 1.93 | — |  |  | 0.9 |
| 99 | PAGO | 50.84 | 50.933 | 0.09 | Pago. | 580 | 413 | 1.0 |
| 101 | CAPSULAS AOEGUANTSI | 50.473 | 51.467 | 0.99 | — |  |  | -0.37 |
| 103 | Meab | 50.507 | 51.433 | 0.93 | — |  |  | 0.03 |
| 105 | MENOPAUSIA | 51.807 | 53.767 | 1.96 | — |  |  | 1.3 |
| 107 | ENUNASSEMANASLESCUENTOCOMO | 52.007 | 53.5 | 1.49 | — |  |  | 0.2 |
| 109 | MENOPAUSIA Capsulas de vit | 53.807 | 56.233 | 2.43 | — |  |  | 1.8 |
| 111 | 60 capsulas veganas. Suplu | 53.807 | 56.233 | 2.43 | — |  |  | 0.0 |
| 113 | MENOPAUSIA | 54.54 | 55.467 | 0.93 | — |  |  | 0.73 |
| 115 | CONT | 54.673 | 56.233 | 1.56 | — |  |  | 0.13 |
| 117 | CONTENIDO NETO. | 55.04 | 56.233 | 1.19 | — |  |  | 0.37 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-359 y 449-488
# transiciones detectadas con señal clara: 136
# n=136
# onset_ms (pico de cambio - inicio whisper de la palabra): media=11.0 mediana=0.0 min=-67 max=100
# height del pico (px), n=136: media=32.2 min=10 max=38 mediana=38.0
# width del pico (px), n=136: media=269.5 min=47 max=358 mediana=278.0
# duracion hasta asentar (ms desde el pico), n=90: media=112.2 min=67 max=300
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | MENOPAUSIA Clptuias de | 79.6 | 21.1 | 52 | 2 | bajo_el_cuello | 462 | 279 | 384 | 185 | 906 |
| 1 | USTEDESMEPREGUNTARON1O | 70.7 | 57.5 | 51 | 1 | bajo_el_cuello | 310 | 273 | 391 | 198 | 898 |
| 3 | MENOPAUSIA Clpsuias de | 88.6 | 24.0 | 59 | 2 | bajo_el_cuello | 461 | 273 | 289 | 202 | 739 |
| 5 | MENOPAUSIA Clpsuias de | 79.5 | 21.4 | 54 | 2 | bajo_el_cuello | 428 | 267 | 392 | 198 | 875 |
| 7 | CAPSULAS ADELGAZANTES  | 29.0 | 48.1 | 98 | 6 | sin_cara |  |  |  |  |  |
| 9 | Reduce Mejora | 51.1 | 20.8 | 123 | 2 | sin_cara |  |  |  |  |  |
| 11 | ESTO | 72.4 | 11.4 | 51 | 1 | sin_cara |  |  |  |  |  |
| 13 | Regula Activa | 22.4 | 23.3 | 109 | 2 | sin_cara |  |  |  |  |  |
| 15 | BUENO ACA | 72.1 | 25.6 | 63 | 1 | sin_cara |  |  |  |  |  |
| 17 | BIENSINGOLPESYSELLADO | 72.5 | 45.1 | 45 | 1 | bajo_el_cuello | 66 | 99 | 454 | 172 | 616 |
| 19 | MENOPAUSIA Capsulas de | 39.8 | 41.4 | 73 | 2 | sin_cara |  |  |  |  |  |
| 21 | Control de antojos* Au | 64.5 | 37.6 | 98 | 1 | sin_cara |  |  |  |  |  |
| 23 | 60 capsulas veganas. | 83.2 | 37.7 | 70 | 1 | sin_cara |  |  |  |  |  |
| 25 | SEVEPREMIUM | 72.8 | 31.4 | 48 | 1 | bajo_el_cuello | 371 | 201 | 459 | 185 | 917 |
| 27 | MENOPAUSIA | 50.5 | 19.2 | 105 | 1 | sobre_el_cuello | 0 | 176 | 403 | 156 | 824 |
| 29 | BASTANTEBIEN | 72.2 | 27.8 | 54 | 1 | bajo_el_cuello | 192 | 138 | 415 | 164 | 752 |
| 31 | CAPSULAS ADELGAZANTES  | 55.1 | 31.4 | 69 | 7 | sin_cara |  |  |  |  |  |
| 33 | Sofogos | 62.7 | 15.8 | 81 | 1 | sin_cara |  |  |  |  |  |
| 35 | 50clpawy | 82.0 | 15.0 | 90 | 1 | sin_cara |  |  |  |  |  |
| 37 | Retiva | 63.0 | 9.7 | 54 | 1 | sin_cara |  |  |  |  |  |
| 39 | FORMULADOPARAMUJERES | 72.5 | 42.8 | 47 | 1 | sin_cara |  |  |  |  |  |
| 41 | Mejora | 80.2 | 13.6 | 84 | 1 | sin_cara |  |  |  |  |  |
| 43 | Agruila | 60.9 | 12.5 | 60 | 1 | sin_cara |  |  |  |  |  |
| 45 | Rieciwa | 68.8 | 12.2 | 69 | 1 | sin_cara |  |  |  |  |  |
| 47 | Rerers Anorgiay Aejova | 80.2 | 16.4 | 74 | 3 | sin_cara |  |  |  |  |  |
| 49 | REACTIVAELMETABOLISMO | 72.5 | 57.2 | 42 | 1 | sin_cara |  |  |  |  |  |
| 51 | APOYA LA ELIMINACIONDE | 71.7 | 70.3 | 81 | 1 | sin_cara |  |  |  |  |  |
| 53 | ACATE | 72.0 | 16.4 | 69 | 1 | bajo_el_cuello | 168 | 132 | 425 | 142 | 741 |
| 55 | ADENTRO CALCIO | 72.4 | 37.1 | 50 | 1 | sin_cara |  |  |  |  |  |
| 57 | MACAYREISHI | 72.5 | 24.4 | 53 | 1 | sin_cara |  |  |  |  |  |
| 59 | TODONATURAL | 70.6 | 32.5 | 54 | 1 | bajo_el_cuello | 191 | 146 | 411 | 109 | 782 |
| 61 | SE TOMA UNA CAPSULAPOR | 72.2 | 57.6 | 61 | 1 | sin_cara |  |  |  |  |  |
| 63 | ASIBE | 72.2 | 14.7 | 66 | 1 | bajo_el_cuello | 341 | 156 | 433 | 54 | 908 |
| 65 | MENOPAUSIA | 43.0 | 16.7 | 81 | 1 | al_costado_de_la_cara | 137 | 205 | 416 | 111 | 926 |
| 67 | QUEESLA | 74.0 | 21.1 | 63 | 1 | bajo_el_cuello | 380 | 203 | 417 | 121 | 911 |
| 69 | MeNcgausia menicional | 23.0 | 15.6 | 62 | 2 | sin_cara |  |  |  |  |  |
| 71 | Reduia ho Hom | 40.2 | 11.1 | 42 | 2 | sin_cara |  |  |  |  |  |
| 73 | Reduce | 53.2 | 12.2 | 57 | 1 | sin_cara |  |  |  |  |  |
| 75 | Reguie tto Hormonas | 39.3 | 20.5 | 43 | 2 | sin_cara |  |  |  |  |  |
| 77 | ausia jeuc | 22.3 | 7.2 | 55 | 2 | sin_cara |  |  |  |  |  |
| 79 | MENOPAUSIA Capediae ds | 44.5 | 21.4 | 58 | 2 | sin_cara |  |  |  |  |  |
| 81 | Equil Gres Canfi Anine | 60.4 | 8.6 | 50 | 4 | sin_cara |  |  |  |  |  |
| 83 | Ingredientes Objetivo  | 59.4 | 25.3 | 52 | 5 | sin_cara |  |  |  |  |  |
| 85 | PASARON | 72.3 | 21.4 | 51 | 1 | sin_cara |  |  |  |  |  |
| 87 | PASARONELSEGUIMIENTOYT | 72.5 | 62.8 | 45 | 1 | sin_cara |  |  |  |  |  |
| 89 | MENOPAUSIA | 43.8 | 16.9 | 69 | 1 | sobre_el_cuello | 0 | 203 | 430 | 90 | 930 |
| 91 | DEVOLUCIONDELAPLATA | 72.2 | 40.7 | 56 | 1 | bajo_el_cuello | 351 | 216 | 430 | 135 | 914 |
| 93 | YLO PAGUEEN | 72.3 | 30.3 | 54 | 1 | sin_cara |  |  |  |  |  |
| 95 | CUOTAS | 70.7 | 18.1 | 45 | 1 | sin_cara |  |  |  |  |  |
| 97 | CAPSULAS ADELGAZANTES  | 61.7 | 18.6 | 49 | 3 | sin_cara |  |  |  |  |  |
| 99 | PAGO | 74.3 | 13.3 | 57 | 1 | sin_cara |  |  |  |  |  |
| 101 | CAPSULAS AOEGUANTSI | 55.7 | 12.5 | 50 | 2 | sin_cara |  |  |  |  |  |
| 103 | Meab | 95.4 | 10.5 | 111 | 1 | sin_cara |  |  |  |  |  |
| 105 | MENOPAUSIA | 43.7 | 16.8 | 51 | 1 | sobre_el_cuello | 0 | 206 | 412 | 114 | 925 |
| 107 | ENUNASSEMANASLESCUENTO | 72.5 | 62.8 | 47 | 1 | bajo_el_cuello | 381 | 204 | 428 | 107 | 933 |
| 109 | MENOPAUSIA Capsulas de | 36.3 | 46.1 | 82 | 2 | sin_cara |  |  |  |  |  |
| 111 | 60 capsulas veganas. S | 79.1 | 33.6 | 60 | 2 | sin_cara |  |  |  |  |  |
| 113 | MENOPAUSIA | 34.1 | 45.8 | 81 | 1 | sin_cara |  |  |  |  |  |
| 115 | CONT | 77.8 | 4.4 | 30 | 1 | sin_cara |  |  |  |  |  |
| 117 | CONTENIDO NETO. | 84.4 | 26.3 | 39 | 1 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «MENOPAUSIA Clptuias de vitaminas» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('RubikPixels-Regular', 0.606), ('Silkscreen-Regular', 0.19), ('LibreBarcode128Text-Regular', 0.101)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.85), ('Redacted-Regular', 0.122), ('ZillaSlabHighlight-Bold', 0.02)]`
- estilo_letra: `oscura`
- color_letra: `#4A413D`
- trazo_rel_alto_letra: `0.109`
- contorno_oscuro_px: `0`
- contorno_color: `#C7BDBC`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#B193E7', 'desvio': 30.5}`
- mayusculas: `False`

### #19 · «MENOPAUSIA Capsulas de vitaminas» · t=10.9
![19](recortes/ev19_10.90.png)

- familia_tinta: `[('DotGothic16-Regular', 0.29), ('RubikGemstones-Regular', 0.13), ('Flavors-Regular', 0.09)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.893), ('ZillaSlabHighlight-Bold', 0.096), ('Redacted-Regular', 0.011)]`
- estilo_letra: `clara`
- color_letra: `#E0CEED`
- trazo_rel_alto_letra: `0.108`
- contorno_oscuro_px: `3`
- contorno_color: `#B29DC9`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#9C82BF', 'desvio': 22.1}`
- mayusculas: `False`
- interlinea_rel: `1.34`
- tamano_renglones: `[0.0344, 0.0312]`

### #37 · «Retiva» · t=20.4
![37](recortes/ev37_20.40.png)

- familia_tinta: `[('Codystar-Regular', 0.621), ('Codystar-Light', 0.279), ('GiveYouGlory', 0.005)]`
- familia_tal_cual: `[('Redacted-Regular', 0.82), ('ZillaSlabHighlight-Regular', 0.142), ('ZillaSlabHighlight-Bold', 0.016)]`
- estilo_letra: `oscura`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#9A89A6', 'contraste': None, 'oscurece_anillo_1a6px': [-2.0, 5.0, 0.0, 0.0, 0.0, 0.0], 'sombra_corrida_px': [1.9, -1.8], 'alto_tinta_px': 17, 'ancho_tinta_px': 45}`

### #57 · «MACAYREISHI» · t=31.4
![57](recortes/ev57_31.40.png)

- familia_tinta: `[('Blaka-Regular', 0.25), ('HanaleiFill-Regular', 0.23), ('BlakaInk-Regular', 0.079)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.522), ('ZillaSlabHighlight-Regular', 0.412), ('Redacted-Regular', 0.059)]`
- estilo_letra: `clara`
- color_letra: `#FFEFFF`
- trazo_rel_alto_letra: `0.146`
- contorno_oscuro_px: `6`
- contorno_color: `#9B7EC8`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#8B67CA', 'desvio': 11.7}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#F5E4FF', 'contraste': 1.12, 'oscurece_anillo_1a6px': [-3.3, 3.7, 0.0, 0.0, 0.0, 0.0], 'sombra_corrida_px': [3.1, 6.0], 'alto_tinta_px': 11, 'ancho_tinta_px': 92}`

### #77 · «ausia jeuc» · t=40.9
![77](recortes/ev77_40.90.png)

- familia_tinta: `[('KarlaTamilInclined-Bold', 0.005), ('BarlowCondensed-MediumItalic', 0.005), ('AdobeBlank-Regular', 0.003)]`
- familia_tal_cual: `[('Redacted-Regular', 0.818), ('KarlaTamilUpright-Regular', 0.076), ('FlowBlock-Regular', 0.035)]`
- estilo_letra: `oscura`
- mayusculas: `False`
- interlinea_rel: `1.08`
- tamano_renglones: `[0.0265, 0.0282]`

### #95 · «CUOTAS» · t=49.4
![95](recortes/ev95_49.40.png)

- familia_tinta: `[('Arbutus-Regular', 0.16), ('Arvo-Bold', 0.157), ('RubikGemstones-Regular', 0.091)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.908), ('ZillaSlabHighlight-Regular', 0.071), ('Redacted-Regular', 0.02)]`
- estilo_letra: `clara`
- color_letra: `#FFF2FF`
- trazo_rel_alto_letra: `0.161`
- contorno_oscuro_px: `6`
- contorno_color: `#A388DC`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#A081E3', 'desvio': 4.1}`
- mayusculas: `True`
- medida_casa: `{'positivo': False, 'color': '#AB93DE', 'contraste': None, 'oscurece_anillo_1a6px': [7.0, -2.3, -0.7, 0.0, 1.0, 0.0], 'sombra_corrida_px': None, 'alto_tinta_px': 11, 'ancho_tinta_px': 70}`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | MENOPAUSIA Clptuias de vit |  | 1.23 | 1.45 | False | — |  |
| 1 | USTEDESMEPREGUNTARON1O00 V | 0.77 | 1.77 | 1.3 | True | — |  |
| 3 | MENOPAUSIA Clpsuias de vit |  | 1.29 | 1.45 | False | — |  |
| 5 | MENOPAUSIA Clpsuias devita |  | 0.73 | 1.45 | False | — |  |
| 7 | CAPSULAS ADELGAZANTES MENO |  | 0.89 | 2.9 | False | — |  |
| 9 | Reduce Mejora |  | 0.89 | 0.6 | True | — |  |
| 11 | ESTO | 1.0 | 0.23 | 0.5 | False | — |  |
| 13 | Regula Activa |  | 0.76 | 0.6 | True | — |  |
| 15 | BUENO ACA | 1.0 | 0.03 | 0.5 | False | — |  |
| 17 | BIENSINGOLPESYSELLADO |  | 2.33 | 1.05 | True | — |  |
| 19 | MENOPAUSIA Capsulas de vit |  | 1.96 | 1.45 | True | — |  |
| 21 | Control de antojos* Aument |  | 1.66 | 1.6 | True | — |  |
| 23 | 60 capsulas veganas. |  | 1.69 | 0.75 | True | — |  |
| 25 | SEVEPREMIUM | 0.86 | 0.99 | 0.55 | True | — |  |
| 27 | MENOPAUSIA |  | 2.53 | 0.5 | True | — |  |
| 29 | BASTANTEBIEN | 0.96 | 1.03 | 0.6 | True | — |  |
| 31 | CAPSULAS ADELGAZANTES MENO |  | 2.79 | 4.1 | False | — |  |
| 33 | Sofogos |  | 1.26 | 0.5 | True | — |  |
| 35 | 50clpawy |  | 0.79 | 0.5 | True | — |  |
| 37 | Retiva |  | 0.59 | 0.5 | True | — |  |
| 39 | FORMULADOPARAMUJERES | 0.76 | 1.03 | 1.0 | True | — |  |
| 41 | Mejora | 0.62 | 0.69 | 0.5 | True | — |  |
| 43 | Agruila |  | 0.79 | 0.5 | True | — |  |
| 45 | Rieciwa |  | 0.76 | 0.5 | True | — |  |
| 47 | Rerers Anorgiay Aejova |  | 0.89 | 1.0 | False | — |  |
| 49 | REACTIVAELMETABOLISMO | 0.74 | 0.73 | 1.05 | False | — |  |
| 51 | APOYA LA ELIMINACIONDEGRAS | 0.88 | 2.19 | 1.6 | True | LA, ELIMINACIONDEGRASA | #926BCE |
| 53 | ACATE | 0.91 | -0.01 | 0.5 | False | — |  |
| 55 | ADENTRO CALCIO | 1.0 | 2.33 | 0.65 | True | ADENTRO | #916ED5 |
| 57 | MACAYREISHI | 0.74 | 1.23 | 0.55 | True | — |  |
| 59 | TODONATURAL | 0.96 | 0.16 | 0.55 | False | — |  |
| 61 | SE TOMA UNA CAPSULAPOR DIA | 0.98 | 1.43 | 1.1 | True | — |  |
| 63 | ASIBE | 0.75 | 0.89 | 0.5 | True | — |  |
| 65 | MENOPAUSIA | 0.61 | 1.79 | 0.5 | True | — |  |
| 67 | QUEESLA | 0.77 | 0.59 | 0.5 | True | — |  |
| 69 | MeNcgausia menicional |  | 1.29 | 1.0 | True | — |  |
| 71 | Reduia ho Hom |  | 0.69 | 0.55 | True | — |  |
| 73 | Reduce |  | 4.36 | 0.5 | True | — |  |
| 75 | Reguie tto Hormonas |  | 3.86 | 0.85 | True | — |  |
| 77 | ausia jeuc |  | 0.76 | 0.5 | True | — |  |
| 79 | MENOPAUSIA Capediae dsvege |  | 2.93 | 1.45 | True | — |  |
| 81 | Equil Gres Canfi Anine |  | 0.96 | 0.95 | True | — |  |
| 83 | Ingredientes Objetivo Equi |  | 2.49 | 4.2 | False | — |  |
| 85 | PASARON | 1.0 | 0.66 | 0.5 | True | — |  |
| 87 | PASARONELSEGUIMIENTOYTODO | 0.67 | 1.29 | 1.25 | True | — |  |
| 89 | MENOPAUSIA |  | 2.83 | 0.5 | True | — |  |
| 91 | DEVOLUCIONDELAPLATA | 0.75 | 1.16 | 0.95 | True | — |  |
| 93 | YLO PAGUEEN | 0.91 | -0.04 | 0.5 | False | — |  |
| 95 | CUOTAS | 1.0 | 0.26 | 0.5 | False | — |  |
| 97 | CAPSULAS ADELGAZANTES MENO |  | 1.93 | 1.55 | True | — |  |
| 99 | PAGO | 1.0 | 0.09 | 0.5 | False | — |  |
| 101 | CAPSULAS AOEGUANTSI |  | 0.99 | 0.9 | True | — |  |
| 103 | Meab |  | 0.93 | 0.5 | True | — |  |
| 105 | MENOPAUSIA |  | 1.96 | 0.5 | True | — |  |
| 107 | ENUNASSEMANASLESCUENTOCOMO |  | 1.49 | 1.3 | True | — |  |
| 109 | MENOPAUSIA Capsulas de vit |  | 2.43 | 1.45 | True | — |  |
| 111 | 60 capsulas veganas. Suplu |  | 2.43 | 2.45 | False | — |  |
| 113 | MENOPAUSIA |  | 0.93 | 0.5 | True | — |  |
| 115 | CONT |  | 1.56 | 0.5 | True | — |  |
| 117 | CONTENIDO NETO. |  | 1.19 | 0.65 | True | — |  |


## Límites

- se midió una muestra de 60 eventos de 119 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
