# ESPEC CIFRA — ref v10 0,00-2,87 («+50 piezas de contenido al mes»); revisión G4 23-10 a 30 fps
Script: `_scripts/g4_cifra.py` (medidor `g4_cifra_ref.py`). Par: ref 0→2,87 (a 2,90 hay corte + otro titular «en 3 cuentas distintas»: otro recurso, fuera del par).
Zoom/reencuadre: **ninguno en 0-2,87.** Los «ZOOM» de `capas_tramo` son la persona (se echa atrás 0,0-0,3 s: cara 176→150; el fondo —persianas, planta, ventana— no se mueve). En 2,90 sí hay corte + reencuadre ×0,89 (fuera del par).

## § Cuadro a cuadro — REFERENCIA (v10, 30 fps)
| t | evento | tipo · UNIDAD · cuadros · px · opac/escala/blur/curva · salida |
|---|---|---|
| 0,00 | las 5 capas YA están (el tramo arranca con el titular; su entrada no se ve) | titular = CARTEL de varias capas (bloque), seco |
| 0,00-2,87 | «Así es como» sans blanca chica · «produzco» serif lima · «+50» serif blanca gigante (detrás de la cabeza) · «piezas de / contenido» sans blanca 2 renglones a la derecha · «al mes» serif lima DELANTE | cada capa: ESTÁTICA (blanco-grande 21 900 px ±0,2 % y bbox idéntico en todos los cuadros; sin mov, sin escala, sin opacidad, sin blur); interletra negativa (letras que se pisan: «al mes»), sombra suave |
| 0,00-0,30 | la persona se echa atrás (pelo y 788→840) | movimiento de la persona, cámara fija |
| 0-2,87 | SUB: no hay | — |
| 2,87 | último cuadro del titular | |
| 2,90 | corte seco + reencuadre ×0,89; el titular SALE SECO; entra otro («en 3 cuentas / distintas») | fuera del par |

## § Cuadro a cuadro — NUESTRO (nuestro.mp4)
| n (t) | evento | tipo · UNIDAD · cuadros · px · curva · salida |
|---|---|---|
| 0-13 | a-roll plano, sin texto, sin sub | |
| 14 (0,467) | las 5 capas entran SECAS en el ataque de «Hoy» (voz 13,35 s medida): «Hoy» · «somos» lima · «+5000» · «en / Argentina» · «personas» lima delante | bloque, seco, 1 cuadro, opacidad 1, sin mov/escala/blur; interletra −0,055 em; sombras 8-24 px |
| 14-100 | todo estático; persona entre «+5000» (detrás, visible 93 %) y «somos/personas/en Argentina» (delante) | 87 cuadros = 2,9 s (ref 2,87) |
| 101 (3,367) | el titular SALE SECO | |
| 101+ | sub palabra por encuadre blanca (Poppins 46) desde la voz −1 cuadro, SECO | ya fuera del par |

## § Tabla evento por evento ref ↔ nuestro
| evento | ref | nuestro | ✔/✘ |
|---|---|---|---|
| a-roll: zoom/reencuadre | ninguno | ninguno (cámara fija) | ✔ |
| entrada | no visible (cuadro 0) | seco en «Hoy», 0 cuadros de apertura | ✔ (la ref no muestra otra) |
| movimiento/escala/opacidad/blur de las 5 capas | ninguno | ninguno | ✔ |
| vida | 2,87 s | 2,90 s | ✔ |
| salida | seco (+ corte y reencuadre ×0,89) | seco, sin corte | ✘ DECLARADO: el corte con reencuadre y el 2.º titular son otro recurso (par cortado en 2,87) |
| sub 0-2,87 | ninguno | ninguno | ✔ |
| capas y orden (sans arriba ENCIMA del lima; cifra detrás de la cabeza; lima inferior delante) | sí | sí (antes «Hoy somos» quedaba TAPADO por «más de»: corregido, la sans va encima) | ✔ |
| texto | «Así es como produzco +50 piezas de contenido al mes» | «Hoy / **somos** (lima) / +5000 (blanca, detrás) / personas (sans chica a la derecha de la cifra, x 727-1005) / **en Argentina** (lima grande abajo, 80 %)». G9 orden de lectura = ref: chico · lima · cifra · sustantivo chico · complemento lima grande (antes «en/Argentina» chico y «personas» lima: se leía «+5000 en Argentina personas»). Script `g9_cifra.py` | ✔ (material: lo que dice el clip B) |
| «+» | grueso | grueso (Abril Fatface; antes Fraunces con «+» fino y gris) | ✔ |
| interletra | negativa (se pisan) | −0,055 em | ✔ |
| letra serif | display de alto contraste, muy pesada | Abril Fatface (la más cercana de las que hay; sin Playfair Black en la casa) | ✘ DECLARADO: familia ≠, mismo estilo |
| letra sans | Poppins SemiBold/Bold | Poppins Bold (antes Inter 800) | ✔ |
| ancho de la cifra | 98 % | 95 % (tinta) | ✔ |
| ALTO de la cifra | ≈460 px (24 %) | 268 px (14 %) | ✘ DECLARADO: «+5000» tiene 5 glifos; a 98 % de ancho no da más alto |
| «en / Argentina» | x 723, 2 renglones, 285 px | x 723-725, 2 renglones, «Argentina» 275 px | ✔ |
| lima | (214,236,110) | (214,236,110) | ✔ |
| qué tapa la cabeza | tapa media «5» | cabeza tapa 7 % de la cifra (subida 25 px: sin tapar el número) | ✔ (más legible que la ref a propósito) |

## G10 (23-10) · termina cuando termina de hablar
- Duración: 4,60 s -> **4,46 s**; termina con «bajarlo» (silencio 4,22-4,50 del clip). Script `_scripts/g10_cifra.py` (copia del anterior, sin tocar el resto).
