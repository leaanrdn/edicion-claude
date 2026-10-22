# Texto de la referencia · G8.mp4

- duración 24.87 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 36 eventos de texto (33 con curva de entrada medible)
- datos reusados del caché: OCR de ef2704fa21df829f\_analisis\_work_sin_gemini\G8\ocr_denso.json; transcripción G8.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 3, 'fundido+sube+pop': 4, 'fundido+sube+escala': 9, 'sube+escala': 2, 'escala': 1, 'sube+pop': 1, 'fundido+escala': 2, 'fundido': 3, 'corte': 3, 'fundido+baja+escala': 3, 'baja+escala': 2, 'fundido+pop': 1, 'fundido+baja+pop': 2}
- **easings**: {'out_cubic': 2, 'back_out': 2, 'in_out_cubic': 8, 'in_cubic': 10, 'out_quad': 5, 'n/a (corte)': 3, 'lineal': 1, 'in_quad': 2}
- **duración de entrada (cuadros)**: mediana 15 · rango 0-27
- **entrada − inicio de la palabra (ms)**: mediana 7 · rango -507…187
- **relación con la cabeza**: {'arriba_de_la_cabeza': 3, 'SOBRE_LA_CARA': 3, 'bajo_el_cuello': 7, 'sin_cara': 23}
- **y del centro del texto (%)**: mediana 70.4
- **familia (1.ª opción sobre la tinta)**: {'ZenKakuGothicNew-Regular': 1, 'PlusJakartaSans[wght]': 1, 'Almarai-Light': 1, 'RubikPixels-Regular': 1, 'ZillaSlabHighlight-Bold': 2}
- **lectura insuficiente**: 10
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.781, 'h_letra': 0.0281}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Encontré el secreto para a | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 1 | +5 anos de tinnitus | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+sale_abajo+escala | 19 |
| 2 | Tinicalm | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido_corto | 18 |
| 3 | Tinicalm | 0.507 | fundido+sube+pop | 25 | out_cubic (0.2) | 0.21 | 0.599 | 39.0 | 7.0 |  | fundido+sale_der+pop | 23 |
| 4 | byflarcvonce | 0.473 | fundido+sube+escala | 27 | back_out (0.082) | 0.29 | 0.613 | 62.0 | -2.0 |  | fundido_corto | 7 |
| 5 | +5 anos de tinnitus | 2.407 | sube+escala | 14 | in_out_cubic (0.377) | 0.94 | 0.743 | 33.3 | 0.0 | seco | corte | 0 |
| 6 | enlasnochesesos | 7.24 | escala | 18 | in_cubic (1.578) | 1.0 | 0.905 | 8.0 | 0.0 | seco | fundido | 23 |
| 7 | pitidos se hacian mas fuer | 8.007 | fundido+sube+escala | 25 | in_cubic (0.087) | 0.2 | 0.534 | 67.0 | 1.7 | seco | pop | 18 |
| 8 | 30 dias con esto y por fin | 10.607 | sube+pop | 21 | out_quad (0.213) | 1.0 | 0.612 | 48.0 | 0.7 | seco | fundido+sale_abajo+escala | 14 |
| 9 | anos sonlos parches | 12.707 | fundido+escala | 20 | in_cubic (0.38) | 0.43 | 0.847 | 9.0 | 0.0 | seco | fundido+sale_der+escala | 16 |
| 10 | Tinalmdefloravance | 13.773 | fundido+sube+pop | 18 | out_quad (0.235) | 0.5 | 0.231 | 62.5 | 0.5 |  | fundido | 3 |
| 11 | te dejo abajo el boton mas | 15.107 | fundido+sube+pop | 19 | out_cubic (0.206) | 0.29 | 0.5 | 48.0 | -40.0 | seco | fundido | 10 |
| 12 | informacion para que consi | 16.107 | fundido | 22 | back_out (0.152) | 0.38 | 0.948 | 10.0 | 2.0 | seco | fundido_corto | 4 |
| 13 | Tinicalm | 17.307 | sube+escala | 17 | in_cubic (0.34) | 1.0 | 0.723 | 61.8 | 0.0 | seco | fundido+sale_arriba | 8 |
| 14 | byFloravance | 17.307 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba+pop | 9 |
| 15 | Perdida Auditiva | 17.307 | corte | 0 | n/a (corte) (None) | 1.0 | 0.997 | -1.6 | 0.0 | seco | fundido+sale_arriba+escala | 7 |
| 16 | Efectivo ySeguro | 17.307 | corte | 0 | n/a (corte) (None) | 1.0 | 0.991 | -1.0 | 0.0 | seco | fundido+sale_arriba+pop | 10 |
| 17 | Recunera | 17.907 | fundido+sube+escala | 14 | in_cubic (0.449) | 0.21 | 0.363 | 44.0 | -4.0 |  | fundido+sale_arriba+escala | 21 |
| 18 | ySeguro | 17.64 | fundido+sube+escala | 22 | in_cubic (0.283) | 0.19 | 0.852 | 21.2 | 6.0 | seco | fundido+escala | 16 |
| 19 | Recupera | 18.04 | fundido+sube+escala | 21 | in_out_cubic (0.234) | 0.18 | 0.637 | 83.0 | -1.0 |  | fundido+sale_abajo+pop | 21 |
| 20 | tu silencio | 18.007 | fundido+sube+escala | 22 | in_cubic (0.518) | 0.2 | 0.476 | 65.0 | 2.0 |  | fundido | 19 |
| 21 | Recupera silencio | 19.307 | fundido+baja+escala | 15 | in_out_cubic (0.127) | 0.17 | 0.602 | -145.0 | 8.0 |  | fin del video |  |
| 22 | Perdida Auditiva | 19.473 | fundido | 7 | out_quad (0.109) | 0.3 | 1.042 | -3.0 | 0.0 |  | fundido+sale_arriba+escala | 9 |
| 23 | Garantia de30 dias | 19.64 | baja+escala | 14 | in_cubic (0.838) | 0.96 | 0.265 | -63.0 | 0.0 | seco | no se aísla la letra (color) |  |
| 24 | Garantia de30 dias Compra  | 20.107 | baja+escala | 23 | in_cubic (0.351) | 0.99 | 0.537 | -40.0 | 2.0 | seco | fundido+sale_arriba+escala | 9 |
| 25 | Envio gratis | 20.873 | fundido+pop | 15 | in_out_cubic (0.541) | 0.18 | 1.128 | -6.0 | 4.0 | zoom | fundido+sale_arriba+pop | 9 |
| 26 | Tinicalm | 21.24 | fundido+sube+escala | 8 | lineal (0.067) | 0.25 | 0.497 | 66.2 | 2.0 |  | fin del video |  |
| 27 | byFloravance | 21.207 | fundido+sube+escala | 9 | in_out_cubic (0.078) | 0.3 | 0.373 | 86.0 | -1.0 |  | fin del video |  |
| 28 | Perdida | 21.207 | fundido+baja+pop | 9 | in_cubic (0.077) | 0.18 | 1.534 | -35.0 | 2.0 |  | fin del video |  |
| 29 | Efectivo | 21.273 | fundido+baja+pop | 7 | in_quad (0.141) | 0.2 | 1.91 | -61.0 | 0.0 |  | fin del video |  |
| 30 | Garantia de30 dias Compra  | 21.207 | fundido+sube+escala | 15 | in_quad (0.293) | 0.26 | 0.723 | 26.5 | -17.0 | seco | fundido | 3 |
| 31 | Pidelo en Floravance.com | 21.207 | fundido+sube+pop | 15 | in_out_cubic (0.378) | 0.62 | 1.494 | 25.0 | 11.0 | seco | fundido+sale_abajo+escala | 4 |
| 32 | Haz clic en el boton de MA | 22.407 | fundido | 5 | out_quad (0.113) | 0.32 | 0.979 | 5.0 | -12.0 |  | fin del video |  |
| 33 | Auditiva | 22.407 | fundido+baja+escala | 3 | in_out_cubic (0.105) | 0.28 | 0.796 | -21.0 | 1.0 | seco | fundido+pop | 2 |
| 34 | Compra 2unidadesy llevate  | 23.173 | fundido+baja+escala | 21 | out_quad (0.175) | 0.17 | 0.77 | -27.2 | -6.0 |  | fin del video |  |
| 35 | Garantiade30dias | 23.473 | fundido+escala | 11 | in_out_cubic (0.142) | 0.31 | 0.536 | 10.0 | 4.2 | seco | fin del video |  |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | Encontré el secreto para a | 0.0 | 7.2 | 7.2 | — |  |  |  |
| 1 | +5 anos de tinnitus | 0.0 | 1.4 | 1.4 | — |  |  | 0.0 |
| 2 | Tinicalm | 0.0 | 2.367 | 2.37 | — |  |  | 0.0 |
| 3 | Tinicalm | 0.507 | 1.467 | 0.96 | — |  |  | 0.51 |
| 4 | byflarcvonce | 0.473 | 2.367 | 1.89 | — |  |  | -0.03 |
| 5 | +5 anos de tinnitus | 2.407 | 2.367 | -0.04 | — |  |  | 1.93 |
| 6 | enlasnochesesos | 7.24 | 7.967 | 0.73 | noches esos | -360 | -133 | 4.83 |
| 7 | pitidos se hacian mas fuer | 8.007 | 9.967 | 1.96 | pitidos se hacían más fuertes  | -93 | 167 | 0.77 |
| 8 | 30 dias con esto y por fin | 10.607 | 12.733 | 2.13 | 30 días con esto y por fin des | 47 | 393 | 2.6 |
| 9 | anos sonlos parches | 12.707 | 13.833 | 1.13 | años. Son los parches | 67 | -27 | 2.1 |
| 10 | Tinalmdefloravance | 13.773 | 15.133 | 1.36 | de Floravances. | -507 | 213 | 1.07 |
| 11 | te dejo abajo el boton mas | 15.107 | 16.133 | 1.03 | Te dejo abajo el botón más | 187 | 33 | 1.33 |
| 12 | informacion para que consi | 16.107 | 17.267 | 1.16 | información para que consiga l | 7 | -133 | 1.0 |
| 13 | Tinicalm | 17.307 | 21.433 | 4.13 | — |  |  | 1.2 |
| 14 | byFloravance | 17.307 | 21.467 | 4.16 | — |  |  | 0.0 |
| 15 | Perdida Auditiva | 17.307 | 19.633 | 2.33 | — |  |  | 0.0 |
| 16 | Efectivo ySeguro | 17.307 | 21.5 | 4.19 | — |  |  | 0.0 |
| 17 | Recunera | 17.907 | 18.4 | 0.49 | — |  |  | 0.6 |
| 18 | ySeguro | 17.64 | 18.3 | 0.66 | — |  |  | -0.27 |
| 19 | Recupera | 18.04 | 19.433 | 1.39 | — |  |  | 0.4 |
| 20 | tu silencio | 18.007 | 19.433 | 1.43 | — |  |  | -0.03 |
| 21 | Recupera silencio | 19.307 | 24.75 | 5.44 | — |  |  | 1.3 |
| 22 | Perdida Auditiva | 19.473 | 21.467 | 1.99 | — |  |  | 0.17 |
| 23 | Garantia de30 dias | 19.64 | 20.25 | 0.61 | — |  |  | 0.17 |
| 24 | Garantia de30 dias Compra  | 20.107 | 21.467 | 1.36 | — |  |  | 0.47 |
| 25 | Envio gratis | 20.873 | 21.467 | 0.59 | — |  |  | 0.77 |
| 26 | Tinicalm | 21.24 | 24.75 | 3.51 | — |  |  | 0.37 |
| 27 | byFloravance | 21.207 | 24.75 | 3.54 | — |  |  | -0.03 |
| 28 | Perdida | 21.207 | 24.75 | 3.54 | — |  |  | 0.0 |
| 29 | Efectivo | 21.273 | 24.75 | 3.48 | — |  |  | 0.07 |
| 30 | Garantia de30 dias Compra  | 21.207 | 23.467 | 2.26 | — |  |  | -0.07 |
| 31 | Pidelo en Floravance.com | 21.207 | 22.467 | 1.26 | — |  |  | 0.0 |
| 32 | Haz clic en el boton de MA | 22.407 | 24.75 | 2.34 | — |  |  | 1.2 |
| 33 | Auditiva | 22.407 | 23.433 | 1.03 | — |  |  | 0.0 |
| 34 | Compra 2unidadesy llevate  | 23.173 | 24.75 | 1.58 | — |  |  | 0.77 |
| 35 | Garantiade30dias | 23.473 | 24.75 | 1.28 | — |  |  | 0.3 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 1-716 y 874-970
# transiciones detectadas con señal clara: 43
# n=43
# onset_ms (pico de cambio - inicio whisper de la palabra): media=20.9 mediana=33.3 min=-67 max=100
# height del pico (px), n=43: media=89.8 min=69 max=95 mediana=95
# width del pico (px), n=43: media=656.9 min=245 max=714 mediana=677
# duracion hasta asentar (ms desde el pico), n=21: media=161.9 min=67 max=233
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Encontré el secreto pa | 24.1 | 85.0 | 72 | 2 | arriba_de_la_cabeza | 92 | 395 | 335 | 626 | 645 |
| 1 | +5 anos de tinnitus | 26.3 | 52.6 | 58 | 1 | arriba_de_la_cabeza | 92 | 395 | 335 | 626 | 645 |
| 2 | Tinicalm | 61.4 | 27.0 | 111 | 1 | SOBRE_LA_CARA | -13 | 395 | 335 | 626 | 645 |
| 3 | Tinicalm | 57.8 | 29.8 | 120 | 1 | SOBRE_LA_CARA | -101 | 381 | 341 | 625 | 625 |
| 4 | byflarcvonce | 60.4 | 14.8 | 64 | 1 | SOBRE_LA_CARA | -23 | 381 | 341 | 625 | 625 |
| 5 | +5 anos de tinnitus | 26.3 | 52.6 | 58 | 1 | arriba_de_la_cabeza | 44 | 294 | 431 | 578 | 601 |
| 6 | enlasnochesesos | 78.1 | 42.8 | 48 | 1 | bajo_el_cuello | 257 | 418 | 325 | 557 | 701 |
| 7 | pitidos se hacian mas  | 78.1 | 76.7 | 63 | 2 | bajo_el_cuello | 202 | 429 | 310 | 531 | 686 |
| 8 | 30 dias con esto y por | 78.1 | 80.0 | 61 | 2 | bajo_el_cuello | 166 | 436 | 294 | 543 | 648 |
| 9 | anos sonlos parches | 78.3 | 47.7 | 54 | 1 | bajo_el_cuello | 203 | 430 | 306 | 553 | 647 |
| 10 | Tinalmdefloravance | 78.2 | 46.1 | 54 | 1 | bajo_el_cuello | 212 | 422 | 304 | 551 | 658 |
| 11 | te dejo abajo el boton | 78.1 | 59.8 | 61 | 1 | bajo_el_cuello | 234 | 446 | 281 | 533 | 684 |
| 12 | informacion para que c | 78.2 | 77.6 | 65 | 2 | bajo_el_cuello | 141 | 437 | 298 | 549 | 625 |
| 13 | Tinicalm | 56.0 | 27.8 | 104 | 1 | sin_cara |  |  |  |  |  |
| 14 | byFloravance | 58.6 | 13.5 | 36 | 1 | sin_cara |  |  |  |  |  |
| 15 | Perdida Auditiva | 77.5 | 6.7 | 23 | 2 | sin_cara |  |  |  |  |  |
| 16 | Efectivo ySeguro | 77.0 | 7.0 | 17 | 2 | sin_cara |  |  |  |  |  |
| 17 | Recunera | 42.0 | 95.4 | 410 | 1 | sin_cara |  |  |  |  |  |
| 18 | ySeguro | 78.2 | 7.0 | 30 | 1 | sin_cara |  |  |  |  |  |
| 19 | Recupera | 31.0 | 95.7 | 411 | 1 | sin_cara |  |  |  |  |  |
| 20 | tu silencio | 45.6 | 93.0 | 289 | 1 | sin_cara |  |  |  |  |  |
| 21 | Recupera silencio | 24.9 | 78.9 | 279 | 2 | sin_cara |  |  |  |  |  |
| 22 | Perdida Auditiva | 74.2 | 6.3 | 21 | 2 | sin_cara |  |  |  |  |  |
| 23 | Garantia de30 dias | 82.3 | 37.2 | 50 | 1 | sin_cara |  |  |  |  |  |
| 24 | Garantia de30 dias Com | 86.2 | 42.9 | 65 | 3 | sin_cara |  |  |  |  |  |
| 25 | Envio gratis | 93.8 | 23.7 | 64 | 1 | sin_cara |  |  |  |  |  |
| 26 | Tinicalm | 43.0 | 27.4 | 106 | 1 | sin_cara |  |  |  |  |  |
| 27 | byFloravance | 45.6 | 13.5 | 34 | 1 | sin_cara |  |  |  |  |  |
| 28 | Perdida | 65.6 | 6.1 | 26 | 1 | sin_cara |  |  |  |  |  |
| 29 | Efectivo | 66.4 | 6.5 | 40 | 1 | sin_cara |  |  |  |  |  |
| 30 | Garantia de30 dias Com | 78.3 | 41.9 | 56 | 4 | sin_cara |  |  |  |  |  |
| 31 | Pidelo en Floravance.c | 88.7 | 42.9 | 57 | 1 | sin_cara |  |  |  |  |  |
| 32 | Haz clic en el boton d | 59.0 | 43.5 | 52 | 2 | sin_cara |  |  |  |  |  |
| 33 | Auditiva | 66.6 | 5.7 | 17 | 1 | sin_cara |  |  |  |  |  |
| 34 | Compra 2unidadesy llev | 83.9 | 51.7 | 68 | 4 | sin_cara |  |  |  |  |  |
| 35 | Garantiade30dias | 74.6 | 36.1 | 44 | 1 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «Encontré el secreto para aliviar +5 anos de tinnitus» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('ZenKakuGothicNew-Regular', 0.378), ('Almarai-Light', 0.203), ('IBMPlexSansCondensed-Light', 0.078)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 1.0), ('Almarai-Regular', 0.0), ('K2D-Regular', 0.0)]`
- estilo_letra: `clara`
- color_letra: `#FFFEFD`
- trazo_rel_alto_letra: `0.052`
- contorno_oscuro_px: `8`
- contorno_color: `#050303`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#563923', 'desvio': 39.3}`
- mayusculas: `False`

### #6 · «enlasnochesesos» · t=7.9
![6](recortes/ev06_7.90.png)

- familia_tinta: `[('PlusJakartaSans[wght]', 0.353), ('InstrumentSans[wdth,wght]', 0.187), ('DidactGothic-Regular', 0.131)]`
- familia_tal_cual: `[('Epilogue[wght]', 0.512), ('RethinkSans[wght]', 0.3), ('Onest[wght]', 0.099)]`
- estilo_letra: `oscura`
- color_letra: `#040404`
- trazo_rel_alto_letra: `0.07`
- contorno_oscuro_px: `0`
- contorno_color: `#FCFCFC`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 0.8}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#FFFFFF', 'contraste': 20.36, 'oscurece_anillo_1a6px': [47.7, 77.0, 0.0, 0.0, 0.0, 0.0], 'sombra_corrida_px': [34.2, 3.5], 'alto_tinta_px': 43, 'ancho_tinta_px': 320}`

### #12 · «informacion para que consigas los tuyos» · t=16.9
![12](recortes/ev12_16.90.png)

- familia_tinta: `[('Almarai-Light', 0.899), ('Sarabun-Light', 0.045), ('Krub-Regular', 0.027)]`
- familia_tal_cual: `[('KoHo-Regular', 0.688), ('K2D-Light', 0.155), ('Figtree[wght]', 0.078)]`
- estilo_letra: `oscura`
- color_letra: `#382C22`
- trazo_rel_alto_letra: `0.434`
- contorno_oscuro_px: `0`
- contorno_color: `#FAF9F9`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#FFFFFD', 'desvio': 87.6}`
- mayusculas: `False`
- interlinea_rel: `1.14`
- tamano_renglones: `[0.0354, 0.0302]`
- medida_casa: `{'positivo': False, 'color': '#4C3624', 'contraste': 10.71, 'oscurece_anillo_1a6px': [23.0, 13.0, 6.0, 3.0, 2.5, 0.7], 'sombra_corrida_px': [-53.4, 3.2], 'alto_tinta_px': 39, 'ancho_tinta_px': 220}`

### #18 · «ySeguro» · t=18.4
![18](recortes/ev18_18.40.png)

- familia_tinta: `[('RubikPixels-Regular', 0.869), ('Silkscreen-Regular', 0.026), ('Codystar-Regular', 0.021)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.492), ('Redacted-Regular', 0.272), ('ZillaSlabHighlight-Bold', 0.214)]`
- estilo_letra: `oscura`
- color_letra: `#545016`
- trazo_rel_alto_letra: `0.096`
- contorno_oscuro_px: `0`
- contorno_color: `#939147`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#748A53', 'desvio': 29.0}`
- mayusculas: `False`
- interlinea_rel: `0.56`
- tamano_renglones: `[0.0104, 0.0156]`
- medida_casa: `no hay cuadro limpio cerca`

### #24 · «Garantia de30 dias Compra 2unidadesy llevate la tercera gratis» · t=20.9
![24](recortes/ev24_20.90.png)

- familia_tinta: `[('ZillaSlabHighlight-Bold', 0.362), ('ZillaSlabHighlight-Regular', 0.144), ('Redacted-Regular', 0.064)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.34), ('ZillaSlabHighlight-Bold', 0.287), ('Redacted-Regular', 0.216)]`
- estilo_letra: `oscura`
- color_letra: `#372D06`
- trazo_rel_alto_letra: `0.288`
- contorno_oscuro_px: `0`
- contorno_color: `#E0CC9C`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#272505', 'desvio': 15.7}`
- mayusculas: `False`
- interlinea_rel: `1.15`
- tamano_renglones: `[0.025, 0.0302, 0.0323]`

### #30 · «Garantia de30 dias Compra 2 unidades y llevate la tercera gratis Envio gratis Pidelo enFloravance.com» · t=21.9
![30](recortes/ev30_21.90.png)

- familia_tinta: `[('ZillaSlabHighlight-Bold', 0.334), ('ZillaSlabHighlight-Regular', 0.321), ('Redacted-Regular', 0.088)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.644), ('ZillaSlabHighlight-Bold', 0.26), ('Redacted-Regular', 0.082)]`
- estilo_letra: `oscura`
- color_letra: `#292105`
- trazo_rel_alto_letra: `0.502`
- contorno_oscuro_px: `0`
- contorno_color: `#DAC79F`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#271C02', 'desvio': 14.1}`
- mayusculas: `False`
- interlinea_rel: `1.07`
- tamano_renglones: `[0.0302, 0.0282, 0.0344]`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | Encontré el secreto para a |  | 7.2 | 2.1 | True | — |  |
| 1 | +5 anos de tinnitus |  | 1.4 | 0.7 | True | — |  |
| 2 | Tinicalm |  | 2.37 | 0.5 | True | — |  |
| 3 | Tinicalm |  | 0.96 | 0.5 | True | — |  |
| 4 | byflarcvonce |  | 1.89 | 0.6 | True | — |  |
| 5 | +5 anos de tinnitus |  | -0.04 | 0.7 | False | — |  |
| 6 | enlasnochesesos | 0.77 | 0.73 | 0.75 | False | — |  |
| 7 | pitidos se hacian mas fuer | 0.93 | 1.96 | 2.15 | False | — |  |
| 8 | 30 dias con esto y por fin | 0.89 | 2.13 | 2.05 | True | — |  |
| 9 | anos sonlos parches | 0.97 | 1.13 | 0.85 | True | — |  |
| 10 | Tinalmdefloravance | 0.75 | 1.36 | 0.9 | True | — |  |
| 11 | te dejo abajo el boton mas | 1.0 | 1.03 | 1.05 | False | — |  |
| 12 | informacion para que consi | 0.96 | 1.16 | 1.7 | False | — |  |
| 13 | Tinicalm |  | 4.13 | 0.5 | True | — |  |
| 14 | byFloravance |  | 4.16 | 0.6 | True | — |  |
| 15 | Perdida Auditiva |  | 2.33 | 0.75 | True | — |  |
| 16 | Efectivo ySeguro |  | 4.19 | 0.75 | True | — |  |
| 17 | Recunera |  | 0.49 | 0.5 | False | — |  |
| 18 | ySeguro |  | 0.66 | 0.5 | True | — |  |
| 19 | Recupera |  | 1.39 | 0.5 | True | — |  |
| 20 | tu silencio |  | 1.43 | 0.5 | True | — |  |
| 21 | Recupera silencio |  | 5.44 | 0.8 | True | — |  |
| 22 | Perdida Auditiva |  | 1.99 | 0.75 | True | — |  |
| 23 | Garantia de30 dias |  | 0.61 | 0.7 | False | — |  |
| 24 | Garantia de30 dias Compra  |  | 1.36 | 2.55 | False | — |  |
| 25 | Envio gratis |  | 0.59 | 0.55 | True | — |  |
| 26 | Tinicalm |  | 3.51 | 0.5 | True | — |  |
| 27 | byFloravance |  | 3.54 | 0.6 | True | — |  |
| 28 | Perdida |  | 3.54 | 0.5 | True | — |  |
| 29 | Efectivo |  | 3.48 | 0.5 | True | — |  |
| 30 | Garantia de30 dias Compra  |  | 2.26 | 4.15 | False | — |  |
| 31 | Pidelo en Floravance.com |  | 1.26 | 1.05 | True | — |  |
| 32 | Haz clic en el boton de MA |  | 2.34 | 1.6 | True | — |  |
| 33 | Auditiva |  | 1.03 | 0.5 | True | — |  |
| 34 | Compra 2unidadesy llevate  |  | 1.58 | 3.45 | False | — |  |
| 35 | Garantiade30dias |  | 1.28 | 0.7 | True | — |  |


## Límites

- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
