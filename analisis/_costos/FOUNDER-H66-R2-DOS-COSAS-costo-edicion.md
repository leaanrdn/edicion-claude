# FOUNDER-H66-R2-DOS-COSAS — costo de EDICIÓN en tokens de Claude (29-10 17:01 → 29-10 21:37)

**TOTAL 26.6 M tokens** (eq 4.3 M · eq_modelo 4.3 M) · 6 piezas → **4.4 M por pieza**

- CUERPO incluido: FOUNDER-CUERPO-H66-FR desde 2026-10-29 17:01 (sus agentes suman en AGENTES/VERIFICACIÓN con «cuerpo:»; el coordinador se cuenta UNA vez)
- AGENTES: 26.6 M (eq 4.3 M · eq_modelo 4.3 M) · 8 agentes · 345 pasos
  - unidades: CRUDO 26.6 M · EQ 4.3 M · EQ_MODELO 4.3 M · 345 pasos
  - por modelo: sonnet-5-5 345p 26.6 M (eq_modelo 4.3 M)
  - piezas (6 distintas: ad1, ad2, ad3, ad4, ad5, ad6) · tokens por pieza: AD1 2.4 · AD2 4.3 · AD3 1.2 · AD4 4.8 · AD5 11.5 · AD6 2.4
  - en qué: LEER_DOC 8.4 M (32 %) · OTRO 5.5 M (21 %) · PIPELINE 5.4 M (20 %) · CONFIG 3.7 M (14 %) · TEXTO 1.4 M (5 %) · CONTROL 1.0 M (4 %) · DOC_OUT 0.8 M (3 %) · LEER_OTRO 0.4 M (2 %)
- COORDINADOR: 0.0 M (eq 0.0 M · eq_modelo 0.0 M) · 0 sesiones · 0 pasos
  - unidades: CRUDO 0.0 M · EQ 0.0 M · EQ_MODELO 0.0 M · 0 pasos
  - por modelo: —
  - sesiones: — · ventana 2026-10-29 17:01 → 2026-10-29 21:37
  - por pedido: —
  - en qué: —

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
