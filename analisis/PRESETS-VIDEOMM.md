# PRESETS DE TEXTO — sacados de `videomm.mp4` (28-09)

> Leandro 28-09: *«Armá presets de subtítulos/textos (con sus animaciones). Los presets serían cada conjunto
> de cada plano»* — para usarlos en momentos parecidos del guión de otros videos.
> Medición de la referencia: `analisis/REF-videomm-PLANO-A-PLANO.md` (fichas P1-P36 + «Posición por palabra»).
> Código: `scripts/presets/presets_texto.py` · parámetros medidos (con su plano de origen): `presets_texto.json`
> · muestras: `muestra_presets.py` → `Downloads/MUESTRA PRESETS/<preset>.mp4` · verificación: `verificar_presets.py`.
> **Inserts** (cards, capturas, pantallas, texto detrás del sujeto): ver `PRESETS-VIDEOMM-INSERTS.md` (otro catálogo).

## ⭐ CATÁLOGO 29-09 — GDR · ESPACIO · familias (manda sobre todo lo de abajo; lo de abajo es la medición de la ref)

Leandro 29-09, sobre el reel `MUESTRA PRESETS/_TODOS-los-presets.mp4`. Numeración del reel: 1 hook_pregunta_apilada
· 2 coro_acumulado · 3 todos_repiten · 4 keyword_dos_niveles · 5 nombre_producto · 6-7 enumeracion_items (+sfx) ·
8 dos_carteles_escalonados · 9-10 palabra_fantasma (+opacidades) · 11 atributos · 12 cifra_cruza_cortes ·
13 lista_apilada · 14 cta_carteles · 15 cascada · 16 captura · 17 typewriter · 18-19 texto_detras_sujeto.
Datos en `presets_texto.json` → `"catalogo"` (lo lee `ugc_dinamico.py`).

### Reglas vigentes (lo que decidió Leandro el 29-09; lo que está más abajo, de 28-09, es la medición de la ref)
- **GDR 1 = el estándar, la linealidad** (todos_repiten; hook_pregunta_apilada cuando el cartel tiene > 5 palabras):
  se repite cuanto haga falta y va **SIEMPRE EN EL MISMO ESPACIO** (*«no queremos que la persona vea a mil lugares
  distintos»*).
- **GDR 2 y 3 = oportunidades:** en toda ventana de 8 s, **≤ 2 presets DISTINTOS** de oportunidad y **≥ 1**
  (*«2 presets DISTINTOS cada 8 segundos (cada uno puede tener el mismo preset consecutivo o A-B-A)»*). Repetir vale.
  La base no cuenta. GDR 3 (coro) corta la monotonía y da énfasis a su oración o a la que sigue.
- **Enumeraciones OBLIGATORIAS** («Señal uno», «Razón dos», «la primera señal»): cada rótulo en su propio cartel
  («Señal» chico + «1» GRANDE) con **el mismo GDR 2 en todo el video** (entre videos varía); cuentan en la frecuencia.
- **Lectura mínima** (*«MEGA IMPORTANTE»*): renglón ≥ max(0,5 s, letras/20), cartel ≥ max(0,8 s, letras/20). Un
  **conjunto** es lo que está junto en pantalla; entre conjuntos consecutivos **no se atrasa** nada: si la voz va más
  rápido, faltar ≤ 0,1 s es aviso.
- **Renglones:** dos niveles con GRANDE → máx. 2 a la vez; todo chico → 3; hook → 3. Más → se parte el cartel.
  Notación de Leandro: `'Todas esas señales' - 'Tienen la - MISMA RAÍZ'` = guión afuera de comillas → cartel
  siguiente; adentro → cambio de renglón.
- **Subtítulo:** nunca de otro estilo. Con presets, `subs.py` usa `presets` (Montserrat SemiBold, sin tracking),
  misma posición/movimiento/karaoke que el estándar, **a la altura del renglón chico de la base** (`"mv"` por pieza).
- **Contraste:** uno solo para sub y presets, **según el umbral texto-fondo**: `qa_contraste_render` elige por
  pieza el primer peldaño (0,25 · 0,40 · 0,60 · 0,80 · 1,00) que pasa 4,5:1 + uno (`"silueta_fuerza"`; sin medir 0,80).
- **Color:** ⛔ **03-10: BLANCO, sin amarillo** (Leandro: «no les pongas amarillo. el estándar es sin el amarillo»; el
  acento era el amarillo del karaoke #FFFF00 en keyword/enumeración/dos_carteles y «a veces» en la base: ahora sólo
  con `"acento": "amarillo"` en el spec o `"amarillo": true` en la pieza). El dorado queda definido y sin uso.
- **Cara:** nunca un texto sólo encima de la cara; con permiso «centro», centrado aunque la toque (detrás).

### Dónde va (ubicación)
- **EL ESPACIO** (default): **arriba de la cabeza o abajo del cuello** del avatar, sin tocar ninguno de los dos.
- **Nunca en el espacio** (fijo, «lo rompe»): lista_apilada, cascada_comentarios, captura_temario,
  pantallas_typewriter, en su posición de la referencia y superpuestos.
- **Superpuesto** (no busca el espacio): coro_acumulado.
- Permiso **detrás de la cabeza**: el texto puede ir a la altura de la cabeza, DETRÁS de la persona (se compone con
  la máscara: `scripts/presets/detras_cabeza.py`). Permiso **centro**: puede ir en el centro absoluto del cuadro.

### Tabla
| # reel | preset | familia | GDR | ubicación | permisos | estado |
|---|---|---|---|---|---|---|
| 1 | `hook_pregunta_apilada` | dos niveles | 1 | espacio (fijo de la base) | — | vigente (re-aprobado; el 28-09 estaba excluido) |
| 3 | `todos_repiten` | dos niveles | 1 | espacio (fijo de la base) | — | vigente · **la base** |
| 4 | `keyword_dos_niveles` | dos niveles | 2 | espacio | — | vigente — la base con acento (GRANDE amarilla, Anton) |
| 11 | `atributos` | dos niveles | 2 | espacio | detrás | vigente |
| 9-10 | `palabra_fantasma` | dos niveles | 2 | espacio | detrás | sin fantasma: la GRANDE SUBE 30 px con fade de todo el texto a la vez (200 ms) |
| 12 | `cifra_cruza_cortes` | grande + chico | 2 | espacio | detrás | vigente |
| 8 | `dos_carteles_escalonados` | grande + chico | 2 | espacio | detrás · centro | vigente |
| 6-7 | `enumeracion_items` (+sfx opcional) | palabra sola | 2 | espacio | detrás · centro | vigente |
| 5 | `nombre_producto` | palabra sola (escalera) | 2 | espacio | — | vigente, blanco (sin acento) |
| 18 | `texto_detras_sujeto` («MENTRA») | palabra sola | 2 | detrás (siempre) | — | **UNA palabra fuerte** de la oración, plantilla de texto |
| 2 | `coro_acumulado` | lateral | 3 | superpuesto | superposición | vigente (ya no exige varias caras) |
| 13 | `lista_apilada` | lateral | 2 | fijo | — | «está PERFECTA» (base 295, dentro del safe zone) |
| 15-17 | cascada · captura · typewriter | inserts | — | fijo | — | «así están perfectos» |
| 14 | `cta_carteles` | — | — | — | — | **RETIRADO** («no tiene nada, son solo subtítulos») |
| 19 | `texto_detras_sujeto` frase («UN CURSO DE IA») | — | — | — | — | **RETIRADO** («no tiene nada que ver ni tiene animación») |

### Familias (misma composición de texto, sin contar la animación) — el abanico
**A · DOS NIVELES** — renglón CHICO (Montserrat SemiBold, blanco, 60 px de mayúscula) arriba + GRANDE (Anton/Bebas,
144 px) abajo, centrados. Presets: hook_pregunta_apilada (hasta 2 chicos + GRANDE), todos_repiten, keyword_dos_niveles,
atributos, palabra_fantasma.
- Palabras: chico 1-5 · GRANDE 1-2 (la palabra clave, peso ≥ 3; sin clave va todo chico) · total ≤ 34 letras, ideal ≤ 20.
- Entradas: chico = fade 83-100 ms (op. 35-60 %), sin movimiento; o sube 8-13 px (hook). GRANDE = fade 42-83 ms + sube
  6-10 px en 125-290 ms (todos_repiten/keyword/atributos) · **sube 20 px + fade 0→100 % de todo el texto a la vez, 200 ms** (palabra_fantasma; Leandro 29-09: «se MUEVE de
  abajo hacia arriba… la opacidad integralmente en el texto, no de arriba hacia abajo» — el revelado con recorte se descartó).
  Salida: ninguna, el par siguiente lo reemplaza. atributos = SERIE de pares que se reemplazan.
- Color: blanco (GDR 1) · amarillo (keyword, GDR 2).
- Cuándo: GDR 1 = todo lo que no es un momento especial (hook incluido, CTA incluido). GDR 2 = mecanismo con palabra
  clave (keyword) · datos de oferta / atributos seguidos (atributos) · contraste, lo que se deja atrás (palabra_fantasma)
  · y como rompe-monotonía rotando.

**B · GRANDE + chico** — bloque GRANDE (1-2 renglones) con chico debajo o chicos antes. Presets: cifra_cruza_cortes
(número + 1-2 palabras chicas), dos_carteles_escalonados (chicos de 1-3 palabras + 2 GRANDES: la clave y su cola).
- Entradas: GRANDE fade + sube 9 px (cifra) o 22 px en 250 ms (dos_carteles, la 2ª 0,33 s después); chico de golpe.
- Cuándo: número real (cifra) · planteo → remate «lo mejor…» (dos_carteles).

**C · PALABRA SOLA** — una palabra/ítem GRANDE por vez. Presets: enumeracion_items (2-4 ítems de 1-3 palabras que se
reemplazan, pop opcional), nombre_producto (1-3 palabras en escalera, blanca), texto_detras_sujeto (UNA palabra detrás
de la persona).
- Entradas: fade 125 ms + sube 12 px (ítems) · fade 250 ms sin movimiento (escalera) · fade 83 ms + sube 4 px (detrás).
- Cuándo: 3 ítems (nunca los activos) · el nombre del producto · la palabra fuerte de la oración (detrás).

**D · LATERALES** — fuera del centro. coro_acumulado (grupos de 2 palabras en zig-zag que se acumulan, pop de escala
85→100 % en 42 ms; GDR 3: «no sos el único», advertencias «si no se…», «no da tregua») · lista_apilada (ítems a la
izquierda arriba que se acumulan, de golpe).

**E · INSERTS** — cascada_comentarios, captura_temario, pantallas_typewriter: sin cambios (`PRESETS-VIDEOMM-INSERTS.md`).

### Cómo lo aplica `ugc_dinamico.py` (29-09)
1. **Espacio de la base:** abajo del cuello (el cuello MÁS BAJO de la pieza + 30 px, sin cuadros de gesto) si entra
   un bloque de 300 px antes del borde del safe zone (1460); si no, arriba de la cabeza. Todo GDR 1 apoya ahí su
   borde (±30 px). Bloque que no entra → versión todo chico, o se parte el cartel.
2. **Frecuencia:** ventana de 8 s con ≤ 2 oportunidades distintas y ≥ 1; a los 5,5 s sin oportunidad se fuerza una
   (rotando keyword · atributos · palabra_fantasma · dos_carteles). Enumeraciones reservadas antes que el resto.
   GDR 3: máx. 2 por pieza, 15 s entre sí. *(5,5 s y los topes del GDR 3 son derivados: `catalogo.frecuencia`.)*
3. **Espacio de los GDR 2:** la altura libre de cabeza y cuello más cercana a la base; «centro»: primero el centro
   (detrás si toca a la persona); «detrás»: si no hay espacio. Detrás vale si la persona tapa ≤ 30 % del texto.
4. **Lectura:** el renglón corto entra antes dentro de su conjunto; el reparto evita carteles que no llegan; el
   resumen saca SÓLO relleno (sacar palabras de contenido rompe el sentido: «Fondo y RECUPERAN»). En pausas y al
   final el cartel se queda hasta 0,8 s. *20 letras/s es derivado (17/s = subtítulos sin audio; la voz de R65/ad6 va
   a ~18-19).* La opción `extiende_s`/`retraso_s` existe en el motor y NO se usa (conjuntos consecutivos no se atrasan).
5. **Gate** (`--verificar`, en `editar.py`): GDR 1 fuera de su espacio · preset de espacio tocando cabeza/cuello ·
   detrás > 30 % tapado · > 2 oportunidades distintas o ninguna en 8 s · enumeración partida o con presets distintos ·
   renglones · lectura (> 0,1 s). Avisos: lectura ≤ 0,1 s, palabra sola achicada, preset retirado en un job viejo.
6. **Contraste:** `qa_contraste_render` corre en `editar.py` también en ugc-dinámico y dice qué `"silueta_fuerza"`
   fijar en el job.

Prueba sobre una COPIA de R65/ad6 (29-09): **verde** · 7 presets · base ×48 · rótulos «Señal 1-4» con atributos ·
subtítulo en mv 685 · halo 80 % (8,7:1) · 3 avisos de lectura (voz rápida, 0,08 s).

## Reglas comunes (decisiones de Leandro + lo medido)
- En el tramo de un preset su texto **REEMPLAZA** al subtítulo normal; afuera sigue el normal. El cartel normal
  anterior se corta en el cuadro en que aparece el primer texto del preset (cifra, lista y CTA se adelantan a la voz).
- **Fuentes** (elegidas por ajuste ancho/alto medido, error medio contra las palabras de la referencia):
  GRANDE = **Anton** (9 de 11 grupos: CURSO 2,1 %, +3000 1,0 %, ONLINE 2,3 %) · **Bebas Neue** en `todos_repiten`
  (MISMO 6,8 % vs 13,7 %) y `nombre_producto` (MODO 7,6 % vs 11,3 %) · CHICO = **Montserrat SemiBold**.
- **Acento** `"acento": "dorado" | "blanco"` pinta los renglones GRANDES (dorado = #E09C24, medido en P9).
  Default dorado donde la referencia es dorada (`keyword_dos_niveles`, `nombre_producto`, `enumeracion_items`,
  `dos_carteles_escalonados`), blanco en el resto. Los chicos van siempre blancos.
- **Anclaje**: cada renglón entra ENTERO, anclado a su PRIMERA palabra (offset medido por preset, mediana global +0,02 s);
  cifras, listas y CTA se adelantan; la palabra fantasma pasa a blanco DESPUÉS de decirse.
- **Sin animación de salida**: todo sale de golpe al final del tramo (en la referencia, con el corte). Fin = inicio de
  la palabra siguiente al tramo (si está a <1 s) o 0,35 s después de la última.
- Posiciones: px medidos a 720×1280, escalados ×1,5 a 1080×1920. Halo oscuro suave (`bord 3 · blur 6 · 55 %`, «sombra
  oscura» de la hoja de P1, no medido en px).
- **Cómo se pide** (en `edit/job.json` de la pieza):
  ```json
  "presets": [{"preset": "keyword_dos_niveles", "desde": "por fin", "hasta": "inteligencia artificial",
               "textos": ["Por fin", "UN CURSO DE IA"], "acento": "dorado"}]
  ```
  `desde`/`hasta` = primeras/últimas palabras del tramo como las dice el timeline (sin importar tildes/puntuación).
  `textos` es opcional: cada string es un renglón; **con minúsculas = CHICO, todo MAYÚSCULAS/dígitos = GRANDE**;
  cada renglón se ancla a la primera palabra dicha que coincide con la suya. Sin `textos`, el preset arma sus renglones
  solo (regla de cada uno, abajo) — conviene pasarlos: la referencia abrevia («ESTE CURSO DE IA?»).

**Cómo leer la verificación**: medido sobre el render quemado con `subs.py` real, con el método de la referencia
(cuadros a 720×1280, diferencia contra el mismo cuadro sin texto >40, máscara blanca/dorada). «Δ» = aparece (≥50 % de
sus píxeles) − inicio de su palabra. La referencia va a 23,976 fps y nuestras piezas a 30: 1 cuadro = 42 vs 33 ms, y
el primer cuadro visible cae en otra fase → **la entrada medida sale 0,01-0,05 s más tarde que la planeada** (un cuadro)
y **la subida medida sale menor que la programada**: el ease-out hace la mayor parte del recorrido en los primeros
cuadros, cuando el texto todavía es transparente y la máscara blanca no lo ve (el `\move` del master.ass sí recorre los
px medidos). «op» = opacidad efectiva del 1er cuadro (Σ|ΔRGB| / Σ del renglón quieto).

---

## 1 · `hook_pregunta_apilada`
- **Origen**: P1 · «¿Por qué tanta gente / está haciendo / ESTE CURSO DE IA?».
- **Momento del guión**: HOOK en pregunta o frase de curiosidad que remata en el TEMA (el remate grande = la palabra que define de qué va).
- **Qué hace**: renglones chicos apilados + remate GRANDE abajo; cada renglón entra con su palabra (+0,23 s), fade 2 cuadros
  desde 55 % y sube 13 / 8 / 10 px en ~170 ms ease-out; se acumulan y quedan hasta el final. Pila anclada abajo: el grande
  siempre con base en y875 (68 %), el chico anterior 102 px arriba, los otros de a 67. Centrado, grande ≤87 % del ancho.
- **Automático**: último ~35 % de las palabras (≤4) = grande; el resto en 1-2 renglones chicos.
- **Job**: `{"preset": "hook_pregunta_apilada", "desde": "por qué", "hasta": "artificial?", "textos": ["¿Por qué tanta gente", "está haciendo", "ESTE CURSO DE IA?"]}`

| parámetro | referencia (P1) | nuestro render (muestra) |
|---|---|---|
| entra vs 1ª palabra | +0,21 / +0,25 / +0,23 | +0,27 / +0,27 / +0,26 |
| sube (px @720) | 13 / 8 / 10 | 13 / 9 / 6 |
| 1er cuadro chico | ~55 % px | op 58 % / 56 % |
| alto mayúscula | 38 / 34 / 75 | 39 / 36 / 69 (el grande achicado para caber en 87 %) |
| línea de base | 706 / 773 / 875 | 705 / 772 / 874 |

## 2 · `coro_acumulado`
- **Origen**: P2-P5 · «Y YO» «NO SOY» «LA ÚNICA» «QUE LO DICE» (cada palabra la dice otra cara).
- **Momento**: prueba social en coro, frase corta partida entre varias caras/tomas («no soy la única», «miles lo dicen»).
- **Qué hace**: grupos de 2 palabras en MAYÚSCULAS en zig-zag (arriba-izq → arriba-der → medio-izq → medio-der; desde el
  5º se repite 90 px más abajo), pop de 2 cuadros 85→100 % desde el centro, se ACUMULAN y sobreviven a los cortes de plano.
- **Automático**: grupos de 2 palabras por segmento (coma), el sobrante de 1 se pega al anterior.
- **Job**: `{"preset": "coro_acumulado", "desde": "y yo", "hasta": "lo dice."}`

| parámetro | referencia | nuestro render |
|---|---|---|
| entra vs 1ª palabra | +0,08 / −0,03 / +0,02 / −0,02 (mediana 0,00) | +0,03 / +0,01 / +0,03 |
| pop (ancho 1er cuadro) | 85-86 % | 88-97 % (nuestro 1er cuadro cae a 33 ms de 42) |
| desplazamiento | ninguno | 0 px |
| posición | izq x70/x63 · der x668/x664 · bases 285/355/701 | izq x72/x65 · der x665 · bases 284/354/699 |
| alto mayúscula | 60 / 72 / 70 | 45* / 71 / 68 (*«SI NO» sobre pared clara: la máscara pierde letras, no el render) |

## 3 · `todos_repiten`
- **Origen**: P7 · «Todos repiten / LO MISMO».
- **Momento**: remate de un bloque de prueba social o conclusión corta («todos dicen lo mismo», «la misma raíz»).
- **Qué hace**: frase chica (entra en 2-3 cuadros) + remate GRANDE Bebas debajo (sube 8 px en 170 ms, 1er cuadro 59 %).
- **Automático**: últimas 2 palabras = grande. (El FLASH blanco de salida de P7 es de video: no está en este preset.)
- **Job**: `{"preset": "todos_repiten", "desde": "todos repiten", "hasta": "lo mismo.", "textos": ["Todos repiten", "LO MISMO"]}`

| parámetro | referencia | nuestro render |
|---|---|---|
| entra chico / grande | +0,12 / −0,05 | +0,17 / −0,03 |
| sube grande | 8 px | 7 px |
| 1er cuadro grande | 59 % | op 77 % |
| alto / base grande | 96 / 875 | 89 / 874 (achicado al 80 % del ancho) |

## 4 · `keyword_dos_niveles`
- **Origen**: P8-P13 · «Por fin / UN CURSO DE IA» · «Que te enseña / COSAS REALES» · «Y FÁCILES».
- **Momento**: presentar el producto o un beneficio: frase chica + la KEYWORD que se vende, en dorado.
- **Qué hace**: chico ARRIBA (base y246, de golpe) + keyword GRANDE dorada debajo (base y340), fade 83 ms desde 79 %,
  sube 6 px. Varios pares seguidos se reemplazan (P11→P12→P13). **Sin** el «detrás del sujeto» (eso es del otro catálogo).
- **Automático**: por segmento (coma), últimas 3 palabras = keyword.
- **Job**: `{"preset": "keyword_dos_niveles", "desde": "que te enseña", "hasta": "de aplicar.", "textos": ["Que te enseña", "COSAS REALES", "de aplicar", "Y FÁCILES"]}`

| parámetro | referencia | nuestro render |
|---|---|---|
| entra chico / keyword | +0,16 / +0,12…+0,21 (mediana 0,15) | +0,17 / +0,17 |
| fade keyword | 2 cuadros, nivel 79 %→100 % | op 85 % en el 1er cuadro, pleno al 2º |
| sube | 4 / 6 / 12 px (P9/P13/P17) | 5 px (programado 6) |
| alto / base | 72 / 340 | 61 / 339 (achicado al 80 % del ancho) |

## 5 · `nombre_producto`
- **Origen**: P14 · «MODO MÁQUINA» dorado a todo el ancho.
- **Momento**: el NOMBRE del producto/marca («se llama…», «Mentra…»). El tramo debería ser sólo el nombre (o pasar `textos`).
- **Qué hace**: palabra por palabra en ESCALERA (cada una 72 px más abajo y a la derecha, bloque ≤89 % del ancho),
  fade 250 ms desde 70 %. La 1ª entra +0,02 s de su palabra; cada siguiente = max(anterior + 0,167 s, su palabra − 0,21 s).
  (El zoom-out de entrada de 2 cuadros de P14 es de video: no está acá.)
- **Job**: `{"preset": "nombre_producto", "desde": "mentra", "hasta": "mentra", "textos": ["MENTRA", "LABS"]}`

| parámetro | referencia | nuestro render |
|---|---|---|
| entra 1ª / 2ª palabra | +0,02 / −0,21 | +0,03 / −0,19 / −0,18 |
| fade | 128→184 (70 %→100 %) en ~250 ms | op 72-77 % al 1er cuadro; 90 % a los 100-133 ms (ease-out) |
| escalón | 72 px | 72 / 72 px |
| alto mayúscula | 96 (2 palabras) | 50 (3 palabras en la muestra, achicado al 89 %) |

## 6 · `enumeracion_items`
- **Origen**: P16-P19 · «contenido con IA» + «PARA TUS REDES» «TUS CLIENTES» «TU MARCA» (un plano por ítem).
- **Momento**: enumeración de 2-4 destinos/beneficios/síntomas, idealmente con un plano por ítem.
- **Qué hace**: (intro chica opcional) + un ítem GRANDE dorado por vez en el centro (base y670), cada uno reemplaza al
  anterior; fade 125 ms desde 30 %, sube 12 px, +0,17 s de su 1ª palabra.
- **Automático**: segmentos por coma y antes de «y/o» (la conjunción se cae); si el 1º tiene >3 palabras, lo anterior a
  las últimas 3 es la intro chica.
- **Job**: `{"preset": "enumeracion_items", "desde": "el insomnio", "hasta": "el aislamiento."}`

| parámetro | referencia | nuestro render |
|---|---|---|
| entra vs 1ª palabra del ítem | +0,24 / +0,17 / −0,08 (mediana +0,17) | +0,20 / +0,20 / +0,21 |
| 1er cuadro | 14 % px → 86 % → pleno (3 cuadros) | op 35-60 %, 90 % a 67-100 ms |
| sube | 12 px | 8 / 8 / 7 px (programado 12) |
| alto / base | 60 / 670 | 59 / 669 |
| intro chica | y 78-84 % (no confirmado) | **y 75 % (base 1450, la del subtítulo de la casa)** para no salir del safe zone IG |

- ⛔ **28-09 — SFX de pop OPCIONAL** (Leandro: «sí y también no») → `"sfx": true` en el preset del job (default
  `false`). Vale en cualquier preset con palabra grande (roles `item`, `grande`, `palabra`, `grupo`, `renglon1/2`,
  `cifra` — nunca el chico ni la fantasma); en la ref está CONFIRMADO acá (P16-P19: agudo +25,7/+24,7/+17,1 dB a
  +0,12 s de cada corte = con cada palabra) y es probable en `keyword_dos_niveles` (P11-P13) y `coro_acumulado` (P2-P5).
  - **Cadena:** `subs.py` → `presets_texto.exportar_sfx()` deja `edit/presets_sfx.json` (t0 de cada palabra) →
    **`python scripts/presets/sfx_presets.py <edit> [--medir-video]`** pone el pop con su ATAQUE (50 % del pico) en el
    CUADRO donde aparece la palabra y re-muxea (video copiado, sólo cambia el audio, como `remusica.py`). Correrlo
    después de `subs` y antes del resto (`editar.py … --desde subs` lo pisa: volver a correrlo). Idempotente (parte de
    `edit/_presets/final.sin_sfx.mp4`).
  - **Por qué re-mux y no el build:** los tiempos existen recién en subs; meterlo en av_nosubs obligaría a re-quemar.
    La memoria «sfx-post-master-no-entra» (un click al nivel de la voz no entra en un master a pico 0,84) no aplica
    porque el pop es SUTIL: **pico del pop = pico de la voz (±0,25 s) − 10 dB** (`comun.sfx.db_bajo_voz`), y si la
    suma pasara 0,95 se baja el POP, nunca la voz. Nivel por PICO en ventana corta, nunca RMS.
  - **Sonido:** `SONIDOS/` no tiene un pop (`click.WAV` es el del b-roll) → pop sintetizado (seno 1100→380 Hz, 55 ms,
    ataque 2 ms); `comun.sfx.archivo` acepta un .WAV (se alinea por su ataque).
  - **Muestra:** `MUESTRA PRESETS/enumeracion_items_sfx.mp4`. Medido sobre lo entregado:

| palabra | cuadro de aparición plan | cuadro visto en el VIDEO | ataque del pop (audio salida − base) | Δ | pop vs voz (pico) plan → medido |
|---|---|---|---|---|---|
| EL INSOMNIO | 60 | 60 | 2,000 s = cuadro 60 | 0 | −10,0 → −10,1 dB |
| LA ANSIEDAD | 81 | 81 | 2,700 s = cuadro 81 | 0 | −10,0 → −10,0 dB |
| EL AISLAMIENTO | 100 | 100 | 3,333 s = cuadro 100 | 0 | −10,0 → −10,0 dB |

  Pico del entregable −3,9 dBFS con y sin pops (no tuvo que bajar ninguno por techo).

## 7 · `dos_carteles_escalonados`
- **Origen**: P20-P21 · «Y lo mejor» «es que» + «CUIDA» / «TU BOLSILLO».
- **Momento**: el beneficio fuerte anunciado («lo mejor es que…», «hoy va 2x1 con envío gratis»).
- **Qué hace**: carteles chicos que se reemplazan (de golpe, −0,11 s) → «CUIDA» GRANDE (base y600, fade 170 ms desde 10 %,
  sube 22 px en 250 ms) y el 2º renglón debajo (base y744) con su palabra (+0,10) y nunca antes de 8 cuadros (0,334 s).
  (El punch-in de 121 % de P20 es de video.)
- **Automático**: últimas 2 palabras = renglón 2, la anterior = renglón 1, el resto carteles chicos de ≤3 palabras
  (conviene pasar `textos`).
- **Job**: `{"preset": "dos_carteles_escalonados", "desde": "y lo mejor", "hasta": "tu bolsillo,", "textos": ["Y lo mejor", "es que", "CUIDA", "TU BOLSILLO"]}`

| parámetro | referencia | nuestro render |
|---|---|---|
| entra chico / r1 / r2 | −0,14…−0,08 / +0,09 / +0,10 y +8 cuadros | −0,10 / +0,13 / +0,17 |
| 1er cuadro r1 | 10 % px | op 16 % |
| sube | 22 px en 6 cuadros | 16 / 11 px (programado 22) |
| alto / base | 120 / 600 · 120 / 744 | 119 / 599 · 79 / 743 (r2 largo: achicado al 85 %) |

## 8 · `palabra_fantasma`
- **Origen**: P26-P27 · «Olvidate de pagar / CRÉDITOS» · «o suscripciones / CARÍSIMAS».
- **Momento**: lo NEGATIVO que el producto evita (objeción, dolor, gasto): la palabra se «enciende» al decirse, pero en
  blanco apagado, no en dorado (positivo brilla, negativo se desvanece).
- **Qué hace**: pares chico + GRANDE; el grande entra con el chico **semitransparente (35 %)** y pasa a blanco pleno en
  170 ms justo después de decirse; queda blanco hasta que el par siguiente lo reemplaza.
- **Automático**: por segmento, la última palabra = grande.
- **Job**: `{"preset": "palabra_fantasma", "desde": "olvidate de", "hasta": "carísimas.", "textos": ["Olvidate de pagar", "CRÉDITOS", "o suscripciones", "CARÍSIMAS"]}`

| parámetro | referencia | nuestro render |
|---|---|---|
| paso a blanco pleno vs su palabra (máscara estricta) | +0,08 / +0,11 / +0,20 (mediana +0,11) | +0,13 / +0,13 |
| entra chico | +0,13 / +0,27 | +0,17 / +0,19 |
| opacidad «fantasma» | **no confirmada** («gris claro semitransparente») | 35 % (medido op 26 % antes de encenderse) |
| alto / base grande | 96 / 875 | 95 / 874 |

- ⛔ **28-09 — opacidad para ELEGIR.** Leandro no entendió «35 %» en abstracto y pidió verlo → muestra
  **`MUESTRA PRESETS/palabra_fantasma_opacidades.mp4`** (22,9 s): la misma frase 3 veces con la palabra grande al
  **20 %, 35 % y 55 %** antes de decirse, rótulo chico arriba en cada tramo («20 %» · «35 %» · «55 %», Montserrat
  SemiBold 52 px, y72-145) y el paso a blanco igual que el preset. Medido (Σ|ΔRGB| fantasma / blanco pleno, en la caja
  de la palabra): **20 → 20 %, 35 → 35 %, 55 → 55 %** en PASTILLAS y DIGESTIÓN. Por aplicación: `"fantasma_op": 0.20`.
  **El default sigue 0,35 hasta que Leandro elija.**
- ⚠ La muestra de opacidades NO usa la frase de `palabra_fantasma.mp4`: ahí el chico es UNA palabra («Perder» →
  CONCENTRACIÓN) y la fantasma queda **0,09 s / 0,15 s (3-5 cuadros)** antes de pasar a blanco — la opacidad no se
  llega a ver (probablemente por eso «35 %» no se entendía). En la ref la fantasma vive ~0,8 s (entra con «Olvidate de
  pagar», *créditos* en 24,36). Usa su análogo: «A diferencia de las / PASTILLAS · lo sublingual no se pierde en la /
  DIGESTIÓN» → fantasma **0,88 s y 1,59 s** a la vista. Regla práctica: el preset luce con un chico de ≥3 palabras.

## 9 · `atributos`
- **Origen**: P28-P31 · «El curso es / ONLINE» · «con acceso / PERMANENTE» · «Se actualiza / SIN COSTO».
- **Momento**: características de la oferta dichas rápido, una por plano (online, sin costo, envío gratis, garantía).
- **Qué hace**: pares chico (base y751) + dato GRANDE blanco (base y875) que entra con su palabra (+0,06), 1er cuadro 64 %,
  sube 6 px en ~290 ms. Cada par reemplaza al anterior. (La referencia hace «PERMANENTE» como fantasma: para eso,
  `palabra_fantasma`.)
- **Automático**: por segmento, «y» inicial afuera; grande = última palabra, o las 2 últimas si la penúltima es
  sin/con/de/a/en/por/para («SIN COSTO»).
- **Job**: `{"preset": "atributos", "desde": "el curso", "hasta": "sin costo", "acento": "blanco"}`

| parámetro | referencia | nuestro render |
|---|---|---|
| entra chico / grande | +0,09…+0,11 / +0,00…+0,12 | +0,10 / +0,07…+0,09 |
| 1er cuadro grande | 64 % px | op 67-92 % |
| sube | 6 px | 5 / 6 px |
| alto / base | 96 / 875 | 95 / 874 |

## 10 · `cifra_cruza_cortes`
- **Origen**: P32-P34 · «+3000» + «alumnos», quieto mientras cambian 2 caras.
- **Momento**: la prueba social CUANTITATIVA («más de 5.000 personas»).
- **Qué hace**: la cifra GRANDE entra **0,45 s ANTES** de decirse (para que el ojo la lea cuando llega el oído), 1er
  cuadro 17 %, sube 9 px en 210 ms, queda fija aunque haya cortes; la palabra chica se suma debajo 0,21 s antes de decirse.
- **Automático**: busca el número (dígitos o «cinco mil»), antepone «+» si viene «más de», y toma la palabra siguiente.
- **Job**: `{"preset": "cifra_cruza_cortes", "desde": "más de", "hasta": "personas."}`

| parámetro | referencia | nuestro render |
|---|---|---|
| entra cifra / chico | −0,47 (−0,43 ficha) / −0,19…−0,23 | −0,40 / −0,16 |
| 1er cuadro cifra | 17 % px → 94 % → pleno | op 43 %, 90 % a 67 ms |
| sube | 9 / 7 px | 5 / 3 px (programado 9 / 7) |
| alto / base cifra | 96 / 787 | 95 / 786 |

## 11 · `lista_apilada`
- **Origen**: P35 · «ARGENTINA / LATAM / ESPAÑA» a la izquierda, arriba de la cabeza.
- **Momento**: lista de lugares/ingredientes/nombres que crece renglón a renglón.
- **Qué hace**: MAYÚSCULAS a la izquierda (x = margen 35 px), 1º renglón más grande (110) y el resto 84, paso 115 px;
  cada uno **de golpe 0,22 s antes** de su palabra; se acumulan hasta el final.
- **Automático**: segmentos por coma/«y», sin la palabra funcional inicial («en», «y»…).
- **Job**: `{"preset": "lista_apilada", "desde": "en argentina", "hasta": "españa."}`

| parámetro | referencia | nuestro render |
|---|---|---|
| entra vs palabra | −0,21 / −0,22 / −0,31 | −0,20 / −0,21 / −0,21 / −0,21 |
| entrada | de golpe (1 cuadro) | op 97-99 % en el 1er cuadro |
| alto | 110 / 84 / 84 | 108 / 83 / 83 / 83 |
| bases · x | 263 / 378 / 493 · x20-23 | 262 / 377 / 492 · x25-28 |

## 12 · `cta_carteles`
- **Origen**: P36 · 7 carteles «Si querés» «aprender» «a crear contenido» «con IA» «de verdad» «dejo el link» «acá abajo».
- **Momento**: el CTA hablado a cámara, sin gráficos: subtítulo CHICO por fragmentos.
- **Qué hace**: carteles de 2-3 palabras (≤16 letras, corta en la coma), centrados en y873, **de golpe 0,11 s antes** de la
  voz, cada uno reemplaza al anterior. Letra chica como la referencia (ascendente 30 px @720 ≈ 45 px @1080).
- **Job**: `{"preset": "cta_carteles", "desde": "si querés", "hasta": "acá abajo."}`

| parámetro | referencia | nuestro render |
|---|---|---|
| entra vs 1ª palabra | −0,02…−0,27 (mediana −0,11) | −0,08…−0,11 |
| entrada | de golpe | op 99-104 % en el 1er cuadro |
| alto (ascendente) / base | 29-30 / 873 | 30-31 / 872 |

---

## ugc-dinámico — TODA la pieza con presets (estilo de subtítulo, 28-09)

> ⭐ **02-10: se quema con REMOTION** (`scripts/remotion/render_ugc.py`, lo corre `editar.py`): los mismos renglones
> de abajo (geometría, tiempos y lectura de `presets_texto`) + base palabra por palabra + **PLACAS** con gate de
> lectura. Todo lo de esta sección sigue valiendo (plan, asignación, gate); el motor ASS queda con `"motor": "ass"`.
> Detalle: `analisis/UGC-DINAMICO-REMOTION.md`.

**Qué es.** Leandro 28-09: *«Definí el uso constante de todos los presets como estilo de subtítulos ugc-dinámico»*.
En vez del subtítulo normal, cada frase de la pieza va con su preset (como `videomm.mp4`): 100 % de las palabras
dichas caen en un tramo de preset y se MUESTRAN en algún renglón.

**Cuándo.** SÓLO cuando Leandro lo pide. No es default de ninguna tanda. En el HOOK puede ir cualquier preset y el
cartel del hook deja de ser obligatorio en estas piezas (no se agrega).

**Cómo se pide.** `"estilo": "ugc-dinamico"` en `_edicion.json` de la pieza (no en `job.json`: ahí `estilo` sigue
siendo el de `subs.py` y queda como base). Después:
```
python scripts/presets/ugc_dinamico.py <TANDA> <pieza> --plan      # <pieza>/_PLAN-UGC-DINAMICO.md → lo revisa el coordinador
python scripts/presets/ugc_dinamico.py <TANDA> <pieza> --aplicar   # PARCHE: "presets" en edit/job.json (nunca armar_job)
python editar.py <TANDA> <pieza> --desde subs                      # subs corre antes `--verificar`; en rojo NO quema
```
`editar.py`: el paso `job` no le pasa ese estilo a `armar_job`; `subs` corre el gate antes de `subs.py`;
`qa_subs` saltea `qa_contraste_render` (no hay subtítulo normal que medir; los presets llevan su halo, sin gate de
contraste propio todavía) y corre `subs_vs_guion` como siempre (verde en la muestra).

**Criterio de asignación** (por MOMENTO del guión; si ninguno aplica, MULTIUSO rotando):

| momento | preset |
|---|---|
| hook (1ª frase) | `hook_pregunta_apilada` (pila de 2-3 renglones; hasta 14 palabras) |
| CTA (última frase / «enlace, link, abajo» en la oferta) | `cta_carteles` |
| «Mentra» | `nombre_producto` (frase de ≤ 3 palabras que arranca en Mentra) |
| número real («más de 5.000») | `cifra_cruza_cortes` (sólo «más de / hasta / casi» antes del número) |
| 3 ítems de ≤ 4 palabras (nunca los ACTIVOS) | `enumeracion_items` (el rótulo «Señal cuatro:» va chico, o como ítem si así no entra) |
| contraste / camino alternativo (a diferencia de, dejá de, en vez de, ya no, pastillas, melatonina) | `palabra_fantasma` (la fantasma = lo que se deja atrás) |
| «lo mejor…» / planteo-remate | `dos_carteles_escalonados` |
| dato de oferta (sublingual, garantía, envío, gratis, 2x1, stock, dinero) | `atributos` |
| lugares / alcance | `lista_apilada` |
| remate de la prueba social («muchos cuentan…») | `todos_repiten` (la cascada sólo con cards declaradas) |
| «no sos el único» con VARIAS caras | `coro_acumulado` (sólo con `--varias-caras`) |
| mecanismo con palabra clave (microcirculación, sangre, nervio, células…) | `keyword_dos_niveles` |
| ninguno | multiuso: `keyword_dos_niveles` → `dos_carteles_escalonados` → `atributos` (si dos_carteles no entra bajo el cuello, lo reemplaza `todos_repiten`) |

Reglas: nunca el mismo preset en dos frases seguidas · los de un solo uso sólo con su condición · la GRANDE de cada
par = la palabra de más peso de la frase (tabla `PESO`: problema/mecanismo/producto/oferta; números 9; verbos a la
mitad), va DORADA salvo en `palabra_fantasma` y `cta_carteles` · los activos se muestran de a dos (chico + GRANDE),
nunca con `enumeracion_items` · presets de inserts sólo si la pieza declara assets (no integrados).

**Frases.** Oración → piezas en la puntuación → las de > 9 palabras se parten (DP ≤ 7, antes de que/y/de/el…, nunca
después de «no/ya/muy») → se juntan piezas de la misma oración hasta 8 palabras. Nunca cruzan un cambio de rol.

**Tres pisadas por aplicación** (claves del spec, en `presets_texto.cfg_de`/`correr`; sin ellas nada cambia):
`"al_cuadro": true` (todo renglón entra en el cuadro de SU palabra: offsets/adelantos a 0 — como subtítulo de toda
la pieza, entrar +0,23 s tarde o −0,45 s antes desincroniza) · `"ancho_max": 0.795` (centrado + halo ≤ 980 px) ·
`"dy": N` (corre el tramo entero en vertical).

**Cabeza y cuello.** `ugc_dinamico.py` mide cabeza+cuello del que habla sobre `av_nosubs` (rembg, cada 0,5 s, cache
`edit/_cabeza_cuello.json`, el mismo `cabeza_cuello` de `capa_vs_persona`) y, si un candidato toca, lo CENTRA con
`dy` en la banda libre entre el cuello (+30 px) y el piso del safe zone (1460). Si no entra, pasa al siguiente
candidato. En un plano cerrado (R65/ad6: cuello en y≈970-1100) sólo entran los presets bajos: `dos_carteles`
(590 px de alto), `lista_apilada` y la enumeración con rótulo chico abajo casi nunca. Los cuadros de GESTO
(la mano junto a la cara: `cabeza_cuello` pierde los hombros y el cuello «baja» 80-250 px) no votan.

**Muestra.** `Downloads/MUESTRA PRESETS/ugc-dinamico-R65-ad6.mp4` + `ugc-dinamico-R65-ad6_PLAN.md` (R65/ad6 entera,
sobre una copia): 49 frases · 303/303 palabras cubiertas y mostradas · 0 repetidos seguidos · 127 renglones al
cuadro de su palabra · render (diferencia contra av_nosubs cada 0,25 s) x 109-970, y 1048-1459.
⚠ Esa muestra es la ANTERIOR a la corrección de abajo (Leandro no la aprobó).

### ⛔ Corrección 28-09 (Leandro, sobre esa muestra) — manda sobre lo de arriba

Citas: *«los textos tienen ese tamaño por la relación del tamaño/ocupación en pantalla de la mujer del video de
referencia (además creo que se busca el espacio), en cambio el hombre ocupa muchísimo más el plano: puedes taparlo
porque no queda de otra. en ese caso no debes hacer demasiado pequeño las letras… lista_apilada SÍ me gustó… es
simplemente jugar con el espacio encuadre-avatar»* · *«máximo 34 letras por preset»* · *«tamaño como el de
'Prestarles ATENCIÓN' (0:06)»* · sobre los dos primeros: *«es demasiado texto para leer»* · *«cuando dice
"Prestarles ATENCIÓN - A tiempo - Ayudarte a reducirlo" se pudo haber resuelto así porque es mucho texto en un
único renglón y obligadamente debes achicar»* · y (2ª decisión) los carteles resumen *«lo más fiel al guión
posible»*; *«No hagas más muestras»*.

| qué | cómo quedó (código) |
|---|---|
| tamaño estándar | MEDIDO en la muestra a 6,00/6,45 s (diferencia contra av_nosubs): «Prestarles» y1063-1126 = 64 px con ascendente → **60 px de mayúscula**; «ATENCIÓN» y1167-1313 = 147 px → **144 px**. `comun.estandar` = 40/96 a 720. Piso de todo renglón (`presets_texto.renglones`): lo que no entra se parte en líneas; sólo una palabra sola más ancha que el cuadro se achica (aviso) |
| 34 letras | `presets_texto.eventos` rechaza > 34 (salvo `"largo_declarado"`); `partir_letras` + `carteles` lo garantizan |
| partir, no achicar | `carteles`: DP por oración → carteles de 1-4 palabras, ideal ≤ 20 letras; corte en coma/punto (0) > antes de conector (1) > antes de preposición/artículo (3) > entre palabras de contenido (8); nunca después de artículo, preposición, clítico, auxiliar o conector (25); cruzar una coma adentro +8; cartel < 0,35 s de habla +4 |
| resumen fiel | `recorte`: sólo si el cartel pasa 20 letras, saca (en orden) muletillas → conector que abre → artículos → «puede/suele»; nunca la palabra clave. `infiel` (rojo) = palabra mostrada que no es subsecuencia de lo dicho. `subs_vs_guion` modo FIEL en piezas ugc-dinámico |
| GRANDE | sólo si el cartel tiene palabra clave (peso ≥ 3); si hay una entre las 2 últimas va ésa (un solo par; con cola la GRANDE duraba 0,07 s) |
| encuadre | `ubicar` (por tramo, cabeza/cuello rembg + ojos/boca/cara mediapipe, caches `edit/_cabeza_cuello.json` / `_rasgos_cara.json`): libre/pecho gana; si no, tapar cara cuesta 20 + 40·fracción + 60 por ojos o boca; ojos Y boca = inválido. Renglón único y corto → pecho. Lo aplica con `"dy"` (corre el tramo, NO cambia el tamaño) |
| excluidos | `hook_pregunta_apilada`, `keyword_dos_niveles` (hasta re-aprobación; sin muestras `_v2` por «No hagas más muestras») |
| color | `acento_default` del json = el de videomm (dorado: keyword, nombre_producto, enumeracion, dos_carteles; blanco: el resto) |
| gate rojo | ojos Y boca a la vez · safe zone · > 34 letras · infiel · renglón < 0,15 s (`MIN_VIS_S`) · sincro · repetido seguido · excluido |

**Números en R65/ad6 (copia, 28-09, sin quemar: `--plan`/`--aplicar` + `master.ass` generado):**

| | antes (muestra 20:37) | después |
|---|---|---|
| aplicaciones (carteles) | 49 | 88 |
| presets distintos | 10 | 9 |
| cuenta | keyword ×15 · atributos ×15 · todos_repiten ×11 · enumeracion ×2 · hook_pregunta · dos_carteles · nombre · fantasma · cifra · cta ×1 | atributos ×34 · todos_repiten ×31 · dos_carteles ×15 · enumeracion ×2 · cifra ×2 · nombre · lista_apilada · fantasma · cta ×1 |
| letras por aplicación | hasta 46 | máx. 33, mediana 16, 82/88 ≤ 20 |
| alto de letra | GRANDE achicada en renglones largos | chica 60-64 px, GRANDE 144-180 px; sólo OTORRINOLARINGÓLOGO 87, MICROCIRCULACIÓN 103, CONCENTRACIÓN 121-125 (palabra sola más ancha que el cuadro) |
| zona | — | pecho 70 · pelo/cuello 8 · sobre cara 10 (máx. 58 %, lista_apilada, ojos sin boca) |
| palabras mostradas | 303/303 | 289/303 (13 de relleno resumidas); tramos 303/303 |
| subs_vs_guion | verde | verde (modo FIEL) |

---

## Qué NO está (y dónde queda)
- Efectos de VIDEO de esos planos: unzoom del hook (P1), flash blanco (P7/P27), zoom-out de entrada (P14), punch-in 121 % (P20).
- ~~SFX de pop/whoosh con cada palabra dorada (P16-P19)~~ → desde 28-09 OPCIONAL, `"sfx": true` (ver § 6).
- «El» → «curso es» palabra por palabra (P28): el preset `atributos` lo entra entero (46 de 48 renglones de la referencia entran enteros).
- Texto DETRÁS del sujeto (P8-P14), cards, capturas y pantallas: `PRESETS-VIDEOMM-INSERTS.md`.

## Cómo se integra
- `~/.claude/skills/edicion-aroll/subs.py` (parche 28-09, comentado): si el job trae `"presets"`, importa
  `scripts/presets/presets_texto.py`, (1) corta los carteles normales en el borde de cada tramo y no emite los de adentro,
  (2) corta el cartel normal anterior cuando aparece el primer texto del preset, (3) agrega el estilo `Preset` y los
  eventos al MISMO `master.ass` y (4) copia Anton/Bebas/Montserrat SemiBold a `EDIT/fonts`.
- **Sin `"presets"` el `master.ass` sale byte a byte igual** (verificado 28-09 en una copia de R65/ad6: md5
  `a7ccb6b3…` antes y después) y `test_cortes.py` sigue en verde. **Re-verificado 28-09 al sumar
  `_PT.exportar_sfx(EDIT)` (una línea dentro del `if PRESETS:`):** sin presets, sha1 `4831f03d…` con y sin la línea;
  con presets, el `master.ass` de `keyword_dos_niveles` y `palabra_fantasma` idéntico al de antes del cambio;
  `test_cortes.py` OK. (Contra el `master.ass` de R65/ad6 del 27-09 difiere en UNA línea vacía del header: la
  plantilla `Style: KCaja` de kbold, posterior a ese render — no es de los presets.)
- Animación: cada entrada se arma en segmentos de ~33 ms con `\move` + `\t(\1a\3a\fscx\fscy)` siguiendo una curva
  ease-out cuadrática (57 % / 84 % a 1/3 y 2/3, la del zoom medido en P7); después un evento quieto hasta el final.
- Para probar un preset nuevo: agregarlo en `presets_texto.py` (función + entrada en `PRESETS`), sus números en el
  `.json`, una frase en `MUESTRAS` de `muestra_presets.py`, y `python scripts/presets/muestra_presets.py <preset>`
  (renderiza y mide).
