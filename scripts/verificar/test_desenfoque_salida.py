# -*- coding: utf-8 -*-
"""test_desenfoque_salida.py — 27-10 (H67-R1 ad3, «oscurecido como de noche»): `desenfoque_tramo.py` con `--sigma 0` SÓLO
oscurece (no desenfoca), `--salida N` vuelve en rampa a la luz en los N cuadros antes de T1, sin `--salida` la salida es
la de siempre, y `desenfoque_ventanas` NO exime el texto sobre la cara en un tramo de sólo oscurecido.
Uso: python scripts/verificar/test_desenfoque_salida.py   (exit 0 = pasa; video sintético 216×384 de 2,5 s en tmp)

Casos: (1) sigma 0 + rampa 15 + salida 12: brillo cuadro a cuadro = 1 − 0,7·k (entra, queda en 30 %, vuelve, T1 normal) ·
(2) sigma 0 no baja la nitidez más que el brillo · (3) sigma 7 sí desenfoca · (4) `_desenfoque.json` con «solo_oscurece» y
`tramos_aplicados` = [] · con sigma 7 el tramo cuenta · (5) sin --salida = cuadros idénticos a la copia previa del
script (`_backup-motor/2026-10-27-h67-placas/desenfoque_tramo.py`, si está)."""
import hashlib
import json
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
VIEJO = EDIC / "_backup-motor" / "2026-10-27-h67-placas" / "desenfoque_tramo.py"
NOW = 0x08000000 if sys.platform == "win32" else 0
fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def run(cmd):
    return subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8", errors="replace",
                          creationflags=NOW)


def cuadros(mp4):
    cap, out = cv2.VideoCapture(str(mp4)), []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        out.append(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY).astype(np.float32))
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


tmp = Path(tempfile.mkdtemp(prefix="test_desenfoque_salida_"))
try:
    e = edit_nuevo(tmp, "a")
    r = run([sys.executable, SCRIPT, e, "--tramo", "0.5", "2.0", "--sigma", "0", "--oscuro", "0.3", "--rampa", "15",
             "--salida", "12"])
    chk("(0) corre", r.returncode == 0, (r.stdout + r.stderr)[-400:])
    pre, out = cuadros(e / "av_nosubs_predesenfoque.mp4"), cuadros(e / "av_nosubs.mp4")
    f0, f1 = 15, 60

    def esperado(n):
        if not f0 <= n < f1:
            return 1.0
        k = min(1.0, (n - f0 + 1) / 15, (f1 - n) / 13)
        return 1 - 0.7 * k

    medidos = {n: out[n].mean() / pre[n].mean() for n in (5, 16, 22, 30, 45, 50, 55, 59, 60, 70)}
    err = {n: round(v - esperado(n), 3) for n, v in medidos.items()}
    chk("(1) brillo = 1 − 0,7·k: entra en 15, queda en 30 %, vuelve en 12, T1 normal",
        len(out) == len(pre) == 75 and all(abs(x) < 0.04 for x in err.values()), f"error por cuadro {err}")
    rel = (nitidez(out[45]) / nitidez(pre[45])) / (medidos[45] ** 2)
    chk("(2) sigma 0 no desenfoca (nitidez/brillo² ≈ 1)", 0.75 < rel < 1.3, f"{rel:.2f}")
    js = json.loads((e / "_desenfoque.json").read_text(encoding="utf-8"))
    chk("(4a) json: solo_oscurece + salida, y tramos_aplicados = []",
        js.get("solo_oscurece") is True and js.get("salida") == 12 and DV.tramos_aplicados(e, verbose=False) == [], str(js))

    b = edit_nuevo(tmp, "b")
    r = run([sys.executable, SCRIPT, b, "--tramo", "0.5", "2.0"])
    pre_b, out_b = cuadros(b / "av_nosubs_predesenfoque.mp4"), cuadros(b / "av_nosubs.mp4")
    rel_b = (nitidez(out_b[45]) / nitidez(pre_b[45])) / ((out_b[45].mean() / pre_b[45].mean()) ** 2)
    chk("(3) sigma 7 (default) sí desenfoca", r.returncode == 0 and rel_b < 0.35, f"{rel_b:.2f}")
    chk("(4b) con sigma 7 el tramo cuenta como desenfoque", DV.tramos_aplicados(b, verbose=False) == [(0.5, 2.0)])

    if VIEJO.exists():
        c = edit_nuevo(tmp, "c")
        shutil.copy2(b / "av_nosubs_predesenfoque.mp4", c / "av_nosubs.mp4")      # MISMA entrada que b
        r = run([sys.executable, VIEJO, c, "--tramo", "0.5", "2.0"])
        h = [hashlib.sha1(np.round(g).astype(np.uint8).tobytes()).hexdigest() for g in cuadros(c / "av_nosubs.mp4")]
        hb = [hashlib.sha1(np.round(g).astype(np.uint8).tobytes()).hexdigest() for g in out_b]
        chk("(5) sin --salida: cuadros idénticos a los del script de antes", r.returncode == 0 and h == hb,
            f"{sum(x != y for x, y in zip(h, hb))} cuadros distintos de {len(h)}")
    else:
        print("—    (5) sin copia previa: salteado")
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print(f"{'OK' if not fallas else 'FALLAN ' + str(len(fallas))} test_desenfoque_salida")
sys.exit(1 if fallas else 0)
