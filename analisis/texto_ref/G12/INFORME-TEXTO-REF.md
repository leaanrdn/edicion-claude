# Texto de la referencia · G12.mp4

- duración 25.5 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 31 eventos de texto (30 con curva de entrada medible)
- datos reusados del caché: OCR de ada761add51bc83b\_analisis\_work_sin_gemini\G12\ocr_denso.json; transcripción G12.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 1, 'corte': 9, 'fundido_corto': 2, 'fundido': 1, 'baja+pop': 2, 'pop': 1, 'fundido+baja+escala': 2, 'fundido+sube+escala': 8, 'sube+escala': 1, 'fundido+baja+pop': 1, 'fundido+entra_izq': 1, 'fundido+baja': 1, 'fundido+escala': 1}
- **easings**: {'n/a (corte)': 9, 'back_out': 4, 'in_quad': 2, 'in_cubic': 4, 'in_out_cubic': 6, 'lineal': 2, 'out_cubic': 3}
- **duración de entrada (cuadros)**: mediana 8 · rango 0-24
- **entrada − inicio de la palabra (ms)**: —
- **relación con la cabeza**: {'arriba_de_la_cabeza': 5, 'SOBRE_LA_CARA': 1, 'bajo_el_cuello': 2, 'sin_cara': 23}
- **y del centro del texto (%)**: mediana 58.8
- **familia (1.ª opción sobre la tinta)**: {'Barlow-Bold': 1, 'BeVietnamPro-ExtraBold': 1, 'EastSeaDokdo-Regular': 1, 'Creepster-Regular': 1, 'IMFeENit28P': 1, 'Redacted-Regular': 1}
- **lectura insuficiente**: 5
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.241, 'h_letra': 0.0464}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Si sufres deTinnitus prest | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 1 | ANATOMYII.POSTER | 3.107 | corte | 0 | n/a (corte) (None) | 1.02 | 0.994 | 1.0 | 0.0 | seco | corte | 0 |
| 2 | ANATOMYPOSTER | 3.107 | corte | 0 | n/a (corte) (None) | 1.01 | 1.009 | 1.0 | 0.0 | seco | pop | 1 |
| 3 | Miles depersonas estanhabl | 3.107 | corte | 0 | n/a (corte) (None) | 1.0 | 0.996 | 1.2 | 0.4 | seco | sale_arriba+pop | 1 |
| 4 | Tinicalm | 3.107 | fundido_corto | 20 | back_out (0.253) | 0.93 | 1.003 | -0.4 | 6.0 | seco | fundido_corto | 7 |
| 5 | Aplicacion transdermica | 8.14 | fundido | 13 | back_out (0.15) | 0.42 | 1.034 | 4.0 | 0.0 | seco | sale_abajo+pop | 17 |
| 6 | Tinicalm | 8.173 | fundido_corto | 19 | back_out (0.247) | 0.9 | 0.967 | 2.0 | -2.0 | seco | fundido+sale_abajo+pop | 20 |
| 7 | Tinicalm | 11.34 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido_corto | 4 |
| 8 | Actua directamente en el n | 11.34 | baja+pop | 12 | in_quad (0.119) | 1.0 | 1.052 | -16.0 | 0.0 | seco | sale_arriba+escala | 22 |
| 9 | Teimaginastodas tus noches | 14.507 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido+pierde_palabras | 8 |
| 10 | Tinicalm | 17.94 | corte | 0 | n/a (corte) (None) | 1.0 | 0.994 | 1.0 | 0.0 | seco | fundido+sale_arriba+pop | 5 |
| 11 | byFloravance | 17.94 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba+pop | 6 |
| 12 | Perdida Auditiva | 17.94 | corte | 0 | n/a (corte) (None) | 0.99 | 0.972 | 0.0 | 0.0 | seco | fundido+sale_arriba+pop | 6 |
| 13 | Efectivo ySeguro | 17.94 | pop | 4 | back_out (0.127) | 0.99 | 0.992 | -1.0 | 0.0 | seco | fundido+sale_arriba+pop | 6 |
| 14 | nnIn | 18.473 | fundido+baja+escala | 12 | in_cubic (0.863) | 0.24 | 0.361 | -25.0 | 1.0 | seco | fundido | 16 |
| 15 | Recupera | 18.573 | fundido+sube+escala | 23 | in_out_cubic (0.205) | 0.18 | 0.39 | 92.0 | -2.0 |  | fundido | 21 |
| 16 | tu silencio | 18.507 | fundido+sube+escala | 24 | in_quad (0.181) | 0.24 | 0.259 | 116.0 | 0.0 |  | fundido | 21 |
| 17 | Recupera silencio | 19.873 | fundido+baja+escala | 14 | in_out_cubic (0.114) | 0.2 | 0.604 | -160.0 | 8.0 |  | fundido+sale_arriba+pop | 15 |
| 18 | Garantia de 30 dias | 20.273 | baja+pop | 16 | in_cubic (0.241) | 0.96 | 0.564 | -76.0 | -4.0 | seco | corte | 0 |
| 19 | Garantia de30 dias Compra  | 20.74 | corte | 0 | n/a (corte) (None) | 0.99 | 0.977 | 1.0 | 0.0 | seco | fin del video |  |
| 20 | Envio gratis | 21.507 | sube+escala | 11 | in_cubic (0.231) | 1.18 | 0.221 | 50.0 | 32.0 | zoom | fundido+sale_arriba+escala | 15 |
| 21 | Tinicalm | 21.873 | fundido+sube+escala | 8 | lineal (0.066) | 0.25 | 0.5 | 65.0 | 2.0 |  | fin del video |  |
| 22 | byFloravance | 21.84 | fundido+sube+escala | 10 | in_out_cubic (0.109) | 0.3 | 0.376 | 83.0 | 0.0 |  | fin del video |  |
| 23 | Penbads | 21.84 | fundido+sube+escala | 9 | in_cubic (0.088) | 0.15 | 0.53 | 39.0 | 2.0 |  | fundido+pop | 8 |
| 24 | Recupera silencio | 22.007 | fundido+sube+escala | 22 | lineal (0.092) | 0.16 | 0.81 | 108.0 | -14.0 |  | fin del video |  |
| 25 | Perdida | 22.007 | fundido+sube+escala | 5 | in_out_cubic (0.119) | 0.27 | 0.708 | 25.4 | 0.0 |  | fin del video |  |
| 26 | Efectivo | 22.007 | fundido+sube+escala | 5 | in_out_cubic (0.083) | 0.17 | 0.467 | 36.3 | 0.0 |  | fin del video |  |
| 27 | Pidelo en Floravance.com | 21.973 | fundido+baja+pop | 12 | out_cubic (0.099) | 0.25 | 0.613 | -71.1 | 20.0 | seco | fundido+sale_abajo+pop | 13 |
| 28 | Haz clic en el boton de MA | 23.007 | fundido+entra_izq | 6 | out_cubic (0.16) | 0.15 | 0.903 | 11.0 | -14.5 |  | fin del video |  |
| 29 | Auditiv. | 23.04 | fundido+baja | 3 | in_out_cubic (0.086) | 0.45 | 1.04 | -34.0 | -0.9 | seco | fundido_corto | 3 |
| 30 | Garantiade30 dias | 24.073 | fundido+escala | 10 | out_cubic (0.113) | 0.44 | 0.729 | 11.6 | -2.0 | seco | fin del video |  |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | Si sufres deTinnitus prest | 0.0 | 3.067 | 3.07 | — |  |  |  |
| 1 | ANATOMYII.POSTER | 3.107 | 8.133 | 5.03 | — |  |  | 3.11 |
| 2 | ANATOMYPOSTER | 3.107 | 8.133 | 5.03 | — |  |  | 0.0 |
| 3 | Miles depersonas estanhabl | 3.107 | 8.133 | 5.03 | — |  |  | 0.0 |
| 4 | Tinicalm | 3.107 | 8.133 | 5.03 | — |  |  | 0.0 |
| 5 | Aplicacion transdermica | 8.14 | 11.3 | 3.16 | — |  |  | 5.03 |
| 6 | Tinicalm | 8.173 | 9.367 | 1.19 | — |  |  | 0.03 |
| 7 | Tinicalm | 11.34 | 11.3 | -0.04 | — |  |  | 3.17 |
| 8 | Actua directamente en el n | 11.34 | 14.467 | 3.13 | — |  |  | 0.0 |
| 9 | Teimaginastodas tus noches | 14.507 | 17.9 | 3.39 | — |  |  | 3.17 |
| 10 | Tinicalm | 17.94 | 21.967 | 4.03 | — |  |  | 3.43 |
| 11 | byFloravance | 17.94 | 22.0 | 4.06 | — |  |  | 0.0 |
| 12 | Perdida Auditiva | 17.94 | 22.0 | 4.06 | — |  |  | 0.0 |
| 13 | Efectivo ySeguro | 17.94 | 22.0 | 4.06 | — |  |  | 0.0 |
| 14 | nnIn | 18.473 | 18.967 | 0.49 | — |  |  | 0.53 |
| 15 | Recupera | 18.573 | 19.933 | 1.36 | — |  |  | 0.1 |
| 16 | tu silencio | 18.507 | 19.933 | 1.43 | — |  |  | -0.07 |
| 17 | Recupera silencio | 19.873 | 22.233 | 2.36 | — |  |  | 1.37 |
| 18 | Garantia de 30 dias | 20.273 | 20.233 | -0.04 | — |  |  | 0.4 |
| 19 | Garantia de30 dias Compra  | 20.74 | 25.25 | 4.51 | — |  |  | 0.47 |
| 20 | Envio gratis | 21.507 | 22.0 | 0.49 | — |  |  | 0.77 |
| 21 | Tinicalm | 21.873 | 25.25 | 3.38 | — |  |  | 0.37 |
| 22 | byFloravance | 21.84 | 25.25 | 3.41 | — |  |  | -0.03 |
| 23 | Penbads | 21.84 | 22.067 | 0.23 | — |  |  | 0.0 |
| 24 | Recupera silencio | 22.007 | 25.25 | 3.24 | — |  |  | 0.17 |
| 25 | Perdida | 22.007 | 25.25 | 3.24 | — |  |  | 0.0 |
| 26 | Efectivo | 22.007 | 25.25 | 3.24 | — |  |  | 0.0 |
| 27 | Pidelo en Floravance.com | 21.973 | 23.367 | 1.39 | — |  |  | -0.03 |
| 28 | Haz clic en el boton de MA | 23.007 | 25.25 | 2.24 | — |  |  | 1.03 |
| 29 | Auditiv. | 23.04 | 24.0 | 0.96 | — |  |  | 0.03 |
| 30 | Garantiade30 dias | 24.073 | 25.25 | 1.18 | — |  |  | 1.03 |


## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Si sufres deTinnitus p | 24.3 | 70.7 | 98 | 2 | arriba_de_la_cabeza | 45 | 450 | 335 | 609 | 703 |
| 1 | ANATOMYII.POSTER | 10.6 | 20.4 | 62 | 1 | arriba_de_la_cabeza | 263 | 396 | 373 | 497 | 819 |
| 2 | ANATOMYPOSTER | 13.4 | 15.2 | 50 | 1 | arriba_de_la_cabeza | 215 | 396 | 373 | 497 | 819 |
| 3 | Miles depersonas estan | 24.0 | 83.3 | 93 | 2 | SOBRE_LA_CARA | -57 | 396 | 373 | 497 | 819 |
| 4 | Tinicalm | 70.9 | 17.6 | 64 | 1 | bajo_el_cuello | 229 | 396 | 373 | 497 | 819 |
| 5 | Aplicacion transdermic | 24.1 | 88.5 | 105 | 1 | arriba_de_la_cabeza | 44 | 503 | 348 | 560 | 971 |
| 6 | Tinicalm | 84.2 | 13.6 | 81 | 1 | bajo_el_cuello | 628 | 503 | 348 | 560 | 971 |
| 7 | Tinicalm | 84.2 | 13.7 | 82 | 1 | sin_cara |  |  |  |  |  |
| 8 | Actua directamente en  | 24.1 | 81.9 | 90 | 2 | sin_cara |  |  |  |  |  |
| 9 | Teimaginastodas tus no | 23.9 | 82.2 | 97 | 2 | arriba_de_la_cabeza | 347 | 249 | 643 | 904 | 753 |
| 10 | Tinicalm | 56.5 | 27.8 | 104 | 1 | sin_cara |  |  |  |  |  |
| 11 | byFloravance | 59.2 | 13.4 | 35 | 1 | sin_cara |  |  |  |  |  |
| 12 | Perdida Auditiva | 77.4 | 6.8 | 22 | 2 | sin_cara |  |  |  |  |  |
| 13 | Efectivo ySeguro | 77.7 | 7.2 | 24 | 2 | sin_cara |  |  |  |  |  |
| 14 | nnIn | 45.1 | 42.2 | 78 | 1 | sin_cara |  |  |  |  |  |
| 15 | Recupera | 31.9 | 95.6 | 404 | 1 | sin_cara |  |  |  |  |  |
| 16 | tu silencio | 46.5 | 81.0 | 285 | 1 | sin_cara |  |  |  |  |  |
| 17 | Recupera silencio | 35.4 | 82.0 | 287 | 2 | sin_cara |  |  |  |  |  |
| 18 | Garantia de 30 dias | 82.3 | 37.2 | 50 | 1 | sin_cara |  |  |  |  |  |
| 19 | Garantia de30 dias Com | 82.2 | 42.4 | 86 | 4 | sin_cara |  |  |  |  |  |
| 20 | Envio gratis | 93.8 | 23.7 | 64 | 1 | sin_cara |  |  |  |  |  |
| 21 | Tinicalm | 43.0 | 27.4 | 106 | 1 | sin_cara |  |  |  |  |  |
| 22 | byFloravance | 45.6 | 13.5 | 36 | 1 | sin_cara |  |  |  |  |  |
| 23 | Penbads | 67.1 | 5.4 | 20 | 1 | sin_cara |  |  |  |  |  |
| 24 | Recupera silencio | 24.9 | 78.5 | 279 | 2 | sin_cara |  |  |  |  |  |
| 25 | Perdida | 65.6 | 6.1 | 26 | 1 | sin_cara |  |  |  |  |  |
| 26 | Efectivo | 66.4 | 6.5 | 40 | 1 | sin_cara |  |  |  |  |  |
| 27 | Pidelo en Floravance.c | 88.6 | 51.5 | 62 | 1 | sin_cara |  |  |  |  |  |
| 28 | Haz clic en el boton d | 58.8 | 39.1 | 48 | 2 | sin_cara |  |  |  |  |  |
| 29 | Auditiv. | 65.5 | 5.3 | 16 | 1 | sin_cara |  |  |  |  |  |
| 30 | Garantiade30 dias | 74.6 | 36.1 | 44 | 1 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «Si sufres deTinnitus presta atencion» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('Barlow-Bold', 0.507), ('IBMPlexSansJP-Bold', 0.095), ('BeVietnamPro-Bold', 0.071)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.309), ('ZillaSlabHighlight-Bold', 0.253), ('HedvigLettersSans-Regular', 0.062)]`
- estilo_letra: `clara`
- color_letra: `#FBFBFC`
- trazo_rel_alto_letra: `0.087`
- contorno_oscuro_px: `8`
- contorno_color: `#2D2D2E`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#9F9FAB', 'desvio': 57.9}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#7B8585', 'contraste': 1.13, 'oscurece_anillo_1a6px': [-12.0, 4.0, 5.0, 3.5, 0.7, 0.8], 'sombra_corrida_px': [-24.3, 0.2], 'alto_tinta_px': 14, 'ancho_tinta_px': 183}`

### #5 · «Aplicacion transdermica» · t=8.9
![5](recortes/ev05_8.90.png)

- familia_tinta: `[('BeVietnamPro-ExtraBold', 0.618), ('Poppins-Bold', 0.348), ('TiltWarp[XROT,YROT]', 0.016)]`
- familia_tal_cual: `[('BM-HANNA', 0.633), ('ZillaSlabHighlight-Regular', 0.151), ('ZillaSlabHighlight-Bold', 0.069)]`
- estilo_letra: `clara`
- color_letra: `#FFFEFF`
- trazo_rel_alto_letra: `0.064`
- contorno_oscuro_px: `8`
- contorno_color: `#080608`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#B28960', 'desvio': 58.6}`
- mayusculas: `False`
- medida_casa: `{'positivo': False, 'color': '#74593C', 'contraste': 4.47, 'oscurece_anillo_1a6px': [21.2, 0.8, 3.7, 0.0, -0.3, 0.0], 'sombra_corrida_px': [-51.9, -1.7], 'alto_tinta_px': 14, 'ancho_tinta_px': 106}`

### #10 · «Tinicalm» · t=18.4
![10](recortes/ev10_18.40.png)

- familia_tinta: `[('EastSeaDokdo-Regular', 0.199), ('DaiBannaSIL-SemiBoldItalic', 0.174), ('Grenze-MediumItalic', 0.106)]`
- familia_tal_cual: `[('Redacted-Regular', 0.13), ('Pushster-Regular', 0.087), ('ZillaSlabHighlight-Regular', 0.073)]`
- estilo_letra: `clara`
- color_letra: `#E3EAF7`
- trazo_rel_alto_letra: `0.055`
- contorno_oscuro_px: `8`
- contorno_color: `#3D587E`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#0D73AF', 'desvio': 39.1}`
- mayusculas: `False`
- interlinea_rel: `1.26`
- tamano_renglones: `[0.0552, 0.0177]`

### #16 · «tu silencio» · t=19.4
![16](recortes/ev16_19.40.png)

- familia_tinta: `[('Creepster-Regular', 0.254), ('Butcherman-Regular', 0.216), ('PostNoBillsColombo-ExtraBold', 0.111)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.723), ('Redacted-Regular', 0.208), ('ZillaSlabHighlight-Regular', 0.021)]`
- estilo_letra: `oscura`
- color_letra: `#49440E`
- trazo_rel_alto_letra: `0.107`
- contorno_oscuro_px: `0`
- contorno_color: `#8A753B`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#485821', 'desvio': 64.7}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#F9DB9E', 'contraste': 1.12, 'oscurece_anillo_1a6px': [-13.7, -0.3, 0.3, 0.7, 0.7, 0.7], 'sombra_corrida_px': [16.6, 32.8], 'alto_tinta_px': 158, 'ancho_tinta_px': 574}`

### #21 · «Tinicalm» · t=22.4
![21](recortes/ev21_22.40.png)

- familia_tinta: `[('IMFeENit28P', 0.371), ('DaiBannaSIL-SemiBoldItalic', 0.136), ('RubikMarkerHatch-Regular', 0.055)]`
- familia_tal_cual: `[('Redacted-Regular', 0.597), ('ZillaSlabHighlight-Regular', 0.232), ('ZillaSlabHighlight-Bold', 0.144)]`
- estilo_letra: `clara`
- color_letra: `#E5EBFB`
- trazo_rel_alto_letra: `0.054`
- contorno_oscuro_px: `8`
- contorno_color: `#435D8E`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#1461AA', 'desvio': 36.4}`
- mayusculas: `False`

### #26 · «Efectivo» · t=22.9
![26](recortes/ev26_22.90.png)

- familia_tinta: `[('Redacted-Regular', 0.83), ('ZillaSlabHighlight-Regular', 0.117), ('FlowBlock-Regular', 0.02)]`
- familia_tal_cual: `[('Redacted-Regular', 0.934), ('ZillaSlabHighlight-Regular', 0.024), ('FlowBlock-Regular', 0.017)]`
- estilo_letra: `oscura`
- color_letra: `#1F210D`
- trazo_rel_alto_letra: `0.65`
- contorno_oscuro_px: `0`
- contorno_color: `#5D785F`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#4A4B13', 'desvio': 31.9}`
- mayusculas: `False`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | Si sufres deTinnitus prest |  | 3.07 | 1.6 | True | sufres | #469EB8 |
| 1 | ANATOMYII.POSTER |  | 5.03 | 0.75 | True | — |  |
| 2 | ANATOMYPOSTER |  | 5.03 | 0.65 | True | — |  |
| 3 | Miles depersonas estanhabl |  | 5.03 | 1.7 | True | — |  |
| 4 | Tinicalm |  | 5.03 | 0.5 | True | — |  |
| 5 | Aplicacion transdermica |  | 3.16 | 1.1 | True | Aplicacion | #CF9E60 |
| 6 | Tinicalm |  | 1.19 | 0.5 | True | — |  |
| 7 | Tinicalm |  | -0.04 | 0.5 | False | — |  |
| 8 | Actua directamente en el n |  | 3.13 | 1.75 | True | — |  |
| 9 | Teimaginastodas tus noches |  | 3.39 | 1.7 | True | — |  |
| 10 | Tinicalm |  | 4.03 | 0.5 | True | — |  |
| 11 | byFloravance |  | 4.06 | 0.6 | True | — |  |
| 12 | Perdida Auditiva |  | 4.06 | 0.75 | True | — |  |
| 13 | Efectivo ySeguro |  | 4.06 | 0.75 | True | — |  |
| 14 | nnIn |  | 0.49 | 0.5 | False | — |  |
| 15 | Recupera |  | 1.36 | 0.5 | True | — |  |
| 16 | tu silencio |  | 1.43 | 0.5 | True | — |  |
| 17 | Recupera silencio |  | 2.36 | 0.8 | True | — |  |
| 18 | Garantia de 30 dias |  | -0.04 | 0.7 | False | — |  |
| 19 | Garantia de30 dias Compra  |  | 4.51 | 4.15 | True | — |  |
| 20 | Envio gratis |  | 0.49 | 0.55 | False | — |  |
| 21 | Tinicalm |  | 3.38 | 0.5 | True | — |  |
| 22 | byFloravance |  | 3.41 | 0.6 | True | — |  |
| 23 | Penbads |  | 0.23 | 0.5 | False | — |  |
| 24 | Recupera silencio |  | 3.24 | 0.8 | True | — |  |
| 25 | Perdida |  | 3.24 | 0.5 | True | — |  |
| 26 | Efectivo |  | 3.24 | 0.5 | True | — |  |
| 27 | Pidelo en Floravance.com |  | 1.39 | 1.05 | True | — |  |
| 28 | Haz clic en el boton de MA |  | 2.24 | 1.6 | True | — |  |
| 29 | Auditiv. |  | 0.96 | 0.5 | True | — |  |
| 30 | Garantiade30 dias |  | 1.18 | 0.7 | True | — |  |


## Límites

- Sin transcripción: no hay eje 1b/4 contra la voz (pasar --transcript <json con words[{text,start,end}]>).
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
