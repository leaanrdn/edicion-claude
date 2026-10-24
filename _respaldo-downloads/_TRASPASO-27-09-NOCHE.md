# TRASPASO — 27-09 noche (reinicio de PC a las 19:37)

> Prompt para la sesión nueva: `Leé Downloads/_TRASPASO-27-09-NOCHE.md y seguí.`
> ⛔ Los 3 agentes que corrían MURIERON con el reinicio. No esperar a nadie: verificar en disco y relanzar.

## Prioridad de Leandro (27-09): NO FALLO > tokens > tiempo. Informar ⏱ de cada video al cerrarlo.

## CERRADO (no tocar)
- R65 c1-c7, R66 c1-c6: subs verdes par a par; costuras residuales ACEPTADAS por Leandro («dejalos así»).
- R67 c1, c2, c3, c4 entregados y verificados (c4: sub sobre el paciente de B-ROLL «no importa»).
- FOUNDER lejo1-7: **se dejan COMO ESTÁN** (Leandro). Entregas en FINAL CLAUDE: lejo1 16:48 · lejo4 16:58 · lejo5 17:05 ·
  lejo6 17:24 · lejo7 17:13 · lejo2/3 25-09. NO rehacer por la regla de minipausa.
- 5 PDF de presentación (R64, R65, R66, R67, FOUNDER) en Downloads + su .md.

## ✅ HECHO en la sesión de las 20:15 (27-09)
- 1 R67-c5 cerrado verde (costura 1→2, cartel, ledger) + subs kbold naranja (`"estilo":"5"`) — 21:07.
- R67-c2: b-roll de chispas → cerebro 3D con ondas, 3,0 s — 21:04. R66-c5 cartel a 21-29 px: ACEPTADO por Leandro.
- 2 `cierre_pieza.py` validado (5 piezas) + cartel faltante = ROJO + `capa_vs_persona` con apertura 3×3
  (falso rojo de R67-c4 por ruido); documentado TOOLING/RUNBOOK/editor.md.
- 3 FOUNDER: entregas intactas; la prueba de `rearmar_hook_founder` deja 1 cuadro rojo en adh4/adh7 → NO
  usar `--entregar` (cola FOUNDER + IMPREVISTOS).
- 5 factor de paralelo = ×1,5 con 2 pesados (memoria `reportar-tiempo-de-edicion`).
- Regla nueva: talking-head con ≤4 b-rolls → kbold/karaoke amarillo/naranja/azul por contraste.
- QUEDA: 4 (F, script croma-PIP desde config) y arreglar el 1 cuadro de `rearmar_hook_founder`.

## A VERIFICAR / TERMINAR (en este orden) — versión 19:37, ver arriba lo ya hecho
1. **R67-c5** — el agente entregó `FINAL CLAUDE/R67-c5.mp4` a las 19:35 pero NO llegó a reportar (probablemente corría
   el cierre). Brief = `Downloads/R67/c5/_FICHA.md` (decisiones del coordinador al final). Hacer: correr el cierre
   (`python scripts/verificar/cierre_pieza.py R67 c5` si ya funciona, si no los controles de la ficha, punto 7) y
   `capa_vs_persona.py` del cartel; si todo verde → cola de R67 en una línea + informar a Leandro con ⏱
   (arrancó 19:1x, entregó 19:35 — ver `R67/_HISTORIAL.md`). Si algo rojo → agente `editor` con la ficha.
2. **A · `scripts/verificar/cierre_pieza.py`** (creado 19:26, validación sin terminar). Tiene que: correr TODOS los
   controles de cierre en un paso y mostrar sólo lo rojo; paso `cierre` al final de `editar.py` (`--solo cierre`);
   control extra de minipausa en piezas con cambio de modo PIP (FOUNDER vigentes darán rojo: se aceptan, Leandro).
   Validar contra R67 c2/c3/c4, R65 ad5, R66 c5 (esperados en el brief original: ver el final de este archivo).
   Documentar en TOOLING/RUNBOOK/editor.md.
3. **E · `scripts/componer/rearmar_hook_founder.py`** (creado 19:25, validación sin terminar). SIN `--entregar`.
   Verificar que NINGÚN `FOUNDER/ALEJO-EDIT/adhN/edit/compose.json` ni `adhN/pip/*` quedó modificado por la prueba
   (comparar con `ALEJO-EDIT/_BACKUP-COMPOSE/` y `_BACKUP-PRE-ALINEADO-20260927/`; restaurar si hace falta) y que
   `sub_vs_cabeza_pip.py` sigue verde en los 7. La herramienta queda para el futuro.
4. **F · script de composición croma-PIP desde config** (como R67-c4) — NO se empezó. Hacerlo cuando 1-3 estén.
5. **Medir el factor de paralelo** (prometido a Leandro): el mismo paso pesado (p. ej. `qa_final_video` de R67-c2)
   una vez SOLO y otra con 2 procesos pesados en paralelo → factor real para corregir las estimaciones de tiempo.

## HECHO HOY EN EL SISTEMA (ya en disco, documentado)
- `editar.py --estado` exige frescura · `subs_vs_guion` rechaza declarar casi-homófonos · `build.py` número=palabra
  (caso 17 en test_cortes, batería verde) · `armar_job` banco de b-roll correcto · `qa_clips_generados` excluye mudos.
- Gates nuevos: `sub_vs_cabeza_pip.py`, `capa_vs_persona.py` (rembg; `--sin-caja` para PIP), `pausas_audio.py`.
- `mapear_pieza.py` (C, validado) · `ficha_pieza.py` (B) · `medir_karaoke_ref.py` · `costo_agentes.py` (auditoría).
- `subs.py`: paleta kbold por nombre (naranja·azul·amarillo·rosa·verde) · `cortes_forzados`.
- `alinear_modos_a_subs.py`: el cambio de modo PIP va en una MINIPAUSA real (regla de Leandro); `hook_pip_founder`
  pasa `cortes_forzados` al sub; `sub_y`/`sub_escala` por tramo.
- Agente `editor`: leer SÓLO la ficha si la trae · nada de bucles de espera · asentar todo imprevisto · reportar ⏱.

## PENDIENTE DE LEANDRO / MATERIAL
- R67 c6 (VO sobre b-roll): esperando clips. R67 c7 (placas): faltan imágenes.
- R64/R65/R66 `qa_reno` rojo retroactivo (reglas nuevas tras `--fijar`): declarar `YA GENERADO` — preguntar si se hace.

## Esperados de la validación de A (cierre_pieza)
R67-c2: subs verde; cuadro_intruso con residual 10,77-11,43 s (b-roll de chispas). R67-c3: capa_vs_persona verde
(inserts ≥39 px, cartel 120 px). R67-c4: cartel ≥59 px, placas verdes; subs vs paciente de b-roll NO cuenta.
R65-ad5: aire_bloques con el residual aceptado de 44,97 s. R66-c5: todo verde.
