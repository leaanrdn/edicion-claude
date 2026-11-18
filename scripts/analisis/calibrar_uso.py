# -*- coding: utf-8 -*-
"""calibrar_uso.py — la barra de uso SEMANAL de Claude medida en PÍXELES → cuántos tokens son el 1 % del plan.

    python scripts/analisis/calibrar_uso.py captura.png --reset "2026-11-14 16:00"      # lee y muestra (no escribe nada)
    python scripts/analisis/calibrar_uso.py captura.png --reset "2026-11-14 16:00" --guardar
        → registra la lectura en analisis/_costos/uso-barra.json (+ copia del PNG en analisis/_costos/uso-barra/)
          y deja el informe en analisis/_costos/uso-barra.md
    python scripts/analisis/calibrar_uso.py captura2.png --guardar      # el reset se hereda de la lectura anterior
    python scripts/analisis/calibrar_uso.py --aplicar                   # escribe plan_1pct_eq en la vara (sólo (b) con Δ% ≥ 3)

Leandro 12-11 mandó la captura «Weekly (7 day) · 36 % · Resets Sat, Nov 14 at 4:00 PM»: medir la barra en píxeles para
tener el % con decimales, y que la diferencia entre dos capturas diga cuántos tokens son el 1 % del plan semanal
(hasta hoy `plan_1pct_eq` = 14 M EQ_MODELO, ESTIMADO en la auditoría del 28-10).

LECTOR (`leer_barra`): busca solo la barra (sin coordenadas fijas: otro tamaño, zoom o tema claro/oscuro): franja horizontal
  ≥ 3 px de alto, larga (≥ 25 % del ancho, ≥ 8× su alto), con extremos redondeados, relleno a la izquierda y riel a la
  derecha. Mide en las FILAS CENTRALES (las de los extremos dan menos por el redondeo: 35,4 % en vez de 35,97 %) con
  cobertura subpíxel de los bordes (proyección RGB entre fondo, riel y relleno). Sin barra clara → para con el motivo.
CUENTAS (`calibrar`), unidades de `transcripts_claude.unidades` (EQ_MODELO, EQ, CRUDO) + reparto Opus/Sonnet/Haiku:
  (a) DEDUCIDO: desde el reset (reset − 7 d) hasta la lectura ÷ % de la barra (supone 0 % justo en el reset).
  (b) MEDIDO:   entre dos lecturas de la MISMA ventana: ΔEQ / Δ% con banda de ± ½ px de relleno por lectura.
  Con ≥ 3 lecturas, la unidad que menos se dispersa entre tramos; si cambia la mezcla de modelos, lo dice.
LO QUE EL DISCO NO VE (chats de claude.ai / Desktop / celular, sesiones en la nube, otras máquinas) también mueve la
  barra → todo «1 % =» de acá es un PISO del real. El historial de Claude Desktop (`plan-usage-history.json`, enteros)
  ya trae lecturas viejas de la barra: se usa para acotar (DEDUCIDO).
--aplicar escribe `plan_1pct_eq` + nota «MEDIDO …» en la vara SÓLO con (b) y Δ% ≥ 3, con backup previo en `_viejos/`.

RESTAR: reusa `transcripts_claude.mensajes/unidades` (las unidades de siempre), `medidor_uso.PROYECTOS/VARA_JSON/cargar_vara`
  (los mismos proyectos y vara que la barra del medidor) y la lectura en paralelo de `costo_total_renovada.medir`
  (ProcessPool + filtro por mtime: un mes ≈ 7 s, no hace falta el lector incremental del medidor). `uso_ventana.py`
  corre al importarse: se copió su ventana (`mensajes(p, desde, hasta)`), no su código.
ALINEAR: forma de `costo_total_renovada.py` (CLI argparse, tabla md, `--guardar` en `analisis/_costos/`).
Test: scripts/verificar/test_calibrar_uso.py (env EDICION_COSTOS_DIR · MEDIDOR_PROYECTOS · MEDIDOR_VARA · CALIBRAR_VIEJOS ·
  CALIBRAR_DESKTOP_HIST para correr en un temporal).
"""
import argparse
import hashlib
import json
import math
import os
import re
import shutil
import statistics
import sys
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
from PIL import Image

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comun"))
import transcripts_claude as tc  # noqa: E402
import medidor_uso as MU  # noqa: E402  (PROYECTOS · VARA_JSON · cargar_vara)

RAIZ = AQUI.parents[1]
COSTOS = Path(os.environ.get("EDICION_COSTOS_DIR") or RAIZ / "analisis/_costos")
LECTURAS = COSTOS / "uso-barra.json"
CAPTURAS = COSTOS / "uso-barra"
INFORME = COSTOS / "uso-barra.md"
VIEJOS = Path(os.environ.get("CALIBRAR_VIEJOS") or RAIZ / "_viejos")
DESKTOP_HIST = Path(os.environ.get("CALIBRAR_DESKTOP_HIST")
                    or Path(os.environ.get("APPDATA", str(Path.home()))) / "Claude" / "plan-usage-history.json")

SEMANA = timedelta(days=7)
UNIDADES = ("eq_modelo", "eq", "crudo")
NOMBRE = {"eq_modelo": "EQ_MODELO", "eq": "EQ", "crudo": "CRUDO"}
DELTA_MIN_APLICAR = 3.0      # % de barra entre las dos capturas para que --aplicar escriba
NO_VE = ("chats de claude.ai (web, Claude Desktop, celular)", "sesiones de Claude Code en la nube",
         "Claude Code en otras máquinas", "lo que se borró del disco")


# ── LECTOR DE LA BARRA ──────────────────────────────────────────────────────────────────────────────

class SinBarra(ValueError):
    """No hay una barra clara: se para con el motivo (nunca se inventa un %)."""


UMBRAL_FONDO = 6.0           # distancia RGB mínima para «no es fondo»


def _dist(x, c):
    return np.sqrt(((np.asarray(x, float) - np.asarray(c, float)) ** 2).sum(-1))


def _cov(v, a, b):
    """Fracción de `b` en un píxel v = (1−t)·a + t·b (proyección RGB, recortada a [0, 1])."""
    d = np.asarray(b, float) - a
    n = float(d @ d)
    return 0.0 if n == 0 else float(min(1.0, max(0.0, (np.asarray(v, float) - a) @ d / n)))


def _fondo(a):
    q = a.reshape(-1, 3).astype(np.int64)
    v, c = np.unique((q[:, 0] << 16) | (q[:, 1] << 8) | q[:, 2], return_counts=True)
    k = int(v[np.argmax(c)])
    return np.array([(k >> 16) & 255, (k >> 8) & 255, k & 255], float)


def _corrida(m):
    """(inicio, fin) de la corrida True más larga de una fila; None si no hay."""
    d = np.diff(np.concatenate(([0], m.astype(np.int8), [0])))
    ini, fin = np.flatnonzero(d == 1), np.flatnonzero(d == -1) - 1
    if not len(ini):
        return None
    k = int(np.argmax(fin - ini))
    return int(ini[k]), int(fin[k])


def _solapa(p, q):
    return (min(p[1], q[1]) - max(p[0], q[0]) + 1) / min(p[1] - p[0] + 1, q[1] - q[0] + 1)


def _bandas(a, fondo):
    """Grupos de filas seguidas con una corrida larga alineada: [(y0, y1, [(s, e) por fila])]."""
    H, W, _ = a.shape
    mask = _dist(a, fondo) > UMBRAL_FONDO
    largo_min = max(40, 0.25 * W)
    filas = []
    for y in range(H):
        c = _corrida(mask[y])
        filas.append(c if c and c[1] - c[0] + 1 >= largo_min else None)
    out, y = [], 0
    while y < H:
        if filas[y] is None:
            y += 1
            continue
        y0 = y
        while y + 1 < H and filas[y + 1] is not None and _solapa(filas[y], filas[y + 1]) >= 0.9:
            y += 1
        out.append((y0, y, filas[y0:y + 1]))
        y += 1
    return out


def _niveles(vals, fondo):
    """Uno o dos tonos en el interior de la fila del medio → (relleno, riel); None donde no hay."""
    if len(vals) < 3:
        raise SinBarra("franja demasiado corta")
    c1, c2 = vals[0].copy(), vals[-1].copy()
    lab = np.ones(len(vals), bool)
    for _ in range(12):
        lab = _dist(vals, c1) <= _dist(vals, c2)
        if lab.all() or not lab.any():
            break
        n1, n2 = np.median(vals[lab], 0), np.median(vals[~lab], 0)
        if np.allclose(n1, c1) and np.allclose(n2, c2):
            break
        c1, c2 = n1, n2
    dos = lab.any() and not lab.all() and _dist(c1, c2) >= max(8.0, 0.15 * max(_dist(c1, fondo), _dist(c2, fondo)))
    if not dos:
        nivel = np.median(vals, 0)
        k = float(_dist(nivel, fondo)) / math.sqrt(3)          # contraste por canal contra el fondo
        if k <= 35:
            return None, nivel                                  # sólo riel → 0 %
        if k >= 55:
            return nivel, None                                  # sólo relleno → 100 %
        raise SinBarra(f"un solo tono de contraste intermedio ({k:.0f}): no sé si es 0 % o 100 %")
    if int(np.count_nonzero(np.diff(lab.astype(np.int8)))) > 2 or not lab[0] or lab[-1]:
        raise SinBarra("la franja tiene más de dos tramos de color: no es una barra relleno|riel")
    if _dist(c1, fondo) <= _dist(c2, fondo):
        raise SinBarra("el tramo de la izquierda es más tenue que el de la derecha: no parece relleno|riel")
    return c1, c2


def _medir_fila(fila, s, e, fondo, F, R):
    """(relleno_px, riel_px) de UNA fila con cobertura subpíxel en los extremos y en el borde relleno|riel.
    None si la fila no tiene las mesetas (las de arriba/abajo, todo antialias)."""
    s, e = max(0, s - 2), min(len(fila) - 1, e + 2)
    seg = fila[s:e + 1]
    tol = lambda c: max(1.0, 0.02 * float(_dist(c, fondo)))  # noqa: E731  (meseta = el tono exacto)
    if F is not None and R is not None:
        iF, iR = np.flatnonzero(_dist(seg, F) <= tol(F)), np.flatnonzero(_dist(seg, R) <= tol(R))
        if not len(iF) or not len(iR) or iF[0] >= iR[0]:
            return None
        f0, r0, r1 = int(iF[0]), int(iR[0]), int(iR[-1])
        f1 = int(iF[iF < r0].max())
        izq = sum(_cov(v, fondo, F) for v in seg[:f0])
        borde = sum(_cov(v, R, F) for v in seg[f1 + 1:r0])
        der = sum(_cov(v, fondo, R) for v in seg[r1 + 1:])
        return izq + (f1 - f0 + 1) + borde, izq + (r1 - f0 + 1) + der
    nivel = F if F is not None else R
    i = np.flatnonzero(_dist(seg, nivel) <= tol(nivel))
    if not len(i):
        return None
    i0, i1 = int(i[0]), int(i[-1])
    tot = sum(_cov(v, fondo, nivel) for v in seg[:i0]) + (i1 - i0 + 1) + sum(_cov(v, fondo, nivel) for v in seg[i1 + 1:])
    return (tot, tot) if F is not None else (0.0, tot)


def _medir_banda(a, y0, y1, corr, fondo_global):
    H, W, _ = a.shape
    h = y1 - y0 + 1
    s, e = min(c[0] for c in corr), max(c[1] for c in corr)
    largos = [c[1] - c[0] + 1 for c in corr]
    if h < 3:
        raise SinBarra(f"franja de {h} px de alto (una línea, no una barra)")
    if h > 48 or max(largos) < 8 * h:
        raise SinBarra(f"franja de {max(largos)}×{h} px: demasiado alta para ser la barra (¿un panel? recortá la captura)")
    if s == 0 or e == W - 1:
        raise SinBarra("la franja toca el borde de la imagen: recortá con un poco de margen")
    if min(largos[0], largos[-1]) > max(largos) - 1:
        raise SinBarra("franja sin extremos redondeados (¿un panel o un encabezado?)")
    ys = [y for y in (y0 - 3, y0 - 2, y1 + 2, y1 + 3) if 0 <= y < H]
    fondo = np.median(np.concatenate([a[y, s:e + 1] for y in ys]), axis=0) if ys else fondo_global
    ym = (y0 + y1) // 2
    cs, ce = corr[ym - y0]
    F, R = _niveles(a[ym, cs + 2:ce - 1], fondo)
    med = []
    for y, (rs, re_) in zip(range(y0, y1 + 1), corr):
        m = _medir_fila(a[y], rs, re_, fondo, F, R)
        if m:
            med.append((y, *m))
    if not med:
        raise SinBarra("ninguna fila de la franja tiene el tono pleno del relleno/riel")
    tope = max(m[2] for m in med)
    cen = [m for m in med if m[2] >= tope - 0.25]
    rel, riel = statistics.fmean(m[1] for m in cen), statistics.fmean(m[2] for m in cen)
    return {"pct": min(100.0, max(0.0, 100.0 * rel / riel)), "relleno_px": rel, "riel_px": riel, "res_pct_px": 100.0 / riel,
            "filas": [y0, y1], "filas_centrales": [m[0] for m in cen], "x": [s, e],
            "dispersion_px": max(m[1] for m in cen) - min(m[1] for m in cen),
            "tema": "claro" if float(fondo @ [0.299, 0.587, 0.114]) > 128 else "oscuro",
            "niveles": {"fondo": [round(float(x), 1) for x in fondo],
                        "riel": None if R is None else [round(float(x), 1) for x in R],
                        "relleno": None if F is None else [round(float(x), 1) for x in F]}}


def leer_barra(png, barra=None):
    """PNG → {pct (2 decimales útiles), relleno_px, riel_px, res_pct_px, filas, filas_centrales, x, tema, niveles, …}.
    `barra` = cuál (1 = la de más arriba) si la captura tiene varias. Sin barra clara → SinBarra."""
    try:
        a = np.asarray(Image.open(png).convert("RGB"), dtype=float)
    except Exception as ex:  # noqa: BLE001
        raise SinBarra(f"no pude abrir la imagen ({ex})")
    fondo = _fondo(a)
    ok, motivos = [], []
    for y0, y1, corr in _bandas(a, fondo):
        try:
            ok.append(_medir_banda(a, y0, y1, corr, fondo))
        except SinBarra as ex:
            motivos.append(f"filas {y0}-{y1}: {ex}")
    if not ok:
        raise SinBarra("no encontré una barra clara (franja horizontal larga, ≥ 3 px de alto, extremos redondeados, "
                       "relleno a la izquierda)" + (": " + " · ".join(motivos[:4]) if motivos else "") + ". No invento un %.")
    if barra is None and len(ok) > 1:
        lista = " · ".join(f"{i}) filas {r['filas'][0]}-{r['filas'][1]} ≈ {r['pct']:.1f} %" for i, r in enumerate(ok, 1))
        raise SinBarra(f"hay {len(ok)} barras ({lista}): elegí la semanal con --barra N (1 = la de arriba)")
    k = barra or 1
    if not 1 <= k <= len(ok):
        raise SinBarra(f"--barra {k}: la captura tiene {len(ok)} barra(s)")
    H, W, _ = a.shape
    return {**ok[k - 1], "barra": k, "barras": len(ok), "tam": [W, H]}


# ── TOKENS DEL DISCO ────────────────────────────────────────────────────────────────────────────────

def _familia(modelo):
    m = (modelo or "").lower()
    return next((k for k in ("opus", "sonnet", "haiku") if k in m), "otro")


def _leer_uno(args):
    p, desde = args
    out = []
    try:
        for m in tc.mensajes(Path(p), datetime.fromtimestamp(desde)):
            u = tc.unidades([m])
            out.append((m["id"], m["ts"].timestamp(), _familia(m["modelo"]), u["crudo"], u["eq"], u["eq_modelo"]))
    except Exception:  # noqa: BLE001  (un .jsonl ilegible no frena la medición)
        pass
    return out


class Eventos:
    """Mensajes del disco por hora: (epoch, familia, crudo, eq, eq_modelo) con sumas acumuladas → suma(t0, t1)."""

    def __init__(self, filas):
        filas = sorted(filas, key=lambda f: f[0])
        self.t = np.array([f[0] for f in filas], float)
        self.fams = sorted({f[1] for f in filas})
        cum = lambda xs: np.concatenate(([0.0], np.cumsum(np.asarray(xs, float))))  # noqa: E731
        self.cum = {u: cum([f[2 + i] for f in filas]) for i, u in enumerate(("crudo", "eq", "eq_modelo"))}
        for fa in self.fams:
            self.cum["fam:" + fa] = cum([f[4] if f[1] == fa else 0.0 for f in filas])

    def suma(self, t0, t1):
        i, j = int(np.searchsorted(self.t, t0, "left")), int(np.searchsorted(self.t, t1, "left"))
        r = {u: float(self.cum[u][j] - self.cum[u][i]) for u in UNIDADES}
        r["pasos"] = j - i
        tot = r["eq_modelo"]
        r["mezcla"] = {}
        for fa in self.fams:
            v = float(self.cum["fam:" + fa][j] - self.cum["fam:" + fa][i])
            if tot and v > 0:
                r["mezcla"][fa] = v / tot
        return r


def eventos_disco(desde, workers=4):
    """Todos los proyectos de `medidor_uso.PROYECTOS`, transcripciones tocadas desde `desde` (epoch), en paralelo
    (forma de `costo_total_renovada.medir`). Un mensaje copiado en dos archivos (agente reanudado en otro chat) cuenta 1 vez."""
    trabajos, proyectos = [], 0
    raiz = Path(MU.PROYECTOS)
    for d in (sorted(raiz.iterdir()) if raiz.is_dir() else []):
        if not d.is_dir():
            continue
        proyectos += 1
        for x in tc.iter_transcripts(d):
            try:
                if x["path"].stat().st_mtime >= desde:
                    trabajos.append((str(x["path"]), desde))
            except OSError:
                continue
    vistos, filas, dob, dob_eqm = set(), [], 0, 0.0
    if trabajos:
        with ProcessPoolExecutor(max_workers=workers) as ex:
            for r in ex.map(_leer_uno, trabajos, chunksize=4):
                for mid, *f in r:
                    if mid in vistos:
                        dob += 1
                        dob_eqm += f[4]
                        continue
                    vistos.add(mid)
                    filas.append(tuple(f))
    return Eventos(filas), {"proyectos": proyectos, "transcripciones": len(trabajos), "mensajes": len(filas),
                            "dobles": dob, "dobles_eqm": dob_eqm}


# ── CUENTAS ─────────────────────────────────────────────────────────────────────────────────────────

def _dt(s):
    return datetime.fromisoformat(str(s).strip())


def _ep(s):
    return _dt(s).timestamp()


def _medio_px(l):
    return 0.5 * 100.0 / float(l["riel_px"])         # ± ½ px de relleno, en % de barra


def _tramo(ev, t0, t1, d, err, **extra):
    s = ev.suma(t0, t1)
    ok = d > 0
    return {**extra, "dpct": d, "err": err, "suma": s, "mezcla": s["mezcla"],
            "por_1pct": {u: s[u] / d for u in UNIDADES} if ok else None,
            "banda": {u: (s[u] / (d + err), s[u] / (d - err) if d > err else math.inf) for u in UNIDADES} if ok else None}


def dispersion(tramos, minimo=2):
    """CV (desvío / media) de «1 % =» entre tramos, por unidad → la unidad que mejor sigue la barra."""
    us = [x for x in tramos if x["por_1pct"] and x["dpct"] >= 1]
    if len(us) < minimo:
        return None
    cv = {}
    for u in UNIDADES:
        v = [x["por_1pct"][u] for x in us]
        m = statistics.fmean(v)
        cv[u] = statistics.pstdev(v) / m if m > 0 else math.inf
    return {"cv": cv, "mejor": min(cv, key=cv.get), "n": len(us)}


def aviso_mezcla(tramos, disp):
    """Si la mezcla de modelos cambia entre tramos y eso mueve el resultado, lo dice (None si no cambia)."""
    us = [x for x in tramos if x["por_1pct"] and x["dpct"] >= 1]
    if not disp or len(us) < 2:
        return None
    op = [x["mezcla"].get("opus", 0.0) for x in us]
    if max(op) - min(op) < 0.15:
        return None
    a, b = disp["cv"]["eq"], disp["cv"]["eq_modelo"]
    cual = ("EQ_MODELO la compensa (el precio por modelo explica la diferencia)" if b < a else
            "EQ_MODELO NO la compensa: el precio relativo Opus 5/3 (ESTIMADO) no calza con la barra")
    return (f"la mezcla cambió entre tramos (Opus {min(op) * 100:.0f}–{max(op) * 100:.0f} % del EQ_MODELO) y mueve el "
            f"resultado: dispersión con EQ (sin precio por modelo) {a * 100:.0f} % vs con EQ_MODELO {b * 100:.0f} % → {cual}")


def calibrar(lecturas, ev):
    """(a) desde el reset por lectura · (b) tramos entre lecturas consecutivas de la misma ventana · par más ancho de la
    ventana más reciente · unidad que mejor sigue (≥ 3 lecturas) · aviso de mezcla."""
    L = sorted(lecturas, key=lambda l: _ep(l["hora"]))
    a = []
    for l in L:
        w1 = _dt(l["reset"])
        a.append(_tramo(ev, (w1 - SEMANA).timestamp(), _ep(l["hora"]), float(l["pct"]), _medio_px(l),
                        n=l["n"], tipo="DEDUCIDO", pct=float(l["pct"])))
    por_v = {}
    for l in L:
        por_v.setdefault(_dt(l["reset"]), []).append(l)
    b, tramos, ancho = [], [], None
    for reset, ls in sorted(por_v.items()):
        pts = [(None, (reset - SEMANA).timestamp(), 0.0, 0.0)] + [(l["n"], _ep(l["hora"]), float(l["pct"]), _medio_px(l)) for l in ls]
        for (n0, t0, p0, e0), (n1, t1, p1, e1) in zip(pts, pts[1:]):
            x = _tramo(ev, t0, t1, p1 - p0, e0 + e1, de=n0, a=n1, tipo="MEDIDO" if n0 else "DEDUCIDO",
                       reset=reset.isoformat(timespec="minutes"))
            tramos.append(x)
            if n0:
                b.append(x)
        if len(ls) >= 2:
            l0, l1 = ls[0], ls[-1]
            ancho = _tramo(ev, _ep(l0["hora"]), _ep(l1["hora"]), float(l1["pct"]) - float(l0["pct"]),
                           _medio_px(l0) + _medio_px(l1), de=l0["n"], a=l1["n"], tipo="MEDIDO",
                           reset=reset.isoformat(timespec="minutes"))
    disp = dispersion(tramos) if len(L) >= 3 else None
    return {"a": a, "b": b, "b_ancho": ancho, "tramos": tramos, "unidad": disp,
            "mezcla": aviso_mezcla(tramos, disp or dispersion(tramos))}


def propuesta(R, L):
    """Lo que escribiría --aplicar: sólo (b) con Δ% ≥ 3 entre dos capturas de la misma ventana."""
    x = R["b_ancho"]
    if not x:
        return {"ok": False, "motivo": "no hay dos capturas de la misma ventana (falta la (b))"}
    if x["dpct"] < DELTA_MIN_APLICAR:
        return {"ok": False, "motivo": f"Δ% = {x['dpct']:.2f} entre #{x['de']} y #{x['a']} (< {DELTA_MIN_APLICAR:.0f}): "
                                       f"la banda de ± ½ px pesa demasiado"}
    if not x["por_1pct"] or x["suma"]["eq_modelo"] <= 0:
        return {"ok": False, "motivo": f"el disco no vio uso entre #{x['de']} y #{x['a']}"}
    v = int(round(x["por_1pct"]["eq_modelo"] / 1e5) * 1e5)
    por_n = {l["n"]: l for l in L}
    l0, l1 = por_n[x["de"]], por_n[x["a"]]
    lo, hi = x["banda"]["eq_modelo"]
    nota = (f"MEDIDO {datetime.now():%Y-%m-%d} · lecturas #{x['de']} ({_dt(l0['hora']):%d-%m %H:%M}, {float(l0['pct']):.2f} %) → "
            f"#{x['a']} ({_dt(l1['hora']):%d-%m %H:%M}, {float(l1['pct']):.2f} %): Δ {x['dpct']:.2f} % · ΔEQ_MODELO "
            f"{x['suma']['eq_modelo'] / 1e6:.1f} M → 1 % = {v / 1e6:.1f} M (banda {lo / 1e6:.1f}–{hi / 1e6:.1f} M por ± ½ px). "
            f"PISO: el disco no ve claude.ai/Desktop/celular, nube ni otras máquinas. scripts/analisis/calibrar_uso.py")
    return {"ok": True, "valor": v, "nota": nota, "tramo": x}


def aplicar(prop, vara=None):
    """Escribe plan_1pct_eq + nota en la vara (backup previo en _viejos/, mismo fin de línea). Nunca sin una (b) válida."""
    vara = Path(vara or MU.VARA_JSON)
    if not prop.get("ok"):
        print(f"NO APLICO: {prop['motivo']}. La vara queda como está.")
        return 1
    with open(vara, encoding="utf-8", newline="") as f:
        texto = f.read()
    nuevo, n1 = re.subn(r'("plan_1pct_eq"\s*:\s*)-?[0-9][0-9.eE+]*', lambda m: m.group(1) + str(prop["valor"]), texto, count=1)
    if n1 != 1:
        print(f"NO APLICO: {vara} no tiene «plan_1pct_eq».")
        return 1
    nota = json.dumps(prop["nota"], ensure_ascii=False)
    nuevo, n2 = re.subn(r'("_plan_1pct_eq_nota"\s*:\s*)"(?:[^"\\]|\\.)*"', lambda m: m.group(1) + nota, nuevo, count=1)
    if not n2:
        nuevo = re.sub(r'("plan_1pct_eq"\s*:\s*[0-9]+)', lambda m: m.group(1) + ', "_plan_1pct_eq_nota": ' + nota, nuevo, count=1)
    json.loads(nuevo)                                   # si el reemplazo rompió el JSON, se corta acá (sin escribir)
    VIEJOS.mkdir(parents=True, exist_ok=True)
    bak = VIEJOS / f"{vara.stem}.antes-calibrar-{datetime.now():%Y%m%d-%H%M%S}{vara.suffix}"
    shutil.copy2(vara, bak)
    with open(vara, "w", encoding="utf-8", newline="") as f:
        f.write(nuevo)
    print(f"APLICADO: plan_1pct_eq = {prop['valor']} en {vara} (backup: {bak})")
    return 0


# ── HISTORIAL DE CLAUDE DESKTOP (lecturas enteras que ya están en disco) ────────────────────────────

def historial_desktop():
    """[(epoch, % semanal entero)] de `plan-usage-history.json` (sólo t y u.sd; el resto no se lee)."""
    try:
        d = json.loads(DESKTOP_HIST.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    out = []
    for s in (d.get("samples") or []) if isinstance(d, dict) else []:
        sd = (s.get("u") or {}).get("sd") if isinstance(s, dict) else None
        if isinstance(sd, (int, float)) and s.get("t"):
            out.append((float(s["t"]) / 1000.0, float(sd)))
    return sorted(out)


def desktop(hist, ancla, ev, plan):
    """Semanas (reset = ancla ± k·7 d), trozos de Δ ≥ 5 % (DEDUCIDO: enteros ± 1) y muestras que no se movieron con uso."""
    W, a0 = SEMANA.total_seconds(), ancla.timestamp()
    ven = {}
    for t, p in hist:
        ven.setdefault(a0 + (math.floor((t - a0) / W) + 1) * W, []).append((t, p))
    semanas, trozos, quietas = [], [], []
    for r, ms in sorted(ven.items()):
        w0 = r - W
        baja = any(q < p for (_, p), (_, q) in zip(ms, ms[1:]))
        t1, p1 = ms[-1]
        s = ev.suma(w0, t1)
        semanas.append({"reset": r, "n": len(ms), "hasta": t1, "pct": p1, "suma": s, "baja": baja,
                        "por_1pct": {u: s[u] / p1 for u in UNIDADES} if p1 > 0 else None})
        if baja:
            continue
        t0, p0, tp, pp = w0, 0.0, w0, 0.0
        for t, p in ms:
            sp = ev.suma(tp, t)
            if p <= pp and sp["eq_modelo"] >= plan:
                quietas.append({"desde": tp, "hasta": t, "pct": p, "eqm": sp["eq_modelo"]})
            tp, pp = t, p
            if p - p0 >= 5:
                x = _tramo(ev, t0, t, p - p0, 1.0, desde=t0, hasta=t, p0=p0, p1=p, tipo="DEDUCIDO")
                trozos.append(x)
                t0, p0 = t, p
    return {"semanas": semanas, "trozos": trozos, "quietas": quietas}


# ── INFORME ─────────────────────────────────────────────────────────────────────────────────────────

def _M(x):
    return "∞" if x == math.inf else f"{x / 1e6:.1f} M"


def _h(ep):
    return datetime.fromtimestamp(ep).strftime("%d-%m %H:%M")


def _mz(mz):
    return " · ".join(f"{k.capitalize()} {v * 100:.0f} %" for k, v in sorted(mz.items(), key=lambda kv: -kv[1]) if v >= 0.005) or "—"


def _celdas(x):
    if not x["por_1pct"]:
        return " — | — | — | — | — | — | — |"
    s, p, (lo, hi) = x["suma"], x["por_1pct"], x["banda"]["eq_modelo"]
    return (f" {_M(s['eq_modelo'])} | **{_M(p['eq_modelo'])}** | {_M(lo)}–{_M(hi)} | {_M(p['eq'])} | {_M(p['crudo'])} | "
            f"{s['pasos']} | {_mz(x['mezcla'])} |")


CAB = "| EQ_MODELO | **1 % = EQ_MODELO** | banda (± ½ px) | 1 % = EQ | 1 % = CRUDO | pasos | mezcla (EQ_MODELO) |"


def informe(L, R, D, info, plan, nota_plan, prop, sin_guardar=()):
    lin = ["# Barra de uso semanal → calibración de `plan_1pct_eq`", "",
           f"Medido {datetime.now():%Y-%m-%d %H:%M} con `scripts/analisis/calibrar_uso.py` · la vara dice hoy 1 % = "
           f"{_M(plan)} EQ_MODELO ({nota_plan}) · disco: {info['transcripciones']} transcripciones de {info['proyectos']} "
           f"carpetas de proyecto, {info['mensajes']} mensajes; {info['dobles']} copias del mismo mensaje en otro archivo "
           f"({_M(info['dobles_eqm'])} EQ_MODELO) se cuentan UNA vez.", "",
           "## Lecturas de la barra (MEDIDO, píxeles)", "",
           "| # | hora | ventana (desde → reset) | **% barra** | relleno px | riel px | resolución | filas centrales | captura |",
           "|---|---|---|---|---|---|---|---|---|"]
    for l in sorted(L, key=lambda l: _ep(l["hora"])):
        r = _dt(l["reset"])
        cap = "(sin guardar)" if l["n"] in sin_guardar else f"`{l.get('png', '?')}`"
        lin.append(f"| {l['n']} | {_dt(l['hora']):%d-%m %H:%M} | {r - SEMANA:%d-%m %H:%M} → {r:%d-%m %H:%M} | **{float(l['pct']):.2f} %** | "
                   f"{float(l['relleno_px']):.2f} | {float(l['riel_px']):.2f} | {float(l['res_pct_px']):.3f} %/px (± ½ px = ± "
                   f"{_medio_px(l):.3f} %) | {l.get('filas_centrales', '?')} | {cap} |")
    lin += ["", "## (a) Desde el reset hasta cada lectura — DEDUCIDO (supone 0 % justo en el reset; ventana = 7 d)", "",
            "| # | % barra " + CAB, "|---" * 9 + "|"]
    for x in R["a"]:
        lin.append(f"| {x['n']} | {x['pct']:.2f} % |" + _celdas(x))
    lin += ["", "## (b) Entre dos lecturas de la misma ventana — MEDIDO", ""]
    if R["b"]:
        lin += ["| tramo | Δ % barra " + CAB, "|---" * 9 + "|"]
        for x in R["b"]:
            lin.append(f"| #{x['de']} → #{x['a']} | {x['dpct']:.2f} ± {x['err']:.2f} % |" + _celdas(x))
        x = R["b_ancho"]
        if x and (x["de"], x["a"]) not in {(y["de"], y["a"]) for y in R["b"]}:
            lin.append(f"| **#{x['de']} → #{x['a']}** (par más ancho) | {x['dpct']:.2f} ± {x['err']:.2f} % |" + _celdas(x))
    else:
        ult = max(L, key=lambda l: _ep(l["hora"]))
        lin.append(f"Todavía no: hace falta una 2.ª captura en la MISMA ventana, antes del reset {_dt(ult['reset']):%a %d-%m %H:%M} "
                   f"y con la barra al menos {DELTA_MIN_APLICAR:.0f} % más arriba (con menos, ± ½ px pesa demasiado).")
    lin += ["", "## Qué unidad sigue mejor a la barra", ""]
    U = R["unidad"]
    if U:
        lin.append(f"Con {len(L)} lecturas ({U['n']} tramos de ≥ 1 %): dispersión entre tramos " +
                   " · ".join(f"{NOMBRE[u]} {U['cv'][u] * 100:.1f} %" for u in UNIDADES) + f" → **{NOMBRE[U['mejor']]}**.")
    else:
        lin.append(f"Hace falta ≥ 3 lecturas (hay {len(L)}); por ahora, con el historial de Desktop (abajo, DEDUCIDO).")
    if R["mezcla"]:
        lin.append(f"⚠ {R['mezcla']}.")
    ds = dispersion(D["trozos"]) if D else None
    if ds:
        lin.append(f"Historial de Desktop (DEDUCIDO, {ds['n']} trozos de ≥ 5 %): " +
                   " · ".join(f"{NOMBRE[u]} {ds['cv'][u] * 100:.0f} %" for u in UNIDADES) + f" → {NOMBRE[ds['mejor']]}.")
        m = aviso_mezcla(D["trozos"], ds)
        if m:
            lin.append(f"⚠ Desktop: {m}.")
    lin += ["", "## Lo que el disco no ve → «1 %» sale MÁS BAJO que el real", "",
            "La barra cuenta TODO el uso de la cuenta; acá sólo se suman las transcripciones de Claude Code de esta PC. No se "
            "ven: " + " · ".join(NO_VE) + ". Ese uso sube la barra sin sumar tokens → cada «1 % =» de arriba es un PISO "
            "(lo real es ≥). Con muchos tramos, el más alto es el que menos uso invisible tuvo."]
    pisos = [(x["suma"]["eq_modelo"] / (x["dpct"] + x["err"]), f"captura {'#' + str(x['de']) if x['de'] else 'reset'} → #{x['a']}")
             for x in R["tramos"] if x["por_1pct"] and x["dpct"] >= 1]
    if pisos:
        v, q = max(pisos)
        lin.append(f"- Piso con las capturas (ΔEQ_MODELO ÷ (Δ% + banda)): **≥ {_M(v)}** ({q}).")
    if D and D["trozos"]:
        x = max(D["trozos"], key=lambda y: y["suma"]["eq_modelo"] / (y["dpct"] + 1))
        v = x["suma"]["eq_modelo"] / (x["dpct"] + 1)
        tope = max(y["por_1pct"]["eq_modelo"] for y in D["trozos"])
        bajos = [y for y in D["trozos"] if y["por_1pct"]["eq_modelo"] < 0.7 * tope]
        lin.append(f"- Piso con el historial de Desktop (DEDUCIDO, enteros ± 1 %): ≥ {_M(v)} ({_h(x['desde'])} → {_h(x['hasta'])}, "
                   f"{x['p0']:.0f} → {x['p1']:.0f} %). {len(bajos)} de {len(D['trozos'])} trozos dan < 70 % del más alto: ahí "
                   f"faltó ≥ 30 % del uso en el disco (uso invisible) o la muestra de Desktop era vieja.")
    if D and D["quietas"]:
        lin.append(f"- {len(D['quietas'])} muestra(s) de Desktop no se movieron aunque el disco sumó ≥ 1 % de la vara: " +
                   " · ".join(f"{_h(q['desde'])} → {_h(q['hasta'])} quieta en {q['pct']:.0f} % con {_M(q['eqm'])}"
                              for q in D["quietas"][:4]) + " → esas muestras pueden ser viejas (Desktop no refresca solo).")
    if D:
        lin += ["", "## Historial de Claude Desktop (`plan-usage-history.json`) — DEDUCIDO: enteros ± ½ %, sin píxeles", "",
                "| semana (reset) | muestras | última | % | EQ_MODELO | **1 % = EQ_MODELO** | 1 % = EQ | 1 % = CRUDO | mezcla |",
                "|---|---|---|---|---|---|---|---|---|"]
        for s in D["semanas"]:
            p = s["por_1pct"]
            c = (f"{_M(s['suma']['eq_modelo'])} | **{_M(p['eq_modelo'])}** | {_M(p['eq'])} | {_M(p['crudo'])}" if p else "— | — | — | —")
            lin.append(f"| {_h(s['reset'])}{' ⚠ baja dentro de la semana: otro reset' if s['baja'] else ''} | {s['n']} | "
                       f"{_h(s['hasta'])} | {s['pct']:.0f} % | {c} | {_mz(s['suma']['mezcla'])} |")
        if D["trozos"]:
            lin += ["", "| trozo (Δ ≥ 5 %) | Δ % " + CAB, "|---" * 9 + "|"]
            for x in D["trozos"]:
                lin.append(f"| {_h(x['desde'])} → {_h(x['hasta'])} | {x['p0']:.0f} → {x['p1']:.0f} % |" + _celdas(x))
    lin += ["", "## Vara (`plan_1pct_eq`)", ""]
    if prop["ok"]:
        lin.append(f"Con `--aplicar` escribiría `plan_1pct_eq` = {prop['valor']} y la nota «{prop['nota']}» (+ backup en `_viejos/`).")
    else:
        lin.append(f"Nada para escribir todavía: {prop['motivo']}. `--aplicar` no toca la vara.")
    return "\n".join(lin) + "\n"


# ── REGISTRO ────────────────────────────────────────────────────────────────────────────────────────

def cargar_lecturas():
    try:
        return json.loads(LECTURAS.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"_nota": "Lecturas de la barra semanal (calibrar_uso.py). pct/relleno_px/riel_px MEDIDOS en píxeles; "
                         "ventana = reset − 7 d.", "lecturas": []}


def reset_para(hora, reset_arg, L):
    """(reset, de dónde salió). Sin --reset: el de la lectura anterior, corrido de a 7 d hasta que la hora caiga adentro."""
    if reset_arg:
        r = _dt(reset_arg)
        if not r - SEMANA <= hora < r:
            sys.exit(f"⛔ la captura ({hora:%Y-%m-%d %H:%M}) no cae en la ventana de ese reset ({r - SEMANA:%d-%m %H:%M} → {r:%d-%m %H:%M})")
        return r, "--reset"
    if not L:
        sys.exit("⛔ primera lectura: falta --reset «AAAA-MM-DD HH:MM» (lo que dice «Resets …» en la captura)")
    r = _dt(max(L, key=lambda l: _ep(l["hora"]))["reset"])
    k = 0
    while hora >= r:
        r, k = r + SEMANA, k + 1
    while hora < r - SEMANA:
        r, k = r - SEMANA, k - 1
    return r, ("heredado de la lectura anterior" if k == 0 else f"DEDUCIDO: el anterior {'+' if k > 0 else ''}{7 * k} d")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("captura", nargs="?", help="PNG de la barra semanal (Configuración → Uso)")
    ap.add_argument("--hora", default=None, help="hora de la captura «AAAA-MM-DD HH:MM» (por defecto, la del archivo)")
    ap.add_argument("--reset", default=None, help="«Resets …» de la captura, «AAAA-MM-DD HH:MM»; sin esto, el de la lectura anterior")
    ap.add_argument("--barra", type=int, default=None, help="si la captura trae varias barras: cuál (1 = la de arriba)")
    ap.add_argument("--guardar", action="store_true", help="registra la lectura (json + copia del PNG) y escribe uso-barra.md")
    ap.add_argument("--aplicar", action="store_true", help="escribe plan_1pct_eq en la vara (sólo con (b) y Δ%% ≥ 3)")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--sin-historial", action="store_true", help="no usa el historial de Claude Desktop")
    a = ap.parse_args()

    base = cargar_lecturas()
    L = list(base.get("lecturas", []))
    nueva = None
    if a.captura:
        png = Path(a.captura)
        try:
            r = leer_barra(png, a.barra)
        except SinBarra as ex:
            print(f"⛔ {png.name}: {ex}")
            return 2
        hora = _dt(a.hora) if a.hora else datetime.fromtimestamp(png.stat().st_mtime).replace(microsecond=0)
        reset, de_donde = reset_para(hora, a.reset, L)
        print(f"Barra: {r['pct']:.2f} % (relleno {r['relleno_px']:.2f} px / riel {r['riel_px']:.2f} px · resolución "
              f"{r['res_pct_px']:.3f} %/px · filas centrales {r['filas_centrales']} · tema {r['tema']}) · hora {hora:%Y-%m-%d %H:%M} · "
              f"reset {reset:%Y-%m-%d %H:%M} ({de_donde})\n")
        sha = hashlib.sha1(png.read_bytes()).hexdigest()
        ya = next((l for l in L if l.get("sha1") == sha), None)
        if ya:
            print(f"(esa captura ya está registrada como #{ya['n']}: no se duplica)\n")
        else:
            nueva = {"n": max((l["n"] for l in L), default=0) + 1, "hora": hora.isoformat(timespec="seconds"),
                     "hora_de": "--hora" if a.hora else "mtime del PNG", "reset": reset.isoformat(timespec="minutes"),
                     "reset_de": de_donde, "ventana_desde": (reset - SEMANA).isoformat(timespec="minutes"),
                     "pct": round(r["pct"], 3), "relleno_px": round(r["relleno_px"], 3), "riel_px": round(r["riel_px"], 3),
                     "res_pct_px": round(r["res_pct_px"], 4), "filas_centrales": r["filas_centrales"],
                     "lector": {k: r[k] for k in ("filas", "x", "tema", "niveles", "barra", "barras", "tam")},
                     "png": f"uso-barra/{hora:%Y-%m-%d-%H%M}.png", "png_origen": str(png.resolve()), "sha1": sha,
                     "registrada": datetime.now().isoformat(timespec="seconds")}
            L.append(nueva)
    if not L:
        print("No hay lecturas registradas: pasá una captura (la primera con --reset).")
        return 1

    vara = MU.cargar_vara()
    plan = float(vara.get("plan_1pct_eq") or MU.PLAN_1PCT_EQ)
    try:
        nota_plan = json.loads(Path(MU.VARA_JSON).read_text(encoding="utf-8")).get("_plan_1pct_eq_nota", "")
    except (OSError, ValueError):
        nota_plan = ""
    nota_plan = "MEDIDO" if nota_plan.startswith("MEDIDO") else "ESTIMADO"
    hist = [] if a.sin_historial else historial_desktop()
    ancla = _dt(max(L, key=lambda l: _ep(l["hora"]))["reset"])
    desde = min([_ep(l["reset"]) - SEMANA.total_seconds() for l in L] +
                [ancla.timestamp() + (math.floor((t - ancla.timestamp()) / SEMANA.total_seconds())) * SEMANA.total_seconds()
                 for t, _ in hist[:1]])
    ev, info = eventos_disco(desde, a.workers)
    R = calibrar(L, ev)
    D = desktop(hist, ancla, ev, plan) if hist else None
    sin_guardar = {nueva["n"]} if nueva and not a.guardar else set()
    Lreg = [l for l in L if l["n"] not in sin_guardar]
    prop = propuesta(calibrar(Lreg, ev) if sin_guardar else R, Lreg)
    md = informe(L, R, D, info, plan, nota_plan, prop, sin_guardar)
    print(md)
    if a.guardar:
        COSTOS.mkdir(parents=True, exist_ok=True)
        if nueva:
            CAPTURAS.mkdir(parents=True, exist_ok=True)
            dst = COSTOS / nueva["png"]
            i = 2
            while dst.exists() and hashlib.sha1(dst.read_bytes()).hexdigest() != nueva["sha1"]:
                dst = dst.with_name(f"{dst.stem.split('~')[0]}~{i}.png")
                i += 1
            shutil.copy2(a.captura, dst)
            nueva["png"] = dst.relative_to(COSTOS).as_posix()
            base["lecturas"] = L
            LECTURAS.write_text(json.dumps(base, ensure_ascii=False, indent=1), encoding="utf-8")
        INFORME.write_text(md, encoding="utf-8")
        print(f"guardado: {LECTURAS} + {INFORME}" + (f" + {COSTOS / nueva['png']}" if nueva else ""))
    if a.aplicar:
        if sin_guardar:
            print("(la captura nueva no está guardada: --aplicar usa sólo las lecturas registradas)")
        return aplicar(prop)
    return 0


if __name__ == "__main__":
    sys.exit(main())
