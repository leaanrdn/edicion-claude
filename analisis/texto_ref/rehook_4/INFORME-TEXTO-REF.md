# Texto de la referencia · rehook 4.mp4

- duración 36.9 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (59 con curva de entrada medible)
- datos reusados del caché: OCR propio (97 s, CPU); transcripción rehook 4.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 1, 'fundido+pop': 6, 'fundido+baja+pop': 5, 'fundido+sube+pop': 7, 'escala': 3, 'fundido_corto': 8, 'fundido+suma_palabras': 3, 'corte': 4, 'suma_palabras': 1, 'pop': 2, 'baja+escala': 1, 'fundido+entra_der+pop': 1, 'fundido+baja+escala': 4, 'fundido+escala': 2, 'fundido': 9, 'baja+pop': 1, 'fundido+entra_izq': 1, 'entra_izq+escala': 1}
- **easings**: {'back_out': 13, 'in_cubic': 13, 'lineal': 13, 'n/a (corte)': 4, 'n/a (≤3 cuadros)': 1, 'out_quad': 3, 'out_cubic': 10, 'in_out_cubic': 1, 'in_quad': 1}
- **duración de entrada (cuadros)**: mediana 21 · rango 0-27
- **entrada − inicio de la palabra (ms)**: mediana -237 · rango -760…233
- **relación con la cabeza**: {'sin_cara': 59, 'bajo_el_cuello': 1}
- **y del centro del texto (%)**: mediana 56.2
- **familia (1.ª opción sobre la tinta)**: {'RubikMonoOne-Regular': 1, 'ZillaSlabHighlight-Bold': 1, 'Honk[MORF,SHLN]': 1, 'RubikPixels-Regular': 1, 'Handjet[ELGR,ELSH,wght]': 1, 'RubikStorm-Regular': 1}
- **lectura insuficiente**: 15
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.56, 'h_letra': 0.0416}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | FORTHERINGINGNOONE ELSECAN | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 2 | HERE'S | 2.273 | fundido+pop | 17 | back_out (1.166) | 0.32 | 1.084 | -4.9 | 8.0 |  | fundido+sale_izq+pop | 24 |
| 4 | coop | 3.74 | fundido+baja+pop | 19 | in_cubic (0.292) | 0.58 | 1.221 | -21.0 | -0.2 | seco | fundido+pop | 19 |
| 6 | MAGNESIUM GLYCINATE | 3.74 | fundido+sube+pop | 19 | in_cubic (0.642) | 0.35 | 1.516 | 40.0 | 0.0 | seco | fundido_corto | 19 |
| 8 | GINKGO BILOBA SUPPLEMENTS | 4.373 | escala | 14 | lineal (0.268) | 0.75 | 0.865 | 9.0 | -8.0 | seco | fundido+sale_der+pop | 17 |
| 10 | in USA | 4.373 | fundido_corto | 14 | back_out (0.226) | 0.87 | 0.922 | -7.7 | 0.0 | seco | fundido+sale_abajo+escala | 17 |
| 12 | Melatonin | 4.907 | fundido+suma_palabras | 3 | lineal (0.039) | 0.33 | 1.002 | 1.8 | 2.0 | desenfoque | corte | 0 |
| 14 | ZzzQuil | 4.907 | corte | 0 | n/a (corte) (None) | 1.01 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 16 | L-Theani | 4.907 | corte | 0 | n/a (corte) (None) | 1.03 | 1.011 | -1.0 | 0.0 | seco | corte | 0 |
| 18 | MINT TEA | 4.907 | suma_palabras | 8 | back_out (0.204) | 0.93 | 1.012 | -1.0 | 0.0 | seco | fundido+sale_arriba+pop | 18 |
| 20 | SleepytimeMint GELESTIAL | 4.907 | pop | 13 | back_out (1.617) | 1.03 | 0.968 | 4.0 | 2.0 | seco | fundido | 13 |
| 22 | GELESTIAL | 4.907 | corte | 0 | n/a (corte) (None) | 1.02 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 24 | NATREC Melatonin | 5.007 | fundido+suma_palabras | 8 | lineal (0.084) | 0.23 | 0.959 | 9.0 | -2.0 | seco | corte | 0 |
| 26 | NOTHING | 5.74 | fundido+baja+pop | 17 | back_out (0.173) | 0.47 | 0.512 | -42.0 | 0.0 |  | fundido+sale_arriba+escala | 20 |
| 28 | yoqi | 6.14 | baja+escala | 19 | n/a (≤3 cuadros) (None) | 0.84 | 0.339 | -18.0 | 0.0 | zoom | fundido_corto | 16 |
| 30 | TURNS | 6.773 | fundido_corto | 18 | lineal (0.285) | 0.77 | 0.983 | -1.0 | 0.0 | seco | fundido+sale_abajo+escala | 21 |
| 32 | TINNITUS | 7.073 | fundido+entra_der+pop | 24 | out_quad (0.167) | 0.52 | 0.907 | -16.0 | 39.0 | seco | sale_abajo+escala | 24 |
| 34 | BRAIN | 8.04 | fundido+baja+escala | 25 | in_cubic (0.284) | 0.52 | 0.451 | -72.0 | -2.0 | desenfoque | fundido+sale_abajo+escala | 18 |
| 36 | AROUND | 9.473 | fundido+escala | 27 | in_cubic (0.688) | 0.3 | 0.769 | 13.0 | 0.0 | seco | fundido+sale_der+pop | 23 |
| 38 | NERVE | 10.473 | fundido+escala | 27 | in_cubic (0.358) | 0.26 | 0.7 | -2.0 | -5.0 |  | fundido+sale_abajo+pop | 20 |
| 40 | MISFIRING | 11.507 | fundido+pop | 24 | lineal (0.25) | 0.55 | 1.026 | 1.0 | 0.0 | seco | fundido+pop | 21 |
| 42 | THROUGH | 13.507 | fundido+baja+pop | 26 | in_cubic (0.477) | 0.24 | 1.37 | -82.0 | 2.0 |  | fundido+pop | 21 |
| 44 | FIRST | 14.607 | fundido+sube+pop | 22 | out_quad (0.1) | 0.52 | 1.167 | 112.0 | -11.0 |  | fundido+escala | 24 |
| 46 | REACHES | 15.54 | fundido+sube+pop | 23 | in_cubic (0.296) | 0.62 | 1.107 | 15.0 | -12.0 |  | fundido+pop | 22 |
| 48 | AREA | 16.473 | fundido+sube+pop | 27 | in_cubic (0.218) | 0.34 | 1.119 | 24.0 | 0.0 |  | fundido+escala | 10 |
| 50 | QuietPatch Herbal Tinnitus | 17.073 | fundido_corto | 23 | back_out (0.251) | 0.82 | 0.997 | 1.0 | 0.0 | seco | fundido | 21 |
| 52 | QuietPatch | 17.74 | fundido | 19 | out_cubic (0.307) | 0.44 | 1.05 | -10.0 | 1.5 |  | fundido | 20 |
| 54 | BEHIND | 17.973 | baja+pop | 26 | in_out_cubic (0.945) | 0.69 | 2.138 | -21.0 | 2.0 |  | fundido+sale_izq+escala | 18 |
| 56 | HearRelief patchesaredrug- | 20.507 | fundido_corto | 11 | back_out (0.22) | 0.89 | 1.002 | -4.0 | 2.0 | seco | fundido+sale_arriba | 8 |
| 58 | consistentlyfor30+days. | 20.507 | fundido_corto | 10 | back_out (0.227) | 0.94 | 1.0 | 0.0 | 0.0 | seco | fundido | 24 |
| 60 | Crystal) rrelief.com | 20.507 | fundido_corto | 7 | back_out (0.188) | 0.96 | 1.008 | 1.0 | 0.0 | seco | corte | 0 |
| 62 | HearReliefpatchesaredrug-f | 20.507 | escala | 26 | in_cubic (1.594) | 0.68 | 0.964 | 12.0 | 1.8 |  | fundido+sale_arriba+pop | 24 |
| 64 | latdinUSA | 20.507 | fundido_corto | 26 | back_out (0.227) | 0.79 | 1.006 | 0.9 | 0.0 | seco | fundido | 24 |
| 66 | Crystal) | 20.507 | corte | 0 | n/a (corte) (None) | 0.98 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba+escala | 23 |
| 68 | even | 21.207 | fundido+pop | 19 | back_out (0.45) | 0.49 | 1.345 | 2.0 | 0.0 | seco | fundido+escala | 18 |
| 70 | HearRelief patches are toe | 21.54 | fundido+pop | 25 | lineal (0.205) | 0.24 | 0.988 | -2.5 | 5.5 |  | fundido_corto | 10 |
| 72 | Forexternaluse.Use and app | 21.54 | fundido+baja+escala | 25 | out_cubic (0.129) | 0.23 | 0.879 | -68.0 | 3.0 |  | fundido+sale_arriba | 21 |
| 74 | FEW traditionalplantextrac | 22.14 | fundido+baja+pop | 22 | in_cubic (0.417) | 0.36 | 1.086 | -25.0 | -22.0 |  | fundido+sale_arriba+escala | 24 |
| 76 | (JapaneseHoneysuckle)Rhel  | 21.973 | fundido | 27 | lineal (0.243) | 0.18 | 0.941 | -11.0 | -2.0 |  | fundido+sale_arriba+escala | 24 |
| 78 | HearRelief pa | 22.54 | fundido | 25 | lineal (0.158) | 0.24 | 0.975 | -1.7 | 0.0 |  | fundido+pop | 21 |
| 80 | supportcirculationandhelpq | 22.973 | fundido+entra_izq | 27 | out_cubic (0.181) | 0.17 | 0.993 | -6.0 | -38.0 |  | fundido+escala | 24 |
| 82 | DIRECTLY | 23.473 | entra_izq+escala | 27 | in_cubic (0.536) | 0.8 | 0.23 | 2.3 | -43.7 | zoom | fundido+pop | 23 |
| 84 | toeasetherinyng | 24.007 | fundido+sube+pop | 25 | lineal (0.219) | 0.26 | 1.235 | 30.4 | -4.0 |  | fundido | 23 |
| 86 | Farmu | 24.473 | escala | 26 | out_cubic (0.227) | 0.7 | 1.016 | -2.0 | 0.0 |  | fundido+sale_arriba+escala | 21 |
| 88 | Ing Flos (Japal | 25.04 | fundido | 24 | lineal (0.17) | 0.19 | 0.997 | -11.4 | -2.0 |  | fundido+pop | 24 |
| 90 | For external use.Use and a | 25.507 | fundido+sube+pop | 25 | out_cubic (0.214) | 0.23 | 0.831 | 130.0 | -10.0 |  | fundido | 23 |
| 92 | eear. | 25.507 | fundido | 25 | lineal (0.213) | 0.54 | 0.998 | -1.7 | 0.0 |  | fundido | 23 |
| 94 | Apply totheYonggu foot)and | 25.507 | fundido+baja+escala | 25 | out_cubic (0.114) | 0.28 | 0.926 | -33.0 | 4.0 |  | fundido | 23 |
| 96 | (Rhubarb Menthee nrneol | 25.507 | fundido+baja+escala | 25 | out_cubic (0.147) | 0.38 | 0.757 | -92.0 | 0.0 |  | fundido+sale_abajo+pop | 23 |
| 98 | Forexternal use.Useand app | 26.307 | fundido | 8 | in_cubic (0.222) | 0.15 | 0.995 | 1.0 | 0.0 |  | fundido_corto | 10 |
| 100 | Root),AngelicaaDahuricaeRa | 26.107 | fundido | 14 | in_cubic (0.235) | 0.18 | 1.003 | -1.0 | 0.0 |  | fundido_corto | 10 |
| 102 | Made | 26.307 | fundido | 8 | in_quad (0.142) | 0.18 | 1.0 | 0.0 | 0.0 |  | fundido | 10 |
| 104 | SLEEPING | 28.073 | fundido+sube+pop | 24 | out_cubic (0.208) | 0.23 | 0.738 | 52.0 | 50.2 |  | sale_abajo+pop | 18 |
| 106 | THAT | 29.373 | pop | 15 | back_out (0.59) | 0.76 | 1.148 | 0.0 | 2.0 |  | fundido+sale_izq+escala | 22 |
| 108 | HearRelief | 30.74 | fundido | 15 | out_cubic (0.191) | 0.63 | 1.0 | 0.0 | 0.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 110 | Herbal TinnitusReliefPatch | 30.74 | fundido_corto | 7 | back_out (0.173) | 0.88 | 1.0 | 0.0 | 0.0 | seco | no se aísla la letra (color) |  |
| 112 | HEAR | 31.04 | fundido+pop | 21 | out_quad (0.232) | 0.2 | 1.087 | -2.0 | -1.0 |  | fundido+sale_abajo+pop | 15 |
| 114 | RELIEF | 31.473 | fundido+pop | 8 | out_cubic (0.483) | 0.18 | 1.057 | 0.0 | -2.9 | seco | fundido+escala | 24 |
| 116 | BELOW | 32.507 | fundido+suma_palabras | 12 | lineal (0.204) | 0.46 | 1.045 | -1.0 | -4.3 |  | fundido+pop | 11 |
| 118 | REFUND | 34.54 | fundido+baja+pop | 23 | lineal (0.213) | 0.21 | 0.648 | -68.3 | -3.6 | seco | fundido+sale_abajo+pop | 24 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | FORTHERINGINGNOONE ELSECAN | 0.0 | 3.267 | 3.27 | — |  |  |  |
| 2 | HERE'S | 2.273 | 3.0 | 0.73 | — |  |  | 2.27 |
| 4 | coop | 3.74 | 4.333 | 0.59 | — |  |  | 1.47 |
| 6 | MAGNESIUM GLYCINATE | 3.74 | 4.333 | 0.59 | Magnesium, Ginkgo, | 40 | -607 | 0.0 |
| 8 | GINKGO BILOBA SUPPLEMENTS | 4.373 | 4.9 | 0.53 | — |  |  | 0.63 |
| 10 | in USA | 4.373 | 4.9 | 0.53 | — |  |  | 0.0 |
| 12 | Melatonin | 4.907 | 6.733 | 1.83 | — |  |  | 0.53 |
| 14 | ZzzQuil | 4.907 | 5.767 | 0.86 | — |  |  | 0.0 |
| 16 | L-Theani | 4.907 | 6.733 | 1.83 | — |  |  | 0.0 |
| 18 | MINT TEA | 4.907 | 6.8 | 1.89 | — |  |  | 0.0 |
| 20 | SleepytimeMint GELESTIAL | 4.907 | 6.8 | 1.89 | — |  |  | 0.0 |
| 22 | GELESTIAL | 4.907 | 5.767 | 0.86 | — |  |  | 0.0 |
| 24 | NATREC Melatonin | 5.007 | 6.733 | 1.73 | — |  |  | 0.1 |
| 26 | NOTHING | 5.74 | 6.367 | 0.63 | — |  |  | 0.73 |
| 28 | yoqi | 6.14 | 6.733 | 0.59 | — |  |  | 0.4 |
| 30 | TURNS | 6.773 | 7.433 | 0.66 | — |  |  | 0.63 |
| 32 | TINNITUS | 7.073 | 8.0 | 0.93 | Tinnitus | -187 | 260 | 0.3 |
| 34 | BRAIN | 8.04 | 8.8 | 0.76 | — |  |  | 0.97 |
| 36 | AROUND | 9.473 | 10.467 | 0.99 | — |  |  | 1.43 |
| 38 | NERVE | 10.473 | 11.467 | 0.99 | nervio | 233 | 1227 | 1.0 |
| 40 | MISFIRING | 11.507 | 12.5 | 0.99 | — |  |  | 1.03 |
| 42 | THROUGH | 13.507 | 14.4 | 0.89 | — |  |  | 2.0 |
| 44 | FIRST | 14.607 | 15.5 | 0.89 | — |  |  | 1.1 |
| 46 | REACHES | 15.54 | 16.433 | 0.89 | — |  |  | 0.93 |
| 48 | AREA | 16.473 | 17.033 | 0.56 | área | 33 | 193 | 0.93 |
| 50 | QuietPatch Herbal Tinnitus | 17.073 | 18.4 | 1.33 | — |  |  | 0.6 |
| 52 | QuietPatch | 17.74 | 18.367 | 0.63 | — |  |  | 0.67 |
| 54 | BEHIND | 17.973 | 18.967 | 0.99 | — |  |  | 0.23 |
| 56 | HearRelief patchesaredrug- | 20.507 | 20.7 | 0.19 | — |  |  | 2.53 |
| 58 | consistentlyfor30+days. | 20.507 | 26.0 | 5.49 | — |  |  | 0.0 |
| 60 | Crystal) rrelief.com | 20.507 | 26.533 | 6.03 | — |  |  | 0.0 |
| 62 | HearReliefpatchesaredrug-f | 20.507 | 21.5 | 0.99 | — |  |  | 0.0 |
| 64 | latdinUSA | 20.507 | 21.5 | 0.99 | — |  |  | 0.0 |
| 66 | Crystal) | 20.507 | 25.467 | 4.96 | — |  |  | 0.0 |
| 68 | even | 21.207 | 21.8 | 0.59 | — |  |  | 0.7 |
| 70 | HearRelief patches are toe | 21.54 | 26.533 | 4.99 | — |  |  | 0.33 |
| 72 | Forexternaluse.Use and app | 21.54 | 23.4 | 1.86 | — |  |  | 0.0 |
| 74 | FEW traditionalplantextrac | 22.14 | 23.0 | 0.86 | — |  |  | 0.6 |
| 76 | (JapaneseHoneysuckle)Rhel  | 21.973 | 24.0 | 2.03 | — |  |  | -0.17 |
| 78 | HearRelief pa | 22.54 | 23.4 | 0.86 | — |  |  | 0.57 |
| 80 | supportcirculationandhelpq | 22.973 | 24.0 | 1.03 | — |  |  | 0.43 |
| 82 | DIRECTLY | 23.473 | 24.467 | 0.99 | directamente | -307 | 167 | 0.5 |
| 84 | toeasetherinyng | 24.007 | 26.467 | 2.46 | — |  |  | 0.53 |
| 86 | Farmu | 24.473 | 25.4 | 0.93 | — |  |  | 0.47 |
| 88 | Ing Flos (Japal | 25.04 | 26.0 | 0.96 | — |  |  | 0.57 |
| 90 | For external use.Use and a | 25.507 | 26.467 | 0.96 | — |  |  | 0.47 |
| 92 | eear. | 25.507 | 26.467 | 0.96 | — |  |  | 0.0 |
| 94 | Apply totheYonggu foot)and | 25.507 | 26.467 | 0.96 | — |  |  | 0.0 |
| 96 | (Rhubarb Menthee nrneol | 25.507 | 26.467 | 0.96 | — |  |  | 0.0 |
| 98 | Forexternal use.Useand app | 26.307 | 26.533 | 0.23 | — |  |  | 0.8 |
| 100 | Root),AngelicaaDahuricaeRa | 26.107 | 26.533 | 0.43 | — |  |  | -0.2 |
| 102 | Made | 26.307 | 26.533 | 0.23 | — |  |  | 0.2 |
| 104 | SLEEPING | 28.073 | 28.8 | 0.73 | — |  |  | 1.77 |
| 106 | THAT | 29.373 | 29.967 | 0.59 | — |  |  | 1.3 |
| 108 | HearRelief | 30.74 | 36.25 | 5.51 | Hear Relief. | -760 | 3830 | 1.37 |
| 110 | Herbal TinnitusReliefPatch | 30.74 | 36.25 | 5.51 | — |  |  | 0.0 |
| 112 | HEAR | 31.04 | 31.7 | 0.66 | Hear | -460 | -60 | 0.3 |
| 114 | RELIEF | 31.473 | 32.5 | 1.03 | Relief. | -287 | 80 | 0.43 |
| 116 | BELOW | 32.507 | 33.933 | 1.43 | — |  |  | 1.03 |
| 118 | REFUND | 34.54 | 35.5 | 0.96 | — |  |  | 2.03 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-719 y 584-685
# transiciones detectadas con señal clara: 107
# n=107
# onset_ms (pico de cambio - inicio whisper de la palabra): media=5.3 mediana=0.0 min=-67 max=100
# height del pico (px), n=107: media=92.6 min=5 max=100 mediana=100
# width del pico (px), n=107: media=527.0 min=56 max=718 mediana=567
# duracion hasta asentar (ms desde el pico), n=65: media=122.6 min=67 max=233
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | FORTHERINGINGNOONE ELS | 15.5 | 91.5 | 86 | 2 | sin_cara |  |  |  |  |  |
| 2 | HERE'S | 62.2 | 27.2 | 80 | 1 | sin_cara |  |  |  |  |  |
| 4 | coop | 41.8 | 9.6 | 44 | 1 | sin_cara |  |  |  |  |  |
| 6 | MAGNESIUM GLYCINATE | 63.5 | 29.6 | 62 | 2 | sin_cara |  |  |  |  |  |
| 8 | GINKGO BILOBA SUPPLEME | 59.5 | 32.6 | 64 | 2 | sin_cara |  |  |  |  |  |
| 10 | in USA | 66.5 | 5.2 | 40 | 1 | sin_cara |  |  |  |  |  |
| 12 | Melatonin | 16.3 | 7.6 | 30 | 1 | sin_cara |  |  |  |  |  |
| 14 | ZzzQuil | 35.8 | 9.3 | 36 | 1 | sin_cara |  |  |  |  |  |
| 16 | L-Theani | 37.1 | 6.7 | 26 | 1 | sin_cara |  |  |  |  |  |
| 18 | MINT TEA | 52.9 | 10.1 | 30 | 1 | sin_cara |  |  |  |  |  |
| 20 | SleepytimeMint GELESTI | 59.9 | 14.1 | 56 | 1 | sin_cara |  |  |  |  |  |
| 22 | GELESTIAL | 61.7 | 7.8 | 26 | 1 | sin_cara |  |  |  |  |  |
| 24 | NATREC Melatonin | 35.3 | 9.0 | 45 | 1 | sin_cara |  |  |  |  |  |
| 26 | NOTHING | 49.7 | 46.9 | 82 | 1 | sin_cara |  |  |  |  |  |
| 28 | yoqi | 50.7 | 4.3 | 28 | 1 | sin_cara |  |  |  |  |  |
| 30 | TURNS | 56.2 | 30.7 | 80 | 1 | sin_cara |  |  |  |  |  |
| 32 | TINNITUS | 56.4 | 41.5 | 76 | 1 | sin_cara |  |  |  |  |  |
| 34 | BRAIN | 56.3 | 29.3 | 86 | 1 | sin_cara |  |  |  |  |  |
| 36 | AROUND | 73.9 | 49.1 | 102 | 1 | sin_cara |  |  |  |  |  |
| 38 | NERVE | 73.9 | 30.4 | 82 | 1 | sin_cara |  |  |  |  |  |
| 40 | MISFIRING | 73.9 | 60.2 | 102 | 1 | sin_cara |  |  |  |  |  |
| 42 | THROUGH | 49.6 | 43.0 | 80 | 1 | sin_cara |  |  |  |  |  |
| 44 | FIRST | 49.6 | 25.0 | 86 | 1 | sin_cara |  |  |  |  |  |
| 46 | REACHES | 49.6 | 36.9 | 74 | 1 | sin_cara |  |  |  |  |  |
| 48 | AREA | 49.5 | 24.6 | 96 | 1 | sin_cara |  |  |  |  |  |
| 50 | QuietPatch Herbal Tinn | 38.8 | 32.1 | 161 | 1 | sin_cara |  |  |  |  |  |
| 52 | QuietPatch | 36.6 | 34.1 | 162 | 1 | sin_cara |  |  |  |  |  |
| 54 | BEHIND | 60.3 | 30.4 | 68 | 1 | sin_cara |  |  |  |  |  |
| 56 | HearRelief patchesared | 68.7 | 58.0 | 65 | 11 | sin_cara |  |  |  |  |  |
| 58 | consistentlyfor30+days | 79.9 | 26.5 | 111 | 1 | sin_cara |  |  |  |  |  |
| 60 | Crystal) rrelief.com | 96.6 | 16.7 | 90 | 1 | sin_cara |  |  |  |  |  |
| 62 | HearReliefpatchesaredr | 55.8 | 46.5 | 64 | 3 | sin_cara |  |  |  |  |  |
| 64 | latdinUSA | 85.0 | 8.5 | 50 | 1 | sin_cara |  |  |  |  |  |
| 66 | Crystal) | 94.5 | 10.0 | 56 | 1 | sin_cara |  |  |  |  |  |
| 68 | even | 50.5 | 4.1 | 22 | 1 | sin_cara |  |  |  |  |  |
| 70 | HearRelief patches are | 51.9 | 31.3 | 68 | 2 | sin_cara |  |  |  |  |  |
| 72 | Forexternaluse.Use and | 81.4 | 58.5 | 56 | 9 | sin_cara |  |  |  |  |  |
| 74 | FEW traditionalplantex | 52.2 | 47.0 | 93 | 2 | sin_cara |  |  |  |  |  |
| 76 | (JapaneseHoneysuckle)R | 87.5 | 57.5 | 190 | 1 | sin_cara |  |  |  |  |  |
| 78 | HearRelief pa | 52.1 | 14.8 | 62 | 1 | sin_cara |  |  |  |  |  |
| 80 | supportcirculationandh | 54.4 | 54.6 | 148 | 1 | sin_cara |  |  |  |  |  |
| 82 | DIRECTLY | 49.7 | 40.9 | 76 | 1 | sin_cara |  |  |  |  |  |
| 84 | toeasetherinyng | 50.1 | 20.9 | 64 | 1 | sin_cara |  |  |  |  |  |
| 86 | Farmu | 89.9 | 5.7 | 34 | 1 | sin_cara |  |  |  |  |  |
| 88 | Ing Flos (Japal | 86.8 | 9.3 | 35 | 3 | sin_cara |  |  |  |  |  |
| 90 | For external use.Use a | 81.2 | 51.7 | 70 | 8 | sin_cara |  |  |  |  |  |
| 92 | eear. | 75.1 | 7.6 | 44 | 1 | sin_cara |  |  |  |  |  |
| 94 | Apply totheYonggu foot | 78.8 | 26.5 | 47 | 4 | sin_cara |  |  |  |  |  |
| 96 | (Rhubarb Menthee nrneo | 84.7 | 13.1 | 40 | 3 | sin_cara |  |  |  |  |  |
| 98 | Forexternal use.Useand | 79.7 | 61.1 | 50 | 10 | sin_cara |  |  |  |  |  |
| 100 | Root),AngelicaaDahuric | 90.2 | 57.8 | 116 | 2 | sin_cara |  |  |  |  |  |
| 102 | Made | 92.6 | 5.6 | 34 | 1 | sin_cara |  |  |  |  |  |
| 104 | SLEEPING | 60.5 | 39.3 | 72 | 1 | sin_cara |  |  |  |  |  |
| 106 | THAT | 60.6 | 23.5 | 82 | 1 | bajo_el_cuello | 125 | 429 | 262 | 243 | 923 |
| 108 | HearRelief | 26.3 | 23.5 | 58 | 1 | sin_cara |  |  |  |  |  |
| 110 | Herbal TinnitusReliefP | 38.8 | 50.6 | 46 | 1 | sin_cara |  |  |  |  |  |
| 112 | HEAR | 56.0 | 22.8 | 74 | 1 | sin_cara |  |  |  |  |  |
| 114 | RELIEF | 56.0 | 26.5 | 70 | 1 | sin_cara |  |  |  |  |  |
| 116 | BELOW | 56.0 | 26.9 | 74 | 1 | sin_cara |  |  |  |  |  |
| 118 | REFUND | 56.0 | 29.8 | 68 | 1 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «FORTHERINGINGNOONE ELSECANHEAR» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('RubikMonoOne-Regular', 0.349), ('MyanmarSansPro-Regular', 0.232), ('Chenla', 0.129)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.849), ('Yinmar-Regular', 0.055), ('MontserratSubrayada-Bold', 0.035)]`
- estilo_letra: `clara`
- color_letra: `#FFFDFE`
- trazo_rel_alto_letra: `0.111`
- contorno_oscuro_px: `8`
- contorno_color: `#380F21`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#010001', 'desvio': 40.2}`
- mayusculas: `True`

### #20 · «SleepytimeMint GELESTIAL» · t=5.4
![20](recortes/ev20_5.40.png)

- familia_tinta: `[('ZillaSlabHighlight-Bold', 0.434), ('RubikBrokenFax-Regular', 0.143), ('ZillaSlabHighlight-Regular', 0.065)]`
- familia_tal_cual: `[('Redacted-Regular', 0.955), ('ZillaSlabHighlight-Regular', 0.028), ('ZillaSlabHighlight-Bold', 0.009)]`
- estilo_letra: `oscura`
- color_letra: `#555025`
- trazo_rel_alto_letra: `0.132`
- contorno_oscuro_px: `0`
- contorno_color: `#7D6E4B`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#6C4B39', 'desvio': 55.7}`
- mayusculas: `False`

### #42 · «THROUGH» · t=14.4
![42](recortes/ev42_14.40.png)

- familia_tinta: `[('Honk[MORF,SHLN]', 0.847), ('MontserratSubrayada-Bold', 0.123), ('DiplomataSC-Regular', 0.016)]`
- familia_tal_cual: `[('MontserratSubrayada-Bold', 0.548), ('Honk[MORF,SHLN]', 0.396), ('AlegreyaSC-Black', 0.014)]`
- estilo_letra: `oscura`
- color_letra: `#FFFFFF`
- trazo_rel_alto_letra: `0.137`
- contorno_oscuro_px: `8`
- contorno_color: `#0B0806`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#140200', 'desvio': 26.6}`
- mayusculas: `True`
- medida_casa: `no hay cuadro limpio cerca`

### #62 · «HearReliefpatchesaredrug-freeherbalpatcheseg toeasetheringingbuzzngndhingoftiituseven traditionalplantxtractsabsorbgentlythroughthesinto» · t=21.4
![62](recortes/ev62_21.40.png)

- familia_tinta: `[('RubikPixels-Regular', 0.18), ('RubikMaze-Regular', 0.109), ('BioRhymeExpanded-ExtraBold', 0.039)]`
- familia_tal_cual: `[('FlowBlock-Regular', 0.205), ('Redacted-Regular', 0.144), ('Kapakana[wght]', 0.068)]`
- estilo_letra: `oscura`
- color_letra: `#443428`
- trazo_rel_alto_letra: `0.093`
- contorno_oscuro_px: `0`
- contorno_color: `#978777`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#B3A18E', 'desvio': 62.8}`
- mayusculas: `False`
- interlinea_rel: `0.11`
- tamano_renglones: `[0.075, 0.0802, 0.0823]`
- medida_casa: `no hay cuadro limpio cerca`

### #78 · «HearRelief pa» · t=23.4
![78](recortes/ev78_23.40.png)

- familia_tinta: `[('Handjet[ELGR,ELSH,wght]', 0.344), ('PostNoBillsJaffna-SemiBold', 0.096), ('PixelifySans[wght]', 0.078)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.577), ('ZillaSlabHighlight-Regular', 0.239), ('Redacted-Regular', 0.176)]`
- estilo_letra: `oscura`
- color_letra: `#423126`
- trazo_rel_alto_letra: `0.049`
- contorno_oscuro_px: `0`
- contorno_color: `#948476`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#9B8C76', 'desvio': 31.2}`
- mayusculas: `False`
- medida_casa: `no hay cuadro limpio cerca`

### #96 · «(Rhubarb Menthee nrneol» · t=26.4
![96](recortes/ev96_26.40.png)

- familia_tinta: `[('RubikStorm-Regular', 0.255), ('RubikPixels-Regular', 0.03), ('Silkscreen-Regular', 0.023)]`
- familia_tal_cual: `[('KarlaTamilUpright-Regular', 0.139), ('Redacted-Regular', 0.041), ('GothicA1-Light', 0.018)]`
- estilo_letra: `oscura`
- color_letra: `#472F24`
- trazo_rel_alto_letra: `0.097`
- contorno_oscuro_px: `0`
- contorno_color: `#7D6257`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#866A5E', 'desvio': 29.8}`
- mayusculas: `False`
- interlinea_rel: `0.48`
- tamano_renglones: `[0.0354, 0.0333, 0.0302]`
- medida_casa: `no hay cuadro limpio cerca`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | FORTHERINGINGNOONE ELSECAN |  | 3.27 | 1.45 | True | — |  |
| 2 | HERE'S |  | 0.73 | 0.5 | True | — |  |
| 4 | coop |  | 0.59 | 0.5 | True | — |  |
| 6 | MAGNESIUM GLYCINATE | 0.74 | 0.59 | 0.9 | False | — |  |
| 8 | GINKGO BILOBA SUPPLEMENTS |  | 0.53 | 1.15 | False | — |  |
| 10 | in USA |  | 0.53 | 0.5 | True | — |  |
| 12 | Melatonin |  | 1.83 | 0.5 | True | — |  |
| 14 | ZzzQuil |  | 0.86 | 0.5 | True | — |  |
| 16 | L-Theani |  | 1.83 | 0.5 | True | — |  |
| 18 | MINT TEA |  | 1.89 | 0.5 | True | — |  |
| 20 | SleepytimeMint GELESTIAL |  | 1.89 | 1.15 | True | — |  |
| 22 | GELESTIAL |  | 0.86 | 0.5 | True | — |  |
| 24 | NATREC Melatonin |  | 1.73 | 0.75 | True | — |  |
| 26 | NOTHING |  | 0.63 | 0.5 | True | — |  |
| 28 | yoqi |  | 0.59 | 0.5 | True | — |  |
| 30 | TURNS |  | 0.66 | 0.5 | True | — |  |
| 32 | TINNITUS | 1.0 | 0.93 | 0.5 | True | — |  |
| 34 | BRAIN |  | 0.76 | 0.5 | True | — |  |
| 36 | AROUND |  | 0.99 | 0.5 | True | — |  |
| 38 | NERVE | 0.73 | 0.99 | 0.5 | True | — |  |
| 40 | MISFIRING |  | 0.99 | 0.5 | True | — |  |
| 42 | THROUGH |  | 0.89 | 0.5 | True | — |  |
| 44 | FIRST |  | 0.89 | 0.5 | True | — |  |
| 46 | REACHES |  | 0.89 | 0.5 | True | — |  |
| 48 | AREA | 1.0 | 0.56 | 0.5 | True | — |  |
| 50 | QuietPatch Herbal Tinnitus |  | 1.33 | 1.75 | False | — |  |
| 52 | QuietPatch |  | 0.63 | 0.5 | True | — |  |
| 54 | BEHIND |  | 0.99 | 0.5 | True | — |  |
| 56 | HearRelief patchesaredrug- |  | 0.19 | 21.2 | False | — |  |
| 58 | consistentlyfor30+days. |  | 5.49 | 0.95 | True | — |  |
| 60 | Crystal) rrelief.com |  | 6.03 | 0.85 | True | — |  |
| 62 | HearReliefpatchesaredrug-f |  | 0.99 | 6.65 | False | — |  |
| 64 | latdinUSA |  | 0.99 | 0.5 | True | — |  |
| 66 | Crystal) |  | 4.96 | 0.5 | True | — |  |
| 68 | even |  | 0.59 | 0.5 | True | — |  |
| 70 | HearRelief patches are toe |  | 4.99 | 3.3 | True | — |  |
| 72 | Forexternaluse.Use and app |  | 1.86 | 18.95 | False | — |  |
| 74 | FEW traditionalplantextrac |  | 0.86 | 2.15 | False | — |  |
| 76 | (JapaneseHoneysuckle)Rhel  |  | 2.03 | 2.2 | False | — |  |
| 78 | HearRelief pa |  | 0.86 | 0.6 | True | — |  |
| 80 | supportcirculationandhelpq |  | 1.03 | 2.05 | False | — |  |
| 82 | DIRECTLY | 0.6 | 0.99 | 0.5 | True | — |  |
| 84 | toeasetherinyng |  | 2.46 | 0.75 | True | — |  |
| 86 | Farmu |  | 0.93 | 0.5 | True | — |  |
| 88 | Ing Flos (Japal |  | 0.96 | 0.6 | True | — |  |
| 90 | For external use.Use and a |  | 0.96 | 10.8 | False | — |  |
| 92 | eear. |  | 0.96 | 0.5 | True | — |  |
| 94 | Apply totheYonggu foot)and |  | 0.96 | 3.0 | False | — |  |
| 96 | (Rhubarb Menthee nrneol |  | 0.96 | 1.0 | False | — |  |
| 98 | Forexternal use.Useand app |  | 0.23 | 16.65 | False | — |  |
| 100 | Root),AngelicaaDahuricaeRa |  | 0.43 | 3.95 | False | — |  |
| 102 | Made |  | 0.23 | 0.5 | False | — |  |
| 104 | SLEEPING |  | 0.73 | 0.5 | True | — |  |
| 106 | THAT |  | 0.59 | 0.5 | True | — |  |
| 108 | HearRelief | 0.95 | 5.51 | 0.5 | True | — |  |
| 110 | Herbal TinnitusReliefPatch |  | 5.51 | 1.25 | True | — |  |
| 112 | HEAR | 1.0 | 0.66 | 0.5 | True | — |  |
| 114 | RELIEF | 1.0 | 1.03 | 0.5 | True | — |  |
| 116 | BELOW |  | 1.43 | 0.5 | True | — |  |
| 118 | REFUND |  | 0.96 | 0.5 | True | — |  |


## Límites

- se midió una muestra de 60 eventos de 120 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
