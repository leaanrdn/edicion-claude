# ESPEC DETRAS — ref v12 11,67-12,83 («TÍTULOS DETRÁS DE LA SILUETA»); revisión G4 23-10 a 30 fps
Script: `_scripts/g4_detras.py` (medidores `g4_refmed.py`, `g4_onset.py`, `g4_face.py`, `g4_nuestro_med.py`). Tiempos = ref/nuestro en s; cuadros a 30 fps.
Par: ref 11,67→12,83 (el corte de 12,83 trae otro recurso: fondo de puntos + tarjeta «ÓRBITA»; fuera del par). La ref antes de 11,73 es «SEGUIMIENTO DE ROSTRO» (otro recurso, no se copia salvo su zoom-out).

## § Cuadro a cuadro — REFERENCIA (v12)
| t | evento | tipo · UNIDAD · cuadros · dirección/px · opac/escala/blur/curva · salida |
|---|---|---|
| 11,70 | a-roll plano cerrado, cara 556 px; cartel «SEGUIMIENTO / DE ROSTRO» + sub «rostro» | (otro recurso) |
| 11,73 | cuadro INTERMEDIO: cara 434 px, fondo aún claro; cartel y sub ya no están | **zoom-out seco en 3 cuadros** (556→434→365 px = ×1,52→×1,19→×1,0; la cara baja ≈ 89 px) |
| 11,77 | aterriza plano cara 365 px; **fondo oscuro de golpe** (p30 91→59, persona clara); SIN texto y SIN sub | fondo: SECO, 1 cuadro, sin curva |
| 11,80 | entra RÓTULO «TÍTULOS / DETRÁS DE / LA SILUETA» + sub «títulos» | RÓTULO: tipo = eventual-rótulo estático (RECURSOS: CARTEL sin caja); UNIDAD = bloque (3 renglones a la vez); **fundido LINEAL de 7 cuadros** (11,80→12,00) alfa 0,17→0,97 (rot p99 86→206 sobre fondo 59; color final gris 210); sin movimiento, sin escala (x e y idénticos 11,83 vs 12,00), sin desenfoque; sombra suave; detrás de la silueta |
| 11,80 | sub «títulos» | tipo = **SECO (PALABRA)**; UNIDAD palabra; 1 cuadro a plena opacidad (px 1075→1176 en 1 cuadro); sin movimiento/escala/blur; sale SECO al entrar la siguiente |
| 11,84 | arranca la voz («tí-») | el sub y el rótulo salen 1 cuadro (0,04 s) ANTES de la voz; Whisper dice 11,94 (tarde 0,10 s) |
| 12,03 · 12,33 · 12,43 · 12,50 | sub «detrás» · «de» · «la» · «silueta» | todos SECO (PALABRA), 1 cuadro, misma altura (y 1346), blanco, minúscula bold ≈163 px de ancho en «títulos» |
| 12,80 | último cuadro con rótulo (vida 11,80→12,80 = 31 cuadros = 1,03 s) | |
| 12,83 | corte seco: rótulo SALE SECO (sin fundido, sin movimiento), fondo de puntos nuevo | SALIDA = corte (fuera del par) |
Cabeza vs rótulo: la silueta (pelo+cabeza, x≈220-720 de 1080) tapa el centro de los 3 renglones («TÍTU▮OS», «DET▮DE», «LA ▮ETA»): la ref tapa la palabra clave.

## § Cuadro a cuadro — NUESTRO (nuestro.mp4, medido con `g4_nuestro_med.py`; n = cuadro del mp4)
| n (t) | evento | tipo · UNIDAD · cuadros · px · curva · salida |
|---|---|---|
| 0-40 | a-roll a ×1,52 (anclado en la cara, ORG y+171), sub palabra por encuadre «porque… de» | plano cerrado previo |
| 42 (1,40) | ×1,19, sub EN BLANCO | zoom-out en 3 cuadros (×1,52→×1,19→×1,0) como la ref; cara baja ≈ 89 px |
| 43 (1,433) | aterriza ×1,0; **fondo oscuro seco** (p30 136→60: igual que la ref 59); sin texto, sin sub | SECO 1 cuadro |
| 44 (1,467) | RÓTULO + sub «escuchar» (voz medida 6,60 s = n45; entran 1 cuadro antes, como la ref) | rótulo: eventual-rótulo estático (CARTEL sin caja), UNIDAD bloque (3 renglones), **fundido LINEAL 7 cuadros** n44→n50 (rot p99 79→210), sin movimiento/escala/blur, sombra 14 px/0,35, detrás de la silueta, color final 210 |
| 55 · 62 · 67 · 73/74 · 77 | sub «el» · «pitido» · «en» · «el» · «oído» (voz − 1 cuadro, onset por energía) | SECO (PALABRA), 1 cuadro, sin movimiento; Poppins Bold 49 px (ancho de «títulos»=163 px de la ref) |
| 74 (2,467) | último cuadro del rótulo (31 cuadros = 1,03 s) | |
| 75 (2,50) | rótulo SALE SECO, fondo vuelve | SALIDA = corte seco |
G9 (23-10): GEOMETRÍA DE LA REF restaurada (el criterio «la cabeza no tapa la palabra clave» era del coordinador, no de Leandro; en una réplica manda la ref, que tapa su palabra clave). Script `g9_detras.py`. Ref medida (1080 de ancho): ojos y=810, cara Haar 374 px; centros de renglón desde los ojos = −0,404 / +0,152 / +0,598 anchos de cara (frente / nariz / boca); anchos 88 / 80 / 82 % (tinta medida 42-677, 73-647, 66-655 de 720); alto de letra 160/111/111 px = 0,43/0,30/0,30 de cara. Nuestro: ojos y=608, cara 526 px → centros 396 / 688 / 923; anchos 88/80/82 %.
**% visible de cada renglón (cuadro L+13, fuera de la silueta): ref «TÍTULOS» 65 % · «DETRÁS DE» 44 % · «LA SILUETA» 35 % ↔ nuestro «ESCUCHAR» 61 % · «EL PITIDO» 44 % · «EN EL OÍDO» 33 %.**

## § Tabla evento por evento ref ↔ nuestro
| evento | ref | nuestro | dif | ✔/✘ |
|---|---|---|---|---|
| zoom-out previo | ×1,52→×1,19→×1,0 en 3 cuadros | ×1,52→×1,19→×1,0 en 3 cuadros | 0 cuadros | ✔ (se agregó en G4; antes faltaba) |
| fondo oscuro | seco, p30 59 | seco, p30 60 | 0 cuadros, 1 nivel | ✔ (antes ×0,40=45) |
| hueco texto/sub tras el corte | 1 cuadro (11,77) | 1 cuadro (n43) | 0 | ✔ |
| entrada del rótulo | fundido lineal 7 cuadros 0,17→0,97 | lineal 7 cuadros 0,17→1,0 | 0 | ✔ (antes smoothstep 6 cuadros desde 0,35) |
| rótulo vs voz | −1 cuadro (0,04 s) | −1 cuadro | 0 | ✔ |
| sub: tipo/unidad/apertura | SECO palabra, 1 cuadro | SECO palabra, 1 cuadro | 0 | ✔ |
| sub vs voz | −1 cuadro | −1 cuadro (onset por energía; antes +2 sobre Whisper = 5 cuadros tarde) | 0 | ✔ |
| sub tamaño/letra | minúscula bold, «títulos» 163 px | Poppins Bold, ancho de «títulos» 163 px | 0 px | ✔ |
| vida del rótulo | 31 cuadros | 31 cuadros | 0 | ✔ |
| salida | seco | seco | 0 | ✔ |
| movimiento/escala/blur del rótulo | ninguno | ninguno | 0 | ✔ |
| color final del rótulo | gris 210 | gris 210 | 0 | ✔ |
| letra del rótulo | Inter ExtraBold-like MAYÚS | Inter 800 MAYÚS | familia igual | ✔ |
| **qué tapa la cabeza** | tapa «LOS/RÁS/SILUE» (palabra clave) | «ESCUCHAR» y «EL PITIDO» quedan ENCIMA/rozando la cabeza (visible 100/96 %); sólo «EN EL OÍDO» queda detrás (64 %) | 2 renglones ya no están «detrás» | ✔ G9: los 3 renglones detrás, la cabeza tapa el centro como en la ref (visible 61/44/33 % vs 65/44/35 %); PITIDO queda tapado igual que la palabra clave de la ref |
| renglones/anchos | 3 · 88/80/86 % · tamaños distintos por renglón | 3 · 88/80/82 % · 168/181/160 px de cuerpo | 0 pts | ✔ G9 (alto de letra 0,26/0,25/0,22 de cara vs 0,43/0,30/0,30: la cara nuestra es 1,4× más ancha y el ancho manda) |
| cartel previo «SEGUIMIENTO DE ROSTRO» + esquinas de tracking | sí (11,23-11,70) | no | — | ✘ DECLARADO: es otro recurso (par arranca en 11,67) |
| corte 12,83 a fondo de puntos + «ÓRBITA» | sí | no | — | ✘ DECLARADO: otro recurso, fuera del par (t1=12,83) |

## G10 (23-10) · termina cuando termina de hablar
- Duración: 3,03 (sin cambio) s -> **3,03 s**; termina con «oído». Script `_scripts/g10_detras.py` (copia del anterior, sin tocar el resto).
- REGLA 23-10: «ESCUCHAR / EL PITIDO / EN EL OÍDO» (8/9/10) -> «PITIDO» (6 caracteres, 1 renglón, ancho 88 %, fila a -0,55 anchos de cara sobre los ojos, 74 % visible); entra con «pitido» (-2 cuadros, fundido lineal 7 cuadros); el fondo oscuro sigue hasta el final.
