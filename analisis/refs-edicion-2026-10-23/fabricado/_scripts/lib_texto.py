"""Librería compartida del grupo TEXTO (refs-fabricar 23-10). Sólo PIL/numpy + ffmpeg. No toca scripts/ ni el motor."""
import subprocess, numpy as np, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
D = "C:/Users/user/Downloads/"
GF = "C:/Users/user/Downloads/EdicionClaude/fonts-tools/gfonts/"
POP_B = GF + "Poppins/Poppins-Bold.ttf"
POP_R = GF + "Poppins/Poppins-Regular.ttf"
ACENTO = (168, 230, 240)  # celeste de la ref v04 (único acento por muestra)
BLANCO = (255, 255, 255)

_fc = {}


def font(size, path=POP_B):
    k = (size, path)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(path, size)
    return _fc[k]


def ease_out(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def ease_back(x, s=1.9):
    x = min(max(x, 0.0), 1.0)
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2


def read_frames(src, t0, dur):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t0}", "-t", f"{dur}", "-i", src, "-vf",
           f"scale={W}:{H}:flags=lanczos,fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, creationflags=0x08000000)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.wait()


def write_video(frames, out, src, t0, dur, fade_out=0.0):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    af = f"afade=t=out:st={dur - fade_out:.3f}:d={fade_out:.3f}" if fade_out else "anull"
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-ss", f"{t0}", "-t", f"{dur}", "-i", src, "-map", "0:v", "-map", "1:a:0", "-af", af,
           "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", str(FPS),
           "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, creationflags=0x08000000)
    for f in frames:
        p.stdin.write(np.ascontiguousarray(f).tobytes())
    p.stdin.close()
    p.wait()


def comp(frame, layer, x=0, y=0):
    """pega layer RGBA (PIL) sobre frame np (rgb) en x,y; devuelve np."""
    im = Image.fromarray(frame).convert("RGBA")
    big = Image.new("RGBA", im.size, (0, 0, 0, 0))
    big.paste(layer, (int(x), int(y)))
    return np.asarray(Image.alpha_composite(im, big).convert("RGB"))


def run_w(run):
    t, f, _ = run
    return f.getlength(t)


def line_w(line):
    return sum(run_w(r) for r in line)


def render_lines(lines, lh, visible=None, cursor=False, shadow=True, align="center", pad=40, cursor_color=None,
                 baseline_size=None):
    """lines = [[(texto, fuente, color), ...], ...]. visible = caracteres visibles en total (None = todo).
    El layout usa el texto COMPLETO (no se corre mientras se tipea). Devuelve RGBA con sombra suave."""
    maxw = max(line_w(l) for l in lines)
    asc = max(r[1].getmetrics()[0] for l in lines for r in l)
    desc = max(r[1].getmetrics()[1] for l in lines for r in l)
    hh = int(lh * (len(lines) - 1) + asc + desc + 2 * pad)
    ww = int(maxw + 2 * pad)
    base = Image.new("RGBA", (ww, hh), (0, 0, 0, 0))
    txt = Image.new("RGBA", (ww, hh), (0, 0, 0, 0))
    d = ImageDraw.Draw(txt)
    left = visible
    cur_xy = None
    for li, l in enumerate(lines):
        lw = line_w(l)
        x = pad + ((maxw - lw) / 2 if align == "center" else 0)
        by = pad + asc + li * lh
        for t, f, c in l:
            if left is not None:
                if left <= 0:
                    cur_xy = cur_xy or (x, by, f)
                    break
                show = t[:left]
                left -= len(t)
            else:
                show = t
            d.text((x, by), show, font=f, fill=c + (255,), anchor="ls")
            x += f.getlength(show)
            cur_xy = (x, by, f)
            if left is not None and left < 0:
                break
        if left is not None and left <= 0 and li < len(lines) - 1:
            # ya no quedan letras: el resto de las líneas no se dibuja
            break
    if cursor and cur_xy:
        x, by, f = cur_xy
        h = f.getmetrics()[0]
        d.rectangle([x + 4, by - h * 0.88, x + 4 + max(3, f.size // 16), by + 4], fill=(cursor_color or BLANCO) + (255,))
    if shadow:
        a = txt.split()[3]
        sh = Image.new("RGBA", (ww, hh), (0, 0, 0, 0))
        sh.putalpha(a.point(lambda v: int(v * 0.75)))
        sh = sh.filter(ImageFilter.GaussianBlur(7))
        sh2 = Image.new("RGBA", (ww, hh), (0, 0, 0, 0))
        sh2.paste(sh, (0, 5))
        base = Image.alpha_composite(base, sh2)
    return Image.alpha_composite(base, txt)


def fit_size(texts, maxw=784, start=66, minimo=44, path=POP_B):
    s = start
    while s > minimo and max(font(s, path).getlength(t) for t in texts) > maxw:
        s -= 2
    return s


def contact(video, out, fps=4, cols=4, rows=3, w=270):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vf", f"fps={fps},scale={w}:-1,tile={cols}x{rows}", "-frames:v", "1", out],
                   creationflags=0x08000000)
