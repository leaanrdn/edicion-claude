# FOUNDER-H65-RENOVADA-10 — costo de EDICIÓN en tokens de Claude (25-10 16:49 → 25-10 22:13)

**TOTAL 89.0 M tokens** (eq 12.4 M · eq_modelo 16.5 M) · 6 piezas → **14.8 M por pieza**

- AGENTES: 46.9 M (eq 7.0 M · eq_modelo 7.0 M) · 6 agentes · 439 pasos
  - unidades: CRUDO 46.9 M · EQ 7.0 M · EQ_MODELO 7.0 M · 439 pasos
  - por modelo: sonnet-5-5 439p 46.9 M (eq_modelo 7.0 M)
  - piezas (6 distintas: ad1, ad2, ad3, ad4, ad5, ad6) · tokens por pieza: AD1 8.6 · AD2 4.4 · AD3 12.2 · AD4 7.0 · AD5 10.6 · AD6 4.1
  - en qué: LEER_DOC 13.8 M (29 %) · PIPELINE 12.1 M (26 %) · OTRO 11.5 M (25 %) · CONFIG 5.4 M (12 %) · TEXTO 1.4 M (3 %) · CONTROL 1.0 M (2 %) · DOC_OUT 0.8 M (2 %) · LEER_OTRO 0.7 M (2 %) · MAPEO 0.2 M (1 %)
- COORDINADOR: 42.0 M (eq 5.4 M · eq_modelo 9.5 M) · 2 sesiones · 191 pasos
  - unidades: CRUDO 42.0 M · EQ 5.4 M · EQ_MODELO 9.5 M · 191 pasos
  - por modelo: opus-5-5 191p 42.0 M (eq_modelo 9.5 M)
  - sesiones: 5631335d, 924c1df0 · ventana 2026-10-25 16:49 → 2026-10-25 22:13
  - por pedido: EDICION 28.5 M (68 %) · ENTREGA 11.6 M (28 %) · ESTADO 1.0 M (2 %) · COSTO 0.8 M (2 %) · REGLAS 0.1 M (0 %)
  - en qué: OTRO 13.5 M (32 %) · LEER_DOC 11.8 M (28 %) · TEXTO 7.1 M (17 %) · DOC_OUT 3.9 M (9 %) · PIPELINE 2.7 M (6 %) · CONTROL 1.3 M (3 %) · MAPEO 0.8 M (2 %) · CONFIG 0.7 M (2 %) · LEER_OTRO 0.2 M (0 %)

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
