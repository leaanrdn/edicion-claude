# Brief H79 · EMMA — agentes de planos (24-11, coordinador)

Leé PRIMERO el brief común `guiones/REPLICAS-LEAN/_BRIEF-AGENTES-PLANOS.md` (forma de entregar, reglas de prompts, informe).
Este archivo lo PISA en todo lo que diga distinto (la marca no es Mentra).

## La marca: EMMA (no Mentra)
- Suplemento DIGESTIVO en cápsulas (panza inflada, gases, digestión trabada); público: mujeres mexicanas 30-60.
- Producto = **frasco blanco de cápsulas Emma** (se NOMBRA así, siempre igual; foto oficial `Downloads/AVATARS/productoEmma.png`).
  Nunca «gotero», nunca «Mentra», nunca líquido. Toma: la persona saca UNA cápsula y la toma con agua (la cápsula SÍ entra
  a la boca; no hay 3D sublingual). Todo plano con el frasco lleva `"adjuntar": "productoEmma.png"` (o lista con el avatar)
  y su imagen NO termina en `no text.`
- Ingredientes (los 6): berberina, anís estrellado, raíz de regaliz, quercetina, raíz de achicoria, resveratrol (reales,
  sin cara salvo c7). Otros productos (té de manzanilla, laxante en blíster, probiótico genérico) = sin marca.
- Mecanismo → `Render 3d:` del aparato digestivo: intestino por dentro, flora/bacterias, burbujas de gas, comida
  detenida, estómago. 3D distintos entre sí (otra parte, otro color, otra cosa que se mueve).

## Tanda
- T = `H79` · guión en bloques: `guiones/H79/mentra-h79-martes-9.md` (sección `## <K> ·`), spec `guiones/H79/_bloques-h79.json`
  (ahí están los avatares de cada pieza). Guión largo de la pieza: `guiones/EMMA/E0<K>-*.md` (secciones y *Toma*).
- Referencias y análisis: `Downloads/H79-EMMA/_referencias/<ref>.mp4` · `…/_referencias/_analisis/<ref>_PLANOS.json` + `<ref>.md`
  · cuadros `…/_analisis/_planos/`. Versión SIN subtítulos (glov1, 4387): `…/_referencias/_sin_subs/`.
- Pieza ↔ ref: c1=1316544467060016 · c2=1869709217338175 · c3=2306815480144603 · c4=3161639687376451 · c5=4387458088184818
  · c6=glov1 · c7=glov2 · c8=ref-aqo1l · c9=ref-aqp2.

## Personas REALISTAS = SIEMPRE con avatar de `Downloads/AVATARS` (Leandro 23-11)
- La persona del a-roll en un b-roll → `"adjuntar": ["avatar", "productoEmma.png"]` (o sólo `"avatar"` si no hay frasco),
  nota «= MISMA PERSONA DEL A-ROLL» y prompt «MISMA mujer de la foto adjunta, mexicana de NN años…».
- Otra persona realista (montajes de c6/c9, mujeres que se aprietan la panza en c2, etc.) → `"adjuntar": "<archivo de
  Downloads/AVATARS>"` elegido por vos (prefijo `m (` = mujer, `h (` = hombre; usá `mcp__ugc-generadores__listar_avatares`
  si lo tenés, si no `ls Downloads/AVATARS`): CADA plano otra mujer si la ref muestra otra; la misma mujer en varios
  planos si la ref repite a la misma. No uses los avatares ya tomados por los a-roll: `m (63).png`, `m (7).jpg`,
  `m (29).jpeg`, `h (10).jpeg`, `m (55).jpeg`, `m (30).jpeg`, `m (45).jpeg` (salvo que sea ESA persona). Prompt SIN color
  de pelo ni rasgos de cara (los da la foto): edad, ropa, pose, lugar, acción, mirada, ánimo.
- Lo 3D / animado / manos solas no lleva avatar.

## Manos (desde H78, lo corta armar_bloques)
- Toda entrada con un objeto en la mano lleva `"manos": {"der": "…", "izq": null}` (qué objeto en cada mano, del primer al
  último cuadro; null = vacía; `"no_hay": [ … ]` = lista de lo que NO está).

## Voz y CTA
- Mexicano (tuteo). El CTA no nombra país ni precios. Carteles/stickers de la ref → traducidos al mexicano, van en EDICIÓN (nota).
- Calle → interior equivalente (regla común). Nunca canas.

## Encargos extra por pieza
- **c5 (4387)**: además de los prompts, CORTÁ con ffmpeg de `…/_sin_subs/4387458088184818.mp4` los planos b-roll que sirven
  tal cual o como guía exacta (3D del tracto digestivo, demostrativas) a `Downloads/H79-EMMA/_referencias/_broll-4387/`
  (`p<NN>-<nombre>.mp4`, `-c copy` no: re-encodá `-c:v libx264 -crf 18 -an`), y anotá en `aroll-c5.md` el ACTING de la
  vocera plano a plano (gesto, mirada, objeto, cuándo corta). En cada entrada de b-roll que tenga su corte, `"guia":
  "_broll-4387/p<NN>-….mp4"` y en la nota «guía exacta del plano: …».
- **c6 (glov1)**: además, escribí `Downloads/H79-EMMA/_referencias/_ESTILO-SUBS-GLOV1.md` mirando 6-8 cuadros con subtítulo
  de `…/_referencias/glov1.mp4` (EXCEPCIÓN de la casa «copiar un estilo»: mirás capturas; sacalas con ffmpeg al scratchpad):
  tipografía (familia aproximada y peso), tamaño relativo, mayúsculas/minúsculas, color, borde/sombra/caja, posición
  (y en px de 1920), palabras por renglón, cómo cambia (palabra a palabra / frase), resaltado de palabra clave y color.

## Fuera de alcance
- No corras `armar_bloques.py`, `rellenos.py` ni `qa_reno.py`; no toques el guión ni el spec. Sólo `guiones/H79/_raw/broll-c<K>.json`
  y `guiones/H79/_raw/aroll-c<K>.md` (+ el encargo extra de tu pieza). El `broll-c<K>.json` hoy es `[]`: lo reemplazás.
