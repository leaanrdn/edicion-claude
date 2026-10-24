# FICHA v13a · CARTEL del hook detrás de la cabeza + luz de corte + eventuales (rehecha G5, 23-10)

## Recursos independientes (se usan solos o juntos)
- **CARTEL FIJO DE HOOK (3 renglones, uno DETRÁS de la cabeza)** · script / coral+blanco libre / «OÍDO?» detrás de la frente (≤8 car. por renglón detrás, ≥44 % visible), presente desde el cuadro 0, en una sola altura · arranque 0-3 s con hook. ⚠ choca con: nada si va con una sola altura; detrás de la cabeza exige persona recortada.
- **LLEGADA DESENFOCADA** · persona σ12→0 en 0,53 s + cámara ×1,115→1,0 · apertura del video. Solo.
- **LUZ DE CORTE HOOK→CUERPO** · luz A 8 cuadros hasta blanco, corte con velo ½, luz B 3 cuadros · cubrir el salto hook→cuerpo. ⚠ choca con: «nunca luz» (permitida sólo hook→cuerpo/réplica; acá réplica, declarado).
- **REENCUADRE + EMPUJE** · corte a ×1,26 y empuje ×1,12 (τ 0,17 s) tras el corte · después del salto. Solo.
- **TEXTO EVENTUAL EN CONJUNTO (línea + clave coral + bloques)** · línea blanca Anton, clave «MIRANDO» coral con glow que entra 4 cuadros con blur 8→0, luego 4 bloques palabra por palabra (.25/.5/.8/1, 2 cuadros antes de la voz); uno por encuadre, sin caja · cuerpo que sigue al hook.
- **Qué es:** cartel de 3 renglones (script / coral+blanco libre / «OÍDO?» detrás de la frente), luz que cubre el corte hook→cuerpo, y eventuales: línea blanca + clave coral con glow, luego bloques palabra por palabra.
- **Cuándo:** cartel desde el cuadro 0; luz y corte en «porque» (3,13 s); clave «MIRANDO» en su palabra (3,67); bloques hasta «en el oído» (8,06, fin de frase).
- **Dónde:** renglones base y=93 / 244 / 628 (texto detrás: «OÍDO?», 5 caracteres, 80 % de ancho, ≥50 % visible; clave coral 100 % sobre el pelo). Eventuales y=1232, clave debajo. REGLA 23-10: detrás de la cabeza ≤ 8 caracteres por renglón.
- **Tiempos:** persona desenfocada σ12→0 en 0,53 s + cámara ×1,115→1,0; luz A 8 cuadros hasta blanco, corte con velo ½, luz B 3 cuadros; ×1,26 tras el corte y empuje ×1,12 (τ 0,17 s); eventual 1 funde 5 cuadros; clave 4 cuadros con blur 8→0; palabras .25/.5/.8/1 en 4 cuadros, 2 antes de su voz.
- **Letra:** script Instrument Serif Italic; Anton (cartel y eventuales); coral #FF5C5C, borde blanco 3 px, glow σ16.
- **Cómo se hizo:** `_scripts/g5_v13a.py` (importa `lote4.py`: `Line`, `vis_of`, persona delante); luz sintética (gradiente naranja + velo blanco); curvas medidas con `g5_ramp.py`/`g5_cam.py` (ORB).
- **Regla/gate que toca:** legibilidad (clave 100 %, detrás ≥44 %); luz: permitida sólo hook→cuerpo/réplica (acá réplica, declarado); `cartel_hook_una_altura` ✔; ≤1 acento coral ✔.
- **Costo:** 61 s CPU, 0 GPU.
- **Difiere de la ref:** misma toma (la ref corta a otra más cerrada); sin whoosh; script no caligráfico; cartel con «OÍDO?» en vez de una frase de 3 renglones por la regla de 8 caracteres.

## G12 (23-10) · fin de ORACIÓN + revisión del coordinador
- 3.er renglón «EN EL OÍDO?» del MISMO tamaño que «POR EL PITIDO» (Anton 107 px, 43 % del ancho) y la cabeza (pelo y=279) cubre sólo el tercio de abajo; la pila se achicó a escala 0,80 para que el tope entre (>= 24 px). Legibilidad blanca mín 0,70 / media 0,89. Ref nueva termina en 5,64. Script `g12_v13a.py`.
