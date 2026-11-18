# -*- coding: utf-8 -*-
"""test_cartel_hook_color.py — 16-11 (HERRAMIENTA A1, gate `cartel_hook_una_altura` «sigue rojo» 33 % → raíz).

RAÍZ (falso positivo del GATE, no de texto_pantalla): `medir_video` sacaba la caja del cartel con la diferencia en GRIS
final_txt − final. Una CAJA DE COLOR cuyo gris se parece al del fondo desaparece de la diferencia y la caja medida pasa a
ser la de las LETRAS (más adentro): el cartel quieto «cambia de lugar». Real: H72-LEAN ad7 caja naranja #F5821F (gris ≈ 153)
sobre pared beige (gris ≈ 180) → caja y 30-58 (Δ28 > 24, rojo dos veces y declarado); H71-LEAN ad6 estilo roja → Δ24-25
(rojo 1 vez). Medido con la diferencia MÁXIMA POR CANAL (RGB): Δ0 en los dos.
Arreglo: `cartel_hook_una_altura.medir_video` mide en RGB (máx por canal) y en STREAMING (`iter_video`, memoria constante:
RGB ×3 que gris; H71 ad6 = 162 cuadros).

    python -P scripts/verificar/test_cartel_hook_color.py           (sintético; segundos)
    python -P scripts/verificar/test_cartel_hook_color.py --real    (+ el gate sobre H72-LEAN ad7 y H71-LEAN ad6: sólo LEE)
Forma copiada de test_gates_cartel_eventual.py (video() + pieza() + gate() en una carpeta temporal).
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.stdout.reconfigure(encoding="utf-8")
W, H, FPS, DUR = 1080, 1920, 10, 3.0
GATE = EDIC / "scripts" / "verificar" / "cartel_hook_una_altura.py"
NARANJA, LETRA = (245, 130, 31), (16, 16, 16)
BEIGE, OSCURO = (190, 182, 170), (40, 40, 48)       # gris ≈ 183 (≈ caja naranja 153: diff < 60) · gris ≈ 41

fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def wj(p, d):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def video(p, cartel, caja=NARANJA):
    """mp4 RGB: fondo BEIGE en la 1.ª mitad y OSCURO en la 2.ª (como los cambios de plano de H72 ad7); con `cartel`, la caja de
    color en y 30-311 (x 138-941) con 3 renglones de «letra» oscura adentro (y 58-276) — UN cartel QUIETO."""
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-crf", "8", "-pix_fmt", "yuv420p", str(p)]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(int(DUR * FPS)):
        f = np.empty((H, W, 3), np.uint8)
        f[:] = BEIGE if k < DUR * FPS / 2 else OSCURO
        if cartel:
            f[30:312, 138:942] = caja
            for y0 in (58, 140, 222):
                f[y0:y0 + 54, 176:902] = LETRA
        pr.stdin.write(f.tobytes())
    pr.stdin.close()
    pr.wait()


def pieza(base, nombre, caja=NARANJA):
    t = base / nombre
    e = t / "ad1" / "edit"
    e.mkdir(parents=True, exist_ok=True)
    wj(t / "_edicion.json", {"ad1": {"cartel": "¿Cuánto tarda Mentra\nen bajar el zumbido\nen el oído?",
                                     "cartel_opts": "--estilo blanca --desde 0 --hasta 3 --lado arriba --y-manual 290"}})
    video(e / "final.mp4", False)
    video(e / "final_txt.mp4", True, caja)
    wj(e / "final_txt.json", {"estilo": "blanca", "texto": "¿Cuánto tarda Mentra\nen bajar el zumbido\nen el oído?", "y": 30,
                              "alto": 282, "tinta_top": 0, "tinta_bot": 282, "desde": 0.0, "hasta": 3.0,
                              "colores": {"caja": list(caja), "letra": list(LETRA)}})
    return t


def gate(t, pz="ad1"):
    r = subprocess.run([sys.executable, "-P", str(GATE), str(t), pz], capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


tmp = Path(tempfile.mkdtemp(prefix="test_hook_color_"))
try:
    rc, out = gate(pieza(tmp, "NARANJA"))
    chk("(1) caja NARANJA quieta sobre fondo beige→oscuro: UNA altura → OK (antes Δy 28 = falso rojo)", rc == 0, out.strip()[-300:])
    chk("(1) la caja medida es la CAJA (y 30), no las letras (y 58)", "caja y 30-30" in out, out.strip()[-300:])
    rc, out = gate(pieza(tmp, "BLANCA", (250, 250, 250)))
    chk("(2) caja blanca (gris distinto del fondo, como siempre) → OK", rc == 0, out.strip()[-300:])
    # (3) un cartel que DE VERDAD cambia de altura sigue en ROJO (el arreglo no afloja el gate)
    t = pieza(tmp, "PARTIDO")
    e = t / "ad1" / "edit"
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-crf", "8", "-pix_fmt", "yuv420p", str(e / "final_txt.mp4")]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(int(DUR * FPS)):
        f = np.empty((H, W, 3), np.uint8)
        f[:] = BEIGE if k < DUR * FPS / 2 else OSCURO
        y0 = 30 if k < DUR * FPS / 2 else 330
        f[y0:y0 + 282, 138:942] = NARANJA
        pr.stdin.write(f.tobytes())
    pr.stdin.close()
    pr.wait()
    rc, out = gate(t)
    chk("(3) cartel naranja que SALTA de y 30 a y 330 → ROJO", rc == 1 and "CAMBIA de lugar" in out, out.strip()[-300:])

    if "--real" in sys.argv:          # la tanda real sólo se LEE (el gate no escribe nada)
        for tanda, pz in (("H72-LEAN", "ad7"), ("H71-LEAN", "ad6")):
            if not (Path.home() / "Downloads" / tanda / pz / "edit" / "final_txt.mp4").exists():
                print(f"SIN DATOS --real: falta {tanda}/{pz}/edit/final_txt.mp4")
                continue
            rc, out = gate(tanda, pz)
            lin = [ln.strip() for ln in out.splitlines() if "caja y" in ln]
            chk(f"--real {tanda} {pz}: cartel quieto → OK", rc == 0, (lin or [out.strip()[-200:]])[0])
            import re
            m = re.search(r"caja y \S+ \(Δ([\d.]+)\)", lin[0]) if lin else None
            chk(f"--real {tanda} {pz}: Δy medido ≤ 8 px (un PNG quieto; antes 24-28 = ruido de la medida en gris)",
                bool(m) and float(m.group(1)) <= 8, lin[0] if lin else "sin caja")
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(S): ' + ', '.join(fallas)}")
sys.exit(1 if fallas else 0)
