# Texto de la referencia · f6.mp4

- duración 73.33 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (58 con curva de entrada medible)
- datos reusados del caché: OCR de e6813e763cc0d339\_analisis\_work_sin_gemini\f6\ocr_denso.json; transcripción f6.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 2, 'fundido': 19, 'fundido+sube+escala': 2, 'corte': 11, 'baja+pop': 3, 'fundido+entra_izq+pop': 1, 'fundido+entra_der+escala': 1, 'sube+pop': 2, 'fundido+entra_izq+escala': 1, 'fundido_corto': 3, 'fundido+pop': 3, 'fundido+baja+pop': 4, 'fundido+escala': 3, 'fundido+baja+escala': 3, 'fundido+sube+pop': 1, 'sube+escala': 1}
- **easings**: {'lineal': 16, 'out_quad': 6, 'n/a (corte)': 11, 'n/a (≤3 cuadros)': 1, 'in_cubic': 11, 'in_out_cubic': 1, 'in_quad': 4, 'out_cubic': 1, 'back_out': 7}
- **duración de entrada (cuadros)**: mediana 9 · rango 0-25
- **entrada − inicio de la palabra (ms)**: mediana -134 · rango -1847…1620
- **relación con la cabeza**: {'arriba_de_la_cabeza': 6, 'sobre_el_cuello': 3, 'bajo_el_cuello': 37, 'al_costado_de_la_cara': 11, 'sin_cara': 3}
- **y del centro del texto (%)**: mediana 78.1
- **familia (1.ª opción sobre la tinta)**: {'SchibstedGrotesk[wght]': 1, 'Almarai-Regular': 1, 'InterTight[wght]': 1, 'K2D-Medium': 1, 'jsMath-cmbx10': 1, 'Eater-Regular': 1}
- **lectura insuficiente**: 10
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.782, 'h_letra': 0.0354}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Cuando los pitidos te esta | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+pop | 7 |
| 1 | esto es lo que le pasaria  | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido | 3 |
| 2 | con unpitido en losoidos | 2.107 | fundido | 3 | lineal (0.159) | 0.46 | 1.0 | 0.0 | 0.0 | seco | fundido+pop | 5 |
| 3 | Tinicalm | 3.673 | fundido+sube+escala | 19 | out_quad (0.153) | 0.21 | 0.865 | 17.0 | 0.0 | seco | fundido | 18 |
| 5 | detras de la oreja cada di | 5.44 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 6 | Tinicalm | 6.64 | baja+pop | 22 | lineal (0.056) | 0.65 | 1.164 | -83.0 | -2.0 |  | sale_arriba+pop | 18 |
| 7 | durante30dias | 6.64 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 8 | desde el primer parche su  | 7.773 | fundido+entra_izq+pop | 2 | n/a (≤3 cuadros) (None) | 0.25 | 1.487 | -26.0 | -76.5 |  | fundido+sale_arriba+pop | 23 |
| 10 | el ginkgo reactiva la circ | 11.707 | fundido+entra_der+escala | 18 | out_quad (0.15) | 0.63 | 0.318 | 5.0 | 40.0 | seco | fundido | 4 |
| 11 | y empieza a bajar la infla | 13.84 | fundido | 4 | lineal (0.184) | 0.48 | 1.0 | 0.0 | 0.0 |  | corte | 0 |
| 12 | sienteunaliviosutil | 15.573 | sube+pop | 20 | in_cubic (0.173) | 1.0 | 0.731 | 21.0 | 0.0 | seco | fundido | 7 |
| 14 | despues de una semana la b | 20.307 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido+pierde_palabras | 2 |
| 15 | esta llevando oxigeno a la | 22.173 | fundido | 2 | lineal (0.131) | 0.4 | 1.0 | 0.0 | 0.0 |  | pop | 16 |
| 16 | el pitido molesta menos du | 24.107 | baja+pop | 10 | in_cubic (0.906) | 0.99 | 1.35 | -32.9 | 0.0 | seco | corte | 0 |
| 17 | se concentra mejor esta ma | 26.107 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | sale_abajo+escala | 13 |
| 19 | magnesio calma el nervio q | 29.64 | fundido+sube+escala | 20 | in_cubic (0.355) | 0.42 | 0.711 | 39.0 | 0.0 |  | fundido+sale_der+pop | 5 |
| 20 | sobreexcitado | 31.54 | fundido+entra_izq+escala | 7 | in_out_cubic (0.181) | 0.49 | 0.239 | -65.2 | -68.2 | seco | fundido | 8 |
| 21 | las noches mejoran | 32.573 | fundido | 8 | in_cubic (0.226) | 0.32 | 1.0 | 0.0 | 0.0 | seco | fundido | 13 |
| 23 | menosveces | 33.773 | fundido | 7 | in_quad (0.229) | 0.38 | 1.0 | 0.0 | 0.0 | zoom | corte | 0 |
| 24 | después de tres semanas el | 36.24 | fundido_corto | 8 | out_cubic (0.228) | 0.69 | 1.0 | 0.0 | 0.0 | seco | corte | 2 |
| 25 | protege la zona para que e | 37.773 | fundido+pop | 14 | back_out (0.12) | 0.27 | 1.0 | 0.0 | 0.0 | seco | fundido | 12 |
| 26 | su cabeza se siente ligera | 40.54 | corte | 0 | n/a (corte) (None) | 1.0 | 0.983 | 1.0 | 0.0 | seco | fundido | 8 |
| 28 | una noche apaga la tele y  | 43.607 | fundido | 9 | lineal (0.242) | 0.43 | 1.0 | 0.0 | 0.0 | zoom | corte | 0 |
| 29 | primera vez en dos anos | 46.64 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido | 9 |
| 30 | al dia 30 sus dias son otr | 47.607 | fundido | 9 | lineal (0.248) | 0.42 | 1.0 | 0.0 | 0.0 |  | fundido | 8 |
| 32 | ya no piensa en el pitido  | 52.307 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 33 | no cambio nada de su vida | 54.007 | fundido | 5 | lineal (0.204) | 0.43 | 1.036 | 0.0 | -1.2 | seco | corte | 0 |
| 34 | solo calmo el nervio que l | 55.84 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 35 | prueba a Tini | 58.14 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 37 | Tinicalm | 59.407 | fundido+baja+pop | 14 | in_cubic (0.374) | 0.61 | 1.03 | -31.0 | 5.0 | seco | sale_der+escala | 18 |
| 38 | byFloravance | 59.407 | fundido | 14 | lineal (0.089) | 0.24 | 1.007 | 1.0 | 0.0 | seco | sale_abajo+escala | 19 |
| 39 | 12Piezas | 59.14 | fundido | 21 | out_quad (0.18) | 0.23 | 0.985 | -4.0 | 0.0 |  | sale_arriba+pop | 21 |
| 41 | Dolorde Ofdo | 59.373 | fundido | 14 | back_out (0.165) | 0.25 | 1.031 | 3.0 | -2.0 | seco | fundido | 11 |
| 42 | Efcctivo ySoguro | 59.307 | fundido+baja+pop | 12 | out_quad (0.143) | 0.19 | 0.698 | -17.4 | 0.8 | seco | fundido_corto | 18 |
| 43 | con 30 dias de garantia y  | 60.34 | fundido | 3 | lineal (0.173) | 0.41 | 1.0 | 0.0 | 0.0 |  | corte | 0 |
| 44 | opiO | 60.673 | fundido+escala | 9 | in_cubic (1.185) | 0.24 | 0.95 | 8.0 | -0.3 |  | fundido+pop | 9 |
| 46 | byFlorovance | 61.94 | baja+pop | 9 | in_cubic (0.189) | 0.7 | 1.259 | -26.0 | -4.0 | seco | pop | 21 |
| 47 | lleva dos cajas y llévate  | 62.507 | fundido | 9 | lineal (0.229) | 0.49 | 1.0 | 0.0 | 0.0 | desenfoque | fundido+sale_abajo+escala | 23 |
| 48 | Tinicalm | 64.473 | fundido_corto | 10 | back_out (0.213) | 0.82 | 1.004 | -0.9 | -2.3 | seco | corte | 2 |
| 50 | Tinicalm | 64.473 | sube+pop | 9 | in_quad (0.084) | 1.0 | 1.077 | 15.0 | 0.0 | desenfoque | fundido_corto | 4 |
| 51 | Perdida | 66.273 | fundido | 3 | lineal (0.105) | 0.35 | 0.995 | 4.4 | 0.0 |  | fundido+sale_arriba+pop | 5 |
| 52 | si todavia vesel boton de  | 65.607 | fundido+baja+pop | 21 | in_cubic (0.564) | 0.54 | 2.548 | -96.0 | 0.0 | desenfoque | fundido | 5 |
| 53 | Doide Oido | 66.44 | fundido+baja+escala | 13 | lineal (0.447) | 0.19 | 0.447 | -20.9 | 2.0 |  | corte | 0 |
| 55 | Elecilio | 66.773 | fundido+escala | 18 | back_out (0.125) | 0.15 | 0.885 | -13.0 | -2.0 |  | fundido+sale_abajo+pop | 21 |
| 56 | Perdta | 66.773 | fundido+sube+pop | 18 | lineal (0.254) | 0.17 | 1.137 | 14.6 | 0.0 |  | fundido+sale_abajo+pop | 18 |
| 57 | Dolorde | 66.807 | fundido+baja+pop | 17 | in_quad (0.099) | 0.16 | 1.032 | -60.0 | -1.7 |  | fundido_corto | 7 |
| 59 | ployad | 67.54 | fundido+baja+escala | 22 | in_quad (0.091) | 0.28 | 0.728 | -33.6 | 0.0 |  | fundido_corto | 23 |
| 60 | Efveliro | 68.373 | fundido | 14 | lineal (0.265) | 0.5 | 1.0 | 0.0 | 0.0 | seco | fundido+pop | 14 |
| 61 | Perdia | 68.373 | fundido | 14 | out_quad (0.182) | 0.47 | 1.0 | 0.0 | -2.0 | seco | fundido | 14 |
| 62 | Aeti | 68.107 | fundido | 13 | in_cubic (0.129) | 0.21 | 0.992 | -1.0 | 1.0 |  | fundido | 5 |
| 64 | byFloravance | 68.54 | corte | 0 | n/a (corte) (None) | 1.0 | 0.999 | -0.1 | 0.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 65 | Efectivo | 68.54 | corte | 0 | n/a (corte) (None) | 1.02 | 1.017 | -0.6 | 0.0 | desenfoque | fundido+escala | 4 |
| 66 | Garantia de30 dias | 68.54 | fundido_corto | 25 | back_out (0.253) | 0.84 | 1.046 | 10.0 | -2.0 | seco | fundido+sale_arriba+escala | 20 |
| 68 | PideloenFloravance.com | 68.54 | fundido+pop | 25 | lineal (0.186) | 0.53 | 1.057 | -8.0 | 0.0 | seco | fundido+sale_arriba+pop | 6 |
| 69 | Haz clic en el boton de MA | 69.407 | fundido | 8 | out_quad (0.12) | 0.34 | 0.963 | 5.0 | -14.0 |  | fundido+sale_abajo+pop | 5 |
| 70 | Ehviogratis | 69.373 | fundido+pop | 14 | back_out (0.763) | 0.29 | 0.926 | 1.0 | 1.0 |  | sale_arriba+escala | 10 |
| 71 | atis | 69.54 | fundido | 24 | lineal (0.251) | 0.28 | 1.0 | 0.0 | 0.0 |  | corte | 0 |
| 73 | Garantia de 30 dias Compra | 70.34 | sube+escala | 11 | in_cubic (0.324) | 0.94 | 0.362 | 24.0 | 12.0 | seco | fundido+escala | 16 |
| 74 | Madit | 71.04 | fundido+escala | 9 | in_cubic (0.274) | 0.2 | 0.707 | 2.0 | 0.0 | seco | corte | 1 |
| 75 | Compra 2unidadesy llevate  | 71.007 | fundido+baja+escala | 22 | back_out (0.168) | 0.21 | 0.766 | -29.7 | -4.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | Cuando los pitidos te esta | 0.0 | 3.9 | 3.9 | — |  |  |  |
| 1 | esto es lo que le pasaria  | 0.0 | 2.167 | 2.17 | Esto es lo que le pasaría a un | 0 | -53 | 0.0 |
| 2 | con unpitido en losoidos | 2.107 | 3.733 | 1.63 | un pitido en los oídos | -393 | 13 | 2.11 |
| 3 | Tinicalm | 3.673 | 6.333 | 2.66 | Tinnicolm | -1347 | 833 | 1.57 |
| 5 | detras de la oreja cada di | 5.44 | 6.6 | 1.16 | detrás de la oreja cada día, | -60 | -80 | 1.77 |
| 6 | Tinicalm | 6.64 | 7.8 | 1.16 | Tinnicolm | 1620 | 2300 | 1.2 |
| 7 | durante30dias | 6.64 | 7.367 | 0.73 | durante 30 | -120 | 87 | 0.0 |
| 8 | desde el primer parche su  | 7.773 | 9.467 | 1.69 | Desde el primer parche, su ner | -127 | -53 | 1.13 |
| 10 | el ginkgo reactiva la circ | 11.707 | 13.933 | 2.23 | kinko reactiva la circulación  | -573 | 173 | 3.93 |
| 11 | y empieza a bajar la infla | 13.84 | 15.3 | 1.46 | y empieza a bajar la inflamaci | 80 | -280 | 2.13 |
| 12 | sienteunaliviosutil | 15.573 | 17.2 | 1.63 | alivio sutil, | -647 | 20 | 1.73 |
| 14 | despues de una semana la b | 20.307 | 22.2 | 1.89 | Después de una semana, la bimp | 47 | 120 | 4.73 |
| 15 | esta llevando oxigeno a la | 22.173 | 23.9 | 1.73 | está llevando oxígeno a la zon | 93 | -40 | 1.87 |
| 16 | el pitido molesta menos du | 24.107 | 25.667 | 1.56 | El pitido molesta menos durant | -213 | 127 | 1.93 |
| 17 | se concentra mejor esta ma | 26.107 | 28.2 | 2.09 | Se concentra mejor. Está más t | -53 | -240 | 2.0 |
| 19 | magnesio calma el nervio q | 29.64 | 31.667 | 2.03 | magnesio calma el nervio que l | -280 | 47 | 3.53 |
| 20 | sobreexcitado | 31.54 | 32.8 | 1.26 | sobre excitado. | -80 | 100 | 1.9 |
| 21 | las noches mejoran | 32.573 | 33.967 | 1.39 | Las noches mejoran. | -347 | 147 | 1.03 |
| 23 | menosveces | 33.773 | 36.2 | 2.43 | menos veces. | -1847 | 20 | 1.2 |
| 24 | después de tres semanas el | 36.24 | 37.8 | 1.56 | Después de tres semanas, el ki | -300 | 40 | 2.47 |
| 25 | protege la zona para que e | 37.773 | 40.5 | 2.73 | protege la zona para que el pi | 13 | 240 | 1.53 |
| 26 | su cabeza se siente ligera | 40.54 | 41.967 | 1.43 | Su cabeza se siente ligera. | -180 | 187 | 2.77 |
| 28 | una noche apaga la tele y  | 43.607 | 46.167 | 2.56 | Una noche apaga la tele y se d | -473 | -353 | 3.07 |
| 29 | primera vez en dos anos | 46.64 | 47.867 | 1.23 | Primera vez en dos años. | -120 | 207 | 3.03 |
| 30 | al dia 30 sus dias son otr | 47.607 | 50.967 | 3.36 | día 30, sus días son otros. Du | -513 | 27 | 0.97 |
| 32 | ya no piensa en el pitido  | 52.307 | 53.967 | 1.66 | Ya no piensa en el pitido a to | -93 | -13 | 4.7 |
| 33 | no cambio nada de su vida | 54.007 | 55.3 | 1.29 | No cambió nada de su vida. | -373 | -120 | 1.7 |
| 34 | solo calmo el nervio que l | 55.84 | 57.767 | 1.93 | Sólo calmó el nervio que lleva | -140 | -153 | 1.83 |
| 35 | prueba a Tini | 58.14 | 58.9 | 0.76 | Prueba Tinny | 220 | -60 | 2.3 |
| 37 | Tinicalm | 59.407 | 61.9 | 2.49 | Tinny Calm | 747 | 2820 | 1.27 |
| 38 | byFloravance | 59.407 | 61.9 | 2.49 | Floravance | 147 | 2320 | 0.0 |
| 39 | 12Piezas | 59.14 | 61.9 | 2.76 | — |  |  | -0.27 |
| 41 | Dolorde Ofdo | 59.373 | 61.967 | 2.59 | — |  |  | 0.23 |
| 42 | Efcctivo ySoguro | 59.307 | 61.9 | 2.59 | — |  |  | -0.07 |
| 43 | con 30 dias de garantia y  | 60.34 | 62.467 | 2.13 | con 30 días de garantía y su m | 20 | -153 | 1.03 |
| 44 | opiO | 60.673 | 61.0 | 0.33 | — |  |  | 0.33 |
| 46 | byFlorovance | 61.94 | 64.433 | 2.49 | — |  |  | 1.27 |
| 47 | lleva dos cajas y llévate  | 62.507 | 65.967 | 3.46 | Lleva dos cajas y llévate una  | -433 | 127 | 0.57 |
| 48 | Tinicalm | 64.473 | 68.5 | 4.03 | — |  |  | 1.97 |
| 50 | Tinicalm | 64.473 | 68.5 | 4.03 | — |  |  | 0.0 |
| 51 | Perdida | 66.273 | 72.833 | 6.56 | — |  |  | 1.8 |
| 52 | si todavia vesel boton de  | 65.607 | 68.5 | 2.89 | Si todavía ves el botón de com | -533 | 160 | -0.67 |
| 53 | Doide Oido | 66.44 | 68.5 | 2.06 | — |  |  | 0.83 |
| 55 | Elecilio | 66.773 | 67.433 | 0.66 | — |  |  | 0.33 |
| 56 | Perdta | 66.773 | 67.367 | 0.59 | — |  |  | 0.0 |
| 57 | Dolorde | 66.807 | 68.5 | 1.69 | — |  |  | 0.03 |
| 59 | ployad | 67.54 | 68.5 | 0.96 | — |  |  | 0.73 |
| 60 | Efveliro | 68.373 | 68.8 | 0.43 | — |  |  | 0.83 |
| 61 | Perdia | 68.373 | 68.8 | 0.43 | Pero | -367 | -100 | 0.0 |
| 62 | Aeti | 68.107 | 68.5 | 0.39 | — |  |  | -0.27 |
| 64 | byFloravance | 68.54 | 72.75 | 4.21 | — |  |  | 0.43 |
| 65 | Efectivo | 68.54 | 72.833 | 4.29 | — |  |  | 0.0 |
| 66 | Garantia de30 dias | 68.54 | 69.467 | 0.93 | — |  |  | 0.0 |
| 68 | PideloenFloravance.com | 68.54 | 70.033 | 1.49 | — |  |  | 0.0 |
| 69 | Haz clic en el boton de MA | 69.407 | 72.833 | 3.43 | — |  |  | 0.87 |
| 70 | Ehviogratis | 69.373 | 70.3 | 0.93 | — |  |  | -0.03 |
| 71 | atis | 69.54 | 70.3 | 0.76 | — |  |  | 0.17 |
| 73 | Garantia de 30 dias Compra | 70.34 | 71.733 | 1.39 | — |  |  | 0.8 |
| 74 | Madit | 71.04 | 71.033 | -0.01 | — |  |  | 0.7 |
| 75 | Compra 2unidadesy llevate  | 71.007 | 72.75 | 1.74 | — |  |  | -0.03 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-719 y 525-716
# transiciones detectadas con señal clara: 211
# n=211
# onset_ms (pico de cambio - inicio whisper de la palabra): media=19.6 mediana=33.3 min=-67 max=100
# height del pico (px), n=211: media=186.0 min=5 max=190 mediana=190
# width del pico (px), n=211: media=575.5 min=135 max=718 mediana=594
# duracion hasta asentar (ms desde el pico), n=69: media=135.3 min=67 max=300
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Cuando los pitidos te  | 23.4 | 81.8 | 67 | 2 | arriba_de_la_cabeza | 46 | 504 | 193 | 562 | 493 |
| 1 | esto es lo que le pasa | 78.4 | 74.0 | 74 | 2 | sobre_el_cuello | 0 | 473 | 170 | 545 | 455 |
| 2 | con unpitido en losoid | 78.3 | 69.1 | 66 | 1 | bajo_el_cuello | 85 | 143 | 805 | 1112 | 535 |
| 3 | Tinicalm | 65.4 | 17.6 | 70 | 1 | bajo_el_cuello | 145 | 419 | 289 | 290 | 845 |
| 5 | detras de la oreja cad | 78.2 | 70.8 | 68 | 1 | bajo_el_cuello | 295 | 408 | 269 | 337 | 747 |
| 6 | Tinicalm | 80.5 | 22.9 | 84 | 1 | bajo_el_cuello | 107 | 356 | 192 | 293 | 524 |
| 7 | durante30dias | 78.1 | 42.2 | 60 | 1 | bajo_el_cuello | 74 | 356 | 192 | 293 | 524 |
| 8 | desde el primer parche | 78.1 | 70.7 | 71 | 2 | bajo_el_cuello | 56 | 554 | 95 | 405 | 548 |
| 10 | el ginkgo reactiva la  | 78.1 | 77.1 | 66 | 2 | bajo_el_cuello | 30 | 140 | 807 | 1112 | 516 |
| 11 | y empieza a bajar la i | 78.0 | 54.6 | 73 | 2 | bajo_el_cuello | 15 | 123 | 806 | 1112 | 511 |
| 12 | sienteunaliviosutil | 78.2 | 52.0 | 58 | 1 | bajo_el_cuello | 93 | 138 | 803 | 1126 | 541 |
| 14 | despues de una semana  | 78.3 | 71.6 | 71 | 2 | bajo_el_cuello | 35 | 138 | 802 | 1120 | 523 |
| 15 | esta llevando oxigeno  | 78.2 | 69.8 | 74 | 2 | bajo_el_cuello | 39 | 136 | 805 | 1116 | 531 |
| 16 | el pitido molesta meno | 78.1 | 64.5 | 68 | 2 | bajo_el_cuello | 50 | 140 | 804 | 1116 | 538 |
| 17 | se concentra mejor est | 78.2 | 78.3 | 75 | 2 | bajo_el_cuello | 35 | 139 | 807 | 1114 | 529 |
| 19 | magnesio calma el nerv | 78.3 | 68.2 | 76 | 2 | bajo_el_cuello | 37 | 140 | 799 | 1111 | 529 |
| 20 | sobreexcitado | 78.1 | 38.0 | 61 | 1 | bajo_el_cuello | 73 | 137 | 806 | 1120 | 523 |
| 21 | las noches mejoran | 78.2 | 51.8 | 67 | 1 | bajo_el_cuello | 73 | 138 | 808 | 1119 | 525 |
| 23 | menosveces | 80.3 | 35.9 | 48 | 1 | bajo_el_cuello | 131 | 140 | 803 | 1126 | 533 |
| 24 | después de tres semana | 78.1 | 75.5 | 72 | 2 | bajo_el_cuello | 29 | 131 | 805 | 1116 | 520 |
| 25 | protege la zona para q | 78.2 | 73.5 | 72 | 2 | bajo_el_cuello | 26 | 138 | 798 | 1111 | 516 |
| 26 | su cabeza se siente li | 78.2 | 69.3 | 68 | 1 | bajo_el_cuello | 80 | 130 | 806 | 1120 | 532 |
| 28 | una noche apaga la tel | 78.2 | 76.9 | 69 | 2 | bajo_el_cuello | 32 | 131 | 803 | 1114 | 520 |
| 29 | primera vez en dos ano | 78.2 | 66.0 | 69 | 1 | bajo_el_cuello | 68 | 139 | 805 | 1117 | 522 |
| 30 | al dia 30 sus dias son | 78.0 | 73.1 | 67 | 2 | bajo_el_cuello | 37 | 135 | 805 | 1120 | 527 |
| 32 | ya no piensa en el pit | 78.1 | 71.1 | 73 | 2 | bajo_el_cuello | 292 | 525 | 241 | 384 | 786 |
| 33 | no cambio nada de su v | 78.1 | 72.3 | 60 | 1 | bajo_el_cuello | 72 | 131 | 807 | 1117 | 522 |
| 34 | solo calmo el nervio q | 78.1 | 65.6 | 74 | 2 | bajo_el_cuello | 18 | 131 | 804 | 1114 | 512 |
| 35 | prueba a Tini | 78.2 | 35.2 | 74 | 1 | bajo_el_cuello | 69 | 138 | 801 | 1116 | 525 |
| 37 | Tinicalm | 33.9 | 42.8 | 122 | 1 | arriba_de_la_cabeza | 404 | 138 | 806 | 1116 | 523 |
| 38 | byFloravance | 37.5 | 22.0 | 50 | 1 | arriba_de_la_cabeza | 370 | 138 | 806 | 1116 | 523 |
| 39 | 12Piezas | 59.6 | 10.9 | 48 | 1 | al_costado_de_la_cara | 392 | 138 | 806 | 1116 | 523 |
| 41 | Dolorde Ofdo | 65.6 | 9.6 | 33 | 2 | al_costado_de_la_cara | 434 | 138 | 806 | 1116 | 523 |
| 42 | Efcctivo ySoguro | 66.3 | 11.5 | 30 | 2 | al_costado_de_la_cara | 48 | 138 | 806 | 1116 | 523 |
| 43 | con 30 dias de garanti | 78.2 | 75.9 | 72 | 2 | bajo_el_cuello | 34 | 131 | 808 | 1119 | 525 |
| 44 | opiO | 66.4 | 6.5 | 30 | 1 | al_costado_de_la_cara | 450 | 131 | 806 | 1113 | 512 |
| 46 | byFlorovance | 64.9 | 16.3 | 44 | 1 | al_costado_de_la_cara | 361 | 138 | 805 | 1112 | 527 |
| 47 | lleva dos cajas y llév | 78.3 | 75.4 | 76 | 2 | bajo_el_cuello | 57 | 260 | 316 | 371 | 549 |
| 48 | Tinicalm | 40.1 | 23.5 | 154 | 1 | arriba_de_la_cabeza | 259 | 134 | 804 | 1107 | 509 |
| 50 | Tinicalm | 48.3 | 29.1 | 152 | 1 | arriba_de_la_cabeza | 103 | 134 | 804 | 1107 | 509 |
| 51 | Perdida | 65.9 | 6.1 | 19 | 2 | al_costado_de_la_cara | 244 | 139 | 806 | 1119 | 522 |
| 52 | si todavia vesel boton | 78.3 | 68.7 | 72 | 2 | bajo_el_cuello | 34 | 139 | 806 | 1119 | 522 |
| 53 | Doide Oido | 66.2 | 6.9 | 34 | 1 | al_costado_de_la_cara | 160 | 138 | 806 | 1115 | 517 |
| 55 | Elecilio | 66.3 | 8.1 | 50 | 1 | al_costado_de_la_cara | 386 | 140 | 798 | 1110 | 515 |
| 56 | Perdta | 68.3 | 8.3 | 52 | 1 | al_costado_de_la_cara | 536 | 140 | 798 | 1110 | 515 |
| 57 | Dolorde | 73.7 | 9.3 | 66 | 1 | sobre_el_cuello | 0 | 140 | 798 | 1110 | 515 |
| 59 | ployad | 77.0 | 9.8 | 64 | 1 | bajo_el_cuello | 47 | 135 | 799 | 1114 | 521 |
| 60 | Efveliro | 76.2 | 8.3 | 46 | 1 | bajo_el_cuello | 44 | 138 | 806 | 1118 | 524 |
| 61 | Perdia | 77.8 | 8.0 | 46 | 1 | bajo_el_cuello | 74 | 138 | 806 | 1118 | 524 |
| 62 | Aeti | 78.8 | 4.8 | 30 | 1 | bajo_el_cuello | 102 | 138 | 806 | 1118 | 524 |
| 64 | byFloravance | 45.6 | 13.5 | 36 | 1 | arriba_de_la_cabeza | 227 | 137 | 804 | 1121 | 527 |
| 65 | Efectivo | 65.9 | 6.3 | 19 | 1 | al_costado_de_la_cara | 122 | 137 | 804 | 1121 | 527 |
| 66 | Garantia de30 dias | 70.8 | 36.7 | 48 | 1 | sobre_el_cuello | 0 | 137 | 804 | 1121 | 527 |
| 68 | PideloenFloravance.com | 89.4 | 50.7 | 56 | 1 | bajo_el_cuello | 295 | 137 | 804 | 1121 | 527 |
| 69 | Haz clic en el boton d | 58.8 | 40.0 | 48 | 2 | al_costado_de_la_cara | 54 | 134 | 806 | 1118 | 515 |
| 70 | Ehviogratis | 84.0 | 22.8 | 44 | 1 | bajo_el_cuello | 186 | 134 | 806 | 1118 | 515 |
| 71 | atis | 80.9 | 5.7 | 48 | 1 | bajo_el_cuello | 132 | 135 | 807 | 1120 | 522 |
| 73 | Garantia de 30 dias Co | 82.1 | 50.7 | 68 | 5 | sin_cara |  |  |  |  |  |
| 74 | Madit | 66.6 | 5.0 | 20 | 1 | sin_cara |  |  |  |  |  |
| 75 | Compra 2unidadesy llev | 84.0 | 51.5 | 69 | 4 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «Cuando los pitidos te estan robando el silencio» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('SchibstedGrotesk[wght]', 0.663), ('Almarai-Light', 0.142), ('IBMPlexSansJP-Regular', 0.04)]`
- familia_tal_cual: `[('Akshar[wght]', 0.364), ('Mohave[wght]', 0.187), ('Abel-Regular', 0.177)]`
- estilo_letra: `oscura`
- color_letra: `#010202`
- trazo_rel_alto_letra: `0.075`
- contorno_oscuro_px: `0`
- contorno_color: `#FAFBFB`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#FFFEFF', 'desvio': 39.4}`
- mayusculas: `False`
- medida_casa: `no hay cuadro limpio cerca`

### #11 · «y empieza a bajar la inflamacion» · t=14.4
![11](recortes/ev11_14.40.png)

- familia_tinta: `[('Almarai-Regular', 0.931), ('RethinkSans[wght]', 0.036), ('Roboto-Regular', 0.01)]`
- familia_tal_cual: `[('Almarai-Regular', 0.478), ('Kosugi-Regular', 0.358), ('Roboto-Regular', 0.052)]`
- estilo_letra: `oscura`
- color_letra: `#0F0902`
- trazo_rel_alto_letra: `0.232`
- contorno_oscuro_px: `0`
- contorno_color: `#F9F9F8`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 75.1}`
- mayusculas: `False`
- interlinea_rel: `1.19`
- tamano_renglones: `[0.0406, 0.0313]`
- medida_casa: `{'positivo': True, 'color': '#C5BFBA', 'contraste': 1.02, 'oscurece_anillo_1a6px': [-21.0, -8.0, -1.7, 0.0, 0.3, 1.0], 'sombra_corrida_px': [-11.8, -10.5], 'alto_tinta_px': 5, 'ancho_tinta_px': 25}`

### #23 · «menosveces» · t=34.4
![23](recortes/ev23_34.40.png)

- familia_tinta: `[('InterTight[wght]', 0.329), ('K2D-Medium', 0.195), ('Almarai-Regular', 0.119)]`
- familia_tal_cual: `[('Gabarito[wght]', 0.137), ('LexendDeca[wght]', 0.111), ('K2D-Medium', 0.081)]`
- estilo_letra: `oscura`
- color_letra: `#020202`
- trazo_rel_alto_letra: `0.089`
- contorno_oscuro_px: `0`
- contorno_color: `#FBFBFB`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 1.4}`
- mayusculas: `False`

### #35 · «prueba a Tini» · t=58.9
![35](recortes/ev35_58.90.png)

- familia_tinta: `[('K2D-Medium', 0.433), ('ZenMaruGothic-Medium', 0.167), ('ChakraPetch-Medium', 0.112)]`
- familia_tal_cual: `[('Archivo[wdth,wght]', 0.71), ('LondrinaSolid-Light', 0.144), ('Kosugi-Regular', 0.043)]`
- estilo_letra: `oscura`
- color_letra: `#010101`
- trazo_rel_alto_letra: `0.059`
- contorno_oscuro_px: `0`
- contorno_color: `#FCFCFC`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 0.9}`
- mayusculas: `False`
- medida_casa: `no hay cuadro limpio cerca`

### #48 · «Tinicalm» · t=64.9
![48](recortes/ev48_64.90.png)

- familia_tinta: `[('jsMath-cmbx10', 0.117), ('Phetsarath-Regular', 0.042), ('PressStart2P-Regular', 0.037)]`
- familia_tal_cual: `[('Redacted-Regular', 0.968), ('FlowBlock-Regular', 0.018), ('KarlaTamilUpright-Regular', 0.003)]`
- estilo_letra: `clara`
- color_letra: `#D0E0C5`
- trazo_rel_alto_letra: `0.122`
- contorno_oscuro_px: `0`
- contorno_color: `#B4D5B9`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#8EBDBF', 'desvio': 21.2}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#969CA4', 'contraste': 1.47, 'oscurece_anillo_1a6px': [-19.7, -7.3, -2.0, 0.3, 1.3, 1.7], 'sombra_corrida_px': [-4.2, -13.8], 'alto_tinta_px': 110, 'ancho_tinta_px': 181}`

### #60 · «Efveliro» · t=68.9
![60](recortes/ev60_68.90.png)

- familia_tinta: `[('Eater-Regular', 0.19), ('ChakraPetch-Medium', 0.148), ('TurretRoad-Bold', 0.098)]`
- familia_tal_cual: `[('Gabarito[wght]', 0.831), ('GothicA1-Bold', 0.022), ('RedditSans-SemiBold', 0.017)]`
- estilo_letra: `oscura`
- color_letra: `#010101`
- trazo_rel_alto_letra: `0.094`
- contorno_oscuro_px: `0`
- contorno_color: `#F9F9F9`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 2.7}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#FFFFFF', 'contraste': 19.91, 'oscurece_anillo_1a6px': [22.5, 33.3, 102.8, 212.3, 0.0, 0.0], 'sombra_corrida_px': [4.0, -1.9], 'alto_tinta_px': 42, 'ancho_tinta_px': 72}`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | Cuando los pitidos te esta |  | 3.9 | 2.0 | True | Cuando, los, pitidos, te, estan, robando, el | #D10E19 |
| 1 | esto es lo que le pasaria  | 1.0 | 2.17 | 2.15 | True | — |  |
| 2 | con unpitido en losoidos | 0.87 | 1.63 | 1.05 | True | — |  |
| 3 | Tinicalm | 0.82 | 2.66 | 0.5 | True | — |  |
| 5 | detras de la oreja cada di | 1.0 | 1.16 | 1.1 | True | — |  |
| 6 | Tinicalm | 0.82 | 1.16 | 0.5 | True | — |  |
| 7 | durante30dias | 0.78 | 0.73 | 0.55 | True | — |  |
| 8 | desde el primer parche su  | 1.0 | 1.69 | 1.35 | True | su, nervio | #427DB1 |
| 10 | el ginkgo reactiva la circ | 0.9 | 2.23 | 1.85 | True | — |  |
| 11 | y empieza a bajar la infla | 1.0 | 1.46 | 1.35 | True | — |  |
| 12 | sienteunaliviosutil | 0.71 | 1.63 | 0.95 | True | — |  |
| 14 | despues de una semana la b | 0.97 | 1.89 | 1.55 | True | — |  |
| 15 | esta llevando oxigeno a la | 0.99 | 1.73 | 1.95 | False | — |  |
| 16 | el pitido molesta menos du | 0.94 | 1.56 | 1.6 | False | — |  |
| 17 | se concentra mejor esta ma | 1.0 | 2.09 | 1.6 | True | — |  |
| 19 | magnesio calma el nervio q | 1.0 | 2.03 | 1.75 | True | — |  |
| 20 | sobreexcitado | 0.96 | 1.26 | 0.65 | True | — |  |
| 21 | las noches mejoran | 1.0 | 1.39 | 0.8 | True | — |  |
| 23 | menosveces | 0.95 | 2.43 | 0.5 | True | — |  |
| 24 | después de tres semanas el | 0.92 | 1.56 | 1.3 | True | — |  |
| 25 | protege la zona para que e | 1.0 | 2.73 | 2.1 | True | — |  |
| 26 | su cabeza se siente ligera | 1.0 | 1.43 | 1.1 | True | — |  |
| 28 | una noche apaga la tele y  | 0.99 | 2.56 | 1.9 | True | — |  |
| 29 | primera vez en dos anos | 1.0 | 1.23 | 0.95 | True | — |  |
| 30 | al dia 30 sus dias son otr | 0.94 | 3.36 | 1.75 | True | — |  |
| 32 | ya no piensa en el pitido  | 1.0 | 1.66 | 1.55 | True | — |  |
| 33 | no cambio nada de su vida | 1.0 | 1.29 | 1.0 | True | — |  |
| 34 | solo calmo el nervio que l | 1.0 | 1.93 | 2.0 | False | — |  |
| 35 | prueba a Tini | 0.8 | 0.76 | 0.55 | True | — |  |
| 37 | Tinicalm | 0.78 | 2.49 | 0.5 | True | — |  |
| 38 | byFloravance | 0.91 | 2.49 | 0.6 | True | — |  |
| 39 | 12Piezas |  | 2.76 | 0.5 | True | — |  |
| 41 | Dolorde Ofdo |  | 2.59 | 0.55 | True | — |  |
| 42 | Efcctivo ySoguro |  | 2.59 | 0.75 | True | — |  |
| 43 | con 30 dias de garantia y  | 1.0 | 2.13 | 1.85 | True | con, 30, dias, de, garantia, y, su, mayor, oferta, del | #A4B256 |
| 44 | opiO |  | 0.33 | 0.5 | False | — |  |
| 46 | byFlorovance |  | 2.49 | 0.6 | True | — |  |
| 47 | lleva dos cajas y llévate  | 1.0 | 3.46 | 2.2 | True | — |  |
| 48 | Tinicalm |  | 4.03 | 0.5 | True | — |  |
| 50 | Tinicalm |  | 4.03 | 0.5 | True | — |  |
| 51 | Perdida |  | 6.56 | 0.5 | True | — |  |
| 52 | si todavia vesel boton de  | 0.99 | 2.89 | 1.8 | True | stock | #F4C47F |
| 53 | Doide Oido |  | 2.06 | 0.5 | True | — |  |
| 55 | Elecilio |  | 0.66 | 0.5 | True | — |  |
| 56 | Perdta |  | 0.59 | 0.5 | True | — |  |
| 57 | Dolorde |  | 1.69 | 0.5 | True | — |  |
| 59 | ployad |  | 0.96 | 0.5 | True | — |  |
| 60 | Efveliro |  | 0.43 | 0.5 | False | — |  |
| 61 | Perdia | 0.6 | 0.43 | 0.5 | False | — |  |
| 62 | Aeti |  | 0.39 | 0.5 | False | — |  |
| 64 | byFloravance |  | 4.21 | 0.6 | True | — |  |
| 65 | Efectivo |  | 4.29 | 0.5 | True | — |  |
| 66 | Garantia de30 dias |  | 0.93 | 0.7 | True | — |  |
| 68 | PideloenFloravance.com |  | 1.49 | 1.05 | True | — |  |
| 69 | Haz clic en el boton de MA |  | 3.43 | 1.6 | True | — |  |
| 70 | Ehviogratis |  | 0.93 | 0.55 | True | — |  |
| 71 | atis |  | 0.76 | 0.5 | True | — |  |
| 73 | Garantia de 30 dias Compra |  | 1.39 | 4.15 | False | — |  |
| 74 | Madit |  | -0.01 | 0.5 | False | — |  |
| 75 | Compra 2unidadesy llevate  |  | 1.74 | 3.45 | False | — |  |


## Límites

- se midió una muestra de 60 eventos de 77 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
