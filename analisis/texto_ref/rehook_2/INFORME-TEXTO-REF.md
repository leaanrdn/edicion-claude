# Texto de la referencia · rehook 2.mp4

- duración 54.53 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (56 con curva de entrada medible)
- datos reusados del caché: OCR propio (91 s, CPU); transcripción rehook 2.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 4, 'fundido+escala': 2, 'pop': 5, 'fundido+suma_palabras': 4, 'sube+pop': 2, 'fundido_corto': 7, 'sube+escala': 1, 'corte': 3, 'fundido+baja+escala': 1, 'entra_der+suma_palabras': 3, 'fundido+pop': 5, 'fundido': 4, 'escala': 1, 'fundido+entra_der+escala': 1, 'fundido+entra_der+suma_palabras': 2, 'fundido+sube+pop': 3, 'fundido+entra_izq+suma_palabras': 1, 'fundido+baja+pop': 1, 'entra_izq+escala': 1, 'entra_izq+suma_palabras': 1, 'fundido+entra_izq': 2, 'fundido+entra_izq+pop': 3, 'entra_izq+pop': 1, 'baja+escala': 1, 'baja+pop': 1}
- **easings**: {'out_quad': 3, 'back_out': 18, 'lineal': 10, 'in_out_cubic': 3, 'n/a (corte)': 3, 'in_quad': 3, 'out_cubic': 3, 'in_cubic': 13}
- **duración de entrada (cuadros)**: mediana 16 · rango 0-26
- **entrada − inicio de la palabra (ms)**: mediana -213 · rango -1253…1033
- **relación con la cabeza**: {'bajo_el_cuello': 41, 'sobre_el_cuello': 10, 'sin_cara': 7, 'SOBRE_LA_CARA': 2}
- **y del centro del texto (%)**: mediana 61.0
- **familia (1.ª opción sobre la tinta)**: {'MontserratSubrayada-Bold': 1, 'AlegreyaSansSC-Bold': 2, 'YsabeauSC[wght]': 1, 'Yesteryear-Regular': 1, 'KarlaTamilInclined-Bold': 1}
- **lectura insuficiente**: 13
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': True, 'karaoke': None, 'y_centro': 0.61, 'h_letra': 0.0375}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | HOWIFINALLYSTOPPEDTHE RING | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | sale_arriba+escala | 10 |
| 1 | LISTENTOWHAT | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+sale_der+pop | 20 |
| 2 | SHESAIDABOUT | 0.74 | fundido+escala | 15 | out_quad (0.287) | 0.18 | 0.699 | -3.5 | -2.0 |  | corte | 0 |
| 3 | TINNITUS.LADY, | 1.54 | pop | 20 | back_out (0.251) | 0.99 | 1.0 | 0.0 | 0.0 | seco | fundido_corto | 10 |
| 4 | FROMA62-YR-OLDWHOTRIEDEVER | 2.0 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 5 | IFICAN | 3.073 | fundido+suma_palabras | 23 | lineal (0.172) | 0.44 | 0.991 | -1.0 | -6.1 | seco | sale_abajo+escala | 5 |
| 6 | EVERFINDYOU | 3.573 | sube+pop | 24 | in_out_cubic (0.23) | 0.95 | 0.42 | 47.0 | 0.0 | seco | sale_arriba+pop | 17 |
| 8 | YOUTHEBIGGEST | 4.973 | fundido_corto | 10 | back_out (0.2) | 0.88 | 0.99 | 1.0 | 0.0 | seco | sale_abajo+pop | 15 |
| 9 | FROMA62-YR-OLDWHOTRIEDEVER | 5.007 | sube+escala | 25 | lineal (0.819) | 1.0 | 0.725 | 26.0 | 2.0 |  | corte | 0 |
| 10 | HOWIFINALLYSTOPPEDTHE RING | 6.173 | corte | 0 | n/a (corte) (None) | 1.0 | 0.992 | -1.0 | 0.0 | seco | fundido | 9 |
| 11 | FROMA62-YR-OLDWHOTRIEDEVER | 6.173 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_der+pop | 9 |
| 12 | FOR3YEARS | 7.673 | pop | 17 | back_out (0.216) | 0.86 | 1.0 | 0.0 | 0.0 | seco | sale_izq+pierde_palabras | 8 |
| 13 | THEREWASA | 8.507 | fundido+escala | 10 | lineal (0.268) | 0.56 | 1.01 | 1.0 | 3.5 |  | fundido | 18 |
| 14 | RINGINGINMY | 8.507 | fundido+baja+escala | 22 | in_quad (0.221) | 0.47 | 0.374 | -58.5 | 11.8 |  | fundido+sale_abajo+pop | 18 |
| 16 | COULDTURNOFF | 10.273 | entra_der+suma_palabras | 11 | in_out_cubic (0.198) | 0.94 | 1.0 | 0.0 | 157.8 | seco | fundido | 4 |
| 17 | MYENTCOULDN'T | 11.373 | fundido+pop | 13 | out_cubic (0.129) | 0.49 | 0.982 | -0.6 | -2.0 | seco | sale_arriba+escala | 21 |
| 18 | HELP.O | 12.24 | fundido | 7 | in_cubic (0.207) | 0.19 | 1.0 | 0.0 | 0.0 | seco | fundido_corto | 5 |
| 19 | TRIEDTHESUPPLEMENTS | 13.44 | escala | 12 | back_out (0.216) | 0.84 | 1.011 | 1.0 | 0.0 | seco | corte | 0 |
| 20 | MAGNESIUM,GINKGO, | 14.54 | entra_der+suma_palabras | 21 | in_cubic (0.348) | 0.86 | 1.0 | 0.0 | 316.0 | seco | fundido_corto | 12 |
| 21 | ALL OF IT | 15.64 | fundido+entra_der+escala | 22 | in_out_cubic (0.19) | 0.54 | 0.192 | 17.0 | 24.7 | seco | fundido+sale_arriba+pop | 17 |
| 23 | AT 2:00AM JUST | 17.273 | sube+pop | 17 | in_cubic (0.323) | 0.93 | 0.43 | 25.0 | 2.0 | seco | escala | 17 |
| 24 | WAITINGFORMORNING | 18.307 | pop | 16 | back_out (0.58) | 0.82 | 0.852 | -11.0 | 0.0 | zoom | fundido | 17 |
| 25 | ATSOMEPOINT | 19.5 | no se aísla la letra (color) |  |  |  |  |  |  |  | fundido+sale_izq+escala | 23 |
| 26 | YOUSTOPLOOKING | 20.007 | fundido_corto | 3 | back_out (0.125) | 0.9 | 1.0 | 0.0 | 0.0 | seco | fundido+pierde_palabras | 17 |
| 27 | YOUTELLYOURSELF | 20.873 | fundido | 15 | back_out (0.121) | 0.49 | 0.921 | -3.0 | 2.0 |  | pop | 20 |
| 28 | OKAY | 21.507 | fundido+entra_der+suma_palabras | 24 | in_quad (0.138) | 0.16 | 1.045 | 1.0 | 22.0 | seco | fundido+pierde_palabras | 8 |
| 29 | THISISJUST | 22.173 | fundido+sube+pop | 21 | in_cubic (0.87) | 0.52 | 0.755 | 27.7 | 0.0 | seco | fundido+sale_arriba+pop | 18 |
| 31 | THENOLEARNED | 23.773 | fundido+pop | 17 | back_out (0.305) | 0.17 | 1.48 | -3.5 | -6.0 |  | pierde_palabras | 9 |
| 32 | THEONE THING | 24.573 | fundido+entra_izq+suma_palabras | 18 | in_cubic (0.719) | 0.55 | 1.0 | 0.0 | -18.0 |  | pierde_palabras | 0 |
| 33 | I'DNEVERTRIED | 24.973 | fundido+baja+pop | 23 | out_quad (0.192) | 0.18 | 0.718 | -39.0 | 4.0 | seco | sale_abajo+escala | 13 |
| 34 | WASN'TAPILL | 26.173 | entra_der+suma_palabras | 11 | in_cubic (0.324) | 0.93 | 1.0 | 0.0 | 162.0 | seco | no se aísla la letra (color) |  |
| 35 | THE SKIN BEHIND | 27.407 | fundido | 3 | in_cubic (0.16) | 0.29 | 0.994 | 1.0 | 4.0 | seco | sale_abajo+pop | 20 |
| 36 | YOUR EARIS | 28.073 | fundido+sube+pop | 23 | in_cubic (0.195) | 0.16 | 0.25 | 69.0 | -24.0 |  | sale_arriba+escala | 8 |
| 37 | THIN | 29.107 | fundido+entra_der+suma_palabras | 22 | in_cubic (0.164) | 0.52 | 0.957 | -1.0 | 56.0 |  | escala | 12 |
| 39 | NO DIGESTION | 31.107 | entra_izq+escala | 22 | lineal (0.347) | 0.85 | 0.969 | 7.0 | -50.0 | seco | fundido+escala | 23 |
| 40 | NO DELAY. | 32.107 | entra_izq+suma_palabras | 9 | in_cubic (0.313) | 0.9 | 0.955 | 1.0 | -134.0 |  | fundido_corto | 9 |
| 41 | WORKSOVERNIGHTWHILE | 33.107 | fundido_corto | 12 | back_out (0.217) | 0.87 | 0.929 | -7.0 | 6.0 |  | pierde_palabras | 6 |
| 42 | YOUSLEEP | 34.24 | fundido_corto | 5 | back_out (0.179) | 0.84 | 0.966 | 6.0 | -2.0 | seco | fundido | 4 |
| 43 | IDIDN'TEVEN | 35.673 | fundido+entra_izq | 18 | in_cubic (1.193) | 0.49 | 1.0 | 0.0 | -70.0 | seco | sale_abajo+pop | 14 |
| 44 | KNOWTHATWAS | 36.273 | fundido+entra_izq | 16 | lineal (0.339) | 0.54 | 0.957 | -1.0 | -242.0 | seco | fundido+sale_arriba+escala | 13 |
| 46 | Quie | 37.473 | fundido+entra_izq+pop | 12 | back_out (0.123) | 0.44 | 1.196 | 24.0 | -52.0 |  | fundido+sale_arriba+pop | 18 |
| 47 | HERBAL PATCH Nstural-Drug- | 37.473 | fundido+entra_izq+pop | 12 | out_quad (0.138) | 0.44 | 0.994 | 1.0 | -20.0 |  | sale_arriba+escala | 24 |
| 48 | HearRelief | 37.473 | fundido+suma_palabras | 17 | back_out (0.162) | 0.39 | 0.99 | -1.4 | -2.0 |  | fin del video |  |
| 49 | QuietPatch Hertral Tinnitu | 37.507 | fundido+entra_izq+pop | 26 | back_out (0.124) | 0.19 | 1.095 | -21.0 | -34.0 |  | sale_arriba+pop | 24 |
| 50 | IT'SALITTLE | 37.473 | fundido+pop | 26 | back_out (1.422) | 0.44 | 0.881 | -8.0 | 10.0 |  | escala | 14 |
| 51 | QuietPatch | 38.507 | fundido+pop | 24 | back_out (0.307) | 0.23 | 1.077 | -11.0 | 2.0 |  | fin del video |  |
| 52 | Herbal Tinnitus Relief Pat | 39.507 | entra_izq+pop | 11 | out_cubic (0.239) | 0.83 | 1.057 | -16.2 | -84.0 |  | fundido | 17 |
| 54 | Natural-Drug-Free-8-12HrRe | 40.04 | fundido+sube+pop | 25 | lineal (0.22) | 0.19 | 1.294 | 34.0 | 0.0 |  | fin del video |  |
| 55 | THAT'STHEWHOLE | 42.34 | baja+escala | 14 | out_cubic (0.129) | 0.86 | 0.606 | -62.2 | 1.4 | seco | fundido+sale_der | 14 |
| 56 | HearRelief | 45.507 | pop | 10 | in_cubic (0.366) | 1.17 | 1.101 | -13.0 | 0.0 | seco | corte | 0 |
| 57 | QuietPatch | 45.507 | baja+pop | 10 | lineal (0.131) | 0.84 | 1.245 | -35.0 | -4.0 | seco | fundido | 4 |
| 58 | Fherta Tinmitis Pellef Pat | 45.507 | pop | 10 | in_cubic (0.241) | 0.94 | 1.096 | -13.0 | 0.0 | seco | fundido | 9 |
| 59 | NurugTHR | 45.407 | fundido | 8 | lineal (0.151) | 0.39 | 0.949 | -6.0 | 0.0 |  | fundido+sale_arriba+escala | 6 |
| 60 | THAT'STHEPATCH | 45.607 | fundido+suma_palabras | 23 | lineal (0.266) | 0.47 | 1.0 | 0.0 | 3.0 |  | sale_abajo+pop | 18 |
| 62 | HEARRELIEF | 47.107 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 63 | ALITTLEHERBAL | 48.707 | fundido_corto | 15 | back_out (0.238) | 0.9 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 64 | PATCHBEHINDTHE | 49.573 | fundido_corto | 21 | back_out (0.261) | 0.94 | 1.0 | 0.0 | 0.0 | zoom | fundido_corto | 14 |
| 65 | WORKSOVERNIGHT. | 50.773 | fundido_corto | 11 | back_out (0.211) | 0.91 | 1.0 | 0.0 | 0.0 | seco | fundido+pierde_palabras | 13 |
| 66 | Hurtal Tmellsa Pnet Patch | 52.107 | fundido+pop | 22 | in_quad (0.293) | 0.52 | 1.016 | 2.0 | 14.0 |  | fundido | 16 |
| 67 | THATSOUNDSFAMILIAR | 52.073 | fundido+suma_palabras | 13 | lineal (0.269) | 0.42 | 0.972 | 1.0 | 1.2 | seco | corte | 0 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | HOWIFINALLYSTOPPEDTHE RING | 0.0 | 6.133 | 6.13 | — |  |  |  |
| 1 | LISTENTOWHAT | 0.0 | 0.867 | 0.87 | — |  |  | 0.0 |
| 2 | SHESAIDABOUT | 0.74 | 1.5 | 0.76 | — |  |  | 0.74 |
| 3 | TINNITUS.LADY, | 1.54 | 3.033 | 1.49 | tinnitus. | 60 | 573 | 0.8 |
| 4 | FROMA62-YR-OLDWHOTRIEDEVER | 2.0 | 2.25 | 0.25 | — |  |  | 0.46 |
| 5 | IFICAN | 3.073 | 3.533 | 0.46 | — |  |  | 1.07 |
| 6 | EVERFINDYOU | 3.573 | 4.367 | 0.79 | — |  |  | 0.5 |
| 8 | YOUTHEBIGGEST | 4.973 | 5.767 | 0.79 | — |  |  | 1.4 |
| 9 | FROMA62-YR-OLDWHOTRIEDEVER | 5.007 | 6.133 | 1.13 | — |  |  | 0.03 |
| 10 | HOWIFINALLYSTOPPEDTHE RING | 6.173 | 15.933 | 9.76 | — |  |  | 1.17 |
| 11 | FROMA62-YR-OLDWHOTRIEDEVER | 6.173 | 15.933 | 9.76 | — |  |  | 0.0 |
| 12 | FOR3YEARS | 7.673 | 8.467 | 0.79 | — |  |  | 1.5 |
| 13 | THEREWASA | 8.507 | 8.8 | 0.29 | tres | 567 | 460 | 0.83 |
| 14 | RINGINGINMY | 8.507 | 9.367 | 0.86 | — |  |  | 0.0 |
| 16 | COULDTURNOFF | 10.273 | 11.467 | 1.19 | — |  |  | 1.77 |
| 17 | MYENTCOULDN'T | 11.373 | 12.433 | 1.06 | — |  |  | 1.1 |
| 18 | HELP.O | 12.24 | 13.4 | 1.16 | — |  |  | 0.87 |
| 19 | TRIEDTHESUPPLEMENTS | 13.44 | 14.5 | 1.06 | suplementos, | -480 | 80 | 1.2 |
| 20 | MAGNESIUM,GINKGO, | 14.54 | 15.6 | 1.06 | magnesio, ginkgo, | -140 | -60 | 1.1 |
| 21 | ALL OF IT | 15.64 | 16.333 | 0.69 | — |  |  | 1.1 |
| 23 | AT 2:00AM JUST | 17.273 | 18.267 | 0.99 | — |  |  | 1.63 |
| 24 | WAITINGFORMORNING | 18.307 | 19.3 | 0.99 | — |  |  | 1.03 |
| 25 | ATSOMEPOINT | 19.5 | 19.967 | 0.47 | — |  |  | 1.19 |
| 26 | YOUSTOPLOOKING | 20.007 | 20.933 | 0.93 | — |  |  | 0.51 |
| 27 | YOUTELLYOURSELF | 20.873 | 21.867 | 0.99 | — |  |  | 0.87 |
| 28 | OKAY | 21.507 | 22.133 | 0.63 | ok, | -453 | -67 | 0.63 |
| 29 | THISISJUST | 22.173 | 22.833 | 0.66 | — |  |  | 0.67 |
| 31 | THENOLEARNED | 23.773 | 24.533 | 0.76 | — |  |  | 1.6 |
| 32 | THEONE THING | 24.573 | 25.133 | 0.56 | — |  |  | 0.8 |
| 33 | I'DNEVERTRIED | 24.973 | 26.133 | 1.16 | — |  |  | 0.4 |
| 34 | WASN'TAPILL | 26.173 | 27.25 | 1.08 | — |  |  | 1.2 |
| 35 | THE SKIN BEHIND | 27.407 | 28.4 | 0.99 | — |  |  | 1.23 |
| 36 | YOUR EARIS | 28.073 | 29.067 | 0.99 | — |  |  | 0.67 |
| 37 | THIN | 29.107 | 29.633 | 0.53 | — |  |  | 1.03 |
| 39 | NO DIGESTION | 31.107 | 32.467 | 1.36 | no hay digestión, | -213 | 307 | 2.0 |
| 40 | NO DELAY. | 32.107 | 33.067 | 0.96 | no hay delay. | -293 | 147 | 1.0 |
| 41 | WORKSOVERNIGHTWHILE | 33.107 | 34.2 | 1.09 | — |  |  | 1.0 |
| 42 | YOUSLEEP | 34.24 | 35.133 | 0.89 | — |  |  | 1.13 |
| 43 | IDIDN'TEVEN | 35.673 | 36.233 | 0.56 | — |  |  | 1.43 |
| 44 | KNOWTHATWAS | 36.273 | 36.667 | 0.39 | — |  |  | 0.6 |
| 46 | Quie | 37.473 | 38.0 | 0.53 | que | 1033 | 1440 | 1.2 |
| 47 | HERBAL PATCH Nstural-Drug- | 37.473 | 39.5 | 2.03 | — |  |  | 0.0 |
| 48 | HearRelief | 37.473 | 54.25 | 16.78 | — |  |  | 0.0 |
| 49 | QuietPatch Hertral Tinnitu | 37.507 | 39.5 | 1.99 | — |  |  | 0.03 |
| 50 | IT'SALITTLE | 37.473 | 38.233 | 0.76 | — |  |  | -0.03 |
| 51 | QuietPatch | 38.507 | 54.25 | 15.74 | pequeño patch | 427 | 15050 | 1.03 |
| 52 | Herbal Tinnitus Relief Pat | 39.507 | 41.367 | 1.86 | — |  |  | 1.0 |
| 54 | Natural-Drug-Free-8-12HrRe | 40.04 | 54.25 | 14.21 | — |  |  | 0.53 |
| 55 | THAT'STHEWHOLE | 42.34 | 42.767 | 0.43 | — |  |  | 2.3 |
| 56 | HearRelief | 45.507 | 45.467 | -0.04 | — |  |  | 3.17 |
| 57 | QuietPatch | 45.507 | 45.6 | 0.09 | — |  |  | 0.0 |
| 58 | Fherta Tinmitis Pellef Pat | 45.507 | 45.767 | 0.26 | — |  |  | 0.0 |
| 59 | NurugTHR | 45.407 | 45.567 | 0.16 | — |  |  | -0.1 |
| 60 | THAT'STHEPATCH | 45.607 | 46.333 | 0.73 | — |  |  | 0.2 |
| 62 | HEARRELIEF | 47.107 | 47.9 | 0.79 | — |  |  | 1.5 |
| 63 | ALITTLEHERBAL | 48.707 | 49.533 | 0.83 | de herbal | -1253 | -427 | 1.6 |
| 64 | PATCHBEHINDTHE | 49.573 | 50.4 | 0.83 | — |  |  | 0.87 |
| 65 | WORKSOVERNIGHT. | 50.773 | 52.467 | 1.69 | — |  |  | 1.2 |
| 66 | Hurtal Tmellsa Pnet Patch | 52.107 | 52.733 | 0.63 | — |  |  | 1.33 |
| 67 | THATSOUNDSFAMILIAR | 52.073 | 53.567 | 1.49 | familiar, | -947 | 87 | -0.03 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 3-645 y 751-818
# transiciones detectadas con señal clara: 123
# n=123
# onset_ms (pico de cambio - inicio whisper de la palabra): media=-6.5 mediana=0.0 min=-67 max=100
# height del pico (px), n=123: media=55.6 min=25 max=66 mediana=65
# width del pico (px), n=123: media=422.1 min=131 max=641 mediana=428
# duracion hasta asentar (ms desde el pico), n=101: media=99.3 min=67 max=333
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | HOWIFINALLYSTOPPEDTHE  | 81.6 | 53.5 | 48 | 3 | bajo_el_cuello | 531 | 340 | 388 | 268 | 957 |
| 1 | LISTENTOWHAT | 48.8 | 56.7 | 78 | 1 | sobre_el_cuello | 0 | 359 | 383 | 290 | 961 |
| 2 | SHESAIDABOUT | 48.8 | 56.9 | 72 | 1 | sobre_el_cuello | 0 | 355 | 381 | 271 | 970 |
| 3 | TINNITUS.LADY, | 48.8 | 53.5 | 74 | 1 | sobre_el_cuello | 0 | 337 | 370 | 234 | 945 |
| 4 | FROMA62-YR-OLDWHOTRIED | 84.5 | 51.3 | 30 | 1 | bajo_el_cuello | 633 | 337 | 370 | 234 | 945 |
| 5 | IFICAN | 48.9 | 27.4 | 80 | 1 | sobre_el_cuello | 0 | 298 | 337 | 121 | 882 |
| 6 | EVERFINDYOU | 48.9 | 50.9 | 68 | 1 | sobre_el_cuello | 0 | 293 | 353 | 129 | 888 |
| 8 | YOUTHEBIGGEST | 48.9 | 60.0 | 72 | 1 | sobre_el_cuello | 0 | 305 | 357 | 104 | 998 |
| 9 | FROMA62-YR-OLDWHOTRIED | 84.5 | 50.9 | 24 | 1 | bajo_el_cuello | 575 | 296 | 362 | 116 | 885 |
| 10 | HOWIFINALLYSTOPPEDTHE  | 47.2 | 83.0 | 61 | 2 | sobre_el_cuello | 0 | 351 | 316 | 155 | 952 |
| 11 | FROMA62-YR-OLDWHOTRIED | 54.1 | 79.5 | 42 | 1 | bajo_el_cuello | 50 | 351 | 316 | 155 | 952 |
| 12 | FOR3YEARS | 61.0 | 43.9 | 68 | 1 | bajo_el_cuello | 215 | 353 | 325 | 96 | 997 |
| 13 | THEREWASA | 61.1 | 47.4 | 70 | 1 | bajo_el_cuello | 200 | 357 | 329 | 93 | 982 |
| 14 | RINGINGINMY | 61.0 | 49.1 | 72 | 1 | bajo_el_cuello | 231 | 347 | 341 | 104 | 1015 |
| 16 | COULDTURNOFF | 61.1 | 57.9 | 73 | 1 | bajo_el_cuello | 202 | 360 | 321 | 109 | 986 |
| 17 | MYENTCOULDN'T | 61.0 | 60.6 | 74 | 1 | bajo_el_cuello | 207 | 361 | 332 | 140 | 993 |
| 18 | HELP.O | 61.0 | 24.1 | 80 | 1 | bajo_el_cuello | 179 | 359 | 323 | 129 | 967 |
| 19 | TRIEDTHESUPPLEMENTS | 61.0 | 84.3 | 60 | 1 | bajo_el_cuello | 238 | 371 | 313 | 136 | 1016 |
| 20 | MAGNESIUM,GINKGO, | 60.9 | 71.8 | 68 | 1 | bajo_el_cuello | 249 | 359 | 333 | 116 | 1033 |
| 21 | ALL OF IT | 61.0 | 32.2 | 78 | 1 | bajo_el_cuello | 15 | 401 | 314 | 621 | 803 |
| 23 | AT 2:00AM JUST | 61.0 | 53.1 | 74 | 1 | bajo_el_cuello | 2 | 404 | 307 | 624 | 788 |
| 24 | WAITINGFORMORNING | 61.0 | 78.3 | 60 | 1 | bajo_el_cuello | 23 | 431 | 307 | 620 | 802 |
| 25 | ATSOMEPOINT | 60.9 | 53.1 | 76 | 1 | bajo_el_cuello | 206 | 367 | 314 | 95 | 994 |
| 26 | YOUSTOPLOOKING | 61.0 | 65.3 | 69 | 1 | bajo_el_cuello | 218 | 366 | 312 | 114 | 1002 |
| 27 | YOUTELLYOURSELF | 61.0 | 67.8 | 69 | 1 | bajo_el_cuello | 199 | 364 | 322 | 132 | 982 |
| 28 | OKAY | 60.9 | 21.1 | 88 | 1 | bajo_el_cuello | 211 | 394 | 315 | 153 | 1005 |
| 29 | THISISJUST | 61.0 | 41.7 | 68 | 1 | bajo_el_cuello | 262 | 422 | 290 | 88 | 1045 |
| 31 | THENOLEARNED | 61.0 | 55.2 | 62 | 1 | bajo_el_cuello | 273 | 360 | 334 | 99 | 1053 |
| 32 | THEONE THING | 61.0 | 52.2 | 72 | 1 | bajo_el_cuello | 275 | 363 | 324 | 123 | 1059 |
| 33 | I'DNEVERTRIED | 61.0 | 54.7 | 68 | 1 | bajo_el_cuello | 188 | 342 | 336 | 101 | 970 |
| 34 | WASN'TAPILL | 61.0 | 36.7 | 76 | 1 | bajo_el_cuello | 218 | 353 | 327 | 85 | 1004 |
| 35 | THE SKIN BEHIND | 61.0 | 58.4 | 64 | 1 | sin_cara |  |  |  |  |  |
| 36 | YOUR EARIS | 61.0 | 42.9 | 69 | 1 | sin_cara |  |  |  |  |  |
| 37 | THIN | 61.0 | 17.2 | 72 | 1 | sin_cara |  |  |  |  |  |
| 39 | NO DIGESTION | 61.0 | 47.3 | 62 | 1 | sin_cara |  |  |  |  |  |
| 40 | NO DELAY. | 60.9 | 35.6 | 70 | 1 | sin_cara |  |  |  |  |  |
| 41 | WORKSOVERNIGHTWHILE | 61.0 | 88.7 | 58 | 1 | sin_cara |  |  |  |  |  |
| 42 | YOUSLEEP | 61.0 | 36.8 | 73 | 1 | sin_cara |  |  |  |  |  |
| 43 | IDIDN'TEVEN | 61.0 | 46.5 | 72 | 1 | bajo_el_cuello | 208 | 345 | 323 | 104 | 992 |
| 44 | KNOWTHATWAS | 61.0 | 59.2 | 72 | 1 | bajo_el_cuello | 202 | 350 | 329 | 131 | 986 |
| 46 | Quie | 52.1 | 12.2 | 88 | 1 | bajo_el_cuello | 60 | 378 | 321 | 109 | 1024 |
| 47 | HERBAL PATCH Nstural-D | 66.8 | 24.6 | 101 | 1 | bajo_el_cuello | 336 | 378 | 321 | 109 | 1024 |
| 48 | HearRelief | 47.4 | 14.8 | 47 | 1 | sobre_el_cuello | 0 | 377 | 307 | 102 | 1004 |
| 49 | QuietPatch Hertral Tin | 53.7 | 27.0 | 124 | 1 | bajo_el_cuello | 54 | 377 | 307 | 102 | 1004 |
| 50 | IT'SALITTLE | 61.1 | 42.0 | 70 | 1 | bajo_el_cuello | 222 | 377 | 307 | 102 | 1004 |
| 51 | QuietPatch | 50.6 | 36.1 | 80 | 1 | bajo_el_cuello | 16 | 363 | 318 | 143 | 1004 |
| 52 | Herbal Tinnitus Relief | 61.7 | 51.3 | 107 | 3 | bajo_el_cuello | 121 | 401 | 296 | 133 | 1017 |
| 54 | Natural-Drug-Free-8-12 | 68.5 | 35.6 | 66 | 1 | bajo_el_cuello | 413 | 394 | 304 | 129 | 1050 |
| 55 | THAT'STHEWHOLE | 61.0 | 65.5 | 70 | 1 | bajo_el_cuello | 213 | 373 | 309 | 146 | 997 |
| 56 | HearRelief | 38.2 | 13.9 | 46 | 1 | SOBRE_LA_CARA | -46 | 224 | 369 | 30 | 903 |
| 57 | QuietPatch | 41.5 | 34.1 | 88 | 1 | SOBRE_LA_CARA | -53 | 224 | 369 | 30 | 903 |
| 58 | Fherta Tinmitis Pellef | 44.8 | 30.0 | 52 | 1 | sobre_el_cuello | 0 | 224 | 369 | 30 | 903 |
| 59 | NurugTHR | 59.0 | 33.5 | 60 | 1 | bajo_el_cuello | 85 | 224 | 369 | 30 | 903 |
| 60 | THAT'STHEPATCH | 60.3 | 62.6 | 68 | 1 | bajo_el_cuello | 44 | 228 | 361 | 33 | 840 |
| 62 | HEARRELIEF | 60.2 | 41.3 | 62 | 1 | bajo_el_cuello | 44 | 212 | 365 | 53 | 840 |
| 63 | ALITTLEHERBAL | 60.2 | 57.2 | 73 | 1 | bajo_el_cuello | 74 | 212 | 363 | 28 | 875 |
| 64 | PATCHBEHINDTHE | 60.2 | 65.2 | 72 | 1 | bajo_el_cuello | 44 | 206 | 369 | 33 | 844 |
| 65 | WORKSOVERNIGHT. | 60.2 | 68.3 | 72 | 1 | bajo_el_cuello | 62 | 210 | 367 | 60 | 862 |
| 66 | Hurtal Tmellsa Pnet Pa | 53.6 | 31.7 | 46 | 1 | sobre_el_cuello | 0 | 203 | 369 | 62 | 823 |
| 67 | THATSOUNDSFAMILIAR | 60.2 | 80.6 | 68 | 1 | bajo_el_cuello | 25 | 203 | 369 | 62 | 823 |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «HOWIFINALLYSTOPPEDTHE RINGINGINMYEARS FROMA62-YR-OLDWHOTRIEDEVERYTHING» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('MontserratSubrayada-Bold', 0.957), ('YsabeauSC[wght]', 0.024), ('MontserratSubrayada-Regular', 0.015)]`
- familia_tal_cual: `[('MontserratSubrayada-Bold', 0.828), ('SignikaNegativeSC-SemiBold', 0.08), ('YsabeauSC[wght]', 0.021)]`
- estilo_letra: `oscura`
- color_letra: `#A70003`
- trazo_rel_alto_letra: `0.112`
- contorno_oscuro_px: `0`
- contorno_color: `#F1D6D3`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#F1757C', 'desvio': 87.8}`
- mayusculas: `True`

### #10 · «HOWIFINALLYSTOPPEDTHE RINGINGINMYEARS» · t=6.9
![10](recortes/ev10_6.90.png)

- familia_tinta: `[('AlegreyaSansSC-Bold', 0.726), ('YsabeauSC[wght]', 0.165), ('MontserratSubrayada-Bold', 0.081)]`
- familia_tal_cual: `[('MontserratSubrayada-Bold', 0.736), ('AlegreyaSansSC-Bold', 0.095), ('YsabeauSC[wght]', 0.05)]`
- estilo_letra: `oscura`
- color_letra: `#010101`
- trazo_rel_alto_letra: `0.097`
- contorno_oscuro_px: `0`
- contorno_color: `#FBFBFB`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 1.5}`
- mayusculas: `True`
- interlinea_rel: `1.58`
- tamano_renglones: `[0.025, 0.025]`

### #21 · «ALL OF IT» · t=16.4
![21](recortes/ev21_16.40.png)

- familia_tinta: `[('AlegreyaSansSC-Bold', 0.7), ('SignikaNegativeSC-Bold', 0.097), ('AlegreyaSansSC-ExtraBold', 0.043)]`
- familia_tal_cual: `[('MontserratSubrayada-Bold', 0.998), ('MontserratSubrayada-Regular', 0.001), ('DiplomataSC-Regular', 0.0)]`
- estilo_letra: `clara`
- color_letra: `#FEFDFF`
- trazo_rel_alto_letra: `0.083`
- contorno_oscuro_px: `8`
- contorno_color: `#050205`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#040002', 'desvio': 18.3}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#FDFBFF', 'contraste': 19.85, 'oscurece_anillo_1a6px': [43.0, 59.7, 59.0, 58.0, 54.3, 39.2], 'sombra_corrida_px': [-16.0, 4.0], 'alto_tinta_px': 32, 'ancho_tinta_px': 244}`

### #34 · «WASN'TAPILL» · t=26.9
![34](recortes/ev34_26.90.png)

- familia_tinta: `[('YsabeauSC[wght]', 0.38), ('MontserratSubrayada-Bold', 0.222), ('Inconsolata-ExpandedBlack', 0.1)]`
- familia_tal_cual: `[('MontserratSubrayada-Bold', 0.985), ('MontserratSubrayada-Regular', 0.012), ('DiplomataSC-Regular', 0.001)]`
- estilo_letra: `clara`
- color_letra: `#FBFCFF`
- trazo_rel_alto_letra: `0.086`
- contorno_oscuro_px: `8`
- contorno_color: `#060406`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#050202', 'desvio': 36.4}`
- mayusculas: `True`

### #47 · «HERBAL PATCH Nstural-Drug-Free·8-12Hr 12poe» · t=37.9
![47](recortes/ev47_37.90.png)

- familia_tinta: `[('Yesteryear-Regular', 0.325), ('RaviPrakash-Regular', 0.311), ('EastSeaDokdo-Regular', 0.186)]`
- familia_tal_cual: `[('Redacted-Regular', 0.434), ('ZillaSlabHighlight-Regular', 0.152), ('FlowBlock-Regular', 0.063)]`
- estilo_letra: `oscura`
- color_letra: `#4C3F36`
- trazo_rel_alto_letra: `0.036`
- contorno_oscuro_px: `0`
- contorno_color: `#81756B`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#ADA094', 'desvio': 30.6}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#B9A99C', 'contraste': 1.07, 'oscurece_anillo_1a6px': [-17.3, 4.5, 4.0, 1.7, 1.0, 0.7], 'sombra_corrida_px': [36.9, -11.3], 'alto_tinta_px': 79, 'ancho_tinta_px': 186}`

### #57 · «QuietPatch» · t=45.9
![57](recortes/ev57_45.90.png)

- familia_tinta: `[('KarlaTamilInclined-Bold', 0.005), ('BarlowCondensed-MediumItalic', 0.005), ('AdobeBlank-Regular', 0.003)]`
- familia_tal_cual: `[('Redacted-Regular', 0.948), ('ZillaSlabHighlight-Regular', 0.022), ('FlowBlock-Regular', 0.012)]`
- estilo_letra: `oscura`
- mayusculas: `False`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | HOWIFINALLYSTOPPEDTHE RING |  | 6.13 | 3.2 | True | — |  |
| 1 | LISTENTOWHAT |  | 0.87 | 0.6 | True | — |  |
| 2 | SHESAIDABOUT |  | 0.76 | 0.6 | True | — |  |
| 3 | TINNITUS.LADY, | 0.8 | 1.49 | 0.6 | True | — |  |
| 4 | FROMA62-YR-OLDWHOTRIEDEVER |  | 0.25 | 1.4 | False | — |  |
| 5 | IFICAN |  | 0.46 | 0.5 | False | — |  |
| 6 | EVERFINDYOU |  | 0.79 | 0.55 | True | — |  |
| 8 | YOUTHEBIGGEST |  | 0.79 | 0.65 | True | — |  |
| 9 | FROMA62-YR-OLDWHOTRIEDEVER |  | 1.13 | 1.4 | False | — |  |
| 10 | HOWIFINALLYSTOPPEDTHE RING |  | 9.76 | 1.8 | True | — |  |
| 11 | FROMA62-YR-OLDWHOTRIEDEVER |  | 9.76 | 1.4 | True | — |  |
| 12 | FOR3YEARS |  | 0.79 | 0.5 | True | — |  |
| 13 | THEREWASA | 0.62 | 0.29 | 0.5 | False | — |  |
| 14 | RINGINGINMY |  | 0.86 | 0.55 | True | — |  |
| 16 | COULDTURNOFF |  | 1.19 | 0.6 | True | — |  |
| 17 | MYENTCOULDN'T |  | 1.06 | 0.6 | True | — |  |
| 18 | HELP.O |  | 1.16 | 0.5 | True | — |  |
| 19 | TRIEDTHESUPPLEMENTS | 0.67 | 1.06 | 0.95 | True | — |  |
| 20 | MAGNESIUM,GINKGO, | 0.87 | 1.06 | 0.75 | True | — |  |
| 21 | ALL OF IT |  | 0.69 | 0.5 | True | — |  |
| 23 | AT 2:00AM JUST |  | 0.99 | 0.5 | True | 2:00AM | #1AF7F1 |
| 24 | WAITINGFORMORNING |  | 0.99 | 0.85 | True | — |  |
| 25 | ATSOMEPOINT |  | 0.47 | 0.55 | False | — |  |
| 26 | YOUSTOPLOOKING |  | 0.93 | 0.7 | True | — |  |
| 27 | YOUTELLYOURSELF |  | 0.99 | 0.75 | True | — |  |
| 28 | OKAY | 0.67 | 0.63 | 0.5 | True | — |  |
| 29 | THISISJUST |  | 0.66 | 0.5 | True | — |  |
| 31 | THENOLEARNED |  | 0.76 | 0.6 | True | — |  |
| 32 | THEONE THING |  | 0.56 | 0.55 | True | THEONE | #19F6F3 |
| 33 | I'DNEVERTRIED |  | 1.16 | 0.6 | True | — |  |
| 34 | WASN'TAPILL |  | 1.08 | 0.5 | True | — |  |
| 35 | THE SKIN BEHIND |  | 0.99 | 0.65 | True | SKIN | #18F7F6 |
| 36 | YOUR EARIS |  | 0.99 | 0.5 | True | — |  |
| 37 | THIN |  | 0.53 | 0.5 | True | — |  |
| 39 | NO DIGESTION | 0.86 | 1.36 | 0.55 | True | DIGESTION | #19F7F3 |
| 40 | NO DELAY. | 0.8 | 0.96 | 0.5 | True | DELAY. | #18F6F2 |
| 41 | WORKSOVERNIGHTWHILE |  | 1.09 | 0.95 | True | — |  |
| 42 | YOUSLEEP |  | 0.89 | 0.5 | True | — |  |
| 43 | IDIDN'TEVEN |  | 0.56 | 0.5 | True | — |  |
| 44 | KNOWTHATWAS |  | 0.39 | 0.55 | False | — |  |
| 46 | Quie | 0.86 | 0.53 | 0.5 | True | — |  |
| 47 | HERBAL PATCH Nstural-Drug- |  | 2.03 | 1.55 | True | — |  |
| 48 | HearRelief |  | 16.78 | 0.5 | True | — |  |
| 49 | QuietPatch Hertral Tinnitu |  | 1.99 | 1.85 | True | — |  |
| 50 | IT'SALITTLE |  | 0.76 | 0.5 | True | — |  |
| 51 | QuietPatch | 0.7 | 15.74 | 0.5 | True | — |  |
| 52 | Herbal Tinnitus Relief Pat |  | 1.86 | 2.6 | False | Patch, YOUSTICKIT | #1BF7F0 |
| 54 | Natural-Drug-Free-8-12HrRe |  | 14.21 | 1.15 | True | — |  |
| 55 | THAT'STHEWHOLE |  | 0.43 | 0.65 | False | — |  |
| 56 | HearRelief |  | -0.04 | 0.5 | False | — |  |
| 57 | QuietPatch |  | 0.09 | 0.5 | False | — |  |
| 58 | Fherta Tinmitis Pellef Pat |  | 0.26 | 1.25 | False | — |  |
| 59 | NurugTHR |  | 0.16 | 0.5 | False | — |  |
| 60 | THAT'STHEPATCH |  | 0.73 | 0.65 | True | — |  |
| 62 | HEARRELIEF |  | 0.79 | 0.5 | True | — |  |
| 63 | ALITTLEHERBAL | 0.64 | 0.83 | 0.65 | True | — |  |
| 64 | PATCHBEHINDTHE |  | 0.83 | 0.7 | True | — |  |
| 65 | WORKSOVERNIGHT. |  | 1.69 | 0.7 | True | — |  |
| 66 | Hurtal Tmellsa Pnet Patch |  | 0.63 | 1.1 | False | — |  |
| 67 | THATSOUNDSFAMILIAR | 0.62 | 1.49 | 0.9 | True | — |  |


## Límites

- se midió una muestra de 60 eventos de 69 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
