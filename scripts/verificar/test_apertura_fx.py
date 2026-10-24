# -*- coding: utf-8 -*-
"""test_apertura_fx.py — §26 (24-10): apertura por pieza -> flags de fx_pass. Unidad + humo con clip sintético de 3 s.
El humo usa la COPIA de fx_pass en _skill_copia/ (con `whip` y `--sin-whoosh`); si no está, se omite (SKIP).
Uso: python scripts/verificar/test_apertura_fx.py  (exit 0 = pasa)"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts"))
from comun import apertura_fx as A  # noqa: E402

fallas = []


def chk(n, ok, d=""):
    print(("PASA " if ok else "FALLA"), n, d)
    if not ok:
        fallas.append(n)


# --- unidad
chk("sin clave -> sin flags (comportamiento de hoy)", A.flags_apertura(None) == ([], None))
for t, esp in (("zoom_in_borroso", ["--apertura", "zoom_in_borroso", "--zoom-in", "1.13", "--zoom-in-frames", "6"]),
               ("zoom_out_borroso", ["--apertura", "agresiva"]), ("zoom_out", ["--apertura", "estandar"]),
               ("corte_seco", ["--apertura", "off"]), ("whip", ["--apertura", "whip"]),
               ("sin", ["--apertura", "off", "--sin-whoosh"])):
    chk("tipo " + t, A.flags_apertura(t)[0] == esp)
chk("dict {tipo}", A.flags_apertura({"tipo": "whip"})[0] == ["--apertura", "whip"])
chk("alias zoom-out", A.flags_apertura("zoom-out")[0] == ["--apertura", "estandar"])
f, av = A.flags_apertura("whip", "split")
chk("arranque con formato propio fuerza sin + aviso", f == ["--apertura", "off", "--sin-whoosh"] and bool(av))
chk("arranque propio sin apertura declarada -> sin", A.flags_apertura(None, "inserts")[0] == ["--apertura", "off", "--sin-whoosh"])
chk("arranque no propio (otro) no cambia", A.flags_apertura("zoom_out", "a_roll")[0] == ["--apertura", "estandar"])
try:
    A.flags_apertura("rebote")
    chk("tipo inválido avisa", False)
except ValueError:
    chk("tipo inválido avisa", True)
from comun import decisiones as D  # noqa: E402
D.leer("aperturas")["tipos"]["rebote"] = {"flags": ["--apertura", "rebote"], "whoosh": True}    # tipo NUEVO = una entrada, sin tocar código
chk("tipo agregado al json se acepta sin tocar código", A.flags_apertura("rebote")[0] == ["--apertura", "rebote"])
del D.leer("aperturas")["tipos"]["rebote"]
r = subprocess.run([sys.executable, "-m", "py_compile", str(EDIC / "editar.py")], capture_output=True, text=True)
chk("editar.py compila", r.returncode == 0, r.stderr[-200:])

# --- humo con ffmpeg
FX = EDIC / "_skill_copia" / "edicion-aroll" / "scripts" / "fx_pass.py"
if not FX.exists():
    print("SKIP humo: no está la copia de fx_pass")
else:
    tmp = Path(tempfile.mkdtemp(prefix="test_apertura_"))
    src = tmp / "src.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "testsrc2=s=1080x1920:r=30:d=3",
                    "-f", "lavfi", "-i", "sine=f=220:d=3", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
                    "-shortest", str(src)], check=True)

    def energia(p, t0, t1):
        o = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", str(p), "-map", "0:a", "-af",
                            "astats=metadata=1:reset=0,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-", "-f", "null", "-"],
                           capture_output=True, text=True).stdout
        v = [float(x.split("=")[1]) for x in o.splitlines() if "RMS_level" in x and "inf" not in x]
        return v[-1] if v else -99.0

    base = None
    for t in A.tipos():
        out = tmp / (t + ".mp4")
        fl, _ = A.flags_apertura(t)
        r = subprocess.run([sys.executable, str(FX), str(src), str(out), "--every", "0", "--solo-apertura"] + fl,
                           capture_output=True, text=True)
        ok = r.returncode == 0 and out.exists() and out.stat().st_size > 5000
        chk("fx_pass %s sale" % t, ok, (r.stdout + r.stderr)[-250:] if not ok else "")
        if ok:
            e = energia(out, 0, 0.5)
            print("    RMS 0-0,5 s", t, round(e, 1))
            if t == "sin":
                base_sin = e
            if t == "corte_seco":
                base_seco = e
    try:
        chk("«sin» no suena el whoosh (RMS menor que corte_seco)", base_sin < base_seco - 0.3, "%.1f vs %.1f" % (base_sin, base_seco))
    except NameError:
        chk("RMS medibles", False)
chk("alias agresiva -> zoom_out_borroso", A.flags_apertura("agresiva")[0] == ["--apertura", "agresiva"])

# --- dirección del zoom, medida con una CUADRÍCULA sintética (paso 120 px): spacing = 120 * escala
if FX.exists():
    import numpy as np
    g = tmp / "grid.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "color=c=white:s=1080x1920:r=30:d=2,drawgrid=w=120:h=120:t=6:c=black",
                    "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(g)],
                   check=True)

    def paso(video, n):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"select=eq(n\\,{n}),format=gray", "-frames:v", "1",
                              "-f", "rawvideo", "-"], capture_output=True).stdout
        fila = np.frombuffer(raw, np.uint8).reshape(1920, 1080)[1010] < 100      # fila entre dos líneas horizontales (en 960 caería sobre una)
        idx = np.flatnonzero(np.diff(fila.astype(int)) == 1)       # arranques de línea negra
        return float(np.median(np.diff(idx))) if len(idx) > 3 else 0.0

    for tipo, esp_dir in (("zoom_in_borroso", "in"), ("zoom_out", "out")):
        o = tmp / ("g_" + tipo + ".mp4")
        fl, _ = A.flags_apertura(tipo)
        subprocess.run([sys.executable, str(FX), str(g), str(o), "--every", "0", "--solo-apertura", "--no-audio"] + fl, capture_output=True)
        p0, p6, p20 = (paso(o, n) for n in (0, 6, 20)) if o.exists() else (0, 0, 0)
        print("    paso de cuadrícula f0/f6/f20 (120 = escala 1):", tipo, round(p0, 1), round(p6, 1), round(p20, 1))
        if esp_dir == "in":
            chk("zoom_in_borroso: sube de 1 a ≈1,13 hacia el cuadro 6 y asienta en 1", 126 <= p6 <= 145 and abs(p20 - 120) < 2)
        else:
            chk("zoom_out: arranca MÁS cerrado (>1,1x) y termina en 1", p0 > 132 and abs(p20 - 120) < 2)
sys.exit(1 if fallas else 0)
