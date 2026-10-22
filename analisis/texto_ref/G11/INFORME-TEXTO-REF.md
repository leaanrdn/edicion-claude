# Texto de la referencia · G11.mp4

- duración 30.1 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 25 eventos de texto (23 con curva de entrada medible)
- datos reusados del caché: OCR de 56469055bcb97bd2\_analisis\_work_sin_gemini\G11\ocr_denso.json; transcripción G11.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 2, 'fundido+entra_izq+escala': 2, 'sube+pop': 1, 'corte': 3, 'fundido_corto': 1, 'pop': 3, 'fundido+sube+escala': 5, 'fundido+sube': 1, 'baja+escala': 1, 'fundido+baja+pop': 3, 'fundido+suma_palabras': 1, 'fundido': 1, 'fundido+escala': 1}
- **easings**: {'in_cubic': 4, 'out_quad': 5, 'n/a (corte)': 3, 'back_out': 3, 'in_quad': 2, 'lineal': 2, 'in_out_cubic': 2, 'out_cubic': 2}
- **duración de entrada (cuadros)**: mediana 11 · rango 0-27
- **entrada − inicio de la palabra (ms)**: —
- **relación con la cabeza**: {'SOBRE_LA_CARA': 1, 'bajo_el_cuello': 2, 'sobre_el_cuello': 2, 'sin_cara': 20}
- **y del centro del texto (%)**: mediana 59.1
- **familia (1.ª opción sobre la tinta)**: {'Codystar-Light': 1, 'MontserratSubrayada-Bold': 1, 'Codystar-Regular': 1, 'ZillaSlabHighlight-Bold': 1, 'RubikIso-Regular': 1, 'NovaCut': 1}
- **lectura insuficiente**: 4
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.549, 'h_letra': 0.0437}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | EARENTARYANATON | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 1 | Pense que mi Tinnitus seri | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 2 | Dr.MD. | 0.74 | fundido+entra_izq+escala | 17 | in_cubic (0.078) | 0.16 | 0.75 | 3.0 | -18.0 |  | fundido+escala | 15 |
| 3 | Un parche al dia detras de | 4.54 | sube+pop | 25 | out_quad (0.157) | 0.95 | 1.054 | 29.8 | 0.0 | seco | fundido_corto | 16 |
| 4 | Absorciontransdermica E97% | 8.373 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 5 | VOLVERAESCUCHAR ELSILENCIO | 17.473 | fundido_corto | 3 | back_out (0.095) | 1.0 | 1.026 | 5.0 | 0.0 | seco | corte | 0 |
| 6 | Tinicalm | 22.54 | pop | 18 | back_out (0.247) | 1.0 | 0.993 | 1.0 | 0.0 | seco | fundido+sale_arriba | 8 |
| 7 | byFloravance | 22.54 | pop | 8 | in_quad (0.175) | 0.99 | 1.078 | 6.2 | 0.0 | seco | fundido+sale_arriba+escala | 8 |
| 8 | Perdida Auditiva | 22.54 | corte | 0 | n/a (corte) (None) | 0.98 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba+escala | 4 |
| 9 | Efectivo ySeguro | 22.54 | pop | 12 | in_cubic (0.224) | 0.94 | 1.056 | 6.8 | 0.0 | seco | fundido+sale_arriba+escala | 3 |
| 10 | Recupera silencio | 23.14 | fundido+sube+escala | 22 | in_quad (0.2) | 0.23 | 0.355 | 92.0 | -4.0 |  | fundido+sale_arriba+pop | 15 |
| 11 | Recupera | 23.507 | fundido+sube | 15 | out_quad (0.087) | 0.2 | 0.996 | 77.0 | 5.0 |  | fundido+sale_abajo+escala | 23 |
| 12 | tu silencio | 23.507 | fundido+sube+escala | 11 | lineal (0.059) | 0.22 | 0.825 | 41.0 | 0.0 |  | fundido | 24 |
| 13 | Garantia de 30 dias | 24.873 | baja+escala | 14 | in_cubic (0.34) | 0.96 | 0.579 | -76.3 | -4.0 | seco | pop | 3 |
| 14 | Garantia de30 dias Compra  | 25.34 | corte | 0 | n/a (corte) (None) | 0.99 | 0.977 | 1.0 | 0.0 | seco | fundido+sale_arriba+escala | 13 |
| 15 | Recupera silencio | 26.54 | fundido+sube+escala | 18 | back_out (0.161) | 0.17 | 0.69 | 160.0 | 33.0 |  | fin del video |  |
| 16 | Tinicalm | 26.473 | fundido+sube+escala | 8 | lineal (0.101) | 0.17 | 0.467 | 59.0 | 0.0 |  | fin del video |  |
| 17 | byFloravance | 26.473 | fundido+sube+escala | 8 | in_out_cubic (0.062) | 0.61 | 0.513 | 69.5 | 0.0 |  | fin del video |  |
| 18 | Perdida | 26.473 | fundido+baja+pop | 8 | in_cubic (0.265) | 0.23 | 1.337 | -28.0 | 2.0 |  | fin del video |  |
| 19 | Efectivo | 26.54 | fundido+baja+pop | 6 | in_out_cubic (0.125) | 0.24 | 1.925 | -62.0 | 0.0 |  | fin del video |  |
| 20 | Garantia de30 dias Compra  | 26.473 | fundido+suma_palabras | 14 | out_quad (0.153) | 0.5 | 0.949 | 6.0 | -7.0 | seco | fin del video |  |
| 21 | Pidelo en Floravance.com | 26.473 | fundido+entra_izq+escala | 27 | out_cubic (0.141) | 0.41 | 0.635 | 6.0 | -61.1 | seco | fundido+sale_abajo+pop | 13 |
| 22 | Auditiva | 27.607 | fundido+baja+pop | 5 | out_quad (0.138) | 0.17 | 0.468 | -91.0 | -1.7 | seco | fundido | 4 |
| 23 | Haz clic en el boton de MA | 27.64 | fundido | 5 | out_quad (0.116) | 0.31 | 0.986 | 6.0 | -12.0 |  | fin del video |  |
| 24 | Garantia de30 dias | 28.673 | fundido+escala | 12 | out_cubic (0.105) | 0.43 | 0.689 | 13.0 | 6.0 | seco | fin del video |  |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | EARENTARYANATON | 0.0 | 4.5 | 4.5 | — |  |  |  |
| 1 | Pense que mi Tinnitus seri | 0.0 | 4.5 | 4.5 | — |  |  | 0.0 |
| 2 | Dr.MD. | 0.74 | 1.7 | 0.96 | — |  |  | 0.74 |
| 3 | Un parche al dia detras de | 4.54 | 8.333 | 3.79 | — |  |  | 3.8 |
| 4 | Absorciontransdermica E97% | 8.373 | 13.367 | 4.99 | — |  |  | 3.83 |
| 5 | VOLVERAESCUCHAR ELSILENCIO | 17.473 | 22.5 | 5.03 | — |  |  | 9.1 |
| 6 | Tinicalm | 22.54 | 26.667 | 4.13 | — |  |  | 5.07 |
| 7 | byFloravance | 22.54 | 26.667 | 4.13 | — |  |  | 0.0 |
| 8 | Perdida Auditiva | 22.54 | 26.5 | 3.96 | — |  |  | 0.0 |
| 9 | Efectivo ySeguro | 22.54 | 26.5 | 3.96 | — |  |  | 0.0 |
| 10 | Recupera silencio | 23.14 | 26.833 | 3.69 | — |  |  | 0.6 |
| 11 | Recupera | 23.507 | 24.467 | 0.96 | — |  |  | 0.37 |
| 12 | tu silencio | 23.507 | 24.5 | 0.99 | — |  |  | 0.0 |
| 13 | Garantia de 30 dias | 24.873 | 24.833 | -0.04 | — |  |  | 1.37 |
| 14 | Garantia de30 dias Compra  | 25.34 | 26.833 | 1.49 | — |  |  | 0.47 |
| 15 | Recupera silencio | 26.54 | 29.75 | 3.21 | — |  |  | 1.2 |
| 16 | Tinicalm | 26.473 | 29.75 | 3.28 | — |  |  | -0.07 |
| 17 | byFloravance | 26.473 | 29.75 | 3.28 | — |  |  | 0.0 |
| 18 | Perdida | 26.473 | 29.75 | 3.28 | — |  |  | 0.0 |
| 19 | Efectivo | 26.54 | 29.75 | 3.21 | — |  |  | 0.07 |
| 20 | Garantia de30 dias Compra  | 26.473 | 29.75 | 3.28 | — |  |  | -0.07 |
| 21 | Pidelo en Floravance.com | 26.473 | 27.967 | 1.49 | — |  |  | 0.0 |
| 22 | Auditiva | 27.607 | 27.7 | 0.09 | — |  |  | 1.13 |
| 23 | Haz clic en el boton de MA | 27.64 | 29.75 | 2.11 | — |  |  | 0.03 |
| 24 | Garantia de30 dias | 28.673 | 29.75 | 1.08 | — |  |  | 1.03 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI de subtítulos no detectada
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | EARENTARYANATON | 14.9 | 24.8 | 83 | 1 | SOBRE_LA_CARA | -83 | 383 | 337 | 187 | 1007 |
| 1 | Pense que mi Tinnitus  | 63.9 | 78.1 | 103 | 2 | bajo_el_cuello | 211 | 383 | 337 | 187 | 1007 |
| 2 | Dr.MD. | 58.7 | 9.8 | 39 | 1 | bajo_el_cuello | 128 | 420 | 306 | 225 | 942 |
| 3 | Un parche al dia detra | 50.2 | 82.4 | 103 | 2 | sobre_el_cuello | 0 | 53 | 555 | -1 | 1048 |
| 4 | Absorciontransdermica  | 50.1 | 84.1 | 96 | 3 | sin_cara |  |  |  |  |  |
| 5 | VOLVERAESCUCHAR ELSILE | 63.5 | 75.6 | 87 | 2 | sobre_el_cuello | 0 | 236 | 322 | 334 | 745 |
| 6 | Tinicalm | 54.8 | 27.9 | 104 | 1 | sin_cara |  |  |  |  |  |
| 7 | byFloravance | 57.5 | 13.6 | 38 | 1 | sin_cara |  |  |  |  |  |
| 8 | Perdida Auditiva | 77.4 | 6.7 | 22 | 2 | sin_cara |  |  |  |  |  |
| 9 | Efectivo ySeguro | 77.6 | 7.2 | 21 | 2 | sin_cara |  |  |  |  |  |
| 10 | Recupera silencio | 35.6 | 83.0 | 291 | 2 | sin_cara |  |  |  |  |  |
| 11 | Recupera | 30.6 | 95.9 | 416 | 1 | sin_cara |  |  |  |  |  |
| 12 | tu silencio | 45.2 | 93.0 | 286 | 1 | sin_cara |  |  |  |  |  |
| 13 | Garantia de 30 dias | 82.3 | 37.2 | 50 | 1 | sin_cara |  |  |  |  |  |
| 14 | Garantia de30 dias Com | 86.2 | 43.0 | 65 | 3 | sin_cara |  |  |  |  |  |
| 15 | Recupera silencio | 24.9 | 78.5 | 279 | 2 | sin_cara |  |  |  |  |  |
| 16 | Tinicalm | 43.0 | 27.4 | 106 | 1 | sin_cara |  |  |  |  |  |
| 17 | byFloravance | 45.6 | 13.5 | 34 | 1 | sin_cara |  |  |  |  |  |
| 18 | Perdida | 66.0 | 6.1 | 44 | 1 | sin_cara |  |  |  |  |  |
| 19 | Efectivo | 66.4 | 6.3 | 40 | 1 | sin_cara |  |  |  |  |  |
| 20 | Garantia de30 dias Com | 82.1 | 51.6 | 85 | 4 | sin_cara |  |  |  |  |  |
| 21 | Pidelo en Floravance.c | 88.4 | 51.5 | 63 | 1 | sin_cara |  |  |  |  |  |
| 22 | Auditiva | 64.3 | 6.1 | 22 | 1 | sin_cara |  |  |  |  |  |
| 23 | Haz clic en el boton d | 59.1 | 46.3 | 55 | 2 | sin_cara |  |  |  |  |  |
| 24 | Garantia de30 dias | 74.6 | 36.1 | 44 | 1 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «EARENTARYANATON» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('Codystar-Light', 0.955), ('RalewayDots-Regular', 0.024), ('Codystar-Regular', 0.005)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.654), ('Redacted-Regular', 0.321), ('ZillaSlabHighlight-Bold', 0.023)]`
- estilo_letra: `oscura`
- color_letra: `#312D2B`
- trazo_rel_alto_letra: `0.071`
- contorno_oscuro_px: `0`
- contorno_color: `#86847F`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#D9D4CE', 'desvio': 28.8}`
- mayusculas: `True`
- medida_casa: `{'positivo': False, 'color': '#3E3937', 'contraste': 9.21, 'oscurece_anillo_1a6px': [23.0, 9.0, 4.5, 1.3, 0.0, 0.0], 'sombra_corrida_px': None, 'alto_tinta_px': 53, 'ancho_tinta_px': 6}`

### #5 · «VOLVERAESCUCHAR ELSILENCIODENUEVO» · t=17.9
![5](recortes/ev05_17.90.png)

- familia_tinta: `[('MontserratSubrayada-Bold', 0.959), ('KonkhmerSleokchher-Regular', 0.007), ('AtkinsonHyperlegible-Bold', 0.006)]`
- familia_tal_cual: `[('MontserratSubrayada-Bold', 0.567), ('MontserratSubrayada-Regular', 0.313), ('Koulen-Regular', 0.01)]`
- estilo_letra: `clara`
- color_letra: `#FFFFFE`
- trazo_rel_alto_letra: `0.081`
- contorno_oscuro_px: `8`
- contorno_color: `#070606`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#826961', 'desvio': 44.7}`
- mayusculas: `True`
- interlinea_rel: `1.49`
- tamano_renglones: `[0.0364, 0.0364]`

### #9 · «Efectivo ySeguro» · t=23.4
![9](recortes/ev09_23.40.png)

- familia_tinta: `[('Codystar-Regular', 0.364), ('RubikPixels-Regular', 0.115), ('Codystar-Light', 0.024)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.524), ('ZillaSlabHighlight-Bold', 0.235), ('Redacted-Regular', 0.11)]`
- estilo_letra: `oscura`
- color_letra: `#555116`
- trazo_rel_alto_letra: `0.138`
- contorno_oscuro_px: `0`
- contorno_color: `#96944B`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#76925D', 'desvio': 32.2}`
- mayusculas: `False`
- interlinea_rel: `0.95`
- tamano_renglones: `[0.0135, 0.0105]`
- medida_casa: `no hay cuadro limpio cerca`

### #13 · «Garantia de 30 dias» · t=25.4
![13](recortes/ev13_25.40.png)

- familia_tinta: `[('ZillaSlabHighlight-Bold', 0.716), ('BarlowCondensed-SemiBold', 0.127), ('BarlowSemiCondensed-Bold', 0.059)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.787), ('ZillaSlabHighlight-Regular', 0.195), ('BarlowSemiCondensed-SemiBold', 0.011)]`
- estilo_letra: `oscura`
- color_letra: `#3F3207`
- trazo_rel_alto_letra: `0.31`
- contorno_oscuro_px: `0`
- contorno_color: `#E4CE9B`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#2B2705', 'desvio': 16.6}`
- mayusculas: `False`

### #17 · «byFloravance» · t=27.4
![17](recortes/ev17_27.40.png)

- familia_tinta: `[('RubikIso-Regular', 0.292), ('DotGothic16-Regular', 0.199), ('Ewert-Regular', 0.19)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.484), ('Redacted-Regular', 0.481), ('ZillaSlabHighlight-Bold', 0.027)]`
- estilo_letra: `oscura`
- color_letra: `#0F3468`
- trazo_rel_alto_letra: `0.102`
- contorno_oscuro_px: `0`
- contorno_color: `#4680B0`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#4C98B9', 'desvio': 49.1}`
- mayusculas: `False`

### #21 · «Pidelo en Floravance.com» · t=27.4
![21](recortes/ev21_27.40.png)

- familia_tinta: `[('NovaCut', 0.988), ('PortLligatSans-Regular', 0.004), ('PostNoBillsJaffna-SemiBold', 0.003)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.392), ('BarlowSemiCondensed-SemiBold', 0.215), ('ZillaSlabHighlight-Bold', 0.211)]`
- estilo_letra: `clara`
- color_letra: `#FFF1E4`
- trazo_rel_alto_letra: `0.06`
- contorno_oscuro_px: `8`
- contorno_color: `#8D834F`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#6B650A', 'desvio': 8.4}`
- mayusculas: `False`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | EARENTARYANATON |  | 4.5 | 0.75 | True | — |  |
| 1 | Pense que mi Tinnitus seri |  | 4.5 | 1.7 | True | Pense, que, mi | #DA3F52 |
| 2 | Dr.MD. |  | 0.96 | 0.5 | True | — |  |
| 3 | Un parche al dia detras de |  | 3.79 | 1.4 | True | de | #607AC5 |
| 4 | Absorciontransdermica E97% |  | 4.99 | 2.95 | True | — |  |
| 5 | VOLVERAESCUCHAR ELSILENCIO |  | 5.03 | 1.6 | True | — |  |
| 6 | Tinicalm |  | 4.13 | 0.5 | True | — |  |
| 7 | byFloravance |  | 4.13 | 0.6 | True | — |  |
| 8 | Perdida Auditiva |  | 3.96 | 0.75 | True | — |  |
| 9 | Efectivo ySeguro |  | 3.96 | 0.75 | True | — |  |
| 10 | Recupera silencio |  | 3.69 | 0.8 | True | — |  |
| 11 | Recupera |  | 0.96 | 0.5 | True | — |  |
| 12 | tu silencio |  | 0.99 | 0.5 | True | — |  |
| 13 | Garantia de 30 dias |  | -0.04 | 0.7 | False | — |  |
| 14 | Garantia de30 dias Compra  |  | 1.49 | 2.55 | False | — |  |
| 15 | Recupera silencio |  | 3.21 | 0.8 | True | — |  |
| 16 | Tinicalm |  | 3.28 | 0.5 | True | — |  |
| 17 | byFloravance |  | 3.28 | 0.6 | True | — |  |
| 18 | Perdida |  | 3.28 | 0.5 | True | — |  |
| 19 | Efectivo |  | 3.21 | 0.5 | True | — |  |
| 20 | Garantia de30 dias Compra  |  | 3.28 | 4.15 | False | — |  |
| 21 | Pidelo en Floravance.com |  | 1.49 | 1.05 | True | Pidelo, en | #B0A458 |
| 22 | Auditiva |  | 0.09 | 0.5 | False | — |  |
| 23 | Haz clic en el boton de MA |  | 2.11 | 1.6 | True | — |  |
| 24 | Garantia de30 dias |  | 1.08 | 0.7 | True | — |  |


## Límites

- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
