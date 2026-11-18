# H75 — costo de EDICIÓN en tokens de Claude (12-11 14:59 → 12-11 20:00)

**TOTAL 27.6 M tokens** (eq 3.9 M · eq_modelo 3.9 M) · 4 piezas → **6.9 M por pieza**

- AGENTES: 27.6 M (eq 3.9 M · eq_modelo 3.9 M) · 4 agentes · 234 pasos
  - unidades: CRUDO 27.6 M · EQ 3.9 M · EQ_MODELO 3.9 M · 234 pasos
  - por modelo: sonnet-5-5 234p 27.6 M (eq_modelo 3.9 M)
  - piezas (4 distintas: ad1, ad2, ad3, ad4) · tokens por pieza: AD1 5.1 · AD2 6.3 · AD3 6.1 · AD4 10.1
  - en qué: PIPELINE 9.0 M (32 %) · OTRO 7.9 M (29 %) · LEER_DOC 7.0 M (25 %) · CONTROL 1.5 M (5 %) · TEXTO 1.3 M (5 %) · CONFIG 0.7 M (2 %) · DOC_OUT 0.1 M (0 %) · MAPEO 0.1 M (0 %) · LEER_OTRO 0.1 M (0 %)
- FUERA del total: 71.1 M que nombran la tanda pero NO son editar/corregir/verificar (se informan, no suman)
  - OTRA 71.1 M · 6 agentes (plan de b-roll, Drive, entregas: producción fuera de editar): H75 matriz (2d6bdebc); H75 Flow p1 (2d6bdebc); H75 Flow p1 · sigue (2d6bdebc); H75 Flow p2 (2d6bdebc) (+2)
- COORDINADOR: 0.0 M (eq 0.0 M · eq_modelo 0.0 M) · 0 sesiones · 0 pasos
  - unidades: CRUDO 0.0 M · EQ 0.0 M · EQ_MODELO 0.0 M · 0 pasos
  - por modelo: —
  - sesiones: — · ventana 2026-11-12 14:59 → 2026-11-12 20:00
  - por pedido: —
  - en qué: —

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
