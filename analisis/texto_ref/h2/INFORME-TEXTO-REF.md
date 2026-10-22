# Texto de la referencia · h2.mp4

- duración 62.23 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (58 con curva de entrada medible)
- datos reusados del caché: OCR propio (101 s, CPU); transcripción h2.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 2, 'fundido+pop': 6, 'fundido+baja+pop': 4, 'fundido+escala': 5, 'fundido+entra_izq+pop': 1, 'fundido+baja+escala': 8, 'pop': 6, 'baja+pop': 3, 'fundido+sube+escala': 2, 'baja+escala': 2, 'fundido': 3, 'fundido+entra_der+pop': 2, 'fundido+entra_der+escala': 1, 'fundido+suma_palabras': 1, 'escala': 2, 'corte': 2, 'fundido+sube+pop': 1, 'sube+escala': 2, 'sube+pop': 2, 'fundido_corto': 2, 'fundido+entra_izq+escala': 2, 'fundido+entra_der': 1}
- **easings**: {'in_cubic': 21, 'in_quad': 3, 'lineal': 11, 'back_out': 12, 'out_cubic': 2, 'n/a (corte)': 2, 'out_quad': 7}
- **duración de entrada (cuadros)**: mediana 19 · rango 0-25
- **entrada − inicio de la palabra (ms)**: mediana -80 · rango -660…280
- **relación con la cabeza**: {'sobre_el_cuello': 1, 'bajo_el_cuello': 54, 'sin_cara': 4, 'arriba_de_la_cabeza': 1}
- **y del centro del texto (%)**: mediana 71.8
- **familia (1.ª opción sobre la tinta)**: {'IBMPlexSansDevanagari-Light': 1, 'Poppins-SemiBold': 2, 'SpaceMono-Bold': 1, 'ComingSoon-Regular': 1, 'BeVietnamPro-Bold': 1}
- **lectura insuficiente**: 21
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.718, 'h_letra': 0.0428}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Doc,sepuedepararel pitidoo | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | sale_arriba+escala | 6 |
| 1 | Doc el Pitido | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+sale_izq+pierde_palabras | 10 |
| 3 | frenar o me | 1.04 | fundido+pop | 10 | in_cubic (0.319) | 0.56 | 1.346 | 7.0 | -2.0 | seco | pop | 10 |
| 5 | anb o sa | 3.74 | fundido+baja+pop | 19 | in_quad (0.14) | 0.56 | 1.333 | -88.0 | 2.0 | seco | fundido+sale_arriba+pop | 23 |
| 6 | sale porque | 4.04 | fundido+escala | 25 | lineal (0.172) | 0.47 | 0.825 | -13.6 | 0.0 | seco | pop | 4 |
| 8 | de los casos | 5.74 | fundido+entra_izq+pop | 19 | in_cubic (0.392) | 0.5 | 1.402 | 20.9 | -35.8 | seco | fundido+pop | 15 |
| 10 | es una | 6.94 | fundido+baja+escala | 13 | in_cubic (0.263) | 0.65 | 0.719 | -19.1 | 0.0 | seco | fundido+sale_abajo+pop | 10 |
| 11 | condena | 7.207 | pop | 19 | back_out (0.246) | 0.98 | 1.0 | 0.0 | 0.0 | seco | sale_arriba+pop | 13 |
| 13 | lo que falla | 8.173 | fundido+pop | 14 | in_cubic (0.334) | 0.44 | 1.194 | 6.0 | 4.2 | seco | corte | 0 |
| 15 | oido el oido | 9.173 | fundido+pop | 21 | lineal (0.274) | 0.29 | 0.351 | 11.0 | -7.0 | seco | sale_arriba+escala | 14 |
| 17 | del riego de | 10.54 | fundido+baja+escala | 25 | in_cubic (0.278) | 0.56 | 0.627 | -53.0 | -6.0 |  | fundido_corto | 12 |
| 18 | sangre y | 11.207 | baja+pop | 20 | in_cubic (0.76) | 0.96 | 0.573 | -83.0 | 3.5 |  | sale_abajo+pop | 12 |
| 20 | llega menos | 12.307 | fundido+sube+escala | 16 | lineal (0.145) | 0.37 | 0.804 | 36.6 | -1.4 |  | fundido+sale_arriba+pop | 16 |
| 22 | necesita sus | 13.207 | pop | 20 | in_cubic (3.386) | 0.97 | 0.898 | 6.0 | 3.8 | zoom | sale_izq | 13 |
| 23 | celulas empiezan | 14.207 | baja+escala | 20 | in_cubic (0.426) | 0.95 | 0.394 | -48.0 | 24.0 | seco | sale_arriba+pop | 16 |
| 25 | aparece el | 15.607 | fundido | 12 | lineal (0.203) | 0.35 | 1.006 | -1.0 | 0.0 |  | fundido+sale_arriba+escala | 21 |
| 27 | esas celulas | 17.207 | fundido+entra_der+pop | 20 | out_cubic (0.127) | 0.43 | 0.521 | 3.9 | 34.0 |  | sale_izq+pop | 11 |
| 28 | quedan sin | 17.64 | fundido+entra_der+escala | 20 | in_cubic (0.839) | 0.63 | 0.526 | 12.5 | 14.2 | seco | sale_abajo+escala | 9 |
| 30 | mandan una | 18.807 | fundido+escala | 17 | lineal (0.443) | 0.51 | 0.821 | -9.4 | 7.5 |  | fundido+pop | 13 |
| 32 | que el | 20.007 | fundido+suma_palabras | 7 | lineal (0.218) | 0.48 | 0.959 | 9.0 | 4.0 |  | fundido+sale_arriba+escala | 8 |
| 34 | escuchando como | 20.873 | pop | 14 | back_out (0.226) | 0.97 | 0.99 | -1.0 | 2.0 |  | sale_abajo+pop | 8 |
| 35 | un Zumbido | 21.54 | fundido+sube+escala | 24 | in_quad (0.198) | 0.43 | 0.864 | 100.0 | 4.0 | seco | sale_abajo+pop | 10 |
| 37 | Pero yo probe | 23.373 | escala | 4 | back_out (0.145) | 0.88 | 1.02 | -4.0 | -7.0 |  | corte | 0 |
| 39 | no paso nada | 24.94 | corte | 0 | n/a (corte) (None) | 0.99 | 1.022 | 0.9 | 0.0 | seco | fundido+sale_abajo | 14 |
| 40 | audifonos sube | 25.64 | fundido+sube+pop | 21 | in_cubic (0.525) | 0.41 | 0.989 | 19.1 | 6.0 | seco | sale_arriba+pop | 14 |
| 42 | afuera nunca | 27.34 | sube+escala | 15 | in_cubic (0.242) | 0.98 | 0.618 | 66.0 | 2.0 | seco | sale_arriba+escala | 4 |
| 44 | de adentro | 28.873 | baja+pop | 14 | in_cubic (1.051) | 1.0 | 1.452 | -16.0 | 0.0 | seco | fundido+sale_der+pop | 22 |
| 45 | por eso | 29.44 | fundido+pop | 13 | back_out (2.252) | 0.28 | 0.928 | 14.0 | -5.0 |  | fundido+sale_arriba+escala | 19 |
| 47 | lo mismo | 30.007 | fundido+escala | 20 | in_cubic (0.384) | 0.16 | 0.93 | 1.0 | 2.0 |  | sale_abajo+escala | 14 |
| 49 | clave no esta | 32.04 | fundido+baja+escala | 24 | in_cubic (0.287) | 0.47 | 0.679 | -45.0 | 1.0 | seco | sale_abajo+pop | 11 |
| 51 | el mundo sino | 33.14 | pop | 20 | back_out (0.252) | 1.0 | 1.0 | 2.0 | 2.0 |  | corte | 0 |
| 52 | en devolverle | 33.94 | pop | 10 | back_out (0.213) | 1.0 | 0.98 | -2.0 | -0.1 | seco | pop | 9 |
| 54 | yreparacion | 35.607 | fundido+baja+escala | 23 | out_quad (0.425) | 0.54 | 0.32 | -81.0 | -2.3 | seco | pop | 12 |
| 56 | dej6 de | 37.24 | fundido+baja+escala | 19 | in_cubic (0.539) | 0.49 | 0.447 | -47.0 | -22.0 | seco | fundido+pop | 11 |
| 57 | recibirlas | 37.607 | sube+escala | 21 | in_cubic (0.369) | 0.87 | 0.531 | 33.0 | -4.0 | seco | sale_arriba+escala | 19 |
| 59 | Entralaps es | 38.407 | sube+pop | 6 | in_cubic (0.311) | 0.73 | 1.144 | 75.0 | 58.0 | seco | fundido+sale_izq+escala | 17 |
| 61 | SIENESTAR CLARIDAO ENERGIA | 38.607 | fundido | 20 | out_quad (0.243) | 0.55 | 0.967 | -6.0 | 0.0 | seco | fundido | 22 |
| 62 | 60ml HUSTRIAARCENTINA | 38.607 | fundido_corto | 19 | back_out (0.205) | 0.72 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba | 22 |
| 64 | Ginkgo que | 40.273 | fundido+escala | 18 | in_cubic (0.215) | 0.53 | 0.637 | -13.0 | 0.0 | seco | fundido+pop | 22 |
| 66 | MICROCIRCULACIONALOIDO | 41.007 | escala | 8 | in_quad (0.259) | 1.0 | 0.858 | -11.3 | 0.0 | seco | pop | 24 |
| 68 | NEDAA | 41.007 | fundido_corto | 7 | back_out (0.179) | 0.84 | 1.018 | 0.0 | 0.0 | seco | corte | 0 |
| 69 | abre la | 40.773 | fundido+entra_izq+escala | 10 | out_quad (0.113) | 0.32 | 0.383 | -3.0 | -35.1 | desenfoque | fundido+sale_abajo+escala | 9 |
| 71 | etanina que | 42.04 | fundido+escala | 24 | in_cubic (1.31) | 0.55 | 0.817 | -11.7 | 12.1 | seco | fundido+pop | 24 |
| 73 | calma el | 42.673 | fundido+baja+escala | 20 | out_quad (0.204) | 0.58 | 1.036 | -21.0 | 1.8 | seco | pop | 9 |
| 74 | cortisol y | 43.04 | fundido+entra_izq+escala | 24 | lineal (0.297) | 0.4 | 0.212 | -22.5 | -30.8 | seco | pop | 13 |
| 76 | MDAA | 44.007 | fundido+pop | 25 | in_cubic (1.092) | 0.29 | 1.069 | 4.6 | 0.0 | seco | fundido+escala | 20 |
| 78 | que repara el | 44.54 | fundido+baja+escala | 25 | back_out (0.463) | 0.39 | 0.483 | -26.1 | 1.0 |  | fundido_corto | 12 |
| 79 | nervio auditivo | 45.307 | pop | 8 | back_out (0.526) | 1.0 | 0.804 | -11.4 | 0.0 | seco | sale_arriba+escala | 9 |
| 81 | en gotas bajo | 46.54 | fundido | 9 | lineal (0.211) | 0.34 | 1.012 | -2.0 | 0.0 |  | fundido+sale_izq+escala | 17 |
| 83 | los activos | 48.04 | fundido+baja+pop | 21 | out_quad (0.285) | 0.42 | 0.63 | -37.3 | 2.0 |  | corte | 0 |
| 85 | al torrente | 50.107 | fundido+entra_der | 23 | out_quad (0.18) | 0.39 | 0.97 | -1.0 | 22.0 |  | corte | 0 |
| 86 | sin que el | 50.873 | baja+pop | 14 | out_quad (0.172) | 0.96 | 0.554 | -59.1 | -4.0 |  | fundido+sale_arriba+escala | 16 |
| 88 | destruya como | 51.907 | baja+escala | 13 | out_cubic (0.407) | 0.96 | 0.788 | -26.8 | 3.2 | seco | sale_arriba+escala | 6 |
| 90 | SR11IRA | 53.507 | fundido+entra_der+pop | 23 | lineal (0.26) | 0.24 | 2.08 | -13.3 | 18.0 |  | fundido+sale_abajo+escala | 16 |
| 91 | MENTRA | 54.273 | corte | 0 | n/a (corte) (None) | 0.96 | 0.992 | 1.0 | 0.0 | seco | escala | 24 |
| 93 | verdad no es | 55.14 | fundido+pop | 17 | back_out (4.943) | 0.46 | 0.778 | -10.0 | 8.0 | seco | sale_arriba+pop | 14 |
| 95 | fisiologia tenes | 56.54 | sube+pop | 25 | in_cubic (0.502) | 0.83 | 0.356 | 67.0 | 4.6 | seco | sale_arriba+escala | 12 |
| 96 | el link abajo | 57.44 | fundido+baja+pop | 11 | lineal (0.122) | 0.16 | 1.135 | -20.0 | 2.0 |  | fundido+sale_izq+pop | 17 |
| 98 | de garantia y | 59.04 | fundido+baja+pop | 25 | lineal (0.281) | 0.44 | 0.512 | -52.0 | 7.8 | seco | sale_abajo+pop | 11 |
| 100 | si no notas | 60.94 | fundido+baja+escala | 12 | back_out (0.198) | 0.57 | 0.448 | -86.1 | 26.0 | seco | fundido+sale_arriba+escala | 16 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | Doc,sepuedepararel pitidoo | 0.0 | 2.667 | 2.67 | — |  |  |  |
| 1 | Doc el Pitido | 0.0 | 1.333 | 1.33 | Doc, ¿el pitido | 0 | 233 | 0.0 |
| 3 | frenar o me | 1.04 | 2.467 | 1.43 | frenar o me | -440 | 167 | 1.04 |
| 5 | anb o sa | 3.74 | 4.467 | 0.73 | — |  |  | 2.7 |
| 6 | sale porque | 4.04 | 5.3 | 1.26 | sale, porque | -660 | -140 | 0.3 |
| 8 | de los casos | 5.74 | 6.2 | 0.46 | de los casos | -160 | -160 | 1.7 |
| 10 | es una | 6.94 | 7.167 | 0.23 | es una | -60 | -173 | 1.2 |
| 11 | condena | 7.207 | 7.867 | 0.66 | condena. | -133 | 27 | 0.27 |
| 13 | lo que falla | 8.173 | 8.6 | 0.43 | lo que falla | -67 | -180 | 0.97 |
| 15 | oido el oido | 9.173 | 9.8 | 0.63 | oído? El oído | -67 | -220 | 1.0 |
| 17 | del riego de | 10.54 | 11.167 | 0.63 | del riego de | -120 | -253 | 1.37 |
| 18 | sangre y | 11.207 | 11.9 | 0.69 | sangre y | -213 | -80 | 0.67 |
| 20 | llega menos | 12.307 | 12.8 | 0.49 | llega menos | -153 | -200 | 1.1 |
| 22 | necesita sus | 13.207 | 14.167 | 0.96 | necesita, sus | -253 | -113 | 0.9 |
| 23 | celulas empiezan | 14.207 | 14.933 | 0.73 | células empiezan | -73 | -147 | 1.0 |
| 25 | aparece el | 15.607 | 16.4 | 0.79 | aparece el | -473 | -200 | 1.4 |
| 27 | esas celulas | 17.207 | 17.6 | 0.39 | esas células | -113 | -140 | 1.6 |
| 28 | quedan sin | 17.64 | 18.1 | 0.46 | quedan sin | -100 | -160 | 0.43 |
| 30 | mandan una | 18.807 | 19.167 | 0.36 | mandan una | -53 | -113 | 1.17 |
| 32 | que el | 20.007 | 20.2 | 0.19 | que el | -73 | -140 | 1.2 |
| 34 | escuchando como | 20.873 | 21.5 | 0.63 | escuchando como | -127 | -120 | 0.87 |
| 35 | un Zumbido | 21.54 | 22.1 | 0.56 | un zumbido | -80 | -200 | 0.67 |
| 37 | Pero yo probe | 23.373 | 24.2 | 0.83 | Pero yo probé | -267 | -20 | 1.83 |
| 39 | no paso nada | 24.94 | 25.9 | 0.96 | no pasó nada. | 40 | 380 | 1.57 |
| 40 | audifonos sube | 25.64 | 26.733 | 1.09 | audífono sube | -360 | -27 | 0.7 |
| 42 | afuera nunca | 27.34 | 28.033 | 0.69 | afuera, nunca | -120 | -167 | 1.7 |
| 44 | de adentro | 28.873 | 29.467 | 0.59 | de adentro, | -7 | 47 | 1.53 |
| 45 | por eso | 29.44 | 29.9 | 0.46 | por eso | -100 | 140 | 0.57 |
| 47 | lo mismo | 30.007 | 31.467 | 1.46 | lo mismo. | -473 | 487 | 0.57 |
| 49 | clave no esta | 32.04 | 32.6 | 0.56 | clave no está | -80 | -20 | 2.03 |
| 51 | el mundo sino | 33.14 | 33.9 | 0.76 | el mundo, sino | -60 | -20 | 1.1 |
| 52 | en devolverle | 33.94 | 34.5 | 0.56 | en devolverle | 20 | -180 | 0.8 |
| 54 | yreparacion | 35.607 | 36.2 | 0.59 | y reparación | 27 | -100 | 1.67 |
| 56 | dej6 de | 37.24 | 37.567 | 0.33 | dejó de | -80 | -233 | 1.63 |
| 57 | recibirlas | 37.607 | 38.367 | 0.76 | recibirlas. | -193 | 47 | 0.37 |
| 59 | Entralaps es | 38.407 | 39.4 | 0.99 | Entralaps es | -73 | 320 | 0.8 |
| 61 | SIENESTAR CLARIDAO ENERGIA | 38.607 | 40.967 | 2.36 | — |  |  | 0.2 |
| 62 | 60ml HUSTRIAARCENTINA | 38.607 | 39.433 | 0.83 | — |  |  | 0.0 |
| 64 | Ginkgo que | 40.273 | 40.967 | 0.69 | jingo que | -27 | 147 | 1.67 |
| 66 | MICROCIRCULACIONALOIDO | 41.007 | 62.0 | 20.99 | circulación, L | -133 | 19840 | 0.73 |
| 68 | NEDAA | 41.007 | 40.967 | -0.04 | — |  |  | 0.0 |
| 69 | abre la | 40.773 | 41.033 | 0.26 | abre la | -47 | -107 | -0.23 |
| 71 | etanina que | 42.04 | 43.0 | 0.96 | -teanina que | -120 | 260 | 1.27 |
| 73 | calma el | 42.673 | 43.0 | 0.33 | calma el | -67 | -80 | 0.63 |
| 74 | cortisol y | 43.04 | 43.767 | 0.73 | cortisol y | -40 | -13 | 0.37 |
| 76 | MDAA | 44.007 | 44.967 | 0.96 | — |  |  | 0.97 |
| 78 | que repara el | 44.54 | 45.267 | 0.73 | que repara el | -60 | -53 | 0.53 |
| 79 | nervio auditivo | 45.307 | 46.333 | 1.03 | nervio auditivo. | -13 | 173 | 0.77 |
| 81 | en gotas bajo | 46.54 | 47.367 | 0.83 | engotas bajo | -280 | -113 | 1.23 |
| 83 | los activos | 48.04 | 49.067 | 1.03 | los activos | -360 | -113 | 1.5 |
| 85 | al torrente | 50.107 | 50.833 | 0.73 | al torrente, | 7 | 33 | 2.07 |
| 86 | sin que el | 50.873 | 51.367 | 0.49 | sin que el | -147 | -73 | 0.77 |
| 88 | destruya como | 51.907 | 52.5 | 0.59 | destruya como | -93 | -60 | 1.03 |
| 90 | SR11IRA | 53.507 | 54.233 | 0.73 | — |  |  | 1.6 |
| 91 | MENTRA | 54.273 | 62.0 | 7.73 | — |  |  | 0.77 |
| 93 | verdad no es | 55.14 | 55.667 | 0.53 | verdad? No es | -40 | -73 | 0.87 |
| 95 | fisiologia tenes | 56.54 | 57.467 | 0.93 | fisiología, tenés | -60 | -53 | 1.4 |
| 96 | el link abajo | 57.44 | 58.333 | 0.89 | el link abajo | -80 | 173 | 0.9 |
| 98 | de garantia y | 59.04 | 59.733 | 0.69 | de garantía y | 0 | -47 | 1.6 |
| 100 | si no notas | 60.94 | 61.3 | 0.36 | si no notas | 280 | -100 | 1.9 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-719 y 858-1249
# transiciones detectadas con señal clara: 203
# n=203
# onset_ms (pico de cambio - inicio whisper de la palabra): media=5.7 mediana=0.0 min=-67 max=100
# height del pico (px), n=203: media=317.1 min=51 max=390 mediana=347
# width del pico (px), n=203: media=625.9 min=245 max=718 mediana=673
# duracion hasta asentar (ms desde el pico), n=133: media=133.6 min=67 max=333
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Doc,sepuedepararel pit | 56.0 | 43.2 | 54 | 5 | sobre_el_cuello | 0 | 437 | 334 | 450 | 885 |
| 1 | Doc el Pitido | 71.7 | 44.1 | 72 | 1 | bajo_el_cuello | 305 | 437 | 334 | 450 | 885 |
| 3 | frenar o me | 71.8 | 42.4 | 84 | 1 | bajo_el_cuello | 300 | 435 | 342 | 456 | 883 |
| 5 | anb o sa | 72.0 | 33.1 | 92 | 1 | bajo_el_cuello | 302 | 472 | 306 | 437 | 886 |
| 6 | sale porque | 72.0 | 43.9 | 94 | 1 | bajo_el_cuello | 234 | 456 | 309 | 453 | 818 |
| 8 | de los casos | 71.8 | 44.3 | 80 | 1 | bajo_el_cuello | 328 | 479 | 296 | 424 | 910 |
| 10 | es una | 71.9 | 25.0 | 70 | 1 | bajo_el_cuello | 256 | 459 | 308 | 446 | 830 |
| 11 | condena | 71.7 | 32.8 | 74 | 1 | bajo_el_cuello | 272 | 432 | 332 | 449 | 852 |
| 13 | lo que falla | 71.9 | 40.4 | 88 | 1 | bajo_el_cuello | 268 | 435 | 343 | 452 | 852 |
| 15 | oido el oido | 71.5 | 41.9 | 82 | 1 | bajo_el_cuello | 285 | 477 | 276 | 430 | 873 |
| 17 | del riego de | 71.8 | 42.6 | 88 | 1 | bajo_el_cuello | 243 | 489 | 274 | 467 | 829 |
| 18 | sangre y | 72.2 | 33.0 | 90 | 1 | bajo_el_cuello | 295 | 520 | 252 | 449 | 873 |
| 20 | llega menos | 72.0 | 46.1 | 98 | 1 | bajo_el_cuello | 323 | 522 | 257 | 464 | 909 |
| 22 | necesita sus | 71.7 | 46.6 | 78 | 1 | bajo_el_cuello | 319 | 510 | 265 | 450 | 901 |
| 23 | celulas empiezan | 71.8 | 63.7 | 88 | 1 | bajo_el_cuello | 318 | 456 | 334 | 444 | 904 |
| 25 | aparece el | 72.0 | 39.3 | 92 | 1 | bajo_el_cuello | 277 | 441 | 342 | 457 | 861 |
| 27 | esas celulas | 71.7 | 45.2 | 76 | 1 | bajo_el_cuello | 317 | 481 | 298 | 446 | 899 |
| 28 | quedan sin | 71.9 | 41.3 | 100 | 1 | bajo_el_cuello | 284 | 490 | 289 | 457 | 874 |
| 30 | mandan una | 71.8 | 48.5 | 84 | 1 | bajo_el_cuello | 281 | 484 | 287 | 447 | 865 |
| 32 | que el | 72.0 | 23.2 | 98 | 1 | bajo_el_cuello | 282 | 487 | 290 | 463 | 868 |
| 34 | escuchando como | 71.7 | 67.5 | 75 | 1 | bajo_el_cuello | 346 | 479 | 303 | 422 | 926 |
| 35 | un Zumbido | 71.6 | 43.7 | 72 | 1 | bajo_el_cuello | 266 | 437 | 346 | 444 | 848 |
| 37 | Pero yo probe | 71.9 | 50.9 | 106 | 1 | bajo_el_cuello | 265 | 443 | 331 | 454 | 857 |
| 39 | no paso nada | 71.9 | 50.2 | 92 | 1 | bajo_el_cuello | 267 | 445 | 328 | 453 | 853 |
| 40 | audifonos sube | 71.6 | 56.2 | 73 | 1 | bajo_el_cuello | 315 | 496 | 267 | 422 | 897 |
| 42 | afuera nunca | 71.7 | 49.3 | 74 | 1 | bajo_el_cuello | 339 | 490 | 298 | 421 | 920 |
| 44 | de adentro | 71.7 | 39.8 | 80 | 1 | bajo_el_cuello | 273 | 478 | 296 | 444 | 857 |
| 45 | por eso | 72.1 | 27.6 | 86 | 1 | bajo_el_cuello | 313 | 471 | 314 | 437 | 891 |
| 47 | lo mismo | 71.7 | 34.5 | 84 | 1 | bajo_el_cuello | 222 | 430 | 326 | 435 | 808 |
| 49 | clave no esta | 71.7 | 48.5 | 82 | 1 | bajo_el_cuello | 334 | 465 | 314 | 423 | 918 |
| 51 | el mundo sino | 71.6 | 50.7 | 72 | 1 | bajo_el_cuello | 279 | 461 | 308 | 439 | 861 |
| 52 | en devolverle | 71.6 | 48.9 | 72 | 1 | bajo_el_cuello | 270 | 472 | 295 | 427 | 852 |
| 54 | yreparacion | 72.0 | 47.2 | 92 | 1 | bajo_el_cuello | 287 | 469 | 305 | 414 | 871 |
| 56 | dej6 de | 71.8 | 27.6 | 96 | 1 | bajo_el_cuello | 234 | 423 | 350 | 444 | 824 |
| 57 | recibirlas | 71.5 | 35.0 | 78 | 1 | bajo_el_cuello | 268 | 443 | 333 | 455 | 854 |
| 59 | Entralaps es | 71.9 | 45.1 | 84 | 1 | sin_cara |  |  |  |  |  |
| 61 | SIENESTAR CLARIDAO ENE | 84.2 | 11.0 | 28 | 3 | sin_cara |  |  |  |  |  |
| 62 | 60ml HUSTRIAARCENTINA | 92.0 | 15.4 | 31 | 2 | sin_cara |  |  |  |  |  |
| 64 | Ginkgo que | 72.1 | 42.2 | 100 | 1 | sin_cara |  |  |  |  |  |
| 66 | MICROCIRCULACIONALOIDO | 8.0 | 36.3 | 38 | 1 | arriba_de_la_cabeza | 287 | 457 | 317 | 459 | 841 |
| 68 | NEDAA | 60.3 | 4.3 | 26 | 1 | bajo_el_cuello | 65 | 457 | 317 | 459 | 841 |
| 69 | abre la | 71.7 | 25.9 | 74 | 1 | bajo_el_cuello | 261 | 457 | 317 | 459 | 841 |
| 71 | etanina que | 71.9 | 44.6 | 86 | 1 | bajo_el_cuello | 263 | 456 | 319 | 451 | 845 |
| 73 | calma el | 71.7 | 31.9 | 74 | 1 | bajo_el_cuello | 268 | 459 | 323 | 450 | 848 |
| 74 | cortisol y | 71.8 | 34.3 | 104 | 1 | bajo_el_cuello | 266 | 425 | 356 | 413 | 860 |
| 76 | MDAA | 60.5 | 4.4 | 24 | 1 | bajo_el_cuello | 113 | 412 | 359 | 423 | 882 |
| 78 | que repara el | 72.0 | 48.7 | 92 | 1 | bajo_el_cuello | 248 | 412 | 357 | 448 | 832 |
| 79 | nervio auditivo | 71.6 | 55.5 | 78 | 1 | bajo_el_cuello | 212 | 415 | 359 | 468 | 796 |
| 81 | en gotas bajo | 71.9 | 50.0 | 92 | 1 | bajo_el_cuello | 275 | 445 | 336 | 451 | 861 |
| 83 | los activos | 71.7 | 39.8 | 75 | 1 | bajo_el_cuello | 332 | 472 | 309 | 426 | 913 |
| 85 | al torrente | 71.6 | 38.3 | 74 | 1 | bajo_el_cuello | 263 | 459 | 310 | 467 | 845 |
| 86 | sin que el | 71.9 | 35.4 | 96 | 1 | bajo_el_cuello | 261 | 482 | 290 | 461 | 849 |
| 88 | destruya como | 72.0 | 55.7 | 89 | 1 | bajo_el_cuello | 336 | 459 | 320 | 422 | 918 |
| 90 | SR11IRA | 80.8 | 8.7 | 48 | 1 | bajo_el_cuello | 462 | 441 | 333 | 461 | 854 |
| 91 | MENTRA | 60.1 | 10.0 | 40 | 1 | bajo_el_cuello | 64 | 444 | 335 | 457 | 850 |
| 93 | verdad no es | 71.7 | 46.7 | 72 | 1 | bajo_el_cuello | 278 | 446 | 326 | 453 | 858 |
| 95 | fisiologia tenes | 71.8 | 56.1 | 92 | 1 | bajo_el_cuello | 328 | 466 | 313 | 417 | 916 |
| 96 | el link abajo | 71.8 | 44.0 | 92 | 1 | bajo_el_cuello | 278 | 464 | 309 | 423 | 866 |
| 98 | de garantia y | 71.9 | 49.8 | 104 | 1 | bajo_el_cuello | 333 | 464 | 313 | 421 | 925 |
| 100 | si no notas | 71.7 | 39.6 | 82 | 1 | bajo_el_cuello | 248 | 417 | 352 | 449 | 832 |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «Doc,sepuedepararel pitidootengoque aceptarlonomas? Respondiendoa @Dr.SaludOnline» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('IBMPlexSansDevanagari-Light', 0.712), ('IBMPlexSansThai-Light', 0.062), ('IBMPlexSansHebrew-Light', 0.025)]`
- familia_tal_cual: `[('BeVietnamPro-Light', 0.504), ('InstrumentSans[wdth,wght]', 0.179), ('DMSans[opsz,wght]', 0.1)]`
- estilo_letra: `oscura`
- color_letra: `#2E2E2E`
- trazo_rel_alto_letra: `0.055`
- contorno_oscuro_px: `0`
- contorno_color: `#E8E8E8`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 0.3}`
- mayusculas: `False`

### #17 · «del riego de» · t=11.4
![17](recortes/ev17_11.40.png)

- familia_tinta: `[('Poppins-SemiBold', 0.668), ('SpaceMono-Bold', 0.222), ('BeVietnamPro-SemiBold', 0.037)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.603), ('RubikMoonrocks-Regular', 0.085), ('YujiHentaiganaAkari-Regular', 0.085)]`
- estilo_letra: `clara`
- color_letra: `#DFE4EE`
- trazo_rel_alto_letra: `0.159`
- contorno_oscuro_px: `8`
- contorno_color: `#2E2C2D`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#9189A2', 'desvio': 43.9}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#C8CAD7', 'contraste': 1.12, 'oscurece_anillo_1a6px': [-18.0, 0.7, 1.0, 0.7, 1.0, 0.0], 'sombra_corrida_px': [41.2, -20.4], 'alto_tinta_px': 69, 'ancho_tinta_px': 200}`

### #34 · «escuchando como» · t=21.4
![34](recortes/ev34_21.40.png)

- familia_tinta: `[('SpaceMono-Bold', 0.687), ('Poppins-SemiBold', 0.145), ('BeVietnamPro-Bold', 0.064)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.976), ('K2D-Regular', 0.004), ('K2D-Medium', 0.003)]`
- estilo_letra: `clara`
- color_letra: `#FCFCFE`
- trazo_rel_alto_letra: `0.092`
- contorno_oscuro_px: `8`
- contorno_color: `#0E0C12`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#9694B2', 'desvio': 48.4}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#B5948D', 'contraste': 1.27, 'oscurece_anillo_1a6px': [-10.0, 0.0, -0.3, 0.0, 0.0, 0.0], 'sombra_corrida_px': [124.4, 14.4], 'alto_tinta_px': 62, 'ancho_tinta_px': 396}`

### #49 · «clave no esta» · t=32.9
![49](recortes/ev49_32.90.png)

- familia_tinta: `[('Poppins-SemiBold', 0.599), ('MontserratAlternates-Bold', 0.154), ('Poppins-Bold', 0.109)]`
- familia_tal_cual: `[('K2D-Regular', 0.115), ('BM-HANNA', 0.098), ('MontserratSubrayada-Regular', 0.087)]`
- estilo_letra: `clara`
- color_letra: `#FDFEFE`
- trazo_rel_alto_letra: `0.095`
- contorno_oscuro_px: `8`
- contorno_color: `#0B0B11`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#948CA7', 'desvio': 45.5}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#9796A3', 'contraste': 1.91, 'oscurece_anillo_1a6px': [-13.5, -3.3, -1.7, -0.3, 0.0, 0.0], 'sombra_corrida_px': [-61.0, 29.8], 'alto_tinta_px': 67, 'ancho_tinta_px': 322}`

### #66 · «MICROCIRCULACIONALOIDO» · t=41.4
![66](recortes/ev66_41.40.png)

- familia_tinta: `[('ComingSoon-Regular', 0.342), ('Livvic-Light', 0.307), ('Atma-Light', 0.151)]`
- familia_tal_cual: `[('MeeraInimai-Regular', 0.368), ('CabinCondensed-Regular', 0.126), ('Englebert-Regular', 0.103)]`
- estilo_letra: `oscura`
- color_letra: `#3D3628`
- trazo_rel_alto_letra: `0.076`
- contorno_oscuro_px: `0`
- contorno_color: `#E3DCCE`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#E9E3D2', 'desvio': 4.9}`
- mayusculas: `True`

### #85 · «al torrente» · t=50.9
![85](recortes/ev85_50.90.png)

- familia_tinta: `[('BeVietnamPro-Bold', 0.543), ('Poppins-Bold', 0.253), ('Poppins-SemiBold', 0.114)]`
- familia_tal_cual: `[('RubikMoonrocks-Regular', 0.561), ('YujiHentaiganaAkari-Regular', 0.077), ('MontserratSubrayada-Bold', 0.07)]`
- estilo_letra: `clara`
- color_letra: `#FDFDFF`
- trazo_rel_alto_letra: `0.088`
- contorno_oscuro_px: `8`
- contorno_color: `#06070C`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#8D8BA5', 'desvio': 36.4}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#C3C2D0', 'contraste': 1.01, 'oscurece_anillo_1a6px': [1.3, 13.3, 10.0, 1.7, -2.0, -1.7], 'sombra_corrida_px': [-10.8, -1.3], 'alto_tinta_px': 56, 'ancho_tinta_px': 283}`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | Doc,sepuedepararel pitidoo |  | 2.67 | 3.6 | False | — |  |
| 1 | Doc el Pitido | 1.0 | 1.33 | 0.55 | True | — |  |
| 3 | frenar o me | 1.0 | 1.43 | 0.5 | True | — |  |
| 5 | anb o sa |  | 0.73 | 0.5 | True | — |  |
| 6 | sale porque | 1.0 | 1.26 | 0.5 | True | — |  |
| 8 | de los casos | 1.0 | 0.46 | 0.5 | False | — |  |
| 10 | es una | 1.0 | 0.23 | 0.5 | False | — |  |
| 11 | condena | 1.0 | 0.66 | 0.5 | True | — |  |
| 13 | lo que falla | 1.0 | 0.43 | 0.5 | False | — |  |
| 15 | oido el oido | 1.0 | 0.63 | 0.5 | True | — |  |
| 17 | del riego de | 1.0 | 0.63 | 0.5 | True | — |  |
| 18 | sangre y | 1.0 | 0.69 | 0.5 | True | — |  |
| 20 | llega menos | 1.0 | 0.49 | 0.5 | False | — |  |
| 22 | necesita sus | 1.0 | 0.96 | 0.55 | True | — |  |
| 23 | celulas empiezan | 1.0 | 0.73 | 0.75 | False | — |  |
| 25 | aparece el | 1.0 | 0.79 | 0.5 | True | — |  |
| 27 | esas celulas | 1.0 | 0.39 | 0.55 | False | — |  |
| 28 | quedan sin | 1.0 | 0.46 | 0.5 | False | — |  |
| 30 | mandan una | 1.0 | 0.36 | 0.5 | False | — |  |
| 32 | que el | 1.0 | 0.19 | 0.5 | False | el | #BC8259 |
| 34 | escuchando como | 1.0 | 0.63 | 0.7 | False | — |  |
| 35 | un Zumbido | 1.0 | 0.56 | 0.5 | True | — |  |
| 37 | Pero yo probe | 1.0 | 0.83 | 0.55 | True | — |  |
| 39 | no paso nada | 1.0 | 0.96 | 0.5 | True | — |  |
| 40 | audifonos sube | 0.96 | 1.09 | 0.65 | True | — |  |
| 42 | afuera nunca | 1.0 | 0.69 | 0.55 | True | — |  |
| 44 | de adentro | 1.0 | 0.59 | 0.5 | True | — |  |
| 45 | por eso | 1.0 | 0.46 | 0.5 | False | por | #B27D51 |
| 47 | lo mismo | 1.0 | 1.46 | 0.5 | True | — |  |
| 49 | clave no esta | 1.0 | 0.56 | 0.55 | True | — |  |
| 51 | el mundo sino | 1.0 | 0.76 | 0.55 | True | — |  |
| 52 | en devolverle | 1.0 | 0.56 | 0.6 | False | — |  |
| 54 | yreparacion | 0.96 | 0.59 | 0.55 | True | — |  |
| 56 | dej6 de | 0.86 | 0.33 | 0.5 | False | — |  |
| 57 | recibirlas | 1.0 | 0.76 | 0.5 | True | — |  |
| 59 | Entralaps es | 1.0 | 0.99 | 0.55 | True | — |  |
| 61 | SIENESTAR CLARIDAO ENERGIA |  | 2.36 | 1.2 | True | — |  |
| 62 | 60ml HUSTRIAARCENTINA |  | 0.83 | 0.9 | False | — |  |
| 64 | Ginkgo que | 0.84 | 0.69 | 0.5 | True | — |  |
| 66 | MICROCIRCULACIONALOIDO | 0.69 | 20.99 | 1.1 | True | — |  |
| 68 | NEDAA |  | -0.04 | 0.5 | False | — |  |
| 69 | abre la | 1.0 | 0.26 | 0.5 | False | — |  |
| 71 | etanina que | 0.91 | 0.96 | 0.5 | True | que | #B87D57 |
| 73 | calma el | 1.0 | 0.33 | 0.5 | False | el | #B37D58 |
| 74 | cortisol y | 1.0 | 0.73 | 0.5 | True | y | #BA7E5E |
| 76 | MDAA |  | 0.96 | 0.5 | True | — |  |
| 78 | que repara el | 1.0 | 0.73 | 0.55 | True | el | #B27A53 |
| 79 | nervio auditivo | 1.0 | 1.03 | 0.7 | True | auditivo | #B67C5A |
| 81 | en gotas bajo | 0.96 | 0.83 | 0.55 | True | bajo | #BE8660 |
| 83 | los activos | 1.0 | 1.03 | 0.5 | True | — |  |
| 85 | al torrente | 1.0 | 0.73 | 0.5 | True | — |  |
| 86 | sin que el | 1.0 | 0.49 | 0.5 | False | — |  |
| 88 | destruya como | 1.0 | 0.59 | 0.6 | False | como | #BB845D |
| 90 | SR11IRA |  | 0.73 | 0.5 | True | — |  |
| 91 | MENTRA |  | 7.73 | 0.5 | True | — |  |
| 93 | verdad no es | 1.0 | 0.53 | 0.5 | True | no, es | #BC805C |
| 95 | fisiologia tenes | 1.0 | 0.93 | 0.75 | True | — |  |
| 96 | el link abajo | 1.0 | 0.89 | 0.55 | True | — |  |
| 98 | de garantia y | 1.0 | 0.69 | 0.55 | True | — |  |
| 100 | si no notas | 1.0 | 0.36 | 0.5 | False | — |  |


## Límites

- se midió una muestra de 60 eventos de 102 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
