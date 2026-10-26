# Cola Flow v2 — B-ROLL + UGC IA en Google Flow (Veo 3.1 Lite [Lower Priority], 0 puntos)

Hace lo mismo que la v1 (clic real, frenos, nombres con id) y suma tres cosas: dos apartados donde **pegás bloques**,
**varios envíos a la vez** (de 1 a 3, por defecto 3) y un **puente local** para que Claude la maneje desde la terminal.
⚠ Al 26-10 sólo se probó contra una maqueta. Lo que falta probar está en `scripts/flow/FLOW-MAPA.md` § Extensión v2.

## Cargarla (una vez)
1. Andá a `chrome://extensions` y **apagá «Cola Flow» (la v1)**. Si quedan las dos prendidas, se pisan las descargas.
2. Prendé el Modo desarrollador → «Cargar descomprimida» → elegí `scripts/flow/extension-v2/`. El id queda fijo: `jpmmkaogfmegeifahdeihbokinndjcjl`.
3. En la configuración de descargas de Chrome, dejá **apagado** «Preguntar dónde guardar».
4. Abrí el proyecto de Flow y tocá el ícono de la extensión: el panel se abre al costado.

## B-ROLL
1. Pegá un bloque por párrafo: `Nanobanana Pro: <imagen>` y abajo `Veo 3.1: <video>`.
   - Opcional: `[6s]` o `[8s]` al final del renglón de Veo.
   - Opcional: un renglón suelto arriba del bloque funciona como título.
2. Elegí:
   - **Producto**: Auto pone el frasco cuando el prompt dice Mentra, frasco o gotero.
   - **Imagen**: el modelo de imagen.
   - **Carpeta** (opcional), por ejemplo `H29/ad2`.

   Después tocá **Cargar**.
3. Tocá **Empezar**. Manda hasta 3 a la vez.
4. Cuando salen las 3 imágenes, elegí una: con ❤ en Flow o con el número en el panel (`B01 · 1 2 3`). Mientras tanto los demás siguen.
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
- Botones **Pausa**, **Seguir** y **Frenar**.
- Clic en una fila:
  - si está pendiente, la saltea (y otro clic la devuelve);
  - si está lista, parada o con error, la vuelve a pendiente (antes te pide OK).
- Frena SOLA y nunca reintenta cuando:
  - el costo no es 0, o no aparece el texto del costo;
  - aparece un desafío de Google o el aviso de «actividad inusual»;
  - Flow muestra un error nuevo;
  - algo tarda de más;
  - aparecen tarjetas que no sabe de qué envío son (nunca adivina).

  Cuando frena, te avisa con una notificación de Chrome.
- «Falta tu mano»: hacé en Flow lo que dice el mensaje y tocá **Seguir**.
- Al terminar muestra un resumen: listos, con error, esperando elección y minutos.
- En **Avanzado** están:
  - la cola.json de una tanda (+ estado.json y la pieza);
  - el ritmo;
  - el modelo de video;
  - los avisos;
  - reintentar los fallados y vaciar la lista;
  - la clave del puente.

## Puente (Claude la maneja desde la terminal)
1. Prendelo con `python scripts/flow/puente_flow.py prender`: corre sin ventana en 127.0.0.1:8790.
2. La extensión se empareja sola. La clave queda en `~/.cola-flow/clave.txt`, fuera de git.
3. Si el chip del panel dice «puente apagado» con el puente prendido: corré `puente_flow.py clave` y pegá la clave en Avanzado › Clave.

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
- `node maqueta_flow_v2.js todos`
- `python -I -X utf8 prueba_puente.py`
