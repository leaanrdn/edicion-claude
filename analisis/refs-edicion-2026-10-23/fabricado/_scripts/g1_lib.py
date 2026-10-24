"""G1 (23-10): helpers sobre lib_texto para JUMP CUT real (se saca un trozo de video y de audio, en una pausa del clip)."""
import subprocess, os, numpy as np
from lib_texto import *


def frames_con_cortes(src, t0, dur, cortes):
    """cortes = [(a,b)] en tiempo FUENTE (múltiplos de 1/30). Devuelve (tiempo_fuente, frame) sin los cuadros de [a,b)."""
    for i, fr in enumerate(read_frames(src, t0, dur)):
        t = t0 + i / FPS
        if any(a - 1e-6 <= t < b - 1e-6 for a, b in cortes):
            continue
        yield t, fr


def write_cortes(frames, out, src, t0, dur, cortes, xf=0.008):
    """frames = iterador de np; audio: se concatenan los trozos del src sin [a,b) con micro-fundidos de xf s."""
    os.makedirs(os.path.dirname(out), exist_ok=True)
    pts = [t0] + [x for c in sorted(cortes) for x in c] + [t0 + dur]
    segs = [(pts[i], pts[i + 1]) for i in range(0, len(pts), 2)]
    parts, labs = [], []
    for k, (a, b) in enumerate(segs):
        f = f"[1:a]atrim=start={a:.4f}:end={b:.4f},asetpts=PTS-STARTPTS"
        if k > 0:
            f += f",afade=t=in:d={xf}"
        if k < len(segs) - 1:
            f += f",afade=t=out:st={b - a - xf:.4f}:d={xf}"
        parts.append(f + f"[a{k}]")
        labs.append(f"[a{k}]")
    fc = ";".join(parts) + ";" + "".join(labs) + f"concat=n={len(segs)}:v=0:a=1[a]"
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", src, "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
           "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", str(FPS),
           "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, creationflags=0x08000000)
    for f in frames:
        p.stdin.write(np.ascontiguousarray(f).tobytes())
    p.stdin.close()
    p.wait()


def zoom_en(fr, s, ax, ay):
    """escala s >= 1,0 anclada en (ax, ay): el punto no se mueve."""
    if s <= 1.0001:
        return fr
    cw, ch = W / s, H / s
    x0 = min(max(ax - ax / s, 0), W - cw)
    y0 = min(max(ay - ay / s, 0), H - ch)
    im = Image.fromarray(fr).crop((int(round(x0)), int(round(y0)), int(round(x0 + cw)), int(round(y0 + ch))))
    return np.asarray(im.resize((W, H), Image.LANCZOS))
