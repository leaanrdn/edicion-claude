# R69 — costo de EDICIÓN en tokens de Claude (04-10 17:22 → 05-10 00:30)

**TOTAL 222.9 M tokens** (eq 28.7 M) · 6 piezas → **37.2 M por pieza**

- AGENTES: 161.2 M (eq 20.7 M) · 6 agentes · 766 pasos
  - por pieza: AD1 30.6 · AD3 27.0 · AD4 26.7 · AD5 28.0 · AD6 22.8 · C2 26.1
  - en qué: OTRO 51.4 M (32 %) · LEER_DOC 37.1 M (23 %) · PIPELINE 24.4 M (15 %) · CONFIG 22.2 M (14 %) · CONTROL 15.9 M (10 %) · LEER_OTRO 4.6 M (3 %) · DOC_OUT 3.4 M (2 %) · MAPEO 1.4 M (1 %) · TEXTO 0.8 M (0 %)
- COORDINADOR: 61.7 M (eq 7.9 M) · 2 sesiones · 209 pasos
  - por pedido: EDICION 58.1 M (94 %) · ESTADO 2.5 M (4 %) · REGLAS 1.1 M (2 %)
  - en qué: OTRO 23.9 M (39 %) · TEXTO 17.4 M (28 %) · LEER_DOC 9.1 M (15 %) · DOC_OUT 5.1 M (8 %) · CONFIG 2.8 M (5 %) · LEER_OTRO 1.9 M (3 %) · MAPEO 0.7 M (1 %) · PIPELINE 0.4 M (1 %) · CONTROL 0.3 M (1 %)

Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
