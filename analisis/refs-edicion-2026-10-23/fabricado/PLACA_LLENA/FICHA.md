# PLACA_LLENA (réplica fiel v04) — capas en ESPEC.md

## Recursos independientes (se usan solos o juntos)
- **TABLA QUE SE LLENA** · rejilla gris-lavanda (3×3 / 4×4) sobre el torso, puesta desde el cuadro 0, cuyas celdas se llenan una a una (fundido 3-5 cuadros, +1 cuadro tras el sub) con lo dicho · cronología o comparación hablada («a las dos semanas… al mes… al tercer mes»). Sirve con cualquier sub.
- **TEXTO EVENTUAL EN CONJUNTO (sub arriba)** · Poppins SemiBold minúscula 1-3 palabras SECO, acento celeste en los hitos (y comillas en lo citado), un bloque por encuadre, arriba de la cabeza (pelo−100) · mismo tramo. ⚠ choca con: «sub pegado a cabeza+cuello» (réplica).
- **JUMP CUTS EN PAUSAS** · 2 cortes reales con audio micro-fundido · ritmo. Solo.
- **Qué es**: sub seco ARRIBA de la cabeza (Poppins SemiBold, celeste en los hitos) + tabla gris-lavanda ABAJO sobre el torso que se llena celda por celda.
- **Cuándo**: «a las dos semanas… al mes… al tercer mes…» (clip B 0-8 s). El clip arranca ya hablando: la tabla está puesta desde el cuadro 0, como en la ref.
- **Dónde** (lienzo 1080): sub centro y = pelo−100 (≈ 309), ancho 240 px por «la gente»; tabla x 215-865, y 1370-1720; solape cabeza 0 px², sub 0 px².
- **Tiempos**: cabeceras 0,52 · 4,32 · 7,00 s; descripciones 2,54 · 4,56 · 7,92 s; texto de celda con fundido 5 cuadros; sub seco por bloque.
- **Letra**: Poppins SemiBold; sub 52 px blanco/celeste #9FE3F0 sombra suave; tabla 30 px negro.
- **Cómo se hizo**: `_scripts/replica_placas.py PLACA_LLENA`.
- **Regla/gate**: réplica: sub arriba (no pegado al cuello); datos sólo los dichos.
- **Costo**: 12 s CPU.
- **Diferencia con la ref**: tabla plana en vez de pegada a una laptop en perspectiva; 3×3 en vez de 4×4.

## G12 (23-10) · fin de ORACIÓN + revisión del coordinador
- Tabla SÓLO con las celdas usadas: 3 col x (encabezado + 1 fila), caja 806 x 288 px (<= 810 = 75 %), Poppins Medium 54 px («l» 40 px = piso de la casa), 2 renglones por celda, nada se sale; fondo blanco, texto neutro, 1 acento (celeste del sub). Celdas resumidas para que entren: «2 semanas / 1 mes / 3 meses» · «mejor descanso / menos molestia / menos zumbido». Sin «.» final en el sub. Llenado al ritmo de la voz igual. Script `g12_placas.py`.

## G13 (23-10) · revisión del coordinador
- Sub: ya no va a y≈160-310 sobre la lámpara. Lámpara medida en nuestro.mp4 (fija): bulbo x606-671 y155-242, soporte hasta x≈735 y≈300. Sub fijo en y=366 (texto y≈336-396): ≥ 36 px bajo el soporte y pegado al pelo (pelo mediana y=412). Sombreado oscuro suave bajo el sub (halo 0,9). Contraste medido sobre el render (blanco/celeste vs el fondo con su sombreado, p90 del fondo): peor cuadro 6,5 (mediana 10); antes ≈ 1,1-1,6.
- Tabla: las 6 celdas con 2 renglones («2/semanas», «1/mes», «3/meses», «mejor/descanso», «menos/molestia», «menos/zumbido»), centradas horizontal y vertical en su celda; aire interno: ≥ 14 px a los lados (la palabra más ancha de cada columna) y ≥ 25 px arriba/abajo; ambas filas con el texto alineado igual. Columnas 282/254/255 = caja 791 × 336 px (≤ 810 = 75 %). Poppins Medium 54 («l» = 40 px), interletra −1,5 px para que entre. Fondo blanco, 1 acento, llenado al ritmo de la voz igual. Script `g13_placas.py`.
