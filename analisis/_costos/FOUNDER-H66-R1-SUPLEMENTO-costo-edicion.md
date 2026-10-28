# FOUNDER-H66-R1-SUPLEMENTO — costo de EDICIÓN en tokens de Claude (27-10 16:44 → 28-10 00:46)

**TOTAL 42.3 M tokens** (eq 6.6 M · eq_modelo 8.7 M) · 6 piezas → **7.0 M por pieza**

- AGENTES: 25.6 M (eq 4.0 M · eq_modelo 4.0 M) · 7 agentes · 325 pasos
  - unidades: CRUDO 25.6 M · EQ 4.0 M · EQ_MODELO 4.0 M · 325 pasos
  - por modelo: sonnet-5-5 325p 25.6 M (eq_modelo 4.0 M)
  - piezas (6 distintas: ad1, ad2, ad3, ad4, ad5, ad6) · tokens por pieza: AD1 3.9 · AD2 3.2 · AD3 4.2 · AD4 5.4 · AD5 5.0 · AD6 4.0
  - en qué: LEER_DOC 8.8 M (34 %) · PIPELINE 6.4 M (25 %) · OTRO 6.2 M (24 %) · CONFIG 2.3 M (9 %) · TEXTO 0.9 M (3 %) · DOC_OUT 0.6 M (2 %) · CONTROL 0.3 M (1 %) · LEER_OTRO 0.2 M (1 %)
- COORDINADOR: 16.7 M (eq 2.6 M · eq_modelo 4.7 M) · 1 sesiones · 135 pasos
  - unidades: CRUDO 16.7 M · EQ 2.6 M · EQ_MODELO 4.7 M · 135 pasos
  - por modelo: opus-5-5 134p 16.7 M (eq_modelo 4.7 M) · <synthetic> 1p 0.0 M (eq_modelo 0.0 M)
  - sesiones: f314ca9a · ventana 2026-10-27 16:44 → 2026-10-28 00:46
  - por pedido: EDICION 14.7 M (88 %) · ENTREGA 1.6 M (10 %) · COSTO 0.3 M (2 %)
  - en qué: OTRO 7.2 M (43 %) · LEER_DOC 4.2 M (25 %) · TEXTO 3.4 M (20 %) · DOC_OUT 1.1 M (6 %) · PIPELINE 0.4 M (3 %) · CONFIG 0.2 M (1 %) · MAPEO 0.1 M (1 %)

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
