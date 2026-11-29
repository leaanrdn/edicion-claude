# Google Flow — todo lo aprendido (mapa VIVO)

> Leandro 26-10: «siempre que uses Google Flow, aprende todo y registralo inclusive DOM, backend».
> Cada sesión que toca Flow suma acá lo NUEVO (con fecha) y corre `registro_flow.py` al cerrar.
> ⛔ Nunca se anotan cookies, tokens, headers de auth ni URLs firmadas: se redactan (`<TOKEN>`).
> Selectores en máquina: `selectores.json` (vivo, fuera de `_DESACTIVADO-08-10/`).
> ⛔⛔ **Esto es REGISTRO de la UI, no reglas.** Lo que se HACE manda en `scripts/flow/FLOW-RAPIDO.md` (29-11): bajada
> vigente **1080p** («1080p Reescalado», en paralelo; nunca 4K) · «actividad inusual» en una tarjeta = reintentar y seguir
> (freno sólo desafío/captcha/costo ≠ 0) · 4 videos + 3 imágenes por minuto, la tanda siguiente apenas la anterior terminó
> de GENERARSE · Lite LP (gratis): b-roll 4 s ×2, a-roll ×3; modelo que cobra ×1 · imagen Nano Banana 2.1 «Medio».
> **UI medida en vivo 29-11 (flow.google.com):** modelos de imagen «Nano Banana Pro» · «Nano Banana 2 Lite» · «Nano Banana
> 2.1»; con 2.1 aparece «Nivel de pensamiento» = 3 `[role=radio]` «Bajo» · «Medio» · «Alto» (aria-checked; default Alto
> «Muy minucioso»; Medio «Profundidad equilibrada»; 0 créditos; Flow lo recuerda). Descargar ▸ `[role=menuitem]`:
> «270p GIF animado» · «720p Tamaño original» · «1080p Reescalado» (Veo Lite sin costo) · «4K Reescalado · 50 créditos».
> 17-11 (Leandro, opción A): hoy Cola Flow vive en Brave, perfil «Google Chrome Lea», cuenta leaaroldan (Ultra); no hay perfiles de Chrome. Las menciones a «leo» de abajo dicen DÓNDE se midió en esa fecha, no dónde vive hoy (reglas/BLOQUES-Y-GENERACION.md, 03-11 e, puntos 1 y 7).

## Cuenta y costos (26-10, perfil Flow `de6a0a28-…`, «Suscripción de Google»)
- Saldo: **0 puntos** (aviso «Te quedan pocos puntos»; se renuevan cada mes).
- Imagen: Nano Banana Pro · Nano Banana 2 Lite · Nano Banana 2.1 → **0 puntos** los tres (×1-×4; 16:9 · 4:3 · 1:1 · 3:4 · 9:16).
- Video (por envío ×2, 8 s): Omni 1.1 Flash 24 · Veo 3.1 Lite 10 · Fast 20 · Quality 200 · **Veo 3.1 Lite [Lower Priority] 0**.
  Opciones de video: Fotogramas / Ingredientes · 16:9 / 9:16 · 4-6-8 s (Omni: 10 s y 360p/720p) · ×1-×4. Sale 720×1280.
- Tiempos medidos: imagen ×3 ≈ 1-1,5 min por prompt · a-roll Lite LP ×3 al 36 % a los 42 s (Lower Priority no hizo esperar).
- **04-11 (Leandro, captura): así se verá el panel en SU PROPIA cuenta Google Ultra (futura)** — Imagen / Vídeo · Fotogramas /
  Ingredientes · 16:9 / 9:16 · menú de modelo con **«Veo 3.1 - Lite [Lower Priority]»** · 4 s · 6 s · 8 s · x1-x4 · «La
  generación consumirá **0 puntos**» (es; sin radios de resolución en Veo). La 0.7.1 ya lo cubre: prueba PRIMERO
  `CF.MODELO_VIDEO` (= ese nombre exacto) y, si cuesta 0, gana sin probar otros (`masBarato`, content.js; prueba = cuenta
  `PAGA` de `rev_v2c/escenarios_cuentas.js`). Video ×1 sigue por `variantes_video` aunque cueste 0 (cambiarlo = decisión de Leandro).

## 03-11 (ESTRATEGIA chat 13) — cuenta GRATIS leannnroldan (perfil Chrome «leo», Flow en es-419) · 0 créditos, sólo leído
- **Saldo:** avatar `Detalles de la cuenta` → panel «14 créditos de Google Flow» + «Los créditos se actualizan todos los días a
  la(s) 11:04 p.m.» → **se renuevan CADA DÍA** (la cuenta vieja, por mes). Cuenta «Membresía de Google» (gratis). Banner de la
  home: los suscriptores AI suman 50 créditos por día. Cuenta actual = `[aria-label^="Cuenta de Google"]` (trae el email).
  - **Saldo en es (`?hl=es`, 03-11):** `div[role=button][aria-label="Información de la cuenta"]` (es un DIV, no un `<button>`:
    por eso `button[aria-label=…]` no lo encontraba; en es-419 «Detalles de la cuenta» también es `div[role=button]`) → «14 puntos
    de Google Flow» + «Los puntos se actualizan a diario a las 23:04» (hora de 24 h; en es-419 «11:04 p.m.»). Se cierra con el
    botón «Cerrar el panel de la cuenta» (es y es-419; `.click()` por JS anda).
  - ⛔ En ese panel también están «Actualizar», «Gestionar/Administrar suscripción», «Cambiar de cuenta» y **«Cerrar sesión en
    todas las cuentas»**. La extensión sólo lee y cierra el panel: nunca toca otra cosa.
  - **leaaroldan (`/u/1/`, 03-11):** cuenta en **es-419**, **50 créditos**, «se actualizan todos los días a la(s) 8:42 p.m.», 0
    diálogos y con proyectos. Con `?hl=es` → `lang="es"` y «Información de la cuenta» → **el `hl` anda también en la 2.ª cuenta**.
    **La hora de renovación es de CADA cuenta** (23:04 y 20:42) → se guarda por cuenta.
- **Cambio de cuenta por URL ✅:** `flow.google.com/?authuser=1` → redirige a `/u/1/` con la 2.ª cuenta de la sesión de Chrome
  (03-11: `/u/0/` leannnroldan, `/u/1/` leaaroldan). Proyecto = `/u/N/project/<id>`; ⚠ el mismo proyecto abre también como
  `/project/<id>` → identidad = email de la cuenta + `<id>`, nunca la ruta; el N depende del orden de inicio de sesión → se
  confirma leyendo el email. «Cambiar de cuenta» del panel = `accounts.google.com/AccountChooser` (no hace falta).
- **NO existe «Veo 3.1 - Lite [Lower Priority]»** (el de 0) en la cuenta gratis. Costos ×1 (×2 = el doble; Fotogramas = Ingredientes):

  | video | 4 s | 6 s | 8 s | 10 s |
  |---|---|---|---|---|
  | Omni 1.1 Flash 360p | 4 | 5 | 6 | 7 |
  | Omni 1.1 Flash 720p | 7 | 10 | 12 | 15 |
  | Veo 3.1 - Lite · Fast · Quality | 10 · 20 · 100 (el panel NO ofrece duración ni resolución en Veo) | | | |

  Imagen: Nano Banana Pro · 2 Lite · 2.1 → **0** (×1-×4; 16:9 · 4:3 · 1:1 · 3:4 · 9:16). La cantidad (x1-x4) es UNA para Imagen
  y Video; al volver de Imagen a Video el modo salta a «Ingredientes».
- **Los nombres distintos son IDIOMA, no un rediseño** (03-11 c, hipótesis de Leandro). Confirmado con la MISMA cuenta y el mismo
  proyecto, cambiando sólo `?hl=`.
  - Flow sigue al idioma de la CUENTA de Google, no al del navegador: en «leo», `navigator.language` es es-ES y la página carga
    `lang="es-419"`.
  - Con `?hl=es` la página pasa a `lang="es"` y vuelven TODOS los nombres del 26-10 → la cuenta del 26-10 estaba en español de
    España. El `hl` no queda guardado: sin él, vuelve es-419.
  - (05-11, prueba real) El selector de cuentas de Google abre la otra cuenta SIN `hl` (leaaroldan en `/u/4/`, es-419): con
    `?hl=es` pasó a `lang="es"`. La extensión prueba la recarga UNA vez por CUENTA (`/u/N/`), no por pestaña (hotfix 27fa228).
  - (05-11, prueba real, §13 paso 6) Abrir y cerrar una tarjeta o la galería le SACA `hl` a la dirección (Flow navega dentro de
    la página: sigue en `es`). Un F5 después vuelve SIN `hl`, en es-419 (kojicobeauty `/u/3/`). La extensión anota sólo el
    FRACASO (dirección con `hl=es` y sin es → «Google ignoró hl» en esa cuenta); `hl` perdido = otra recarga (hotfix 0.7.1 #2).
  - La 0.6.1 sólo conoce `es`. En una cuenta es-419 frena en «ajustes» y en el costo.
  - Cada cuenta puede estar en otro idioma → las variantes CONVIVEN: originales primero, sustitutos después.

  | qué | es (cuenta del 26-10 · `?hl=es`) | es-419 (leannnroldan 03-11) |
  |---|---|---|
  | ajustes | «Activador de ajustes» (texto «Vídeo · 360p · 4 s») | `button[aria-label="Botón de configuración"]` (texto «Video · 360p · 4 s crop_9_16 x1») |
  | costo | «La generación consumirá N puntos» | «La generación usará N créditos» (los dos dentro del panel de ajustes) |
  | fotograma | «Inicio» · «Intercambiar el fotograma inicial y el fotograma final» | «Iniciar» · «Finalizar» · «Intercambiar el primer y el último marco» |
  | ingrediente | «Añadir ingredientes a ventana para peticiones» | «Agregar ingredientes al cuadro de instrucción» |
  | ❤ | «Marcar como favorito» / «Eliminar favorito» | «Agregar a Favoritos» / «Quitar de favoritos» |
  | reutilizar | «Reutilizar petición» | «Volver a usar la instrucción» |
  | ampliar prompt | «Ampliar petición» | «Expandir la instrucción» |
  | lote | «Lote de papelera» | «Enviar lote a la papelera» |
  | casita | «Inicio» | «Página principal» |
  | saldo | `div[role=button]` «Información de la cuenta» → «N puntos de Google Flow» · «Los puntos se actualizan a diario a las HH:MM» | `div[role=button]` «Detalles de la cuenta» → «N créditos de Google Flow» · «Los créditos se actualizan todos los días a la(s) H:MM p.m.» |
  | otros | «Ajustes» · «Más opciones del proyecto» · «Opciones de filtrado y ordenación» · «Menú para añadir contenido multimedia» · «Ayuda del producto» | «Configuración» · «Más opciones para el proyecto» · «Opciones para filtrar y ordenar» · «Agregar menú de contenido multimedia» · «Ayuda sobre el producto» |
  | radios | «Vídeo» | «Video» (el resto igual: Imagen · Fotogramas · Ingredientes · 16:9 · 9:16 · 360p · 720p · 4-10 s · x1-x4) |

  - **Iguales en las dos:** «Iniciar generación» · «Seleccionar familia de modelos» · «¿Qué quieres crear?» · «Más opciones» ·
    «Descargar» · «Ingrediente» · «Crear colección» · «Buscar».
  - **Panel en es:** Modo · Tipo de vídeo · Relación de aspecto · Resolución de vídeo · Duración de vídeo · Número de salidas.
  - ⚠ «Iniciar» (fotograma, es-419) ≠ «Iniciar generación» (ENVIAR, gasta créditos): ese sustituto va exacto `^…$`, nunca por
    prefijo.
- **Lo que NO es idioma (cuenta gratis):**
  - no tiene «Lower Priority»;
  - el saldo se renueva por día;
  - con Veo el panel no ofrece duración ni resolución (el 26-10 Veo tenía 4/6/8 s);
  - 360p/720p y 4·6·8·10 s aparecen sólo con Omni.

  Si lo de Veo es de la cuenta o un cambio de Flow, todavía no se sabe.

  Sigue igual: prompt `div.ProseMirror[contenteditable=true]` (aria «¿Qué quieres crear?») · «Iniciar generación» ·
  «Seleccionar familia de modelos» → `[role=menuitem]` (texto «volume_up Veo 3.1 - Lite», «🍌 Nano Banana 2.1») · `[role=radio]`
  · `flow-video-tile` · `flow-image-tile` + `img[data-media-id]` · `flow-image-ingredient-chip` · sin `input[type=file]`
  (`flow-media-upload` vacío). Menú «Más opciones» de la tarjeta: Agregar a Favoritos · Volver a usar la instrucción · Agregar a
  escena ▸ · Agregar a la instrucción · Descargar ▸ · Copiar · Cambiar nombre · Compartir · Publicar en YouTube · Definir portada ·
  Marcar resultado · Mover a la papelera. Nuevo: barra lateral del proyecto (Todos los elementos · Imágenes · Videos · Personajes ·
  Escenas · Favoritos · Cargas · Biblioteca · Herramientas · Papelera), botón «Agente», `flow-batch-info` a la derecha (Descargar
  SIN menú = no tocar · Volver a usar · «Enviar lote a la papelera»). Radios y menú de familia por JS `.click()` ✅; un Escape
  sintético NO cierra el menú de tarjeta (la tecla real sí). Captura = CSS px × 0,81 (zoom de Chrome en «leo»).
- Sin ver todavía (piden una generación): «NN %», tarjeta terminada, submenú Descargar ▸, selector de Iniciar / ingredientes.

## DOM (26-10) — qué anda por JS y qué pide CLIC REAL
| qué | selector | por JS |
|---|---|---|
| nuevo proyecto (inicio) | botón «Nuevo proyecto» | clic real |
| nombre del proyecto | `input[type=text]` «Texto editable» + Enter | clic real + escribir |
| prompt | `div.ProseMirror[contenteditable=true]` | ✅ `execCommand('insertText')` (y `selectAll` para reemplazar) |
| enviar | `button[aria-label="Iniciar generación"]` (sin `<form>`) | ❌ clic, pointer/mouse sintéticos y `requestSubmit` no andan (isTrusted) → clic real |
| ajustes | `button[aria-label="Activador de ajustes"]` → `[role=radio]` (texto: «image Imagen», «videocam Vídeo», «crop_free Fotogramas», «chrome_extension Ingredientes», «crop_9_16 9:16», «4 s», «x3») | ✅ `.click()` |
| modelo | `button[aria-label="Seleccionar familia de modelos"]` → `[role=menuitem]` | ✅ `.click()` |
| costo del envío | texto «La generación consumirá N puntos» | ✅ leer |
| ingrediente | `button[aria-label="Añadir ingredientes a ventana para peticiones"]` → `[role=listbox]` «Lista de recursos» → `[role=option]` | ❌ opción = clic real; en Vídeo además «Añadir a petición» |
| fotograma inicial (Fotogramas) | botón «Inicio» → mismo selector «Selecciona una imagen de encuadre» → «Añadir a petición» | clic real |
| quitar chip | ✅ 27-10 (DOM real): `flow-image-ingredient-chip > button.chip-container[aria-label=Ingrediente]` › `.hover-icon-overlay` › `mat-icon.hover-icon` con texto «cancel» (16×16 en el centro, **opacity 0 hasta el hover** pero clickeable; NO es `img[alt=cancel]`: read_page lo mostraba «img» por `role=img`) · la imagen = `img.chip-image[alt="Imagen del ingrediente"]` · selector `mat-icon.hover-icon, img[alt=cancel]` | clic real |
| chip de la GRILLA ≠ chip de la caja | ✅ 05-11 (DOM real, «leo», es-419): cada tanda VIEJA de la grilla muestra sus ingredientes en `flow-batch-info › div.below-toolbar › div.ingredients-list › flow-ingredient-chip › flow-image-ingredient-chip`, con `mat-icon.hover-icon` «**add**»: CUALQUIER clic (aun JS) en su `button.chip-container` lo AGREGA a la petición. El de la caja: `flow-prompt-box › … › flow-ingredient-bar.prompt-ingredient-bar › flow-ingredient-chip.reference-ingredient-chip`, ícono «cancel» (clic JS lo quita). `chips()` descarta `no_tocar_css` (`flow-batch-info`) y la cruz sólo vale con texto de `ext.chip_quitar_textos` (["cancel"]) o un `img` | ❌ nunca tocar los de la grilla |
| chequeo 27-10 (proyecto vacío, ajustes cerrados) | existen: prompt, «Iniciar generación», «Activador de ajustes», «Añadir ingredientes…», chip, `img[data-media-id]`, «Marcar como favorito», «Más opciones» · el botón casita tiene `aria-label="Inicio"` pero innerText «home» → `inicio_regex` (lee innerText) NO lo toma; si un día se lee aria-label, choca con el «Inicio» de Fotogramas · banner «Cerrar banner sobre puntos» = el de «pocos puntos» | ✅ leer |
| lista larga | virtual (no están todas en el DOM) → textbox «Buscar recursos» | escribir |
| tarjeta | `img[data-media-id]` (768×1376 imagen) + botones «Marcar como favorito» / «Eliminar favorito» (= ❤ de Leandro), «Reutilizar petición», «Más opciones», título corto en inglés | ✅ leer |
| progreso | texto «NN %» por tarjeta en curso | ✅ leer |
| avisos de tarjeta (04-11, capturas de Leandro → `capturas/2026-11-04-avisos/`) | ver § Avisos de tarjeta abajo | ✅ leer |
| subir archivo | no hay `input[type=file]` ni `showOpenFilePicker` usable → `DragEvent` drop sintético con `File` sobre el centro | ✅ (aparece a los ~10 s) |
### Avisos de tarjeta (04-11, capturas de Leandro; «tal vez me olvide de alguno», «ojo con los idiomas»)
Cada tarjeta fallida = ⚠ + título + cuerpo + botones ↻ (Retry) · reusar · basura. Medido 04-11 contra las listas de la copia
de B (`avisos_leandro.py` en el scratchpad de la sesión; nodo de texto por nodo, como `tiles()`):
| # | título · cuerpo (textual) | hoy |
|---|---|---|
| 1 | «Failed» · «Oops, something went wrong!» | ✅ error (rechazo) |
| 1b | «Queued» (tarjeta en cola, botón ✕) | ❌ sólo «en cola»/«generando» |
| 2/7 | «Failed» · «This generation might violate our policies. Please try a different prompt or send feedback.» · «You have not been charged for this generation.» | ✅ rechazo («our policies») |
| 3 | «Failed» · «Sorry, this video failed to generate.» · «You have not been charged…» | ✅ rechazo (no se reintenta) |
| 4 | «Failed» · «We noticed some unusual activity. Please visit the **Help Center** for more information.» | ✅ FRENO TOTAL (cuenta_pagina) |
| 5 | «Failed» · «You've reached the daily limit for 🍌 Nano Banana Pro generations. Try using a different model.» | ⚠ LÍMITE por reloj (2→10 min, tope 50) = inútil: es DIARIO y por MODELO; no rota de cuenta (0.7.1 rota sólo por saldo) |
| 6 | «Failed» · «This prompt might violate our **policies** about generating prominent people. Please try a different prompt or send feedback.» (cuenta ULTRA, Imagen 4 x4) | ❌ «policies» es un LINK = nodo aparte → «our policies» no casa → cae a «tarjeta rara» a los 8 s = pausa suave |
| 8 | «No se pudo completar la acción» · «Es posible que esta instrucción incumpla nuestras políticas sobre generación de contenido sexual. Prueba con otro o envíanos comentarios.» · «No se te cobró por esta generación.» | ✅ si «políticas» no es link; ❌ si lo es (como en 6) |
- Títulos: en «Failed»; en es «No se pudo completar la acción» (políticas) y «Error» (límite, 27-10). Ningún título está en las listas.
- 0.7.2 (DECIDIDO por Leandro 04-11, reglas «04-11 a/b» en `reglas/BLOQUES-Y-GENERACION.md`; sin implementar): casar contra el texto ENTERO de
  la tarjeta (`textoSuelto`), títulos como marca exacta, «Queued», y 4 clases: políticas = rechazo · fallo pasajero = 10 reintentos (3×30 s,
  2×1 min, 5×3 min) · límite diario de un modelo = otro Nano Banana · actividad inusual y límite general = aviso + 3×30 s + enfriar 5 min ×3 → pausa (nunca rota). (PISADO 28-11: inusual en una tarjeta = reintentar y seguir.)
- Traer un archivo local a la página: `scripts/drive/servir_cors.py <carpeta> --puerto 8765` + `fetch` por `getReader()`; la 1.ª vez Chrome pide «red local» (lo da Leandro).
- ⚠ Imprimir `src` de medios o URLs con query → el MCP bloquea la salida («Cookie/query string data»): imprimir sólo host/ruta corta o el `data-media-id`.
- ⚠ Si la extensión se reconecta, la sesión salta al OTRO perfil → `select_browser` al deviceId de Flow.

## Backend (red) — 26-10 chat 3 (sólo URL y método; los cuerpos no se leyeron)
- Todo el API = **`POST flow.google.com/_/AiSandboxAngularFrontend/data/batchexecute?rpcids=<RPC>`** (RPC «boq» de
  Google, `f.sid`/`bl`/`_reqid` en la query → nunca copiarla entera). Front `boq-labs-ai-sandbox`, build `20261022.12`.
- RPC vistos: **envío = `eb1hJf`** (sale al apretar «Iniciar generación», queda `pending` hasta que el trabajo está
  aceptado; visto en P07 y P11) · **sondeo = `nzlxg` + `jwpduf`** alternados cada pocos segundos mientras hay algo en
  curso · carga del proyecto = `HTrJv LPzVkd Zzl0ze ngNC2 tRARke qJcgMc mrlkwd yBhWQ NfrxTb ve2Lsc DTaVef` · abrir
  una tool = `WuwhI`. (Qué devuelve cada uno: sin medir; haría falta leer el cuerpo — no se hizo.)
- Medios: miniaturas `flow.google.com/asb/<opaco>` (imagen `=s512-rw`) · archivo de imagen
  `flow-content.google/image/<uuid>` · **archivo de video `flow-content.google/video/<uuid>`** (uuid = id del medio;
  las tarjetas de VIDEO no lo exponen en el DOM, sólo aparece al descargar).
- **Descarga (medido)**: «Más opciones» → «Descargar» → submenú `270p GIF animado` · **`720p Tamaño original`** ·
  `1080p Resolución mejorada` · `4K … 50 puntos`. Flujo interno: `batchexecute` → `fetch(flow-content.google/video/<uuid>)`
  → blob → `<a download="<Titulo_con_guiones>_<AAAAMMDDhhmmss>.mp4">.click()` (la hora es la de DESCARGA, no la de
  generación). Los 3 pasos andan por JS `.click()` (no piden clic real).
  - **05-11 (REAL, «leo», lang es, cuenta gratis, video Omni 360p):** el submenú depende de la resolución GENERADA:
    `270p GIF animado` · **`360p Tamaño original`** · `720p Resolución mejorada` **GRIS con botón «Actualizar»** (el plan).
    El original es siempre «Tamaño original» (no «720p»): `ext.descarga_calidad_video_regex` = «tamano original» (720p de
    sustituto), `descarga_excluir_regex` + «actualizar» y la opción deshabilitada nunca es candidata. Al bajar, Flow muestra
    los avisos «Descargando tu vídeo…» y «¡Tu vídeo se ha descargado!» (informativos, no frenan).
  - **22-11 (REAL, Brave, leaaroldan Ultra, es y es-419; HERRAMIENTA, Claude in Chrome en pestaña propia, 0 generaciones):**
    submenú de un video Veo 3.1 - Lite [Lower Priority] 8 s: `270p GIF animado` · `720p Tamaño original` · **`1080p Resolución
    mejorada`** (es-419 **`1080p Reescalado`**) · `4K Resolución mejorada · 50 puntos` (es-419 «4K Reescalado · 50 créditos»).
    Video **Omni 1.2 Flash 12 s**: `1080p Reescalado · 2 créditos` · `4K Reescalado · 60 créditos` → **la 1080p cobra según el
    modelo**. Al pedir la 1080p: snackbar `mat-snack-bar-container › div[aria-live=polite] › flow-snackbar` «Mejorando la
    resolución del vídeo. Este proceso puede tardar varios minutos…» → a los ~42 s `fetch(flow-content.google/video/<uuid>)` →
    blob → `<a download="<Título>_<8 hex>_1080p.mp4">.click()` → «check_circle Se ha completado la mejora de resolución. El vídeo
    se ha descargado. Cerrar». Saldo igual (23.180) = 0 puntos. No agrega tarjetas. Cola Flow 0.7.2.25 baja esa 1080p
    (`ext.descarga_video_preferida_regex`, espera `timeout_descarga_mejorada_s` 270); la que cobra/gris/ausente = pausa.
    ⚠ Al recorrer varias tarjetas por JS, el submenú de la ANTERIOR seguía abierto y se leyó como de la siguiente: cerrar antes.
- **22-11 — lo demás de la interfaz nueva (sólo leído):** composer igual (prompt, «Añadir ingredientes…» / «Agregar
  ingredientes al cuadro de instrucción», «Activador de ajustes» / «Botón de configuración» con resumen «Vídeo · 720p · 8 s
  crop_9_16 x2», «Iniciar generación») + botón nuevo **«Agente de Flow»**. Panel de ajustes igual (radios, «Seleccionar familia
  de modelos», «La generación consumirá 0 puntos»). Menú de modelos: Omni 1.2 Flash · Omni 1.1 Flash · Veo 3.1 - Lite · Fast ·
  Quality · **Veo 3.1 - Lite [Lower Priority]**; Omni 1.1, Fast y Quality con «Dejará de estar disponible el 5 dic»; sin el
  prefijo «volume_up». Menú de tarjeta: + «Denunciar resultado» (es) / «Marcar resultado» (es-419). **Barra lateral fija** de
  232 px (Todo el contenido multimedia · Imágenes · Vídeos · Caracteres · Escenas · Favoritos · Subidas · Biblioteca ·
  Herramientas · Crear herramienta · Papelera · «Ocultar» → riel de 64 px); no tapa las tarjetas. **Lista de recursos del «+»**
  (`cdk-overlay-pane`): «Seleccionar proyecto» · pestañas Todo · Imágenes · Vídeos · Voces · Caracteres · Avatares · Subidas ·
  «Subir archivo multimedia» · «Buscar recursos» · «Ordenar recursos» · `listbox` «Lista de recursos» que **ahora trae VIDEOS**
  («<título> Vídeo» / «<título> Imagen») → `opcionDe` descarta el video en un empate de nombre (0.7.2.25).
- **Bajar con el id de la cola (26-10, anda)**: parchear `HTMLAnchorElement.prototype.click` para poner
  `this.download = window.__nombre` antes del clic original → el archivo cae en `Downloads/` como `<id>__vK.mp4`.
  Programa de cola en la página: tarjeta → menú → Descargar → 720p → esperar al `__dl` → pausa 2-4,5 s. ⚠ En pestaña
  en SEGUNDO PLANO Chrome frena los temporizadores (3 de 23 en 2 min) → dejar la pestaña de Flow al frente.

## Tools compartidas (`flow.google.com/shared/tool/<id>`) — 26-10 chat 3, SÓLO leídas (no se corrieron)
- Qué son: **«herramientas personalizadas» de Flow** = applets hechos con IA por otro usuario («Creador de
  herramientas»: se describen en texto y Flow los compila). Corren en un iframe aislado
  `*.scf.usercontent.goog/flow-applet-runner` (+ `flow-applet-compiler`). Para usarlas: «Probar en un proyecto» →
  elegir proyecto → «Abrir» → quedan en `/project/<p>/tool/<id>` y en la sección «Herramientas» del proyecto.
  Menú: «Hacer remix de herramienta» (copia propia editable) · Fijar · Denunciar. Avisos de Flow: «Esta herramienta
  puede consumir puntos» · «cualquiera con el enlace puede ver y modificar los datos compartidos».
- **Tool 1 `b786d85b…` = «B-Roll Factory»** («Genera B-Rolls cinematográficos a partir de múltiples prompts con vista
  previa de imágenes»). Pide: imágenes por prompt 1/2/3 · modo de referencia **Auto** (la IA decide si el prompt
  necesita el producto; palabras «producto»/«referencia») o **Siempre** (fuerza la imagen en cada generación) · imagen
  del producto · caja de prompts («PRODUCTO» para referenciar) → «Comenzar Producción».
  **Formato real del input (Leandro 26-10, la usó):** bloques separados por un renglón vacío, cada uno
  `Nanobanana Pro: <prompt de imagen>` + `Veo 3.1: <prompt de video>`. Corre: Nano Banana Pro ×3 por bloque → **el que
  Leandro clickea se manda SOLO a Veo 3.1, 4 s ×3** (fotograma inicial). = el mismo flujo del piloto (imagen ×3 → ❤ →
  video Fotogramas 4 s ×3) y el mismo par que ya trae `cola.json` (`prompt_imagen` + `prompt_video`) y el doc de
  producción (NARANJA = Nanobanana · MORADO = Veo) → molde directo para el programa propio. Lo que la tool NO puede:
  Veo Lower Priority (cobra puntos).
- **Tool 2 `4e770ee0…` = «UGC»** («Segmentación de guiones para avatares argentinos estilo Palermo con voseo y prompts
  optimizados»; título interno «Timeline UGC — prompts estructurados para Veo 3.1: mirada fija y acento argento»).
  Pide: imagen de sujeto/avatar · género · edad (deslizador) · Fotogramas/Ingredientes · producto (opcional) · modelo ·
  duración base (8 s) · **guion por párrafos** (un párrafo = una escena) → «Generar Timeline». = nuestra cola de
  a-roll (bloques → prompt `[UGC, …, ARGENTINIAN.]` → Veo) dentro de Flow.
- **Modelos que ofrece la tool 2: Veo 3.1 Fast · Quality · Lite · Omni Flash — NO «Lite [Lower Priority]»**, que es el
  único gratis → con 0 puntos no puede generar video. Por eso «la tool pide créditos»; manejando la página (el piloto)
  sí se usa Lower Priority a 0 puntos.

## Extensión propia (26-10)
Decisión de Leandro 26-10 («1- dale», cola ESTRATEGIA chat 3). Código: `scripts/flow/extension/` (MV3 «Cola Flow»;
README = cómo cargarla y correr 1 pieza) + `scripts/flow/registrar_bajadas.py` (receta en `_RECETAS.md`).
Selectores/textos/tiempos: `selectores.json` § `ext` (COPIA en `extension/selectores.json`).
- **Qué hace:** lee `cola.json` (filtro por pieza; `estado.json` opcional → lo ya bajado/elegido se saltea) y corre
  ítem por ítem DENTRO de la pestaña: b-roll = Nano Banana 2.1 ×3 9:16 (+ `productoMentra` si el prompt nombra
  Mentra/frasco/gotero, + la madre si es derivada) → ❤ de Leandro o número en el panel → Vídeo · Fotogramas «Inicio» ·
  Lite [Lower Priority] · 4 s ×3 → baja las 3 · a-roll = Vídeo · Ingredientes (imagen de `depende_de`) · 8 s ×3 ·
  imagen = ×3 → elección → baja la elegida · `imagen_fija` se saltea. Baja con el id (`<T>/<carpeta>/_variantes/
  <id>__vK.ext`, K sigue después de las que ya hubo) por `downloads.onDeterminingFilename` (cola de nombres en
  `chrome.storage`) y deja `<T>/_flow/extension/<id>.json` (variantes, ❤, horas, puntos, modelos).
- **Técnica:** clics «reales» (Iniciar generación, opción de lista, «Añadir a petición», quitar chip, «Inicio») =
  `chrome.debugger` + `Input.dispatchMouseEvent`, con el centro medido por el content script y **calibrado** con el
  `mousemove` real que llega (si `devicePixelRatio`/zoom desplaza el punto, recalcula la escala antes de apretar);
  el resto por `.click()`; prompt = `execCommand`. Tarjetas nuevas = las que no estaban en la foto previa al envío
  (imagen: `data-media-id`; video: huella de `src`/`poster`, o identidad del elemento) y del mismo lado de la grilla
  que las primeras nuevas (una vieja que entra por scroll no cuenta). Estado en `chrome.storage.local`: si la pestaña
  se recarga, Seguir retoma la fase sin reenviar. Las órdenes del panel van SÓLO a la pestaña que corre.
- **Frena y no reintenta:** costo ≠ 0 o sin texto de costo · iframe de desafío reCAPTCHA visible (el sello chico
  `.grecaptcha-badge` no cuenta) · «actividad inusual/sospechosa», «demuestra que eres»… · un error de generación NUEVO
  (los que ya estaban en tarjetas viejas no) · no arranca en 45 s · 5/15 min sin las 3 · más tarjetas nuevas de las
  pedidas. Sin técnicas anti-detección (sólo pausas configurables = ritmo).
- **Probado (26-10, sin navegador):** `node --check` · JSON · maqueta jsdom del DOM de este mapa (scratchpad
  `maqueta_flow.js`): b-roll + 2 a-roll de punta a punta (ajustes, modelo LP, producto por menú de tarjeta, ❤,
  Fotogramas «Inicio», imagen por la LISTA con clic real, 9 descargas con id, 3 manifiestos), costo 10 → frena antes de
  enviar, error viejo en la grilla → no frena (bug encontrado y corregido). `registrar_bajadas.py`: H29 `--seco` (8
  elegidos intactos) + caso de prueba (fallo → bajado intentos 2, imagen → elegido + copia, destino ocupado no se pisa).
- **SIN PROBAR / dudoso (se confirma en la 1.ª corrida, 1 pieza):** (1) dónde está «consumirá N puntos» (texto suelto,
  tooltip del botón o panel de ajustes: lee los tres) · (2) si «Más opciones» de cada tarjeta está siempre en el DOM
  (si sólo aparece con hover, la tarjeta se arma con el ítem de grilla más cercano) · (3) qué pone «Añadir a la
  petición» en modo Fotogramas: si «Inicio» queda vacío, lo saca y va por la lista · (4) si las opciones de la lista
  traen miniatura con la misma URL base que la tarjeta (si no, elige por título + «favorite»; ambiguo → pide la mano) ·
  (5) si las tarjetas de VIDEO exponen `src`/`poster` (si no, identidad del elemento: no sobrevive a una recarga) ·
  (6) si las nuevas salen arriba o abajo (se detecta solo) · (7) submenú de descarga de IMAGEN («Tamaño original»/1K)
  y su extensión (.png/.jpg: se respeta la que da Flow) · (8) radios con `aria-checked` · (9) el `devicePixelRatio` 0,75
  con CDP (calibración automática) · (10) a-roll con imagen subida a mano: se busca por su nombre de archivo.
- **Riesgos:** términos de Google (no se pueden confirmar; la barra «está depurando» es visible) · Flow cambia la página
  → se arregla `selectores.json` · pestaña en segundo plano = temporizadores lentos (dejarla al frente) · «Preguntar
  dónde guardar» prendido traba las descargas · otra herramienta depurando la misma pestaña (DevTools, Claude in Chrome)
  puede chocar con el clic real.

## Extensión v2 (26-10)
Pedido de Leandro 26-10 (por el coordinador): usarla como las tools «B-Roll Factory» y «UGC» de Flow, pero con Lite
[Lower Priority] (0 puntos). La 1.ª corrida real es H29 c6. Código en `scripts/flow/extension-v2/` (el README explica
cómo cargarla; antes hay que APAGAR la v1). Puente: `scripts/flow/puente_flow.py` (receta en `_RECETAS.md`). La v1
queda como estaba.
- **(27-10, v0.6.1) «Bajar videos» = opción APAGADA por defecto** (Leandro 14:45: «no tiene que descargar los videos, YO los descargo» · «por default»): con las tarjetas de video a la vista el ítem queda HECHO «listo en Flow» (`prog.en_flow` = {n, huellas m:/u: de sus tarjetas, sin URLs}; manifiesto con `en_flow` y `variantes: []`; `registrar_bajadas.py` lo informa y no lo registra); nunca se reenvía. Las imágenes elegidas se siguen bajando. Prendida (panel; el puente sólo con la corrida quieta) = lo de siempre (lo que dice abajo «baja las 3»).
- **Qué cambia respecto de la v1:**
  - Panel con dos apartados, **B-ROLL** y **UGC IA**, donde se pegan bloques.
  - B-ROLL: imagen ×3 → ❤ o número → video Fotogramas «Inicio» · Lite LP · 9:16 · 4 s ×3 [29-11: estándar ×2] (o lo que diga `[6s]`/`[8s]`) → baja las 3. **Imagen por defecto = Nano Banana 2.1** (el «Nanobanana Pro:» del texto pegado es SÓLO la etiqueta del formato, no elige modelo); se cambia en el panel. Producto Auto, Siempre o Nunca.
  - UGC IA: bloques listos + una imagen del sujeto (un nombre en Flow o una foto subida por drop) → video Ingredientes (o Fotogramas) · 8 s ×3.
  - **`cola.json` de una tanda entra SÓLO por el puente** (`puente_flow.py cola H29 --pieza c6`); el panel ya no la carga.
  - **ORDEN (Leandro 26-10, v2d): primero las imágenes de TODOS los ítems** (b-roll + el IMG del que dependen los a-roll; el de más dependientes primero), **después los videos** de lo ya elegido, en orden de cola. Un video sale recién sin imágenes por mandar, generándose ni DUDOSAS (lista, rechazada o con error = terminada). Un DUDOSO (de imagen o de video) frena todo envío nuevo, imágenes y videos, hasta que Leandro lo resuelve en su fila o sus tarjetas se identifican sin ambigüedad (revisor H2: los marcadores «NN %» no dicen su tipo y un dudoso se quedaba con las tarjetas del envío siguiente; los envíos van en serie: con el plan bloqueado el cruce no puede pasar). Una elección tardía entra a la cola de videos sin frenar a nadie; nunca un video de una imagen sin elegir. Vale para la cola de tanda y para B-ROLL/UGC IA del panel.
  - **«Claude elige» (botón del panel, APAGADO por defecto):** apagado, `puente_flow.py elegir` se rechaza («Claude elige: apagado en el panel», en la extensión y 409 en el puente); lo prende o apaga SÓLO Leandro en el panel (el puente nunca, 409). El ❤ en Flow y el número del panel andan siempre. `estado` dice «Claude elige: sí/no».
  - **«A la vez» de 1 a 3 (por defecto 3):** generaciones en vuelo. Las elecciones pendientes no ocupan lugar. 1.ª corrida real: los primeros 2-3 ítems con 1, después subir.
  - Avisos de Chrome: falta la mano, frenó, esperan elección, terminó.
  - Resumen al final.
  - Horas por ítem (envío, listo, elegida, cada bajada, fin) en el manifiesto y en `/estado`. Los minutos por clip salen de `puente_flow.py tiempos`.
- **Frenos, pausas y dudosos** (regla: `reglas/BLOQUES-Y-GENERACION.md` § fallos y avisos de Flow, 26-10; textos detectados: `extension-v2/selectores-v2.json` § `avisos_flow` → `cuenta`, `cuenta_pagina`, `cuenta_sospecha`, `cuenta_benigno`, `fallo`, `error_debil`, `donde_css` · `iframe_cuenta_css`):
  - (28-11: «actividad inusual» en UNA tarjeta ya no es aviso de cuenta → reintentar ese ítem y seguir.) **Aviso de CUENTA** (actividad inusual/sospechosa, verificación/«eres humano», límite de uso o cuota, demasiadas solicitudes/peticiones, créditos insuficientes, cuenta suspendida/restringida… en castellano e inglés; SIEMPRE frases compuestas, nunca raíces sueltas: un contador «Créditos: 120» no frena; con role = `cuenta`, sin role = sólo `cuenta_pagina` en TODO el texto; también shadow roots abiertos, un iframe de Cuentas de Google o `/sorry/` a la vista y la pestaña que vuelve de una página de Google) o costo ≠ 0 (releído en el último vistazo antes del clic) / sin texto de costo → **FRENO DE CUENTA**: ni un clic (el SW vuelve a mirar la página justo antes de apretar) ni una tecla (tampoco Escape) ni texto ni descarga ni manifiesto más; guarda el texto EXACTO de Flow + la hora (`frenoCuenta`), avisa, ícono STOP. Nunca sigue sola, aunque diga «en X horas». **Seguir SÓLO desde el panel**: el `empezar`/`seguir` del puente lo rechazan la extensión y el puente (409). (27-10 v2p) Con un desafío / «actividad inusual» / aviso de cuenta A LA VISTA, aunque el freno todavía no esté anotado, el `empezar`/`seguir` del puente también se rechaza de entrada (lo rechaza la extensión: ✗ «Flow muestra … Sólo Leandro sigue, desde el panel»; mismo criterio que el dudoso). Panel: cartel ROJO fijo arriba (texto de Flow + «Mirá Flow antes de seguir» + Seguir). Un aviso NUEVO con role que suena a cuenta pero ninguna lista conoce (`cuenta_sospecha`, sin `cuenta_benigno` ni contador) = pausa SÓLO PANEL con su texto, no freno total.
  - **Rechazo de UN clip** (su tarjeta dice políticas / «no se pudo generar») → ese ítem queda «rechazado» y la cola SIGUE (`fallo_item: "sigue"`); nunca se reenvía solo. **`rechazos_freno: [3, 5]`** = 3 rechazos dentro de los últimos 5 envíos, **aunque NO sean seguidos** (Leandro chat 7: «a») → pausa SÓLO PANEL (cartel ÁMBAR «3 rechazos de 5»). **Reintentar o saltear un rechazado: SÓLO Leandro, desde el panel** (3 llaves: SW, content/`CF.*` y puente 409; `cargar_*` con reemplazar desde el puente tampoco suelta rechazados ni dudosos).
  - **Falla de página** (un paso que no anda) → error de ESE ítem y la cola sigue; **2 fallos iguales seguidos → pausa suave** (¿cambió Flow?). Error desconocido fuera de una tarjeta (toast/alerta que suena a error = `error_debil`, o ventana modal `[role=alertdialog]`/`aria-modal`), o tarjeta con texto desconocido ≥ `tarjeta_rara_s` → pausa suave que el puente levanta, igual que un error de la lista `fallo` (regla 27-10 13:40; antes H4: sólo panel); 0 envíos mientras dura; un aviso que no suena a error sólo va al registro.
  - **Pausa suave** (botón, `puente_flow.py pausa` o automática): no manda nada nuevo; lo que ya genera se sigue mirando, eligiendo y bajando. **Seguir** retoma. **Tras recargar la pestaña, reiniciar Chrome o cambiar de página de Flow con la corrida viva** queda en pausa (o frenada, si cambió de página) y el puente PUEDE Empezar / Seguir (regla 27-10 13:40; antes H3: sólo panel). No mientras `iniciar()` revisa la corrida, ni con la corrida «viva» en otra pestaña (latido < 90 s: «Ya corre en otra pestaña de Flow»). Sólo panel quedan la pausa que pidió Leandro, una depuración cancelada, «3 rechazos de 5» y el aviso que suena a cuenta. Seguir **nunca reenvía** un envío cuyo clic pudo haber salido (y una bajada a medias no se duplica); si no sabe → **dudoso**.
  - **Dudoso** (el clic salió o pudo salir y no se vieron sus tarjetas: «no arrancó», timeout de generación, recarga en pleno envío) → no se reenvía y **bloquea todo envío nuevo, imágenes y videos** (revisor H2) **hasta que Leandro lo resuelve en el panel** (clic en su fila: 1.º = saltear · 2.º = pendiente → se reenvía, sólo si vio en Flow que no salió nada) **o sus tarjetas llegan y se identifican solas. Nunca por tiempo** (al vencer `timeout_*_s` sólo avisa). Cartel ÁMBAR «Dudoso: B03 · Mirá Flow · tocá su fila»; el puente no lo resuelve (`alternar` de un dudoso → 409).
  - `puente_flow.py estado` los pone ARRIBA de todo: ⛔ FRENO DE CUENTA (texto + hora) · ⏸ PAUSA [SÓLO PANEL] y su motivo · ❓ DUDOSOS (id, tipo, hace N min) · ✗ RECHAZADOS.
- **Atribución tarjeta ↔ envío (el riesgo central):**
  - Antes de cada envío saca una foto de la grilla. Son del envío las tarjetas *en curso* que aparecen después, no estaban en la foto y no cuelgan de otro envío. Una tarjeta ya terminada que aparece no cuenta: es de otro envío que Flow volvió a dibujar.
  - Las sigue por el mismo elemento y al terminar anota su `data-media-id` o la huella del `src`.
  - Si Flow vuelve a dibujar las tarjetas, prueba en este orden:
    1. si hay un único envío de ese tipo sin resolver, se queda con las tarjetas que le faltan;
    2. busca el prompt en la tarjeta (n-gramas propios de ese prompt);
    3. usa «Reutilizar petición» (lee el prompt de la caja; si eso manda algo → frena).
  - Si nada alcanza: **FRENA**, marca los ítems «parado» (atribución dudosa: bajar a mano o tocar para reenviar), avisa y desde ahí sigue de a 1 por tipo.
  - La foto de la imagen subida se manda sólo cuando no hay ninguna imagen en vuelo.
- **Archivos:**
  - **Cola de tanda:** igual que la v1, `<T>/<carpeta>/_variantes/<id>__vK.ext` + `<T>/_flow/extension/<id>.json` con horas, a_la_vez y atribución (`registrar_bajadas.py` lo lee igual), más `<T>/_flow/extension/_corrida-<fecha>.json`.
  - **Lista pegada:** `<carpeta o COLA-FLOW/<fecha>>/<bf|ugc>-NN-<slug>__vK.ext` + `_cola-flow-<fecha>.json`. Su `archivos[]` trae id, tipo y los dos prompts COMPLETOS: con eso se puede mapear cada archivo sin Gemma.
- **Puente** (patrón G-Labs, pero la extensión es la que consulta):
  - 127.0.0.1:8790, sólo stdlib.
  - Clave `X-API-Key` en `~/.cola-flow/clave.txt`, que `/api/emparejar` le da sólo al Origin `chrome-extension://jpmmkaogfmegeifahdeihbokinndjcjl`.
  - Rechaza un Host o un Origin ajenos (contra DNS rebinding).
  - Contrato: POST → 202 `task_id` → `status`/`result`. Una tarea que nadie toma vence a los 120 s. Con freno de cuenta o pausa sólo-panel en la última foto, `empezar`/`seguir` → 409; `alternar` de un dudoso o de un RECHAZADO y `reintentar` con ids rechazados → 409 (2.ª llave: la extensión también los rechaza); con la corrida viva `ajustes` del puente no cambia a_la_vez, pausas, modelos ni producto (piso a las pausas que pone: envío ≥ 4 s, acción ≥ 0,8 s).
  - Al service worker lo despiertan el tick de la pestaña (3 s), el del panel y una alarma cada 30 s.
- **Probado (26-10, sin navegador):**
  - `node --check` de los 4 .js · **`correr_suites.py` = todo en un comando** (cortes 28 · flow 8 · rev_maqueta 8 · puente · panel · revisor v2c 118 en `_pruebas/rev_v2c/`: un escenario por hallazgo H1-H17 de la revisión v2c y de las 3 lentes; ≈ 37 min; receta en `_RECETAS.md`).
  - `prueba_puente.py`: guardias, emparejado, CORS, tareas, vencimiento, chunked, CLI, frenos (estado con freno/sólo-panel/dudoso/rechazado arriba, 409) y apagado. (27-10, v0.4.0) + `/api/archivo` (sin clave 401 · fuera, `..`, junction, otra tanda 403 · no imagen 415 · > 15 MB 413 · bytes exactos 200 · la tanda sólo con su cola) · 409 de `recargar`/`subir` · CLI `subir` y `recargar` contra una extensión falsa (✓ · sin vuelta = 1 · `.js` roto = 2): 115 chequeos.
  - (27-10, v0.4.0) `rev_v2c/maqueta_v2g.js`: 14 escenarios (recargar quieta / corriendo / pausa generando / bajando / freno · producto b-roll / a-roll / espera la imagen en vuelo / no aparece / puente niega / dos nuevas / huella · `subir` manual / tras Frenar). Copia: TODO OK (rev2c 132/132, 2445 s).
  - `prueba_panel.js` (jsdom): qué cartel sale en normal / freno de cuenta / pausa sólo-panel / dudoso, que Seguir y Pausa manden su orden y el botón «Claude elige» (apagado por defecto). Capturas: `muestras_panel.js` → `Downloads/MUESTRA-COLA-FLOW-*.png`.
  - `maqueta_flow_v2.js todos`: los casos con la VERDAD de cada archivo (modos en el encabezado del archivo).
- **SIN PROBAR (se confirma en la 1.ª corrida, H29 c6, con Leandro mirando):**
  1. Las 10 dudas de la v1 (arriba) siguen en pie.
  2. Si Flow acepta un 2.º y un 3.er «Iniciar generación» con otras generaciones en vuelo: si el botón queda habilitado, y si Lower Priority los encola (marcador «en cola») o los rechaza.
  3. Si las 3 tarjetas de un envío aparecen JUNTAS como marcadores «NN %» con un nodo de texto propio, y si conservan el MISMO elemento hasta terminar. Si no lo conservan, la atribución baja a las salidas 1-3 de arriba y después a 1 por tipo.
  4. Si «Reutilizar petición» existe con ese `aria-label`, si sólo llena la caja (¿cambia también los ajustes?) y si NUNCA envía.
  5. Si la tarjeta trae el prompt en `alt`/`aria-label`/`title`, para la atribución por prompt.
  6. Subir la foto por drop sintético en el centro de la página: qué elemento lo acepta, cuánto tarda y con qué nombre o `alt` aparece la tarjeta.
  - **(27-10, v0.4.0) el mismo drop lo usan `puente_flow.py subir` y la subida AUTOMÁTICA del producto** (`content.js` `soltarYEsperar`: `File` del puente → `dragenter`/`dragover`/`drop` en `elementFromPoint(centro)` → la tarjeta de IMAGEN nueva que no estaba antes del drop ni es de un envío nuestro: por su NOMBRE (`alt`/`aria-label` contiene el del archivo) o la ÚNICA nueva; 2+ sin nombre → no adivina, la mano). En la maqueta anda (`_pruebas/rev_v2c/maqueta_v2g.js`, 14 escenarios). **Falta ver en Flow real:** (a) si el drop sobre el centro (con la grilla y el composer) sube o lo ignora; (b) si la tarjeta nueva trae el nombre del archivo en `alt`/`aria-label` (sin nombre, depende de que aparezca UNA sola); (c) si Flow pone la imagen subida SOLA en la petición (el código lo mira: `chips()` subió → la usa, y verifica la huella del chip contra la tarjeta; si no, «Añadir a la petición» por el menú o la lista); (d) si la huella (`src` sin query ni tamaño) del chip y de la tarjeta coinciden para una imagen SUBIDA (en las generadas sí); (e) cuánto tarda (espera 90 s, `subida_espera_s`); (f) que un drop con una imagen nuestra generándose no se cruce (por eso la subida espera a que no quede ninguna).
  - **(27-10, v0.4.0) `puente_flow.py recargar` = `chrome.runtime.reload()` + `chrome.tabs.reload` de las pestañas `flow.google.com/project/*` (+ la de la corrida). Falta ver en Chrome real:** que el service worker nuevo arranque solo tras el reload (en la maqueta arranca al instante; en Chrome lo despertaría `onInstalled` o el tick de la pestaña ya recargada… que no llega sin F5: si no arranca solo, la recarga queda «pedida» y vence a los 120 s) y corra `trasRecarga` (F5 + «hecha» para el puente); que el content script viejo quede huérfano sin hacer nada (MV3 no re-inyecta en pestañas abiertas: por eso el F5); que el panel lateral se cierre y vuelva con el ícono; cuánto tarda en volver (el puente espera 60 s).
  - **(27-10, v0.5.0) Visto en Flow real (corrida H29 c6, chat 10):** 13:14 el TOAST «Has alcanzado tu límite de uso…» (texto suelto, sin `role`) aparece con el clic Y las 3 tarjetas salen igual · 13:44 P02 OK · 13:46 y 13:56 P04 = 3 tarjetas ERROR «Has alcanzado tu límite de uso… No se te ha cobrado por esta generación» con ↻ / reutilizar / papelera (quedan en la grilla para siempre) · un F5 las saca del DOM y vuelven con otro envío · desde 13:46 ninguna IMAGEN pasa (cuota larga de Nano Banana) mientras los VIDEOS (otro modelo) sí → el límite va POR TIPO. 0.5.0: límite = espera creciente (`limite_*` en `selectores-v2.json`), tope → pausa normal; el toast sólo es «tarjeta» dentro de una celda con botones; el dudoso lo resuelve también el puente (`alternar` = saltear · `reintentar` = reenviar si la mirada a demanda dice «no salió nada»). Maqueta: `rev_v2c/maqueta_v2j.js` (17 escenarios).
  7. Qué tan rápido es Lite LP con 3 en vuelo: si de verdad corren en paralelo o el «Lower Priority» los pone en fila (esto define la ganancia real).
  8. Las combinaciones de Lite LP: 6 s/8 s en Fotogramas e Ingredientes con 9:16 ×3.
  9. Los nombres del menú de modelos de imagen («Nano Banana Pro», «Nano Banana 2 Lite»), que pueden traer un costo distinto de 0: si no es 0, frena.
  10. Las notificaciones de Chrome en Windows (el «No molestar» las oculta) y el clic que lleva a la pestaña.
  11. Una pestaña de Flow en segundo plano: Chrome frena los temporizadores, la corrida va más lenta y el puente se entera cada ~30 s.
  12. Que el id fijo por «key» salga igual al cargarla descomprimida, y que Chrome deje al service worker hacer `fetch` a 127.0.0.1:8790 (permiso de host; reglas de red privada).
  13. La v1 y la v2 prendidas juntas: no está soportado (las dos nombran las descargas).
  14. **Avisos de Flow:** los textos REALES (la lista `avisos_flow` es supuesta: el vigía loguea TEXTUAL cada aviso → anotarlo acá) · si salen como toasts o en `aria-live` (`donde_css`) · si un rechazo trae 1 tarjeta de error o 3 · «cuota» puede salir en un diálogo sólo informativo (freno de más: Leandro mira y sigue) · HTTP 429/403 por red NO está implementado (H11: sólo frena si Flow lo muestra en la página; un 429 mudo deja el envío «dudoso»; con «a la vez» 1 el daño se acota) · un aviso en shadow DOM CERRADO o en un iframe ajeno no se ve.
  15. CPU del vigía con `attributes:true` (H10; si molesta, subir el debounce de 400 ms) · `document.referrer` de accounts.google.com / `/sorry/` (Chrome lo recorta entre sitios; el sólo-panel de H3 no depende de eso).
  16. `cuenta_sospecha`/`cuenta_benigno`: qué toast benigno de Flow dispara una pausa sólo-panel de más («más tarde», «sesión», «acceso»…) → copiar los «· aviso de Flow: …» del registro a `avisos_flow.cuenta` (freno total) o a `cuenta_benigno`. Frases cortas heredadas de la base («cuota», «alcanzaste el límite») frenan también ante «límite de caracteres» del prompt (freno de más, del lado seguro; ¿acotarlas? pregunta abierta a Leandro).
