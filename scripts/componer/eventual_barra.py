# -*- coding: utf-8 -*-
"""eventual_barra.py — TEXTO EVENTUAL en la barra blanca de ARRIBA del LETTERBOX, como overlay con alfa (H69 ad6, 28-10).

    .venv-voz/Scripts/python.exe scripts/componer/eventual_barra.py --out <adN>/broll/<id>.mov --texto "EN UNA SEMANA" --dur 0.79 [--tachar]
        [--fuente fonts/BebasNeue/BebasNeue-Regular.ttf] [--pct 75] [--barra-alto 430] [--centro-y 215] [--fps 30]
        [--tacha-delay 0.12] [--tacha-dur 0.15] [--color "#1A1A1A"] [--forzar]

Lienzo 1080 x <barra-alto> (sólo la barra): letra NEGRA #1A1A1A sin caja, 1 renglón, su ancho = `--pct` % del cuadro, centrada en la barra.
`--tachar`: una RAYA ROJA #E53935 se DIBUJA de izquierda a derecha (`--tacha-dur`) sobre el texto, tras `--tacha-delay`.
Pegar: `overlay_alfa.py <mov> --video … --out-video … --t0 <ataque> --hasta <fin> --x 0 --y 0` (el overlay se corta SECO en `--hasta`).
Escribe <out>.json con la caja de la tinta (contraste y ancho para cartel_contraste a mano).
⛔⛔ 02-11 (Leandro, TEXTO DINÁMICO bien de entrada): la letra = la A del video (`--eventual-a` o `"eventual_a"` de la pieza dueña
de `--out` en `_edicion.json`), 1 renglón = una sola letra → A en MAYÚS; `--fuente` / B marcada con «_» se IGNORAN con 1 línea.
Sin A asignada (pieza anterior al 02-11) = Bebas como antes.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
W = 1080
EDIC = Path(__file__).resolve().parents[2]
BEBAS = EDIC / "fonts/BebasNeue/BebasNeue-Regular.ttf"
sys.path.insert(0, str(EDIC / "scripts"))
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402  (ninguna ventana de consola)
import eventual_tipografia as ET  # noqa: E402


def letra_y_texto(texto, fuente=None, eventual_a=None, out=None):
    """-> (ruta .ttf, texto a dibujar, tipografia_ab|None, avisos). Regla 02-11: A del video, 1 renglón → MAYÚS, sin B."""
    e, origen = None, None
    if eventual_a:
        e = ET.resolver_a(eventual_a)
        if not e:
            sys.exit(f"ERROR: --eventual-a «{eventual_a}» no es de la lista A (fonts/EventualA/)")
        origen = "--eventual-a"
    else:
        r = ET.a_de_video(out)
        if r:
            e, origen = r[0], f"`eventual_a` de {r[1].name}/{r[2]}"
    if not e:
        return str(fuente or BEBAS), texto, None, ["texto dinámico SIN letra A asignada: Bebas/--fuente como antes"]
    av = []
    if fuente and Path(str(fuente)).name.casefold() != Path(e["archivo"]).name.casefold():
        av.append(f"--fuente {Path(str(fuente)).name} IGNORADO → la A del video")
    lineas, av0 = ET.parsear_marcas(texto)
    if ET.hay_b(lineas):
        av0.append("B marcada en la barra (1 renglón): la B sólo va mezclada en 2+ renglones → A del video en MAYÚS")
    tx = " ".join(w for f in lineas for w, _ in f).upper()
    ab = {"a": e["archivo"], "a_n": e["n"], "a_nombre": e["nombre"], "origen": origen, "b": None, "renglones": 1,
          "avisos": av + av0}
    return str(ET.ruta(e["archivo"])), tx, ab, av + av0


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--texto", required=True)
    ap.add_argument("--dur", type=float, required=True)
    ap.add_argument("--tachar", action="store_true")
    ap.add_argument("--fuente", default=None, help="sólo sin A asignada (default Bebas); con A del video se ignora (02-11)")
    ap.add_argument("--eventual-a", default=None, help="(02-11) letra A: n.º, archivo o nombre de fonts/EventualA/ "
                                                        "(default: `eventual_a` de la pieza dueña de --out)")
    ap.add_argument("--pct", type=float, default=75.0)
    ap.add_argument("--barra-alto", type=int, default=430)
    ap.add_argument("--centro-y", type=float, default=215.0)
    ap.add_argument("--fps", type=float, default=30.0)
    ap.add_argument("--tacha-delay", type=float, default=0.12)
    ap.add_argument("--tacha-dur", type=float, default=0.15)
    ap.add_argument("--color", default="#1A1A1A")
    ap.add_argument("--forzar", action="store_true")
    a = ap.parse_args()
    out = Path(a.out)
    if out.exists() and not a.forzar:
        sys.exit(f"ERROR: {out} ya existe (--forzar)")
    out.parent.mkdir(parents=True, exist_ok=True)
    a.fuente, a.texto, ab, avisos = letra_y_texto(a.texto, a.fuente, a.eventual_a, out)
    if ab:
        print(f"   TEXTO DINÁMICO (02-11): A = {ab['a_n']:02d} {ab['a_nombre']} ({ab['origen']}) · 1 renglón → MAYÚS")
    for x in avisos:
        print(f"   {'⚠' if ab else '~'} TEXTO DINÁMICO: {x}")
    H = a.barra_alto
    objetivo = W * a.pct / 100.0
    px = 100
    for _ in range(3):  # ajusta el tamaño para que el ancho de la tinta = pct %
        f = ImageFont.truetype(a.fuente, px)
        bb = f.getbbox(a.texto)
        px = int(round(px * objetivo / (bb[2] - bb[0])))
    f = ImageFont.truetype(a.fuente, px)
    bb = f.getbbox(a.texto)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    x0 = (W - tw) // 2 - bb[0]
    y0 = int(round(a.centro_y - th / 2 - bb[1]))
    tinta = [(W - tw) // 2, int(a.centro_y - th / 2), (W - tw) // 2 + tw, int(a.centro_y + th / 2)]
    base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(base).text((x0, y0), a.texto, font=f, fill=hexrgb(a.color) + (255,))
    n = int(round(a.dur * a.fps))
    # raya: de (xa, cy+14) a (xb, cy-14), se dibuja de izquierda a derecha
    xa, xb = tinta[0] - 24, tinta[2] + 24
    ya, yb = a.centro_y + 14, a.centro_y - 14
    grosor = max(10, int(px * 0.09))
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", f"{a.fps}", "-i", "-",
                            "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", str(out)], stdin=subprocess.PIPE,
                           **kwargs_sin_ventana())
    for i in range(n):
        t = i / a.fps
        fr = base.copy()
        if a.tachar and t >= a.tacha_delay:
            p = min(1.0, (t - a.tacha_delay) / a.tacha_dur)
            xe, ye = xa + (xb - xa) * p, ya + (yb - ya) * p
            d = ImageDraw.Draw(fr)
            d.line([(xa, ya), (xe, ye)], fill=hexrgb("#E53935") + (255,), width=grosor)
            r = grosor / 2
            d.ellipse([xa - r, ya - r, xa + r, ya + r], fill=hexrgb("#E53935") + (255,))
            d.ellipse([xe - r, ye - r, xe + r, ye + r], fill=hexrgb("#E53935") + (255,))
        enc.stdin.write(np.array(fr).tobytes())
    enc.stdin.close()
    if enc.wait() != 0:
        sys.exit("ERROR: ffmpeg falló")
    info = {"script": "eventual_barra.py", "texto": a.texto, "px": px, "tinta": tinta, "ancho_pct": round(100 * tw / W, 1),
            "color": a.color, "tachar": a.tachar, "cuadros": n, "fps": a.fps, "lienzo": [W, H], "pegar": {"x": 0, "y": 0},
            "fuente": Path(a.fuente).name, **({"tipografia_ab": ab} if ab else {})}
    Path(str(out) + ".json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"OK -> {out} · {n} cuadros · {px}px · tinta {tinta} ({info['ancho_pct']} % del ancho)")


if __name__ == "__main__":
    main()
