# Texto de la referencia · b29.mp4

- duración 36.5 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (59 con curva de entrada medible)
- datos reusados del caché: OCR propio (72 s, CPU); transcripción b29.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 1, 'fundido+baja+escala': 5, 'fundido+pop': 10, 'fundido+escala': 5, 'fundido+baja+pop': 4, 'fundido': 7, 'fundido_corto': 4, 'fundido+suma_palabras': 2, 'sube+escala': 4, 'corte': 2, 'fundido+entra_izq+pop': 1, 'pop': 2, 'fundido+sube+pop': 5, 'baja+pop': 1, 'escala': 1, 'fundido+sube+escala': 3, 'fundido+entra_der+suma_palabras': 1, 'fundido+sube': 2}
- **easings**: {'in_out_cubic': 7, 'in_cubic': 18, 'out_quad': 8, 'in_quad': 5, 'back_out': 9, 'out_cubic': 5, 'n/a (corte)': 2, 'lineal': 5}
- **duración de entrada (cuadros)**: mediana 17 · rango 0-27
- **entrada − inicio de la palabra (ms)**: mediana -70 · rango -933…873
- **relación con la cabeza**: {'bajo_el_cuello': 32, 'sin_cara': 28}
- **y del centro del texto (%)**: mediana 77.9
- **familia (1.ª opción sobre la tinta)**: {'KayPhoDu-Bold': 1, 'Phetsarath-Regular': 1, 'KarlaTamilInclined-Bold': 1, 'MergeOne-Regular': 1, 'Codystar-Regular': 1, 'SyneTactile-Regular': 1}
- **lectura insuficiente**: 19
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.78, 'h_letra': 0.0313}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | VISIVGONBN | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido | 13 |
| 1 | MENOPAUSA | 0.507 | fundido+baja+escala | 25 | in_out_cubic (0.328) | 0.24 | 0.869 | -20.1 | -4.0 |  | sale_abajo+escala | 23 |
| 2 | hoyvamosahablar | 0.873 | fundido+pop | 15 | in_cubic (0.149) | 0.15 | 1.072 | 7.0 | 0.0 | seco | fundido+sale_der+pop | 22 |
| 3 | deloque | 1.24 | fundido+escala | 19 | in_cubic (0.171) | 0.61 | 0.269 | -6.0 | 0.0 | seco | fundido_corto | 22 |
| 4 | Bratenn | 1.473 | fundido+escala | 26 | out_quad (0.173) | 0.22 | 0.884 | -14.0 | 9.0 |  | fundido+pop | 24 |
| 5 | loquetodos | 2.54 | fundido+baja+escala | 25 | in_cubic (0.826) | 0.18 | 0.66 | -32.5 | 0.0 |  | fundido+sale_abajo+pop | 23 |
| 6 | ocultan | 2.973 | fundido+pop | 21 | in_out_cubic (1.702) | 0.24 | 1.13 | 11.0 | 3.0 |  | fundido+sale_abajo+escala | 20 |
| 7 | MENOPAUSA | 4.073 | fundido+escala | 24 | in_quad (0.361) | 0.21 | 0.941 | 9.0 | -6.0 | seco | fundido | 4 |
| 8 | si llevasmeses | 4.04 | fundido+baja+pop | 23 | in_out_cubic (0.349) | 0.16 | 1.449 | -22.0 | 0.0 |  | fundido+sale_abajo+pop | 21 |
| 10 | panzaqueno | 5.94 | fundido | 7 | in_cubic (0.147) | 0.16 | 1.041 | -4.0 | 0.0 | seco | sale_abajo+pop | 20 |
| 11 | lahinchazondetodos | 6.54 | fundido_corto | 17 | back_out (0.208) | 0.87 | 1.0 | 0.0 | -1.0 |  | fundido+escala | 8 |
| 12 | ylos | 7.54 | fundido+suma_palabras | 24 | out_cubic (0.134) | 0.54 | 0.955 | -1.0 | 13.2 | seco | corte | 0 |
| 13 | ylossofocosque | 8.107 | fundido | 22 | in_quad (0.136) | 0.19 | 0.919 | 14.0 | 0.0 | seco | fundido+sale_abajo+escala | 8 |
| 14 | MENOPAUSA | 9.007 | fundido_corto | 9 | back_out (0.214) | 0.98 | 1.0 | 0.0 | 0.0 | seco | fundido | 19 |
| 15 | noceden | 8.673 | sube+escala | 21 | in_out_cubic (0.212) | 0.89 | 0.222 | 68.0 | -20.2 | seco | fundido+sale_der+pop | 22 |
| 16 | yseguissin | 9.273 | fundido+baja+escala | 15 | out_cubic (0.249) | 0.27 | 0.762 | -38.7 | -2.0 |  | fundido+escala | 14 |
| 17 | Iace | 10.273 | corte | 0 | n/a (corte) (None) | 0.99 | 1.008 | -1.0 | 0.2 | seco | corte | 0 |
| 18 | nadaalrespecto | 10.273 | fundido+entra_izq+pop | 17 | in_quad (0.196) | 0.53 | 2.409 | -23.0 | -38.0 | zoom | corte | 0 |
| 20 | lainformacion | 12.24 | fundido+pop | 14 | in_cubic (0.223) | 0.16 | 1.007 | -9.0 | 2.0 | seco | pop | 14 |
| 21 | latenes | 13.14 | pop | 17 | in_cubic (3.413) | 0.88 | 1.172 | -10.4 | 1.0 | zoom | fundido+sale_abajo+escala | 20 |
| 22 | elproblemaes | 13.973 | fundido+baja+pop | 16 | in_cubic (0.371) | 0.3 | 1.75 | -36.0 | 1.0 |  | fundido+sale_abajo+escala | 20 |
| 23 | MENOPAUSIA | 14.573 | fundido+sube+pop | 24 | in_cubic (0.199) | 0.15 | 0.922 | 38.0 | 0.0 |  | fundido | 4 |
| 24 | seguis | 14.907 | pop | 8 | back_out (0.155) | 0.83 | 1.0 | 0.0 | 0.0 | seco | fundido+pop | 2 |
| 25 | seguisesperandoelmomento | 15.24 | fundido+suma_palabras | 16 | lineal (0.185) | 0.23 | 1.0 | 0.0 | -14.0 |  | fundido+sale_abajo+pop | 9 |
| 26 | mientraselcuerpo | 16.573 | baja+pop | 13 | in_cubic (1.073) | 0.94 | 2.479 | -27.0 | 2.0 |  | escala | 22 |
| 27 | sinelacompanamiento hormon | 17.473 | fundido+sube+pop | 24 | in_cubic (1.661) | 0.4 | 0.819 | 15.4 | 0.0 |  | sale_abajo+escala | 22 |
| 29 | MENOPAUSA | 19.74 | fundido | 19 | in_cubic (0.225) | 0.3 | 1.0 | 0.0 | 0.0 | seco | sale_arriba+escala | 15 |
| 30 | meno | 19.94 | escala | 9 | in_cubic (0.308) | 0.65 | 0.35 | 3.0 | 0.0 | zoom | fundido | 9 |
| 31 | MENOPAUSIA Capsulas devita | 20.107 | fundido+sube+pop | 14 | out_quad (0.19) | 0.22 | 0.711 | 78.0 | 6.7 |  | corte | 1 |
| 32 | Grass sbdorasmat" | 20.107 | fundido+escala | 15 | in_out_cubic (0.369) | 0.39 | 0.887 | -13.0 | 12.0 |  | fundido | 4 |
| 33 | menotrabajasobreesa | 20.007 | fundido+sube+pop | 22 | lineal (0.195) | 0.21 | 0.789 | 45.6 | -4.0 | zoom | fundido+escala | 20 |
| 34 | Grass abdomtinal" Control  | 20.473 | fundido | 4 | lineal (0.067) | 0.22 | 1.015 | 1.0 | 1.0 |  | fundido | 3 |
| 35 | tersaseprdpsor | 20.473 | fundido+baja+escala | 23 | in_cubic (0.359) | 0.18 | 0.783 | -28.0 | -2.0 |  | fundido+sale_abajo+escala | 17 |
| 36 | 30.cipsulasve | 21.173 | fundido+sube+pop | 21 | out_quad (0.25) | 0.18 | 0.071 | 126.0 | 32.3 | seco | fundido+sale_abajo+pop | 20 |
| 37 | causa | 21.24 | fundido+pop | 19 | in_cubic (3.578) | 0.63 | 1.083 | 0.0 | 8.5 | seco | fundido+escala | 18 |
| 39 | loscambiossongraduales | 22.607 | fundido+sube+escala | 23 | in_cubic (0.214) | 0.4 | 0.381 | 63.0 | -46.9 |  | fundido | 17 |
| 40 | MENOPAUSA | 23.307 | fundido_corto | 17 | back_out (0.234) | 0.8 | 0.994 | -1.0 | 0.0 | seco | fundido_corto | 24 |
| 41 | perosesostienenporque | 23.673 | fundido+baja+pop | 16 | out_quad (0.171) | 0.65 | 2.13 | -42.7 | -1.0 | seco | fundido+sale_der+pop | 14 |
| 42 | atacanelorigenreal | 24.773 | fundido+entra_der+suma_palabras | 17 | in_cubic (0.333) | 0.46 | 1.006 | 1.0 | 22.4 |  | sale_der+pierde_palabras | 21 |
| 43 | sinhormonassinteticas | 26.473 | sube+escala | 23 | in_cubic (0.164) | 0.91 | 0.565 | 37.0 | -2.0 |  | fundido+escala | 20 |
| 44 | MENOPAUSA | 27.04 | fundido+pop | 24 | in_quad (0.045) | 0.15 | 1.076 | -11.0 | 0.0 | seco | fundido+sale_der+pop | 21 |
| 45 | unacapsulapor | 27.973 | fundido+baja+pop | 27 | lineal (0.281) | 0.17 | 2.824 | -38.8 | -2.0 | zoom | sale_izq+escala | 14 |
| 46 | MENOPAUSIA Cspsulas de via | 28.807 | fundido+sube+escala | 11 | in_cubic (0.197) | 0.44 | 0.822 | 37.0 | -4.0 | desenfoque | fundido | 12 |
| 48 | MENOPAUSIA Capsulas de vit | 28.707 | fundido+pop | 16 | back_out (0.253) | 0.22 | 1.592 | -11.0 | 2.0 | desenfoque | fundido+sale_arriba+escala | 18 |
| 49 | coulriahoral" Graca xbtoe  | 28.84 | fundido+sube | 11 | in_out_cubic (0.138) | 0.36 | 0.945 | 20.0 | -2.0 | desenfoque | fundido+sale_arriba+pop | 11 |
| 50 | Grasa abdominal Control de | 28.707 | fundido+escala | 16 | in_quad (0.409) | 0.17 | 0.94 | 10.0 | -2.0 | desenfoque | fundido+sale_izq+pierde_palabras | 17 |
| 51 | Mecipulas yes | 28.74 | fundido | 15 | lineal (0.094) | 0.18 | 1.017 | -2.0 | 2.0 | fundido | fundido+sale_der+pierde_palabras | 15 |
| 52 | Seplemratdetes | 28.707 | fundido+pop | 15 | out_cubic (0.43) | 0.16 | 1.101 | 12.0 | 4.0 | fundido | fundido+sale_der+escala | 14 |
| 53 | Capsulas de vitaminas | 28.973 | fundido | 19 | out_quad (0.087) | 0.33 | 0.993 | 3.0 | 3.6 |  | fundido_corto | 3 |
| 54 | MENOPAUSIA Capsulas devita | 28.973 | fundido+sube+escala | 9 | out_cubic (0.142) | 0.22 | 0.815 | 93.0 | -2.0 | seco | corte | 0 |
| 55 | Ingredientes Objetirces Eq | 28.973 | fundido+sube | 17 | back_out (0.172) | 0.18 | 0.934 | 33.0 | 6.0 |  | corte | 0 |
| 56 | 30 cipudas vepinas Sopleme | 28.973 | fundido+pop | 9 | back_out (0.223) | 0.2 | 1.096 | 9.0 | -8.0 |  | corte | 0 |
| 58 | MENOPAUSIA | 30.173 | fundido+baja+escala | 17 | back_out (0.137) | 0.17 | 0.174 | -78.0 | 8.0 |  | fundido_corto | 7 |
| 59 | nenc | 30.007 | fundido+pop | 24 | out_quad (1.073) | 0.39 | 0.691 | 10.7 | -1.4 |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 60 | saletenemos02 | 30.073 | fundido | 18 | out_quad (0.184) | 0.42 | 0.968 | -0.5 | 0.0 | seco | sale_abajo+escala | 19 |
| 61 | MENOPAUSIA | 31.373 | fundido_corto | 12 | back_out (0.214) | 0.94 | 0.993 | 1.0 | 0.0 | seco | fin del video |  |
| 62 | unopor | 32.307 | corte | 0 | n/a (corte) (None) | 1.0 | 1.019 | -2.0 | 0.0 | seco | fundido_corto | 13 |
| 63 | limiteelunicopaso | 32.607 | sube+escala | 23 | out_quad (0.243) | 0.99 | 0.5 | 45.0 | -2.0 | seco | fundido+pop | 11 |
| 64 | NONOSALS | 33.273 | fundido+pop | 18 | in_out_cubic (0.251) | 0.2 | 1.098 | -10.0 | 0.0 |  | fundido+pop | 22 |
| 65 | quefaltaesanimarte | 34.14 | sube+escala | 14 | out_cubic (0.121) | 0.77 | 0.836 | 16.0 | 0.0 |  | escala | 10 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | VISIVGONBN | 0.0 | 0.5 | 0.5 | — |  |  |  |
| 1 | MENOPAUSA | 0.507 | 3.967 | 3.46 | — |  |  | 0.51 |
| 2 | hoyvamosahablar | 0.873 | 1.433 | 0.56 | Hoy vamos | 873 | 693 | 0.37 |
| 3 | deloque | 1.24 | 1.933 | 0.69 | lo que | -80 | 213 | 0.37 |
| 4 | Bratenn | 1.473 | 2.5 | 1.03 | — |  |  | 0.23 |
| 5 | loquetodos | 2.54 | 3.467 | 0.93 | que todos | -280 | 187 | 1.07 |
| 6 | ocultan | 2.973 | 3.867 | 0.89 | ocultan. | -567 | -113 | 0.43 |
| 7 | MENOPAUSA | 4.073 | 5.667 | 1.59 | — |  |  | 1.1 |
| 8 | si llevasmeses | 4.04 | 5.433 | 1.39 | Si llevas meses | -320 | 293 | -0.03 |
| 10 | panzaqueno | 5.94 | 6.5 | 0.56 | panza que | 320 | 440 | 1.9 |
| 11 | lahinchazondetodos | 6.54 | 7.767 | 1.23 | la hinchazón | -180 | 507 | 0.6 |
| 12 | ylos | 7.54 | 7.767 | 0.23 | y los | -320 | -373 | 1.0 |
| 13 | ylossofocosque | 8.107 | 8.667 | 0.56 | los sofocos | 127 | 227 | 0.57 |
| 14 | MENOPAUSA | 9.007 | 14.0 | 4.99 | — |  |  | 0.9 |
| 15 | noceden | 8.673 | 9.5 | 0.83 | no ceden | 53 | 260 | -0.33 |
| 16 | yseguissin | 9.273 | 10.267 | 0.99 | seguís sin | -267 | 227 | 0.6 |
| 17 | Iace | 10.273 | 10.233 | -0.04 | hacer | 233 | -67 | 1.0 |
| 18 | nadaalrespecto | 10.273 | 11.033 | 0.76 | al respecto, | -207 | -87 | 0.0 |
| 20 | lainformacion | 12.24 | 12.667 | 0.43 | la información. | 40 | -213 | 1.97 |
| 21 | latenes | 13.14 | 13.933 | 0.79 | La tenés. | -60 | 113 | 0.9 |
| 22 | elproblemaes | 13.973 | 14.933 | 0.96 | El problema | -207 | 273 | 0.83 |
| 23 | MENOPAUSIA | 14.573 | 15.2 | 0.63 | — |  |  | 0.6 |
| 24 | seguis | 14.907 | 14.933 | 0.03 | seguís | -53 | -287 | 0.33 |
| 25 | seguisesperandoelmomento | 15.24 | 16.367 | 1.13 | seguís esperando | 280 | 807 | 0.33 |
| 26 | mientraselcuerpo | 16.573 | 17.433 | 0.86 | mientras el | 33 | 413 | 1.33 |
| 27 | sinelacompanamiento hormon | 17.473 | 18.933 | 1.46 | el acompañamiento hormonal | -307 | 33 | 0.9 |
| 29 | MENOPAUSA | 19.74 | 20.2 | 0.46 | Menos | -260 | -140 | 2.27 |
| 30 | meno | 19.94 | 20.0 | 0.06 | Menos | -60 | -340 | 0.2 |
| 31 | MENOPAUSIA Capsulas devita | 20.107 | 23.267 | 3.16 | — |  |  | 0.17 |
| 32 | Grass sbdorasmat" | 20.107 | 20.333 | 0.23 | — |  |  | 0.0 |
| 33 | menotrabajasobreesa | 20.007 | 21.5 | 1.49 | Menos trabajas | 7 | 780 | -0.1 |
| 34 | Grass abdomtinal" Control  | 20.473 | 23.367 | 2.89 | — |  |  | 0.47 |
| 35 | tersaseprdpsor | 20.473 | 21.367 | 0.89 | — |  |  | 0.0 |
| 36 | 30.cipsulasve | 21.173 | 22.867 | 1.69 | — |  |  | 0.7 |
| 37 | causa | 21.24 | 21.8 | 0.56 | causa, | 80 | 260 | 0.07 |
| 39 | loscambiossongraduales | 22.607 | 23.9 | 1.29 | son graduales | -513 | 140 | 1.37 |
| 40 | MENOPAUSA | 23.307 | 24.5 | 1.19 | — |  |  | 0.7 |
| 41 | perosesostienenporque | 23.673 | 24.8 | 1.13 | sostienes porque | -447 | 120 | 0.37 |
| 42 | atacanelorigenreal | 24.773 | 26.433 | 1.66 | origen real, | -427 | 613 | 1.1 |
| 43 | sinhormonassinteticas | 26.473 | 27.9 | 1.43 | hormonas sintéticas. | -287 | 80 | 1.7 |
| 44 | MENOPAUSA | 27.04 | 29.0 | 1.96 | — |  |  | 0.57 |
| 45 | unacapsulapor | 27.973 | 28.867 | 0.89 | Una cápsula | 33 | 387 | 0.93 |
| 46 | MENOPAUSIA Cspsulas de via | 28.807 | 29.6 | 0.79 | — |  |  | 0.83 |
| 48 | MENOPAUSIA Capsulas de vit | 28.707 | 30.3 | 1.59 | — |  |  | -0.1 |
| 49 | coulriahoral" Graca xbtoe  | 28.84 | 29.133 | 0.29 | — |  |  | 0.13 |
| 50 | Grasa abdominal Control de | 28.707 | 30.333 | 1.63 | — |  |  | -0.13 |
| 51 | Mecipulas yes | 28.74 | 29.2 | 0.46 | — |  |  | 0.03 |
| 52 | Seplemratdetes | 28.707 | 29.167 | 0.46 | — |  |  | -0.03 |
| 53 | Capsulas de vitaminas | 28.973 | 31.333 | 2.36 | cápsula por día. | 833 | 2433 | 0.27 |
| 54 | MENOPAUSIA Capsulas devita | 28.973 | 31.333 | 2.36 | — |  |  | 0.0 |
| 55 | Ingredientes Objetirces Eq | 28.973 | 31.333 | 2.36 | — |  |  | 0.0 |
| 56 | 30 cipudas vepinas Sopleme | 28.973 | 31.333 | 2.36 | — |  |  | 0.0 |
| 58 | MENOPAUSIA | 30.173 | 31.333 | 1.16 | — |  |  | 1.2 |
| 59 | nenc | 30.007 | 30.75 | 0.74 | — |  |  | -0.17 |
| 60 | saletenemos02 | 30.073 | 31.467 | 1.39 | sale tenemos | -47 | 787 | 0.07 |
| 61 | MENOPAUSIA | 31.373 | 36.25 | 4.88 | — |  |  | 1.3 |
| 62 | unopor | 32.307 | 32.267 | -0.04 | por | 507 | 87 | 0.93 |
| 63 | limiteelunicopaso | 32.607 | 34.133 | 1.53 | único paso | -933 | 113 | 0.3 |
| 64 | NONOSALS | 33.273 | 33.933 | 0.66 | — |  |  | 0.67 |
| 65 | quefaltaesanimarte | 34.14 | 35.733 | 1.59 | es animarte. | -380 | 33 | 0.87 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-359 y 471-526
# transiciones detectadas con señal clara: 108
# n=108
# onset_ms (pico de cambio - inicio whisper de la palabra): media=10.8 mediana=0.0 min=-67 max=100
# height del pico (px), n=108: media=47.4 min=14 max=54 mediana=54.0
# width del pico (px), n=108: media=268.9 min=127 max=358 mediana=266.0
# duracion hasta asentar (ms desde el pico), n=90: media=112.6 min=67 max=333
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | VISIVGONBN | 63.1 | 13.6 | 42 | 1 | bajo_el_cuello | 266 | 455 | 345 | 389 | 995 |
| 1 | MENOPAUSA | 71.5 | 16.4 | 57 | 1 | bajo_el_cuello | 430 | 456 | 302 | 311 | 1006 |
| 2 | hoyvamosahablar | 78.0 | 51.1 | 63 | 1 | bajo_el_cuello | 553 | 456 | 302 | 311 | 1006 |
| 3 | deloque | 78.1 | 25.0 | 72 | 1 | bajo_el_cuello | 465 | 440 | 300 | 329 | 921 |
| 4 | Bratenn | 77.1 | 9.2 | 33 | 1 | bajo_el_cuello | 412 | 444 | 292 | 384 | 868 |
| 5 | loquetodos | 78.2 | 32.8 | 63 | 1 | bajo_el_cuello | 387 | 430 | 293 | 342 | 837 |
| 6 | ocultan | 77.9 | 20.0 | 57 | 1 | bajo_el_cuello | 333 | 417 | 302 | 421 | 786 |
| 7 | MENOPAUSA | 68.1 | 16.1 | 66 | 1 | bajo_el_cuello | 279 | 456 | 293 | 372 | 924 |
| 8 | si llevasmeses | 77.9 | 30.0 | 58 | 1 | bajo_el_cuello | 471 | 456 | 293 | 372 | 924 |
| 10 | panzaqueno | 78.2 | 36.4 | 57 | 1 | bajo_el_cuello | 681 | 455 | 241 | -10 | 1128 |
| 11 | lahinchazondetodos | 78.0 | 45.0 | 61 | 1 | bajo_el_cuello | 664 | 256 | 423 | -42 | 1117 |
| 12 | ylos | 78.0 | 13.9 | 72 | 1 | bajo_el_cuello | 716 | 389 | 297 | -34 | 1175 |
| 13 | ylossofocosque | 78.0 | 45.6 | 57 | 1 | bajo_el_cuello | 724 | 418 | 275 | -46 | 1174 |
| 14 | MENOPAUSA | 68.6 | 12.5 | 34 | 1 | bajo_el_cuello | 344 | 455 | 343 | 425 | 963 |
| 15 | noceden | 78.0 | 25.0 | 57 | 1 | bajo_el_cuello | 513 | 455 | 343 | 425 | 963 |
| 16 | yseguissin | 78.1 | 26.7 | 70 | 1 | bajo_el_cuello | 482 | 460 | 332 | 450 | 938 |
| 17 | Iace | 77.9 | 14.2 | 33 | 1 | bajo_el_cuello | 467 | 455 | 344 | 463 | 908 |
| 18 | nadaalrespecto | 78.0 | 31.4 | 61 | 1 | bajo_el_cuello | 453 | 460 | 345 | 464 | 906 |
| 20 | lainformacion | 78.0 | 36.7 | 54 | 1 | bajo_el_cuello | 443 | 465 | 350 | 474 | 893 |
| 21 | latenes | 78.0 | 21.4 | 63 | 1 | bajo_el_cuello | 447 | 590 | 225 | 515 | 900 |
| 22 | elproblemaes | 78.2 | 38.6 | 57 | 1 | bajo_el_cuello | 507 | 455 | 351 | 440 | 954 |
| 23 | MENOPAUSIA | 59.8 | 12.8 | 51 | 1 | sin_cara |  |  |  |  |  |
| 24 | seguis | 78.0 | 18.3 | 72 | 1 | sin_cara |  |  |  |  |  |
| 25 | seguisesperandoelmomen | 78.1 | 62.6 | 72 | 1 | sin_cara |  |  |  |  |  |
| 26 | mientraselcuerpo | 78.2 | 48.3 | 63 | 1 | sin_cara |  |  |  |  |  |
| 27 | sinelacompanamiento ho | 77.1 | 60.4 | 92 | 1 | sin_cara |  |  |  |  |  |
| 29 | MENOPAUSA | 58.1 | 14.2 | 42 | 1 | sin_cara |  |  |  |  |  |
| 30 | meno | 78.0 | 15.8 | 45 | 1 | sin_cara |  |  |  |  |  |
| 31 | MENOPAUSIA Capsulas de | 57.0 | 26.9 | 65 | 4 | sin_cara |  |  |  |  |  |
| 32 | Grass sbdorasmat" | 63.7 | 22.5 | 69 | 1 | sin_cara |  |  |  |  |  |
| 33 | menotrabajasobreesa | 78.2 | 48.1 | 60 | 1 | sin_cara |  |  |  |  |  |
| 34 | Grass abdomtinal" Cont | 64.5 | 23.1 | 51 | 2 | sin_cara |  |  |  |  |  |
| 35 | tersaseprdpsor | 72.0 | 18.3 | 45 | 1 | sin_cara |  |  |  |  |  |
| 36 | 30.cipsulasve | 72.3 | 13.9 | 33 | 1 | sin_cara |  |  |  |  |  |
| 37 | causa | 78.2 | 15.6 | 45 | 1 | sin_cara |  |  |  |  |  |
| 39 | loscambiossongraduales | 78.0 | 50.3 | 63 | 1 | bajo_el_cuello | 466 | 467 | 333 | 424 | 921 |
| 40 | MENOPAUSA | 60.6 | 13.5 | 57 | 1 | bajo_el_cuello | 156 | 472 | 337 | 437 | 940 |
| 41 | perosesostienenporque | 78.1 | 56.3 | 61 | 1 | bajo_el_cuello | 468 | 465 | 351 | 451 | 919 |
| 42 | atacanelorigenreal | 78.0 | 42.0 | 57 | 1 | bajo_el_cuello | 733 | 296 | 591 | 287 | 1183 |
| 43 | sinhormonassinteticas | 78.0 | 48.3 | 57 | 1 | bajo_el_cuello | 445 | 456 | 353 | 469 | 896 |
| 44 | MENOPAUSA | 64.5 | 13.0 | 57 | 1 | bajo_el_cuello | 212 | 456 | 353 | 442 | 923 |
| 45 | unacapsulapor | 78.1 | 41.7 | 60 | 1 | sin_cara |  |  |  |  |  |
| 46 | MENOPAUSIA Cspsulas de | 44.8 | 24.4 | 84 | 1 | sin_cara |  |  |  |  |  |
| 48 | MENOPAUSIA Capsulas de | 55.0 | 26.5 | 69 | 5 | sin_cara |  |  |  |  |  |
| 49 | coulriahoral" Graca xb | 55.7 | 22.0 | 40 | 4 | sin_cara |  |  |  |  |  |
| 50 | Grasa abdominal Contro | 59.3 | 21.9 | 68 | 1 | sin_cara |  |  |  |  |  |
| 51 | Mecipulas yes | 67.8 | 17.2 | 30 | 1 | sin_cara |  |  |  |  |  |
| 52 | Seplemratdetes | 68.8 | 21.1 | 45 | 1 | sin_cara |  |  |  |  |  |
| 53 | Capsulas de vitaminas | 50.0 | 25.0 | 48 | 1 | sin_cara |  |  |  |  |  |
| 54 | MENOPAUSIA Capsulas de | 51.2 | 24.9 | 47 | 7 | sin_cara |  |  |  |  |  |
| 55 | Ingredientes Objetirce | 58.7 | 24.7 | 40 | 5 | sin_cara |  |  |  |  |  |
| 56 | 30 cipudas vepinas Sop | 68.1 | 20.4 | 30 | 2 | sin_cara |  |  |  |  |  |
| 58 | MENOPAUSIA | 47.7 | 26.5 | 69 | 1 | sin_cara |  |  |  |  |  |
| 59 | nenc | 53.8 | 8.3 | 303 | 1 | sin_cara |  |  |  |  |  |
| 60 | saletenemos02 | 77.9 | 39.3 | 55 | 1 | sin_cara |  |  |  |  |  |
| 61 | MENOPAUSIA | 66.8 | 11.9 | 51 | 1 | bajo_el_cuello | 296 | 456 | 351 | 431 | 959 |
| 62 | unopor | 78.3 | 20.8 | 60 | 1 | bajo_el_cuello | 472 | 455 | 347 | 466 | 919 |
| 63 | limiteelunicopaso | 77.9 | 36.1 | 69 | 1 | bajo_el_cuello | 485 | 444 | 366 | 444 | 944 |
| 64 | NONOSALS | 65.2 | 11.1 | 54 | 1 | bajo_el_cuello | 223 | 461 | 352 | 481 | 919 |
| 65 | quefaltaesanimarte | 78.0 | 55.0 | 72 | 1 | bajo_el_cuello | 479 | 463 | 347 | 460 | 938 |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «VISIVGONBN» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('KayPhoDu-Bold', 0.05), ('jsMath-cmbx10', 0.029), ('jsMath-cmr10', 0.026)]`
- familia_tal_cual: `[('Redacted-Regular', 0.937), ('ZillaSlabHighlight-Regular', 0.019), ('ZillaSlabHighlight-Bold', 0.014)]`
- estilo_letra: `clara`
- color_letra: `#EDDEFA`
- trazo_rel_alto_letra: `0.336`
- contorno_oscuro_px: `0`
- contorno_color: `#BEADDF`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#A9A3D4', 'desvio': 45.1}`
- mayusculas: `True`
- medida_casa: `no hay cuadro limpio cerca`

### #10 · «panzaqueno» · t=6.4
![10](recortes/ev10_6.40.png)

- familia_tinta: `[('Phetsarath-Regular', 0.032), ('AksaraBaliGalang-Regular', 0.028), ('KarlaTamilInclined-Bold', 0.022)]`
- familia_tal_cual: `[('Redacted-Regular', 0.787), ('ZillaSlabHighlight-Regular', 0.106), ('ZillaSlabHighlight-Bold', 0.043)]`
- estilo_letra: `oscura`
- mayusculas: `False`

### #22 · «elproblemaes» · t=14.9
![22](recortes/ev22_14.90.png)

- familia_tinta: `[('KarlaTamilInclined-Bold', 0.005), ('BarlowCondensed-MediumItalic', 0.005), ('AdobeBlank-Regular', 0.003)]`
- familia_tal_cual: `[('Chenla', 0.057), ('Redacted-Regular', 0.038), ('Content-Bold', 0.026)]`
- estilo_letra: `oscura`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#FFFEFF', 'contraste': 1.01, 'oscurece_anillo_1a6px': [0.0, -1.3, -1.0, -0.7, 0.0, 0.0], 'sombra_corrida_px': [-19.9, 9.9], 'alto_tinta_px': 26, 'ancho_tinta_px': 151}`

### #33 · «menotrabajasobreesa» · t=20.9
![33](recortes/ev33_20.90.png)

- familia_tinta: `[('MergeOne-Regular', 0.685), ('RethinkSans[wght]', 0.098), ('Lato-Regular', 0.066)]`
- familia_tal_cual: `[('Alexandria[wght]', 0.878), ('Lato-SemiBold', 0.034), ('NATS-Regular', 0.014)]`
- estilo_letra: `oscura`
- color_letra: `#0F0D0D`
- trazo_rel_alto_letra: `0.097`
- contorno_oscuro_px: `0`
- contorno_color: `#FAF8F9`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFEFF', 'desvio': 1.4}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#989597', 'contraste': None, 'oscurece_anillo_1a6px': [0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'sombra_corrida_px': [2.6, -4.3], 'alto_tinta_px': 18, 'ancho_tinta_px': 176}`

### #44 · «MENOPAUSA» · t=27.9
![44](recortes/ev44_27.90.png)

- familia_tinta: `[('Codystar-Regular', 0.806), ('RubikPixels-Regular', 0.121), ('GiveYouGlory', 0.01)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.588), ('ZillaSlabHighlight-Bold', 0.196), ('Redacted-Regular', 0.184)]`
- estilo_letra: `oscura`
- color_letra: `#3F295C`
- trazo_rel_alto_letra: `0.1`
- contorno_oscuro_px: `0`
- contorno_color: `#9E83BD`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#B09BDC', 'desvio': 28.9}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#B3A2DA', 'contraste': None, 'oscurece_anillo_1a6px': [-4.0, 16.0, 3.7, 2.0, 0.5, 2.3], 'sombra_corrida_px': [-5.2, 3.1], 'alto_tinta_px': 25, 'ancho_tinta_px': 52}`

### #54 · «MENOPAUSIA Capsulas devitaminas Ingredientes Obetiat Equilibrio hormonal Grasa abdominal Control de antolos* Aumento de energlu*» · t=29.9
![54](recortes/ev54_29.90.png)

- familia_tinta: `[('SyneTactile-Regular', 0.039), ('MaShanZheng-Regular', 0.039), ('ZhiMangXing-Regular', 0.036)]`
- familia_tal_cual: `[('Redacted-Regular', 0.78), ('ZillaSlabHighlight-Regular', 0.043), ('FlowCircular-Regular', 0.022)]`
- estilo_letra: `oscura`
- color_letra: `#472546`
- trazo_rel_alto_letra: `0.137`
- contorno_oscuro_px: `0`
- contorno_color: `#754E6F`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#784C6D', 'desvio': 17.1}`
- mayusculas: `False`
- interlinea_rel: `0.67`
- tamano_renglones: `[0.0344, 0.0281, 0.0235, 0.0281, 0.025, 0.0281, 0.0266]`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | VISIVGONBN |  | 0.5 | 0.5 | True | — |  |
| 1 | MENOPAUSA |  | 3.46 | 0.5 | True | — |  |
| 2 | hoyvamosahablar | 0.67 | 0.56 | 0.75 | False | — |  |
| 3 | deloque | 0.77 | 0.69 | 0.5 | True | — |  |
| 4 | Bratenn |  | 1.03 | 0.5 | True | — |  |
| 5 | loquetodos | 0.84 | 0.93 | 0.5 | True | — |  |
| 6 | ocultan | 1.0 | 0.89 | 0.5 | True | — |  |
| 7 | MENOPAUSA |  | 1.59 | 0.5 | True | — |  |
| 8 | si llevasmeses | 0.97 | 1.39 | 0.65 | True | — |  |
| 10 | panzaqueno | 0.84 | 0.56 | 0.5 | True | — |  |
| 11 | lahinchazondetodos | 0.73 | 1.23 | 0.9 | True | — |  |
| 12 | ylos | 0.89 | 0.23 | 0.5 | False | — |  |
| 13 | ylossofocosque | 0.8 | 0.56 | 0.7 | False | — |  |
| 14 | MENOPAUSA |  | 4.99 | 0.5 | True | — |  |
| 15 | noceden | 0.93 | 0.83 | 0.5 | True | — |  |
| 16 | yseguissin | 0.9 | 0.99 | 0.5 | True | — |  |
| 17 | Iace | 0.67 | -0.04 | 0.5 | False | — |  |
| 18 | nadaalrespecto | 0.8 | 0.76 | 0.7 | True | — |  |
| 20 | lainformacion | 0.96 | 0.43 | 0.65 | False | — |  |
| 21 | latenes | 0.93 | 0.79 | 0.5 | True | — |  |
| 22 | elproblemaes | 0.87 | 0.96 | 0.6 | True | — |  |
| 23 | MENOPAUSIA |  | 0.63 | 0.5 | True | — |  |
| 24 | seguis | 1.0 | 0.03 | 0.5 | False | — |  |
| 25 | seguisesperandoelmomento | 0.75 | 1.13 | 1.2 | False | — |  |
| 26 | mientraselcuerpo | 0.74 | 0.86 | 0.8 | True | — |  |
| 27 | sinelacompanamiento hormon | 0.93 | 1.46 | 1.35 | True | — |  |
| 29 | MENOPAUSA | 0.71 | 0.46 | 0.5 | False | — |  |
| 30 | meno | 0.89 | 0.06 | 0.5 | False | — |  |
| 31 | MENOPAUSIA Capsulas devita |  | 3.16 | 4.1 | False | — |  |
| 32 | Grass sbdorasmat" |  | 0.23 | 0.75 | False | — |  |
| 33 | menotrabajasobreesa | 0.73 | 1.49 | 0.95 | True | — |  |
| 34 | Grass abdomtinal" Control  |  | 2.89 | 1.55 | True | — |  |
| 35 | tersaseprdpsor |  | 0.89 | 0.7 | True | — |  |
| 36 | 30.cipsulasve |  | 1.69 | 0.5 | True | — |  |
| 37 | causa | 1.0 | 0.56 | 0.5 | True | — |  |
| 39 | loscambiossongraduales | 0.69 | 1.29 | 1.1 | True | — |  |
| 40 | MENOPAUSA |  | 1.19 | 0.5 | True | — |  |
| 41 | perosesostienenporque | 0.76 | 1.13 | 1.05 | True | — |  |
| 42 | atacanelorigenreal | 0.69 | 1.66 | 0.9 | True | — |  |
| 43 | sinhormonassinteticas | 0.9 | 1.43 | 1.05 | True | — |  |
| 44 | MENOPAUSA |  | 1.96 | 0.5 | True | — |  |
| 45 | unacapsulapor | 0.83 | 0.89 | 0.65 | True | — |  |
| 46 | MENOPAUSIA Cspsulas de via |  | 0.79 | 1.15 | False | — |  |
| 48 | MENOPAUSIA Capsulas de vit |  | 1.59 | 4.2 | False | — |  |
| 49 | coulriahoral" Graca xbtoe  |  | 0.29 | 2.4 | False | — |  |
| 50 | Grasa abdominal Control de |  | 1.63 | 1.5 | True | — |  |
| 51 | Mecipulas yes |  | 0.46 | 0.6 | False | — |  |
| 52 | Seplemratdetes |  | 0.46 | 0.7 | False | — |  |
| 53 | Capsulas de vitaminas | 0.61 | 2.36 | 0.95 | True | — |  |
| 54 | MENOPAUSIA Capsulas devita |  | 2.36 | 5.6 | False | — |  |
| 55 | Ingredientes Objetirces Eq |  | 2.36 | 4.3 | False | — |  |
| 56 | 30 cipudas vepinas Sopleme |  | 2.36 | 1.65 | True | — |  |
| 58 | MENOPAUSIA |  | 1.16 | 0.5 | True | — |  |
| 59 | nenc |  | 0.74 | 0.5 | True | — |  |
| 60 | saletenemos02 | 0.88 | 1.39 | 0.55 | True | — |  |
| 61 | MENOPAUSIA |  | 4.88 | 0.5 | True | — |  |
| 62 | unopor | 0.67 | -0.04 | 0.5 | False | — |  |
| 63 | limiteelunicopaso | 0.67 | 1.53 | 0.85 | True | — |  |
| 64 | NONOSALS |  | 0.66 | 0.5 | True | — |  |
| 65 | quefaltaesanimarte | 0.69 | 1.59 | 0.9 | True | — |  |


## Límites

- se midió una muestra de 60 eventos de 67 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
