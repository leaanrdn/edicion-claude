# FOUNDER · GRABACIÓN REAL con tomas repetidas → piezas editadas

> Nació con FOUNDER R1 GONZA (28-09): 9 grabaciones de 1-4 min de la fundadora leyendo cada párrafo 2-5 veces.
> Es el camino COMPLETO, en orden, con los comandos literales. Cada paso tiene su trampa medida al lado.
> Si algo sale raro: `IMPREVISTOS.md` (grep del síntoma).

## 0 · Qué es (antes de nada)
- Un video largo de founder NO es un hook para pegar: puede ser una pieza entera (hook + cuerpo + CTA propios).
  Transcribir primero y mirar si el cuerpo coincide con el de otra pieza; si no, son piezas completas. Decirlo y
  preguntar el formato (Leandro 28-09).
- ⛔ Antes de transcribir: `md5sum` + duración contra los crudos de las tandas anteriores (`../*-CRUDOS/`): el
  cliente reusa grabaciones con otro nombre (FOUNDER R2: 5 de 7 eran crudos de R1). Si coinciden TODOS, preguntar si es
  la carpeta correcta ANTES de mover nada (29-09 la R2 real estaba en otra carpeta). Mismo largo con otro md5 → comparar
  audio/video decodificados (`ffmpeg -map 0:a -f md5 -`): un re-export no es una grabación nueva. IMPREVISTOS §10.
- Brief del cliente (docx: `scripts/drive/bajar_carpeta_drive.py::docx_texto`) ≠ lo grabado → manda lo DICHO; las
  diferencias se listan a Leandro con la aprobación del guión (él puede pisar el brief: R2-LEJO «todos son hooks»).
- ⛔ RECURSOS antes de lanzar (se compite con otra sesión): disco ≥ ~1 GB por pieza GON y ~0,4 GB por hook de Alejo
  (+ margen; 29-09 el disco llegó a 0 GB) y RAM ≥ 3-4 GB libres por agente pesado (rembg/Whisper). Sin RAM Windows
  agranda `pagefile.sys` y se come el disco (34,7 GB): parar de lanzar y proponer reiniciar. Agentes: ≤ 4 en TOTAL
  contando los de la otra sesión.
- La founder es persona REAL: no es croma (matte `isnet-general-use`, memoria `founder-no-croma-no-se-rematea`).
- ⛔ ¿El crudo viene ESPEJADO (cámara selfie)? Medirlo antes de cortar con `leer_frames.py` sobre un cuadro original y
  el mismo con `hflip` (texto GRANDE: el estampado de la ropa; la etiqueta del frasco es chica). Si lo está: voltear los
  clips de `adN/` después de `tomas_founder.py` y avisar a Leandro (R3-GOTAS 02-10; IMPREVISTOS §7).
- Video de DEMOSTRACIÓN (R3-GOTAS: vaso + pipeta): lo que se ve ES el contenido — a-roll sin tapar en la demostración,
  texto donde haya espacio (arriba de la cabeza), `huecos_broll` > 5 s ahí se declara; split y b-roll full van en el
  hook, en lo que la voz explica sin mostrar (sublingual → 3D) y en el CTA.

## 1 · Estructura (una vez)
- Proyecto `Downloads/FOUNDER/<X>/<PROYECTO>/` con `ad1…adN` (⛔ `ad<número>`: `adF1` no lo reconoce `qa_clips`).
- Crudos FUERA: `<PROYECTO>-CRUDOS/FN.mp4` (⛔ `listar` es recursivo: si quedan adentro los toma por clips).
- `_SIGUIENTE-SESION.md` en el proyecto (cola corta) desde el primer minuto.

## 2 · Transcribir el crudo y armar el guión
- ⛔⛔ **ORDEN (Leandro 08-10, R4-MADRE ad2): transcribir todo → en el TEXTO marcar qué va y qué no (va el ÚLTIMO
  intento completo) → ubicar en qué segundo está lo que va → recortar; y el paso 1 tiene que ser CONFIABLE:
  transcripción POR PEDACITOS DE VOZ** (`scripts/comun/voz_pedacitos.py`: tramos por energía, cada uno transcripto
  AISLADO). Motivo: el pase largo de Whisper ESCONDE un intento repetido estirando una palabra («preguntan» 1,5 s,
  «qué» 1,5 s) → en el texto hay UN intento, la selección elige bien sobre un texto falso y se entregaron 3 intentos
  con todo verde. Red de seguridad al final: `scripts/verificar/voz_escondida.py` (duración de cada oración contra la
  cadencia de la persona; sólo lo sospechoso se re-transcribe por pedacitos; rojo = no se entrega, en `cierre_pieza`;
  v2 08-10: corre en TODA pieza, nunca «no aplica» mudo (sin medir → rc 1 «NO VERIFICADO», `--visto` del
  coordinador); 10-35 s por cierre en frío, 0,1-0,4 s con caché; paso 1 por pedacitos ~8,6 s por minuto de crudo).
  Batería `scripts/verificar/test_voz_escondida.py` (rc 0 = todo pasa; correrla tras tocar voz_* / intentos_repetidos /
  tomas_founder): 109/113 intentos sintéticos, 6/6 reales, 0 falsas alarmas en 21 founder + 29 no founder. Límites
  declarados: intento de 1 palabra ≤ 0,17 s; resto de un intento ya recortado (se cuenta como «palabrita suelta sin
  juzgar» en la línea OK, `--detalle`); repetición del guión que Whisper escribe distinto (rojo visible → `--visto`). Señal a mano: palabra > 0,8 s o hueco ≥ 1 s en el timeline.
  ⛔ **Un pedacito aislado ALUCINA más** (Leandro 08-10: «hay sonidos que puede alucinar y transcribirlo como palabras,
  por eso las capas de coherencia-guión»): respiración/vaso/golpe → «Gracias.», «¡Suscríbete!». Un pedacito es INTENTO
  sólo si su texto coincide con el GUIÓN (repite el arranque de la frase que sigue); lo que no está en el guión =
  ruido (aviso, nunca rojo), filtrado además por `no_speech_prob` / `avg_logprob` y la lista de alucinaciones conocidas.
- `python scripts/componer/tomas_founder.py <PROYECTO> F1 … --transcribir` (sin guión: sólo transcribe; UN crudo por
  proceso si la RAM está justa — con < 5 GB sale sin json y sin error, o segfault 139: verificar `transcripts/FN.json`)
  → leer las oraciones con tiempos (ctx_execute) → escribir el guión → `--plan` (ROJO / «umbral bajo» = frase mal oída
  o no dicha así: ajustar el guión a lo DICHO). Ventanas dudosas: IMPREVISTOS §7 «FOUNDER R2».
  ⛔ NO `transcribir.py` sobre el crudo: con párrafos repetidos Whisper alucina repeticiones con tiempos comprimidos y
  deja huecos (F7: hook «dicho» en 1,3 s; 10 s sin transcribir). `--transcribir` va sin arrastre de contexto.
- Guión limpio `guiones/<PROYECTO>/guion-*.md` (`## FN · título` + `**HOOK** — …` / `**CUERPO** — …` / `**CTA** — …`):
  la ÚLTIMA toma completa de cada frase; afuera las notas habladas («Repetimos la prueba social») y los arranques
  abandonados; corregir lo que Whisper oye mal («LARMELLO» = «la fórmula que armé yo»). **Se muestra a Leandro.**
- ¿Falta una frase (p. ej. «la razón uno»)? Confirmarlo re-transcribiendo en ventanas de 12 s solapadas antes de
  decirlo; ofrecer: recortar sin ella · tomarla de otra grabación del mismo set · regrabar.

## 3 · Cortar las tomas
- `python scripts/componer/tomas_founder.py <PROYECTO> F1 … ` → `adN/NN.mp4` + `adN/_tomas.json` +
  `guiones/<PROYECTO>/<proyecto>-bloques.md` (formato de tanda; NO editar a mano, se regenera).
- El clip arranca 60 ms antes del ataque REAL (envolvente), no del start de Whisper — si no, la costura sale con
  «cabeza larga» 100-190 ms que ni un `removed` del job arregla.
- `python transcribir.py <PROYECTO>` (ahora sí: clips cortos).
- ⛔ **La última palabra de cada toma ENTERA** (R2-GON ad2 30-09: «…con gotas.» sin «sublinguales» — Whisper la oyó
  «linguales», el buscador la toleró como faltante y cortó tras «gotas»): después de cortar, leer el final de cada toma en
  `_tomas.json` contra el guión; si la última palabra del guión no está en el transcript del clip (o después del build
  queda con duración 0 en `timeline.json` junto al `out1`), alargar `fin` hasta el silencio real (envolvente) y re-cortar.
  **Gate: `python scripts/verificar/fin_de_toma.py <PROYECTO>`** (sobre el CRUDO; da el `fin` sugerido) — correrlo SIEMPRE
  tras cortar tomas. El filtro «duración 0» no alcanza: ad3/ad6 quedaron con un pedacito de 0,08 s («la re—», «esta no—»).
  Desde 30-09 `tomas_founder.py` ya incluye la palabra si se parece ≥ 0,6 y va pegada; el gate queda como red.
  ⛔ **Lo mismo al INICIO de la toma** (R2-GON ad3 «…no promete» sin «Mentra» — Whisper «Mientras»; ad1 «envío gratis»
  sin «Tenés» — Whisper «tienes», dos tomas de voz continua partidas justo ahí): el gate y el motor miran también la 1ª palabra.
- ⛔⛔ **El criterio de §2 («la ÚLTIMA toma completa») vale también DENTRO de una toma: frase repetida → queda SIEMPRE
  el ÚLTIMO intento** (el que sigue de corrido con el resto de la oración); sale el anterior con su pausa (Leandro 01-10,
  «ERROR GRAVE… eso ya lo sabías»: en R2-GON ad5 el coordinador dejó «Lo que los conven…» cortado y sacó el bueno, sin
  aplicar la regla que ya conocía; `tomas_founder.py` no lo ve porque Whisper «limpia» el arranque). Whisper suele NO escribir uno de los dos (estira la palabra vecina o deja un hueco de
  2-5 s en el transcript): todo hueco > 1 s entre dos palabras de la misma oración se MIDE por energía, y si hay voz se
  transcribe ESE tramo aislado (`ffmpeg -ss/-t` + Whisper small CPU) — nunca se decide qué sale sin leerlo. Recorte:
  `"removed": [[fin de la palabra anterior al 1er intento, justo antes del ataque del 2º]]` en el take del job.
  ⭐ **Lo hace `python scripts/verificar/intentos_repetidos.py <PROYECTO> [adN]`** (01-10, C1): por toma busca el
  repetido ESCRITO (misma corrida ≥3 palabras, la 2ª tras una pausa) y la VOZ SIN TRANSCRIBIR (energía sin palabras
  de Whisper, también ANTES de la 1ª palabra = arranque fallido), transcribe ese tramo aislado y propone el `removed`
  o el `start`. Correrlo SIEMPRE después de `tomas_founder.py` + `transcribir.py`; corre solo en `editar.py … qa_build`
  y en el cierre (rojo = un intento repetido que el job todavía no saca). Guarda medida: R2-GON ad5/03 → 8,17-9,09 y
  propuesta `[[6.05, 11.93]]` (la entregada); ad6/02 → 8,40-11,31 y `[[8.51, 13.03]]`; 0 falsos en R2-GON y R2-LEJO.
- Texto que NO va (un cuerpo grabado que no se usa) se deja en el guión SIN `**HOOK/CUERPO/CTA** —`: `leer_guion` lo
  metería en la pieza anterior. Crudos con `rotation -90` (iPhone) salen verticales: verificar el clip cortado.

## 3.bis · Brief por pieza para los agentes
- `python scripts/guion/ficha_pieza.py FOUNDER/<PROYECTO> adN` (TANDA relativa a `Downloads/`) → completar «DECISIONES DEL
  COORDINADOR» de cada ficha + UN `<PROYECTO>/_DECISIONES.md` común (fases A-B-C, recursos, correcciones vigentes) +
  `_BROLL-USADOS.md` vacío con la cabecera de qué otros ledgers cruzar. Modelo: `Downloads/FOUNDER/FOUNDER-R2-GON/`.
- Antes de lanzar CADA agente: `find EdicionClaude/CLAUDE.md EdicionClaude/reglas -newer <PROYECTO>/_DECISIONES.md` —
  las correcciones de Leandro llegan por la otra sesión en cualquier momento (29-09 se escaparon dos).
- Un agente que para por un rojo del SCRIPT (ugc_dinamico/presets): el coordinador arregla el MOTOR (no el plan a mano),
  corre `--plan` en esa pieza + regresión en piezas cerradas (nunca en una con agente vivo) y lo retoma con SendMessage.

## 4 · Build y costuras
- `python editar.py <PROYECTO> --init` → completar `_edicion.json`: `_default.guion` = el `-bloques.md` y
  `estilo: ugc-dinamico` (la plantilla deja `R<NN>` y `montserrat2`) + `music` por pieza (7 pistas en `MUSIC/monton/`).
  `"fx"` con `--cuts` separados por ESPACIO.
- `python editar.py <PROYECTO> adN --desde job --hasta cortes --seguir`
  · `qa_clips` pide «EDICIÓN MANUAL — adoptar» por Whisper («es un lingual», «quieres»): NO adoptar, `--seguir`.
  · costura roja que no se mueve con rebuild → re-cortar ese clip (paso 3), no parchear el job.

## 5 · Composición (split / PIP), SIN texto
- Primero `copy edit\av_nosubs.mp4 edit\_compose\av_nosubs_ORIGINAL.mp4` (`marco_pip` lo pisa sin backup).
- Modos nuevos: UN piloto por modo, método escrito en `<PROYECTO>/_COMPOSICION.md`, después el resto en paralelo
  (3-4 a la vez: más, y `marco_pip` muere por RAM).
- Métodos probados: `Downloads/FOUNDER/GON/FOUNDER-R1-GON/_COMPOSICION.md` § «Método SPLIT probado (ad3)» y
  § «Método PIP probado (ad1)». Cortes de modo por `pausas_audio.py --db 15` (con los defaults no aparecen).
- ⛔⛔ **NUNCA más de 5 s de talking-head SOLO (Leandro 29-09: todos los videos FOUNDER, sólo FOUNDER)**: split, PIP sobre b-roll, cutaway a pantalla
  completa o **b-roll de fondo** (Gonza recortada sobre b-roll, «a veces, donde lo veas mejor»; SÓLO sobre a-roll
  fullframe) cuentan como b-roll. **Variar entre recursos** (cutaway · fondo · zoom), nunca siempre el mismo.
  Luces: NO en cada b-roll — en total **una cada 10-15 s** contando las de los cortes entre tomas; se suman en
  entradas de b-roll con `--cuts` (reemplaza la lista del timeline) en el `"fx"` de `_edicion.json`.
  Gate: `scripts/verificar/huecos_broll.py <edit>`; lo agregado se asienta en `edit/_broll_extra.json` (lo lee también
  `ugc_dinamico`). Lo que quede de talking-head lleva **zooms/unzooms secos a criterio, SÓLO sobre a-roll solo** (nunca en split, PIP,
  fondo ni cutaway: el script lo corta)
  (`scripts/componer/zoom_tramos.py`, reemplaza el punch-in manual). Texto: ~~a veces AMARILLO en la palabra clave
  de la base~~ — ⛔ **03-10 Leandro: «no les pongas amarillo. el estándar es sin el amarillo»**: blanco; el amarillo
  1 de cada 3 sólo con `"amarillo": true` en la pieza (lo entregado en R1/R2 queda como está).
- ⛔⛔ **PIP del founder (Leandro 29-09 noche): o CENTRADO sin tocar encuadre ni tamaño (sólo se reemplaza el fondo), o
  en la ESQUINA DE ABAJO achicado** — nunca achicado y centrado ni achicado al costado a media altura. Esquina estándar:
  abajo-izquierda, `x 35`, `ancho 480`, `y = 1920 − alto − 60`.
- ⛔ **Insert del producto en el CTA MÁS GRANDE (Leandro 29-09 noche, ad4 «es un poco pequeño»)**: al máximo que entre
  ARRIBA de la cabeza, centrado, sin tocar cabeza/cuello ni subs — `insert_recuadro.py` ancho ~45 % (antes 30 %), hueco
  medido con el pelo. En toda pieza que lo lleve. ⛔ **Si no llega a ~45 % de ancho (la cabeza no deja lugar) → CUTAWAY
  a pantalla completa del frasco** (Leandro 30-09 02:40). Todo cambio de imagen se escribe en `compose.json` (fuente única;
  un cutaway pegado aparte con `insert_pantalla_completa.py` resucita el flotante viejo al re-componer — R2-GON ad4).
- ⛔⛔ **TEXTO CURADO (Leandro 29-09 noche, reemplaza «presets en todo»)**: el coordinador lee el guión y elige POCOS
  destacados (~2 cada 10-12 s) con sentido: un conjunto = una unidad de sentido, cortado en la pausa («LA PRIMERA» sola,
  después «MELISA · VITAMINA B6»; nunca «TAPARLO CON RUIDO - es pan»), resumiendo SIN cambiar ni agregar palabras →
  `<pieza>/_PRESETS-CURADOS.json` → `ugc_dinamico.py` (modo CURADO). El resto: subtítulo estándar SIN karaoke, un
  renglón, tipografía y halo del renglón chico de los presets, cada palabra se REVELA (`"revela": true` en subs.py);
  posición por TIPO de cuadro (`mv_zonas`: split → costura · PIP esquina → arriba de su cabeza · resto → un lugar fijo
  bajo el cuello, piso 1485). La GRANDE ≤ ~11 letras y el renglón chico ≤ ~16, o el conjunto pasa a 3 renglones.
- ⛔ **Encuadre de arriba del SPLIT (Leandro 29-09): la CABEZA centrada en el encuadre de arriba y, si el texto de la
  costura no entra, más arriba** (el pelo puede salir un poco del cuadro). El `delta` de cada tramo se MIDE con
  `scripts/componer/delta_split.py <video full> <t0> <t1>` (mentón p90 por encima del bloque de 300 px centrado en la
  costura + 30 px). El viejo «centro de cara − 420» dejaba el mentón en la costura, donde va el texto (GON ad3: 544 → 743).
  ✅ APROBADO por Leandro 29-09 sobre la muestra (ad3 y ad6, pelo hasta 68 px fuera del cuadro: «están bien»).
- B-roll del banco por CONTENIDO; lista compartida `_BROLL-USADOS.md` (re-leer antes de escribir); descartar texto
  quemado (OCR); si el banco no tiene la cosa nombrada (mate, ducha), sustituto declarado y avisar.
- `cuadro_intruso` en un tramo sin composición: correrlo sobre el clip y sobre el crudo; si está en el crudo es
  material de la grabación → se declara.

- ⛔ **VOCABULARIO (Leandro 06-10, FOUNDER R4): «pantalla verde» = este PIP** — Gonza recortado con `matte_matanyone.py` sobre un fondo de b-roll, CENTRADO sin achicar o en la ESQUINA de abajo achicado. Los crudos R4 NO traen fondo verde (esquinas beige medidas): no buscar un croma. Con «ugc-dinámico + b-roll full + split + pantalla verde» los formatos del docx ([J] esquina, [L] pizarra, [Q] burbuja, [H] lista) NO se agregan; del docx quedan el «Texto para hook» (0-4 s, verbatim) y sus placas como destacados curados. (Leandro 06-10: «pantalla verde es: o bien el en el centro sin achicar o bien en la esquina achicado»)

## 6 · Texto, música, fx, cierre
- Sobre el compuesto (no re-correr `build`). Estilo el que diga Leandro (FOUNDER R1: ugc-dinámico).
- Cola en una línea por pieza; ⏱ de cada una al informar.
- Pieza compuesta: `aire_bloques` (el spine no mapea), `sub_vs_cabeza_pip` sin PIP (ValueError) y `cuadro_intruso` en
  luces del fx (apertura 0,067 s, costuras) se DECLARAN en la cola con su motivo; `silueta_fuerza` la que pida
  `qa_contraste_render` de ESA pieza (0,40 en una, 0,80 en otra), nunca copiada — ⛔ **pero el gate da el PISO, no el
  valor: el SOMBREADO NEGRO del texto se tiene que VER** (Leandro 02-10, R3-GOTAS: «el sombreado negro no lo pusiste, por
  que?» con 0,40 «verde»; lo entregado en R2 lleva 1,0-1,2). ugc-dinámico FOUNDER: **≥ 1,0**, y si el gate pide más, más.
- ⛔⛔ **UNA SOLA ZONA DE LECTURA por tramo (Leandro 02-10, R3-GOTAS 0:19: «un cambio de posición de texto/subtítulo que
  marea… revolea los ojos para todos lados en poquísimo tiempo»)**: dentro de un mismo modo de cuadro el subtítulo y TODOS
  los destacados van en la MISMA banda; dos carteles consecutivos (< 2 s) no difieren en más de ~150 px de centro vertical.
  Un destacado que no entra en la banda del subtítulo NO se manda a otro lugar del cuadro: se quita el preset y la frase
  queda como subtítulo. Se verifica en texto listando t0 · t1 · y de centro de cada cartel desde los `.ass` (medido: el
  subtítulo iba arriba —mv 1550— y tres destacados con `dy 140` ≈ 950 px más abajo, alternando 5 veces en 5 s).
- ⛔⛔ **LECTURA DE COHERENCIA antes de entregar (Leandro 30-09)** — la hace el MODELO, no un script: transcribir el
  ENTREGABLE (Whisper medium) y leerlo frase por frase contra el guión, como lo va a escuchar el público: ¿cada oración
  TERMINA? ¿hay palabras cortadas, inexistentes («linguales») o que no van? ¿se entiende de corrido, sin saltos ni
  arranques repetidos? Lo que Whisper oiga distinto pero sea casi-homófono no cuenta; una oración mocha SÍ. Resultado en
  una línea del historial («Coherencia: OK» o qué se corrigió). Motivo: ad2 pasó TODOS los gates con «…de 7 activos con
  gotas. Esto es lo que…» — cada control confiaba en el anterior (el anclaje reinsertó la palabra con 0 s y los subs la
  tenían). ~60 s por pieza, sólo texto. Transcripción: `scripts/verificar/leer_entregable.py <finales…> --out <proy>/_logs/lectura`.
- ⛔ **VOZ AISLADA SIEMPRE (Leandro 30-09: «la tool se usa siempre en los FOUNDER»)** — `scripts/audio/aislar_voz.py
  --motor voz-llena` (Mel-RoFormer FV4, con `.venv-voz/Scripts/python`) sobre la VOZ SOLA antes de la música: el
  `edit/spine.wav` del hook → `edit/spine_fv4.wav`, y el audio de un cuerpo ya editado → `<cuerpo>_fv4.mp4` (video
  copiado). Nunca sobre la mezcla con música/SFX (FV4 los borra). Conserva el largo: cortes, subs y sincronía no cambian.
  Pegado: `pegar_hook_solovoz.py … --spine edit/spine_fv4.wav --cuerpo <cuerpo>_fv4.mp4`. ~10 s de GPU por 20 s de audio.
  Pieza entera con la música del build (R1/R2-GON): `scripts/audio/voz_fv4_en_base.py <proyecto> <adN>` (re-mezcla con la
  cadena de `build.py::music_mux`, verifica sync, cambia sólo el audio de `av_nosubs.mp4`) → `editar.py … --desde subs`.
  En una pieza NUEVA va antes del texto; cambiar el audio no obliga rebuild (el habla no cambia).

## 7 · HOOKS sueltos + un CUERPO ya editado (FOUNDER R2 ALEJO, 29-09)
- Cada video es un hook entero; el anuncio = hook compuesto + `ALEJO-EDIT/CUERPO-CTA-ALEJO-split.mp4` sin tocar.
- Método probado (build → `compose.json` con fondos del banco → `matte_pip` → `hook_pip_founder` → texto → concat
  `setsar=1` + pad de costura 0,185 s → música sobre todo → fx): `Downloads/FOUNDER/FOUNDER-R2-LEJO/_COMPOSICION.md`
  (⛔ trampa §0: `hook_pip_founder` lee los ORIGINALES de `edit/`; restaurar `_pre_compose` antes de re-correrlo).
  `rearmar_hook_founder.py` NO sirve tal cual (atado a `adhN` y a subs karaoke).
- `armar_job` no trae `fin_por_guion`/`tail 0.05`/`min_recorte 0.2`: parchear el job. Fondos: ni uno de los hooks viejos
  (`grep -h '"clip"' ALEJO-EDIT/adh*/edit/compose.json`).

## 8 · Checkpoint (Leandro reinicia / corta la sesión)
- `TaskStop` de los agentes vivos (no dejar escrituras a medias) → mirar qué archivos tiene cada pieza a medias
  (`edit/`, `pip/`, `_compose/`) → fila «⏸ CHECKPOINT» en cada cola con el comando exacto de retome → memoria del proyecto.
- ⛔ Al RETOMAR (lección 30-09): la cola miente por atraso — ad6 figuraba «esperando RAM» con el final entregado, ad4
  «CTA pendiente» ya hecho, «las 8 re-pegadas» con 2 finales de antes. ANTES de lanzar una corrección: `ls -la` de
  `FINAL CLAUDE/<proy>-adN.mp4`, `edit/final.mp4`, `edit/_old/` y el `_HISTORIAL.md` de la pieza; y `--solo cierre` de
  toda pieza entregada sin historial (ad6 tenía 2 rojos escondidos). Lo que se reconcilia se reescribe en la cola.

- ⏱ **TIEMPOS POR PASO (Leandro 06-10, FOUNDER R4: «registrá los tiempos que te lleva cada paso»)**: el coordinador marca cada paso del proyecto con `python scripts/estado/tiempos_founder.py FOUNDER/<PROY> --marca "<paso>"` (inicio) y `--marca "<paso>" --fin` (fin), con `--hora "DD-MM HH:MM"` si se reconstruye de un log; las esperas de Leandro empiezan con «espera…» (no suman al trabajo). Las piezas se miden solas (job → av_nosubs_ORIGINAL → compuesto_sin_texto → final → FINAL CLAUDE). Informe: el mismo comando sin `--marca` → `<proy>/_TIEMPOS.md`; se reporta a Leandro al entregar cada carpeta. ⛔ No por fecha de un archivo editado a mano: Edit/Write lo re-crean (medido: «1,5 h» de transcripción que fueron 20 s). (Leandro 06-10: «registra los tiempos que te lleva cada paso»)

## 9 · Lecciones del 30-09 (R2-GON + R2-LEJO) — qué hacer, qué NO hacer, errores propios
**Hacer**
- Fin de toma: `fin_de_toma.py` tras cortar (§3). Lectura de coherencia del ENTREGABLE (§6) antes de entregar.
- B-roll: cruzar TODOS los ledgers FOUNDER (Gonza y Alejo, R1 y R2) y los `compose.json` con claves `src` Y `clip`
  (LEJO ad7 compartía 5 fondos con GON; Leandro: se reemplazan). Clip SIN descripción en `_INDICE_GEMINI.json` no se elige
  (así entró una calle de NY con cara en «resignada»). Asentar el ledger al elegir, no «después».
- Cutaway que termina junto a un salto interno del a-roll (`timeline.json` «removed»): correr el `t1` al cuadro del
  salto (1 cuadro suelto = cuadro intruso). Fondos: SIEMPRE `matte_tm.mp4` (tpad start1/stop3 + tmedian r1 + trim; con
  stop=1 sale N−1) — sin él, parpadeo de 1 cuadro.
- Split en el MEDIO del video sin tocar PIP/fondos: marco_pip → split → empalme POR CUADROS con el audio de av_pip.
- Alargar una toma de una pieza ya compuesta: `--hasta cortes --seguir` (NO `--rehacer-job`: pisa fix/silueta), delta
  por toma (la siguiente puede perder 1 cuadro de cabeza), matte parcial de los cuadros nuevos, reusar el split si queda
  antes del cambio (R2-GON ad2: 14 min).
- `ugc_dinamico --verificar` ROJO «la persona tapa X %» sobre un fondo/cutaway 3D: casi siempre rembg tomando el 3D por
  persona (LEJO ad5 36 % → 0 % con el matte de la persona sola: `scripts/verificar/tapado_real_vs_3d.py`; GON ad2/ad4) →
  medir y DECLARAR en `_edicion.json`; con un fondo NUEVO, probar otro clip antes que tocar el plan.
- `silueta_fuerza` la que imprime `_logs/<p>_cierre/qa_contraste_render.log` de ESA pieza (ad6 pidió 0,40, no 1,0).
- Palabra EXTRA de ≤ 2 letras que el founder dijo («frentes DE esta», «hoy EN 2x1»): gana el guión → `fix_seq`, no
  `subs_declarado.json` (el gate la rechaza como elisión).
- ⛔ CORRECCIÓN que no cambia lo que se dice (voz FV4, contraste, luces): `--desde <paso> --hasta fx` + duración igual;
  sin transcribir ni cierre completo (Leandro 30-09). La voz FV4 en piezas ya compuestas: `voz_fv4_en_base.py`; si
  frena por SINCRONÍA, ver IMPREVISTOS (empalme de +1 cuadro en la composición).
**No hacer**
- No confiar en un «ACEPTADO» del cierre sin leer QUÉ cita (cuadro_intruso de ad7 se «aceptó» con una fila de ad1).
- No dar por buena una Fase A «toda verde» sin comparar N takes con los `0N.mp4` (ad7: 4 de 6, faltaban transcripts).
- No escribir en el brief un número copiado de otra pieza (silueta 1,0 «como ad4/5/7»).
- No editar archivos desde el shell (hook de la casa): leer JSON con `ctx_execute`/PowerShell; ni heredoc ni `python -c` con `open(`.
**Errores míos (coordinador) del 30-09**: elegí fondos por nombre sin cruzar el ledger de Alejo (2 repetidos con LEJO
ad7) · no leí la transcripción de los entregables (3 tomas mochas pasaron) · brief de ad6 con silueta copiada · di por
cierto el estado de la cola sin mirar el disco en ad4/ad6.

## Pantalla verde: centro o esquina según el fondo (07-10)

Leandro (auditoría R4-MADRE, 07-10): cuando el fondo de la «pantalla verde» es un b-roll de PERSONAS (gente, una mujer con el frasco, alguien sonriendo), el founder centrado lo tapa y el fondo no se ve → el founder va en PIP ESQUINA ACHICADO (abajo). Centrado sólo con fondos sin persona (3D, objeto, lugar) donde lo que importa del fondo queda a los costados. Además el recorte en esquina tiene que estar limpio: en ad1 28,47 y 40,27 «Gonza mal recortado en esquina» — revisar el borde del matte (MatAnyone) en los tramos de esquina antes de entregar. (Leandro 07-10: «auditoría R4-MADRE ad1 24,37: «no se ve el b-roll de fondo, es decir, tapa Gonza. lo que es de tipo personas, debes hacerlo pip esquina achicado. pd: revisa que gonza no esté mal cortado» · ad1 28,47 y 40,27: «gonza mal recortado en esquina»»)

Card de comentario ≠ pantalla verde (Leandro 07-10, SUSC ad5: «cuando pones comentarios, no pones croma pip b-roll de fondo»; ad5 tenía la card «Volví a dormir de corrido.» sobre una pantalla verde centrada con una pareja durmiendo de fondo): mientras una card de comentario está en cuadro, la persona va en su a-roll normal, sin recorte sobre b-roll. Los dos recursos juntos saturan; la pantalla verde va en otro tramo. (Leandro 07-10: «cuando pones comentarios, no pones croma pip b-roll de fondo»)

Comentarios (Leandro 07-10: «para cuando precises comentarios, siempre aquí C:\Users\user\Downloads\comments»): toda card de comentario sale de esa carpeta — capturas reales (.png/.jpeg) cuyo nombre de archivo ES el texto del comentario (p. ej. «Hoy dormí toda la noche, no lo puedo creer.png», «Duermo con la tele prendida para tapar el zumbido.png»). Se elige leyendo los nombres (`ls`), por lo que cuenta la voz en ese tramo; se aplica con `aplicar_cards_reales.py`. Generar una card (`make_cards_founder.py`, avatar con inicial) sólo si ninguna captura dice lo que hace falta, y se avisa. Siguen las reglas de card: sólo donde la voz menciona un comentario o algo dicho por otros; nunca tapa cara ni subtítulo; sin pantalla verde de fondo mientras está en cuadro. (Leandro 07-10: «para cuando precises comentarios, siempre aquí "C:\Users\user\Downloads\comments"»)

(08-10, Leandro: «si nombra comentarios(plural), añadir inserts de muchos comentarios» · «JOACO-ad6: te faltó el comentario») Plural (comentarios, «nos escriben», «me preguntan», «te lo dicen estos comentarios») → varios inserts de capturas REALES (`aplicar_cards_reales.py`), arriba/detrás de la cabeza o en cascada, ≥3, sin tapar cara ni subtítulo; singular («esta es de una clienta…») → una card con ESE comentario (la captura cuyo nombre más se parece, o generada con `make_cards_founder.py` si ninguna sirve, avisando). ⛔ Error del coordinador 08-10: en R4-JOACO la ficha decía «Sin card (decisión «de la misma manera»)» leyendo «como ÁNGULOS single» como «sin cards»; pero la regla del 06-10 (card donde la voz cita) no la apaga una variante. Gate pendiente: `plan_broll.py`/cierre rojo «CITA SIN CARD» si el texto trae un disparador y la pieza no tiene cards. (Leandro 08-10: «si nombra comentarios(plural), añadir inserts de muchos comentarios · JOACO-ad6: te faltó el comentario»)

(08-10, Leandro, R4-JOACO ad5: «desde el inicio al segundo 0:05 deberías haber añadido comment, por mini-pausa cambiar la posición del comment…») Secuencia de la card de comentario por TRAMOS de minipausa: (1) el tramo donde se nombra el comentario/la pregunta («la pregunta que más nos hacen: ¿lo tengo que tomar toda la vida?») → captura real CENTRADA, a TODO EL ANCHO (forma a), tapando todo; (2) en la minipausa cambia de posición → el mismo comentario (o los siguientes si son varios) DETRÁS DE LA CABEZA, arriba, con la persona recortada por delante (forma b; la matte de MatAnyone del hook sirve). Cada cambio en una minipausa real (`pausas_audio.py`). Con card, el tramo va sobre el a-roll normal, no sobre pantalla verde con b-roll (regla 07-10). Vale para «nos preguntan / nos escriben / una clienta me dijo» en cualquier parte del video. (Leandro 08-10: «desde el inicio al segundo 0:05 deberías haber añadido comment, por mini-pausa cambiar la posición del comment (cuando se nombra el comment poner insert en el centro que tape todo y ocupe todo el ancho del encuadre, y en la mini-pausa, o sea el otro tramo, poner el comment detrás de la cabeza de la persona)»)

(08-10, Leandro: «cuando pip croma centrado sin achicar, siempre 3d o unboxing o frasco Mentra UGC… más adelante te puedo declarar algunos b-rolls que no cumplan… que tal b-roll es hábil para croma centro, pip centro, etc.» · «los videos que te dé para corregir hazlos») El fondo de la pantalla verde con la persona CENTRADA sin achicar sólo puede ser: (1) 3D (carpetas `*/3d`, `pitido/3d`, `oido/*`, `sublingual/3d`), (2) UNBOXING (`frasco/unboxing/*`, manos abriendo la caja de Mentra) o (3) FRASCO MENTRA UGC (el frasco real en mano/mesa). Cualquier otro clip (stock de calendario, reloj, pastillas, paquetes genéricos…) va SÓLO si figura en `scripts/banco/croma_centro_habiles.json` (lo que Leandro declare, con cita y fecha). Con fondo de persona sigue la regla de la ESQUINA achicada. Se aplica a toda pieza nueva y a cada pieza que Leandro mande a corregir (en esa corrección se revisa también el fondo del hook). Gate pendiente: `plan_broll.py`/`recomponer_verdes` rojo «FONDO CROMA CENTRO NO HÁBIL». (Leandro 08-10: «NUEVA REGLA: cuando pip croma centrado sin achicar, siempre 3d o unboxing o frasco Mentra UGC. puede que mas adelante te pueda declarar algunos b-rolls que no cumplan con esos 3, pero aún así se pueden poner mientras 'pip croma centrado sin achicar'»)
