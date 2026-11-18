# -*- coding: utf-8 -*-
"""karaokebold.py — el subtítulo de CAJA: un rectángulo de color detrás de la palabra que se está
diciendo, en vez del coloreo de letra que hace `subs.py`.

    python karaokebold.py "<...>/adN/edit/job.json" --color purpura
    python karaokebold.py "<...>/adN/edit/job.json" --color negro --cy 1150 --fs 134

⚠ 2026-09-25: la caja de ESTE script se dibuja frame a frame en PIL y se overlaya como .mov con
alpha — no pasa por ASS/libass, así que no puede llevar el `\\t` de libass. Cuando lo que hace
falta es la mini-animación de pop (caja que CRECE en vez de aparecer de golpe, pedida por
Leandro el 2026-09-25 sobre la referencia de Leva/qoqsik), el lugar donde vive ESA versión es
`~/.claude/skills/edicion-aroll/subs.py`, estilos **`"4"`/`"5"`** (`"karaoke_caja"` + el nuevo
`"kbold_anim"`, default `true`) — ahí el motor SÍ quema con libass y `\\t` anima el `\\bord` de la
caja igual que se midió en la referencia (ver el comentario junto a `KCAJA_PAD` en `subs.py`).
Este archivo (`karaokebold.py`) queda como el camino RASTER de respaldo — mismo resultado visual
en estático, sin animación — para el `job.json`/`timeline.json` que ya lo venían pidiendo así.

Por qué existe como archivo del repo (2026-08-16): el original vivía en un scratchpad de sesión y
**se perdió** — cinco piezas de R43 lo piden y hubo que reconstruirlo desde la ficha
[[subs-karaokebold-fondo]]. Una herramienta que se usa más de una vez no vive en el scratchpad.

Las reglas del estilo, que son lo que lo hace distinto de un karaoke cualquiera:
  · la CAJA marca la palabra activa; **la letra nunca cambia de color** (blanca con contorno negro
    siempre, también en la palabra activa);
  · **misma altura y misma posición vertical en TODA palabra** — la caja se dibuja sobre el em-box
    del font (ascent+descent), no sobre el bbox de los glifos: si no, «la» y «120» dan cajas de
    alturas distintas y el cartel tiembla;
  · **padding igual arriba y abajo**;
  · **tamaño de letra FIJO**: no hay fit-shrink por caption. Si no entra, se parte el caption;
  · **un cierre de oración (. ? !) SIEMPRE cierra su caption** — el chequeo va DESPUÉS de ambas
    ramas (corte por ancho y append normal), que es el bug que tenía la versión vieja.

Salida: un `.mov` con alpha (qtrle) que se overlaya UNA vez sobre `av_nosubs.mp4` → `final.mp4`.
"""
import io, json, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

sys.stdout.reconfigure(encoding="utf-8")

W, H = 1080, 1920
FONT = Path(r"C:\Users\user\Downloads\EdicionClaude\fonts\Poppins\Poppins-Bold.ttf")
COLORES = {                      # BGR->RGB ya resueltos; los dos que declara la tabla del guión
    "purpura": (124, 58, 237),
    "negro":   (17, 17, 17),
    "naranja": (255, 94, 0),     # el f2 histórico
    "azul":    (37, 99, 235),
}
SIDE_PAD = 100                   # margen útil a cada lado (f2)
PAD_X, PAD_Y = 26, 14            # padding de la caja
RADIO = 18
OUTLINE = 6                      # contorno negro de la letra


def captions(words, fs, usable):
    """Agrupa palabras en carteles de UNA línea. Un `.?!` cierra el cartel SIEMPRE."""
    f = ImageFont.truetype(str(FONT), fs)
    def w_of(txt):
        b = f.getbbox(txt)
        return b[2] - b[0]
    out, cur = [], []
    for w in words:
        t = w["text"].strip()
        if not t:
            continue
        probe = " ".join([x["text"].strip() for x in cur] + [t])
        if cur and w_of(probe) > usable:
            out.append(cur)
            cur = [w]
        else:
            cur.append(w)
        # ⚠ el chequeo va acá, después de las DOS ramas: si la palabra con punto saltó a cartel
        # nuevo por ancho, el corte de oración igual tiene que aplicarse.
        if cur and cur[-1]["text"].strip().rstrip('"”\'').endswith((".", "?", "!")):
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def render(job, color, cy, fs):
    edit = Path(job).parent
    J = json.load(io.open(job, encoding="utf-8"))
    TL = json.load(io.open(edit / "timeline.json", encoding="utf-8"))
    words = [w for w in TL["words"] if w["text"].strip()]
    fix = J.get("fix", {})
    for w in words:                       # el fix dict del job vale igual que en subs.py
        k = w["text"].strip().lower().strip(".,¿?¡!:;")
        if k in fix:
            w["text"] = w["text"].replace(w["text"].strip().strip(".,¿?¡!:;"), fix[k])

    usable = W - 2 * SIDE_PAD
    caps = captions(words, fs, usable)
    f = ImageFont.truetype(str(FONT), fs)
    asc, desc = f.getmetrics()            # em-box: la caja mide lo mismo en toda palabra
    alto = asc + desc

    tmp = Path(tempfile.mkdtemp(prefix="kb_"))
    frames, durs = [], []
    n = 0
    for cap in caps:
        txt = [w["text"].strip() for w in cap]
        anchos = [f.getbbox(t)[2] - f.getbbox(t)[0] for t in txt]
        esp = f.getbbox(" ")[2] - f.getbbox(" ")[0]
        total = sum(anchos) + esp * (len(txt) - 1)
        x0 = (W - total) // 2
        y0 = cy - alto // 2
        for k in range(len(cap)):
            img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(img)
            x = x0
            for i, t in enumerate(txt):
                if i == k:                # la caja: em-box + padding simétrico
                    d.rounded_rectangle([x - PAD_X, y0 - PAD_Y, x + anchos[i] + PAD_X, y0 + alto + PAD_Y],
                                        radius=RADIO, fill=color + (255,))
                d.text((x, y0), t, font=f, fill=(255, 255, 255, 255),
                       stroke_width=OUTLINE, stroke_fill=(0, 0, 0, 255))
                x += anchos[i] + esp
            p = tmp / f"{n:05d}.png"
            img.save(p)
            frames.append(p)
            ini = cap[k]["s"] if k > 0 else cap[0]["s"]
            fin = cap[k + 1]["s"] if k + 1 < len(cap) else cap[k]["e"]
            durs.append(max(0.05, fin - ini))
            n += 1

    concat = tmp / "list.txt"
    with io.open(concat, "w", encoding="utf-8") as fh:
        for p, dur in zip(frames, durs):
            fh.write(f"file '{p.as_posix()}'\nduration {dur:.3f}\n")
        fh.write(f"file '{frames[-1].as_posix()}'\n")

    ov = edit / "_kb_overlay.mov"
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat),
                    "-c:v", "qtrle", "-pix_fmt", "argb", str(ov)], check=True,
                   capture_output=True)
    base = edit / "av_nosubs.mp4"
    out = edit / "final.mp4"
    subprocess.run(["ffmpeg", "-y", "-i", str(base), "-i", str(ov),
                    "-filter_complex", "[0:v][1:v]overlay=0:0:shortest=0[v]",
                    "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-crf", "17",
                    "-preset", "medium", "-c:a", "aac", "-b:a", "192k", str(out)],
                   check=True, capture_output=True)
    print(f"captions: {len(caps)} · estados: {n} · fs {fs} · cy {cy}")
    print(f"OK -> {out}")


if __name__ == "__main__":
    # ⛔ (11-11, Leandro) «de ahora en adelante no nos manejamos más con subtítulos con fondo»: este script ES la caja
    # detrás de la palabra. Sólo re-render tal cual de algo entregado antes del 11-11 y si Leandro lo pide.
    if "--fondo-ok-pre1111" not in sys.argv:
        sys.exit("!! karaokebold = subtítulo CON FONDO: prohibido desde 11-11 (Leandro). Subs sin fondo: subs.py estilo montserrat2.")
    job = sys.argv[1]
    color = COLORES[sys.argv[sys.argv.index("--color") + 1]] if "--color" in sys.argv else COLORES["purpura"]
    cy = int(sys.argv[sys.argv.index("--cy") + 1]) if "--cy" in sys.argv else 1150
    fs = int(sys.argv[sys.argv.index("--fs") + 1]) if "--fs" in sys.argv else 134
    render(job, color, cy, fs)
