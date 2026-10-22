# Texto de la referencia · rehook 1.mp4

- duración 35.23 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (58 con curva de entrada medible)
- datos reusados del caché: OCR propio (92 s, CPU); transcripción rehook 1.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 2, 'fundido+baja+pop': 3, 'fundido+sube+escala': 3, 'fundido': 10, 'fundido+entra_izq+pop': 1, 'corte': 6, 'pop': 3, 'fundido_corto': 8, 'fundido+suma_palabras': 1, 'fundido+pop': 8, 'suma_palabras': 1, 'fundido+baja+escala': 6, 'fundido+sube+pop': 1, 'baja+pop': 1, 'fundido+baja': 3, 'fundido+baja+suma_palabras': 1, 'fundido+entra_izq': 2}
- **easings**: {'lineal': 12, 'out_cubic': 10, 'in_cubic': 7, 'in_out_cubic': 6, 'n/a (corte)': 6, 'back_out': 7, 'out_quad': 7, 'in_quad': 3}
- **duración de entrada (cuadros)**: mediana 24 · rango 0-27
- **entrada − inicio de la palabra (ms)**: mediana -220 · rango -1520…773
- **relación con la cabeza**: {'sin_cara': 59, 'SOBRE_LA_CARA': 1}
- **y del centro del texto (%)**: mediana 58.2
- **familia (1.ª opción sobre la tinta)**: {'SignikaNegativeSC-Bold': 1, 'PaletteMosaic-Regular': 1, 'RubikGlitch-Regular': 1, 'KarlaTamilInclined-Bold': 1, 'Flavors-Regular': 1, 'Unkempt-Bold': 1}
- **lectura insuficiente**: 18
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': True, 'karaoke': None, 'y_centro': 0.572, 'h_letra': 0.0391}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | WHAT FINALLY WORKED | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 1 | FORMYTINNITUS | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 3 | WORKED | 0.473 | fundido+baja+pop | 27 | lineal (0.451) | 0.26 | 0.709 | -52.3 | -32.0 |  | fundido+sale_izq+escala | 21 |
| 5 | FIRST | 2.107 | fundido+sube+escala | 22 | out_cubic (0.389) | 0.52 | 0.388 | 61.9 | -40.3 |  | fundido+sale_abajo+escala | 16 |
| 7 | ocal | 3.607 | fundido | 8 | in_cubic (0.259) | 0.15 | 1.0 | 0.0 | 0.0 | seco | fundido+escala | 20 |
| 9 | TRIED | 3.873 | fundido+entra_izq+pop | 14 | in_out_cubic (0.168) | 0.38 | 1.044 | 5.0 | -17.0 |  | fundido+sale_abajo+pop | 19 |
| 11 | Made in USA 60CAPSULES | 3.873 | corte | 0 | n/a (corte) (None) | 1.04 | 0.989 | 0.0 | 0.0 | seco | sale_abajo+escala | 19 |
| 13 | GINKGO BILOBA SUPPLEMENTS | 4.507 | pop | 11 | in_out_cubic (0.662) | 0.74 | 0.947 | -1.0 | -2.0 | seco | fundido+sale_der+pop | 16 |
| 15 | Non- GMO | 4.507 | fundido_corto | 9 | out_cubic (0.208) | 0.76 | 0.949 | -5.0 | 0.0 | seco | fundido+sale_abajo+pop | 16 |
| 17 | Melatonin | 5.04 | fundido+suma_palabras | 3 | lineal (0.038) | 0.32 | 0.99 | -0.9 | 2.0 | desenfoque | corte | 0 |
| 19 | pure | 5.04 | corte | 0 | n/a (corte) (None) | 1.01 | 1.02 | -2.0 | 0.0 | seco | corte | 0 |
| 21 | SLEEP BLEND | 5.04 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 23 | SHELF | 5.04 | fundido+pop | 25 | out_cubic (0.101) | 0.52 | 1.065 | 9.0 | 4.0 | seco | fundido+pop | 23 |
| 25 | MINT TEA | 5.04 | suma_palabras | 25 | back_out (0.233) | 0.86 | 1.0 | 0.0 | -8.0 | seco | fundido+pop | 21 |
| 27 | Sleepytime Mint CLESTIAL | 5.04 | pop | 20 | out_quad (0.589) | 1.02 | 1.045 | -6.0 | 2.0 | seco | fundido | 21 |
| 29 | NOTHING | 5.473 | fundido+baja+escala | 27 | back_out (0.308) | 0.18 | 0.413 | -59.9 | -0.1 |  | fundido+sale_arriba+escala | 20 |
| 31 | TOUCHEDIT | 6.007 | fundido+sube+escala | 22 | in_cubic (0.183) | 0.48 | 0.933 | 18.4 | -10.0 |  | fundido+pierde_palabras | 19 |
| 33 | TURNS | 6.907 | fundido_corto | 12 | lineal (0.281) | 0.91 | 0.989 | -2.0 | 0.0 | seco | fundido+sale_abajo+escala | 19 |
| 35 | TINNITUS | 6.973 | fundido+baja+escala | 27 | in_out_cubic (0.234) | 0.5 | 0.317 | -65.4 | -42.5 | seco | fundido+escala | 21 |
| 37 | BRAIN | 7.973 | fundido+baja+escala | 27 | in_out_cubic (0.392) | 0.31 | 0.411 | -58.0 | -7.0 | zoom | fundido+sale_abajo+escala | 23 |
| 39 | TISSUE | 9.473 | fundido+pop | 27 | out_cubic (0.335) | 0.15 | 1.321 | 1.0 | -1.0 | seco | fundido+pop | 24 |
| 40 | AUDITORY | 10.14 | fundido+sube+escala | 20 | lineal (0.154) | 0.49 | 0.526 | 57.0 | 16.0 | seco | fundido+sale_abajo+escala | 24 |
| 42 | INFLAMED | 10.973 | fundido | 22 | lineal (0.178) | 0.38 | 1.005 | -3.0 | 0.0 |  | fundido+sale_izq | 23 |
| 44 | SOUND | 12.64 | fundido | 22 | lineal (0.158) | 0.29 | 0.962 | 9.0 | -2.0 | zoom | fundido | 16 |
| 46 | GOES | 13.473 | fundido+sube+pop | 27 | out_quad (0.315) | 0.3 | 1.052 | 123.9 | 5.0 |  | fundido+pop | 24 |
| 48 | FIRST | 14.473 | pop | 27 | in_cubic (1.575) | 0.71 | 1.115 | 1.0 | 11.0 |  | fundido+pop | 21 |
| 50 | NOTHING | 15.507 | fundido+baja+escala | 26 | in_quad (0.228) | 0.15 | 0.308 | -65.0 | -22.0 |  | fundido+pop | 23 |
| 52 | AREA | 16.54 | fundido_corto | 24 | lineal (0.3) | 0.66 | 1.047 | 11.0 | 0.0 |  | fundido+sale_arriba+pop | 13 |
| 54 | QuietPatch | 17.207 | fundido_corto | 19 | back_out (0.222) | 0.87 | 1.0 | 0.0 | 0.0 | seco | fundido | 19 |
| 56 | ree-8-12Hr WORKED | 17.207 | fundido_corto | 20 | out_cubic (0.228) | 0.7 | 1.042 | 11.0 | 2.9 | seco | fundido+sale_abajo+escala | 22 |
| 58 | SKIN | 18.973 | fundido+pop | 25 | back_out (3.631) | 0.59 | 1.034 | 1.0 | 9.0 | seco | fundido+pop | 24 |
| 60 | THERE | 19.973 | baja+pop | 25 | in_cubic (0.246) | 0.66 | 1.131 | -23.0 | -2.0 |  | fundido | 12 |
| 62 | toeasethingingbuzingandhin | 20.64 | fundido+pop | 22 | in_out_cubic (1.076) | 0.37 | 1.056 | -14.0 | 0.0 |  | fundido+sale_arriba+escala | 23 |
| 64 | ApplytotheYongguanpoint（ce | 20.64 | fundido_corto | 22 | back_out (0.253) | 0.92 | 1.023 | -10.0 | 0.0 | seco | fundido+sale_arriba | 23 |
| 66 | Crystal) irrelief.com | 20.64 | fundido_corto | 10 | back_out (0.216) | 0.94 | 1.016 | 2.0 | 0.0 | seco | corte | 0 |
| 68 | toeasetheringbuzngandhing  | 20.973 | fundido+baja | 27 | out_quad (0.151) | 0.23 | 0.917 | -117.0 | -29.0 | seco | fundido | 23 |
| 70 | Fort | 20.973 | fundido | 27 | lineal (0.226) | 0.31 | 0.942 | -7.6 | -1.0 | seco | fundido | 15 |
| 72 | per patch.Thisproductdoes  | 21.507 | fundido+baja | 26 | out_quad (0.142) | 0.23 | 0.952 | -37.0 | -2.0 |  | fundido+sale_arriba | 22 |
| 74 | tinnitus.Seven | 22.007 | fundido+pop | 26 | out_cubic (0.406) | 0.3 | 2.041 | 1.3 | -2.0 |  | pop | 23 |
| 76 | Forexternal use.Useand app | 21.973 | fundido+baja+suma_palabras | 27 | back_out (0.146) | 0.29 | 0.935 | -35.5 | 19.0 |  | fundido+sale_arriba | 23 |
| 78 | (Japanese Honeysuckle)Rhel | 22.473 | fundido | 27 | lineal (0.186) | 0.35 | 0.976 | 1.0 | 7.0 |  | fundido+sale_izq+pierde_palabras | 22 |
| 79 | HearReliefpat | 22.973 | fundido+pop | 25 | in_quad (0.182) | 0.19 | 0.999 | 6.2 | -2.0 |  | fundido+sale_abajo+escala | 22 |
| 81 | HearRelief patches are to  | 23.54 | fundido | 25 | out_quad (0.244) | 0.63 | 1.0 | 0.0 | 4.0 | seco | fundido+sale_arriba+escala | 21 |
| 83 | INTO | 23.973 | fundido+pop | 27 | lineal (0.547) | 0.41 | 1.36 | 1.0 | -8.0 |  | fundido+sale_arriba+pop | 23 |
| 85 | For external use.Use and a | 24.073 | fundido+entra_izq | 24 | in_quad (0.114) | 0.28 | 0.958 | -22.0 | -40.0 |  | fundido+sale_abajo+escala | 23 |
| 87 | TISSUE | 24.607 | fundido+baja+pop | 23 | in_cubic (0.157) | 0.41 | 1.024 | -17.9 | 4.0 |  | fundido+pop | 20 |
| 89 | per patch.This product doe | 24.473 | fundido | 27 | lineal (0.208) | 0.24 | 0.976 | -8.0 | 2.0 |  | fundido_corto | 11 |
| 91 | For extermal use.Useandapp | 24.973 | fundido+baja+escala | 27 | out_cubic (0.314) | 0.32 | 0.878 | -30.0 | 21.0 |  | fundido+sale_abajo+escala | 24 |
| 93 | (Japane Root),An Haplocaly | 24.973 | fundido+baja+pop | 27 | out_cubic (0.212) | 0.28 | 0.965 | -19.0 | 2.0 |  | fundido+sale_arriba+escala | 24 |
| 95 | For extermal use.Use and a | 25.473 | fundido+entra_izq | 27 | out_cubic (0.207) | 0.31 | 0.961 | 13.0 | -20.0 |  | fundido+sale_abajo | 23 |
| 97 | rs.Forbestresults,use Rhiz | 25.473 | fundido | 27 | lineal (0.221) | 0.33 | 0.988 | -11.5 | 4.0 |  | fundido | 23 |
| 99 | Flos(MagnoliaF (Japanese H | 25.54 | fundido+pop | 25 | in_out_cubic (0.69) | 0.18 | 1.049 | 3.5 | 4.0 |  | fundido+escala | 23 |
| 101 | For external use.Useand ap | 26.073 | fundido+baja | 19 | in_cubic (0.544) | 0.18 | 1.002 | -61.0 | 8.0 |  | fundido_corto | 11 |
| 103 | liae | 26.04 | fundido | 22 | in_cubic (0.184) | 0.17 | 1.034 | -1.0 | 0.0 |  | fundido | 3 |
| 105 | AGAIN | 28.907 | fundido | 3 | out_quad (0.124) | 0.58 | 1.017 | -2.8 | -1.1 |  | fundido+pierde_palabras | 19 |
| 107 | TEST | 30.873 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido | 4 |
| 109 | HearRelief | 30.873 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba+pop | 19 |
| 111 | Herbal TinnitusReliefPatch | 30.873 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido | 11 |
| 113 | RELIEF | 31.273 | fundido+baja+escala | 9 | out_cubic (0.246) | 0.16 | 0.382 | -23.0 | 7.0 |  | fundido | 2 |
| 115 | BELOW | 32.573 | fundido_corto | 24 | out_quad (0.229) | 0.73 | 0.982 | -3.0 | 0.0 |  | fundido+sale_abajo+escala | 20 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | WHAT FINALLY WORKED | 0.0 | 3.4 | 3.4 | — |  |  |  |
| 1 | FORMYTINNITUS | 0.0 | 3.4 | 3.4 | tinnitus | -1520 | 1380 | 0.0 |
| 3 | WORKED | 0.473 | 1.467 | 0.99 | — |  |  | 0.47 |
| 5 | FIRST | 2.107 | 2.8 | 0.69 | — |  |  | 1.63 |
| 7 | ocal | 3.607 | 4.467 | 0.86 | — |  |  | 1.5 |
| 9 | TRIED | 3.873 | 4.367 | 0.49 | — |  |  | 0.27 |
| 11 | Made in USA 60CAPSULES | 3.873 | 4.467 | 0.59 | — |  |  | 0.0 |
| 13 | GINKGO BILOBA SUPPLEMENTS | 4.507 | 5.267 | 0.76 | — |  |  | 0.63 |
| 15 | Non- GMO | 4.507 | 5.233 | 0.73 | — |  |  | 0.0 |
| 17 | Melatonin | 5.04 | 6.867 | 1.83 | — |  |  | 0.53 |
| 19 | pure | 5.04 | 6.867 | 1.83 | — |  |  | 0.0 |
| 21 | SLEEP BLEND | 5.04 | 5.9 | 0.86 | — |  |  | 0.0 |
| 23 | SHELF | 5.04 | 5.967 | 0.93 | — |  |  | 0.0 |
| 25 | MINT TEA | 5.04 | 6.933 | 1.89 | — |  |  | 0.0 |
| 27 | Sleepytime Mint CLESTIAL | 5.04 | 6.933 | 1.89 | — |  |  | 0.0 |
| 29 | NOTHING | 5.473 | 6.5 | 1.03 | — |  |  | 0.43 |
| 31 | TOUCHEDIT | 6.007 | 6.867 | 0.86 | — |  |  | 0.53 |
| 33 | TURNS | 6.907 | 7.5 | 0.59 | — |  |  | 0.9 |
| 35 | TINNITUS | 6.973 | 7.9 | 0.93 | tinnitus | -467 | -60 | 0.07 |
| 37 | BRAIN | 7.973 | 8.967 | 0.99 | — |  |  | 1.0 |
| 39 | TISSUE | 9.473 | 10.5 | 1.03 | tissue | -267 | 480 | 1.5 |
| 40 | AUDITORY | 10.14 | 11.0 | 0.86 | auditivo, | -240 | -120 | 0.67 |
| 42 | INFLAMED | 10.973 | 11.967 | 0.99 | inflama | -547 | -13 | 0.83 |
| 44 | SOUND | 12.64 | 13.3 | 0.66 | sonidos. | -200 | 180 | 1.67 |
| 46 | GOES | 13.473 | 14.5 | 1.03 | — |  |  | 0.83 |
| 48 | FIRST | 14.473 | 15.4 | 0.93 | — |  |  | 1.0 |
| 50 | NOTHING | 15.507 | 16.5 | 0.99 | — |  |  | 1.03 |
| 52 | AREA | 16.54 | 17.167 | 0.63 | área | -40 | 167 | 1.03 |
| 54 | QuietPatch | 17.207 | 18.9 | 1.69 | — |  |  | 0.67 |
| 56 | ree-8-12Hr WORKED | 17.207 | 18.933 | 1.73 | — |  |  | 0.0 |
| 58 | SKIN | 18.973 | 20.0 | 1.03 | — |  |  | 1.77 |
| 60 | THERE | 19.973 | 20.6 | 0.63 | — |  |  | 1.0 |
| 62 | toeasethingingbuzingandhin | 20.64 | 23.967 | 3.33 | — |  |  | 0.67 |
| 64 | ApplytotheYongguanpoint（ce | 20.64 | 21.467 | 0.83 | — |  |  | 0.0 |
| 66 | Crystal) irrelief.com | 20.64 | 26.667 | 6.03 | — |  |  | 0.0 |
| 68 | toeasetheringbuzngandhing  | 20.973 | 21.967 | 0.99 | — |  |  | 0.33 |
| 70 | Fort | 20.973 | 21.733 | 0.76 | — |  |  | 0.0 |
| 72 | per patch.Thisproductdoes  | 21.507 | 22.467 | 0.96 | — |  |  | 0.53 |
| 74 | tinnitus.Seven | 22.007 | 23.0 | 0.99 | — |  |  | 0.5 |
| 76 | Forexternal use.Useand app | 21.973 | 24.467 | 2.49 | — |  |  | -0.03 |
| 78 | (Japanese Honeysuckle)Rhel | 22.473 | 24.467 | 1.99 | — |  |  | 0.5 |
| 79 | HearReliefpat | 22.973 | 23.933 | 0.96 | — |  |  | 0.5 |
| 81 | HearRelief patches are to  | 23.54 | 24.467 | 0.93 | — |  |  | 0.57 |
| 83 | INTO | 23.973 | 24.967 | 0.99 | — |  |  | 0.43 |
| 85 | For external use.Use and a | 24.073 | 25.5 | 1.43 | — |  |  | 0.1 |
| 87 | TISSUE | 24.607 | 25.367 | 0.76 | tissue. | -153 | 247 | 0.53 |
| 89 | per patch.This product doe | 24.473 | 26.667 | 2.19 | — |  |  | -0.13 |
| 91 | For extermal use.Useandapp | 24.973 | 26.0 | 1.03 | — |  |  | 0.5 |
| 93 | (Japane Root),An Haplocaly | 24.973 | 26.0 | 1.03 | — |  |  | 0.0 |
| 95 | For extermal use.Use and a | 25.473 | 26.5 | 1.03 | — |  |  | 0.5 |
| 97 | rs.Forbestresults,use Rhiz | 25.473 | 26.5 | 1.03 | — |  |  | 0.0 |
| 99 | Flos(MagnoliaF (Japanese H | 25.54 | 26.5 | 0.96 | — |  |  | 0.07 |
| 101 | For external use.Useand ap | 26.073 | 26.667 | 0.59 | — |  |  | 0.53 |
| 103 | liae | 26.04 | 26.733 | 0.69 | la | 280 | 893 | -0.03 |
| 105 | AGAIN | 28.907 | 29.5 | 0.59 | — |  |  | 2.87 |
| 107 | TEST | 30.873 | 30.833 | -0.04 | test. | 773 | 233 | 1.97 |
| 109 | HearRelief | 30.873 | 34.933 | 4.06 | el relifio. | -367 | 2773 | 0.0 |
| 111 | Herbal TinnitusReliefPatch | 30.873 | 34.767 | 3.89 | — |  |  | 0.0 |
| 113 | RELIEF | 31.273 | 32.367 | 1.09 | relifio. | -147 | 207 | 0.4 |
| 115 | BELOW | 32.573 | 33.5 | 0.93 | — |  |  | 1.3 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-703 y 583-689
# transiciones detectadas con señal clara: 106
# n=106
# onset_ms (pico de cambio - inicio whisper de la palabra): media=10.7 mediana=0.0 min=-67 max=100
# height del pico (px), n=106: media=95.4 min=6 max=105 mediana=105.0
# width del pico (px), n=106: media=513.8 min=63 max=702 mediana=552.5
# duracion hasta asentar (ms desde el pico), n=62: media=139.2 min=67 max=333
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | WHAT FINALLY WORKED | 12.3 | 87.6 | 66 | 1 | sin_cara |  |  |  |  |  |
| 1 | FORMYTINNITUS | 19.2 | 62.6 | 72 | 1 | sin_cara |  |  |  |  |  |
| 3 | WORKED | 59.5 | 29.3 | 66 | 1 | SOBRE_LA_CARA | -20 | 641 | 2 | 362 | 581 |
| 5 | FIRST | 59.5 | 20.9 | 66 | 1 | sin_cara |  |  |  |  |  |
| 7 | ocal | 40.2 | 7.2 | 26 | 1 | sin_cara |  |  |  |  |  |
| 9 | TRIED | 49.7 | 27.4 | 82 | 1 | sin_cara |  |  |  |  |  |
| 11 | Made in USA 60CAPSULES | 69.8 | 15.9 | 38 | 2 | sin_cara |  |  |  |  |  |
| 13 | GINKGO BILOBA SUPPLEME | 59.7 | 32.2 | 64 | 2 | sin_cara |  |  |  |  |  |
| 15 | Non- GMO | 67.3 | 5.5 | 25 | 2 | sin_cara |  |  |  |  |  |
| 17 | Melatonin | 16.3 | 7.6 | 30 | 1 | sin_cara |  |  |  |  |  |
| 19 | pure | 35.6 | 5.9 | 20 | 1 | sin_cara |  |  |  |  |  |
| 21 | SLEEP BLEND | 37.0 | 8.5 | 20 | 1 | sin_cara |  |  |  |  |  |
| 23 | SHELF | 49.6 | 25.7 | 76 | 1 | sin_cara |  |  |  |  |  |
| 25 | MINT TEA | 53.0 | 10.2 | 30 | 1 | sin_cara |  |  |  |  |  |
| 27 | Sleepytime Mint CLESTI | 60.3 | 15.5 | 34 | 2 | sin_cara |  |  |  |  |  |
| 29 | NOTHING | 49.7 | 46.8 | 78 | 1 | sin_cara |  |  |  |  |  |
| 31 | TOUCHEDIT | 49.7 | 51.7 | 82 | 1 | sin_cara |  |  |  |  |  |
| 33 | TURNS | 56.2 | 29.8 | 80 | 1 | sin_cara |  |  |  |  |  |
| 35 | TINNITUS | 56.3 | 37.2 | 74 | 1 | sin_cara |  |  |  |  |  |
| 37 | BRAIN | 56.2 | 25.0 | 72 | 1 | sin_cara |  |  |  |  |  |
| 39 | TISSUE | 73.9 | 32.0 | 88 | 1 | sin_cara |  |  |  |  |  |
| 40 | AUDITORY | 74.0 | 61.1 | 108 | 1 | sin_cara |  |  |  |  |  |
| 42 | INFLAMED | 74.0 | 61.1 | 108 | 1 | sin_cara |  |  |  |  |  |
| 44 | SOUND | 73.8 | 28.5 | 78 | 1 | sin_cara |  |  |  |  |  |
| 46 | GOES | 49.6 | 23.2 | 88 | 1 | sin_cara |  |  |  |  |  |
| 48 | FIRST | 49.6 | 25.4 | 86 | 1 | sin_cara |  |  |  |  |  |
| 50 | NOTHING | 49.6 | 40.7 | 80 | 1 | sin_cara |  |  |  |  |  |
| 52 | AREA | 49.6 | 25.6 | 92 | 1 | sin_cara |  |  |  |  |  |
| 54 | QuietPatch | 36.7 | 34.5 | 162 | 1 | sin_cara |  |  |  |  |  |
| 56 | ree-8-12Hr WORKED | 57.2 | 28.9 | 101 | 2 | sin_cara |  |  |  |  |  |
| 58 | SKIN | 60.4 | 22.2 | 86 | 1 | sin_cara |  |  |  |  |  |
| 60 | THERE | 60.4 | 29.8 | 90 | 1 | sin_cara |  |  |  |  |  |
| 62 | toeasethingingbuzingan | 53.3 | 59.9 | 75 | 2 | sin_cara |  |  |  |  |  |
| 64 | ApplytotheYongguanpoin | 77.0 | 43.7 | 102 | 3 | sin_cara |  |  |  |  |  |
| 66 | Crystal) irrelief.com | 96.6 | 17.6 | 94 | 1 | sin_cara |  |  |  |  |  |
| 68 | toeasetheringbuzngandh | 67.9 | 58.0 | 73 | 9 | sin_cara |  |  |  |  |  |
| 70 | Fort | 85.9 | 3.0 | 22 | 1 | sin_cara |  |  |  |  |  |
| 72 | per patch.Thisproductd | 72.3 | 64.8 | 84 | 9 | sin_cara |  |  |  |  |  |
| 74 | tinnitus.Seven | 50.1 | 15.4 | 60 | 1 | sin_cara |  |  |  |  |  |
| 76 | Forexternal use.Useand | 82.2 | 62.2 | 54 | 10 | sin_cara |  |  |  |  |  |
| 78 | (Japanese Honeysuckle) | 88.2 | 59.5 | 198 | 1 | sin_cara |  |  |  |  |  |
| 79 | HearReliefpat | 51.7 | 16.5 | 68 | 1 | sin_cara |  |  |  |  |  |
| 81 | HearRelief patches are | 52.4 | 39.8 | 48 | 3 | sin_cara |  |  |  |  |  |
| 83 | INTO | 49.7 | 22.0 | 82 | 1 | sin_cara |  |  |  |  |  |
| 85 | For external use.Use a | 78.1 | 62.5 | 67 | 7 | sin_cara |  |  |  |  |  |
| 87 | TISSUE | 49.7 | 30.6 | 74 | 1 | sin_cara |  |  |  |  |  |
| 89 | per patch.This product | 53.4 | 46.4 | 131 | 1 | sin_cara |  |  |  |  |  |
| 91 | For extermal use.Usean | 77.9 | 68.0 | 43 | 11 | sin_cara |  |  |  |  |  |
| 93 | (Japane Root),An Haplo | 92.3 | 14.1 | 37 | 4 | sin_cara |  |  |  |  |  |
| 95 | For extermal use.Use a | 74.5 | 64.8 | 79 | 4 | sin_cara |  |  |  |  |  |
| 97 | rs.Forbestresults,use  | 80.0 | 39.8 | 125 | 2 | sin_cara |  |  |  |  |  |
| 99 | Flos(MagnoliaF (Japane | 91.8 | 29.1 | 51 | 6 | sin_cara |  |  |  |  |  |
| 101 | For external use.Usean | 81.1 | 60.7 | 48 | 12 | sin_cara |  |  |  |  |  |
| 103 | liae | 78.4 | 4.6 | 30 | 1 | sin_cara |  |  |  |  |  |
| 105 | AGAIN | 60.5 | 28.5 | 80 | 1 | sin_cara |  |  |  |  |  |
| 107 | TEST | 60.6 | 21.3 | 88 | 1 | sin_cara |  |  |  |  |  |
| 109 | HearRelief | 34.6 | 16.8 | 45 | 1 | sin_cara |  |  |  |  |  |
| 111 | Herbal TinnitusReliefP | 42.6 | 33.9 | 40 | 1 | sin_cara |  |  |  |  |  |
| 113 | RELIEF | 58.1 | 25.2 | 56 | 1 | sin_cara |  |  |  |  |  |
| 115 | BELOW | 58.2 | 26.9 | 74 | 1 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «WHAT FINALLY WORKED» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('SignikaNegativeSC-Bold', 0.924), ('AlegreyaSansSC-ExtraBold', 0.052), ('AlegreyaSansSC-Bold', 0.016)]`
- familia_tal_cual: `[('MontserratSubrayada-Bold', 0.893), ('DiplomataSC-Regular', 0.096), ('MontserratSubrayada-Regular', 0.007)]`
- estilo_letra: `clara`
- color_letra: `#FFFFFF`
- trazo_rel_alto_letra: `0.117`
- contorno_oscuro_px: `8`
- contorno_color: `#060506`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#000000', 'desvio': 1.2}`
- mayusculas: `True`
- medida_casa: `no hay cuadro limpio cerca`

### #17 · «Melatonin» · t=5.9
![17](recortes/ev17_5.90.png)

- familia_tinta: `[('PaletteMosaic-Regular', 0.215), ('Content-Bold', 0.086), ('FlowBlock-Regular', 0.08)]`
- familia_tal_cual: `[('Redacted-Regular', 0.962), ('ZillaSlabHighlight-Regular', 0.018), ('ZillaSlabHighlight-Bold', 0.015)]`
- estilo_letra: `oscura`
- color_letra: `#423544`
- trazo_rel_alto_letra: `0.125`
- contorno_oscuro_px: `0`
- contorno_color: `#7D727B`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#776B76', 'desvio': 46.1}`
- mayusculas: `False`

### #39 · «TISSUE» · t=10.4
![39](recortes/ev39_10.40.png)

- familia_tinta: `[('RubikGlitch-Regular', 0.457), ('Blaka-Regular', 0.189), ('BlakaInk-Regular', 0.184)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.562), ('ZillaSlabHighlight-Regular', 0.078), ('StalinistOne-Regular', 0.064)]`
- estilo_letra: `clara`
- color_letra: `#FDFCFF`
- trazo_rel_alto_letra: `0.109`
- contorno_oscuro_px: `8`
- contorno_color: `#5B5753`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#724831', 'desvio': 75.7}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#C2A59A', 'contraste': 2.29, 'oscurece_anillo_1a6px': [0.0, 3.7, 5.7, 14.3, 31.3, 6.0], 'sombra_corrida_px': [-2.6, -0.5], 'alto_tinta_px': 60, 'ancho_tinta_px': 243}`

### #64 · «ApplytotheYongguanpoint（centerofthe soloofthe Ingredients:XenthiFructus（CockeburFruitMagnolie FlosMagnoliFlower）Lnicerelponicalos» · t=21.4
![64](recortes/ev64_21.40.png)

- familia_tinta: `[('KarlaTamilInclined-Bold', 0.149), ('GothicA1-Light', 0.028), ('IMFeFCit28P', 0.024)]`
- familia_tal_cual: `[('Redacted-Regular', 0.715), ('FlowCircular-Regular', 0.061), ('FlowRounded-Regular', 0.056)]`
- estilo_letra: `oscura`
- color_letra: `#514030`
- trazo_rel_alto_letra: `0.037`
- contorno_oscuro_px: `0`
- contorno_color: `#9F8C7B`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#B2A08A', 'desvio': 40.6}`
- mayusculas: `False`
- interlinea_rel: `0.22`
- tamano_renglones: `[0.0865, 0.0677, 0.0719, 0.0896, 0.0479, 0.0105, 0.0802, 0.0104, 0.0084]`
- medida_casa: `no hay cuadro limpio cerca`

### #79 · «HearReliefpat» · t=23.9
![79](recortes/ev79_23.90.png)

- familia_tinta: `[('Flavors-Regular', 0.3), ('Handjet[ELGR,ELSH,wght]', 0.229), ('PostNoBillsJaffna-SemiBold', 0.13)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.434), ('ZillaSlabHighlight-Regular', 0.431), ('Redacted-Regular', 0.13)]`
- estilo_letra: `oscura`
- color_letra: `#413024`
- trazo_rel_alto_letra: `0.046`
- contorno_oscuro_px: `0`
- contorno_color: `#948576`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#978A75', 'desvio': 30.8}`
- mayusculas: `False`
- medida_casa: `no hay cuadro limpio cerca`

### #95 · «For extermal use.Use and application guide: Peeloff theprotectivefilmfromthepatch. ouanpoint(centerof the soloof the ockleburFruit),Magnoliae» · t=26.4
![95](recortes/ev95_26.40.png)

- familia_tinta: `[('Unkempt-Bold', 0.104), ('HindMadurai-Light', 0.099), ('Lateef-ExtraLight', 0.098)]`
- familia_tal_cual: `[('Redacted-Regular', 0.648), ('ZillaSlabHighlight-Regular', 0.209), ('FlowBlock-Regular', 0.051)]`
- estilo_letra: `oscura`
- color_letra: `#45372B`
- trazo_rel_alto_letra: `0.111`
- contorno_oscuro_px: `0`
- contorno_color: `#9E8B7D`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#AD9A86', 'desvio': 38.4}`
- mayusculas: `False`
- interlinea_rel: `0.09`
- tamano_renglones: `[0.074, 0.075, 0.0688, 0.0396, 0.0531, 0.0323, 0.0125, 0.0145, 0.0292, 0.0583, 0.0302, 0.0437, 0.0323, 0.0156]`
- medida_casa: `no hay cuadro limpio cerca`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | WHAT FINALLY WORKED |  | 3.4 | 0.85 | True | — |  |
| 1 | FORMYTINNITUS | 0.76 | 3.4 | 0.65 | True | — |  |
| 3 | WORKED |  | 0.99 | 0.5 | True | — |  |
| 5 | FIRST |  | 0.69 | 0.5 | True | — |  |
| 7 | ocal |  | 0.86 | 0.5 | True | — |  |
| 9 | TRIED |  | 0.49 | 0.5 | False | — |  |
| 11 | Made in USA 60CAPSULES |  | 0.59 | 0.85 | False | — |  |
| 13 | GINKGO BILOBA SUPPLEMENTS |  | 0.76 | 1.15 | False | — |  |
| 15 | Non- GMO |  | 0.73 | 0.5 | True | — |  |
| 17 | Melatonin |  | 1.83 | 0.5 | True | — |  |
| 19 | pure |  | 1.83 | 0.5 | True | — |  |
| 21 | SLEEP BLEND |  | 0.86 | 0.5 | True | — |  |
| 23 | SHELF |  | 0.93 | 0.5 | True | — |  |
| 25 | MINT TEA |  | 1.89 | 0.5 | True | — |  |
| 27 | Sleepytime Mint CLESTIAL |  | 1.89 | 1.1 | True | — |  |
| 29 | NOTHING |  | 1.03 | 0.5 | True | — |  |
| 31 | TOUCHEDIT |  | 0.86 | 0.5 | True | — |  |
| 33 | TURNS |  | 0.59 | 0.5 | True | — |  |
| 35 | TINNITUS | 1.0 | 0.93 | 0.5 | True | — |  |
| 37 | BRAIN |  | 0.99 | 0.5 | True | — |  |
| 39 | TISSUE | 1.0 | 1.03 | 0.5 | True | — |  |
| 40 | AUDITORY | 0.75 | 0.86 | 0.5 | True | — |  |
| 42 | INFLAMED | 0.8 | 0.99 | 0.5 | True | — |  |
| 44 | SOUND | 0.67 | 0.66 | 0.5 | True | — |  |
| 46 | GOES |  | 1.03 | 0.5 | True | — |  |
| 48 | FIRST |  | 0.93 | 0.5 | True | — |  |
| 50 | NOTHING |  | 0.99 | 0.5 | True | — |  |
| 52 | AREA | 1.0 | 0.63 | 0.5 | True | — |  |
| 54 | QuietPatch |  | 1.69 | 0.5 | True | — |  |
| 56 | ree-8-12Hr WORKED |  | 1.73 | 0.55 | True | — |  |
| 58 | SKIN |  | 1.03 | 0.5 | True | — |  |
| 60 | THERE |  | 0.63 | 0.5 | True | — |  |
| 62 | toeasethingingbuzingandhin |  | 3.33 | 4.2 | False | — |  |
| 64 | ApplytotheYongguanpoint（ce |  | 0.83 | 6.1 | False | — |  |
| 66 | Crystal) irrelief.com |  | 6.03 | 0.9 | True | — |  |
| 68 | toeasetheringbuzngandhing  |  | 0.99 | 15.95 | False | — |  |
| 70 | Fort |  | 0.76 | 0.5 | True | — |  |
| 72 | per patch.Thisproductdoes  |  | 0.96 | 17.85 | False | — |  |
| 74 | tinnitus.Seven |  | 0.99 | 0.65 | True | — |  |
| 76 | Forexternal use.Useand app |  | 2.49 | 20.95 | False | — |  |
| 78 | (Japanese Honeysuckle)Rhel |  | 1.99 | 2.2 | False | — |  |
| 79 | HearReliefpat |  | 0.96 | 0.65 | True | — |  |
| 81 | HearRelief patches are to  |  | 0.93 | 3.6 | False | — |  |
| 83 | INTO |  | 0.99 | 0.5 | True | — |  |
| 85 | For external use.Use and a |  | 1.43 | 13.35 | False | — |  |
| 87 | TISSUE | 1.0 | 0.76 | 0.5 | True | — |  |
| 89 | per patch.This product doe |  | 2.19 | 1.9 | True | — |  |
| 91 | For extermal use.Useandapp |  | 1.03 | 15.9 | False | — |  |
| 93 | (Japane Root),An Haplocaly |  | 1.03 | 1.4 | False | — |  |
| 95 | For extermal use.Use and a |  | 1.03 | 6.15 | False | — |  |
| 97 | rs.Forbestresults,use Rhiz |  | 1.03 | 1.65 | False | — |  |
| 99 | Flos(MagnoliaF (Japanese H |  | 0.96 | 4.4 | False | — |  |
| 101 | For external use.Useand ap |  | 0.59 | 19.05 | False | — |  |
| 103 | liae | 0.67 | 0.69 | 0.5 | True | — |  |
| 105 | AGAIN |  | 0.59 | 0.5 | True | — |  |
| 107 | TEST | 1.0 | -0.04 | 0.5 | False | — |  |
| 109 | HearRelief | 0.6 | 4.06 | 0.5 | True | — |  |
| 111 | Herbal TinnitusReliefPatch |  | 3.89 | 1.25 | True | — |  |
| 113 | RELIEF | 0.77 | 1.09 | 0.5 | True | — |  |
| 115 | BELOW |  | 0.93 | 0.5 | True | — |  |


## Límites

- se midió una muestra de 60 eventos de 117 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
