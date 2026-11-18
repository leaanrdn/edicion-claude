# Brief — extraer RECURSOS VISUALES DE EDICIÓN de la colección «edicion» (XCEPTION)

Leandro guardó estos videos para sacarles **recursos visuales de edición**: arranques (los primeros 0–3 s),
textos dinámicos / eventuales (texto que aparece por un momento, keyword que salta), subtítulos, carteles,
stickers / emojis / íconos, inserts (capturas, imágenes, recortes, video dentro de video), zooms / reencuadres,
transiciones, marcos, barras, flechas, etc. NO interesa el contenido del video (tema, opinión), sólo CÓMO está editado.

Su criterio textual (nota propia): «al analizar uso de subtítulos/texto de un video: curvas y tipos de apertura,
todo tipo de tempos, uso del espacio, tipografías (análisis minucioso, sacar screenshot cerrado)».

## Material (ya preparado, no bajes nada)
- Datos de cada item (n, handle, url, **nota** de Leandro): `edicion/lista.json`. Si el item TIENE nota, esa nota
  dice qué quiso guardar: priorizalo, pero igual anotá los otros recursos que veas.
- Video: `edicion/videos/<NN>_<handle>.mp4`
- Hojas: `edicion/hojas/<NN>_<handle>/A_apertura.jpg` (0–4 s cada 0,25 s) y `B_01.jpg…` (resto, 1 cuadro/s, tiempo en amarillo arriba a la izquierda).
- Para ver una animación de cerca (curva de entrada, por letra/palabra, rebote) sacá cuadros densos vos:
  `ffmpeg -v error -ss <t> -to <t+0.6> -i <video> -vf fps=30,scale=360:-2 <tmp>/%03d.jpg` (y armá tira con PIL si querés).
- **Screenshot cerrado** = recorte ajustado del recurso a resolución original:
  `ffmpeg -v error -ss <t> -i <video> -frames:v 1 -vf "crop=w:h:x:y" edicion/recortes/<NN>_<k>_<tipo>.png`
  Uno por recurso distinto (no por aparición). Mirá el recorte antes de darlo por bueno.
- Python: `python -P` (nunca `-I`). Temporales en tu scratchpad o en `%TEMP%`, nunca en el repo salvo `edicion/fichas` y `edicion/recortes`.

## Qué entregar por video → `edicion/fichas/<NN>_<handle>.md`
Encabezado: url, nota de Leandro (o «sin nota»), duración, formato (talking head, podcast, noticia, screen, etc.) en 1 línea.
Después, UNA entrada por recurso distinto, con este esquema:

```
### R<k> · <TIPO> — <nombre corto descriptivo>
- tipo: ARRANQUE | SUB | TEXTO-DINAMICO | TEXTO-EVENTUAL | CARTEL | STICKER/EMOJI/ICONO | INSERT | ZOOM/REENCUADRE | TRANSICION | MARCO/BARRA/FONDO | OTRO
- cuándo: t=… s (y cada cuánto se repite)
- apertura (curva de entrada): cómo entra — corte seco / fade / pop con rebote / scale desde X% / slide desde … / por palabra / por letra (typewriter) / máscara / blur-in … con duración medida en cuadros (a 30 fps) y si hay overshoot
- salida: cómo se va y cuánto dura en pantalla
- tempo: palabras por bloque, cambio cada ~X s, sincronía con la voz (palabra exacta / adelantado / atrasado), ritmo de cortes alrededor
- espacio: posición (centro del bloque en % del alto y del ancho del cuadro 9:16), ancho máx en % , cuántos renglones (¿usa 2.º renglón?), alineación, relación con la cara/sujeto (tapa / debajo del mentón / sobre la cabeza), margen
- tipografía: familia probable (o clase: grotesca geométrica tipo Montserrat/Poppins, condensada tipo Bebas, serif, manuscrita, sistema TikTok/IG…), peso, MAYÚS/minús, tamaño (alto de la mayúscula en % del alto del cuadro), interletra, color de texto, borde (grosor aprox), sombra, caja/fondo (color, opacidad, radio), resaltado de keyword (color/caja/escala/emoji)
- recorte: edicion/recortes/<archivo>.png
- por qué sirve: 1 línea (qué efecto logra: frena el scroll, guía la vista, refuerza la palabra clave…)
```
Al final de la ficha: `## Lo más robable` — 1-3 viñetas con lo que más vale de este video para un anuncio de Mentra
(UGC 9:16, señoras/señores 40-55, tinnitus). Sé concreto y medido; nada de adjetivos vacíos.

## Qué devolver (mensaje final, corto)
Una tabla: NN · handle · recursos (tipos) · lo más robable (1 línea). Nada más: el detalle queda en las fichas.
