# Migracion de la verdad v1 -> v2 (esquema `scripts/comun/esquema_referencia.py`)

Originales en `_v1/`. Reglas mecanicas R1-R7 (texto/vocabulario) + correcciones puntuales C (datos en `migrar_verdad.py`).
R69 = control ciego: solo mecanicas; lo que el texto no decide queda `[REVISAR]` sin tocar a mano.
R8 (03-10, todas las tandas; R70+ sólo esta): SIN VOZ REAL (`clasificar_texto.voz_real` sobre la transcripción) => el texto quemado es CARTEL: `subtitulo.hay` pasa a False y sus rótulos a overlays cartel (uno por plano si la nota dice «por plano», si no los rangos «a-b s» de la nota). R71 G11-G12 no tienen verdad.

## Resumen por tanda y regla

- R68 C: 6
- R68 R1: 20
- R68 R2: 4
- R68 R3: 94
- R68 R4: 12
- R68 R6: 2
- R68 R7: 2
- R68 R8: 7
- R69 R1: 36
- R69 R2: 23
- R69 R3: 90
- R69 R4: 8
- R69 R6: 3
- R69 R8: 6
- R69 V: 14
- R70 R8: 9
- R71 R8: 8

## Errores de formato tras migrar

- R68-jj1: OK
- R68-jj2: OK
- R68-jj3: OK
- R68-jj4: OK
- R68-jj5: OK
- R68-jj6: OK
- R68-jj7: OK
- R69-f1: 1 errores
    - overlay 0.97-3.3 tipo: «insert» fuera de lista ['cartel', 'rotulo', 'globo', 'flecha', 'circulo', 'boton', 'sello', 'forma', 'pastilla', 'marco']
- R69-f2: 9 errores
    - transicion 37.12: «otro» fuera de lista ['luz', 'barra_luz', 'disolvencia']
    - overlay 0-5.07 tipo: falta
    - overlay 7.03-11.87 tipo: falta
    - overlay 16.52-19.5 tipo: falta
    - overlay 21.8-23.73 tipo: falta
    - overlay 29.63-33.6 tipo: falta
    - overlay 33.6-37.07 tipo: falta
    - overlay 37.07-39.3 tipo: falta
    - overlay 39.3-42.5 tipo: falta
- R69-f3: OK
- R69-f4: OK
- R69-f5: OK
- R69-f6: 4 errores
    - plano[5] 12.07-13.17 tipo_imagen: «foto» fuera de lista ['habla_a_camara', 'persona', 'manos', 'pov', 'producto', 'render_3d', 'ilustracion_2d', 'placa']
    - plano[9] 21.2-23.3 tipo_imagen: «foto» fuera de lista ['habla_a_camara', 'persona', 'manos', 'pov', 'producto', 'render_3d', 'ilustracion_2d', 'placa']
    - plano[12] 30.07-31.77 tipo_imagen: «foto» fuera de lista ['habla_a_camara', 'persona', 'manos', 'pov', 'producto', 'render_3d', 'ilustracion_2d', 'placa']
    - plano[15] 36.07-37.83 tipo_imagen: «foto» fuera de lista ['habla_a_camara', 'persona', 'manos', 'pov', 'producto', 'render_3d', 'ilustracion_2d', 'placa']
- R70-G1: OK
- R70-G2: OK
- R70-G3: OK
- R70-G4: OK
- R70-G5: OK
- R70-G6: OK
- R71-G10: OK
- R71-G7: OK
- R71-G8: OK
- R71-G9: OK

## Cambios

| ref | plano t0 | campo | de | a | regla |
|---|---|---|---|---|---|
| R68-jj1 | 0.0 | tipo_imagen | producto | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R68-jj1 | 0.0 | desc | mano con frasco de ginkgo frente a una taza (parece foto con zoom lent | close-up manos de persona con frasco de ginkgo frente a una taza | R1 |
| R68-jj1 | 1.63 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj1 | 2.87 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj1 | 10.47 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj1 | 14.7 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj1 | 19.07 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj1 | 26.9 | tipo_imagen | producto | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R68-jj1 | 26.9 | desc | manos volcando pastillas de ginkgo | close-up manos de persona volcando pastillas de ginkgo | R1 |
| R68-jj1 | 29.4 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj1 | 31.33 | tipo_imagen | persona_muda | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R68-jj1 | 31.33 | desc | manos tecleando, cenital | close-up manos de persona tecleando, cenital | R1 |
| R68-jj1 | 37.7 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj1 | 40.93 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj1 | 44.8 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj1 | 49.2 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj1 | 56.07 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj1 | 61.13 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj1 | 61.13 | estilo | None | medico | R4 estilo 3D por palabra del desc |
| R68-jj1 | 3.87 | apertura | None | desenfoque | R6 transicion «apertura» a 3.87 = efecto del plano que entra |
| R68-jj2 | 0.0 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj2 | 0.8 | tipo_imagen | selfie_espejo | persona | R3 vocabulario |
| R68-jj2 | 5.1 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R68-jj2 | 5.1 | desc | mano abierta con sobre azul-celeste, mesa de madera | close-up manos de persona abierta con sobre azul-celeste, mesa de made | R1 |
| R68-jj2 | 7.97 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj2 | 7.97 | estilo | None | ultrarrealista | R4 estilo 3D por palabra del desc |
| R68-jj2 | 12.77 | tipo_imagen | selfie | persona | R3 vocabulario |
| R68-jj2 | 15.73 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj2 | 15.73 | estilo | None | medico | R4 estilo 3D por palabra del desc |
| R68-jj2 | 18.27 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj2 | 18.27 | estilo | None | pixar | R4 estilo 3D por palabra del desc |
| R68-jj2 | 20.73 | tipo_imagen | selfie | persona | R3 vocabulario |
| R68-jj2 | 22.97 | tipo_imagen | endcard | placa | R3 vocabulario |
| R68-jj2 | 0.8 | apertura | None | {'tipo': 'desenfoque', 't0': 0.67, 't1': 0.97} | C Leandro (video): solo desenfoque del 2º b-roll, el 1º no cambia = ap |
| R68-jj3 | 0.0 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 0.0 | estilo | None | pixar | R4 estilo 3D por palabra del desc |
| R68-jj3 | 1.63 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 1.63 | estilo | None | medico | R4 estilo 3D por palabra del desc |
| R68-jj3 | 3.4 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) |
| R68-jj3 | 5.6 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 6.6 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 7.1 | tipo_imagen | 2d | ilustracion_2d | R3 vocabulario |
| R68-jj3 | 9.1 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 10.2 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 10.2 | estilo | None | medico | R4 estilo 3D por palabra del desc |
| R68-jj3 | 12.07 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 13.9 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 15.8 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 18.1 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 18.1 | estilo | None | ultrarrealista | R4 estilo 3D por palabra del desc |
| R68-jj3 | 25.17 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 25.17 | estilo | None | ultrarrealista | R4 estilo 3D por palabra del desc |
| R68-jj3 | 29.23 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 33.6 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 34.97 | tipo_imagen | persona_muda | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R68-jj3 | 34.97 | desc | desde atras del hombro: mano con gotero sobre la oreja, espejo de fond | close-up manos de persona con gotero sobre la oreja, espejo de fondo | R1 |
| R68-jj3 | 36.33 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R68-jj3 | 36.33 | desc | manos mostrando diadema tipo auricular con LED rojos | close-up manos de persona mostrando diadema tipo auricular con LED roj | R1 |
| R68-jj3 | 37.7 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 37.7 | estilo | None | medico | R4 estilo 3D por palabra del desc |
| R68-jj3 | 41.77 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 45.43 | tipo_imagen | persona_muda | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R68-jj3 | 45.43 | desc | manos juntando pila de frascos de remedios en una mesada | close-up manos de persona juntando pila de frascos de remedios en una  | R1 |
| R68-jj3 | 48.5 | tipo_imagen | persona_muda | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R68-jj3 | 48.5 | desc | cenital oscuro: manos tipeando en laptop | close-up manos de persona tipeando en laptop | R1 |
| R68-jj3 | 51.7 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 55.53 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) |
| R68-jj3 | 63.83 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 65.63 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 67.27 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 67.27 | estilo | None | medico | R4 estilo 3D por palabra del desc |
| R68-jj3 | 70.63 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 73.57 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 76.3 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 79.2 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 83.27 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 87.33 | tipo_imagen | selfie | persona | R3 vocabulario |
| R68-jj3 | 89.33 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 91.43 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 95.03 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R68-jj3 | 95.03 | desc | dos manos con hojas de ginkgo, espinaca y una flor | close-up manos de persona con hojas de ginkgo, espinaca y una flor | R1 |
| R68-jj3 | 97.53 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 103.57 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 105.63 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 110.07 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 112.07 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 115.97 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 118.7 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj3 | 122.27 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R68-jj3 | 122.27 | desc | mano con sobre Tinicalm en parque soleado | close-up manos de persona con sobre Tinicalm en parque soleado | R1 |
| R68-jj3 | 124.73 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 127.1 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 129.77 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 131.63 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 133.77 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 136.83 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 138.63 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj3 | 143.87 | tipo_imagen | endcard | placa | R3 vocabulario |
| R68-jj3 | 143.87 | medio | foto | animada | C Leandro: endcard con cosas que entran = animada (fondo quieto, se mu |
| R68-jj3 | 139.8 | overlays | sello «30 DIAS» | (quitado) | C Leandro lo miro: no hay sello, producto girando sobre fondo blanco |
| R68-jj3 | 22.0 | transiciones | disolvencia | disolvencia | C confirmada por Leandro (video): queda |
| R68-jj3 | 118.7 | transiciones | disolvencia | disolvencia | C confirmada por Leandro (video): queda |
| R68-jj4 | 0.0 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj4 | 1.9 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj4 | 3.9 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj4 | 5.6 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj4 | 8.1 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj4 | 12.2 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj4 | 14.6 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj4 | 17.8 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj4 | 23.8 | tipo_imagen | selfie | persona | R3 vocabulario |
| R68-jj4 | 26.2 | tipo_imagen | selfie | persona | R3 vocabulario |
| R68-jj4 | 28.8 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj4 | 34.9 | tipo_imagen | endcard | placa | R3 vocabulario |
| R68-jj4 | 0.0 | estilo | None | ultrarrealista | C Leandro: render 3D con personajes = «render 3d ultrarrealista» |
| R68-jj5 | 0.0 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj5 | 0.43 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj5 | 0.97 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj5 | 1.43 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj5 | 1.97 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj6 | 0.47 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) |
| R68-jj6 | 2.43 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj6 | 5.13 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj6 | 7.13 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj6 | 9.03 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj6 | 14.1 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj6 | 15.53 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj6 | 23.4 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj6 | 35.93 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj6 | 23.4 | apertura | None | zoom | R6 transicion «zoom» a 23.4 = efecto del plano que entra |
| R68-jj6 | 23.4 | overlays->texto_insert | Células Dañadas | texto_insert | R7 texto que entra y sale con su insert (±0,3 s) |
| R68-jj6 | 23.4 | overlays->texto_insert | Células Reparadas | texto_insert | R7 texto que entra y sale con su insert (±0,3 s) |
| R68-jj7 | 0.0 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj7 | 4.8 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) |
| R68-jj7 | 4.8 | estilo | None | medico | R4 estilo 3D por palabra del desc |
| R68-jj7 | 7.97 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R68-jj7 | 11.13 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj7 | 14.3 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj7 | 18.37 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R68-jj7 | 22.43 | tipo_imagen | endcard | placa | R3 vocabulario |
| R68-jj7 | - | subtitulo | hay=True | hay=False | R8 sin voz real (0 palabras distintas) |
| R68-jj7 | 0.0 | overlays | None | cartel 0.0-4.8 | R8 texto quemado sin voz = cartel |
| R68-jj7 | 4.8 | overlays | None | cartel 4.8-7.97 | R8 texto quemado sin voz = cartel |
| R68-jj7 | 7.97 | overlays | None | cartel 7.97-11.13 | R8 texto quemado sin voz = cartel |
| R68-jj7 | 11.13 | overlays | None | cartel 11.13-14.3 | R8 texto quemado sin voz = cartel |
| R68-jj7 | 14.3 | overlays | None | cartel 14.3-18.37 | R8 texto quemado sin voz = cartel |
| R68-jj7 | 18.37 | overlays | None | cartel 18.37-22.43 | R8 texto quemado sin voz = cartel |
| R69-f1 | 0.0 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f1 | 1.87 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R69-f1 | 4.73 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f1 | 4.73 | desc | mano sosteniendo hojas de ginkgo sobre campo verde desenfocado | close-up manos de persona sosteniendo hojas de ginkgo sobre campo verd | R1 |
| R69-f1 | 6.5 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f1 | 6.5 | desc | mano con ramita de vinca con flor violeta, campo | close-up manos de persona con ramita de vinca con flor violeta, campo | R1 |
| R69-f1 | 7.53 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f1 | 7.53 | desc | mano abierta con semillas, campo desenfocado | close-up manos de persona abierta con semillas, campo desenfocado | R1 |
| R69-f1 | 8.2 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f1 | 8.2 | desc | mano con manojo de espinaca con raíces y tierra, campo | close-up manos de persona con manojo de espinaca con raíces y tierra,  | R1 |
| R69-f1 | 8.97 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f1 | 11.2 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f1 | 11.2 | desc | mano con control remoto, televisión encendida al fondo, ambiente oscur | close-up manos de persona con control remoto, televisión encendida al  | R1 |
| R69-f1 | 13.4 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R69-f1 | 16.6 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R69-f1 | 19.8 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f1 | 22.5 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f1 | 24.23 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f1 | 24.23 | desc | manos sosteniendo ginkgo, vinca y espinaca; abajo manos moliendo en mo | close-up manos de persona sosteniendo ginkgo, vinca y espinaca; abajo  | R1 |
| R69-f1 | 27.4 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f1 | 30.1 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f1 | 32.1 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R69-f1 | 34.8 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R69-f1 | 37.87 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R69-f1 | 40.37 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R69-f1 | 42.67 | tipo_imagen | producto | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f1 | 42.67 | desc | mano sostiene sobre Tinicalm by Floravance frente a parque verde solea | close-up manos de persona sostiene sobre Tinicalm by Floravance frente | R1 |
| R69-f1 | 44.27 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R69-f1 | 45.57 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R69-f1 | 47.07 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R69-f1 | 48.23 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f1 | 50.0 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f1 | 53.73 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R69-f1 | 57.1 | tipo_imagen | selfie | persona | R3 vocabulario |
| R69-f1 | 60.17 | tipo_imagen | endcard | placa | R3 vocabulario |
| R69-f1 | - | subtitulo | hay | ? | R8 sin transcripción: no se decide si hay voz [REVISAR] |
| R69-f1 | - | formato | overlay 0.97-3.3 tipo: «insert» fuera de lista ['cartel', 'r | (sin tocar) | V valor fuera de lista [REVISAR] |
| R69-f2 | 0 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f2 | 0 | desc | mano abierta sostiene el sobre Tinicalm (celeste/verde) sobre mesa de  | close-up manos de persona abierta sostiene el sobre Tinicalm sobre mes | R1 |
| R69-f2 | 5.07 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 7.08 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 9.0 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f2 | 11.87 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f2 | 14.03 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 16.52 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 19.5 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 21.87 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 23.73 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 25.73 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 27.37 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 29.63 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f2 | 31.6 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f2 | 33.6 | tipo_imagen | otro | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f2 | 33.6 | desc | mano abierta llena de capsulas/pastillas de colores sobre mesa de made | close-up manos de persona abierta llena de capsulas/pastillas de color | R1 |
| R69-f2 | 35.3 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f2 | 35.3 | estilo | None | medico | R4 estilo 3D por palabra del desc |
| R69-f2 | 37.12 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f2 | 37.12 | desc | manos de un hombre acostado en la cama con celular que muestra onda de | close-up manos de persona de un hombre acostado en la cama con celular | R1 |
| R69-f2 | 39.3 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 42.5 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f2 | 45.37 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f2 | 45.37 | desc | mano sostiene el sobre Tinicalm, mesa de madera (mismo escenario que p | close-up manos de persona sostiene el sobre Tinicalm, mesa de madera | R1 |
| R69-f2 | 50.43 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 52.93 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 55.63 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 58.27 | tipo_imagen | selfie | persona | R3 vocabulario |
| R69-f2 | 59.33 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 60.67 | tipo_imagen | selfie | persona | R3 vocabulario |
| R69-f2 | 62.07 | tipo_imagen | selfie | persona | R3 vocabulario |
| R69-f2 | 63.33 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 65.0 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f2 | 65.0 | desc | mano sostiene el sobre Tinicalm en un parque al aire libre, arboles de | close-up manos de persona sostiene el sobre Tinicalm en un parque al a | R1 |
| R69-f2 | 66.97 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 69.13 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 71.47 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 72.93 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 74.67 | tipo_imagen | selfie | persona | R3 vocabulario |
| R69-f2 | 84.53 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 86.4 | tipo_imagen | otro | render_3d | R2 «otro» -> render_3d (imagen rara/IA = render 3d) [REVISAR] |
| R69-f2 | 89.47 | tipo_imagen | endcard | placa | R3 vocabulario |
| R69-f2 | - | subtitulo | hay | ? | R8 sin transcripción: no se decide si hay voz [REVISAR] |
| R69-f2 | - | formato | transicion 37.12: «otro» fuera de lista ['luz', 'barra_luz', | (sin tocar) | V valor fuera de lista [REVISAR] |
| R69-f2 | - | formato | overlay 0-5.07 tipo: falta | (sin tocar) | V valor fuera de lista [REVISAR] |
| R69-f2 | - | formato | overlay 7.03-11.87 tipo: falta | (sin tocar) | V valor fuera de lista [REVISAR] |
| R69-f2 | - | formato | overlay 16.52-19.5 tipo: falta | (sin tocar) | V valor fuera de lista [REVISAR] |
| R69-f2 | - | formato | overlay 21.8-23.73 tipo: falta | (sin tocar) | V valor fuera de lista [REVISAR] |
| R69-f2 | - | formato | overlay 29.63-33.6 tipo: falta | (sin tocar) | V valor fuera de lista [REVISAR] |
| R69-f2 | - | formato | overlay 33.6-37.07 tipo: falta | (sin tocar) | V valor fuera de lista [REVISAR] |
| R69-f2 | - | formato | overlay 37.07-39.3 tipo: falta | (sin tocar) | V valor fuera de lista [REVISAR] |
| R69-f2 | - | formato | overlay 39.3-42.5 tipo: falta | (sin tocar) | V valor fuera de lista [REVISAR] |
| R69-f3 | 0.0 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 0.0 | estilo | None | medico | R4 estilo 3D por palabra del desc |
| R69-f3 | 2.3 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 6.1 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 9.43 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 13.93 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f3 | 13.93 | desc | mano (hombre) sosteniendo hoja de ginkgo sobre pasto desenfocado, foto | close-up manos de persona sosteniendo hoja de ginkgo sobre pasto desen | R1 |
| R69-f3 | 17.17 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 21.2 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 23.5 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f3 | 23.5 | desc | mano sosteniendo ramita de vinca con flor violeta sobre pasto, fotorre | close-up manos de persona sosteniendo ramita de vinca con flor violeta | R1 |
| R69-f3 | 25.0 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 29.27 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 34.33 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 37.8 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 40.3 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 43.07 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 46.0 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 51.07 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 54.27 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 57.7 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 61.9 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 64.4 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f3 | 64.4 | desc | mano sosteniendo el sobre Tinicalm frente a un parque soleado (fotorre | close-up manos de persona sosteniendo el sobre Tinicalm frente a un pa | R1 |
| R69-f3 | 67.63 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f3 | 67.63 | estilo | None | pixar | R4 estilo 3D por palabra del desc |
| R69-f3 | 73.7 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f3 | 73.7 | desc | mano sosteniendo el sobre Tinicalm sobre mesa de madera, lo gira (foto | close-up manos de persona sosteniendo el sobre Tinicalm sobre mesa de  | R1 |
| R69-f3 | - | subtitulo | hay | ? | R8 sin transcripción: no se decide si hay voz [REVISAR] |
| R69-f4 | 13.67 | tipo_imagen | endcard | placa | R3 vocabulario |
| R69-f4 | - | subtitulo | hay | ? | R8 sin transcripción: no se decide si hay voz [REVISAR] |
| R69-f5 | 0.0 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f5 | 1.53 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f5 | 1.53 | estilo | None | pixar | R4 estilo 3D por palabra del desc |
| R69-f5 | 3.0 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f5 | 5.2 | tipo_imagen | pov | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f5 | 5.2 | desc | mano arrojando frascos de pastillas naranjas a un tacho blanco, vista  | close-up manos de persona arrojando frascos de pastillas naranjas a un | R1 |
| R69-f5 | 7.4 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R69-f5 | 9.83 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f5 | 13.0 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f5 | 17.43 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f5 | 19.07 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f5 | 22.43 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R69-f5 | 24.8 | tipo_imagen | selfie | persona | R3 vocabulario |
| R69-f5 | 26.3 | tipo_imagen | selfie | persona | R3 vocabulario |
| R69-f5 | 29.17 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f5 | 31.8 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R69-f5 | 36.23 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f5 | 40.3 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f5 | 43.03 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f5 | 47.33 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R69-f5 | 49.9 | tipo_imagen | selfie | persona | R3 vocabulario |
| R69-f5 | 52.6 | tipo_imagen | persona_muda | persona | R3 vocabulario |
| R69-f5 | 56.83 | tipo_imagen | endcard | placa | R3 vocabulario |
| R69-f5 | 9.83 | apertura | None | zoom | R6 transicion «zoom» a 9.8 = efecto del plano que entra |
| R69-f5 | 40.3 | apertura | None | zoom | R6 transicion «zoom» a 40.3 = efecto del plano que entra |
| R69-f5 | 49.9 | apertura | None | zoom | R6 transicion «zoom» a 49.9 = efecto del plano que entra |
| R69-f5 | - | subtitulo | hay | ? | R8 sin transcripción: no se decide si hay voz [REVISAR] |
| R69-f6 | 0.0 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 0.0 | estilo | None | pixar | R4 estilo 3D por palabra del desc |
| R69-f6 | 2.03 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 3.75 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 3.75 | estilo | None | pixar | R4 estilo 3D por palabra del desc |
| R69-f6 | 7.77 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 7.77 | estilo | None | ultrarrealista | R4 estilo 3D por palabra del desc |
| R69-f6 | 10.4 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 10.4 | estilo | None | medico | R4 estilo 3D por palabra del desc |
| R69-f6 | 13.17 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 16.07 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 18.7 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 23.3 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 28.07 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 31.77 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 33.93 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 37.83 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 41.2 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 44.03 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 49.07 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 54.13 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 57.4 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 59.4 | tipo_imagen | producto | manos | R1 plano de solo manos (desc empieza con «mano(s)») |
| R69-f6 | 59.4 | desc | mano sosteniendo el sobre Tinicalm en parque con pasto (el sobre crece | close-up manos de persona sosteniendo el sobre Tinicalm en parque con  | R1 |
| R69-f6 | 61.93 | tipo_imagen | selfie | persona | R3 vocabulario |
| R69-f6 | 64.47 | tipo_imagen | 3d | render_3d | R3 vocabulario |
| R69-f6 | 68.53 | tipo_imagen | endcard | placa | R3 vocabulario |
| R69-f6 | - | subtitulo | hay | ? | R8 sin transcripción: no se decide si hay voz [REVISAR] |
| R69-f6 | - | formato | plano[5] 12.07-13.17 tipo_imagen: «foto» fuera de lista ['ha | (sin tocar) | V valor fuera de lista [REVISAR] |
| R69-f6 | - | formato | plano[9] 21.2-23.3 tipo_imagen: «foto» fuera de lista ['habl | (sin tocar) | V valor fuera de lista [REVISAR] |
| R69-f6 | - | formato | plano[12] 30.07-31.77 tipo_imagen: «foto» fuera de lista ['h | (sin tocar) | V valor fuera de lista [REVISAR] |
| R69-f6 | - | formato | plano[15] 36.07-37.83 tipo_imagen: «foto» fuera de lista ['h | (sin tocar) | V valor fuera de lista [REVISAR] |
| R70-G1 | - | subtitulo | hay=True | hay=False | R8 sin voz real (0 palabras distintas) |
| R70-G1 | 0.0 | overlays | None | cartel 0.0-4.78 | R8 texto quemado sin voz = cartel |
| R70-G1 | 4.78 | overlays | None | cartel 4.78-7.97 | R8 texto quemado sin voz = cartel |
| R70-G1 | 7.97 | overlays | None | cartel 7.97-11.13 | R8 texto quemado sin voz = cartel |
| R70-G1 | 11.13 | overlays | None | cartel 11.13-14.3 | R8 texto quemado sin voz = cartel |
| R70-G1 | 14.3 | overlays | None | cartel 14.3-18.33 | R8 texto quemado sin voz = cartel |
| R70-G1 | 18.33 | overlays | None | cartel 18.33-22.43 | R8 texto quemado sin voz = cartel |
| R70-G6 | - | subtitulo | hay=True | hay=False | R8 sin voz real (2 palabras distintas) |
| R70-G6 | 0.0 | overlays | None | cartel 0.0-2.57 | R8 texto quemado sin voz = cartel |
| R71-G7 | - | subtitulo | hay=True | hay=False | R8 sin voz real (0 palabras distintas) |
| R71-G7 | 0.0 | overlays | None | cartel 0.0-3.1 | R8 texto quemado sin voz = cartel |
| R71-G7 | 3.1 | overlays | None | cartel 3.1-5.53 | R8 texto quemado sin voz = cartel |
| R71-G7 | 5.53 | overlays | None | cartel 5.53-8.7 | R8 texto quemado sin voz = cartel |
| R71-G7 | 8.7 | overlays | None | cartel 8.7-11.87 | R8 texto quemado sin voz = cartel |
| R71-G7 | 11.87 | overlays | None | cartel 11.87-15.03 | R8 texto quemado sin voz = cartel |
| R71-G7 | 15.03 | overlays | None | cartel 15.03-19.1 | R8 texto quemado sin voz = cartel |
| R71-G7 | 19.1 | overlays | None | cartel 19.1-23.17 | R8 texto quemado sin voz = cartel |
