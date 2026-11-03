# Cola Flow v2 — B-ROLL + UGC IA en Google Flow (Veo 3.1 Lite [Lower Priority], 0 puntos)

Hace lo mismo que la v1 (clic real, frenos, nombres con id) y suma tres cosas: dos apartados donde **pegás bloques**,
**varios envíos a la vez** (de 1 a 3, por defecto 3) y un **puente local** para que Claude la maneje desde la terminal.
⚠ Al 26-10 sólo se probó contra una maqueta. Lo que falta probar está en `scripts/flow/FLOW-MAPA.md` § Extensión v2.
(27-10, v0.4.0) Lo nuevo —`recargar`, `subir` y la subida automática del producto— también se probó sólo contra la maqueta.

## Cargarla (una vez)
1. Andá a `chrome://extensions` y **apagá «Cola Flow» (la v1)** con su interruptor. Si quedan las dos prendidas, se pisan las descargas.
2. Prendé el Modo desarrollador → «Cargar descomprimida» → elegí `scripts/flow/extension-v2/`. El id queda fijo: `jpmmkaogfmegeifahdeihbokinndjcjl`.
3. En la configuración de descargas de Chrome, dejá **apagado** «Preguntar dónde guardar».
4. Prendé el puente: `python scripts/flow/puente_flow.py prender` (ver abajo).
5. Abrí el proyecto de Flow y tocá el ícono de la extensión: el panel se abre al costado.

## B-ROLL
1. Pegá un bloque por párrafo: `Nanobanana Pro: <imagen>` y abajo `Veo 3.1: <video>`.
   - Opcional: `[6s]` o `[8s]` al final del renglón de Veo.
   - Opcional: un renglón suelto arriba del bloque funciona como título.
2. Elegí:
   - **Producto**: Auto pone el frasco cuando el prompt dice Mentra, frasco o gotero.
   - **Imagen**: el modelo de imagen (por defecto Nano Banana 2.1; el «Nanobanana Pro:» del texto es sólo la etiqueta).
   - **Carpeta** (opcional), por ejemplo `H29/ad2`.

   Después tocá **Cargar**.
3. Tocá **Empezar**. Manda hasta 3 a la vez: **primero las imágenes de todos los bloques, después los videos** (nunca espera tu elección para seguir).
4. Cuando salen las 3 imágenes, elegí una: con ❤ en Flow o con el número en el panel (`B01 · 1 2 3`). Si elegís tarde, su video entra a la cola sin frenar a los demás. Nunca sale un video de una imagen sin elegir.
   - **Claude elige** (botón, apagado por defecto): prendido, Claude también puede elegir desde la terminal. Sólo se prende acá.
5. Baja los 3 videos de cada bloque como `<carpeta>/bf-01-<palabras>__v1..3.mp4`.

## UGC IA
1. Pegá los BLOQUES ya armados, nunca el guion crudo. Cada párrafo es un prompt de 8 s. Si traen `Veo 3.1:` adelante, se quita solo.
2. Imagen del sujeto: escribí el nombre que tiene en Flow o tocá **Subir** para una foto (se sube a Flow al arrancar).
   - Para que un bloque use otra imagen: agregale una línea `Imagen: <nombre>`.
   - Un párrafo que dice sólo `Imagen: X` cambia la imagen de todos los bloques que vienen después.
3. Elegí Modo (Ingredientes, o Fotogramas), Producto y Carpeta, y tocá **Cargar**. Si antes cargaste B-ROLL, esto **se suma** y corren juntos.
4. Tocá **Empezar**.
5. Baja los 3 videos de cada bloque como `<carpeta>/ugc-01-<palabras>__v1..3.mp4`.

Si no ponés carpeta, todo va a `Downloads/COLA-FLOW/<AAAA-MM-DD_HHMM>/`. En la carpeta también queda
`_cola-flow-<fecha>.json`, que tiene para cada archivo su prompt COMPLETO, las horas (envío, listo, bajada) y los puntos.

## Mientras corre
- **Bajar videos (27-10, v0.6.1; Leandro: «no tiene que descargar los videos, YO los descargo» · «por default»)**: interruptor del panel, **apagado por defecto**. Apagado: cuando aparecen las tarjetas de video, el ítem queda HECHO «listo en Flow», sin bajar nada (el registro dice «✓ Listo · <id> · 3 videos en Flow — los bajás vos»; la fila y `estado`, «en Flow»); los bajás vos y se reconocen como en la edición (a-roll por la transcripción, b-roll por el título contra el prompt), con las huellas de sus tarjetas que anota la extensión (sin URLs). Nunca se reenvía ni lo toma «Reintentar fallados». Las IMÁGENES elegidas se siguen bajando con el nombre de su bloque. Prendido = como antes: baja los 3 a `<carpeta>/_variantes/<id>__vK.mp4`. Con la corrida en marcha lo cambiás sólo vos, acá; quieta, también Claude (`ajustes --bajar-videos si|no`).
- **Pausa**: no manda nada nuevo; lo que ya genera termina y se baja. **Seguir**: retoma (nunca reenvía algo que pudo haber salido). Si recargaste Flow, reiniciaste Chrome o Flow cambió de página, la corrida queda en pausa y **Seguir lo tocás vos, en el panel** (mirá Flow antes; Claude no puede). **Frenar**: corta; con una descarga en curso usá **Pausa**, no Frenar.
- Clic en una fila:
  - si está pendiente, la saltea (y otro clic la devuelve);
  - si está lista, parada o con error, la vuelve a pendiente (antes te pide OK);
  - si está **dudosa**, la saltea (te pide OK; un 2.º clic la reenvía).
- Carteles arriba:
  - **ROJO** (sólo vos): Flow avisó algo de la CUENTA (desafío de Google: actividad inusual, verificación, reCAPTCHA · créditos, cuenta suspendida, un iframe de Google a la vista, la pestaña que vuelve de una página de Google, costo distinto de 0 o sin texto de costo). No toca nada más: ni clics, ni teclas (tampoco Escape), ni texto, ni descargas. Mirá Flow y tocá **Seguir** en el cartel. Claude nunca resuelve ni esquiva un desafío.
  - **ÁMBAR «3 rechazos de 5»** (sólo vos): Flow rechazó 3 de los últimos 5 envíos. Mirá Flow y tocá **Seguir**.
  - **ÁMBAR «Dudoso»**: un envío pudo salir y no se vio llegar. Mirá Flow; si no salió nada, tocá su fila (1 toque = saltear, 2 = reenviar). Desde 0.5.0 también lo resuelve Claude por el puente (ver abajo). Hasta entonces, un dudoso (de imagen o de video) frena todo envío nuevo: imágenes y videos.
- **«Límite de uso» de Flow (27-10, v0.5.0) = una ESPERA, no un freno.** «Has alcanzado tu límite», cuota, demasiadas solicitudes: no manda NADA nuevo, ni imágenes ni videos (0.6.1: un límite de cualquier tipo frena los dos), espera y reintenta con esperas crecientes (al vencer, UN envío de prueba y nada más hasta que termine; sin aviso nuevo, sigue), y lo dice en el registro y en `estado` («⏳ LÍMITE DE FLOW · IMÁGENES …»). Lo que salió con el límite y no apareció en 1 min vuelve a la cola (nunca se manda dos veces lo que apareció). Las tarjetas «Error · límite… · No se te ha cobrado» no son rechazos: el ítem se reenvía y las tarjetas quedan. Si en ~50 min no se va y no queda otra cosa, pausa normal: Claude la retoma.
- Un clip que Flow rechaza queda «rechazado» y la cola sigue. Reintentarlo o saltearlo (clic en su fila, **Reintentar fallados**) lo hacés vos en el panel; Claude no puede.
- Se pausa sola si 2 envíos fallan igual, si aparece un error que no conoce o una ventana de Flow (Claude puede seguir, 0.5.0: antes lo mira con `estado`), o si aparece un aviso que suena a cuenta pero ninguna lista conoce (**sólo vos, desde el panel**): mirá Flow y tocá **Seguir**. Copiá el texto «aviso de Flow: …» del registro a `selectores-v2.json`.
- Durante una corrida no descargues ni generes nada a mano en esa pestaña (se lleva el nombre de la cola), dejá el panel abierto y la pestaña de Flow al frente.
- Frena y nunca adivina si aparecen tarjetas que no sabe de qué envío son.
- Te avisa con una notificación de Chrome y con el ícono: STOP (cuenta) · ! (frenó) · ? (tu mano o elección) · II (pausa).
- «Falta tu mano»: hacé en Flow lo que dice el mensaje y tocá **Seguir** (no Frenar: si frenás, al volver a Empezar la extensión saca lo que pusiste).
- **El producto en un proyecto NUEVO (27-10, v0.4.0):** si el frasco no está en el proyecto, la extensión lo **sube sola** desde `Downloads/AVATARS/productoMentra.png` (el archivo lo da el puente: tiene que estar prendido; se arrastra como «Subir» del UGC), espera la tarjeta nueva, la pone en la petición y verifica que el ingrediente sea esa imagen. Si una imagen de la lista se está generando, espera a que termine (así no confunde las tarjetas). Si algo falla (el archivo no está, la tarjeta no aparece en 90 s, aparecen dos tarjetas nuevas, el ingrediente no calza) te pide la mano como antes: «Poné el producto» = arrastrá ese archivo a la caja del prompt y **Seguir**; «…revisalo» = mirá que el ingrediente sea el frasco y **Seguir**. En la misma corrida no lo vuelve a intentar.
- Al terminar muestra un resumen: listos, con error, esperando elección y minutos.
- En **Avanzado**: el ritmo, el modelo de video (FIJO, sólo se ve: «Veo 3.1 - Lite [Lower Priority]»), los avisos, reintentar los fallados, vaciar la lista y la clave del puente.

## Puente (Claude la maneja desde la terminal)
1. Prendelo con `python scripts/flow/puente_flow.py prender`: corre sin ventana en 127.0.0.1:8790.
2. La extensión se empareja sola. La clave queda en `~/.cola-flow/clave.txt`, fuera de git.
3. Si el chip del panel dice «puente apagado» con el puente prendido: corré `puente_flow.py clave` y pegá la clave en Avanzado › Clave.
4. La cola.json de una tanda entra SÓLO por acá: `puente_flow.py cola H29 --pieza c6`. `puente_flow.py estado` muestra arriba los frenos, pausas, límites, dudosos y rechazados. **Desde 0.5.0 (Leandro 27-10) la generación la opera Claude:** `empezar`/`seguir`/`reintentar` del puente van también tras una recarga, un cambio de página, un error nuevo o un límite; se rechazan SÓLO con un cartel rojo (desafío, costo) o una pausa «sólo panel» (tu Pausa, «3 rechazos de 5», depuración cancelada, aviso que suena a cuenta). Las imágenes las elegís vos («Claude elige» apagado): lo que digas en el chat Claude lo pasa con `elegir <id> <n> --de-leandro`. Con la corrida en marcha, `ajustes` del puente no cambia «a la vez», pausas, modelos ni producto (eso lo cambiás vos en el panel).

5. **Recargar y subir (27-10, v0.4.0; Leandro lo aprobó en el chat 10).** Los dos van SÓLO sin nada en vuelo: ni la corrida corriendo o esperando (tu mano, una elección, un dudoso), ni un envío generándose, ni una subida, ni una descarga pedida o en curso, ni un freno de cuenta. Si hay algo, el puente contesta 409 con el motivo y no hace nada. Una **pausa** sin nada en vuelo sí se puede.
   - `puente_flow.py recargar`: primero chequea que lo del disco cargue (JSON + `node --check`; si no, no recarga). Después la extensión relee sus archivos (`chrome.runtime.reload`) y hace F5 en las pestañas de proyectos de Flow (con freno de cuenta, ninguno). La lista y el avance quedan (viven en el storage). Al volver, Empezar y Seguir los toca Claude por el puente (0.5.0) o vos en el panel. La recarga cierra el panel: abrilo con el ícono.
   - `puente_flow.py subir <archivo> [--nombre X]`: sube una imagen al proyecto abierto. Sólo de `Downloads/AVATARS/` o de la carpeta de la tanda de la cola cargada; sólo .png .jpg .webp de hasta 15 MB. Si subís `productoMentra.png`, la próxima corrida lo usa sin subirlo de nuevo.
   - Lo que sigue siendo **sólo tuyo, desde el panel**: levantar un freno de cuenta (desafío, costo), Reintentar y saltear rechazados, seguir tras tu Pausa o «3 rechazos de 5» y prender «Claude elige».
6. **Un DUDOSO desde el puente (27-10, v0.5.0).** `puente_flow.py alternar <id>` = **saltear** (tu 1.er toque; el registro dice «Dudoso <id> salteado (Claude, puente)»). `puente_flow.py reintentar <id>` = **reenviar** (tu 2.º toque) SÓLO si la extensión mira Flow en ese momento (la misma lectura del «👁» de la corrida frenada) y dice «no salió nada» (ninguna tarjeta nueva en más de 1 min desde el clic): «Dudoso <id> reenviado (Claude, puente): miré Flow: …». Si dice «no sé» (tarjetas nuevas que no confirmó, menos de 1 min, la pestaña recargada) → ✗ con ese motivo; si sus tarjetas ya aparecieron → las toma y no reenvía. Con un desafío o un costo (anotado o a la vista) ninguno de los dos lo toca. Un salteado que fue dudoso: el 2.º `alternar` del puente se rechaza; se reenvía con `reintentar` (otra vez con la mirada); desde el panel, como siempre.

6. **Control total (27-10, v0.6.0; Leandro: «haz algo para que tengas control total de la extensión y browser»).** Comandos con nombre, nunca código de afuera; sólo pestañas de `https://flow.google.com`.
   - `mirar [--pestana N]`: la pestaña en TEXTO (≤ 60 renglones): tarjetas, avisos, modelo, costo, desafío. No toca nada.
   - `captura [--pestana N]`: JPEG → `Downloads/COLA-FLOW/_capturas/flow-HHMMSS.jpg`.
   - `pestanas` · `f5 [--pestana N | --todas] [--forzar]` · `enfocar N [--forzar]` · `abrir <url> [--forzar]`.
   - Las URLs salen sin query; las de medios (`flow-content.google`), como «[medio]».
   - `estado` avisa si Chrome corre archivos distintos de la carpeta viva (huellas SHA-256).
   - **Modelo de video FIJO: «Veo 3.1 - Lite [Lower Priority]»** (Leandro 27-10: «el estándar es yo elijo, y siempre pero siempre Veo 3.1 Lite [Lower Priority]»). `ajustes --modelo-video <otro>` → rechazo. Si Flow no lo ofrece o no lo confirma: PAUSA sin mandar nada, con «⏸ MODELO: …» en el registro. Nunca otro modelo.
   - Con freno de cuenta: f5, enfocar y abrir NUNCA (ni con --forzar). Mirar, captura y estado siguen.

   Decisiones (27-10, las tomó el coordinador por regla; Leandro las puede cambiar):
   1. F5, enfocar y abrir **sin texto de costo** a la vista → se permiten: no generan nada (la regla del costo es para los ENVÍOS). Con costo > 0 o un desafío a la vista → rechazo.
   2. Una pestaña que **no contesta** (content script viejo, huérfano tras recargar la extensión) → **0.6.1 F3: sobre ella no se actúa** (f5, enfocar y `recargar` se rechazan: podría tener un desafío que no se ve; ni `--forzar` lo saltea): mirala con `captura` o que Leandro la recargue (F5). Las pestañas que no se tocan y no contestan sólo van en una nota (`abrir`). Con algo en vuelo se rechaza, salvo `--forzar`. `recargar` también mira el desafío / costo en pantalla antes del F5.
   3. La **pausa por el modelo** la puede levantar el `seguir` del puente: no cambia de modelo, sólo reintenta Lite [Lower Priority].
   4. `enfocar` con la cola corriendo en otra pestaña de la misma ventana → rechazo, salvo `--forzar`. `abrir` con la cola corriendo → la pestaña nueva se abre ATRÁS.
   5. **Vaciar** queda sólo en el panel (borra la lista y el registro). Para Claude alcanza `cola <T> --reemplazar`.

Con el puente apagado, el panel funciona igual. Los comandos están en `scripts/_RECETAS.md` § puente_flow.py. La
extensión es la que le pregunta al puente (el puente nunca le habla a Chrome). Al service worker lo mantienen
despierto tres cosas: un aviso de la pestaña de Flow cada 3 s, el panel abierto y una alarma cada 30 s.

## Cómo manda varios a la vez sin mezclarlos
- Antes de apretar «Iniciar generación», saca una foto de la grilla. Las tarjetas «NN %» que aparecen después, y que no son de otro envío, son de ese envío. Las sigue (el mismo elemento) hasta que terminan y ahí anota su `data-media-id`.
- Si Flow vuelve a dibujar las tarjetas y se pierde el rastro, prueba en este orden:
  1. si hay un solo envío de ese tipo sin resolver, se queda con las tarjetas nuevas que le faltan;
  2. busca el prompt escrito en la tarjeta;
  3. usa «Reutilizar petición», que pone el prompt en la caja sin enviar.
- Si nada de eso alcanza: **frena, avisa y pide la mano**. Desde ahí sigue de a 1 por tipo.
- Un ítem que espera tu elección NO frena a los demás.

## Archivos
- `manifest.json`: MV3; la «key» fija el id.
- `comun.js`: lee los bloques y carga las listas (lo usan el panel y el puente).
- `background.js`: clic real, nombres de descarga, manifiestos, avisos y puente.
- `content.js`: la corrida, adentro de la pestaña.
- `control.js` (0.6.0): mirar, captura, pestañas, F5, enfocar, abrir y huellas (lo usa `background.js`).
- `mirar.js` (0.6.0): la pestaña en texto, sin tocar nada.
- `panel.*`: el panel lateral.
- `selectores.json`: COPIA del vivo `scripts/flow/selectores.json`.
- `selectores-v2.json`: lo que usa sólo la v2.

Pruebas, en `scripts/flow/_pruebas/`:
- **todo en un comando** (≈ 40 min): `python -I -X utf8 correr_suites.py --j 2` (cortes, flow, rev_maqueta, puente, control, panel y el revisor v2c de `rev_v2c/`)
- `node maqueta_flow_v2.js todos`
- `python -I -X utf8 prueba_puente.py`
- `python -I -X utf8 prueba_control.py` (0.6.0: los comandos de control del puente)
- `node rev_v2c/maqueta_v2l.js todos` (0.6.0: control y modelo fijo con la extensión entera)
- `node rev_v2c/maqueta_v2q.js todos` + `node maqueta_flow_v2.js cola-en-flow` (0.6.1: «bajar videos» apagado por defecto; las pruebas viejas la prenden en su arranque)
- `node prueba_panel.js` (los carteles del panel, en jsdom)
- `node muestras_panel.js` (capturas del panel → `Downloads/MUESTRA-COLA-FLOW-*.png`)
