# FOUNDER-H66-R4-SOLO-LA-EDAD — costo de EDICIÓN en tokens de Claude (31-10 21:10 → 01-11 01:03)

**TOTAL 67.4 M tokens** (eq 9.9 M · eq_modelo 14.0 M) · 6 piezas → **11.2 M por pieza**

- CUERPO incluido: FOUNDER-CUERPO-H66-FR desde 2026-10-31 21:10 (sus agentes suman en AGENTES/VERIFICACIÓN con «cuerpo:»; el coordinador se cuenta UNA vez)
- AGENTES: 32.3 M (eq 4.9 M · eq_modelo 4.9 M) · 7 agentes · 382 pasos
  - unidades: CRUDO 32.3 M · EQ 4.9 M · EQ_MODELO 4.9 M · 382 pasos
  - por modelo: sonnet-5-5 382p 32.3 M (eq_modelo 4.9 M)
  - piezas (6 distintas: ad1, ad2, ad3, ad4, ad5, ad6) · tokens por pieza: AD1 5.8 · AD2 3.9 · AD3 8.1 · AD4 3.1 · AD5 3.9 · AD6 7.4
  - en qué: LEER_DOC 9.5 M (29 %) · OTRO 8.8 M (27 %) · PIPELINE 4.9 M (15 %) · CONFIG 3.5 M (11 %) · CONTROL 2.3 M (7 %) · TEXTO 1.9 M (6 %) · LEER_OTRO 1.0 M (3 %) · MAPEO 0.3 M (1 %) · DOC_OUT 0.3 M (1 %)
- FUERA del total: 55.6 M que nombran la tanda pero NO son editar/corregir/verificar (se informan, no suman)
  - HERRAMIENTA 42.4 M · 2 agentes (scripts, extensiones y visuales con código (Opus): se cuentan como SISTEMA aunque nombren una pieza): sonido de tinnitus ELEGIBLE por ventana (para H66 R4 ad4) (fe5548d8); motor «sub encima del cartel» (para H66 R4 ad2) (fe5548d8)
  - OTRA 13.2 M · 1 agentes (plan de b-roll, Drive, entregas: producción fuera de editar): PREP H66 R4 (a9cd1309)
- COORDINADOR: 35.0 M (eq 5.0 M · eq_modelo 9.1 M) · 2 sesiones · 261 pasos
  - unidades: CRUDO 35.0 M · EQ 5.0 M · EQ_MODELO 9.1 M · 261 pasos
  - por modelo: opus-5-5 261p 35.0 M (eq_modelo 9.1 M)
  - sesiones: a9cd1309, fe5548d8 · ventana 2026-10-31 21:10 → 2026-11-01 01:03
  - por pedido: EDICION 33.9 M (97 %) · ENTREGA 1.1 M (3 %)
  - en qué: OTRO 11.8 M (34 %) · LEER_DOC 8.4 M (24 %) · TEXTO 7.6 M (22 %) · DOC_OUT 4.5 M (13 %) · PIPELINE 1.7 M (5 %) · CONFIG 0.6 M (2 %) · LEER_OTRO 0.2 M (1 %) · CONTROL 0.1 M (0 %)

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
