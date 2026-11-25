# SISTEMA-Y-PROTOCOLO — reglas PISADAS (archivo)

Sacadas por `scripts/sistema/archivar_pisadas.py`. NO son vigentes: la vigente está en `reglas/SISTEMA-Y-PROTOCOLO.md`.

### Dónde vive cada renovación — era la línea 181

(PISADO 24-10 → reglas/SISTEMA-Y-PROTOCOLO.md § Dónde vive cada renovación: se borran sólo los MEDIOS, queda el texto) ⛔ **LOS PROYECTOS DE CLIPS SE BORRAN AL CERRAR, Y ESO CAMBIA QUÉ SE PUEDE REHACER** (2026-08-26,
Leandro: *«elimina del dispositivo las 6 renovaciones más antiguas»* · *«ya están en un drive»*).
Se borraron del disco **R35, R40, R41, R42, R46 y R47** (12,6 GB) — y R29-R34 y R36-R39 ya no
estaban. **De una tanda cerrada sobreviven en el disco tres cosas y ninguna es un clip:** el
entregable en `FINAL CLAUDE/`, el guión en `guiones/R<NN>-<DIA>/` y el **b-roll publicado** en
`_EXCLUSIVOS/` — que es exactamente para lo que existe el paso de copiar el b-roll al banco al
cerrar. Todo lo demás vive en el Drive del cliente.
⚠ **Consecuencia operativa:** re-editar una pieza vieja **ya no es correr `build.py` de nuevo** —
hay que bajar sus clips del Drive primero. Un `job.json` viejo apunta a rutas que no existen.
Antes de prometer un retoque sobre una tanda cerrada, mirar si su carpeta sigue en `Downloads/`.

### Tope de agentes por memoria (07-10) — era la línea 583

(PISADO 24-11 → editar = coordinador Opus 5.5 medium, una pieza por vez, SIN agentes) Leandro 07-10 aprobó bajar el tope de agentes simultáneos de 4 a 3 (2 cuando alguno corre MatAnyone/rembg o Whisper). Medido: RAM 15,2 GB, archivo de paginación de 29 GB en un disco C con 34 GB libres; con 4 agentes + VS Code + Brave la memoria comprometida llegó a 41,5 de 43,6 GB y Claude Code mostró «event-loop-stall» de 1-17 s con muchos fallos de página y terminó con el código 3221226505 (cierre forzado). Chequeo antes de lanzar: memoria comprometida < 85 % (SIN PowerShell: python con `ctypes` `GlobalMemoryStatusEx`, comprometida = `ullTotalPageFile − ullAvailPageFile` sobre `ullTotalPageFile`; o `psutil.swap_memory()` + `virtual_memory()`). Ayuda: cerrar navegador y ventanas de Claude/VS Code sin uso, liberar disco (backups `_bak_*` de piezas ya aprobadas, `edit/_old`, temporales) y reiniciar al terminar una tanda. (Leandro 07-10: «si (bajar a 3 agentes a la vez, 2 si pesados)»)

### Tope de agentes por memoria (07-10) — era la línea 585

(PISADO 21-10 noche y 24-10 → máximo 3, § Agentes) (11-10, Leandro «más máquina en paralelo») Tope SUBIDO: ≤4 agentes `editor` a la vez (≤3 si alguno corre MatAnyone/rembg/Whisper). El gate de RAM NO cambia: commit < 85 % antes de lanzar otro (Leandro: «RAM a 85 %») [PISADO 10-11: 90 %; se mide SÓLO con `python scripts/comun/ram_commit.py`, ver § Agentes]. Los renders siguen haciendo cola por la GPU. Medir en la próxima tanda si se cae algo por memoria; si se cae, volver a 3. (Leandro 11-10: «pushea esfuerzo/maquina → más máquina en paralelo · RAM a 85%»)

### Tope de agentes por memoria (07-10) — era la línea 589

(PISADO 24-11 → editar sin agentes, una pieza por vez) (15-10, R75-H19) Al editar una renovada, el OBJETIVO son 3 agentes `editor` trabajando A LA VEZ (no 1-2 esperando). Si una pieza espera una decisión de Leandro (música, «pasalo»), se adelanta igual lo que no depende de ella (editar hasta el cierre con lo provisorio sin entregar; preparar el arreglo en el PLAYGROUND) para no dejar un lugar libre. Siguen: 1 sola con GPU a la vez y commit de RAM < 85 %. (Leandro 15-10: «recuerda 3 agentes a la vez al editar renovada») (22-10) no hay más PLAYGROUND: lo acordado va directo al vigente; cada cambio en una rama de git + respaldo en GitHub

### Tope de agentes por memoria (07-10) — era la línea 591

(PISADO 24-10 → máximo 3 editores, § Agentes) (16-10, R75-H19) Siempre se empuja el TIEMPO: los 3 `editor` son el piso, no el techo. Si un 4.º agente acelera la tanda (separar la cola de un agente que tiene 2 piezas en serie, preparar la pieza siguiente mientras otra cierra, gates o transcripción de otra pieza), se lanza sin preguntar, dentro del tope (≤4; ≤3 si alguno corre MatAnyone/rembg/Whisper) y con commit de RAM < 85 %. Si la RAM está arriba: decirle a Leandro qué cerrar (medido 16-10 01:00: commit 96 %, Brave 6,9 GB en 26 procesos) y lanzarlo apenas baje. (Leandro 16-10: «siempre es pusheando en tiempo. entonces puedes lanzar un agente más si lo hace rápidamente también»)

### Control de contexto automático (08-10) — era la línea 595

(PISADO 24-11 → editor (si se usa): 350 k / 100 pasos) (08-10, Leandro aprobó `analisis/PROPUESTA-CONTROL-CONTEXTO.md`: «OK, en sesión nueva») El gasto es PASOS × CONTEXTO releído; «cortar a ~100 pasos» no lo medía nadie (b2bdab36: 364 pasos, 140 M del coordinador). `.claude/hooks/control_contexto.py` (UserPromptSubmit + PostToolUse + PreCompact + SessionStart «compact», en `.claude/settings.json`) lee el transcript .jsonl de forma incremental (estado en `~/.claude/control_contexto/`), cuenta pasos (message.id) desde la última compactación y toma el contexto del último paso (input + cache_creation + cache_read). COORDINADOR (⛔ 24-11 Leandro «350000, no menos»; pisa 200/250 k y los pasos): ≥330 k → una línea «planificá el corte»; ≥350 k → «checkpoint + corte en el próximo PUNTO SEGURO» (se repite cada 15 pasos). Punto seguro = ningún editar.py/render/`--aplicar` corriendo. Con agentes en curso → pedirle a Leandro `/compact` (verificado 08-10 en 0593267c y b2bdab36: 6 de 6 agentes en curso al compactar avisaron después); sin agentes → checkpoint y sesión nueva con la cola + `estado_reno.py`. CHECKPOINT: el PreCompact escribe solo `<proyecto>/_CHECKPOINT-AUTO-<dd-mm-HHMM>.md` (agentes con id · [TAREA] · estado terminado/EN CURSO/CORTADO · última acción; últimos 6 pedidos; `estado_reno.py` del proyecto nombrado; filas «COMPLETAR»); a mano: `python .claude/hooks/control_contexto.py --checkpoint <session_id>`; después de compactar, el SessionStart dice dónde quedó. AGENTES (los hooks del proyecto corren dentro de los subagentes con `agent_id`/`agent_type`; su transcript es `<sesión>/subagents/agent-<id>.jsonl`): ≥320 k o ≥120 pasos aviso, ≥380 k o ≥150 «TOPE DEL AGENTE» → el `editor` termina el comando en curso, deja `_INFORME.json` con `"parcial": true` (`quede_en`, `falta`, `siguiente_comando`) y responde «parcial»; el coordinador lanza OTRO editor con la ficha y ese parcial (editor.md 0.ter). Medido sobre 214 agentes de 6 días: 16 pasan ese tope y gastaron 275 M de 2.564 M después de él. Umbrales en constantes arriba del script; `--probar <transcript> [--agente]` dice en qué paso avisa/ordena; `--estado <session_id>` el contexto actual. (Leandro 08-10: «OK, en sesión nueva (aprobó analisis/PROPUESTA-CONTROL-CONTEXTO.md); 08-10: «armá el control de contexto»»)

### Reglas traídas del índice (2026-10-09) — era la línea 615

- (PISADO 24-11 → editar = coordinador Opus 5.5 medium, sin agentes) ⛔ **Editar = SIEMPRE con agentes** (Leandro 26-09: *«siempre al editar debes hacerlo con agentes»*): agente `editor` (Sonnet, `.claude/agents/editor.md`), una pieza por agente, ⛔ **≤2 agentes a la vez** (31-10, § Agentes; antes ≤3, 07-10, era ≤4; más = la RAM de 15 GB se llena: MemoryError, Claude Code colgado/cerrado — ver «TOPE DE AGENTES»), ⛔ **brief = la FICHA** (`python scripts/guion/ficha_pieza.py <T> <p>` → `<T>/<p>/_FICHA.md`, y el hilo principal completa «DECISIONES DEL COORDINADOR» con lo nuevo y los NÚMEROS antes de lanzar; el agente lee sólo eso — auditoría 27-09); guión, criterio y decisiones nuevas = Opus en el hilo principal. (El piloto en el hilo principal ya se HIZO el 30-09 con R2-GON ad7 — `OPTIMIZACIONES-LEDGER.md`; se edita con agentes.)

### Reglas traídas del índice (2026-10-09) — era la línea 625

- (PISADO 24-10 → reglas/SISTEMA-Y-PROTOCOLO.md § Reglas traídas del índice: NO FALLAR > velocidad/volumen > tokens) **Prioridad (Leandro 27-09): NO FALLAR > tokens > tiempo**; los estimados, medidos o rotulados como estimados.

### Reglas traídas del índice (2026-10-09) — era la línea 640

- (PISADO 10-11 → CLAUDE.md «Google Flow»: Claude genera con Claude in Chrome) ⛔⛔ **Google Flow: NINGUNA conexión automática** (Leandro 08-10: Google le marcó «actividad sospechosa/inusual»; «elimina cualquier conexión con google flow»): perfil `~/.flow_perfil` BORRADO y los scripts que abrían Flow (`generar`, `flow_runner`, `login`, `importar_sesion`, `descubrir`, `_comun`) fuera de servicio en `scripts/flow/_DESACTIVADO-08-10/` (`.off`). Leandro genera los clips A MANO en Flow; nunca abrir Flow con Playwright/camoufox/Chrome MCP ni copiar su sesión de Google. Siguen `flow_ids.py` (nombre = id) · `cola.py` · `elegir.py` (locales). Detalle `reglas/BLOQUES-Y-GENERACION.md` § Generación automática. 🔓 26-10 (Leandro): EXCEPCIÓN PILOTO — Claude in Chrome en su Chrome real, programa dentro de la pestaña, Leandro mirando · ✅ después del piloto: EXTENSIÓN PROPIA «Cola Flow» (`scripts/flow/extension/`, rama `flow-extension`; Chrome real, Leandro mirando, Lite LP 0 puntos, frena ante costo/desafío); el resto sigue prohibido (mismo §).

### Reglas traídas del índice (2026-10-09) — era la línea 641

- (PISADO 31-10/10-11 → RAM < 90 %) ⛔⛔ **TOPE DE AGENTES `editor` A LA VEZ = 3, y 2 cuando hay recorte MatAnyone/rembg o Whisper en curso** (Leandro 07-10; pisa el «≤4»): la PC tiene 15,2 GB de RAM y con 4 agentes la memoria comprometida llegó a 41,5/43,6 GB → Claude Code se congela («event-loop-stall», majflt) y se cierra con el código 3221226505. Antes de lanzar uno más: **`python scripts/comun/ram_commit.py`** (12-11, UNA línea: «commit 67 % · OK lanzar (< 90)» rc 0 / «… · ESPERAR (≥ 90)» rc 1). El tope es UNO: `UMBRAL_COMMIT_PCT` ← `scripts/comun/decisiones/ram_commit.json` (90 % desde el 10-11, antes 85); nunca medir a mano, con PowerShell/`Get-CimInstance` ni copiar el número en otro script (`from comun.ram_commit import puede_lanzar`). ⭐ **Whisper va de a UNO por el sistema** (07-10): todo Whisper se carga con `scripts/comun/gpu_lock.py::cargar_whisper` (turno de uno en la máquina, espera en vez de cargar otro en CPU; carga directa 6,9 GB en vez de 11,7); script nuevo nunca `whisper.load_model`; quién lo tiene: `gpu_lock.py --estado`.

### Reglas traídas del índice (2026-10-09) — era la línea 645

- (PISADO 24-10 → sólo los MEDIOS; queda el texto, § Dónde vive cada renovación) **Tandas cerradas se borran del disco** (R29-R42, R46, R47): re-editar una vieja = bajar sus clips del Drive primero.

### Reglas traídas del índice (2026-10-09) — era la línea 660

(PISADO 24-11 → § Prioridad y jerarquía de reglas (24-11): VELOCIDAD > TOKENS > NO FALLAR) (24-10, Leandro) Prioridad: NO FALLAR (calidad y piezas DIFERENTES) > velocidad/volumen > tokens. PISA el «NO FALLAR > tokens > tiempo» del 27-09. Los estimados siguen rotulados como estimados. (Leandro 24-10: «§13 prioridades: «corrige». CLAUDE.md pasa a «NO FALLAR (calidad y piezas DIFERENTES) > velocidad/volumen > tokens».»)

### Agente trabado → Opus 5.5 high (13-10) — era la línea 713

(PISADO 22-11 → HERRAMIENTA = Opus high) ⛔ **26-10 (Leandro, ESTRATEGIA chat 6): agentes de HERRAMIENTA = Opus 5.5 con `effort: "xhigh"`.** Todo agente `[TAREA: HERRAMIENTA · …]` que construye o arregla scripts, extensiones o apps del sistema se lanza con `model: "opus"` + `effort: "xhigh"`. La EDICIÓN de piezas (`editor`), las correcciones, PDF, análisis y transcripciones siguen en SONNET (regla del 04-10). Única vez en `effort: "max"`: la extensión Cola Flow v2 (26-10, «sólo esta»). Costo medido 26-10: arreglo de script en Sonnet 73 k · extensión v1 en Opus 351 k, contra ≈66 M de una tanda editada (H61). (Leandro 26-10: «el arreglo de scripts que sea con Opus 5.5 Xhigh → ¿permanente para herramientas (scripts y extensiones), edición sigue Sonnet? → «si»»)

### Agente trabado → Opus 5.5 high (13-10) — era la línea 715

(PISADO 22-11 → HERRAMIENTA = Opus high) ⛔⛔ (28-10, Leandro, PERMANENTE) ANIMACIONES / VISUALES HECHOS CON CÓDIGO = agente OPUS 5.5 MAX (tool Agent con `subagent_type: "herramienta-max"` + `model: "opus"`; ⛔ NUNCA dentro de un Workflow: ahí el env `CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL=sonnet` pisa el `model: opus` del agente y corre en SONNET — medido 28-10; el Workflow le devuelve el visual al coordinador), NUNCA Sonnet («Sonnet es pésimo para ese laburo»). Entra: placas (onda, contador, mapa, gráficos), íconos animados/tachados (`iconos_tachados.py`), flechas, cards animadas, Remotion/HyperFrames, todo asset visual que se genera o re-renderiza con un script. El agente `editor` (Sonnet) sólo ARMA con `editar.py` el asset ya hecho (ruta + tiempos en su brief). Pedido: `[TAREA: HERRAMIENTA · <pieza> visual]`. Pisa el `xhigh` del 26-10 sólo para lo visual. (Leandro 28-10: «si vas a crear animaciones/visuales con código, hazlo con agentes opus 5.5 MAX, ya que sonnet es pésimo para ese laburo»)

### Agentes — era la línea 799

(PISADO 31-10 → máximo 2, ver abajo) (21-10 noche, Leandro — PISA el «≤4 a la vez» del 11-10) MÁXIMO 3 agentes `editor` a la vez, siempre (la máquina anda lenta con 4). Si hay 4 corriendo, no se lanza otro hasta que queden ≤2. Sigue el «3 si hay MatAnyone/rembg/Whisper» como tope (ahora es el tope general) y el commit de RAM < 85 %. (Leandro 21-10: «SOLO 3 AGENTES A LA VEZ PORQUE ANDA LENTA LA MAQUINA») (Leandro 21-10: «SOLO 3 AGENTES A LA VEZ PORQUE ANDA LENTA LA MAQUINA»)

### Rojos: muestra a Leandro (26-10) — era la línea 818

- **(PISADO 24-11 → editar y corregir SIN controles) Gate NO declarable + OK de Leandro sobre la muestra = se entrega** (pisa «rojo = no se entrega, ninguna línea aceptado vale» SÓLO en este caso): `edit/rojos_entrega.json` {gate: {"lineas": [líneas «!!» exactas], "nota": "Leandro DD-MM vio MUESTRA-… y lo aceptó"}}. Vale por pieza y por cuadro (±1); si otro render mueve el rojo, vuelve a frenar y va otra muestra. Sin su OK, sigue sin entregarse. El coordinador NO acepta solo un no declarable.
