# Texto de la referencia · G10.mp4

- duración 25.0 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 34 eventos de texto (32 con curva de entrada medible)
- datos reusados del caché: OCR de d740a9924cbf0850\_analisis\_work_sin_gemini\G10\ocr_denso.json; transcripción G10.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 2, 'fundido+escala': 3, 'entra_der+escala': 1, 'fundido+entra_der+pop': 1, 'fundido+sube+escala': 9, 'fundido+baja+escala': 5, 'fundido+baja+suma_palabras': 1, 'fundido': 1, 'corte': 6, 'fundido+pop': 1, 'baja+escala': 1, 'sube+escala': 1, 'fundido+entra_izq': 1, 'fundido+baja+pop': 1}
- **easings**: {'back_out': 3, 'out_quad': 5, 'in_cubic': 5, 'out_cubic': 3, 'in_out_cubic': 4, 'lineal': 3, 'n/a (corte)': 6, 'in_quad': 3}
- **duración de entrada (cuadros)**: mediana 12 · rango 0-26
- **entrada − inicio de la palabra (ms)**: —
- **relación con la cabeza**: {'SOBRE_LA_CARA': 1, 'bajo_el_cuello': 6, 'al_costado_de_la_cara': 1, 'sobre_el_cuello': 3, 'sin_cara': 22, 'arriba_de_la_cabeza': 1}
- **y del centro del texto (%)**: mediana 61.0
- **familia (1.ª opción sobre la tinta)**: {'RubikGlitch-Regular': 1, 'Blaka-Regular': 1, 'Silkscreen-Bold': 1, 'Angkor-Regular': 1, 'IBMPlexSansDevanagari-Medium': 1, 'Redacted-Regular': 1}
- **lectura insuficiente**: 7
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.886, 'h_letra': 0.0375}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Ear-Anato | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+sale_abajo+pop | 20 |
| 1 | "Me dijeron que tenia que  | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 2 | Ear-Anato | 2.007 | fundido+escala | 7 | back_out (4.859) | 0.44 | 1.03 | 3.0 | 0.0 |  | corte | 0 |
| 3 | Tinicalm | 2.473 | entra_der+escala | 26 | back_out (0.19) | 0.95 | 0.805 | 30.0 | 32.0 | desenfoque | fundido+pop | 18 |
| 4 | con mi Tinnitus | 2.473 | fundido+escala | 26 | out_quad (0.15) | 0.34 | 0.848 | 11.0 | 6.0 |  | fundido | 18 |
| 5 | Tinicalm | 3.107 | fundido+entra_der+pop | 22 | out_quad (0.15) | 0.19 | 1.099 | -9.0 | 34.0 |  | fundido+escala | 17 |
| 6 | hyiflaerani | 3.073 | fundido+sube+escala | 21 | in_cubic (0.659) | 0.19 | 0.935 | 15.4 | 3.4 |  | fundido+sale_arriba+pop | 11 |
| 7 | byllveksna | 3.473 | fundido+baja+escala | 26 | back_out (0.223) | 0.24 | 0.574 | -48.0 | 0.0 |  | fundido+escala | 18 |
| 8 | Tinicalm | 4.007 | fundido+baja+escala | 23 | out_cubic (0.109) | 0.17 | 0.754 | -97.0 | -10.0 |  | fundido_corto | 8 |
| 9 | bylteenner | 3.973 | fundido+baja+escala | 16 | in_out_cubic (0.191) | 0.16 | 0.796 | -24.0 | 0.0 |  | fundido | 7 |
| 10 | con mi Tinnitus' | 4.107 | fundido+baja+suma_palabras | 20 | lineal (0.385) | 0.2 | 0.96 | -16.5 | 0.0 |  | fundido_corto | 5 |
| 11 | bylleruVence | 4.507 | fundido | 17 | in_cubic (0.264) | 0.15 | 1.0 | 0.0 | 0.0 |  | corte | 0 |
| 12 | Te imaginas noches mas tra | 12.373 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 13 | Tinicalm | 17.44 | corte | 0 | n/a (corte) (None) | 1.0 | 0.994 | 1.0 | 0.0 | seco | fundido+sale_arriba+pop | 5 |
| 14 | byFloravance | 17.44 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba+pop | 6 |
| 15 | Perdida Auditiva | 17.44 | corte | 0 | n/a (corte) (None) | 0.98 | 0.986 | 1.0 | 0.0 | seco | fundido+sale_arriba+pop | 6 |
| 16 | Efectivo ySeguro | 17.44 | corte | 0 | n/a (corte) (None) | 0.98 | 0.991 | -1.0 | 0.0 | seco | fundido+sale_arriba+pop | 6 |
| 17 | nAIInN | 17.973 | fundido+pop | 12 | in_out_cubic (0.123) | 0.18 | 0.332 | -11.0 | 0.0 |  | fundido+pop | 16 |
| 18 | Recupera | 18.04 | fundido+sube+escala | 23 | in_quad (0.183) | 0.16 | 0.352 | 100.0 | 0.0 |  | fundido | 21 |
| 19 | tu silencio | 18.007 | fundido+sube+escala | 24 | in_quad (0.178) | 0.24 | 0.259 | 116.0 | 0.0 |  | fundido | 21 |
| 20 | Recupera silencio | 19.373 | fundido+baja+escala | 14 | in_out_cubic (0.12) | 0.2 | 0.602 | -159.0 | 8.0 |  | fundido+sale_arriba+pop | 16 |
| 21 | Garantia de 30 dias | 19.773 | baja+escala | 14 | in_cubic (0.335) | 0.96 | 0.574 | -72.0 | -4.0 | seco | corte | 0 |
| 22 | Garantia de30 dias Compra  | 20.24 | corte | 0 | n/a (corte) (None) | 0.99 | 0.977 | 1.0 | 0.0 | seco | fin del video |  |
| 23 | Envio gratis | 21.007 | sube+escala | 11 | in_cubic (0.244) | 1.24 | 0.223 | 51.0 | 32.0 | zoom | fundido+sale_arriba+escala | 16 |
| 24 | Tinicalm | 21.373 | fundido+sube+escala | 8 | lineal (0.078) | 0.25 | 0.49 | 65.0 | 2.0 |  | fin del video |  |
| 25 | byFloravance | 21.34 | fundido+sube+escala | 9 | lineal (0.08) | 0.3 | 0.373 | 86.0 | 0.5 |  | fin del video |  |
| 26 | Purdadla | 21.34 | fundido+sube+escala | 10 | in_cubic (0.104) | 0.19 | 0.676 | 27.0 | 2.0 |  | fundido+sale_arriba+pop | 3 |
| 27 | Recupera silencio | 21.507 | fundido+sube+escala | 23 | out_quad (0.097) | 0.16 | 0.808 | 112.0 | -11.0 |  | fin del video |  |
| 28 | Perdida Auditis. | 21.507 | fundido+sube+escala | 4 | in_quad (0.065) | 0.25 | 0.746 | 34.8 | 0.0 |  | fin del video |  |
| 29 | Efectivo | 21.507 | fundido+sube+escala | 5 | in_out_cubic (0.05) | 0.17 | 0.506 | 39.3 | 0.0 |  | fin del video |  |
| 30 | Pidelo en Floravance.com | 21.473 | fundido+baja+escala | 12 | out_cubic (0.117) | 0.24 | 0.602 | -73.0 | 19.8 | seco | fundido+sale_abajo+pop | 13 |
| 31 | Haz clic en el boton de MA | 22.507 | fundido+entra_izq | 6 | out_quad (0.187) | 0.15 | 0.91 | 10.0 | -14.8 |  | fin del video |  |
| 32 | Mditis: | 22.507 | fundido+baja+pop | 5 | out_quad (0.195) | 0.15 | 0.413 | -89.0 | -0.5 | seco | fundido | 4 |
| 33 | Garantiade30dias | 23.573 | fundido+escala | 10 | out_cubic (0.115) | 0.46 | 0.706 | 12.0 | -2.0 | seco | fin del video |  |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | Ear-Anato | 0.0 | 1.367 | 1.37 | — |  |  |  |
| 1 | "Me dijeron que tenia que  | 0.0 | 5.033 | 5.03 | — |  |  | 0.0 |
| 2 | Ear-Anato | 2.007 | 5.033 | 3.03 | — |  |  | 2.01 |
| 3 | Tinicalm | 2.473 | 3.3 | 0.83 | — |  |  | 0.47 |
| 4 | con mi Tinnitus | 2.473 | 3.4 | 0.93 | — |  |  | 0.0 |
| 5 | Tinicalm | 3.107 | 4.3 | 1.19 | — |  |  | 0.63 |
| 6 | hyiflaerani | 3.073 | 3.567 | 0.49 | — |  |  | -0.03 |
| 7 | byllveksna | 3.473 | 4.3 | 0.83 | — |  |  | 0.4 |
| 8 | Tinicalm | 4.007 | 5.033 | 1.03 | — |  |  | 0.53 |
| 9 | bylteenner | 3.973 | 4.433 | 0.46 | — |  |  | -0.03 |
| 10 | con mi Tinnitus' | 4.107 | 5.033 | 0.93 | — |  |  | 0.13 |
| 11 | bylleruVence | 4.507 | 5.033 | 0.53 | — |  |  | 0.4 |
| 12 | Te imaginas noches mas tra | 12.373 | 17.4 | 5.03 | — |  |  | 7.87 |
| 13 | Tinicalm | 17.44 | 21.467 | 4.03 | — |  |  | 5.07 |
| 14 | byFloravance | 17.44 | 21.5 | 4.06 | — |  |  | 0.0 |
| 15 | Perdida Auditiva | 17.44 | 21.5 | 4.06 | — |  |  | 0.0 |
| 16 | Efectivo ySeguro | 17.44 | 21.5 | 4.06 | — |  |  | 0.0 |
| 17 | nAIInN | 17.973 | 18.467 | 0.49 | — |  |  | 0.53 |
| 18 | Recupera | 18.04 | 19.433 | 1.39 | — |  |  | 0.07 |
| 19 | tu silencio | 18.007 | 19.433 | 1.43 | — |  |  | -0.03 |
| 20 | Recupera silencio | 19.373 | 21.733 | 2.36 | — |  |  | 1.37 |
| 21 | Garantia de 30 dias | 19.773 | 19.733 | -0.04 | — |  |  | 0.4 |
| 22 | Garantia de30 dias Compra  | 20.24 | 24.75 | 4.51 | — |  |  | 0.47 |
| 23 | Envio gratis | 21.007 | 21.5 | 0.49 | — |  |  | 0.77 |
| 24 | Tinicalm | 21.373 | 24.75 | 3.38 | — |  |  | 0.37 |
| 25 | byFloravance | 21.34 | 24.75 | 3.41 | — |  |  | -0.03 |
| 26 | Purdadla | 21.34 | 22.567 | 1.23 | — |  |  | 0.0 |
| 27 | Recupera silencio | 21.507 | 24.75 | 3.24 | — |  |  | 0.17 |
| 28 | Perdida Auditis. | 21.507 | 24.75 | 3.24 | — |  |  | 0.0 |
| 29 | Efectivo | 21.507 | 24.75 | 3.24 | — |  |  | 0.0 |
| 30 | Pidelo en Floravance.com | 21.473 | 22.867 | 1.39 | — |  |  | -0.03 |
| 31 | Haz clic en el boton de MA | 22.507 | 24.75 | 2.24 | — |  |  | 1.03 |
| 32 | Mditis: | 22.507 | 22.6 | 0.09 | — |  |  | 0.0 |
| 33 | Garantiade30dias | 23.573 | 24.75 | 1.18 | — |  |  | 1.07 |


## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Ear-Anato | 27.1 | 14.1 | 60 | 1 | SOBRE_LA_CARA | -60 | 354 | 372 | 362 | 821 |
| 1 | "Me dijeron que tenia  | 77.7 | 83.7 | 91 | 3 | bajo_el_cuello | 255 | 354 | 372 | 362 | 821 |
| 2 | Ear-Anato | 27.3 | 13.2 | 65 | 1 | al_costado_de_la_cara | 54 | 368 | 372 | 376 | 820 |
| 3 | Tinicalm | 62.9 | 21.7 | 64 | 1 | bajo_el_cuello | 40 | 331 | 392 | 369 | 784 |
| 4 | con mi Tinnitus | 82.9 | 50.9 | 72 | 1 | bajo_el_cuello | 420 | 331 | 392 | 369 | 784 |
| 5 | Tinicalm | 53.6 | 22.0 | 73 | 1 | sobre_el_cuello | 0 | 326 | 408 | 403 | 829 |
| 6 | hyiflaerani | 56.2 | 10.9 | 28 | 1 | sobre_el_cuello | 0 | 326 | 408 | 403 | 829 |
| 7 | byllveksna | 54.9 | 10.2 | 24 | 1 | sobre_el_cuello | 0 | 353 | 368 | 349 | 826 |
| 8 | Tinicalm | 60.0 | 21.3 | 71 | 1 | bajo_el_cuello | 3 | 367 | 370 | 363 | 807 |
| 9 | bylteenner | 62.1 | 10.2 | 26 | 1 | bajo_el_cuello | 67 | 367 | 370 | 363 | 807 |
| 10 | con mi Tinnitus' | 82.9 | 51.1 | 72 | 1 | bajo_el_cuello | 443 | 367 | 370 | 363 | 807 |
| 11 | bylleruVence | 61.9 | 10.7 | 24 | 1 | sin_cara |  |  |  |  |  |
| 12 | Te imaginas noches mas | 25.7 | 65.7 | 96 | 5 | arriba_de_la_cabeza | 168 | 255 | 642 | 902 | 755 |
| 13 | Tinicalm | 56.5 | 27.8 | 105 | 1 | sin_cara |  |  |  |  |  |
| 14 | byFloravance | 59.2 | 13.4 | 35 | 1 | sin_cara |  |  |  |  |  |
| 15 | Perdida Auditiva | 77.4 | 6.7 | 22 | 2 | sin_cara |  |  |  |  |  |
| 16 | Efectivo ySeguro | 77.7 | 7.2 | 24 | 2 | sin_cara |  |  |  |  |  |
| 17 | nAIInN | 45.1 | 47.8 | 104 | 1 | sin_cara |  |  |  |  |  |
| 18 | Recupera | 31.9 | 95.5 | 406 | 1 | sin_cara |  |  |  |  |  |
| 19 | tu silencio | 46.4 | 81.3 | 289 | 1 | sin_cara |  |  |  |  |  |
| 20 | Recupera silencio | 35.4 | 82.2 | 288 | 2 | sin_cara |  |  |  |  |  |
| 21 | Garantia de 30 dias | 82.3 | 37.0 | 48 | 1 | sin_cara |  |  |  |  |  |
| 22 | Garantia de30 dias Com | 82.2 | 42.4 | 86 | 4 | sin_cara |  |  |  |  |  |
| 23 | Envio gratis | 93.8 | 23.7 | 64 | 1 | sin_cara |  |  |  |  |  |
| 24 | Tinicalm | 43.0 | 27.4 | 106 | 1 | sin_cara |  |  |  |  |  |
| 25 | byFloravance | 45.7 | 13.5 | 34 | 1 | sin_cara |  |  |  |  |  |
| 26 | Purdadla | 65.3 | 5.8 | 22 | 1 | sin_cara |  |  |  |  |  |
| 27 | Recupera silencio | 24.9 | 78.6 | 280 | 2 | sin_cara |  |  |  |  |  |
| 28 | Perdida Auditis. | 66.0 | 6.1 | 22 | 2 | sin_cara |  |  |  |  |  |
| 29 | Efectivo | 66.4 | 6.5 | 40 | 1 | sin_cara |  |  |  |  |  |
| 30 | Pidelo en Floravance.c | 88.6 | 51.5 | 62 | 1 | sin_cara |  |  |  |  |  |
| 31 | Haz clic en el boton d | 58.8 | 39.1 | 48 | 2 | sin_cara |  |  |  |  |  |
| 32 | Mditis: | 64.5 | 5.4 | 16 | 1 | sin_cara |  |  |  |  |  |
| 33 | Garantiade30dias | 74.6 | 36.1 | 44 | 1 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «Ear-Anato» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('RubikGlitch-Regular', 0.805), ('ZillaSlabHighlight-Bold', 0.034), ('Splash-Regular', 0.033)]`
- familia_tal_cual: `[('Redacted-Regular', 0.932), ('ZillaSlabHighlight-Regular', 0.033), ('ZillaSlabHighlight-Bold', 0.016)]`
- estilo_letra: `clara`
- color_letra: `#C0C9D4`
- trazo_rel_alto_letra: `0.172`
- contorno_oscuro_px: `1`
- contorno_color: `#BAC3CD`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#BCBBC2', 'desvio': 26.7}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#F79282', 'contraste': 1.07, 'oscurece_anillo_1a6px': [-5.7, 2.8, 10.7, 11.3, 9.0, 4.0], 'sombra_corrida_px': None, 'alto_tinta_px': 28, 'ancho_tinta_px': 25}`

### #5 · «Tinicalm» · t=3.9
![5](recortes/ev05_3.90.png)

- familia_tinta: `[('Blaka-Regular', 0.103), ('Codystar-Regular', 0.081), ('RubikGlitch-Regular', 0.07)]`
- familia_tal_cual: `[('Redacted-Regular', 0.485), ('ZillaSlabHighlight-Regular', 0.434), ('ZillaSlabHighlight-Bold', 0.048)]`
- estilo_letra: `clara`
- color_letra: `#D4E1F0`
- trazo_rel_alto_letra: `0.068`
- contorno_oscuro_px: `7`
- contorno_color: `#869BAE`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#87ADBC', 'desvio': 37.8}`
- mayusculas: `False`
- interlinea_rel: `1.23`
- tamano_renglones: `[0.0396, 0.0146]`
- medida_casa: `{'positivo': True, 'color': '#B8D0E5', 'contraste': 1.15, 'oscurece_anillo_1a6px': [-11.0, 17.7, 15.7, 7.0, 3.3, 2.0], 'sombra_corrida_px': [-0.2, 0.8], 'alto_tinta_px': 61, 'ancho_tinta_px': 150}`

### #11 · «bylleruVence» · t=5.4
![11](recortes/ev11_5.40.png)

- familia_tinta: `[('Silkscreen-Bold', 0.112), ('RubikPixels-Regular', 0.071), ('PaletteMosaic-Regular', 0.035)]`
- familia_tal_cual: `[('Redacted-Regular', 0.691), ('ZillaSlabHighlight-Regular', 0.227), ('ZillaSlabHighlight-Bold', 0.04)]`
- estilo_letra: `oscura`
- color_letra: `#7B4128`
- trazo_rel_alto_letra: `0.322`
- contorno_oscuro_px: `0`
- contorno_color: `#8E4729`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#874B30', 'desvio': 17.7}`
- mayusculas: `False`

### #17 · «nAIInN» · t=18.4
![17](recortes/ev17_18.40.png)

- familia_tinta: `[('Angkor-Regular', 0.153), ('HoltwoodOneSC', 0.102), ('Arbutus-Regular', 0.047)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.535), ('Redacted-Regular', 0.442), ('ZillaSlabHighlight-Regular', 0.012)]`
- estilo_letra: `oscura`
- color_letra: `#57551E`
- trazo_rel_alto_letra: `0.301`
- contorno_oscuro_px: `0`
- contorno_color: `#75682C`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#78682F', 'desvio': 65.1}`
- mayusculas: `False`
- medida_casa: `no hay cuadro limpio cerca`

### #22 · «Garantia de30 dias Compra 2 unidades y llevate la tercera gratis Envio gratis Pidelo en Floravance.com» · t=20.9
![22](recortes/ev22_20.90.png)

- familia_tinta: `[('IBMPlexSansDevanagari-Medium', 0.198), ('Almarai-Bold', 0.123), ('Almarai-Regular', 0.063)]`
- familia_tal_cual: `[('IBMPlexSansDevanagari-Medium', 0.133), ('PragatiNarrow-Regular', 0.078), ('Capriola-Regular', 0.046)]`
- estilo_letra: `oscura`
- color_letra: `#352E07`
- trazo_rel_alto_letra: `0.218`
- contorno_oscuro_px: `0`
- contorno_color: `#B4A174`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#3E370D', 'desvio': 57.0}`
- mayusculas: `False`
- interlinea_rel: `1.26`
- tamano_renglones: `[0.0136, 0.0125, 0.0104, 0.0104, 0.025, 0.0302, 0.0323]`

### #28 · «Perdida Auditis.» · t=22.4
![28](recortes/ev28_22.40.png)

- familia_tinta: `[('Redacted-Regular', 0.78), ('ZillaSlabHighlight-Regular', 0.151), ('FlowBlock-Regular', 0.033)]`
- familia_tal_cual: `[('Redacted-Regular', 0.863), ('FlowBlock-Regular', 0.04), ('ZillaSlabHighlight-Regular', 0.035)]`
- estilo_letra: `oscura`
- color_letra: `#22290E`
- trazo_rel_alto_letra: `1.429`
- contorno_oscuro_px: `0`
- contorno_color: `#5D6D51`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#474A14', 'desvio': 27.8}`
- mayusculas: `False`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | Ear-Anato |  | 1.37 | 0.5 | True | — |  |
| 1 | "Me dijeron que tenia que  |  | 5.03 | 2.35 | True | — |  |
| 2 | Ear-Anato |  | 3.03 | 0.5 | True | — |  |
| 3 | Tinicalm |  | 0.83 | 0.5 | True | — |  |
| 4 | con mi Tinnitus |  | 0.93 | 0.65 | True | — |  |
| 5 | Tinicalm |  | 1.19 | 0.5 | True | — |  |
| 6 | hyiflaerani |  | 0.49 | 0.55 | False | — |  |
| 7 | byllveksna |  | 0.83 | 0.5 | True | — |  |
| 8 | Tinicalm |  | 1.03 | 0.5 | True | — |  |
| 9 | bylteenner |  | 0.46 | 0.5 | False | — |  |
| 10 | con mi Tinnitus' |  | 0.93 | 0.65 | True | — |  |
| 11 | bylleruVence |  | 0.53 | 0.6 | False | — |  |
| 12 | Te imaginas noches mas tra |  | 5.03 | 3.3 | True | — |  |
| 13 | Tinicalm |  | 4.03 | 0.5 | True | — |  |
| 14 | byFloravance |  | 4.06 | 0.6 | True | — |  |
| 15 | Perdida Auditiva |  | 4.06 | 0.75 | True | — |  |
| 16 | Efectivo ySeguro |  | 4.06 | 0.75 | True | — |  |
| 17 | nAIInN |  | 0.49 | 0.5 | False | — |  |
| 18 | Recupera |  | 1.39 | 0.5 | True | — |  |
| 19 | tu silencio |  | 1.43 | 0.5 | True | — |  |
| 20 | Recupera silencio |  | 2.36 | 0.8 | True | — |  |
| 21 | Garantia de 30 dias |  | -0.04 | 0.7 | False | — |  |
| 22 | Garantia de30 dias Compra  |  | 4.51 | 4.15 | True | — |  |
| 23 | Envio gratis |  | 0.49 | 0.55 | False | — |  |
| 24 | Tinicalm |  | 3.38 | 0.5 | True | — |  |
| 25 | byFloravance |  | 3.41 | 0.6 | True | — |  |
| 26 | Purdadla |  | 1.23 | 0.5 | True | — |  |
| 27 | Recupera silencio |  | 3.24 | 0.8 | True | — |  |
| 28 | Perdida Auditis. |  | 3.24 | 0.7 | True | — |  |
| 29 | Efectivo |  | 3.24 | 0.5 | True | — |  |
| 30 | Pidelo en Floravance.com |  | 1.39 | 1.05 | True | — |  |
| 31 | Haz clic en el boton de MA |  | 2.24 | 1.6 | True | — |  |
| 32 | Mditis: |  | 0.09 | 0.5 | False | — |  |
| 33 | Garantiade30dias |  | 1.18 | 0.7 | True | — |  |


## Límites

- Sin transcripción: no hay eje 1b/4 contra la voz (pasar --transcript <json con words[{text,start,end}]>).
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
