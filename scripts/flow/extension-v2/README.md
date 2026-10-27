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
- **Pausa**: no manda nada nuevo; lo que ya genera termina y se baja. **Seguir**: retoma (nunca reenvía algo que pudo haber salido). Si recargaste Flow, reiniciaste Chrome o Flow cambió de página, la corrida queda en pausa y **Seguir lo tocás vos, en el panel** (mirá Flow antes; Claude no puede). **Frenar**: corta; con una descarga en curso usá **Pausa**, no Frenar.
- Clic en una fila:
  - si está pendiente, la saltea (y otro clic la devuelve);
  - si está lista, parada o con error, la vuelve a pendiente (antes te pide OK);
  - si está **dudosa**, la saltea (te pide OK; un 2.º clic la reenvía).
- Carteles arriba (los resolvés vos, Claude no puede):
  - **ROJO**: Flow avisó algo de la CUENTA (actividad inusual, verificación, límite o cuota, créditos, cuenta suspendida, un iframe de Google a la vista, la pestaña que vuelve de una página de Google, costo distinto de 0). No toca nada más: ni clics, ni teclas (tampoco Escape), ni texto, ni descargas. Mirá Flow y tocá **Seguir** en el cartel.
  - **ÁMBAR «3 rechazos de 5»**: Flow rechazó 3 de los últimos 5 envíos. Mirá Flow y tocá **Seguir**.
  - **ÁMBAR «Dudoso»**: un envío pudo salir y no se vio llegar. Mirá Flow; si no salió nada, tocá su fila. Hasta entonces, un dudoso (de imagen o de video) frena todo envío nuevo: imágenes y videos.
- Un clip que Flow rechaza queda «rechazado» y la cola sigue. Reintentarlo o saltearlo (clic en su fila, **Reintentar fallados**) lo hacés vos en el panel; Claude no puede.
- Se pausa sola si 2 envíos fallan igual (Claude puede seguir) o si aparece un error que no conoce, una ventana de Flow o un aviso que suena a cuenta pero ninguna lista conoce (**sólo vos, desde el panel**): mirá Flow y tocá **Seguir**. Copiá el texto «aviso de Flow: …» del registro a `selectores-v2.json`.
- Durante una corrida no descargues ni generes nada a mano en esa pestaña (se lleva el nombre de la cola), dejá el panel abierto y la pestaña de Flow al frente.
- Frena y nunca adivina si aparecen tarjetas que no sabe de qué envío son.
- Te avisa con una notificación de Chrome y con el ícono: STOP (cuenta) · ! (frenó) · ? (tu mano o elección) · II (pausa).
- «Falta tu mano»: hacé en Flow lo que dice el mensaje y tocá **Seguir** (no Frenar: si frenás, al volver a Empezar la extensión saca lo que pusiste).
- **El producto en un proyecto NUEVO (27-10, v0.4.0):** si el frasco no está en el proyecto, la extensión lo **sube sola** desde `Downloads/AVATARS/productoMentra.png` (el archivo lo da el puente: tiene que estar prendido; se arrastra como «Subir» del UGC), espera la tarjeta nueva, la pone en la petición y verifica que el ingrediente sea esa imagen. Si una imagen de la lista se está generando, espera a que termine (así no confunde las tarjetas). Si algo falla (el archivo no está, la tarjeta no aparece en 90 s, aparecen dos tarjetas nuevas, el ingrediente no calza) te pide la mano como antes: «Poné el producto» = arrastrá ese archivo a la caja del prompt y **Seguir**; «…revisalo» = mirá que el ingrediente sea el frasco y **Seguir**. En la misma corrida no lo vuelve a intentar.
- Al terminar muestra un resumen: listos, con error, esperando elección y minutos.
- En **Avanzado**: el ritmo, el modelo de video, los avisos, reintentar los fallados, vaciar la lista y la clave del puente.

## Puente (Claude la maneja desde la terminal)
1. Prendelo con `python scripts/flow/puente_flow.py prender`: corre sin ventana en 127.0.0.1:8790.
2. La extensión se empareja sola. La clave queda en `~/.cola-flow/clave.txt`, fuera de git.
3. Si el chip del panel dice «puente apagado» con el puente prendido: corré `puente_flow.py clave` y pegá la clave en Avanzado › Clave.
4. La cola.json de una tanda entra SÓLO por acá: `puente_flow.py cola H29 --pieza c6`. `puente_flow.py estado` muestra arriba los frenos, pausas, dudosos y rechazados; con un cartel rojo, «3 rechazos de 5» o una pausa «sólo panel» (recarga, cambio de página, error desconocido), el «seguir» y el «empezar» del puente se rechazan. Con la corrida en marcha, `ajustes` del puente no cambia «a la vez», pausas, modelos ni producto (eso lo cambiás vos en el panel).

5. **Recargar y subir (27-10, v0.4.0; Leandro lo aprobó en el chat 10).** Los dos van SÓLO sin nada en vuelo: ni la corrida corriendo o esperando (tu mano, una elección, un dudoso), ni un envío generándose, ni una subida, ni una descarga pedida o en curso, ni un freno de cuenta. Si hay algo, el puente contesta 409 con el motivo y no hace nada. Una **pausa** sin nada en vuelo sí se puede.
   - `puente_flow.py recargar`: primero chequea que lo del disco cargue (JSON + `node --check`; si no, no recarga). Después la extensión relee sus archivos (`chrome.runtime.reload`) y hace F5 en las pestañas de proyectos de Flow (con freno de cuenta, ninguno). La lista y el avance quedan (viven en el storage). Al volver, **Empezar y Seguir los tocás vos, en el panel**, siempre (el puente se rechaza). La recarga cierra el panel: abrilo con el ícono.
   - `puente_flow.py subir <archivo> [--nombre X]`: sube una imagen al proyecto abierto. Sólo de `Downloads/AVATARS/` o de la carpeta de la tanda de la cola cargada; sólo .png .jpg .webp de hasta 15 MB. Si subís `productoMentra.png`, la próxima corrida lo usa sin subirlo de nuevo.
   - Lo que sigue siendo **sólo tuyo, desde el panel**: Empezar y Seguir tras una recarga, levantar un freno de cuenta, Reintentar y saltear rechazados, resolver un dudoso y prender «Claude elige».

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
- `panel.*`: el panel lateral.
- `selectores.json`: COPIA del vivo `scripts/flow/selectores.json`.
- `selectores-v2.json`: lo que usa sólo la v2.

Pruebas, en `scripts/flow/_pruebas/`:
- **todo en un comando** (≈ 37 min): `python -I -X utf8 correr_suites.py --j 2` (cortes, flow, rev_maqueta, puente, panel y el revisor v2c de `rev_v2c/`)
- `node maqueta_flow_v2.js todos`
- `python -I -X utf8 prueba_puente.py`
- `node prueba_panel.js` (los carteles del panel, en jsdom)
- `node muestras_panel.js` (capturas del panel → `Downloads/MUESTRA-COLA-FLOW-*.png`)
