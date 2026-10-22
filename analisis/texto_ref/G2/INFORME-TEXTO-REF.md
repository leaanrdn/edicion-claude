# Texto de la referencia · G2.mp4

- duración 42.0 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 38 eventos de texto (36 con curva de entrada medible)
- datos reusados del caché: OCR de 1f9c4b46a236fab3\_analisis\_work_sin_gemini\G2\ocr_denso.json; transcripción G2.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 2, 'corte': 9, 'fundido_corto': 2, 'fundido+sube+pop': 3, 'fundido+sube+escala': 7, 'fundido+entra_der+escala': 1, 'escala': 1, 'sube+pop': 1, 'sube+escala': 2, 'fundido+baja+escala': 3, 'fundido+sube': 1, 'baja+escala': 1, 'fundido+baja+pop': 2, 'fundido+pop': 1, 'fundido+suma_palabras': 1, 'fundido': 1}
- **easings**: {'n/a (corte)': 9, 'back_out': 4, 'out_cubic': 2, 'lineal': 4, 'in_cubic': 7, 'out_quad': 6, 'in_quad': 3, 'in_out_cubic': 1}
- **duración de entrada (cuadros)**: mediana 11 · rango 0-25
- **entrada − inicio de la palabra (ms)**: mediana -67 · rango -487…487
- **relación con la cabeza**: {'sin_cara': 25, 'SOBRE_LA_CARA': 6, 'bajo_el_cuello': 7}
- **y del centro del texto (%)**: mediana 65.1
- **familia (1.ª opción sobre la tinta)**: {'KantumruyPro[wght]': 1, 'Almarai-Light': 1, 'Roboto-Light': 1, 'Taviraj-BlackItalic': 1, 'ZillaSlabHighlight-Bold': 1, 'ZillaSlabHighlight-Regular': 1}
- **lectura insuficiente**: 10
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.281, 'h_letra': 0.037}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Asi seven 7 anos de tinnit | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 1 | Los pitidos en mi ofdo son | 4.007 | corte | 0 | n/a (corte) (None) | 1.0 | 1.004 | 1.0 | 2.0 | desenfoque | no se aísla la letra (color) |  |
| 2 | Hoy es mi primer dia de te | 8.473 | fundido_corto | 8 | back_out (0.198) | 1.0 | 1.0 | 2.0 | 4.0 | seco | corte | 1 |
| 3 | Tinicalm | 8.473 | corte | 0 | n/a (corte) (None) | 0.98 | 1.0 | 0.0 | 0.0 | seco | fundido_corto | 19 |
| 4 | Tinicalm | 9.04 | fundido+sube+pop | 24 | out_cubic (0.157) | 0.32 | 0.674 | 44.0 | 12.0 |  | fundido+sale_abajo+escala | 22 |
| 5 | by Flarciunce | 8.973 | fundido+sube+escala | 25 | out_cubic (0.116) | 0.18 | 0.613 | 59.1 | 0.0 |  | fundido_corto | 18 |
| 6 | Un Parche al dia detras de | 11.873 | fundido+entra_der+escala | 11 | back_out (0.167) | 0.59 | 0.812 | -16.0 | 58.0 | seco | corte | 0 |
| 7 | la oreja | 11.873 | fundido+sube+pop | 12 | lineal (0.193) | 0.61 | 0.782 | 22.0 | -2.0 | seco | corte | 1 |
| 8 | VOLVEMOS EN 30 DIAS A VER  | 15.073 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 9 | DiA 30: Ahora mis noches s | 18.24 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 10 | enlasnochesesos | 23.307 | escala | 12 | in_cubic (0.205) | 1.0 | 0.874 | 11.0 | 0.0 | seco | fundido+sale_abajo+escala | 12 |
| 11 | pitidos se hacian mas fuer | 24.073 | fundido+sube+escala | 22 | in_cubic (0.118) | 0.2 | 0.549 | 63.0 | 0.0 | seco | sale_abajo+escala | 9 |
| 12 | 30 dias con esto y por fin | 26.707 | sube+pop | 16 | out_quad (0.176) | 1.0 | 0.594 | 52.0 | 2.0 | seco | fundido+sale_abajo+escala | 15 |
| 13 | anos son los parches | 28.74 | fundido+sube+escala | 19 | in_cubic (0.421) | 0.38 | 0.547 | 43.4 | -2.0 | seco | fundido+sale_abajo+escala | 15 |
| 14 | tinicalmdefloravance | 29.873 | fundido+sube+escala | 8 | in_quad (0.176) | 0.5 | 0.423 | 56.0 | 0.0 |  | fundido+sale_izq+escala | 16 |
| 15 | te dejo abajo el boton | 31.173 | fundido+sube+pop | 16 | out_quad (0.21) | 0.51 | 0.801 | 73.2 | 10.0 | seco | escala | 7 |
| 16 | mas informacion para que c | 32.04 | sube+escala | 8 | out_quad (0.093) | 0.99 | 0.534 | 69.0 | 0.0 | seco | corte | 0 |
| 17 | Tinicalm | 33.373 | corte | 0 | n/a (corte) (None) | 1.0 | 0.993 | 1.0 | 0.0 | seco | fin del video |  |
| 18 | byFloravance | 33.373 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fin del video |  |
| 19 | Perdida Auditiva | 33.373 | fundido_corto | 5 | back_out (0.153) | 1.0 | 1.048 | 0.4 | 0.0 | seco | sale_abajo+pop | 6 |
| 20 | Efectivo ySeguro | 33.373 | corte | 0 | n/a (corte) (None) | 0.99 | 1.001 | -0.2 | 0.0 | seco | fundido+sale_arriba+pop | 6 |
| 21 | naIin | 34.007 | fundido+baja+escala | 11 | in_cubic (1.136) | 0.23 | 0.322 | -21.0 | 0.0 |  | fundido+pop | 16 |
| 22 | Recupera ciloncio | 34.04 | fundido+sube+escala | 24 | in_quad (0.179) | 0.19 | 0.316 | 99.0 | -4.0 |  | fundido+sale_arriba+escala | 16 |
| 23 | Recupera silencio | 34.507 | fundido+sube | 15 | out_quad (0.087) | 0.23 | 0.976 | 66.0 | 0.0 |  | fundido+sale_arriba+pop | 15 |
| 24 | tu silencio | 34.507 | fundido+sube+escala | 14 | lineal (0.071) | 0.22 | 0.849 | 39.0 | -2.0 |  | fundido+sale_abajo | 11 |
| 25 | Garantia de 30 dias | 36.04 | baja+escala | 16 | in_cubic (0.358) | 0.97 | 0.253 | -62.0 | -2.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 26 | Garantia de 30 dias Compra | 36.573 | corte | 0 | n/a (corte) (None) | 0.99 | 0.982 | 0.8 | 0.0 | seco | fundido+sale_arriba+escala | 15 |
| 27 | Envio gratis | 37.44 | sube+escala | 13 | in_cubic (0.255) | 1.19 | 0.221 | 50.0 | -32.1 | zoom | fundido+sale_arriba+escala | 18 |
| 28 | Recupera silencio | 38.04 | fundido+sube+escala | 24 | lineal (0.111) | 0.16 | 0.798 | 117.0 | -16.0 |  | fin del video |  |
| 29 | Perdida | 38.007 | fundido+baja+pop | 5 | in_quad (0.092) | 0.19 | 1.61 | -34.0 | 0.0 |  | fin del video |  |
| 30 | Efectivo | 37.973 | fundido+pop | 7 | back_out (3.882) | 0.16 | 1.061 | 1.0 | 0.0 |  | fin del video |  |
| 31 | Anditiva | 37.973 | fundido+suma_palabras | 7 | lineal (0.053) | 0.2 | 1.038 | -2.0 | -10.0 |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 32 | Garantia de30 dias Compra  | 37.973 | fundido+baja+escala | 17 | out_quad (0.207) | 0.41 | 0.904 | -21.0 | -18.0 | seco | fundido | 2 |
| 33 | Pidelo en Floravance.com | 37.973 | fundido+baja+pop | 13 | in_out_cubic (0.562) | 0.25 | 1.015 | -26.0 | 8.0 | seco | fundido+pop | 14 |
| 34 | Haz clic en el boton de MA | 39.207 | fundido | 5 | out_quad (0.122) | 0.43 | 0.979 | 1.0 | -6.0 | seco | fin del video |  |
| 35 | Seguto | 40.34 | corte | 1 | n/a (corte) (None) | 0.25 | 1.0 | 0.0 | 0.0 | seco | fundido+pop | 5 |
| 36 | Compra 2unidadesy llevate  | 40.007 | fundido+baja+escala | 25 | in_cubic (0.066) | 0.44 | 0.598 | -49.0 | 24.4 |  | fin del video |  |
| 37 | Garantiade30dias | 41.0 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | fin del video |  |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | Asi seven 7 anos de tinnit | 0.0 | 3.967 | 3.97 | — |  |  |  |
| 1 | Los pitidos en mi ofdo son | 4.007 | 8.25 | 4.24 | — |  |  | 4.01 |
| 2 | Hoy es mi primer dia de te | 8.473 | 11.867 | 3.39 | — |  |  | 4.47 |
| 3 | Tinicalm | 8.473 | 11.867 | 3.39 | — |  |  | 0.0 |
| 4 | Tinicalm | 9.04 | 9.933 | 0.89 | — |  |  | 0.57 |
| 5 | by Flarciunce | 8.973 | 11.867 | 2.89 | — |  |  | -0.07 |
| 6 | Un Parche al dia detras de | 11.873 | 15.033 | 3.16 | — |  |  | 2.9 |
| 7 | la oreja | 11.873 | 11.867 | -0.01 | — |  |  | 0.0 |
| 8 | VOLVEMOS EN 30 DIAS A VER  | 15.073 | 18.2 | 3.13 | — |  |  | 3.2 |
| 9 | DiA 30: Ahora mis noches s | 18.24 | 23.267 | 5.03 | — |  |  | 3.17 |
| 10 | enlasnochesesos | 23.307 | 24.1 | 0.79 | noches esos | -333 | -80 | 5.07 |
| 11 | pitidos se hacian mas fuer | 24.073 | 26.067 | 1.99 | pitidos se hacían más fuertes  | -107 | 187 | 0.77 |
| 12 | 30 dias con esto y por fin | 26.707 | 28.833 | 2.13 | 30 días con esto y por fin des | 487 | 413 | 2.63 |
| 13 | anos son los parches | 28.74 | 29.9 | 1.16 | años. Son los parches | 20 | -40 | 2.03 |
| 14 | tinicalmdefloravance | 29.873 | 31.233 | 1.36 | de Floravances. | -487 | 233 | 1.13 |
| 15 | te dejo abajo el boton | 31.173 | 32.0 | 0.83 | Te dejo abajo el botón | -67 | -20 | 1.3 |
| 16 | mas informacion para que c | 32.04 | 33.333 | 1.29 | más información para que consi | 20 | -127 | 0.87 |
| 17 | Tinicalm | 33.373 | 41.75 | 8.38 | — |  |  | 1.33 |
| 18 | byFloravance | 33.373 | 41.75 | 8.38 | — |  |  | 0.0 |
| 19 | Perdida Auditiva | 33.373 | 38.0 | 4.63 | — |  |  | 0.0 |
| 20 | Efectivo ySeguro | 33.373 | 38.0 | 4.63 | — |  |  | 0.0 |
| 21 | naIin | 34.007 | 34.467 | 0.46 | — |  |  | 0.63 |
| 22 | Recupera ciloncio | 34.04 | 34.767 | 0.73 | — |  |  | 0.03 |
| 23 | Recupera silencio | 34.507 | 38.3 | 3.79 | — |  |  | 0.47 |
| 24 | tu silencio | 34.507 | 35.9 | 1.39 | — |  |  | 0.0 |
| 25 | Garantia de 30 dias | 36.04 | 36.75 | 0.71 | — |  |  | 1.53 |
| 26 | Garantia de 30 dias Compra | 36.573 | 38.3 | 1.73 | — |  |  | 0.53 |
| 27 | Envio gratis | 37.44 | 38.0 | 0.56 | — |  |  | 0.87 |
| 28 | Recupera silencio | 38.04 | 41.75 | 3.71 | — |  |  | 0.6 |
| 29 | Perdida | 38.007 | 41.75 | 3.74 | — |  |  | -0.03 |
| 30 | Efectivo | 37.973 | 41.75 | 3.78 | — |  |  | -0.03 |
| 31 | Anditiva | 37.973 | 38.75 | 0.78 | — |  |  | 0.0 |
| 32 | Garantia de30 dias Compra  | 37.973 | 40.4 | 2.43 | — |  |  | 0.0 |
| 33 | Pidelo en Floravance.com | 37.973 | 39.467 | 1.49 | — |  |  | 0.0 |
| 34 | Haz clic en el boton de MA | 39.207 | 41.75 | 2.54 | — |  |  | 1.23 |
| 35 | Seguto | 40.34 | 40.4 | 0.06 | — |  |  | 1.13 |
| 36 | Compra 2unidadesy llevate  | 40.007 | 41.75 | 1.74 | — |  |  | -0.33 |
| 37 | Garantiade30dias | 41.0 | 41.75 | 0.75 | — |  |  | 0.99 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-714 y 815-972
# transiciones detectadas con señal clara: 44
# n=44
# onset_ms (pico de cambio - inicio whisper de la palabra): media=13.6 mediana=0.0 min=-67 max=100
# height del pico (px), n=44: media=144.0 min=81 max=156 mediana=154.0
# width del pico (px), n=44: media=668.8 min=243 max=713 mediana=695.0
# duracion hasta asentar (ms desde el pico), n=19: media=168.4 min=67 max=233
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Asi seven 7 anos de ti | 28.1 | 78.7 | 75 | 2 | sin_cara |  |  |  |  |  |
| 1 | Los pitidos en mi ofdo | 28.1 | 73.5 | 79 | 3 | sin_cara |  |  |  |  |  |
| 2 | Hoy es mi primer dia d | 27.0 | 69.5 | 77 | 3 | SOBRE_LA_CARA | -24 | 416 | 320 | 610 | 603 |
| 3 | Tinicalm | 59.3 | 28.5 | 120 | 1 | SOBRE_LA_CARA | -87 | 416 | 320 | 610 | 603 |
| 4 | Tinicalm | 57.4 | 29.8 | 124 | 1 | SOBRE_LA_CARA | -106 | 382 | 341 | 619 | 630 |
| 5 | by Flarciunce | 60.7 | 14.6 | 62 | 1 | SOBRE_LA_CARA | -12 | 382 | 341 | 619 | 630 |
| 6 | Un Parche al dia detra | 27.2 | 73.5 | 78 | 2 | SOBRE_LA_CARA | -30 | 333 | 382 | 570 | 575 |
| 7 | la oreja | 29.2 | 21.5 | 78 | 1 | SOBRE_LA_CARA | -30 | 333 | 382 | 570 | 575 |
| 8 | VOLVEMOS EN 30 DIAS A  | 26.7 | 87.2 | 73 | 2 | sin_cara |  |  |  |  |  |
| 9 | DiA 30: Ahora mis noch | 26.7 | 80.4 | 80 | 2 | sin_cara |  |  |  |  |  |
| 10 | enlasnochesesos | 78.1 | 42.9 | 52 | 1 | bajo_el_cuello | 242 | 417 | 333 | 554 | 688 |
| 11 | pitidos se hacian mas  | 78.1 | 76.7 | 63 | 2 | bajo_el_cuello | 199 | 428 | 315 | 517 | 683 |
| 12 | 30 dias con esto y por | 78.0 | 80.1 | 62 | 2 | bajo_el_cuello | 171 | 432 | 295 | 544 | 655 |
| 13 | anos son los parches | 78.2 | 48.1 | 62 | 1 | bajo_el_cuello | 205 | 424 | 305 | 554 | 655 |
| 14 | tinicalmdefloravance | 78.2 | 48.9 | 54 | 1 | bajo_el_cuello | 209 | 425 | 302 | 550 | 655 |
| 15 | te dejo abajo el boton | 78.2 | 49.0 | 62 | 1 | bajo_el_cuello | 232 | 454 | 278 | 533 | 682 |
| 16 | mas informacion para q | 78.2 | 80.3 | 65 | 2 | bajo_el_cuello | 162 | 427 | 301 | 557 | 646 |
| 17 | Tinicalm | 53.2 | 27.8 | 104 | 1 | sin_cara |  |  |  |  |  |
| 18 | byFloravance | 55.9 | 13.7 | 38 | 1 | sin_cara |  |  |  |  |  |
| 19 | Perdida Auditiva | 77.3 | 6.7 | 21 | 2 | sin_cara |  |  |  |  |  |
| 20 | Efectivo ySeguro | 77.7 | 7.2 | 23 | 2 | sin_cara |  |  |  |  |  |
| 21 | naIin | 45.2 | 47.2 | 100 | 1 | sin_cara |  |  |  |  |  |
| 22 | Recupera ciloncio | 40.4 | 94.8 | 312 | 2 | sin_cara |  |  |  |  |  |
| 23 | Recupera silencio | 35.4 | 82.6 | 287 | 2 | sin_cara |  |  |  |  |  |
| 24 | tu silencio | 45.1 | 92.7 | 286 | 1 | sin_cara |  |  |  |  |  |
| 25 | Garantia de 30 dias | 82.3 | 37.2 | 50 | 1 | sin_cara |  |  |  |  |  |
| 26 | Garantia de 30 dias Co | 86.2 | 42.6 | 66 | 3 | sin_cara |  |  |  |  |  |
| 27 | Envio gratis | 93.8 | 23.7 | 64 | 1 | sin_cara |  |  |  |  |  |
| 28 | Recupera silencio | 24.9 | 78.5 | 279 | 2 | sin_cara |  |  |  |  |  |
| 29 | Perdida | 66.0 | 6.1 | 44 | 1 | sin_cara |  |  |  |  |  |
| 30 | Efectivo | 65.9 | 6.3 | 22 | 1 | sin_cara |  |  |  |  |  |
| 31 | Anditiva | 64.3 | 6.1 | 22 | 1 | sin_cara |  |  |  |  |  |
| 32 | Garantia de30 dias Com | 78.5 | 41.9 | 50 | 4 | sin_cara |  |  |  |  |  |
| 33 | Pidelo en Floravance.c | 88.4 | 51.5 | 62 | 1 | sin_cara |  |  |  |  |  |
| 34 | Haz clic en el boton d | 59.0 | 43.9 | 53 | 2 | sin_cara |  |  |  |  |  |
| 35 | Seguto | 66.9 | 5.5 | 16 | 1 | sin_cara |  |  |  |  |  |
| 36 | Compra 2unidadesy llev | 83.9 | 51.7 | 68 | 4 | sin_cara |  |  |  |  |  |
| 37 | Garantiade30dias | 74.6 | 36.1 | 44 | 1 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «Asi seven 7 anos de tinnitus una noche cualquiera..» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('KantumruyPro[wght]', 0.558), ('Almarai-Light', 0.296), ('ZenKakuGothicNew-Regular', 0.039)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.915), ('K2D-Regular', 0.044), ('Roboto-Regular', 0.011)]`
- estilo_letra: `clara`
- color_letra: `#FFFFFF`
- trazo_rel_alto_letra: `0.05`
- contorno_oscuro_px: `8`
- contorno_color: `#040404`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#4F4F4F', 'desvio': 22.0}`
- mayusculas: `False`

### #6 · «Un Parche al dia detras de la oreja» · t=12.4
![6](recortes/ev06_12.40.png)

- familia_tinta: `[('Almarai-Light', 0.911), ('KantumruyPro[wght]', 0.024), ('SchibstedGrotesk[wght]', 0.016)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 1.0), ('ZillaSlabHighlight-Bold', 0.0), ('Redacted-Regular', 0.0)]`
- estilo_letra: `clara`
- color_letra: `#FDFCFC`
- trazo_rel_alto_letra: `0.048`
- contorno_oscuro_px: `8`
- contorno_color: `#070506`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#0C0506', 'desvio': 29.8}`
- mayusculas: `False`
- interlinea_rel: `1.09`
- tamano_renglones: `[0.0302, 0.0406]`
- medida_casa: `{'positivo': True, 'color': '#5C432C', 'contraste': 1.13, 'oscurece_anillo_1a6px': [-18.5, -2.7, 0.0, 0.0, 0.0, 0.0], 'sombra_corrida_px': [-49.5, 2.0], 'alto_tinta_px': 116, 'ancho_tinta_px': 183}`

### #12 · «30 dias con esto y por fin descanso comonolohacia» · t=27.4
![12](recortes/ev12_27.40.png)

- familia_tinta: `[('Roboto-Light', 0.478), ('Almarai-Light', 0.177), ('IBMPlexSansDevanagari-Light', 0.058)]`
- familia_tal_cual: `[('Mohave[wght]', 0.397), ('HindColombo-Light', 0.247), ('BarlowSemiCondensed-Light', 0.08)]`
- estilo_letra: `oscura`
- color_letra: `#1E1A17`
- trazo_rel_alto_letra: `0.274`
- contorno_oscuro_px: `0`
- contorno_color: `#FAFAFA`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 71.1}`
- mayusculas: `False`
- interlinea_rel: `1.07`
- tamano_renglones: `[0.0344, 0.0302]`

### #18 · «byFloravance» · t=33.9
![18](recortes/ev18_33.90.png)

- familia_tinta: `[('Taviraj-BlackItalic', 0.32), ('Taviraj-BoldItalic', 0.149), ('Tomorrow-Bold', 0.09)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.387), ('Redacted-Regular', 0.269), ('ZillaSlabHighlight-Bold', 0.245)]`
- estilo_letra: `clara`
- color_letra: `#E6EBFA`
- trazo_rel_alto_letra: `0.147`
- contorno_oscuro_px: `8`
- contorno_color: `#2A4B75`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#0D7AB2', 'desvio': 65.6}`
- mayusculas: `False`

### #25 · «Garantia de 30 dias» · t=36.9
![25](recortes/ev25_36.90.png)

- familia_tinta: `[('ZillaSlabHighlight-Bold', 0.805), ('BarlowSemiCondensed-Bold', 0.068), ('BarlowCondensed-SemiBold', 0.053)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.848), ('ZillaSlabHighlight-Regular', 0.139), ('BarlowSemiCondensed-SemiBold', 0.009)]`
- estilo_letra: `oscura`
- color_letra: `#3D3207`
- trazo_rel_alto_letra: `0.313`
- contorno_oscuro_px: `0`
- contorno_color: `#DFC998`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#2A2806', 'desvio': 16.8}`
- mayusculas: `False`

### #31 · «Anditiva» · t=38.9
![31](recortes/ev31_38.90.png)

- familia_tinta: `[('ZillaSlabHighlight-Regular', 0.124), ('ZillaSlabHighlight-Bold', 0.124), ('Redacted-Regular', 0.062)]`
- familia_tal_cual: `[('Redacted-Regular', 0.679), ('ZillaSlabHighlight-Regular', 0.26), ('ZillaSlabHighlight-Bold', 0.03)]`
- estilo_letra: `oscura`
- color_letra: `#585817`
- trazo_rel_alto_letra: `0.211`
- contorno_oscuro_px: `0`
- contorno_color: `#7B7839`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#5E7752', 'desvio': 29.7}`
- mayusculas: `False`
- interlinea_rel: `0.92`
- tamano_renglones: `[0.0156, 0.0115]`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | Asi seven 7 anos de tinnit |  | 3.97 | 2.0 | True | cualquiera.. | #E4B63B |
| 1 | Los pitidos en mi ofdo son |  | 4.24 | 3.1 | True | — |  |
| 2 | Hoy es mi primer dia de te |  | 3.39 | 2.6 | True | — |  |
| 3 | Tinicalm |  | 3.39 | 0.5 | True | — |  |
| 4 | Tinicalm |  | 0.89 | 0.5 | True | — |  |
| 5 | by Flarciunce |  | 2.89 | 0.6 | True | — |  |
| 6 | Un Parche al dia detras de |  | 3.16 | 1.4 | True | — |  |
| 7 | la oreja |  | -0.01 | 0.5 | False | — |  |
| 8 | VOLVEMOS EN 30 DIAS A VER  |  | 3.13 | 1.6 | True | — |  |
| 9 | DiA 30: Ahora mis noches s |  | 5.03 | 1.65 | True | — |  |
| 10 | enlasnochesesos | 0.77 | 0.79 | 0.75 | True | — |  |
| 11 | pitidos se hacian mas fuer | 0.93 | 1.99 | 2.15 | False | — |  |
| 12 | 30 dias con esto y por fin | 0.91 | 2.13 | 1.95 | True | — |  |
| 13 | anos son los parches | 1.0 | 1.16 | 0.85 | True | — |  |
| 14 | tinicalmdefloravance | 0.71 | 1.36 | 1.0 | True | — |  |
| 15 | te dejo abajo el boton | 1.0 | 0.83 | 0.9 | False | — |  |
| 16 | mas informacion para que c | 1.0 | 1.29 | 1.85 | False | — |  |
| 17 | Tinicalm |  | 8.38 | 0.5 | True | — |  |
| 18 | byFloravance |  | 8.38 | 0.6 | True | — |  |
| 19 | Perdida Auditiva |  | 4.63 | 0.75 | True | — |  |
| 20 | Efectivo ySeguro |  | 4.63 | 0.75 | True | — |  |
| 21 | naIin |  | 0.46 | 0.5 | False | — |  |
| 22 | Recupera ciloncio |  | 0.73 | 0.8 | False | — |  |
| 23 | Recupera silencio |  | 3.79 | 0.8 | True | — |  |
| 24 | tu silencio |  | 1.39 | 0.5 | True | — |  |
| 25 | Garantia de 30 dias |  | 0.71 | 0.7 | True | — |  |
| 26 | Garantia de 30 dias Compra |  | 1.73 | 2.55 | False | — |  |
| 27 | Envio gratis |  | 0.56 | 0.55 | True | — |  |
| 28 | Recupera silencio |  | 3.71 | 0.8 | True | — |  |
| 29 | Perdida |  | 3.74 | 0.5 | True | — |  |
| 30 | Efectivo |  | 3.78 | 0.5 | True | — |  |
| 31 | Anditiva |  | 0.78 | 0.5 | True | — |  |
| 32 | Garantia de30 dias Compra  |  | 2.43 | 4.15 | False | — |  |
| 33 | Pidelo en Floravance.com |  | 1.49 | 1.05 | True | Pidelo, en | #B3A85A |
| 34 | Haz clic en el boton de MA |  | 2.54 | 1.6 | True | — |  |
| 35 | Seguto |  | 0.06 | 0.5 | False | — |  |
| 36 | Compra 2unidadesy llevate  |  | 1.74 | 3.45 | False | — |  |
| 37 | Garantiade30dias |  | 0.75 | 0.7 | True | — |  |


## Límites

- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
