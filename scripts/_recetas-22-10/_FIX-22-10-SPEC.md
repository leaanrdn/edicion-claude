# FIX 22-10 noche — especificación común (Leandro: «ok a todo», entrega 23:00)

Trabajo en la COPIA `C:/Users/user/Downloads/EdicionClaude-fix/` (git worktree, rama `fix-22-10`). El vigente
`C:/Users/user/Downloads/EdicionClaude/` NO se toca (otra sesión está editando videos con él). Skills: copia en
`C:/Users/user/Downloads/EdicionClaude-fix/_skills/` (edicion-aroll, composicion) — se editan ahí, el coordinador las copia.
Fuentes: inventario `analisis/MIGRACION-PLAYGROUND-2026-10-22.md` · zona segura `C:/Users/user/Downloads/PLAYGROUND/_pg/pruebas/k_ocr/INVENTARIO-ZONA-SEGURA.md` ·
código del PLAYGROUND (sólo lectura) `C:/Users/user/Downloads/PLAYGROUND/Downloads/EdicionClaude/` (rutas `PLAYGROUND/Downloads/...` → volver a `C:/Users/user/Downloads/...`).

## Reglas (todas aprobadas)
- T1 ZONA SEGURA FUERA de todo el sistema: bordes y=0 / y=1920 y costados x=0 / x=1080. Se mantienen los anchos (75 %, 4/5, fracciones).
- T2 Texto no-sub: renglón más largo al 75 % (810 px); CON FONDO la CAJA entera al 75 %. ≤3 renglones. Renglón todo en MAYÚSCULA ≤15 car.; renglón en oración (aunque tenga palabras clave en mayúscula) ≤22 car. Palabra en ROJO siempre MAYÚSCULA. Tope 140 px de alto de mayúscula. Mínimo por tipografía (`scripts/comun/minimo_tipografia.py`). No entra / queda bajo el mínimo → aviso «reescribir más corto», nunca se achica bajo el mínimo. Cartel inicial: ≤30 car. totales en 2 renglones.
- T3 Posición: lado con MÁS aire (casi siempre abajo). ARRIBA = centro del hueco y=0 ↔ límite sup. del pelo; ABAJO = centro del hueco barbilla ↔ y=1920; 2 renglones: el centro del interlineado en ese centro; centro sobre la altura de mayúscula (sin acentos). Hook: pelo más alto / barbilla más baja de TODO el tramo (una sola altura). No entra → otro lado; si tampoco, arriba pisando pelo (nunca frente). Cara detectada en CADA video, a-roll y b-roll con persona (contra lo que SE VE). PANTALLA DIVIDIDA: cartel al centro de la intersección de las dos mitades y SIN sub hasta que sale el cartel. Sub y cartel del mismo lado: primero el sub pegado al cuello, cartel centrado en lo que queda; si no entra, sub oculto durante el cartel.
- T4 Entradas/salidas de texto SIN fundido de alfa, nunca. Apertura por RENGLÓN: sube / baja / izq→der / der→izq; modos «movimiento + recorte» (DEFAULT) y «movimiento solo». La entrada «fundido» sola se elimina (si se pide → default + aviso). Renglón con palabra clave: puede entrar con otra apertura en el momento en que se dice la palabra (timeline/transcripción). Referencia de cómo se ve: `C:/Users/user/Downloads/MUESTRA-APERTURAS/` (scripts `C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/02e38541-ac82-4bd9-88d7-b522d04b10b8/scratchpad/mp4_muestras/aperturas.py`).
- T5 Estilo HOOK palabra a palabra: la palabra más larga al 50-60 % del ancho; el resto con ese mismo tamaño de letra.
- T6 Sub: pegado a cabeza+cuello del lado con más aire; SIN cara medida → ROJO (no y≈1450 por defecto). Sobre b-roll FULLSCREEN = misma altura que el plano anterior (si el anterior era b-roll, la de ese); no en pip/croma. PIP nunca se achica (REGLA DURA). Sub GRANDE/CHICO (85/63 px de «l»).
- T7 Karaoke y k-bold nunca a la vez (gate existente, no tocar).
- T8 Cards: 4/5 o todo el ancho; letra ≥45 px; duran su lectura exacta (≥ max(0,8 s, letras/17)), sin tope de 3 s.
- T9 Presets ugc-dinámico: quedan (sólo se les saca la zona segura).

## Reglas de trabajo
- Sólo tus archivos asignados (otro agente toca los demás). `scripts/_RECETAS.md`: NO lo edites; escribí tus recetas nuevas en `_RECETAS-NUEVAS-<tu-nombre>.md` en la raíz de la copia.
- Portar a mano lo del PLAYGROUND: el vigente avanzó en esos archivos; nunca copies el archivo entero encima.
- Probar SIN tocar lo entregado: `py_compile` + correr gates (sólo leen) sobre piezas entregadas (`C:/Users/user/Downloads/FOUNDER/FOUNDER-H59-RENOVADA-3/adN`, `FOUNDER-H60-RENOVADA-4/adN`, `FOUNDER-H46-TRES-RAZONES/ad9`) y renders de prueba con salida en tu scratchpad. Verificá que se ejecuta el código de la COPIA (imprimí `__file__`); algunos scripts tienen la ruta del vigente fija: no la cambies, usá `PYTHONPATH=C:/Users/user/Downloads/EdicionClaude-fix`.
- Nada de ventanas de consola (`creationflags=0x08000000`). No `git commit` (lo hace el coordinador). Tiempo: 60 min; si no llegás, dejá lo hecho compilando y reportá lo que falta.
- Respuesta final ≤15 renglones: archivos tocados · qué hace cada cambio · cómo lo probaste (verde/rojo) · lo que falta · «Imprevistos asentados» (fila en `IMPREVISTOS.md` de la copia, «(22-10, editor)»).
