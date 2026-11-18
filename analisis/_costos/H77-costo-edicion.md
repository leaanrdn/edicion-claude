# H77 — costo de EDICIÓN en tokens de Claude (15-11 17:26 → 16-11 01:20)

**TOTAL 90.2 M tokens** (eq 12.4 M · eq_modelo 17.2 M) · 6 piezas → **15.0 M por pieza**

- AGENTES: 45.0 M (eq 6.3 M · eq_modelo 6.3 M) · 7 agentes · 403 pasos
  - unidades: CRUDO 45.0 M · EQ 6.3 M · EQ_MODELO 6.3 M · 403 pasos
  - por modelo: sonnet-5-5 403p 45.0 M (eq_modelo 6.3 M)
  - piezas (6 distintas: ad1, ad2, ad3, ad4, ad5, ad6) · tokens por pieza: AD1 7.8 · AD2 5.6 · AD3 4.9 · AD4 6.4 · AD5 7.0 · AD6 13.3
  - en qué: OTRO 15.1 M (34 %) · PIPELINE 12.7 M (28 %) · LEER_DOC 8.5 M (19 %) · CONTROL 4.1 M (9 %) · MAPEO 1.5 M (3 %) · TEXTO 1.5 M (3 %) · LEER_OTRO 1.0 M (2 %) · CONFIG 0.5 M (1 %)
- COORDINADOR: 45.3 M (eq 6.1 M · eq_modelo 10.9 M) · 1 sesiones · 287 pasos
  - unidades: CRUDO 45.3 M · EQ 6.1 M · EQ_MODELO 10.9 M · 287 pasos
  - por modelo: opus-5-5 287p 45.3 M (eq_modelo 10.9 M)
  - sesiones: cce9d78b · ventana 2026-11-15 17:26 → 2026-11-16 01:20
  - por pedido: EDICION 45.3 M (100 %)
  - en qué: OTRO 22.5 M (50 %) · TEXTO 7.9 M (17 %) · LEER_DOC 6.0 M (13 %) · PIPELINE 3.4 M (7 %) · LEER_OTRO 1.8 M (4 %) · MAPEO 1.8 M (4 %) · CONFIG 0.8 M (2 %) · CONTROL 0.8 M (2 %) · DOC_OUT 0.3 M (1 %)

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
