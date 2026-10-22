# -*- coding: utf-8 -*-
"""ZOOM-OUT AGRESIVO — el efecto medido de x10.mp4, en sus TRES usos (2026-08-07):

  1) APERTURA (default): el video arranca 2,85x con blur radial y aterriza en 300 ms.
  2) TRANSICIÓN (--en t1 t2 ...): el material que arranca en cada t nace con el mismo efecto —
     sirve como transición hacia el clip siguiente (t = el corte).
  3) IMAGEN (--imagen foto.png --desde t --hasta t): un overlay entra con el efecto y se queda
     quieto hasta --hasta (medido del video del tinnitus: nace ~1,6x, aterriza en ~180 ms,
     ~72 % del ancho, apenas arriba de los subs).

Lo medido en el original (60 fps):
  · escala 2,85x -> 1,00x en 300 ms · curva s(p) = 1 + 1,85·(1-p)^2,5 (ease-out fuerte)
  · el blur radial NO es física: va KEYFRAMEADO en 3 tramos — streak total el primer ~22 %
    (rango ~0,30), meseta leíble (~0,026->0,020) y fade a cero en el último ~17 %, con la
    imagen resolviendo DE GOLPE. Ese escalón es el carácter del efecto.

No sale de ffmpeg puro: cada frame promedia N copias escaladas (cv2). Los tramos tocados se
renderizan a PNG y se re-ensamblan con el resto del clip intacto y su audio.

Uso:
  python apertura_agresiva.py in.mp4 out.mp4                          # apertura
  python apertura_agresiva.py in.mp4 out.mp4 --en 0 5.24 11.80        # apertura + 2 cortes
  python apertura_agresiva.py in.mp4 out.mp4 --imagen oreja.png --desde 1.2 --hasta 4.0
  Ajustes: --s0 2.85 --dur 0.30 --k 2.5 --muestras 14
           --blur-alto 0.30 --blur-meseta 0.026 --frac-alto 0.22 --frac-fade 0.17
           imagen: --ancho 0.72 --cx 0.5 --cy 0.44 --s0-img 1.6 --dur-img 0.18
"""
import argparse, os, subprocess, sys
from pathlib import Path
import cv2
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")


def escala(p, s0, k):
    return 1.0 + (s0 - 1.0) * (1.0 - p) ** k


def perfil_blur(p, alto, meseta, frac_alto, frac_fade):
    """rango de escala del blur radial en el instante p (0-1). Keyframes medidos, no física."""
    if p < frac_alto:
        return alto
    if p > 1.0 - frac_fade:
        return meseta * 0.77 * max(0.0, (1.0 - p) / frac_fade)
    q = (p - frac_alto) / max(1e-6, 1.0 - frac_fade - frac_alto)
    return meseta * (1.0 - 0.23 * q)


def zoom_frame(im, s):
    """la imagen vista con zoom s (agrandada y recortada al centro), mismo tamaño."""
    h, w = im.shape[:2]
    zw, zh = int(round(w * s)), int(round(h * s))
    z = cv2.resize(im, (zw, zh), interpolation=cv2.INTER_LINEAR)
    x0, y0 = (zw - w) // 2, (zh - h) // 2
    return z[y0:y0 + h, x0:x0 + w]


def frame_efecto(fr, p, a):
    """un frame del tramo de efecto: promedio de escalas alrededor de s(p)."""
    s = escala(p, a.s0, a.k)
    b = perfil_blur(p, a.blur_alto, a.blur_meseta, a.frac_alto, a.frac_fade)
    acc = np.zeros(fr.shape, np.float32)
    for si in np.linspace(s - b / 2, s + b / 2, a.muestras):
        acc += zoom_frame(fr, float(max(1.0, si))).astype(np.float32)
    return (acc / a.muestras).astype(np.uint8)


# ------------------------------------------------------------------ overlay de imagen
def cargar_imagen(ruta, ancho_px):
    im = cv2.imread(str(ruta), cv2.IMREAD_UNCHANGED)
    if im is None:
        raise SystemExit(f"no pude leer {ruta}")
    if im.shape[2] == 3:
        im = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])
    h = int(round(im.shape[0] * ancho_px / im.shape[1]))
    return cv2.resize(im, (ancho_px, h), interpolation=cv2.INTER_AREA)


def componer(fondo, img, cx, cy, s, muestras_blur, b):
    """compone la imagen (BGRA) escalada s con blur radial de rango b, centrada en (cx,cy) px."""
    H, W = fondo.shape[:2]
    acc = np.zeros((H, W, 3), np.float32)
    aac = np.zeros((H, W, 1), np.float32)
    n = max(1, muestras_blur)
    for si in np.linspace(max(0.05, s - b / 2), s + b / 2, n):
        iw, ih = int(round(img.shape[1] * si)), int(round(img.shape[0] * si))
        z = cv2.resize(img, (iw, ih), interpolation=cv2.INTER_LINEAR)
        x0, y0 = int(round(cx - iw / 2)), int(round(cy - ih / 2))
        xa, ya = max(0, x0), max(0, y0)
        xb, yb = min(W, x0 + iw), min(H, y0 + ih)
        if xb <= xa or yb <= ya:
            continue
        rec = z[ya - y0:yb - y0, xa - x0:xb - x0]
        acc[ya:yb, xa:xb] += rec[:, :, :3].astype(np.float32) * (rec[:, :, 3:4] / 255.0)
        aac[ya:yb, xa:xb] += rec[:, :, 3:4] / 255.0
    acc /= n; aac /= n
    out = fondo.astype(np.float32) * (1 - aac) + acc
    return np.clip(out, 0, 255).astype(np.uint8)


# ------------------------------------------------------------------ ensamblado
def ensamblar(inp, out, tramos, fps):
    """tramos = [(t_ini, t_fin, carpeta_png)] procesados; el resto del clip queda intacto."""
    ins, fc, refs = ["-i", str(inp)], [], []
    for i, (a, b, d) in enumerate(tramos):
        ins += ["-framerate", f"{fps}", "-i", str(d / "e%04d.png")]
    partes, cur = [], 0.0
    for i, (a, b, d) in enumerate(tramos):
        if a > cur + 1e-6:
            fc.append(f"[0:v]trim={cur:.6f}:{a:.6f},setpts=PTS-STARTPTS[p{len(partes)}]")
            partes.append(f"[p{len(partes)}]")
        fc.append(f"[{i+1}:v]setpts=PTS-STARTPTS[p{len(partes)}]")
        partes.append(f"[p{len(partes)}]")
        cur = b
    fc.append(f"[0:v]trim=start={cur:.6f},setpts=PTS-STARTPTS[p{len(partes)}]")
    partes.append(f"[p{len(partes)}]")
    fc.append("".join(partes) + f"concat=n={len(partes)}:v=1:a=0,format=yuv420p[v]")
    r = subprocess.run(["ffmpeg", "-y", *ins, "-filter_complex", ";".join(fc),
                        "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-crf", "14",
                        "-preset", "medium", "-c:a", "copy", str(out)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("ERR ensamblado:", r.stderr[-500:]); return False
    return True


def leer_tramo(inp, n0, N):
    cap = cv2.VideoCapture(str(inp))
    cap.set(cv2.CAP_PROP_POS_FRAMES, n0)
    frames = []
    for _ in range(N):
        ok, fr = cap.read()
        if not ok:
            break
        frames.append(fr)
    cap.release()
    return frames


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp"); ap.add_argument("out")
    ap.add_argument("--en", type=float, nargs="+", default=[0.0],
                    help="timestamps donde aplicar el efecto (0 = apertura)")
    ap.add_argument("--s0", type=float, default=2.85)
    ap.add_argument("--dur", type=float, default=0.30)
    ap.add_argument("--k", type=float, default=2.5)
    ap.add_argument("--muestras", type=int, default=14)
    ap.add_argument("--blur-alto", type=float, default=0.30)
    ap.add_argument("--blur-meseta", type=float, default=0.026)
    ap.add_argument("--frac-alto", type=float, default=0.22)
    ap.add_argument("--frac-fade", type=float, default=0.17)
    # modo imagen
    ap.add_argument("--imagen", type=str, default=None)
    ap.add_argument("--desde", type=float, default=None)
    ap.add_argument("--hasta", type=float, default=None)
    ap.add_argument("--ancho", type=float, default=0.72)   # fracción del ancho del cuadro
    ap.add_argument("--cx", type=float, default=0.50)      # centro de la imagen (fracción)
    ap.add_argument("--cy", type=float, default=0.44)
    ap.add_argument("--s0-img", type=float, default=1.6)   # escala inicial del overlay
    ap.add_argument("--dur-img", type=float, default=0.18) # entrada del overlay
    a = ap.parse_args()

    inp, out = Path(a.inp), Path(a.out)
    cap = cv2.VideoCapture(str(inp))
    fps = cap.get(cv2.CAP_PROP_FPS) or 60
    W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    cap.release()
    # nombre único por proceso+salida: "_zx_tmp" a secas colisiona cuando varias piezas
    # de la misma tanda escriben a la vez en el mismo out.parent (FINAL CLAUDE compartido) —
    # la limpieza final (tmp.rmdir()) de una corrida borraba la carpeta que otra corrida
    # todavía estaba usando y volaba con FileNotFoundError (visto en R65, 5 piezas en paralelo).
    tmp = out.parent / f"_zx_tmp_{os.getpid()}_{out.stem}"; tmp.mkdir(exist_ok=True)
    tramos = []

    if a.imagen:                                            # ---- modo IMAGEN
        if a.desde is None:
            raise SystemExit("--imagen necesita --desde (y opcional --hasta)")
        img = cargar_imagen(a.imagen, int(W * a.ancho))
        n0 = int(round(a.desde * fps))
        n1 = int(round((a.hasta if a.hasta is not None else a.desde + 2.0) * fps))
        n1 = min(n1, total - 1)
        Nent = max(2, int(round(a.dur_img * fps)))
        frames = leer_tramo(inp, n0, n1 - n0)
        d = tmp / "img"; d.mkdir(exist_ok=True)
        cx, cy = a.cx * W, a.cy * H
        for i, fr in enumerate(frames):
            if i < Nent:                                    # entrada con el efecto
                p = (i + 0.5) / Nent
                s = escala(p, a.s0_img, a.k)
                b = perfil_blur(p, 0.55, 0.05, a.frac_alto, a.frac_fade)
                fr2 = componer(fr, img, cx, cy, s, a.muestras, b)
            else:                                           # quieta hasta --hasta
                fr2 = componer(fr, img, cx, cy, 1.0, 1, 0.0)
            cv2.imwrite(str(d / f"e{i:04d}.png"), fr2)
        tramos.append((n0 / fps, n1 / fps, d))
        print(f"imagen: {Path(a.imagen).name} entra en {a.desde:.2f}s ({Nent} frames), queda hasta {n1/fps:.2f}s")
    else:                                                   # ---- APERTURA / TRANSICIÓN
        N = max(2, int(round(a.dur * fps)))
        for j, t in enumerate(sorted(a.en)):
            n0 = int(round(t * fps))
            frames = leer_tramo(inp, n0, N)
            if len(frames) < N:
                print(f"  t={t}: el clip no llega, salteado"); continue
            d = tmp / f"z{j}"; d.mkdir(exist_ok=True)
            for i, fr in enumerate(frames):
                cv2.imwrite(str(d / f"e{i:04d}.png"), frame_efecto(fr, (i + 0.5) / N, a))
            tramos.append((n0 / fps, (n0 + N) / fps, d))
            print(f"efecto en t={t:.2f}s ({N} frames)")

    ok = tramos and ensamblar(inp, out, tramos, fps)
    for d in tmp.glob("**/*.png"):
        d.unlink()
    for d in sorted(tmp.glob("*"), reverse=True):
        d.rmdir()
    tmp.rmdir()
    if not ok:
        return 1
    print(f"-> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
