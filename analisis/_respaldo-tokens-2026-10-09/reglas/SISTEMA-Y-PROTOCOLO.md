# SISTEMA Y PROTOCOLO

> **Leer cuando:** El protocolo completo de sesión, el mapa de skills, dónde vive cada cosa, tooling, MCP. Casi todo está resumido en CLAUDE.md: abrir sólo si hace falta el texto entero.
> Texto completo de cada regla, movido de `CLAUDE.md` el 2026-09-25 (ahí queda UNA línea por regla).
> Si una línea de `CLAUDE.md` y este texto discrepan, **manda este texto**. Regla nueva de este tema → acá.


**Si el pedido es una renovación / tanda / "los 10 creativos del día" / llega un brief
`MENTRA_INFO_EDITOR_*`: invocá `/renovacion` y seguí ESE playbook. No improvises el orden.**

Y pase lo que pase, estas cinco no se negocian — se rompen en silencio y se ven recién en las métricas:

| # | Regla | Cómo se verifica |
|---|---|---|
| 1 | **La CANTIDAD DE GOTAS no va en el guión** (⚠ cambió el 2026-08-13 — era lo contrario; salvo TEXTO DEL CLIENTE, que no se toca) | `qa_tanda.py` gate LÉXICO |
| 1.bis | **El cuerpo NUNCA enumera los activos uno por uno** | `qa_tanda.py` gate 7/7 |
| 2 | **El PROBLEMA nombrado en los primeros 3 s del hook (35 fonemas)** (⚠ 2026-08-17) | `qa_tanda.py` gate CONTEXTO |
| 2.bis | **"El pitido" / "el zumbido en el oído"** en DOLOR y cuerpo — en el HOOK vale también "tinnitus" | `qa_tanda.py` gate LÉXICO |
| 3 | **Formato distinto por renovación**: BASE × DINÁMICA × ÁNGULO no se repite contra la tanda anterior | `qa_tanda.py` gate VARIEDAD |
| 4 | **Ritmo parejo dentro del creativo**: ≤20 % de dispersión de fonemas entre sus bloques · el CUERPO va por **CRITERIO** (estándar 112-119 desde el 27-09 —antes 105-112— · alternativo 102-107, declarado; fuente única `fonemas.ESTANDAR`) | `qa_tanda.py` gate RITMO |
| 5 | **La toma del gotero**: cabeza derecha, **boca CERRADA** (⚠ cambió el 2026-08-24), cero gotas cayendo | a ojo, por frame |
| 6 | **El HOOK da el MÍNIMO DE CONTEXTO** (⚠ relajado el 2026-08-13: las 3 patas ya NO cortan) | `qa_tanda.py` gate CONTEXTO |
| 7 | **El CTA es el genérico de los winners** («tenés el link abajo»), no uno por pieza | a ojo, y exento en los n-gramas |

| 8 | **Lo que el guión DICE está en cuadro** — 8 ejes, revisados ANTES de promptear | `qa_coherencia.py --ficha` |

🔍 **VERIFICADORES: `scripts/verificar/`** (2026-09-23), parametrizados por `<tanda> <pieza>` —
`ver_freeze` · `aire_bloques` · `que_dice` · `tramos_broll` · `banco_libre` · `hoja_escasos` ·
`parchar_job` (parchea un job sin re-armarlo) · `salud_sistema`. ⛔ **Ninguno va al scratchpad**
(es temporal: así se perdió `asmr61.py`) **y ninguno con rutas adentro.**
📋 **El b-roll de las 14 referencias, plano por plano + el banco contra el ledger:
`analisis/R64-R65-BROLL-Y-ENCUADRE.md`.**

🔧 **SI ALGO SALIÓ RARO Y NO SABÉS POR QUÉ: `IMPREVISTOS.md`** (raíz, 2026-09-23). Índice de
**síntoma → causa → qué hacer** con todo lo que rompió **en silencio** alguna vez: el proceso
termina bien, los gates dan verde, y el defecto aparece en el entregable. No se lee entero — se
busca el síntoma. Cubre el instrumento que miente (`-ss` devolviendo el mismo cuadro, medir sobre
`av_nosubs` en vez del entregable), el motor (aire, fade, ancla, luces, LUFS), el mapeo de clips a
bloques (**score <0,35 = el clip no es de ese bloque**), la ruta, el banco de b-roll y el costo
por round-trip. **Todo imprevisto nuevo se agrega ahí**, y sólo deja UNA línea acá.

⛔ **CADA EDICIÓN VA EN SESIÓN NUEVA, guiada por `Downloads/<TANDA>/_SIGUIENTE-SESION.md`** (2026-09-23):
se hace la próxima tarea PENDIENTE y **antes de terminar se actualiza ese archivo** (✅ + Novedades).
Memoria `cola-de-trabajo-por-sesion`.

⚡ **PARA EDITAR UN CREATIVO NO SE IMPROVISA NADA: `RUNBOOK-EDITAR-ADN.md`** (raíz, 2026-08-15).
Es la tarea más repetida del estudio y ahí está la **secuencia literal** de los 8 pasos —
transcribir → la cuenta de guiones vs. bloques → adoptar → job → build → subs → fx → cerrar— con
cada trampa donde muerde (el fix dict que envenena, el ledger que frena el build, el `mv` que tapa
el prop, los parches de timeline que el diccionario no puede). Existe para **no re-derivar el
proceso cada vez** y para que un modelo menos potente lo ejecute sin reconstruirlo. Su apéndice
tiene la tabla de **qué declarar cuando un gate se pone rojo** según la pieza esté filmada o no.

**Un solo comando corre TODOS los controles (qa_tanda + qa_cruzado + sync_bloques +
qa_prompts_imagen + **pdf_config** + **qa_coherencia** + **qa_calco**), imprime solo lo rojo y
sale con código 1 si algo falla:**

```bash
python qa_reno.py guiones/R<NN>-<DIA>/         # y --fijar cuando la tanda queda cerrada
```

Y dos reglas de flujo que salen de comparar R35 con R36: **la matriz + los 10 hooks se muestran
a Leandro ANTES de escribir los bloques** (corrige sobre lo concreto, no sobre el plan), y **el
doc de bloques SE GENERA con `armar_bloques.py`**, nunca a mano.

**Y CUANDO LLEGAN LOS CLIPS, LA PRIMERA CUENTA ES `guiones DISTINTOS` (deduplicados por diálogo)
CONTRA `bloques`** (2026-08-14): si coinciden, la pieza está completa y **toda diferencia contra el
.md es una edición manual de Leandro al generar — se ADOPTA** (guión + `raw` del spec), no se
reporta; si son menos, falta material, pero **un bloque puede faltar a propósito: preguntar**. Lo
imprime `qa_clips_generados.py`. Contar archivos no sirve: un duplicado tapa un faltante.
Memoria `clips-distintos-vs-bloques`.

**TODO IMPREVISTO SE INCORPORA AL SISTEMA** (Leandro, 2026-08-14; **enrutado el 2026-09-23**).
Un modo de falla nuevo o una verificación que salió sobre la marcha se guarda **siempre**, hasta
el más mínimo — pero **dónde** importa, porque `CLAUDE.md` viaja en cada request y `IMPREVISTOS.md`
no. El orden es:

| va a… | cuándo | forma |
|---|---|---|
| **el GATE** | si se puede medir | que lo corte solo; es lo único que no depende de acordarse |
| **el DEFAULT del motor** | si el arreglo era un flag a mano | un flag que hay que recordar vuelve a fallar |
| **`IMPREVISTOS.md`** | **siempre** | fila **síntoma → causa → acción**. El síntoma es lo que se VE |
| el **paso del playbook** | si es orden de ejecución | `RUNBOOK-EDITAR-ADN.md` |
| **`CLAUDE.md`** | sólo si rompe **en silencio** | **UNA línea** + puntero a `IMPREVISTOS.md`. ⛔ Nunca el detalle |
| **memoria** | el porqué | para que no se re-derive el criterio |

⚠ **Lo que sólo vive en una memoria se pierde**, porque nadie la lee en el momento exacto; y lo
que se escribe entero en `CLAUDE.md` se paga 2.700 veces por sesión. Por eso el detalle va a
`IMPREVISTOS.md`, que se abre cuando hace falta.
⭐ **Y el objetivo es que un modelo MENOS POTENTE sea competente**: por eso las filas se escriben
desde el **síntoma observable**, no desde el diagnóstico — no hace falta *darse cuenta*, hace
falta *buscar*. Memoria `correcciones-centralizadas`.

⛔ **Y EL EJEMPLO DE LA REGLA SE AUDITA COMO LA REGLA** (2026-08-19). Cuando una regla trae un
ejemplo, **el ejemplo se convierte en plantilla y se copia literal**, así que un ejemplo malo se
propaga más rápido que una regla mal escrita. Medido: la regla «el cuerpo no enumera los activos»
daba como forma correcta *«los siete que tu oído dejó de recibir»* — con el defecto adentro —, y
salió idéntico en **tres bloques** de la misma tanda. No fue descuido: fue obediencia.
**Al escribir o editar una regla con ejemplo, el ejemplo pasa por el gate que esa regla usa.**
Memoria `el-numero-lleva-su-sustantivo`.

**Nada se entrega con un gate en rojo** — y desde el 2026-08-14 eso vuelve a ser cumplible después
de editar: cuando la tanda ya está filmada y el .md fue sincronizado con lo dicho en cámara, los
gates de **ritmo** y **n-gramas** pasan a medir el pasado y quedaban rojos para siempre. Se
declaran con **`YA GENERADO:`** (fonemas/qa_tanda) y **`FRASE EXENTA:`** (qa_cruzado) en la sección
de la pieza: pasan, **se imprimen en cada corrida**, y el defecto se corrige **regenerando el
clip, nunca reescribiendo el bloque**. Memoria `ya-generado-el-gate-mide-el-pasado`.

El detalle vivo está más abajo (§Reglas duras), en `FEEDBACK-GONZA.md` (auditorías) y en `MENTRA-METRICAS.md`.

---


Producción de creativos verticales (video-use + hyperframes) para 3 marcas. El grueso: guiones
`.md`, scripts Python de edición determinística, banco de b-roll, música y fonts. Cada tarea suele
combinar VARIAS skills (una da los hechos, otra el arco, otra el formato de prompts, otra edita).
El detalle vivo (proyectos, correcciones, decisiones) está en la **auto-memoria `MEMORY.md`** —
leerla siempre; esto es solo el mapa. El **mapa maestro exhaustivo** (todo el sistema ordenado:
pipeline, formatos, b-roll, subs, convenciones, tooling, renovaciones) está en **`SISTEMA.md`**.

⭐ **Y si lo que falta es el MODELO MENTAL —cómo encaja todo, no cuál es la regla— está en
`ARQUITECTURA.md`** (2026-09-22): las tres raíces (repo · motor en `~/.claude/skills` · datos en
`Downloads`), el ciclo de vida brief→entregable, la cadena de artefactos de `adN/edit/` y **cuál
manda** (el job; el timeline es derivado), qué mide cada control y cuándo corre, las invariantes,
y **lo que el sistema NO tiene** (ni git, ni tests de los gates, ni validación contra ROAS).
Se lee una vez. Los cinco docs se rutean en su tabla de arriba.


## Marcas
- **Mentra Labs** — gotero sublingual para el tinnitus (30+). Fuente de verdad: `/marcas`.
- **Zilvora** — auriculares traductores IA. Fuente de verdad: `/marcas` (`guiones/ZILVORA-PROYECTO.md`).
- **MimoPet** — saco-cama para gatos (ver memoria `mimopet-reno-broll`).


## Skills por función (reorganizadas 2026-07-24: 16 → 8, se combinan)
**Hechos / verdad de marca:** `/marcas` — fichas Mentra + Zilvora (+puntero MimoPet): activos,
dosis, packs, reglas de copy. NO inventar datos; salen de acá.
**Arco de guión:** `/estructura-guion-lalanne` — 6 bloques (HOOK MIEDO→DOLOR→SEMILLA→PRODUCTO→PRUEBA→OFERTA).
**Copy/ángulos:** `ugc-hook-generator` · `ugc-microsegmentacion`.
**Prompteo (genera prompts, NO edita):** `/prompteo` — los 4 formatos en una skill:
§1 AVATAR UGC (bloques 112-119 fonemas desde el 27-09) · §2 DUALCAST (Q&A voz en off + avatar) ·
§3 3D ANIMADO (Nanobanana Pro + Veo 3.1, sin texto) · §4 2D CREMA (con texto en pantalla).
**Edición (pipelines determinísticos ffmpeg):**
- `/edicion-aroll` — TODO el pipeline a-roll: §1 LA RUTA (orden fijo one-shot) · §2 MOTOR
  build.py/subs.py (spine + subs u7) · §3 COREOGRAFÍA b-roll (gatillos + suggest_broll.py +
  ledger) · §4 TRANSICIONES (xfade suaves + light-leak 2.4x estándar).
- `/ugc-broll-ad` — el OTRO pipeline: VO sobre b-roll mudo.
- `/croma-pip` — §1 técnica croma→PIP esquina · §2 formato doctor animado (cronología 30 días).
- `/video-use` · `/hyperframes` (+ familia) — edición libre / motion graphics.
**Los dos ejes de toda decisión visual (se invocan juntos, no se reemplazan):**
- `/composicion` — **el ESPACIO**: dónde va cada elemento, de qué tamaño, con cuánto aire,
  con qué contraste medido sobre el material. Gate `qa_composicion.py`.

## Tooling propio (scripts Python)
⛔ **El detalle de cada script propio (qué hace, flags, cuándo corre en el pipeline) se movió a
`TOOLING.md`** para bajar CLAUDE.md del límite. **Leer `TOOLING.md` antes de usar un script que no
recordás de memoria.** El gate único sigue siendo `python qa_reno.py guiones/R<NN>-<DIA>/`.

## Dónde vive cada renovación
**Cómo NOMBRA Leandro las tandas y cómo habla (05-10).**
- Numera por el orden de los zips que sube al Drive («RENOVADA 5/6», «r70 y r71»), no por nuestra R siguiente libre. El 05-10 «editá R70 y R71» eran los REHOOKS, que viven en R72/R73.
- Ante una R sin material en disco: `ls Downloads/R7*/` + las colas, ver qué tanda tiene material o pedido abierto, y confirmar en UNA pregunta con las opciones concretas.
- Dicta por voz: «Rejux» = rehooks, «jingo» = Ginkgo.
- Los mensajes que llegan cortados a mitad de un turno («..deben aparecer», «rehooks») continúan el anterior.
- Una tanda de REHOOKS no tiene `guiones/R<NN>/`. Su estado vive en `Downloads/R<NN>/_SIGUIENTE-SESION.md` y el plan en `Downloads/R72/_REHOOK-PLAN.json`, que sirve para las dos.
- Entrega en Drive: MENTRALABS (`1X9XCflWb5Td3cTFzMQM8dRrVRw9tDHop`) › `R<NN>` › subcarpeta (`rehooks`). Subir con `scripts/drive/servir_cors.py` (`scripts/_RECETAS.md`).

**Una tanda = una carpeta: `guiones/R<NN>-<DIA>/`** con TODO su papeleo junto (guión · bloques de
avatar · producción · VO · b-roll · config del PDF). Los nombres de archivo no cambiaron —siguen
siendo `mentra-rNN-<dia>-*`—, solo viven adentro de su carpeta.
⛔ **EXCEPCIÓN: el PDF de presentación va SIEMPRE a `Downloads/`** (2026-08-13) — es el único
archivo de la tanda que se abre y se manda por fuera del repo, así que vive donde se lo busca.
Lo **fuerza `pdf_reno.py`** ignorando el `"out"` del config (hay 15 configs viejos apuntando a la
carpeta de su tanda y no hay que tocarlos), y **`ordenar_renovaciones.py` ya no lo mueve** — era
el que lo metía adentro, así que sin eso el orden se deshacía en la corrida siguiente.
Memoria `presentacion-pdf-guiones`.
El índice de todas las tandas, con estado y qué videos faltan, es **`guiones/_RENOVACIONES.md`**.

⛔ **LOS PROYECTOS DE CLIPS SE BORRAN AL CERRAR, Y ESO CAMBIA QUÉ SE PUEDE REHACER** (2026-08-26,
Leandro: *«elimina del dispositivo las 6 renovaciones más antiguas»* · *«ya están en un drive»*).
Se borraron del disco **R35, R40, R41, R42, R46 y R47** (12,6 GB) — y R29-R34 y R36-R39 ya no
estaban. **De una tanda cerrada sobreviven en el disco tres cosas y ninguna es un clip:** el
entregable en `FINAL CLAUDE/`, el guión en `guiones/R<NN>-<DIA>/` y el **b-roll publicado** en
`_EXCLUSIVOS/` — que es exactamente para lo que existe el paso de copiar el b-roll al banco al
cerrar. Todo lo demás vive en el Drive del cliente.
⚠ **Consecuencia operativa:** re-editar una pieza vieja **ya no es correr `build.py` de nuevo** —
hay que bajar sus clips del Drive primero. Un `job.json` viejo apunta a rutas que no existen.
Antes de prometer un retoque sobre una tanda cerrada, mirar si su carpeta sigue en `Downloads/`.

**Lo que NO se movió:** los clips y proyectos de edición (`Downloads/<PROYECTO> MENTRA/adN/`) y los
videos finales (`Downloads/FINAL CLAUDE/`) — pesan GB y los `job.json` guardan rutas absolutas.
Cada carpeta de proyecto tiene un **`_QUE-ES.md`** que dice de qué tanda es (los nombres no lo
dicen: `DOM2 MENTRA` es R33, `SAB1 MENTRA` es R32, `RENO 27-7 MENTRA` es **R29**).

**Vocabulario de Leandro y entregas (04-10, repuesto tras el rewind de 08:35):**
- **`Downloads/` = la carpeta de acceso fácil de Leandro**: todo lo que tiene que USAR o VER va ahí con nombre fijo — muestras (`MUESTRA-<T>-<p>-<tema>-A/B/C.mp4`), docs de producción (`MENTRA-R<NN>-…-PRODUCCION.md/.pdf`), música (`<T>-<p>-MUSICA.wav`), extractos (`…-MUSICA-9s.wav`, sin pisar el completo). Herramienta: `scripts/entregar.py`. Los videos finales van a `Downloads/FINAL CLAUDE/` (Leandro 04-10: «están perfectos»).
- **Muestras de opciones**: se copian TODAS juntas, o en el mismo mensaje se dice cuáles faltan y quién las arma (R68-ad5: vio sólo la C).
- **doc madre** = el `.docx` de GUIONES del cliente: `Downloads/R<NN>/_referencias/MENTRA_RENOVADA_REFERENCIAS_N__final_.docx` (se lee su `.docx.md`; un `GUION N` por referencia jjN). Manda sobre todo lo nuestro (VO, guión, carteles verbatim). NO es el doc de producción (`Downloads/MENTRA-R<NN>-…-PRODUCCION`), que generamos desde el madre.
- **«VIDEO VISUAL — NO lleva guion, lleva TEXTOS EN PANTALLA»** en el doc madre = slideshow SIN VOZ con esos textos verbatim (`slideshow.json`, `"sin_voz": true`), no un guión faltante (R68-c7).
- **«el audio» de una pieza VO** = su MÚSICA: la VO la genera Leandro y ya la tiene (R68-c2: se le pasó la VO y era la música).
- §9.8 **Imprevistos hasta lo mínimo** (Leandro 04-10, 5.ª vez): además de las fallas, el VOCABULARIO de Leandro cuando hubo que adivinar o preguntar, las ENTREGAS (qué archivo esperaba, dónde, con qué nombre) y, al responder una pregunta suya que obligó a buscar en el disco, DÓNDE estaba. (Leandro 04-10: «la carpeta Descargas es la carpeta con más fácil acceso que tengo, por lo tanto es bueno para colocar los archivos que necesito utilizar/ver, como las muestras, docs producción, etc. los videos finalizados en «FINAL CLAUDE» están perfectos»)


## Trabajo en curso (renovaciones)
⛔ **El estado vivo de cada tanda (R26 → R58: qué está entregado, qué falta, y las trampas de
cada una) se movió a `RENOVACIONES-ESTADO.md`** para bajar CLAUDE.md del límite de 150k chars.
**Leerlo al tocar cualquier tanda.** El índice maestro con estado sigue en `guiones/_RENOVACIONES.md`.

## Feedback de Gonza (llamada 16-08 · auditorías 09-08 y 01-08)
⛔ **Movido a `FEEDBACK-GONZA.md`** (2026-09-23, límite de 150k chars): método por ÁNGULO, tanda
100 % frío, reel de 247k, EGC, estáticos como cantera de ángulos, retención/picos, corpus de
winners y de competencia. **Leerlo al armar una tanda.**


## Skill `prompt-master` (instalada 2026-08-15)

`~/.claude/skills/prompt-master` — prompts para **herramientas de IA externas** (otro LLM, Cursor,
un agente): el trabajo meta, no una tanda.

⛔ **NO manda sobre los prompts de una tanda.** Los de Nanobanana/Veo tienen reglas propias, con
gate (`/prompteo` + `qa_prompts_imagen.py`); donde el consejo genérico choque, **gana la casa**.
Lo que sí sirve de ahí, para cualquier prompt: **cada palabra tiene que cambiar el output** (si
no, se borra), **una tarea por prompt**, **criterio de terminado explícito**. Detalle en la skill.


## MCP: codebase-memory (grafo de código)
Instalado y registrado (`~/.claude/.mcp.json`). Indexa el código en un grafo (tree-sitter) para
responder "quién llama a qué" con pocos tokens. Proyecto ya indexado: `C-Users-user-Downloads-EdicionClaude`.
- **Preferí sus tools a Grep/Read** para preguntas estructurales sobre los scripts (`search_code`,
  `search_graph`, `query_graph`, `trace_path`, `get_architecture`, `get_code_snippet`). Un hook ya
  aumenta Grep/Glob con el grafo.
- Reindexar tras cambios grandes: `index_repository { repo_path, mode:"full" }`.
- **UI grafo 3D** en puerto **9749** (`--ui=true`); al reiniciar Claude Code se sirve sola.
- Nota: sirve para los `.py`; los guiones `.md`, videos y assets no son código.


## Convención de proyectos de edición

---

## Costo de una renovación — qué se hace y cuánto cuesta (Leandro 01-10)

> *«haz algo para que la próxima vez que traiga una renovación y deba crear los docs de producción/bloques +
> análisis de videos de referencia, te informes de lo que se hace + coste de todo (tokens y tiempo)».*

- **Antes de la primera etapa:** `python scripts/analisis/costo_renovacion.py --plan` imprime las 6 etapas
  (DESCARGA · REFERENCIAS · GUION · BLOQUES · GATES · PDF), qué se hace en cada una, con qué comando, y su costo
  MEDIDO en las tandas anteriores (mediana de tokens, minutos y pasos; hilo principal + agentes; total con rango y n).
  Eso se le dice a Leandro en una tabla corta antes de arrancar.
- **Al cerrar los docs:** `python scripts/analisis/costo_renovacion.py R<NN>` mide lo real de la tanda por etapa,
  lo compara con la base, lo escribe en `analisis/_costos/R<NN>-costo-renovacion.md` y actualiza la base
  (`analisis/_costos/renovaciones.json`). Se le reporta; lo que salió muy por encima se explica.
- **Los números NO se copian** a CLAUDE.md, a la skill ni al hook (se desactualizan): salen del script.
- **Cómo atribuye** (cabecera del script): cada paso va a la TANDA que nombra (`R69`, `guiones/R69/…`; si no nombra,
  hereda) y a la ETAPA del comando/archivo que toca; la etapa no cruza un pedido de Leandro (turno sin comando
  reconocible → fila OTRO). Tiempo = reloj activo, sin la espera a Leandro; los minutos de agentes corren en
  paralelo y van aparte. Es MEDIDO con margen, no exacto: la columna «directo» dice cuánto no es heredado.
- **Tres filas quedan FUERA del total de docs**, a la vista: OTRO (charla/decisiones), SISTEMA (herramientas y
  reglas escritas durante la tanda — al fijar la base, la sesión que construyó `preflight_referencias.py` le cargaba
  189 pasos a «REFERENCIAS» de R68) y EDICION (se mide por pieza con `costo_edicion.py`).
- ⚠ Dos tandas hechas en la misma sesión (R68+R69) se reparten el paso que nombra a las dos: la segunda sale
  barata. ⚠ El total incluye el RETRABAJO de los docs en días posteriores (R68 se rehízo el 30-09).
- ⚠ Medir no se cuenta: los pasos que corren `costo_*.py` se descartan y cortan la herencia.

- ⏱ **Costo de la EDICIÓN (Leandro 04-10).** Base medida R68 (7 piezas, 01-10 20:00 → 04-10 08:40): AGENTES 209,9 M tokens exactos (18 agentes con `[TAREA]`; en qué: comandos sueltos de medir/diagnosticar 24 % · pipeline 21 % · gates 20 % · leer docs 15 % · editar json/py 11 %); COORDINADOR 140-200 M (140 = pedidos de edición/estado/música/entregas; 200 = + reglas asentadas por correcciones); TOTAL 350-410 M ≈ 50-58 M por pieza (eq ≈ 45-55 M). Antes, sólo agentes: R65 640 M/10 piezas, R66 383 M, R67 107 M/3. `costo_edicion_tanda.py` sin ventana limpia da 412 M de coordinador porque un pedido SIN tanda hereda la anterior (el 02-10 el sistema de análisis usaba R68 de prueba) → la sesión de edición es de UNA tanda. Registro: lo abre `editar.py` (`registro_costo`), se cierra con `--cerrar` (escribe `analisis/_costos/<T>-costo-edicion.md`); la ventana arranca 3 h antes del inicio para incluir ficha y decisiones. (Leandro 04-10: «cuantos tokens gasta Claude en la edición de una renovada? estimados correctos no alejados. agenda un registro para la proxima renovada a editar»)

## Desde IMPREVISTOS (movido el 28-09)

Método que vivía en `IMPREVISTOS.md` §6, §8 y §9 (no son síntomas). Las referencias viejas a
«IMPREVISTOS §6/§8/§9» apuntan acá.

### §6 · EL COSTO — cada ida y vuelta cuesta lo mismo

Medido sobre esta sesión (13 h, dato real del transcript):

- **2.712 round-trips** · contexto medio **526.457 tokens** por request
- **88,2 %** del costo es **contexto releído**; el output es **8,1 %**
- Un round-trip cuesta **~59.700 equivalentes**, haga lo que haga

⛔ **Y de ese contexto, los archivos de instrucciones son la MINORÍA.** Medido: `CLAUDE.md` ~38k +
`MEMORY.md` ~5k + system prompt ≈ **58k de 526k = 11 %**. El otro **89 % es la HISTORIA de la
conversación** — cada resultado de herramienta que volvió queda ahí y **se vuelve a pagar en cada
request posterior hasta el final de la sesión**.
⚠ Por eso achicar los docs ayuda poco (`CLAUDE.md` entero es ~7 % del costo) y **lo que de verdad
mueve la aguja es**: (1) **menos round-trips**, (2) **que cada resultado sea chico**, porque vive
para siempre, y (3) **empezar sesión nueva al cambiar de tarea** — resetear la historia es la
única reducción grande de un saque.
**El costo de un `cat` de 5.000 tokens no son 5.000: son 5.000 × las requests que falten.**

**Consecuencia operativa:** un `cat` de un log cuesta casi lo mismo que rehacer un video. Por eso:

| hábito | en vez de |
|---|---|
| `until <condición>; do sleep 15; done` y leer una vez | pollear el archivo de tarea 20 veces |
| `grep -E "…" \| tail -20` sobre el log | `cat` del log entero |
| Que el script imprima el **veredicto** (`OK: 0,97 s, ninguna palabra adentro`) | volcar 60 frames para que el modelo decida |
| Encadenar pasos en **un** comando | un comando por paso |
| Una medición en texto | una hoja de contacto, **salvo que el frame decida algo** |
| **Sesión nueva al cambiar de tarea** | arrastrar 400k de historia de otra cosa |

⛔ **UNA IMAGEN NO CUESTA SUS TOKENS: CUESTA SUS TOKENS × LAS REQUESTS QUE FALTEN.** Una hoja de
contacto *parece* costar ~1.400 tokens, pero **queda en la historia y se vuelve a leer en cada
request posterior**:

```
1.440 tokens × 1.200 requests por delante × 0,10  ≈  175.000 eq   ← por UNA imagen
```

Medido sobre esta sesión: las 3 hojas del b-roll costaron **2,9 M eq — el 32 % de toda la tarea
de b-roll**. Y una imagen leída al principio de una sesión larga vale **~10× más** que la misma al
final.

**Las tres consecuencias, en orden:**
1. **Si la duda se puede medir en texto, se mide.** Clasificar el b-roll por histograma dio 13
   líneas en vez de 28 miniaturas.
2. **Si hace falta el frame, se mira LO MÁS TARDE POSIBLE** dentro de la sesión.
3. ⭐ **Y el resultado se ESCRIBE en un doc, para no tener que volver a mirarla nunca.** Es lo que
   hizo que valiera la pena la hoja de `medico/ugc`: 22 clips mirados **una vez**, y el veredicto
   («3 libres, 0 usables: dos son un escritorio vacío y el otro un render pixar») quedó en §5. Esa
   hoja no se vuelve a abrir — ni en esta sesión ni en las próximas.

⚠ **El mismo razonamiento vale para CUALQUIER resultado grande**, no sólo imágenes: un `cat` de un
log de 5.000 tokens a mitad de sesión cuesta ~600.000 eq, no 5.000.

⚠ **Lo que NO conviene recortar:** escribir comentarios largos en los scripts cuesta ~0 (el output
es el 8 %) y es lo que evita re-derivar. Y la vuelta de **verificar** tampoco: el 19 % de esta
sesión se fue en un defecto de dos líneas porque medí el archivo equivocado cuatro veces.

⛔⛔ **LA REPETICIÓN MÁS CARA NO ES REPETIR: ES QUE CADA VUELTA DESCUBRA UN SOLO DEFECTO.**
Medido con `scripts/verificar/repeticion.py` sobre esta sesión: **`R64/c1` se construyó 32 veces**
(c2: 7 · c3: 2). No fue capricho — fue descubrimiento **en serie**:

```
build → aparece 1 defecto → arreglo → build → aparece el SIGUIENTE → arreglo → build → …
```

Uno por vuelta: tails, nombres propios, «Corte» filtrado, `fin_por_guion`, el freeze (×4), el
aire, el fade, la música, los clicks, el b-roll, las luces. A ~8-15 requests por ciclo eso es
**10-15 % de la sesión** — la repetición más cara de todas.

**La cura no es construir menos: es que UNA corrida revele TODO lo que está mal.**
· **Antes del build** → un preflight que junte los cuatro chequeos conocidos (bloque faltante por
  score <0,35 · falta `anclas.json` · falta `fin_por_guion` · música sin declarar). Los cuatro
  problemas de c2 y c5 aparecieron en **cuatro builds distintos**.
· **Después del build** → correr los verificadores JUNTOS (`qa_cortes` + `qa_orden` + `qa_subs` +
  `ver_freeze` + `aire_bloques` + `qa_final`), no de a uno.
Con eso una pieza compleja pasa de **32 builds a 3-4**.

⚠ Y lo que **parece** el rubro grande no lo es: 279 reescrituras de archivo, pero `CLAUDE.md` ×25
y `MEMORY.md` ×21 son ediciones de doc — **output puro, barato**. Las que duelen son las de
SCRIPTS (`pitido_pausa.py` ×20, `poner_clicks.py` ×10): ahí cada vuelta escribió un archivo nuevo
en lugar de pasar un argumento.

### Auditoría 27-09 (R65-R67 + FOUNDER, agentes `editor`) — dónde se fue el gasto evitable
Medido con `subagent_tokens` / `duration_ms` de cada agente. Las 5 causas, en orden de costo:
1. **Criterio que llega TARDE → vuelta completa** (R67-c3 3 vueltas ≈475k · c4 2 ≈453k · FOUNDER frenado y
   relanzado). Remedio: antes de lanzar, el brief lleva las restricciones con NÚMEROS (p. ej. «borde superior
   ≥30 px bajo el fin del cuello») y la lista de inserts de la referencia por pieza; el gate que mide
   (`capa_vs_persona`, `sub_vs_cabeza_pip`) va DENTRO del brief, no después.
2. **Verificar antes de delegar** (R66-c5 ≈190k para descubrir que no había nada que migrar: un `grep` mal
   hecho sobre un JSON indentado dio «no hay fix»). Remedio: 1 comando de prueba real (rebuild + gate) antes
   de un agente; leer JSON con `json.load`/Grep multilínea, nunca `grep '"fix"[^}]*}'`.
3. **Herramienta nueva sin probar sobre el caso real** (reescritura de `aplicar_zonas_pip.py` con
   `split(",",9)` que no movía nada → el agente lo descubrió y lo arregló). Remedio: todo script tocado se
   corre UNA vez sobre la pieza real y se mide con su gate antes de pasarlo a un agente.
4. **Huecos del motor que cada agente resuelve a mano** (número/palabra en la cola, `broll_dir` viejo,
   a-roll en subcarpeta, `--estado` sin frescura, `insert_recuadro` sin video). Ya al motor (27-09).
5. **Gemini sin cupo** (20/día) → los agentes gastan en métodos alternativos (diff cuadro a cuadro, gemma).
   Remedio: reservar Gemini para lo que no se mide en números; lo medible va por gate.
Referencia: pieza a-roll LIMPIA de una vuelta ≈ 110-230k tokens y 12-25 min (R65 c5-c7); una pieza nueva
compleja sin tropiezos del motor debería quedar ≲ 300k / 45 min.

---

### §8 · CÓMO SE CORRIGE UN DEFECTO

⛔ **La unidad de desperdicio no es el diagnóstico ni el rebuild: es LA VUELTA.**
Medido sobre la saga del freeze de R64·c1 —4 vueltas, 352 requests, ~31 M eq—, lo que hacía cada
request: **escribir código 36 % · diagnosticar 29 % · rehacer 23 % · verificar 9 % · esperar 3 %**.
Rehacer es lo más barato de la vuelta. **Lo caro es que la vuelta exista**: ~7,8 M eq cada una.

### La receta, en orden

```
0. Antes de construir: correr TODOS los chequeos previos JUNTOS (preflight)
1. Reproducir y MEDIR sobre el ENTREGABLE → un script, un veredicto
2. ¿Verde pero el defecto se ve? → el instrumento está mal. Cambiarlo, NO el fix
3. Localizar la CAPA donde nace (no donde se ve)
4. Recién ahí el arreglo — y si era un flag a mano, va al DEFAULT del motor
5. Re-verificar con TODOS los verificadores juntos, no de a uno
6. Dos vueltas fallidas → volver al paso 2
```

⛔ **Los pasos 0 y 5 son los que evitan las 32 vueltas** (ver §6): si cada corrida revela un solo
defecto, el número de vueltas es el número de defectos. Batchear los chequeos lo vuelve 3-4.

### Las seis prácticas, por lo que ahorran

1. ⭐ **El verificador se escribe ANTES que el arreglo.** El que mide el freeze sobre el entregable
   (hoy `scripts/verificar/ver_freeze.py`) lo escribí en la **cuarta** vuelta; con él en la
   primera, las tres anteriores no existían. **Las tres terminaron con el gate en VERDE**,
   midiendo `av_nosubs`.
   *Un defecto que no sabés medir todavía no lo sabés arreglar.* **≈ 15 M eq.**
2. **Parametrizar el script, no reescribirlo.** Reescribí el script de la pausa en cada vuelta
   porque los valores estaban adentro. Con argumentos, cada vuelta era **un comando** y no **un
   archivo nuevo** — y escribir pesa ×5 en output y queda en la historia. Ataca el rubro más
   grande (36 %).
3. **La vuelta entera en UN comando** (`pausa && subs→fx && clicks && qa`). Convierte ~10 llamadas
   en 2. Ataca el 35 % de mecánica.
4. ⛔ **Dos vueltas fallidas ⇒ cambiá el INSTRUMENTO, no el fix.** La señal exacta: *el arreglo se
   aplica, el gate da verde, y el defecto sigue.* Eso no es un fix incompleto — es que estás
   midiendo otra cosa. (También pasó en chico: parcheé el clamp de `silencedetect`, rebuildeé, y
   la cabeza seguía en 0 ms — y seguí igual en vez de dudar del diagnóstico.)
5. **El parche va en la capa de la CAUSA, nunca en la salida.** La pausa puesta sobre el video
   terminado desfasó todos los subtítulos; el click puesto después del master quedó inaudible. En
   los dos casos el parche costó **y además** hubo que rehacer.
6. **Hablar una vez por vuelta, no por hipótesis.** **1,8 requests por llamada a herramienta**: el
   44 % de las requests fueron texto entre comandos. Medir y después concluir, no narrar cada
   teoría.

### Lo que NO se recorta

**La verificación** — es el 9 % del gasto y es lo único que habría cortado el 19 %. El error no
fue verificar de más: fue **verificar el archivo equivocado y creerle**.

⚠ **Y esto mismo aplica al análisis de costos.** Mi primera lectura de esta saga fue «fue el
rediagnóstico, 500:1 contra el rebuild» — **falso**: comparaba un comando suelto contra una saga
que contenía los rebuilds. Lo corrigió Leandro preguntando, y recién ahí abrí los `tool_use` y
medí. **Mismo patrón que el §8 previene: explicar antes de medir.**

### §9 · CÓMO SE INCORPORA AL SISTEMA

1. **Si se puede medir → al GATE.** Es lo único que no depende de acordarse.
2. **Si el arreglo era un flag a mano → al DEFAULT del motor.** Un flag que hay que recordar
   vuelve a fallar.
3. **Siempre → una fila acá**, en formato síntoma → causa → acción. El síntoma es **lo que se
   ve**, no el diagnóstico: así no hace falta *darse cuenta*, sólo *buscar*.
4. **Si rompe en silencio** (el proceso termina bien y el gate da verde) → además **UNA línea** en
   `CLAUDE.md` con puntero acá. ⛔ Nunca el detalle: `CLAUDE.md` viaja en cada request.
5. **El porqué → a una memoria**, para no re-derivar el criterio.
6. ⭐ **Hasta lo mínimo** (Leandro, 2026-09-26): *«todos los imprevistos… inclusive los más mínimos… para
   que modelos menos potentes sean competentes»*. Si costó una vuelta de herramienta descubrirlo, va
   una fila. La vara no es «¿es importante?» sino **«¿otro modelo lo volvería a descubrir pagando?»**.
7. ⭐ **Reafirmado 29-09 noche** (Leandro: *«todos los imprevistos (lo que no esté previsto ni especificado en ningún
   sistema)… inclusive los más mínimos… incorporarlos como protocolo… para que modelos menos potentes (Opus 5 esfuerzo
   alto, lo que no llega a percibir) sean competentes»*; **04-10 noche: «como Sonnet 5 esfuerzo Alto»** — la vara es
   el modelo de los agentes). Qué entra, además de las fallas: **los propios errores del
   coordinador** (p. ej. lanzar 8 agentes con la fila de «≤ 4» escrita; probar `--plan` sobre una pieza con agente
   activo), **los informes de los agentes** (sus «imprevistos asentados» sólo en `adN/_HISTORIAL.md` se SUBEN a
   IMPREVISTOS por el coordinador al recibir el informe), **las decisiones de Leandro** (van al `reglas/` de su tarea +
   una línea en CLAUDE.md), y **los atajos** que ahorran una vuelta (un comando exacto, un orden de pasos). Momentos
   fijos para asentar: al recibir cada informe de agente · antes de responder a Leandro que algo está listo · en el
   CHECKPOINT antes de un reinicio o de cortar la sesión.

## Medir y proponer — lo que salió del 02-10 (detalle `analisis/RETRO-02-10-REPLICA-Y-ANALISIS.md`)

- ⛔ **Una sola unidad de tokens.** Todo número sale de `scripts/analisis/costo_edicion.py` / `costo_renovacion.py`
  (reales = input + caché creada + caché leída + output; «eq» aparte). El `subagent_tokens` que devuelve el arnés al
  terminar un agente es OTRA cuenta (≈ 10 veces menor) y **nunca** se compara con esos millones (02-10: «851 k
  contra 17,2 M = 20 veces menos» era falso; eran 9,2 M contra 17,2 M).
- ⛔ **Una propuesta se compara primero contra la BASE MEDIDA de lo que ya existe**, no contra un sistema futuro.
- ⛔ **Antes de proponer, decir en una línea el objetivo y la restricción como se entendieron, con su unidad**
  (02-10: tres vueltas por entender «sin tokens» = sin Claude, y «Claude sólo para auditar, sólo esta sesión»).
- **Costo = pasos × contexto.** En el hilo, el 98,5-99 % de los tokens es caché leída: el contexto releído en cada
  paso (256-340 k en una sesión larga). Se baja con MENOS PASOS (un comando en vez de diez), con SALIDAS CORTAS (lo
  que entra al contexto se relee hasta el fin de la sesión) y con SESIÓN NUEVA al cambiar de tema. El 02-10 el
  hilo principal costó 26,4 M en 98 pasos: más que las dos auditorías juntas (16,4 M).
- **Lote de agentes:** se lanzan juntos (≤ 4), con el formato FINAL pedido directo (R69: `.md` + `.json` de una,
  1,2 M por video; R68 necesitó un agente aparte para convertir). El brief de un agente que crea archivos dice
  «con Write/Edit: un hook bloquea heredocs» (si no, deja su generador en el scratchpad). Se reporta al terminar el
  lote, no agente por agente.
- **Diagnóstico «no se parece a la referencia»:** el PRIMER comando es el scene score de los dos videos
  (`ffmpeg -i <v> -vf "select='gt(scene,0.12)',metadata=print:file=-" -an -f null -`): racimos de varios cuadros =
  transiciones; distancia entre cortes = ritmo; dónde se acaban los cortes = hasta dónde hay b-roll.

- ⛔⛔ **Lo repetitivo va a LOCAL (Leandro 04-10).** Medido en la edición de R68 (≈ 532 M tokens: agentes 210 M + coordinador ~322 M): preguntas de estado + leer estado de pieza 47 M · turnos por avisos de agente + leer `.output` 44 M · asentar reglas en los 4 lugares 40 M · copias a Descargas 2,6 M; contexto por paso 260 k → 641 k antes de cada compactación. Reemplazos: `scripts/estado/estado_reno.py <T> [p] [--json]` (lee el disco, < 1 s; usa `<pieza>/_INFORME.json` del `editor`) · `scripts/sistema/asentar_regla.py <regla.json> [--seco]` (recordatorio vía `.claude/hooks/reglas_recientes.md`, skill § Correcciones recientes, CLAUDE.md, `reglas/`, IMPREVISTOS; idempotente; el `reglas_seccion` tiene que ser un título REAL del archivo, si no crea uno nuevo al final) · `scripts/entregar.py <T> <p> musica|vo|final|muestra [--seg N]` · `scripts/componer/cartel_auto.py <T> <p> [--aplicar]` (tamaño ≥ ref medido por OCR, espacio libre, nunca letra más chica; sale con código 2 si no entra y dice el máximo) · defaults del motor que eran recetas de IMPREVISTOS (12 filas ✅ 04-10, respaldo `_backup-motor/2026-10-04-defaults/`). Aviso de agente terminado: no leer su `.output`; si quedan agentes, responder en una línea; al final, `estado_reno.py`. Ahorro ESTIMADO 20-25 % (sistemas) y ~35-40 % con el corte de sesión; se mide con `costo_edicion.py --corte "2026-10-04 10:00"` en la próxima tanda y va a `analisis/OPTIMIZACIONES-LEDGER.md`. (Leandro 04-10: «todos los procesos recursivos/repetitivos se sistematicen en LOCAL. para independizar tareas de Claude para reducir su gasto de tokens»)

- ⛔⛔ **2.ª tanda LOCAL (Leandro 04-10: «¿qué se puede sistematizar en local, sin tokens de Claude ni Gemini?»).** Desglose MEDIDO de los agentes de R68 (210 M): leer y diagnosticar a mano 93 M (código de scripts 26 · logs 16 · json con python -c 13 · transcripts 11 · ffprobe 8 · reglas/ficha 10 · IMPREVISTOS 6), configs a mano 14 M, editar.py 12 M. Estimado: ~40-45 % del gasto de edición (150-180 M de 350-410) es determinístico; ~60 M lo cubre la 1.ª tanda y ~110 M esta. Herramientas: `diagnostico_rojo.py` (+ `_ROJO.md` automático en `editar.py`), `scripts/_RECETAS.md` (`scripts/sistema/recetas.py --escribir`, ≤ 40 k), `pieza_info.py`, `armar_storyboard.py` (ad4: 10/10 clips, 8/10 tiempos ±0,3 s), `prellenar_edicion.py` (19/28 iguales; difiere en lo que Leandro cambió), `ficha_pieza.py --decisiones-auto`, `cola_actualizar.py`, `coherencia.py` (detecta la VO cortada de ad3: «falta la ÚLTIMA oración»), `tamano_texto` y `coherencia` en `cierre_pieza`, `leer_frames.py --local` (Gemma int8 5,7 GB: carga 25 s, pregunta 5 s). Queda en Claude: interpretar a Leandro, aceptar rojos, elegir opciones, clips del banco, partir planos, redactar reglas. (Leandro 04-10: «que de todo eso que gastó se puede sistemizar en local (es decir, no usar tokens Claude ni Gemini)?»)

## Antes de lanzar un agente `editor` — checklist del coordinador (01-10, R68 ad1 y ad2)

> ⛔ **07-10 — CORRECCIÓN sobre algo YA ENTREGADO: ¿otra sesión lo está editando?** `python scripts/estado/actividad_proyecto.py <proy>`
> → `OCUPADO` = no lanzar: pasarle a esa sesión la lista de correcciones (con el clip/valor ya decidido por tramo) o esperar.
> «Sin escrituras desde hace una hora» NO alcanza (R4-MADRE: a las 11:20 otra sesión re-armaba ad3 y cerraba ad5/ad6).
> Y en el brief del agente, SIEMPRE la línea: «Antes de escribir: si algún archivo de `<pieza>/edit/` cambió en los
> últimos 15 min (otra sesión), pará e informá» (07-10: 4 de 4 agentes frenaron sin pisar nada). Tiempos de una pieza
> re-editada por otra sesión: los VIGENTES del json, nunca los de una lista vieja.
> ⛔ **07-10 — GPU compartida**: un trabajo largo de GPU propio (indexado del banco, lote de Gemma) se PAUSA mientras
> corren agentes de edición (`_PAUSA` / `supervisor_indexado.py` lo hace solo): en paralelo hubo CUDA OOM y clips salteados.

> ⛔ **02-10 — si la pieza es RÉPLICA, a la ficha van MEDIDOS de su referencia:** estructura (tramos con b-roll /
> persona sola), tipo de cada corte, largo de los b-rolls, estilo y altura del subtítulo. Los tiempos de corte de
> NUESTRA pieza se copian de `edit/timeline.json`, nunca del storyboard ni de la referencia. Fuente del análisis:
> `<TANDA>/_referencias/_auditoria/<ref>.md` si existe.
> ⭐ **03-10 — eso lo trae SOLA la ficha**: sección «ESTRUCTURA DE LA REFERENCIA» (`ficha_pieza.py` →
> `scripts/verificar/estructura_referencia.py`; verdad v2 > `_analisis/<ref>.json`): tramos b-roll / persona sola con
> su frase y la nuestra equivalente · formato de cada plano (full / split + costura / insert + caja / pip),
> IMAGEN/VIDEO/animada y apertura · transiciones exactas (0 → «cortes SECOS → `fx --every 0 --solo-apertura`») ·
> carteles con texto literal, tiempos y posición · subtítulo → estilo del motor + `mv` · endcard · el MAPA evento →
> palabra de NUESTRO guión (mismo orden; `ADAPTAR:` = decidir antes de lanzar; `✗` = `PLANO FUERA`) y, si el VO es
> más corto, DESCANSO VISUAL con los planos sugeridos fuera. El coordinador LEE esa sección y resuelve cada
> `ADAPTAR:` en «DECISIONES DEL COORDINADOR». Si falta material para un plano: `<pieza>/edit/faltan_planos.json`
> (lista) → el entregable es `-PROVISORIO` y no va a `FINAL CLAUDE/` (cuando se aplique
> `analisis/_PARCHE-editar-py-replica.md`). Al cerrar, el agente corre `scripts/verificar/edicion_vs_referencia.py
> <entregable> <T> <ref>` (rojo = no se entrega; lo querido → `<pieza>/edit/diferencias_declaradas.json` con motivo).

> Origen: «editá ad1 y ad2 de R68». El coordinador tardó ~25 llamadas en poder lanzar y lanzó ad1 con el formato
> MAL leído; lo corrigió a mitad de vuelo. Medido (`costo_edicion.py --corte "2026-10-01 22:00"`): 2 agentes
> EDICION = 25,2 M tokens · 67 min · 28 corridas (mediana 16,3 M · 40 min · 14 corridas, peor que la base 16,9 M ·
> 29 min · 7) + hilo principal 12,2 M. Lo que sigue es lo que habría evitado cada vuelta.

1. **`python scripts/guion/ficha_pieza.py <T> <p>` PRIMERO, y leer su «Material en disco».** Desde 01-10 la ficha
   trae: el b-roll de la pieza leído de `broll_files` (antes decía «ninguno en el spec» con 13 clips esperando),
   la `nota` de cada uno (cómo va en la referencia), la ruta del plano a plano (`_raw/cN-planos.md`), la
   transcripción y los planos de la referencia, **los archivos que hay en `adN/` y `adN/b-roll/` contados contra
   lo que el spec espera («FALTAN 4»)**, si ya hay un `edit/` viejo, y la carpeta SUELTA `Downloads/adN` si la
   pieza no está en la tanda (los clips de R68-ad2 cayeron ahí). Si es VO sobre b-roll, los «Comandos» ya son
   los de `build_av` (no `mapear_pieza` ni `editar.py` entero).
2. **Lo que falta se le dice a Leandro ANTES de editar** (con el prompt, si no lo tenía): R68-c1 llegó a edición
   sin los 4 planos del hook porque el doc decía «los genera Leandro» y no traía sus prompts.
3. **El formato se MIDE, no se lee**: `caja_sobre_aroll.py <ref> --ref <seg. limpios>` (split / insert con
   apertura / pantalla completa, costura en %). Un modelo de visión sobre 2 cuadros dijo «todo split» y se
   perdió el insert de 4,0-5,4 s; además cayó a Gemma por cuota (arreglado: `leer_frames.py` ahora rota las
   claves de `~/.gemini_keys`).
4. **El mapa frase→clip sale de lo que la referencia DICE**: `frase_por_plano.py <T> <ref>` cruza planos y
   transcripción. El guión del cliente NO es el de la referencia (jj1: 5 min 30 s, 66 s sólo de ginkgo; el
   nuestro, 68 s): los planos se ubican por CONTENIDO y se dice en la ficha. Revisar el mapa por BLOQUE antes de
   lanzar: ¿algún tramo queda >10 s sin b-roll? (ad1: 16 s de doctora sola al final) ¿una placa y un b-roll
   compiten por el mismo segundo? (placas 3 y 4 quedaron en 0,5 s).
5. **Dos agentes en paralelo sobre la misma tanda:** cada uno toca SÓLO su entrada de `_edicion.json`; cola e
   `_HISTORIAL.md` los escribe el coordinador con los informes. El ⏱ se toma de `duration_ms` de la notificación
   o de la fecha del entregable, no del informe (ad2 informó 125 min; fueron 37).
6. **Sesión cortada:** los agentes quedan «stopped» con su transcript → `SendMessage` a su id los REANUDA con su
   contexto (se hizo el 01-10 con los dos); antes, mirar el disco (`edit/`, `FINAL CLAUDE/`). No relanzar de cero.
7. **Un agente NO toca el motor compartido** (`build.py`, `build_av.py`, `subs.py`, `editar.py`, skills): el de
   ad2 editó `build_av.py` sin respaldo y lo restauró; se verificó con `test_cortes.py --solo-vo` (verde). Lo que
   el motor no sabe hacer se resuelve aguas arriba (dato/config) y se propone la mejora en el LEDGER.
8. **Medición puntual sin script:** el recordatorio bloquea heredocs (`python - <<EOF`); va un `.py` en
   `scripts/verificar/` (queda para la próxima) o `python -c` sin comillas invertidas adentro.

- ⛔⛔ **Modelo de los agentes (Leandro 04-10):** Opus orquesta (hilo principal), los agentes van en SONNET — `model: "sonnet"` en cada lanzamiento o el `editor` sin `model`. Entre el 03-10 y el 04-10 rigió «todo en Opus 5.5 high» (memoria `modelo-agentes-opus-55-high`, ya reescrita) y se lanzaron ~15 agentes Opus con `model: "opus"` pisando la definición del `editor`; Leandro preguntó «¿habías dejado de trabajar con opus como orquestador y sonnet para el resto? vuelve a trabajar de esa manera». Lo que un Sonnet no resuelve por criterio vuelve al hilo principal. (Leandro 04-10: «habías dejado de trabajar con opus como orquestador y sonnet para el resto? vuelve a trabajar de esa manera»)

**Orden de preparación de una pieza nueva (04-10, R69 ad1/c2/ad3).** 1) `python scripts/guion/prellenar_edicion.py <T> --piezas p1,p2` — crea/completa `_edicion.json` (guion, n, music de SU referencia o `elegir_musica`, estilo, cartel verbatim, cartel_auto); `mapear_pieza.py` y `armar_storyboard.py` lo necesitan. 2) Pieza VO (b-roll + `vo-*.mp3`): `python scripts/audio/transcribir_vo.py <pieza_dir> <vo>` con `run_in_background` (Whisper medium, minutos) y después `armar_storyboard.py <T> <p> --seco`. Pieza con a-roll: `mapear_pieza.py <T> <p>` (mueve `a-roll/` a la raíz y el b-roll sin pista a `b-roll/`). 3) Recién entonces `ficha_pieza.py <T> <p> --decisiones-auto`: si se corre antes, la sección «Mapa a nuestro guión» sale vacía y hay que rehacerla. 4) Contar material contra el spec descontando los planos «DEL BANCO» y avisar a Leandro lo que falta ANTES de lanzar. (sistema 04-10)

**Corte de sesión, pausa y checkpoint (07-10, R4: dos cortes y una pausa con 4 agentes a mitad).** 1) Leandro avisa reinicio/«checkpoint» → `<proyecto>/_CHECKPOINT-<fecha>.md` con una fila por agente (id · pedido · backup · cómo saber si terminó) + preguntas abiertas + pendientes, y un puntero en la memoria del proyecto. 2) «pausar» → `TaskStop` a cada id + revisar procesos sueltos por línea de comando (sólo los de esta sesión; llama-server/indexado de otra sesión no se toca) + «PAUSADO» en el checkpoint. 3) «continua» o vuelta de un corte → `SendMessage` a cada id (nunca relanzar) con: mirar el disco, rehacer el paso cortado, no aplicar dos veces un corrimiento ni un `--aplicar`, respetar `gpu_lock`. 4) Cierres de a UNA pieza y al final (RAM; ver IMPREVISTOS 07-10 COORDINADOR). 5) Informe de un agente que re-renderizó una pieza con `--visto` → el coordinador mira los cuadros y re-anota (la firma cambió). 6) Imprevisto visto por el coordinador (no por el agente) → fila «(fecha, COORDINADOR)» en IMPREVISTOS en el momento; si se repite 2+ veces, a la herramienta. (Leandro 07-10: «todos los imprevistos… inclusive los más mínimos… para que modelos menos potentes… o sistemas locales, sean también competentes»)

## Doc de producción de una réplica (flujo local)

(06-10) El doc de producción de una renovada réplica se arma siguiendo `scripts/_RECETAS-MANUAL.md` § «Flujo de un DOC DE PRODUCCIÓN de réplica», en su orden, sin improvisar: cada paso dice su comando, su intérprete y sus trampas medidas en R72. El config base del PDF sale de `scripts/pdf/config_base.py RNN` (frame del avatar + pie que lee frames_clave), nunca copiando a mano el de la tanda anterior. Antes de correr `qa_reno` se escriben los prompts con la sección «Cómo pasar los gates de prompts y copy a la primera» (vocabulario de ánimo, movimiento de cámara, «pote» para producto ajeno, frases trilladas de qa_cruzado). Todo imprevisto nuevo va a ese archivo o a IMPREVISTOS.md en el momento, hasta lo mínimo (Leandro 06-10). (Leandro 06-10: «todos los imprevistos (inclusive los mas minimos) debes anotarlos/añadirlos/incorporarlos al sistema local como protocolo… para que modelos menos potentes (Sonnet 5 esfuerzo alto) sean también competentes»)

## Tope de agentes por memoria (07-10)

Leandro 07-10 aprobó bajar el tope de agentes simultáneos de 4 a 3 (2 cuando alguno corre MatAnyone/rembg o Whisper). Medido: RAM 15,2 GB, archivo de paginación de 29 GB en un disco C con 34 GB libres; con 4 agentes + VS Code + Brave la memoria comprometida llegó a 41,5 de 43,6 GB y Claude Code mostró «event-loop-stall» de 1-17 s con muchos fallos de página y terminó con el código 3221226505 (cierre forzado). Chequeo antes de lanzar: memoria comprometida < 85 % (PowerShell: TotalVirtualMemorySize − FreeVirtualMemory). Ayuda: cerrar navegador y ventanas de Claude/VS Code sin uso, liberar disco (backups `_bak_*` de piezas ya aprobadas, `edit/_old`, temporales) y reiniciar al terminar una tanda. (Leandro 07-10: «si (bajar a 3 agentes a la vez, 2 si pesados)»)

## Control de contexto automático (08-10)

(08-10, Leandro aprobó `analisis/PROPUESTA-CONTROL-CONTEXTO.md`: «OK, en sesión nueva») El gasto es PASOS × CONTEXTO releído; «cortar a ~100 pasos» no lo medía nadie (b2bdab36: 364 pasos, 140 M del coordinador). `.claude/hooks/control_contexto.py` (UserPromptSubmit + PostToolUse + PreCompact + SessionStart «compact», en `.claude/settings.json`) lee el transcript .jsonl de forma incremental (estado en `~/.claude/control_contexto/`), cuenta pasos (message.id) desde la última compactación y toma el contexto del último paso (input + cache_creation + cache_read). COORDINADOR: ≥200 k o ≥80 pasos → una línea «planificá el corte»; ≥250 k o ≥100 → «checkpoint + corte en el próximo PUNTO SEGURO» (se repite cada 15 pasos). Punto seguro = ningún editar.py/render/`--aplicar` corriendo. Con agentes en curso → pedirle a Leandro `/compact` (verificado 08-10 en 0593267c y b2bdab36: 6 de 6 agentes en curso al compactar avisaron después); sin agentes → checkpoint y sesión nueva con la cola + `estado_reno.py`. CHECKPOINT: el PreCompact escribe solo `<proyecto>/_CHECKPOINT-AUTO-<dd-mm-HHMM>.md` (agentes con id · [TAREA] · estado terminado/EN CURSO/CORTADO · última acción; últimos 6 pedidos; `estado_reno.py` del proyecto nombrado; filas «COMPLETAR»); a mano: `python .claude/hooks/control_contexto.py --checkpoint <session_id>`; después de compactar, el SessionStart dice dónde quedó. AGENTES (los hooks del proyecto corren dentro de los subagentes con `agent_id`/`agent_type`; su transcript es `<sesión>/subagents/agent-<id>.jsonl`): ≥320 k o ≥120 pasos aviso, ≥380 k o ≥150 «TOPE DEL AGENTE» → el `editor` termina el comando en curso, deja `_INFORME.json` con `"parcial": true` (`quede_en`, `falta`, `siguiente_comando`) y responde «parcial»; el coordinador lanza OTRO editor con la ficha y ese parcial (editor.md 0.ter). Medido sobre 214 agentes de 6 días: 16 pasan ese tope y gastaron 275 M de 2.564 M después de él. Umbrales en constantes arriba del script; `--probar <transcript> [--agente]` dice en qué paso avisa/ordena; `--estado <session_id>` el contexto actual. (Leandro 08-10: «OK, en sesión nueva (aprobó analisis/PROPUESTA-CONTROL-CONTEXTO.md); 08-10: «armá el control de contexto»»)
