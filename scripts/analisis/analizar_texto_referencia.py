# -*- coding: utf-8 -*-
"""analizar_texto_referencia.py — análisis de los 4 EJES del subtítulo/texto de un video de REFERENCIA (SIN Claude, sin API).

    .venv-voz/Scripts/python.exe scripts/analisis/analizar_texto_referencia.py <video_ref> [--out <dir>]
        [--transcript <json>] [--gpu] [--rehacer] [--max-eventos 60] [--n-fuentes 6]
        [--karaoke] [--sin-fuente] [--sin-gruesa] [--sin-cache]

Regla: `reglas/SUBS-CARTELES-OVERLAYS.md` («4 ejes», 15-10). Salida: `<out>/texto_ref.json` + `<out>/INFORME-TEXTO-REF.md` +
`<out>/recortes/*.png` (recortes AJUSTADOS del texto, ampliados, para Leandro; Claude NO los mira: se verifica con números).

  EJE 1 · CURVAS y TIPOS de apertura/salida de cada texto: OCR por muestras (texto_en_video, 2 fps) ubica cada evento; después
          se decodifican los cuadros a 30 fps de su ventana de entrada (y de salida) y se mide, por cuadro, OPACIDAD (proyección
          del cambio contra el cambio final sobre los píxeles del texto), ESCALA (alto/ancho de la caja de la letra contra la
          final) y POSICIÓN (dx, dy). Con eso: tipo (corte · fundido · escala · pop · sube/baja/entra_izq/entra_der · combinados),
          duración en CUADROS, easing aproximado (lineal · out_quad · out_cubic · in_cubic · in_out · back) y error del ajuste.
          Contraste grueso con `eventos_video.apertura_elemento` (la medición que ya usa el análisis de referencias).
  EJE 1b· TEMPOS: entrada/salida contra la palabra hablada (transcripción), cadencia de cambios, pausas sin texto, y el
          karaoke palabra a palabra (medir_karaoke_ref + kbold_transitions_stats) si el sub va de a 1-3 palabras.
  EJE 2 · USO DEL ESPACIO: altura/ancho/márgenes del texto y su relación con la cabeza y el cuello (cara YuNet, la misma
          que `texto_vs_cara_final.py`, en CPU): arriba / sobre la cara / sobre el cuello / bajo el cuello + aire a cada lado.
  EJE 3 · TIPOGRAFÍA: recorte ajustado + familia (fuente_texto: Storia font-classify, modelo local) + color de letra, contorno,
          sombra y contraste (tipografia_referencia.medir) + peso del trazo, caja de fondo, interlínea, mayúsculas.
  EJE 4 · AUDIO Y GUIÓN: alineación palabra↔texto, tiempo de lectura contra el piso de la casa (letras/20 s, mín. 0,5 s) y
          qué palabras se DESTACAN (color distinto dentro del texto; aproximado por proporción de caracteres).

Caché: si la referencia ya está en `analisis/_cache-referencias/` (ref_cache: idéntica o re-exportada) se REUSA su OCR
(`ocr_denso.json`) y su transcripción (`edit/transcripts/*.json`), y si ya tiene `_texto_ref/texto_ref.json` no se repite
nada (`--rehacer` lo fuerza). Al terminar guarda su resultado ahí (`--sin-cache` lo evita).
Por defecto SIN GPU (OCR en CPU, YuNet CPU, fuente ONNX CPU); `--gpu` habilita el OCR en GPU.
"""
import argparse
import difflib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata
from collections import Counter
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
for _s in ("verificar", "analisis", "comun"):
    sys.path.insert(0, str(REPO / "scripts" / _s))
sys.path.insert(0, str(REPO))
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass

WA = 540            # ancho de análisis (los px se informan en equivalentes a 1080 de ancho)
FPS_C = 30.0        # cuadros por segundo de la curva
KOK = 1080.0 / WA


# ───────────────────────── utilidades ─────────────────────────
def norm(s):
    t = unicodedata.normalize("NFD", (s or "").lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn" and (c.isalnum() or c == " ")).strip()


def toks(s):
    return [w for w in norm(s).split() if w]


def jload(p, d=None):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return d


def r(x, n=2):
    return None if x is None else round(float(x), n)


def hexcolor(bgr):
    b, g, rr = [int(round(float(v))) for v in bgr[:3]]
    return "#%02X%02X%02X" % (rr, g, b)


def ascii_ruta(p, work):
    p = Path(p)
    if re.fullmatch(r"[\x20-\x7e]+", str(p)):
        return p
    work.mkdir(parents=True, exist_ok=True)
    dst = work / ("ref_ascii" + p.suffix)
    if not dst.exists():
        shutil.copy2(p, dst)
    return dst


class Lector:
    """Cuadros de un video por índice (lectura secuencial dentro de una ventana)."""

    def __init__(self, path):
        self.cap = cv2.VideoCapture(str(path))
        self.fps = self.cap.get(cv2.CAP_PROP_FPS) or 30.0
        self.n = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
        self.w = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.h = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        self.f = WA / float(self.w)
        self.WA, self.HA = WA, int(round(self.h * self.f))
        self.dur = self.n / self.fps

    def idx(self, t):
        return int(max(0, min(self.n - 1, round(t * self.fps))))

    def indices(self, t0, t1):
        """Rejilla de FPS_C: lista de (t, índice nativo)."""
        out = []
        t = t0
        while t <= t1 + 1e-6:
            out.append((t, self.idx(t)))
            t += 1.0 / FPS_C
        return out

    def leer(self, indices, completo=False):
        """-> {idx: cuadro BGR (a WA de ancho, o nativo si completo)}."""
        need = sorted(set(indices))
        out = {}
        if not need:
            return out
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, need[0])
        cur = need[0]
        for tgt in need:
            while cur < tgt:
                if not self.cap.grab():
                    return out
                cur += 1
            ok, fr = self.cap.read()
            cur += 1
            if not ok:
                break
            if not completo:
                fr = cv2.resize(fr, (self.WA, self.HA), interpolation=cv2.INTER_AREA)
            out[tgt] = fr
        return out


# ───────────────────────── eventos de texto ─────────────────────────
def eventos_de(lineas, dur, paso, tev):
    bl = tev.a_bloques(lineas)
    trs = tev.a_tracks(bl, paso)
    ev = []
    for tr in trs:
        if not tev.texto_valido(tr["texto"]):
            continue
        t0o = tr["t0"] + paso / 2           # 1.ª muestra donde se vio
        t1o = tr["t1"] - paso / 2           # última muestra donde se vio
        ev.append({"texto": tr["texto"], "t_vista0": round(t0o, 3), "t_vista1": round(t1o, 3), "n_obs": tr["n"],
                   "box": [round(tr["x0"], 4), round(tr["y0"], 4), round(tr["x1"], 4), round(tr["y1"], 4)],
                   "lineas": tr["lineas"], "con": round(tr["con"], 1), "h_norm": round(tr["h"], 4)})
    ev.sort(key=lambda e: e["t_vista0"])
    for i, e in enumerate(ev):
        e["id"] = i
    return ev


def rec_px(box, lec, mx=0.0, my=0.0):
    x0, y0, x1, y1 = box
    w, h = (x1 - x0), (y1 - y0)
    a = int(max(0, (x0 - mx * w) * lec.WA))
    b = int(min(lec.WA, (x1 + mx * w) * lec.WA))
    c = int(max(0, (y0 - my * h) * lec.HA))
    d = int(min(lec.HA, (y1 + my * h) * lec.HA))
    return a, b, c, d


# ───────────────────────── curva de apertura ─────────────────────────
EASES = {
    "lineal": lambda u: u,
    "out_quad": lambda u: 1 - (1 - u) ** 2,
    "out_cubic": lambda u: 1 - (1 - u) ** 3,
    "in_quad": lambda u: u ** 2,
    "in_cubic": lambda u: u ** 3,
    "in_out_cubic": lambda u: np.where(u < 0.5, 4 * u ** 3, 1 - (-2 * u + 2) ** 3 / 2),
    "back_out": lambda u: 1 + 2.70158 * (u - 1) ** 3 + 1.70158 * (u - 1) ** 2,
}


def ajustar_easing(u, p):
    u, p = np.asarray(u, float), np.asarray(p, float)
    if len(u) < 4:
        return {"easing": "n/a (≤3 muestras)", "rmse": None}
    res = sorted(((float(np.sqrt(np.mean((p - np.asarray(f(u), float)) ** 2))), n) for n, f in EASES.items()))
    return {"easing": res[0][1], "rmse": r(res[0][0], 3), "segundo": res[1][1], "rmse2": r(res[1][0], 3)}


def medir_transicion(frames, tt, box_px, entrada=True):
    """frames: cuadros BGR (WA) en orden de 'antes (sin texto)' → 'después (texto asentado)'. tt: tiempos. box_px: a,b,c,d del texto
    (WA px). -> dict con la curva por cuadro y la clasificación."""
    a, b, c, d = box_px
    bw, bh = b - a, d - c
    if len(frames) < 4 or bw < 6 or bh < 4:
        return {"medible": False, "motivo": "ventana corta"}
    my, mx = int(0.9 * bh + 40), int(0.18 * bw + 30)
    H, W = frames[0].shape[:2]
    y0, y1, x0, x1 = max(0, c - my), min(H, d + my), max(0, a - mx), min(W, b + mx)
    F = [f[y0:y1, x0:x1].astype(np.float32) for f in frames]
    pre, fin = F[0], F[-1]
    dlt = fin - pre
    mad = np.abs(dlt).max(axis=2)
    inbox = np.zeros(mad.shape, bool)
    inbox[max(0, c - 6 - y0):d + 6 - y0, max(0, a - 6 - x0):b + 6 - x0] = True
    M0 = (mad > 35) & inbox
    M0 = cv2.dilate(M0.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & inbox
    if M0.sum() < 25:
        return {"medible": False, "motivo": "sin diferencia entre antes y después (ya estaba el texto o no cambia)"}
    den = float((dlt[M0] ** 2).sum())
    alpha = [float(((f - pre)[M0] * dlt[M0]).sum() / den) for f in F]
    # color de la letra: lo que se aclara (u oscurece) respecto del fondo previo, mitad más extrema
    lum_f, lum_p = fin.mean(axis=2), pre.mean(axis=2)
    dl = (lum_f - lum_p)[M0]
    px = fin[M0]
    claro = (dl > 0).sum() >= (dl < 0).sum()
    if claro:
        sel = dl > 0
        lf = lum_f[M0]
        sel &= lf >= np.percentile(lf[sel], 60) if sel.any() else sel
    else:
        sel = dl < 0
        lf = lum_f[M0]
        sel &= lf <= np.percentile(lf[sel], 40) if sel.any() else sel
    color = np.median(px[sel], axis=0) if sel.any() else np.median(px, axis=0)

    def geom(f):
        dist = np.sqrt(((f - color) ** 2).sum(axis=2))
        m = (dist < 70) & (np.abs(f - pre).max(axis=2) > 30)
        m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)).astype(bool)
        n = int(m.sum())
        if n < 12:
            return None, n
        ys, xs = np.nonzero(m)
        bx = (np.percentile(xs, 1.5), np.percentile(ys, 1.5), np.percentile(xs, 98.5), np.percentile(ys, 98.5))
        return bx, n

    G = [geom(f) for f in F]
    gf, nf = G[-1]
    if gf is None:
        return {"medible": False, "motivo": "no se aísla la letra (color)"}
    wf, hf = max(1.0, gf[2] - gf[0]), max(1.0, gf[3] - gf[1])
    cxf, cyf = (gf[0] + gf[2]) / 2, (gf[1] + gf[3]) / 2
    ser = []
    for k, (gk, nk) in enumerate(G):
        al = alpha[k]
        if gk is not None and nk >= 0.12 * nf:
            w_, h_ = max(1.0, gk[2] - gk[0]), max(1.0, gk[3] - gk[1])
            # escala = sólo el ALTO (el ancho crece cuando el texto va sumando palabras); dx = el menor corrimiento entre borde izq,
            # centro y borde der (un deslizamiento mueve los tres; sumar palabras mueve a lo sumo dos)
            s = float(h_ / hf)
            d3 = [((gk[0] + gk[2]) / 2 - cxf), gk[0] - gf[0], gk[2] - gf[2]]
            dx, dy = min(d3, key=abs) * KOK, ((gk[1] + gk[3]) / 2 - cyf) * KOK
            ancho_rel = float(w_ / wf)
        else:
            s = dx = dy = ancho_rel = None
        ser.append({"k": k, "t": r(tt[k], 3), "alpha": r(al, 3), "s": r(s, 3), "dx": r(dx, 1), "dy": r(dy, 1), "w": r(ancho_rel, 3)})
    k_ini = next((k for k, v in enumerate(alpha) if v >= 0.15), None)
    if k_ini is None:
        return {"medible": False, "motivo": "el texto no llega a verse en la ventana"}
    if k_ini == 0:
        return {"medible": False, "motivo": "ya visible en el primer cuadro de la ventana", "serie": ser[:12]}

    def asentado(k):
        v = ser[k]
        if alpha[k] < 0.93:
            return False
        if v["s"] is not None and (abs(v["s"] - 1) > 0.04 or abs(v["dy"]) > 3 or abs(v["dx"]) > 3):
            return False
        return True
    k_fin = None
    for k in range(k_ini, len(F)):
        if all(asentado(j) for j in range(k, len(F))):
            k_fin = k
            break
    asent = k_fin is not None
    if k_fin is None:
        k_fin = len(F) - 1
    dur = k_fin - k_ini
    # geometría disponible desde que hay opacidad suficiente
    geo = [v for v in ser[k_ini:k_fin + 1] if v["s"] is not None]
    g0 = geo[0] if geo else None
    s0 = g0["s"] if g0 else None
    s_max = max([v["s"] for v in geo], default=None)
    s_min = min([v["s"] for v in geo], default=None)
    dy0, dx0 = (g0["dy"], g0["dx"]) if g0 else (0.0, 0.0)
    a_ini = alpha[k_ini]
    salto = alpha[k_ini] - alpha[k_ini - 1]
    flags = []
    fade = (a_ini < 0.65) and dur >= 2
    if fade:
        flags.append("fundido")
    if g0 and max(abs(dy0), abs(dx0)) > 14:
        if abs(dy0) >= abs(dx0):
            flags.append("sube" if dy0 > 0 else "baja")        # dy>0: arranca MÁS ABAJO → sube hasta su sitio
        else:
            flags.append("entra_der" if dx0 > 0 else "entra_izq")
    escala = bool(g0 and s_min is not None and (s_min < 0.9 or (s_max or 1) > 1.05))
    if escala:
        flags.append("pop" if (s_max or 1) > 1.05 else "escala")
    w0 = g0["w"] if g0 else None
    palabras_acum = bool(w0 is not None and w0 < 0.85 and not escala)
    if palabras_acum:
        flags.append("suma_palabras")
    tipo = "+".join(flags) if flags else ("corte" if dur <= 2 else "fundido_corto")
    if not entrada:
        for a_, b_ in (("sube", "sale_abajo"), ("baja", "sale_arriba"), ("entra_der", "sale_der"), ("entra_izq", "sale_izq"),
                       ("suma_palabras", "pierde_palabras")):
            tipo = tipo.replace(a_, b_)
    # ¿el texto previo estaba en el mismo lugar? (chunk que REEMPLAZA a otro: la opacidad mide el cambio de un texto por otro)
    dist0 = np.sqrt(((pre - color) ** 2).sum(axis=2))
    reemplaza = bool(((dist0 < 70) & inbox).sum() >= 0.5 * nf)
    # canal principal para el easing
    prim = None
    u_all = None
    if any(f in ("sube", "baja", "entra_der", "entra_izq") for f in flags):
        eje = "dy" if any(f in ("sube", "baja") for f in flags) else "dx"
        base = abs(g0[eje])
        pts = [(v["k"], 1 - abs(v[eje]) / base) for v in geo if v[eje] is not None and base > 0]
        prim = ("posicion", pts)
    elif escala:
        s_start = s0
        den_s = (1 - s_start) if abs(1 - s_start) > 0.03 else None
        if den_s:
            prim = ("escala", [(v["k"], (v["s"] - s_start) / den_s) for v in geo])
    if prim is None and (fade or dur >= 2):
        prim = ("opacidad", [(k, min(1.2, max(0.0, alpha[k]))) for k in range(k_ini - 1, k_fin + 1)])
    ease = {"easing": "n/a (corte)", "rmse": None}
    if prim:
        k_ref0 = k_ini - 1
        span = max(1, k_fin - k_ref0)
        pts = [((k - k_ref0) / span, p) for k, p in prim[1]]
        pts = [(u, p) for u, p in pts if 0 <= u <= 1.0001]
        if len(pts) >= 4:
            ease = ajustar_easing([u for u, _ in pts], [p for _, p in pts])
        else:
            ease = {"easing": "n/a (≤3 cuadros)", "rmse": None}
        ease["canal"] = prim[0]
    return {"medible": True, "tipo": tipo, "reemplaza_texto_previo": reemplaza, "ancho_rel_inicial": w0, "t_inicio": r(tt[k_ini], 3), "t_asentado": r(tt[k_fin], 3), "dur_cuadros": dur,
            "asentado": asent, "alpha_primer_cuadro": r(a_ini, 2), "salto_alpha": r(salto, 2),
            "escala_inicial": r(s0, 3), "escala_max": r(s_max, 3), "escala_min": r(s_min, 3),
            "dx0_px": r(dx0, 1), "dy0_px": r(dy0, 1), "color_letra": hexcolor(color),
            "serie": ser[max(0, k_ini - 1):min(len(ser), k_fin + 3)], **ease}


def ventana_transicion(lec, t_a, t_b, box, entrada=True):
    """Decodifica t_a..t_b a 30 fps y mide la transición. Entrada: t_a=sin texto → t_b=con texto. Salida: se invierte el orden."""
    rej = lec.indices(max(0.0, t_a), min(lec.dur - 1e-3, t_b))
    fr = lec.leer([i for _, i in rej])
    seq = [(t, fr[i]) for t, i in rej if i in fr]
    if len(seq) < 4:
        return {"medible": False, "motivo": "pocos cuadros"}, None
    if not entrada:
        seq = seq[::-1]
    tt = [t for t, _ in seq]
    frames = [f for _, f in seq]
    res = medir_transicion(frames, tt, rec_px(box, lec), entrada)
    if not entrada and res.get("medible"):
        # secuencia invertida: t_asentado = cuándo EMPIEZA a salir, t_inicio = cuándo ya no se ve
        res["t_empieza_a_salir"], res["t_termina_de_salir"] = res["t_asentado"], res["t_inicio"]
    res["fps_nativo"] = r(lec.fps, 2)
    return res, frames[-1] if entrada else frames[0]


def gruesa(video, fps, t_ini, t_rel, box, EV):
    """Contraste con eventos_video.apertura_elemento sobre una ventana chica."""
    try:
        t_fin = t_ini + 2.4
        p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t_ini:.3f}", "-t", f"{t_fin - t_ini:.3f}", "-i", str(video), "-an", "-vf",
                            f"fps={fps},scale={EV.W}:{EV.H}:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True)
        x = np.frombuffer(p.stdout, np.uint8)
        n = len(x) // (EV.W * EV.H)
        if n < 12:
            return None
        u8 = x[:n * EV.W * EV.H].reshape(n, EV.H, EV.W)
        m = 0.03
        caja = (max(0, box[0] - m), max(0, box[1] - m), min(1, box[2] + m), min(1, box[3] + m))
        ap = EV.apertura_elemento(u8, fps, t_rel, True, dur_ventana=0.8, caja=caja)
        return {"tipo": ap.get("tipo"), "transicion": ap.get("transicion"), "duracion_s": ap.get("duracion_s"), "motivo": ap.get("motivo")}
    except Exception as e:  # noqa: BLE001
        return {"error": str(e)[:120]}


# ───────────────────────── espacio: cabeza y cuello ─────────────────────────
def cargar_yunet():
    try:
        from texto_vs_cara_final import MODELO
    except Exception:  # noqa: BLE001
        MODELO = REPO / "modelos" / "face_detection_yunet_2023mar.onnx"
    if not Path(MODELO).exists():
        return None
    return str(MODELO)


def espacio(frame, box, ev, yun_path, lec):
    H, W = frame.shape[:2]
    x0, y0, x1, y1 = box
    px = [x0 * W * KOK, y0 * H * KOK, x1 * W * KOK, y1 * H * KOK]
    out = {"caja_px1080": [round(v) for v in px], "centro_y_pct": r((y0 + y1) / 2 * 100, 1), "ancho_pct": r((x1 - x0) * 100, 1),
           "alto_caja_px": round(px[3] - px[1]), "lineas": ev["lineas"],
           "alto_letra_px": round((px[3] - px[1]) / max(1, ev["lineas"])),
           "margen_izq_px": round(px[0]), "margen_der_px": round(W * KOK - px[2]),
           "margen_sup_px": round(px[1]), "margen_inf_px": round(H * KOK - px[3])}
    if not yun_path:
        out["relacion"] = "sin_detector"
        return out
    det = cv2.FaceDetectorYN.create(yun_path, "", (W, H), 0.7, 0.3, 5000)
    _, caras = det.detect(frame)
    cs = []
    for c in (caras if caras is not None else []):
        cx, cy, cw, ch = [float(v) for v in c[:4]]
        if cw >= 0.06 * W and cw <= 0.5 * W:
            cs.append((cw * ch, cx, cy, cw, ch))
    out["caras"] = len(cs)
    if not cs:
        out["relacion"] = "sin_cara"
        return out
    _, cx, cy, cw, ch = max(cs)
    top = cy - 0.10 * ch                      # el pelo arranca ~0,1×alto sobre la caja (criterio de texto_vs_cara_final)
    chin = cy + ch
    cuello_b = chin + 0.30 * ch               # banda del cuello bajo el mentón (0,30×alto; v3 de texto_vs_cara_final)
    hb = [round(cx * KOK), round(top * KOK), round((cx + cw) * KOK), round(chin * KOK)]
    out["cabeza_px1080"] = hb
    out["cuello_hasta_y_px"] = round(cuello_b * KOK)
    bx0, by0, bx1, by1 = px
    hx0, hy0, hx1 = cx * KOK, top * KOK, (cx + cw) * KOK
    hy1, nb = chin * KOK, cuello_b * KOK
    solap_x = min(bx1, hx1 + 0.15 * cw * KOK) - max(bx0, hx0 - 0.15 * cw * KOK)      # cuello algo más ancho que la cara no, pero margen
    if by1 <= hy0:
        rel, gap = "arriba_de_la_cabeza", hy0 - by1
    elif by0 >= nb:
        rel, gap = "bajo_el_cuello", by0 - nb
    elif by0 >= hy1:
        rel, gap = "sobre_el_cuello", 0.0
    elif solap_x > 0:
        rel, gap = "SOBRE_LA_CARA", -min(by1, hy1) + max(by0, hy0)
    else:
        rel, gap = "al_costado_de_la_cara", min(abs(bx1 - hx0), abs(bx0 - hx1))
    out["relacion"] = rel
    out["holgura_px"] = round(gap)
    out["aire_izq_cabeza_px"] = round(hx0)
    out["aire_der_cabeza_px"] = round(W * KOK - hx1)
    out["aire_sup_cabeza_px"] = round(hy0)
    out["aire_inf_cuello_px"] = round(H * KOK - nb)
    out["cara_centro_x_pct"] = r((cx + cw / 2) / W * 100, 1)
    return out


# ───────────────────────── tipografía ─────────────────────────
def tipografia(lec, ev, video, lineas, fin_frame_t, outdir, FT, ses, TR, nombre):
    """Recorte ajustado a resolución NATIVA + medidas. -> dict."""
    i = lec.idx(fin_frame_t)
    A = lec.leer([i], completo=True).get(i)
    if A is None:
        return {"error": "sin cuadro"}
    H, W = A.shape[:2]
    x0, y0, x1, y1 = ev["box"]
    pad = 6
    a, b = max(0, int(x0 * W) - pad), min(W, int(x1 * W) + pad)
    c, d = max(0, int(y0 * H) - pad), min(H, int(y1 * H) + pad)
    crop = A[c:d, a:b].copy()
    rgb = cv2.cvtColor(crop, cv2.COLOR_BGR2RGB)
    res = {"recorte_nativo_px": [int(crop.shape[1]), int(crop.shape[0])]}
    # máscara de la letra y ajuste del recorte a la letra
    if FT is not None:
        m = FT.mascara(rgb)
    else:
        lum = rgb.mean(axis=2)
        m = lum > 200
    if m.sum() >= 20:
        ys, xs = np.nonzero(m)
        ya, yb, xa, xb = max(0, ys.min() - 4), min(crop.shape[0], ys.max() + 5), max(0, xs.min() - 4), min(crop.shape[1], xs.max() + 5)
        crop_t, rgb_t, m_t = crop[ya:yb, xa:xb], rgb[ya:yb, xa:xb], m[ya:yb, xa:xb]
    else:
        crop_t, rgb_t, m_t = crop, rgb, m
    esc = max(1, int(np.ceil(180.0 / max(1, crop_t.shape[0]))))
    gran = cv2.resize(crop_t, None, fx=esc, fy=esc, interpolation=cv2.INTER_CUBIC) if esc > 1 else crop_t
    (outdir / "recortes").mkdir(parents=True, exist_ok=True)
    ruta = outdir / "recortes" / f"{nombre}.png"
    cv2.imwrite(str(ruta), gran)
    res["recorte"] = f"recortes/{nombre}.png"
    res["recorte_ampliacion"] = esc
    if m_t.sum() >= 20:
        col = np.median(rgb_t[m_t], axis=0)
        res["color_letra"] = "#%02X%02X%02X" % tuple(int(v) for v in col)
        g8 = m_t.astype(np.uint8)
        # trazo: media del grosor (2×distancia al borde) contra el alto de la letra
        dt = cv2.distanceTransform(g8, cv2.DIST_L2, 3)
        grosor = float(2 * dt[g8 > 0].mean()) if (g8 > 0).any() else 0.0
        alto_l = (y1 - y0) * H / max(1, ev["lineas"])
        res["trazo_rel_alto_letra"] = r(grosor / max(1.0, alto_l), 3)
        # contorno: anillos de 1..8 px contra el relleno
        lum = cv2.cvtColor(crop_t, cv2.COLOR_BGR2GRAY).astype(np.float32)
        lum_f = float(np.median(lum[m_t]))
        anil = []
        for k in range(1, 9):
            dil = cv2.dilate(g8, np.ones((2 * k + 1,) * 2, np.uint8)).astype(bool)
            prev = cv2.dilate(g8, np.ones((2 * k - 1,) * 2, np.uint8)).astype(bool)
            ring = dil & ~prev
            anil.append(float(np.median(lum[ring])) if ring.any() else lum_f)
        osc = [lum_f - v for v in anil]
        grosor_cont = sum(1 for v in osc if v > 60)
        res["contorno_oscuro_px"] = grosor_cont
        res["contorno_color"] = hexcolor(np.median(crop_t[(cv2.dilate(g8, np.ones((5, 5), np.uint8)).astype(bool)) & ~m_t], axis=0)) \
            if ((cv2.dilate(g8, np.ones((5, 5), np.uint8)).astype(bool)) & ~m_t).any() else None
        # caja de fondo: anillo exterior al texto dentro del recorte con color uniforme y distinto del fondo del cuadro
        borde = np.concatenate([crop_t[:2].reshape(-1, 3), crop_t[-2:].reshape(-1, 3)])
        res["fondo_borde_recorte"] = {"color": hexcolor(np.median(borde, axis=0)), "desvio": r(float(borde.std(axis=0).mean()), 1)}
        res["caja_de_fondo"] = bool(borde.std(axis=0).mean() < 14)
    res["mayusculas"] = bool(re.sub(r"[^A-Za-zÁÉÍÓÚÑ]", "", ev["texto"]).isupper())
    # interlínea (líneas crudas del OCR dentro de la caja en la 1.ª muestra)
    ls = [l for l in lineas if abs(l["t"] - ev["t_vista0"]) < 0.01 and l["x0"] >= ev["box"][0] - 0.02 and l["x1"] <= ev["box"][2] + 0.02
          and l["y0"] >= ev["box"][1] - 0.02 and l["y1"] <= ev["box"][3] + 0.02]
    ls.sort(key=lambda l: l["y0"])
    if len(ls) >= 2:
        hh = np.median([l["y1"] - l["y0"] for l in ls])
        res["interlinea_rel"] = r(np.median([(ls[k + 1]["y0"] - ls[k]["y0"]) / hh for k in range(len(ls) - 1)]), 2)
        res["tamano_renglones"] = [r(l["y1"] - l["y0"], 4) for l in ls]
    # familia (modelo local; CPU)
    if FT is not None and ses is not None:
        try:
            tinta = FT.tinta(rgb_t)
            res["familia_tinta"] = [(n, r(p, 3)) for n, p in FT.clasificar(ses[0], ses[1], tinta, top=3)]
            res["familia_tal_cual"] = [(n, r(p, 3)) for n, p in FT.clasificar(ses[0], ses[1], rgb_t, top=3)]
            res["estilo_letra"] = FT.letra(rgb_t)
        except Exception as e:  # noqa: BLE001
            res["familia_error"] = str(e)[:120]
    # sombra / contraste con la herramienta de la casa
    if TR is not None:
        try:
            Wn, Hn = lec.w, lec.h
            tt = fin_frame_t
            A16 = TR.cuadro(video, tt, Wn, Hn)
            caja = tuple(ev["box"])
            if A16 is not None:
                B, u = TR.limpio(lineas, caja, tt, video, Wn, Hn, A16)
                if B is not None:
                    m_ = TR.medir(A16, B, caja, Wn, Hn)
                    if m_:
                        m_.pop("_tinta", None)
                        res["medida_casa"] = m_
                else:
                    res["medida_casa"] = "no hay cuadro limpio cerca"
        except Exception as e:  # noqa: BLE001
            res["medida_casa_error"] = str(e)[:120]
    return res


# ───────────────────────── resaltado de palabras ─────────────────────────
def resaltado(frame, box, texto):
    H, W = frame.shape[:2]
    a, b = int(box[0] * W), int(box[2] * W)
    c, d = int(box[1] * H), int(box[3] * H)
    cr = frame[c:d, a:b]
    if cr.size == 0:
        return None
    hsv = cv2.cvtColor(cr, cv2.COLOR_BGR2HSV)
    lum = cr.mean(axis=2)
    sat = (hsv[..., 1] > 120) & (hsv[..., 2] > 170)
    claro = (lum > 190) & (hsv[..., 1] < 60)
    n_sat, n_cl = int(sat.sum()), int(claro.sum())
    if n_sat < 12:
        return {"destaca": False}
    if n_cl < 0.25 * n_sat and n_sat > 0.5 * max(1, n_sat + n_cl):
        return {"destaca": False, "nota": "todo el texto coloreado"}
    ys, xs = np.nonzero(sat)
    f0, f1 = xs.min() / max(1, cr.shape[1]), (xs.max() + 1) / max(1, cr.shape[1])
    col = np.median(cr[sat], axis=0)
    tk = texto.split()
    tot = sum(len(w) for w in tk) + max(0, len(tk) - 1)
    pos, hits = 0, []
    for w in tk:
        p0, p1 = pos / tot, (pos + len(w)) / tot
        pos += len(w) + 1
        ov = min(p1, f1) - max(p0, f0)
        if ov > 0.5 * (p1 - p0):
            hits.append(w)
    return {"destaca": bool(hits) and len(hits) < len(tk), "color": hexcolor(col), "palabras": hits, "rango_x": [r(f0, 2), r(f1, 2)],
            "aprox": True}


# ───────────────────────── sincronía ─────────────────────────
def palabras_de(tr):
    if not tr:
        return []
    ws = tr.get("words")
    if ws is None and "segments" in tr:
        ws = [w for s in tr["segments"] for w in s.get("words", [])]
    out = []
    for w in ws or []:
        if w.get("type") not in (None, "word"):
            continue
        t = w.get("text", w.get("word", ""))
        if t is None or "start" not in w:
            continue
        out.append((norm(t), float(w["start"]), float(w["end"]), t))
    return [w for w in out if w[0]]


def alinear(ev_tokens, words, t0, t1):
    ws = [w for w in words if t0 - 2.0 <= w[1] <= t1 + 1.0]
    n = len(ev_tokens)
    if not ws or not n:
        return None
    ref = " ".join(ev_tokens)
    best = None
    for i in range(len(ws)):
        for L in {max(1, n - 1), n, n + 1}:
            win = ws[i:i + L]
            if not win:
                continue
            sc = difflib.SequenceMatcher(None, ref, " ".join(w[0] for w in win)).ratio()
            if best is None or sc > best[0]:
                best = (sc, win)
    if best is None or best[0] < 0.6:
        return None
    sc, win = best
    return {"score": r(sc, 2), "palabras": " ".join(w[3] for w in win), "t_ini": win[0][1], "t_fin": win[-1][2]}


# ───────────────────────── informe ─────────────────────────
def md_tabla(cab, filas):
    s = "| " + " | ".join(cab) + " |\n|" + "|".join("---" for _ in cab) + "|\n"
    for f in filas:
        s += "| " + " | ".join("" if v is None else str(v).replace("|", "/") for v in f) + " |\n"
    return s


def informe(res, out):
    E = res["eventos"]
    L = [f"# Texto de la referencia · {Path(res['video']).name}", "",
         f"- duración {res['dur_s']} s · {res['fps_nativo']} fps nativos · curvas medidas a 30 cuadros/s · {len(E)} eventos de texto "
         f"({res['n_medidos']} con curva de entrada medible)",
         f"- datos reusados del caché: {res['fuentes_datos']}",
         "- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.", ""]
    R = res["resumen"]
    L += ["## Resumen", ""]
    for k, v in R.items():
        L.append(f"- **{k}**: {v}")
    L += ["", "## Eje 1 · Curvas y tipos de apertura / salida", "",
          "tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal",
          "· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · "
          "grueso = `eventos_video.apertura_elemento`", ""]
    fil = []
    for e in E:
        en, sa = e.get("entrada") or {}, e.get("salida") or {}
        fil.append([e["id"], e["texto"][:26], e.get("t_entrada"), en.get("tipo") or en.get("motivo", "—"), en.get("dur_cuadros"),
                    f"{en.get('easing')} ({en.get('rmse')})" if en.get("easing") else "", en.get("alpha_primer_cuadro"), en.get("escala_inicial"),
                    en.get("dy0_px"), en.get("dx0_px"), (e.get("entrada_gruesa") or {}).get("tipo"),
                    sa.get("tipo") or sa.get("motivo", "—"), sa.get("dur_cuadros")])
    L.append(md_tabla(["#", "texto", "t entra", "entrada", "dur", "easing (rmse)", "a0", "s0", "dy0", "dx0", "grueso", "salida", "dur"], fil))
    L += ["", "## Eje 1b · Tempos (texto contra la voz)", ""]
    fil = []
    for e in E:
        sy = e.get("sync") or {}
        fil.append([e["id"], e["texto"][:26], e.get("t_entrada"), e.get("t_salida"), e.get("visible_s"), sy.get("palabras", "—")[:30] if sy else "—",
                    sy.get("entrada_vs_palabra_ms"), sy.get("salida_vs_palabra_ms"), sy.get("cambio_desde_anterior_s")])
    L.append(md_tabla(["#", "texto", "entra", "sale", "visible s", "palabras alineadas", "entra−palabra ms", "sale−palabra ms", "Δ desde el anterior s"], fil))
    if res.get("karaoke"):
        L += ["", "Karaoke palabra a palabra (`kbold_transitions_stats`):", "", "```", *res["karaoke"], "```"]
    L += ["", "## Eje 2 · Uso del espacio", "",
          "px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · "
          "holgura = distancia al borde de cabeza/cuello", ""]
    fil = []
    for e in E:
        s = e.get("espacio") or {}
        fil.append([e["id"], e["texto"][:22], s.get("centro_y_pct"), s.get("ancho_pct"), s.get("alto_letra_px"), s.get("lineas"),
                    s.get("relacion"), s.get("holgura_px"), s.get("aire_izq_cabeza_px"), s.get("aire_der_cabeza_px"), s.get("aire_sup_cabeza_px"),
                    s.get("aire_inf_cuello_px")])
    L.append(md_tabla(["#", "texto", "y % centro", "ancho %", "alto letra px", "renglones", "relación", "holgura px", "aire izq", "aire der",
                       "aire sup", "aire bajo cuello"], fil))
    L += ["", "## Eje 3 · Tipografía (recortes ajustados)", ""]
    for t in res["tipografia"]:
        L.append(f"### #{t['id']} · «{t['texto']}» · t={t['t']}")
        if t.get("recorte"):
            L.append(f"![{t['id']}]({t['recorte']})")
        L.append("")
        for k in ("familia_tinta", "familia_tal_cual", "estilo_letra", "color_letra", "trazo_rel_alto_letra", "contorno_oscuro_px",
                  "contorno_color", "caja_de_fondo", "fondo_borde_recorte", "mayusculas", "interlinea_rel", "tamano_renglones", "medida_casa",
                  "familia_error", "medida_casa_error"):
            if k in t:
                L.append(f"- {k}: `{t[k]}`")
        L.append("")
    L += ["## Eje 4 · Audio y guión", "",
          "lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)", ""]
    fil = []
    for e in E:
        sy = e.get("sync") or {}
        rs = e.get("resaltado") or {}
        fil.append([e["id"], e["texto"][:26], sy.get("score"), e.get("visible_s"), e.get("lectura_min_s"), e.get("lectura_ok"),
                    ", ".join(rs.get("palabras", [])) if rs.get("destaca") else "—", rs.get("color") if rs.get("destaca") else ""])
    L.append(md_tabla(["#", "texto", "score alineación", "visible s", "lectura mín. s", "lectura ok", "destacadas", "color"], fil))
    L += ["", "## Límites", ""] + [f"- {n}" for n in res["notas"]]
    (out / "INFORME-TEXTO-REF.md").write_text("\n".join(L) + "\n", encoding="utf-8")


# ───────────────────────── principal ─────────────────────────
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out")
    ap.add_argument("--transcript")
    ap.add_argument("--offset", type=float, default=0.0, help="segundos que se RESTAN a los tiempos de la transcripción (video recortado)")
    ap.add_argument("--gpu", action="store_true")
    ap.add_argument("--rehacer", action="store_true")
    ap.add_argument("--max-eventos", type=int, default=60)
    ap.add_argument("--n-fuentes", type=int, default=6)
    ap.add_argument("--ocr-fps", type=float, default=2.0)
    ap.add_argument("--karaoke", action="store_true")
    ap.add_argument("--sin-fuente", action="store_true")
    ap.add_argument("--sin-gruesa", action="store_true")
    ap.add_argument("--sin-cache", action="store_true")
    a = ap.parse_args()
    t_ini = time.time()
    if not a.gpu:
        os.environ["OCR_GPU"] = "0"
    video0 = Path(a.video).resolve()
    out = Path(a.out) if a.out else video0.parent / f"{video0.stem}_texto_ref"
    out.mkdir(parents=True, exist_ok=True)
    work = out / "_work"
    work.mkdir(exist_ok=True)
    notas = []

    import ref_cache as RC
    import texto_en_video as tev
    sha = RC.sha(video0)
    cdir = RC.STORE / sha[:16]
    como = "sin caché"
    ent = None
    if not a.sin_cache:
        try:
            sha_b, ent, como_b = RC.buscar(video0)
            if ent is not None:
                cdir = RC.STORE / sha_b[:16]
                como = como_b
        except Exception as e:  # noqa: BLE001
            notas.append(f"ref_cache.buscar falló: {str(e)[:100]}")
    previo = cdir / "_texto_ref" / "texto_ref.json"
    if not a.rehacer and previo.exists() and not (out / "texto_ref.json").exists() and not a.sin_cache:
        shutil.copy2(previo, out / "texto_ref.json")
        sub = cdir / "_texto_ref"
        if (sub / "INFORME-TEXTO-REF.md").exists():
            shutil.copy2(sub / "INFORME-TEXTO-REF.md", out / "INFORME-TEXTO-REF.md")
        if (sub / "recortes").exists():
            shutil.copytree(sub / "recortes", out / "recortes", dirs_exist_ok=True)
        print(f"[ref_cache] {como}: ya analizado → copiado de {sub}")
        return 0
    if not a.rehacer and (out / "texto_ref.json").exists():
        d = jload(out / "texto_ref.json", {})
        if d.get("sha") == sha:
            print(f"[ya analizado] {out / 'texto_ref.json'} (--rehacer para repetir)")
            return 0

    video = ascii_ruta(video0, work)
    lec = Lector(video)
    datos = []
    # ── OCR (2 fps): del caché si hay, si no se corre ──
    ocr_json = None
    stem = (ent or {}).get("stem")
    if ent is not None:
        for p in cdir.rglob("ocr_denso.json"):
            ocr_json = p
            break
    ocr_cache = work / "ocr.json"
    if ocr_json is not None:
        d = jload(ocr_json)
        lineas, dur = d["lineas"], d["dur"]
        datos.append(f"OCR de {ocr_json.relative_to(RC.STORE)}")
    else:
        lineas, dur, seg = tev.ocr_video(str(video), a.ocr_fps, [], str(ocr_cache))
        datos.append(f"OCR propio ({seg:.0f} s, {'GPU' if a.gpu else 'CPU'})")
    ts = sorted({l["t"] for l in lineas})
    paso = float(np.median(np.diff(ts))) if len(ts) > 1 else 1.0 / a.ocr_fps
    # ── transcripción ──
    tr_json = None
    if a.transcript:
        tr_json = Path(a.transcript)
    elif ent is not None:
        for p in cdir.rglob("transcripts/*.json"):
            tr_json = p
            break
    words = [(w[0], w[1] - a.offset, w[2] - a.offset, w[3]) for w in palabras_de(jload(tr_json))] if tr_json else []
    datos.append(f"transcripción {tr_json.name if tr_json else 'NO HAY (pasar --transcript)'}")
    if not words:
        notas.append("Sin transcripción: no hay eje 1b/4 contra la voz (pasar --transcript <json con words[{text,start,end}]>).")

    # ── eventos ──
    ev = eventos_de(lineas, dur, paso, tev)
    if len(ev) > a.max_eventos:
        n_tot = len(ev)
        paso_ev = n_tot / a.max_eventos
        ev = [ev[int(i * paso_ev)] for i in range(a.max_eventos)]
        notas.append(f"se midió una muestra de {a.max_eventos} eventos de {n_tot} (--max-eventos)")
    texto_res = tev.analizar(lineas, dur, [], paso)
    # ── herramientas opcionales ──
    EV = None
    if not a.sin_gruesa:
        try:
            import eventos_video as EV  # noqa: N811
        except Exception as e:  # noqa: BLE001
            notas.append(f"eventos_video no importable ({str(e)[:80]}): sin contraste grueso")
    yun = cargar_yunet()
    if yun is None:
        notas.append("sin modelo YuNet: eje 2 sin relación con la cabeza")
    FT = ses = TR = None
    try:
        import tipografia_referencia as TR  # noqa: N811
    except Exception as e:  # noqa: BLE001
        notas.append(f"tipografia_referencia no importable ({str(e)[:80]})")
    if not a.sin_fuente:
        try:
            import fuente_texto as FT  # noqa: N811
            ses = FT.modelo()
        except Exception as e:  # noqa: BLE001
            notas.append(f"fuente_texto/modelo no disponible ({str(e)[:100]}): familia sin clasificar")
            ses = None
    # ── por evento ──
    prev_t = None
    n_med = 0
    finales = {}
    for e in ev:
        box = e["box"]
        t_a = e["t_vista0"]
        ini = max(0.0, t_a - paso - 0.06)
        fin = max(t_a + 0.12, min(t_a + 0.40, e["t_vista1"] + paso * 0.5 - 0.04 if e["t_vista1"] > t_a else t_a + 0.4))
        fin = min(fin, lec.dur - 1e-3)
        if t_a - paso - 0.06 < 0:
            e["entrada"] = {"medible": False, "motivo": "texto presente desde el inicio del video (no hay 'antes')"}
            e["t_entrada"] = 0.0
            tfin = min(lec.dur - 1e-3, t_a + 0.4)
            i = lec.idx(tfin)
            fr = lec.leer([i]).get(i)
            finales[e["id"]] = (fr, tfin)
        else:
            res, fr = ventana_transicion(lec, ini, fin, box, True)
            e["entrada"] = res
            if res.get("medible") and e["lineas"] >= 2 and (res.get("escala_inicial") or 1) < 0.75:
                res["advertencia"] = "texto de 2+ renglones: la 'escala' puede ser el 2.º renglón que aparece, no un zoom"
            e["t_entrada"] = res.get("t_inicio") if res.get("medible") else round(t_a, 2)
            if fr is None:
                i = lec.idx(fin)
                fr = lec.leer([i]).get(i)
            finales[e["id"]] = (fr, fin)
            if res.get("medible"):
                n_med += 1
        # salida
        t_b = e["t_vista1"]
        if t_b + paso + 0.06 >= lec.dur - 0.05:
            e["salida"] = {"medible": False, "motivo": "fin del video"}
            e["t_salida"] = round(min(lec.dur, t_b + paso / 2), 2)
        else:
            s_a, s_b = max(0.0, t_b - 0.30), t_b + paso + 0.06
            res, _ = ventana_transicion(lec, s_a, s_b, box, False)
            e["salida"] = res
            e["t_salida"] = res.get("t_inicio") if res.get("medible") else round(t_b + paso / 2, 2)
        e["visible_s"] = r((e["t_salida"] or 0) - (e["t_entrada"] or 0), 2)
        letras = sum(c.isalpha() for c in e["texto"])
        e["lectura_min_s"] = r(max(0.5, letras / 20.0), 2)
        e["lectura_ok"] = bool(e["visible_s"] is not None and e["visible_s"] >= e["lectura_min_s"])
        if EV is not None and e["t_entrada"] and e["t_entrada"] > 0.4:
            t0w = max(0.0, e["t_entrada"] - 1.0)
            e["entrada_gruesa"] = gruesa(video, lec.fps, t0w, e["t_entrada"] - t0w, box, EV)
        # espacio + resaltado sobre el cuadro asentado
        fr, tf = finales[e["id"]]
        if fr is not None:
            try:
                e["espacio"] = espacio(fr, box, e, yun, lec)
            except Exception as ex:  # noqa: BLE001
                e["espacio"] = {"error": str(ex)[:100]}
            try:
                e["resaltado"] = resaltado(fr, box, e["texto"])
            except Exception as ex:  # noqa: BLE001
                e["resaltado"] = {"error": str(ex)[:100]}
        # sincronía
        sy = alinear(toks(e["texto"]), words, e["t_vista0"], e["t_vista1"]) if words else None
        if sy:
            sy["entrada_vs_palabra_ms"] = round(((e["t_entrada"] or 0) - sy["t_ini"]) * 1000)
            sy["salida_vs_palabra_ms"] = round(((e["t_salida"] or 0) - sy["t_fin"]) * 1000)
            sy["t_ini"], sy["t_fin"] = r(sy["t_ini"], 3), r(sy["t_fin"], 3)
        e["sync"] = sy or ({"sin_voz": True} if words else None)
        if prev_t is not None and e["t_entrada"] is not None:
            if e["sync"] is not None:
                e["sync"]["cambio_desde_anterior_s"] = r(e["t_entrada"] - prev_t, 2)
            else:
                e["sync"] = {"cambio_desde_anterior_s": r(e["t_entrada"] - prev_t, 2)}
        prev_t = e["t_entrada"]
    # ── tipografía: n eventos repartidos con ≥ 6 letras ──
    cand = [e for e in ev if sum(c.isalpha() for c in e["texto"]) >= 6]
    sel = [cand[k] for k in sorted({int(i * len(cand) / max(1, a.n_fuentes)) for i in range(min(a.n_fuentes, len(cand)))})] if cand else []
    tip = []
    for e in sel:
        fr, tf = finales[e["id"]]
        try:
            tt = tipografia(lec, e, video, lineas, tf, out, FT, ses, TR, f"ev{e['id']:02d}_{tf:.2f}")
        except Exception as ex:  # noqa: BLE001
            tt = {"error": str(ex)[:150]}
        tt.update({"id": e["id"], "texto": e["texto"], "t": r(tf, 2)})
        tip.append(tt)
    # ── karaoke ──
    kar = None
    nw = [len(toks(e["texto"])) for e in ev]
    if words and (a.karaoke or (nw and float(np.median(nw)) <= 3)):
        try:
            import medir_karaoke_ref as MK
            wj = work / "words.json"
            wj.write_text(json.dumps({"words": [{"text": w[3], "start": w[1], "end": w[2]} for w in words]}), encoding="utf-8")
            roi = MK.roi_auto(str(video), [{"text": w[3], "start": w[1], "end": w[2]} for w in words], 25)
            if roi:
                p = subprocess.run([sys.executable, str(REPO / "scripts" / "analisis" / "kbold_transitions_stats.py"), str(video), str(wj),
                                    "--roi", *map(str, roi), "--thr", "25"], capture_output=True, text=True, encoding="utf-8")
                kar = [f"ROI x {roi[0]}-{roi[1]} y {roi[2]}-{roi[3]}"] + [l for l in p.stdout.splitlines() if l.startswith("#")]
            else:
                kar = ["ROI de subtítulos no detectada"]
        except Exception as ex:  # noqa: BLE001
            kar = [f"karaoke falló: {str(ex)[:100]}"]
    # ── resumen ──
    tipos = Counter((e["entrada"].get("tipo") if e["entrada"].get("medible") else "no medible") for e in ev)
    eases = Counter(e["entrada"].get("easing") for e in ev if e["entrada"].get("medible"))
    durs = [e["entrada"]["dur_cuadros"] for e in ev if e["entrada"].get("medible")]
    leads = [e["sync"]["entrada_vs_palabra_ms"] for e in ev if e.get("sync") and "entrada_vs_palabra_ms" in e["sync"]]
    rels = Counter((e.get("espacio") or {}).get("relacion") for e in ev)
    ys = [(e.get("espacio") or {}).get("centro_y_pct") for e in ev if (e.get("espacio") or {}).get("centro_y_pct") is not None]
    fams = Counter()
    for t in tip:
        if t.get("familia_tinta"):
            fams[t["familia_tinta"][0][0]] += 1
    resumen = {
        "tipos de entrada": dict(tipos), "easings": dict(eases),
        "duración de entrada (cuadros)": f"mediana {np.median(durs):.0f} · rango {min(durs)}-{max(durs)}" if durs else "—",
        "entrada − inicio de la palabra (ms)": f"mediana {np.median(leads):.0f} · rango {min(leads)}…{max(leads)}" if leads else "—",
        "relación con la cabeza": dict(rels), "y del centro del texto (%)": f"mediana {np.median(ys):.1f}" if ys else "—",
        "familia (1.ª opción sobre la tinta)": dict(fams) or "—",
        "lectura insuficiente": sum(1 for e in ev if not e["lectura_ok"]),
        "subtítulo (texto_en_video)": {k: texto_res["subtitulo"].get(k) for k in ("hay", "estilo", "mayusculas", "karaoke", "y_centro", "h_letra")},
    }
    notas += ["La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho "
              "el ruido sube: mirar `rmse` y `asentado`.",
              "La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.",
              "La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).",
              "Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).",
              "Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo."]
    res = {"video": str(video0), "sha": sha, "ref_cache": como, "fuentes_datos": "; ".join(datos), "dur_s": r(lec.dur, 2),
           "fps_nativo": r(lec.fps, 2), "n_medidos": n_med, "eventos": ev, "tipografia": tip, "karaoke": kar, "resumen": resumen,
           "subtitulo_texto_en_video": texto_res["subtitulo"], "overlays_texto_en_video": texto_res["overlays"], "notas": notas,
           "seg_total": r(time.time() - t_ini, 1)}
    (out / "texto_ref.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    informe(res, out)
    if not a.sin_cache and ent is not None:
        try:
            dst = cdir / "_texto_ref"
            dst.mkdir(parents=True, exist_ok=True)
            for f in ("texto_ref.json", "INFORME-TEXTO-REF.md"):
                shutil.copy2(out / f, dst / f)
            if (out / "recortes").exists():
                shutil.copytree(out / "recortes", dst / "recortes", dirs_exist_ok=True)
        except Exception as ex:  # noqa: BLE001
            print(f"[caché] no guardó: {ex}")
    shutil.rmtree(work / "ref_ascii.mp4", ignore_errors=True)
    print(f"{video0.name}: {len(ev)} eventos · {n_med} con curva · {time.time() - t_ini:.0f} s · {out / 'INFORME-TEXTO-REF.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
