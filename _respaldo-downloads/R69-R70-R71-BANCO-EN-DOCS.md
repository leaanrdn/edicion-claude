# R69 · R70 · R71 — b-roll del BANCO en los docs (regla ALTERNATIVA) · PROMPT NUESTRO vs PROMPT DE ORIGEN

Criterio (04-10): después del segundo 9 todo puede ser banco; ≤ 25 % de (duración − 9 s) por video de origen; ningún clip dos veces en el video; el clip tiene que ser CASI IDÉNTICO al prompt (sujeto/sexo/edad, acción, estilo, encuadre y lugar). Ahora se compara **el prompt nuestro contra el prompt con que se generó el clip** (`BANCO CLIPS MENTRA LABS/_PROMPT_ORIGEN.json`, de las tandas R64-R69 con análisis plano a plano), no contra la descripción del índice. Ante la duda se genera.

**Total: 7 clips que se dejan de generar (16,8 s de banco), todos en R69 c3-c6. R70: 0. R71: 0.** (Antes: 5 en R69 + 1 en R71; de esos, el de R71 c5 se vuelve a generar y entran 2 nuevos en R69.)

## R69 · c3 (video ≈ 52 s)

| plano | t | NUESTRO PROMPT | PROMPT DE ORIGEN del clip | ruta · origen · s |
|---|---|---|---|---|
| c3-P09-PERFIL-VERDE | 16,5 s | Render 3D realista, hombre de 35 años de perfil, cabeza transparente, el cerebro pasa de naranja a verde, fondo turquesa liso. Plano medio. | Render 3d ultrarrealista médico: hombre de 28 años sin remera, de perfil, mano en la mandíbula, mueca de dolor, oído y cerebro en naranja, fondo turquesa liso. Veo: el naranja pasa a verde y la mueca a sonrisa. (media) | `alivio/3d/r68-ad3_man-glowing-ear-turning-green.mp4` · R68-ad3 (entró a 52,6 s) · 2,3 s |
| c3-P18-FRASCO-MANO | 39,3 s | ugc, primer plano de una mano con frasco de gotero Mentra cerrado frente a ventana de living, plantas desenfocadas. | ugc, primer plano de una mano con frasco de gotero Mentra cerrado, mesada de cocina de día con luz de ventana, plantas desenfocadas. Veo: gira el frasco hacia el lente. (media) | `frasco/real/r69-ad1_hand-turning-dropper-bottle.mp4` · R69-ad1 (entró a 42,7 s) · 2,1 s |

## R69 · c5 (video ≈ 53 s)

| plano | t | NUESTRO PROMPT | PROMPT DE ORIGEN del clip | ruta · origen · s |
|---|---|---|---|---|
| c5-P12-ESTOMAGO-CAPSULAS | 24,9 s | Render 3D médico del aparato digestivo, estómago con líquido amarillo donde se disuelven cápsulas, fondo naranja. | Render 3D médico realista de una pastilla que se disuelve en el estómago y pasa al hígado, ambos resaltados en amarillo brillante, órganos de fondo. (media) — dudoso (hígado y fondo); queda por el índice, que lo describe igual | `pastillas/genericas/r68-ad1_pill-dissolves-in-stomach.mp4` · R68-ad1 (23,1 s) · 2,3 s |
| c5-P13-SUBLINGUAL | 28,2 s | Render 3D médico, corte de perfil de una boca: gotas rosas bajo la lengua atraviesan la mucosa hacia los vasos, fondo oscuro. | 3d digital representation: sección bajo la lengua, una gota rosa se disuelve en el tejido, partículas brillantes entran a un vaso con glóbulos rojos. (alta, R64 c4 plano 11) | `sublingual/3d/r64-c4_viaje-lengua-vaso-coclea.mp4` · R64-c4 (40,7 s) · 3,9 s |
| c5-P14b-HEBRAS-NERVIO | 32,4 s | Render 3D médico: cabeza transparente de perfil con cerebro y nervio auditivo en rojo; hebras de colores entran por el cuello hacia el nervio. Fondo violeta. | Render 3D médico realista de una cabeza transparente de perfil con el cerebro iluminado y una estela de luz de colores que sube por el cuello hasta el oído, fondo violeta degradado oscuro. (media) | `oido/cerebro-nervio/r68-ad7_rainbow-trail-rises-to-brain.mp4` · R68-ad7 (entró a 11,2 s, slideshow) · 2,4 s |

## R69 · c6 (video ≈ 54 s)

| plano | t | NUESTRO PROMPT | PROMPT DE ORIGEN del clip | ruta · origen · s |
|---|---|---|---|---|
| c6-P21-FRASCO-POV | 42,4 s | ugc, primer plano de una mano con frasco de gotero Mentra cerrado junto a ventana luminosa de living, plantas en maceta. | (el mismo de c3-P18, otro video) | `frasco/real/r69-ad1_hand-turning-dropper-bottle.mp4` · R69-ad1 · 1,9 s |
| c6-P22-HOMBRE-FRASCO | 45,9 s | ugc, selfie: hombre argentino 60 años, canoso, camisa oscura, de pie, sonríe en el living de día con libros detrás, muestra un frasco de gotero Mentra cerrado. Mira a cámara, boca cerrada. | ugc, selfie: hombre argentino 55 años, canoso, remera negra, de pie y sonriente en el living de día con luz cálida, muestra un frasco de gotero Mentra cerrado junto al pecho. Mira a cámara, boca cerrada. (media) | `frasco/real/r69-ad1_man-lifts-dropper-bottle.mp4` · R69-ad1 (57,1 s) · 1,9 s |

Se generan (lo más cercano que había y por qué no): c5-P10/P11 selfies de mujer (35 años musculosa verde / 60 años blusa floreada ≠ 45 años camisa celeste, y P11 es «la misma mujer» que P10) · c5-P17 (camisa blanca, sala ≠ remera negra, living) · c6-P19 (hombre de 60 con anteojos ≠ de 28 sin remera) · c6-P20 (cabeza violeta de ESPALDAS ≠ de perfil) · 3D de oído/nervio/cabeza (r66-c3, r67-c6, r64-c4: color, forma o fondo distinto) · pixar y manos con ingredientes.

## R70 — 0 planos del banco

El único candidato (c2-P08 selfie con el gotero afuera y líquido rosa) es «el mismo hombre» de c2-P07, que se genera; los clips de banco con hombre son de otra persona, ropa y lugar. Los planos de persona repiten el personaje de la pieza.

## R71 — 0 planos del banco

Los dos 3D candidatos se descartan con el prompt de origen: c5-clip04 (r64-c7 es un corte de oído con partículas multicolor hacia la cóclea; el nuestro, interior de un vaso con glóbulos y partículas doradas) y c6-clip04 (r68-ad7 es de perfil con fondo violeta; el nuestro, de espaldas con fondo oscuro). Se generan.

## Cobertura del mapa de prompt de origen

Ver el informe en `IMPREVISTOS.md` / `TOOLING.md` (`scripts/banco/prompt_origen.py`): R64 y R65-ad1 se explican ahí.
