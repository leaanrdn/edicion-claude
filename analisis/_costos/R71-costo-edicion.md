# R71 — costo de EDICIÓN en tokens de Claude (05-10 19:45 → 05-10 23:47)

**TOTAL 143.6 M tokens** (eq 17.4 M) · 6 piezas → **23.9 M por pieza**

- AGENTES: 37.1 M (eq 5.0 M) · 6 agentes · 278 pasos
  - por pieza: AD1 5.3 · AD2 7.5 · AD3 6.0 · AD4 7.8 · AD5 6.8 · AD6 3.7
  - en qué: OTRO 8.6 M (23 %) · CONTROL 8.0 M (22 %) · LEER_DOC 8.0 M (22 %) · CONFIG 5.6 M (15 %) · PIPELINE 4.9 M (13 %) · DOC_OUT 0.7 M (2 %) · TEXTO 0.5 M (1 %) · LEER_OTRO 0.4 M (1 %) · MAPEO 0.3 M (1 %)
- COORDINADOR: 106.5 M (eq 12.4 M) · 3 sesiones · 270 pasos
  - por pedido: EDICION 103.6 M (97 %) · COSTO 2.9 M (3 %)
  - en qué: OTRO 41.9 M (39 %) · LEER_DOC 27.8 M (26 %) · TEXTO 13.7 M (13 %) · CONFIG 8.1 M (8 %) · DOC_OUT 8.1 M (8 %) · LEER_OTRO 3.9 M (4 %) · PIPELINE 3.0 M (3 %)

Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
