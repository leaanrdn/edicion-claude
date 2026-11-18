# -*- coding: utf-8 -*-
"""test_desenfoque_rampa_larga.py — 17-11 (XCEPTION P5b ENFOQUE, técnica I06 «revelación por enfoque de una placa»):
`desenfoque_tramo.py --rampa-larga N --sin-oscurecer` = el tramo queda borroso SIN oscurecer y en los últimos N cuadros antes de
T1 el desenfoque se va con la curva medida (coseno: arranca lento, legible ≈ cuadro 15 de 18; ficha 20 R6). Forma copiada de
`test_desenfoque_salida.py` (mismo video sintético 216×384 de 2,5 s, `cuadros`/`nitidez`, golden contra la copia de antes).
Uso: python scripts/verificar/test_desenfoque_rampa_larga.py   (exit 0 = pasa)

Casos: (0) corre con los flags nuevos · (1) sin oscurecer: brillo = el del fuente en todo el tramo · (2) σ cuadro a cuadro
(estimado contra el fuente desenfocado) = 7 hasta T1−18 y baja con la curva · (3) legible en el cuadro 15 de la rampa, todavía
borroso en el 9 · (4) T1 nítido · (5) `_desenfoque.json` anota rampa_larga / sin_oscurecer y el tramo cuenta como desenfoque ·
(6) `--salida` + `--rampa-larga` = error · (7) GOLDEN: sin flags nuevos, mp4 y json byte-iguales a
`scripts/componer/_viejos/desenfoque_tramo.antes-xc-1711.py` (default y oscurecido con salida)."""
import hashlib
import json
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
import desenfoque_ventanas as DV  # noqa: E402

SCRIPT = EDIC / "scripts" / "componer" / "desenfoque_tramo.py"
VIEJO = EDIC / "scripts" / "componer" / "_viejos" / "desenfoque_tramo.antes-xc-1711.py"
NOW = 0x08000000 if sys.platform == "win32" else 0
fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def run(cmd):
    return subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8", errors="replace",
                          creationflags=NOW)


def cuadros(mp4, color=False):
    cap, out = cv2.VideoCapture(str(mp4)), []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        out.append(fr if color else cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY).astype(np.float32))
    cap.release()
    return out


def nitidez(g):
    return float(cv2.Laplacian(g, cv2.CV_32F).var())


def edit_nuevo(tmp, nombre):
    e = tmp / nombre
    e.mkdir()
    r = run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=216x384:r=30:d=2.5", "-f", "lavfi", "-i",
             "sine=f=440:d=2.5", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
             e / "av_nosubs.mp4"])
    if r.returncode:
        sys.exit("ffmpeg: " + r.stderr[-300:])
    return e


def sigma_est(out_c, pre_c):
    """σ del gaussiano que mejor explica out a partir de pre (grilla 0-8 cada 0,25; 0 = sin blur)."""
    best = None
    for s in np.arange(0, 8.01, 0.25):
        y = cv2.GaussianBlur(pre_c, (0, 0), float(s)) if s > 0.3 else pre_c
        e = float(np.mean((y.astype(np.float32) - out_c.astype(np.float32)) ** 2))
        if best is None or e < best[0]:
            best = (e, float(s))
    return best[1]


SIG, N, F0, F1 = 7.0, 18, 15, 60      # tramo 0,5-2,0 s a 30 fps


def sigma_esp(n):
    """La curva pedida: σ completo desde F0 (rampa 1) y, en los últimos N cuadros, 0,5 − 0,5·cos(π·q), q = (F1 − n)/(N + 1)."""
    if not F0 <= n < F1:
        return 0.0
    k = 1.0
    if n >= F1 - N:
        k = 0.5 - 0.5 * math.cos(math.pi * (F1 - n) / (N + 1))
    return SIG * k


tmp = Path(tempfile.mkdtemp(prefix="test_desenfoque_rampa_larga_"))
try:
    e = edit_nuevo(tmp, "a")
    r = run([sys.executable, SCRIPT, e, "--tramo", "0.5", "2.0", "--sigma", SIG, "--rampa", "1", "--rampa-larga", N, "--sin-oscurecer"])
    chk("(0) corre con --rampa-larga 18 --sin-oscurecer", r.returncode == 0, (r.stdout + r.stderr).strip()[-300:])
    if r.returncode == 0:
        pre, out = cuadros(e / "av_nosubs_predesenfoque.mp4"), cuadros(e / "av_nosubs.mp4")
        pre_c, out_c = cuadros(e / "av_nosubs_predesenfoque.mp4", True), cuadros(e / "av_nosubs.mp4", True)
        br = {n: round(out[n].mean() / pre[n].mean() - 1, 3) for n in (15, 20, 30, 41, 45, 50, 55, 59)}
        chk("(1) sin oscurecer: brillo del tramo = el del fuente (±3 %)", len(out) == len(pre) == 75 and all(abs(v) < 0.03 for v in br.values()),
            f"desvío por cuadro {br}")
        muestras = (15, 25, 41, 42, 45, 48, 51, 54, 56, 59)
        est = {n: sigma_est(out_c[n], pre_c[n]) for n in muestras}
        esp = {n: round(sigma_esp(n), 2) for n in muestras}
        print("    σ estimado / esperado por cuadro:", {n: (est[n], esp[n]) for n in muestras})
        chk("(2) σ cuadro a cuadro = la curva (7 hasta T1−18, después coseno) ±0,6", all(abs(est[n] - esp[n]) <= 0.6 for n in muestras),
            str({n: (est[n], esp[n]) for n in muestras if abs(est[n] - esp[n]) > 0.6}))
        j15, j9 = F1 - N + 14, F1 - N + 8          # cuadro 15 y 9 de la rampa (1-based)
        chk("(3) legible en el cuadro 15 de 18 (σ ≤ 1) y todavía borroso en el 9 (σ ≥ 3)", est[56] <= 1.0 and sigma_est(out_c[j9], pre_c[j9]) >= 3.0,
            f"σ15={sigma_est(out_c[j15], pre_c[j15])} σ9={sigma_est(out_c[j9], pre_c[j9])}")
        chk("(4) T1 nítido (nitidez ≥ 90 % del fuente)", nitidez(out[F1]) >= 0.9 * nitidez(pre[F1]), f"{nitidez(out[F1]):.0f} vs {nitidez(pre[F1]):.0f}")
        js = json.loads((e / "_desenfoque.json").read_text(encoding="utf-8"))
        chk("(5) json: rampa_larga 18 + sin_oscurecer + oscuro 1, y el tramo cuenta como desenfoque",
            js.get("rampa_larga") == N and js.get("sin_oscurecer") is True and js.get("oscuro") == 1.0
            and DV.tramos_aplicados(e, verbose=False) == [(0.5, 2.0)], str(js))

    x = edit_nuevo(tmp, "x")
    r = run([sys.executable, SCRIPT, x, "--tramo", "0.5", "2.0", "--salida", "6", "--rampa-larga", "12"])
    chk("(6) --salida y --rampa-larga juntos = error (son dos salidas distintas)", r.returncode != 0 and "rampa-larga" in (r.stdout + r.stderr),
        (r.stdout + r.stderr).strip()[-200:])

    if VIEJO.exists():
        for caso, args in (("default", ["--tramo", "0.5", "2.0"]),
                           ("oscurecido+salida", ["--tramo", "0", "2.0", "--sigma", "0", "--oscuro", "0.30", "--rampa", "15", "--salida", "12"]),
                           ("dos tramos", ["--tramo", "0.2", "0.9", "--tramo", "1.4", "2.2", "--sigma", "5", "--rampa", "6"])):
            ha = []
            for lado, script in (("antes", VIEJO), ("ahora", SCRIPT)):
                d = edit_nuevo(tmp, f"g_{lado}_{len(ha)}_{caso.replace('+', '_').replace(' ', '_')}")
                if lado == "ahora":
                    shutil.copy2(ha[0][2], d / "av_nosubs.mp4")       # MISMA entrada que el de antes
                src = d / "av_nosubs.mp4"
                src_copia = tmp / f"src_{caso.replace('+', '_').replace(' ', '_')}.mp4"
                if lado == "antes":
                    shutil.copy2(src, src_copia)
                r = run([sys.executable, script, d] + args)
                ha.append((r.returncode, hashlib.sha256((d / "av_nosubs.mp4").read_bytes()).hexdigest(), src_copia,
                           (d / "_desenfoque.json").read_bytes() if (d / "_desenfoque.json").exists() else None))
            chk(f"(7) golden «{caso}»: sin flags nuevos, mp4 y _desenfoque.json byte-iguales al script de antes",
                ha[0][0] == ha[1][0] == 0 and ha[0][1] == ha[1][1] and ha[0][3] == ha[1][3],
                f"rc {ha[0][0]}/{ha[1][0]} mp4 {'=' if ha[0][1] == ha[1][1] else '≠'} json {'=' if ha[0][3] == ha[1][3] else '≠'}")
    else:
        print("—    (7) sin copia previa en _viejos/: salteado")
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print(f"{'OK' if not fallas else 'FALLAN ' + str(len(fallas))} test_desenfoque_rampa_larga")
sys.exit(1 if fallas else 0)
