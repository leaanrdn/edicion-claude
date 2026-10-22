# H40 — costo de EDICIÓN en tokens de Claude (17-10 19:40 → 18-10 00:05)

**TOTAL 84.6 M tokens** (eq 13.3 M) · 12 piezas → **7.1 M por pieza**

- AGENTES: 46.5 M (eq 7.7 M) · 15 agentes · 568 pasos
  - por pieza: FOUNDER-CUERPO-LOTAPA AD1 26.8 · FOUNDER-H40-TAPA-VS-BAJA AD1 3.1 · FOUNDER-H40-TAPA-VS-BAJA AD10 2.3 · FOUNDER-H40-TAPA-VS-BAJA AD2 2.4 · FOUNDER-H40-TAPA-VS-BAJA AD3 0.8 · FOUNDER-H40-TAPA-VS-BAJA AD4 1.2 · FOUNDER-H40-TAPA-VS-BAJA AD5 1.3 · FOUNDER-H40-TAPA-VS-BAJA AD6 1.0 · FOUNDER-H40-TAPA-VS-BAJA AD7 1.5 · FOUNDER-H40-TAPA-VS-BAJA AD8 1.6 · FOUNDER-H40-TAPA-VS-BAJA AD9 3.2 · FOUNDER-H40-TAPA-VS-BAJA COMPLETOS 1.4
  - en qué: LEER_DOC 13.1 M (28 %) · PIPELINE 10.6 M (23 %) · OTRO 7.8 M (17 %) · CONFIG 7.5 M (16 %) · CONTROL 3.2 M (7 %) · TEXTO 1.7 M (4 %) · DOC_OUT 1.6 M (3 %) · LEER_OTRO 0.9 M (2 %) · MAPEO 0.1 M (0 %)
- COORDINADOR: 38.1 M (eq 5.6 M) · 4 sesiones · 236 pasos
  - por pedido: ESTADO 18.2 M (48 %) · COSTO 11.1 M (29 %) · EDICION 8.3 M (22 %) · REGLAS 0.5 M (1 %)
  - en qué: OTRO 13.2 M (35 %) · DOC_OUT 6.5 M (17 %) · LEER_DOC 6.1 M (16 %) · TEXTO 5.8 M (15 %) · PIPELINE 2.1 M (5 %) · CONTROL 1.9 M (5 %) · CONFIG 1.3 M (3 %) · LEER_OTRO 1.3 M (3 %)

Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
