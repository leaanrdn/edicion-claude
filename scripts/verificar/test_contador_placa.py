# -*- coding: utf-8 -*-
"""test_contador_placa.py — 27-10 (H67-R1 ad4): `contador_placa.py` saca UN mp4 por tramo (≤ 2,2 s, nombres -k1…-kN) con su
sidecar «origen: contador_placa» (no exime del tope); la cifra es blanca y sube, en `--pregunta` queda «$ ¿?» DORADO;
el texto entra al 75 % del ancho y el contraste WCAG ≥ 4,5 (si no, corta).
Uso: python scripts/verificar/test_contador_placa.py   (exit 0 = pasa; renderiza ~1,5 s de video en tmp)

Casos: (1) 2 mp4, cuadros = (tramo + cola)·30 · (2) sidecar sin exención, cifra que sube, «$ ¿?» desde la pregunta ·
(3) antes de la pregunta hay blanco y nada dorado; después dorado y nada blanco · (4) caja del texto ≤ 75 % del ancho ·
(5) color con contraste < 4,5 → error, no escribe · (6) tramo de 2,5 s → error · (7) `broll_reuso_founder` no lo toma
por clip del banco."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
sys.path.insert(0, str(EDIC / "scripts" / "banco"))
import broll_reuso_founder as BRF  # noqa: E402
import tope_broll as TB  # noqa: E402

SCRIPT = EDIC / "scripts" / "componer" / "contador_placa.py"
NOW = 0x08000000 if sys.platform == "win32" else 0
fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def correr(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True, encoding="utf-8",
                          errors="replace", creationflags=NOW)


def cuadro(mp4, f):
    cap = cv2.VideoCapture(str(mp4))
    cap.set(cv2.CAP_PROP_POS_FRAMES, f)
    ok, fr = cap.read()
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    cap.release()
    return (cv2.cvtColor(fr, cv2.COLOR_BGR2RGB) if ok else None), n


def tintas(im):
    """(n.º píxeles blancos, n.º píxeles dorados ~C8941E)."""
    x = im.astype(int)
    blanco = ((x > 225).all(2)).sum()
    dorado = ((np.abs(x - [200, 148, 30]).max(2)) < 40).sum()
    return int(blanco), int(dorado)


tmp = Path(tempfile.mkdtemp(prefix="test_contador_placa_"))
try:
    base = tmp / "ad4" / "broll" / "hxx-ad4-contador.mp4"
    pr = correr("--out", base, "--tramos", "0@0.5,0.5@1.1", "--pregunta", "0.8", "--cola", "0.1")
    mp4s = [base.with_name(f"hxx-ad4-contador-k{i}.mp4") for i in (1, 2)]
    chk("(0) el render sale bien", pr.returncode == 0 and all(m.exists() for m in mp4s), (pr.stdout + pr.stderr)[-500:])
    if not all(m.exists() for m in mp4s):
        raise SystemExit
    nfs = [cuadro(m, 0)[1] for m in mp4s]
    chk("(1) 2 mp4, cuadros = (tramo + cola)·30", nfs == [18, 21], str(nfs))
    s1, s2 = (json.loads(Path(str(m) + ".json").read_text(encoding="utf-8")) for m in mp4s)
    chk("(2) sidecar «contador_placa», sin exención, cifra que sube y «$ ¿?» desde la pregunta",
        s1["origen"] == s2["origen"] == "contador_placa" and all(TB.exento_tope("split", m) is None for m in mp4s)
        and s1["cifra_entra"] == "$ 0" and s1["cifra_fin_plano"] != "$ 0" and s2["cifra_fin_plano"] == "$ " + chr(0xBF) + "?"
        and abs(s2["pregunta_en_mp4"] - 0.3) < 0.04 and min(s2["contraste_wcag"].values()) >= 4.5, f"{s1} {s2}"[:400])
    b1, d1 = tintas(cuadro(mp4s[1], 3)[0])      # 0,6 s de pieza: antes de la pregunta
    b2, d2 = tintas(cuadro(mp4s[1], 12)[0])     # 0,9 s: después
    chk("(3) antes: blanco sin dorado · después: dorado sin blanco", b1 > 2000 and d1 < 50 and d2 > 2000 and b2 < 50,
        f"{(b1, d1)} {(b2, d2)}")
    chk("(4) caja del texto ≤ 75 % del ancho (escala mayor)", s2["ancho_texto_pct"] <= 75.5 and s1["ancho_texto_pct"] < 75.5,
        f"{s1['ancho_texto_pct']} {s2['ancho_texto_pct']}")
    pr = correr("--out", tmp / "gris" / "x-contador.mp4", "--tramos", "0@0.5", "--pregunta", "0.4", "--color", "444444")
    chk("(5) contraste < 4,5 → error, no escribe", pr.returncode != 0 and not (tmp / "gris").exists(), pr.stdout[-200:])
    pr = correr("--out", tmp / "largo" / "x-contador.mp4", "--tramos", "0@2.5", "--pregunta", "2.0")
    chk("(6) tramo de 2,5 s → error", pr.returncode != 0 and not (tmp / "largo").exists(), pr.stdout[-200:])
    chk("(7) broll_reuso_founder: «-contador-kN» no es clip del banco", not BRF.es_broll("ad4/broll/hxx-ad4-contador-k2.mp4"))
except SystemExit:
    pass
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print(f"{'OK' if not fallas else 'FALLAN ' + str(len(fallas))} test_contador_placa")
sys.exit(1 if fallas else 0)
