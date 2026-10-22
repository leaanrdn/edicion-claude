# Texto de la referencia · jj1.mp4

- duración 333.23 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (57 con curva de entrada medible)
- datos reusados del caché: OCR propio (371 s, CPU); transcripción jj1.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 3, 'fundido+pop': 2, 'pop': 4, 'sube+pop': 6, 'fundido+baja+pop': 2, 'corte': 4, 'fundido': 5, 'baja+escala': 5, 'fundido+baja+escala': 3, 'fundido+sube+pop': 3, 'escala': 3, 'baja': 1, 'fundido+entra_izq+pop': 1, 'fundido+escala': 3, 'fundido+entra_der+escala': 3, 'fundido+entra_der+pop': 4, 'baja+pop': 3, 'fundido+suma_palabras': 1, 'sube+escala': 1, 'fundido+sube+escala': 2, 'fundido+entra_izq+escala': 1}
- **easings**: {'in_cubic': 24, 'n/a (corte)': 4, 'out_quad': 3, 'in_quad': 5, 'lineal': 7, 'out_cubic': 6, 'in_out_cubic': 4, 'back_out': 4}
- **duración de entrada (cuadros)**: mediana 15 · rango 0-27
- **entrada − inicio de la palabra (ms)**: mediana -280 · rango -1373…140
- **relación con la cabeza**: {'bajo_el_cuello': 56, 'sobre_el_cuello': 2, 'sin_cara': 2}
- **y del centro del texto (%)**: mediana 59.9
- **familia (1.ª opción sobre la tinta)**: {'Roboto-Light': 1, 'Figtree[wght]': 1, 'DidactGothic-Regular': 1, 'Almarai-Light': 1, 'KantumruyPro[wght]': 1, 'Krub-Regular': 1}
- **lectura insuficiente**: 8
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.599, 'h_letra': 0.0297}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Gingko biloba en pastillas | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+sale_abajo+pop | 17 |
| 2 | 120mg STANDANDIZEDECTRACT | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+sale_arriba+escala | 10 |
| 5 | 120mg rtaBraloFurto | 0.673 | fundido+pop | 19 | in_cubic (0.656) | 0.18 | 1.033 | -3.0 | -4.0 |  | fundido+sale_der+pop | 13 |
| 8 | betaistina | 3.707 | pop | 14 | in_cubic (3.163) | 1.0 | 0.947 | -9.0 | 4.0 | seco | corte | 0 |
| 11 | hevistoatodosfracasar | 7.14 | sube+pop | 22 | in_cubic (0.353) | 1.0 | 1.298 | 17.0 | 0.0 | seco | fundido+sale_abajo+escala | 13 |
| 14 | 22anostratandoenfermedades | 12.007 | fundido+baja+pop | 26 | in_cubic (0.983) | 0.21 | 1.093 | -21.0 | -18.0 |  | sale_abajo+escala | 16 |
| 16 | por qué todo lo que has pr | 15.607 | corte | 0 | n/a (corte) (None) | 1.0 | 0.99 | 1.0 | 0.0 | seco | pop | 20 |
| 19 | nn pacientes probar | 18.773 | fundido | 9 | out_quad (0.145) | 0.21 | 0.988 | -1.0 | 0.0 |  | fundido_corto | 3 |
| 22 | solucionfallidanumerouno | 24.84 | baja+escala | 3 | in_quad (0.193) | 1.0 | 0.522 | -44.0 | 2.0 | seco | pop | 20 |
| 25 | NQA nmA | 28.54 | fundido+baja+escala | 24 | in_cubic (0.374) | 0.16 | 0.635 | -50.2 | 0.0 |  | fundido+sale_arriba+escala | 24 |
| 28 | webcualquierforodetinnitus | 32.407 | corte | 0 | n/a (corte) (None) | 0.97 | 1.0 | 0.0 | 0.0 | seco | sale_abajo+pop | 20 |
| 30 | tomarlo religiosamente dur | 36.807 | fundido+sube+pop | 17 | in_cubic (0.342) | 0.32 | 1.509 | 34.0 | 26.0 | seco | fundido_corto | 20 |
| 33 | el Gingkobilobamejorala mi | 44.64 | sube+pop | 5 | in_cubic (1.385) | 0.95 | 0.844 | 25.0 | 0.0 | seco | corte | 0 |
| 36 | noesunproblemadecirculacio | 50.573 | fundido | 6 | in_quad (0.217) | 0.33 | 1.0 | 0.0 | 0.0 |  | corte | 0 |
| 39 | por el higado y al nervio  | 58.573 | fundido+baja+pop | 18 | in_cubic (0.932) | 0.49 | 0.755 | -60.4 | -4.0 | seco | fundido | 3 |
| 42 | lo poco que llega no es su | 65.84 | escala | 11 | in_cubic (0.324) | 0.9 | 0.341 | -9.0 | -11.0 |  | escala | 13 |
| 45 | después de que el Gingko | 72.84 | baja | 16 | lineal (0.091) | 1.0 | 1.011 | -19.0 | 0.0 | seco | fundido+pop | 22 |
| 47 | desonido | 75.0 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 50 | generadoresquecuestancient | 79.807 | baja+escala | 13 | lineal (0.058) | 0.99 | 0.692 | -92.0 | 2.0 | seco | fundido_corto | 13 |
| 53 | para ensenarle al cerebro  | 83.773 | sube+pop | 18 | out_cubic (0.18) | 1.0 | 0.701 | 58.0 | 2.0 | seco | escala | 7 |
| 56 | elnervioauditivosigueinfla | 90.473 | fundido+entra_izq+pop | 27 | in_out_cubic (0.2) | 0.46 | 1.0 | -2.0 | -36.0 | seco | pop | 17 |
| 59 | enmascararelsintoma | 96.94 | fundido+escala | 8 | lineal (0.113) | 0.47 | 0.385 | -9.0 | -8.0 |  | fundido+pop | 15 |
| 61 | es comoponerle musica | 99.973 | fundido+entra_der+escala | 27 | in_out_cubic (0.124) | 0.44 | 0.534 | 4.0 | 38.0 | seco | fundido+sale_abajo+escala | 20 |
| 64 | el motor se sigue rompiend | 104.84 | pop | 15 | back_out (1.239) | 1.0 | 1.061 | -4.0 | 0.0 | seco | escala | 10 |
| 67 | que supuestamenteredirige  | 112.74 | fundido+entra_der+pop | 13 | back_out (0.139) | 0.47 | 0.786 | -0.2 | 28.0 | zoom | fundido_corto | 9 |
| 70 | alasdossemanas | 117.807 | baja+escala | 12 | in_out_cubic (0.183) | 1.0 | 0.553 | -34.1 | 0.0 | seco | fundido+pop | 12 |
| 73 | aqui esta porque falla | 122.54 | sube+pop | 22 | in_cubic (0.731) | 1.0 | 0.788 | 16.0 | -4.0 | seco | sale_arriba+pop | 11 |
| 76 | tunervio | 128.14 | fundido | 22 | out_cubic (0.141) | 0.46 | 0.926 | -6.3 | 0.0 | desenfoque | fundido+sale_abajo+escala | 17 |
| 78 | necesitaloscompuestoscorre | 131.773 | sube+pop | 11 | lineal (0.22) | 1.0 | 1.51 | 25.0 | -2.0 | seco | fundido | 3 |
| 81 | ciliadadanada | 136.84 | fundido+escala | 13 | in_quad (0.078) | 0.44 | 0.579 | -8.0 | -6.0 | seco | pop | 15 |
| 84 | mientraslacausarealsiguein | 143.04 | fundido+entra_der+pop | 25 | out_cubic (0.225) | 0.57 | 1.346 | -14.0 | 50.6 | desenfoque | sale_abajo+pop | 16 |
| 87 | recetadalanuevaesperanzapa | 150.873 | escala | 15 | in_cubic (0.356) | 0.98 | 0.612 | 8.0 | 0.0 | seco | pop | 19 |
| 90 | peronorestauralascelulasci | 158.173 | baja+escala | 13 | in_cubic (0.617) | 1.0 | 0.733 | -42.0 | -2.0 | seco | fundido+sale_der+pierde_palabras | 6 |
| 92 | no detiene el dano oxidati | 163.673 | sube+pop | 21 | in_cubic (0.76) | 0.99 | 0.52 | 29.1 | 2.0 | seco | fundido+sale_abajo+pop | 16 |
| 95 | gastando $300 al mes | 170.573 | baja+pop | 24 | in_cubic (0.978) | 1.0 | 1.5 | -22.0 | -2.0 | seco | fundido+sale_abajo+escala | 5 |
| 98 | todasseenfocanenloequivoca | 176.773 | fundido+entra_der+pop | 18 | out_quad (0.221) | 0.53 | 0.836 | -28.2 | 114.0 | desenfoque | fundido+sale_arriba+pop | 15 |
| 101 | los audifonos compensan de | 184.64 | fundido+entra_der+escala | 21 | in_cubic (0.775) | 0.44 | 0.868 | -3.4 | 24.0 | seco | escala | 13 |
| 104 | ninguna trata el problema  | 190.14 | fundido+sube+pop | 22 | in_cubic (0.367) | 0.52 | 1.323 | 18.7 | 2.0 | desenfoque | escala | 13 |
| 107 | no perdiendose por el esto | 196.54 | escala | 20 | in_quad (0.143) | 1.0 | 0.382 | 2.3 | 0.0 | seco | pop | 22 |
| 109 | lleguen donde tienen que l | 199.373 | fundido+suma_palabras | 2 | lineal (0.118) | 0.51 | 1.001 | 0.2 | 2.4 |  | corte | 0 |
| 112 | quesirestauralasaluddelner | 204.073 | baja+pop | 24 | in_cubic (0.425) | 1.0 | 1.392 | -52.0 | 0.0 | seco | corte | 0 |
| 115 | transdermicadirectasobrela | 209.873 | fundido+sube+pop | 12 | out_quad (0.257) | 0.35 | 1.151 | 46.0 | -34.0 |  | fundido+escala | 10 |
| 118 | llega directo al oidointer | 217.173 | baja+pop | 10 | in_cubic (0.177) | 1.0 | 1.159 | -37.0 | 0.0 | seco | fundido | 4 |
| 121 | muestranquelaabsorcion tra | 222.773 | fundido+baja+escala | 18 | in_quad (0.314) | 0.35 | 0.556 | -29.0 | 12.0 |  | sale_arriba+escala | 5 |
| 123 | concentraciones que una pa | 226.14 | sube+escala | 22 | in_cubic (0.27) | 0.99 | 0.877 | 26.4 | 2.0 | seco | escala | 12 |
| 126 | losestudiosmuestranque sup | 233.573 | pop | 22 | back_out (0.255) | 0.99 | 0.988 | -1.0 | 0.0 | seco | fundido+sale_izq+escala | 22 |
| 129 | supera al suplementoquerec | 238.173 | fundido+baja+escala | 21 | in_cubic (0.176) | 0.42 | 0.367 | -47.0 | 32.1 |  | sale_arriba+escala | 15 |
| 132 | si llevas anos con poco ma | 244.14 | fundido+escala | 22 | in_cubic (0.265) | 0.47 | 0.353 | 2.0 | 14.0 | desenfoque | fundido+pop | 4 |
| 135 | llegaalascelulasqueloneces | 249.973 | fundido+entra_der+pop | 27 | out_cubic (0.529) | 0.46 | 0.362 | 7.0 | 15.5 | desenfoque | sale_arriba+escala | 10 |
| 138 | el dano que ningun supleme | 257.74 | fundido | 13 | out_cubic (0.101) | 0.48 | 0.978 | 11.3 | 6.0 |  | escala | 18 |
| 140 | restauranloquehaestadofall | 262.007 | fundido+sube+escala | 14 | in_out_cubic (0.12) | 0.42 | 0.832 | 44.0 | 4.0 | desenfoque | fundido+sale_izq+pop | 12 |
| 143 | semana4lanieblamentalse le | 271.173 | baja+escala | 12 | in_cubic (0.321) | 0.98 | 0.745 | -27.0 | 2.0 | seco | corte | 0 |
| 146 | semana6a8lasaudiometrias e | 277.407 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 149 | preguntandoquécambi6 | 283.84 | fundido+sube+escala | 14 | out_cubic (0.208) | 0.5 | 0.665 | 56.0 | 6.0 | seco | escala | 20 |
| 152 | claveparalasaluddelnervio  | 289.807 | fundido+entra_der+escala | 4 | lineal (0.112) | 0.3 | 0.575 | 2.0 | 23.0 |  | fundido+sale_izq+escala | 4 |
| 154 | transdermicoquesepega exac | 293.707 | fundido+entra_izq+escala | 3 | in_cubic (0.198) | 0.34 | 0.588 | 1.0 | -27.0 |  | fundido+pop | 7 |
| 157 | auditivo fabricadobajo reg | 301.507 | fundido+pop | 3 | in_cubic (1.037) | 0.43 | 1.064 | 3.0 | 14.0 | seco | escala | 13 |
| 160 | mejoras garantia de 30 dia | 309.973 | fundido | 4 | lineal (0.183) | 0.48 | 1.039 | -1.0 | 4.0 | seco | corte | 0 |
| 163 | nonecesitaotraterapiaque e | 318.607 | pop | 16 | back_out (0.243) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 166 | tu oido necesita lo que ha | 325.64 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_der+pop | 19 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | Gingko biloba en pastillas | 0.0 | 2.833 | 2.83 | Ginkgo biloba en pastillas, te | 0 | 193 |  |
| 2 | 120mg STANDANDIZEDECTRACT | 0.0 | 0.4 | 0.4 | — |  |  | 0.0 |
| 5 | 120mg rtaBraloFurto | 0.673 | 1.133 | 0.46 | — |  |  | 0.67 |
| 8 | betaistina | 3.707 | 4.6 | 0.89 | betaistina. | -133 | -140 | 3.03 |
| 11 | hevistoatodosfracasar | 7.14 | 8.933 | 1.79 | todos fracasar. | -540 | 193 | 3.43 |
| 14 | 22anostratandoenfermedades | 12.007 | 14.3 | 2.29 | años tratando enfermedades | -393 | 620 | 4.87 |
| 16 | por qué todo lo que has pr | 15.607 | 17.4 | 1.79 | por qué todo lo que has probad | 107 | -480 | 3.6 |
| 19 | nn pacientes probar | 18.773 | 18.833 | 0.06 | — |  |  | 3.17 |
| 22 | solucionfallidanumerouno | 24.84 | 26.4 | 1.56 | Solución fallida | 0 | 600 | 6.07 |
| 25 | NQA nmA | 28.54 | 29.5 | 0.96 | — |  |  | 3.7 |
| 28 | webcualquierforodetinnitus | 32.407 | 35.367 | 2.96 | tinitus, toma ginkgo. | -1273 | -433 | 3.87 |
| 30 | tomarlo religiosamente dur | 36.807 | 39.9 | 3.09 | tomarlo religiosamente durante | 47 | -260 | 4.4 |
| 33 | el Gingkobilobamejorala mi | 44.64 | 47.3 | 2.66 | biloba mejora la microcirculac | -720 | -40 | 7.83 |
| 36 | noesunproblemadecirculacio | 50.573 | 54.333 | 3.76 | problema de circulación | -707 | 2153 | 5.93 |
| 39 | por el higado y al nervio  | 58.573 | 61.0 | 2.43 | por el hígado, y al nervio aud | -227 | 200 | 8.0 |
| 42 | lo poco que llega no es su | 65.84 | 68.133 | 2.29 | poco que llega no es suficient | -240 | -247 | 7.27 |
| 45 | después de que el Gingko | 72.84 | 73.967 | 1.13 | Después de que el ginkgo | -280 | 167 | 7.0 |
| 47 | desonido | 75.0 | 75.25 | 0.25 | de sonido. | -540 | -990 | 2.16 |
| 50 | generadoresquecuestancient | 79.807 | 81.7 | 1.89 | generadores que cuestan | -233 | 840 | 4.81 |
| 53 | para ensenarle al cerebro  | 83.773 | 86.033 | 2.26 | para enseñarle al cerebro a ig | -7 | 93 | 3.97 |
| 56 | elnervioauditivosigueinfla | 90.473 | 92.8 | 2.33 | nervio auditivo | -727 | 800 | 6.7 |
| 59 | enmascararelsintoma | 96.94 | 98.233 | 1.29 | enmascarar el | -160 | 513 | 6.47 |
| 61 | es comoponerle musica | 99.973 | 101.4 | 1.43 | Es como ponerle música | -647 | -60 | 3.03 |
| 64 | el motor se sigue rompiend | 104.84 | 106.033 | 1.19 | El motor se sigue rompiendo. | 0 | -267 | 4.87 |
| 67 | que supuestamenteredirige  | 112.74 | 115.033 | 2.29 | que supuestamente redirige el  | -160 | -107 | 7.9 |
| 70 | alasdossemanas | 117.807 | 118.767 | 0.96 | dos semanas | -313 | 107 | 5.07 |
| 73 | aqui esta porque falla | 122.54 | 123.6 | 1.06 | Aquí está por qué falla. | 100 | -340 | 4.73 |
| 76 | tunervio | 128.14 | 128.967 | 0.83 | Tu nervio | -440 | 47 | 5.6 |
| 78 | necesitaloscompuestoscorre | 131.773 | 133.2 | 1.43 | compuestos correctos | -607 | -40 | 3.63 |
| 81 | ciliadadanada | 136.84 | 137.933 | 1.09 | ciliada dañada. | -140 | 213 | 5.07 |
| 84 | mientraslacausarealsiguein | 143.04 | 145.233 | 2.19 | sigue intacta dentro. | -1120 | 13 | 6.2 |
| 87 | recetadalanuevaesperanzapa | 150.873 | 153.433 | 2.56 | nueva esperanza para | -1167 | 693 | 7.83 |
| 90 | peronorestauralascelulasci | 158.173 | 160.733 | 2.56 | células ciliadas dañadas. | -1047 | 313 | 7.3 |
| 92 | no detiene el dano oxidati | 163.673 | 166.367 | 2.69 | No detiene el daño oxidativo q | -267 | 507 | 5.5 |
| 95 | gastando $300 al mes | 170.573 | 172.333 | 1.76 | gastando 300 dólares al mes, | -147 | 213 | 6.9 |
| 98 | todasseenfocanenloequivoca | 176.773 | 179.7 | 2.93 | lo equivocado. El ginkgo | -1107 | 80 | 6.2 |
| 101 | los audifonos compensan de | 184.64 | 186.633 | 1.99 | Los audífonos compensan desde  | -300 | -67 | 7.87 |
| 104 | ninguna trata el problema  | 190.14 | 191.733 | 1.59 | Ninguna trata el problema real | -380 | -47 | 5.5 |
| 107 | no perdiendose por el esto | 196.54 | 197.967 | 1.43 | no perdiéndose por el estómago | 140 | -93 | 6.4 |
| 109 | lleguen donde tienen que l | 199.373 | 200.567 | 1.19 | lleguen donde tienen que llega | -7 | -333 | 2.83 |
| 112 | quesirestauralasaluddelner | 204.073 | 206.133 | 2.06 | del nervio auditivo. | -1167 | -447 | 4.7 |
| 115 | transdermicadirectasobrela | 209.873 | 212.367 | 2.49 | transdérmica directa, sobre | -147 | 1007 | 5.8 |
| 118 | llega directo al oidointer | 217.173 | 218.767 | 1.59 | Llega directo al oído interno. | -207 | 27 | 7.3 |
| 121 | muestranquelaabsorcion tra | 222.773 | 225.433 | 2.66 | absorción transdérmica retroau | -747 | -87 | 5.6 |
| 123 | concentraciones que una pa | 226.14 | 228.133 | 1.99 | concentraciones que una pastil | 80 | -607 | 3.37 |
| 126 | losestudiosmuestranque sup | 233.573 | 235.0 | 1.43 | Los estudios muestran | -127 | 540 | 7.43 |
| 129 | supera al suplementoquerec | 238.173 | 240.733 | 2.56 | el suplemento que recetan. Mag | -407 | 53 | 4.6 |
| 132 | si llevas anos con poco ma | 244.14 | 246.233 | 2.09 | Si llevas años con poco magnes | -420 | 33 | 5.97 |
| 135 | llegaalascelulasqueloneces | 249.973 | 251.533 | 1.56 | — |  |  | 5.83 |
| 138 | el dano que ningun supleme | 257.74 | 259.833 | 2.09 | el daño que ningún suplemento  | -280 | -407 | 7.77 |
| 140 | restauranloquehaestadofall | 262.007 | 264.467 | 2.46 | estado fallando durante | -1033 | 627 | 4.27 |
| 143 | semana4lanieblamentalse le | 271.173 | 273.5 | 2.33 | mental se levanta. | -1307 | -220 | 9.17 |
| 146 | semana6a8lasaudiometrias e | 277.407 | 280.467 | 3.06 | las audiometrías empiezan | -1373 | 547 | 6.23 |
| 149 | preguntandoquécambi6 | 283.84 | 284.933 | 1.09 | preguntando qué | -80 | 353 | 6.43 |
| 152 | claveparalasaluddelnervio  | 289.807 | 292.467 | 2.66 | del nervio auditivo. | -833 | 887 | 5.97 |
| 154 | transdermicoquesepega exac | 293.707 | 296.367 | 2.66 | pega exactamente sobre | -1033 | 567 | 3.9 |
| 157 | auditivo fabricadobajo reg | 301.507 | 303.667 | 2.16 | auditivo. Fabricado bajo regul | -53 | -193 | 7.8 |
| 160 | mejoras garantia de 30 dia | 309.973 | 312.1 | 2.13 | mejoras. Garantía de 30 días. | -87 | -60 | 8.47 |
| 163 | nonecesitaotraterapiaque e | 318.607 | 320.967 | 2.36 | terapia que enmascare | -733 | 707 | 8.63 |
| 166 | tu oido necesita lo que ha | 325.64 | 328.0 | 2.36 | Tu oído necesita lo que ha ped | -20 | 180 | 7.03 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-711 y 663-1276
# transiciones detectadas con señal clara: 830
# n=830
# onset_ms (pico de cambio - inicio whisper de la palabra): media=5.9 mediana=0.0 min=-67 max=100
# height del pico (px), n=830: media=563.9 min=66 max=612 mediana=608.0
# width del pico (px), n=830: media=593.9 min=102 max=710 mediana=626.5
# duracion hasta asentar (ms desde el pico), n=471: media=149.7 min=67 max=333
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Gingko biloba en pasti | 59.9 | 75.5 | 60 | 2 | bajo_el_cuello | 39 | 331 | 433 | 471 | 874 |
| 2 | 120mg STANDANDIZEDECTR | 84.6 | 15.7 | 67 | 2 | bajo_el_cuello | 509 | 331 | 433 | 471 | 874 |
| 5 | 120mg rtaBraloFurto | 83.7 | 13.1 | 34 | 2 | bajo_el_cuello | 541 | 327 | 436 | 459 | 890 |
| 8 | betaistina | 58.4 | 22.2 | 57 | 1 | sobre_el_cuello | 0 | 359 | 417 | 506 | 827 |
| 11 | hevistoatodosfracasar | 59.9 | 54.8 | 52 | 1 | bajo_el_cuello | 116 | 311 | 461 | 433 | 919 |
| 14 | 22anostratandoenfermed | 59.9 | 79.2 | 60 | 2 | bajo_el_cuello | 39 | 143 | 522 | 273 | 874 |
| 16 | por qué todo lo que ha | 59.8 | 73.8 | 61 | 2 | bajo_el_cuello | 83 | 357 | 430 | 446 | 922 |
| 19 | nn pacientes probar | 61.8 | 50.8 | 85 | 1 | bajo_el_cuello | 143 | 343 | 433 | 437 | 926 |
| 22 | solucionfallidanumerou | 59.9 | 60.9 | 48 | 1 | bajo_el_cuello | 81 | 321 | 441 | 474 | 881 |
| 25 | NQA nmA | 83.9 | 8.4 | 64 | 2 | bajo_el_cuello | 508 | 333 | 442 | 471 | 883 |
| 28 | webcualquierforodetinn | 60.1 | 78.6 | 63 | 2 | sin_cara |  |  |  |  |  |
| 30 | tomarlo religiosamente | 59.8 | 78.5 | 61 | 2 | bajo_el_cuello | 45 | 372 | 413 | 444 | 884 |
| 33 | el Gingkobilobamejoral | 59.9 | 57.9 | 57 | 2 | bajo_el_cuello | 77 | 341 | 437 | 435 | 910 |
| 36 | noesunproblemadecircul | 60.1 | 74.1 | 62 | 2 | sin_cara |  |  |  |  |  |
| 39 | por el higado y al ner | 60.0 | 77.9 | 67 | 2 | bajo_el_cuello | 13 | 358 | 418 | 448 | 854 |
| 42 | lo poco que llega no e | 59.9 | 75.1 | 64 | 2 | bajo_el_cuello | 52 | 338 | 435 | 466 | 891 |
| 45 | después de que el Ging | 60.0 | 58.4 | 65 | 1 | bajo_el_cuello | 86 | 308 | 473 | 446 | 893 |
| 47 | desonido | 61.6 | 22.8 | 51 | 1 | bajo_el_cuello | 68 | 315 | 451 | 472 | 836 |
| 50 | generadoresquecuestanc | 59.9 | 74.6 | 60 | 2 | bajo_el_cuello | 99 | 353 | 435 | 451 | 936 |
| 53 | para ensenarle al cere | 59.8 | 77.9 | 60 | 2 | bajo_el_cuello | 79 | 354 | 430 | 428 | 918 |
| 56 | elnervioauditivosiguei | 60.0 | 73.7 | 54 | 1 | bajo_el_cuello | 84 | 333 | 449 | 456 | 886 |
| 59 | enmascararelsintoma | 60.0 | 50.8 | 50 | 1 | bajo_el_cuello | 83 | 342 | 440 | 453 | 884 |
| 61 | es comoponerle musica | 59.9 | 55.0 | 62 | 1 | bajo_el_cuello | 61 | 350 | 433 | 463 | 868 |
| 64 | el motor se sigue romp | 60.1 | 63.5 | 58 | 1 | bajo_el_cuello | 54 | 389 | 388 | 475 | 856 |
| 67 | que supuestamenteredir | 59.9 | 67.8 | 60 | 2 | bajo_el_cuello | 105 | 317 | 478 | 432 | 942 |
| 70 | alasdossemanas | 60.0 | 41.7 | 50 | 1 | bajo_el_cuello | 28 | 324 | 443 | 490 | 829 |
| 73 | aqui esta porque falla | 59.9 | 48.3 | 63 | 1 | bajo_el_cuello | 77 | 326 | 433 | 471 | 884 |
| 76 | tunervio | 60.0 | 19.8 | 50 | 1 | bajo_el_cuello | 122 | 346 | 436 | 436 | 923 |
| 78 | necesitaloscompuestosc | 59.9 | 78.3 | 54 | 1 | bajo_el_cuello | 99 | 333 | 439 | 454 | 902 |
| 81 | ciliadadanada | 59.9 | 32.4 | 55 | 1 | bajo_el_cuello | 76 | 322 | 438 | 474 | 881 |
| 84 | mientraslacausarealsig | 59.8 | 78.3 | 60 | 2 | bajo_el_cuello | 27 | 320 | 458 | 466 | 863 |
| 87 | recetadalanuevaesperan | 60.0 | 75.5 | 58 | 2 | bajo_el_cuello | 34 | 362 | 416 | 472 | 867 |
| 90 | peronorestauralascelul | 59.8 | 79.6 | 60 | 2 | bajo_el_cuello | 67 | 336 | 437 | 426 | 906 |
| 92 | no detiene el dano oxi | 60.0 | 77.6 | 58 | 2 | bajo_el_cuello | 118 | 328 | 438 | 433 | 951 |
| 95 | gastando $300 al mes | 59.9 | 49.9 | 73 | 1 | bajo_el_cuello | 68 | 330 | 434 | 473 | 881 |
| 98 | todasseenfocanenloequi | 60.1 | 78.0 | 64 | 2 | bajo_el_cuello | 23 | 341 | 420 | 468 | 860 |
| 101 | los audifonos compensa | 59.9 | 73.0 | 62 | 2 | bajo_el_cuello | 111 | 339 | 441 | 427 | 950 |
| 104 | ninguna trata el probl | 60.0 | 66.7 | 65 | 1 | bajo_el_cuello | 79 | 330 | 448 | 456 | 885 |
| 107 | no perdiendose por el  | 59.9 | 72.8 | 63 | 1 | bajo_el_cuello | 79 | 360 | 430 | 467 | 885 |
| 109 | lleguen donde tienen q | 60.0 | 69.9 | 65 | 1 | bajo_el_cuello | 59 | 366 | 421 | 468 | 866 |
| 112 | quesirestauralasaludde | 59.8 | 74.2 | 61 | 2 | bajo_el_cuello | 101 | 357 | 433 | 445 | 940 |
| 115 | transdermicadirectasob | 60.1 | 74.6 | 60 | 2 | sobre_el_cuello | 0 | 323 | 443 | 470 | 830 |
| 118 | llega directo al oidoi | 60.0 | 60.7 | 58 | 1 | bajo_el_cuello | 100 | 342 | 427 | 453 | 905 |
| 121 | muestranquelaabsorcion | 59.8 | 60.2 | 58 | 2 | bajo_el_cuello | 60 | 328 | 434 | 440 | 897 |
| 123 | concentraciones que un | 60.0 | 73.8 | 63 | 2 | bajo_el_cuello | 28 | 327 | 446 | 455 | 865 |
| 126 | losestudiosmuestranque | 60.1 | 59.3 | 64 | 2 | bajo_el_cuello | 8 | 341 | 426 | 469 | 845 |
| 129 | supera al suplementoqu | 60.1 | 76.1 | 60 | 2 | bajo_el_cuello | 70 | 321 | 437 | 472 | 903 |
| 132 | si llevas anos con poc | 60.0 | 75.5 | 63 | 1 | bajo_el_cuello | 73 | 320 | 434 | 470 | 879 |
| 135 | llegaalascelulasquelon | 60.0 | 77.0 | 57 | 1 | bajo_el_cuello | 97 | 342 | 431 | 459 | 900 |
| 138 | el dano que ningun sup | 59.9 | 79.8 | 60 | 2 | bajo_el_cuello | 48 | 348 | 425 | 473 | 885 |
| 140 | restauranloquehaestado | 59.9 | 78.3 | 59 | 2 | bajo_el_cuello | 101 | 359 | 432 | 436 | 936 |
| 143 | semana4lanieblamentals | 60.1 | 64.7 | 60 | 2 | bajo_el_cuello | 40 | 344 | 423 | 432 | 873 |
| 146 | semana6a8lasaudiometri | 59.9 | 68.2 | 60 | 2 | bajo_el_cuello | 53 | 327 | 434 | 475 | 890 |
| 149 | preguntandoquécambi6 | 59.9 | 56.4 | 63 | 1 | bajo_el_cuello | 103 | 339 | 437 | 430 | 910 |
| 152 | claveparalasaluddelner | 59.9 | 64.3 | 57 | 2 | bajo_el_cuello | 49 | 321 | 434 | 471 | 882 |
| 154 | transdermicoquesepega  | 59.8 | 67.7 | 60 | 2 | bajo_el_cuello | 39 | 320 | 434 | 463 | 878 |
| 157 | auditivo fabricadobajo | 59.9 | 75.6 | 63 | 1 | bajo_el_cuello | 84 | 326 | 437 | 469 | 891 |
| 160 | mejoras garantia de 30 | 60.0 | 62.4 | 65 | 1 | bajo_el_cuello | 78 | 327 | 435 | 475 | 884 |
| 163 | nonecesitaotraterapiaq | 60.0 | 62.6 | 59 | 2 | bajo_el_cuello | 43 | 317 | 437 | 467 | 877 |
| 166 | tu oido necesita lo qu | 59.8 | 74.6 | 60 | 2 | bajo_el_cuello | 58 | 328 | 436 | 439 | 897 |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «Gingko biloba en pastillas, terapia desonido» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('Roboto-Light', 0.179), ('Figtree[wght]', 0.164), ('ZillaSlabHighlight-Regular', 0.156)]`
- familia_tal_cual: `[('K2D-Light', 0.374), ('ZillaSlabHighlight-Regular', 0.183), ('DidactGothic-Regular', 0.068)]`
- estilo_letra: `oscura`
- color_letra: `#2B1907`
- trazo_rel_alto_letra: `0.573`
- contorno_oscuro_px: `0`
- contorno_color: `#FBFBFA`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#FDFFFF', 'desvio': 105.7}`
- mayusculas: `False`

### #28 · «webcualquierforodetinnitustoma Gingko» · t=32.9
![28](recortes/ev28_32.90.png)

- familia_tinta: `[('Figtree[wght]', 0.401), ('Almarai-Light', 0.17), ('InterTight[wght]', 0.15)]`
- familia_tal_cual: `[('Figtree[wght]', 0.572), ('Rubik[wght]', 0.233), ('SpaceGrotesk[wght]', 0.04)]`
- estilo_letra: `oscura`
- color_letra: `#020202`
- trazo_rel_alto_letra: `0.356`
- contorno_oscuro_px: `0`
- contorno_color: `#F9F9F9`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 93.7}`
- mayusculas: `False`
- interlinea_rel: `1.09`
- tamano_renglones: `[0.0271, 0.0323]`
- medida_casa: `{'positivo': True, 'color': '#696966', 'contraste': 5.39, 'oscurece_anillo_1a6px': [-36.0, -21.0, -9.0, -3.3, -2.0, 0.0], 'sombra_corrida_px': [39.9, 4.8], 'alto_tinta_px': 37, 'ancho_tinta_px': 107}`

### #56 · «elnervioauditivosigueinflamado» · t=91.4
![56](recortes/ev56_91.40.png)

- familia_tinta: `[('DidactGothic-Regular', 0.85), ('Urbanist[wght]', 0.068), ('InstrumentSans[wdth,wght]', 0.031)]`
- familia_tal_cual: `[('InstrumentSans[wdth,wght]', 0.478), ('Thasadith-Bold', 0.188), ('DidactGothic-Regular', 0.114)]`
- estilo_letra: `oscura`
- color_letra: `#030303`
- trazo_rel_alto_letra: `0.063`
- contorno_oscuro_px: `0`
- contorno_color: `#FBFBFB`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 0.5}`
- mayusculas: `False`

### #84 · «mientraslacausarealsigueintacta dentro» · t=143.9
![84](recortes/ev84_143.90.png)

- familia_tinta: `[('Almarai-Light', 0.614), ('Krub-Regular', 0.158), ('Roboto-Light', 0.085)]`
- familia_tal_cual: `[('K2D-Light', 0.312), ('Figtree[wght]', 0.17), ('Krub-Regular', 0.148)]`
- estilo_letra: `oscura`
- color_letra: `#090909`
- trazo_rel_alto_letra: `0.066`
- contorno_oscuro_px: `0`
- contorno_color: `#F9F9F9`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 47.5}`
- mayusculas: `False`
- interlinea_rel: `1.24`
- tamano_renglones: `[0.0292, 0.0261]`

### #112 · «quesirestauralasaluddelnervio auditivo» · t=204.9
![112](recortes/ev112_204.90.png)

- familia_tinta: `[('KantumruyPro[wght]', 0.338), ('Almarai-Light', 0.32), ('Krub-Regular', 0.143)]`
- familia_tal_cual: `[('Figtree[wght]', 0.321), ('K2D-Light', 0.272), ('DidactGothic-Regular', 0.096)]`
- estilo_letra: `oscura`
- color_letra: `#0B0B0B`
- trazo_rel_alto_letra: `0.063`
- contorno_oscuro_px: `0`
- contorno_color: `#F9F9F9`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 44.8}`
- mayusculas: `False`
- interlinea_rel: `1.19`
- tamano_renglones: `[0.0312, 0.0281]`
- medida_casa: `no hay cuadro limpio cerca`

### #140 · «restauranloquehaestadofallando duranteanos» · t=262.9
![140](recortes/ev140_262.90.png)

- familia_tinta: `[('Krub-Regular', 0.28), ('KantumruyPro[wght]', 0.198), ('NewsCycle-Regular', 0.125)]`
- familia_tal_cual: `[('Englebert-Regular', 0.19), ('Urbanist[wght]', 0.164), ('Thasadith-Bold', 0.141)]`
- estilo_letra: `oscura`
- color_letra: `#050505`
- trazo_rel_alto_letra: `0.065`
- contorno_oscuro_px: `0`
- contorno_color: `#FAFAFA`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 51.2}`
- mayusculas: `False`
- interlinea_rel: `1.24`
- tamano_renglones: `[0.0292, 0.0261]`
- medida_casa: `{'positivo': True, 'color': '#D2A589', 'contraste': 2.18, 'oscurece_anillo_1a6px': [-19.7, -0.7, 0.0, 0.0, 0.3, 0.3], 'sombra_corrida_px': [29.5, 0.0], 'alto_tinta_px': 34, 'ancho_tinta_px': 168}`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | Gingko biloba en pastillas | 0.97 | 2.83 | 1.9 | True | — |  |
| 2 | 120mg STANDANDIZEDECTRACT |  | 0.4 | 1.05 | False | — |  |
| 5 | 120mg rtaBraloFurto |  | 0.46 | 0.75 | False | — |  |
| 8 | betaistina | 1.0 | 0.89 | 0.5 | True | — |  |
| 11 | hevistoatodosfracasar | 0.74 | 1.79 | 1.05 | True | — |  |
| 14 | 22anostratandoenfermedades | 0.8 | 2.29 | 1.55 | True | — |  |
| 16 | por qué todo lo que has pr | 0.99 | 1.79 | 1.7 | True | — |  |
| 19 | nn pacientes probar |  | 0.06 | 0.85 | False | — |  |
| 22 | solucionfallidanumerouno | 0.75 | 1.56 | 1.2 | True | — |  |
| 25 | NQA nmA |  | 0.96 | 0.5 | True | — |  |
| 28 | webcualquierforodetinnitus | 0.61 | 2.96 | 1.8 | True | — |  |
| 30 | tomarlo religiosamente dur | 0.99 | 3.09 | 1.65 | True | — |  |
| 33 | el Gingkobilobamejorala mi | 0.85 | 2.66 | 1.9 | True | — |  |
| 36 | noesunproblemadecirculacio | 0.74 | 3.76 | 1.65 | True | — |  |
| 39 | por el higado y al nervio  | 1.0 | 2.43 | 1.75 | True | el, higado, y, al, nervio, auditivo, le, llega | #C56331 |
| 42 | lo poco que llega no es su | 0.95 | 2.29 | 2.05 | True | — |  |
| 45 | después de que el Gingko | 0.96 | 1.13 | 1.0 | True | — |  |
| 47 | desonido | 0.94 | 0.25 | 0.5 | False | — |  |
| 50 | generadoresquecuestancient | 0.69 | 1.89 | 1.85 | True | — |  |
| 53 | para ensenarle al cerebro  | 0.99 | 2.26 | 1.95 | True | — |  |
| 56 | elnervioauditivosigueinfla | 0.62 | 2.33 | 1.5 | True | — |  |
| 59 | enmascararelsintoma | 0.75 | 1.29 | 0.95 | True | — |  |
| 61 | es comoponerle musica | 0.98 | 1.43 | 0.95 | True | — |  |
| 64 | el motor se sigue rompiend | 1.0 | 1.19 | 1.15 | True | — |  |
| 67 | que supuestamenteredirige  | 0.99 | 2.29 | 1.55 | True | — |  |
| 70 | alasdossemanas | 0.8 | 0.96 | 0.7 | True | — |  |
| 73 | aqui esta porque falla | 0.98 | 1.06 | 0.95 | True | — |  |
| 76 | tunervio | 0.94 | 0.83 | 0.5 | True | — |  |
| 78 | necesitaloscompuestoscorre | 0.76 | 1.43 | 1.5 | False | — |  |
| 81 | ciliadadanada | 0.96 | 1.09 | 0.65 | True | — |  |
| 84 | mientraslacausarealsiguein | 0.66 | 2.19 | 1.85 | True | — |  |
| 87 | recetadalanuevaesperanzapa | 0.61 | 2.56 | 1.9 | True | — |  |
| 90 | peronorestauralascelulasci | 0.72 | 2.56 | 1.95 | True | — |  |
| 92 | no detiene el dano oxidati | 0.9 | 2.69 | 2.15 | True | — |  |
| 95 | gastando $300 al mes | 0.83 | 1.76 | 0.65 | True | — |  |
| 98 | todasseenfocanenloequivoca | 0.69 | 2.93 | 1.8 | True | — |  |
| 101 | los audifonos compensan de | 1.0 | 1.99 | 1.55 | True | audifonos | #BB825E |
| 104 | ninguna trata el problema  | 1.0 | 1.59 | 1.3 | True | — |  |
| 107 | no perdiendose por el esto | 1.0 | 1.43 | 1.3 | True | — |  |
| 109 | lleguen donde tienen que l | 1.0 | 1.19 | 1.35 | False | — |  |
| 112 | quesirestauralasaluddelner | 0.63 | 2.06 | 1.85 | True | — |  |
| 115 | transdermicadirectasobrela | 0.67 | 2.49 | 2.25 | True | — |  |
| 118 | llega directo al oidointer | 0.98 | 1.59 | 1.25 | True | — |  |
| 121 | muestranquelaabsorcion tra | 0.84 | 2.66 | 2.4 | True | — |  |
| 123 | concentraciones que una pa | 0.99 | 1.99 | 2.1 | False | — |  |
| 126 | losestudiosmuestranque sup | 0.73 | 1.43 | 1.5 | False | — |  |
| 129 | supera al suplementoquerec | 0.88 | 2.56 | 1.8 | True | — |  |
| 132 | si llevas anos con poco ma | 1.0 | 2.09 | 1.35 | True | — |  |
| 135 | llegaalascelulasqueloneces |  | 1.56 | 1.5 | True | — |  |
| 138 | el dano que ningun supleme | 1.0 | 2.09 | 1.8 | True | — |  |
| 140 | restauranloquehaestadofall | 0.68 | 2.46 | 2.05 | True | — |  |
| 143 | semana4lanieblamentalse le | 0.67 | 2.33 | 1.45 | True | — |  |
| 146 | semana6a8lasaudiometrias e | 0.73 | 3.06 | 1.9 | True | — |  |
| 149 | preguntandoquécambi6 | 0.8 | 1.09 | 0.95 | True | — |  |
| 152 | claveparalasaluddelnervio  | 0.6 | 2.66 | 2.0 | True | — |  |
| 154 | transdermicoquesepega exac | 0.61 | 2.66 | 2.3 | True | — |  |
| 157 | auditivo fabricadobajo reg | 0.99 | 2.16 | 1.55 | True | — |  |
| 160 | mejoras garantia de 30 dia | 1.0 | 2.13 | 1.05 | True | — |  |
| 163 | nonecesitaotraterapiaque e | 0.62 | 2.36 | 2.1 | True | — |  |
| 166 | tu oido necesita lo que ha | 0.99 | 2.36 | 1.9 | True | — |  |


## Límites

- se midió una muestra de 60 eventos de 169 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
