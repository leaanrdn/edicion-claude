# Editor de retoques — V4: estilos de subtítulo + línea de tiempo tipo CapCut (pedido de Leandro, 11-10)

Pedido textual: «quiero que se pueda elegir los estilos de subtitulos, por palabra tipografías y color. que se puede
achicar o agrandar también, y mover en eje X tambien. y se vaya actualizando la vista previa. que la linea de tiempo sea
como la de capcut.»

Contexto: `analisis/EDITOR-RETOQUES-PROGRESO.md` (leer entero primero) · receta `scripts/_RECETAS-MANUAL.md` § EDITOR DE
RETOQUES · página `Downloads/R74/_editor/index.html` (JS sin librerías, db `cambios/<pieza>` version 1) ·
exportador `scripts/artifact/exportar_editor.py` · aplicador `scripts/artifact/aplicar_editor.py` ·
motor de subtítulos `~/.claude/skills/edicion-aroll/subs.py` (ESTILOS l.59, `cfg()` l.147: job > estilo > default;
`colores` por tiempo de palabra l.~640; `mv_zonas` l.~624; `postag()` escribe `\an2\pos(540,y)`).

## 1. Esquema de `cambios/<pieza>` (se AGREGA; lo viejo sigue valiendo)
```
"sub_estilo": {"estilo": "<clave de subs.ESTILOS o null = la de la pieza>", "fs": <px de 1920, null = el del estilo (134)>,
               "x": <centro en px de 1080, null = 540>},
"subs_pos":   [{"t0","t1","y", "x"?}]          // x opcional (centro, px 1080); y = base del renglón (px 1920)
"palabras":   [{"i": <índice en words>, "color"?: "amarillo|dorado|blanco|#RRGGBB", "font"?: "<familia>", "escala"?: 0.6-1.8}]
"colores":    (viejo) se sigue leyendo; la página nueva escribe `palabras` y deja `colores` = [] 
```

## 2. MOTOR (agente A) — archivos: subs.py, aplicar_editor.py
⛔ COPIA PREVIA de subs.py en `_backup-motor/2026-10-11-editor-retoques-v4/` + LEEME (qué cambia, cómo volver) ANTES de tocar.
⛔ Sin las claves nuevas, master.ass BYTE A BYTE igual (verificar con hash en una copia de R74-ad2, como en v1).
- subs.py: clave de job `palabras_estilo: [{"s": <s de la palabra en timeline>, "color"?, "font"?, "escala"?}]` (por TIEMPO,
  tolerancia 0,06 como `_COLW`; `fix_seq` corre índices). Color = lo mismo que `colores` (unificar internamente: `colores`
  sigue funcionando). font → `{\fn<familia>}` en la capa nítida y en las de sombra (las sombras deben seguir la forma);
  escala → `{\fscx<N>\fscy<N>}` en todas las capas. Restaurar al estilo base después de la palabra.
  ⚠ El ancho del renglón lo mide PIL para partir renglones: si una palabra cambia de fuente/escala, medirla con ESA fuente
  (buscar cómo se mide hoy) para que no se salga del cuadro.
- subs.py: `mv_zonas` acepta un 4.º elemento opcional x (centro, px 1080) → `\pos(x,y)`; y job `sub_x` global (default 540).
- aplicar_editor.py: `sub_estilo.estilo` → job `estilo`; `fs` → job `sub`; `x` → job `sub_x`; `subs_pos[].x` → 4.º elemento
  de `mv_zonas` (hoy `mv_zonas_job`); `palabras` → job `palabras_estilo` (s = W[i].s − off, como `colores_job`). Todo eso
  cuenta como cambio de texto → ruta `editar.py --desde subs`.
- Gates: averiguar cuáles se ponen ROJOS con un tamaño/fuente/x no estándar (`tamano_texto`, `texto_estandar`, `subs_vs_guion`,
  `texto_vs_cara_final`, `sub_vs_cabeza_pip`…). Los de CARA/CABEZA no se tocan (no declarables). Para tamaño/fuente: si existe
  un mecanismo de declaración (p. ej. `tamano_ignorar` en `_edicion.json`), que el aplicador lo escriba cuando Leandro eligió
  algo fuera del estándar; si no existe, NO inventar uno: reportarlo.
- Verificar en una COPIA (`cp -r Downloads/R74 Downloads/R74V4`, repuntar root del job como hizo `scratchpad/repuntar.py` si
  hace falta; `FINAL_CLAUDE` a una carpeta del scratchpad): aplicar un cambios.json de prueba con estilo distinto, fs 150,
  x 600, 2 palabras con otra fuente/color/escala y una zona con x. `--seco` primero, después real con `--sin-entregar`.
  Medir el master.ass resultante (tags esperados) y leer 2 cuadros con `leer_frames.py --local` (Python312). Borrar la copia.

## 3. PÁGINA + EXPORTADOR (agente B) — archivos: Downloads/R74/_editor/index.html, exportar_editor.py
### Exportador (agregar, sin romper lo existente)
- `editor.json.estilos_sub`: catálogo desde `subs.ESTILOS` (importar el dict sin ejecutar el script: parsear con ast el literal
  o copiar las claves relevantes): `[{id, font, peso, mayus, sub_bord, sub_shadow, shadow_style, caja}]` + `estandar: "<id>"`.
- `editor.json.fuentes`: familias disponibles para elegir por palabra = las TTF de `EdicionClaude/EDIT/fonts` (o donde las
  busque subs.py) que tengan nombre de familia legible; copiar a `_editor/fuentes/<archivo>.ttf` SÓLO las usadas en el catálogo
  + 6-8 familias útiles (Montserrat pesos, Anton, Poppins, Inter, Bebas si está…), total ≤ 4 MB.
- Por pieza: `<p>_tira.jpg` = tira de miniaturas del proxy limpio (1 cada 1 s, 54×96 c/u, una fila; ffmpeg `fps=1,scale=54:96,tile=Nx1`)
  y `ondas` en `<p>.json` = picos de audio (abs max) cada 0,05 s normalizados 0-1, del entregado o del av (ffmpeg → PCM 8 kHz mono).
  Usar `sistema.sin_ventana.kwargs_sin_ventana()` en todo subprocess.
### Página
- Estilos de subtítulo (inspector al tocar un subtítulo en el monitor o en su pista): selector de estilo (catálogo, marcando
  «estándar de la casa»), tamaño (slider fs 90-200 + número), posición X e Y (arrastre LIBRE en los dos ejes en el monitor +
  números), alcance (esta frase / todo el plano / toda la pieza, como hoy `subpos`).
- Por palabra: clic en una palabra del subtítulo en el monitor o en las fichas de palabras del inspector → fuente (lista de
  `fuentes`), color (blanco, amarillo, dorado + selector libre), escala (60-180 %). Varias palabras con Shift.
- VISTA PREVIA EN VIVO: el monitor dibuja el subtítulo con la fuente real (@font-face a `fuentes/*.ttf`, publicadas junto a la
  página), tamaño `fs*esc`, mayúsculas si el estilo lo pide, borde/sombra aproximados (`-webkit-text-stroke` / text-shadow
  según sub_bord/shadow_style), caja si `caja`. Todo cambio se ve al instante (sin esperar al guardado).
- Aviso suave (no bloquea) si el estilo/tamaño/fuente no es el estándar: «fuera del estándar de la casa».
- LÍNEA DE TIEMPO TIPO CAPCUT (rehacer `renderTL`):
  - columna fija a la izquierda con el nombre de cada pista (ícono + nombre); pistas de arriba hacia abajo: TEXTO (presets +
    cartel) · SUBTÍTULOS (un bloque por chunk de `D.subs`, clic = seleccionarlo) · B-ROLL · ZOOM · VIDEO (pista principal:
    tira de miniaturas `<p>_tira.jpg` de fondo + divisiones finas en los cortes de toma; los TRAMOS como segmentos sobre ella
    con el texto, clic = seleccionar tramo) · AUDIO (forma de onda de `ondas` en canvas).
  - regla de tiempo arriba; cabezal (línea + manija) que cruza todas las pistas; clic/arrastre en la regla = scrub.
  - Ctrl/⌘ + rueda = zoom centrado en el mouse; rueda = scroll horizontal; slider de zoom en la barra.
  - barra de herramientas encima: Deshacer · Rehacer · Partir en el cabezal (b-roll/texto/zoom seleccionado) · Borrar ·
    Imán on/off (pega a bordes de tramo y al cabezal) · duración total.
  - bloques redondeados, color por pista, etiqueta adentro, manijas para recortar, arrastre para mover (lo que ya hay).
  - partir/unir tramos sigue en el panel del tramo (✂ y botones) — ya está hecho.
- Mantener: guardado en db (version 1 + claves nuevas), Avisos, sugeridos de b-roll, «Ver entregado», teclado, tema claro/oscuro
  con tokens (`:root` + `prefers-color-scheme` + `[data-theme]`), ancho de teléfono sin scroll horizontal de la página.
- Verificar: `node -e` new Function sobre el <script>; abrir la página con un servidor local (`python -m http.server` en una
  copia de `_editor/`) NO hace falta mirar capturas: alcanza con que no tire errores (si hay un modo headless disponible,
  usarlo para cargarla y leer la consola; si no, revisar a mano el código de carga).
- Al terminar: copiar `_editor/` (sin `_cache_*`) a `<scratchpad del coordinador>/pub_R74/` — NO publicar (lo hace el coordinador).

## Reglas para los dos
- Ningún archivo se edita desde el shell (hook): Write/Edit. Nada de ventanas de consola. Python del motor:
  `C:/Program Files/Python312/python.exe` cuando haga falta torch/Gemma (`leer_frames.py --local`).
- Otra sesión toca `editar.py`, `cierre_pieza.py`, `entregar.py`, `.claude/agents/editor.md`: NO tocarlos.
- Todo imprevisto → fila en `IMPREVISTOS.md` (formato «(11-10, AGENTE editor-retoques-v4)», ≤550 car.).
- Al final: actualizar `analisis/EDITOR-RETOQUES-PROGRESO.md` (sección «Vuelta 3 / V4») y la receta del `_RECETAS-MANUAL.md`.
- Informe final al coordinador: qué se hizo, qué se verificó (con números), qué falta, imprevistos asentados.
