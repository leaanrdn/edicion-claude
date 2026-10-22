# Texto de la referencia · f5.mp4

- duración 59.77 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (59 con curva de entrada medible)
- datos reusados del caché: OCR de d34d504b435a0d1a\_analisis\_work_sin_gemini\f5\ocr_denso.json; transcripción f5.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 1, 'fundido+baja+escala': 3, 'fundido+sube+escala': 4, 'fundido+entra_izq': 1, 'fundido+pop': 3, 'pop': 6, 'fundido': 7, 'fundido+entra_der+escala': 2, 'sube+escala': 3, 'fundido_corto': 5, 'sube+pop': 2, 'fundido+suma_palabras': 1, 'entra_der+pop': 1, 'baja+escala': 2, 'corte': 6, 'escala': 2, 'fundido+baja+pop': 2, 'fundido+escala': 2, 'fundido+entra_izq+pop': 2, 'fundido+sube+pop': 3, 'fundido+entra_der+pop': 1, 'baja': 1}
- **easings**: {'in_cubic': 13, 'back_out': 13, 'out_quad': 8, 'out_cubic': 8, 'in_quad': 3, 'lineal': 4, 'n/a (corte)': 6, 'in_out_cubic': 4}
- **duración de entrada (cuadros)**: mediana 15 · rango 0-25
- **entrada − inicio de la palabra (ms)**: mediana -47 · rango -1440…247
- **relación con la cabeza**: {'sin_cara': 6, 'sobre_el_cuello': 8, 'bajo_el_cuello': 5, 'arriba_de_la_cabeza': 29, 'SOBRE_LA_CARA': 12}
- **y del centro del texto (%)**: mediana 57.5
- **familia (1.ª opción sobre la tinta)**: {'Inconsolata-SemiExpandedRegular': 1, 'ZillaSlabHighlight-Bold': 1, 'PaletteMosaic-Regular': 1, 'Codystar-Regular': 1, 'RubikIso-Regular': 1, 'Codystar-Light': 1}
- **lectura insuficiente**: 22
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.575, 'h_letra': 0.0399}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | gzumbidoconstanteen | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido | 21 |
| 1 | elofdo? | 1.273 | fundido+baja+escala | 8 | in_cubic (0.372) | 0.49 | 0.797 | -48.0 | 10.0 |  | fundido | 8 |
| 3 | 30dias | 2.14 | fundido+sube+escala | 20 | back_out (0.269) | 0.15 | 0.583 | 62.0 | 0.0 |  | fundido | 17 |
| 4 | Tinicalm | 2.04 | fundido+entra_izq | 23 | out_quad (0.08) | 0.21 | 0.903 | 9.4 | -24.0 |  | fundido_corto | 6 |
| 6 | delaspersonas | 3.573 | fundido+pop | 23 | out_quad (0.223) | 0.54 | 1.0 | 0.0 | -6.0 | seco | sale_abajo+pop | 12 |
| 7 | culpana sus | 4.14 | fundido+sube+escala | 22 | back_out (0.161) | 0.53 | 0.58 | 69.0 | -34.0 |  | pop | 19 |
| 9 | comunesesperandoun | 5.673 | pop | 21 | in_cubic (2.041) | 0.94 | 1.112 | 6.2 | 0.0 | seco | fundido+sale_abajo+pop | 22 |
| 10 | pero el verdadero | 7.307 | fundido | 3 | in_cubic (0.146) | 0.15 | 0.994 | -1.0 | 0.0 | seco | sale_arriba+escala | 10 |
| 12 | entumandibula | 9.073 | fundido+entra_der+escala | 24 | in_cubic (0.303) | 0.49 | 0.994 | 15.0 | 158.0 | desenfoque | sale_abajo+escala | 13 |
| 13 | sipasasel | 9.773 | fundido+baja+escala | 14 | out_cubic (0.145) | 0.17 | 0.669 | -62.0 | -8.0 |  | fundido+sale_arriba+escala | 21 |
| 15 | dientesporel | 11.173 | sube+escala | 19 | in_quad (0.163) | 0.67 | 0.634 | 64.0 | 0.0 | seco | sale_der | 13 |
| 16 | estres | 11.773 | fundido+baja+escala | 18 | in_cubic (0.119) | 0.58 | 0.838 | -48.3 | 0.0 | seco | fundido+sale_arriba+escala | 12 |
| 18 | todaesa tension | 13.007 | fundido_corto | 7 | back_out (0.182) | 0.93 | 0.996 | 1.4 | 0.0 | seco | sale_abajo+escala | 19 |
| 19 | muscularcontinua | 13.873 | pop | 15 | back_out (0.219) | 0.86 | 0.996 | -0.4 | 0.0 | seco | fundido+pop | 21 |
| 21 | zonadelnervio | 16.107 | sube+pop | 23 | in_quad (0.315) | 0.91 | 0.711 | 37.0 | 36.0 | seco | sale_der+pop | 20 |
| 22 | auditivo | 16.94 | pop | 13 | back_out (0.233) | 1.0 | 0.998 | -0.0 | 0.0 | seco | fundido+pop | 20 |
| 24 | allado de | 18.34 | fundido+suma_palabras | 13 | out_quad (0.264) | 0.64 | 0.92 | 8.0 | -5.0 | seco | fundido+pierde_palabras | 13 |
| 25 | tumandibula | 18.773 | fundido | 18 | lineal (0.158) | 0.32 | 0.964 | -8.0 | 8.7 | seco | fundido+sale_abajo+escala | 14 |
| 27 | yfaltade | 19.907 | pop | 12 | in_cubic (0.426) | 0.94 | 1.057 | 11.9 | -2.9 | zoom | fundido+pop | 16 |
| 28 | oxigenoeslo | 20.407 | entra_der+pop | 14 | out_quad (0.269) | 0.84 | 1.056 | 9.1 | 23.0 | seco | fundido+sale_der+escala | 18 |
| 30 | pitidoconstante | 21.573 | baja+escala | 18 | back_out (0.168) | 0.89 | 0.394 | -57.0 | 2.0 | seco | fundido_corto | 13 |
| 31 | taparel ruido | 22.44 | corte | 0 | n/a (corte) (None) | 0.94 | 0.995 | -1.0 | 0.0 | seco | sale_izq+pop | 11 |
| 33 | desinflamaelnervio | 23.773 | pop | 4 | back_out (0.128) | 0.99 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 34 | Tinicalm | 24.807 | fundido_corto | 16 | back_out (0.225) | 0.94 | 1.012 | -12.0 | -4.0 | seco | fundido | 14 |
| 36 | Dolor de | 24.807 | fundido_corto | 13 | back_out (0.235) | 1.01 | 1.041 | 3.0 | 0.0 | seco | corte | 0 |
| 37 | la soluciondefinitiva | 25.34 | sube+escala | 12 | in_cubic (0.161) | 0.89 | 0.304 | 71.0 | 0.0 |  | fundido+sale_abajo+escala | 15 |
| 39 | sonlosparches | 26.207 | fundido+entra_der+escala | 7 | in_cubic (0.495) | 0.45 | 0.178 | 6.0 | 35.7 | seco | corte | 2 |
| 40 | transdermicos tinicalm de | 27.107 | escala | 21 | out_cubic (0.226) | 0.9 | 0.883 | 12.0 | 14.0 | seco | fundido_corto | 13 |
| 42 | floravance | 28.673 | fundido+baja+pop | 19 | in_cubic (0.225) | 0.58 | 0.566 | -25.0 | -14.0 | seco | sale_der+pop | 13 |
| 43 | adiferencia | 29.173 | fundido+pop | 19 | out_quad (0.229) | 0.44 | 1.069 | 1.0 | -5.8 | seco | pop | 17 |
| 45 | quesedestruyen | 30.44 | baja+escala | 11 | out_cubic (0.132) | 0.92 | 0.368 | -60.0 | 0.0 | seco | sale_der+escala | 11 |
| 46 | enelestomago | 31.24 | fundido+sube+escala | 17 | in_cubic (0.383) | 0.41 | 0.645 | 116.0 | 36.0 | seco | fundido | 17 |
| 48 | parche va pegado | 32.107 | escala | 16 | lineal (0.221) | 0.89 | 0.865 | 1.0 | 0.0 | seco | fundido_corto | 10 |
| 49 | exactamente sobrela | 33.407 | fundido_corto | 13 | back_out (0.218) | 0.91 | 0.906 | -1.0 | 2.0 | seco | fundido_corto | 5 |
| 51 | detrasdela | 35.073 | fundido+pop | 19 | out_cubic (0.139) | 0.47 | 1.025 | -14.0 | 4.0 | seco | sale_abajo+pop | 18 |
| 52 | oreja | 35.907 | fundido | 12 | lineal (0.232) | 0.48 | 0.995 | -1.0 | 0.0 | seco | fundido+sale_abajo+escala | 12 |
| 54 | Ginkgo | 37.207 | fundido+escala | 18 | out_quad (0.186) | 0.51 | 1.005 | -5.0 | -14.0 | seco | sale_der+escala | 10 |
| 55 | vinpocetinamagnesioy | 38.173 | fundido+baja+pop | 20 | in_out_cubic (0.126) | 0.23 | 1.106 | -149.0 | -2.0 |  | fundido+sale_izq+escala | 15 |
| 57 | formadirectay | 41.107 | fundido+entra_izq+pop | 23 | in_quad (0.147) | 0.51 | 1.078 | 18.0 | -45.2 | seco | sale_arriba+escala | 16 |
| 58 | continuadurante12 | 41.84 | fundido_corto | 8 | back_out (0.187) | 0.91 | 0.994 | -1.0 | 0.0 | seco | fundido | 12 |
| 60 | la tension | 43.54 | fundido+entra_izq+pop | 24 | in_out_cubic (0.215) | 0.18 | 0.96 | 15.0 | -22.0 |  | fundido+pop | 18 |
| 61 | neuromuscular | 44.34 | sube+pop | 15 | in_cubic (0.551) | 1.0 | 2.074 | 39.8 | -2.0 | seco | corte | 0 |
| 63 | nervio auditivodesde | 45.94 | pop | 13 | back_out (4.58) | 0.99 | 0.956 | -10.0 | 6.0 | seco | sale_arriba+escala | 23 |
| 64 | laraiz | 47.007 | fundido | 10 | lineal (0.24) | 0.53 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_der+pop | 12 |
| 66 | lamananaen | 48.54 | fundido+sube+pop | 24 | out_cubic (0.21) | 0.41 | 0.674 | 96.3 | 40.0 | seco | fundido+escala | 15 |
| 67 | completo silencio | 49.073 | fundido+escala | 24 | out_quad (0.257) | 0.63 | 1.005 | -1.0 | -12.0 |  | fundido+sale_arriba+escala | 20 |
| 69 | DNEONNVINY | 49.773 | fundido+sube+escala | 9 | out_cubic (0.135) | 0.22 | 0.297 | 94.0 | -2.0 |  | fundido+sale_arriba+escala | 10 |
| 70 | byilorovonce | 49.973 | fundido | 19 | out_cubic (0.378) | 0.61 | 1.016 | 0.0 | -2.0 |  | fundido+pop | 7 |
| 72 | tpflcrovancs | 50.973 | fundido+sube+pop | 25 | back_out (0.134) | 0.45 | 0.787 | 36.0 | 0.0 |  | fundido_corto | 10 |
| 73 | uoruvunce | 52.14 | fundido+entra_der+pop | 6 | out_cubic (0.19) | 0.15 | 1.086 | 1.0 | 22.0 |  | fundido+pop | 21 |
| 75 | sien30 | 52.607 | fundido | 18 | out_quad (0.266) | 0.64 | 0.994 | 1.0 | 2.0 | seco | sale_arriba | 7 |
| 76 | diaselzumbido | 53.207 | sube+escala | 17 | in_out_cubic (0.153) | 0.92 | 0.58 | 73.0 | 4.0 |  | sale_arriba+escala | 16 |
| 78 | Tinicalm | 54.807 | corte | 0 | n/a (corte) (None) | 0.95 | 1.0 | 0.0 | 0.0 | seco | fundido | 17 |
| 79 | byFloravance | 54.807 | corte | 0 | n/a (corte) (None) | 0.94 | 1.015 | 0.0 | 0.0 | seco | fundido_corto | 18 |
| 81 | 12Piezas | 54.807 | corte | 0 | n/a (corte) (None) | 0.95 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba+escala | 21 |
| 82 | Perdida Auditiva | 54.607 | fundido+sube+pop | 12 | in_out_cubic (0.159) | 0.15 | 1.54 | 63.1 | 32.0 |  | fundido+sale_abajo+pop | 22 |
| 84 | centavosinpreguntas | 55.873 | baja | 7 | in_cubic (0.146) | 0.93 | 0.923 | -16.0 | 0.0 | seco | corte | 1 |
| 85 | Recupera silencio | 56.84 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 87 | byEoeuvorre | 56.607 | fundido | 7 | in_cubic (0.278) | 0.16 | 1.0 | 0.0 | 0.0 |  | no se aísla la letra (color) |  |
| 88 | Hazclicen el boton deMASIN | 56.807 | corte | 1 | n/a (corte) (None) | 0.35 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_abajo+pop | 5 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | gzumbidoconstanteen | 0.0 | 1.5 | 1.5 | ¿Zumbido constante | 0 | 580 |  |
| 1 | elofdo? | 1.273 | 1.5 | 0.23 | el oído? | 153 | 20 | 1.27 |
| 3 | 30dias | 2.14 | 2.967 | 0.83 | 30 días. | -180 | 7 | 0.87 |
| 4 | Tinicalm | 2.04 | 2.967 | 0.93 | — |  |  | -0.1 |
| 6 | delaspersonas | 3.573 | 4.1 | 0.53 | las personas | -187 | -100 | 1.53 |
| 7 | culpana sus | 4.14 | 4.833 | 0.69 | culpan a sus | -60 | 33 | 0.57 |
| 9 | comunesesperandoun | 5.673 | 6.933 | 1.26 | comunes esperando | -347 | 93 | 1.53 |
| 10 | pero el verdadero | 7.307 | 8.167 | 0.86 | Pero el verdadero | -233 | -13 | 1.63 |
| 12 | entumandibula | 9.073 | 9.767 | 0.69 | tu mandíbula. | -107 | -13 | 1.77 |
| 13 | sipasasel | 9.773 | 10.433 | 0.66 | Si pasas | -147 | 33 | 0.7 |
| 15 | dientesporel | 11.173 | 11.733 | 0.56 | dientes por | -27 | 93 | 1.4 |
| 16 | estres | 11.773 | 12.133 | 0.36 | estrés, | -127 | -27 | 0.6 |
| 18 | todaesa tension | 13.007 | 13.833 | 0.83 | Toda esa tensión | -133 | 113 | 1.23 |
| 19 | muscularcontinua | 13.873 | 14.467 | 0.59 | muscular continua | 153 | -93 | 0.87 |
| 21 | zonadelnervio | 16.107 | 16.9 | 0.79 | del nervio | -273 | 60 | 2.23 |
| 22 | auditivo | 16.94 | 17.4 | 0.46 | auditivo | 100 | -20 | 0.83 |
| 24 | allado de | 18.34 | 18.733 | 0.39 | al lado de | 200 | 153 | 1.4 |
| 25 | tumandibula | 18.773 | 19.2 | 0.43 | tu mandíbula. | 193 | -20 | 0.43 |
| 27 | yfaltade | 19.907 | 20.367 | 0.46 | falta de | -153 | -53 | 1.13 |
| 28 | oxigenoeslo | 20.407 | 20.967 | 0.56 | oxígeno es | -13 | 147 | 0.5 |
| 30 | pitidoconstante | 21.573 | 22.4 | 0.83 | pitido constante. | 33 | 0 | 1.17 |
| 31 | taparel ruido | 22.44 | 23.167 | 0.73 | Tapar el ruido | -140 | 7 | 0.87 |
| 33 | desinflamaelnervio | 23.773 | 24.767 | 0.99 | desinflama el | -47 | 227 | 1.33 |
| 34 | Tinicalm | 24.807 | 26.267 | 1.46 | — |  |  | 1.03 |
| 36 | Dolor de | 24.807 | 24.767 | -0.04 | — |  |  | 0.0 |
| 37 | la soluciondefinitiva | 25.34 | 26.267 | 0.93 | la solución definitiva | 40 | -113 | 0.53 |
| 39 | sonlosparches | 26.207 | 27.067 | 0.86 | los parches | -353 | -93 | 0.87 |
| 40 | transdermicos tinicalm de | 27.107 | 28.633 | 1.53 | transdérmicos Tinicalm de | -53 | -27 | 0.9 |
| 42 | floravance | 28.673 | 29.133 | 0.46 | Floravans. | 13 | -7 | 1.57 |
| 43 | adiferencia | 29.173 | 29.767 | 0.59 | A diferencia | 33 | 7 | 0.5 |
| 45 | quesedestruyen | 30.44 | 31.2 | 0.76 | se destruyen | -80 | 140 | 1.27 |
| 46 | enelestomago | 31.24 | 31.767 | 0.53 | el estómago, | 0 | -93 | 0.8 |
| 48 | parche va pegado | 32.107 | 33.367 | 1.26 | parche va pegado | -113 | 207 | 0.87 |
| 49 | exactamente sobrela | 33.407 | 34.167 | 0.76 | exactamente sobre la | 247 | -113 | 1.3 |
| 51 | detrasdela | 35.073 | 35.867 | 0.79 | detrás de | -187 | 27 | 1.67 |
| 52 | oreja | 35.907 | 36.267 | 0.36 | oreja. | -33 | -113 | 0.83 |
| 54 | Ginkgo | 37.207 | 37.567 | 0.36 | Hinko, | 27 | -93 | 1.3 |
| 55 | vinpocetinamagnesioy | 38.173 | 40.267 | 2.09 | Bimpositina, Magnesio | -187 | 467 | 0.97 |
| 57 | formadirectay | 41.107 | 41.8 | 0.69 | forma directa | 67 | 180 | 2.93 |
| 58 | continuadurante12 | 41.84 | 43.0 | 1.16 | continua durante | -40 | 600 | 0.73 |
| 60 | la tension | 43.54 | 44.3 | 0.76 | la tensión | -380 | -40 | 1.7 |
| 61 | neuromuscular | 44.34 | 45.033 | 0.69 | neuromuscular | 0 | 33 | 0.8 |
| 63 | nervio auditivodesde | 45.94 | 46.967 | 1.03 | nervio auditivo desde | -40 | 87 | 1.6 |
| 64 | laraiz | 47.007 | 47.367 | 0.36 | la raíz. | 127 | -33 | 1.07 |
| 66 | lamananaen | 48.54 | 49.267 | 0.73 | la mañana | 60 | 447 | 1.53 |
| 67 | completo silencio | 49.073 | 49.933 | 0.86 | completo silencio. | -47 | 73 | 0.53 |
| 69 | DNEONNVINY | 49.773 | 50.033 | 0.26 | — |  |  | 0.7 |
| 70 | byilorovonce | 49.973 | 50.433 | 0.46 | — |  |  | 0.2 |
| 72 | tpflcrovancs | 50.973 | 51.533 | 0.56 | — |  |  | 1.0 |
| 73 | uoruvunce | 52.14 | 52.433 | 0.29 | — |  |  | 1.17 |
| 75 | sien30 | 52.607 | 53.167 | 0.56 | Si en | -173 | 127 | 0.47 |
| 76 | diaselzumbido | 53.207 | 54.267 | 1.06 | el zumbido | -333 | 227 | 0.6 |
| 78 | Tinicalm | 54.807 | 56.8 | 1.99 | — |  |  | 1.6 |
| 79 | byFloravance | 54.807 | 56.8 | 1.99 | — |  |  | 0.0 |
| 81 | 12Piezas | 54.807 | 56.4 | 1.59 | — |  |  | 0.0 |
| 82 | Perdida Auditiva | 54.607 | 56.433 | 1.83 | — |  |  | -0.2 |
| 84 | centavosinpreguntas | 55.873 | 56.8 | 0.93 | sin preguntas. | -227 | 40 | 1.27 |
| 85 | Recupera silencio | 56.84 | 59.25 | 2.41 | recupera tu | -1440 | 450 | 0.97 |
| 87 | byEoeuvorre | 56.607 | 59.25 | 2.64 | — |  |  | -0.23 |
| 88 | Hazclicen el boton deMASIN | 56.807 | 59.3 | 2.49 | — |  |  | 0.2 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-359 y 2-583
# transiciones detectadas con señal clara: 189
# n=189
# onset_ms (pico de cambio - inicio whisper de la palabra): media=9.3 mediana=0.0 min=-67 max=100
# height del pico (px), n=189: media=383.4 min=35 max=580 mediana=387
# width del pico (px), n=189: media=288.1 min=95 max=358 mediana=302
# duracion hasta asentar (ms desde el pico), n=151: media=121.0 min=67 max=333
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | gzumbidoconstanteen | 57.6 | 77.6 | 84 | 1 | sin_cara |  |  |  |  |  |
| 1 | elofdo? | 57.4 | 25.8 | 75 | 1 | sobre_el_cuello | 0 | 410 | 292 | 277 | 849 |
| 3 | 30dias | 57.4 | 22.8 | 81 | 1 | sobre_el_cuello | 0 | 423 | 273 | 300 | 825 |
| 4 | Tinicalm | 64.9 | 17.2 | 69 | 1 | bajo_el_cuello | 117 | 423 | 273 | 300 | 825 |
| 6 | delaspersonas | 57.7 | 51.9 | 84 | 1 | arriba_de_la_cabeza | 17 | 152 | 749 | 1166 | 417 |
| 7 | culpana sus | 57.6 | 40.6 | 69 | 1 | arriba_de_la_cabeza | 27 | 154 | 747 | 1167 | 420 |
| 9 | comunesesperandoun | 57.7 | 77.5 | 66 | 1 | arriba_de_la_cabeza | 25 | 151 | 747 | 1165 | 419 |
| 10 | pero el verdadero | 57.5 | 59.7 | 81 | 1 | SOBRE_LA_CARA | -18 | 247 | 353 | 358 | 642 |
| 12 | entumandibula | 57.4 | 51.9 | 69 | 1 | arriba_de_la_cabeza | 22 | 158 | 757 | 1159 | 449 |
| 13 | sipasasel | 57.5 | 33.6 | 72 | 1 | arriba_de_la_cabeza | 15 | 154 | 751 | 1155 | 445 |
| 15 | dientesporel | 57.6 | 45.6 | 81 | 1 | arriba_de_la_cabeza | 21 | 152 | 752 | 1167 | 423 |
| 16 | estres | 57.3 | 21.7 | 78 | 1 | arriba_de_la_cabeza | 16 | 144 | 762 | 1156 | 438 |
| 18 | todaesa tension | 57.5 | 54.6 | 67 | 1 | arriba_de_la_cabeza | 13 | 144 | 769 | 1150 | 445 |
| 19 | muscularcontinua | 57.6 | 60.6 | 63 | 1 | arriba_de_la_cabeza | 29 | 157 | 757 | 1166 | 441 |
| 21 | zonadelnervio | 57.4 | 50.3 | 75 | 1 | arriba_de_la_cabeza | 28 | 157 | 757 | 1168 | 426 |
| 22 | auditivo | 57.5 | 27.8 | 78 | 1 | arriba_de_la_cabeza | 20 | 153 | 751 | 1163 | 414 |
| 24 | allado de | 57.5 | 32.5 | 72 | 1 | arriba_de_la_cabeza | 41 | 158 | 758 | 1181 | 419 |
| 25 | tumandibula | 57.4 | 43.6 | 69 | 1 | arriba_de_la_cabeza | 12 | 165 | 747 | 1149 | 445 |
| 27 | yfaltade | 57.5 | 31.4 | 90 | 1 | arriba_de_la_cabeza | 18 | 152 | 759 | 1167 | 435 |
| 28 | oxigenoeslo | 57.7 | 43.3 | 78 | 1 | arriba_de_la_cabeza | 32 | 154 | 753 | 1178 | 412 |
| 30 | pitidoconstante | 57.5 | 54.2 | 72 | 1 | arriba_de_la_cabeza | 12 | 153 | 751 | 1152 | 435 |
| 31 | taparel ruido | 57.6 | 43.9 | 78 | 1 | SOBRE_LA_CARA | -66 | 581 | 202 | 762 | 687 |
| 33 | desinflamaelnervio | 57.5 | 65.8 | 67 | 1 | SOBRE_LA_CARA | -53 | 584 | 199 | 757 | 697 |
| 34 | Tinicalm | 64.7 | 35.6 | 120 | 1 | sobre_el_cuello | 0 | 242 | 317 | 270 | 589 |
| 36 | Dolor de | 89.1 | 8.3 | 30 | 1 | bajo_el_cuello | 364 | 242 | 317 | 270 | 589 |
| 37 | la soluciondefinitiva | 57.5 | 66.9 | 72 | 1 | SOBRE_LA_CARA | -29 | 249 | 317 | 289 | 603 |
| 39 | sonlosparches | 57.6 | 51.5 | 77 | 1 | SOBRE_LA_CARA | -77 | 463 | 219 | 556 | 609 |
| 40 | transdermicos tinicalm | 57.6 | 75.3 | 89 | 2 | SOBRE_LA_CARA | -155 | 507 | 185 | 548 | 578 |
| 42 | floravance | 57.6 | 36.7 | 81 | 1 | arriba_de_la_cabeza | 19 | 152 | 752 | 1165 | 423 |
| 43 | adiferencia | 57.4 | 38.9 | 75 | 1 | arriba_de_la_cabeza | 21 | 154 | 759 | 1161 | 428 |
| 45 | quesedestruyen | 57.7 | 57.5 | 78 | 1 | arriba_de_la_cabeza | 23 | 155 | 763 | 1169 | 440 |
| 46 | enelestomago | 57.6 | 51.1 | 87 | 1 | SOBRE_LA_CARA | -87 | 587 | 140 | 519 | 515 |
| 48 | parche va pegado | 57.7 | 59.9 | 78 | 1 | SOBRE_LA_CARA | -78 | 574 | 119 | 493 | 470 |
| 49 | exactamente sobrela | 57.5 | 71.8 | 71 | 1 | SOBRE_LA_CARA | -71 | 555 | 119 | 459 | 529 |
| 51 | detrasdela | 57.5 | 38.6 | 72 | 1 | SOBRE_LA_CARA | -72 | 536 | 138 | 440 | 549 |
| 52 | oreja | 57.7 | 18.9 | 96 | 1 | arriba_de_la_cabeza | 8 | 152 | 746 | 1163 | 411 |
| 54 | Ginkgo | 57.5 | 25.3 | 102 | 1 | arriba_de_la_cabeza | 12 | 158 | 748 | 1167 | 420 |
| 55 | vinpocetinamagnesioy | 57.6 | 78.5 | 85 | 1 | arriba_de_la_cabeza | 19 | 155 | 749 | 1168 | 420 |
| 57 | formadirectay | 57.5 | 50.8 | 84 | 1 | sin_cara |  |  |  |  |  |
| 58 | continuadurante12 | 57.5 | 64.4 | 72 | 1 | sin_cara |  |  |  |  |  |
| 60 | la tension | 57.3 | 32.8 | 78 | 1 | arriba_de_la_cabeza | 32 | 155 | 755 | 1172 | 414 |
| 61 | neuromuscular | 57.5 | 50.4 | 68 | 1 | arriba_de_la_cabeza | 26 | 154 | 753 | 1165 | 418 |
| 63 | nervio auditivodesde | 57.5 | 72.0 | 72 | 1 | arriba_de_la_cabeza | 14 | 151 | 757 | 1154 | 420 |
| 64 | laraiz | 57.3 | 21.4 | 90 | 1 | SOBRE_LA_CARA | -64 | 456 | 353 | 840 | 723 |
| 66 | lamananaen | 57.4 | 44.2 | 75 | 1 | SOBRE_LA_CARA | -34 | 427 | 426 | 776 | 733 |
| 67 | completo silencio | 57.5 | 58.6 | 78 | 1 | arriba_de_la_cabeza | 26 | 155 | 748 | 1169 | 404 |
| 69 | DNEONNVINY | 69.3 | 18.6 | 39 | 1 | sobre_el_cuello | 0 | 261 | 317 | 362 | 520 |
| 70 | byilorovonce | 65.1 | 15.8 | 33 | 1 | sobre_el_cuello | 0 | 271 | 312 | 383 | 527 |
| 72 | tpflcrovancs | 63.6 | 15.0 | 42 | 1 | sobre_el_cuello | 0 | 269 | 322 | 383 | 532 |
| 73 | uoruvunce | 63.0 | 15.3 | 27 | 1 | sobre_el_cuello | 0 | 255 | 352 | 387 | 516 |
| 75 | sien30 | 57.4 | 24.2 | 87 | 1 | bajo_el_cuello | 96 | 438 | 375 | 411 | 957 |
| 76 | diaselzumbido | 57.4 | 51.0 | 75 | 1 | bajo_el_cuello | 58 | 471 | 339 | 457 | 913 |
| 78 | Tinicalm | 33.4 | 52.0 | 159 | 1 | arriba_de_la_cabeza | 105 | 406 | 435 | 825 | 623 |
| 79 | byFloravance | 38.3 | 25.8 | 48 | 1 | arriba_de_la_cabeza | 66 | 406 | 435 | 825 | 623 |
| 81 | 12Piezas | 63.7 | 13.9 | 48 | 1 | sobre_el_cuello | 0 | 406 | 435 | 825 | 623 |
| 82 | Perdida Auditiva | 71.5 | 11.7 | 38 | 2 | bajo_el_cuello | 38 | 406 | 435 | 825 | 623 |
| 84 | centavosinpreguntas | 57.7 | 74.2 | 78 | 1 | arriba_de_la_cabeza | 7 | 152 | 756 | 1153 | 434 |
| 85 | Recupera silencio | 26.1 | 73.9 | 264 | 2 | sin_cara |  |  |  |  |  |
| 87 | byEoeuvorre | 45.9 | 12.2 | 33 | 1 | sin_cara |  |  |  |  |  |
| 88 | Hazclicen el boton deM | 58.9 | 49.2 | 57 | 2 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «gzumbidoconstanteen» · t=0.9
![0](recortes/ev00_0.90.png)

- familia_tinta: `[('Inconsolata-SemiExpandedRegular', 0.512), ('Inconsolata-SemiExpanded', 0.101), ('Inconsolata-ExtraExpandedRegular', 0.066)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.708), ('Brawler-Bold', 0.054), ('Sarabun-SemiBold', 0.034)]`
- estilo_letra: `clara`
- color_letra: `#FFFCF2`
- trazo_rel_alto_letra: `0.069`
- contorno_oscuro_px: `8`
- contorno_color: `#1C0F0F`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#8E4A2B', 'desvio': 33.1}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#D48455', 'contraste': 1.15, 'oscurece_anillo_1a6px': [-11.7, 0.8, 1.2, 0.7, 0.3, 0.0], 'sombra_corrida_px': [-9.1, 0.9], 'alto_tinta_px': 40, 'ancho_tinta_px': 238}`

### #15 · «dientesporel» · t=11.9
![15](recortes/ev15_11.90.png)

- familia_tinta: `[('ZillaSlabHighlight-Bold', 0.548), ('ZillaSlabHighlight-Regular', 0.355), ('ChakraPetch-Medium', 0.022)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.687), ('ZillaSlabHighlight-Bold', 0.204), ('Redacted-Regular', 0.107)]`
- estilo_letra: `oscura`
- color_letra: `#352A29`
- trazo_rel_alto_letra: `0.51`
- contorno_oscuro_px: `0`
- contorno_color: `#976042`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#5A3934', 'desvio': 33.7}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#583B3B', 'contraste': 2.29, 'oscurece_anillo_1a6px': [-17.7, -5.0, 0.2, 0.0, 0.0, 0.0], 'sombra_corrida_px': [-6.1, 0.4], 'alto_tinta_px': 24, 'ancho_tinta_px': 44}`

### #30 · «pitidoconstante» · t=22.4
![30](recortes/ev30_22.40.png)

- familia_tinta: `[('PaletteMosaic-Regular', 0.684), ('LibreBarcode128Text-Regular', 0.117), ('Phetsarath-Bold', 0.085)]`
- familia_tal_cual: `[('K2D-SemiBold', 0.14), ('BM-HANNA', 0.133), ('K2D-Medium', 0.128)]`
- estilo_letra: `clara`
- color_letra: `#F3EAE0`
- trazo_rel_alto_letra: `0.096`
- contorno_oscuro_px: `8`
- contorno_color: `#342728`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#EA8E71', 'desvio': 50.7}`
- mayusculas: `False`

### #43 · «adiferencia» · t=29.9
![43](recortes/ev43_29.90.png)

- familia_tinta: `[('Codystar-Regular', 0.549), ('Codystar-Light', 0.308), ('Macondo-Regular', 0.017)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.572), ('ZillaSlabHighlight-Bold', 0.1), ('KulimPark-SemiBold', 0.059)]`
- estilo_letra: `clara`
- color_letra: `#FFFFE8`
- trazo_rel_alto_letra: `0.077`
- contorno_oscuro_px: `8`
- contorno_color: `#241C1C`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#D2B743', 'desvio': 44.9}`
- mayusculas: `False`
- medida_casa: `{'positivo': False, 'color': '#DDDA69', 'contraste': 1.51, 'oscurece_anillo_1a6px': [0.0, -0.7, 0.0, 0.0, 0.0, 0.0], 'sombra_corrida_px': None, 'alto_tinta_px': 18, 'ancho_tinta_px': 30}`

### #60 · «la tension» · t=44.4
![60](recortes/ev60_44.40.png)

- familia_tinta: `[('RubikIso-Regular', 0.336), ('PostNoBillsColombo-Bold', 0.097), ('TurretRoad-Bold', 0.094)]`
- familia_tal_cual: `[('BungeeInline-Regular', 0.219), ('ZillaSlabHighlight-Regular', 0.102), ('BM-HANNA', 0.087)]`
- estilo_letra: `oscura`
- color_letra: `#0D0900`
- trazo_rel_alto_letra: `0.108`
- contorno_oscuro_px: `0`
- contorno_color: `#909C52`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#7F6F58', 'desvio': 13.2}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#B4BC39', 'contraste': 4.23, 'oscurece_anillo_1a6px': [14.3, 33.3, 2.0, 1.0, 1.0, 0.3], 'sombra_corrida_px': [-1.5, 2.2], 'alto_tinta_px': 25, 'ancho_tinta_px': 128}`

### #73 · «uoruvunce» · t=52.4
![73](recortes/ev73_52.40.png)

- familia_tinta: `[('Codystar-Light', 0.715), ('Codystar-Regular', 0.229), ('Niramit-SemiBold', 0.003)]`
- familia_tal_cual: `[('Redacted-Regular', 0.485), ('ZillaSlabHighlight-Regular', 0.404), ('ZillaSlabHighlight-Bold', 0.087)]`
- estilo_letra: `oscura`
- color_letra: `#0D5F77`
- trazo_rel_alto_letra: `0.212`
- contorno_oscuro_px: `0`
- contorno_color: `#2A8BA4`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#4A9AAF', 'desvio': 35.9}`
- mayusculas: `False`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | gzumbidoconstanteen | 0.89 | 1.5 | 0.95 | True | — |  |
| 1 | elofdo? | 0.77 | 0.23 | 0.5 | False | — |  |
| 3 | 30dias | 0.92 | 0.83 | 0.5 | True | — |  |
| 4 | Tinicalm |  | 0.93 | 0.5 | True | — |  |
| 6 | delaspersonas | 0.88 | 0.53 | 0.65 | False | — |  |
| 7 | culpana sus | 0.96 | 0.69 | 0.5 | True | culpana | #E2FA2F |
| 9 | comunesesperandoun | 0.91 | 1.26 | 0.9 | True | — |  |
| 10 | pero el verdadero | 1.0 | 0.86 | 0.75 | True | verdadero | #E3F43E |
| 12 | entumandibula | 0.88 | 0.69 | 0.65 | True | — |  |
| 13 | sipasasel | 0.82 | 0.66 | 0.5 | True | — |  |
| 15 | dientesporel | 0.87 | 0.56 | 0.6 | False | — |  |
| 16 | estres | 1.0 | 0.36 | 0.5 | False | — |  |
| 18 | todaesa tension | 0.97 | 0.83 | 0.7 | True | — |  |
| 19 | muscularcontinua | 0.97 | 0.59 | 0.8 | False | — |  |
| 21 | zonadelnervio | 0.78 | 0.79 | 0.65 | True | — |  |
| 22 | auditivo | 1.0 | 0.46 | 0.5 | False | — |  |
| 24 | allado de | 0.95 | 0.39 | 0.5 | False | — |  |
| 25 | tumandibula | 0.96 | 0.43 | 0.55 | False | — |  |
| 27 | yfaltade | 0.88 | 0.46 | 0.5 | False | — |  |
| 28 | oxigenoeslo | 0.86 | 0.56 | 0.55 | True | — |  |
| 30 | pitidoconstante | 0.97 | 0.83 | 0.75 | True | — |  |
| 31 | taparel ruido | 0.96 | 0.73 | 0.6 | True | — |  |
| 33 | desinflamaelnervio | 0.77 | 0.99 | 0.9 | True | — |  |
| 34 | Tinicalm |  | 1.46 | 0.5 | True | — |  |
| 36 | Dolor de |  | -0.04 | 0.5 | False | — |  |
| 37 | la soluciondefinitiva | 0.98 | 0.93 | 1.0 | False | soluciondefinitiva | #CFDE54 |
| 39 | sonlosparches | 0.83 | 0.86 | 0.65 | True | — |  |
| 40 | transdermicos tinicalm de | 1.0 | 1.53 | 1.15 | True | — |  |
| 42 | floravance | 0.84 | 0.46 | 0.5 | False | — |  |
| 43 | adiferencia | 0.96 | 0.59 | 0.55 | True | — |  |
| 45 | quesedestruyen | 0.85 | 0.76 | 0.7 | True | — |  |
| 46 | enelestomago | 0.87 | 0.53 | 0.6 | False | — |  |
| 48 | parche va pegado | 1.0 | 1.26 | 0.7 | True | — |  |
| 49 | exactamente sobrela | 0.97 | 0.76 | 0.9 | False | sobrela | #C7D649 |
| 51 | detrasdela | 0.84 | 0.79 | 0.5 | True | — |  |
| 52 | oreja | 1.0 | 0.36 | 0.5 | False | — |  |
| 54 | Ginkgo | 0.73 | 0.36 | 0.5 | False | — |  |
| 55 | vinpocetinamagnesioy | 0.75 | 2.09 | 1.0 | True | — |  |
| 57 | formadirectay | 0.92 | 0.69 | 0.65 | True | — |  |
| 58 | continuadurante12 | 0.91 | 1.16 | 0.75 | True | — |  |
| 60 | la tension | 1.0 | 0.76 | 0.5 | True | — |  |
| 61 | neuromuscular | 1.0 | 0.69 | 0.65 | True | — |  |
| 63 | nervio auditivodesde | 0.98 | 1.03 | 0.95 | True | — |  |
| 64 | laraiz | 0.92 | 0.36 | 0.5 | False | — |  |
| 66 | lamananaen | 0.84 | 0.73 | 0.5 | True | — |  |
| 67 | completo silencio | 1.0 | 0.86 | 0.8 | True | — |  |
| 69 | DNEONNVINY |  | 0.26 | 0.5 | False | — |  |
| 70 | byilorovonce |  | 0.46 | 0.6 | False | — |  |
| 72 | tpflcrovancs |  | 0.56 | 0.6 | False | — |  |
| 73 | uoruvunce |  | 0.29 | 0.5 | False | — |  |
| 75 | sien30 | 0.73 | 0.56 | 0.5 | True | — |  |
| 76 | diaselzumbido | 0.78 | 1.06 | 0.65 | True | — |  |
| 78 | Tinicalm |  | 1.99 | 0.5 | True | — |  |
| 79 | byFloravance |  | 1.99 | 0.6 | True | — |  |
| 81 | 12Piezas |  | 1.59 | 0.5 | True | — |  |
| 82 | Perdida Auditiva |  | 1.83 | 0.75 | True | — |  |
| 84 | centavosinpreguntas | 0.75 | 0.93 | 0.95 | False | — |  |
| 85 | Recupera silencio | 0.64 | 2.41 | 0.8 | True | — |  |
| 87 | byEoeuvorre |  | 2.64 | 0.55 | True | — |  |
| 88 | Hazclicen el boton deMASIN |  | 2.49 | 1.6 | True | Hazclicen, el, boton | #B8A55C |


## Límites

- se midió una muestra de 60 eventos de 90 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
