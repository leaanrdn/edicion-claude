#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""MUESTRA 02-11, no es regla vigente.

layout_tarjeta.py — «CAMBIO DE LAYOUT» de la guía externa «edición 3 niveles» (Horizontes IA, nivel 2/PRO)
en la paleta «Lima eléctrica» (fondo #101010 · texto #FFFFFF · acento #C6FF3D · secundario #5B5BFF;
Bricolage Grotesque 800 en el panel, DM Sans 700 en subtítulo y etiquetas).

El a-roll viaja con RESORTE a una TARJETA redondeada arriba; abajo un PANEL dice lo que se dice («+45» que
sube; «eso del ZUMBIDO» con una onda; «en el oído») y REEMPLAZA al subtítulo (una sola zona de lectura);
en el corte de tomas vuelve a pantalla completa con resorte (el movimiento tapa el salto).

⚠ CHOCA con el gate `aroll_escala` (JAMÁS achicar el a-roll): por eso es MUESTRA y no herramienta del
sistema; no se corre el cierre sobre esto.

Python decide TODO por cuadro (resorte, rectángulo de la tarjeta, transformación del video, textos, contador,
onda, brillos) y Remotion sólo dibuja (`remotion/src/muestras/layout-tarjeta/`). Los controles leen esta
misma coreografía. Desenfoque de movimiento REAL en los cuadros que se mueven: 8 muestras dentro de un
obturador de 180° (sólo se mueve la coreografía; el a-roll queda congelado en su cuadro → sin fantasmas).

Sin GPU: Remotion con --gl=swangle; caras con YuNet en CPU.

    python scripts/componer/layout_tarjeta.py todo --edit <pieza>/edit --out <carpeta> --png <tira.png>
    pasos sueltos: preparar · render · componer · controles · tira   (mismos --edit/--out)
"""
import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
REM = EDIC / "remotion"
ENTRY = "src/muestras/layout-tarjeta/index.ts"
COMP = "LayoutTarjeta"
YUNET = EDIC / "modelos" / "face_detection_yunet_2023mar.onnx"
F_DM_VAR = EDIC / "fonts" / "_candidatas2" / "DMSans[opsz,wght].ttf"
F_BR_VAR = EDIC / "fonts" / "_candidatas2" / "BricolageGrotesque[opsz,wdth,wght].ttf"
WHOOSH = EDIC / "SONIDOS" / "Fast Whoosh 10.WAV"
PY312 = Path("C:/Program Files/Python312/python.exe")
NW = 0x08000000 if os.name == "nt" else 0          # CREATE_NO_WINDOW: ninguna consola a la vista

FONDO, BLANCO, LIMA, AZUL = "#101010", "#FFFFFF", "#C6FF3D", "#5B5BFF"
FAM_DM, FAM_BR = "LT DM Sans 700", "LT Bricolage 800"
ARCH_DM, ARCH_BR = "DMSans-700-opsz40.ttf", "Bricolage-800-opsz96.ttf"

W, H = 1080, 1920
MX, MY, HC, RAD = 56.0, 56.0, 1000.0, 44.0         # tarjeta destino: x=y=56 · 968 × 1000 · radio 44
Z_T, W_T = 0.64, 15.0                              # resorte de la tarjeta: sobrepaso ≈ 7 %, asentada en ≈ 0,42 s
Z_P, W_P = 0.52, 24.0                              # resorte de los «pop» del panel
ZP = 0.45                                          # vuelta: el sobrepaso (p < 0) es un empujón de zoom 1 + 0,45·|p|
GAP_SUB = 32                                       # sub PEGADO al cuello (gap medido en _mv_cara.json)
K_MB, OBT = 8, 0.5                                 # desenfoque: 8 muestras en medio cuadro (180°)
UMBRAL_MB = 2.5                                    # px que se mueve algo dentro del obturador para pedir desenfoque


# ------------------------------------------------------------------ utilidades
def run(cmd, **kw):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", creationflags=NW, **kw)
    if r.returncode != 0:
        raise SystemExit("!! falló: %s\n%s" % (" ".join(map(str, cmd))[:400], (r.stderr or r.stdout)[-2500:]))
    return r


def probe(v):
    return json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", v]).stdout)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out3(u):
    u = clamp(u)
    return 1 - (1 - u) ** 3


def ease_in3(u):
    u = clamp(u)
    return u ** 3


def resorte(t, zeta, omega):
    """Oscilador amortiguado (forma cerrada) de 0 a 1; t en segundos, t <= 0 → 0."""
    if t <= 0:
        return 0.0
    wd = omega * math.sqrt(1 - zeta * zeta)
    return 1 - math.exp(-zeta * omega * t) * (math.cos(wd * t) + (zeta * omega / wd) * math.sin(wd * t))


def ffloor(x):
    return int(math.floor(x + 1e-6))


# ------------------------------------------------------------------ fuentes
def fuentes_estaticas(dst):
    """Instancias estáticas (Chrome y PIL miden lo mismo): DM Sans opsz 40/wght 700 · Bricolage opsz 96/wdth 100/wght 800.
    La instancia por defecto de la variable de DM Sans es opsz 9 / wght 400: medir con la variable mide OTRA letra."""
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer
    dst.mkdir(parents=True, exist_ok=True)
    for src, ejes, nom in ((F_DM_VAR, {"opsz": 40, "wght": 700}, ARCH_DM),
                           (F_BR_VAR, {"opsz": 96, "wdth": 100, "wght": 800}, ARCH_BR)):
        out = dst / nom
        if out.exists():
            continue
        f = TTFont(str(src))
        tags = [a.axisTag for a in f["fvar"].axes]
        inst = instancer.instantiateVariableFont(f, {k: v for k, v in ejes.items() if k in tags})
        inst.save(str(out))


_FC = {}


def fnt(path, px):
    from PIL import ImageFont
    k = (str(path), round(px * 2) / 2)
    if k not in _FC:
        _FC[k] = ImageFont.truetype(k[0], size=k[1])
    return _FC[k]


def bbox(path, px, txt):
    """Tinta relativa a (inicio, línea base): (x0, y0, x1, y1), y0 < 0 arriba de la base."""
    return fnt(path, px).getbbox(txt, anchor="ls")


def largo(path, px, txt):
    return fnt(path, px).getlength(txt)


def cap_height(path):
    from fontTools.ttLib import TTFont
    f = TTFont(str(path))
    return f["OS/2"].sCapHeight / f["head"].unitsPerEm


# ------------------------------------------------------------------ medir la base
def caras(video):
    """YuNet en CPU, cuadro por cuadro (540×960 → coordenadas 1080×1920)."""
    import cv2
    det = cv2.FaceDetectorYN.create(str(YUNET), "", (540, 960), 0.6, 0.3, 50)
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(video), "-vf", "scale=540:960:flags=area",
                           "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE, creationflags=NW)
    sz, out = 540 * 960 * 3, []
    while True:
        b = pr.stdout.read(sz)
        if len(b) < sz:
            break
        _, fs = det.detect(np.frombuffer(b, np.uint8).reshape(960, 540, 3))
        if fs is None or len(fs) == 0:
            out.append(None)
            continue
        q = max(fs, key=lambda r: r[2] * r[3])
        x, y, w, h = (float(v) * 2 for v in q[:4])
        out.append({"x0": x, "y0": y, "x1": x + w, "y1": y + h, "ojo": float(q[5] + q[7]), "sc": float(q[14])})
    pr.wait()
    return out


def cortes(video):
    """Saltos de plano por diferencia de luma (135×240): cuadro donde EMPIEZA el plano nuevo."""
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(video), "-vf", "scale=135:240", "-f", "rawvideo",
                           "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE, creationflags=NW)
    prev, d = None, []
    while True:
        b = pr.stdout.read(135 * 240)
        if len(b) < 135 * 240:
            break
        f = np.frombuffer(b, np.uint8).astype(np.float32)
        if prev is not None:
            d.append(float(np.abs(f - prev).mean()))
        prev = f
    pr.wait()
    d = np.array(d)
    med = float(np.median(d))
    # costura entre tomas de la MISMA persona y el mismo fondo: salta sólo 4-5 × la mediana (medido 02-11: 5,1 y 4,1 ×;
    # el siguiente cuadro más movido, 2,1 ×) → umbral 3 × y >= 3 de luma absoluta
    return sorted(int(i) + 1 for i in np.where(d > max(3 * med, 3.0))[0]), med


def interp_caras(cs, n):
    """Rellena cuadros sin cara (interpolación lineal) y suaviza 5 cuadros."""
    keys = ["x0", "y0", "x1", "y1", "ojo"]
    idx = [i for i, c in enumerate(cs[:n]) if c]
    if not idx:
        raise SystemExit("!! YuNet no encontró ninguna cara en la base")
    arr = {k: np.interp(np.arange(n), idx, [cs[i][k] for i in idx]) for k in keys}
    ker = np.ones(5) / 5
    for k in keys:
        a = np.pad(arr[k], 2, mode="edge")
        arr[k] = np.convolve(a, ker, mode="valid")
    return arr


# ------------------------------------------------------------------ el plan (todo lo que no cambia por cuadro)
def armar_plan(edit, mat, pub):
    base = mat / "av_nosubs_prebroll.mp4"
    pv = probe(base)
    vs = [s for s in pv["streams"] if s["codec_type"] == "video"][0]
    num, den = (int(x) for x in vs["r_frame_rate"].split("/"))
    fps = num / den
    n = int(vs.get("nb_frames") or round(float(pv["format"]["duration"]) * fps))
    tl = json.load(open(mat / "timeline.json", encoding="utf-8"))
    job = json.load(open(mat / "job.json", encoding="utf-8"))
    ws = tl["words"]

    # texto con tildes y mayúsculas: el guion del job («g») tiene los MISMOS tokens que el timeline (se mapean por índice)
    cand = [job["g"]] if isinstance(job, dict) and isinstance(job.get("g"), str) else []

    def walk(o):
        if isinstance(o, dict):
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
        elif isinstance(o, str):
            cand.append(o)
    walk(job)
    cand = [c for c in cand if len(c.split()) == len(ws)]
    if not cand:
        print("~ ningún texto del job tiene los mismos tokens que el timeline: van las palabras del timeline")
    toks = cand[0].split() if cand else [w["text"] for w in ws]
    pal = [{"t": toks[i], "s": float(w["s"]), "e": float(w["e"]), "f": ffloor(float(w["s"]) * fps)}
           for i, w in enumerate(ws)]

    def idx(txt, desde=0):
        for i in range(desde, len(pal)):
            if pal[i]["t"].strip(".,").lower() == txt:
                return i
        raise SystemExit("!! no encuentro «%s» en el timeline" % txt)

    i45 = idx("45")
    iseg = idx("seguro", i45)
    ieso = idx("eso", iseg)
    izum = idx("zumbido", ieso)
    ien = idx("en", izum)
    ioido = idx("oído", ien)
    ila = idx("la", ioido)
    itiene = idx("tiene", ila)
    ipero = idx("pero", itiene)
    icomo = idx("como", ipero)

    cs = caras(base)
    cut, med = cortes(base)
    if len(cut) < 2:
        raise SystemExit("!! esperaba 2 cortes de tomas en la base y medí %s" % cut)
    cut1 = min(cut)
    # la vuelta va al corte que cae DESPUÉS de «oído» empezado: el movimiento tapa el salto de toma
    cut2 = min([c for c in cut if c > pal[ioido]["f"]] or [max(cut)])
    A = interp_caras(cs, n)

    f_ida = int(round((pal[i45]["s"] - 0.05) * fps))
    f_vuelta = cut2 - 2

    # --- pelo: borde superior de YuNet − c·alto, con c calibrado contra el «pelo_mas_alto» de rembg (_mv_cara.json)
    mvc = json.load(open(edit / "_mv_cara.json", encoding="utf-8")) if (edit / "_mv_cara.json").exists() else {}
    full = (mvc.get("formatos") or {}).get("full") or {}
    pelo_rembg = full.get("pelo_mas_alto")
    cuello_rembg = full.get("cuello_mas_bajo")
    tramo = (full.get("tramos") or [[0, n / fps]])[0]
    fr_t = [i for i in range(n) if tramo[0] * fps <= i <= tramo[1] * fps and cs[i]]
    hh = A["y1"] - A["y0"]
    c_pelo = 0.42
    if pelo_rembg and fr_t:
        lo, hi = 0.2, 0.8
        for _ in range(40):
            mid = (lo + hi) / 2
            if min(A["y0"][i] - mid * hh[i] for i in fr_t) > pelo_rembg:
                lo = mid
            else:
                hi = mid
        c_pelo = clamp((lo + hi) / 2, 0.30, 0.60)
    pelo = A["y0"] - c_pelo * hh
    menton = A["y1"]

    # --- Y0: qué fila de la fuente queda arriba de la tarjeta (constante: la cámara no persigue)
    def p_de(fc):
        return (resorte((fc - f_ida) / fps, Z_T, W_T) - resorte((fc - f_vuelta) / fps, Z_T, W_T))

    sel = [i for i in range(n) if p_de(i) >= 0.6]
    mejor = None
    for y0c in range(0, 700):
        peor = 1e9
        for i in sel:
            p = p_de(i)
            k = (W - 2 * MX * p) / W
            hcard = H - (H - HC) * p
            arriba = (pelo[i] - y0c * p) * k                  # aire sobre el pelo, dentro de la tarjeta
            abajo = hcard - (menton[i] - y0c * p) * k         # aire bajo el mentón (cuello + hombros)
            peor = min(peor, arriba - 34, (abajo - 150) * 0.5)
        if mejor is None or peor > mejor[1]:
            mejor = (y0c, peor)
    Y0 = mejor[0]

    # --- subtítulo: DM Sans 700, una altura para todo el video, pegado al cuello
    f_dm, f_br = pub / ARCH_DM, pub / ARCH_BR
    i_si = idx("si")
    defs = [(0, i_si - 1), (i_si, i45 - 1), (ila, itiene - 1), (itiene, ipero - 1), (ipero, icomo - 1),
            (icomo, len(pal) - 1)]

    def texto_linea(a, b):
        t = [pal[i]["t"] for i in range(a, b + 1)]
        t[-1] = t[-1].rstrip(".,;:")
        return t

    capH = cap_height(f_dm)
    sub_px = None
    for px in (92, 90, 88, 86, 84, 82, 80):
        if max(largo(f_dm, px, " ".join(texto_linea(a, b))) for a, b in defs) <= 0.86 * W:
            sub_px = px
            break
    if sub_px is None:
        raise SystemExit("!! un renglón del sub no entra ni a 80 px: partir el renglón")
    asc = -min(bbox(f_dm, sub_px, " ".join(texto_linea(a, b)))[1] for a, b in defs)
    desc = max(bbox(f_dm, sub_px, " ".join(texto_linea(a, b)))[3] for a, b in defs)
    # cuello más bajo de los tramos con sub: rembg (3,19-7,67) y YuNet (mentón + la misma distancia) para el resto
    sub_frames = list(range(0, f_ida)) + list(range(pal[ila]["f"], n))
    dist_cuello = (cuello_rembg - max(menton[i] for i in fr_t)) if (cuello_rembg and fr_t) else 60
    cuello = max(max(menton[i] for i in sub_frames) + dist_cuello, cuello_rembg or 0)
    sub_tinta_top = int(round(cuello + GAP_SUB))
    sub_base = sub_tinta_top + asc
    # eje del SUJETO (centrado óptico de /composicion): mediana del centro de la cara en los tramos con sub; UNA x
    sub_w = max(largo(f_dm, sub_px, " ".join(texto_linea(a, b))) for a, b in defs)
    cxs = float(np.median([(A["x0"][i] + A["x1"][i]) / 2 for i in sub_frames]))
    sub_cx = clamp(cxs, 24 + sub_w / 2, W - 24 - sub_w / 2)
    ventanas = [(0, cut1), (pal[i_si]["f"], f_ida), (pal[ila]["f"], pal[itiene]["f"]),
                (pal[itiene]["f"], pal[ipero]["f"]), (pal[ipero]["f"], pal[icomo]["f"]), (pal[icomo]["f"], n)]
    lineas = [{"i0": a, "i1": b, "f0": v[0], "f1": v[1], "txt": " ".join(texto_linea(a, b))}
              for (a, b), v in zip(defs, ventanas)]

    # --- panel: dos «momentos»; cada uno es un bloque de BORDE PAREJO (la leyenda mide lo que su titular),
    #     centrado ópticamente en el hueco bajo la tarjeta. Leyendas: DM Sans 700 en mayúsculas con tracking.
    yc = (MY + HC + H) / 2 - 14

    def leyenda(txt, ancho_obj, px_min=46, px_max=100, tr=0.10):
        """(px, ls, ancho, bbox) de la leyenda en caps con tracking tr·px cuyo ancho queda más cerca de ancho_obj."""
        mejor = None
        for px in range(px_min, px_max + 1):
            ls = tr * px
            w_ = largo(f_dm, px, txt) + ls * (len(txt) - 1)
            if mejor is None or abs(w_ - ancho_obj) < abs(mejor[2] - ancho_obj):
                mejor = (float(px), ls, w_)
        return mejor[0], mejor[1], mejor[2], bbox(f_dm, mejor[0], txt)

    # 1.er momento: «+45» (lo DESTAPA la tarjeta al subir, con paralaje: sin pop propio) + «SEGURO TE DIJERON»
    S45 = 420.0
    PLUS = 0.58 * S45
    b45 = bbox(f_br, S45, "45")
    dh = -b45[1]
    bp = bbox(f_br, PLUS, "+")
    rise = 0.60 * dh - (-(bp[1] + bp[3]) / 2)
    w45 = largo(f_br, PLUS, "+") + (b45[2] - b45[0]) - 0.02 * S45
    t_l1 = " ".join(pal[i]["t"] for i in range(iseg, ieso)).rstrip(".,").upper()
    px1, ls1, wl1, bl1 = leyenda(t_l1, 0.94 * w45)
    gap45 = 0.17 * dh
    o1 = (-(gap45 + dh) + (bl1[3] - bl1[1])) / 2            # centro del bloque respecto del top de su leyenda

    # 2.º momento: «ZUMBIDO» (pop) + onda + «EN EL OÍDO»: pasos IGUALES de top a top (ritmo de pila) y la onda
    #     casi tan alta como la palabra, así los dos huecos quedan parejos
    t_z = pal[izum]["t"].strip(".,").upper()
    SZ = 100.0
    while largo(f_br, SZ + 1, t_z) <= 0.62 * W:
        SZ += 1
    bz = bbox(f_br, SZ, t_z)
    hz, wz = bz[3] - bz[1], bz[2] - bz[0]
    t_l2 = " ".join(pal[i]["t"] for i in range(ien, ioido + 1)).rstrip(".,").upper()
    px2, ls2, wl2, bl2 = leyenda(t_l2, 0.93 * wz, tr=0.14)
    SW = 8.0
    AMP = clamp((hz - 10 - SW) / 2, 24.0, 50.0)
    paso2 = hz + 40.0
    w_onda = 0.96 * wz
    o2 = (-2 * paso2 + (bl2[3] - bl2[1])) / 2

    # cada bloque centrado en el hueco; si las dos leyendas caen a <= 40 px se unifican en UNA estación
    est1, est2 = yc - o1, yc - o2
    if abs(est1 - est2) <= 40:
        est1 = est2 = (est1 + est2) / 2
    b1 = est1 - gap45                              # base del «+45»
    y_l1 = est1 - bl1[1]                           # base de la leyenda 1 (su tinta arriba = est1)
    top_z = est2 - 2 * paso2
    y_z = top_z - bz[1]
    y_w = top_z + paso2 + AMP + SW / 2
    y_l2 = est2 - bl2[1]
    top45 = b1 - dh

    L = {
        "fps": fps, "n": n, "Y0": Y0, "Y0_peor": mejor[1], "c_pelo": c_pelo,
        "cortes": cut, "cut1": cut1, "cut2": cut2, "diff_med": med,
        "f_ida": f_ida, "f_vuelta": f_vuelta,
        "pal": pal,
        "sub": {"px": sub_px, "base": sub_base, "tinta_top": sub_tinta_top, "asc": asc, "desc": desc,
                "capH": capH * sub_px, "lineas": lineas, "cuello": cuello, "cx": sub_cx, "cx_sujeto": cxs,
                "ancho_max": sub_w},
        "m1": {"S45": S45, "PLUS": PLUS, "rise": rise, "dh": dh, "b1": b1, "top": top45, "w": w45,
               "par": 150.0, "f_in": f_ida + 1, "f_cnt0": pal[i45]["f"],
               "f_cnt1": pal[i45]["f"] + max(1, int(round((pal[i45]["e"] - pal[i45]["s"]) * fps))),
               "t_l1": t_l1, "px1": px1, "ls1": ls1, "wl1": wl1, "y_l1": y_l1, "bl1": list(bl1), "est": est1,
               "i_l1": list(range(iseg, ieso)), "f_out": pal[izum]["f"] - 4},
        "m2": {"t_z": t_z, "SZ": SZ, "y_z": y_z, "bz": list(bz), "f_z": pal[izum]["f"], "paso": paso2,
               "amp": AMP, "sw": SW, "y_w": y_w, "w_onda": w_onda, "top_z": top_z,
               "t_l2": t_l2, "px2": px2, "ls2": ls2, "wl2": wl2, "y_l2": y_l2, "bl2": list(bl2), "est": est2,
               "f_l2": pal[izum]["f"] + 3, "i_l2": list(range(ien, ioido + 1))},
        "yc": yc,
        "caras": {k: [round(float(v), 1) for v in A[k]] for k in A},
        "pelo": [round(float(v), 1) for v in pelo],
        "menton": [round(float(v), 1) for v in menton],
        "cara_detectada": [bool(c) for c in cs[:n]],
    }
    return L


# ------------------------------------------------------------------ la coreografía (un cuadro)
def p_de(L, tc):
    fps = L["fps"]
    return resorte((tc - L["f_ida"]) / fps, Z_T, W_T) - resorte((tc - L["f_vuelta"]) / fps, Z_T, W_T)


def tarjeta(L, tc):
    p = p_de(L, tc)
    if p >= 0:
        x, y = MX * p, MY * p
        w, h = W - 2 * MX * p, H - (H - HC) * p
        k = w / W
        return {"x": x, "y": y, "w": w, "h": h, "r": RAD * min(p, 1.0), "sh": min(p, 1.0),
                "vx": x, "vy": y - L["Y0"] * p * k, "vs": k}, p
    z = 1 + ZP * (-p)
    i = int(clamp(round(tc), 0, L["n"] - 1))
    cx = (L["caras"]["x0"][i] + L["caras"]["x1"][i]) / 2
    cy = (L["caras"]["y0"][i] + L["caras"]["y1"][i]) / 2
    return {"x": 0.0, "y": 0.0, "w": float(W), "h": float(H), "r": 0.0, "sh": 0.0,
            "vx": cx * (1 - z), "vy": cy * (1 - z), "vs": z}, p


def texto(capa, x, y, fam, px, color, partes, op=1.0, s=1.0, ox=None, oy=None, ty=0.0, nube=0, tnum=0):
    return {"k": "t", "capa": capa, "x": round(x, 2), "y": round(y, 2), "a": "middle", "f": fam, "px": px, "c": color,
            "partes": partes, "op": round(op, 4), "s": round(s, 5), "ox": round(ox if ox is not None else x, 2),
            "oy": round(oy if oy is not None else y, 2), "ty": round(ty, 2), "nube": nube, "tnum": tnum}


def palabras_partes(L, ids, fi, ultima_sin_punto=True, mayus=False):
    pal = L["pal"]
    out = []
    for j, i in enumerate(ids):
        t = pal[i]["t"].upper() if mayus else pal[i]["t"]
        if ultima_sin_punto and j == len(ids) - 1:
            t = t.rstrip(".,;:")
        out.append({"t": (" " if j else "") + t, "v": 1 if fi >= pal[i]["f"] else 0})
    return out


def cuadro(L, fi, tc, con_texto=True):
    """fi = cuadro entero (eventos SECOS: palabras, contador, fase de la onda) · tc = tiempo continuo (movimiento)."""
    fps = L["fps"]
    c, p = tarjeta(L, tc)
    it, puntos = [], []
    puntos += [(c["x"], c["y"]), (c["x"] + c["w"], c["y"] + c["h"])]
    for sx, sy in ((540, 300), (540, 1500), (120, 900), (960, 900)):
        puntos.append((c["vx"] + sx * c["vs"], c["vy"] + sy * c["vs"]))

    m1, m2 = L["m1"], L["m2"]
    # --- brillos del panel (lima en el 1.er momento, azul en el 2.º), siempre DEBAJO de la tarjeta
    a_in = clamp((tc - m1["f_in"]) / 8)
    x_m2 = clamp((tc - m1["f_out"]) / max(1, (m2["f_z"] + 2 - m1["f_out"])))
    a_out = 1 - clamp((tc - (L["f_vuelta"] + 1)) / 6)
    if a_in * a_out > 0:
        it.append({"k": "b", "g": "g_lima", "cx": 540, "cy": round(L["yc"], 1), "r": 600,
                   "op": round(0.11 * a_in * a_out * (1 - x_m2), 4)})
        it.append({"k": "b", "g": "g_azul", "cx": 540, "cy": round(L["yc"], 1), "r": 600,
                   "op": round(0.14 * a_out * x_m2, 4)})

    # --- onda (2.º momento): se dibuja del centro hacia afuera; la fase vive en el cuadro entero (no se desenfoca)
    if fi >= m2["f_z"] and a_out > 0:
        r = ease_out3((tc - m2["f_z"]) / 9)
        if r > 0.002:
            ts = fi / fps
            half = m2["w_onda"] / 2 * r
            xs = np.arange(540 - half, 540 + half + 0.01, 3.0)
            uu = (xs - (540 - m2["w_onda"] / 2)) / m2["w_onda"]
            env = np.sin(np.pi * np.clip(uu, 0, 1)) ** 1.6
            amp = m2["amp"] * (0.88 + 0.12 * math.sin(2 * math.pi * 5.0 * ts))
            ys = m2["y_w"] + amp * env * np.sin(2 * np.pi * (8.0 * uu - 2.6 * ts))
            d = "M" + " L".join("%.1f,%.1f" % (x, y) for x, y in zip(xs, ys))
            it.append({"k": "o", "d": d, "c": AZUL, "sw": m2["sw"],
                       "op": round(clamp((tc - m2["f_z"] + 1) / 2) * a_out, 4)})

    if con_texto:
        # --- 1.er momento: «+45» que la tarjeta DESTAPA al subir (paralaje: viaja con el resorte, sin pop propio →
        #     su entrada ES la transición) + contador 20→45 + «SEGURO TE DIJERON» (REVELA SECO)
        if L["f_ida"] <= fi < m1["f_out"] + 4:
            u_out = clamp((tc - m1["f_out"]) / 4)
            e_out = ease_in3(u_out)
            op = 1 - e_out
            s = 1 - 0.04 * u_out
            ty = m1["par"] * (1 - p) - 60 * e_out
            # contador: 20 → 45 (easeOutCubic) mientras dice «cuarenta y cinco»; cifras tabulares (no tiembla)
            u = clamp((fi - m1["f_cnt0"]) / max(1, m1["f_cnt1"] - m1["f_cnt0"]))
            v = int(round(20 + 25 * (1 - (1 - u) ** 3)))
            cy45 = m1["b1"] - m1["dh"] / 2
            it.append(texto("panel", 540, m1["b1"], FAM_BR, m1["S45"], LIMA,
                            [{"t": "+", "v": 1, "px": round(m1["PLUS"], 1), "dy": round(-m1["rise"], 2)},
                             {"t": "%d" % v, "v": 1, "dy": round(m1["rise"], 2), "dx": round(-0.02 * m1["S45"], 2)}],
                            op=op, s=s, ox=540, oy=cy45, ty=ty, tnum=1))
            hw, hh = m1["w"] / 2, m1["dh"] / 2
            puntos += [(540 - hw * s, cy45 + ty - hh * s), (540 + hw * s, cy45 + ty + hh * s)]
            if fi >= L["pal"][m1["i_l1"][0]]["f"]:
                # letter-spacing suma también detrás de la última letra: se corre ls/2 para que la TINTA quede centrada
                t1 = texto("panel", 540 + m1["ls1"] / 2, m1["y_l1"], FAM_DM, m1["px1"], BLANCO,
                           palabras_partes(L, m1["i_l1"], fi, mayus=True), op=op, s=s, ox=540, oy=cy45, ty=ty)
                t1["ls"] = round(m1["ls1"], 2)
                it.append(t1)
                puntos += [(540, m1["y_l1"] + ty)]
        # --- 2.º momento: «ZUMBIDO» (pop, rebote corto) + la onda que se dibuja + «EN EL OÍDO» que sube 3 cuadros después
        if m2["f_z"] <= fi < L["f_vuelta"] + 7 and a_out > 0:
            cyz = m2["y_z"] + (m2["bz"][1] + m2["bz"][3]) / 2
            pop = 0.72 + 0.28 * resorte((tc - m2["f_z"]) / fps, Z_P, W_P)
            it.append(texto("panel", 540, m2["y_z"], FAM_BR, m2["SZ"], LIMA, [{"t": m2["t_z"], "v": 1}],
                            op=clamp((tc - m2["f_z"] + 1) / 2) * a_out, s=pop, ox=540, oy=cyz))
            hw, hh = (m2["bz"][2] - m2["bz"][0]) / 2, (m2["bz"][3] - m2["bz"][1]) / 2
            puntos += [(540 - hw * pop, cyz - hh * pop), (540 + hw * pop, cyz + hh * pop)]
            if fi >= m2["f_l2"]:
                u2 = ease_out3((tc - m2["f_l2"] + 1) / 5)
                t2 = texto("panel", 540 + m2["ls2"] / 2, m2["y_l2"], FAM_DM, m2["px2"], BLANCO,
                           [{"t": m2["t_l2"], "v": 1}], op=u2 * a_out, ty=22 * (1 - u2))
                t2["ls"] = round(m2["ls2"], 2)
                it.append(t2)
                puntos += [(540, m2["y_l2"] + 22 * (1 - u2))]
        # --- subtítulo (pantalla completa): REVELA SECO, una altura, sin caja, con nube
        for ln in L["sub"]["lineas"]:
            if ln["f0"] <= fi < ln["f1"]:
                it.append(texto("sub", L["sub"]["cx"], L["sub"]["base"], FAM_DM, L["sub"]["px"], BLANCO,
                                palabras_partes(L, list(range(ln["i0"], ln["i1"] + 1)), fi), nube=1))
    return {"c": {k: round(v, 3) for k, v in c.items()}, "it": it}, puntos, p


def props_base(L, pub):
    capH = L["sub"]["capH"]
    return {
        "fps": L["fps"], "width": W, "height": H, "video": "base.mp4", "fondo": FONDO,
        "fuentes": [{"family": FAM_DM, "archivo": ARCH_DM}, {"family": FAM_BR, "archivo": ARCH_BR}],
        # «nube» de la casa: negro, alfa ≈ 0,85, alcance ≈ 0,34 × alto de letra, corrida abajo-derecha ≈ 0,046
        "nube": {"dil": round(0.10 * capH, 2), "s1": round(0.12 * capH, 2), "a1": 0.85,
                 "dx": round(0.046 * capH, 2), "dy": round(0.046 * capH, 2), "s2": round(0.035 * capH, 2), "a2": 0.55},
        "brillos": [{"id": "g_lima", "color": LIMA}, {"id": "g_azul", "color": AZUL}],
    }


def escribir_props(L, out):
    pub = out / "public"
    n = L["n"]
    pb = props_base(L, pub)
    con = [cuadro(L, f, f, True)[0] for f in range(n)]
    sin = [cuadro(L, f, f, False)[0] for f in range(n)]
    # cuadros que se mueven dentro del obturador → desenfoque por muestras
    mov = []
    for f in range(n):
        _, a, _ = cuadro(L, f, f - OBT / 2, True)
        _, b, _ = cuadro(L, f, f + OBT / 2, True)
        if len(a) == len(b):
            dmax = max(math.hypot(x1 - x0, y1 - y0) for (x0, y0), (x1, y1) in zip(a, b))
        else:
            dmax = 99.0
        if dmax > UMBRAL_MB:
            mov.append(f)
    deltas = [((i + 0.5) / K_MB - 0.5) * OBT for i in range(K_MB)]
    mb = []
    for f in mov:
        for d in deltas:
            q = cuadro(L, f, f + d, True)[0]
            q["vf"] = f
            mb.append(q)
    json.dump({**pb, "n": n, "cuadros": con}, open(out / "props.json", "w", encoding="utf-8"), ensure_ascii=False)
    json.dump({**pb, "n": n, "cuadros": sin}, open(out / "props_sin.json", "w", encoding="utf-8"), ensure_ascii=False)
    json.dump({**pb, "n": len(mb), "cuadros": mb}, open(out / "props_mb.json", "w", encoding="utf-8"),
              ensure_ascii=False)
    L["mov"] = mov
    L["deltas"] = deltas
    return mov


# ------------------------------------------------------------------ pasos
def paso_preparar(a):
    out, edit = Path(a.out), Path(a.edit)
    mat, pub = out / "material", out / "public"
    for d in (mat, pub, out / "render", out / "checks"):
        d.mkdir(parents=True, exist_ok=True)
    for nom in ("av_nosubs_prebroll.mp4", "timeline.json", "job.json", "_mv_cara.json"):
        if (edit / nom).exists() and not (mat / nom).exists():
            shutil.copy2(edit / nom, mat / nom)
    base = mat / "av_nosubs_prebroll.mp4"
    pv = probe(base)
    vs = [s for s in pv["streams"] if s["codec_type"] == "video"][0]
    # proxy con GOP 1 (cada cuadro es clave: el compositor de Remotion no se atrasa) y etiquetas BT.709
    if not (pub / "base.mp4").exists():
        run(["ffmpeg", "-v", "error", "-y", "-i", base, "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "8",
             "-g", "1", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
             "-colorspace", "bt709", "-color_range", "tv", pub / "base.mp4"])
    fuentes_estaticas(pub)
    L = armar_plan(edit, mat, pub)
    L["color_base"] = {k: vs.get(k) for k in ("color_space", "color_primaries", "color_transfer", "color_range")}
    mov = escribir_props(L, out)
    json.dump(L, open(out / "plan.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    s, m1, m2 = L["sub"], L["m1"], L["m2"]
    print("base %d cuadros a %.3f fps · cortes %s (mediana dif %.2f) · color %s" % (
        L["n"], L["fps"], L["cortes"], L["diff_med"], L["color_base"]))
    print("ida f%d (%.3f s) · vuelta f%d (%.3f s, corte de toma en f%d) · Y0=%d (margen peor %.1f) · pelo=y0-%.2f·alto" % (
        L["f_ida"], L["f_ida"] / L["fps"], L["f_vuelta"], L["f_vuelta"] / L["fps"], L["cut2"], L["Y0"], L["Y0_peor"],
        L["c_pelo"]))
    print("sub DM Sans 700 %dpx · tinta arriba y=%d (cuello %d + %d) · base y=%.1f · x=%.0f (eje del sujeto %.0f)" % (
        s["px"], s["tinta_top"], s["cuello"], GAP_SUB, s["base"], s["cx"], s["cx_sujeto"]))
    for ln in s["lineas"]:
        print("   sub f%3d-%3d «%s» (%.0f px)" % (ln["f0"], ln["f1"], ln["txt"], largo(Path(a.out) / "public" / ARCH_DM,
                                                                                         s["px"], ln["txt"])))
    print("panel (centro óptico y=%.0f): «+45» %dpx ancho %.0f (tope %.0f), cuenta f%d→f%d, sale f%d · «%s» %dpx "
          "ls %.1f ancho %.0f (estación %.0f)" % (L["yc"], m1["S45"], m1["w"], m1["top"], m1["f_cnt0"], m1["f_cnt1"],
                                                  m1["f_out"], m1["t_l1"], m1["px1"], m1["ls1"], m1["wl1"], m1["est"]))
    print("       «%s» %dpx ancho %.0f f%d · onda ±%.0f ancho %.0f · «%s» %dpx ls %.1f ancho %.0f f%d (estación %.0f)"
          " · paso de pila %.0f · tope del bloque %.0f" % (
              m2["t_z"], m2["SZ"], m2["bz"][2] - m2["bz"][0], m2["f_z"], m2["amp"], m2["w_onda"], m2["t_l2"],
              m2["px2"], m2["ls2"], m2["wl2"], m2["f_l2"], m2["est"], m2["paso"], m2["top_z"]))
    print("desenfoque de movimiento: %d cuadros × %d muestras (%s)" % (len(mov), K_MB, rangos(mov)))
    return L


def rangos(fs):
    if not fs:
        return "-"
    out, a, b = [], fs[0], fs[0]
    for f in fs[1:]:
        if f == b + 1:
            b = f
        else:
            out.append("%d-%d" % (a, b))
            a = b = f
    out.append("%d-%d" % (a, b))
    return ", ".join(out)


def remotion(out, props, dst, crf=8, frames=None):
    """Un render de Remotion. Si cae (02-11: «Failed to fetch …/proxy … ERR_CONNECTION_RESET» con la RAM comprometida
    al 90 % por otros agentes), se reintenta UNA vez con concurrencia 1."""
    conc = int(os.environ.get("REMOTION_CONCURRENCIA", "3"))
    cache = int(os.environ.get("REMOTION_CACHE_MB", "768")) * 1024 * 1024
    log = out / "render" / (Path(dst).stem + ".log")
    texto = ""
    for intento, c_ in enumerate([conc] if conc == 1 else [conc, 1]):
        cmd = ["node", REM / "node_modules" / "@remotion" / "cli" / "remotion-cli.js", "render", ENTRY, COMP, dst,
               "--props=%s" % props, "--public-dir=%s" % (out / "public"), "--codec=h264", "--crf=%d" % crf,
               "--pixel-format=yuv420p", "--image-format=png", "--color-space=bt709", "--muted", "--log=error",
               "--gl=swangle", "--concurrency=%d" % c_, "--timeout=180000",
               "--offthreadvideo-cache-size-in-bytes=%d" % cache]
        if frames:
            cmd.append("--frames=%s" % frames)
        t0 = time.time()
        r = subprocess.run([str(c) for c in cmd], cwd=str(REM), capture_output=True, text=True, encoding="utf-8",
                           errors="replace", creationflags=NW)
        texto += "== intento %d (concurrencia %d, rc %d)\n%s\n%s\n" % (intento + 1, c_, r.returncode, r.stdout, r.stderr)
        log.write_text(texto, encoding="utf-8")
        if r.returncode == 0:
            print("   render %s: %.0f s (concurrencia %d%s)" % (Path(dst).name, time.time() - t0, c_,
                                                              ", 2.º intento" if intento else ""))
            return
        print("   !! render %s cayó (concurrencia %d): %s" % (Path(dst).name, c_,
                                                             (r.stderr or r.stdout).strip()[-300:].replace("\n", " ")))
    raise SystemExit("!! Remotion falló (%s): ver %s" % (Path(dst).name, log))


def paso_prueba(a):
    """Render corto (cuadros 0-14, pantalla completa sin texto): velocidad y que el color NO se corra contra la base."""
    out = Path(a.out)
    dst = out / "render" / "prueba.mp4"
    t0 = time.time()
    remotion(out, out / "props_sin.json", dst, frames="0-14")
    seg = time.time() - t0
    gb, gs = lector_yuv(out / "material" / "av_nosubs_prebroll.mp4"), lector_yuv(dst)
    d = []
    for _ in range(15):
        fb, fs_ = next(gb, None), next(gs, None)
        if fb is None or fs_ is None:
            break
        y0, y1 = fb[:W * H].astype(np.int16), fs_[:W * H].astype(np.int16)
        c0, c1 = fb[W * H:].astype(np.int16), fs_[W * H:].astype(np.int16)
        d.append((float(np.abs(y1 - y0).mean()), float((y1 - y0).mean()), float(np.abs(c1 - c0).mean())))
    print("prueba: 15 cuadros en %.0f s (%.2f s/cuadro con arranque) · |ΔY| %.2f · ΔY %+.2f · |ΔUV| %.2f" % (
        seg, seg / 15, np.mean([x[0] for x in d]), np.mean([x[1] for x in d]), np.mean([x[2] for x in d])))


def paso_render(a):
    out = Path(a.out)
    remotion(out, out / "props.json", out / "render" / "con.mp4")
    remotion(out, out / "props_mb.json", out / "render" / "mb.mp4")
    remotion(out, out / "props_sin.json", out / "render" / "sin.mp4", crf=8)


def lector_yuv(path):
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"],
                          stdout=subprocess.PIPE, creationflags=NW)
    sz = W * H * 3 // 2
    try:
        while True:
            b = pr.stdout.read(sz)
            if len(b) < sz:
                break
            yield np.frombuffer(b, np.uint8)
    finally:                                   # lector abandonado a mitad: se corta ffmpeg (sin «Broken pipe»)
        if pr.poll() is None:
            pr.kill()
        pr.wait()


def desvio_render(L, out):
    """Corrimiento PAREJO del render de Remotion contra la base (medido 02-11: ΔY −1,06 igual en TODOS los
    niveles de 16 a 235 → redondeo del paso RGB→YUV, no de rango). Se mide en los cuadros de pantalla completa
    sin texto (render «sin») y se devuelve la corrección entera por plano (Y, U, V)."""
    gb, gs = lector_yuv(out / "material" / "av_nosubs_prebroll.mp4"), lector_yuv(out / "render" / "sin.mp4")
    q = W * H // 4
    d = []
    for f in range(max(1, L["f_ida"] - 1)):
        fb, fs_ = next(gb, None), next(gs, None)
        if fb is None or fs_ is None:
            break
        b16, s16 = fb.astype(np.int16), fs_.astype(np.int16)
        d.append([float((s16[a:z] - b16[a:z]).mean()) for a, z in ((0, W * H), (W * H, W * H + q), (W * H + q, None))])
    gb.close()
    gs.close()
    m = np.mean(d, axis=0) if d else np.zeros(3)
    return [int(-round(x)) if abs(x) >= 0.5 else 0 for x in m], [round(float(x), 3) for x in m]


def corregir(fr, off):
    if not any(off):
        return fr
    fr = fr.astype(np.int16)
    q = W * H // 4
    for (a, z), o in zip(((0, W * H), (W * H, W * H + q), (W * H + q, None)), off):
        if o:
            fr[a:z] += o
    return np.clip(fr, 0, 255).astype(np.uint8)


def loudness_mmax(path, pad=False):
    """M máx. de ebur128 (ventana de 400 ms): un sonido más corto que la ventana se mide con silencio detrás."""
    af = "apad=pad_dur=0.6,ebur128" if pad else "ebur128"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", af, "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=NW)
    import re
    ms = [float(m) for m in re.findall(r"\sM:\s*(-?[\d.]+)", r.stderr)]
    return max(ms) if ms else None


def paso_componer(a):
    """Desenfoque por muestras en los cuadros que se mueven + voz intacta con 2 whooshes suaves."""
    out = Path(a.out)
    L = json.load(open(out / "plan.json", encoding="utf-8"))
    mov = set(L["mov"])
    n = L["n"]
    cb = L.get("color_base") or {}
    tags = []
    for opt, k in (("-color_primaries", "color_primaries"), ("-color_trc", "color_transfer"),
                   ("-colorspace", "color_space"), ("-color_range", "color_range")):
        v = cb.get(k)
        if v and v != "unknown":
            tags += [opt, v]
    if not tags:
        tags = ["-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv"]
    off, med = desvio_render(L, out)
    print("render vs base (pantalla completa, sin texto): ΔY %+.2f · ΔU %+.2f · ΔV %+.2f → corrección %s" % (
        med[0], med[1], med[2], off))
    video = out / "render" / "con_mb.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", "%dx%d" % (W, H),
                            "-r", str(L["fps"]), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "14",
                            "-pix_fmt", "yuv420p", *tags, "-movflags", "+faststart", str(video)],
                           stdin=subprocess.PIPE, creationflags=NW)
    gm = lector_yuv(out / "render" / "mb.mp4")
    luma = []
    for f, fr in enumerate(lector_yuv(out / "render" / "con.mp4")):
        if f in mov:
            acc = np.zeros(fr.shape, np.uint32)
            for _ in range(K_MB):
                acc += next(gm)
            fr = ((acc + K_MB // 2) // K_MB).astype(np.uint8)
        fr = corregir(fr, off)
        luma.append(float(fr[:W * H].mean()))
        enc.stdin.write(fr.tobytes())
    enc.stdin.close()
    enc.wait()
    if len(luma) != n:
        raise SystemExit("!! el render tiene %d cuadros y el plan %d" % (len(luma), n))
    json.dump(luma, open(out / "checks" / "luma_por_cuadro.json", "w"), indent=0)

    # audio: la voz de la base INTACTA (sin ganancia) + whoosh a −12 dB de la voz en la ida y en la vuelta
    base = out / "material" / "av_nosubs_prebroll.mp4"
    m_voz, m_wh = loudness_mmax(base), loudness_mmax(WHOOSH, pad=True)
    g = (m_voz - 12.0) - m_wh if (m_voz is not None and m_wh is not None) else -6.0
    t1 = max(0.0, L["f_ida"] / L["fps"] - 0.05)
    t2 = max(0.0, L["f_vuelta"] / L["fps"] - 0.05)
    final = out / "MUESTRA-LIMA-LAYOUT-TARJETA.mp4"
    fc = ("[1:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[v];"
          "[2:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,volume=%.2fdB,adelay=%d:all=1[w1];"
          "[3:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,volume=%.2fdB,adelay=%d:all=1[w2];"
          "[v][w1][w2]amix=inputs=3:normalize=0:duration=first[a]") % (g, round(t1 * 1000), g, round(t2 * 1000))
    run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", base, "-i", WHOOSH, "-i", WHOOSH, "-filter_complex", fc,
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart",
         "-t", "%.3f" % (n / L["fps"]), final])
    L["audio"] = {"voz_Mmax": m_voz, "whoosh_Mmax": m_wh, "ganancia_db": round(g, 2), "t_whoosh": [t1, t2]}
    L["color_render"] = {"desvio_yuv": med, "correccion_yuv": off}
    json.dump(L, open(out / "plan.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("compuesto: %s · %d cuadros con desenfoque · luma mín %.1f · voz M-max %.1f · whoosh %+.1f dB en %.3f y %.3f s"
          % (final.name, len(mov), min(luma), m_voz or 0, g, t1, t2))


# ------------------------------------------------------------------ controles
def paso_controles(a):
    out = Path(a.out)
    L = json.load(open(out / "plan.json", encoding="utf-8"))
    ck = out / "checks"
    final = out / "MUESTRA-LIMA-LAYOUT-TARJETA.mp4"
    sin = out / "render" / "sin.mp4"
    fps, n = L["fps"], L["n"]
    rojos = []

    # 1 · duración, fps y audio
    pv = probe(final)
    vs = [s for s in pv["streams"] if s["codec_type"] == "video"][0]
    au = [s for s in pv["streams"] if s["codec_type"] == "audio"]
    dur = float(pv["format"]["duration"])
    print("1 · %s · %sx%s · %s fps · %.3f s · audio %s" % (final.name, vs["width"], vs["height"], vs["r_frame_rate"],
                                                         dur, au[0]["codec_name"] if au else "NO"))
    if (vs["width"], vs["height"]) != (W, H) or not au or abs(dur - n / fps) > 0.05:
        rojos.append("formato/duración/audio")

    # 2 · cuadros negros: blackdetect + luma por cuadro
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(final), "-vf",
                        "blackdetect=d=0.03:pix_th=0.10", "-an", "-f", "null", "-"], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", creationflags=NW)
    negros = [l for l in r.stderr.splitlines() if "black_start" in l]
    luma = json.load(open(ck / "luma_por_cuadro.json"))
    print("2 · cuadros negros: %s · luma por cuadro mín %.1f (f%d)" % (
        "NINGUNO" if not negros else negros, min(luma), int(np.argmin(luma))))
    if negros or min(luma) < 18:
        rojos.append("cuadro negro")

    # 3 · color: el FINAL en pantalla completa tiene que ser la base, fuera del texto (máscara: donde «con»
    #     y «sin» no difieren no hay texto ni sombreado). Se mide el entregable, no el render crudo.
    dif = []
    gb, gf = lector_yuv(out / "material" / "av_nosubs_prebroll.mp4"), lector_yuv(final)
    gc, gs = lector_yuv(out / "render" / "con.mp4"), lector_yuv(sin)
    for f in range(max(1, L["f_ida"] - 1)):
        fb, ff, fc, fs_ = next(gb), next(gf), next(gc), next(gs)
        yb, yf = fb[:W * H].astype(np.int16), ff[:W * H].astype(np.int16)
        lib = np.abs(fc[:W * H].astype(np.int16) - fs_[:W * H].astype(np.int16)) <= 2
        dif.append((float(np.abs(yf - yb)[lib].mean()), float((yf - yb)[lib].mean()), float(lib.mean())))
    for g_ in (gb, gf, gc, gs):
        g_.close()
    da, ds, cub = (np.mean([d[i] for d in dif]) for i in range(3))
    print("3 · color del FINAL vs base (pantalla completa, fuera del texto = %.0f %% del cuadro): |ΔY| medio %.2f · "
          "ΔY con signo %+.2f · corrección aplicada %s" % (100 * cub, da, ds,
                                                          (L.get("color_render") or {}).get("correccion_yuv")))
    if da > 2.0 or abs(ds) > 0.5:
        rojos.append("color corrido")

    # 4 · la cara dentro de la tarjeta (sobre el RENDER, YuNet): nunca cortada
    cs = caras(final)
    peor, fuera = None, []
    for f in range(n):
        q, p = tarjeta(L, f)
        if p < 0.6 or not cs[f]:
            continue
        c = cs[f]
        hh = c["y1"] - c["y0"]
        pelo = c["y0"] - L["c_pelo"] * hh
        m = min(pelo - q["y"], q["y"] + q["h"] - c["y1"], c["x0"] - q["x"], q["x"] + q["w"] - c["x1"])
        if peor is None or m < peor[0]:
            peor = (m, f, pelo - q["y"], q["y"] + q["h"] - c["y1"])
        if m < 8:
            fuera.append(f)
    sin_cara = [f for f in range(n) if not cs[f]]
    print("4 · cara en la tarjeta: margen peor %.0f px en f%d (aire sobre el pelo %.0f · bajo el mentón %.0f) · "
          "cuadros con la cara a < 8 px del borde: %s · sin cara detectada: %s" % (
              peor[0], peor[1], peor[2], peor[3], rangos(fuera) if fuera else "ninguno",
              rangos(sin_cara) if sin_cara else "ninguno"))
    if fuera:
        rojos.append("cara cortada")
    json.dump({"caras_render": cs}, open(ck / "caras_render.json", "w"), indent=0)

    # 5 · contraste del texto quemado (con vs sin) — script de la casa
    ts = []
    for ln in L["sub"]["lineas"]:
        ts.append((ln["f0"] + ln["f1"] - 1) / 2 / fps)
    m1, m2 = L["m1"], L["m2"]
    ts += [(m1["f_cnt1"] + 2) / fps, (m1["f_out"] - 2) / fps, (m2["f_l2"] + 6) / fps, (L["f_vuelta"] - 2) / fps]
    ts = sorted(set(round(t, 3) for t in ts))
    r = subprocess.run([str(PY312), "-u", str(EDIC / "scripts" / "verificar" / "contraste_capa.py"), str(final),
                        str(sin), "--tiempos", ",".join("%.3f" % t for t in ts), "--minimo", "4.5"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=NW)
    (ck / "contraste_capa.txt").write_text(r.stdout + r.stderr, encoding="utf-8")
    print("5 · contraste_capa (rc %d):" % r.returncode)
    for l in (r.stdout + r.stderr).strip().splitlines()[-16:]:
        print("      " + l)
    if r.returncode != 0:
        rojos.append("contraste")

    # 6 · composición (qa_composicion de /composicion): spec armado desde la MISMA coreografía
    pub = out / "public"
    els = []
    s = L["sub"]
    lh_sub = (s["asc"] + s["desc"]) / s["px"]
    for j, ln in enumerate(s["lineas"]):
        els.append({"id": "sub%d" % (j + 1), "tipo": "subtitulo", "t": [ln["f0"] / fps, ln["f1"] / fps],
                    "top": s["base"] - s["asc"], "cx": s["cx"], "px": s["px"], "font": "dm", "lineas": [ln["txt"]],
                    "lh": round(lh_sub, 3), "color": BLANCO, "grupo": "sub"})
    # ventana VISIBLE: el «+45» cuenta desde que la tarjeta lo destapa entero; el 2.º momento, hasta que la tarjeta
    # lo vuelve a tapar. El panel se centra en SU zona (la tarjeta está centrada), no contra el eje del sujeto.
    f_vis45 = next((f for f in range(L["f_ida"], n)
                    if MY * p_de(L, f) + H - (H - HC) * p_de(L, f) < m1["top"] + m1["par"] * (1 - p_de(L, f))),
                   L["f_ida"] + 6)
    t_fin2 = (L["f_vuelta"] + 4) / fps
    els.append({"id": "mas45", "tipo": "numero", "t": [f_vis45 / fps, (m1["f_out"] + 2) / fps], "top": m1["top"],
                "px": m1["S45"], "ancho": m1["w"], "alto": m1["dh"], "color": LIMA, "grupo": "m1",
                "entrada": "destape", "optico": False})
    els.append({"id": "lbl1", "t": [L["pal"][m1["i_l1"][0]]["f"] / fps, (m1["f_out"] + 2) / fps], "top": m1["est"],
                "px": m1["px1"], "font": "dm", "lineas": [m1["t_l1"]], "extra": m1["ls1"] * (len(m1["t_l1"]) - 1),
                "lh": round((m1["bl1"][3] - m1["bl1"][1]) / m1["px1"], 3), "color": BLANCO, "grupo": "m1",
                "entrada": "seco", "optico": False})
    els.append({"id": "zumbido", "t": [m2["f_z"] / fps, t_fin2], "top": m2["top_z"], "px": m2["SZ"], "font": "br",
                "lineas": [m2["t_z"]], "lh": round((m2["bz"][3] - m2["bz"][1]) / m2["SZ"], 3), "color": LIMA,
                "grupo": "m2", "entrada": "pop", "optico": False})
    els.append({"id": "onda", "tipo": "grafico", "t": [m2["f_z"] / fps, t_fin2], "top": m2["top_z"] + m2["paso"],
                "px": 1, "ancho": m2["w_onda"], "alto": 2 * m2["amp"] + m2["sw"], "grupo": "m2",
                "entrada": "dibujo", "optico": False})
    els.append({"id": "lbl2", "t": [m2["f_l2"] / fps, t_fin2], "top": m2["est"], "px": m2["px2"], "font": "dm",
                "lineas": [m2["t_l2"]], "extra": m2["ls2"] * (len(m2["t_l2"]) - 1),
                "lh": round((m2["bl2"][3] - m2["bl2"][1]) / m2["px2"], 3), "color": BLANCO, "grupo": "m2",
                "entrada": "sube", "optico": False})
    spec = {"video": str(sin), "w": W, "h": H, "safe": [0, H],
            "fuentes": {"dm": str(pub / ARCH_DM), "br": str(pub / ARCH_BR)}, "elementos": els}
    json.dump(spec, open(ck / "composicion_spec.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    r = subprocess.run([str(PY312), "-u", str(Path.home() / ".claude" / "skills" / "composicion" / "qa_composicion.py"),
                        str(ck / "composicion_spec.json")], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", creationflags=NW)
    (ck / "qa_composicion.txt").write_text(r.stdout + r.stderr, encoding="utf-8")
    print("6 · qa_composicion (rc %d):" % r.returncode)
    for l in (r.stdout + r.stderr).strip().splitlines():
        if l.startswith(("!!", "~ ", "~", "===")) or "ok" in l[:30] or "VEREDICTO" in l.upper():
            print("      " + l)

    # 7 · ritmo (qa_ritmo de /ritmo) — DORMIDO en la casa: corre sólo como información (--despierta)
    ev = [{"t": L["cut1"] / fps, "tipo": "corte", "que": "corte de toma"},
          {"t": L["cut2"] / fps, "tipo": "corte", "que": "corte de toma (bajo la vuelta)"},
          {"t": L["audio"]["t_whoosh"][0], "tipo": "sfx", "que": "whoosh ida"},
          {"t": L["f_ida"] / fps, "tipo": "transicion", "que": "tarjeta (ida) — destapa el +45"},
          {"t": m1["f_cnt0"] / fps, "tipo": "grafico-sostiene", "que": "contador 20→45"},
          {"t": m1["f_out"] / fps, "tipo": "grafico-out", "que": "+45 sale"},
          {"t": m2["f_z"] / fps, "tipo": "grafico-in", "que": "ZUMBIDO + onda"},
          {"t": m2["f_l2"] / fps, "tipo": "grafico-sostiene", "que": "EN EL OÍDO sube"},
          {"t": L["audio"]["t_whoosh"][1], "tipo": "sfx", "que": "whoosh vuelta"},
          {"t": L["f_vuelta"] / fps, "tipo": "transicion", "que": "tarjeta (vuelta)"},
          {"t": (L["f_vuelta"] + 6) / fps, "tipo": "zoom", "dur": 0.4, "d_escala": 0.033, "que": "rebote de la vuelta"}]
    for i in m1["i_l1"]:
        ev.append({"t": L["pal"][i]["f"] / fps, "tipo": "grafico-sostiene", "que": L["pal"][i]["t"].upper()})
    for ln in s["lineas"]:
        ev.append({"t": ln["f0"] / fps, "tipo": "subtitulo", "que": ln["txt"]})
    json.dump({"eventos": ev, "dur": n / fps}, open(ck / "ritmo_spec.json", "w", encoding="utf-8"), ensure_ascii=False,
              indent=1)
    r = subprocess.run([str(PY312), "-u", str(Path.home() / ".claude" / "skills" / "ritmo" / "qa_ritmo.py"),
                        str(ck / "ritmo_spec.json"), "--despierta"], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", creationflags=NW)
    (ck / "qa_ritmo.txt").write_text(r.stdout + r.stderr, encoding="utf-8")
    print("7 · qa_ritmo --despierta (informativo, rc %d): %s" % (r.returncode, " | ".join(
        l.strip() for l in (r.stdout + r.stderr).strip().splitlines()[-4:])))

    # 8 · cuadros para Gemma (leer_frames --local): mitad del resorte (ida), panel, mitad de la vuelta, vuelta asentada
    fg = ck / "frames_gemma"
    if fg.exists():
        shutil.rmtree(fg)
    fg.mkdir()
    sel = [L["f_ida"] + 3, L["f_ida"] + 7, m1["f_cnt1"] + 4, m2["f_z"] + 14, L["f_vuelta"] + 4, L["f_vuelta"] + 9]
    for f in sel:
        run(["ffmpeg", "-v", "error", "-y", "-i", final, "-vf", "select=eq(n\\,%d)" % f, "-vsync", "0", "-frames:v",
             "1", "-q:v", "2", fg / ("f%03d_%05.2fs.jpg" % (f, f / fps))])
    json.dump({"rojos": rojos, "frames_gemma": sel}, open(ck / "controles.json", "w"), indent=1)
    print("8 · cuadros para Gemma en %s: %s" % (fg, sel))
    print("CONTROLES: %s" % ("VERDE" if not rojos else "ROJO → " + ", ".join(rojos)))
    return rojos


def paso_tira(a):
    from PIL import Image, ImageDraw
    out = Path(a.out)
    L = json.load(open(out / "plan.json", encoding="utf-8"))
    final = out / "MUESTRA-LIMA-LAYOUT-TARJETA.mp4"
    fps = L["fps"]
    m1, m2 = L["m1"], L["m2"]
    sel = [(10, "sub"), (L["f_ida"] + 3, "resorte (ida)"), (m1["f_cnt1"] - 6, "tarjeta + contador"),
           (m2["f_z"] + 14, "ZUMBIDO + onda"), (L["f_vuelta"] + 4, "resorte (vuelta)"),
           (L["sub"]["lineas"][-1]["f0"] + 12, "pantalla completa")]
    tw, th, banda, gap = 300, 533, 78, 14
    img = Image.new("RGB", (gap + len(sel) * (tw + gap), th + banda + gap), FONDO)
    d = ImageDraw.Draw(img)
    f_t = fnt(out / "public" / ARCH_BR, 30)
    f_s = fnt(out / "public" / ARCH_DM, 22)
    tmp = out / "checks" / "_tira"
    tmp.mkdir(exist_ok=True)
    for j, (f, que) in enumerate(sel):
        p = tmp / ("f%03d.png" % f)
        run(["ffmpeg", "-v", "error", "-y", "-i", final, "-vf", "select=eq(n\\,%d)" % f, "-vsync", "0", "-frames:v",
             "1", p])
        im = Image.open(p).convert("RGB").resize((tw, th), Image.LANCZOS)
        x = gap + j * (tw + gap)
        img.paste(im, (x, gap))
        d.text((x, gap + th + 10), ("%.2f s" % (f / fps)).replace(".", ",") + " · cuadro %d" % f, font=f_t, fill=LIMA)
        d.text((x, gap + th + 46), que, font=f_s, fill=BLANCO)
    img.save(a.png)
    shutil.rmtree(tmp, ignore_errors=True)
    print("tira: %s (%dx%d)" % (a.png, img.width, img.height))


def main():
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8", errors="replace")      # consola cp1252: «→», «·», tildes
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="MUESTRA 02-11 (no es regla vigente): cambio de layout a tarjeta")
    ap.add_argument("paso", choices=["preparar", "prueba", "render", "componer", "controles", "tira", "todo"])
    ap.add_argument("--edit", help="carpeta edit/ de la pieza (para preparar)")
    ap.add_argument("--out", required=True, help="carpeta de trabajo de la muestra")
    ap.add_argument("--png", help="tira de cuadros (paso tira)")
    a = ap.parse_args()
    t0 = time.time()
    if a.paso in ("preparar", "todo"):
        paso_preparar(a)
    if a.paso == "prueba":
        paso_prueba(a)
    if a.paso in ("render", "todo"):
        paso_render(a)
    if a.paso in ("componer", "todo"):
        paso_componer(a)
    if a.paso in ("controles", "todo"):
        paso_controles(a)
    if a.paso in ("tira", "todo") and a.png:
        paso_tira(a)
    print("(%s: %.0f s)" % (a.paso, time.time() - t0))


if __name__ == "__main__":
    main()
