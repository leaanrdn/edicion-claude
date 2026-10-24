"""g3 (23-10): herramientas de revision cuadro a cuadro.
  tira  <video> <t0> <t1> <fps> <out_prefix> [cols=4] [rows=3] [w=270]
  diff  <video> <t0> <t1>   -> por cuadro 30fps: diff medio vs anterior + ORB (escala, dx, dy) del fondo
  crop  <video> <t> <x0> <y0> <x1> <y1> <out> [escala]   (coords del video, cuadro completo)
"""
import sys, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont


def probe(v):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", v], capture_output=True, text=True).stdout.strip().split(",")
    return int(o[0]), int(o[1])


def frames(v, t0, t1, fps, w=None):
    W, H = probe(v)
    sw, sh = (W, H) if w is None else (w, int(round(H * w / W / 2)) * 2)
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t0:.4f}", "-t", f"{t1 - t0:.4f}", "-i", v, "-vf", f"fps={fps},scale={sw}:{sh}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    n = len(raw) // (sw * sh * 3)
    a = np.frombuffer(raw[:n * sw * sh * 3], np.uint8).reshape(n, sh, sw, 3)
    return a, sw, sh


def tira(v, t0, t1, fps, pref, cols=4, rows=3, w=270):
    a, sw, sh = frames(v, t0, t1, fps, w)
    per = cols * rows
    font = ImageFont.truetype("arial.ttf", 18)
    for s in range(0, len(a), per):
        sheet = Image.new("RGB", (cols * sw, rows * sh), (0, 0, 0))
        d = ImageDraw.Draw(sheet)
        for k in range(per):
            i = s + k
            if i >= len(a):
                break
            x, y = (k % cols) * sw, (k // cols) * sh
            sheet.paste(Image.fromarray(a[i]), (x, y))
            d.rectangle([x, y, x + 78, y + 22], fill=(0, 0, 0))
            d.text((x + 3, y + 1), f"{t0 + i / fps:.3f}", fill=(255, 255, 0), font=font)
        sheet.save(f"{pref}_{s // per:02d}.jpg", quality=88)
    print(len(a), "cuadros ->", (len(a) + per - 1) // per, "hojas")


def diff(v, t0, t1):
    a, sw, sh = frames(v, t0, t1, 30, 360)
    g = [cv2.cvtColor(x, cv2.COLOR_RGB2GRAY) for x in a]
    orb = cv2.ORB_create(1500)
    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    for i in range(1, len(g)):
        d = np.abs(g[i].astype(int) - g[i - 1].astype(int)).mean()
        k1, d1 = orb.detectAndCompute(g[i - 1], None)
        k2, d2 = orb.detectAndCompute(g[i], None)
        s = dx = dy = None
        n = 0
        if d1 is not None and d2 is not None and len(k1) > 10 and len(k2) > 10:
            m = bf.match(d1, d2)
            if len(m) > 10:
                p1 = np.float32([k1[x.queryIdx].pt for x in m])
                p2 = np.float32([k2[x.trainIdx].pt for x in m])
                M, inl = cv2.estimateAffinePartial2D(p1, p2, method=cv2.RANSAC, ransacReprojThreshold=2)
                if M is not None:
                    s = np.hypot(M[0, 0], M[1, 0]); dx = M[0, 2]; dy = M[1, 2]; n = int(inl.sum())
        r = lambda z, k: None if z is None else round(float(z), k)
        print(f"{t0 + i / 30:7.3f} diff {d:5.2f} escala {r(s, 4)} dx {r(dx, 1)} dy {r(dy, 1)} n{n}")


def crop(v, t, x0, y0, x1, y1, out, esc=1):
    a, sw, sh = frames(v, t, t + 0.04, 30, None)
    im = Image.fromarray(a[0]).crop((x0, y0, x1, y1))
    if esc != 1:
        im = im.resize((int(im.width * esc), int(im.height * esc)), Image.LANCZOS)
    im.save(out)
    print(out, im.size)


def cropstrip(v, t0, t1, x0, y0, x1, y1, fps, cols, out, esc=1.0):
    """recorte (coords del lienzo 1080x1920) de cada cuadro a `fps`, en rejilla con tiempo."""
    a, sw, sh = frames(v, t0, t1, fps, 1080)
    font = ImageFont.truetype("arial.ttf", 14)
    cw, ch = int((x1 - x0) * esc), int((y1 - y0) * esc)
    rows = (len(a) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cw, rows * ch), (0, 0, 0))
    d = ImageDraw.Draw(sheet)
    for i in range(len(a)):
        im = Image.fromarray(a[i]).crop((x0, y0, x1, y1)).resize((cw, ch), Image.LANCZOS)
        x, y = (i % cols) * cw, (i // cols) * ch
        sheet.paste(im, (x, y))
        d.rectangle([x, y, x + 60, y + 16], fill=(0, 0, 0))
        d.text((x + 2, y), f"{t0 + i / fps:.3f}", fill=(255, 255, 0), font=font)
    sheet.save(out, quality=90)
    print(out, sheet.size, len(a), "cuadros")


def parche(v, t0, t1, x0, y0, x1, y1, paso=0.1):
    a, sw, sh = frames(v, t0, t1, 1 / paso, 1080)
    for i in range(len(a)):
        m = a[i][y0:y1, x0:x1].reshape(-1, 3).mean(0)
        print(f"{t0 + i * paso:7.3f}", [round(float(x), 1) for x in m])


if __name__ == "__main__":
    c = sys.argv[1]
    A = sys.argv[2:]
    if c == "tira":
        tira(A[0], float(A[1]), float(A[2]), float(A[3]), A[4], *[int(x) for x in A[5:]])
    elif c == "diff":
        diff(A[0], float(A[1]), float(A[2]))
    elif c == "cropstrip":
        cropstrip(A[0], float(A[1]), float(A[2]), *[int(x) for x in A[3:7]], float(A[7]), int(A[8]), A[9], *([float(A[10])] if len(A) > 10 else []))
    elif c == "parche":
        parche(A[0], float(A[1]), float(A[2]), *[int(x) for x in A[3:7]])
    elif c == "crop":
        crop(A[0], float(A[1]), *[int(x) for x in A[2:6]], A[6], *([float(A[7])] if len(A) > 7 else []))
