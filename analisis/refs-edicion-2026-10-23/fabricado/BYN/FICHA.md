# BYN — blanco y negro como código de «lo malo» (cita que el color refuta)

## Recursos independientes (se usan solos o juntos)
- **TRAMO EN B/N** · la toma pasa a blanco y negro (contraste ×1,06) con cortes SECOS de ida y vuelta, sin rampa de saturación · cuando se cita lo malo / lo que se refuta y el color vuelve con la respuesta. Solo, con cualquier sub.
- **CAMBIO DE ESCALA ENTRE TOMAS** · B/N ×1,0 (abierta) y color ×1,2 (cerrada) con ancla (540,760); el a-roll nunca baja de 1,0 · simular el cambio de toma en el mismo clip. Solo.
- **TEXTO EVENTUAL EN CONJUNTO (sub entre comillas)** · Instrument Serif Regular 68 px minúscula blanco, 1-3 palabras SECO, 3 cuadros antes de la voz, comillas “ ” que abren y cierran la cita; un bloque por encuadre · la cita en B/N. ⚠ choca con: Instrument Serif sólo GRANDE; sub fuera de la casa (réplica).
- **Qué es:** la CITA de lo malo va en B/N, en una toma más abierta, con comillas en el sub; el color vuelve (toma cerrada) con la refutación. Los dos cambios son cortes SECOS, sin rampa.
- **Cuándo:** clip E, coma del guión: «…y [lo primero que escuchás es ese pitido en el oído] (B/N, 1,20-4,40) | estas son tres razones para probar algo distinto (color)».
- **Dónde:** a-roll completo; sub y=1010 (ref: 260 px bajo el mentón), centrado en x. B/N escala 1,0, color 1,2 con ancla (540,760).
- **Tiempos:** corte a B/N cuadro 36, vuelta cuadro 132; sin rampa de saturación (ref idem); sub seco, 3 cuadros antes de la voz.
- **Letra:** Instrument Serif Regular 68 px (la ref ≈ «Editorial» regular), minúscula, blanco, sombra 10 px/0,55; 1-3 palabras por bloque; comillas “ ”.
- **Cómo se hizo:** `_scripts/g5_byn.py` (prof_lib: read_frames/Writer/text_layer); `g5_cam.py` (ORB) midió que la cámara de la ref es quieta; contraste B/N ×1,06.
- **Gates que toca:** `aroll_escala` OK (nunca <1,0); sin luz; una sola lectura. Recurso NUEVO (color como código narrativo).
- **Costo:** 17 s CPU, 0 GPU.
- **Difiere de la ref:** la ref corta a OTRA toma real (otro ángulo); acá es la misma toma, el B/N va a ×1,0 y el color a ×1,2 (declarado). Serif más angosta. Sub 50 px más abajo.

## G12 (23-10) · fin de ORACIÓN + revisión del coordinador
- Sub sin «.» final («algo distinto»); comillas de la cita se mantienen (están en la ref). Script `g12_byn.py`.
