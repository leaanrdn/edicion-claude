# Texto de la referencia · jj5.mp4

- duración 87.6 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (60 con curva de entrada medible)
- datos reusados del caché: OCR propio (140 s, CPU); transcripción jj5.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'corte': 33, 'fundido': 2, 'fundido_corto': 4, 'fundido+baja': 1, 'pop': 3, 'sube+escala': 2, 'baja+pop': 1, 'fundido+baja+pop': 4, 'sube+pop': 1, 'fundido+entra_der': 1, 'fundido+pop': 2, 'fundido+baja+escala': 1, 'escala': 1, 'fundido+escala': 3, 'fundido+sube+pop': 1}
- **easings**: {'n/a (corte)': 33, 'in_cubic': 15, 'back_out': 8, 'in_quad': 1, 'out_quad': 2, 'in_out_cubic': 1}
- **duración de entrada (cuadros)**: mediana 0 · rango 0-26
- **entrada − inicio de la palabra (ms)**: mediana -27 · rango -567…1453
- **relación con la cabeza**: {'bajo_el_cuello': 58, 'SOBRE_LA_CARA': 1, 'al_costado_de_la_cara': 1}
- **y del centro del texto (%)**: mediana 67.9
- **familia (1.ª opción sobre la tinta)**: {'Gantari[wght]': 2, 'PostNoBillsColombo-SemiBold': 1, 'Sen[wght]': 1, 'HankenGrotesk[wght]': 1, 'Manjari-Regular': 1}
- **lectura insuficiente**: 8
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.679, 'h_letra': 0.0448}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Tres | 0.973 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido_corto | 14 |
| 1 | Cuatro | 0.973 | fundido | 14 | in_cubic (0.241) | 0.2 | 0.981 | -2.0 | -0.0 | seco | fundido | 16 |
| 2 | Cinco | 1.973 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba+pop | 16 |
| 3 | cuantos contaste | 2.507 | corte | 0 | n/a (corte) (None) | 0.99 | 1.019 | 0.0 | 1.3 | seco | corte | 0 |
| 4 | si fueron | 4.307 | fundido_corto | 4 | back_out (0.141) | 0.9 | 1.033 | -1.0 | 0.0 | seco | pop | 18 |
| 5 | dos o mas | 4.907 | corte | 0 | n/a (corte) (None) | 0.97 | 1.0 | 0.0 | 0.0 |  | fundido | 24 |
| 7 | ocultoentu | 6.273 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 |  | pop | 8 |
| 8 | microcirculacion que | 7.073 | corte | 0 | n/a (corte) (None) | 0.94 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_abajo+escala | 18 |
| 9 | los conecta a todos | 8.307 | fundido_corto | 15 | back_out (0.211) | 0.91 | 1.016 | -7.0 | -2.0 |  | fundido+sale_arriba+pop | 23 |
| 10 | pero hay una sen al más y | 9.573 | fundido+baja | 23 | in_quad (0.242) | 0.36 | 1.026 | -19.0 | 0.0 | seco | corte | 0 |
| 11 | no puedes verla | 11.54 | pop | 21 | back_out (0.251) | 0.99 | 1.0 | 0.0 | 0.0 | seco | fundido_corto | 9 |
| 13 | ocurre | 17.307 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | sale_arriba+pop | 17 |
| 14 | en los vasos sanguineos | 17.307 | sube+escala | 17 | in_cubic (0.163) | 0.89 | 0.605 | 128.0 | 16.0 | seco | corte | 0 |
| 15 | mas delgados de | 18.607 | corte | 0 | n/a (corte) (None) | 0.97 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 16 | tu oido interno | 19.473 | baja+pop | 12 | in_cubic (0.282) | 1.0 | 1.543 | -53.0 | 0.0 | seco | corte | 0 |
| 17 | y la mayoria de los | 20.673 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | sale_arriba+pop | 15 |
| 18 | medicos la dejan pasar por | 21.74 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 20 | te dice | 25.373 | fundido+baja+pop | 14 | out_quad (0.071) | 0.52 | 0.947 | -77.7 | 10.0 | seco | fundido+escala | 11 |
| 21 | qué tan desnutrido y | 25.74 | corte | 0 | n/a (corte) (None) | 0.96 | 1.0 | 0.0 | 0.0 | seco | sale_abajo+pop | 21 |
| 22 | ahogado esta | 26.94 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 23 | tu nervio auditivo | 27.707 | corte | 0 | n/a (corte) (None) | 0.98 | 1.0 | 0.0 | 0.0 |  | corte | 0 |
| 24 | no solo hoy sino desde hac | 29.207 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | sale_abajo+escala | 22 |
| 26 | oxigeno ahi atras se estan | 33.24 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | sale_arriba+pop | 16 |
| 27 | cuerpo envia las | 35.207 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 |  | corte | 0 |
| 28 | advertencias que te | 36.04 | sube+pop | 22 | out_quad (0.235) | 0.97 | 0.422 | 100.2 | 0.0 | seco | corte | 0 |
| 29 | acabo de mostrar | 36.94 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 30 | la mayoria de la | 38.673 | corte | 0 | n/a (corte) (None) | 1.0 | 0.982 | -0.6 | 0.0 | zoom | corte | 0 |
| 31 | gente nunca lo ataca | 39.507 | corte | 0 | n/a (corte) (None) | 0.98 | 1.014 | -1.0 | 0.0 | seco | sale_abajo+escala | 22 |
| 33 | su medico puede notarlo | 41.173 | fundido+entra_der | 20 | in_out_cubic (0.242) | 0.33 | 1.012 | -8.1 | 22.0 |  | pop | 22 |
| 34 | pero nunca se sienta decir | 43.007 | fundido+baja+pop | 23 | in_cubic (0.459) | 0.41 | 1.386 | -101.5 | 4.0 |  | corte | 0 |
| 35 | esto es lo que esto | 45.407 | fundido_corto | 5 | back_out (0.156) | 0.93 | 0.973 | 2.0 | 0.0 | seco | sale_abajo+escala | 20 |
| 36 | realmente significa para t | 46.407 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 37 | realmente | 47.773 | corte | 0 | n/a (corte) (None) | 1.0 | 1.022 | -3.0 | 0.0 | seco | corte | 0 |
| 39 | que empiezan | 49.807 | fundido+baja+pop | 14 | in_cubic (0.712) | 0.49 | 1.108 | -31.7 | 6.0 | seco | corte | 0 |
| 40 | a escuchar ese | 50.573 | corte | 0 | n/a (corte) (None) | 0.98 | 1.008 | -0.2 | 0.0 |  | sale_abajo+escala | 23 |
| 41 | zumbido nunca logran | 51.507 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | sale_arriba+pop | 16 |
| 42 | bajarlo de volumen | 52.54 | fundido | 8 | in_cubic (0.213) | 0.22 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 43 | usan maquinas de ruido bla | 54.473 | fundido_corto | 3 | back_out (0.114) | 0.91 | 1.0 | 0.0 | 0.0 | seco | pop | 8 |
| 44 | compran suplementos | 56.607 | pop | 20 | back_out (0.23) | 0.94 | 1.0 | 0.0 | 0.0 | seco | fundido_corto | 12 |
| 46 | intentan todo lo que encue | 58.607 | sube+escala | 22 | in_cubic (0.242) | 0.97 | 0.405 | 110.0 | 0.0 | seco | fundido+sale_abajo+escala | 23 |
| 47 | y el pitido | 60.54 | fundido+pop | 22 | in_cubic (0.349) | 0.22 | 1.305 | 3.4 | -13.0 | seco | sale_abajo+escala | 16 |
| 48 | simplemente | 61.273 | corte | 0 | n/a (corte) (None) | 0.98 | 1.0 | 0.0 | 0.0 | seco | fundido+escala | 21 |
| 49 | nosemueve | 61.973 | pop | 12 | back_out (3.437) | 1.01 | 1.072 | -4.1 | -4.0 | seco | corte | 0 |
| 50 | luego la conversacion | 63.607 | corte | 0 | n/a (corte) (None) | 0.93 | 1.0 | 0.0 | 0.0 | seco | corte | 1 |
| 52 | cambia de vamos a darle ti | 65.707 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | fundido_corto | 22 |
| 53 | vas a tener que | 67.973 | fundido+baja+pop | 26 | in_cubic (0.179) | 0.51 | 1.088 | -24.0 | -6.0 | seco | sale_abajo+escala | 13 |
| 54 | acostumbrarte a vivir con  | 69.173 | corte | 0 | n/a (corte) (None) | 0.98 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 55 | hay razones | 71.473 | corte | 0 | n/a (corte) (None) | 0.93 | 1.0 | 0.0 | 0.0 | seco | sale_abajo+pop | 11 |
| 56 | muy especificas | 72.107 | fundido+pop | 21 | in_cubic (0.348) | 0.43 | 1.192 | -3.8 | -2.0 | seco | sale_arriba+pop | 17 |
| 57 | por las que ese | 72.807 | corte | 0 | n/a (corte) (None) | 0.99 | 0.987 | 0.4 | 0.0 | seco | corte | 0 |
| 59 | atascado en tu cabeza | 74.373 | corte | 0 | n/a (corte) (None) | 0.97 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 60 | y la mayoria no | 75.473 | fundido+baja+escala | 12 | in_cubic (0.494) | 0.52 | 0.495 | -38.0 | 9.7 | seco | corte | 0 |
| 61 | tienen nada que ver | 76.673 | escala | 18 | back_out (0.233) | 0.94 | 1.012 | -1.8 | -4.0 | seco | sale_arriba+pop | 16 |
| 62 | con envejecer | 77.773 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 63 | es un problema | 79.507 | corte | 0 | n/a (corte) (None) | 0.95 | 1.0 | 0.0 | 0.0 | seco | sale_izq | 9 |
| 65 | mayoria de los mé dicos | 81.14 | fundido+escala | 11 | in_cubic (0.354) | 0.45 | 0.455 | 5.0 | 3.0 | zoom | corte | 0 |
| 66 | no tienen | 82.473 | fundido+escala | 12 | in_cubic (0.33) | 0.42 | 0.353 | 1.2 | 3.0 | seco | fundido+sale_der+escala | 16 |
| 67 | tiempo de explicarte | 82.473 | fundido+escala | 12 | in_cubic (0.316) | 0.42 | 0.35 | 1.4 | 3.0 | seco | corte | 0 |
| 68 | la solucion | 84.473 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 |  | pop | 12 |
| 69 | transdermica | 85.14 | fundido+sube+pop | 22 | in_cubic (0.363) | 0.32 | 0.841 | 28.8 | -0.8 | seco | corte | 0 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | Tres | 0.973 | 1.4 | 0.43 | — |  |  |  |
| 1 | Cuatro | 0.973 | 1.933 | 0.96 | — |  |  | 0.0 |
| 2 | Cinco | 1.973 | 2.467 | 0.49 | — |  |  | 1.0 |
| 3 | cuantos contaste | 2.507 | 3.5 | 0.99 | ¿Cuántos contaste? | -93 | -60 | 0.53 |
| 4 | si fueron | 4.307 | 4.867 | 0.56 | Si fueron | -53 | -13 | 1.8 |
| 5 | dos o mas | 4.907 | 5.5 | 0.59 | dos o más, | 27 | -20 | 0.6 |
| 7 | ocultoentu | 6.273 | 7.033 | 0.76 | oculto en | 33 | 193 | 1.37 |
| 8 | microcirculacion que | 7.073 | 8.333 | 1.26 | microcirculación que | 53 | -127 | 0.8 |
| 9 | los conecta a todos | 8.307 | 9.967 | 1.66 | los conecta a todos. | -153 | 427 | 1.23 |
| 10 | pero hay una sen al más y | 9.573 | 11.5 | 1.93 | Pero hay una señal más y | -567 | -100 | 1.27 |
| 11 | no puedes verla | 11.54 | 12.433 | 0.89 | no puedes verla. | -60 | -227 | 1.97 |
| 13 | ocurre | 17.307 | 17.267 | -0.04 | Ocurre | 307 | -93 | 5.77 |
| 14 | en los vasos sanguineos | 17.307 | 18.567 | 1.26 | en los vasos sanguíneos | -53 | 127 | 0.0 |
| 15 | mas delgados de | 18.607 | 19.433 | 0.83 | más delgados de | 167 | 113 | 1.3 |
| 16 | tu oido interno | 19.473 | 20.3 | 0.83 | tu oído interno. | 153 | -220 | 0.87 |
| 17 | y la mayoria de los | 20.673 | 21.7 | 1.03 | Y la mayoría de los | -27 | 40 | 1.2 |
| 18 | medicos la dejan pasar por | 21.74 | 23.433 | 1.69 | médicos la dejan pasar por alt | 80 | -67 | 1.07 |
| 20 | te dice | 25.373 | 25.7 | 0.33 | te dice | -7 | -80 | 3.63 |
| 21 | qué tan desnutrido y | 25.74 | 26.9 | 1.16 | qué tan desnutrido y | -40 | 40 | 0.37 |
| 22 | ahogado esta | 26.94 | 27.667 | 0.73 | ahogado está | 80 | 87 | 1.2 |
| 23 | tu nervio auditivo | 27.707 | 28.733 | 1.03 | tu nervio auditivo. | 127 | -87 | 0.77 |
| 24 | no solo hoy sino desde hac | 29.207 | 31.467 | 2.26 | No sólo hoy, sino desde hace m | 387 | -273 | 1.5 |
| 26 | oxigeno ahi atras se estan | 33.24 | 34.767 | 1.53 | oxígeno ahí atrás se estanca, | 60 | -53 | 4.03 |
| 27 | cuerpo envia las | 35.207 | 36.0 | 0.79 | cuerpo envía las | -153 | -240 | 1.97 |
| 28 | advertencias que te | 36.04 | 36.9 | 0.86 | advertencias que te | -200 | -300 | 0.83 |
| 29 | acabo de mostrar | 36.94 | 37.767 | 0.83 | acabo de mostrar. | -260 | -253 | 0.9 |
| 30 | la mayoria de la | 38.673 | 39.467 | 0.79 | La mayoría de la | -7 | 27 | 1.73 |
| 31 | gente nunca lo ataca | 39.507 | 40.467 | 0.96 | gente nunca lo ataca | 67 | 107 | 0.83 |
| 33 | su medico puede notarlo | 41.173 | 42.967 | 1.79 | Su médico puede notarlo, | -467 | 7 | 1.67 |
| 34 | pero nunca se sienta decir | 43.007 | 44.833 | 1.83 | pero nunca se sienta a decirle | -273 | -47 | 1.83 |
| 35 | esto es lo que esto | 45.407 | 46.367 | 0.96 | Esto es lo que esto | -73 | 47 | 2.4 |
| 36 | realmente significa para t | 46.407 | 47.733 | 1.33 | realmente significa para ti. | 87 | -267 | 1.0 |
| 37 | realmente | 47.773 | 47.733 | -0.04 | realmente | 1453 | 913 | 1.37 |
| 39 | que empiezan | 49.807 | 50.533 | 0.73 | que empiezan | -213 | -187 | 2.03 |
| 40 | a escuchar ese | 50.573 | 51.467 | 0.89 | a escuchar ese | -147 | 107 | 0.77 |
| 41 | zumbido nunca logran | 51.507 | 52.767 | 1.26 | zumbido, nunca logran | 147 | -133 | 0.93 |
| 42 | bajarlo de volumen | 52.54 | 53.9 | 1.36 | bajarlo de volumen. | -360 | -280 | 1.03 |
| 43 | usan maquinas de ruido bla | 54.473 | 56.033 | 1.56 | Usan máquinas de ruido blanco. | -147 | -487 | 1.93 |
| 44 | compran suplementos | 56.607 | 57.6 | 0.99 | Compran suplementos | -213 | 0 | 2.13 |
| 46 | intentan todo lo que encue | 58.607 | 60.5 | 1.89 | Intentan todo lo que encuentra | 407 | 120 | 2.0 |
| 47 | y el pitido | 60.54 | 61.233 | 0.69 | Y el pitido | -300 | -127 | 1.93 |
| 48 | simplemente | 61.273 | 61.933 | 0.66 | simplemente | -87 | -87 | 0.73 |
| 49 | nosemueve | 61.973 | 62.7 | 0.73 | se mueve. | -307 | -500 | 0.7 |
| 50 | luego la conversacion | 63.607 | 64.7 | 1.09 | Luego, la conversación | 167 | -120 | 1.63 |
| 52 | cambia de vamos a darle ti | 65.707 | 67.933 | 2.23 | cambia de vamos a darle tiempo | 247 | -427 | 2.1 |
| 53 | vas a tener que | 67.973 | 69.133 | 1.16 | vas a tener que | -387 | -67 | 2.27 |
| 54 | acostumbrarte a vivir con  | 69.173 | 70.567 | 1.39 | acostumbrarte a vivir con eso. | -27 | -133 | 1.2 |
| 55 | hay razones | 71.473 | 72.067 | 0.59 | Hay razones | -47 | 7 | 2.3 |
| 56 | muy especificas | 72.107 | 72.767 | 0.66 | muy específicas | 47 | -113 | 0.63 |
| 57 | por las que ese | 72.807 | 73.567 | 0.76 | por las que ese | -73 | 7 | 0.7 |
| 59 | atascado en tu cabeza | 74.373 | 75.433 | 1.06 | atascado en tu cabeza. | 153 | 133 | 1.57 |
| 60 | y la mayoria no | 75.473 | 76.633 | 1.16 | Y la mayoría no | -467 | -67 | 1.1 |
| 61 | tienen nada que ver | 76.673 | 77.733 | 1.06 | tienen nada que ver | -27 | 13 | 1.2 |
| 62 | con envejecer | 77.773 | 78.5 | 0.73 | con envejecer. | 53 | -100 | 1.1 |
| 63 | es un problema | 79.507 | 80.033 | 0.53 | Es un problema | -13 | -147 | 1.73 |
| 65 | mayoria de los mé dicos | 81.14 | 82.433 | 1.29 | mayoría de los médicos | -360 | 113 | 1.63 |
| 66 | no tienen | 82.473 | 82.833 | 0.36 | no tienen | 153 | 113 | 1.33 |
| 67 | tiempo de explicarte | 82.473 | 83.767 | 1.29 | tiempo de explicarte. | -247 | -93 | 0.0 |
| 68 | la solucion | 84.473 | 85.1 | 0.63 | la solución | -167 | -40 | 2.0 |
| 69 | transdermica | 85.14 | 85.833 | 0.69 | transdérmica | 0 | 73 | 0.67 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 45-653 y 1123-1280
# transiciones detectadas con señal clara: 186
# n=186
# onset_ms (pico de cambio - inicio whisper de la palabra): media=7.3 mediana=0.0 min=-67 max=100
# height del pico (px), n=186: media=139.8 min=14 max=156 mediana=156.0
# width del pico (px), n=186: media=447.9 min=62 max=607 mediana=467.5
# duracion hasta asentar (ms desde el pico), n=125: media=132.0 min=67 max=333
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Tres | 67.8 | 19.4 | 94 | 1 | bajo_el_cuello | 367 | 310 | 567 | 522 | 1033 |
| 1 | Cuatro | 67.9 | 28.9 | 84 | 1 | SOBRE_LA_CARA | -14 | 364 | 316 | 592 | 458 |
| 2 | Cinco | 67.9 | 25.0 | 100 | 1 | al_costado_de_la_cara | 89 | 183 | 747 | 1127 | 505 |
| 3 | cuantos contaste | 67.8 | 71.9 | 76 | 1 | bajo_el_cuello | 224 | 406 | 444 | 603 | 880 |
| 4 | si fueron | 67.8 | 36.5 | 88 | 1 | bajo_el_cuello | 205 | 385 | 457 | 604 | 867 |
| 5 | dos o mas | 67.8 | 42.8 | 78 | 1 | bajo_el_cuello | 213 | 393 | 453 | 600 | 871 |
| 7 | ocultoentu | 67.9 | 49.6 | 74 | 1 | bajo_el_cuello | 222 | 403 | 446 | 595 | 876 |
| 8 | microcirculacion que | 68.3 | 67.7 | 92 | 2 | bajo_el_cuello | 132 | 403 | 440 | 582 | 834 |
| 9 | los conecta a todos | 67.8 | 55.9 | 90 | 2 | bajo_el_cuello | 198 | 419 | 440 | 596 | 906 |
| 10 | pero hay una sen al má | 68.1 | 73.0 | 99 | 2 | bajo_el_cuello | 193 | 399 | 452 | 600 | 905 |
| 11 | no puedes verla | 68.1 | 67.8 | 90 | 1 | bajo_el_cuello | 175 | 403 | 440 | 582 | 833 |
| 13 | ocurre | 68.1 | 27.6 | 68 | 1 | bajo_el_cuello | 242 | 397 | 449 | 595 | 888 |
| 14 | en los vasos sanguineo | 68.1 | 51.5 | 91 | 2 | bajo_el_cuello | 147 | 395 | 449 | 602 | 851 |
| 15 | mas delgados de | 67.9 | 71.8 | 92 | 1 | bajo_el_cuello | 203 | 403 | 448 | 589 | 865 |
| 16 | tu oido interno | 67.7 | 62.3 | 80 | 1 | bajo_el_cuello | 168 | 402 | 440 | 592 | 829 |
| 17 | y la mayoria de los | 67.8 | 65.5 | 95 | 2 | bajo_el_cuello | 152 | 394 | 445 | 582 | 867 |
| 18 | medicos la dejan pasar | 68.0 | 69.8 | 96 | 2 | bajo_el_cuello | 137 | 387 | 447 | 594 | 847 |
| 20 | te dice | 67.8 | 29.3 | 86 | 1 | bajo_el_cuello | 193 | 405 | 430 | 597 | 855 |
| 21 | qué tan desnutrido y | 68.0 | 53.3 | 97 | 2 | bajo_el_cuello | 176 | 404 | 445 | 600 | 888 |
| 22 | ahogado esta | 67.9 | 58.1 | 96 | 1 | bajo_el_cuello | 205 | 402 | 441 | 591 | 869 |
| 23 | tu nervio auditivo | 67.8 | 73.2 | 77 | 1 | bajo_el_cuello | 174 | 402 | 439 | 579 | 831 |
| 24 | no solo hoy sino desde | 67.8 | 77.6 | 89 | 2 | bajo_el_cuello | 120 | 403 | 436 | 576 | 828 |
| 26 | oxigeno ahi atras se e | 67.7 | 71.8 | 88 | 2 | bajo_el_cuello | 148 | 393 | 446 | 595 | 856 |
| 27 | cuerpo envia las | 68.0 | 69.2 | 94 | 1 | bajo_el_cuello | 194 | 400 | 439 | 580 | 856 |
| 28 | advertencias que te | 67.9 | 72.2 | 91 | 2 | bajo_el_cuello | 140 | 407 | 437 | 576 | 848 |
| 29 | acabo de mostrar | 67.9 | 74.1 | 74 | 1 | bajo_el_cuello | 203 | 407 | 439 | 588 | 857 |
| 30 | la mayoria de la | 68.0 | 66.9 | 86 | 1 | bajo_el_cuello | 176 | 395 | 444 | 585 | 834 |
| 31 | gente nunca lo ataca | 67.8 | 62.8 | 91 | 2 | bajo_el_cuello | 148 | 390 | 451 | 604 | 858 |
| 33 | su medico puede notarl | 67.8 | 72.6 | 89 | 2 | bajo_el_cuello | 214 | 411 | 450 | 590 | 922 |
| 34 | pero nunca se sienta d | 67.8 | 60.7 | 84 | 2 | bajo_el_cuello | 181 | 399 | 448 | 603 | 883 |
| 35 | esto es lo que esto | 67.8 | 59.1 | 91 | 2 | bajo_el_cuello | 155 | 401 | 448 | 605 | 864 |
| 36 | realmente significa pa | 68.1 | 64.4 | 90 | 2 | bajo_el_cuello | 161 | 398 | 452 | 604 | 863 |
| 37 | realmente | 65.3 | 42.4 | 72 | 1 | bajo_el_cuello | 132 | 402 | 439 | 584 | 834 |
| 39 | que empiezan | 68.0 | 59.0 | 89 | 1 | bajo_el_cuello | 197 | 410 | 439 | 587 | 855 |
| 40 | a escuchar ese | 67.9 | 62.6 | 72 | 1 | bajo_el_cuello | 207 | 397 | 450 | 602 | 859 |
| 41 | zumbido nunca logran | 68.2 | 64.3 | 96 | 2 | bajo_el_cuello | 164 | 402 | 446 | 585 | 870 |
| 42 | bajarlo de volumen | 67.7 | 42.1 | 87 | 2 | bajo_el_cuello | 156 | 402 | 440 | 578 | 863 |
| 43 | usan maquinas de ruido | 67.8 | 76.1 | 87 | 2 | bajo_el_cuello | 188 | 414 | 443 | 599 | 894 |
| 44 | compran suplementos | 68.2 | 53.9 | 86 | 2 | bajo_el_cuello | 186 | 399 | 450 | 605 | 882 |
| 46 | intentan todo lo que e | 68.1 | 68.0 | 93 | 2 | bajo_el_cuello | 196 | 410 | 450 | 600 | 902 |
| 47 | y el pitido | 68.0 | 42.2 | 108 | 1 | bajo_el_cuello | 194 | 394 | 444 | 589 | 862 |
| 48 | simplemente | 68.0 | 54.3 | 90 | 1 | bajo_el_cuello | 235 | 408 | 441 | 588 | 895 |
| 49 | nosemueve | 68.1 | 53.2 | 58 | 1 | bajo_el_cuello | 220 | 397 | 444 | 585 | 862 |
| 50 | luego la conversacion | 67.7 | 55.7 | 92 | 2 | bajo_el_cuello | 143 | 397 | 450 | 604 | 855 |
| 52 | cambia de vamos a darl | 68.0 | 73.9 | 91 | 2 | bajo_el_cuello | 196 | 402 | 447 | 580 | 902 |
| 53 | vas a tener que | 68.1 | 65.0 | 78 | 1 | bajo_el_cuello | 206 | 397 | 450 | 602 | 858 |
| 54 | acostumbrarte a vivir  | 68.2 | 68.7 | 89 | 2 | bajo_el_cuello | 176 | 399 | 451 | 589 | 876 |
| 55 | hay razones | 68.2 | 52.4 | 105 | 1 | bajo_el_cuello | 210 | 404 | 445 | 599 | 873 |
| 56 | muy especificas | 68.0 | 68.0 | 96 | 1 | bajo_el_cuello | 196 | 397 | 443 | 587 | 858 |
| 57 | por las que ese | 68.1 | 64.5 | 94 | 1 | bajo_el_cuello | 171 | 405 | 431 | 581 | 831 |
| 59 | atascado en tu cabeza | 68.0 | 62.0 | 85 | 2 | bajo_el_cuello | 137 | 404 | 441 | 584 | 837 |
| 60 | y la mayoria no | 68.0 | 65.5 | 100 | 1 | bajo_el_cuello | 195 | 402 | 444 | 603 | 860 |
| 61 | tienen nada que ver | 67.8 | 68.4 | 91 | 2 | bajo_el_cuello | 135 | 407 | 442 | 591 | 845 |
| 62 | con envejecer | 68.0 | 59.4 | 76 | 1 | bajo_el_cuello | 187 | 405 | 439 | 582 | 839 |
| 63 | es un problema | 68.1 | 65.6 | 90 | 1 | bajo_el_cuello | 203 | 394 | 454 | 605 | 861 |
| 65 | mayoria de los mé dico | 67.8 | 77.2 | 94 | 2 | bajo_el_cuello | 145 | 400 | 441 | 594 | 856 |
| 66 | no tienen | 67.9 | 39.8 | 82 | 1 | bajo_el_cuello | 197 | 401 | 442 | 591 | 855 |
| 67 | tiempo de explicarte | 67.9 | 43.2 | 93 | 2 | bajo_el_cuello | 118 | 405 | 435 | 586 | 829 |
| 68 | la solucion | 67.8 | 43.8 | 78 | 1 | bajo_el_cuello | 236 | 401 | 451 | 599 | 894 |
| 69 | transdermica | 67.8 | 54.3 | 74 | 1 | bajo_el_cuello | 209 | 393 | 449 | 594 | 865 |


## Eje 3 · Tipografía (recortes ajustados)

### #1 · «Cuatro» · t=1.9
![1](recortes/ev01_1.90.png)

- familia_tinta: `[('Gantari[wght]', 0.285), ('Lexend[wght]', 0.116), ('LexendDeca[wght]', 0.108)]`
- familia_tal_cual: `[('MontserratAlternates-Medium', 0.293), ('KumbhSans[YOPQ,wght]', 0.226), ('ZillaSlabHighlight-Regular', 0.181)]`
- estilo_letra: `clara`
- color_letra: `#FFFDFB`
- trazo_rel_alto_letra: `0.063`
- contorno_oscuro_px: `8`
- contorno_color: `#7B6B60`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#996655', 'desvio': 52.0}`
- mayusculas: `False`

### #13 · «ocurre» · t=17.4
![13](recortes/ev13_17.40.png)

- familia_tinta: `[('PostNoBillsColombo-SemiBold', 0.157), ('AnonymousPro-Bold', 0.127), ('Smokum-Regular', 0.035)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.985), ('ZillaSlabHighlight-Bold', 0.003), ('DelaGothicOne-Regular', 0.003)]`
- estilo_letra: `clara`
- color_letra: `#F9FEFF`
- trazo_rel_alto_letra: `0.076`
- contorno_oscuro_px: `8`
- contorno_color: `#677AAB`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#6D84C7', 'desvio': 70.6}`
- mayusculas: `False`

### #24 · «no solo hoy sino desde hace meses» · t=29.9
![24](recortes/ev24_29.90.png)

- familia_tinta: `[('Sen[wght]', 0.257), ('B612Mono-Regular', 0.229), ('HankenGrotesk[wght]', 0.125)]`
- familia_tal_cual: `[('Inconsolata-SemiExpanded', 0.704), ('K2D-Light', 0.062), ('Orbit-Regular', 0.042)]`
- estilo_letra: `clara`
- color_letra: `#FAFEFF`
- trazo_rel_alto_letra: `0.059`
- contorno_oscuro_px: `8`
- contorno_color: `#6676A0`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#637AAA', 'desvio': 41.4}`
- mayusculas: `False`
- interlinea_rel: `1.14`
- tamano_renglones: `[0.048, 0.0417]`

### #36 · «realmente significa para ti» · t=46.9
![36](recortes/ev36_46.90.png)

- familia_tinta: `[('HankenGrotesk[wght]', 0.217), ('Jost[wght]', 0.181), ('Amiko-Regular', 0.124)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.985), ('NotoSansRejang-Regular', 0.004), ('Redacted-Regular', 0.001)]`
- estilo_letra: `clara`
- color_letra: `#FAFEFF`
- trazo_rel_alto_letra: `0.058`
- contorno_oscuro_px: `8`
- contorno_color: `#6576A3`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#637BBC', 'desvio': 35.8}`
- mayusculas: `False`
- interlinea_rel: `1.13`
- tamano_renglones: `[0.0375, 0.0458]`
- medida_casa: `{'positivo': True, 'color': '#6A7BB5', 'contraste': 1.68, 'oscurece_anillo_1a6px': [-14.0, -1.8, 0.0, 0.0, -0.3, -0.3], 'sombra_corrida_px': [27.4, -31.2], 'alto_tinta_px': 130, 'ancho_tinta_px': 476}`

### #47 · «y el pitido» · t=61.4
![47](recortes/ev47_61.40.png)

- familia_tinta: `[('Manjari-Regular', 0.519), ('TiltNeon[XROT,YROT]', 0.155), ('Niramit-Regular', 0.131)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.993), ('ZillaSlabHighlight-Bold', 0.004), ('MontserratSubrayada-Regular', 0.002)]`
- estilo_letra: `clara`
- color_letra: `#FAFEFF`
- trazo_rel_alto_letra: `0.05`
- contorno_oscuro_px: `8`
- contorno_color: `#6477A6`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#647FC2', 'desvio': 16.9}`
- mayusculas: `False`

### #59 · «atascado en tu cabeza» · t=74.9
![59](recortes/ev59_74.90.png)

- familia_tinta: `[('Gantari[wght]', 0.668), ('Jost[wght]', 0.139), ('HankenGrotesk[wght]', 0.061)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.998), ('ZillaSlabHighlight-Bold', 0.001), ('Redacted-Regular', 0.0)]`
- estilo_letra: `clara`
- color_letra: `#FAFEFF`
- trazo_rel_alto_letra: `0.062`
- contorno_oscuro_px: `8`
- contorno_color: `#687AA8`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#687FBA', 'desvio': 34.5}`
- mayusculas: `False`
- interlinea_rel: `1.24`
- tamano_renglones: `[0.0365, 0.0407]`
- medida_casa: `{'positivo': True, 'color': '#556A9D', 'contraste': 1.82, 'oscurece_anillo_1a6px': [-23.7, -0.3, 1.3, 0.3, 0.0, 0.0], 'sombra_corrida_px': [26.6, -23.9], 'alto_tinta_px': 125, 'ancho_tinta_px': 433}`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | Tres |  | 0.43 | 0.5 | False | — |  |
| 1 | Cuatro |  | 0.96 | 0.5 | True | — |  |
| 2 | Cinco |  | 0.49 | 0.5 | False | — |  |
| 3 | cuantos contaste | 1.0 | 0.99 | 0.75 | True | — |  |
| 4 | si fueron | 1.0 | 0.56 | 0.5 | True | — |  |
| 5 | dos o mas | 1.0 | 0.59 | 0.5 | True | — |  |
| 7 | ocultoentu | 0.84 | 0.76 | 0.5 | True | — |  |
| 8 | microcirculacion que | 1.0 | 1.26 | 0.95 | True | — |  |
| 9 | los conecta a todos | 1.0 | 1.66 | 0.8 | True | — |  |
| 10 | pero hay una sen al más y | 0.98 | 1.93 | 0.95 | True | pero, hay, una, sen, al, más | #6481CA |
| 11 | no puedes verla | 1.0 | 0.89 | 0.65 | True | — |  |
| 13 | ocurre | 1.0 | -0.04 | 0.5 | False | — |  |
| 14 | en los vasos sanguineos | 1.0 | 1.26 | 1.0 | True | — |  |
| 15 | mas delgados de | 1.0 | 0.83 | 0.65 | True | mas, delgados | #6583CC |
| 16 | tu oido interno | 1.0 | 0.83 | 0.65 | True | — |  |
| 17 | y la mayoria de los | 1.0 | 1.03 | 0.75 | True | — |  |
| 18 | medicos la dejan pasar por | 1.0 | 1.69 | 1.3 | True | — |  |
| 20 | te dice | 1.0 | 0.33 | 0.5 | False | — |  |
| 21 | qué tan desnutrido y | 1.0 | 1.16 | 0.85 | True | — |  |
| 22 | ahogado esta | 1.0 | 0.73 | 0.55 | True | — |  |
| 23 | tu nervio auditivo | 1.0 | 1.03 | 0.8 | True | — |  |
| 24 | no solo hoy sino desde hac | 1.0 | 2.26 | 1.35 | True | no, solo, hoy, sino, desde, hace | #6581C9 |
| 26 | oxigeno ahi atras se estan | 1.0 | 1.53 | 1.2 | True | — |  |
| 27 | cuerpo envia las | 1.0 | 0.79 | 0.7 | True | — |  |
| 28 | advertencias que te | 1.0 | 0.86 | 0.85 | True | advertencias, que | #6482C8 |
| 29 | acabo de mostrar | 1.0 | 0.83 | 0.7 | True | — |  |
| 30 | la mayoria de la | 1.0 | 0.79 | 0.65 | True | — |  |
| 31 | gente nunca lo ataca | 1.0 | 0.96 | 0.85 | True | — |  |
| 33 | su medico puede notarlo | 1.0 | 1.79 | 1.0 | True | — |  |
| 34 | pero nunca se sienta decir | 0.97 | 1.83 | 1.25 | True | — |  |
| 35 | esto es lo que esto | 1.0 | 0.96 | 0.75 | True | — |  |
| 36 | realmente significa para t | 1.0 | 1.33 | 1.2 | True | realmente, significa, para | #6380C7 |
| 37 | realmente | 1.0 | -0.04 | 0.5 | False | — |  |
| 39 | que empiezan | 1.0 | 0.73 | 0.55 | True | — |  |
| 40 | a escuchar ese | 1.0 | 0.89 | 0.6 | True | — |  |
| 41 | zumbido nunca logran | 1.0 | 1.26 | 0.9 | True | — |  |
| 42 | bajarlo de volumen | 1.0 | 1.36 | 0.8 | True | — |  |
| 43 | usan maquinas de ruido bla | 1.0 | 1.56 | 1.25 | True | — |  |
| 44 | compran suplementos | 1.0 | 0.99 | 0.9 | True | — |  |
| 46 | intentan todo lo que encue | 1.0 | 1.89 | 1.35 | True | — |  |
| 47 | y el pitido | 1.0 | 0.69 | 0.5 | True | — |  |
| 48 | simplemente | 1.0 | 0.66 | 0.55 | True | — |  |
| 49 | nosemueve | 0.82 | 0.73 | 0.5 | True | — |  |
| 50 | luego la conversacion | 1.0 | 1.09 | 0.95 | True | — |  |
| 52 | cambia de vamos a darle ti | 1.0 | 2.23 | 1.3 | True | cambia, de, vamos, a, darle, tiempo | #6582C9 |
| 53 | vas a tener que | 1.0 | 1.16 | 0.6 | True | — |  |
| 54 | acostumbrarte a vivir con  | 1.0 | 1.39 | 1.25 | True | — |  |
| 55 | hay razones | 1.0 | 0.59 | 0.5 | True | — |  |
| 56 | muy especificas | 1.0 | 0.66 | 0.7 | False | — |  |
| 57 | por las que ese | 1.0 | 0.76 | 0.6 | True | — |  |
| 59 | atascado en tu cabeza | 1.0 | 1.06 | 0.9 | True | — |  |
| 60 | y la mayoria no | 1.0 | 1.16 | 0.6 | True | — |  |
| 61 | tienen nada que ver | 1.0 | 1.06 | 0.8 | True | — |  |
| 62 | con envejecer | 1.0 | 0.73 | 0.6 | True | — |  |
| 63 | es un problema | 1.0 | 0.53 | 0.6 | False | — |  |
| 65 | mayoria de los mé dicos | 0.98 | 1.29 | 0.95 | True | — |  |
| 66 | no tienen | 1.0 | 0.36 | 0.5 | False | — |  |
| 67 | tiempo de explicarte | 1.0 | 1.29 | 0.9 | True | — |  |
| 68 | la solucion | 1.0 | 0.63 | 0.5 | True | — |  |
| 69 | transdermica | 1.0 | 0.69 | 0.6 | True | — |  |


## Límites

- se midió una muestra de 60 eventos de 71 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
