# 11 · DespertarFeroz
- url: https://x.com/DespertarFeroz/status/2114364367009349702
- nota de Leandro: sin nota
- duración: 105,9 s · 720x1280 · formato: explainer con animación 3D médica (sin persona) y subs karaoke con resaltado cian; revisado completo con hojas 0–105 s (el estilo se mantiene: mismo sub, ver R4–R5 para variantes nuevas)

### R1 · SUB — frase de 2 renglones con palabra activa resaltada (karaoke por palabra, cian)
- tipo: SUB / TEXTO-DINAMICO
- cuándo: desde t=0 hasta el final (105 s); frase nueva cada ≈ 1,5–2,5 s
- apertura (curva de entrada): el bloque entra con el texto «normal»; la palabra activa se resalta pasando de blanco chico a cian grande (≈ +45 % de tamaño) en 1 solo cuadro (MEDIDO por máscara cian a 30 fps: 3,9 k→9,1 k píxeles en un cuadro a 0,33 s; corte seco, sin rebote ni fade); en ese mismo cuadro la palabra anterior vuelve al tamaño base
- salida: corte seco al cambiar de frase; dentro de la frase el resaltado avanza una palabra cada ≈ 0,3–0,6 s
- tempo: 3–6 palabras por frase en 1–2 renglones; sincro exacta con la voz; una palabra clave por frase en cian grande (QUÉ, PASARÍA, COMIERAS, DIENTE, CRUDO, AJO, ALICINA, COMBATE, 30, ARTERIAL…); en cambios de frase el resaltado salta a la 1.ª palabra del nuevo bloque
- espacio: centro ≈ 73 % del alto (banda 66–80 %, medida en las hojas), 50 % del ancho; ancho máx ≈ 55 % (hasta ≈ 90 % cuando la palabra cian es larga); 1.er renglón ≈ 71 %, 2.º renglón ≈ 77 %; 1–3 renglones (hasta 4 en frases largas) centrados; sobre fondo de animación (no hay cara que tapar); margen inferior ≈ 20 %
- tipografía: display tipo cómic en versalitas (Bangers / Komika Axis); el texto base en MAYÚSCULAS «small caps» blanco, mayúscula ≈ 2 % del alto; la palabra activa en cian #19E8E0 con mayúscula ≈ 3,5 % del alto (la caja de la palabra mide 4,3 %), cursiva ligera; contorno negro ≈ 3 px + sombra dura abajo-derecha; sin caja
- recorte: edicion/recortes/11_1_sub-karaoke-1-renglon.png · edicion/recortes/11_2_sub-karaoke-2-renglones.png · edicion/recortes/11_3_sub-karaoke-2-renglones-b.png · edicion/recortes/11_5_sub-alicina.png
- por qué sirve: el cambio de tamaño+color guía el ojo palabra por palabra y da ritmo a una animación sin personas; el contorno negro lo hace legible sobre rosa/naranja.

### R2 · SUB — corte de palabra en el renglón (defecto a no copiar)
- tipo: SUB
- cuándo: 16–17 s (SANGUÍ/NEOS), 57–58 s (DAÑ/INAS), 84–85 s (ANTIBI/ÓTICO), 87–88 s (Cá/NCER), 91–92 s (CARDIOVASCUL/AR, SIGNIFICATIVAM/ENTE), 102 s (INMEDIATAMEN/TE): 6 casos
- apertura: corte seco
- salida: corte seco
- tempo: ≈ 1,3 s; la palabra se parte a mitad («SANGUÍ|NEOS») y el resaltado cian cae sobre la mitad
- espacio: igual que R1
- tipografía: igual; además hay glifos mal renderizados (el «10» sale «IO», «8 A IOL de mercurio», «ó» minúscula suelta dentro de la versalita)
- recorte: edicion/recortes/11_4_corte-palabra-sanguineos.png · edicion/recortes/11_7_corte-palabra-cancer.png
- por qué sirve: sólo como aviso: nunca partir una palabra entre renglones.

### R3 · TRANSICION — corte seco entre escenas 3D (estómago → vellosidades → vaso sanguíneo)
- tipo: TRANSICION
- cuándo: cada ≈ 8 s exactos (≈ 7,8 / 15,8 / 24 / 32 / 40 / 48 / 56 / 64 / 74 / 82 / 90 / 98 s): son clips de 8 s pegados con corte seco (sin transición) y el sub no se reinicia con el corte
- apertura: corte seco sin efecto; la cámara de cada escena avanza lento (dolly-in) durante 7–8 s
- salida: corte seco
- tempo: escena de 8 s; el sub sigue en el mismo lugar (≈ 73 % del alto) entre escenas; el último plano (105 s) queda sin sub
- recorte: n/a
- por qué sirve: mantiene el sub fijo y el fondo cambia: el texto es la constante.

### R4 · SUB — bloque largo de 3–4 renglones con palabra cian gigante
- tipo: SUB / TEXTO-DINAMICO
- cuándo: t≈89–97 s («RIESGO / CARDIOVASCULAR / SIGNIFICATIVAMENTE / REDUCIDO», «30 DIENTES», «INMEDIATAMENTE después»); también «DOS LOS GLÓBULOS / BLANCOS / AUMENTAN» (28–30 s) y «SEMANA TRES LA / MICROBIOTA / INTESTINAL» (53–55 s)
- apertura: igual que R1 (cambio de palabra activa en 1 cuadro, texto base chico + 1 palabra cian grande)
- salida: corte seco al cambiar de frase
- tempo: 4–5 palabras por bloque, 2,5–3,5 s; la palabra cian grande puede ocupar un renglón entero (≈ 90 % del ancho)
- espacio: bloque de 3–4 renglones, 66–82 % del alto, centrado, alineación centrada, interlineado apretado (≈ 3,3 % del alto por renglón)
- tipografía: la de R1; la palabra cian grande sube a mayúscula ≈ 5 % del alto cuando es la única del renglón
- recorte: edicion/recortes/11_6_sub-4-renglones.png
- por qué sirve: la jerarquía por tamaño/color se mantiene aun con frases largas.

## Lo más robable
- Sub karaoke con palabra activa en cian +45 % (contorno negro 3 px) en 2 renglones a 72–74 % del alto: una palabra clave por frase (p. ej. «ZUMBIDO», «30 DÍAS»), cambio en 1–2 cuadros.
- Texto base chico en versalitas blanco con la clave en color: jerarquía por tamaño y color en el mismo bloque.
- Evitar el corte de palabra entre renglones (6 casos en este video: SANGUÍ/NEOS, DAÑ/INAS, Cá/NCER…): para Mentra partir sólo entre palabras y revisar acentos y cifras.
- Un plano nuevo cada 8 s exactos con el sub fijo a 73 % del alto: ritmo regular de clip de Veo (8 s) con una palabra cian por frase.
