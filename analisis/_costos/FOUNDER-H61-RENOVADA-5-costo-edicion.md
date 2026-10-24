# FOUNDER-H61-RENOVADA-5 — costo de EDICIÓN en tokens de Claude (24-10 05:47 → 24-10 06:20)

**TOTAL 55.7 M tokens** (eq 8.1 M · eq_modelo 10.8 M) · 6 piezas → **9.3 M por pieza**

- AGENTES: 30.4 M (eq 4.5 M · eq_modelo 4.5 M) · 6 agentes · 352 pasos
  - unidades: CRUDO 30.4 M · EQ 4.5 M · EQ_MODELO 4.5 M · 352 pasos
  - por modelo: sonnet-5-5 352p 30.4 M (eq_modelo 4.5 M)
  - piezas (6 distintas: ad1, ad2, ad3, ad4, ad5, ad6) · tokens por pieza: AD1 8.5 · AD2 4.3 · AD3 4.5 · AD4 4.6 · AD5 4.1 · AD6 4.3
  - en qué: LEER_DOC 9.2 M (30 %) · PIPELINE 8.1 M (27 %) · OTRO 7.5 M (25 %) · CONFIG 4.1 M (14 %) · CONTROL 0.7 M (2 %) · LEER_OTRO 0.3 M (1 %) · DOC_OUT 0.3 M (1 %)
- COORDINADOR: 25.3 M (eq 3.5 M · eq_modelo 6.3 M) · 1 sesiones · 100 pasos
  - unidades: CRUDO 25.3 M · EQ 3.5 M · EQ_MODELO 6.3 M · 100 pasos
  - por modelo: opus-5-5 100p 25.3 M (eq_modelo 6.3 M)
  - sesiones: 7a1e748b · ventana 2026-10-24 05:47 → 2026-10-24 06:20
  - por pedido: COSTO 25.3 M (100 %)
  - en qué: OTRO 11.4 M (45 %) · LEER_DOC 5.3 M (21 %) · PIPELINE 3.5 M (14 %) · CONFIG 2.1 M (8 %) · DOC_OUT 1.7 M (7 %) · TEXTO 0.7 M (3 %) · LEER_OTRO 0.6 M (2 %)

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
