# H70 — costo de EDICIÓN en tokens de Claude (06-11 18:59 → 10-11 21:10)

**TOTAL 295.4 M tokens** (eq 46.7 M · eq_modelo 79.2 M) · 7 piezas → **42.2 M por pieza**

- AGENTES: 52.3 M (eq 8.2 M · eq_modelo 8.2 M) · 9 agentes · 427 pasos
  - unidades: CRUDO 52.3 M · EQ 8.2 M · EQ_MODELO 8.2 M · 427 pasos
  - por modelo: sonnet-5-5 427p 52.3 M (eq_modelo 8.2 M)
  - piezas (7 distintas: ad1, ad2, ad3, ad4, ad5, ad6, ad7) · tokens por pieza: ?(+ H71 · prompts de b-rol) 4.7 · AD1 4.8 · AD2 5.0 · AD3 2.8 · AD4 13.5 · AD5 4.8 · AD6 9.8 · AD7 6.9
  - en qué: PIPELINE 18.2 M (35 %) · OTRO 12.5 M (24 %) · LEER_DOC 11.5 M (22 %) · CONTROL 5.6 M (11 %) · TEXTO 2.1 M (4 %) · LEER_OTRO 1.2 M (2 %) · CONFIG 0.7 M (1 %) · MAPEO 0.4 M (1 %)
- FUERA del total: 151.5 M que nombran la tanda pero NO son editar/corregir/verificar (se informan, no suman)
  - OTRA 151.5 M · 5 agentes (plan de b-roll, Drive, entregas: producción fuera de editar): Flow H70 ad4 (Pixar) · generación + descargas (f20411a1); H70 ad6 descargas + H70 ad7 generación en Google Flow (f20411a1); Flow H70 ad5 · reintentos + B7 + descargas (f20411a1); Flow H70 ad5 (Pixar con VO) · 15 b-roll · generación + descargas (f20411a1) (+1)
- COORDINADOR: 243.1 M (eq 38.5 M · eq_modelo 71.0 M) · 3 sesiones · 1634 pasos
  - unidades: CRUDO 243.1 M · EQ 38.5 M · EQ_MODELO 71.0 M · 1634 pasos
  - por modelo: opus-5-5 1634p 243.1 M (eq_modelo 71.0 M)
  - sesiones: 5c2dc60b, da2bc1fa, f20411a1 · ventana 2026-11-06 18:59 → 2026-11-10 21:10
  - por pedido: EDICION 196.8 M (81 %) · ENTREGA 31.3 M (13 %) · ESTADO 12.4 M (5 %) · COSTO 2.6 M (1 %)
  - en qué: OTRO 124.9 M (51 %) · LEER_DOC 68.1 M (28 %) · TEXTO 15.9 M (7 %) · PIPELINE 9.1 M (4 %) · LEER_OTRO 8.2 M (3 %) · CONFIG 7.6 M (3 %) · DOC_OUT 6.7 M (3 %) · MAPEO 2.5 M (1 %) · CONTROL 0.1 M (0 %)

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
