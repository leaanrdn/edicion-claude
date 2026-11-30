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
  cuatro cosas: (1) el tipo de transición (cero luces → `fx --every 0 --solo-apertura`; (AJUSTADO 24-10: la réplica copia
  la apertura de su referencia; si la ref no tiene, no va)); (2) qué hay a cada lado del corte — si la referencia nunca corta a-roll contra
  a-roll, cada unión de tomas nuestra se TAPA con un b-roll a pantalla completa (en pantalla
  dividida el a-roll de arriba sigue a la vista y el salto se ve); (3) el LARGO de cada b-roll
  (el de la referencia, no el techo de 3 s de la casa); (4) el aire de a-roll solo entre b-rolls.
  (Descanso visual: ver el bloque «RÉPLICA: DESCANSO VISUAL» más arriba; se verifica también con `/ritmo` / `qa_ritmo.py`.)
  (PISADO 24-10 → reglas/TRANSICIONES-RITMO-SONIDO.md § Apertura: varía por video; ya no hay apertura obligatoria en todos, el whoosh suena sólo donde hay apertura) ⛔⛔ **EL SONIDO DE APERTURA JAMÁS SE QUITA** (Leandro, 2026-08-25, después de que yo lo sacara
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
  música sólo en un tramo, el resto ruido/hum → ~~confirmar con Leandro; en R68-jj6 (música sólo al inicio) dijo
  «está bien»: va TAL CUAL, como la referencia~~ 16-11: SIN música de fondo (§ Referencia con música PARCIAL, al
  final; el choque con jj6 está ahí); con música → `MUSIC/referencias/RNN-<ref>.wav` + `_referencias/_musica.json`, que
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

(20-10, Leandro, H59 ad5) TODO b-roll que muestra RUIDO BLANCO (parlante/máquina/app de ruido blanco encendida) suena con el sonido de ruido blanco de la casa: `SONIDOS/ruido blanco/Ruido Blanco Lluvia.mp3`, durante TODO el clip, con fade de entrada/salida y bajo la voz (nivel: ver la línea de abajo cuando Leandro lo fije). Pisa al «ambiente sutil» (audio propio de Veo) si ese clip cae en la ventana 0:12-0:20. Hoy `sonido_broll.py` no lo hace solo: el editor lo pone como sonido suelto de la pieza y lo declara en el informe. (Leandro 20-10: «a todo clip b-roll de ruido blanco, le debes poner el sonido de ruido blanco de la carpeta sonidos.»)

(20-10, Leandro — completa el párrafo del RUIDO BLANCO) NIVEL = el mismo del tono del pitido (12 dB bajo la voz de ese tramo, medido; mismos fades). MECANISMO = el mismo que pone el tono del pitido (`sonido_broll.py`, paso fx de `editar.py`), con el archivo de ruido blanco y DONDE CORRESPONDE: el b-roll que cubre la mención «ruido blanco» (o el clip declarado de ruido blanco en el plan). Se arma en el PLAYGROUND y pasa al vigente con «pasalo»; hasta entonces, el editor lo pone a mano. (Leandro 20-10: «6: (volumen del ruido blanco) como el tono del pitido. 7: es el mismo mecanismo que cuenta pone el pitido, pero con ruido blanco y donde corresponde.») (22-10) no hay más PLAYGROUND: lo acordado va directo al vigente; cada cambio en una rama de git + respaldo en GitHub

(20-10, Leandro — PRECISA el archivo del RUIDO BLANCO) El TIPO de ruido blanco COINCIDE con lo que se ve en el b-roll: tele (estática/nieve) → ruido de TELE · la tele mostrando una grabación de lluvia → LLUVIA · parlante/máquina de ruido blanco → ruido de máquina · ventilador → VENTILADOR · etc. Biblioteca por tipo en `SONIDOS/ruido blanco/` (un archivo por tipo). El tipo de cada clip se DECLARA en el plan/`_edicion.json` (los clips generados: lo dice su prompt); si no está declarado se deduce de la descripción del clip y, si no, `leer_frames --local` elige entre los tipos de la biblioteca; si nada lo resuelve, se avisa en el log (nunca un tipo al azar). Vale para TODO b-roll que muestre una fuente de ruido blanco, también si la voz no dice «ruido blanco» (p. ej. «la tele prendida toda la noche»). (Leandro 20-10: «hay distintos tipos de ruido blanco, intenta que coincida con el b-roll. por ejemplo si el b-roll es una tele, el ruido blanco debe ser de una tele, si el ruido blanco es de una grabación en la tele de lluvia, el ruido blanco debe ser de lluvia»)

(20-10, Leandro) Los SONIDOS sobre el video (tono del pitido, ruido blanco, ambiente) NUNCA suenan a la vez: cada uno va en SU b-roll o en una PAUSA de la voz. Si un mismo clip califica para dos, suena el que coincide con lo que se VE (una fuente de ruido → el ruido blanco de su tipo; si no, el tono), y el otro NO suena (se avisa en el log). ⛔ Un sonido suena SÓLO mientras se NOMBRA lo suyo (el b-roll o la pausa de esa mención): nunca se corre a otro b-roll ni a otra pausa. Si ninguno coincide con lo que se ve, no va ninguno. (Leandro 20-10: «(si un mismo clip cubre «pitido» y «ruido blanco» suenan los dos apilados) no se ponen a la vez. los sonidos se ponen en una pausa, o b-roll») (Leandro 20-10: «sino no pones ninguno, pero no puedes poner el sonido en otro momento que no sea cuando se nombra»)

⛔⛔ (24-10, Leandro — ZANJA las 4 versiones del tono del pitido) (1) El «ningún video lleva tinnitus» del 12-10 queda PISADO SÓLO en los hooks FOUNDER (18-10); en REF y en el cuerpo sigue SIN tinnitus, salvo que Leandro lo pida. (2) Sobre A-ROLL va el insert del oído SIN tono. (3) El tono va en el b-roll o en la PAUSA que entra justo DESPUÉS de decir la palabra (22-10, `tinnitus_en_clip.py`), nunca antes ni sobre a-roll; con ruido blanco/ambiente rige el «nunca a la vez» del 20-10. Un gate de tono es AVISO (declarable). (Leandro 24-10: «§31: acepto lo recomendado. 12-10 «ningún video lleva SFX de tinnitus» queda pisado SÓLO en hooks FOUNDER; REF y cuerpo siguen sin tinnitus salvo pedido; sobre a-roll va el insert del oído SIN tono; el tono va en el b-roll o la pausa que entra justo DESPUÉS de la palabra (22-10).»)

⛔⛔ **El TONO de tinnitus dura como MÍNIMO 1,2 s (Leandro 24-10 19:4x: «el sonido de tinnitus NO debe durar menos de 1.2segs»).** Vale para `sonido_broll.py` (tono en el b-roll de la mención) y `tinnitus_en_clip.py` (ventana a mano; se niega con menos de 1,2 s). H63-V2 ad2/ad4/ad5 salieron con 0,70-0,84 s. ❓ Pendiente de Leandro: si el b-roll o la pausa que lleva el tono dura menos de 1,2 s, ¿se elige o alarga el clip a ≥ 1,2 s, o el tono sigue sobre el a-roll hasta llegar a 1,2 s? Mientras no conteste: se elige o alarga el clip (tope 2,2 s). (Leandro 24-10: «el sonido de tinnitus NO debe durar menos de 1.2segs»)

⛔⛔ (25-10, Leandro, H65) (1) Todo INSERT lleva un SONIDO en su entrada (el insert sigue entrando EN SECO a la vista; el sonido marca el corte): insert del oído / imagen / video en recuadro → `pop!.WAV` · card de comentario → `Computer Mouse Click.WAV` · foto de una cascada → `camera shutter.WAV` (variar dentro de la tanda si se repite mucho). Se pone con `sfx_retoques.py` (`edit/sfx_retoques.json` `agregar[]`, `t` = ataque del insert, `vol_db` −10 respecto de la voz), dentro del paso fx. Respeta el umbral de /ritmo (≤ 2 estímulos ALTOS en 0,5 s). (2) Los SFX de `SONIDOS/` están NORMALIZADOS EN EL ARCHIVO a sonoridad momentánea máxima −22 LUFS (8 LU bajo la voz −14), pico ≤ −1 dBTP: `scripts/audio/normalizar_sonidos.py` (originales en `SONIDOS/_originales/`, registro `SONIDOS/_niveles.json`). Todo sonido NUEVO que entre a `SONIDOS/` se normaliza con ese script antes de usarlo; no se corrige el nivel pieza por pieza. Quedan fuera `sonido tinnitus/` y `ruido blanco/` (se mezclan relativos a la voz). Efecto: el whoosh de apertura (`Fast Whoosh 10`) quedó +9,7 dB más fuerte que antes del 25-10. (Leandro 25-10: «en los inserts poner un sonido (ten en cuenta un LUFS apropiado siempre en los sonidos, asi eso directamente en los archivos asi no los corriges regularmente)»)

⛔⛔ (29-10, Leandro, H66 R2 choque 5 · H68 R2 choque 3; aclarada 16:0x) TONO QUE CRUZA AL B-ROLL SIGUIENTE: si el b-roll de «pitido/zumbido» dura menos de lo que pide el tono (1,2 s), el tono PUEDE seguir sobre el b-roll SIGUIENTE (UNA capa, siempre con b-roll en pantalla, también la mitad de b-roll de un split) SÓLO si el TEMA del zumbido SIGUE: las frases que siguen continúan con su dolor/molestia. Vara = el TEMA, no la palabra: si el zumbido sólo se MENCIONA y el guión pasa a otra cosa («pasapalabra»; p. ej. a la compra de Mentra sin seguir con la molestia del zumbido), el tono se corta en el corte de ese b-roll (o se saca el tono de ese hook si queda < 1,2 s). Se decide frase por frase en el `_PLAN-EDICION.md` con el texto que se oye. (Leandro 29-10: «(15:5x, sobre el tono cuando el b-roll de «zumbido» dura < 1,2 s) 3- si las siguientes frases continuan sobre el zumbido y no cambia un poco de foco a otro objeto(por ejemplo Mentra), si.» · 16:0x: «si cambia a la compra de Mentra sin seguir abordando el dolor/molestia del zumbido, por ejemplo. debe seguir ahí el tema del zumbido y no es algo que se menciona y "pasapalabra".»)

⛔ (01-11, Leandro, H66 R4 ad4) **Sonido de tinnitus ELEGIBLE, desde el TRAMO que lo nombra.** El paso `tinnitus` (`post_fx.py --agregar tinnitus` / `tinnitus_en_clip.py`) acepta `--sonido grillo|4000|<ruta>` (registro `scripts/comun/decisiones/sonidos_tinnitus.json`; sin `--sonido` = el tono de 4 kHz de siempre, sin cambios; el grillo dura 1,5 s → se hace LOOP con crossfade, sin clic) y `--desde-tramo-que-dice PALABRA [--ocurrencia N]`: t0 = inicio del TRAMO de sub donde se dice la palabra; si ese tramo dura menos de 1,0 s, el tramo ANTERIOR; t1 = fin del tramo de la última palabra de esa oración (tope: esa palabra + 0,25 s y el fin del video); mínimo 1,2 s (se adelanta t0 tramo a tramo y después se estira t1). La ventana se calcula AL DECLARAR (queda t0/t1 en `_edicion.json`); si la pieza cambia, `--plan`/`--aplicar` avisan. Nivel = el del tono (`ajuste_db` 0). `presencia_capas` mide la banda del sonido elegido y el editor de retoques lo nombra («Tinnitus grillo»). (Leandro 01-11: «poné sonido de tinnitus GRILLO desde el tramo que se nombre (si es muy poco tiempo, desde el anterior)») (Leandro 01-11: «poné sonido de tinnitus GRILLO desde el tramo que se nombre (si es muy poco tiempo, desde el anterior)»)

⛔⛔ (01-11 19:2x, Leandro — PISA «sobre a-roll el insert del oído va SIN tono» del 24-10) El INSERT del oído/pitido sobre a-roll LLEVA el tono de tinnitus (además del `pop!` de entrada): desde el tramo que nombra el pitido (`--desde-tramo-que-dice`), ≥ 1,2 s, una sola capa; si el insert dura menos, el tono sigue sobre el a-roll hasta 1,2 s. Motivo: el 3D solo no se entiende; con el sonido sí. Ver reglas/FOUNDER-GRABACION-REAL.md § PITIDO EN EL OÍDO (01-11). (Leandro 01-11: ««el de la imagen de referencia no está bueno, porque no se entiende que es, lo que si ayuda es añadir el sonido de tinnitus y ahi si que queda bien» (01-11 19:2x, insert 3D del tensor del tímpano sobre a-roll, H67 R3 ad5)»)

## Zoom — vocabulario (Leandro 06-10)

Cita: «cuando siempre me refiero a zooms, siempre me refiero a zooms progresivos, esos que van del encuadre normal a uno más cerrado a la persona. y zoom-out/unzoom sería al revés.»

- **zoom** = PROGRESIVO: el cuadro se va cerrando sobre la persona en forma continua (rampa), desde el encuadre normal.
- **zoom-out / unzoom** = al revés: de cerrado a normal, también progresivo.
- **zoom seco / punch-in** = salto de un cuadro a otro sin movimiento. NO es lo que Leandro quiere decir con «zoom»; sólo si lo nombra así.
- Herramienta: `scripts/componer/zoom_tramos.py` (`"tipo": "progresivo"` es el default desde 06-10; `"seco"` lo de antes).
- Antes de 06-10 `zoom_tramos.py` sólo hacía punch-in seco: un pedido de «zooms a criterio» (FOUNDER GON 29-09) se resolvió con zooms secos. De acá en adelante, progresivos. (Leandro 06-10: «cuando siempre me refiero a zooms, siempre me refiero a zooms progresivos, esos que van del encuadre normal a uno más cerrado a la persona. y zoom-out/unzoom sería al revés.»)

⛔ (01-11, Leandro 17:3x «recomendaciones aceptadas», choque n.º 3 de `Downloads/ANALISIS-RITMO-REFS-2026-11-01.md` — AFLOJA «el seco va sólo si Leandro lo nombra» del 06-10; el VOCABULARIO no cambia: «zoom» dicho por Leandro sigue siendo el progresivo) ZOOM DE GOLPE MANTENIDO = una opción más de lo que pasa «cada 3 s» y del arranque FOUNDER: salto seco ×1,07-1,17 al empezar la idea o EN la palabra que importa, que QUEDA hasta el próximo corte/salto (21 de 23 refs; v03 17 en 75 s, v08 18, v18 6 en 30 s). Herramienta: `zoom_tramos.py` `{"t0","t1","f":1.07-1.17,"tipo":"seco"}` con t1 = el próximo corte o salto. PRUEBA en 1 pieza (la elige el coordinador en la ficha, con t0/t1); con el OK de Leandro sobre esa pieza se generaliza. Sigue: sólo a-roll full, nunca en split/pip/b-roll. (Leandro 01-11: «recomendaciones aceptadas (01-11 17:3x, choque n.º 3 del análisis de ritmo de las refs v01-v23)»)

⛔⛔ TODO ZOOM / REENCUADRE TIENE UNA INTENCIÓN (29-11, Leandro): (1) ENFOCAR más algo, (2) dar ÉNFASIS a algo (la más común), (3) REDUCIR aire o (4) DAR aire. La 1 y la 2 van casi siempre sobre la CARA de quien habla: el zoom se centra en la cara (el ancla del crop = la cara, no el centro del cuadro). Al analizar un estilo, cada zoom se anota con su intención + sobre qué (cara, producto, gesto) + la palabra o momento que lo dispara; al editar, ningún zoom sin intención ni centrado en otra cosa que lo que enfoca. (Leandro 29-11: «los zooms/reencuadres SIEMPRE TIENEN INTENCIÓN DE ENFOCAR MÁS ALGO, DAR MÁS ENFÁSIS A ALGO(el más común y frecuente), REDUCIR AIRE O DAR AIRE. al analizar entonces debes entender cual es su intención. el 1 y 2 casi siempre es en la cara de la persona que habla»)

⛔⛔ (29-11, Leandro, GIALLO-AD con zoom ×1,14 sobre clips ya cerrados: «NO me gustan los planos sin aire») El zoom/reencuadre sólo quita UN POCO del aire del encuadre original, nunca deja la cabeza contra el techo ni los bordes. Default: ≤ ×1,06 sobre el plano tal como vino (la medida es de Claude, a confirmar); si el clip ya viene cerrado (cabeza cerca del techo), no se le hace zoom. El énfasis se marca con un cambio CHICO de escala o con el eventual, no achicando el aire. (Leandro 29-11: «NO me gustan los planos sin aire; solo puedes quitar un poco de aire del encuadre original, pero no exagerando como lo haces.»)

## Reglas traídas del índice (2026-10-09)
> Estaban sólo en CLAUDE.md; el índice se podó a ≤ 20 KB (`indice_claude.py`).

- ⛔⛔ **Costura entre clips: ≥80 % de las cabezas JUSTO antes de la 1ª palabra, jamás mordiéndola; el hueco última→primera palabra (fin audible → ataque) tiene DOS medidas según el guión: punto y aparte = 0,185 s ± 0,03 · coma/punto y seguido = 0,080 s ± 0,03** (origen: R66-c1 del 27-09 05:20, costuras 56,3 y 14,1 s) — ⛔ FUNDAMENTAL: toda costura lo cumple (sin material → cuadros reales del crudo después del cambio de plano y el salto TAPADO con transición —luz, o whip si la luz queda a <2 s—; nunca freeze; Leandro 27-09 «resuelve con transición»); se mide sobre el audio real (27-09, vale para todo lo que venga).
- **Nivel:** voz `loudnorm I=-14`, música −32 (18 LU abajo); una canción de `MUSIC/monton/` por video sin repetir — ⛔ **salvo RENOVADA réplica: la música de SU referencia sin voz** (`scripts/musica/musica_referencias.py Downloads/R<NN>` al recibir las referencias; `editar.py` la toma sola, Leandro 30-09); ⛔ **música más corta que el video → suena UNA vez, DEGRADÉ de volumen progresivo al final y el resto SIN música, nunca loop ni crossfade** (Leandro 03-10; lo hacen los builders, `music_fade_s` default 3 s); ⛔⛔ **ANTES: corta para nuestro guión (más PALABRAS que la referencia, o «⚠ MÚSICA CORTA» del motor) → IDENTIFICAR la pista** (`identificar_musica.py … --sin-separar --completo`: nombre + segundo donde sigue) y decírselo a Leandro; comercial la consigue él, si trae otra se REEMPLAZA entera (03-10 noche, R68-c2); la canción sale del TONO (`scripts/musica/elegir_musica.py`); ⛔ cortes y b-rolls SOBRE EL BEAT (la referencia), pocas jugadas justo antes/después a propósito (`cortes_al_compas.py`, 26-09).
- ⛔⛔ **RÉPLICA: los cortes, el largo de cada b-roll y el aire de a-roll se COPIAN de la referencia, medidos ANTES de lanzar al agente** (Leandro 23-09 «como sea la referencia, hazlo igual»; R68-ad1 01-10 salió con 11 luces contra 0 de `jj1`): cortes secos → `fx --every 0 --solo-apertura` y cada unión de tomas tapada con b-roll full. Detalle `reglas/TRANSICIONES-RITMO-SONIDO.md` § Réplica.
- ⛔⛔ **RÉPLICA con VO más corto que la ref: DESCANSO VISUAL** (Leandro 02-10, R68-c3 52→33 clips): ráfagas de ≤3-4 clips rápidos + planos sostenidos de 2,5-4 s que dejan LEER; el resto `PLANO FUERA: <ref> plano N — motivo`; se calcula antes de listar clips (generar MENOS). ⛔⛔ **Y al revés: ref b-roll con MENOS texto que el guión → MÁS planos que cubran el guión** (Leandro 03-10; nunca estirar/repetir los de la ref; `planos_vs_prompts.py` «⚠ GUIÓN MÁS LARGO», excepción `CLIPS DECLARADOS:`). Detalle `reglas/TRANSICIONES-RITMO-SONIDO.md` § Réplica.
- ⛔⛔ **Réplica cuya ref tiene un clip que HABLA: la música (la extraída de la ref) se BAJA —prácticamente apagada— mientras suena NUESTRO clip generado de la persona que habla; suena sólo en los tramos mudos** (Leandro 05-10, R70-ad4/ad5: «recuerda en edición bajarle el volumen a la música en el momento que coloques el clip que yo generé/repliqué de persona que habla»). Se decide por NUESTRA línea de tiempo: job del a-roll SIN música + la música en el prefijo/sufijo mudo (`prefijo_sufijo.py`, `post.musica_offset` en una parte de la ref sin voz). Complemento: la pista cruda trae la VOZ de la ref en sus planos a-roll (R70-G5 0-4 s −13,8 LUFS) → usar `scripts/musica/musica_sin_aroll_ref.py <T> <ref>` (`<T>-<ref>-sin-aroll.wav`) para que un tramo MUDO nuestro que cae sobre un a-roll de la ref (R70-ad2 plano 8) no la deje oír. Detalle `reglas/TRANSICIONES-RITMO-SONIDO.md` § Réplica.
- ⛔ **VOCABULARIO (Leandro 06-10): «zoom» = zoom PROGRESIVO** (del encuadre normal a uno más cerrado sobre la persona, en movimiento continuo) y **«zoom-out»/«unzoom» = al revés** (de cerrado a normal, progresivo). El zoom SECO (punch-in de un cuadro a otro) es otra cosa y va sólo si Leandro lo nombra así; donde una regla vieja dice «zoom seco», sigue valiendo sólo para lo que ya decía. `zoom_tramos.py` hace los dos (`"tipo": "progresivo"` default). Detalle `reglas/TRANSICIONES-RITMO-SONIDO.md` § Zoom.
- ⛔ **Música DESCARTADA por Leandro = no se usa NUNCA más** (07-10: «la música que te dije que quitaras no la uses más»): `90sHiPHoP.WAV` (la sacó de R4-MADRE ad4 → «Funky Day») vive ahora en `MUSIC/_descartadas/`, fuera del pool `monton/`. Toda pista que Leandro pida quitar se MUEVE a `MUSIC/_descartadas/` en el momento (así ningún script ni agente la elige). Pool vigente de `monton/`: 6 pistas + `MUSIC/Funky Day.WAV`.
- ⛔⛔ **PANTALLA DIVIDIDA = SIEMPRE con la unión entre los dos encuadres en DEGRADÉ/MERGE, nunca un corte recto** (Leandro 07-10, en mayúsculas). `scripts/componer/split_aroll.py` lo hace por default desde el 07-10 (`"fundido": 130` px centrados en la costura, muestra APROBADA por Leandro 07-10; `0` = recto, sólo a pedido); antes unía con `vstack` y las piezas de R4 MADRE/SUSC salieron con corte recto (medido: salto de 53-83 niveles en y=1055 → 7-20 con degradé).
- ⭐⛔ **CORRECCIÓN = re-render SÓLO de la ventana corregida** (Leandro 07-10, `scripts/componer/parche_ventana.py`, **VIGENTE desde 08-10** para piezas ENTREGADAS: config en su lugar → `parche_ventana … --capas texto|video|todo --aplicar` → `--solo cierre`; «NO SOPORTADO»/rojo → ruta completa; agente `editor` 9.ter, `_RECETAS-MANUAL.md` § CORRECCIÓN POR VENTANA): video fuera de la ventana por stream copy, audio SIEMPRE re-mezclado entero; ⛔⛔ **jamás desfase de corte/recorte ni de música** — gate NO declarable `scripts/verificar/parche_integridad.py` (cuadros idénticos fuera de la ventana, empalme sin cuadro corrido/duplicado, música con offset CONSTANTE ±1 ms en todo el video, voz en sincronía, + `bordes_broll` entero). Lo que el parche no soporte con seguridad va por la ruta completa.
- ⛔⛔ **`cuadro_intruso` en una COSTURA DE TOMAS no se declara «falso positivo»: es el «corte bug» de imagen que ve Leandro** (07-10: MADRE ad1 6,767 s declarado falso y era el bug; SUSC ad4 16,40 s excusado junto a una luz) — causa típica: el último/primer cuadro de la toma ya es del plano siguiente del crudo → recortar ese cuadro (o taparlo con b-roll); sólo se declara si cae en una luz del fx Y el cuadro sin luces (`final_txt.mp4`) da 0.
- ⛔⛔ **SONIDO sobre el b-roll, en todo video con a-roll** (Leandro 08-10): **(1)** el 1.er clip del pitido (el 1.er b-roll que cubre una mención de pitido/zumbido/tinnitus; si no hay, el 1.º de `first pitido`) suena con `SONIDOS/tinnitus-4000hz.mp3` («Tinnitus 4 4000 Hz Tone») todo el clip, 12 dB bajo la voz · **(2)** UN b-roll entre 0:12 y 0:20 lleva un ambiente SUTILÍSIMO = su PROPIO audio de Veo, 26 dB bajo la voz. Nivel MEDIDO contra la voz; la mezcla de la pieza no se toca. Lo hace `scripts/componer/sonido_broll.py` DENTRO del paso `fx` de `editar.py` (`"sonido_broll": false` lo apaga). Detalle `reglas/TRANSICIONES-RITMO-SONIDO.md` § Sonido sobre el b-roll.

⛔⛔ (28-10, Leandro, PERMANENTE) Una pieza que es SÓLO un CUERPO (cuerpo + CTA) o SÓLO un HOOK (todo lo previo al cuerpo) se edita y se ENTREGA SIN MÚSICA: `_edicion.json[adN].music = ""` (nada heredado de `_default`, del `edit/job.json` ni de una referencia). La música va SÓLO en el COMPLETO (hook + cuerpo: `hook_mas_cuerpo.py --musica`, una canción de punta a punta), porque al concatenar las partes se mezclan las músicas. Para esas piezas PISA «una canción de `monton/` por video». Medido 28-10 en H66: el cuerpo (subido al Drive) y los hooks R1 ad1/ad3 salieron CON música (`Corporate Inspirational` en su `job.json`); ad2/ad4/ad5/ad6 sin. (Leandro 28-10: «siempre que edites solo un cuerpo(cuerpo+cta pero se entiende) o solo un hook(anterior al cuerpo) es SIN MUSICA, ya que para concatenarlos se mezclan las musicas.»)

## Luz: dónde va (20-10)

(20-10, Leandro) ⛔⛔ **NUNCA LUZ EN LOS VIDEOS, salvo tres casos:** (a) el SALTO DE PLANO que no se puede recortar (cae DENTRO de la voz; `timeline.json › salto_plano` no nulo — ver `reglas/EDICION-CORTES-Y-MOTOR.md` § Corte bug); (b) el paso HOOK → CUERPO COMPARTIDO de una renovada con único cuerpo (`hook_mas_cuerpo.py --luz`); (c) RÉPLICA: donde su referencia tiene luz (se copia, como los cortes). Pisa la regla del 23-08 «luz en TODOS los cortes»: el default de `fx` pasa a `--every 0 --solo-apertura` (sin luces en las costuras). La APERTURA (zoom-out + whoosh del cuadro 0) queda siempre (AJUSTADO 24-10: la apertura VARÍA por video y no va cuando el arranque trae su formato; la réplica copia la de su referencia → § Apertura: varía por video); el WHIP queda donde ya se usa. Se sacan también las luces que el editor de retoques ponía al arrancar un b-roll (`--cuts` del fx). Rige DESDE el 20-10 para lo que se edita; lo ya editado queda como vino (no se re-renderiza por esto). `--solo-apertura` sólo apaga el SONIDO de las luces; lo que las apaga es `--every 0`. (Leandro 20-10: «no poner nunca luz en los videos, excepto cuando te dije antes y cuando se pasa de un hook a un cuerpo compartido (renovada con unico cuerpo) · apertura: SI · whip: si · réplica: si va · luces al arrancar b-roll: si (se sacan) · desde ahora, dejalas como vienen las que ya estan editadas»)

(01-11, Leandro 17:3x, choque n.º 7 de `Downloads/ANALISIS-RITMO-REFS-2026-11-01.md` — CONFIRMA la de 20-10 y la AMPLÍA) NUNCA LUZ sigue igual (sus 3 casos). En un CAMBIO DE FORMATO (a-roll full ↔ split / pip / croma / b-roll full) valen como transición el WHIP ESPEJO (`whip_espejo.py`, mudo) y el DESENFOQUE (`desenfoque_tramo.py`, con algo encima: regla 24-10), tomados de las refs v13/v23 (5 de 23 refs usan transición, 13 en total ≈ 1 cada 15 s). Nunca en una costura de a-roll a a-roll; whip y luz nunca en el mismo corte. (Leandro 01-11: «recomendaciones aceptadas (01-11 17:3x, choque n.º 7 del análisis de ritmo = §7.9 del informe)»)

## Ruido blanco: nivel (20-10)

(20-10, Leandro, H59 ad5) El RUIDO BLANCO sobre b-roll va **18 dB bajo la voz** (6 dB más bajo que el tono del pitido, que sigue en 12). PISA «ruido blanco al nivel del tono». Default de `scripts/componer/sonido_broll.py --ruido-blanco-db 18` (copia previa `_backup-motor/2026-10-20-ruido-blanco-18db/`). El tono del pitido NO cambia. (Leandro 20-10: «(H59 ad5) sonidos más bajos porfavor · (¿para siempre?) solo los que hiciste vos de ruido blanco»)

## Apertura: varía por video (24-10)

⛔⛔ (24-10, Leandro, TODAS las tandas — PISA «el sonido de APERTURA jamás se quita» y «TODOS abren con zoom-out + whoosh») La APERTURA del cuadro 0 VARÍA por video: zoom-in borroso · zoom-out · corte seco · whip · SIN apertura; NO va cuando el arranque ya trae su propio formato (split, texto detrás de la cabeza, inserts, b-roll full). El whoosh del frame 0 suena SÓLO en los videos que llevan apertura (sin apertura = sin whoosh, no es un error de encoding). Misma apertura en 3+ piezas de una tanda = rojo del gate de VARIEDAD («apertura distinta entre piezas»). Réplica: la apertura es la de su referencia. (La prueba H63-V2 sigue «sin apertura en las 6»: decisión de esa prueba.) (Leandro 24-10: «§26: «las dos». La apertura VARÍA por video (zoom-in borroso, zoom-out, corte seco, whip, sin apertura) y NO va cuando el arranque trae su propio formato (split, texto detrás, inserts, b-roll full). Whoosh sólo donde hay apertura. Se suma «apertura distinta entre piezas» al gate de variedad.»)

**Tipos de apertura = datos (24-10):** `scripts/comun/decisiones/aperturas.json`: zoom_out (el estándar) · zoom_out_borroso (la agresiva) · zoom_in_borroso (⚠ 24-10 18:4x Leandro: «no está parecido» y apunta a una esquina, no a la cabeza → NO usar hasta que se copie EXACTO de una ref y centrado en la cabeza; en curso) · corte_seco (CON whoosh, Leandro 24-10) · whip · sin. Se elige por pieza (`fx` por pieza, flags de `fx_pass`); «sin apertura» sólo con formato propio. El gate de variedad (`variedad_tanda.py`) mide que no se repita en la tanda. (Leandro (choque §26) 24-10)

## Música del completo: pista más corta que el video (25-10)

⛔ (25-10, Leandro) Si la pista de música no alcanza el largo del completo por HASTA 3 s, vale: la música TERMINA antes que el video (el final queda con voz sola), siempre que el corte NO se note abrupto → fade-out que termina donde termina la pista. Faltan MÁS de 3 s → otra pista. Caso: H64 ad6, Comfortable Tune rescatada 50,7 s contra un completo de 53,4 s (se usó Funky Day original, 115 s, que trajo Leandro). `hook_mas_cuerpo.py` todavía FRENA con cualquier faltante (HERRAMIENTA pendiente: tolerar ≤ 3 s con fade al final de la pista). (Leandro 25-10: «si faltan hasta 3 segundos se puede dejar de reproducir mientras no se note el corte de musica abrupto»)

## Música por marca y pool corto (26-10)

- **`MUSIC/SweetMoments.WAV` = SÓLO ternura / niños** (MimoPet saco-cama para gatos, ebooks de aprender a leer). **Nunca en Mentra** (Leandro 26-10). No se descarta: queda en `MUSIC/` para esas marcas.
- **Pool corto (26-10, H49):** `MUSIC/monton/` tiene 8 pistas (+ «Hopeful Acoustic», 28-10); tanda con más piezas → las que faltan salen de `MUSIC/` raíz, las MENOS usadas (contar en los `_edicion.json`), con OK de Leandro y sin SweetMoments en Mentra. La música la fija el COORDINADOR antes de lanzar editores (`elegir_musica.py --escribir` pisa toda la tanda). (Leandro 26-10: «sweet moments es para videos de tipo niños o de mucha ternura. yo lo usaba para ebooks de aprender a leer o sacocama para gatitos»)

## Música: nivel bajo la voz — PRUEBA (01-11)

⛔ (01-11, Leandro 17:3x, choque n.º 5 de `Downloads/ANALISIS-RITMO-REFS-2026-11-01.md` — PRUEBA, todavía NO pisa el −32 LUFS) MÚSICA a ≈ −14/−15 dB bajo la voz (13 de 23 refs llevan música, mediana ≈ −14 dB; rango −8 a −23; estimado, no son LUFS exactas): con voz −14 LUFS ≈ música −28/−29 LUFS (4 dB más fuerte que hoy). Se prueba en 1 COMPLETO FOUNDER (el hook suelto sigue SIN música); con el OK de Leandro se cambia el default. ⚠ `hook_mas_cuerpo.py` tiene el −32 fijo: antes de la prueba hace falta un flag de nivel (pendiente de SISTEMA). (Leandro 01-11: «recomendaciones aceptadas (01-11 17:3x, choque n.º 5 del análisis de ritmo de las refs v01-v23)»)

## Análisis y réplica: cada recurso se ANCLA AL GUIÓN, nunca al segundo (02-11)

Al analizar una referencia, cada recurso (corte, luz, transición, zoom, texto, insert) se anota con su relación al AUDIO/GUIÓN: en qué palabra cae, si es fin de oración, si acompaña un corte. Al replicarlo sobre OTRO guión se coloca por esa FUNCIÓN (p. ej. «luz en el corte del fin de la 1.ª oración»), JAMÁS copiando el segundo de la ref. Una transición/luz NUNCA en medio de una oración. Caso: muestra v16 (02-11), la luz de la ref a 2,67 s cae en el corte del fin de su 1.ª frase; la copiamos a 2,67 s y en nuestro audio quedó a mitad de oración. (Leandro 02-11: «v16 está mal ya que pusiste una transición en medio de una oración. el video ref si lo pone ahi y eso no lo identificaste; por eso cuando te digo que analices un video, tengas en cuenta el audio/guión»)

## Réplica a-roll (talking-head) más larga que su ref: ritmo por TONO/EMOCIÓN + ritmo de la ref (Leandro 03-11)

⛔⛔ (03-11, Leandro, H29 c3/c5/c6/c7: nuestros videos quedan más largos que la ref sobre todo por las frases que la ref NO tiene — SEMILLA y bajada de Lalanne). El ritmo va ligado al GUIÓN, incluido su TONO/EMOCIÓN, y convive con el ritmo general de la ref en DOS CAPAS: **(1) TONO/EMOCIÓN decide cara o b-roll y cuántos planos.** Frase GEMELA de la ref (= / ⇄) → el ritmo de SU pasaje (mismos planos, mismo tipo); si nuestra gemela dura ≥ ~×1,5 la de la ref (palabras ÷ palabras/s de la ref) → +1 plano de ese tipo. Frase que la ref NO tiene (SEMILLA, bajada, «No.») → el ritmo del pasaje de la ref con el MISMO tono/emoción (advertencia seria a «vos» → a cámara; preocupación por lo que empeora → b-roll si la ref tiene una racha de dolor, a cámara si ese tono va a cara en la ref). **(2) RITMO DE LA REF como techo:** ninguna cara dura más que el plano a-roll MÁS LARGO de la ref; si se pasa, se ALTERNA: cara en las palabras de emoción → b-roll (escena REAL del problema, misma mujer y mismo mundo, nunca metáfora) → cara (ej. c6: «Y mientras dudaba, el pitido se instalaba,» cara · «y cada mes costaba más bajarlo.» b-roll · «Mentra no es un suplemento genérico.» cara). Cada plano agregado = fila EXTRA con «EXTRA — sin plano en la ref; tono/emoción: …» o «Función en la ref: … → acá: …». Medido en H29 (talking-head; `planos_vs_prompts` no los cuenta): c3 +4 · c5 +3 · c6 +2 · c7 +3 = 12 (v12: el +1 de c3 p16 lo absorbe devolver «al oído,» a cámara; c5 suma la SEMILLA, que metida en el a-roll del plano 8 dejaba la cara en ~7,7 s contra 5,0). Cuenta: scratchpad `ritmo_pasaje2.py` + `orden_broll.py` (caras contra el a-roll más largo) (pendiente pasarlo a scripts/). (Leandro 03-11: «el ritmo viene ligado al guión también (incluyendo tono) · y emoción · me refiero a tono/emocion · también me gustó lo que pusiste vos de ritmo como la ref. ¿causa fricción? ¿no pueden convivir ambos o ir alternando? → si»)

## Música de referencias sin medir: el aviso sólo donde se puede actuar (14-11)

⛔ (14-11, revisión real B.7, Ola 1 ítem 5) «!! MÚSICA: N referencias sin medir» salía en CADA corrida de H74 con todas las piezas con su "music" propia: ruido que nadie resolvía (la música escrita en `_edicion.json`, también "" = sin música, gana siempre). Ahora (`scripts/comun/musica_ref_pendiente.py`) el aviso sale sólo donde cambia algo: en `prellenar_edicion.py` al DECIDIR la música (si las refs no están medidas no pone una del montón a ciegas: «⛔» con el comando `scripts/musica/musica_referencias.py`) y en `editar.py` sólo si alguna pieza de esa corrida NO tiene "music". Se mide UNA vez por tanda (`_referencias/_musica.json`; H74 medida el 14-11: sin música). Test `scripts/verificar/test_musica_ref_pendiente.py`. (Leandro 14-11: «quiero que lo fixees óptimo y eficiente; sin fallas, huecos, ni errores innecesarios (Ola 1 de la revisión real)»)

## Referencia con música PARCIAL → la réplica va SIN música de fondo (Leandro 16-11)

⛔⛔ (16-11, H77 VELIA) Referencia con música PARCIAL (< 0,5 de sus tramos de 10 s con AST «Music» ≥ 0,30) → la réplica va SIN música de fondo (`"music": ""`), NUNCA con la pista sin voz ENTERA de cama. Leandro, ad1: «corregir musica de fondo del ad1. quitalo» · ad5: «quitar musica de fondo que le pusiste. dejarlo sin musica de fondo H77-ad5». Medido (HERRAMIENTA D): H77-1/4/5 (0,43/0,29/0,17) dan «Music» 0,00-0,01 en la MEZCLA original en TODOS los tramos = no había música; la pista «sin voz» era rumble < 120 Hz (63-93 % de la energía) + vasos/hielo y, en la 5, VOZ FILTRADA de la ref (Whisper medium sin prompt: 177 palabras, 82 = la mezcla a ±1,5 s); la normalización a −32 LUFS la subió ~8 dB sobre como sonaba en la ref. H77-6 (1,0): 0,24-0,40 en la mezcla = cama real. Corpus de 70 refs con música: 9 bajo 0,5 y la siguiente es 0,60 (el 0,5 cae en el hueco). La regla vive UNA vez: `scripts/comun/musica_ref_pendiente.pista_de_ref` (umbral `scripts/comun/decisiones/musica_ref.json`); la usan `musica_referencias.py` (escribe `piezas[p] = ""`), `editar.py`, `prellenar_edicion.py`, `ficha_pieza.py`, `armar_storyboard.py`, `pieza_info.py`, `entregar.py`; un `_musica.json` viejo sale bien sin re-medir (se deriva de `referencias` + `mapa`). Un `job.json` ya armado con la pista parcial NO cambia solo: `editar.py` avisa «!! MÚSICA … SIN música (ref parcial)». Test: `scripts/verificar/test_musica_ref_parcial.py`. ⚠ PISA el «⚠ PARCIAL → confirmar con Leandro» y CHOCA con R68-jj6 (30-09, «está bien»: TAL CUAL): jj6 sí tenía música real en 0-10 s (AST mezcla 0,31) → pendiente aclarar con Leandro si una parcial con música AUDIBLE va sin cama o con la música sólo donde entra (§ Réplica 05-10). (Leandro 16-11: «corregir musica de fondo del ad1. quitalo · quitar musica de fondo que le pusiste. dejarlo sin musica de fondo H77-ad5»)

## ⛔⛔ ZOOM = LO QUE SE DICE, nunca ritmo ni cantidad (17-11)

⛔⛔ (17-11, Leandro) TODO zoom (progresivo, seco/punch-in, zoom-out) se ANCLA a lo que se DICE: entra EN la palabra o frase que lo justifica (revelación, cifra, negación fuerte, el dolor nombrado, el producto, el remate, la pregunta que pega) y dura lo que esa idea (efímero ≤3 palabras / mantenido una oración). NUNCA por reloj, cadencia ni cuota: prohibido «un zoom cada N s», «alternar 100↔112 % cada ~0,7 s», o meter un zoom para llenar el «algo distinto cada 3 s» si ahí no hay palabra que lo pida (en ese hueco va otro recurso o nada). Pocos y con motivo: sin palabra ancla = sin zoom. La muestra P6a de zooms alternados cada 0,7 s (XC D13) quedó RECHAZADA («pésima… spameaba mucho el recurso»): la herramienta pasa a zoom POR PALABRA (`zooms.json` con `"por": "<palabras textuales>"` en cada tramo; el que elige las palabras lee el guión). Pisa la densidad «v03 17 en 75 s» del 01-11 como objetivo: la cantidad sale de las palabras, no de las refs. (Leandro 17-11: «Los zooms SIEMPRE tienen que ver con lo que se dice y no bajo un ritmo o cantidad de tiempo. La muestra de p6a zooms cel me pareció pésima porque spameaba mucho el recurso»)

## Luz: dónde va (25-11)

⛔⛔ (25-11, Leandro, H80 ad2) La transición de LUZ va ÚNICAMENTE en un CAMBIO DE CLIP (corte entre tomas del a-roll, entrada/salida de un b-roll o cambio entre b-rolls), nunca a mitad de un plano. En una réplica, la palabra que la ficha mapea desde la ref es sólo la ZONA: el `--cuts` va al cambio de clip más cercano (tomas = `pieza_info.py <T> <p> timeline`, filas de take; b-roll = filas `split`). Ej. H80 ad2: palabras 10,40/19,94/31,35/35,11 → cortes 9,10/16,30/30,30/35,17. (Leandro 25-11: «estas poniendo las transiciones de luz en cualquier momento. unicamente van entre clips.»)

## A-roll: MISMO LUFS en todas las tomas (25-11)

⛔⛔ (25-11, Leandro, H80 ad2) Todas las tomas de a-roll de un video suenan al MISMO nivel (mismo LUFS integrado por toma, −14). El motor normalizaba a −14 sólo el audio YA UNIDO (`build.py`, `concat … loudnorm`), así que la diferencia entre tomas quedaba: H80 ad2 medía −14,3 a −15,4 LUFS por toma (1,1 LU). Arreglo: cada toma se normaliza a −14 ANTES de la unión (en el motor, por default). (Leandro 25-11: «los a-rolls deben tener siempre el MISMO LUFS»)

## Canción generada (Lyria/Gemini): activa desde el primer segundo (28-11)

Toda canción generada para un anuncio (Lyria en Gemini «Crear música») arranca ACTIVA desde el segundo 0: beat y voz enseguida, sin intro instrumental ni fade-in. En el prompt: «Start IMMEDIATELY at 0:00 with full beat and lead vocal on the first word, no intro, no fade-in». Al bajarla: `silencedetect` (n=-35dB) y recortar el silencio inicial; si la voz entra después de ~1 s, regenerar. Medido 28-11 (Maylen 1383): Gemini dejó 0,7 s de silencio y la voz a 1,6 s → se recortó 0,7 s. (Leandro 28-11: «las canciones deben empezar activos desde el primer segundo. obligatorio.»)

## Canción de una réplica: sólo la de SU referencia (29-11)

⛔⛔ (PISADO 29-11 → `reglas/TRANSICIONES-RITMO-SONIDO.md` § Canción de una réplica: sólo la de SU referencia (29-11)) (29-11, Leandro) Un video réplica lleva SÓLO (a) la canción ORIGINAL de SU video de referencia (aunque esté en inglés) o (b) la canción RÉPLICA (Lyria) de SU referencia. NUNCA la canción de otra referencia ni la réplica hecha para otro video. Entrega = DOS versiones por video: «CANCION REPLICA» y «CANCION ORIGINAL»; si la referencia ya está en español no hay réplica (una sola versión). Nombre del archivo: «<MARCA> <id> - <comienzo de la canción> - CANCION ORIGINAL|REPLICA - <tipo de subs>.mp4». Motivo: en MAYLEN 4613/1383 se mezclaron canciones de 1437/1499 y la réplica de 4613 en 1383. (Leandro 29-11: «el video replica no puede llevar otra cancion que no sea la de su video de referencia, o la cancion replica de su video de referencia»)

(29-11 ~01:10, Leandro) AJUSTE: aunque la referencia ya esté en español, se hace igual su canción RÉPLICA con Lyria (misma letra, mismo estilo; activa desde el segundo 0). Si dos referencias comparten canción, es UNA sola réplica para las dos. La canción original EN INGLÉS no se monta (versión ORIGINAL sólo cuando la original ya está en español). (Leandro 29-11: «haz la cancion replica de 1437 y 1499; es una sola · no hay que montar las canciones en ingles»)
