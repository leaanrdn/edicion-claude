"""TODAS las capas medidas de un tramo de una referencia, para la ESPEC de una muestra (refs 23-10).

Leandro 23-10 (2.ª vez): las muestras se comieron capas que la ref tiene en el tramo — el zoom/reencuadre
(v13d, v10c), un 2.º eventual («NOCHE») y la animación del sub. Este script las lista desde lo ya medido
(`scratchpad/refs/vNN/{words,cuts,pose,ocr,zoom}.json`), así la ESPEC arranca de números y no de memoria.

Uso: python capas_tramo.py v10 9.2 12.8
     python capas_tramo.py v17 3.0 6.0 --base <OUT>   (29-10: carpeta de prep_refs; K = 1080 / ancho del index.json)
Sale: palabras · cortes · tamaño de la cara por muestra (ZOOM continuo o REENCUADRE en corte) · textos en pantalla.
Coordenadas en lienzo 1080x1920 (los json están en 720x1280: ×1,5).
"""
import json
import sys
from pathlib import Path

REFS = Path("C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/"
            "0e53d610-dc9a-49f9-95d9-cc99186653d0/scratchpad/refs")
K = 1.5
if "--base" in sys.argv:            # 29-10
    _i = sys.argv.index("--base"); REFS = Path(sys.argv[_i + 1]); del sys.argv[_i:_i + 2]
    _idx = REFS / "index.json"
    if _idx.exists() and len(sys.argv) > 1:
        _w = json.loads(_idx.read_text(encoding="utf-8")).get(sys.argv[1], {}).get("w")
        K = 1080 / _w if _w else K


def cargar(v, n):
    p = REFS / v / f"{n}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def ancho_cara(kp):
    for a, b in (("orejaI", "orejaD"), ("ojoI", "ojoD")):
        if a in kp and b in kp:
            return abs(kp[a][0] - kp[b][0]) * K * (1 if a.startswith("oreja") else 2.2)
    return None


def main(v, t0, t1):
    w = cargar(v, "words") or {}
    print(f"## {v} · {t0:.2f}-{t1:.2f} s\n\nHABLA:")
    print("  " + " ".join(f"{x['text']}({x['start']:.2f})" for x in w.get("words", [])
                          if t0 - 0.3 <= x["start"] <= t1 and x.get("type", "word") == "word"))

    cortes = [c[0] for c in (cargar(v, "cuts") or []) if t0 - 0.2 <= c[0] <= t1]
    print("\nCORTES:", ", ".join(f"{c:.2f}" for c in cortes) or "ninguno")

    print("\nCARA (ancho de cara px · pelo y · centro x) — cambio ≥6 % = ZOOM (sin corte) o REENCUADRE (con corte):")
    prev = None
    for t, d in cargar(v, "pose") or []:
        if not (t0 - 0.35 <= t <= t1) or not isinstance(d, dict) or not d.get("kp"):
            continue
        a = ancho_cara(d["kp"])
        if not a:
            continue
        pelo, cx = d["box"][1] * K, (d["box"][0] + d["box"][2]) / 2 * K
        marca = ""
        if prev:
            r = a / prev[1]
            if abs(r - 1) >= 0.06:
                hubo_corte = any(prev[0] < c <= t for c in cortes)
                marca = f"  ← {'REENCUADRE en corte' if hubo_corte else 'ZOOM'} ×{r:.2f}"
        print(f"  {t:6.2f}  cara {a:5.0f}  pelo {pelo:5.0f}  x {cx:5.0f}{marca}")
        prev = (t, a)

    z = [x for x in (cargar(v, "zoom") or []) if t0 <= x[0] <= t1 and abs(x[1] - 1) >= 0.03]
    if z:
        print("\nZOOM.JSON (escala entre muestras ≥3 %):", ", ".join(f"{x[0]:.2f}×{x[1]:.2f}" for x in z))

    print("\nTEXTOS EN PANTALLA (OCR ≥0,6 · aparece-desaparece · caja x0,y0-x1,y1 · alto px) — el OCR NO lee bien"
          " letra estilizada/minúscula grande (v10 «espérate» no sale): la tira manda:")
    vistos = {}
    for t, cajas in cargar(v, "ocr") or []:
        if not (t0 - 0.35 <= t <= t1):
            continue
        for c in cajas:
            x0, y0, x1, y1, txt, conf = c
            txt = txt.strip()
            if conf < 0.6 or len(txt) < 2:
                continue
            e = vistos.setdefault(txt, [t, t, (x0, y0, x1, y1)])
            e[1] = t
    for txt, (a, b, (x0, y0, x1, y1)) in sorted(vistos.items(), key=lambda kv: kv[1][0]):
        print(f"  {a:6.2f}-{b:6.2f}  «{txt}»  {x0*K:.0f},{y0*K:.0f}-{x1*K:.0f},{y1*K:.0f}  alto {(y1-y0)*K:.0f}")
    print("\n⚠ Muestreo cada 0,33 s: la APERTURA de cada texto y del sub (cuadros, curva, palabra por palabra) se mide"
          " aparte con una tira a 30 fps del tramo.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1], float(sys.argv[2]), float(sys.argv[3]))
