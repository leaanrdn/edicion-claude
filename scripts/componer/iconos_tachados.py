#!/usr/bin/env python
"""iconos_tachados.py — ÍCONOS planos (sin texto) que entran de a uno (pop) y a los ~0,3 s se TACHAN con una X roja
que se dibuja; quedan hasta el final del video. Video -> video (audio copiado). Sin dependencias raras: Pillow + ffmpeg.

  python scripts/componer/iconos_tachados.py --video final.mp4 --out-video final_txt.mp4 \
      --items "audifono@2.68,parlante@3.58,pastillas@4.66" [--y 250] [--size 180] [--gap 40] [--x0 N] [--cruz-delay 0.3]

Íconos: audifono (retroauricular, para sordera) · parlante (ruido blanco) · pastillas (caja de pastillas).
Zona: fila centrada en X, arriba (y 230-460 suele estar libre sobre la cabeza: medir con espacio_libre.py).
Se usa como paso manual entre `--hasta subs` y `--desde fx` (editar.py toma final_txt.mp4 si existe). H40 ad10 (17-10).

28-10 (H67 ad5, retrocompatible): ítem con tiempos propios `nombre@ENTRA[:TACHA_DESDE[:TACHA_HASTA]]` y los íconos BLANCOS de
`iconos_blancos.py` (hoy `cama`: glifo blanco + nube negra, sin tarjeta, UN tachón `\\` blanco que se dibuja con hueco oscuro;
sale con fundido en `--hasta`), p. ej. `--items cama@3.16:3.46:3.90 --y 12 --size 400 --hasta 4.08 --cruz-color #FFFFFF`.
En los íconos de tarjeta (audifono…) `TACHA_DESDE` mueve el arranque de la X (default ENTRA + `--cruz-delay`) y TACHA_HASTA no cuenta.
"""
import argparse, json, subprocess, sys, math
from PIL import Image, ImageDraw, ImageFilter
try:   # 28-10 (H67 ad5): íconos BLANCOS (módulo hermano `iconos_blancos.py`); sin él todo sigue como antes
    import iconos_blancos as _bl
    BLANCOS = _bl.BLANCOS
except Exception:   # noqa: BLE001
    _bl, BLANCOS = None, ()

NAVY = (30, 41, 59, 255); BLUE = (59, 130, 246, 255); ORANGE = (249, 115, 22, 255)
RED = (225, 29, 29, 255); WHITE = (255, 255, 255, 255)
SS = 4


def ease_pop(p):  # 0..1 -> escala con rebote corto
    if p <= 0: return 0.0
    if p >= 1: return 1.0
    return 1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2 if p > 0 else 0.0


def icono(nombre, S):
    """Dibuja el ícono en un lienzo S*S (RGBA, fondo transparente) a SS× y devuelve la imagen a S×S."""
    N = S * SS
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    u = N / 100.0
    P = lambda *a: [v * u for v in a]
    if nombre == "audifono":
        d.arc(P(22, 14, 82, 86), start=170, end=395, fill=NAVY, width=int(15 * u))
        d.ellipse(P(63, 63, 83, 85), fill=NAVY)           # cuerpo/pila
        d.ellipse(P(63, 63, 73, 73), fill=BLUE)
        d.line(P(26, 50, 24, 70), fill=ORANGE, width=int(4.5 * u))   # tubito
        d.ellipse(P(16, 69, 32, 85), fill=ORANGE)         # molde
    elif nombre == "parlante":
        d.rounded_rectangle(P(10, 38, 34, 62), radius=3 * u, fill=NAVY)
        d.polygon(P(32, 38, 56, 20, 56, 80, 32, 62), fill=NAVY)
        for r, w in ((14, 5), (25, 5), (36, 5)):
            d.arc(P(56 - r, 50 - r, 56 + r, 50 + r), start=-42, end=42, fill=BLUE, width=int(w * u))
    elif nombre == "pastillas":
        d.rounded_rectangle(P(14, 40, 86, 84), radius=6 * u, fill=NAVY)
        d.rounded_rectangle(P(10, 30, 90, 48), radius=6 * u, fill=BLUE)
        d.rectangle(P(44, 56, 56, 74), fill=WHITE); d.rectangle(P(38, 62, 62, 68), fill=WHITE)   # cruz de farmacia
        cap = Image.new("RGBA", (N, N), (0, 0, 0, 0)); c = ImageDraw.Draw(cap)
        c.rounded_rectangle(P(52, 8, 90, 24), radius=8 * u, fill=ORANGE)
        c.rectangle(P(71, 8, 90, 24), fill=WHITE); c.rounded_rectangle(P(71, 8, 90, 24), radius=8 * u, fill=WHITE)
        c.rectangle(P(71, 8, 76, 24), fill=WHITE); c.rounded_rectangle(P(52, 8, 90, 24), radius=8 * u, outline=NAVY, width=int(1.5 * u))
        cap = cap.rotate(-28, center=(71 * u, 16 * u), resample=Image.BICUBIC)
        im = Image.alpha_composite(im, cap)
    elif nombre == "gotas":   # frasquito/cuentagotas de gotas óticas (24-10, H61 V2 ad6)
        d.ellipse(P(38, 4, 62, 30), fill=ORANGE)                       # pera de goma
        d.rounded_rectangle(P(34, 26, 66, 38), radius=3 * u, fill=NAVY)  # collar
        d.polygon(P(41, 38, 59, 38, 54, 70, 46, 70), fill=BLUE)         # tubo
        d.polygon(P(46, 70, 54, 70, 50, 78), fill=NAVY)                 # punta
        d.polygon(P(50, 80, 44, 90, 56, 90), fill=BLUE)                 # gota
        d.ellipse(P(44, 85, 56, 97), fill=BLUE)
    elif nombre == "consulta":   # carpeta/portapapeles de consulta médica con cruz (20-10, H59 ad2)
        d.rounded_rectangle(P(18, 14, 82, 90), radius=6 * u, fill=NAVY)
        d.rounded_rectangle(P(24, 24, 76, 84), radius=3 * u, fill=WHITE)
        d.rounded_rectangle(P(36, 8, 64, 24), radius=4 * u, fill=ORANGE)
        d.rectangle(P(45, 36, 55, 66), fill=BLUE); d.rectangle(P(35, 46, 65, 56), fill=BLUE)   # cruz médica
        d.line(P(32, 74, 68, 74), fill=NAVY, width=int(3 * u))
    elif nombre == "laptop":   # (23-10, H63 ad3)
        d.rounded_rectangle(P(18, 18, 82, 68), radius=4 * u, fill=NAVY)
        d.rectangle(P(24, 24, 76, 62), fill=BLUE)
        d.rectangle(P(30, 32, 60, 36), fill=WHITE); d.rectangle(P(30, 42, 68, 46), fill=WHITE); d.rectangle(P(30, 52, 52, 56), fill=WHITE)
        d.polygon(P(8, 72, 92, 72, 86, 82, 14, 82), fill=NAVY)
    elif nombre == "charla":   # globo de charla (23-10, H63 ad3)
        d.rounded_rectangle(P(10, 14, 90, 70), radius=14 * u, fill=BLUE)
        d.polygon(P(26, 66, 26, 88, 50, 66), fill=BLUE)
        for cx in (30, 50, 70): d.ellipse(P(cx - 5, 37, cx + 5, 47), fill=WHITE)
    elif nombre == "tele":   # televisor (23-10, H63 ad3)
        d.line(P(50, 22, 34, 6), fill=NAVY, width=int(3 * u)); d.line(P(50, 22, 66, 6), fill=NAVY, width=int(3 * u))
        d.rounded_rectangle(P(8, 22, 92, 80), radius=7 * u, fill=NAVY)
        d.rounded_rectangle(P(14, 28, 70, 74), radius=3 * u, fill=BLUE)
        d.ellipse(P(77, 36, 87, 46), fill=ORANGE); d.ellipse(P(77, 55, 87, 65), fill=WHITE)
    else:
        raise SystemExit(f"ícono desconocido: {nombre}")
    return im.resize((S, S), Image.LANCZOS)


def tile(nombre, S):
    """Tarjeta blanca redondeada con sombra + ícono."""
    pad = int(S * 0.12)
    T = Image.new("RGBA", (S + 2 * pad, S + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", T.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle(
        [pad, pad + 6, pad + S, pad + S + 6], radius=int(S * 0.2), fill=(0, 0, 0, 120))
    T = Image.alpha_composite(T, sh.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(T).rounded_rectangle([pad, pad, pad + S, pad + S], radius=int(S * 0.2), fill=(255, 255, 255, 245))
    ic = icono(nombre, int(S * 0.78))
    T.alpha_composite(ic, (pad + (S - ic.width) // 2, pad + (S - ic.height) // 2))
    return T, pad


def cruz(S, p1, p2, col=None):
    """X roja sobre la tarjeta S×S: trazo 1 (\\) hasta p1, trazo 2 (/) hasta p2."""
    N = S * SS; im = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    a, b = 0.17 * N, 0.83 * N; w = int(0.11 * N)
    for (x0, y0, x1, y1), p in (((a, a, b, b), p1), ((b, a, a, b), p2)):
        if p <= 0: continue
        xe, ye = x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
        d.line([x0, y0, xe, ye], fill=col or RED, width=w)
        for (cx, cy) in ((x0, y0), (xe, ye)):
            d.ellipse([cx - w / 2, cy - w / 2, cx + w / 2, cy + w / 2], fill=col or RED)
    return im.resize((S, S), Image.LANCZOS)


def sonda(video):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                   "stream=width,height,r_frame_rate:format=duration", "-of", "json", video],
                                  capture_output=True, text=True).stdout)
    s = j["streams"][0]; a, b = s["r_frame_rate"].split("/")
    return int(s["width"]), int(s["height"]), float(a) / float(b), float(j["format"]["duration"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True); ap.add_argument("--out-video", required=True)
    ap.add_argument("--items", required=True, help="nombre@t,nombre@t,…  (o nombre@ENTRA:TACHA_DESDE:TACHA_HASTA, 28-10)")
    ap.add_argument("--y", type=int, default=250); ap.add_argument("--size", type=int, default=180)
    ap.add_argument("--gap", type=int, default=40); ap.add_argument("--x0", type=int, default=None)
    ap.add_argument("--cruz-delay", type=float, default=0.3); ap.add_argument("--pop", type=float, default=0.2)
    ap.add_argument("--cruz-color", default=None, help="hex de la X (default rojo), p. ej. #FFD400")
    ap.add_argument("--hasta", type=float, default=None, help="s en que los íconos se van (default: quedan hasta el final)")
    a = ap.parse_args()
    W, H, fps, dur = sonda(a.video)
    items = []   # (nombre, entra, tacha_desde | None, tacha_hasta | None)
    for n in a.items.split(","):
        v = [float(x) for x in n.split("@")[1].split(":")]
        items.append((n.split("@")[0], v[0], v[1] if len(v) > 1 else None, v[2] if len(v) > 2 else None))
    S, gap = a.size, a.gap
    ccol = (tuple(int(a.cruz_color.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)) + (255,)) if a.cruz_color else None
    tiles = {n: (tile(n, S) if n not in BLANCOS else (None, _bl.pad(S))) for n, *_ in items}
    pad = max(v[1] for v in tiles.values())   # sólo tarjetas: todas el mismo pad (= el del 1.º, como antes)
    tot = len(items) * S + (len(items) - 1) * gap
    x0 = a.x0 if a.x0 is not None else (W - tot) // 2
    rx, ry = x0 - pad - 20, a.y - pad - 20          # región recortada (margen para el rebote)
    rw, rh = tot + 2 * pad + 40, S + 2 * pad + 40
    rw += rw % 2; rh += rh % 2
    cache = {}
    def cruz_c(p1, p2):
        k = (round(p1, 2), round(p2, 2))
        if k not in cache: cache[k] = cruz(S, *k, ccol)
        return cache[k]
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", a.video, "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{rw}x{rh}",
           "-r", f"{fps}", "-i", "-", "-filter_complex", f"[0:v][1:v]overlay={rx}:{ry}:format=auto:eof_action=pass:shortest=1[v]",
           "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p",
           "-c:a", "copy", "-movflags", "+faststart", a.out_video]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    nf = int(math.ceil(dur * fps)) + 2
    for f in range(nf):
        t = f / fps
        fr = Image.new("RGBA", (rw, rh), (0, 0, 0, 0))
        for i, (n, t0, tc0, tc1) in enumerate(items):
            if a.hasta is not None and t >= a.hasta: break
            if t < t0: continue
            T, tpad = tiles[n]
            ex = x0 + i * (S + gap) - tpad - rx
            ey = a.y - tpad - ry
            if n in BLANCOS:      # 28-10: glifo blanco + nube + tachón (iconos_blancos.py); pop, tachón y salida los calcula él
                d0 = t0 + a.cruz_delay if tc0 is None else tc0
                Tb = _bl.cuadro(n, S, t, t0, d0, d0 + 0.30 if tc1 is None else tc1, a.hasta, a.pop, color=ccol[:3] if ccol else None)
                if Tb is not None:
                    tw = S + 2 * tpad
                    fr.alpha_composite(Tb, (ex + (tw - Tb.width) // 2, ey + (tw - Tb.height) // 2))
                continue
            sc = ease_pop((t - t0) / a.pop)
            if sc <= 0.02: continue
            Ts = T if abs(sc - 1) < 1e-3 else T.resize((max(2, int(T.width * sc)), max(2, int(T.height * sc))), Image.BICUBIC)
            fr.alpha_composite(Ts, (ex + (T.width - Ts.width) // 2, ey + (T.height - Ts.height) // 2))
            d0 = a.cruz_delay if tc0 is None else tc0 - t0
            p1 = min(1, max(0, (t - t0 - d0) / 0.12)); p2 = min(1, max(0, (t - t0 - d0 - 0.1) / 0.12))
            if p1 > 0:
                fr.alpha_composite(cruz_c(p1, p2), (ex + tpad, ey + tpad))
        pr.stdin.write(fr.tobytes())
    pr.stdin.close()
    sys.exit(pr.wait())


if __name__ == "__main__":
    main()
