"""Depuracion: lista las familias de letra y sus tracks de un OCR cacheado. Uso: python _dbg_ocr.py jjN"""
import json
import sys

sys.path.insert(0, "scripts/verificar")
import texto_en_video as T

n = sys.argv[1]
d = json.load(open(f"analisis/verdad-referencias/_paso-A/_ocr/{n}.json", encoding="utf8"))
tr = T.a_tracks(T.a_bloques(d["lineas"]), 0.5)
fams = T.familias(tr)
for f in fams:
    seg = sum(t["t1"] - t["t0"] for t in f["tr"])
    ys = sorted(round(t["y"], 2) for t in f["tr"])
    print(f"fam h={f['h']:.4f} ntr={len(f['tr'])} seg={seg:.1f} y_med={ys[len(ys)//2]} ys={ys[:12]}")
    for t in sorted(f["tr"], key=lambda t: t["t0"])[:int(sys.argv[2]) if len(sys.argv) > 2 else 6]:
        print(f"    {t['t0']:.1f}-{t['t1']:.1f} n={t['n']} y={t['y']:.2f} x={t['x0']:.2f}-{t['x1']:.2f} {t['texto'][:40]}")
