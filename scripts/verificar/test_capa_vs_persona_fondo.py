# -*- coding: utf-8 -*-
"""test_capa_vs_persona_fondo.py — 01-11 (Leandro, PERMANENTE): `capa_vs_persona --pisa-pelo` (el CARTEL) mide a las personas
del B-ROLL / FONDO sólo por la CARA; el que habla (pip, a-roll, croma) sigue como antes.
(1) funciones puras: `fondos_de_edit` (split/split-inv/full/verde de edit/), `zonas_en` (verde sin pip = NO es fondo),
    `de_fondo` (dentro del pip = el que habla), `caras_de_fondo` (score, tamaño, silueta, cara segura), `holgura`.
(2) casos REALES (se SALTEAN si falta el material): H69-R3 ad5 y H68-R3 ad3 con los argumentos del cierre → VERDE (antes ROJO
    por el pelo de la persona del fondo) · ad5 con `--sin-fondo` → ROJO (lo de antes) · una caja blanca sobre la CARA de la
    mujer del fondo de ad5 → ROJO «CARA del b-roll» · una caja sobre la cara del que habla (pip) → ROJO «cabeza+cuello».
Uso: python scripts/verificar/test_capa_vs_persona_fondo.py   (exit 0 = pasa; los mp4 sintéticos van a una carpeta temporal)
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.stdout.reconfigure(encoding="utf-8")
import capa_vs_persona as CVP  # noqa: E402

GATE = EDIC / "scripts" / "verificar" / "capa_vs_persona.py"
DL = Path.home() / "Downloads"
AD5 = DL / "FOUNDER" / "FOUNDER-H69-R3-COMO-DORMIS" / "ad5" / "edit"
AD3 = DL / "FOUNDER" / "FOUNDER-H68-R3-GINKGO" / "ad3" / "edit"
PIP = "0,1056,614,1920"
fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def wj(p, d):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def gate(con, sin, *args):
    r = subprocess.run([sys.executable, "-X", "utf8", str(GATE), str(con), str(sin), *map(str, args)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode, r.stdout + r.stderr


def rojas(out):
    return [l.strip() for l in out.splitlines() if l.strip().startswith("!!")]


def tapar(src, dst, x, y, w, h, dur=2.0):
    """`src` con una caja blanca LLENA en (x, y, w, h) durante `dur` s (el «cartel» sintético)."""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-t", f"{dur}", "-an", "-vf",
                    f"drawbox=x={x}:y={y}:w={w}:h={h}:color=white:t=fill", "-c:v", "libx264", "-crf", "12",
                    "-pix_fmt", "yuv420p", str(dst)], check=True)


tmp = Path(tempfile.mkdtemp(prefix="test_cvp_fondo_"))
try:
    # ── (1) funciones puras ────────────────────────────────────────────────────────────────────────────────────────────
    e = tmp / "p" / "edit"
    wj(e / "split.json", {"costura_y": 1000, "planos": [{"t0": 0.0, "t1": 2.0, "modo": "split"},
                                                        {"t0": 2.0, "t1": 3.0, "modo": "split", "orden": "clip_arriba"},
                                                        {"t0": 3.0, "t1": 4.0, "modo": "full"}]})
    wj(e / "compose.json", {"inserts": [{"t0": 5.0, "t1": 6.0, "zona": [0, 0, 1080, 1920]},
                                        {"t0": 6.0, "t1": 7.0, "zona": [0, 0, 1080, 1920], "card": True}]})
    F = CVP.fondos_de_edit(e)
    caj = {(round(f[4], 1), f[6]): f[:4] for f in F}
    chk("(1a) split = fondo DEBAJO de la costura", caj.get((0.0, "split")) == (0, 1000, 1080, 1920), F)
    chk("(1b) split-inv (clip arriba) = fondo ARRIBA de la costura", caj.get((2.0, "split-inv")) == (0, 0, 1080, 1000), F)
    chk("(1c) full = todo el cuadro", caj.get((3.0, "full")) == (0, 0, 1080, 1920), F)
    chk("(1d) insert de pantalla completa = verde; la card NO", (5.0, "verde") in caj and (6.0, "verde") not in caj, F)
    chk("(1e) sin edit/ legible → []", CVP.fondos_de_edit(tmp / "no-existe") == [])
    pip = [CVP.leer_zona(PIP + "@5.0-6.0")]
    chk("(1f) verde SIN pip activo NO es fondo (croma: el que habla al medio)", CVP.zonas_en(F, [], 5.5) == [])
    chk("(1g) verde CON pip activo = todo el cuadro", CVP.zonas_en(F, pip, 5.5) == [(0, 0, 1080, 1920)])
    chk("(1h) split no necesita pip", CVP.zonas_en(F, [], 1.0) == [(0, 1000, 1080, 1920)])
    chk("(1i) fuera de todo tramo (a-roll) → []", CVP.zonas_en(F, pip, 8.0) == [])
    Z, P = [(0, 0, 1080, 1920)], [(0, 1056, 614, 1920)]
    chk("(1j) cara dentro del pip = el que habla", CVP.de_fondo(300, 1300, Z, P) is False)
    chk("(1k) cara fuera del pip, en la zona = fondo", CVP.de_fondo(540, 600, Z, P) is True)
    chk("(1l) sin zona = nunca fondo", CVP.de_fondo(540, 600, [], P) is False)
    alfa = np.zeros((960, 540), np.uint8)
    alfa[200:500, 150:400] = 255                     # persona a media resolución: x 300-800, y 400-1000 en 1080×1920
    caras = [(400, 450, 600, 700, 0.75),             # sobre la silueta, 0,75 → cuenta
             (100, 100, 118, 118, 0.90),             # 18 px → ruido
             (850, 300, 1000, 500, 0.65),            # fuera de la silueta y < CARA_SEGURA → no
             (850, 1500, 1000, 1700, 0.90),          # fuera de la silueta pero >= CARA_SEGURA → cuenta
             (200, 1200, 400, 1400, 0.95),           # dentro del pip → el que habla
             (450, 500, 600, 650, 0.55)]             # score bajo → no
    got = [c[:4] for c in CVP.caras_de_fondo(caras, alfa, Z, P)]
    chk("(1m) caras_de_fondo: silueta+score, segura sin silueta; ruido, pip y score bajo fuera",
        got == [(400, 450, 600, 700), (850, 1500, 1000, 1700)], got)
    chk("(1n) holgura: separadas 45 px / pisadas -20 px",
        CVP.holgura((134, 10, 943, 425), (346, 470, 746, 1007)) == 45
        and CVP.holgura((134, 10, 943, 425), (346, 405, 746, 1007)) == -20)
    chk("(1o) leer_zona sin tiempo = siempre activa", CVP.leer_zona("1,2,3,4")[4:] == (float("-inf"), float("inf")))

    # ── (2) casos reales ───────────────────────────────────────────────────────────────────────────────────────────────
    if (AD5 / "final_txt.mp4").exists() and (AD5 / "final.mp4").exists():
        pips5 = sum((["--cortar-caja", f"{PIP}@{a}"] for a in ("0.000-1.833", "1.833-2.967", "2.967-4.967", "4.967-6.900")), [])
        rc, out = gate(AD5 / "final_txt.mp4", AD5 / "final.mp4", "--desde", "0.0", "--hasta", "6.9", "--pisa-pelo",
                       "--por-franja", "160", *pips5)
        chk("(2a) H69-R3 ad5 (cartel sobre el PELO de la mujer del fondo) → VERDE", rc == 0 and "verde" in out, out[-600:])
        chk("(2b) … y lo informa como permitido («~», regla 01-11)", "PERMITIDO" in out, out[-600:])
        rc, out = gate(AD5 / "final_txt.mp4", AD5 / "final.mp4", "--desde", "0.0", "--hasta", "1.0", "--pisa-pelo",
                       "--por-franja", "160", "--sin-fondo", *pips5)
        chk("(2c) ad5 con --sin-fondo → ROJO (lo de antes del 01-11)", rc == 1 and rojas(out), out[-600:])
        cara = tmp / "ad5_cara.mp4"
        tapar(AD5 / "final.mp4", cara, 134, 430, 809, 300)
        rc, out = gate(cara, AD5 / "final.mp4", "--edit", AD5, "--desde", "0.0", "--hasta", "1.8", "--pisa-pelo", *pips5)
        chk("(2d) caja sobre la CARA de la mujer del fondo → ROJO «CARA del b-roll»",
            rc == 1 and any("CARA del b-roll" in l for l in rojas(out)), out[-600:])
        habla = tmp / "ad5_habla.mp4"
        tapar(AD5 / "final.mp4", habla, 40, 1080, 520, 300)
        rc, out = gate(habla, AD5 / "final.mp4", "--edit", AD5, "--desde", "0.0", "--hasta", "1.8", "--pisa-pelo", *pips5)
        chk("(2e) caja sobre la cara del que HABLA (pip) → ROJO «cabeza+cuello» (sin cambios)",
            rc == 1 and any("cabeza+cuello" in l for l in rojas(out)), out[-600:])
    else:
        print("SALTA (2a-2e): falta el material de H69-R3 ad5")
    if (AD3 / "final_txt.mp4").exists() and (AD3 / "final.mp4").exists():
        pips3 = sum((["--cortar-caja", f"{PIP}@{a}"] for a in
                     ("0.000-1.467", "1.467-2.933", "2.933-3.833", "3.833-5.333", "5.333-6.767")), [])
        rc, out = gate(AD3 / "final_txt.mp4", AD3 / "final.mp4", "--desde", "0.0", "--hasta", "6.77", "--pisa-pelo", *pips3)
        chk("(2f) H68-R3 ad3 (cartel sobre cabeza de espaldas / manos del fondo) → VERDE", rc == 0 and "verde" in out, out[-600:])
    else:
        print("SALTA (2f): falta el material de H68-R3 ad3")
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(S): ' + ', '.join(fallas)}")
sys.exit(1 if fallas else 0)
