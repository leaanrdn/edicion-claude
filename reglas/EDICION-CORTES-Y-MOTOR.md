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
  ⚠ (03-11, Leandro) «Siempre» = ENTRE oraciones. Los mini-silencios DENTRO de la oración (entre palabras y
  minipausas) van según el ritmo del video: dinámico se recortan, pausado se dejan → § Silencios (03-11), al final.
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
  **tope 1,09×**, marcando el archivo (`_x108.mp4`) y **re-transcribiendo** después. Hook y
  CTA pedidos más rápidos (18-11: CUALQUIER toma lenta → hasta ×1,06, § Velocidad). `RUNBOOK-EDITAR-ADN.md` PASO 3.bis · memoria `cadencia-hook-y-cta-mas-rapidos`.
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


## Reglas traídas del índice (2026-10-09)
> Estaban sólo en CLAUDE.md; el índice se podó a ≤ 20 KB (`indice_claude.py`).

- **Runner:** `anclar_bloques` + `fin_por_guion:true` + `tail 0.05` + `qa_cortes` a 0 muerde / 0 chasquido. **No re-correr `armar_job`** para arreglar un corte (pisa el job): se parchea el job.
- **Windows:** rutas unicode → temporales ASCII · `transcribir.py` salta .json existentes · backups fuera de `adN` · `.md` necesita `# PARTE 1 — LOS GUIONES` · `concat -c copy` con distinto fps estira · `-ss` puede devolver el mismo cuadro · `PYTHONUTF8=1`.
- **VO sobre b-roll** (`build_av.py`): `silence_d` alto en el storyboard (el default 0,25 se come la respiración); ver `IMPREVISTOS.md`. ⛔⛔ **Si al recortar silencios la VO queda DEMASIADO CORTA → se dejan silencios, recortando PRIMERO los baches más grandes, y se VERIFICAN los tiempos** (Leandro 03-10; lo hace `build_av` solo con piso `vo_min_s`, y `aire_bloques --vo` verifica cada silencio dejado ±30 ms). Detalle `reglas/EDICION-CORTES-Y-MOTOR.md`.
- **Hook y CTA pueden ir más rápidos** (clip fuente acelerado, tope 1,09×, `_x108.mp4`, re-transcribir).
- **Overlays** estáticos, sin tapar caras (zona segura sin efecto desde 22-10 noche: bordes 0-1920).

(12-10, tras R74 de ~10 h) Un agente `editor` de UNA pieza: (1) PROHIBIDO `editar.py … --seguir` (sigue con las OTRAS piezas de la tanda y pisa al editor de esa pieza: R74 ad1 corrió ad7); (2) `editar.py` se corre en PRIMER PLANO con timeout 600000, nunca se espera con `until`/`sleep`/consultas repetidas (`gpu_lock` espera solo; cada consulta gasta un paso y los editores llegaban al tope de 100 pasos ESPERANDO); (3) el coordinador lanza ≤3 agentes en total si hay Whisper/GPU/recorte, por olas, y no abre otro frente con una tanda sin cerrar; (4) «entregada» = `--solo cierre` VERDE en el informe, no la existencia del mp4 en FINAL CLAUDE. (Leandro 12-10: «r74 esta causandote estragos. si a las 5am se cortó, tardaste 5 horas en editarlo, por lo tanto estas rehaciendo cosas por errores. ponte a pensar que sucede, que debes hacer, para finalizar todo bien.»)

(12-10, completos H26 ad1/ad3) Costura hook→CUERPO del COMPLETO (`hook_mas_cuerpo.py`): si para llegar a los 0,185 s de aire hay que rellenar con cuadros CRUDOS del final de la toma (salen sin reseñas/stickers/titular del hook → plano de 4 cuadros = «corte bug», `micro_plano`), NO se rellena: la costura va pegada con el aire que traen hook y cuerpo (Leandro: «prefiero que no haya dicho silencio a que haya un corte bug»). Default del script desde 12-10; `--relleno-crudo` vuelve al relleno viejo. B-roll estirado / split / pip compuestos siguen; si fallan, también sin relleno (no se aborta). ⏭ PARA REVER con Leandro más adelante (si el aire corto se nota: alargar la cola del hook al editarlo). (Leandro 12-10: «no importa ese silencio. prefiero que no haya dicho silencio a que haya un corte bug · anotalo para rever mas tarde tambien»)

## Corte bug: definición

CORTE BUG = dos cortes de imagen MUY juntos con un mini-plano en el medio donde NO se pronuncia ni una palabra (H21-ad10-completo 7,30→7,50 s: 6 cuadros del crudo sin titular en la costura hook→cuerpo). `cuadro_intruso.py` NO lo ve (busca 1-2 cuadros sueltos; el mini-plano es parejo). Se mide: cortes del entregable (detector de cortes, salteando las luces/whips que puso la edición, que lo engañan) × palabras con tiempo → rojo si entre dos cortes seguidos no cae ninguna palabra y el tramo es corto. (Leandro 10-10: «normalmente un corte bug corresponde a un muy corto tiempo entre 2 cortes, donde ni una palabra se pronuncia»)
- **Piso de 0,3 s por plano (10-10, H22 ad6):** ningún plano del entregable dura < 0,3 s (gate `micro_plano` del cierre, NO declarable, sin excepción por enumeración). `plan_broll` estira el último cutaway hasta el `out_end` del timeline (sobra 1-4 cuadros de a-roll si no) o avisa `COLA_AROLL_MICRO`; `hook_mas_cuerpo` revisa la costura. Receta: `scripts/_RECETAS.md` § micro_plano.

(17-10, Leandro «Ajustar el control» + «pasalo») `cuadro_intruso` distingue GESTO de CORTE BUG: un desvío cuyos vecinos a ±1/±2 cambian entre sí (rampa: mano/brazo que sube y baja en ≥3 cuadros, luma 6-40) NO cuenta; un intruso real (1-2 cuadros de otra toma, negro, matte que falla) entra y sale de golpe y sigue en ROJO (sigue NO declarable). Constantes `ESTABLE` (=SALTO·0,4) y `CORTE` (40); más estricto = subir `ESTABLE`. Probado en PLAYGROUND (H40 ad4/ad9 y CUERPO-LOTAPA 33,5 s → verde; 7 intrusos sintéticos → rojo); copia previa `_backup-motor/2026-10-17-cuadro-intruso/`. (Leandro 17-10: «Ajustar el control · pasalo») (22-10) no hay más PLAYGROUND: lo acordado va directo al vigente; cada cambio en una rama de git + respaldo en GitHub

(20-10, Leandro «regla nueva en SISTEMA VIGENTE Y PLAYGROUND») **SALTO DE PLANO EN EL AIRE DE UNA COSTURA = la toma termina ANTES del salto, por construcción.** Caso: ad3 one-shot v2 (R74-H16) con 3 corte bug en 14,03 / 27,77 / 37,73: Veo trae un saltito de pose 1 cuadro antes del fin de la toma; la toma se corta por AUDIO (última palabra + aire 0,08/0,185) y el aire cae PASADO el salto → 1 cuadro de otra pose y enseguida la costura (dos saltos pegados). El motor ya lo anota (`timeline.json › takes[].salto_plano`) y nadie lo usaba; `recorte_img` sólo mira la cola del clip (~7,9 s), no el punto de corte. Regla: (1) si `salto_plano` cae entre el fin de la última palabra y la costura, la IMAGEN de la toma termina en el cuadro anterior al salto y el aire se repone con ese último cuadro bueno (el audio y el largo no cambian; mismo arreglo que SUSC ad4 07-10); PRIORIDAD = RECORTAR (Leandro 20-10: «en realidad priorizar cortarlo»); sólo si recortar no se puede, lo tapa ÚNICAMENTE la LUZ (la rápida de luz centrada en la costura), NUNCA un b-roll (Leandro 20-10: «que lo tape LUZ unicamente, no b-roll»); si esa luz quedaría a < 2 s de otra luz, se RECORTA igual y la regla de las 2 s no se rompe (Leandro 20-10: «ahí recortar»; reemplaza el «o cubrir con el b-roll» del 07-10 de arriba). (2) Ningún b-roll se mueve para tapar una costura: si un b-roll queda a < 0,5 s de una costura (0:27: entraba 0,30 s después y pasaba el piso de `micro_plano` por el borde → 3 saltos en 0,37 s), se ALEJA (≥ 0,5 s de a-roll entre la costura y el b-roll), nunca se pega a ella. (3) Control: pico de diferencia cuadro a cuadro en ±0,1 s de cada costura de tomas sin luz encima = ROJO, no declarable (es el corte bug que `cuadro_intruso` no frenó). Hasta que (1)-(3) estén en código: el `editor` mira `salto_plano` de cada toma en el timeline y lo arregla en el job. Detalle y PDF: `PLAYGROUND/_pg/oneshot/FALLAS-ONESHOT.md` #18 · `Downloads/CORTES-BUG-ONESHOT-ad3.pdf`. (Leandro 20-10: «regla nueva en SISTEMA VIGENTE Y PLAYGROUND (tras el PDF de los corte bug 0:14/0:27/0:37 de la ad3 one-shot v2)») (22-10) no hay más PLAYGROUND: lo acordado va directo al vigente; cada cambio en una rama de git + respaldo en GitHub

## Cambios al PROCESO de edición (motor, gates, editar.py, agente editor)

(11-10, Leandro) Antes de tocar CUALQUIER archivo del proceso de edición (editar.py, scripts del motor, gates de scripts/verificar/, cierre_pieza.py, entregar.py, .claude/agents/editor.md, RUNBOOK) se hace una COPIA PREVIA en `_backup-motor/<AAAA-MM-DD>-<tema>/` (los archivos tal cual + `LEEME.md` con qué se cambia y cómo volver); recién ahí se modifica. Mientras se cambia: verificar CADA paso nuevo sobre una pieza real ya editada (mismo veredicto o mejor, nada se rompe) y medir si ahorra tiempo/tokens/procesos; sin verificación no se da por terminado. (Leandro 11-10: «siempre en cambios del proceso de edición, se debe hacer una copia previa y recién ahí habilitado a modificar. verifica que el proceso sea efectivo mientras lo vas haciendo, no se rompa nada en el nuevo paso a paso, si puede existir economización (de tiempo, tokens, procesos).»)
(11-10) «MP4 ROTO» de `editar.py` (build·subs·cartel·fx): el mp4 que dejó el paso pesa ≤10 kB o su video no dura como su entrada; ya se repitió con libx264 — mirar el log del paso y re-correr `--desde <paso>`.
(11-10) ROJO ACEPTADO EN LA ENTREGA: `<pieza>/edit/rojos_entrega.json` (micro_plano / broll_3s; líneas `!!` copiadas del `_ROJO.md`). Las ETAPAS no frenan por una línea idéntica (±0,034 s) y lo dicen: «rojo aceptado en la entrega (igual): …»; uno nuevo sigue frenando; el cierre completo no lo usa. NUNCA se registra para una pieza nueva (gates NO declarables). Hoy: R74 ad2 y ad3.

**Pasos DESPUÉS de fx = DECLARADOS (24-10, § G).** El insert del oído, los recuadros y el tono post-fx se declaran en `_edicion.json[adN].post_fx` con `python scripts/componer/post_fx.py <T> <adN> --agregar …` y `editar.py` los repite solo en `fx`, en orden fijo (recuadros → oído → tono). Nunca se corren sueltos: un `--desde subs|cartel|fx` los borraba sin aviso. El cierre mide su PRESENCIA (`presencia_capas`, NO declarable). `hook_mas_cuerpo` frena si `final_sinmusica.mp4` es más viejo que el entregable. Pasos y umbrales: `scripts/comun/decisiones/post_fx.json`. (Leandro (§ G «1- sí», auditoría 24-10) 24-10)

**Codificador del entregable = NVENC p5 (medido 24-10, E).** Sobre el fx EXACTO de una pieza de 84 s: libx264 28,0 s con la CPU al 99 % · NVENC 9,4 s, mismo peso, VMAF 97,4 contra libx264 · «CapCut» 19-22 Mbps: mismo reloj, 3× el peso, sin ventaja → no. Codificar es el 89 % del render (los filtros, 3 s). Si `venc.py` avisa «⚠ NVENC no disponible → libx264» (GPU llena), la pieza sale bien pero 3× más lenta: liberar la GPU y re-correr sólo si apura. Informe: `Downloads/AUDITORIA-SISTEMA-2026-10-24/datos/E-nvenc/_INFORME-E.md`. (Leandro (auditoría 24-10, E) 24-10)

## Corrección por ventana: la ruta MÁS RÁPIDA (16-10)

(16-10, R75-H19) Recordatorio de la CORRECCIÓN POR VENTANA (07-10/08-10, arriba): si lo que está mal vive en 1 o pocos tramos, se cambia la config y se renderizan SÓLO esos tramos (`parche_ventana.py --desde T0 --hasta T1 --capas <capa> --aplicar`, `parche_integridad` verde). Va por ventana cuando es MÁS RÁPIDO que `editar.py --desde <paso> --hasta fx` (pieza entregada, cambio local). Si la ventana da rojo o «NO SOPORTADO», o si el cambio corre tiempos (cortes, VO), va la ruta completa. El brief al agente nombra la ventana y la ruta de respaldo. (Leandro 16-10: «recuerda que si el problema está en 1 o algunos tramos, sólo modificá y renderizá aquellos. sólo si es más rápido»)

## Recetas del PRIMER FRAGMENTO (20-10)

⛔⛔ (20-10, Leandro) PRIMER FRAGMENTO = todo lo que va ANTES del cuerpo (el hook). Cada video lleva una RECETA de primer fragmento y las recetas VARÍAN: distinta entre los videos de la renovada Y (PISADO 24-10 → reglas/FILOSOFIA-EDICION-RENOVADAS.md § 2: contra la renovada anterior SÓLO si comparten cuerpo) distinta de la renovada anterior. Excepción: si Leandro dice «este video me gustó», se le PREGUNTA qué usar y se reutilizan sus RECURSOS, nunca la receta exacta. La mayoría NO arranca en a-roll. Catálogo (cuerpo y CTA no cambian): A · a-roll con palabras a la vez (HOOK) → b-roll con subs → a-roll con subs, nunca cartel · B · sólo PIP hasta el cuerpo, cartel los primeros 3 s · C · alterna PIP y CROMA: como máximo 2 cambios en 8 s (si el primer fragmento dura menos, 1), sin cartel · D · arranca en pantalla dividida y después a-roll, sin cartel, sólo subs · E · a-roll con PLACAS ANIMADAS (recurso 6 de RECURSOS-EDICION, Remotion `Placas.tsx`) + b-roll(s), subs palabra a la vez (no HOOK). FOUNDER: A no va, E arranca con su b-roll, y tiene recetas propias (reglas/FOUNDER-GRABACION-REAL.md § Arranque). RÉPLICA: NO lleva receta: se replica la edición y los clips/planos de la referencia; sólo se agrega algo si Leandro lo pide. Cartel: lo decide la receta (reglas/SUBS-CARTELES-OVERLAYS.md § Cartel del hook). Subtítulo: una sola animación por video (§ Subtítulo SIN estándar). (Leandro 20-10: «cada video debe ser distinto ... (recetas del primer fragmento) · 4. en una réplica se replica la edición y clips/planos. NO RECETA, tal vez se le puede agregar algo si yo te lo digo · 5. distintas recetas entre videos; también distinta de la renovada anterior, a menos que te diga este video me gustó y me preguntes qué utilizar (los recursos, no la receta exacta) · 6. cambios no más de 2 en 8 segundos; si es menos, 1 · 7. si las PLACAS ANIMADAS (recurso 6) ... vamos con ese»)

⛔⛔ (20-10, Leandro — PRECISA «distinta de la renovada anterior») Las recetas del primer fragmento se usan SIEMPRE (también en una tanda real, desde el primer video: garantizan videos distintos). Dentro de una renovada no se repiten. CONTRA OTRAS renovadas, la no-repetición rige SÓLO entre las que COMPARTEN CUERPO (el cuerpo ya editado se reusa, p. ej. FOUNDER H50/H53/H59/H60): sus hooks llevan recetas distintas entre todas. Una renovada con cuerpo propio no tiene que diferir de la anterior. (Leandro 20-10: «no se repiten SOLO en las renovadas que comparten CUERPO, ya que ya va a estar editado.»)

## Silencios: entre oraciones siempre, dentro de la oración según el ritmo (03-11)

⛔⛔ (03-11, Leandro) SILENCIOS ENTRE ORACIONES: se recortan SIEMPRE. No cambian ni la regla del 27-09 ni la costura fija (aparte 0,185 s · seguido 0,080 s). DENTRO de la oración, los MINI-SILENCIOS (entre palabras de un mismo tramo y las MINIPAUSAS que separan tramos) dependen del RITMO del video (temática/tono): video DINÁMICO → se recortan (lo que hace hoy `build.py`: `internal_pauses_env`, `GAP_INT` > 0,24 s, handle 0,09 s); video PAUSADO (ritmo lento) → se DEJAN como se grabaron. Por defecto, dinámico: si el video no se declara pausado, nada cambia. En ningún modo se inserta la pausa que pida el guión (27-09) y el a-roll mudo / silencio > 1 s se recorta igual (08-10). El modo también mueve el tope del modo FOCO (mediana de los planos, BROLL § INSERTS 03-11): un video pausado tiene menos recortes y planos más largos. Falta en la herramienta: declarar el modo por video en el job y que `build.py` respete los mini-silencios en pausado (HERRAMIENTA, en la cola de CONTROLES). (Leandro 03-11: «(01:3x) hay videos que los mini-silencios se dejan (los que son de ritmo lento, depende la temática/tono del video) y otros que se recortan (video súper dinámico) · (02:xx) me refiero a mini silencios con los que están entre palabras de un tramo o los recortes de minipausas. los que están entre oraciones siempre se cortan.»)

⛔ 16-11 (Leandro «1- si»): RÉPLICA cuya ref es PAUSADA (`_referencias/_cadencia.json` cadencia PAUSADA) → el PUNTO Y APARTE dura la pausa mediana de ESA ref (`pausa_mediana_s`, ~0,5 s) en vez de 0,185 ± 0,03; la coma sigue 0,080 y todo lo que no es réplica PAUSADA sigue igual (27-09). Se declara/sale por pieza (`pausas_ref`), lo consumen build/aire_bloques; motivo: H77 ad6 (ref 22,5 pausas/min) quedó en 3,4 pausas/min. (Leandro 16-11: «1- si (a: «sólo en réplicas de una ref PAUSADA, el punto y aparte dura lo que las pausas de esa ref (~0,5 s); todo lo demás sigue 0,185 s»)») **Implementado 16-11 (HERRAMIENTA G):** `scripts/comun/costura.py` da el aparte de cada pieza (lo leen build.py, aire_bloques, build_av, cortar_entregable, ficha_pieza); `prellenar_edicion.py` escribe `pausas_ref` solo; la toma que no trae el silencio NO se estira (queda anotada); test `test_pausas_ref.py`.

## COLA CERO: un solo juez, qa_cortes (14-11)

⛔ (14-11, revisión real B.3, Ola 1 ítem 2) «COLA CERO» (el corte pegado al fin de la palabra) ya NO es una alarma propia de `build.py`: al cerrar, `build.py` juzga esos takes con `qa_cortes.resumen_cola_cero` = el MISMO juez (`juzgar`) que corre `qa_build`. Sólo el que MUERDE la última palabra sale con «!!» (corregir el corte o cambiar de take); uno sin mordida es DATO («cola cero en N take(s), medida con qa_cortes: 0 mordidas») y no se escucha ni se re-corre build/anclar (antes: «!! COLA CERO … ESCUCHAR», 33 vueltas en 14 piezas). Un take que no se pudo medir sigue «!!». `editar.py` ya no muestra «COLA CERO» en IMPORTA. Pisa lo de arriba «`!! COLA CERO` + resumen al cerrar». Test `scripts/verificar/test_cola_cero.py`. (Leandro 14-11: «quiero que lo fixees óptimo y eficiente; sin fallas, huecos, ni errores innecesarios (Ola 1 de la revisión real)»)

## qa_clips: una vez por set de clips, a la lista de la tanda, sin frenar la pieza (14-11)

⛔ (14-11, revisión real B.5, Ola 1 ítem 3) El paso `qa_clips` de `editar.py` (`qa_clips_generados.py`) frenó 16 piezas por cosas del CLIP o del DOC que la edición no arregla (FALTAN / BLOQUES SIN CLIP de la endcard reciclada, DRIFT, ACENTO, EDICIÓN MANUAL) y las 16 siguieron con `--saltear qa_clips`/`--seguir`. Ahora (`scripts/comun/qa_clips_tanda.py`): juzga cada pieza UNA vez por set de clips (firma de transcripts + clips + guión + control en `<T>/_logs/_qa_clips.json`), sus rojos van a `<T>/_CLIPS-A-DECIDIR.md` y NO frena (sólo un control ROTO, rc ≠ 0/1, para). No se afloja: el log sigue rc=1, `estado_reno.py` muestra «Clips a decidir (qa_clips): …» y la pieza sale de la lista regenerando el clip (otra firma) o con `"_cierre_clips": "aceptado <pieza>: <motivo>"`. El disparo vive en la EDICIÓN (nada de Flow). Test `scripts/verificar/test_qa_clips_tanda.py`. (Leandro 14-11: «quiero que lo fixees óptimo y eficiente; sin fallas, huecos, ni errores innecesarios (Ola 1 de la revisión real)»)

## Congelado: la endcard y el sufijo declarado son quietos A PROPÓSITO (14-11)

⛔ (14-11, Ola 1 ítem 4b/4c) El control de congelado NO mira la ventana de la ENDCARD ni la de las placas del SUFIJO declarado: lo que cae ENTERO adentro es dato («~ quieto a propósito (endcard / sufijo declarado, es dato): …»), lo que empieza o termina afuera sigue rojo 4. Casos: H75 ad2 12-11 `build_av` «!! CONGELADO medido en video_concat: 39.20s (0.10)» = la endcard reciclada (placa de Veo con cuadros repetidos; se «arreglaba» con un zoom 1,0→1,04) · H74 ad4 12-11 cierre «5.77s (1.00s), 6.77s (1.00s), 7.77s (1.80s)» = tarjetas quietas del sufijo (`_cierre_freezedetect` a mano). Ventanas = beats con clip endcard (`tope_broll.es_endcard`) + sufijo de `prefijo_sufijo.py` aplicado ([max(out_end, fin − sufijo_s), fin]); el PREFIJO y una placa que no se llama endcard siguen medidos. Helper `scripts/comun/quieto_declarado.py` (build_av + `cierre_pieza.veredicto_freeze`). Ya no hace falta zoom en la endcard ni declarar el sufijo. Test `scripts/verificar/test_congelado_quieto.py`. (Leandro 14-11: «quiero que lo fixees óptimo y eficiente; sin fallas, huecos, ni errores innecesarios (Ola 1 de la revisión real)»)

## Velocidad: toma más lenta que lo planeado → hasta ×1,06 (18-11)

⛔ 18-11 (Leandro, pisa el «sólo hook y CTA, tope 1,09» del 15-08): CUALQUIER toma a-roll cuya cadencia quedó MENOR a la planeada (sílabas/s en timeline < `sil_s_es_objetivo` de su ref) se acelera hasta ×1,06 (factor = objetivo/medido, tope 1,06; < 1,02 no se toca). Medir: `python -P scripts/verificar/cadencia_tomas.py <T> --json ../<T>/_CADENCIA-TOMAS.json` (sólo lectura). Cómo: CLIP FUENTE antes del job (`setpts=PTS/f` + `atempo=f`, crf 16), sufijo `_x106` (o el factor), original a `_viejos/`, borrar su transcript, re-transcribir, actualizar `m` en job.json (RUNBOOK PASO 3.bis). Cambia el tiempo → ruta completa por pieza (`editar.py <T> adN --desde transcribir`), no parche. Hook/CTA pedidos más rápidos por guión siguen pudiendo llegar a 1,09. (Leandro 18-11: «los clips a-roll que quedaron con cadencia de habla menor a lo planeado, podes aumentarle la velocidad hasta un x1.06»)

## Gates NO declarables del cierre: cortes de pausa · voz_vs_ficha · audio_vs_sub (18-11)

⛔ 18-11 (H77, «cierre bien de entrada») tres alarmas nuevas del cierre, NO declarables (rojo = no se entrega; `cierre_pieza.NO_DECLARABLES`). (1) `micro_plano` mira también los cortes de PAUSA INTERNA (timeline `removed`): si el cuadro SALTA de pose es un flash = «corte bug» (H77 ad3 V2 0:41); tira `Downloads/MUESTRA-<T>-<p>-micro_plano.png` SÓLO en rojo. La regla vive en la herramienta: `build.py absorber_pedazo_cola` (pedazo SIN palabra entre la última pausa recortada y el fin de la toma → la toma termina, por onda, al inicio de esa pausa). (2) `voz_vs_ficha` (etapa `av` + cierre): sexo de la voz de CADA toma contra el avatar de la ficha (`_edicion.json[adN].voz_sexo` → cola de Flow → guion); rojo = Veo puso la voz del otro sexo → otra toma, no se arregla en edición. Antes de editar: `voz_vs_ficha.py --clip <mp4> --esperado mujer|hombre`. (3) `audio_vs_sub` (cierre completo, carril GPU): Whisper medium SIN prompt del audio FINAL contra el sub quemado (`edit/master.ass`); rojo = palabra de contenido que el sub muestra y el audio no dice (re-confirmada en el tramo aislado), incluido el sub DUPLICADO («para para»). Un `fix` del job es SÓLO para lo que Whisper escribe mal, NUNCA para cambiar lo dicho (H77 ad3 V2 «respondo» → «respondimos así»): si la toma no dice el guión → otra toma, o el sub dice lo que se oye. Apagar: no se apagan (pieza de varias voces / sin sexo declarado → voz_vs_ficha «no aplica»; `"sin_voz": true` → audio_vs_sub no aplica; falso rojo repetido de Whisper → `scripts/verificar/coherencia_equivalencias.json`; `micro_plano --sin-pausas/--sin-muestra` sólo a mano para medir). Recetas: `scripts/_RECETAS.md` § micro_plano · voz_vs_ficha.py · audio_vs_sub.py. (HERRAMIENTA H77 18-11)

## Tope de 10 min por video (Leandro 24-11)

Cada video se edita en ≤10 min de punta a punta. Reparto: min 0-2 preparación (prellenar, mapear_pieza o transcribir_vo+armar_storyboard, ficha + DECISIONES, plan de b-roll, cartel: todo decidido ANTES de renderizar) · min 2-5 build, UNA pasada · min 5-7 subs+cartel+texto+av+fx, UNA pasada · min 7-10 cierre + coherencia + entregar. Pasarse = algo anda mal: se frena y se busca la causa, no se reintenta a ciegas; un paso que corre por 2.ª vez es alarma (se anota paso, minutos y por qué; si no sale, PARCIAL). Medido en H79: una pasada limpia ≈ 7-9 min de máquina (build 1,5-3 · texto+av ~2 · cierre 2-4); lo que se pasó fueron REPETICIONES (ad1 build ×17 = 58 min, ad4 etapa_texto ×7, ad5 cierre ×4 por RAM con 2 editores en paralelo). Referencia: GUIÓN 3 (22-11 madrugada) = 6,4 min/pieza, 28 pasos, 3 M. Un video a la vez (Leandro 24-11 20:1x). (Leandro 24-11: ««los vídeos no tardas más de 10min en editar. Divide los pasos correctamente entre esos 10min y si se pasa es porque algo anda mal»»)

## Editar sin controles (24-11)

⛔⛔⛔ 24-11 21:3x, Leandro: «NO PASES POR CONTROLES NUNCA MAS» · alcance «solo para editar». Render = `EDITAR_SIN_ETAPAS=1 python editar.py <T> <p> [--desde X] --hasta fx --sin-etapas --seguir` (con `--hasta fx` el cierre no corre; fx ya copia a `FINAL CLAUDE/`). No se corre `--solo cierre`, ni se escribe `rojos_entrega.json`/`diferencias_declaradas.json`. Lo que un gate cuidaba (cara tapada, frase cortada, cartel sobre la cara) lo decide Claude con criterio. Pisa, SÓLO al editar: «nada se entrega con un gate en rojo», gates NO declarables del cierre, etapas antes de cada render. Los controles de guión y generación (`qa_reno.py`, fonemas, bloques) siguen igual. (Leandro 24-11: «NO PASES POR CONTROLES NUNCA MAS. · solo para editar»)

## ⛔⛔⛔ Narrar visualmente el guión — TODO video (26-11, Leandro)

Vale para CUALQUIER edición (renovada, réplica, FOUNDER, VO sobre b-roll, a-roll con b-roll, estilos copiados, marcas fuera de Mentra). ANTES de elegir, generar o colocar un plano: leer el guión frase por frase y escribir qué tiene que VER el espectador en cada una, como haría cualquier editor de cualquier tipo de video. Recién ahí se buscan/generan los clips. (1) Lo que se NOMBRA se MUESTRA: enumeración («nada de lamerse, nada de sacudir la cabeza, nada de arrastrar el culo») = un clip por cosa, el PROBLEMA mismo, en el orden dicho; nunca un plano genérico (perro sano caminando) sobre una lista de síntomas. (2) TRANSFORMACIÓN = ANTES extremo vs DESPUÉS impecable, MISMO sujeto, sin B/N si la diferencia es de color; si en la realidad lleva días/semanas, son DOS clips que NO comparten el mismo momento (luz, hora, ropa o lugar pueden cambiar: lo pide la lógica, Leandro 26-11 12:1x); el clip único que muta queda para cambios instantáneos (detalle `reglas/BROLL.md` § Guión → QUÉ SE VE). (3) Coherente con el guión y la REALIDAD: el daño/acción por la causa que dice el guión, como se ve en fotos reales. (4) Prueba antes de entregar: verlo SIN audio, ¿se entiende lo que dice la voz? Modelo aprobado: H80 ad3 hook (26-11, «AHORA SÍ ESTÁ BIEN NARRADO VISUALMENTE»). (Leandro 26-11: «Necesito que tengas en cuenta estas cosas siempre que edites un video; interpretar qué se debe ver en un vídeo a partir del guión. Cómo cualquier editor de cualquier tipo de video»)

## Primer plano del video (26-11)

⛔⛔ **El PRIMER clip de TODO video dura ≈ 2 s (1,8-2,3 s), siempre** (26-11, Leandro, H80 ad3: la patita duraba 1,23 s = «demasiado poco»; es el plano que ATRAPA). Motivo: el primer plano frena el scroll; si dura menos que la lectura de la imagen, se pierde el gancho. Cómo (elegido por Leandro entre 3 muestras): se ESTIRA el primer clip ENCIMA del plano siguiente (en el storyboard, el `t` del 2.º beat = ≈2,2 s), SIN agregar silencio a la voz; el largo del video no cambia. Aplica aunque el 1.er clip cruce una coma de la VO. Pendiente de Leandro: si la 1.ª frase cierra con PUNTO antes de 2 s, ¿gana esta regla sobre «el b-roll no cruza un punto»? (recomendación: sí, sólo en el 1.er clip). (Leandro 26-11: «el primer clip debe durar siempre un aprox de 2 segs; 1,23s era demasiado poco (H80 ad3: la patita es la que ATRAPA y LLAMA LA ATENCIÓN)»)

## Montaje de réplicas con canción: nunca congelar, corte cada 2-3 s (29-11, Leandro)

Un clip más corto que su tramo JAMÁS se completa congelando el último cuadro (tpad clone). Orden: 1) se suman los otros clips del grupo; 2) los sobrantes de clips anteriores; 3) si aún falta, se ralentiza todo el tramo. Y ningún plano dura más de ~3 s: cada clip se corta en trozos ≤3 s; el 1.er trozo va en su tramo y el resto MÁS ADELANTE en el mismo video (cada trozo una sola vez). Un clip que se ve al revés (auto que retrocede) se invierte con "reversa" en grupos.json. Vive en `MAYLEN-creativos/_flow/montar_maylen.py` (default; `--sin-cortar` vuelve al viejo). (Leandro 29-11: «esta freeze ese plano, soluciona · te propongo que cortes los clips cada 2/3s pero puedes colocar la otra parte mas adelante»)
