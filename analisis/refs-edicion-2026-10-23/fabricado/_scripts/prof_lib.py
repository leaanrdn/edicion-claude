"""Libreria del grupo PROFUNDIDAD (refs-fabricar 23-10): lectura/escritura de cuadros por pipe de ffmpeg,
texto con sombra, composicion por capas (fondo -> texto -> persona recortada), curvas.
Usar con .venv-voz/Scripts/python.exe.  NO toca scripts/ ni el motor."""
import subprocess, json, math, os
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
GF = 'C:/Users/user/Downloads/EdicionClaude/fonts-tools/gfonts/'
DL = 'C:/Users/user/Downloads/'


# ---------- curvas ----------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def out_cubic(t):
    t = clamp(t)
    return 1 - (1 - t) ** 3


def out_back(t, s=1.4):
    t = clamp(t)
    c3 = s + 1
    return 1 + c3 * (t - 1) ** 3 + s * (t - 1) ** 2


def smooth(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


# ---------- video por pipe ----------
def read_frames(src, t0, dur, gray=False):
    """Generador de cuadros 1080x1920 (rgb24 o gray) a 30 fps desde t0, dur segundos."""
    pf = 'gray' if gray else 'rgb24'
    ch = 1 if gray else 3
    cmd = ['ffmpeg', '-v', 'error', '-ss', f'{t0:.4f}', '-t', f'{dur:.4f}', '-i', src,
           '-vf', f'fps={FPS},scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', pf, '-']
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, creationflags=0x08000000)
    n = W * H * ch
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        a = np.frombuffer(b, np.uint8)
        yield a.reshape(H, W) if gray else a.reshape(H, W, 3)
    p.wait()


class Writer:
    def __init__(self, out, audio_src, t0, dur, crf=16):
        os.makedirs(os.path.dirname(out), exist_ok=True)
        cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
               '-r', str(FPS), '-i', '-', '-ss', f'{t0:.4f}', '-t', f'{dur:.4f}', '-i', audio_src,
               '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', str(crf),
               '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '160k', '-shortest', out]
        self.p = subprocess.Popen(cmd, stdin=subprocess.PIPE, creationflags=0x08000000)

    def write(self, fr):
        self.p.stdin.write(np.ascontiguousarray(fr, dtype=np.uint8).tobytes())

    def close(self):
        self.p.stdin.close()
        self.p.wait()


def cortar(src, t0, dur, out, audio=True):
    """Corta un tramo con ffmpeg (para recortar SOLO ese tramo)."""
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{t0:.4f}', '-t', f'{dur:.4f}', '-i', src,
           '-vf', f'fps={FPS},scale={W}:{H}', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast',
           '-pix_fmt', 'yuv420p']
    cmd += ['-c:a', 'aac'] if audio else ['-an']
    subprocess.run(cmd + [out], check=True, creationflags=0x08000000)


# ---------- texto ----------
def font(path, size, wght=None):
    f = ImageFont.truetype(path, size)
    if wght is not None:
        try:
            f.set_variation_by_axes([wght] if 'Inter' not in path else [14, wght])
        except Exception:
            pass
    return f


def text_layer(txt, fnt, cx, cy, color=(255, 255, 255), shadow=(18, 0.55, 6), stroke=0, spacing=0, w=W, h=H, anchor='mm'):
    """Capa RGBA float32 (h,w,4; premultiplicada NO) con el texto centrado en (cx,cy) y sombra suave.
    shadow=(blur px, alfa, desplazamiento y). Devuelve (color_rgb float, alfa float) separados."""
    lay = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(lay)
    d.text((cx, cy), txt, font=fnt, fill=255, anchor=anchor, stroke_width=stroke)
    a = np.asarray(lay, np.float32) / 255.0
    sh = None
    if shadow:
        bl, al, dy = shadow
        M = np.float32([[1, 0, 0], [0, 1, dy]])
        s = cv2.warpAffine(a, M, (w, h))
        s = cv2.GaussianBlur(s, (0, 0), bl / 2.0) * al
        sh = s
    return a, sh


def scale_about(arr, sc, px, py):
    if abs(sc - 1) < 1e-4:
        return arr
    M = np.float32([[sc, 0, px * (1 - sc)], [0, sc, py * (1 - sc)]])
    return cv2.warpAffine(arr, M, (arr.shape[1], arr.shape[0]), flags=cv2.INTER_LINEAR)


def paint(base, a, sh, color, k=1.0, sc=1.0, px=W / 2, py=H / 2):
    """Pinta (sombra + texto) sobre base float32 (h,w,3). k = opacidad global."""
    if sc != 1.0:
        a = scale_about(a, sc, px, py)
        if sh is not None:
            sh = scale_about(sh, sc, px, py)
    if sh is not None:
        base *= (1 - (sh * k))[..., None]
    ak = (a * k)[..., None]
    base[:] = base * (1 - ak) + np.float32(color) * ak
    return base


# ---------- sub de la casa (simple, blanco, pegado bajo el mentón) ----------
def sub_font():
    return ImageFont.truetype(GF + 'Poppins/Poppins-Bold.ttf', 66)


def sub_cache(subs, y=880):
    f = sub_font()
    out = []
    for txt, t0, t1 in subs:
        a, sh = text_layer(txt, f, W / 2, y, shadow=(14, 0.7, 4))
        out.append((t0, t1, a, sh))
    return out


def paint_sub(base, subs, t):
    for t0, t1, a, sh in subs:
        if t0 <= t < t1:
            paint(base, a, sh, (255, 255, 255))
            return True
    return False


def comp_person(txt_base, orig, m):
    """persona recortada delante: out = txt_base*(1-m)+orig*m (m 0-1 float, h,w)."""
    mm = (m)[..., None]
    return txt_base * (1 - mm) + orig * mm


def hoja(video, out_png, fps=4, cols=4, rows=3):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-vf',
                    f'fps={fps},scale=270:-1,tile={cols}x{rows}', '-frames:v', '1', out_png],
                   check=True, creationflags=0x08000000)
