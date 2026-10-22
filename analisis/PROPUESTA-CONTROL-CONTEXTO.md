# Control de contexto automático — propuesta APROBADA por Leandro (08-10), piloto pendiente

> ✅ **ARMADO 08-10** (sesión c578f039): `.claude/hooks/control_contexto.py` registrado (UserPromptSubmit · PostToolUse ·
> PreCompact · SessionStart «compact»), tope en `.claude/agents/editor.md` 0.ter, regla en
> `reglas/SISTEMA-Y-PROTOCOLO.md` § Control de contexto automático, fila en el LEDGER. Verificado: los hooks corren
> dentro de los subagentes (traen `agent_id`/`agent_type`); los agentes en curso sobreviven a `/compact` (6 de 6 en
> 0593267c y b2bdab36); la config se toma en caliente. Falta: PILOTO real y medir DESPUÉS.

> Para la sesión nueva que la arma. Seguir `analisis/OPTIMIZAR-FRAMEWORK.md`: base medida (abajo) → armar → piloto → medir DESPUÉS → fila en `analisis/OPTIMIZACIONES-LEDGER.md`.
> OK de Leandro 08-10: «OK, en sesión nueva».

## Problema (medido 08-10)
- Gasto = pasos × contexto releído. Cortar a ~100 pasos existía como regla (CLAUDE.md «Lo repetitivo va a LOCAL») pero **nada lo mide**: sesión `b2bdab36` (correcciones FOUNDER R4) 364 pasos del coordinador, 140 M, ~385 k por paso; sesión `95cb2a1b` 124 pasos, 26 M, contexto 117 k → 306 k.
- Base de una sesión = **117 k** (system + CLAUDE.md 99 kB + MEMORY.md 20 kB + herramientas) = **56 %** del gasto de `95cb2a1b`. (Achicar CLAUDE.md es OTRA optimización, no ésta; proponerla aparte.)
- Día 08-10: 897,6 M en total (agentes Sonnet 627 M · Opus 270 M); `b2bdab36` = 656 M (73 %).
- El checkpoint ya existe pero es MANUAL (`reglas/SISTEMA-Y-PROTOCOLO.md` § «Corte de sesión, pausa y checkpoint», 07-10).

## Qué armar (3 piezas, todo local, 0 tokens salvo la línea inyectada)
1. **`.claude/hooks/control_contexto.py`** (UserPromptSubmit; registrar en `.claude/settings.json` junto a `protocolo_renovacion.py` — usar la skill `update-config`). Lee `transcript_path` del input del hook → contexto del ÚLTIMO paso (input + cache_creation + cache_read del último mensaje assistant, deduplicado por message.id) y cantidad de pasos.
   - < ~200 k y < 80 pasos: no imprime nada.
   - ≥ ~200 k o ≥ 80 pasos: 1 línea «planificá el corte en el próximo punto seguro (contexto N k, P pasos)».
   - ≥ ~250 k o ≥ 100 pasos: orden «en el próximo PUNTO SEGURO: checkpoint + corte» (ver 2).
   - Umbrales en un solo lugar (constantes arriba del script) para ajustarlos tras el piloto.
2. **Punto seguro y cómo se corta**
   - Nunca con `editar.py` / render / `--aplicar` corriendo: esperar a que termine el paso.
   - Con agentes en curso → `/compact` (lo pide Leandro; Claude no puede compactar solo) — ⚠ VERIFICAR en el piloto que los agentes en background sobreviven a `/compact` y que sus avisos siguen llegando. Sin agentes → sesión nueva (arranca con la cola `_SIGUIENTE-SESION.md` + `scripts/estado/estado_reno.py`).
3. **No perder nada**
   - **PreCompact hook** (`.claude/hooks/antes_de_compactar.py`): escribe `<proyecto>/_CHECKPOINT-<fecha-hora>.md` con lo que se pueda sacar del disco (estado_reno de la tanda nombrada en la sesión) y le recuerda a Claude completar la fila por agente (id · pedido · backup · cómo saber si terminó).
   - **Agente `editor`** (`.claude/agents/editor.md`): tope propio ~150 pasos → deja `_INFORME.json` PARCIAL («quedé en el paso X, falta Y») y termina; el coordinador lanza uno nuevo con ese parcial en la ficha (no relanzar desde cero). Verificar si los hooks del proyecto corren también dentro de los subagentes; si no, el tope va en la definición.

## Piloto y medición
- Probar el hook sobre el transcript de `95cb2a1b` (`~/.claude/projects/c--Users-user-Downloads-EdicionClaude/95cb2a1b-1737-4bc1-b9a8-d5ea66ff6e06.jsonl`): debe avisar en el paso ~80 y ordenar en ~100.
- Piloto real: la próxima sesión de edición/corrección con agentes. Medir con la cuenta de la casa (log de la sesión: input + cache_write + cache_read + output; `costo_edicion.py` / `costo_edicion_tanda.py`), NO con el contador del arnés.
- Esperado (ESTIMADO, sin medir): coordinador ~40-50 % menos (promedio de ~385 k → ~200 k por paso).
- Al cerrar: fila en `OPTIMIZACIONES-LEDGER.md` + asentar con `scripts/sistema/asentar_regla.py` (CLAUDE.md una línea CORTA · `reglas/SISTEMA-Y-PROTOCOLO.md` · recordatorio · IMPREVISTOS si hubo falla) + TOOLING.
