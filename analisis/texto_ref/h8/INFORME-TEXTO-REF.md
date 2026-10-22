# Texto de la referencia · h8.mp4

- duración 46.33 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (59 con curva de entrada medible)
- datos reusados del caché: OCR propio (49 s, CPU); transcripción h8.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 1, 'sube+escala': 4, 'fundido+sube+escala': 5, 'fundido+escala': 5, 'fundido+sube': 1, 'escala': 4, 'baja+pop': 2, 'fundido_corto': 7, 'fundido': 14, 'fundido+entra_der+escala': 1, 'corte': 4, 'fundido+sube+pop': 2, 'fundido+pop': 1, 'fundido+baja+escala': 2, 'fundido+baja+pop': 3, 'fundido+suma_palabras': 1, 'fundido+entra_izq+escala': 1, 'baja+escala': 2}
- **easings**: {'lineal': 7, 'in_out_cubic': 7, 'out_quad': 4, 'out_cubic': 9, 'in_cubic': 14, 'in_quad': 6, 'n/a (corte)': 3, 'back_out': 8, 'n/a (≤3 cuadros)': 1}
- **duración de entrada (cuadros)**: mediana 16 · rango 0-25
- **entrada − inicio de la palabra (ms)**: mediana 7 · rango -2700…1333
- **relación con la cabeza**: {'bajo_el_cuello': 45, 'sin_cara': 12, 'sobre_el_cuello': 1, 'SOBRE_LA_CARA': 1, 'al_costado_de_la_cara': 1}
- **y del centro del texto (%)**: mediana 69.2
- **familia (1.ª opción sobre la tinta)**: {'BeVietnamPro-ExtraBold': 1, 'SpaceMono-Bold': 1, 'BeVietnamPro-Bold': 2, 'AtkinsonHyperlegible-Bold': 1, 'RalewayDots-Regular': 1}
- **lectura insuficiente**: 18
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.693, 'h_letra': 0.0438}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Esto se puede | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | sale_abajo+escala | 5 |
| 1 | reducir a ver | 0.607 | sube+escala | 22 | lineal (0.517) | 0.98 | 0.237 | 63.0 | -2.0 | seco | sale_arriba+pop | 14 |
| 2 | sentate aca | 1.74 | fundido+sube+escala | 12 | in_out_cubic (0.611) | 0.51 | 0.307 | 27.9 | -2.0 |  | fundido+sale_abajo+pop | 24 |
| 3 | muestro en la | 2.54 | fundido+escala | 20 | out_quad (0.114) | 0.59 | 0.229 | 10.3 | 0.0 | seco | fundido+sale_arriba+pierde_palabras | 15 |
| 5 | pantalla se | 3.507 | fundido+sube | 25 | out_cubic (0.333) | 0.49 | 0.915 | 17.0 | 4.0 |  | fundido | 14 |
| 6 | ve muchisimo | 4.307 | escala | 10 | in_cubic (1.607) | 0.96 | 0.937 | -10.8 | 9.5 | seco | fundido+sale_izq+escala | 21 |
| 7 | mejor que si | 5.007 | baja+pop | 11 | in_out_cubic (0.144) | 0.9 | 1.096 | -19.0 | 0.0 | seco | sale_abajo+pop | 11 |
| 8 | yo te lo | 5.64 | fundido_corto | 22 | out_cubic (0.203) | 0.73 | 0.972 | 8.0 | 0.0 | seco | fundido+sale_abajo+escala | 14 |
| 10 | curva aca | 6.573 | fundido | 13 | in_quad (0.203) | 0.23 | 1.005 | -1.0 | 0.0 |  | sale_abajo+escala | 17 |
| 11 | esta lo que | 7.807 | fundido+sube+escala | 16 | lineal (0.132) | 0.52 | 0.437 | 52.0 | -36.9 | seco | fundido | 11 |
| 12 | vos escuchas | 8.173 | fundido+sube+escala | 17 | in_cubic (0.581) | 0.53 | 0.319 | 27.5 | 2.0 | seco | sale_arriba+escala | 10 |
| 13 | desde afuera | 8.74 | escala | 19 | in_cubic (0.143) | 0.99 | 0.156 | -3.7 | 2.0 | seco | fundido+sale_abajo+escala | 21 |
| 15 | linea de | 10.307 | fundido+entra_der+escala | 14 | out_cubic (0.419) | 0.6 | 0.771 | -8.0 | 51.7 | seco | fundido+sale_abajo+escala | 15 |
| 16 | abajo es lo | 10.773 | sube+escala | 9 | in_out_cubic (0.137) | 0.99 | 0.334 | 81.4 | 6.0 | seco | fundido+sale_abajo+escala | 24 |
| 17 | que tu oido | 11.54 | fundido+sube+escala | 21 | in_cubic (0.196) | 0.53 | 0.235 | 70.7 | 30.0 | seco | pop | 8 |
| 18 | esta generando | 12.04 | fundido+escala | 21 | out_quad (0.124) | 0.46 | 0.176 | 6.0 | 1.0 | seco | escala | 11 |
| 20 | adentro | 13.307 | fundido_corto | 17 | out_cubic (0.25) | 0.81 | 1.0 | 0.0 | 0.0 |  | fundido+sale_arriba+escala | 18 |
| 21 | porque a las | 13.873 | corte | 1 | n/a (corte) (None) | 0.4 | 1.0 | 0.0 | 2.0 | seco | fundido+sale_abajo+pop | 24 |
| 22 | lo genera | 14.44 | escala | 11 | in_cubic (0.348) | 0.91 | 0.809 | 6.8 | 0.0 |  | fundido+sale_abajo+pop | 23 |
| 23 | celulas de | 15.54 | fundido | 15 | lineal (0.26) | 0.39 | 0.972 | 6.9 | 0.0 | seco | fundido | 12 |
| 25 | llegando poca | 16.673 | fundido | 17 | back_out (0.131) | 0.54 | 1.024 | 5.0 | 0.0 | seco | fundido+sale_der+escala | 20 |
| 26 | sangre y | 17.507 | fundido_corto | 9 | back_out (0.202) | 0.98 | 0.972 | 5.6 | -4.0 | seco | sale_arriba+pop | 15 |
| 27 | cuando les | 18.24 | fundido+sube+pop | 17 | in_cubic (0.966) | 0.56 | 0.897 | 27.6 | 14.0 | seco | fundido+sale_izq+escala | 12 |
| 28 | falta riego | 18.64 | fundido+escala | 22 | in_cubic (4.811) | 0.47 | 0.946 | 1.7 | -3.0 |  | sale_arriba+pop | 17 |
| 30 | hacer ruidos | 19.84 | fundido | 14 | lineal (0.257) | 0.44 | 1.017 | -1.0 | 4.0 | seco | fundido+sale_izq+pop | 16 |
| 31 | solas | 20.307 | sube+escala | 16 | in_cubic (0.209) | 0.99 | 0.312 | 53.9 | 0.2 | seco | fundido+pop | 21 |
| 32 | ningun aparato | 21.273 | fundido+escala | 13 | in_out_cubic (0.147) | 0.23 | 0.995 | -1.0 | 2.0 | seco | sale_arriba+escala | 14 |
| 33 | que amplifica | 22.24 | fundido | 17 | lineal (0.274) | 0.6 | 1.0 | 0.0 | 0.0 | seco | fundido | 17 |
| 35 | el aparato | 23.64 | fundido+pop | 22 | back_out (1.981) | 0.44 | 0.9 | 13.8 | 0.2 |  | corte | 0 |
| 36 | trabaja sobre | 24.107 | fundido | 18 | lineal (0.262) | 0.55 | 1.034 | 4.0 | 2.0 | seco | corte | 0 |
| 37 | lo que entra | 24.707 | fundido+baja+escala | 18 | in_cubic (0.669) | 0.54 | 0.375 | -32.7 | -22.0 | seco | pop | 16 |
| 38 | y este ruido | 25.307 | corte | 1 | n/a (corte) (None) | 0.99 | 0.988 | 3.6 | 2.0 |  | corte | 2 |
| 40 | saliendo de | 26.907 | fundido_corto | 9 | back_out (0.205) | 0.99 | 1.031 | -6.6 | 0.0 | seco | fundido+sale_abajo+escala | 12 |
| 41 | adentro | 27.54 | fundido | 20 | in_quad (0.234) | 0.34 | 1.0 | 0.0 | 0.0 | seco | pop | 12 |
| 42 | Lo que si | 28.173 | fundido | 19 | out_cubic (0.219) | 0.37 | 1.0 | 0.0 | 0.0 | seco | sale_abajo+escala | 13 |
| 43 | se puede | 28.807 | fundido+sube+escala | 9 | out_quad (0.138) | 0.41 | 0.298 | 84.0 | -36.0 | seco | fundido | 9 |
| 45 | el riego el | 29.707 | sube+escala | 4 | in_cubic (0.095) | 1.0 | 0.287 | 89.0 | 0.0 | zoom | fundido | 2 |
| 46 | Ginkgo va | 30.707 | fundido | 15 | out_cubic (0.2) | 0.39 | 0.991 | 2.0 | 0.0 | seco | fundido | 13 |
| 47 | justo a esos | 31.207 | fundido+baja+pop | 15 | in_quad (0.594) | 0.43 | 0.282 | -79.1 | -2.0 | seco | corte | 0 |
| 48 | MENTRA | 31.54 | fundido | 18 | lineal (0.093) | 0.19 | 0.962 | -14.0 | -2.0 |  | fundido | 8 |
| 50 | LABS | 32.773 | fundido+suma_palabras | 15 | out_quad (0.235) | 0.63 | 1.006 | 1.0 | -4.0 | seco | fundido+pierde_palabras | 13 |
| 51 | BIENESTAR CLARIDAD ENERGIA | 32.773 | fundido_corto | 18 | out_cubic (0.215) | 0.69 | 1.01 | -13.0 | 1.8 | seco | fundido+sale_abajo+escala | 17 |
| 52 | lengua entra 60ml INDUSTRI | 32.573 | fundido | 22 | back_out (0.131) | 0.42 | 0.996 | 4.4 | -2.0 | desenfoque | fundido | 10 |
| 53 | SUPLEMENT | 33.573 | fundido | 24 | in_quad (0.15) | 0.16 | 1.007 | -1.0 | 0.0 |  | fundido+sale_abajo+escala | 18 |
| 55 | LARO | 35.173 | corte | 0 | n/a (corte) (None) | 1.08 | 1.0 | 0.0 | 0.0 | seco | fundido+escala | 20 |
| 56 | SUPLEMI | 35.173 | fundido_corto | 6 | out_cubic (0.143) | 0.73 | 0.931 | -8.0 | 0.0 | desenfoque | fundido | 18 |
| 57 | 60ml directo a la | 34.473 | fundido | 21 | in_quad (0.225) | 0.32 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba+pop | 22 |
| 58 | TRIAARGENTIN | 34.84 | fundido+baja+escala | 10 | in_cubic (0.167) | 0.15 | 0.466 | -66.0 | -6.0 |  | fundido+sale_abajo+pop | 23 |
| 60 | MENTRA | 35.473 | fundido+baja+pop | 24 | out_cubic (0.134) | 0.5 | 0.748 | -45.0 | 2.0 | seco | fundido+sale_der+pop | 24 |
| 61 | Entonces no | 35.573 | fundido | 15 | in_quad (0.22) | 0.26 | 0.987 | 2.0 | 0.0 |  | fundido | 22 |
| 62 | me tengo que | 36.073 | fundido+sube+pop | 16 | in_out_cubic (0.22) | 0.56 | 0.398 | 56.0 | 29.7 | zoom | fundido+sale_abajo+escala | 15 |
| 63 | te digan que | 36.54 | fundido+entra_izq+escala | 16 | in_out_cubic (0.201) | 0.62 | 0.175 | 9.0 | -30.0 | seco | corte | 2 |
| 65 | diagnostico es | 38.707 | escala | 2 | n/a (≤3 cuadros) (None) | 0.98 | 0.838 | 8.3 | 2.0 | seco | sale_abajo+escala | 19 |
| 66 | apenas una | 39.94 | corte | 2 | back_out (0.053) | 0.99 | 0.915 | 9.0 | 0.0 | seco | fundido+sale_izq+pop | 16 |
| 67 | manera de | 40.44 | fundido_corto | 9 | back_out (0.207) | 1.0 | 0.98 | -2.0 | 1.5 | seco | fundido+sale_arriba+escala | 20 |
| 68 | cerrar la | 41.007 | baja+pop | 6 | in_cubic (0.187) | 0.98 | 1.506 | -85.9 | 0.0 | seco | fundido+sale_abajo+escala | 23 |
| 70 | rapido | 42.04 | fundido+escala | 25 | back_out (0.113) | 0.55 | 0.188 | -2.0 | 0.0 |  | sale_arriba+pop | 10 |
| 71 | Fijate abajo | 42.607 | baja+escala | 22 | in_cubic (0.717) | 0.99 | 0.786 | -17.0 | 1.0 | seco | escala | 11 |
| 72 | ahi esta toda | 43.74 | fundido+baja+pop | 18 | in_out_cubic (0.217) | 0.46 | 1.008 | -27.0 | 4.9 |  | fundido+sale_der+pop | 15 |
| 73 | la informaci6n | 44.24 | baja+escala | 19 | in_cubic (0.871) | 1.0 | 0.441 | -35.3 | 0.0 |  | sale_arriba+pop | 11 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | Esto se puede | 0.0 | 0.567 | 0.57 | ¿Esto se puede | 0 | -53 |  |
| 1 | reducir a ver | 0.607 | 1.7 | 1.09 | reducir? A ver, | -13 | 140 | 0.61 |
| 2 | sentate aca | 1.74 | 2.5 | 0.76 | sentate acá | 20 | 380 | 1.13 |
| 3 | muestro en la | 2.54 | 3.5 | 0.96 | muestro en la | 20 | 500 | 0.8 |
| 5 | pantalla se | 3.507 | 4.267 | 0.76 | pantalla se | -313 | -33 | 0.97 |
| 6 | ve muchisimo | 4.307 | 4.967 | 0.66 | ve muchísimo | 7 | -33 | 0.8 |
| 7 | mejor que si | 5.007 | 5.6 | 0.59 | mejor que si | 7 | -20 | 0.7 |
| 8 | yo te lo | 5.64 | 6.5 | 0.86 | yo te lo | 20 | 440 | 0.63 |
| 10 | curva aca | 6.573 | 7.767 | 1.19 | curva. Acá | -427 | -53 | 0.93 |
| 11 | esta lo que | 7.807 | 8.133 | 0.33 | está lo que | -13 | -7 | 1.23 |
| 12 | vos escuchas | 8.173 | 8.7 | 0.53 | vos escuchás | 33 | 0 | 0.37 |
| 13 | desde afuera | 8.74 | 9.4 | 0.66 | desde afuera. | 40 | 0 | 0.57 |
| 15 | linea de | 10.307 | 10.733 | 0.43 | línea de | 7 | -7 | 1.57 |
| 16 | abajo es lo | 10.773 | 12.0 | 1.23 | abajo es lo | 33 | 480 | 0.47 |
| 17 | que tu oido | 11.54 | 12.0 | 0.46 | que tu oído | 20 | -20 | 0.77 |
| 18 | esta generando | 12.04 | 12.7 | 0.66 | está generando | 20 | 0 | 0.5 |
| 20 | adentro | 13.307 | 13.867 | 0.56 | adentro. | 47 | 27 | 1.27 |
| 21 | porque a las | 13.873 | 16.0 | 2.13 | Porque a las | -1107 | 480 | 0.57 |
| 22 | lo genera | 14.44 | 14.967 | 0.53 | lo genera? | 20 | -13 | 0.57 |
| 23 | celulas de | 15.54 | 16.4 | 0.86 | células de | 20 | 380 | 1.1 |
| 25 | llegando poca | 16.673 | 17.467 | 0.79 | llegando poca | -147 | -13 | 1.13 |
| 26 | sangre y | 17.507 | 18.2 | 0.69 | sangre y | 27 | 0 | 0.83 |
| 27 | cuando les | 18.24 | 18.6 | 0.36 | cuando les | 40 | 0 | 0.73 |
| 28 | falta riego | 18.64 | 19.267 | 0.63 | falta riego | 40 | -13 | 0.4 |
| 30 | hacer ruidos | 19.84 | 20.267 | 0.43 | hacer ruidos | 20 | -33 | 1.2 |
| 31 | solas | 20.307 | 20.967 | 0.66 | solas. | 7 | 7 | 0.47 |
| 32 | ningun aparato | 21.273 | 22.2 | 0.93 | ningún aparato | -207 | 0 | 0.97 |
| 33 | que amplifica | 22.24 | 22.767 | 0.53 | que amplifica | 40 | -33 | 0.97 |
| 35 | el aparato | 23.64 | 24.067 | 0.43 | El aparato | 80 | -33 | 1.4 |
| 36 | trabaja sobre | 24.107 | 24.667 | 0.56 | trabaja sobre | 7 | -13 | 0.47 |
| 37 | lo que entra | 24.707 | 25.267 | 0.56 | lo que entra | 27 | -33 | 0.6 |
| 38 | y este ruido | 25.307 | 26.0 | 0.69 | y este ruido | 7 | -40 | 0.6 |
| 40 | saliendo de | 26.907 | 27.9 | 0.99 | saliendo de | -13 | 380 | 1.6 |
| 41 | adentro | 27.54 | 28.167 | 0.63 | adentro. | 20 | 127 | 0.63 |
| 42 | Lo que si | 28.173 | 28.767 | 0.59 | Lo que sí | 133 | -33 | 0.63 |
| 43 | se puede | 28.807 | 29.067 | 0.26 | se puede | 7 | -33 | 0.63 |
| 45 | el riego el | 29.707 | 30.733 | 1.03 | el riego. El | 7 | 13 | 0.9 |
| 46 | Ginkgo va | 30.707 | 31.167 | 0.46 | gingo va | -13 | -33 | 1.0 |
| 47 | justo a esos | 31.207 | 31.667 | 0.46 | justo a esos | 7 | -33 | 0.5 |
| 48 | MENTRA | 31.54 | 34.6 | 3.06 | entra | -2700 | 140 | 0.33 |
| 50 | LABS | 32.773 | 34.833 | 2.06 | la | -1067 | 873 | 1.23 |
| 51 | BIENESTAR CLARIDAD ENERGIA | 32.773 | 33.8 | 1.03 | — |  |  | 0.0 |
| 52 | lengua entra 60ml INDUSTRI | 32.573 | 34.767 | 2.19 | — |  |  | -0.2 |
| 53 | SUPLEMENT | 33.573 | 34.9 | 1.33 | — |  |  | 1.0 |
| 55 | LARO | 35.173 | 35.4 | 0.23 | la | 1333 | 1440 | 1.6 |
| 56 | SUPLEMI | 35.173 | 35.333 | 0.16 | — |  |  | 0.0 |
| 57 | 60ml directo a la | 34.473 | 35.467 | 0.99 | directo a la | 13 | 387 | -0.7 |
| 58 | TRIAARGENTIN | 34.84 | 35.5 | 0.66 | — |  |  | 0.37 |
| 60 | MENTRA | 35.473 | 46.0 | 10.53 | entra | 1233 | 11540 | 0.63 |
| 61 | Entonces no | 35.573 | 36.5 | 0.93 | ¿Entonces no | -27 | 440 | 0.1 |
| 62 | me tengo que | 36.073 | 37.0 | 0.93 | me tengo que | 13 | 460 | 0.5 |
| 63 | te digan que | 36.54 | 38.2 | 1.66 | te digan que | -480 | 600 | 0.47 |
| 65 | diagnostico es | 38.707 | 39.9 | 1.19 | diagnóstico. Es | -13 | -20 | 2.17 |
| 66 | apenas una | 39.94 | 40.4 | 0.46 | apenas una | 20 | -40 | 1.23 |
| 67 | manera de | 40.44 | 40.967 | 0.53 | manera de | 0 | -13 | 0.5 |
| 68 | cerrar la | 41.007 | 41.467 | 0.46 | cerrar la | 27 | -13 | 0.57 |
| 70 | rapido | 42.04 | 42.567 | 0.53 | rápido. | 0 | 107 | 1.03 |
| 71 | Fijate abajo | 42.607 | 43.7 | 1.09 | Fíjate abajo, | -213 | 180 | 0.57 |
| 72 | ahi esta toda | 43.74 | 44.2 | 0.46 | ahí está toda | 0 | 0 | 1.13 |
| 73 | la informaci6n | 44.24 | 45.2 | 0.96 | la información. | 40 | 300 | 0.5 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 3-714 y 841-928
# transiciones detectadas con señal clara: 136
# n=136
# onset_ms (pico de cambio - inicio whisper de la palabra): media=9.1 mediana=0.0 min=-67 max=100
# height del pico (px), n=136: media=84.3 min=52 max=86 mediana=86.0
# width del pico (px), n=136: media=530.2 min=183 max=710 mediana=538.0
# duracion hasta asentar (ms desde el pico), n=100: media=112.0 min=67 max=333
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Esto se puede | 69.5 | 53.6 | 92 | 1 | bajo_el_cuello | 347 | 522 | 208 | 266 | 979 |
| 1 | reducir a ver | 69.1 | 46.3 | 72 | 1 | bajo_el_cuello | 349 | 487 | 292 | 297 | 979 |
| 2 | sentate aca | 69.0 | 43.9 | 78 | 1 | bajo_el_cuello | 332 | 558 | 178 | 269 | 966 |
| 3 | muestro en la | 69.1 | 49.4 | 66 | 1 | bajo_el_cuello | 340 | 536 | 213 | 290 | 966 |
| 5 | pantalla se | 69.2 | 41.3 | 94 | 1 | bajo_el_cuello | 386 | 539 | 209 | 271 | 1024 |
| 6 | ve muchisimo | 69.1 | 52.2 | 76 | 1 | bajo_el_cuello | 319 | 513 | 234 | 288 | 951 |
| 7 | mejor que si | 69.3 | 45.2 | 98 | 1 | bajo_el_cuello | 332 | 516 | 214 | 308 | 970 |
| 8 | yo te lo | 69.3 | 27.8 | 102 | 1 | bajo_el_cuello | 332 | 505 | 223 | 253 | 972 |
| 10 | curva aca | 69.2 | 37.1 | 93 | 1 | bajo_el_cuello | 315 | 520 | 233 | 318 | 952 |
| 11 | esta lo que | 69.4 | 40.2 | 96 | 1 | bajo_el_cuello | 325 | 546 | 195 | 304 | 961 |
| 12 | vos escuchas | 69.1 | 50.4 | 76 | 1 | bajo_el_cuello | 307 | 535 | 202 | 309 | 939 |
| 13 | desde afuera | 69.1 | 47.8 | 72 | 1 | bajo_el_cuello | 349 | 548 | 204 | 303 | 979 |
| 15 | linea de | 69.0 | 29.3 | 78 | 1 | bajo_el_cuello | 338 | 545 | 205 | 314 | 972 |
| 16 | abajo es lo | 69.2 | 38.9 | 86 | 1 | bajo_el_cuello | 337 | 543 | 205 | 315 | 971 |
| 17 | que tu oido | 69.3 | 40.9 | 100 | 1 | bajo_el_cuello | 271 | 526 | 206 | 312 | 911 |
| 18 | esta generando | 69.3 | 58.0 | 82 | 1 | bajo_el_cuello | 282 | 521 | 218 | 350 | 912 |
| 20 | adentro | 69.1 | 29.2 | 74 | 1 | sin_cara |  |  |  |  |  |
| 21 | porque a las | 69.4 | 44.8 | 92 | 1 | sin_cara |  |  |  |  |  |
| 22 | lo genera | 69.4 | 35.5 | 98 | 1 | sin_cara |  |  |  |  |  |
| 23 | celulas de | 68.9 | 37.6 | 78 | 1 | sin_cara |  |  |  |  |  |
| 25 | llegando poca | 69.4 | 52.4 | 98 | 1 | bajo_el_cuello | 314 | 544 | 196 | 306 | 950 |
| 26 | sangre y | 69.7 | 32.8 | 92 | 1 | bajo_el_cuello | 331 | 543 | 190 | 251 | 959 |
| 27 | cuando les | 69.1 | 39.6 | 72 | 1 | bajo_el_cuello | 341 | 509 | 230 | 309 | 971 |
| 28 | falta riego | 69.2 | 38.7 | 106 | 1 | bajo_el_cuello | 343 | 507 | 211 | 256 | 987 |
| 30 | hacer ruidos | 69.1 | 46.1 | 72 | 1 | bajo_el_cuello | 296 | 495 | 236 | 308 | 926 |
| 31 | solas | 69.1 | 20.4 | 78 | 1 | bajo_el_cuello | 326 | 482 | 241 | 281 | 958 |
| 32 | ningun aparato | 69.4 | 57.2 | 97 | 1 | bajo_el_cuello | 336 | 533 | 182 | 235 | 972 |
| 33 | que amplifica | 69.4 | 50.8 | 96 | 1 | bajo_el_cuello | 333 | 531 | 192 | 254 | 969 |
| 35 | el aparato | 69.3 | 37.8 | 84 | 1 | bajo_el_cuello | 359 | 537 | 188 | 247 | 991 |
| 36 | trabaja sobre | 69.2 | 49.2 | 90 | 1 | bajo_el_cuello | 328 | 539 | 188 | 257 | 964 |
| 37 | lo que entra | 69.3 | 43.9 | 86 | 1 | bajo_el_cuello | 355 | 534 | 184 | 228 | 987 |
| 38 | y este ruido | 69.1 | 42.6 | 90 | 1 | bajo_el_cuello | 334 | 539 | 189 | 240 | 972 |
| 40 | saliendo de | 69.0 | 42.3 | 78 | 1 | bajo_el_cuello | 300 | 518 | 210 | 290 | 934 |
| 41 | adentro | 69.2 | 29.1 | 70 | 1 | sin_cara |  |  |  |  |  |
| 42 | Lo que si | 69.3 | 32.2 | 94 | 1 | sin_cara |  |  |  |  |  |
| 43 | se puede | 69.4 | 34.1 | 90 | 1 | sin_cara |  |  |  |  |  |
| 45 | el riego el | 69.3 | 35.2 | 92 | 1 | sin_cara |  |  |  |  |  |
| 46 | Ginkgo va | 69.4 | 37.0 | 102 | 1 | bajo_el_cuello | 373 | 525 | 202 | 240 | 1011 |
| 47 | justo a esos | 69.4 | 43.7 | 84 | 1 | bajo_el_cuello | 357 | 543 | 186 | 259 | 987 |
| 48 | MENTRA | 44.9 | 43.2 | 103 | 1 | sobre_el_cuello | 0 | 545 | 187 | 275 | 967 |
| 50 | LABS | 49.4 | 24.4 | 66 | 1 | sin_cara |  |  |  |  |  |
| 51 | BIENESTAR CLARIDAD ENE | 60.7 | 22.4 | 55 | 3 | sin_cara |  |  |  |  |  |
| 52 | lengua entra 60ml INDU | 73.6 | 52.6 | 85 | 3 | sin_cara |  |  |  |  |  |
| 53 | SUPLEMENT | 53.4 | 16.4 | 50 | 1 | sin_cara |  |  |  |  |  |
| 55 | LARO | 36.7 | 23.0 | 54 | 1 | SOBRE_LA_CARA | -54 | 518 | 217 | 285 | 954 |
| 56 | SUPLEMI | 40.8 | 12.4 | 46 | 1 | al_costado_de_la_cara | 152 | 518 | 217 | 285 | 954 |
| 57 | 60ml directo a la | 66.8 | 40.2 | 80 | 2 | bajo_el_cuello | 236 | 518 | 217 | 285 | 954 |
| 58 | TRIAARGENTIN | 66.9 | 21.5 | 30 | 1 | bajo_el_cuello | 305 | 518 | 217 | 285 | 954 |
| 60 | MENTRA | 55.8 | 8.9 | 38 | 1 | bajo_el_cuello | 96 | 527 | 215 | 262 | 964 |
| 61 | Entonces no | 69.3 | 44.4 | 78 | 1 | bajo_el_cuello | 336 | 527 | 215 | 262 | 964 |
| 62 | me tengo que | 69.6 | 50.4 | 84 | 1 | bajo_el_cuello | 367 | 508 | 226 | 243 | 993 |
| 63 | te digan que | 69.5 | 46.5 | 92 | 1 | bajo_el_cuello | 364 | 535 | 199 | 242 | 996 |
| 65 | diagnostico es | 69.2 | 53.5 | 89 | 1 | bajo_el_cuello | 297 | 504 | 220 | 315 | 933 |
| 66 | apenas una | 69.5 | 43.7 | 80 | 1 | bajo_el_cuello | 357 | 494 | 242 | 252 | 982 |
| 67 | manera de | 69.1 | 40.2 | 74 | 1 | bajo_el_cuello | 403 | 493 | 254 | 259 | 1033 |
| 68 | cerrar la | 69.1 | 31.7 | 74 | 1 | bajo_el_cuello | 373 | 495 | 245 | 259 | 1003 |
| 70 | rapido | 69.3 | 25.2 | 96 | 1 | bajo_el_cuello | 358 | 533 | 199 | 237 | 996 |
| 71 | Fijate abajo | 69.3 | 43.2 | 91 | 1 | bajo_el_cuello | 359 | 542 | 185 | 238 | 993 |
| 72 | ahi esta toda | 69.0 | 47.6 | 78 | 1 | bajo_el_cuello | 343 | 507 | 211 | 246 | 977 |
| 73 | la informaci6n | 69.1 | 53.4 | 76 | 1 | bajo_el_cuello | 361 | 532 | 203 | 253 | 993 |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «Esto se puede» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('BeVietnamPro-ExtraBold', 0.884), ('BeVietnamPro-Bold', 0.097), ('Poppins-Bold', 0.016)]`
- familia_tal_cual: `[('MontserratSubrayada-Regular', 0.47), ('MontserratSubrayada-Bold', 0.36), ('ZillaSlabHighlight-Bold', 0.061)]`
- estilo_letra: `clara`
- color_letra: `#FEFDFD`
- trazo_rel_alto_letra: `0.072`
- contorno_oscuro_px: `8`
- contorno_color: `#070606`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#52524D', 'desvio': 48.7}`
- mayusculas: `False`

### #11 · «esta lo que» · t=8.4
![11](recortes/ev11_8.40.png)

- familia_tinta: `[('SpaceMono-Bold', 0.495), ('BeVietnamPro-Bold', 0.305), ('ZenKakuGothicAntique-Black', 0.051)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.816), ('ZillaSlabHighlight-Regular', 0.145), ('MontserratSubrayada-Bold', 0.021)]`
- estilo_letra: `clara`
- color_letra: `#FFFFFD`
- trazo_rel_alto_letra: `0.067`
- contorno_oscuro_px: `8`
- contorno_color: `#060505`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#434240', 'desvio': 40.5}`
- mayusculas: `False`

### #23 · «celulas de» · t=16.4
![23](recortes/ev23_16.40.png)

- familia_tinta: `[('BeVietnamPro-Bold', 0.341), ('Arvo-Bold', 0.265), ('SpaceMono-Bold', 0.114)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 1.0), ('MontserratSubrayada-Bold', 0.0), ('ZillaSlabHighlight-Regular', 0.0)]`
- estilo_letra: `clara`
- color_letra: `#FDFCFC`
- trazo_rel_alto_letra: `0.086`
- contorno_oscuro_px: `8`
- contorno_color: `#090404`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#000000', 'desvio': 1.3}`
- mayusculas: `False`
- medida_casa: `no hay cuadro limpio cerca`

### #36 · «trabaja sobre» · t=24.9
![36](recortes/ev36_24.90.png)

- familia_tinta: `[('AtkinsonHyperlegible-Bold', 0.433), ('BeVietnamPro-Bold', 0.244), ('Almarai-ExtraBold', 0.155)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.958), ('ZillaSlabHighlight-Regular', 0.04), ('MontserratSubrayada-Bold', 0.001)]`
- estilo_letra: `clara`
- color_letra: `#FFFFFF`
- trazo_rel_alto_letra: `0.074`
- contorno_oscuro_px: `8`
- contorno_color: `#070605`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#5E5D59', 'desvio': 36.5}`
- mayusculas: `False`

### #48 · «MENTRA» · t=32.4
![48](recortes/ev48_32.40.png)

- familia_tinta: `[('RalewayDots-Regular', 0.403), ('Codystar-Light', 0.137), ('Kalnia[wdth,wght]', 0.091)]`
- familia_tal_cual: `[('Redacted-Regular', 0.981), ('ZillaSlabHighlight-Regular', 0.009), ('ZillaSlabHighlight-Bold', 0.005)]`
- estilo_letra: `clara`
- color_letra: `#DFDBC8`
- trazo_rel_alto_letra: `0.059`
- contorno_oscuro_px: `7`
- contorno_color: `#B3B3A1`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#AF8062', 'desvio': 77.5}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#B7A899', 'contraste': None, 'oscurece_anillo_1a6px': [-8.3, 7.7, 0.7, 0.3, 0.0, 0.0], 'sombra_corrida_px': [11.0, 7.1], 'alto_tinta_px': 80, 'ancho_tinta_px': 142}`

### #62 · «me tengo que» · t=36.9
![62](recortes/ev62_36.90.png)

- familia_tinta: `[('BeVietnamPro-Bold', 0.81), ('Poppins-Bold', 0.079), ('Poppins-SemiBold', 0.043)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.541), ('K2D-Medium', 0.139), ('ZillaSlabHighlight-Regular', 0.064)]`
- estilo_letra: `clara`
- color_letra: `#FEFDFD`
- trazo_rel_alto_letra: `0.079`
- contorno_oscuro_px: `8`
- contorno_color: `#0A0808`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#5D5C5B', 'desvio': 38.9}`
- mayusculas: `False`
- medida_casa: `no hay cuadro limpio cerca`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | Esto se puede | 1.0 | 0.57 | 0.55 | True | — |  |
| 1 | reducir a ver | 1.0 | 1.09 | 0.55 | True | — |  |
| 2 | sentate aca | 1.0 | 0.76 | 0.5 | True | — |  |
| 3 | muestro en la | 1.0 | 0.96 | 0.55 | True | — |  |
| 5 | pantalla se | 1.0 | 0.76 | 0.5 | True | — |  |
| 6 | ve muchisimo | 1.0 | 0.66 | 0.55 | True | — |  |
| 7 | mejor que si | 1.0 | 0.59 | 0.5 | True | — |  |
| 8 | yo te lo | 1.0 | 0.86 | 0.5 | True | — |  |
| 10 | curva aca | 1.0 | 1.19 | 0.5 | True | — |  |
| 11 | esta lo que | 1.0 | 0.33 | 0.5 | False | — |  |
| 12 | vos escuchas | 1.0 | 0.53 | 0.55 | False | — |  |
| 13 | desde afuera | 1.0 | 0.66 | 0.55 | True | — |  |
| 15 | linea de | 1.0 | 0.43 | 0.5 | False | — |  |
| 16 | abajo es lo | 1.0 | 1.23 | 0.5 | True | — |  |
| 17 | que tu oido | 1.0 | 0.46 | 0.5 | False | — |  |
| 18 | esta generando | 1.0 | 0.66 | 0.65 | True | — |  |
| 20 | adentro | 1.0 | 0.56 | 0.5 | True | — |  |
| 21 | porque a las | 1.0 | 2.13 | 0.5 | True | — |  |
| 22 | lo genera | 1.0 | 0.53 | 0.5 | True | — |  |
| 23 | celulas de | 1.0 | 0.86 | 0.5 | True | — |  |
| 25 | llegando poca | 1.0 | 0.79 | 0.6 | True | — |  |
| 26 | sangre y | 1.0 | 0.69 | 0.5 | True | — |  |
| 27 | cuando les | 1.0 | 0.36 | 0.5 | False | — |  |
| 28 | falta riego | 1.0 | 0.63 | 0.5 | True | — |  |
| 30 | hacer ruidos | 1.0 | 0.43 | 0.55 | False | — |  |
| 31 | solas | 1.0 | 0.66 | 0.5 | True | — |  |
| 32 | ningun aparato | 1.0 | 0.93 | 0.65 | True | — |  |
| 33 | que amplifica | 1.0 | 0.53 | 0.6 | False | que | #C78259 |
| 35 | el aparato | 1.0 | 0.43 | 0.5 | False | — |  |
| 36 | trabaja sobre | 1.0 | 0.56 | 0.6 | False | — |  |
| 37 | lo que entra | 1.0 | 0.56 | 0.5 | True | — |  |
| 38 | y este ruido | 1.0 | 0.69 | 0.5 | True | — |  |
| 40 | saliendo de | 1.0 | 0.99 | 0.5 | True | — |  |
| 41 | adentro | 1.0 | 0.63 | 0.5 | True | — |  |
| 42 | Lo que si | 1.0 | 0.59 | 0.5 | True | — |  |
| 43 | se puede | 1.0 | 0.26 | 0.5 | False | — |  |
| 45 | el riego el | 1.0 | 1.03 | 0.5 | True | — |  |
| 46 | Ginkgo va | 0.94 | 0.46 | 0.5 | False | — |  |
| 47 | justo a esos | 1.0 | 0.46 | 0.5 | False | — |  |
| 48 | MENTRA | 0.91 | 3.06 | 0.5 | True | — |  |
| 50 | LABS | 0.67 | 2.06 | 0.5 | True | — |  |
| 51 | BIENESTAR CLARIDAD ENERGIA |  | 1.03 | 1.2 | False | — |  |
| 52 | lengua entra 60ml INDUSTRI |  | 2.19 | 1.55 | True | 60ml, INDUSTRIA, ARGENTINA | #C8823F |
| 53 | SUPLEMENT |  | 1.33 | 0.5 | True | — |  |
| 55 | LARO | 0.67 | 0.23 | 0.5 | False | — |  |
| 56 | SUPLEMI |  | 0.16 | 0.5 | False | — |  |
| 57 | 60ml directo a la | 0.83 | 0.99 | 0.6 | True | — |  |
| 58 | TRIAARGENTIN |  | 0.66 | 0.6 | True | — |  |
| 60 | MENTRA | 0.91 | 10.53 | 0.5 | True | — |  |
| 61 | Entonces no | 1.0 | 0.93 | 0.5 | True | — |  |
| 62 | me tengo que | 1.0 | 0.93 | 0.5 | True | — |  |
| 63 | te digan que | 1.0 | 1.66 | 0.5 | True | — |  |
| 65 | diagnostico es | 1.0 | 1.19 | 0.65 | True | — |  |
| 66 | apenas una | 1.0 | 0.46 | 0.5 | False | — |  |
| 67 | manera de | 1.0 | 0.53 | 0.5 | True | — |  |
| 68 | cerrar la | 1.0 | 0.46 | 0.5 | False | — |  |
| 70 | rapido | 1.0 | 0.53 | 0.5 | True | — |  |
| 71 | Fijate abajo | 1.0 | 1.09 | 0.55 | True | — |  |
| 72 | ahi esta toda | 1.0 | 0.46 | 0.55 | False | — |  |
| 73 | la informaci6n | 0.93 | 0.96 | 0.6 | True | — |  |


## Límites

- se midió una muestra de 60 eventos de 75 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
