# [TAREA: OTRA · MUESTRAS REFS CARTELES] — brief (29-10, Leandro 17:2x «dame muestras de TODO ESO»)

Leandro quiere VER, con sonido, cada recurso y cada choque que encontraron los analistas de las referencias de carteles.

## Entrada
- **Parte A (ya está):** `analisis/refs-carteles-2026-10-29/_PAR-v17-v20.md` (11 «no los tenemos» · 5 «parecidos» · choques que se repiten · sin resolver) + `v17.md`…`v20.md` (tiempos de cada uno). Videos: `analisis/refs-carteles-2026-10-29/vNN.mp4`.
- **Parte B (cuando el coordinador te escriba «ahora B»):** `_PAR-v21-v22-v23.md` + `v21.md`…`v23.md` + `imagenes.md` (imágenes en `imagenes/`).

## Por cada recurso y cada choque
1. Tramo = el del informe, de −0,5 s a +0,5 s; si queda < 2 s, llevarlo a ~2,5 s centrado. **No mirar cuadros:** los tiempos salen del informe; si el informe no da el tiempo exacto, sacarlo de los timelines de `vNN/` y marcar «aprox.».
2. Cortar con ffmpeg (re-encode; `-ss` antes de `-i`, `-t`) y pasarlo por `preview_con_sonido.py` (VS Code no suena AAC; flags en `scripts/_RECETAS.md`) → `Downloads/_PREVIEW/MUESTRA-REF-<NOMBRE-CORTO>-<vNN>.mp4`. NOMBRE-CORTO = el del informe (TACHADO-ROJO, PLACA-DISCO, SUB-EN-EL-PECHO…).
3. Recurso de una IMAGEN (i1-i5): copiarla como `Downloads/MUESTRA-REF-<NOMBRE>-iN.png` (si el informe da la caja, recortar con margen).
4. Índice `Downloads/MUESTRAS-REFS-CARTELES.md`: una fila por muestra: n.º · nombre corto · qué es (1 renglón, sin jerga) · nuevo / parecido / choque · video y tiempo · link `[MUESTRA-….mp4](_PREVIEW/MUESTRA-….mp4)`. La parte A arriba; la B se agrega abajo.

## Reglas
- RAM: antes del 1.er corte, `python scripts/estado/quien_frena.py` tiene que salir 0 (< 85 %); si sale 1, esperar con un bucle en Bash (cada 60 s, máx 30 min) y reintentar. Si a los 30 min sigue alta, avisar y frenar.
- No rehacer el análisis ni tocar los informes. Nada de commits.
- Devolver ≤ 8 renglones: cuántas muestras, ruta del índice, cuáles quedaron «aprox.» o sin tiempo.
