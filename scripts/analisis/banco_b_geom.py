# -*- coding: utf-8 -*-
"""BANCO B · geometria de la composicion por plano (split / insert / full) contra el a-roll limpio y por costura dura.

Biblioteca de `banco_b_quien_comp.py`. Sin modelos: numpy sobre cuadros en gris (ffmpeg) reusando `caja_sobre_aroll`.

  cambio_vs_aroll(fr, fps, plano, refs)  -> region que CAMBIA contra el a-roll limpio: cobertura, caja, filas/columnas
  seam_cobertura(fr, fps, plano, eje)    -> (fraccion, cobertura) de la linea que es un escalon DURO en TODO el ancho
                                            (alto) del cuadro en la mayoria de los cuadros del plano (percentil 25)
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verificar"))
from caja_sobre_aroll import mascara  # noqa: E402

MAX_CUADROS = 300      # cuadros (60 s a 5 fps) que se miden como mucho por plano; más = muestreo parejo


def cambio_vs_aroll(fr, fps, t0, t1, refs, umbral=28, margen=0.15):
    """Mascara mediana de lo que cambia contra los cuadros limpios `refs`. None si no hay refs o cuadros."""
    if not refs:
        return None
    a = int((t0 + margen * (t1 - t0)) * fps)
    b = max(a + 1, int((t1 - margen * (t1 - t0)) * fps))
    idx = list(range(a, min(b, len(fr))))
    if not idx:
        idx = [min(len(fr) - 1, int((t0 + t1) / 2 * fps))]
    if len(idx) > MAX_CUADROS:      # un plano de minutos (a-roll solo): cuadros parejos, la mediana no cambia y la RAM sí se cuida
        idx = [idx[i] for i in np.linspace(0, len(idx) - 1, MAX_CUADROS).astype(int)]
    masks = np.array([mascara(fr[i], refs, umbral) for i in idx])
    d = np.median(masks.astype(np.uint8), axis=0) > 0
    H, W = d.shape
    fil = d.mean(1)
    col = d.mean(0)
    out = {"cov": float(d.mean()), "mask": d}
    ry = np.where(fil > 0.5)[0]
    cx = np.where(col > 0.5)[0]
    out["filas_frac"] = float(len(ry)) / H
    out["cols_frac"] = float(len(cx)) / W
    if len(ry) >= 4:
        y0, y1 = int(ry[0]), int(ry[-1]) + 1
        c2 = d[y0:y1].mean(0)
        xs = np.where(c2 > 0.5)[0]
        out["caja_y"] = (y0 / H, y1 / H)
        out["caja_x"] = (xs[0] / W, (xs[-1] + 1) / W) if len(xs) else None
        # que tan "relleno" esta el rectangulo: una franja (split) cubre todo el ancho
        out["ancho_caja"] = (out["caja_x"][1] - out["caja_x"][0]) if out["caja_x"] else 0.0
    else:
        out["caja_y"] = None
        out["caja_x"] = None
        out["ancho_caja"] = 0.0
    if len(cx) >= 4:
        out["x_ini"], out["x_fin"] = float(cx[0]) / W, float(cx[-1] + 1) / W
    return out


def _racha(v, hueco=2):
    """Racha mas larga de True (admite `hueco` False seguidos): (i0, i1 exclusivo) o None."""
    best, ini, fin, gap = None, None, None, 0
    for i, x in enumerate(list(v) + [False] * (hueco + 1)):
        if x:
            if ini is None:
                ini = i
            fin, gap = i + 1, 0
        elif ini is not None:
            gap += 1
            if gap > hueco:
                if best is None or fin - ini > best[1] - best[0]:
                    best = (ini, fin)
                ini = None
    return best


def bandas(d, t=0.25, minimo=0.08):
    """Region que cambia (mascara bool HxW) como BANDA: filas con > t de columnas cambiadas -> (y0, y1); dentro de esas
    filas, las columnas con > t -> (x0, x1). Y la lectura vertical (columnas primero). Todo en fracciones del cuadro."""
    H, W = d.shape
    out = {"h": None, "v": None}
    ry = _racha(d.mean(1) > t)
    if ry and (ry[1] - ry[0]) / H >= minimo:
        rx = _racha(d[ry[0]:ry[1]].mean(0) > t)
        if rx:
            out["h"] = (ry[0] / H, ry[1] / H, rx[0] / W, rx[1] / W)
    rx = _racha(d.mean(0) > t)
    if rx and (rx[1] - rx[0]) / W >= minimo:
        ry2 = _racha(d[:, rx[0]:rx[1]].mean(1) > t)
        if ry2:
            out["v"] = (rx[0] / W, rx[1] / W, ry2[0] / H, ry2[1] / H)
    return out


def seam_cobertura(fr, fps, t0, t1, eje="h", rango=(0.25, 0.75), k=3, escalon=14.0, margen=0.1, pct=25):
    """Linea que es borde DURO a lo largo de TODO el cuadro (no de un objeto): por linea candidata, fraccion de columnas
    (filas si eje='v') con un escalon > `escalon` entre k lineas de un lado y k del otro, por cuadro; percentil 25 temporal.
    Devuelve (fraccion de la mejor linea, cobertura 0-1, margen contra la 2da mejor)."""
    a = int((t0 + margen * (t1 - t0)) * fps)
    b = min(len(fr), max(a + 2, int((t1 - margen * (t1 - t0)) * fps)))
    if b - a > MAX_CUADROS:         # idem `cambio_vs_aroll`: cuadros parejos (el percentil temporal no cambia) y ~170 MB en vez de ~1 GB
        seg = fr[np.linspace(a, b - 1, MAX_CUADROS).astype(int)].astype(np.float32)
    else:
        seg = fr[a:b].astype(np.float32)
    if len(seg) < 2:
        return None, 0.0, 0.0
    if eje == "v":
        seg = seg.transpose(0, 2, 1)
    L = seg.shape[1]
    c = np.cumsum(np.pad(seg, ((0, 0), (1, 0), (0, 0))), axis=1)
    ys = np.arange(k, L - k)
    arriba = (c[:, ys, :] - c[:, ys - k, :]) / k
    abajo = (c[:, ys + k, :] - c[:, ys, :]) / k
    paso = np.abs(abajo - arriba) > escalon                  # (n, lineas, columnas)
    cob = paso.mean(axis=2)                                  # (n, lineas)
    perfil = np.percentile(cob, pct, axis=0)
    sel = np.where((ys >= rango[0] * L) & (ys <= rango[1] * L))[0]
    j = int(sel[np.argmax(perfil[sel])])
    resto = np.array([perfil[i] for i in sel if abs(i - j) > 3])
    return round(float(ys[j]) / L, 3), float(perfil[j]), float(perfil[j] - (resto.max() if len(resto) else 0.0))
