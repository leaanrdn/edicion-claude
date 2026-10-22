# SISTEMA EdicionClaude — Mapa maestro

> Orden completo del sistema de Leandro: marcas, skills, formatos, pipeline de edición, b-roll, copy, convenciones, tooling, renovaciones y memoria. **Fuente de verdad viva:** `CLAUDE.md` (mapa corto) + `MEMORY.md` (índice de auto-memoria) + este archivo (detalle exhaustivo). Ante conflicto, la memoria y el código actual mandan sobre este doc.
>
> ⭐ **Este doc es el CATÁLOGO (qué existe). El MODELO MENTAL (cómo encaja, qué manda sobre qué,
> qué mide cada control, qué NO tiene el sistema) está en `ARQUITECTURA.md`** — son complementarios
> y no se pisan. ⚠ La §15 de acá dice «Renovaciones R19» y quedó vieja: el estado vivo está en
> `RENOVACIONES-ESTADO.md` y en `guiones/_RENOVACIONES.md`.

## Índice
1. Panorama · 2. Marcas · 3. Skills (catálogo) · 4. Formatos · 5. Arco de guión (Lalanne) · 6. Copy (reglas duras) · 7. Hooks Meta · 8. Prompteo por formato · 9. Pipeline de edición · 10. B-roll · 11. Subtítulos · 12. Transiciones + SFX + apertura · 13. Convenciones (naming/capas/auditoría) · 14. Tooling · 15. Renovaciones R19 · 16. MCP codebase-memory · 17. Auto-memoria

---

> **⚠️ ESTADO ACTUAL — auditoría del 2026-08-01.** Antes de escribir nada de Mentra, leer
> **`feedback/2026-08-01-auditoria-semanal-gonza.md`** (todo el feedback anotado) y
> **`MENTRA-METRICAS.md`** (benchmarks + patrones a iterar). Lo que cambió: dosis **30 gotas
> (15+15)** · se dice **"el pitido"**, no "tinnitus" · **retención meta 20 %** y se sube con
> **picos** · **formato distinto por renovación** (BASE × **DINÁMICA** × ÁNGULO, `TAXONOMIA` §7) ·
> **MONO-ACTIVO** · **HOOK RESULTADO** · molde obligatorio de **la toma del gotero**.

## 1. PANORAMA
Estudio de anuncios **UGC / Direct-Response verticales (9:16)** para 3 marcas. El grueso del trabajo: guiones `.md`, scripts Python de edición **determinística** (ffmpeg), banco de b-roll, música y fonts. **Cada tarea combina VARIAS skills** (una da los hechos, otra el arco, otra el formato de prompts, otra edita). Render base: `ffmpeg` + `npx hyperframes`. Transcripción: **Whisper LOCAL** (sin API key), modelo small, con word-timestamps.

**Flujo tipo de un creativo:** guión (arco Lalanne + copy de marca) → prompts por formato (avatar/dualcast/3d/2d) → Leandro genera clips → edición determinística (transcribir → build spine → b-roll → subs → música/SFX → apertura/transición) → QA por frames → `FINAL CLAUDE/`.

---

## 2. MARCAS

### Mentra Labs (principal) — `/marcas`
Suplemento **sublingual** argentino para **acompañar el tinnitus** (pito/pitido/zumbido) en adultos 30+. Fuente de verdad de composición, dosis, packs, precios y reglas de lenguaje.
- **Mecanismo honesto (traducido a fácil):** el pito casi nunca nace en el oído mismo — nace en el **riego**: a los capilares más finitos del oído les llega poca sangre y esas células generan el ruido; de noche el **cortisol** lo amplifica.
- **Activos clave (NUNCA enumerar los 7 — hunde retención):** **Ginkgo Biloba 120 mg** reabre la microcirculación del oído · **L Teanina** baja el cortisol nocturno. (Otros activos existen pero el foco de retención va a Ginkgo/microcirculación fácil.)
- **Forma:** gotas debajo de la lengua, **30 por día: 15 a la mañana y 15 a la noche** (corrección 2026-08-01; sublingual entra directo, no se pierde en el estómago). **La toma se filma con la cabeza derecha, la boca apenas abierta, el gotero adentro y cero gotas cayendo.**
- **Comercial:** plan **90 días** · garantía **60 días** ("si no lo notás, la plata vuelve"). **Precios NUNCA en el VO.**

### Zilvora — `/marcas`
Auriculares traductores IA (140 idiomas, tiempo real, 3-en-1). Registro **neutro LatAm**. Proyecto: `guiones/ZILVORA-PROYECTO.md`, 8-10 guiones.

### MimoPet
Saco-cama para gatos. Proyecto "mimo reno" (6 UGC b-roll con builder extendido: transiciones+SFX, clips 2-5s, fórmula winner, bookend producto). Ver memoria `mimopet-reno-broll`.

---

## 3. SKILLS — catálogo por función
Skills propias de edición (en `~/.claude/skills/`). Se **combinan**; invocar la que corresponda.

**Hechos / verdad de marca:** `/marcas` (fichas Mentra + Zilvora) — activos, dosis, packs, reglas de copy. NO inventar datos.

**Arco de guión:** `/estructura-guion-lalanne` — 6 bloques fijos (ver §5).

**Copy / ángulos / hooks:** `ugc-hook-generator` · `ugc-microsegmentacion` · `ugc-veo3-prompting`.

**Prompteo por formato (GENERAN prompts, NO editan):**
- `/prompteo (§avatar)` — bloques avatar imagen→video lip-sync (**105-112 fonemas** por bloque, header `[UGC, GENDER, AGE, ARGENTINIAN.]` sin comillas + Diálogo + Expresiones + ACCENT).
- `/prompteo (§dualcast)` — Q&A voz en off (no-lipsync) + avatar (perfect lipsync).
- `/prompteo (§3d)` — Nanobanana Pro (EN) + Veo 3.1 (EN, diálogo en ES), 3D sin texto, personaje recurrente, bloques 17-22 palabras.
- `/prompteo (§2d-crema)` — 2D animado color crema con texto en pantalla (ES), estética editorial médica.

**Edición (pipelines determinísticos ffmpeg):**
- `/edicion-aroll (§ruta)` — el ORDEN fijo one-shot: verificar/limpiar clips → concat+transición luz → b-roll por formato → subs+música. Playbook que consume las de abajo.
- `/edicion-aroll (§motor)` — spine talking-head o animado + b-roll + subs u7 (el CÓMO técnico; `build.py`, `subs.py`, `qa.py`).
- `/ugc-broll-ad` — VO sobre b-roll mudo (Poppins hook animado + body estático).
- `/edicion-aroll (§coreo)` — el DÓNDE/CUÁNDO del b-roll (coreografía Lalanne + 7 gatillos medidos; `broll_map.py`, `suggest_broll.py`).
- `/croma-pip` — quitar croma verde + componer PIP en esquina (colorkey blend 0, sim 0.14; SOLO a-roll completo).
- `/croma-pip (§doctor)` — doctor animado 3D en PIP esquina + fondos oscuridad/dorado + cronología "DÍA X".
- `/edicion-aroll (§transiciones)` — las DOS únicas: light-leak cálido 2.4x en cada corte + whip espejo. Nada de xfade ni flash.
- `/subtitulos-lumina` — subs blancos jerarquía-por-tamaño (estilo @lumen.caba).
- `/talking-head-recut` · `/trim-and-concat` · `/embedded-captions` — recut/trim/captions genéricos.
- `/video-use` · `/media-use` — edición libre por conversación.
- Familia **hyperframes** (`/hyperframes`, `-animation`, `-cli`, `-core`, `-creative`, `-keyframes`, `-media`, `-registry`) + `/motion-graphics` · `/faceless-explainer` · `/omni-animation` · `/slideshow` · `/music-to-video` — motion graphics / render.

**Análisis:** `/analizar-anuncio` (desglose para replicar; plano-a-plano + YOLO+optical flow) · `meta-ad-analyzer` (métricas Meta).

**Otras:** `/fonemas-rioplatense` (contar/transcribir fonemas) · `/leandro-knowledge-preferences` (cómo explicarle a Leandro) · `skill-creator`.

---

## 4. FORMATOS — catálogo (lista viva; mapear ACÁ antes de asumir que solo existen las skills)

> **Desde 2026-08-01 un creativo se identifica por BASE × DINÁMICA × ÁNGULO** (`TAXONOMIA-creativos.md` §7).
> La **DINÁMICA** (cómo avanza el discurso) es el eje que distingue dos UGC que se ven igual:
> `enumerativa · cronológica · Q&A · demostrativa · mono-tema · comparativa · confesional · despiece · convergencia`.
> **Ninguna renovación repite la tripleta de la anterior** — lo mide `variedad.py --registro`.

**Formatos nuevos pedidos en la auditoría 2026-08-01 (aún sin producir):**
- **MONO-ACTIVO** — un video **por activo** (Ginkgo · L Teanina · Hesperidina · Zinc · B12 ·
  Fosfatidilserina · Ácido Fólico). Todo el cuerpo explica **el proceso de ESE activo**, y remata
  con *"y esto, junto con los otros activos, ayuda a reducir el pitido"*. Puede ir animado.
  Molde en `/estructura-guion-lalanne` §4.
- **CRONOLÓGICA DEL PROBLEMA** — qué le pasa **semana a semana** al que quedó con pitido (4 semanas).
  Ojo: es la cronología **del problema**, no la del gotero.
- **DESPIECE** — cada ítem de un listicle ganador se convierte en **un creativo propio** con su hook
  y su público. *"Analizá bien estas 5 razones y le tirás por separado a cada una."*
Talking-head / a-roll:
- **Testimonial** (UGC, 1ª persona a cámara) · **Listicle** ("3 razones") · **VSL** (autoridad/emocional).
- **Autoridad / póster** — profesional a cámara (audiólogo, otorrino, doctor, dueño de negocio, preparador físico); en Mentra reno lleva **póster de fondo temático** y el presentador lo SEÑALA en un bloque.
- **Dualcast Q&A** — voz en off pregunta (no-lipsync) + avatar responde (perfect lipsync). Cadencia real del winner (~6 preguntas, no por bloque). Sin cortar pausas Q→A (`keep_internal`).
- **Reacción / stitch (WhatsApp)** — clip ajeno en PIP esquina + protagonista reacciona muda y responde full-frame. **Sin subs, sin música.**
- **Unboxing** · **POV** · **Founder** (fundador) · **Contra-escépticos** · **Villano de la noche** · **Timeline honesto** · **Reframe** (analogía).

B-roll / faceless:
- **VO sobre b-roll amplio** (cinemático / 3D cinematic / 3D digital / ugc iphone).
- **Faceless SIN VO** (ref VIDEO REFERENCIA 13: Inter ExtraBold Italic, jerarquía por tamaño, acumula, bloque compacto arriba 2/3, tercio inferior libre; build en `ren8/edit/build_faceless.py`). Un faceless igual es anuncio: el guión incluye lo visual (secuencia + texto en pantalla + música).
- **Faceless antes/después** (ref `ml5ref.mp4`): 3 fotos before B&N + píldoras de síntoma (una roja=villano) → after color + titular + píldoras de beneficio → producto contra el cielo; header MENTRA LABS + footer pill; sin VO.
- **Presentador/a sobre 3D** — avatar (a menudo croma verde) keyeado full-frame sobre b-roll 3D. Ver §9 croma.

Animado:
- **3D animado** (monstruo-villano / Pixar personajes / dramatización realista) — `/prompteo (§3d)`.
- **2D crema** con texto en pantalla — `/prompteo (§2d-crema)`.
- **Doctor animado PIP** (cronología 30 días) — `/croma-pip (§doctor)`.

---

## 5. ARCO DE GUIÓN — Lalanne (`/estructura-guion-lalanne`)
6 bloques fijos y obligatorios en orden:
1. **HOOK MIEDO** · 2. **DOLOR** · 3. **SEMILLA DE CONSECUENCIA** · 4. **PRODUCTO** · 5. **PRUEBA SOCIAL** · 6. **OFERTA + GARANTÍA**.
En la práctica los guiones tienen 6-9 bloques que mapean a este arco (HOOK → DOLOR → CAUSA/SEMILLA → MECANISMO/PRODUCTO → PRUEBA → OFERTA/CTA). En el **PDF de presentación** se etiqueta la estructura Lalanne bloque a bloque (ver §15).

---

## 6. COPY — reglas duras Mentra (aplican SIEMPRE)
- **Sin promesa de cura** → "acompaña / ayuda a reducir / afloja / pasa a segundo plano / vuelve a dormir".
- **Sin inglés** (salvo "podcast", "link", "pack", y "POV" cuando es el hook nativo).
- **Sin precios en el VO** (solo "60 días de garantía", "90 de plan", "la plata vuelve").
- **Dolor por imposibilidades**, NO por vergüenza (lo que ya no puede hacer / lo que la pareja ya no disfruta).
- **Prueba** por mecanismo / fisiología / colectivo vago / autoridad / **primera persona propia** — NUNCA anécdota falsa con nombre+métrica.
- **Sin oraciones-fórmula repetidas** entre guiones de un lote: cada dato con otra construcción.
- **Registro rioplatense REAL** (no neutro): NUNCA verbo "zumbar/zumban"; evitar palabras que "no se usan acá" ("agotadas", etc.). Lista viva de reemplazos en memoria `copy-registro-rioplatense`.
- **Se dice "el pitido" / "el zumbido en el oído", NO "el tinnitus"** en HOOK y DOLOR (2026-08-01): *"le pregunto a la gente lo del tinnitus y no entiende nada"*. "Tinnitus" recién en mecanismo/autoridad. El sustantivo *zumbido* está permitido y recomendado.
- **Otros reemplazos obligatorios:** "dormir de un tirón" → **"dormir enseguida / rápido"** (cambia la promesa) · "corta de raíz" → **"va derecho al lugar" / "no lo tapa"** (suena a cura) · "son dos gotas" → **"quince a la mañana y quince a la noche"**.
- **Explicar SIEMPRE fácil** — traducir el mecanismo a lenguaje cotidiano (los nombres de activos sí van).
- **L Teanina sin guion** · **corchetes de header sin comillas** (`[UGC, MALE, 45, ARGENTINIAN.]`).

---

## 7. HOOKS META — 10 arquetipos (una renovación = 1 hook por creativo para buscar señales/públicos nuevos)
1. Estafa · 2. Inversión · 3. Uso incorrecto · 4. ¿Por qué nadie me dijo? · 5. Alusión directa (segmentación por problema) · 6. Dame tiempo · 7. POV odias X · 8. Fundador · 9. Emocional (declaración fuerte) · 10. Advertencia. Detalle en memoria `hooks-meta-ads-10`. Regla nueva: **hooks ≤10 palabras** (la 1ª oración del guión).

**Dos familias (2026-08-01):** **HOOK MIEDO** (la de siempre) y **HOOK RESULTADO** — el hook dice
el **resultado ideal ya conseguido** (*"Mirá cómo se me achicó el zumbido"*), sin promesa de cura.
En una tanda entran las dos. **Banco de hooks validados + escalera de edad (50·55·60·65+) en
`guiones/banco-hooks-validados.md`.**

---

## 8. PROMPTEO POR FORMATO — reglas transversales
- **Prompt de imagen/avatar cierra en `no ui.`** (+ `no text.` cuando corresponda, para que el motor no dibuje interfaz/HUD).
- **Avatar (imagen) NUNCA lleva "Gotero MentraLabs en mano"** — Leandro agrega el producto después.
- **Texto de imagen SIEMPRE en español** + orden literal "texto solo en español, nunca traducir al inglés"; si el cartel lleva texto, quitar el `no text.`
- **Todo b-roll generado nombra movimiento de cámara** (suave o dinámico), NUNCA fija.
- **Cada b-roll = micro-evento único e irrepetible** (acción con remate), no un estado/vibe genérico. Test: si la acción se copia a otro clip, no sirve.
- **Header avatar:** `[UGC, MALE/FEMALE, EDAD, ARGENTINIAN.]` sin comillas · Diálogo · Expresiones · ACCENT ("Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.").
- **Fonemas:** 105-112 por bloque avatar (sumando ambas voces en dualcast); verificar con `/fonemas-rioplatense`.

---

## 9. PIPELINE DE EDICIÓN (determinístico, ffmpeg)

> ⚡ **La secuencia ejecutable de punta a punta vive en `RUNBOOK-EDITAR-ADN.md`** (los 8 pasos con
> comandos literales y las trampas inline). Esta sección explica el PORQUÉ; el runbook, el CÓMO.

### 9.1 Transcripción
`video-use/helpers/transcribe_batch.py "." --edit-dir edit --language es` (Whisper local, small). Genera `edit/transcripts/<stem>.json` con words. Correr desde la carpeta de a-roll (o pasar `"a-roll"`).

### 9.2 build.py (`/edicion-aroll (§motor)`) — dos tipos
Lee `edit/job.json` → emite `av_nosubs.mp4` + `timeline.json`.
- **type "aroll"** (talking-head spine): ordena takes por guión; **trim de silencios/respiros AUTOMÁTICO** con VAD (`speech_bounds`: fuerte+armónico=habla, respiro=broadband/alta-flatness → excluido). **160 ms de handle** antes de la 1ª palabra audible y después de la última (`PAD=0.16`). Pausas internas > `GAP=0.28` se cortan (audio+video); `KEEP_EDGE≈0.09` de silencio queda dentro de cada corte. `strange_sounds` saca clicks/bumps/pops (loud+broadband+no cerca de palabra). `clean_end` capea la cola antes de un corte brusco / fade-dissolve.
  - **`start` por take:** salta el head hasta ese tiempo original (para recortar N ms o una oración repetida). **`tail` por take:** protege números que Whisper corta temprano. **`keep_internal`:** dualcast, no corta la pausa Q→A.
  - **B-roll inserts:** `broll` (mapa nombre→archivo, resuelto recursivo en el banco) + `inserts` (por take: `(offset_original, dur, indice)`); snap a inicio de oración/coma; corta ~0.3-0.4s antes de la keyword.
- **type "animated"**: concatena clips (scene-trim) [+ VO swap opcional] + música.
- **Música:** bed bajo la voz (voz normalizada a −14 LUFS con loudnorm; bed a `music_lufs`, típico **−31** a-roll / **−37** LUFS de referencia Mentra). Catálogo `MUSIC/_CATALOGO.md` por mood; el volumen crudo NO es comparable entre canciones (usar LUFS).
- ⛔ **Transiciones (`transitions`): RETIRADO — va `false` siempre** (2026-08-23). El build entrega cortes secos y la transición la ponen `fx_pass --every 1` (luz) o `whip_espejo.py`. `build.py` corta si el job trae `transitions`, salvo `"transiciones_legacy": true` (re-render de una pieza ya entregada con xfade). De paso mueren el truncado silencioso del xfade, el choque con los inserts y el corrimiento de subtítulos.

### 9.3 Croma
- **Matte (ML):** `npx hyperframes remove-background <in> -o <out>.mov` → ProRes qtrle con alpha (~3 min/min de video). Silueta limpia; puede dejar **spill verde en el pelo**.
- **Colorkey/chromakey (`/croma-pip`):** `colorkey=0xVERDE:sim:0.00` (**blend SIEMPRE 0**), sim arranca en 0.14. Si el verde es disparejo entre esquinas → usar `chromakey` (YUV). SOLO modo a-roll completo (spine → una pasada).
- **Despill:** para matar el halo verde del pelo manteniendo la silueta, clampear el verde a `max(r,b)` con `geq` sobre el matte rgba.
- **Composición:** avatar en fondo verde NO va como a-roll full (se ve el verde). Dos modos: (a) **PIP esquina** ~480px sobre b-roll full; (b) **keyeado full-frame** sobre b-roll 3D ("presentador/a sobre 3D"). Orden de capas fix: dibujar PIP primero, a-roll FULL encima (el full siempre tapa el PIP → nunca duplicado).

### 9.4 Formato "casa croma" (usado en R19-domingo f1-f3)
Fondo b-roll full (que **rota cada 2-4s, SIN repetir clip** — subdividir cada ventana de take en 2-3 clips) + a-roll FULL en respiros + croma PIP esquina + karaokebold + cartel garantía Lumina + flecha + apertura + light-leak. Primeros ≥8.5s en croma.

---

## 10. B-ROLL

### Reglas de inserción (7 gatillos, derivado de 13+ ads reales — `/edicion-aroll (§coreo)`)
> **REGLA MADRE:** el b-roll entra en el instante en que la voz nombra algo que se puede VER, y muestra exactamente eso. Cuando vuelve a lo interno/opinión, vuelve la cara.
1. Objeto/producto/feature nombrado → cutaway de ESE objeto. 2. Demostración/"mirá" → b-roll de la demo. 3. **Mecanismo/proceso interno/anatomía → 3D/clínico** (`digital representation`). 4. Dato/número → visual que lo grafica. 5. Síntoma/estado → escena. 6. Resultado/after → b-roll del after. 7. Producto/marca/CTA → frasco/pack.
- **Regla dura confirmada:** el **ÚLTIMO b-roll = producto** (12/13); el producto aparece en la oración que nombra la marca.
- **Regla dura nueva:** SIEMPRE b-roll de apoyo en las **explicaciones biológicas/técnicas** (el gatillo #3 elevado a obligatorio). Si el guión explica el mecanismo, hay insert sí o sí.
- **Cuándo entra el gotero:** el b-roll del gotero/producto va **en la palabra "gotero/gotas/Mentra"** exacta (chequear todos los videos).
- **Tiempo:** cutaway 1.5-3s (60%); visual nuevo cada ~2-3s; anticipar 0.3-0.4s; holds solo producto/beat emocional (3-8s). A-roll spine: no más de ~2 b-roll seguidos sin volver a la cara, 40-60% b-roll. Full-b-roll VO: ~100%.
- **Ratio:** ~70% a-roll / 30% b-roll (~5-6 inserts). La transición rápida de luz (2.4x) va en **cada** corte (el «1 cada 2» era de cuando el xfade cubría la otra mitad).
- **3 modos:** a-roll spine+cutaways · full-b-roll VO · testimonial (a-roll largo).
- **Clip 3s + word timing:** Veo 3.1 genera ~8s (≈20 pal de VO); encadenar por último frame; `ceil(seg/8)` prompts. El "3s" es el insert en la edición.
- **Herramientas:** `broll_map.py` (mide a-roll/b-roll de un ad editado) · `suggest_broll.py` (PROPONE ventanas desde el transcript) — correr SIEMPRE antes de colocar b-roll.

### Banco Mentra — `MENTRALABS B-ROLL/`
- 6 carpetas temáticas madre (`1_PROBLEMA`, `2_MECANISMO`, `3_INGREDIENTES`, `4_PRODUCTO`, `5_BIENESTAR`, `6_OTROS`) con sub-subcarpetas: PITIDO, INSOMNIO_NOCHE, SINTOMAS_NIEBLA_FATIGA, AISLAMIENTO_SOCIAL, MEDICO_ABANDONO, OIDO_MICROCIRCULACION, MICROCIRCULACION_SANGRE, CEREBRO, NEURONAS_NERVIO_VIAJAN, CIENCIA_ESTUDIOS, INGREDIENTES_ACTIVOS, PASTILLAS_GENERICAS, PRODUCTO_FRASCO, UNBOXING, BIENESTAR_ALIVIO, OTROS_NO_TINNITUS + `_EXCLUSIVOS/rN-` bespoke. ~448 clips. Los builds resuelven por **basename recursivo**.
- **Ledger `_ledger.py`** (registra qué clips usó cada video para NO repetir): `pick(folder, n, video, renovation, max_por_reno)` elige los **menos usados globalmente** y reserva; `check()` valida sin registrar; `record()`+`save()` persisten; `python _ledger.py` = recuento. `MAX_POR_RENO=2` (usar `max_por_reno=1` para cero repeticiones en la reno). **Todo b-roll a medida de un video se copia también al banco** (subcarpeta `rN-` + ledger).

---

## 11. SUBTÍTULOS
- **u7 (`/edicion-aroll (§motor)` subs.py, "siempre on"):** Poppins Bold, blanco + contorno negro (BorderStyle 1, Outline 4), Alignment 2, tercio inferior. Sombra difusa = capa negra blureada aparte (`\bord3\blur8\1a&H30&`), NO el `\4` de ASS. Chunks ≤3 palabras. Listas → "1) …". **Estándar u7: fs 134 (sub:134+subw:1400) + MarginV 470** (más arriba); karaoke naranja `&H0080FF`.
- **karaokebold (aka "karaoke fondo"):** render propio PIL (`scratchpad/karaokebold.py`), NO subs.py. Caja de color detrás de la palabra pronunciada (NO colorea la letra), **padding igual arriba/abajo**, misma altura/posición en toda palabra, texto blanco+contorno negro SIEMPRE (también en la activa), tamaño FIJO. Modo **single-line** (agrupa por ancho útil W−2·side_pad; f2 side_pad=100). Colores: naranja `(255,94,0)`, azul `(45,115,240)`, violeta `(150,60,225)`. Modo **estático** (`karaoke=False`) = "subs normales" (blanco, sin caja). fs típico 70 (reno R19) o 134; cy≈1150 (baja 60-80px pidiendo cy 1210-1230).
- **Regla caption (fix):** un cierre de oración (`. ? !`) SIEMPRE cierra su caption — ese final se lee solo y la próxima oración arranca fresca. El chequeo va sobre `cur[-1]` DESPUÉS de la rama de corte-por-ancho (si no, el final quedaba pegado al inicio de la próxima).
- **Karaoke ~1/3 del lote** (resto estáticos). Palabra pronunciada en amarillo/naranja (`karaoke:true`). Hook distinguido va **estático** (sin scale-pop; `hook_anim:true` para revertir).
- **FIX dict ANTES del build** (Whisper falla en ingredientes/marca): "Ginkgo, L Teanina, Vitamina B12, Hesperidina, Mentra". subs.py/karaokebold leen `timeline.json["words"]`, NO los transcripts → patchear el timeline antes de renderizar. Casing: subs baja a minúscula → doble-mayúscula ("L-Teanina") necesita entrada en fix con key minúscula. **"L Teanina" — Whisper la parte** como `LT`+`anina` o `L`+`.T.`+`Anina` → reconstruir. **Siempre QA post-subs** (eleteanina→L-Teanina, mentralapse→Mentra Labs, "anina" suelto = L Teanina rota).
- **`/subtitulos-lumina`:** subs blancos jerarquía-por-tamaño (@lumen.caba); 2 modos seco/animado.

---

## 12. TRANSICIONES + SFX + APERTURA (`/edicion-aroll (§transiciones)`)
- ⛔ **SÓLO DOS TRANSICIONES** (Leandro, 2026-08-23): **(1) la RÁPIDA DE LUZ** — light-leak cálido (destello rosa→naranja→dorado, modo **screen** RGB) a **1,8×, en TODOS los cortes** (`fx_pass --every 1`, después de subs) — y **(2) el WHIP ESPEJO** (`whip_espejo.py`, antes de subs, como **acento** en los giros narrativos). El corte del build va **seco** (`"transitions": false`; `build.py` corta si no). **RETIRADO** todo `xfade` (slideleft/slideright/dissolve/smoothdown/smoothup/horzopen/circleopen/circleclose) y el flash, que ya estaba prohibido. Las dos **no se apilan**: el corte con whip sale de la luz con `--salvo` y va mudo.
- **SFX** (`SONIDOS/`: Fast Whoosh 10, Whoosh Large, Bell 2, Ding, clicks): **Fast Whoosh en la apertura** desde frame 0 + **Bell 2 en el remate de la 1ª frase (hook)** + **Whoosh en cada entrada de b-roll / transición de luz**. Mux de audio (adelay+amix) sin re-render de video.
- **Apertura (2026-08-11):** todo creativo abre con **zoom-out desde el 160 % del ENCUADRE FINAL,
  ease-out de 0,20 s (6 cuadros)** + Fast Whoosh desde el frame 0. **Lo hace `escala_pass.py`**, no
  `fx_pass.py` — y por eso `fx_pass.py` se corre con **`--zoom 1.0`** o se duplica. Ver §12.bis.
  *(Lo viejo era 1,2×→1,0× en 4 cuadros dentro de fx_pass, anclado en la esquina y escalando el
  subtítulo. Memoria `apertura-zoom-whoosh`.)*

---

## 12.bis ESTILO **ENCUADRE-ACTIVO** (`escala_pass.py`, entre build y subs)

**El a-roll nunca está quieto**: la escala trabaja todo el tiempo, anclada en la cara, y sostiene
la atención sin depender de cortes ni de b-roll. Nombrado por Leandro el 2026-08-10 sobre el reel
`editorial/o1`, que quedó de **pieza patrón**: `FINAL CLAUDE/S1-Dom-Educacion-encuadre-activo.mp4`.

```bash
python escala_pass.py "<proyecto>" --base 1.32 --aplicar   # el resto ya es default
python <skills>/edicion-aroll/subs.py <proyecto>/edit/job.json
python <skills>/edicion-aroll/scripts/fx_pass.py final.mp4 final_fx.mp4 \
       --cuts-from-timeline timeline.json --every 2 --zoom 1.0
```

- **Encuadre**: el talking-head del motor viene ancho (cara al **14,8 %** del alto contra **20-23 %**
  de los reels que retienen). Ancla **en la cara** (Haar, mediana), ojos al 35 %. **El techo lo pone
  el prop más bajo que tiene que quedar en cuadro** — mirar la tira 1,00/1,20/1,32/1,45 antes de fijar.
- **Por clip**: **1×punch + zoom-out** (2026-08-11; antes dos) · **3×punch** sólo con tres ítems de 1-2 palabras y span ≥1 s ·
  o el **estándar** (deriva pura alternando in/out por clip).
- **Deriva ±4 pp cada 3 s**, con techo (`--techo`, 10 % sobre la base). ⚠ **La tasa se elige contra
  el largo de la COLA**, no sola.
- **El golpe NUNCA cae sobre lo que la frase NIEGA** ni sobre un modal.
- **Geometría sub-píxel** (`scale` fijo → `perspective` → `scale`) + **denoise temporal**: sin eso la
  deriva lenta tiembla y centellea.

Memorias: `estilo-encuadre-activo`, `encuadre-y-progresion-de-escala`, `keyframe-sigue-la-palabra`,
`un-recurso-por-vez`, `apertura-zoom-whoosh`.

---

## 13. CONVENCIONES

### Naming de finales (`formato_referencia_publico`, CORTO, sin "mentra")
`<formato>_r19<día><N>_<publico>.mp4` — día: **c**=miércoles, **j**=jueves, **s**=sábado, **d**=domingo; N=nº de creativo; publico=avatar/vínculo corto. Ej.: `dualcast_r19j1_mujer52` · `emocional_r19d3_hombre60` · `estafa_r19s1_esposa52` · `faceless_r19c3_apagon`. Exportar a `Downloads/FINAL CLAUDE/` + copia en la carpeta del proyecto.

### Capas re-renderizables
config → prebase `av_nosubs` → subs → final. **NO borrar el prebase** para cambiar subs. Ledger de b-roll para no repetir. Ver `zilvora-proyecto-capas`, `mentra-broll-ledger`.

### Auditoría y correcciones
- Toda **corrección de corte** (tail/head) se registra en `_auditoria-cortes/correcciones-cortes.json` (auditar patrones, bajar tasa).
- **TODA corrección (de cualquier tipo) va a la memoria central de EdicionClaude**, NUNCA suelta en la carpeta del proyecto puntual.

---

## 14. TOOLING (scripts Python propios)
- `analizar-anuncio/scripts/extract.py` — desglose offline (ffmpeg+Whisper) → `analisis/<stem>/INFORME.md` con "QUÉ ROBAR".
- `analizar-anuncio/scripts/shot_analysis.py` — encuadre/altura/movimiento/composición (YOLO+optical flow). **OJO:** miente con PIPs/composites → verificar frame a frame los primeros 20s.
- `edicion-aroll/scripts/broll_map.py` — mide a-roll/b-roll de un ad editado (cara+histograma).
- `edicion-aroll/scripts/suggest_broll.py` — PROPONE ventanas de b-roll desde el transcript.
- `trim_vad.py` (raíz) — trim de silencios VAD (compartido por los builds lN). **SIEMPRE VAD**, nunca `silencedetect` crudo.
- `fonts-tools/font_match.py` — identifica la fuente más parecida offline (vs `fonts/` + `fonts-tools/gfonts/`; a ojo falla). `fetch_gfonts.py` baja Google Fonts.
- `MENTRALABS B-ROLL/_ledger.py` — ledger de b-roll (ver §10).
- **Builds de reno (scratchpad, reutilizables por tanda):** `build_domingo_croma.py` (formato casa croma + karaokebold + cartel + apertura + leak + SFX) · `build_sabado.py` / `build_aroll35.py` / `f5f6_aroll.py` (a-roll + b-roll ligero, color/karaoke por creativo, mecanismo del banco) · `build_f9_keyed.py` (presentadora keyeada sobre 3D + despill) · `f4_build.py` (reacción/stitch PIP) · `f10_build.py` (dualcast) · `karaokebold.py` (motor de subs) · `make_<dia>_pdf.py` (PDF de presentación) · `spines_*.py` (spines).
- **Fonts:** `fonts/` — Gotham completo, Helvetica, Inter/Montserrat variables, Fjalla One, Bootzy, Metropolis/Trueno; `fonts.css` con @font-face en la raíz. Cartel "texto en pantalla" (caja blanca redondeada/letra negra) fuente **140**.

---

## 15. RENOVACIONES R19 (workflow)
Tanda R19 = 1 público por día (miércoles→domingo), **9-10 creativos por día, 9 avatares distintos** por público (brief en `MENTRA_INFO_EDITOR_R19_v1.md`). Públicos: Mié = general · Jue = mujeres 45-55 perimenopausia · Vie = jóvenes 30-45 tinnitus temprano · **Sáb = parejas/cónyuges (sufren desde afuera)** · **Dom = tinnitus post-COVID**.
- **Diversificación matriz:** recombinar HOOK + CUERPO/CTA + FORMATO como módulos; los del MISMO formato no comparten nada, reuso solo cross-formato. Cada hook/cuerpo ×2 en formatos distintos.
- **1 hook Meta por creativo** (§7) para aislar señales nuevas.
- **Winners:** el hook NO separa ganador de perdedor, el **CUERPO sí** (retención): foco en Ginkgo/microcirculación fácil, NUNCA enumerar 7 activos, b-roll animado = picos de retención (`analisis/INFORME-WINNERS-REFERENCIA-GUIONES.md`).
- **Análisis de referencias:** lo PRIMERO es el **plano-a-plano** (qué encuadre cuenta cada frase); transiciones/estilo secundarios. Corpus: 9 referencias competencia (5 MenLab AR + 4 VSL ingleses) en `analisis/` + réplicas en `guiones/`.
- **PDF de presentación** (reportlab, `make_<dia>_pdf.py`): título + subtítulo (público + puente de mecanismo) + tabla de composición (# / Archivo.mp4 / Formato / Avatar / Subs) + **card por creativo** con nombre de archivo + estilo de subs + **estructura Lalanne etiquetada bloque a bloque** + diálogo. Salida `R19-<DIA>-guiones.pdf`. **SIEMPRE incluir estructuras.**
- **Guiones vivos** en `guiones/`: `mentra-r19-sabado-10hooks.md`, `mentra-replicas-f3-f9-bloques.md` (domingo), `mentra-r19-sabado-brolls.md` / `mentra-domingo-brolls.md` (prompts de b-roll), Zilvora g1-g10, etc.

---

## 16. MCP codebase-memory (grafo de código)
Instalado (`~/.claude/.mcp.json`). Indexa el código `.py` en un grafo (tree-sitter) para "quién llama a qué" con pocos tokens. Proyecto indexado: `C-Users-user-Downloads-EdicionClaude`. **Preferir sus tools a Grep/Read** para preguntas estructurales (`search_code`, `search_graph`, `query_graph`, `trace_path`, `get_architecture`, `get_code_snippet`). Reindexar tras cambios grandes: `index_repository {repo_path, mode:"full"}`. UI grafo 3D en puerto **9749**. Sirve para los `.py`; los `.md`, videos y assets no son código.

---

## 17. AUTO-MEMORIA
`~/.claude/projects/C--Users-user-Downloads-EdicionClaude/memory/` — un archivo por hecho con frontmatter (`user` / `feedback` / `project` / `reference`), enlazados con `[[slug]]`. **`MEMORY.md` = índice** (una línea por memoria, se carga cada sesión). Leerla SIEMPRE — es el detalle vivo (proyectos, correcciones, decisiones). Antes de guardar: chequear si ya existe una memoria que lo cubra (actualizar, no duplicar). Toda corrección va acá, centralizada. Este `SISTEMA.md` es el mapa exhaustivo; la memoria es el estado vivo y manda ante conflicto.
