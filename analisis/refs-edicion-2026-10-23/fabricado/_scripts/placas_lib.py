"""Libreria compartida del grupo PLACAS (refs-fabricar 23-10). Correr con .venv-voz\\Scripts\\python.exe.
- tracking de cara (Haar, cv2) con suavizado -> caja de cabeza (pelo+cara+mentón)
- render cuadro a cuadro (RGBA PIL sobre el cuadro) + ffmpeg con el audio del tramo
- easing, tarjetas redondeadas con sombra suave, texto con sombra, sub estándar blanco
"""
import os, math, subprocess, json
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
ROOT = "C:/Users/user/Downloads/EdicionClaude/"
GF = ROOT + "fonts-tools/gfonts/"
POP_B = GF + "Poppins/Poppins-Bold.ttf"
POP_R = GF + "Poppins/Poppins-Regular.ttf"
FFMPEG = "ffmpeg"


def font(path, px):
    return ImageFont.truetype(path, px)


FONTS = ROOT + "fonts/"
MONT = GF + "Montserrat/Montserrat_wght.ttf"
INTER = GF + "Inter/Inter_opsz_wght.ttf"
POP_SB = FONTS + "Poppins/Poppins-SemiBold.ttf"


def vfont(path, px, wght):
    """Fuente variable (Montserrat/Inter) en un peso dado."""
    f = ImageFont.truetype(path, px)
    axes = f.get_variation_axes()
    f.set_variation_by_axes([wght] if len(axes) == 1 else [min(32, max(14, px * 0.3)), wght])
    return f


def fit_px(make, txt, ancho_px, lo=20, hi=300):
    """Tamaño de letra tal que el texto mida ancho_px (medido sobre la ref)."""
    for _ in range(14):
        mid = (lo + hi) / 2
        if make(int(round(mid))).getlength(txt) > ancho_px:
            hi = mid
        else:
            lo = mid
    return int(round((lo + hi) / 2))


def texto_track(layer, xy, txt, fnt, fill, track=0.0, anchor="m", sombra=(6, 150, 4)):
    """Texto centrado con interletra (track en px) y sombreado suave. anchor 'm' = centrado en x, y = línea media."""
    ws = [fnt.getlength(c) + track for c in txt]
    total = sum(ws) - track
    x = xy[0] - total / 2
    blur, alpha, dy = sombra
    sh = Image.new("L", layer.size, 0)
    d = ImageDraw.Draw(sh)
    xx = x
    for c, w in zip(txt, ws):
        d.text((xx, xy[1] + dy), c, font=fnt, fill=255, anchor="lm")
        xx += w
    if blur:
        sh = sh.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: min(255, v * alpha // 160))
        s = Image.new("RGBA", layer.size, (0, 0, 0, 0))
        s.putalpha(sh)
        layer.alpha_composite(s)
    d = ImageDraw.Draw(layer)
    xx = x
    for c, w in zip(txt, ws):
        d.text((xx, xy[1]), c, font=fnt, fill=fill, anchor="lm")
        xx += w
    return total


# ---------- easing ----------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_in_out(x):
    x = clamp(x)
    return 3 * x * x - 2 * x ** 3


def back_out(x, s=1.9):
    x = clamp(x)
    c = x - 1
    return 1 + (s + 1) * c ** 3 + s * c ** 2


# ---------- video in ----------
def leer_tramo(src, t0, t1):
    cap = cv2.VideoCapture(src)
    cap.set(cv2.CAP_PROP_POS_MSEC, t0 * 1000)
    n = int(round((t1 - t0) * FPS))
    fr = []
    for _ in range(n):
        ok, f = cap.read()
        if not ok:
            break
        fr.append(f)
    cap.release()
    return fr


def tracking_cara(frames):
    """Devuelve lista de cajas de CABEZA (x0,y0,x1,y1) por cuadro, suavizada.
    Haar frontal sobre 1/2 escala; la caja de cara se extiende hacia arriba (pelo) y abajo (mentón/cuello)."""
    casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    pts = []
    for f in frames:
        g = cv2.cvtColor(cv2.resize(f, (W // 2, H // 2)), cv2.COLOR_BGR2GRAY)
        r = casc.detectMultiScale(g, 1.1, 6, minSize=(120, 120))
        if len(r):
            x, y, w, h = max(r, key=lambda b: b[2] * b[3])
            pts.append([x * 2, y * 2, (x + w) * 2, (y + h) * 2])
        else:
            pts.append(None)
    # rellenar huecos por interpolación
    idx = [i for i, p in enumerate(pts) if p is not None]
    if not idx:
        raise RuntimeError("sin cara detectada")
    arr = np.array([pts[i] for i in idx], float)
    out = np.zeros((len(pts), 4))
    for k in range(4):
        out[:, k] = np.interp(range(len(pts)), idx, arr[:, k])
    # suavizado (media móvil 7)
    ker = np.ones(7) / 7
    sm = np.stack([np.convolve(np.pad(out[:, k], 3, mode="edge"), ker, mode="valid") for k in range(4)], 1)
    cajas = []
    for x0, y0, x1, y1 in sm:
        h = y1 - y0
        cajas.append((x0 - 0.1 * (x1 - x0), y0 - 0.45 * h, x1 + 0.1 * (x1 - x0), y1 + 0.15 * h))  # pelo arriba, mentón abajo
    return cajas


# ---------- dibujo ----------
def sombra_layer(size, draw_fn, blur=14, alpha=110, offset=(0, 8)):
    """Capa de sombra: draw_fn(ImageDraw) dibuja la silueta en blanco sobre L."""
    m = Image.new("L", size, 0)
    draw_fn(ImageDraw.Draw(m))
    m = m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * alpha // 255)
    lay = Image.new("RGBA", size, (0, 0, 0, 0))
    lay.putalpha(m)
    return lay


def card_img(w, h, fill=(255, 255, 255, 245), radius=34, sombra=True):
    """Tarjeta redondeada con sombra suave, devuelta como RGBA con margen de sombra (pad)."""
    pad = 40
    im = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    if sombra:
        sh = Image.new("L", im.size, 0)
        ImageDraw.Draw(sh).rounded_rectangle((pad, pad + 10, pad + w, pad + h + 10), radius, fill=255)
        sh = sh.filter(ImageFilter.GaussianBlur(16)).point(lambda v: v * 95 // 255)
        s = Image.new("RGBA", im.size, (0, 0, 0, 0))
        s.putalpha(sh)
        im = Image.alpha_composite(im, s)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((pad, pad, pad + w, pad + h), radius, fill=fill)
    return im, pad


def texto_sombra(layer, xy, txt, fnt, fill=(255, 255, 255, 255), anchor="mm", blur=6, alpha=170, dy=4):
    """Texto con sombreado suave (sin caja ni borde) sobre layer RGBA."""
    sh = Image.new("L", layer.size, 0)
    ImageDraw.Draw(sh).text((xy[0], xy[1] + dy), txt, font=fnt, fill=255, anchor=anchor)
    sh = sh.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: min(255, v * alpha // 160))
    s = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    s.putalpha(sh)
    layer.alpha_composite(s)
    ImageDraw.Draw(layer).text(xy, txt, font=fnt, fill=fill, anchor=anchor)


def pegar(layer, im, cx, cy, escala=1.0, alpha=1.0, rot=0.0):
    """Pega im (RGBA) centrada en (cx,cy) con escala/alpha/rotación sobre layer."""
    if escala <= 0 or alpha <= 0:
        return
    if escala != 1.0:
        im = im.resize((max(1, int(im.width * escala)), max(1, int(im.height * escala))), Image.LANCZOS)
    if rot:
        im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1.0:
        a = im.getchannel("A").point(lambda v: int(v * alpha))
        im = im.copy()
        im.putalpha(a)
    layer.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


# ---------- sub estándar blanco ----------
SUB_PX = 66


def bloques_sub(words, gmax=3):
    """words = [(txt,s,e)] -> bloques de ≤gmax palabras [(txt,t0,t1)] (corta en cada pausa >0.25 s)."""
    out, cur = [], []
    for w in words:
        if cur and (len(cur) >= gmax or w[1] - cur[-1][2] > 0.25):
            out.append(cur)
            cur = []
        cur.append(w)
    if cur:
        out.append(cur)
    return [(" ".join(x[0] for x in b), b[0][1], b[-1][2]) for b in out]


def dibujar_sub(layer, bloque_txt, cx, y_top, t_en, t_total=0.0, fade=0.13, px=SUB_PX):
    """Sub blanco Poppins Bold con sombreado; entra con blur/desvanecido+subida corta (REVELA)."""
    f = font(POP_B, px)
    a = ease_out(t_en / fade)
    sub = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    texto_sombra(sub, (cx, y_top + px // 2), bloque_txt, f, anchor="mm")
    if a < 1:
        sub = sub.filter(ImageFilter.GaussianBlur((1 - a) * 6))
        al = sub.getchannel("A").point(lambda v: int(v * a))
        sub.putalpha(al)
        sub = ImageChops_offset(sub, 0, int((1 - a) * 14))
    layer.alpha_composite(sub)


def ImageChops_offset(im, dx, dy):
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.paste(im, (dx, dy))
    return out


# ---------- salida ----------
def exportar(frames_rgb_gen, n, src, t0, t1, out, extra_ff=None):
    """frames_rgb_gen: iterable de np.uint8 HxWx3 (BGR). Escribe mp4 1080x1920 30fps + audio del tramo."""
    tmp = out + ".silent.mp4"
    p = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", tmp],
                         stdin=subprocess.PIPE)
    k = 0
    for fr in frames_rgb_gen:
        p.stdin.write(np.ascontiguousarray(fr).tobytes())
        k += 1
    p.stdin.close()
    p.wait()
    dur = k / FPS
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", tmp, "-ss", f"{t0:.3f}", "-t", f"{dur:.3f}", "-i", src, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-af", "apad", "-c:a", "aac", "-b:a", "160k", "-t", f"{dur:.3f}", out], check=True)
    os.remove(tmp)
    return dur


def compuesto(frame_bgr, layer):
    base = Image.fromarray(cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)).convert("RGBA")
    base.alpha_composite(layer)
    return cv2.cvtColor(np.array(base.convert("RGB")), cv2.COLOR_RGB2BGR)


def palabras(json_path, t0, t1):
    d = json.load(open(json_path, encoding="utf8"))
    out = []
    for w in d["words"]:
        txt = w.get("word") or w.get("text")
        if t0 - 0.05 <= w["start"] and w["end"] <= t1 + 0.05:
            out.append((txt, w["start"] - t0, w["end"] - t0))
    return out
