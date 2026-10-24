# ESPEC v11c · CTA AMARILLO («PÁGINAS» → «COMENTARIOS») — ref v11 31,0-34,0 · nuestro = clip F ad6/03 (16,5-19,5)
Tira a 15 fps sobre 31,9-33,0 (recorte del tercio inferior). Script: `eventual_lote1.py::v11c`.

| capa | referencia (medido) | nuestro | ✔/✘ |
|---|---|---|---|
| a-roll | talking head full, zoom 1,04 lento (+1,1 %/s), cuello/pecho; mentón 999 | clip F (720p escalado a 1080), sin zoom | ✘ declarado (el zoom lento no se copió: no es parte del recurso) |
| SUB | 1 renglón, 1-3 palabras, **Inter Bold 700 minúscula, interletra apretada (−3 %)**, blanco, sombra difusa, ≈54 % del ancho para «comentá páginas», centro y 1177 = mentón + 178, **SECO** («por privado» → «comentá páginas» en 32,23) | Inter 700 74 px (=580 px de ancho para «comentá páginas»), tracking −3 %, blanco, sombra, centro = mentón 860 + 178 = 1038, SECO: «y no te lo» / «digo yo» / «te lo dicen» / «estos comentarios» | ✔ |
| EVENTUAL | `"PÁGINAS"` entre comillas rectas, **Inter ExtraBlack 900 MAYÚS, tracking −4 %, AMARILLO #FFD400**, sombra suave; 67 % del ancho, mayúscula ≈ 80 px (caja 126), centro y 1286 = sub + 109; sin caja | `"COMENTARIOS"` Inter 900 105 px, tracking −4 %, amarillo (255,212,0), sombra; ancho ≈ 81 % (13 caracteres: la ref 9); centro = sub + 109 = 1147 | ✔ (ancho ✘ declarado: palabra más larga; el cuerpo baja de ≈126 a 105) |
| APERTURA | **sube desde ≈ +170 px bajo su sitio con blur y opacidad**: 32,17 fantasma (≈35 %), 32,23 blur fuerte, 32,30 y 1380, 32,37 y 1340, 32,43 y 1311, 32,50 y 1300, 32,57-32,70 llega a 1290 (≈15 cuadros, **ease-out cúbica, sin rebote visible**), blur sale en ≈9 cuadros, opacidad plena a los 5 | mismas curvas: dy 170 → 0 en 0,50 s ease-out cúbica, blur 14 → 0 en 9 cuadros, opacidad 35 → 100 % en 5 cuadros; arranca **2 cuadros antes del cambio de sub** (ref: 32,17 vs sub 32,23) | ✔ |
| duración | 1,8 s (hasta el final del video) | 1,0 s (18,52 → 19,5 = fin del clip F) | ✘ (el clip se acaba) |
| chips de iconos | 3 tarjetas blancas con emoji (carpeta/micro/dinero) que se desvanecen DETRÁS del eventual en 32,2-32,77 | **no se copian** (recurso aparte, ver `CHIPS/`); no hay 3 cosas dichas en F | ✘ declarado |
| acento | amarillo único (CTA); el sub es blanco | amarillo único | ✔ |
| vuelta del sub | no hay: el sub y el eventual conviven hasta el final | ídem | ✔ |

Choque con la casa: el eventual convive con el sub (la casa dice «UNA lectura por tramo»); se copia y se declara. Palabra entre comillas rectas = copia fiel.

## G10 (23-10) · termina cuando termina de hablar
- Duración: 3,00 s -> **3,12 s**; termina con «comentarios» (voz termina 19,42). Script `_scripts/g10_v11c.py v11c` (copia del anterior, sin tocar el resto).
- solo +0,12 s de silencio final.
