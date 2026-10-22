# Texto de la referencia · G3.mp4

- duración 10.17 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 4 eventos de texto (3 con curva de entrada medible)
- datos reusados del caché: OCR de 822536707318a95f\_analisis\_work_sin_gemini\G3\ocr_denso.json; transcripción G3.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 1, 'corte': 3}
- **easings**: {'n/a (corte)': 3}
- **duración de entrada (cuadros)**: mediana 0 · rango 0-0
- **entrada − inicio de la palabra (ms)**: —
- **relación con la cabeza**: {'arriba_de_la_cabeza': 1, 'SOBRE_LA_CARA': 3}
- **y del centro del texto (%)**: mediana 25.4
- **familia (1.ª opción sobre la tinta)**: {'IBMPlexSansThaiLooped-Regular': 1, 'IBMPlexSansJP-Regular': 1, 'ZenKakuGothicNew-Regular': 1}
- **lectura insuficiente**: 0
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.277, 'h_letra': 0.0338}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | PoV:Zumbidos constantedura | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | sale_abajo+pop | 22 |
| 1 | Por eso siempre viajo con  | 4.007 | corte | 0 | n/a (corte) (None) | 1.0 | 1.005 | -1.0 | 0.0 | seco | fundido_corto | 11 |
| 2 | Ayudan a liberar la presi6 | 4.007 | corte | 0 | n/a (corte) (None) | 1.0 | 1.014 | -3.0 | -1.0 | seco | corte | 0 |
| 3 | Pulsa el boton de mas info | 8.007 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_arriba+escala | 21 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | PoV:Zumbidos constantedura | 0.0 | 3.967 | 3.97 | — |  |  |  |
| 1 | Por eso siempre viajo con  | 4.007 | 7.967 | 3.96 | — |  |  | 4.01 |
| 2 | Ayudan a liberar la presi6 | 4.007 | 7.967 | 3.96 | — |  |  | 0.0 |
| 3 | Pulsa el boton de mas info | 8.007 | 9.967 | 1.96 | — |  |  | 4.0 |


## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | PoV:Zumbidos constante | 27.7 | 82.4 | 67 | 2 | arriba_de_la_cabeza | 107 | 381 | 406 | 710 | 720 |
| 1 | Por eso siempre viajo  | 22.5 | 90.5 | 64 | 2 | SOBRE_LA_CARA | -129 | 325 | 435 | 359 | 774 |
| 2 | Ayudan a liberar la pr | 54.0 | 94.8 | 57 | 2 | SOBRE_LA_CARA | -1 | 325 | 435 | 359 | 774 |
| 3 | Pulsa el boton de mas  | 23.0 | 58.9 | 71 | 2 | SOBRE_LA_CARA | -7 | 529 | 275 | 510 | 822 |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «PoV:Zumbidos constanteduranteelvuelo» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('IBMPlexSansThaiLooped-Regular', 0.411), ('Oxygen-Regular', 0.192), ('IBMPlexSansKR-Regular', 0.054)]`
- familia_tal_cual: `[('TrainOne-Regular', 0.838), ('Tharlon-Regular', 0.036), ('ZenTokyoZoo-Regular', 0.018)]`
- estilo_letra: `clara`
- color_letra: `#FDFBFB`
- trazo_rel_alto_letra: `0.074`
- contorno_oscuro_px: `8`
- contorno_color: `#090708`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#82807C', 'desvio': 48.9}`
- mayusculas: `False`

### #1 · «Por eso siempre viajo con estos parches Tinicalm de floravance» · t=4.4
![1](recortes/ev01_4.40.png)

- familia_tinta: `[('IBMPlexSansJP-Regular', 0.363), ('RedditSans-Light', 0.296), ('FiraSans-Light', 0.067)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.706), ('K2D-Light', 0.071), ('Mohave[wght]', 0.027)]`
- estilo_letra: `clara`
- color_letra: `#FFFDFD`
- trazo_rel_alto_letra: `0.06`
- contorno_oscuro_px: `8`
- contorno_color: `#110F0E`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#786256', 'desvio': 63.3}`
- mayusculas: `False`
- interlinea_rel: `0.89`
- tamano_renglones: `[0.0312, 0.0364]`

### #2 · «Ayudan a liberar la presi6n y calmar elsistemanervioso.» · t=4.4
![2](recortes/ev02_4.40.png)

- familia_tinta: `[('ZenKakuGothicNew-Regular', 0.31), ('HindSiliguri-Light', 0.292), ('RedditSans-Light', 0.059)]`
- familia_tal_cual: `[('K2D-Light', 0.264), ('ZillaSlabHighlight-Regular', 0.177), ('BM-HANNA', 0.133)]`
- estilo_letra: `clara`
- color_letra: `#FEFDFD`
- trazo_rel_alto_letra: `0.066`
- contorno_oscuro_px: `8`
- contorno_color: `#0B0608`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#7D6357', 'desvio': 48.1}`
- mayusculas: `False`
- interlinea_rel: `1.05`
- tamano_renglones: `[0.0323, 0.0292]`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | PoV:Zumbidos constantedura |  | 3.97 | 1.7 | True | — |  |
| 1 | Por eso siempre viajo con  |  | 3.96 | 2.65 | True | — |  |
| 2 | Ayudan a liberar la presi6 |  | 3.96 | 2.3 | True | Ayudan, a, liberar, la | #B8845D |
| 3 | Pulsa el boton de mas info |  | 1.96 | 1.4 | True | — |  |


## Límites

- Sin transcripción: no hay eje 1b/4 contra la voz (pasar --transcript <json con words[{text,start,end}]>).
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
