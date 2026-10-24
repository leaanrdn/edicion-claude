"""G6 (23-10) · libreria de TARJETAS-VIDEO (mini-reels) con material real del founder. Usar con .venv-voz."""
import sys, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from prof_lib import *

FOUNDER = 'C:/Users/user/Downloads/FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1/'
INTER = GF + 'Inter/Inter_opsz_wght.ttf'
FD = 'C:/Users/user/Downloads/EdicionClaude/fonts/'
IS_REG = FD + 'InstrumentSerif/InstrumentSerif-Regular.ttf'
CW, CH = 222, 390            # tarjeta medida en la ref v08 (74x130 en hoja de 360 -> x3)
VERDE_T = (31, 64, 50)
CREMA = (243, 236, 224)


def clip_frames(src, ss, dur, w, h, crop=None):
    """cuadros RGB uint8 (n,h,w,3) a 30 fps de un tramo, con crop opcional 'iw:ih:x:y' y escala a w x h."""
    vf = (crop + ',' if crop else '') + f'fps=30,scale={w}:{h}'
    cmd = ['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-t', f'{dur:.3f}', '-i', src, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    b = subprocess.run(cmd, capture_output=True, creationflags=0x08000000).stdout
    n = len(b) // (w * h * 3)
    return np.frombuffer(b[:n * w * h * 3], np.uint8).reshape(n, h, w, 3)


def inter(sz, wght=900):
    f = ImageFont.truetype(INTER, sz)
    try:
        f.set_variation_by_axes([14, wght])
    except Exception:
        pass
    return f


def rounded_mask(w, h, r):
    m = Image.new('L', (w * 3, h * 3), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), radius=r * 3, fill=255)
    return np.asarray(m.resize((w, h), Image.LANCZOS), np.float32) / 255


MASK = rounded_mask(CW, CH, 14)
RING = MASK - cv2.erode(MASK, np.ones((3, 3), np.uint8), iterations=1)   # borde de ~1-2 px
RING = np.clip(MASK - rounded_mask(CW, CH, 14) * 0 - cv2.GaussianBlur(cv2.erode(MASK, np.ones((7, 7), np.uint8)), (0, 0), 0.6), 0, 1)


def text_c(img, txt, f, cx, cy, fill, stroke=0, stroke_fill=None, anchor='mm'):
    ImageDraw.Draw(img).text((cx, cy), txt, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=stroke_fill)


def chip(img, x, y, txt='\u25B6 0:08'):
    d = ImageDraw.Draw(img, 'RGBA')
    f = inter(15, 700)
    w = int(f.getlength(txt)) + 18
    d.rounded_rectangle((x, y, x + w, y + 26), radius=13, fill=(255, 255, 255, 235))
    d.text((x + 9, y + 13), txt, font=f, fill=(25, 25, 25), anchor='lm')


def card_rgb(video, vy, vh, bg=VERDE_T):
    """lienzo de la tarjeta (CH,CW,3 float) con fondo y el cuadro de video (vh alto) pegado en y=vy"""
    c = np.empty((CH, CW, 3), np.float32)
    c[:] = np.float32(bg)
    c[vy:vy + vh] = video.astype(np.float32)[:vh]
    return c


def finish(rgb, extra=None):
    """aplica esquinas redondeadas + borde crema; devuelve RGBA float (CH,CW,4)"""
    rgb = rgb * (1 - RING[..., None]) + np.float32(CREMA) * RING[..., None]
    return np.dstack([rgb, MASK * 255])


def place(frame, rgba, cx, cy, sc=1.0):
    """pega rgba (CH,CW,4) centrado en (cx,cy) con escala sc sobre frame float (H,W,3)"""
    w, h = int(round(CW * sc)), int(round(CH * sc))
    if w < 4 or h < 4:
        return
    r = cv2.resize(rgba, (w, h), interpolation=cv2.INTER_AREA if sc < 1 else cv2.INTER_LINEAR)
    x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xb <= xa or yb <= ya:
        return
    r = r[ya - y0:yb - y0, xa - x0:xb - x0]
    a = (r[..., 3:4] / 255.0)
    frame[ya:yb, xa:xb] = frame[ya:yb, xa:xb] * (1 - a) + r[..., :3] * a


def entrada_tarjeta(u, dx, dy, s0=0.72):
    """u = segundos desde la entrada. Devuelve (offx, offy, escala): sube desde (dx,dy) con escala s0 -> sobrepasa 1.07 -> 1.0, 5 cuadros, out-back."""
    k = out_back(u * 30 / 5.0, 2.2)
    s = s0 + (1 - s0) * k
    e = 1 - out_cubic(u * 30 / 5.0)
    return dx * e, dy * e, s
