# Banco local de modelos — ARMADO (14-10) · smoke COMPLETO, todos OK (16:41)

## Qué quedó armado (todo en `scripts/analisis/`, venv propio `.venv-bench/`)
- `bench_local.py` — orquestador: etapas A, B1-B7, C · `--solo --candidato --seguir --seco --smoke --conservar --fondo --informe --lista`. Un candidato
  a la vez: mide disco (se detiene si quedarían < 20 GB), baja → mide → borra los pesos que bajó él (nunca lo que ya estaba en la caché).
  Resultado: `analisis/bench-local/<etapa>/<candidato>.json` (puntaje, n, s/fila, VRAM pico, GB, versión, comando) o `{"estado": no_entra|fallo|falta_licencia, motivo}`.
- `bench_verdad.py` (verdades sintéticas, semilla 14, `_verdad/`) · `bench_adaptadores.py` (23 adaptadores) · `bench_comun.py` (métricas, prompts).
- Flag `--modelo` (qwen3-8b · qwen3-30b-a3b · gemma-4-26b-a4b · gemma-4-e4b) en `elegir_broll.py`, `elegir_lote.py`, `eval_elegir_broll.py`. **Sin el flag todo igual.** Copia previa: `_backup-motor/2026-10-14-bench-local/`.
- Ya medidas de verdad: ORB B1 = 1,00 · Farneback B2 = 1,00 · RapidOCR B4 = 0,95.

## Smoke (2 filas) por candidato — tabla final
| candidato | smoke | notas |
|---|---|---|
| orb, farneback, raft, rapidocr, paddleocr, transnetv2, pyscenedetect_content/adaptive, sam2, whisper_medium/large_v3/turbo, parakeet_tdt_v3, florence2, owlv2, owlv2_large, grounding_dino_tiny, minicpmv45, internvl3_8b | ✅ | del turno anterior |
| e4b_gguf (B1,B2,B4,B5) | ✅ | 5,6 GB (ya en caché) · VRAM 4,2 GB · B4 = 1,0 tras `MLibre` (antes 0,0 por el json_schema) |
| qwen3vl8b (B) | ✅ | 11,5 GB · VRAM 6,0 GB · A ya medido |
| qwen3vl4b (A+B) | ✅ | VRAM 4,7 GB |
| smolvlm2 (A) · moondream2 (A) | ✅ | tras plantilla propia (`plantillas_llama/`); eran 400 por el marcador de imagen |
| molmo2_4b (A+B) | ✅ | 18,1 GB · VRAM 5,8 GB · 1-3 s/fila · fix `llm_int8_skip_modules` PROBADO |
| molmo2_8b (A+B) | ✅ pero LENTO | 32,3 GB · VRAM 7,05/8 GB (al límite) · **35-80 s/fila** · ~420 filas ≈ 8 h (4B: 0,6 h) |
| c_gemma_e4b (C) | ✅ | check del smoke corregido (`"clip"`, no `"clips"`) |
| c_qwen3_8b (C) | ✅ | 4,9 GB |
| c_qwen3_30b_a3b (C) · gemma26b (A+C) | ✅ | terminaron a las 16:41 (loop de 15:59, bajada lenta ~5 MB/s: ~40 min en total); `_smoke.json`: los dos «OK». Pesos borrados, 57 GB libres |
| sam3 real | 🔑 | `facebook/sam3` 403: Leandro acepta la licencia (huggingface.co/facebook/sam3); la corrida lo anota `falta_licencia` y sigue |

## Números para decidir
- **GB a bajar: ~122 GB, de a uno** (pico 32,3 GB = Molmo2-8B; pide ≥ 52 GB libres, hoy hay ~54).
- **Horas de máquina ≈ 26 h** con Molmo2-8B (A 256 filas × 80 s ≈ 5,7 h + B ≈ 2,5 h); **≈ 17 h sin él**. `bench_local.py --seco` ya usa 8,5 h / 0,6 h. Decisión pendiente: ¿correr el 8B? No hay flag `--excluir` (propuesta: agregarlo, o correr `--candidato` de a uno y saltarlo).
- No entran: GLM-5.x ~430 GB · DeepSeek-V4 ≥ 400 GB · Kimi K2.5 ~600 GB · Qwen3-235B ~142 GB · Qwen3-VL-235B ~143 GB (16 GB RAM + 8 GB VRAM).

## Comando exacto de la corrida larga (de noche, sin ediciones en paralelo; GPU única) — NO lanzada
```
cd C:\Users\user\Downloads\EdicionClaude && set PYTHONUTF8=1 && .venv-voz\Scripts\python.exe scripts\analisis\bench_local.py --fondo --seguir
```
Log `analisis/bench-local/_corrida.log`, uno por candidato en `_logs/`. Al terminar: `... bench_local.py --informe` → `_RESUMEN.json/.md`. Antes: limpiar `analisis/bench-local/*/_smoke/` (los smoke no cuentan).

## Imprevistos asentados (`IMPREVISTOS.md` 14-10 «bench-local», 8 filas) y recetas (`scripts/_RECETAS.md` § bench_local.py, `TOOLING.md`)
Molmo2-8B 32 GB · SAM 3 gated · verdad B4 contaminada · `banco_c2_qwen25vl` `next()` al importar (rompía TODO C3) · PaddleOCR `enable_mkldnn=False` · Molmo2 4-bit uint8 · SmolVLM2/Moondream2 sin marcador de imagen · B4 del E4B (`MLibre`).
**Falta una fila** (no agregada por tope): el check del smoke de la etapa C buscaba `"clips"` pero `elegir_broll.py --json` imprime `"clip"` (arreglado en `bench_local.paso_c`; los C marcaban «fallo» con el código 0).
Ningún default del sistema cambió. Pesos borrados al terminar cada smoke; queda `.venv-bench` y `~/.paddlex` (~0,3 GB).
