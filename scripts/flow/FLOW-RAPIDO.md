# Flow RÁPIDO — ritmo, bajada y qué hacer ante cada traba (29-11)

Fuente: 52 sesiones del 22 al 29-11 (H79, H80, CHIARA V2-V5, FORMATOS-13, VIDAL, ARKON, LAUCA, ARA, MAYLEN).
Regla madre: `reglas/BLOQUES-Y-GENERACION.md` § Ritmo de Flow por minuto (29-11). Este archivo = el CÓMO.
Herramienta: `scripts/flow/flow_rapido.js` + `scripts/flow/flow_rapido.py` (Claude in Chrome) · Cola Flow sigue valiendo.

## 1 · Ritmo base (Leandro 29-11)

| qué | cada minuto | cómo |
|---|---|---|
| VIDEO | 1 tanda de **4 prompts distintos** lanzada y generada; la bajada 1080p corre en paralelo (29-11, pisa 3) | los 4 se mandan seguidos, sin esperar que termine el 1.º |
| IMAGEN | 1 tanda de **3 prompts** (aparte de los videos) | ídem; Claude elige la candidata, siempre |

- Meta = **3 clips/min**. Veo 3.1 Lite tarda ~1-1,1 min (medido 28-11).
- ⛔ **La tanda siguiente sale apenas la anterior TERMINÓ DE GENERARSE** (no espera la bajada: la 1080p reescala
  ~45-60 s por clip y corre en paralelo). Leandro 29-11 ~03:00, pisa «la siguiente recién con la anterior BAJADA»
  (~02:00) y «2 tandas superpuestas / ≤ 6-8 en vuelo». `flow_rapido.js` (`puedeEnviar`) y Cola Flow (`CF.ritmoMinuto`)
  lo hacen solos.
- Medido: récord = **2,3 clips/min** (H80 25-11, corredor JS en la página, 66 clips en 29 min). Lo normal de la
  semana fue 0,3-0,8 clips/min: lo que frenó NO fue Flow, fueron las trabas de abajo.
- Un solo generador por proyecto/pestaña (2 agentes o 2 sesiones en la misma cola = «actividad inusual» y colas pisadas).

## 2 · Bajada — la forma más rápida y sin perderse

**Uso (29-11):** `flow_rapido.py mover <cola.json>` en 2.º plano → en Flow: `file_upload` de comun.js + flow_rapido.js + cola →
`eval` → cada minuto un browser_batch 3× (`FR.armar('video')` + `key Return`) + 3× (`FR.armar('imagen')` + `key Return`) →
`FR.estado()`. Receta exacta: `scripts/_RECETAS.md` § flow_rapido. Medido 29-11: 3 videos + 3 imágenes armados y enviados en
19 s; los 3 videos 720x1280 3,92 s en disco con su id a los 57-80 s del 1.er envío; F5 en medio = reconocidos solos.

1. **1080p** (Leandro 29-11 ~03:00, ESTÁNDAR; pisa el 720p del 26-11): Flow la reescala ~45-60 s por clip, por eso la
   bajada corre en paralelo y no frena el envío. Submenú confirmado en vivo 29-11 ([role=menuitem]): «270p GIF animado» ·
   «720p Tamaño original» · **«1080p Reescalado»** (Veo Lite = sin costo) · «4K Reescalado · 50 créditos». Se elige el
   renglón que EMPIEZA con «1080p»; nunca 4K (también dice «Reescalado»). Costo ≠ 0 en la 1080p de un Veo → aviso.
2. **Desde la GRILLA, sin abrir el editor**: tarjeta → «Más opciones» → «Descargar» → renglón que empieza con «1080p».
   Medido 28-11: 11 clips en ~1,5-2 min de un solo script.
3. **El archivo baja ya con el ID** (`<id>.mp4`), nunca con el título de Flow (`Woman_holding_bottle_79a41ddc.mp4`).
   Renombrar por ORDEN de llegada falló (H80: «el renombrado quedó corrido un lugar»); por título, los títulos se
   repiten. La atribución tarjeta → ID se hace al ENVIAR (qué tarjetas nuevas aparecieron tras ese envío, por su texto),
   no al bajar.
4. Se baja **apenas termina** cada clip (no al final de la tanda), con ≥ 2 s entre bajadas.
5. Del lado local, un vigía mueve `Downloads/<id>.mp4` → destino de la cola y lo anota; nada de `ls -t`/`mv` a mano.
6. Clip ajeno sin ID (bajado por Leandro) → `leer_frames.py --pregunta` sobre 1 cuadro o la duración; nunca adivinar.

## 3 · Cada traba → qué se hace (tope 5 min por acción, siempre)

| síntoma | causa medida | acción |
|---|---|---|
| «Hemos detectado actividad inusual» en UNA tarjeta | Flow se recupera solo; el 1.er envío siguiente puede repetirlo | reintentar ESE ítem y seguir (no frena). Freno sólo: desafío/captcha/costo ≠ 0 |
| «…políticas… menores de edad» | persona joven sin edad, aula, uniforme, «casa de sus padres», hombre mayor desconocido al lado | «mujer ADULTA de 24 años», sacar lo escolar/familiar; si persiste, la IMAGEN de arranque es la culpable → regenerar la imagen |
| «…intereses de proveedores de contenido de terceros» | «Pixar», personaje parecido a uno famoso (rosa en el pelo, etc.) | «3D animated feature-film style», «Original character design», cambiar rasgos icónicos |
| «…contenido dañino» con ropa | strapless/bandeau/hourglass/bust juntos | más ropa, sin describir el cuerpo |
| rechazos por plata/contacto | «sacar dinero», «te escribo por privado», «Instagram» | reescribir esa frase (texto del cliente: avisar) |
| «No se pudo generar el audio» | Veo | b-roll: «Soft room ambience, no dialogue.» + ajuste «sin sonido»; a-roll: reintentar |
| tarjeta en 99 % > 5 min | Flow | dar por perdida, reenviar el ítem y seguir |
| DUDOSO «no arrancó en 45 s» | ventana de Flow sin foco / clic que no entró | `puente_flow.py enfocar <pestaña> --forzar` → `reintentar <id> --no-salio` |
| DUDOSO «2 tarjetas que no confirmé» | 3 envíos simultáneos mezclan tarjetas | mirar Flow; si salió, bajar por su texto; si no, `reintentar --no-salio` (nunca dejar la cola frenada) |
| «No encuentro la cruz para sacar el ingrediente» | intermitente (la ✕ sólo aparece con hover); `resize_window` con Cola Flow corriendo | `alternar` UNA vez; nunca `resize_window` con Cola Flow andando |
| «No encuentro "<imagen>"» / la @ no elige | nombre con espacios, subida 2 veces, sin `.jpg` | subir con nombre único sin espacios; mención = título exacto |
| `subir`: «fuera de la lista blanca» | sólo AVATARS, `_entre-cuentas`, la tanda cargada | copiar a la carpeta de la tanda cargada o a `COLA-FLOW/_entre-cuentas/` |
| «Cambió la página de Flow» / «Abrí un proyecto…» | la pestaña quedó en el visor `/edit/` | `pestanas f5` o `abrir` → `seguir` |
| `cola --reemplazar` regenera lo ya bajado | sin `estado.json` o el clip está en `flow/<id>.mp4` | cargar con `--estado`; saltear lo que ya está en disco |
| Ingredientes→video «desaparecen» (MAYLEN 28-11) | no medida | Fotogramas: imagen Nano Banana Pro con refs → video desde esa imagen |
| Fotogramas con «@imagen» → «Iniciar generación» gris | chip no carga tras F5 | pasar a Ingredientes (al revés que arriba: probar el otro modo) |
| texto escrito en el TÍTULO del proyecto | clic fuera de la caja | escribir el prompt por JS en `.ProseMirror`, nunca clic+tipeo |
| `.click()` por JS no envía | Flow pide gesto real en «Iniciar generación» | clic real (computer) en el botón; el resto (prompt, menciones, bajada) por JS |

## 4 · No repetir

- Selectores: la extensión lee `extension-v2/selectores.json`; `scripts/flow/selectores.json` es la copia — cambiar LAS DOS.
- Monitores vencen a los 30 min; `sleep` suelto está bloqueado → `until`/`for` con tope (≤ 5 min).
- Dos sesiones no cargan cola en Cola Flow a la vez (no hay candado): mirar `estado` antes de `cola`.
- Helpers JS que se escriben en una sesión se PIERDEN: lo que sirvió va a `flow_rapido.js`, no a la cola de la tanda.

## 5 · Estándares (Leandro 29-11: «todo es VARIABLE, pero maneja estándares»)

Ritmo, prompts por tanda y configuración se pueden cambiar para una tanda o un video cuando Leandro lo pide (sin
volverlo default). Lo que rige si nadie dice otra cosa:

| qué | estándar | de dónde |
|---|---|---|
| tanda de video | **4 prompts DISTINTOS por minuto**, lanzados juntos (medido 29-11: 2 tandas de 4 = 8 clips en 2,5 min ≈ 3,2 clips/min, 0 errores); ⛔ la siguiente sale apenas la anterior terminó de GENERARSE (la bajada corre en paralelo) | Leandro 29-11 «que ese sea el estándar» (pisa el 3) · 29-11 ~03:00 |
| tanda de imagen | 3 prompts por minuto, aparte de los videos | Leandro 29-11 |
| copias | Veo 3.1 Lite LP (0 créditos): **b-roll ×2 · a-roll ×3** · modelo que COBRA (Omni…): **×1** | Leandro 29-11 (el «x1, no x2» de VIDAL 26-11 fue momentáneo) |
| b-roll | **4 s · Veo 3.1 Lite [Lower Priority] · ×2** | 27-11 · 29-11 |
| modelo de imagen | **Nano Banana 2.1 · «Nivel de pensamiento: Medio»** («Profundidad equilibrada», 0 créditos; radios «Bajo · Medio · Alto», default Alto; sólo aparece con 2.1 — confirmado en vivo 29-11) | Leandro 29-11 (pisa Nano Banana Pro) |
| b-roll que salió mal | se rehace con la corrección de Leandro; en **Omni** si hay créditos (si no, Lite) | Leandro 29-11 |
| a-roll | Veo 3.1 Lite, **Ingredientes** (nunca Fotogramas), 8 s, ×3; avatar de `Downloads/AVATARS` | 15-11 · 23-11 · 29-11 |
| formato | 9:16 | — |
| bajada | **1080p** («1080p Reescalado»; nunca 4K), archivo ya con su ID, apenas termina, en paralelo al envío | 29-11 ~03:00 (pisa 720p 26-11) |
| referencias | mención `@[nombre exacto]`, nunca el «+» ni el nombre entre «…» | 26-11 |
| imagen | Claude elige la candidata, siempre, sin esperar a Leandro | 28-11 |
| prompt de b-roll | cámara DECLARADA (static / handheld) · «Soft room ambience, no dialogue» · «no subtitles, no captions, no text» · sin música de fondo · un plano y una acción | 24-11 · 28-11 |
| persona real (réplica) | sílabas por clip según SU cadencia medida, clip lleno de habla, tono tranquilo | 28-11 |
| tiempos | ninguna acción en Flow > 5 min; mientras baja (1080p), se sigue generando; la tanda nueva espera sólo a que la anterior termine de GENERARSE | 25-11 · 29-11 |
| avisos | «actividad inusual» en una tarjeta = reintentar y seguir; freno sólo desafío/captcha/costo ≠ 0 | 28-11 |
| quién genera | Claude genera TODO (a-roll y b-roll), por cualquiera de las dos vías (Claude in Chrome/`flow_rapido` o Cola Flow); si agiliza, PROPONE «vos hacés el a-roll y yo sigo con el resto» (momentáneo, por proyecto). UNA sola sesión por proyecto de Flow | 24-11 · 29-11 |
| órdenes | atada a un proyecto/momento («este video», «esta vez», H80) = MOMENTÁNEA; sólo «siempre / estándar / de ahora en adelante» = regla | 29-11 |
