# -*- coding: utf-8 -*-
"""texto_vs_cara_final.py — GATE sobre el ENTREGABLE: ¿algún texto en pantalla TAPA una cara (cabeza+cuello) o se
SUPERPONE a otro texto (cartel/rótulo encima del subtítulo)? Cuadro a cuadro, en números, sin mirar frames.

    .venv-voz/Scripts/python.exe scripts/verificar/texto_vs_cara_final.py <entregable.mp4> [--base av_nosubs.mp4]
                                                       [--ass master.ass] [--paso 0.2] [--desde s] [--hasta s]
    .venv-voz/Scripts/python.exe scripts/verificar/texto_vs_cara_final.py FOUNDER/FOUNDER-R4-MADRE ad2
    (con `<PROYECTO> adN` resuelve `FINAL CLAUDE/<proy>-adN.mp4`, `<proy>/adN/edit/av_nosubs.mp4` y `edit/master.ass`,
     como bordes_broll). Necesita `.venv-voz` (RapidOCR + cv2 + rembg). ~1-2 min por video de 60 s.

Leandro 07-10: «NO TAPAR CARAS CON TEXTOS EN PANTALLA, NO SUPERPONER TEXTO-SUBTÍTULO». Ningún gate comparaba texto
contra texto en el render y los de caras miran una sola capa (R71-ad2 ~16,6-17,2 s: «DÍA 30» encima del subtítulo kbold).

Cómo mide (cada `--paso` s del ENTREGABLE, cuadro a 540×960, cajas escaladas a 1080×1920):
  · texto: RapidOCR por cuadro → líneas → bloques (`texto_en_video.a_bloques`). Con `--base` (el av_nosubs, sin subs
    ni carteles) se descarta el texto que YA está en la base (etiqueta de un frasco, cartel del b-roll): no es capa.
  · SUBTÍTULO conocido: con `master.ass` se sabe qué texto y dónde (`\\pos`, tamaño, líneas) hay en cada instante; una
    línea de OCR que no corresponde a ese texto es OTRA capa (rótulo, cartel). Cuando dos capas se pisan, el OCR las
    FUNDE en una línea ilegible («LINDIA30.J0»): por eso la caja del subtítulo sale del ASS, no del OCR.
  · caras: `cv2.FaceDetectorYN` (YuNet, `modelos/face_detection_yunet_2023mar.onnx`) + cabeza+cuello con rembg
    (`sub_vs_cabeza_pip.cabeza_cuello`, como `capa_vs_persona.py`) sobre la BASE si se pasa, si no sobre el entregable.
    Cuenta cara/cabeza GRANDE (ancho > 8 % del cuadro) SÓLO si es del que HABLA (regla de la casa: sobre una persona de
    b-roll NO importa). Quién habla en cada instante sale de la COMPOSICIÓN (misma lectura que `bordes_broll.tramos`:
    split.json planos · compose.json inserts · _broll_extra.json tramos):
      full/cutaway → nadie habla, se ignoran todas las caras · split → sólo caras con centro arriba de la costura ·
      esquina (PIP abajo-izq) → sólo caras con centro en la esquina (x<50 %, y>60 %) · fondo/verde centrado → sólo
      caras con centro en el 70 % central · fuera de todo tramo (a-roll) → todas.
    Se descarta cabeza+cuello de rembg con ancho > 85 % del cuadro o alto > 60 % (segmentación mala de plano completo).
    UMBRALES: cara 30 px (`--margen-cara`); CUELLO 10 px (`--margen-cuello`: el borde inferior de la cara×1,15 y el de
    la cabeza+cuello de rembg; un subtítulo apoyado sobre el cuello de la remera es correcto, «abajo del cuello»).
    `--hoja <png>`: hoja de contacto con un cuadro del ENTREGABLE (ancho 270) por choque, rotulado t + tipo + modo.
ROJO (en ≥ `--seguidas` muestras consecutivas, para no marcar ruido de OCR):
  (a) TEXTO SOBRE CARA: una caja de texto a < `--margen-cara` px de una cabeza+cuello grande.
  (b) TEXTO SOBRE TEXTO: dos capas de texto que se solapan o quedan a < `--margen-texto` px.
  (c) SPLIT: cara del que habla cortada/ausente — en cada tramo `split`, YuNet debe ver ≥1 cara con borde superior
      ≥ 10 px del tope y borde inferior < costura en ≥ 50 % de las muestras (v3, 07-10).
  (d) SPLIT DOBLE — la banda de abajo repite su contenido a otro alto (corr > 0,8, franjas de 120 px a 160-260 px).
  v3: el CUELLO sale de la cara (0,7×ancho, 0,30×alto bajo el mentón), rembg sólo da la CABEZA; renglones contiguos de un
  mismo preset = una capa; en `full` no se marca contra la caja ASS estimada.
v4 (07-10): en `verde` una cara cuenta como del que HABLA sólo si en su caja el entregable ≈ la base a-roll puro
(`_compose/av_nosubs_ORIGINAL.mp4` o `av_nosubs_prebroll.mp4` del mismo largo; mediana |ent−base| < `--umbral-aroll` 14 a
54×96); `--cara-max` 0,50 (falsos de YuNet en las luces de la apertura); en `split` las cajas de cara se recortan en
costura−100 (lo de abajo es b-roll).
v6 (28-10) CACHÉ DE CABEZAS (rembg, lo caro) sin falsos: la caja de cabeza de rembg se reusa entre muestras (`--rembg-cada`
5) SÓLO mientras el cuadro sea el mismo. Se recalcula (a) en la 1.ª muestra con texto después de cada BORDE DE COMPOSICIÓN
(`bordes_composicion`: tramos split/verde/full, pips e inserts de compose.json, cambios de toma e `ins` de timeline.json,
zooms.json, desenfoque, prefijo/sufijo) — en paralelo, planificado — y (b) si la muestra no trae rembg propio y la caché
VENCIÓ (`_vencida`: otro modo, una cara del que habla nueva/movida > 15 % o que ya no está —YuNet corre en TODAS las
muestras—, o la luma (gris 108×192) de la zona del que habla o de una cabeza cacheada SIN cara cambió > `--umbral-cache`).
Mientras vale, la cabeza que salió de una cara YuNet SIGUE a esa cara (se recalcula con la cara de la muestra; de rembg sólo
queda la altura del pelo). Antes la caja de la cabeza del split cruzaba al croma/a-roll y marcaba «sub sobre cabeza» (≥ 6
falsos: H39 ad10/ad4, LOTAPA, FAMILIA, H46 ad5, H67-SI 6,4 s). El resumen dice cuántos rembg corrió y por qué
(`--verbose-cache`: cada uno con su motivo). Prefijo/sufijo de `prefijo_sufijo.py` (planos MUDOS) = tramo «full»: nadie habla;
sin base a-roll del mismo largo se usa la del a-roll corrida `prefijo_s` (y se AVISA si no hay ninguna).
VISTO POR EL COORDINADOR (SÓLO él, después de MIRAR el choque; un agente `editor` no lo usa):
    ... texto_vs_cara_final.py <proy> adN --visto 35.6-36.6 "abuela del b-roll, no habla" [--tipo "TEXTO SOBRE TEXTO"]
escribe `<pieza>/edit/_texto_cara_vistos.json` [{t0, t1, tipo, motivo, firma}] (firma = hash de 3 cuadros del ENTREGABLE a
54×96 gris cuantizado). El gate saltea un choque solapado con esa ventana y del mismo tipo SÓLO si la firma coincide; si el
render cambia vuelve a marcar. Cada entrada vista se imprime «VISTO: …».
Sale 1 si hay ROJO. Sin declaraciones (salvo `--visto`).
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time
from difflib import SequenceMatcher
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "comun"))
import tanda_nombre as tn  # noqa: E402  (16-10: H<NN> y R<NN>)
import zonas as Z  # noqa: E402  F1-b (03-11): márgenes y umbrales de cara = los de zonas.py (mismos valores)
DL = Path(__file__).resolve().parents[3]
REPO = Path(__file__).resolve().parents[2]
MODELO = Z.MODELO
W, H = 540, 960            # resolución de trabajo (cajas se escalan ×2 a 1080×1920)
MIN_CONF = Z.CARA_MIN_CONF
sys.stdout.reconfigure(encoding="utf-8")


def duracion(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)],
                       capture_output=True, text=True).stdout.strip()
    return float(r)


def cuadros(video, t0, paso, n):
    """Generador de (t, frame RGB 540×960) cada `paso` s, en UNA pasada (round=up = cuadro exacto, ver leer_video)."""
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-i", str(video), "-vf",
           f"fps={1 / paso:.4f}:round=up,scale={W}:{H}", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    sz = W * H * 3
    for i in range(n):
        raw = p.stdout.read(sz)
        if len(raw) < sz:
            break
        yield t0 + i * paso, np.frombuffer(raw, np.uint8).reshape(H, W, 3)
    p.stdout.close()
    p.wait()


def motor_ocr():
    from rapidocr_onnxruntime import RapidOCR
    try:
        import torch  # noqa: F401  (trae las DLL de CUDA para onnxruntime-gpu; ver texto_en_video.ocr_video)
        return RapidOCR(det_use_cuda=True, cls_use_cuda=True, rec_use_cuda=True)
    except Exception:  # noqa: BLE001
        return RapidOCR()


def lineas_de(motor, fr_rgb, t, banda=None):
    """Líneas de OCR de un cuadro (cajas normalizadas al CUADRO). `banda` = (y0, y1) en px de 540×960: OCR sólo de esa franja."""
    oy = banda[0] if banda else 0
    res, _ = motor(cv2.cvtColor(fr_rgb[banda[0]:banda[1]] if banda else fr_rgb, cv2.COLOR_RGB2BGR))
    out = []
    g = cv2.cvtColor(fr_rgb, cv2.COLOR_RGB2GRAY)
    for box, txt, sc in res or []:
        txt = txt.strip()
        if float(sc) < MIN_CONF or len(txt) < 2:
            continue
        xs, ys = [p[0] for p in box], [p[1] + oy for p in box]
        x0, x1, y0, y1 = min(xs) / W, max(xs) / W, min(ys) / H, max(ys) / H
        reg = g[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)]
        con = float(np.percentile(reg, 90) - np.percentile(reg, 10)) if reg.size else 0.0
        out.append({"t": round(t, 3), "txt": txt, "sc": float(sc), "x0": x0, "y0": y0, "x1": x1, "y1": y1, "con": con})
    return out


def iou(l, m):
    ix = min(l["x1"], m["x1"]) - max(l["x0"], m["x0"])
    iy = min(l["y1"], m["y1"]) - max(l["y0"], m["y0"])
    if ix <= 0 or iy <= 0:
        return 0.0
    inter = ix * iy
    return inter / ((l["x1"] - l["x0"]) * (l["y1"] - l["y0"]) + (m["x1"] - m["x0"]) * (m["y1"] - m["y0"]) - inter)


def caja_px(b):
    """bloque normalizado → (x0,y0,x1,y1) en 1080×1920."""
    return (b["x0"] * 1080, b["y0"] * 1920, b["x1"] * 1080, b["y1"] * 1920)


def holgura(a, b):
    """>0 separación en px (la mayor de las dos ejes); <0 solape."""
    return max(b[1] - a[3], a[1] - b[3], b[0] - a[2], a[0] - b[2])


def _json_de(e, nombre):
    try:
        return json.loads((e / nombre).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return None


def prefijo_sufijo_de(e):
    """(D, E, out_end, out_total) de `timeline.json` si `prefijo_sufijo.py --aplicar` antepuso/pospuso planos mudos; si no, None."""
    tl = _json_de(e, "timeline.json") or {}
    if "prefijo_s" not in tl:
        return None
    try:
        D, E = float(tl.get("prefijo_s") or 0.0), float(tl.get("sufijo_s") or 0.0)
        return D, E, float(tl.get("out_end") or 0.0), float(tl.get("out_total") or 0.0)
    except (TypeError, ValueError):
        return None


def tramos_comp(e):
    """[(t0, t1, modo)] con modo full|split|verde|verde-esq (lectura de bordes_broll.tramos) + costura.
    28-10: el PREFIJO y el SUFIJO de `prefijo_sufijo.py` son planos MUDOS (b-roll, endcard reciclada): nadie habla → «full»
    (antes eran «aroll» y la persona de un sufijo/prefijo —R70-ad5 «hombre sonriendo», R69-ad4 doctor— contaba como el que habla)."""
    try:
        from bordes_broll import tramos
        tr, cost = tramos(e)
    except Exception:  # noqa: BLE001
        return [], 1056
    ps = prefijo_sufijo_de(e)
    if ps:
        D, E, fin, tot = ps
        if D > 0.05:
            tr = list(tr) + [(0.0, D, "full")]
        if E > 0.05 and tot > fin:
            tr = list(tr) + [(fin, tot, "full")]
    return sorted(tr), cost


def bordes_composicion(e, tr):
    """28-10: instantes (s del entregable) donde CAMBIA lo que hay en cuadro — ahí la caja de cabeza de rembg de la muestra
    anterior ya no vale. Bordes de los tramos (split/verde/full, también los planos de un mismo split), pips e inserts de
    compose.json (incluidas las cards), cambios de toma e `ins` de timeline.json, zooms.json, desenfoque y prefijo/sufijo."""
    bs = set()
    for a_, b_, _m in tr:
        bs.update((float(a_), float(b_)))
    c = _json_de(e, "compose.json") or {}
    for x in list(c.get("pips") or []) + list(c.get("inserts") or []):
        for k in ("t0", "t1"):
            try:
                bs.add(float(x[k]))
            except (KeyError, TypeError, ValueError):
                pass
    tl = _json_de(e, "timeline.json") or {}
    for tk in tl.get("takes") or []:
        for k in ("out0", "out1"):
            try:
                bs.add(float(tk[k]))
            except (KeyError, TypeError, ValueError):
                pass
        for x in tk.get("ins") or []:
            try:
                bs.update((float(x[0]), float(x[1])))
            except (IndexError, TypeError, ValueError):
                pass
    for k in ("prefijo_s", "out_end"):
        try:
            if k in tl:
                bs.add(float(tl[k]))
        except (TypeError, ValueError):
            pass
    zj = _json_de(e, "zooms.json")
    for z in (zj if isinstance(zj, list) else []):
        for k in ("t0", "t1"):
            try:
                bs.add(float(z[k]))
            except (KeyError, TypeError, ValueError):
                pass
    dj = _json_de(e, "_desenfoque.json") or {}
    for x in dj.get("tramos") or []:
        try:
            bs.update((float(x[0]), float(x[1])))
        except (IndexError, TypeError, ValueError):
            pass
    return sorted(b for b in bs if b > 0.0)


def modo_en(tr, t):
    for a, b, m in tr:
        if a - 0.05 <= t < b + 0.05:
            return m
    return "aroll"


def del_hablante(modo, cx, cy, costura):
    """¿una cara/cabeza con centro (cx, cy) en 1080×1920 es la del que habla en este modo de cuadro?"""
    if modo == "full":
        return False
    if modo == "split":
        return cy < costura
    if modo == "split-inv":     # 17-10: clip arriba, el que habla ABAJO de la costura
        return cy > costura
    if modo == "verde-esq":
        return cx < 540 and cy > 1152
    if modo == "verde":
        return 162 <= cx <= 918
    return True


BANDA_FS = 1.8         # 16-11: el OCR del sub se corre en la caja ASS ± 1,8×fs (la caja ASS estimada difiere del OCR hasta ±1,5×fs, medido)
UMBRAL_AROLL = 14.0     # mediana |entregable − base a-roll puro| (gris 54×96) bajo la cual una cara es la del que habla
FPS_B = 30
UMBRAL_CACHE = 12.0     # 28-10: mediana |cuadro − cuadro de la caché| (gris 108×192) en una cabeza cacheada → la caché vence
MOV_CARA = 0.15         # 28-10: una cara del que habla movida > 15 % de su tamaño (o de otro tamaño) → la caché vence


def base_pura(e, V):
    """(B, nombre) la base SIN b-roll con el MISMO largo que el entregable (misma lógica que bordes_broll.revisar)."""
    from bordes_broll import leer
    cands = [e / "_compose" / "av_nosubs_ORIGINAL.mp4", e / "av_nosubs_prebroll.mp4"]
    enc_ = e / "av_nosubs_prebroll_enc.mp4"     # (V7 11-10) base con el MISMO encuadre que dejó zoom_tramos.py (si es más nueva que el prebroll)
    if enc_.exists() and cands[1].exists() and enc_.stat().st_mtime >= cands[1].stat().st_mtime:
        cands.insert(0, enc_)
    leidas = []
    for p in cands:
        if p.exists():
            B = leer(p)
            if abs(len(B) - len(V)) <= 2:
                return B, p.name
            leidas.append((p, B))
    # 28-10 (H67-SI cuerpo, 34,8 s): `prefijo_sufijo.py` alarga el entregable con planos mudos; si la base a-roll puro quedó
    # del largo del a-roll (pieza armada antes del arreglo, o sin `--fuentes`), se usa CORRIDA `prefijo_s` cuadros. Fuera del
    # a-roll (prefijo/sufijo = tramo «full», nadie habla) la «base» es el propio entregable.
    ps = prefijo_sufijo_de(e)
    if ps:
        D, E = ps[0], ps[1]
        o, extra = int(round(D * FPS_B)), int(round((D + E) * FPS_B))
        for p, B in leidas:
            if extra > 2 and abs(len(B) + extra - len(V)) <= 2:
                Bx = V.copy()
                n_ = max(0, min(len(B), len(V) - o))
                Bx[o:o + n_] = B[:n_]
                return Bx, f"{p.name} (corrida {D:g} s de prefijo, + {E:g} s de sufijo)"
    return None, None


def es_aroll_puro(V, B, t, caja):
    """¿en `caja` (1080×1920) el entregable ≈ la base a-roll puro? (= la cara es del que habla, no de un b-roll)."""
    f = int(round(t * FPS_B))
    if B is None or f >= min(len(V), len(B)):
        return True
    x0, y0, x1, y1 = [int(round(v / 20)) for v in caja]
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(54, max(x1, x0 + 3)), min(96, max(y1, y0 + 3))
    if x1 <= x0 or y1 <= y0:
        return True
    d = np.abs(V[f, y0:y1, x0:x1] - B[f, y0:y1, x0:x1])
    return float(np.median(d)) < UMBRAL_AROLL


def firma_ventana(V, t0, t1):
    """hash de 3 cuadros del ENTREGABLE (54×96 gris, cuantizado >>5) en t0, medio y t1."""
    import hashlib
    h = hashlib.md5()
    for t in (t0, (t0 + t1) / 2, t1):
        f = min(len(V) - 1, max(0, int(round(t * FPS_B))))
        h.update((V[f].astype(np.int16) >> 5).astype(np.uint8).tobytes())
    return h.hexdigest()[:16]


from hoja_contacto import hoja_contacto  # noqa: E402,F401  (28-10: movida a scripts/comun; la usa también muestra_rojo.py)


def norm(s):
    return "".join(ch for ch in s.upper() if ch.isalnum())


# ---------------------------------------------------------------- subtítulo desde el ASS
def seg_ass(s):
    h, m, sec = s.split(":")
    return int(h) * 3600 + int(m) * 60 + float(sec)


def leer_ass(ruta):
    """Eventos del SUBTÍTULO (capa de texto, no la caja KCaja): [(t0, t1, texto, cx, y_base, fs)]."""
    estilos, ev = {}, []
    for ln in Path(ruta).read_text(encoding="utf-8", errors="ignore").splitlines():
        if ln.startswith("Style:"):
            p = ln[6:].strip().split(",")
            try:
                estilos[p[0]] = (float(p[2]), int(p[21]) if len(p) > 21 else 400)   # fontsize, MarginV
            except (ValueError, IndexError):
                pass
        elif ln.startswith("Dialogue:"):
            # Layer,Start,End,Style,Name,ML,MR,MV,Text (los master.ass de la casa traen 8 campos antes del texto;
            # ojo: el `\pos(x,y)` del texto tiene una coma, por eso maxsplit 8 y no más)
            p = ln[9:].split(",", 8)
            if len(p) < 9 or "Caja" in p[3]:
                continue
            txt = p[8]
            fs0, mv = estilos.get(p[3], (100.0, 400))
            m = re.search(r"\\pos\((-?[\d.]+),(-?[\d.]+)\)", txt)
            if not m:   # 14-11: `\move(x1,y1,x2,y2,…)` (animación «sube» de subs.py) → la posición FINAL, no el MarginV
                m = re.search(r"\\move\(-?[\d.]+,-?[\d.]+,(-?[\d.]+),(-?[\d.]+)", txt)
            cx, yb = (float(m.group(1)), float(m.group(2))) if m else (540.0, 1920 - mv)
            m2 = re.search(r"\\fs(\d+(?:\.\d+)?)", txt)
            fs = float(m2.group(1)) if m2 else fs0
            limpio = re.sub(r"\{[^}]*\}", "", txt).replace("\\N", " ").replace("\\n", " ")
            if limpio.strip():
                ev.append((seg_ass(p[1]), seg_ass(p[2]), limpio.strip(), cx, yb, fs))
    return ev


def caja_sub(ev):
    """Caja estimada (1080×1920) del subtítulo del ASS: anclado abajo-centro en (cx, y_base)."""
    _, _, txt, cx, yb, fs = ev
    nl = 1 if len(txt) < 22 else 2
    ancho = min(1000.0, max(len(l) for l in ([txt] if nl == 1 else [txt[:len(txt) // 2], txt[len(txt) // 2:]])) * fs * 0.62)
    return (cx - ancho / 2, yb - fs * 1.1 * nl, cx + ancho / 2, yb)


def sobrante(linea, texto):
    """caracteres de la línea de OCR que NO están en `texto` (ambos normalizados). 0-2 = ruido de OCR del propio
    subtítulo; ≥ 3 = hay OTRO texto fundido en la línea (el rótulo «DÍA 30» pisando el subtítulo da «LINDIA30.J0»)."""
    a, b = norm(linea), norm(texto)
    m = SequenceMatcher(None, a, b, autojunk=False)
    return len(a) - sum(x.size for x in m.get_matching_blocks())


def es_del_sub(linea, texto, palabras):
    """08-10 (R4-ANG ad3 «single»): el OCR lee el subtítulo + 3 letras de su propio contorno («Vos te BIX», «dia ya BX»)
    → `sobrante` 3 y la línea pasaba a «texto», chocando contra el subtítulo. Es del subtítulo si TODAS sus palabras del
    subtítulo están y lo que sobra son pedazos de ≤ 3 caracteres que no son palabras del guión ni tienen dígitos (un
    rótulo fundido, «DÍA 30», sigue sin pasar)."""
    sub = [sin_acentos(w) for w in texto.split() if sin_acentos(w)]
    toks = [sin_acentos(w) for w in linea.split() if sin_acentos(w)]
    if not sub or not toks:
        return False
    resto = list(toks)
    for w in sub:
        m = next((x for x in resto if SequenceMatcher(None, x, w, autojunk=False).ratio() >= 0.8), None)
        if m is None:
            return False
        resto.remove(m)
    return all(len(x) <= 3 and x not in palabras and not any(c.isdigit() for c in x) for x in resto)


def en_lugar_del_sub(l, sub):
    """14-11 (Ola 1 · ítem 4a): ¿la línea de OCR `l` está DONDE el ASS pone el subtítulo de ese instante? Su centro
    vertical cae en las cajas de los eventos `sub` ± UN renglón (fs × 1,1: la caja es estimada — renglones, zoom del fx).
    Todos los master.ass de la casa anclan abajo-centro (`\\an2` + `\\pos`/`\\move`), así que el alto es confiable."""
    cs = [caja_sub(x) for x in sub]
    if not cs:
        return True
    hz = max(x[5] for x in sub) * 1.1
    yc = (l["y0"] + l["y1"]) / 2 * 1920
    return min(c[1] for c in cs) - hz <= yc <= max(c[3] for c in cs) + hz


def separar_sub(lineas, sub, palabras, sub_palabra=False):
    """(propias, lejos) de las líneas de OCR de UN instante: `propias` = el SUBTÍTULO (eventos `sub` del ASS activos);
    `lejos` = las que DICEN lo mismo que el sub pero están lejos de su caja (`en_lugar_del_sub`): una CARD o PLACA que
    repite la voz (H71-LEAN ad4 «funciona?» 265 px debajo del sub; H72-LEAN ad1 «3x2 / Envío gratis» arriba con el sub en
    y1274). Antes contaban como «subtítulo» y su renglón vecino de la MISMA card «chocaba» con ellas: TEXTO SOBRE TEXTO
    falso que sólo salía con `--visto`. Ahora vuelven al resto (se agrupan con su card). El reconocimiento por LUGAR
    (sub de una palabra que solapa su caja · caja ≥ 90 % adentro) sigue igual. Test: test_texto_sub_propio.py."""
    sub_txt = " ".join(dict.fromkeys(x[2] for x in sub))
    cand = [l for l in lineas if sobrante(l["txt"], sub_txt) <= 2 or es_del_sub(l["txt"], sub_txt, palabras)]
    lejos = [l for l in cand if not en_lugar_del_sub(l, sub)]
    propias = [l for l in cand if l not in lejos]
    cajas_ev = [caja_sub(x) for x in sub]
    if sub_palabra:
        propias += [l for l in lineas if l not in propias and l not in lejos and not any(c.isdigit() for c in l["txt"])
                    and any(holgura(caja_px(l), c) < 0 for c in cajas_ev)]

    # 15-10 (H35 ad2, «sou anb» = «que nos» rotado 180°): una caja de OCR que cae ≥ 90 % DENTRO de la caja de un
    # subtítulo activo en ese instante es el propio sub mal leído, aunque el texto no coincida (sin dígitos)
    def _dentro(l, c):
        b = caja_px(l)
        w = max(0.0, min(b[2], c[2]) - max(b[0], c[0]))
        h = max(0.0, min(b[3], c[3]) - max(b[1], c[1]))
        area = max(1.0, (b[2] - b[0]) * (b[3] - b[1]))
        return w * h >= 0.9 * area
    propias += [l for l in lineas if l not in propias and l not in lejos and not any(c.isdigit() for c in l["txt"])
                and any(_dentro(l, c) for c in cajas_ev)]
    return propias, lejos


def sub_encima_de(e):
    """¿el video MEDIDO tiene el sub ENCIMA del cartel? (01-11 15:1x: es el DEFAULT del motor, pero una pieza entregada antes
    conserva el orden viejo) → el orden EN DISCO de `scripts/componer/sub_encima_cartel.py` (`orden_en_disco`: marca
    `edit/_sub_encima_marca.json`), o `"sub_encima_cartel": true` explícito (ventana de `parche_ventana` sobre una vieja)."""
    import json
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "componer"))
    import sub_encima_cartel as _SEC
    try:
        todo = json.loads((e.parent.parent / "_edicion.json").read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        todo = {}
    cfg_p = {**(todo.get("_default", {}) or {}), **(todo.get(e.parent.name, {}) or {})}
    return _SEC.orden_en_disco(e) == _SEC.NUEVO or _SEC.explicito(cfg_p) is True


def ventanas_cartel(e):
    """[(desde, hasta, y, tol, flex, sc)] de los carteles del hook de la pieza (`<proy>/_edicion.json` → `<adN>` →
    `cartel_opts` o `cartel` en lista con `opts`). y = `--y` (tope del cartel en 1920) o None.
    01-11 (H66 R4 ad2, `--lado abajo` sin `--y`, sub ENCIMA del cartel): `sc` = el rectángulo y los renglones del cartel
    según el sidecar que escribió `texto_pantalla.py` (`edit/final_txt.json`; en lista, `final_txt_<i+1>.json` y el
    último `final_txt.json`), o None. Se usa cuando (1) no hay `--y` y el cartel está por DEBAJO de y=480 — ahí la regla
    vieja «arranca en los 480 px de arriba» no lo encontraba y sus renglones caían como «subtítulo»/«texto» (falso TEXTO
    SOBRE TEXTO entre los dos renglones del propio cartel) — o (2) la pieza lleva `sub_encima_cartel` (el sub se ve
    sobre la caja: «arranca cerca de `--y`» tomaba el SUB como 1.er renglón del cartel). Sin eso: igual que antes."""
    import json
    out = []
    try:
        ed = json.loads((e.parent.parent / "_edicion.json").read_text(encoding="utf-8")).get(e.parent.name, {})
    except Exception:  # noqa: BLE001
        return out
    encima = sub_encima_de(e)

    def leer_sidecar(nombre, d, h):
        try:
            sc = json.loads((e / nombre).read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            return None
        ys, alto = sc.get("y"), sc.get("alto")
        if not isinstance(ys, (int, float)) or not isinstance(alto, (int, float)):
            return None
        # sidecar viejo de OTRO cartel: si trae ventana y no coincide con la de las opts, no se usa
        for k, v in (("desde", d), ("hasta", h)):
            if isinstance(sc.get(k), (int, float)) and v is not None and abs(sc[k] - v) > 0.05:
                return None
        ren = [r for r in (sc.get("renglones_texto") or str(sc.get("texto") or "").split("\n")) if norm(str(r))]
        return {"y0": float(ys), "y1": float(ys) + float(alto), "renglones": [str(r) for r in ren]} if ren else None

    def uno(o, nombre_sc):
        o = str(o or "")
        d = re.search(r"--desde\s+([\d.]+)", o)
        h = re.search(r"--hasta\s+([\d.]+)", o)
        y = re.search(r"--y\s+(\d+)", o)
        # (15-10, renglones V1) estilo `renglon`: entra/sale CUADRO-EXACTO (tolerancia 0,05 s, no ±0,3) y sus dos renglones
        # (letra 0,6×) son UNA capa «cartel» aunque la altura de línea no sea 0,7-1,4× (4.º elemento = tol, 5.º = flexible)
        rg = "--estilo renglon" in o
        yv = int(y.group(1)) if y else None
        sc = None
        if encima:   # 01-11: SÓLO con `sub_encima_cartel` (el resto de las piezas, sin cambios; caso (1) = pendiente)
            sc = leer_sidecar(nombre_sc, float(d.group(1)) if d else None, float(h.group(1)) if h else None)
        out.append((float(d.group(1)) if d else 0.0, float(h.group(1)) if h else 3.0, yv,
                    0.05 if rg else 0.3, rg, sc))
    cv = ed.get("cartel")
    if isinstance(cv, list):
        for i, it in enumerate(cv):
            if isinstance(it, dict):
                uno(it.get("opts"), "final_txt.json" if i == len(cv) - 1 else f"final_txt_{i + 1}.json")
    elif cv:
        uno(ed.get("cartel_opts"), "final_txt.json")
    return out


def sacar_cartel(lineas, t, vent):
    """(cartel|None, resto). Dentro de la ventana de un cartel (±0,3 s de fundido), las líneas de OCR que arrancan cerca
    de su `--y` y las encadenadas debajo (hueco ≤ 70 px, mismo centro ±200 px) son UNA capa «cartel» — nunca el
    «subtítulo» aunque su texto coincida con lo que dice la voz (MADRE ad4 0,6-1,8: 3.er renglón = «de la madre»).
    01-11: con el sidecar del cartel (`sc`, ver `ventanas_cartel`), sus renglones son las líneas cuyo centro cae DENTRO
    del rectángulo del cartel y cuyo texto se parece (≥ 0,6) a uno de sus renglones (o a todos juntos); lo demás que
    caiga ahí (el sub ENCIMA de la caja) sigue siendo otra capa. Si el OCR no lee ninguno, regla vieja."""
    for d, h, y, tol, flex, sc in vent:
        if not (d - tol <= t <= h + tol):
            continue
        ls = sorted(lineas, key=lambda l: l["y0"])
        if sc is not None:
            refs = [norm(r) for r in sc["renglones"]] + ["".join(norm(r) for r in sc["renglones"])]

            def _parece(tx):
                # parecido Y largo comparable: el sub «los» NO es el renglón «A LOS 60» (ratio 0,67 pero 3 de 6 letras)
                a_ = norm(tx)
                return any(len(a_) >= 0.6 * len(r) and SequenceMatcher(None, a_, r, autojunk=False).ratio() >= 0.6
                           for r in refs)
            cad = [l for l in ls if sc["y0"] - 10 <= (l["y0"] + l["y1"]) / 2 * 1920 <= sc["y1"] + 10
                   and _parece(l["txt"])][:5]
            if cad:
                caja = (min(l["x0"] for l in cad) * 1080, min(l["y0"] for l in cad) * 1920,
                        max(l["x1"] for l in cad) * 1080, max(l["y1"] for l in cad) * 1920)
                return ("cartel", " ".join(l["txt"] for l in cad), caja), [l for l in lineas if l not in cad]
            if y is None:
                y = int(sc["y0"])    # el OCR no leyó sus renglones: la regla vieja, anclada al tope real del cartel
        ini = [l for l in ls if ((y - 50 <= l["y0"] * 1920 <= y + 140) if y is not None else l["y0"] * 1920 <= 480)]
        if not ini:
            continue
        cad = [ini[0]]
        for l in ls:
            if l in cad or l["y0"] < cad[-1]["y0"]:
                continue
            u = cad[-1]
            hr = (l["y1"] - l["y0"]) / max(1e-6, ini[0]["y1"] - ini[0]["y0"])
            if (0.4 <= hr <= 2.5 if flex else 0.7 <= hr <= 1.4) and (l["y0"] - u["y1"]) * 1920 <= 70 and abs((l["x0"] + l["x1"]) / 2 - (u["x0"] + u["x1"]) / 2) * 1080 <= 200 and len(cad) < 5:
                cad.append(l)
        caja = (min(l["x0"] for l in cad) * 1080, min(l["y0"] for l in cad) * 1920,
                max(l["x1"] for l in cad) * 1080, max(l["y1"] for l in cad) * 1920)
        return ("cartel", " ".join(l["txt"] for l in cad), caja), [l for l in lineas if l not in cad]
    return None, lineas


def mismo_texto_base(l, m):
    """¿la línea de OCR `l` del entregable es la MISMA que la `m` de la base (texto de la imagen del b-roll)?
    iou > 0,3, o mismo lugar (±20 px a 1080) y texto parecido (≥ 0,6)."""
    if iou(l, m) > 0.3:
        return True
    cerca = all(abs(l[k] - m[k]) * (1080 if k[0] == "x" else 1920) <= 20 for k in ("x0", "x1", "y0", "y1"))
    return cerca and SequenceMatcher(None, norm(l["txt"]), norm(m["txt"]), autojunk=False).ratio() >= 0.6


def sin_acentos(s):
    import unicodedata
    return norm("".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn"))


def en_base(fr, fb, l, umbral=25.0):
    """¿en la caja de la línea OCR `l` el entregable `fr` ≈ la base `fb` (RGB 540×960)? p90 de |diferencia| en gris."""
    x0, x1 = max(0, int(l["x0"] * W) - 2), min(W, int(l["x1"] * W) + 3)
    y0, y1 = max(0, int(l["y0"] * H) - 2), min(H, int(l["y1"] * H) + 3)
    if x1 - x0 < 4 or y1 - y0 < 4:
        return False
    d = np.abs(cv2.cvtColor(fr[y0:y1, x0:x1], cv2.COLOR_RGB2GRAY).astype(np.int16)
               - cv2.cvtColor(fb[y0:y1, x0:x1], cv2.COLOR_RGB2GRAY).astype(np.int16))
    return float(np.percentile(d, 90)) < umbral


def basura_ocr(prep, palabras):
    """Quita de `prep` [(t, lineas)] las líneas de ≤ 4 letras que no son una palabra del guión y no aparecen (mismo lugar
    o mismo texto) en la muestra anterior ni en la siguiente: ruido de OCR (MADRE ad1 12,8-13,2 «anb» sobre la costura)."""
    def igual(l, m):
        return norm(l["txt"]) == norm(m["txt"]) and iou(l, m) > 0.2

    def corrida(i, l):
        """muestras seguidas (contando la i) con la misma línea en el mismo lugar."""
        n_ = 1
        for paso in (-1, 1):
            j = i + paso
            while 0 <= j < len(prep) and any(igual(l, m) for m in prep[j][1]):
                n_ += 1
                j += paso
        return n_
    out = []
    for i, (t, ls) in enumerate(prep):
        # «Acá» que el OCR lee «Aca» (o un prefijo de palabra del guión: el sub revelándose) es del guión; «anb» no
        keep = [l for l in ls if len(norm(l["txt"])) > 4 or corrida(i, l) >= 3
                or any(w.startswith(sin_acentos(l["txt"])) for w in palabras)]
        out.append((t, keep))
    return out


def tope_pelo(mask, ancho_cara, y_hb):
    """Borde superior del PELO (1080×1920): primera fila de la máscara rembg con ancho ≥ 0,45 × el de la cara, así
    un saliente fino (cámara de pared pegada a la persona) no sube la «cabeza» (SUSC ad3 0,2-1,0 s)."""
    anchos = mask.sum(1)
    ys = np.where(anchos >= 0.45 * ancho_cara)[0]
    return float(ys[0]) * 2 if len(ys) else y_hb


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("args", nargs="+", help="<entregable.mp4>  |  <PROYECTO> adN")
    ap.add_argument("--base", default=None)
    ap.add_argument("--ass", default=None)
    ap.add_argument("--paso", type=float, default=0.2)
    ap.add_argument("--desde", type=float, default=0.0)
    ap.add_argument("--hasta", type=float, default=None)
    ap.add_argument("--margen-cara", type=int, default=Z.MARGEN_CARA)
    ap.add_argument("--margen-texto", type=int, default=Z.MARGEN_TEXTO)
    ap.add_argument("--seguidas", type=int, default=2, help="muestras consecutivas para ROJO")
    ap.add_argument("--cara-min", type=float, default=Z.CARA_MIN_ANCHO, help="ancho mínimo de una cara «grande» (fracción)")
    ap.add_argument("--alto-min", type=int, default=Z.ALTO_MIN_TEXTO, help="alto mínimo de letra (px de 1920) para contar como capa")
    ap.add_argument("--rembg-cada", type=int, default=5, help="rembg cada N muestras con texto (caro); en medio se reusa "
                    "SÓLO si el cuadro no cambió (28-10: borde de composición o caché vencida → se recalcula)")
    ap.add_argument("--umbral-cache", type=float, default=UMBRAL_CACHE, help="mediana |cuadro − cuadro de la caché| (gris "
                    "108×192) en la zona del que habla o en una cabeza cacheada sin cara sobre la cual la caché de rembg VENCE")
    ap.add_argument("--verbose-cache", action="store_true", help="imprime cada rembg fuera del «cada N» (borde o caché "
                    "vencida) y su motivo")
    ap.add_argument("--margen-cuello", type=int, default=Z.MARGEN_CUELLO, help="px al CUELLO (cara×1,15 y cabeza+cuello rembg)")
    ap.add_argument("--sin-split", action="store_true", help="no correr el control de split (cara entera / split doble)")
    ap.add_argument("--doble-corr", type=float, default=0.8, help="correlación mínima para «SPLIT DOBLE»")
    ap.add_argument("--cuello-alto", type=float, default=0.0, help="alto del cuello bajo la caja YuNet, × alto de cara "
                    "(la caja de YuNet YA baja ~150 px de más del mentón en caras de zoom: 0,30-0,45 marcaba subs sobre "
                    "la remera, R4-MADRE ad5 1,4-4,2 / 15,4-16 s, medido con un cuadro)")
    ap.add_argument("--pelo-yunet", action="store_true", help="el pelo arranca 0,1×alto sobre la caja YuNet en vez de "
                    "usar el tope de rembg (que a veces suma la pared: SUSC ad3 0,2-1,0 s da falso, pero YuNet pierde el "
                    "pelo alto real de SUSC ad3 8,2-9,6 s: por eso NO es el default)")
    ap.add_argument("--doble", action="store_true", help="activar «SPLIT DOBLE» (EXPERIMENTAL, apagado: la correlación "
                    "no separa el doble real de ad5 del b-roll limpio de SUSC ad3 18-21 s, ambos 0,8-0,88 a d=160)")
    ap.add_argument("--doble-std", type=float, default=20.0, help="desvío mínimo de una franja para compararla")
    ap.add_argument("--verbose-split", action="store_true")
    ap.add_argument("--todo-ocr", action="store_true", help="16-11: cuenta TODO el OCR como capa (calibración); por defecto sólo el "
                    "texto NUESTRO (eventos de la edición + ventanas de cartel/insert/pip), lo demás es de la escena")
    ap.add_argument("--hoja", default=None, help="png de contacto con un cuadro del entregable por choque")
    ap.add_argument("--edit", default=None, help="carpeta edit/ (composición) si el entregable se pasa por ruta")
    ap.add_argument("--cara-max", type=float, default=0.50, help="ancho máximo de una cara (fracción): YuNet da «caras» "
                    "de 60 %% del cuadro en las luces de la apertura (SUSC ad2 0,0-0,4 s) que no existen en la base")
    ap.add_argument("--visto", nargs=2, metavar=("T0-T1", "MOTIVO"), default=None,
                    help="SÓLO EL COORDINADOR: anota en <pieza>/edit/_texto_cara_vistos.json un choque que MIRÓ y es falso "
                         "(con la firma de los cuadros del entregable) y sale; no corre el gate")
    ap.add_argument("--sin-vistos", action="store_true", help="ignora _texto_cara_vistos.json (para ver qué marca el gate "
                    "sin ellos: calibración de falsos)")
    ap.add_argument("--tipo", default="TEXTO SOBRE CARA", help="con --visto: TEXTO SOBRE CARA | TEXTO SOBRE TEXTO")
    ap.add_argument("--umbral-aroll", type=float, default=UMBRAL_AROLL, help="mediana |entregable−base| bajo la cual la "
                    "cara es del que habla (modo verde)")
    a = ap.parse_args()
    if a.visto and a.tipo not in ("TEXTO SOBRE CARA", "TEXTO SOBRE TEXTO"):   # 21-10: un tipo que el gate no emite = visto inútil
        print(f"!! --tipo «{a.tipo}» no lo emite este gate: usá «TEXTO SOBRE CARA» o «TEXTO SOBRE TEXTO» (con otro, el visto no se aplica nunca)")
        sys.exit(2)
    globals()["UMBRAL_AROLL"] = a.umbral_aroll
    e = Path(a.edit) if a.edit else None

    if len(a.args) == 2 and not a.args[0].lower().endswith(".mp4"):
        proy = (DL / a.args[0]).resolve()
        if not proy.exists() and tn.es_tanda(a.args[0]):      # 16-10: H29 <-> R76 y R75 -> R75-H19
            proy = tn.dl_dir(a.args[0]).resolve()
        ad = a.args[1]
        # (07-10) el entregable se llama por "pieza" de _edicion.json si está (p. ej. "ad3-single"), como en editar.py
        # 24-10 (X10): un solo resolvedor — `_ruta.entregable_proy` -> `editar.entregable` (sabe de «entrega» y del PROVISORIO de réplica)
        from _ruta import entregable_proy as _entregable_proy
        video = _entregable_proy(proy, ad)
        e = proy / ad / "edit"
        if a.base is None and (e / "av_nosubs.mp4").exists():
            a.base = str(e / "av_nosubs.mp4")
        if a.ass is None and (e / "master.ass").exists():
            a.ass = str(e / "master.ass")
    else:
        video = Path(a.args[0])
    if not video.exists():
        sys.exit(f"falta el entregable {video}")
    base = Path(a.base) if a.base else None
    if base and not base.exists():
        print(f"(aviso: no existe la base {base}; las caras se miden sobre el entregable)")
        base = None
    ass = leer_ass(a.ass) if a.ass and Path(a.ass).exists() else []
    tr, costura = tramos_comp(e) if e and e.exists() else ([], 1056)
    from bordes_broll import leer as leer_gris
    Vg = leer_gris(video)
    vistos_f = e / "_texto_cara_vistos.json" if e else None
    if a.visto:
        t0s, t1s = [float(x) for x in a.visto[0].split("-")]
        lst = json.loads(vistos_f.read_text(encoding="utf-8")) if vistos_f.exists() else []
        lst = [x for x in lst if not (x["t0"] == t0s and x["t1"] == t1s and x["tipo"] == a.tipo)]
        # 19-10 (H39 ad10): un visto VENCIDO (su firma ya no coincide con el render) que se SOLAPA con el nuevo y es del mismo tipo
        # se evaluaba primero y cortaba: el nuevo nunca se miraba. Ahora el nuevo lo REEMPLAZA (sólo si está vencido).
        caidos = []
        for x in lst:
            if x["tipo"] == a.tipo and min(x["t1"], t1s) - max(x["t0"], t0s) > 0:
                try:
                    vencido = firma_ventana(Vg, x["t0"], x["t1"]) != x.get("firma")
                except Exception:  # noqa: BLE001
                    vencido = False
                if vencido:
                    caidos.append(x)
        if caidos:
            lst = [x for x in lst if x not in caidos]
            print(f"   ~ visto(s) vencido(s) solapado(s) reemplazado(s) por el nuevo: {[(x['t0'], x['t1']) for x in caidos]}")
        lst.append({"t0": t0s, "t1": t1s, "tipo": a.tipo, "motivo": a.visto[1], "firma": firma_ventana(Vg, t0s, t1s)})
        vistos_f.write_text(json.dumps(lst, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"VISTO anotado en {vistos_f}: {t0s}-{t1s} {a.tipo} · {a.visto[1]} · firma {lst[-1]['firma']}")
        return 0
    vistos = []
    if vistos_f and vistos_f.exists() and not a.sin_vistos:
        vistos = json.loads(vistos_f.read_text(encoding="utf-8"))
    Bg, Bnom = base_pura(e, Vg) if (e and e.exists()) else (None, None)
    if Bg is None and any(m_ == "verde" for _a, _b, m_ in tr):
        # 28-10: antes MUDO — sin base a-roll puro TODA cara de un b-roll detrás del croma/pip cuenta como la del que habla
        print("   ⚠ sin base a-roll puro del largo del entregable (`_compose/av_nosubs_ORIGINAL.mp4` / `av_nosubs_prebroll.mp4`): en los "
              "tramos «verde» toda cara cuenta como la del que habla (falsos posibles) — re-generarla del build actual "
              "(con prefijo/sufijo: `prefijo_sufijo.py <T> <p> --fuentes`)")
    elif Bnom and "corrida" in Bnom:
        print(f"   (base a-roll puro {Bnom}: `prefijo_sufijo.py <T> <p> --fuentes` la deja del mismo largo)")
    # 24-10 (Leandro): sobre un DESENFOQUE (`desenfoque_tramo.py`, placa desenfocada y oscurecida) el texto eventual va al CENTRO encima de la
    # cara ilegible: esas muestras no cuentan como «texto sobre la cara» (sólo si el av_nosubs está de verdad desenfocado ahí)
    from desenfoque_ventanas import avisos as _av_desenf, cubierto as _en_desenf, tramos_aplicados as _tr_desenf  # noqa: E402
    vent_desenf = _tr_desenf(e) if (e and e.exists()) else []
    dur = duracion(video)
    hasta = min(a.hasta if a.hasta else dur, dur)
    n = max(1, int((hasta - a.desde) / a.paso))

    from texto_en_video import a_bloques  # noqa: E402
    from sub_vs_cabeza_pip import cabeza_cuello  # noqa: E402
    t_ini = time.time()
    ocr = motor_ocr()
    if not MODELO.exists():
        sys.exit(f"falta el modelo YuNet {MODELO} (ver TOOLING.md: `modelos/`)")
    yunet = cv2.FaceDetectorYN.create(str(MODELO), "", (W, H), 0.7, 0.3, 5000)
    import threading
    _lk_ocr = threading.Lock()
    from rembg_cache import mascara as _mascara, resumen as _resumen_vision  # 04-11: caché por cuadro idéntico (VISION_SIN_CACHE=1 la apaga)
    from rembg_cache import sesion_en_fondo
    from PIL import Image
    # 05-11 (HERRAMIENTA sesion-rembg-0511): `from rembg import new_session` + `new_session` (~1,4 s medidos) salen del camino
    # crítico: se arman en un HILO APARTE mientras corre la FASE 1 (OCR, ~4 s) y se recogen al terminarla (`ses.result()`,
    # abajo). Misma llamada, misma sesión: la clave de la caché sale de la sesión REAL. `new_session` toma `_lk_ocr`, como la
    # creación de los RapidOCR de los hilos (CUDA nunca arranca en paralelo, igual que antes).
    ses = sesion_en_fondo("isnet-general-use", _lk_ocr)

    # 16-11 (HERRAMIENTA E): ¿la pieza tiene una persona con CARA? (sonda YuNet a 1 cuadro/s). Sin ninguna (pizarra faceless, manos POV)
    # una componente de rembg sin cara no es una cabeza (zonas.cabeza_es_de_persona)
    _sond = [(_t, _fr) for _t, _fr in cuadros(base or video, a.desde, 1.0, max(1, int(hasta - a.desde)))]
    _n_cara = 0
    for _t, _fr in _sond:
        _, _cs = yunet.detect(cv2.cvtColor(_fr, cv2.COLOR_RGB2BGR))
        _n_cara += any(a.cara_min * 1080 <= c[2] * 2 <= a.cara_max * 1080 for c in (_cs if _cs is not None else []))
    pieza_con_cara = Z.pieza_con_persona(_n_cara, len(_sond))
    del _sond
    gen_v = cuadros(video, a.desde, a.paso, n)
    gen_b = cuadros(base, a.desde, a.paso, n) if base else None
    rojos = {}
    muestras, heads_cache, con_texto = 0, [], 0
    cara_min_px = a.cara_min * 1080
    vent_cartel = ventanas_cartel(e) if (e and e.exists()) else []
    sub_encima = sub_encima_de(e) if (e and e.exists()) else False
    palabras_guion = {sin_acentos(w) for x in ass for w in x[2].split()}
    # 08-10 (R4-ANG ad7 «single», 11,0-11,4 s: sub «apagás», OCR del propio sub «sebede»): con el subtítulo de UNA
    # palabra (≥ 90 % de los eventos del ASS con ≤ 2 palabras) la pieza no lleva carteles ni presets, así que una línea
    # de OCR que SOLAPA la caja del evento de ese instante es el propio subtítulo mal leído, aunque el texto no coincida
    # (salvo que traiga dígitos: un rótulo «DÍA 30»). En los demás estilos NO: ahí un texto encima del sub es un choque.
    _uniq = list(dict.fromkeys(x[2] for x in ass))
    sub_palabra = len(_uniq) >= 10 and sum(len(u.split()) <= 2 for u in _uniq) >= 0.9 * len(_uniq)

    eventos_ed, ventanas_ed = [], []
    import tamano_texto as TT
    if e and e.exists():
        eventos_ed = TT.eventos_pieza(e)
        ventanas_ed = [(d_ - 0.3, h_ + 0.3) for d_, h_, _y, _t, _f, _sc in vent_cartel]
        _c = _json_de(e, "compose.json") or {}
        for _x in list(_c.get("pips") or []) + list(_c.get("inserts") or []):
            try:
                ventanas_ed.append((float(_x["t0"]) - 0.3, float(_x["t1"]) + 0.3))
            except (KeyError, TypeError, ValueError):
                pass

    if not eventos_ed and ass:     # sin carpeta edit/ (video por ruta + --ass): al menos los eventos del ASS
        eventos_ed = [(x[0], x[1], x[2], {"yb": x[4], "fs": x[5]}) for x in ass]

    def es_nuestro(l, t):
        return any(d_ <= t <= h_ for d_, h_ in ventanas_ed) or TT._casa(l, eventos_ed)

    def capas(lineas, t):
        """[(etiqueta, texto, caja px)] — cartel (de `cartel_opts`) + subtítulo (del ASS) + resto de bloques de OCR."""
        lineas = [l for l in lineas if (l["y1"] - l["y0"]) * 1920 >= a.alto_min]
        out = []
        cart, lineas = sacar_cartel(lineas, t, vent_cartel)
        if cart:
            out.append(cart)
        sub = [x for x in ass if x[0] - 0.05 <= t < x[1] + 0.05]
        # 08-10: el estilo `single` escribe la MISMA palabra en varias capas del ASS (sombra/contorno/relleno): una vez
        sub_txt = " ".join(dict.fromkeys(x[2] for x in sub))
        resto = lineas
        if sub:
            # 14-11 (Ola 1 · ítem 4a): el sub propio = texto del sub EN SU LUGAR (`separar_sub`); lo que dice lo mismo lejos
            # (card/placa que repite la voz) vuelve al resto y se agrupa con su card
            propias, lejos = separar_sub(lineas, sub, palabras_guion, sub_palabra)
            resto = [l for l in lineas if l not in propias]
            if propias:   # el subtítulo se ve: su caja real es la del OCR
                bs = a_bloques(propias)
                out += [("subtítulo", b["txt"], caja_px(b)) for b in bs]
            elif not lejos:   # no se lee (¿tapado por otra capa?): la caja esperada sale del ASS
                cs = [caja_sub(x) for x in sub]
                out.append(("subtítulo(ASS)", sub_txt, (min(c[0] for c in cs), min(c[1] for c in cs),
                                                        max(c[2] for c in cs), max(c[3] for c in cs))))
            # (si su texto se leyó SÓLO lejos de su lugar —sub oculto bajo una placa—: sin caja ASS, igual que antes,
            #  cuando esas líneas contaban como «subtítulo»)
        # 16-11 (HERRAMIENTA E): el resto del OCR (la clase «texto») cuenta SÓLO si es NUESTRO: casa con un evento de la edición
        # (master.ass, `final_txt*.json`, presets: `tamano_texto.eventos_pieza`, la misma regla que A2 usa para medir el tamaño)
        # o cae en la ventana de un cartel / insert / pip (cards, placas: imágenes sin evento de texto). Lo demás es de la ESCENA
        # (rótulo del paquete, pizarra, cartel de la pared) y no es rojo. Sin eventos con qué separar: todo, como antes.
        if eventos_ed and not a.todo_ocr:
            resto = [l for l in resto if es_nuestro(l, t)]
        tx = [[b["txt"], list(caja_px(b))] for b in a_bloques(resto)]
        # 07-10: dos renglones de UN MISMO preset («Pero» + «BAJARLO SÍ») = una capa: contiguos en vertical (≤ 40 px)
        # y centrados en x (±60 px) se funden en una caja
        fundio = True
        while fundio and len(tx) > 1:
            fundio = False
            for i in range(len(tx)):
                for j in range(i + 1, len(tx)):
                    p, q = tx[i][1], tx[j][1]
                    vgap = max(q[1] - p[3], p[1] - q[3])
                    if vgap <= 40 and abs((p[0] + p[2]) / 2 - (q[0] + q[2]) / 2) <= 60:
                        tx[i] = [tx[i][0] + " " + tx[j][0], [min(p[0], q[0]), min(p[1], q[1]), max(p[2], q[2]), max(p[3], q[3])]]
                        del tx[j]
                        fundio = True
                        break
                if fundio:
                    break
        out += [("texto", t_, tuple(b_)) for t_, b_ in tx]
        return out, bool(lineas)

    # FASE 1 (OCR): líneas por muestra, sin el texto que ya está en la base (etiquetas del b-roll) y sin basura de OCR
    # (20-10, PLAYGROUND velocidad) el OCR (≈85 % del tiempo) corre en N hilos, UN RapidOCR por hilo, con ventana acotada de
    # cuadros en vuelo y resultados en el MISMO orden: salida idéntica a la serie (mismo OCR por cuadro, sin tocar cuál se muestrea).
    # 16-11 (HERRAMIENTA E, velocidad): el OCR (≈85 % del gate) sólo da la CAJA REAL del sub/cartel; DÓNDE está lo NUESTRO ya se sabe
    # (master.ass, sidecars, ventanas) y el resto del OCR ya no cuenta (escena). Por eso en el modo normal:
    #  · muestra SIN nada nuestro (ni sub activo en el ASS, ni ventana de cartel/insert/pip, ni evento no-ASS) → sin OCR;
    #  · muestra con SÓLO el sub del ASS → OCR de la BANDA del sub (caja ASS ± BANDA_FS×fs: la caja ASS es una estimación, medida
    #    contra el OCR a ±1,5×fs), no del cuadro entero: el costo del OCR sigue al área; mismas líneas, coordenadas del cuadro;
    #  · ventana de cartel/insert/pip o evento no-ASS (presets) → cuadro entero, como antes.
    # `--todo-ocr` = cuadro entero en TODA muestra (calibración).
    _ass_t = {(x[0], x[1], x[2]) for x in ass}
    _otros_ed = [ev for ev in eventos_ed if (ev[0], ev[1], ev[2]) not in _ass_t]
    n_ocr_salteado, n_ocr_banda = [0], [0]

    def _modo_ocr(t):
        """'no' (nada nuestro) | (y0, y1) banda en px de 540×960 | None (cuadro entero)."""
        if a.todo_ocr or not eventos_ed or not ass:
            return None
        if any(d_ <= t <= h_ for d_, h_ in ventanas_ed) or any(ev[0] - 0.55 <= t < ev[1] + 0.55 for ev in _otros_ed):
            return None
        sub_ = [x for x in ass if x[0] - 0.05 <= t < x[1] + 0.05]
        if not sub_:
            return "no"
        cs_ = [caja_sub(x) for x in sub_]
        fs_ = max(x[5] for x in sub_)
        y0_ = max(0, int((min(c[1] for c in cs_) - BANDA_FS * fs_) / 2))
        y1_ = min(H, int((max(c[3] for c in cs_) + BANDA_FS * fs_) / 2) + 1)
        return (y0_, y1_) if y1_ - y0_ >= 16 else None

    def _fase1(t, fr, fb, ocr_):
        modo_o = _modo_ocr(t)
        if modo_o == "no":
            n_ocr_salteado[0] += 1
            return (t, [], [])
        if modo_o:
            n_ocr_banda[0] += 1
        lineas = lineas_de(ocr_, fr, t, modo_o or None)
        # texto que YA está en la base sin subs/carteles = texto de la IMAGEN (etiqueta del frasco, cartel del b-roll),
        # no una capa de edición. 07-10: OCR de la base en TODA muestra con texto (un «ENT» de la etiqueta MENTRA se
        # leía como «subtítulo» y nunca llegaba al filtro) y se compara con la base de ±2 muestras (el OCR no lee la
        # etiqueta en todos los cuadros: SUSC ad4 3,6 s)
        lb = lineas_de(ocr_, fb, t, modo_o or None) if (fb is not None and lineas) else []
        if fb is not None:
            # y aunque el OCR no lea la etiqueta en la base: si en la CAJA de la línea el entregable ≈ la base (p90 de
            # |diferencia| < 25), esos píxeles son de la imagen, no una capa nuestra (texto nuestro = trazos de alto contraste)
            lineas = [l for l in lineas if not en_base(fr, fb, l)]
        return (t, lineas, lb)

    from collections import deque
    from concurrent.futures import ThreadPoolExecutor
    # tope duro 3: con 6 hilos no se gana tiempo y la VRAM sube +2,3 GB (margen contra OOM de Whisper ≈ 0,4 GB)
    n_hilos = min(3, max(1, int(os.environ.get("TVC_HILOS", "3"))))
    _loc = threading.local()
    _ocr_dado = [False]

    def _ocr_hilo():
        # UN RapidOCR por hilo: TextDetector.__call__ reasigna `self.preprocess_op` en cada llamada, o sea que compartirlo
        # es una carrera (benigna sólo mientras todos los cuadros midan lo mismo). El primer hilo reusa `ocr`; el resto
        # carga el suyo (creación serializada por el lock, para no arrancar CUDA en paralelo).
        if not hasattr(_loc, "o"):
            with _lk_ocr:
                if not _ocr_dado[0]:
                    _ocr_dado[0] = True
                    _loc.o = ocr
                else:
                    _loc.o = motor_ocr()
        return _loc.o

    def _tarea(t, fr, fb):
        return _fase1(t, fr, fb, _ocr_hilo())

    prep = []
    try:
        if n_hilos == 1:
            for t, fr in gen_v:
                fb = next(gen_b, (None, None))[1] if gen_b else None
                prep.append(_fase1(t, fr, fb, ocr))
        else:
            pend = deque()
            with ThreadPoolExecutor(n_hilos) as ex:
                for t, fr in gen_v:
                    fb = next(gen_b, (None, None))[1] if gen_b else None
                    pend.append(ex.submit(_tarea, t, fr, fb))
                    while len(pend) > 2 * n_hilos:
                        prep.append(pend.popleft().result())
                while pend:
                    prep.append(pend.popleft().result())
    finally:
        # 05-11: la sesión de rembg se recoge ACÁ, antes de cualquier salida de la fase 2. Si su creación falló, sale SU excepción
        # (la misma que antes, cuando se creaba arriba); si falló la fase 1, se espera igual y, si rembg también falló, manda la de rembg.
        ses = ses.result()
    prep = [(t, [l for l in ls if not any(mismo_texto_base(l, m) for k in range(max(0, i - 2), min(len(prep), i + 3))
                                          for m in prep[k][2])]) for i, (t, ls, _) in enumerate(prep)]
    prep = basura_ocr(prep, palabras_guion)
    gen_v = cuadros(video, a.desde, a.paso, n)
    gen_b = cuadros(base, a.desde, a.paso, n) if base else None
    # FASE 2 (cajas, caras, choques)
    # (20-10, PLAYGROUND velocidad) YuNet y rembg (lo caro de esta fase) de cada muestra con texto se calculan en hilos, en
    # orden y con ventana acotada; la lógica de choques sigue en serie sobre sus resultados (mismos cuadros, mismos umbrales).
    cps = [capas(prep[i][1], prep[i][0])[0] for i in range(len(prep))]
    # 28-10 (v6): rembg PLANIFICADO (en hilos) en la 1.ª muestra con texto, en la 1.ª después de cada BORDE de composición
    # (±1 cuadro) o de un cambio de modo, y cada `--rembg-cada` muestras con texto desde el último. Antes era sólo «cada 5»
    # contadas desde el arranque: la cabeza del split cruzaba al croma (H67-SI 6,4 s) y marcaba un sub sobre una cara que
    # ya no estaba ahí. Entre medio la caché se reusa SÓLO si no venció (`_vencida`, abajo, con YuNet de ESA muestra).
    import bisect
    import math
    bordes = bordes_composicion(e, tr) if (e and e.exists()) else []
    plan, n_cada, n_borde, n_vencida = [], 0, 0, 0
    _ult, _desde, _modo_r = None, 0, None
    for i_, _cp in enumerate(cps):
        if not _cp:
            plan.append((False, False))
            continue
        t_ = prep[i_][0]
        m_ = modo_en(tr, t_)
        if _ult is None or _desde >= a.rembg_cada:
            rem_ = True
            n_cada += 1
        else:
            j_ = bisect.bisect_right(bordes, _ult - 1 / FPS_B)
            rem_ = m_ != _modo_r or (j_ < len(bordes) and bordes[j_] <= t_ + 1 / FPS_B)
            n_borde += 1 if rem_ else 0
            if rem_ and a.verbose_cache:
                print(f"   rembg t={t_:.2f} por BORDE ({_modo_r}→{m_}, bordes {[b for b in bordes if _ult - 1 / FPS_B < b <= t_ + 1 / FPS_B]})")
        if rem_:
            _ult, _desde, _modo_r = t_, 0, m_
        _desde += 1
        plan.append((True, rem_))

    def _rembg(src_):
        alfa_ = np.array(_mascara(Image.fromarray(src_), ses, "isnet-general-use"))   # = remove(…, only_mask=True), con caché
        return cv2.connectedComponentsWithStats((alfa_ > 128).astype(np.uint8))

    def _det(src_, rem_):
        if not hasattr(_loc, "y"):
            _loc.y = cv2.FaceDetectorYN.create(str(MODELO), "", (W, H), 0.7, 0.3, 5000)
        _, caras_ = _loc.y.detect(cv2.cvtColor(src_, cv2.COLOR_RGB2BGR))
        return caras_, (_rembg(src_) if rem_ else None)

    def _fase2_gen():
        pend = deque()
        with ThreadPoolExecutor(n_hilos) as ex:
            for i_, (t_, fr_) in enumerate(gen_v):
                fb_ = next(gen_b, (None, None))[1] if gen_b else None
                if i_ >= len(prep):
                    break
                src_ = fb_ if fb_ is not None else fr_
                fut = ex.submit(_det, src_, plan[i_][1]) if plan[i_][0] else None
                pend.append((i_, t_, fut, src_ if fut else None))
                while len(pend) > 2 * n_hilos:
                    j_, tj_, f_, s_ = pend.popleft()
                    yield j_, tj_, (f_.result() if f_ else None), s_
            while pend:
                j_, tj_, f_, s_ = pend.popleft()
                yield j_, tj_, (f_.result() if f_ else None), s_

    # 28-10 (v6) CACHÉ: {modo, mini (gris 108×192 del cuadro fuente), caras del que habla, cabezas [(caja, cara YuNet o None)]}
    cache = None

    def _mini(src_):
        return cv2.resize(cv2.cvtColor(src_, cv2.COLOR_RGB2GRAY), (108, 192), interpolation=cv2.INTER_AREA).astype(np.int16)

    def _dif(m1, m2, caja):
        """mediana |m1 − m2| (minis 108×192) dentro de `caja` (1080×1920)."""
        x0, y0, x1, y1 = [int(round(v / 10)) for v in caja]
        x0, y0 = max(0, x0), max(0, y0)
        x1, y1 = min(108, max(x1, x0 + 2)), min(192, max(y1, y0 + 2))
        if x1 <= x0 or y1 <= y0:
            return 0.0
        return float(np.median(np.abs(m1[y0:y1, x0:x1] - m2[y0:y1, x0:x1])))

    def _zona(modo_):
        """dónde puede estar el que habla en este modo (1080×1920; misma lectura que `del_hablante`)."""
        return {"split": (0, 0, 1080, costura), "split-inv": (0, costura, 1080, 1920), "verde-esq": (0, 1152, 540, 1920),
                "verde": (162, 0, 918, 1920)}.get(modo_, (0, 0, 1080, 1920))

    def _par(f, fs):
        """la cara de `fs` que es la MISMA que f (centro a ≤ 0,5×ancho, ancho ×0,7-1,43), la más cercana; o None."""
        cx, cy, w = (f[0] + f[2]) / 2, (f[1] + f[3]) / 2, max(1.0, f[2] - f[0])
        mejor, dm = None, None
        for g in fs:
            d = math.hypot((g[0] + g[2]) / 2 - cx, (g[1] + g[3]) / 2 - cy)
            if d <= 0.5 * w and 0.7 <= (g[2] - g[0]) / w <= 1.43 and (dm is None or d < dm):
                mejor, dm = g, d
        return mejor

    def _vencida(modo_, caras_, mini_):
        """motivo por el que la caché de cabezas ya NO vale para esta muestra, o None (se reusa)."""
        if cache is None:
            return "sin caché"
        if modo_ == "full":
            return None             # nadie habla: ninguna cabeza se usa
        if modo_ != cache["modo"]:
            return f"modo {cache['modo']}→{modo_}"
        for f in cache["caras"]:
            g = _par(f, caras_)
            if g is None:
                return "una cara de la caché ya no está"
            w = max(1.0, f[2] - f[0])
            if math.hypot((g[0] + g[2] - f[0] - f[2]) / 2, (g[1] + g[3] - f[1] - f[3]) / 2) > MOV_CARA * w \
                    or not (1 / (1 + MOV_CARA) <= (g[2] - g[0]) / w <= 1 + MOV_CARA):
                return "cara movida"
        for g in caras_:
            if _par(g, cache["caras"]) is None:
                return "cara nueva"
        d = _dif(mini_, cache["mini"], _zona(modo_))
        if d > a.umbral_cache:
            return f"cuadro cambió ({d:.0f})"
        for cab, f in cache["cabezas"]:
            if f is None and del_hablante(modo_, (cab[0] + cab[2]) / 2, (cab[1] + cab[3]) / 2, costura):
                d = _dif(mini_, cache["mini"], cab)
                if d > a.umbral_cache:
                    return f"cabeza sin cara cambió ({d:.0f})"
        return None

    for i, t, res, src in _fase2_gen():
        muestras += 1
        cp = cps[i]
        if not cp:
            continue
        con_texto += 1
        cajas_cara = []
        modo = modo_en(tr, t)
        caras, lab_res = res
        caras_g = []
        for c in (caras if caras is not None else []):
            x, y, w, h = c[:4]
            if cara_min_px <= w * 2 <= a.cara_max * 1080 and del_hablante(modo, (x + w / 2) * 2, (y + h / 2) * 2, costura) \
                    and (modo != "verde" or es_aroll_puro(Vg, Bg, t, (x * 2, y * 2, (x + w) * 2, (y + h) * 2))):
                caras_g.append((x * 2, y * 2, (x + w) * 2, (y + h) * 2))
                # 16-11 (HERRAMIENTA E): la geometría de cara/cuello vive en zonas.cajas_de_cara (la misma que usa el que ubica el sub:
                # espacio_insert.medir_persona → mv_cara/texto_pantalla). La caja YuNet baja ~0,2×alto de MÁS del mentón: «cara» a 0,85;
                # 07-10: el CUELLO sale de la CARA (franja ~0,7×ancho), no de rembg (llegaba a los hombros: subs sobre el pecho, falsos)
                cajas_cara += Z.cajas_de_cara(caras_g[-1], a.cuello_alto, a.margen_cara, a.margen_cuello)
        mini = None
        if lab_res is None:
            mini = _mini(src)
            motivo = _vencida(modo, caras_g, mini)
            if motivo:
                lab_res = _rembg(src)
                n_vencida += 1
                if a.verbose_cache:
                    print(f"   rembg t={t:.2f} por CACHÉ VENCIDA: {motivo}")
        if lab_res is not None:
            heads_cache, cab_caras = [], []
            nlab, lab, st, _ = lab_res
            for c in range(1, nlab):
                if st[c, cv2.CC_STAT_AREA] < 15000:
                    continue
                cc = cabeza_cuello(np.where(lab == c, 255, 0).astype(np.uint8))
                if cc is None:
                    continue
                hb = tuple(float(v) * 2 for v in cc)
                if hb[2] - hb[0] >= cara_min_px and (hb[2] - hb[0]) <= 0.85 * 1080 and (hb[3] - hb[1]) <= 0.60 * 1920:
                    # rembg SÓLO para la CABEZA (pelo arriba): se corta en el mentón de la cara YuNet que cae
                    # adentro; sin cara detectada, alto de cabeza ≈ 1,25 × ancho de la parte alta
                    dentro = [f for f in caras_g if hb[0] - 20 <= (f[0] + f[2]) / 2 <= hb[2] + 20
                              and hb[1] - 20 <= (f[1] + f[3]) / 2 <= hb[3]]
                    if not Z.cabeza_es_de_persona(hb, caras_g, pieza_con_cara):   # 16-11: vaso/mano/objeto de una persona que SÍ tiene cara en la muestra
                        continue
                    if a.verbose_split:
                        print(f"   cabeza t={t:.1f} hb={[round(v) for v in hb]} caras={[[round(v) for v in f_] for f_ in caras_g]}")
                    if dentro:
                        f = dentro[0]
                        # la caja YuNet ya arranca en el pelo/frente: el pelo sube ~0,1×alto sobre ella (rembg a veces suma
                        # la pared/cámara: SUSC ad3 0,2-1,0 s, cartel a 100 px del pelo marcado «sobre la cabeza»)
                        cab = (f[0] - 0.15 * (f[2] - f[0]), (f[1] - 0.1 * (f[3] - f[1]) if a.pelo_yunet else tope_pelo(lab == c, (f[2] - f[0]) / 2, hb[1])), f[2] + 0.15 * (f[2] - f[0]), f[1] + 0.75 * (f[3] - f[1]))
                    else:
                        f = None
                        fil = np.where((lab == c).any(1))[0]
                        anc = (lab[fil[0]:fil[0] + max(2, int((fil[-1] - fil[0]) * 0.15))] == c).sum(1)
                        ac = float(np.median(anc[anc > 0])) * 2 if (anc > 0).any() else (hb[2] - hb[0]) * 0.5
                        cab = (hb[0], hb[1], hb[2], min(hb[3], hb[1] + 1.25 * ac))
                    heads_cache.append(("cabeza", cab, a.margen_cuello))
                    cab_caras.append(f)
            cache = {"modo": modo, "mini": mini if mini is not None else _mini(src), "caras": list(caras_g),
                     "cabezas": [(h[1], f_) for h, f_ in zip(heads_cache, cab_caras)]}
            cabezas_t = heads_cache
        else:
            # 28-10 (v6): caché vigente — la cabeza que salió de una cara YuNet SIGUE a esa cara en esta muestra (mismo
            # cálculo que arriba con la cara de ahora; del rembg sólo queda la altura del pelo sobre la frente, escalada)
            cabezas_t = []
            for cab, f in cache["cabezas"]:
                g = _par(f, caras_g) if f is not None else None
                if g is not None:
                    w1, h1 = g[2] - g[0], g[3] - g[1]
                    off = (f[1] - cab[1]) * h1 / max(1.0, f[3] - f[1])
                    cab = (g[0] - 0.15 * w1, g[1] - off, g[2] + 0.15 * w1, g[1] + 0.75 * h1)
                cabezas_t.append(("cabeza", cab, a.margen_cuello))
        # la cache de rembg se reusa entre muestras: el filtro de hablante se aplica por muestra (el modo cambia)
        cajas_cara += [h for h in cabezas_t
                       if del_hablante(modo, (h[1][0] + h[1][2]) / 2, (h[1][1] + h[1][3]) / 2, costura)
                       and (modo != "verde" or es_aroll_puro(Vg, Bg, t, h[1]))]
        if modo == "split":
            # v4: la caja de YuNet baja más allá de la costura (la cara real se corta en el degradé del split): lo de
            # abajo es b-roll, no el que habla. Se recorta en costura − fundido/2 (sub sobre la costura = diseño del split)
            lim = costura - 100      # degradé 130 px centrado (−65) y 35 px de tolerancia: la caja ASS del sub es estimada
            nuevas = []
            for nom, hb, mg in cajas_cara:
                if hb[3] > lim:
                    hb = (hb[0], hb[1], hb[2], lim)
                    mg = 0
                if hb[3] - hb[1] > 4:
                    nuevas.append((nom, hb, mg))
            cajas_cara = nuevas
        elif modo == "split-inv":   # 17-10: lo de ARRIBA de costura+100 es el clip; las cajas se recortan ahí
            lim = costura + 100
            nuevas = []
            for nom, hb, mg in cajas_cara:
                if hb[1] < lim:
                    hb = (hb[0], lim, hb[2], hb[3])
                    mg = 0
                if hb[3] - hb[1] > 4:
                    nuevas.append((nom, hb, mg))
            cajas_cara = nuevas
        # (a) texto sobre cara — (24-10) NO aplica dentro de un desenfoque: la cara no se lee (abajo se imprime «NO APLICA»)
        for et, tx, bx in ([] if _en_desenf(vent_desenf, t) else cp):
            # 13-10 (Leandro): el CARTEL/titular puede pisar el PELO; ojos/cejas/boca (caja YuNet «cara») y cuello no
            es_cart = et == "cartel" or (et == "texto" and any(d_ - tol_ <= t <= h_ + tol_ for d_, h_, _y, tol_, _f, _sc in vent_cartel))
            for nom, hb, mg in cajas_cara:
                if es_cart and nom == "cabeza":
                    continue
                if es_cart and nom == "cara":
                    mg = 0      # la caja YuNet arranca en la frente, sobre las cejas: basta no pisarla (sin colchón de 30 px)
                hol = holgura(bx, hb)
                if hol < mg:
                    rojos.setdefault("TEXTO SOBRE CARA", []).append(
                        (t, f"[{modo}] {et} «{tx[:30]}» x{bx[0]:.0f}-{bx[2]:.0f} y{bx[1]:.0f}-{bx[3]:.0f}  vs {nom} "
                            f"x{hb[0]:.0f}-{hb[2]:.0f} y{hb[1]:.0f}-{hb[3]:.0f} (holgura {hol:.0f}px)"))
        # (b) texto sobre texto: capas distintas (el subtítulo es UNA; los demás, otra cada uno)
        for j in range(len(cp)):
            for k in range(j + 1, len(cp)):
                (e1, t1, x1), (e2, t2, x2) = cp[j], cp[k]
                if e1.startswith("subtítulo") and e2.startswith("subtítulo"):
                    continue          # las líneas de UN subtítulo son una sola capa
                if modo == "full" and "(ASS)" in e1 + e2:
                    continue          # full sin subtítulo leído: la caja ASS es una ESTIMACIÓN, no se marca contra ella
                hol = holgura(x1, x2)
                lim = a.margen_texto
                if sub_encima and {e1, e2} == {"subtítulo(ASS)", "cartel"}:
                    continue          # 01-11: con el sub ENCIMA, el cartel no puede taparlo; sin OCR del sub la caja ASS es estimación
                if sub_encima and {e1, e2} == {"subtítulo", "cartel"}:
                    # 01-11 (`sub_encima_cartel`): el sub va A PROPÓSITO sobre la CAJA del cartel; choque = que su tinta
                    # toque las LETRAS. La caja de OCR rodea la tinta con ≈ 12 % de su alto por lado (H66 R4 ad2: sub
                    # «que» OCR y1254-1360 / tinta ≤ 1352; «PITIDO» OCR y1352 / tinta 1362), así que el límite es
                    # −(colchón de las dos cajas), no +margen_texto.
                    lim = -0.12 * ((x1[3] - x1[1]) + (x2[3] - x2[1]))
                if hol < lim:
                    rojos.setdefault("TEXTO SOBRE TEXTO", []).append(
                        (t, f"[{modo}] caja1 {e1} «{t1[:30]}» x{x1[0]:.0f}-{x1[2]:.0f} y{x1[1]:.0f}-{x1[3]:.0f}  "
                            f"caja2 {e2} «{t2[:30]}» x{x2[0]:.0f}-{x2[2]:.0f} y{x2[1]:.0f}-{x2[3]:.0f} (holgura {hol:.0f}px)"))
    salida, choques, visto_msgs = [], 0, []
    for tipo, ev in rojos.items():
        ev.sort()
        grupos, grupo = [], [ev[0]]
        for e in ev[1:]:
            if e[0] - grupo[-1][0] <= a.paso * 1.5:
                grupo.append(e)
            else:
                grupos.append(grupo)
                grupo = [e]
        grupos.append(grupo)
        for g in grupos:
            if len({round(e[0], 3) for e in g}) >= a.seguidas:
                g0, g1 = g[0][0], g[-1][0] + a.paso
                v = next((x for x in vistos if x["tipo"] == tipo and x["t0"] <= g1 and g0 <= x["t1"]), None)
                if v is not None:
                    if firma_ventana(Vg, v["t0"], v["t1"]) == v["firma"]:
                        visto_msgs.append(f"VISTO: t={g0:.1f}-{g1:.1f} s {tipo} — {v['motivo']} (firma ok)")
                        continue
                    visto_msgs.append(f"(visto {v['t0']}-{v['t1']} ya NO vale: el render cambió, la firma no coincide)")
                choques += 1
                salida.append((g[0][0], f"!! t={g[0][0]:.1f}-{g[-1][0] + a.paso:.1f} s  {tipo}  {g[len(g) // 2][1]}"))
    # ---- (c) SPLIT: la cara del que habla ENTERA arriba de la costura · (d) SPLIT DOBLE (b-roll repetido abajo)
    if not a.sin_split:
        for t0, t1, m in tr:
            if m not in ("split", "split-inv") or t1 - t0 < 0.4:
                continue
            inv = m == "split-inv"
            ns = max(2, min(8, int((t1 - t0) / 0.4)))
            sin_cara, doble, tot = 0, 0, 0
            for ts_, fr in cuadros(video, t0 + 0.1, max(0.1, (t1 - t0 - 0.2) / ns), ns):
                tot += 1
                _, cs = yunet.detect(cv2.cvtColor(fr, cv2.COLOR_RGB2BGR))
                if inv:   # persona ABAJO: cara entera por debajo de la costura y sin cortarse en el borde de abajo
                    ok = any(c[2] * 2 >= cara_min_px and c[1] * 2 >= costura and (c[1] + c[3] * 0.85) * 2 <= 1920     # 0,85: la caja YuNet baja ~0,2×alto más allá del mentón
                             for c in (cs if cs is not None else []))
                else:
                    ok = any(c[2] * 2 >= cara_min_px and c[1] * 2 >= 10 and (c[1] + c[3]) * 2 < costura
                             for c in (cs if cs is not None else []))
                sin_cara += 0 if ok else 1
                g = cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY).astype(np.float32)
                y_ini = int(costura / 2) + 70          # debajo del degradé de la costura
                mejor, donde = 0.0, (0, 0)
                por_d = {}      # d → [y con corr > umbral]: un doble REAL se repite con el MISMO d en varias franjas
                for y in range(y_ini, H - 60, 20):
                    A = g[y:y + 60].ravel()
                    if A.std() < a.doble_std:
                        continue
                    # separación 160-260 px (a escala 1080): el b-roll compuesto DOS veces se repite a poco alto
                    # (R4-MADRE ad5: 160-240); con d > 300 un patrón repetido normal (ad4 0,87 a d=320-520) daba falsos
                    for d in range(80, min(130, H - 60 - y) + 1, 10):
                        B = g[y + d:y + d + 60].ravel()
                        if len(B) == len(A) and B.std() >= a.doble_std:
                            r = float(np.corrcoef(A, B)[0, 1])
                            if r > a.doble_corr:
                                por_d.setdefault(d, []).append(y)
                            if r > mejor:
                                mejor, donde = r, (y * 2, d * 2)
                # ≥ 2 franjas SEPARADAS (≥ 60 px de trabajo) con el mismo d
                hay = any(len(ys) >= 2 and max(ys) - min(ys) >= 60 for ys in por_d.values())
                doble += 1 if (hay and a.doble and not inv) else 0
                if a.verbose_split:
                    print(f"   split {t0:.1f}-{t1:.1f} t={ts_:.1f} cara_ok={ok} hay={hay} corr_max={mejor:.2f} y={donde[0]} d={donde[1]}")
            if tot and sin_cara >= 0.5 * tot:
                # (16-10, R75-H19 ad4 POV de manos; probado en PLAYGROUND) mismo mecanismo de vistos que TEXTO SOBRE *:
                # tipo + solape de ventana + firma del render
                _tipo_sp = "SPLIT: cara del que habla cortada/ausente"
                v = next((x for x in vistos if x["tipo"] == _tipo_sp and x["t0"] <= t1 and t0 <= x["t1"]), None)
                if v is not None:
                    if firma_ventana(Vg, v["t0"], v["t1"]) == v["firma"]:
                        visto_msgs.append(f"VISTO: t={t0:.1f}-{t1:.1f} s {_tipo_sp} — {v['motivo']} (firma ok)")
                        v = "ok"
                    else:
                        visto_msgs.append(f"(visto {v['t0']}-{v['t1']} ya NO vale: el render cambió, la firma no coincide)")
                        v = None
                if v != "ok":
                    choques += 1
                    salida.append((t0, f"!! t={t0:.1f}-{t1:.1f} s  {_tipo_sp}  "
                                       f"[split] sin cara entera arriba de y={costura} en {sin_cara}/{tot} muestras"))
            if tot and doble >= 0.5 * tot:
                choques += 1
                salida.append((t0, f"!! t={t0:.1f}-{t1:.1f} s  SPLIT DOBLE  [split] la banda de abajo repite su contenido "
                                   f"a otro alto (corr > {a.doble_corr}) en {doble}/{tot} muestras"))
    print(f"===== {video.name} · {a.desde:.1f}-{hasta:.1f} s · paso {a.paso} · {muestras} cuadros "
          f"({con_texto} con texto) · {'ASS ' + str(len(ass)) + ' ev' if ass else 'sin ASS'} · "
          f"{'con base' if base else 'sin base'} · rembg {n_cada + n_borde + n_vencida} (cada {a.rembg_cada}: {n_cada} · "
          f"bordes: {n_borde} · caché vencida: {n_vencida}) · OCR: sin {n_ocr_salteado[0]} · banda {n_ocr_banda[0]} · de {len(prep)} · {time.time() - t_ini:.0f} s")
    print(_resumen_vision())
    for m_ in visto_msgs:
        print("   " + m_)
    for l_ in _av_desenf(vent_desenf, a.desde, hasta):
        print(l_)
    for _, l in sorted(salida):
        print(l)
    if a.hoja and salida:
        items = []
        for t0, l in sorted(salida):
            m = re.search(r"t=([\d.]+)-([\d.]+) s  (TEXTO SOBRE \w+)  \[(\w[\w-]*)\]", l)
            if m:
                tm = (float(m.group(1)) + float(m.group(2))) / 2
                items.append((tm, f"{m.group(1)}-{m.group(2)}s {m.group(3)[11:]} {m.group(4)}"))
        hoja_contacto(video, items, a.hoja)
    if choques:
        print(f"ROJO — {choques} choque(s)")
        return 1
    print(f"verde — {muestras} cuadros, 0 choques")
    return 0


if __name__ == "__main__":
    _rc = main()
    # (20-10, velocidad) el veredicto ya salió: terminar sin el teardown de CUDA/ORT, que con poca VRAM dejó el proceso
    # colgado tras escribir «verde» (exp4). Los archivos ya están cerrados; sólo se vacían los flujos.
    try:
        sys.stdout.flush()
        sys.stderr.flush()
    except Exception:
        pass
    os._exit(int(_rc or 0))
