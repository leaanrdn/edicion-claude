"""dibujo_oido.py — DIBUJO de una OREJA ENTERA en trazo BLANCO con un ZIGZAG ROJO (el zumbido) que sale del canal.

QUÉ ES
  Plan B del insert del oído cuando no hay maqueta de oreja en stock gratis (H68 ad1: `ad1/_MAQUETA-NO.txt`).
  Oreja ENTERA de perfil, frente a la derecha (contorno del hélix, su borde interno, antihélix en Y, raíz del hélix
  que entra en la concha, concha y trago: la MISMA oreja de `lamina_oido.py`, que Gemma leyó «oreja entera de perfil»)
  en trazo BLANCO, y saliendo del canal hacia adelante un ZIGZAG ROJO #E53935 (dolor = el zumbido) que se dibuja en
  0,3 s y después VIBRA (onda triangular que viaja hacia afuera, se abre en cono y tiembla la amplitud a 11 Hz).
  Fondo TRANSPARENTE + nube negra de la casa (#1A1A1A, blur → min(1, v·1,9)·0,60, 3 px abajo, medidos a tamaño de
  PANTALLA) para que se lea sobre cualquier ropa. SIN texto, SIN borde, SIN placa. Entra con pop de 4 cuadros
  (escala 0,78 → pasa de 1 → 1; alfa en 3 cuadros; `--sin-pop` lo saca).

SALIDA
  `--out <x.mov>` cuadrado de `--lado` px (default 1080), ProRes 4444 yuva444p10le convertido y etiquetado bt709
  (setparams), 30 fps, mudo, `--dur` 2,2 s (tope de b-roll de código; el insert lo corta en su `--hasta`).
  Sidecar `<x.mov>.json` (sha1, probe, blanco y rojo medidos en el .mov decodificado, alfa de la esquina).
  Nunca pisa sin `--forzar`. `--escala-pantalla` = ancho del insert / 1080 (default 0,45 = `ancho_pct 45`): sólo
  ajusta la nube para que mida lo de la casa en pantalla.
  `--tira <jpg>` (fila sobre gris oscuro + fila sobre gris claro) / `--cuadros <dir>` (sobre gris medio, para
  `leer_frames.py`): cuadros del .mov YA codificado.

PEGAR (H68 ad1, ficha: abajo del sub, 45 % de ancho, sin borde, en seco; el alfa del .mov se respeta: insert_recuadro
lo pasa por scale/crop + `format=rgba` + overlay)
  python scripts/componer/insert_recuadro.py <proy>/ad1/broll/h68-ad1-dibujo-oido.mov --video <in> --out-video <out> \
      --desde <zumbido> --hasta <pausa> --ancho-pct 45 --pegado abajo
  (= post_fx {"paso": "insert_recuadro", "imagen": "<…>.mov", "desde": …, "hasta": …, "ancho_pct": 45, "y": "abajo"})

USO
  python scripts/componer/dibujo_oido.py --out <proy>/ad1/broll/h68-ad1-dibujo-oido.mov --forzar \
      [--tira <x.jpg>] [--cuadros <dir>]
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
BLANCO = (255, 255, 255)
ROJO = (229, 57, 53)        # #E53935 (dolor: el zumbido)
NUBE_COLOR = (26, 26, 26)   # #1A1A1A (sombreado de la casa)
SH = 4
F = 1 << SH

# --- oreja: diseño 1000×1000 (copia de lamina_oido.py; frente/trago a la DERECHA) ---------------------------------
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
BOCA_CANAL = (384, 556)  # detrás del trago: de acá sale el zigzag
# la oreja se achica un poco y se corre a la izquierda: oreja + zigzag quedan centrados en el cuadrado
OREJA_C0, OREJA_ESC, OREJA_C1 = (241.0, 505.0), 0.94, (345.0, 500.0)

# trazos en unidades del diseño (1000 u = el lado; a 45 % de pantalla 1 u ≈ 0,49 px de pantalla). 28-10: el zigzag
# a 18 u (8,7 px) salía (186, 69, 71) en el h264 4:2:0 del entregable (el croma a medio tamaño lo mezcla con la nube
# gris): a 26 u (12,6 px) el núcleo queda cerca de #E53935 → medirlo con el compuesto, no sólo con el .mov
W_CONTORNO, W_HELIX_IN, W_INTERIOR, W_TRAGO, W_ZZ = 19, 12, 13, 12, 26

# zigzag: onda TRIANGULAR que viaja hacia afuera (+x) y se abre en cono desde el canal
ZZ_LARGO, ZZ_LAMBDA, ZZ_F = 360.0, 96.0, 2.6      # largo y período en u; velocidad = λ·f hacia afuera
ZZ_A0, ZZ_A1 = 4.0, 64.0                           # semiamplitud en el canal → en la punta
ZZ_T0, ZZ_DUR = 0.12, 0.30                         # se dibuja de 0,12 a 0,42 s (después del pop)
ZZ_TEMBLOR_HZ, ZZ_TEMBLOR = 11.0, 0.12

# nube de la casa, medida a tamaño de PANTALLA (se pasa al lienzo con --escala-pantalla)
NUBE_SIGMA_PX, NUBE_GAIN, NUBE_OP, NUBE_BAJA_PX = 7.0, 1.9, 0.60, 3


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


def tr_p(p):
    c0, c1 = np.array(OREJA_C0), np.array(OREJA_C1)
    return tuple((np.array(p, float) - c0) * OREJA_ESC + c1)


def tr(segs):
    return [tuple(tr_p(p) for p in s) for s in segs]


def ease_pop(p):
    return 1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2


def sstep(a, b, x):
    u = np.clip((x - a) / (b - a), 0, 1)
    return u * u * (3 - 2 * u)


class Dibujo:
    def __init__(self, lado, escala_pantalla=0.45, ss=2):
        self.lado, self.ss = lado, ss
        self.N = lado * ss
        self.k = self.N / 1000.0
        f = 1080.0 * escala_pantalla / lado            # px de pantalla por px del lienzo de salida
        self.sig_nube = NUBE_SIGMA_PX / f
        self.baja = max(0, int(round(NUBE_BAJA_PX / f)))
        self.boca = tr_p(BOCA_CANAL)
        self._oreja()

    def P(self, pts):
        return np.round(np.asarray(pts, float) * self.k * F).astype(np.int32)

    def g(self, w):
        return max(1, int(round(w * self.k)))

    def _a_salida(self, m):
        return cv2.resize(m, (self.lado, self.lado), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0

    def _oreja(self):
        m = np.zeros((self.N, self.N), np.uint8)
        pab = camino(tr(PABELLON))
        cv2.polylines(m, [self.P(pab)], True, 255, self.g(W_CONTORNO), cv2.LINE_AA, SH)
        # borde interno del hélix: el contorno corrido hacia adentro, afinado en las puntas (como lamina_oido.py)
        hel = camino(tr(PABELLON[:N_HELIX]))
        d = np.gradient(hel, axis=0)
        nrm = np.stack([-d[:, 1], d[:, 0]], 1) / (np.linalg.norm(d, axis=1, keepdims=True) + 1e-9)
        cpoly = pab.astype(np.float32).reshape(-1, 1, 2)
        mid = len(hel) // 2
        prueba = hel[mid] + nrm[mid] * 20
        if cv2.pointPolygonTest(cpoly, (float(prueba[0]), float(prueba[1])), False) < 0:
            nrm = -nrm
        s = np.linspace(0, 1, len(hel))
        dist = 44 * OREJA_ESC * sstep(0.0, 0.14, s) * (1 - sstep(0.80, 1.0, s))
        inner = hel + nrm * dist[:, None]
        cv2.polylines(m, [self.P(inner[dist > 6])], False, 255, self.g(W_HELIX_IN), cv2.LINE_AA, SH)
        for segs, w in ((ANTIHELIX, W_INTERIOR), (CRUS_INF, W_INTERIOR), (CRUS_HELIX, W_INTERIOR),
                        (CONCHA, W_INTERIOR), (TRAGO, W_TRAGO)):
            cv2.polylines(m, [self.P(camino(tr(segs)))], False, 255, self.g(w), cv2.LINE_AA, SH)
        self.m_oreja = self._a_salida(m)

    def m_zigzag(self, t):
        if t < ZZ_T0:
            return None
        u = min(1.0, (t - ZZ_T0) / ZZ_DUR)
        vis = ZZ_LARGO * (1 - (1 - u) ** 3)
        if vis < 2:
            return None
        xs = np.append(np.arange(0.0, vis, 1.5), vis)
        amp = ZZ_A0 + (ZZ_A1 - ZZ_A0) * (xs / ZZ_LARGO) ** 0.85
        amp = amp * (1 + ZZ_TEMBLOR * math.sin(2 * math.pi * ZZ_TEMBLOR_HZ * t))
        fase = xs / ZZ_LAMBDA - ZZ_F * t
        y = amp * (2 / math.pi) * np.arcsin(np.sin(2 * math.pi * fase))
        pts = np.stack([self.boca[0] + xs, self.boca[1] + y], 1)
        m = np.zeros((self.N, self.N), np.uint8)
        cv2.polylines(m, [self.P(pts)], False, 255, self.g(W_ZZ), cv2.LINE_AA, SH)
        return self._a_salida(m)

    def cuadro(self, t):
        """RGBA PREMULTIPLICADO float32 0-1 (lado×lado×4): nube → oreja blanca → zigzag rojo."""
        mo = self.m_oreja
        mz = self.m_zigzag(t)
        union = mo if mz is None else np.maximum(mo, mz)
        nube = np.minimum(1.0, cv2.GaussianBlur(union, (0, 0), self.sig_nube) * NUBE_GAIN) * NUBE_OP
        if self.baja:
            nube = np.vstack([np.zeros((self.baja, self.lado), np.float32), nube[:-self.baja]])
        capas = [(nube, NUBE_COLOR), (mo, BLANCO)] + ([(mz, ROJO)] if mz is not None else [])
        C = np.zeros((self.lado, self.lado, 3), np.float32)
        A = np.zeros((self.lado, self.lado), np.float32)
        for m, col in capas:
            C = C * (1 - m[..., None]) + (np.array(col, np.float32) / 255.0)[None, None, :] * m[..., None]
            A = A * (1 - m) + m
        return np.dstack([C, A])


def pop(pm, i, lado):
    """Pop de entrada sobre el cuadro premultiplicado: escala 0,78 → pasa de 1 → 1 en 4 cuadros, alfa en 3."""
    u = min(1.0, (i + 1) / 4.0)
    if u >= 1:
        return pm
    esc = 0.78 + 0.22 * ease_pop(u)
    s = max(2, int(round(lado * esc)))
    sm = cv2.resize(pm, (s, s), interpolation=cv2.INTER_AREA if s < lado else cv2.INTER_LINEAR)
    out = np.zeros_like(pm)
    if s >= lado:
        o = (s - lado) // 2
        out[:] = sm[o:o + lado, o:o + lado]
    else:
        o = (lado - s) // 2
        out[o:o + s, o:o + s] = sm
    return out * min(1.0, (i + 1) / 3.0)


def a_rgba8(pm):
    """premultiplicado float → RGBA 8 bit con alfa RECTO (lo que espera ProRes 4444 / overlay de ffmpeg)."""
    A = pm[..., 3:4]
    rgb = np.where(A > 1e-4, pm[..., :3] / np.maximum(A, 1e-4), 0.0)
    return np.dstack([np.clip(rgb * 255 + 0.5, 0, 255), np.clip(A * 255 + 0.5, 0, 255)]).astype(np.uint8)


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


def medir(img):
    """Blanco y rojo del .mov decodificado (sólo píxeles opacos) + alfa de las 4 esquinas."""
    med = {}
    if img is None:
        return med
    a = img[..., 3]
    rgb = img[..., :3].astype(np.float32)
    op = a >= 250
    bl = op & (rgb.min(-1) >= 225)
    rj = op & (rgb[..., 0] > 150) & (rgb[..., 1] < 120) & (rgb[..., 2] < 120)
    for nombre, sel, ref in (("blanco", bl, BLANCO), ("rojo", rj, ROJO)):
        if sel.sum() > 20:
            c = rgb[sel].mean(0)
            med[nombre] = {"rgb": [round(float(v), 1) for v in c], "px": int(sel.sum()),
                           "dif_max": round(float(np.abs(c - np.array(ref, np.float32)).max()), 1)}
    e = 8
    med["alfa_esquinas_max"] = int(max(a[:e, :e].max(), a[:e, -e:].max(), a[-e:, :e].max(), a[-e:, -e:].max()))
    med["alfa_max"] = int(a.max())
    return med


def render(out, a):
    if out.exists() and not a.forzar:
        raise SystemExit(f"!! ya existe {out} (usar --forzar)")
    side = out.with_name(out.name + ".json")
    if side.exists():
        side.unlink()
    lado, fps = a.lado, a.fps
    dib = Dibujo(lado, a.escala_pantalla)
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
            pm = dib.cuadro(i / fps)
            if not a.sin_pop:
                pm = pop(pm, i, lado)
            pr.stdin.write(a_rgba8(pm).tobytes())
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
    med = medir(decod_rgba(out, 1.0, lado))
    pb = probe(out)
    info = {"script": "dibujo_oido.py", "lado": lado, "dur": round(nf / fps, 3), "cuadros": nf,
            "escala_pantalla": a.escala_pantalla, "medido": med, "probe": pb, "sha1": sha1(out),
            "bytes": out.stat().st_size}
    side.write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf8")
    print(f"ok {out} · {lado}px · {info['dur']} s · {pb.get('codec_name')}/{pb.get('profile')} {pb.get('pix_fmt')} "
          f"{pb.get('color_space')}/{pb.get('color_primaries')}/{pb.get('color_transfer')} · blanco "
          f"{med.get('blanco', {}).get('dif_max', '—')} · rojo {med.get('rojo', {}).get('dif_max', '—')} · alfa "
          f"esquinas {med.get('alfa_esquinas_max', '—')}")
    return out


def cuadros_y_tira(out, a):
    lado = a.lado
    tiempos = (0.05, 0.30, 0.90, 1.80)
    filas = {40: [], 205: []}
    if a.cuadros:
        Path(a.cuadros).mkdir(parents=True, exist_ok=True)
    for t in tiempos:
        img = decod_rgba(out, t, lado)
        if img is None:
            continue
        al = img[..., 3:4].astype(np.float32) / 255.0
        for fondo in (90,) + tuple(filas):
            comp = (img[..., :3].astype(np.float32) * al + fondo * (1 - al)).astype(np.uint8)[..., ::-1]
            if fondo == 90:
                if a.cuadros:
                    cv2.imwrite(str(Path(a.cuadros) / f"{out.stem}-t{t:.2f}.jpg"), comp,
                                [cv2.IMWRITE_JPEG_QUALITY, 92])
            else:
                filas[fondo].append(cv2.resize(comp, (lado // 2, lado // 2), interpolation=cv2.INTER_AREA))
    if a.tira and filas[40]:
        m = lado // 2
        n = len(filas[40])
        hoja = np.full((2 * m + 6, n * (m + 6), 3), 128, np.uint8)
        for r, fondo in enumerate(filas):
            for i, tl in enumerate(filas[fondo]):
                hoja[r * (m + 6):r * (m + 6) + m, i * (m + 6):i * (m + 6) + m] = tl
        cv2.imwrite(str(a.tira), hoja, [cv2.IMWRITE_JPEG_QUALITY, 90])
        print("tira:", a.tira)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, help="salida .mov")
    ap.add_argument("--lado", type=int, default=1080)
    ap.add_argument("--dur", type=float, default=2.2, help="s (1,0-2,2; el insert lo corta en su --hasta)")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--escala-pantalla", type=float, default=0.45,
                    help="ancho del insert / 1080 (ancho_pct/100): ajusta la nube a la medida de la casa en pantalla")
    ap.add_argument("--sin-pop", action="store_true")
    ap.add_argument("--tira", help="hoja de contacto JPG (sobre gris oscuro y claro)")
    ap.add_argument("--cuadros", help="carpeta de JPG sobre gris medio para leer_frames")
    ap.add_argument("--forzar", action="store_true")
    a = ap.parse_args(argv)
    if not 1.0 <= a.dur <= 2.2:
        raise SystemExit("!! --dur entre 1,0 y 2,2 s (tope de b-roll de código)")
    if a.lado < 400:
        raise SystemExit("!! lado mínimo 400")
    if not 0.2 <= a.escala_pantalla <= 1.0:
        raise SystemExit("!! --escala-pantalla entre 0,2 y 1,0")
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    render(out, a)
    if a.tira or a.cuadros:
        cuadros_y_tira(out, a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
