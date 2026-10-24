# TARJETA — sub en tarjeta blanca de 2 renglones (réplica fiel de v06 0-5 s)

## Recursos independientes (se usan solos o juntos)
- **SUB EN TARJETA** · cada bloque en caja blanca redondeada (radio 45), siempre 2 renglones, texto negro Poppins Bold 51 px, Title Case con UNA palabra en MAYÚS, cambio SECO, centro y=1090 · subtítulo completo de una pieza. ⚠ choca con: «texto sin caja» y «sub blanco».
- **PUNCH-IN EN JUMP CUT** · a-roll ×1,11 sostenido con corte seco (sólo agranda) · tramo de 2 s para romper la monotonía. Se usa solo con cualquier sub.
- **Qué es**: cada bloque en caja blanca redondeada, 2 renglones siempre, texto negro; cambia SECO; hook en Title Case con UNA palabra en MAYÚS, el resto minúscula.
- **Cuándo**: subtítulo completo de la pieza (reemplaza al sub).
- **Dónde**: centro vertical FIJO y=1090 (tope ≈998, ≈100 px bajo el mentón como la ref 80-110), x=540; ancho = texto + 82 px.
- **Tiempos**: bloques a 7,28 · 8,50 · 9,70 · 11,68 s, 0 cuadros de transición. Punch-in ×1,11 del a-roll de 9,70 a 11,68 s (la ref hace jump cuts con punch).
- **Letra**: Poppins Bold 51 px (ref «Cómo Cambiar Tu Identidad» = 742 px), negro; tarjeta radio 45, alto 183, padding lateral 41, interlínea 62, sin sombra ni borde (medidos en la ref).
- **Cómo se hizo**: `_scripts/replica.py t`; capas en `ESPEC.md`.
- **Regla/gate**: choca con «texto sin caja» y «sub blanco»; punch-in respeta `aroll_escala` (sólo agranda).
- **Costo**: 7,2 s CPU.
- **Diferencia con la ref**: no replicamos el ×0,79 (achica el a-roll: gate); sólo un punch en 6 s (la ref 1 cada 4,6 s); centro y=1090 en vez de 1218 por otra altura de cabeza.

## G10 (23-10) · termina cuando termina de hablar
- Duración: 7,90 (fuente) s -> **8,84 (fuente; 7,71 s de video por el jump cut) s**; termina con «lengua.» (silencio 12,72-13,06). Script `_scripts/g10_tarjeta.py` (copia del anterior, sin tocar el resto).
- la 3.ª tarjeta queda hasta el final.

## G12 (23-10) · fin de ORACIÓN + revisión del coordinador
- Sin «,» ni «.» en «Adentro», «fácil», «noche». Fin en «...debajo de la lengua» (oración). Script `g12_tarjeta.py`.

## G13 (23-10 noche) · revisión del coordinador
- El audio llegaba a «debajo de la lengua» pero la última tarjeta seguía en «y 15 gotas / a la noche» hasta el final → tarjeta nueva «debajo / de la lengua» desde 11,68 (onset de «debajo» medido en `g12_x2.py`, mismo clip D). Mismo script `g12_tarjeta.py` (editado). Backup `nuestro_antes-g13.mp4`.
