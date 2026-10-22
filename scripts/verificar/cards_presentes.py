# -*- coding: utf-8 -*-
"""cards_presentes.py — GATE del cierre, NO declarable (15-10, H35 ad2: el re-render por fx borró la card del comentario
REAL que la persona lee en voz alta y ningún gate lo vio).

    python scripts/verificar/cards_presentes.py <tanda> <adN> [--video <mp4>] [--umbral 0.60]
    (rc 0 = todas las cards de <adN>/cards/cards.json están en el entregable · rc 1 = ROJO · sin cards.json = rc 0 «no aplica»)

Para cada card: toma 3 cuadros DENTRO de [t0, t1] (25 %, 50 %, 75 % de la ventana, recortada a la duración del video), recorta
la caja (x, y, ancho, alto escalado) y la compara con la imagen de la card escalada (correlación de Pearson sobre gris, sin
las esquinas redondeadas). El PEOR de los 3 cuadros debe llegar al umbral. Entregable = el mismo que usa el cierre
(`editar.entregable`), o `--video`.
Calibración (H35): sin card (ad2 v3) ≈ -0,03..0,03 · con card ≈ 1,00 (ad4, ad1 B) y 0,67-0,74 si la persona tapa parte
(ad1 C) → umbral 0,45. Specs con `t_detras` (cards_detras): la card que nace antes se mide sólo ANTES de t_detras.
"""
import json
import subprocess
import sys
from io import BytesIO
from pathlib import Path

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
DL = Path.home() / "Downloads"
EDIC = Path(__file__).resolve().parents[2]


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def _tanda(t):
    p = Path(t)
    return p if p.is_absolute() else (DL / t if (DL / t).exists() else _dlx(t))


def _dur(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def _frame(v, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(v), "-frames:v", "1", "-f", "image2pipe",
                        "-vcodec", "png", "-"], capture_output=True)
    return Image.open(BytesIO(r.stdout)).convert("L")


def _corr(a, b):
    a = a.astype(np.float64).ravel()
    b = b.astype(np.float64).ravel()
    a -= a.mean()
    b -= b.mean()
    d = np.sqrt((a * a).sum() * (b * b).sum())
    return float((a * b).sum() / d) if d > 1e-9 else 0.0


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    um = float(sys.argv[sys.argv.index("--umbral") + 1]) if "--umbral" in sys.argv else 0.45
    tanda, pieza = _tanda(a[0]), a[1]
    spec = tanda / pieza / "cards" / "cards.json"
    if not spec.exists():
        print(f"cards_presentes: {pieza} sin cards/cards.json — no aplica")
        return 0
    if "--video" in sys.argv:
        video = Path(sys.argv[sys.argv.index("--video") + 1])
    else:
        sys.path.insert(0, str(EDIC))
        import editar
        cfg = editar.Cfg(tanda) if hasattr(editar, "Cfg") else None
        video, _, _ = editar.entregable(tanda, pieza, cfg)
        if not video.exists() and (video.parent / tanda.name / video.name).exists():
            video = video.parent / tanda.name / video.name      # ya entregado en FINAL CLAUDE/<T>/
    if not video.exists():
        print(f"ROJO cards_presentes: no existe el entregable {video}")
        return 1
    dur = _dur(video)
    S = json.loads(spec.read_text(encoding="utf-8"))
    mal = 0
    for i, c in enumerate(S["cards"], 1):
        # 20-10: la card se pega desde su versión sin fondo (comments/_sin_fondo); se compara contra ella sobre blanco
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "componer"))
        from limpiar_comentarios import cargar_card
        _rgba, _ = cargar_card(c)
        _bg = Image.new("RGBA", _rgba.size, (255, 255, 255, 255))
        im = Image.alpha_composite(_bg, _rgba).convert("L")
        W = c["ancho"]
        H = round(im.height * W / im.width)
        exp = np.asarray(im.resize((W, H), Image.LANCZOS))
        m = max(int(c.get("radio", 18)), 4)
        t0, t1 = float(c["t0"]), min(float(c.get("t1") or S.get("t_fin") or dur), dur - 0.05)
        # card «detrás» de la persona (cards_detras: spec con t_detras): desde t_detras la persona la tapa -> se mide ANTES
        if S.get("t_detras") and t0 < float(S["t_detras"]) - 0.2 and not c.get("t1"):
            t1 = min(t1, float(S["t_detras"]) - 0.05)
        pts = [t0 + (t1 - t0) * f for f in (0.25, 0.5, 0.75)]
        sc = []
        for t in pts:
            fr = _frame(video, t)
            k = fr.width / 1080.0
            box = (round(c["x"] * k), round(c["y"] * k), round((c["x"] + W) * k), round((c["y"] + H) * k))
            reg = fr.crop(box).resize((W, H), Image.LANCZOS)
            reg = np.asarray(reg)
            sc.append(_corr(reg[m:H - m, m:W - m], exp[m:H - m, m:W - m]))
        peor = min(sc)
        ok = peor >= um
        nom = Path(c["fuente"]).name
        print(f"{'OK  ' if ok else 'ROJO'} card {i} {nom} caja x{c['x']} y{c['y']} {W}x{H} t{t0:.2f}-{t1:.2f}: "
              f"corr " + " / ".join(f"{s:.2f}@{t:.1f}s" for s, t in zip(sc, pts)) + f" (umbral {um})")
        if not ok:
            mal += 1
            print(f"     la card NO está en el entregable (falta en su caja/ventana). Se aplica en el paso fx de editar.py "
                  f"(cards_escalonadas --directo): re-corré `--desde fx`.")
    if mal:
        print(f"ROJO cards_presentes: {mal} card(s) ausente(s) en {video.name} (NO declarable)")
        return 1
    print(f"OK cards_presentes: verde — {len(S['cards'])} card(s) en su caja y ventana")
    return 0


if __name__ == "__main__":
    sys.exit(main())
