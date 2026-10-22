# -*- coding: utf-8 -*-
"""BANCO C2 - Qwen2.5-VL-7B-Instruct (GGUF Q4_K_M + mmproj f16) con llama.cpp (llama-server, Vulkan) contra las MISMAS tareas que la Gemma E4B.

    PYTHONUTF8=1 .venv-voz/Scripts/python.exe scripts/analisis/banco_c2_qwen25vl.py <tarea>... [--gb] [--ngl N] [--prueba]
    tareas: overlays (26 candidatos) · overlays2 (los mismos con DOS cuadros: fondo movido, ¿el texto queda fijo?) · transiciones (35 = mezcla3)
            tipo (128 planos = tipo3r) · actividad (128 planos)
    --gb : tokens por imagen = los de la Gemma E4B (280/140/140/70; Qwen: min=max). Sin --gb: resolución nativa (dinámica) de Qwen2.5-VL.

Reusa de banco_c_gemma_v2 las MISMAS preguntas, imágenes y filas; `elegir` pide UN token con la respuesta FORZADA por gramática a las letras
válidas y top_logprobs=20 (probabilidades de cada letra, como los logits de la E4B); `preguntar` (actividad) usa json_schema.
TODA la sesión del servidor va dentro de scripts/comun/gpu_lock.py y se cierra al terminar (sólo el PID que abrimos).
Salidas: _banco/C2/qwen25vl_<tarea>[_gb].json (mismo formato de filas) · puntuar con banco_c2_qwen25vl_eval.py.
"""
import base64
import io
import json
import math
import os
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, os.path.dirname(__file__))
import banco_c_comun as C  # noqa: E402
import banco_c_gemma_v2 as V  # noqa: E402

SALIDA2 = C.VERDAD / "_banco" / "C2"
LLAMA = Path(r"C:/Users/user/AppData/Local/Microsoft/WinGet/Packages/ggml.llamacpp_Microsoft.Winget.Source_8wekyb3d8bbwe/llama-server.exe")
SNAP = Path(os.path.expanduser("~/.cache/huggingface/hub/models--ggml-org--Qwen2.5-VL-7B-Instruct-GGUF/snapshots"))
GGUF = next(SNAP.glob("*/Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf"), None)   # 14-10: con los pesos borrados el import de TODO el banco C3 reventaba (StopIteration)
MMPROJ = GGUF.parent / "mmproj-Qwen2.5-VL-7B-Instruct-f16.gguf" if GGUF else None
PUERTO = 8097
URL = f"http://127.0.0.1:{PUERTO}"
TOKENS_GEMMA = {"overlays": 280, "overlays2": 280, "transiciones": 140, "tipo": 140, "actividad": 70}

OV2_PROMPT = """Las imágenes 1 y 2 son dos cuadros del MISMO plano de un video, tomados en momentos distintos; en ellos el fondo o la escena se movió. En los dos hay un recuadro ROJO en la MISMA posición de la pantalla, alrededor de un texto detectado («{txt}»). La imagen 3 es un recorte ampliado de ese recuadro con contexto.
¿El texto queda FIJO en la misma posición de la pantalla aunque el fondo se movió (título, rótulo, globo o sello agregado por la edición), o se mueve junto con la escena porque está escrito SOBRE un objeto (caja, envase, frasco, lámina, póster, pizarra, pantalla, libro)? Si es una frase corta al pie del cuadro que sigue el habla, es un subtítulo. Respondé SOLO una letra:
A = fijo, agregado por la edición
B = escrito sobre un objeto de la escena (se mueve con él)
C = es un subtítulo del habla"""


def vram_usada():
    r = subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"], capture_output=True, text=True)
    return float(r.stdout.strip().splitlines()[0])


class Pico(threading.Thread):
    """Muestrea cada 0,5 s la VRAM de toda la GPU, el RSS del servidor y la RAM libre del sistema."""

    def __init__(self, pid):
        super().__init__(daemon=True)
        import psutil
        self.p = psutil.Process(pid)
        self.ps = psutil
        self.base = vram_usada()
        self.vram = self.rss = 0.0
        self.libre = 1e9
        self.vivo = True

    def run(self):
        while self.vivo:
            try:
                self.vram = max(self.vram, vram_usada())
                self.rss = max(self.rss, self.p.memory_info().rss / 2**20)
                self.libre = min(self.libre, self.ps.virtual_memory().available / 2**20)
            except Exception:  # noqa: BLE001
                pass
            time.sleep(0.5)

    def resumen(self):
        return {"vram_base_mib": self.base, "vram_pico_mib": self.vram, "vram_servidor_pico_gb": round((self.vram - self.base) / 1024, 2),
                "rss_servidor_pico_gb": round(self.rss / 1024, 2), "ram_libre_min_gb": round(self.libre / 1024, 2)}


def lanzar(tok, ngl, extra=()):
    cmd = [str(LLAMA), "-m", str(GGUF), "--mmproj", str(MMPROJ), "-ngl", str(ngl), "-c", "6144", "-np", "1", "-fa", "on",
           "--port", str(PUERTO), "--host", "127.0.0.1", "--no-warmup", *extra]
    if tok:
        cmd += ["--image-min-tokens", str(tok), "--image-max-tokens", str(tok)]
    SALIDA2.mkdir(parents=True, exist_ok=True)
    log = open(SALIDA2 / "_server_qwen25vl.log", "w", encoding="utf8")
    t0 = time.perf_counter()
    pr = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT)
    pico = Pico(pr.pid)
    pico.start()
    for _ in range(1200):
        if pr.poll() is not None:
            raise RuntimeError("el servidor murió; ver _banco/C2/_server_qwen25vl.log")
        try:
            if urllib.request.urlopen(URL + "/health", timeout=2).status == 200:
                break
        except Exception:  # noqa: BLE001
            time.sleep(1)
    else:
        pr.terminate()
        raise RuntimeError("el servidor no quedó listo en 20 min")
    return pr, pico, cmd, round(time.perf_counter() - t0, 1)


def cerrar(pr, pico):
    pico.vivo = False
    pr.terminate()
    try:
        pr.wait(30)
    except subprocess.TimeoutExpired:
        pr.kill()


def b64(im):
    b = io.BytesIO()
    im.save(b, format="JPEG", quality=92)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def pedir(imagenes, texto, extra):
    cont = [{"type": "image_url", "image_url": {"url": b64(im)}} for im in imagenes] + [{"type": "text", "text": texto}]
    cuerpo = {"messages": [{"role": "user", "content": cont}], "temperature": 0, "cache_prompt": False, **extra}
    rq = urllib.request.Request(URL + "/v1/chat/completions", json.dumps(cuerpo).encode(), {"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(rq, timeout=900).read())


class M:
    """Mismo contrato que banco_c_gemma_modelo (elegir / preguntar), pero contra llama-server."""

    @staticmethod
    def elegir(modelo, proc, imagenes, texto, opciones, max_soft_tokens=None):
        gram = "root ::= " + " | ".join(f'"{o}"' for o in opciones)
        r = pedir(imagenes, texto, {"max_tokens": 1, "logprobs": True, "top_logprobs": 20, "grammar": gram})
        tops = r["choices"][0]["logprobs"]["content"][0]["top_logprobs"]
        lp = {o: -1e9 for o in opciones}
        for t in tops:
            k = t["token"].strip()
            if k in lp:
                lp[k] = max(lp[k], t["logprob"])
        m = max(lp.values())
        if m < -1e8:
            raise RuntimeError("ninguna letra en el top-20: " + json.dumps([t["token"] for t in tops], ensure_ascii=False))
        z = sum(math.exp(v - m) for v in lp.values())
        p = {o: round(math.exp(v - m) / z, 4) for o, v in lp.items()}
        return max(p, key=p.get), p

    @staticmethod
    def preguntar(modelo, proc, imagenes, texto, max_nuevos=150, max_soft_tokens=None):
        esq = {"type": "object", "properties": {"descripcion": {"type": "string", "maxLength": 90}}, "required": ["descripcion"]}
        r = pedir(imagenes, texto, {"max_tokens": 60, "response_format": {"type": "json_schema", "json_schema": {"name": "d", "strict": True,
                                                                                                                "schema": esq}}})
        try:
            return json.loads(r["choices"][0]["message"]["content"])["descripcion"].strip(), r["usage"]["prompt_tokens"]
        except Exception:  # noqa: BLE001
            return r["choices"][0]["message"]["content"].strip(), r["usage"]["prompt_tokens"]


def segundo_cuadro(ref, g):
    """Otro cuadro del mismo grupo (dentro de [t0,t1]) donde el FONDO (fuera de la caja del texto) más cambió respecto del primero."""
    import numpy as np
    from PIL import Image
    a = np.asarray(Image.open(g["cuadro"]).convert("L").resize((108, 192)), dtype=np.float32)
    x0, y0, x1, y1 = g["caja"]
    mask = np.ones_like(a, dtype=bool)
    mask[int(y0 * 192):int(y1 * 192) + 1, int(x0 * 108):int(x1 * 108) + 1] = False
    t0, t1 = g["t0"], g["t1"]
    n = max(2, min(10, int((t1 - t0) / 0.25) + 1))
    mejor, tm = -1.0, g["t_cuadro"]
    for k in range(n):
        t = round(t0 + (t1 - t0) * k / (n - 1), 3)
        if abs(t - g["t_cuadro"]) < 0.05:
            continue
        b = np.asarray(Image.open(C.cuadro(ref, t)).convert("L").resize((108, 192)), dtype=np.float32)
        d = float(np.abs(a - b)[mask].mean())
        if d > mejor:
            mejor, tm = d, t
    return tm, round(mejor, 2)


def t_overlays2():
    from PIL import ImageDraw
    cand = json.loads((C.SALIDA / "candidatos.json").read_text(encoding="utf8"))
    filas = []
    for ref in C.REFS:
        t_ref = 0.0
        for i, g in enumerate(cand[ref]["grupos"]):
            tm, dif = segundo_cuadro(ref, g)
            x0, y0, x1, y1 = g["caja"]
            ims = []
            for ruta in (g["cuadro"], C.cuadro(ref, tm)):
                im = V.imagen(ruta)
                w, h = im.size
                ImageDraw.Draw(im).rectangle([x0 * w - 4, y0 * h - 4, x1 * w + 4, y1 * h + 4], outline=(255, 0, 0), width=4)
                ims.append(im)
            w, h = ims[0].size
            rec = V.imagen(g["cuadro"]).crop((int(max(x0 * w - 0.10 * w, 0)), int(max(y0 * h - 0.05 * h, 0)), int(min(x1 * w + 0.10 * w, w)),
                                              int(min(y1 * h + 0.05 * h, h))))
            t0 = time.perf_counter()
            op, pr = M.elegir(None, None, ims + [rec], OV2_PROMPT.format(txt=g["texto"] or "sin texto: gráfico"), ["A", "B", "C"])
            dt = time.perf_counter() - t0
            t_ref += dt
            filas.append({"ref": ref, "i": i, "t0": g["t0"], "t1": g["t1"], "texto": g["texto"], "verdad": g["verdad"], "op": op, "pr": pr,
                          "s": round(dt, 2), "t_cuadro2": tm, "dif_fondo": dif})
        print(f"  overlays2 {ref}: {t_ref:.1f}s", flush=True)
    return filas


TAREAS = {"overlays": lambda: V.t_overlays(None, None, M), "overlays2": t_overlays2, "transiciones": lambda: V.t_mezcla3(None, None, M),
          "tipo": lambda: V.t_tipo(None, None, M, 3, con_region=True), "actividad": lambda: V.t_actividad(None, None, M)}


def main(argv):
    def arg(n, d):
        return int(argv[argv.index(n) + 1]) if n in argv else d
    ngl = arg("--ngl", 99)
    gb = "--gb" in argv
    quiero = [a for a in argv if a in TAREAS] or list(TAREAS)
    if "--prueba" in argv:
        quiero = ["__prueba__"]
    por_tok = {}
    for q in quiero:
        por_tok.setdefault(TOKENS_GEMMA.get(q, 140) if gb else 0, []).append(q)
    with C.gpu("llama qwen25vl 7B banco C2 " + ",".join(quiero)):
        for tok, qs in por_tok.items():
            pr, pico, cmd, carga = lanzar(tok, ngl)
            try:
                print("servidor listo en", carga, "s:", " ".join(cmd), flush=True)
                if qs == ["__prueba__"]:
                    from PIL import Image
                    im = Image.open(next((C.CACHE / "frames").glob("*.jpg"))).convert("RGB")
                    for _ in range(3):
                        t0 = time.perf_counter()
                        print(M.elegir(None, None, [im], V.MEZCLA_PROMPT, ["A", "B"]), round(time.perf_counter() - t0, 2), "s", flush=True)
                    print(M.preguntar(None, None, [im], V.ACT_PROMPT.format(n=1)))
                    print(pico.resumen())
                    continue
                for q in qs:
                    t1 = time.perf_counter()
                    filas = TAREAS[q]()
                    seg = round(time.perf_counter() - t1, 1)
                    info = {"modelo": "Qwen2.5-VL-7B-Instruct Q4_K_M + mmproj f16 (llama.cpp Vulkan)",
                            "tokens_por_imagen": tok or "nativo (dinámico)", "segundos_carga": carga, "comando": " ".join(cmd), **pico.resumen()}
                    obj = {"filas": filas, "segundos_total": seg, "s_por_fila": round(seg / max(len(filas), 1), 2), "info_carga": info}
                    (SALIDA2 / f"qwen25vl_{q}{'_gb' if gb else ''}.json").write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf8")
                    print(f"{q}: {len(filas)} filas en {seg}s ({seg / max(len(filas), 1):.1f} s/fila) {pico.resumen()}", flush=True)
            finally:
                cerrar(pr, pico)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
