# -*- coding: utf-8 -*-
"""caja_seleccion.py — GATE NO declarable (01-11, OK de Leandro 01-11 19:0x al choque 4 de FOUNDER-H67-R3) de la CAJA DE SELECCIÓN
que pone `texto_pantalla.py --caja-seleccion PALABRA` (marco fino con manijas, SIN relleno, alrededor de UNA palabra del CARTEL
estático SIN FONDO; reglas/SUBS-CARTELES-OVERLAYS.md 29-10 21:0x/21:1x). Corre en el cierre y en la etapa «texto» (antes de fx).

    python scripts/verificar/caja_seleccion.py <tanda> <pieza> [--json] [--video <mp4>] [--base <mp4>] [--minimo 3.0]
    (rc 0 = verde o no aplica · rc 1 = ROJO. <tanda> relativa a Downloads, absoluta, o su H<NN>)

QUÉ MIDE (sidecar `edit/final_txt*.json` → clave `caja_seleccion`, lo escribe texto_pantalla):
  1. PEDIDA = HECHA: cada cartel de `_edicion.json` con `--caja-seleccion` tiene su sidecar con la caja, sus PNG en disco y un
     `final_txt.mp4` posterior (la cadena terminó).
  2. UNA caja por pieza y UNA pieza por renovada (Leandro 29-10 21:1x: «va en un solo video por renovada»).
  3. DENTRO DEL CUADRO (manijas y pop incluidos; bordes 0/1080 × 0/1920, sin zona segura) y SIN PISAR LETRAS (`pisa_letras_px` = 0).
  4. CONTRASTE del TRAZO sobre el fondo REAL (`final_txt.mp4`; WCAG con la luminancia R,G,B, la vara de cartel_contraste): 4 muestras/s
     en la ventana FIJA (sin los 2 cuadros del pop); por lado (arriba/abajo/izq/der) el trazo contra el anillo de ADENTRO y el de
     AFUERA (2-7 px, sin letras ni manijas): vale el mejor de los dos; manda el PEOR lado del PEOR instante ≥ `minimo` (3:1,
     WCAG 1.4.11 objeto gráfico). Un trazo que no aparece con su color (< 50 % de sus píxeles) = «NO SE VE» → rojo.
  5. CARA: YuNet sobre `final.mp4` cada 0,25 s; la caja de la cara +15 % a los lados y +10 % de pelo arriba no toca el exterior.
  6. CORTES: cortes de a-roll (`timeline.json`) y bordes de b-roll/split/inserts (`bordes_broll.tramos`) ESTRICTAMENTE dentro de la
     ventana (±1 cuadro) → rojo (regla 29-10 «no cruza un corte»; `"cruce_de_corte": "aviso"` en el json lo baja a aviso).
Valores: `scripts/comun/decisiones/caja_seleccion.json`.
Salidas del rojo: `--caja-seleccion-desde <corte>` (la caja aparece en el corte) · `--caja-seleccion-hasta` · `--caja-seleccion-color`
(contraste) · `--caja-seleccion-pad` (pisa letra) · otra palabra / otro cartel / otra pieza de la renovada.
API: `cortes_pieza(edit_dir)` · `cortes_dentro(edit_dir, t0, t1, fps)` (texto_pantalla avisa al render) · `medir_pieza(tdir, pieza)`.
"""
import argparse
import json
import math
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
DL = AQUI.parents[2]
for _p in (AQUI, EDIC / "scripts" / "comun"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)
DEC = EDIC / "scripts" / "comun" / "decisiones" / "caja_seleccion.json"
W, H = 1080, 1920
DEFAULTS = {"minimo": 3.0, "cruce_de_corte": "rojo", "cara_margen_lado": 0.15, "cara_margen_pelo": 0.10, "muestras_por_s": 4}
FLAG = re.compile(r"(?<!\S)--caja-seleccion(?=\s|=|$)")
MODELOS = (EDIC / "modelos" / "face_detection_yunet_2023mar.onnx",
           DL / "EdicionClaude" / "modelos" / "face_detection_yunet_2023mar.onnx")


def cfg():
    d = dict(DEFAULTS)
    try:
        x = json.loads(DEC.read_text(encoding="utf-8"))
        d.update({k: v for k, v in x.items() if not k.startswith("_")})
    except Exception:  # noqa: BLE001
        pass
    return d


# ─────────────────────────────── cortes ───────────────────────────────
def cortes_pieza(edit_dir):
    """→ (tiempos de corte en s: a-roll + bordes de b-roll/split/inserts, avisos). Lo que no se puede leer se DICE en avisos."""
    e, ts, av = Path(edit_dir), [], []
    if (e / "timeline.json").exists():
        try:
            import cortes_aroll as CA
            ts += [float(c["t"]) for c in CA.cortes(e)]
        except Exception as ex:  # noqa: BLE001
            av.append(f"cortes de a-roll sin medir ({type(ex).__name__}: {ex})")
    else:
        av.append("sin timeline.json: cortes de a-roll sin medir")
    try:
        import bordes_broll as BB
        trs, _ = BB.tramos(e)
        for t0, t1, _m in trs:
            ts += [float(t0), float(t1)]
    except Exception as ex:  # noqa: BLE001
        av.append(f"bordes de b-roll sin medir ({type(ex).__name__}: {ex})")
    return sorted({round(t, 4) for t in ts}), av


def cortes_dentro(edit_dir, t0, t1, fps=30.0):
    """Cortes ESTRICTAMENTE dentro de [t0, t1] con 1 cuadro de holgura (un corte en el borde = la caja aparece/se va en el corte)."""
    ts, _ = cortes_pieza(edit_dir)
    hi = math.inf if t1 is None else float(t1)
    return [t for t in ts if float(t0) + 1.0 / fps < t < hi - 1.0 / fps]


# ─────────────────────────────── contraste ───────────────────────────────
def lum(rgb):
    c = np.asarray(rgb, np.float64) / 255.0
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def wcag(a, b):
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def _hex(c):
    c = str(c).lstrip("#")
    return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], np.float64)


def duracion(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)],
                       capture_output=True, text=True, creationflags=NO_WINDOW)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


def leer_ventana(video, t0, t1, caja, por_s, escala=None):
    """Cuadros RGB de `caja` = (x, y, w, h) en [t0, t1) a `por_s` muestras/s, en UNA pasada. → [(t, arr)]."""
    x, y, w, h = caja
    vf = f"fps={por_s}:round=up,crop={w}:{h}:{x}:{y}" + (f",scale={escala[0]}:{escala[1]}" if escala else "")
    ow, oh = escala or (w, h)
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-i", str(video), "-t", f"{max(0.05, t1 - t0):.3f}",
                        "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, creationflags=NO_WINDOW)
    sz = ow * oh * 3
    return [(t0 + i / por_s, np.frombuffer(r.stdout[i * sz:(i + 1) * sz], np.uint8).reshape(oh, ow, 3))
            for i in range(len(r.stdout) // sz)]


def _letras_mask(sc):
    """Alfa de la letra sola del cartel en coordenadas del CUADRO, dilatado 3 px (lo saca de los anillos)."""
    m = np.zeros((H, W), bool)
    p = sc.get("letras_png")
    if not (p and Path(p).exists()):
        return m
    from scipy.ndimage import binary_dilation
    a = binary_dilation(np.asarray(Image.open(p).convert("L")) > 64, iterations=3)
    lx, ly = sc.get("letras_xy") or [0, 0]
    ys, xs = slice(max(0, ly), min(H, ly + a.shape[0])), slice(max(0, lx), min(W, lx + a.shape[1]))
    m[ys, xs] = a[ys.start - ly:ys.stop - ly, xs.start - lx:xs.stop - lx]
    return m


def geometria(sc):
    """Máscaras en el cuadro: trazo por lado (del PNG fijo), anillos adentro/afuera por lado. → dict."""
    X0, Y0, X1, Y1 = sc["marco"]
    g, man = float(sc["grosor"]), float(sc["manija"])
    col = _hex(sc["color"])
    png = Image.open(sc["pngs"][-1]).convert("RGBA")
    ox, oy = sc["png_xy"]
    arr = np.asarray(png, np.float64)
    trazo = (arr[..., 3] >= 230) & (np.abs(arr[..., :3] - col).max(axis=2) <= 40)
    yy, xx = np.mgrid[0:H, 0:W]
    full = np.zeros((H, W), bool)
    ys, xs = slice(max(0, oy), min(H, oy + trazo.shape[0])), slice(max(0, ox), min(W, ox + trazo.shape[1]))
    full[ys, xs] = trazo[ys.start - oy:ys.stop - oy, xs.start - ox:xs.stop - ox]
    esq = np.zeros((H, W), bool)
    r = man / 2 + 3
    for cx, cy in ((X0, Y0), (X1, Y0), (X0, Y1), (X1, Y1)):
        esq |= (np.abs(xx - cx) <= r) & (np.abs(yy - cy) <= r)
    full &= ~esq
    letras = _letras_mask(sc)
    d = np.stack([yy - Y0, Y1 - yy, xx - X0, X1 - xx])          # distancia a cada lado (arriba, abajo, izq, der)
    lado = d.argmin(axis=0)
    xin = (xx >= X0 + r) & (xx <= X1 - r)
    yin = (yy >= Y0 + r) & (yy <= Y1 - r)
    bandas = {
        "arriba": (xin & (yy >= Y0 - 7) & (yy < Y0 - 2), xin & (yy >= Y0 + g + 2) & (yy < Y0 + g + 7)),
        "abajo": (xin & (yy > Y1 + 2) & (yy <= Y1 + 7), xin & (yy > Y1 - g - 7) & (yy <= Y1 - g - 2)),
        "izquierda": (yin & (xx >= X0 - 7) & (xx < X0 - 2), yin & (xx >= X0 + g + 2) & (xx < X0 + g + 7)),
        "derecha": (yin & (xx > X1 + 2) & (xx <= X1 + 7), yin & (xx > X1 - g - 7) & (xx <= X1 - g - 2)),
    }
    out = {}
    for i, k in enumerate(("arriba", "abajo", "izquierda", "derecha")):
        out[k] = {"trazo": full & (lado == i), "afuera": bandas[k][0] & ~letras & ~esq, "adentro": bandas[k][1] & ~letras & ~esq}
    return out, col


def contraste_ventana(video, sc, minimo, por_s=4):
    """→ dict(valor, peor, filas, no_se_ve). Lee sólo el recorte de la caja (+10 px), en una pasada."""
    geo, col = geometria(sc)
    todo = np.zeros((H, W), bool)
    for k in geo.values():
        todo |= k["trazo"] | k["afuera"] | k["adentro"]
    ys, xs = np.nonzero(todo)
    x0, y0 = max(0, (int(xs.min()) - 10) & ~1), max(0, (int(ys.min()) - 10) & ~1)
    x1, y1 = min(W, int(xs.max()) + 12), min(H, int(ys.max()) + 12)
    w, h = (x1 - x0) & ~1, (y1 - y0) & ~1
    fps = float(sc.get("fps") or 30.0)
    t0 = float(sc["desde"]) + (int(sc.get("cuadros_pop", 2)) + 0.5) / fps + 0.01
    t1 = sc.get("hasta")
    if t1 is None:
        t1 = duracion(video) or (t0 + 2.0)
    t1 = float(t1) - 0.5 / fps
    if t1 - t0 < 1.0 / fps:
        return {"valor": None, "filas": [f"ventana fija {t0:.2f}-{t1:.2f} s sin cuadros que medir"], "no_se_ve": True, "peor": None}
    cuadros = leer_ventana(video, t0, t1, (x0, y0, w, h), por_s)
    if not cuadros:
        return {"valor": None, "filas": [f"no pude leer {Path(video).name} en {t0:.2f}-{t1:.2f} s"], "no_se_ve": True, "peor": None}
    filas, peor, no_se_ve = [], None, False
    for t, fr in cuadros:
        lu = lum(fr)
        # ±2 px: el overlay animado del cartel puede correr la letra 1 px; se toma el corrimiento donde el trazo calza mejor
        mejor = None
        for dx in range(-2, 3):
            for dy in range(-2, 3):
                hits, n = 0, 0
                for k in geo.values():
                    yy, xx = np.nonzero(k["trazo"][y0:y0 + h, x0:x0 + w])
                    yy, xx = yy + dy, xx + dx
                    ok = (yy >= 0) & (yy < h) & (xx >= 0) & (xx < w)
                    px = fr[yy[ok], xx[ok]].astype(np.float64)
                    hits += int((np.sqrt(((px - col) ** 2).sum(axis=1)) <= 90).sum())
                    n += int(ok.sum())
                f = hits / max(1, n)
                if mejor is None or f > mejor[0]:
                    mejor = (f, dx, dy)
        vis, dx, dy = mejor
        if vis < 0.5:
            no_se_ve = True
            filas.append(f"{t:.2f}s NO SE VE: sólo {100 * vis:.0f} % del trazo con su color ({sc['color']})")
            continue
        lados = []
        for nombre, k in geo.items():
            def _px(m):
                yy, xx = np.nonzero(m[y0:y0 + h, x0:x0 + w])
                yy, xx = yy + dy, xx + dx
                ok = (yy >= 0) & (yy < h) & (xx >= 0) & (xx < w)
                return yy[ok], xx[ok]
            ty, tx = _px(k["trazo"])
            if len(ty) < 10:
                continue
            tpx = fr[ty, tx].astype(np.float64)
            sel = np.sqrt(((tpx - col) ** 2).sum(axis=1)) <= 90
            lt = float(np.median(lu[ty[sel], tx[sel]])) if sel.sum() >= 5 else float(np.median(lu[ty, tx]))
            cs = {}
            for banda in ("adentro", "afuera"):
                by, bx = _px(k[banda])
                if len(by) >= 20:
                    cs[banda] = wcag(lt, float(np.median(lu[by, bx])))
            if cs:
                b = max(cs, key=cs.get)
                lados.append((cs[b], nombre, b, cs))
        if not lados:
            filas.append(f"{t:.2f}s sin anillos medibles")
            continue
        v, nombre, b, cs = min(lados)
        filas.append(f"{t:.2f}s {v:.2f}:1 (peor lado {nombre}: adentro {cs.get('adentro', float('nan')):.2f} · "
                     f"afuera {cs.get('afuera', float('nan')):.2f}) · trazo visible {100 * vis:.0f} %")
        if peor is None or v < peor[0]:
            peor = (v, t, nombre)
    return {"valor": None if peor is None else round(peor[0], 2), "peor": peor, "filas": filas, "no_se_ve": no_se_ve,
            "ventana": [round(t0, 3), round(t1, 3)]}


# ─────────────────────────────── cara ───────────────────────────────
def choca_cara(exterior, cara, lado=0.15, pelo=0.10):
    """`cara` = (x, y, w, h) en px de 1080×1920 → px² de intersección del exterior de la caja con la cara (+lados, +pelo)."""
    x, y, w, h = cara
    fx0, fy0, fx1, fy1 = x - lado * w, y - pelo * h, x + w + lado * w, y + h
    ex0, ey0, ex1, ey1 = exterior
    iw, ih = min(ex1, fx1) - max(ex0, fx0), min(ey1, fy1) - max(ey0, fy0)
    return max(0.0, iw) * max(0.0, ih)


def caras_ventana(video, t0, t1, paso=0.25):
    """[(t, [(x, y, w, h) en 1080×1920])] con YuNet. None si no hay modelo / cv2."""
    try:
        import cv2
    except Exception:  # noqa: BLE001
        return None
    mod = next((m for m in MODELOS if m.exists()), None)
    if mod is None:
        return None
    det = cv2.FaceDetectorYN.create(str(mod), "", (540, 960), 0.7, 0.3, 5000)
    out = []
    for t, fr in leer_ventana(video, t0, t1, (0, 0, W, H), 1.0 / paso, escala=(540, 960)):
        _, cs = det.detect(cv2.cvtColor(np.ascontiguousarray(fr), cv2.COLOR_RGB2BGR))
        out.append((t, [tuple(float(v) * 2 for v in c[:4]) for c in (cs if cs is not None else [])]))
    return out


# ─────────────────────────────── pieza ───────────────────────────────
def _resolver(tanda):
    t = Path(tanda)
    tdir = t if t.is_absolute() else DL / tanda
    if not tdir.is_dir():
        try:
            import tanda_nombre as _TN
            tdir = _TN.dl_dir(tanda)
        except Exception:  # noqa: BLE001
            pass
    return Path(tdir)


def pedidas(ed, pieza):
    """[(nombre del sidecar, opts)] de los carteles de la pieza con `--caja-seleccion`."""
    p, dflt = ed.get(pieza) or {}, ed.get("_default") or {}
    c = p.get("cartel", dflt.get("cartel"))
    out = []
    if isinstance(c, list):
        for i, x in enumerate(c):
            o = str((x or {}).get("opts", "")) if isinstance(x, dict) else ""
            if FLAG.search(o):
                out.append(("final_txt" if i == len(c) - 1 else f"final_txt_{i + 1}", o))
    elif c:
        o = str(p.get("cartel_opts", dflt.get("cartel_opts", "")))
        if FLAG.search(o):
            out.append(("final_txt", o))
    return out


def aplica(edir, ed, pieza):
    """¿El cierre tiene que correr este gate? (pedida en la config o sidecar con caja)."""
    if pedidas(ed or {}, pieza):
        return True
    for f in Path(edir).glob("final_txt*.json"):
        try:
            if "caja_seleccion" in json.loads(f.read_text(encoding="utf-8")):
                return True
        except Exception:  # noqa: BLE001
            pass
    return False


def medir_pieza(tdir, pieza, minimo=None, video=None, base=None):
    C = cfg()
    minimo = float(C["minimo"] if minimo is None else minimo)
    edir = Path(tdir) / pieza / "edit"
    try:
        ed = json.loads((Path(tdir) / "_edicion.json").read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        ed = {}
    res = {"pieza": pieza, "rojo": False, "rojos": [], "avisos": [], "cajas": [], "minimo": minimo}
    ped = pedidas(ed, pieza)
    scs = []
    for f in sorted(edir.glob("final_txt*.json")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            continue
        if "caja_seleccion" in d:
            scs.append((f.stem, d["caja_seleccion"], d))
    if not ped and not scs:
        res["no_aplica"] = True
        return res

    def rojo(m):
        res["rojo"] = True
        res["rojos"].append(m)
    ped_nombres = {n for n, _ in ped}
    vigentes = [s for s in scs if s[0] in ped_nombres]
    for n, _ in ped:
        if n not in {s[0] for s in scs}:
            rojo(f"el cartel con --caja-seleccion ({n}) no dejó la caja en edit/{n}.json: ¿corrió la cadena del paso cartel?")
    for s in scs:
        if s[0] not in ped_nombres:
            res["avisos"].append(f"edit/{s[0]}.json trae una caja que _edicion.json ya no pide (sidecar viejo): no se mide")
    if len(ped) > 1:
        rojo(f"{len(ped)} cajas en la pieza: va en UNA sola palabra de UN cartel (Leandro 29-10 21:1x)")
    otras = sorted(k for k in ed if not k.startswith("_") and k != pieza and isinstance(ed[k], dict) and pedidas(ed, k))
    if otras and ped:
        rojo(f"la caja de selección también está en {', '.join(otras)}: va en UN SOLO VIDEO por renovada (Leandro 29-10 21:1x)")
    vid = Path(video) if video else edir / "final_txt.mp4"
    if not vid.exists():
        rojo(f"falta {vid.name}: no hay dónde medir la caja")
        return res
    bas = Path(base) if base else (edir / "final.mp4" if (edir / "final.mp4").exists() else vid)
    _, av_c = cortes_pieza(edir)
    res["avisos"] += av_c
    for nombre, sc, full in vigentes:
        _abs = lambda p: str(p if Path(p).is_absolute() else edir / p)       # PNG relativos = junto al sidecar
        sc = {**sc, "pngs": [_abs(p) for p in sc.get("pngs") or []]}
        if sc.get("letras_png"):
            sc["letras_png"] = _abs(sc["letras_png"])
        r = {"sidecar": nombre, "palabra": sc.get("palabra"), "token": sc.get("token"), "desde": sc.get("desde"),
             "hasta": sc.get("hasta"), "exterior": sc.get("exterior_max")}
        res["cajas"].append(r)
        etq = f"«{sc.get('token')}» ({nombre}, {float(sc['desde']):.2f}-{'fin' if sc.get('hasta') is None else format(float(sc['hasta']), '.2f')} s)"
        faltan_png = [p for p in (sc.get("pngs") or []) if not Path(p).exists()]
        if faltan_png or not sc.get("pngs"):
            rojo(f"caja {etq}: sin sus PNG en disco ({len(faltan_png)} de {len(sc.get('pngs') or [])})")
            continue
        if not video and vid.stat().st_mtime + 1 < (edir / f"{nombre}.json").stat().st_mtime:
            rojo(f"caja {etq}: {vid.name} es ANTERIOR al cartel con caja (la cadena del paso cartel no terminó)")
        ex = sc.get("exterior_max") or sc.get("exterior")
        if not (ex[0] >= 0 and ex[1] >= 0 and ex[2] <= W and ex[3] <= H):
            rojo(f"caja {etq}: sale del cuadro {ex} (0-{W} × 0-{H}, sin zona segura)")
        if int(sc.get("pisa_letras_px") or 0) > 0:
            rojo(f"caja {etq}: el marco pisa la letra del cartel ({sc['pisa_letras_px']} px) → --caja-seleccion-pad más chico")
        # contraste
        c = contraste_ventana(vid, sc, minimo, int(C.get("muestras_por_s", 4)))
        r["contraste"] = c["valor"]
        r["filas"] = c["filas"]
        if c["no_se_ve"]:
            rojo(f"caja {etq}: NO SE VE en algún instante (el trazo no aparece con su color) → otro color "
                 f"(--caja-seleccion-color) o mirar qué la tapa")
        if c["valor"] is not None and c["valor"] < minimo:
            v, t, lado = c["peor"]
            rojo(f"caja {etq}: contraste del trazo {v:.2f}:1 < {minimo:g}:1 (t={t:.2f}s, lado {lado}) → "
                 + ("--caja-seleccion-sombra si (halo negro detrás del marco) o " if not sc.get("sombra") else "")
                 + "--caja-seleccion-color (más oscuro sobre fondo claro / más claro sobre oscuro)")
        elif c["valor"] is None and not c["no_se_ve"]:
            rojo(f"caja {etq}: contraste sin medir ({'; '.join(c['filas'][:2])})")
        # cara
        t1 = sc.get("hasta")
        t1 = float(t1) if t1 is not None else (duracion(bas) or float(sc["desde"]) + 2.0)
        cz = caras_ventana(bas, float(sc["desde"]), t1)
        if cz is None:
            rojo(f"caja {etq}: cara sin medir (falta cv2 o el modelo YuNet {MODELOS[0].name})")
        else:
            peor_c = max(((choca_cara(ex, f, C["cara_margen_lado"], C["cara_margen_pelo"]), t) for t, fs in cz for f in fs),
                         default=(0.0, None))
            r["cara_px2"] = round(peor_c[0], 1)
            r["caras_muestras"] = len(cz)
            if peor_c[0] > 0:
                rojo(f"caja {etq}: toca la CARA ({peor_c[0]:.0f} px² a t={peor_c[1]:.2f}s; cara +{100 * C['cara_margen_lado']:.0f} % "
                     f"lados, +{100 * C['cara_margen_pelo']:.0f} % pelo) → otra palabra o el cartel del otro lado")
        # cortes
        cr = cortes_dentro(edir, float(sc["desde"]), sc.get("hasta"), float(sc.get("fps") or 30.0))
        r["cortes_dentro"] = cr
        if cr:
            msg = (f"caja {etq}: CRUZA {len(cr)} corte(s) en {', '.join(f'{x:.2f}' for x in cr)} s (regla 29-10 «no cruza un corte») "
                   f"→ --caja-seleccion-desde {cr[-1]:.2f} (aparece en el corte) o --caja-seleccion-hasta {cr[0]:.2f}")
            if str(C.get("cruce_de_corte", "rojo")) == "aviso":
                res["avisos"].append(msg + " [aviso: cruce_de_corte = aviso]")
            else:
                rojo(msg)
    return res


def main():
    ap = argparse.ArgumentParser(description="GATE de la caja de selección del cartel (texto_pantalla --caja-seleccion)")
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--video", default=None, help="medir ESTE mp4 (p. ej. un entregable) en vez de edit/final_txt.mp4")
    ap.add_argument("--base", default=None, help="mp4 para la CARA (default edit/final.mp4)")
    ap.add_argument("--minimo", type=float, default=None, help="contraste mínimo del trazo (default el del json: 3.0)")
    a = ap.parse_args()
    tdir = _resolver(a.tanda)
    if not tdir.is_dir():
        print(f"caja_seleccion {a.tanda} {a.pieza}: ROJO - no encuentro la carpeta de la tanda ({tdir})")
        return 1
    res = medir_pieza(tdir, a.pieza, a.minimo, a.video, a.base)
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1, default=str))
        return 1 if res["rojo"] else 0
    if res.get("no_aplica"):
        print(f"caja_seleccion {tdir.name} {a.pieza}: OK - sin caja de selección (no aplica)")
        return 0
    for r in res["cajas"]:
        print(f"  caja «{r['token']}» {r['sidecar']} · contraste {r.get('contraste')}:1 (mínimo {res['minimo']:g}) · "
              f"cara {r.get('cara_px2', '—')} px² · cortes dentro {r.get('cortes_dentro') or 'ninguno'}")
        for f in r.get("filas") or []:
            print(f"     {f}")
    for av in res["avisos"]:
        print(f"   ~ {av}")
    for m in res["rojos"]:
        print(f"   !! {m}")
    if res["rojo"]:
        print(f"caja_seleccion {tdir.name} {a.pieza}: ROJO ({len(res['rojos'])})")
        return 1
    peor = min((r["contraste"] for r in res["cajas"] if r.get("contraste") is not None), default=None)
    print(f"caja_seleccion {tdir.name} {a.pieza}: OK - {len(res['cajas'])} caja(s), contraste {peor}:1 ≥ {res['minimo']:g}, "
          f"dentro del cuadro, sin cara, sin cortes dentro")
    return 0


if __name__ == "__main__":
    sys.exit(main())
