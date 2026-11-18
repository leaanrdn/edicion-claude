# -*- coding: utf-8 -*-
"""cards_escalonadas.py — pega capturas REALES de reseñas como inserts, CADA UNA con su posición (x,y), ancho y
tiempo (entran escalonadas, quedan hasta t1). Corte seco, esquinas redondeadas y sombra. (12-10 H26 ad3;
`aplicar_cards_reales.py` sólo admite UN overlay_pos global.)

    python scripts/componer/cards_escalonadas.py <entregable.mp4> <cards.json> [--out salida.mp4]

cards.json: {"cards":[{"fuente":"ruta.png","crop":[x,y,w,h]|null,"ancho":580,"x":60,"y":1300,"t0":5.6,"t1":8.47,"radio":18}]}
  17-11 (XC P9, delta A06; sin estas claves la salida es byte-igual a la de antes):
  · por card "rot": G  = la card girada G° alrededor de su centro (+ = HORARIO, la convención `giro0` de entradas.json; la ficha 06
    R1 «≈ −4°» se ve horario = "rot": 4). x,y siguen siendo la esquina de la card SIN girar (el centro no se corre); la sombra cae
    derecha (se arma sobre la card ya girada). Giro: card_redonda.rotar.
  · arriba "empuje": PX = cada card que ENTRA sube PX a las que ya están en pantalla (ficha 27 R11 «≈ 14 px»), seco como la entrada.
Hace copia previa `<carpeta del json>/../edit/_pre_cards.mp4` (si no existe) y escribe sobre el mismo archivo si no hay --out.
Correrlo DESPUÉS del último render (fx) y volver a correr `editar.py <T> <p> --solo cierre`.
"""
import json
import math
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

sys.stdout.reconfigure(encoding="utf-8")


def render(c, cache):
    # 20-10: cards de Downloads/comments/ = SIEMPRE su versión sin fondo (sin damero ni contorno); forma = su alfa
    sys.path.insert(0, str(Path(__file__).parent))
    from limpiar_comentarios import cargar_card
    im, limpia = cargar_card(c)
    W = c["ancho"]
    H = round(im.height * W / im.width)
    im = im.resize((W, H), Image.LANCZOS)
    r = c.get("radio", 18)
    pad = 24
    rot = float(c.get("rot") or 0)          # 17-11 XC P9 (A06): + = horario
    m = Image.new("L", (W, H), 0)
    if limpia:
        m = im.getchannel("A")
    else:
        ImageDraw.Draw(m).rounded_rectangle((0, 0, W - 1, H - 1), r, fill=255)
    e = 0
    if rot:     # la card (con su forma en el alfa) girada sobre un lienzo que crece IGUAL por lado: x−pad, y−pad siguen valiendo
        from card_redonda import rotar
        th = math.radians(rot)
        e = int(math.ceil(max(abs(W * math.cos(th)) + abs(H * math.sin(th)) - W, abs(W * math.sin(th)) + abs(H * math.cos(th)) - H) / 2))
        im = im.copy()
        im.putalpha(ImageChops.multiply(im.getchannel("A"), m))
        im = rotar(im, rot, (W + 2 * e, H + 2 * e))
        m = im.getchannel("A")
    canvas = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 150), (pad, pad + 6), m)
    canvas = Image.alpha_composite(canvas, sh.filter(ImageFilter.GaussianBlur(9)))
    if rot:
        canvas.alpha_composite(im, (pad, pad))
    else:
        canvas.paste(im, (pad, pad), m)
    out = cache / (Path(c["fuente"]).stem + f"_{W}" + (f"_r{rot:g}" if rot else "") + ".png")
    canvas.save(out)
    return out, pad + e, H


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    video, spec = Path(a[0]), Path(a[1])
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else video
    S = json.loads(spec.read_text(encoding="utf-8"))
    cache = spec.parent
    if S.get("t_detras") is not None:  # 21-10: t_detras 0.0 (persona delante desde el cuadro 0) es falsy
        # 15-10: spec de cards DETRÁS de la persona (cards_detras.py, antes de subs): ya están en av_nosubs; el fx no las re-aplica
        print("spec con t_detras: las cards ya entraron en el paso av (cards_detras.py) — nada que hacer")
        return
    pre = spec.parent.parent / "edit" / "_pre_cards.mp4"
    if "--directo" in sys.argv:
        # 15-10: lo llama el paso `fx` de editar.py sobre el entregable RECIÉN renderizado (sin cards): se parte de él,
        # nunca de un _pre_cards.mp4 viejo; sin copia previa (se usa una temporal).
        pre = video.with_suffix(".src_cards.mp4")
        shutil.copy2(video, pre)
    elif not pre.exists():
        shutil.copy2(video, pre)
        print("copia previa:", pre)
    src = pre  # siempre desde la copia previa: re-correr no apila
    rs = [render(c, cache) for c in S["cards"]]
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(src)]
    for r, _, _ in rs:
        cmd += ["-i", str(r)]
    fc, lab = [], "0:v"
    emp = float(S.get("empuje") or 0)       # 17-11 XC P9 (A06, ficha 27 R11): las que ya están suben `emp` px por cada una que entra
    for i, (c, (r, pad, H)) in enumerate(zip(S["cards"], rs), 1):
        y = c['y'] - pad
        entran = [o["t0"] for o in S["cards"] if float(c["t0"]) < float(o["t0"]) < float(c["t1"])] if emp else []
        if entran:
            y = f"'{y}-{emp:g}*(" + "+".join(f"gte(t,{t})" for t in entran) + ")'"
        fc.append(f"[{lab}][{i}:v]overlay={c['x'] - pad}:{y}:enable='between(t,{c['t0']},{c['t1']})'[v{i}]")
        lab = f"v{i}"
        print(f"card {i}: x{c['x']}-{c['x'] + c['ancho']} y{c['y']}-{c['y'] + H} t{c['t0']}-{c['t1']}")
    tmp = out.with_suffix(".tmp_cards.mp4")
    cmd += ["-filter_complex", ";".join(fc), "-map", f"[{lab}]", "-map", "0:a", "-c:v", "libx264", "-crf", "16",
            "-preset", "medium", "-c:a", "copy", str(tmp)]
    subprocess.run(cmd, check=True)
    shutil.move(str(tmp), str(out))
    if "--directo" in sys.argv:
        pre.unlink(missing_ok=True)
    print("OK ->", out)


if __name__ == "__main__":
    main()
