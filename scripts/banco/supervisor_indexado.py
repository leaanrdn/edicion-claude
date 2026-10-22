# -*- coding: utf-8 -*-
"""supervisor_indexado.py — corre `indexar_gemma_local.py` SIN PARAR hasta que no quede nada pendiente (Leandro 07-10:
«haz las descripciones del banco con GEMMA local SIN PARAR»), y se aparta solo cuando otra sesión necesita la GPU.

    python scripts/banco/supervisor_indexado.py [--motor hf|llama] [--max-vueltas 60]      (lanzarlo en BACKGROUND)

Reemplaza el bucle de bash escrito a mano el 07-10. Hace, en este orden, en cada vuelta:
  1. `analisis/auditoria-broll/_PAUSA` existe → espera (pausa manual: medir otro motor, dejar la GPU a una edición).
  2. OTRA sesión usa la GPU (procesos `editar.py`, `matte_matanyone`, `transcribir`, `aislar_voz`, `render_ugc`,
     `remotion`, `cierre_pieza`, `texto_vs_cara_final` …) → pausa sola y vuelve cuando lleva 5 min sin ellos.
     Medido 07-10: con una edición de R4 en paralelo el indexado hacía CUDA OOM y cada clip fallido sumaba
     `_intentos_local` (2 = salteado).
  3. corre el indexado; si se cae (OOM, driver) se relanza a los 15 s; termina con «NADA PENDIENTE».
  4. al salir mata el `llama-server.exe` que haya quedado huérfano (ocupa la VRAM).
Log: `analisis/auditoria-broll/_gemma_local.log` (el del indexado) + líneas «[supervisor] …».
"""
import os
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402  (09-10: ninguna ventana visible)

try:
    import psutil
except Exception:   # sin psutil: queda el fallback con powershell oculto
    psutil = None
DIR = RAIZ / "analisis" / "auditoria-broll"
PAUSA = DIR / "_PAUSA"
LOG = DIR / "_gemma_local.log"
AJENOS = ("editar.py", "matte_matanyone", "transcribir", "aislar_voz", "render_ugc", "remotion", "cierre_pieza",
          "texto_vs_cara_final", "split_aroll", "marco_pip", "leer_frames.py --local", "rembg")
ESPERA_LIBRE_S = 300


def log(m):
    linea = f"[supervisor {time.strftime('%H:%M:%S')}] {m}"
    print(linea, flush=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(linea + "\n")


def procesos_ajenos():
    """Líneas de comando de procesos de GPU de OTRA sesión (Windows: CIM; sin psutil)."""
    if psutil is not None:
        lineas = []
        for pr in psutil.process_iter(["name", "cmdline"]):
            try:
                if (pr.info["name"] or "").lower() in ("python.exe", "node.exe", "ffmpeg.exe"):
                    lineas.append(" ".join(pr.info["cmdline"] or []))
            except Exception:
                continue
    else:
        r = subprocess.run(["powershell", "-NoProfile", "-Command",
                            "Get-CimInstance Win32_Process | ? { $_.Name -in @('python.exe','node.exe','ffmpeg.exe') } | "
                            "% { $_.CommandLine }"], capture_output=True, text=True, encoding="utf-8", errors="replace",
                           **kwargs_sin_ventana())
        lineas = r.stdout.splitlines()
    return [c for c in lineas if c.strip() and "indexar_gemma_local" not in c
            and "supervisor_indexado" not in c and any(a in c for a in AJENOS)]


def esperar_gpu_libre():
    aj = procesos_ajenos()
    if not aj:
        return
    log(f"GPU de otra sesión ({aj[0][:90]}…): pausa hasta {ESPERA_LIBRE_S // 60} min seguidos sin esos procesos")
    libre = None
    while True:
        time.sleep(30)
        if procesos_ajenos():
            libre = None
            continue
        libre = libre or time.time()
        if time.time() - libre >= ESPERA_LIBRE_S:
            log("GPU libre: sigo")
            return


def matar_llama():
    subprocess.run(["taskkill", "/IM", "llama-server.exe", "/F"], capture_output=True, **kwargs_sin_ventana())


def main():
    a = sys.argv[1:]
    motor = a[a.index("--motor") + 1] if "--motor" in a else None
    vueltas = int(a[a.index("--max-vueltas") + 1]) if "--max-vueltas" in a else 60
    py = sys.executable
    env = {**os.environ, "PYTHONUTF8": "1", "PYTORCH_CUDA_ALLOC_CONF": "expandable_segments:True",
           "INDEXAR_SUPERVISADO": "1"}   # sin esto el indexador lanzaría OTRO supervisor (corrida larga)
    try:
        for v in range(1, vueltas + 1):
            if PAUSA.exists():
                log("PAUSA manual: espero a que se borre _PAUSA")
                while PAUSA.exists():
                    time.sleep(10)
            esperar_gpu_libre()
            log(f"vuelta {v}")
            cmd = [py, str(RAIZ / "scripts" / "banco" / "indexar_gemma_local.py"), "--perfil"]
            if motor:
                cmd += ["--motor", motor]
            with LOG.open("a", encoding="utf-8") as f:
                p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                                     errors="replace", env=env, cwd=str(RAIZ), **kwargs_sin_ventana())
                nada = False
                for linea in p.stdout:
                    f.write(linea)
                    f.flush()
                    nada = nada or "NADA PENDIENTE" in linea
                    if procesos_ajenos() and "[" in linea[:2]:   # otra sesión arrancó: soltar la GPU ya
                        log("otra sesión empezó a usar la GPU: corto esta vuelta")
                        p.kill()
                        break
                p.wait()
            matar_llama()
            if nada:
                log("NADA PENDIENTE: fin")
                return 0
            if p.returncode == 3:   # el indexador vio la GPU ocupada (OOM seguidos) aunque no reconozca el proceso
                log("el indexador salió por GPU OCUPADA: espero 5 min antes de reintentar")
                time.sleep(300)
            time.sleep(15)
        log(f"tope de {vueltas} vueltas")
        return 1
    finally:
        matar_llama()


if __name__ == "__main__":
    sys.exit(main())
