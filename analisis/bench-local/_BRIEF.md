# BRIEF — banco único de modelos y herramientas LOCALES (14-10)

Plan aprobado por Leandro: `~/.claude/plans/testea-todas-y-cada-glistening-matsumoto.md` (leer «Parte 3» ENTERA).
Objetivo: medir UNA vez cada candidato contra verdad conocida y dejarlo registrado para no volver a hacerlo nunca.

## Lo que ya existe (reusar, NO reescribir)
- Verdad R68: `analisis/verdad-referencias/R68-jj*.json` (+ `.md`); videos `Downloads/R68/_referencias/jj1..7.mp4`
  (también `referencias/verdad/`). Puntuar sistemas: `scripts/verificar/sistema_vs_auditoria.py`.
- Banco VLM: `scripts/analisis/banco_c3_llama.py <modelo> [tareas] [--motor cuda|vulkan]` (dict `MODELOS`: qwen25vl,
  qwen3vl8b, qwen3vl4b, minicpmv45/4/26, internvl3_8b/2b, smolvlm2, moondream2; `--gguf/--mmproj` para otros) →
  `analisis/verdad-referencias/_banco/C3/<modelo>_<tarea>.json` → `scripts/analisis/banco_c3_eval.py <modelo>...`.
  Gemma 26B: `scripts/analisis/banco_c2_llama.py` (hoy sólo muestras: completar tipo 128, transiciones 35, actividad 128).
- YA MEDIDOS (no repetir): e4b, gemma26b (muestras), qwen25vl, qwen3vl8b.
- Bajar/borrar pesos: `scripts/analisis/banco_c3_bajar.py bajar|borrar <repo>` (espera/corta por disco; usar piso 20).
- llama.cpp: CUDA `tools/llama-cuda/llama-server.exe` · Vulkan (winget) — ver `scripts/comun/llama_local.py`.
- GPU: `scripts/comun/gpu_lock.py` (TODO lo que cargue un modelo, dentro de `with gpu(...)`). RTX 4060 Ti 8 GB · RAM 16 GB.
- Instalado: TransNetV2 (`.venv-voz`), SAM2.1 tiny + RVM (`.venv-matanyone/env`), OpenCV Farneback (`shot_analysis.py`),
  RapidOCR, Whisper medium + large-v3 (`~/.cache/whisper`), large-v3-turbo (HF), faster-whisper, SigLIP, Gemma E4B.
- Criterio b-roll: `scripts/verificar/eval_elegir_broll.py analisis/auditoria-broll/R4.json analisis/auditoria-broll/_feedback_db/feedback [--correr]`
  (rerank Gemma E4B fijo en `scripts/banco/elegir_broll.py` vía `llama_local`; ~40-90 s/frase con `--correr`).
- Casos donde Gemma falló (medios en disco): emoji 👇 `FINAL CLAUDE/R70-ad3.mp4` 7,99-10,29 s (`R70/ad3/edit/textos.ass` l.17) ·
  zoom 1,20× `R70/ad2/edit/av_nosubs.mp4` + `Downloads/_CATALOGO-RECURSOS/movimiento.json` · dirección del rastro: mismo json +
  `_CATALOGO-RECURSOS/trabajo/movimiento/` · disolvencia R68 jj3 · H22 ad6 frasco `FOUNDER/FOUNDER-H22/ad6/edit/_compose/video_concat.mp4`.
- `medir_escala.py` (ORB) en `scripts/catalogo/`.

## Qué hay que ARMAR (no correr la tanda larga)
1. `scripts/analisis/bench_local.py` — orquestador: etapas A, B1-B7, C (ver tabla del plan); `--solo <etapa>`, `--candidato X`,
   `--seguir` (salta lo ya medido), `--seco` (lista lo que haría + GB a bajar). Un candidato a la vez; antes de cada uno
   `shutil.disk_usage` y **se detiene si quedan < 20 GB**; baja → mide → borra pesos (salvo `--conservar`). Resultado por
   candidato: `analisis/bench-local/<etapa>/<candidato>.json` (puntaje, n, s/fila, VRAM pico, GB disco, versión, comando,
   o `{"estado":"no_entra"|"fallo","motivo":...}`). `--informe` arma `analisis/bench-local/_RESUMEN.json` + tabla md.
2. Verdades SINTÉTICAS exactas (en `analisis/bench-local/_verdad/`, con su generador): B1 zoom (cuadros reales del banco
   escalados 1,00/1,05/1,10/1,20), B2 dirección (recorte móvil izq/der/arriba/abajo), B4 textos + emojis con
   `texto_estandar.py` (código conocido), B5 flechas/círculos dibujados + R68 `tipo`/`caja`, B6 PNG del producto con alfa
   pegado sobre una toma (máscara exacta, IoU). B7: audiolines de clips generados de una tanda en disco (texto del guión) → WER.
3. Adaptadores nuevos que escriben el mismo formato: Molmo2-8B y 4B (transformers 4-bit; si hay GGUF+mmproj oficial, por
   llama.cpp), Florence-2-large, OWLv2, Grounding DINO tiny, SAM 3 (`facebook/sam3`, gated: si 403 → anotar «falta aceptar
   licencia», seguir), RAFT (torchvision), PySceneDetect, PaddleOCR PP-OCRv5, Parakeet TDT 0.6B v3 (sherpa-onnx int8).
   Etapa C: flag `--modelo` en el rerank de `elegir_broll.py` (default = el actual, sin cambio de comportamiento) y
   candidatos Gemma E4B (base) · Qwen3-8B · Qwen3-30B-A3B · Gemma-4-26B-A4B (`--n-cpu-moe`; si no entra en RAM → «no_entra»).
   Mejor: cachear los candidatos de SigLIP una vez y re-rankear sólo el último paso por modelo.
4. Probar CADA adaptador con 2 filas (smoke). La corrida larga NO se lanza: dejar el comando exacto en el informe.

## Reglas
- ⛔ Copia previa ANTES de tocar `scripts/banco/elegir_broll.py` o `scripts/comun/llama_local.py`:
  `_backup-motor/2026-10-14-bench-local/` (copiar los archivos tal cual). No cambiar ningún default del sistema.
- ⛔ Nada de pip en Python312 global/usuario, `.venv-voz` ni `.venv-matanyone`: venv nuevo `EdicionClaude/.venv-bench/`
  (torch cu124 propio si hace falta; el de Python312 vive en el site de USUARIO y un venv no lo ve).
- ⛔ Ninguna ventana de consola: procesos en segundo plano con `scripts/sistema/sin_ventana.py`; nunca powershell desde Bash.
- ⛔ Archivos se editan con Edit/Write, nunca desde el shell (heredoc bloqueado por hook).
- ⛔ Frames NO se miran (ni vos ni Claude): todo se puntúa contra verdad con código.
- Disco hoy: ~72 GB libres. Piso 20 GB. Pinokio (71 GB) puede liberarse después (lo decide Leandro).
- Todo tropiezo → fila en `IMPREVISTOS.md` (≤550 car.) + `scripts/_RECETAS.md` (flags de `bench_local.py`).

## Entrega (informe final, corto)
`analisis/bench-local/_ARMADO.md`: qué quedó armado, smoke de cada adaptador (OK/fallo + motivo), GB a bajar en total,
tiempo estimado de la corrida larga, comando exacto para lanzarla, «Imprevistos asentados».
