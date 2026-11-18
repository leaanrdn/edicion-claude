# -*- coding: utf-8 -*-
"""cara_traza.py — centro de la CARA del que habla cada ~3 cuadros: la traza que usa `zoom_tramos.py` tipo "seguir".
P6b SEGUIMIENTO-CARA (17-11, nota de Leandro en la ref 29 «seguimiento de camara-cara», técnica Z01 de
`_recursos-xception/CATALOGO-Y-PLAN.md`). Base también de D12 (texto pegado al cuello, fase 2).

    python -P scripts/componer/cara_traza.py <edit/> [--video X.mp4] [--cada 3] [--forzar]

MEDICIÓN: la que ya usa el sistema para la cara del que habla, IMPORTADA (no copiada): YuNet de `scripts/comun/zonas.py`
(`detector_caras` + `caras_grandes`: parámetros del gate texto_vs_cara_final; es lo que mide `espacio_insert.medir_persona`
→ `mv_cara.py`). Por muestra, la cara MÁS GRANDE (el que habla; como `layout_tarjeta.caras`). Cuadros exactos (`select` cada
`--cada`), leídos de a uno a 540×960 (poca RAM).
VIDEO: el mismo que recorta zoom_tramos (`av_nosubs_sin_zoom.mp4` si existe, si no `av_nosubs.mp4`): la traza no cambia al
aplicar el zoom.
CACHÉ `edit/_cara_traza.json` (forma de los `_mv_cara.json` / caché de espacio_insert): {"v", "video", "bytes", "mtime_ns",
"cada", "muestras": [[n, cx, cy, ancho] | [n, null, null, null]]} (px de 1080×1920; n = cuadro). Se re-mide sola si cambia el
video o `cada`.
SUAVIZADO (`suavizar`; `traza_tramo` lo aplica SÓLO dentro del tramo pedido, partido en los cortes — `scripts/comun/cortes_aroll.cortes`
— porque un corte teletransporta la cara y el b-roll de al lado no debe arrastrarla): mediana de las 5 muestras vecinas
(mata el falso: la mano de la ref 29 a 10,2 s) → huecos interpolados → EMA de ida y vuelta (α 0,5 por muestra, sin retraso: el
recorte no llega tarde a la cara).
Salida de consola: muestras, % con cara, rango del centro por segmento.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import zonas as Z  # noqa: E402  (detector_caras / caras_grandes: LA cara del sistema)

W, H, FPS = 1080, 1920, 30
CACHE, V = "_cara_traza.json", 1
CADA, VENTANA, EMA = 3, 5, 0.5
SALTO_PX = 60      # una muestra a > 60 px (5,6 % del ancho) de la mediana de sus vecinas es un falso, no la cabeza moviéndose


def fuente(edit):
    """El video que recorta zoom_tramos: el respaldo sin zoom si existe (misma regla que zoom_tramos.SRC)."""
    e = Path(edit)
    return e / "av_nosubs_sin_zoom.mp4" if (e / "av_nosubs_sin_zoom.mp4").exists() else e / "av_nosubs.mp4"


def clave(video, cada=CADA):
    st = Path(video).stat()
    return {"v": V, "video": Path(video).name, "bytes": st.st_size, "mtime_ns": st.st_mtime_ns, "cada": int(cada)}


def medir(video, cada=CADA):
    """[[n, cx, cy, ancho] | [n, None, None, None]] cada `cada` cuadros (px 1080×1920): la cara más grande (YuNet de zonas)."""
    det = Z.detector_caras()
    if det is None:
        sys.exit("!! cara_traza: falta cv2 o el modelo YuNet (modelos/face_detection_yunet_2023mar.onnx)")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"select='not(mod(n\\,{int(cada)}))',scale=540:960",
                          "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    sz, out, i = 540 * 960 * 3, [], 0
    while True:
        b = p.stdout.read(sz)
        if len(b) < sz:
            break
        cs = Z.caras_grandes(det, np.frombuffer(b, np.uint8).reshape(960, 540, 3))
        if cs:
            x0, y0, x1, y1 = max(cs, key=lambda c: (c[2] - c[0]) * (c[3] - c[1]))
            out.append([i * cada, round(float(x0 + x1) / 2, 1), round(float(y0 + y1) / 2, 1), round(float(x1 - x0), 1)])
        else:
            out.append([i * cada, None, None, None])
        i += 1
    p.stdout.close(); p.wait()
    return out


def guardar(edit, video, cada, muestras):
    (Path(edit) / CACHE).write_text(json.dumps(dict(clave(video, cada), muestras=muestras), ensure_ascii=False), encoding="utf-8")


def cargar(edit, video=None, cada=CADA, forzar=False):
    """Muestras de la caché (si es de este video y `cada`) o medidas y guardadas."""
    video = Path(video) if video else fuente(edit)
    f = Path(edit) / CACHE
    if f.exists() and not forzar:
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
            if {k: d.get(k) for k in clave(video, cada)} == clave(video, cada):
                return d["muestras"]
        except (ValueError, KeyError, OSError):
            pass
    mu = medir(video, cada)
    guardar(edit, video, cada, mu)
    return mu


def cortes_cuadros(edit, fps=FPS):
    """Cuadros donde salta el a-roll (fin de toma / recorte interno), de `cortes_aroll.cortes` (timeline.json). [] sin timeline."""
    if not (Path(edit) / "timeline.json").exists():
        return []
    import cortes_aroll as CA
    return sorted({round(c["t"] * fps) for c in CA.cortes(edit)})


def suavizar(ns, vals, ventana=VENTANA, ema=EMA, umbral=SALTO_PX):
    """UN segmento (sin cortes adentro) → valores suavizados en `ns`; None si no hay ningún dato.
    1. MEDIANA de los vecinos (`ventana` muestras, sin la propia; filtro de Hampel): la muestra que se aleja > `umbral` px es un
       falso (la mano de la ref 29) → hueco. Al borde del segmento la ventana se acorta (no se rellena repitiendo el borde: eso
       copiaba el falso si caía en la 1.ª muestra después de un corte).
    2. Huecos interpolados; en los bordes, recta de las 2 muestras más cercanas (≤ 2 pasos; después, constante).
    3. EMA de ida y vuelta (sin retraso) sobre el segmento extendido en espejo impar (como filtfilt: sin transitorio en los bordes)."""
    ns, v = np.asarray(ns, float), np.asarray(vals, float).copy()
    ok = ~np.isnan(v)
    if not ok.any():
        return None
    r = ventana // 2
    for i in np.nonzero(ok)[0]:
        vec = [v[j] for j in range(max(0, i - r), min(len(v), i + r + 1)) if j != i and ok[j]]
        if len(vec) >= 2 and abs(v[i] - np.median(vec)) > umbral:
            v[i] = np.nan
    ok = ~np.isnan(v)
    if not ok.any():
        return None
    k = np.nonzero(ok)[0]
    out = np.interp(ns, ns[ok], v[ok])
    if len(k) >= 2:
        paso = float(np.median(np.diff(ns))) if len(ns) > 1 else 1.0
        for borde, (a, b), ref in ((ns < ns[k[0]], (k[0], k[1]), k[0]), (ns > ns[k[-1]], (k[-2], k[-1]), k[-1])):
            d = np.clip(ns[borde] - ns[ref], -2 * paso, 2 * paso)
            out[borde] = v[ref] + (v[b] - v[a]) / (ns[b] - ns[a]) * d
    v, m = out, min(8, len(out) - 1)
    if m > 0:
        v = np.concatenate([2 * v[0] - v[m:0:-1], v, 2 * v[-1] - v[-2:-m - 2:-1]])
    for orden in (slice(None), slice(None, None, -1)):
        x = v[orden].copy()
        for i in range(1, len(x)):
            x[i] = ema * x[i] + (1 - ema) * x[i - 1]
        v = x[orden]
    return v[m:len(v) - m] if m > 0 else v


def traza_tramo(edit, video, n0, n1, cortes=(), cada=CADA, ema=EMA):
    """Centro de la cara por CUADRO en [n0, n1) → (fx, fy, crudo). Suavizado por segmento entre `cortes` (cuadros); un segmento
    sin ninguna cara queda NaN (el que llama decide). crudo = [(n, cx, cy)] medidos dentro del tramo (para el control)."""
    mu = cargar(edit, video, cada)
    lim = [n0] + sorted(c for c in cortes if n0 < c < n1) + [n1]
    fx, fy = np.full(n1 - n0, np.nan), np.full(n1 - n0, np.nan)
    crudo = []
    for a, b in zip(lim, lim[1:]):
        seg = [m for m in mu if a <= m[0] < b]
        crudo += [(m[0], m[1], m[2]) for m in seg if m[1] is not None]
        if not seg:
            continue
        ns = [m[0] for m in seg]
        sx = suavizar(ns, [np.nan if m[1] is None else m[1] for m in seg], ema=ema)
        sy = suavizar(ns, [np.nan if m[2] is None else m[2] for m in seg], ema=ema)
        if sx is None:
            continue
        q = np.arange(a, b)
        fx[a - n0:b - n0], fy[a - n0:b - n0] = np.interp(q, ns, sx), np.interp(q, ns, sy)
    return fx, fy, crudo


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("edit")
    ap.add_argument("--video", help="default: el que recorta zoom_tramos (av_nosubs_sin_zoom.mp4 o av_nosubs.mp4)")
    ap.add_argument("--cada", type=int, default=CADA)
    ap.add_argument("--forzar", action="store_true", help="re-medir aunque haya caché")
    a = ap.parse_args()
    e = Path(a.edit)
    video = Path(a.video) if a.video else fuente(e)
    if not video.is_absolute() and not video.exists():
        video = e / video
    mu = cargar(e, video, a.cada, a.forzar)
    n_tot = (mu[-1][0] + 1) if mu else 0
    con = sum(m[1] is not None for m in mu)
    print(f"   {video.name}: {len(mu)} muestras (cada {a.cada} cuadros) · cara en {con} ({100 * con / max(1, len(mu)):.0f} %) → {e / CACHE}")
    lim = [0] + [c for c in cortes_cuadros(e) if 0 < c < n_tot] + [n_tot]
    for x0, x1 in zip(lim, lim[1:]):
        fx, fy, cr = traza_tramo(e, video, x0, x1, (), a.cada)
        if np.isnan(fx).all():
            print(f"   {x0 / FPS:6.2f}-{x1 / FPS:6.2f} s  sin cara")
            continue
        print(f"   {x0 / FPS:6.2f}-{x1 / FPS:6.2f} s  x {np.nanmin(fx) / W * 100:4.1f}-{np.nanmax(fx) / W * 100:4.1f} %"
              f"  y {np.nanmin(fy) / H * 100:4.1f}-{np.nanmax(fy) / H * 100:4.1f} %  ({len(cr)} con cara)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
