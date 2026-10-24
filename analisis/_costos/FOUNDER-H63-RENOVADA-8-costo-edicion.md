# FOUNDER-H63-RENOVADA-8 — costo de EDICIÓN en tokens de Claude (24-10 11:36 → 24-10 13:25)

**TOTAL 112.4 M tokens** (eq 16.1 M · eq_modelo 23.1 M) · 6 piezas → **18.7 M por pieza**

- AGENTES: 48.8 M (eq 7.4 M · eq_modelo 7.4 M) · 9 agentes · 493 pasos
  - unidades: CRUDO 48.8 M · EQ 7.4 M · EQ_MODELO 7.4 M · 493 pasos
  - por modelo: sonnet-5-5 493p 48.8 M (eq_modelo 7.4 M)
  - piezas (6 distintas: ad1, ad2, ad3, ad4, ad5, ad6) · tokens por pieza: AD1 13.1 · AD2 7.0 · AD3 5.2 · AD4 6.2 · AD5 7.6 · AD6 9.7
  - en qué: LEER_DOC 14.8 M (30 %) · PIPELINE 12.0 M (25 %) · OTRO 11.4 M (23 %) · CONFIG 5.3 M (11 %) · CONTROL 1.5 M (3 %) · TEXTO 1.3 M (3 %) · DOC_OUT 1.1 M (2 %) · LEER_OTRO 1.0 M (2 %) · MAPEO 0.2 M (0 %)
- COORDINADOR: 63.7 M (eq 8.8 M · eq_modelo 15.7 M) · 3 sesiones · 271 pasos
  - unidades: CRUDO 63.7 M · EQ 8.8 M · EQ_MODELO 15.7 M · 271 pasos
  - por modelo: opus-5-5 271p 63.7 M (eq_modelo 15.7 M)
  - sesiones: 207f2780, 7a1e748b, a0eab451 · ventana 2026-10-24 11:36 → 2026-10-24 13:25
  - por pedido: EDICION 27.3 M (43 %) · ENTREGA 19.5 M (31 %) · COSTO 13.5 M (21 %) · REGLAS 3.0 M (5 %) · ESTADO 0.4 M (1 %)
  - en qué: OTRO 20.6 M (32 %) · LEER_DOC 13.4 M (21 %) · TEXTO 10.9 M (17 %) · PIPELINE 6.9 M (11 %) · DOC_OUT 6.7 M (11 %) · MAPEO 2.9 M (5 %) · CONFIG 1.0 M (2 %) · LEER_OTRO 1.0 M (2 %) · CONTROL 0.3 M (0 %)

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
