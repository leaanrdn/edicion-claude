# H72-LEAN — costo de EDICIÓN en tokens de Claude (11-11 00:35 → 11-11 08:05)

**TOTAL 27.9 M tokens** (eq 4.3 M · eq_modelo 4.3 M) · 2 piezas → **14.0 M por pieza**

- AGENTES: 27.9 M (eq 4.3 M · eq_modelo 4.3 M) · 2 agentes · 190 pasos
  - unidades: CRUDO 27.9 M · EQ 4.3 M · EQ_MODELO 4.3 M · 190 pasos
  - por modelo: sonnet-5-5 190p 27.9 M (eq_modelo 4.3 M)
  - piezas (2 distintas: ad1, ad7) · tokens por pieza: AD1 6.9 · AD7 21.1
  - en qué: OTRO 13.4 M (48 %) · PIPELINE 7.0 M (25 %) · TEXTO 3.0 M (11 %) · LEER_DOC 2.3 M (8 %) · LEER_OTRO 1.6 M (6 %) · CONTROL 0.4 M (1 %) · MAPEO 0.1 M (0 %)
- COORDINADOR: 0.0 M (eq 0.0 M · eq_modelo 0.0 M) · 0 sesiones · 0 pasos
  - unidades: CRUDO 0.0 M · EQ 0.0 M · EQ_MODELO 0.0 M · 0 pasos
  - por modelo: —
  - sesiones: — · ventana 2026-11-11 00:35 → 2026-11-11 08:05
  - por pedido: —
  - en qué: —

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
