# ESPEC v11a — ref v11 1,0-4,4 (ventana CapCut que gira detrás de la cabeza + eventual + chips) · REHECHA G6 23-10
Ref: `capas_tramo.py v11 1.0 4.4` + tiras 15 fps (0,5-4,9) + 30 fps en ventana (1,30-1,70), eventual (2,70-3,10), salida (3,0-3,4) + ORB de cámara. Nuestro: clip A tramo 1,60-7,20 s (5,6 s: se extendió para que los 3 chips sean palabras dichas), `_scripts/g6_v11a.py`. Cuadro = t×30 (tiempos de la ref en su reloj).

## § Cuadro a cuadro — REF (v11). tipo · UNIDAD · cuadros · dirección/px (1080) · opacidad/escala/blur/curva · SALIDA
| t (cuadro) | capa | evento |
|---|---|---|
| 0,5-0,9 | cámara | asentado ×1,05→1,00 (antes de t0) |
| 3,15-3,45 (94-104) | **ZOOM-IN** | ×1,128 en ≈10 cuadros, ease-out, la cabeza sube ≈82 px (pelo 398→316): ancla vertical ≈y 1040; se mantiene hasta 4,7. No hay corte ni reencuadre (CORTES: ninguno) |
| 1,00-1,10 | eventual previo «Nunca» | script dorado sube con desenfoque (0,70-0,90) y se va seco en 1,10 (sale en t0; fuera del tramo útil) |
| 1,30→ | SUB | sans bold minúscula, interletra apretada, blanco, sombra difusa, SECO, UNIDAD frase de 1-2 palabras («vuelvas» → «a iniciar» (1,33) → «un proyecto» (1,87) → «nuevo en» (2,57: entra con fundido 3 cuadros, semitransparente) → «sin antes» (3,13) → «conocer» (3,50) → «estas tres» (3,80)); y≈1170 (mentón +170); cada frase entra ≈1-2 cuadros antes de su palabra |
| 1,33-1,60 (40-48) | VENTANA | tipo: VENTANA 3D que SALE DE DETRÁS de la cabeza por la derecha girando (yaw ≈70°→0°, borde derecho casi fijo); sliver visible en 1,33 a la derecha del pelo, 1,40 media, 1,50 casi plana, 1,60 plana · 8 cuadros, ease-out · opacidad 100 %, blur 0 · final x≈105-885 (780 px) y 300-615, después crece ≈13 % hasta x 88-972 en 1,83 · el pelo tapa su borde inferior (detrás de la cabeza) |
| 1,83-2,83 (55-85) | LÍNEA ROJA | UNIDAD línea · se dibuja de izquierda a derecha, lineal, 30 cuadros, 10 px, rojo puro, a media altura de la ventana (y≈388); **sobresale por ambos lados y cruza todo el cuadro** |
| 2,37-3,00 | VENTANA | se DESATURA gradual (color → gris) |
| 2,77-2,93 (83-88) | EVENTUAL «Capcut» | tipo: TEXTO EVENTUAL que SUBE con DESENFOQUE · UNIDAD texto entero · 5-6 cuadros: sube ≈55 px desde el borde inferior, blur σ≈10→0, opacidad ≈70→100 %, escala 1,0 · script caligráfico dorado (#FFC428-like) inclinado ≈−8°, ≈650 px de ancho, y≈1200 (debajo-izq. del sub «nuevo en», que SIGUE) · SALIDA: SECA en 3,13 (cuadro 94), vida 0,36 s |
| 3,00-3,30 (90-99) | VENTANA/LÍNEA | SALIDA: gris + desenfoque σ 0→9 + fundido a 0 en 9 cuadros |
| 3,20-3,37 (96-101) | CHIP 1 (carpeta) | tipo: CHIP que entra con DESENFOQUE · UNIDAD chip · 5 cuadros: blur σ≈6→0, opacidad 0→100 %, escala ≈0,92→1,0, sin desplazamiento · cuadrado blanco redondeado 192×190 px (radio ≈40), sombra suave, icono emoji 3D · x 208-400, y 1240-1432 · 4 cuadros antes de «antes» (3,36) |
| 3,63-3,83 | CHIP 2 (micrófono) | idem, x 440-632 · «conocer» (3,50) |
| 4,03-4,17 | CHIP 3 (bolsa de dinero) | idem, x 672-872 · «tres» (4,10); los 3 quedan hasta el final |

## § Cuadro a cuadro — NUESTRO (`nuestro.mp4`, 168 cuadros)
| cuadro | capa | evento |
|---|---|---|
| 19 (2,23) | VENTANA | sale DE DETRÁS de la cabeza girando (yaw 70°→0°, 8 cuadros, ease-out cúbico, borde derecho fijo), mock «Tele — nueva sesión» 884×330 en x 98-982, y 91-421; el pelo la tapa (visible 87 %, mín 85 %) · 1 cuadro antes de «tele» (2,38 → entra 2,25) |
| 34 | LÍNEA ROJA | 15 cuadros después de la ventana, lineal 30 cuadros, 10 px rojo (235,25,25), a media altura de la ventana (y=cy), **cruza todo el cuadro** (de −20 a 1100 px) |
| 50-69 | VENTANA | desaturación gradual (cuadros 50→69), idéntica en lógica a la ref |
| 56-61 | EVENTUAL «tele prendida» | SUBE 55 px con desenfoque σ 10→0 y opacidad 0,7→1 en 5 cuadros; Instrument Serif Italic dorado #FFC428, inclinado 4°, sombra; debajo-izq. del sub (y=ysub+95); el sub NO lo reemplaza «prendida» (la lleva el eventual) · SALIDA SECA a los 0,5 s |
| 69-78 | VENTANA/LÍNEA | SALIDA gris + blur σ 1→10 + fundido en 9 cuadros |
| 72-82 | ZOOM-IN | ×1,128 con ease-out cúbico en 10 cuadros, ancla (540,1040) → el pelo sube ≈96 px (la ref 82) |
| 63,… | SUB | Inter 700 63 px blanco, sombra, SECO, UNIDAD frase 1-2 palabras, 2 cuadros tras la palabra, y=1010 (mentón máx. 943 + 67) |
| 63 / 80 / 143 | CHIPS 👀 🔌 👂 | cuadrado blanco 190 px radio 40 con sombra + emoji real (Segoe UI Emoji), entran con blur σ 6→0, fundido 0→1 y escala 0,92→1 en 5 cuadros; x 208 / 440 / 672, y 1085-1275 (bajo el sub); 3,66 «estás mirando» / 4,36 «dejarla prendida» / 6,54 «escuchar» (≈2-3 cuadros antes de la palabra) |

## Tabla evento por evento
| # | evento | ref | nuestro | diferencia | ✔/✘ |
|---|---|---|---|---|---|
| 1 | ventana sale de detrás de la cabeza girando, 8 cuadros | 40-48 | 19-27 | = (el mock es propio, no un screen-recording de CapCut) | ✔ |
| 2 | ventana detrás del pelo | sí | 87 % visible | = | ✔ |
| 3 | línea roja cruza TODO el cuadro, lineal 30 cuadros | 55-85 | 34-64 | = (antes se quedaba dentro de la ventana) | ✔ |
| 4 | ventana se desatura | 2,37→3,0 | 50→69 | = | ✔ |
| 5 | salida gris+blur+fundido 9 cuadros | 90-99 | 69-78 | = | ✔ |
| 6 | eventual sube con desenfoque 5 cuadros, sale seco | 83-88 / 94 | 56-61 / +15 | = (antes: pop con back y fundido); la tipografía no es la caligráfica de la ref (no hay script en `fonts/`): Instrument Serif Italic | ✔ (tipografía ✘ declarada) |
| 7 | el sub sigue visible mientras el eventual | sí (sólo cede «Capcut») | sí (cede «prendida») | = | ✔ |
| 8 | zoom-in ×1,128 con ancla baja, 10 cuadros | 94-104 | 72-82 | = (la cabeza sube 96 vs 82 px) | ✔ |
| 9 | 3 chips blancos con icono, blur-fundido 5 cuadros | 96 / 109 / 121 | 63 / 80 / 143 | iconos reales de lo dicho (👀 🔌 👂) en vez de carpeta/micro/dinero; separación 0,6 y 2,1 s (la ref 0,4 s) porque A no enumera 3 cosas seguidas | ✔ (declarado: ritmo) |
| 10 | sub sans minúscula, seco, 1-2 palabras | sí | sí | = | ✔ |
| 11 | entrada del sub «nuevo en» con fundido semitransparente | 2,57 | no (seco) | detalle de 3 cuadros en una sola frase | ✘ declarado (único caso) |
| 12 | eventual previo «Nunca» antes de t0 | 0,70-1,10 | no | fuera del tramo | n/a |

**Declarado:** el nuestro dura 5,6 s (la ref 3,4 s) para que el 3.er chip sea la palabra «escuchar»; la ventana es un mock (no hay screen-recording propio de una app).

## G10 (23-10) · termina cuando termina de hablar
- Duración: 5,60 s -> **6,50 s**; termina con «oído» (voz termina 8,00). Script `_scripts/g10_v11a.py` (copia del anterior, sin tocar el resto).
- sub agrega «en el oído».
