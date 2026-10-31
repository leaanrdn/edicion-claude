# FOUNDER-H69-R2-MAS-VENDIDO — costo de EDICIÓN en tokens de Claude (30-10 19:39 → 31-10 00:19)

**TOTAL 19.7 M tokens** (eq 2.7 M · eq_modelo 2.7 M) · 2 piezas → **9.9 M por pieza**

- CUERPO incluido: FOUNDER-CUERPO-H69-UM desde 2026-10-30 19:39 (sus agentes suman en AGENTES/VERIFICACIÓN con «cuerpo:»; el coordinador se cuenta UNA vez)
- AGENTES: 19.7 M (eq 2.7 M · eq_modelo 2.7 M) · 2 agentes · 182 pasos
  - unidades: CRUDO 19.7 M · EQ 2.7 M · EQ_MODELO 2.7 M · 182 pasos
  - por modelo: sonnet-5-5 182p 19.7 M (eq_modelo 2.7 M)
  - piezas (2 distintas: ad2, ad6) · tokens por pieza: AD2 11.4 · AD6 8.3
  - en qué: OTRO 8.5 M (43 %) · LEER_DOC 4.7 M (24 %) · PIPELINE 2.6 M (13 %) · CONFIG 1.9 M (10 %) · CONTROL 0.8 M (4 %) · TEXTO 0.4 M (2 %) · LEER_OTRO 0.4 M (2 %) · DOC_OUT 0.2 M (1 %) · MAPEO 0.1 M (1 %)
- COORDINADOR: 0.0 M (eq 0.0 M · eq_modelo 0.0 M) · 0 sesiones · 0 pasos
  - unidades: CRUDO 0.0 M · EQ 0.0 M · EQ_MODELO 0.0 M · 0 pasos
  - por modelo: —
  - sesiones: — · ventana 2026-10-30 19:39 → 2026-10-31 00:19
  - por pedido: —
  - en qué: —

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
