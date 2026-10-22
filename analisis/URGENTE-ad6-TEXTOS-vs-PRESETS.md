# URGENTE ad6 — textos del hook vs presets (15-10)

Material: `Downloads/URGENTE 6.mp4` (el EDITADO, 1080x1920, 28,8 s). OJO: `FOUNDER/URGENTE/urgente 6.mp4` es el CRUDO (sin textos ni formatos). Cuadros VISTOS por Claude (autorizado por Leandro 15-10): 14 cuadros 0,5-9,3 s. Gemma sobre el crudo dio «sin texto» (correcto: es el crudo).
Voz (Whisper small): Dejaste@1,2 · el carrito con Mentra@2,5 · y capaz te frenaste@3,2 · por esto@4,3 · lo tengo muy fuerte@4,7 · tengo el zumbido en un grado muy alto@6,3 · me va a servir igual@8,7 · Te entiendo@10,1 · y la respuesta es sí@11,1.

## Qué hay en pantalla
- UN solo nivel de texto: el SUBTÍTULO. No hay titular, ni card, ni cartel aparte en el hook.
- Bloques de 1-3 palabras, que acompañan lo dicho: «dejaste» · «Mentra» · «te frenaste» · «por esto» · «lo tengo» · «muy fuerte» · «tengo el» · «zumbido» · «muy alto» · «me va» · «igual» · «Te entiendo» · «es sí».
- UN solo tamaño, sin conector chico + clave grande. Sin mayúsculas de énfasis: minúscula; sólo mayúscula de nombre propio («Mentra») o de inicio de frase («Te entiendo»). Sin color (blanco puro, sin amarillo ni dorado).
- Letra sans redonda geométrica, muy gruesa (tipo Poppins/Montserrat Bold-ExtraBold; no condensada). Sombra negra suave difusa, sin caja.
- Posición: centrada en x, a ~74 % de la altura (~1420 px) en TODO el video, igual con Gonza full, con Gonza en PIP abajo-izquierda o con Gonza grande. Con el PIP chico queda a la derecha/encima del pecho del PIP (se pisa un poco con su cuerpo, no con la cabeza). Ancho ~15-45 % según palabras; alto de letra ~3-4 % de la altura (~60-75 px).
- Sin entrada animada visible a este muestreo (corte seco por bloque).

## vs presets_texto.json
Ninguno. Los presets (hook_pregunta_apilada, todos_repiten, keyword_dos_niveles, atributos, palabra_fantasma, etc.) son DESTACADOS de 2 niveles chico+grande (Montserrat + Anton/Bebas); ese hook no tiene destacados. Lo que hay es el SUBTÍTULO: el recurso es ESTÁNDAR (`montserrat2`, RECURSOS-EDICION §1) o `poppins`/`u7`; el más cercano en el catálogo por look es ESTÁNDAR («casi»: no se puede distinguir Poppins de Montserrat a ojo a 540 px).

## Replicarlo
- `"estilo": "montserrat2"` (ESTÁNDAR) o `poppins`; sin karaoke, sin color, sin `mayus`; bloques de 1-3 palabras (`sub_renglones` 1); sombra con `silueta_fuerza` default.
- Altura: `mv` / `mv_zonas` a ~74 % (1420 px) y SIEMPRE el mismo lugar; con PIP abajo-izquierda el sub queda al medio-derecha del PIP, sin tapar su cabeza (gate `sub_vs_cabeza_pip`).
- No hace falta preset ni `texto_pantalla.py`.

## Análisis previo (REFERENCIA-HOOKS §2 fila 6)
Correcto en lo esencial: sin titular ni card, 1-3 palabras en minúscula, blanca con sombra sin caja, centro ~1420 px. Matices: (1) Poppins ExtraBold es una suposición (puede ser Montserrat); (2) la minúscula admite mayúscula de nombre propio/inicio de frase; (3) conviene aclarar que el sub va sobre/junto al PIP en el tramo 3,6-9 s.

## 4 ejes (15-10) — medido cuadro a cuadro, 30 fps, Claude vio 2 contact sheets + 2 recortes cerrados
Método: máscara de blanco puro (≥252) en la banda y 1340-1520 de los 420 cuadros 0-14 s (bbox por cuadro, conteo de píxeles) + contact sheet 2 fps hasta 29 s. Voz: `aislar_voz` (voz) + `transcribir_vo.py` (Whisper medium, Python312).

**Hallazgo central: en URGENTE 6 el tamaño NO varía.** Todo el video (0-29 s) es UN subtítulo de UN tamaño (fs ≈ 76 px; alto de ascendente a línea base 60 px = 3,1 % del alto). Lo que cambia es el ANCHO, y sólo porque cambian las letras (136 px «es sí»/«igual» → 514 px «el carrito con»). No hay «palabra a la vez» estricta: bloques de 1-3 palabras (de los 20 primeros: 1 palabra 30 %, 2 palabras 65 %, 3 palabras 5 %). Nada define el tamaño: ni el largo (no llena un ancho) ni la importancia (no hay énfasis). La idea de «una palabra a la vez, sólo varía el tamaño» NO sale de este video: o es otra referencia o es la regla pedida por Leandro para H35.

1. **Tipo y curva:** ENTRADA = corte seco. El cuadro de entrada ya trae el bbox y el conteo de píxeles definitivos (p.ej. cuadro 18: x 282-796, 15 769 px → 15 980 estable; el +1 % es la compresión), sin escala, sin sube, sin fundido: 0 cuadros de curva. SALIDA = corte seco. Entre un bloque y el siguiente hay 0-1 cuadro (33 ms) sin texto (0 cuadros 8×, 1 cuadro 9×, 2-3 cuadros 3×); con pausa real de voz: 6, 12 y 19 cuadros.
2. **Tempos:** entra en el ataque hablado ±3 cuadros (Whisper ±0,08 s: «el» 0,60 vs 0,60 · «Mentra» 1,37 vs 1,40 · «te frenaste» 2,17 vs 2,24 · «por esto» 2,80 vs 2,72). Dura 6-26 cuadros (0,20-0,87 s; mediana 12 = 0,40 s; ≈ 6-7 letras/s). Se va al entrar el siguiente (corte directo) salvo en las pausas de voz.
3. **Espacio:** centrado en x (cx 540 ±14 por la forma de las letras), ascendente y 1391, línea base y 1451 (centro de la x-height ≈ 1421 = 74 %), IGUAL en todo el video y en cualquier formato (a-roll, pip, b-roll). Ancho 13-48 % (136-514 px; nunca más de 514 = 48 %). Con el pip abajo-izquierda no toca su cabeza.
4. **Tipografía (recorte cerrado «zumbido», «Te entiendo»):** Poppins ExtraBold (geométrica, «d»/«o» redondas, «t» con corte oblicuo; ancho medido/ancho Poppins ExtraBold da fs 75-77 en 4 de 5 muestras, Poppins Bold da lo mismo: peso 700-800), minúscula (mayúscula sólo en «Te»), interletra normal-apretada (≈ −2 %), blanca #FDFDFD (sin color), sin contorno, sombra negra difusa ~20 px de radio, sin desplazamiento visible, sin caja.

### Palabra por palabra (primeros 13 s; t = entrada del texto, cuadros a 30 fps)
| texto | t entra | dur (cuad.) | ancho px | ancho % | ataque hablado | lag | entrada |
|---|---|---|---|---|---|---|---|
| dejaste | 0,23 | 10 | 284 | 26 | 0,00 (Whisper) | n/d | corte |
| el carrito con | 0,60 | 22 | 514 | 48 | 0,60 | 0 | corte |
| Mentra | 1,37 | 12 | 270 | 25 | 1,40 | −1 | corte |
| y capaz | 1,77 | 12 | 296 | 27 | 1,78 | 0 | corte |
| te frenaste | 2,17 | 18 | 424 | 39 | 2,24 | −2 | corte |
| por esto | 2,80 | 12 | 317 | 29 | 2,72 | +2 | corte |
| lo tengo | 3,30 | 13 | 318 | 29 | 3,22 | +2 | corte |
| muy fuerte | 3,77 | 26 | 429 | 40 | 3,74 | +1 | corte |
| tengo el | 4,70 | 11 | 316 | 29 | 4,88 | −5 | corte |
| zumbido | 5,07 | 9 | 345 | 32 | 5,08 | 0 | corte |
| en un | 5,37 | 7 | 217 | 20 | 5,40 | −1 | corte |
| grado | 5,63 | 6 | 226 | 21 | 5,62 | 0 | corte |
| muy alto | 5,83 | 23 | 343 | 32 | 5,86 | −1 | corte |
| me va | 6,80 | 7 | 230 | 21 | 6,54 | +8 (pausa) | corte |
| a servir | 7,03 | 9 | 285 | 26 | 6,96 | +2 | corte |
| igual | 7,37 | 16 | 184 | 17 | 7,22 | +5 | corte |
| Te entiendo | 7,90 | 20 | 467 | 43 | 7,88 | +1 | corte |
| y la | 8,57 | 7 | 136 | 13 | 8,42 | +5 | corte |
| respuesta | 8,80 | 13 | 377 | 35 | 8,88 | −2 | corte |
| es sí | 9,27 | 13 | 171 | 16 | 9,14 | +4 | corte |
(Todas con fs ≈ 76 px, y 1391-1451 de ascendente a base, centro x 540.)

### Qué implica para «1 palabra a la vez, sólo varía el tamaño»
- Si Leandro quiere ESA regla, NO se replica URGENTE 6: es otra cosa (un subtítulo con 1-3 palabras, un tamaño, corte seco). La regla pedida para H35 (palabra grande de ancho fijo + tope 200 px) se probó en `Downloads/MUESTRA-1PALABRA-H35-ad6.mp4`: ahí el tamaño lo define el largo de la palabra (llena 810 px): DORMIR fs 198, SILENCIO fs 176, PITIDO fs 200 (tope).
- En URGENTE 6 hay más palabras seguidas, una tras otra en la frase («queriendo dormir» → «muy fuerte», «tengo el / zumbido / en un / grado / muy alto»), pero son subtítulos, no destacados.
- Lo que SÍ es de URGENTE 6 y falta en la muestra: entrada de corte seco (la muestra usa POP por pedido: queda la opción `"entrada": "corte"` en `textos_renglones.py`).
