# H50 — costo de EDICIÓN en tokens de Claude (19-10 20:34 → 20-10 04:04)

**TOTAL 118.1 M tokens** (eq 17.4 M) · 14 piezas → **8.4 M por pieza**

- AGENTES: 67.1 M (eq 10.1 M) · 15 agentes · 721 pasos
  - por pieza: AD5 AD6 · H53 AD1 AD2 0.4 · COMPLETOS H50/H53 0.8 · FOUNDER-CUERPO-RENOVADAS AD1 16.0 · FOUNDER-H50-RENOVADA-1 AD1 3.6 · FOUNDER-H50-RENOVADA-1 AD1 AD2 AD3 AD4 0.5 · FOUNDER-H50-RENOVADA-1 AD2 5.0 · FOUNDER-H50-RENOVADA-1 AD3 12.4 · FOUNDER-H50-RENOVADA-1 AD4 2.9 · FOUNDER-H50-RENOVADA-1 AD5 4.1 · FOUNDER-H50-RENOVADA-1 AD6 8.5 · FOUNDER-H53-RENOVADA-2 AD1 3.7 · FOUNDER-H53-RENOVADA-2 AD3 3.2 · FOUNDER-H53-RENOVADA-2 AD4 3.7 · FOUNDER-H53-RENOVADA-2 AD5 2.1
  - en qué: LEER_DOC 20.6 M (31 %) · OTRO 18.0 M (27 %) · PIPELINE 13.1 M (19 %) · CONFIG 9.4 M (14 %) · CONTROL 2.4 M (4 %) · TEXTO 1.9 M (3 %) · DOC_OUT 1.0 M (1 %) · LEER_OTRO 0.7 M (1 %) · MAPEO 0.1 M (0 %)
- COORDINADOR: 51.0 M (eq 7.3 M) · 3 sesiones · 234 pasos
  - por pedido: EDICION 35.2 M (69 %) · ESTADO 15.0 M (29 %) · ENTREGA 0.6 M (1 %) · COSTO 0.2 M (0 %)
  - en qué: OTRO 19.3 M (38 %) · TEXTO 16.6 M (33 %) · LEER_DOC 6.7 M (13 %) · DOC_OUT 5.7 M (11 %) · PIPELINE 1.4 M (3 %) · CONFIG 0.5 M (1 %) · LEER_OTRO 0.3 M (1 %) · MAPEO 0.3 M (1 %) · CONTROL 0.2 M (0 %)

Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
