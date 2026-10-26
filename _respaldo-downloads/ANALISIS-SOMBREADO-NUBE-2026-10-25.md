# Análisis pixel por pixel: sombreado + nube del subtítulo (refs `subs.mp4` y `H62-HOOK1.mp4`)

Carpeta con todo lo medido (mapas, tiras, diferencias, scripts de salida): `Downloads/EdicionClaude/analisis/sombreado-nube-2026-10-25/`
Fecha 25-10. No se tocó código: sólo se propone (sección e).

## 0. Qué son los dos videos (y por qué sirven)

| | `subs.mp4` | `H62-HOOK1.mp4` |
|---|---|---|
| Formato | 1920x1080, 60 fps, **15 cuadros (0,25 s)** | igual |
| Contenido | hoja blanca con «00:30» arriba y la palabra **«segundos»** blanca que entra abajo | igual, pero la palabra es ~1,85 veces más grande |
| Cuadro 1 | **fondo limpio, sin texto** (blanco 255 exacto, todos los canales) | igual |
| Cuadros 2-15 | texto entrando y después quieto | igual |

- El fondo es **estático y exacto**: |cuadro 15 − cuadro 1| = 0,000 en todo píxel lejos del texto (más de 1 M de píxeles). O sea, el mapa alfa sale **sin ruido de fondo**; el único error es la cuantización de 8 bits (±1/255 = ±0,004) y el ruido de compresión de la zona del texto.
- Cuadro 6 de ambos videos: parpadeo global de ±15 niveles en TODA la imagen (artefacto del codec, no animación). Se ignora.
- Los dos videos son **el mismo estilo a dos tamaños** (todo coincide al medirlo en unidades del alto de la letra, ver c).
- Unidad que uso: **H = alto del renglón de letra (de la ascendente de la «d» a la descendente de la «g»)**: `subs.mp4` H = 54 px; `H62-HOOK1.mp4` H = 99 px. En nuestra Poppins (texto_pantalla) H ≈ 1,01 × fs.

Método del mapa alfa: por cada píxel y cada canal RGB, **alfa = 1 − (valor con texto / valor del fondo sin texto)**. Como la letra es blanca sobre hoja blanca, la letra no se ve; se ve la sombra a su alrededor y la letra es el «hueco» sin sombra.
Archivos: `alfa_quieto_s.npy|png`, `alfa_quieto_h.npy|png` (HxWx3, el PNG es el canal G x 255).

---

## (a) FICHA DEL SOMBREADO QUIETO

| Medida (píxel por píxel, últimos cuadros) | `subs.mp4` (H=54) | `H62-HOOK1.mp4` (H=99) | Margen de error |
|---|---|---|---|
| Color de la sombra | **negro neutro**: los 3 canales dan alfa idéntico (\|aR−aB\| = 0,0000 en 12 503 y 40 909 píxeles) | igual | ver (f): sobre fondo blanco no se separa «negro con alfa 0,84» de «gris con alfa mayor» |
| Valor del píxel más oscuro | RGB 41,41,41 sobre 255 | RGB 37,37,37 sobre 255 | ±1 |
| **Alfa máximo exacto** | **0,8392** (214/255) | **0,8549** (218/255) | ±0,004 |
| ¿Núcleo o uniforme? | **Sin núcleo opaco**: nunca llega a 1. Meseta ~0,80-0,84 sólo en los huecos entre letras (233 px ≥ 0,82 en s; 109 px en h). Pegado al borde de la letra el alfa medio es 0,67-0,74 | igual | |
| Alfa medio a 1 / 2 / 3 / 5 px del borde de la letra | 0,666 / 0,713 / 0,669 / 0,543 | 0,684 / 0,736 / 0,722 / 0,670 | ±0,01 |
| Alfa medio a 8 / 12 / 16 / 20 px | 0,376 / 0,181 / ~0,06 / ~0,01 | 0,577 / 0,431 / 0,32 / 0,193 | |
| **Alcance** (alfa medio del anillo ≥ 1 %) | **19 px = 0,35 H** | **34 px = 0,34 H** | ±1 px |
| Forma | halo gaussiano suave, **sin borde duro, sin contorno (stroke) en la letra**; la letra es blanca pura y opaca (sombra dentro de la letra ≤ 0,016 = ruido) | igual | |
| **Desplazamiento (offset)** | **abajo-derecha: dx +2,47 px, dy +2,45 px = 0,046 H y 0,045 H** | dx +4,56, dy +4,42 = 0,046 H y 0,045 H | ±0,3 px |

### Perfil radial completo por dirección (alfa medio a d px del borde de la letra)

`subs.mp4` (H=54):

| d px | 1 | 2 | 3 | 5 | 8 | 12 | 16 | 20 | 25+ |
|---|---|---|---|---|---|---|---|---|---|
| todas | 0,67 | 0,71 | 0,67 | 0,54 | 0,38 | 0,18 | 0,06 | 0,01 | 0,00 |
| arriba | 0,58 | 0,61 | 0,50 | 0,38 | 0,22 | 0,08 | 0,00 | 0 | 0 |
| abajo | 0,68 | 0,76 | 0,70 | 0,61 | 0,45 | 0,26 | 0,10 | 0,01 | 0 |
| izquierda | 0,72 | 0,72 | 0,67 | 0,53 | 0,27 | 0,08 | 0,00 | 0 | 0 |
| derecha | 0,66 | 0,79 | 0,76 | 0,66 | 0,44 | 0,24 | 0,10 | 0,01 | 0 |
| abajo-der | 0,75 | 0,77 | 0,77 | 0,69 | 0,55 | 0,33 | 0,15 | 0,03 | 0 |
| arriba-izq | 0,63 | 0,62 | 0,60 | 0,48 | 0,26 | 0,09 | 0,00 | 0 | 0 |

`H62-HOOK1.mp4` (H=99):

| d px | 1 | 2 | 3 | 5 | 8 | 12 | 16 | 20 | 25 | 30 | 35 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| todas | 0,68 | 0,74 | 0,72 | 0,67 | 0,58 | 0,43 | 0,32 | 0,22 | 0,11 | 0,04 | 0,01 | 0,00 |
| arriba | 0,58 | 0,64 | 0,61 | 0,50 | 0,41 | 0,29 | 0,19 | 0,11 | 0,03 | 0,00 | 0 | 0 |
| abajo | 0,69 | 0,78 | 0,76 | 0,71 | 0,63 | 0,52 | 0,42 | 0,31 | 0,18 | 0,08 | 0,02 | 0 |
| izquierda | 0,73 | 0,74 | 0,72 | 0,69 | 0,59 | 0,34 | 0,21 | 0,12 | 0,03 | 0,00 | 0 | 0 |
| derecha | 0,69 | 0,80 | 0,79 | 0,76 | 0,68 | 0,52 | 0,39 | 0,28 | 0,17 | 0,08 | 0,02 | 0 |
| abajo-der | 0,79 | 0,79 | 0,79 | 0,76 | 0,70 | 0,60 | 0,50 | 0,37 | 0,23 | 0,11 | 0,04 | 0 |
| arriba-izq | 0,65 | 0,65 | 0,65 | 0,60 | 0,50 | 0,34 | 0,22 | 0,11 | 0,02 | 0,00 | 0 | 0 |

Alcance (alfa medio ≥ 1 %) por dirección en px, `subs.mp4` / `H62`: arriba 15/27, izq 15/26, abajo 19/35, der 19/36, abajo-der 21/37, arriba-izq 14/26. **Abajo-derecha llega ~35-40 % más lejos que arriba-izquierda → es un drop-shadow desplazado, no una nube centrada.**
(El píxel 0 de la tabla completa está en `resultados_quieto.json`, con los 61 anillos por 9 direcciones.)

### Modelo ajustado (para poder reproducirlo)

Modelo: `alfa = A × desenfoque_gauss(σ) de la máscara de la letra DILATADA Y px, desplazada (dx, dy)`, y encima se pinta la letra blanca. El glifo se tomó de los huecos del propio mapa (±1 px de borde).

| Parámetro | `subs.mp4` | `H62-HOOK1.mp4` | En unidades de H (los dos coinciden) |
|---|---|---|---|
| Dilatación Y | 7,75 px | 13,67 px | **0,138-0,143 H** |
| σ del gaussiano | 5,62 px | 10,22 px | **0,103-0,104 H** |
| A (opacidad de la capa) | 0,776 | 0,778 | **0,777** |
| dx / dy | +2,47 / +2,45 px | +4,56 / +4,42 px | **+0,046 H / +0,045 H** |
| **Error RMS** (sin el anillo de 1,5 px del borde de la letra) | **4,3 / 255** (0,017) | **4,9 / 255** (0,019) | |
| Error RMS (todo el papel, con el anillo del borde) | 10,5 / 255 | 9,6 / 255 | el anillo es incertidumbre de ±1 px en la máscara de la letra |
| Error máximo (sin anillo) | 58 / 255 | 35 / 255 | |

Modelo de 2 capas (no hace falta, mejora poco): 4,2 / 3,9 de RMS; capa ancha σ 0,10 H, Y 0,15 H, A 0,71 + capa angosta σ 0,04 H, Y 0,027 H, A 0,34. Sólo sirve para subir el pico de 0,78 a ~0,81.

### Validación (reconstruir y comparar con el cuadro real)

Se reconstruye `fondo limpio × (1 − sombra_modelo)` + letra blanca encima y se compara con el cuadro 15 real. Diferencia por píxel en 0-255 (promedio de RGB), sólo papel:

| | media (todo) | máx (todo) | media (sin anillo borde) | máx (sin anillo) | píxeles con diff > 10 |
|---|---|---|---|---|---|
| `subs.mp4`, 1 capa | **3,59** | 126 | **1,98** | 58 | 8,7 % |
| `H62-HOOK1.mp4`, 1 capa | **3,48** | 183 | **2,56** | 35 | 8,2 % |

Imágenes de diferencia ×10: `diff_x10_s_1capa.png`, `diff_x10_h_1capa.png` (lo que se ve es el anillo del borde de la letra y el pico de los huecos entre letras). Reconstruidos: `reconstruido_s_1capa.png`, `reconstruido_h_1capa.png`.

---

## (b) FICHA DE LA ANIMACIÓN (cuadro a cuadro, 60 fps = 16,67 ms por cuadro)

Mapas alfa de cada cuadro: `alfa_anim_<s|h>_NN.npy|png`. Tiras: `tira_entrada_s.png`, `tira_entrada_h.png` (RGB ampliado), `tira_alfa_entrada_s.png`, `tira_alfa_entrada_h.png` (mapas alfa).

### `subs.mp4`

| Cuadro | t | Alfa máx sombra | Suma de alfa (vs final) | Letra (hueco) ancho x alto | bbox de la letra | Escala letra (ancho / alto) | bbox sombra (>2 %) | Escala sombra (ancho / alto) | Sombra dentro de la letra |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | sin texto | — | — | — | — | — | — | — |
| **2** | 16,7 ms | **0,839** | 5279 (**89 %**) | 256x48 | 832,823–1087,870 | **0,941 / 0,923** | 817,809–1106,889 | 0,948 / 0,953 | ≤ 0,020 |
| **3** | 33,3 ms | 0,839 | 5936 (100,2 %) | 272x51 | 824,822–1095,872 | **1,000 / 0,981** | 809,807–1115,891 | 1,003 / 1,000 | ≤ 0,016 |
| 4-5 | 50-67 ms | 0,839 | 5921 (100 %) | 272x52 | 824,821–1095,872 | 1,000 / 1,000 | 809,807–1114,891 | 1,000 / 1,000 | ≤ 0,016 |
| 6 | 83 ms | 0,843 | +2,7 % | = | = | = | +1 px | | (parpadeo de codec) |
| 7-15 | ≥100 ms | 0,839 | 5921 | 272x52 | 824,821–1095,872 | 1 | 809,807–1114,891 | 1 | ≤ 0,016 |

### `H62-HOOK1.mp4`

| Cuadro | t | Alfa máx sombra | Suma de alfa (vs final) | Letra ancho x alto | Escala letra (ancho / alto) | bbox sombra | Escala sombra |
|---|---|---|---|---|---|---|---|
| 1 | 0 | sin texto | — | — | — | — | — |
| **2** | 16,7 ms | **0,847** | 17 642 (**89 %**) | 473x90 | **0,940 / 0,928** | 698,781–1229,929 | 0,943 / 0,943 |
| **3** | 33,3 ms | 0,851 | 19 866 (100,3 %) | 504x95 | **1,002 / 0,979** | 682,777–1246,934 | 1,002 / 1,000 |
| 4-15 | ≥ 50 ms | 0,855 | 19 805 | 503x97 | 1 | 682,777–1245,934 | 1 |

### Resumen de la animación (los dos videos son idénticos)

1. **La nube y la letra entran JUNTAS, en el mismo cuadro.** No hay sombra sin letra ni letra sin sombra en ningún cuadro (en el cuadro 2 ya están las dos). Hay que mover el PNG entero (letra + nube), como ya hace nuestro `_anim_nube`.
2. **Opacidad: ninguna rampa.** Alfa máximo de la sombra en el cuadro 2 = 0,839 / 0,847, ya el del final (0,839 / 0,855). La letra ya es opaca (sombra dentro de la letra ≤ 0,02 desde el 1.er cuadro). No hay fundido.
3. **Movimiento: no hay traslado, es un «pop» de escala.** El centro de la letra casi no se mueve: (959,1 ; 846,6) → (959,3 ; 847,2) → (959,0 ; 847,1) en s; (957,8 ; 850,8) → (958,3 ; 851,6) → (958,0 ; 851,5) en h. Es decir, **escala desde el centro, ±0,6 px**.
4. **Escala:** cuadro 2 ≈ **94 %** (ancho 0,941 / 0,940; el alto da 0,92-0,93 pero tiene ±1 px de error sobre sólo 48-90 px). Cuadro 3 = 100 % (±2 %). Sin rebote (overshoot): a partir del cuadro 3 no cambia nada, ni siquiera 1 px.
5. **La sombra escala junto con la letra** (escala de la sombra 0,943-0,953 vs letra 0,94) y mantiene su forma: el ajuste del modelo en el cuadro 2 da σ = 0,106 H, Y = 0,154 H, offset 0,047/0,049 H, o sea los mismos valores que en el final (0,104 H, 0,143 H, 0,046 H). **No se achica el desenfoque por separado: es el PNG entero escalado.**
6. **Duración: 1 cuadro intermedio.** Aparece (cuadro 2) a 94 % y en el cuadro siguiente (33 ms desde el cuadro sin texto) ya está al 100 %. En ms: entrada ≈ **17-33 ms** (curva: 2 pasos, 94 % → 100 %, sin curva visible). Puede ser un pop de 1 cuadro a 60 fps o de 1 cuadro a 30 fps duplicado: no se distingue (los cuadros 4-5 y 7-8 repiten datos).
7. **Por palabra o por renglón:** hay una sola palabra en el clip → no se puede medir desfase entre palabras (ver f).
8. **Blur de movimiento:** ninguno (alfa máx idéntico y bordes iguales).
9. **Salida:** NO HAY (Leandro 25-10: «no hay salida animación de subtítulo») → la salida es SECA, en corte (letra y nube desaparecen juntas en el mismo cuadro).

---

## (c) DIFERENCIAS ENTRE LAS DOS REFS

| | `subs.mp4` | `H62-HOOK1.mp4` | Diferencia |
|---|---|---|---|
| Alto de letra H | 54 px | 99 px | 1,83 x |
| Alfa máx | 0,839 | 0,855 | +0,016 (4/255): efecto del tamaño de las letras sobre las superposiciones (la sombra de letras más grandes se superpone más en los huecos); no es otro estilo |
| Dilatación / σ / A / offset en unidades de H | 0,143 / 0,104 / 0,776 / 0,046-0,045 | 0,138 / 0,103 / 0,778 / 0,046-0,045 | **iguales (±0,005 H)** |
| Alcance (≥1 %) | 0,35 H | 0,34 H | igual |
| Animación | pop 94 % → 100 % en 1 cuadro | igual | **igual** |

**Conclusión: es UN solo preset, y la sombra escala con el tamaño de la letra.** Todo se define en fracciones de H. (Posición en pantalla: ambos centrados en x ≈ 959 y y ≈ 847-851 del cuadro 1080p.)

---

## (d) TABLA «REF vs NUESTRA NUBE ACTUAL» (parámetro por parámetro)

Nuestra nube = `texto_pantalla.py` con `NUBE = True` (`--estilo sombra --sombra nube`), renderizada con `render("segundos","sombra",fs=…)` con fs = 53 (H = 53) y fs = 97 (H = 98) sobre blanco 255 y gris 128 (dan el mismo alfa: diferencia media 0,003-0,004 = cuantización). Archivos: `alfa_nuestra_fs53_fondo255|128.npy|png`, `alfa_nuestra_fs97_fondo255|128.npy|png`. Fuente nuestra: Poppins Bold; la ref parece una Montserrat/Poppins pesada (no pude fijarla, ver f), pero la sombra se compara en unidades de H.

| Parámetro | **REF** (H62 / subs) | **NUESTRA nube hoy** | Qué hay que cambiar |
|---|---|---|---|
| Color | negro neutro | negro (RGB medio de los píxeles de nube = 0-6) | igual |
| **Alfa máximo** | **0,839-0,855** | **0,996** (px ≥ 0,98: 8276 en fs97; ≥ 0,9: 11 257) | **bajar el tope a ~0,78-0,85** (mucho más transparente) |
| Forma | 1 halo gaussiano de la letra dilatada | 4 capas gaussianas de la letra SIN dilatar, radios 0,025/0,06/0,14/0,30 fs, ganancias 2,6/2,6/2,2/1,8, opacidad 0,92, se acumulan con `1-(1-a)(1-b)` | 1 sola capa dilatada |
| Dilatación de la máscara | **0,14 H** | 0 | agregar |
| Radio gaussiano σ | **0,104 H** (único) | 0,025 / 0,06 / 0,14 / 0,30 fs (el de 0,30 fs = 29 px a fs 97 → cola larga) | usar σ = 0,105 fs |
| Offset | **+0,046 H en x y +0,045 H en y** (abajo-derecha) | x = 0; y = 0,02-0,05 fs hacia abajo (varía por capa) | offset x e y iguales |
| Alfa medio pegado al borde (1-2 px) | 0,67-0,74 | 0,94-0,98 | |
| Alfa medio a d = 10 px (H≈98) | 0,50 | 0,665 | |
| Alfa medio a d = 21 px (H≈98) | 0,19 | 0,31 | |
| Alfa medio a d = 30 px (H≈98) | 0,04 | 0,167 | |
| Alfa medio a d = 39 px (H≈98) | 0,000 | 0,088 | |
| **Alcance (≥ 1 %), H≈98** | **34 px = 0,34 H** | **> 60 px (≥ 0,61 H)**, aún 0,014 a 60 px | casi 2 x más corto |
| Alcance (≥ 1 %), H≈53 | 19 px = 0,35 H | 34 px = 0,64 H | |
| Margen del lienzo (`NUBE_MARGEN`) | — | 0,8 fs | alcanza 0,62 fs |
| Animación | pop 94 % → 100 %, 1 cuadro, escala desde el centro, sin movimiento ni opacidad | `_anim_nube`: traslado 160 px ease-out cúbico, con `--entrada-opacidad` el alfa sube 0 → 1 | agregar entrada «pop» |

Perfil completo, alfa medio vs distancia al borde, para H ≈ 98 (REF H62 vs NUESTRA vs RECETA propuesta aplicada a NUESTRO glifo Poppins):

| d px | 1 | 2 | 4 | 6 | 8 | 10 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 | 39 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| REF | 0,684 | 0,736 | 0,699 | 0,641 | 0,577 | 0,501 | 0,431 | 0,345 | 0,263 | 0,193 | 0,128 | 0,077 | 0,043 | 0,021 | 0,005 | 0,000 |
| NUESTRA | 0,977 | 0,965 | 0,921 | 0,848 | 0,754 | 0,665 | 0,554 | 0,455 | 0,374 | 0,310 | 0,253 | 0,206 | 0,167 | 0,135 | 0,108 | 0,088 |
| RECETA | 0,731 | 0,725 | 0,700 | 0,657 | 0,598 | 0,537 | 0,446 | 0,354 | 0,268 | 0,195 | 0,133 | 0,086 | 0,052 | 0,030 | 0,016 | 0,008 |

Para H ≈ 53 (REF `subs.mp4`): d = 1 / 3 / 6 / 9 / 12 / 15 / 18 / 21 → REF 0,666 / 0,669 / 0,489 / 0,317 / 0,181 / 0,080 / 0,024 / 0,002; NUESTRA 0,960 / 0,885 / 0,630 / 0,424 / 0,297 / 0,205 / 0,136 / 0,093; RECETA 0,713 / 0,674 / 0,495 / 0,306 / 0,169 / 0,077 / 0,027 / 0,008.
**La receta cae a ≤ 0,05 (≤ 12/255) de la ref en todas las distancias** (la mayor diferencia: +0,047 pegado al borde y +0,036 a 10 px en H 98). Aclaración: este chequeo es de PERFIL medio (nuestro glifo Poppins no es el de la ref), no de píxel a píxel.

Tira comparada (REF / NUESTRA hoy / RECETA, oscuro = sombra): `tira_quieto_comparada_s.png`, `tira_quieto_comparada_h.png`. Mapa alfa de la receta: `alfa_receta_fs53|fs97.npy|png`.

---

## (e) RECETA para reproducirlo (sólo propuesta, no se editó nada)

### 1. `texto_pantalla.py` (cartel / texto eventual con `--estilo sombra`)

Nueva variante de nube de **una sola capa** (por ejemplo `--sombra nube-ref`, sin tocar la C ni la D actuales), reemplazando el cuerpo de `_nube(im, fs)` para esa variante:

| Paso | Valor | En el código |
|---|---|---|
| 1. Máscara = alfa del cartel (la letra blanca) | — | `Mk = big.split()[3]` (ya existe) |
| 2. **Dilatar** la máscara | **radio = 0,145 × fs** (px: 14 a fs 97) | disco con distancia euclídea (scipy `distance_transform_edt` o `cv2.dilate` con elipse); NO usar `MaxFilter` cuadrado (hace esquinas) |
| 3. **Desplazar** | **x = +0,047 × fs ; y = +0,046 × fs** (hoy sólo y) | `Mk.transform(..., (1,0,-dx*fs, 0,1,-dy*fs))` con el signo ya usado |
| 4. **Desenfoque gaussiano** | **σ = 0,105 × fs** (en PIL `GaussianBlur(radius)` el radio es σ) | una sola vez, no 4 capas |
| 5. **Opacidad** | **× 0,78** (A = 0,777); el alfa máximo resultante afuera de la letra ≈ 0,78 (la ref llega a 0,84-0,855; ver nota) | reemplaza `NUBE_OPACIDAD` y las ganancias 2,6/2,6/2,2/1,8 |
| 6. Color | negro puro (0,0,0) | igual que hoy |
| 7. Letra blanca encima, opaca, SIN contorno | — | igual que hoy |
| 8. Lienzo | margen ≥ dilatación + 4 σ + offset = 0,145 + 0,42 + 0,047 = **0,62 fs** (hoy 0,8 fs, sobra) | `NUBE_MARGEN = round(fs*0.65)` |

Con eso el perfil queda a ≤ 0,05 de alfa de la ref a toda distancia (tabla d). `nube-suave` (× 0,72 de la C) deja de tener sentido contra esta ref; si se quiere una versión más suave, multiplicar A (0,777) por 0,72.
Nota del pico: la ref llega a 0,84-0,855 en los huecos entre letras y la receta de 1 capa a 0,78. Si se quiere clavar el pico, usar la variante de 2 capas (capa ancha σ 0,10 H, dilat. 0,15 H, A 0,71 + capa angosta σ 0,04 H, dilat. 0,027 H, A 0,34, `1-(1-a)(1-b)`); mejora sólo el RMS de 4,5 a ~4,0 de 255.

### 2. Entrada («pop» de 1 cuadro)

En `_anim_nube` (hoy sólo traslado de 160 px, ease-out cúbico) agregar una entrada `pop`:
- cuadro 1 de la entrada: el PNG ENTERO (letra + nube juntas, no separar) a **escala 0,94**, centrado en el centro del PNG de la letra (la ref no se mueve: ±0,6 px);
- cuadro 2 en adelante: **escala 1,00**, sin overshoot, **sin fundido** (alfa 1 desde el primer cuadro);
- duración ≈ 1 cuadro a 60 fps = 17 ms (ref: cuadro 2 a 94 %, cuadro 3 a 100 %); nuestro `ANIM_FPS = 30` da 33 ms por cuadro: es lo que hay entre los cuadros 2 y 3 de la ref, así que 1 cuadro a 94 % y siguiente al 100 % queda dentro del margen de ±17 ms;
- la nube va escalada con la letra (la ref mide 0,943-0,953 en la sombra vs 0,94 en la letra).

### 3. Subtítulos (ASS / motor de subs)

El motor apila capas ASS `(bord, blur, alpha)` (`SHADOW_LAYERS`, estilos «silueta» v6 = `[(8,20,"08"),(14,40,"08"),(16,60,"45")]` y «C nube» = `[(4,26,"00"),(4,55,"00"),(4,95,"10")]`, texto sin contorno). Para reproducir la ref:
- **Una sola capa**: `bord` = 0,14 × H (≈ 0,145 × tamaño de letra), `blur` ≈ 0,10 × H (calibrar contra σ: el `\blur` de libass no es exactamente σ; verificar con un render y el mismo script de perfil), **alfa ASS 0x39 (57/255 transparente = 0,777 opaco)**, color negro, y la capa corrida **+0,046 H en x y +0,045 H en y** (hoy las capas están alineadas, sin offset: hay que correr la capa con `\pos` o `\xshad/\yshad` en la capa de sombra). OJO documentado en el propio `subs.py`: con `bord` grande libass desplaza la sombra; verificar con un render.
- Entrada de la palabra: `\fscx94\fscy94` → `\t(0,20,\fscx100\fscy100)` (la resolución de ASS es 10 ms; ≈ 1 cuadro), con la sombra en la misma etiqueta para que escale junta.
- Verificación obligatoria después de implementar: renderizar «segundos» sobre blanco con los mismos H (54 y 99), sacar el mapa alfa con el mismo método y comparar con `alfa_quieto_s|h.npy` (criterio: perfil radial a ≤ 0,05 y alcance 0,34 H).

---

## (f) LO QUE NO SE PUDO MEDIR (y con qué margen)

| Qué | Por qué | Margen / estado |
|---|---|---|
| Color exacto de la sombra (negro puro vs gris oscuro con alfa mayor) | el fondo es blanco puro en los dos videos; sobre un único fondo se mide `alfa × (255 − color)` = 214/255 (s) y 218/255 (h); no se separan los dos factores. Los 3 canales son idénticos → neutro seguro; negro puro es lo más probable (el alfa del modelo A = 0,777 da un pico razonable) | si fuera gris 30 el alfa real sería ~0,95 con la misma apariencia sobre blanco; **sobre fondos oscuros esa diferencia importaría** y no está medida. Hace falta una ref sobre fondo oscuro/gris |
| Fuente exacta | la letra es blanca sobre blanco; sólo se ve su hueco. Ajusté Montserrat/Poppins (SemiBold-ExtraBold) y el mejor IoU fue 0,81 | el glifo del modelo sale de los huecos (±1 px). La forma de la sombra no depende de la fuente en unidades de H |
| Anillo del borde de la letra (±1,5 px) | la letra antialias mezcla blanco y sombra | por eso el error RMS se da sin y con anillo (4,3-4,9 vs 9,6-10,5 de 255) |
| Pico de alfa en los huecos (0,84-0,855 vs 0,78 del modelo de 1 capa) | un solo gaussiano no sube tanto | diferencia ≤ 0,08 (20/255) en 233 / 109 píxeles |
| Salida (fade out / pop out) | ✅ resuelto por Leandro 25-10: no hay salida animada → SECA (corte) | — |
| Desfase entre palabras | hay una sola palabra | no medible: se necesita un clip con 2+ palabras o con 2 renglones |
| Curva de la entrada | sólo hay 1 cuadro intermedio (cuadro 2); con 1 punto no distingo lineal / ease-out | entrada total ≤ 33 ms (±17 ms). Nunca hay overshoot (cuadros 3-15 idénticos) |
| ¿Es 60 fps nativo o 30 fps duplicado? | cuadros 4=5 y 7=8 casi idénticos; el cuadro 6 tiene un parpadeo global de ±15 niveles | no cambia la receta |
| Cuándo empieza la palabra respecto del audio | los clips son recortes sin audio | no medible |
| Qué hace el texto «00:30» de arriba | es parte del fondo (idéntico en todos los cuadros) | se ignora |
| Cómo se ve sobre un fondo de video real (rostro, ropa) | sólo hay hoja blanca | el alfa es independiente del fondo si es una capa simple de alfa; no verificado |

## Archivos principales

- Fichas numéricas: `analisis/sombreado-nube-2026-10-25/resultados_quieto.json` (perfiles completos), `modelos_quieto.json` (parámetros), `resultados_anim.json`, `resultados_nuestra.json`.
- Mapas alfa: `alfa_quieto_s|h.npy|png`, `alfa_anim_<s|h>_NN.npy|png`, `alfa_nuestra_*`, `alfa_receta_*`, `modelo_1capa_s|h.npy`.
- Tiras: `tira_entrada_s|h.png`, `tira_alfa_entrada_s|h.png`, `quieto_s|h.png`, `tira_quieto_comparada_s|h.png`.
- Validación: `diff_x10_s_1capa.png`, `diff_x10_h_1capa.png`, `reconstruido_s_1capa.png`, `reconstruido_h_1capa.png`.
- Cuadros crudos: `frames/s_01..15.png`, `frames/h_01..15.png`.
