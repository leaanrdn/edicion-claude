# ESPEC POPOUT — ref v12 2,17-3,53 («MARCO RECORTADO»); revisión G4 23-10 a 30 fps
Script: `_scripts/g4_popout.py` (medidores `g4_pop_ref.py`, `g4_onset.py`, tiras `g4_crop.py` con grilla de píxeles). Par: 2,17→3,53 (1,36 s).
Zoom/reencuadre dentro del tramo: **no** (el plano interior no cambia). Sí en 3,53-3,56: la persona crece ×1,3 y corte a un plano cerrado con cartel «ZOOM» (otro recurso, fuera del par).

## § Cuadro a cuadro — REFERENCIA (v12)
| t | evento | tipo · UNIDAD · cuadros · dirección/px · opac/escala/blur/curva · salida |
|---|---|---|
| 2,13 | escena previa «INTERFAZ» | (otro recurso) |
| 2,17 | corte SECO: fondo = a-roll desenfocado y oscuro (≈×0,2), MARCO redondeado (890 px de ancho x 94-984, radio ≈44, borde crema 4 px, resplandor), RÓTULO «MARCO / RECORTADO» y la persona recortada ya delante (cabeza 8 px por DEBAJO del borde superior) | marco y rótulo: SECOS (opacidad 1 desde el 1.er cuadro); rótulo: eventual-rótulo estático (CARTEL sin caja), UNIDAD bloque (2 renglones), MAYÚS sans bold blanco-gris, 108 px por renglón, sombra suave; no se mueve en todo el tramo |
| 2,17-2,20 | la cabeza queda quieta 2 cuadros | |
| 2,20-2,34 | la cabeza SALE del marco: sube ≈88 px (borde inferior de la cabeza 560→497 en px de 720) con ease-out en ≈5 cuadros (progreso 0,42 / 0,61 / 0,75 / 0,95 en 2,24 / 2,27 / 2,30 / 2,34); el marco sube 9 px en el mismo lapso | POPOUT = movimiento vertical de la capa persona sobre el marco; sin cambio de escala medible (Haar 283→272 px, ±error); sin desenfoque |
| 2,20 | sub «marco» (voz medida 2,24 s) | SECO (PALABRA), 1 cuadro, 1 cuadro (0,04 s) antes de la voz; blanco minúscula bold, «recortado» = 263 px de ancho; y 1345 = pelo+558 |
| 2,47 | sub «recortado» (voz 2,51 s) | SECO, mismo estilo, reemplaza a «marco» |
| 2,34-3,50 | todo quieto (marco, rótulo, persona con su movimiento natural) | |
| 3,53 | último cuadro; persona ya ×1,3 sobre el marco (cuadro de transición) | |
| 3,56 | corte seco a plano cerrado «ZOOM» | SALIDA = corte (fuera del par) |

## § Cuadro a cuadro — NUESTRO (nuestro.mp4)
| n (t) | evento | tipo · UNIDAD · cuadros · px · curva · salida |
|---|---|---|
| 0-23 | a-roll normal, sub palabra por encuadre | |
| 24 (0,80) | corte SECO a fondo desenfocado ×0,20 + marco (x 94-984, y 372-1259, r 44, borde crema 4 px, glow) + rótulo «LA TELE / PRENDIDA» (Inter 800, 76 %, 158 px, gris 240, sombra) ; cabeza 88 px por debajo de su posición final (= 8 px bajo el borde) | marco y rótulo SECOS, opacidad 1, estáticos (voz «tele» medida 2,36 s = n26: corte 2 cuadros antes, como la ref) |
| 24-25 | cabeza quieta 2 cuadros | |
| 26-30 | la cabeza SUBE 88 px, ease-out cuadrática en 5 cuadros: dp = 56,3 / 31,7 / 14,1 / 3,5 / 0 (progreso 0,36 / 0,64 / 0,84 / 0,96 / 1) ; marco sube 9 px (5,8 / 3,2 / 1,4 / 0,4 / 0) | POPOUT; sin escala, sin blur |
| 25 | sub «tele» SECO (voz −1 cuadro, onset por energía) ; «prendida» n~34 | |
| 65 (2,67) | marco, rótulo y fondo SALEN SECOS (41 cuadros = 1,36 s) ; vuelve el plano completo | SALIDA = corte |

## § Tabla evento por evento ref ↔ nuestro
| evento | ref | nuestro | dif | ✔/✘ |
|---|---|---|---|---|
| corte de entrada | seco, 2 cuadros antes de la voz | seco, 2 cuadros antes de la voz | 0 | ✔ |
| marco: geometría | 890 ancho, r 44, borde 4 px crema, glow | 890, r 44, 4 px, glow 0,14 | 0 | ✔ |
| borde superior bajo la cabeza (final) | ≈80 px (medido a 30 fps; la ficha vieja decía 36) | 80 px | 0 | ✔ (corregido en G4) |
| cabeza arranca dentro del marco y SALE | 8 px bajo el borde → 80 px sobre él | 8 px bajo → 80 sobre | 0 | ✔ (faltaba: antes ya nacía afuera y quieta) |
| curva de la subida | ease-out ≈5 cuadros tras 2 cuadros quieta | ease-out cuadrática 5 cuadros tras 2 quieta | ±0,1 de progreso | ✔ |
| marco sube 9 px | sí | sí | 0 | ✔ |
| fondo | blur+oscuro ≈×0,2 | blur σ30 ×0,20 | 0 | ✔ |
| rótulo: entrada | seco, opacidad 1 | seco, opacidad 1 | 0 | ✔ |
| rótulo: posición | y 315/450 (hay aire sobre la cabeza) | baselines 135/268 (sobre el pelo en y 292; no hay más aire) | −180 px | ✘ DECLARADO: nuestro plano deja 292 px sobre el pelo; la ref 645 |
| rótulo: letra | sans bold MAYÚS 2 renglones, largo 76 % | Inter 800 MAYÚS, 2 renglones, largo 76 % | 0 | ✔ |
| sub: tipo/unidad | SECO palabra, 1 cuadro | SECO palabra, 1 cuadro | 0 | ✔ |
| sub vs voz | −1 cuadro | −1 cuadro | 0 | ✔ (antes +2 sobre Whisper: la ref lo tenía 0,27 s ANTES que Whisper) |
| sub tamaño/y | 263 px («recortado»), pelo+558 | 263 px, pelo+558 | 0 | ✔ |
| vida | 41 cuadros | 41 cuadros | 0 | ✔ |
| salida | corte a plano cerrado «ZOOM» (persona ×1,3 en 3,53) | corte seco al plano completo | — | ✘ DECLARADO: el «ZOOM» es otro recurso |
| escala de la persona al salir | sin cambio medible | sin cambio | 0 | ✔ |

## G10 (23-10) · termina cuando termina de hablar
- Duración: 3,00 s -> **4,08 s**; termina con «y dejarla prendida» (silencio 5,46-5,60). Script `_scripts/g10_popout.py` (copia del anterior, sin tocar el resto).
- sub agrega «y», «dejarla», «prendida».
