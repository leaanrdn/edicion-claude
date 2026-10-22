# Editor de retoques — V5: todo en una pantalla + edición directa sobre la vista previa (Leandro, 11-10)

Pedido textual: «todo debe entrar en el largo de la pestaña SIN SCROLL. si quiero la linea de tiempo mas grande, el resto
se va compactando mientras voy achicando la linea de tiempo. En cada texto, subtitulo, insert, debo poder clickearlo en la
vista previa y puedo achicarlo, agrandarlo, moverlo. los textos y subtitulos claramente se les aparece dentro de un recuadro
para poder hacer esas acciones. Primero se selecciona el texto/subtitulo completo de ese tramo y luego si apreto en una
palabra en especifica ahí se selecciona solo esa palabra y hacerle lo que quiera.»

Leer primero: `analisis/EDITOR-RETOQUES-PROGRESO.md` (V4 incluida), `analisis/EDITOR-RETOQUES-V4-SPEC.md` (esquema de
`cambios/<pieza>`), la página ENTERA `Downloads/R74/_editor/index.html`, `scripts/artifact/aplicar_editor.py`.

## 1. Layout SIN SCROLL
- `html,body{height:100%}`; la app ocupa exactamente la ventana (100 % del alto, respetando el padding de safe-area del
  `:root`); NINGÚN scroll de página en escritorio (≥ 861 px). Grid de 3 filas: barra superior (fija) · zona de trabajo
  (monitor + inspector) · línea de tiempo.
- Divisor ARRASTRABLE entre la zona de trabajo y la línea de tiempo (barra horizontal de 6-8 px con manija, cursor
  `row-resize`, también con teclado ↑↓). Al agrandar la línea de tiempo, la zona de trabajo se achica: el monitor
  (9:16) se escala por ALTO (`height:100%; aspect-ratio:9/16`), el inspector se achica y scrollea ADENTRO suyo. Al
  achicar la línea de tiempo pasa lo inverso. Mínimos: zona de trabajo ≥ 220 px, línea de tiempo ≥ 140 px; las pistas
  se compactan (alto de pista proporcional, mínimo 22 px) antes de que aparezca scroll vertical dentro de la línea de tiempo.
  Recordar el tamaño elegido en localStorage (try/catch).
- Avisos: no pueden empujar nada → dentro del inspector (pestaña o sección colapsable) o como chip con contador en la barra.
- Teléfono (< 861 px): puede apilar y scrollear (no es el uso real), pero sin scroll horizontal.

## 2. Edición directa en la vista previa (estilo editor de video)
- Todo elemento visible en el monitor es clickeable: SUBTÍTULO, TEXTO (preset), CARTEL, y B-ROLL en modo `insert` y `split`
  (su caja). Al pasar el mouse: contorno punteado. Al seleccionar: RECUADRO con 4 manijas de esquina (escala proporcional)
  y arrastre del cuerpo para mover (X e Y). Shift = sólo un eje. Guías de centro (snap a x=540 y al centro vertical, ±12 px)
  con línea visible. Esc = deseleccionar. El elemento seleccionado en el monitor se selecciona también en la línea de tiempo
  y en el inspector (y viceversa).
- Selección en DOS NIVELES para subtítulo y texto: 1.er clic = el bloque completo de ese tramo (recuadro alrededor de todo);
  clic sobre una palabra CON el bloque ya seleccionado = sólo esa palabra (recuadro chico alrededor de la palabra; Shift+clic
  suma palabras). Con palabra(s) seleccionadas: manijas = escala de la palabra; inspector = fuente, color, escala. Clic fuera
  de las palabras pero dentro del bloque = vuelve al bloque. Esc = sube un nivel.
- Qué guarda cada acción (esquema de `cambios`, se AGREGA, lo viejo sigue):
  - Subtítulo, bloque: mover → `subs_pos` {t0,t1,y,x} (ya existe); escalar → `subs_pos[].escala` (0.5-2.0) para ESE alcance
    (frase/plano/pieza como hoy). El aplicador lo traduce a `palabras_estilo` con `escala` para cada palabra del alcance
    (multiplicando por la escala propia de la palabra si la tiene) — `subs.py` ya lo soporta, NO tocar subs.py por esto.
  - Subtítulo, palabra: `palabras[]` {i, font, color, escala} (ya existe).
  - Texto (preset): mover → `dx`, `dy` (px de 1920; `presets_texto.correr` ya lee los dos); escalar → `escala` (0.5-2.0).
    Para `escala` hay que ver si `presets_texto.py` la soporta (buscar en el spec/cfg; `sp["cfg"]` permite pisar el json del
    preset: quizá alcanza con escalar los fs del cfg). Si hace falta tocar `scripts/presets/presets_texto.py`: COPIA PREVIA
    en `_backup-motor/2026-10-11-editor-retoques-v5/` + LEEME, y sin la clave nueva la salida idéntica (verificar con hash
    sobre una pieza con presets; buscar una en `Downloads/FOUNDER/*/ad*/edit/job.json` con "presets").
    Palabra dentro de un preset: color por palabra si el preset lo permite (`acento`/`acento_ultimo`); si no, mostrar
    «este preset no permite estilo por palabra» y no dejar elegir.
  - Cartel: mover → `y` (ya existe, `--y-manual`) y `x`; escalar → `fs` (`--fs` de `texto_pantalla.py`; poner `--ancho-pct 0`
    si hace falta para que mande el fs). Para `x`: ver si `texto_pantalla.py` la soporta; si no, agregar `--x-manual` (centro,
    px 1080) con COPIA PREVIA (ya hay una copia del original del 11-10 en `_backup-motor/2026-10-11-editor-retoques/`; hacé
    otra del estado actual en la carpeta v5) y sin el flag idéntico.
  - B-roll insert/split: mover/escalar la caja → `caja` [x0,y0,x1,y1] normalizada 0-1 en el elemento de `broll`. El aplicador
    la escribe en el plano de `split.json` (ver cómo `split_aroll.py` lee la caja del insert; el default del aplicador es
    `[0.16,0.51,0.84,0.82]`) y para el mecanismo `inserts` del job ver si hay geometría; si no la hay, avisar «esta pieza no
    permite mover el insert» en la página (no inventar).
- Vista previa en vivo de todo lo anterior (fuentes reales, escala, posición) mientras se arrastra.

## 3. Verificar
- Página: sintaxis (node) + Chrome headless como hizo el agente B de V4 (servidor local en una COPIA de `_editor/`, iframe,
  leer consola): sin errores; a 1440×900 y 1280×720 `document.documentElement.scrollHeight <= innerHeight` (sin scroll);
  mover el divisor cambia los altos; seleccionar subtítulo → recuadro; clic en palabra → recuadro de palabra.
- Aplicador: `--seco` con un cambios.json de prueba que traiga escala de subtítulo, dx/dy/escala de preset (en una pieza con
  presets si R74 no tiene: usar sólo `--seco`), cartel x/fs, caja de insert. Si se tocó un motor: prueba real en una COPIA
  (`Downloads/R74V5`, borrarla al final; `FINAL_CLAUDE` al scratchpad; `EDITAR_SIN_ETAPAS=1` por el `micro_plano` de 0
  cuadros que Leandro decidió dejar; Python312 para los gates con cv2/whisper) + `leer_frames.py --local` de 1-2 cuadros.
- Al terminar: re-exportar si cambió el exportador y copiar `Downloads/R74/_editor/` sin `_cache_*` a
  `<scratchpad>/pub_R74/`. NO publicar (lo hace el coordinador).

## Reglas
- Ningún archivo se edita desde el shell (Write/Edit). Nada de ventanas de consola (`sistema.sin_ventana`).
- NO tocar: `editar.py`, `cierre_pieza.py`, `entregar.py`, `.claude/agents/editor.md` (otra sesión).
- Imprevistos → `IMPREVISTOS.md` «(11-10, AGENTE editor-retoques-v5)» ≤ 550 car. · progreso → sección «V5» en
  `analisis/EDITOR-RETOQUES-PROGRESO.md` · receta → `scripts/_RECETAS-MANUAL.md` § EDITOR DE RETOQUES.
- Artifact: sin alert/confirm/prompt; fuentes sólo de Google Fonts o `fuentes/*.ttf` propias; tokens de color claro/oscuro.
