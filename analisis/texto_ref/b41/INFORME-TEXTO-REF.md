# Texto de la referencia · b41.mp4

- duración 41.67 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 36 eventos de texto (34 con curva de entrada medible)
- datos reusados del caché: OCR propio (98 s, CPU); transcripción b41.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 2, 'corte': 16, 'entra_izq+suma_palabras': 1, 'fundido+sube+escala': 1, 'entra_der+pop': 1, 'pop': 2, 'fundido+suma_palabras': 1, 'entra_izq+escala': 1, 'fundido': 1, 'fundido_corto': 2, 'entra_izq': 1, 'baja+escala': 3, 'escala': 1, 'entra_der': 1, 'entra_der+suma_palabras': 1, 'fundido+pop': 1}
- **easings**: {'n/a (corte)': 16, 'lineal': 1, 'out_cubic': 2, 'back_out': 5, 'out_quad': 5, 'in_quad': 2, 'n/a (≤3 cuadros)': 1, 'in_cubic': 2}
- **duración de entrada (cuadros)**: mediana 2 · rango 0-23
- **entrada − inicio de la palabra (ms)**: mediana -340 · rango -1460…0
- **relación con la cabeza**: {'sin_cara': 12, 'bajo_el_cuello': 24}
- **y del centro del texto (%)**: mediana 77.8
- **familia (1.ª opción sobre la tinta)**: {'MontserratSubrayada-Bold': 2, 'AlegreyaSansSC-BoldItalic': 1, 'AlegreyaSansSC-Bold': 2, 'AlegreyaSC-Bold': 1}
- **lectura insuficiente**: 7
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': True, 'karaoke': None, 'y_centro': 0.779, 'h_letra': 0.0319}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | LOGREBAJARLAPANZADELA | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | escala | 16 |
| 1 | MENOPAUSIA | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 2 | ENSOLODOSMESES | 1.773 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 3 | YPORFINMEVUELVEAENTRAR MIR | 2.873 | entra_izq+suma_palabras | 13 | lineal (0.533) | 1.0 | 1.005 | -1.0 | -24.0 | seco | sale_abajo+pop | 22 |
| 4 | LIGHT | 4.04 | fundido+sube+escala | 23 | out_cubic (0.139) | 0.29 | 0.767 | 34.0 | 2.0 | seco | fundido+pop | 22 |
| 5 | APARTIRDELOS40 EMPECEAENGO | 5.007 | entra_der+pop | 10 | out_cubic (0.183) | 1.0 | 1.339 | -41.0 | 43.9 | seco | corte | 0 |
| 6 | MUCHiSIMOMASRAPIDO | 7.14 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | escala | 5 |
| 7 | SOBRETODOENLAPANZA | 8.573 | pop | 7 | back_out (0.186) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 8 | buhal Cl | 9.707 | fundido+suma_palabras | 17 | back_out (0.206) | 0.53 | 0.987 | -1.4 | -8.0 | seco | sale_der+pierde_palabras | 1 |
| 9 | COMiAMENOSYHASTA MEMOVIAMA | 9.74 | entra_izq+escala | 13 | out_quad (0.144) | 0.99 | 0.726 | 3.0 | -18.0 | seco | sale_arriba+escala | 3 |
| 10 | buhdChas | 10.54 | corte | 0 | n/a (corte) (None) | 0.94 | 0.982 | 0.0 | 0.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 11 | PEROESTAPANZADELAMENOPAUSI | 11.54 | fundido | 4 | in_quad (0.163) | 0.18 | 1.0 | 0.0 | 0.0 |  | fundido+sale_arriba+pop | 23 |
| 12 | LAROPAYANOMEQUEDABABIEN | 14.14 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | escala | 10 |
| 13 | YMESENTIAHINCHADATODOEL TI | 15.307 | fundido_corto | 6 | back_out (0.172) | 1.0 | 0.941 | 0.0 | 0.0 | seco | corte | 0 |
| 14 | MICUERPOSIMPLEMENTEDEJODE  | 16.74 | entra_izq | 12 | out_quad (0.224) | 1.0 | 1.004 | -3.0 | -18.0 | seco | sale_arriba+pop | 2 |
| 15 | HASTAQUEUNAAMIGAMEDIJO | 18.74 | baja+escala | 15 | out_quad (0.381) | 1.0 | 0.867 | -15.8 | -7.0 | seco | corte | 0 |
| 16 | QUENOERACULPAMIASINO | 19.74 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 17 | DEMISHORMONAS | 19.74 | corte | 0 | n/a (corte) (None) | 0.99 | 1.01 | 1.0 | 0.0 | seco | corte | 1 |
| 18 | MERECOMENDOESTAS CAPSULASD | 21.773 | corte | 1 | n/a (corte) (None) | 0.16 | 1.008 | -1.0 | 0.0 | seco | sale_abajo+escala | 8 |
| 19 | YDESDEELPRIMERDIA | 23.14 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 20 | YANOTELADIFERENCIA | 24.04 | escala | 1 | n/a (≤3 cuadros) (None) | 1.0 | 0.307 | -4.0 | 2.0 | seco | corte | 2 |
| 21 | TENiAMUCHiSIMAMASENERGiA | 24.94 | corte | 0 | n/a (corte) (None) | 0.98 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 22 | MASMOTIVACION | 26.507 | fundido_corto | 5 | back_out (0.153) | 1.0 | 1.0 | 0.0 | 0.0 | seco | pop | 9 |
| 23 | YBASTANTEMASCALMAMENTAL | 27.373 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 24 | ALASPOCASSEMANAS | 28.807 | baja+escala | 4 | out_quad (0.19) | 1.0 | 0.438 | -40.0 | 4.0 | seco | corte | 0 |
| 25 | ArBL | 29.773 | corte | 0 | n/a (corte) (None) | 0.99 | 1.002 | -0.2 | 0.0 | seco | fundido | 3 |
| 26 | YALOEMPECEAVER | 29.64 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 27 | ENELESPEJO | 29.64 | baja+escala | 4 | in_cubic (0.25) | 0.99 | 0.473 | -68.0 | 2.0 | seco | corte | 2 |
| 28 | MIPANZAESTABAMASPLANA | 31.007 | entra_der | 11 | out_quad (0.198) | 1.0 | 1.02 | -3.0 | 56.6 | seco | sale_arriba+pop | 2 |
| 29 | YLAGRASAPORFINEMPEZABA ADE | 32.14 | entra_der+suma_palabras | 12 | in_quad (0.347) | 1.0 | 1.005 | -1.0 | 32.0 | seco | corte | 2 |
| 30 | LIGHT | 33.24 | fundido+pop | 18 | in_cubic (0.363) | 0.34 | 1.154 | -10.5 | 0.0 | seco | fundido+pop | 24 |
| 31 | YABAJE12KILOSEN2MESES | 33.973 | pop | 6 | back_out (0.172) | 1.0 | 1.0 | 0.0 | 0.0 | seco | sale_arriba+escala | 11 |
| 32 | YTODOESTOSIN HACERDIETA | 35.373 | corte | 0 | n/a (corte) (None) | 1.0 | 1.005 | -1.0 | 0.0 | seco | fundido_corto | 14 |
| 33 | ASIQUESIVOSTAMBIENQUERES | 36.707 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 34 | SACARTEDEENCIMALAPANZA DEL | 38.04 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 35 | TENESQUEPROBAR ESTASCAPSUL | 40.107 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | LOGREBAJARLAPANZADELA | 0.0 | 1.733 | 1.73 | Logré bajar | 0 | 1133 |  |
| 1 | MENOPAUSIA | 0.0 | 1.733 | 1.73 | menopausia | -1300 | -27 | 0.0 |
| 2 | ENSOLODOSMESES | 1.773 | 2.833 | 1.06 | dos meses | -447 | 53 | 1.77 |
| 3 | YPORFINMEVUELVEAENTRAR MIR | 2.873 | 4.967 | 2.09 | — |  |  | 1.1 |
| 4 | LIGHT | 4.04 | 4.967 | 0.93 | — |  |  | 1.17 |
| 5 | APARTIRDELOS40 EMPECEAENGO | 5.007 | 7.1 | 2.09 | empecé a engordar | -1333 | -180 | 0.97 |
| 6 | MUCHiSIMOMASRAPIDO | 7.14 | 8.533 | 1.39 | muchísimo más | -140 | 393 | 2.13 |
| 7 | SOBRETODOENLAPANZA | 8.573 | 9.7 | 1.13 | sobre todo | -127 | 660 | 1.43 |
| 8 | buhal Cl | 9.707 | 10.233 | 0.53 | — |  |  | 1.13 |
| 9 | COMiAMENOSYHASTA MEMOVIAMA | 9.74 | 11.633 | 1.89 | hasta me movía | -1040 | 213 | 0.03 |
| 10 | buhdChas | 10.54 | 11.25 | 0.71 | — |  |  | 0.8 |
| 11 | PEROESTAPANZADELAMENOPAUSI | 11.54 | 14.467 | 2.93 | — |  |  | 1.0 |
| 12 | LAROPAYANOMEQUEDABABIEN | 14.14 | 15.267 | 1.13 | quedaba bien | -700 | -53 | 2.6 |
| 13 | YMESENTIAHINCHADATODOEL TI | 15.307 | 16.7 | 1.39 | sentía hinchada todo | -333 | 320 | 1.17 |
| 14 | MICUERPOSIMPLEMENTEDEJODE  | 16.74 | 18.7 | 1.96 | cuerpo simplemente dejó | -200 | 580 | 1.43 |
| 15 | HASTAQUEUNAAMIGAMEDIJO | 18.74 | 19.8 | 1.06 | — |  |  | 2.0 |
| 16 | QUENOERACULPAMIASINO | 19.74 | 21.767 | 2.03 | — |  |  | 1.0 |
| 17 | DEMISHORMONAS | 19.74 | 21.8 | 2.06 | mis hormonas. | -1460 | 40 | 0.0 |
| 18 | MERECOMENDOESTAS CAPSULASD | 21.773 | 23.1 | 1.33 | recomendó estas cápsulas | -247 | 200 | 2.03 |
| 19 | YDESDEELPRIMERDIA | 23.14 | 24.0 | 0.86 | primer día | -540 | -20 | 1.37 |
| 20 | YANOTELADIFERENCIA | 24.04 | 24.9 | 0.86 | la diferencia. | -340 | 20 | 0.9 |
| 21 | TENiAMUCHiSIMAMASENERGiA | 24.94 | 26.467 | 1.53 | Tenía muchísima | -60 | 627 | 0.9 |
| 22 | MASMOTIVACION | 26.507 | 27.333 | 0.83 | más motivación | -133 | 33 | 1.57 |
| 23 | YBASTANTEMASCALMAMENTAL | 27.373 | 28.767 | 1.39 | bastante más | -187 | 527 | 0.87 |
| 24 | ALASPOCASSEMANAS | 28.807 | 29.6 | 0.79 | pocas semanas | -233 | 0 | 1.43 |
| 25 | ArBL | 29.773 | 31.0 | 1.23 | — |  |  | 0.97 |
| 26 | YALOEMPECEAVER | 29.64 | 30.967 | 1.33 | lo empecé | -180 | 747 | -0.13 |
| 27 | ENELESPEJO | 29.64 | 30.967 | 1.33 | el espejo. | -940 | -13 | 0.0 |
| 28 | MIPANZAESTABAMASPLANA | 31.007 | 32.1 | 1.09 | panza estaba | -153 | 520 | 1.37 |
| 29 | YLAGRASAPORFINEMPEZABA ADE | 32.14 | 33.933 | 1.79 | empezaba a desaparecer. | -780 | 13 | 1.13 |
| 30 | LIGHT | 33.24 | 34.0 | 0.76 | — |  |  | 1.1 |
| 31 | YABAJE12KILOSEN2MESES | 33.973 | 35.333 | 1.36 | — |  |  | 0.73 |
| 32 | YTODOESTOSIN HACERDIETA | 35.373 | 36.667 | 1.29 | sin hacer dieta. | -547 | 27 | 1.4 |
| 33 | ASIQUESIVOSTAMBIENQUERES | 36.707 | 38.0 | 1.29 | también querés | -733 | -160 | 1.33 |
| 34 | SACARTEDEENCIMALAPANZA DEL | 38.04 | 40.067 | 2.03 | — |  |  | 1.33 |
| 35 | TENESQUEPROBAR ESTASCAPSUL | 40.107 | 41.25 | 1.14 | probar estas cápsulas | -353 | -10 | 2.07 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-359 y 65-636
# transiciones detectadas con señal clara: 163
# n=163
# onset_ms (pico de cambio - inicio whisper de la palabra): media=5.1 mediana=0.0 min=-67 max=100
# height del pico (px), n=163: media=479.0 min=35 max=570 mediana=549
# width del pico (px), n=163: media=303.8 min=36 max=358 mediana=338
# duracion hasta asentar (ms desde el pico), n=101: media=133.0 min=67 max=333
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | LOGREBAJARLAPANZADELA | 76.3 | 74.7 | 66 | 1 | sin_cara |  |  |  |  |  |
| 1 | MENOPAUSIA | 79.6 | 33.3 | 42 | 1 | sin_cara |  |  |  |  |  |
| 2 | ENSOLODOSMESES | 78.1 | 74.7 | 69 | 1 | sin_cara |  |  |  |  |  |
| 3 | YPORFINMEVUELVEAENTRAR | 77.9 | 77.4 | 52 | 2 | bajo_el_cuello | 820 | 310 | 546 | 179 | 1294 |
| 4 | LIGHT | 41.6 | 10.8 | 51 | 1 | bajo_el_cuello | 158 | 387 | 449 | 124 | 1298 |
| 5 | APARTIRDELOS40 EMPECEA | 78.1 | 68.9 | 67 | 2 | bajo_el_cuello | 857 | 403 | 409 | 32 | 1342 |
| 6 | MUCHiSIMOMASRAPIDO | 77.7 | 73.1 | 78 | 1 | bajo_el_cuello | 908 | 362 | 481 | 53 | 1373 |
| 7 | SOBRETODOENLAPANZA | 78.0 | 64.7 | 48 | 1 | bajo_el_cuello | 879 | 375 | 442 | 70 | 1323 |
| 8 | buhal Cl | 4.2 | 10.5 | 45 | 1 | sin_cara |  |  |  |  |  |
| 9 | COMiAMENOSYHASTA MEMOV | 49.7 | 75.3 | 75 | 2 | sin_cara |  |  |  |  |  |
| 10 | buhdChas | 4.0 | 13.6 | 51 | 1 | sin_cara |  |  |  |  |  |
| 11 | PEROESTAPANZADELAMENOP | 61.8 | 86.4 | 48 | 2 | bajo_el_cuello | 704 | 422 | 442 | 12 | 1481 |
| 12 | LAROPAYANOMEQUEDABABIE | 78.1 | 84.0 | 45 | 1 | sin_cara |  |  |  |  |  |
| 13 | YMESENTIAHINCHADATODOE | 77.8 | 81.7 | 61 | 2 | sin_cara |  |  |  |  |  |
| 14 | MICUERPOSIMPLEMENTEDEJ | 77.8 | 85.0 | 57 | 2 | bajo_el_cuello | 831 | 400 | 406 | 65 | 1311 |
| 15 | HASTAQUEUNAAMIGAMEDIJO | 78.1 | 80.3 | 48 | 1 | bajo_el_cuello | 834 | 396 | 419 | 103 | 1275 |
| 16 | QUENOERACULPAMIASINO | 48.3 | 76.9 | 72 | 1 | sin_cara |  |  |  |  |  |
| 17 | DEMISHORMONAS | 51.7 | 51.1 | 48 | 1 | sin_cara |  |  |  |  |  |
| 18 | MERECOMENDOESTAS CAPSU | 77.8 | 78.1 | 80 | 2 | bajo_el_cuello | 756 | 376 | 453 | 137 | 1260 |
| 19 | YDESDEELPRIMERDIA | 77.8 | 77.6 | 87 | 1 | bajo_el_cuello | 789 | 374 | 455 | 144 | 1257 |
| 20 | YANOTELADIFERENCIA | 77.8 | 66.4 | 72 | 1 | bajo_el_cuello | 812 | 383 | 443 | 120 | 1271 |
| 21 | TENiAMUCHiSIMAMASENERG | 77.8 | 80.3 | 69 | 1 | sin_cara |  |  |  |  |  |
| 22 | MASMOTIVACION | 77.8 | 46.1 | 63 | 1 | sin_cara |  |  |  |  |  |
| 23 | YBASTANTEMASCALMAMENTA | 77.9 | 83.9 | 57 | 1 | bajo_el_cuello | 814 | 386 | 447 | 134 | 1264 |
| 24 | ALASPOCASSEMANAS | 78.1 | 71.9 | 51 | 1 | bajo_el_cuello | 811 | 517 | 319 | 105 | 1255 |
| 25 | ArBL | 38.4 | 6.2 | 39 | 1 | bajo_el_cuello | 128 | 414 | 430 | 110 | 1323 |
| 26 | YALOEMPECEAVER | 75.7 | 67.5 | 81 | 1 | bajo_el_cuello | 819 | 414 | 430 | 110 | 1323 |
| 27 | ENELESPEJO | 80.0 | 41.9 | 60 | 1 | bajo_el_cuello | 912 | 414 | 430 | 110 | 1323 |
| 28 | MIPANZAESTABAMASPLANA | 77.9 | 75.0 | 57 | 1 | bajo_el_cuello | 1052 | 339 | 461 | -28 | 1502 |
| 29 | YLAGRASAPORFINEMPEZABA | 77.9 | 77.2 | 52 | 2 | bajo_el_cuello | 967 | 426 | 376 | -17 | 1441 |
| 30 | LIGHT | 41.8 | 9.5 | 36 | 1 | bajo_el_cuello | 158 | 389 | 438 | 130 | 1286 |
| 31 | YABAJE12KILOSEN2MESES | 77.9 | 70.6 | 57 | 1 | bajo_el_cuello | 759 | 414 | 423 | 271 | 1209 |
| 32 | YTODOESTOSIN HACERDIET | 78.1 | 72.2 | 86 | 2 | bajo_el_cuello | 806 | 530 | 286 | 118 | 1310 |
| 33 | ASIQUESIVOSTAMBIENQUER | 77.8 | 80.8 | 72 | 1 | bajo_el_cuello | 841 | 389 | 441 | 109 | 1300 |
| 34 | SACARTEDEENCIMALAPANZA | 77.9 | 77.2 | 52 | 2 | bajo_el_cuello | 807 | 372 | 461 | 132 | 1281 |
| 35 | TENESQUEPROBAR ESTASCA | 78.0 | 60.3 | 60 | 2 | bajo_el_cuello | 781 | 387 | 428 | 108 | 1261 |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «LOGREBAJARLAPANZADELA» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('MontserratSubrayada-Bold', 0.527), ('AlegreyaSansSC-BoldItalic', 0.231), ('AlegreyaSansSC-Bold', 0.101)]`
- familia_tal_cual: `[('MontserratSubrayada-Bold', 0.483), ('AlegreyaSansSC-ExtraBoldItalic', 0.376), ('AlegreyaSansSC-BoldItalic', 0.071)]`
- estilo_letra: `oscura`
- color_letra: `#020104`
- trazo_rel_alto_letra: `0.106`
- contorno_oscuro_px: `0`
- contorno_color: `#FCFBFE`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 79.1}`
- mayusculas: `True`

### #6 · «MUCHiSIMOMASRAPIDO» · t=7.9
![6](recortes/ev06_7.90.png)

- familia_tinta: `[('AlegreyaSansSC-BoldItalic', 0.964), ('AlegreyaSansSC-Bold', 0.017), ('AlegreyaSansSC-ExtraBoldItalic', 0.01)]`
- familia_tal_cual: `[('SignikaNegativeSC-Bold', 0.403), ('RedditSans-Bold', 0.13), ('Niramit-Bold', 0.082)]`
- estilo_letra: `oscura`
- color_letra: `#020202`
- trazo_rel_alto_letra: `0.098`
- contorno_oscuro_px: `0`
- contorno_color: `#F9F9F9`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 2.3}`
- mayusculas: `False`

### #12 · «LAROPAYANOMEQUEDABABIEN» · t=14.9
![12](recortes/ev12_14.90.png)

- familia_tinta: `[('AlegreyaSansSC-Bold', 0.888), ('AlegreyaSansSC-BoldItalic', 0.047), ('SignikaNegativeSC-SemiBold', 0.031)]`
- familia_tal_cual: `[('AlegreyaSansSC-Bold', 0.778), ('MontserratSubrayada-Bold', 0.174), ('AlegreyaSansSC-BoldItalic', 0.02)]`
- estilo_letra: `oscura`
- color_letra: `#040404`
- trazo_rel_alto_letra: `0.152`
- contorno_oscuro_px: `0`
- contorno_color: `#F5F5F4`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 2.1}`
- mayusculas: `True`

### #17 · «DEMISHORMONAS» · t=20.4
![17](recortes/ev17_20.40.png)

- familia_tinta: `[('AlegreyaSansSC-Bold', 0.74), ('MontserratSubrayada-Bold', 0.162), ('SignikaNegativeSC-Bold', 0.045)]`
- familia_tal_cual: `[('SignikaNegativeSC-Bold', 0.376), ('GothicA1-Black', 0.174), ('BricolageGrotesque[opsz,wdth,wght]', 0.097)]`
- estilo_letra: `oscura`
- color_letra: `#000000`
- trazo_rel_alto_letra: `0.151`
- contorno_oscuro_px: `0`
- contorno_color: `#FAFAFA`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFD', 'desvio': 2.4}`
- mayusculas: `True`

### #23 · «YBASTANTEMASCALMAMENTAL» · t=27.9
![23](recortes/ev23_27.90.png)

- familia_tinta: `[('MontserratSubrayada-Bold', 0.509), ('YsabeauSC[wght]', 0.38), ('AlegreyaSC-Bold', 0.091)]`
- familia_tal_cual: `[('MontserratSubrayada-Bold', 0.724), ('SignikaNegativeSC-Bold', 0.193), ('AlegreyaSC-Bold', 0.047)]`
- estilo_letra: `oscura`
- color_letra: `#040404`
- trazo_rel_alto_letra: `0.123`
- contorno_oscuro_px: `0`
- contorno_color: `#F5F5F5`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 1.4}`
- mayusculas: `True`

### #29 · «YLAGRASAPORFINEMPEZABA ADESAPARECER» · t=32.9
![29](recortes/ev29_32.90.png)

- familia_tinta: `[('AlegreyaSC-Bold', 0.675), ('AlegreyaSC-Medium', 0.196), ('CaesarDressing-Regular', 0.035)]`
- familia_tal_cual: `[('MontserratSubrayada-Bold', 0.599), ('AlegreyaSC-Bold', 0.32), ('AlegreyaSansSC-BoldItalic', 0.022)]`
- estilo_letra: `oscura`
- color_letra: `#050506`
- trazo_rel_alto_letra: `0.13`
- contorno_oscuro_px: `0`
- contorno_color: `#F6F6F7`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 1.4}`
- mayusculas: `True`
- interlinea_rel: `1.4`
- tamano_renglones: `[0.0251, 0.022]`
- medida_casa: `no hay cuadro limpio cerca`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | LOGREBAJARLAPANZADELA | 0.62 | 1.73 | 1.05 | True | — |  |
| 1 | MENOPAUSIA | 1.0 | 1.73 | 0.5 | True | — |  |
| 2 | ENSOLODOSMESES | 0.7 | 1.06 | 0.7 | True | — |  |
| 3 | YPORFINMEVUELVEAENTRAR MIR |  | 2.09 | 1.8 | True | — |  |
| 4 | LIGHT |  | 0.93 | 0.5 | True | — |  |
| 5 | APARTIRDELOS40 EMPECEAENGO | 0.64 | 2.09 | 1.35 | True | — |  |
| 6 | MUCHiSIMOMASRAPIDO | 0.77 | 1.39 | 0.9 | True | — |  |
| 7 | SOBRETODOENLAPANZA | 0.64 | 1.13 | 0.9 | True | — |  |
| 8 | buhal Cl |  | 0.53 | 0.5 | True | — |  |
| 9 | COMiAMENOSYHASTA MEMOVIAMA | 0.63 | 1.89 | 1.3 | True | — |  |
| 10 | buhdChas |  | 0.71 | 0.5 | True | — |  |
| 11 | PEROESTAPANZADELAMENOPAUSI |  | 2.93 | 2.15 | True | — |  |
| 12 | LAROPAYANOMEQUEDABABIEN | 0.63 | 1.13 | 1.15 | False | — |  |
| 13 | YMESENTIAHINCHADATODOEL TI | 0.72 | 1.39 | 1.45 | False | — |  |
| 14 | MICUERPOSIMPLEMENTEDEJODE  | 0.72 | 1.96 | 1.7 | True | — |  |
| 15 | HASTAQUEUNAAMIGAMEDIJO |  | 1.06 | 1.1 | False | — |  |
| 16 | QUENOERACULPAMIASINO |  | 2.03 | 1.0 | True | — |  |
| 17 | DEMISHORMONAS | 0.88 | 2.06 | 0.65 | True | — |  |
| 18 | MERECOMENDOESTAS CAPSULASD | 0.84 | 1.33 | 1.5 | False | CAPSULASDEMENO | #977CFE |
| 19 | YDESDEELPRIMERDIA | 0.67 | 0.86 | 0.85 | True | — |  |
| 20 | YANOTELADIFERENCIA | 0.77 | 0.86 | 0.9 | False | — |  |
| 21 | TENiAMUCHiSIMAMASENERGiA | 0.72 | 1.53 | 1.2 | True | — |  |
| 22 | MASMOTIVACION | 0.96 | 0.83 | 0.65 | True | — |  |
| 23 | YBASTANTEMASCALMAMENTAL | 0.63 | 1.39 | 1.15 | True | — |  |
| 24 | ALASPOCASSEMANAS | 0.83 | 0.79 | 0.8 | False | — |  |
| 25 | ArBL |  | 1.23 | 0.5 | True | — |  |
| 26 | YALOEMPECEAVER | 0.7 | 1.33 | 0.7 | True | — |  |
| 27 | ENELESPEJO | 0.84 | 1.33 | 0.5 | True | — |  |
| 28 | MIPANZAESTABAMASPLANA | 0.67 | 1.09 | 1.05 | True | — |  |
| 29 | YLAGRASAPORFINEMPEZABA ADE | 0.74 | 1.79 | 1.7 | True | — |  |
| 30 | LIGHT |  | 0.76 | 0.5 | True | — |  |
| 31 | YABAJE12KILOSEN2MESES |  | 1.36 | 0.9 | True | — |  |
| 32 | YTODOESTOSIN HACERDIETA | 0.74 | 1.29 | 1.1 | True | — |  |
| 33 | ASIQUESIVOSTAMBIENQUERES | 0.68 | 1.29 | 1.2 | True | — |  |
| 34 | SACARTEDEENCIMALAPANZA DEL |  | 2.03 | 1.8 | True | — |  |
| 35 | TENESQUEPROBAR ESTASCAPSUL | 0.74 | 1.14 | 1.6 | False | — |  |


## Límites

- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
