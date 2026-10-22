"""quitar_marca_gemini.py — saca la estrellita ✦ de Gemini/Veo de un clip.

Port a Python del VideoEngine de https://github.com/dearabhin/gemini-watermark-remover
(MIT): REVERSE ALPHA BLENDING con el mapa `bg_96.png` del repo, caja Veo por default
(size = lado corto/15, margin = lado corto/10, abajo a la derecha) + VIDEO_DEFAULTS
(gain 0.6, offset −24/−24). No es inpainting: invierte la mezcla, sólo toca los píxeles
de la estrella y deja el resto bit a bit como el re-encode lo permita.

Leandro, 2026-09-23: *«cada vez que te avise que el clip va a salir con marca de agua,
debes utilizar la herramienta»*. Corre SOBRE EL CLIP FUENTE, ANTES de transcribir.

    python scripts/marca_agua/quitar_marca_gemini.py <clip.mp4> [salida.mp4]
    python scripts/marca_agua/quitar_marca_gemini.py <carpeta>          # todos los .mp4
    flags: --gain 0.6 --offx -24 --offy -24 --scale 1.0 · --reemplazar · --muestra

Sin salida → `<nombre>_sinmarca.mp4` al lado. `--reemplazar` pisa el fuente (el original
queda en `_conmarca/` junto a él — FUERA de adN no hace falta: no se transcribe si no es
.mp4 de la carpeta del take; igual va en subcarpeta). `--muestra` guarda el recorte de
la esquina antes/después en `_conmarca/` para mirarlo.
⚠ Rutas con `…`/unicode: ffmpeg nunca las ve, se trabaja con temporales ASCII.
⚠ Si queda un contorno visible: subir --gain de a 0.05 (el repo lo calibra a ojo).
"""
import argparse, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image

BG = Path(__file__).with_name("bg_96.png")


def caja(W, H, offx, offy, scale):
    base = min(W, H)
    size = max(24, min(round(base / 15), base))
    margin = round(base / 10)
    size = max(8, min(round(size * scale), base))
    x = max(0, min(W - margin - size + offx, W - size))
    y = max(0, min(H - margin - size + offy, H - size))
    return x, y, size


def _peso_borde(a, radio):
    """Anillo del contorno de la estrella: donde la máscara CAMBIA (gradiente alto), ensanchado
    `radio` px. Es lo único que la inversión no limpia — el antialiasing del borde no se invierte
    exacto y queda una línea clara de 1 px (medido en R65-c1, 2026-09-24)."""
    from PIL import ImageFilter
    gy, gx = np.gradient(a)
    g = np.hypot(gx, gy)
    g = g / (g.max() + 1e-6)
    im = Image.fromarray((np.clip(g * 3, 0, 1) * 255).astype(np.uint8))
    im = im.filter(ImageFilter.MaxFilter(2 * radio + 1)).filter(ImageFilter.GaussianBlur(radio / 2))
    return (np.asarray(im, dtype=np.float32) / 255.0)[..., None]


def limpiar(src, dst, gain, offx, offy, scale, borde=0):
    info = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate", "-of", "json", src]))["streams"][0]
    W, H, fps = info["width"], info["height"], info["r_frame_rate"]
    x, y, size = caja(W, H, offx, offy, scale)

    a = np.asarray(Image.open(BG).convert("RGB").resize((size, size), Image.LANCZOS),
                   dtype=np.float32).max(axis=2) / 255.0 * gain
    a = np.minimum(a, 0.99)
    a[a < 0.002] = 0
    a3 = a[..., None]
    w = _peso_borde(a, borde) if borde else None

    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo",
                            "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", fps, "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a?",
        "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p",
        "-c:a", "copy", "-shortest", dst], stdin=subprocess.PIPE)
    n, fb = 0, W * H * 3
    while True:
        buf = dec.stdout.read(fb)
        if len(buf) < fb:
            break
        f = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()
        roi = f[y:y + size, x:x + size].astype(np.float32)
        orig = np.clip(np.round((roi - a3 * 255.0) / (1.0 - a3)), 0, 255)
        orig = np.where(a3 > 0, orig, roi)
        if w is not None:
            # `--borde`: sobre el anillo del contorno, el píxel se reemplaza por el promedio de
            # su entorno (blur del parche ya invertido), pesado por el anillo
            from PIL import ImageFilter
            bl = np.asarray(Image.fromarray(orig.astype(np.uint8)).filter(
                ImageFilter.GaussianBlur(borde + 1)), dtype=np.float32)
            orig = orig * (1 - w) + bl * w
        f[y:y + size, x:x + size] = np.clip(np.round(orig), 0, 255).astype(np.uint8)
        enc.stdin.write(f.tobytes())
        n += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    if enc.returncode or n == 0:
        sys.exit(f"!! falló el encode ({n} frames)")
    return W, H, x, y, size, n


def muestra(src, dst, x, y, size, png):
    pad = size * 2
    vf = f"crop={size+2*pad}:{size+2*pad}:{max(0,x-pad)}:{max(0,y-pad)},scale=iw*2:ih*2:flags=neighbor"
    tmp = []
    for i, p in enumerate((src, dst)):
        t = png.with_name(f"_m{i}.png"); tmp.append(t)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "3", "-i", p, "-frames:v", "1",
                        "-vf", vf, str(t)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp[0]), "-i", str(tmp[1]),
                    "-filter_complex", "hstack", str(png)], check=True)
    for t in tmp:
        t.unlink()


def procesar(clip, salida, a):
    clip = Path(clip)
    with tempfile.TemporaryDirectory() as td:
        tin, tout = os.path.join(td, "_in.mp4"), os.path.join(td, "_out.mp4")
        shutil.copy2(clip, tin)
        W, H, x, y, size, n = limpiar(tin, tout, a.gain, a.offx, a.offy, a.scale, a.borde)
        bak = clip.parent / "_conmarca"
        if a.muestra:
            bak.mkdir(exist_ok=True)
            muestra(tin, tout, x, y, size, bak / (clip.stem + "_antes-despues.png"))
        if a.reemplazar:
            bak.mkdir(exist_ok=True)
            shutil.move(str(clip), str(bak / clip.name))
            destino = clip
        else:
            destino = Path(salida) if salida else clip.with_name(clip.stem + "_sinmarca.mp4")
        shutil.copy2(tout, destino)
    print(f"ok  {clip.name} -> {destino.name}  ({W}x{H}, caja x={x} y={y} size={size}, {n} frames)")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("entrada")
    ap.add_argument("salida", nargs="?")
    ap.add_argument("--gain", type=float, default=0.6)
    ap.add_argument("--offx", type=int, default=-24)
    ap.add_argument("--offy", type=int, default=-24)
    ap.add_argument("--scale", type=float, default=1.0)
    # 2026-09-24: suaviza el anillo del contorno que la inversión deja (0 = apagado). R65-c1: 2.
    # ⚠ Y la POSICIÓN no siempre es la del default: se mide con `calibrar_marca.py`.
    ap.add_argument("--borde", type=int, default=0)
    ap.add_argument("--reemplazar", action="store_true")
    ap.add_argument("--muestra", action="store_true")
    a = ap.parse_args()
    p = Path(a.entrada)
    clips = sorted(q for q in p.glob("*.mp4") if not q.stem.endswith("_sinmarca")) if p.is_dir() else [p]
    for c in clips:
        procesar(c, None if p.is_dir() else a.salida, a)


if __name__ == "__main__":
    main()
