# -*- coding: utf-8 -*-
"""BANCO C2 - Gemma-4-26B-A4B (GGUF Q4_K_M) con llama.cpp (llama-server, backend Vulkan) contra las MISMAS tareas que la E4B de banco_c_gemma_v2.

    PYTHONUTF8=1 .venv-voz/Scripts/python.exe scripts/analisis/banco_c2_llama.py <tarea>... [--ncmoe N] [--ngl N] [--prueba]
    tareas: overlays (26 candidatos) · transiciones (35, = mezcla3) · tipo (128 planos, = tipo3r) · actividad (128 planos)

Reusa de banco_c_gemma_v2 las MISMAS preguntas, imágenes y filas; sólo cambia el motor: `elegir` pide UN token a /v1/chat/completions con
top_logprobs=20 y compara las probabilidades de las letras (igual que los logits de la E4B); `preguntar` (actividad) usa json_schema.
TODA la sesión del servidor va dentro de scripts/comun/gpu_lock.py y el servidor se cierra al terminar (sólo el PID que abrimos).
Salidas: _banco/C2/gemma26b_<tarea>.json (mismo formato de filas) · puntuar con banco_c2_eval.py.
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
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # scripts/ -> sistema.sin_ventana
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402
import banco_c_comun as C  # noqa: E402
import banco_c_gemma_v2 as V  # noqa: E402

SALIDA2 = C.VERDAD / "_banco" / "C2"
LLAMA = Path(r"C:/Users/user/AppData/Local/Microsoft/WinGet/Packages/ggml.llamacpp_Microsoft.Winget.Source_8wekyb3d8bbwe/llama-server.exe")
SNAP = Path(os.path.expanduser("~/.cache/huggingface/hub/models--unsloth--gemma-4-26B-A4B-it-GGUF/snapshots"))
GGUF = next(SNAP.glob("*/gemma-4-26B-A4B-it-UD-Q4_K_M.gguf"))
MMPROJ = GGUF.parent / "mmproj-BF16.gguf"
PUERTO = 8099
URL = f"http://127.0.0.1:{PUERTO}"
# tokens por imagen: los mismos que usó la E4B en cada tarea
TOKENS = {"overlays": 280, "transiciones": 140, "transiciones_dificil": 140, "tipo": 140, "tipo_muestra": 140, "actividad": 70,
          "actividad_muestra": 70}


def vram_usada():
    r = subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"], capture_output=True, text=True,
                       **kwargs_sin_ventana())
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


def lanzar(tok, ncmoe, ngl, extra=()):
    cmd = [str(LLAMA), "-m", str(GGUF), "--mmproj", str(MMPROJ), "-ngl", str(ngl), "--n-cpu-moe", str(ncmoe), "-c", "4096", "-np", "1",
           "--image-min-tokens", str(tok), "--image-max-tokens", str(tok), "--reasoning", "off", "-fa", "on", "--port", str(PUERTO),
           "--host", "127.0.0.1", "--no-warmup", *extra]
    SALIDA2.mkdir(parents=True, exist_ok=True)
    log = open(SALIDA2 / "_server.log", "w", encoding="utf8")
    t0 = time.perf_counter()
    pr = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT, **kwargs_sin_ventana())
    pico = Pico(pr.pid)
    pico.start()
    for _ in range(1200):
        if pr.poll() is not None:
            raise RuntimeError("el servidor murió; ver _banco/C2/_server.log")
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
    cuerpo = {"messages": [{"role": "user", "content": cont}], "temperature": 0, "cache_prompt": True, **extra}
    rq = urllib.request.Request(URL + "/v1/chat/completions", json.dumps(cuerpo).encode(), {"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(rq, timeout=900).read())


class M:
    """Mismo contrato que banco_c_gemma_modelo (elegir / preguntar), pero contra llama-server."""

    @staticmethod
    def elegir(modelo, proc, imagenes, texto, opciones, max_soft_tokens=None):
        r = pedir(imagenes, texto, {"max_tokens": 1, "logprobs": True, "top_logprobs": 20})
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


def t_trans_dificil():
    """SUBCONJUNTO (a 63 s por candidato no entran los 30 no-normales): las disolvencias de la verdad + todo candidato donde la E4B puso
    pA >= 0,5 en algún cuadro (sus falsos y casi-falsos). Mismas imágenes y pregunta que V.t_mezcla3; los demás quedan «sin medir»."""
    e4b = json.loads((C.SALIDA / "gemma2_mezcla3.json").read_text(encoding="utf8"))["filas"]
    elegidos = {(f["ref"], f["i"]) for f in e4b if f["origen"] != "normal" and (
        f["verdad"] == "disolvencia" or max(x for x in f["pA"] if x is not None) >= 0.5)}
    cand = json.loads((C.SALIDA / "candidatos.json").read_text(encoding="utf8"))
    filas = []
    for ref in C.REFS:
        for i, e in enumerate(cand[ref]["eventos"]):
            if (ref, i) not in elegidos:
                continue
            ps = []
            t0 = time.perf_counter()
            A, B = V.imagen(e["cuadros"][0]), V.imagen(e["cuadros"][-1])
            for c in e["cuadros"][1:-1]:
                _, pr = M.elegir(None, None, [A, B, V.imagen(c)], V.MEZCLA3_PROMPT, ["A", "B"])
                ps.append(pr["A"])
            dt = time.perf_counter() - t0
            filas.append({"ref": ref, "i": i, "t": e["t"], "origen": e["origen"], "verdad": e["verdad"], "pA": [None] + ps + [None],
                          "s": round(dt, 2)})
            print(f"  trans {ref} {e['t']}: {dt:.0f}s pA={ps}", flush=True)
    return filas


def t_tipo_muestra():
    """SUBCONJUNTO de 25 planos de los 128 (a ~60-90 s por plano de 3 imágenes no entran todos): los 15 que la E4B falló + 10 que acertó
    (cada 11.º acierto, para ver si la 26B rompe lo que estaba bien). Misma pregunta/imágenes/región que V.t_tipo(n=3, con_region)."""
    from banco_c_comun import recorte, region_de
    e4b = json.loads((C.SALIDA / "gemma2_tipo3r.json").read_text(encoding="utf8"))["filas"]
    ver = {(f["ref"], f["t0"]): C.visual_de(next(p for p in C.planos_verdad(f["ref"]) if abs(p["t0"] - f["t0"]) < 1e-6)["tipo_imagen"])
           for f in e4b}
    bien = [f for f in e4b if ver[(f["ref"], f["t0"])] == __import__("banco_c_eval").G_A_VISUAL.get(f["tipo"])]
    mal = [f for f in e4b if f not in bien]
    sel = {(f["ref"], f["t0"]) for f in mal} | {(f["ref"], f["t0"]) for f in bien[::11][:10]}
    filas = []
    for ref in C.REFS:
        for pl in C.planos_verdad(ref):
            if (ref, pl["t0"]) not in sel:
                continue
            rutas = [C.cuadro(ref, t) for t in C.cuadros_plano(ref, pl, 3)]
            caja = region_de(ref, pl["t0"])
            if caja:
                rutas = [recorte(r, caja) for r in rutas]
            t0 = time.perf_counter()
            op, pr = M.elegir(None, None, [V.imagen(r) for r in rutas], V.TIPO_V["v1"], V.TIPO_OPC)
            dt = time.perf_counter() - t0
            filas.append({"ref": ref, "t0": pl["t0"], "t1": pl["t1"], "op": op, "tipo": V.TIPO_A_VERDAD[op], "pr": pr, "s": round(dt, 2)})
            print(f"  tipo {ref} {pl['t0']}: {dt:.0f}s {op} (verdad {pl['tipo_imagen']})", flush=True)
    return filas


def t_actividad_muestra():
    """SUBCONJUNTO de 10 planos (cada 13.º) de los 128; mismas imágenes y pregunta que V.t_actividad, salida JSON forzada."""
    filas = []
    todos = [(ref, k, pl) for ref in C.REFS for k, pl in enumerate(C.planos_verdad(ref))]
    for ref, k, pl in todos[::13]:
        ims = [V.imagen(C.cuadro(ref, t)) for t in C.cuadros_plano(ref, pl, 3)]
        t0 = time.perf_counter()
        txt, _ = M.preguntar(None, None, ims, V.ACT_PROMPT.format(n=3))
        dt = time.perf_counter() - t0
        filas.append({"ref": ref, "k": k, "t0": pl["t0"], "t1": pl["t1"], "texto": txt, "s": round(dt, 2)})
        print(f"  actividad {ref} k{k}: {dt:.0f}s «{txt}»", flush=True)
    return filas


TAREAS = {"overlays": lambda: V.t_overlays(None, None, M), "transiciones": lambda: V.t_mezcla3(None, None, M),
          "transiciones_dificil": t_trans_dificil, "tipo_muestra": t_tipo_muestra, "actividad_muestra": t_actividad_muestra,
          "tipo": lambda: V.t_tipo(None, None, M, 3, con_region=True), "actividad": lambda: V.t_actividad(None, None, M)}


def main(argv):
    def arg(n, d):
        return int(argv[argv.index(n) + 1]) if n in argv else d
    ncmoe, ngl = arg("--ncmoe", 99), arg("--ngl", 99)
    quiero = [a for a in argv if a in TAREAS] or list(TAREAS)
    if "--prueba" in argv:
        quiero = ["__prueba__"]
    por_tok = {}
    for q in quiero:
        por_tok.setdefault(TOKENS.get(q, 140), []).append(q)
    with C.gpu("llama 26B-A4B banco C2 " + ",".join(quiero)):
        for tok, qs in por_tok.items():
            pr, pico, cmd, carga = lanzar(tok, ncmoe, ngl)
            try:
                print("servidor listo en", carga, "s:", " ".join(cmd), flush=True)
                if qs == ["__prueba__"]:
                    from PIL import Image
                    im = Image.open(next((C.CACHE / "frames").glob("*.jpg"))).convert("RGB")
                    for _ in range(3):
                        t0 = time.perf_counter()
                        print(M.elegir(None, None, [im], V.MEZCLA_PROMPT, ["A", "B"]), round(time.perf_counter() - t0, 2), "s", flush=True)
                    print(pico.resumen())
                    continue
                for q in qs:
                    t1 = time.perf_counter()
                    filas = TAREAS[q]()
                    seg = round(time.perf_counter() - t1, 1)
                    info = {"modelo": "gemma-4-26B-A4B-it UD-Q4_K_M (llama.cpp Vulkan)", "tokens_por_imagen": tok, "segundos_carga": carga,
                            "comando": " ".join(cmd), **pico.resumen()}
                    obj = {"filas": filas, "segundos_total": seg, "s_por_fila": round(seg / max(len(filas), 1), 2), "info_carga": info}
                    (SALIDA2 / f"gemma26b_{q}.json").write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf8")
                    print(f"{q}: {len(filas)} filas en {seg}s ({seg / max(len(filas), 1):.1f} s/fila) {pico.resumen()}", flush=True)
            finally:
                cerrar(pr, pico)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
