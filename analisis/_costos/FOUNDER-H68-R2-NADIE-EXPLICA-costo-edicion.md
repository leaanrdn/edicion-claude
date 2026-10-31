# FOUNDER-H68-R2-NADIE-EXPLICA — costo de EDICIÓN en tokens de Claude (30-10 17:05 → 30-10 22:00)

**TOTAL 31.4 M tokens** (eq 4.9 M · eq_modelo 4.9 M) · 6 piezas → **5.2 M por pieza**

- CUERPO incluido: FOUNDER-CUERPO-H68-DD desde 2026-10-30 17:05 (sus agentes suman en AGENTES/VERIFICACIÓN con «cuerpo:»; el coordinador se cuenta UNA vez)
- AGENTES: 31.4 M (eq 4.9 M · eq_modelo 4.9 M) · 8 agentes · 391 pasos
  - unidades: CRUDO 31.4 M · EQ 4.9 M · EQ_MODELO 4.9 M · 391 pasos
  - por modelo: sonnet-5-5 391p 31.4 M (eq_modelo 4.9 M)
  - piezas (6 distintas: ad1, ad2, ad3, ad4, ad5, ad6) · tokens por pieza: AD1 7.3 · AD2 3.1 · AD3 7.5 · AD4 4.2 · AD5 2.4 · AD6 6.9
  - en qué: LEER_DOC 8.5 M (27 %) · OTRO 8.2 M (26 %) · PIPELINE 6.1 M (20 %) · CONFIG 3.0 M (10 %) · CONTROL 2.7 M (8 %) · TEXTO 1.8 M (6 %) · DOC_OUT 0.6 M (2 %) · LEER_OTRO 0.5 M (2 %) · MAPEO 0.1 M (0 %)
- COORDINADOR: 0.0 M (eq 0.0 M · eq_modelo 0.0 M) · 0 sesiones · 0 pasos
  - unidades: CRUDO 0.0 M · EQ 0.0 M · EQ_MODELO 0.0 M · 0 pasos
  - por modelo: —
  - sesiones: — · ventana 2026-10-30 17:05 → 2026-10-30 22:00
  - por pedido: —
  - en qué: —

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
