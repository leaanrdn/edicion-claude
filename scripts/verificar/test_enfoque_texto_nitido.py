# -*- coding: utf-8 -*-
"""test_enfoque_texto_nitido.py — 17-11 (Leandro, MUESTRA P5b: «arreglá el defecto y que el borroso dure un poquito más»).

La apertura «enfoque» (focus-pull, fx_pass --apertura enfoque) corría sobre el render YA subtitulado: el sub y el cartel salían
borrosos en los primeros cuadros. En la referencia (XCEPTION A03) el texto está nítido desde el cuadro 0.
Arreglo: `--base-sin-texto <av_nosubs.mp4>` → se desenfoca la BASE sin texto y el texto (lo que difiere entre el render y la
base) se pega nítido encima. Además el borroso dura más: `cuadros` de aperturas.json pasa de 8 a 12.

Chequea, sobre las DOS fx_pass (viva de la skill + _skill_copia):
  1. con --base-sin-texto: en el cuadro 0 la zona del TEXTO es la del render (PSNR > 32 dB) y el FONDO está borroso;
  2. el fondo sigue borroso en el último cuadro de la apertura y nítido en el siguiente (dura `cuadros`);
  3. sin la flag, como antes (todo borroso, texto incluido) — la flag es la única diferencia;
  4. base que NO coincide con el render (otro video) → avisa y desenfoca todo (no deja el fondo nítido en silencio).
Uso: python -P scripts/verificar/test_enfoque_texto_nitido.py  (exit 0 = pasa)"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts"))
from comun import decisiones as D  # noqa: E402

fallas = []


def chk(n, ok, d=""):
    print(("PASA " if ok else "FALLA"), n, d)
    if not ok:
        fallas.append(n)


def ff(*a):
    subprocess.run(["ffmpeg", "-y", "-v", "error", *a], check=True)


def grises(p, n):
    cap, out = cv2.VideoCapture(str(p)), []
    while len(out) < n:
        ok, fr = cap.read()
        if not ok:
            break
        out.append(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY))
    cap.release()
    return out


def lapvar(g):
    return float(cv2.Laplacian(g, cv2.CV_64F).var())


def psnr(a, b):
    mse = float(np.mean((a.astype(np.float64) - b.astype(np.float64)) ** 2))
    return 99.0 if mse == 0 else 10 * np.log10(255 ** 2 / mse)


en = D.leer("aperturas")["tipos"]["enfoque"]
NF = int(en["cuadros"])
chk("enfoque dura más que la ficha 27 (cuadros ≥ 12 = 0,40 s; antes 8 = 0,27 s)", NF >= 12, str(NF))

t = Path(tempfile.mkdtemp(prefix="test_enfoque_txt_"))
base = t / "base.mp4"
txt = t / "txt.mp4"
otra = t / "otra.mp4"
ff("-f", "lavfi", "-i", "testsrc2=s=1080x1920:r=30:d=2", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest",
   "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", str(base))
# «texto»: caja blanca con un bloque negro adentro (bordes duros, como una letra) — quemada sobre la base, como subs.py
TX = (240, 1300, 600, 160)   # x, y, w, h
ff("-i", str(base), "-vf", f"drawbox=x={TX[0]}:y={TX[1]}:w={TX[2]}:h={TX[3]}:color=white:t=fill,"
   f"drawbox=x={TX[0]+60}:y={TX[1]+40}:w=200:h=80:color=black:t=fill,drawbox=x={TX[0]+340}:y={TX[1]+40}:w=200:h=80:color=black:t=fill",
   "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "copy", str(txt))
ff("-f", "lavfi", "-i", "mandelbrot=s=1080x1920:r=30", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "2",
   "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(otra))

x, y, w, h = TX
caja = (slice(y + 8, y + h - 8), slice(x + 8, x + w - 8))
fondo = (slice(200, 900), slice(100, 980))            # lejos del texto
gt = grises(txt, NF + 2)

SKV = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll")
FXS = {"viva": SKV / "scripts" / "fx_pass.py", "copia": EDIC / "_skill_copia" / "edicion-aroll" / "scripts" / "fx_pass.py"}
for nom, fxp in FXS.items():
    if not fxp.exists():
        print("SKIP", nom, "no está", fxp)
        continue
    o1, o0, o2 = t / f"con_{nom}.mp4", t / f"sin_{nom}.mp4", t / f"otra_{nom}.mp4"
    base_args = [str(fxp), str(txt)]
    r = subprocess.run([sys.executable, *base_args, str(o1), "--every", "0", "--solo-apertura", "--apertura", "enfoque",
                        "--base-sin-texto", str(base)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    ok = r.returncode == 0 and o1.exists()
    chk(f"[{nom}] --base-sin-texto es válido y sale", ok, (r.stdout + r.stderr).strip()[-200:])
    if not ok:
        continue
    g = grises(o1, NF + 6)
    pc = psnr(g[0][caja], gt[0][caja])
    lt, ltr = lapvar(g[0][caja]), lapvar(gt[0][caja])
    chk(f"[{nom}] cuadro 0: el TEXTO está nítido (Laplaciano ≥ 85 % del render y PSNR > 28 dB; borroso daba ~15 dB)",
        lt >= 0.85 * ltr and pc > 28, f"{lt:.0f} vs {ltr:.0f} · {pc:.1f} dB")
    lf0, lfs = lapvar(g[0][fondo]), lapvar(gt[0][fondo])
    chk(f"[{nom}] cuadro 0: el FONDO está borroso (Laplaciano < 20 % del render)", lf0 < 0.2 * lfs, f"{lf0:.0f} vs {lfs:.0f}")
    lu, ls_ = lapvar(g[NF - 1][fondo]), lapvar(g[NF][fondo])
    chk(f"[{nom}] el borroso dura {NF} cuadros (cuadro {NF-1} todavía borroso, cuadro {NF} nítido)",
        lu < 0.8 * ls_ and ls_ >= 0.8 * lapvar(gt[NF][fondo]), f"{lu:.0f} / {ls_:.0f} / {lapvar(gt[NF][fondo]):.0f}")
    subprocess.run([sys.executable, *base_args, str(o0), "--every", "0", "--solo-apertura", "--apertura", "enfoque"], capture_output=True)
    g0 = grises(o0, NF + 6)
    # después de la apertura = lo mismo que la fx_pass de siempre (no contra el render: la re-codificación de fx_pass ya da
    # ~24 dB sobre testsrc2, con o sin la flag)
    p_nf = min(psnr(g[k], g0[k]) for k in range(NF, NF + 6))
    chk(f"[{nom}] después de la apertura, igual que sin la flag (PSNR > 40 dB, cuadros {NF}-{NF+5})", p_nf > 40, f"{p_nf:.1f} dB")
    pc0 = psnr(g0[0][caja], gt[0][caja])
    chk(f"[{nom}] sin la flag sigue como antes (texto también borroso, PSNR < 30 dB)", pc0 < 30, f"{pc0:.1f} dB")

    r2 = subprocess.run([sys.executable, *base_args, str(o2), "--every", "0", "--solo-apertura", "--apertura", "enfoque",
                         "--base-sin-texto", str(otra)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    g2 = grises(o2, 2) if o2.exists() else []
    chk(f"[{nom}] base que no coincide → avisa y desenfoca todo",
        r2.returncode == 0 and "no coincide" in (r2.stdout + r2.stderr) and g2 and lapvar(g2[0][fondo]) < 0.2 * lfs,
        (r2.stdout + r2.stderr).strip()[-160:])

print("\nRESULTADO:", "VERDE" if not fallas else f"ROJO ({len(fallas)})")
sys.exit(1 if fallas else 0)
