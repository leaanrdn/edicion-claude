# Texto de la referencia · jj7.mp4

- duración 30.0 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 44 eventos de texto (40 con curva de entrada medible)
- datos reusados del caché: OCR propio (48 s, CPU); transcripción jj7.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 4, 'fundido+escala': 2, 'fundido+entra_izq+pop': 1, 'fundido+entra_der+escala': 1, 'fundido+baja+pop': 5, 'fundido+sube+pop': 2, 'fundido': 4, 'fundido_corto': 3, 'baja+pop': 1, 'suma_palabras': 1, 'fundido+sube+escala': 8, 'fundido+pop': 4, 'corte': 5, 'fundido+baja+escala': 1, 'baja+escala': 1, 'sube+escala': 1}
- **easings**: {'out_quad': 6, 'in_cubic': 11, 'out_cubic': 4, 'back_out': 6, 'lineal': 3, 'n/a (corte)': 5, 'in_out_cubic': 4, 'in_quad': 1}
- **duración de entrada (cuadros)**: mediana 13 · rango 0-26
- **entrada − inicio de la palabra (ms)**: —
- **relación con la cabeza**: {'al_costado_de_la_cara': 1, 'sobre_el_cuello': 6, 'bajo_el_cuello': 7, 'sin_cara': 27, 'SOBRE_LA_CARA': 2, 'arriba_de_la_cabeza': 1}
- **y del centro del texto (%)**: mediana 56.4
- **familia (1.ª opción sobre la tinta)**: {'Codystar-Light': 2, 'Redacted-Regular': 2, 'KarlaTamilInclined-Bold': 2}
- **lectura insuficiente**: 7
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.43, 'h_letra': 0.0459}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | EarAnaton | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+sale_abajo+pop | 7 |
| 1 | Tirea la basuratodo lo que | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido_corto | 15 |
| 2 | Tirealabasuratodo ppdpqpsn | 1.973 | fundido+escala | 20 | out_quad (0.155) | 0.35 | 1.016 | 3.9 | -9.1 |  | fundido+sale_der+pierde_palabras | 15 |
| 3 | Tinicmi tinnitus | 1.973 | fundido+entra_izq+pop | 26 | in_cubic (0.756) | 0.2 | 1.024 | 0.0 | -20.0 |  | fundido+sale_arriba | 20 |
| 4 | Tinicalm | 3.173 | fundido+entra_der+escala | 20 | in_cubic (0.28) | 0.18 | 1.006 | -8.5 | 18.0 |  | fundido+sale_der | 22 |
| 5 | Tinicalm | 3.573 | fundido+baja+pop | 23 | out_quad (0.124) | 0.27 | 1.434 | -69.2 | 11.0 |  | fundido_corto | 17 |
| 6 | byFloravance | 3.473 | fundido+sube+pop | 26 | out_cubic (0.198) | 0.21 | 0.601 | 56.1 | -6.0 |  | fundido_corto | 10 |
| 7 | Puiala | 4.007 | fundido | 25 | in_cubic (0.233) | 0.16 | 0.997 | 5.3 | 0.0 |  | sale_abajo+pop | 17 |
| 8 | Dorce Cio Oudo | 3.973 | fundido | 25 | out_cubic (0.174) | 0.15 | 1.0 | 0.0 | 0.0 |  | sale_abajo+pop | 17 |
| 9 | Aplicacion transdermica | 4.807 | fundido_corto | 13 | back_out (0.227) | 0.98 | 1.0 | 0.0 | 5.4 | seco | fundido_corto | 16 |
| 10 | Actua directamente en elne | 7.973 | baja+pop | 6 | in_cubic (0.218) | 1.0 | 1.108 | -27.6 | 0.0 | seco | corte | 0 |
| 11 | Te imaginas todas tus noch | 11.14 | fundido_corto | 7 | back_out (0.189) | 1.01 | 1.019 | 6.0 | 0.0 | seco | corte | 0 |
| 12 | VOLVERAESCUCHAREL SILENCIO | 14.307 | suma_palabras | 12 | back_out (0.213) | 0.94 | 1.004 | -2.9 | -2.0 | seco | sale_izq+pop | 15 |
| 13 | Tinicalm | 18.14 | fundido | 22 | out_quad (0.139) | 0.17 | 1.0 | 12.0 | -12.0 |  | fundido+sale_arriba | 21 |
| 14 | eytlororune | 18.073 | fundido | 23 | out_quad (0.125) | 0.15 | 0.973 | 11.0 | 0.0 |  | fundido | 16 |
| 15 | Hazclick en el boton de MA | 18.373 | fundido_corto | 13 | back_out (0.226) | 0.98 | 0.977 | 6.0 | 0.0 | seco | corte | 0 |
| 16 | Tinicalm | 19.84 | fundido+sube+escala | 16 | lineal (0.049) | 0.22 | 0.477 | 92.0 | 10.0 |  | fundido_corto | 19 |
| 17 | Tinicalm | 20.04 | fundido+sube+pop | 25 | out_cubic (0.132) | 0.34 | 0.648 | 46.0 | -36.0 |  | fundido | 23 |
| 18 | uylic2iean | 20.673 | fundido+pop | 21 | in_cubic (0.074) | 0.2 | 1.103 | -12.0 | 0.0 |  | fundido+sale_abajo+escala | 22 |
| 19 | tylnzoruae | 21.04 | fundido+pop | 25 | in_cubic (0.164) | 0.2 | 1.024 | -10.3 | 2.0 |  | fundido+pop | 20 |
| 20 | y consigue el tuyo | 20.973 | fundido+baja+pop | 10 | in_cubic (0.183) | 0.52 | 1.124 | -18.2 | -10.0 |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 21 | tyFbaordey | 21.507 | fundido+pop | 26 | back_out (0.559) | 0.19 | 0.926 | 3.9 | 0.0 |  | corte | 0 |
| 22 | Tinicalm | 22.44 | corte | 0 | n/a (corte) (None) | 1.0 | 0.994 | 1.0 | 0.0 | seco | fundido+sale_arriba+escala | 5 |
| 23 | byFloravance | 22.44 | corte | 0 | n/a (corte) (None) | 1.0 | 0.998 | -0.2 | 0.0 | seco | fundido+sale_arriba+pop | 6 |
| 24 | Perdida Auditiva | 22.44 | corte | 0 | n/a (corte) (None) | 0.99 | 0.986 | 1.0 | 0.0 | seco | fundido+sale_arriba+pop | 6 |
| 25 | Efectivo ySeguro | 22.44 | corte | 0 | n/a (corte) (None) | 0.99 | 1.022 | 2.9 | 0.0 | seco | fundido+sale_arriba+pop | 6 |
| 26 | neIIn | 22.973 | fundido+baja+pop | 12 | in_cubic (1.317) | 0.21 | 0.346 | -17.0 | 2.0 | seco | fundido+pop | 17 |
| 27 | Recupera | 23.04 | fundido+sube+escala | 24 | in_out_cubic (0.185) | 0.19 | 0.353 | 99.1 | -4.0 |  | fundido | 21 |
| 28 | tu silencio | 23.007 | fundido+sube+escala | 24 | in_quad (0.18) | 0.24 | 0.259 | 116.0 | 0.0 |  | fundido | 21 |
| 29 | Recupera silencio | 24.373 | fundido+baja+escala | 14 | in_out_cubic (0.124) | 0.2 | 0.604 | -158.0 | 9.0 |  | fundido+sale_arriba+pop | 16 |
| 30 | Garantia de30 dias | 24.773 | baja+escala | 14 | in_cubic (0.343) | 0.96 | 0.583 | -76.2 | -4.0 | seco | corte | 0 |
| 31 | Garantia de30 dias Compra  | 25.24 | corte | 0 | n/a (corte) (None) | 0.99 | 0.977 | 1.0 | 0.0 | seco | fin del video |  |
| 32 | Envio gratis | 26.007 | sube+escala | 11 | in_cubic (0.244) | 1.18 | 0.221 | 52.0 | -32.0 | zoom | fundido+sale_arriba+escala | 16 |
| 33 | Tinicalm | 26.373 | fundido+sube+escala | 8 | lineal (0.073) | 0.25 | 0.497 | 66.0 | 0.8 |  | fin del video |  |
| 34 | byFloravance | 26.34 | fundido+sube+escala | 9 | in_out_cubic (0.081) | 0.3 | 0.373 | 86.0 | 0.0 |  | fin del video |  |
| 35 | Recupera silencio | 26.507 | fundido+sube+escala | 23 | out_quad (0.108) | 0.16 | 0.802 | 114.0 | -9.0 |  | fin del video |  |
| 36 | Perdida | 26.507 | fundido+sube+escala | 4 | in_cubic (0.076) | 0.25 | 0.822 | 32.6 | 0.0 |  | fin del video |  |
| 37 | Efectivo | 26.507 | fundido+sube+escala | 5 | in_out_cubic (0.078) | 0.16 | 0.5 | 37.0 | 0.0 |  | fin del video |  |
| 38 | cgutn | 26.473 | fundido+pop | 6 | back_out (0.479) | 0.16 | 1.157 | 12.0 | 0.8 |  | corte | 1 |
| 39 | Pidelo en Floravance.com | 26.473 | fundido+baja+pop | 12 | out_cubic (0.129) | 0.24 | 0.6 | -73.2 | 22.0 | seco | fundido+sale_abajo+escala | 13 |
| 40 | Haz clic en el boton de MA | 27.507 | fundido+escala | 6 | out_quad (0.149) | 0.15 | 0.895 | 8.0 | -8.0 |  | fin del video |  |
| 41 | Muditisi | 27.54 | fundido+baja+pop | 4 | lineal (0.329) | 0.43 | 1.128 | -40.0 | 0.0 | seco | fundido | 4 |
| 42 | Envio gratis Pidelo enFlor | 29.0 | no se aísla la letra (color) |  |  |  |  |  |  |  | fin del video |  |
| 43 | Muains | 29.5 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | fin del video |  |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | EarAnaton | 0.0 | 3.9 | 3.9 | — |  |  |  |
| 1 | Tirea la basuratodo lo que | 0.0 | 4.767 | 4.77 | — |  |  | 0.0 |
| 2 | Tirealabasuratodo ppdpqpsn | 1.973 | 2.7 | 0.73 | — |  |  | 1.97 |
| 3 | Tinicmi tinnitus | 1.973 | 3.433 | 1.46 | — |  |  | 0.0 |
| 4 | Tinicalm | 3.173 | 3.933 | 0.76 | — |  |  | 1.2 |
| 5 | Tinicalm | 3.573 | 4.767 | 1.19 | — |  |  | 0.4 |
| 6 | byFloravance | 3.473 | 4.767 | 1.29 | — |  |  | -0.1 |
| 7 | Puiala | 4.007 | 4.767 | 0.76 | — |  |  | 0.53 |
| 8 | Dorce Cio Oudo | 3.973 | 4.767 | 0.79 | — |  |  | -0.03 |
| 9 | Aplicacion transdermica | 4.807 | 7.933 | 3.13 | — |  |  | 0.83 |
| 10 | Actua directamente en elne | 7.973 | 11.1 | 3.13 | — |  |  | 3.17 |
| 11 | Te imaginas todas tus noch | 11.14 | 14.267 | 3.13 | — |  |  | 3.17 |
| 12 | VOLVERAESCUCHAREL SILENCIO | 14.307 | 18.333 | 4.03 | — |  |  | 3.17 |
| 13 | Tinicalm | 18.14 | 19.967 | 1.83 | — |  |  | 3.83 |
| 14 | eytlororune | 18.073 | 18.767 | 0.69 | — |  |  | -0.07 |
| 15 | Hazclick en el boton de MA | 18.373 | 22.4 | 4.03 | — |  |  | 0.3 |
| 16 | Tinicalm | 19.84 | 22.4 | 2.56 | — |  |  | 1.47 |
| 17 | Tinicalm | 20.04 | 21.0 | 0.96 | — |  |  | 0.2 |
| 18 | uylic2iean | 20.673 | 21.5 | 0.83 | — |  |  | 0.63 |
| 19 | tylnzoruae | 21.04 | 21.9 | 0.86 | — |  |  | 0.37 |
| 20 | y consigue el tuyo | 20.973 | 21.75 | 0.78 | — |  |  | -0.07 |
| 21 | tyFbaordey | 21.507 | 22.4 | 0.89 | — |  |  | 0.53 |
| 22 | Tinicalm | 22.44 | 26.467 | 4.03 | — |  |  | 0.93 |
| 23 | byFloravance | 22.44 | 26.5 | 4.06 | — |  |  | 0.0 |
| 24 | Perdida Auditiva | 22.44 | 26.5 | 4.06 | — |  |  | 0.0 |
| 25 | Efectivo ySeguro | 22.44 | 26.5 | 4.06 | — |  |  | 0.0 |
| 26 | neIIn | 22.973 | 23.467 | 0.49 | — |  |  | 0.53 |
| 27 | Recupera | 23.04 | 24.433 | 1.39 | — |  |  | 0.07 |
| 28 | tu silencio | 23.007 | 24.433 | 1.43 | — |  |  | -0.03 |
| 29 | Recupera silencio | 24.373 | 26.733 | 2.36 | — |  |  | 1.37 |
| 30 | Garantia de30 dias | 24.773 | 24.733 | -0.04 | — |  |  | 0.4 |
| 31 | Garantia de30 dias Compra  | 25.24 | 29.75 | 4.51 | — |  |  | 0.47 |
| 32 | Envio gratis | 26.007 | 26.5 | 0.49 | — |  |  | 0.77 |
| 33 | Tinicalm | 26.373 | 29.75 | 3.38 | — |  |  | 0.37 |
| 34 | byFloravance | 26.34 | 29.75 | 3.41 | — |  |  | -0.03 |
| 35 | Recupera silencio | 26.507 | 29.75 | 3.24 | — |  |  | 0.17 |
| 36 | Perdida | 26.507 | 29.75 | 3.24 | — |  |  | 0.0 |
| 37 | Efectivo | 26.507 | 29.75 | 3.24 | — |  |  | 0.0 |
| 38 | cgutn | 26.473 | 27.5 | 1.03 | — |  |  | -0.03 |
| 39 | Pidelo en Floravance.com | 26.473 | 27.867 | 1.39 | — |  |  | 0.0 |
| 40 | Haz clic en el boton de MA | 27.507 | 29.75 | 2.24 | — |  |  | 1.03 |
| 41 | Muditisi | 27.54 | 27.6 | 0.06 | — |  |  | 0.03 |
| 42 | Envio gratis Pidelo enFlor | 29.0 | 29.75 | 0.75 | — |  |  | 1.46 |
| 43 | Muains | 29.5 | 29.75 | 0.25 | — |  |  | 0.5 |


## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | EarAnaton | 19.1 | 14.6 | 64 | 1 | al_costado_de_la_cara | 161 | 377 | 341 | 348 | 835 |
| 1 | Tirea la basuratodo lo | 63.5 | 72.8 | 98 | 3 | sobre_el_cuello | 0 | 377 | 341 | 348 | 835 |
| 2 | Tirealabasuratodo ppdp | 61.3 | 72.8 | 104 | 2 | sobre_el_cuello | 0 | 342 | 366 | 346 | 838 |
| 3 | Tinicmi tinnitus | 68.9 | 51.3 | 138 | 1 | bajo_el_cuello | 172 | 342 | 366 | 346 | 838 |
| 4 | Tinicalm | 43.8 | 31.3 | 114 | 1 | sin_cara |  |  |  |  |  |
| 5 | Tinicalm | 33.4 | 55.8 | 190 | 1 | sin_cara |  |  |  |  |  |
| 6 | byFloravance | 38.9 | 26.8 | 58 | 1 | sin_cara |  |  |  |  |  |
| 7 | Puiala | 75.0 | 12.0 | 52 | 1 | bajo_el_cuello | 254 | 3 | 548 | 212 | 760 |
| 8 | Dorce Cio Oudo | 76.5 | 13.3 | 42 | 2 | bajo_el_cuello | 266 | 3 | 548 | 212 | 760 |
| 9 | Aplicacion transdermic | 40.0 | 87.8 | 96 | 1 | SOBRE_LA_CARA | -96 | -15 | 570 | 178 | 739 |
| 10 | Actua directamente en  | 24.1 | 81.9 | 90 | 2 | sin_cara |  |  |  |  |  |
| 11 | Te imaginas todas tus  | 24.1 | 81.3 | 89 | 2 | sin_cara |  |  |  |  |  |
| 12 | VOLVERAESCUCHAREL SILE | 24.2 | 80.2 | 85 | 2 | arriba_de_la_cabeza | 272 | 305 | 553 | 823 | 658 |
| 13 | Tinicalm | 52.9 | 22.4 | 80 | 1 | bajo_el_cuello | 61 | 366 | 341 | 160 | 1005 |
| 14 | eytlororune | 56.2 | 10.9 | 30 | 1 | bajo_el_cuello | 149 | 366 | 341 | 160 | 1005 |
| 15 | Hazclick en el boton d | 69.4 | 67.5 | 83 | 3 | bajo_el_cuello | 293 | 366 | 341 | 160 | 1005 |
| 16 | Tinicalm | 42.5 | 22.0 | 74 | 1 | sobre_el_cuello | 0 | 200 | 514 | 209 | 986 |
| 17 | Tinicalm | 39.1 | 22.2 | 78 | 1 | SOBRE_LA_CARA | -46 | 288 | 435 | 180 | 1005 |
| 18 | uylic2iean | 42.5 | 10.9 | 32 | 1 | sobre_el_cuello | 0 | 363 | 363 | 181 | 1016 |
| 19 | tylnzoruae | 44.0 | 11.3 | 30 | 1 | sobre_el_cuello | 0 | 372 | 336 | 184 | 1008 |
| 20 | y consigue el tuyo | 73.9 | 53.0 | 82 | 1 | bajo_el_cuello | 466 | 372 | 336 | 184 | 1008 |
| 21 | tyFbaordey | 45.1 | 11.1 | 28 | 1 | sobre_el_cuello | 0 | 361 | 361 | 177 | 1014 |
| 22 | Tinicalm | 56.5 | 27.8 | 104 | 1 | sin_cara |  |  |  |  |  |
| 23 | byFloravance | 59.2 | 13.3 | 35 | 1 | sin_cara |  |  |  |  |  |
| 24 | Perdida Auditiva | 77.4 | 6.7 | 22 | 2 | sin_cara |  |  |  |  |  |
| 25 | Efectivo ySeguro | 77.6 | 7.2 | 22 | 2 | sin_cara |  |  |  |  |  |
| 26 | neIIn | 45.1 | 44.1 | 92 | 1 | sin_cara |  |  |  |  |  |
| 27 | Recupera | 32.3 | 96.1 | 425 | 1 | sin_cara |  |  |  |  |  |
| 28 | tu silencio | 46.5 | 81.4 | 286 | 1 | sin_cara |  |  |  |  |  |
| 29 | Recupera silencio | 35.4 | 82.0 | 287 | 2 | sin_cara |  |  |  |  |  |
| 30 | Garantia de30 dias | 82.3 | 37.2 | 50 | 1 | sin_cara |  |  |  |  |  |
| 31 | Garantia de30 dias Com | 82.2 | 42.2 | 86 | 4 | sin_cara |  |  |  |  |  |
| 32 | Envio gratis | 93.8 | 23.7 | 64 | 1 | sin_cara |  |  |  |  |  |
| 33 | Tinicalm | 43.0 | 27.4 | 106 | 1 | sin_cara |  |  |  |  |  |
| 34 | byFloravance | 45.6 | 13.5 | 34 | 1 | sin_cara |  |  |  |  |  |
| 35 | Recupera silencio | 24.9 | 78.5 | 279 | 2 | sin_cara |  |  |  |  |  |
| 36 | Perdida | 66.0 | 6.1 | 45 | 1 | sin_cara |  |  |  |  |  |
| 37 | Efectivo | 66.4 | 6.3 | 40 | 1 | sin_cara |  |  |  |  |  |
| 38 | cgutn | 64.5 | 4.1 | 16 | 1 | sin_cara |  |  |  |  |  |
| 39 | Pidelo en Floravance.c | 88.6 | 51.5 | 62 | 1 | sin_cara |  |  |  |  |  |
| 40 | Haz clic en el boton d | 58.8 | 39.1 | 48 | 2 | sin_cara |  |  |  |  |  |
| 41 | Muditisi | 64.5 | 5.4 | 16 | 1 | sin_cara |  |  |  |  |  |
| 42 | Envio gratis Pidelo en | 88.2 | 51.7 | 114 | 1 | sin_cara |  |  |  |  |  |
| 43 | Muains | 69.3 | 4.8 | 16 | 1 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «EarAnaton» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('Codystar-Light', 0.794), ('Phetsarath-Regular', 0.032), ('Codystar-Regular', 0.009)]`
- familia_tal_cual: `[('Redacted-Regular', 0.865), ('ZillaSlabHighlight-Bold', 0.064), ('ZillaSlabHighlight-Regular', 0.058)]`
- estilo_letra: `oscura`
- color_letra: `#453E45`
- trazo_rel_alto_letra: `0.117`
- contorno_oscuro_px: `0`
- contorno_color: `#686A6F`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#B6BBBD', 'desvio': 26.7}`
- mayusculas: `False`

### #7 · «Puiala» · t=4.9
![7](recortes/ev07_4.90.png)

- familia_tinta: `[('Redacted-Regular', 0.875), ('ZillaSlabHighlight-Regular', 0.082), ('ZillaSlabHighlight-Bold', 0.025)]`
- familia_tal_cual: `[('Redacted-Regular', 0.942), ('ZillaSlabHighlight-Regular', 0.037), ('FlowBlock-Regular', 0.006)]`
- estilo_letra: `oscura`
- color_letra: `#662614`
- trazo_rel_alto_letra: `0.801`
- contorno_oscuro_px: `0`
- contorno_color: `#8A4A2C`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#622112', 'desvio': 19.1}`
- mayusculas: `False`
- medida_casa: `{'positivo': False, 'color': '#671F0C', 'contraste': 1.78, 'oscurece_anillo_1a6px': [13.0, 4.0, 5.3, 6.3, 6.3, 5.7], 'sombra_corrida_px': None, 'alto_tinta_px': 44, 'ancho_tinta_px': 96}`

### #14 · «eytlororune» · t=18.9
![14](recortes/ev14_18.90.png)

- familia_tinta: `[('Codystar-Light', 0.971), ('Codystar-Regular', 0.017), ('Poppins-ThinItalic', 0.001)]`
- familia_tal_cual: `[('Redacted-Regular', 0.56), ('ZillaSlabHighlight-Regular', 0.368), ('ZillaSlabHighlight-Bold', 0.06)]`
- estilo_letra: `oscura`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#7BB2C0', 'contraste': 1.22, 'oscurece_anillo_1a6px': [-3.0, 6.7, 3.3, 0.8, -3.7, -6.7], 'sombra_corrida_px': [2.4, -2.5], 'alto_tinta_px': 32, 'ancho_tinta_px': 90}`

### #21 · «tyFbaordey» · t=22.4
![21](recortes/ev21_22.40.png)

- familia_tinta: `[('KarlaTamilInclined-Bold', 0.005), ('BarlowCondensed-MediumItalic', 0.005), ('AdobeBlank-Regular', 0.003)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.758), ('Redacted-Regular', 0.123), ('ZillaSlabHighlight-Bold', 0.114)]`
- estilo_letra: `oscura`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#A1CEEB', 'contraste': 1.72, 'oscurece_anillo_1a6px': [-5.7, 22.3, 11.3, 3.0, 1.7, 4.3], 'sombra_corrida_px': [12.5, 5.4], 'alto_tinta_px': 23, 'ancho_tinta_px': 81}`

### #29 · «Recupera silencio» · t=24.9
![29](recortes/ev29_24.90.png)

- familia_tinta: `[('KarlaTamilInclined-Bold', 0.118), ('Rosario-Italic[wght]', 0.059), ('Kokoro-Regular', 0.035)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.645), ('Ranchers-Regular', 0.125), ('Anton-Regular', 0.122)]`
- estilo_letra: `oscura`
- color_letra: `#4C400E`
- trazo_rel_alto_letra: `0.103`
- contorno_oscuro_px: `0`
- contorno_color: `#837537`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#486433', 'desvio': 60.6}`
- mayusculas: `False`
- interlinea_rel: `1.24`
- tamano_renglones: `[0.1781, 0.0427]`
- medida_casa: `{'positivo': True, 'color': '#F8DBA6', 'contraste': 1.01, 'oscurece_anillo_1a6px': [-10.7, -2.3, -2.3, -1.0, -0.7, -0.3], 'sombra_corrida_px': [4.2, 48.6], 'alto_tinta_px': 369, 'ancho_tinta_px': 545}`

### #36 · «Perdida» · t=27.4
![36](recortes/ev36_27.40.png)

- familia_tinta: `[('Redacted-Regular', 0.476), ('ZillaSlabHighlight-Regular', 0.397), ('ZillaSlabHighlight-Bold', 0.077)]`
- familia_tal_cual: `[('Redacted-Regular', 0.734), ('ZillaSlabHighlight-Regular', 0.086), ('ZillaSlabHighlight-Bold', 0.062)]`
- estilo_letra: `oscura`
- color_letra: `#23290E`
- trazo_rel_alto_letra: `0.676`
- contorno_oscuro_px: `0`
- contorno_color: `#5F6C4B`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#454815', 'desvio': 30.6}`
- mayusculas: `False`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | EarAnaton |  | 3.9 | 0.5 | True | — |  |
| 1 | Tirea la basuratodo lo que |  | 4.77 | 2.05 | True | — |  |
| 2 | Tirealabasuratodo ppdpqpsn |  | 0.73 | 1.5 | False | Tirealabasuratodo | #5794AF |
| 3 | Tinicmi tinnitus |  | 1.46 | 0.75 | True | Tinicmi | #5496AE |
| 4 | Tinicalm |  | 0.76 | 0.5 | True | — |  |
| 5 | Tinicalm |  | 1.19 | 0.5 | True | — |  |
| 6 | byFloravance |  | 1.29 | 0.6 | True | — |  |
| 7 | Puiala |  | 0.76 | 0.5 | True | — |  |
| 8 | Dorce Cio Oudo |  | 0.79 | 0.6 | True | — |  |
| 9 | Aplicacion transdermica |  | 3.13 | 1.1 | True | — |  |
| 10 | Actua directamente en elne |  | 3.13 | 1.75 | True | — |  |
| 11 | Te imaginas todas tus noch |  | 3.13 | 1.7 | True | — |  |
| 12 | VOLVERAESCUCHAREL SILENCIO |  | 4.03 | 1.25 | True | — |  |
| 13 | Tinicalm |  | 1.83 | 0.5 | True | — |  |
| 14 | eytlororune |  | 0.69 | 0.55 | True | — |  |
| 15 | Hazclick en el boton de MA |  | 4.03 | 2.4 | True | — |  |
| 16 | Tinicalm |  | 2.56 | 0.5 | True | — |  |
| 17 | Tinicalm |  | 0.96 | 0.5 | True | — |  |
| 18 | uylic2iean |  | 0.83 | 0.5 | True | — |  |
| 19 | tylnzoruae |  | 0.86 | 0.5 | True | — |  |
| 20 | y consigue el tuyo |  | 0.78 | 0.75 | True | — |  |
| 21 | tyFbaordey |  | 0.89 | 0.5 | True | — |  |
| 22 | Tinicalm |  | 4.03 | 0.5 | True | — |  |
| 23 | byFloravance |  | 4.06 | 0.6 | True | — |  |
| 24 | Perdida Auditiva |  | 4.06 | 0.75 | True | — |  |
| 25 | Efectivo ySeguro |  | 4.06 | 0.75 | True | — |  |
| 26 | neIIn |  | 0.49 | 0.5 | False | — |  |
| 27 | Recupera |  | 1.39 | 0.5 | True | — |  |
| 28 | tu silencio |  | 1.43 | 0.5 | True | — |  |
| 29 | Recupera silencio |  | 2.36 | 0.8 | True | — |  |
| 30 | Garantia de30 dias |  | -0.04 | 0.7 | False | — |  |
| 31 | Garantia de30 dias Compra  |  | 4.51 | 4.15 | True | — |  |
| 32 | Envio gratis |  | 0.49 | 0.55 | False | — |  |
| 33 | Tinicalm |  | 3.38 | 0.5 | True | — |  |
| 34 | byFloravance |  | 3.41 | 0.6 | True | — |  |
| 35 | Recupera silencio |  | 3.24 | 0.8 | True | — |  |
| 36 | Perdida |  | 3.24 | 0.5 | True | — |  |
| 37 | Efectivo |  | 3.24 | 0.5 | True | — |  |
| 38 | cgutn |  | 1.03 | 0.5 | True | — |  |
| 39 | Pidelo en Floravance.com |  | 1.39 | 1.05 | True | — |  |
| 40 | Haz clic en el boton de MA |  | 2.24 | 1.6 | True | — |  |
| 41 | Muditisi |  | 0.06 | 0.5 | False | — |  |
| 42 | Envio gratis Pidelo enFlor |  | 0.75 | 1.6 | False | — |  |
| 43 | Muains |  | 0.25 | 0.5 | False | — |  |


## Límites

- Sin transcripción: no hay eje 1b/4 contra la voz (pasar --transcript <json con words[{text,start,end}]>).
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
