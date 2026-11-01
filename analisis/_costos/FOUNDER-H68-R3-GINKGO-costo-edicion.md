# FOUNDER-H68-R3-GINKGO — costo de EDICIÓN en tokens de Claude (31-10 21:10 → 01-11 01:03)

**TOTAL 47.5 M tokens** (eq 7.4 M · eq_modelo 9.9 M) · 6 piezas → **7.9 M por pieza**

- CUERPO incluido: FOUNDER-CUERPO-H68-DD desde 2026-10-31 21:10 (sus agentes suman en AGENTES/VERIFICACIÓN con «cuerpo:»; el coordinador se cuenta UNA vez)
- AGENTES: 28.6 M (eq 4.4 M · eq_modelo 4.4 M) · 6 agentes · 353 pasos
  - unidades: CRUDO 28.6 M · EQ 4.4 M · EQ_MODELO 4.4 M · 353 pasos
  - por modelo: sonnet-5-5 353p 28.6 M (eq_modelo 4.4 M)
  - piezas (6 distintas: ad1, ad2, ad3, ad4, ad5, ad6) · tokens por pieza: AD1 3.7 · AD2 4.4 · AD3 6.6 · AD4 5.9 · AD5 3.4 · AD6 4.7
  - en qué: OTRO 7.5 M (26 %) · LEER_DOC 7.3 M (25 %) · PIPELINE 6.6 M (23 %) · CONFIG 3.0 M (10 %) · CONTROL 2.1 M (7 %) · TEXTO 1.0 M (4 %) · LEER_OTRO 0.6 M (2 %) · DOC_OUT 0.6 M (2 %) · MAPEO 0.1 M (0 %)
- FUERA del total: 24.9 M que nombran la tanda pero NO son editar/corregir/verificar (se informan, no suman)
  - OTRA 24.9 M · 1 agentes (plan de b-roll, Drive, entregas: producción fuera de editar): PREP H68 R3 (a9cd1309)
- COORDINADOR: 18.8 M (eq 3.0 M · eq_modelo 5.5 M) · 2 sesiones · 139 pasos
  - unidades: CRUDO 18.8 M · EQ 3.0 M · EQ_MODELO 5.5 M · 139 pasos
  - por modelo: opus-5-5 139p 18.8 M (eq_modelo 5.5 M)
  - sesiones: a9cd1309, fe5548d8 · ventana 2026-10-31 21:10 → 2026-11-01 01:03
  - por pedido: EDICION 14.6 M (78 %) · ENTREGA 4.2 M (22 %)
  - en qué: OTRO 6.0 M (32 %) · LEER_DOC 5.3 M (28 %) · TEXTO 4.8 M (25 %) · DOC_OUT 1.6 M (9 %) · PIPELINE 0.6 M (3 %) · LEER_OTRO 0.3 M (2 %) · CONTROL 0.1 M (1 %) · CONFIG 0.1 M (1 %)

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
