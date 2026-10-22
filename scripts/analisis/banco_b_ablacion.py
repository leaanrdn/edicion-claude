# -*- coding: utf-8 -*-
"""BANCO B · ablacion de `quien` (aroll/broll/placa): que aporta cada herramienta sola, sin Gemini.

    .venv-voz/Scripts/python.exe scripts/analisis/banco_b_ablacion.py

Candidatos sobre las fronteras de la VERDAD (aisla al clasificador), todos con la MISMA regla de placa (OCR del sistema):
  yolo            aroll = una sola persona grande (YOLOv8n-pose: area >= 0,2, caja hasta abajo, 1 persona)
  yolo+cara       ... y mediapipe ve la cara (>= 50 % de los cuadros)
  yolo+rembg      ... y la silueta de rembg u2net_human_seg ocupa >= 30 % del cuadro
  yolo+boca       ... y la boca acompana la voz (banco_b_habla.combo)           <- lo que cierra el aroll
Cada fila: aciertos/planos sobre quien de la verdad, y los segundos de extraccion por referencia (cache `_seg`).
Nota: split / insert / pip cuentan como broll en la verdad (README), asi que un plano con a-roll + otra cosa debe dar broll.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from banco_b_comun import CACHE, REFS, guardar, BANCO  # noqa: E402
from banco_b_quien_comp import PLACA_LINEAS, hay_persona, medir_ref  # noqa: E402


def placa(q):
    return (not hay_persona(q)) and q["txt_pers"] >= PLACA_LINEAS and q["txt_filas"] >= 3


def una_persona(q):
    return bool((q["pers_n"] or 0) <= 1.0 and (q["pers_bot"] or 0) >= 0.9 and (q["pers_area"] or 0) >= 0.2 and q["pers_frac"] >= 0.5)


CAND = {
    "yolo": lambda q: una_persona(q),
    "yolo+cara": lambda q: una_persona(q) and q["cara_frac"] >= 0.5,
    "yolo+rembg": lambda q: una_persona(q) and (q.get("alfa_area") or 0) >= 0.30,
    "yolo+boca": lambda q: una_persona(q) and q["hablando"],
}


def main():
    tot = {k: [0, 0] for k in CAND}
    fallos = {k: [] for k in CAND}
    for ref in REFS:
        pm, _ = medir_ref(ref)
        for q in pm:
            for k, f in CAND.items():
                pred = "placa" if placa(q) else ("aroll" if f(q) else "broll")
                tot[k][1] += 1
                tot[k][0] += pred == q["quien"]
                if pred != q["quien"]:
                    fallos[k].append(f"{ref[-3:]} {q['t0']:.1f}-{q['t1']:.1f} verdad={q['quien']} sis={pred} ({q['tipo_imagen']})")
    seg = {}
    for ref in REFS:
        a = json.loads((CACHE / f"{ref}_f.json").read_text(encoding="utf8"))["_seg"]
        b = json.loads((CACHE / f"{ref}_boca.json").read_text(encoding="utf8"))["_seg"]
        seg[ref] = {"yolo_3fps": a.get("yolo"), "mediapipe_3fps": a.get("mediapipe_cara"), "rembg_3fps": a.get("rembg_u2net_human_seg"),
                    "boca_20fps_total": b.get("total")}
    for k, (n, d) in tot.items():
        print(f"{k:12s} {n}/{d}  ({len(fallos[k])} fallos)")
    for k in ("yolo+boca",):
        for f in fallos[k]:
            print("   x", f)
    print("segundos por referencia:", json.dumps(seg))
    guardar(BANCO / "ablacion_quien.json", {"total": tot, "fallos": fallos, "seg": seg})


if __name__ == "__main__":
    main()
