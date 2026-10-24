# ESPEC v08a — ref v08 0,0-2,7 («CLAUDE / EDITED» + 3 tarjetas-video) · REHECHA G6 23-10
Ref: `capas_tramo.py v08 0 2.7` + tiras 15 fps (0-3,2 s) + 30 fps en cada entrada/salida + ORB de cámara. Nuestro: clip A tramo 5,10-8,06 s (2,96 s), script `_scripts/g6_v08a.py` (+ `g6_cards.py`). Cuadro = t×30.

## § Cuadro a cuadro — REF (v08, 30 fps). Campos: tipo · UNIDAD · cuadros · dirección/px (lienzo 1080) · opacidad/escala/blur/curva · SALIDA
| t (cuadro) | capa | evento |
|---|---|---|
| 0 | cámara | **ZOOM de asentado** ×1,040 → 1,000 en 10 cuadros, ease-out (ORB sobre el fondo: 1,040 · 1,027 · 1,017 · 1,008 · 1,004 · 1,001; deriva ty −20 px). Desde 0,33 s escala 1,000 ± 0,005: **no hay otro zoom ni reencuadre ni corte** (los «×0,85/×1,19» de `capas_tramo` eran ruido de detector de cara por los dedos) |
| 0-4 | CARTEL «CLAUDE» | tipo: RENGLÓN que SUBE con máscara de su línea de base (cortina de renglón; no existe nombre en RECURSOS: el más cercano es ASIENTA) · UNIDAD renglón · 4 cuadros · sube ≈45 px, recortado abajo por su baseline · opacidad 100 % desde el cuadro 0, escala 1,0, blur 0, ease-out · salida: reflow (0,67) |
| 3-9 | CARTEL «EDITED» | igual, 3 cuadros de retraso, 6 cuadros, recorrido ≈120 px bajo su máscara (a 0,00 sólo asoma la «E») |
| 0-20 | color del cartel | **color POR PÍXEL según la luz del fondo**: crema (243,236,224) sobre pared oscura, verde oscuro (≈#1F4032) sobre el cielorraso claro; el corte de color sigue el filo cielorraso/pared (borde duro). Sin sombra. 2 renglones, cada uno ≈83 % del ancho, cap ≈231 px (12 % del alto) |
| 20-29 (0,67-0,97) | CARTEL reflow 2→1 | tipo: REFLOW (cada renglón viaja a su sitio) · UNIDAD renglón · 9 cuadros · «CLAUDE» sube-izq (cap 231→135 px, escala ×0,58), «EDITED» se corre a la derecha y sube; EDITED con 2 cuadros de retraso · sin fundido, sin blur · curva ease in-out (arranque lento 0,67-0,74, fuerte 0,77-0,87) · cierra en 1 renglón al 89 % (x 60-1020), cap 135 px, cap-top y≈255 · salida: queda hasta 2,67 y la imagen entera pasa a tarjeta (2,73) |
| 0-… | SUB | tipo KARAOKE en CAJA verde #1F4032, esquinas redondeadas · UNIDAD frase (bloque, 1 renglón, 3-4 palabras) con palabra pintada · y fijo 1360 · «Claude» lista (crema) en cuadro 0, «edited» pasa de apagado a crema en el cuadro 13 (0,43; Whisper 0,40), «this» en el 21 (0,70) · cambio de color SECO (1 cuadro, sin rampa) · frase nueva en el cuadro 29 (0,97) SECO: caja se redimensiona instantánea, 0 cuadros, sin fundido ni desplazamiento · salida: swap seco |
| 26 (0,87) | TARJETA 1 | tipo: TARJETA-VIDEO (mini-reel) POP · UNIDAD tarjeta · 5 cuadros: entra a escala 0,70 desde (+63, +147 px) abajo-derecha de su casilla → 1,08 (cuadro 28) → 1,0 (30) · opacidad 100 %, blur 0, ease out-back · casilla x 66-288, y 444-834 (222×390 px, radio ≈12, borde crema ≈3 px) · fondo verde #1F4032, titular arriba, video del presentador abajo (≈60 %), chip blanco «▶ 1M+ views» abajo-izq (117×24 px, aparece cuadro 35 con fundido de 3 cuadros) |
| 26-31 | titular T1 | serif condensado crema 2 renglones «I DIDN'T / EDIT» (≈13 px de cap en hoja = 40 px) |
| 31-36 | titular T1 | CAMBIO: los renglones serif se van (fundido 4-6 cuadros, sin mover) y entra «A SINGLE» en sans negro pesado (Inter Black-like), 1 renglón · UNIDAD renglón · «EDIT» queda 6 cuadros más apagándose |
| 47-52 (1,57-1,73) | titular T1 | 2.º renglón «SECOND» sube con máscara (corta «SE…») 5 cuadros, ≈22 px |
| 56-66 (1,87-2,20) | titular T1 | la columna sube un renglón: «OF THIS / SECOND» → «OF THIS / VIDEO.» (roll 4 cuadros) |
| 46 (1,53) | TARJETA 2 | POP idem: escala 0,73 desde (+36, +123 px) → 1,07 → 1,0 en 5 cuadros · casilla x 309-531 · contenido: collage 3×2 de reels + presentador (1,54) → cuadro del presentador en cuarto (1,93) → fondo crema con foto inset (2,14) → «EDITED» serif oscuro entra (≈2,40) |
| 64 (2,13) | TARJETA 3 | POP: escala 0,73 desde (0, +118 px) → 1,08 → 1,0 · casilla x 552-774 · video de otra persona a pantalla completa; «BIGGER» sans negro pesado blanco con borde oscuro hace POP en 2,30-2,34 (cuadros 69-70), centrado |
| 82 (2,73) | cierre | la imagen entera se achica a una 4.ª tarjeta sobre fondo verde (FUERA del tramo t1 = 2,7) |

## § Cuadro a cuadro — NUESTRO (`nuestro.mp4`, 89 cuadros, 30 fps)
| cuadro | capa | evento (medido en la tira 30 fps y por construcción en `g6_v08a.py`) |
|---|---|---|
| 0-10 | cámara | zoom de asentado ×1,040 → 1,001 con la MISMA tabla medida en la ref (ORB sobre el nuestro: 1,024 → 1,000, incluye la deriva propia del clip) · sin otro zoom, sin corte |
| 0-4 | CARTEL «EL PITIDO» | RENGLÓN que SUBE con máscara de baseline · renglón · 4 cuadros · 45 px · opacidad 100 % · ease-out cúbico |
| 3-9 | CARTEL «EN EL OÍDO» | idem, +3 cuadros de retraso, 6 cuadros, 100 px |
| 0-… | color | por píxel: luz del fondo (suavizada σ 14) >128 → verde #1F4032, si no crema; sin sombra. Casi todo el fondo nuestro (madera clara) da verde: cartel verde (la ref es mayormente crema por su pared oscura) |
| 20-29 | reflow | cada renglón viaja a su sitio del renglón único, escala ×0,55 (cap 164→89), EDITED +2 cuadros, smoothstep (ease in-out), sin fundido · cierra en 1 renglón 89 % del ancho, baseline y=175 |
| 0-… | SUB | KARAOKE en caja verde, y 1360, Crimson Pro 66 · palabra pintada 1 cuadro ANTES de la voz (−0,03 s, como la ref) · swap de frase SECO |
| 26 | TARJETA 1 | POP, 5 cuadros, 0,72 → 1,07 → 1,0 sobre desvío (+63,+147)×0,75 · casilla bajo el mentón: x 66-232, y 1035-1327 (166×292 = ×0,75 de la ref) |
| 26-36 | titular T1 | «NO / PARAS» serif (cap 33 px) → fundido 5 cuadros → «NO PARAS» sans Inter Black 900; chip blanco «▶ 0:08» entra en el cuadro 35 con fundido de 3 cuadros |
| 47-52 | titular T1 | 2.º renglón «DE ESCUCHAR» sube 22 px con fundido 0 (sale de abajo) |
| 64-69 | titular T1 | la columna sube un renglón: «DE ESCUCHAR / EL PITIDO.» (roll 5 cuadros, ease-out) |
| 45 | TARJETA 2 | POP idem (+36,+123)×0,75 · video real del founder (clip C, a pantalla completa) → en 2,12 pasa a fondo crema con video inset y en 2,40 entra «ESCUCHAR» serif oscuro (5 cuadros, sube 14 px + fundido) |
| 63 | TARJETA 3 | POP idem (0,+118)×0,75 · video real del founder (clip D) con «EL / PITIDO» sans negro blanco con borde, POP en 2,30 (escala 0,8 → 1 out-back, fundido 2 cuadros) |
| 82+ | cierre | no se hace (fuera de t1 = 2,7); las tarjetas quedan hasta 2,96 |

## Tabla evento por evento ref ↔ nuestro
| # | evento | ref (cuadro) | nuestro | diferencia | ✔/✘ |
|---|---|---|---|---|---|
| 1 | zoom de asentado | ×1,04→1,0 / 10 cuadros | misma tabla | escala ✔ (el nuestro suma la deriva del clip) | ✔ |
| 2 | otro zoom / reencuadre / corte | ninguno (medido) | ninguno | — | ✔ |
| 3 | cartel entra (renglón sube con máscara) | 0-4, 45 px; L2 +3 | 0-4, 45 px; L2 +3 | = | ✔ |
| 4 | cartel: 2 renglones al 83 % ancho | 83 %, cap 12 % | 85 %, cap 8,5 % | la regla de la casa = 75 %; el hueco sobre el pelo (273 px) limita la cap → choque declarado | ✔ (adaptado) |
| 5 | color del cartel por luz del fondo | crema/verde por píxel | igual regla | el fondo nuestro es claro → casi todo verde | ✔ (misma regla, otro fondo) |
| 6 | reflow 2→1 renglón | 20-29 | 20-29 | = (escala 0,58 vs 0,55) | ✔ |
| 7 | palabra clave libre de la cabeza | CLAUDE 100 % | «EL PITIDO» 100 % visible (medido), 2.º renglón 86 % | = | ✔ |
| 8 | sub karaoke caja, palabra en 1 cuadro, swap seco | cuadros 13, 21, 29 | mismo mecanismo, −1 cuadro | = | ✔ |
| 9 | tarjeta 1: pop 5 cuadros 0,70→1,08→1,0 | 26 | 26 | = | ✔ |
| 10 | titular T1: serif 2 renglones → sans, 2.º renglón sube, roll | 26 / 31 / 47 / 64 | 26 / 31 / 47 / 64 | textos propios (lo que se dice) | ✔ |
| 11 | chip «▶ 1M+ views» | aparece en 35 (fundido 3) | «▶ 0:08» fijo desde 26 | entra con fundido de 3 cuadros en 35 como la ref; el texto NO inventa cifra de vistas: «▶ 0:08» (duración real de A) | ✔ (texto adaptado: cifra real) |
| 12 | tarjeta 2: pop, cambio de contenido (collage → inset → crema + serif) | 46 / 58 / 64 / 72 | 45 / — / 64 / 72 | sin collage de 6 mini-reels (no hay 6 reels propios); sí video real + cambio a crema + serif | ✔ (equivalente real) |
| 13 | tarjeta 3: pop + «BIGGER» pop | 64 / 69 | 63 / 69 | = | ✔ |
| 14 | posición de las tarjetas | sobre la cabeza (y 444-834) | bajo el mentón (y 1035-1327), escala ×0,75 | el founder nuestro está alto y SE ACERCA a cámara (mentón 910→1030 px, Haar): arriba no entran y la cara no se tapa | ✔ (adaptado) |
| 15 | cierre a 4.ª tarjeta (2,73) | fuera del tramo | no | t1 = 2,7 | ✔ |
| 16 | luz / transición / música | sin luz; música | sin luz; voz de A | | ✔ |

**Rol del texto:** el cartel es el hook (doc madre), entra con la 1.ª palabra del tramo; «EL PITIDO EN EL OÍDO» se DICE recién en 2,16 s (pitido) → el cartel adelanta la idea (texto del doc madre, no sigue la voz).
**Gate cartel_contraste:** el «E» del borde izquierdo sale crema sobre madera media unos 0,4 s (regla de color por píxel sin sombra): en pieza real iría con caja o sombreado; declarado.

## G10 (23-10) · termina cuando termina de hablar
- Duración: 2,96 s -> **3,00 s**; termina con «oído» (voz termina 8,00; silencio hasta 8,12). Script `_scripts/g10_v08a.py` (copia del anterior, sin tocar el resto).
- REGLA 23-10 texto detrás de la cabeza (≤8 caracteres por renglón, 1-2 renglones, palabra que se dice, entra cuando se dice): «EL PITIDO / EN EL OÍDO» (9/10) -> «PRENDIDA» (8, dicha 5,04 = cuadro 0) / «PORQUE» (6, dicha 5,54 = u 0,41); reflow a 1 renglón «PRENDIDA PORQUE» (arriba, ya no detrás). cap tope 160 px.
