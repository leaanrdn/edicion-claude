# Flow H73 · DESCARGAR POR TARJETA (11-11 ~09:00, Opus lo probó en la pestaña 2)

La vista «Vídeos» ya NO tiene filas con ⬇ «Descargar lote»: es una grilla de miniaturas y **cada clip es una tarjeta suelta** (los ×2 de un a-roll son DOS tarjetas). Se baja **de a un mp4 desde el editor de la tarjeta**. Nada de zips.

## Coordenadas (viewport 1554×784; confirmá con captura la primera vez)
| qué | dónde |
|---|---|
| grilla «Vídeos» (menú lateral) | (58, 135) · orden «Más recientes» (lo nuevo arriba a la izquierda) |
| abrir una tarjeta | clic en su miniatura → editor (URL `/edit/<id>`) |
| **prompt de la tarjeta** | panel derecho, debajo del cuadrito del fotograma: zoom `region [1360, 300, 1554, 560]` scale 0.6. En a-roll se lee el audioline |
| título | arriba a la izquierda (p. ej. «Hand unscrewing cap») |
| **tira de miniaturas** (navegar sin volver a la grilla) | arriba al centro, x ≈ 660–900, y = 23. La actual tiene borde blanco: **la siguiente es la de su derecha** (~20 px). Zoom `region [640, 8, 900, 40]` para verla |
| **⬇ «Descargar contenido multimedia»** | (1326, 23) → menú: 270p GIF · **720p Tamaño original** · 1080p Reescalado · 4K (50 créditos) |
| **720p · Tamaño original** | ≈ (1345, 88): confirmá con zoom `region [1316, 40, 1436, 180]` la primera vez |
| volver a la grilla | (24, 23) |

⛔ **SÓLO «720p · Tamaño original».** Nunca 1080p (reescala), nunca 4K (gasta 50 créditos), nunca GIF. Nunca toques ♥, compartir, 🗑, «Ocultar historial», «Listo», el composer de abajo ni la línea de tiempo.

## Recorrido (uno solo, de lo más nuevo a lo más viejo)
1. Vista «Vídeos» → abrí la PRIMERA tarjeta (arriba a la izquierda).
2. Por cada tarjeta: zoom al prompt (+ título) → ¿es uno de TUS clips pendientes? (comparalo contra `--lista` + `grep`).
   - **Sí** → FRENO (`portapapeles.py tomar pN && … soltar pN`) → ⬇ (1326,23) → «720p» → `ls -t /c/Users/user/Downloads | head -3` hasta que aparezca el mp4 nuevo y no crezca (sin `.crdownload`/`.tmp`) → `mv` al destino → `bitacora_flow.py H73 DESCARGA "<destino relativo a _flow>"`.
   - **No** → siguiente.
3. Siguiente = clic en la miniatura a la derecha de la actual en la tira (o, si la tira se corta, volver a la grilla y abrir la que sigue).
4. **Cuándo parar:** cuando ya bajaste todo lo tuyo, o cuando pasaron ~10 tarjetas seguidas que no son de H73 (son de H72 o anteriores: lo de H73 está todo arriba).
- Juntá en un `browser_batch`: clic «siguiente» + wait 1 + zoom prompt (+ zoom tira cuando haga falta). El ⬇, el «720p» y el `ls` van juntos en otro batch + el `ls`. Vara: ≤2 imágenes por tarjeta.
- Las tarjetas de imagen no están en «Vídeos». Una tarjeta FALLIDA no tiene video: no se baja.

## Destinos (`/c/Users/user/Downloads/H73-LEAN/_flow/bajadas-1111/`)
- **a-roll:** `aroll/ad<N>-b<K>-1.mp4` (la 1.ª tarjeta buena de ese bloque que encontrás) y `aroll/ad<N>-b<K>-2.mp4` (la 2.ª). Si hay una 3.ª buena (reintento), `-3`.
- **b-roll:** `broll/ad<N>-B<K>.mp4`. Si hay dos tarjetas con el mismo prompt, la más nueva (= la primera que encontrás) → `ad<N>-B<K>.mp4`, la otra → `ad<N>-B<K>-2.mp4`.
- Destino ocupado → no lo pises: siguiente sufijo libre y avisá.
- **«No hay audio generado»:** b-roll = BUENO (se baja) · a-roll = falla (sin voz): NO se baja, se anota.
- Movés SÓLO el archivo que bajó tu clic. Nunca `find` sobre Downloads; nunca `MUESTRA*`. No borrás nada.
