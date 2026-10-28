"""rebobinar_overlay.py — overlay «REBOBINAR» con alfa (ProRes 4444): ⏪ blanco + barra dorada hacia atrás + tracking.

QUÉ ES
  Capa transparente 1080×1920 para pegar ENCIMA de un b-roll full (H68 ad1: B2 «¿se puede revertir?») y que se lea
  como un video REBOBINANDO, sin una sola letra:
  · ⏪ BLANCO (dos triángulos redondeados, `--ancho-icono` 160 px) arriba a la izquierda; entra con pop de 4 cuadros
    y empuja 6 px hacia la izquierda 3 veces por segundo (blanco pleno: sin parpadeo, que se lee gris).
  · BARRA a la derecha del ⏪, a su altura: riel blanco al 25 % + relleno DORADO #C8941E con perilla, que retrocede de
    derecha a izquierda (`--p-desde` 0,82 → `--p-hasta` 0,10 del riel, acelerando).
  · `--lineas` 3 LÍNEAS DE TRACKING blancas al 20 % (`--alfa-lineas`) que bajan rápido, con grano; se apagan con borde
    suave dentro de `--sub-banda` (la altura del sub: ahí NO hay nada) y en la franja del ⏪/barra.
  Nube oscura de la casa (#1A1A1A difuminado) detrás del ⏪ y la barra: se leen sobre cualquier fondo.

SALIDA
  `--out <x.mov>`: ProRes 4444 yuva444p10le, convertido y etiquetado bt709 (matriz, primarias y transfer, vía
  setparams), 30 fps, mudo; dura `--dur` + `--cola` (la cola la corta `--hasta` al pegarlo). Sidecar `<x.mov>.json`
  con sha1, etiquetas medidas y ORO MEDIDO en el .mov decodificado. Nunca pisa sin `--forzar`.
  `--tira <jpg>`: 4 cuadros del .mov ya codificado sobre `--sobre <video>` (a `--sobre-vel`), o sobre gris.
  `--cuadros <dir>`: los mismos cuadros, 540×960, para `leer_frames.py`.

PEGAR (después de fx; SIEMPRE con --hasta; cualquier `--desde fx` lo borra → volver a pegarlo)
  python scripts/componer/overlay_alfa.py <x.mov> --video <entregable> --out-video <nuevo> \
      --t0 <B2 inicio ARMADO> --hasta <B2 fin ARMADO> --x 0 --y 0

USO (H68 ad1, B2 = 1,14 s)
  python scripts/componer/rebobinar_overlay.py --out <proy>/ad1/broll/h68-ad1-rebobinar.mov --dur 1.14 --forzar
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

W, H = 1080, 1920
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
ORO = (200, 148, 30)
NEGRO = (26, 26, 26)
BLANCO = (255, 255, 255)
SS = 2
HEAD = 360  # franja de arriba (⏪ + barra) que se compone aparte


def ease_pop(p):
    return 1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2


def tri_redondeado(w, h, r, ss):
    """Máscara (float 0-1) de un triángulo que apunta a la IZQUIERDA, esquinas de radio r (px finales), a ss×."""
    W2, H2 = int(round(w * ss)), int(round(h * ss))
    pad = int(round(r * ss)) + 2
    A = np.array([0.0, h / 2])
    B = np.array([w, 0.0])
    C = np.array([w, h])
    a, b, c = np.linalg.norm(B - C), np.linalg.norm(A - C), np.linalg.norm(A - B)
    inc = (a * A + b * B + c * C) / (a + b + c)
    rho = (w * h / 2) / ((a + b + c) / 2)
    k = max(0.05, (rho - r) / rho)
    pts = [(inc + (P - inc) * k) * ss + pad for P in (A, B, C)]
    m = np.zeros((H2 + 2 * pad, W2 + 2 * pad), np.uint8)
    cv2.fillPoly(m, [np.round(np.array(pts) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    rr = max(1, int(round(r * ss)))
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * rr + 1, 2 * rr + 1))
    m = cv2.dilate(m, ker)
    return m.astype(np.float32) / 255.0, pad


class Capa:
    def __init__(self, a):
        self.a = a
        wi = a.ancho_icono
        self.tw = wi / 2.0 + wi * 0.03  # cada triángulo (se solapan apenas)
        self.th = wi * 0.62
        self.tri, self.pad = tri_redondeado(self.tw, self.th, wi * 0.045, SS)
        rng = np.random.default_rng(a.semilla)
        self.lin = []
        alturas = [3.0, 6.0, 4.0, 5.0, 2.5]
        vel = [1500.0, 2300.0, 1150.0, 1900.0, 2600.0]
        for i in range(a.lineas):
            self.lin.append({"y0": float(rng.uniform(0, H)), "v": vel[i % 5], "g": alturas[i % 5],
                             "fases": rng.uniform(0, 2 * math.pi, 4), "seed": int(rng.integers(1 << 30))})
        y0, y1 = a.sub_banda
        ys = np.arange(H, dtype=np.float32)
        suave = 40.0
        dentro = np.clip(np.minimum(ys - (y0 - suave), (y1 + suave) - ys) / suave, 0, 1)
        arriba = np.clip((ys - (HEAD - 20)) / 40.0, 0, 1)
        self.permiso = (1 - dentro) * arriba  # 0 en el sub y en la franja del ⏪/barra

    def cabecera(self, t):
        """RGBA float (HEAD, W) straight alpha de ⏪ + barra + nube."""
        a = self.a
        hs, ws = HEAD * SS, W * SS
        f = 1.0 / a.fps
        # pop de entrada (4 cuadros) y fundido de 3 en la barra
        u = min(1.0, (t + f) / (4 * f))
        esc = 0.6 + 0.4 * ease_pop(u) if u < 1 else 1.0
        fb = min(1.0, (t + f) / (3 * f))
        # persecución 3 Hz: alfa de cada triángulo y empujón a la izquierda (diente de sierra)
        fase = 2 * math.pi * 3.0 * t
        # sin parpadeo de alfa: aun 238 contra 255 el de al lado se lee GRIS (Gemini 28-10) y el ⏪ es BLANCO;
        # el movimiento lo da el empujón a la izquierda
        al_a = al_b = 1.0 + 0.0 * fase
        empuje = -6.0 * ((3.0 * t) % 1.0)
        icon_a = np.zeros((hs, ws), np.float32)
        icon_b = np.zeros((hs, ws), np.float32)
        tri = self.tri
        if esc != 1.0:
            tri = cv2.resize(self.tri, None, fx=esc, fy=esc, interpolation=cv2.INTER_LINEAR)
        th_, tw_ = tri.shape
        cy = a.y * SS
        # ancho total del ícono a escala 1 y su centro, para escalar alrededor del centro
        wi = a.ancho_icono
        cx_icon = (a.x + wi / 2.0 + empuje) * SS
        for k, dst in ((0, icon_a), (1, icon_b)):
            # triángulo k: el izquierdo (k=0) arranca en x, el derecho a mitad del ícono
            x_rel = (k * wi / 2.0 - wi / 2.0) * esc * SS  # borde izq. del triángulo respecto del centro
            x0 = int(round(cx_icon + x_rel - self.pad * esc))
            y0 = int(round(cy - th_ / 2.0))
            xa, ya = max(0, x0), max(0, y0)
            xb, yb = min(ws, x0 + tw_), min(hs, y0 + th_)
            if xa < xb and ya < yb:
                dst[ya:yb, xa:xb] = np.maximum(dst[ya:yb, xa:xb], tri[ya - y0:yb - y0, xa - x0:xb - x0])
        # barra
        bx0 = (a.x + wi + 48) * SS
        bx1 = a.barra_fin * SS
        uu = min(1.0, max(0.0, t / max(1e-6, a.dur)))
        p = a.p_desde + (a.p_hasta - a.p_desde) * uu ** 1.7
        hx = bx0 + (bx1 - bx0) * p
        g = max(2, int(round(12 * SS)))
        S4 = 16
        riel = np.zeros((hs, ws), np.uint8)
        cv2.line(riel, (int(bx0 * S4), int(cy * S4)), (int(bx1 * S4), int(cy * S4)), 255, g, cv2.LINE_AA, 4)
        relleno = np.zeros((hs, ws), np.uint8)
        cv2.line(relleno, (int(bx0 * S4), int(cy * S4)), (int(hx * S4), int(cy * S4)), 255, g, cv2.LINE_AA, 4)
        cv2.circle(relleno, (int(hx * S4), int(cy * S4)), int(17 * SS * S4), 255, -1, cv2.LINE_AA, 4)
        riel = riel.astype(np.float32) / 255.0 * fb
        relleno = relleno.astype(np.float32) / 255.0 * fb
        icono = np.maximum(icon_a * al_a, icon_b * al_b)
        # a resolución final
        def baja(m):
            return cv2.resize(m, (W, HEAD), interpolation=cv2.INTER_AREA)
        icono, riel, relleno = baja(icono), baja(riel), baja(relleno)
        union = np.maximum(np.maximum(np.maximum(baja(icon_a), baja(icon_b)), riel), relleno)
        nube = cv2.GaussianBlur(union, (0, 0), 12)
        nube = np.minimum(1.0, nube * 1.9) * 0.60
        nube = np.roll(nube, 3, axis=0)
        # componer (premultiplicado): nube → riel (blanco 25 %) → relleno oro → ícono blanco
        rgb = np.zeros((HEAD, W, 3), np.float32)
        al = np.zeros((HEAD, W), np.float32)
        for color, m in ((NEGRO, nube), (BLANCO, riel * 0.25), (ORO, relleno), (BLANCO, icono)):
            mm = m[..., None]
            rgb = np.array(color, np.float32) * mm + rgb * (1 - mm)
            al = m + al * (1 - m)
        return rgb, al, (hx / SS, a.y)

    def cuadro(self, t, i_frame):
        out = np.zeros((H, W, 4), np.uint8)
        rgb, al, _ = self.cabecera(t)
        straight = np.where(al[..., None] > 1e-4, rgb / np.maximum(al[..., None], 1e-4), 0)
        out[:HEAD, :, :3] = np.clip(straight + 0.5, 0, 255).astype(np.uint8)
        out[:HEAD, :, 3] = np.clip(al * 255 + 0.5, 0, 255).astype(np.uint8)
        # líneas de tracking
        xs = np.arange(W, dtype=np.float32)
        for L in self.lin:
            yc = (L["y0"] + L["v"] * t) % (H + 240) - 120
            g = L["g"]
            r0, r1 = int(max(HEAD, math.floor(yc - g - 3))), int(min(H, math.ceil(yc + g + 3)))
            if r0 >= r1:
                continue
            rng = np.random.default_rng(L["seed"] + i_frame)
            fz = L["fases"]
            suave = (0.55 + 0.2 * np.sin(xs / 37.0 + fz[0] + 9 * t) + 0.15 * np.sin(xs / 11.0 + fz[1] - 23 * t)
                     + 0.1 * np.sin(xs / 173.0 + fz[2]))
            grano = rng.uniform(0.55, 1.0, W).astype(np.float32)
            perfil_x = np.clip(suave, 0.15, 1.0) * grano
            ys = np.arange(r0, r1, dtype=np.float32)
            perfil_y = np.clip(1 - (np.abs(ys - yc) - g / 2) / 2.5, 0, 1)
            a_l = (self.a.alfa_lineas * perfil_y[:, None] * perfil_x[None, :]
                   * self.permiso[r0:r1, None])
            prev = out[r0:r1, :, 3].astype(np.float32) / 255.0
            nuevo = a_l + prev * (1 - a_l)
            out[r0:r1, :, :3] = 255
            out[r0:r1, :, 3] = np.clip(nuevo * 255 + 0.5, 0, 255).astype(np.uint8)
        return out


def sha1(p):
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def decod_rgba(mov, t):
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", str(mov), "-frames:v", "1",
           "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba", "-f", "rawvideo", "-pix_fmt", "rgba", "-"]
    r = subprocess.run(cmd, capture_output=True, creationflags=NO_WINDOW)
    if r.returncode or len(r.stdout) < W * H * 4:
        return None
    return np.frombuffer(r.stdout[:W * H * 4], np.uint8).reshape(H, W, 4)


def fondo_de(video, t):
    if not video:
        return np.full((H, W, 3), 128, np.uint8)
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1",
           "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},format=rgb24",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    r = subprocess.run(cmd, capture_output=True, creationflags=NO_WINDOW)
    if r.returncode or len(r.stdout) < W * H * 3:
        return np.full((H, W, 3), 128, np.uint8)
    return np.frombuffer(r.stdout[:W * H * 3], np.uint8).reshape(H, W, 3)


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


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, help="salida .mov (ProRes 4444 con alfa)")
    ap.add_argument("--dur", type=float, default=1.14, help="largo visible (= el b-roll que tapa)")
    ap.add_argument("--cola", type=float, default=0.30, help="margen al final (lo corta --hasta)")
    ap.add_argument("--x", type=float, default=64, help="borde izquierdo del ⏪")
    ap.add_argument("--y", type=float, default=170, help="centro vertical del ⏪ y la barra")
    ap.add_argument("--ancho-icono", type=float, default=160)
    ap.add_argument("--barra-fin", type=float, default=1012, help="x donde termina el riel")
    ap.add_argument("--p-desde", type=float, default=0.82)
    ap.add_argument("--p-hasta", type=float, default=0.10)
    ap.add_argument("--lineas", type=int, default=3)
    ap.add_argument("--alfa-lineas", type=float, default=0.20)
    ap.add_argument("--sub-banda", type=float, nargs=2, default=[900, 1600], help="filas sin nada (altura del sub)")
    ap.add_argument("--semilla", type=int, default=7)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--sobre", help="video de fondo para --tira/--cuadros (p. ej. el B2)")
    ap.add_argument("--sobre-vel", type=float, default=1.0, help="velocidad del fondo (B2 va a 2×)")
    ap.add_argument("--tira", help="hoja de contacto JPG")
    ap.add_argument("--cuadros", help="carpeta de JPG 540×960 para leer_frames")
    ap.add_argument("--forzar", action="store_true")
    a = ap.parse_args(argv)
    if not 1 <= a.lineas <= 5:
        raise SystemExit("!! --lineas entre 1 y 5")
    if a.y + a.ancho_icono * 0.4 > HEAD - 30:
        raise SystemExit(f"!! --y {a.y}: el ⏪ y la barra tienen que quedar en las primeras {HEAD - 30} filas")
    out = Path(a.out)
    if out.exists() and not a.forzar:
        raise SystemExit(f"!! ya existe {out} (usar --forzar)")
    out.parent.mkdir(parents=True, exist_ok=True)
    side = out.with_name(out.name + ".json")
    if side.exists():
        side.unlink()
    capa = Capa(a)
    nf = int(round((a.dur + a.cola) * a.fps))
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba",
           "-s", f"{W}x{H}", "-r", str(a.fps), "-i", "-",
           "-vf", "scale=out_color_matrix=bt709:out_range=tv,setparams=color_primaries=bt709:color_trc=bt709:"
                  "colorspace=bt709:range=tv",
           "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", "-vendor", "apl0",
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-an", str(out)]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE, creationflags=NO_WINDOW)
    try:
        for i in range(nf):
            pr.stdin.write(capa.cuadro(i / a.fps, i).tobytes())
        pr.stdin.close()
        if pr.wait() != 0:
            raise RuntimeError("ffmpeg falló")
    except BaseException:
        try:
            pr.kill()
        except Exception:
            pass
        if out.exists():
            out.unlink()
        raise
    # oro medido: centro de la perilla a mitad del clip, en el .mov decodificado
    tm = a.dur / 2
    _, _, (hx, hy) = capa.cabecera(tm)
    img = decod_rgba(out, tm)
    oro = None
    if img is not None:
        m = img[int(hy) - 2:int(hy) + 3, int(hx) - 2:int(hx) + 3].reshape(-1, 4).astype(np.float32).mean(0)
        oro = {"t": round(tm, 3), "rgba": [round(float(v), 1) for v in m],
               "dif_max": round(float(np.abs(m[:3] - np.array(ORO)).max()), 1)}
    pb = probe(out)
    info = {"script": "rebobinar_overlay.py", "dur_visible": a.dur, "dur_archivo": round(nf / a.fps, 3),
            "cuadros": nf, "sub_banda": a.sub_banda, "oro_medido": oro, "probe": pb,
            "sha1": sha1(out), "bytes": out.stat().st_size,
            "pegar": f"python scripts/componer/overlay_alfa.py {out.as_posix()} --video <entregable> --out-video "
                     f"<nuevo> --t0 <B2 inicio ARMADO> --hasta <B2 fin ARMADO> --x 0 --y 0"}
    side.write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf8")
    print(f"ok {out} · {info['dur_archivo']} s · {pb.get('codec_name')}/{pb.get('profile')} {pb.get('pix_fmt')} "
          f"{pb.get('color_space')}/{pb.get('color_primaries')}/{pb.get('color_transfer')} · "
          f"oro {'—' if not oro else oro['dif_max']}")
    if a.tira or a.cuadros:
        ts = [0.05, 0.33, 0.70, max(0.0, a.dur - 0.08)]
        tiles = []
        if a.cuadros:
            Path(a.cuadros).mkdir(parents=True, exist_ok=True)
        for t in ts:
            ov = decod_rgba(out, t)
            bg = fondo_de(a.sobre, t * a.sobre_vel).astype(np.float32)
            if ov is None:
                continue
            al = ov[..., 3:4].astype(np.float32) / 255.0
            comp = (ov[..., :3].astype(np.float32) * al + bg * (1 - al)).astype(np.uint8)[..., ::-1]
            if a.cuadros:
                cv2.imwrite(str(Path(a.cuadros) / f"{out.stem}-t{t:.2f}.jpg"),
                            cv2.resize(comp, (540, 960), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 88])
            tl = cv2.resize(comp, (360, 640), interpolation=cv2.INTER_AREA)
            cv2.putText(tl, f"t{t:.2f}", (8, 630), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1, cv2.LINE_AA)
            tiles.append(tl)
        if a.tira and tiles:
            hoja = np.full((640, len(tiles) * 366, 3), 60, np.uint8)
            for k, tl in enumerate(tiles):
                hoja[:, k * 366:k * 366 + 360] = tl
            Path(a.tira).parent.mkdir(parents=True, exist_ok=True)
            cv2.imwrite(str(a.tira), hoja, [cv2.IMWRITE_JPEG_QUALITY, 88])
            print("tira:", a.tira)
    return 0


if __name__ == "__main__":
    sys.exit(main())
