# Google Flow — todo lo aprendido (mapa VIVO)

> Leandro 26-10: «siempre que uses Google Flow, aprende todo y registralo inclusive DOM, backend».
> Cada sesión que toca Flow suma acá lo NUEVO (con fecha) y corre `registro_flow.py` al cerrar.
> ⛔ Nunca se anotan cookies, tokens, headers de auth ni URLs firmadas: se redactan (`<TOKEN>`).
> Selectores en máquina: `selectores.json` (vivo, fuera de `_DESACTIVADO-08-10/`).

## Cuenta y costos (26-10, perfil Flow `de6a0a28-…`, «Suscripción de Google»)
- Saldo: **0 puntos** (aviso «Te quedan pocos puntos»; se renuevan cada mes).
- Imagen: Nano Banana Pro · Nano Banana 2 Lite · Nano Banana 2.1 → **0 puntos** los tres (×1-×4; 16:9 · 4:3 · 1:1 · 3:4 · 9:16).
- Video (por envío ×2, 8 s): Omni 1.1 Flash 24 · Veo 3.1 Lite 10 · Fast 20 · Quality 200 · **Veo 3.1 Lite [Lower Priority] 0**.
  Opciones de video: Fotogramas / Ingredientes · 16:9 / 9:16 · 4-6-8 s (Omni: 10 s y 360p/720p) · ×1-×4. Sale 720×1280.
- Tiempos medidos: imagen ×3 ≈ 1-1,5 min por prompt · a-roll Lite LP ×3 al 36 % a los 42 s (Lower Priority no hizo esperar).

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
| quitar chip | img «cancel» dentro del chip «Ingrediente de imagen» | clic real |
| lista larga | virtual (no están todas en el DOM) → textbox «Buscar recursos» | escribir |
| tarjeta | `img[data-media-id]` (768×1376 imagen) + botones «Marcar como favorito» / «Eliminar favorito» (= ❤ de Leandro), «Reutilizar petición», «Más opciones», título corto en inglés | ✅ leer |
| progreso | texto «NN %» por tarjeta en curso | ✅ leer |
| subir archivo | no hay `input[type=file]` ni `showOpenFilePicker` usable → `DragEvent` drop sintético con `File` sobre el centro | ✅ (aparece a los ~10 s) |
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
- **Qué cambia respecto de la v1:**
  - Panel con dos apartados, **B-ROLL** y **UGC IA**, donde se pegan bloques.
  - B-ROLL: imagen ×3 → ❤ o número → video Fotogramas «Inicio» · Lite LP · 9:16 · 4 s ×3 (o lo que diga `[6s]`/`[8s]`) → baja las 3. El modelo de imagen se elige y el producto puede ir Auto, Siempre o Nunca.
  - UGC IA: bloques listos + una imagen del sujeto (un nombre en Flow o una foto subida por drop) → video Ingredientes (o Fotogramas) · 8 s ×3.
  - La cola.json de una tanda pasa a «Avanzado» o al puente.
  - **«A la vez» de 1 a 3 (por defecto 3):** es la cantidad de generaciones en vuelo. Las elecciones pendientes no ocupan lugar, y un ítem que espera ❤ no frena a los que no dependen de él.
  - Avisos de Chrome: falta la mano, frenó, esperan elección, terminó.
  - Resumen al final.
  - Horas por ítem (envío, listo, elegida, cada bajada, fin) en el manifiesto y en `/estado`. Los minutos por clip salen de `puente_flow.py tiempos`.
- **Atribución tarjeta ↔ envío (el riesgo central):**
  - Antes de cada envío saca una foto de la grilla. Son del envío las tarjetas *en curso* que aparecen después, no estaban en la foto y no cuelgan de otro envío. Una tarjeta ya terminada que aparece no cuenta: es de otro envío que Flow volvió a dibujar.
  - Las sigue por el mismo elemento y al terminar anota su `data-media-id` o la huella del `src`.
  - Si Flow vuelve a dibujar las tarjetas, prueba en este orden:
    1. si hay un único envío de ese tipo sin resolver, se queda con las tarjetas que le faltan;
    2. busca el prompt en la tarjeta (n-gramas propios de ese prompt);
    3. usa «Reutilizar petición» (lee el prompt de la caja; si eso manda algo → frena).
  - Si nada alcanza: **FRENA**, marca los ítems «dudoso», avisa y desde ahí sigue de a 1 por tipo.
  - La foto de la imagen subida se manda sólo cuando no hay ninguna imagen en vuelo.
- **Archivos:**
  - **Cola de tanda:** igual que la v1, `<T>/<carpeta>/_variantes/<id>__vK.ext` + `<T>/_flow/extension/<id>.json` con horas, a_la_vez y atribución (`registrar_bajadas.py` lo lee igual), más `<T>/_flow/extension/_corrida-<fecha>.json`.
  - **Lista pegada:** `<carpeta o COLA-FLOW/<fecha>>/<bf|ugc>-NN-<slug>__vK.ext` + `_cola-flow-<fecha>.json`. Su `archivos[]` trae id, tipo y los dos prompts COMPLETOS: con eso se puede mapear cada archivo sin Gemma.
- **Puente** (patrón G-Labs, pero la extensión es la que consulta):
  - 127.0.0.1:8790, sólo stdlib.
  - Clave `X-API-Key` en `~/.cola-flow/clave.txt`, que `/api/emparejar` le da sólo al Origin `chrome-extension://jpmmkaogfmegeifahdeihbokinndjcjl`.
  - Rechaza un Host o un Origin ajenos (contra DNS rebinding).
  - Contrato: POST → 202 `task_id` → `status`/`result`. Una tarea que nadie toma vence a los 120 s.
  - Al service worker lo despiertan el tick de la pestaña (3 s), el del panel y una alarma cada 30 s.
- **Probado (26-10, sin navegador):**
  - `node --check` de los 4 .js.
  - `prueba_puente.py`: guardias, emparejado, CORS, tareas, vencimiento, chunked, CLI y apagado.
  - `maqueta_flow_v2.js todos`: 8 casos con la VERDAD de cada archivo. El detalle está en el informe del 26-10.
- **SIN PROBAR (se confirma en la 1.ª corrida, H29 c6, con Leandro mirando):**
  1. Las 10 dudas de la v1 (arriba) siguen en pie.
  2. Si Flow acepta un 2.º y un 3.er «Iniciar generación» con otras generaciones en vuelo: si el botón queda habilitado, y si Lower Priority los encola (marcador «en cola») o los rechaza.
  3. Si las 3 tarjetas de un envío aparecen JUNTAS como marcadores «NN %» con un nodo de texto propio, y si conservan el MISMO elemento hasta terminar. Si no lo conservan, la atribución baja a las salidas 1-3 de arriba y después a 1 por tipo.
  4. Si «Reutilizar petición» existe con ese `aria-label`, si sólo llena la caja (¿cambia también los ajustes?) y si NUNCA envía.
  5. Si la tarjeta trae el prompt en `alt`/`aria-label`/`title`, para la atribución por prompt.
  6. Subir la foto por drop sintético en el centro de la página: qué elemento lo acepta, cuánto tarda y con qué nombre o `alt` aparece la tarjeta.
  7. Qué tan rápido es Lite LP con 3 en vuelo: si de verdad corren en paralelo o el «Lower Priority» los pone en fila (esto define la ganancia real).
  8. Las combinaciones de Lite LP: 6 s/8 s en Fotogramas e Ingredientes con 9:16 ×3.
  9. Los nombres del menú de modelos de imagen («Nano Banana Pro», «Nano Banana 2 Lite»), que pueden traer un costo distinto de 0: si no es 0, frena.
  10. Las notificaciones de Chrome en Windows (el «No molestar» las oculta) y el clic que lleva a la pestaña.
  11. Una pestaña de Flow en segundo plano: Chrome frena los temporizadores, la corrida va más lenta y el puente se entera cada ~30 s.
  12. Que el id fijo por «key» salga igual al cargarla descomprimida, y que Chrome deje al service worker hacer `fetch` a 127.0.0.1:8790 (permiso de host; reglas de red privada).
  13. La v1 y la v2 prendidas juntas: no está soportado (las dos nombran las descargas).
