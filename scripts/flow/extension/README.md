# Cola Flow — extensión propia de Chrome (MV3) · 26-10

Corre la cola de generación de una tanda (`Downloads/<T>/_flow/cola.json`) **dentro de la pestaña de Flow que ya
tenés abierta**, con vos mirando. Flujo = el de «B-Roll Factory», pero con **Veo 3.1 - Lite [Lower Priority]**
(0 puntos). Mapa del DOM y del backend: `../FLOW-MAPA.md` (§ Extensión propia: qué falta confirmar).
⚠ **Probada sólo contra una maqueta del DOM medido (jsdom), NO contra Flow real.** La 1.ª corrida es con 1 pieza.

## Cargarla (una vez)
1. Chrome (el perfil de Flow) → `chrome://extensions` → activar **Modo de desarrollador** (arriba a la derecha).
2. **Cargar descomprimida** → elegir la carpeta `C:\Users\user\Downloads\EdicionClaude\scripts\flow\extension`.
3. Fijar el ícono (pieza de rompecabezas → 📌 «Cola Flow»).
4. Chrome › Configuración › Descargas: carpeta = `C:\Users\user\Downloads` y **«Preguntar dónde guardar» APAGADO**
   (si está prendido, cada descarga abre un diálogo y la cola se traba).
5. Recargá la pestaña de Flow (la extensión sólo entra en pestañas abiertas o recargadas después de instalarla).

Cuando corre aparece la barra de Chrome **«"Cola Flow" está depurando este navegador»**: es esperada (así hace los
clics que Flow pide «reales»: Iniciar generación, opciones de la lista, quitar un ingrediente). Si tocás **Cancelar**
en esa barra, la cola frena. Se va sola al terminar o al frenar.

**Si cambia el código o `selectores.json`:** `chrome://extensions` → botón ↻ de «Cola Flow» → **recargar la pestaña de
Flow**. `selectores.json` de esta carpeta es COPIA de `scripts/flow/selectores.json` (el vivo): si se edita el vivo,
se copia acá (`registrar_bajadas.py` avisa si difieren).

## Correr 1 pieza (ej. H29 c2)
1. Abrí el proyecto de Flow de la tanda (`flow.google.com/project/<id>`) con `productoMentra.png` ya en el proyecto
   (y las imágenes de a-roll que no se generan acá, si las hay). **Dejá esa pestaña al frente** (en segundo plano
   Chrome frena los temporizadores).
2. Clic en el ícono → se abre el panel. **Cola** → elegí `Downloads\H29\_flow\cola.json` (podés elegir también
   `estado.json` de la misma carpeta: lo ya bajado/elegido queda «en disco» y se saltea).
3. Pieza: **c2** → **Empezar**.
4. Por cada ítem:
   - **b-roll**: Nano Banana ×3 (9:16; con `productoMentra` de ingrediente si el prompt nombra Mentra/frasco/gotero;
     con la imagen madre si es derivada) → **elegís vos**: ❤ en Flow o el número en el panel (las imágenes nuevas
     tienen un número dorado) → Vídeo · Fotogramas · «Inicio» = esa imagen · Lite [Lower Priority] · 4 s · ×3 → baja
     las 3 a `Downloads\H29\ad2\_variantes\<id>__v1..3.mp4`.
   - **a-roll**: Vídeo · Ingredientes = la imagen de la pieza · Lite [Lower Priority] · 8 s · ×3 → baja las 3.
   - **imagen** (de a-roll): Nano Banana ×3 → elegís → baja la elegida a `_variantes\<id>__v1.png`.
   - Cada ítem deja su manifiesto en `Downloads\H29\_flow\extension\<id>.json`.
5. Al terminar: `python -I scripts/flow/registrar_bajadas.py H29` (anota `estado.json`; ver `scripts/_RECETAS.md`) y
   después `elegir.py` con Python312.

**Panel:** botón principal = **Empezar** / **Pausa** / **Seguir** (según el momento) · **Frenar** · clic en un ítem =
saltearlo, o reiniciarlo si quedó parado/con error (se reenvía) · **Ritmo** = pausa entre acciones y entre envíos
(rango en segundos; espera al azar dentro del rango) y los modelos · **Registro** = lo último que pasó.

## Cuándo frena sola (y NO reintenta)
Costo ≠ 0 puntos o no se ve «La generación consumirá N puntos» · desafío de Google (reCAPTCHA) a la vista ·
«actividad inusual/sospechosa» · un error NUEVO de generación («no se pudo generar»…) · la generación no arranca en
45 s · pasan 5 min (imagen) / 15 min (video) sin las 3 · más tarjetas nuevas de las pedidas · un selector que no
aparece. El panel dice por qué. **Es ritmo, no camuflaje:** no falsea nada ni resuelve desafíos.
Cuando no encuentra cómo poner una imagen (fotograma o ingrediente), **te pide la mano** («Poné … y tocá Seguir»).

## Si se recarga la pestaña
El estado vive en `chrome.storage.local`. Al recargar queda «en pausa»: **Seguir** retoma el ítem desde su fase
(imagen enviada → vuelve a esperar las mismas; elegida → sigue con el video; video enviado → espera y baja lo que
falta). **Nunca reenvía sola.** Si tras recargar no reconoce las tarjetas, frena y te dice que toques el ítem.
