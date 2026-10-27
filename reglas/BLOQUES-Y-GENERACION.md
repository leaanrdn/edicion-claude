# BLOQUES Y GENERACION

> **Leer cuando:** Armar los BLOQUES / audiolines para generar clips (Veo): formato de generación, Expresiones, tomas agrupadas.
> Texto completo de cada regla, movido de `CLAUDE.md` el 2026-09-25 (ahí queda UNA línea por regla).
> Si una línea de `CLAUDE.md` y este texto discrepan, **manda este texto**. Regla nueva de este tema → acá.

- ⭐⛔⛔ **VIGENTE desde el 26-09 (pisa el «EN SUSPENSO» del 23-09 de abajo): bloques de 8 s «como
  antes»** — spec `"generacion": "silencio"` + `"clip_s": 8`. Cada bloque **termina en PUNTO** y junta
  todas las oraciones ENTERAS que entren (≤115 fonemas; una oración NUNCA se parte — 15-10, Leandro:
  si sola pasa el tope, se parte en su pausa natural y cada parte lleva relleno, ver § «Un bloque NUNCA corta una oración»), nunca en coma para emparejar
  (`scripts/guion/partir_10s.py --clip 8`), sin «Corte.», cierre `audio sin microfono, voz no aislada.`
  El motor ESTIRA la voz hasta llenar el clip, así que **el bloque que no llega al piso
  (`fonemas.ESTANDAR`, 112 desde el 27-09) lleva RELLENO SÓLO hasta el mínimo** (la frase más corta
  que alcance), pegado al final — `scripts/guion/rellenos.py --aplicar` — y se corta en edición
  (`normalizar_ancla.py` paso fijo). En llamada lo dice la voz de afuera. En el audioline no va la raya
  «—» (`armar_bloques._sin_raya` la pasa a coma; el guión queda verbatim). Cadencia de un clip:
  `scripts/verificar/cadencia_clip.py`. Lo de abajo («EN SUSPENSO», «se calla 4 s», clips de 10 s)
  es HISTORIA de R64/R65 y sólo vale para lo ya generado así (`"cola_silencio_vieja": true`).

- ⛔ **`Expresiones:` ES UNA LÍNEA FIJA** (Leandro, 2026-08-19): **siempre**
  `Expresiones: tono tranquilo, gesticula activamente con manos.` — en todos los bloques, sin
  excepción, sin variar por bloque ni por avatar ni por lo que diga el texto. **No es un default
  del que se pueda salir: es la línea.** Dirigir el tono bloque por bloque es coreografía y el
  motor la interpreta distinto cada vez: la misma persona cambia de energía entre clips y la
  continuidad se rompe. Y **`gesticula activamente con manos` no es decorativo** — el a-roll del
  motor tiende a entregar manos quietas, y una persona hablando sin manos en un UGC vertical se lee
  como leída. Ya emitido por `armar_bloques.py`. Memoria `expresiones-linea-fija`.
- ⛔⛔ **EN SUSPENSO DESDE EL 2026-09-23, HASTA NUEVO AVISO: los bloques a generar van SIN relleno
  ni «Corte.»** y cierran con `At "<2 últimas palabras>" se calla 4 segundos. mujer habla cadencia
  muy rapida.` (clips de 10 s, con marca de agua → `scripts/marca_agua/`). Spec:
  `"generacion": "silencio"`. Memoria `generacion-silencio-sin-relleno`. Las dos reglas de relleno
  de abajo quedan para cuando se levante.
  ⛔ **CIERRE NUEVO desde el 2026-09-25** (Leandro: *«para futuro y todo bloque de R65 c6 y c7, al final poner
  'audio sin microfono, voz no aislada.', y remover 'At "de abajo." se calla 2 segundos. mujer habla cadencia
  muy rapida.'»*): el bloque termina en **`audio sin microfono, voz no aislada.`** y ya no pide silencio ni
  cadencia. Lo emite `armar_bloques.py::_silencio`. La forma vieja sólo sobrevive en piezas YA generadas con
  ella (`"cola_silencio_vieja": true` en el spec — R65 c1-c5), porque el doc es el registro de lo pedido. En
  dualcast, el cierre `<VOZ> NO-LIPSYNC` del prompt ganador sigue siendo lo último.
- **Un clip puede llevar VARIAS tomas cortas del mismo hablante** (2026-08-03): si un personaje
  tiene 2-3 intervenciones breves con **la misma imagen**, se generan en **un solo clip** —mientras
  la suma entre en el rango de fonemas— y se parten en la edición, con una **pausa larga** entre
  tramos. **Eso ES el bloque, no una nota al pie:** la entrada del doc va consolidada y la
  etiqueta declara los tramos (`[HOOK · 1/2 + LA EDAD · 2/2 + POR SEPARADO · 2/3]`);
  `sync_bloques.py` reparte cada tramo a su bloque del guión. Memoria `clip-agrupa-tomas-cortas`.
- ⛔ **EL RELLENO VA EN TODO BLOQUE QUE NO LLEGA AL MÍNIMO — no sólo en hook y CTA** (Leandro,
  2026-09-22: *«si los guiones de cada bloque no llega al mínimo de sílabas, debes añadir RELLENO
  luego de "Corte."»*). **Generaliza la regla de abajo**, que sólo nombraba hook y CTA porque son
  los que suelen quedar cortos. El motivo es el mismo y no depende de qué bloque sea: el motor
  **no ajusta la duración del clip al texto**, así que **cualquier** bloque corto sale arrastrado.
  ⚠ **Cuánto cambia en la práctica, medido en R64/R65:** con la regla vieja llevaban relleno **28
  bloques de 214**; con ésta, **153** — casi tres cuartos. Pasa cuando el texto no se escribe en
  casa: un guión del cliente partido en clips de ≤112 fonemas da bloques de 16 a 112, y la mitad
  no llega sola. **Se mide, no se estima**: audioline completo contra ~105.
  Sigue valiendo todo lo de abajo — el relleno parafrasea SU bloque, no aporta información nueva,
  y no dice nada que rompa una regla si el ancla fallara. Memoria `relleno-en-todo-bloque-corto`.
- ⛔ **EL HOOK Y EL CTA LLEVAN TEXTO DE RELLENO EN EL AUDIOLINE** (Leandro, 2026-08-19; ⚠ **ampliado
  el 2026-09-22 a todo bloque corto, ver arriba**): (*«en el
  hook y CTA, al ser cortos, debes añadir texto relleno en los audioline que complete los fonemas
  restantes»*). **No es una regla de copy: es de generación.** El motor **no ajusta la duración del
  clip al texto** —134 fonemas dieron 7,33 s y 86 dieron 6,20: el texto creció 56 % y el clip
  18 %—, así que un hook de 41 fonemas se entrega a **menos de la mitad de la cadencia natural**.
  No sale corto: **sale arrastrado**, y es el mismo defecto que hasta ahora se corregía acelerando
  el clip en edición (1,09×, memoria `cadencia-hook-y-cta-mas-rapidos`) — esto lo ataca en el
  origen.
  **La mecánica:** `Audioline: "<el guión real> Corte. <relleno>"`. El relleno va **DESPUÉS del
  ancla**, el motor lo dice —y por eso entrega el guión real a cadencia normal— y **el trim lo
  corta**. Se apoya en algo que ya existe: `normalizar_ancla.py` trunca el transcript en `Corte`
  cuando el motor sigue hablando detrás.
  **Cuánto:** hasta que el audioline completo quede **al nivel del cuerpo de esa pieza** (~105), no
  a un número fijo. **Qué sirve:** parafrasear lo ya dicho o una coda neutra — **nunca información
  nueva** (si aporta, va ANTES del ancla) y **nada que rompa una regla si se colara** (sin dosis,
  cura, precios ni inglés: el ancla puede fallar).
  ⚠ **Se miden DOS números:** los fonemas del guión (hasta el `Corte.`, que es lo que queda en el
  video y lo que miden los gates) y los del audioline completo (que es **lo que fija la cadencia**).
  La medición del bloque no cambia. Detalle en `MENTRA-GUIONADO-Y-BLOQUES.md` §3.5.
  ⛔ **Y AL EDITAR, `normalizar_ancla.py` PASA A SER PASO FIJO** (verificado 19-08 sobre la pieza
  1 de la tanda FRÍO): `build.py` recorta buscando **las últimas tres palabras del bloque**, y
  alcanza que Whisper oiga mal **una** para que no enganche, el VAD analice el clip entero y **el
  relleno quede audible en el entregable**. Ahí Whisper escribió *«no hay nada aprendido,
  quédate»* donde el guión decía *«prendido, quedate»*: el take salió de **8,00 s** con cinco
  segundos de relleno adentro, y `qa_clips_generados` lo daba por bueno —mide QUÉ se dijo, no
  DÓNDE se cortó—. Con el ancla normalizada, **2,97 s**. Se detecta en el log del build: un take
  que dura los 8,00 s completos del clip fuente **no recortó**. `RUNBOOK-EDITAR-ADN.md` PASO
  0.bis · memoria `relleno-obliga-a-normalizar-el-ancla`.
  Memoria `hook-y-cta-con-relleno-en-el-audioline`.
- ⛔ **EN DUALCAST, CADA BLOQUE DICE QUIÉN HABLA Y DESDE DÓNDE HASTA DÓNDE** (Leandro, 2026-09-25,
  sobre R65-c2: *«te olvidaste poner en cada bloque este tipo de órdenes»*). Forma literal, un tramo
  por turno en el orden del audioline:
  `FEMALE 45 TALKING just desde 'Hola, vi' hasta 'Mentra.'. MALE 30 NO-TALKING NO-LIPSYNC just desde 'Sí, pedí' hasta 'claro…'.`
  **y el bloque CIERRA —después de todo, cola incluida— con `MALE 30 NO-LIPSYNC`.**
  ⭐ **Ése es el PROMPT GANADOR** (Leandro, 25-09, R65-c2 hook): *«el único que lo hizo bien desde la
  primera generación; en los otros la mujer abría la boca como si hablara por el hombre»*. Las dos
  piezas juntas: `NO-LIPSYNC` en el tramo de la voz de afuera + la repetición al final (la última
  instrucción pesa más).
  ⛔ **Y NINGÚN BLOQUE CON PERSONA EN CUADRO VA CON LA VOZ DE AFUERA SOLA** (Leandro, 25-09: *«el resto de
  las generaciones salen mal al ser únicamente de la voz de la llamada. deberemos añadir pequeño relleno al
  arranque, y luego el guión correspondiente… eso por bloque»*). La persona en cuadro abre con un **relleno
  corto propio, distinto por bloque** («Ajá, contame.» · «Mirá vos.» · «¿En serio?»…) y después la voz de
  afuera dice su guión: la misma forma del hook que salió bien. Va en el spec como `relleno_inicio:
  {etiqueta: texto}`; **no es guión** (`sync_bloques` lo saca antes de comparar) y **se corta en edición**.
  Ojo con el largo: el relleno suma ~5 fonemas al clip de 10 s.
  — dos primeras palabras → última palabra; el último turno termina en `'Corte'` si el formato lo
  lleva (en formato SILENCIO, en su última palabra).
  ⛔ **La persona EN CUADRO va `TALKING`; la voz FUERA de cuadro (VO, teléfono) va `NO-TALKING`**
  (Leandro, 25-09: *«la lógica es que la persona que no está en pantalla diga NO-TALKING así no se
  hace un lipsync involuntario»*). Un bloque de VO sola lleva sólo su `NO-TALKING just desde…`. ⚠ El
  ejemplo de R61 que Leandro pegó marcaba TALKING a las dos voces y la primera versión lo copió: con
  la voz de afuera en TALKING, el motor se la pone en la boca a la que se ve. Lo emite
  `armar_bloques.py::_quien_habla` (R65 regenerado el 25-09, sync 86/86).

## Generación automática en Google Flow (04-10) — ⛔⛔ DESACTIVADA 08-10

⛔⛔ **08-10 (Leandro): «estoy teniendo problemas con google flow y me indica actividad sospechosa/inusual. necesito que elimines cualquier conexión con google flow».** Causa probable: los intentos del 04/05-10 de abrir su cuenta desde un navegador AUTOMATIZADO (Playwright/camoufox) y de COPIAR la sesión de su Chrome (Profile 19) a otro perfil — Google ya había respondido con «Demuestra que eres tú» + reCAPTCHA. Hecho: `~/.flow_perfil` (1,4 GB, la copia de la sesión) BORRADO; `_comun.py`, `login.py`, `importar_sesion.py`, `flow_runner.py`, `descubrir.py`, `generar.py`, `selectores.json` movidos a `scripts/flow/_DESACTIVADO-08-10/*.off` (no se ejecutan ni se importan). Quedan `flow_ids.py` (lo importan `armar_storyboard.py` y `mapear_pieza.py`), `cola.py` y `elegir.py`: no abren la red hacia Flow. **Regla: los clips se generan A MANO; ningún script, agente ni Chrome MCP abre labs.google ni copia/importa una sesión de Google.** Reactivar = sólo si Leandro lo pide explícitamente. Lo de abajo queda como historia.

Leandro 04-10: automatizar la generación en Flow, TODO dentro de Flow (Nanobanana Pro → Frames to Video con Veo 3.1), motor 100 % LOCAL (Playwright, sin Claude ni capturas en la corrida), el SISTEMA elige la variante, plan Lite Priority sin créditos (no hay tope de créditos; sí cola y concurrencia de Flow). Plan: `~/.claude/plans/glimmering-frolicking-locket.md`. Comando: `python scripts/flow/generar.py <T> [--piezas …] [--max N] [--seco]` (salidas: 0 todo elegido · 1 fallos/pendientes · 2 paso caído · 3 falta etapa 2 · 4 sin sesión). Piezas: `cola.py` (contrato `Downloads/<T>/_flow/cola.json`, ids en `flow_ids.py`: `c3-DOLOR-1-2` a-roll · `c1-03` faceless · id del doc para b-roll · `c3-IMG-<nombre>` imágenes; saltea BANCO y repetidos; `--faltantes` cruza con el disco) · `flow_runner.py` (selectores en `selectores.json`, un solo lugar; `estado.json` reanudable; variantes en `<carpeta>/_variantes/<id>__vK`) · `elegir.py` (a-roll: Whisper + similitud ≥ 0,85 + FINAL CORTADO + acento; b-roll: freezedetect + Gemma local sujeto/texto/pipeta; imagen: Gemma + etiqueta Mentra; ganador → `destino`; fallo → regenerar hasta 3 intentos) · `login.py` (Chrome real, perfil `~/.flow_perfil`; `--camoufox` si Google lo rechaza; `--verificar`) · `descubrir.py` (vuelca la UI en TEXTO para escribir los selectores). Riesgo: automatizar Flow puede ir contra los términos de Google; ritmo humano (concurrencia baja, pausas). ⚠ Estado 04-10: etapa 1 hecha y probada en seco; falta que Leandro inicie sesión una vez, la etapa 2 (selectores) y el piloto con R69 c5 (medir minutos por clip y concurrencia). (Leandro 04-10: «automatizar la generación de clips en Google Flow (computer-use) · todo local, sin Claude · el sistema elige la variante»)

🔓 **26-10 (Leandro, ESTRATEGIA chat 1): EXCEPCIÓN PILOTO a la regla 08-10.** Claude maneja la pestaña de Flow POR SÍ MISMO, sin extensiones de terceros, con el MCP Claude in Chrome dentro del Chrome REAL de Leandro y su sesión de siempre. Modo b: Claude escribe un programa (JS por `javascript_tool`) que corre DENTRO de la pestaña y hace la cola (prompt → imagen → generar → bajar con el id de `flow_ids.py`); Claude lo lanza, vigila y corrige, sin capturas por clip. Alcance: SÓLO el piloto (1 pieza real, 5-6 clips, Leandro mirando, se mide minutos y tokens por clip y si Google avisa algo). Sigue PROHIBIDO: Playwright, camoufox, copiar o importar la sesión o el perfil de Google, correr sin Leandro. Después del piloto, Leandro decide si se amplía. Seguimiento: `Downloads/ESTRATEGIA-2026-10-26/_SIGUIENTE-SESION.md`. (Leandro 26-10: «lo debe hacer claude por si mismo, nada de extensiones, controlando la pestaña de google flow, obvio · 1- si (levantar la regla sólo para Claude en Chrome en su Chrome real) · 2- b (script dentro de la pestaña) · 3- si (piloto)»)

⭐ **26-10 (Leandro): foto de REFERENCIA del frasco Mentra = SIEMPRE `Downloads/AVATARS/productoMentra.png`.** Todo prompt de imagen/video que muestra el producto Mentra (gotero, frasco, caja) lleva esa foto como ingrediente/referencia en Flow (Nano Banana o Veo). Otra foto sólo si Leandro la pasa. (Leandro 26-10: «si, siempre para cuando se necesite producto de Mentra»)

⭐ **26-10 (Leandro): CADA sesión que usa Google Flow REGISTRA TODO lo aprendido** — DOM (selectores; qué anda por JS y qué pide clic real), BACKEND (`read_network_requests`: host, ruta, método, forma de pedido y respuesta; ⛔ sin cookies, tokens, headers de auth ni URLs firmadas), costos por modelo, tiempos y límites → `scripts/flow/FLOW-MAPA.md` (vivo, con fecha) + `scripts/flow/selectores.json`. Y al cerrar la sesión, tokens por PASO y procesos: `python scripts/flow/registro_flow.py <sesión> --desde HH:MM --envios N --nota "…"` → `analisis/_flow/registro.jsonl` (0 tokens, misma unidad que `costo_*.py`). Para qué: medir Claude-in-Chrome contra Flow a mano y contra una extensión propia. (Leandro 26-10: «siempre que uses Google Flow, aprende todo y registralo inclusive DOM, backend y eso. tambien registra uso de tokens, cada paso, procesos, asi tenemos mediciones y registros»)

🔓 **26-10 (Leandro, después del piloto H29 c4): se adopta la EXTENSIÓN PROPIA «Cola Flow»** (`scripts/flow/extension/`, Chrome MV3, rama git `flow-extension`). Corre en el Chrome REAL de Leandro (perfil de Flow), en la pestaña de Flow al frente y con Leandro mirando; Claude gasta 0 tokens por clip. Lee `Downloads/<T>/_flow/cola.json` → b-roll: Nano Banana ×3 → la elige Leandro (❤ o número en el panel) → Vídeo · Fotogramas · **Veo 3.1 - Lite [Lower Priority]** (0 puntos) · 4 s · ×3 · a-roll: Vídeo · Ingredientes · Lite LP · 8 s · ×3 → baja con el id (`<carpeta>/_variantes/<id>__vK.mp4`) → `registrar_bajadas.py <T>` → `elegir.py`. Los clics que Flow pide «reales» van por `chrome.debugger`. Las pausas son RITMO configurable, SIN técnicas anti-detección; costo ≠ 0, desafío de Google, «actividad inusual» o error nuevo → FRENA y avisa, nunca reintenta. Selectores: una sola fuente `scripts/flow/selectores.json` (+ `FLOW-MAPA.md`); si Flow cambia la página se arregla la extensión. Términos de Google: no se pueden confirmar (riesgo aceptado por Leandro). Sigue PROHIBIDO: Playwright, camoufox, copiar o importar la sesión/perfil de Google, correr sin Leandro. Estado 26-10: probada SÓLO contra maqueta del DOM → 1.ª corrida real = 1 pieza con Leandro mirando (10 dudas de DOM en FLOW-MAPA § Extensión propia). Claude in Chrome sobre Flow sigue sólo como la excepción piloto, sin ampliar. Receta: `scripts/flow/extension/README.md`. (Leandro 26-10: «1- dale (extensión propia) · por ahora hazla · si Flow cambia la página, modificamos la extensión · hay muchísimas extensiones que sí lo hacen, no es problema»)

🔓 **26-10 (Leandro, ESTRATEGIA chat 6): «Cola Flow» puede generar SIN Leandro mirando después de 2-3 corridas LIMPIAS** («las generaciones no exigen la máquina, sino la web»). Corrida limpia = una pieza entera sin freno por costo, desafío o «actividad inusual» y sin atribución ambigua de tarjetas; cuándo se llega a eso lo confirma Leandro. Hasta entonces, cada corrida con él mirando (la 1.ª = H29 c6 con la v2 `scripts/flow/extension-v2/`, 3 envíos a la vez). Los frenos NO cambian: costo ≠ 0, desafío de Google, «actividad inusual» o error nuevo → FRENA, avisa y nunca reintenta solo. Esto reemplaza el «correr sin Leandro» prohibido del párrafo anterior SÓLO para la extensión propia; Playwright, camoufox, copiar la sesión y Claude in Chrome sobre Flow siguen igual. (Leandro 26-10: «después de 2-3 corridas limpias, ¿la extensión puede generar mientras hacés otra cosa? → «y si, porque las generaciones no exigen la maquina, sino la web»»)

⛔ **26-10 (Leandro, ESTRATEGIA chat 6): fallos y avisos de Flow en «Cola Flow» (MUY IMPORTANTE).** (1) **Señales de CUENTA** (actividad inusual/sospechosa, «demuestra que eres tú»/verificación, límite de uso o cuota alcanzado, demasiadas solicitudes, costo ≠ 0 o sin texto de costo) → FRENO total inmediato, sin más clics ni descargas; guarda estado + texto exacto + aviso; nunca sigue sola aunque diga «en X horas»; «Seguir» SÓLO desde el panel (Leandro). (2) **Rechazo de UN clip** (su tarjeta dice políticas / «no se pudo generar») → se marca ESE clip y la cola SIGUE; el clip nunca se reenvía solo; **3 rechazos en los últimos 5 envíos → FRENA** (pausa suave + aviso; no hace falta que sean en fila — Leandro chat 7: «a»; `rechazos_freno: [3,5]`). Esto pisa el «error nuevo → frena» del párrafo anterior SÓLO para el rechazo de un clip; un texto de error desconocido fuera de una tarjeta sigue frenando. (3) **Modelo de imagen por defecto = Nano Banana 2.1** (B-ROLL FACTORY y cola); el «Nanobanana Pro:» del texto pegado es sólo la etiqueta del formato. Textos detectados: `scripts/flow/extension-v2/selectores-v2.json`. (Leandro 26-10: «si Flow rechaza UN prompt → «que solo marca ese clip y sigue; si sucede 3 veces de 5, frena» · modelo de imagen por defecto → «2.1» · avisos de Flow: «ese último es MUY IMPORTANTE»»)

⛔ **26-10 (Leandro, ESTRATEGIA chat 7): los 2 modos de «Cola Flow».** **B-ROLL FACTORY** = por prompt, imagen ×3 → Leandro elige UNA (❤ en Flow o número en el panel) → el video sale SÓLO de esa; nunca se elige sola (salvo el botón «Claude elige» del panel, APAGADO por defecto, que sólo prende Leandro). **ORDEN: primero las imágenes de TODOS los ítems, después los videos** (nunca imagen → esperar la elección → video → siguiente: «sería un proceso tardío»). **UGC IA** = parte de UN avatar generado con el prompt-avatar (×3; se le puede ADJUNTAR una foto de persona como referencia para hacer esa imagen) → Leandro elige uno → TODOS los bloques de 8 s usan ese avatar (en la cola de una tanda = el ítem `IMG` del que dependen los a-roll, `depende_de`). Lo que espera su elección no frena al resto. (Leandro 26-10: «el b-roll factory, debe ser generar imagenes y yo pongo me gusta/selecciono las imagenes por prompt, y con ese haces el video. el ugc parte de un unico avatar generado con el prompt-avatar y yo pongo me gusta/selecciono uno de ellos.» · «para el ugc ia que se pueda añadir una foto de persona adjuntada con el prompt-avatar para hacer la imagen del avatar» · «¿Claude puede elegir la imagen? agregar un botón para que se pueda. pero por estándar no» · «los b-rolls primero se generan las imágenes de todos, luego se pasa a la generación de video […] ya que sería un proceso tardío»)

🔓 **27-10 (Leandro, ESTRATEGIA chat 10): por el puente Claude ya no SÓLO lee.** Puede (a) RECARGAR «Cola Flow v2» (`puente_flow.py recargar` = la extensión se recarga + F5 de su pestaña de Flow), SÓLO sin nada en vuelo (pausa / inactivo / terminado; con un envío, una espera o una descarga en curso → 409), y (b) SUBIR imágenes del disco a Flow (p. ej. `Downloads/AVATARS/productoMentra.png` cuando el proyecto no la tiene, en vez de pedir «Poné el producto»). Sigue igual: Empezar / Seguir / Reintentar de lo frenado SÓLO Leandro desde el panel, y en Flow real Leandro mirando hasta 2-3 corridas limpias. (Leandro 27-10: «1, y que puedas cargas imagenes del dispositivo. · que el proximo chat ya sea NON-STOP»)

## VO sobre b-roll SIN a-roll (12-10, R75 c3-c6)

⛔ Dos formas, según quién pone la voz (nunca avatar a cámara si la ref no lo muestra hablando). **(A) VO de ElevenLabs (R75 c5-c6; R68 c2-c4; R69):** NADIE habla en cuadro ni se filma el que habla → NO lleva `imagen`/`prompt`/`generacion`/`relleno` en el spec: va con `"vo_sobre_broll": true` (+ su b-roll en `broll_files`). `armar_bloques.py` emite `### ▸ **EL VO — una sola lectura, corrida**` (el guión verbatim, sin relleno ni «Corte.») + el b-roll, y el PDF muestra «EL VO» (una lectura) y «B-ROLL A GENERAR». **(B) POV con voz de Veo (R75 c3-c4, Leandro 12-10: «es un mix: prompteo de b-roll + audioline y acento para los POV»):** la cámara es el dueño (sólo se ven sus manos) → la voz la genera Veo en los planos POV: spec `"pov_voz": {"genero":"MALE","edad":45,"planos":{ETIQUETA_DEL_TRAMO: id_del_plano_POV}}` + `relleno` por tramo; cada guión de 8 s = un tramo = UN plano POV, y `armar_bloques.py` agrega a su Veo `Audioline: hombre argentino de 45 años(no-lipsync): "<tramo+relleno>" ACCENT: … MALE 45 NO-TALKING NO-LIPSYNC just desde '…' hasta '…'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC` (sin «No dialogue.»); todo el VO queda dicho dentro de los POV (falta POV en un tramo → plano POV GEMELO, no partir la voz); render 3D y planos sin manos siguen mudos encima; sin «EL VO» aparte. **Nanobanana en derivadas:** una MADRE POV por lugar (c3-P01, c4-P01) y el resto `Sobre «<madre>»: <sólo lo que cambia>` (`org: "derivada de <madre>"`, fila «= SOBRE LA IMAGEN»). Ambas formas: NO bloques `[UGC, MALE, 45…] … gesticula … misma imagen exacta` ni «PROMPT DE IMAGEN» de un avatar que nadie ve. Un avatar con bloques sólo si la ref lo MUESTRA hablando (R72 c1: la mujer aparece en 2 planos). (COORDINADOR 12-10)

⛔ (12-10 noche, Leandro: «cuando b-roll también lleva audioline, cada bloque tiene un audioline.») Forma (B) y todo b-roll que lleve voz de Veo: CADA bloque lleva SU propio `Audioline:` con SU tramo (+ relleno). Ningún bloque queda sin audioline y ningún audioline se reparte entre dos bloques. **Bloque = 1 PLANO de 8 s** (Leandro 12-10, CORRIGE el «~6/8/10 s» anterior: «bloques de 8s»; 6/10 s no): no se apilan planos mudos (render 3D / sin manos) dentro del bloque; cada plano es su bloque y habla. (Leandro 12-10: «cuando b-roll también lleva audioline, cada bloque tiene un audioline.») ✅ En `armar_bloques.py` (12-10): `pov_voz` (desde 12-10 noche el plano mudo SE ACEPTA y se lista aparte como B-ROLL MUDO; falla si trae «Audioline:») FALLA con un plano con 2 tramos o fonemas fuera de `rango_clip(clip_s)` (`pov_voz`: TODO bloque de 8 s = 112-119 fonemas; un bloque que no sea de 8 s FALLA salvo `pov_voz.clip_s_declarado: true` + `clip_s {etiqueta: 6|10}`); los planos de la ref sin bloque se declaran `PLANO FUERA:` en el guión.

⛔ (12-10 noche, Leandro, CORRIGE el «cada plano es su bloque y habla»: «no todos los b-rolls de c3 y c4 necesitan audioline, ya que hay pantalla dividida. solo de los que son a-roll (imagen madre donde transcurre la mayoría del video)») Forma (B) POV con voz de Veo: el AUDIOLINE va SÓLO en los planos A-ROLL = el POV de la imagen MADRE y sus derivadas (el lugar donde transcurre la mayor parte del video). Esos son los bloques: cada bloque = 1 plano a-roll de 8 s con SU audioline (ninguno sin voz, ninguno partido en dos). Los demás planos de la referencia (mitad de abajo de una pantalla dividida, render 3D, inserts, otro lugar) son B-ROLL MUDO, sin audioline: se mantienen como en la ref (split arriba = el a-roll que habla, abajo = el b-roll mudo; o cutaway full encima del audio del a-roll) con «entra en [bloque]». No se quitan con «PLANO FUERA» por no tener voz. (Leandro 12-10: «no todos los b-rolls de c3 y c4 necesitan audioline, ya que hay pantalla dividida. solo de los que son a-roll(imagen madre donde transcurre la mayoría del video)»)

⛔ (12-10 noche, Leandro: «recuerda, los a-roll siempre con audioline y acento») Todo plano A-ROLL (avatar o POV madre + derivadas) lleva SIEMPRE en su Veo `Audioline:` + `ACCENT:` (Argentinian Spanish, Rioplatense, voseo); ninguno sin los dos. Verificado en R75 c3/c4: 9/9 bloques con Audioline y ACCENT cada uno. (Leandro 12-10: «recuerda, los a-roll siempre con audioline y acento»)

⛔ (12-10, Leandro: «bloques de 8s. c3 y c4 están hechos con veo3.1 8s, alguna que otra tomita está recortada. pero para que sepas que cada plano del a-roll corresponde un bloque de guión») Réplica POV/VO con voz en el plano: cada plano de a-roll de la referencia = UN bloque de guión de 8 s (112-119 fonemas; Veo 3.1 genera de 8 s; en la ref algunas tomas se ven más cortas porque se recortaron en edición). Bloques de 6/10 s no (PISA el «~6/8/10 s»). `armar_bloques.py`: un bloque `pov_voz` que no sea de 8 s FALLA salvo `pov_voz.clip_s_declarado: true`. (Leandro 12-10: «bloques de 8s. c3 y c4 están hechos con veo3.1 8s, alguna que otra tomita está recortada. pero para que sepas que cada plano del a-roll corresponde un bloque de guión»)

## Un bloque NUNCA corta una oración: oraciones enteras + relleno (15-10, R75 c4)

⛔ Cada bloque de 8 s (avatar, POV con voz de Veo, dualcast) lleva oraciones ENTERAS del guión: empieza donde empieza una oración y termina en su punto (o ? !). Lo que falta para llegar al piso (112) se completa con RELLENO al final (`rellenos.py`). NUNCA se parte una oración para emparejar los bloques, ni en una coma ni dentro de una enumeración. R75 c4 (12-10): el doc partió «…y las vitaminas B6, B9, B12, | C y el selenio completan la fórmula.» entre los BLOQUES 6 y 7; corregido 15-10. Una oración que SOLA pasa el tope del bloque (R75 c4: 128 fonemas > 119; entera, Veo puede cortar el final como en R66/R69-ad4) → se parte en su PAUSA NATURAL (entre cláusulas, nunca dentro de una lista), con punto, y CADA parte va en su bloque con su relleno (Leandro 15-10, eligió «B»: «…te ayuda a dormir. | Y las vitaminas B6, B9, B12, C y el selenio completan la fórmula.» → BLOQUES 6 y 7 de 114 y 116; la pieza pasó a 10 bloques; `guion_vs_cliente` sigue verbatim porque no mira la puntuación). Control: todo renglón `[TRAMO]` del guión de un bloque termina en . ? ! y no empieza en minúscula ni en «C y…». (Leandro 15-10: ««debes hacer uso de relleno en los audiolines. no podes cortar guiones a mitad de oración» (R75 c4, bloques 6-7 cortados en «…B12, | C y el selenio…»)»)
