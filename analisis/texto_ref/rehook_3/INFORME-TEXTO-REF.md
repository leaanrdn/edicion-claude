# Texto de la referencia · rehook 3.mp4

- duración 33.87 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (58 con curva de entrada medible)
- datos reusados del caché: OCR propio (90 s, CPU); transcripción rehook 3.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 2, 'fundido+pop': 7, 'sube+escala': 1, 'fundido_corto': 11, 'fundido+baja+pop': 7, 'fundido+entra_izq+escala': 2, 'baja+pop': 1, 'fundido+suma_palabras': 2, 'corte': 4, 'fundido+sube+pop': 4, 'fundido+sube+escala': 1, 'escala': 1, 'fundido': 6, 'fundido+escala': 3, 'fundido+baja': 1, 'fundido+baja+escala': 4, 'baja+escala': 1, 'fundido+sube': 1, 'entra_izq+escala': 1}
- **easings**: {'in_cubic': 12, 'in_out_cubic': 3, 'out_cubic': 4, 'in_quad': 4, 'lineal': 9, 'n/a (corte)': 4, 'out_quad': 8, 'back_out': 14}
- **duración de entrada (cuadros)**: mediana 23 · rango 0-27
- **entrada − inicio de la palabra (ms)**: mediana -327 · rango -1560…713
- **relación con la cabeza**: {'sin_cara': 59, 'bajo_el_cuello': 1}
- **y del centro del texto (%)**: mediana 54.5
- **familia (1.ª opción sobre la tinta)**: {'MontserratSubrayada-Bold': 1, 'ReenieBeanie': 1, 'RubikGlitch-Regular': 1, 'Splash-Regular': 1, 'DiplomataSC-Regular': 1, 'Lateef-ExtraLight': 1}
- **lectura insuficiente**: 12
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': True, 'karaoke': None, 'y_centro': 0.571, 'h_letra': 0.0401}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | WHATIDIDN'TKNOW | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 1 | ABOUTRINGINGINEARS | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+pop | 16 |
| 3 | THIS | 0.973 | fundido+pop | 27 | in_cubic (1.876) | 0.19 | 0.831 | -14.0 | -10.0 |  | sale_der+pop | 11 |
| 5 | local coop | 2.073 | sube+escala | 23 | in_out_cubic (0.198) | 1.01 | 0.829 | 20.0 | 8.0 | seco | fundido+sale_der+escala | 20 |
| 7 | MAGNESIUM GLYCINATE | 2.073 | fundido_corto | 23 | out_cubic (0.207) | 0.74 | 1.035 | -8.0 | 0.0 | fundido | fundido | 19 |
| 9 | coop | 2.507 | fundido+baja+pop | 23 | in_quad (0.14) | 0.58 | 1.19 | -30.0 | -4.5 | seco | fundido+escala | 22 |
| 11 | GINKGO | 2.973 | fundido+entra_izq+escala | 27 | lineal (0.25) | 0.18 | 0.183 | 10.0 | -40.0 |  | fundido+sale_abajo+pop | 22 |
| 13 | Mnde in USA | 3.14 | baja+pop | 18 | in_cubic (0.231) | 0.8 | 1.508 | -35.0 | -16.0 | desenfoque | pop | 12 |
| 15 | Melatonin | 3.673 | fundido+suma_palabras | 3 | lineal (0.044) | 0.33 | 0.991 | -1.0 | 2.0 | desenfoque | corte | 0 |
| 17 | NATREC Melatonin | 3.673 | fundido+baja+pop | 19 | in_quad (0.179) | 0.28 | 1.186 | -22.0 | 0.0 | seco | corte | 0 |
| 19 | ZzzQuil | 3.673 | corte | 0 | n/a (corte) (None) | 1.01 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 20 | L-Theanir | 3.673 | corte | 0 | n/a (corte) (None) | 1.04 | 1.0 | 0.0 | 2.0 | seco | corte | 0 |
| 22 | Bedtime | 3.473 | fundido+sube+pop | 20 | in_cubic (0.383) | 0.18 | 1.322 | 31.0 | -8.0 |  | sale_abajo+escala | 2 |
| 24 | Nighty Night' | 3.64 | fundido+sube+escala | 17 | out_quad (0.365) | 0.15 | 0.762 | 27.0 | 0.0 | desenfoque | fundido+sale_abajo+escala | 15 |
| 26 | NOTHING | 4.04 | fundido+baja+pop | 19 | in_cubic (0.237) | 0.37 | 1.578 | -73.0 | 0.0 | seco | fundido+escala | 16 |
| 28 | TIAL | 4.573 | escala | 24 | in_cubic (0.334) | 0.67 | 0.826 | 10.9 | 0.0 | seco | corte | 0 |
| 30 | problem | 5.54 | fundido_corto | 10 | back_out (0.196) | 0.87 | 1.0 | 0.0 | 0.0 | seco | fundido_corto | 6 |
| 32 | TISSUE | 7.973 | fundido+pop | 26 | back_out (0.383) | 0.17 | 1.345 | 2.0 | -2.0 | desenfoque | fundido+sale_abajo+pop | 23 |
| 34 | GETTING | 9.607 | fundido+pop | 23 | lineal (0.98) | 0.47 | 1.143 | 0.0 | -3.0 |  | fundido+sale_izq+pop | 17 |
| 36 | MISFIRING | 10.607 | fundido_corto | 21 | lineal (0.381) | 0.83 | 1.0 | 0.0 | 1.0 | seco | fundido_corto | 23 |
| 38 | GOES | 12.073 | fundido+sube+pop | 24 | in_cubic (0.35) | 0.38 | 1.152 | 130.0 | -10.0 |  | fundido+escala | 24 |
| 39 | FIRST | 13.04 | fundido+sube+pop | 22 | in_quad (0.099) | 0.38 | 1.009 | 139.0 | -2.0 |  | fundido+pop | 19 |
| 41 | NOTHING | 13.973 | fundido+pop | 26 | back_out (0.502) | 0.47 | 1.31 | 1.0 | 0.0 |  | fundido+sale_abajo+escala | 23 |
| 43 | AREA | 15.007 | fundido_corto | 25 | lineal (0.299) | 0.69 | 1.0 | 0.0 | 0.0 |  | fundido+pop | 18 |
| 45 | QuietPatch | 15.84 | fundido_corto | 10 | back_out (0.204) | 0.88 | 1.0 | 0.0 | 0.0 | seco | fundido | 19 |
| 47 | ree-B-12Hr WHAT | 15.54 | fundido | 21 | out_quad (0.178) | 0.41 | 1.017 | 1.0 | -2.0 |  | fundido+sale_arriba+escala | 17 |
| 49 | BEHIND | 17.173 | fundido_corto | 21 | out_cubic (0.25) | 0.84 | 0.971 | -5.0 | -2.0 |  | fundido+escala | 24 |
| 51 | PAPER | 18.007 | fundido+escala | 26 | in_cubic (0.672) | 0.43 | 0.817 | -1.0 | -2.0 |  | fundido+sale_der | 20 |
| 53 | MAGNOLIA | 19.34 | fundido | 16 | out_quad (0.094) | 0.25 | 0.99 | 2.0 | -4.0 |  | sale_izq | 23 |
| 55 | supporcirulationandhelpqth | 18.973 | fundido+escala | 27 | out_cubic (0.144) | 0.35 | 1.015 | -4.0 | 0.0 |  | fundido+sale_arriba+escala | 22 |
| 57 | ApplytotheYongguanpont（cen | 19.273 | fundido_corto | 11 | back_out (0.238) | 0.91 | 1.014 | -8.0 | 0.0 | seco | corte | 0 |
| 58 | FormulatedinUSA Made in Ch | 19.273 | fundido_corto | 11 | back_out (0.241) | 0.88 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_abajo+pop | 13 |
| 60 | arrelief.com | 19.273 | fundido_corto | 10 | back_out (0.216) | 0.92 | 1.022 | 1.0 | 0.0 | seco | fundido | 23 |
| 62 | traditnllantextractsaborbg | 19.573 | fundido+baja+pop | 24 | out_quad (0.132) | 0.17 | 0.754 | -64.4 | 2.0 | seco | fundido+sale_izq | 22 |
| 64 | Crystal) | 19.607 | fundido | 22 | lineal (0.178) | 0.17 | 0.984 | -8.0 | -2.0 | seco | fundido_corto | 17 |
| 66 | HearRelief patchesare toea | 19.973 | fundido+baja+pop | 27 | out_quad (0.243) | 0.26 | 0.416 | -22.0 | 10.0 |  | fundido+pop | 24 |
| 68 | For external use.Use and a | 20.14 | fundido+baja | 21 | in_out_cubic (0.145) | 0.18 | 0.972 | -18.0 | -2.0 |  | fundido+sale_arriba | 23 |
| 70 | Ingredients:XenthiFructus（ | 20.14 | fundido | 21 | lineal (0.21) | 0.16 | 1.028 | -9.1 | 2.2 |  | fundido+sale_arriba+pierde_palabras | 24 |
| 72 | Fthe skinto | 20.473 | fundido+pop | 27 | back_out (2.033) | 0.36 | 0.593 | -2.0 | 8.0 |  | fundido+sale_der+pop | 16 |
| 74 | Madein Ch | 20.54 | fundido+baja+escala | 24 | out_quad (0.154) | 0.17 | 0.887 | -36.0 | -2.0 |  | fundido+pierde_palabras | 20 |
| 76 | OTHER | 20.973 | fundido+pop | 27 | in_cubic (2.387) | 0.17 | 1.414 | 2.0 | 0.0 | seco | fundido+sale_abajo+pop | 16 |
| 77 | supportcirculationandhelpq | 21.007 | fundido+entra_izq+escala | 26 | lineal (0.46) | 0.29 | 0.993 | 4.0 | -19.8 | seco | fundido+sale_arriba+escala | 21 |
| 79 | DIRECTLY | 22.507 | baja+escala | 26 | back_out (0.17) | 0.76 | 0.629 | -69.0 | -16.0 |  | fundido+sale_der+pop | 23 |
| 81 | supportcirculationandhelpq | 22.507 | fundido+baja+pop | 26 | back_out (0.144) | 0.34 | 0.472 | -171.4 | -4.0 |  | fundido+escala | 22 |
| 83 | Root)ngelicaahricaeRadx（An | 22.707 | fundido+baja+escala | 19 | back_out (0.16) | 0.36 | 0.844 | -39.0 | -8.0 |  | fundido | 23 |
| 85 | traditionalplant | 23.007 | fundido+sube+pop | 26 | out_quad (0.417) | 0.4 | 1.234 | 33.2 | -4.0 |  | fundido+escala | 23 |
| 87 | toeasetne | 23.507 | fundido+pop | 26 | out_cubic (0.138) | 0.28 | 0.992 | -1.0 | 0.0 |  | fundido_corto | 17 |
| 89 | perpatch.Thisproduct does  | 23.473 | fundido+baja+escala | 27 | back_out (0.342) | 0.48 | 0.461 | -128.0 | 6.0 |  | fundido_corto | 18 |
| 91 | Root),An Haplocalyc irreli | 23.507 | fundido+baja+escala | 23 | in_out_cubic (0.121) | 0.2 | 0.841 | -40.8 | 0.0 |  | fundido+pierde_palabras | 22 |
| 93 | Forextermal use.Use and ap | 23.973 | fundido+sube | 27 | in_cubic (0.164) | 0.29 | 0.913 | 29.0 | 4.0 |  | fundido+sale_izq | 22 |
| 95 | Ap Le cO | 23.973 | fundido+baja+pop | 27 | in_cubic (0.905) | 0.3 | 1.073 | -15.0 | 0.0 |  | fundido | 21 |
| 96 | STOMACH | 24.64 | fundido_corto | 21 | back_out (0.284) | 0.98 | 0.992 | -1.0 | 0.0 | seco | fundido | 18 |
| 98 | fthesoloof the | 24.607 | fundido | 22 | in_cubic (0.237) | 0.16 | 1.007 | 1.3 | -6.0 |  | fundido_corto | 17 |
| 100 | rrelief.com | 24.507 | fundido+escala | 25 | in_cubic (0.43) | 0.15 | 0.913 | -12.3 | 8.0 |  | corte | 0 |
| 102 | AGAIN | 27.54 | fundido_corto | 25 | lineal (0.255) | 0.81 | 1.011 | 0.0 | 2.0 |  | fundido+escala | 12 |
| 104 | HearRelief | 29.507 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba+pop | 22 |
| 106 | Herbal TinnitusReliefPatch | 29.507 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido | 13 |
| 108 | HEARRELIEF.COM | 29.507 | fundido | 19 | out_quad (0.126) | 0.43 | 1.0 | 0.0 | 0.0 | desenfoque | fundido+sale_abajo+escala | 19 |
| 110 | RELIEF | 29.973 | fundido+suma_palabras | 7 | in_quad (0.22) | 0.32 | 1.0 | 0.0 | -3.0 | seco | fundido | 2 |
| 112 | BELOW | 30.973 | entra_izq+escala | 25 | back_out (0.135) | 0.71 | 0.202 | -2.0 | -27.0 |  | fundido | 17 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | WHATIDIDN'TKNOW | 0.0 | 2.033 | 2.03 | — |  |  |  |
| 1 | ABOUTRINGINGINEARS | 0.0 | 2.233 | 2.23 | — |  |  | 0.0 |
| 3 | THIS | 0.973 | 1.567 | 0.59 | — |  |  | 0.97 |
| 5 | local coop | 2.073 | 3.433 | 1.36 | — |  |  | 1.1 |
| 7 | MAGNESIUM GLYCINATE | 2.073 | 3.333 | 1.26 | magnesio, el | -667 | -27 | 0.0 |
| 9 | coop | 2.507 | 3.433 | 0.93 | — |  |  | 0.43 |
| 11 | GINKGO | 2.973 | 4.0 | 1.03 | ginkgo, | -387 | 300 | 0.47 |
| 13 | Mnde in USA | 3.14 | 3.633 | 0.49 | — |  |  | 0.17 |
| 15 | Melatonin | 3.673 | 5.5 | 1.83 | — |  |  | 0.53 |
| 17 | NATREC Melatonin | 3.673 | 5.5 | 1.83 | — |  |  | 0.0 |
| 19 | ZzzQuil | 3.673 | 4.533 | 0.86 | — |  |  | 0.0 |
| 20 | L-Theanir | 3.673 | 5.5 | 1.83 | — |  |  | 0.0 |
| 22 | Bedtime | 3.473 | 4.533 | 1.06 | — |  |  | -0.2 |
| 24 | Nighty Night' | 3.64 | 6.0 | 2.36 | — |  |  | 0.17 |
| 26 | NOTHING | 4.04 | 5.0 | 0.96 | — |  |  | 0.4 |
| 28 | TIAL | 4.573 | 5.5 | 0.93 | tienda, | 713 | 1300 | 0.53 |
| 30 | problem | 5.54 | 7.9 | 2.36 | problema | -1560 | 800 | 0.97 |
| 32 | TISSUE | 7.973 | 8.967 | 0.99 | tissue | -387 | 327 | 2.43 |
| 34 | GETTING | 9.607 | 10.3 | 0.69 | — |  |  | 1.63 |
| 36 | MISFIRING | 10.607 | 11.467 | 0.86 | — |  |  | 1.0 |
| 38 | GOES | 12.073 | 13.0 | 0.93 | — |  |  | 1.47 |
| 39 | FIRST | 13.04 | 13.967 | 0.93 | — |  |  | 0.97 |
| 41 | NOTHING | 13.973 | 15.0 | 1.03 | — |  |  | 0.93 |
| 43 | AREA | 15.007 | 15.8 | 0.79 | área | -193 | 160 | 1.03 |
| 45 | QuietPatch | 15.84 | 17.4 | 1.56 | — |  |  | 0.83 |
| 47 | ree-B-12Hr WHAT | 15.54 | 17.267 | 1.73 | — |  |  | -0.3 |
| 49 | BEHIND | 17.173 | 18.0 | 0.83 | — |  |  | 1.63 |
| 51 | PAPER | 18.007 | 18.933 | 0.93 | papel | -333 | 333 | 0.83 |
| 53 | MAGNOLIA | 19.34 | 20.0 | 0.66 | Magnolia, | -60 | 80 | 1.33 |
| 55 | supporcirulationandhelpqth | 18.973 | 19.967 | 0.99 | — |  |  | -0.37 |
| 57 | ApplytotheYongguanpont（cen | 19.273 | 19.233 | -0.04 | — |  |  | 0.3 |
| 58 | FormulatedinUSA Made in Ch | 19.273 | 24.167 | 4.89 | — |  |  | 0.0 |
| 60 | arrelief.com | 19.273 | 23.967 | 4.69 | — |  |  | 0.0 |
| 62 | traditnllantextractsaborbg | 19.573 | 20.5 | 0.93 | — |  |  | 0.3 |
| 64 | Crystal) | 19.607 | 25.3 | 5.69 | — |  |  | 0.03 |
| 66 | HearRelief patchesare toea | 19.973 | 23.0 | 3.03 | — |  |  | 0.37 |
| 68 | For external use.Use and a | 20.14 | 23.967 | 3.83 | — |  |  | 0.17 |
| 70 | Ingredients:XenthiFructus（ | 20.14 | 21.0 | 0.86 | — |  |  | 0.0 |
| 72 | Fthe skinto | 20.473 | 21.4 | 0.93 | — |  |  | 0.33 |
| 74 | Madein Ch | 20.54 | 21.367 | 0.83 | — |  |  | 0.07 |
| 76 | OTHER | 20.973 | 21.733 | 0.76 | otros | -327 | 93 | 0.43 |
| 77 | supportcirculationandhelpq | 21.007 | 21.9 | 0.89 | — |  |  | 0.03 |
| 79 | DIRECTLY | 22.507 | 23.467 | 0.96 | directamente | -33 | 367 | 1.5 |
| 81 | supportcirculationandhelpq | 22.507 | 23.933 | 1.43 | — |  |  | 0.0 |
| 83 | Root)ngelicaahricaeRadx（An | 22.707 | 23.467 | 0.76 | — |  |  | 0.2 |
| 85 | traditionalplant | 23.007 | 23.967 | 0.96 | — |  |  | 0.3 |
| 87 | toeasetne | 23.507 | 25.3 | 1.79 | — |  |  | 0.5 |
| 89 | perpatch.Thisproduct does  | 23.473 | 25.3 | 1.83 | — |  |  | -0.03 |
| 91 | Root),An Haplocalyc irreli | 23.507 | 24.467 | 0.96 | — |  |  | 0.03 |
| 93 | Forextermal use.Use and ap | 23.973 | 24.967 | 0.99 | — |  |  | 0.47 |
| 95 | Ap Le cO | 23.973 | 24.967 | 0.99 | — |  |  | 0.0 |
| 96 | STOMACH | 24.64 | 25.3 | 0.66 | estómago. | -280 | -120 | 0.67 |
| 98 | fthesoloof the | 24.607 | 25.3 | 0.69 | — |  |  | -0.03 |
| 100 | rrelief.com | 24.507 | 25.3 | 0.79 | — |  |  | -0.1 |
| 102 | AGAIN | 27.54 | 28.4 | 0.86 | — |  |  | 3.03 |
| 104 | HearRelief | 29.507 | 33.433 | 3.93 | — |  |  | 1.97 |
| 106 | Herbal TinnitusReliefPatch | 29.507 | 33.4 | 3.89 | — |  |  | 0.0 |
| 108 | HEARRELIEF.COM | 29.507 | 33.367 | 3.86 | — |  |  | 0.0 |
| 110 | RELIEF | 29.973 | 31.0 | 1.03 | — |  |  | 0.47 |
| 112 | BELOW | 30.973 | 31.767 | 0.79 | — |  |  | 1.0 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 3-699 y 576-696
# transiciones detectadas con señal clara: 93
# n=93
# onset_ms (pico de cambio - inicio whisper de la palabra): media=11.8 mediana=0.0 min=-67 max=100
# height del pico (px), n=93: media=104.0 min=14 max=119 mediana=119
# width del pico (px), n=93: media=525.4 min=175 max=695 mediana=554
# duracion hasta asentar (ms desde el pico), n=54: media=127.2 min=67 max=300
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | WHATIDIDN'TKNOW | 12.1 | 76.8 | 58 | 1 | sin_cara |  |  |  |  |  |
| 1 | ABOUTRINGINGINEARS | 18.7 | 78.7 | 58 | 1 | sin_cara |  |  |  |  |  |
| 3 | THIS | 63.2 | 18.3 | 76 | 1 | sin_cara |  |  |  |  |  |
| 5 | local coop | 40.6 | 8.5 | 47 | 1 | sin_cara |  |  |  |  |  |
| 7 | MAGNESIUM GLYCINATE | 63.5 | 29.6 | 62 | 2 | sin_cara |  |  |  |  |  |
| 9 | coop | 41.8 | 9.4 | 44 | 1 | sin_cara |  |  |  |  |  |
| 11 | GINKGO | 49.6 | 29.8 | 68 | 1 | sin_cara |  |  |  |  |  |
| 13 | Mnde in USA | 66.6 | 5.8 | 26 | 2 | sin_cara |  |  |  |  |  |
| 15 | Melatonin | 16.3 | 7.6 | 31 | 1 | sin_cara |  |  |  |  |  |
| 17 | NATREC Melatonin | 35.3 | 8.7 | 45 | 1 | sin_cara |  |  |  |  |  |
| 19 | ZzzQuil | 35.8 | 9.3 | 36 | 1 | sin_cara |  |  |  |  |  |
| 20 | L-Theanir | 37.1 | 6.7 | 26 | 1 | sin_cara |  |  |  |  |  |
| 22 | Bedtime | 52.9 | 7.6 | 26 | 1 | sin_cara |  |  |  |  |  |
| 24 | Nighty Night' | 54.7 | 9.0 | 30 | 1 | sin_cara |  |  |  |  |  |
| 26 | NOTHING | 49.6 | 45.7 | 78 | 1 | sin_cara |  |  |  |  |  |
| 28 | TIAL | 61.8 | 3.6 | 22 | 1 | sin_cara |  |  |  |  |  |
| 30 | problem | 66.7 | 38.5 | 134 | 1 | sin_cara |  |  |  |  |  |
| 32 | TISSUE | 73.8 | 33.5 | 96 | 1 | sin_cara |  |  |  |  |  |
| 34 | GETTING | 73.9 | 38.1 | 84 | 1 | sin_cara |  |  |  |  |  |
| 36 | MISFIRING | 73.9 | 47.0 | 84 | 1 | sin_cara |  |  |  |  |  |
| 38 | GOES | 49.8 | 31.5 | 116 | 1 | sin_cara |  |  |  |  |  |
| 39 | FIRST | 49.6 | 22.2 | 76 | 1 | sin_cara |  |  |  |  |  |
| 41 | NOTHING | 49.6 | 40.4 | 80 | 1 | sin_cara |  |  |  |  |  |
| 43 | AREA | 49.6 | 28.1 | 96 | 1 | sin_cara |  |  |  |  |  |
| 45 | QuietPatch | 36.5 | 34.6 | 162 | 1 | sin_cara |  |  |  |  |  |
| 47 | ree-B-12Hr WHAT | 57.1 | 27.0 | 104 | 2 | sin_cara |  |  |  |  |  |
| 49 | BEHIND | 60.4 | 34.4 | 82 | 1 | sin_cara |  |  |  |  |  |
| 51 | PAPER | 60.4 | 30.2 | 94 | 1 | sin_cara |  |  |  |  |  |
| 53 | MAGNOLIA | 49.3 | 45.0 | 90 | 1 | sin_cara |  |  |  |  |  |
| 55 | supporcirulationandhel | 57.0 | 45.4 | 164 | 1 | sin_cara |  |  |  |  |  |
| 57 | ApplytotheYongguanpont | 75.8 | 43.5 | 140 | 2 | sin_cara |  |  |  |  |  |
| 58 | FormulatedinUSA Made i | 90.4 | 13.8 | 47 | 2 | sin_cara |  |  |  |  |  |
| 60 | arrelief.com | 95.9 | 18.3 | 96 | 1 | sin_cara |  |  |  |  |  |
| 62 | traditnllantextractsab | 55.7 | 45.7 | 158 | 1 | sin_cara |  |  |  |  |  |
| 64 | Crystal) | 94.9 | 10.4 | 61 | 1 | sin_cara |  |  |  |  |  |
| 66 | HearRelief patchesare  | 52.2 | 28.2 | 99 | 1 | sin_cara |  |  |  |  |  |
| 68 | For external use.Use a | 81.1 | 60.3 | 64 | 8 | sin_cara |  |  |  |  |  |
| 70 | Ingredients:XenthiFruc | 83.8 | 52.0 | 155 | 2 | sin_cara |  |  |  |  |  |
| 72 | Fthe skinto | 51.2 | 11.1 | 48 | 1 | sin_cara |  |  |  |  |  |
| 74 | Madein Ch | 90.3 | 9.3 | 52 | 1 | sin_cara |  |  |  |  |  |
| 76 | OTHER | 49.7 | 28.9 | 74 | 1 | sin_cara |  |  |  |  |  |
| 77 | supportcirculationandh | 54.3 | 52.4 | 144 | 1 | sin_cara |  |  |  |  |  |
| 79 | DIRECTLY | 49.6 | 40.6 | 74 | 1 | sin_cara |  |  |  |  |  |
| 81 | supportcirculationandh | 53.6 | 43.0 | 72 | 2 | sin_cara |  |  |  |  |  |
| 83 | Root)ngelicaahricaeRad | 89.7 | 59.4 | 121 | 2 | sin_cara |  |  |  |  |  |
| 85 | traditionalplant | 50.3 | 19.8 | 72 | 1 | sin_cara |  |  |  |  |  |
| 87 | toeasetne | 49.9 | 15.0 | 54 | 1 | sin_cara |  |  |  |  |  |
| 89 | perpatch.Thisproduct d | 53.5 | 44.8 | 128 | 1 | sin_cara |  |  |  |  |  |
| 91 | Root),An Haplocalyc ir | 94.2 | 21.9 | 61 | 3 | sin_cara |  |  |  |  |  |
| 93 | Forextermal use.Use an | 77.1 | 68.7 | 62 | 7 | sin_cara |  |  |  |  |  |
| 95 | Ap Le cO | 79.0 | 5.9 | 45 | 3 | sin_cara |  |  |  |  |  |
| 96 | STOMACH | 49.4 | 16.5 | 38 | 1 | sin_cara |  |  |  |  |  |
| 98 | fthesoloof the | 71.4 | 17.4 | 76 | 1 | sin_cara |  |  |  |  |  |
| 100 | rrelief.com | 97.7 | 19.1 | 84 | 1 | sin_cara |  |  |  |  |  |
| 102 | AGAIN | 60.5 | 28.7 | 84 | 1 | bajo_el_cuello | 107 | 413 | 277 | 233 | 907 |
| 104 | HearRelief | 34.5 | 16.6 | 47 | 1 | sin_cara |  |  |  |  |  |
| 106 | Herbal TinnitusReliefP | 42.5 | 34.1 | 42 | 1 | sin_cara |  |  |  |  |  |
| 108 | HEARRELIEF.COM | 13.2 | 78.7 | 66 | 1 | sin_cara |  |  |  |  |  |
| 110 | RELIEF | 58.0 | 25.6 | 60 | 1 | sin_cara |  |  |  |  |  |
| 112 | BELOW | 58.2 | 26.9 | 74 | 1 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «WHATIDIDN'TKNOW» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('MontserratSubrayada-Bold', 0.357), ('AlegreyaSansSC-Bold', 0.153), ('Sarpanch-Bold', 0.136)]`
- familia_tal_cual: `[('MontserratSubrayada-Bold', 0.538), ('DiplomataSC-Regular', 0.374), ('ZillaSlabHighlight-Regular', 0.046)]`
- estilo_letra: `clara`
- color_letra: `#FFFFFF`
- trazo_rel_alto_letra: `0.119`
- contorno_oscuro_px: `8`
- contorno_color: `#040404`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#000000', 'desvio': 1.2}`
- mayusculas: `True`
- medida_casa: `no hay cuadro limpio cerca`

### #19 · «ZzzQuil» · t=4.4
![19](recortes/ev19_4.40.png)

- familia_tinta: `[('ReenieBeanie', 0.188), ('LongCang-Regular', 0.102), ('RubikPixels-Regular', 0.085)]`
- familia_tal_cual: `[('Redacted-Regular', 0.522), ('ZillaSlabHighlight-Bold', 0.237), ('ZillaSlabHighlight-Regular', 0.223)]`
- estilo_letra: `clara`
- color_letra: `#D9C3E1`
- trazo_rel_alto_letra: `0.084`
- contorno_oscuro_px: `7`
- contorno_color: `#806A8A`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#96809E', 'desvio': 44.7}`
- mayusculas: `False`

### #36 · «MISFIRING» · t=11.4
![36](recortes/ev36_11.40.png)

- familia_tinta: `[('RubikGlitch-Regular', 0.573), ('Splash-Regular', 0.135), ('Blaka-Regular', 0.054)]`
- familia_tal_cual: `[('LuckiestGuy-Regular', 0.427), ('SigmarOne-Regular', 0.283), ('HoltwoodOneSC', 0.11)]`
- estilo_letra: `clara`
- color_letra: `#09080C`
- trazo_rel_alto_letra: `0.069`
- contorno_oscuro_px: `0`
- contorno_color: `#ABA9AF`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#C0BFC6', 'desvio': 10.7}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#A19EA5', 'contraste': 2.67, 'oscurece_anillo_1a6px': [-22.0, -5.0, -2.3, 0.0, 0.0, 0.0], 'sombra_corrida_px': [2.8, -3.0], 'alto_tinta_px': 61, 'ancho_tinta_px': 97}`

### #60 · «arrelief.com» · t=19.9
![60](recortes/ev60_19.90.png)

- familia_tinta: `[('Splash-Regular', 0.354), ('RubikMarkerHatch-Regular', 0.04), ('RubikGlitch-Regular', 0.033)]`
- familia_tal_cual: `[('Redacted-Regular', 0.93), ('ZillaSlabHighlight-Regular', 0.038), ('ZillaSlabHighlight-Bold', 0.014)]`
- estilo_letra: `oscura`
- color_letra: `#5E3431`
- trazo_rel_alto_letra: `0.162`
- contorno_oscuro_px: `0`
- contorno_color: `#784F49`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#93685E', 'desvio': 35.1}`
- mayusculas: `False`
- medida_casa: `no hay cuadro limpio cerca`

### #77 · «supportcirculationandhelpquietthenoisefor» · t=21.9
![77](recortes/ev77_21.90.png)

- familia_tinta: `[('DiplomataSC-Regular', 0.383), ('Honk[MORF,SHLN]', 0.215), ('MontserratSubrayada-Bold', 0.155)]`
- familia_tal_cual: `[('DiplomataSC-Regular', 0.484), ('Honk[MORF,SHLN]', 0.156), ('FasterOne-Regular', 0.138)]`
- estilo_letra: `oscura`
- color_letra: `#FFFFFF`
- trazo_rel_alto_letra: `0.073`
- contorno_oscuro_px: `8`
- contorno_color: `#141110`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#17100D', 'desvio': 111.1}`
- mayusculas: `False`
- interlinea_rel: `0.16`
- tamano_renglones: `[0.0417, 0.0427, 0.075, 0.0563, 0.0729]`
- medida_casa: `no hay cuadro limpio cerca`

### #93 · «Forextermal use.Use and application guide: Peelofftheprotectivefilmfromthepatch. the Yongguanpoint(centerof thesoloofthe 8-12hours.Forbestresults,use uctus（CockleburFruit）,Magnoliae Radix EtRhizoma(Rhubarb x(AngelicaRoot）,Menthee» · t=24.9
![93](recortes/ev93_24.90.png)

- familia_tinta: `[('Lateef-ExtraLight', 0.326), ('BeVietnamPro-Light', 0.177), ('MissFajardose-Regular', 0.107)]`
- familia_tal_cual: `[('Redacted-Regular', 0.915), ('ZillaSlabHighlight-Regular', 0.032), ('FlowBlock-Regular', 0.019)]`
- estilo_letra: `oscura`
- color_letra: `#443428`
- trazo_rel_alto_letra: `0.115`
- contorno_oscuro_px: `0`
- contorno_color: `#968375`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#A58E81', 'desvio': 42.8}`
- mayusculas: `False`
- interlinea_rel: `0.16`
- tamano_renglones: `[0.075, 0.076, 0.0823, 0.0531, 0.0594, 0.0219, 0.0177, 0.0688, 0.0323, 0.0187, 0.0562, 0.0167, 0.0187, 0.049, 0.0625, 0.0614, 0.0365, 0.0521, 0.0343, 0.0344]`
- medida_casa: `{'positivo': False, 'color': '#6E594B', 'contraste': 2.11, 'oscurece_anillo_1a6px': [10.0, -7.7, -1.7, 0.0, 0.0, 0.0], 'sombra_corrida_px': [-49.3, -2.3], 'alto_tinta_px': 300, 'ancho_tinta_px': 472}`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | WHATIDIDN'TKNOW |  | 2.03 | 0.7 | True | — |  |
| 1 | ABOUTRINGINGINEARS |  | 2.23 | 0.9 | True | — |  |
| 3 | THIS |  | 0.59 | 0.5 | True | — |  |
| 5 | local coop |  | 1.36 | 0.5 | True | — |  |
| 7 | MAGNESIUM GLYCINATE | 0.6 | 1.26 | 0.9 | True | — |  |
| 9 | coop |  | 0.93 | 0.5 | True | — |  |
| 11 | GINKGO | 1.0 | 1.03 | 0.5 | True | — |  |
| 13 | Mnde in USA |  | 0.49 | 0.5 | False | — |  |
| 15 | Melatonin |  | 1.83 | 0.5 | True | — |  |
| 17 | NATREC Melatonin |  | 1.83 | 0.75 | True | — |  |
| 19 | ZzzQuil |  | 0.86 | 0.5 | True | — |  |
| 20 | L-Theanir |  | 1.83 | 0.5 | True | — |  |
| 22 | Bedtime |  | 1.06 | 0.5 | True | — |  |
| 24 | Nighty Night' |  | 2.36 | 0.55 | True | — |  |
| 26 | NOTHING |  | 0.96 | 0.5 | True | — |  |
| 28 | TIAL | 0.6 | 0.93 | 0.5 | True | — |  |
| 30 | problem | 0.93 | 2.36 | 0.5 | True | — |  |
| 32 | TISSUE | 1.0 | 0.99 | 0.5 | True | — |  |
| 34 | GETTING |  | 0.69 | 0.5 | True | — |  |
| 36 | MISFIRING |  | 0.86 | 0.5 | True | — |  |
| 38 | GOES |  | 0.93 | 0.5 | True | — |  |
| 39 | FIRST |  | 0.93 | 0.5 | True | — |  |
| 41 | NOTHING |  | 1.03 | 0.5 | True | — |  |
| 43 | AREA | 1.0 | 0.79 | 0.5 | True | — |  |
| 45 | QuietPatch |  | 1.56 | 0.5 | True | — |  |
| 47 | ree-B-12Hr WHAT |  | 1.73 | 0.5 | True | — |  |
| 49 | BEHIND |  | 0.83 | 0.5 | True | — |  |
| 51 | PAPER | 0.8 | 0.93 | 0.5 | True | — |  |
| 53 | MAGNOLIA | 1.0 | 0.66 | 0.5 | True | — |  |
| 55 | supporcirulationandhelpqth |  | 0.99 | 1.7 | False | — |  |
| 57 | ApplytotheYongguanpont（cen |  | -0.04 | 4.4 | False | — |  |
| 58 | FormulatedinUSA Made in Ch |  | 4.89 | 1.3 | True | — |  |
| 60 | arrelief.com |  | 4.69 | 0.55 | True | — |  |
| 62 | traditnllantextractsaborbg |  | 0.93 | 1.8 | False | — |  |
| 64 | Crystal) |  | 5.69 | 0.5 | True | — |  |
| 66 | HearRelief patchesare toea |  | 3.03 | 1.95 | True | — |  |
| 68 | For external use.Use and a |  | 3.83 | 18.85 | False | — |  |
| 70 | Ingredients:XenthiFructus（ |  | 0.86 | 4.6 | False | — |  |
| 72 | Fthe skinto |  | 0.93 | 0.5 | True | — |  |
| 74 | Madein Ch |  | 0.83 | 0.5 | True | — |  |
| 76 | OTHER | 0.6 | 0.76 | 0.5 | True | — |  |
| 77 | supportcirculationandhelpq |  | 0.89 | 2.05 | False | — |  |
| 79 | DIRECTLY | 0.6 | 0.96 | 0.5 | True | — |  |
| 81 | supportcirculationandhelpq |  | 1.43 | 3.45 | False | — |  |
| 83 | Root)ngelicaahricaeRadx（An |  | 0.76 | 3.75 | False | — |  |
| 85 | traditionalplant |  | 0.96 | 0.8 | True | — |  |
| 87 | toeasetne |  | 1.79 | 0.5 | True | — |  |
| 89 | perpatch.Thisproduct does  |  | 1.83 | 1.9 | False | — |  |
| 91 | Root),An Haplocalyc irreli |  | 0.96 | 1.25 | False | — |  |
| 93 | Forextermal use.Use and ap |  | 0.99 | 9.95 | False | — |  |
| 95 | Ap Le cO |  | 0.99 | 0.5 | True | — |  |
| 96 | STOMACH | 0.67 | 0.66 | 0.5 | True | — |  |
| 98 | fthesoloof the |  | 0.69 | 0.65 | True | — |  |
| 100 | rrelief.com |  | 0.79 | 0.5 | True | — |  |
| 102 | AGAIN |  | 0.86 | 0.5 | True | — |  |
| 104 | HearRelief |  | 3.93 | 0.5 | True | — |  |
| 106 | Herbal TinnitusReliefPatch |  | 3.89 | 1.25 | True | — |  |
| 108 | HEARRELIEF.COM |  | 3.86 | 0.65 | True | — |  |
| 110 | RELIEF |  | 1.03 | 0.5 | True | — |  |
| 112 | BELOW |  | 0.79 | 0.5 | True | — |  |


## Límites

- se midió una muestra de 60 eventos de 114 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
