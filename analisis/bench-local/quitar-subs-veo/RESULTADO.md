# Quitar subtítulos INVENTADOS de clips Veo — prueba 23-10 (OCR + ProPainter)

**Qué es:** RapidOCR arma la máscara del subtítulo en cada cuadro → ProPainter (sczhou, gratis, local, GPU) rellena SÓLO
la franja del texto a resolución nativa → se pega con borde suave y el audio original. Es lo mismo que hace
`video-subtitle-remover` por dentro, sin PaddlePaddle.

**Dónde:** repo `.venv-inpaint/ProPainter` (pesos en `weights/`) · corre con `.venv-bench` (torch 2.6 cu124) ·
OCR con `.venv-voz` · scripts acá (`quitar_subs.py <clip> <salida>`). No es default de nada.

## Medido (2 clips 720×1280, 8 s, 192 cuadros)
| clip | subtítulo | OCR después | etiqueta del frasco | textura franja (vs sin sub) | tiempo |
|---|---|---|---|---|---|
| R74-H16 ad3 (mujer, mesa de madera) | «Lo a ugerdenttino qas tofiecta ioo.» 16/48 | 0/48 | 48 → 48 (intacta) | ×0,67 | 353 s (OCR 209 + PP 133, máquina cargada; 1.ª vuelta 50 + 39) |
| R68 ad6 (hombre, guardapolvo) | «via eguivocda» 14/48 | 0/48 | — | ×0,46 | 146 s (OCR 57 + PP 58) |

Gemma a ciegas (6 rellenados + 2 controles, nombres neutros): «no hay parche» en los 8. Claude miró 1 cuadro por clip:
guardapolvo impecable (reconstruye botonera y pliegues); madera sin letras, veta continua, la franja apenas más suave.

## Trampas (cada una costó una vuelta)
1. **Etiquetas del frasco = texto centrado abajo**: sin filtro de ANCHO la máscara borraba las etiquetas. Subtítulo =
   renglón ≥ 25 % del ancho (etiquetas ≤ 14 %); palabra suelta sólo a la altura de un renglón ancho.
2. **Franja única de todos los textos = 680 px** → ProPainter no entra en 8 GB (7,6 GB y a paso de tortuga). Cada grupo
   de renglones va en su propia franja, de a una; grupos de < 8 cuadros = lectura falsa del OCR.
3. **Pregunta a Gemma que avisa «acá se borró algo»** → contesta «sí, se nota» en todo. A ciegas y con controles, no.
4. RapidOCR «bad allocation» con poca RAM libre → reintentar (es pico, no bug).

## Límites
- Inventa lo que hay detrás: sobre tela/pared/mesa sale bien; sobre cara, boca o manos que nunca se vieron sin texto
  puede dejar mancha → ahí conviene recortar o regenerar.
- Cuello de botella = OCR en los 192 cuadros (50-210 s). Mejora obvia: OCR cada 2-3 cuadros + máscara interpolada.
