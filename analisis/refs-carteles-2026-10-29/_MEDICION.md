# MEDICIÓN refs-carteles 29-10 (v17-v23 + i1-i5) · 0 tokens de Claude en la medición

`R = analisis/refs-carteles-2026-10-29/`. Lo medido acá NO se re-verifica con Opus (Leandro 29-10). Cadena reusada:
`analisis/refs-edicion-2026-10-23/_scripts/` (prep_refs · eventos · zoomfondo · fuentes_refs · aperturas · build_timeline ·
tira · capas_tramo · medir_imagenes), parametrizada con `--refs` / `--base` (sin el flag, todo como el 23-10). Receta:
`scripts/_RECETAS-MANUAL.md` § Medir referencias nuevas.

## Videos (`R/refs.json` · `R/index.json`)
| id | origen | lienzo | fps | dur s | idioma |
|---|---|---|---|---|---|
| v17 | 720x1280 | K 1,5 | 25 | 42,3 | es |
| v18 | 720x1280 | K 1,5 | 30 | 30,4 | es |
| v19 | 720x1280 | K 1,5 | 30 | 47,2 | es |
| v20 | **360x640 → copia escalada a 720x1280** (lanczos, `escalado_de` en index) | K 1,5 | 30 | 55,7 | es (0,997) |
| v21 | 720x1280 | K 1,5 | 30 | 47,4 | es |
| v22 | 720x1280 | K 1,5 | 30 | 62,1 | es |
| v23 | 720x1280 | K 1,5 | 30 | 64,2 | es |

## Rutas por video (`R/vNN/`)
- `TIMELINE.md` — habla (Whisper), cortes, cabeza, zoom, textos e inserts con ENTRADA y SALIDA en n.º de cuadro + t
  («c23 0.92s»), y el resumen de cada apertura (tipo · cuadros de entrada/salida). Coordenadas en lienzo 1080x1920.
- `aperturas.json` — por texto, CUADRO A CUADRO en la entrada y la salida: `ocr` (caja leída en ese cuadro o null), `tinta`
  (caja de lo que cambió contra el fondo sin texto), `alfa` (cobertura 0-1), `opac` (intensidad 0-1); `resumen` (tipo CORTE ·
  FUNDIDO · ESCALA · SUBE/BAJA · DESLIZA · SE ARMA, cuadros, rebote) y banderas `fondo_mueve` / `reemplaza` / `otro`.
- `sheets/s00-s03.jpg` (1 cuadro/s, 6x2, con tiempo) · `FUENTES.md` + `fuentes/eNN_*.png` (10 recortes por video, tipografía
  por modelo local) · crudos: `ocr.json` (CADA cuadro), `cuts.json`, `pose.json`, `zoom.json`, `zoom_fondo.json`,
  `eventos.json`, `words.json`.

## TIRA (probada: `v17/tiras/t_0.92-1.24.jpg`, 9 cuadros «c23 0.92s»…, 1,2 s)
```
cd C:/Users/user/Downloads/EdicionClaude
PYTHONUTF8=1 .venv-voz/Scripts/python.exe analisis/refs-edicion-2026-10-23/_scripts/tira.py v17 0.92 1.24 --base analisis/refs-carteles-2026-10-29 --fps 0
```
`--fps 0` = cada cuadro del video, tope 12 por tira (a 30 fps, ventanas ≤ 0,4 s). `--recorte 0.55-0.85` = sólo esa franja,
más grande. Capas de un tramo: `capas_tramo.py v17 3.0 6.0 --base analisis/refs-carteles-2026-10-29`.

## Imágenes (`R/imagenes/`)
`MEDIDAS.md` (tabla por renglón: alto asc/x, ancho, interlineado y hueco / alto, color de letra y por palabra, halo, tipografía
por modelo; cajas: color, padding / alto, radio; alineación) · `iN.json` (todo) · `recortes/iN_rK.png` (renglón recortado).
Ninguna de las 5 está en v17-v23 (mejor parecido 0,40) → medidas en px del recorte y relativas (sin lienzo).

## Tiempos (medidos, 29-10, GPU libre; `--paso 1` = OCR y zoom CADA cuadro)
| paso | tiempo |
|---|---|
| frames (OCR GPU + pose + zoom ORB) | 15 min (v17 75 s · v18 68 · v19 104 · v20 182 · v21 110 · v22 149 · v23 213); OCR solo 12,6 min (0,07 s/cuadro, 10 250 cuadros) |
| eventos | 1,5 min |
| whisper | 45 s |
| zoomfondo `--paso 1` | 6,6 min |
| fuentes_refs | 10 s |
| aperturas | 40 s |
| build_timeline | 50 s |
| medir_imagenes | 17 s |
| **total pared** | **≈ 28 min** (15:20 → 15:48) |
Contra el 23-10 (paso 2, OCR en CPU): v01 tardó 526 s SÓLO de OCR; `--paso 1` en GPU sale más barato que aquel paso 2 en CPU.

## Fallas y límites (lo que NO hay que creerle a ciegas)
1. `build_timeline` se colgaba en v20 (O(n³) al juntar las lecturas de 15 755 renglones OCR) → camino RAPIDO (`--refs`).
2. `alfa`/`opac` se ensucian con subtítulos blancos sobre una persona que se mueve (`fondo_mueve`) o un texto que reemplaza
   a otro en el mismo lugar (`reemplaza`); la apertura se toma como máx. 6 cuadros (`otro` = no encaja en un tipo).
3. OCR: pierde la Ñ y los acentos («TE ENSENO», «rapida»), pega palabras, y con letra pesada + sombra es inestable (en i1 juntó
   3 renglones en una caja → se parte por valles de la proyección de tinta). El texto exacto sale de `words.json` (lo dicho).
4. TIMELINE pesado: 590 KB entre los 7 (v20 152 KB · v23 128 · v22 120 · v21 72 · v19 56 · v17 36 · v18 28),
   con ruido de lecturas de 1 cuadro del OCR por cuadro. Leerlo por tramos (grep del tiempo), no entero.
5. Imágenes: i1 sombra oscura visible NO detectada (halo «—»); i2 «1.5M» color gris #BFC0B4 y sin caja (letra chica sobre
   pastilla); i5 cajas sobre la tarjeta translúcida aproximadas («75% / Exclusividad» con padding der 0,05); el halo «sombra desplazada»
   de i2 «4 Meta Ads» (5 px →(0,+4)) es medido, no confirmado.
6. Tipografía = parecido del modelo local (`fuente_texto.py`); «ZillaSlabHighlight ≈1» = no concluyente. No se usó
   `tipografia_referencia.py`.
