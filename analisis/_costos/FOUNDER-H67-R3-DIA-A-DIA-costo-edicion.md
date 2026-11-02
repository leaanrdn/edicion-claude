# FOUNDER-H67-R3-DIA-A-DIA — costo de EDICIÓN en tokens de Claude (01-11 16:04 → 01-11 20:29)

**TOTAL 76.3 M tokens** (eq 11.5 M · eq_modelo 16.4 M) · 6 piezas → **12.7 M por pieza**

- CUERPO incluido: FOUNDER-CUERPO-H67-SI desde 2026-11-01 16:04 (sus agentes suman en AGENTES/VERIFICACIÓN con «cuerpo:»; el coordinador se cuenta UNA vez)
- AGENTES: 36.7 M (eq 5.5 M · eq_modelo 5.5 M) · 8 agentes · 437 pasos
  - unidades: CRUDO 36.7 M · EQ 5.5 M · EQ_MODELO 5.5 M · 437 pasos
  - por modelo: sonnet-5-5 437p 36.7 M (eq_modelo 5.5 M)
  - piezas (6 distintas: ad1, ad2, ad3, ad4, ad5, ad6) · tokens por pieza: AD1 6.5 · AD2 8.4 · AD3 6.7 · AD4 4.7 · AD5 4.0 · AD6 6.5
  - en qué: LEER_DOC 10.6 M (29 %) · PIPELINE 10.3 M (28 %) · OTRO 6.9 M (19 %) · CONFIG 4.6 M (13 %) · CONTROL 2.1 M (6 %) · TEXTO 1.1 M (3 %) · DOC_OUT 0.6 M (2 %) · LEER_OTRO 0.4 M (1 %) · MAPEO 0.1 M (0 %)
- FUERA del total: 40.6 M que nombran la tanda pero NO son editar/corregir/verificar (se informan, no suman)
  - OTRA 40.6 M · 1 agentes (plan de b-roll, Drive, entregas: producción fuera de editar): PREP H67 R3 (766190da)
- COORDINADOR: 39.6 M (eq 6.0 M · eq_modelo 10.8 M) · 3 sesiones · 278 pasos
  - unidades: CRUDO 39.6 M · EQ 6.0 M · EQ_MODELO 10.8 M · 278 pasos
  - por modelo: opus-5-5 278p 39.6 M (eq_modelo 10.8 M)
  - sesiones: 766190da, accacb9f, b6e2522c · ventana 2026-11-01 16:04 → 2026-11-01 20:29
  - por pedido: EDICION 28.0 M (71 %) · REGLAS 9.4 M (24 %) · ESTADO 2.2 M (6 %)
  - en qué: LEER_DOC 14.5 M (37 %) · OTRO 10.3 M (26 %) · TEXTO 8.3 M (21 %) · DOC_OUT 5.2 M (13 %) · CONFIG 0.6 M (2 %) · PIPELINE 0.3 M (1 %) · LEER_OTRO 0.3 M (1 %)

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
