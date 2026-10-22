"""Diagnostico de subs_quemados: lista TODAS las pistas OCR de un tramo y por que se descartan.

Uso: python scripts/rehook/debug_pistas.py <video> <t0> <t1> [--fps 12]
(corre con Python312: cv2 + rapidocr)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import subs_quemados as SQ  # noqa: E402

v, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
fps = float(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in sys.argv else 12
W, H, ps = SQ.ocr_pistas(v, a, b, fps)
for p in sorted(ps, key=lambda p: p["items"][0][0]):
    its = p["items"]
    mid = its[1:-1] or its
    e = SQ.estilo_it(mid[len(mid) // 2])
    dur = its[-1][0] - its[0][0] + 1 / fps
    cls = e["clase"] if e else None
    por = []
    if dur > 2.2:
        por.append("estatica")
    if len(its) < 2:
        por.append("1 cuadro")
    if not e or cls not in ("Y", "W"):
        por.append(f"color {cls}")
    if e and e["cap"] < 0.018 * H:
        por.append(f"cap {e['cap']}")
    print(f"{its[0][0]:.2f}-{its[-1][0] + 1 / fps:.2f} y={p['yc']:.0f} {p['nt'][:28]!r:32} cls={cls} cap={e['cap'] if e else None} "
          f"{'DESCARTADA: ' + ','.join(por) if por else 'ok'}")
