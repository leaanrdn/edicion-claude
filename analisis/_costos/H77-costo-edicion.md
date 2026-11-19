# H77 — costo de EDICIÓN en tokens de Claude (15-11 17:26 → 18-11 17:21)

**TOTAL 288.1 M tokens** (eq 43.4 M · eq_modelo 68.3 M) · 6 piezas → **48.0 M por pieza** · TOTAL = agentes + coordinador + verificación 4.2 M

- AGENTES: 91.2 M (eq 13.6 M · eq_modelo 13.6 M) · 16 agentes · 874 pasos
  - unidades: CRUDO 91.2 M · EQ 13.6 M · EQ_MODELO 13.6 M · 874 pasos
  - por modelo: sonnet-5-5 874p 91.2 M (eq_modelo 13.6 M)
  - piezas (6 distintas: ad1, ad2, ad3, ad4, ad5, ad6) · tokens por pieza: AD1 11.6 · AD2 9.6 · AD3 23.8 · AD4 9.0 · AD5 11.5 · AD6 25.7
  - en qué: OTRO 37.2 M (41 %) · PIPELINE 19.1 M (21 %) · LEER_DOC 15.3 M (17 %) · CONTROL 5.9 M (6 %) · TEXTO 4.2 M (5 %) · LEER_OTRO 3.4 M (4 %) · MAPEO 2.9 M (3 %) · CONFIG 2.4 M (3 %) · DOC_OUT 0.8 M (1 %)
- VERIFICACIÓN (agentes ANALISIS que nombran la tanda; suma al TOTAL, no a «por pieza»): 4.2 M (eq 0.8 M · eq_modelo 0.8 M) · 1 agentes · 40 pasos
- FUERA del total: 17.2 M que nombran la tanda pero NO son editar/corregir/verificar (se informan, no suman)
  - HERRAMIENTA 17.2 M · 1 agentes (scripts, extensiones y visuales con código (Opus): se cuentan como SISTEMA aunque nombren una pieza): banco de tomas UGC (desde H77) (cce9d78b)
- COORDINADOR: 192.8 M (eq 29.0 M · eq_modelo 54.0 M) · 11 sesiones · 1330 pasos
  - unidades: CRUDO 192.8 M · EQ 29.0 M · EQ_MODELO 54.0 M · 1330 pasos
  - por modelo: opus-5-5 1329p 192.8 M (eq_modelo 54.0 M) · <synthetic> 1p 0.0 M (eq_modelo 0.0 M)
  - sesiones: 0da8ece8, 30d473c9, 55b0c172, 572a2f82, 617181ca, 669843fd, 7e6a400d, bee2ef98, cce9d78b, e66b8cf3, e8f50986 · ventana 2026-11-15 17:26 → 2026-11-18 17:21
  - por pedido: EDICION 191.2 M (99 %) · REGLAS 1.5 M (1 %)
  - en qué: OTRO 84.2 M (44 %) · LEER_DOC 34.2 M (18 %) · TEXTO 34.1 M (18 %) · PIPELINE 16.7 M (9 %) · DOC_OUT 8.1 M (4 %) · LEER_OTRO 6.2 M (3 %) · CONFIG 5.3 M (3 %) · MAPEO 2.6 M (1 %) · CONTROL 1.5 M (1 %)

Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).
Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas.
