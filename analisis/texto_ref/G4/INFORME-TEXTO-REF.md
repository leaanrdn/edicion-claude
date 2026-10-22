# Texto de la referencia · G4.mp4

- duración 18.43 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 31 eventos de texto (28 con curva de entrada medible)
- datos reusados del caché: OCR propio (38 s, CPU); transcripción G4.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 3, 'corte': 8, 'fundido': 3, 'fundido+sube+escala': 9, 'fundido+baja+escala': 1, 'baja+escala': 1, 'sube+pop': 1, 'fundido+entra_izq+escala': 1, 'fundido+escala': 3, 'escala': 1}
- **easings**: {'n/a (corte)': 8, 'lineal': 3, 'in_cubic': 5, 'in_quad': 3, 'in_out_cubic': 3, 'out_quad': 5, 'out_cubic': 1}
- **duración de entrada (cuadros)**: mediana 8 · rango 0-25
- **entrada − inicio de la palabra (ms)**: mediana -650 · rango -1220…-80
- **relación con la cabeza**: {'SOBRE_LA_CARA': 1, 'bajo_el_cuello': 5, 'arriba_de_la_cabeza': 1, 'sin_cara': 24}
- **y del centro del texto (%)**: mediana 65.5
- **familia (1.ª opción sobre la tinta)**: {'AlegreyaSansSC-Black': 1, 'IBMPlexSerif-SemiBold': 1, 'Codystar-Regular': 1, 'ZillaSlabHighlight-Bold': 1, 'Redacted-Regular': 2}
- **lectura insuficiente**: 7
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.782, 'h_letra': 0.0271}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | SITIENESTINNITUS MIRA ESTO | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 1 | Tinicalm | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido_corto | 8 |
| 2 | usaestosparchesdurantetres | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 3 | uno al dia detras de la or | 2.64 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 4 | Tinicalm | 4.073 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | -2.0 | 0.0 | seco | fundido+sale_arriba+escala | 19 |
| 5 | Tinicalm | 5.607 | fundido | 18 | lineal (0.091) | 0.16 | 0.978 | -3.0 | 0.8 |  | corte | 0 |
| 6 | Te imaginas noches mas tra | 7.44 | corte | 0 | n/a (corte) (None) | 1.0 | 1.003 | 0.5 | 0.0 | seco | corte | 0 |
| 7 | Tinicalm | 10.873 | corte | 0 | n/a (corte) (None) | 1.0 | 0.994 | 1.0 | 0.0 | seco | fundido+pop | 8 |
| 8 | byFloravance | 10.873 | corte | 0 | n/a (corte) (None) | 1.0 | 0.989 | -0.7 | 0.0 | seco | fundido+sale_arriba+pop | 8 |
| 9 | Perdida Auditiva | 10.873 | corte | 0 | n/a (corte) (None) | 0.98 | 0.972 | 0.0 | 0.0 | seco | sale_arriba+pop | 8 |
| 10 | Efectivo ySeguro | 10.873 | corte | 0 | n/a (corte) (None) | 0.98 | 1.017 | 2.0 | 0.0 | seco | sale_arriba+pop | 8 |
| 11 | Roriinora | 11.473 | fundido+sube+escala | 12 | in_cubic (0.773) | 0.23 | 0.365 | 29.0 | -2.0 |  | fundido+sale_arriba+escala | 22 |
| 12 | Recupera | 11.507 | fundido+sube+escala | 23 | in_quad (0.237) | 0.17 | 0.375 | 87.0 | 0.0 |  | fundido+sale_abajo+pop | 22 |
| 13 | tu silencio | 11.473 | fundido+sube+escala | 25 | in_quad (0.236) | 0.26 | 0.352 | 94.0 | -2.0 |  | fundido+sale_abajo+pop | 15 |
| 14 | Recupera silencio | 12.807 | fundido+baja+escala | 14 | in_out_cubic (0.125) | 0.19 | 0.602 | -158.0 | 7.0 |  | fundido+sale_arriba+pop | 13 |
| 15 | Garantia de 30 dias | 13.207 | baja+escala | 14 | in_cubic (0.334) | 0.96 | 0.75 | -103.0 | -2.0 | seco | corte | 1 |
| 16 | Garantia de 30 dias Compra | 13.673 | corte | 0 | n/a (corte) (None) | 0.99 | 0.977 | 1.0 | 0.0 | seco | fundido+sale_arriba+escala | 8 |
| 17 | Envio gratis | 14.44 | sube+pop | 13 | in_cubic (0.161) | 0.85 | 0.25 | 37.0 | 30.0 | zoom | fundido+sale_arriba+escala | 8 |
| 18 | Tinicalm | 14.807 | fundido+sube+escala | 8 | lineal (0.08) | 0.25 | 0.49 | 65.0 | 2.0 |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 19 | byBurdaiee | 14.773 | fundido+sube+escala | 9 | out_quad (0.075) | 0.48 | 0.63 | 48.0 | 0.0 | seco | fundido+sale_abajo+pop | 9 |
| 20 | FortAa | 14.773 | fundido+sube+escala | 10 | in_cubic (0.126) | 0.18 | 0.7 | 25.0 | 2.0 |  | fundido+sale_arriba+escala | 9 |
| 21 | Garantia de30 dias Compra  | 14.773 | fundido+sube+escala | 14 | out_quad (0.221) | 0.38 | 0.656 | 49.8 | 11.2 |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 22 | Pidelo en Floravance.com | 14.773 | fundido+entra_izq+escala | 16 | out_cubic (0.258) | 0.49 | 0.638 | 4.0 | -18.1 | seco | fundido+sale_abajo+pop | 13 |
| 23 | Recupera silencio | 15.007 | fundido+sube+escala | 25 | out_quad (0.074) | 0.15 | 0.874 | 72.0 | -23.0 |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 24 | byFloravance | 14.973 | fundido+escala | 3 | in_out_cubic (0.156) | 0.52 | 0.876 | 1.0 | 0.0 |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 25 | Perdida Auditiva | 14.973 | fundido | 4 | lineal (0.047) | 0.19 | 1.009 | 1.0 | -2.0 |  | fundido+sale_abajo | 2 |
| 26 | Efectivo | 15.007 | fundido+sube+escala | 4 | in_out_cubic (0.122) | 0.21 | 0.675 | 24.7 | 0.0 |  | fundido+escala | 22 |
| 27 | Haz clic en el boton de MA | 15.973 | fundido | 5 | out_quad (0.1) | 0.35 | 0.962 | 5.0 | -4.2 |  | fundido+sale_arriba+escala | 24 |
| 28 | Perdida | 17.007 | escala | 9 | in_cubic (0.264) | 0.7 | 0.733 | -4.0 | 0.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 29 | lelho | 16.973 | fundido+escala | 8 | in_quad (0.255) | 0.15 | 0.667 | 6.0 | 0.0 | seco | fundido+sale_arriba+escala | 3 |
| 30 | Garantiade30dias | 17.007 | fundido+escala | 8 | out_quad (0.15) | 0.42 | 0.69 | 13.1 | -6.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | SITIENESTINNITUS MIRA ESTO | 0.0 | 4.033 | 4.03 | — |  |  |  |
| 1 | Tinicalm | 0.0 | 4.033 | 4.03 | — |  |  | 0.0 |
| 2 | usaestosparchesdurantetres | 0.0 | 2.1 | 2.1 | durante tres semanas, | -1220 | -260 | 0.0 |
| 3 | uno al dia detras de la or | 2.64 | 4.033 | 1.39 | uno al día detrás de la oreja. | -80 | -187 | 2.64 |
| 4 | Tinicalm | 4.073 | 4.9 | 0.83 | — |  |  | 1.43 |
| 5 | Tinicalm | 5.607 | 7.4 | 1.79 | — |  |  | 1.53 |
| 6 | Te imaginas noches mas tra | 7.44 | 10.833 | 3.39 | — |  |  | 1.83 |
| 7 | Tinicalm | 10.873 | 15.0 | 4.13 | — |  |  | 3.43 |
| 8 | byFloravance | 10.873 | 15.0 | 4.13 | — |  |  | 0.0 |
| 9 | Perdida Auditiva | 10.873 | 15.0 | 4.13 | — |  |  | 0.0 |
| 10 | Efectivo ySeguro | 10.873 | 15.0 | 4.13 | — |  |  | 0.0 |
| 11 | Roriinora | 11.473 | 11.933 | 0.46 | — |  |  | 0.6 |
| 12 | Recupera | 11.507 | 12.933 | 1.43 | — |  |  | 0.03 |
| 13 | tu silencio | 11.473 | 12.9 | 1.43 | — |  |  | -0.03 |
| 14 | Recupera silencio | 12.807 | 15.167 | 2.36 | — |  |  | 1.33 |
| 15 | Garantia de 30 dias | 13.207 | 13.233 | 0.03 | — |  |  | 0.4 |
| 16 | Garantia de 30 dias Compra | 13.673 | 15.0 | 1.33 | — |  |  | 0.47 |
| 17 | Envio gratis | 14.44 | 15.0 | 0.56 | — |  |  | 0.77 |
| 18 | Tinicalm | 14.807 | 17.75 | 2.94 | — |  |  | 0.37 |
| 19 | byBurdaiee | 14.773 | 15.033 | 0.26 | — |  |  | -0.03 |
| 20 | FortAa | 14.773 | 15.033 | 0.26 | — |  |  | 0.0 |
| 21 | Garantia de30 dias Compra  | 14.773 | 17.75 | 2.98 | — |  |  | 0.0 |
| 22 | Pidelo en Floravance.com | 14.773 | 16.3 | 1.53 | — |  |  | 0.0 |
| 23 | Recupera silencio | 15.007 | 17.75 | 2.74 | — |  |  | 0.23 |
| 24 | byFloravance | 14.973 | 17.75 | 2.78 | — |  |  | -0.03 |
| 25 | Perdida Auditiva | 14.973 | 17.0 | 2.03 | — |  |  | 0.0 |
| 26 | Efectivo | 15.007 | 18.0 | 2.99 | — |  |  | 0.03 |
| 27 | Haz clic en el boton de MA | 15.973 | 18.0 | 2.03 | — |  |  | 0.97 |
| 28 | Perdida | 17.007 | 17.75 | 0.74 | — |  |  | 1.03 |
| 29 | lelho | 16.973 | 17.033 | 0.06 | — |  |  | -0.03 |
| 30 | Garantiade30dias | 17.007 | 17.75 | 0.74 | — |  |  | 0.03 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 19-599 y 571-742
# transiciones detectadas con señal clara: 11
# n=11
# onset_ms (pico de cambio - inicio whisper de la palabra): media=0.0 mediana=0.0 min=-67 max=67
# height del pico (px), n=11: media=143.3 min=82 max=170 mediana=149
# width del pico (px), n=11: media=409.5 min=328 max=573 mediana=370
# duracion hasta asentar (ms desde el pico), n=6: media=150.0 min=67 max=233
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | SITIENESTINNITUS MIRA  | 22.2 | 77.6 | 77 | 2 | SOBRE_LA_CARA | -102 | 176 | 645 | 402 | 1015 |
| 1 | Tinicalm | 53.6 | 14.4 | 80 | 1 | bajo_el_cuello | 85 | 176 | 645 | 402 | 1015 |
| 2 | usaestosparchesdurante | 78.2 | 69.1 | 55 | 2 | bajo_el_cuello | 550 | 181 | 646 | 405 | 1024 |
| 3 | uno al dia detras de l | 78.2 | 61.9 | 62 | 1 | bajo_el_cuello | 577 | 178 | 649 | 413 | 1028 |
| 4 | Tinicalm | 84.9 | 14.8 | 90 | 1 | bajo_el_cuello | 616 | 495 | 357 | 548 | 950 |
| 5 | Tinicalm | 84.9 | 14.6 | 86 | 1 | bajo_el_cuello | 647 | 461 | 365 | 496 | 979 |
| 6 | Te imaginas noches mas | 25.7 | 65.7 | 96 | 5 | arriba_de_la_cabeza | 161 | 229 | 655 | 895 | 744 |
| 7 | Tinicalm | 56.3 | 27.7 | 102 | 1 | sin_cara |  |  |  |  |  |
| 8 | byFloravance | 59.0 | 13.5 | 36 | 1 | sin_cara |  |  |  |  |  |
| 9 | Perdida Auditiva | 77.3 | 6.7 | 21 | 2 | sin_cara |  |  |  |  |  |
| 10 | Efectivo ySeguro | 77.6 | 7.2 | 24 | 2 | sin_cara |  |  |  |  |  |
| 11 | Roriinora | 43.1 | 92.4 | 344 | 1 | sin_cara |  |  |  |  |  |
| 12 | Recupera | 32.0 | 96.3 | 432 | 1 | sin_cara |  |  |  |  |  |
| 13 | tu silencio | 45.9 | 91.7 | 284 | 1 | sin_cara |  |  |  |  |  |
| 14 | Recupera silencio | 35.4 | 82.2 | 288 | 2 | sin_cara |  |  |  |  |  |
| 15 | Garantia de 30 dias | 82.3 | 37.2 | 50 | 1 | sin_cara |  |  |  |  |  |
| 16 | Garantia de 30 dias Co | 86.2 | 42.8 | 65 | 3 | sin_cara |  |  |  |  |  |
| 17 | Envio gratis | 93.8 | 23.7 | 64 | 1 | sin_cara |  |  |  |  |  |
| 18 | Tinicalm | 43.0 | 27.4 | 106 | 1 | sin_cara |  |  |  |  |  |
| 19 | byBurdaiee | 47.8 | 13.5 | 34 | 1 | sin_cara |  |  |  |  |  |
| 20 | FortAa | 65.5 | 5.4 | 22 | 1 | sin_cara |  |  |  |  |  |
| 21 | Garantia de30 dias Com | 80.4 | 47.0 | 77 | 4 | sin_cara |  |  |  |  |  |
| 22 | Pidelo en Floravance.c | 89.6 | 51.5 | 54 | 1 | sin_cara |  |  |  |  |  |
| 23 | Recupera silencio | 24.9 | 78.7 | 280 | 2 | sin_cara |  |  |  |  |  |
| 24 | byFloravance | 45.6 | 13.5 | 34 | 1 | sin_cara |  |  |  |  |  |
| 25 | Perdida Auditiva | 64.8 | 6.1 | 14 | 2 | sin_cara |  |  |  |  |  |
| 26 | Efectivo | 65.7 | 6.3 | 30 | 1 | sin_cara |  |  |  |  |  |
| 27 | Haz clic en el boton d | 58.7 | 39.6 | 47 | 2 | sin_cara |  |  |  |  |  |
| 28 | Perdida | 67.7 | 5.9 | 23 | 1 | sin_cara |  |  |  |  |  |
| 29 | lelho | 67.2 | 6.1 | 18 | 1 | sin_cara |  |  |  |  |  |
| 30 | Garantiade30dias | 74.6 | 36.1 | 44 | 1 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «SITIENESTINNITUS MIRA ESTO.OO» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('AlegreyaSansSC-Black', 0.392), ('AlegreyaSansSC-ExtraBold', 0.292), ('HoltwoodOneSC', 0.121)]`
- familia_tal_cual: `[('Ewert-Regular', 0.375), ('Honk[MORF,SHLN]', 0.208), ('RubikIso-Regular', 0.123)]`
- estilo_letra: `clara`
- color_letra: `#FEFDFF`
- trazo_rel_alto_letra: `0.121`
- contorno_oscuro_px: `8`
- contorno_color: `#161516`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#BFBCBA', 'desvio': 51.0}`
- mayusculas: `True`

### #5 · «Tinicalm» · t=6.4
![5](recortes/ev05_6.40.png)

- familia_tinta: `[('IBMPlexSerif-SemiBold', 0.118), ('RedactedScript-Light', 0.106), ('Whisper-Regular', 0.037)]`
- familia_tal_cual: `[('Redacted-Regular', 0.916), ('ZillaSlabHighlight-Regular', 0.044), ('FlowCircular-Regular', 0.012)]`
- estilo_letra: `oscura`
- color_letra: `#4C3525`
- trazo_rel_alto_letra: `0.049`
- contorno_oscuro_px: `0`
- contorno_color: `#8D6A55`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#907965', 'desvio': 46.3}`
- mayusculas: `False`

### #10 · «Efectivo ySeguro» · t=11.4
![10](recortes/ev10_11.40.png)

- familia_tinta: `[('Codystar-Regular', 0.093), ('RubikPixels-Regular', 0.056), ('Codystar-Light', 0.049)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.7), ('Redacted-Regular', 0.215), ('ZillaSlabHighlight-Bold', 0.06)]`
- estilo_letra: `oscura`
- color_letra: `#545116`
- trazo_rel_alto_letra: `0.123`
- contorno_oscuro_px: `0`
- contorno_color: `#92914B`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#6A9686', 'desvio': 32.9}`
- mayusculas: `False`
- interlinea_rel: `0.59`
- tamano_renglones: `[0.0125, 0.0156]`

### #15 · «Garantia de 30 dias» · t=13.9
![15](recortes/ev15_13.90.png)

- familia_tinta: `[('ZillaSlabHighlight-Bold', 0.996), ('BarlowSemiCondensed-Bold', 0.001), ('ZillaSlabHighlight-Regular', 0.001)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.738), ('ZillaSlabHighlight-Regular', 0.256), ('BarlowSemiCondensed-SemiBold', 0.003)]`
- estilo_letra: `oscura`
- color_letra: `#3E3207`
- trazo_rel_alto_letra: `0.316`
- contorno_oscuro_px: `0`
- contorno_color: `#E0CB99`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#2A2806', 'desvio': 17.0}`
- mayusculas: `False`

### #20 · «FortAa» · t=15.4
![20](recortes/ev20_15.40.png)

- familia_tinta: `[('Redacted-Regular', 0.757), ('ZillaSlabHighlight-Regular', 0.192), ('ZillaSlabHighlight-Bold', 0.04)]`
- familia_tal_cual: `[('Redacted-Regular', 0.95), ('ZillaSlabHighlight-Regular', 0.02), ('FlowCircular-Regular', 0.011)]`
- estilo_letra: `oscura`
- color_letra: `#2A4215`
- trazo_rel_alto_letra: `0.599`
- contorno_oscuro_px: `0`
- contorno_color: `#5B6B4F`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#363212', 'desvio': 36.4}`
- mayusculas: `False`

### #25 · «Perdida Auditiva» · t=15.9
![25](recortes/ev25_15.90.png)

- familia_tinta: `[('Redacted-Regular', 0.615), ('ZillaSlabHighlight-Bold', 0.135), ('FlowBlock-Regular', 0.113)]`
- familia_tal_cual: `[('Redacted-Regular', 0.699), ('ZillaSlabHighlight-Regular', 0.228), ('ZillaSlabHighlight-Bold', 0.046)]`
- estilo_letra: `oscura`
- color_letra: `#515620`
- trazo_rel_alto_letra: `0.408`
- contorno_oscuro_px: `0`
- contorno_color: `#74743D`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#546031', 'desvio': 36.1}`
- mayusculas: `False`
- interlinea_rel: `0.92`
- tamano_renglones: `[0.0136, 0.0115]`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | SITIENESTINNITUS MIRA ESTO |  | 4.03 | 1.3 | True | — |  |
| 1 | Tinicalm |  | 4.03 | 0.5 | True | — |  |
| 2 | usaestosparchesdurantetres | 0.7 | 2.1 | 1.65 | True | — |  |
| 3 | uno al dia detras de la or | 1.0 | 1.39 | 1.15 | True | — |  |
| 4 | Tinicalm |  | 0.83 | 0.5 | True | — |  |
| 5 | Tinicalm |  | 1.79 | 0.5 | True | — |  |
| 6 | Te imaginas noches mas tra |  | 3.39 | 3.3 | True | — |  |
| 7 | Tinicalm |  | 4.13 | 0.5 | True | — |  |
| 8 | byFloravance |  | 4.13 | 0.6 | True | — |  |
| 9 | Perdida Auditiva |  | 4.13 | 0.75 | True | — |  |
| 10 | Efectivo ySeguro |  | 4.13 | 0.75 | True | — |  |
| 11 | Roriinora |  | 0.46 | 0.5 | False | — |  |
| 12 | Recupera |  | 1.43 | 0.5 | True | — |  |
| 13 | tu silencio |  | 1.43 | 0.5 | True | — |  |
| 14 | Recupera silencio |  | 2.36 | 0.8 | True | — |  |
| 15 | Garantia de 30 dias |  | 0.03 | 0.7 | False | — |  |
| 16 | Garantia de 30 dias Compra |  | 1.33 | 2.55 | False | — |  |
| 17 | Envio gratis |  | 0.56 | 0.55 | True | — |  |
| 18 | Tinicalm |  | 2.94 | 0.5 | True | — |  |
| 19 | byBurdaiee |  | 0.26 | 0.5 | False | — |  |
| 20 | FortAa |  | 0.26 | 0.5 | False | — |  |
| 21 | Garantia de30 dias Compra  |  | 2.98 | 4.15 | False | — |  |
| 22 | Pidelo en Floravance.com |  | 1.53 | 1.05 | True | Floravance.com | #D8B758 |
| 23 | Recupera silencio |  | 2.74 | 0.8 | True | — |  |
| 24 | byFloravance |  | 2.78 | 0.6 | True | — |  |
| 25 | Perdida Auditiva |  | 2.03 | 0.75 | True | — |  |
| 26 | Efectivo |  | 2.99 | 0.5 | True | — |  |
| 27 | Haz clic en el boton de MA |  | 2.03 | 1.6 | True | — |  |
| 28 | Perdida |  | 0.74 | 0.5 | True | — |  |
| 29 | lelho |  | 0.06 | 0.5 | False | — |  |
| 30 | Garantiade30dias |  | 0.74 | 0.7 | True | — |  |


## Límites

- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
