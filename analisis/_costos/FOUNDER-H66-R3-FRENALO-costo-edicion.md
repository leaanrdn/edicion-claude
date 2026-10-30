# FOUNDER-H66-R3-FRENALO — costo de EDICIÓN en tokens de Claude (29-10 20:34 → 30-10 01:43)

**TOTAL 23.7 M tokens** (eq 4.0 M · eq_modelo 5.0 M) · 2 piezas → **11.8 M por pieza** · TOTAL = agentes + coordinador + verificación 2.9 M

- CUERPO incluido: FOUNDER-CUERPO-H66-FR desde 2026-10-29 21:37 (sus agentes suman en AGENTES/VERIFICACIÓN con «cuerpo:»; el coordinador se cuenta UNA vez)
- AGENTES: 18.2 M (eq 2.6 M · eq_modelo 2.6 M) · 3 agentes · 217 pasos
  - unidades: CRUDO 18.2 M · EQ 2.6 M · EQ_MODELO 2.6 M · 217 pasos
  - por modelo: sonnet-5-5 217p 18.2 M (eq_modelo 2.6 M)
  - piezas (2 distintas: ad4, ad5) · tokens por pieza: AD4 11.9 · AD5 6.4
  - en qué: OTRO 6.8 M (38 %) · LEER_DOC 5.0 M (27 %) · PIPELINE 3.4 M (19 %) · CONFIG 1.2 M (6 %) · CONTROL 0.8 M (5 %) · TEXTO 0.6 M (3 %) · LEER_OTRO 0.2 M (1 %) · DOC_OUT 0.2 M (1 %)
- VERIFICACIÓN (agentes ANALISIS que nombran la tanda; suma al TOTAL, no a «por pieza»): 2.9 M (eq 0.9 M · eq_modelo 1.4 M) · 1 agentes · 22 pasos
- COORDINADOR: 2.5 M (eq 0.5 M · eq_modelo 1.0 M) · 1 sesiones · 20 pasos
  - unidades: CRUDO 2.5 M · EQ 0.5 M · EQ_MODELO 1.0 M · 20 pasos
  - por modelo: opus-5-5 20p 2.5 M (eq_modelo 1.0 M)
  - sesiones: 5c417368 · ventana 2026-10-29 20:34 → 2026-10-30 01:43
  - por pedido: ESTADO 2.5 M (100 %)
  - en qué: LEER_DOC 1.6 M (66 %) · DOC_OUT 0.5 M (20 %) · OTRO 0.2 M (9 %) · TEXTO 0.2 M (6 %)

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
