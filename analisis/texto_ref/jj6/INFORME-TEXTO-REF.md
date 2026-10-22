# Texto de la referencia · jj6.mp4

- duración 301.23 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (50 con curva de entrada medible)
- datos reusados del caché: OCR propio (1257 s, CPU); transcripción jj6.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 10, 'fundido+baja+escala': 2, 'fundido_corto': 5, 'corte': 22, 'sube+pop': 3, 'fundido+sube+escala': 3, 'fundido+entra_der+pop': 1, 'escala': 2, 'fundido+pop': 2, 'fundido': 3, 'fundido+entra_izq+suma_palabras': 1, 'pop': 1, 'fundido+escala': 1, 'fundido+suma_palabras': 1, 'sube+escala': 1, 'baja+escala': 1, 'fundido+sube+pop': 1}
- **easings**: {'in_cubic': 6, 'out_cubic': 3, 'n/a (corte)': 22, 'in_out_cubic': 2, 'out_quad': 2, 'lineal': 6, 'back_out': 5, 'in_quad': 4}
- **duración de entrada (cuadros)**: mediana 6 · rango 0-25
- **entrada − inicio de la palabra (ms)**: mediana -586 · rango -128067…1293
- **relación con la cabeza**: {'arriba_de_la_cabeza': 6, 'al_costado_de_la_cara': 6, 'bajo_el_cuello': 42, 'sin_cara': 4, 'sobre_el_cuello': 2}
- **y del centro del texto (%)**: mediana 57.0
- **familia (1.ª opción sobre la tinta)**: {'Codystar-Light': 5, 'Codystar-Regular': 1}
- **lectura insuficiente**: 23
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.575, 'h_letra': 0.0281}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | INFLAMACIONDELNERVIOAUDITI | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 10 | INFLAMACION | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 21 | UCIR-RECUPERAR | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido_corto | 19 |
| 32 | CAUSAS COMUNES Epikinruido | 4.573 | fundido+baja+escala | 17 | in_cubic (0.329) | 0.48 | 0.646 | -225.0 | 2.5 | seco | corte | 0 |
| 42 | CITOQUINAS 1L-19 Tif-a 1-6 | 5.14 | fundido_corto | 6 | out_cubic (0.197) | 0.79 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 53 | CAUSAS COMUNES .Infeccines | 6.473 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba+pierde_palabras | 5 |
| 64 | DANO CELULAR | 6.473 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido | 8 |
| 75 | DITIVA | 12.207 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | zoom | corte | 0 |
| 85 | AUDITORY RESEARCH LABORATO | 16.973 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 96 | SOLUCION | 16.973 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 107 | PERDIDA WDITIVA | 16.973 | sube+pop | 18 | in_out_cubic (0.154) | 0.91 | 1.12 | 15.0 | 0.0 | seco | fundido+pop | 8 |
| 118 | UNES | 23.573 | fundido+baja+escala | 7 | out_quad (0.171) | 0.21 | 0.533 | -58.0 | 2.0 | seco | corte | 0 |
| 128 | noporquenoquieransaberlo | 24.44 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_izq+pop | 21 |
| 139 | CITOQUINAS | 25.673 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 150 | nohanseguidodecercaesta TN | 27.173 | fundido+sube+escala | 19 | in_cubic (0.248) | 0.4 | 0.621 | 46.3 | 2.0 |  | fundido+sale_izq+pop | 12 |
| 161 | Algunavezescuchasteaalguie | 33.54 | corte | 0 | n/a (corte) (None) | 0.99 | 0.987 | -1.0 | 0.0 | seco | fundido+sale_izq+escala | 22 |
| 171 | NERVIO AUDITIVO INFLAMACIO | 38.573 | sube+pop | 17 | lineal (0.578) | 0.98 | 1.11 | 21.0 | 0.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 182 | DANO CELULAR | 38.573 | fundido_corto | 11 | back_out (0.216) | 0.98 | 0.978 | 2.9 | 0.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 193 | veces | 40.273 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 203 | DEROIDA | 46.207 | fundido+entra_der+pop | 19 | in_out_cubic (0.187) | 0.65 | 0.848 | 8.1 | 16.0 | seco | corte | 0 |
| 214 | OBJETIVO: | 51.473 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 225 | Epsicien | 55.973 | escala | 7 | back_out (0.202) | 0.7 | 0.763 | 11.0 | 0.0 | seco | fundido+escala | 7 |
| 236 | CAUSAS COMUNES .Infeccione | 57.54 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 246 | TNf-a 1L-6 | 65.0 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 257 | DITIVA | 70.5 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  | seco | corte | 0 |
| 268 | RECUPERAR | 76.5 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | corte | 0 |
| 279 | sedegradaenelestomagoantes | 84.607 | fundido+pop | 18 | out_cubic (0.167) | 0.23 | 1.0 | 0.0 | 2.0 |  | fundido+sale_izq+pop | 12 |
| 289 | ACTINACION MICROGLIAL | 92.473 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 300 | PROTEGER-REDUCIR-RECUPERAR | 98.207 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | escala | 13 |
| 311 | estanregandounjardinconuna | 105.273 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba+pop | 14 |
| 322 | OBJETIVO: | 113.973 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido | 15 |
| 332 | OBJETIVO: | 119.34 | fundido | 8 | lineal (0.228) | 0.51 | 1.0 | 0.0 | 0.0 | seco | fundido | 8 |
| 343 | poresodejéderecomendar pas | 129.607 | fundido+entra_izq+suma_palabras | 22 | out_quad (0.22) | 0.61 | 0.925 | -14.0 | -75.0 | seco | fundido_corto | 10 |
| 354 | TRUIEGER-REDUCIR-RECUPERAR | 135.04 | pop | 19 | in_cubic (0.345) | 1.01 | 1.4 | 12.0 | -4.0 | seco | corte | 0 |
| 364 | PROTEGER-REDUCIR-RECUPERAR | 142.24 | fundido_corto | 5 | out_cubic (0.179) | 0.77 | 1.0 | -2.0 | 0.0 | seco | corte | 0 |
| 375 | OBJETIVO: | 147.973 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | zoom | no se aísla la letra (color) |  |
| 386 | PERDIDA VOITIVA dondedever | 153.273 | sube+pop | 17 | lineal (0.44) | 0.99 | 2.0 | 49.0 | 0.0 | seco | sale_abajo+pop | 22 |
| 397 | alcanza | 159.54 | fundido+escala | 25 | in_cubic (0.522) | 0.51 | 0.858 | 13.0 | 0.0 | fundido | corte | 0 |
| 407 | neuronalquereducelainflama | 164.74 | fundido | 2 | in_quad (0.129) | 0.35 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 418 | TIVO: | 173.073 | fundido_corto | 6 | back_out (0.17) | 0.9 | 1.0 | 0.0 | -2.0 | seco | fundido_corto | 10 |
| 429 | AUDIOLOGY | 177.54 | fundido+suma_palabras | 2 | lineal (0.046) | 0.25 | 0.93 | 1.0 | -1.0 |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 440 | AUDIOLOGY | 185.5 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 450 | llega a las celulas que lo | 188.64 | sube+escala | 22 | in_cubic (0.214) | 1.0 | 0.44 | 37.0 | 0.0 | seco | pop | 14 |
| 461 | Pinonr | 200.5 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 472 | semana2a3elzumbidoempiezaa | 206.873 | baja+escala | 8 | in_quad (0.165) | 0.99 | 0.507 | -77.9 | 2.0 | seco | fundido+sale_izq+pop | 24 |
| 482 | DEROIDA | 212.273 | fundido+sube+pop | 15 | lineal (0.335) | 0.42 | 0.894 | 15.3 | 14.0 | seco | fundido+pop | 15 |
| 493 | ACION | 217.14 | fundido+sube+escala | 22 | in_quad (0.063) | 0.33 | 0.676 | 32.0 | 2.0 |  | fundido+sale_arriba+pop | 24 |
| 504 | losmarcadoresmejoran | 223.14 | fundido_corto | 11 | back_out (0.221) | 1.0 | 1.0 | 0.0 | 0.0 | seco | sale_abajo+pop | 10 |
| 515 | PERDIDA DITTVA | 231.64 | fundido+sube+escala | 22 | in_cubic (0.456) | 0.62 | 0.815 | 20.0 | -2.0 | seco | fundido+sale_arriba+pop | 8 |
| 525 | DEROIDA DITVA | 235.273 | escala | 17 | in_quad (0.232) | 0.84 | 0.852 | 5.4 | 0.0 | seco | fundido | 12 |
| 536 | AUDIOLOGY | 244.0 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 547 | ECUPERAR | 249.24 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 558 | PROTEGER-REDUCIR-RECUPERAR | 255.207 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 568 | quevuelvenadormirsinlatele | 262.207 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 579 | PROTEGER-REDUCIR-RECUPERAR | 266.873 | fundido | 8 | lineal (0.241) | 0.59 | 1.0 | 0.0 | 0.0 | seco | fundido | 8 |
| 590 | PROTEGER-REDUCIR-RECUPERAR | 271.573 | corte | 0 | n/a (corte) (None) | 1.01 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 601 | SENALES 1LTERADAS | 276.773 | fundido+pop | 6 | back_out (0.264) | 0.61 | 1.059 | -0.1 | 1.0 |  | fundido+sale_abajo+pop | 13 |
| 611 | AUDIOLOGY | 281.5 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 622 | ACTIVACOON NICRGGLIAL | 288.407 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 633 | tu oidonecesita loquehaped | 294.14 | corte | 0 | n/a (corte) (None) | 0.99 | 0.975 | -2.0 | 0.0 | seco | sale_arriba+escala | 14 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | INFLAMACIONDELNERVIOAUDITI | 0.0 | 2.4 | 2.4 | — |  |  |  |
| 10 | INFLAMACION | 0.0 | 2.4 | 2.4 | — |  |  | 0.0 |
| 21 | UCIR-RECUPERAR | 0.0 | 2.4 | 2.4 | — |  |  | 0.0 |
| 32 | CAUSAS COMUNES Epikinruido | 4.573 | 5.1 | 0.53 | — |  |  | 4.57 |
| 42 | CITOQUINAS 1L-19 Tif-a 1-6 | 5.14 | 5.1 | -0.04 | — |  |  | 0.57 |
| 53 | CAUSAS COMUNES .Infeccines | 6.473 | 14.267 | 7.79 | — |  |  | 1.33 |
| 64 | DANO CELULAR | 6.473 | 14.267 | 7.79 | — |  |  | 0.0 |
| 75 | DITIVA | 12.207 | 12.633 | 0.43 | — |  |  | 5.73 |
| 85 | AUDITORY RESEARCH LABORATO | 16.973 | 35.9 | 18.93 | — |  |  | 4.77 |
| 96 | SOLUCION | 16.973 | 23.367 | 6.39 | sucios. | -3707 | 2287 | 0.0 |
| 107 | PERDIDA WDITIVA | 16.973 | 18.067 | 1.09 | — |  |  | 0.0 |
| 118 | UNES | 23.573 | 25.633 | 2.06 | — |  |  | 6.6 |
| 128 | noporquenoquieransaberlo | 24.44 | 26.0 | 1.56 | quieran saberlo, | -600 | 120 | 0.87 |
| 139 | CITOQUINAS | 25.673 | 26.25 | 0.58 | — |  |  | 1.23 |
| 150 | nohanseguidodecercaesta TN | 27.173 | 29.7 | 2.53 | — |  |  | 1.5 |
| 161 | Algunavezescuchasteaalguie | 33.54 | 35.433 | 1.89 | — |  |  | 6.37 |
| 171 | NERVIO AUDITIVO INFLAMACIO | 38.573 | 300.75 | 262.18 | nervio auditivo. Los | -128067 | 132350 | 5.03 |
| 182 | DANO CELULAR | 38.573 | 46.75 | 8.18 | — |  |  | 0.0 |
| 193 | veces | 40.273 | 42.433 | 2.16 | veces. | -1807 | -47 | 1.7 |
| 203 | DEROIDA | 46.207 | 46.8 | 0.59 | — |  |  | 5.93 |
| 214 | OBJETIVO: | 51.473 | 52.1 | 0.63 | — |  |  | 5.27 |
| 225 | Epsicien | 55.973 | 56.167 | 0.19 | — |  |  | 4.5 |
| 236 | CAUSAS COMUNES .Infeccione | 57.54 | 300.75 | 243.21 | — |  |  | 1.57 |
| 246 | TNf-a 1L-6 | 65.0 | 65.25 | 0.25 | — |  |  | 7.46 |
| 257 | DITIVA | 70.5 | 70.533 | 0.03 | — |  |  | 5.5 |
| 268 | RECUPERAR | 76.5 | 79.2 | 2.7 | — |  |  | 6.0 |
| 279 | sedegradaenelestomagoantes | 84.607 | 87.933 | 3.33 | — |  |  | 8.11 |
| 289 | ACTINACION MICROGLIAL | 92.473 | 93.133 | 0.66 | — |  |  | 7.87 |
| 300 | PROTEGER-REDUCIR-RECUPERAR | 98.207 | 98.167 | -0.04 | — |  |  | 5.73 |
| 311 | estanregandounjardinconuna | 105.273 | 107.967 | 2.69 | — |  |  | 7.07 |
| 322 | OBJETIVO: | 113.973 | 114.433 | 0.46 | — |  |  | 8.7 |
| 332 | OBJETIVO: | 119.34 | 119.567 | 0.23 | — |  |  | 5.37 |
| 343 | poresodejéderecomendar pas | 129.607 | 131.7 | 2.09 | dejé de recomendar pastillas. | -573 | -180 | 10.27 |
| 354 | TRUIEGER-REDUCIR-RECUPERAR | 135.04 | 138.333 | 3.29 | — |  |  | 5.43 |
| 364 | PROTEGER-REDUCIR-RECUPERAR | 142.24 | 145.533 | 3.29 | — |  |  | 7.2 |
| 375 | OBJETIVO: | 147.973 | 148.25 | 0.28 | — |  |  | 5.73 |
| 386 | PERDIDA VOITIVA dondedever | 153.273 | 154.433 | 1.16 | de verdad la necesita. | -247 | -47 | 5.3 |
| 397 | alcanza | 159.54 | 160.333 | 0.79 | Alcanza | -360 | 33 | 6.27 |
| 407 | neuronalquereducelainflama | 164.74 | 167.533 | 2.79 | inflamación del nervio | -1400 | 493 | 5.2 |
| 418 | TIVO: | 173.073 | 174.833 | 1.76 | — |  |  | 8.33 |
| 429 | AUDIOLOGY | 177.54 | 184.25 | 6.71 | — |  |  | 4.47 |
| 440 | AUDIOLOGY | 185.5 | 209.75 | 24.25 | — |  |  | 7.96 |
| 450 | llega a las celulas que lo | 188.64 | 190.167 | 1.53 | Llega a las células que lo nec | 100 | -533 | 3.14 |
| 461 | Pinonr | 200.5 | 200.75 | 0.25 | — |  |  | 11.86 |
| 472 | semana2a3elzumbidoempiezaa | 206.873 | 210.0 | 3.13 | — |  |  | 6.37 |
| 482 | DEROIDA | 212.273 | 212.733 | 0.46 | detrás | 1293 | 1513 | 5.4 |
| 493 | ACION | 217.14 | 218.0 | 0.86 | — |  |  | 4.87 |
| 504 | losmarcadoresmejoran | 223.14 | 224.333 | 1.19 | marcadores mejoran. | -140 | -407 | 6.0 |
| 515 | PERDIDA DITTVA | 231.64 | 232.333 | 0.69 | — |  |  | 8.5 |
| 525 | DEROIDA DITVA | 235.273 | 235.633 | 0.36 | — |  |  | 3.63 |
| 536 | AUDIOLOGY | 244.0 | 251.75 | 7.75 | — |  |  | 8.73 |
| 547 | ECUPERAR | 249.24 | 251.833 | 2.59 | — |  |  | 5.24 |
| 558 | PROTEGER-REDUCIR-RECUPERAR | 255.207 | 255.167 | -0.04 | — |  |  | 5.97 |
| 568 | quevuelvenadormirsinlatele | 262.207 | 264.533 | 2.33 | — |  |  | 7.0 |
| 579 | PROTEGER-REDUCIR-RECUPERAR | 266.873 | 267.1 | 0.23 | — |  |  | 4.67 |
| 590 | PROTEGER-REDUCIR-RECUPERAR | 271.573 | 278.033 | 6.46 | — |  |  | 4.7 |
| 601 | SENALES 1LTERADAS | 276.773 | 280.333 | 3.56 | — |  |  | 5.2 |
| 611 | AUDIOLOGY | 281.5 | 284.75 | 3.25 | — |  |  | 4.73 |
| 622 | ACTIVACOON NICRGGLIAL | 288.407 | 289.033 | 0.63 | — |  |  | 6.91 |
| 633 | tu oidonecesita loquehaped | 294.14 | 296.367 | 2.23 | necesita lo que ha pedido dura | -700 | -173 | 5.73 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-719 y 675-1011
# transiciones detectadas con señal clara: 695
# n=695
# onset_ms (pico de cambio - inicio whisper de la palabra): media=10.3 mediana=0.0 min=-67 max=100
# height del pico (px), n=695: media=255.2 min=70 max=335 mediana=263
# width del pico (px), n=695: media=362.7 min=80 max=718 mediana=329
# duracion hasta asentar (ms desde el pico), n=365: media=152.6 min=67 max=333
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | INFLAMACIONDELNERVIOAU | 6.5 | 51.7 | 168 | 1 | arriba_de_la_cabeza | 385 | 171 | 738 | 593 | 1005 |
| 10 | INFLAMACION | 33.6 | 10.0 | 30 | 1 | al_costado_de_la_cara | 198 | 171 | 738 | 593 | 1005 |
| 21 | UCIR-RECUPERAR | 59.5 | 16.2 | 54 | 1 | bajo_el_cuello | 201 | 171 | 738 | 593 | 1005 |
| 32 | CAUSAS COMUNES Epikinr | 25.1 | 16.5 | 42 | 4 | sin_cara |  |  |  |  |  |
| 42 | CITOQUINAS 1L-19 Tif-a | 44.1 | 7.4 | 20 | 4 | sin_cara |  |  |  |  |  |
| 53 | CAUSAS COMUNES .Infecc | 25.2 | 16.5 | 42 | 4 | arriba_de_la_cabeza | 42 | 194 | 726 | 610 | 1000 |
| 64 | DANO CELULAR | 43.5 | 5.4 | 22 | 2 | al_costado_de_la_cara | 106 | 194 | 726 | 610 | 1000 |
| 75 | DITIVA | 54.2 | 5.2 | 34 | 1 | bajo_el_cuello | 111 | 183 | 733 | 601 | 1007 |
| 85 | AUDITORY RESEARCH LABO | 11.9 | 10.4 | 36 | 3 | arriba_de_la_cabeza | 316 | 166 | 752 | 598 | 1005 |
| 96 | SOLUCION | 34.4 | 14.4 | 50 | 1 | al_costado_de_la_cara | 550 | 166 | 752 | 598 | 1005 |
| 107 | PERDIDA WDITIVA | 53.5 | 6.6 | 30 | 2 | bajo_el_cuello | 95 | 154 | 761 | 598 | 1017 |
| 118 | UNES | 21.6 | 3.9 | 30 | 1 | sin_cara |  |  |  |  |  |
| 128 | noporquenoquieransaber | 57.5 | 65.7 | 56 | 1 | sin_cara |  |  |  |  |  |
| 139 | CITOQUINAS | 42.8 | 7.4 | 32 | 1 | al_costado_de_la_cara | 226 | 207 | 710 | 610 | 1002 |
| 150 | nohanseguidodecercaest | 57.6 | 81.1 | 43 | 3 | bajo_el_cuello | 126 | 206 | 714 | 595 | 1004 |
| 161 | Algunavezescuchasteaal | 57.7 | 85.2 | 42 | 3 | bajo_el_cuello | 149 | 177 | 741 | 594 | 1025 |
| 171 | NERVIO AUDITIVO INFLAM | 14.1 | 13.5 | 51 | 3 | arriba_de_la_cabeza | 244 | 175 | 737 | 591 | 1014 |
| 182 | DANO CELULAR | 43.5 | 5.4 | 22 | 2 | al_costado_de_la_cara | 117 | 175 | 737 | 591 | 1014 |
| 193 | veces | 59.2 | 13.5 | 42 | 1 | bajo_el_cuello | 215 | 176 | 738 | 593 | 1019 |
| 203 | DEROIDA | 53.0 | 6.5 | 46 | 1 | bajo_el_cuello | 87 | 181 | 733 | 594 | 1013 |
| 214 | OBJETIVO: | 57.0 | 9.7 | 46 | 1 | bajo_el_cuello | 153 | 188 | 725 | 602 | 1002 |
| 225 | Epsicien | 25.2 | 8.1 | 32 | 1 | arriba_de_la_cabeza | 142 | 218 | 695 | 642 | 963 |
| 236 | CAUSAS COMUNES .Infecc | 25.2 | 16.5 | 34 | 5 | arriba_de_la_cabeza | 62 | 169 | 761 | 630 | 986 |
| 246 | TNf-a 1L-6 | 45.2 | 4.4 | 19 | 2 | sobre_el_cuello | 0 | 191 | 726 | 600 | 1025 |
| 257 | DITIVA | 54.2 | 5.4 | 34 | 1 | bajo_el_cuello | 125 | 230 | 692 | 601 | 1021 |
| 268 | RECUPERAR | 59.8 | 10.3 | 44 | 1 | bajo_el_cuello | 230 | 131 | 787 | 593 | 1024 |
| 279 | sedegradaenelestomagoa | 57.5 | 79.3 | 58 | 2 | bajo_el_cuello | 131 | 197 | 713 | 603 | 1005 |
| 289 | ACTINACION MICROGLIAL | 55.5 | 7.5 | 31 | 2 | bajo_el_cuello | 112 | 176 | 740 | 607 | 998 |
| 300 | PROTEGER-REDUCIR-RECUP | 59.1 | 26.7 | 70 | 1 | bajo_el_cuello | 168 | 178 | 734 | 606 | 988 |
| 311 | estanregandounjardinco | 57.5 | 71.9 | 58 | 2 | bajo_el_cuello | 140 | 187 | 735 | 601 | 1014 |
| 322 | OBJETIVO: | 57.0 | 9.6 | 44 | 1 | bajo_el_cuello | 176 | 172 | 750 | 594 | 1024 |
| 332 | OBJETIVO: | 56.9 | 9.8 | 46 | 1 | bajo_el_cuello | 157 | 178 | 737 | 604 | 1007 |
| 343 | poresodejéderecomendar | 57.6 | 79.4 | 44 | 3 | bajo_el_cuello | 149 | 202 | 720 | 595 | 1028 |
| 354 | TRUIEGER-REDUCIR-RECUP | 59.2 | 27.4 | 72 | 1 | bajo_el_cuello | 191 | 174 | 740 | 593 | 1011 |
| 364 | PROTEGER-REDUCIR-RECUP | 59.1 | 26.7 | 70 | 1 | bajo_el_cuello | 194 | 180 | 734 | 596 | 1014 |
| 375 | OBJETIVO: | 57.0 | 9.8 | 44 | 1 | bajo_el_cuello | 179 | 175 | 742 | 597 | 1027 |
| 386 | PERDIDA VOITIVA donded | 56.3 | 62.9 | 42 | 2 | bajo_el_cuello | 162 | 164 | 756 | 588 | 1044 |
| 397 | alcanza | 57.4 | 17.8 | 56 | 1 | bajo_el_cuello | 163 | 197 | 713 | 603 | 1009 |
| 407 | neuronalquereducelainf | 57.3 | 78.0 | 57 | 2 | bajo_el_cuello | 122 | 176 | 738 | 610 | 998 |
| 418 | TIVO: | 57.2 | 5.2 | 34 | 1 | bajo_el_cuello | 183 | 179 | 743 | 597 | 1021 |
| 429 | AUDIOLOGY | 95.3 | 23.3 | 100 | 1 | bajo_el_cuello | 871 | 187 | 730 | 595 | 1011 |
| 440 | AUDIOLOGY | 95.3 | 23.3 | 100 | 1 | bajo_el_cuello | 870 | 175 | 742 | 612 | 1010 |
| 450 | llega a las celulas qu | 57.4 | 77.2 | 60 | 1 | bajo_el_cuello | 167 | 196 | 722 | 601 | 1015 |
| 461 | Pinonr | 42.7 | 5.9 | 20 | 1 | al_costado_de_la_cara | 556 | 193 | 726 | 596 | 1022 |
| 472 | semana2a3elzumbidoempi | 57.6 | 87.6 | 43 | 3 | bajo_el_cuello | 131 | 193 | 728 | 613 | 1009 |
| 482 | DEROIDA | 53.0 | 6.5 | 46 | 1 | bajo_el_cuello | 85 | 177 | 738 | 594 | 1011 |
| 493 | ACION | 48.4 | 4.8 | 28 | 1 | bajo_el_cuello | 9 | 169 | 747 | 598 | 1013 |
| 504 | losmarcadoresmejoran | 57.3 | 53.8 | 58 | 1 | bajo_el_cuello | 158 | 179 | 737 | 605 | 1006 |
| 515 | PERDIDA DITTVA | 53.5 | 6.3 | 33 | 2 | bajo_el_cuello | 120 | 152 | 771 | 580 | 1046 |
| 525 | DEROIDA DITVA | 53.5 | 6.7 | 33 | 2 | bajo_el_cuello | 123 | 170 | 754 | 583 | 1049 |
| 536 | AUDIOLOGY | 95.3 | 23.3 | 100 | 1 | bajo_el_cuello | 859 | 199 | 720 | 611 | 999 |
| 547 | ECUPERAR | 59.8 | 9.8 | 42 | 1 | bajo_el_cuello | 245 | 174 | 742 | 588 | 1037 |
| 558 | PROTEGER-REDUCIR-RECUP | 59.1 | 26.7 | 70 | 1 | bajo_el_cuello | 191 | 191 | 728 | 606 | 1011 |
| 568 | quevuelvenadormirsinla | 57.5 | 86.7 | 66 | 2 | bajo_el_cuello | 148 | 170 | 754 | 589 | 1030 |
| 579 | PROTEGER-REDUCIR-RECUP | 59.1 | 26.7 | 70 | 1 | bajo_el_cuello | 207 | 200 | 715 | 598 | 1027 |
| 590 | PROTEGER-REDUCIR-RECUP | 59.1 | 26.7 | 70 | 1 | bajo_el_cuello | 203 | 154 | 769 | 592 | 1023 |
| 601 | SENALES 1LTERADAS | 46.6 | 8.2 | 31 | 2 | sobre_el_cuello | 0 | 173 | 735 | 594 | 1009 |
| 611 | AUDIOLOGY | 95.3 | 23.3 | 98 | 1 | bajo_el_cuello | 845 | 198 | 728 | 621 | 985 |
| 622 | ACTIVACOON NICRGGLIAL | 55.5 | 7.4 | 31 | 2 | bajo_el_cuello | 118 | 183 | 733 | 603 | 1004 |
| 633 | tu oidonecesita loqueh | 57.6 | 85.2 | 43 | 3 | bajo_el_cuello | 128 | 170 | 735 | 595 | 1008 |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «INFLAMACIONDELNERVIOAUDITIVO» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('Codystar-Light', 0.807), ('Codystar-Regular', 0.12), ('Kalnia[wdth,wght]', 0.057)]`
- familia_tal_cual: `[('NewsCycle-Regular', 0.22), ('ShadowsIntoLight', 0.189), ('BenchNine-Regular', 0.178)]`
- estilo_letra: `oscura`
- color_letra: `#244375`
- trazo_rel_alto_letra: `0.017`
- contorno_oscuro_px: `0`
- contorno_color: `#93ACCD`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#D3D1CD', 'desvio': 23.3}`
- mayusculas: `True`

### #96 · «SOLUCION» · t=17.4
![96](recortes/ev96_17.40.png)

- familia_tinta: `[('Codystar-Light', 0.953), ('Codystar-Regular', 0.021), ('Poppins-ThinItalic', 0.001)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.339), ('Inconsolata-UltraCondensed', 0.178), ('Inconsolata-UltraCondensedRegular', 0.079)]`
- estilo_letra: `oscura`
- color_letra: `#207154`
- trazo_rel_alto_letra: `0.057`
- contorno_oscuro_px: `0`
- contorno_color: `#7EBCA4`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#D4D6D2', 'desvio': 13.7}`
- mayusculas: `True`

### #214 · «OBJETIVO:» · t=51.9
![214](recortes/ev214_51.90.png)

- familia_tinta: `[('Codystar-Regular', 0.486), ('Codystar-Light', 0.434), ('RibeyeMarrow-Regular', 0.006)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.943), ('ZillaSlabHighlight-Bold', 0.054), ('Redacted-Regular', 0.003)]`
- estilo_letra: `oscura`
- color_letra: `#34425D`
- trazo_rel_alto_letra: `0.062`
- contorno_oscuro_px: `0`
- contorno_color: `#A7B3C9`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#CFCFCA', 'desvio': 30.7}`
- mayusculas: `True`

### #322 · «OBJETIVO:» · t=114.4
![322](recortes/ev322_114.40.png)

- familia_tinta: `[('Codystar-Light', 0.571), ('Codystar-Regular', 0.398), ('RibeyeMarrow-Regular', 0.002)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.98), ('ZillaSlabHighlight-Bold', 0.015), ('Redacted-Regular', 0.005)]`
- estilo_letra: `oscura`
- color_letra: `#33435B`
- trazo_rel_alto_letra: `0.065`
- contorno_oscuro_px: `0`
- contorno_color: `#A6B2C8`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#D0CFCC', 'desvio': 31.7}`
- mayusculas: `True`

### #429 · «AUDIOLOGY» · t=178.4
![429](recortes/ev429_178.40.png)

- familia_tinta: `[('Codystar-Light', 0.365), ('Codystar-Regular', 0.098), ('RalewayDots-Regular', 0.031)]`
- familia_tal_cual: `[('Redacted-Regular', 0.569), ('ZillaSlabHighlight-Regular', 0.394), ('ZillaSlabHighlight-Bold', 0.028)]`
- estilo_letra: `clara`
- color_letra: `#DCD6D4`
- trazo_rel_alto_letra: `0.16`
- contorno_oscuro_px: `7`
- contorno_color: `#9BA0BA`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#8790B8', 'desvio': 47.5}`
- mayusculas: `True`

### #536 · «AUDIOLOGY» · t=244.4
![536](recortes/ev536_244.40.png)

- familia_tinta: `[('Codystar-Light', 0.221), ('Chenla', 0.1), ('RalewayDots-Regular', 0.03)]`
- familia_tal_cual: `[('Redacted-Regular', 0.535), ('ZillaSlabHighlight-Regular', 0.433), ('ZillaSlabHighlight-Bold', 0.023)]`
- estilo_letra: `clara`
- color_letra: `#DAD5D2`
- trazo_rel_alto_letra: `0.164`
- contorno_oscuro_px: `7`
- contorno_color: `#9A9EBA`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#838CB8', 'desvio': 46.4}`
- mayusculas: `True`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | INFLAMACIONDELNERVIOAUDITI |  | 2.4 | 1.4 | True | — |  |
| 10 | INFLAMACION |  | 2.4 | 0.55 | True | — |  |
| 21 | UCIR-RECUPERAR |  | 2.4 | 0.65 | True | — |  |
| 32 | CAUSAS COMUNES Epikinruido |  | 0.53 | 2.9 | False | — |  |
| 42 | CITOQUINAS 1L-19 Tif-a 1-6 |  | -0.04 | 0.75 | False | — |  |
| 53 | CAUSAS COMUNES .Infeccines |  | 7.79 | 3.5 | True | — |  |
| 64 | DANO CELULAR |  | 7.79 | 0.55 | True | — |  |
| 75 | DITIVA |  | 0.43 | 0.5 | False | — |  |
| 85 | AUDITORY RESEARCH LABORATO |  | 18.93 | 1.3 | True | — |  |
| 96 | SOLUCION | 0.71 | 6.39 | 0.5 | True | — |  |
| 107 | PERDIDA WDITIVA |  | 1.09 | 0.7 | True | — |  |
| 118 | UNES |  | 2.06 | 0.5 | True | — |  |
| 128 | noporquenoquieransaberlo | 0.72 | 1.56 | 1.2 | True | — |  |
| 139 | CITOQUINAS |  | 0.58 | 0.5 | True | — |  |
| 150 | nohanseguidodecercaesta TN |  | 2.53 | 2.8 | False | — |  |
| 161 | Algunavezescuchasteaalguie |  | 1.89 | 2.8 | False | — |  |
| 171 | NERVIO AUDITIVO INFLAMACIO | 0.78 | 262.18 | 1.25 | True | AUDITIVO, INFLAMACION | #B9655C |
| 182 | DANO CELULAR |  | 8.18 | 0.55 | True | — |  |
| 193 | veces | 1.0 | 2.16 | 0.5 | True | — |  |
| 203 | DEROIDA |  | 0.59 | 0.5 | True | — |  |
| 214 | OBJETIVO: |  | 0.63 | 0.5 | True | — |  |
| 225 | Epsicien |  | 0.19 | 0.5 | False | — |  |
| 236 | CAUSAS COMUNES .Infeccione |  | 243.21 | 3.6 | True | — |  |
| 246 | TNf-a 1L-6 |  | 0.25 | 0.5 | False | — |  |
| 257 | DITIVA |  | 0.03 | 0.5 | False | — |  |
| 268 | RECUPERAR |  | 2.7 | 0.5 | True | — |  |
| 279 | sedegradaenelestomagoantes |  | 3.33 | 3.15 | True | — |  |
| 289 | ACTINACION MICROGLIAL |  | 0.66 | 1.0 | False | — |  |
| 300 | PROTEGER-REDUCIR-RECUPERAR |  | -0.04 | 1.2 | False | — |  |
| 311 | estanregandounjardinconuna |  | 2.69 | 1.9 | True | — |  |
| 322 | OBJETIVO: |  | 0.46 | 0.5 | False | — |  |
| 332 | OBJETIVO: |  | 0.23 | 0.5 | False | — |  |
| 343 | poresodejéderecomendar pas | 0.61 | 2.09 | 2.75 | False | — |  |
| 354 | TRUIEGER-REDUCIR-RECUPERAR |  | 3.29 | 1.2 | True | — |  |
| 364 | PROTEGER-REDUCIR-RECUPERAR |  | 3.29 | 1.2 | True | — |  |
| 375 | OBJETIVO: |  | 0.28 | 0.5 | False | — |  |
| 386 | PERDIDA VOITIVA dondedever | 0.6 | 1.16 | 1.85 | False | — |  |
| 397 | alcanza | 1.0 | 0.79 | 0.5 | True | — |  |
| 407 | neuronalquereducelainflama | 0.6 | 2.79 | 2.35 | True | — |  |
| 418 | TIVO: |  | 1.76 | 0.5 | True | — |  |
| 429 | AUDIOLOGY |  | 6.71 | 0.5 | True | — |  |
| 440 | AUDIOLOGY |  | 24.25 | 0.5 | True | — |  |
| 450 | llega a las celulas que lo | 1.0 | 1.53 | 1.5 | True | — |  |
| 461 | Pinonr |  | 0.25 | 0.5 | False | — |  |
| 472 | semana2a3elzumbidoempiezaa |  | 3.13 | 3.0 | True | — |  |
| 482 | DEROIDA | 0.62 | 0.46 | 0.5 | False | — |  |
| 493 | ACION |  | 0.86 | 0.5 | True | — |  |
| 504 | losmarcadoresmejoran | 0.89 | 1.19 | 1.0 | True | — |  |
| 515 | PERDIDA DITTVA |  | 0.69 | 0.65 | True | DITTVA | #B86C5C |
| 525 | DEROIDA DITVA |  | 0.36 | 0.6 | False | — |  |
| 536 | AUDIOLOGY |  | 7.75 | 0.5 | True | — |  |
| 547 | ECUPERAR |  | 2.59 | 0.5 | True | — |  |
| 558 | PROTEGER-REDUCIR-RECUPERAR |  | -0.04 | 1.2 | False | — |  |
| 568 | quevuelvenadormirsinlatele |  | 2.33 | 2.75 | False | — |  |
| 579 | PROTEGER-REDUCIR-RECUPERAR |  | 0.23 | 1.2 | False | — |  |
| 590 | PROTEGER-REDUCIR-RECUPERAR |  | 6.46 | 1.2 | True | — |  |
| 601 | SENALES 1LTERADAS |  | 3.56 | 0.75 | True | — |  |
| 611 | AUDIOLOGY |  | 3.25 | 0.5 | True | — |  |
| 622 | ACTIVACOON NICRGGLIAL |  | 0.63 | 1.0 | False | — |  |
| 633 | tu oidonecesita loquehaped | 0.67 | 2.23 | 3.1 | False | — |  |


## Límites

- se midió una muestra de 60 eventos de 644 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
