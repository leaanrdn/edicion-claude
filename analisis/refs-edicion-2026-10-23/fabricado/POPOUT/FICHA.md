# POPOUT — la persona dentro de un marco y la cabeza rompe el borde

## Recursos independientes (se usan solos o juntos)
- **POPOUT (MARCO CON CABEZA FUERA)** · el a-roll en marco redondeado con borde crema, fuera el mismo a-roll oscuro y desenfocado, la persona recortada por encima para que la cabeza salga del borde superior (88 px) · tramo de 1-1,5 s que quiere énfasis visual. Solo, sin rótulo. ⚠ requiere recorte de persona; el MARCO ya existe en la casa.
- **ROTULO FIJO ARRIBA (2 renglones)** · Inter 800 MAYÚS ~130 px blanco sobre el fondo oscurecido, fijo mientras vive el marco · titular del tramo. Se usa también sin marco.
- **SUB PEGADO ABAJO** · Poppins Bold 54 blanco, y=850, agrega las palabras que siguen · tramo del marco. ⚠ choca con: una sola lectura (rótulo + sub conviven, como la ref).
- **Qué es:** el a-roll se ve en un marco redondeado con borde crema; fuera, el mismo a-roll oscuro y desenfocado; la persona recortada va por encima del marco, así la cabeza «sale» del borde superior.
- **Cuándo:** un tramo de 1-1,5 s de la frase; acá en «la tele prendida» (entra en «tele», 2,38 s).
- **Dónde:** marco x 98-982, y 328-1215 (884x887); borde a 36 px bajo el pelo (292); rótulo 2 renglones arriba y=75/195 (cabeza en 292); sub y=850.
- **Tiempos:** corte seco (0 cuadros), vida 1,36 s, salida seca. Sin curva (la ref no anima el marco).
- **Letra:** rótulo Inter 800 MAYÚS ≈130 px blanco, sombra 10 px/0,55; sub Poppins Bold 54 blanco.
- **Cómo se hizo:** `_scripts/replica.py popout` sobre clip A + recorte existente: rect redondeado supersampleado 2x, anillo, `blur_dark`, y `persona*(m)` sobre todo.
- **Gates que toca:** `aroll_escala` OK (1,0); `cartel_contraste` (blanco sobre fondo ×0,2 OK); una sola lectura: rótulo + sub conviven como en la ref (choque declarado); el «marco recortado» ya existe en la casa como MARCO (`marco_pip`), lo nuevo es la capa de persona encima.
- **Costo:** 17,5 s CPU; 0 GPU.
- **Difiere de la ref:** rótulo en y=75/195 en vez de 315/450 (nuestro pelo está en 292, no cabe más arriba) y por eso más cerca del borde del cuadro; la persona nuestra es más ancha (hombros afuera del marco, igual que en la ref); sin leve glow exterior extra.
- **G4 (23-10):** la cabeza ahora SALE del marco (88 px, 2 cuadros quieta + ease-out de 5; marco +9 px); borde a 80 px bajo el pelo (la ficha decía 36); sub 1 cuadro antes de la voz; corte 2 cuadros antes del ataque. Script `g4_popout.py`; detalle en ESPEC.

## G10 (23-10) · termina cuando termina de hablar
- Duración: 3,00 s -> **4,08 s**; termina con «y dejarla prendida» (silencio 5,46-5,60). Script `_scripts/g10_popout.py` (copia del anterior, sin tocar el resto).
- sub agrega «y», «dejarla», «prendida».

## G12 (23-10) · fin de ORACIÓN + revisión del coordinador
- Fin en ORACIÓN (Whisper medium sobre nuestro.mp4): termina en «...el pitido en el oído» (8,10 s del clip A). Antes cortaba en «y dejarla prendida» (la oración seguía). 4,08 -> 6,60 s; sub palabra a palabra extendido con los onsets medidos. Script `g12_popout.py`. Sin freeze en el recorte de la cara.
