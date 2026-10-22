# Migración PLAYGROUND → VIGENTE (22-10) — inventario

Leandro 22-10 noche: «playground que no exista. revisá si las implementaciones buenas hicimos en playground pero en el
vigente no. quisiera ya migrar las implementaciones buenas al sistema vigente, y empezar a usar github para respaldos».
Comparación 3 vías: B = tag `base-playground-2026-10-21` (2389f61) · P = PLAYGROUND hoy · V = vigente hoy.
Repo git: raíz `C:/Users/user/Downloads/PLAYGROUND` (114 MB). ⚠ El trabajo 14-19/10 (HyperFrames P1-P4, recursos de
movimiento, placas azul v2, broll_generado) está SÓLO en la historia git (tag `trabajo-hasta-2026-10-20`, 352aea1):
`_pg/actualizar.py` borró 99 archivos el 20-10 → antes de borrar: `git -C PLAYGROUND bundle create <dest>.bundle --all`.

| # | mejora | archivos (PG) | en V | estado | pisa algo más nuevo de V | rec. |
|---|---|---|---|---|---|---|
| 1 | Cartel tamaño por renglón más largo (75 %, tope, ≤15, ≤3) | `scripts/comun/texto_estandar.py` (+154: partir_renglones, fs_cartel, info_cartel, --tabla) · `texto_pantalla.py` (+31, `--tamano-por-renglon` por defecto) · `scripts/analisis/hf_p_tamanos_cartel.py`, `hf_p_cartel_abc.py` | regla sí, código no | aprobada 22-10; piloto sin commit | SÍ (V texto_pantalla +467, texto_estandar +77) | MIGRAR portando a mano |
| 2 | Sub GRANDE/CHICO (`sub_tamano`, fs 134/100) | skill `subs.py` (+11) + `texto_estandar.fs_sub` | regla sí, código no | aprobada 22-10 | bajo; ⚠ ruta PLAYGROUND fija en el código | MIGRAR (portar) |
| 3 | Insert PEGADO + gate AVISO `insert_cerca` | `scripts/componer/espacio_insert.py` (nuevo) · `insert_recuadro.py` (--pegado, rc 2) · `insert_oido.py` (y auto) · `scripts/verificar/insert_cerca.py` (nuevo) · `cierre_pieza.py` (+9) | no | aprobada 22-10; muestra `MUESTRAS/HF-P-H46-ad9-insert-pegado.mp4` | SÍ (V `--fade` en inserts, cierre +52) | MIGRAR (portar) |
| 4 | Mínimo por tipografía | `scripts/comun/minimo_tipografia.py` (nuevo) | regla sí, script no | aprobada 22-10 | no | MIGRAR |
| 5 | Gate `cartel_caracteres` | `scripts/verificar/cartel_caracteres.py` (17389e5) | no (se superpone con cartel_max_renglones, texto_min_vs_sub, interlineado_cartel) | pedido 22-10; 47 piezas | no | MIGRAR + decidir enchufe |
| 6 | Tolerancia b-roll 2,6 s, 1 por video | `scripts/comun/tope_broll.py` (+28) · `scripts/verificar/broll_vs_reglas.py` (+6) | regla sí, código no | aprobada 20-10 | no (V=base) | MIGRAR |
| 7 | bajar_carpeta_drive con Docs y subcarpetas | `_pg/bajar_con_docs.py` | no | UPGRADE 21-10; H36 12/12 | no | MIGRAR a `scripts/drive/` |
| 8 | Análisis de texto de referencias 4 ejes + biblioteca 42 refs | `scripts/analisis/analizar_texto_referencia.py`, `biblioteca_texto_referencias.py` + `_pg/texto_ref/` (75 MB) + `analisis/_cache-referencias/*/_texto_ref/` (113 MB) | no | aprobado 20-10; hecho | no | MIGRAR |
| 9 | Banco-prompts: prompt de origen en el elegidor + `prompt_vs_vista` + eval --paralelo | `scripts/banco/elegir_broll.py` (+69), `prompt_origen.py`, `prompt_vs_vista.py`, `scripts/verificar/eval_elegir_broll.py`, `_pg/banco_prompts/` | no | EN PRUEBA (falta medición) | no (rutas de salida a cambiar) | PREGUNTAR |
| 10 | ONE-SHOT F0-F8 | `scripts/oneshot/*` (20) + ganchos en editar.py, build.py, split_aroll, tomas_founder, coherencia, qa_final_video, texto_vs_cara_final, tamano_texto, cierre_pieza | no | EN PRUEBA; 9 faltantes (INTEGRACION-LEEME §5); 11 fallas abiertas; sin ahorro aún | SÍ | NO por ahora; guardar |
| 11 | TIEMPOS por paso + auditorías | `scripts/estado/registro_pasos.py`, `tiempos_pasos.py`, `auditoria_tiempos.py`, `auditoria_agentes.py`, `estado_reno.py` (+42) | parcial | UPGRADE «no ahora» | parcial | PREGUNTAR |
| 12 | Tablero | `scripts/estado/tablero.py` + `_pg/tablero/` | no (V tiene reporte_estado/estado_pdf) | pendiente decisión | no | NO (guardar) |
| 13 | Excluir b-roll usado en otro FOUNDER en plan_broll | `scripts/banco/plan_broll.py` (+115) | parcial (V: `broll_reuso_founder.py --libres`) | sin dato | sí | NO / PREGUNTAR |
| 14 | HF-P1..P4 (true peak, limitador −1 dB, voz/música, toma despareja, sub colgado, transcripción basura, Remotion determinista, cue ±0,3 s, receta congelada, 7 gates carteles/zoom/whip…) | SÓLO git 352aea1 (~25 `scripts/verificar/*`, `congelar_receta.py`, `mezcla_hf.py`, `reglas/HF-P4-PLANIFICACION.md`, `analisis/hf/P1-P4-INFORME.md`) | no | 5 decisiones de Leandro abiertas (`RESULTADOS-HYPERFRAMES.md` §5) | archivos modificados: sí (base 14-10) | PREGUNTAR; guardar sí o sí |
| 15 | Recursos de movimiento (KENBURNS ✅, RISER ✅, REBOTE/CHIP/SLIDE a medias, mov_nucleo) | SÓLO git: `scripts/recursos/*` (21), `analisis/recursos/` | no | parados 19-10; RISER sin escuchar | no | PREGUNTAR; guardar |
| 16 | Placas AZUL v2 | SÓLO git: `remotion/src/Placas.tsx`, `anchos.ts` | no | a medias, sin muestras | sí | NO (guardar) |
| 17 | broll_generado.py + MUESTRAS/broll-generado-H39 | SÓLO git | no | sin dato | no | PREGUNTAR |
| — | Ya en V: velocidad (20-10), ruido blanco sonido_broll, plan_edicion, estado_reno H, palabra_min_s / REVELA SECO / aroll_escala | | sí | | | nada |
| — | Descartado: faster-whisper | | | 20-10 | | NO |

Skills: 108 seguidas, 101 iguales; 5 más nuevas en V (analizar-anuncio, composicion, edicion-aroll, renovacion SKILL.md, ratios_fuente.json); con cambio PG sólo `edicion-aroll/build.py` (ganchos ONE-SHOT) y `subs.py` (sub_tamano).

## Sin commitear en PG (22-10)
- 04:41-04:54 sesión banco-prompts: prompt_origen.py (R70-R75, 10S, parser tolerante), elegir_broll.py (ELEGIR_PO/PEDIDO/DUDOSO, VERSION_PROMPT v6), eval --paralelo, prompt_vs_vista.py, `_pg/banco_prompts/`.
- 15:08-16:05 sesión piloto HF: = ítems 1, 2, 3, 4 (+ `_RECETAS.md` +6, `_pg/pilotos.json`, `analisis/_cache/`).
- 17:22 IMPREVISTOS (+1, con cartel_caracteres).
- UPGRADES-PENDIENTES.md: 3 filas ya pasadas al vigente quedaron mal en «DESCARTADOS».

## Guardar antes de borrar
`.git` 114 MB (bundle, SÍ) · `MUESTRAS/` 848 MB (SÍ) · RESULTADOS-HYPERFRAMES.md, LEEME.md, `_pg/UPGRADES-PENDIENTES.md`, REGLAS-AGENTE.md, BRIEF-RECURSOS-MOVIMIENTO-19-10.md, _CHECKPOINT-HF.md (SÍ) · `_pg/oneshot/` 2 GB (los .md sí; corridas sólo si se retoma) · `_pg/tiempos/` 2 MB · `_pg/texto_ref/` 75 MB (+113 MB) · `_pg/banco_prompts/` · `_pg/tablero/` 13 MB · `_backup-motor/` · NO: `_pg/tmp` 422 MB, scratch_* ~370 MB, `_pg/_tmp/fw/`, copias de pilotos (~6 GB: R74, FOUNDER, R74-H16, FINAL CLAUDE), copias viejas de ERRORES/RECURSOS.
