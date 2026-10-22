# EDICION CORTES Y MOTOR

> **Leer cuando:** EDITAR con el motor (build.py): trim/VAD, ancla «Corte», leak, aire, final de take, recorte interno, runner/editar.py, trampas de Windows, Whisper/MFA, cadencia del hook, capas.
> Texto completo de cada regla, movido de `CLAUDE.md` el 2026-09-25 (ahí queda UNA línea por regla).
> Si una línea de `CLAUDE.md` y este texto discrepan, **manda este texto**. Regla nueva de este tema → acá.

- **Trim de silencios: SIEMPRE VAD** (`trim_vad.py`, replica `speech_bounds` de /edicion-aroll).
  NUNCA `silencedetect` crudo. **Y el FINAL también sale del VAD, no de Whisper** (fix 2026-08-02):
  el transcript y el final audible real discrepan **240 ms de media, 640 el peor caso**, y solo 18
  de 66 takes caían dentro de ±100 ms — el PAD fijo de 160 ms no puede absorber eso. Dos guardas
  obligatorias: VAD limitado a la ventana previa al ancla `Corte`, y **último tramo ≥200 ms** (los
  clips de Veo dejan pulsos de 40-60 ms que arrastran el corte). Memoria `corte-fin-por-vad-no-whisper`.
  ⛔⛔ **Y EL ANCLA SE UBICA POR LA SEÑAL, NO POR WHISPER** (2026-08-30, después de que Leandro
  escuchara el «Cor» en el hook de VIDS3-c3). `corte_s` salía del `start` de Whisper y **Whisper
  llega tarde: +100 ms de mediana** sobre los 55 takes con ancla de R52+VIDS3. Como el techo se
  calcula desde ahí (`corte_s − GUARD_ANCLA`), el guard de 60 ms protegía un punto ya pasado el
  ataque real, y en **6 takes** (hasta −246 ms) el ancla quedó DENTRO del entregable. El VAD
  tampoco salvaba: para él la /k/ de «Corte» **es voz**, así que `end_ref` la incluía y el
  `max(end_ref, techo)` la dejaba entrar igual — los dos mecanismos fallaban por la misma causa.
  Arreglado con **`build.py::ataque_ancla`**: busca el primer salto de ~20 dB en
  `[fin de la última palabra, corte_s+0,15]`, sólo mueve el ancla **hacia atrás**, y si cae antes
  del fin de voz del VAD recorta también ese fin de voz. **`build.py` imprime `ancla reubicada …`**
  por cada take corregido (en R52 fueron 6 de 7 por pieza). ⚠ **Ningún gate lo veía** —el clip sale
  bien, el transcript está normalizado, `qa_subs_guion` da verde—: sólo se escucha.
  Memoria `ancla-se-ubica-por-la-senal`.
  ⛔ **Y EL CORTE SE MIDE DESDE LA PALABRA ANTERIOR AL ANCLA, NO DESDE EL ANCLA** (Leandro,
  2026-08-23: *«no debes cortar el clip antes de que diga "Corte", sino que debes cortar justo
  después de la palabra ANTERIOR a "Corte"»*). El punto de corte es **`fin de voz + handle`**
  siempre; **«Corte» es un TECHO** que no se toca (`GUARD_ANCLA = 60 ms`), nunca una referencia
  desde la cual medir hacia atrás. Medido sobre los 104 takes de R46+R47 con la fórmula vieja
  —`min(fin+160 ms, ancla−30 ms)`—: en **17 (16 %)** mandaba el ancla y el corte quedaba **a 30 ms**
  de ella, con la cola apretada a 30-100 ms en 7 takes — o sea, **dos takes idénticos terminaban
  distinto según cuándo el motor decidiera decir el ancla**. Y su piso `max(fin+0,02, …)` podía
  dejar el corte **PASADO** el ancla cuando Whisper le da un start pegado a la palabra anterior: el
  ataque de «Corte» quedaba en el entregable. Cuando el hueco no da para el handle completo se
  corta lo más tarde posible sin entrar al ancla y **el build lo imprime** (`cola corta …`), que es
  la diferencia entre una limitación física y un defecto silencioso.
  Memoria `corte-ancla-recorte`.
  ⛔ **Y SI EL MOTOR SE COME EL ANCLA NO PASA NADA — pero la ALUCINACIÓN de Whisper sí rompe**
  (2026-09-01). El corte sale de **la última palabra del BLOQUE del guión** + el fin de voz; el
  ancla es sólo techo, así que los takes sin «Corte.» cortan bien (6 de 39 en R54b). Lo que sí
  rompe es la muletilla que **Whisper inventa sobre el silencio final** —«¡Suscríbete!», «Gracias
  por ver el video», «Amara.org»—: queda como primera palabra sobrante, fija `corte_s` ahí y
  `ataque_ancla` la reubica hasta **pegarla al fin de la voz**, dejando **cola cero**. Medido en
  R54b: 8 de 39 takes cortados por ese techo y el peor con **voz a −8 dB a 150 ms del corte**
  (mordía «sangre»). `build.py` ahora la descarta **dos veces** —al calcular el corte y al armar el
  timeline—, porque al recuperar el handle el fantasma quedaba dentro de la ventana y se quemaba
  como subtítulo. ⚠ Y el aviso `cola corta` pasó a **`!! COLA CERO` + resumen al cerrar**: existía,
  pero se perdía entre 40 líneas de log y por eso no lo vi. Memoria
  `alucinacion-de-whisper-pega-el-corte`.
  ⛔ **Y HAY QUE SACAR EL SONIDO COLADO AL INICIO, ANTES DE LA 1ª PALABRA DEL BLOQUE** (Leandro,
  2026-09-19: *«cuando recortas un clip a-roll, debes chequear (y quitar) si también existe un
  sonido colado AL INICIO del clip previo a la primera palabra del bloque. normalmente existe este
  problema en los dualcast»*). Es el **espejo de `ataque_ancla`, pero al comienzo**: todas las
  reglas de arriba cuidan la cola; ésta el arranque. El HEAD fijo (`1ª palabra − 0,10`) no alcanza
  —la cola de la OTRA voz del dualcast, una respiración o una sílaba suelta o cae dentro de esos
  100 ms o Whisper la toma como la 1ª "palabra" y queda adentro—. Se saca por **envolvente RMS
  20 ms** en `[w0−0,8 , w0+0,15]`: piso de sala = percentil 20, voz = piso + 8 dB; se ubica el
  onset REAL de la palabra (run de voz más tardío que empieza ≤ marca +0,15) y si hay una ráfaga
  ANTES separada por **≥100 ms de silencio**, el head se pone en el onset y la deja afuera. De paso
  arregla el atraso de Whisper al arrancar. Hecho en **`asmr61.py::head_sin_leak`** (imprime
  `!! LEAK INICIO removido …`). ⚠ La envolvente saca el leak ACÚSTICO; si Whisper lo transcribe
  como palabra real se caza en el **subtítulo quemado** (la 1ª palabra del sub = la 1ª del bloque).
  ⭐ **REIMPLEMENTADO EN EL MOTOR el 2026-09-23**: `build.py::head_sin_leak`, que corre por default
  en todo take (`"head_leak": false` lo apaga; en `keep_internal`/dualcast-beat no corre). Con leak,
  el head **NO va `head_pad` antes del onset —eso lo dejaría adentro— sino pegado al onset**, con
  40 ms de guarda para no morder el ataque. Imprime `!! LEAK INICIO removido …`.
  ⚠ **Se perdió una vez**: vivía en `asmr61.py`, un scratchpad, y la regla quedó meses documentada
  **sin implementación**. Es el modo de falla de `IMPREVISTOS.md` §7 — lo que queda en el
  scratchpad desaparece y el doc apunta al vacío. Por eso ahora está en el motor.
  ⚠ **Probado** con `scripts/verificar/test_head_leak.py`: 3 casos sintéticos de control (leak ·
  sin leak · ráfaga pegada, que NO es leak) y 38 takes reales de R64 → **0 falsos positivos**.
  ⛔ **Todavía sin ejercitar sobre un leak REAL**: R64 no tiene dualcast filmado, y en talking-head
  el motor arranca a hablar en el frame 0 (Whisper da 0,00 en los 38), así que no hay lugar para
  una ráfaga previa. **La primera pieza de dualcast que llegue hay que mirarla.**
  Pendiente el chequeo en `qa_cortes.py`. Memoria `leak-al-inicio-del-clip`.
  En el pipeline **VO sobre b-roll** (`build_av.py`) el silencedetect es
  del builder y con el default `d=0.25` **se come la respiración** de un VO de ElevenLabs: pasarle
  `silence_d` alto (1.2) en el storyboard. Copia parametrizada de referencia: `SAB1 MENTRA/_build_av9.py`
  (también agrega `in` por beat, para que un clip que vuelve entre por OTRO tramo).
  ⛔⛔ **VO sobre b-roll que al recortar queda DEMASIADO CORTA → se dejan silencios, recortando PRIMERO los
  baches más grandes, y se VERIFICAN los tiempos** (Leandro 03-10: «gestiona los recortes dejando algunos
  silencios» · «primero recorta los silencios/baches más notorios/grandes» · «ahí obligatoriamente haces una
  verificación de los tiempos»). Piso: `"vo_min_s"` del storyboard o clips distintos × `"plano_min_s"` (1,8 s
  desde el 04-10; con 2,0 los planos SUMADOS para cubrir el guión alargaban la voz — R68-ad2). `build_av.py` busca el NIVEL L más alto que llega al piso: toda pausa con
  puntuación más larga que L se corta a max(objetivo, L) — los baches grandes siempre se cortan, los silencios
  que quedan son los chicos —; topes aparte 0,60 s · seguido 0,30 s; una respiración sin puntuación va siempre
  a su objetivo; nunca más que la pausa natural. El timeline guarda `devueltas` y `vo_min_s`, y
  `aire_bloques.py <T> <p> --vo` verifica cada silencio dejado ±30 ms sobre lo que suena y que la VO final dure
  lo que decidió el motor (rojo si no); bajo el piso sin más pausas = aviso → más planos cortos o `PLANO FUERA`.
  Probado 03-10 sobre una copia de R68-ad2 con piso 41 s: 37,4 → 40,3 s, 17 silencios, 35/35 en banda.
- ⛔⛔ **EL AIRE ENTRE BLOQUES SE INSERTA — NO SALE DEL CLIP** (2026-09-22): el clip trae **59 ms**
  contra los ~150 de la casa, y `tail` no lo arregla. `build.py` agrega `"aire"` (0,12 s) al final
  de cada take. **Y el fade del final de take no entra a la palabra.** Detalle y verificación en
  **`IMPREVISTOS.md` §2**.
- ⛔ **EL FINAL DEL TAKE ES UN CORTE, NO UN CONGELADO** (2026-09-24): Veo cambia de toma pegado al fin de la voz y el aire era un cuadro clonado → «el final de cada clip se buguea». Arreglado en `build.py` (`cambio_de_plano`); **re-construir lo armado antes**. `IMPREVISTOS.md` §2.
- ⛔ **EL AVATAR «TIEMBLA» AL TERMINAR UN TAKE = el silencio final recortado como pausa interna** (Whisper estira la
  última palabra); y el **«Corte» que Whisper no transcribe** no tenía techo. Arreglados en `build.py` (2026-09-23,
  casos 11-12 de `test_cortes.py`): **toda pieza armada antes se re-construye**. `IMPREVISTOS.md` §2.
- ⛔ **Un guión que dice «corto/corta» cortaba el take ahí** (`anclar` lo tomaba por el ancla «Corte»); arreglado 2026-09-23. `IMPREVISTOS.md` §2.
- ⛔⛔ **LA COSTURA ENTRE CLIPS: CABEZA JUSTO ANTES DE LA 1ª PALABRA, HUECO PAREJO** (Leandro, 2026-09-27:
  *«la distancia entre ultima palabra de un clip y primera palabra del siguiente clip, no queremos que
  corte la fluidez. preferible que el 80% de los recortes del principio de un clip sea justo antes sobre
  la primera palabra. esto es excelente para la retención (obviamente JAMÁS cortando la palabra)»* ·
  *«esto para futuro TAMBIEN»*). Se mide sobre el audio real de cada costura. Hay que cumplir tres cosas:
  (1) en ≥80 % de los clips la cabeza queda justo antes del ataque audible de la 1ª palabra;
  (2) nunca se muerde la palabra (el piso lo pone `qa_cortes`);
  (3) el hueco total (cola de uno + cabeza del siguiente) es PAREJO: ni pegado ni con una pausa que corte.
  Medido antes del arreglo, sobre R66 (c1 c2 c4 c5 c6, 42 costuras): la cabeza ya era ≤20 ms en 36 de 42 (86 %), pero
  el hueco iba de 10 ms a 240 ms dentro de una misma pieza (c1). El problema es la COLA, no la cabeza.
  ⚠ CORREGIDO el mismo día: ese «≤20 ms» era el instrumento viejo (−35 fijo contaba el tono de sala
  como voz); medido bien, las cabezas eran 130-175 ms. Y el hueco NO es uno: **punto y aparte =
  0,185 s ± 0,030 · coma / punto y seguido = 0,080 s ± 0,030** (Leandro: *«…un hueco como el del
  anteúltimo y último clip de r66 c1… si es digno de coma o punto y seguido… como entre 0:13 y
  0:14»*; medidos sobre la voz sola del R66-c1 de las 05:20). Clase por guión (`seccion` del job):
  termina en . ? ! y cambia la sección del arco en la costura → aparte; si no → seguido. Cabeza
  25 ms antes del ataque, cola 30 ms después del fin audible, el resto es AIRE (silencio) sobre
  cuadros reales — de la cola, o de la cabeza del clip siguiente con el audio mudo. Motor:
  `build.py` (LA COSTURA) · gate: `scripts/verificar/aire_bloques.py` · IMPREVISTOS §2.
  **VO sobre b-roll** (27-09, R67-c1): la misma regla, pausa por pausa de la voz — motor
  `~/.claude/skills/ugc-broll-ad/build_av.py` (default, `"guion"` en el storyboard) · gate
  `aire_bloques.py <T> <p> --vo`. Nunca un runner propio copiado de `build_av`.
  ⛔ **El hueco NO es uno solo: son DOS, según la puntuación** (Leandro, 2026-09-27: *«cuando hablamos de
  oraciones dignas de punto y aparte, un hueco como el del anteúltimo y último clip de r66 c1. si es digno
  de coma o punto y seguido debe ser como entre 0:13 y 0:14»*).
  - **Punto y aparte** (cambia la idea o la sección del arco) → hueco LARGO. Referencia: la última costura de
    `FINAL CLAUDE/R66-c1.mp4` (versión del 27-09 05:20, cerca de 56,4 s).
  - **Coma o punto y seguido** → hueco CORTO. Referencia: la costura de 0:13-0:14 del mismo archivo (cerca de 14,2 s).
  ⛔ **EN TIEMPO** (Leandro: *«ponlo en tiempo más que nada»*), del fin audible de la última palabra al ataque de la
  primera: **aparte = 0,185 s ± 0,030** · **seguido/coma = 0,080 s ± 0,030**. Se midió sobre la VOZ SOLA del
  R66-c1 viejo: se re-armó su spine y se verificó contra el entregable (misma duración, correlación ≥0,94); envolvente
  de 5 ms con pasa-altos a 300 Hz, y dio lo mismo con −35 dBFS fijo.
  - Costura de 14,10 s («…resignarse.» → «El problema…»): 80 ms.
  - Costura de 56,30 s («…garantía.» → «Y hoy…»): 185 ms, 25 de cola + 160 de cabeza.
  ⚠ La primera medición se hizo sobre el final CON MÚSICA y dio 0,30-0,52 s: salió larga porque la música tapa
  las sílabas finales. **Estos huecos no se miden con la música puesta.** La clasificación de cada costura sale del GUIÓN,
  no de Whisper.
  ⛔ **Las dos puntas van JUSTAS y ninguna pisa la palabra** (Leandro, 2026-09-27: *«recuerda, no pisar la palabra,
  sino justo antes/después»*). La cabeza se corta justo ANTES del ataque; la cola, justo DESPUÉS del final audible,
  con el decaimiento incluido. El hueco largo o corto se arma con AIRE insertado entre las dos, no dejando
  colgado el ruido del clip.
  ⛔⛔ **Las dos referencias de hueco son FUNDAMENTALES** (Leandro, 2026-09-27: *«eso como fundamental»*). Toda
  costura tiene que cumplir su hueco; «sin material, se reporta» NO alcanza.
  ⛔⛔ **COSTURA SIN MATERIAL — el orden de arreglo, DEFAULT del motor** (Leandro, 2026-09-27: *«¿no tienes los
  clips crudos? los debes de tener»* → *«resuelve con transición»*): cuando la cola no tiene cuadros reales
  hasta el hueco objetivo, **no** se completa en silencio la cabeza del siguiente como primera opción — eso
  queda de red, al final:
  1. **El aire sigue de largo con cuadros REALES del crudo, cruzando el `cambio_de_plano`** (la OTRA toma que
     Veo deja pegada al fin de la voz dentro del mismo archivo) hasta el ancla/duración del clip — es el techo
     real, ya no el cambio de plano. El salto de encuadre que eso deja se **TAPA con la transición de luz**: el
     pico de la luz se retiman para caer sobre el salto (no sólo sobre el corte de bloque, que queda pegado
     <0,2 s después, dentro de la misma ventana brillante — sigue siendo UNA luz por costura, no dos). Si esa
     luz quedara a <2 s de otra (`MIN_SEP`), va whip espejo ahí en su lugar (mudo, antes de subs), nunca las dos
     juntas en el mismo corte. Motor: `build.py::cambio_de_plano` + `vlim` (ya no tapado por el cambio de
     plano) + `salto_plano` por take en `timeline.json`; lo consume `fx_pass.py::cuts_from_timeline` sin flags
     nuevos (automático con `--cuts-from-timeline`).
  2. **Si ni el crudo ENTERO hasta el ancla/duración alcanza** (el clip se acaba: `aire_bloques` sigue marcando
     «PEGADO sin material»), **Plan B: cámara lenta LEVE** de esos mismos cuadros reales (nunca freeze, nunca
     clona el último cuadro) — `setpts` + `minterpolate=mi_mode=blend` (con 3-5 cuadros reales el modo por
     movimiento compensado alucina; blend sólo funde uno con el otro), estirando el tramo real al Naire que
     pide el hueco (tope 1,6x: más que eso ya se nota). Opt-in por take (no es automático: se activa cuando el
     Plan 1 reportó el faltante): `t["aire_lento"]=true` en el job, vía
     `scripts/verificar/parchar_job.py <TANDA> <pieza> --aire-lento <clip>` (nunca re-correr `armar_job`).
  3. **Recién si 1 y 2 no alcanzan**, la cabeza del siguiente en silencio digital sobre sus propios cuadros
     reales (`_mudo`/`COSTURA_DEUDA`, lo que ya hacía el motor) — y si tampoco eso cierra el hueco, se reporta
     y se para: no se inventa con freeze ni con un corte J/L fabricado.
  Caso real (R66, 27-09): c2 5→6 y c4 0→1/6→7 cerraron con el Plan 1 (cruzando el cambio de plano + luz
  retimada); c4 5→6 sólo tenía ~130 ms reales en TODO el clip (voz hasta 7,85 s de un clip de 8,00 s) — no
  alcanzaba ni al máximo, y cerró con el Plan B (factor ~1,4x).
- ⛔ **LOS SILENCIOS SE RECORTAN SIEMPRE, aunque el guión pida una pausa** (Leandro, 2026-09-27, R66-c2:
  *«recortar silencios siempre»*). El guión de c2 pedía 2 s de silencio después de «y mirá». El clip
  vino sin la pausa y quedó sin la pausa: no se inserta un silencio (tampoco congelando imagen ni
  regenerando) y no se pregunta. La acotación de pausa del guión del cliente se ignora en edición.
- ⛔ **RECORTAR DENTRO DEL TAKE ES EL ESTÁNDAR** (Leandro, 2026-09-06: *«que cortar dentro de los
  takes sea el estándar»*). `build.py` saca las **pausas internas** (dead air) de TODO take por
  default: **`internal_pauses_env`** mide la **envolvente RMS de 20 ms** entre la 1ª y la última
  palabra (umbral `max(-38 dBFS, voz−24 dB)`, run **>0,24 s = `GAP_INT`**, handle 0,09 s a cada
  lado) y lo une a `removed`. **NO depende de Whisper ni de `silencedetect`** — que erraban (Whisper
  desfasa el borde de palabra, silencedetect no ve el ruido de sala a −25/−37 dB): ése era el modo
  de falla que obligaba a cortar a mano. **Única excepción: `keep_internal`** (dualcast, conserva el
  beat pregunta→respuesta) apaga TODO recorte interno. El recorte **manual** por `removed`/`start`/
  `tail` en el job sigue para sacar una cláusula o ad-lib puntual. Es aditivo y conservador (en R45,
  2→3 cortes sin sobre-cortar). Memoria `recorte-interno-de-take`.
- ⛔⛔ **UN RUNNER PROPIO DE TANDA NO EXIME DE LOS CORTES: `anclar_bloques` + `qa_cortes` A 0/0 VAN
  SÍ O SÍ** (2026-09-16, verificado supervisando fork2/fork3). La causa REAL de que **otras
  sesiones** entreguen con «Corte»/palabra cortada NO es que falte el runbook —PASO 4.ANTES lo
  tiene— sino que cada sesión escribe su `edit_rNN.sh`/`build_dNN.sh` y **ese script se saltea el
  gate**: fork2 y fork3 anotaron *«noche no se corrió qa_cortes»* y los forks viejos *«no corrí
  qa_cortes, si querés lo paso»*. **Todo runner —día Y noche, a-roll Y b-roll— incluye**: (1)
  `anclar_bloques.py` tras `armar_job` (PASO FIJO; el runner de b-roll que lo saltea deja «Corte.»
  literal en el video), (2) `fin_por_guion:true` + `tail 0.05` en TODOS los takes como default del
  split, (3) `qa_cortes.py` en **bucle build→qa hasta 0 muerde · 0 chasquido**, stragglers por
  envolvente del clip fuente. ⛔ **NO re-correr `armar_job` para arreglar un corte: pisa el job y
  BORRA los tails** — se parchea el job existente y se rehace sólo build→(split)→subs. Método
  literal: memoria `cortes-precisos-metodo-estandar` (+ `broll-normal-tambien-necesita-anclar`).
  ⚡ **Y DESDE EL 2026-09-22 NO HACE FALTA ESCRIBIR EL RUNNER: `python editar.py <TANDA>`.**
  Ataca la causa, no el síntoma — mientras el runner sea a mano, la guarda depende de que el que
  lo escribe se acuerde, y lo medido es que no se acuerda. `editar.py` trae los **tres** controles
  del build (`qa_cortes` + `qa_orden_bloques` + `qa_subs_guion`) **como paso de la ruta**, con el
  bucle build→qa, y **se niega a pisar un `job.json` existente** sin `--rehacer-job`. Resuelve solo
  dónde vive cada herramienta y pone `PYTHONUTF8` en cada llamada.
  ⚠ **No es una jaula**: `--desde/--hasta/--solo/--saltear`, `-o <paso>:<flags>` para pasar flags
  sueltos, `-n` para ver los comandos sin correrlos, `--estado` para saber dónde quedó cada pieza.
  Lo que cada tanda tenía en su `edit_rNN.sh` va declarado en `<TANDA>/_edicion.json`.
  Ficha en `TOOLING.md`; `python editar.py --help`. Memoria `editar-py-orquestador`.
- ⛔ **CUATRO TRAMPAS QUE ROMPEN EN SILENCIO AL EDITAR EN WINDOWS** (2026-09-16, medidas armando
  R60): (1) **filename con `…` (U+2026) / `(1)` / unicode** hace fallar `mv` y ffmpeg con «Invalid
  argument» → la aceleración y todo paso ffmpeg se hace en **Python con temporales ASCII**
  (`_in.mp4`/`_out.mp4`, `os.replace`), ffmpeg nunca ve la ruta unicode; (2) **`transcribir.py`
  SALTA los `.json` que ya existen** → re-transcribir da «0 clips»: hay que **borrar el transcript
  viejo primero** (p.ej. tras acelerar un hook o recortar el fuente); (3) **los backups
  `.SLOWBAK`/`.CTBAK` dentro de `adN` se transcriben** y meten clips duplicados que confunden el
  mapeo → van **fuera de adN** (`_slowbak/`, `_ct/`); (4) **`armar_job` no encuentra piezas sin el
  header `# PARTE 1 — LOS GUIONES`** en el `.md` de guiones (crea 0 job.json, sin error claro). Y
  el filtro de mezcla de música es **`loudnorm`**, no `aloudnorm`. Memoria
  `imprevistos-edicion-windows-ffmpeg`.
  ⛔ **Y DOS MÁS (2026-09-22), que se ven recién en el ENTREGABLE:** (5) `concat -c copy` entre
  tramos de **distinto fps** deja timestamps no monótonos y el siguiente re-encode los resuelve
  **estirando** los cuadros: un freeze de 1,0 s llegó durando 1,87 s. (6) **`-ss` puede devolver
  el mismo cuadro para tiempos distintos.** Las dos, con el método de verificación, en
  **`IMPREVISTOS.md` §1 y §2**.
- **EL HOOK Y EL CTA PUEDEN IR MÁS RÁPIDOS QUE EL CUERPO** (2026-08-15, declarado en R43-c9): el
  motor entrega todos los clips al mismo ritmo tranquilo, y ahí el hook pierde captura y el CTA
  suena a que la pieza ya terminó. **`build.py` no tiene parámetro de velocidad**: se acelera el
  **clip fuente antes del job** (`setpts=PTS/1.08` + **`atempo=1.08`**, que conserva el tono),
  **tope 1,09×**, marcando el archivo (`_x108.mp4`) y **re-transcribiendo** después. Sólo hook y
  CTA. `RUNBOOK-EDITAR-ADN.md` PASO 3.bis · memoria `cadencia-hook-y-cta-mas-rapidos`.
- **`xfade` de UN FRAME = video truncado, en silencio.** ffmpeg sale con rc=0 y sin warning. Las
  uniones sin transición **se concatenan**, no se xfadean; `build.py` agrupa en bloques y corta con
  error si la salida no da el largo esperado. Memoria `xfade-un-frame-trunca`.
- **Transcribir SIEMPRE con Whisper `medium`**, nunca `base`: el transcript define el trim y `base`
  pierde el ancla `Corte` y trunca la cola de la toma. Memoria `whisper-medium-no-base`.
- **MFA (alineación forzada) instalado 2026-08-02** — `mfa_align.py` + `mfa_dict.py`, env conda
  `aligner`. Cuando el guión es conocido y el clip lo dice fiel, **no se transcribe: se alinea**.
  Whisper desvía **83 ms de media en el inicio de cada palabra** (solo 35 % dentro de ±50 ms) y
  confunde *jingo/ginkgo*; MFA no puede errar la palabra. Sirve para **subs, karaoke y gatillos de
  b-roll**; para el corte de cola no cambia nada (coincide con el VAD ±40 ms). Diccionario propio
  `mentra_es` con las 234 palabras del estudio que le faltan al de MFA. Memoria
  `mfa-alineacion-forzada`.
Editar por capas re-renderizables (config → prebase av_nosubs → subs → final). NO borrar el prebase
para cambiar subs. Ledger de b-roll para no repetir. Ver memorias `zilvora-proyecto-capas`,
`mentra-broll-ledger`.

- ⭐⛔⛔ **CORRECCIÓN POR VENTANA y CERO DESFASE (Leandro 07-10: «al hacer una corrección, debes renderizar toooodo el video completo? … lo que no debe de ninguna manera pasar y debes asegurarte es: desfase/bug de corte/recorte y desfase de música. armalo»)**. Una corrección re-renderiza sólo la ventana corregida (extendida al corte del a-roll, renglón de subtítulo, luz del fx y cuadro clave más cercanos), trabajando por ÍNDICE DE CUADRO; el resto del video va por stream copy (final con GOP de 1 s) y el AUDIO se re-mezcla SIEMPRE entero desde las fuentes, nunca se empalma. Gate NO declarable `parche_integridad.py`: mismo nº de cuadros; fuera de la ventana cada cuadro idéntico; en el solape del empalme cuadro nuevo = viejo (nada corrido ni duplicado); música separada correlacionada por ventanas de 2 s contra la pista con su offset → desfase CONSTANTE ±1 ms y = declarado, sin saltos ni repeticiones, −32 LUFS ±1 y fade final; voz en sincronía con la imagen ±1 cuadro; `bordes_broll.py` entero en verde (incl. CORTE DESFASADO). Cambio de HABLA (toma acortada): reutiliza lo compuesto antes y después desplazado Δ cuadros y re-mapea todos los tiempos con un mapeo único; si no está soportado con seguridad, sale con error y va por la ruta completa. Herramienta `scripts/componer/parche_ventana.py` (07-10; **VIGENTE desde 08-10** para piezas entregadas: config en su lugar → parche `--aplicar` → `--solo cierre`; «NO SOPORTADO»/rojo → ruta completa; agente `editor` 9.ter; probado en R4-MADRE: texto ad4/ad5 verde, video ad4 rojo a3 porque el entregable era anterior a presets ×1,2 — cae a ruta completa, que es lo seguro; ver TOOLING y `_RECETAS-MANUAL.md`). (Leandro 07-10: «al hacer una corrección, debes renderizar toooodo el video completo? que propones para renderizar unicamente lo corregido? · lo que no debe de ninguna manera pasar y debes asegurarte es: desfase/bug de corte/recorte y desfase de música. armalo»)

## Cuadro intruso en una costura (07-10)

Dos «corte bug» de imagen el 07-10 (SUSC ad4 0:16, MADRE ad1 0:06) habían sido marcados por `cuadro_intruso` y se aceptaron como falso positivo («cae junto a una luz», «ya estaba en el build original»). En una costura de tomas el intruso es casi siempre REAL: el corte del crudo deja 1 cuadro del plano siguiente (cambio de plano del crudo a 1-3 cuadros del fin/inicio de la toma). Acción: medir la diferencia cuadro a cuadro alrededor de la costura y recortar el cuadro suelto en el JOB (o cubrir con el b-roll hasta el cuadro de la costura). Sólo se declara si el cuadro cae dentro de una luz del fx y `final_txt.mp4` (sin luces) da 0 intrusos. «Ya estaba en el build original» NO es motivo. (Claude 07-10, COORDINADOR)
