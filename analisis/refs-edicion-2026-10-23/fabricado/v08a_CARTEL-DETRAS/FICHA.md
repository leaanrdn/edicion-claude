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
