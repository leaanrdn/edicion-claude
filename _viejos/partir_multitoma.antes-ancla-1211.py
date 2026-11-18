# -*- coding: utf-8 -*-
"""Parte un clip que trae VARIAS tomas del mismo hablante, cortando por sus anclas «Corte».

Es la contracara en edición de [[clip-agrupa-tomas-cortas]]: si tres intervenciones cortas se
generaron en un solo clip para no gastar tres, acá se separan y cada tramo pasa a ser un take.

    cd "<carpeta del proyecto>"
    python <EdicionClaude>/partir_multitoma.py ad9 Woman_55_years_old_confused

Cada tramo sale como `<stem>__t1.mp4`, `__t2.mp4`… en la misma carpeta, cortado **antes** de su
ancla (el «Corte» no entra), y se re-transcribe para que `build.py` lo trate como un take normal.
"""
import json, re, subprocess, sys, unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(".")
HANDLE = 0.25          # aire antes de la primera palabra del tramo


def es_ancla(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", t) in ("corte", "corta")


def main(carpeta, frag):
    base = RAIZ / carpeta
    tdir = base / "edit" / "transcripts"
    cands = [p for p in tdir.glob("*.json") if p.stem.startswith(frag[:34])]
    if not cands:
        print("no encuentro el transcript de", frag); return 1
    tj = cands[0]
    src = next((p for p in base.rglob(tj.stem + ".mp4")), None)
    if not src:
        print("no encuentro el .mp4 de", tj.stem); return 1

    ws = [w for w in json.loads(tj.read_text(encoding="utf-8"))["words"]
          if w.get("text", "").strip()]
    anclas = [i for i, w in enumerate(ws) if es_ancla(w["text"])]
    if len(anclas) < 2:
        print("este clip trae una sola toma — no hay nada que partir"); return 0

    tramos, ini = [], 0
    for a in anclas:
        if a > ini:
            tramos.append((ws[ini]["start"], ws[a]["start"]))
        ini = a + 1
    if ini < len(ws):                       # cola sin ancla
        tramos.append((ws[ini]["start"], ws[-1]["end"] + 0.2))

    salidas = []
    for k, (t0, t1) in enumerate(tramos, 1):
        a = max(0.0, t0 - HANDLE)
        out = src.with_name(f"{src.stem}__t{k}.mp4")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{a:.3f}", "-to",
                        f"{max(t1 - 0.05, a + 0.4):.3f}", "-i", str(src),
                        "-c:v", "libx264", "-crf", "18", "-preset", "medium",
                        "-c:a", "aac", "-b:a", "192k", str(out)], check=True)
        salidas.append(out)
        dicho = " ".join(w["text"] for w in ws if t0 <= w["start"] < t1)
        print(f"  t{k}  {a:5.2f}-{t1 - 0.05:5.2f}  {dicho[:70]}")

    print("\nre-transcribiendo los tramos…")
    for o in salidas:
        subprocess.run([sys.executable,
                        r"C:\Users\user\.claude\skills\video-use\helpers\transcribe.py",
                        str(o), "--edit-dir", str(base / "edit"), "--language", "es",
                        "--model", "medium"], capture_output=True)
    print(f"-> {len(salidas)} tramos listos en {src.parent}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
