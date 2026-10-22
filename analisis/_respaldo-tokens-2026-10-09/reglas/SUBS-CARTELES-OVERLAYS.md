# SUBS CARTELES OVERLAYS

> **Leer cuando:** SUBTÍTULOS (estilos, karaoke, fix dict), CARTELES de texto en pantalla, cards de comentario, overlays.
> Texto completo de cada regla, movido de `CLAUDE.md` el 2026-09-25 (ahí queda UNA línea por regla).
> Si una línea de `CLAUDE.md` y este texto discrepan, **manda este texto**. Regla nueva de este tema → acá.

## ⛔⛔ RÉPLICA: el subtítulo va con el ESTÁNDAR de la casa; los CARTELES, con el estilo de la referencia

⛔⛔⛔ **VIGENTE desde 03-10 noche (Leandro: «los subtitulos de los proximos videos que edites siempre como el
estándar, no como la referencia»): el SUBTÍTULO va SIEMPRE con el estándar de la casa, también en réplica** —
`montserrat2` con b-roll abundante · kbold (`"estilo": "5"` + `"karaoke_caja"`) o karaoke con ≤4 b-rolls · karaoke
`1`/`2` sin b-roll; altura por el USO DEL ESPACIO, jamás sobre cabeza ni cuello. **Queda DEROGADO** el párrafo «En una
pieza que replica una referencia, el ESTILO y la ALTURA del subtítulo se copian…» de abajo (02-10) y su mapeo
jj3/jj4 (sólo historia: las entregas R68 ya hechas no se tocan). La medición de tipografía de abajo sigue sirviendo
para los CARTELES, que sí copian la referencia.

⛔⛔ **TAMAÑO del texto (subtítulo, cartel, textos en pantalla) ≥ el de SU referencia, MEDIDO, y nunca bajo el piso de
LECTURA** (Leandro 04-10, R68-ad7/ad5: «los textos son más chicos que las referencias… al ser tan chicos son poco
legibles»; medido ad7 0,028 de alto de letra contra 0,035-0,072 de jj7, y el cartel del hook en `--fs 30`). Gate
`.venv-voz/Scripts/python.exe scripts/verificar/tamano_texto.py <entregable> <referencia>` (OCR del alto de cada línea de
edición: rojo si la mediana < 85 % de la ref o alguna línea < 0,024 del alto = 46 px). Si el texto no entra al tamaño de
la ref, se parte en MÁS renglones o se acorta la caja por tiempo — nunca se achica la letra. Sin referencia, el piso igual.
⛔⛔ **La TIPOGRAFÍA de la referencia se MIDE en local** (`.venv-voz/Scripts/python.exe scripts/verificar/fuente_texto.py
<Downloads/RNN>` → `_referencias/_FUENTES.md`, línea «⭐ fuente elegida» por referencia). **Cuando la lectura es RUIDO, va la
tipografía que MÁS SE USA** (Leandro 03-10: «cuando hay ruido, poner la tipografía que más se use»): la familia con más
lecturas confiables para ese mismo estilo de letra (clara sobre la imagen / oscura en caja), contada en todas las tandas
medidas, con su peso más usado. RUIDO = ninguna familia con ≥ 2 lecturas de p ≥ 0,5 que no sean fuentes de píxel/glitch/
stencil. Color, contorno, sombra y alto: `tipografia_tanda.py`.

⛔⛔ **Lo mismo con los CARTELES, también el del HOOK** (Leandro 02-10, R69: «copiá los estilos de la referencia»): color,
caja, contorno, tipografía y posición de SU referencia; el TEXTO es el del cliente (verbatim). La alternancia `negra` /
`amarilla` entre videos rige sólo para piezas SIN referencia. Si la referencia no tiene cartel y el guión del cliente sí
(«el guión es el doc madre, donde debemos obedecer»), el cartel va con el estilo más parecido de esa referencia.
En una pieza que replica una referencia, **el ESTILO y la ALTURA del subtítulo se copian de la referencia**, no del
estándar de la casa (`montserrat2` / kbold / karaoke por cantidad de b-roll): caja blanca con texto negro → `caja`;
mayúscula con caja de color que salta por palabra → kbold (`"estilo": "5"` + `"karaoke_caja"`) con el color más
cercano; blanco sin caja → `montserrat2`/`poppins`. Si la referencia lo deja a UNA altura fija en toda la pieza, acá
también va fijo a esa altura (en % del cuadro → `mv`). Los «rótulos» que en la referencia son una línea del propio
subtítulo («día 7») van como subtítulo, no como rótulo aparte.
**Mapeo estilo de la referencia → motor (03-10, «añadilos»):** R68 jj3 («caja NARANJA por palabra», MAYÚSCULAS, fijo a y≈69 %) → `"estilo": "5"` + `"karaoke_caja": "naranja"` (ya existía; `mv` para la altura). R68 jj4 («caja ROJA», #D0021B, condensada, y 73-77 %) → `"estilo": "5"` + `"karaoke_caja": "rojo"` (color nuevo en `KCAJA_PALETA` de `subs.py`; `"4"` también es caja roja pero #FF0000 puro). Muestras: `muestra_subs.py <adN> --estilos kbold-naranja,kbold-rojo`. ⚠ Las referencias usan una condensada (Bebas/Oswald) y acá sale Montserrat: no se cambió la fuente (kbold lo usan entregas en curso).
⛔ **Sigue rigiendo «jamás sobre cabeza ni cuello del que HABLA»** (Leandro 02-10: «acuérdate que aún rige lo de no
tapar cabeza ni cuello»): si a la altura de la referencia el sub pisa cabeza o cuello de NUESTRO avatar, se corre
lo mínimo hasta que no los toque (≥30 px, `qa_caption_face.py` / `sub_vs_cabeza_pip.py`) y se dice. Tampoco tapa los
textos de un endcard ni un insert. Origen: auditoría de las 7 referencias de R68 (cada una con su estilo y una
altura fija; poníamos `montserrat2` en todas) — `Downloads/R68/_referencias/_AUDITORIA-02-10.md`.

- ⛔⛔ **TEXTO EN PANTALLA DE UNA RÉPLICA = 1,20 × EL DE SU REFERENCIA (Leandro 07-10: «los textos en pantalla de los videos de referencia salen más chicos de lo ideal, todos. aumentale un 20% de tamaño»)**. Alcance decidido con Leandro: SÓLO texto en pantalla (carteles, placas, rótulos, textos de slideshow), NO subtítulos; desde el 07-10 (las réplicas entregadas quedan). Constante única `FACTOR_REF = 1.20` en `scripts/verificar/tamano_texto.py`; la usan `cartel_auto.py` (objetivo = alto OCR de la ref × 1,20) y `slideshow_sin_voz.py` (`tam` × 1,20; `"factor_ref": 1.0` en el slideshow.json para re-renderizar una pieza vieja sin cambiarla, y ahora parte el texto solo en más renglones en vez de cortar con error). Con `texto_pantalla.py`/`rotulo_dia.py`/`cartel_chat.py`/`placas_color.py` a mano: `--fs` = el medido × 1,2. Si no entra: más renglones, nunca letra más chica. El gate `tamano_texto.py` sigue con su piso (≥ 0,85 × la mediana de la ref): la mediana mezcla subtítulos, que no se agrandan.
- ⛔⛔ **TEXTO SOBRE CARA y TEXTO SOBRE TEXTO = gate NO declarable `scripts/verificar/texto_vs_cara_final.py` en el cierre (Leandro 07-10: «VIENES OLVIDANDO MUCHÍSIMO: … NO TAPAR CARAS CON TEXTOS EN PANTALLA, NO SUPERPONER TEXTO-SUBTÍTULO»)**. Medido: R71-ad2 ~0:17, rótulo «DÍA 30» puesto con `texto_pantalla --y 1265 --tapar-cabeza` ENCIMA del sub kbold (y≈1290-1480) con todos los gates verdes — ninguno comparaba una capa de texto con otra sobre el render, `--tapar-cabeza` apagaba el chequeo y `SUBS_TOP=1180` era fijo. (Leandro 07-10: «los textos en pantalla de los videos de referencia salen más chicos de lo ideal, todos. aumentale un 20% de tamaño. · VIENES OLVIDANDO MUCHISIMO: EL BLUR/DEGRADE/MARGE, NO TAPAR CARAS CON TEXTOS EN PANTALLA, NO SUPERPONER TEXTO-SUBTITULO»)

- ⛔⛔ **TEXTO EN PANTALLA = ESTÁNDAR FIJO (Leandro 07-10: «quisiera que estandarices para texto en pantalla: ésta distancia entre bordes (o padding de laterales), y éste tamaño de letra»)**, medido sobre su captura (TikTok, «I like honey soy, honey soy salmon.», 612 px de ancho → ×1,7647): margen lateral 85/83 px → **148 px por lado, bloque ≤ 784 px (72,6 %)**; ascendente («l», «h», «k») 28 → **49 px**; alto de «x» 20 → **35 px**; interlínea 48 → **85 px** (≈ 1,27 em). Constantes y `fs_para(fuente)` en `scripts/comun/texto_estandar.py` (el tamaño se fija por la ALTURA MEDIDA de la letra con esa fuente: Montserrat Bold/SemiBold → fs 66). Alcance: carteles, destacados de ugc-dinámico/robles (nivel normal; el GRANDE de chico/GRANDE conserva su proporción por encima), placas, rótulos, slideshow; en toda pieza, también réplica (reemplaza al ×1,20 de la referencia del 07-10, que queda sólo como medición); NO subtítulos. Si no entra en 784 px: más renglones, nunca letra más chica. Gate: `tamano_texto.py` mide ascendente ±10 % y margen ≥ 133 px. ⛔ **Cartel que NO ENTRA con el estándar arriba de la cabeza (p. ej. hook verbatim largo del docx, 3-4 renglones) → letra ESTÁNDAR igual y el cartel arranca MÁS ARRIBA, desde ~150 px del borde (fuera de la zona segura de IG de 230), sin tapar pelo ni cara; nunca se achica la letra ni se baja sobre la cara** (Leandro 07-10, R4-SUSC ad3: elegido entre achicar / más arriba / en el pecho / tapar pelo). Los agentes lo habían resuelto con `--fs 44` (fuera del estándar): eso NO. ⛔ **Y si desde 150 px igual PISA el pelo (3 renglones terminan en y≈437; el pelo de Gonza arranca en y≈350-470) → se ACEPTA que pise la parte de arriba del PELO 2-4 s, nunca la cara** (Leandro 07-10, elegido sobre ceder margen lateral, subir a ~60 px o achicar la letra; R4 MADRE ad2/ad3, SUSC ad3). El gate `texto_vs_cara_final` lo marca: el coordinador mira el cuadro y lo anota con `--visto` (firma del render). (Leandro 07-10: «quisiera que estandarices para texto en pantalla: ésta distancia entre bordes(o padding de laterales), y éste tamaño de letra. (captura TikTok «I like honey soy, honey soy salmon.»)»)

- ⛔⛔ **ugc-dinámico — ENUMERACIONES EN MAYÚSCULAS y preset que tapa la cabeza = NO VA (Leandro 07-10: «el preset de ad3 en el segundo 0:26 DEBE SER EN MAYÚSCULAS. tambien anota para futuro. además de que no debe tapar CABEZA, en ese caso no poner ese preset»)**. Caso: R4-MADRE ad3 ~0:26, lista «B9 / B12 / vitamina c» en minúscula y metida en el pelo de Gonza (verde centrado). (1) Toda enumeración (lista de activos o ítems, el GDR 2 obligatorio de las enumeraciones) se escribe en MAYÚSCULAS, y como es el mismo GDR 2 en todo el video, todas las listas de la pieza igual. (2) Un preset que no entra sin tocar la CABEZA (pelo incluido) o el cuello del que habla NO se pone: se QUITA y queda el subtítulo (ya era «el que no entra se quita»); prohibido achicarlo debajo del estándar o dejarlo pisando el pelo. Excepción única: el CARTEL del hook verbatim del docx, que Leandro aceptó que pise el pelo (no la cara) el mismo día. Pendiente: que `ugc_dinamico.py` lo haga por default (mayúsculas en `enumeracion` y descarte por choque con `_cabeza_cuello.json`). (Leandro 07-10: «el preset de ad3 en el segundo 0:26 DEBE SER EN MAYÚSCULAS. tambien anota para futuro. además de que no debe tapar CABEZA, en ese caso no poner ese preset.»)

## ⛔⛔⛔ Uso del espacio — la regla de la que salen las demás (Leandro 01-10, «esto es fundamental»)

> *«Al editar y analizar un video, debes ENTENDER FUNDAMENTALMENTE que lo que se coloque en el encuadre
> (subtítulos/textos, imágenes) tiene que ver con el USO DEL ESPACIO. Si una cabeza está muy arriba,
> normalmente es que hayan subtítulos o inserts abajo. Si hay mucho espacio arriba de la cabeza, lo mismo.
> En pantalla dividida: abajo se tiene que ver algo, y arriba también. Entonces se coloca en el medio los
> subtítulos para que se puedan ver esas dos cosas.»*

Vale en las dos direcciones:

- **Al EDITAR — el espacio decide dónde va cada cosa.** Antes de ubicar un subtítulo, un cartel, un insert o
  una imagen: ¿dónde está la persona y dónde queda el espacio libre en ESE plano? El elemento va al espacio
  libre. No se elige una posición «por estilo» o «por costumbre» y después se chequea que no tape: se parte
  del espacio.
- **Al ANALIZAR — el encuadre se lee como una decisión.** Un encuadre raro (cabeza pegada al borde de
  arriba, mucho aire sobre la cabeza, persona corrida a un costado) no es un descuido: es el lugar que se le
  dejó a algo. Se anota QUÉ ocupa ese espacio (o qué debería ocuparlo) y eso pasa al doc: a la posición de
  cámara del prompt y a la edición.

| lo que se ve en el encuadre | lo que significa | dónde va el elemento |
|---|---|---|
| cabeza muy ARRIBA (poco o nada de aire encima) | el espacio se dejó abajo | subtítulos / inserts **ABAJO** (bajo el cuello) |
| mucho ESPACIO ARRIBA de la cabeza | ese aire es para algo | cartel / insert **ARRIBA** de la cabeza |
| **pantalla dividida** (split) | abajo se tiene que ver algo y arriba también | subtítulos **EN EL MEDIO**, sobre la costura: es el único lugar que no tapa ninguna de las dos mitades |

- ⛔⛔ **El espacio se elige UNA vez por tramo, no cartel por cartel: UNA SOLA ZONA DE LECTURA** (Leandro 02-10,
  FOUNDER-R3-GOTAS 0:19: *«existe un cambio de posición de texto/subtítulo que marea. hace que el espectador revolee
  los ojos para todos lados en poquísimo tiempo»*). Dentro de un mismo modo de cuadro (a-roll full · split · b-roll
  full · PIP) el subtítulo y todos los destacados/presets van en la MISMA banda: dos carteles consecutivos (< 2 s
  entre uno y otro) no difieren en más de ~150 px de centro vertical. La banda sólo cambia cuando cambia el MODO.
  Un destacado que no entra en esa banda no se reubica («donde haya lugar»): se quita y la frase queda como
  subtítulo. Causa medida: `ugc_dinamico --aplicar` ubicó cada preset por su cuenta (`dy -816` detrás de la cabeza
  unos, `dy 140` otros) con el subtítulo arriba (mv 1550) → 5 saltos de ~950 px en 5 s, todos los gates en verde.
  Verificación en texto: lista t0 · t1 · y de centro de cada cartel desde `master.ass` + `presets_detras.ass`.
- ⛔ **El sombreado negro del texto se tiene que VER** (Leandro 02-10: *«el sombreado negro no lo pusiste, por que?»*):
  `qa_contraste_render` da el PISO de `silueta_fuerza` (pasó con 0,40), no el valor. ugc-dinámico FOUNDER ≥ 1,0 (lo
  entregado en R2: 1,0-1,2), en subtítulo, destacados y destacados «detrás».
- Las reglas puntuales de este archivo son casos de ésta: captions jamás sobre cabeza ni cuello · persona a
  su tamaño → sub abajo, persona achicada (PIP) → sub centrado · insert flotante arriba de la cabeza ·
  «encuadre-espacio-avatar» de `ugc-dinamico` · en split, sólo subtítulo y GDR 1, siempre en el medio. Si un
  caso no está escrito, se resuelve con la pregunta de arriba, no buscando la regla más parecida.
- ⚠ **Queda superado** lo que decía la memoria `split-y-subtitulo-no-caben-juntos` (30-08: «en el split el
  subtítulo queda fuera de cuadro»): en pantalla dividida el subtítulo VA, en el medio.
- Se verifica en texto, como siempre (cajas medidas: `qa_caption_face.py`, `sub_vs_cabeza_pip.py`,
  `capa_vs_persona.py`, `qa_composicion.py`); en el análisis de una referencia, la posición de la cabeza y
  del texto salen de `planos_referencia.py` / `shot_analysis.py`, no de mirar frames.

- ⛔ **Estilo `ugc-dinamico` = TODA la pieza con PRESETS de texto, SÓLO cuando Leandro lo pide** (Leandro
  28-09: *«Definí el uso constante de todos los presets como estilo de subtítulos ugc-dinámico»*). Cada frase
  con su preset (como `videomm.mp4`) en lugar del subtítulo normal; el 100 % de lo dicho cae en un tramo de
  preset. Se declara `"estilo": "ugc-dinamico"` en `_edicion.json` (NO en `job.json`) → `python
  scripts/presets/ugc_dinamico.py <T> <p> --plan` (el coordinador revisa `<p>/_PLAN-UGC-DINAMICO.md`) →
  `--aplicar` (parchea `"presets"` en el job) → `editar.py <T> <p> --desde subs` (el gate `--verificar` corre
  antes de `subs.py`). En el HOOK va cualquier preset y **el cartel del hook NO es obligatorio** en estas
  piezas. Criterio de asignación: `analisis/PRESETS-VIDEOMM.md` § ugc-dinámico.
  ⭐ **Desde 02-10 se quema con REMOTION** (Leandro: *«quisiera que ugc-dinámico sea con REMOTION… lo único
  para criticarle [al ejemplo] es que los tiempos de lectura no son apropiados»* · *«no cerremos remotion a lo
  que ya ugc-dinamico es, sino expandirlo»*): `editar.py` corre `scripts/remotion/render_ugc.py` en el paso
  `subs` (mismos renglones, mismas posiciones y lectura; la base GDR 1 entra PALABRA POR PALABRA y queda
  completa ≥ 0,5 s, con la ANIMACIÓN MEDIDA del ejemplo: chica sube ~10 % con fundido, GRANDE desenfocada→nítida
  con pop 106 % y subida, salida animada sólo si hay hueco — *«los textos y subtítulos también tienen sus
  animaciones»*, 02-10; al copiar un estilo de texto la animación se mide SIEMPRE, IMPREVISTOS §7) + **PLACAS** (`"placas"` de la pieza en `_edicion.json`: contador · comparacion · lista ·
  linea_tiempo · producto · titulo · barras; insert en el espacio o pantalla completa según el espacio).
  **Placa = la oportunidad de su tramo** (cuenta en ≤ 2 distintas cada 8 s; bajo ella, la base). **Gate de
  LECTURA**: la placa queda quieta y completa ≥ max(0,8 s, letras/17), ≤ 34 letras, no pisa a la siguiente; la
  duración la decide la lectura, no la voz. ⛔ **Entra 0,40 s ANTES de su palabra** (Leandro 03-10: «intentar que
  ingrese un poco más antes la placa»; era 0,15 — `PLACA_ADELANTO_S`, por placa `"adelanto"`; nunca antes del fin de
  la placa anterior + 0,1 s). ⚠ `placas_auto` toma el conteo de una demostración («1, 2… 8») como contador: en una
  pieza con conteo, declarar `"placas"`. Una DEMOSTRACIÓN donde ningún preset entra y una placa la taparía se
  declara `"sin_oportunidad": [[t0, t1, "motivo"]]` en la pieza (la ventana de 8 s que la toca no exige oportunidad;
  se imprime en cada corrida). El último cartel, cortado por el fin del video, con falta ≤ 0,25 s de lectura = aviso
  (03-10). ⭐ **Estilo `robles` = las mismas órdenes SIN ugc-dinámico** (Leandro 03-10: «con Remotion, sin
  ugc-dinamico»): `"estilo": "robles"` → `render_ugc.py --robles` (lo llama `editar.py`, paso `subs`). Carteles de lo
  dicho (puntuación del guión, pausa ≥ 0,30 s, cambio de modo, ≤ 5 palabras) con el TEXTO DEL GUIÓN alineado
  (lector de `subs_vs_guion`); chico palabra por palabra / GRANDE cuando se dice / chico; UNA zona por modo, ARRIBA de
  la cabeza primero (si sólo entran 2 renglones: compacto chico/GRANDE y el cartel termina en su GRANDE), split sobre
  la costura; GRANDE automática (número + sustantivo > palabra de contenido) que Opus revisa en
  `<pieza>/_ROBLES-GRANDES.txt` y pisa con `"grandes"`; placas como siempre (en robles, `"modo": "full"`). Sin
  `ugc_dinamico`, sin presets, sin `qa_contraste_render` (el contraste lo mide el gate de la capa). Perillas por
  pieza (03-10, «haz los 6»): `robles_maxw` (palabras por frase) · `robles_zonas` `[[t0,t1,"arriba"|"abajo"|"libre"]]`
  («libre» = b-roll sin persona: 3 renglones a tamaño pleno; ⛔ ANTES de forzar «abajo» preguntar a Gemini si en
  la franja hay manos/objetos — en FOUNDER-R3-GOTAS había mano y frasco) · `robles_marcas` `{"<GRANDE>": "ok"|"no"}`
  (insignia ✓/✕ + pop) · placa `"conteo"` con `"caja"` fija (cápsula «n/total» que se llena con cada número dicho
  + clic; una caja fija que toca un renglón = rojo) · `"transicion": "barrido"` en las placas full · cortes secos =
  `"fx": "--every 0 --solo-apertura"`. Rótulos sueltos fuera de la banda del subtítulo NO (marea). Motor viejo: `"motor": "ass"`. Detalle `analisis/UGC-DINAMICO-REMOTION.md`.
  ⛔ **SIN AMARILLO: el estándar es blanco** (Leandro 03-10: *«no les pongas amarillo. el estándar es sin el
  amarillo»*): ni el «a veces amarillo» de la base (29-09) ni el acento amarillo de keyword/enumeración/dos_carteles;
  sólo si se pide (`"amarillo": true` en la pieza / `"acento": "amarillo"` en un spec). Los karaokes del subtítulo
  NORMAL (`1` amarillo / `2` naranja, regla 27-09) no son esto.
  ⛔ **Y con el ESTILO de texto de la referencia, MEDIDO** (Leandro 02-10: *«no usaste cosas que sí usa el video de
  referencia. también replicar estilo (tipografía, animación, etc) de subtítulos/texto»*): `"estilo_texto": "robles"`
  (default) = GRANDE Roboto 800 en minúsculas y chico Roboto 600 a los tamaños medidos, bloque compacto, sin contorno,
  sombra difusa cuya FUERZA se elige por pieza hasta ≥ 4,5:1 de contraste medido (la ref: 3,8-8,2:1); sobre placa
  el subtítulo baja y se oscurece; placas con fondo claro de grilla o azul pleno, cifras cromadas, serif cursiva y
  mono, cápsula, corte seco, whoosh/pop/clic, final a negro. Al copiar un estilo de texto se miden SIEMPRE las tres
  cosas: tipografía (`tipografia_referencia.py`), animación (`estilo_texto_referencia.py --animacion` + OCR 30 fps)
  e inventario (`--inventario`); lo que no se replica se dice. `"estilo_texto": "videomm"` = Montserrat/Anton de antes.
  ⛔ **Corrección 28-09 (Leandro, sobre la muestra R65/ad6) — manda sobre lo anterior:**
  · **«máximo 34 letras por preset»** (letras+dígitos visibles de UNA aplicación; `presets_texto.eventos` la rechaza).
  · **Tamaño estándar = «Prestarles ATENCIÓN» (0:06)**: medido en el render, chica (Montserrat) 64 px con
    ascendente = **60 px de mayúscula**, GRANDE (Anton/Bebas) **144 px** (147 con antialias). Nunca más chico por
    esquivar al avatar; sólo se achica una PALABRA sola más ancha que el cuadro (aviso, no rojo).
  · **«PARTIR, NO ACHICAR»** (*«es mucho texto en un único renglón y obligadamente debes achicar»*): cada oración
    va en CARTELES CORTOS sucesivos, 1-4 palabras, ideal ≤ 20 letras, cortados por sentido, cada uno reemplaza al
    anterior en el cuadro de su primera palabra. La GRANDE sólo si el cartel tiene palabra clave.
  · **Los carteles RESUMEN «lo más fiel al guión posible»** (2ª decisión del 28-09): sólo palabras del guión, en su
    orden, sacando relleno (artículos, «puede», muletillas) cuando hace falta para quedar corto. `subs_vs_guion`
    corre en **modo FIEL** SÓLO en estas piezas (lo que falta no es rojo; lo inventado o desordenado sí).
  · **Encuadre-espacio-avatar** (*«es simplemente jugar con el espacio encuadre-avatar»*): del preset se copia la
    COMPOSICIÓN (jerarquía, animación, timing); DÓNDE va lo decide el plano (`ubicar`: espacio libre primero, el
    pecho cuenta como libre; renglón único y corto → al PECHO). Si el avatar llena el plano el preset **PUEDE tapar
    la cara** (excepción SÓLO de los presets a «captions jamás sobre cabeza/cuello»), tapando frente/pelo o pecho
    antes que ojos o boca. **Rojo:** ojos Y boca a la vez, fuera del safe zone (y 230-1460, x 35-980), > 34 letras,
    cartel infiel al guión, renglón < 0,15 s en pantalla.
  · `hook_pregunta_apilada` y `keyword_dos_niveles` **fuera de ugc-dinámico** hasta que Leandro los re-apruebe
    (*«es demasiado texto para leer»*). Color = el de videomm por preset (dorado/blanco); `"acento"` lo pisa.
- ⛔ **Pieza SIN b-roll → subtítulo KARAOKE, naranja (`2`) o amarillo (`1`)** (Leandro, 2026-09-27:
  *«los que no tienen b-roll quiero que sean karaoke (naranja o amarillo)»*). El karaoke es el
  estímulo que reemplaza al corte de b-roll. Alternar el color dentro de la tanda. Se declara
  `"estilo"` a nivel pieza en `_edicion.json` antes de quemar subs (si no, `qa_contraste_render` mide
  contra montserrat2). R66: c1 y c2 → naranja.
- ⛔ **Talking-head a-roll con POCOS b-rolls (≤4) → también `kbold` o KARAOKE**, no montserrat2
  (Leandro, 2026-09-27, al pedir R67-c5 —4 b-rolls— en kbold naranja: *«cuando el video es
  talking-head a-roll con pocos b-rolls, hacer los próximos videos kbold o karaoke,
  amarillo/naranja/azul (depende contraste)»*). **El color lo decide el CONTRASTE** contra el fondo
  de esa pieza (ropa, pared, luz): amarillo · naranja · azul — el que mejor se lea, medido con
  `qa_contraste_render.py` (probar el candidato antes de quemar si hay duda). ⚠ **`"estilo": "kbold"` NO
  existe** (`subs.py` hace `sys.exit`): kbold = **`"estilo": "5"`** + `"karaoke_caja": "<color>"`
  (naranja · azul · amarillo · rosa · verde; `karaokebold.py`). **Azul existe sólo en kbold**; el
  karaoke numerado es `1` amarillo / `2` naranja. Con esta regla, `"5"` deja de ser «sólo si se pide». Alternar
  kbold/karaoke y el color dentro de la tanda cuando el contraste lo permita. «Pocos» = ≤4 b-rolls:
  el umbral sale de c5; si una pieza con 5-6 queda en duda, preguntar. montserrat2 queda para las
  piezas con b-roll abundante.
- ⛔ **TEXTO EN PANTALLA (no subtítulos): DOS estilos, ALTERNADOS entre videos** (Leandro, 2026-09-27:
  *«variar entre videos, necesito que los textos en pantalla sean fondo negro y oración mayormente
  blanca con 20 % de la oración en rojo (algunas palabras en rojo), y otros con fondo amarillo con
  oración en negro»*). En `texto_pantalla.py`: **`negra`** (caja negra, texto blanco, ~20 % de las
  palabras en ROJO — se marcan con `*asteriscos*` en el texto: `Te dijeron que el *zumbido*…`; sin
  marcas elige solas las de más contenido, mejor marcarlas a mano: la palabra del dolor/ángulo) y
  **`amarilla`** (caja amarilla, texto negro). Una tanda reparte mitad y mitad, alternando pieza a
  pieza (R66: c1 negra · c2 amarilla · c3 negra · c4 amarilla · c5 negra · c6 amarilla). El texto
  del cliente sigue verbatim: los asteriscos sólo dan color. Los estilos viejos (`blanca`,
  `amarillo` con letra roja, `roja`) quedan para lo ya entregado.
- ⛔ **El cartel del hook ARRANCA EN 0 s, SIEMPRE, y NO TAPA nada** (Leandro, 2026-09-27, R66-c1:
  *«el cartel siempre desde el inicio, y no debe tapar»*). Si en el hook hay un insert a pantalla
  completa (imagen de la referencia), el cartel NO se atrasa hasta que termine el insert (lo que se
  hizo en R66-c6 con `--hasta 2.3` es aceptable sólo porque sigue arrancando en 0 y dura 2-3 s). El
  cartel tampoco tapa a la persona del insert (cara, cuerpo, objeto que cuenta), ni la cabeza o el
  cuello del avatar, ni el subtítulo. Con UNA sola posición para toda su duración: se miden las cajas
  (persona del insert + cabeza/cuello del avatar) y se busca la banda libre. Si no entra, se ACHICA
  (alto máx. 240, ancho ≤80 %). Nunca se deja encima «porque no tapa la cara»: en R66-c1 quedaba
  sobre el pecho y el estetoscopio del médico, y eso también cuenta como tapar.
  ⛔ **Y SIEMPRE EN EL MISMO LUGAR** (Leandro, 2026-09-27: *«siempre en el mismo lugar, sin tapar cabeza y cuello y
  demás cosas»*). El cartel no salta de posición a mitad del hook. Si con el insert no entra, se REENCUADRA el
  insert (zoom o desplazamiento) para liberar la banda; el cartel no se mueve. **Centrado en X, siempre** (Leandro,
  2026-09-27: *«el cartel debe estar centrado en X. Y gestionalo tu»*). La Y la decide el editor midiendo las cajas.
  Lo que no se tapa: cabezas, cuellos y los otros elementos de edición. Un objeto secundario del insert (el
  otoscopio) sí puede quedar tapado.
- ⛔⛔ **LOS ELEMENTOS DE EDICIÓN NO SE TAPAN ENTRE SÍ** (Leandro, 2026-09-27: *«claro está que entre elementos de
  edición (carteles, inserts) no se deben tapar entre sí»*). Cartel, insert, subtítulo, card, rótulo, PIP: ninguno
  pisa a otro. Tampoco pisa el contenido que cuenta un insert a pantalla completa (su persona, su objeto, su acción).
  Se verifica por CAJAS en cada tramo donde conviven, antes de mirar el frame. Aplica a todo lo que se monte en capas.

- ⛔⛔ **DEROGADA el 28-09 — EL CARTEL VA SÓLO CUANDO EL DOCUMENTO O LEANDRO LO DIGA** (Leandro: *«esa regla
  de la casa eliminala. el cartel va solo cuando el documento o yo lo diga»*). «Documento» = el guión del
  cliente («Texto para hook en el video») o el doc/spec de la tanda. Sin eso, la pieza va SIN cartel y no es
  un defecto (`cierre_pieza.py` ya no lo marca rojo). Cuando SÍ va, siguen valiendo todas las reglas de
  cómo va (desde 0 s, sin tapar, centrado en X, estilos `negra`/`amarilla` alternados, texto del cliente
  verbatim). Lo de abajo queda como historial de la regla vieja:
- ~~**⛔ TODO TALKING-HEAD SIN COMENTARIO Y SIN SPLIT LLEVA TEXTO EN PANTALLA**~~ (Leandro,
  2026-08-31: *«los videos talking-head que no tengan comentario, no sean pantalla dividida, debes
  poner texto en pantalla (idealmente arriba)»*). **Generaliza la regla de abajo**: ya no se
  decide leyendo las primeras 8 palabras del hook — se decide **por formato**, y la pregunta es
  una sola: *¿la pieza tiene ALGÚN otro canal visual que comunique el problema?*
  | la pieza tiene… | ¿cartel? | por qué |
  |---|---|---|
  | **card de comentario** | NO | la captura ES el canal visual, y dura lo mismo que el cartel |
  | **split** | NO | la mitad de arriba lo dice durante todo el hook |
  | **pizarra / pizarrón** | NO | el dibujo está en cuadro los 40 s |
  | **animado** | NO | la escena y los personajes son el canal |
  | **talking-head pelado, autoridad, EGC, checklist, QA sin card** | **SÍ** | no hay nada más que la cara |
  Es la versión operativa de `problema-explicito-dicho-o-visto`: si no está el canal 2 (la escena)
  ni un dispositivo visual, entra el canal 3. **Va ARRIBA de la cabeza y al 80 % del ancho**
  (`texto_pantalla.py --banda arriba`), ≤5 palabras, con el ÁNGULO de SU pieza y repartiendo la
  palabra del vocabulario. Medido en R53: de 10 piezas, **6 llevan cartel** (2 · 4 · 5 · 7 · 8 · 9)
  y 4 no. Memoria `talking-head-sin-canal-visual-lleva-cartel`.
- **Overlays/texto en pantalla:** estático (sin animación), NUNCA tapar caras, dentro del SAFE
  ZONE de IG (y 230-1460, texto bajo x≤980, margen 35); PIPs de esquina exentos. Verificar frames
  post-render SIEMPRE. Memoria `overlays-sin-animacion-sin-tapar-caras`.
- ⛔⛔ **Y TAMPOCO SOBRE EL CUELLO — LA POSICIÓN SALE DEL TAMAÑO DE LA PERSONA** (Leandro, 2026-09-25, en
  mayúsculas: *«LOS SUBTÍTULOS JAMÁS DEBEN TAPAR LA CABEZA Y CUELLO DEL TALKING-HEAD/PERSONA/AVATAR. Si la persona
  está centrada sin achicar, debe ir abajo. Si la persona está achicada, los captions deberían ir centrados.»*).
  **Persona centrada a su tamaño → sub ABAJO** (debajo del cuello/pecho, dentro del safe zone, piso y≈1460) ·
  **persona achicada (PIP) → sub CENTRADO** en pantalla, sin cruzar el PIP. En una pieza que alterna modos (FOUNDER:
  orig/full/pip) la posición **cambia por tramo**: un `mv` único por pieza es justo lo que falló — en lejo1 el sub
  del tramo a pantalla completa caía sobre las cejas y `qa_final` no lo vio.
- ⛔⛔ **LOS CAPTIONS/SUBTÍTULOS JAMÁS SOBRE LA CARA** (Leandro, 2026-09-19, «regla dura durísima»).
  La banda del subtítulo va **SIEMPRE debajo del mentón** (en el pecho). El `mv` del sub **no se
  asume**: el mismo valor queda bien en un avatar encuadrado alto y **cae en la cara en uno bajo**
  —el cuerpo compuesto de A7doctora tenía el sub en la boca casi todo el video porque el smartboard
  la empuja abajo—. Se decide por pieza; si cae en la cara, se re-quema desde el `av_nosubs` con
  `mv` más bajo (A7doctora `965→600`) y se copia al banco. Gate `qa_caption_face.py <con_subs>
  <av_nosubs>`: detecta el caption por **DIFERENCIA** (no por brillo —confunde smartboard/ventana—
  ni por el `mv` —subs.py lo transforma—), lo compara con el mentón, e ignora el tercio superior y
  exige persistencia ≥30 % de frames; requiere el par ALINEADO (recién re-quemado). Árbitro final:
  mirar el frame. Memoria `captions-jamas-sobre-la-cara`.
- **⛔ EL CARTEL DE TEXTO EN PANTALLA — LA FICHA ENTERA** (Leandro, 20 y 21-08). Cuatro reglas
  duras y una de contenido; el detalle operativo está en `RUNBOOK-EDITAR-ADN.md` PASO 5.bis.
  · **≤ 5 PALABRAS** — vive 2-3 s y compite con la cara, la voz y los subtítulos: en tres segundos
    nadie lee seis palabras **y** mira a la persona. Al darlo de alta, **4 de 5 carteles ya
    entregados se pasaban**.
  · ⛔ **VA ARRIBA DE LA CABEZA Y AL 80 % DEL ANCHO** (Leandro, 2026-08-30: *«el texto que vaya
    por encima de la cabeza y más grande — 80 % de width 9:16»*). **Cambia el default**: la banda
    mentón↔subs deja de ser el lugar por defecto del talking-head y el cartel se sienta sobre la
    cabeza. Y **el ancho es el objetivo, el cuerpo se calcula para llegar a él** (`--ancho-pct`,
    default 80 = 864 px): antes se fijaba `--fs` a ojo y el ancho salía de cuántas palabras
    tuviera el texto, así que dos carteles con la misma letra quedaban de anchos muy distintos y
    ninguno llenaba el cuadro.
    ⛔ **Y EL ALTO TIENE TOPE: 240 px** (`--alto-max`, 2026-08-31). El ancho objetivo hace crecer
    la letra hasta llenarlo, y con un texto corto eso da una letra enorme: «MAREO, ESTUDIOS
    NORMALES» llegaba a **fs 126 y 427 px de alto**, y en la banda del mentón **tapaba la maqueta
    del oído** — el prop que argumentaba la pieza. **El ancho es el objetivo; el alto es el
    límite.** Con el tope quedó fs 84 y 210 px, sobre el guardapolvo y sin tocar el prop.
    ⚠ **Un cartel de 3 líneas es la señal de que el texto es largo**, no de que la letra sea
    grande: se acorta el TEXTO antes que la letra.
    ⚠ **El ancho pedido manda sobre el safe zone superior**: sobre una cabeza que arranca en
    y≈400 el safe zone (230) deja **149 px** de alto y un cartel de 864 px no entra — achicarlo
    hasta que entre devuelve un cartel del 70 %, que es justo lo que se pidió cambiar. Se permite
    subir hasta **y=150** (`PISO_ARRIBA`), lejos del borde y del header de Reels. **Lo que no se
    negocia sigue siendo no tapar la cabeza**: si ni así entra, ahí sí se achica la letra.
  · **NO TAPA LA CABEZA.** El `--y 300` fijo era una suposición, no una posición: apoyaba sobre el
    pelo en los planos cerrados. El tool mide dónde arranca el pelo, achica la letra de a 4 puntos
    y si no entra arriba baja a la banda. ⚠ Si la cabeza arranca **por encima de y=230** no hay
    lugar físico arriba: va a la banda sí o sí.
  · ⛔ **EL TEXTO LLEVA EL ÁNGULO, NO SÓLO EL SÍNTOMA** (21-08). Cinco carteles decían «EL ZUMBIDO
    EN EL OÍDO» dos veces y «EL PITIDO EN EL OÍDO» una tercera: no agregaban nada que el hook no
    tuviera **y las tres piezas se veían iguales en el primer segundo**. Meta arma la audiencia
    leyendo el creativo — misma superficie = **una sola pieza en el retrieval**, y esa fatiga no
    aparece en el reporte. Cada cartel nombra el síntoma **desde el ángulo de SU pieza**, y se
    reparte la palabra del vocabulario (pitido · zumbido · ruido · silbido) para que diez carteles
    no se agrupen.
  · ⛔ **NUNCA TAPAR CARAS NI PERSONAJES — y en el ANIMADO el cartel va ARRIBA** (Leandro,
    2026-08-22). La banda mentón↔subs es el default porque **en un talking-head es pecho y ropa**;
    en un animado **ese mismo lugar es la cara del personaje**: en el c5 de R46 el cartel se sentó
    en y 866-1035, que era exactamente la cara del glóbulo rojo. Va con **`--banda arriba`**, sobre
    el fondo (ahí quedó en y 264-433, despejado del glóbulo y de la persona que duerme).
    Y lo mismo en **PIZARRA/PIZARRÓN**: ahí la banda cae sobre el dibujo — en la c5 de
    R44-CONCIENTIZACIÓN cortaba el cuarto casillero con la guarda en verde. **`--banda
    menton` es el default de un TALKING-HEAD y nada más**: si la mitad de abajo del cuadro
    tiene algo que argumenta, el cartel va arriba y la banda se elige mirando el frame.
    ⚠ **«No tapa la cabeza» NO es «no tapa a nadie».** La guarda mide con un detector de caras
    haar, que **no ve un personaje 3D ni una persona de espaldas**: en el c5 pasó en verde tapando
    una cara. En toda pieza que no sea un talking-head frontal, el lugar del cartel **se mira en el
    frame** antes de quemarlo. Al re-entregar, el `fx_pass` va al **mismo nombre**.
  ⚠ **Se VERIFICA por diferencia, no por color:** la caja se aísla restando el video con cartel
  contra el de antes. Buscar «filas casi blancas» se come un pulóver crema y una mesada de mármol
  —150 px de error— y **reportó que las cinco tapaban la cabeza cuando ninguna lo hacía**.
  ⚠ **Y el detector de cabeza toma objetos como caras:** en una pieza tomó el frasco y la notebook
  del escritorio, concluyó que no había banda y tiró el cartel **encima de los subtítulos**. El
  filtro de fantasmas por frecuencia no lo atrapa porque **el objeto está quieto y aparece en
  todos los frames**; ya se descartan las caras del tercio inferior.
  Memorias `cartel-no-tapa-la-cabeza` · `gate-que-no-ve-el-caso-que-importa`.
- ⛔⛔ **LA CARD DE COMENTARIO NUNCA TAPA NI LA CARA NI EL SUBTÍTULO** (Leandro, 2026-09-17:
  *«los comentarios nunca deben tapar ni cara ni caption»*). En toda pieza QA-comentario la captura
  del comentario se ancla en una **BANDA LIBRE** —arriba de la cabeza (`SAFE_Y[0]`→pelo) o abajo del
  mentón—, y esa banda **termina ANTES del piso de los subtítulos**: el caption es un TOPE igual que
  la cara, no se pisa ninguno de los dos. Es la medición de `cartel-no-tapa-la-cabeza` aplicada a la
  card. Si ninguna banda la aloja sin invadir cara o caption, se **recorta al bbox → se escala → se
  REDIBUJA** a la proporción de la banda (nunca se resuelve tapando), en ese orden, y **se verifica
  por frame**. Salió de revisar R60 noche, donde un fork la puso sobre la cara/los subs. Memoria
  `card-alta-se-recorta-y-escala`.
- ⛔ **LOS TRES ESTILOS DE KARAOKE, NUMERADOS** (Leandro, 2026-08-30): para alternar dentro de una
  tanda se piden **por número** (`"estilo": "1"`) y **los tres llevan karaoke** — lo que cambia es
  la fuente y el color de la palabra activa:
  | # | fuente | karaoke |
  |---|---|---|
  | **1** | Poppins + silueta | **amarillo** puro `&H00FFFF` |
  | **2** | Poppins + silueta | **naranja** `&H007AFF` |
  | **3** | Montserrat MAYÚSCULAS, contorno fino | **amarillo** puro |
  ⚠ **El color va en BGR** (formato ASS), no en RGB: el naranja #FF7A00 se escribe `&H007AFF`.
  ⛔ **Dar de alta un estilo obliga a tocar TRES lugares**: el preset de `subs.py`, y las tablas
  **`SILUETA_DE`** y **`MINIMO_DE`** de `qa_contraste_render.py`. Si se olvidan las dos últimas el
  gate mide el estilo nuevo contra la vara de uno sin defensa — al estrenar el `3` le pidió silueta
  60 % a un estilo **cuya definición es no tener sombra**, y pasaba con 3,4:1 contra su umbral real
  de 3,0. Es el mismo agujero que ya había costado la corrida del 29-08.
⚠ **Existen además `caja`, `4` y `5` (subtítulo en caja / karaoke de caja roja-naranja, 2026-09-23)
  «por si acaso»: NO se usan al editar salvo pedido explícito.** Memoria `estilos-caja-existen-no-se-usan`.
⛔ **LOS CUATRO ESTILOS DE SUBTÍTULO — la lista es CERRADA y se piden por NOMBRE** (Leandro,
  2026-08-23; `montserrat2` el 2026-08-28). En el job va **`"estilo"`** y el preset fija fuente,
  contorno, sombra, karaoke y **tracking** de una; antes eran **cinco campos sueltos** (`font`,
  `sub_bord`, `sub_shadow`, `shadow_style`, `karaoke`) y cualquier mezcla era posible, así que
  «el estilo» no existía como objeto: existía como costumbre. `armar_job.py --estilo <x>` ·
  `subs.py` **imprime el que quemó**.

  | estilo | fuente | caja | contorno | sombra/contraste | karaoke |
  |---|---|---|---|---|---|
  | **`montserrat2`** — ⭐ **EL ESTÁNDAR**, default | Montserrat Bold | sentence-case | **ninguno** | **silueta base 0,23**, que el gate sube por pieza | **no** — y **tracking −12 %** |
  | **`poppins`** — el ex `u7` | **Poppins Bold** | sentence-case | **ninguno** (`\bord0`) | **SILUETA** completa: 3 capas negras difusas que abrazan cada letra (bord 8/14/16 · blur 20/40/60 · a08/a08/a45) | a criterio de la pieza (~1/3 del lote) |
  | **`montserrat`** | Montserrat Bold | **MAYÚSCULAS** | **fino (2)** | **ninguna** | **sí**, amarillo puro `&H00FFFF` |
  | **`inter`** | Inter Bold *display* | sentence-case | **ninguno** | **ninguna** | **no** |

  ⭐ **`montserrat2` PASA A SER EL ESTÁNDAR y `u7` PASA A LLAMARSE `poppins`** (Leandro,
  2026-08-28). El default de `subs.py` y de `armar_job.py` es `montserrat2`.
  ⚠ **`u7` sigue funcionando como ALIAS de `poppins`** — hay decenas de `job.json` entregados que
  lo piden por ese nombre y sin el alias `subs.py` moriría en cada re-render viejo. Verificado:
  un job con `"estilo": "u7"` imprime `estilo: poppins`.
  ⚠ **El estándar lleva una silueta BASE de 0,23**, no cero: sin ese piso, 7 de cada 10 piezas de
  R50 no pasaban el contraste. El gate (`qa_contraste_render.py`) la **sube** por pieza cuando el
  fondo lo pide — en R50 pidió 33 % en dos, 43 % en cuatro y 70 % en una.

  ⛔ **`montserrat2` es el estilo de BLOQUE** (Leandro, 2026-08-28): blanco pelado y el espaciado
  entre letras apretado a **−12 % del cuerpo** (`\fsp −16,1` a fs 134). A ese valor las letras se
  tocan en casi todos los pares y la palabra se lee como una sola mancha — **está elegido así**.
  ⚠ **Si Leandro pide «un poco más separado», el valor es −8 %**: `"tracking_pct": -8` en el job,
  que es el más bajo donde cada letra conserva su forma (medido por componentes conectadas: a
  −6 % ya se pegan «sc» y «pe»; a −7 % se suma «nd»).
  ⚠ **El tracking entra en la MEDICIÓN, no sólo en el quemado.** Es el espejo de la trampa de las
  mayúsculas: allá el texto quemado es más ancho que el medido y los carteles se pasan; acá es más
  angosto, así que sin corregir el chunker `fit_fs` baja el cuerpo sin necesidad — justo lo
  contrario de para qué se aprieta la letra.
  ⛔ **Y el tracking NO se le aplica al espacio entre palabras.** `\fsp` encoge todos los avances,
  el de la barra espaciadora incluido: en el primer quemado real «Te muestro» salió **«Temuestro»**
  y el renglón entero se leyó como una sola palabra. El espacio se devuelve a su ancho natural
  apagando el fsp sólo en ese glifo. Se ve en el ASS: `Te{\fsp0} {\fsp-16.1}dijeron`.
  ⛔ **`Fontsize` DE ASS NO ES EL `size` DE PIL, Y EL `\fsp` VA EN PÍXELES DE PANTALLA** (28-08).
  Medido: `Fontsize 134` en libass dibuja la letra del tamaño que PIL dibuja a **86** — 1,56× más
  chica. Todo lo que `subs.py` mide está en **espacio PIL** y es consistente entre sí; el `\fsp` lo
  consume libass en **píxeles de pantalla**. Sin convertir, el mismo «−12 %» salía **1,56× más
  apretado en el video que en la muestra**. Constante `PIL_A_PANTALLA = 0,642`, con `_fsp()` para
  medir y `_fsp_ass()` para emitir.
  ⛔ **Y UNA MUESTRA DE SUBTÍTULO NO SE HACE RE-IMPLEMENTANDO EL RENDER.** Las hojas de PIL son una
  segunda implementación del motor y derivan sin que nada falle — acá derivaron 1,56×. La muestra
  va con **`muestra_subs.py`**, que quema con el mismo `subs.py` y el mismo libass que el
  entregable; **`--negro`** (28-08) lo hace sobre fondo negro para juzgar la tipografía sola.
  ⚠ Y esa hoja tiene su propia trampa: **sobre negro los cuatro estilos se ven bien**, y lo que los
  separa es cómo aguantan un fondo claro. Para decidir hacen falta las dos.
  ⚠ Hereda el problema de `inter`: **sin contorno ni sombra**, el blanco se pierde sobre fondo
  claro. Va en fondo oscuro o parejo y **se mira por frame** antes de entregar.

  ⚠ **La MAYÚSCULA del `montserrat` se aplica ANTES de medir** — es más ancha, y aplicarla después
  dejaría al chunker y al tamaño uniforme midiendo un texto distinto del que se quema. Costo medido
  sobre 24 piezas: **4 bajan de fs 134 a 127** (−5 %), siempre por **MICROCIRCULACIÓN** (1468 px
  contra los 1400 de presupuesto); las otras 20 quedan en 134. `subs.py` imprime el fs real.

  ⚠ **`inter` es el único sin ninguna defensa de legibilidad**: va en fondo oscuro o parejo y **se
  mira por frame**. Medido sobre la banda del subtítulo, el material va de **luma 76** (R47-c3, la
  remera oscura centrada) a **137** (R46-ad8, camisa celeste) — en el extremo pálido el blanco
  pelado es el que se pierde primero.
  ⚠ **La trampa de Inter, que se rompe en silencio:** el banco no trae `Inter-Bold.ttf` sino
  `Inter_18pt/24pt/28pt-Bold.ttf`, y la familia interna se llama **«Inter 28pt»**. Con
  `Fontname: Inter` libass **no la encuentra, cae a otra fuente y no falla** — el video sale con
  otra tipografía y nada avisa. `subs.py` toma el óptico más grande (display) y **lee el `Fontname`
  del propio TTF**, así que vale para cualquier familia futura.
  **Muestra:** `python muestra_subs.py "<proyecto>/adN"` quema los tres con el motor real (mismo
  libass que el entregable) y devuelve la comparativa + la banda a tamaño real, en **el frame más
  claro del tramo** — el peor caso, elegido midiendo la luma, porque buscar el frame lindo esconde
  justo el defecto que la muestra tiene que mostrar. Memoria `subs-los-tres-estilos`.
- **EL ESTILO DE SUBTÍTULO SE DECLARA POR PIEZA EN EL GUIÓN** (2026-08-15): la tanda trae una
  tabla **ESTILO DE SUBTÍTULO POR PIEZA** y el campo `subs` del `_pdf-*.json` — al editar **se
  lee, no se elige**. **R43 va ENTERA en karaoke de coloreo** (16-08: *«no quiero ningún video
  karaoke-bold, hazlos karaoke como los otros»*), alternando amarillo y naranja para que no
  queden dos consecutivas iguales. ⚠ **El amarillo es PURO `&H00FFFF`, nunca el crema
  `&HA0E9FF`** que traía el motor de default: el pastel se lava contra la piel y la ropa clara
  y deja de marcar la palabra (corregido en `subs.py`, vale para toda tanda). ⚠ **La caja NO va
  sobre piezas con gráfico o rótulo en cuadro** —pizarra, pizarrón, frascos/vasos rotulados,
  carteles de edición—: compite con el dibujo y tapa lo que argumenta; ahí va el coloreo. ⚠
- **Subs — en `concepts` van NOMBRES, no la palabra del síntoma** (2026-08-18): un `concept` se
  capitaliza **siempre**, también a mitad de oración, así que sólo entran patología, activo o
  término técnico (**tinnitus**, **microcirculación**). Con «pitido» y «zumbido» adentro salía
  *«Escuchás un Zumbido y no se lo contás»* — se lee como error de tipeo, y el destaque ya lo hace
  el karaoke. Corregido en `armar_job.py` y en el default de `subs.py`; salió en R45-c5 y c9.
- ⛔⛔ **EL SUBTÍTULO QUEMADO SE VERIFICA PAR A PAR CONTRA LOS BLOQUES** (Leandro, 2026-09-27: *«siento
  que no VERIFICAS los guiones de los bloques para los subtítulos… debes verificar par a par
  transcripción-bloques»*). R66-c5 se entregó con «Provémentra» y R66-c6 con «escoogdamás» con todo
  en verde: `qa_final_video` transcribe pero no compara, y `qa_subs_guion` compara el timeline pero
  sale 0. Gate **`scripts/verificar/subs_vs_guion.py <T> <pieza>`** sobre `edit/master.ass`, en
  `editar.py` paso `qa_subs` (entre `subs` y `cartel`): rojo = no se entrega. El arreglo va al JOB
  (`fix` parte, `fix_seq` une/contexto), nunca al `.ass`; lo que el clip DIJO distinto se declara en
  `edit/subs_declarado.json` con motivo y el sub sigue al audio. Detalle: RUNBOOK PASO 5.gate.
- **Subs — fix dict antes del build:** Whisper falla en ingredientes/marca → corregir "Ginkgo,
  Melisa, Selenio, Vitamina B6, Vitamina B12, Vitamina D3, Mentra" en el timeline antes de renderizar.
  ⚠ **La fórmula cambió el 2026-08-12**: salieron L-Teanina, Hesperidina, Fosfatidilserina y Zinc.
  El dict conserva los viejos porque el material YA GENERADO los dice.
  ⚠ `"mientras"→"mentra"` **solo en las piezas que nombran la marca**: en el c7 de R34 convirtió
  *«mientras tapás un ruido»* en *«Mentra tapás»*. Lo ambiguo (*«yo ni se»*→sé,
  *«no esperé vos»*→esperes) no se resuelve por diccionario: se parchea en el `timeline.json`
  entre el build y los subs.
- **Subs — UN CARTEL NUNCA CRUZA EL PUNTO:** si la oración cierra, el cartel termina ahí y la
  siguiente arranca aparte (nada de `ventilador anda` = fin de una oración + arranque de otra).
  Va en `subs.py`, junto con el pase que evita los carteles de **una sola palabra**. Memoria
  `subs-un-cartel-una-oracion`.

**SUBTÍTULO AL MEDIO — VIGENTE (Gonza vía Leandro 05-10):** el subtítulo va SIEMPRE en la banda del MEDIO del cuadro, en vertical. Excepción: que en esa banda esté la CABEZA o el CUELLO del que habla; entonces baja al espacio libre más cercano al medio, abajo del cuello. **Pisa** «persona centrada a su tamaño → sub ABAJO (piso y≈1460)» y la lectura del encuadre que mandaba los subs arriba o abajo según el aire. Sigue rigiendo: no tapar cabeza ni cuello del que habla; sobre una persona de B-ROLL no importa; una sola zona de lectura por tramo; en pantalla dividida, sobre la costura. Los ejemplos de Gonza: (1) médico de plano medio con bata, el sub en caja sobre el pecho a media altura; (2) 3D del oído arriba y la doctora en PIP abajo, el sub blanco en el centro. Los rehooks R72/R73 entregados el 05-10 quedan como están (copian la posición del winner). ⚠ Pendiente: pasar esto al DEFAULT del motor de subs (`sub_zonas` / `mv`), para que no dependa de que el modelo se acuerde. (Leandro (corrección de Gonza) 05-10: «el subtitulo siempre al medio · para futuro los subtitulos siempre van a ir al medio siempre y cuando no haya una cabeza/cuello en medio»)

**SUB AL MEDIO ⇒ TEXTO EN PANTALLA ARRIBA (Leandro 05-10, R69 ad3, ejemplo de Gonza).** Cuando el subtítulo va a la banda del medio, los carteles y textos en pantalla que ocupaban esa banda suben al espacio libre de ARRIBA: top ≥ 230 por el safe zone, sobre la cabeza. No se pisan con el sub; se verifica por cajas. Es la excepción a «UNA SOLA ZONA DE LECTURA por tramo»: el par sub-al-medio + texto-arriba es el que pidió Gonza. Medidas en R69 ad3: sub `mv` 1555 → 880 (renglón en y≈935-1016) y cartel `cy` 964 → 370 (y≈282-463). En R69 ad4 (a-roll): el cartel del prefijo al medio, `--y` 1203 → 876, caja 876-1043, centro 960. Trampas: en compose/PIP el cartel lo quema `marco_pip.py` dentro de `av_nosubs`, así que moverlo pide re-render desde `build`, no desde `subs`; con `cartel_auto: true`, `editar.py` recalcula y PISA el `--y` de `cartel_opts` (para fijarlo a mano, `cartel_auto: false`). (Leandro (corrección de Gonza, R69 ad3) 05-10: «en el ad3 cambiar de posición: el texto en pantalla que antes estaba en el medio debe ir arriba, y los subs que antes estaban arriba deben ir al medio»)

- ⛔⛔ **PANTALLA DIVIDIDA: la unión entre ambos encuadres SIEMPRE en DEGRADÉ/MERGE (Leandro 07-10, en mayúsculas: «LAS PANTALLAS DIVIDIDAS SIEMPRE CON EL CORTE ENTRE AMBOS ENCUADRES QUE SEA DEGRADADO/MERGE»)**. `split_aroll.py` (el que corre `editar.py` con `edit/split.json`) une ahora con una franja de `fundido` px (default 130, la receta de `split_founder.py` / memoria `split-cuerpo-merge-encuadre-subs`) centrada en la costura: el a-roll baja 65 px bajo la costura y el b-roll sube 65 px con alfa 0→255. Antes usaba `vstack` (corte recto) — medido en R4-MADRE ad4: salto de brillo entre filas 53-83 en y=1055; con degradé 7-20 y sin pico en la costura. `"fundido": 0` sólo si Leandro pide corte recto. Toda herramienta nueva de split arranca con degradé. ✅ **Muestra de 130 px APROBADA por Leandro (07-10: «DEGRADÉ APROBADO. TE RECUERDO QUE SIEMPRE EN PANTALLA DIVIDIDA»)** — es el valor fijo; gate `costura_degrade.py` en el cierre. (Leandro 07-10: «LAS PANTALLAS DIVIDIDAS SIEMPRE CON EL CORTE ENTRE AMBOS ENCUADRES QEU SEA DEGRADADO/MERGE»)

## Cajas de texto: esquinas semi-redondas (Leandro 05-10)

**Qué:** todo fondo/caja detrás de un texto (cartel con caja, cajas por palabra, subtítulo en caja, placas) lleva esquinas semi-redondas; nunca un rectángulo de 90°. **Origen:** R71-ad5 (G11), cajas naranjas por palabra de «Absorción sublingual…» a 0:07-0:10 salieron rectas porque `slideshow_sin_voz.py` usaba la caja nativa de ASS (`BorderStyle 3`), que no admite radio. **Cómo está resuelto:** `slideshow_sin_voz.py` dibuja la caja como figura ASS (`\p1`) de rectángulo redondeado en la capa 0 y el texto encima en la capa 1 (`caja_radio` = fracción del alto, default 0,28; `caja_pad`, `caja_color`, `caja_texto` igual que antes); `texto_pantalla.py` y `subs.py` ya redondeaban (`RADIO` 28). **Verificación sin mirar frames:** extraer un cuadro, máscara del color de la caja, componentes conexas y contar esquinas llenas del bbox (R71-ad5: antes 0-4 esquinas llenas por caja, después 0 en las 7). Quedó con caja recta y entregado antes del arreglo: R70-ad6 (T2 caja blanca) — se re-quema con `slideshow_sin_voz.py <pieza> --solo texto` si Leandro lo pide. (Leandro 05-10: «los fondos/cuadros de texto como en el segundo 0:07 deben tener siempre bordes semi-redondos, no deben ser rectos 90 grados. modifica el video y anota para futuro.»)

- ⛔ **CARD DE COMENTARIO (Leandro 06-10, FOUNDER R4)** — **CUÁNDO**: únicamente en el tramo donde la voz MENCIONA un comentario o algo dicho por otras personas (Leandro: «los comentarios unicamente cuando se mencione comentarios, dichos de personas, etc»): la pregunta que el video responde («¿Le puedo regalar…?», «me preguntan cuántos meses…»), «lo que más nos escriben…», «una clienta me dijo…», el testimonio leído. Nunca de adorno ni en tramos que no lo nombran. **CÓMO, dos formas y ninguna otra** (Leandro: «un unico comentario en primera plana full-ancho de pantalla (por máximo 3 segundos aprox), o uno o muchos comentarios arriba detrás de cabeza (en el espacio)»): (a) **PRIMER PLANO**: UNA sola card a todo el ancho (~92 %, margen 40 px), encima de todo, **≤ ~3 s**, y sale; (b) **ARRIBA, DETRÁS DE LA CABEZA**: una o varias cards en el espacio libre sobre la cabeza (top ≥ 230); con la persona RECORTADA (matte FOUNDER) va fondo → card → persona, así el pelo puede pasar por delante; sin recorte, la card termina antes del pelo. Nunca tapa la cara ni el subtítulo (regla del 17-09). Generar: `scripts/componer/make_cards_founder.py` (`make(outdir, cards=[{"msg","name","color","out"}])`, PNG 1080x1920; caja fija arriba, para el primer plano se overlayea con desplazamiento en y). Capturas reales del cliente: `aplicar_cards_reales.py`. El texto de la card = lo que la voz cita (verbatim del guión). (Leandro 06-10: «puedes poner un unico comentario en primera plana full-ancho de pantalla(por máximo 3 segundos aprox), o uno o muchos comentarios arriba detrás de cabeza(en el espacio) · pero los comentarios unicamente cuando se mencione comentarios, dichos de personas, etc»)

## Tramos por minipausa (Leandro 07-10, ugc-dinámico)

Leandro 07-10 (SUSC ad5): «los presets, b-rolls, uso de zooms, croma pip, cada uno rige dentro de un tramo limitado por una mini-pausa… para no saturar, es preferible que oraciones con 2 mini-pausas o más, 2 de sus tramos compartan algo, ya sea preset o subtítulo, mismo encuadre, o modalidad b-roll (no el mismo b-roll). Añade para ugc-dinámico». TRAMO = habla entre dos minipausas reales de la voz (≥ 50 ms / −20 dB en la onda, `scripts/verificar/pausas_audio.py`, no Whisper) o entre una minipausa y un corte de toma. Cada recurso (preset de texto, b-roll/cutaway, zoom, split, pantalla verde) EMPIEZA y TERMINA en un borde de tramo (±80 ms; el b-roll que cubre un corte sigue a `snap_broll_cortes`); puede cubrir varios tramos enteros. Oración de ≥ 3 tramos: ≥ 2 comparten tratamiento (el mismo preset sobre dos tramos, dos tramos sólo con subtítulo, el mismo modo de encuadre, o b-roll full en ambos con clips distintos). Ejemplos: «Si a vos también te bajó» | «no lo cortes» · «Armamos la suscripción» | «para que te llegue todos los meses» | «con envío gratis» (en ad5 el destacado «Todos los meses / ENVÍO GRATIS» cubre los dos últimos = comparten). Lo planifica `ugc_dinamico.py --plan` y lo verifica `tramos_minipausa.py` en el cierre. (Leandro 07-10: «los presets, b-rolls, uso de zooms, croma pip, cada uno rige dentro de un tramo limitado por una mini-pausa… para no saturar, oraciones con 2 mini-pausas o más, 2 de sus tramos compartan algo»)

Renglón de abajo en MAYÚSCULAS (Leandro 07-10: «el renglón de abajo de alguno de los presets con ese renglón de abajo, ese renglón DEBE SER EN MAYÚSCULA SIEMPRE»): todo preset de dos renglones (keyword_dos_niveles y los demás con bajada) lleva el de abajo en MAYÚSCULAS, con tildes («ENVÍO GRATIS»). Se suma a «enumeración en MAYÚSCULAS» del mismo día. Default de `ugc_dinamico.py`/`render_ugc.py` + gate en el cierre. (Leandro 07-10: «el renglón de abajo de alguno de los presets con ese renglón de abajo, ese renglón DEBE SER EN MAYÚSCULA SIEMPRE»)

«ENVÍO GRATIS» siempre en MAYÚSCULAS (Leandro 07-10: «ENVÍO GRATIS siempre en mayús. (ugc-dinamico)»; SUSC ad4 tenía «Todos los meses / envío gratis»): en ugc-dinámico, en cualquier preset o renglón, va «ENVÍO GRATIS» con tilde. Los scripts lo detectan sin importar tildes ni mayúsculas («envio gratis», «Envío gratis») y lo pasan a mayúsculas; el gate del cierre lo verifica. (Leandro 07-10: «ENVÍO GRATIS siempre en mayús. (ugc-dinamico)»)

Leandro 07-10, SUSC ad2: (1) «tenés la oportunidad de poner con un preset de palabra grande detrás de cabeza la palabra 'MENTRA' (ese preset siempre en dorado)» → `palabra_fantasma` (palabra grande detrás de la cabeza, persona recortada por delante) lleva SIEMPRE `"acento": "dorado"` (#E09C24); donde la voz dice «Mentra» se considera ponerlo con «MENTRA». (2) Preset «No lo elimina»: «el renglón de arriba no tiene animación y tiene mucha distancia de tiempo hasta que aparece el segundo renglón (además se ve raro porque el segundo renglón no dura nada, se va al instante el preset)» → en un preset de dos renglones el de arriba entra con la animación del preset, el 2.º entra pegado siguiendo la voz, y el gate de LECTURA se mide desde que el 2.º renglón está completo. (3) «en 0:21/0:22 apartaste la palabra 'bajo', lo quitaste del tramo, debes ponerlo en el mismo b-roll del tramo que pertenece con el caption abajo (y quitarlo del próximo)» → el b-roll de un tramo cubre hasta el fin de su última palabra y el subtítulo agrupa esa palabra con su tramo, nunca la pasa al cartel siguiente. (4) «GRATIS en dorado» en el CTA «ENVÍO / GRATIS». (Leandro 07-10: «tenés la oportunidad de poner con un preset de palabra grande detrás de cabeza la palabra 'MENTRA' (ese preset siempre en dorado)»)

Presets 20 % más grandes (Leandro 07-10: «de ahora en adelante los presets hazlos 20% más grandes»; elegido: sobre el ESTÁNDAR FIJO, no sobre lo que tenga cada video; desde la próxima pieza). Presets de texto de ugc-dinámico (los GDR: keyword_dos_niveles, palabra_fantasma, todos_repiten, atributos, enumeraciones…): ascendente del nivel normal = 49 × 1,2 ≈ 59 px; el nivel GRANDE escala igual (conserva su proporción); el bloque sigue ≤ 784 px (margen 148) y si no entra va en más renglones. Las piezas viejas sin `texto_estandar` ya estaban ~59 px: quedan iguales. No cambian: cartel del hook, placas, rótulos, slideshow, subtítulos. Constante `PRESETS_F = 1.2` en `scripts/comun/texto_estandar.py`, la usa `ugc_dinamico.py`. (Leandro 07-10: «de ahora en adelante los presets hazlos 20% más grandes (sobre el estándar fijo; desde la próxima pieza, no las correcciones en curso)»)

Presets y cortes (Leandro 07-10: «los presets no superan los cortes/recortes, jamás»): ningún preset de texto (destacado, GDR, enumeración, palabra grande, placa de ugc-dinámico) queda en pantalla a través de un corte entre tomas ni de un recorte interno de una toma (`removed` del job, cortes de `intentos_repetidos`, silencios recortados que producen salto de imagen). El preset vive entre dos cortes: su t0 ≥ el corte anterior y su t1 ≤ el corte siguiente. Si la lectura mínima no entra, se adelanta su entrada, se acorta el texto o se quita y queda el subtítulo; nunca se estira sobre el corte. Pisa el diseño de `cifra_cruza_cortes`, que ahora también termina antes del corte. Se suma a «ningún preset cruza un cambio de modo» (29-09). (Leandro 07-10: «los presets no superan los cortes/recortes, jamás.»)

«ENVÍO GRATIS» en DORADO (Leandro 07-10: «ENVIO GRATIS EN DORADO», sobre MADRE ad2 0:53 «2X1 / ENVÍO GRATIS»; antes, SUSC ad2: «GRATIS EN DORADO»): en cualquier preset, el renglón «ENVÍO GRATIS» va en mayúsculas y con el acento dorado (#E09C24). Junto con «palabra grande detrás de la cabeza = dorado», es el único texto de oferta que va dorado por regla. (Leandro 07-10: «ENVIO GRATIS EN DORADO»)

(08-10, Leandro) El cambio de un b-roll a OTRO b-roll comparte la regla de bordes: cae en una MINIPAUSA real o en un FIN DE ORACIÓN (punto) —o en un corte de toma—, nunca entre dos palabras dichas de corrido, igual que cuando el b-roll aparece o se va sobre la persona. Si el tramo entre dos bordes pasa de 3 s, no se cubre entero con b-roll (el tope de 3 s no habilita cortar entre palabras). Lo corta `scripts/banco/plan_broll.py` (BORDE_EN_VOZ, no declarable) y lo mide `scripts/verificar/tramos_minipausa.py`. Medido 07-10: R4-ANG A1 9 · A3 10 · A4 7 bordes en plena voz. (Leandro 08-10: «mini-pausa Y corte (un punto, fin de oración). pensaba que pensabas que compartían. pues si lo hacen»)

## Estilo de subtítulo «palabra» (Leandro 07-10)

Leandro 07-10: «otro estilo de subtítulo: es como el estándar, únicamente que sólo aparece 1 sola palabra a la vez, en seco (no aparición) (o 2 en caso de que sean 2 palabras con 3 letras o menos)». Estilo `palabra`: look idéntico a `montserrat2` (fuente, tamaño, tracking, silueta, posición, zonas); un cartel por palabra, de su inicio al inicio de la siguiente (en una pausa > ~0,35 s sale al fin de la palabra); dos palabras seguidas con ≤ 3 letras cada una comparten cartel; nunca cruza punto ni coma; entrada y salida secas. Se pide con `"estilo": "palabra"` en `_edicion.json` — ⛔ **también se llama `single` o `1palabra`** (Leandro 07-10 noche: «ponle nombre 'single', también le podemos llamar '1palabra'»; alias en `editar.py` `ALIAS_ESTILO` y `subs.py` `ALIAS`, los tres nombres valen). Primera pieza: FOUNDER R4-ANG ad1 variante «single» (sub `single` + b-roll full, nada más; entregable `…-ad1-single.mp4`). No reemplaza al estándar: va cuando Leandro lo pida. (Leandro 07-10: «añadir otro estilo de subtitulo: es como el estándar, únicamente que solo aparece 1 sola palabra a la vez, en seco (no aparición) (o 2 en caso de que sean 2 palabras con 3 letras o menos)»)
