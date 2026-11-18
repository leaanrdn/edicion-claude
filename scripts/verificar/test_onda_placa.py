# -*- coding: utf-8 -*-
"""test_onda_placa.py — 27-10 (H67-R1 ad2): `onda_placa.py` saca UN mp4 por estado (≤ 2,2 s, nombres -o1…-oN), cada uno con
su sidecar «origen: onda_placa» que NO exime del tope (la única exención es la pizarra), y el contenido es el pedido:
ondula = onda blanca con altura · plana = línea dorada sin altura · agitada = roja más alta · zoom seco = línea más gruesa.
Uso: python scripts/verificar/test_onda_placa.py   (exit 0 = pasa; renderiza ~2 s de video en tmp)

Casos: (1) 4 mp4 con nombres distintos y cuadros = (plano + cola)·30 · (2) sidecars «onda_placa», sin exención (split ni
full) · (3) split.json de ejemplo con 4 planos contiguos, clips distintos · (4) forma y color por estado (píxeles) ·
(5) zoom seco en el 4.º · (6) un estado de 2,5 s corta con error y no escribe · (7) gate `broll_vs_reglas --solo-duracion`:
los 4 planos cuentan como b-roll sin rojo; un plano de onda de 2,8 s → rojo (no está exenta) · (8) `broll_reuso_founder`
no los toma por clips del banco."""
import contextlib
import io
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
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
sys.path.insert(0, str(EDIC / "scripts" / "banco"))
import broll_reuso_founder as BRF  # noqa: E402
import broll_vs_reglas as BR  # noqa: E402
import tope_broll as TB  # noqa: E402

SCRIPT = EDIC / "scripts" / "componer" / "onda_placa.py"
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


def trazo(im):
    """(alto px, ancho px, color medio RGB) de los píxeles del trazo (los que se apartan del fondo 1A1A1A)."""
    d = np.abs(im.astype(int) - 26).sum(2)
    ys, xs = np.nonzero(d > 150)
    if not len(ys):
        return 0, 0, (0, 0, 0)
    return int(ys.max() - ys.min()), int(xs.max() - xs.min()), tuple(int(v) for v in im[ys, xs].mean(0))


def gate(T, p):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = BR.solo_duracion([str(T), p])
    return rc, out.getvalue()


tmp = Path(tempfile.mkdtemp(prefix="test_onda_placa_"))
try:
    T = tmp / "FOUNDER-HXX-TEST"
    r = T / "ad2"
    (r / "edit").mkdir(parents=True)
    base = r / "broll" / "hxx-ad2-onda.mp4"
    est = [("ondula", 0.0, 0.5), ("plana", 0.5, 0.9), ("agitada", 0.9, 1.3), ("plana", 1.3, 1.8)]
    pr = correr("--out", base, "--estados", ",".join(f"{n}@{a}@{b}" for n, a, b in est), "--zoom", "1.6@1.4",
                "--cola", "0.1", "--split-json", r / "edit" / "split.json")
    mp4s = [r / "broll" / f"hxx-ad2-onda-o{i}.mp4" for i in range(1, 5)]
    chk("(0) el render sale bien", pr.returncode == 0 and all(m.exists() for m in mp4s), (pr.stdout + pr.stderr)[-500:])
    if not all(m.exists() for m in mp4s):
        raise SystemExit
    nfs = [cuadro(m, 0)[1] for m in mp4s]
    esp = [int(round(min(b - a + 0.1, TB.TOPE_BROLL_S) * 30)) for _, a, b in est]
    chk("(1) 4 mp4 distintos, cuadros = (plano + cola)·30", nfs == esp and len({m.name for m in mp4s}) == 4, f"{nfs} vs {esp}")
    sides = [json.loads(Path(str(m) + ".json").read_text(encoding="utf-8")) for m in mp4s]
    chk("(2) sidecar «onda_placa» con estado/tiempos y SIN exención",
        all(s["origen"] == "onda_placa" for s in sides) and [s["estado"] for s in sides] == [e[0] for e in est]
        and all(TB.marca_pizarra(m) is None and TB.exento_tope("split", m) is None for m in mp4s), str(sides[0])[:300])
    sj = json.loads((r / "edit" / "split.json").read_text(encoding="utf-8"))
    pl = sj["planos"]
    chk("(3) split.json de ejemplo: 4 planos contiguos, clips distintos, clip_arriba",
        len(pl) == 4 and all(p["modo"] == "split" and p["orden"] == "clip_arriba" for p in pl)
        and all(abs(x["t1"] - y["t0"]) < 1e-6 for x, y in zip(pl, pl[1:])) and len({p["clip"] for p in pl}) == 4
        and sj["costura_y"] == 960 and sj["fundido"] == 100, json.dumps(sj)[:300])
    tr = [trazo(cuadro(m, 6)[0]) for m in mp4s]       # cuadro 6 = 0,2 s adentro (antes del zoom del 4.º)
    (h1, w1, c1), (h2, w2, c2), (h3, w3, c3), (h4, w4, c4) = tr
    chk("(4a) ondula = blanca con altura", h1 > 60 and min(c1) > 150, str(tr[0]))
    chk("(4b) plana = dorada sin altura", h2 < 45 and c2[0] > c2[1] > c2[2] and c2[2] < 90, str(tr[1]))
    chk("(4c) agitada = roja y más alta que la ondulada", h3 > h1 and c3[0] > 150 and c3[1] < 110, str(tr[2]))
    hz, wz, _ = trazo(cuadro(mp4s[3], 12)[0])         # 1,7 s (zoom ×1,4 desde 1,6)
    chk("(5) zoom seco en el 4.º: línea más gruesa y más larga", hz > h4 * 1.2 and wz > w4 * 1.15, f"{(h4, w4)} → {(hz, wz)}")
    largo = tmp / "largo" / "x-onda.mp4"
    pr = correr("--out", largo, "--estados", "ondula@0@2.5")
    chk("(6) estado de 2,5 s → error, no escribe", pr.returncode != 0 and not (tmp / "largo" / "x-onda-o1.mp4").exists(),
        pr.stdout[-200:])

    words = [{"text": f"p{i}" + ("." if i == 7 else ""), "s": i * 0.25, "e": i * 0.25 + 0.2} for i in range(8)]
    (r / "edit" / "timeline.json").write_text(json.dumps({"words": words, "takes": [{"i": 0, "m": "01", "out0": 0}]}),
                                             encoding="utf-8")
    (r / "edit" / "split_modos.json").write_text(json.dumps([{"t0": p["t0"], "t1": p["t1"], "modo": "split",
                                                              "clip": Path(p["clip"]).name} for p in pl]), encoding="utf-8")
    rc, s = gate(T, "ad2")
    chk("(7a) gate tope: los 4 planos cuentan como b-roll, sin rojo ni exención",
        rc == 0 and "ad2: 4 b-roll · 0 rojo(s)" in s and "exento" not in s, s)
    q = T / "ad3"
    (q / "edit").mkdir(parents=True)
    (q / "edit" / "timeline.json").write_text(json.dumps({"words": words + [{"text": "x.", "s": 2.4, "e": 2.8}],
                                                          "takes": [{"i": 0, "m": "01", "out0": 0}]}), encoding="utf-8")
    m3 = q / "broll" / "hxx-ad3-onda-o1.mp4"
    m3.parent.mkdir(parents=True)
    shutil.copy2(mp4s[0], m3)
    shutil.copy2(str(mp4s[0]) + ".json", str(m3) + ".json")
    (q / "edit" / "split.json").write_text(json.dumps({"costura_y": 960, "fundido": 100, "planos": [
        {"t0": 0.0, "t1": 2.8, "modo": "split", "orden": "clip_arriba", "clip": m3.as_posix(), "in": 0}]}), encoding="utf-8")
    (q / "edit" / "split_modos.json").write_text(json.dumps([{"t0": 0.0, "t1": 2.8, "modo": "split", "clip": m3.name}]),
                                                 encoding="utf-8")
    rc, s = gate(T, "ad3")          # 17-11: 0-2,8 s cruza el punto de «p7.» (1,95) → rojo (antes: tope 2,2 s / estirado 2,6 s)
    chk("(7b) un plano de onda de 2,8 s en split → ROJO (la onda no está exenta)", rc == 1 and "!! ad3" in s, s)
    chk("(8) broll_reuso_founder: «-onda-oN» no es clip del banco; «redonda-o1» sí",
        not BRF.es_broll("ad2/broll/hxx-ad2-onda-o3.mp4") and BRF.es_broll("oido/redonda-o1.mp4"))
except SystemExit:
    pass
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print(f"{'OK' if not fallas else 'FALLAN ' + str(len(fallas))} test_onda_placa")
sys.exit(1 if fallas else 0)
