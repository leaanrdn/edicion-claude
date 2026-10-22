# bench-local — siguiente sesión (14-10 16:20)

Plan: `~/.claude/plans/testea-todas-y-cada-glistening-matsumoto.md` · reglas: `_BRIEF.md` · estado por candidato: `_ARMADO.md`.

## ✅ Hecho
- Borrado FINAL CLAUDE (74 hooks con completo + 12 completos cuerpo viejo) · disco 54 GB libres (16:20).
- Armado: `scripts/analisis/bench_local.py` + `bench_verdad.py` + `bench_adaptadores.py` + `bench_comun.py` · `.venv-bench` ·
  verdades sintéticas en `_verdad/` · flag `--modelo` en elegir_broll/elegir_lote/eval (copia previa `_backup-motor/2026-10-14-bench-local/`).
- Smoke OK: todo salvo los 2 de abajo. Ya medido completo: ORB B1 48/48 · Farneback B2 60/60 · RapidOCR B4 0,95.

## ⏭ Falta
0. ⛔ ANTES de la 1.ª corrida (Leandro 14-10: «te pido que lo corras en algún momento y cuando quiera lo corto»):
   hoy `bench_local.trabajar` guarda el json de un candidato recién al TERMINARLO y borra pesos en `finally` → un corte
   pierde las filas en curso (Molmo2-8B = hasta 8 h) y un `taskkill` deja los pesos (hasta 32 GB) en disco.
   Arreglar (copia previa en `_backup-motor/`): (a) cada adaptador agrega fila a `<etapa>/<cand>.parcial.jsonl` y
   `--seguir` salta las filas hechas; (b) pesos de un candidato SIN terminar se conservan (no re-bajar) y se borran
   sólo al completarlo; al arrancar, limpiar huérfanos del manifiesto si faltan GB; (c) `--parar` = archivo
   `_PARAR` que el loop mira entre filas y sale limpio; (d) probarlo: cortar a mitad de un smoke y seguir.
   Al cortar, Leandro sólo dice «cortá» → `bench_local.py --parar` (o matar el proceso: igual no se pierde nada).
1. ✅ Smoke `c_qwen3_30b_a3b` (C OK) y `gemma26b` (A OK, C OK) terminados 14-10 ~16:30 · disco 57 GB libres.
   → TODOS los candidatos pasan el smoke salvo `sam3` (licencia).
2. SAM 3: Leandro acepta la licencia en huggingface.co/facebook/sam3 → smoke `sam3`.
3. **Decisión de Leandro:** corrida con Molmo2-8B (~26 h; 35-80 s/fila) o sin él (~17 h). Si «sin» → agregar `--excluir` a `bench_local.py`.
4. Lanzar de noche, sin ediciones en paralelo:
   `cd C:\Users\user\Downloads\EdicionClaude && set PYTHONUTF8=1 && .venv-voz\Scripts\python.exe scripts\analisis\bench_local.py --fondo --seguir`
   (log `_corrida.log`; se puede partir: `--solo C` una noche, el resto otra).
5. Al terminar: `bench_local.py --informe` → `analisis/MODELOS-LOCALES-MEDIDOS.md` + `Downloads/MUESTRA-MODELOS-LOCALES.md` (fácil) +
   memoria `bench-modelos-locales-en-curso.md` → «medidos» + PROPUESTA de defaults (no aplicar sin OK).
6. Pinokio (71 GB): lo borra Leandro (el arnés bloquea `rm -rf /c/pinokio`).
