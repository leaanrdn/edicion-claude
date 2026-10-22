# TRANSICIONES RITMO SONIDO

> **Leer cuando:** TRANSICIONES (luz / whip), RITMO de estímulos, SFX, apertura, niveles de voz y música.
> Texto completo de cada regla, movido de `CLAUDE.md` el 2026-09-25 (ahí queda UNA línea por regla).
> Si una línea de `CLAUDE.md` y este texto discrepan, **manda este texto**. Regla nueva de este tema → acá.

- ⛔ **SÓLO SE USAN DOS TRANSICIONES — LA LUZ RÁPIDA Y EL WHIP ESPEJO** (Leandro, 2026-08-23:
  *«que únicamente se utilicen en edición: transición rápida de luz, y whip espejo»*). Estandarizado
  en todo el pipeline, no sólo en R47:
  | # | transición | dónde | cómo |
  |---|---|---|---|
  | 1 | **rápida de LUZ** (light-leak cálido **2,4×** screen-RGB — era 1,8× hasta el 03-09; `fx_pass.py` `SPEED = 2.4`) | **en TODOS los cortes** — es el default | `fx_pass.py --every 1`, después de subs |
  | 2 | **WHIP ESPEJO** | **acento**, en los giros narrativos | `whip_espejo.py`, ANTES de subs |
  **El corte del build va SECO:** `"transitions": false` en el `job.json` — `armar_job.py` ya lo
  emite así y **`build.py` corta** si el job trae otra cosa (mensaje «transitions RETIRADO»), con
  excepción declarada `"transiciones_legacy": true` para **re-renderizar una pieza ya entregada**
  sin cambiarle la duración ni correr los subtítulos.
  ⛔ **Retiradas:** todo `xfade` (slideleft · slideright · dissolve · smoothleft/right · smoothdown/
  up · horzopen · circleopen/close), el fade a blanco y el flash, que ya estaba prohibido.
  ⛔ **Y HAY FORMATOS DONDE EL WHIP NO ENTRA: EL ANIMADO Y EL FACELESS DE PIZARRA/PIZARRÓN VAN
  SÓLO CON LUZ** (Leandro, 2026-08-23: *«los animados y faceless pizarra/pizarrón SI O SI
  TRANSICIONES SOLO DE LUZ»*). No es preferencia de un día: en esos dos el corte **no cambia de
  plano**, cambia el DIBUJO o entra un personaje sobre la misma escena — el whip existe para
  esconder un cambio de encuadre y ahí no hay ninguno que esconder, así que barre lateralmente un
  cuadro que se quedó quieto y **el cambio que sí importa queda tapado por el barrido**. La luz
  hace lo contrario: marca el corte sin mover el cuadro, que es justo lo que esos formatos
  necesitan para que se lea qué se agregó. En la práctica: `transitions: null` + `fx_pass
  --every 1` y **nunca `whip_espejo.py`** en una pieza animada o de pizarrón.
  ⛔⛔ **RÉPLICA: DESCANSO VISUAL — no se replican TODOS los planos de la referencia cuando nuestro VO es mucho más corto**
  (Leandro 02-10, R68-c3: la ref dura 145 s y nuestro VO ~75 s → 52 clips de ~1,4 s): *«pueden existir clips que pasen
  rápido pero no tantos por mucho tiempo; debe existir un momento de descanso visual y, fundamental, que haya lectura
  apropiada de lo que sucede visualmente; si no, el espectador se va»*. Al repartir planos de la ref entre los bloques:
  **ráfagas de ≤3-4 clips rápidos (≤2,2 s) alternadas con planos sostenidos de 2,5-4 s** que dejan leer; se eligen los
  planos que siguen la voz y la estructura de la ref, y cada plano que sale se declara `PLANO FUERA: <ref> plano N — motivo`
  (numeración del preflight; el gate `planos_vs_prompts` cruza por tiempo). Se calcula con la duración estimada de la voz
  (chars del texto sobre la duración del VO) ANTES de listar clips a generar: el objetivo es generar MENOS. R68-c3: 52 → 33.
  ⛔⛔ **Y AL REVÉS: referencia de b-roll (VO) con MENOS texto que nuestro guión → se AGREGAN planos que cubran el
  guión** (Leandro 03-10: *«si el video de referencia b-roll tiene menos texto que el guión, es necesario implementar
  más planos que cubran el guión»*); nunca estirar ni repetir los planos de la ref para llenar (R68-c2: jj2 dice
  90 palabras, nuestro guión 144 → 9 planos estirados a 37 s con 5 repeticiones). Cuenta: nuestra VO dura lo que
  tardaría la voz de la ref en decirla (palabras ÷ sus palabras/s) y se cubre al RITMO DE CORTE de la ref (su largo
  medio de plano) → clips necesarios. Los planos nuevos siguen el ESTILO de la ref (mismo personaje, mismos estilos de
  plano) y cuentan lo que dice la frase que cubren. Lo mide `planos_vs_prompts.py` (en `qa_reno`, «⚠ GUIÓN MÁS
  LARGO … agregar N plano(s)»); una excepción a propósito: `CLIPS DECLARADOS: cN — motivo` en la sección de la pieza.
  ⛔⛔ **RÉPLICA: LOS CORTES SE HACEN COMO LOS HACE LA REFERENCIA, aunque choque con «luz en todos
  los cortes»** (Leandro, 2026-09-23, R64-c2/`tinn4`: *«tantas transiciones en tan corto tiempo son
  un problema»* → *«como sea la referencia, hazlo igual»*; volvió a pasar el 01-10 en R68-ad1 porque
  la regla vivía sólo en memoria: 11 luces contra CERO de `jj1`). Antes de editar una réplica se
  MIDEN los cortes de la referencia, en texto:
  `ffmpeg -t <dur> -i <ref> -vf "select='gt(scene,0.12)',metadata=print:file=-" -an -f null -`
  → un `pts_time` aislado = corte SECO; 3-5 cuadros seguidos a <0,3 s = transición. Se replican
  cuatro cosas: (1) el tipo de transición (cero luces → `fx --every 0 --solo-apertura`; la apertura
  no se quita); (2) qué hay a cada lado del corte — si la referencia nunca corta a-roll contra
  a-roll, cada unión de tomas nuestra se TAPA con un b-roll a pantalla completa (en pantalla
  dividida el a-roll de arriba sigue a la vista y el salto se ve); (3) el LARGO de cada b-roll
  (el de la referencia, no el techo de 3 s de la casa); (4) el aire de a-roll solo entre b-rolls.
  (Descanso visual: ver el bloque «RÉPLICA: DESCANSO VISUAL» más arriba; se verifica también con `/ritmo` / `qa_ritmo.py`.)
  ⛔⛔ **EL SONIDO DE APERTURA JAMÁS SE QUITA** (Leandro, 2026-08-25, después de que yo lo sacara
  por leer de más un «no los quiero»). **No es una preferencia: es lo único de audio que nunca se
  toca.** El whoosh del frame 0 acompaña el zoom-out y es lo que hace leer la apertura como una
  entrada; sin él la pieza arranca muda y el zoom parece un error de encoding.
  ⚠ **La trampa está en el lenguaje, no en el comando.** Cuando la orden es «sacá los sonidos», el
  de apertura **no está incluido nunca** — hay que preguntarlo o dejarlo. `fx_pass --no-audio`
  existe para MimoPet y para casos declarados; en Mentra el flag es **`--solo-apertura`**.
  ⛔ **Y LAS TRANSICIONES VAN MUDAS — sólo suena la APERTURA** (Leandro, 2026-08-24: *«eliminar
  sonidos de transiciones, sin contar apertura»*). Queda el **whoosh del frame 0**, que acompaña
  el zoom-out y por eso tiene referente visual; se van el whoosh de cada luz y el **Bell** del
  remate del hook. El motivo está medido en `/ritmo`: **la luz YA es un estímulo ALTO**, y sumarle
  un sonido en el mismo instante no aporta, satura — en una pieza con un corte cada 1,8 s son 20
  golpes de audio compitiendo con la voz sin decir nada. `fx_pass.py --solo-apertura`, que es el
  **default de la casa** desde esta fecha (el whip ya iba mudo por diseño).
  ⚠ **Las dos NO se apilan en el mismo corte**: el whip esconde el corte en su propio pico de
  velocidad y una luz encima le tapa el mecanismo. El corte con whip sale de la luz con
  **`fx_pass --salvo <t…>`**, que además lo deja **mudo** — el whip va sin whoosh por diseño.
  ⛔ **Y NUNCA DOS LUCES A MENOS DE 2 s** (Leandro, 2026-09-22, sobre R64·c1: *«no poner 2
  transiciones cada 2segs; remover transición de luz 0:26-0:27»*). Cuando dos takes cortos se
  tocan, las dos luces se leen como **un parpadeo** y el segundo corte se pierde dentro del
  destello del primero — o sea que la luz deja de hacer lo único que vino a hacer. Es la regla de
  `/ritmo` («máx. 3 estímulos ALTOS en 1 s») en el único caso donde **el motor los genera solo**.
  **Gana la PRIMERA** (la que abre el bloque nuevo) y la de atrás va seca. Ya es el **default de
  `fx_pass.py`** (`MIN_SEP = 2.0`, se apaga con `--min-sep 0`) y lo imprime en cada corrida.
  ⚠ **No va con `--salvo` a mano**: eso depende de que alguien mire la lista de luces pieza por
  pieza, y lo medido es que nadie la mira — el defecto llegó al entregable.
  ⚠ **Cambia el default del PASO 6 del runbook**: era `--every 0` («el build ya puso la transición»)
  y ahora es **`--every 1`**; con `--every 0` la pieza sale con **todos los cortes pelados**. Y el
  «1 luz cada 2 cortes» de 2026-08-09 queda derogado — era la mitad que el slide no cubría.
  ⭐ **Lo que se arregla de paso:** sin xfade desaparecen el **truncado silencioso**
  (`xfade-un-frame-trunca`), el choque **inserts + transitions** (`build-inserts-sin-transiciones`)
  y el **corrimiento de subtítulos** — los tiempos del `timeline.json` pasan a ser los del video, sin
  la resta de `trans_dur` que pedía `transicion-invisible-mismo-plano`.
  Memoria `transiciones-las-dos-unicas`.
- `/ritmo` — **el TIEMPO**: cuándo entra, con qué nivel de estímulo y cuántos seguidos.
  ⛔ **El umbral son DOS ventanas: máx. 2 estímulos ALTOS en 0,5 s Y máx. 3 en 1 s**
  (la corta no ve el «2 y 2»), y después hace falta un MEDIO o
  **1,5 s de BAJO**. ALTO = sonido · transición · zoom SECO · gráfico que aparece;
  MEDIO = zoom lento distendido (sostiene la permanencia del encuadre). **Dos estímulos a
  menos de 0,12 s son UN golpe** — y un golpe con 3 canales no satura, desperdicia.
  ⛔ **Y EL SONIDO NUNCA VA SOLO**: todo SFX cae junto a una transición, un gráfico, un texto
  destacado o un zoom. Solo = golpe sin referente (el oído avisa y el ojo no encuentra qué).
  Es el otro borde de la misma regla: solo = falla · +1 visual = correcto · +2 = desperdicio.
  ⛔ **Y LO QUE SE ALINEA ES EL ATAQUE DEL SFX, NO LA MUESTRA 0 DEL ARCHIVO** (2026-09-22):
  `click.WAV` trae **47 ms de aire adelante**, así que pegarlo en el corte deja el golpe tarde.
  El onset se mide sobre el propio asset y se resta. `IMPREVISTOS.md` §1.
  Ventana de acompañamiento −0,28/+0,15 s (el sonido ANTECEDE al visual). Medido en el G6:
  **23 de 43 sonidos van solos**.
  **Y el zoom SECO** (reencuadre sin animación) sólo tiene dos formas: **efímero** (≤3
  palabras de un concepto) o **mantenido** (una oración) — el medio no existe.
  Gate `qa_ritmo.py`. Primera corrida sobre el G6: **62 golpes altos en 74,6 s, uno cada
  1,2 s** — y **los zooms eran el 12 %**; el 70 % son SFX. Memoria `skill-ritmo`.

⛔ **Y un recurso sólo existe mientras HACE algo** (19-08): el recorte persona/fondo va
  **sólo en los instantes con algo detrás** — y **«detrás» es una MEDICIÓN, no una capa**:
  se comprueba que la caja del elemento solape con el alfa de la persona. Los tres takeover
  del G6 daban **0,0 % de solape** (terminan en y=356-414, la cabeza empieza en y=517). El
  recorte pasó de **23,3 s → 11,1 → 6,0**. Si sacarlo no cambia un píxel, no está: está
  encendido, y lo encendido sin función sólo puede fallar. Memoria
  `recorte-solo-cuando-hay-algo-detras`.

**Subtítulos:** subs u7 en /edicion-aroll · `/subtitulos-lumina` (blancos jerarquía-por-tamaño).
**Docs de FORMATO, para enseñar el estilo afuera (2026-08-30):** `analisis/MENTRA-PIZARRA-FACELESS-como-se-hacen.md`
(las 8 reglas + 4 guiones completos con sus prompts de pizarra + las dos escuelas de dibujo:
esquema vs. comparación) y `analisis/MENTRA-ANIMADO-Y-PIP-como-se-hacen.md` (animado de elenco ·
3D cinematic · doctor PIP, con el croma) y **`analisis/MENTRA-3D-CINEMATIC-GOLDEN-como-se-promptea.md`**
(2026-08-31 — el PROMPTEO del estilo dorado: la cola fija, el par A/B, los 20 prompts de R40-c7 y
el contraste contra `3d digital representation`, que es el que se confunde). Son
**autosuficientes**: se le pegan a otro modelo sin el repo. ⚠ Los tres traen una sección de **qué
NO copiar** de las piezas viejas — los pizarrones de R27 son los dos mejores ROAS de la cuenta y
aun así tienen dosis, fórmula vieja y activos enumerados uno por uno.
⚠ **Y el doc del 3D corrige el corpus que documenta**: los 20 prompts de referencia miden **47
palabras de media** (cola 23 + cuerpo 24) contra el tope de 40 de la casa —son de antes de esa
regla, y sólo 1 de 20 entra—, así que el doc trae la **cola comprimida de 16 palabras** que deja
24 para el cuerpo. Al enseñar un corpus viejo hay que decir en qué dejó de cumplir.
**Análisis:** `/analizar-anuncio` (desglose para replicar; mide encuadre/movimiento con YOLO+optical
flow) · `meta-ad-analyzer` (métricas Meta).

**Alias (nombres viejos → dónde vive ahora):** mentra-labs-brand, zilvora-brand → `/marcas` ·
ugc-avatar-prompts, ugc-dualcast, 3d-animated-prompts, 2d-cream-prompts → `/prompteo` ·
ruta-edicion-aroll, ugc-aroll-ad, mentra-broll-choreo, transiciones → `/edicion-aroll`
(scripts: `edicion-aroll/build.py`, `subs.py`, `qa.py`, `scripts/suggest_broll.py`,
`scripts/broll_map.py`, `assets/lightleak-calido.mp4`) · animado-doctor-pip → `/croma-pip` §2.
Si una memoria o doc viejo nombra una skill vieja, resolvé con esta tabla.

- ⛔ **NIVEL: voz `loudnorm=I=-14` fijo · música `music_lufs` −32** (18 LU bajo la voz, relativo a
  la voz y **no** absoluto por canción; venía en −45 = inaudible). Una canción de `MUSIC/monton/`
  **por video, sin repetir en la tanda**. `IMPREVISTOS.md` §2.
  ⛔ **RENOVADA que replica una REFERENCIA con música → la música es LA DE ESA REFERENCIA, sin la voz**
  (Leandro 30-09, R68: «jj3 en el c3, jj6 en el c6, jj7 en el c7, y así»; pisa tono/`elegir_musica` y la de
  `monton/`). TODO en un paso al recibir las referencias: `.venv-voz/Scripts/python
  scripts/musica/musica_referencias.py Downloads/RNN` (clasificador AST por tramos; ⛔ NO por volumen: jj1 sin
  voz daba −26 LUFS y era ruido de ambiente; SIN MÚSICA → esa pieza va con `monton/` por tono; «⚠ PARCIAL» =
  música sólo en un tramo, el resto ruido/hum → confirmar con Leandro; en R68-jj6 (música sólo al inicio) dijo
  «está bien»: va TAL CUAL, como la referencia; con música → `MUSIC/referencias/RNN-<ref>.wav` + `_referencias/_musica.json`, que
  `editar.py` usa solo y avisa `!! MÚSICA` si falta). Trae los SFX de la referencia: aprobado así.
  ⛔⛔ **Música MÁS CORTA que el video → NO se loopea ni se extiende: suena UNA vez, su final baja con un DEGRADÉ
  de volumen progresivo y el resto del video va SIN música** (Leandro 03-10: «si la musica dura menos, simplemente
  deja el resto que dure el video sin musica… pero el final de la musica ponle un degrade de volumen progresivo»).
  Lo hacen solos `build.py::music_mux`, `build_av.py`, `pausa_sfx.py`, `marco_pip.py` y `voz_fv4_en_base.py`:
  degradé de `music_fade_s` (default 3 s, en el job o el storyboard) que termina en el último cuadro de la pista.
  Hasta el 03-10 `build.py` la loopeaba y `build_av.py` la extendía con crossfade contra sí misma (R68-ad2).
  ⛔⛔ **ANTES del degradé: música de la referencia CORTA para nuestro guión → se IDENTIFICA la pista** (Leandro
  03-10 noche, R68-c2: «si la musica queda corta con respecto el guión (te das cuenta con la diferencia de palabras
  de cada guión), debes buscar/identificar el nombre de la pista»). Señal: nuestro guión tiene MÁS PALABRAS que el
  transcript de su referencia (`_referencias/edit/transcripts/`), o el motor imprime «⚠ MÚSICA CORTA». Comando:
  `.venv-voz/Scripts/python scripts/musica/identificar_musica.py MUSIC/referencias/RNN-<ref>.wav --sin-separar --completo`
  (Shazam, gratis; si da «SIN RESULTADO» = stock que Shazam no tiene → decírselo a Leandro). Se le dice a Leandro
  el NOMBRE y DESDE QUÉ SEGUNDO sigue la canción (el `offset` de Shazam por ventana: segundo de la canción =
  segundo del archivo + constante; R68-jj2 = «Captain» — One Easie, 0:01-0:26). ⛔ Pista comercial → Claude NO la
  baja de YouTube/Spotify: la consigue Leandro; si trae OTRA pista (R68-c2: `Raw_Vibrations_-_Epic_Piano_Inspiration.mp3`,
  Re menor 108 BPM contra Si menor ~92 de jj2) se REEMPLAZA la música entera (`"music"` del storyboard/job,
  `editar.py --desde build --hasta fx`), no se empalma en otra tonalidad. Sin pista completa → el degradé de arriba.
  De a UNA separación por vez (dos a la vez = CUDA out of memory / CUBLAS).
  🎵 **Y QUÉ canción va con QUÉ pieza sale del TONO del guión** (`scripts/musica/elegir_musica.py`), y los
  ⛔ **cortes, entradas de b-roll y demás van SOBRE EL BEAT — el beat es LA referencia**; algunas pocas
  veces, a propósito, el corte JUEGA con él (justo antes o justo después, 40-160 ms; ~1 de cada 5, nunca
  dos seguidas). Lejos del beat no es jugada, es desenganche (`cortes_al_compas.py`, corre en `qa_final`).
  Leandro 2026-09-26 — pisa el «orden y sorpresa / nunca todo al beat» del 24-09 · `TOOLING.md` §scripts/musica.
  ⚠ Medido 26-09: en R65 sólo ~12 % de los cortes caía en beat (= azar); en a-roll el motor todavía no
  alinea (los cortes de take los dicta la voz y `--ajustar` sólo mueve `compose.json`).

## Réplica: la música entra donde entra en la referencia (Leandro 05-10)

**Qué:** en una réplica, el momento en que ENTRA la música se copia de la referencia, igual que los cortes. R70-ad4 (G4): el plano 1 es el médico hablando SIN música; la música arranca con el corte al plano 2 (sillón). Nosotros pusimos la pista de G4 bajo la voz del médico a −32 y la continuamos en el sufijo: mal. **Cómo:** (1) al preparar la ficha, mirar en la referencia dónde arranca la música (`_musica.json` da tramos gruesos de 10 s; para el punto exacto, `scripts/musica/identificar_musica.py` o medir la energía de la pista aislada `MUSIC/referencias/<ref>.wav` por plano) y escribirlo en DECISIONES; (2) el tramo sin música va sin música (el job del a-roll sin `music`); (3) en el plano donde entra, la pista arranca desde su segundo 0 (o desde el segundo en que suena en la ref), con `prefijo_sufijo.py` `"post": {"musica": true, "musica_offset": 0, "musica_lufs": <nivel de la ref sin voz>}`; (4) el tramo hablado de la ref no se cuenta al aislar/medir la música (no hay música ahí). Vale para cualquier tramo sin música de la ref, no sólo el primero. (Leandro 05-10: «en R70-ad4, la música empieza en el segundo clip, en el primer clip la persona está hablando por lo tanto no debes tener en cuenta. esto para futuro.»)

**⛔⛔ La música se BAJA mientras suena NUESTRO clip que habla (Leandro 05-10, aclaración sobre R70-ad4/ad5):** «si identificás que hay un clip que habla en el video de referencia, cuando extraigas la música (si es que hay), recordá en edición bajarle el volumen a la música en el momento que coloques el clip que yo generé/repliqué de persona que habla». O sea: la regla se aplica sobre NUESTRA línea de tiempo, no sobre la de la ref. Mientras suena nuestro a-roll (todo el tramo con voz, también si encima va un b-roll/3D), la música queda prácticamente apagada (job del a-roll sin `music`, o −60); suena en los tramos mudos (prefijo/sufijo, slideshow) al nivel de la ref sin voz, entrando y saliendo con los cortes, con `musica_offset` en una parte de la ref sin voz (R70-ad4: la música arranca con el clip 2; R70-ad5: el sillón toma la música del sillón de G5, 11,10 s). Al armar la ficha: marcar qué planos nuestros hablan y escribir «música apagada en X-Y s».
**Complemento — la pista cruda trae la voz de la ref:** la separación de `musica_referencias.py` deja restos de la voz de la ref en la pista de «música»; en los planos donde la ref es a-roll esos restos SE OYEN (medido: R70-G5 0-4 s −13,8 LUFS = voz, música real ≈ −34; R70-G4 0-4 s −18,7 con el médico hablando). Además engañan la normalización: el LUFS integrado de la pista lo dominaba la voz y la música real quedaba ~17 dB más baja que el objetivo. Los planos a-roll ya están identificados (doc de producción / auditoría): **`scripts/musica/musica_sin_aroll_ref.py <T> <ref>`** baja −45 dB esos tramos (rampas de 0,15 s) y escribe `MUSIC/referencias/<T>-<ref>-sin-aroll.wav`; si la auditoría no marca el a-roll (G4 plano 1 figura «broll» y el médico habla), `--tramos 0-4.05`. Esa pista es la que va en `_edicion.json`/job y en `prefijo_sufijo.json` `musica`; en un tramo mudo nuestro, `post.musica_offset` (o el inicio del prefijo) en una parte de la ref SIN a-roll — si cae en un a-roll bajado, suena un hueco. Verificación: ebur128 por tramo + Whisper sobre el entregable sin palabras ajenas al guión. (Leandro 05-10: «en el doc de producción me diste el bloque a-roll, donde la persona habla, por lo tanto SÍ lo identificaste. NUNCA JAMÁS se debe escuchar un clip a-roll de video de referencia, lo solucionas bajando el volumen en ese momento de la música que extrajiste.»)

- ⛔ **MÚSICA DESCARTADA (Leandro 07-10: «la musica que te dije que quitaras no la uses más»)**: `90sHiPHoP.WAV` quedó PROHIBIDA (Leandro la cambió por `MUSIC/Funky Day.WAV` en R4-MADRE ad4). Se movió a `MUSIC/_descartadas/` para que `elegir_musica.py`, `editar.py` y los agentes no la vuelvan a tomar del pool `monton/`. Toda pista que Leandro pida sacar va a `_descartadas/` en el momento, no sólo se cambia en esa pieza. (Leandro 07-10: «la musica que te dije que quitaras no la uses más»)

## Sonido sobre el b-roll: tinnitus y ambiente (Leandro 08-10)

(08-10, Leandro: «y que el primer clip sea con este sonido tinnitus «Tinnitus 4 4000 Hz Tone.mp3». tambien añadir sonido background sutilisimo que acompañe alguno de los clips entre 0:12 y 0:20») Dos sonidos sobre el b-roll del ENTREGABLE, en toda pieza con a-roll: (1) TINNITUS: el primer b-roll que cubre una mención de pitido/zumbido/tinnitus (si ninguno la cubre, el primero de `pitido/first pitido/`) lleva el tono de 4000 Hz de Leandro (`SONIDOS/tinnitus-4000hz.mp3`, copia de `Downloads/Tinnitus 4 4000 Hz Tone.mp3`) durante TODO el clip, fade 0,06/0,25 s, 12 dB por debajo de la voz de ese tramo. (2) AMBIENTE SUTILÍSIMO: UN b-roll que cae entre 0:12 y 0:20 suena con su PROPIO audio (el ambiente que trae el clip de Veo; 36 de 40 clips del banco lo tienen), 26 dB bajo la voz, fade 0,2/0,3 s; se elige el de más solape con la ventana, con audio ≥ −50 dB y sin cara en el índice local si se puede (un clip con persona puede traer habla generada); nunca el mismo del tinnitus ni la endcard. Nivel = RMS de los 50 ms más fuertes de la voz en el tramo (como `sfx_cama.py`); la mezcla de la pieza NO se toca (si la suma pasa 0,95, se bajan sólo los agregados en bloques de 10 ms). Respeta los canales del entregable (los FOUNDER son MONO: pasarlos a estéreo en ffmpeg bajaba 3 dB toda la pieza, medido R4-ANG ad1). Herramienta `scripts/componer/sonido_broll.py <pieza> <entregable>` como 2.º comando del paso `fx` de `editar.py` (toda corrida que rehace el entregable lo vuelve a poner); `_edicion.json` `"sonido_broll": false` lo apaga, o un dict `{tinnitus_db, ambiente_db, ventana, tinnitus, ambiente}`. Idempotente (`edit/_sonido_broll_base.mp4` + `_sonido_broll.json`). ⚠ `parche_ventana.py` re-mezcla el audio entero: después de un parche, volver a correr `sonido_broll.py`. Alcance v1: a-roll; VO sobre b-roll y slideshow fuera. Muestra: `Downloads/MUESTRA-sonido-broll-R4ANG-ad1.mp4`. (Leandro 08-10: «y que el primer clip sea con este sonido tinnitus "C:\Users\user\Downloads\Tinnitus 4 4000 Hz Tone.mp3". tambien añadir sonido background sutilisimo que acompañe alguno de los clips entre 0:12 y 0:20»)

## Zoom — vocabulario (Leandro 06-10)

Cita: «cuando siempre me refiero a zooms, siempre me refiero a zooms progresivos, esos que van del encuadre normal a uno más cerrado a la persona. y zoom-out/unzoom sería al revés.»

- **zoom** = PROGRESIVO: el cuadro se va cerrando sobre la persona en forma continua (rampa), desde el encuadre normal.
- **zoom-out / unzoom** = al revés: de cerrado a normal, también progresivo.
- **zoom seco / punch-in** = salto de un cuadro a otro sin movimiento. NO es lo que Leandro quiere decir con «zoom»; sólo si lo nombra así.
- Herramienta: `scripts/componer/zoom_tramos.py` (`"tipo": "progresivo"` es el default desde 06-10; `"seco"` lo de antes).
- Antes de 06-10 `zoom_tramos.py` sólo hacía punch-in seco: un pedido de «zooms a criterio» (FOUNDER GON 29-09) se resolvió con zooms secos. De acá en adelante, progresivos. (Leandro 06-10: «cuando siempre me refiero a zooms, siempre me refiero a zooms progresivos, esos que van del encuadre normal a uno más cerrado a la persona. y zoom-out/unzoom sería al revés.»)
