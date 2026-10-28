#!/usr/bin/env python3
"""sello_garantia.py — SELLO DE GARANTÍA animado («60 / DÍAS / GARANTÍA») como overlay ProRes 4444 con alfa.

QUÉ ES
  · disco #1A1A1A con borde FESTONEADO DORADO #C8941E que gira lento (--vel-feston °/s) + aro fino dorado adentro;
  · --numero grande en DORADO (se agranda solo hasta tocar el aro) y --linea1 en BLANCO debajo, entre dos
    estrellitas doradas (--sin-estrellas);
  · CINTA oscura con borde dorado abajo, colas plegadas (pliegue dorado), --linea2 en BLANCO;
  · entra con el POP de la casa (ease_pop, --pop-cuadros, ya visible desde el 1.er cuadro) + giro --giro° → 0°;
    NO tiene salida: el corte SECO lo da --hasta de overlay_alfa.py;
  · un BRILLO cruza sólo el oro una vez (--brillo-t; --sin-brillo) y una nube #1A1A1A difusa lo separa del fondo.
  Paleta Mentra: blanco · dorado #C8941E · negro #1A1A1A. Red Hat Display 800 (la variable, eje wght).

TAMAÑO (control A6)
  --alto-l = alto de la MAYÚSCULA de --linea1/--linea2 en px de 1080×1920 (≥ «l» estándar 46; piso 41).
  Si el número sale más bajo que --min-numero × alto-l, el disco se AGRANDA solo (sidecar: radio_usado, agrandado).
  La cinta se alarga hasta que --linea2 entre con aire. Pillow sin raqm = sin kerning: tracking fijo (--track).

SALIDA
  <out>.mov  ProRes 4444 yuva444p10le, BT.709 tv en stream Y cuadro (setparams; si ffprobe igual dice «unknown»,
             re-etiqueta sin recodificar con prores_metadata), alfa recto, lienzo RECORTADO a lo que se ve y
             simétrico en x (el centro del disco = centro del lienzo).
  <out>.json sidecar: lienzo, centro, arriba_visible (fila de arriba con alfa ≥ 32 en TODOS los cuadros, pop
             incluido), textos (fs, alto, roi_medir = tira de letras sin acento para medir_altura_letra), oro y
             blanco medidos en el .mov DECODIFICADO, probe, sha1, comando y cómo PEGAR.

PEGAR (DESPUÉS de fx; cada --hasta fx lo borra)
  overlay_alfa.py <out>.mov --video <entregable> --out-video <nuevo> --t0 <T0> --hasta <T1>
                  --x (1080-ancho)/2 --y <cuello+30-arriba_visible>          (--cuello N lo calcula y lo escribe)

USO
  python scripts/componer/sello_garantia.py --out X.mov [--numero 60 --linea1 DÍAS --linea2 GARANTÍA] [--dur 2.4]
         [--cuello 1190] [--brillo-t 1.0] [--tira X.jpg] [--cuadros DIR] [--sobre VIDEO --sobre-t0 T] [--forzar]
"""
import argparse
import hashlib
import json
import math
import subprocess
import sys
import time
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parents[2]
FUENTE_DEF = REPO / "fonts" / "_candidatas2" / "RedHatDisplay[wght].ttf"
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
ORO = np.array([200, 148, 30], np.float32)       # #C8941E
NEGRO = np.array([26, 26, 26], np.float32)       # #1A1A1A
BLANCO = np.array([255, 255, 255], np.float32)
SS = 3                                            # supermuestreo del dibujo (se baja con INTER_AREA)


# ───────────────────────── curvas ─────────────────────────
def ease_pop(p):
    """pop de la casa (rebobinar_overlay / card_redonda): 0 → sobrepaso ≈1,05 → 1."""
    p = min(max(p, 0.0), 1.0)
    return 1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2


def ease_out_cubic(p):
    p = min(max(p, 0.0), 1.0)
    return 1 - (1 - p) ** 3


# ───────────────────────── texto ─────────────────────────
def fuente(ruta, px, peso):
    f = ImageFont.truetype(str(ruta), max(1, int(round(px))))
    try:
        f.set_variation_by_axes([peso])
    except Exception:  # fuente estática: va como viene
        pass
    return f


def ratio_alto(ruta, peso, letra="H"):
    """alto sobre la línea base / tamaño de fuente (H = mayúscula, l = la «l» del control A6)."""
    f = fuente(ruta, 1000, peso)
    return -f.getbbox(letra, anchor="ls")[1] / 1000.0


class Palabra:
    """Un renglón letra por letra (sin kerning: Pillow sin raqm), medido en px de SS.
    caja = tinta relativa a (pluma 0, línea base 0)."""

    def __init__(self, texto, ruta, px_final, peso, track_em):
        self.texto, self.px = texto, px_final
        self.f = fuente(ruta, px_final * SS, peso)
        tr = track_em * px_final * SS
        self.letras = []  # (ch, x_pluma, bbox_ls)
        x = 0.0
        for i, ch in enumerate(texto):
            if ch.strip():
                self.letras.append((ch, x, self.f.getbbox(ch, anchor="ls")))
            x += self.f.getlength(ch) + (tr if i < len(texto) - 1 else 0.0)
        if not self.letras:
            raise SystemExit(f"texto vacío: {texto!r}")
        self.caja = (min(x + b[0] for _, x, b in self.letras), min(b[1] for *_, b in self.letras),
                     max(x + b[2] for _, x, b in self.letras), max(b[3] for *_, b in self.letras))

    @property
    def ancho(self):
        return (self.caja[2] - self.caja[0]) / SS

    @property
    def alto(self):
        return (self.caja[3] - self.caja[1]) / SS

    @property
    def sobre_base(self):
        return -self.caja[1] / SS

    def x_pluma(self, cx_ss):
        return cx_ss - (self.caja[0] + self.caja[2]) / 2.0

    def dibujar(self, img, cx_ss, base_ss):
        """dibuja con la TINTA centrada en cx_ss; base_ss = línea base (px SS)."""
        d = ImageDraw.Draw(img)
        x0 = self.x_pluma(cx_ss)
        for ch, x, _ in self.letras:
            d.text((x0 + x, base_ss), ch, font=self.f, fill=255, anchor="ls")

    def max_radio(self, base):
        """distancia máxima (px finales) de la tinta al centro del sello, con la tinta centrada en x=0."""
        x0, y0, x1, y1 = self.caja
        pad = 4
        w, h = int(math.ceil(x1 - x0)) + 2 * pad, int(math.ceil(y1 - y0)) + 2 * pad
        img = Image.new("L", (w, h), 0)
        d = ImageDraw.Draw(img)
        for ch, x, _ in self.letras:
            d.text((pad - x0 + x, pad - y0), ch, font=self.f, fill=255, anchor="ls")
        ys, xs = np.nonzero(np.asarray(img) > 127)
        if len(xs) == 0:
            return 0.0
        cxi = (x0 + x1) / 2.0
        X = (xs + 0.5 - (pad - x0) - cxi) / SS
        Y = base + (ys + 0.5 - (pad - y0)) / SS
        return float(np.sqrt(X * X + Y * Y).max())

    def roi_medible(self, cx_ss, base_ss, cap_ss):
        """caja (px finales, relativa al lienzo) de la tira más larga de letras SIN acento ni descendente
        → donde medir la «l» sin que el acento la infle."""
        ok = [(-b[1] <= cap_ss * 1.06) and (b[3] <= cap_ss * 0.06) for _, _, b in self.letras]
        mejor, i = (0, 0), 0
        while i < len(ok):
            if ok[i]:
                j = i
                while j < len(ok) and ok[j]:
                    j += 1
                if j - i > mejor[1] - mejor[0]:
                    mejor = (i, j)
                i = j
            else:
                i += 1
        if mejor[1] == mejor[0]:
            return None, ""
        sel = self.letras[mejor[0]:mejor[1]]
        xp = self.x_pluma(cx_ss)
        caja = (xp + min(x + b[0] for _, x, b in sel), base_ss + min(b[1] for *_, b in sel),
                xp + max(x + b[2] for _, x, b in sel), base_ss + max(b[3] for *_, b in sel))
        return [v / SS for v in caja], "".join(ch for ch, _, _ in sel)


# ───────────────────────── dibujo (cv2, AA, sub-píxel) ─────────────────────────
def circulo(m, x, y, r, valor=255):
    f = 1 << 4
    cv2.circle(m, (int(round(x * f)), int(round(y * f))), max(1, int(round(r * f))), valor, -1, cv2.LINE_AA, 4)


def poligono(m, pts, valor=255):
    f = 1 << 4
    p = np.array([[int(round(x * f)), int(round(y * f))] for x, y in pts], np.int32)
    cv2.fillPoly(m, [p], valor, cv2.LINE_AA, 4)


def estrella(cx, cy, r_ext, r_int, puntas=5):
    return [(cx + (r_ext if i % 2 == 0 else r_int) * math.cos(math.radians(-90 + i * 180.0 / puntas)),
             cy + (r_ext if i % 2 == 0 else r_int) * math.sin(math.radians(-90 + i * 180.0 / puntas)))
            for i in range(puntas * 2)]


class Lienzo:
    """compone capas en PREMULTIPLICADO; `oro` = cobertura de pintura dorada (para el brillo)."""

    def __init__(self, w, h):
        self.rgb = np.zeros((h, w, 3), np.float32)
        self.a = np.zeros((h, w), np.float32)
        self.oro = np.zeros((h, w), np.float32)

    def pintar(self, cob, color, es_oro=False):
        c = cob if cob.dtype == np.float32 else cob.astype(np.float32) / 255.0
        inv = 1.0 - c
        self.rgb *= inv[..., None]
        self.rgb += c[..., None] * color
        self.a = c + self.a * inv
        self.oro = (c if es_oro else 0.0) + self.oro * inv


# ───────────────────────── ffmpeg ─────────────────────────
def sha1(p):
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def probe(p):
    q = ["ffprobe", "-v", "error", "-select_streams", "v:0"]
    r = subprocess.run(q + ["-show_entries", "stream=codec_name,profile,pix_fmt,width,height,r_frame_rate,nb_frames,"
                            "color_range,color_space,color_transfer,color_primaries:format=duration",
                            "-of", "json", str(p)], capture_output=True, text=True, creationflags=NO_WINDOW)
    j = json.loads(r.stdout or "{}")
    s = (j.get("streams") or [{}])[0]
    r2 = subprocess.run(q + ["-read_intervals", "%+#1", "-show_entries",
                             "frame=color_range,color_space,color_primaries,color_transfer", "-of", "json", str(p)],
                        capture_output=True, text=True, creationflags=NO_WINDOW)
    fr = (json.loads(r2.stdout or "{}").get("frames") or [{}])[0]
    return {"codec": s.get("codec_name"), "perfil": s.get("profile"), "pix_fmt": s.get("pix_fmt"),
            "w": s.get("width"), "h": s.get("height"), "fps": s.get("r_frame_rate"), "cuadros": s.get("nb_frames"),
            "dur": float((j.get("format") or {}).get("duration") or 0),
            "stream_rango_matriz_prim_trc": [s.get("color_range"), s.get("color_space"),
                                             s.get("color_primaries"), s.get("color_transfer")],
            "cuadro_rango_matriz_prim_trc": [fr.get("color_range"), fr.get("color_space"),
                                             fr.get("color_primaries"), fr.get("color_transfer")]}


def etiquetas_ok(pb):
    return all(pb[k] == ["tv", "bt709", "bt709", "bt709"]
               for k in ("stream_rango_matriz_prim_trc", "cuadro_rango_matriz_prim_trc"))


def codificar(cuadros, out, fps):
    h, w = cuadros[0].shape[:2]
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba",
           "-s", f"{w}x{h}", "-r", str(fps), "-i", "-",
           "-vf", "scale=out_color_matrix=bt709:out_range=tv,setparams=color_primaries=bt709:color_trc=bt709:"
                  "colorspace=bt709:range=tv",
           "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", "-vendor", "apl0",
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-an", str(out)]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE, creationflags=NO_WINDOW)
    _, err = pr.communicate(b"".join(np.ascontiguousarray(c).tobytes() for c in cuadros))
    if pr.returncode != 0:
        raise SystemExit(f"ffmpeg falló ({pr.returncode}): {err.decode('utf-8', 'replace')[-800:]}")


def reetiquetar(out):
    """ffmpeg 8.1: si igual quedó «unknown» → sin recodificar (el bsf arregla el cuadro, los -color_* el átomo colr)."""
    tmp = out.with_name(out.stem + "-tag" + out.suffix)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(out), "-map", "0", "-c", "copy",
                        "-bsf:v", "prores_metadata=color_primaries=bt709:color_trc=bt709:colorspace=bt709",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                        "-color_range", "tv", str(tmp)], capture_output=True, text=True, creationflags=NO_WINDOW)
    if r.returncode != 0:
        raise SystemExit(f"re-etiquetado falló: {r.stderr[-600:]}")
    tmp.replace(out)


def decod_rgba(mov, t, w, h):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{t:.4f}", "-i", str(mov),
                        "-frames:v", "1", "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba",
                        "-f", "rawvideo", "-pix_fmt", "rgba", "-"], capture_output=True, creationflags=NO_WINDOW)
    if r.returncode or len(r.stdout) < w * h * 4:
        return None
    return np.frombuffer(r.stdout[:w * h * 4], np.uint8).reshape(h, w, 4)


def decod_rgb(video, t):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", str(video)], capture_output=True, text=True, creationflags=NO_WINDOW)
    w, h = [int(v) for v in r.stdout.strip().split(",")[:2]]
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{t:.4f}", "-i", str(video),
                        "-frames:v", "1", "-vf", "format=rgb24", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True, creationflags=NO_WINDOW)
    if r.returncode or len(r.stdout) < w * h * 3:
        return None
    return np.frombuffer(r.stdout[:w * h * 3], np.uint8).reshape(h, w, 3).copy()


def componer(fondo, ov, x, y):
    """alfa recto sobre un fondo RGB (recorta lo que salga del cuadro)."""
    H, W = fondo.shape[:2]
    h, w = ov.shape[:2]
    X0, Y0, X1, Y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if X1 <= X0 or Y1 <= Y0:
        return fondo
    o = ov[Y0 - y:Y1 - y, X0 - x:X1 - x].astype(np.float32)
    al = o[..., 3:4] / 255.0
    reg = fondo[Y0:Y1, X0:X1].astype(np.float32)
    fondo[Y0:Y1, X0:X1] = np.clip(o[..., :3] * al + reg * (1 - al) + 0.5, 0, 255).astype(np.uint8)
    return fondo


# ───────────────────────── diseño ─────────────────────────
def disenar(a, R, ruta_f, fs_l, cap):
    """geometría (px finales, centro del disco = 0,0) para un radio R. Devuelve dict o None si el número no entra."""
    k = R / 215.0
    g = {"R": R, "k": k, "n": a.festones, "r_base": R - 22 * k, "rb": 22 * k, "r_disco": R - 26 * k}
    g["r_aro"], g["aro_w"] = g["r_disco"] - 12 * k, 6 * k
    g["r_texto"] = g["r_aro"] - g["aro_w"] / 2 - 13 * k
    p1 = Palabra(a.linea1, ruta_f, fs_l, a.peso, a.track)
    p2 = Palabra(a.linea2, ruta_f, fs_l, a.peso, a.track)
    # cinta: mayúscula centrada (2 px abajo), con lugar para el acento; borde dorado `trim`
    trim = max(4.0, round(0.10 * cap))
    m_c = max(0.42 * cap, (p2.sobre_base - cap) + 0.20 * cap)
    hb = 2 * trim + cap + 2 * m_c
    B = R + 4 * k
    T = B - hb
    E = max(R + 20 * k, p2.ancho / 2 + 0.85 * cap + trim)
    g.update(trim=trim, hb=hb, T=T, B=B, E=E, d=round(0.22 * hb), L=round(0.55 * hb), muesca=round(0.25 * hb),
             borde_cola=4 * k, base2=(T + B) / 2 + 0.04 * cap + cap / 2)
    # pila número + linea1, centrada entre el aro y la cinta
    gap = max(0.55 * cap, (p1.sobre_base - cap) + 0.20 * cap)
    y_centro = (-(g["r_aro"] - g["aro_w"] / 2) + T) / 2

    def ubicar(fs):
        pn = Palabra(a.numero, ruta_f, fs, a.peso, -0.02)
        y_a = y_centro - (pn.alto + gap + cap) / 2
        return pn, y_a + pn.sobre_base, y_a + pn.alto + gap + cap

    def cabe(fs):
        pn, b60, b1 = ubicar(fs)
        return (b1 <= T - 10 * k and pn.max_radio(b60) <= g["r_texto"] and p1.max_radio(b1) <= g["r_texto"])

    lo, hi = 1.2 * fs_l, 6.0 * fs_l
    if not cabe(lo):
        return None
    for _ in range(18):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if cabe(mid) else (lo, mid)
    pn, b60, b1 = ubicar(lo)
    g.update(fs60=lo, base60=b60, base1=b1, gap=gap)
    # estrellas a los lados de linea1 (si entran en el aro)
    r_e = 0.36 * cap
    ex, ey = p1.ancho / 2 + 0.55 * cap + r_e, b1 - cap / 2
    g["estrellas"] = (not a.sin_estrellas) and math.hypot(ex, ey) + r_e <= g["r_texto"]
    g.update(r_est=r_e, r_est_int=0.42 * r_e, est_x=ex, est_y=ey)
    return g, pn, p1, p2


# ───────────────────────── main ─────────────────────────
def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, help="salida .mov (ProRes 4444 con alfa)")
    ap.add_argument("--numero", default="60")
    ap.add_argument("--linea1", default="DÍAS")
    ap.add_argument("--linea2", default="GARANTÍA")
    ap.add_argument("--dur", type=float, default=2.4, help="largo del .mov (s); el corte seco lo da --hasta al pegar")
    ap.add_argument("--fps", type=float, default=30.0)
    ap.add_argument("--radio", type=float, default=215.0, help="radio del festón (px); se agranda solo si no entra")
    ap.add_argument("--alto-l", type=float, default=48.0,
                    help="alto de la MAYÚSCULA de linea1/linea2 en px (A6: ≥ 46, piso 41)")
    ap.add_argument("--min-numero", type=float, default=2.3,
                    help="alto mínimo del número = factor × --alto-l (si no llega, agranda el disco)")
    ap.add_argument("--fuente", default=str(FUENTE_DEF))
    ap.add_argument("--peso", type=int, default=800)
    ap.add_argument("--track", type=float, default=0.04, help="tracking de linea1/linea2 (em)")
    ap.add_argument("--festones", type=int, default=30)
    ap.add_argument("--vel-feston", type=float, default=12.0, help="giro del festón (°/s)")
    ap.add_argument("--pop-cuadros", type=int, default=5)
    ap.add_argument("--giro", type=float, default=-6.0, help="giro al entrar (°) → 0 con el pop")
    ap.add_argument("--brillo-t", type=float, default=1.0, help="arranque del brillo sobre el oro (s del .mov)")
    ap.add_argument("--brillo-dur", type=float, default=0.40)
    ap.add_argument("--brillo-fuerza", type=float, default=0.42)
    ap.add_argument("--sin-brillo", action="store_true")
    ap.add_argument("--sin-estrellas", action="store_true")
    ap.add_argument("--sin-sombra", action="store_true")
    ap.add_argument("--cuello", type=float, help="y del cuello en el cuadro → calcula --y para pegarlo")
    ap.add_argument("--aire-cuello", type=float, default=30.0)
    ap.add_argument("--tira", help="hoja de contacto JPG del .mov YA codificado (sobre --sobre o gris)")
    ap.add_argument("--cuadros", help="carpeta de JPG 540×960 para leer_frames (sobre --sobre o gris)")
    ap.add_argument("--sobre", help="video de fondo para --tira/--cuadros (p. ej. el entregable)")
    ap.add_argument("--sobre-t0", type=float, default=0.0, help="t del video de fondo donde entra el sello")
    ap.add_argument("--ts", default="0.033,0.1,0.2,0.6,1.2,1.6", help="tiempos (s del .mov) para --tira/--cuadros")
    ap.add_argument("--forzar", action="store_true", help="pisar --out si existe")
    a = ap.parse_args()

    out = Path(a.out)
    if out.suffix.lower() != ".mov":
        raise SystemExit("--out tiene que ser .mov (ProRes 4444 con alfa)")
    if out.exists() and not a.forzar:
        raise SystemExit(f"ya existe {out} (no se pisa: --forzar u otro nombre)")
    out.parent.mkdir(parents=True, exist_ok=True)
    t_ini = time.time()
    ruta_f = Path(a.fuente)
    cap = a.alto_l
    r_cap, r_l = ratio_alto(ruta_f, a.peso, "H"), ratio_alto(ruta_f, a.peso, "l")
    fs_l = cap / r_cap

    # radio: el pedido, o más grande si el número no llega a --min-numero × alto-l
    R, agrandado, dis = a.radio, False, None
    for _ in range(40):
        dis = disenar(a, R, ruta_f, fs_l, cap)
        if dis is not None and dis[1].alto >= a.min_numero * cap:
            break
        R += 5.0
        agrandado = True
    else:
        raise SystemExit("el texto no entra ni con radio +200 px: acortá --numero/--linea1")
    g, pn, p1, p2 = dis
    k = g["k"]
    T, B, E, d, L = g["T"], g["B"], g["E"], g["d"], g["L"]

    # lienzo de trabajo (después se recorta)
    margen = 70
    W0 = 2 * int(math.ceil(E + L + margen))
    cy = int(math.ceil(R * 1.08 + 40))
    H0 = cy + int(math.ceil(B + d + 4 * k + margen))
    H0 += H0 % 2
    cx = W0 // 2
    Ws, Hs = W0 * SS, H0 * SS

    def P(X, Y):  # px finales relativos al centro → coordenadas cv2 en SS (centro de píxel)
        return ((cx + X) * SS - 0.5, (cy + Y) * SS - 0.5)

    def mascara():
        return np.zeros((Hs, Ws), np.uint8)

    # ── capas fijas (todo menos el festón) en SS ──
    lz = Lienzo(Ws, Hs)
    m = mascara()
    circulo(m, *P(0, 0), g["r_disco"] * SS)
    lz.pintar(m, NEGRO)
    m1, m2 = mascara(), mascara()
    circulo(m1, *P(0, 0), (g["r_aro"] + g["aro_w"] / 2) * SS)
    circulo(m2, *P(0, 0), (g["r_aro"] - g["aro_w"] / 2) * SS)
    lz.pintar(cv2.subtract(m1, m2), ORO, True)
    del m1, m2
    img = Image.new("L", (Ws, Hs), 0)
    pn.dibujar(img, cx * SS, (cy + g["base60"]) * SS)
    cob60 = np.asarray(img).copy()
    lz.pintar(cob60, ORO, True)
    img = Image.new("L", (Ws, Hs), 0)
    p1.dibujar(img, cx * SS, (cy + g["base1"]) * SS)
    cob1 = np.asarray(img).copy()
    lz.pintar(cob1, BLANCO)
    if g["estrellas"]:
        m = mascara()
        for s in (-1, 1):
            poligono(m, [P(x, y) for x, y in estrella(s * g["est_x"], g["est_y"], g["r_est"], g["r_est_int"])])
        lz.pintar(m, ORO, True)
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(round(g["borde_cola"] * SS)) + 1,) * 2)
    tr = g["trim"]
    for s in (-1, 1):
        cola = [(E - tr, T + d), (E + L, T + d), (E + L - g["muesca"], (T + B) / 2 + d), (E + L, B + d),
                (E, B + d), (E, B), (E - tr, B)]
        m = mascara()
        poligono(m, [P(s * x, y) for x, y in cola])
        lz.pintar(m, ORO, True)
        lz.pintar(cv2.erode(m, ker), NEGRO)
        m = mascara()
        poligono(m, [P(s * x, y) for x, y in [(E - d, B), (E, B), (E, B + d)]])
        lz.pintar(m, ORO, True)  # pliegue
    m = mascara()
    poligono(m, [P(x, y) for x, y in [(-E, T), (E, T), (E, B), (-E, B)]])
    lz.pintar(m, ORO, True)
    m = mascara()
    poligono(m, [P(x, y) for x, y in [(-E + tr, T + tr), (E - tr, T + tr), (E - tr, B - tr), (-E + tr, B - tr)]])
    lz.pintar(m, NEGRO)
    img = Image.new("L", (Ws, Hs), 0)
    p2.dibujar(img, cx * SS, (cy + g["base2"]) * SS)
    cob2 = np.asarray(img).copy()
    lz.pintar(cob2, BLANCO)
    del m, img

    def bajar(x):
        return cv2.resize(x, (W0, H0), interpolation=cv2.INTER_AREA)

    rgb_F, a_F, oro_F = bajar(lz.rgb), bajar(lz.a), bajar(lz.oro)
    cob_F = {"numero": bajar(cob60.astype(np.float32) / 255), "linea1": bajar(cob1.astype(np.float32) / 255),
             "linea2": bajar(cob2.astype(np.float32) / 255)}
    del cob60, cob1, cob2

    # ── festón (gira): se dibuja por cuadro en un sub-lienzo SS y se baja ──
    lado = 2 * int(math.ceil(R + 6))
    ox, oy = cx - lado // 2, cy - lado // 2

    def feston(ang):
        mm = np.zeros((lado * SS, lado * SS), np.uint8)
        c0 = lado / 2 * SS - 0.5
        circulo(mm, c0, c0, g["r_base"] * SS)
        for i in range(g["n"]):
            th = math.radians(ang + i * 360.0 / g["n"])
            circulo(mm, c0 + g["r_base"] * SS * math.cos(th), c0 + g["r_base"] * SS * math.sin(th), g["rb"] * SS)
        return mm

    YY, XX = np.mgrid[0:H0, 0:W0].astype(np.float32)
    XX -= cx - 0.5
    YY -= cy - 0.5
    th_b = math.radians(20.0)
    U = XX * math.cos(th_b) + YY * math.sin(th_b)
    u_lim = R + 60 * k
    sig_b = 0.09 * R

    nf = max(1, int(round(a.dur * a.fps)))
    npop = max(1, a.pop_cuadros)
    crudos = []
    for i in range(nf):
        t = i / a.fps
        ang = a.vel_feston * t
        fes = feston(ang)
        if i < npop:  # pop: compone en SS, transforma y baja
            p = (i + 0.5) / npop
            esc, giro = ease_pop(p), a.giro * (1 - ease_out_cubic(p))
            fs_ss = np.zeros((Hs, Ws), np.float32)
            fs_ss[oy * SS:(oy + lado) * SS, ox * SS:(ox + lado) * SS] = fes.astype(np.float32) / 255
            inv = 1.0 - lz.a
            pack = np.dstack([lz.rgb + ORO * (fs_ss * inv)[..., None], lz.a + fs_ss * inv])
            M = cv2.getRotationMatrix2D((cx * SS - 0.5, cy * SS - 0.5), giro, esc)
            pack = cv2.warpAffine(pack, M, (Ws, Hs), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT,
                                  borderValue=0)
            F = bajar(pack)
            rgb, al = F[..., :3].copy(), F[..., 3].copy()
            del pack, F, fs_ss, inv
        else:
            fs_f = np.zeros((H0, W0), np.float32)
            fs_f[oy:oy + lado, ox:ox + lado] = cv2.resize(fes.astype(np.float32) / 255, (lado, lado),
                                                          interpolation=cv2.INTER_AREA)
            inv = 1.0 - a_F
            rgb = rgb_F + ORO * (fs_f * inv)[..., None]
            al = a_F + fs_f * inv
            if not a.sin_brillo and a.brillo_t <= t <= a.brillo_t + a.brillo_dur:
                uc = -u_lim + 2 * u_lim * (t - a.brillo_t) / max(a.brillo_dur, 1e-3)
                kb = a.brillo_fuerza * np.exp(-0.5 * ((U - uc) / sig_b) ** 2)
                rgb = rgb + ((oro_F + fs_f * inv) * kb)[..., None] * (BLANCO - ORO)
        if i == npop:  # el SS ya no hace falta
            lz = Lienzo(1, 1)
        if not a.sin_sombra:  # nube #1A1A1A: larga + corta, debajo de todo
            def corrida(x, dy):
                y = np.zeros_like(x)
                y[dy:] = x[:-dy]
                return y
            s1 = cv2.GaussianBlur(corrida(al, 6), (0, 0), 9.5) * 0.50
            s2 = cv2.GaussianBlur(corrida(al, 3), (0, 0), 2.5) * 0.40
            sh = 1 - (1 - s1) * (1 - s2)
            inv = 1.0 - al
            rgb = rgb + NEGRO * (sh * inv)[..., None]
            al = al + sh * inv
        q = np.zeros((H0, W0, 4), np.uint8)
        alc = np.clip(al, 0, 1)
        mk = alc > 1e-4
        col = np.zeros_like(rgb)
        col[mk] = rgb[mk] / alc[mk][:, None]
        q[..., :3] = np.clip(col + 0.5, 0, 255).astype(np.uint8)
        q[..., 3] = np.clip(alc * 255 + 0.5, 0, 255).astype(np.uint8)
        q[q[..., 3] == 0, :3] = 0
        crudos.append(q)

    # ── recorte: unión de lo visible, simétrico en x alrededor del centro del disco ──
    vis = np.zeros((H0, W0), bool)
    for q in crudos:
        vis |= q[..., 3] > 0
    ys, xs = np.nonzero(vis)
    half = int(max(cx - xs.min(), xs.max() + 1 - cx))
    x0, x1 = cx - half, cx + half
    y0, y1 = int(ys.min()), int(ys.max()) + 1
    if (y1 - y0) % 2:
        y1 = y1 + 1 if y1 < H0 else y1
        y0 = y0 - 1 if (y1 - y0) % 2 else y0
    cuadros = [np.ascontiguousarray(q[y0:y1, x0:x1]) for q in crudos]
    del crudos
    W, H = x1 - x0, y1 - y0
    ccx, ccy = cx - x0, cy - y0
    arriba_todos = min(int(np.nonzero((q[..., 3] >= 32).any(1))[0].min()) for q in cuadros)
    arriba_reposo = int(np.nonzero((cuadros[-1][..., 3] >= 32).any(1))[0].min())
    abajo_reposo = int(np.nonzero((cuadros[-1][..., 3] >= 32).any(1))[0].max()) + 1

    codificar(cuadros, out, a.fps)
    pb = probe(out)
    reet = False
    if not etiquetas_ok(pb):
        reetiquetar(out)
        reet, pb = True, probe(out)

    # ── medidas en el .mov DECODIFICADO (cuadro quieto, fuera del brillo) ──
    t_med = next((t for t in (0.6, 1.6, 2.0, a.dur - 0.1)
                  if t < a.dur and (a.sin_brillo or not (a.brillo_t - 0.1 <= t <= a.brillo_t + a.brillo_dur + 0.1))),
                 a.dur - 0.1)
    dec = decod_rgba(out, t_med, W, H)
    medidas = {"t_s": round(t_med, 3)}
    if dec is not None:
        def media(nombre, erosion):
            cobm = cob_F[nombre][y0:y1, x0:x1]
            mk = cv2.erode((cobm >= 0.99).astype(np.uint8), np.ones((2 * erosion + 1,) * 2, np.uint8)) > 0
            return np.round(dec[..., :3][mk].reshape(-1, 3).mean(0), 1).tolist() if mk.sum() > 30 else None
        oro = media("numero", 3)
        medidas["oro_numero"] = oro
        medidas["oro_dif_max"] = None if oro is None else round(float(np.abs(np.array(oro) - ORO).max()), 1)
        medidas["blanco_lineas"] = media("linea1", 1), media("linea2", 1)
    cap_ss = cap * SS
    textos = {}
    for nombre, pal, base in (("linea1", p1, g["base1"]), ("linea2", p2, g["base2"])):
        roi, letras = pal.roi_medible(cx * SS, (cy + base) * SS, cap_ss)
        info = {"texto": pal.texto, "fs_px": round(pal.px, 1), "alto_mayuscula_px": round(cap, 1),
                "alto_l_equivalente_px": round(cap * r_l / r_cap, 1), "ancho_px": round(pal.ancho, 1)}
        if roi:
            r = [int(math.floor(roi[0] - x0 - 5)), int(math.floor(roi[1] - y0 - 8)),
                 int(math.ceil(roi[2] - x0 + 5)), int(math.ceil(roi[3] - y0 + 8))]
            info["roi_medir"], info["roi_letras"] = r, letras
            if dec is not None:
                luma = dec[r[1]:r[3], r[0]:r[2], :3].astype(np.float32) @ np.array([0.2126, 0.7152, 0.0722], np.float32)
                filas = np.nonzero((luma > 128).any(1))[0]
                info["alto_tinta_medido_px"] = int(filas.max() - filas.min() + 1) if len(filas) else None
        textos[nombre] = info
    textos["numero"] = {"texto": pn.texto, "fs_px": round(pn.px, 1), "alto_px": round(pn.alto, 1),
                        "ancho_px": round(pn.ancho, 1)}

    x_pegar = (1080 - W) // 2
    y_pegar = None if a.cuello is None else int(round(a.cuello + a.aire_cuello - arriba_todos))
    pegar = (f"python scripts/componer/overlay_alfa.py {out.as_posix()} --video <entregable> --out-video <nuevo> "
             f"--t0 <T0> --hasta <T1> --x {x_pegar} --y {y_pegar if y_pegar is not None else '<cuello+30-' + str(arriba_todos) + '>'}"
             "   (DESPUÉS de fx; cada --hasta fx lo borra)")
    comando = "python scripts/componer/sello_garantia.py " + " ".join(
        f'"{v}"' if (" " in v or not v) else v for v in sys.argv[1:])
    side = {
        "origen": "sello_garantia", "fecha": time.strftime("%Y-%m-%d %H:%M:%S"), "archivo": str(out),
        "formato": "ProRes 4444 yuva444p10le (BT.709 tv), alfa recto", "lienzo": [W, H], "fps": a.fps,
        "cuadros": nf, "dur_s": round(nf / a.fps, 3),
        "centro_disco_en_lienzo": [ccx, ccy], "arriba_visible": arriba_todos, "arriba_reposo": arriba_reposo,
        "abajo_reposo": abajo_reposo, "aire_cuello_en_reposo": None if y_pegar is None else
        round(a.aire_cuello + arriba_reposo - arriba_todos, 1),
        "radio_pedido": a.radio, "radio_usado": R, "agrandado": agrandado,
        "geometria": {kk: (round(v, 2) if isinstance(v, float) else v) for kk, v in g.items()},
        "textos": textos, "medidas_mov_decodificado": medidas,
        "animacion": {"pop_cuadros": npop, "pop_escalas": [round(ease_pop((i + 0.5) / npop), 4) for i in range(npop)],
                      "giro_inicial": a.giro, "vel_feston_grados_s": a.vel_feston,
                      "brillo": None if a.sin_brillo else [a.brillo_t, a.brillo_t + a.brillo_dur, a.brillo_fuerza],
                      "salida": "seca (la da --hasta)"},
        "probe": pb, "reetiquetado": reet, "sha1": sha1(out), "comando": comando, "pegar": pegar,
        "cuello": a.cuello, "x_pegar": x_pegar, "y_pegar": y_pegar,
    }
    out.with_suffix(".json").write_text(json.dumps(side, ensure_ascii=False, indent=1), encoding="utf-8")

    # ── tira / cuadros (del .mov YA codificado) ──
    if a.tira or a.cuadros:
        ts = [float(v) for v in a.ts.split(",") if v.strip()]
        tiles = []
        if a.cuadros:
            Path(a.cuadros).mkdir(parents=True, exist_ok=True)
        for t in ts:
            ov = decod_rgba(out, t, W, H)
            if ov is None:
                continue
            if a.sobre:
                bg = decod_rgb(a.sobre, a.sobre_t0 + t)
                if bg is None:
                    continue
                yy = y_pegar if y_pegar is not None else int(bg.shape[0] * 0.62 - H / 2)
                comp = componer(bg, ov, (bg.shape[1] - W) // 2, yy)
                comp = cv2.resize(comp, (bg.shape[1] // 2, bg.shape[0] // 2), interpolation=cv2.INTER_AREA)
            else:
                comp = componer(np.full((H, W, 3), 128, np.uint8), ov, 0, 0)
            bgr = np.ascontiguousarray(comp[..., ::-1])
            if a.cuadros:
                cv2.imwrite(str(Path(a.cuadros) / f"{out.stem}-t{t:.3f}.jpg"), bgr, [cv2.IMWRITE_JPEG_QUALITY, 92])
            esc = 480.0 / bgr.shape[0]
            tile = cv2.resize(bgr, (int(bgr.shape[1] * esc), 480), interpolation=cv2.INTER_AREA)
            cv2.putText(tile, f"t={t:.2f}", (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2, cv2.LINE_AA)
            tiles.append(tile)
        if a.tira and tiles:
            Path(a.tira).parent.mkdir(parents=True, exist_ok=True)
            cv2.imwrite(str(a.tira), np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 88])

    print(f"OK {out}  ({time.time() - t_ini:.1f} s)")
    print(f"  lienzo {W}x{H} · centro {ccx},{ccy} · arriba_visible {arriba_todos} (reposo {arriba_reposo}) · "
          f"radio {R:g}{' AGRANDADO' if agrandado else ''} · cinta E={E:.1f} T={T:.1f} B={B:.1f}")
    print(f"  número fs {pn.px:.1f} alto {pn.alto:.1f} ancho {pn.ancho:.1f} · línea1/2 fs {fs_l:.1f} "
          f"mayúscula {cap:.1f} · estrellas {g['estrellas']}")
    for nombre in ("linea1", "linea2"):
        tx = textos[nombre]
        print(f"  {nombre} «{tx['texto']}»: roi_medir {tx.get('roi_medir')} («{tx.get('roi_letras', '')}») · "
              f"tinta medida {tx.get('alto_tinta_medido_px')} px")
    print(f"  medidas {medidas}")
    print(f"  probe stream {pb['stream_rango_matriz_prim_trc']} cuadro {pb['cuadro_rango_matriz_prim_trc']}"
          f"{' (RE-ETIQUETADO)' if reet else ''} · {pb['dur']:.3f} s")
    print(f"  pegar: {pegar}")


if __name__ == "__main__":
    main()
