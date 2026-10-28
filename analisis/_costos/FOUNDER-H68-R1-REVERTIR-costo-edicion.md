# FOUNDER-H68-R1-REVERTIR — costo de EDICIÓN en tokens de Claude (28-10 07:17 → 28-10 15:23)

**TOTAL 313.8 M tokens** (eq 54.5 M · eq_modelo 64.6 M) · 7 piezas → **44.8 M por pieza** · TOTAL = agentes + coordinador + verificación 100.6 M

- CUERPO incluido: FOUNDER-CUERPO-H68-DD desde 2026-10-28 07:17 (sus agentes suman en AGENTES/VERIFICACIÓN con «cuerpo:»; el coordinador se cuenta UNA vez)
- AGENTES: 146.9 M (eq 23.5 M · eq_modelo 23.5 M) · 13 agentes · 989 pasos
  - unidades: CRUDO 146.9 M · EQ 23.5 M · EQ_MODELO 23.5 M · 989 pasos
  - por modelo: sonnet-5-5 989p 146.9 M (eq_modelo 23.5 M)
  - piezas (7 distintas: ad1, ad2, ad3, ad4, ad5, ad6, cuerpo:ad1) · tokens por pieza: ?(completos) 0.6 · AD1 4.1 · AD2 13.4 · AD3 13.8 · AD4 15.9 · AD5 17.4 · AD6 25.1 · CUERPO:AD1 56.5
  - en qué: OTRO 54.1 M (37 %) · LEER_DOC 33.0 M (22 %) · PIPELINE 23.6 M (16 %) · CONFIG 20.1 M (14 %) · LEER_OTRO 6.0 M (4 %) · CONTROL 5.4 M (4 %) · DOC_OUT 2.6 M (2 %) · TEXTO 1.9 M (1 %) · MAPEO 0.2 M (0 %)
- VERIFICACIÓN (agentes ANALISIS que nombran la tanda; suma al TOTAL, no a «por pieza»): 100.6 M (eq 19.3 M · eq_modelo 19.3 M) · 20 agentes · 672 pasos
- FUERA del total: 146.8 M que nombran la tanda pero NO son editar/corregir/verificar (se informan, no suman)
  - OTRA 107.0 M · 11 agentes (plan de b-roll, Drive, entregas: producción fuera de editar): H68 criterio creativo — revisión y reescritura (Opus MAX) (7f58d01f); FOUNDER-H68-R1-REVERTIR b-roll de hooks (3 clips) (7f58d01f); FOUNDER-H68-R1-REVERTIR ad1 — volcar la revisión del plan a la ficha (wf_ae6f5df6-9d8); FOUNDER-H68-R1-REVERTIR ad4 — volcar la revisión del plan a la ficha (wf_ae6f5df6-9d8) (+7)
  - HERRAMIENTA 39.8 M · 2 agentes (scripts, extensiones y visuales con código (Opus): se cuentan como SISTEMA aunque nombren una pieza): H68 cuerpo: SELLO V2 + FLECHA V3 (Opus MAX) (7f58d01f); H68 visuales con código (Opus MAX) (7f58d01f)
- COORDINADOR: 66.2 M (eq 11.7 M · eq_modelo 21.8 M) · 2 sesiones · 433 pasos
  - unidades: CRUDO 66.2 M · EQ 11.7 M · EQ_MODELO 21.8 M · 433 pasos
  - por modelo: opus-5-5 433p 66.2 M (eq_modelo 21.8 M)
  - sesiones: 7f58d01f, c19ad9af · ventana 2026-10-28 07:17 → 2026-10-28 15:23
  - por pedido: EDICION 66.2 M (100 %)
  - en qué: OTRO 24.0 M (36 %) · LEER_DOC 23.3 M (35 %) · TEXTO 5.9 M (9 %) · DOC_OUT 5.3 M (8 %) · CONFIG 3.1 M (5 %) · LEER_OTRO 3.1 M (5 %) · PIPELINE 1.5 M (2 %)

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
