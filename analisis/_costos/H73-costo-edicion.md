# H73 — costo de EDICIÓN en tokens de Claude (11-11 06:10 → 11-11 11:00)

**TOTAL 72.1 M tokens** (eq 10.5 M · eq_modelo 14.9 M) · 5 piezas → **14.4 M por pieza**

- AGENTES: 32.7 M (eq 4.9 M · eq_modelo 4.9 M) · 5 agentes · 299 pasos
  - unidades: CRUDO 32.7 M · EQ 4.9 M · EQ_MODELO 4.9 M · 299 pasos
  - por modelo: sonnet-5-5 299p 32.7 M (eq_modelo 4.9 M)
  - piezas (5 distintas: ad1, ad2, ad3, ad4, ad5) · tokens por pieza: AD1 8.9 · AD2 5.6 · AD3 4.7 · AD4 6.6 · AD5 6.9
  - en qué: PIPELINE 11.2 M (34 %) · OTRO 9.1 M (28 %) · TEXTO 4.3 M (13 %) · LEER_DOC 4.2 M (13 %) · CONTROL 2.0 M (6 %) · LEER_OTRO 1.7 M (5 %) · MAPEO 0.1 M (0 %)
- FUERA del total: 21.4 M que nombran la tanda pero NO son editar/corregir/verificar (se informan, no suman)
  - OTRA 21.4 M · 1 agentes (plan de b-roll, Drive, entregas: producción fuera de editar): Flow H73 · PESTAÑA 1 (771534445) · ad3 B4 imagen nueva + video · descargas por tarjeta ad4 y ad2 (f20411a1)
- COORDINADOR: 39.4 M (eq 5.6 M · eq_modelo 10.1 M) · 1 sesiones · 250 pasos
  - unidades: CRUDO 39.4 M · EQ 5.6 M · EQ_MODELO 10.1 M · 250 pasos
  - por modelo: opus-5-5 250p 39.4 M (eq_modelo 10.1 M)
  - sesiones: f20411a1 · ventana 2026-11-11 06:10 → 2026-11-11 11:00
  - por pedido: EDICION 38.2 M (97 %) · ESTADO 1.2 M (3 %)
  - en qué: OTRO 15.3 M (39 %) · LEER_DOC 9.5 M (24 %) · PIPELINE 6.1 M (16 %) · TEXTO 4.5 M (12 %) · CONTROL 1.9 M (5 %) · LEER_OTRO 1.7 M (4 %) · DOC_OUT 0.2 M (0 %) · MAPEO 0.1 M (0 %)

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
