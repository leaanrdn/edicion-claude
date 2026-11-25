# H79 — costo de EDICIÓN en tokens de Claude (24-11 12:14 → 24-11 21:37)

**TOTAL 152.0 M tokens** (eq 21.9 M · eq_modelo 38.5 M) · 9 piezas → **16.9 M por pieza**

- AGENTES: 62.1 M (eq 9.3 M · eq_modelo 15.5 M) · 7 agentes · 544 pasos
  - unidades: CRUDO 62.1 M · EQ 9.3 M · EQ_MODELO 15.5 M · 544 pasos
  - por modelo: opus-5-5 544p 62.1 M (eq_modelo 15.5 M)
  - piezas (9 distintas: ad1, ad2, ad3, ad4, ad5, ad6, ad7, ad8, ad9) · tokens por pieza: AD1/AD2/AD3/AD5 12.4 · AD1/AD6 11.3 · AD2/AD3/AD5 10.0 · AD4 11.4 · AD5 5.4 · AD5/AD7/AD8/AD9 11.4 · AD6 0.2
  - agentes por pieza: 7 agentes / 9 piezas = 0,8 (alarma > 1,5) · pasadas: V1 24-11: 7 agentes (ad1 ×2, ad2 ×2, ad3 ×2, ad5 ×4, ad6 ×2)
  - en qué: OTRO 21.8 M (35 %) · LEER_DOC 18.3 M (29 %) · CONFIG 6.6 M (11 %) · PIPELINE 6.5 M (11 %) · TEXTO 4.2 M (7 %) · DOC_OUT 2.0 M (3 %) · LEER_OTRO 1.3 M (2 %) · MAPEO 0.7 M (1 %) · CONTROL 0.6 M (1 %)
- FUERA del total: 262.5 M que nombran la tanda pero NO son editar/corregir/verificar (se informan, no suman)
  - OTRA 262.5 M · 42 agentes (plan de b-roll, Drive, entregas: producción fuera de editar): H79 Flow directo A (01955be2); H79 Flow directo B (01955be2); H79 Flow directo B (01955be2); H79 Flow directo ÚNICO (01955be2) (+38)
- COORDINADOR: 89.9 M (eq 12.6 M · eq_modelo 23.0 M) · 7 sesiones · 668 pasos
  - unidades: CRUDO 89.9 M · EQ 12.6 M · EQ_MODELO 23.0 M · 668 pasos
  - por modelo: opus-5-5 668p 89.9 M (eq_modelo 23.0 M)
  - sesiones: 01955be2, 1b4081fa, 2203ea96, 3c294139, 5183d0e5, 63d768f4, c8b646b1 · ventana 2026-11-24 12:14 → 2026-11-24 21:37
  - por pedido: EDICION 87.8 M (98 %) · ESTADO 1.8 M (2 %) · ENTREGA 0.3 M (0 %)
  - en qué: OTRO 27.0 M (30 %) · TEXTO 21.7 M (24 %) · LEER_DOC 19.5 M (22 %) · DOC_OUT 8.0 M (9 %) · PIPELINE 6.0 M (7 %) · CONFIG 3.4 M (4 %) · LEER_OTRO 2.3 M (3 %) · CONTROL 1.5 M (2 %) · MAPEO 0.4 M (0 %)

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
