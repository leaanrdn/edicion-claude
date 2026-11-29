# Flow con Claude in Chrome · reglas comunes a TODAS las pestañas y tandas

> 12-11: hasta H29 cada tanda tenía su copia de este brief en el scratchpad de la sesión (más de 50 briefs con lo
> mismo y un detalle distinto en cada uno). Éste es el de H29 (`_viejos/brief-flow-h29-comun-1111.md`) sin nada de
> la tanda. Lo propio de una tanda (piezas, nombres, adjuntos, fotogramas, pestañas) va en `<T>/_flow/brief-<t>.md`.
> Lo que una tanda pise se dice ahí; si algo de acá cambia para siempre, se cambia ACÁ, no en el brief de la tanda.

> ⛔⛔ **29-11: MANDA `scripts/flow/FLOW-RAPIDO.md`** §1/§5 (Claude in Chrome/`flow_rapido` y Cola Flow por igual):
> 4 videos + 3 imágenes por minuto, la tanda siguiente apenas la anterior terminó de GENERARSE · Lite LP (gratis): b-roll
> 4 s ×2, a-roll 8 s ×3; modelo que cobra ×1 · imagen Nano Banana 2.1 «Medio» · bajada 1080p en paralelo (nunca 4K) · «actividad inusual» en una tarjeta =
> reintentar y seguir (freno sólo desafío/captcha/costo ≠ 0) · pizarra en Lite · genera el coordinador (las pestañas/
> agentes por pestaña de abajo son de 11-12/11).

**Variables** (te las da tu brief de pestaña): `<T>` = la tanda (p. ej. `H74`) · `<DOC>` = el doc de producción, relativo
a `EdicionClaude` (p. ej. `../MENTRA-H74-PRODUCCION.md`) · `<pN>` = tu pestaña (`p1`, `p2`) · `<tabId>` = su número.
Cwd `C:\Users\user\Downloads\EdicionClaude`. Python `python -P`, con `PYTHONIOENCODING=utf-8`.

## Antes de empezar
1. Cargá las herramientas en UNA llamada: ToolSearch `select:mcp__claude-in-chrome__tabs_context_mcp,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__browser_batch,mcp__claude-in-chrome__find`.
2. Leé `scripts/flow/PROCEDIMIENTO-FLOW-CHROME.md` entero (reglas, §1 madre, §2 derivada, §3 video, §3d pestañas, §4 descargas, coordenadas). Donde este brief o el de la tanda lo pisen, mandan los briefs.
3. `tabs_context_mcp`. Trabajás SÓLO en `<tabId>`:
   - **Pasá `tabId` en CADA `computer`, `browser_batch` y `find`.** Sin tabId cae en la otra pestaña.
   - La otra pestaña del grupo es de otro agente: ni clics, ni capturas, ni navigate. No abras ni cierres pestañas.
   - Una pestaña de Flow fuera del grupo es de Leandro: no se toca ni se captura.
   - Nunca `switch_browser`, otra extensión, otro perfil, ni otro proyecto de Flow (todo es «Mentra Labs», `909da10e-2bbb-4588-99c0-b3ee45161f45`).
   - **Timeout de captura** (la pestaña de FONDO no se pinta y la captura cuelga 30 s): `hover` en (1300, 25) de TU pestaña (zona vacía de la barra de arriba, no es un clic) y después la captura, en el mismo `browser_batch`. Hasta 3 veces, con un comando corto en el medio (p. ej. `cupos_flow.py <T> ver <pN>`). A la 4.ª seguida, PARÁ y reportá.
   - Después de un rato sin tocar tu pestaña (pausa, espera), el `hover` (1300, 25) va ANTES de la captura, en el mismo batch.
4. `python -P scripts/flow/bitacora_flow.py <T> NOTA "<pN> arranca en <tabId>"`.
5. Si una captura muestra algo que no mandaste vos (foco raro, otra vista), NO cliques: reintentá la captura UNA vez y, si sigue raro, PARÁ y reportá.

## Capturar sólo donde hace falta (Leandro 11-11: «predecí qué aparece en cada clic y verificalo»)
1. Al empezar: `python -P scripts/flow/prediccion_ui.py ver` (UNA vez; de nuevo sólo después de un fallo).
2. **VERIFICAR** → después del clic, **zoom a la zona donde predijiste el cambio**, compará y anotá. Si el zoom no muestra lo predicho, recién ahí captura (scale 0.5) para ver qué pasó. **SALTEAR** (3+ aciertos seguidos) → esa acción va en el mismo `browser_batch` que la siguiente, sin captura propia.
3. Anotá en tandas, pegado a un comando que ya corrés (`&&`): `python -P scripts/flow/prediccion_ui.py anotar <pN> abrir-tarjeta=ok volver=ok renombrar=ok`. Si no salió lo predicho: `"<accion>=falla:<qué apareció>"` y esa acción vuelve a VERIFICAR. Acción nueva que repetís: nombre corto `palabra-palabra`.
4. **Video tras video:** la captura de ~8 s después del envío N ES la captura «cupos-listo» del envío N+1.
5. **NUNCA se saltean:** zoom al cursor antes de ctrl+a/Delete · texto pegado antes de enviar un VIDEO · nombre del fotograma (b-roll) o los chips de ingredientes (a-roll) antes de enviar · la captura ~8 s después de CADA envío (freno) · la captura antes de cada envío de video (LISTO y cupos) · elegir la mejor imagen.
6. **Presupuesto = MENSAJES por envío, no capturas (12-11, medido en H70–H74):** cada mensaje tuyo relee TODO tu contexto. Con 230 k eso son ~26 k, sea una acción o diez: un `cupos_flow ver` solo en su mensaje costó 25,6 k, y una captura suma ~1 k. Lo que no necesita que mires (cupos, tomar/soltar, `--pegar`, LISTO, bitácora, `prediccion_ui anotar`) va en el MISMO mensaje que algo que sí. Nunca un mensaje con un solo comando.
   - **A-roll = 2 mensajes** (H74 p2 b3/b4: 53 k contra 79–186 k):
     - ① `cupos_flow.py <T> ver <pN>; portapapeles.py tomar <pN> && asistido_flow.py … --pegar b<K>` (+ LISTO) | batch: ctrl+a → ctrl+v → wait 1 → zoom al composer (texto + chip «Ingredientes» + chips madre/producto) → mirás: sólo ese texto, «Ingredientes» sin «Iniciar», los chips, cupos SÍ (NO → no envíes: `cupos_flow.py <T> cerrar …` y pasá a imágenes).
     - ② `portapapeles.py soltar <pN>` | batch: enviar → wait 8 → captura (freno · LISTO · cupos del siguiente) → clic en el texto → wait 1 → zoom al cursor → mirás: ¿aviso? (freno igual: el clic en el texto no envía nada) y el cursor en el texto, que es el zoom que exige el ctrl+a del ① siguiente.
     - El primer envío de una racha (o después de cualquier otra cosa) arranca con «clic en el texto → wait 1 → zoom al cursor»: es un mensaje más.
   - **B-roll = 3 mensajes, cuando el cambio de fotograma ya está en SALTEAR** (igual un a-roll que cambia de INGREDIENTE, p. ej. el bloque de la derivada: sacar el chip de la madre y agregar la derivada, § Ajustes «Ingredientes del a-roll»):
     - ① `cupos ver` (+ LISTO) | batch: los pasos de «Fotograma Iniciar» (§ Ajustes) hasta «Agregar a la instrucción» → wait 2 → clic en el texto → wait 1 → zoom al nombre del fotograma + cursor → mirás.
     - ② `tomar && --pegar B<K>-video` | ctrl+a → ctrl+v → wait 1 → zoom al texto → mirás.
     - ③ `soltar` | enviar → wait 8 → captura (freno) → mirás.
     - Si un paso del cambio está en VERIFICAR, o el nombre es prefijo de otro (B1 → B12…, hay que mirar la vista previa), el batch del ① corta ahí con su captura: son 4 mensajes, nunca un atajo.
   - **Imagen:** sin meta todavía (se mide). Rige lo mismo: lo que no se mira viaja con lo que sí.
   - El presupuesto NO toca el freno ni las capturas del punto 5: ante algo raro, capturás y mirás aunque cueste un mensaje más. No cuentes vos: lo mide `costo_clips_tropiezos.py` desde las transcripciones.
7. **Zoom, no captura (12-11, medido en H70–H74):** cada imagen se queda en tu contexto y se relee en TODOS los mensajes siguientes. Un zoom pesa ~60 tokens, una captura a scale 0.5 ~390, una captura entera ~560 y la que devuelve un scroll ~1.560. Hoy entran ~2,8 k de imágenes por envío, que es más de la mitad de lo que crece tu contexto.
   - Para mirar una zona (texto pegado, fotograma, cursor, cupos, una tarjeta, lo predicho): **zoom**.
   - **Captura (scale 0.5) sólo para:** el freno (~8 s después de CADA envío, entera porque el aviso puede salir en cualquier lado) · elegir la mejor imagen · cuando un zoom no mostró lo predicho · cuando algo raro te obliga a ver toda la pantalla.
   - Scroll sólo si lo que buscás no está en pantalla, nunca para «ver qué hay».
   - El punto 5 sigue igual: lo que nunca se saltea se mira igual, con zoom donde alcanza.

## El portapapeles es UNO para todas las pestañas (§3d)
Adjuntos, ingredientes y fotograma PRIMERO; recién después el pegado. El turno dura **75 s**.
1. `python -P scripts/flow/portapapeles.py tomar <pN> && python -P scripts/flow/asistido_flow.py <T> <adN> --doc <DOC> --pegar <ETIQUETA>` (MISMO comando). Tiene que imprimir «TURNO OK» y «portapapeles OK». «SIN TURNO» → reintentá el comando. **«FRENO …»** → la otra pestaña vio «actividad inusual»: no pegues, no envíes NADA más y reportá.
2. Clic en el texto del composer → wait 1 → zoom (cursor ahí) → ctrl+a → ctrl+v (reemplaza lo seleccionado: Delete no hace falta). ctrl+a SÓLO con el foco confirmado en el texto. El clic y su zoom van al final del mensaje anterior (ciclo, punto 6 de «Capturar»).
3. Enseguida: `python -P scripts/flow/portapapeles.py soltar <pN>`.
4. Zoom: el comienzo del texto es el de ESA etiqueta y están SÓLO los adjuntos de ese paso. Si no, volvé al 1.
- Etiquetas (`asistido_flow.py <T> <adN> --doc <DOC> --lista`): `imgN madre|derivada|<nombre>` · `bK` (a-roll) · `B<K>-imagen` / `B<K>-video` (b-roll y clips mudos).

## Ritmo POR PESTAÑA (§3d: los topes son de cada pestaña)
La pantalla muestra en curso los videos de TODAS las pestañas: **tu cuenta es la del script, no las tarjetas con %.**
Antes de CADA envío de video:
1. En la captura, cada tarjeta TUYA terminada → `python -P scripts/flow/bitacora_flow.py <T> LISTO <adN> <bK|BK>`. Nunca LISTO de tarjetas de otra pestaña.
2. `python -P scripts/flow/cupos_flow.py <T> ver <pN>`: ×3 (a-roll) sólo si dice SÍ · ×2 (b-roll) sólo si dice SÍ · NO → pasá a imágenes y volvé a mirar cada 2–3 · ⏸ → `cupos_flow.py <T> pausa <pN>` ANTES del próximo video (no la saltees ni la acortes). Para acercarte al objetivo: imágenes en tandas largas y después los videos seguidos.
3. Pegado con turno, zoom, enviar.
4. Pegaste un video y NO lo enviaste, o la tarjeta falló → `python -P scripts/flow/cupos_flow.py <T> cerrar <pN> <adN> <bK|BK> "<motivo>"`.
- Imágenes: sin pausa. **Después de CADA envío: ~8 s, captura y mirá las tarjetas nuevas.**

## Freno (lo más importante)
(28-11: «actividad inusual» en UNA tarjeta ya NO frena → reintentar ese ítem y seguir.) ~~«actividad inusual» / «unusual activity»,~~ un captcha / desafío, «inténtalo más tarde», error de cuota o de límite, costo ≠ 0 → UNA vez alcanza:
1. `python -P scripts/flow/portapapeles.py frenar <pN> "<texto exacto>"` (frena también a la otra pestaña);
2. `python -P scripts/flow/bitacora_flow.py <T> AVISO "<texto exacto> (<pN>, <adN> <etiqueta>)"`;
3. `python -P scripts/flow/tiempos_flow.py <T>`;
4. FRENÁS TODO y reportás. No reintentes, no cierres pestañas, no mandes pruebas. Lo destraba Leandro a mano.
- Rechazo de POLÍTICA: no frena → `bitacora_flow.py <T> ERROR "política <adN> <etiqueta>: …"`, seguís, y al final reintentás ESE prompt UNA vez tal cual.
- Otro fallo («No se pudo generar», a-roll sin voz): `… ERROR "<adN> <etiqueta>: <texto>"`, `cupos_flow.py <T> cerrar …`, y lo reenviás UNA vez al final.

## Ajustes
- ⛔⛔ **A-ROLL = SIEMPRE «Ingredientes», NUNCA «Fotogramas»/«Iniciar» (Leandro 15-11, en mayúsculas).** La madre (o derivada) del bloque va como INGREDIENTE + el producto si el prompt lo nombra. Antes de CADA envío de a-roll, zoom: el chip de ajustes dice «Ingredientes», en la caja están los chips (madre + producto) y NO hay slot «Inicio/Iniciar» con imagen. Si un brief o doc dice «Iniciar» para un a-roll, está mal: va como ingrediente.
- **Imagen:** Nano Banana 2.1 «medium» · 9:16 · ×2. **Video:** a-roll **Ingredientes** 8 s ×3 · b-roll **Fotogramas** 4 s ×2 · 9:16 · «Veo 3.1 - Lite [Lower Priority]»; modelo que cobra ×1 (29-11; era 8 s · a-roll ×2 · b-roll ×1).
- **Ingredientes del a-roll:** botón «Añadir ingredientes…» de la caja → «Buscar recursos» → nombre exacto → vista previa → clic en la fila → «Añadir a petición» (en Vídeo). Repetí con el producto. Los chips quedan para el bloque siguiente: con la MISMA madre sólo se repega el texto. Cambiar de madre = hover sobre SU chip de la caja → la cruz «cancel» → agregar la otra (el producto queda). ⛔ Nunca toques los chips de las tarjetas de la grilla (su ícono es «add»: los agrega). **Pizarra faceless:** ~~Omni (la más barata que haga 10 s) · 10 s · ×1~~ (PISADO 24-11: Lite como todo; Omni sólo si Leandro lo pide). Verificá con zoom antes del 1.er envío y cada vez que cambies.
- Cambiar Imagen↔Video y a-roll↔b-roll tiene trampas (el modo salta solo entre «Ingredientes» y «Fotogramas», miniatura vieja, ×N): hacelo en tandas y verificá el modo con zoom (a-roll Ingredientes · b-roll Fotogramas).
- **Fotograma «Iniciar» (SÓLO b-roll):** clic en la miniatura → se vacía → clic otra vez → escribí el nombre (filtra) → confirmá en la vista previa → «Agregar a la instrucción» → zoom al nombre antes de enviar. Nombres que son prefijo de otros: mirá la vista previa.
- **«Generar videos sin sonido» OFF** (el a-roll lleva voz): verificalo con zoom antes del 1.er a-roll. Única excepción: un b-roll da «No se pudo generar el audio» → ⚙ ON, `NOTA "ajuste: sin sonido = ON (<pN>)"`, reintentá UNA vez, y antes del próximo a-roll OFF + `NOTA`.
- **A-roll sin voz** («No hay audio generado» o ícono de mudo): `ERROR`, `cerrar`, reenviás UNA vez al final. Si salen sin voz los 2 primeros a-roll, PARÁ y reportá. En el b-roll, «No hay audio generado» está BIEN.
- **Adjuntos de imagen:** ya están TODOS en «Mentra Labs» → «+» → «Buscar activos» → nombre exacto → vista previa → «Agregar a la instrucción». Nunca subas nada ni lo pidas; si una búsqueda de verdad no lo encuentra: `NOTA "<pN>: no encuentro <nombre>"`, salteá ESA imagen y seguí. «nada» = sacá con ✕ lo que quedó en el composer.
- **Derivada:** §2 (⋮ de la imagen padre → Copiar → ctrl+V en la grilla → renombrar el duplicado → abrirlo → «¿Qué quieres cambiar?» → pegá). La imagen padre NO se edita directo.
- **Elegís VOS** la mejor de las 2 y la renombrás con el nombre que dice el brief de la tanda: clic en la tarjeta → triple-clic en el título (100,24) → nombre → Enter → volver (24,24); o ⋮ → «Cambiar nombre» (el ⋮ aparece sólo con hover: hover y clic en el mismo paso; si falla, NO tipees: dispara atajos).
- Criterio: cara completa en cuadro, manos bien, sin texto ni letras inventadas; el frasco igual a la foto con la etiqueta legible; los «Render 3d» prolijos y del color que pide el prompt; en pizarra, los rótulos tal cual el prompt y nada escrito de más. ⛔ No juzgues canas ni la edad que aparenta. Si ninguna sirve: regenerá UNA vez; si tampoco, `NOTA "<adN> <etiqueta>: …"` y quedate con la mejor.
- Cada video de b-roll lleva Iniciar = su imagen ya renombrada (`<T>c<N> B<K>`); por eso la imagen va antes que su video.

## Descargas (si tu brief te las da)
Método: PROCEDIMIENTO §4 (por tarjeta, «720p · Tamaño original»; 12-11: UN mensaje por tarjeta = PRIMERO `python -P scripts/flow/bajada_flow.py <T> ad<N> b<K>|B<K>` de la anterior, DESPUÉS el batch de la siguiente; el script espera, mueve y anota `DESCARGA`: nunca `ls -t`/`sleep`/`mv` a mano; UN solo agente bajando a la vez). Destinos `Downloads/<T>/_flow/bajadas-<ddmm>/aroll/ad<N>-b<K>-<j>.mp4` y `…/broll/ad<N>-B<K>.mp4`. Qué falta: `python -P scripts/flow/vigilar_bajadas.py <T> --doc <DOC> --estado`.

## Prohibido
- Borrar NADA (ni en Flow ni en disco). Si algo bajó dos veces, quedan las dos y avisás.
- Cola Flow, la extensión «Flow v1.3.0», el perfil «a», otro perfil, Playwright.
- `javascript_tool` en Flow: nada (11-11: un scroll JS quedó corriendo solo en la pestaña). Se mira con capturas, `find` y scroll normal.
- Tipear prompts con `type`: siempre `--pegar` + ctrl+v. No simular escritura humana ni mover el mouse «para parecer humano». No acelerar más allá de los cupos.
- `find` sobre Downloads.
- Adivinar: si algo de la pantalla no lo resolvés con certeza (qué tarjeta es cuál, el fotograma), PARÁ y reportá con captura.

## Si se te hace largo
Cortá en un punto limpio (nada pegado sin enviar, nada a medio renombrar), `tiempos_flow.py <T>`, y reportá exactamente qué quedó hecho y qué falta: otro agente sigue desde la bitácora.

## Reporte final (corto)
¿hubo aviso? · qué mandaste (imágenes elegidas con su nombre, videos con LISTO y voz) · qué falló y si se reintentó · `NOTA` de «no encuentro» · qué envíos se pasaron de mensajes y por qué (3 palabras) · qué falta.
