# Sistema de revisión de b-roll — especificación para armar (2026-09-24)

> Decidido con Leandro en la sesión de R64-c4. **Objetivo:** que elegir y controlar b-roll no dependa de que
> Claude mire hojas de cuadros (~45–60k tokens por pieza en c4, 3 rondas de corrección). Meta: primera entrega
> ~45–50 min, 0–1 ronda, ~20–25k tokens. Se arma en una SESIÓN NUEVA leyendo este archivo.

## Reparto (qué hace cada capa)
1. **Local sobre TODO el banco** (gratis, sin tope, reproducible) → índice `BANCO CLIPS MENTRA LABS/_INDICE_LOCAL.json`.
2. **VLM con VIDEO sólo sobre la lista corta** — Gemma 4 26B (banco, gratis) / Flash 3.5 (b-roll de cada pieza).
   ⛔ Flash revisa SÓLO b-roll: nunca los bloques a-roll con audioline (Leandro).
3. **Claude** mira una sola hoja final. El gusto es de Leandro.

## Lo que ya existe (no rehacer)
- `scripts/verificar/retencion_plano.py` — ocupación, acción (flujo sin cámara), arranque, **avance/tensión**, color (viveza, ΔE, luma). Calibración en `calibracion-r64-c4.json`.
- `scripts/verificar/leer_frames.py` — Gemini sobre cuadros (hechos). `scripts/banco/indexar_gemini.py` — Gemini/Gemma sobre el clip ENTERO como video, retoma solo, saca el audio (Gemma lo rechaza), frena con cuota agotada. Clave `~/.gemini_key`, `truststore` en Windows.
- `scripts/verificar/banco_libre.py --tanda <T>` — libre contra ledger (con prefijos `X__`) + tanda en curso.
- `scripts/banco/publicar.py <TANDA>` — copiar al banco + asentar ledger + indexar.

## ✅ CONSTRUIDO 2026-09-24: `scripts/banco/indexar_local.py` (ver su docstring)
Guarda CLIP POR CLIP (`BANCO/_INDICE_LOCAL/<modulo>.jsonl`, flush+fsync) y retoma solo: se puede
apagar la máquina en cualquier momento. Orden módulo por módulo: meta → retencion → ocr → pose → siglip → cara.
`--estado` para ver avance · `--consolidar` arma `_INDICE_LOCAL.json` · `--validar` corre la tabla de abajo.
**Validación (24-09), resultado por caso:**
| caso | resultado |
|---|---|
| noche por lámpara | SigLIP `noche` 0,63 vs 0,47 cama · ≤0,28 de día → **aviso ≥0,55, no veredicto** (señal débil) |
| «LOUD» | ✅ OCR 0,98 |
| «Noviembre 2024» | ✅ OCR («Noviembre2024») + mucha basura del calendario: `tiene_texto` sí sirve, la lista se lee con criterio |
| señora TV | ✅ retención 0,053 (<0,10) · pose quieto 3,5 de 4 s · color vivo 29 |
| sentada en la cama | ✅ retención 0,065 · pose quieto 4,6 s |
| niebla | ✅ avance 23,7 %/s → tensión · SigLIP `cerebro` 0,94 |
| cajones | ✅ retención 1,07 · pose quieto 0,1 s |
| push-in | ✅ retención 0,46 |
| mira a cámara / habla (control: hook de Alejo) | ✅ habla sí, mira 0,89 · la que tose: no/0,0 |
Umbral pose = **0,10 altos/s** (calibrado: quietos ≤0,078 · acción 0,15-0,6). SigLIP `texto` NO sirve (0,86 en un clip sin
texto) → el texto lo dice el OCR. Pendiente: **ArcFace** (insightface no instala en Windows sin compilador).
⚠ Con 2 GB de RAM libre, 8 procesos reventaron onnxruntime: default 3 procesos × 2 hilos.

## (spec original) A construir: `scripts/banco/indexar_local.py`
| módulo | herramienta | qué responde |
|---|---|---|
| SigLIP (transformers, CPU) | embedding por cuadro (3–5 por clip) | **búsqueda por frase**, noche/exterior/estilo/frasco/elementos prohibidos (zero-shot), **duplicados** (distancia entre clips), revelación (cambio de sentido inicio→fin) |
| OCR (RapidOCR) | cuadros | texto quemado + qué dice |
| pose/manos (YOLO-pose, ya instalado) | serie de keypoints | **¿pasa algo? con desplazamiento ABSOLUTO** (px/s de manos y cabeza) → tiempo muerto, mejor ventana. ⛔ No usar umbral relativo al clip (falló: marcó el viaje al vaso como «muerto») |
| mediapipe FaceMesh | boca y cabeza | boca que se mueve como hablando · mira a cámara |
| insightface (ArcFace) | huella de cara | misma persona entre clips · género/edad |
| saliencia (contraste + ΔE sujeto/fondo) | máscara u2netp | **claridad** del punto focal (≠ ocupación) |
| ffmpeg scene | — | cortes internos |
| marca ✦ | máscara de `quitar_marca_gemini` | marca de agua |
| + `retencion_plano` | — | color, avance, ocupación |

## Validación OBLIGATORIA antes de confiar (casos con respuesta conocida)
| caso | clip | respuesta correcta |
|---|---|---|
| noche por lámpara | `insomnio/ugc/adulto-mayor__Woman_waking_up_coughing_202606031517 (2).mp4` | noche |
| texto quemado | `pitido/3d/NEW24_3d_digital_represent_1783833364200.mp4` | «LOUD» (⚠ `hoja_escasos.py` dice que no tiene texto: corregir esa nota) |
| texto quemado | `otros/varios/adulto__Man_tapping_calendar_square_202608260818_2.mp4` | «Noviembre 2024» |
| quieto + apagado | `pitido/ugc/adulto-mayor__Señora_mayor_mirando_televisión_202607142037.mp4` (0–1,6 s) | foco CLARO, acción casi nula, color apagado → castigado por color+duración |
| no pasa nada | `insomnio/ugc/Woman_sitting_on_bed_202608012043.mp4` (0,5–2,9 s) | nada pasa (Leandro: aburrida) |
| tensión | `niebla-fatiga/3d/Mental_fog_digital_representation_202606041927 (1).mp4` | foco difuso PERO avance → retiene |
| acción | `aislamiento/ugc/Woman_searching_in_drawers_202606031853.mp4` | pasa algo |
| foco+acción | `niebla-fatiga/3d/slow_push-in_on_the__1783886922936.mp4` (4,0–6,6) | pasa algo (rechazada por OTRO motivo) |
Si un módulo falla en su caso, se corrige o se descarta — no se mueve el umbral hasta que dé (memoria `gate-que-no-converge`).

## Criterios de Leandro que el sistema tiene que respetar (24-09)
- Ningún plano > 3 s; y lo quieto/apagado aguanta MENOS (duración según estímulo).
- Retiene por **foco + acción** o por **tensión → revelación**. Una vez captado el foco, «tiene que pasar algo, aunque sea mínimo».
- Pedir el motivo en una palabra de cada plano que saque → `calibracion-*.json`.

## Estado del banco al escribir esto
- **Análisis por clip: casi nada.** `_QUE-HAY-EN-CADA-CLIP.md` describe CARPETAS, no clips. `_INDICE_GEMINI.json` tiene 4 de 716.
- Ledger: R64 completa asentada (7 piezas) → **119 libres de 734**. R55–R63 siguen sin asentar.

## Pendientes relacionados
- El ledger no tiene asentado nada de R55–R63.
- c7 repite `NEW21` y `NEURONAS…NEW03`, ya usados en tandas viejas.
- Gemini 3.5 Flash gratis: ~30 pedidos por día. Gemma 4 gratis: lento y a veces 503/500.
