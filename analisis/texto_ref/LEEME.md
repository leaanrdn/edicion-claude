# analizar_texto_referencia (PLAYGROUND) — los 4 ejes del texto de una referencia

Script: `PLAYGROUND/Downloads/EdicionClaude/scripts/analisis/analizar_texto_referencia.py` (nuevo; no toca ningún archivo existente).
Regla que cumple: `reglas/SUBS-CARTELES-OVERLAYS.md` («4 ejes», línea ~539). Plan: `~/.claude/plans/nested-dancing-lake.md` § 4.

## Uso
```
cd C:/Users/user/Downloads/PLAYGROUND/Downloads/EdicionClaude
PYTHONUTF8=1 ./.venv-voz/Scripts/python.exe scripts/analisis/analizar_texto_referencia.py <video_ref> [--out <dir>] [--transcript <json>]
```
(con el python de `.venv-voz`; rutas en formato `C:/...` o relativas, no `/c/...`)

| flag | qué hace |
|---|---|
| `--out` | carpeta de salida (por defecto `<video>_texto_ref/` al lado) |
| `--transcript` | json con `words[{text,start,end}]` (ElevenLabs/Whisper). Sin él se busca en el ref_cache; si no hay → sin ejes 1b/4 contra la voz |
| `--offset s` | resta s a los tiempos de la transcripción (video recortado) |
| `--gpu` | OCR en GPU (default CPU; usar SOLO con el candado de GPU libre) |
| `--rehacer` | ignora el resultado previo / el del ref_cache |
| `--max-eventos N` (60) · `--n-fuentes N` (6) · `--ocr-fps` (2) | topes |
| `--karaoke` | fuerza el karaoke palabra a palabra (auto si la mediana es ≤3 palabras por evento) |
| `--sin-fuente` · `--sin-gruesa` · `--sin-cache` | apaga el modelo de familia · el contraste con `eventos_video` · la lectura/escritura del caché |

Salida: `<out>/texto_ref.json`, `<out>/INFORME-TEXTO-REF.md` (una tabla por eje + resumen + límites), `<out>/recortes/evNN_<t>.png`
(recortes ajustados de la letra, ampliados ×N, para Leandro). `_work/` = OCR y copia ASCII del video.

## Qué REUSA (importado, no copiado)
- `texto_en_video` (OCR RapidOCR a 2 fps, `a_bloques`, `a_tracks`, `analizar`) → eventos de texto y sub/overlays.
- `ref_cache` (`sha`, `buscar`, `STORE`) → si la referencia ya está (idéntica/re-exportada): usa su `ocr_denso.json` y `edit/transcripts/*.json`, y si ya tiene
  `_texto_ref/texto_ref.json` lo copia sin repetir nada. Al terminar guarda `_texto_ref/` en el caché.
- `eventos_video.apertura_elemento` → columna «grueso» (contraste con la medición que ya usa el análisis de referencias).
- `medir_karaoke_ref.roi_auto` + `kbold_transitions_stats.py` (subproceso) → onset de cada palabra vs. el audio, tiempo hasta asentar.
- `fuente_texto` (Storia font-classify ONNX, CPU: `tinta`, `clasificar`, `mascara`, `letra`) → familia sobre la tinta y «tal cual».
- `tipografia_referencia` (`limpio` + `medir`) → color, contorno/sombra corrida y contraste WCAG contra el fondo (necesita un cuadro limpio cercano).
- YuNet (`modelos/face_detection_yunet_2023mar.onnx`, el de `texto_vs_cara_final.py`, CPU): cabeza = caja con pelo +0,10×alto; cuello = 0,30×alto bajo el mentón.

## Qué es NUEVO
- **Curva de entrada y de salida** de cada evento a 30 cuadros/s: opacidad (proyección del cambio contra el cambio final sobre los píxeles de la letra),
  escala (sólo el ALTO de la caja de la letra), dx/dy (anclaje-agnóstico: el menor corrimiento entre borde izq/centro/borde der) → tipo
  (corte · fundido · escala · pop · sube/baja/entra_izq/entra_der · suma_palabras; en la salida sale_abajo/arriba/izq/der), duración en cuadros,
  easing por ajuste (lineal · out_quad · out_cubic · in_quad · in_cubic · in_out_cubic · back_out) con su rmse, flag `reemplaza_texto_previo`.
- Relación con la cabeza (arriba / sobre la cara / sobre el cuello / bajo el cuello / al costado) + holgura + aire a cada lado de la cabeza.
- Sincronía: alineación difusa texto↔palabras (score), entrada−palabra y salida−palabra en ms, cadencia entre cambios, lectura mínima (letras/20, piso 0,5 s).
- Destacadas: palabras en color saturado dentro del texto (aprox. por proporción de caracteres).

## Probado (CPU, sin GPU, clips ≤3 s de R70/G2 recortados en `_pg/_tmp/texto_ref/`)
- `g2_a.mp4` (2,6-5,6 s, texto de cartel con caja): 2 eventos, 8 s; corte seco del chunk (alpha 0→0,99 en 1 cuadro), «cualquiera..» detectada en amarillo, familia del modelo.
- `g2_b.mp4` (22,6-25,6 s, locución con sub): 3 eventos, 3-7 s; entrada «escala» 13 cuadros (s0 0,86) y «fundido+sube+escala» 26 cuadros, sub 78 % de alto,
  `bajo_el_cuello` (holgura 201-253 px), entrada −107…−333 ms antes de la palabra. Salidas en `_pg/_tmp/texto_ref/out_a|out_b/`.
- Límites vistos: en un sub que va sumando palabras o renglones, la «escala» puede ser el renglón que aparece (el JSON lo avisa con `advertencia` / `suma_palabras`);
  `rmse` alto = fondo que se mueve; el OCR sólo ubica el evento (2 fps), la entrada se busca 1 muestra antes; la familia es una sugerencia (varía entre corridas distintas).

## Piloto completo PENDIENTE (con GPU libre, después de las 06:10 y de las mediciones)
Ambas están IDÉNTICAS en el ref_cache (OCR y transcripción ya guardados → no hace falta GPU ni Whisper; el cuello de botella son los cuadros a 30 fps):
1. `C:/Users/user/Downloads/R70/_referencias/G2.mp4` (42 s; sha 1f9c4b46a236fab3, stem G2: cartel de intro + sub caja blanca desde 23 s + placa final)
2. `C:/Users/user/Downloads/R71/_referencias/G12.mp4` (25,7 s; sha ada761add51bc83b, stem G12)

```
PYTHONUTF8=1 ./.venv-voz/Scripts/python.exe scripts/analisis/analizar_texto_referencia.py C:/Users/user/Downloads/R70/_referencias/G2.mp4 --out C:/Users/user/Downloads/PLAYGROUND/_pg/texto_ref/G2
PYTHONUTF8=1 ./.venv-voz/Scripts/python.exe scripts/analisis/analizar_texto_referencia.py C:/Users/user/Downloads/R71/_referencias/G12.mp4 --out C:/Users/user/Downloads/PLAYGROUND/_pg/texto_ref/G12
```
(sin `--gpu` alcanza: OCR del caché; con `--gpu` sólo si hay que re-OCR). Revisar luego: n de eventos medibles, `asentado`, rmse medianos, y comparar contra
`_analisis/_work_sin_gemini/<ref>/eventos.json` (aperturas gruesas) para validar. Enganche a `analizar_referencias.py` (plan § 4): NO hecho (no se editan existentes en el playground sin «pasalo»).
