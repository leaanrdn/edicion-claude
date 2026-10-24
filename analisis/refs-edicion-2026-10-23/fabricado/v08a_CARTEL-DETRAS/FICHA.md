# FICHA v08a · CARTEL gigante con letras detrás de la cabeza

## Recursos independientes (se usan solos o juntos)
- **TEXTO DETRÁS DE LA CABEZA** · serif Instrument Serif MAYÚS crema, cap ≤160 px, ≤8 caracteres por renglón, palabra que se dice y entra cuando se dice («PRENDIDA / PORQUE»); cae en 3 cuadros con fundido 2 · énfasis en la frase nuclear. Requiere recorte de persona.
- **REFLOW A 1 RENGLÓN ARRIBA** · a +0,76 s el cartel se achica a 1 renglón arriba del pelo (4 cuadros de cruce) y queda hasta el final · cuando el texto detrás ya cumplió. Solo. ⚠ cartel de 1 altura por renglón (`cartel_hook_una_altura` ✔).
- **SUB KARAOKE EN CAJA** · Crimson Pro 66 sobre caja #1F4032 (karaoke) · tramo siguiente. ⚠ choca con: FOUNDER sin karaoke / caja sólo del sub (réplica).
- **ACENTO VERDE EN LETRAS** · 2 letras #2F6E4E tapadas por la cabeza · detalle del cartel; ⚠ ≤1 acento.
- **Qué es:** cartel serif de 2 renglones DETRÁS de la persona; 2 letras del 2.º renglón en acento verde quedan tapadas por la cabeza. Cae en 3 cuadros y a 0,76 s se achica a 1 renglón arriba.
- **Cuándo:** el hook/frase nuclear («el pitido en el oído»); entra en «escuchar» (6,70 s), antes de la palabra clave.
- **Dónde:** renglón 1 y=20-164 (SOBRE el pelo, pelo y=273), renglón 2 y=233-377 (la frente tapa su centro). 85 % del ancho.
- **Tiempos:** entra 6,70 s; cae 3 cuadros con ease-out + fundido 2 cuadros; a +0,76 s (23 cuadros) pasa a 1 renglón (4 cuadros de cruce, entra con back); queda hasta el final (8,06).
- **Letra:** Instrument Serif Regular MAYÚS, cap 164 px, crema #F3ECE0, sombra 20 px / 0,5; 2 letras verde #2F6E4E. Sub: Crimson Pro 66 sobre caja #1F4032 (karaoke).
- **Cómo se hizo:** `_scripts/lote4.py v08a` (reusa `prof_lib`: texto -> persona recortada delante con el alfa de A). Tapado por letra medido con la máscara media del tramo.
- **Regla/gate que toca:** `cartel_hook_una_altura` (cada renglón en UNA altura: ✔), «cartel = 75 % del ancho» (ref 83-85 %: choque declarado), «JAMÁS con caja» (la caja es del SUB, no del cartel), `cartel_contraste` (crema sobre pared clara: sombra fuerte).
- **Costo:** 19 s de CPU (89 cuadros), 0 GPU.
- **Diferencia con la ref y por qué:** cap 8,5 % vs 17 %: nuestra cabeza está alta y el hueco sobre el pelo mide 273 px; sin las 3 tarjetas-video (no hay material); palabra clave 100 % visible, igual que la ref.

## G10 (23-10) · termina cuando termina de hablar
- Duración: 2,96 s -> **3,00 s**; termina con «oído» (voz termina 8,00; silencio hasta 8,12). Script `_scripts/g10_v08a.py` (copia del anterior, sin tocar el resto).
- REGLA 23-10 texto detrás de la cabeza (≤8 caracteres por renglón, 1-2 renglones, palabra que se dice, entra cuando se dice): «EL PITIDO / EN EL OÍDO» (9/10) -> «PRENDIDA» (8, dicha 5,04 = cuadro 0) / «PORQUE» (6, dicha 5,54 = u 0,41); reflow a 1 renglón «PRENDIDA PORQUE» (arriba, ya no detrás). cap tope 160 px.

## G12 (23-10) · fin de ORACIÓN + revisión del coordinador
- Título = palabra CLAVE «ESCUCHAR» (8 car., 1 renglón) que entra cuando se dice (onset 6,56 -2 cuadros) y la cabeza tapa <= 1/3 de abajo (visible medio 0,88, mín 0,84). Antes «PRENDIDA / PORQUE» (pobre). Fin en «oído». Script `g12_v08a.py`.

## G13 (23-10) · revisión del coordinador
- Sólo el contraste del título «ESCUCHAR»: verde (31,64,50) → (8,26,17) (casi negro; las tarjetas conservan su verde). WCAG medido sobre el fondo real píxel a píxel: p10 ≥ 4,82, mediana ≥ 6,40 (antes 3,2-3,9). Entrada, cabeza (visible medio 0,88, mín 0,84, ≤ 1/3 de abajo) y fin sin cambios. Script `g13_v08a.py`.

## G14 (23-10 noche) · tarjetas centradas + sub con NUESTRO tamaño
- **Tarjetas:** centros x 149/331/513 -> **358/540/722** (misma separación 182, misma y 1181, mismos tiempos/animaciones). Grupo medido en el render: x 275-805, centro **540** (±0); no tapa la cara (el mentón queda sobre las tarjetas).
- **Sub:** Crimson Pro 66 (45 px de tinta «lhk») -> **fs 125 = 85,6 px** (`texto_estandar.fs_para_asc(ttf, 85)`, SUB GRANDE). Frases (todas entran, ninguna se recortó): «prendida» 453 px, «paras de» 417, «el pitido en» 554, «el oído» 332 (tope 784). Caja #1F4032 con padding proporcional 26x14 -> **49x26**; caja y 1359 -> 1496 (tope = fondo de tarjetas 1327 + 32 px de aire; ≤ 1920). Radio de esquina de la caja = 7 px fijo en `lote4.kara_cache` (no escalado).
- **Contraste sub:** crema sobre caja 9,73; palabra aún no dicha (apagada) 3,72 (como antes; es el estado «no dicho» del karaoke).
- Sin cambios: «ESCUCHAR» detrás de la cabeza, verde (8,26,17) (contraste p10 4,82, mediana 6,40), tiempos, animaciones. Script `g14_v08a.py`; copia previa `nuestro_antes-g14.mp4`; medición `_scripts/g14_medir.py`.
