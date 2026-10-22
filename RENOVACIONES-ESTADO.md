# Trabajo en curso (renovaciones)

> Extraído de `CLAUDE.md` el 2026-09-12 para mantenerlo bajo el límite de 150k chars.
> Es la continuación directa de CLAUDE.md; las reglas duras y el protocolo siguen allá.

- ⭐ **R58 · RENOVADA 5 — DÍA: LAS 7 ENTREGADAS · NOCHE: 1 de 7** (2026-09-11/12): doc
  `Downloads/R58.md` (formato gemini-code, traducido con `doc_a_guion_r58.py` → `r58-dia.md`) ·
  clips en `Downloads/R58/mañana-dia/adN` (día) y `Downloads/R58/ad1N` (noche) · entregables en
  `Downloads/R58/_FINAL/R58-D<n>.mp4` y `R58-N1.mp4`. Runner `edit_r58.sh` (build → `make_piece`
  split → subs), **sin luz**. Estructura = R56/R57: **hook propio de 2 bloques + cuerpo y CTA
  compartidos** (B3-B12 textuales), con el bloque de las tres causas ya **sin** «Se resuelve
  atacando las tres…».
  ⚠ **Llegó sólo la familia DÍA**: de la noche está **N1** y **N2-N7 sin clips**. Las 7 del día
  están copiadas a `FINAL CLAUDE/`; **la N1 todavía no**.
  **Formato fijado por Leandro (11-09):** subs del cuerpo **justo en la costura del split, `mv 965`**
  (el hook y el CTA, a cuadro completo, usan `mv_hook`) · **silueta 0,7** (más contraste que el 0,45
  de R56/R57) · **música −36** y distinta por pieza · **colas 0,05** en los takes internos.
  ⛔ **El split arranca SIEMPRE en el bloque «Un problema que tiene…»**, no después del primer hook:
  los DOS bloques de hook van a cuadro completo. `make_piece_r56` fijaba `BODY0` tras B1 y metía el
  B2 adentro del split — lo corrige **`make_piece_r58.py`**, que busca el take por su texto; aplica a
  R56/R57 si se re-renderizan.
  **D6 = split con pizarrón** reusado de R56, y ⛔ **su orden NO es por timestamp sino narrativo**
  (oído→flechas→cruz→nervio→ginkgo→siete→gotero = índices `[6,0,1,5,3,2,4]`): se averigua mirando el
  frame de cada uno. Cards de comentario en D3 (TikTok) y D6 (Instagram), con `mv_hook` bajo y
  `--lateral` para abrir banda.
  ⛔ **Las dos trampas del runner — las dos ya conocidas y las dos rotas igual:** (1) el runner nuevo
  se saltó **`normalizar_ancla`** y el relleno post-«Corte» se coló (el hook de D6 decía «Corte»
  audible) — *«nombra Corte, eso no debe ir, YA LO SABES Y FALLASTE»*: va **siempre** entre
  transcribir y `armar_job`, y un runner nuevo **se copia del que ya lo tiene**; (2) **mover un clip
  exige borrar su transcript**, porque `armar_job` mapea por transcript y no por mp4 — el hook
  quemado de D6 siguió entrando desde `_descartado` y el build no falla, usa el nombre viejo.
  ⚠ Un clip de D6 traía **subtítulo en inglés QUEMADO** en la fuente: se regenera, no se tapa.
  ⭐ **Campos de job nuevos y reusables:** `tight_head` + `head_pad` (arranca ~50 ms antes de la 1ª
  palabra y corta el click que el VAD contaba como voz) · `keep_commas` (conserva la coma de las
  enumeraciones) · `karaoke` + `karaoke_color` sobre `montserrat2` · **insert de b-roll en el HOOK**
  full-screen sobre el `av_nosubs` (⚠ desplazar el PTS del overlay o el clip sale congelado).
  ⛔ **La noche va con `fin_por_guion` + tail chico por take**: el corte lo fija la última palabra del
  guión, no el VAD. Los **bloques sentence-final enfáticos traen un «Corte»/ad-lib que Whisper NO
  transcribe** y que contamina el fin de señal —en N1: «explico» acaba 6,52 y el burst está en
  6,80—, así que el tail se afina a **0,04-0,06** mirando la envolvente del clip fuente. N1 quedó
  **0 muerde · 0 chasquidos · 11 limpios**. ⛔ Y el **hook de N1 se ADOPTÓ**: los clips decían otro
  hook (coherente), `anclar_bloques` los rechazaba por similitud y por eso no truncaba el «Corte» —
  se actualizó `r58-noche.md` al texto hablado y recién ahí las anclas cortaron.
  Memoria `r58-dia-split-y-trampas-runner`.
- ⭐ **R57 NOCHE · MARTES / RENOVADA 4 — LAS 7 ENTREGADAS** (2026-09-11): es el redux NOCHE de R56 —
  se **reusa el cuerpo+CTA de R56 NOCHE tal cual** (ya viene en pantalla dividida) y se **reemplaza
  ÚNICAMENTE el hook** de cada pieza. Reusar el cuerpo **evita re-transcribirlo**: cada
  `Downloads/R57noche/adN` = los clips del cuerpo de `r56/noche/adN` (re-mapeados por `armar_job`)
  **+** el hook nuevo; guión `r57-noche.md` (B1/B2 hook nuevo · B3-B12 cuerpo compartido). Los
  transcripts del cuerpo **se copian** de `r56/noche/adN/edit/transcripts` y `transcribir.py` sólo
  hace los hooks. Entregables `R57noche/_FINAL/R57N-1..7.mp4`, copiados a `FINAL CLAUDE/`.
  **Los canales extra por pieza:** subs **siempre `montserrat2`** (`mv 890` sobre la costura,
  `mv_hook` bajo en el hook) · **card de comentario en #6** · **cartel-caja negro/rojo en #1/#2/#7**
  (los talking-head pelados) · **imagen chica 1:1 en el hook de #5**. Música **−32 LUFS** (~18 dB de
  separación), re-mezclada sin rebuild; #7 con Retro Techno por pedido.
  ⛔ **El estilo caja (negro/rojo) es el TEXTO EN PANTALLA DE ARRIBA, NO los subtítulos** — la
  confusión costó dos rebuilds: la imagen de referencia era el cartel, y *«los subtítulos son los de
  siempre montserrat»*.
  ⛔ **`subs.py` baja con `mv_hook` SÓLO el primer take del hook**: con hook de 2 bloques + card, el
  B2 quedaba a `mv 890` y la card lo tapaba. Fix: **extender `timeline.takes[0].out1` hasta el inicio
  del cuerpo** antes de subs.
  ⚠ `normalizar_ancla` también se saltó acá una vez y el relleno se coló en n2. ⚠ Al consolidar en
  `FINAL CLAUDE/` el glob se comió los `_lite` — filtrarlos. ⚠ `cuerpo3_bottom.mp4` vive en el
  scratchpad y **se limpia solo**: hay que recrearlo desde `ren4/_cuerpo-abajo/`.
  Memoria `r57-noche-reuse-r56-cuerpo`.
- ⭐ **R57 · RENOVADA 3 · DÍA/MAÑANA — LAS 7 ENTREGADAS** (2026-09-10): doc
  `Downloads/gemini-code-1789010616208.md` (traducido con `doc_a_guion_r57.py` → `r57-dia.md`) ·
  clips `Downloads/R57/adN` · entregables `R57/_FINAL/R57-D<n>.mp4`, copiados a `FINAL CLAUDE/`.
  ⛔ **Es R56 redux, NO el workflow de cuerpo compartido**: el doc dice «cuerpo+CTA compartido por
  las 7» y eso es el TEXTO — **cada `adN` es un a-roll completo propio, con su avatar**.
  **Diseño definitivo (Leandro, 10-09), en `make_piece_r57.py`:** el split **arranca en el bloque
  «Un problema…»** (el hook y el bloque de transición van full-screen) y ⛔ **el CTA no va
  full-screen: lleva cutaways de b-roll de PRODUCTO cada ~2,25 s**, cayendo en la palabra, con tres
  clips de etiqueta verificada por frame; los subs se queman encima.
  **El «cuerpo+cta3» es `Downloads/cuerpo3/cuerpo3-2.mp4`** — ⚠ **no es un talking-head: es el b-roll
  MONTAGE de la renovada 3** (situación→cabeza eléctrica→ginkgo→alivio→gotero), pre-cropeado a bottom
  1080×1080. ⚠ Trae al final una toma de gotero con **lengua afuera** (contra la regla #5): es
  material curado por Leandro y va tal cual.
  ⛔ **Música `music_lufs −45`, no −27** (*«¿no tenés en cuenta una diferencia de LUFS entre a-roll y
  música?»*): el runner heredaba el −27 de R56, que deja **~13 dB** de separación contra los 27-35
  que pide `qa_audio`. Se re-renderizaron las 6. **`qa_audio.py` se corre SIEMPRE antes de entregar
  una tanda de split — el nivel de música no lo ve ningún frame.** ⚠ En R57 NOCHE, un día después,
  Leandro pidió subirla a −32: *«se escucha demasiado bajito, casi inaudible»*.
  ⚠ **R57-6 es distinta**: split con **pizarrón faceless** abajo (p1..p7 concatenados), y su a-roll
  vive en `R57/ad6/a-roll talking-head arriba/` (ése es el proyecto, no `ad6`).
  ⚠ Cerró 7/7 con clips que llegaron después (D2 su CTA · D3 su B10 · D4 su B4), y **D3 y ad1 traían
  duplicados** que tapaban faltantes. Varias piezas dan **cola cero** en 2-3 takes; no se corrió
  `qa_cortes`. Música distinta por pieza; D3 (dualcast) va con `keep_internal`.
  Memoria `r57-dia-split-cuerpo3`.
- ⭐ **R56 · DÍA + NOCHE, 14 PIEZAS — CERRADA 14/14** (2026-09-06, cerrada el 08-09): clips en
  `Downloads/r56/dia-mañana/ad1..7` y `r56/noche/ad1..7` · doc
  `Downloads/gemini-code-1788833330011.md` (traducido con `doc_a_guion_r56.py`). ⚠ **`r56/_FINAL/`
  está vacío**: los entregables ya se limpiaron del disco.
  ⛔ **Es la tanda donde el CUERPO ENTERO VA EN PANTALLA DIVIDIDA** (talking-head arriba + b-roll
  abajo), con el molde de R55: costura difuminada 130 px, bottom en y=840, subs `montserrat2` a
  `mv 890` sobre la costura. **ad1-5 y ad7 llevan `cuerpo3` abajo** (el montage de mecanismo de R55
  reno mañana, por eso cada pieza muestra un momento distinto y está bien); **ad6 lleva PIZARRÓN**
  (los faceless mudos de 8 s concatenados).
  ⛔ **El doc gemini-code NO es formato casa** y `guion_desde_doc_bloques.py` no lo parsea. ⛔ **La
  música de `MUSIC/monton` necesita el path completo parcheado en `job['music']`** o el build muere.
  ⛔ **Shipeó con la música FUERTE**: el runner pisaba el `music_lufs −45` con **−27** (~13 dB de
  separación) y **nunca se corrió `qa_audio`**. Se descubrió recién en R57. Si se re-entrega,
  re-renderizar a −45 y verificar.
  ⛔ **Un bloque de cuerpo COMPARTIDO no se desambigua por diálogo — se desambigua por CARA/OUTFIT**:
  dos clips del mismo bloque y el mismo género (D4 y N4) tienen texto idéntico y el mapeo 1-a-1 los
  asignó cruzados; se resolvió mirando el frame.
  ⛔ **Un duplicado tapa un faltante**: N3 llegó con dos clips idénticos del cortisol y sin el bloque
  de la vía — decía cortisol dos veces y el audit 1-a-1 la daba «completa». Las señales son el
  **score bajo en el mapeo** (0,33) y un **par de clips con similitud >0,90**.
  ⭐ **De acá salen tres cosas que quedaron en el sistema:** el campo **`mv_hook`** (si el sub del
  hook o del CTA tapa la cabeza, baja al pecho — el split manda el sub a la costura, pero ahí el
  cuadro es completo) · el **karaoke naranja como OVERRIDE de job sobre `montserrat2`**, nunca como
  cambio de estilo (2 piezas por tanda) · y la **card de comentario en pieza split**, que obliga a
  bajar antes los subs del hook.
  ⚠ **Copy:** el clip generado de D3 agregó «Es tinnitus» en el hook — se regenera el clip, no se
  arregla en subs, y **el hook regenerado REEMPLAZA** (el viejo se saca a `_viejo/` antes).
  Memoria `r56-split-cuerpo3-y-doc-gemini`.
- ⭐ **R55 · MARTES · DOS RENOVADAS (3 y 4), 14 PIEZAS — 13 EDITADAS ACÁ** (2026-09-03/06): guiones
  `Downloads/R55_GUIONES.md` + producción `R55_PRODUCCION.md`. Cada renovada = **un cuerpo + CTA fijo
  y 7 primeros fragmentos (hook + giro)** que se montan encima sin tocar el cuerpo — **es el molde
  que después repiten R56, R57 y R58**. **Renovada 3** en `Downloads/R55/adN`: las 6 de
  `R55/_RECORTES/` (R3-b · R3-c · R3-d · R3-5 · R3-7 · R3-8) — **el ad1 es el edit MANUAL de
  Leandro** (`r55-1.mp4`), que es la referencia que se replicó. **Renovada 4** en
  `Downloads/ren4/adN`: 7 piezas (R4-5 · R4-6 · R4-8 · R4-a · R4-b · R4-c · R4-d), cada una con su
  `_R4x_edit/`.
  ⚠ **`Downloads/R55.md` NO es esta tanda** — es una copia del doc de **R54b** (los catorce
  talking-head del lunes). El doc de R55 son los dos archivos `R55_GUIONES.md` / `R55_PRODUCCION.md`.
  ⭐ **Acá nace la PANTALLA DIVIDIDA DEL CUERPO** (Leandro, 05-09) con sus tres detalles: el
  **degradé merge** de ~130 px (sin él se ve una línea dura y barata) · **reencuadrar el a-roll**,
  porque la cara del motor queda baja y pegada a la costura (delta por avatar: 100·318·349·211·122·292
  — es una MEDICIÓN, no un valor fijo) · y el **subtítulo SOBRE la línea de división** (`mv 890`),
  con excepción en hook y CTA si tapa la cabeza.
  ⛔ **La pista de abajo sigue el doc de ritmo: no es un plano por bloque** (*«no puedes poner tanto
  tiempo un clip b-roll de la mitad de abajo»*). Cada clip **2-4 s**, una cláusula — en ren4 el cuerpo
  (9 bloques, ~52 s) salió con **20 clips de 2-3,5 s**, no 9 de 6 s.
  ⛔ **El clip de abajo se elige por CLARIDAD, mirando el frame**, no por el nombre ni la carpeta:
  `Waves_bouncing_off` era un audífono y `RX-G2_nervadura` una hoja de ginkgo. Máx. **2 clips
  similares** en objeto+acción, el **primero del cuerpo es una persona**, y **≤25 %** compartidos con
  el cuerpo de la tanda anterior.
  ⚠ **Completar una pieza con clips regenerados se hace por DIÁLOGO y verificando la CARA**: acá
  conté mal tres piezas leyendo el nombre del archivo y Leandro tuvo que empujar dos veces
  (*«chequeá el audio de cada clip»*, *«no alucines»*).
  Memorias `split-cuerpo-merge-encuadre-subs` · `completar-reno-con-clips-regenerados` ·
  `clip-regenerado-cara-audio-texto`.
- ⚠ **FAMILIAS SUELTAS DE SEPTIEMBRE — no son renovaciones numeradas; el detalle vive en memorias.**
  En `FINAL CLAUDE/` hay 24 piezas que no pertenecen a ninguna RNN: **FOUNDER-NOCHE** (5) · **TALA**
  (7) · **NOCHE-t8N/t9N-comentario** (2) · **ZUMBIDO-MAÑANA zm1-5** y **ZUMBIDO-NOCHE zn1-5** (10).
  Salen de dos trabajos distintos: (a) el **cuerpo+CTA definitivo ya compuesto** que entregó Leandro
  (`Downloads/MAÑANA-DEF/`), donde cada video = hook + ese bloque **opaco, que no se re-compone** +
  música + subs + luz, con tres tipos de hook (founder con su fondo · tala **mateado** · comentario
  editado por él, del que se agarra el hook intacto); y (b) el **hook con fondo ROTATIVO del dolor**,
  con sus scripts durables en `edicion-aroll/scripts/fondo-rotativo/`. Memorias
  `variantes-sobre-cuerpo-definitivo-ya-compuesto` · `hook-fondo-rotativo-del-dolor` ·
  `founder-no-croma-no-se-rematea` · `matte-rotativo-rendimiento-y-scratch`.
- ⭐ **R51 · MAREOS Y EQUILIBRIO — LAS 10 ENTREGADAS** (2026-08-28): **público NUEVO** — no es
  tinnitus: el mareo que no viene de las piernas ni de la presión, sino de la zona del oído interno
  que maneja el equilibrio y responde lenta cuando le llega menos sangre. Clips en `Downloads/R51/`.
  ⚠ **Llegó SIN doc de producción**: el guión se reconstruyó desde lo dicho en cámara →
  `Downloads/R51/_guion-r51.md`, con el orden narrativo fijado leyendo los transcripts.
  Entregadas: **c1** (talking-head cocina «el piso se me movió», 42,3 s, 3 inserts) · **c2**
  (unboxing «la rutina para levantarme», 35,9 s) · **c3** (autoridad «no era la presión», 52,4 s) ·
  **c4** (talking-head «cruzar la calle», 43,5 s) · **c5** (autoridad educacional «dónde está el
  equilibrio», 44,0 s, 3 inserts) · **c7** (autoridad «los estudios dieron bien», 47,0 s) · **c8**
  (dualcast «camino por el costado», 52,8 s) · **c6** (FACELESS PIZARRÓN «mareo y zumbido son
  uno», 43,8 s, 3 inserts) · **c9** (qa-comentario «era de los nervios», 45,9 s, con card).
  ⭐ **El c6 es la pieza puente entre los dos públicos**: dice que el mareo y el zumbido salen del
  mismo lugar y los alimenta la misma sangre, sobre un pizarrón verde con el esquema OÍDO INTERNO →
  OÍR / EQUILIBRIO. ⚠ La mano entra con TIZA, contra la regla del 24-08 («sólo señala, sin útil»).
  ⭐ **El c10 lleva PIZARRA BLANCA con cara**: el esquema MAREO → CUELLO / OÍDO INTERNO con una **X
  roja tachando CUELLO** — el color usado para marcar lo que se saca de la mesa. ⛔ Su hook dice
  **«Te muestro por qué»**, la FRASE DE ANUNCIO prohibida desde el 15-08: está filmado, se adopta y
  se corrige regenerando ese clip. ⚠ Y llegó con un **clip duplicado** (dos tomas idénticas del
  mismo bloque); se conservó la más nueva.
  ⭐ **El c9 lleva card de comentario** («el mareo fue por nervios»), recortada al bbox y pegada
  arriba de la cara, 0-5,8 s. Su texto dice «fue por» donde la voz dice «era de»: mismo sentido,
  se acepta.
  ⭐ **El b-roll de cinco piezas es RECICLADO del banco** (orden de Leandro): el 3D del oído con
  flujo de sangre de r14, el capilar en corte, las células que frenan y el clip de producto de R45.
  El de producto se repite en cuatro piezas porque **es el único del banco con la etiqueta
  correcta**; se declara.
  ⛔ **Etiqueta inventada por QUINTA tanda seguida**: el b-roll de producto de la c1 decía «MENTRA
  LABE · ELIXIR DE CRECIMIENTO CAPILAR · 45 ml». Descartado.
  ⭐ **Los b-roll mudos llegaron mezclados con el a-roll y Whisper los delató**: transcribió los
  tres de la c5 como «¡Suscríbete al canal!» — la alucinación sobre un clip sin voz es el detector.
  Memoria `broll-mudo-suscribete-al-canal`.
  Audio parejo (28,9-29,6 dB, dispersión 0,7) y silueta de subtítulo calculada por pieza (25-100 %).
- ⭐ **R54b · LUNES · CATORCE TALKING-HEAD — CERRADA, LAS 14 ENTREGADAS** (2026-09-02): clips en
  `Downloads/R54b/adN` · guión único **`_guion-r54bnew.md`** · PDF `Downloads/R54b-guiones.pdf`.
  Dos cuerpos: **RENOVADA 1 · mañana** (el pitido al despertar, c1-c7) y **RENOVADA 2 · noche** (el
  zumbido al acostarse, c8-c14), con **un subformato distinto por pieza** dentro de cada una.
  Duraciones 35,9 a 61,3 s · subtítulos `montserrat2` · audio 28,8-29,4 dB (dispersión 0,6).
  ⛔ **Es una tanda de TESTEO DE CUERPOS**: el cuerpo y el CTA son **textuales del brief e idénticos
  en los siete videos de cada renovada** — lo que cambia es quién lo dice, con qué prop y qué se ve
  encima. Consecuencia operativa: **el mapeo `adN`→pieza por transcript entero no decide nada**
  (0,48 contra 0,47) y hay que **mapear por el HOOK**, que es lo único propio de cada pieza (ahí los
  márgenes saltan a +0,49/+0,76). Memoria `cuerpo-compartido-se-mapea-por-el-hook`.
  ⛔ **Llegó en TRES docs** (`R54b.md` → `R54bnew.md` → `R54newnew.md`) y Leandro cortó la mezcla:
  *«los videos son siguiendo un único doc: o uno u otro»*. Se consolidó en el más nuevo y el viejo
  quedó `.ARCHIVADO`. **Antes de consolidar se verifica que sea seguro** comparando lo que quedó en
  el video contra los dos docs: c1-c5 daban idéntico, y c8-c12 **0,99-1,00 contra el nuevo y
  0,20-0,75 contra el viejo** — se habían reescrito enteras.
  ⚠ **Dos piezas cambiaron de formato entre docs**: la c7 pasó a AUTORIDAD EDUCACIONAL (y **abre con
  el mecanismo: su hook va SEGUNDO, declarado en el doc**) y la c14 a AUTORIDAD + PÓSTER.
  ⛔ **La c13 se reescribió al generar**: el doc habla del cortisol y el ventilador, lo filmado de
  vasos finos, señal falsa y cápsulas. Forzar los bloques del doc dio scores de **0,17-0,39**; se
  reconstruyó desde cero por orden narrativo (11 bloques).
  ⚠ **Sin b-roll propio**: los 12 insertos que declara el doc no llegaron. Las 14 llevan **27
  inserts del banco, todos sin estrenar**; la c14 va **densa (8 inserts, 8,6/min)** por pedido de
  Leandro, porque su guión relata situaciones —la almohada, el ventilador, la pastilla— y hacía
  falta verlas. Memoria `insert-nunca-en-el-hook-ni-contra-el-avatar`.
  ⚠ Cards de comentario en c6, c10 y c13 (esas van **sin cartel**); las demás llevan cartel arriba.
  ⭐ **Es la primera tanda verificada entera con `qa_cortes.py`**: 116 takes · 0 muerden ·
  0 chasquidos · 115 limpios, con **tres takes corregidos** — c8 y c9 por un chasquido de boca
  adentro del entregable, y la **c1 por medio segundo de audio que Whisper no transcribió**.
- **R54 · RENOVACIÓN SEMANAL — 5 de 10 ENTREGADAS** (2026-08-31): doc `Downloads/R54.md`
  (10 piezas · 77 bloques) · clips en `Downloads/R54/adN` — **llegaron ad2..ad6, no hay ad1** ni
  las piezas 7-10. Guión de trabajo `_guion-r54.md`. Subtítulos **`montserrat2`** en las cinco.
  Entregadas: **c2** (pizarra faceless «el círculo que se repite», 43,1 s, 1 insert) · **c3**
  (UGC unboxing «la etiqueta como documento», 45,1 s, 1 insert) · **c4** (pizarra + profesional
  «no es un problema del oído», 42,2 s, 2 inserts) · **c5** (EGC-comentario «probé de todo»,
  56,1 s, 2 inserts + cartel) · **c6** (EGC dualcast «por qué no cápsula», 37,6 s, 2 inserts +
  cartel, `keep_internal` en los 3 bloques con voz de afuera). Audio muy parejo: **29,0-29,3 dB**,
  dispersión **0,3**.
  ⛔ **El ancla quedó AUDIBLE EN EL MEDIO del hook de la c3** — el motor dijo «**Corten.**»
  (plural) entre las dos oraciones y siguió. `normalizar_ancla.py` no lo agarró (busca «Corte») y
  `build.py` tampoco: recorta buscando **las últimas tres palabras del bloque**, que estaban bien.
  **Los dos mecanismos anti-ancla miran el FINAL del clip y éste apareció en el medio**; sólo lo
  destapa el diff contra el guión. Se partió el clip en dos y el bloque pasó a ser **dos bloques**,
  así el corte es un corte normal y recibe su luz. Memoria `ancla-en-el-medio-del-clip`.
  ⛔ **A la c6 le falta el clip de `[QUÉ LLEVA]`**, el único bloque que nombra los activos: el doc
  declara 7 bloques y llegaron 6. `armar_job` le enchufó el duplicado del `CUÁNTO TARDA` con score
  **0,21** — con eso la pieza decía dos veces lo mismo. Lo cazó `qa_orden_bloques.py`; el take se
  sacó a mano y la pieza va con 6. El bloque entra sin rehacer nada.
  ⚠ **La tanda llegó primero SIN doc** y el guión se reconstruyó desde lo dicho en cámara; el doc
  llegó después. La reconstrucción acertó el orden en 3 de 5 piezas y lo erró en dos lugares, los
  dos **entre bloques contiguos intercambiables** (c3 `LO QUE NO TIENE`↔`PARA QUÉ ES`; c5 `LO QUE
  NO HACEMOS`↔`POR QUÉ SUBLINGUAL`). Reconstruir sirve para arrancar, pero **el orden lo fija el
  doc**.
  ⚠ **Sin b-roll propio**: los 4 slots por pieza que declara el doc (3D DIGITAL + PRODUCT) no
  llegaron. Se cubrió el slot PRODUCT desde el banco con **producto** y **producto EN USO**
  (pedido de Leandro): el de uso sale de `Dropper_inside_mouth_gesture` **recortado sin los ojos**
  —la avatar no es la de ninguna pieza, y cuatro de las cinco son de hombres—, en **dos planos**
  (la pipeta yendo, boca cerrada · el gesto terminado). ⛔ Queda afuera el tramo 2,7-4,5: ahí tiene
  **la boca abierta**, que es lo que la regla dejó de querer el 24-08.
  ⚠ **A la c5 le falta la CARD del comentario** — es EGC-COMENTARIO y el doc la declara. Se
  entregó con **cartel de texto** en su lugar; cuando llegue la card, el cartel sale.
  ⚠ **La c4 lleva silueta 60 %**: subtítulo blanco sobre **guardapolvo blanco**, el peor caso.
  El gate no pudo medirla («sin texto medible») y se decidió **mirando la banda a tamaño real**.
  ⚠ Dos defectos de copy ya filmados que **se adoptan**: la c4 dice *«el pitido no nace ahí»*
  (contra `mecanismo-por-donde-si-pasa`) y la c3 dice **«30 mililitros»** — es el volumen del
  envase leído de la etiqueta, no posología, así que no choca con `dosis-no-va-en-el-guion`.
  Faltan: los clips de la **c1 y las c7-c10**, el de `[QUÉ LLEVA]` de la c6, la card de la c5 y
  todo el b-roll 3D que declara el doc.
- ⭐ **R49 · RENOVADAS 3 y 4 — CERRADA, LAS 10 ENTREGADAS** (2026-08-26): clips en `Downloads/R49 (3 y 4)/adN`
  · docs **`Downloads/MENTRA_RENOVADA3_PRODUCCION_1.md`** (piezas **11-15**) y
  **`MENTRA_RENOVADA4_PRODUCCION.md`** (piezas **16-20**) · guiones traducidos con
  `guion_desde_doc_bloques.py` → `_guion-ren3-ad.md` y `_guion-ren4.md`.
  **RENOVADA 3 · escépticos, 5/5:** c11 (talking-head «otra estafa», 56,4 s, 4 inserts) · c12
  (animado «uno contra siete», 39,7 s) · c13 (dualcast «medí tu zumbido», 54,7 s, 2 inserts) ·
  c14 (autoridad «no es su especialidad», 46,4 s, 2 inserts) · c15 (QA-comentario «no se cura»,
  49,1 s, 2 inserts).
  **RENOVADA 4 · educacional + post-compra, 5/5:** **c16** (QA-comentario single «¿a qué
  especialidad?», 60,9 s, a-roll puro + card) · **c17** (FACELESS PIZARRÓN «las tres causas»,
  44,6 s) · **c18** (ANIMADO ELENCO «gotas y no pastilla», 30,4 s) · **c19** (QA-DUALCAST «¿en
  cuánto tiempo baja?», 58,8 s, a-roll puro, `keep_internal` en los 3 bloques con `VO:`) ·
  **c20** (TALKING-HEAD TESTIMONIAL «antes y ahora», 57,7 s, **3 inserts**). Audio parejo en las
  **diez**: 28,9-29,8 dB de separación, dispersión 0,9, todas al nivel nuevo de música (**-45**).
  B-roll de la tanda copiado a `_EXCLUSIVOS/r49-/` (7 clips) y asentado en el ledger.
  ⛔ **LA NUMERACIÓN DEL DOC NO ES LA DE LAS CARPETAS, Y ESO DEJA EL QA CIEGO.** El doc de la
  renovada 4 numera **16-20** y las carpetas son `ad6..ad10`: `qa_clips_generados` buscó la pieza
  6, no la encontró, imprimió **«0 bloques» en las ocho piezas y cerró con «TODO EN ORDEN»**. Se
  renumera **el guión traducido** (no el doc) a la numeración de las carpetas y se deja la
  correspondencia escrita en su encabezado. **El entregable, en cambio, se nombra con el número
  del doc** — ren3 salió c11-c15, así que ren4 sale c16-c20. Memoria `numeracion-doc-vs-carpetas`.
  ⛔ **La card de la c16 llegó DICIENDO OTRA COSA: «¿A qué especialidad debo postular?»** —
  «postular» es lenguaje de residencia médica, no de un paciente, y la voz lee «tengo que ir».
  A diferencia de las cards de VIDS2 (donde el desvío era un sinónimo), acá el texto **no
  significa lo que la pieza dice**: se **re-tipeó el cuerpo** conservando la caja, la cabecera y
  la tipografía. Queda **665x367 en la banda del torso** (mentón 1063 → subs 1476 = 413 px, contra
  304 de la banda de arriba), 3,25-6,60 s, que es exactamente la lectura del comentario.
  ⚠ **El §A del doc declara «Largos: 6 · 7 · 5 · 6 · 6» y la sección de la pieza 16 tiene 9
  bloques** — llegaron 9 clips y la cuenta cierra contra la sección. Manda la sección; el resumen
  de §A quedó viejo.
  ⭐ **La c18 lleva un b-roll de producto por pedido de Leandro (26-08)** — y eso **revisa el
  criterio de R47-c4**, donde yo lo había sacado de un animado porque el frasco personificado ya
  estaba en cuadro y un objeto filmado choca de registro con un elenco dibujado. Va, y va bien:
  entra sobre **«Acá adentro somos siete»** —no sobre «el link está abajo»— porque ahí la voz
  **da por obvio de qué habla** (toda la pieza fueron personajes y nunca se dijo que hay un
  frasco): gatillo `identidad`, que vale 3 contra 2 de `producto`. El choque de registro casi no
  se nota porque el clip está **filmado en una cocina**, igual que la escena del elenco.
  ⚠ **Los «3D» de producto del banco no sirven, y el nombre engaña en los dos**: `NEW18_3d_…` es
  un **mapa de Argentina** con puntos de luz, y `NEW20_3d_…` trae **texto quemado** («INDUSTRIA
  ARGENTINA») e iconos de activos que no son los nuestros (hongos, zanahoria, durazno).
  ⚠ Y el clip elegido **cuenta algo en el medio**: a los 1,2-1,7 s una mano se lleva un pote
  rotulado **GINKGO** y recién a los 2,2 s queda el gotero solo. Retirar un pote de Ginkgo es lo
  contrario de lo que decimos —es NUESTRO activo—, así que se usa **sólo el tramo 2,15→4,00**.
  Un b-roll no se elige por el frame del medio: se mira entero.
  ⚠ En la **c17** el motor vuelve a meter **el frasco REAL en la mano delante del pizarrón** en el
  último bloque (mismo reflejo que R47-c6/c8 y R48-c5); la etiqueta salió correcta. Y la **c18**
  cumple `animado-es-pixar-con-personaje` de punta a punta: elenco 3D que se suma sobre **la
  mesada de la cocina con luz de mañana**, cada bloque en la voz de su personaje.
  ⚠ **El ACTING de la c20 cambió de cuarto pero NO de ropa** — el mismo pullover gris en la cocina
  (a-roll) y en el living (el clip del control remoto). Va contra `broll-estilo-acting`, que pide
  **las dos cosas**: sin el cambio de ropa el insert vuelve al mismo rato en vez de decir «otro
  día». Está filmado; se anota. Lo demás del acting sí cumple: cámara estable, no mira a cámara,
  y transmite el bloque («dejé la tele apagada») en vez de ilustrarlo.
  ⚠ El b-roll de la cocina de la c20 llegó **sin la persona en bata** que pedía el doc — sólo la
  mano corriendo la silla. Cumple la función («el rastro de la noche») igual.
  ⚠ El clip de producto de la c20 **no es close-up llenando el cuadro** (es plano de mesa, y hay
  un **mate** al lado que compite), pero la etiqueta **MENTRA LABS sale correcta y legible**.
  ⚠ **La c19 dice «aquí»** en el CTA — peninsular, corregido en el subtítulo; el audio queda.
  ⛔ **Dos veces en la misma tanda, Whisper escribió un número CON PUNTO y partió la oración**:
  «Mentra lleva **7.**» (c17, cortaba la enumeración de activos) y «no de **30.**» (c19, cortaba
  la mitad que argumenta la garantía). Por la regla de un cartel por oración eso **separa en dos
  carteles lo que era un argumento**. Al ver un número en el diff, mirar la PUNTUACIÓN, no sólo
  la cifra: `sesenta → 60` se deja, `treinta: → 30.` no.
  Falta: el b-roll de la c16 (declara 2: el 3D del oído y el producto — no llegó ninguno), el de
  la c19 (declara 2) y el cuarto ACTING de la c20 (el living en remera).
- **R48 · RENOVADA 1 «El otorrino te abandonó» — LAS 5 ENTREGADAS** (2026-08-25): docs
  **`Downloads/MENTRA_RENOVADA1_PRODUCCION.md`** (piezas 1-5) y **`_RENOVADA2_`** (6-10) · clips en
  **`Downloads/R48(ren1y2)/adN`** · guión traducido con `guion_desde_doc_bloques.py` →
  `_guion-ren1.md`. Seis bloques por pieza.
  Entregadas: **c1** (QA-comentario «Bienvenida al club», 38,7 s, 2 inserts + card) · **c2**
  (QA-dualcast «diez otorrinos», 40,7 s, 2 inserts) · **c3** (autoridad, 38,9 s, a-roll puro) ·
  **c4** (QA-comentario «veinte años», 38,6 s, 1 insert) · **c5** (faceless pizarrón, 36,9 s).
  ⭐ **R48 CERRADA: LAS 10 ENTREGADAS** (2026-08-26). Renovada 2 completa: **c7** (QA-dualcast
  «oís perfecto y escuchás grillos», 39,4 s, 2 inserts) · **c8** (faceless pizarrón «el mar en la
  oreja», 38,0 s) · **c9** (AUTORIDAD + UNBOXING, 43,2 s, 1 insert) · **c10** (QA-comentario
  «empezó de un día para el otro», 39,0 s, 2 inserts). Audio parejo en las diez: **28,7-29,3 dB**
  de separación, dispersión 0,6.
  ⛔ **La pieza 9 llegó con un bloque DE MÁS y cambió de formato.** Vinieron 7 clips para 6
  bloques; el que sobra es *«Me llegó esto al consultorio esta mañana, lo abro acá con ustedes»*.
  No es un descarte: el hook ahora **depende** de él —cierra con *«y esto que abrí apunta justo a
  eso»*, en pasado—, así que **va PRIMERO** o el deíctico se queda sin referente. Quedó como
  AUTORIDAD + UNBOXING de 7 bloques. ⚠ Un clip de más no es siempre un duplicado: **leer qué dice
  antes de descartarlo**.
  ✅ **TRES DEFECTOS ACEPTADOS — no se regeneran** (Leandro, 2026-08-26: *«no pasa nada, está
  bien»*). Quedan anotados para que no se vuelvan a marcar ni se proponga rehacerlos:
  · el póster de la **c9** dice «THE ANATOMICAL EAR», en inglés (contra `image-prompt-texto-espanol`);
  · el pizarrón de la **c8** dice «AQUÍ DENTRO» —peninsular— y «EL MAR», que es la palabra que
    salió del vocabulario cerrado el 17-08;
  · el b-roll **7b** no es lo que declara el doc: pedía la pipeta afuera con el líquido ROSA y
    llegó el frasco cerrado sobre un lavarropas. Cumple la función (close-up, etiqueta correcta,
    nadie en cuadro) pero no muestra ni la pipeta ni el rosa.
  ⚠ Los tres están **quemados en la imagen**: aceptarlos es la decisión barata; rehacerlos costaba
  regenerar clips. La regla que los cubre sigue vigente para lo que venga.
  ⭐ **Y el `7a` estuvo a punto de descartarse por el nombre**: el archivo se llama
  `Wave_breaks_on_shore` y lo que muestra es **la cóclea con ondas concéntricas saliendo**, que es
  exactamente el spec. **El nombre del archivo no es el contenido: se mira por frame.**
  ⭐ **La RENOVADA 2 arrancó: la c6 entregada** (2026-08-25) — «No es un pitido. Son grillos.»,
  talking-head testimonial, 39,7 s, **5 inserts** (7,6/min, el único de la tanda dentro del objetivo
  5-7): tres de ACTING —la heladera, el patio, el pasillo, cada uno en otra habitación **y otra
  ropa**—, el 3D de las cilias y el frasco al cierre. Subtítulos **`montserrat`** por pedido.
  ⚠ El acting del patio es **exterior** (el patio de su casa, no la calle): el doc lo pidió así y
  está filmado. No choca con `prohibido-escenas-en-la-calle` —no hay vereda, transeúntes ni
  carteles— pero queda anotado por si el criterio se endurece.
  ⛔ **EL DISCO SE LLENÓ Y BLOQUEÓ EL TRABAJO** (2026-08-25): con **254 MB libres de 931 GB**,
  `whisper.load_model('medium')` **segfaultea** —no puede reservar sus ~3 GB cuando el pagefile no
  puede crecer— y `build.py` tampoco podría escribir sus segmentos (~150 MB por pieza). El síntoma
  engaña: parece un problema del clip o del transcriptor, y el crash se lleva el proceso sin decir
  por qué. **Antes de pelear con un segfault de Whisper, mirar `df -h /c`.**
  Se liberó borrando **58 carpetas `segs/` de tandas viejas y cerradas** (5,2 GB) — son los
  segmentos por take, que `build.py` regenera solos y que nadie lee una vez que existe el
  `av_nosubs.mp4`. **No se tocó ningún entregable, ni el prebase, ni ningún job/timeline.**
  ⚠ Quedan **~15 GB más** en la misma familia (`video_concat` 2,5 · `video_trans` 2,8 · `av_nosubs`
  5,5 · el resto de `segs/`), pero el `av_nosubs` es el prebase: sin él, cambiar un subtítulo obliga
  a rehacer el build entero.
  ⚠ **La carpeta trae las DOS renovadas en el nombre pero sólo está filmada la 1.** `ad1..ad5` son
  las piezas 1-5; las 6-10 de la RENOVADA 2 no tienen un solo clip. Lo confirma correr
  `qa_clips_generados` contra los dos guiones: contra el de la 2 da «0 bloques» en las cinco.
  ⛔ **La pieza 4 se REESCRIBIÓ al generar y hubo que adoptar texto Y ORDEN.** El doc la tenía como
  talking-head testimonial en 1ª persona; lo filmado es un **QA-comentario en 3ª** («eso dice este
  comentario», «y se acostumbró»). El mapeo automático caía a **0,32-0,37** y ponía el cierre viejo
  en el bloque del comentario: con seis bloques mal ordenados la pieza cuenta la historia al revés.
  Reordenada a mano → los seis a 1,00.
  ⛔ **Y en el camino se perdió el bloque de PRODUCTO de la c4.** El `[LO QUE HAGO AHORA]` —el único
  que nombraba las gotas, el Ginkgo y el plazo— fue reemplazado por el hook del comentario, así que
  la pieza explica el mecanismo y salta al «link acá abajo» **sin decir nunca qué hay abajo**.
  ⚠ **La c4 nombra un comentario y no tiene card**: el hook dice «eso dice este comentario» y en la
  carpeta no hay captura (la c1 sí la trae). Se agrega sin rehacer nada.
  ⚠ **El hook de la c5 abre con una FRASE DE ANUNCIO** —*«Te muestro por qué eso está mal»*—, que
  el gate LÉXICO corta. Está filmado: se adopta y se corrige regenerando ese clip.
  ⚠ **El motor vuelve a meter el frasco real delante del pizarrón** en los dos últimos bloques de
  la c5, con la etiqueta MENTRA correcta. Mismo reflejo que en R47-c6 y c8.
  ⚠ **Whisper partió la marca de tres formas distintas en una sola tanda** — «Mentre», «Me entraba»
  y «me entra a punta» — más «xingóbiloba», «Xinguo» y «sotorrinos». Las de un token van al fix
  dict; las que cambian la cantidad de palabras, al timeline por secuencia.
  Faltan: los clips de la RENOVADA 2 (piezas 7-10), el b-roll de la c3 (declara 2), los cuatro de
  la c4 (declara 5, llegó el de producto) y la card de la c4.
- **VIDS2 — 8 prospectadores en frío (doc de producción) — LAS 8 ENTREGADAS**
  (2026-08-24): doc **`Downloads/VIDS2.md`** · clips en `Downloads/VIDS2/adN` · guión traducido con
  `guion_desde_doc_bloques.py` → `VIDS2/_guion-vids2.md`. Seis bloques por pieza.
  Entregadas: **c1** (talking-head, 31,6 s, 4 inserts) · **c2** (faceless pizarrón, 32,3 s) ·
  **c3** (QA-dualcast autoridad, 39,7 s, 2 inserts) · **c4** (dualcast, 37,8 s, a-roll puro) ·
  **c5** (demostración, 38,7 s, 1 insert) · **c6** (VOICEOVER B-ROLL, 40,0 s, 21 clips mudos) ·
  **c7** (QA-comentario single, 40,3 s, 2 inserts + card + el pitido) · **c8** (QA-comentario
  dualcast, 40,7 s, 2 inserts + card).
  ⭐ **La c6 estrena el RITMO POR TRAMOS en el pipeline de VO** (pedido de Leandro, 24-08: *«tener
  un control de ritmo, algunos clips más duración, otros no, con CRITERIO»*). El primer corte fue
  22 planos parejos de 1,8 s —un metrónomo—; el segundo va de **0,73 a 3,67 s** con forma:
  T1 asentarse (abre con 3,4 s) · T2 la noche, el tramo rápido, con el pico en la enumeración
  («no hay tele / no hay nadie / Solo eso» en 1,3 · 0,8 · 0,73) · T3 el mecanismo FRENA, ningún
  plano baja de 1,4 s · T4 producto · T5 el alivio, los planos más largos. **La aceleración la
  dicta el texto**: pica donde el guión enumera, se queda quieta donde explica.
  ⚠ **Techo duro: los 22 clips duran 4,00 s exactos**, así que ningún plano pasa de ~3,9 s — por
  eso la primera oración va partida en dos. Para holds más largos hay que pedir clips de 6-8 s.
  ⛔ **Las dos CARDS de comentario van ARRIBA de la cara, no abajo.** `pegar_comentario.py` dijo
  «NO ENTRA» en las dos y **se equivocaba por su propio redondeo**: cuantiza la banda a múltiplos
  de 100 px (`(max+1)*100`), así que con la cara terminando en y 955 informa 1000 y tira 45 px de
  banda. Midiendo exacto y probando **las dos bandas** —arriba de la cara y abajo—, arriba gana en
  las dos piezas (303 y 317 px contra 194 y 231). El molde de «va abajo» vale cuando la cara está
  alta; acá arrancan en y 601 y 615.
  ⚠ **Y las cards vienen en formato ALTO** (cabecera «Alguna pregunta ?» + 3 líneas), que es lo
  que las deja en 520-580 px de ancho. La de R47 era ancha y baja y entraba a 900. **Al pedirlas,
  pedir el formato ancho.**
  ⭐ **El pitido de la c7 ya existe**: seno puro de **7,5 kHz**, 5,90→8,60 s, **−26 dBFS** con
  fades de 0,3/0,5 — entra sobre «así suena por dentro» y sigue sonando bajo la línea siguiente,
  que es como se comporta de verdad. Los cuatro números son parámetros de
  `v2_pitido7.py`, para cambiarlos de a uno.
  ⛔ **A la c1 le falta el clip del HOOK** (`[ASÍ ES UN DÍA]`, el que dictó el cliente) y **a la c2
  le falta `[DÓNDE ARRANCA]`**, que es el bloque que **introduce «unas células finitas»**: sin él el
  siguiente abre con *«Cuando LES llega poca…»* y ese «les» se queda sin referente. Las dos se
  entregaron con 5 bloques; el que falta entra sin rehacer nada.
  ⭐ **La c6 estrena el pipeline VO-sobre-b-roll en esta casa con `silence_d` parametrizado**:
  `VIDS2/ad6/_build_av6.py` es la copia de `ugc-broll-ad/build_av.py` con `silencedetect` sacado del
  config (**1,2 s**, no el 0,25 clavado, que se come la respiración de ElevenLabs — con 1,2 no
  recortó ni un silencio y la VO quedó intacta). Emite además `takes` en el `timeline.json`, así que
  **`subs.py` de la casa le sirve igual** y la pieza lleva el mismo subtítulo que las otras siete.
  ⚠ Son **21 luces en 40 s** (una cada 1,9 s): el `--every 1` está pensado para un a-roll de 5-7
  cortes. Cumple el umbral de `/ritmo` por poco; si satura, ahí va `--every 2`.
  ⚠ **La toma del gotero de la c5 se descartó** (regla #5): el archivo se llama «Mujer bebe líquido
  de pipeta» y es literalmente eso — lengua afuera con la gota encima en el primer tercio, cabeza
  hacia abajo y boca bien abierta en el resto. **Cuarta tanda seguida** con el mismo defecto.
  ⚠ Otra vez **«el Ginkgo» oído como «el cinco»** (seseo) en la c5 y en la c6 — ya son tres piezas
  en dos tandas; el `5 → Ginkgo` va al fix dict de la pieza, nunca al dict base.
  ⚠ **Tres peninsularismos, los tres FUERA del alcance de la edición**: el pizarrón de la c2 dice
  **«AQUÍ EMPIEZA»** (quemado en la imagen), la VO de la c8 dice **«Aquí preguntan»** (está en el
  audio: «aquí» y «acá» no suenan parecido, así que no es Whisper) y la card de la c8 dice
  **«¿Puedes volver a dormir bien con tinnitus?»** — *puedes*, y encima «tinnitus», la palabra que
  el cliente dice que la gente no entiende. El subtítulo va corregido en los tres; el audio y las
  imágenes sólo se arreglan regenerando.
  ⚠ **Y las dos cards dicen algo distinto de lo que la voz lee**: la de la c7 dice «oigo un
  zumbido» mientras ella lee «escucho un pitido». Se lee y se escucha al mismo tiempo.
  Falta: el clip del hook de la c1 y el de `[DÓNDE ARRANCA]` de la c2.
- **R47 FRÍO INCONSCIENTE (doc de producción) — EN EDICIÓN, 9 de 10 entregadas** (2026-08-24):
  10 piezas · 70 bloques · 100 % frío inconsciente. Doc:
  **`Downloads/MENTRA-DOC-PRODUCCION-FRIO-INCONSCIENTE_1.md`** · clips en `Downloads/RENO R47/adN`.
  ⚠ **Tampoco nació de `/renovacion`**: el guión que leen los scripts se traduce con
  **`guion_desde_doc_bloques.py`** → `RENO R47/_guion-r47.md`, y **se regenera después de cada
  adopción**. Entregadas: **c1** (pizarrón, sin b-roll por orden de Leandro aunque el doc declara
  uno) · **c2** (Q&A dualcast, 3 inserts del banco, `keep_internal` en los seis takes) ·
  **c3** (talking-head cocina, 41,7 s, 2 inserts) · **c5** (talking-head garita, 42,7 s, a-roll
  puro: nunca llegó su carpeta de b-roll, el doc pide 3) · **c4** (ANIMADO, 43,1 s, elenco 3D de
  cuatro personajes que se van sumando sobre la misma almohada) · **c7** (dualcast de comentario,
  40,4 s, 3 inserts del banco) · **c6** (FACELESS PIZARRÓN, 40,4 s, a-roll puro) · **c8** (PIZARRA
  CON CARA, 46,2 s, 1 insert de producto en el CIERRE, que es el único que declara el doc).
  ⭐ **El c9 estrena el estilo de subtítulo `montserrat`** (pedido de Leandro, 24-08): talking-head
  del living, 41,3 s, a-roll puro. MAYÚSCULAS, contorno fino, karaoke amarillo puro. Verificado en
  el **peor caso** —la banda bajo un light-leak, luma 164 sobre un saco camel y un sillón crema—:
  el contorno de 2 sostiene el blanco y el amarillo. Se pide con `armar_job --estilo montserrat` y
  **no se le tocan los campos sueltos**, que son lo que el preset vino a reemplazar.
  ⛔ **Al c9 le FALTA el clip de `[LA CAUSA]`** (7 guiones distintos contra 8 bloques). No es un
  bloque que la pieza pueda no tener, como el CTA de R45-c5: es **el único que explica el
  mecanismo**, así que la pieza salta de «esto tiene nombre» a «le compramos gotas» sin decir
  nunca por qué las gotas harían algo. Entregada igual con 7; el bloque entra sin rehacer nada.
  ⚠ **El c8 abre con una FRASE DE ANUNCIO** —*«Te lo escribo acá para que lo veas»*—, que el gate
  LÉXICO corta. Está filmado: se adopta y se corrige regenerando ese clip.
  ⚠ **En el c6 el frasco REAL aparece en la mano delante del pizarrón** en los dos últimos
  bloques — lo agregó el motor, no la edición. Es exactamente lo que la regla del faceless
  advierte (un frasco real adentro de un cuadro de tiza rompe el registro) y **llegó por el
  clip, no por el insert**: la regla protege el b-roll y no puede proteger el a-roll. La etiqueta
  salió con «MENTRA» correcto. Si molesta, se regenera ese clip.
  ⭐ **El c4 es la primera pieza que cumple `animado-es-pixar-con-personaje` de punta a punta**: un
  personaje y una imagen POR BLOQUE, cada bloque en la voz del suyo, el elenco acumulándose sin
  rehacer la escena, y el fondo es **un lugar** (la almohada con la oreja de alguien que duerme).
  ⛔ **El c4 va SIN b-roll aunque el doc declara `4a · el frasco` en el `[CIERRE]`**: en ese bloque
  **el frasco personificado ya está en cuadro** —con la etiqueta MENTRA correcta— hablando a
  cámara. Un close-up del frasco real ahí es redundancia pura (`objeto`) y encima choca de
  registro: personaje dibujado y objeto filmado en el mismo segundo.
  ⭐ **El c7 ya lleva la CARD del comentario** (`ad7/Traducir_comentario_en_español_*.jpeg`,
  entregada por Leandro el 23-08): `overlay_comentario.py` → `pegar_comentario.py` sobre el
  `final.mp4` y recién ahí el `fx_pass`. Queda **centrada a 900 px, y 934-1165, de 0,00 a 4,38 s**
  — la primera pausa de la respuesta. ⚠ **El `--lateral` acá es PEOR**: manda la tarjeta a la
  derecha (x 332-1031), que es justo donde está la maqueta del oído; centrada (x 90-989) apenas
  le roza el borde superior. El costado no es una mejora automática: se elige mirando **qué prop
  vive de ese lado**.
  ⚠ **La card dice «un ruido molesto por la noche» y la VO dice «un ruido fino a la noche»** — se
  lee y se escucha al mismo tiempo, así que la diferencia se nota. No se toca el clip: si molesta,
  se regenera la card con el texto exacto del bloque.
  ⚠ Dos defectos de copy que **ya están filmados y se adoptan**: el c7 abre el mecanismo con
  *«Ese ruido no viene de afuera»* (va contra `mecanismo-por-donde-si-pasa`) y el c4 y el c7
  normalizan negando (*«no significa que haya algo grave»*, contra
  `normalizar-afirmando-no-negando`). Se corrigen regenerando el clip, nunca reescribiendo.
  ⛔ **Las dos únicas transiciones** (Leandro, 22-08, **ESTANDARIZADO para todo el estudio el
  23-08** — ver §Reglas duras): **la luz rápida** y el **whip espejo**. Las cuatro van con
  `transitions: null` + `fx_pass --every 1`; el whip todavía no se usó en ninguna. Lo que era la
  práctica de esta tanda ahora lo emite `armar_job.py` y lo hace cumplir `build.py`.
  ⚠ **El sonido de arranque del c2**: los clips abren con un golpe de 150 ms y recién a los 0,34 s
  la primera palabra. **El VAD de la casa lo cuenta como voz** (devolvía 0,000) y ni Whisper ni el
  espectrograma lo mostraban — se ve en la **envolvente de 5 ms**. Se corrige con `"start": 0.34`
  por take, no con el trim.
  ⭐ **El b-roll de producto del c3 (`_EXCLUSIVOS/r47-/ugc_202608222046.mp4`) tiene la etiqueta
  CORRECTA y legible** —«MENTRA LABS», la bajada y los 60 ml—, y la pipeta al lado con el líquido
  **ROSA**: es el segundo limpio después del de R45-ad5, y **el clip de producto a reusar**.
  ⚠ **La toma del gotero del c3 se descartó por la regla #5** (lengua afuera, cabeza atrás) — va
  en `RENO R47/_DESCARTADOS/`. Es la **tercera tanda seguida** con el mismo defecto y el prompt
  del doc pide literal «boca apenas entreabierta, cabeza derecha»: **el motor lo ignora**, así que
  no se arregla escribiendo mejor el prompt — se genera de a varias y se elige por frame.
  Faltan: los clips de c10, el de `[LA CAUSA]` de la c9, y el b-roll de la c5 y la c9 (que declara
  3: el capilar · ella con el frasco · el frasco).
  ⚠ **En el c6 y el c8 el motor mete el FRASCO REAL en la mano delante de la pizarra**, sin que lo
  pida el prompt — el mismo reflejo de [[avatar-sin-gotero]], ahora en formatos de dibujo. La
  etiqueta salió bien en los dos.
- ⚠ **DOS TANDAS DISTINTAS SE LLAMAN «R46 FRÍO» — no confundirlas** (2026-08-19). La de abajo vive
  en `guiones/R46-FRIO-INCONSCIENTE/` (18:15, reparto dictado, 70 bloques) y **no tiene un solo
  clip**. La que SE ESTÁ FILMANDO es la otra: **`Downloads/MENTRA-PRODUCCION-TANDA-FRIO-INCONSCIENTE.md`**
  (22:58, 96 bloques, la que salió del chat y se refinó toda la sesión), con los clips en
  **`Downloads/R46/adN`**. Lo que identifica una pieza es **lo que el clip dice**, no el nombre de
  la carpeta; la fecha desempata. Memoria `una-tanda-sin-guion-de-la-casa`.
- **TANDA FRÍO PROSPECTADORES (doc de producción) — EN EDICIÓN, 1 de 10 entregada** (2026-08-19):
  10 piezas · 96 bloques · 100 % frío inconsciente. Clips en `Downloads/R46/adN`.
  ⚠ **No nació de `/renovacion`**, así que no tiene carpeta en `guiones/` ni guión en el formato
  que leen los scripts: se traduce con **`guion_desde_doc_bloques.py`** →
  `Downloads/R46/_guion-frio-10.md`, y **se regenera después de cada adopción**.
  ⚠ **c1 ENTREGADA** — 59,2 s, 9/9 bloques, a-roll puro,
  `FINAL CLAUDE/r46-c1_talkinghead-pausa_grillos_frio-inconsciente.mp4`. Estrena el **efecto
  pausa**: freeze del último frame limpio del hook 1,2 s + el pitido sintetizado
  (`SONIDOS/Tinnitus grillos.WAV`) y **la música también cortada** —el hook dice «cuando no hay
  nada prendido», así que el silencio con el pitido ES la demostración—. El freeze va **después de
  los subs**: inserta 1,2 s y correría los tiempos del `timeline.json` de los que salen los
  carteles. **Sin cartel de contexto a propósito**: el pitido es el canal que lo da, y un cartel
  que nombre el zumbido antes de que suene arruina el reveal.
  ⭐ **La etiqueta del frasco salió BIEN**: «MENTRA» legible y correcto (sólo «LABS» deformado) —
  el mejor resultado en cinco tandas, y el motor lo agregó solo. Falta: los clips de las piezas
  2-10.
- **R46 FRÍO-INCONSCIENTE — GUIONES CERRADOS, clips por generar** (10/10, 2026-08-19): reparto
  dictado por Leandro — **1 qa-dualcast autoridad · 3 qa-comentario · 1 comentario EGC · 1 EGC
  pizarra · 1 unboxing · 1 animado personajes · 2 PANTALLA DIVIDIDA**. Guión en
  `guiones/R46-FRIO-INCONSCIENTE/` (**70 bloques · 47 prompts madre · 25 b-roll**), los 6 controles
  en verde, PDF en `Downloads/R46-FRIO-guiones.pdf`.
  ⭐ **Estrena PANTALLA DIVIDIDA** (split 50/50 en el hook, del reel de MenLab: arriba el 3D del
  oído, abajo la cara; se abre a full al terminar el hook — se compone en EDICIÓN).
  ⭐ **Primera tanda con los TRES CANALES declarados pieza por pieza**: ninguna necesita cartel de
  edición porque la escena del a-roll ya comunica el problema (el audiómetro, la lámina anatómica,
  la pizarra dibujada, la caja, el 3D del split).
  ⚠ **Sin grillos**: R45 gastó el cupo de tres y las tres son suyas.
  ⚠ Dos EXCEPCIONES DECLARADAS: el par gemelo c9~c10 (las dos de split, formato pedido) y las
  bases (8 talking-head, porque los formatos pedidos son condimentos sobre talking-head).
  Falta: generar los 47 prompts y los 25 b-roll.
- **R45 ÁNGULOS-FRÍO — EN EDICIÓN, 6 de 10 entregadas** (2026-08-18): primera tanda del **método
  por ÁNGULOS** (Gonza tira ángulo + qué busca; formato y guión los elegimos nosotros — `qa_calco`
  no aplica) y **100 % frío inconsciente**: 4 AUTORIDAD · 4 EGC · 2 OTRO. Guión en
  `guiones/R45-ANGULOS-FRIO/` (**64 bloques · 14 prompts madre · 40 b-roll**), los 6 controles en
  verde, PDF en `Downloads/R45-ANGULOS-guiones.pdf`. Estrena tres reglas del 17-08: **el problema
  en los primeros 3 s (35 fonemas)**, **el comentario en la primera oración** (c7, c9) y el
  **criterio ALTERNATIVO de fonemas 102-107** declarado en el .md.
  ⚠ **c1 ENTREGADO** — 47,3 s, 7/7 bloques, 2 inserts,
  `FINAL CLAUDE/r45-c1_autoridad_grillos_frio-inconsciente.mp4`. Cuatro ediciones manuales
  adoptadas (una cambia **quién usa el producto**: «Yo lo trabajo» → «Mis pacientes lo tratan», y
  el QA no la marcó por score alto). **El b-roll de producto se descartó por etiqueta inventada**
  («ENFOGEE», «ALIMENTARICOCURRR») — **tercera tanda seguida** con el mismo defecto.
  ⚠ **c2, c4, c5, c6 y c9 ENTREGADOS el 18-08** — 56,3 s (8/8) · 50,3 s (7/7) · 41,6 s (6/7) ·
  43,6 s (6/7) · 47,0 s (7/7), karaoke alternado amarillo/naranja, 5 inserts en total.
  ⛔ **El c5 y el c6 se cierran con 6 bloques a propósito** (Leandro, 18-08: *«c5 y c6 así está
  bien; los CTA son malos, y con los penúltimos bloques sirve»*) — **no hay clips que regenerar**:
  una pieza cuyo penúltimo bloque ya trae la oferta **no necesita el bloque de CTA**, y forzarlo
  la empeora. Hallazgos que quedaron en el sistema:
  · ⭐ **el b-roll de producto de ad5 es el PRIMERO con la etiqueta CORRECTA y legible** en cuatro
    tandas (`_EXCLUSIVOS/r45-/ugc_202608182237.mp4`) — es **el** clip de producto a reusar;
  · el de ad9 volvió a salir con etiqueta inventada («DA/BOLE EAOKOZOI REACHNEATO»), **cuarta
    tanda seguida**, y el frasco del a-roll del c9 la trae quemada en cuadro todo el video;
  · el otro de ad5 se descartó por la **toma del gotero con la lengua afuera** (regla #5);
  · el clip de `LO QUE LO FABRICA` del c2 quedó con la formulación VIEJA («no es una falla de
    audición»), previa a la regla del 18-08 — se corrige regenerando ese clip;
  · el **c9 está filmado de noche** y choca con la regla del 18-08.
  Faltan los clips de c3, c7, c8 y c10 — **las cuatro rehechas el 19-08**: el **c10 dejó de ser un
  puntero** al EGC de dosis (que le habla al que ya compró y no entra en una tanda 100 % fría) y
  pasó a ser pieza propia — **EGC · ENUMERATIVA · «te acostumbraste»**, ángulo 4 de Gonza, constr.
  viral 95, la única EMOCIONAL de la tanda; el **c7 estrenó el prompt de COMENTARIO** (la captura
  de Luisa, que hasta ahora se improvisaba al editar) y sus 4 b-roll dejaron de estar todos en el
  mismo bloque; el c8 salió de la noche y el c3 quedó como estaba.

- **R43 y R44 REESCRITAS el 15-08 (checkpoint 2, tres órdenes de Leandro que ahora son REGLA):**
  (1) **los 20 hooks se reconstruyeron desde el banco viral** — constr. 65·01·10·68·32·15·63·62·
  26·17 (R43) y 84·27·92·15·09·76·64·94·61·99 (R44), ninguna repetida por tanda, columna
  «constr.» en la Matriz; (2) **Lalanne completo en 2/3** — fuera del cupo: R43 c6/c8/c10, R44
  c1/c2/c6; (3) **autoridades fuera de la cabina** (consultorio claro · oficina de noche ·
  junto a la camilla · sala de espera) y **gráficos con elemento nuevo** (diana · planta · curva
  impresa · banquito · tablero del auto · dos líneas) — los gemelos R43-c1~c3 se disolvieron
  solos al separar espacios. `variedad.py` aprendió camilla y estudio como escenas. Los 7
  controles en verde y `--fijar` re-asentado en las dos; PDFs regenerados.
- **R44 JUEVES — GUIONES CERRADOS, clips por generar** (10/10, 2026-08-15): quinto día del
  método — **dispositivo: EL TIEMPO**. Guión en `guiones/R44-JUEVES/mentra-r44-jueves-10.md`
  (**73 bloques · 25 prompts madre**), **los 7 controles de `qa_reno` en verde** y `--fijar`
  asentado. PDF en `Downloads/R44-JUEVES-guiones.pdf`. Matriz aprobada en checkpoint 15-08 con
  **cinco hooks cambiados por Leandro** (c3, c4 dictado «¿Todavía no probaste el Ginkgo?», c6,
  c8, c10). ⚠ **Tres CALCO LIBRE** (v16 92 % · v14 y v06 agotados) y **seis HOOK NUEVO** (los
  cuatro de Leandro + c1 —la semilla dictada colisiona con R40— + c9 —v17 agotado). El par
  **c1~c2 son gemelos declarados**: la misma cronología v03 dictada dos veces, ella en el living
  y él en el escritorio laboral; carteles SEMANA 1/2-3/4-5/6 **en edición** (`texto_pantalla.py`,
  blanca, fs 96), nunca prompteados. El **c10 estrena la base ANIMADO en el registro**: la hoja
  de Ginkgo 3D estilo pixar se presenta en primera persona (personificación v01, los compañeros
  como conjunto — la enumeración del v01 no se calca). El «día 30 sin pitido» del v03 tampoco
  (cura): el plazo va en **semanas, afirmando**. Falta: generar clips + b-roll **CEL3 · FRA4**
  (banco primero).
- **R43 MIÉRCOLES — GUIONES CERRADOS, clips por generar** (10/10, 2026-08-15): cuarto día del
  método — el día de las **cabinas y las autoridades**. Guión en
  `guiones/R43-MIERCOLES/mentra-r43-miercoles-10.md` (**76 bloques · 24 prompts madre**), **los
  7 controles de `qa_reno` en verde** y `--fijar` asentado. PDF en
  `Downloads/R43-MIERCOLES-guiones.pdf`. ⚠ **Gemelos declarados c1~c3** (dos cabinas Q&A que
  dicta la guía; la enfermera c2 va en el medio para que no queden consecutivos) y **dos
  colisiones de registro contra R41** (dualcast-QA en M65+ y M55-64) eximidas nombrando
  «registro». La enfermera del c2 explica por **cortisol, no estrógeno** (mecanismo muerto); el
  checklist del c8 son **formas de intentarlo** (de a uno · los siete sueltos · el gotero),
  nunca activos; c5 pizarrón (la mesita de luz que converge en un frasco) y c6 faceless 7=1
  (los tres caños al tanque) llevan **dibujos nuevos**, no los de los winners. `variedad.py`
  aprendió **RETÓRICA y PERSONIFICACIÓN** + props audífono/curva. Falta: generar clips + b-roll
  **RUEDA1 · CEL2 · FRA3** (banco primero).
- **R42 MARTES — EDITADA Y ENTREGADA (10/10, cerrada 2026-08-15)**: segundo día del
  método de explotación — pizarrón + 7 vasos + unboxing. Guión en
  `guiones/R42-MARTES/mentra-r42-martes-10.md` (**83 bloques · 29 prompts madre**), **los 7
  controles de `qa_reno` en verde** y `--fijar` asentado. PDF en `Downloads/R42-MARTES-guiones.pdf`.
  ⚠ **La guía pidió 4 winners sin texto calcable** (v12/v14 al 100 %, v17 80 %, v06 90 %): van
  con **`CALCO LIBRE:` declarado** (estructura, escenario y ritmo calcados; texto nuevo). El c1
  calca textual el **v18 intacto** (salda la deuda de R41-c5) y el c9 el v04 (53 % de fidelidad).
  ⚠ **v12 y v14 verificados por frame: son FACELESS de pizarrón verde** (la ficha los tenía mal)
  — eso dio la 3ª base sin excepción. **Los dibujos de los winners NO se calcan** (R29 ya los
  corrió enteros): el c3 dibuja **la canilla y las mangueras** y el c4 **los tres volúmenes y la
  línea que no baja** (cambiados el 13-08 por orden de Leandro).
  ⚠ **Dos colisiones de registro contra R41** (dualcast-QA en M45-54 y H55-64) — dictadas por la
  guía, **eximidas nombrando «registro»** y impresas en cada corrida. El hook del c4 va textual
  (dictado) con **`FRASE EXENTA:`** declarada en qa_cruzado.
  ⚠ **HOOKS REAJUSTADOS el 2026-08-13**, después de que Leandro relajara las condiciones: los diez
  estaban *inflados* respecto de la semilla que dicta la guía (cláusulas de síntoma/situación/salida
  metidas para cumplir «el síntoma en la PRIMERA oración» y «las tres patas»). **Ocho volvieron
  hacia su semilla; c9 y c10 ya estaban bien.** Los 7 controles siguen en verde y el PDF se
  regeneró. ⚠ **Dos revert dentro del reajuste**: el hook del **c4** vuelve a la versión reescrita
  —está documentado en el §223 del guión que R29, R40 y R41 ya gastaron la frase dictada— y el
  **c2/c7** conservan su fraseo propio por lo mismo. **La divergencia contra la semilla tenía DOS
  causas y solo una era la regla retirada** (ver memoria `relajar-una-regla-no-revierte-el-texto`).
  Falta: generar clips (los 29 prompts del `-avatar-bloques.md`) + el b-roll (7 en el spec; el 3D
  se busca antes en `_EXCLUSIVOS/` con `banco.py`).
  ⚠ **c2 EDITADO Y ENTREGADO el 2026-08-14** — 42,8 s · los tres frascos · a-roll puro, cero
  b-roll · `FINAL CLAUDE/r42-c2_talkinghead_tres-frascos_hombres55.mp4`. 7/7 bloques, la cuenta
  cierra, dos ediciones manuales de Leandro adoptadas. Dos hallazgos que quedaron en el sistema:
  **el motor escribe también las comillas** (la etiqueta salió «GiNKGO» con guillemets — ahora el
  prompt declara que van SIN comillas y hay gate) y **el subtítulo a `mv 470` tapaba el rótulo del
  frasco del medio** (subido a 700; memoria `subs-no-tapan-el-prop-que-argumenta`).
  ⚠ **c4 REHECHO TRES VECES MÁS el 2026-08-14 (noche) — estado FINAL: QA-DUALCAST · TIER LIST
  calcado del reel transcripto.** La secuencia (cada orden pisa la anterior): (1) *«prompt-avatar
  normal y aparte prompts imágenes de la tierlist»* — el tablero salió del prompt del avatar;
  (2) *«recuerda que es dualcast»* — yo había dejado caer la base del slot al convertir el
  formato: la pregunta de cada ítem la hace la VO masculina y ella juzga, dos últimos bloques sin
  VO; (3) *«no replicaste el guión/estructura»* — el guión estaba escrito desde los FRAMES:
  transcripto el reel con Whisper, la estructura real era otra (abre EN FRÍO sin intro · 7 ítems
  en orden MEZCLADO con la S al final · veredicto primero + aforismo · remate jugado con la VO) y
  se calcó bloque a bloque, 9 bloques ~60 s. **El tablero se genera por DERIVADAS ENCADENADAS**
  (`TIER1` vacío → `TIER2…TIER8`, prompt = sólo «añadir en la fila X <dibujo>», iconos jamás
  texto, cada una anclada en el estado ANTERIOR); el título «PARA EL ZUMBIDO» va como texto de
  edición. ⚠ Las 5 imágenes recibidas en `Downloads/ad4/tierlist/` siguen el guión viejo: los
  estados no sirven pero **las cartas sí** — recortadas en `_cartas/` con `armar_estados.py`;
  faltan generar **la tele y las orejeras**. Memorias `formatos-checklist-y-tierlist` ·
  `replicar-desde-el-hook` (el paso cero es transcribir).
  ⚠ **c4 EDITADO Y ENTREGADO el 2026-08-14 (noche)** — 58,0 s · 9/9 bloques ·
  `FINAL CLAUDE/r42-c4_dualcast_tierlist_mujeres55.mp4`. El overlay del tier list se compuso en
  edición (`ad4/edit/overlay_tierlist.py`: estados + tarjeta agrandada por ítem + título Poppins);
  los estados salieron del TIER1 generado + cartas recortadas. ⚠ Queda UN drift a propósito: el
  clip del remate dice «para que DESAPAREZCA el pitido» (familia de cura) — se regenera si molesta.
  **LAS 10 ENTREGADAS Y COMPLETAS** (c9 cerrado el 15-08: 65,8 s, dualcast del nervio, 10/10 bloques, con la card de comentario pegada en el hook). La tanda R42 no tiene pendientes. El c6 (15-08): 51,2 s, 8 bloques — Leandro sacó el hook del fajo y la pieza abre directo; el fajo igual vive en cuadro todo el video. El c7 (14-08, noche): 46,0 s, unboxing en el auto, jump cuts y cero música por molde, «aquí» corregido en subs, etiqueta con «LABS» deformado (patrón R40-c1, aceptado).
  ⚠ **REHECHAS LAS CINCO PENDIENTES el 2026-08-14 (tarde), por orden de Leandro** — ninguna tenía
  clips, así que el guión no estaba congelado: **c2 → FORMATO CHECKLIST** (los cinco frascos que
  se llenan, directo, sin arco Lalanne) · **c4 → FORMATO TIER LIST** (tablero S·A·B·C, **deja de
  ser faceless**) · **c6 → los estudios EN LA MANO, plano cerrado** (se fue la notebook: a ese
  tamaño la pantalla no se lee, verificado por frame) · **hooks nuevos en c6, c7 y c9** (el del c9
  era «pésimo»). Se ganó de paso **la caída del último par gemelo** (`c3~c4`): el día ya no
  declara ninguna excepción de variedad, sólo la del registro. Los dos formatos nuevos entraban
  por un punto ciego y quedaron dados de alta en `variedad.py`, `armar_bloques.py` y
  `qa_prompts_imagen.py` — memoria `formatos-checklist-y-tierlist`. 5 controles en verde; los dos
  rojos son los declarados (ritmo del c10, n-grama del c5), que miden texto YA filmado.
  ⚠ **REVISADA el 2026-08-13, antes de generar**, bajo la jerarquía FORMATO → HOOK → resto:
  gemelos de **7 pares a 1** sin tocar formato, winner, público, ángulo ni arco — dualcast a
  *cabina/pantalla · escritorio/notebook · consultorio/póster*, unboxing a *auto (caja sellada) ·
  cocina de noche · comedor con los tres frascos* (dinámicas reales: confesional · mono-tema ·
  demostrativa), c4 a **pizarra blanca** (el verde queda en c3). **4 hooks completados** (c1, c2,
  c3, c8 — el «esto te interesa» era bait) manteniendo el semilla dictado, y con **permiso del
  13-08** el pase fuerte: **c4 reescrito** (la guía lo dictaba textual pero R29/R40/R41 gastaron
  sus tres variantes — colisión eliminada, semilla al 86 %, chau FRASE EXENTA, cuerpo ajustado
  detrás) · **c1 con la edad del público** («cumplidos los sesenta y cinco», M65+) · c2 ídem en
  el cuerpo («pasando los cincuenta»). Amarillos de hook: 7 → 3. Y **el c1 cambió de EJE por
  orden de Leandro**: estrena **EL ESTUDIO QUE NO ENCUENTRA NADA** (⭐ del banco, nunca usado)
  sobre el formato v18 intacto — pizarra enumerativa que ahora enumera ESTUDIOS con tilde, 7
  pizarras redibujadas (lupa → vasitos → Ginkgo → escala), `HOOK NUEVO:` declarado y `qa_calco`
  con la excepción aprendida. `variedad.py` aprendió
  **cabina/pantalla/monitor** (leía `escena: —` en 9 de 10). 7 en verde, `--fijar`, PDF nuevo.
  Detalle y desviaciones declaradas (regla #5 de la guía ×escenario · posología · 7/7): §Estado de
  edición del .md. **Si se entrega, se dicen las tres.**
- **R41 LUNES — EDITADA Y ENTREGADA** (10/10, 2026-08-12/13): la primera tanda del
  **método nuevo** — la guía semanal (`Downloads/MENTRA_RENOVADA_SEMANAL_winners.md`) dicta
  **winner base + público + hook** por creativo, y nosotros calcamos. Guión en
  `guiones/R41-LUNES/mentra-r41-lunes-10.md` (**98 bloques**), 6 gates de `qa_tanda` en verde.
  **Los 18 videos base están en `Downloads/VIDEOS REFERENCIA/` (v01…v18)**, ya analizados; la
  estructura se lee con **`estructura_winner.py`**. Memoria [[winners-semana-18-videos]].
  ⚠ **Primera fórmula nueva de la casa** (Melisa · Ginkgo biloba · Selenio · B6 · B12 · B9 · D3):
  cuatro piezas (c5, c6, c7, c9) son «síntoma → activo» y hubo que **rehacer cada fila**, porque su
  cuerpo entero ES la lista de activos.
  ⚠ **R32 ya había calcado el v09 y R34 el v13** — el c8 y el c6 salían idénticos a piezas
  entregadas (63 y 37 frases). Se reescribieron **conservando la estructura y cambiando las
  palabras**; quedan 9 frases repetidas, todas hooks que la guía dicta. Memoria
  [[explotacion-choca-con-nuestras-tandas]].
  ⚠ **VARIEDAD va con EXCEPCIÓN DECLARADA** (bases + dinámica + gemelos): el método repite v11 ×2 y
  v10 ×2 a propósito. `variedad.py` ahora acepta esos tres ejes declarándolos por nombre.
  ⚠ **EL CALCO ESTÁ A MEDIAS Y `qa_calco` LO DEJA EN ROJO** (auditado 2026-08-12): la **estructura**
  calca bien en las 10 —base correcta, duración dentro de ±10 %, turnos de voz en off idénticos al
  original— pero **el texto es reescritura**: nueve piezas conservan **cero** de las frases que
  podían conservar. En seis está justificado (el winner ya lo gastamos: el v09 al 79 %, el v13 al
  85 %, el v16 al 92 %); **el que no tiene excusa es el c5**, que sale del **v18 — intacto, 17
  frases calcables y ninguna calcada**. Decisión de Leandro: o se acercan al winner (c5 primero,
  después c3/c1 y las tres frases de c8/c10) o va `CALCO LIBRE:` declarado en cada sección.
  Falta: bloques de avatar, prompts, PDF.
- **R40 DOMINGO — EN EDICIÓN, 2 de 10 entregadas** (2026-08-11): la tanda **calco de los winners**
  (mujeres **55-64**). Guiones en `guiones/R40-DOMINGO/` (**93 bloques · 23 prompts madre**);
  clips en `Downloads/DOM9/adN/` (`adN`=`cN`, verificado por diálogo) — **llegaron 5 de 10**.
  Finales: `FINAL CLAUDE/r40-c1_*` (55,6 s) y `r40-c2_*` (62,0 s), **estilo ENCUADRE-ACTIVO**
  (`build → escala_pass → subs → fx_pass --zoom 1.0`), a-roll puro con transición rápida en cada
  corte. **El b-roll no está generado** (los 14 clips de la PARTE 2).
  ⚠ **`--base` por pieza, el default no sirve:** cara cruda 20,5 % en el c1 y 15,6 % en el c2 →
  **1,10** y **1,38**.
  ⚠ **El c1 lleva el frasco en la mano desde `[QUÉ LLEVA]`** (4 de 8 tomas) **con la etiqueta
  inventada** — «MENTRA» bien, «LABS» deformado. No lo pidió el prompt: lo agrega Veo cuando la
  audioline nombra los activos (memoria `avatar-sin-gotero`). **Decisión pendiente de Leandro.**
  Dos gates quedaron rojos a propósito (VARIEDAD y CONTEXTO del c7, más `qa_cruzado`): son las
  **excepciones declaradas** en el .md, inherentes a calcar diez winners.
  Falta: el **PDF de presentación** y el cierre del índice.
- **CALENDARIO EDITORIAL (orgánico, NO es una renovación) — 1 de 12 entregado** (2026-08-11):
  Guiones de los 12 reels pendientes en `guiones/mentra-calendario-pendientes-12.md`, b-roll en
  `guiones/mentra-calendario-broll.md` (**33 clips, 3 por reel, UN estilo por reel**).
  **El reel 1 (`editorial/o1` → `FINAL CLAUDE/S1-Dom-Educacion-encuadre-activo.mp4`) está entregado
  y APROBADO: es la pieza patrón del estilo ENCUADRE-ACTIVO** (ver `SISTEMA.md` §12.bis).
  Faltan los **11 restantes**: guiones y prompts escritos, esperando clips.
  Al editarlos: el pipeline es `build → escala_pass → subs → fx_pass --zoom 1.0`, y lo único a
  decidir por pieza es el **`--base`**, que lo fija el prop más bajo que tiene que quedar en cuadro.
  ⚠ El calendario todavía trae la **dosis vieja** («2 a 3 gotas, una vez al día») en varios copys,
  incluso en posts ya ENTREGADOS.
- **R39 SÁBADO — EDITADA Y ENTREGADA** (10/10, 2026-08-09):
  Clips en `Downloads/SAB8/adN/` (`adN`=`cN`, verificado por diálogo), finales en
  `FINAL CLAUDE/r39-cN_*` (43,0 a 47,8 s), transición rápida en los 6 cortes de cada pieza.
  **Solo 3 inserts en toda la tanda**: el b-roll llegó **4 de 15** y el del frasco se descartó por
  **etiqueta con texto inventado** (2ª vez seguida, ya está en `_DESCARTADOS/`). El reloj de la
  madrugada traía **un brazo masculino** en una selfie de mujer y se salvó **recortando el tercio
  izquierdo** (`r39-MAD1_reloj-314-recortado.mp4`).
  ⚠ **El c1, el c2 y el c3 llevan el copy de ayer** — se generaron entre las 17:57 y las 19:18 y
  las correcciones cerraron 19:30-19:43: el c3 dice *«resignar»* en hook y cierre, y el c1 dice
  *«no se fue»* en el bloque del número. La hora del archivo es lo que lo delata.
  Ledger asentado (`r39-ad6`, `r39-ad10`) y los tres clips usados copiados a `_EXCLUSIVOS/r39-/`.
  **Los guiones:**
  `guiones/R39-SABADO/mentra-r39-sabado-10.md` + `mentra-r39-sabado-avatar-bloques.md`
  (**70 bloques · 10 imágenes de avatar · 15 b-roll**) · PDF `R39-SABADO-guiones.pdf` ·
  spec `_bloques-r39-sabado.json`. Público: **mujeres 65+** (SÁBADO 1 — **23 % de las ventas
  y el que más barato convierte**). Ángulo: **aguantártelo no es un diagnóstico**; hilo **LA
  FRASE QUE NO ERA UN DIAGNÓSTICO**.
  **El molde son TRES FÓRMULAS DE GANCHO VIRAL** que trajo Leandro en video (Lucía Germano,
  6,1 M · 1,2 M · 59,8 M): *«nunca hagas X»* (c9) · *«hice X y esto fue lo que pasó»* (c1) ·
  *«si vas a hacer X, primero mirá este video»* (c3). Van una vez cada una, con la
  construcción intacta; los otros 7 hooks son propios y ninguno repite construcción. Las tres
  quedaron dadas de alta en `variedad.py`.
  ⚠ El brief dice que la fonoaudióloga *«se puede revertir»* fue el #1 de la cuenta: se
  refuerza **el formato (la cabina, c2), no la promesa** — acá se dice «se puede acompañar».
  **El c4 nació VOX-POP y Leandro lo bajó** (2026-08-09, *«el 4 no lo hagas vox pop»*): pasó a
  **dualcast de vecina** (no autoridad) en la mesa del domingo — 1 imagen en vez de 3, y ahora
  **sí lleva CTA**. Es la tercera vez seguida que baja un formato sin cara o sin protagonista
  único (R34-c7 faceless, R38-c10 faceless, este), y deja la tanda en **2 bases**: la excepción
  va **declarada en el .md** y `variedad.py` la lee (ver §Reglas duras).
  **La coherencia imagen↔guión se resolvió ANTES de promptear** (6 de 10 la tenían rota):
  c2 sola en la cabina · c9 con la radio APAGADA · c10 de día y el antes en selfie · c1 con
  el frasco EMPEZADO · c7 él solo con las dos tazas · c4 en la mesa (el después) con el
  domingo en casa por b-roll selfie. QA: **5 controles en verde**, `--fijar`.
- **R38 VIERNES — GUIONES CERRADOS, clips por generar** (10/10, 2026-08-08):
  `guiones/R38-VIERNES/mentra-r38-viernes-10.md` + `mentra-r38-viernes-avatar-bloques.md`
  (**70 bloques · 9 imágenes de avatar · ~16 b-roll**) · PDF `R38-VIERNES-guiones.pdf` · spec
  `_bloques-r38-viernes.json`. Público: **adultos 35-44** (VIERNES 7 — **el único día de
  exploración**: 4,7 % de las ventas pero cuesta la mitad llegar; si no rinde se reasigna a 55+).
  **Pedido: más CONSERVADOR, el arco de los winners** — cero dinámicas nuevas, sin dispositivo
  formal. **Ángulo: «sos muy joven para esto»**, hilo *LA EDAD, DICHA Y DESARMADA* (de guión, no
  coreografía). Reparto pedido por Leandro: **2 unboxings · 2 autoridad · solo 2 testimoniales ·
  3 demostrativos · 1 faceless**, **sin pizarra**. El c10 estrena el **hook de número seco**
  («Cinco años.») en faceless con VO. Los dos dualcast (c3, c6) van con **5 preguntas + 2 tiradas
  del profesional solo** — la VO no pregunta en todos los bloques. QA: 4 controles en verde,
  `--fijar` asentado.
  **EDITADA Y ENTREGADA (10/10):** clips en `Downloads/VIE7/adN/` (`adN`=`cN`, verificado),
  finales en `FINAL CLAUDE/r38-cN_*` (41,5 a 64,6 s), **transición rápida en cada corte** en
  las diez. El **c10 se reescribió sobre la marcha** como réplica del winner de las 5 cosas
  (`r6m-c4_tele50`, mejor retención relativa 14,74 %): talking-head, 10 bloques, 64,6 s, con
  los números 1-5 en pantalla. Eso deja la tanda con **2 bases** (excepción consciente).
  ⚠ El b-roll del frasco se descartó por **etiqueta con texto inventado en foco**
  (`_DESCARTADOS/etiqueta-texto-inventado/`); entraron solo 2 inserts (c1 caja, c2 cóclea).
  ⚠ El c1 y el c2 llevan el **CTA/hook previos a las correcciones** — se generaron mientras se
  corregía el copy.
- **R37 JUEVES — EDITADA Y ENTREGADA** (10/10, 2026-08-08): `guiones/R37-JUEVES/mentra-r37-jueves-10.md`
  + `mentra-r37-jueves-avatar-bloques.md` (generado con `armar_bloques.py`, **70 bloques · 14
  imágenes**) · PDF `R37-JUEVES-guiones.pdf` · spec `_bloques-r37-jueves.json`.
  Público: **hombres 45-54** (JUEVES 6 — 7,3 % de las ventas). **Ángulo: el costado LABORAL**
  (nunca usado como puerta) — *el pitido te está cobrando horas de trabajo*. **Dispositivo: EL
  SONIDO DEL TRABAJO QUE PARA**. 2 dinámicas nuevas (EL REPETIME, LA PAUSA) + el c3 con el molde
  de l1 (dualcast QA autoridad con lámina) + mono-B12 (c9) + pizarra CONDICIONAL con dibujo nuevo.
  QA: 4 controles en verde, registro `--fijar` asentado.
  **Editada:** clips en `Downloads/JUE6/`, finales en `FINAL CLAUDE/r37-cN_*` (43,1 a 48,7 s).
  **A-roll puro con transición rápida en CADA corte** (el banco no tenía oído/sangre ni producto
  sin estrenar). ⚠ **Nombres de carpeta irregulares**: el c6 vino en `d6` y el c7 en `AD7` — los
  scripts barren `adN` y quedaron invisibles al QA. ✓ Pizarras y lámina con texto correcto en
  español. ✓ Takes duplicados descartados solos por el mapeo (c4, c9, c10).
- **R36 MIÉRCOLES — EDITADA Y ENTREGADA** (10/10, cerrada 2026-08-07): `guiones/R36-MIERCOLES/mentra-r36-miercoles-10.md`
  + `guiones/R36-MIERCOLES/mentra-r36-miercoles-avatar-bloques.md` (**17 prompts de imagen · 65
  bloques**) · PDF `guiones/R36-MIERCOLES/R36-MIERCOLES-guiones.pdf` (config `_pdf-r36-miercoles.json`).
  Público: **mujeres 45-54** (brief `Downloads/MENTRA_INFO_EDITOR_R31_v2.md`, MIÉRCOLES 5 — 10 % de
  las ventas y **el que mejor suma al carrito**). Avatares 38-45.
  **Molde: los WINNERS TALKING-HEAD de la cuenta** — 38-45 s, siete bloques, arco completo, b-roll
  donde suma. **Las diez al mismo largo**, sin piezas cortas.
  **Dispositivo del día: EL GESTO QUE PARTE LA PIEZA** — cada creativo tiene **un solo gesto
  físico** que cae donde el guión gira, y **el sonido de ese gesto es su pico**. Los diez son
  distintos. Sale de que la cuenta necesita picos (*«el ad viene muy bien, no tiene picos»*, R29) y
  de que **un pico no tiene por qué ser un corte**: un sonido fuerte y un cambio de postura hacen el
  mismo trabajo sin obligar a fabricar b-roll. Memoria [[pico-sin-corte-gesto]].
  Ángulo: **no te pido que dejes nada** (lo que toma hace lo suyo; ninguno va al oído) — es **la
  única formulación que no le dice que se equivocó**. R28 ya tocó este público con *«no es sumar
  otro frasco»*, que suena a reproche, y esta gente ya puso plata.
  **5 dinámicas nuevas, y 4 salen de material validado que nunca usamos:** EL TERCERO QUE NO VENDE
  (AQOB) · LISTICLE-INVERTIDO (AQM8) · EL CICLO (el estático del Drive) · LA MULETA (*taparlo lo
  alimenta*) · EL SWAP.
  **El b-roll baja de 20 clips a 4** y las imágenes de 27 a 17: **el prop vive en el plano** (los
  tres frascos, el ventilador, la notebook, el gotero están en cuadro desde el frame 0), así que no
  hay que fabricarlo. 18 inserts en diez piezas.
  ⚠ **La toma correcta del gotero YA ESTÁ en el banco y sin estrenar**
  (`4_PRODUCTO/PRODUCTO_FRASCO/Gotero_bajo_la_lengua_toma_correcta_r33.mp4`) — era el bloqueante de
  R32 y R33.
  ⚠ **Concesión consciente de encuadre:** van en plano **medio**, no cerrado — con la cara llenando
  el cuadro desaparecen los props, que son el dispositivo. Va contra lo que midió R33 sobre la
  competencia; si la tanda retiene peor, el encuadre es el primer sospechoso.
  QA: `qa_cruzado` **0** · `sync_bloques` **69/69** · `qa_prompts_imagen` **17/17** · el gate de
  RITMO quedó rojo en c2/c4/c6 y es la falsa alarma conocida (el .md refleja lo generado).
  **Editada:** clips en `Downloads/MIER5/adN/` (sin cruces, ad1→c1…), finales en `FINAL CLAUDE/`
  (39,7 a 47,9 s). **Transición rápida en cada corte** (slideleft/right alternados, 0,15 s) en las
  nueve piezas con 0-2 inserts; el c4 (3 inserts) sin transiciones. Los ítems 1-2 y el CTA del c6
  son de Leandro (cambiados al generar). ⚠ la lámina del c2 dice «THE INNER'L EAR» (inglés) ·
  los frascos del c1 salieron blancos lisos (imagen previa al retoque de carácter) · dos clips
  con «aquí» (c3, c4) corregidos en subs.
- **R35 MARTES — EDITADA Y ENTREGADA** (10/10): `guiones/R35-MARTES/mentra-r35-martes-10.md`
  + `guiones/R35-MARTES/mentra-r35-martes-avatar-bloques.md` · PDF
  `guiones/R35-MARTES/R35-MARTES-guiones.pdf`. Clips en `Downloads/MAR4/adN/`, finales en
  `FINAL CLAUDE/r35-cN_*` (37,4 a 47,2 s). Público: **hombres 55-64** (MARTES 4 — 14,6 % de las
  ventas). Ángulo: **te vendieron volumen para un ruido que no viene del volumen**. Dispositivo:
  **EL APARATO EN CUADRO**.
  ⚠ **Las carpetas venían cruzadas** (`ad9`→c8, `ad10`→c9) — se renombraron antes de armar nada.
  **Dos hooks los cambió Leandro al generar** (c8 y c10) y el .md refleja lo generado.
  **El c6 dejó de ser ANIMADO**: llegaron los clips del otorrino hablando, así que es autoridad con
  el 3D como inserts (OID1→OID7 en orden).
  **El gate de RITMO queda rojo en c8 y c10 y es falsa alarma** — medido sobre el audio, los cuerpos
  dan 9 % y 40 %; el motor no aceleró a nadie, hizo clips más cortos.
  **El c8 y el c9 llevan `slideleft` en el primer y el último corte**, no xfade: entre dos takes de
  la misma imagen la fusión no marca nada (10/255 de diferencia) y el desplazamiento sí (pico de 5
  a 48). Pendiente: 3 b-roll que nunca llegaron (AUD3, AUD4, ETI1) — ninguna pieza los necesita.
- **R34 LUNES — ENTREGADA** (10/10, hombres 65+): todo en `guiones/R34-LUNES/` · clips `Downloads/LUN3/`.
  Pendientes: hook del c3 fuera de brief · acento del c1 · `fx_pass` en nueve de las diez.
- **R33 DOMINGO — EN EDICIÓN** (generados 1,2,3,5,6,10 · faltan 4,7,8,9): `guiones/R33-DOMINGO/` ·
  clips `Downloads/DOM2 MENTRA/`. Falta generar la lista de la PARTE 2 del .md (el gotero ya está).
- **R32 SÁBADO — ENTREGADA** (10/10, mujeres 65+): `guiones/R32-SABADO/` · clips `Downloads/SAB1 MENTRA/`.
  Pendiente de copy: los 6 bloques de toma dicen «quince y quince» pero nunca «30 gotas».
- **R31 DOMINGO — ENTREGADA** (10/11, falta el faceless de Ginkgo): `guiones/R31-DOMINGO/` · clips
  `Downloads/RENO 29-7 MENTRA/`. ⚠ el banco se quedó sin cierres de producto (siete piezas reusan uno de R26).
- **R30 SÁBADO — ENTREGADA** (10/10): `guiones/R30-SABADO/` · clips `Downloads/RENO 28-7 MENTRA/`.
- **R29 VIERNES — ENTREGADA** (12/12): `guiones/R29-VIERNES/` · clips `Downloads/RENO 27-7 MENTRA/`.
- **R28 JUEVES — escrita, sin editar** (12/12): `guiones/R28-JUEVES/`.
- **R27 MIÉRCOLES — cerrada** (12/12, los 2 mejores ROAS de la cuenta: 4,61 y 4,01): `guiones/R27-MIERCOLES/`.
- **R26 LUNES / MARTES** (10 c/u): `guiones/R26-LUNES/`.
- **Comparativa de las 4 últimas tandas** (qué se repite y qué no): `Downloads/MENTRA-comparativa-4-renovaciones.pdf`.
- **Tanda R18** (público por día). Guiones domingo (9 avatares): `guiones/R18-DOMINGO/mentra-r18-domingo-9avatares.md`.
- **Réplicas de 4 ads competencia** → Mentra: `guiones/mentra-replicas-4ads.md` (+ análisis en `analisis/`).
- Muchos guiones/lotes en `guiones/` (Mentra renovación, reason-why, Zilvora g1-g10, etc.).
- Banco b-roll Mentra en `MENTRALABS B-ROLL/` (**521 clips de material**, 22 % sin estrenar) con
  `_ledger.py` (no repetir clips entre videos) y **`banco.py`** — el atajo del día a día:
  `banco.py buscar <q>` da rutas listas para el job.json **priorizando lo nunca usado** ·
  `indice` (→ `_INDICE.md`) · `contactos` (una hoja de frames por carpeta en `_CONTACTOS/`) ·
  `qa` (5 gates de salud) · `reparar-ledger`. **Los clips se MUEVEN, nunca se RENOMBRAN:** el
  resolver de `build.py` es por basename recursivo, así que mover no rompe proyectos y renombrar sí.
  ⛔ **Al publicar una tanda son TRES pasos, no uno** (2026-08-12, **el tercero se agregó el
  2026-08-31**): **copiar** el b-roll generado a `_EXCLUSIVOS/rNN-/` con el basename intacto ·
  **asentarlo** en el ledger · y **`python banco.py indice`**. R40 tenía sus 12 clips sólo en
  `Downloads/DOM9/b-rolls/` — invisibles para `banco.py`, para la guarda de `build.py` y para la
  tanda siguiente.
  ⛔ **El tercero no es cosmético: `banco.py buscar` y `qa` leen `_INDICE.json`, NO el disco.** Un
  clip copiado sin reindexar no aparece en ninguna búsqueda, que es justo lo que el banco viene a
  resolver — y el `qa` sigue midiendo el banco viejo (marcaba 521 clips y señalaba en rojo un
  archivo ya movido). Pasó con los 27 clips de R53, copiados y asentados el mismo día: quedaron
  invisibles hasta reindexar, y ahí el banco pasó a **647 clips**.
  ⚠ **Y para encontrar b-roll que vive FUERA del banco, el chequeo que manda es el `job.json`**,
  no el inventario por duración y silencio: todo clip declarado en `broll` tiene que estar en el
  banco. El filtro de «mudo» deja afuera el b-roll **con sonido ambiente** —el `ugc_202608280022`
  de R50-c8 mide −40 dB y es un insert entregado—, y encima `ffmpeg -v error … volumedetect`
  **no imprime nada** (su resumen sale a nivel *info*), así que la medición vuelve vacía y todo
  parece mudo. Memorias `mentra-broll-ledger` · `publicar-al-banco-son-tres-pasos`.

