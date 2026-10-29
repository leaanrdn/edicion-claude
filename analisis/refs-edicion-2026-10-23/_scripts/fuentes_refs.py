# -*- coding: utf-8 -*-
"""Tipografía por ESTILO de texto de cada referencia, con el modelo LOCAL de fuente_texto.py (sin Claude/Gemini).
    python fuentes_refs.py <OUT> [v01,v02]   -> <OUT>/vNN/FUENTES.md + recortes en <OUT>/vNN/fuentes/
Estilo = grupo de renglones OCR con el mismo alto (±8 px a 720) y la misma franja (±100 px). Por estilo: 2 recortes de la
palabra más ancha (repartida por caracteres dentro de la caja del renglón)."""
import sys, os, json, re, subprocess
import numpy as np, cv2

_A = list(sys.argv[1:])
_REFS = None
if "--refs" in _A:            # 29-10: --refs <refs.json> = sólo esos ids (la carpeta OUT ya la arma prep_refs)
    _i = _A.index("--refs"); _REFS = _A[_i + 1]; del _A[_i:_i + 2]
OUT = _A[0]
ONLY = _A[1].split(",") if len(_A) > 1 and _A[1] else None
if _REFS and not ONLY:
    ONLY = [r["id"] for r in json.load(open(_REFS, encoding="utf-8"))]
REPO = r"C:\Users\user\Downloads\EdicionClaude"
PYV = os.path.join(REPO, ".venv-voz", "Scripts", "python.exe")
K = 1.5


def grab(src, t, W=720, H=1280):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-f", "rawvideo",
                        "-pix_fmt", "bgr24", "-"], capture_output=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(H, W, 3) if len(p.stdout) == W * H * 3 else None


def palabra_mas_ancha(x0, y0, x1, y1, txt):
    ws = txt.split()
    if len(ws) <= 1:
        return x0, x1, txt
    n = len(txt)
    pos, best = 0, None
    for w in ws:
        i = txt.find(w, pos); pos = i + len(w)
        a = x0 + (x1 - x0) * i / n; b = x0 + (x1 - x0) * (i + len(w)) / n
        if best is None or len(w) > len(best[2]):
            best = (int(a), int(b), w)
    return best


def main():
    idx = json.load(open(os.path.join(OUT, "index.json"), encoding="utf-8"))
    crops = []  # (vid, estilo_key, path, txt, t, h, cy)
    for vid in idx:
        if ONLY and vid not in ONLY:
            continue
        d = os.path.join(OUT, vid)
        if not os.path.exists(os.path.join(d, "ocr.json")):
            continue
        O = json.load(open(os.path.join(d, "ocr.json"), encoding="utf-8"))
        # 25-10: tamaño REAL del video (H62 viene en 1080x1920; con 720x1280 fijo `grab` no devolvía ningún cuadro)
        W, H = idx[vid].get("w", 720), idx[vid].get("h", 1280)
        f = W / 720
        kk = 1080 / W
        buckets = {}
        for t, lines in O:
            for x0, y0, x1, y1, txt, sc in lines:
                core = re.sub(r"[^\w]", "", txt)
                if sc < 0.93 or y1 - y0 < 22 * f or len(core) < 4:
                    continue
                key = (round((y1 - y0) / (8 * f)), round(((y0 + y1) / 2) / (100 * f)))
                buckets.setdefault(key, []).append((t, x0, y0, x1, y1, txt))
        if not buckets:
            continue
        por_n = sorted(buckets.items(), key=lambda kv: -len(kv[1]))[:4]
        por_alto = sorted(buckets.items(), key=lambda kv: -kv[0][0])[:2]
        sel = []
        for kv in por_n + por_alto:
            if kv[0] not in [s[0] for s in sel]:
                sel.append(kv)
        fd = os.path.join(d, "fuentes"); os.makedirs(fd, exist_ok=True)
        src = os.path.join(OUT, f"{vid}.mp4")
        for key, items in sel:
            items = sorted(items, key=lambda it: -len(it[5]))
            picks, ts = [], []
            for it in items:
                if all(abs(it[0] - t) > 2 for t in ts):
                    picks.append(it); ts.append(it[0])
                if len(picks) == 2:
                    break
            for t, x0, y0, x1, y1, txt in picks:
                fr = grab(src, t, W, H)
                if fr is None:
                    continue
                a, b, w = palabra_mas_ancha(x0, y0, x1, y1, txt)
                m = max(4, int((y1 - y0) * 0.15))
                cr = fr[max(0, y0 - m):min(H, y1 + m), max(0, a - m):min(W, b + m)]
                if cr.size == 0:
                    continue
                p = os.path.join(fd, f"e{key[0]}_{key[1]}_{t:.2f}.png")
                cv2.imwrite(p, cr)
                crops.append((vid, key, p, w, t, (y1 - y0) * kk, (y0 + y1) / 2 * kk, len(items)))
    if not crops:
        print("sin recortes"); return
    args = [PYV, os.path.join(REPO, "scripts", "verificar", "fuente_texto.py")]
    for c in crops:
        args += ["--imagen", c[2]]
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="ignore", cwd=REPO)
    res = {}
    for ln in r.stdout.splitlines():
        m = re.match(r"(.+?\.png) · tal cual: (.*) · tinta: (.*)", ln)
        if m:
            top = lambda s: ", ".join(s.split(", ")[:3])
            res[os.path.normpath(m.group(1))] = (top(m.group(2)), top(m.group(3)))
    if not res:
        print(r.stdout[-1500:], r.stderr[-1500:])
    por_vid = {}
    for vid, key, p, w, t, h, cy, n in crops:
        por_vid.setdefault(vid, []).append((key, p, w, t, h, cy, n))
    for vid, rows in por_vid.items():
        L = ["## Tipografía por ESTILO de texto — RECORTES CERRADOS para mirar (Read de cada .png: son chicos)",
             "estilo = alto de renglón OCR ±12 px (lienzo 1920) + franja y ±150 px · n = renglones OCR de ese estilo en el video",
             "modelo local `fuente_texto.py` (Storia): se informa SÓLO si su lectura «tal cual» y «tinta» coinciden; con texto de color o",
             "sobre fondo movido falla (v15: todo «ZillaSlabHighlight 0,97») → la familia la decide quien MIRA el recorte."]
        fam = lambda s: s.split(",")[0].split("-")[0].split("[")[0].strip() if s and s != "?" else "?"
        for key, p, w, t, h, cy, n in rows:
            tc, ti = res.get(os.path.normpath(p), ("?", "?"))
            mod = f"modelo: {tc.split(',')[0]}" if fam(tc) == fam(ti) != "?" else "modelo: no concluyente"
            L.append(f"- alto≈{h:.0f} px · y≈{cy:.0f} · n={n} · «{w}» ({t:.2f} s) · {mod} · recorte `{p}`")
        open(os.path.join(OUT, vid, "FUENTES.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
        print(vid, "FUENTES", len(rows))


if __name__ == "__main__":
    main()
