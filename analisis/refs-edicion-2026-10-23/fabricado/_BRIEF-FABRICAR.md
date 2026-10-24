# Brief — fabricar los recursos nuevos de las refs 23-10 (muestra = NUESTRO + REFERENCIA)

**Pedido de Leandro (23-10):** «hazme un pdf contando todo útil para implementar + muestras .mp4» · «las muestras deben mostrar: lo fabricado por ti + referencia».
**Qué ya existe:** el análisis de 16 referencias. Cada `analisis/refs-edicion-2026-10-23/vNN.md` trae los 5 ejes MEDIDOS de cada recurso (posición contra la cabeza, tamaño en px, entrada contra la palabra en cuadros, curva, duración, letra). La síntesis está en `Downloads/ANALISIS-REFS-EDICION-2026-10-23.md` (§4 criterios, §5 detrás de la cabeza, §7 recursos nuevos). **Leé SÓLO las partes de tus recursos.**

## Tu trabajo
Fabricar cada recurso de tu lista **sobre material NUESTRO** (founder de Mentra), **replicando TODO el tramo de la referencia capa por capa** (ver «RÉPLICA FIEL» abajo).

No es una pieza para entregar: es una muestra de **3-8 s por recurso**. El coordinador después la pega al lado del tramo de la referencia. Ese armado y el PDF NO son tu tarea.

## Salida por recurso → `analisis/refs-edicion-2026-10-23/fabricado/<NOMBRE>/`
- **`nuestro.mp4`**
  - 1080x1920, 30 fps, h264 yuv420p, con el audio del tramo (aac), 3-8 s.
  - Que se vea el recurso entero (entrada → vida → salida), con 0,5-1 s de a-roll antes.
- **`par.json`**: `{"nombre": "...", "ref": "v10", "t0": 0.0, "t1": 3.0, "palabra": "...", "t_palabra_nuestro": 1.23}`
  - `ref`, `t0` y `t1` marcan el tramo de la referencia que mejor muestra el recurso; los tiempos están en el `vNN.md`.
  - Que `t1 − t0` sea parecido a la duración de `nuestro.mp4`.
- **`FICHA.md`** (≤ 2.500 caracteres), con un renglón por cada uno de estos puntos:
  - **Qué es**
  - **Cuándo** (el gatillo en el guión)
  - **Dónde** (espacio y relación con la cabeza, en px medidos)
  - **Tiempos** (entrada contra la palabra en cuadros, duración, curva, salida)
  - **Letra** (familia, peso, px, color, sombra)
  - **Cómo se hizo** (script, parámetros, qué herramienta de la casa reusa)
  - **Qué regla o gate de la casa toca**
  - **Costo de fabricarlo** (segundos de CPU/GPU medidos)
  - **En qué se diferencia de la referencia, y por qué**
- **Scripts**: van a `fabricado/_scripts/` (`<nombre>.py`, o uno compartido para tu grupo). **NUNCA tocar `scripts/` ni el motor.**

## Material (todo real: nada de cifras inventadas)
| clip | ruta (bajo `C:/Users/user/Downloads/`) | qué dice |
|---|---|---|
| A | `_PRUEBA-SISTEMA-22-10/ad4/edit/video_concat.mp4` (8,1 s) + **recorte YA hecho**: `…/edit/_compose/video_concat_alfa.mp4` | «Hay una diferencia enorme entre dejar la tele prendida porque la estás mirando y dejarla prendida porque no parás de escuchar el pitido en el oído.» |
| B | `FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1/04.mp4` (20,6 s) | «…el tratamiento completo son tres meses. Hoy somos más de 5000 personas en Argentina… a las dos semanas lo primero que notás… al mes… al tercer mes…» |
| C | `FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1/02.mp4` (27 s) | «…es un gotero sublingual con siete activos: melisa, ginkgo biloba, B6, B9, B12, vitamina C y selenio» |
| D | `FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1/03.mp4` (14,3 s) | «…son 15 gotas a la mañana y 15 gotas a la noche, debajo de la lengua…» |
| E | `FOUNDER/FOUNDER-H46-TRES-RAZONES/ad2/01.mp4` (≈6,9 s) | «Si te despertás y lo primero que escuchás es ese pitido en el oído, estas son tres razones para probar algo distinto» |
| F | `FOUNDER/FOUNDER-R4-JOACO/ad6/03.mp4` (19,5 s) · `04.mp4` (7,4 s) | 03: «…Y no te lo digo yo, te lo dicen estos comentarios.» · 04: «…60 días de garantía y hoy 2x1 con envío gratis» |

- **Tiempos de cada palabra**: `<carpeta ad>/edit/transcripts/<clip>.json` (`words[]` con start y end del CRUDO).
  - El clip A está recortado: volvé a medir con Whisper sobre el tramo, con `transcribir.py` de la raíz (`import transcribir as T; T.transcribir(src, T.cargar_modelo())`; ver `scripts/_RECETAS.md` § transcribir.py).
- **Producto sin fondo**: `AVATARS/productoMentra.png`.
- **Comentarios REALES**: `comments/` (y `comments/_sin_fondo/`). Nunca inventes uno si hay uno real que sirve.
- **Recorte de la persona** (sólo el grupo PROFUNDIDAD):
  - `scripts/componer/matte_matanyone.py`, con **`.venv-matanyone/env/Scripts/python.exe`** (NO .venv-voz; estándar RVM+SAM; flags en `scripts/_RECETAS.md` § matte_matanyone.py).
  - Ya hay librerías probadas de las vueltas anteriores en `fabricado/_scripts/` (`replica.py` + `prof_lib.py` = detrás de la cabeza, marco, desenfoque · `lib_texto.py` = texto · `replica_placas.py` / `placas_lib.py` = placas): reusalas antes de escribir algo nuevo.
  - **De a UNO por vez.**
  - Cortá ANTES con ffmpeg sólo el tramo de 3-8 s que vas a usar; nunca recortes el clip entero.
- **Letras**: `fonts-tools/gfonts/`. El sub por defecto de la casa es `scripts/comun/texto_estandar.py` (leé su receta en `_RECETAS.md`, no el código).
- **Referencias** (para mirar el recurso original): `C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/0e53d610-dc9a-49f9-95d9-cc99186653d0/scratchpad/refs/vNN.mp4` (copias de 720x1280).

## ⛔⛔ RÉPLICA FIEL, CAPA POR CAPA (corrección de Leandro 23-10: «ve más a fondo, te quedaste corto»)
La primera versión copió sólo el recurso suelto y le puso NUESTRO sub estándar, y eso está MAL. Leandro marcó:
- TARJETA: la referencia usa **2 renglones**.
- ESCALA: el sub va **arriba de la cabeza** y **sin animación ni apertura**.
- CTA: el sub es de **letra fina**, con **una sola palabra más gruesa** («comment»).
- LETTERBOX: faltaron el **texto eventual** (sub apilado de 4 estilos) y el **estilo del cartel**. Además, el cartel es una **CITA que el video REFUTA**.

**Regla:** la muestra replica TODO lo que hay en pantalla en el tramo de la referencia, con SU estilo. No se adapta a la casa.

**Paso 1 · ESPEC de la referencia** (`fabricado/<NOMBRE>/ESPEC.md`, antes de fabricar). Capa por capa del tramo `t0-t1`:
- **a-roll**: encuadre, escala, zoom y cortes.
- **SUBTÍTULO**:
  - renglones por bloque y palabras por bloque;
  - familia y **PESO** (fina / regular / semibold / bold / black);
  - mayúsculas, minúsculas o Title Case;
  - alto de letra en px (lienzo 1080);
  - color, sombra, borde o caja;
  - posición contra la cabeza en px;
  - apertura: cuál, cuántos cuadros, o SECO;
  - qué palabra se destaca y CÓMO (peso, color, tamaño).
- **CARTEL**: texto, estilo (peso, comillas, alineación, renglones, % de ancho) y su **ROL en el guión** (título, promesa, cita u objeción que se refuta…).
- **Cada TEXTO EVENTUAL**: igual que el sub, más su gatillo.
- **INSERTO / PLACA / STICKER**: forma, tamaño, posición, entrada y salida.
- **Transición, color de acento y música/SFX** si se notan.

Fuentes, en este orden:
0. ⛔ `python analisis/refs-edicion-2026-10-23/_scripts/capas_tramo.py <vNN> <t0> <t1>`: palabras, cortes, cara por muestra con ZOOM/REENCUADRE marcado y textos OCR. Corrección de Leandro 23-10, 2.ª vez: a v13d/v10c les faltó el reencuadre, un 2.º eventual y la apertura palabra por palabra del sub. En la ESPEC va una fila «zoom/reencuadre» y una fila por CADA texto del tramo.
1. el `vNN.md` y el `refs/vNN/TIMELINE.md` del scratchpad;
2. una TIRA de la referencia a 10 fps del tramo;
3. un RECORTE a resolución completa del sub y del cartel, para ver el peso de la letra.

Medí todo lo que se pueda; no pongas «aprox» si se puede medir.

**Paso 2 · TABLA «ref → nuestro»** (en la ESPEC), una fila por capa: qué se copia igual, qué se adapta y por qué. Sólo se adapta lo que el material obliga (otra frase, otra persona).
- El ROL narrativo también se copia. Ejemplo: si en la ref el cartel es una cita que el video refuta, el nuestro es una objeción REAL de `comments/` que el founder refuta en el clip.

**Paso 3 · fabricar TODAS las capas**, no sólo el recurso.

**Paso 4 · verificar lado a lado:**
- `python analisis/refs-edicion-2026-10-23/_scripts/muestra_par.py <NOMBRE>` arma la muestra y `fabricado/<NOMBRE>/hoja.jpg`.
- Mirá esa hoja y marcá en la ESPEC un checklist ✔/✘ capa por capa.
- Corregí hasta que todo dé ✔ (o quede declarado).

**Se mantiene igual:**
- datos sólo de lo que se DICE en el clip;
- comentarios REALES;
- la cara nunca se tapa (salvo que la ref lo haga);
- el a-roll nunca se achica (si la ref lo achica, decilo).

**Lo que la casa prohíbe y la ref hace** (luz, caja, etc.) se replica igual y se declara en la FICHA como «choque».

## Calidad
Tiene que verse como algo que entregaríamos:
- letra nítida y sombras suaves;
- movimiento con curva (ease-out o back), nunca lineal;
- recorte limpio, sin halo (si queda halo, decilo).

Para fabricar: Python (PIL/numpy/OpenCV, cuadro a cuadro) + ffmpeg. También sirven Remotion o HyperFrames si ya los manejás. Lo que importa es que quede bien y sea repetible.

## ⛔⛔ ANÁLISIS VISUAL A FONDO, CUADRO A CUADRO (Leandro 23-10: «usá Claude para analizarlo bien a fondo cada cosa. Estás fallando»)
La versión anterior de este brief limitaba lo que se miraba («UNA hoja», «2 recortes», 4 fps). **Esa fue la causa** de las capas perdidas: zoom/reencuadre, un 2.º eventual, la apertura palabra por palabra del sub, chips. **Ya NO hay tope de cuadros.** Esto pisa, para las muestras de refs, la regla general «frames no se miran».

**1 · La REFERENCIA cuadro a cuadro.** Tramo `t0−0,5 → t1+0,5`.
- Extraé TODOS los cuadros a 15 fps en tiras de 4x3, cada cuadro a 270 px de ancho y con su tiempo escrito encima. Mirá TODAS.
- Alrededor de cada entrada o salida (±0,3 s), mirá los cuadros a 30 fps: ahí está la apertura (cuántos cuadros, qué se mueve, en qué dirección, la opacidad, la escala, el desenfoque).
- De cada texto, inserto o placa en su estado pleno, sacá un recorte a resolución completa: peso de la letra, color, sombra, borde, caja.
- Escribí en la ESPEC `§ Cuadro a cuadro`: un LOG con una línea por cada cosa que CAMBIA entre dos cuadros. Por ejemplo:
  - `cuadro 7,83: entra «NOCHE» cayendo 40 px con fundido de 4 cuadros`;
  - `8,10: corte + reencuadre ×1,3`;
  - `8,13: palabra «a» del sub`.
  Entra todo: cada palabra del sub, cada texto, cada movimiento de cámara o reencuadre, cada corte, inserto, cambio de color o grading.
- Si dudás, mirá más cuadros. Nada de «aprox» ni «parecido».

⛔⛔⛔ **APERTURA de CADA texto y CADA subtítulo, SIEMPRE** (Leandro 23-10). En el LOG y en la tabla, cada uno lleva:
- **tipo**: el nombre corto de `Downloads/RECURSOS-EDICION.md` si existe (REVELA, REVELA SECO, POP, SECO, karaoke, k-bold, apertura que sube…); si no, una descripción;
- **UNIDAD**: letra / palabra / renglón / bloque. Ejemplo: «2 renglones, cada palabra entra a su tiempo»;
- **cuadros** que dura;
- **dirección y px** del movimiento;
- **opacidad, escala, desenfoque y curva**;
- **SALIDA**.
Se mide a 30 fps. Nunca «aparece» a secas.

**2 · NUESTRO, igual.** Mismo LOG cuadro a cuadro de `nuestro.mp4`, con la apertura de cada texto y sub.

**3 · COMPARACIÓN evento por evento.** En la ESPEC va una tabla con una fila por evento del LOG de la ref:
- evento ref (cuadro);
- evento nuestro (cuadro);
- diferencia en cuadros, px y estilo;
- ✔ o ✘.
Cada ✘ se corrige o se declara con su motivo (el material no lo permite). `hoja.jpg` (2x2) NO es verificación: es sólo la imagen del PDF.

**4 · Otra pasada después de corregir**, hasta que todo dé ✔ o quede declarado.

**No leas código de la casa** salvo lo justo para llamarlo: están las recetas.

## Costo y cierre
- Sonnet, ≤ 120 pasos.
- Antes de un render pesado, medí el commit de RAM; si está en ≥ 85 %, esperá.
- **Imprevistos**: lo que otro volvería a pagar va como fila en `IMPREVISTOS.md` §1 (≤ 550 caracteres, «(23-10, editor, refs-fabricar)»).
- **Respuesta final** (≤ 15 renglones): por recurso, listo o no · ruta · 1 línea de en qué se diferencia de la ref · problemas. Y al final la línea «Imprevistos asentados: …».
