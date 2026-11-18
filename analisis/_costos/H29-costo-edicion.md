# H29 — costo de EDICIÓN en tokens de Claude (11-11 10:04 → 11-11 21:01)

**TOTAL 174.4 M tokens** (eq 25.6 M · eq_modelo 41.3 M) · 7 piezas → **24.9 M por pieza**

- AGENTES: 49.2 M (eq 6.8 M · eq_modelo 6.8 M) · 10 agentes · 537 pasos
  - unidades: CRUDO 49.2 M · EQ 6.8 M · EQ_MODELO 6.8 M · 537 pasos
  - por modelo: sonnet-5-5 537p 49.2 M (eq_modelo 6.8 M)
  - piezas (7 distintas: ad1, ad2, ad3, ad4, ad5, ad6, ad7) · tokens por pieza: AD1 7.2 · AD2 1.2 · AD3 10.0 · AD4 3.7 · AD5 11.4 · AD6 1.8 · AD7 13.8
  - en qué: OTRO 24.4 M (50 %) · PIPELINE 12.2 M (25 %) · LEER_DOC 5.2 M (11 %) · LEER_OTRO 3.1 M (6 %) · CONTROL 2.9 M (6 %) · TEXTO 1.1 M (2 %) · CONFIG 0.2 M (0 %)
- FUERA del total: 30.6 M que nombran la tanda pero NO son editar/corregir/verificar (se informan, no suman)
  - OTRA 30.6 M · 2 agentes (plan de b-roll, Drive, entregas: producción fuera de editar): Flow H29 · PESTAÑA 1 (771534487) · a-roll ad1 b1 + ad3 B19 + descargas (f20411a1); Flow H29 · PESTAÑA 2 (771534527) · 11 b-roll ■ de ad3 con H29-AVATAR-c3 (f20411a1)
- COORDINADOR: 125.2 M (eq 18.8 M · eq_modelo 34.5 M) · 1 sesiones · 835 pasos
  - unidades: CRUDO 125.2 M · EQ 18.8 M · EQ_MODELO 34.5 M · 835 pasos
  - por modelo: opus-5-5 835p 125.2 M (eq_modelo 34.5 M)
  - sesiones: f20411a1 · ventana 2026-11-11 10:04 → 2026-11-11 21:01
  - por pedido: EDICION 120.5 M (96 %) · ESTADO 4.7 M (4 %)
  - en qué: OTRO 63.4 M (51 %) · LEER_DOC 31.1 M (25 %) · TEXTO 10.6 M (8 %) · PIPELINE 10.4 M (8 %) · LEER_OTRO 2.8 M (2 %) · DOC_OUT 2.7 M (2 %) · CONFIG 1.9 M (2 %) · CONTROL 1.5 M (1 %) · MAPEO 0.8 M (1 %)

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
