# BRIEF — agente que GUARDA el estilo de una referencia (copiar-estilo, 26-11)

Tarea por video: medir → escribir `analisis/estilos/<slug>/FICHA.md` → devolver UNA fila de catálogo. **No se edita
ningún video.** Se copia el ESTILO de edición, nunca el contenido, la marca ni las personas.

## Pasos por video
1. `PYTHONUTF8=1 python scripts/verificar/medir_estilo_ref.py "<url>" <slug>` → correrlo con **run_in_background**
   (puede tardar 5-20 min: espera su turno de GPU) y esperar el aviso. Lee SÓLO `analisis/estilos/<slug>/med/RESUMEN.md`.
   - Sale `NO_VIDEO` (exit 3) → el post no tiene video (tweet de texto/link, carrusel, imagen): NO hay ficha; la fila del
     catálogo dice «sin video — <motivo de una línea>». Siguiente video.
2. Mirar las hojas 1 fps (`med/hoja/hNN.jpg`, grilla 6×5, hNN = s 30·(NN−1)…). Es lo ÚNICO visual obligatorio.
3. Tipografía: por cada clase de texto del RESUMEN, `python scripts/verificar/tipografia_referencia.py
   analisis/estilos/<slug>/ref/ref.mp4 --ocr analisis/estilos/<slug>/med/ocr_crudo.json --palabra "<t>:<texto real>"`
   (t = un segundo donde se ve, texto con tildes; `| tail -3`). Si el resultado no cierra (contraste ≈ 1, texto de
   color sobre caja clara, IoU < 0,6) → recorte nativo con ffmpeg (`-ss t -frames:v 1 -vf crop=...,scale=540:-1`
   a `med/crops/`) y mirarlo. **Tope: 4 recortes por video.** Tiras para animación: `-vf "select='not(mod(n,2))',
   crop=...,scale=270:-1,tile=4x3" -frames:v 1` (⚠ `-frames:v 1`: cuenta mosaicos, no cuadros).
4. Escribir la FICHA copiando la FORMA de los dos ejemplos (leerlos antes del 1.er video):
   `analisis/estilos/xception-vistas-clientes/FICHA.md` y `analisis/estilos/xception-silencio-viral/FICHA.md`.
   Orden: título + «Nombre corto: <NOMBRE EN MAYÚSCULA, 1-2 palabras, que describa la firma>» · CONDICIONES DE USO ·
   «Qué es, en una línea» · 0) TIPOGRAFÍA MILIMÉTRICA (tabla por tipografía: familia candidata + si es «parecida»,
   peso, caja, alto px sobre 1080×1920, ancho %, HEX, caja/fondo, borde/sombra, posición, animación de entrada/salida
   en cuadros) · A) LO MEDIDO (1 texto · 2 cortes y ritmo · 3 b-roll/inserts/overlays · 4 sonido/transiciones/color)
   · B) EL AIRE (adjetivos · FIRMA · nunca · libertad) · Choques con reglas (numerados).
   **Honestidad:** lo que no salió medido = «no medible: <causa>». Nunca inventar un número.
5. CONDICIONES DE USO (las pone el agente, sin preguntar). Vara (Leandro 26-11): **⛔ = sólo lo que IMPIDE el estilo**
   (sin eso la firma no existe o no se puede armar). Lo que la ref hace pero se suple con edición (lugares → zoom
   digital + luz; cámara en mano → temblor; otra canción) = PREFERENCIA con su reemplazo escrito, nunca ⛔. Prueba de
   cada ⛔: «¿qué me bloquea si falta?»; si la respuesta es «nada, se suple con X», no es ⛔. Cubrir: tipo de guión que
   necesita · material (cómo tiene que estar grabado; persona real/avatar/VO sobre b-roll/pantalla) · tono y nicho
   donde NO va · duración · qué choque con reglas pide OK de Leandro · qué se adapta libre.
6. Choques típicos con las reglas de la casa (listar los que apliquen; en la ficha gana la REFERENCIA): sub/eventual con
   caja · sub NO pegado a cabeza+cuello · contraste < 4,5 · luces/light leaks/flash (regla NUNCA LUZ salvo 3 casos) ·
   dos lecturas a la vez (eventual + sub) · cartel > 75 % del ancho · b-roll que cruza fin de frase · plano < 0,3 s.

## Lo que se DEVUELVE (mensaje final, nada más)
- Por video, UNA fila de tabla markdown con este formato EXACTO (6 columnas):
  `| **NOMBRE** | \`<slug>/\` | xception › edicion · <red> <id> (26-11) | <firma en ≤ 25 palabras> | <⛔ resumidas, separadas por ·> | <NO va si…> |`
  (sin video → `| — | \`<slug>/\` | xception › edicion · <red> <id> | sin video — <motivo> | — | — |`)
- Imprevistos (una línea c/u: síntoma → causa → qué hiciste). **No escribir en IMPREVISTOS.md ni en CATALOGO.md**
  (otros agentes escriben a la vez; el coordinador los junta).

## Prohibido
Editar video · tocar archivos fuera de `analisis/estilos/<slug>/` · `fork` · bajar con cookies · leer el código de los
scripts (los flags están acá) · re-medir a mano lo que ya está en el RESUMEN.
