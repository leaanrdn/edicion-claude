# -*- coding: utf-8 -*-
"""cielo_timelapse.py — CIELO EN TIMELAPSE DIBUJADO con código (28-10, HERRAMIENTA H69 ad5 S3).

QUÉ HACE
  Un cielo plano/dibujado sobre una silueta de techos de barrio (casas, tanque de agua, antenas, árbol) que pasa
  VARIOS DÍAS acelerándose: el sol cruza el cielo y se pone, viene la noche (luna creciente, estrellas que giran,
  ventanas que se encienden) y vuelve el sol. Tras `--ciclos` noches termina en un AMANECER DORADO (halo y rayos,
  borde de los techos en `--oro` #C8941E) que queda quieto y vivo hasta el final = alivio.
  SIN NINGÚN TEXTO (choca con `texto_vs_cara_final`; el «día 1 / día 90» lo dice el subtítulo).
  Nació para reemplazar otro render de `linea_tiempo_placa.py` en un hook FOUNDER (regla 28-10: una placa
  re-renderizada con otro texto = MISMO recurso). No es línea de tiempo, contador, calendario, reloj, onda,
  checklist ni pizarra.

TIEMPO (relativo al inicio del clip = inicio del plano con `in` 0)
  --fase0    en qué momento del día 1 arranca (0 = salida del sol, 0.25 = mediodía; default 0.22: sol alto, día claro).
  --ciclos   noches que pasan antes del amanecer final (default 3).
  --llegada  s en que el sol del ÚLTIMO amanecer asoma entre los techos (default 1.20; H69 ad5: «90» ataca a 1,12 s).
  --acel     cuánto más rápido va el último día que el primero (1.8) · --freno velocidad relativa al llegar (0.30).
  Después de la llegada el sol sigue subiendo despacio (`--deriva` días/s, `--tau`): el cuadro nunca se congela.
  ⛔ ANTI-PARPADEO: cada ciclo dura ≥ `--min-ciclo` cuadros (10) o FRENA, y el brillo del cielo sigue la altura del
  sol en una curva SIN mesetas (día y noche = mitades iguales, `--luz-dia` 0.5): el cambio por cuadro es una RAMPA.
  Un día/noche más corto parpadea y lo leen como cortes el scene-detect de `micro_plano` y `cuadro_intruso`.
  Motion blur: cada cuadro promedia sub-cuadros (`--obturador` 0.75 de cuadro; más sub-cuadros cuanto más rápido).

GEOMETRÍA
  Lienzo 1080×1920. La ventana VISIBLE del split `orden: clip_arriba` sale de `--costura` 1056 y `--fundido` 128
  igual que `split_aroll.py`: franja_y = (1920 − (costura + fundido/2)) // 2 = 400 → se ve el clip y 400…1392 opaco y
  1392…1520 en degradé (salida y 0…992 / 992…1120). `--franja-y` lo pisa. Lo importante va dentro de esa ventana:
  techos a `--horizonte` 0.70 de la parte opaca (salida ≈ y 694), cima del arco del sol a `--cima` 170 px de la salida,
  el amanecer final en el hueco de techos bajos de la izquierda (x ≈ 0,2 del ancho). Bajo el horizonte, fachadas
  oscuras: el sub en la costura queda sobre fondo oscuro.

COLORES (hex, todos parametrizables)
  --dia ARRIBA MEDIO HORIZONTE · --noche ARRIBA MEDIO HORIZONTE · --amanecer-final ARRIBA MEDIO HORIZONTE ·
  --techo DIA NOCHE · --ventana · --oro (#C8941E: halo del sol final y borde de los techos).
  `--gris-dia1` 0.45 = el día 1 sale desaturado y cada día se calienta hasta el amanecer dorado.

SALIDAS
  --out <mp4>  H.264 High yuv420p bt709, 30 fps, sin audio (mismo codificador que `linea_tiempo_placa.py`).
  <mp4>.json   sidecar: salidas/puestas del sol, sub-cuadros, PARPADEO medido (salto de celda, intrusos del clip solo
               y del split simulado, scene≈ como `micro_plano`), oro medido en el mp4 decodificado, sha1, comando.
  --tira <png> [--tira-t t…]       hoja de contacto de la FRANJA del split (salida y 0…costura) con n.º de cuadro y tiempo.
  --cuadros <dir> [--cuadros-t t…] JPG 540 de ancho de la franja (default: mediodía 1, medianoche 1, final) para
               `leer_frames.py --local` + `<dir>/tres_momentos.jpg` (los 3 en fila, numerados).
  Nunca pisa (re-render = `--forzar`). ~30-60 s, sin GPU.

USO (H69 ad5 S3)
  python scripts/componer/cielo_timelapse.py --out "<proy>/ad5/broll/h69-ad5-cielo-timelapse.mp4" --dur 2.4 \\
      --llegada 1.2 --ciclos 3 --tira "C:/Users/user/Downloads/MUESTRA-H69-ad5-cielo.png" --cuadros <scratch>/cuadros
"""
import argparse
import hashlib
import json
import math
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

REPO = Path(__file__).resolve().parents[2]
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)
FUENTE = REPO / "fonts" / "RedHatDisplay-Bold.ttf"
LUMA = np.array([0.2126, 0.7152, 0.0722], np.float32)

try:
    import cv2  # noqa: E402
except Exception:  # sin cv2 se achica con PIL
    cv2 = None


# ───────────────────────────── utilidades ─────────────────────────────
def hx(s):
    s = str(s).strip().lstrip("#")
    if len(s) != 6:
        raise argparse.ArgumentTypeError(f"color hex de 6 dígitos: {s!r}")
    return np.array([int(s[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255.0


def suave(a, b, x):
    """smoothstep de a a b (con a > b baja)."""
    t = min(1.0, max(0.0, (float(x) - a) / (b - a)))
    return t * t * (3.0 - 2.0 * t)


def mezcla(a, b, t):
    return a + (b - a) * t


def desaturar(c, k):
    g = float(np.dot(c, LUMA))
    return g + (c - g) * (1.0 - k)


def achicar(img, w, h):
    if cv2 is not None:
        return cv2.resize(img, (w, h), interpolation=cv2.INTER_AREA)
    return np.asarray(Image.fromarray(img).resize((w, h), Image.BOX))


# ───────────────────────────── tiempo → fase ─────────────────────────────
class Reloj:
    """fase φ = n.º de días: φ entero = salida del sol; φ = n + luz_dia = puesta."""

    def __init__(s, a):
        s.L, s.C, s.f0, s.D = a.llegada, float(a.ciclos), a.fase0, a.luz_dia
        ts = np.linspace(0.0, s.L, 40001)
        u = ts / s.L
        # velocidad relativa: arranca en 1/acel (el 1.er día se LEE), llega a 1 en `--arranque` s, sigue subiendo
        # un 20 % (los días se aceleran) y en la fracción final `--frenado` baja hasta `--freno` (amanecer lento).
        fr0, v0, t_arr = 1.0 - a.frenado, 1.0 / max(1.0, a.acel), max(1e-3, a.arranque)
        forma = np.array([(v0 + (1.0 - v0) * suave(0.0, t_arr, x * s.L)) * (1.0 + 0.2 * min(1.0, x / fr0))
                          * (1.0 - (1.0 - a.freno) * suave(fr0, 1.0, x)) for x in u])
        S = np.concatenate([[0.0], np.cumsum((forma[1:] + forma[:-1]) * 0.5 * np.diff(ts))])
        tot = s.C - s.f0
        if tot <= 0:
            sys.exit("!! --ciclos tiene que ser mayor que --fase0")
        s.ts, s.phi = ts, s.f0 + tot * S / S[-1]
        s.vL = tot * forma[-1] / S[-1]
        s.deriva, s.tau = a.deriva, max(1e-3, a.tau)

    def fase(s, t):
        if t <= 0:
            return s.f0 + t * (s.phi[1] - s.phi[0]) / (s.ts[1] - s.ts[0])
        if t <= s.L:
            return float(np.interp(t, s.ts, s.phi))
        dt = t - s.L
        return s.C + s.deriva * dt + (s.vL - s.deriva) * s.tau * (1.0 - math.exp(-dt / s.tau))

    def vel(s, t, h=1e-3):
        return (s.fase(t + h) - s.fase(t - h)) / (2 * h)


def elevacion(phi, D):
    f = phi - math.floor(phi)
    if f < D:
        return math.sin(math.pi * f / D)
    return -math.sin(math.pi * (f - D) / (1.0 - D))


def manana(phi, D):
    """1 en la salida del sol, 0 en la puesta (tiñe el crepúsculo: amanecer rosado vs atardecer naranja)."""
    f = phi - math.floor(phi)
    if f < D:
        return 0.5 + 0.5 * math.cos(math.pi * f / D)
    return 0.5 - 0.5 * math.cos(math.pi * (f - D) / (1.0 - D))


def eventos(R, dur, fps):
    """Salidas/puestas/mediodías/medianoches dentro del clip (tiempos en s)."""
    ts = np.arange(0.0, dur + 1e-9, 1.0 / (fps * 40))
    ph = np.array([R.fase(t) for t in ts])
    D = R.D
    out = []
    for nombre, off in (("salida", 0.0), ("mediodia", D / 2), ("puesta", D), ("medianoche", (1 + D) / 2)):
        k = np.floor(ph - off)
        idx = np.nonzero(np.diff(k) > 0)[0]
        for i in idx:
            out.append((float(ts[i + 1]), nombre, float(round(ph[i + 1], 3))))
    return sorted(out)


# ───────────────────────────── escena ─────────────────────────────
class Escena:
    def __init__(s, a):
        s.a = a
        s.W, s.H, s.fps = a.ancho, a.alto, a.fps
        k = s.k = s.W / 1080.0
        F2 = (max(2, a.fundido) // 2 * 2) // 2
        s.fy = a.franja_y if a.franja_y is not None else max(0, (s.H - (a.costura + F2)) // 2)
        s.y_opaco = s.fy + a.costura - F2                      # último renglón opaco del split
        s.yh = int(round(s.fy + a.horizonte * (s.y_opaco - s.fy)))
        s.r_sol = a.sol * k
        s.r_luna = 0.68 * s.r_sol
        s.cx = s.W / 2.0
        s.arco_a = 0.30 * s.W
        s.y_base = s.yh + 0.6 * s.r_sol
        s.arco_b = s.y_base - (s.fy + a.cima)
        s.D = a.luz_dia
        s.ysky = min(s.H, s.yh + int(80 * k))                  # renglones donde vive el cielo (buffers)
        s.dither = (np.random.default_rng(11).random((s.H, s.W, 1), dtype=np.float32) - 0.5) / 255.0
        s.rng = np.random.default_rng(a.semilla)
        s._paleta()
        s._siluetas()
        s._estrellas()
        s._nubes()
        yy = np.arange(s.H, dtype=np.float32)
        sv = np.clip((yy - s.fy) / max(1.0, s.yh - s.fy), 0.0, 1.0)
        s.w_mid = np.clip(1.0 - np.abs(sv - 0.55) / 0.45, 0.0, 1.0) ** 1.2
        s.w_top = np.clip((0.55 - sv) / 0.55, 0.0, 1.0)
        s.w_hor = np.clip((sv - 0.55) / 0.45, 0.0, 1.0)
        tot = s.w_top + s.w_mid + s.w_hor
        s.w_top, s.w_mid, s.w_hor = s.w_top / tot, s.w_mid / tot, s.w_hor / tot
        hg = 0.30 * (s.yh - s.fy)
        s.V = np.exp(-np.clip(s.yh - yy, 0.0, None) / hg).astype(np.float32)
        s.xs = np.arange(s.W, dtype=np.float32) + 0.5

    # ── colores ──
    def _paleta(s):
        a = s.a
        s.P_dia = [hx(c) for c in a.dia]
        s.P_noche = [hx(c) for c in a.noche]
        # crepúsculo = luma A MITAD de camino entre noche y día (el color cálido lo pone el resplandor): con el
        # crepúsculo tan claro como el día, toda la subida de luz caía en medio ciclo y el salto por cuadro se duplicaba
        s.P_dawn = [hx(c) for c in ("263670", "4E4A80", "8A5E6E")]
        s.P_dusk = [hx(c) for c in ("27306A", "57467A", "9A5A50")]
        s.P_oro = [hx(c) for c in a.amanecer_final]
        s.oro = hx(a.oro)
        s.techo_dia, s.techo_noche = hx(a.techo[0]), hx(a.techo[1])
        s.techo_cal = hx("2A1E22")
        s.ventana = hx(a.ventana)
        s.glow_dawn, s.glow_dusk, s.glow_oro = hx("FF9E5E"), hx("FF7A45"), hx("F2B44A")

    def paleta(s, l, m, G, gris):
        tw = [mezcla(s.P_dusk[i], s.P_dawn[i], m) for i in range(3)]
        if l < 0.5:
            c = [mezcla(s.P_noche[i], tw[i], l / 0.5) for i in range(3)]
        else:
            c = [mezcla(tw[i], s.P_dia[i], (l - 0.5) / 0.5) for i in range(3)]
        c = [desaturar(x, gris) for x in c]
        return [mezcla(c[i], s.P_oro[i], G) for i in range(3)]

    # ── siluetas (máscaras con antialias ×3) ──
    def _siluetas(s):
        W, H, k, yh = s.W, s.H, s.k, s.yh
        SUP = 3
        y_top = max(0, yh - int(300 * k))
        hh = H - y_top

        def lienzo():
            im = Image.new("L", (W * SUP, hh * SUP), 0)
            return im, ImageDraw.Draw(im)

        def R(d, x0, y0, x1, y1):
            d.rectangle([x0 * k * SUP, (y0 - y_top) * SUP, x1 * k * SUP - 1, (y1 - y_top) * SUP - 1], fill=255)

        def E(d, x0, y0, x1, y1):
            d.ellipse([x0 * k * SUP, (y0 - y_top) * SUP, x1 * k * SUP, (y1 - y_top) * SUP], fill=255)

        def C(d, x, y, r):
            E(d, x - r, y - r, x + r, y + r)

        def Pg(d, pts):
            d.polygon([(x * k * SUP, (y - y_top) * SUP) for x, y in pts], fill=255)

        def tanque(d, x0, x1, ytecho, alto):
            yb = ytecho - 0.45 * alto
            R(d, x0, yb - alto, x1, yb)
            E(d, x0, yb - alto - 0.22 * alto, x1, yb - alto + 0.22 * alto)
            R(d, x0 + 6, yb, x0 + 12, ytecho)
            R(d, x1 - 12, yb, x1 - 6, ytecho)

        def antena(d, x, ybase, alto, travesanos=2):
            R(d, x - 2, ybase - alto, x + 2, ybase)
            for j in range(travesanos):
                yy = ybase - alto + 18 + j * 22
                ancho = 34 - j * 10
                R(d, x - ancho / 2, yy, x + ancho / 2, yy + 4)

        # capa LEJANA (ciudad de fondo, más clara)
        imf, df = lienzo()
        for x0, x1, h in ((0, 70, 190), (70, 150, 120), (300, 365, 165), (365, 470, 205), (470, 545, 140),
                          (585, 690, 175), (690, 785, 112), (785, 885, 205), (885, 965, 222), (965, 1080, 185)):
            R(df, x0, yh - h, x1, H)
        antena(df, 420, yh - 205, 46, 1)
        antena(df, 925, yh - 222, 40, 1)
        R(df, 150, yh + 30, 300, H)     # el hueco del amanecer queda bajo en las dos capas

        # capa CERCANA (barrio)
        imn, dn = lienzo()
        R(dn, 0, yh - 60, 150, H)                     # 1 · edificio con tanque
        R(dn, 0, yh - 68, 150, yh - 58)
        tanque(dn, 38, 108, yh - 68, 58)
        R(dn, 150, yh + 18, 300, H)                   # 2 · casa baja (hueco del amanecer)
        R(dn, 150, yh + 12, 300, yh + 20)
        R(dn, 300, yh - 118, 430, H)                  # 3 · bloque alto con antena
        antena(dn, 372, yh - 118, 92, 3)
        Pg(dn, [(430, H), (430, yh - 22), (515, yh - 94), (600, yh - 22), (600, H)])   # 4 · casa a dos aguas
        R(dn, 556, yh - 104, 578, yh - 50)
        R(dn, 550, yh - 112, 584, yh - 102)
        R(dn, 600, yh + 10, 705, H)                   # 5 · árbol + tapial
        C(dn, 632, yh - 34, 40)
        C(dn, 668, yh - 58, 46)
        C(dn, 700, yh - 30, 36)
        R(dn, 658, yh - 30, 674, H)
        R(dn, 705, yh - 52, 860, H)                   # 6 · edificio con terraza y tanque chico
        R(dn, 760, yh - 80, 860, yh - 50)
        tanque(dn, 792, 838, yh - 80, 40)
        R(dn, 860, yh - 150, 1080, H)                 # 7 · bloque alto escalonado con antena
        R(dn, 905, yh - 176, 1010, yh - 148)
        antena(dn, 962, yh - 176, 78, 2)

        def a_mascara(im):
            m = np.asarray(im.resize((W, hh), Image.BOX), np.float32) / 255.0
            full = np.zeros((H, W), np.float32)
            full[y_top:] = m
            return full

        s.m_far = a_mascara(imf)
        s.m_near = a_mascara(imn)
        s.y_sil = y_top
        # borde superior de los techos cercanos (luz rasante del amanecer final)
        sh = max(2, int(round(4 * k)))
        borde = np.clip(s.m_near - np.roll(s.m_near, sh, axis=0), 0.0, 1.0)
        borde[: y_top + sh] = 0
        s.m_borde = borde
        # ventanas: (x0, y0, x1, y1, umbral) — se encienden de a una al caer la noche
        vent = []
        rng = np.random.default_rng(s.a.semilla + 1)
        for x0, x1, ytecho in ((0, 150, yh - 60), (300, 430, yh - 118), (705, 860, yh - 52), (860, 1080, yh - 150),
                               (430, 600, yh - 22), (150, 300, yh + 18)):
            cols = np.arange(x0 + 18, x1 - 26, 36)
            for fila in range(14):
                y0 = ytecho + 34 + fila * 46
                if y0 > H:
                    break
                for xc in cols:
                    if rng.random() < 0.38:
                        continue
                    vent.append((int(xc * k), int(y0), int((xc + 18) * k), int(y0 + 24 * k), float(rng.random())))
        s.ventanas = vent

    # ── estrellas ──
    def _estrellas(s):
        a, k = s.a, s.k
        s.pivote = np.array([s.cx, s.fy - 900 * k])
        n = a.estrellas
        rng = s.rng
        r = rng.uniform(780 * k, (s.yh - 30 * k) - s.pivote[1], n)
        ang = rng.uniform(-1.25, 1.25, n)
        s.st_r, s.st_ang = r, ang
        s.st_b = rng.uniform(0.35, 1.0, n)
        s.st_ph = rng.uniform(0, 1, n)
        s.st_big = rng.random(n) < 0.12

        def sprite(sig, chispa):
            h = int(math.ceil(sig * (9 if chispa else 3.2)))
            yy, xx = np.mgrid[-h:h + 1, -h:h + 1].astype(np.float32)
            g = np.exp(-(xx ** 2 + yy ** 2) / (2 * sig * sig))
            if chispa:
                g = np.maximum(g, np.exp(-(yy ** 2) / (2 * (0.45 * sig) ** 2)) * np.exp(-np.abs(xx) / (2.8 * sig)) * 0.8)
                g = np.maximum(g, np.exp(-(xx ** 2) / (2 * (0.45 * sig) ** 2)) * np.exp(-np.abs(yy) / (2.8 * sig)) * 0.8)
            return g.astype(np.float32)

        s.spr_chica = sprite(1.25 * k, False)
        s.spr_grande = sprite(1.9 * k, True)

    # ── nubes ──
    def _nubes(s):
        k = s.k
        s.nubes = []
        defs = [((120, 170, 300, 480), [(60, 75, 42), (120, 50, 56), (192, 60, 48), (248, 82, 34)], 300, 112),
                ((640, 330, 230, 380), [(46, 58, 32), (98, 38, 44), (156, 50, 36), (196, 66, 24)], 230, 88)]
        for (x0, yoff, ancho, vel), circs, w, h in defs[: s.a.nubes]:
            SUP = 3
            im = Image.new("L", (int(w * k * SUP), int(h * k * SUP)), 0)
            d = ImageDraw.Draw(im)
            for cx, cy, r in circs:
                d.ellipse([(cx - r) * k * SUP, (cy - r) * k * SUP, (cx + r) * k * SUP, (cy + r) * k * SUP], fill=255)
            base_y0 = (max(cy for _, cy, _ in circs)) * k * SUP
            d.rounded_rectangle([18 * k * SUP, base_y0 - 20 * k * SUP, (w - 18) * k * SUP, base_y0 + 22 * k * SUP],
                                radius=int(22 * k * SUP), fill=255)
            alfa = np.asarray(im.resize((int(w * k), int(h * k)), Image.BOX), np.float32) / 255.0
            hh = alfa.shape[0]
            sombra = np.linspace(0.0, 1.0, hh, dtype=np.float32)[:, None] ** 1.3 * np.ones_like(alfa)
            s.nubes.append(dict(x0=x0 * k, y=s.fy + yoff * k, vel=vel * k, alfa=alfa, sombra=sombra))
        s.nube_dia = (hx("FFFFFF"), hx("D9E4F2"))
        s.nube_dawn = (hx("F6CDCB"), hx("F2A07B"))
        s.nube_dusk = (hx("EAA7B2"), hx("E9774E"))
        s.nube_noche = (hx("2A3360"), hx("1A2146"))
        s.nube_oro = (hx("F9DDAE"), hx("F0A060"))

    # ── posición del sol / luna ──
    def pos_sol(s, phi):
        f = phi - math.floor(phi)
        if f > (1 + s.D) / 2:
            f -= 1.0
        th = math.pi * f / s.D
        return s.cx - s.arco_a * math.cos(th), s.y_base - s.arco_b * math.sin(th)

    def pos_luna(s, phi):
        f = phi - math.floor(phi)
        if f < s.D / 2:
            f += 1.0
        th = math.pi * (f - s.D) / (1.0 - s.D)
        return s.cx - s.arco_a * math.cos(th), s.y_base - 0.82 * s.arco_b * math.sin(th)

    # ── dibujo en buffers ──
    def _caja(s, cx, cy, rad):
        x0, x1 = max(0, int(cx - rad)), min(s.W, int(cx + rad) + 1)
        y0, y1 = max(0, int(cy - rad)), min(s.ysky, int(cy + rad) + 1)
        if x0 >= x1 or y0 >= y1:
            return None
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        return x0, x1, y0, y1, np.sqrt((xx + 0.5 - cx) ** 2 + (yy + 0.5 - cy) ** 2)

    def halo(s, ADD, cx, cy, rg, color, amp):
        c = s._caja(cx, cy, 2.6 * rg)
        if c is None or amp <= 0:
            return
        x0, x1, y0, y1, d = c
        ADD[y0:y1, x0:x1] += (amp * np.exp(-(d / rg) ** 2))[..., None] * color

    def disco(s, P, A, cx, cy, r, c_centro, c_borde, alfa):
        c = s._caja(cx, cy, r + 2)
        if c is None or alfa <= 0:
            return
        x0, x1, y0, y1, d = c
        al = np.clip(r - d + 0.5, 0.0, 1.0) * alfa
        t = np.clip(d / r, 0.0, 1.0)[..., None] ** 2
        col = c_centro + (c_borde - c_centro) * t
        P[y0:y1, x0:x1] += al[..., None] * col
        A[y0:y1, x0:x1] += al

    def luna(s, P, A, cx, cy, r, color, alfa):
        c = s._caja(cx, cy, r + 2)
        if c is None or alfa <= 0:
            return
        x0, x1, y0, y1, d = c
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        d2 = np.sqrt((xx + 0.5 - (cx + 0.42 * r)) ** 2 + (yy + 0.5 - (cy - 0.18 * r)) ** 2)
        al = np.clip(r - d + 0.5, 0.0, 1.0) * np.clip(d2 - 0.92 * r + 0.5, 0.0, 1.0) * alfa
        P[y0:y1, x0:x1] += al[..., None] * color
        A[y0:y1, x0:x1] += al

    def sprite_add(s, ADD, spr, x, y, amp, color):
        h = spr.shape[0] // 2
        xi, yi = int(round(x)), int(round(y))
        x0, x1, y0, y1 = xi - h, xi + h + 1, yi - h, yi + h + 1
        sx0, sy0 = max(0, -x0), max(0, -y0)
        x0c, y0c, x1c, y1c = max(0, x0), max(0, y0), min(s.W, x1), min(s.ysky, y1)
        if x0c >= x1c or y0c >= y1c:
            return
        sub = spr[sy0:sy0 + (y1c - y0c), sx0:sx0 + (x1c - x0c)]
        ADD[y0c:y1c, x0c:x1c] += (amp * sub)[..., None] * color

    # ── un sub-cuadro: acumula en los buffers ──
    def sub(s, t, phi, B):
        a, D, C = s.a, s.D, float(s.a.ciclos)
        e = elevacion(phi, D)
        m = manana(phi, D)
        l = 0.5 * (e + 1.0)
        G = suave(C - 0.16, C + 0.02, phi)
        gris = a.gris_dia1 * (1.0 - suave(0.2, C - 0.3, phi))
        top, mid, hor = s.paleta(l, m, G, gris)
        B["top"] += top
        B["mid"] += mid
        B["hor"] += hor
        # resplandor del horizonte (separable: perfil horizontal acumulado)
        xs_sol, ys_sol = s.pos_sol(phi)
        # ⛔ anti-parpadeo: el resplandor es ANCHO en fase (σ 0,6 de elevación ≈ ¼ de día) y moderado; angosto
        # (σ 0,26) duraba 1-2 cuadros en los días rápidos y daba saltos de 48 de luma en la celda del amanecer
        g_amp = 0.38 * math.exp(-(e / 0.6) ** 2) * (1.0 - G) + 0.60 * G
        g_col = mezcla(mezcla(s.glow_dusk, s.glow_dawn, m), s.glow_oro, G)
        g_col = desaturar(g_col, gris)
        hxp = 0.50 + 0.50 * np.exp(-((s.xs - xs_sol) / (0.50 * s.W)) ** 2)
        B["hglow"] += (g_amp * hxp)[:, None] * g_col
        # techos / ventanas / borde
        tc = s.techo_color(l, G, gris)
        B["techo"] += tc
        B["lejos"] += mezcla(hor, tc, 0.62)
        if s.ventanas:   # se encienden de a una al caer la noche; las de umbral > 0,65 nunca
            B["luz_vent"] += np.array([0.0 if u > 0.65 else suave(-0.02 - 0.5 * u, -0.12 - 0.5 * u, e) * (1.0 - G)
                                       for _, _, _, _, u in s.ventanas], np.float32)
        B["borde"] += G
        # sol
        alto = suave(-0.05, 0.40, e)
        c_c = mezcla(hx("FFD27A"), hx("FFF6DE"), alto)
        c_b = mezcla(hx("FF9442"), hx("FFE39A"), alto)
        c_c, c_b = mezcla(c_c, hx("FFF1C9"), G), mezcla(c_b, hx("F7C35F"), G)
        if e > -0.35:
            rg = s.r_sol * mezcla(3.2, 2.6, alto)
            amp = mezcla(0.30, 0.24, alto) * (1.0 - G)
            s.halo(B["ADD"], xs_sol, ys_sol, rg, desaturar(mezcla(hx("FF9A50"), hx("FFE7B0"), alto), gris), amp)
            s.disco(B["P1"], B["A1"], xs_sol, ys_sol, s.r_sol, desaturar(c_c, gris * 0.6), desaturar(c_b, gris * 0.6), 1.0)
        if G > 0:
            resp = 1.0 + 0.04 * math.sin(2 * math.pi * t / 0.8)
            s.halo(B["ADD"], xs_sol, ys_sol, s.r_sol * 5.6 * resp, s.oro, 0.62 * G)
            s.halo(B["ADD"], xs_sol, ys_sol, s.r_sol * 2.2, hx("F6C45E"), 0.45 * G)
        # luna + estrellas (de noche)
        vis_luna = suave(0.15, -0.25, e)
        if vis_luna > 0:
            xl, yl = s.pos_luna(phi)
            s.halo(B["ADD"], xl, yl, s.r_luna * 2.4, hx("B8C6FF"), 0.20 * vis_luna)
            s.luna(B["P1"], B["A1"], xl, yl, s.r_luna, hx("F2EED8"), vis_luna)
        vis_st = suave(-0.05, -0.40, e) * (1.0 - G)
        if vis_st > 0:
            ang = s.st_ang - a.giro * phi
            xs = s.pivote[0] + s.st_r * np.sin(ang)
            ys = s.pivote[1] + s.st_r * np.cos(ang)
            tw = 0.78 + 0.22 * np.sin(2 * math.pi * (t * 3.0 + s.st_ph))
            blanco = hx("F4F6FF")
            for i in range(len(xs)):
                if 0 <= xs[i] < s.W and s.fy - 40 <= ys[i] < s.yh - 20:
                    spr = s.spr_grande if s.st_big[i] else s.spr_chica
                    s.sprite_add(B["ADD"], spr, xs[i], ys[i], vis_st * s.st_b[i] * tw[i], blanco)
        # nubes
        if s.nubes:
            tw_n = [mezcla(s.nube_dusk[j], s.nube_dawn[j], m) for j in range(2)]
            if l < 0.5:
                cn = [mezcla(s.nube_noche[j], tw_n[j], l / 0.5) for j in range(2)]
            else:
                cn = [mezcla(tw_n[j], s.nube_dia[j], (l - 0.5) / 0.5) for j in range(2)]
            cn = [desaturar(mezcla(cn[j], s.nube_oro[j], G), gris) for j in range(2)]
            al_n = mezcla(0.80, 0.92, l)
            for nb in s.nubes:
                w = nb["alfa"].shape[1]
                per = s.W + w + 200 * s.k
                x = (nb["x0"] + nb["vel"] * phi) % per - w - 100 * s.k
                y0 = int(nb["y"] - nb["alfa"].shape[0] / 2)
                x0 = int(round(x))
                xa, xb = max(0, x0), min(s.W, x0 + w)
                if xa >= xb:
                    continue
                al = nb["alfa"][:, xa - x0: xb - x0] * al_n
                col = cn[0] + (cn[1] - cn[0]) * nb["sombra"][:, xa - x0: xb - x0, None]
                hh = al.shape[0]
                B["P2"][y0:y0 + hh, xa:xb] += al[..., None] * col
                B["A2"][y0:y0 + hh, xa:xb] += al
        return e

    def techo_color(s, l, G, gris):
        return desaturar(mezcla(mezcla(s.techo_noche, s.techo_dia, l), s.techo_cal, 0.55 * G), gris * 0.5)

    # ── un cuadro ──
    def cuadro(s, t, R):
        a = s.a
        W, H, ys = s.W, s.H, s.ysky
        v = abs(R.vel(t))
        largo_dia = math.pi * math.sqrt((s.arco_a ** 2 + s.arco_b ** 2) / 2.0) / s.D
        px = v / s.fps * largo_dia * a.obturador
        n = int(min(a.max_sub, max(1, math.ceil(px / (0.42 * s.r_sol)))))
        B = dict(top=np.zeros(3, np.float32), mid=np.zeros(3, np.float32), hor=np.zeros(3, np.float32),
                 hglow=np.zeros((W, 3), np.float32), techo=np.zeros(3, np.float32), lejos=np.zeros(3, np.float32),
                 luz_vent=np.zeros(len(s.ventanas), np.float32), borde=0.0,
                 ADD=np.zeros((ys, W, 3), np.float32), P1=np.zeros((ys, W, 3), np.float32),
                 A1=np.zeros((ys, W), np.float32), P2=np.zeros((ys, W, 3), np.float32), A2=np.zeros((ys, W), np.float32))
        es = []
        for j in range(n):
            tj = t + ((j + 0.5) / n - 0.5) * a.obturador / s.fps if n > 1 else t
            es.append(s.sub(t, R.fase(tj), B))
        inv = 1.0 / n
        top, mid, hor = B["top"] * inv, B["mid"] * inv, B["hor"] * inv
        col = (s.w_top[:, None] * top + s.w_mid[:, None] * mid + s.w_hor[:, None] * hor).astype(np.float32)
        img = np.broadcast_to(col[:, None, :], (H, W, 3)).copy()
        img += s.V[:, None, None] * (B["hglow"] * inv)[None, :, :]
        img[:ys] += B["ADD"] * inv
        A1 = np.clip(B["A1"] * inv, 0.0, 1.0)[..., None]
        img[:ys] = B["P1"] * inv + img[:ys] * (1.0 - A1)
        A2 = np.clip(B["A2"] * inv, 0.0, 1.0)[..., None]
        img[:ys] = B["P2"] * inv + img[:ys] * (1.0 - A2)
        # rayos del amanecer final (una vez por cuadro)
        phi = R.fase(t)
        G = suave(float(a.ciclos) - 0.16, float(a.ciclos) + 0.02, phi)
        if G > 0.01 and a.rayos > 0:
            xs_sol, ys_sol = s.pos_sol(phi)
            y1 = min(ys, s.yh + 40)
            yy, xx = np.mgrid[0:y1, 0:W].astype(np.float32)
            dx, dy = xx + 0.5 - xs_sol, yy + 0.5 - ys_sol
            d = np.sqrt(dx * dx + dy * dy)
            ang = np.arctan2(dy, dx)
            rayo = (0.5 + 0.5 * np.cos(a.rayos * ang + 0.35 * t)) ** 6
            caida = np.clip((d - 1.4 * s.r_sol) / (1.2 * s.r_sol), 0.0, 1.0) * np.exp(-d / (6.5 * s.r_sol))
            img[:y1] += (0.20 * G * rayo * caida)[..., None] * hx("F7D58A")
        y0s = s.y_sil
        far = (B["lejos"] * inv)
        near = (B["techo"] * inv)
        mf = s.m_far[y0s:, :, None]
        mn = s.m_near[y0s:, :, None]
        reg = img[y0s:]
        reg = reg * (1.0 - mf) + far * mf
        reg = reg * (1.0 - mn) + near * mn
        img[y0s:] = reg
        lv = B["luz_vent"] * inv
        for (x0, y0, x1, y1, _), lu in zip(s.ventanas, lv):
            if lu > 0.003 and y0 < H:
                img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1.0 - 0.92 * lu) + s.ventana * (0.92 * lu)
        br = B["borde"] * inv
        if br > 0.003:
            mb = s.m_borde[y0s:, :, None] * br
            img[y0s:] = img[y0s:] * (1.0 - mb) + s.oro * mb
        img += s.dither
        return (np.clip(img, 0.0, 1.0) * 255.0 + 0.5).astype(np.uint8), n, float(np.mean(es))


# ───────────────────────────── salidas auxiliares ─────────────────────────────
def leer_franja(mp4, W, fy, alto, ancho):
    h = int(round(alto * ancho / W)) // 2 * 2
    cmd = ["ffmpeg", "-v", "error", "-i", str(mp4), "-vf",
           f"crop={W}:{alto}:0:{fy},scale={ancho}:{h}:flags=area:in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True, creationflags=NO_WINDOW).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, ancho, 3)


def fuente(tam):
    try:
        return ImageFont.truetype(str(FUENTE), tam)
    except Exception:
        return ImageFont.load_default()


def hacer_tira(mp4, png, tiempos, fps, W, fy, costura):
    fr = leer_franja(mp4, W, fy, costura, 360)
    n = len(fr)
    idx = [min(n - 1, int(round(t * fps))) for t in tiempos]
    th, tw = fr.shape[1], fr.shape[2]
    pad, barra = 14, 46
    hoja = Image.new("RGB", (pad + len(idx) * (tw + pad), pad + th + barra + pad), (17, 17, 17))
    d = ImageDraw.Draw(hoja)
    f = fuente(24)
    for j, i in enumerate(idx):
        x = pad + j * (tw + pad)
        hoja.paste(Image.fromarray(fr[i]), (x, pad))
        rot = f"#{i + 1}  ·  {i / fps:.2f} s".replace(".", ",")
        d.text((x + 6, pad + th + 10), rot, fill=(235, 235, 235), font=f)
    png.parent.mkdir(parents=True, exist_ok=True)
    hoja.save(png)
    return [(i + 1, round(i / fps, 3)) for i in idx]


def hacer_cuadros(mp4, carpeta, tiempos, fps, W, fy, costura):
    fr = leer_franja(mp4, W, fy, costura, 540)
    n = len(fr)
    carpeta.mkdir(parents=True, exist_ok=True)
    salida = []
    for t in tiempos:
        i = min(n - 1, int(round(t * fps)))
        p = carpeta / f"cielo_{i / fps:.2f}s.jpg".replace(".", "_", 1)
        Image.fromarray(fr[i]).save(p, quality=92)
        salida.append(str(p))
    # los tres momentos en fila, numerados, para preguntar la progresión en UNA imagen
    th, tw = fr.shape[1], fr.shape[2]
    hoja = Image.new("RGB", (len(tiempos) * (tw + 20) + 20, th + 90), (20, 20, 20))
    d = ImageDraw.Draw(hoja)
    f = fuente(44)
    for j, t in enumerate(tiempos):
        i = min(n - 1, int(round(t * fps)))
        hoja.paste(Image.fromarray(fr[i]), (20 + j * (tw + 20), 70))
        d.text((20 + j * (tw + 20) + 8, 12), str(j + 1), fill=(240, 240, 240), font=f)
    p3 = carpeta / "tres_momentos.jpg"
    hoja.save(p3, quality=92)
    salida.append(str(p3))
    return salida


def medir_parpadeo(chicos, split, fps):
    """chicos/split: (n, 96, 54) gris. Usa el MISMO criterio que `cuadro_intruso.py` (importado) + scene≈ y salto."""
    sys.path.insert(0, str(REPO / "scripts" / "verificar"))
    res = {}
    try:
        import cuadro_intruso as CI
        for nombre, arr in (("clip", chicos), ("split", split)):
            c = arr.reshape(-1, 3, 32, 3, 18).mean(axis=(2, 4)).reshape(len(arr), 9)
            hs = CI.intrusos(c, arr)   # 16-11: con los píxeles = el mismo criterio que el gate (confirma por píxel)
            dif = np.abs(np.diff(c, axis=0)) if len(c) > 1 else np.zeros((1, 9))
            i, k = np.unravel_index(int(np.argmax(dif)), dif.shape)
            res[nombre] = {"intrusos": [round(h[0] / fps, 3) for h in hs], "salto_celda_max": round(float(dif[i, k]), 1),
                           "salto_en": {"t": round(float(i + 1) / fps, 3), "celda": f"{k // 3},{k % 3}"},
                           "saltos_mayores_40": int((dif >= 40).sum())}
    except Exception as ex:
        res["error"] = f"{type(ex).__name__}: {ex}"
    return res


def scene_aprox(lumas):
    """min(mafd, |Δmafd|)/100 como el select=scene de ffmpeg (sólo luma, 270×480)."""
    prev, mx, t_mx = None, 0.0, 0
    for i in range(1, len(lumas)):
        mafd = float(np.mean(np.abs(lumas[i] - lumas[i - 1])))
        if prev is not None:
            sc = min(mafd, abs(mafd - prev)) / 100.0
            if sc > mx:
                mx, t_mx = sc, i
        prev = mafd
    return mx, t_mx


def oro_medido(mp4, W, H, oro_hex):
    cmd = ["ffmpeg", "-v", "error", "-sseof", "-0.2", "-i", str(mp4), "-frames:v", "1", "-vf",
           "scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True, creationflags=NO_WINDOW).stdout
    fr = np.frombuffer(raw, np.uint8)[: W * H * 3].reshape(H, W, 3).astype(np.float32)
    o = hx(oro_hex) * 255.0
    d = np.abs(fr - o).max(axis=2)
    y, x = np.unravel_index(int(np.argmin(d)), d.shape)
    return {"rgb": [float(v) for v in fr[y, x]], "xy": [int(x), int(y)], "dif_max": float(d[y, x]),
            "px_a_menos_de_12": int((d < 12).sum())}


# ───────────────────────────── main ─────────────────────────────
def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--dur", type=float, default=2.4)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--ancho", type=int, default=1080)
    ap.add_argument("--alto", type=int, default=1920)
    ap.add_argument("--ciclos", type=int, default=3)
    ap.add_argument("--fase0", type=float, default=0.22)
    ap.add_argument("--llegada", type=float, default=1.32)
    ap.add_argument("--acel", type=float, default=2.5, help="velocidad pico / velocidad del arranque")
    ap.add_argument("--arranque", type=float, default=0.35, help="s hasta la velocidad pico")
    ap.add_argument("--freno", type=float, default=0.05, help="velocidad al llegar, relativa a la del 1.er día")
    ap.add_argument("--frenado", type=float, default=0.32, help="fracción final de --llegada en la que frena")
    ap.add_argument("--deriva", type=float, default=0.04, help="días/s que sigue subiendo el sol tras la llegada")
    ap.add_argument("--tau", type=float, default=0.30)
    ap.add_argument("--luz-dia", type=float, default=0.5, help="fracción del día con sol (0.5 = sin mesetas)")
    ap.add_argument("--min-ciclo", type=int, default=10, help="cuadros mínimos por ciclo día+noche (anti-parpadeo)")
    ap.add_argument("--forzar-ritmo", action="store_true", help="no frenar si un ciclo es más corto que --min-ciclo")
    ap.add_argument("--obturador", type=float, default=0.75)
    ap.add_argument("--max-sub", type=int, default=10)
    ap.add_argument("--costura", type=int, default=1056)
    ap.add_argument("--fundido", type=int, default=128)
    ap.add_argument("--franja-y", type=int, default=None)
    ap.add_argument("--horizonte", type=float, default=0.70)
    ap.add_argument("--cima", type=float, default=170)
    ap.add_argument("--sol", type=float, default=64, help="radio del sol en px (a 1080 de ancho)")
    ap.add_argument("--estrellas", type=int, default=90)
    ap.add_argument("--giro", type=float, default=0.28, help="rad por día que giran las estrellas")
    ap.add_argument("--nubes", type=int, default=2, choices=(0, 1, 2))
    ap.add_argument("--rayos", type=int, default=14, help="rayos del amanecer final (0 = sin rayos)")
    # día ↔ noche con amplitud de luma ACOTADA (≈ 90 en la fila de arriba del split): el salto por cuadro en el
    # ciclo más rápido queda < 40 (escalón que `cuadro_intruso` ya trata como corte)
    ap.add_argument("--dia", nargs=3, default=["2A5FAF", "3F7FCC", "7FB3E0"], metavar="HEX")
    ap.add_argument("--noche", nargs=3, default=["0E1533", "1A2652", "2E3B6E"], metavar="HEX")
    ap.add_argument("--amanecer-final", nargs=3, default=["24376B", "9A6B8A", "F7C66D"], metavar="HEX")
    ap.add_argument("--techo", nargs=2, default=["1E2840", "0A0E1C"], metavar="HEX")
    ap.add_argument("--ventana", default="FFC46B")
    ap.add_argument("--oro", default="C8941E")
    ap.add_argument("--gris-dia1", type=float, default=0.45)
    ap.add_argument("--semilla", type=int, default=7)
    ap.add_argument("--crf", type=int, default=14)
    ap.add_argument("--tira", type=Path)
    ap.add_argument("--tira-t", type=float, nargs="+")
    ap.add_argument("--cuadros", type=Path)
    ap.add_argument("--cuadros-t", type=float, nargs="+")
    ap.add_argument("--forzar", action="store_true")
    a = ap.parse_args()
    for c in [*a.dia, *a.noche, *a.amanecer_final, *a.techo, a.ventana, a.oro]:
        hx(c)
    if a.out.exists() and not a.forzar:
        sys.exit(f"!! ya existe {a.out} (re-render = --forzar)")
    if a.llegada >= a.dur:
        sys.exit("!! --llegada tiene que caer antes de --dur")
    t_ini = time.time()
    R = Reloj(a)
    ev = eventos(R, a.dur, a.fps)
    salidas = [t for t, n, _ in ev if n == "salida"]
    puestas = [t for t, n, _ in ev if n == "puesta"]
    ciclos = [round(b - x, 3) for lst in (salidas, puestas) for x, b in zip(lst, lst[1:])]
    corto = min(ciclos) if ciclos else None
    print(f"cielo_timelapse · {a.dur:.2f} s · {a.ciclos} noches · llegada {a.llegada:.2f} s")
    for t, n, ph in ev:
        print(f"  {t:5.2f} s  {n:<10} (fase {ph})")
    if corto is not None:
        print(f"  ciclo más corto: {corto:.3f} s = {corto * a.fps:.1f} cuadros (mín. {a.min_ciclo})")
        if corto * a.fps < a.min_ciclo - 0.01 and not a.forzar_ritmo:
            sys.exit(f"!! un ciclo dura {corto * a.fps:.1f} cuadros (< --min-ciclo {a.min_ciclo}): parpadea y "
                     "micro_plano/cuadro_intruso lo leen como cortes → menos --ciclos, más --llegada o menos --acel")
    E = Escena(a)
    F = max(2, a.fundido) // 2 * 2
    print(f"  ventana visible: clip y {E.fy}…{E.y_opaco} opaco, degradé hasta {E.y_opaco + F}"
          f" · horizonte y {E.yh} (salida {E.yh - E.fy})")
    a.out.parent.mkdir(parents=True, exist_ok=True)
    tmp = a.out.with_name(a.out.stem + ".tmp.mp4")
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{a.ancho}x{a.alto}", "-r", str(a.fps), "-i", "-",
           "-vf", "scale=out_color_matrix=bt709:out_range=tv,setparams=color_primaries=bt709:color_trc=bt709:"
                  "colorspace=bt709:range=tv,format=yuv420p",
           "-c:v", "libx264", "-preset", "medium", "-tune", "animation", "-crf", str(a.crf),
           "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
           "-color_range", "tv", "-movflags", "+faststart", "-an", str(tmp)]
    nf = int(round(a.dur * a.fps))
    chicos, split, lumas, subs = [], [], [], []
    gris_abajo = 110.0
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE, creationflags=NO_WINDOW)
    try:
        for i in range(nf):
            fr, n, _ = E.cuadro(i / a.fps, R)
            subs.append(n)
            pr.stdin.write(fr.tobytes())
            g = (fr.astype(np.float32) @ LUMA)
            chicos.append(achicar(g, 54, 96))
            sp = np.full((a.alto, a.ancho), gris_abajo, np.float32)
            alto_v = min(E.y_opaco - E.fy + F, a.alto - E.fy)      # = costura + fundido/2 (como split_aroll)
            band = g[E.fy:E.fy + alto_v]
            al = np.ones(alto_v, np.float32)
            y_f0 = E.y_opaco - E.fy
            al[y_f0:] = np.clip(1.0 - (np.arange(alto_v - y_f0) + 0.5) / F, 0.0, 1.0)
            sp[:alto_v] = band * al[:, None] + gris_abajo * (1.0 - al[:, None])
            split.append(achicar(sp, 54, 96))
            lumas.append(achicar(sp, 270, 480))
        pr.stdin.close()
        if pr.wait() != 0:
            raise RuntimeError("ffmpeg falló")
    except BaseException:
        try:
            pr.kill()
        except Exception:
            pass
        if tmp.exists():
            tmp.unlink()
        raise
    tmp.replace(a.out)
    seg = time.time() - t_ini
    parp = medir_parpadeo(np.array(chicos), np.array(split), a.fps)
    sc, t_sc = scene_aprox(lumas)
    oro = oro_medido(a.out, a.ancho, a.alto, a.oro)
    sha = hashlib.sha1(a.out.read_bytes()).hexdigest()
    pr2 = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height,r_frame_rate,codec_name,pix_fmt,nb_frames",
                          "-show_entries", "format=duration", "-of", "json", str(a.out)],
                         capture_output=True, text=True, creationflags=NO_WINDOW)
    probe = json.loads(pr2.stdout or "{}")
    rojo = []
    for k in ("clip", "split"):
        if parp.get(k, {}).get("intrusos"):
            rojo.append(f"!! CUADRO INTRUSO ({k}) en {parp[k]['intrusos']}")
    if sc >= 0.25:
        rojo.append(f"!! scene≈ {sc:.2f} ≥ 0,25 en el cuadro {t_sc} (micro_plano lo leería como corte)")
    print(f"  sub-cuadros por cuadro: {min(subs)}…{max(subs)} · {seg:.1f} s")
    print(f"  parpadeo: clip {parp.get('clip')} · split {parp.get('split')} · scene≈ {sc:.3f} (cuadro {t_sc})")
    print(f"  oro medido (último cuadro): {oro['rgb']} en {oro['xy']} · dif_max {oro['dif_max']:.0f} · "
          f"{oro['px_a_menos_de_12']} px a < 12")
    for r in rojo:
        print("  " + r)
    if not rojo:
        print("  OK parpadeo: sin intrusos ni cortes falsos")
    tira = cuadros = None
    if a.tira:
        pu = [t for t, n, _ in ev if n == "puesta"]
        noc = [t for t, n, _ in ev if n == "medianoche"]
        tt = sorted(a.tira_t or [0.10, pu[0] if pu else 0.35, noc[0] if noc else 0.6, a.llegada + 0.10,
                                 min(a.dur - 1.0 / a.fps, 1.70)])
        tira = hacer_tira(a.out, a.tira, tt, a.fps, a.ancho, E.fy, a.costura)
        print(f"  tira → {a.tira} · cuadros {tira}")
    if a.cuadros:
        med = [t for t, n, _ in ev if n == "mediodia"]
        noc = [t for t, n, _ in ev if n == "medianoche"]
        tt = a.cuadros_t or [med[0] if med else 0.05, noc[0] if noc else 0.6, min(a.dur - 1.0 / a.fps, 1.70)]
        cuadros = hacer_cuadros(a.out, a.cuadros, tt, a.fps, a.ancho, E.fy, a.costura)
        print(f"  cuadros → {a.cuadros}")
    side = {
        "script": "cielo_timelapse.py", "dur": a.dur, "fps": a.fps, "cuadros": nf, "ciclos": a.ciclos,
        "fase0": a.fase0, "llegada": a.llegada, "eventos": [{"t": round(t, 3), "evento": n, "fase": ph} for t, n, ph in ev],
        "ciclo_mas_corto_s": corto, "sub_cuadros": [min(subs), max(subs)],
        "ventana": {"franja_y": E.fy, "opaco_hasta": E.y_opaco, "horizonte_y": E.yh},
        "parpadeo": parp, "scene_aprox": {"max": round(sc, 3), "cuadro": t_sc}, "oro_medido": oro,
        "tira": tira, "cuadros_leer_frames": cuadros, "probe": probe, "sha1": sha, "bytes": a.out.stat().st_size,
        "seg": round(seg, 1), "rojo": rojo,
        "comando": "python scripts/componer/cielo_timelapse.py " + " ".join(
            f'"{x}"' if (" " in x or "\\" in x or ":" in x) else x for x in sys.argv[1:]),
    }
    Path(str(a.out) + ".json").write_text(json.dumps(side, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"  → {a.out} ({a.out.stat().st_size // 1024} KB) · sidecar {a.out.name}.json")
    sys.exit(1 if rojo else 0)


if __name__ == "__main__":
    main()
