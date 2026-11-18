# -*- coding: utf-8 -*-
"""MUESTREADOR DE MAQUINA (auditoria 24-10): una fila por segundo con lo que frena una edicion, para cruzarla
despues con `analisis/_tiempos/procesos.jsonl` (misma hora) y saber QUE saturaba cuando un paso tardo.

Cada 1 s: ts, commit_pct (sobre el LIMITE DE COMMIT: es el que corta renders, = cierre_pieza._commit_pct),
ram_pct (memoria fisica en uso, aparte), cpu_pct (psutil; null si no esta), gpu_mem_mb, gpu_util, disco_libre_gb (C:).
Cada 5 s se suma `top`: los 5 procesos con mas RAM [nombre, pid, GB] (psutil).
GPU: UN solo hijo de larga vida (`nvidia-smi -lms 1000`) leido en streaming, sin ventana (CREATE_NO_WINDOW,
nunca DETACHED_PROCESS); no hay un spawn por segundo.

Uso:
  python scripts/estado/muestreo_maquina.py --segundos 600 --etiqueta sombra-A1
  python scripts/estado/muestreo_maquina.py --segundos 0 --parar C:/tmp/parar.txt   (corre hasta Ctrl+C o hasta que exista ese archivo)
  --out <ruta>   (default: analisis/_tiempos/maquina.jsonl de la raiz del repo del script)
Nunca frena nada: sin stdout salvo el resumen final.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import threading
import time
import datetime as dt

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SALIDA = os.path.join(RAIZ, "analisis", "_tiempos", "maquina.jsonl")
_WIN = sys.platform == "win32"
CREATE_NO_WINDOW = 0x08000000 if _WIN else 0

try:
    import psutil
except Exception:
    psutil = None


def _memoria():
    """(commit_pct, ram_pct): commit = (limite - disponible)/limite [igual que cierre_pieza._commit_pct];
    ram = memoria fisica en uso. Copiado de ahi para no arrastrar sus imports."""
    try:
        import ctypes

        class MS(ctypes.Structure):
            _fields_ = [("l", ctypes.c_ulong), ("m", ctypes.c_ulong)] + [(n, ctypes.c_ulonglong) for n in
                                                                          ("tf", "af", "tp", "ap", "tv", "av", "ae")]
        m = MS()
        m.l = ctypes.sizeof(MS)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
        commit = 100.0 * (m.tp - m.ap) / m.tp if m.tp else None
        ram = 100.0 * (m.tf - m.af) / m.tf if m.tf else None
        return commit, ram
    except Exception:
        if psutil:
            try:
                return None, psutil.virtual_memory().percent
            except Exception:
                pass
        return None, None


class Gpu:
    """UN nvidia-smi en streaming; el ultimo (mem_mb, util) leido queda en self.ultimo."""

    def __init__(self):
        self.ultimo = (None, None)
        self.p = None
        if not shutil.which("nvidia-smi"):
            return
        kw = {}
        if _WIN:
            si = subprocess.STARTUPINFO()
            si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            si.wShowWindow = 0
            kw = {"creationflags": CREATE_NO_WINDOW, "startupinfo": si}   # con stdout=PIPE no se pierde la salida
        try:
            self.p = subprocess.Popen(
                ["nvidia-smi", "--query-gpu=memory.used,utilization.gpu", "--format=csv,noheader,nounits", "-lms", "1000"],
                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL, text=True, **kw)
            threading.Thread(target=self._leer, daemon=True).start()
        except Exception:
            self.p = None

    def _leer(self):
        try:
            for ln in self.p.stdout:
                try:
                    a, b = ln.strip().split(",")[:2]
                    self.ultimo = (int(float(a)), int(float(b)))
                except Exception:
                    pass
        except Exception:
            pass

    def cerrar(self):
        if self.p and self.p.poll() is None:
            try:
                self.p.terminate()
                self.p.wait(timeout=3)
            except Exception:
                try:
                    self.p.kill()
                except Exception:
                    pass


def _top5():
    if not psutil:
        return None
    filas = []
    for pr in psutil.process_iter(["name", "pid", "memory_info"]):
        try:
            mi = pr.info["memory_info"]
            if mi:
                filas.append((mi.rss, pr.info["name"], pr.info["pid"]))
        except Exception:
            pass
    filas.sort(reverse=True)
    return [[n, pid, round(r / 1024 ** 3, 2)] for r, n, pid in filas[:5]]


def main():
    ap = argparse.ArgumentParser(description="Muestreador de maquina (1 fila/s a un jsonl)")
    ap.add_argument("--segundos", type=float, default=0, help="0 = hasta Ctrl+C o hasta que exista --parar")
    ap.add_argument("--etiqueta", default=None, help="texto guardado en cada fila (ej. sombra-A1)")
    ap.add_argument("--out", default=SALIDA)
    ap.add_argument("--parar", default=None, help="si este archivo existe, termina")
    a = ap.parse_args()
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    gpu = Gpu()
    yo = psutil.Process() if psutil else None
    if psutil:
        psutil.cpu_percent(None)        # el 1.er valor no sirve; los siguientes son el promedio desde la llamada anterior
    t0 = time.time()
    n = 0
    sig = t0
    try:
        with open(a.out, "a", encoding="utf-8") as f:
            while True:
                ahora = time.time()
                if a.segundos and ahora - t0 >= a.segundos:
                    break
                if a.parar and os.path.exists(a.parar):
                    break
                commit, ram = _memoria()
                try:
                    libre = round(shutil.disk_usage("C:\\" if _WIN else "/").free / 1024 ** 3, 1)
                except Exception:
                    libre = None
                fila = {"ts": dt.datetime.fromtimestamp(ahora).strftime("%Y-%m-%d %H:%M:%S"),
                        "commit_pct": None if commit is None else round(commit, 1),
                        "ram_pct": None if ram is None else round(ram, 1),
                        "cpu_pct": psutil.cpu_percent(None) if psutil else None,
                        "gpu_mem_mb": gpu.ultimo[0], "gpu_util": gpu.ultimo[1], "disco_libre_gb": libre}
                if n % 5 == 0:
                    fila["top"] = _top5()
                if a.etiqueta:
                    fila["etiqueta"] = a.etiqueta
                f.write(json.dumps(fila, ensure_ascii=False) + "\n")
                f.flush()
                n += 1
                sig += 1.0
                time.sleep(max(0.0, sig - time.time()))
    except KeyboardInterrupt:
        pass
    finally:
        gpu.cerrar()
    ext = ""
    if yo:
        try:
            ext = f" · propio: {yo.memory_info().rss / 1024 ** 2:.0f} MB, CPU {sum(yo.cpu_times()[:2]):.2f} s"
        except Exception:
            pass
    print(f"muestreo_maquina: {n} filas en {a.out}{ext}")


if __name__ == "__main__":
    main()
