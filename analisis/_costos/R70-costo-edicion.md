# R70 — costo de EDICIÓN en tokens de Claude (05-10 18:18 → 05-10 22:36)

**TOTAL 97.4 M tokens** (eq 14.3 M) · 6 piezas → **16.2 M por pieza**

- AGENTES: 62.4 M (eq 9.8 M) · 6 agentes · 366 pasos
  - por pieza: AD1 7.3 · AD2 9.7 · AD3 5.1 · AD4 11.9 · AD5 21.1 · AD6 7.4
  - en qué: LEER_DOC 16.3 M (26 %) · PIPELINE 14.6 M (23 %) · OTRO 12.5 M (20 %) · CONFIG 10.1 M (16 %) · CONTROL 7.1 M (11 %) · DOC_OUT 1.2 M (2 %) · MAPEO 0.5 M (1 %) · TEXTO 0.2 M (0 %)
- COORDINADOR: 35.0 M (eq 4.5 M) · 1 sesiones · 84 pasos
  - por pedido: EDICION 30.9 M (88 %) · ESTADO 2.5 M (7 %) · ENTREGA 1.6 M (5 %)
  - en qué: LEER_DOC 12.9 M (37 %) · OTRO 10.7 M (31 %) · TEXTO 4.5 M (13 %) · DOC_OUT 3.5 M (10 %) · CONFIG 2.9 M (8 %) · LEER_OTRO 0.5 M (2 %)

Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
