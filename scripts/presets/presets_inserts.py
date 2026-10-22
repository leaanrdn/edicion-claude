# -*- coding: utf-8 -*-
"""presets_inserts.py — los presets de INSERTS de la referencia videomm.mp4, como capas.

Cuatro presets, cada uno medido plano a plano en `analisis/REF-videomm-PLANO-A-PLANO.md`
(parámetros y de qué plano sale cada número: `presets_inserts.json`; doc:
`analisis/PRESETS-VIDEOMM-INSERTS.md`):

  cascada_comentarios   P6      cards de comentario que entran con pop+rebote de arriba hacia abajo
                                mientras el a-roll hace zoom-in. ⛔ EXCEPCIÓN declarada: tapa la cara
                                y el subtítulo (hasta ~66 % del cuadro), como la referencia.
                                Corre en DOS fases (28-09): el zoom en antes_subs (sobre av_nosubs, así
                                el sub no crece) y las cards en despues_subs (sin zoom).
  captura_temario       P15     captura/lista a PANTALLA COMPLETA con scroll vertical (0,695 altos/s).
  pantallas_typewriter  P22-25  pantallas por mención + buscador que tipea a 6 car/s.
  texto_detras_sujeto   P8-P10  palabra grande DETRÁS de la persona (máscara rembg cuadro a cuadro).

Cómo se pide por pieza — en `<edit>/job.json`:
    "presets_inserts": [
      {"preset": "cascada_comentarios", "desde": "los comentarios", "hasta": "entró",
       "assets": ["cards/c1.png", ...]  |  "comentarios": [{"nombre": "...", "texto": "..."}, ...]},
      {"preset": "texto_detras_sujeto", "desde": "un curso", "texto": "UN CURSO DE IA",
       "texto_chico": "Por fin", "chico_desde": "fin", "color": "dorado"}
    ]
  desde/hasta = palabras (o frase) del timeline, o segundos. El tramo va del INICIO de «desde» al
  inicio de la palabra que sigue a «hasta» (fin de la idea). `ocurrencia` si la frase se repite.

Comandos (dos fases, EN ESTE ORDEN, por dónde cae en el pipeline):
    1) python scripts/presets/presets_inserts.py <edit/> --fase antes_subs
        → sobre av_nosubs.mp4: texto_detras_sujeto (el sub queda arriba de todo) y el ZOOM de
          cascada_comentarios (el sub, quemado después, no crece; el regreso a 100 % se alinea al corte de
          plano más cercano si está a ≤ zoom_regreso_max_s del fin del tramo).
    2) python editar.py <T> <pieza> --desde subs
    3) python scripts/presets/presets_inserts.py <edit/> --fase despues_subs
        → sobre final_txt.mp4 (o final.mp4 si no hay cartel), ANTES de la luz de fx_pass: las CARDS de
          cascada_comentarios (sin zoom), captura_temario, pantallas_typewriter.
  Escribe en el MISMO archivo; el original queda en `<edit>/_presets/<archivo>.sin_presets.mp4` y
  re-correr parte de ese original (no aplica dos veces). Un solo preset a mano:
    python scripts/presets/presets_inserts.py --entrada X.mp4 --salida Y.mp4 --timeline timeline.json
        --spec '{"preset": "...", "desde": "...", ...}'
"""
import argparse, json, math, os, re, shutil, subprocess, sys, time, unicodedata
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path.home() / ".claude/skills/edicion-aroll"))
from venc import venc  # noqa: E402

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
CFG = json.loads((AQUI / "presets_inserts.json").read_text(encoding="utf-8"))
REF_W, REF_H = CFG["ref_wh"]
MATRIZ = "bt709"
COLOR_TAGS = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
COLORES = {"amarillo": "#FFFF00", "dorado": "#E09C24", "blanco": "#FFFFFF"}   # 29-09: acento = amarillo del karaoke; dorado sin uso


def fuente(rel, size):
    return ImageFont.truetype(str(RAIZ / rel), int(size))


def hex_rgb(c):
    c = COLORES.get(c, c).lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


# ───────────────────────────── video ─────────────────────────────
def probe(src):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,r_frame_rate:format=start_time", "-of", "json", str(src)],
                       capture_output=True, text=True, check=True)
    d = json.loads(r.stdout)
    s = d["streams"][0]
    num, den = s["r_frame_rate"].split("/")
    st = float(d.get("format", {}).get("start_time", 0) or 0)
    return s["width"], s["height"], float(num) / float(den), s["r_frame_rate"], st


def leer_cuadros(src, n0, n1, W, H, fps, st=0.0):
    """Cuadros n0..n1-1 exactos (rgb24, matriz bt709 ida y vuelta = identidad)."""
    ss0 = max(0.0, n0 / fps - 1.0)
    a, b = st + (n0 - 0.5) / fps, st + (n1 - 0.5) / fps
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{ss0:.4f}", "-copyts", "-i", str(src), "-vf",
           f"select='between(t,{a:.5f},{b:.5f})',scale=in_color_matrix={MATRIZ}:in_range=tv,format=rgb24",
           "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    fb = W * H * 3
    k = 0
    while k < n1 - n0:
        buf = p.stdout.read(fb)
        if len(buf) < fb:
            break
        yield np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        k += 1
    p.stdout.close(); p.wait()
    if k != n1 - n0:
        raise SystemExit(f"!! leí {k} cuadros de {n1 - n0} en {src}")


def escribir_segmento(cuadros, out, W, H, fps_str):
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", fps_str, "-i", "-", "-vf",
                            f"scale=out_color_matrix={MATRIZ}:out_range=tv,format=yuv420p",
                            *venc(12), *COLOR_TAGS, str(out)], stdin=subprocess.PIPE)
    n = 0
    for fr in cuadros:
        enc.stdin.write(np.ascontiguousarray(fr, np.uint8).tobytes()); n += 1
    enc.stdin.close(); enc.wait()
    if enc.returncode:
        raise SystemExit(f"!! falló el encode de {out}")
    return n


def empalmar(src, segmentos, out, fps, st=0.0):
    """Pega cada segmento (ruta, n0) sobre el video en su cuadro exacto. Audio copiado."""
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src)]
    for s, _ in segmentos:
        cmd += ["-i", str(s)]
    fc, last = [], "0:v"
    for i, (_, n0) in enumerate(segmentos, 1):
        # 28-09: «+0.5» = redondeo. setpts TRUNCA a entero de TB: 1690/30 s daba 1 tick ANTES del cuadro del
        # video y el overlay (eof_action=pass) soltaba el ÚLTIMO cuadro del segmento → 1 cuadro sin el preset
        # (medido en texto_detras_sujeto_frase: cuadro 1771 sin texto). Con n0/fps exacto en ticks no pasaba.
        fc.append(f"[{i}:v]setpts=PTS-STARTPTS+{st + n0 / fps:.9f}/TB+0.5[s{i}]")
        fc.append(f"[{last}][s{i}]overlay=eof_action=pass:repeatlast=0[v{i}]")
        last = f"v{i}"
    cmd += ["-filter_complex", ";".join(fc), "-map", f"[{last}]", "-map", "0:a?", "-c:a", "copy",
            *venc(18), "-pix_fmt", "yuv420p", *COLOR_TAGS, "-movflags", "+faststart", str(out)]
    r = subprocess.run(cmd)
    if r.returncode:
        raise SystemExit("!! falló el empalme")


# ───────────────────────────── palabras ─────────────────────────────
def norm(s):
    s = unicodedata.normalize("NFD", str(s).lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]+", " ", s).strip()


def buscar(words, frase, desde_i=0, ocurrencia=1):
    toks = norm(frase).split()
    W = [norm(w["text"]) for w in words]
    vistas = 0
    for i in range(desde_i, len(W) - len(toks) + 1):
        if all(W[i + k] == toks[k] for k in range(len(toks))):
            vistas += 1
            if vistas == ocurrencia:
                return i, i + len(toks) - 1
    raise SystemExit(f"!! no encuentro «{frase}» en el timeline (desde la palabra {desde_i})")


def instante(words, x, desde_i=0):
    """Segundos (número) o inicio de la frase x."""
    if isinstance(x, (int, float)):
        return float(x)
    return words[buscar(words, x, desde_i)[0]]["s"]


def tramo(words, spec):
    d, h = spec["desde"], spec.get("hasta")
    if isinstance(d, (int, float)):
        t0, i0, j = float(d), 0, None
    else:
        i0, j = buscar(words, d, 0, spec.get("ocurrencia", 1))
        t0 = words[i0]["s"]
    if isinstance(h, (int, float)):
        return t0, float(h), i0
    if h is not None:
        _, j = buscar(words, h, i0)
    if j is None:
        raise SystemExit("!! «desde» en segundos pide «hasta» en segundos")
    t1 = words[j + 1]["s"] if j + 1 < len(words) else words[j]["e"] + 0.15
    return t0, t1, i0


# ───────────────────────────── cards de comentario ─────────────────────────────
def tarjeta_comentario(nombre, texto, ancho, likes=None):
    """Card blanca redondeada (avatar · nombre · texto gris · corazón), RGBA con sombra."""
    esc = ancho / 680.0
    pad = int(34 * esc)
    f_nom = fuente("fonts/Montserrat/static/Montserrat-Bold.ttf", 34 * esc)
    f_txt = fuente("fonts/Montserrat/static/Montserrat-Medium.ttf", 36 * esc)
    av = int(78 * esc)
    x_txt = pad + av + int(22 * esc)
    maxw = ancho - x_txt - pad
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    lineas, cur = [], ""
    for w in texto.split():
        prueba = (cur + " " + w).strip()
        if tmp.textlength(prueba, font=f_txt) <= maxw:
            cur = prueba
        else:
            lineas.append(cur); cur = w
    if cur:
        lineas.append(cur)
    lh = int(48 * esc)
    alto = pad + int(46 * esc) + lh * len(lineas) + int(56 * esc) + pad
    sh = int(18 * esc)
    im = Image.new("RGBA", (ancho + 2 * sh, alto + 2 * sh), (0, 0, 0, 0))
    sombra = Image.new("L", im.size, 0)
    ImageDraw.Draw(sombra).rounded_rectangle([sh, sh + int(6 * esc), sh + ancho, sh + alto + int(6 * esc)],
                                             radius=int(30 * esc), fill=90)
    sombra = sombra.filter(ImageFilter.GaussianBlur(sh * 0.6))
    im.paste((0, 0, 0, 255), (0, 0), sombra)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([sh, sh, sh + ancho, sh + alto], radius=int(30 * esc), fill=(255, 255, 255, 255))
    h = sum(ord(c) for c in nombre)
    tono = [(233, 150, 122), (120, 170, 220), (150, 200, 140), (210, 160, 210), (240, 196, 110)][h % 5]
    d.ellipse([sh + pad, sh + pad, sh + pad + av, sh + pad + av], fill=tono)
    ini = nombre.strip()[:1].upper()
    fi = fuente("fonts/Montserrat/static/Montserrat-Bold.ttf", av * 0.5)
    d.text((sh + pad + av / 2, sh + pad + av / 2), ini, font=fi, fill=(255, 255, 255), anchor="mm")
    d.text((sh + x_txt, sh + pad), nombre, font=f_nom, fill=(38, 38, 38))
    y = sh + pad + int(46 * esc)
    for ln in lineas:
        d.text((sh + x_txt, y), ln, font=f_txt, fill=(96, 96, 96)); y += lh
    # corazón + likes
    cx, cy, r = sh + x_txt + int(14 * esc), y + int(26 * esc), int(12 * esc)
    d.ellipse([cx - 2 * r, cy - r, cx, cy + r * 0.6], fill=(232, 60, 80))
    d.ellipse([cx, cy - r, cx + 2 * r, cy + r * 0.6], fill=(232, 60, 80))
    d.polygon([(cx - 2 * r + 1, cy), (cx + 2 * r - 1, cy), (cx, cy + 2 * r)], fill=(232, 60, 80))
    d.text((cx + 3 * r, cy - int(2 * esc)), str(likes if likes is not None else 3 + h % 40),
           font=f_nom, fill=(140, 140, 140), anchor="lm")
    return im


# ───────────────────────────── presets ─────────────────────────────
def ease_out_cubic(x):
    return 1 - (1 - x) ** 3


def ease_io(x):
    return 0.5 - 0.5 * math.cos(math.pi * x)


def cortes_de_timeline(tl):
    """Tiempos de SALIDA de los cortes de plano entre takes (costuras): `salto_plano` si el aire cruzó
    el cambio de plano, si no el fin del take. Los recortes internos de un take (jump cuts) no cuentan."""
    tk = tl.get("takes") or []
    return sorted({round(float(t.get("salto_plano") or t["out1"]), 3) for t in tk[:-1]})


def alinear_a_corte(t1, cortes, tope):
    """El corte más cercano a t1 si está a ≤ tope s; si no, t1 tal cual. → (t, corte|None)."""
    c = min(cortes or [], key=lambda x: abs(x - t1), default=None)
    return (c, c) if c is not None and abs(c - t1) <= tope + 1e-6 else (t1, None)


def specs_fase(specs, fase):
    """Los specs que corren en cada fase. `cascada_comentarios` se parte en dos (28-09, Leandro: «el zoom
    no agranda el subtítulo»): su ZOOM va en `antes_subs` (sobre av_nosubs, preset interno
    `cascada_comentarios_zoom`) y sus CARDS en `despues_subs` (sin zoom)."""
    out = []
    for s in specs:
        if s["preset"] == "cascada_comentarios" and fase == "antes_subs":
            if s.get("zoom_pct_por_s", CFG["cascada_comentarios"]["zoom_pct_por_s"]):
                out.append(dict(s, preset="cascada_comentarios_zoom"))
        elif CFG.get(s["preset"], {}).get("fase") == fase:
            out.append(s)
    return out


class CascadaZoom:
    """P6, fase ANTES de subs: zoom-in lineal del a-roll (sin subtítulo: el sub, quemado después, no crece).
    El tramo termina en el corte de plano más cercano al fin de la idea si está a ≤ zoom_regreso_max_s
    (así el regreso a 100 % cae en el corte, como en la ref); si no hay, vuelve a 100 % de golpe en t1."""
    usa_fuente = True

    def __init__(self, spec, W, H, dur, base_dir):
        P = CFG["cascada_comentarios"]
        sx, sy = W / REF_W, H / REF_H
        self.W, self.H = W, H
        self.zoom = spec.get("zoom_pct_por_s", P["zoom_pct_por_s"]) / 100.0
        self.ax, self.ay = P["zoom_ancla_ref"][0] * sx, P["zoom_ancla_ref"][1] * sy
        self.dur = dur

    def z(self, t):
        return 1.0 + self.zoom * t

    def cuadro(self, fr, t):
        z = self.z(t)
        if z <= 1.0001:
            return fr
        l, tp = self.ax - self.ax / z, self.ay - self.ay / z
        im = Image.fromarray(fr).resize((self.W, self.H), Image.BICUBIC, box=(l, tp, l + self.W / z, tp + self.H / z))
        return np.asarray(im)


class Cascada:
    """P6, fase DESPUÉS de subs: cards de arriba hacia abajo, pop desde su centro 20→106→100 %.
    El zoom del a-roll NO va acá (28-09): lo hace `CascadaZoom` en la fase antes_subs."""
    usa_fuente = True

    def __init__(self, spec, W, H, dur, base_dir):
        P = self.P = CFG["cascada_comentarios"]
        sx, sy = W / REF_W, H / REF_H
        self.W, self.H = W, H
        slots = P["slots_ref"]
        cards = []
        if spec.get("comentarios"):
            for i, c in enumerate(spec["comentarios"][:len(slots)]):
                x0, _, x1, _ = slots[i]
                cards.append(tarjeta_comentario(c["nombre"], c["texto"], int((x1 - x0) * sx), c.get("likes")))
        else:
            for a in spec["assets"][:len(slots)]:
                cards.append(Image.open(Path(base_dir, a)).convert("RGBA"))
        ent = P["entradas_ref_s"]
        # ritmo de la ref sin estirar; sólo se COMPRIME si el tramo es más corto que el plano de la ref
        f = min(1.0, dur / P["dur_ref_s"]) if spec.get("ritmo", "ref") == "ref" else dur / P["dur_ref_s"]
        self.items = []
        for i, im in enumerate(cards):
            x0, y0, x1, _ = slots[i]
            w = int(round((x1 - x0) * sx))
            h = int(round(im.height * w / im.width))
            im = im.resize((w, h), Image.LANCZOS)
            fps = spec.get("_fps", 30.0)  # la entrada cae EN un cuadro: el 1er cuadro visible es el 20 %
            te = math.ceil(ent[i] * f * fps - 1e-6) / fps
            self.items.append({"im": im, "cx": x0 * sx + w / 2, "cy": y0 * sy + h / 2, "te": te})

    def escala(self, t):
        s0, sp, sf = self.P["pop_escala"]
        tu, ta = self.P["pop_subida_s"], self.P["pop_asiento_s"]
        if t < 0:
            return 0.0
        if t < tu:
            return s0 + (sp - s0) * ease_out_cubic(t / tu)
        if t < tu + ta:
            return sp + (sf - sp) * ease_io((t - tu) / ta)
        return sf

    def pegar_cards(self, base, t, solo=None):
        for i, it in enumerate(self.items):
            if solo is not None and i != solo:
                continue
            s = self.escala(t - it["te"])
            if s <= 0:
                continue
            cw, ch = max(2, round(it["im"].width * s)), max(2, round(it["im"].height * s))
            r = it["im"].resize((cw, ch), Image.LANCZOS)
            base.paste(r, (round(it["cx"] - cw / 2), round(it["cy"] - ch / 2)), r)
        return base

    def cuadro(self, fr, t):
        return np.asarray(self.pegar_cards(Image.fromarray(fr), t))


class Captura:
    """P15. Imagen alta a pantalla completa con scroll vertical a 0,695 altos/s."""
    usa_fuente = False

    def __init__(self, spec, W, H, dur, base_dir):
        P = CFG["captura_temario"]
        im = Image.open(Path(base_dir, spec["assets"][0])).convert("RGB")
        im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
        if im.height < H:
            lienzo = Image.new("RGB", (W, H), im.getpixel((5, im.height - 5))); lienzo.paste(im, (0, 0)); im = lienzo
        self.im, self.W, self.H = im, W, H
        v = spec.get("scroll_altos_por_s", P["scroll_altos_por_s"]) * H
        tope = (im.height - H) / max(dur, 1e-6)
        if v > tope:
            print(f"   ⚠ captura_temario: la imagen no alcanza para {v:.0f} px/s en {dur:.2f} s → {tope:.0f} px/s "
                  f"(hace falta una imagen de {round(H + v * dur)} px de alto a {W} de ancho)")
            v = tope
        if dur > P["max_dur_s"]:
            print(f"   ⚠ captura_temario: {dur:.2f} s a pantalla completa (regla de la casa: ≤ {P['max_dur_s']} s)")
        self.v, self.y0 = v, spec.get("y_inicio", 0)

    def cuadro(self, fr, t):
        y = int(round(min(self.y0 + self.v * t, self.im.height - self.H)))
        return np.asarray(self.im.crop((0, y, self.W, y + self.H)))


class Typewriter:
    """P22-P25. Pantallas estáticas (una por mención) y después el buscador que tipea a 6 car/s."""
    usa_fuente = False

    def __init__(self, spec, W, H, dur, base_dir, words=None, t0=0.0):
        P = self.P = CFG["pantallas_typewriter"]
        self.W, self.H = W, H
        sx, sy = W / REF_W, H / REF_H
        self.texto = spec["texto"]
        self.pantallas = []
        for a in spec.get("assets", []):
            im = Image.open(Path(base_dir, a)).convert("RGB")
            k = max(W / im.width, H / im.height)
            im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
            l, tp = (im.width - W) // 2, (im.height - H) // 2
            self.pantallas.append(np.asarray(im.crop((l, tp, l + W, tp + H))))
        self.t_tw = 0.0
        if self.pantallas:
            if "typewriter_desde" not in spec:
                raise SystemExit("!! pantallas_typewriter con pantallas pide «typewriter_desde» (la palabra del buscador)")
            self.t_tw = instante(words, spec["typewriter_desde"]) - t0
        cps = self.cps = spec.get("car_por_s", P["car_por_s"])
        dur_tw = dur - self.t_tw
        self.n_tip = min(len(self.texto), max(1, round(dur_tw * cps)))
        self.pref = self.texto[:len(self.texto) - self.n_tip]
        x0, y0, _, y1 = P["texto_caja_ref"]
        self.tx, self.ty0, self.ty1 = x0 * sx, y0 * sy, y1 * sy
        alto = self.ty1 - self.ty0
        size = alto
        for _ in range(12):  # alto de tinta de «son gratis» (asc+desc) = 53 px de la ref
            f = fuente("fonts/Montserrat/static/Montserrat-Medium.ttf", size)
            bb = f.getbbox("son gratis")
            size *= alto / max(1, bb[3] - bb[1])
        self.base_y = self.ty0 - f.getbbox("son gratis", anchor="ls")[1]
        self.f = fuente("fonts/Montserrat/static/Montserrat-Medium.ttf", size)
        self.fs = fuente("fonts/Montserrat/static/Montserrat-Medium.ttf", size * 0.62)
        base = Image.new("RGB", (W, H), tuple(P["fondo"]))
        d = ImageDraw.Draw(base)
        pad = alto * 0.55
        self.barra = [24 * sx, self.ty0 - pad, W - 24 * sx, self.ty1 + pad]
        d.rounded_rectangle(self.barra, radius=(self.barra[3] - self.barra[1]) / 2, fill=(255, 255, 255),
                            outline=(214, 214, 214), width=max(2, int(3 * sx)))
        sug = spec.get("sugerencias") or [self.texto + s for s in ["", " hoy", " a domicilio", " opiniones"]]
        y = self.barra[3] + alto * 0.9
        for s in sug[:P["sugerencias"]]:
            r = alto * 0.22
            cx, cy = self.tx + r, y + alto * 0.35
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(150, 150, 150), width=max(2, int(2 * sx)))
            d.line([cx + r * 0.7, cy + r * 0.7, cx + r * 1.6, cy + r * 1.6], fill=(150, 150, 150), width=max(2, int(2 * sx)))
            d.text((self.tx + alto * 0.9, cy), s, font=self.fs, fill=(70, 70, 70), anchor="lm")
            y += alto * 1.25
        self.fondo = base
        self.blanco = np.full((H, W, 3), 255, np.uint8)

    def cuadro(self, fr, t):
        if t < self.t_tw:
            k = min(len(self.pantallas) - 1, int(t / (self.t_tw / len(self.pantallas))))
            return self.pantallas[k]
        t -= self.t_tw
        if t < self.P["blanco_inicial_s"]:
            return self.blanco
        k = min(self.n_tip, int(t * self.cps + 1e-6))
        s = self.pref + self.texto[len(self.pref):len(self.pref) + k]
        im = self.fondo.copy()
        d = ImageDraw.Draw(im)
        d.text((self.tx, self.base_y), s, font=self.f, fill=(32, 33, 36), anchor="ls")
        escribiendo = k < self.n_tip
        per = self.P["cursor_periodo_s"]
        if escribiendo or (t % per) < per / 2:
            xc = self.tx + d.textlength(s, font=self.f) + 4
            d.line([xc, self.ty0 - 4, xc, self.ty1 + 4], fill=(26, 115, 232), width=max(2, int(self.W / 360)))
        return np.asarray(im)


class TextoDetras:
    """P8-P10. Palabra grande entre el fondo y la persona (máscara rembg por cuadro)."""
    usa_fuente = True

    def __init__(self, spec, W, H, dur, base_dir, words=None, t0=0.0, primer_cuadro=None, cuadros_muestra=None):
        P = self.P = CFG["texto_detras_sujeto"]
        from rembg import new_session
        self.sess = new_session(spec.get("matte_modelo", P["matte_modelo"]))
        self.W, self.H = W, H
        sx, sy = W / REF_W, H / REF_H
        self.color = np.array(hex_rgb(spec.get("color", P["color_acento"])), np.float32)
        self.texto = texto = spec["texto"].upper()
        # 29-09 (Leandro, reel 18-19): «remover 'un curso de ia'… pero el 'MENTRA' (como plantilla modificable en texto)
        # me gusta como GDR 2 para nombrar palabras fuertes importantes de la oración» → UNA palabra; la frase, retirada
        if len(texto.split()) > 1 and not spec.get("frase_declarada"):
            raise SystemExit(f"!! texto_detras_sujeto «{texto}»: desde el 29-09 es UNA palabra fuerte de la oración "
                             "(la frase tipo «UN CURSO DE IA» se retiró). \"frase_declarada\": true sólo si Leandro la pide")
        self.fpath = spec.get("fuente", P["fuente"])
        x0, y0, x1, y1 = P["caja_letras_ref"]
        g = lambda k: spec.get(k, P[k])  # noqa: E731
        # ── tamaño (28-09, Leandro: «mientras que no sea al límite del ancho de pantalla, y no sea demasiado
        #    chica para que no sea ilegible por el talking-head sobrepuesto»; y después, sobre «UN CURSO DE IA»
        #    rechazado: «las que tenga el video referencia» → todo texto de la ref entra COMO en la ref: un
        #    renglón, letra desde la de la ref (5,6 %); el 12 % queda como PREFERIDO cuando el texto cabe)
        alto_ref = (y1 - y0) * sy
        s_ref = self._size_para_alto(alto_ref, alto_ref)
        margen = g("margen_lateral_frac") * W
        ancho_max = min(g("ancho_max_frac") * W, W - 2 * margen)
        alto_min = g("alto_min_frac") * H
        tap_max = g("tapado_max")

        def s_de_alto(alto):
            s = self._size_para_alto(alto, s_ref)
            while self._wh(s)[1] < alto:  # el hinting deja la letra 1 px corta: se sube hasta cumplir
                s *= 1.004
            return s
        s_min = s_de_alto(alto_min)
        s_max = s_ref * ancho_max / self._wh(s_ref)[0]
        s_max = s_max * ancho_max / self._wh(s_max)[0]  # refinado (el ancho no es lineal exacto por el hinting)
        if self._wh(s_min)[0] > ancho_max:
            raise SystemExit(f"!! texto_detras_sujeto: «{texto}» no entra ni con la letra de la referencia "
                             f"({alto_min:.0f} px = {g('alto_min_frac'):.1%} del alto): mide "
                             f"{self._wh(s_min)[0] / W:.0%} del ancho (tope {ancho_max / W:.0%}). "
                             f"Acortar el texto (no se renderiza).")
        s_pref = s_ref
        w_ref = self._wh(s_ref)[0]
        if w_ref < g("ancho_min_frac") * W:  # palabra corta: se agranda hasta el ancho de la ref (63,6 %), alto ≤ 2,4×
            s_pref *= min(g("ancho_min_frac") * W / w_ref, 2.4)
        self.modo_tamano = g("tamano")
        if self.modo_tamano == "legible":  # el 12 % de Leandro donde el texto cabe; si no, lo más grande que entre
            s_pref = max(s_pref, s_de_alto(g("alto_legible_frac") * H))
        s_pref = min(max(s_pref, s_min), s_max)
        # tamaños a probar: el preferido primero, después alternando hacia arriba/abajo dentro de [mín, máx]
        tams = [s_pref]
        for k in range(1, 12):
            for s in (s_pref * (1 + 0.06 * k), s_pref * (1 - 0.06 * k)):
                if s_min - 1e-6 <= s <= s_max + 1e-6:
                    tams.append(s)
        tams += [s_min, s_max]
        # máscaras de la persona en varios cuadros del tramo (1º, medio, último): el tapado se toma en el PEOR
        cuadros = cuadros_muestra or ([primer_cuadro] if primer_cuadro is not None else [])
        mas = [self.mascara(fr)[::2, ::2] for fr in cuadros]
        self.y_ref = y0 * sy
        pos = spec.get("posicion", P["posicion"])
        if isinstance(pos, (int, float)):
            ys = [float(pos)]
        elif pos == "auto" and mas:
            ys = list(range(int(0.10 * H), int(0.55 * H), 6))
        else:
            ys = [self.y_ref]
        obj = g("tapado_objetivo")
        elegido, peor_visto = None, None
        for s in tams:
            f = fuente(self.fpath, s)
            bb = f.getbbox(texto)
            wt = bb[2] - bb[0]
            libre = max(0.0, (W - 2 * margen - wt) / 2)  # cuánto se puede correr el texto sin salir del margen
            dxs = sorted({0.0, libre * 0.5, -libre * 0.5, libre, -libre}, key=abs)
            cands = []
            for dx in dxs:
                capa = self._capa(f, bb, dx)
                c2 = capa[::2, ::2]
                tot, h2 = c2.sum(), c2.shape[0]
                for yy in ys:
                    y2 = int(round(yy / 2))
                    if not mas:
                        fr_ = [0.0]
                    else:
                        fr_ = [float((c2[:max(0, min(h2, m.shape[0] - y2))] * m[y2:y2 + h2]).sum() / tot) for m in mas]
                    peor = max(fr_)
                    if peor_visto is None or peor < peor_visto[0]:
                        peor_visto = (peor, s, yy, dx)
                    if peor <= tap_max:
                        cands.append((abs(peor - obj) + abs(dx) / W * 0.1, yy, dx, peor, min(fr_)))
            if cands:
                sc, yy, dx, peor, mejor1 = min(cands)
                if pos == "auto" and mas and max(c[3] for c in cands) <= 0.02:
                    yy, dx = self.y_ref, 0.0  # no hay persona a la altura del texto: la y de la ref
                elegido = (s, yy, dx, peor)
                break
        if elegido is None:
            p, s, yy, dx = peor_visto
            raise SystemExit(f"!! texto_detras_sujeto: «{texto}» queda ilegible: en el mejor lugar probado "
                             f"(letra {self._wh(s)[1] / H:.1%} del alto, y={yy:.0f}, corrido {dx:+.0f} px) la persona "
                             f"tapa el {p:.0%} de las letras (tope {tap_max:.0%}). Cambiar de tramo, de texto o "
                             f"«posicion» (no se renderiza).")
        s, self.y, self.dx, self.tapado_peor_muestra = elegido
        f = fuente(self.fpath, s)
        bb = f.getbbox(texto)
        self.capa = self._capa(f, bb, self.dx)
        self.alto_txt = bb[3] - bb[1]
        self.tapado_1er_cuadro = round(self.tapado_peor_muestra, 3)
        xs = np.where((self.capa > 0.5).any(axis=0))[0]
        self.medidas = {"alto_letra_frac": round(self.alto_txt / H, 4), "ancho_frac": round((xs[-1] - xs[0] + 1) / W, 4),
                        "margen_izq_frac": round(xs[0] / W, 4), "margen_der_frac": round((W - 1 - xs[-1]) / W, 4),
                        "tapado_peor_en_muestra": round(self.tapado_peor_muestra, 3), "y": round(self.y), "dx": round(self.dx),
                        "tamanos_probados_hasta_elegir": tams.index(s) + 1, "modo_tamano": self.modo_tamano,
                        "alto_letra_px": int(self.alto_txt), "limitado_por_ancho": bool(s >= s_max - 1e-6)}
        self.tapado_por_cuadro = []
        self.t_in = (instante(words, spec["grande_desde"]) - t0 if spec.get("grande_desde") else 0.0) + \
            spec.get("retardo_s", P["retardo_s"])
        self.fade = spec.get("fade_alfa_cuadros", [0.79, 1.0])  # nivel 144/182 al 1er cuadro, pleno al 2º
        self.sub_px, self.sub_s = P["subida_ref_px"] * sy, P["subida_s"]
        self.chico = None
        if spec.get("texto_chico"):
            cx0, cy0, cx1, cy1 = P["chico_caja_ref"]
            fc = fuente(P["chico_fuente"], (cy1 - cy0) * sy)
            bbc = fc.getbbox(spec["texto_chico"])
            fc = fuente(P["chico_fuente"], (cy1 - cy0) * sy * (cy1 - cy0) * sy / max(1, bbc[3] - bbc[1]))
            im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(im).text((W / 2, cy0 * sy), spec["texto_chico"], font=fc, fill=(255, 255, 255, 255), anchor="mt")
            self.chico = im
            self.t_chico = instante(words, spec["chico_desde"]) - t0 if spec.get("chico_desde") else 0.0
        self.mascaras = []  # para verificar
        self.fps = spec.get("_fps", 30.0)
        self.t_por_cuadro = []

    def _wh(self, size):
        bb = fuente(self.fpath, size).getbbox(self.texto)
        return bb[2] - bb[0], bb[3] - bb[1]

    def _size_para_alto(self, alto, s0):
        """Cuerpo de fuente cuyo alto de LETRA (tinta de las mayúsculas) es `alto` px."""
        size = s0
        for _ in range(12):
            size *= alto / max(1, self._wh(size)[1])
        return size

    def _capa(self, f, bb, dx):
        capa = Image.new("L", (self.W, int(bb[3] - bb[1]) + 4), 0)
        ImageDraw.Draw(capa).text((self.W / 2 + dx - (bb[0] + bb[2]) / 2, -bb[1] + 2), self.texto, font=f, fill=255)
        return np.asarray(capa, np.float32) / 255.0

    def mascara(self, fr):
        from rembg import remove
        esc = self.P["matte_escala"]
        im = Image.fromarray(fr).resize((int(self.W * esc), int(self.H * esc)), Image.BILINEAR)
        m = remove(im, session=self.sess, only_mask=True)
        return np.asarray(m.convert("L").resize((self.W, self.H), Image.BILINEAR), np.float32) / 255.0

    def cuadro(self, fr, t):
        t_ini = time.time()
        dt = t - self.t_in
        out = fr
        if dt >= -1e-6:
            k = int(dt * self.fps + 1e-6)
            a = self.fade[min(k, len(self.fade) - 1)]
            dy = self.sub_px * (1 - min(1.0, dt / self.sub_s))
            m = self.mascara(fr)
            self.mascaras.append((round(t, 4), m[::4, ::4].copy()))
            y = int(round(self.y + dy))
            h = self.capa.shape[0]
            ya, yb = max(0, y), min(self.H, y + h)
            if yb > ya:
                cp = self.capa[ya - y:yb - y]
                self.tapado_por_cuadro.append(float((cp * m[ya:yb]).sum() / max(1e-6, self.capa.sum())))
                al = cp * a * (1 - m[ya:yb])
                out = fr.astype(np.float32)
                out[ya:yb] = out[ya:yb] * (1 - al[..., None]) + self.color * al[..., None]
                out = out.round().clip(0, 255).astype(np.uint8)
        if self.chico is not None and t >= self.t_chico:
            im = Image.fromarray(out); im.paste(self.chico, (0, 0), self.chico); out = np.asarray(im)
        self.t_por_cuadro.append(time.time() - t_ini)
        return out


CLASES = {"cascada_comentarios": Cascada, "cascada_comentarios_zoom": CascadaZoom, "captura_temario": Captura,
          "pantallas_typewriter": Typewriter, "texto_detras_sujeto": TextoDetras}


# ───────────────────────────── aplicar ─────────────────────────────
def render_segmento(src, spec, words, tmpdir, base_dir, info=None, cortes=None):
    """Renderiza el tramo de un preset → (ruta_segmento, n0, n1, objeto, segundos)."""
    W, H, fps, fps_str, st = info or probe(src)
    t0, t1, _ = tramo(words, spec)
    nombre = spec["preset"]
    C = CLASES[nombre]
    corte = None
    if C is CascadaZoom:
        tope = spec.get("zoom_regreso_max_s", CFG["cascada_comentarios"]["zoom_regreso_max_s"])
        t1_idea = t1
        t1, corte = alinear_a_corte(t1, cortes, tope)
        print(f"   cascada_comentarios_zoom: fin de la idea {t1_idea:.3f} s → " +
              (f"regreso a 100 % EN el corte {corte:.3f} s ({(corte - t1_idea) * 1000:+.0f} ms)" if corte is not None
               else f"sin corte a ≤ {tope} s (el más cercano: "
                    f"{min(cortes, key=lambda x: abs(x - t1_idea)) if cortes else '—'}): vuelve a 100 % de golpe en {t1:.3f} s"))
    n0, n1 = round(t0 * fps), round(t1 * fps)
    # 29-09 (FOUNDER R2 ad2): el último preset (fin de palabra + 0,35 s) pasaba del último cuadro → «leí 48 de 50»
    try:
        _d = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0",
                                   str(src)], capture_output=True, text=True).stdout.strip())
        n1 = min(n1, int(round((_d - st) * fps)))
    except Exception:
        pass
    dur = (n1 - n0) / fps
    tic = time.time()
    kw = {}
    if C in (Typewriter, TextoDetras):
        kw = {"words": words, "t0": n0 / fps}
    spec = dict(spec, _fps=fps)
    if C is TextoDetras:  # la persona en el 1er cuadro, el del medio y el último: el tapado se chequea en el peor
        kw["cuadros_muestra"] = [next(leer_cuadros(src, n, n + 1, W, H, fps, st))
                                 for n in sorted({n0, (n0 + n1) // 2, n1 - 1})]
    obj = C(spec, W, H, dur, base_dir, **kw)
    obj.corte_alineado, obj.t0, obj.t1 = corte, n0 / fps, n1 / fps
    if C.usa_fuente:
        fuente_it = leer_cuadros(src, n0, n1, W, H, fps, st)
    else:
        fuente_it = (None for _ in range(n1 - n0))
    seg = Path(tmpdir) / f"seg_{nombre}_{n0}.mp4"
    cuadros = (obj.cuadro(fr, k / fps) for k, fr in enumerate(fuente_it))
    n = escribir_segmento(cuadros, seg, W, H, fps_str)
    seg_s = time.time() - tic
    print(f"   {nombre}: {t0:.2f}–{t1:.2f} s ({n} cuadros) en {seg_s:.1f} s = {seg_s / dur:.2f} s por s de video")
    if C is TextoDetras and obj.tapado_por_cuadro:
        tm = max(obj.tapado_por_cuadro)
        tope = spec.get("tapado_max", CFG["texto_detras_sujeto"]["tapado_max"])
        print(f"   texto_detras_sujeto: letra {obj.medidas['alto_letra_frac']:.1%} del alto · ancho "
              f"{obj.medidas['ancho_frac']:.1%} · tapado por cuadro máx {tm:.1%}" +
              (f"  ⚠ supera el tope {tope:.0%} en {sum(x > tope for x in obj.tapado_por_cuadro)} cuadros "
               f"(la persona se movió respecto de los 3 cuadros de muestra): revisar" if tm > tope else ""))
    return seg, n0, n1, obj, seg_s


def aplicar(src, specs, words, out, base_dir, tmpdir, cortes=None):
    info = probe(src)
    W, H, fps, fps_str, st = info
    segs, objs = [], []
    for spec in specs:
        seg, n0, n1, obj, s = render_segmento(src, spec, words, tmpdir, base_dir, info, cortes)
        segs.append((seg, n0)); objs.append((spec, n0, n1, obj, s))
    tic = time.time()
    empalmar(src, segs, out, fps, st)
    print(f"   empalme: {time.time() - tic:.1f} s → {out}")
    return objs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("edit", nargs="?")
    ap.add_argument("--fase", choices=["antes_subs", "despues_subs"])
    ap.add_argument("--entrada"); ap.add_argument("--salida"); ap.add_argument("--timeline")
    ap.add_argument("--spec", help="un preset suelto, JSON")
    a = ap.parse_args()
    if a.spec:
        tl = json.loads(Path(a.timeline).read_text(encoding="utf-8"))
        tmp = Path(a.salida).parent / "_presets_tmp"; tmp.mkdir(exist_ok=True)
        aplicar(a.entrada, [json.loads(a.spec)], tl["words"], a.salida, Path(a.timeline).parent, tmp,
                cortes_de_timeline(tl))
        shutil.rmtree(tmp, ignore_errors=True)
        return
    edit = Path(a.edit).resolve()
    job = json.loads((edit / "job.json").read_text(encoding="utf-8"))
    specs = specs_fase(job.get("presets_inserts", []), a.fase)
    if not specs:
        print(f"sin presets_inserts de fase {a.fase} en {edit / 'job.json'}"); return
    tl = json.loads((edit / "timeline.json").read_text(encoding="utf-8"))
    words, cortes = tl["words"], cortes_de_timeline(tl)
    if a.entrada:
        ent = Path(a.entrada)
    elif a.fase == "antes_subs":
        ent = edit / "av_nosubs.mp4"
    else:
        ent = edit / "final_txt.mp4" if (edit / "final_txt.mp4").exists() else edit / "final.mp4"
    pdir = edit / "_presets"; pdir.mkdir(exist_ok=True)
    orig = pdir / f"{ent.stem}.sin_presets.mp4"
    estado_f = pdir / "estado.json"
    estado = json.loads(estado_f.read_text(encoding="utf-8")) if estado_f.exists() else {}
    if orig.exists() and estado.get(ent.name) == ent.stat().st_mtime:
        print(f"   {ent.name} ya tiene presets aplicados: parto del original {orig.name}")
    else:
        shutil.copy2(ent, orig)
    salida = Path(a.salida) if a.salida else ent
    tmp = pdir / "tmp"; tmp.mkdir(exist_ok=True)
    aplicar(orig, specs, words, salida, edit, tmp, cortes)
    shutil.rmtree(tmp, ignore_errors=True)
    if salida == ent:
        estado[ent.name] = ent.stat().st_mtime
        estado_f.write_text(json.dumps(estado, indent=1), encoding="utf-8")
    if a.fase == "antes_subs":
        print("   → ahora: python editar.py <TANDA> <pieza> --desde subs")


if __name__ == "__main__":
    main()
