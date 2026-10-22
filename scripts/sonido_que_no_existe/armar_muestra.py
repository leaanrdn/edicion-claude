"""Arma la MUESTRA de «EL SONIDO QUE NO EXISTE» (Mentra, motion IA) — pieza fuera del sistema de ads.

Tiempos del documento (sin voz todavía): 01 0-5 · 02 5-11 · 03 11-18 · 04 18-26 · 05 26-35 s.
Clips con poco movimiento (cámara lenta + fundidos de 0,5 s), títulos Red Hat Display 800 (blanco + acento
de la escena), subtítulos Poppins Regular, fichas de papers REALES (PubMed) en la 04, onda azul generada en la
05 y ondita flotante en la 01, música 08-Feedback-Dreams + pitido sutil y breve.

Uso:
  .venv-voz/Scripts/python.exe scripts/sonido_que_no_existe/armar_muestra.py <salida.mp4>
"""
import math
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import lamina_tipografia as L
import muestras_titulos as M

W, H, FPS, XF = 1080, 1920, 30, 0.5
DL = Path(r"C:/Users/user/Downloads")
BANCO = DL / "BANCO CLIPS MENTRA LABS"
STOCK = DL / "SONIDO-QUE-NO-EXISTE" / "stock"
MUSICA = DL / "MUESTRA-MUSICA-SONIDO-QUE-NO-EXISTE" / "08-Feedback-Dreams.mp3"
RH = (M.C2 / "RedHatDisplay[wght].ttf", 800)
FRIO = "eq=brightness=-0.02:saturation=0.85,colorbalance=bs=0.07:bm=0.03"

# (archivo, desde_s en el fuente, largo en la muestra, velocidad <1 = más lento, grade)
SEGMENTOS = [
    (STOCK / "e01b" / "pexels_8862328.mp4", 20.0, 5.0, 0.8, FRIO + ",eq=brightness=-0.05"),
    (BANCO / "oido/circulacion/r35-OID6_oido-a-oscuras.mp4", 0.0, 3.5, 0.9, ""),
    (STOCK / "e03a" / "pexels_16629709.mp4", 1.0, 2.5, 0.6, ""),
    (BANCO / "otros/varios/r65-ad1_nervio-pulso.mp4", 0.3, 2.5, 0.85, ""),
    (BANCO / "oido/circulacion/r71-ad5_light-flowing-into-ear.mp4", 0.4, 4.5, 0.9, ""),
    (STOCK / "e04b" / "pexels_26056271.mp4", 0.5, 8.0, 0.8, "eq=brightness=-0.04"),
    ("ONDA", 0.0, 9.0, 1.0, ""),
]

TITULOS = [  # (desde, hasta, renglones)
    (0.6, 4.6, [[("¿Y si el silencio", None)], [("no existiera?", None)]]),
    (5.4, 10.6, [[("Un sonido", None)], [("sin fuente externa.", L.ROJO)]]),
    (11.4, 17.6, [[("Tu ", None), ("cerebro", L.DORADO)], [("también escucha.", None)]]),
    (27.0, 34.4, [[("The science", None)], [("of sound.", None)]]),
]
SUBS = [  # (desde, hasta, texto) — tiempos del documento; se reajustan con la voz real
    (0.4, 4.8, "¿Y si te dijera que hay personas que nunca escuchan el silencio?"),
    (5.2, 7.9, "Aunque no haya ningún ruido alrededor,"),
    (7.9, 10.8, "pueden percibir un zumbido, un pitido o un sonido constante."),
    (11.2, 14.2, "Y lo más interesante es que no se trata solamente del oído."),
    (14.2, 17.8, "El cerebro también participa en cómo percibimos ese sonido."),
    (18.2, 19.9, "Se llama tinnitus."),
    (19.9, 25.8, "Y hace décadas que científicos de todo el mundo investigan cómo entenderlo y abordarlo."),
    (26.2, 34.0, "Porque entender lo que escuchamos es el primer paso para explorar nuevas posibilidades."),
]
PAPERS = [  # verificados en PubMed (Downloads/SONIDO-QUE-NO-EXISTE/_PAPERS-REALES.md)
    ("TRENDS IN NEUROSCIENCES · 2004", "The neuroscience of tinnitus", "Eggermont JJ, Roberts LE"),
    ("J SPEECH LANG HEAR RES · 2005", "General review of tinnitus: prevalence, mechanisms, effects, and management", "Henry JA, Dennis KC, Schechter MA"),
    ("THE JOURNAL OF NEUROSCIENCE · 2010", "Ringing ears: the neuroscience of tinnitus", "Roberts LE, Eggermont JJ, Caspary DM et al."),
    ("THE LANCET · 2013", "Tinnitus", "Baguley D, McFerran D, Hall D"),
    ("THE LANCET NEUROLOGY · 2013", "Tinnitus: causes and clinical management", "Langguth B, Kreuzer PM, Kleinjung T et al."),
    ("NEUROSCI BIOBEHAV REV · 2014", "An integrative model of auditory phantom perception", "De Ridder D, Vanneste S, Weisz N et al."),
    ("NATURE REVIEWS NEUROLOGY · 2016", "Maladaptive plasticity in tinnitus", "Shore SE, Roberts LE, Langguth B"),
]
T_PAPERS, PASO_PAPER = 18.5, 0.75
T_TINNITUS = 23.6


def ff(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], check=True)


# ---------- capas de texto (PNG RGBA a pantalla completa, con sombra difusa incluida) ----------
def con_sombra(capa, radio=16, fuerza=1.5):
    a = capa.split()[3].filter(ImageFilter.GaussianBlur(radio)).point(lambda v: min(255, int(v * fuerza)))
    sombra = Image.new("RGBA", capa.size, (0, 0, 0, 0))
    sombra.putalpha(a)
    return Image.alpha_composite(sombra, capa)


def png_titulo(renglones, ruta, size=104):
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    M.titulo(ImageDraw.Draw(capa), renglones, *RH, size)
    con_sombra(capa).save(ruta)


def png_sub(texto, ruta):
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    L.subtitulo(capa, texto)
    con_sombra(capa, 12, 1.3).save(ruta)


def png_firma(ruta):
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fm = M.cargar(RH[0], 44, 600)
    t, tr = "MENTRA LABS", 44 * 0.30
    L.escribir(ImageDraw.Draw(capa), ((W - L.ancho(fm, t, tr)) / 2, L.TITULO_Y + 2.7 * 104), t, fm, L.CIAN, tr)
    con_sombra(capa, 10, 1.2).save(ruta)


def png_paper(i, meta, titulo, autores, ruta):
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cw, pad = 760, 34
    fm = ImageFont.truetype(str(L.MONO), 22)
    ft = M.cargar(RH[0], 40, 700)
    fa = ImageFont.truetype(str(L.POP_R), 22)
    # renglones del título
    pal, ren, act = titulo.split(), [], ""
    for p in pal:
        if ft.getlength((act + " " + p).strip()) > cw - 2 * pad:
            ren.append(act)
            act = p
        else:
            act = (act + " " + p).strip()
    ren.append(act)
    ch = pad + 30 + len(ren) * 50 + 18 + 30 + pad
    card = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle([0, 0, cw - 1, ch - 1], radius=18, fill=(12, 18, 30, 225), outline=(67, 182, 225, 90), width=2)
    d.text((pad, pad), meta, font=fm, fill=(67, 182, 225, 230))
    for k, r in enumerate(ren):
        d.text((pad, pad + 34 + k * 50), r, font=ft, fill=L.BLANCO + (255,))
    d.text((pad, pad + 34 + len(ren) * 50 + 14), autores, font=fa, fill=(232, 237, 245, 170))
    ang = [-4, 3, -2, 4, -3, 2, -1][i]
    card = card.rotate(ang, expand=True, resample=Image.BICUBIC)
    # escalonadas alrededor del centro, dentro de la zona segura (y 330-1300)
    x = (W - card.width) // 2 + [-60, 50, -30, 70, -70, 40, 0][i]
    y = 380 + i * 115
    capa.alpha_composite(card, (max(0, x), y))
    con_sombra(capa, 20, 1.0).save(ruta)


def png_tinnitus(ruta):
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ren = [[("TINNITUS.", None)]]
    f = M.titulo(ImageDraw.Draw(glow), ren, *RH, 190, y=760)
    M.titulo(ImageDraw.Draw(capa), ren, *RH, f.size, y=760)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for r in (34, 12):
        a = glow.split()[3].filter(ImageFilter.GaussianBlur(r))
        g = Image.new("RGBA", (W, H), L.CIAN + (0,))
        g.putalpha(a)
        out = Image.alpha_composite(out, g)
    Image.alpha_composite(out, con_sombra(capa, 14, 0.8)).save(ruta)


# ---------- onda generada (escena 05) y ondita flotante (escena 01) ----------
def onda_frames(n, w, h, amp, lineas, fondo_negro, velocidad=0.6):
    xs = np.linspace(0, 1, w)
    env = np.sin(np.pi * xs) ** 1.4
    for f in range(n):
        t = f / FPS
        im = Image.new("RGBA", (w, h), (0, 0, 0, 255 if fondo_negro else 0))
        d = ImageDraw.Draw(im)
        for i in range(lineas):
            fase = t * velocidad * 2 * math.pi + i * 0.35
            y = h / 2 + amp * env * (0.65 * np.sin(2 * math.pi * 1.6 * xs + fase) + 0.35 * np.sin(2 * math.pi * 3.1 * xs - fase * 0.7))
            mezcla = i / max(1, lineas - 1)
            col = tuple(int(a + (b - a) * mezcla) for a, b in zip((10, 114, 171), (67, 182, 225)))
            alfa = int(255 * (0.25 + 0.75 * (1 - abs(mezcla - 0.5) * 2)))
            d.line(list(zip(xs * w, y)), fill=col + (alfa,), width=max(2, w // 360))
        glow = im.filter(ImageFilter.GaussianBlur(max(4, w // 80)))
        yield Image.alpha_composite(glow, im) if not fondo_negro else Image.alpha_composite(Image.new("RGBA", (w, h), (0, 0, 0, 255)), Image.alpha_composite(glow, im))


def render_onda(ruta, dur):
    n = int(dur * FPS)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", str(ruta)], stdin=subprocess.PIPE)
    for im in onda_frames(n, W, H, 260, 18, True, 0.35):
        p.stdin.write(im.tobytes())
    p.stdin.close()
    p.wait()


def render_ondita(ruta, dur):
    n = int(dur * FPS)
    w, h = 420, 160
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{w}x{h}", "-r", str(FPS),
                          "-i", "-", "-c:v", "png", str(ruta)], stdin=subprocess.PIPE)
    for im in onda_frames(n, w, h, 34, 6, False, 0.5):
        p.stdin.write(im.tobytes())
    p.stdin.close()
    p.wait()


# ---------- audio ----------
def pitido(ruta):
    """Pitido sutil y breve: 2,2 kHz, 0,7 s, con fundidos, a −30 dBFS (el documento pide nada agudo ni intenso)."""
    ff("-f", "lavfi", "-i", "sine=frequency=2200:duration=0.7:sample_rate=48000",
       "-af", "volume=-30dB,afade=t=in:d=0.2,afade=t=out:st=0.35:d=0.35", "-ac", "2", ruta)


def main():
    salida = Path(sys.argv[1])
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        # 1) segmentos normalizados (cada uno dura su largo + XF para el fundido, salvo el último)
        segs = []
        for i, (src, desde, largo, vel, grade) in enumerate(SEGMENTOS):
            dur = largo + (XF if i < len(SEGMENTOS) - 1 else 0)
            out = tmp / f"s{i}.mp4"
            if src == "ONDA":
                render_onda(out, dur)
            else:
                vf = (f"setpts=PTS/{vel},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}"
                      + (f",{grade}" if grade else "") + f",trim=duration={dur},setpts=PTS-STARTPTS,format=yuv420p")
                ff("-ss", desde, "-i", src, "-an", "-vf", vf, "-c:v", "libx264", "-crf", "18", out)
            segs.append((out, largo))
        # 2) cadena de fundidos
        args, fc, prev, t = [], [], "0:v", 0.0
        for i, (p, largo) in enumerate(segs):
            args += ["-i", p]
        for i in range(1, len(segs)):
            t += segs[i - 1][1]
            lab = f"x{i}"
            fc.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={XF}:offset={t - XF / 2 + 0:.3f}[{lab}]")
            prev = lab
        base = tmp / "base.mp4"
        ff(*args, "-filter_complex", ";".join(fc), "-map", f"[{prev}]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", base)

        # 3) capas: (png o video, desde, hasta, fundido)
        # degradé oscuro en la franja de los subtítulos (sin caja): legibles sobre fondos claros (escena 03)
        grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dg = ImageDraw.Draw(grad)
        for y in range(1150, H):
            dg.line([(0, y), (W, y)], fill=(0, 0, 0, int(170 * min(1, (y - 1150) / 300))))
        pg = tmp / "grad.png"
        grad.save(pg)
        capas = [(pg, 0.0, 35.0, 0.01)]
        for k, (a, b, ren) in enumerate(TITULOS):
            p = tmp / f"t{k}.png"
            png_titulo(ren, p)
            capas.append((p, a, b, 0.5))
        for k, (a, b, txt) in enumerate(SUBS):
            p = tmp / f"u{k}.png"
            png_sub(txt, p)
            capas.append((p, a, b, 0.25))
        for i, (meta, tit, au) in enumerate(PAPERS):
            p = tmp / f"p{i}.png"
            png_paper(i, meta, tit, au, p)
            capas.append((p, T_PAPERS + i * PASO_PAPER, T_TINNITUS + 0.6, 0.35))
        p = tmp / "tinn.png"
        png_tinnitus(p)
        capas.append((p, T_TINNITUS, 25.8, 0.6))
        p = tmp / "firma.png"
        png_firma(p)
        capas.append((p, 28.0, 34.4, 0.6))
        ondita = tmp / "ondita.mov"
        render_ondita(ondita, 3.6)

        args = ["-i", base]
        fc, prev = [], "0:v"
        for k, (p, a, b, fd) in enumerate(capas):
            args += ["-loop", "1", "-t", f"{b + 0.1:.2f}", "-i", p]
            fc.append(f"[{k + 1}:v]format=rgba,fade=t=in:st={a}:d={fd}:alpha=1,fade=t=out:st={b - fd:.2f}:d={fd}:alpha=1[c{k}]")
            fc.append(f"[{prev}][c{k}]overlay=0:0:enable='between(t,{a},{b})'[o{k}]")
            prev = f"o{k}"
        n = len(capas) + 1
        args += ["-itsoffset", "1.0", "-i", ondita]
        fc.append(f"[{n}:v]format=rgba,fade=t=in:st=1.0:d=0.8:alpha=1,fade=t=out:st=3.8:d=0.8:alpha=1[ow]")
        fc.append(f"[{prev}][ow]overlay=600:620:enable='between(t,1.0,4.6)',fade=t=out:st=34.4:d=0.6[v]")
        video = tmp / "video.mp4"
        ff(*args, "-filter_complex", ";".join(fc), "-map", "[v]", "-t", "35", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", video)

        # 4) audio: música desde 0 (nace casi del silencio) + pitido en 1,0 s, fundido final
        bip = tmp / "bip.wav"
        pitido(bip)
        ff("-i", video, "-i", MUSICA, "-i", bip, "-filter_complex",
           "[1:a]atrim=0:35,asetpts=PTS-STARTPTS,loudnorm=I=-20:TP=-2,afade=t=out:st=32.5:d=2.5[m];"
           "[2:a]adelay=1000|1000[b];[m][b]amix=inputs=2:normalize=0[a]",
           "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", salida)
    print("ok", salida)


if __name__ == "__main__":
    main()
