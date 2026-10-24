# H62 — el CUERPO común (44,6 s) · variante A (h1) vs B (h2/h6)
Analizado sobre h1, 1080x1920 · 60 fps. Tiempos: «abs» = segundo de h1; «c» = abs − 8,30 (convención del coordinador).
Equivalente en los otros hooks = abs + desfase: **h2 +0,94 · h3 −1,50 · h4 +0,08 · h5 −0,78 · h6 +0,76** (alineado por audio y por cuadro, no por Whisper).
[medido] = script · [visto] = tira/hoja. Posiciones: primero respecto del ENCUADRE (techo y=0, piso y=1920, izq x=0, der x=1080).

## 0. Lo MÁS importante: A y B son el MISMO render
- [medido] Con el desfase alineado a 1/60 s (h2 −0,037 s, h6 −0,037 s respecto de lo medido por Whisper) la diferencia media de píxel contra h1 en TODO el cuerpo es **0,51 (h2) y 0,50 (h6)**, máximo 1,9 y 1,8 (ruido de compresión), **0 cuadros por encima de 2** (15 fps, 669 cuadros). Diferencia de media de canal BGR = 0,0. Mitad sup/inf 0,49/0,53.
- Los «picos 3,1 y 2,8 a +15,5 s y +25,5 s» y las diferencias 0,4-3,1 de la medición previa eran **un cuadro de desfase** en los cortes (mismos 24 cortes a ±0,1 s en h1, h2, h3, h6) [medido: cortes por diferencia de cuadros, iguales en los cuatro].
- Audio [medido]: nivel idéntico (RMS A/B −0,12 a +0,03 dB), correlación tras alinear 0,97-0,98 (h3, h4, h5), 0,97 (h6), 0,84 (h2: algo más de diferencia de codec/mezcla; no confirmado si hay otra capa).
- Conclusión: **B no es otra edición**: mismo sub, mismos b-roll, mismos eventuales, mismo grading. Lo único que cambia entre hooks en la unión es el **destello blanco hook→cuerpo** (ver §5), su intensidad y el cuadro exacto: h1 luma 194-201 (2 cuadros a 60 fps, 7,95-7,97) · h4 232-241 (8,05-8,07) · h5 236-244 · h6 229-241 · h2 118 (débil) · h3 130-150. En todos el destello cae 0,33-0,37 s ANTES del «arranque Whisper» del cuerpo: **el cuerpo real empieza en el primer corte tras el destello** (h1 7,98 s), no en 8,30; la voz arranca ≈ 8,06 [medido: salto de energía +18 dB en 8,06-8,10].
- ⚠ nota para quien compare hooks: A = h3/h4/h5 y B = h2/h6 era un artefacto de alineación; no hay dos variantes de cuerpo.

## 1. Formatos del cuerpo (hay 4; el cuerpo es 72 % b-roll en pantalla)
| formato | dónde | cuándo |
|---|---|---|
| **SPLIT-ARRIBA**: b-roll en la mitad superior + persona (a-roll recolocado) abajo; borde difuminado ≈ 90 px (degradé oscuro del b-roll sobre la persona) | b-roll techo 0 → piso ≈ 860 (≈ 55 % del alto); persona: cabeza ≈ techo 1180 · piso 740, centrada o algo a la izq | 8,0-19,9 (menos 18,57-19,93) · 22,7-26,5 · 31,6-33,0 · 34,2-36,8 y varios más (ver tabla) |
| **PERSONA RECORTADA sobre b-roll a pantalla completa** (silueta sin fondo, abajo-izq) | b-roll ocupa 0-1920; persona: izq 0 · der ≈ 480-540 (≈ 45-50 % del ancho), techo ≈ 1240 · piso 0 | 18,57-19,93 (frasco) · 26,47-29,47 (más chica o sin persona) · 31,57-33,03 · 40,10-43,43 · 47,60-52,94 |
| **A-ROLL FULL** (persona grande, plano medio, fondo de su cuarto) | cabeza techo ≈ 560-640 · hombros piso ≈ 0-200 | 17,2-18,57 · 19,93-22,70 · 29,47-31,57 · 33,03-34,20 · 38,77-40,10 · 43,43-47,60 |
| **B-ROLL FULL SIN PERSONA** | pantalla completa | 26,47-28,27 (corte de oído) y 28,27-29,47 («6 ACTIVOS»), 3,0 s sin persona |

## 2. Línea de tiempo (abs h1 · c = abs − 8,30)
Cortes seguros [medido, diferencia de cuadros d>40 a 10 fps]: 24 en 44,6 s = 1 cada 1,86 s: abs 9,93 · 11,17 · 13,33 · 15,43 · 17,20 · 18,57 · 19,93 · 22,70 · 24,77 · 26,47 · 28,27 · 29,47 · 31,57 · 33,03 · 34,20 · 35,60 · 36,77 · 38,77 · 40,10 · 41,43 · 43,43 · 47,60 · 49,60 · 50,97 (+ el de entrada 7,98).
No hay jump cuts dentro de ningún plano de a-roll: cada tramo de a-roll es UNA toma continua (el más largo, 43,43-47,60, 4,17 s) [medido: sin saltos d>12 dentro de los tramos].

| abs (c) | se DICE | recurso (formato) | b-roll / contenido | apertura / nota |
|---|---|---|---|---|
| 7,95-7,98 (−0,35) | «…pero se puede reducir mucho.» | **DESTELLO BLANCO** hook→cuerpo, 2 cuadros 60 fps (luma 194-201 contra 133 vecinos) + cuerpo entra en SPLIT-ARRIBA | — | corte duro; la persona entra 1 cuadro GRANDE (7,98) y asienta en 3-4 cuadros a su tamaño (8,02) = «asienta» |
| 7,98-9,93 (0-1,6) | «Seguro ya probaste de todo» | SPLIT-ARRIBA | oreja con aro rojo, empuje lento (+2,4 % en 1,7 s; ORB) | sub SECO |
| 9,93-11,17 (1,6-2,9) | «el otorrino» | SPLIT-ARRIBA | pantalla de audiometría (texto de UI legible) | |
| 11,17-13,33 (2,9-5,0) | «el ruido blanco, la tele prendida para dormir» | SPLIT-ARRIBA | mujer en cama, luz azul (b-roll estático, ORB 1,00) | |
| 13,33-15,43 (5,0-7,1) | «y el pitido en el oído siguió ahí» | SPLIT-ARRIBA | cerebro 3D naranja con mano en la frente; **push-in +58 %** en 1,9 s (ORB 1,578) | |
| 15,43-17,20 (7,1-8,9) | «porque todo eso lo tapa» | SPLIT-ARRIBA | hombre con auriculares tapándose el oído | **EVENTUAL «lo / TAPA»** (16,50-17,1+) sobre el b-roll |
| 17,20-18,57 (8,9-10,3) | «pero no va a la causa.» | A-ROLL FULL | — | sub bajo, sobre el pecho: techo ≈ 1384 |
| 18,57-19,93 (10,3-11,6) | «Por eso existe MENTRA» | PERSONA RECORTADA sobre b-roll | mano sosteniendo el frasco Mentra, la modelo detrás; persona chica abajo-izq | corte duro (el punto cae en 18,52-18,66 y el corte en 18,57: **b-roll nunca cruza el punto**) |
| 19,93-22,70 (11,6-14,4) | «un suplemento natural que trabaja sobre una causa real» | A-ROLL FULL, 2,77 s | — | **EVENTUAL «causa / REAL»** a 22,0 (fade 21,90→22,17); lo anterior a esto = 2,07 s sin nada nuevo salvo el sub |
| 22,70-24,77 (14,4-16,5) | «que es la poca circulación al oído» | SPLIT-ARRIBA | glóbulos rojos en vaso, push-in +38 % | |
| 24,77-26,47 (16,5-18,2) | «Tiene ginkgo biloba que es el que» | SPLIT-ARRIBA | manos con hojas de ginkgo (estático) | |
| 26,47-28,27 (18,2-20,0) | «ayuda a que le llegue más sangre al oído» | B-ROLL FULL SIN PERSONA | corte transversal del oído, push-in +20 % | sub sobre el b-roll |
| 28,27-29,47 (20,0-21,2) | «y 6 activos más.» | B-ROLL FULL SIN PERSONA | célula ciliada + rayo azul | **EVENTUAL «6 / ACTIVOS»** 28,33-29,67 sobre b-roll full |
| 29,47-31,57 (21,2-23,3) | «No te lo elimina porque eso no existe» | A-ROLL FULL | — | **CARD «¿SE CURA?»** (sticker de pregunta IG) 29,60-31,5 |
| 31,57-33,03 (23,3-24,7) | «le baja el volumen.» | PERSONA RECORTADA | onda roja de pulso | |
| 33,03-34,20 (24,7-25,9) | «A las dos semanas» | A-ROLL FULL | — | **EVENTUAL «a las / 2 SEMANAS»** 33,2-34,3 (la mano hace el 2) |
| 34,20-35,60 (25,9-27,3) | «lo primero que se suele notar» | SPLIT-ARRIBA | conducto auditivo con instrumento | |
| 35,60-36,77 (27,3-28,5) | «es que dormís mejor» | SPLIT-ARRIBA | hombre sentado en cama de noche | |
| 36,77-38,77 (28,5-30,5) | «al mes el pitido afloja» | PERSONA RECORTADA, persona chica abajo-izq | silueta cabeza azul/roja | **EVENTUAL «al / 1 MES»** 37,00-37,55 (0,55 s) dentro del b-roll |
| 38,77-40,10 (30,5-31,8) | «a los 3 meses» | A-ROLL FULL | — | **EVENTUAL «a los / 3 MESES»** 39,0-40,0 |
| 40,10-41,43 (31,8-33,1) | «la mayoría ya convive» | PERSONA RECORTADA | señor mayor con guitarra + cerebro verde neón arriba | sub sobre la cara del señor |
| 41,43-43,43 (33,1-35,1) | «con mucho zumbido en el oído.» | SPLIT-ARRIBA/ persona chica | pareja riendo tomando mate | |
| 43,43-47,60 (35,1-39,3) | «Probalo que tenés 60 días de garantía, si a vos no te baja» | A-ROLL FULL, 4,17 s | — | **EVENTUAL «60 días de / GARANTÍA»** 44,67-46,33 + **CARD «¿Y si a mí no me funciona?»** 46,40-47,67 (se encadenan sin hueco) |
| 47,60-49,60 (39,3-41,3) | «te vamos a devolver todo el dinero,» | PERSONA RECORTADA | manos acomodando dos frascos | |
| 49,60-50,97 (41,3-42,7) | «sin excusas.» | PERSONA RECORTADA | dos frascos en mesa de taller | |
| 50,97-52,94 (42,7-44,6) | «Tocá el botón acá abajo y empieza hoy.» | PERSONA RECORTADA | frasco solo en mesa de madera, ventana al fondo | **TEXTO LEGAL** 4 renglones (51,70-53) y fin. **No hay endcard ni freeze: el video termina cortado en el fin de la frase.** |

## 3. Subtítulo (los 5 ejes) [medido sobre h1]
- **Modo**: PALABRA POR ENCUADRE, 1 palabra por encuadre; a veces 2 («eso lo», «no te», «si a», «vos no», «por eso», «en el»). Cadencia ≈ 0,33 s por encuadre (mediana TIMELINE 0,33 s; 1 palabra mediana, máx 2).
- **Apertura**: SECO — cambia de una palabra a la otra en UN cuadro (a 30 fps: «Seguro» hasta 8,53, «ya» desde 8,57; «probaste» desde 8,87; «de» desde 9,27; «todo» desde 9,63), sin opacidad, sin escala, sin desplazamiento [visto, tira 8,2-9,7 a 30 fps]. Salida = la palabra siguiente; no hay salida propia.
- **Color por palabra en grupos de 2**: la palabra que se dice va AMARILLA y la otra BLANCA (46,4 «si»amarillo+«a» blanco → luego «si» blanco + «a» amarillo) = color karaoke por palabra. En grupos de 1, siempre amarillo. [visto 29,6-30,0; 46,4-46,9]
- **Color**: amarillo puro, BGR medio (10, 236, 251) = RGB ≈ #FBEC0A, con sombra negra difusa (halo ~6-8 px) y sin contorno duro.
- **Tipografía** [visto, recorte de tira]: sans geométrica extrabold, minúscula, interletra normal (parece Montserrat ExtraBold/Black; no confirmado).
- **Tamaño**: caja amarilla medida «Seguro» 261 x 77 px (24 % del ancho; con descendente), «probaste» 318 x 78 (29 %), «oído» 159 x 63 (15 %), «elimina» 262 x 67, «botón» 263 x 147 (incluye acento y la «b» sobre una ventana de color parecido; ignorar alto). Altura de letra efectiva ≈ 63-78 px de caja: entre SUB CHICO (≈63) y SUB GRANDE (≈85).
- **Posición**: centrado (izq 414 · der 405 en «Seguro»). Cuatro alturas según formato: SPLIT-ARRIBA = en el borde del split, **techo 1030 · piso 813** (≈ 70 px por encima del pelo de la persona: pegado a la cabeza); A-ROLL FULL = **techo ≈ 1384 · piso ≈ 470** (sobre el pecho/«camisa oscura», bajo el cuello); PERSONA RECORTADA = en el centro del b-roll, **techo ≈ 940-1030 · piso ≈ 830-900** (en el medio del cuadro, nunca pegado a la persona de abajo); sobre b-roll full = centro del cuadro (techo ≈ 940).
- **Se vacía** mientras dura un texto eventual de arriba (TAPA, REAL, ACTIVOS, SEMANAS, MES, MESES, GARANTÍA) = «UNA sola lectura por tramo». Con las CARDS (¿SE CURA?, ¿Y si a mí…?) el sub SIGUE (la card no lo reemplaza).

## 4. Textos eventuales como CONJUNTO (los 5 ejes)
Todos blancos, MAYÚSCULA en la palabra grande + línea chica en minúscula/mixta, sombra negra suave; sin caja. Los 7 forman 3 conjuntos:
**Conjunto ÉNFASIS-CAUSA (3)**: «lo / TAPA» · «causa / REAL» · «6 / ACTIVOS». 2 renglones: arriba chico (línea de palabra pequeña), abajo palabra grande. Apertura FADE de opacidad 0→100 % en 5-8 cuadros a 30 fps (TAPA 16,50→16,67 = 5 cuadros; REAL 21,90→22,20 = 9; ACTIVOS 28,33→28,57 = 7), sin desplazamiento (y igual ±4 px), sin escala; curva aproximadamente lineal [visto]. Salida: seca en 1 cuadro (el sub amarillo vuelve en el cuadro siguiente) [visto 37,55 para MES; resto por TIMELINE]. Posición:
- TAPA: línea chica techo ≈ 540 · «TAPA» techo ≈ 700 · piso ≈ 1130; ancho ≈ 50 % (izq 270 · der 270). Sobre el b-roll del hombre, dentro de la mitad de arriba.
- REAL: «causa» techo ≈ 316 · «REAL» hasta ≈ 495; izq 399 · der 395 (26 % del ancho) sobre el techo de madera, sobre el pelo del presentador.
- ACTIVOS: «6» centro ≈ 515 · «ACTIVOS» centro ≈ 620; ancho ≈ 57 % (izq 230 · der 230), sobre b-roll full.
**Conjunto TIEMPOS (3)**: «a las / 2 SEMANAS» (33,2 → 34,3, 1,0 s) · «al / 1 MES» (37,00 → 37,55, 0,55 s) · «a los / 3 MESES» (39,0 → 40,0, 1,0 s). Misma plantilla (línea chica + cifra grande, blanco, mismo fade 6 cuadros: 33,20→33,40 · 37,00→37,20 · 39,03→39,23). Posición: arriba, el texto ocupa techo ≈ 270-480, ancho 41-54 % (MESES izq 320 · der 322; SEMANAS ≈ 54 %; MES 50 %), centro x = 540. Dos de los tres sobre a-roll full (arriba del pelo), uno sobre b-roll (MES, ≈ techo 550-760, sobre la cabeza del b-roll). La cifra sube en tamaño con el b-roll o el a-roll sin cambiar de lugar. El del medio es el más corto y NO se corta del b-roll.
**Conjunto GARANTÍA (2 + 1)**: «60 días de / GARANTÍA» (44,67 → 46,33, 1,67 s; fade 44,67→44,90 = 7 cuadros; izq 261 · der 262, ancho 52 %, «GARANTÍA» techo ≈ 440) → CARD «¿Y si a mí no me funciona?» (46,40 → 47,67): tarjeta blanca redondeada con check verde, izq 192 · der 195 (64 %), techo ≈ 215 · piso ≈ 1530; **aparece SECA** (ausente en 46,37, presente en 46,40) → TEXTO LEGAL final.
**Cards fuera de conjunto**: sticker «Preguntas / ¿SE CURA?» (estilo sticker de IG: cabecera degradé violeta→naranja, cuerpo blanco), 29,60 → 31,5, izq 220 · der 221 (59 %), techo ≈ 235 · piso ≈ 1510; aparece SECA (ausente 29,57, presente 29,60) y NO reemplaza al sub.
**Texto legal** (51,70 → 53,0): 4 renglones blancos chicos, ancho ≈ 93 %, techo ≈ 425; fade 51,70→51,90 (6 cuadros); sin caja; sobre el frasco.
- **Entrada vs palabra**: «TAPA» entra 0,07 s antes de la palabra «TAPA» que dice la voz; los de tiempo entran justo al decir «a las dos…», «al mes», «a los tres…» (≤ 0,1 s); GARANTÍA entra con «60 días» (Whisper 44,67) [medido contra el TIMELINE].
- **¿Detrás de la cabeza?** No hay ninguno en el cuerpo (mirado: todos los textos están arriba, sobre el techo/b-roll, sin recorte de silueta que los tape).

## 5. Capas (por tramo grande)
- **Cámara (ORB sobre el fondo)**: a-roll quieto en todos los tramos (zoom 0,98-1,02; TIMELINE) — no hay zoom de cámara sobre la persona. El único movimiento es el **empuje lento (Ken Burns) de 3 b-rolls**: cerebro 13,33-15,43 +58 %, glóbulos 22,70-24,77 +38 %, corte de oído 26,47-28,27 +20 %; oreja +2,4 %. El resto de b-roll estático (ORB 1,00 ± 0,02) [medido, escala ORB fin/inicio en la franja superior].
- **Jump cuts**: no hay dentro del a-roll; cada a-roll es una toma entera; el ritmo lo dan los cortes de formato.
- **Grading**: sin B/N, sin desenfoque, sin viñeta [visto]; los b-roll vienen con su propio color (azul en cama, rojo/azul en cabeza) y el sub lleva halo oscuro para leer. Degradé oscuro del borde del split ≈ 90 px.
- **Luz**: UN SOLO destello (7,95-7,97 abs), en la unión hook→cuerpo; en los 24 cortes del cuerpo hay saltos de brillo pero son cambios de contenido (ambos lados distintos), no cuadros blancos [medido: sólo 7,95-7,97 supera +18 de luma sobre sus vecinos como pico aislado].
- **Sonido** [medido, h1]: la voz del cuerpo ≈ −14 dB RMS; el hook ≈ −21 dB (7 dB más bajo, otra captación). Silencios entre frases ≈ −30 dB → no hay cama de música audible entre frases [no confirmado si hay música muy baja bajo la voz]. Ataques de energía (+14-22 dB en 20 ms) alineados con cortes: 8,06 · 13,46 · 15,46 · 24,82 · 29,54 · 36,84 · 43,48 · 51,02 (8 de 24 cortes; el resto = ataques de voz, no distinguibles) [no confirmado que sean SFX].
- **Cierre**: termina en el fin de la frase, sin endcard ni logo-end ni freeze; el CTA lo dice la voz («Tocá el botón acá abajo y empieza hoy»), el video acompaña con el frasco full + texto legal [visto]. Sin botón, sin flecha ni cartel de CTA.

## 6. Recursos independientes (usables solos)
1. **SPLIT-ARRIBA CON BORDE DIFUMINADO + SUB EN EL BORDE** = b-roll arriba (55 %) + persona abajo con degradé de ≈ 90 px; sub 1 palabra pegado a la cabeza (≈ 70 px sobre el pelo). Solo: cualquier a-roll hablado con b-roll ilustrativo. Cercano a nuestro SPLIT; diferencia: b-roll arriba SIEMPRE y la persona NO recortada.
2. **PERSONA RECORTADA DELANTE DEL B-ROLL FULL** (silueta abajo-izq, 45-50 % del ancho) + sub en el centro del b-roll. Solo: tramos de producto / ambiente. ⚠ choca con: «sub PEGADO a cabeza+cuello» (aquí el sub queda a 360-500 px de la cabeza de la persona recortada, en el centro del b-roll) [medido].
3. **SUB 1-2 PALABRAS SECO CON COLOR POR PALABRA** (amarillo la dicha, blanca la otra). ⚠ choca con: «subs y eventuales preferiblemente BLANCOS» (el sub es 100 % amarillo/blanco-amarillo); y con «FOUNDER sin karaoke/k-bold» si se llevara a FOUNDER (el color por palabra es karaoke por palabra). 1 solo acento (amarillo) → cumple «≤ 1 acento».
4. **EVENTUAL DE 2 RENGLONES (línea chica + palabra grande, fade 6 cuadros, blanco)** — 7 usos: TAPA, REAL, ACTIVOS, SEMANAS, MES, MESES, GARANTÍA. Solo: énfasis de cifra/causa. Cumple «JAMÁS con caja». El texto eventual REEMPLAZA al sub mientras vive (UNA lectura por tramo) ✔.
5. **CONJUNTO TIEMPOS (2 SEMANAS · 1 MES · 3 MESES)** misma plantilla escalonada = línea de tiempo hablada sin placa. Solo: promesas de resultado en el tiempo.
6. **CARD DE PREGUNTA / OBJECIÓN** («¿SE CURA?» sticker IG; «¿Y si a mí no me funciona?» tarjeta con check) — aparecen SECAS, aprox. 1,3-1,9 s, en el MISMO cuadro superior que los eventuales. El sub sigue. Solo: antes de responder una objeción.
7. **DESTELLO HOOK→CUERPO** (2 cuadros 60 fps) = separador de bloque, nunca en los cortes del cuerpo.
8. **EMPUJE LENTO EN B-ROLL ESTÁTICO** (+20…+58 % en ≈ 2 s sobre 3 de 19 clips) = movimiento barato para b-roll de ilustración 3D.
9. **TEXTO LEGAL final de 4 renglones en el CTA** sobre el producto (fade 6 cuadros).

## 7. Contra reglas de la casa (con números medidos; no resuelto)
- `BROLL.md`: **≤ 2,2 s por clip** — 19 clips: 1,17-2,16 s, media **1,69 s** ✔ (máx 2,16 en 11,17-13,33). **Nunca cruza un punto** ✔ (puntos en 18,52-18,66, 24,70, 29,36, 33,04, 43,34, 50,90: cortes en 18,57 · 24,77 · 29,47 · 33,03 · 43,43 · 50,97). **≤ 5 s sin la persona** ✔: lo más largo SIN persona = 3,0 s (26,47-29,47). **≤ 3 seguidos**: ⚠ choca con: 5 clips seguidos (7,98-17,20, 9,2 s) y 4 (22,70-29,47, 6,8 s) — pero la persona está visible en SPLIT en 100 % de los cuadros menos en 26,47-29,47; no queda claro si la regla cuenta b-roll con persona visible → se señala, no se resuelve. **Sublingual 3D** (≥ 4 b-rolls → 1): ⚠ choca con: 19 clips y ninguno es sublingual (hay un frasco, no una gota absorbida).
- `SUBS-CARTELES-OVERLAYS.md`: paleta del video = amarillo (acento, 1) + blanco; ✔ ≤ 1 acento; las cards llevan degradé violeta/naranja y check verde (elementos de UI replicados) — no resuelto si cuentan como acento. Mínimo compensado: sub caja 63-78 px, no medido contra la tabla por tipografía. **Sub «no tapa cabezas»**: ⚠ choca con: «existe» en 31,33-31,57 (0,24 s) techo ≈ 925 sobre la boca de la persona; «la / ya / convive» en 40,10-41,43 (1,33 s) sobre la CARA del señor del b-roll (techo ≈ 920, ancho 15 %); «por eso / existe» sobre la etiqueta del frasco (18,6-19,9) tapando MENTRA [visto]. **Eventual sin caja** ✔. **Eventual REEMPLAZA al sub** ✔ (7/7); **detrás de la cabeza**: 0 casos. **Texto en pantalla estático** (cartel): ninguno propio (todo es eventual o card).
- `FOUNDER-GRABACION-REAL.md` «algo distinto cada 3 s de a-roll full-screen»: ✔ medido: el hueco más largo sin cambio de formato/eventual/card dentro del a-roll full = 2,07 s (19,93 → eventual en 22,0); el a-roll de 4,17 s (43,43-47,60) tiene eventual a 1,24 s y card a 2,97 s del inicio. ⚠ ojo: el hueco 17,20-18,57 es 1,37 s sin nada salvo el corte (ok).
- `TRANSICIONES-RITMO-SONIDO.md` «nunca luz salvo hook→cuerpo»: ✔ un solo destello, justo en esa unión; 0 luces en los 24 cortes.
- Regla nueva de hoy «DETRÁS de la cabeza ≤ 8 caracteres/renglón»: n/a (no hay detrás). «Muestras terminan en el fin de la frase, nunca freeze»: ✔ el video termina cortado en «…empieza hoy» sin freeze.

## 8. Qué nos llevamos (≤ 8)
1. **El cuerpo cambia de formato en CADA corte (≈ 1,86 s por plano, 24 cortes), con a-roll sin jump cuts**: la variedad la da el formato (split / recortada / full), no el corte dentro de la toma → impacta `FOUNDER-GRABACION-REAL.md` (algo distinto cada 3 s) y `EDICION-CORTES-Y-MOTOR.md`.
2. **Sub de 1 palabra SECO, amarillo con halo, que cambia de altura según el formato** (borde del split / pecho / centro del b-roll) → `SUBS-CARTELES-OVERLAYS.md` (palabra por encuadre; ya contempla SECO). Probar sub amarillo como acento único en vez de blanco: ⚠ interactúa con «preferiblemente blancos».
3. **Plantilla única de eventual de 2 renglones (línea chica + palabra grande en MAYÚSCULA, blanco, fade 6 cuadros, sin caja)** reutilizada 7 veces en 3 conjuntos: es un SISTEMA de eventuales, no 7 diseños → `SUBS-CARTELES-OVERLAYS.md` (texto eventual) y la regla «el eventual REEMPLAZA al sub».
4. **Escalera del tiempo hablada (2 SEMANAS → 1 MES → 3 MESES) con la misma plantilla, sin placa** → alternativa más barata a nuestra placa «línea de tiempo».
5. **Card de objeción pegada a su respuesta** («¿Y si a mí no me funciona?» a 0,07 s de «60 días de GARANTÍA») = el eventual refuta con el texto del cliente → `GUION-Y-COPY.md` + cards de comentario.
6. **Persona recortada abajo-izq sobre b-roll full (producto en cuadro)** para el tramo de oferta/CTA, con el frasco full en los últimos 2 s y texto legal; **termina en la frase, sin endcard**.
7. **Empuje lento (+20…+58 %) sólo en b-roll 3D estático** (3 de 19), el resto quieto → ritmo sin zoom de cámara sobre la persona; no choca con `aroll_escala`.
8. **Destello UNO sólo, en hook→cuerpo, y el cuerpo arranca 0,33-0,37 s antes de lo que dice Whisper**: sirve para alinear cortes y para dejar claro que A/B son el mismo render.

Imprevistos: ver respuesta final.
