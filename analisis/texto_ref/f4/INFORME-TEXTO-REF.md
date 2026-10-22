# Texto de la referencia · f4.mp4

- duración 25.73 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 37 eventos de texto (34 con curva de entrada medible)
- datos reusados del caché: OCR de 573345031cf958ab\_analisis\_work_sin_gemini\f4\ocr_denso.json; transcripción f4.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 3, 'fundido+entra_izq+pop': 2, 'fundido+pop': 2, 'fundido+baja': 1, 'fundido+baja+pop': 4, 'fundido+escala': 3, 'fundido+sube+pop': 1, 'fundido+entra_izq+escala': 1, 'fundido+sube+escala': 6, 'sube+escala': 1, 'corte': 7, 'pop': 1, 'fundido+sube': 2, 'fundido+baja+escala': 1, 'fundido+entra_der+pop': 1, 'fundido': 1}
- **easings**: {'in_out_cubic': 3, 'lineal': 8, 'out_cubic': 5, 'in_quad': 4, 'in_cubic': 5, 'out_quad': 2, 'n/a (corte)': 7}
- **duración de entrada (cuadros)**: mediana 14 · rango 0-26
- **entrada − inicio de la palabra (ms)**: mediana -234 · rango -493…280
- **relación con la cabeza**: {'al_costado_de_la_cara': 1, 'bajo_el_cuello': 1, 'sin_cara': 35}
- **y del centro del texto (%)**: mediana 59.1
- **familia (1.ª opción sobre la tinta)**: {'Chenla': 1, 'Splash-Regular': 1, 'InstrumentSans[wdth,wght]': 1, 'FiraSansCondensed-Black': 1, 'Inconsolata-ExtraCondensedBlack': 1, 'Redacted-Regular': 1}
- **lectura insuficiente**: 4
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.782, 'h_letra': 0.0297}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | EARANATOMY | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+sale_abajo+escala | 5 |
| 1 | 7 anos de tinnitus desapar | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido_corto | 15 |
| 2 | Tinnnitus | 4.307 | fundido+entra_izq+pop | 17 | in_out_cubic (0.255) | 0.49 | 0.954 | 1.0 | -32.0 | seco | fundido+sale_abajo+escala | 17 |
| 3 | Patch | 4.307 | fundido+pop | 17 | lineal (0.255) | 0.63 | 0.984 | -4.0 | 2.0 | seco | fundido | 21 |
| 4 | no pierdan la esperanza el | 4.307 | fundido+entra_izq+pop | 16 | out_cubic (0.202) | 0.35 | 1.122 | 19.0 | -56.0 | desenfoque | sale_abajo+pop | 20 |
| 5 | Tinnnitus | 4.507 | fundido+baja | 26 | out_cubic (0.18) | 0.18 | 0.99 | -19.0 | -4.0 |  | fundido+sale_abajo+escala | 19 |
| 6 | Patch | 4.507 | fundido+baja+pop | 26 | in_quad (0.12) | 0.24 | 1.301 | -135.0 | 26.0 |  | fundido+sale_arriba+pop | 19 |
| 7 | innnitus Patch | 5.007 | fundido+baja+pop | 26 | out_cubic (0.067) | 0.22 | 0.94 | -218.0 | -15.2 |  | fundido+sale_abajo+escala | 24 |
| 8 | o&Sale | 5.473 | fundido+escala | 25 | in_out_cubic (0.129) | 0.25 | 0.779 | 0.0 | 0.0 |  | fundido+pop | 23 |
| 9 | nnitus utch | 7.24 | fundido+sube+pop | 19 | in_cubic (0.07) | 0.17 | 1.464 | 82.2 | 2.0 |  | fundido+sale_abajo+escala | 19 |
| 10 | mesentiafrustradaytriste | 7.773 | fundido+escala | 13 | out_cubic (0.197) | 0.15 | 0.978 | 5.0 | -6.5 | seco | fundido+sale_der+pop | 20 |
| 11 | hasta que encontré los adh | 9.14 | fundido+entra_izq+escala | 18 | out_quad (0.237) | 0.36 | 0.291 | -11.0 | -70.0 |  | sale_abajo+escala | 19 |
| 12 | nnitus atch | 10.14 | fundido+sube+escala | 22 | lineal (0.293) | 0.22 | 0.526 | 119.0 | 0.0 | seco | fundido+sale_abajo+escala | 22 |
| 13 | Tinnnitus Patch | 12.04 | fundido+pop | 24 | in_out_cubic (0.253) | 0.27 | 1.559 | -8.0 | -10.0 |  | fundido_corto | 6 |
| 14 | se colocan aqui detras de  | 12.04 | sube+escala | 15 | in_cubic (0.337) | 1.0 | 0.449 | 57.0 | 0.0 | seco | corte | 0 |
| 15 | HeaftngWerecn | 13.673 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 16 | Tinicalm | 13.673 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba | 13 |
| 17 | byFloravance | 13.673 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba+pop | 17 |
| 18 | Perdida Auditiva | 13.673 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba+pop | 3 |
| 19 | Efectivo ySeguro | 13.673 | pop | 16 | in_cubic (0.275) | 0.99 | 1.057 | 6.9 | 0.0 | seco | fundido+sale_arriba+pop | 3 |
| 20 | Recupera tu silencio | 14.607 | fundido+sube+escala | 22 | in_cubic (0.345) | 0.18 | 0.326 | 59.0 | -4.0 |  | fundido+sale_arriba+escala | 15 |
| 21 | Recupera | 15.507 | fundido+sube | 15 | lineal (0.089) | 0.17 | 0.984 | 26.0 | 0.0 |  | fundido+sale_abajo | 6 |
| 22 | tu silencio | 15.507 | fundido+sube | 13 | lineal (0.079) | 0.22 | 0.919 | 23.0 | -2.0 |  | fundido+sale_der | 6 |
| 23 | Recupera silencio | 16.807 | fundido+baja+escala | 15 | in_cubic (0.102) | 0.17 | 0.613 | -166.0 | 7.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 24 | Garantia de 30 dias | 17.407 | corte | 1 | n/a (corte) (None) | 0.96 | 1.049 | 1.1 | 0.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 25 | Compra 2unidadesy llevate  | 18.14 | corte | 0 | n/a (corte) (None) | 0.99 | 0.978 | 1.0 | 0.0 | seco | corte | 0 |
| 26 | Envio gratis | 19.34 | corte | 1 | n/a (corte) (None) | 0.98 | 1.048 | 1.0 | 0.0 | zoom | fundido+sale_arriba+escala | 16 |
| 27 | Pealin | 19.94 | fundido+sube+escala | 11 | in_quad (0.1) | 0.18 | 0.511 | 48.0 | 0.0 |  | fundido+sale_arriba+escala | 10 |
| 28 | Efnira | 19.94 | fundido+sube+escala | 12 | lineal (0.073) | 0.2 | 0.173 | 75.0 | 0.0 |  | fundido+pop | 11 |
| 29 | Tinicalm | 20.007 | fundido+sube+escala | 12 | lineal (0.163) | 0.21 | 0.467 | 45.0 | 0.6 |  | no se aísla la letra (color) |  |
| 30 | byFloravance | 19.973 | fundido+sube+escala | 13 | out_quad (0.132) | 0.38 | 0.491 | 71.0 | 0.0 |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 31 | Perdida | 20.007 | fundido+baja+pop | 12 | in_quad (0.085) | 0.17 | 1.405 | -34.6 | 2.0 |  | fundido+sale_arriba+pop | 5 |
| 32 | Efectivo | 20.073 | fundido+baja+pop | 10 | lineal (0.047) | 0.21 | 1.909 | -60.0 | 0.0 |  | fundido+escala | 5 |
| 33 | Pidelo en Floravance.com | 19.973 | fundido+entra_der+pop | 21 | out_cubic (0.226) | 0.32 | 0.856 | 4.0 | 19.0 | seco | fundido+escala | 7 |
| 34 | Haz clic en el boton de MA | 21.807 | fundido | 8 | lineal (0.118) | 0.33 | 0.971 | 4.0 | -6.0 |  | fundido+sale_abajo+pop | 5 |
| 35 | Segutn | 23.0 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  | seco | fundido+pop | 7 |
| 36 | Garantiade30dias | 23.473 | fundido+escala | 3 | in_quad (0.128) | 0.38 | 0.714 | 11.0 | -1.9 |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | EARANATOMY | 0.0 | 4.433 | 4.43 | — |  |  |  |
| 1 | 7 anos de tinnitus desapar | 0.0 | 4.267 | 4.27 | — |  |  | 0.0 |
| 2 | Tinnnitus | 4.307 | 4.833 | 0.53 | — |  |  | 4.31 |
| 3 | Patch | 4.307 | 4.967 | 0.66 | — |  |  | 0.0 |
| 4 | no pierdan la esperanza el | 4.307 | 7.4 | 3.09 | pierdan la esperanza. El pitid | -493 | 100 | 0.0 |
| 5 | Tinnnitus | 4.507 | 5.333 | 0.83 | — |  |  | 0.2 |
| 6 | Patch | 4.507 | 5.367 | 0.86 | — |  |  | 0.0 |
| 7 | innnitus Patch | 5.007 | 7.5 | 2.49 | — |  |  | 0.5 |
| 8 | o&Sale | 5.473 | 7.467 | 1.99 | — |  |  | 0.47 |
| 9 | nnitus utch | 7.24 | 7.867 | 0.63 | — |  |  | 1.77 |
| 10 | mesentiafrustradaytriste | 7.773 | 9.4 | 1.63 | sentía frustrada | -267 | 520 | 0.53 |
| 11 | hasta que encontré los adh | 9.14 | 11.433 | 2.29 | hasta que encontré los adhesiv | -200 | 93 | 1.37 |
| 12 | nnitus atch | 10.14 | 11.467 | 1.33 | — |  |  | 1.0 |
| 13 | Tinnnitus Patch | 12.04 | 13.633 | 1.59 | — |  |  | 1.9 |
| 14 | se colocan aqui detras de  | 12.04 | 13.633 | 1.59 | Se colocan aquí detrás de la o | 280 | -7 | 0.0 |
| 15 | HeaftngWerecn | 13.673 | 13.633 | -0.04 | — |  |  | 1.63 |
| 16 | Tinicalm | 13.673 | 20.3 | 6.63 | — |  |  | 0.0 |
| 17 | byFloravance | 13.673 | 20.367 | 6.69 | — |  |  | 0.0 |
| 18 | Perdida Auditiva | 13.673 | 19.967 | 6.29 | — |  |  | 0.0 |
| 19 | Efectivo ySeguro | 13.673 | 19.967 | 6.29 | — |  |  | 0.0 |
| 20 | Recupera tu silencio | 14.607 | 15.7 | 1.09 | — |  |  | 0.93 |
| 21 | Recupera | 15.507 | 16.9 | 1.39 | — |  |  | 0.9 |
| 22 | tu silencio | 15.507 | 16.9 | 1.39 | — |  |  | 0.0 |
| 23 | Recupera silencio | 16.807 | 25.25 | 8.44 | — |  |  | 1.3 |
| 24 | Garantia de 30 dias | 17.407 | 18.25 | 0.84 | — |  |  | 0.6 |
| 25 | Compra 2unidadesy llevate  | 18.14 | 24.967 | 6.83 | — |  |  | 0.73 |
| 26 | Envio gratis | 19.34 | 20.4 | 1.06 | — |  |  | 1.2 |
| 27 | Pealin | 19.94 | 20.2 | 0.26 | — |  |  | 0.6 |
| 28 | Efnira | 19.94 | 20.233 | 0.29 | — |  |  | 0.0 |
| 29 | Tinicalm | 20.007 | 25.25 | 5.24 | — |  |  | 0.07 |
| 30 | byFloravance | 19.973 | 25.25 | 5.28 | — |  |  | -0.03 |
| 31 | Perdida | 20.007 | 25.233 | 5.23 | — |  |  | 0.03 |
| 32 | Efectivo | 20.073 | 25.233 | 5.16 | — |  |  | 0.07 |
| 33 | Pidelo en Floravance.com | 19.973 | 21.933 | 1.96 | — |  |  | -0.1 |
| 34 | Haz clic en el boton de MA | 21.807 | 25.233 | 3.43 | — |  |  | 1.83 |
| 35 | Segutn | 23.0 | 23.467 | 0.47 | — |  |  | 1.19 |
| 36 | Garantiade30dias | 23.473 | 25.25 | 1.78 | — |  |  | 0.47 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-719 y 857-1280
# transiciones detectadas con señal clara: 25
# n=25
# onset_ms (pico de cambio - inicio whisper de la palabra): media=40.0 mediana=66.7 min=-67 max=100
# height del pico (px), n=25: media=421.7 min=415 max=422 mediana=422
# width del pico (px), n=25: media=715.9 min=671 max=718 mediana=718
# duracion hasta asentar (ms desde el pico), n=12: media=144.4 min=67 max=300
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | EARANATOMY | 23.8 | 21.5 | 52 | 1 | al_costado_de_la_cara | 101 | 409 | 420 | 408 | 1026 |
| 1 | 7 anos de tinnitus des | 53.5 | 68.9 | 75 | 2 | bajo_el_cuello | 58 | 409 | 420 | 408 | 1026 |
| 2 | Tinnnitus | 28.1 | 36.5 | 148 | 1 | sin_cara |  |  |  |  |  |
| 3 | Patch | 32.0 | 21.9 | 78 | 1 | sin_cara |  |  |  |  |  |
| 4 | no pierdan la esperanz | 78.2 | 73.3 | 63 | 2 | sin_cara |  |  |  |  |  |
| 5 | Tinnnitus | 34.7 | 39.8 | 170 | 1 | sin_cara |  |  |  |  |  |
| 6 | Patch | 39.0 | 23.1 | 84 | 1 | sin_cara |  |  |  |  |  |
| 7 | innnitus Patch | 49.1 | 33.9 | 94 | 2 | sin_cara |  |  |  |  |  |
| 8 | o&Sale | 76.6 | 10.1 | 44 | 1 | sin_cara |  |  |  |  |  |
| 9 | nnitus utch | 57.5 | 25.2 | 87 | 2 | sin_cara |  |  |  |  |  |
| 10 | mesentiafrustradaytris | 78.2 | 59.6 | 56 | 1 | sin_cara |  |  |  |  |  |
| 11 | hasta que encontré los | 78.1 | 75.6 | 60 | 2 | sin_cara |  |  |  |  |  |
| 12 | nnitus atch | 41.9 | 21.7 | 95 | 2 | sin_cara |  |  |  |  |  |
| 13 | Tinnnitus Patch | 37.6 | 39.5 | 98 | 2 | sin_cara |  |  |  |  |  |
| 14 | se colocan aqui detras | 78.2 | 79.4 | 64 | 1 | sin_cara |  |  |  |  |  |
| 15 | HeaftngWerecn | 63.6 | 19.1 | 60 | 1 | sin_cara |  |  |  |  |  |
| 16 | Tinicalm | 54.8 | 28.0 | 164 | 1 | sin_cara |  |  |  |  |  |
| 17 | byFloravance | 59.1 | 13.5 | 36 | 1 | sin_cara |  |  |  |  |  |
| 18 | Perdida Auditiva | 77.4 | 6.7 | 22 | 2 | sin_cara |  |  |  |  |  |
| 19 | Efectivo ySeguro | 77.6 | 7.1 | 22 | 2 | sin_cara |  |  |  |  |  |
| 20 | Recupera tu silencio | 37.6 | 94.8 | 504 | 1 | sin_cara |  |  |  |  |  |
| 21 | Recupera | 30.6 | 96.1 | 420 | 1 | sin_cara |  |  |  |  |  |
| 22 | tu silencio | 45.0 | 92.9 | 287 | 1 | sin_cara |  |  |  |  |  |
| 23 | Recupera silencio | 25.0 | 79.5 | 280 | 2 | sin_cara |  |  |  |  |  |
| 24 | Garantia de 30 dias | 82.3 | 37.2 | 50 | 1 | sin_cara |  |  |  |  |  |
| 25 | Compra 2unidadesy llev | 83.9 | 47.0 | 70 | 4 | sin_cara |  |  |  |  |  |
| 26 | Envio gratis | 91.3 | 23.5 | 64 | 1 | sin_cara |  |  |  |  |  |
| 27 | Pealin | 70.1 | 5.9 | 20 | 1 | sin_cara |  |  |  |  |  |
| 28 | Efnira | 70.3 | 6.9 | 24 | 1 | sin_cara |  |  |  |  |  |
| 29 | Tinicalm | 43.0 | 27.4 | 106 | 1 | sin_cara |  |  |  |  |  |
| 30 | byFloravance | 45.6 | 13.5 | 34 | 1 | sin_cara |  |  |  |  |  |
| 31 | Perdida | 66.0 | 6.1 | 22 | 2 | sin_cara |  |  |  |  |  |
| 32 | Efectivo | 66.3 | 6.7 | 41 | 1 | sin_cara |  |  |  |  |  |
| 33 | Pidelo en Floravance.c | 88.3 | 51.5 | 60 | 1 | sin_cara |  |  |  |  |  |
| 34 | Haz clic en el boton d | 58.9 | 41.9 | 50 | 2 | sin_cara |  |  |  |  |  |
| 35 | Segutn | 66.9 | 5.4 | 16 | 1 | sin_cara |  |  |  |  |  |
| 36 | Garantiade30dias | 74.6 | 36.1 | 44 | 1 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «EARANATOMY» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('Chenla', 0.043), ('Content-Bold', 0.04), ('Poppins-ThinItalic', 0.013)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.628), ('ZillaSlabHighlight-Bold', 0.21), ('ReemKufi[wght]', 0.016)]`
- estilo_letra: `oscura`
- color_letra: `#3B423D`
- trazo_rel_alto_letra: `0.078`
- contorno_oscuro_px: `0`
- contorno_color: `#808482`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#C8CBC9', 'desvio': 63.9}`
- mayusculas: `True`

### #7 · «innnitus Patch» · t=5.9
![7](recortes/ev07_5.90.png)

- familia_tinta: `[('Splash-Regular', 0.113), ('RubikGlitch-Regular', 0.102), ('RubikMarkerHatch-Regular', 0.096)]`
- familia_tal_cual: `[('Redacted-Regular', 0.666), ('ZillaSlabHighlight-Regular', 0.217), ('ZillaSlabHighlight-Bold', 0.058)]`
- estilo_letra: `clara`
- color_letra: `#D9EEFF`
- trazo_rel_alto_letra: `0.072`
- contorno_oscuro_px: `6`
- contorno_color: `#B4CEE3`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#929FDE', 'desvio': 45.6}`
- mayusculas: `False`
- interlinea_rel: `0.82`
- tamano_renglones: `[0.05, 0.0511]`
- medida_casa: `no hay cuadro limpio cerca`

### #14 · «se colocan aqui detras de la oreja y» · t=12.9
![14](recortes/ev14_12.90.png)

- familia_tinta: `[('InstrumentSans[wdth,wght]', 0.69), ('SchibstedGrotesk[wght]', 0.15), ('Almarai-Light', 0.074)]`
- familia_tal_cual: `[('InstrumentSans[wdth,wght]', 0.525), ('DidactGothic-Regular', 0.375), ('PlusJakartaSans[wght]', 0.026)]`
- estilo_letra: `oscura`
- color_letra: `#040404`
- trazo_rel_alto_letra: `0.053`
- contorno_oscuro_px: `0`
- contorno_color: `#FBFBFB`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 0.9}`
- mayusculas: `False`
- medida_casa: `no hay cuadro limpio cerca`

### #20 · «Recupera tu silencio» · t=15.4
![20](recortes/ev20_15.40.png)

- familia_tinta: `[('FiraSansCondensed-Black', 0.237), ('IBMPlexSerif-SemiBold', 0.031), ('Butcherman-Regular', 0.03)]`
- familia_tal_cual: `[('Redacted-Regular', 0.932), ('ZillaSlabHighlight-Bold', 0.054), ('BowlbyOne-Regular', 0.004)]`
- estilo_letra: `oscura`
- color_letra: `#473F0E`
- trazo_rel_alto_letra: `0.06`
- contorno_oscuro_px: `0`
- contorno_color: `#877432`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#7F9446', 'desvio': 66.4}`
- mayusculas: `False`
- interlinea_rel: `1.36`
- tamano_renglones: `[0.199, 0.0698]`
- medida_casa: `{'positivo': True, 'color': '#FADB9C', 'contraste': 1.02, 'oscurece_anillo_1a6px': [-15.3, -1.3, 1.0, 1.3, 1.0, 1.0], 'sombra_corrida_px': [2.8, 23.0], 'alto_tinta_px': 335, 'ancho_tinta_px': 627}`

### #25 · «Compra 2unidadesy llevate la tercera gratis Envio gratis Pidelo en Floravance.com» · t=18.9
![25](recortes/ev25_18.90.png)

- familia_tinta: `[('Inconsolata-ExtraCondensedBlack', 0.142), ('Almarai-Bold', 0.124), ('IBMPlexSansDevanagari-Thin', 0.075)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.813), ('Redacted-Regular', 0.132), ('ZillaSlabHighlight-Bold', 0.033)]`
- estilo_letra: `oscura`
- color_letra: `#352D07`
- trazo_rel_alto_letra: `0.271`
- contorno_oscuro_px: `0`
- contorno_color: `#CFBA8A`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#32340D', 'desvio': 52.5}`
- mayusculas: `False`
- interlinea_rel: `1.17`
- tamano_renglones: `[0.025, 0.0302, 0.0323]`

### #31 · «Perdida» · t=20.9
![31](recortes/ev31_20.90.png)

- familia_tinta: `[('Redacted-Regular', 0.755), ('ZillaSlabHighlight-Regular', 0.172), ('ZillaSlabHighlight-Bold', 0.045)]`
- familia_tal_cual: `[('Redacted-Regular', 0.859), ('ZillaSlabHighlight-Regular', 0.059), ('FlowCircular-Regular', 0.023)]`
- estilo_letra: `oscura`
- color_letra: `#22280F`
- trazo_rel_alto_letra: `1.394`
- contorno_oscuro_px: `0`
- contorno_color: `#5C6C52`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#464A16', 'desvio': 28.1}`
- mayusculas: `False`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | EARANATOMY |  | 4.43 | 0.5 | True | — |  |
| 1 | 7 anos de tinnitus desapar |  | 4.27 | 1.75 | True | — |  |
| 2 | Tinnnitus |  | 0.53 | 0.5 | True | — |  |
| 3 | Patch |  | 0.66 | 0.5 | True | — |  |
| 4 | no pierdan la esperanza el | 0.92 | 3.09 | 2.25 | True | parecianotenerfin | #5380CE |
| 5 | Tinnnitus |  | 0.83 | 0.5 | True | — |  |
| 6 | Patch |  | 0.86 | 0.5 | True | — |  |
| 7 | innnitus Patch |  | 2.49 | 0.65 | True | — |  |
| 8 | o&Sale |  | 1.99 | 0.5 | True | — |  |
| 9 | nnitus utch |  | 0.63 | 0.5 | True | — |  |
| 10 | mesentiafrustradaytriste | 0.75 | 1.63 | 1.2 | True | — |  |
| 11 | hasta que encontré los adh | 0.95 | 2.29 | 1.8 | True | — |  |
| 12 | nnitus atch |  | 1.33 | 0.5 | True | — |  |
| 13 | Tinnnitus Patch |  | 1.59 | 0.7 | True | — |  |
| 14 | se colocan aqui detras de  | 0.97 | 1.59 | 1.45 | True | — |  |
| 15 | HeaftngWerecn |  | -0.04 | 0.65 | False | — |  |
| 16 | Tinicalm |  | 6.63 | 0.5 | True | — |  |
| 17 | byFloravance |  | 6.69 | 0.6 | True | — |  |
| 18 | Perdida Auditiva |  | 6.29 | 0.75 | True | — |  |
| 19 | Efectivo ySeguro |  | 6.29 | 0.75 | True | — |  |
| 20 | Recupera tu silencio |  | 1.09 | 0.9 | True | — |  |
| 21 | Recupera |  | 1.39 | 0.5 | True | — |  |
| 22 | tu silencio |  | 1.39 | 0.5 | True | — |  |
| 23 | Recupera silencio |  | 8.44 | 0.8 | True | — |  |
| 24 | Garantia de 30 dias |  | 0.84 | 0.7 | True | — |  |
| 25 | Compra 2unidadesy llevate  |  | 6.83 | 3.45 | True | Compra, 2unidadesy, llevate, la, tercera, gratis, Envio, gratis, Pidelo, en | #B49D58 |
| 26 | Envio gratis |  | 1.06 | 0.55 | True | — |  |
| 27 | Pealin |  | 0.26 | 0.5 | False | — |  |
| 28 | Efnira |  | 0.29 | 0.5 | False | — |  |
| 29 | Tinicalm |  | 5.24 | 0.5 | True | — |  |
| 30 | byFloravance |  | 5.28 | 0.6 | True | — |  |
| 31 | Perdida |  | 5.23 | 0.5 | True | — |  |
| 32 | Efectivo |  | 5.16 | 0.5 | True | — |  |
| 33 | Pidelo en Floravance.com |  | 1.96 | 1.05 | True | — |  |
| 34 | Haz clic en el boton de MA |  | 3.43 | 1.6 | True | — |  |
| 35 | Segutn |  | 0.47 | 0.5 | False | — |  |
| 36 | Garantiade30dias |  | 1.78 | 0.7 | True | — |  |


## Límites

- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
