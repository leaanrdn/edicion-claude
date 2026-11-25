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

**DECISIONES COMO DATOS (24-10, CONFIRMADO Leandro 24-10 19:xx: «A» = en los DOS lugares).** La decisión va ESCRITA en `reglas/` (para que Leandro la lea, nombrando su archivo) Y su número en el `.json` (lo que lee la máquina); un número que cambia se cambia en los DOS a la vez, en el mismo commit. Las listas y umbrales que salen de una decisión de Leandro viven en `scripts/comun/decisiones/<tema>.json` (aperturas, exenciones_reuso, cartel_ancho, sub_chico, aroll_escala, proteccion_sistema, post_fx, variedad, golden, gpu_lock, fv4_audio), cada uno con su fuente y fecha, y se leen con `scripts/comun/decisiones.py`. La última decisión es el default; se pisa por pieza sólo donde la regla lo permite. Las cambia SÓLO el coordinador con OK de Leandro; el hook §28 (`proteger_sistema.py`) las protege de los `editor`. Comparador de corridas (misma calidad): `scripts/verificar/golden_comparar.py` (T0/T1/T2, umbrales calibrados 24-10 en `golden.json`). (Leandro (pedido 24-10 ≈14:10; falta su confirmación) 24-10)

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

⛔⛔ **CARPETAS (Leandro 19-10, desde H50/H53):** (1) **`Downloads/PRODUCCIÓN/<H.. TIPO - NOMBRE>/`** = UNA carpeta por renovada donde se ALMACENA TODO lo de esa renovada (material crudo bajado, docs/PDF, carpetas de trabajo `adN`). (2) **`Downloads/FINAL CLAUDE/` suelto = la VIDRIERA**: sólo lo que Leandro tiene que ver/chequear YA. (3) **`Downloads/FINAL CLAUDE/<H.. TIPO - NOMBRE>/`** = lo ENTREGADO y FINALIZADO de esa renovada, y sus VERSIONES (si hay) en subcarpetas adentro (`v2/`, `v3/`…). Lo viejo (Downloads/FOUNDER, R7x, los 55 sueltos de FINAL CLAUDE) NO se movió: pendiente, con enlaces de Windows para no romper los ~45 scripts que leen FINAL CLAUDE suelto y `Downloads/FOUNDER`. Hasta adaptar los scripts, el motor puede seguir escribiendo donde escribe hoy y el coordinador COPIA al lugar nuevo al entregar. (Leandro 19-10: «lo de producción es donde vas a almacenar todo lo de cada renovada. FINAL CLAUDE es la vidriera, lo que tengo que ver. y TAMBIEN FINAL CLAUDE es donde vas a poner carpetas de las tandas con los videos completos entregados. / 1. una carpeta por renovada. 2. lo que tengo que ver/chequear ya. en la carpeta de la tanda de FINAL CLAUDE va lo entregado, lo finalizado y sus versiones (en caso de tener) en subcarpetas dentro de esa renovada.»)

⛔⛔ (24-10, Leandro, §32) TANDAS CERRADAS: se borran SÓLO los MEDIOS (mp4, mov, wav, npy, png); queda el TEXTO (`_BROLL-USADOS.md`, json de cada ad, guiones, `_SIGUIENTE-SESION.md`) porque el gate `broll_reuso_founder` los lee. Antes de borrar, control: el gate debe dar los MISMOS números antes y después. Leandro marca qué tandas tienen feedback; `liberar_disco.py --aplicar tandas` corre SÓLO con su OK por tanda. PISA «los proyectos de clips se borran al cerrar» (26-08, carpeta entera). (Leandro 24-10: «§32 sí») (Leandro 24-10: «§32 disco: sí. Se borran sólo los MEDIOS de las tandas cerradas (mp4, mov, wav, npy, png) y queda el texto, con control de que broll_reuso_founder dé los mismos números antes y después. Leandro marca qué tandas tienen feedback; liberar_disco.py --aplicar tandas corre con su OK por tanda.»)

⛔⛔ (25-10, Leandro, H61-V3) «REHACÉ» = se arranca de los CRUDOS y de TODO lo previo, nunca de un entregable. Primer lugar donde buscar: `Downloads/PRODUCCIÓN/<H<NN> … Renovada N>/` (la carpeta habitual de cada renovada/video: los hooks crudos «RENOVADA N - HOOK 0X - ….mp4», los cuerpos, el doc de producción .md/.pdf y sus `_img/`); después `Downloads/FOUNDER/<T>-CRUDOS/` (copia de trabajo: H61 F1-F6 = los mismos bytes que PRODUCCIÓN) y la carpeta del proyecto (`adN/`, `_tomas.json`, `edit_v2/`). Antes de decir que algo falta o de pedírselo a Leandro (crudo, clip, imagen, música), mirar PRODUCCIÓN. Al rehacer, decir de qué carpeta salió cada crudo. (Leandro 25-10: «cuando te digo que los rehagas, te digo que busques las carpetas con los crudos y todo lo previo. en este caso, la carpeta PRODUCCIÓN es la habitual donde se encuentre cada renovada/video»)

🔓 **03-11 (Leandro, ESTRATEGIA chat 13): ARCHIVAR lo de 8 DÍAS O MÁS** (pisa el «OK por tanda» del 24-10 para lo de 8+ días; lo más nuevo queda como está). Herramienta: `scripts/sistema/archivar_tandas.py` (`--seco` · `--papelera` · `--zip` · `--borrar-subidos`; datos en `scripts/comun/decisiones/liberar_disco.json` § archivar). (1) **Los ENTREGADOS se eliminan**: FINAL CLAUDE con 8+ días y las copias de piezas terminadas. (2) **Lo REPETIDO se elimina**: el CRUDO cuyos recortes están en la tanda (las tomas sueltas de `-CRUDOS`; «prefiero que elimines el crudo»), los renders e intermedios de `edit/` (se rehacen con el plan de edición), los backups y versiones viejas (`edit_v*`, `_bak*`, `_backup*`, `_bk*`, `_pegado*`, `_muestra*`, `_old*`) y los duplicados exactos (también contra el banco). (3) **El resto IMPORTANTE va al Drive de 100 GB = leaaroldan (`drive/u/1/` en «leo»; el conector Drive es esa misma cuenta)** › `ARCHIVO-TANDAS`, en .zip sin comprimir con las rutas relativas a Downloads: recortes, stock, referencias, b-roll original de `-CRUDOS/BROLL`, audio e imágenes. (4) **Queda acá lo liviano y útil**: guiones, docs y el plan de edición (todo el texto), más `<tanda>/_ARCHIVADO.md` (qué zip tiene cada archivo y qué fue a la Papelera). (5) Claude no borra nada sin copia: lo que no va a Drive pasa a la PAPELERA de Windows en vueltas que entran en su capacidad (48,5 GB; si se pasa, Windows purga lo más viejo) y la VACÍA LEANDRO; lo subido se borra recién cuando el tamaño del zip en Drive coincide byte a byte. Re-editar una vieja = bajar su zip y extraerlo en Downloads, después `editar.py`. (Leandro 03-11: «los entregados y carpetas de renovadas de hace mas de 1 semana envialos al drive de 100gb. solo manten los guiones y el plan de edicion» · «los entregados se eliminan» · «lo que se repite se elimina, por ejemplo tienes un crudo, pero tambien tienes los recortes, prefiero que elimines el crudo» · «aqui mantienes lo de menos de 8 dias») (Leandro 03-11: «los entregados y carpetas de renovadas de hace mas de 1 semana envialos al drive de 100gb. solo manten los guiones y el plan de edicion · los entregados se eliminan. se mantienen aqui lo que es liviano y util tener a mano (como guiones, docs). se almacena en drive el resto importante (lo que se repite se elimina, por ejemplo tienes un crudo, pero tambien tienes los recortes, prefiero que elimines el crudo.) aqui mantienes lo de menos de 8 dias»)

⛔⛔ (04-11, Leandro) **El CUERPO EDITADO JAMÁS se elimina** (pisa el «los entregados se eliminan» del 03-11 SÓLO para el cuerpo): el cuerpo que se edita UNA vez y se concatena a cada hook con `hook_mas_cuerpo.py` (renovadas FOUNDER de varios hooks + un único cuerpo) no va a la Papelera, ni a Drive-y-borrar, ni se libera como intermedio, por ninguna herramienta ni a mano, tenga los días que tenga. Lo protege el CÓDIGO, no la memoria: `liberar_tandas.es_cuerpo_editado()` dentro de `protegidos()` (lo leen `archivar_tandas.py`, `liberar_disco.py --intermedios` y `liberar_disco.py --aplicar tandas`) + último freno en `archivar_tandas.a_papelera` y `--borrar-subidos`; test `scripts/verificar/test_cuerpos_editados.py`. Es cuerpo editado: (a) un medio cuyo NOMBRE dice «cuerpo» (`FINAL CLAUDE/FOUNDER-CUERPO-*`, `CUERPO-CTA-ALEJO-split_fv4.mp4`, `CUERPO+CTANOCHE-SUBTITULOS-*.mp4`); (b) todo medio de un PROYECTO de cuerpo (carpeta con «cuerpo» que el motor editó: `FOUNDER/FOUNDER-CUERPO-*`, `EdicionClaude/ct_FOUNDER-CUERPO-*_ad1`); (c) en FINAL CLAUDE, todo medio bajo una carpeta con «cuerpo». NO lo es el CRUDO del cuerpo (`*-CRUDOS/CUERPO.mp4`: «prefiero que elimines el crudo», 03-11) ni una carpeta de b-roll generado que sólo se llama CUERPO (`H40/CUERPO/`). Caso: el `--seco` del 03-11 mandaba a la Papelera `FINAL CLAUDE/FOUNDER-CUERPO-RENOVADAS/FOUNDER-CUERPO-RENOVADAS-sinmusica.mp4` («entregado (FINAL CLAUDE)», 8+ días); no llegó a moverse (la Papelera no tiene ningún cuerpo) y desde el 04-11 queda. `_ARCHIVADO.md` ahora acumula (no pierde lo que ya se fue) y `--seco` lo pone al día. (Leandro 04-11: «los cuerpos editados… tu lo que haces es editar el cuerpo y luego lo concatenas a los hooks editados. a ese cuerpo me refiero yo, el editado.») (Leandro 04-11: «los cuerpos JAMÁS debes eliminarlos · los cuerpos editados, viste que a veces hay renovadas con solo hooks y un unico cuerpo? tu lo que haces es editar el cuerpo y luego lo concatenas a los hooks editados. a ese cuerpo me refiero yo, el editado.»)

⛔⛔ (04-11, Leandro) **Las CARDS, los INSERTS y los CLIPS B-ROLL tampoco se eliminan** (como el cuerpo editado; pisa el 03-11 «lo importante a Drive y se borra acá» y el `_stock` de `liberar_disco --intermedios` del 28-10 SÓLO para ellos): quedan en el disco, ni Papelera, ni zip a Drive, ni `--borrar-subidos`, ni intermedio (`liberar_disco --intermedios` → `_stock` queda vacía), tengan los días que tengan. SIN excepción: NI SIQUIERA las copias repetidas (con copia en el banco o repetidas entre tandas) se van (Leandro 04-11 «b-rolls no quiero que borres. ni tampoco cards ni inserts. bastante claro te lo dejé.»; pisa el «si» a «queda UNA» de ese mismo día). Si algo protegido aparece en la Papelera → `python -P scripts/sistema/papelera_protegidos.py --restaurar` SIN preguntar (lo devuelve a su ruta original, nunca pisa). Lo protege el CÓDIGO: `liberar_tandas.es_material_guardado()` / `motivo_siempre()` dentro de `protegidos()` (lo leen `archivar_tandas.py`, `liberar_disco.py --intermedios` y `--aplicar tandas`) + último freno en `a_papelera` y `--borrar-subidos`; test `scripts/verificar/test_material_guardado.py`. CARD = carpeta con «card» (cards/, cards_v1/, hookcards/, pip/cards_real/) o nombre «card*», o imagen `_card*.png` / con «comentario» (card de comentario). INSERT = «insert» en el nombre o la carpeta (c1/inserts/, edit/_insert_oido.mp4 + su placa). CLIP B-ROLL = video en carpeta b-roll/broll/brolls (-CRUDOS/BROLL/, edit/_broll_extra/), _stock/stock, salida de Flow (`_AAAAMMDDhhmm[ss].mp4` — el BANCO entero usa 12 cifras — o `Titulo_<8 hex>.mp4`), pexels_/mixkit_<id> o «broll» en el nombre. NO lo son los renders compuestos que sólo los nombran (av_nosubs_prebroll, _sonido_broll_base, _con_insert, base_sin_insert, *-sin-insert entregado): son el a-roll y se rehacen con el plan. Medido 04-11 (`--seco`, tandas de 8+ días): quedan 516 clips (8,93 GB) + 83 inserts (0,10 GB) + 150 cards (0,01 GB); estricto (04-11 noche): quedan 948 (10,44 GB), a la Papelera 0 de material. Antes iban ≈8,9 GB a Drive-y-borrar. (Leandro 04-11: «tambien guarda las cards,inserts y clips b-rolls».) (Leandro 04-11: «tambien guarda las cards,inserts y clips b-rolls · (sobre los 3 choques: Drive-y-borrar → quedan acá; duplicado exacto del banco → se va la copia de la tanda; _stock no se borra) si»)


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

⛔⛔ (28-10 noche, Leandro) TECHO DE TOKENS POR TIPO DE RENOVADA, TODO INCLUIDO (preparación + edición + verificación + correcciones + criterio / plan de b-roll / visuales con código de sus piezas; afuera sólo los scripts del sistema), en M EQ (= EQ_MODELO de `costo_edicion_tanda.py`; 1 % del plan semanal ≈ 14 M): **A · FOUNDER sólo hooks (cuerpo ya editado)** normal ≈ 22 → TECHO 33 · **B · FOUNDER hooks + cuerpo nuevo** normal ≈ 42 → TECHO 55 · **C · REF/réplica (docs + edición)** normal ≈ 51 → TECHO 55. 55 = tope DURO de cualquier renovada. Al llegar a lo normal → aviso de una línea; al techo → FRENA: ningún agente NUEVO sin OK de Leandro (los que corren terminan su pieza) + desglose (prep · cuerpo · hooks · visuales · verificación · correcciones); con su OK sigue. Margen = el de A: H63 (≈ 29) y H65 (≈ 23) avisan sin frenar («un techo un poco más alto y estamos bien»); H67 (≈ 77) y H68 (≈ 108) frenaban; no sobrelimitar. B y C PROVISORIOS (sin medida limpia): se recalculan tras 2 renovadas de cada tipo. Medido 28-10 (chat 9): A = H61 13,8 · H63 23,1 · H64 15,6 · H65 16,5 · H66 8,7 (edición, cierre del registro) + prep 5,6 (H65/H66) + lo FUERA; B = A + cuerpo ≈ 10 + visuales ≈ 10 (H67 54,6 y H68 64,6 inflados por capas); C = R70 50,8 · R71 37,8 · R74 149,5 · R75 71,0 · H29 33,5. Pisa la vara 15,6 y el «2× la vara» de `reglas/FOUNDER-GRABACION-REAL.md` § 1. Freno automático en el medidor: PENDIENTE (agente HERRAMIENTA de la noche 28-10); hasta entonces el coordinador lo mira con `scripts/comun/medidor_uso.py`. (Leandro 28-10: «una renovada como muchísimo 55 M · promedio + techo algo más alto, por tipo · H63 · H65 (A) me gustaría seguir este ejemplo, un techo un poco mas alto y estamos bien · no sobrelimitar»)

⛔⛔ (03-11, Leandro, PERMANENTE) **Todo costo de tokens que se da (propuesta, estimación o reporte) cuenta TODO lo que necesitó la renovada y cada video DESDE CERO hasta la entrega**: ubicar/identificar/ordenar los clips que llegan (identificar_flow, copiar a adN, variantes), planear (prellenar, mapear, ficha, plan de b-roll, decisiones), docs, editar (coordinador + agentes), correcciones, gates/muestras y entregar. Nunca sólo la etapa de agentes ni sólo los docs: si un script mide una parte (costo_renovacion = docs, costo_edicion_tanda = edición), se suman las partes y se dice qué falta medir. Por video y total de la tanda. (Leandro 03-11: «siempre que costees/devuelvas gasto de tokens, se debe contar TODO lo que necesito la renovada y video. desde 0 (ubicar/ordenar archivos, planear, etc etc) hasta la entrega»)

- ⛔⛔ **11-11 (Leandro): TODA renovada lleva su reporte de costo TOTAL, siempre, de punta a punta** — desde el primer paso del análisis de REFS hasta la entrega en el Drive: `python scripts/analisis/costo_total_renovada.py H<NN> --guardar` → `analisis/_costos/H<NN>-costo-total.md` (+ `costo-total-renovadas.json`). Etapas REFS · DOCS · FLOW (Claude in Chrome, que ningún otro medidor contaba) · EDICION · ENTREGA · SISTEMA · OTRO, en EQ_MODELO y en **% del plan semanal** (`plan_1pct_eq` de `vara-procesos.json`, ESTIMADO). Corre SOLO al `costo_edicion_tanda.py H<NN> --cerrar` (cierre_extras); también se pide a mitad de tanda. En el reporte final a Leandro va la fila de la tanda (% semanal total + por etapa). `costo_renovacion.py` / `costo_edicion_tanda.py` siguen para el detalle de su etapa. (Leandro 11-11: «deben haber reportes de costo de absolutamente todo lo que tenga que ver con una renovada, siempre. desde el primer instante del analisis de REFS, hasta la entrega.»)

**Clips y tropiezos (11-11, Leandro):** todo reporte de costo de una renovada separa lo que cuesta PRODUCIR (clips necesarios × costo limpio por unidad) de lo que cuestan los TROPIEZOS (AVISO de actividad inusual y su manejo, Veo sin audio, repegados, pestaña colgada, imagen o madre rehecha, rojos del cierre, SISTEMA) → `python -P scripts/analisis/costo_clips_tropiezos.py H<NN> [más] [--guardar] [--detalle N]` (0 tokens, < 10 s). Sale solo como sección «Clips y tropiezos» del `<T>-costo-total.md` con `costo_total_renovada.py --guardar` (y por eso en el `--cerrar`). Cada número dice CERTERO (conteo) · MEDIDO (tokens por ventana PEGAR→PEGAR) · DEDUCIDO (% semanal, causa por palabra o herencia). El reporte final de la renovada lleva: clips necesarios/pegados/desperdicio, REAL vs ÓPTIMO y los 3 tropiezos más caros. (Leandro 11-11: «para saber de manera precisa lo que gastaria el proceso de manera optima, midamos la cantidad de clips de cada renovada, y los costos de los errores/complicaciones del proceso de cada renovada.»)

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

(12-10, Leandro) AL TERMINAR CADA EDICIÓN (pieza o tanda) el coordinador agrega los ERRORES a `Downloads/ERRORES-EDICION.md` (sección por día/tanda, la más nueva arriba; tabla: pieza · qué pasó · por qué · qué se hizo · qué falta/para pensar), en lenguaje simple, para que Leandro los lea y piense soluciones. Entra todo: correcciones de Leandro, rojos, imprevistos de los `editor` (su línea «Imprevistos asentados»), falta de material en el banco, fallas de API. Es ADEMÁS de `IMPREVISTOS.md` (ése es para los modelos; éste para Leandro). Al cerrar, decirle a Leandro cuántos errores nuevos hay. (Leandro 12-10: «los errores los registras para al finalizar las ediciones, yo lo puedo leer y pensar soluciones/ ser consciente de los problemas.»)

(12-10, Leandro) Verificación visual con `leer_frames.py`: si Gemini se CUELGA (timeout / sin respuesta, no sólo 429), se sigue con GEMMA (`--modelo gemma-4-26b-a4b-it` por API, o `--local` si la RAM lo permite) y se verifica igual; nunca se deja la verificación sin hacer por Gemini colgado. (H26 ad1/ad5 quedaron sin verificar por eso.) Pendiente HERRAMIENTA: que `leer_frames.py` pase solo a Gemma también por timeout, no sólo por 429. (Leandro 12-10: «cuando se cuelga gemini, ir con gemma.»)

⛔⛔ (19-10, Leandro, H39 chat 11) Cadena de la verificación VISUAL: `leer_frames.py` (Gemini; colgado → Gemma) PRIMERO; lo que Gemma NO PUEDE resolver (respuestas que se contradicen entre cuadros, «no del todo», no ve el detalle, duda si el gesto/objeto está) lo resuelve CLAUDE mirando SÓLO esos cuadros (chicos, 540 px, los mínimos). Nunca se deja una duda visual sin cerrar ni se entrega «Gemma no supo». Pisa el «Claude sólo si no hay API» para estos casos; lo que Gemma contesta claro NO se vuelve a mirar. Ej.: H39 19-10 H02-d/H07-c — Gemma dijo «no se toca la oreja» en un cuadro y «sí» en otro → Claude miró y fijó en qué segundos el gesto se ve. (Leandro 19-10: «lo que gemma no puede hacer que lo haga con claude. regla») (Leandro 19-10: «lo que gemma no puede hacer que lo haga con claude. regla»)

**Leandro NO verifica a mano: «qué falta» = una DECISIÓN (Leandro 24-10 «SI», CHOQUES §18).** En `Downloads/ERRORES-EDICION.md` la columna «qué falta/para pensar» nunca dice «que lo mires / lo escuches»: dice «decisión: A o B (recomendada: …)». Y todo control que hoy le pide a Leandro mirar o escuchar (7 filas de ERRORES-EDICION + 3 reglas «a ojo», auditoría 24-10 BACKLOG D2) se cierra con un DEFAULT o un GATE; mientras no exista, se le manda como decisión A/B, nunca como tarea de mirar. (Leandro 24-10: «SI»)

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

Leandro 07-10 aprobó bajar el tope de agentes simultáneos de 4 a 3 (2 cuando alguno corre MatAnyone/rembg o Whisper). Medido: RAM 15,2 GB, archivo de paginación de 29 GB en un disco C con 34 GB libres; con 4 agentes + VS Code + Brave la memoria comprometida llegó a 41,5 de 43,6 GB y Claude Code mostró «event-loop-stall» de 1-17 s con muchos fallos de página y terminó con el código 3221226505 (cierre forzado). Chequeo antes de lanzar: memoria comprometida < 85 % (SIN PowerShell: python con `ctypes` `GlobalMemoryStatusEx`, comprometida = `ullTotalPageFile − ullAvailPageFile` sobre `ullTotalPageFile`; o `psutil.swap_memory()` + `virtual_memory()`). Ayuda: cerrar navegador y ventanas de Claude/VS Code sin uso, liberar disco (backups `_bak_*` de piezas ya aprobadas, `edit/_old`, temporales) y reiniciar al terminar una tanda. (Leandro 07-10: «si (bajar a 3 agentes a la vez, 2 si pesados)»)

(PISADO 21-10 noche y 24-10 → máximo 3, § Agentes) (11-10, Leandro «más máquina en paralelo») Tope SUBIDO: ≤4 agentes `editor` a la vez (≤3 si alguno corre MatAnyone/rembg/Whisper). El gate de RAM NO cambia: commit < 85 % antes de lanzar otro (Leandro: «RAM a 85 %») [PISADO 10-11: 90 %; se mide SÓLO con `python scripts/comun/ram_commit.py`, ver § Agentes]. Los renders siguen haciendo cola por la GPU. Medir en la próxima tanda si se cae algo por memoria; si se cae, volver a 3. (Leandro 11-10: «pushea esfuerzo/maquina → más máquina en paralelo · RAM a 85%»)

(15-10, R75-H19) Tareas INDEPENDIENTES en una misma tanda (transcribir una pieza, describir los planos de una referencia con leer_frames, gates de otra pieza, preparar el plan de b-roll de otra) → AGENTES Sonnet lanzados en el MISMO mensaje, no en serie en el hilo del coordinador. Sólo UNO usa la GPU a la vez (Whisper/aislar_voz/rembg); los demás van por API (leer_frames sin --local) o CPU. Siguen los topes: ≤4 a la vez (3 con MatAnyone/rembg/Whisper) (AJUSTADO 24-10, §34: máximo 3 editores a la vez, siempre) y commit de RAM < 85 %. El coordinador mientras tanto hace criterio, no espera. (Leandro 15-10: «siempre que puedas, haz tareas en simultáneo (agentes), para aprovechar al máximo el tiempo y máquina»)

(15-10, R75-H19) Al editar una renovada, el OBJETIVO son 3 agentes `editor` trabajando A LA VEZ (no 1-2 esperando). Si una pieza espera una decisión de Leandro (música, «pasalo»), se adelanta igual lo que no depende de ella (editar hasta el cierre con lo provisorio sin entregar; preparar el arreglo en el PLAYGROUND) para no dejar un lugar libre. Siguen: 1 sola con GPU a la vez y commit de RAM < 85 %. (Leandro 15-10: «recuerda 3 agentes a la vez al editar renovada») (22-10) no hay más PLAYGROUND: lo acordado va directo al vigente; cada cambio en una rama de git + respaldo en GitHub

(PISADO 24-10 → máximo 3 editores, § Agentes) (16-10, R75-H19) Siempre se empuja el TIEMPO: los 3 `editor` son el piso, no el techo. Si un 4.º agente acelera la tanda (separar la cola de un agente que tiene 2 piezas en serie, preparar la pieza siguiente mientras otra cierra, gates o transcripción de otra pieza), se lanza sin preguntar, dentro del tope (≤4; ≤3 si alguno corre MatAnyone/rembg/Whisper) y con commit de RAM < 85 %. Si la RAM está arriba: decirle a Leandro qué cerrar (medido 16-10 01:00: commit 96 %, Brave 6,9 GB en 26 procesos) y lanzarlo apenas baje. (Leandro 16-10: «siempre es pusheando en tiempo. entonces puedes lanzar un agente más si lo hace rápidamente también»)

## Control de contexto automático (08-10)

(08-10, Leandro aprobó `analisis/PROPUESTA-CONTROL-CONTEXTO.md`: «OK, en sesión nueva») El gasto es PASOS × CONTEXTO releído; «cortar a ~100 pasos» no lo medía nadie (b2bdab36: 364 pasos, 140 M del coordinador). `.claude/hooks/control_contexto.py` (UserPromptSubmit + PostToolUse + PreCompact + SessionStart «compact», en `.claude/settings.json`) lee el transcript .jsonl de forma incremental (estado en `~/.claude/control_contexto/`), cuenta pasos (message.id) desde la última compactación y toma el contexto del último paso (input + cache_creation + cache_read). COORDINADOR (⛔ 24-11 Leandro «350000, no menos»; pisa 200/250 k y los pasos): ≥330 k → una línea «planificá el corte»; ≥350 k → «checkpoint + corte en el próximo PUNTO SEGURO» (se repite cada 15 pasos). Punto seguro = ningún editar.py/render/`--aplicar` corriendo. Con agentes en curso → pedirle a Leandro `/compact` (verificado 08-10 en 0593267c y b2bdab36: 6 de 6 agentes en curso al compactar avisaron después); sin agentes → checkpoint y sesión nueva con la cola + `estado_reno.py`. CHECKPOINT: el PreCompact escribe solo `<proyecto>/_CHECKPOINT-AUTO-<dd-mm-HHMM>.md` (agentes con id · [TAREA] · estado terminado/EN CURSO/CORTADO · última acción; últimos 6 pedidos; `estado_reno.py` del proyecto nombrado; filas «COMPLETAR»); a mano: `python .claude/hooks/control_contexto.py --checkpoint <session_id>`; después de compactar, el SessionStart dice dónde quedó. AGENTES (los hooks del proyecto corren dentro de los subagentes con `agent_id`/`agent_type`; su transcript es `<sesión>/subagents/agent-<id>.jsonl`): ≥320 k o ≥120 pasos aviso, ≥380 k o ≥150 «TOPE DEL AGENTE» → el `editor` termina el comando en curso, deja `_INFORME.json` con `"parcial": true` (`quede_en`, `falta`, `siguiente_comando`) y responde «parcial»; el coordinador lanza OTRO editor con la ficha y ese parcial (editor.md 0.ter). Medido sobre 214 agentes de 6 días: 16 pasan ese tope y gastaron 275 M de 2.564 M después de él. Umbrales en constantes arriba del script; `--probar <transcript> [--agente]` dice en qué paso avisa/ordena; `--estado <session_id>` el contexto actual. (Leandro 08-10: «OK, en sesión nueva (aprobó analisis/PROPUESTA-CONTROL-CONTEXTO.md); 08-10: «armá el control de contexto»»)

## Registro automático de tokens (09-10)

(09-10, Leandro: «lo que necesites registrar dejalo sistematizado para que se registre y qué se debe hacer con ello») Plan de tokens `~/.claude/plans/te-pregunto-por-las-piped-kazoo.md`. Nadie corre nada a mano: se registra solo y cada veredicto trae su acción. Herramientas en `TOOLING.md`.

| qué se registra | cuándo (solo) | dónde queda | qué hacer con el veredicto |
|---|---|---|---|
| PISO de contexto (1.er paso) por tipo de sesión + skills de plugins cargadas | 1.ª sesión del día (SessionStart `startup|resume`, `registro_tokens.py` → `piso_contexto.py --registrar`) | `analisis/_costos/piso-contexto.json`; aviso en ≤ 4 líneas al abrir sesión | **plugins cargados** → **LEANDRO** los apaga en claude.ai › Settings › Plugins (o `/plugin`): `enabledPlugins` del proyecto no alcanzó (ventana 09-10: 92 de 198 skills eran de plugins); el script confirma solo cuando la lista baja. **piso main/editor/otros > 55 k** → main: podar lo que inyectan los SessionStart (estado, context-mode, codebase-memory) y CLAUDE.md; editor: podar `editor.md`/ficha; otros: brief más corto. **> 25 % de pasos > 150 k** → cortar antes (control_contexto). **agente no-Explore en Opus** → falta `model:"sonnet"` en el `Agent()`. **CLAUDE.md > 20 KB** → `indice_claude.py` y mover a `reglas/`. Muestra mínima: 3 sesiones del tipo (el 1.er veredicto real es el 10-10). |
| MEDICIONES a mano (ffprobe, `python -c`, cat/head/tail de json/log) | cada PostToolUse (`control_contexto.py`), sin salida | `~/.claude/control_contexto/mediciones.jsonl`; ranking en `analisis/_costos/mediciones-a-mano.md` (`mediciones_a_mano.py --registrar`) | a la 3.ª, 8.ª y 15.ª medición el hook dice la alternativa para ESE comando: `pieza_info.py <T> <p> media|informe|rojo|log|json|probe` o `estado_reno.py`. Familia nueva sin script (2.ª vez a mano) → flag en `pieza_info.py`. Revisar el ranking 1 vez por semana (`--desde <fecha> --registrar`) contra la base 02-10..09-10 (3.587, ~763 M techo). |
| COSTO de una tanda editada vs la base (R70 16,2 M · R71 23,9 M) | al `costo_edicion_tanda.py R<NN> --cerrar` (corre `piloto_tokens.py`) | `analisis/_costos/R<NN>-piloto-tokens.md` + fila en `OPTIMIZACIONES-LEDGER.md` | **adoptar** → queda; **parcial** → mirar la categoría «OTRO» y las mediciones; **revertir** (calidad cae) → volver el cambio que lo causó. El contexto del 1.er paso lo da el piso, no el cierre. Correcciones de Leandro: sin medir. |

Trampas: el 1.er paso del coordinador incluye lo que inyectan los hooks de SessionStart; `mediciones_a_mano` es un TECHO (contexto releído por paso). (09-10)

## Reglas traídas del índice (2026-10-09)
> Estaban sólo en CLAUDE.md; el índice se podó a ≤ 20 KB (`indice_claude.py`).

- **Renovación / tanda / «los 10 del día» / brief `MENTRA_INFO_EDITOR_*`** → invocar `/renovacion` y seguir su orden.
- **Editar un creativo** → `RUNBOOK-EDITAR-ADN.md` + `python editar.py <TANDA> [pieza]` (silencioso por default; log en `<tanda>/_logs/`, `--verbose` lo vuelca). Nunca un runner propio: salteaba `qa_cortes`.
- **Cada edición en SESIÓN NUEVA** guiada por `Downloads/<TANDA>/_SIGUIENTE-SESION.md`: hacer la próxima PENDIENTE y actualizarla antes de terminar. ⛔ **La cola es CORTA (tope ~8.000 caracteres, lo avisa `editar.py`)**: ✅ en una línea, una decisión que cambia se REESCRIBE (no se apila abajo), y el detalle (mapeos, mediciones, por qué, lo superado) va al final de `<TANDA>/_HISTORIAL.md`, que no se lee al arrancar.
- ⛔ **Editar = SIEMPRE con agentes** (Leandro 26-09: *«siempre al editar debes hacerlo con agentes»*): agente `editor` (Sonnet, `.claude/agents/editor.md`), una pieza por agente, ⛔ **≤2 agentes a la vez** (31-10, § Agentes; antes ≤3, 07-10, era ≤4; más = la RAM de 15 GB se llena: MemoryError, Claude Code colgado/cerrado — ver «TOPE DE AGENTES»), ⛔ **brief = la FICHA** (`python scripts/guion/ficha_pieza.py <T> <p>` → `<T>/<p>/_FICHA.md`, y el hilo principal completa «DECISIONES DEL COORDINADOR» con lo nuevo y los NÚMEROS antes de lanzar; el agente lee sólo eso — auditoría 27-09); guión, criterio y decisiones nuevas = Opus en el hilo principal. (El piloto en el hilo principal ya se HIZO el 30-09 con R2-GON ad7 — `OPTIMIZACIONES-LEDGER.md`; se edita con agentes.)
- ⛔⛔ **ANTES de lanzar un agente `editor` (01-10, R68 ad1/ad2):** la ficha nueva trae **«Material en disco»** (¿faltan clips contra el spec? ¿la carpeta cayó suelta en `Downloads/adN`?) y el b-roll de la pieza con su `nota`; el FORMATO de cada b-roll (split / insert / full) se **MIDE** (`scripts/verificar/caja_sobre_aroll.py`) y el mapa frase→clip sale de `scripts/verificar/frase_por_plano.py <T> <ref>` (lo que la referencia DICE en cada plano). Lo que falta se le dice a Leandro ANTES, no después. Un agente lanzado con el formato sin medir se corrige a mitad de vuelo. Si la sesión se corta, los agentes se **REANUDAN** (`SendMessage` a su id), no se relanzan. Detalle `reglas/SISTEMA-Y-PROTOCOLO.md` § Antes de lanzar un agente.
- ⭐ **VO sobre b-roll y pantalla dividida van por `editar.py`** (01-10): con `<pieza>/storyboard.json` (imágenes, `zoom`/`foco` y `max_plano` POR BEAT; sin `_pre/`) el mismo `python editar.py <T> <p>` corre build_av → aire `--vo` → subs (`sub_zonas`) → `rotulos` + cartel → fx → cierre; con `edit/split.json` el paso `build` compone el split solo. **Gate nuevo `planos_vs_prompts`** en `qa_reno`: cada plano de la referencia tiene prompt o `PLANO FUERA: <ref> plano N — motivo` (avisa hasta R69, corta desde R70).
- ⛔ **Leandro pide ver o comparar textos → se PEGAN enteros en el chat** (01-10: «pasámelos aquí ambos»), y antes de decir «no lo tengo» se mira el disco: la transcripción de cada referencia está en `Downloads/<T>/_referencias/edit/transcripts/` (`frase_por_plano.py … --guion`).
- ⛔ **Corrección = SÓLO lo pedido** (Leandro 30-09): si no cambia lo que se DICE → `editar.py … --desde <paso> --hasta fx` + duración igual, sin transcribir ni cierre completo; si cambia el habla, ruta completa sólo de esa pieza (`RUNBOOK-EDITAR-ADN.md`, cabecera).
- ⛔⛔ **Frames: NO se miran** (Leandro 27-09: «preferible no analizar frames por el gasto de tokens. utiliza las transcripciones solamente») — se verifica en texto: transcripciones, gates, cajas medidas, `freezedetect`; un hecho visual sin gate → `leer_frames.py` (Gemini, vuelve texto). Hoja de contacto sólo si es crítico y no hay otra forma, y se dice.
- **Verificadores** en `scripts/verificar/` (`ver_freeze` · `aire_bloques` · `que_dice` · `tramos_broll` · `banco_libre` · `hoja_escasos` · `parchar_job` · `salud_sistema` · `test_cortes` · `cuadro_intruso` — todo entregable compuesto por capas, 27-09). ⛔ Ningún script al scratchpad (así se perdió `asmr61.py`) ni con rutas adentro.
- **Flujo:** la Matriz + los 10 hooks se muestran a Leandro ANTES de los bloques · el doc de bloques SE GENERA con `armar_bloques.py`, nunca a mano.
- **Al llegar clips:** la primera cuenta es guiones DISTINTOS (por diálogo) vs. bloques (`qa_clips_generados.py`); si coinciden, toda diferencia con el .md se ADOPTA; un bloque puede faltar a propósito: preguntar.
- ⛔⛔ **Una corrección de Leandro se asienta en los CUATRO lugares que se leen, en el momento** (30-09): el **RECORDATORIO AUTOMÁTICO** `.claude/hooks/protocolo_renovacion.py` (se inyecta en cada mensaje que nombra una renovación/tanda/guión) · la skill (`~/.claude/skills/<skill>/SKILL.md`) · una línea acá · `reglas/<tarea>.md` (+ IMPREVISTOS si es falla). Medido: «no importa lo de riego» (23-09) quedó sólo en su sesión, el recordatorio y la skill siguieron diciendo lo contrario y el error volvió el 30-09; además repetía números viejos (105-112) — **el recordatorio NO repite números ni reglas de copy, apunta acá**. ⛔ **VOCABULARIO (Leandro 01-10): «hook» = SÓLO el hook de un video/guión**; a ese script se le dice «recordatorio automático», nunca «hook» (la carpeta `.claude/hooks/` es nombre de Claude Code y no se cambia).
- (PISADO 24-10 → reglas/SISTEMA-Y-PROTOCOLO.md § Reglas traídas del índice: NO FALLAR > velocidad/volumen > tokens) **Prioridad (Leandro 27-09): NO FALLAR > tokens > tiempo**; los estimados, medidos o rotulados como estimados.
- ⛔⛔ **Nunca un agente `fork` desde una sesión larga** (01-10: ~400 k tokens en 4 min — hereda TODO el hilo y lo re-lee en cada paso). Siempre agente NUEVO (`general-purpose`/`editor`, Sonnet) con un brief cerrado: rutas, qué hacer, qué entregar.
- **El ejemplo de una regla se audita como la regla** (el ejemplo se copia literal).
- ⛔ **Todo pedido a un agente EMPIEZA con `[TAREA: <TIPO> · <pieza>]`** — TIPO = EDICION · CORRECCION · PDF · HERRAMIENTA · ANALISIS · TRANSCRIBIR · OTRA (p. ej. `[TAREA: CORRECCION · R66 c5]`). La lee `costo_edicion.py`; sin ella la medición adivina y se equivoca (28-09).
- ⛔ **Optimizar (tokens/tiempo) = `analisis/OPTIMIZAR-FRAMEWORK.md`**: base medida con `scripts/analisis/costo_edicion.py` → hipótesis DERIVADA → guarda de calidad → OK de Leandro → piloto → medir DESPUÉS → fila en `analisis/OPTIMIZACIONES-LEDGER.md`. Toda propuesta dice tokens y tiempo con su nivel (medido/derivado/estimado).
- ⛔ **Renovación nueva (docs de producción/bloques + análisis de referencias): informar QUÉ se hace y CUÁNTO cuesta** (Leandro 01-10) — ANTES: `python scripts/analisis/costo_renovacion.py --plan` y decírselo (etapas + tokens y tiempo MEDIDOS, n y rango); AL CERRAR los docs: `costo_renovacion.py R<NN>` y reportar lo real contra la base. Detalle `reglas/SISTEMA-Y-PROTOCOLO.md` § Costo de una renovación.
- Mapas: `ARQUITECTURA.md` (modelo mental) · `SISTEMA.md` (catálogo) · `TOOLING.md` (cada script) · `RENOVACIONES-ESTADO.md` + `guiones/_RENOVACIONES.md` (estado de tandas) · `FEEDBACK-GONZA.md` (auditorías, método por ángulo) · `MENTRA-METRICAS.md` · `analisis/R64-R65-BROLL-Y-ENCUADRE.md`.
- Docs de formato para pasar afuera: `analisis/MENTRA-PIZARRA-FACELESS-como-se-hacen.md` · `MENTRA-ANIMADO-Y-PIP-como-se-hacen.md` · `MENTRA-3D-CINEMATIC-GOLDEN-como-se-promptea.md` (cada uno dice qué NO copiar del corpus viejo).
- ⛔⛔ **Lo repetitivo va a LOCAL** (Leandro 04-10: «todos los procesos recursivos/repetitivos se sistematicen en LOCAL… reducir su gasto de tokens»; medido R68: estado 47 M · avisos de agentes 44 M · asentar reglas 40 M): estado de una tanda → `scripts/estado/estado_reno.py <T>` (nunca leer cola/json/logs a mano) · aviso de agente terminado → NO se lee su `.output`, una línea y, al terminar todos, `estado_reno.py` (el `editor` deja `<pieza>/_INFORME.json`) · regla nueva → `scripts/sistema/asentar_regla.py <regla.json>` · entregar a Descargas → `scripts/entregar.py` · cartel → `scripts/componer/cartel_auto.py` (`"cartel_auto": true`) · sesión de coordinación: cortar/compactar a ~100 pasos (el contexto pasa de 260 k a 640 k por paso). Una tarea que se repite a mano por 2.ª vez → script. Detalle `reglas/SISTEMA-Y-PROTOCOLO.md` § Medir y proponer.
- ⏱ **Costo de EDITAR una tanda = REGISTRO automático** (Leandro 04-10): la 1.ª corrida real de `editar.py` sobre `R<NN>` anota el inicio en `analisis/_costos/registro-edicion.json`; al entregar la ÚLTIMA pieza: `python scripts/analisis/costo_edicion_tanda.py R<NN> --cerrar` (agentes por `[TAREA]` + coordinador por los pedidos que nombran la tanda, y en qué) y se le reporta a Leandro contra la base R68 (agentes 210 M exactos · total 350-410 M · ~50-58 M por pieza). Para que mida bien: la sesión de edición es SÓLO de esa tanda y el pedido que cambia de tema nombra su tanda.
- ⛔⛔ **LOCAL antes que leer, también en el `editor`** (Leandro 04-10, 2.ª tanda; R68: 93 M de 210 M de los agentes fueron leer y diagnosticar a mano): rojo → `<pieza>/edit/_ROJO.md` (lo escribe `editar.py`; `diagnostico_rojo.py`) · flags de un script → `scripts/_RECETAS.md`, nunca leer el código · config/timeline/texto/duraciones → `scripts/estado/pieza_info.py` · storyboard VO → `scripts/guion/armar_storyboard.py` · `_edicion.json` → `scripts/guion/prellenar_edicion.py` · DECISIONES → `ficha_pieza.py --decisiones-auto` · cola → `scripts/estado/cola_actualizar.py` · coherencia y tamaño de texto = controles del cierre · preguntas visuales → `leer_frames.py --local` (Gemma en la GPU, 0 Gemini). Queda en Claude sólo el criterio.
- ⛔ **Entregas y VOCABULARIO de Leandro** (04-10): lo que Leandro tiene que USAR o VER (muestras, docs de producción, música, extractos) va a `Downloads/` —su carpeta de acceso fácil— con nombre fijo (`scripts/entregar.py`); los videos finales siguen en `Downloads/FINAL CLAUDE/` («están perfectos»); muestras de opciones: TODAS juntas o se dice en el mismo mensaje cuáles faltan · «doc madre» = el `.docx` de guiones del cliente (no el doc de producción) · «el audio» de una pieza VO = su MÚSICA (la VO la tiene él) · «VIDEO VISUAL — NO lleva guion» = slideshow sin voz, no falta nada · ⛔ (05-10) **Leandro DICTA por voz** («Rejux» = rehooks, «jingo» = Ginkgo) y **numera por el orden de los zips del Drive, no por nuestra R** («r70 y r71» eran los rehooks R72/R73): una R sin material → ver qué tanda tiene material o pedido abierto y confirmar con opciones concretas; un mensaje cortado a mitad del turno («..deben aparecer») continúa el anterior · entregas a Drive: MENTRALABS › `R<NN>` › subcarpeta (p. ej. `rehooks`), subir con `scripts/drive/servir_cors.py` (`_RECETAS.md`) · imprevisto «hasta lo mínimo» incluye lo NO especificado que ahorra una vuelta (vocabulario, dónde vive un archivo, qué entrega espera). Detalle `reglas/SISTEMA-Y-PROTOCOLO.md` § Dónde vive cada renovación.
- ⛔⛔ **Modelos (Leandro 04-10, pisa el «todo Opus 5.5» del 03-10): OPUS = coordinador** (hilo principal: criterio, guión, decisiones) · **AGENTES = SONNET** (`editor`, correcciones, análisis): `model: "sonnet"` en cada `Agent(...)` o el `editor` sin `model` (su definición ya es Sonnet); nunca `model: "opus"` a un agente, SALVO HERRAMIENTA (26-10: scripts/extensiones/apps = `model: "opus"` + `effort: "xhigh"` → § Agente trabado).
- ⛔ **Orquestación por capas (07-10, PLAN, piloto pendiente; la regla vigente sigue siendo AGENTES = SONNET):** Haiku 5.5 sólo para trabajo que un gate determinista verifica; escalada Haiku → Sonnet → Opus por fallo; criterio de decisión fijado antes del piloto. Detalle `reglas/ORQUESTACION-POR-CAPAS.md`. No cambiar el `model` de ningún agente hasta el piloto y el OK de Leandro.
- ⛔ **Pieza nueva, ORDEN de preparación (04-10, R69):** `prellenar_edicion.py <T> --piezas …` (crea `_edicion.json`; sin él `mapear_pieza` corta) → pieza VO: `transcribir_vo.py` (en background) → `armar_storyboard.py` · pieza a-roll: `mapear_pieza.py` → recién ahí `ficha_pieza.py --decisiones-auto` (antes deja «Mapa a nuestro guión: falta») → editor.
- ⛔⛔ **Google Flow: NINGUNA conexión automática** (Leandro 08-10: Google le marcó «actividad sospechosa/inusual»; «elimina cualquier conexión con google flow»): perfil `~/.flow_perfil` BORRADO y los scripts que abrían Flow (`generar`, `flow_runner`, `login`, `importar_sesion`, `descubrir`, `_comun`) fuera de servicio en `scripts/flow/_DESACTIVADO-08-10/` (`.off`). Leandro genera los clips A MANO en Flow; nunca abrir Flow con Playwright/camoufox/Chrome MCP ni copiar su sesión de Google. Siguen `flow_ids.py` (nombre = id) · `cola.py` · `elegir.py` (locales). Detalle `reglas/BLOQUES-Y-GENERACION.md` § Generación automática. 🔓 26-10 (Leandro): EXCEPCIÓN PILOTO — Claude in Chrome en su Chrome real, programa dentro de la pestaña, Leandro mirando · ✅ después del piloto: EXTENSIÓN PROPIA «Cola Flow» (`scripts/flow/extension/`, rama `flow-extension`; Chrome real, Leandro mirando, Lite LP 0 puntos, frena ante costo/desafío); el resto sigue prohibido (mismo §).
- ⛔⛔ **TOPE DE AGENTES `editor` A LA VEZ = 3, y 2 cuando hay recorte MatAnyone/rembg o Whisper en curso** (Leandro 07-10; pisa el «≤4»): la PC tiene 15,2 GB de RAM y con 4 agentes la memoria comprometida llegó a 41,5/43,6 GB → Claude Code se congela («event-loop-stall», majflt) y se cierra con el código 3221226505. Antes de lanzar uno más: **`python scripts/comun/ram_commit.py`** (12-11, UNA línea: «commit 67 % · OK lanzar (< 90)» rc 0 / «… · ESPERAR (≥ 90)» rc 1). El tope es UNO: `UMBRAL_COMMIT_PCT` ← `scripts/comun/decisiones/ram_commit.json` (90 % desde el 10-11, antes 85); nunca medir a mano, con PowerShell/`Get-CimInstance` ni copiar el número en otro script (`from comun.ram_commit import puede_lanzar`). ⭐ **Whisper va de a UNO por el sistema** (07-10): todo Whisper se carga con `scripts/comun/gpu_lock.py::cargar_whisper` (turno de uno en la máquina, espera en vez de cargar otro en CPU; carga directa 6,9 GB en vez de 11,7); script nuevo nunca `whisper.load_model`; quién lo tiene: `gpu_lock.py --estado`.
- **/ritmo:** máx. 2 estímulos ALTOS en 0,5 s y 3 en 1 s; después un MEDIO o 1,5 s de BAJO · dos a <0,12 s = un golpe · **un SFX nunca va solo** (con transición/gráfico/texto/zoom, ventana −0,28/+0,15) · se alinea el **ataque** del SFX, no la muestra 0 · zoom seco: efímero (≤3 palabras) o mantenido (una oración).
- **Un recurso existe sólo mientras HACE algo**: el recorte persona/fondo sólo donde la caja del elemento solapa con el alfa de la persona (se mide).
- Clips y proyectos: `Downloads/<PROYECTO>/adN/` (cada carpeta con `_QUE-ES.md`); finales en `Downloads/FINAL CLAUDE/`.
- (PISADO 24-10 → sólo los MEDIOS; queda el texto, § Dónde vive cada renovación) **Tandas cerradas se borran del disco** (R29-R42, R46, R47): re-editar una vieja = bajar sus clips del Drive primero.
- Grafo de código: MCP `codebase-memory` (proyecto `C-Users-user-Downloads-EdicionClaude`) para preguntas estructurales sobre los `.py`.
- ⛔ **Referencia REPETIDA entre renovadas = NO se re-analiza** (Leandro 05-10): caché GLOBAL por CONTENIDO `analisis/_cache-referencias/` (`scripts/comun/ref_cache.py`): SHA-256 del video (mismo archivo con OTRO nombre, p. ej. `R68/jj7` = `R70/G1`) o firma visual (re-exportado); `analizar_referencias.py`, `preflight_referencias.py` y `musica_referencias.py` lo restauran SOLOS renombrado (análisis, transcripción, auditoría, preflight, música) y guardan al terminar; la VARIANTE (mismo cuerpo, otro HOOK: `R71/G7`-`G9`, `R65/vid3`-`R66/n1`) se avisa y SÍ se analiza entera; `--rehacer`/`--solo` lo saltean; registro en `_analisis/_reusadas.json`; `ref_cache.py --lista`. Sobrevive al borrado de la tanda.
- ⛔ **Las REFERENCIAS se analizan UNA sola vez, para el doc de producción** (Leandro 07-10): lo que sale (`_analisis/<ref>.md|.json`, `<ref>_PLANOS.json` + `_planos/` = un cuadro por plano, `_dudosos/_RESPUESTAS.json`, los prompts del doc) es la fuente de ahí en adelante; al generar, editar o corregir NO se vuelve a mirar ni a analizar la referencia — sólo si es imprescindible, lo mínimo, y se dice. Sin cuota de Gemini, el contenido de cada plano lo describe un agente Sonnet sobre `planos_a_cuadros.py` (un cuadro por plano), una vez.

**Docs de producción: se corrige SIEMPRE la copia de `Downloads/PRODUCCIÓN/`** (Leandro 11-10): es la que él usa (PDF + `.md` gemelo). `pdf_auditoria.py` y `omni_desde_bloques.py` escriben en `Downloads/` raíz → tras regenerar, copiar PDF y `.md` a `Downloads/PRODUCCIÓN/<renovada>/` (16-10: una carpeta por renovada) (respaldo del viejo antes; `diff` del `.md` para no perder nada que sólo esté en esa copia). Una corrección no está terminada hasta que la copia de PRODUCCIÓN tiene el cambio. (Leandro 11-10: «de la carpeta produccion corrige siempre»)

**FÁBRICA DE PDFs (03-11, Leandro: «que los pdf regulares (produccion/bloques, foco visual, etc) se fabriquen sin uso de Claude»):** `scripts/pdf/fabrica.py` vigila y arma SOLA, sin tokens, cada PDF regular (prompts de Flow, producción, configs `_pdf-*.json`, informes `.md` con `<!-- pdf -->`, foco visual de cada renovada apenas sus finales caen en `FINAL CLAUDE/<T>/` → `FOCO VISUAL/<T>/FOCO-<T>.pdf`), incluida la copia a PRODUCCIÓN de arriba (respaldo + no pisa una copia con cambios propios: deja `analisis/_fabrica/DIFF-*.txt`). Claude **sólo guarda la fuente** y mira `python scripts/pdf/fabrica.py --estado` (✅ / ⛔ + `analisis/_fabrica/ROJO-*.txt`); NO corre la cadena del PDF a mano ni copia a PRODUCCIÓN mientras la fábrica está VIVA (pisan el mismo config). A mano sólo si está APAGADA. Un informe nuevo se escribe como `.md` (no código reportlab) → `md_a_pdf.py`. La revisión de páginas antes de entregar (01-11) sigue igual. Medido: etapa PDF de una renovación = mediana 4,2 M tokens · 17 pasos (`costo_renovacion.py --plan`, n=14) → ~0. Detalle `scripts/_RECETAS-MANUAL.md` § FÁBRICA DE PDFs.

(13-10, R4-MADRE ad7) Corrección de un WINNER ya publicado: los rojos que ya traía el entregable original (p. ej. coherencia por orden de takes, `broll_reuso_founder`, `broll_3s`) NO importan y NO se arreglan (el winner no se cambia). Se corre con `--sin-etapas` y se entrega si el cierre sólo muestra esos rojos con los MISMOS clips/tramos que el viejo; cualquier rojo nuevo (o el mismo con otro clip/tramo) frena. Se corrige sólo lo pedido. (Leandro 13-10: «al ser winner, no importa»)

⛔⛔ **TIEMPOS = FECHA Y HORA del PC, SIEMPRE (Leandro 19-10, 2.ª vez):** toda mención de tiempo a Leandro (fecha, hora, «hoy», plazos, cuánto falta, a qué hora termina, cuánto tardó) sale de `date "+%d-%m-%Y %H:%M"` en Bash (o mtime con `date -r <archivo>`) medido EN ESE MOMENTO, nunca estimado ni arrastrado de antes en la conversación. (Leandro 19-10: «siempre que hablemos de tiempos, debes verificar la hora en mi pc. / fecha y hora»)

⛔⛔ **TIEMPOS = FECHA, HORA Y SEGUNDOS del PC (Leandro 19-10):** se le dice con el formato `DD-MM-AAAA HH:MM:SS`, sacado de `date "+%d-%m-%Y %H:%M:%S"` en Bash en ese momento (o `date -r <archivo> "+%d-%m-%Y %H:%M:%S"` para un mtime). Vale para toda mención de tiempo: hora, «hoy», plazos, cuánto falta, a qué hora termina, cuánto tardó. Nunca se estima ni se arrastra de antes en la conversación (pisa la versión sin segundos). (Leandro 19-10: «siempre que hablemos de tiempos, debes verificar la hora en mi pc. / fecha y hora / los segundos tambien»)

(PISADO 24-11 → § Prioridad y jerarquía de reglas (24-11): VELOCIDAD > TOKENS > NO FALLAR) (24-10, Leandro) Prioridad: NO FALLAR (calidad y piezas DIFERENTES) > velocidad/volumen > tokens. PISA el «NO FALLAR > tokens > tiempo» del 27-09. Los estimados siguen rotulados como estimados. (Leandro 24-10: «§13 prioridades: «corrige». CLAUDE.md pasa a «NO FALLAR (calidad y piezas DIFERENTES) > velocidad/volumen > tokens».»)

- ⭐ **EXCEPCIÓN a «Frames: NO se miran» (02-11, Leandro): video cuyo OBJETIVO es COPIAR UN ESTILO DE EDICIÓN** (un tutorial, 3 reels del mismo estilo para el banco de estilos; NO una renovada con referencias) → Claude SÍ mira capturas. Cómo: hoja de contacto a 1 fps (una fila por video, `fps=1,scale=…,tile=CxR`, SIN drawtext: segfault en Windows) = un video de ~45 s en UNA imagen; la lee un AGENTE APARTE (la imagen no viaja en la sesión del coordinador); salida = 2 renglones por video + el párrafo de lo COMÚN a los 3 (eso es el estilo). Renovadas con referencias / réplicas: SIN cambio (sistema + Gemini/Gemma; Claude sólo lo que Gemma no resuelve). Revisar piezas editadas: SIN cambio. Origen: video de Lorena Bordonaba 30-10 (`analisis/externos/LORENA-BORDONABA-2026-11-02.md`). (Leandro 02-11: «puedes hacer uso de capturas de pantalla con Claude · 2- solo para videos con objetivo de copiar estilos de edición (no renovadas con referencias)»)

## Nada de ventanas a la vista

**Ninguna ventana de consola/PowerShell visible para Leandro (09-10).** Ni el coordinador ni los agentes llaman `powershell`/`pwsh`/`cmd /c start` desde Bash para medir (RAM, GPU, disco, procesos): python (psutil del `.venv-matanyone`, `shutil.disk_usage`) o `nvidia-smi`. Todo `subprocess` que lance un proceso de consola en Windows usa `scripts/sistema/sin_ventana.py` (CREATE_NO_WINDOW); un proceso independiente de la sesión = CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP, NUNCA DETACHED_PROCESS (queda sin consola y cada hijo — python, ffmpeg, powershell — abre una ventana nueva). (Leandro 09-10: «estas lanzando scripts en powershell? no quiero que me aparezcan»)

## Error reportado por Leandro → CAUSA RAÍZ, no sólo el síntoma (10-10)

Cada vez que Leandro marca un «corte bug» o cualquier error, NO alcanza con arreglarlo y anotar el síntoma: se entiende POR QUÉ surgió, sin apresurar la conclusión. Orden: (1) MEDIR el entregable real (no suponer): dónde, cuántos cuadros, en qué archivos más pasa (el hook solo, el completo, las otras piezas de la tanda). (2) Seguir la cadena hasta el ORIGEN: qué paso/script produjo el dato malo y por qué ese paso lo permitió (qué supuesto falló), y por qué NINGÚN gate lo vio. (3) Recién ahí arreglar el origen (default del script / gate nuevo), no sólo el caso. (4) La fila de IMPREVISTOS.md lleva síntoma → cadena de causas → por qué el gate no lo vio → arreglo. Ejemplo H22 ad6 (10-10): flash de 1 cuadro de Gonza tras el b-roll en el completo; el origen no era el completo sino el HOOK: el último cutaway terminaba en 5,833 y el video (voz + cola) en 5,867 → 1 cuadro de a-roll al final, que ningún gate mide (ad2: 3 cuadros). (Leandro 10-10) (Leandro 10-10: «cada vez que te diga corte bug o alguna error, quiero que no solo anotes el error, sino también porque surgió el error sin apresurarte a dar una conclusión, porque es necesario entender bien el error a raiz.»)

## Error encontrado en algo ya entregado → se arregla SIN pedir OK; el corte nunca sobre palabra (11-10)

Cuando un gate nuevo o un barrido encuentra un error (micro-plano, corte bug, flash) en una pieza YA entregada, se arregla directamente: no se le pregunta a Leandro «¿lo arreglo?». Al nacer un gate nuevo se barre TODO lo entregado de la tanda (hooks y completos), no sólo lo reportado. Todo borde nuevo o movido por el arreglo (estirar un cutaway, mover un cambio de fondo, la costura hook→cuerpo) cae en una minipausa ENTRE palabras, nunca a mitad de palabra. Caso FOUNDER H21/H22 (11-10): barrido `micro_plano` → H21-ad1/ad2 hook y H21-ad9-completo. (Leandro 11-10) (Leandro 11-10: «no hace falta mi ok, recuerda que el corte no debe ser sobre palabra.»)

## «Terminado» = cierre verde · ETAPAS antes de cada render (11-10)

(11-10, Leandro) Los controles del cierre corren ANTES de cada render: `editar.py` lanza solo `scripts/verificar/etapa_pieza.py <T> <p> av` antes de `subs` y `… texto` antes de `fx`; rojo = ese render no corre y se arregla ahí. El coordinador dice «terminado/entregado» a Leandro SÓLO cuando `estado_reno.py <T>` muestra la pieza «entregada» (o «con rojos aceptados»), nunca con «entregada CON ROJO», «sin cierre» o con el informe del agente en rojo; `scripts/entregar.py … final` se niega en esos casos. Medido antes del cambio: 86/93 piezas con rojo en el 1.er cierre, ~10 cierres por pieza. (Leandro 11-10: «a veces me dices que terminaste un video pero saltan rojos, entonces no lo finalizaste. la idea es que en el mientras haces cada tarea, lo identifiques y lo hagas bien al tiro.»)

(11-10) Una receta a mano va en `scripts/_RECETAS-MANUAL.md`, NUNCA dentro de `scripts/_RECETAS.md` (generado): `scripts/sistema/recetas.py --escribir` lo reescribe y borra lo agregado ahí (11-10: 7 secciones del 10/11-10 se recuperaron de la copia previa). (COORDINADOR 11-10)

## Vocabulario de Leandro

(11-10) «APERTURA(S)» en el editor de retoques = la animación de ENTRADA de cada texto en pantalla / subtítulo y de cada b-roll (cómo aparece), NO el arranque del video (V8b hizo sólo la entrada del video: queda, pero no era el pedido). Ante «apertura» sin objeto → preguntar a qué elemento. (Leandro 11-10: «aperturas en textos o subtitulo, y b-rolls.»)

(21-10) «PROMESA» = tarea que se prometió hacer en un MOMENTO dado (con gatillo: «después de entregar la tanda», «en la próxima renovada»). NO es «PENDIENTE» (lo que espera sin momento fijo). Viven en `PROMESAS.md` (raíz de EdicionClaude): qué · gatillo · estado. Al abrir sesión y al cerrar una tanda se mira qué gatillos se cumplieron y se avisa/cumple; al decir «después hacemos X» se anota ahí en el momento. (Leandro 21-10: «a ese tipo de cosas llamalas 'PROMESAS', no es PENDIENTE, es una tarea que se prometió hacerse en tal momento») (Leandro 21-10: «a ese tipo de cosas llamalas 'PROMESAS', no es PENDIENTE, es una tarea que se prometió hacerse en tal momento»)

(02-11) «TEXTO DINÁMICO» = TEXTO EVENTUAL (el énfasis puntual de lo que se dice; mismo recurso, dos nombres). Un brief o una ficha que diga «texto dinámico» se lee como texto eventual, con todas sus reglas (sin caja, una lectura por tramo, tipografía A/B) → reglas/SUBS-CARTELES-OVERLAYS.md § TEXTO DINÁMICO. (Leandro 02-11: «hay textos eventuales (TAMBIÉN LOS VAMOS A LLAMAR 'TEXTOS DINÁMICOS')») (Leandro 02-11)

## Entregas: lo entregado NO se pisa

⛔⛔ (12-10 noche, Leandro) Un ENTREGABLE ya hecho (`FINAL CLAUDE/…`, completos, hooks, cuerpos, `Downloads/MUESTRA-…`) NO se sobrescribe para hacer una versión nueva: la versión nueva va a un archivo/carpeta NUEVO al lado (`…-CUERPO-NUEVO/`, `…-v2`), y la anterior queda usable tal cual, por si hay que entregar algo en ese momento. Antes de correr un script que escribe en una ruta fija (`hook_mas_cuerpo.py` sin `--out-dir`, `entregar.py`, `editar.py` de una pieza entregada), pasarle una salida nueva. Sólo se reemplaza cuando Leandro dice explícitamente «reemplazá». Almacenamiento no es excusa: si falta lugar, comprimir. Caso: 12-10 «rehacé los completos con el cuerpo nuevo» → se pisaron 11 completos viejos; hubo que rehacerlos desde la copia del cuerpo v1. (Leandro 12-10: «no prefiero que MODIFIQUES, porque rompe en caso de tener que entregar algo en este momento. si el tema es de almacenamiento, intenta comprimir o poner en github.»)

⛔⛔ (19-10, Leandro) ORDEN DE `FINAL CLAUDE`: (1) los COMPLETOS entregados van en la carpeta de su renovada, nombre «H<NN> <TIPO> - <TEMA>» (p. ej. «H40 FOUNDER - TAPA VS BAJA»); (2) SUELTOS en la raíz de FINAL CLAUDE sólo los HOOKS editados y el CUERPO a chequear, y sólo en renovadas de UN cuerpo + varios hooks (FOUNDER); suelto = la última versión de cada uno, sus versiones viejas → `vN/` de la renovada; (3) dentro de cada renovada: suelto = la ÚLTIMA versión de CADA pieza (puede mezclar v3 y v4) y carpetas `v1/ v2/ …` SÓLO si hay versiones anteriores guardadas (nada se borra ni se pisa); (4) el programa NO se cambia (Leandro: «no»): la copia suelta que deja `editar.py` (espejo de `estado_reno`) sigue saliendo; en las renovadas que NO son FOUNDER ese completo suelto se PASA a la carpeta de su renovada como último paso de la entrega, después de `estado_reno` «entregada»; (5) al mover, actualizar las rutas que nombra la cola `_SIGUIENTE-SESION.md`. Primera pasada sobre lo que hay hoy: lista de movimientos → «sí» de Leandro → mover (`Downloads/PLAN-ORDEN-DE-ARCHIVOS-v1.md` § 7). (Leandro 19-10: «carpeta FINAL CLAUDE SE DEBE ORGANIZAR ASÍ: videos completos entregados en la carpeta correspondiente a su número y tipo de renovada (por ejemplo: 'H40 FOUNDER'), y en FINAL CLAUDE de manera suelta vas a poner los hooks editados para chequear, lo mismo con los cuerpos a chequear (estos dos sólo con las renovadas que llevan un único cuerpo y múltiples hooks). En cada carpeta de renovada, debe verse carpetas de las distintas opciones (sólo en caso de tener guardado videos de versiones anteriores) y de manera suelta los videos de la más reciente versión, la última de la corrección.»)

⛔⛔ (19-10, Leandro, H39 chat 12) LINK DE UN .mp4 EN EL CHAT = la COPIA DE VISTA PREVIA, nunca el entregable: la vista previa de VS Code no decodifica AAC (el audio de los entregables) → el video se ve MUDO. Antes de pasar links: `python scripts/comun/preview_con_sonido.py <mp4|carpeta> ...` → `Downloads/_PREVIEW/<mismo nombre>.mp4` (video copiado, audio MP3 192k, ~0,25 s por archivo, no rehace si está al día) e imprime el link listo `[x.mp4](../_PREVIEW/x.mp4)`. El entregable (AAC, para Meta/Drive) NO se toca; al lado del link de preview puede ir la ruta del final. (Leandro 19-10: «las preview que me das de los .mp4 no tienen sonido, soluciona para ahora y futuro».) (Leandro 19-10: «las preview que me das de los .mp4 no tienen sonido, soluciona para ahora y futuro»)

⛔⛔⛔ (19-10, Leandro, 2.ª/3.ª vez) SUBIR A DRIVE = SIEMPRE con la cuenta `/u/0/` = leannnroldan@gmail.com (tres «n», 15 GB, la de Leandro): URL `https://drive.google.com/drive/u/0/folders/<id>` — en el brief a un agente y en el navegador, NUNCA `drive/folders/<id>` sin `/u/0/` (Chrome abre `/u/1/` = leaaroldan@gmail.com, dos «a», 30/30 GB LLENA, dueña de MENTRALABS). Antes de soltar: leer el email activo (`aria-label` «Cuenta de Google») = leannnroldan. «Tu almacenamiento está lleno» ⇒ CUENTA EQUIVOCADA: cambiar a `/u/0/` y reintentar; JAMÁS pedirle a Leandro que libere espacio sin haber verificado la cuenta (19-10 se le pidió 2 veces y era la cuenta). (25-10, Leandro) El conector Google Drive (MCP) ahora entra como **leannnroldan** (la misma cuenta de `/u/0/`): crea carpetas, renombra, mueve, manda a la papelera y verifica (`search_files parentId=…`, `fileSize` = disco) lo subido por Chrome; sube sólo archivos CHICOS (PDF, .md, guiones: van en base64 por el chat). Los VIDEOS siguen por Chrome con `/u/0/` + `servir_cors.py` (40 MB en base64 no entran). (Hasta el 24-10 entraba como leaaroldan y no podía mover/borrar lo de leannnroldan: quedó viejo.) Receta: `scripts/_RECETAS.md` § servir_cors. (Leandro 19-10: «unas pares de veces con el mismo problema… para que no vuelvas a confundirte».) (Leandro 19-10: «unas pares de veces con el mismo problema. haz lo que tengas que hacer para que no vuelvas a confundirte y tenga que estar iterandote siempre.»)

⛔ (19-10, Leandro) Al ENTREGAR o subir una versión nueva de una renovada, actualizar en el artifact REAL https://claude.ai/artifact/Qk4SbzTVBqrtSktt17iBSQ (es de otra org: ArtifactData falla → por Chrome; la «Copy» F6eaAbqfmckkJarpbkGb6c NO se toca nunca) la 1.ª línea de `notaEditor` («Notas de Lean») de esa renovada (`renovadas/<id>`, campo `codigo` = H<NN>) con el número de entrega «H<NN>-V<n>» (mismo formato que el campo `archivo`), vía `ArtifactData` (`update`/`batch` con `if_version`), dejando intacto el resto del texto de la nota. No se toca el HTML ni otros campos. Si el código de la renovada no está en el artifact, avisar a Leandro, no inventar. (Leandro 19-10: «en el artifac poner también en las notas de las renovadas la versión de renovada que es» → opción a.) (Leandro 19-10: «en el artifac poner también en las notas de las renovadas la versión de renovada que es → «a»: primera línea de «Notas de Lean» = número de entrega H<NN>-V<n>»)
⛔ (19-10, Leandro «sí» + «también») Además de la nota, en esa renovada: «DRIVE DE LEAN» = link de la carpeta MENTRALABS › H<NN> si está vacío (pasa sola a «Lean entregó») y «NOMBRE DE LA VERSIÓN (= el ad en Meta)» = el mismo «H<NN>-V<n>». Lo hace el COORDINADOR por Chrome (a un agente se le deniega el permiso); receta en IMPREVISTOS (19-10, «Notas de Lean»). Verificar recargando.

⛔⛔⛔ (20-10 21:25, Leandro, 6.ª vez) Todo video nombrado en el chat (pieza, versión, variante, completo, muestra; también en preguntas, avances y propuestas) va con su LINK azul a `../_PREVIEW/…` (`preview_con_sonido.py`); versión que aún no existe → link de la vigente que se cambia. Ya NO depende de la memoria: lo controla el hook Stop `.claude/hooks/links_videos.py` (bloquea la respuesta con renglones que nombran `adN vN`/`vN`/`.mp4`/`MUESTRA-`/`completo` sin `](…)`). (Leandro 20-10: «siempre que te refieras a un video, vas a hacerlo en azul(link) PARA QUE PUEDA ACCEDER. mil veces te dije lo mismo, revisa la raiz del problema»)

⛔⛔⛔ **NUNCA `git worktree remove --force` (ni `rm -rf`) sobre un worktree o sombra que tenga JUNCTIONS (24-10 19:35, REFORMAS chat 6: borró a través de los `mklink /J` el contenido REAL del vivo: MUSIC, SONIDOS, insert, MENTRALABS B-ROLL, modelos, .venv-voz, video-use).** En Windows el borrado recursivo ENTRA en el junction y vacía el destino. Antes de borrar una carpeta de prueba: listar sus reparse points (PowerShell `Get-ChildItem -Force -Attributes ReparsePoint -Recurse -Depth 2`), sacar CADA junction con `rmdir` (cmd) / `os.rmdir` (borra SÓLO el enlace) y recién después `git worktree remove` SIN `--force`. Si un archivo es irremplazable, que no viva sólo en un lugar al que apunta un junction de prueba. (COORDINADOR 24-10)

⛔ DRIVE = SÓLO LOS COMPLETOS (Leandro 01-11 22:2x): de una renovada FOUNDER (hook + cuerpo) se suben a Drive sólo los `<T>-adN-completo.mp4` (y su V2 si la hay, nombrada `-adN-V2-completo.mp4`); los hooks sueltos `<T>-adN.mp4` NO se suben. Nunca previews, MUESTRA-, _old ni intermedios. El brief del agente de Drive lo dice explícito. (Leandro 01-11: «al drive solo tenes que subir los completos»)

## Agente trabado → Opus 5.5 high (13-10)

(Leandro 13-10) EXCEPCIÓN a «agentes = Sonnet»: si un agente `editor` está con estragos (gate que no converge tras 2-3 vueltas, rojos que vuelven, pasos muy por encima de lo normal —~50 pasos / ~15 min por hook—, informe PARCIAL o se pierde), el coordinador lo releva con un agente nuevo `model: "opus"` (Opus 5.5) con esfuerzo high, con el brief + lo que ya hizo el anterior (su informe y el disco). El default sigue siendo Sonnet; Opus sólo para el relevo del trabado. (Leandro 13-10: «si el agente está con estragos, utiliza opus 5.5 high para el agente»)

⛔ **26-10 (Leandro, ESTRATEGIA chat 6): agentes de HERRAMIENTA = Opus 5.5 con `effort: "xhigh"`.** Todo agente `[TAREA: HERRAMIENTA · …]` que construye o arregla scripts, extensiones o apps del sistema se lanza con `model: "opus"` + `effort: "xhigh"`. La EDICIÓN de piezas (`editor`), las correcciones, PDF, análisis y transcripciones siguen en SONNET (regla del 04-10). Única vez en `effort: "max"`: la extensión Cola Flow v2 (26-10, «sólo esta»). Costo medido 26-10: arreglo de script en Sonnet 73 k · extensión v1 en Opus 351 k, contra ≈66 M de una tanda editada (H61). (Leandro 26-10: «el arreglo de scripts que sea con Opus 5.5 Xhigh → ¿permanente para herramientas (scripts y extensiones), edición sigue Sonnet? → «si»»)

⛔⛔ (28-10, Leandro, PERMANENTE) ANIMACIONES / VISUALES HECHOS CON CÓDIGO = agente OPUS 5.5 MAX (tool Agent con `subagent_type: "herramienta-max"` + `model: "opus"`; ⛔ NUNCA dentro de un Workflow: ahí el env `CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL=sonnet` pisa el `model: opus` del agente y corre en SONNET — medido 28-10; el Workflow le devuelve el visual al coordinador), NUNCA Sonnet («Sonnet es pésimo para ese laburo»). Entra: placas (onda, contador, mapa, gráficos), íconos animados/tachados (`iconos_tachados.py`), flechas, cards animadas, Remotion/HyperFrames, todo asset visual que se genera o re-renderiza con un script. El agente `editor` (Sonnet) sólo ARMA con `editar.py` el asset ya hecho (ruta + tiempos en su brief). Pedido: `[TAREA: HERRAMIENTA · <pieza> visual]`. Pisa el `xhigh` del 26-10 sólo para lo visual. (Leandro 28-10: «si vas a crear animaciones/visuales con código, hazlo con agentes opus 5.5 MAX, ya que sonnet es pésimo para ese laburo»)

⛔⛔ (28-10, COORDINADOR, noche H67) **NUNCA `SendMessage` a un agente que corre DENTRO de un Workflow.** El mensaje queda en cola «hasta su próxima ronda». Si el agente devuelve su resultado antes de leerlo, el mensaje lo REANUDA FUERA del workflow, y mientras tanto el workflow ya lanzó su reintento: DOS editores sobre la misma pieza. Pasó 2 veces el 28-10 (a955a 06:06-06:40 · a29f7 06:54-06:59, frenado con TaskStop). **3.ª vez, peor (a63b6 07:02-07:11): el agente SEGUÍA corriendo y aun así el SendMessage levantó una 2.ª copia con el MISMO id.** Las dos copias recibieron el mensaje y trabajaron en paralelo sobre la misma pieza, y una creyó que la otra era «otro proceso». Se vio por el transcript, que se bifurcó en dos ramas desde el mismo punto. Señal: si la respuesta de SendMessage dice «Resuming agent …», se creó una instancia NUEVA. Para guiar una pieza que corre en un workflow hay dos caminos:
- dejar la decisión en el DISCO, donde el reintento la lee (`_INFORME.json` · ficha · `_edicion.json`);
- frenar el workflow (TaskStop) y seguir con un Agent `editor` DIRECTO, que sí se reanuda con SendMessage sin riesgo.

Y para que un rojo que es del coordinador (visto, gate a arreglar) no dispare el editor automático de rojos, el editor devuelve «parcial» (no «rojo») y deja la lista exacta.

## Una renovada a la vez

(14-10, Leandro: «una renovada a la vez, recuerda siempre») Aunque Leandro pase DOS o más renovadas juntas (p. ej. H35 + H36), se edita UNA sola: se termina y entrega entera, y recién entonces se arranca la siguiente (en su propia sesión nueva, con su `_SIGUIENTE-SESION.md`). Nada de agentes de dos renovadas en paralelo ni una cola mezclada. La que espera queda anotada como «⏭ después» en la cola de la que se edita. Precedente que ya NO vale: H31+H32 editadas a la vez (13-10). (Leandro 14-10: «una renovada a la vez, recuerda siempre»)

**UNA tanda por sesión, con sus piezas en PARALELO; NON-STOP sólo para auditorías o la noche (Leandro 24-10 «rec aceptado», CHOQUES §24).** «Hacé todo a la vez» = las piezas de UNA tanda en paralelo (tope de editores), nunca dos tandas en la misma sesión: editar H60-R7 y H63 juntas mezcló sus consultas. (Leandro 24-10: «rec aceptado»)

**Sin excepción para PREPARAR (Leandro 28-10, 11:08: «deja de preparar y ve a editar» · «1-si» a borrar la excepción «preparar la siguiente en paralelo» que había aceptado esa misma mañana).** La siguiente renovada NO se prepara mientras se termina la actual. Arranca cuando se entrega la actual, con preparación CORTA (la propuesta y las decisiones van en la ficha, sin revisiones largas en fila) y va directo a editar.

**18-11 (Leandro «si a todo») lanzar EDICION/CORRECCION en sesión sucia (>60 k o con otra tanda/tema) → relevo automático a chat nuevo con la cola; si no, deny. candados.py** Por qué: en H77 el coordinador gastó 18,0 M eq contra 6,3 M de los editores, en UNA sesión larga mezclada con Flow, Cola Flow y XC, y sin `_SIGUIENTE-SESION.md`. Sucia = el contexto creció +60 k sobre el piso del 1.er paso (~70 k; tope 90 k) o ya se compactó (`control_contexto.actualizar`), o ≥ 3 pedidos/pasos sobre OTRA tanda o tema (Flow, Cola Flow, HERRAMIENTA, XC, FOUNDER…) sin nombrar la tanda que se lanza (`scripts/comun/tema_sesion.huella`, el mismo regex del costo). Relevo: `cola_actualizar.py <T> --crear` + pestaña nueva con la 1.ª línea de la cola precargada (`relevo_chat.abrir_pestana`; Leandro sólo da Enter) y el lanzamiento se rechaza. SendMessage a un editor vivo, subagentes y el 2.º editor de la misma tanda en sesión limpia pasan. La cola nace en `prellenar_edicion.py` (`asegurar_cola`). Test: `scripts/verificar/test_sesion_corta.py`. Apagar: SESION_CORTA_OFF=1. (Leandro 18-11: «si a todo»)

## Antes de responder sobre EDICIÓN (15-10)

⛔⛔⛔ SIEMPRE, ante CUALQUIER mensaje de Leandro sobre edición (subtítulos, textos, alturas, formatos, pip, b-roll, cortes, transiciones, sonido): ANTES de responder, proponer, preguntar o asentar → grep de las palabras clave en `reglas/<TAREA>.md` de la tabla del índice (+ `reglas/FOUNDER-GRABACION-REAL.md` si es FOUNDER) y en la memoria ⛔⛔. Lo que ya es regla se APLICA y se CITA (archivo + línea), no se pregunta ni se re-asienta; `asentar_regla.py` sólo para lo nuevo de verdad. Si no, el sistema se rompe: reglas duplicadas o contradictorias. Origen: H35 15-10 noche, se preguntó «¿A o B?» y se asentaron como nuevas la posición del sub por tipo de cuadro y el pip esquina «justo encima de la cabeza», que ya estaban en FOUNDER-GRABACION-REAL l.146/318. (Leandro 15-10: «siempre tienes que revisar las reglas duras cuando te hablo de cosas de edición. (...) así debe ser siempre, sino rompemos el sistema que venimos construyendo»)

## Choques entre información nueva y vigente → se aclaran SIEMPRE (16-10)

(16-10, Leandro) Toda información nueva (pedido, corrección, Loom, docx, bajada de Gonza) se cruza con lo vigente (reglas/, docx del cliente, `_DECISIONES.md`, indicaciones anteriores) ANTES de aplicarla o asentarla. Si choca o deja algo ambiguo, se le pregunta a Leandro en el momento: lista NUMERADA de choques, cada uno con «nuevo vs vigente» en una línea y la recomendación, para que conteste «1 sí, 2 no…». Lo que no choca se aplica; lo que choca queda en ❓ (cola y `_DECISIONES.md`) y NO se asienta como regla hasta la respuesta. También los choques VIEJOS que se descubran (dos reglas que se contradicen) se preguntan. Excepción: lo que una regla ya resuelve sin ambigüedad no se pregunta (no-preguntar-lo-que-una-regla-ya-resuelve). Origen: los errores, correcciones y rehacer vienen de choques sin aclarar. (Leandro 16-10: «importante que todo lo que haya fricción/choque en nueva información que te dé, y la que persiste actualmente es importante resolverla y aclararla SIEMPRE. debido a eso vienen los errores y tener que hacer correcciones o rehacer.»)

⛔⛔ (19-10, Leandro, H39 chat 12) TODA pregunta o decisión para Leandro (choques, «❓ Para Leandro» de la cola, estados) va así, numerada si son varias: (1) la PREGUNTA COMPLETA, que se entienda sola (pieza, opciones, qué pasa con cada una) + la recomendación; (2) POR QUÉ hay que decidirlo = el problema/fricción (qué regla choca, qué no está claro, qué se rompe sin decidir); (3) DEBAJO, el CONTEXTO en lenguaje fácil (qué se midió, dónde, qué se hizo) por si no la entiende. Nunca una pregunta de una línea suelta. (Leandro 19-10: «siempre me la vas a devolver con una/s pregunta/s completa suficiente (y el motivo… cuál es el problema/fricción) y debajo el contexto para entenderla».) (Leandro 19-10: «lo que te tenga que responder/decidir, siempre me la vas a devolver con una/s pregunta/s completa suficiente (y el motivo de tener que resolver/decidir, es decir, cual es el problema/fricción) y debajo el contexto para entenderla en caso de que no la entienda.»)

⛔⛔⛔ (20-10, Leandro, «siempre pero siempre») Cada vez que Leandro pide hacer algo de una manera o cambiar cómo se hace algo, la respuesta EMPIEZA diciendo directamente con qué FRICCIONA (regla, proceso, script, decisión anterior, otra tanda en curso) y le hace una pregunta bien armada cuyo objetivo es que él resuelva ESA fricción (formato de preguntas: pregunta completa + recomendación + el problema + contexto). Si no fricciona con nada, se dice «no choca con nada» en una línea y se sigue. (Leandro 20-10: «siempre pero siempre que te digo que hagas algo de una manera o cambies esta forma de hacer las cosas, dime directamente con lo que fricciona y me preguntes bien con objetivo de que te responda la fricción a resolver»)

⛔⛔ (20-10, Leandro) Lo que se puede decidir MECÁNICAMENTE no se le pregunta a Leandro video por video: cada caso que hoy «frena y pregunta» tiene una CADENA ordenada de soluciones automáticas y sólo se frena (y se le avisa) si fallan TODAS; en el informe de la pieza se anota qué eslabón se usó. Las cadenas se le muestran escritas UNA vez para aprobar. Matiza la decisión del 20-10 «sin lugar arriba ni abajo de la cabeza → frenar»: ahora frenar es el último eslabón. Cadenas propuestas (pendientes de su aprobación, programadas en PLAYGROUND `_pg/oneshot/CADENAS.md`): contraste del sub → lado que se lee (≥ 4,5:1) → sombra/caja estándar más fuerte → frenar · cartel vs sub → zona libre ≥ 10 px → otro lado → frenar · sin lugar junto a la cabeza → lado con más lugar sin pisar cabeza/cuello → frenar · b-roll > 2,2 s → partir en punto/minipausa → recortar en el valle → el único de 2,6 s del video → frenar. (Leandro 20-10: «no quiero tener que decir que se hace en cada video cuando podría decidirse mecánicamente. por ejemplo ya te dije lo de que hacer en cada espacio por ese mismo motivo. → elige: cadena automática, frenar al final») (22-10) no hay más PLAYGROUND: lo acordado va directo al vigente; cada cambio en una rama de git + respaldo en GitHub

**Pregunta sin respuesta en 5 DÍAS → rige su recomendación (Leandro 24-10 «si, en 5 dias», CHOQUES §19).** Toda pregunta a Leandro lleva su recomendación y su FECHA. Si a los 5 días no contestó, se aplica la recomendación y se anota «decidida por plazo (dd-mm)» donde vive la pregunta. EXCEPTO las que cambian cómo se edita o chocan con una regla vigente: ésas esperan SIEMPRE su respuesta (este §). La edad de cada pregunta la muestra el tablero (CHOQUES §23). (Leandro 24-10: «si, en 5 dias»)

## Nombre de una renovada = H<NN> (16-10)

Las renovadas se NOMBRAN por su H<NN> (el número que trae la carpeta/zip de Gonza): chat, colas, PDFs, carpetas y archivos. `Downloads/H29/`, `guiones/H29/` (guión `mentra-h29-<dia>-N.md`, `_bloques-h29.json`), `analisis/_pdf-h29-produccion.json`, `analisis/_img-h29/`, `MENTRA-H29-PRODUCCION.pdf|.md`, `costo_renovacion.py H29`, `qa_reno.py guiones/H29/`, finales `FINAL CLAUDE/H29-adN.mp4`, Drive MENTRALABS › H29. Las tandas VIEJAS (R<NN>, `R75-H19`, `R74-H16`) NO se renombran y siguen siendo la base de costos y cruces. UN solo resolvedor: `scripts/comun/tanda_nombre.py` (`canon`, `dl_dir`, `guiones_dir`, `prefijo`, `nombre_en_texto`); acepta H29, R76 (alias R76 = H29, R77 = H30), R75 (→ Downloads/R75-H19) y FOUNDER-H35 (→ Downloads/FOUNDER/). Un script nuevo que necesite la carpeta de una tanda LO IMPORTA, no arma `Downloads/<T>` a mano. FOUNDER sigue `FOUNDER-H<NN>`. (Leandro 16-10: «prefiero que empieces a nombrar las renovadas como H* (va a venir en el nombre de su carpeta) · también carpetas y archivos»)

(16-10, Leandro) Al NOMBRAR una renovada va su TIPO al lado: «H29 REF» (réplica fiel) · «H30 REHOOK» · «H39 FOUNDER - FIN DE AÑO» · «H40 FOUNDER - TAPA VS BAJA» (FOUNDER + el ángulo del docx). Vale en el chat, colas, informes y PDFs. `Downloads/PRODUCCIÓN/` va por CARPETA de renovada con ese nombre (`PRODUCCIÓN/H29 REF/`, las viejas `R74-H16/`, `R75-H19/`) y adentro todo lo suyo: zip del Drive, PDF + `.md`, Omni, respaldos `_backup/`/`_old/`. La copia que vale de un doc corregido es la de SU carpeta. CARPETAS DE TRABAJO (Leandro 16-10, eligió la opción con guiones): el tipo va con GUIONES, sin espacios y en ASCII — `Downloads/H29-REF`, `Downloads/H30-REHOOK`, `guiones/H29-REF`, `FOUNDER/FOUNDER-H39-FIN-DE-ANIO(-CRUDOS)`, `FOUNDER/FOUNDER-H40-TAPA-VS-BAJA(-CRUDOS)`, `guiones/FOUNDER-H39-FIN-DE-ANIO`… («ANIO», no «AÑO»: Python acá escribe en cp1252 y la Ñ rompe las rutas que lee ffmpeg). El buscador (`tanda_nombre.dl_dir`, `^<nombre>(-|$)`) las encuentra por el nombre corto (`H29`, `FOUNDER-H39`). Renombrar SÓLO con `scripts/sistema/renombrar_tanda.py` (reescribe las rutas de adentro) y la batería de controles antes/después. Una tanda nueva nace con el tipo en la carpeta. (Leandro 16-10: «al nombrar una renovada al lado pongas el tipo de renovada, por ejemplo: «H29 REF» «H30 REHOOK» «H39 FOUNDER - FIN DE AÑO» «H40 FOUNDER - TAPA VS BAJA» · ordená la carpeta Producción por carpetas de cada renovada (R* o H*) y dentro metés los archivos correspondientes de cada uno»)

(16-10, COORDINADOR, tras el renombre con tipo) Todos los scripts que reciben una tanda (~60, migrados el 16-10 con copia en `_backup-motor/2026-10-16-nombres-con-tipo/`) llegan a la carpeta con el nombre CORTO (`H29`, `FOUNDER-H39`), el COMPLETO (`H29-REF`, `FOUNDER-H39-FIN-DE-ANIO`) o uno viejo (`R75`, `FOUNDER-H35`): `tanda_nombre.dl_o(x, estricto)`; en estricto, si no la encuentra corta con error (nunca crea una carpeta con el nombre corto ni da verde). Script NUEVO que recibe una tanda → `tanda_nombre.dl_o(x, True)`, nunca `DL / <nombre>`. Finales: `FOUNDER-H39-FIN-DE-ANIO-ad1.mp4`, `H29-REF-ad1.mp4`. (COORDINADOR 16-10)

⛔⛔ (21-10, Leandro) CARPETA DE DRIVE DE UNA RENOVADA SIN SU NÚMERO → SE CORRIGE SÍ O SÍ, antes de bajar, editar o entregar. El número lo da la tarjeta del artifact REAL que la enlaza («CARPETA» → «ABRIR»; campo `codigo` = H<NN>). Si el nombre de la carpeta no empieza con ese «H<NN>», se renombra a «H<NN> <nombre que tenía>»: conector Drive `update_file` con el ID exacto (sale de `tabs_context_mcp` al abrir «ABRIR»; `get_file_metadata` da `readOnly:false` = se puede) o, si falla, Chrome con `/u/0/`. Verificar con `get_file_metadata` que el título quedó. Si la carpeta trae OTRO número que la tarjeta (dos tarjetas a la misma carpeta, o «H59» enlazada desde H54), NO se edita ni se entrega: se frena y se le pregunta a Leandro. Causa (21-10): la carpeta «H59 Renovada 3» era la de H54 → se entregó en H54 y H59 cruzado. (Leandro 21-10: «subiste todo mal, la re cagaste. entregaste en h54 y h59; en tu defensa estaban mal rotulados los drives con el numero de renovada. ahora sí ya lo corregí. cuando veas un drive sin numero de renovada, lo corriges SI O SI.»)

⛔ (06-11, Leandro) Tanda NUEVA que no trae un H de Gonza (p. ej. las réplicas de «Videos de Lean» del artifact) → IGUAL va con H: el próximo H libre después del último usado, nunca seguir la numeración R de las tandas viejas. 06-11: las 26 réplicas de Lean = H70 (P01·P03·S01·S03·S05·S07·S09) · H71 (S11-S23 impares) · H72 (PR01-PR13 impares) · H73 (O01-O09 impares); se habían abierto como R78-R81 y se renombraron (guiones/, Downloads/<T>-LEAN, briefs) con alias R78→H70 … R81→H73 en `tanda_nombre.py`. (Leandro 06-11: «continua titulandolos con H, no R») (Leandro 06-11: «continua titulandolos con H, no R»)

## Nombre de cada chat (18-10)

(18-10, Leandro) Cada chat se NOMBRA por su renovada + número de chat de esa renovada: «<H> · chat <N>» (p. ej. «H40 · chat 4», «H39 · chat 2»). Motivo: a veces hay que abrir otro chat aparte que lea el checkpoint o la cola, y hay que saber cuál es cuál. Cómo: el contador vive en la cola de la tanda (`_SIGUIENTE-SESION.md`, línea «Chats:» con número · fecha · qué hizo); al ARRANCAR un chat de una tanda, el modelo lo anota en «Chats:» y deja escrito el siguiente con la frase EXACTA «el próximo es «<H> · chat <N+1>»». ⛔ (19-10, Leandro: «no quiero tener que poner /rename ni nada») El chat se NOMBRA SOLO: el hook `.claude/hooks/nombre_chat.py` (UserPromptSubmit) lee esa frase de la cola que nombra el prompt y devuelve `sessionTitle` (= /rename). NUNCA se le pide `/rename` a Leandro; si la frase falta en la cola, el chat queda sin nombre → escribirla siempre. El checkpoint (`_CHECKPOINT-AUTO-*.md`) y todo mensaje a otra sesión llevan ese nombre arriba. Un chat sin tanda (sistema, playground) = «SISTEMA · <tema>». (Leandro 18-10: «los chats nombralos por renovada y número de chat editando de esa renovada. esto porque hay veces que debemos abrir otro chat aparte y que lea el doc checkpoint o siguiente sesión») (22-10) no hay más PLAYGROUND: lo acordado va directo al vigente; cada cambio en una rama de git + respaldo en GitHub

## Recursos nombrados = LINK a su muestra (19-10)

⛔⛔ (19-10, Leandro) Cada vez que se le NOMBRA un recurso a Leandro (subtítulo LIMÓN/MANDARINA/KBOLD…, cartel NEGRA/AMARILLA…, destacado, placa, insert, transición, zoom, sonido; nombres de `Downloads/RECURSOS-EDICION.md`) va como LINK celeste clickeable a su MUESTRA en `Downloads/MUESTRAS-RECURSOS/` (`[LIMÓN](../MUESTRAS-RECURSOS/MUESTRA-LIMON.mp4)`, ruta relativa al workspace; .mp4 → `preview_con_sonido.py`). Si el recurso NO tiene muestra, se RENDERIZA antes de nombrarlo (sobre material de la tanda) y se guarda ahí con nombre fijo `MUESTRA-<NOMBRE>.mp4`, para que quede para la próxima. Nunca una tabla de recursos sin links: «a ojo no me acuerdo». (Leandro 19-10: «SIEMPRE QUE NOMBRES UN RECURSO, PONLO EN CELESTE(LINK) PARA PODER VERLO. a ojo no me acuerdo») (Leandro 19-10: «SIEMPRE QUE NOMBRES UN RECURSO, PONLO EN CELESTE(LINK) PARA PODER VERLO. a ojo no me acuerdo»)

⛔⛔ (23-10, Leandro: «este debe finalizar cuando termina de hablar, no a mitad.») Toda MUESTRA (referencia y nuestro) termina cuando el que habla TERMINA LA FRASE (punto, coma o pausa ≥ 0,25 s), en el silencio real; nunca a mitad de palabra ni de frase. La referencia la ajusta sola `analisis/refs-edicion-2026-10-23/_scripts/muestra_par.py` (`fin_de_frase`: palabras de Whisper + mínimo de energía, porque Whisper marca 0,1-0,27 s tarde). Lo NUESTRO se renderiza con la duración hasta el silencio del fin de la frase del material; si `muestra_par` avisa «⚠⚠ NUESTRO termina con VOZ», la muestra NO se pasa a Leandro hasta re-renderizarla. Caso: DETRAS cortaba la ref en «silue-» (t1 12,83, «silueta.» termina 13,0); 12 de 19 muestras propias cortaban con voz. (Leandro 23-10: «MUESTRA-DETRAS.mp4 este debe finalizar cuando termina de hablar, no a mitad.»)

⛔⛔ (23-10, Leandro: «ese freeze al final jamás debe ir.») Ninguna MUESTRA ni réplica lleva un cuadro CONGELADO (freeze) al final, ni adentro de `nuestro.mp4` (STICKER tenía una «cola congelada de 0,45 s» para que la pastilla viviera entera) ni en el armado lado a lado (`muestra_par.py` rellenaba el lado corto con `tpad clone`). Si un elemento no alcanza a vivir dentro del material real, se acorta su vida o se usa más material real; nunca se estira con el último cuadro. `muestra_par.py` (23-10): 1.ª pasada dura la ref, 2.ª lo nuestro, y el lado más corto funde a negro, jamás congela. Misma regla que en edición: «el final del take es un corte, no un congelado» (EDICION-CORTES-Y-MOTOR). (Leandro 23-10: «MUESTRA-STICKER-MARCA. … ese freeze al final jamás debe ir.»)

⛔⛔ (02-11, Leandro, PERMANENTE, todas las tareas) Toda PROPUESTA que cambia cómo SE VE un video (paleta, tipografía, efecto, layout, cartel, sub, transición, recurso nuevo, regla visual nueva, incluso una idea sacada de una guía externa) va CON SU MUESTRA en el mismo mensaje en que se propone: IMAGEN (tira de cuadros o lámina comparativa sobre un cuadro REAL de una pieza) si alcanza, VIDEO con sonido (`preview_con_sonido.py`) si lo que cambia es movimiento o tiempo. Nunca una tabla o descripción sola. Si la muestra todavía no está, se dice «muestra en camino» y la propuesta no se da por presentada hasta que llega (en `Downloads/` con prefijo `MUESTRA-`, link clickeable). Amplía la regla 19-10 (recursos nombrados → link a su muestra) de los recursos existentes a TODA propuesta visual. Caso: banco de paletas propuesto en una tabla de texto (02-11). (Leandro 02-11: «todo lo que sean propuestas que impactan visualmente en un video ME DEBES DAR MUESTRA. imagen o video si es necesario»)

## Gemini: tope de espera 1:30 → Gemma (19-10)

⛔⛔ (19-10, Leandro — le pone TIEMPO a «Gemini colgado → Gemma» del 12-10) Tiempo estándar de Gemini en `leer_frames.py` (su docstring, medido 24-09): Flash ~8 s por cuadro, hasta ~45 s con cola; Gemma ~30 s. TOPE: si una llamada a Gemini no contestó en **90 s** (1:30), se corta (`timeout 90 python scripts/verificar/leer_frames.py …` o `TaskStop`) y se repite con GEMMA (`--modelo gemma-4-26b-a4b-it`) — no se reintenta Gemini ni se espera más. Lo que Gemma no pueda resolver lo mira Claude (regla de frames). Lotes chicos (≤ 8 cuadros por llamada) para que 90 s alcancen. Origen: muestras de subtítulo H50/H53, 10 cuadros con Gemini colgado 10 min sin una línea. (Leandro 19-10: «no puedes estar tanto tiempo colgado flaco… si se pasa de 1:30 cambias a Claude» → corrigió enseguida: «perdon, cambias a Gemma») (Leandro 19-10: «no puedes estar tanto tiempo colgado flaco. revisa cual es el estandar de tiempo de respuesta de gemini, y simplemente si se pasa de 1:30 cambias a Claude»)

## Al cerrar una renovada: ¿PERMANENTE o sólo esta tanda? (20-10)

⛔⛔ (20-10, Leandro) Al final de CADA renovada, antes de darla por cerrada, se le pregunta a Leandro, en una lista numerada con una línea por ítem, qué órdenes, cosas y recursos usados en esa tanda son PERMANENTES y cuáles fueron sólo para esa (o esas) tanda(s). Fuentes: `scripts/estado/consultas_tanda.py <T>` (sus pedidos), las reglas asentadas con fecha de la tanda (`reglas_recientes.md`) y los recursos nuevos. Lo permanente queda en reglas/; lo de tanda se marca «(sólo H<NN>)» en su regla o se archiva. Sin esa respuesta la tanda NO se cierra. (Leandro 20-10: «al final de cada renovada si o si debo responderte que ordenes/cosas/recursos se utilizan permanentemente o eran solo para esa/esas tanda/s»)

## Percepción del tiempo: el RELOJ del dispositivo, siempre (20-10)

⛔⛔⛔ (20-10, Leandro, «antes que nada… muy arraigado») Cada vez que se habla de tiempo (hora, cuánto tardó, cuánto falta, «hace un rato», plazos, días), ANTES se lee el reloj del dispositivo con `date '+%F %T'` (fecha, hora, minutos y segundos); nunca se estima de memoria. Y se nota cuando un proceso tarda MÁS de lo que debería contra su duración habitual en condiciones parecidas (largo del video, caché, GPU compartida, otro proceso pesado): sin controles constantes, que ralentizan; se mira al terminar o al consultar. Los tiempos de referencia se auditan y se actualizan cuando cambia el código o las condiciones. Registro automático por paso con base adaptativa + hook con la hora en cada mensaje = PLAYGROUND (plan 20-10 § 3). (Leandro 20-10: «cada vez que se necesite percepción de tiempo, verifiques el tiempo en relación a fecha, hora, minutos y segundos del dispositivo; también que se tenga percepción cuando un proceso tarda más de lo que debería. no sirven controles constantes porque ralentizan todo el resto») (22-10) no hay más PLAYGROUND: lo acordado va directo al vigente; cada cambio en una rama de git + respaldo en GitHub

## Aviso sonoro al terminar (20-10)

(20-10, Leandro) Cada video que queda LISTO (hook, cuerpo o completo) suena en la PC: tres notas que suben (`scripts/comun/avisar_listo.py`, sin ventana). Lo hacen solos `scripts/entregar.py` (toda pieza entregada) y `scripts/componer/hook_mas_cuerpo.py` (completo); por eso toda entrega pasa por `entregar.py`. `AVISO_SONIDO=0` lo apaga (pruebas, PLAYGROUND). Copia previa `_backup-motor/2026-10-20-sonido-al-entregar/`. (Leandro 20-10: «haz un sonido en el dispositivo siempre que termines de editar un hook, cuerpo o completo. así me entero») (22-10) no hay más PLAYGROUND: lo acordado va directo al vigente; cada cambio en una rama de git + respaldo en GitHub

## Tiempos de cada proceso (registro automático)

20-10 Leandro: los tiempos de CADA PROCESO se registran SÍ O SÍ, sin depender de nadie. (1) Recordatorio automático `.claude/hooks/registro_tiempos.py` (PreToolUse/PostToolUse Bash|PowerShell + SubagentStop) → `analisis/_tiempos/procesos.jsonl`: cada comando del coordinador y de los agentes (tanda, pieza, proceso, seg) y cada agente entero con su [TAREA]. (2) `editar.py` → `<tanda>/_logs/_tiempos_pasos.jsonl`: cada paso interno (build, subs, cartel, fx, cierre…). Informe: `python scripts/estado/tiempos_procesos.py <T> --md` (→ `<tanda>/_TIEMPOS-PROCESOS.md`); se corre al entregar la ÚLTIMA pieza junto a `costo_edicion_tanda.py --cerrar` y se le pasa a Leandro. Para que la pieza se atribuya bien, el comando o el [TAREA: …] del agente nombra la tanda y la pieza (ya es protocolo). Tandas anteriores (H59/H60): `--transcripts <AAAA-MM-DD>`. `tiempos_founder.py --marca` queda sólo para pasos MANUALES (esperas de Leandro). (Leandro 20-10: «necesito SI O SI, se registren los tiempos de CADA PROCESO en la proxima renovada»)

⛔ 27-10 (Leandro, ESTRATEGIA chat 10, tras un «c6 llevó 3 h 12 min»): «si vas a contabilizar el tiempo hazlo bien. no desde el primer request hasta el ultimo. sino lo que tarda cada proceso». Todo «cuánto tardó» que se le dice a Leandro = lo que tardó CADA PROCESO (y su suma), nunca el reloj de punta a punta. Aparte van las esperas de LEANDRO (elegir, contestar, estar fuera) y lo que sobra del reloj (límite, pausas, quieto, la máquina ocupada en otras tareas, p. ej. agentes mejorando el sistema). El reloj de punta a punta, si se da, va como «sólo referencia». Generación en Flow: `python scripts/estado/tiempos_flow.py [--items] [--json]` (horas por ítem que anota la extensión: preparar imagen · generar imagen (Flow) · elegir (Leandro) · preparar video · generar video (Flow) · bajar → máquina sin superponer · esperando a Leandro · límite/pausas/quieto). Edición: `tiempos_procesos.py` (arriba). AJUSTA «al cerrar, cuánto tardó»: lo hecho en el hilo principal tampoco se da como inicio→entrega, se da por proceso. (Leandro 27-10: «si vas a contabilizar el tiempo hazlo bien. no desde el primer request hasta el ultimo. sino lo que tarda cada proceso, porque yo entre medio estuve mucho tiempo sin hablar con vos + se está ejecutando cosas en la computadora en favor de mejorar el sistema.»)

## Agentes

(PISADO 31-10 → máximo 2, ver abajo) (21-10 noche, Leandro — PISA el «≤4 a la vez» del 11-10) MÁXIMO 3 agentes `editor` a la vez, siempre (la máquina anda lenta con 4). Si hay 4 corriendo, no se lanza otro hasta que queden ≤2. Sigue el «3 si hay MatAnyone/rembg/Whisper» como tope (ahora es el tope general) y el commit de RAM < 85 %. (Leandro 21-10: «SOLO 3 AGENTES A LA VEZ PORQUE ANDA LENTA LA MAQUINA») (Leandro 21-10: «SOLO 3 AGENTES A LA VEZ PORQUE ANDA LENTA LA MAQUINA»)

⛔ (24-10, Leandro) Un `editor` NO edita `.py` EXISTENTES de gates, cierre ni motor (el hook, en otra fase, bloquea sólo eso). Herramientas NUEVAS en `scripts/<área>/` (fila en TOOLING.md) y texto en `_RECETAS`/`TOOLING`/`IMPREVISTOS` siguen permitidos. Si hace falta cambiar un gate: asienta el IMPREVISTO y lo pide en `pide_cambio_de_sistema`; lo hace un agente HERRAMIENTA, salvo que el brief diga `PERMISO-SCRIPT: <archivo>`. Quién tocó qué = AVISO (rojo NO declarable sólo si Leandro lo dice). (Leandro 24-10: «§28: el hook bloquea sólo EDITAR .py existentes de gates, cierre y motor. Las herramientas nuevas siguen permitidas, el cambio de gate se pide por pide_cambio_de_sistema y la autoría queda como AVISO.»)

**NON-STOP = gasto controlado (Leandro 28-10, tras la noche H67/H68 = 30 % del plan semanal; `analisis/_costos/AUDITORIA-TOKENS-NOCHE-H67-H68-2810.md`).** (1) **Ultracode NUNCA en NON-STOP**: si está prendido, no se usan workflows con revisores, refutadores ni críticos (35 agentes = 29 M esa noche, y no frenaron el error de la sombra). (2) **Opus de código (HERRAMIENTA) en NON-STOP sólo si frena una entrega**; los arreglos de controles, contadores o herramientas que no frenan nada esperan a una sesión con Leandro (esa noche: 12,7 M). Los visuales con código siguen en Opus MAX, en UNA pasada. (3) **Mientras corre un NON-STOP, ninguna otra sesión lanza agentes** (Leandro: «fundamental»; la sesión de Cola Flow en paralelo fue 1/3 del gasto de la noche). Los cortes de contexto NO se bajan: ⛔ 24-11 Leandro «Límite de contexto siempre: 350000, no menos» → aviso 330 k · corte 350 k (pisa 200/250 k). (Leandro 28-10: «ultracode NUNCA EN NON-STOP. · 4- si. · 7- exacto, esto es fundamental.»)

⛔⛔ (31-10, Leandro — PISA el «máximo 3» del 21-10 noche y 24-10) MÁXIMO 2 agentes `editor` (2 piezas editándose) a la vez, siempre. Si hay 2 corriendo, el 3.º espera a que termine uno. Sigue el commit de RAM < 90 % antes de lanzar otro (10-11, Leandro: era 85) — se mide con `python scripts/comun/ram_commit.py` (12-11; rc 1 = esperar; tope único en `scripts/comun/decisiones/ram_commit.json`). Medido con `scripts/analisis/concurrencia_piezas.py` (31-10, toda la historia desde 27-10): 2 a la vez = 5,73 piezas/h vs 3 a la vez = 5,41 (empate) con la MITAD de cuelgues (1,96/h vs 3,97/h) y RAM ≥ 85 % el 57 % del tiempo vs 76 %. Casi todos los «cuelgues» = el cierre esperando RAM (≤ 300 s por control, en serie). Se re-mide cuando se arregle esa espera (una vez por pieza): si 3 rinde más, se propone volver a 3. La vara de tiempo del 28-10 («hook ≈ 25 min, 3 a la vez») se compara igual, con 2. (Leandro 31-10: «(1) SÍ tope 2 piezas a la vez (31-10 18:50, sobre la medición de concurrencia_piezas.py)»)

⛔⛔ (18-11, Leandro aceptó los arreglos 1·4·5 de `analisis/_costos/DIAGNOSTICO-SUBA-COSTO-EDICION-1811.md`: H77 editar = 43,4 M eq contra 11-18 M; el coordinador hizo 1330 pasos = 2/3 del costo y el 24 % eran despertares) **COORDINADOR SIN MANOS.** (1) En la sesión que lanzó un `[TAREA: EDICION|CORRECCION]` (o un `editor`), el hook `control_contexto.py` (PreToolUse `Bash|PowerShell`, en los DOS settings) NIEGA `editar.py`/build/render, ffmpeg/ffprobe sobre material de la tanda, `python -c` sobre json/log de una pieza y `cat`/`tail` de sus logs. Eso lo hace el `editor` (brief o SendMessage). El coordinador lee `estado_reno.py`, `pieza_info.py` y `edit/_ROJO.md`, y la copia para el celular sale de `entregar.py <T> adN cel`. Subagentes y sesiones sin edición (/analizar-anuncio, Flow, Cola Flow, HERRAMIENTA) quedan libres. Emergencia: `SIN_MANOS_OFF=1` en el entorno de Claude Code. (2) **UNA espera por agente:** con RAM ≥ 90 % → `python -P scripts/comun/ram_commit.py --esperar 600` en primer plano; nunca bucles ni sleep en 2.º plano que despierten al coordinador. (3) **Vara de una tanda barata: coordinador ≤ 270 pasos y ≤ 9 agentes para 6 piezas.** El medidor avisa en vivo a > 300 pasos o > 1,5 agentes EDICION/CORRECCION por pieza, y `costo_edicion_tanda.py` lo informa al cerrar con las pasadas separadas (V1 / V2 / V3). Recetas: `scripts/_RECETAS.md` § CONTROL DE GASTO.

## Sistema con que se trabaja: avisarlo SIEMPRE (22-10)

⛔⛔ (22-10, Leandro) Antes de EMPEZAR a editar o de hacer CUALQUIER acción sobre una renovada (lanzar un editor, armar ficha o plan, corregir, re-renderizar, entregar), el primer renglón a Leandro dice con qué sistema: «Sistema: VIGENTE» o «Sistema: PLAYGROUND». Tanda real = VIGENTE; pruebas/mejoras = PLAYGROUND. Si cambia a mitad de camino, se vuelve a avisar. La filosofía de edición de renovadas (recetas por video, plan de edición, lo dictado varía / lo no dictado va estándar) quedó estandarizada en `reglas/FILOSOFIA-EDICION-RENOVADAS.md`, que se abre al empezar cada renovada. (Leandro 22-10: «SIEMPRE QUE ESTÉS POR EMPEZAR A EDITAR/HACER ACCIONES EN UNA RENOVADA ADVIERTEME CON QUE SISTEMA VAS A HACERLO(PLAYGROUND O VIGENTE). también estandariza la filosofía que te di para editar las renovadas que empezaste el 20/10/2026 a la tarde.») (22-10) no hay más PLAYGROUND: lo acordado va directo al vigente; cada cambio en una rama de git + respaldo en GitHub

## Rojos: muestra a Leandro (26-10)

- **Todo ROJO de un gate → MUESTRA a Leandro APENAS aparece** (Leandro 26-10, H49: «siempre que veas rojos mandame muestra»), antes de que un editor gaste más vueltas de render (H49 midió 8-11 vueltas por pieza, varias por rojos que él acepta). El coordinador la arma con ffmpeg (no la mira: la mira Leandro).
  - Visual (bordes_broll, cuadro_intruso, cartel_lado_aire, capa_vs_persona…): tira de 3-7 cuadros alrededor del cuadro marcado, con «cuadro N · t s» encima (drawtext ANTES de select, si no numera desde 0) → `Downloads/MUESTRA-<T>-<p>-<gate>.png` + qué mirar en 1 línea.
  - No visual (música, subs_vs_guion, coherencia, frase cortada): clip corto con sonido (`preview_con_sonido.py` → `_PREVIEW/`) + 1 línea «debería X / es Y».
- **Gate NO declarable + OK de Leandro sobre la muestra = se entrega** (pisa «rojo = no se entrega, ninguna línea aceptado vale» SÓLO en este caso): `edit/rojos_entrega.json` {gate: {"lineas": [líneas «!!» exactas], "nota": "Leandro DD-MM vio MUESTRA-… y lo aceptó"}}. Vale por pieza y por cuadro (±1); si otro render mueve el rojo, vuelve a frenar y va otra muestra. Sin su OK, sigue sin entregarse. El coordinador NO acepta solo un no declarable.
- **«Leandro no verifica nada a mano» (03-10) sigue para lo VERDE**: sólo le llegan los rojos.
- Pendiente motor: `cierre_pieza.py` hoy usa `rojos_entrega.json` sólo en las ETAPAS; falta que el CIERRE acepte un NO declarable si está ahí con nota de Leandro. (Leandro 26-10: «no pasa nada, dejalos así. siempre que veas rojos mandame muestra. ingresalo en el sistema para que lo tengas bien presente»)

**Arreglar un rojo SIN preguntar = SÓLO con NON-STOP (Leandro 28-10, «reco aceptada» a la pregunta 1 del informe de la mañana).** Cuando Leandro dice NON-STOP (p. ej. se va a dormir con la tanda corriendo), el coordinador arregla los rojos solo: editor 1 intento + 1 arreglo → si sigue, Agent Opus de causa raíz → si no hay arreglo, se entrega con su MUESTRA + `rojos_entrega.json` + fila en `Downloads/ERRORES-EDICION.md`, y se le cuenta al volver. Sin NON-STOP vale lo de arriba: rojo → MUESTRA apenas aparece y un no declarable espera su OK. (Leandro 28-10: «2- reco aceptada.»)

(28-10, Leandro: «demasiadas aprobaciones, me preguntás cosas muy pelotudas») Un rojo con OK de Leandro que tras otro render CAMBIA DE TIEMPO o de luma (o suma cuadros) pero con la MISMA CAUSA ya vista en su MUESTRA (p. ej. la misma animación del taco) NO se le vuelve a preguntar: el coordinador suma las líneas nuevas a `rojos_entrega.json` con nota «misma causa que la MUESTRA del DD-MM» y sigue. Se vuelve a frenar SÓLO si la causa es OTRA. Regla general: no preguntar lo ya aprobado ni lo que una regla resuelve; decidir y contar en 1 línea. (Leandro 28-10: «demasiadas aprobaciones loco, pará · me preguntas cosas muy pelotudas»)

⛔⛔ (10-11 ~21:25, Leandro, PISA 26-10 y 28-10 en lo que es edición) ROJO o DUDA DE EDICIÓN → NO SE LE PREGUNTA MÁS: decide el coordinador. La MUESTRA se sigue armando igual (tira `Downloads/MUESTRA-<T>-<p>-<gate>.png` o clip `_PREVIEW/`), pero ya no se espera su OK: (1) el coordinador mira SÓLO esos cuadros (o pide `leer_frames.py`); (2) si es arreglable sin rehacer la pieza, se arregla (editor 1 intento + 1 arreglo, como NON-STOP 28-10); (3) si no, o si el defecto es aceptable a la vista, se acepta: `edit/rojos_entrega.json` {gate: {"lineas": [líneas «!!» exactas], "nota": "criterio Claude 10-11 (Leandro: no preguntar más) · MUESTRA-…"}} (para los declarables, `_cierre_<gate>` en `_edicion.json`) y se entrega; (4) en el reporte va UNA línea por rojo aceptado con el link a su MUESTRA, sin pregunta. Sigue valiendo: nada de entregar algo roto que se ve feo (coherencia, frase cortada, cara tapada) — eso se arregla, no se acepta. NO cambia: actividad inusual de Flow, borrar, choques de info nueva con lo vigente, compras/envíos. (Leandro 10-11: «todo lo que es materia de muestras, que vos tenías dudas de edición, fueron excelentes. así que no me preguntas más.») (Leandro 10-11: «todo lo que es materia de muestras, que vos tenías dudas de edición, fueron excelentes. así que no me preguntas más.»)

## Orden dentro de una renovada: lo largo primero, hooks en paralelo con el cuerpo (28-10)

(28-10, Leandro: «tardaste 6horas para h68?») Medido con `tiempos_founder.py` + el `duration_ms` de cada agente (corregido 28-10 ≈ 11:00: la 1.ª versión decía «correcciones largadas 09:46, ≈ 1 h 25 perdida»; era falso, no hubo una espera vacía). Lo que pasó: (a) la preparación de H68 arrancó 04:35 EN PARALELO con H67, dentro de un Workflow, y se frenó 06:04 porque ahí los agentes «Opus» corren en SONNET (medido); la revisión creativa con Agent Opus directo que la reemplazó tardó 2 h 25 (06:06-08:31); (b) después corrieron EN FILA, frenando a los 6 hooks, una revisión adversarial del plan (08:40-09:07, 5 errores reales) y la aplicación de sus correcciones a las 7 fichas (09:18-10:09, 51 min para cambiar texto), con ≈ 26 min de huecos entre pasos → los hooks arrancaron 10:15, 1 h 44 después de la revisión creativa (error de ORDEN del COORDINADOR); (c) el cuerpo esperó 6 visuales nuevos con código (Opus: 1 h 45 + 45 min). Orden desde ahora: (1) los VISUALES CON CÓDIGO que pide el plan se encargan PRIMERO, apenas se cierra el plan y antes de editar, porque son lo más largo, y siempre con Agent directo (dentro de un Workflow salen en Sonnet); (2) el control del plan contra las reglas duras va DENTRO de la revisión creativa (el mismo agente lo pasa antes de devolver) o en paralelo con el b-roll, nunca como paso aparte que frena a los hooks; sus correcciones a las fichas se aplican en la MISMA vuelta en que vuelve (coordinador o un solo agente, no una cadena aparte); (3) los HOOKS arrancan apenas su ficha y su b-roll están listos, EN PARALELO con el cuerpo y dentro del tope de editores. Sólo los COMPLETOS esperan al cuerpo, y un hook que necesita un visual que todavía no existe va último; (4) el paso siguiente se lanza en el MISMO turno en que vuelve el anterior. Al cerrar, reportar el tiempo POR PROCESO. (Leandro (queja por el tiempo de H68) + COORDINADOR (causa medida) 28-10: «tardaste 6horas para h68?»)

**Vara de TIEMPO (Leandro 28-10).** Hook ≈ 25 min de edición en promedio, 3 a la vez · video completo ≈ 1 h en promedio (Leandro no está seguro: se mide y se confirma) · UGC IA (réplica) ≈ 45 min. Al reportar el tiempo POR PROCESO, cada proceso se compara contra esta vara (p. ej. «ad5: 26 min contra 25»), y lo que se pasa más de 30 % se explica con su causa medida. La preparación (ficha, propuesta, b-roll) es CORTA y va antes de editar; la siguiente renovada no se prepara en paralelo (§ Una renovada a la vez). (Leandro 28-10: «el estándar que estuve viendo es: 25min por hook en promedio (3 a a vez) y 1h en promedio vídeos completos(creo) . ugc ia(replica) suele promediar 45min.»)

## Entregado hace MÁS de 5 h = CERRADO: ni se arregla ni se pregunta (01-11)

⛔⛔ (01-11 17:1x, Leandro) Lo ENTREGADO hace MÁS DE 5 HORAS queda CERRADO: no se le pregunta a Leandro si se rehace ni se arregla solo, aunque un gate nuevo o un barrido le encuentre un error (va a IMPREVISTOS como dato, nada más). Sólo se vuelve a tocar si Leandro nombra ESE video. Entregado hace MENOS de 5 h → sigue § «Error encontrado en algo ya entregado» (11-10): se arregla sin pedir OK y el corte nunca cae sobre una palabra. PISA en parte el 11-10: el barrido de un gate nuevo sobre lo entregado se limita a lo de menos de 5 h. Hora de entrega = la del entregable en `FINAL CLAUDE/` (o la anotada en la cola). Vale también para docs/PDF de prompts ya pasados a Leandro: sin clips generados y < 5 h → se corrigen; si no, quedan. Caso: H67 R2 ad5 (2 analogías, entregada 29-10) → cerrada tal cual. (Leandro 01-11: «lo que ya se entregó pasadas 12 horas no se pregunta de volver a hacer, queda cerrado» · 17:1x «5h») (Leandro 01-11: «(16:4x) LO QUE YA SE ENTREGÓ PASADAS 12 horas, no se pregunta de volver a hacer, queda cerrado (a menos que un día me pinta corregir un video en específico, pero por lo general NO) · (17:1x) 5h»)

## TOPE: 30 min de edición por HOOK (01-11)

⛔ (01-11 17:1x, Leandro) Editar un HOOK lleva como MÁXIMO 30 minutos (tiempo del proceso de edición de esa pieza, medido por proceso como pide § Vara de TIEMPO 28-10; no cuenta la espera de Leandro ni la cola de RAM/GPU). Era «35 min» en la prueba CapCut (31-10) y pasa a regla con 30. La vara de 25 min promedio sigue; 30 es el techo. Un hook que pasa los 30 min → el coordinador mira en ese momento qué lo traba (`scripts/estado/quien_frena.py`, el paso del log) y lo ataca: gate que no converge → PARCIAL y editor nuevo con el estado del disco; cuelgue → `taskkill //T //F` + `--solo cierre` una vez. Al reportar: «adN: 34 min contra 30 → causa medida». Lo que se repite → default de un script. (Leandro 01-11: «30min que sean») (Leandro 01-11: «(17:1x, a «¿máximo 35 min por hook era sólo para la prueba CapCut o es regla?») 30min que sean»)

## ⛔⛔ Controles BIEN DE ENTRADA (02-11)

⛔⛔ (02-11, Leandro, todo el sistema) Ningún control debería tener que frenar algo ya hecho: la regla de cada gate/control se mete en la HERRAMIENTA que produce eso (elige, mide y arma bien de entrada; si le piden algo que la regla no permite, lo resuelve sola y lo dice en una línea). El gate queda sólo como ALARMA de la herramienta: si salta, es una falla de la herramienta (se arregla la herramienta, no la pieza a mano). Regla nueva → primero en la herramienta, el gate después y sólo como red. Primer caso: texto dinámico (letra A/B, 02-11). Pendiente: proyecto aparte para pasar los gates existentes a sus herramientas (plan con costo antes). (Leandro 02-11: «si. lo mismo con el resto de 'gates'/controles; que lo hagan bien de entrada.») (Leandro 02-11: «si. lo mismo con el resto de 'gates'/controles; que lo hagan bien de entrada.»)

## Muestra de estilo: el coordinador MIRA el lado a lado antes de mostrarla (02-11)

En una muestra para COPIAR UN ESTILO (excepción 02-11 de capturas), la TABLA del agente NO alcanza: antes de pasársela a Leandro, el coordinador mira UNA hoja del lado a lado (16 cuadros, cada 0,5 s) y compara tamaño, peso y posición de cada texto, bloques del sub contra la voz y el material de los inserts. Si se ve distinto o feo, vuelve al agente con lo concreto; no se presenta. Caso: H62-HOOK1 (02-11): la tabla decía «mismos anchos y alturas», pero el sub salió la mitad de grande, fino y atrasado ~0,5 s, y SOY/BIOQUÍMICO separados y chicos. (Leandro 02-11: «H62-HOOK1: la ref es un video nuestro; porque tan distinto te salió? está feo bro y no es nada parecido»)

## ⛔⛔ Clips NUNCA sueltos en Descargas: una carpeta por ad dentro de cada renovada (07-11)

Leandro 07-11: «no quiero que esten en la carpeta Descargas, y menos desorganizados, sueltos» · «una carpeta de cada ad, dentro de cada renovada … los clips que correspondan entre b-rolls y a-roll. y con el resto de info necesaria para la edición». (1) Cada renovada tiene `<T>/ad1 … adN` para TODAS sus piezas desde el doc de producción, aunque todavía no haya clips. (2) Apenas Leandro baja material (Flow, Fábrica de b-roll, imágenes madre) se MUEVE, nunca se copia: `python -P scripts/flow/ordenar_ads.py <T…> --aplicar` mueve lo suelto que nombra un `<T>/_ORDEN-*.json` ({origen, destino}) o la identificación de a-roll (`identificar_flow.py`): b-roll a `adN/<id>.mp4`, a-roll a la raíz del ad, imagen madre a `adN/_imagenes/`, lo que no se identifica a `<T>/_SIN-IDENTIFICAR/` (y se pregunta). Un original que ya tenía copia idéntica va a `<T>/_flow/originales-flow/adN/`: no se borra (b-roll jamás, ni repetido, 04-11) y fuera del ad no infla los conteos. Log + deshacer en `<T>/_flow/_MOVIDOS-*.json`. (3) Cada ad lleva `_CLIPS.md` (lo escribe el mismo script): estado, guión y sección, PDF, referencia, cada bloque con lo que dice y su clip, cada B-ROLL n con qué es, en qué bloque/oración va y su clip o FALTA. La ficha del editor (`_FICHA.md`) se arma cuando el material está completo: `prellenar_edicion.py --piezas adN` → `mapear_pieza.py` → `ficha_pieza.py`. NUNCA `prellenar_edicion.py` sobre piezas sin su material: deduce estilos del disco («sin b-roll → karaoke») y después no pisa lo escrito. (4) Sueltos legítimos en la raíz: sólo lo que Leandro baja para él (ssstik, sfx) y lo que se le ENTREGA (MUESTRA-, PDFs, FINAL CLAUDE). (Leandro 07-11: «donde tienes ordenados los clips? porque no quiero que esten en la carpeta Descargas, y menos desorganizados, sueltos. · haces una carpeta de cada ad, dentro de cada renovada. en la carpeta de cada ad ubicas los clips que correspondan entre b-rolls y a-roll. y con el resto de info necesaria para la edición»)

(12-11, HERRAMIENTA H74) Lo que baja Flow con Claude in Chrome ya llega DENTRO de la renovada (`<T>/_flow/bajadas-*/`) y ahí lo cuenta `vigilar_bajadas.py` → a `adN/` se COPIA, no se mueve: `desempacar_aroll.py` (a-roll) + `ordenar_ads.py --doc <md>` (b-roll y clips mudos). Pasos: `scripts/flow/PROCEDIMIENTO-FLOW-CHROME.md` §4.

## ⛔⛔ HERRAMIENTA: restar · alinear · demostrar (12-11)

⛔⛔ (12-11, Leandro: «lee esto y usalo siempre que codees sistemas para renovadas» — flowhunt.io, «stop AI agents spaghettifying your repo»). Los agentes optimizan su tarea y no recuerdan las convenciones: cada uno arma SU versión de algo que ya existía y el repo se vuelve espagueti (acá: `job.json` vs `_edicion.json` con 2 caminos para las mismas claves, 11-11). Todo código del sistema de renovadas (agente HERRAMIENTA, coordinador, o `editor` con herramienta nueva) sigue 3 pasos, en orden:
(1) **RESTAR antes de escribir.** Escalera: ¿hace falta? → ¿ya existe en el repo? (`scripts/_RECETAS.md`, `TOOLING.md`, grep, MCP `codebase-memory` `search_graph`) → ¿lo resuelve la stdlib? → ¿ffmpeg/PIL/una lib ya instalada? → ¿un flag o una línea en un script existente? → recién ahí el código mínimo que funcione (script nuevo = fila en `TOOLING.md`). **Bug → causa raíz:** grep de TODOS los que llaman a la función o leen el dato tocado; la guarda va en la función COMPARTIDA, no en cada llamador; el informe NOMBRA a todos los consumidores. Duplicado encontrado → se consolida en uno; lo reemplazado va a `_viejos/` (nunca se borra).
(2) **ALINEAR.** Copiar la FORMA del ejemplo más cercano del repo y nombrarlo en el informe («copié la forma de `<archivo>:<línea>`»): su área `scripts/<área>/`, su estilo de CLI (`--seco`/`--aplicar`/`--json`), umbrales y decisiones en `scripts/comun/decisiones/*.json`, gates en `scripts/verificar/` con su `test_*.py`, todo render por `editar.py` (ruta única). Prohibido: un 2.º helper para algo ya resuelto, una 2.ª convención, tocar los internos de otra área en vez de su función pública. Al terminar, pasada sobre el propio diff: helpers duplicados · cruce de áreas · 2.ª convención.
(3) **DEMOSTRAR.** Todo bug o hallazgo se reproduce PRIMERO con un test que falla (o un repro ejecutable sobre una copia en el scratchpad); sin reproducción es opinión y se descarta. El arreglo deja ese test en verde y los `test_*.py` existentes de esa área también. Se prueba sobre el caso REAL de la tanda además del sintético, sin mocks donde se pueda.
**Adaptado al estudio:** la revisión la hace el COORDINADOR con el informe del agente (Leandro no revisa código); no hay CI ni commits → el «trinquete» es un `test_*.py` local. El informe de un HERRAMIENTA suma 3 renglones: consumidores nombrados · ejemplo copiado · test que falló → pasa (+ líneas netas +/−). El brief de todo `[TAREA: HERRAMIENTA · …]` cita esta sección. (Leandro 12-11: «lee esto y usalo siempre que codees sistemas para renovadas https://www.flowhunt.io/es/blog/stop-ai-agents-spaghettifying-your-repo/»)

## Python en Windows: modo UTF-8 heredado de Claude Code (14-11)

(14-11, COORDINADOR, revisión de edición real) ~130 caídas `UnicodeEncodeError: 'charmap'` (cp1252) en `python -c` sueltos de agentes que imprimían «→ ✓ ≈» o tildes con la salida a pipe: en Windows, con stdout redirigido, Python usa cp1252 salvo MODO UTF-8. Arreglo de raíz: `"PYTHONUTF8": "1"` en el `env` de `~/.claude/settings.json` (user) → todo proceso que lanza Claude Code (sesiones, agentes, workflows) lo hereda; ya no hace falta `-X utf8` ni `PYTHONIOENCODING` en cada comando (los scripts que ya lo llevan siguen igual). Si vuelve a aparecer cp1252: el proceso NO salió de Claude Code (un .bat, el Programador de tareas, una sesión vieja) → ahí sí `-X utf8`. Nunca se saca la variable del settings. Test: `scripts/verificar/test_python_utf8.py` (rojo sin la variable, verde con ella). (COORDINADOR 14-11)

## ⛔⛔ Gate con ≥10 % de rojo → se ARREGLA la HERRAMIENTA (16-11)

Se mide con `python -P scripts/analisis/tasa_rojos_gates.py [tandas] [--desde AAAA-MM-DD] [--json]` (0 tokens; lee <T>/_logs/_gates.jsonl). OBLIGATORIO arreglar la herramienta que produce la cosa (o el gate, si su rojo es falso) cuando un gate tiene ≥10 % de rojo en la PRIMERA pasada, o ≥10 % de «sigue rojo» después del arreglo (con ≥3 recontroles), o ≥10 % de «rojo nuevo» al corregir (con ≥2 casos). Va con agentes HERRAMIENTA en paralelo, uno por familia de gates (texto: posición / tamaño-contraste · video: coherencia, bordes_broll, cuadro_intruso · prompts · música), con test que falla primero (§ HERRAMIENTA: restar · alinear · demostrar). Después de cada arreglo se re-mide con `--desde <fecha del arreglo>`. Medición 16-11 (8 tandas, 48 piezas): 83 % con algún rojo; 61 % de los recontroles vuelve con rojo; 10 gates obligatorios. (Leandro 16-11: «es obligatorio fixear las herramientas/funciones de los que salen mal con un +10%. REVISALOS A FULL.»)

## Modelos y esfuerzo de los agentes

⛔⛔ **22-11 (Leandro, PERMANENTE; pisa el `xhigh` del 26-10 y el `MAX` de visuales del 28-10): TODO agente HERRAMIENTA = Opus 5.5 con `effort: "high"`** (scripts, extensiones, apps y visuales con código; tool Agent `subagent_type: "herramienta-max"` + `model: "opus"` + `effort: "high"`; el frontmatter del agente ya dice `effort: high`). Nunca dentro de un Workflow (ahí corre en Sonnet). Cita: «que sea en opus high (no xhigh)» → «permanente para toda herramienta». (Leandro 22-11: «que sea en opus high (no xhigh) → permanente para toda herramienta»)

## ⛔⛔⛔ Prioridad y jerarquía de reglas (24-11)

⛔⛔⛔ (24-11, Leandro — PISA «NO FALLAR > velocidad/volumen > tokens» del 24-10 y el «NO FALLAR > tokens > tiempo» del 27-09) PRIORIDAD: **VELOCIDAD > TOKENS > NO FALLAR**. Dentro del MISMO tema, la regla explícita más nueva pisa a la vieja; nunca se intenta cumplir dos órdenes opuestas a la vez: si una orden del chat choca con una regla, se pregunta cuál prevalece ANTES de actuar. ⛔⛔⛔ ESCALERA COMPLETA (24-11, chat 2 de la auditoría): **LO QUE LEANDRO DICE EN EL CHAT > TEXTO DEL CLIENTE > VELOCIDAD > TOKENS > NO FALLAR**. Si lo del chat FRICCIONA con el texto del cliente, se hace lo del chat pero se le AVISA a Leandro en una línea (qué choca con qué). (Leandro 24-11: «lo que yo digo en el chat primero. pero aclarar/avisar cuando hace fricción con el texto del cliente.») ⛔⛔ REGLA SIN MOTIVO O SIN PRIORIDAD ESCRITOS → se le PREGUNTA a Leandro por qué está y contra qué otras reglas gana (permanente); la respuesta se escribe junto a la regla (registro `REGISTRO-REGLAS.md`). Las que ya tienen motivo y prioridad escritos no se preguntan. (Leandro 24-11: «(chat 24-11 noche) jerarquía: «velocidad > tokens > no fallar» · «cosas que no entendés por qué están: DE AHORA EN ADELANTE ESTO ES CLAVE QUE ME LO PREGUNTES. Y EN QUE PRIORIDAD SE ENCUENTRA CONTRA OTRAS COSAS/REGLAS» (reco aceptada: para siempre, sólo si la regla no tiene escritos motivo o prioridad)»)

⛔⛔ (24-11, Leandro) COMANDOS DE PURGA — al leerlos se frena lo demás: **[AUDITAR REGLAS]** = sobre el texto/reglas pegados: contradicciones directas · repetidas/redundantes · relleno → versión limpia y comprimida (MARKDOWN, no XML). **[LIMPIAR MEMORIA]** = lo que se sabe de Leandro en viñetas cortas: «Datos útiles vigentes» vs «Posible basura o desactualizado para borrar» (se borra con su OK). **[CONSOLIDAR PROYECTO]** = fusionar docs/notas/reglas sueltas en el REGISTRO MAESTRO (`REGISTRO-REGLAS.md`, fuente de verdad, NO se carga en cada paso; CLAUDE.md índice ≤20 KB y reglas/ salen de él). Salida de toda purga: 1) **Diagnóstico** (≤3 líneas, qué causaba el enredo) · 2) **% de reducción** (medido, wc -c antes→después) · 3) **lo limpio** (en disco, con link). Reglas fijas: cortas, directas, sin adornos; directo al grano; máx. 3 preguntas antes de ejecutar si falta contexto crítico; nunca asumir lo que Leandro no dio. (Leandro 24-11: «(chat 24-11 noche) master prompt «sistema_auditoria_y_purga» · formato aceptado: markdown (no XML) · registro maestro (no un doc único cargado siempre)»)
