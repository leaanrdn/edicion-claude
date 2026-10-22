# Pedido de Leandro (11-10 noche) — menú del editor de retoques para CUALQUIER video de EdicionClaude

> Cita: «el menú que concierna a cualquier video hecho con edicionclaude. por ejemplo
> "C:\Users\user\Downloads\MUESTRA-mentra-mercadolibre-p1-v6.mp4"»

**Qué entiendo:** el menú de arriba a la izquierda del editor de retoques (v19, hoy lista las piezas de UNA tanda: R74
ad2/ad3, ad5 en gris) tiene que poder abrir **cualquier video editado con el sistema**, no sólo los de la tanda exportada.
Ejemplo: `Downloads/MUESTRA-mentra-mercadolibre-p1-v6.mp4` (19,9 MB, 10-10 22:41).

## Lo que hay que averiguar primero (sesión nueva)
1. **De dónde sale ese mp4:** no hay carpeta `*mercado*` en `Downloads/` ni job.json que lo nombre (búsqueda rápida del
   11-10). Buscar el proyecto por el log de `entregar.py` / `_logs/` / sesiones del 10-10 (~22:40). Sin su `edit/`
   (job.json, master.ass, storyboard) el editor no tiene qué retocar.
2. **Qué necesita `exportar_editor.py` por pieza** (tramos, banco, mini, audio) y si sirve para un proyecto que no es
   `R<NN>/adN` (rutas fijas a la tanda).
3. **Índice global:** listar todos los proyectos con `edit/job.json` + su entregable (MUESTRA-/FINAL CLAUDE) → el menú
   agrupado por tanda/proyecto, con miniatura, duración y estado.

## Averiguado (sesión 11-10, 2.ª)
- El mp4 sale de **`Downloads/MAQUETA-1009/p1`** (v6 = `p1/edit/v6.mp4` = `titulos_marca.py` sobre `edit/av_nosubs.mp4`;
  config `p1/titulos_marca.json`: logo, 2 títulos, insert r68-ad6, subs de MARCA `master_palabras.ass` con colores).
- ⛔ Es **VO sobre b-roll (storyboard.json, 16 beats)**: `linea_tiempo._tl / broll_entregado` y `tramos_sentido.tramos`
  tiran `NoAplica: VO sobre b-roll (storyboard): fuera de alcance v1`. El editor (v1-v19) es SÓLO a-roll; los textos de
  marca no son presets/carteles. Cargarlo = un MODO VO nuevo (exportar + página + aplicar), no sólo el menú.

## ✅ Decisiones de Leandro (11-10 noche)
- **UNA sola página con todos los videos.** ⛔ NO cargarlos todos ahora: **cargar SÓLO
  `MUESTRA-mentra-mercadolibre-p1-v6.mp4`** (el menú queda preparado para sumar los demás después).
- Video sin datos de edición (sólo el mp4) → **en gris, «sin datos de edición»**.

## ➕ Pedido suelto de Leandro (11-10 noche, llegó por la sesión del Omni)
- «los inserts tienen su pista independiente, solo aparece cuando hay insert» → en la línea de tiempo del editor, los
  INSERTS van en una pista PROPIA (no mezclados con b-roll/a-roll), y esa pista se muestra SÓLO si la pieza tiene
  algún insert (sin inserts, no aparece).
  ✅ **HECHO 11-10 20:55 (V20c, sesión 1c)** en `scripts/artifact/plantilla_editor/index.html` + copiado a
  `Downloads/_EDITOR/index.html` (título «Editor de videos»); `R74/_editor/` sin tocar. Pista «Inserts» (◳) debajo de
  B-roll = `pistasVis()`: VO → capas `capa:true` (ins0, logo0); a-roll → b-roll `modo:"insert"` (pasar a Recuadro la hace
  aparecer, volver a Completa la saca). Siguen siendo elementos `broll` (mismo panel y contrato `cambios`, sin cambio en
  aplicar). Sin prefijo «INSERT ·» en el bloque. Prueba CDP (MAQUETA-p1 + R74 ad2/ad3, 1440×900 claro y 1280×720 oscuro):
  todo OK, consola vacía, sin scroll, la 9.ª pista entra. Copia previa `_backup-motor/2026-10-11-editor-pista-inserts/`.
  Publicar = la sesión del MODO VO (2e) republica la misma URL.

## ✅ HECHO (11-10)
V20 exportar `--global` + V20b aplicador VO + V20c pista Inserts. Página global https://claude.ai/artifact/AYeemkW1xTqDUnUDd86eCe
(v3). Cómo se aplica y qué no se soporta: `scripts/_RECETAS-MANUAL.md` § EDITOR DE RETOQUES (V20/V20b). Falta: sumar más
videos al menú y que el menú cargue piezas a-roll (hoy salen grises).

Estado del editor: `analisis/EDITOR-RETOQUES-PROGRESO.md` · memoria `editor-de-retoques-en-curso` · receta
`scripts/_RECETAS-MANUAL.md` § EDITOR DE RETOQUES. ⛔ Copia previa antes de tocar el motor (`_backup-motor/`).
