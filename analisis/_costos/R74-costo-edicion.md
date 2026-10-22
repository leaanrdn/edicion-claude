# R74 — costo de EDICIÓN en tokens de Claude (09-10 17:50 → 12-10 12:41)

**TOTAL 335.8 M tokens** (eq 60.3 M) · 10 piezas → **33.6 M por pieza**

- AGENTES: 102.6 M (eq 27.3 M) · 15 agentes · 1087 pasos
  - por pieza: -AD1 11.1 · -AD4 9.9 · -AD5 14.5 · -AD7 12.4 · -C6 9.0 · AD1 25.6 · AD2 3.5 · AD3 2.8 · AD4 2.4 · AD7 11.2
  - en qué: OTRO 38.5 M (37 %) · LEER_DOC 22.7 M (22 %) · PIPELINE 15.7 M (15 %) · CONFIG 11.3 M (11 %) · CONTROL 6.0 M (6 %) · MAPEO 3.9 M (4 %) · LEER_OTRO 2.5 M (2 %) · DOC_OUT 1.5 M (1 %) · TEXTO 0.6 M (1 %)
- COORDINADOR: 233.2 M (eq 32.9 M) · 13 sesiones · 1392 pasos
  - por pedido: EDICION 194.2 M (83 %) · ESTADO 13.9 M (6 %) · REGLAS 13.5 M (6 %) · COSTO 8.1 M (3 %) · ENTREGA 3.5 M (2 %)
  - en qué: OTRO 80.4 M (34 %) · LEER_DOC 44.6 M (19 %) · TEXTO 44.6 M (19 %) · DOC_OUT 30.5 M (13 %) · CONFIG 12.6 M (5 %) · LEER_OTRO 10.1 M (4 %) · PIPELINE 8.2 M (4 %) · MAPEO 1.5 M (1 %) · CONTROL 0.6 M (0 %)

Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
