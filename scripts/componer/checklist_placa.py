#!/usr/bin/env python
"""checklist_placa.py — PLACA CHECKLIST como VIDEO (la mitad de arriba de un SPLIT; H49 ad5, 26-10).
Fondo oscuro #1A1A1A, filas «☐ texto» que entran de a una (pop) y a los ~0,85 s se TILDAN (círculo verde + ✓ que se
dibuja, pop). Pillow + ffmpeg, sin audio. Se usa como `clip` de los planos de `edit/split.json` (continuo: cada plano
con su `in`).

  python scripts/componer/checklist_placa.py --out edit/_compose/checklist.mp4 --dur 10.16 \
      --items "7 activos naturales@0.08@0.93,Sin estimulantes@1.43@2.28,Consulta a tu medico@6.33@7.63" \
      [--w 1080 --h 1056 --fs 76 --fuente <ttf> --fps 30]

items = texto@t_aparece@t_tilde (segundos desde el inicio del clip). Verde = paleta Mentra #43A047 (natural).
--color HEX (27-10, H66 ad6): color del círculo del tilde. Default 43A047 (verde, igual que antes). Paleta Mentra:
  dorado C8941E (acento) · verde 43A047 (sólo natural/ginkgo) · rojo E53935 (sólo dolor). El ✓ sigue blanco.
  Una fila de texto vacío («@t@t» sin texto) dibuja sólo el casillero, centrado: `--items "@2.38@2.95" --color C8941E`.
  --color-caja HEX: borde del casillero VACÍO (default 5A5A5A gris, igual que antes; «fila dorada» → C8941E).
--h 1920 = placa de pantalla completa (fondo de croma); --h 1056 = mitad de un split (default).
--cx N|auto (28-10, H66 ad6 #70: el casillero centrado en x=540 quedaba DETRÁS del cuerpo y se corrió con ffmpeg a mano):
  N = centro x del bloque (casillero + texto). Sin --cx: centrado (540, igual que antes).
  auto = centro del LADO CON MÁS AIRE: mide la persona (rembg isnet, como espacio_insert/espacio_libre) en `--base <video
  con la persona donde va a quedar>` (croma escala 1: `edit/video_concat.mp4`; si no, el av_nosubs de una 1.ª pasada)
  entre --desde/--hasta (default 0-dur), en las FILAS del bloque (no la cabeza: la placa queda a la altura del pecho), y
  toma la banda libre más ancha con `espacio_libre.libres()` en x. Si el bloque no entra al costado → sale 2 (bajá --fs).
"""
import argparse, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

MARGEN_X = 30   # px de aire entre la persona y el bloque (el de espacio_libre)


def persona_x(base, desde, hasta, y0, y1, paso=0.25, W=1080, H=1920):
    """(x0, x1) de la persona más grande en las filas y0-y1 (px del cuadro), unión del tramo; None si no se ve."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verificar"))
    import cv2
    import numpy as np
    from rembg import new_session, remove
    from sub_vs_cabeza_pip import leer_video
    ses = new_session("isnet-general-use")
    n = max(1, int(round((hasta - desde) / paso)))
    xs0, xs1 = [], []
    for fr in leer_video(str(base), W, H, desde, paso, n):
        alfa = np.array(remove(Image.fromarray(fr).resize((W // 2, H // 2)), session=ses, only_mask=True))
        nlab, lab, st, _ = cv2.connectedComponentsWithStats((alfa > 128).astype(np.uint8))
        if nlab < 2:
            continue
        c = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
        if st[c, cv2.CC_STAT_AREA] < 15000:
            continue
        cols = np.where((lab[max(0, y0 // 2):max(1, y1 // 2)] == c).any(0))[0]
        if len(cols):
            xs0.append(int(cols.min()) * 2); xs1.append(int(cols.max()) * 2 + 1)
    return (min(xs0), max(xs1)) if xs0 else None


def cx_auto(ocupado, bloque, W=1080, margen=MARGEN_X):
    """centro x del bloque en la banda libre más ancha al costado de `ocupado` (x0, x1); None si no entra."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verificar"))
    from espacio_libre import libres
    bandas = libres([(ocupado[0] - margen, ocupado[1] + margen)], 0, W) if ocupado else [(0, W)]
    a, b = max(bandas, key=lambda ab: ab[1] - ab[0])
    if b - a < bloque + 2 * 10:          # 10 px al borde del cuadro como mínimo
        return None, (a, b)
    return (a + b) / 2, (a, b)

BG = (26, 26, 26); VERDE = (67, 160, 71); BLANCO = (255, 255, 255); GRIS = (90, 90, 90)
SS = 2


def pop(p):
    if p <= 0: return 0.0
    if p >= 1: return 1.0
    return 1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True); ap.add_argument("--dur", type=float, required=True)
    ap.add_argument("--items", required=True)
    ap.add_argument("--w", type=int, default=1080); ap.add_argument("--h", type=int, default=1056)
    ap.add_argument("--fs", type=int, default=76); ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--fuente", default="C:/Users/user/Downloads/EdicionClaude/fonts/Roboto/static/Roboto-ExtraBold.ttf")
    ap.add_argument("--color", default="43A047", help="círculo del tilde, HEX (default verde 43A047; dorado C8941E)")
    ap.add_argument("--color-caja", default="5A5A5A", help="borde del casillero vacío, HEX (default gris 5A5A5A)")
    ap.add_argument("--cx", default=None, help="centro x del bloque: N px o «auto» (lado con más aire; pide --base)")
    ap.add_argument("--base", help="con --cx auto: video con la persona donde va a quedar")
    ap.add_argument("--desde", type=float, default=0.0); ap.add_argument("--hasta", type=float, default=None)
    a = ap.parse_args()

    def _hex(v, flag):
        h = v.strip().lstrip("#")
        try:
            if len(h) != 6: raise ValueError
            return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
        except ValueError:
            sys.exit(f"!! {flag} «{v}»: va HEX de 6 (C8941E)")
    TILDE, CAJA = _hex(a.color, "--color"), _hex(a.color_caja, "--color-caja")
    items = []
    for it in a.items.split(","):
        t, ta, tt = it.rsplit("@", 2); items.append((t.strip(), float(ta), float(tt)))
    W, H, fs = a.w, a.h, a.fs
    font = ImageFont.truetype(a.fuente, fs)
    n = len(items); paso = int(fs * 3.0)
    y0 = H / 2 - paso * (n - 1) / 2
    box = int(fs * 1.35)
    anchos = [font.getlength(t) for t, _, _ in items]
    bloque = box + (40 + max(anchos) if max(anchos) > 0 else 0)   # fila vacía: el casillero solo, centrado
    x0 = (W - bloque) / 2
    if a.cx is not None and str(a.cx).lower() == "auto":
        if not a.base:
            sys.exit("!! --cx auto necesita --base <video con la persona donde va a quedar>")
        fy0, fy1 = int(y0 - box / 2 - 20), int(y0 + paso * (n - 1) + box / 2 + 20)
        per = persona_x(a.base, a.desde, a.hasta if a.hasta is not None else a.desde + a.dur, fy0, fy1, W=W, H=H)
        cx, banda = cx_auto(per, bloque, W)
        if cx is None:
            print(f"!! --cx auto: el bloque ({bloque:.0f} px) no entra al costado de la persona x{per} "
                  f"(banda libre más ancha x{banda[0]}-{banda[1]}): bajá --fs o pasá --cx N")
            return 2
        x0 = cx - bloque / 2
        print(f"--cx auto: persona x{per} en y{fy0}-{fy1} → banda libre x{banda[0]}-{banda[1]} → centro x={cx:.0f}")
    elif a.cx is not None:
        x0 = float(a.cx) - bloque / 2
    nf = int(round(a.dur * a.fps))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(a.fps), "-i", "-", "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16",
                           "-r", str(a.fps), a.out], stdin=subprocess.PIPE)
    for f in range(nf):
        t = f / a.fps
        im = Image.new("RGB", (W, H), BG)
        for i, (txt, ta, tt) in enumerate(items):
            if t < ta: continue
            k = pop((t - ta) / 0.25)
            cy = y0 + paso * i
            # capa de la fila a SS× y escalada por k (pop)
            lw, lh = int(bloque + 60), int(box + 40)
            L = Image.new("RGBA", (lw * SS, lh * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
            bx, by = 30 * SS, 20 * SS; b = box * SS
            tild = t >= tt
            if tild:
                kt = pop((t - tt) / 0.22)
                r = b / 2 * (0.6 + 0.4 * min(1.0, kt))
                cx, cyy = bx + b / 2, by + b / 2
                d.ellipse([cx - r, cyy - r, cx + r, cyy + r], fill=TILDE + (255,))
                pr = min(1.0, (t - tt) / 0.18)
                p1 = (bx + b * 0.26, by + b * 0.52); p2 = (bx + b * 0.43, by + b * 0.70); p3 = (bx + b * 0.76, by + b * 0.32)
                if pr < 0.5:
                    q = pr / 0.5; pts = [p1, (p1[0] + (p2[0] - p1[0]) * q, p1[1] + (p2[1] - p1[1]) * q)]
                else:
                    q = (pr - 0.5) / 0.5; pts = [p1, p2, (p2[0] + (p3[0] - p2[0]) * q, p2[1] + (p3[1] - p2[1]) * q)]
                d.line(pts, fill=BLANCO + (255,), width=int(b * 0.12), joint="curve")
            else:
                d.rounded_rectangle([bx, by, bx + b, by + b], radius=int(b * 0.22), outline=CAJA + (255,), width=int(b * 0.06))
            tf = ImageFont.truetype(a.fuente, fs * SS)
            d.text((bx + b + 40 * SS, by + b / 2), txt, font=tf, fill=BLANCO + (255,), anchor="lm")
            L = L.resize((int(lw * k) or 1, int(lh * k) or 1), Image.LANCZOS) if k != 1 else L.resize((lw, lh), Image.LANCZOS)
            im.paste(L, (int(x0 - 30 + (lw - L.width) / 2), int(cy - lh / 2 + (lh - L.height) / 2)), L)
        ff.stdin.write(im.tobytes())
    ff.stdin.close(); ff.wait()
    print(f"OK {a.out} {nf} cuadros {W}x{H}")


if __name__ == "__main__":
    sys.exit(main())
