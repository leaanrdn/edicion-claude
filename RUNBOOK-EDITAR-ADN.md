# RUNBOOK — EDITAR UN `adN` DE PUNTA A PUNTA

> ⚡ **PRIMERO: `python editar.py <TANDA>` corre esta secuencia sola** (2026-09-22). Resuelve
> dónde vive cada herramienta, pone `PYTHONUTF8`, **no deja saltear los tres controles del
> build** y **no pisa un `job.json` existente**. `--estado` dice dónde quedó cada pieza,
> `--plan` qué haría, `-n` imprime los comandos sin correrlos, `--desde/--hasta/--solo/
> --saltear/-o` permiten desviarse sin escribir un script nuevo. `python editar.py --help`.
>
> 💸 **COSTO (2026-09-25):** `editar.py` es **silencioso por default** (sólo rojos/avisos; todo el
> volcado a `<tanda>/_logs/`, `--verbose` lo devuelve) — el log se abre sólo si un paso sale rojo, y
> por la parte que falla. Y **los frames se miran UNA vez, al final, en hoja de contacto** (varios
> cuadros en una imagen): cada imagen se re-paga en cada request que sigue. La edición mecánica va
> en el agente **`editor`** (Sonnet, `.claude/agents/editor.md`).
>
> **Este runbook sigue siendo la fuente**: el PORQUÉ de cada paso, las trampas, y el apéndice de
> qué declarar cuando un gate se pone rojo. `editar.py` lo ejecuta, no lo reemplaza. Cuando los
> dos discrepen, **manda el runbook** y se corrige `editar.py`.
>
> **Para qué existe.** Editar un creativo es la tarea que más se repite (6 veces en la sesión del
> 14/15-08). Sin este doc hay que re-derivar el orden, los flags y las veinte trampas cada vez —
> caro en tokens y frágil. Acá está la **secuencia literal**, con cada trampa donde muerde.
> Un modelo menos potente puede ejecutar esto sin reconstruir nada: **seguir los pasos en orden y
> no saltear las verificaciones**.
>
> Rutas de esta máquina: proyecto `Downloads/<PROY> MENTRA/adN` · scripts `Downloads/EdicionClaude`
> · motor `~/.claude/skills/edicion-aroll` · finales `Downloads/FINAL CLAUDE`.
>
> ⛔ **CORRECCIÓN = SÓLO LO PEDIDO (Leandro 30-09: «no repetir procesos que ya estaban bien hechos… por ejemplo las
> transcripciones»).** Si lo que se DICE no cambia (mismas palabras, misma duración: contraste, estilo de subs, voz
> aislada/música, luces): `editar.py <T> <p> --desde <paso> --hasta fx` + chequear que la duración sea igual al backup.
> SIN qa_final (Whisper), SIN cierre completo, SIN lectura de coherencia. Si cambia lo que se dice (toma alargada, palabra
> agregada/sacada, corte movido): la ruta completa, pero SÓLO de esa pieza. Si `--desde subs` se frena en la
> verificación del plan de texto (`ugc_dinamico`) y el plan no cambió: `subs.py <edit/job.json>` + el `fx_pass.py`
> que imprime `editar.py -n` directos.
>
> **La secuencia, en una línea:**
> `transcribir → normalizar ancla → cuenta/adoptar → job → BUILD → qa_cortes + qa_orden_bloques +
> qa_subs_guion → subs → qa_contraste + subs_vs_guion (GATE, PASO 5.gate) → card/cartel → fx → verificar por frame`
>
> ⛔ **Los TRES controles después del build no se saltean** (`qa_cortes.py`, `qa_orden_bloques.py`,
> `qa_subs_guion.py`): los tres se arreglan con un re-build, y correrlos después de entregar
> obliga a rehacer subs, cartel y fx.

---

## REGLAS DE EJECUCIÓN (valen en todos los pasos)

- ⭐ **ETAPAS = el cierre ANTES de cada render (11-10, Leandro: «que lo identifiques y lo hagas bien al tiro»).**
  `editar.py` corre solo `scripts/verificar/etapa_pieza.py <T> <p> av` antes de `subs` (sobre `av_nosubs.mp4`: b-roll
  3 s/bordes/reúso/costura degradé, micro-plano, cuadro intruso, freeze, coherencia, voz escondida, «Corte»/relleno
  audible, inserts, pip en minipausa) y `… texto` antes de `fx` (sobre `final_txt`/`final`: cartel sobre la persona,
  texto sobre caras, sub sobre la cabeza del pip, caption, tamaño, presets). Rojo = ese render NO corre: se arregla
  ahí y `--desde <paso>`. Huella `edit/_etapas.json` (sin cambios = no se repite) · logs `_logs/<p>_etapa_<x>/` ·
  `--sin-etapas` sólo en emergencia. El `--solo cierre` final sigue igual y debería salir verde a la primera.
  Medido antes (14 días): 86/93 piezas con rojo en el 1.er cierre, ~10 cierres por pieza.
- ⛔ **RÉPLICA (03-10):** la edición sale de la sección «ESTRUCTURA DE LA REFERENCIA» de la ficha (tramos, formato por plano, transiciones, carteles, sub, mapa a nuestro guión) y antes de entregar va `python scripts/verificar/edicion_vs_referencia.py <entregable> <T> <ref>` — rojo = no se entrega; lo querido → `<pieza>/edit/diferencias_declaradas.json`; material faltante → `edit/faltan_planos.json` = entregable `-PROVISORIO` (IMPREVISTOS §4).
- **Todo comando Python** va con `PYTHONIOENCODING=utf-8` — la consola es cp1252 y un `print` con
  «·» o «⚠» mata el script a mitad ([[shell-windows-trampas]]).
- **Rutas absolutas siempre.** Una relativa mal parada devuelve «0 clips» con exit 0 — el fallo
  que parece éxito.
- ⛔ **NINGÚN archivo se edita desde una línea de shell** — ni por heredoc (`python - <<EOF`) ni
  por `python -c "..."`. Se editan con la herramienta Edit, o con un `.py` escrito primero en el
  scratchpad y ejecutado después. El shell sólo para leer y medir.
  **Dos formas de romperlo, las dos silenciosas:**
  · el **heredoc** con una ruta `C:\Users\…` rompe el parser por escape unicode **y la cadena
    sigue corriendo con el archivo sin tocar**;
  · el **`python -c` con comillas dobles** deja que bash resuelva cada `` `backtick` `` como
    sustitución de comandos antes de que Python vea el texto: el archivo se escribe **con
    agujeros** donde iban los nombres, y el script imprime «ok» igual.
  ⚠ El peor caso es justo éste: un doc de comandos es el que más backticks tiene. Pasó **dos veces
  el 20-08** sobre este mismo runbook. **Después de editar un doc, releer lo escrito.**
- ⛔ **SÓLO HAY DOS TRANSICIONES** (Leandro, 2026-08-23): la **rápida de luz** (`fx_pass --every 1`,
  PASO 6) y el **whip espejo** (`whip_espejo.py`, PASO 4.ter). Las uniones del build van a **corte
  seco** (`"transitions": false`) y las dos transiciones se aplican DESPUÉS. Nada de xfade
  (slideleft/slideright/dissolve/smoothdown…) ni flash. **No se apilan en el mismo corte**: el que
  lleva whip sale de la luz con `--salvo`.
- **Verificar por FRAME, no por log.** Contact sheet antes de dar nada por bueno.

---

## PASO 0.ANTES · EL LISTADO VA RECURSIVO (2026-08-30)

⛔ **Los clips no están todos en `adN/`.** Hay subcarpetas (`clips/`, `b-roll/`), archivos que no
son `.mp4` (la card del comentario es `.jpeg`) y **b-roll suelto en la raíz de `adN`**. Un `ls
adN/*.mp4` reporta como «no llegó» algo que sí está — en VIDS3 casi cuesta dos formatos (el split
de la c1 y la card de la c2).

```bash
find "<TANDA>" -type f \( -name "*.mp4" -o -name "*.jpg" -o -name "*.jpeg" -o -name "*.png" \) -not -path "*/edit/*"
```

**Y separar a-roll de b-roll por DURACIÓN, antes de armar nada:**

| dura | qué es |
|---|---|
| **8,00 s** | a-roll — un bloque |
| **4,00 s** | b-roll — va a `b-roll/`, **nunca al spine** |

Un b-roll que se cuela en el spine mete **4 s de silencio en el medio** de la pieza. `ffprobe`
alcanza: no hace falta transcribir. Memoria [[al-recibir-una-tanda-el-listado-va-recursivo]].

⛔ **Al llegar los clips de UNA pieza, un solo comando** (27-09, evita la auditoría de R67-c5: 27
pasos/3,7 M tokens para decir «falta OFERTA»): `python scripts/verificar/mapear_pieza.py <TANDA>
<pieza>` — mueve el a-roll de `<pieza>/a-roll/` a la raíz, transcribe SÓLO esa pieza (Whisper
medium, saltea lo ya hecho) y mapea por diálogo contra los bloques del guión. Si dice `FALTA: …`,
PARAR y reportar (no rellenar, no editar igual); `--ver` en una pieza YA EDITADA para sólo mirar
sin tocarle un archivo. No hace falta leer reglas para este paso.

---

## PASO 0.pre · MARCA DE AGUA — si Leandro avisa que los clips la traen (2026-09-23)

⛔ **2026-09-27: los clips YA NO la traen** (Leandro: *«no tienen marca de agua estos y de ahora en
adelante — aunque no está mal el chequeo»*). Default: **no se corre el script**; sólo se mira la
esquina inferior derecha de un clip (hoja de esquinas o `leer_frames.py`) y, si apareciera la ✦,
se aplica lo de abajo.

(Histórico) Vigente desde 2026-09-23 hasta el 27-09: los clips de Veo salían con la estrellita ✦ de
Gemini abajo a la derecha. Se saca **sobre el clip fuente, antes de transcribir** (el re-encode
cambia el archivo y el transcript tiene que ser del limpio):

```bash
python scripts/marca_agua/quitar_marca_gemini.py <clip.mp4> [salida.mp4]   # o una carpeta
#   --reemplazar  pisa el fuente, el original queda en _conmarca/ · --muestra  antes/después
```

Mirar el recorte de la esquina: si queda contorno, `--gain` +0.05. Memoria `clips-con-marca-de-agua-gemini`.

---

## PASO 0 · TRANSCRIBIR

```bash
PYTHONIOENCODING=utf-8 python transcribir.py "C:/Users/user/Downloads/<PROY> MENTRA" adN
```

Whisper `medium` siempre. Es re-ejecutable (saltea lo ya hecho).

⚠ **La carpeta se renombra a minúscula ANTES de todo** (`AD1` → `ad1`; en Windows va en dos pasos,
`AD1`→`_t`→`ad1`). `qa_clips_generados.py` ya lee las dos cajas y avisa, pero el resto del
pipeline espera `adN`.

## PASO 0.bis · NORMALIZAR EL ANCLA — obligatorio desde el relleno (2026-08-19)

```bash
PYTHONIOENCODING=utf-8 python normalizar_ancla.py "C:/Users/user/Downloads/<PROY>"
```

⛔ **Dejó de ser un arreglo ocasional y pasó a ser un paso fijo.** Desde
[[hook-y-cta-con-relleno-en-el-audioline]] el hook y el CTA **se generan a propósito con texto
después del `Corte.`**, así que el motor SIEMPRE habla detrás del ancla en esos dos bloques.

`build.py` recorta buscando las **últimas tres palabras del bloque**, y aplica la lógica del ancla
sólo cuando «corte» es la última palabra transcrita. Alcanza con que Whisper oiga mal **una** de
esas tres para que el recorte no enganche, el VAD analice el clip entero y **el relleno quede
adentro del video**. Medido en la pieza 1 de la tanda FRÍO: Whisper escribió «no hay nada
**aprendido**, **quédate**» donde el guión decía «prendido, quedate» — el take salió de **8,00 s**
con cinco segundos de relleno audible, y el gate de la cuenta lo daba por bueno porque el clip
existía y decía el guión. Con el ancla normalizada, **2,97 s**.

⛔ **Y DESPUÉS DE CORRERLO, LEER LA COLA DE CADA TRANSCRIPT** (las últimas ocho palabras alcanzan).
El script busca «corte» y sus vecinas fonéticas, y Whisper puede oír el ancla como una palabra
**sin ningún parecido**: el 22-08 escribió «**Kat, pastrafola, esto no va.**» y ese clip pasó
entero mientras el script informaba «1 transcript truncado» por otro. Un transcript que **no
termina en «Corte.»** es una de dos —el motor no lo dijo, o Whisper lo oyó mal—, y en el segundo
caso hay ad-lib detrás: se trunca a mano en la última palabra del guión. La red que queda si no se
mira es el match de las tres últimas palabras de `build.py`, que ahí dejó **220 ms** entre el corte
y la basura.

**Cómo se detecta sin escucharlo:** en la salida del build, un take que dura los 8,00 s completos
del clip fuente. Un bloque de 41 fonemas son ~2,8 s: si el `out` da 8,00, no recortó.

## PASO 0.ter · ¿HAY GUIÓN EN FORMATO DE LA CASA? (si la tanda no salió de `/renovacion`)

Todos los scripts —`armar_job.py`, `qa_clips_generados.py`, `build.py`, los gates— leen **un solo**
formato:

```
# PARTE 1
## <N> · <título>
`[ETIQUETA]` <lo que se dice>
```

Cuando la tanda llega escrita como **doc de producción** (los bloques ya en formato de prompt,
`**[ETIQUETA]** \`[UGC…] Audioline: "…"\``) no la lee ninguno, y el primer síntoma es engañoso:
`qa_clips_generados` corre igual contra el guión equivocado y marca **drift en todos los bloques**.
Eso NO es «los clips están mal»: es que se está midiendo contra otra tanda o contra otro formato.

```bash
PYTHONIOENCODING=utf-8 python guion_desde_doc_bloques.py <doc-de-produccion.md> <salida.md>
```

Extrae el guión real —**el audioline hasta el `Corte.`**, sin el relleno— y emite el formato
canónico. **Se regenera después de cada adopción** del PASO 2, para que el guión que leen los
scripts siga siendo el mismo que el doc.

⚠ **Antes de sospechar de los clips, verificar contra qué guión se está midiendo.** El 19-08 la
carpeta `Downloads/R46` traía la pieza 1 de la tanda FRÍO y se la comparó contra
`guiones/R46-FRIO-INCONSCIENTE/`, que es **otra tanda con el mismo nombre**: los 7 bloques dieron
0,30-0,45 y parecía material inservible. Lo que identifica la pieza es **lo que el clip dice**, no
el nombre de la carpeta.

## PASO 1 · LA CUENTA QUE MANDA — guiones distintos vs. bloques

```bash
PYTHONIOENCODING=utf-8 python qa_clips_generados.py "C:/Users/user/Downloads/<PROY> MENTRA" guiones/R<NN>-<DIA>/mentra-r<nn>-<dia>-10.md
```

| Resultado | Qué significa | Qué hacer |
|---|---|---|
| **= bloques** | pieza completa | todo drift es **edición manual de Leandro → ADOPTAR** al `.md` (y al `raw` del spec si lo usa) |
| **< bloques** | falta material | **PREGUNTAR** — un bloque puede faltar a propósito (pasó con el CTA del c1 y el HOOK del c6) |

⚠ **Y la respuesta más frecuente a esa pregunta es «así está bien»** (18-08, R45-c5 y c6): si el
`CIERRE · OFERTA` no llegó pero **el penúltimo bloque ya trae la garantía o la devolución**, la
pieza cierra ahí y no hay nada que regenerar — el bloque de CTA suelto es el más fácil de escribir
mal ([[cta-sutil-corto-variado]]). Antes de pedir un clip, **leer el penúltimo**.
| **> bloques** | sobra | ver si es regeneración (gana la nueva) o un clip de otro bloque |

Trampas conocidas acá:
- **Transcripts fantasma**: si Leandro regeneró con OTRO nombre y borró el mp4 viejo, su transcript
  queda y la cuenta miente. El gate avisa y los saltea; borrarlos si el clip fue reemplazado.
- **Un clip nuevo puede NO ser el bloque que falta** — verificar leyendo el transcript antes de
  celebrar (pasó en c9: el «faltante» era `[EL AUDÍFONO]` regenerado sin la VO).
- **Antes de reportar una referencia rota, mirar el frame**: el referente puede estar en cuadro
  aunque su bloque no exista (el fajo del c6).

## PASO 2 · ADOPTAR lo dicho en cámara

Se copia el texto del clip al bloque del `.md`, **literal**. Después se declara en la sección:

```
YA GENERADO: los N clips están filmados (<fecha, horas>) y el .md refleja lo dicho en cámara.
```

Eso hace que ritmo/n-gramas **informen en vez de cortar** — miden el pasado. Si un n-grama vino
en el clip, además: `FRASE EXENTA: <la frase>`.
⛔ **Lo que NO se adopta**: un cambio que cruza una regla dura (promesa de cura, dosis, «riego»)
sigue siendo un error — se deja el `.md` bien y se declara el drift a la vista.

```bash
PYTHONIOENCODING=utf-8 python armar_bloques.py guiones/R<NN>-<DIA>/mentra-r<nn>-<dia>-10.md
```

## PASO 3 · JOB

```bash
PYTHONIOENCODING=utf-8 python armar_job.py "C:/Users/user/Downloads/<PROY> MENTRA/adN" \
  guiones/R<NN>-<DIA>/mentra-r<nn>-<dia>-10.md N --mv 470 --music "Background Inspiration Music.WAV"
```

- El primer argumento es **la carpeta del creativo**, no la raíz.
- ⛔ **El ESTILO DE SUBTÍTULO se pide por nombre**: `--estilo u7|montserrat|inter` (2026-08-23).
  `u7` es el actual y el default. `--karaoke` sigue valiendo y pisa al preset. **No armar el estilo
  a mano con `font`/`sub_bord`/`shadow_style`**: para eso están los tres. Muestra de los tres sobre
  una pieza: `python muestra_subs.py "<proyecto>/adN"`.
- ⛔ **El job sale con `"transitions": false` SIEMPRE** (2026-08-23): las dos únicas transiciones
  son la **luz rápida** (PASO 6) y el **whip espejo** (PASO 4.ter), y las dos van DESPUÉS del build.
  `--sin-transiciones` quedó sin efecto. Si copiás un `job.json` viejo de otra pieza, **borrale el
  `transitions`**: `build.py` corta con «transitions RETIRADO» y no arranca.
- `music: null` en el job si va sin música · `--mv` según el paso 5.
- ⛔ **Renovada réplica → la música es la de SU referencia sin voz** (Leandro 30-09): la toma `editar.py` de
  `<tanda>/_referencias/_musica.json` (lo arma `scripts/musica/musica_referencias.py`, en `.venv-voz`). Si
  `editar.py` imprime `!! MÚSICA`, resolverlo ANTES de seguir (referencias sin medir, o pieza/job con otra).
- **LEER el fix dict que imprime.** Es el paso que más veneno mete:
  - un fix se aplica **a todas las apariciones del token**: `audífono→audífonos` arregló «probé
    audífonos» y rompió «El audífono sube» → sacarlo del dict y parchear el timeline;
  - los fixes de marca se caen solos si la pieza no la nombra (ya automático);
  - lo que el umbral 0,9 no alcanza se agrega a mano al `job["fix"]` **verificando que el token no
    aparezca en otro lado** del creativo (`escucha→escucho`, `gota→gotas`);
  - **1 token → 2 palabras** (`de evolución` → `devolución`) NO se puede por dict: va en el paso 5.

⛔ **Y CORRER `revisar_fix.py` SIEMPRE — es paso fijo, no una revisión ocasional:**

```bash
PYTHONIOENCODING=utf-8 python revisar_fix.py "…/adN/edit/job.json" [--aplicar]
```

Busca las dos formas de veneno —**colisión** (el guión usa esa palabra en otro lado) y **caja** (el
reemplazo viene capitalizado)— comparando cada fix contra el texto de los bloques del propio job.
El 21-08 atrapó **`mientras→mentra`** en una pieza que nombra la marca de verdad: el subtítulo
habría dicho *«**Mentra** el nervio siga quedándose…»*, la marca donde va una conjunción, en el
creativo entero.

⚠ **Ese mismo caso había pasado limpio antes**, porque el control buscaba **respetando
mayúsculas** y las claves del dict son minúsculas: una palabra que **abre oración** era invisible
— o sea, justo el caso que existe para atrapar ([[gate-que-no-ve-el-caso-que-importa]]). Ya está
arreglado; si aparece otro control que «no encuentra nada», sospechar de la misma familia.

## PASO 3.bis · CADENCIA — cuando el guión pide el HOOK o el CTA más rápidos

**Se declara en el guión, pieza por pieza** (R43-c9 lo pide: *«aumentar la cadencia/velocidad del
hook y cta»*, Leandro 15-08). El motor entrega todos los clips al mismo ritmo tranquilo; si el
hook sale al ritmo del medio, se pierde la captura, y un CTA lento suena a que la pieza ya terminó.

⚠ **`build.py` NO tiene parámetro de velocidad por take.** Se acelera **el clip fuente, ANTES del
job** — y por eso va acá, entre el mapeo y el build:

```bash
ffmpeg -i ad9/<clip-del-hook>.mp4 -filter_complex "[0:v]setpts=PTS/1.08[v];[0:a]atempo=1.08[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 16 -c:a aac ad9/<clip-del-hook>_x108.mp4
```

- **`atempo` conserva el tono** — sin él la voz sube de pitch y suena a dibujito. **TOPE 1,09×**
  (Leandro, 15-08): arriba de eso se escucha acelerado y delata la edición. El `1.08` del comando
  es el valor de trabajo; 1,09 es el techo, no el default.
- El acelerado **se marca en el nombre** (`_x108`) y el original se saca de la carpeta: el mapeo
  es por diálogo y los dos dicen lo mismo [[clip-regenerado-gana-por-nombre]].
- **Re-transcribir después** (`transcribir.py`): los word-timestamps del original ya no sirven, y
  de ellos salen los subs y el corte de cola.
- ~~Sólo el clip del HOOK y el del CTA.~~ ⛔ **18-11 (Leandro, pisa esto): CUALQUIER toma más lenta
  que lo planeado** (sílabas/s en timeline < `sil_s_es_objetivo` de su ref) se acelera hasta **×1,06**
  (factor = objetivo/medido; < 1,02 no se toca). Medir con `python -P scripts/verificar/cadencia_tomas.py
  <T> --json ../<T>/_CADENCIA-TOMAS.json`. El 1,09 queda sólo para hook/CTA que el guión pide más
  rápidos. Cambia el tiempo → ruta completa (`editar.py <T> adN --desde transcribir`).

## PASO 3.ter · RECORTAR UNA CLÁUSULA DEL MEDIO DE UN CLIP

⛔ **Las PAUSAS internas (dead air) ya las saca `build.py` solo — es el estándar (2026-09-06).**
`internal_pauses_env` mide la envolvente RMS de 20 ms entre la 1ª y la última palabra y recorta el
dead air >0,24 s (no depende de Whisper/silencedetect). No hay que hacer nada: sale del build. Se
apaga sólo con **`keep_internal`** (dualcast). Este PASO 3.ter es para lo que el automático NO toca:
sacar una **cláusula entera** o un ad-lib largo (contenido, no silencio). Memoria
`recorte-interno-de-take`.

Cuando Leandro pide sacar un tramo interno («cortá la pregunta hasta *a la noche*»), **se corta el
CLIP FUENTE, no el timeline** — mismo criterio que la aceleración del 3.bis:

```bash
ffmpeg -i "<clip>.mp4" -filter_complex   "[0:v]trim=0:<t1>,setpts=PTS-STARTPTS[v0];[0:a]atrim=0:<t1>,asetpts=PTS-STARTPTS[a0];   [0:v]trim=<t2>,setpts=PTS-STARTPTS[v1];[0:a]atrim=<t2>,asetpts=PTS-STARTPTS[a1];   [v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]"   -c:v libx264 -crf 16 -preset slow -c:a aac -b:a 192k "<clip>_CORREGIDO.mp4"
```

`t1`/`t2` salen de los **word timings** del transcript, cortando **en el medio del silencio** entre
palabras. Después: mover el original a `_viejos/`, **borrar su transcript**, re-transcribir,
actualizar el bloque en el `.md` **y la Matriz**, y rearmar el job. El sufijo `_CORREGIDO` tiene
prioridad en el mapeo [[clip-regenerado-gana-por-nombre]].

## PASO 3.quinquies · B-ROLL — DÓNDE va, y la clave del `inserts`

⛔ **EL PLAN SALE DE `suggest_broll.py`, y desde el 23-08 el lugar lo gana el que MÁS AGREGA** — no
el gatillo que llega primero en el tiempo ([[broll-gana-el-que-mas-agrega]]):

```bash
PYTHONIOENCODING=utf-8 python ~/.claude/skills/edicion-aroll/scripts/suggest_broll.py \
  "<adN>/edit/transcripts/<take>.json" --style aroll --product "Mentra"
```

**Leer la última línea del plan**, que es la que dice si el b-roll está haciendo algo:
`● hueco (la voz NO lo dice) · ◐ lo dice y no lo puede mostrar · ○ ilustra lo ya dicho`.
**Si sale todo ○, el b-roll está subtitulando a la voz** y hay que buscar el hueco a mano — el
script sólo detecta los baratos (deíctico sin antecedente, resultado afirmado junto al síntoma);
«dónde pasa, quién es, qué hay adentro» se leen. `--sin-jerarquia` vuelve al reparto viejo.

⛔ **Y EL PLAN NO TRAE LA DURACIÓN: ÉSA SE PONE A MANO, POR LA VOZ** (2026-09-03). El `--target`
del script funciona de **piso**, así que todas las ventanas salen del mismo largo — y eso salió
entregado: **26 de 38 piezas con TODOS sus inserts idénticos**, media 2,04 s. Al volcar el plan al
`job.json`, cada `dur` se calcula **mirando el `timeline.json`**:

| | | |
|---|---|---|
| **largo** | desde el cut-in hasta **donde la voz pasa a la idea siguiente** (fin de cláusula: coma, punto y coma, punto) | corto 0,8-1,5 s = una palabra · largo 2-4 s = una cláusula |
| **piso** | **0,8 s** | menos es un parpadeo, el ojo no lo lee |
| **techo** | el fin de **su** idea | si sobrevive a la idea, se lee como slideshow |

⚠ **Fin de CLÁUSULA, no el próximo hueco de audio**: el hueco es una respiración.
⚠ Y las **tres posiciones** —principio anticipa · medio apoya · final remata— **se reparten** en la
pieza: hoy salen 85 de 104 al principio y 1 al final. La ficha completa (las cuatro variables, el
árbol de decisión, la medición) está en **`/edicion-aroll` §3.6**.

**Las tres preguntas antes de cerrar el `job`:** ¿miden todos parecido? · ¿entran todos en el mismo
lugar de la oración? · ¿alguno sigue en pantalla cuando la voz ya cambió de idea?

## La clave del `inserts` (2026-08-22)

```json
"broll":   {"cerebro": "3d_digital_representation_cerebr…_202606031855.mp4"},
"inserts": {"<EL `m` COMPLETO DEL TAKE>": [[2.40, 1.70, "cerebro", true]]}
```

⛔ **La clave es el `m` del take TAL CUAL, con timestamp** (`Woman_explaining_ear_condition_202608220056`).
`INSERTS.get(t["m"])` es un lookup **exacto**: con el nombre corto los inserts se caen **sin
error** y el log imprime la cuenta igual. Salió una pieza sin un solo b-roll con el log en verde
([[gates-ciegos-y-gates-que-mienten]]). Ya muere si una clave no corresponde a ningún take, pero
lo barato es sacar las claves del propio job:

```python
M = {t["m"].split("_2026")[0]: t["m"] for t in j["takes"]}
```

**Offsets en tiempo del CLIP FUENTE**, no del corte. Gatillo de la casa: **0,3-0,4 s ANTES de la
keyword**; el 4º elemento `true` saltea `snap()` cuando la keyword abre oración y el snap dejaría
el corte encima de la palabra en vez de adelantarlo.

⚠ **La guarda del LEDGER frena el build** si un clip está registrado a nombre de otra renovación —
y el banco está al **78 % usado**, así que en la práctica frena casi siempre. Para una pieza que
NO es una renovación se declara `"ledger_ok": true` **y se dice por qué en el script**: el choque
que la guarda evita es entre dos tandas, y ahí no hay dos tandas.

⚠ **Los clips se eligen POR FRAME.** Dos que se cayeron al mirarlos, con el nombre perfecto:
`Vitaminas_3d_digital_representation` son **cápsulas sobre fondo blanco** (Mentra es un gotero, y
el blanco rompe la serie oscura), y `Gotero_bajo_la_lengua_toma_correcta` es **otra persona**
usando el producto — el estilo 4 es «la MISMA de esa pieza», nunca un actor genérico.
⚠ Y **dos variantes del mismo nombre muestran lo mismo**: el insert arranca en t=0 del clip, así
que `X.mp4` y `X (2).mp4` entran idénticos aunque después diverjan.

## PASO 3.quater · LAS DOS PALANCAS DEL `job` QUE NO ESTABAN ESCRITAS (2026-08-20)

**Recortar la cola de UN take** — `"tail"` por take. `build.py` cierra en
`end_ref + t.get("tail", PAD)` con `PAD = 0.16` — **medido desde el fin de la última palabra**, que
es la referencia desde el 2026-08-23 (el ancla «Corte» sólo pone el techo) —, así que
**`"tail": -0.14` saca 300 ms**:

```json
{"m": "Man_speaking_about_belt_...", "g": "...", "tail": -0.14}
```

⚠ Recortar el archivo fuente NO sirve: build re-deriva el final desde la última palabra y descarta
lo que venga detrás. Y los milisegundos suelen estar de verdad — Whisper cierra la última palabra
**240 ms tarde de media, 640 el peor caso** ([[corte-fin-por-vad-no-whisper]]), así que el `tail`
negativo casi nunca corta palabra: corta el resto. Existe el gemelo `"start"` para la cabeza.

**Entrar el b-roll en el offset EXACTO** — 4º elemento del insert:

```json
"inserts": {"<take>": [[3.72, 1.05, "clave", true]]}
```

⛔ Sin eso, `snap()` empuja el insert al **borde de oración más cercano dentro de ±1,6 s**, y eso
pelea con el gatillo de la casa: el corte va **0,3-0,4 s ANTES** de la keyword, pero si la keyword
**abre oración**, snap deja el corte JUSTO ENCIMA de la palabra. Medido en KILO: se pedía entrar
después de «en serio» (3,72) y snap lo llevaba a 3,86, el arranque exacto de «¿Cuántos?».

⛔⛔ **Y ESTO NO ES UN CASO RARO: ES LA MITAD DE LOS INSERTS** (2026-09-03). Medido sobre **104
inserts entregados** (R51+R53+R54+R54b) reproduciendo la matemática del build: **sólo 4
conservaban el L-cut de 0,30-0,50 s**, y el offset medio contra la palabra siguiente era **0,02 s**
— o sea, el corte *era* el arranque de la palabra. **El snap se come el L-cut en el 96 % de los
casos**, y de paso mete **85 de 104 inserts al principio de la oración**. La regla estaba escrita
en la skill hacía meses y el motor la deshacía sin avisar; el `true` existía desde el 20-08 y casi
no se usaba.

**El criterio, en una línea:** la keyword **abre** oración → snapear (el borde YA es el L-cut) ·
la keyword está **en el medio o al final** → `true` y entrar en `t_palabra − 0,4`.

⚠ **Y «abre oración» no alcanza: `snap` elige el borde MÁS CERCANO, que puede ser otro.** Al
rehacer R54b-c14, el insert de producto se pidió en la coma de «Eso hace mentra, un gotero…» y el
**arranque del take** estaba a 1,09 s —dentro de ±1,6—, así que ganó ése: el insert se fue al
frame 0 del take y terminaba **antes** de que la voz dijera «gotero». Mirar si hay otro borde más
cerca; ante la duda, `true`.

⛔ **Y EL TRAMO DEL CLIP DE B-ROLL TAMPOCO LO ELEGÍS VOS.** `build.py` no arranca en el frame 0:
toma la **escena continua más larga** (`max(safe, key=longitud)`). Con un clip que cambia de
escena, el motor puede quedarse con el tramo equivocado — en la c14 eligió el travelling a la
ventana y el insert salió mostrando **la calle de noche**. **Si hace falta un tramo puntual, se
recorta el archivo** a un `.mp4` propio en `adN/broll/`; no hay parámetro de offset.
⚠ Y para ver qué tiene un clip, **contact sheet del clip ENTERO** (`-vf "fps=1,scale=170:-1,tile=10x1"`):
tres frames sueltos no dicen el orden.

⚠ **Y antes de forzar el offset, mirar la PUNTUACIÓN del transcript del clip.** Tres veces en la
misma pieza el problema no era snap sino que **Whisper escribió coma donde el guión tiene punto**:
sin el punto no hay borde de oración, y el insert se iba al arranque del take. Corregir el
transcript del clip es lo correcto —el guión manda— y de paso arregla el cartel
([[subs-la-puntuacion-decide-el-cartel]]). Forzar el offset es para cuando el borde existe y
está en el lugar equivocado.

## PASO 3.ter · SI LA PIEZA LLEVA SPLIT (PANTALLA DIVIDIDA) — 2026-08-30

⛔ **El split se compone DESPUÉS de `subs.py`** (PASO 5), no antes, y esos 5 s quedan **sin
cartel de subtítulo**. Probadas las dos formas: componiéndolo antes, el cartel cae dentro de la
franja inferior pero —anclado a 470 px del pie— aterriza **sobre los ojos**, y no hay recorte que
lo salve (subirlo corta la frente, bajarlo el mentón). Es geométrico: la franja mide 960 px, una
cabeza en plano medio ~600, y el cartel está a 470 del pie.
· **Dura 5 s como máximo**, aunque el doc pida más.
· **Cada mitad se reencuadra**: arriba **la acción** centrada, abajo **la cabeza entera con aire**.
· Los clips de arriba van **mudos**; el audio es el del a-roll, corrido entero.
Script de referencia: el `vids3_split.py` del scratchpad de VIDS3.
Memoria [[split-y-subtitulo-no-caben-juntos]].

---

## PASO 4 · BUILD

⚠ **DOS TRAMPAS DEL RE-RENDER** (17-08, R45-c1):
1. **`armar_job.py` reescribe el job entero** — se lleva puestos el `broll`/`inserts` y el
   `ledger_ok`. Después de rearmarlo hay que **volver a poner los dos**.
2. **Si el build se frena, `subs.py` y `fx_pass.py` corren igual** sobre el `final.mp4` VIEJO y
   pisan el entregable con la versión anterior, sin avisar. **Mirar que el build haya impreso su
   línea `aroll … -> av_nosubs.mp4` antes de seguir.**

```bash
cd ~/.claude/skills/edicion-aroll
PYTHONIOENCODING=utf-8 python build.py "C:/Users/user/Downloads/<PROY> MENTRA/adN/edit/job.json"
```

- **Guarda de ledger**: si un b-roll ya está asentado en otra renovación, no arranca. Buscar otro
  con `banco.py buscar` (⚠ todo el estante de MICROCIRCULACION_SANGRE está asentado) o
  `"ledger_ok": true` si es re-render de una pieza entregada.
- **`transitions` RETIRADO**: si el job lo trae, el build corta (PASO 3).
- ⚠ **LEER las líneas `cola corta …`** (nuevas, 23-08). El corte de cola se mide **desde el fin de
  la última palabra** y el ancla «Corte» es sólo un techo; cuando el motor dijo el ancla demasiado
  pegado, el handle de 160 ms no entra y el build avisa con cuánta cola quedó. **No es un error
  que se arregle en el job** —es el hueco físico del clip—, pero si la cola quedó en 0,00 s el
  corte suena seco: se regenera ese clip o se acepta a ojo. Silencio en el log = todos los takes
  se llevaron su handle completo.
- Si la pieza lleva **overlay compuesto** (tier list, tablero), su pase va **acá, entre build y
  subs** → [[overlay-compuesto-en-edicion]].
- Si lleva **card de comentario**: `pegar_comentario.py` también va acá, sobre `av_nosubs`.
  ⚠ La card se **recorta al bbox** y se le pone alfa redondeado, si no el tool la rechaza por alto.

## PASO 4.COSTURA · EL HUECO ENTRE CLIPS: APARTE 185 ms / SEGUIDO 80 ms (Leandro, 2026-09-27)

`editar.py … --solo qa_build` ya lo corre (sólo en jobs `aroll`). A mano:
`python scripts/verificar/aire_bloques.py <TANDA> <pieza>` → tabla costura por costura (clase ·
cola · cabeza · hueco · objetivo · diferencia). Sale 1 si <80 % de cabezas justas (≤40 ms de sonido
propio del clip antes del ataque), si un hueco cae fuera de su banda (±30 ms), si hay sospecha de
mordida o ruido del clip colgando en la cola (>70 ms); sale 2 si el spine no mapea al entregable.
- **La clase sale del guión**: cada take del job lleva `seccion` (la etiqueta `[DOLOR]` del bloque;
  `armar_job` la emite desde el 27-09). Un job armado antes: `python scripts/verificar/parchar_job.py
  <TANDA> <pieza> --secciones <guion.md>` (NO re-correr armar_job). Pisar una costura:
  `parchar_job.py <TANDA> <pieza> --costura <clip> aparte|seguido`.
- «PEGADO sin material» = ni la cola ni la cabeza tienen cuadros reales para el hueco (Veo cambia
  de toma pegado a la voz Y el siguiente arranca hablando en el cuadro 0): no es rojo del motor,
  se REPORTA (regenerar o aceptar declarado). «aire en cabeza» = el motor puso el hueco sobre
  cuadros reales de la cabeza del clip siguiente con el audio en silencio: correcto.
- ⚠ Si la pieza lleva capas encima del build (insert a pantalla completa, banda, rótulos): después
  del re-build los tiempos cambian — recalcular desde el `timeline.json` nuevo y BORRAR antes
  `av_nosubs_preinsert.mp4`/`final_txt.mp4` viejos (ver IMPREVISTOS §2).

## PASO 4.ANTES · VERIFICAR LOS CORTES CONTRA LA ONDA — OBLIGATORIO (Leandro, 2026-09-02)

*«necesito que de ahora en adelante apliques ese protocolo de verificación final»*.

```bash
PYTHONIOENCODING=utf-8 python qa_cortes.py "C:/Users/user/Downloads/<PROY>"        # toda la tanda
PYTHONIOENCODING=utf-8 python qa_cortes.py "C:/Users/user/Downloads/<PROY>" ad3    # o una pieza
```

Es lo que Leandro hace a ojo en CapCut —mirar la forma de onda y cortar justo después de la última
palabra— automatizado. Por cada take responde: **qué palabra queda · qué quedó afuera · si la onda
ya bajó al cortar · si hay un chasquido en el aire que quedó adentro**.

⛔ **Va ACÁ, entre el build y los subs**, no al final: el arreglo es un campo del job y cuesta un
solo re-build. Corriéndolo después de entregar hay que rehacer subs, cartel y fx.

| veredicto | qué pasa | qué se hace |
|---|---|---|
| **`!! MUERDE`** | hay VOZ sostenida en el aire: el motor dijo algo que Whisper no transcribió y el VAD lo tomó por voz | **`"fin_por_guion": true`** en ese take — el fin lo fija la última palabra del guión |
| **`!! CHASQUIDO`** | el corte está bien, pero quedó un ruido corto en el aire | **`"tail": 0.03`** en ese take |
| **`· seco`** | la onda todavía baja (la cola de la vocal) | nada: es normal |
| **`ok`** | el corte cae en silencio | — |
| **`!! LEAK INICIO`** | hay VOZ colada ANTES de la 1ª palabra del bloque (cola de la otra voz en dualcast, respiración, sílaba suelta) — [[leak-al-inicio-del-clip]] | el head se recalcula por envolvente y la deja afuera (`asmr61.py::head_sin_leak`); revisar que la 1ª palabra del **subtítulo quemado** sea la 1ª del bloque |

⛔ **El corte también se mira AL INICIO, no sólo al final** (Leandro, 2026-09-19): un sonido colado
antes de la primera palabra queda adentro con el HEAD fijo — típico en **dualcast** (la cola de la
otra voz). Se saca por envolvente (espejo de `ataque_ancla`); imprime `!! LEAK INICIO removido …`.

Los dos campos van **por take**, dentro de `takes` en el `job.json`, y se combinan:

```json
{"m": "Man_talking_about…", "fin_por_guion": true, "tail": 0.05}
```

⚠ **`tail` solo NO alcanza cuando el problema es la referencia.** `end_ref = max(lw, sp_e)` con una
guarda de 0,8 s: si el motor respiró fuerte o largó un ad-lib entre dientes, para el VAD eso **es
voz** y el fin se estira hasta ahí. Medido en R54b-c1: «noche» terminaba en 7,06, había energía
hasta 7,55 con pico a **−9 dB**, y el corte quedaba en **7,88**. Con las dos palancas: **7,11**.

⛔ **Un PICO no es VOZ.** La primera versión tomaba el máximo de la ventana y marcó «voz pegada al
corte» por un chasquido de boca de **5 ms** — el corte estaba perfecto. La voz **se sostiene**: para
contar tiene que estar alta **3 frames seguidos (15 ms)**. Por eso el gate separa *muerde* de
*chasquido*: son problemas distintos con arreglos distintos.

⚠ **El chasquido es un hallazgo real, no ruido del gate**: en R54b-c8 había un «tsk» de boca a
**−11 dB** —casi el nivel de la voz— 55 ms después de «acá», y quedaba **dentro** del entregable.
Con `tail 0.03` el corte pasó de 7,620 a 7,490 y quedó afuera.

⚠ Se mide sobre el **CLIP FUENTE**, nunca sobre `av_nosubs.mp4`: ese ya tiene la música mezclada y
la cola siempre da energía [[medir-mal-antes-de-arreglar]].

⛔ **SE CORRE EN BUCLE HASTA 0 MUERDE · 0 CHASQUIDO, Y VALE PARA DÍA Y NOCHE POR IGUAL.** No es una
pasada: se parchea el/los take flagged (`fin_por_guion`+`tail`) → re-build → se vuelve a correr
`qa_cortes` → hasta que salga limpio. Un take que no cede a `tail 0.05` se decide por la envolvente
(silencio-luego-burst → tail más chico 0.03-0.04 · decaimiento continuo → tail 0.06-0.08), o —si el
hueco palabra→«Corte» es de 40-60 ms— se recorta «Corte» del **clip fuente** (respaldo `.CTBAK`).

⛔ **UN RUNNER PROPIO DE TANDA (`edit_rNN.sh`, `build_dNN.sh`) NO EXIME DE ESTE PASO NI DE
`anclar_bloques`.** Es EL modo de falla de las otras sesiones: el runbook lo tiene, pero el script
atajo se lo saltea y el video sale con «Corte». Todo runner termina con este bucle a 0/0, y **NO se
re-corre `armar_job` para arreglar un corte** (regenera el job y borra los tails): se parchea el job
y se rehace sólo build→(split)→subs [[cortes-precisos-metodo-estandar]].

---

## PASO 4.bis · PUNCH DE ENCUADRE EN UN TRAMO

Cuando una frase es el remate y hay que marcarla, va un **salto** de escala (+5-8 %), no una rampa
[[keyframe-sigue-la-palabra]]. **Entre build y subs**, nunca después: escalar con los subs quemados
mueve el cartel fuera del safe zone [[estilo-encuadre-activo]].

Se hace **por SEGMENTOS**, no con `crop` de expresión temporal — crop cambiaría el tamaño del frame
por frame (ffmpeg lo rechaza) y las comas de la expresión rompen el parser de filtros:

```
[0:v]trim=0:T0,setpts=PTS-STARTPTS[v0];
[0:v]trim=T0:T1,setpts=PTS-STARTPTS,crop=CW:CH:(iw-CW)/2:(ih-CH)/2,scale=1080:1920:flags=lanczos,setsar=1[v1];
[0:v]trim=T1,setpts=PTS-STARTPTS[v2];[v0][v1][v2]concat=n=3:v=1:a=0[v]
```

`CW/CH = 1080/Z` y `1920/Z` **redondeados a par** (libx264). Los tiempos salen del `timeline.json`.
Guardar el original como `av_nosubs_sin_punch.mp4` antes de pisarlo.

⚠ **El punch se PIERDE en cada rebuild** — `build.py` reescribe `av_nosubs.mp4` y este pase es
posterior. Si se agrega un b-roll o se cambia un take **hay que reaplicarlo**, siempre antes de
`subs.py`. Misma familia que el `ledger_ok` y el b-roll que se lleva puestos `armar_job.py`:
**todo lo que se escribe a mano después de un paso automático muere en la próxima corrida de
ese paso.**

## PASO 4.ter · WHIP ESPEJO — si la pieza lo lleva (2026-08-20)

```bash
PYTHONIOENCODING=utf-8 python whip_espejo.py av_nosubs.mp4 av_whip.mp4 --en 6.80 18.67
mv av_nosubs.mp4 av_sinwhip.mp4 && cp av_whip.mp4 av_nosubs.mp4
```

⛔ **VA ANTES DE `subs.py`** — en el original el cartel no se desplaza, no se espeja y no se
blurea: va compositado encima. Y `subs.py` lee **`av_nosubs.mp4` por nombre fijo**, así que el
whip se aplica aparte y después ocupa ese lugar. **Guardar el original** (`av_sinwhip.mp4`): es
el `mv` que tapa el insumo, la trampa de siempre.

**No cambia la duración** — traslada frames en el lugar, no inserta —, así que el `timeline.json`
sigue valiendo y los subs quedan en fase. Verificado en KILO: 26,967 s antes y después.

**Los tiempos salen del `timeline.json`: los bordes de take** (`w[i]["s"]` donde cambia `take`).
Desde que el build entrega cortes secos (2026-08-23) **son los tiempos del video, sin corrección de
ningún tipo** — no hay xfade que descontar. La resta de `trans_dur` de
[[transicion-invisible-mismo-plano]] era para ubicar el CENTRO de un xfade y ya no aplica a nada.

⚠ **El corte que lleva whip va SOLO: sin xfade —que ya no existe— y SIN LUZ.** El efecto cambia la
fuente en el frame del pico de velocidad y cualquier cosa encima le tapa el mecanismo. Se saca de
la luz en el PASO 6 con **`--salvo <t…>`**, que además lo deja **mudo** (sin whoosh), que es como
va por diseño.

⚠ **Es un ACENTO, no el estilo de la pieza:** en el video de origen es la única así entre ~10
cambios de plano. Combina bien repartido —whip en los giros narrativos, luz en el resto—, nunca
en los cinco cortes.

## PASO 4.quater · SI EL BUILD DICE «xfade TRUNCADO» (2026-08-22) — *sólo en re-renders legacy*

```
xfade TRUNCADO: 29.60s contra 52.88s esperados. Revisar duraciones de las uniones.
```

⚠ **Desde 2026-08-23 esto no puede pasar en una pieza nueva**: no hay xfade, las uniones se
concatenan. Aparece sólo re-renderizando una pieza vieja con `"transiciones_legacy": true`.

Son **dos causas distintas** con el mismo mensaje:

1. **Una unión de un frame** — la vieja ([[xfade-un-frame-trunca]]). Ya no puede pasar: las
   uniones sin transición se concatenan en vez de xfadearse.
2. **Un b-roll con otros tags de COLOR.** Un clip del banco declaraba `color_range=tv` /
   `color_space=bt709` y el resto no declara nada; el `concat -c copy` del take los pega igual y
   **el xfade deja de decodificar ese input donde cambia la propiedad**.

⚠ **Todo lo obvio da bien**: los `tk_NN.mp4` tienen duración y frames exactos, los segmentos son
todos 1080x1920 yuv420p 30 fps, y el clip suelto se ve perfecto.

**El largo que salió dice DÓNDE se cortó.** Acumular las duraciones de los takes menos 0,15 por
unión: el input en cuyo tramo cae el número es el que rompe. Después:

```bash
ffprobe -v error -select_streams v -show_entries stream=color_range,color_space -of csv=p=0 <clip>
```

sobre los clips del `broll` del job — el que no diga lo mismo que los demás es el culpable.

**Ya está arreglado en el motor** (los tags van forzados e iguales en todos los segmentos), así
que si el mensaje vuelve a aparecer, es una causa nueva: **no asumir que es ésta**.

## PASO 5 · SUBS (+ parches de timeline)

```bash
PYTHONIOENCODING=utf-8 python subs.py "…/adN/edit/job.json"
```

**La FUENTE, el CONTORNO y la SOMBRA salen del job** (2026-08-20): `"font": "Montserrat"` ·
`"sub_bord": 2` · `"sub_shadow": 0`, y `"shadow_style": "off"` para apagar las tres capas
difusas de la silueta. Los defaults no cambian (Poppins, bord 4, shadow 2, silueta).
⚠ **`SBORD` y `SSHADOW` van declaradas ARRIBA de todo**, no junto a `SHADOW_LAYERS`: el `HDR`
del ASS es un f-string que se evalúa antes, y ahí tira `NameError`.

**La FUENTE sale del job** (2026-08-20): `"font": "Montserrat"` — el default sigue siendo Poppins.
Estaba fija en el script en cuatro lugares (el `Style` del ASS, la auto-provisión de `edit/fonts`
y las dos mediciones de PIL), así que pedir otra tipografía obligaba a parchear el motor. El TTF
se resuelve solo en el banco: `fonts/<Familia>/<Familia>-Bold.ttf`, y si esa familia sólo trae la
variable, `fonts/<Familia>/static/`. Si no lo encuentra **corta con error**, no cae a Poppins en
silencio.

⚠ **La PUNTUACIÓN del transcript decide dónde corta el cartel.** Whisper pone **coma donde el
guión tiene punto**, y ahí `subs.py` suelda el final de una oración con el arranque de la
siguiente («…no llevo la cuenta, **la balanza**…» sale en un solo cartel y en minúscula). Se
arregla devolviendo el punto en el `timeline.json` — la capitalización la resuelve sola la pasada
de sentence-case. **Comparar los puntos del guión contra los del transcript es parte del paso**,
no sólo las palabras ([[subs-un-cartel-una-oracion]]).

Después **leer el `master.ass`** (no el timeline: el fix se aplica al renderizar):

```bash
grep -oE "palabra1|palabra2" "…/adN/edit/master.ass" | sort | uniq -c
```

Lo que el dict no puede se parchea en `edit/timeline.json` **anclando por palabras vecinas** y se
re-corre `subs.py` (no hace falta rebuildear). Casos ya vistos: `Mija→mi hija`, `20→veinte`,
`bala B→va a la B`, `Esa es la.→Esa es A.`, `de evolución→devolución`.
⭐ **Desde 27-09 eso va al JOB, no al timeline** (el build reescribe el timeline y se lleva el parche):
`fix` PARTE una palabra (`"provémentra": "probé mentra"`) y **`fix_seq`** UNE o corrige en contexto
(`"fix_seq": {"de evolución": "devolución", "me entra el": "mentra es"}`, claves como el `fix`:
minúscula, sin puntuación, con tildes).

### PASO 5.gate · EL SUB QUEMADO CONTRA LOS BLOQUES — `subs_vs_guion.py` (OBLIGATORIO, 27-09)

```bash
python scripts/verificar/subs_vs_guion.py <TANDA> <pieza>     # editar.py lo corre en `qa_subs`
```

Lee `edit/master.ass` y lo compara, bloque por bloque, contra el `.md` de la tanda. **En rojo no se
sigue a `cartel`/`fx`** (Leandro: *«debes verificar par a par transcripción-bloques para los
subtítulos»*; R66-c5 salió con «Provémentra» y todos los gates en verde). Cada fila se decide:
- **PEGADA / PARTIDA / SUSTITUCIÓN que suena igual** → Whisper: la entrada `fix`/`fix_seq` que
  imprime el gate va al `job.json` y `python editar.py <T> <p> --desde subs`.
- **Habla real distinta** (el clip dijo otra cosa, se escuchó) → el sub sigue al AUDIO: se declara en
  `edit/subs_declarado.json` → `{"declaradas":[{"sub":"…","guion":"…","motivo":"…"}]}`.
- **FALTA / EXTRA de una frase entera** → es el CORTE o un recorte a propósito, no el sub: `qa_cortes`
  / el job; si es a propósito, se declara con el motivo.
- **INVISIBLE** (cartel <0,08 s) → el timeline colapsó palabras: casi siempre el recorte interno se
  comió ese audio. Escuchar el tramo; se arregla en el job (`removed`/`keep_internal`) y re-build.
- **RELLENO** → el relleno del spec se coló en el audio: es el corte (`fin_por_guion`, tail).
⚠ Para escuchar si una palabra está: 2-3 s del `av_nosubs.mp4` por Whisper `small` **y** `medium` —
`medium` inventa palabras en los tramos raros («Cogdamar»), `small` suele acertar la frase.

**EL ESTILO DE SUBTÍTULO SE LEE DEL GUIÓN, no se elige al editar** (15-08): cada tanda declara
por pieza si va **karaoke** (coloreo de la palabra activa: `"karaoke": true` + `karaoke_color` en
el job — **amarillo puro `&H00FFFF`**, naranja `&H003CFF`)  ⚠ el amarillo va **chillante, nunca
suave**: el `&HA0E9FF` que traía el motor de default es crema y se lava contra la piel y la ropa
clara, que es donde más se necesita que marque (Leandro, 16-08 — ya corregido en `subs.py`) o **karaokebold** (caja de color detrás de la
palabra: render aparte con PIL, overlay sobre el av sin subs — púrpura o negro). Está en la tabla
**ESTILO DE SUBTÍTULO POR PIEZA** del `.md` de la tanda y en el `subs` del `_pdf-*.json`.
⚠ **La caja del karaokebold no va sobre piezas con gráfico o rótulo en cuadro** (pizarra,
pizarrón, frascos/vasos rotulados, carteles de edición): compite con el dibujo y tapa lo que
argumenta. Ahí va el coloreo.
⚠ **`karaokebold.py` NO está en el repo** — vivía en un scratchpad de sesión y se perdió. La
primera pieza de karaokebold de R43/R44 hay que rehacerlo desde la ficha de
[[subs-karaokebold-fondo]] y **guardarlo en `edicion-aroll/scripts/`**, no en un scratchpad.

**`--mv`**: 470 es el estándar. **Sube** si hay un prop rotulado que el cartel tapa (frascos: 700 ·
tier list con overlay: 860) → [[subs-no-tapan-el-prop-que-argumenta]]. Se decide **mirando el
frame**, no por default.

## PASO 5.bis · EL CARTEL DE TEXTO EN PANTALLA (ficha completa, 2026-08-21)

```bash
PYTHONIOENCODING=utf-8 python texto_pantalla.py "EL PITIDO NO SE TAPA" \
  --estilo blanca --fs 66 --banda menton --desde 0 --hasta 3 \
  --video "…/adN/edit/final.mp4" --out-video "…/adN/edit/final_txt.mp4"
```

El texto es **posicional**, no `--texto`. Va **entre subs y fx**: después de quemar los subs, el
`fx_pass` escalaría el cartel fuera del safe zone.

**Las cuatro reglas duras** (todas de Leandro, 20 y 21-08):

| | |
|---|---|
| **≤ 5 PALABRAS** | vive 2-3 s y compite con la cara, la voz y los subtítulos. En tres segundos nadie lee seis palabras **y** mira a la persona |
| **cuerpo 66** | bajó desde 96 |
| **CENTRADO en la banda** mentón↔subtítulos | `--banda menton`. Pegado al mentón deja todo el aire de un lado y se lee como si colgara de la barbilla |
| **NO tapa la cabeza** | el tool lo garantiza midiendo; ver la trampa de abajo |

**Y el texto lleva el ÁNGULO, no sólo el síntoma.** Cinco carteles que decían «EL ZUMBIDO EN EL
OÍDO» dos veces y «EL PITIDO EN EL OÍDO» una tercera no agregaban nada que el hook no tuviera **y
hacían que las tres piezas se vieran iguales en el primer segundo**. Meta arma la audiencia
leyendo el creativo: misma superficie = una sola pieza en el retrieval, y esa fatiga **no aparece
en el reporte**. Cada cartel nombra el síntoma **desde el ángulo de SU pieza**, y se reparte la
palabra del vocabulario (pitido · zumbido · ruido · silbido) para que diez carteles no se agrupen.

⛔ **CÓMO SE VERIFICA — la caja sale de una DIFERENCIA, no de buscar píxeles blancos.**

```python
d = cv2.absdiff(gris(final.mp4 @ t), gris(final_txt.mp4 @ t))
filas = np.where((d > 40).sum(axis=1) > 60)[0]     # exactamente lo que agregó el cartel
```

Buscar «filas casi blancas» se come el **pulóver crema** de una pieza y el **mármol** de otra:
daba 150 px de error y **reportó que las cinco tapaban la cabeza cuando ninguna lo hacía**. La
cabeza se mide con `texto_pantalla.banda_cabeza()`, que es la misma función que decide dónde
sentarlo, así que se compara contra el mismo criterio.

⚠ **La trampa del detector de cabeza:** el haar toma objetos como caras. En una pieza tomó **el
frasco y la notebook del escritorio** («pelo en y=1096»), concluyó que no había banda y tiró el
cartel **encima de los subtítulos**. El filtro de fantasmas por frecuencia **no lo atrapa porque
el objeto está quieto y aparece en todos los frames**. Ya se descartan las caras del tercio
inferior — si aparece otra variante, **mirar el `y` que imprime el tool antes de dar el cartel por
bueno**: un `pelo` por debajo de 1000 en un talking-head es siempre un objeto.

**¿Qué piezas lo llevan?** En la tanda FRÍO, **las diez** (Leandro, 21-08). El criterio anterior
—sólo si el hook no da contexto en 8 palabras— quedó como el **mínimo**, no como el máximo: aun
con el síntoma dicho, el cartel suma **el ángulo**, que es lo que el hook todavía no dijo.

⛔ **NUNCA TAPAR CARAS NI PERSONAJES — y en el ANIMADO el cartel va ARRIBA** (Leandro, 2026-08-22,
sobre el c5 de R46).

```bash
… texto_pantalla.py "EL PITIDO EMPIEZA ACÁ ADENTRO" --estilo blanca --fs 66 --banda arriba …
```

`--banda menton` es el default **porque en un talking-head esa banda es pecho y ropa**, el lugar
más vacío del cuadro. En un animado **ese mismo lugar es la cara del personaje**: el cartel se
sentó en y 866-1035 y ésa era exactamente la cara del glóbulo rojo. Con `--banda arriba` quedó en
y 264-433, sobre la ventana, despejado del glóbulo y de la persona que duerme.

⛔ **Y EN UNA PIEZA DE PIZARRA/PIZARRÓN TAMBIÉN VA ARRIBA** (2026-08-22). La banda mentón↔subs cae
justo sobre el dibujo: en la c5 de R44-CONCIENTIZACIÓN el cartel **cortaba el cuarto casillero**,
que es el dispositivo entero de la pieza ([[subs-no-tapan-el-prop-que-argumenta]]), y la guarda dio
`OK` con +36 px porque sólo mira la cabeza. Se mide dónde termina el dibujo con una grilla cada
100 px y se elige la banda: ahí el pizarrón iba de **y 560 a 1330** y el techo dejaba libre de
**230 a 530**.

**La regla general que sale de los dos casos:** `--banda menton` es el default **de un talking-head
y nada más**. En cuanto la mitad de abajo del cuadro tiene algo que argumenta —un personaje, un
dibujo, un prop rotulado—, el cartel va arriba, y **la banda se elige mirando el frame**.

⚠ **«No tapa la cabeza» NO es «no tapa a nadie».** La guarda mide con un detector de caras haar,
que **no ve un personaje 3D ni una persona de espaldas** — en el c5 pasó en verde tapando una cara.
Es la misma familia de [[gate-que-no-ve-el-caso-que-importa]]: el chequeo mide una cosa parecida a
la que importa. **En toda pieza que no sea un talking-head frontal, el lugar se mira en el frame
antes de quemarlo** (una grilla cada 100 px sobre los segundos que el cartel va a vivir alcanza).

**Al rehacer el cartel de una pieza ya entregada:** el `fx_pass` parte del `final_txt.mp4` nuevo y
va al **mismo nombre** del entregable. La caja se verifica por diferencia, nunca por el log —
que dice exactamente lo mismo esté donde esté el cartel.

## PASO 6 · FX + ENTREGA

⛔ **PASO 6.post · lo que va DESPUÉS de fx se DECLARA (24-10, § G).** Los recuadros (`insert_recuadro`), el insert del oído y el tono de
tinnitus NO se corren a mano sobre el entregable: un `--desde subs|cartel|fx` los borraba en silencio. Se declaran en
`_edicion.json[adN].post_fx` con `python scripts/componer/post_fx.py <T> <adN> --agregar insert_recuadro|insert_oido|tinnitus …`
(`--plan` = qué correría; `--quitar N`; `--limpiar`). `editar.py` los corre dentro de `fx`, tras `sonido_broll`, desde UNA base
(`edit/_pre_post.mp4`), en orden fijo recuadros → oído → tono, y reemplaza el entregable de una vez (si un paso falla no lo toca).
Sin `post_fx` no cambia nada. Cierre: gate `presencia_capas` (NO declarable) mide que cada paso esté en el mp4, que `zooms.json`
esté aplicado y que `final_sinmusica.mp4` no sea más viejo que el entregable. Los pasos válidos, su orden y los umbrales:
`scripts/comun/decisiones/post_fx.json`.

⚠ **Si la pieza lleva cartel, el `fx_pass` parte de `final_txt.mp4`, no de `final.mp4`** — el
cartel se compone entre subs y fx (PASO 5.bis). Partir del archivo equivocado entrega la pieza
**sin el cartel** y nada avisa: el video existe y dura lo mismo.

⛔ **El mp4 que `fx` deja en la RAÍZ (`FINAL CLAUDE/<T>-adN.mp4`) NO se borra ni se mueve** (18-10, H39 ad8/ad9 lo
borraron «por suelto»): es el espejo que leen `estado_reno` y el cierre en modo proyecto. La entrega en subcarpeta
(FOUNDER: `FINAL CLAUDE/<T>/…`) se hace COPIANDO.

```bash
cd ~/.claude/skills/edicion-aroll/scripts
PYTHONIOENCODING=utf-8 python fx_pass.py "…/adN/edit/final.mp4" \
  "C:/Users/user/Downloads/FINAL CLAUDE/r<nn>-c<N>_<formato>_<concepto>_<publico>.mp4" \
  --cuts-from-timeline "…/adN/edit/timeline.json" --every 1
```

⛔ **`--every 1` ES EL DEFAULT DESDE 2026-08-23** — la luz rápida es **la** transición de corte, y
el build ya no pone ninguna: si acá va `--every 0` la pieza sale con **todos los cortes pelados**.
Y si la pieza lleva **whip espejo**, esos tiempos se sacan con `--salvo`:

```bash
  … --cuts-from-timeline "…/adN/edit/timeline.json" --every 1 --salvo 6.80 18.67
```

⚠ **`--every 0` ya no es «el caso normal»**: era el caso normal cuando el build ponía slideleft/
slideright en cada unión. Ahora sólo sirve para una pieza que a propósito no lleve transición
(molde de jump-cuts secos, p. ej. el unboxing). El **Bell del remate del hook entra igual** (sale
del primer corte, no de las luces) — salvo que ese primer corte sea justo el del whip, y ahí no
entra a propósito.

⛔ **`--every 999` NO era «ninguna luz»** (medido 2026-08-19): `cuts[::999]` deja igual el
**primer** corte, así que toda pieza de a-roll puro venía saliendo con una luz cálida suelta en el
primer corte — nadie la buscó nunca y el log la imprimía a la vista (`luces en [2.82]`). Corregido
en `fx_pass.py`: `--every 0` da lista vacía de verdad.

⚠ **Y si lo que molesta es el zoom-out del arranque, va `--apertura off`, no recortar el video.** La apertura agresiva dura exactamente **0,3 s**, así que «cortá los primeros 0,3 s» y «sacá la apertura» se parecen y no son lo mismo: cortar se lleva además **la primera palabra** y deja el arranque en silencio. Preguntar cuál de las dos, o hacer la que no destruye contenido y decirlo. Es la familia de
[[gates-ciegos-y-gates-que-mienten]]: el flag decía una cosa y hacía otra, y el log lo decía.

## PASO 7 · VERIFICAR POR FRAME (obligatorio)

Contact sheet de 8-12 frames repartidos + zoom a cualquier prop con texto (etiquetas, pizarras,
carteles). Lo que se busca: **texto inventado o deformado** en etiquetas, subtítulo tapando un
prop, insert que no entró, cartel fuera del safe zone.

⚠ **El zoom a la etiqueta va también sobre el A-ROLL, no sólo sobre el b-roll de producto**
(18-08, R45-c9): si el frasco está en cuadro mientras el avatar habla, el motor le inventa la
etiqueta igual — «DA/BOLE EOKRAOO REACHNEATO» durante los 47 s de la pieza. Y ahí **no hay
descarte posible**: sacarlo obliga a regenerar todos los clips, así que el hallazgo es una
decisión de Leandro, no un arreglo. Mirarlo **temprano**, al recibir los clips.

⛔ **Toda verificación visual de un B-ROLL usa los tiempos del ARMADO** (28-10, H66 cuerpo #67: Gemma dijo «sin
audífonos puestos» a los 9,1 s porque la pregunta usó los tiempos del PLAN; en el video armado ahí ya estaba el
ventilador = falso aviso). Los tiempos salen de `python scripts/estado/pieza_info.py <T> <pieza> timeline` (t_in–t_out ·
clip), nunca de `_BROLL-PLAN.md`/`plan_broll`; la pregunta (`leer_frames.py`) va sobre ESE tramo del entregable, y lo que
contesta queda en `<pieza>/_INFORME.json` → `"verificacion_broll": [{"t": "9.10-10.90", "clip": "…", "pregunta": "…",
"respuesta": "…"}]` (no sólo en el chat).

⚠ **La escena no puede ser NOCTURNA** (18-08). Se ve en el contact sheet: lámpara encendida, fondo
oscuro, ventana negra. Si la pieza no está filmada todavía, se corrige el prompt; si ya está, se
declara en §Estado de edición. ([[prohibido-escenas-de-noche]])

## PASO 8 · CERRAR

⛔ **Antes de dar la pieza por entregada: `python editar.py <TANDA> <pieza> --solo cierre`** (=
`scripts/verificar/cierre_pieza.py`, 27-09): todos los controles de cierre en un paso, sólo lo rojo.
Nada se entrega con un ROJO que no esté declarado ACEPTADO en la cola. Ver `TOOLING.md`.

⚠ **La fila de §Estado de edición se escribe SIN abrir ninguna línea con `` `[ETIQUETA]` ``**
(17-08): el parser de la PARTE 1 lee esas líneas como bloques y se las atribuye al último
creativo — en R45 una nota que empezaba con `[EL GOTERO]` puso al c10 en rojo por «solo 1 bloque».
Los parsers ya cortan en el primer título de nivel 1 posterior, pero la sección va **después** de
los guiones y las etiquetas se nombran **sin backticks** en prosa.

1. **Ledger, DOS pasos** si entró b-roll generado: copiar a `MENTRALABS B-ROLL/_EXCLUSIVOS/rNN-/`
   con el basename intacto **y** asentar en `_LEDGER.json`.
2. Fila del creativo en **§Estado de edición** del `.md` (duración, bloques, drifts, defectos).
3. **`CLAUDE.md`** si cambió el estado de la tanda.
4. Gates + PDF:

```bash
PYTHONIOENCODING=utf-8 python qa_reno.py guiones/R<NN>-<DIA>/ --fijar
PYTHONIOENCODING=utf-8 python pdf_reno.py guiones/R<NN>-<DIA>/_pdf-r<nn>-<dia>.json
```

⚠ **`armar_pdf_config.py --aplicar` PISA formato/publico de todos los creativos** — corrió una vez
sobre R45 con el parser viejo (que leía columnas por posición) y dejó el config con
`publico: "MONO-TEMA · — en cámara | fonoaudióloga 45"`, con el PDF ya generado y `pdf_config` en
verde. **Correrlo primero EN SECO y leer el diff**: si propone cambiar campos que no tocaste, el
parser está leyendo mal la Matriz, no el config está desactualizado.
([[parser-de-gate-muere-cuando-cambia-el-metodo]])

⚠ **Si tocaste un hook, sincronizá el PDF desde la Matriz** antes de regenerarlo — `pdf_config`
compara contra la Matriz y el config se escribe a mano:

```python
MATRIZ = {int(m.group(1)): m.group(2).strip() for l in open(md, encoding="utf-8")
          if (m := re.match(r"\|\s*(\d+)\s*\|.*\|\s*«(.+)»\s*\|\s*$", l))}
for c in config["creativos"]:
    c["hook"] = MATRIZ[c["n"]]
```

---

## APÉNDICE · qué hacer cuando un gate se pone rojo

| Gate | Si la pieza NO está filmada | Si YA está filmada |
|---|---|---|
| ritmo / rango de fonemas | obedecer: reescribir el bloque | `YA GENERADO:` en la sección |
| n-gramas (qa_cruzado) | reescribir la frase | `FRASE EXENTA: <frase>` |
| 7/7 lista de activos | nombrar el conjunto, o UNO | `LISTA DECLARADA: <motivo>` |
| variedad (bases/gemelos) | cambiar la matriz | `EXCEPCIÓN DECLARADA` nombrando los ejes |
| calco (fidelidad) | acercarse al winner | `CALCO LIBRE: <motivo>` |
| turnos de VO / señalado | corregir el guión | `YA GENERADO:` (lo respeta armar_bloques) |

**Todas se imprimen en cada corrida.** Un rojo que se sabe que se va a ignorar entrena a ignorar
los rojos: por eso se declara, no se silencia.

## DETALLE DEL AGENTE EDITOR (09-10, plan de tokens)
`.claude/agents/editor.md` se podó de 18 KB a ~6 KB (se carga en cada paso del agente) y se le restringieron las
herramientas (`tools:` Bash, Read, Edit, Write, Grep, Glob: sin Artifact/Agent/Workflow/MCP). El texto
completo anterior —con el porqué y las mediciones de cada regla (llamadas 28-09, frames 27-09, réplica 02-10, uso
del espacio 01-10, sub en el cambio de modo 27-09, PDF 27-09, compartidos 28-09, motor 01-10, informe 04-10,
coherencia 30-09/04-10, corrección por ventana 08-10)— está en `reglas/_archivo/editor-2026-10-09-completo.md`.
Las reglas no cambiaron: cambió dónde está escrito el porqué. Tope del agente: aviso 160 k/80 pasos, orden
200 k/100 pasos (`control_contexto.py`; antes 320/380 k).
