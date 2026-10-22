# -*- coding: utf-8 -*-
"""BANCO C3 - cualquier VLM en GGUF (llama.cpp llama-server) contra EXACTAMENTE las mismas tareas que Qwen2.5-VL / Gemma (banco_c2_qwen25vl.py).

    PYTHONUTF8=1 .venv-voz/Scripts/python.exe scripts/analisis/banco_c3_llama.py <modelo> <tarea>... [--motor cuda|vulkan|cuda,vulkan] [--tok 0|1]
                                                                                 [--ngl N] [--ctx N] [--extra "..."] [--prueba] [--sufijo X]
    modelo : clave de MODELOS (abajo; va PRIMERO) o cualquier nombre + `--gguf RUTA --mmproj RUTA [--dyn 1]` (--dyn 1 = resolución dinámica)
    tareas : overlays (26) · overlays2 (los mismos con DOS cuadros) · transiciones (35) · tipo (128) · actividad (128); sin tarea = las 5
    motor  : cuda = tools/llama-cuda (b8642, CUDA 12.4) · vulkan = WinGet (b8642); `--motor cuda,vulkan` corre los dos con UNA toma del candado
    --tok 1: tokens por imagen = los de la Gemma E4B (280/140/140/70, min=max; sólo modelos con resolución dinámica: Qwen-VL). Sin --tok no se pasa.

Reusa de banco_c2_qwen25vl las MISMAS preguntas, imágenes, filas, gramática de letras + top_logprobs=20 y json_schema (actividad); sólo cambia el
modelo y el motor. TODA la sesión del servidor va dentro de scripts/comun/gpu_lock.py y se cierra al terminar (sólo el PID que abrimos).
Salidas: _banco/C3/<modelo>_<tarea>.json (filas + segundos_total + s_por_fila + info_carga con VRAM pico y comando) · puntuar con banco_c3_eval.py.
"""
import json
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, os.path.dirname(__file__))
import banco_c_comun as C  # noqa: E402
import banco_c2_qwen25vl as Q  # noqa: E402

RAIZ = C.RAIZ
SALIDA3 = C.VERDAD / "_banco" / "C3"
HF = Path(os.path.expanduser("~/.cache/huggingface/hub"))
# MISMA versión (b8642) en los dos: sólo cambia el backend. El zip b11351 (llama.exe/llama-server.exe de 104 KB, lanzadores sin firma) se BORRÓ solo de
# disco a los minutos de ejecutarlo (¿antivirus?) y el servidor moría con código 0 → IMPREVISTOS §5.
MOTORES = {"cuda": RAIZ / "tools" / "llama-cuda" / "llama-server.exe",
           "vulkan": Q.LLAMA}
PUERTO = 8103
TOKENS_GEMMA = Q.TOKENS_GEMMA
# clave -> (repo HF con '--', glob del gguf, glob del mmproj, resolución dinámica (acepta --image-min/max-tokens))
MODELOS = {
    "qwen25vl": ("ggml-org--Qwen2.5-VL-7B-Instruct-GGUF", "Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf", "mmproj-Qwen2.5-VL-7B-Instruct-f16.gguf", True),
    "qwen3vl8b": ("Qwen--Qwen3-VL-8B-Instruct-GGUF", "Qwen3VL-8B-Instruct-Q4_K_M.gguf", "mmproj-Qwen3VL-8B-Instruct-F16.gguf", True),
    "qwen3vl4b": ("Qwen--Qwen3-VL-4B-Instruct-GGUF", "Qwen3VL-4B-Instruct-Q4_K_M.gguf", "mmproj-Qwen3VL-4B-Instruct-F16.gguf", True),
    "minicpmv45": ("openbmb--MiniCPM-V-4_5-gguf", "ggml-model-Q4_K_M.gguf", "mmproj-model-f16.gguf", False),
    "minicpmv4": ("openbmb--MiniCPM-V-4-gguf", "ggml-model-Q4_K_M.gguf", "mmproj-model-f16.gguf", False),
    "minicpmv26": ("openbmb--MiniCPM-V-2_6-gguf", "ggml-model-Q4_K_M.gguf", "mmproj-model-f16.gguf", False),
    "internvl3_8b": ("ggml-org--InternVL3-8B-Instruct-GGUF", "InternVL3-8B-Instruct-Q4_K_M.gguf", "mmproj-InternVL3-8B-Instruct-f16.gguf", False),
    "internvl3_2b": ("ggml-org--InternVL3-2B-Instruct-GGUF", "InternVL3-2B-Instruct-Q4_K_M.gguf", "mmproj-InternVL3-2B-Instruct-f16.gguf", False),
    "smolvlm2": ("ggml-org--SmolVLM2-2.2B-Instruct-GGUF", "SmolVLM2-2.2B-Instruct-Q4_K_M.gguf", "mmproj-SmolVLM2-2.2B-Instruct-f16.gguf", False),
    "moondream2": ("ggml-org--moondream2-20250414-GGUF", "moondream2-text-model-f16_ct-vicuna.gguf", "moondream2-mmproj-f16-20250414.gguf", False),
}


PLANTILLAS_PROPIAS = {"SmolVLM2": "smolvlm2.jinja", "moondream2": "vicuna.jinja"}   # fragmento del nombre del gguf -> plantilla en plantillas_llama/


def rutas(clave, argv):
    if "--gguf" in argv:
        g = Path(argv[argv.index("--gguf") + 1])
        m = Path(argv[argv.index("--mmproj") + 1])
        return g, m, "--dyn" in argv and argv[argv.index("--dyn") + 1] == "1"
    repo, gg, mm, dyn = MODELOS[clave]
    snap = HF / f"models--{repo}" / "snapshots"
    return next(snap.glob("*/" + gg)), next(snap.glob("*/" + mm)), dyn


def lanzar(exe, gguf, mmproj, tok, ngl, ctx, extra, log_path):
    cmd = [str(exe), *(["serve"] if exe.name == "llama.exe" else []), "-m", str(gguf), "--mmproj", str(mmproj), "-ngl", str(ngl), "-c", str(ctx), "-np", "1", "-fa", "on",
           "--port", str(PUERTO), "--host", "127.0.0.1", "--no-warmup", *extra]
    if tok:
        cmd += ["--image-min-tokens", str(tok), "--image-max-tokens", str(tok)]
    # 14-10: SmolVLM2 y Moondream2 con su plantilla de fábrica devuelven 400 «number of bitmaps (1) does not match number of markers (0)» (la plantilla no emite
    # el marcador de imagen de llama-server). Plantilla propia que sí lo deja pasar (`plantillas_llama/`).
    for clave_gguf, plantilla in PLANTILLAS_PROPIAS.items():
        if clave_gguf.lower() in Path(gguf).name.lower() and "--chat-template-file" not in extra:
            cmd += ["--jinja", "--chat-template-file", str(Path(__file__).with_name("plantillas_llama") / plantilla)]
    SALIDA3.mkdir(parents=True, exist_ok=True)
    log = open(log_path, "w", encoding="utf8")
    t0 = time.perf_counter()
    pr = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT)
    pico = Q.Pico(pr.pid)
    pico.start()
    for _ in range(900):
        if pr.poll() is not None:
            log.flush()
            cola = Path(log_path).read_text(encoding="utf8", errors="replace")[-600:]
            raise RuntimeError(f"el servidor murió (código {pr.returncode:#x}); ver {log_path}\n...{cola}")
        try:
            if urllib.request.urlopen(Q.URL + "/health", timeout=2).status == 200:
                break
        except Exception:  # noqa: BLE001
            time.sleep(1)
    else:
        pr.terminate()
        raise RuntimeError("el servidor no quedó listo en 15 min")
    return pr, pico, cmd, round(time.perf_counter() - t0, 1)


def reiniciar_pico(pico):
    pico.vram = pico.rss = 0.0
    pico.libre = 1e9


def main(argv):
    def arg(n, d, tipo=str):
        return tipo(argv[argv.index(n) + 1]) if n in argv else d
    motor = arg("--motor", "cuda")
    ngl, ctx = arg("--ngl", 99, int), arg("--ctx", 8192, int)
    extra = arg("--extra", "").split()
    suf = arg("--sufijo", "")
    clave = argv[0]
    gguf, mmproj, dyn = rutas(clave, argv)
    quiero = [a for a in argv if a in Q.TAREAS] or list(Q.TAREAS)
    if "--prueba" in argv:
        quiero = ["__prueba__"]
    usa_tok = dyn and arg("--tok", "1") == "1"
    tam_gb = round((gguf.stat().st_size + mmproj.stat().st_size) / 2**30, 2)
    Q.URL = f"http://127.0.0.1:{PUERTO}"
    por_tok = {}
    for q in quiero:
        por_tok.setdefault(TOKENS_GEMMA.get(q, 140) if usa_tok else 0, []).append(q)
    motores = motor.split(",")      # varios motores = UNA sola toma del candado (ej. --motor cuda,vulkan,vulkan_viejo); sufijo automático _<motor>
    # espera=0.05: el candado no hace cola y otros agentes lo sueltan y retoman en milisegundos; con 0,5 s de sondeo no se lo gana nunca
    with C.gpu(f"llama {clave} {motor} banco C3 " + ",".join(quiero), espera=0.05):
        for mo in motores:
            suf_m = suf + (f"_{mo}" if len(motores) > 1 else "")
            log_path = SALIDA3 / f"_server_{clave}{suf_m}.log"
            for tok, qs in por_tok.items():
                try:
                    pr, pico, cmd, carga = lanzar(MOTORES[mo], gguf, mmproj, tok, ngl, ctx, extra, log_path)
                except RuntimeError as e:
                    print(f"FALLA al lanzar {clave} con {mo}: {e}", flush=True)
                    continue
                try:
                    print(f"[{mo}] servidor listo en", carga, "s:", " ".join(cmd), flush=True)
                    if qs == ["__prueba__"]:
                        from PIL import Image
                        import banco_c_gemma_v2 as V
                        im = Image.open(next((C.CACHE / "frames").glob("*.jpg"))).convert("RGB")
                        for _ in range(3):
                            t0 = time.perf_counter()
                            print(Q.M.elegir(None, None, [im], V.MEZCLA_PROMPT, ["A", "B"]), round(time.perf_counter() - t0, 2), "s", flush=True)
                        print(Q.M.preguntar(None, None, [im], V.ACT_PROMPT.format(n=1)))
                        print(pico.resumen())
                        continue
                    # 1ª llamada aparte (shaders/kernels, --no-warmup): se mide y NO entra en los s por fila (igual para todos los modelos y motores)
                    from PIL import Image
                    import banco_c_gemma_v2 as V
                    im0 = Image.open(next((C.CACHE / "frames").glob("*.jpg"))).convert("RGB")
                    tw = time.perf_counter()
                    try:
                        Q.M.elegir(None, None, [im0], V.MEZCLA_PROMPT, ["A", "B"])
                    except Exception as e:  # noqa: BLE001
                        print(f"FALLA en la 1ª llamada ({clave} {mo}): {type(e).__name__}: {str(e)[:300]}", flush=True)
                        continue
                    primera = round(time.perf_counter() - tw, 1)
                    print(f"[{mo}] 1ª llamada {primera}s", flush=True)
                    for q in qs:
                        reiniciar_pico(pico)
                        t1 = time.perf_counter()
                        try:
                            filas = Q.TAREAS[q]()
                        except Exception as e:  # noqa: BLE001
                            print(f"FALLA {clave} {mo} {q}: {type(e).__name__}: {str(e)[:300]}", flush=True)
                            break
                        seg = round(time.perf_counter() - t1, 1)
                        info = {"modelo": f"{clave} ({gguf.name} + {mmproj.name})", "motor": f"llama.cpp {mo}", "tamano_disco_gb": tam_gb,
                                "tokens_por_imagen": tok or "propio del modelo", "segundos_carga": carga, "primera_llamada_s": primera,
                                "comando": " ".join(cmd),
                                **pico.resumen()}
                        obj = {"filas": filas, "segundos_total": seg, "s_por_fila": round(seg / max(len(filas), 1), 2), "info_carga": info}
                        (SALIDA3 / f"{clave}{suf_m}_{q}.json").write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf8")
                        print(f"[{mo}] {q}: {len(filas)} filas en {seg}s ({seg / max(len(filas), 1):.2f} s/fila) {pico.resumen()}", flush=True)
                finally:
                    Q.cerrar(pr, pico)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
