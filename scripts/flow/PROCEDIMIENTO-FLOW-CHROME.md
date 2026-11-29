# Flow con Claude in Chrome — procedimiento validado (10-11)

> ⛔⛔ **29-11: MANDA `scripts/flow/FLOW-RAPIDO.md`** (ritmo por minuto: 4 videos + 3 imágenes, la tanda siguiente apenas
> la anterior terminó de GENERARSE · bajada **1080p** desde la grilla, en paralelo, con el archivo ya nombrado por ID ·
> tabla traba → acción). PISADO acá abajo: «actividad inusual UNA vez → FRENO TOTAL» (28-11: en una tarjeta se reintenta
> y se sigue; freno sólo desafío/captcha/costo) · clic por coordenadas en el editor para bajar (29-11: desde la grilla
> por JS, renglón «1080p Reescalado») · el «+» para adjuntar (26-11: mención «@nombre») · copias «a-roll ×2 · b-roll ×1» (29-11: Lite b-roll
> ×2 / a-roll ×3, modelo que cobra ×1) · b-roll 8 s (29-11: 4 s) · pizarra Omni 10 s ×1 (24-11: Lite para todo) ·
> imagen = **Nano Banana 2.1 «medium»** (29-11) · «el agente Sonnet que maneja Flow» (genera el coordinador).

Validado a mano por Opus sobre H70 ad6 (DraPaula). ~~Lo usa el agente Sonnet que maneja Flow.~~ (PISADO 29-11: genera el coordinador, un solo generador por proyecto)
Regla madre: `reglas/BLOQUES-Y-GENERACION.md` § 10-11 · memoria `flow-claude-in-chrome-genera`.

## Reglas que no se negocian

- **Sólo** las herramientas `mcp__claude-in-chrome__*` sobre la pestaña de Flow del grupo MCP. Nunca otra pestaña,
  nunca `switch_browser`, nunca otra extensión (jamás «Flow v1.3.0» ni Cola Flow), nunca Playwright.
- ⛔ **SIEMPRE el proyecto «Mentra Labs»** (`909da10e-2bbb-4588-99c0-b3ee45161f45`), nunca uno nuevo (Leandro 10-11):
  ahí ya están TODOS los avatares (las estrellas `h …`/`m …`), `productoMentra.png` y las bolsas de envío. Se buscan por
  nombre exacto con «+» → «Buscar activos». No se crea ni se abre otro proyecto; si la pestaña no es éste, FRENÁ y
  reportá. Si un nombre no aparece en la búsqueda, reportá ése (no pidas subir nada «por las dudas»).
- (PISADO 28-11: «actividad inusual» en UNA tarjeta = reintentar ese ítem y seguir; freno sólo desafío/captcha/costo ≠ 0) **«actividad inusual» UNA sola vez → FRENO TOTAL.** Después de cada envío, captura y buscá ese aviso (o «unusual
  activity», captcha, «inténtalo más tarde», error de cuota). Si aparece: no reintentes, no cambies nada, reportá.
- **Después del aviso lo destraba LEANDRO, a mano (10-11):** cierra la pestaña, escribe 1 prompt cualquiera ×1 y dice «sigue». El agente y el coordinador NO hacen nada de eso: no cierran la pestaña, no mandan prompts «de prueba» ni simulan tecleo humano. Eso es evadir la detección de bots y no se hace. Después del «sigue», se abre una pestaña MCP nueva en el proyecto.
- **Rechazo de POLÍTICA** («…incumpla nuestras políticas sobre generación de contenido dañino…») NO es freno (10-11):
  `bitacora_flow.py <T> ERROR "política b<K>: …"`, seguí con el próximo bloque y reintentá ése UNA vez al final, tal
  cual. Si vuelve a fallar → al coordinador: el audioline es texto del cliente y no se reescribe sin Leandro.
- Video: **Veo 3.1 - Lite [Lower Priority]**, 9:16; a-roll 8 s **×3** · b-roll **4 s ×2**; modelo que cobra (Omni) ×1 (29-11; era a-roll ×2 · b-roll ×1, 8 s).
- ⛔⛔ **A-ROLL = SIEMPRE «Ingredientes», NUNCA «Fotogramas»/«Iniciar» (Leandro 15-11: «los a-roll SIEMPRE PERO SIEMPRE, con INGREDIENTS; NUNCA FOTOGRAMA CON A-ROLL»).** La madre/derivada del bloque va como ingrediente, + el producto si el prompt lo nombra (§3). B-roll sigue en Fotogramas con su imagen en «Iniciar».
- (PISADO 24-11/25-11: pizarra también en Veo Lite; Omni sólo si Leandro lo pide) ⛔ **PIZARRA FACELESS (Leandro 10-11):** modelo **Omni, 10 s, ×1**, el más barato, en vez de Lite LP ×2. Si hay varias opciones Omni, la más barata que haga 10 s. Fotogramas 9:16 con la imagen de pizarra de su bloque como «Iniciar». Mirá el costo en el chip antes del primer envío y anotalo con `bitacora_flow.py <T> NOTA "Omni 10 s: <costo>"`.
- Imagen: **Nano Banana 2.1 «medium»** (29-11), 9:16, ×2. Con avatar adjunto: «ugc, iphone shot. MISMO hombre/MISMA mujer PERO de NN
  años, sin canas, …» — **siempre «sin canas»**.
- No borrar nada en Flow (ni imágenes descartadas ni videos).
- No barrer `Downloads` con `find` (Avast). Rutas puntuales.

## Pantalla (viewport 1372×886)

| qué | dónde |
|---|---|
| texto del composer | clic ~(650, 785) |
| enviar (flecha) | (884, 845) |
| chip de ajustes (Imagen/Video, aspecto, modelo, ×N) | (808, 843) |
| «+» del composer (adjuntar activo) | (480, 843) cuando no hay referencia |
| slot «Iniciar» (fotograma de inicio) | ~(493, 710) |
| panel derecho | una fila por generación (la más nueva arriba), con ⬇ «Descargar lote», ↺, 🗑 |
| primer card de la grilla | (262, 167); su ⋮ aparece al pasar el mouse, arriba a la derecha |
| vista de edición: «+» · enviar · «Listo» · volver | (397, 840) · ~(798, 838) · (1327, 27) · (28, 27) |

Las coordenadas se corren: **siempre** captura/zoom antes de clics que importan.

**Viewport 1554×784 (agente flow-ad4, 10-11)**
- **Coordenadas:**
  - texto ~(780, 700);
  - enviar (950, 746);
  - chip (880, 746);
  - «+» (593, 746);
  - ⋮ de la 1.ª card: (441, 66) izquierda, (563, 66) derecha;
  - Cambiar nombre: (503, 271) / (625, 271);
  - Copiar: (605, 245);
  - enviar en edición: (877, 744);
  - Listo: (1514, 24).
- **Fotogramas con 2 referencias:** la 2.ª queda en «Finalizar» y también hay que vaciarla.
- **«+» mal clicado** activa «Agente», que muestra «Entendido». Se apaga clicando otra vez «Agente».
- **Buscar assets:** «H70c4 B1» también devuelve B10. Elegí por la vista previa.
- **Portapapeles:** otro proceso lo pisó una vez. Corré `--pegar` justo antes de cada ctrl+v.

**Viewport 1568×745 (agente flow-ad5, 10-11)**
- **Coordenadas:**
  - texto del composer: (780, 665), o (780, 676) si es una sola línea;
  - enviar: (958, 707);
  - «+»: (599, 707);
  - ✕ del composer: (959, 608), o (959, 537) si hay muchas referencias;
  - «Iniciar»: ~(612, 628–638);
  - ⋮ de las cards: (506, y) a la izquierda y (691, y) a la derecha; y = 66 en la fila 1, 418 en la fila 2;
  - Cambiar nombre: (556, 274) si el menú abre hacia abajo, (556, 253) si abre hacia arriba.
- ⚠ **ctrl+a SIN foco en el composer selecciona TODOS los activos y los carga como referencias.** Pasó 2 veces.
  - Delete no los borra.
  - Se limpia cerrando el composer con ✕.
  - Antes de ctrl+a, verificá con zoom que el cursor esté en el texto. En un composer vacío alcanza con ctrl+v.
- La búsqueda «H70c5 B1» también devuelve B12–B17: elegí por la vista previa.
- Al enviar, la grilla vuelve arriba. Lo nuevo queda en la fila 1, a la izquierda.
- **«No se pudo generar el audio»** en un b-roll mudo es un error de Veo, no de política ni un aviso. Se anota con ERROR. Después (Leandro 10-11): ⚙ arriba a la derecha → prendé **«Generar videos sin sonido»** (sólo ese interruptor) → `bitacora_flow.py <T> NOTA "ajuste: Generar videos sin sonido = ON"` → reintentá el clip. Cambiar el prompt NO lo arregla (B7: 3 fallos). ⚠ Antes de mandar **a-roll** (lleva la voz de Veo), verificá que ese interruptor esté APAGADO.
- **«No hay audio generado» ≠ «No se pudo generar el audio» (11-11, H72):** la etiqueta «No hay audio generado» va sobre una tarjeta CON video (se ve el clip, sólo le falta el sonido). En un **b-roll** (va MUDO en la edición) es un clip BUENO: se elige/baja como cualquier otro y NO se reenvía. En un a-roll sí es falla (sin voz). H72: 6 b-roll se reenviaron de más por esto.
- **Referencias:** cuando el plano tiene 2 personajes, adjuntá la referencia de CADA uno. Con sólo la de la narradora, la «vecina» salió hombre en 4 de 4 (ad5 B7).
- **3.er aviso del día (ad5 B17-video):** 15.º video de ad5 y 26.º desde la recuperación anterior, con pausas al azar de 60–120 s. Los 3 avisos NO saltaron en el mismo número de envío (12.º, 16.º y 26.º desde cada recuperación): ese número no sirve de regla.

Correcciones del agente (10-11, ad7):
- **De Imagen a Video:** el composer deja el avatar como «Iniciar» y queda en «Ingredientes». Para b-roll: elegir «Fotogramas», vaciar «Iniciar» y reasignarlo. Para a-roll (15-11): queda en «Ingredientes» y la imagen va como ingrediente (§3), nunca en «Iniciar».
- **Adjuntar con la lista filtrada a 1 resultado:** el clic en la fila lo agrega solo. En el diálogo de edición hace falta «Agregar a la instrucción».
- **Coordenadas:**
  - ⋮ del 1.er card: (305, 72);
  - «Copiar»: (355, 278);
  - «Cambiar nombre»: (378, 307);
  - enviar en la vista de edición: (798, 840).
- **El aviso de actividad inusual aparece EN LAS TARJETAS del envío** (no como popup), a veces unos segundos después. Esperá ~8 s y mirá las tarjetas nuevas antes del envío siguiente. (28-11: si aparece en una tarjeta, se reintenta ESE ítem y se sigue; no frena.)

**Viewport 1554×784 (agente H71 ad1, 10-11 noche)**
- El ⋮ de una tarjeta aparece SÓLO con el mouse encima: hover y clic en el mismo paso. Menú en (503, 66) → «Copiar» (543, 245) · «Cambiar nombre» (565, 271).
- ⚠ Si el clic en ⋮ falla, NO sigas con ctrl+a ni tipees: ctrl+a sin foco cargó todos los activos y lo tipeado disparó atajos (filtro «Favoritos» y modo «Agente» prendidos). Se arregla cerrando el composer, sacando el filtro y apagando «Agente».
- La copia de una imagen hereda el nombre de la madre («… MADRE»): renombrala ANTES de abrirla.
- Al pasar de Imagen a Video queda una miniatura de referencia vieja en el composer: sacala clicándola.
- Con prompts largos el composer crece hacia ARRIBA: el clic tiene que caer dentro del texto. Si ctrl+a no tomó, el prompt se pega encima del anterior → borrar, repegar y verificar con zoom.
- «Descargar lote» baja como `descarga (N).zip`: identificalo con `ls -t`. Las filas de a-roll miden 348 px de alto.
- «Generar videos sin sonido» prendido NO dejó mudos los a-roll de H71 ad1 (16/16 con voz).

**Viewport 1568×745 (agente H71 ad2/ad3/ad5, 11-11)**
- Filtro **«Vídeos»** de la grilla: (58, 135). Sirve para encontrar las filas a descargar sin las imágenes.
- El composer cambia de ALTO según el prompt y las referencias: **captura antes de cada clic** en el texto, «Iniciar» o enviar; las coordenadas de arriba son el punto de partida, no la verdad.
- `wait 1` después del clic en el texto y ANTES de ctrl+a: sin esa pausa el ctrl+a a veces no toma el foco (y ya sabemos lo que hace sin foco).
- Después de enviar, la vista puede saltar a **«Todos los elementos»** y el composer quedar con el texto o el fotograma movidos: antes del bloque siguiente, captura → clic en el texto → ctrl+a → Delete → ctrl+v, y volvé a elegir la imagen de «Iniciar» si se vació.
- ⋮ de las tarjetas: **hover primero** (aparece sólo con el mouse encima), después el clic.
- Los zips bajan todos como `descarga (N).zip`: se identifican abriendo el zip y leyendo el **audioline** del prompt (o el nombre del bloque), no por el orden de descarga.
- Comandos de Python del agente: `python -P` y rutas con `C:/…` (las rutas `/c/…` de bash no las entiende Python de Windows).
- `mover.sh` (renombrar/mover lo bajado) con guarda de **>90 s** de antigüedad del zip: así no agarra uno que todavía se está escribiendo.

## 1 · Imagen madre con avatar

⛔ **Siempre** (Leandro 11-11): dos adjuntos, el avatar + `productoMentra.png`. El gotero tiene que verse con la etiqueta legible. Si en ninguna de las 2 se ve el gotero, se regenera UNA vez. Regla completa: `reglas/BLOQUES-Y-GENERACION.md` § 11-11 MADRE.

1. Chip de ajustes → pestaña **Imagen**, 9:16, Nano Banana 2.1, **×2**.
2. «+» → «Buscar activos» → escribí el nombre exacto del archivo (p. ej. `h ROBERTO(9).png`). Clic en la fila →
   mirá la vista previa a la derecha (los nombres se repiten con otra extensión: `m (19).jpeg` ≠ `m (19).png`) →
   «Agregar a la instrucción» si no se agregó solo.
3. Clic en el texto, ctrl+a, escribí el prompt, zoom para verificar, enviar. Captura → aviso inusual.
4. Cuando salen las 2, elegí la mejor (parecido al avatar, edad pedida, sin canas, manos bien, sin texto inventado,
   encuadre de plano medio) y renombrala: ⋮ → «Cambiar nombre» → `H70c7 Roberto MADRE` (patrón `<T>c<N> <Nombre> MADRE`).

## 2 · Derivada (la madre NO se edita directo)

Editar una imagen agrega una versión al MISMO activo y reemplaza la que se ve → se duplica primero:
1. ⋮ de la madre → **Copiar** → clic en un hueco vacío de la grilla → **ctrl+V** → aparece el duplicado (primer card).
2. ⋮ del duplicado → «Cambiar nombre» → `H70c7 Roberto FRASCO`.
3. Clic en el duplicado → vista de edición («¿Qué quieres cambiar?»). Si lleva el producto: «+» (397, 840) → buscar
   `productoMentra.png` → agregar.
4. Prompt de edición (molde):
   «Misma imagen exacta: mismo hombre, misma ropa, mismo living, misma luz y mismo encuadre. Ahora sostiene en la mano
   derecha, a la altura del pecho, el frasco de gotero Mentra de la imagen adjunta (mismo frasco ámbar y misma
   etiqueta), con la etiqueta hacia cámara. sin canas. sin otro texto.»
5. Enviar → esperar → mirar el resultado (frasco correcto, cara igual) → «Listo».
6. Si por error se editó la madre: en su historial (derecha de la vista de edición) clic en la versión 1 → «Listo».

## 3 · Videos a-roll — SIEMPRE «Ingredientes» (Leandro 15-11)

⛔⛔ Hasta el 14-11 este paso decía «Fotogramas» con la madre en «Iniciar». Leandro, 15-11: «los a-roll SIEMPRE PERO
SIEMPRE, con INGREDIENTS; NUNCA FOTOGRAMA CON A-ROLL». La madre/derivada va como INGREDIENTE.

1. Chip de ajustes → **Video** → **Ingredientes**, 9:16, «Veo 3.1 - Lite [Lower Priority]», 8 s, **×3** (29-11; era ×2).
2. Botón «Añadir ingredientes…» de la caja → «Buscar recursos» → nombre exacto de la madre (p. ej. `H70c7 Roberto MADRE`)
   → vista previa → clic en la fila → «Añadir a petición». Repetí con el producto (`productoMentra.png` o el de la marca)
   si el prompt lo nombra (memoria `mentra-en-prompt-adjuntar-producto`).
3. Zoom antes de enviar: el chip dice «Ingredientes», en la caja están los 2 chips (madre + producto) y NO hay slot
   «Inicio/Iniciar» con imagen.
4. Por bloque: **el ciclo de 2 mensajes** de `BRIEF-FLOW-COMUN.md` § Capturar, punto 6 (12-11; pisa los pasos
   3.1–3.4 del 10-11: heredoc con `bitacora_flow.py pegar`, clic → ctrl+a → ctrl+v en un mensaje y enviar en otro).
   El prompt va al portapapeles con `portapapeles.py tomar && asistido_flow.py … --pegar b<K>` (BRIEF § Portapapeles;
   «portapapeles OK» o no pegues) y siempre con ctrl+v: la acción `type` NO se usa para prompts.
   Coordenadas: texto (650, 785) · zoom (458,680)-(902,866) · Enviar (884, 845). El freno es la captura ~8 s después
   de enviar, siempre.
   La caja conserva los ingredientes: con la MISMA madre, el bloque siguiente es ctrl+a → ctrl+v.
5. Cambiar de madre (bloque de la derivada u otro escenario): hover sobre el chip de la madre EN LA CAJA → su cruz
   «cancel» → agregar la otra como en el paso 2 (el producto queda). Es el ciclo de 3 mensajes del b-roll (mismo
   punto 6). ⛔ Nunca toques los chips de las tarjetas de la grilla (ícono «add»: los AGREGAN a la petición).

## 3b · Tiempos: SIEMPRE anotados (Leandro 10-11)

- **Cada envío** pasa por `bitacora_flow.py <T> pegar …` (§3). Así queda qué bloque es cada clic.
- **Cada clip que veas terminado:** `python -P scripts/flow/bitacora_flow.py <T> LISTO ad<N> b<K>`, la 1.ª vez que lo ves.
- **Un aviso:** `… AVISO "<texto exacto>"`, y FRENO.
- **Ritmo (Leandro 10-11 noche; pisa la pausa de 60–120 s entre videos):**
  - ⚠ 11-11: con VARIAS pestañas los topes son POR PESTAÑA y los dice `cupos_flow.py` (§3d), no los números de abajo.
  - **Videos en RÁFAGA por cupo:** hasta 8 videos en curso si el envío es ×2 (= 4 envíos a-roll) o 6 si es ×1 (= 6 envíos b-roll). Cuando una tarjeta termina, se libera un cupo y mandás el siguiente. Vara: ~6 en 2 min está bien.
  - **Cada ~15 videos enviados** (un envío ×2 cuenta 2): `… esperar 35 50`, y el contador vuelve a 0.
  - **Imágenes: sin pausa ni límite.**
  - La mirada de ~8 s después de CADA envío, buscando el aviso, sigue igual.
  - `… esperar <min_s> <max_s>` duerme un azar del rango y lo anota en la bitácora.
- **Al cerrar cada tanda de envíos, y SIEMPRE ante un aviso:** `python -P scripts/flow/tiempos_flow.py <T>`. Escribe `<T>-LEAN/_flow/TIEMPOS-<fecha>.md` con:
  - s de texto a enviar;
  - s desde el envío anterior;
  - envíos en los 60 s previos;
  - generaciones en curso;
  - s generando;
  - máximo por minuto y por 10 min.

  Lee las transcripciones: 0 tokens.
- Referencia del 10-11 (el día del aviso):
  - 4 envíos en 47 s y 11 en 10 min, sin pausa al azar;
  - texto con `type`, de 1,6 a 9 s entre el texto y el clic en enviar;
  - el aviso saltó en el 12.º envío de video.

## 3d · Varias pestañas: cupos y turno del portapapeles (11-11 · al repo 12-11)

- **Reparto:** el coordinador escribe `<T>/_flow/_pestanas.json` al abrir las pestañas:
  `{"pestanas": {"p1": ["ad2", "ad3"], "p2": ["ad5", "ad6"]}, "desde": "<hora de arranque>"}`. Si dos pestañas comparten pieza, por clase: `"p1": {"aroll": [...], "broll": [...]}`.
- **Antes de cada video:** `python -P scripts/flow/cupos_flow.py <T> ver <p1|p2>` → ×2 / ×1 SÍ o NO, y ⏸ → `cupos_flow.py <T> pausa <p>`. Pegado y no enviado, o tarjeta fallida → `cupos_flow.py <T> cerrar <p> <adN> <bK|BK> "<motivo>"`. Los topes viven en el script (no se copian a los briefs).
- **Portapapeles (uno solo para todas):** `python -P scripts/flow/portapapeles.py tomar <p> && python -P scripts/flow/asistido_flow.py <T> <adN> --doc <md> --pegar <ETIQ>` (MISMO comando) → ctrl+V → `portapapeles.py soltar <p>`.
- **Aviso:** `portapapeles.py frenar <p> "<texto exacto>"` frena a TODAS (deja `scripts/flow/_FRENO-FLOW.txt`; el botón SEGUIR de Leandro lo levanta).
- ⛔ Nunca una copia por tanda ni en el scratchpad (hasta 11-11 había tres: `scripts/flow/_viejos/cupos_flow_h72|h73|h29.py`). Tests: `scripts/verificar/test_cupos_flow.py` (paridad con esas copias) · `test_freno_flow.py`.
- **Brief de los agentes (12-11):** lo común a toda tanda = `scripts/flow/BRIEF-FLOW-COMUN.md` (variables `<T>` `<DOC>` `<pN>` `<tabId>`); lo de la tanda = `<T>/_flow/brief-<t>.md` (piezas↔c, nombres, adjuntos, Iniciar, reparto); el de cada agente = 10-15 líneas que apuntan a los dos. Nunca más un brief común copiado por tanda en el scratchpad (hasta H29 eran 50+).

## 3c · Modo ASISTIDO (Leandro envía a mano · 10-11)

- **Qué es:** la extensión NO toca Flow. `Downloads/FLOW-ASISTIDO.bat` (= `python -P scripts/flow/asistido_flow.py <T> <adN> [--fotogramas "1-6=MADRE,7=FRASCO"] [--desde b3] [--solo aroll,img,broll]`) recorre los prompts de la pieza en el orden del doc.
- **Doc:** `MENTRA-H70-H73-PRODUCCION-FALTA.md`; si no está la pieza, `…-AROLL.md`.
- **Por cada prompt:**
  1. lo pone en el portapapeles, verificado, y anota PEGAR;
  2. dice qué es y con qué fotograma va;
  3. Leandro hace ctrl+A, ctrl+V y enviar, y vuelve a la ventana a apretar Enter, que anota ENVIADO.
- **Teclas:** `r` recopia · `s` saltea · `a` anota un AVISO y frena · `q` sale.
- **Tiempos:** `tiempos_flow.py` cuenta los ENVIADO como envíos «a mano».
- ⛔ Nunca extensión y asistido a la vez sobre la misma pieza: el coordinador frena al agente antes.

## 4 · Descargar

> ⛔⛔ **29-11:** la bajada es **1080p** («1080p Reescalado») desde la GRILLA (tarjeta → «Más opciones» → «Descargar» →
> renglón que EMPIEZA con «1080p»), en paralelo al envío, con el archivo ya nombrado por su ID → `scripts/flow/FLOW-RAPIDO.md`
> §2. Lo de abajo (clic por coordenadas en el editor) queda como registro; nunca 4K sigue valiendo.

⛔ **11-11 ~09:00 (H73): la vista «Vídeos» YA NO TIENE FILAS con ⬇ «Descargar lote».** Es una grilla de miniaturas y
cada clip es una tarjeta suelta (los ×2 de un a-roll = dos tarjetas). Se baja **de a un mp4 desde el editor**:
abrir la tarjeta → zoom al prompt (panel derecho, `[1360,300,1554,560]`; en a-roll se lee el audioline) → ⬇
«Descargar contenido multimedia» (1326,23) → **«1080p Resolución mejorada»** (es-419 «1080p Reescalado»; ⛔ Leandro 22-11:
1080p SIEMPRE, antes 720p). Flow la REESCALA: aviso «Mejorando la resolución del vídeo…» y ~42 s después baja
`<Título>_<8 hex>_1080p.mp4` (Veo 3.1 - Lite [Lower Priority] = 0 créditos). **Omni = «· 2 créditos» AUTORIZADOS** (Leandro
22-11 18:15); cualquier otro costo en la 1080p (o un Veo que cobre) → no se pide, se avisa. **⛔⛔ Nunca 4K (25-11,
Leandro: en H79 se bajó `…_4K.mp4` por error): «Reescalado» / «Resolución mejorada» NO identifican la 1080p, el 4K dice
lo MISMO («4K Reescalado · 50 créditos»). Se clica el renglón cuyo texto EMPIEZA con «1080p» (zoom y leerlo; nunca
por coordenada ni `find "Reescalado"`); si el renglón dice «4K» → no. Lo único que se le pregunta a Leandro es un costo
en la 1080p; el 4K no es opción y no se pregunta por su costo. `bajada_flow.py` frena un `_4K.mp4` (exit 3).** 1080p gris, ausente o
con otro costo → NO se baja la 720p en silencio: se avisa a Leandro → `bajada_flow.py` (espera hasta 180 s, mueve y anota; 12-11). Siguiente tarjeta = la miniatura a la derecha de la actual en la tira de arriba
(x≈660–900, y=23), sin volver a la grilla. Destinos: a-roll `bajadas-*/aroll/ad<N>-b<K>-<j>.mp4` (j = 1, 2…;
`desempacar_aroll.py` los agrupa por K igual que un zip) · b-roll `bajadas-*/broll/ad<N>-B<K>.mp4`.

**Método por tarjeta (consolidado 12-11 de los briefs de H73/H29, guardados en `_viejos/brief-flow-h*-descargas*-1111.md`):**
- Coordenadas que cambian con la pantalla: ⬇ (1326–1338, 23) · la 1080p = el renglón INMEDIATAMENTE debajo de «720p ·
  Tamaño original» y ARRIBA del 4K (orden: 270p GIF · 720p · **1080p** · 4K; 22-11: SIN MEDIR la y exacta → zoom y leer
  que el renglón empiece con «1080p» antes del clic; el último renglón del menú es el 4K, nunca ese). Confirmalas
  con zoom `[1316, 40, 1436, 180]` la primera vez. Nunca ♥, compartir, 🗑, «Ocultar historial», «Listo», el composer ni la línea de tiempo.
- **La grilla «Vídeos» NO se actualiza sola** con lo que generan las otras pestañas: `navigate` a
  `https://flow.google.com/project/909da10e-2bbb-4588-99c0-b3ee45161f45` en TU pestaña y volvé a «Vídeos» (nada de F5).
- La tira de miniaturas del editor se corre sola: si la siguiente no es la esperada, volvé a la grilla (24, 23) y clic
  directo en la tarjeta (la grilla conserva el scroll). Si al volver la vista pasó a FILAS, mirá en cuál estás antes de seguir.
- Identificar: a-roll por el audioline · b-roll por su «Veo:» y el Iniciar del panel (`<T>c<N> B<K>`, número ENTERO:
  B1 ≠ B10). ~10 tarjetas seguidas de otra tanda → parar el recorrido. Una tarjeta FALLIDA no se baja.
- Destino ocupado → sufijo libre siguiente (`-3`, `ad<N>-B<K>-2.mp4`) y avisar; dos tarjetas del mismo b-roll → la más
  nueva sin sufijo. «No hay audio generado»: b-roll = se baja · a-roll = NO se baja, `NOTA "desc: adN bK sin voz"`.
- **Ciclo (12-11, costo por clip): UN mensaje por tarjeta, con DOS cosas en este orden:** 1) `python -P
  scripts/flow/bajada_flow.py <T> ad<N> b<K>` (a-roll) o `… ad<N> B<K>` (b-roll) de la tarjeta ANTERIOR; 2) el batch de
  la siguiente (clic «siguiente» + wait 1 + zoom al prompt; ⬇ + «1080p»). El script espera el mp4 de Flow (sin
  `.crdownload`, tamaño estable), se lleva el más viejo de los últimos 5 min (= el de tu clic anterior), lo mueve al
  nombre libre siguiente (`-1`, `-2`… / b-roll ocupado → `-2` y avisa) y anota `DESCARGA`. ⛔ Nada de `sleep`, `ls -t`,
  `mv` ni `bitacora_flow.py DESCARGA` a mano: en H74 eso era una llamada entera por par sólo para leer el nombre (~17 k
  por video). Siempre 1) antes que 2): si el clic anterior no bajó, el script tiene que encontrar Downloads vacío y
  decir «no bajó» (exit 1 → reintentá ⬇ en esa tarjeta), no llevarse el de la siguiente. exit 2 = hay mp4 de Flow
  ajenos en Downloads → no movió nada; avisá al coordinador. ⛔ UN solo agente bajando a la vez (Downloads es uno: dos
  agentes con `bajada_flow.py` se cruzan los archivos sin darse cuenta). ≤ 2 imágenes por tarjeta. Test `scripts/verificar/test_bajada_flow.py`.
- Qué falta y cuándo una pieza queda completa (para mandarla a edición): `python -P scripts/flow/vigilar_bajadas.py <T>
  --doc <md> [--x1 adN] [--estado]` (lo esperado sale del doc; ⛔ nunca una copia por tanda con la tabla a mano: la de
  H73 se olvidó ad4 B4 · test `scripts/verificar/test_vigilar_bajadas.py`).
- **Pieza completa → a su carpeta** (12-11, lo hace el COORDINADOR; ⛔ COPIA, nunca mueve: `vigilar_bajadas` cuenta
  `bajadas-*`): 1) `python -P scripts/flow/desempacar_aroll.py <T> <N> --doc <md>` (seco) y `--aplicar` (a-roll: zips +
  sueltos → `adN/<id>__vK.mp4`, cada toma una vez) · 2) `python -P scripts/flow/ordenar_ads.py <T> --doc <md> --aplicar`
  (b-roll `ad<N>-B<K>` → `adN/<id>.mp4` sólo si el doc numera el b-roll igual que el PDF; clips mudos del text-stack;
  refresca `_CLIPS.md`) · 3) `prellenar_edicion.py <T> --piezas adN` → `mapear_pieza.py` → `ficha_pieza.py`. Test
  `scripts/verificar/test_bajadas_a_pieza.py`.

Lo de abajo (zips, filas de 348 px) queda como HISTORIA de la vista vieja.

- En el panel derecho, cada fila (= un envío ×2) tiene ⬇ **«Descargar lote»**: baja `Downloads/descarga (N).zip`
  con los 2 mp4 (`Woman_…_<hash>.mp4`, `Man_…`). Leé el texto de la fila para saber qué bloque es.
- Después de cada descarga, mové el zip: `mv "Downloads/descarga (N).zip" "Downloads/<T>-LEAN/_flow/bajadas-1011/zips/ad<N>-b<K>.zip"`.
- La identificación (Whisper contra el audioline) y el orden en `adN/` los hace Opus con `identificar_flow.py` /
  `ordenar_ads.py`. El agente sólo descarga y renombra el zip.
