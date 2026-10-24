# -*- coding: utf-8 -*-
"""bench_codificador.py — E (auditoría 24-10): el paso `fx` (el que escribe el ENTREGABLE) con cada codificador, sobre el
comando EXACTO que arma `fx_pass.py` para una pieza. Mide reloj, CPU, peso, SSIM y VMAF contra una referencia casi sin pérdida,
y cuánto del render son FILTROS (salida nula) y cuánto CODIFICAR.

    python scripts/analisis/bench_codificador.py <tanda> <pieza> [--salida DIR] [--solo x264,nvenc_actual,...] [--sin-vmaf]

⛔ Correr con la máquina TRANQUILA (nada más renderizando): mide tiempos. No toca la pieza: todo va a --salida.
Por qué (24-10): el entregable de la réplica en sombra salió en libx264 aunque `venc()` pide NVENC — `nvenc_ok()` prueba UNA vez
por proceso y, con la GPU ocupada, pasa la pieza entera a libx264 sin avisar. Leandro exporta en CapCut con Hw=1 a 17-22 Mbps.
"""
import argparse
import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))
DEF_SALIDA = Path("C:/Users/user/Downloads/AUDITORIA-SISTEMA-2026-10-24/datos/E-nvenc")
BELOW_NORMAL = 0x00004000

# config → argumentos de video que reemplazan los de venc() en el comando de fx (el resto del comando no cambia)
CONFIGS = {
    "ref_x264_crf10": ["-c:v", "libx264", "-crf", "10", "-preset", "medium"],                  # referencia casi sin pérdida
    "x264_actual": None,                      # = venc() sin GPU: libx264 -crf <CRF> medium (lo que salió en la sombra)
    "x264_actual_baja": None,                 # lo mismo con prioridad BELOW_NORMAL
    "nvenc_actual": None,                     # = venc() con GPU: p5 vbr -cq CRF+4
    "nvenc_capcut_p7": ["-c:v", "h264_nvenc", "-preset", "p7", "-tune", "hq", "-profile:v", "high", "-rc", "vbr",
                        "-b:v", "19M", "-maxrate", "22M", "-bufsize", "44M"],
    "nvenc_capcut_p5": ["-c:v", "h264_nvenc", "-preset", "p5", "-tune", "hq", "-profile:v", "high", "-rc", "vbr",
                        "-b:v", "19M", "-maxrate", "22M", "-bufsize", "44M"],
    "solo_filtros": None,                     # sin codificar: salida nula → lo que cuestan los filtros
}

CAPTURA = r'''
import json, runpy, subprocess, sys
dest, fx = sys.argv[1], sys.argv[2]
sys.argv = [fx] + sys.argv[3:]
_orig = subprocess.run
def _run(cmd, *a, **k):
    if isinstance(cmd, list) and cmd and str(cmd[0]).lower().startswith("ffmpeg") and "-filter_complex" in cmd:
        open(dest, "w", encoding="utf-8").write(json.dumps([str(x) for x in cmd]))
        raise SystemExit(0)
    return _orig(cmd, *a, **k)
subprocess.run = _run
runpy.run_path(fx, run_name="__main__")
'''


def comando_fx(tanda, pieza):
    import editar
    cfg = editar.Cfg(tanda)
    cs = editar.cmds_pieza("fx", tanda, pieza, cfg, {}, False, dry=True)
    return [str(x) for x in cs[0]]


def capturar(cmd_fx, salida):
    """corre fx_pass hasta su ffmpeg final y devuelve ese comando (lo previo —p. ej. la apertura agresiva— corre de verdad)."""
    py, fx = cmd_fx[0], cmd_fx[1]
    args = list(cmd_fx[2:])
    args[1] = str(salida / "_captura_no_usar.mp4")          # fx_pass.py <src> <out> ...: nunca el entregable real
    dest = salida / "_cmd_fx.json"
    dest.unlink(missing_ok=True)
    t0 = time.time()
    r = subprocess.run([py, "-c", CAPTURA, str(dest), fx, *args], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", stdin=subprocess.DEVNULL, cwd=str(Path(fx).parent))
    if not dest.exists():
        sys.exit(f"no se capturó el ffmpeg de fx_pass (rc {r.returncode}):\n{(r.stdout + r.stderr)[-1500:]}")
    return json.loads(dest.read_text(encoding="utf-8")), time.time() - t0


def variante(cmd, nombre, salida, crf):
    i, j = cmd.index("-c:v"), cmd.index("-g")
    actual = cmd[i:j]
    if nombre == "solo_filtros":
        return cmd[:i] + ["-t", cmd[cmd.index("-t") + 1], "-f", "null", "-"] if "-t" in cmd else cmd[:i] + ["-f", "null", "-"]
    if nombre in ("x264_actual", "x264_actual_baja"):
        v = ["-c:v", "libx264", "-crf", str(crf), "-preset", "medium"]
    elif nombre == "nvenc_actual":
        v = ["-c:v", "h264_nvenc", "-preset", "p5", "-tune", "hq", "-profile:v", "high", "-rc", "vbr", "-cq", str(crf + 4), "-b:v", "0"]
    else:
        v = CONFIGS[nombre]
    out = cmd[:i] + v + cmd[j:]
    out[-1] = str(salida / f"{nombre}.mp4")
    return out


def medir(cmd, baja=False):
    import psutil
    muestras, fin = [], threading.Event()

    def _muestrear():
        psutil.cpu_percent(None)
        while not fin.wait(0.5):
            muestras.append(psutil.cpu_percent(None))
    th = threading.Thread(target=_muestrear, daemon=True)
    th.start()
    t0 = time.time()
    p = subprocess.Popen(["ffmpeg", "-nostdin", *cmd[1:]], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                         stderr=subprocess.PIPE, creationflags=(BELOW_NORMAL if baja else 0))
    pp, cpu = psutil.Process(p.pid), 0.0
    while p.poll() is None:
        try:
            c = pp.cpu_times()
            cpu = c.user + c.system
        except Exception:
            pass
        time.sleep(0.2)
    err = p.stderr.read().decode(errors="replace")
    fin.set()
    th.join()
    return {"rc": p.returncode, "reloj_s": round(time.time() - t0, 1), "cpu_ffmpeg_s": round(cpu, 1),
            "cpu_maquina_pct": round(sum(muestras) / max(1, len(muestras)), 1), "err": err[-300:]}


def calidad(dist, ref, vmaf=True):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "info", "-i", str(dist), "-i", str(ref), "-lavfi", "[0:v][1:v]ssim", "-f", "null", "-"],
                       capture_output=True, text=True, stdin=subprocess.DEVNULL)
    import re
    m = re.search(r"All:([\d.]+)", r.stderr)
    out = {"ssim": float(m.group(1)) if m else None}
    if vmaf:
        r = subprocess.run(["ffmpeg", "-nostdin", "-v", "info", "-i", str(dist), "-i", str(ref), "-lavfi",
                            "[0:v][1:v]libvmaf=n_subsample=3:n_threads=8", "-f", "null", "-"],
                           capture_output=True, text=True, stdin=subprocess.DEVNULL)
        m = re.search(r"VMAF score: ([\d.]+)", r.stderr)
        out["vmaf"] = float(m.group(1)) if m else None
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--salida", default=str(DEF_SALIDA))
    ap.add_argument("--solo", default=",".join(CONFIGS))
    ap.add_argument("--sin-vmaf", action="store_true")
    a = ap.parse_args()
    tanda = Path(a.tanda)
    sal = Path(a.salida) / f"{tanda.name}-{a.pieza}"
    sal.mkdir(parents=True, exist_ok=True)
    cmd_fx = comando_fx(tanda, a.pieza)
    cmd, t_cap = capturar(cmd_fx, sal)
    i = cmd.index("-c:v")
    cap_codec = cmd[i:cmd.index("-g")]
    crf = None
    if "-crf" in cap_codec:
        crf = int(cap_codec[cap_codec.index("-crf") + 1])
    elif "-cq" in cap_codec:
        crf = int(cap_codec[cap_codec.index("-cq") + 1]) - 4
    res = {"pieza": f"{tanda.name}/{a.pieza}", "cuando": time.strftime("%Y-%m-%d %H:%M"), "crf_fx": crf,
           "codec_capturado": cap_codec, "captura_s": round(t_cap, 1), "variantes": {}}
    pedidas = [n for n in a.solo.split(",") if n in CONFIGS]
    if "ref_x264_crf10" not in pedidas:
        pedidas.insert(0, "ref_x264_crf10")
    for n in pedidas:
        c = variante(cmd, n, sal, crf)
        print(f"▶ {n} …", flush=True)
        m = medir(c, baja=(n == "x264_actual_baja"))
        f = sal / f"{n}.mp4"
        if f.exists():
            m["mb"] = round(f.stat().st_size / 2**20, 1)
        res["variantes"][n] = m
        print(f"   {m['reloj_s']} s · CPU ffmpeg {m['cpu_ffmpeg_s']} s · máquina {m['cpu_maquina_pct']} % · {m.get('mb', '-')} MB · rc {m['rc']}", flush=True)
    ref = sal / "ref_x264_crf10.mp4"
    for n, m in res["variantes"].items():
        f = sal / f"{n}.mp4"
        if n != "ref_x264_crf10" and f.exists() and ref.exists() and m["rc"] == 0:
            m.update(calidad(f, ref, vmaf=not a.sin_vmaf))
            print(f"   {n}: SSIM {m.get('ssim')} · VMAF {m.get('vmaf')}", flush=True)
    (sal / "bench.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n→ {sal / 'bench.json'}")


if __name__ == "__main__":
    main()
