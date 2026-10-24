# ¿El entregable trae el tono tinnitus (~4 kHz) en cada b-roll full? Compara la energía 3,5-4,5 kHz del entregable
# contra la base sin sonido de b-roll (edit/av_nosubs.mp4) en la ventana de cada plano full de split.json.
import json, subprocess, sys
from pathlib import Path
import numpy as np

T = Path(r"C:/Users/user/Downloads/FOUNDER/FOUNDER-H63-RENOVADA-8")
F = Path(r"C:/Users/user/Downloads/FINAL CLAUDE/FOUNDER-H63-RENOVADA-8")
SR = 22050


def audio(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True)
    return np.frombuffer(r.stdout, np.float32)


def banda(x, t0, t1):
    s = x[int(t0 * SR):int(t1 * SR)]
    if len(s) < 512:
        return 0.0
    f = np.fft.rfftfreq(len(s), 1 / SR)
    m = np.abs(np.fft.rfft(s * np.hanning(len(s)))) ** 2
    return float(m[(f > 3500) & (f < 4500)].sum() / max(m.sum(), 1e-12))


for ad in sys.argv[1:]:
    ent = F / f"FOUNDER-H63-RENOVADA-8-{ad}.mp4"
    base = T / ad / "edit" / "av_nosubs.mp4"
    sp = T / ad / "edit" / "split.json"
    if not (ent.exists() and base.exists() and sp.exists()):
        print(ad, "falta archivo"); continue
    e, b = audio(ent), audio(base)
    for p in json.loads(sp.read_text(encoding="utf-8")).get("planos", []):
        if not p.get("clip"):
            continue
        t0, t1 = float(p["t0"]), float(p["t1"])
        be, bb = banda(e, t0, t1), banda(b, t0, t1)
        print(f"{ad} {t0:.2f}-{t1:.2f} banda4k entregable {be:.4f} base {bb:.4f} x{be / max(bb, 1e-9):.1f} -> "
              f"{'TONO' if be > 3 * bb and be > 0.01 else 'sin tono'} · {Path(p.get('clip', '')).name[:40]}")
