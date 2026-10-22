# -*- coding: utf-8 -*-
"""COMBO — el subtítulo-imagen que REEMPLAZA a la transcripción (catálogo Vintti v3).

Un combo no es un cartel: es una composición que ocupa el cuadro con varios elementos que
entran uno por uno, cada uno con su registro de animación. Sale de `00-CATALOGO.md` +
`combos/v3-cNN-*/spec.md`, medido frame a frame sobre la pieza v3.

LAS TRES REGLAS DEL CATÁLOGO, que este motor hace cumplir:
  1. LA CABEZA NUNCA SE TAPA. El combo se apoya en la base de la cabeza y baja desde ahí.
     Acá se declara con `--cabeza <frac>`; el motor CORTA si un elemento arranca más arriba.
  2. TRES REGISTROS Y CADA UNO SU LUGAR:
       · `pop`   — sans bold, aparición instantánea. Va SOBRE la persona.
       · `tipeo` — cursor vertical + revelado letra a letra. **SÓLO donde NO está la persona**
                   (placa, b-roll). El motor avisa si se pide sobre un plano con cara.
       · `slide` — itálica serif, barrido de ~0,30 s con motion blur direccional.
                   **SIEMPRE la palabra de marca, siempre cierra el combo, nunca seca.**
  3. ZIGZAG, NUNCA CENTRADO. Dos bloques en diagonal opuesta con el centro vacío, o un solo
     bloque en escalera hacia la izquierda. Lo pone el spec: acá no hay alineación automática
     a propósito — centrar sería romper la regla.

El tamaño de cada elemento NO se pide: sale de la CAJA medida (x2−x), que es como está el
catálogo. Así las coordenadas del spec se reproducen tal cual.

    python combo.py <video> <salida.mp4> --spec combo.json [--cabeza 0.48] [--serif georgia]
"""
import argparse, json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.stdout.reconfigure(encoding="utf-8")

BANCO = Path(r"C:\Users\user\Downloads\EdicionClaude\fonts")
SANS = BANCO / "Montserrat" / "static" / "Montserrat-Bold.ttf"
# ⚠ EL BANCO DEL ESTUDIO NO TIENE NI UNA SERIF: las 60 familias de `fonts/` y `gfonts/` son
# todas sans. El tercer registro —la itálica serif de la palabra de marca— sale del sistema.
SERIF = {"georgia": r"C:\Windows\Fonts\georgiaz.ttf",       # Bold Italic
         "palatino": r"C:\Windows\Fonts\palabi.ttf",
         "cambria": r"C:\Windows\Fonts\cambriaz.ttf",
         "constantia": r"C:\Windows\Fonts\constanz.ttf"}
BLUR_SUB = 10        # sub-muestras por frame para el motion blur del slide (obturador real)
SLIDE_DUR = 0.30     # medido en el catálogo
TIPEO_CPS = 26       # caracteres por segundo del revelado


def probe(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,r_frame_rate,duration", "-of", "json", str(v)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    s = json.loads(r.stdout)["streams"][0]
    n, d = s["r_frame_rate"].split("/")
    return int(s["width"]), int(s["height"]), float(n) / float(d), float(s.get("duration") or 0)


def fit(path, txt, ancho_px):
    """El cuerpo sale de la CAJA medida, no se pide: se busca el fs cuyo ancho da la caja."""
    lo, hi = 8, 400
    while lo < hi:
        m = (lo + hi + 1) // 2
        f = ImageFont.truetype(path, m)
        b = f.getbbox(txt)
        if b[2] - b[0] <= ancho_px: lo = m
        else: hi = m - 1
    return ImageFont.truetype(path, lo)


def capa(W, H, txt, font, x_px, y_px, color, alpha=255):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    b = font.getbbox(txt)
    d.text((x_px - b[0], y_px - b[1]), txt, font=font, fill=color + (alpha,))
    return lay


def render(video, out, spec, cabeza, serif_key, dur=None):
    W, H, fps, vdur = probe(video)
    dur = dur or vdur
    serif_path = SERIF[serif_key]
    els = []
    for e in spec["elementos"]:
        rol = e.get("rol", "sans")
        path = str(SANS) if rol == "sans" else serif_path
        ancho = (e["x2"] - e["x"]) * W
        f = fit(path, e["txt"], ancho)
        y_top = e["y"] * H
        els.append({**e, "font": f, "xpx": e["x"] * W, "ypx": y_top, "rol": rol})
        # REGLA 1 — la cabeza no se tapa. Es un corte, no un warning: el catálogo lo mide como
        # la constante del sistema (el combo se APOYA en la base de la cabeza y baja).
        if e["y"] < cabeza - 0.005 and not (spec.get("placa") or spec.get("sin_persona")):
            sys.exit(f"!! «{e['txt']}» arranca en y={e['y']} y la cabeza termina en {cabeza}: "
                     f"taparía la cara. El combo se apoya en la base de la cabeza y baja desde ahí.")
        # REGLA 2 — el tipeo sólo donde NO hay persona
        if e.get("anim") == "tipeo" and not (spec.get("sin_persona") or spec.get("placa")):
            print(f"   ⚠ «{e['txt']}» pide TIPEO sobre un plano con persona: el catálogo lo "
                  f"reserva para placa o b-roll. Declaralo con \"sin_persona\": true si es una placa.")
        # REGLA 3 — la itálica serif nunca es seca
        if rol == "serif" and e.get("anim") != "slide":
            sys.exit(f"!! «{e['txt']}» es itálica serif y pide «{e.get('anim')}»: "
                     f"la serif SIEMPRE barre, nunca aparece seca ni se tipea.")

    ncur = 0
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(video), "-f", "rawvideo",
                            "-pix_fmt", "rgb24", "-r", str(fps), "-t", f"{dur:.3f}", "-"],
                           stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-i", str(video),
                            "-map", "0:v", "-map", "1:a?", "-shortest",
                            "-c:v", "libx264", "-crf", "16", "-preset", "medium",
                            "-pix_fmt", "yuv420p", "-c:a", "aac", str(out)],
                           stdin=subprocess.PIPE)
    nb = W * H * 3
    k = 0
    while True:
        raw = dec.stdout.read(nb)
        if len(raw) < nb: break
        t = k / fps
        img = Image.frombytes("RGB", (W, H), raw).convert("RGBA")
        hasta_g = spec.get("hasta")
        # PLACA: el combo C03 tapa el cuadro entero con un color y ahí no hay cabeza que esquivar
        # — por eso es uno de los dos únicos lugares donde el catálogo permite el TIPEO.
        # ⚠ La placa vive EXACTAMENTE lo que vive el combo: entra con el primer elemento y se va con
        # el `hasta`. Antes se dibujaba sin mirar ninguno de los dos y tapaba el clip ENTERO —
        # ocho segundos de azul sobre una pieza de dos: el combo moría y la placa seguía.
        if spec.get("placa") and els and t >= els[0]["t"] and (hasta_g is None or t < hasta_g):
            c = tuple(int(spec["placa"].lstrip("#")[i:i+2], 16) for i in (0, 2, 4))
            img.alpha_composite(Image.new("RGBA", (W, H), c + (255,)))
        # ⛔ EL COMBO TERMINA JUSTO ANTES DE LA PALABRA SIGUIENTE (Leandro, 2026-08-25).
        # El out NO se ancla al fragmento: se ancla a la palabra que viene DESPUÉS. Medido en los
        # 7 combos de v3 con siguiente palabra: salen entre 0,06 y 0,30 s antes de que esa palabra
        # arranque (mediana 0,18) — y en cuatro de los siete el combo muere ANTES de que termine su
        # propia última palabra (C05 sale en 27,00 y la palabra cierra en 27,28). El cuadro queda
        # limpio para lo que se dice después. Es el gemelo del ancla `Corte`: allá el corte se mide
        # desde la palabra ANTERIOR, acá el out se mide desde la SIGUIENTE.
        for e in els:
            if t < e["t"]: continue
            h = e.get("hasta", hasta_g)
            if h is not None and t >= h: continue
            col = tuple(int(e.get("color", "#FEFEFE").lstrip("#")[i:i+2], 16) for i in (0, 2, 4))
            anim = e.get("anim", "pop")
            if anim == "pop":
                img.alpha_composite(capa(W, H, e["txt"], e["font"], e["xpx"], e["ypx"], col))
            elif anim == "tipeo":
                n = int((t - e["t"]) * TIPEO_CPS)
                vis = e["txt"][:n]
                if vis:
                    img.alpha_composite(capa(W, H, vis, e["font"], e["xpx"], e["ypx"], col))
                if n <= len(e["txt"]):     # cursor vertical pegado al último carácter
                    b = e["font"].getbbox(vis) if vis else (0, 0, 0, 0)
                    cx = e["xpx"] + (b[2] - b[0]) + e["font"].size * 0.06
                    cap = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                    ImageDraw.Draw(cap).rectangle(
                        [cx, e["ypx"], cx + max(2, e["font"].size * 0.06), e["ypx"] + e["font"].size],
                        fill=col + (255,))
                    img.alpha_composite(cap)
            elif anim == "slide":
                SD = e.get("dur", SLIDE_DUR)   # el barrido se puede acortar por elemento
                # barrido con MOTION BLUR real: se promedian BLUR_SUB posiciones dentro del frame,
                # que es lo que hace un obturador. Un blur gaussiano encima sería otra cosa.
                p = min(1.0, (t - e["t"]) / SD)
                desde = e.get("desde", -0.55) * W
                if p >= 1.0:
                    img.alpha_composite(capa(W, H, e["txt"], e["font"], e["xpx"], e["ypx"], col))
                else:
                    acc = None
                    for s in range(BLUR_SUB):
                        pp = max(0.0, p - (s / BLUR_SUB) * (1.0 / (SD * fps)))
                        ease = 1 - (1 - pp) ** 3
                        x = desde + (e["xpx"] - desde) * ease
                        lay = capa(W, H, e["txt"], e["font"], x, e["ypx"], col)
                        acc = lay if acc is None else Image.blend(acc, lay, 1.0 / (s + 1))
                    img.alpha_composite(acc)
        enc.stdin.write(img.convert("RGB").tobytes())
        k += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    print(f"-> {out}  ({k} frames · {k/fps:.2f}s · serif {serif_key})")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("out")
    ap.add_argument("--spec", required=True)
    ap.add_argument("--cabeza", type=float, default=0.48, help="base de la cabeza en fracción del alto")
    ap.add_argument("--serif", default="georgia", choices=list(SERIF))
    ap.add_argument("--dur", type=float, default=None)
    a = ap.parse_args()
    render(a.video, a.out, json.loads(Path(a.spec).read_text(encoding="utf-8")),
           a.cabeza, a.serif, a.dur)
