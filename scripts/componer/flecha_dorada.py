# -*- coding: utf-8 -*-
"""flecha_dorada.py — FLECHA DORADA hacia abajo, SUELTA y animada: pop de entrada + rebotes hacia abajo + salida SECA (28-10, H67 cuerpo SI, V2).
Hecha con código por un agente Opus MAX (regla 28-10: lo visual con código no lo hace Sonnet); el `editor` sólo la arma con
`overlay_alfa.py`. Sin recurso previo: `flecha_circulo.py` dibuja flecha+círculo sobre una caja; `RECURSOS-EDICION.md` sólo trae la FLECHA de
texto; `animation-icons/` no tiene flechas.

    python scripts/componer/flecha_dorada.py --out <ruta>.mov [--cx 540] [--base 1800] [--ancho 150] [--alto 210]
        [--dur 1.26] [--cola 0.30] [--pop 0.15] [--rebotes 2] [--amp 50] [--decae 0.72] [--reposo 0.15] [--baja 0.40]
        [--color C8941E] [--sin-nube] [--fps 30] [--png quieta.png] [--entra 0.0 --sale 1.26 --nota "…"] [--forzar]
        [--sobre fondo.png --t 0.40 --sobre-out prueba.png]
        [--tira fondo.png --tira-out tira.png --tira-t 0.03,0.1,0.2,0.35,0.5,0.7,0.9,1.15]

Qué dibuja: una flecha de bloque redondeada (cuerpo + cabeza ancha, esquinas con radio, sin contorno ni caja) de `--ancho`×`--alto` px, relleno
DORADO plano (#C8941E de la paleta Mentra) sobre una NUBE negra suave (#1A1A1A: el mismo lenguaje que el texto eventual y `iconos_blancos.py`:
desenfoque ancho que satura a ≈60 % cerca del trazo + una sombra corta hacia abajo). La PUNTA de la flecha en reposo está en y=`--base`
y centrada en x=`--cx` (default 540 / 1800 = centro-abajo, bajo la zona del sub).

Animación (t = segundos desde la entrada; el cuadro i vale su instante central (i+½)/fps):
  0 → `--pop` s       POP: escala ease_pop (la curva de la casa: 0 → ≈1,05 → 1) desde el centro de la flecha. Entra SECA (sin fundido).
  `--pop` → `--dur`   `--rebotes` REBOTES hacia abajo (la flecha «cae» `--amp` px con ease-in, toca fondo y vuelve con ease-out; el 2.º rebote
                     = `--decae` × el 1.º) y `--reposo` s quieta arriba al final. Cada rebote dura (dur − pop − reposo)/rebotes.
  `--dur`             SALIDA SECA (en el .mov: queda la flecha en reposo `--cola` s más, para que el editor corte con `--hasta` en la palabra).
Con los defaults (1,26 s = «Tocá» 0,00 → «abajo» 1,26 del CTA de H67): pop 0–0,15 · rebote 1 0,15–0,63 · rebote 2 0,63–1,11 · reposo 1,11–1,26.

Salida `--out` (NUNCA pisa: si existe sale con error, salvo --forzar): ProRes 4444 con alfa (yuva444p10le, BT.709 — con la matriz por defecto el
dorado sale 2 niveles corrido), lienzo 1080×1920 TRANSPARENTE con la flecha ya en su sitio → se pega con `overlay_alfa.py <mov> … --x 0 --y 0`;
`<out sin ext>.json` = tiempos, cajas (reposo / rebote máximo / con nube) y comandos.
Re-render si la ventana de la palabra cambia: `--dur <fin de «abajo» − inicio de «Tocá»>` (mide el timeline, no el crudo); si choca con el sub o la
barbilla: `--base N` / `--cx N` (2 s de render).
"""
import argparse
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:   # noqa: BLE001
    pass

NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
W, H = 1080, 1920
SS = 8                           # supersampling de la silueta (cada cuadro se dibuja desde el vector)
NEGRO = (26, 26, 26)             # #1A1A1A (paleta Mentra): la nube


def ease_pop(p):                 # 0..1 -> escala con rebote corto (misma curva que iconos_tachados.py / iconos_blancos.py)
    if p <= 0:
        return 0.0
    if p >= 1:
        return 1.0
    return 1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2


def _hex(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _unit(v):
    n = math.hypot(v[0], v[1])
    return (v[0] / n, v[1] / n)


def redondear(pts, radios, n_arco=28):
    """Polígono con cada vértice reemplazado por un arco tangente de radio `radios[i]` (sirve a vértices convexos y cóncavos)."""
    out = []
    n = len(pts)
    for i in range(n):
        P, A, B = pts[i], pts[i - 1], pts[(i + 1) % n]
        u = _unit((A[0] - P[0], A[1] - P[1]))
        v = _unit((B[0] - P[0], B[1] - P[1]))
        la, lb = math.hypot(A[0] - P[0], A[1] - P[1]), math.hypot(B[0] - P[0], B[1] - P[1])
        theta = math.acos(max(-1.0, min(1.0, u[0] * v[0] + u[1] * v[1])))
        half = theta / 2.0
        r = radios[i]
        if r <= 0 or theta < 1e-3 or abs(theta - math.pi) < 1e-3:
            out.append(P)
            continue
        d = r / math.tan(half)
        dmax = 0.5 * min(la, lb)
        if d > dmax:                                   # el arco no puede comerse más de la mitad de una arista
            r, d = dmax * math.tan(half), dmax
        T1 = (P[0] + u[0] * d, P[1] + u[1] * d)
        T2 = (P[0] + v[0] * d, P[1] + v[1] * d)
        bis = _unit((u[0] + v[0], u[1] + v[1]))
        cd = r / math.sin(half)
        C = (P[0] + bis[0] * cd, P[1] + bis[1] * cd)
        a1 = math.atan2(T1[1] - C[1], T1[0] - C[0])
        a2 = math.atan2(T2[1] - C[1], T2[0] - C[0])
        da = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
        for k in range(n_arco + 1):
            a = a1 + da * k / n_arco
            out.append((C[0] + r * math.cos(a), C[1] + r * math.sin(a)))
    return out


def silueta(ancho, alto):
    """Contorno (lista de (x,y)) de la flecha de bloque hacia ABAJO, esquinas redondeadas, ajustado EXACTO a [0,ancho]×[0,alto]."""
    cuerpo, cabeza = 0.42 * ancho, 0.47 * alto
    sx0 = (ancho - cuerpo) / 2.0
    sx1 = sx0 + cuerpo
    yh = alto - cabeza
    pts = [(sx0, 0), (sx1, 0), (sx1, yh), (ancho, yh), (ancho / 2.0, alto), (0, yh), (sx0, yh)]
    rc, rcc, rt = 0.09 * ancho, 0.065 * ancho, 0.10 * ancho          # convexo · cóncavo (unión cuerpo/cabeza) · punta
    ring = redondear(pts, [rc, rc, rcc, rc, rt, rc, rcc])
    xs, ys = [p[0] for p in ring], [p[1] for p in ring]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    return [((x - x0) * ancho / (x1 - x0), (y - y0) * alto / (y1 - y0)) for x, y in ring]


class Flecha:
    def __init__(self, a):
        self.a = a
        self.contorno = silueta(a.ancho, a.alto)
        self.color = _hex(a.color)
        self.T = (a.dur - a.pop - a.reposo) / a.rebotes
        if self.T <= 0.05:
            sys.exit(f"!! --dur {a.dur} no alcanza para pop {a.pop} + {a.rebotes} rebotes + reposo {a.reposo} (cada rebote dura {self.T:.3f} s)")
        self.cy0 = a.base - a.alto / 2.0                      # centro de la flecha en reposo
        sn = 0.045 * a.alto                                    # σ de la nube
        self.sig_nube, self.dy_sombra, self.sig_sombra = sn, 0.02 * a.alto, 0.012 * a.alto
        m = int(math.ceil(4 * sn + self.dy_sombra + 6))
        rx_half = int(math.ceil(a.ancho * 0.56 + m))
        top = int(math.floor(self.cy0 - a.alto * 0.56 - m))
        bot = int(math.ceil(self.cy0 + a.alto * 0.56 + a.amp + m))
        self.rx = max(0, a.cx - rx_half)
        self.rw = min(W, a.cx + rx_half) - self.rx
        self.ry = max(0, top)
        self.rh = min(H, bot) - self.ry
        self.rw += self.rw % 2
        self.rh += self.rh % 2

    def estado(self, t):
        """(escala, dy px) de la flecha t s después de entrar; None si ya no se ve."""
        a = self.a
        if t < 0 or t >= a.dur + a.cola:
            return None
        if t < a.pop:
            return ease_pop(t / a.pop), 0.0
        if t >= a.dur:
            return 1.0, 0.0
        tb = t - a.pop
        k = int(tb // self.T)
        if k >= a.rebotes:
            return 1.0, 0.0
        u = (tb - k * self.T) / self.T
        amp = a.amp * (a.decae ** k)
        d = (u / a.baja) ** 2 if u < a.baja else (1.0 - (u - a.baja) / (1.0 - a.baja)) ** 2   # cae (ease-in) · toca · vuelve (ease-out)
        return 1.0, amp * d

    def region(self, esc, dy):
        """RGBA (rw×rh) con la flecha (dorado) sobre su nube, escalada `esc` desde su centro y corrida `dy` px abajo."""
        a = self.a
        cx0, cy0 = a.ancho / 2.0, a.alto / 2.0
        pts = []
        for (px, py) in self.contorno:
            x = a.cx + esc * (px - cx0)
            y = self.cy0 + dy + esc * (py - cy0)
            pts.append(((x - self.rx) * SS, (y - self.ry) * SS))
        m = Image.new("L", (self.rw * SS, self.rh * SS), 0)
        ImageDraw.Draw(m).polygon(pts, fill=255)
        m = m.resize((self.rw, self.rh), Image.BOX)             # cobertura exacta por píxel
        out = Image.new("RGBA", (self.rw, self.rh), NEGRO + (0,))
        if not a.sin_nube:
            nube = m.filter(ImageFilter.GaussianBlur(self.sig_nube)).point(lambda v: int(min(255, v * 1.9) * 0.60))
            sombra = (ImageChops.offset(m, 0, int(round(self.dy_sombra))).filter(ImageFilter.GaussianBlur(self.sig_sombra))
                      .point(lambda v: int(v * 0.50)))
            out.putalpha(ImageChops.screen(nube, sombra))
        oro = Image.new("RGBA", (self.rw, self.rh), self.color + (0,))
        oro.putalpha(m)
        out.alpha_composite(oro)
        return out

    def cuadro(self, t):
        """Lienzo completo 1080×1920 RGBA (np.uint8) de la flecha en el instante t (transparente si no se ve)."""
        fr = np.zeros((H, W, 4), np.uint8)
        e = self.estado(t)
        if e is None or e[0] <= 0.01:
            return fr
        r = self.region(*e)
        fr[self.ry:self.ry + self.rh, self.rx:self.rx + self.rw] = np.asarray(r)
        return fr


def escribir_mov(fl, out_mov):
    a = fl.a
    n = int(math.ceil((a.dur + a.cola) * a.fps - 1e-6))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", f"{a.fps}", "-i", "-",
           "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le",
           "-vendor", "apl0", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(out_mov)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, creationflags=NO_WINDOW)
    traza = []
    for i in range(n):
        t = (i + 0.5) / a.fps
        p.stdin.write(fl.cuadro(t).tobytes())
        e = fl.estado(t)
        traza.append(None if e is None else [round(e[0], 4), round(e[1], 2)])
    p.stdin.close()
    rc = p.wait()
    if rc:
        sys.exit(f"!! ffmpeg (prores) rc {rc}")
    return n, traza


def sobre(fl, fondo, t):
    bg = Image.open(fondo).convert("RGBA")
    if bg.size != (W, H):
        bg = bg.resize((W, H), Image.LANCZOS)
    bg.alpha_composite(Image.fromarray(fl.cuadro(t), "RGBA"))
    return bg


def tira(fl, fondo, tiempos, out_png):
    a = fl.a
    cw, ch = 400, 440
    x0 = max(0, min(W - cw, a.cx - cw // 2))
    y0 = max(0, min(H - ch, int(a.base - 300)))
    cols = 4
    filas = int(math.ceil(len(tiempos) / cols))
    hoja = Image.new("RGB", (cols * cw, filas * ch), (20, 20, 20))
    try:
        fnt = ImageFont.truetype("arial.ttf", 22)
    except Exception:   # noqa: BLE001
        fnt = ImageFont.load_default()
    for k, t in enumerate(tiempos):
        im = sobre(fl, fondo, t).convert("RGB").crop((x0, y0, x0 + cw, y0 + ch))
        d = ImageDraw.Draw(im)
        e = fl.estado(t)
        d.text((8, 6), f"t={t:.2f}s  esc={'-' if e is None else f'{e[0]:.2f}'}  dy={'-' if e is None else f'{e[1]:.0f}'}", fill=(255, 255, 0), font=fnt)
        hoja.paste(im, ((k % cols) * cw, (k // cols) * ch))
    hoja.save(out_png)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, help="ruta del .mov (ProRes 4444 con alfa)")
    ap.add_argument("--cx", type=int, default=540, help="x del centro de la flecha")
    ap.add_argument("--base", type=int, default=1800, help="y de la PUNTA de la flecha en reposo")
    ap.add_argument("--ancho", type=int, default=150)
    ap.add_argument("--alto", type=int, default=210)
    ap.add_argument("--dur", type=float, default=1.26, help="s visibles planeados (entrada → salida seca)")
    ap.add_argument("--cola", type=float, default=0.30, help="s EXTRA en reposo tras --dur (margen para cortar con --hasta)")
    ap.add_argument("--pop", type=float, default=0.15)
    ap.add_argument("--rebotes", type=int, default=2)
    ap.add_argument("--amp", type=float, default=50.0, help="px que baja el 1.er rebote")
    ap.add_argument("--decae", type=float, default=0.72, help="amplitud del rebote k+1 = decae × la del k")
    ap.add_argument("--reposo", type=float, default=0.15, help="s quieta arriba antes de la salida")
    ap.add_argument("--baja", type=float, default=0.40, help="fracción de cada rebote que dura la caída (el resto, la vuelta)")
    ap.add_argument("--color", default="C8941E")
    ap.add_argument("--sin-nube", action="store_true")
    ap.add_argument("--fps", type=float, default=30.0)
    ap.add_argument("--png", help="escribe la flecha QUIETA (reposo, 1080×1920 transparente)")
    ap.add_argument("--sobre", help="fondo 1080×1920 para una prueba compuesta (con --t y --sobre-out)")
    ap.add_argument("--t", type=float, default=0.40)
    ap.add_argument("--sobre-out")
    ap.add_argument("--tira", help="fondo para una hoja de cuadros (con --tira-out y --tira-t)")
    ap.add_argument("--tira-out")
    ap.add_argument("--tira-t", default="0.03,0.10,0.20,0.35,0.50,0.70,0.90,1.15")
    ap.add_argument("--entra", type=float, default=None, help="(sólo .json) segundo del clip donde entra (inicio de «Tocá»)")
    ap.add_argument("--sale", type=float, default=None, help="(sólo .json) segundo del clip donde sale (fin de «abajo»)")
    ap.add_argument("--nota", default="")
    ap.add_argument("--forzar", action="store_true")
    a = ap.parse_args()

    fl = Flecha(a)
    if a.sobre and a.sobre_out:
        sobre(fl, a.sobre, a.t).convert("RGB").save(a.sobre_out)
        print(f"   prueba: {a.sobre_out} (t={a.t})")
    if a.tira and a.tira_out:
        tira(fl, a.tira, [float(x) for x in a.tira_t.split(",")], a.tira_out)
        print(f"   hoja: {a.tira_out}")
    if a.png:
        Image.fromarray(fl.cuadro(a.pop + 1e-3), "RGBA").save(a.png, optimize=True)
        print(f"   quieta: {a.png}")
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    side = out.with_suffix(".json")
    ya = [str(p) for p in (out, side) if p.exists()]
    if ya and not a.forzar:
        sys.exit("!! ya existe (no se pisa; usá otro --out o --forzar):\n   " + "\n   ".join(ya))
    n, traza = escribir_mov(fl, out)
    ax0, ay0 = a.cx - a.ancho / 2.0, a.base - a.alto
    info = {
        "origen": "flecha_dorada",
        "fecha": "2026-10-28",
        "archivo": str(out),
        "formato": "ProRes 4444 yuva444p10le (BT.709 tv), alfa recto",
        "lienzo": [W, H], "fps": a.fps, "cuadros": n, "dur_archivo_s": round(n / a.fps, 4),
        "dur_planeada_s": a.dur, "cola_s": a.cola,
        "tiempos_clip": {"clip": "02.mp4 (CTA)", "entra_s": a.entra, "sale_s": a.sale, "palabra_entra": "Tocá", "palabra_sale": "abajo"},
        "animacion": {"pop_s": a.pop, "rebotes": a.rebotes, "periodo_rebote_s": round(fl.T, 4),
                      "amp_px": [round(a.amp * a.decae ** k, 1) for k in range(a.rebotes)], "baja_frac": a.baja, "reposo_s": a.reposo,
                      "cada_cuadro_(escala,dy)": traza},
        "flecha": {"ancho": a.ancho, "alto": a.alto, "cx": a.cx, "base_punta_y": a.base,
                   "caja_reposo": [round(ax0), round(ay0), round(ax0 + a.ancho), a.base],
                   "caja_rebote_max": [round(ax0), round(ay0 + a.amp), round(ax0 + a.ancho), round(a.base + a.amp)],
                   "region_con_nube": [fl.rx, fl.ry, fl.rx + fl.rw, fl.ry + fl.rh]},
        "color": "#" + a.color.upper().lstrip("#"),
        "nube": None if a.sin_nube else {"color": "#1A1A1A", "sigma_px": round(fl.sig_nube, 2), "max_alfa": 0.60,
                                         "sombra_corta": {"dy_px": round(fl.dy_sombra, 2), "sigma_px": round(fl.sig_sombra, 2), "alfa": 0.50}},
        "nota": a.nota,
        "aplicar": "python scripts/componer/overlay_alfa.py %s --video <IN.mp4> --out-video <OUT.mp4> --t0 <T0 de «Tocá» en el timeline> "
                   "--hasta <T1 fin de «abajo»> --x 0 --y 0" % out,
        "re_render": "python scripts/componer/flecha_dorada.py --out <nuevo>.mov --dur <T1-T0> [--base N] [--cx N]",
        "sha1": hashlib.sha1(out.read_bytes()).hexdigest(),
    }
    side.write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"   {out}  ({n} cuadros, {n / a.fps:.3f} s; planeado {a.dur} s + cola {a.cola} s; región {fl.rw}x{fl.rh} en ({fl.rx},{fl.ry}))")
    print(f"   caja en reposo {info['flecha']['caja_reposo']} · punta máx. {a.base + a.amp} · {side}")


if __name__ == "__main__":
    main()
