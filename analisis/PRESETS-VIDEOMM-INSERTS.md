# Presets de INSERTS de videomm.mp4 (28-09)

Pedido de Leandro: «armá presets … cada conjunto de cada plano» de `Downloads/videomm.mp4`, para
usarlos en momentos parecidos del guión de otros videos. Este doc cubre los **inserts** (cards,
capturas, pantallas) y el **texto detrás del sujeto**; los presets de TEXTO/subtítulo están en
`analisis/PRESETS-VIDEOMM.md` (otro agente).

- Código: `scripts/presets/presets_inserts.py` (biblioteca + CLI) · parámetros MEDIDOS con su plano:
  `scripts/presets/presets_inserts.json` · muestra + medición: `scripts/presets/muestra_inserts.py`.
- Medición de la referencia: `analisis/REF-videomm-PLANO-A-PLANO.md` (fichas P6, P8–P10, P15, P22–P25).
- Muestras sobre una copia de R65/ad6: `Downloads/MUESTRA PRESETS/<preset>.mp4` (el tramo ± 1,5 s) +
  `_medicion.json` (los números de abajo).

## Cómo se pide (todas)

En `<edit>/job.json` de la pieza:

```json
"presets_inserts": [
  {"preset": "cascada_comentarios", "desde": "los comentarios", "hasta": "entró",
   "comentarios": [{"nombre": "Marta G.", "texto": "..."}]},
  {"preset": "captura_temario", "desde": "te enseña", "hasta": "contenido", "assets": ["_assets/lista.png"]},
  {"preset": "pantallas_typewriter", "desde": "herramientas", "hasta": "gratis", "texto": "son gratis",
   "assets": ["_assets/h1.png", "_assets/h2.png"], "typewriter_desde": "son"},
  {"preset": "texto_detras_sujeto", "desde": "un curso", "texto": "UN CURSO DE IA",
   "texto_chico": "Por fin", "chico_desde": "fin", "color": "dorado"}
]
```

- `desde`/`hasta` = palabra o frase del `timeline.json` (sin tildes ni puntuación, da igual), o segundos.
  El tramo va del **inicio** de «desde» al **inicio de la palabra que sigue** a «hasta» (fin de la idea);
  `ocurrencia` si la frase se repite. Los assets van relativos a `edit/`.
- Dos fases, según dónde caen en el pipeline (⚠ **no integrado en `editar.py`: lo decide Leandro**):

```
# 1) sobre av_nosubs.mp4: texto_detras_sujeto + el ZOOM de cascada_comentarios
python scripts/presets/presets_inserts.py <adN/edit> --fase antes_subs
# 2) re-quema subs (+ cartel) ENCIMA → el sub no se agranda con el zoom ni queda debajo del texto
python editar.py <TANDA> <pieza> --desde subs
# 3) sobre final_txt.mp4 (o final.mp4): las CARDS de cascada_comentarios (sin zoom), captura, typewriter
python scripts/presets/presets_inserts.py <adN/edit> --fase despues_subs
# … y después fx_pass (la luz) como siempre
```

  `cascada_comentarios` se pide UNA vez en el `job.json` y corre en las dos fases: `--fase antes_subs` la
  convierte en el preset interno `cascada_comentarios_zoom` (sólo zoom) y `--fase despues_subs` pega las
  cards (sin zoom). Correr la 3 sin la 1 deja las cards sin zoom (no se aplica dos veces ni al revés).

  Escribe en el MISMO archivo; el original queda en `edit/_presets/<archivo>.sin_presets.mp4` y
  `_presets/estado.json` recuerda que ya se aplicó: re-correr parte del original (no aplica dos veces).
  ⚠ Si `editar.py` re-quema subs, `final_txt.mp4` sale nuevo y hay que volver a correr `--fase despues_subs`.
- Un preset suelto, a mano: `presets_inserts.py --entrada X.mp4 --salida Y.mp4 --timeline edit/timeline.json --spec '{…}'`.
- Técnica: se decodifica SÓLO el tramo (cuadros exactos), se compone en PIL/numpy, se codifica con
  `venc(12)` y se pega sobre el video en su cuadro con `overlay` (una sola re-codificación `venc(18)` del
  entregable, audio copiado). Matriz bt709 ida y vuelta: fuera del efecto el cuadro difiere en 1,35/255
  de media (medido, invisible).

## 1 · `cascada_comentarios`

- **Plano:** P6 · 4,922–7,466 · «Cuando te fijás **los comentarios** de la gente que ya entró».
- **Momento del guión donde aplica:** prueba social colectiva — «los comentarios», «lo que dicen los que
  ya lo usan», «muchos cuentan que…», «más de 5.000 personas». La avalancha visualiza «todos dicen lo mismo».
- **Qué hace:** 8 cards de comentario de ARRIBA hacia ABAJO alternando lados; cada una entra con pop
  desde su centro 20 → 106 → 100 % (back-out); a la vez el a-roll hace zoom-in lineal +4,3 %/s (ancla
  cara/pecho). Salen todas juntas de golpe al final del tramo.
- ⛔ **EXCEPCIÓN DECLARADA (Leandro 28-09):** va **como la referencia, tapando la cara** y el subtítulo
  (hasta ~66 % del cuadro). Rompe a propósito la regla de la casa «la card nunca tapa cara ni caption»
  **sólo en este preset**; `qa_caption_face` / `capa_vs_persona` van a marcarlo en ese tramo: es esperado.
- **Parámetros** (`presets_inserts.json`): `entradas_ref_s` (ritmo de la ref, NO se estira si el tramo es
  más largo — queda llena hasta el final —; se comprime si es más corto) · `slots_ref` (caja final de
  cada card en la ref, escalada) · `pop_escala` [0,20 · 1,06 · 1,00] · `pop_subida_s` 0,17 ·
  `pop_asiento_s` 0,15 · `zoom_pct_por_s` 4,3 · `zoom_ancla_ref` (328,576). Por pieza: `assets` (PNG de card)
  o `comentarios` [{nombre, texto, likes}] → las genera `tarjeta_comentario()` (card blanca redondeada,
  avatar con inicial, nombre, texto gris, corazón; Montserrat). `zoom_pct_por_s: 0` apaga el zoom.
- **Verificación** (render de la muestra, caja por cuadro de cada card aislada):

| parámetro | referencia | nuestro render |
|---|---|---|
| escala al 1er cuadro | ~20 % | 19,8–20,1 % |
| pico | ~106 % | 105,5–106,2 % |
| tiempo al pico | 170–210 ms | 167 ms (5 cuadros a 30 fps) |
| pico → 100 % | 125–170 ms | 133 ms |
| el centro se mueve | no (231→249 en 1 card) | ≤ 2 px |
| intervalos entre cards | 0,33–0,50 s (2 casi juntas a 40–80 ms) | 0,33 · 0,07 · 0,27 · 0,50 · 0,03 · 0,33 · 0,37 s |
| orden | arriba → abajo | arriba → abajo ✔ |
| ocupación final | 66 % | 64,6 % |
| luminancia media final | 205 | 172 ≈ (el fondo de R65-ad6 es más oscuro y las cards de muestra tienen menos texto) |
| zoom al final del tramo | ~111 % (proyectado) | 110,7 % |

- **Costo:** 1,24 s por s de video (+ el empalme, ~10 s por los 92 s de la pieza, una vez para todos los presets de la fase).
- ⛔ **28-09 — Leandro: «el zoom no agranda el subtítulo».** El zoom se separó de las cards: corre en la
  fase **antes_subs** sobre `av_nosubs.mp4` (preset interno `cascada_comentarios_zoom`) y los subs se queman
  después, a su tamaño; las cards siguen en **despues_subs** y ya no aplican zoom. Orden: ver «Cómo se pide».
- ⛔ **28-09 — el regreso a 100 % va EN el corte.** En la ref el zoom volvía a 100 % en un corte de plano. Si
  hay una costura (`timeline.json`: `salto_plano` del take o su fin) a ≤ `zoom_regreso_max_s` 0,5 s del fin
  del tramo, el zoom termina EN ese corte (se estira o se acorta hasta él; las cards siguen con su tramo);
  si no hay, vuelve a 100 % de golpe en el fin del tramo y el script lo avisa → **conviene elegir un tramo
  que termine en corte** (una frase que cierra el take, como «Más de 5.000 personas»). Los recortes
  internos de un take (jump cuts) no cuentan como corte.
- **Muestra 28-09** sobre «Más de 5.000 personas» (81,667–83,067 s de R65/ad6; antes era «Muchos cuentan … pitido»,
  sin corte a menos de 5,5 s): el fin de la idea cae en la costura 83,067 → regreso **en el corte, +0 ms**.

| verificación (28-09) | antes (zoom sobre el cuadro subtitulado) | ahora (zoom antes de subs) |
|---|---|---|
| caja de la letra del sub, mismo sub en pantalla (4 subs) | ancho varía hasta 16 px, borde sup. 13 px, alto 3 px (+2,6 % en 1,4 s; ~+11 % en un tramo de 2,5 s) | **ancho, alto, x0, y0: ≤ 1 px** (crecimiento 0,0 %) |
| escala del fondo (mejor ajuste, grilla 0,1 %) | igual | 1,000 → 1,026 → 1,058 (esperada 1,000 → 1,030 → 1,059) |
| último cuadro con zoom → siguiente (dif. media contra av_nosubs) | vuelve a 100 % a mitad de plano | 16,5 → 0,74 (= sin zoom) en el cuadro del corte |
| pop de las cards | 20 → 106 → 100 %, 167 / 133 ms | 19,7–20,1 % → 103,7–106,2 %¹ → 100 %, 167 / 100–133 ms |
| ocupación final | 64,6 % | 65,2 % |

  ¹ la card 8 entra a 1,10 s de un tramo de 1,40 s: el tramo corta durante su asentamiento (pico medido 103,7 %).
  La caja del sub se mide sobre la LETRA (blanco + amarillo del karaoke): el glow negro difuminado cambia
  con el fondo que escala y daba ±13 px de ruido aunque la letra no se moviera.

## 2 · `captura_temario`

- **Plano:** P15 · 14,806–15,766 · «y **te enseña a crear contenido**».
- **Momento del guión donde aplica:** cuando la voz enumera lo que el producto TRAE o CUBRE (temario,
  composición, lista de beneficios, señales): la lista real pasando rápido = cantidad + específico.
- **Qué hace:** una imagen alta (captura, lista) a PANTALLA COMPLETA, entra y sale con corte seco, con
  scroll vertical hacia abajo a 0,695 altos de cuadro por segundo (890 px/s en 1280 → 1335 px/s en 1920).
  Por vocabulario de la casa es un **b-roll** (llena el cuadro): tapa el subtítulo, como en la ref.
- **Parámetros:** `scroll_altos_por_s` 0,695 · `max_dur_s` 3 (avisa: regla de b-roll ≤ 3 s). Por pieza:
  `assets` [la imagen] · `y_inicio` · `scroll_altos_por_s`. ⚠ La imagen tiene que medir
  **alto_cuadro + 1335 × duración** px (a 1080 de ancho); si no alcanza, avisa y baja la velocidad.
- **Verificación** (desplazamiento entre cuadros por correlación de perfiles):

| parámetro | referencia | nuestro render |
|---|---|---|
| scroll | 890 px/s en 1280 = 0,695 altos/s | 1335 px/s en 1920 = 0,695 altos/s (44-45 px por cuadro) |
| duración | 0,96 s | 0,97 s («Ginkgo, melisa») |

- **Costo:** 0,43 s por s de video. Muestra: lista de composición con los activos que ad6 NOMBRA (sin datos inventados).

## 3 · `pantallas_typewriter`

- **Plano:** P22–P25 · 20,896–23,482 · «porque la mayoría de las **herramientas** son **gratis**».
- **Momento del guión donde aplica:** una afirmación que el espectador podría BUSCAR él mismo (gratis,
  envío gratis, un nombre, «tinnitus pulsátil»…) — el gesto cotidiano la valida. Las pantallas previas,
  cuando la voz nombra varias cosas (una pantalla por mención).
- **Qué hace:** (opcional) pantallas estáticas a pantalla completa, una por mención, repartidas hasta
  `typewriter_desde`; después un buscador blanco: entra en BLANCO 84 ms, aparece el prefijo (lo que no
  entra a 6 car/s antes del corte) y el resto se tipea a 6 car/s con cursor azul (parpadea al terminar),
  sugerencias debajo.
- **Parámetros:** `blanco_inicial_s` 0,084 · `car_por_s` 6 · `texto_caja_ref` (texto y355-408, desde x68,
  alto de tinta 53 px en 1280) · `cursor_periodo_s` 0,5 (⚠ **no medido**) · `sugerencias` 4. Por pieza:
  `texto`, `assets` (pantallas), `typewriter_desde`, `sugerencias` [lista].
- **Verificación** (borde derecho del texto por cuadro):

| parámetro | referencia | nuestro render |
|---|---|---|
| blanco al entrar | 2 cuadros a 23,976 = 84 ms | 3 cuadros a 30 = 100 ms |
| ritmo | 1 car cada ~167 ms ≈ 6 car/s | 6,00 car/s (cambios a 0,167 · 0,333 · 0,5 · 0,667 · 0,833 s) |
| prefijo al entrar | «son gr» (6 de 10) | «envío » (6 de 12) |

- **Costo:** 0,43–0,49 s por s de video. Sin pantallas previas en la muestra (el código las soporta; no se probaron con assets reales).

## 4 · `texto_detras_sujeto`

> ⛔ **29-09 (Leandro, reel 18-19):** *«remover 'un curso de ia' ya que no tiene nada que ver ni tiene animación, pero
> el 'MENTRA' (como plantilla modificable en texto) me gusta como GDR 2 como posibilidad para nombrar palabras fuertes
> importantes de la oración»* → **UNA palabra** (el motor rechaza más de una salvo `"frase_declarada": true`); la
> muestra de la frase se retiró. **cascada · captura · typewriter: «así están perfectos», NUNCA en el espacio** (lo
> rompe). Catálogo completo (GDR, espacio, familias): `PRESETS-VIDEOMM.md` § CATÁLOGO 29-09.

- **Plano:** P8–P10 · 8,550–11,220 · «Por fin, **un curso de inteligencia artificial**».
- **Momento del guión donde aplica:** cuando la voz NOMBRA lo que se vende o el concepto central (la
  marca, «gotero sublingual», el mecanismo en dos palabras) después de un alivio («por fin», «hasta que
  encontré»). Efecto afiche/portada.
- **Qué hace:** palabra grande (Anton, dorado #E09C24 o blanco) que entra +0,11 s después de su palabra,
  con fade de 2 cuadros (79 % → 100 %) y subida de 4 px (ref) en 125 ms, compuesta ENTRE el fondo y la
  persona: máscara rembg (`u2net_human_seg`) cuadro a cuadro → la cabeza tapa letras y el hueco sigue a la
  persona. Opcional `texto_chico` blanco arriba (Montserrat Bold) con su palabra. Sale con el fin del tramo.
- **Fase: ANTES de subs, sobre `av_nosubs.mp4`** — porque la persona se recorta del cuadro: si el cuadro
  ya trajera el subtítulo, el sub quedaría debajo del texto o partido con la persona. Así el sub va
  arriba de todo (como en la ref) y el cartel del hook tampoco se toca. Costo: obliga a re-quemar subs
  (`editar.py --desde subs`, ~40 s).
- **Parámetros:** `color_acento` · `fuente` · `caja_grande_ref` (alto 84 px en 1280, 69 % del ancho) ·
  `ancho_min_frac` 0,69 (una palabra corta se agranda hasta ese ancho, alto ≤ 2,4×) · `retardo_s` 0,11 ·
  `fade_alfa_cuadros` [0,79, 1] · `subida_ref_px` 4 · `posicion` `auto` (busca la altura donde la
  persona del 1er cuadro tapa el `tapado_objetivo` 26 % de las letras, lo de la ref) | `ref` | y en px.
  Por pieza: `texto`, `color` (`dorado`/`blanco`/hex), `grande_desde`, `texto_chico`, `chico_desde`.
- **Verificación** (diferencia render − av_nosubs en la banda del texto, contra la máscara usada):

| parámetro | referencia | nuestro render |
|---|---|---|
| texto bajo la persona | tapado | 99,98 % de los px tapados (57/57 cuadros con persona delante) |
| texto fuera de la persona | visible | 99,99 % visible |
| letras ocultas | ~26 % («RSO» de «UN CURSO DE IA») | 22,8–27,0 % (media 24,8 %) |
| hueco | x318-442, cambia con el sujeto | x448-525 (el otorrino casi no se mueve) |
| entrada | +0,11 s, fade 2 cuadros, sube 4 px | +0,11 s, [79 %, 100 %], sube 6 px (4 px escalados a 1920) |
| banda | y263-347 de 1280 (21-27 %) | y282-495 de 1920 (15-26 %; «MENTRA» agrandada a 66 % del ancho) |

- ⛔ **28-09 — tamaño automático con límites.** Leandro: «bien, mientras que no sea al límite del ancho de
  pantalla, y no sea demasiado chica para que no sea ilegible por el talking-head sobrepuesto». Reglas
  (`presets_inserts.json`): **ancho ≤ 88 %** (`ancho_max_frac`) con **≥ 6 % libre a cada lado**
  (`margen_lateral_frac`); **alto de letra ≥ 12 % del cuadro** (`alto_min_frac`, 230 px en 1920) y la persona
  tapa **≤ 30 % de las letras** (`tapado_max`) en el PEOR de 3 cuadros del tramo (1º, medio, último). Se parte
  del tamaño preferido (el de antes, recortado a esos límites); si el tapado no cumple se prueban otros
  tamaños (±6 %/paso dentro de [mín, máx]), alturas (10-55 %) y corrimientos en x dentro del margen; si
  nada cumple, **avisa y NO renderiza**. Después del render imprime el tapado máximo por cuadro y avisa si
  algún cuadro pasó el 30 % (la persona se movió fuera de los 3 cuadros de muestra).
- ⚠ *(superado en la 2ª vuelta del 28-09, abajo)* **Consecuencia medida:** con letra ≥ 12 %, en Anton entran **~7 letras** en el 88 % del ancho
  («MENTRA» = 73 %). El texto de la ref, «UN CURSO DE IA», mediría 137 % → el script avisa «acortar el
  texto». Frases de varias palabras piden bajar `alto_min_frac` o un modo de dos renglones (no está hecho).

| verificación (28-09) | antes | ahora |
|---|---|---|
| alto de letra | 213 px = 11,1 % | 231 px = **12,0 %** |
| ancho / márgenes | 66 % (x183–901) | **73,4 %** (x147–939) · márgenes 13,6 % / 13,0 % |
| letras tapadas por la persona (por cuadro, 57 cuadros) | 22,8–27,0 % | **22,4–25,8 %** (tope 30 %) |
| texto bajo la persona tapado / fuera visible | 99,98 % / 99,99 % | 99,98 % / 99,99 % |
| tamaños probados hasta cumplir | — | 1 (el preferido ya cumplía) |
| avisos probados | — | «UN CURSO DE IA» → no entra (137 %) · persona que tapa todo → «tapa el 100 %», no renderiza |

- ⛔ **28-09 (2ª vuelta) — los textos de la REFERENCIA entran como en la referencia.** Leandro, sobre «UN CURSO DE
  IA» rechazado (137 %): «las que tenga el video referencia». Medido en la ref (posición por palabra P9-P10, no la caja
  borrosa de 84 px): **letra 72 px de 1280 = 5,6 %, ancho 458 px = 63,6 %, UN renglón**, la cabeza tapa «RSO» ≈ 26 %
  (Anton a 72 px da 63,3 % para el mismo texto: fuente y tamaño confirmados). Cambios en `presets_inserts.json`:
  `caja_letras_ref` [130, 268, 588, 340] (tamaño e y de la ref) · **`alto_min_frac` 0,12 → 0,056** (la letra de la ref)
  · `ancho_min_frac` 0,69 → 0,636 (el ancho de las LETRAS, no de la caja borrosa) · `alto_legible_frac` 0,12 +
  `tamano` `"legible"` (default): el 12 % de Leandro queda como PREFERIDO cuando el texto cabe en el 88 %; si no cabe,
  sale lo más grande que entre en el 88 %, nunca menos que la ref. `"tamano": "referencia"` = el tamaño exacto de la ref.
  Se conservan ≤ 88 % de ancho con ≥ 6 % por lado y tapado ≤ 30 %. Dos renglones: la ref no los usa → no se hicieron.
  Ahora sólo avisa «acortar» un texto que con la letra de la ref pasa el 88 % (> ~19 caracteres).

| `texto_detras_sujeto_frase.mp4` («UN CURSO DE IA», tramo «suelo recomendar … absorbidos») | referencia (P9-P10) | nuestro render |
|---|---|---|
| renglones | 1 | 1 |
| alto de letra | 72/1280 = 5,6 % | 146/1920 = **7,6 %** (legible: lo más grande dentro del 88 %) |
| ancho | 63,6 % | **86,9 %** (x71–1008, márgenes 6,6 % / 6,6 %) |
| letras tapadas por la persona | ~26 % («RSO») | **19,8–26,3 %** por cuadro (media 22,2 %, 82 cuadros, tope 30 %) |
| texto bajo la persona tapado / fuera visible | tapado / visible | 100 % / 100 % |
| «MENTRA» (re-render, mismo tramo de antes) | — | igual que antes: 12,0 % · 73,4 % · tapado 22,4–25,8 % |

- ⛔ **28-09 — bug del empalme (todos los presets de inserts):** `setpts` TRUNCA a entero de TB, y un segmento cuyo
  n0/fps no cae exacto en ticks (1690/30 s) quedaba 1 tick antes y el overlay soltaba su **último cuadro** (medido: el
  cuadro 1771 sin el texto dorado). Arreglado con `+0.5` (redondeo) en `empalmar()`; verificado: último cuadro con
  texto en los dos tramos.
- **Costo de render: 7,3–8,9 s por segundo de video** (0,20–0,24 s por cuadro; rembg en CPU — el
  onnxruntime instalado no tiene CUDA) + el empalme (~10 s por pieza). Un tramo de 2 s ≈ 16-19 s.
- ⚠ El `texto_chico` va DELANTE de la persona (la ref no permite medirlo); el color del texto se
  compone plano (sin sombra), como la ref.

## Qué queda para decisión de Leandro

1. Integrar las dos fases a `editar.py` (hoy es comando aparte, documentado arriba).
2. ~~Cascada: el zoom sobre el cuadro subtitulado y el salto a 100 %~~ → resuelto 28-09 (zoom antes de subs, regreso en el corte).
3. ~~`texto_detras_sujeto`: tamaño~~ → resuelto 28-09 (88 % de ancho, letra ≥ 12 %, tapado ≤ 30 %). Queda:
   ~~frases de más de ~7 letras no entran con letra ≥ 12 %~~ → resuelto 28-09 (mínimo = letra de la ref 5,6 %, un
   renglón como la ref). Queda: ¿el texto largo al 88 % (default «legible») o al tamaño de la ref (63,6 %, `"tamano": "referencia"`)?
