# Flow H29 · reglas comunes a las DOS pestañas (11-11 ~13h, ritmo ×1,0)

H73 terminó en Flow; esto es **H29** (tanda vieja: lo que le FALTA según la v14 — 21 bloques de a-roll, 2 madres, 58 b-roll). Mismas reglas que H73: dos pestañas a ritmo ×1,0. Ante «actividad inusual» se frena todo, Leandro destraba a mano y Opus abre pestañas NUEVAS antes de seguir.
⚠ H29 NO tiene «-LEAN»: la carpeta es `Downloads/H29/` y el doc `../H29/_flow/h29.md`.
Cwd: `C:\Users\user\Downloads\EdicionClaude`. Python `python -P`, con `PYTHONIOENCODING=utf-8`.
`S=C:/Users/user/AppData/Local/Temp/claude/ec29f026d20d029c/f20411a1-4f26-4d93-9ae3-0598c8d475b6/scratchpad`

## Antes de empezar
1. Cargá las herramientas en UNA llamada: ToolSearch "select:mcp__claude-in-chrome__tabs_context_mcp,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__browser_batch,mcp__claude-in-chrome__find".
2. Leé `scripts/flow/PROCEDIMIENTO-FLOW-CHROME.md` entero (reglas, §1 madre, §2 derivada, §3 a-roll, §4 descargas, coordenadas). Donde estos briefs lo pisen, mandan los briefs.
3. `tabs_context_mcp`. Hay DOS pestañas «Google Flow: Mentra Labs» (proyecto `909da10e-2bbb-4588-99c0-b3ee45161f45`), que abrió Opus:
   - **771534487 = pestaña 1 (p1)**;
   - **771534488 = pestaña 2 (p2)** (abiertas por Opus a las ~16:00, después del aviso de 13:08 y del SEGUIR de Leandro).
   - **771534489 = pestaña 3 (p3, SÓLO descargas)**, abierta por Opus a las ~16:08.
   - Las viejas (771534445, 771534470, 771534481/482/484/485) ya NO son tuyas: no las toques ni las captures aunque sigan abiertas fuera del grupo.
   - Si Leandro abre a mano otra pestaña de Flow fuera del grupo, esa es SUYA: no se toca ni se captura.
   - Trabajás SÓLO en la tuya. La otra no se toca: ni clics, ni capturas, ni navigate. No abras ni cierres pestañas.
   - **Pasá `tabId` en CADA `computer`, `browser_batch` y `find`.** Sin tabId cae en la otra pestaña.
   - **Timeout de captura** (11-11 16h, Opus: la pestaña que quedó de FONDO no se pinta y la captura cuelga 30 s; una acción de entrada la trae al frente): antes de reintentar, `hover` en (1300, 25) de TU pestaña (zona vacía de la barra de arriba, no es un clic) y después la captura. Hasta 3 veces; entre intento e intento, un comando corto (p. ej. `cupos_flow_h29.py ver`). A la 4.ª seguida, PARÁ y reportá.
   - Si vas a sacar una captura después de un rato sin tocar tu pestaña (pausa, espera, la otra pestaña trabajando), poné el `hover` (1300, 25) ANTES de la captura, en el mismo `browser_batch`.
   - Nunca `switch_browser`, otra extensión, otro perfil, ni otro proyecto de Flow (todo es «Mentra Labs»).
4. Anotá el arranque: `python -P scripts/flow/bitacora_flow.py H29 NOTA "<p1|p2> retoma x1.0 en <tabId>"`.
5. Si una captura muestra algo que no mandaste vos (foco raro, otra vista), NO cliques: reintentá la captura UNA vez y, si sigue raro, PARÁ y reportá.

## Capturar sólo donde hace falta (Leandro 11-11: «predecí qué aparece en cada clic y verificalo»)
La interfaz de Flow casi no cambia: cada captura que te ahorrás son tokens y menos choques con la otra pestaña.
1. Al empezar: `python -P scripts/flow/prediccion_ui.py ver` (UNA vez; de nuevo sólo después de un fallo). Cada acción trae su predicción (qué tiene que aparecer) y su estado.
2. **VERIFICAR** → después del clic, captura (scale 0.5), compará con la predicción y anotá. **SALTEAR** (3+ aciertos seguidos) → esa acción va en el mismo `browser_batch` que la siguiente, sin captura propia: la próxima captura que igual haga falta confirma toda la cadena.
3. Anotá en tandas, pegado a un comando que ya corrés (con `&&` junto al LISTO o al `cupos_flow_h29.py ver`): `python -P scripts/flow/prediccion_ui.py anotar <p1|p2> abrir-tarjeta=ok volver=ok renombrar=ok`.
4. Si la captura NO muestra lo predicho: `"<accion>=falla:<qué apareció de verdad>"` (corto y concreto: «el título no tomó el foco», «se abrió el menú de modelo»). Esa acción vuelve a VERIFICAR. Si después de una cadena salteada algo no cuadra y no sabés qué paso falló: falla en el primero que no podés confirmar, y seguí paso a paso con capturas hasta que cuadre.
5. Acción nueva que repetís y no está en la lista: dale un nombre corto (`palabra-palabra`) y anotala igual.
6. ⛔ **Medido 06:50 (Opus):** la vuelta de p2 de 06:14 hizo 0,98 capturas+zooms por clic. Con la predicción había bajado a 0,72 (04:52–05:21), y antes era 0,96. Las causas: capturas propias en acciones que ya estaban en SALTEAR, y anotaciones que casi no se hacían. Desde ahora:
   - Una acción en SALTEAR NO lleva captura ni zoom propio: va encadenada en el `browser_batch` de la que sigue.
   - Anotá en CADA `cupos_flow_h29.py ver` (con `&&`) todo lo que hiciste desde la anotación anterior, así las rachas crecen.
   - **Video tras video:** la captura de ~8 s después del envío N ES la captura «cupos-listo» del envío N+1. De ella sacás los LISTO y después corrés `cupos_flow_h29.py ver`. No sacás otra captura antes de pegar el N+1, salvo que haya pasado una pausa o un cambio de vista.
   - El zoom que confirma la miniatura del fotograma y el del texto pegado van en UN solo zoom cuando entran los dos en el mismo recuadro del composer.
7. **NUNCA se saltean** (las lista `ver` al final): zoom al cursor antes de ctrl+a/Delete · texto pegado antes de enviar un VIDEO · nombre del fotograma antes de enviar · la captura ~8 s después de CADA envío (freno) · la captura antes de cada envío de video (LISTO y cupos) · elegir la mejor imagen.
8. ⛔ **PRESUPUESTO (Opus 07:15, medido):** el cierre de H72 c3 (06:55–07:13) hizo **1,01 capturas+zooms por clic**: 123 sobre 122 clics, 9,5 por cada envío de video. Lo obligatorio del punto 7 son 3 por envío; el resto fueron capturas de pasos que ya acertaban.
   - **Por envío de VIDEO:** máximo **4** capturas+zooms:
     1. un zoom que muestra juntos el fotograma y el texto pegado;
     2. el zoom al cursor antes de borrar;
     3. la captura de ~8 s, que es también la del cupo del siguiente;
     4. una libre.
   - **Por IMAGEN:** máximo **2**.
   - Llevá la cuenta. Cada 5 envíos anotala junto al `cupos_flow_h29.py ver`, con `&&`: `python -P scripts/flow/bitacora_flow.py H29 NOTA "pN capturas: <capturas+zooms>/<envíos>"`.
   - Si un envío pasó el presupuesto, en esa misma NOTA va la causa en 3 palabras («fotograma no tomó», «menú abierto»).
   - El presupuesto NO toca el freno: ante cualquier cosa rara, capturás igual.

## ⛔ El portapapeles es UNO para las dos pestañas
⛔ **16:20 (Opus):** p2 mandó una imagen con el texto de p1, porque su turno venció mientras adjuntaba. Desde ahora: adjuntos y fotograma PRIMERO; recién después `tomar && --pegar`; ctrl+V en el `browser_batch` inmediatamente siguiente; `soltar`. El turno dura **75 s**. En IMÁGENES también va un zoom al comienzo del texto pegado antes de enviar.
Cada pegado:
1. `python -P "$S/portapapeles.py" tomar <p1|p2> && python -P scripts/flow/asistido_flow.py H29 <adN> --doc ../H29/_flow/h29.md --pegar <ETIQUETA>` (MISMO comando).
   - Tiene que imprimir «TURNO OK» y «portapapeles OK».
   - «SIN TURNO» → no pegues; reintentá el comando.
   - **«FRENO …»** → la otra pestaña vio «actividad inusual»: no pegues, no envíes NADA más y reportá.
2. Clic en el texto del composer → zoom (cursor ahí) → ctrl+a → Delete → ctrl+v.
   - ctrl+a SÓLO con el foco confirmado en el texto. Si cargó todas las referencias: ✕ del composer, clic en la línea de texto y recién ahí ctrl+a.
3. Enseguida: `python -P "$S/portapapeles.py" soltar <p1|p2>` (vence solo a los 75 s, pero la otra espera).
4. Zoom: el comienzo del texto es el de ESA etiqueta (`--lista`) y están SÓLO las referencias de ese paso. Si no, volvé al paso 1.

## Ritmo POR PESTAÑA (lo fija Leandro; hoy: objetivo ~63 videos cada 25 min en cada una)
Las dos pestañas ven el mismo proyecto: la pantalla muestra en curso los videos de las DOS. **Tu cuenta es la del script, no las tarjetas con %.**
Antes de CADA envío de video:
1. En la captura, cada tarjeta TUYA terminada → `python -P scripts/flow/bitacora_flow.py H29 LISTO <adN> <bK|BK>` en ese momento. Nunca anotes LISTO de tarjetas de la otra pestaña.
2. `python -P "$S/cupos_flow_h29.py" ver <p1|p2>`:
   - ×2 (a-roll) sólo si dice SÍ (≤ 14 en curso → máx. 16); ×1 (b-roll) sólo si dice SÍ (≤ 15 → máx. 16); pausa cada ~21. **Objetivo de Leandro desde 06:0x: ~63 videos cada 25 min POR PESTAÑA** (`ver` muestra cuántos llevás en los últimos 25 min). Para acercarte: hacé las imágenes en tandas largas y después los videos seguidos, sin volver a Imagen entre video y video; nunca salteando el zoom al texto, el fotograma ni la captura de ~8 s después de cada envío;
   - NO → no mandes: pasá a Imagen y avanzá imágenes; cada 2–3 imágenes volvé a mirar;
   - ⏸ → `python -P "$S/cupos_flow_h29.py" pausa <p1|p2>` (35–50 s, la anota) ANTES del próximo video. No la saltees ni la acortes.
3. Pegado con turno (arriba), zoom, enviar.
4. Pegaste un video y NO lo enviaste, o la tarjeta falló → `python -P "$S/cupos_flow_h29.py" cerrar <p1|p2> <adN> <bK|BK> "<motivo>"`.
- Imágenes: sin pausa.
- **Después de CADA envío (imagen o video): esperá ~8 s, captura y mirá las tarjetas nuevas** (esto vuelve con el ×1,0).

## Freno (lo más importante)
«actividad inusual» / «unusual activity», un captcha, «inténtalo más tarde», error de cuota o de límite de generaciones → UNA vez alcanza:
1. `python -P "$S/portapapeles.py" frenar <p1|p2> "<texto exacto>"` (frena también a la otra pestaña);
2. `python -P scripts/flow/bitacora_flow.py H29 AVISO "<texto exacto> (<p1|p2>, <adN> <etiqueta>)"`;
3. `python -P scripts/flow/tiempos_flow.py H29`;
4. FRENÁS TODO y reportás. No reintentes, no cierres pestañas, no mandes pruebas. Lo destraba Leandro a mano.
- Rechazo de POLÍTICA: no frena → `bitacora_flow.py H29 ERROR "política <adN> <etiqueta>: …"`, seguís, y al final reintentás ESE prompt UNA vez tal cual.
- Otro fallo de Veo («No se pudo generar», sin audio en a-roll): `… ERROR "<adN> <etiqueta>: <texto>"`, `cupos_flow_h29.py cerrar …`, y lo reenviás UNA vez al final.

## Ajustes
- **Imagen:** Nano Banana 2.1 · 9:16 · ×2. **Video:** Fotogramas · 9:16 · «Veo 3.1 - Lite [Lower Priority]» · 8 s · a-roll ×2 · b-roll ×1. Verificá con zoom antes del 1.er envío y cada vez que cambies.
- Cambiar Imagen↔Video tiene trampas («Ingredientes» en vez de «Fotogramas», miniatura vieja, ×N): hacelo en tandas.
- **Fotograma «Iniciar»:** clic en la miniatura → se vacía → clic otra vez → escribí el nombre (filtra) → confirmá en la vista previa → «Agregar a la instrucción» → zoom al nombre antes de enviar. Ojo con nombres que son prefijo de otros («H29c3 B1» vs «H29c3 B10»…«B19», «H29c5 B1» vs «H29c5 B16»; en H29 hay muchos): mirá la vista previa.
- **«Generar videos sin sonido» tiene que estar OFF** (el a-roll lleva voz). Hoy a la mañana estaba OFF (es de la cuenta), pero el último b-roll de H73 pudo haberlo prendido. Verificalo con zoom antes del 1.er a-roll; si lo ves ON, apagalo, verificá con zoom y anotá `NOTA "ajuste: sin sonido = OFF (<p>)"`. Ningún otro ajuste, SALVO éste: si un b-roll da «No se pudo generar el audio», ⚙ → «Generar videos sin sonido» ON, `NOTA "ajuste: sin sonido = ON (<p>)"` y reintentá UNA vez (PROCEDIMIENTO, Leandro 10-11); antes del próximo a-roll lo apagás y anotás OFF.
- **A-roll sin voz** («No hay audio generado» o ícono de mudo en un a-roll): `ERROR`, `cupos_flow_h29.py cerrar …` y lo reenviás UNA vez al final. Si salen sin voz los 2 primeros a-roll, PARÁ y reportá. En el b-roll, «No hay audio generado» está BIEN: se baja igual.
- **Adjuntos de imagen:** ya están TODOS en «Mentra Labs» → «+» → «Buscar activos» → nombre exacto → vista previa → «Agregar a la instrucción». Nunca subas nada ni lo pidas; si una búsqueda de verdad no lo encuentra: `NOTA "<p>: no encuentro <nombre>"`, salteá ESA imagen y seguí.
- **Elegís VOS** la mejor de las 2 y la renombrás: clic en la tarjeta → triple-clic en el título (100,24) → nombre → Enter → volver (24,24); o ⋮ → «Cambiar nombre» (el ⋮ aparece sólo con hover: hover y clic en el mismo paso; si falla, NO tipees: dispara atajos).
- Criterio: cara completa en cuadro, manos bien, sin texto ni letras inventadas; el frasco igual a la foto con la etiqueta legible; los «Render 3d» prolijos y del color que pide el prompt. ⛔ No juzgues canas ni la edad que aparenta. Si ninguna sirve: regenerá UNA vez; si tampoco, `NOTA "<adN> <etiqueta>: …"` y quedate con la mejor.

## H29 · nombres, adjuntos y fotogramas (lo que manda)
- Pieza ↔ c: ad1=c1 · ad3=c3 · ad5=c5 · ad6=c6 · ad7=c7.
- **Madre:** §1 → `H29c<N> <Nombre> MADRE`. **B-roll:** `H29c<N> B<K>`. **Derivadas de a-roll (`ad5 img2`, `ad7 img2`): NO se generan** — ningún bloque arranca de ellas y la madre nueva ya tiene el gotero en la mano.
- ⛔ **Madres (regla de Leandro 11-11: gotero visible + avatar):** cada una lleva DOS adjuntos, los que imprime su `_adjuntá:`:
  - `ad7 img1` → `H29c7 CocinaCaja MADRE` = `m PATRICIA(22).png` + `productoMentra.png`;
  - `ad5 img1` → `H29c5 DormitorioRubia MADRE` = `m BEATRIZ(8).png` + `productoMentra.png`.
  Elegí la que tenga la cara parecida al avatar y el gotero bien visible, con la etiqueta legible.
- **Avatares viejos de H29 (de octubre):** `H29-AVATAR-c1-ComedorDosEnvases`, `H29-AVATAR-c3-ParedLisa`, `H29-AVATAR-c6-CocinaFrasco`. Se buscan en el proyecto con «Buscar activos» (escribí `H29-AVATAR` y mirá qué aparece). Si alguno de verdad NO está: `NOTA "<p>: no encuentro <nombre>"`, salteá SÓLO lo que lo necesita, seguí con el resto y reportalo al final (Opus le avisa a Leandro).
- **Fotograma «Iniciar» del a-roll:**

| pieza | Iniciar |
|---|---|
| ad1 | `b1` (= Bloque 13, OFERTA 3/3; es el ÚNICO bloque que falta de c1) → `H29-AVATAR-c1-ComedorDosEnvases` |
| ad7 | `b1`–`b9` → `H29c7 CocinaCaja MADRE` |
| ad5 | `b1`–`b11` → `H29c5 DormitorioRubia MADRE` |

- **Adjuntos del b-roll** (los dice `--pegar` en su `_adjuntá:`):
  - ■ misma persona: c3 → `H29-AVATAR-c3-ParedLisa`; c6 → `H29-AVATAR-c6-CocinaFrasco`; c7 → la imagen «H29c7 CocinaCaja MADRE»; c5 → «H29c5 DormitorioRubia MADRE». Por eso los ■ de c5/c7 van DESPUÉS de su madre;
  - producto en cuadro → `productoMentra.png`;
  - «nada (sólo texto)» = sacá con ✕ lo que quedó en el composer;
  - **ad7 B4 es derivada de la imagen B3** («Sobre «c7-P05-CAJA-ABIERTA»»): va DESPUÉS de B3, con la imagen «H29c7 B3» + `productoMentra.png` adjuntas.
- **ad6 B2** es OTRA mujer (55 años): sólo texto, sin avatar. Está bien.
- Cada video de b-roll lleva Iniciar `H29c<N> B<K>` (su imagen ya renombrada).

## Prohibido
- Borrar NADA (ni en Flow ni en disco). Si algo bajó dos veces, quedan las dos y avisás.
- Cola Flow, la extensión «Flow v1.3.0», otro perfil, Playwright.
- `javascript_tool` en Flow: nada (11-11: un scroll JS quedó corriendo solo en la pestaña después de que el agente terminó). Se mira con capturas, `find` y scroll normal.
- Tipear prompts con `type`: siempre `--pegar` + ctrl+v. No simular escritura humana ni mover el mouse «para parecer humano». No acelerar más allá de los cupos.
- `find` sobre Downloads.
- Adivinar: si algo de la pantalla no lo resolvés con certeza (qué tarjeta es cuál, el fotograma), PARÁ y reportá con captura.

## Si se te hace largo
Si sentís que la conversación se está haciendo muy larga, cortá en un punto limpio (nada pegado sin enviar, nada a medio renombrar), `tiempos_flow.py H29`, y reportá exactamente qué quedó hecho y qué falta: otro agente sigue desde la bitácora.
