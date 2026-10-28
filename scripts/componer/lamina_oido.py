"""lamina_oido.py — LÁMINA ANATÓMICA del oído (póster de consultorio) con ondas ROJAS que salen del canal y laten.

QUÉ ES
  Recuadro cuadrado (ProRes 4444 con alfa, opaco una vez que entró) para pegar con `overlay_alfa.py` como INSERT
  del oído: oreja ENTERA de perfil (pabellón con hélix, antihélix, concha, trago y lóbulo) + corte del CANAL hasta el
  tímpano y la CÓCLEA en caracol (marfil, un solo contorno), todo en un eje, dentro de la cabeza en corte (tono del
  lado derecho con borde curvo, sin raya). Trazo #1A1A1A sobre fondo CREMA (#F4ECDC; pabellón, cabeza y caracol en
  cremas apenas distintos), esquinas rectas, SIN texto, SIN borde. Lo rojo (#E53935, dolor) = el canal que LATE
  (2,2 Hz, crece hacia el tímpano) + 3 ondas que salen del canal hacia afuera y se apagan. Entra con pop de 4 cuadros
  (alfa + escala 0,86 → 1; `--sin-pop` lo saca).
  28-10: con conductos semicirculares, nervios, huesecillos y una raya de piel vertical, Gemini/Gemma leyeron «un
  insecto detrás de una pared», «una mariposa», «una personita en un tubo»: a 320-400 px lo chico se lee como bicho.

SALIDA
  `--out <x.mov>` a `--lado` px (default 400); `--variantes 360 320` hace además `<x>-360.mov` y `<x>-320.mov`.
  ProRes 4444 yuva444p10le convertido y etiquetado bt709 (setparams), 30 fps, mudo, `--dur` 1,8 s (≥ 1,5).
  Sidecar `<x.mov>.json` (sha1, probe, crema y rojo medidos en el .mov decodificado). Nunca pisa sin `--forzar`.
  `--tira <jpg>` / `--cuadros <dir>`: cuadros del .mov ya codificado (sobre gris) para mirar / `leer_frames.py`.

PEGAR (H68 ad6: abajo a la izquierda, borde de abajo 1400)
  python scripts/componer/overlay_alfa.py <proy>/ad6/broll/h68-ad6-lamina-oido.mov --video <in> --out-video <out> \
      --t0 <zumbido> --hasta <pausa> --x 40 --y <1400 - lado>     (si no entra: el -360.mov y después el -320.mov)

USO
  python scripts/componer/lamina_oido.py --out <proy>/ad6/broll/h68-ad6-lamina-oido.mov --variantes 360 320 --forzar
"""
import argparse
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
TINTA = (26, 26, 26)        # #1A1A1A
ROJO = (229, 57, 53)        # #E53935
CREMA = (244, 236, 220)     # #F4ECDC
CREMA_PAB = (236, 222, 199)  # pabellón
SOMBRA = (214, 196, 168)     # hueco de la concha
SH = 4
F = 1 << SH

# --- geometría en un diseño de 1000×1000 ----------------------------------------------------------------------------
PABELLON = [  # contorno exterior (cúbicas): raíz del hélix → arriba → atrás → lóbulo → trago → raíz
    ((395, 300), (385, 170), (300, 105), (215, 120)),
    ((215, 120), (120, 135), (62, 250), (70, 400)),
    ((70, 400), (78, 520), (120, 590), (150, 660)),
    ((150, 660), (175, 720), (160, 800), (215, 860)),
    ((215, 860), (265, 905), (335, 880), (345, 820)),
    ((345, 820), (352, 770), (330, 735), (350, 700)),
    ((350, 700), (372, 668), (420, 650), (415, 600)),
    ((415, 600), (410, 560), (400, 545), (405, 505)),
    ((405, 505), (412, 450), (400, 360), (395, 300)),
]
N_HELIX = 4  # los 4 primeros tramos llevan el borde interno del hélix
ANTIHELIX = [((252, 212), (172, 300), (160, 450), (212, 560)), ((212, 560), (244, 626), (292, 664), (334, 688))]
CRUS_INF = [((198, 335), (258, 352), (322, 330), (372, 352))]
CRUS_HELIX = [((396, 330), (338, 372), (300, 420), (338, 452))]
CONCHA = [((338, 452), (280, 470), (262, 560), (300, 628)), ((300, 628), (318, 660), (342, 668), (352, 662))]
TRAGO = [((402, 575), (388, 600), (372, 640), (356, 662))]
CANAL_SUP = [((392, 518), (450, 500), (530, 500), (590, 486))]
CANAL_INF = [((392, 594), (460, 590), (530, 578), (596, 566))]
BOCA_CANAL = (378, 556)
# cabeza en corte = TONO que ocupa todo el lado derecho, con el borde izquierdo CURVO (el costado de la cabeza) y SIN
# raya de tinta. 28-10: raya vertical de piel → Gemini «una pared»; óvalo suelto → «un disco» y el canal «un tubo
# pegado» que cruza el aire. El borde pasa por la raíz de la oreja: el canal queda entero dentro de la cabeza.
CABEZA = [((540, -30), (455, 200), (402, 380), (404, 545)), ((404, 545), (406, 710), (455, 860), (540, 1030))]
HUESO_COL, HUESO_SIGMA = (228, 209, 182), 8
CAVIDAD = [(600, 462), (626, 456), (642, 480), (642, 612), (626, 630), (602, 618)]  # oído medio: hueco tras el tímpano
CAVIDAD_C = (222, 202, 174)
# cadena del oído en UN eje: canal → tímpano → CÓCLEA (caracol, relleno marfil + contorno por distancia firmada).
# 28-10: conductos semicirculares en aros, 3 nervios y los huesecillos (a 320-400 px miden ~40 px) → Gemini/Gemma
# leyeron «insecto», «mariposa», «hormiga», «pochoclo», «una personita caminando»; la ficha pide pabellón + canal +
# cóclea: lo demás se SACÓ.
HUESO_CLARO = (250, 245, 236)
COCLEA_C, COCLEA_R, COCLEA_Q, COCLEA_SURCO = (772, 548), 150, 0.56, 2.2  # q = radio por vuelta; surco en vueltas


def bez(p0, c1, c2, p1, n=48):
    t = np.linspace(0, 1, n)[:, None]
    p0, c1, c2, p1 = (np.array(v, float) for v in (p0, c1, c2, p1))
    return ((1 - t) ** 3) * p0 + 3 * ((1 - t) ** 2) * t * c1 + 3 * (1 - t) * t ** 2 * c2 + t ** 3 * p1


def camino(segs, n=48):
    out = []
    for i, s in enumerate(segs):
        p = bez(*s, n=n)
        out.append(p if i == 0 else p[1:])
    return np.vstack(out)


def tubo(segs, w0, w1, n=48):
    """Polígono de un tubo que se ensancha de w0 a w1 a lo largo de la curva."""
    c = camino(segs, n)
    d = np.gradient(c, axis=0)
    nrm = np.stack([-d[:, 1], d[:, 0]], 1) / (np.linalg.norm(d, axis=1, keepdims=True) + 1e-9)
    w = np.linspace(w0, w1, len(c))[:, None] / 2
    return np.vstack([c + nrm * w, (c - nrm * w)[::-1]])


def mezclar(base, m, col):
    """base (uint8 RGB) ← col con la máscara m (0-1), en el lugar."""
    for ch in range(3):
        base[..., ch] = np.clip(base[..., ch] * (1 - m) + col[ch] * m, 0, 255).astype(np.uint8)


def ease_pop(p):
    return 1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2


def sstep(a, b, x):
    u = np.clip((x - a) / (b - a), 0, 1)
    return u * u * (3 - 2 * u)


class Lamina:
    def __init__(self, lado, ss=2):
        self.lado, self.ss = lado, ss
        self.N = lado * ss
        self.k = self.N / 1000.0
        self._base_y_trazos()

    def P(self, pts):
        return np.round(np.asarray(pts) * self.k * F).astype(np.int32)

    def g(self, w):
        return max(1, int(round(w * self.k)))

    def _base_y_trazos(self):
        N, k = self.N, self.k
        base = np.empty((N, N, 3), np.uint8)
        base[:] = CREMA
        # cabeza en corte: tono del lado derecho, borde curvo sin tinta (ver CABEZA)
        hueso = np.zeros((N, N), np.float32)
        cv2.fillPoly(hueso, [self.P(np.vstack([camino(CABEZA), [[1040, 1030], [1040, -30]]]))], 1.0, cv2.LINE_AA, SH)
        mezclar(base, cv2.GaussianBlur(hueso, (0, 0), HUESO_SIGMA * k), HUESO_COL)
        # pabellón
        pab = camino(PABELLON)
        self.pab = pab
        cv2.fillPoly(base, [self.P(pab)], CREMA_PAB, cv2.LINE_AA, SH)
        m_pab = np.zeros((N, N), np.uint8)
        cv2.fillPoly(m_pab, [self.P(pab)], 255, cv2.LINE_AA, SH)
        # sombra del hueco de la concha (difusa, sólo dentro del pabellón)
        sombra = np.zeros((N, N), np.float32)
        cv2.ellipse(sombra, (int(330 * k * F), int(560 * k * F)), (int(62 * k * F), int(92 * k * F)), -10, 0, 360,
                    1.0, -1, cv2.LINE_AA, SH)
        mezclar(base, cv2.GaussianBlur(sombra, (0, 0), 26 * k) * (m_pab.astype(np.float32) / 255.0) * 0.75, SOMBRA)
        # interior del canal: túnel en sombra + latido rojo que CRECE hacia el tímpano (28-10: rojo parejo de punta a
        # punta se leía «un pistón / un tubo pegado a la oreja»)
        sup, inf = camino(CANAL_SUP), camino(CANAL_INF)
        canal = np.vstack([sup, inf[::-1]])
        m_canal = np.zeros((N, N), np.uint8)
        cv2.fillPoly(m_canal, [self.P(canal)], 255, cv2.LINE_AA, SH)
        cv2.ellipse(m_canal, tuple(int(v * k * F) for v in BOCA_CANAL), (int(24 * k * F), int(36 * k * F)), -8, 0,
                    360, 255, -1, cv2.LINE_AA, SH)
        self.m_canal = m_canal.astype(np.float32) / 255.0
        mezclar(base, self.m_canal * 0.55, SOMBRA)
        x = (np.arange(N, dtype=np.float32) + 0.5) / k  # columna → x del diseño
        self.rampa = (0.30 + 0.70 * sstep(392.0, 590.0, x))[None, :].astype(np.float32)
        self.m_brillo = cv2.GaussianBlur(self.m_canal, (0, 0), 18 * k)
        # trazos (máscara de tinta)
        t = np.zeros((N, N), np.uint8)

        def linea(segs, w):
            cv2.polylines(t, [self.P(camino(segs))], False, 255, self.g(w), cv2.LINE_AA, SH)

        cv2.polylines(t, [self.P(pab)], True, 255, self.g(13), cv2.LINE_AA, SH)
        # borde interno del hélix: el contorno corrido hacia adentro, afinado en las puntas
        hel = camino(PABELLON[:N_HELIX])
        d = np.gradient(hel, axis=0)
        nrm = np.stack([-d[:, 1], d[:, 0]], 1) / (np.linalg.norm(d, axis=1, keepdims=True) + 1e-9)
        cpoly = pab.astype(np.float32).reshape(-1, 1, 2)
        mid = len(hel) // 2
        prueba = hel[mid] + nrm[mid] * 20
        if cv2.pointPolygonTest(cpoly, (float(prueba[0]), float(prueba[1])), False) < 0:
            nrm = -nrm
        s = np.linspace(0, 1, len(hel))
        dist = 44 * sstep(0.0, 0.14, s) * (1 - sstep(0.80, 1.0, s))
        inner = hel + nrm * dist[:, None]
        sel = dist > 6
        cv2.polylines(t, [self.P(inner[sel])], False, 255, self.g(9), cv2.LINE_AA, SH)
        linea(ANTIHELIX, 10)
        linea(CRUS_INF, 8)
        linea(CRUS_HELIX, 9)
        linea(CONCHA, 8)
        linea(TRAGO, 7)
        linea(CANAL_SUP, 9)
        linea(CANAL_INF, 9)
        # oído medio: cavidad = mancha suave (sin contorno: con línea se leía como una «caja»)
        cav = np.zeros((N, N), np.float32)
        cv2.fillPoly(cav, [self.P(CAVIDAD)], 1.0, cv2.LINE_AA, SH)
        mezclar(base, cv2.GaussianBlur(cav, (0, 0), 6 * k), CAVIDAD_C)
        # tímpano
        cv2.line(t, tuple(self.P([588, 472])), tuple(self.P([600, 576])), 255, self.g(13), cv2.LINE_AA, SH)
        # cóclea: relleno marfil + contorno por distancia firmada
        cx, cy = COCLEA_C

        def espiral(t0, t1, n):  # la boca del caracol mira al tímpano (a la izquierda)
            th = np.linspace(t0, t1, n)
            r = COCLEA_R * COCLEA_Q ** (th / (2 * math.pi))
            return np.stack([cx + r * np.cos(math.pi + th), cy + r * np.sin(math.pi + th)], 1)

        m = np.zeros((N, N), np.uint8)
        cv2.fillPoly(m, [self.P(espiral(0, 2 * math.pi, 240))], 255, cv2.LINE_AA, SH)
        mezclar(base, m.astype(np.float32) / 255.0, HUESO_CLARO)
        dentro = (m >= 128).astype(np.uint8)
        sd = np.where(dentro > 0, 0.5 - cv2.distanceTransform(dentro, cv2.DIST_L2, 5),
                      cv2.distanceTransform(1 - dentro, cv2.DIST_L2, 5) - 0.5)
        contorno = np.clip(10 * k / 2 + 0.5 - np.abs(sd), 0, 1).astype(np.float32)
        # surco del caracol: la espiral sigue hacia adentro desde donde cierra la primera vuelta
        cv2.polylines(t, [self.P(espiral(2 * math.pi, 2 * math.pi * (1 + COCLEA_SURCO), 300))], False, 255,
                      self.g(8), cv2.LINE_AA, SH)
        self.tinta = np.maximum(t.astype(np.float32) / 255.0, contorno)
        # boca del canal: hueco oscuro DIFUSO (con borde neto se leía como la tapa de un tubo)
        boca = np.zeros((N, N), np.float32)
        cv2.ellipse(boca, tuple(int(v * k * F) for v in BOCA_CANAL), (int(16 * k * F), int(28 * k * F)), -8, 0, 360,
                    1.0, -1, cv2.LINE_AA, SH)
        self.boca = cv2.GaussianBlur(boca, (0, 0), 7 * k)
        self.base = base

    def cuadro(self, t):
        """RGB uint8 (N×N) del cuadro t (sin pop)."""
        img = self.base.astype(np.float32)
        lat = 0.5 + 0.5 * math.sin(2 * math.pi * 2.2 * t)
        # canal que late (relleno + brillo)
        a = np.clip((self.m_canal * (0.35 + 0.40 * lat) + self.m_brillo * (0.25 + 0.30 * lat)) * self.rampa, 0, 0.92)
        img = img * (1 - a[..., None]) + np.array(ROJO, np.float32) * a[..., None]
        # tinta
        tt = self.tinta[..., None]
        img = img * (1 - tt) + np.array(TINTA, np.float32) * tt
        # boca del canal: hueco oscuro con fondo rojo que late
        hueco = lerp_c(TINTA, ROJO, 0.25 + 0.45 * lat)
        bb = self.boca[..., None] * 0.85
        img = img * (1 - bb) + np.array(hueco, np.float32) * bb
        # ondas que salen del canal hacia afuera (izquierda), 3 en vuelo, escalonadas
        # cada onda lleva una «calle» crema alrededor: se lee como capa aparte, encima de los trazos del pabellón
        k = self.k
        rojo = np.zeros((self.N, self.N), np.float32)
        calle = np.zeros_like(rojo)
        per = 0.9
        c0 = tuple(int(v * k * F) for v in BOCA_CANAL)
        for i in range(3):
            u = ((t + 0.15) / per + i / 3.0) % 1.0
            r = 60 + 300 * (1 - (1 - u) ** 1.6)
            al = min(1.0, u / 0.10) * (1 - u) ** 1.1 * (0.70 + 0.30 * lat)
            w = 18 - 9 * u
            ejes = (int(r * k * F), int(r * 1.06 * k * F))
            m = np.zeros_like(rojo)
            cv2.ellipse(m, c0, ejes, 0, 128, 232, 1.0, max(1, int(round((w + 12) * k))), cv2.LINE_AA, SH)
            calle = np.maximum(calle, m * al * 0.92)
            m[:] = 0
            cv2.ellipse(m, c0, ejes, 0, 128, 232, 1.0, max(1, int(round(w * k))), cv2.LINE_AA, SH)
            rojo = np.maximum(rojo, m * al)
        img = img * (1 - calle[..., None]) + np.array(CREMA, np.float32) * calle[..., None]
        img = img * (1 - rojo[..., None]) + np.array(ROJO, np.float32) * rojo[..., None]
        return np.clip(img + 0.5, 0, 255).astype(np.uint8)


def lerp_c(c1, c2, u):
    return tuple(a + (b - a) * u for a, b in zip(c1, c2))


def sha1(p):
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def decod_rgba(mov, t, lado):
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", str(mov), "-frames:v", "1",
           "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba", "-f", "rawvideo", "-pix_fmt", "rgba", "-"]
    r = subprocess.run(cmd, capture_output=True, creationflags=NO_WINDOW)
    if r.returncode or len(r.stdout) < lado * lado * 4:
        return None
    return np.frombuffer(r.stdout[:lado * lado * 4], np.uint8).reshape(lado, lado, 4)


def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=codec_name,profile,pix_fmt,width,height,color_space,color_primaries,color_transfer,"
                        "color_range:format=duration", "-of", "json", str(p)],
                       capture_output=True, text=True, creationflags=NO_WINDOW)
    try:
        j = json.loads(r.stdout)
        s = j["streams"][0]
        s["duration"] = float(j["format"]["duration"])
        return s
    except Exception:
        return {}


def render(out, lado, a):
    if out.exists() and not a.forzar:
        raise SystemExit(f"!! ya existe {out} (usar --forzar)")
    side = out.with_name(out.name + ".json")
    if side.exists():
        side.unlink()
    lam = Lamina(lado)
    fps = a.fps
    nf = int(round(a.dur * fps))
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba",
           "-s", f"{lado}x{lado}", "-r", str(fps), "-i", "-",
           "-vf", "scale=out_color_matrix=bt709:out_range=tv,setparams=color_primaries=bt709:color_trc=bt709:"
                  "colorspace=bt709:range=tv",
           "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", "-vendor", "apl0",
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-an", str(out)]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE, creationflags=NO_WINDOW)
    try:
        for i in range(nf):
            t = i / fps
            rgb = cv2.resize(lam.cuadro(t), (lado, lado), interpolation=cv2.INTER_AREA)
            fr = np.zeros((lado, lado, 4), np.uint8)
            u = min(1.0, (i + 1) / 4.0)
            if a.sin_pop or u >= 1:
                fr[..., :3], fr[..., 3] = rgb, 255
            else:
                esc = 0.86 + 0.14 * ease_pop(u)  # pasa de 1 un instante (el pop): se recorta al cuadrado
                s = max(2, int(round(lado * esc)))
                sm = cv2.resize(lam.cuadro(t), (s, s), interpolation=cv2.INTER_AREA)
                al = int(round(255 * min(1.0, (i + 1) / 3.0)))
                if s >= lado:
                    o = (s - lado) // 2
                    fr[..., :3] = sm[o:o + lado, o:o + lado]
                    fr[..., 3] = al
                else:
                    o = (lado - s) // 2
                    fr[o:o + s, o:o + s, :3] = sm
                    fr[o:o + s, o:o + s, 3] = al
            pr.stdin.write(fr.tobytes())
        pr.stdin.close()
        if pr.wait() != 0:
            raise RuntimeError("ffmpeg falló")
    except BaseException:
        try:
            pr.kill()
            pr.wait(timeout=10)
        except Exception:
            pass
        try:
            if out.exists():
                out.unlink()
        except OSError:
            pass
        raise
    img = decod_rgba(out, 1.0, lado)
    med = {}
    if img is not None:
        c = img[3:9, 3:9, :3].reshape(-1, 3).astype(np.float32).mean(0)  # esquina = crema
        med["crema"] = {"rgb": [round(float(v), 1) for v in c],
                        "dif_max": round(float(np.abs(c - np.array(CREMA)).max()), 1)}
        med["alfa_min"] = int(img[..., 3].min())
    pb = probe(out)
    info = {"script": "lamina_oido.py", "lado": lado, "dur": round(nf / fps, 3), "cuadros": nf, "medido": med,
            "probe": pb, "sha1": sha1(out), "bytes": out.stat().st_size}
    side.write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf8")
    print(f"ok {out} · {lado}px · {info['dur']} s · {pb.get('codec_name')}/{pb.get('profile')} "
          f"{pb.get('color_space')}/{pb.get('color_primaries')}/{pb.get('color_transfer')} · crema "
          f"{med.get('crema', {}).get('dif_max', '—')} · alfa mín {med.get('alfa_min', '—')}")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, help="salida .mov (el tamaño --lado)")
    ap.add_argument("--lado", type=int, default=400)
    ap.add_argument("--variantes", type=int, nargs="*", default=[], help="otros lados: <out>-<lado>.mov")
    ap.add_argument("--dur", type=float, default=1.8)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--sin-pop", action="store_true")
    ap.add_argument("--tira", help="hoja de contacto JPG (del .mov principal)")
    ap.add_argument("--cuadros", help="carpeta de JPG para leer_frames")
    ap.add_argument("--forzar", action="store_true")
    a = ap.parse_args(argv)
    if a.dur < 1.5:
        raise SystemExit("!! --dur ≥ 1,5 s")
    if a.lado < 200 or any(v < 200 for v in a.variantes):
        raise SystemExit("!! lado mínimo 200")
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    hechos = [render(out, a.lado, a)]
    for v in a.variantes:
        hechos.append(render(out.with_name(f"{out.stem}-{v}{out.suffix}"), v, a))
    if a.tira or a.cuadros:
        lado = a.lado
        tiles = []
        if a.cuadros:
            Path(a.cuadros).mkdir(parents=True, exist_ok=True)
        for t in (0.05, 0.40, 0.90, 1.40):
            img = decod_rgba(out, t, lado)
            if img is None:
                continue
            al = img[..., 3:4].astype(np.float32) / 255.0
            comp = (img[..., :3].astype(np.float32) * al + 90 * (1 - al)).astype(np.uint8)[..., ::-1]
            if a.cuadros:
                cv2.imwrite(str(Path(a.cuadros) / f"{out.stem}-t{t:.2f}.jpg"), comp, [cv2.IMWRITE_JPEG_QUALITY, 92])
            tiles.append(comp)
        if a.tira and tiles:
            hoja = np.full((lado, len(tiles) * (lado + 6), 3), 60, np.uint8)
            for i, tl in enumerate(tiles):
                hoja[:, i * (lado + 6):i * (lado + 6) + lado] = tl
            cv2.imwrite(str(a.tira), hoja, [cv2.IMWRITE_JPEG_QUALITY, 92])
            print("tira:", a.tira)
    return 0


if __name__ == "__main__":
    sys.exit(main())
