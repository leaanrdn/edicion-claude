# H74 — costo de EDICIÓN en tokens de Claude (12-11 12:27 → 12-11 18:16)

**TOTAL 112.5 M tokens** (eq 18.5 M · eq_modelo 30.2 M) · 6 piezas → **18.7 M por pieza**

- AGENTES: 30.2 M (eq 4.9 M · eq_modelo 4.9 M) · 6 agentes · 300 pasos
  - unidades: CRUDO 30.2 M · EQ 4.9 M · EQ_MODELO 4.9 M · 300 pasos
  - por modelo: sonnet-5-5 300p 30.2 M (eq_modelo 4.9 M)
  - piezas (6 distintas: ad1, ad2, ad3, ad4, ad5, ad6) · tokens por pieza: AD1 3.6 · AD2 3.0 · AD3 6.3 · AD4 8.9 · AD5 2.8 · AD6 5.5
  - en qué: OTRO 9.5 M (31 %) · CONTROL 6.0 M (20 %) · PIPELINE 5.6 M (19 %) · LEER_DOC 4.5 M (15 %) · TEXTO 3.6 M (12 %) · LEER_OTRO 0.5 M (2 %) · MAPEO 0.5 M (2 %)
- FUERA del total: 228.5 M que nombran la tanda pero NO son editar/corregir/verificar (se informan, no suman)
  - OTRA 212.8 M · 6 agentes (plan de b-roll, Drive, entregas: producción fuera de editar): H74 Flow p1 (f20411a1); H74 Flow p4 · regeneración ad4 sin ojos (f20411a1); H74 Flow p2 (f20411a1); H74 Flow p3 · regeneración (f20411a1) (+2)
  - HERRAMIENTA 15.8 M · 1 agentes (scripts, extensiones y visuales con código (Opus): se cuentan como SISTEMA aunque nombren una pieza): H74 bajadas → pieza (f20411a1)
- COORDINADOR: 82.3 M (eq 13.6 M · eq_modelo 25.3 M) · 3 sesiones · 532 pasos
  - unidades: CRUDO 82.3 M · EQ 13.6 M · EQ_MODELO 25.3 M · 532 pasos
  - por modelo: opus-5-5 532p 82.3 M (eq_modelo 25.3 M)
  - sesiones: 2d6bdebc, 75dbeb24, f20411a1 · ventana 2026-11-12 12:27 → 2026-11-12 18:16
  - por pedido: EDICION 79.7 M (97 %) · COSTO 2.6 M (3 %)
  - en qué: OTRO 39.1 M (47 %) · LEER_DOC 25.6 M (31 %) · TEXTO 5.3 M (6 %) · LEER_OTRO 3.8 M (5 %) · CONFIG 3.4 M (4 %) · DOC_OUT 2.9 M (4 %) · PIPELINE 1.5 M (2 %) · MAPEO 0.7 M (1 %)

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
