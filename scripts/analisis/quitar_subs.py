# -*- coding: utf-8 -*-
"""quitar_subs.py — QUITA LOS SUBTÍTULOS QUEMADOS de un anuncio de referencia entero (muchos planos) para reusar sus planos
limpios: OCR arma la máscara del subtítulo cuadro a cuadro → ProPainter rellena SÓLO la franja del texto, PLANO POR PLANO →
se pega con borde suave + el audio original (mismo largo, fps y audio). El original no se toca.

    python scripts/analisis/quitar_subs.py <video> [--salida X.mp4] [--todo-texto] [--paso-ocr 2] [--estilo auto|contorno|caja]
                                             [--sin-verificar] [--seco]

Promovido del prototipo 23-10 (`analisis/bench-local/quitar-subs-veo/`, clips Veo de 8 s con UN plano) el 24-11 (EMMA, 2 refs
Glov). Lo nuevo frente al prototipo:
  · PLANOS: cada plano se rellena por separado (ProPainter no mezcla información entre planos). Cortes = `cortes.json` del
    análisis de referencias si existe (`<dir>/_analisis/_work*/<nombre>/cortes.json`), si no `verificar/limites_plano.detectar`;
    más un detector propio de saltos (unión: un corte de más no daña, uno de menos mezcla planos).
  · ESTILO del subtítulo calibrado por video, no por ancho: `contorno` = letra blanca pura con contorno/sombra oscura (la
    etiqueta del envase es texto oscuro sobre rosa/blanco → no pasa) · `caja` = letra oscura en caja clara. Semillas = renglones
    centrados y de alto de subtítulo; el estilo que domina en las semillas fija el estilo, el alto de letra (±) y si va en
    MAYÚSCULAS. Una PALABRA SUELTA del mismo estilo y alto es subtítulo (el filtro ≥ 25 % del ancho del prototipo la perdía);
    la palabra «apagada» del karaoke (gris) entra si está pegada a un renglón de subtítulo del mismo cuadro.
  · Video entero sin reventar RAM: 2 decodificaciones en streaming (OCR; relleno plano a plano) — nunca el video entero en RAM.
  · Candado de GPU del sistema (`comun/gpu_lock.gpu`) en cada llamada a ProPainter.
  · Se VERIFICA solo (salvo `--sin-verificar`): OCR del limpio con la MISMA calibración → cuadros con subtítulo antes/después y
    lecturas de otros textos (etiquetas) antes/después. Todo queda en `<salida>.json`.

Flags: --salida (default `<dir>/_sin_subs/<nombre>.mp4`) · --todo-texto (borra TODO texto que lee el OCR, etiquetas incluidas;
por defecto sólo subtítulos, el resto se LISTA en el json) · --paso-ocr N (OCR cada N cuadros; máscara ±N) · --estilo ·
--sin-verificar · --seco (sólo OCR + calibración + lista de textos, sin rellenar).
Intérpretes: corre con `.venv-voz` (rapidocr + cv2; se relanza solo) y llama a ProPainter con `.venv-bench` (torch cu124).

Trampas (medidas): 1) una franja con todos los textos no entra en 8 GB → una franja por grupo de renglones y por plano, alto
≤ TOPE_FRANJA_PX (×720/ancho) 2) plano de < 5 cuadros: ProPainter necesita flujo → relleno espacial (cv2 TELEA), queda listado
3) Gemma con una pregunta que avisa «se borró algo» dice «se nota» siempre: control a ciegas 4) relleno sobre cara/boca que
nunca se vio sin texto puede manchar: el json lista los planos con relleno sobre piel para no reusarlos.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
sys.path.insert(0, str(RAIZ / "scripts"))
sys.path.insert(0, str(RAIZ))
from interprete import asegurar  # noqa: E402

asegurar("rapidocr_onnxruntime", "cv2", "scipy")
import cv2  # noqa: E402
import numpy as np  # noqa: E402
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402

PROP = RAIZ / ".venv-inpaint" / "ProPainter"
PY_BENCH = RAIZ / ".venv-bench" / "Scripts" / "python.exe"
TOPE_FRANJA_PX = 360          # alto máx. de franja a 720 de ancho (trampa 2 del prototipo: 680 px no entra en 8 GB)
MIN_CUADROS_PP = 5            # menos cuadros en un plano → relleno espacial
SALTO_CORTE = 38.0            # diferencia media de gris 64×36 entre cuadros que es un corte seco seguro

# --- rasgos de una caja de OCR -------------------------------------------------------------------------------------------


def rasgos(g, S, caja, txt, sc, W, H):
    """Rasgos de estilo de una caja de texto (coordenadas en el cuadro completo). g = gris, S = saturación HSV."""
    xs = [p[0] for p in caja]; ys = [p[1] for p in caja]
    x0, x1 = max(0, int(min(xs))), min(W, int(max(xs)) + 1)
    y0, y1 = max(0, int(min(ys))), min(H, int(max(ys)) + 1)
    h = max(1, y1 - y0)
    gr, sr = g[y0:y1, x0:x1], S[y0:y1, x0:x1]
    vw = (gr >= 225) & (sr < 40)                        # blanco PURO (letra de subtítulo o caja); el envase rosa no llega
    k = max(2, h // 8)
    dil = cv2.dilate(vw.astype(np.uint8), np.ones((2 * k + 1, 2 * k + 1), np.uint8)) > 0
    anillo = dil & ~vw
    ring = float(gr[anillo].mean()) if anillo.any() else -1.0   # lo que rodea al blanco: contorno oscuro / letra oscura
    m = int(0.5 * h)
    X0, X1, Y0, Y1 = max(0, x0 - m), min(W, x1 + m), max(0, y0 - m // 2), min(H, y1 + m // 2)
    alrededor = np.ones((Y1 - Y0, X1 - X0), bool); alrededor[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] = False
    blanco = (g[Y0:Y1, X0:X1] >= 215) & (S[Y0:Y1, X0:X1] < 40)
    cajaw = float(blanco[alrededor].mean()) if alrededor.any() else 0.0
    letras = [c for c in txt if c.isalpha()]
    return dict(x0=x0, x1=x1, y0=y0, y1=y1, h=h / H, w=(x1 - x0) / W, xc=(x0 + x1) / 2 / W, yc=(y0 + y1) / 2 / H,
                sc=float(sc), vw=float(vw.mean()), ring=ring, cajaw=cajaw, dark=float((gr < 80).mean()),
                may=(sum(c.isupper() for c in letras) / len(letras)) if letras else 1.0, txt=txt)


def estilo_de(r):
    """'contorno' (letra blanca pura con contorno/sombra oscura) · 'caja' (letra oscura en caja clara) · None."""
    if r["vw"] >= 0.5 and 0 <= r["ring"] <= 80 and r["dark"] >= 0.12 and r["cajaw"] >= 0.25:
        return "caja"
    # anillo ≤ 170 (no 150): sobre el envase rosa claro el contorno fino se mezcla con el fondo (glov1 «WITH BLACK» 158);
    # las etiquetas que llegan a 172 miden el doble de alto y las corta el alto de letra
    if 0.12 <= r["vw"] < 0.5 and 0 <= r["ring"] <= 170:
        return "contorno"
    return None


def calibrar(lecturas, forzar=None):
    """Del total de lecturas: estilo dominante, alto de letra y MAYÚSCULAS del subtítulo de ESTE video."""
    semillas = [r for rs in lecturas.values() for r in rs
                if r["sc"] >= 0.8 and r["w"] >= 0.15 and abs(r["xc"] - 0.5) <= 0.15 and 0.015 <= r["h"] <= 0.07]
    votos = Counter(estilo_de(r) for r in semillas if estilo_de(r))
    if not votos:
        return None
    est = forzar or votos.most_common(1)[0][0]
    del_estilo = [r for r in semillas if estilo_de(r) == est]
    if not del_estilo:
        return None
    hs = float(np.median([r["h"] for r in del_estilo]))
    may = float(np.mean([r["may"] >= 0.8 for r in del_estilo]))
    return dict(estilo=est, h=hs, mayusculas=may >= 0.85, n_semillas=len(del_estilo), votos=dict(votos),
                y_mediana=float(np.median([r["yc"] for r in del_estilo])))


def es_sub(r, cal):
    if r["sc"] < 0.5 or not (0.7 * cal["h"] <= r["h"] <= 1.5 * cal["h"]):
        return False
    if cal["mayusculas"] and r["may"] < 0.8:
        return False
    if estilo_de(r) == cal["estilo"]:
        return True
    # caja de lugar fijo (4387 «done right,» 68,3 s, 1.er cuadro del plano: la caja blanca todavía entrando no pasa el estilo):
    # en el renglón calibrado y centrada = subtítulo. Las etiquetas/infografías caen fuera del centro o a otra altura.
    if cal["estilo"] == "caja":
        return abs(r["yc"] - cal.get("y_mediana", -1)) <= 0.02 and abs(r["xc"] - 0.5) <= 0.1 and r["h"] <= 1.3 * cal["h"]
    # contorno sobre fondo CLARO (glov1 «BY UP TO 30%», «THAT» sobre el envase rosa): el fondo claro cuenta como blanco puro
    # (vw hasta 0,6) y aclara el anillo (hasta 176). La etiqueta «BEAUTY» del envase mide anillo 183-188 → queda afuera.
    return cal["estilo"] == "contorno" and 0.12 <= r["vw"] < 0.65 and 0 <= r["ring"] <= 178


def clasificar(rs, cal, todo=False):
    """-> (subtítulos, otros) de UN cuadro. Palabra pegada (mismo alto, contigua) a un renglón de subtítulo = subtítulo
    (karaoke: la palabra «apagada» todavía gris no tiene el blanco puro)."""
    if cal is None:
        return ([r for r in rs if r["sc"] >= 0.6] if todo else []), ([] if todo else list(rs))
    subs = [r for r in rs if es_sub(r, cal)]
    cambio = True
    while cambio:
        cambio = False
        for r in rs:
            if r in subs or r["sc"] < 0.5 or not (0.7 * cal["h"] <= r["h"] <= 1.5 * cal["h"]):
                continue
            if cal["mayusculas"] and r["may"] < 0.8:
                continue
            hp = cal["h"]
            for s in subs:
                mismo_renglon = min(r["y1"], s["y1"]) - max(r["y0"], s["y0"]) > 0.5 * min(r["y1"] - r["y0"], s["y1"] - s["y0"])
                hueco_v = max(r["y0"], s["y0"]) - min(r["y1"], s["y1"])
                solapa_x = min(r["x1"], s["x1"]) - max(r["x0"], s["x0"]) > 0
                cerca_x = max(r["x0"], s["x0"]) - min(r["x1"], s["x1"]) < 1.5 * hp * (s["y1"] - s["y0"]) / max(1e-6, s["h"])
                if (mismo_renglon and cerca_x) or (solapa_x and hueco_v <= 0.6 * (s["y1"] - s["y0"])):
                    subs.append(r); cambio = True
                    break
    otros = [r for r in rs if r not in subs]
    if todo:
        subs += [r for r in otros if r["sc"] >= 0.6]
        otros = []
    return subs, otros


def mismo_lugar(r, s):
    """Mismo renglón (≥ 50 % del alto menor) y se tocan en x."""
    return (min(r["y1"], s["y1"]) - max(r["y0"], s["y0"]) > 0.5 * min(r["y1"] - r["y0"], s["y1"] - s["y0"])
            and min(r["x1"], s["x1"]) - max(r["x0"], s["x0"]) > 0)


def mismo_renglon(r, s):
    """Subtítulo palabra por palabra: la palabra siguiente cae en el MISMO renglón pero en otra x; alto parecido (≤ 20 %)
    para no tomar una etiqueta de letra más grande que justo quede a esa altura."""
    return (min(r["y1"], s["y1"]) - max(r["y0"], s["y0"]) > 0.5 * min(r["y1"] - r["y0"], s["y1"] - s["y0"])
            and 0.8 <= r["h"] / max(s["h"], 1e-6) <= 1.2)


def vecinos_temporales(subs_c, otros_c, cal, pl_de, paso, alcance=2):
    """Palabra con alto (y MAYÚSCULAS) de subtítulo que NO pasó el estilo en este cuadro pero ocupa el lugar de un subtítulo en
    un cuadro OCR vecino (±alcance lecturas, MISMO plano) = subtítulo (letra sobre fondo claro, borde de animación, karaoke).
    Una sola pasada sobre lo clasificado por estilo: no encadena (una etiqueta no se «contagia»)."""
    if cal is None:
        return 0
    base = {i: list(s) for i, s in subs_c.items()}
    n = 0
    for i, otros in otros_c.items():
        mover = []
        for r in otros:
            if r["sc"] < 0.5 or not (0.7 * cal["h"] <= r["h"] <= 1.5 * cal["h"]) or (cal["mayusculas"] and r["may"] < 0.8):
                continue
            for k in range(1, alcance + 1):
                if any(pl_de.get(j) == pl_de.get(i) and any(mismo_lugar(r, s) or mismo_renglon(r, s) for s in base.get(j, []))
                       for j in (i - k * paso, i + k * paso)):
                    mover.append(r); break
        for r in mover:
            otros.remove(r); subs_c[i].append(r); n += 1
    return n


def rect_mascara(r, cal, g, S, W, H):
    """Rectángulo a rellenar: contorno/sombra (contorno) o la caja clara entera (caja)."""
    h = r["y1"] - r["y0"]
    if cal and cal["estilo"] == "caja":
        x0, x1, y0, y1 = r["x0"], r["x1"], r["y0"], r["y1"]
        blanco = (g >= 215) & (S < 40)
        for _ in range(int(1.2 * h)):          # crecer mientras el borde de afuera siga siendo caja clara
            if x0 > 0 and blanco[y0:y1, x0 - 1].mean() >= 0.5: x0 -= 1
            else: break
        for _ in range(int(1.2 * h)):
            if x1 < W and blanco[y0:y1, x1].mean() >= 0.5: x1 += 1
            else: break
        for _ in range(int(0.8 * h)):
            if y0 > 0 and blanco[y0 - 1, x0:x1].mean() >= 0.5: y0 -= 1
            else: break
        for _ in range(int(0.8 * h)):
            if y1 < H and blanco[y1, x0:x1].mean() >= 0.5: y1 += 1
            else: break
        p = 3 + int(0.1 * h)
        return max(0, x0 - p), min(W, x1 + p), max(0, y0 - p), min(H, y1 + p)
    px, py = int(0.6 * h) + 2, int(0.4 * h) + 2
    return max(0, r["x0"] - px), min(W, r["x1"] + px), max(0, r["y0"] - py), min(H, r["y1"] + py)


# --- video ------------------------------------------------------------------------------------------------------------------


def probe(src):
    i = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                            "stream=width,height,r_frame_rate", "-of", "json", str(src)],
                                           **kwargs_sin_ventana()))["streams"][0]
    a, b = i["r_frame_rate"].split("/")
    return i["width"], i["height"], i["r_frame_rate"], float(a) / float(b)


def cuadros(src, W, H):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(src), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE, **kwargs_sin_ventana())
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.stdout.close(); p.wait()


def pasada_ocr(src, W, H, paso):
    """OCR cada `paso` cuadros (rasgos sobre el cuadro completo) + diferencia entre cuadros para cortes. -> (lecturas, difs, n)"""
    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR()
    esc = min(1.0, 720.0 / W)                       # 1080p → OCR a 720 de ancho; las letras de subtítulo sobran
    lecturas, difs, prev, n = {}, [], None, 0
    for i, f in enumerate(cuadros(src, W, H)):
        n = i + 1
        chico = cv2.resize(cv2.cvtColor(f, cv2.COLOR_RGB2GRAY), (64, 36), interpolation=cv2.INTER_AREA).astype(np.float32)
        difs.append(0.0 if prev is None else float(np.abs(chico - prev).mean())); prev = chico
        if i % paso:
            continue
        fo = f if esc == 1.0 else cv2.resize(f, (int(W * esc), int(H * esc)), interpolation=cv2.INTER_AREA)
        res = None
        for _ in range(3):                          # trampa 4 del prototipo: «bad allocation» con poca RAM = pico, reintentar
            try:
                res, _t = ocr(fo[:, :, ::-1]); break
            except Exception as e:  # noqa: BLE001
                print(f"  ! OCR cuadro {i}: {e} · reintento", flush=True); time.sleep(2)
        g = cv2.cvtColor(f, cv2.COLOR_RGB2GRAY); S = cv2.cvtColor(f, cv2.COLOR_RGB2HSV)[..., 1]
        lecturas[i] = [rasgos(g, S, [[p[0] / esc, p[1] / esc] for p in caja], txt, sc, W, H) for caja, txt, sc in (res or [])]
    return lecturas, difs, n


def ocr_con_cache(src, W, H, paso, cache):
    """`--ocr-cache x.json`: la 1.ª pasada (7 min en 60-90 s de video) se guarda y se reusa si el video y el paso no cambiaron
    (afinar la clasificación con `--seco` sin volver a leer)."""
    firma = [str(Path(src).resolve()), Path(src).stat().st_size, int(Path(src).stat().st_mtime), paso]
    if cache and Path(cache).exists():
        d = json.loads(Path(cache).read_text(encoding="utf-8"))
        if d.get("firma") == firma:
            return {int(k): v for k, v in d["lecturas"].items()}, d["difs"], d["n"], True
    lect, difs, n = pasada_ocr(src, W, H, paso)
    if cache:
        Path(cache).write_text(json.dumps(dict(firma=firma, lecturas=lect, difs=difs, n=n), default=float), encoding="utf-8")
    return lect, difs, n, False


def cortes_cache(src):
    for c in sorted(Path(src).parent.glob(f"_analisis/_work*/{Path(src).stem}/cortes.json")):
        try:
            return [float(t) for t in json.loads(c.read_text(encoding="utf-8"))["cortes"]], str(c)
        except Exception:  # noqa: BLE001
            continue
    return None, None


def planos(src, n, fps, difs):
    ts, fuente = cortes_cache(src)
    if ts is None:
        try:
            sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
            from limites_plano import detectar
            ts, fuente = [float(e["t"]) for e in detectar(str(src))], "limites_plano.detectar"
        except Exception as e:  # noqa: BLE001
            ts, fuente = [], f"sin detector ({e})"
    idx = {int(round(t * fps)) for t in ts}
    med = float(np.median(difs[1:])) if len(difs) > 2 else 0.0
    propios = {i for i, d in enumerate(difs) if i and d >= max(SALTO_CORTE, 6 * med)}
    idx = sorted(i for i in idx | propios if 0 < i < n)
    lim = [0] + idx + [n]
    return [(a, b) for a, b in zip(lim, lim[1:]) if b > a], fuente, sorted(propios - set(int(round(t * fps)) for t in ts))


# --- relleno -----------------------------------------------------------------------------------------------------------------


def franjas(filas, H, W, margen):
    """Grupos de renglones con texto → franjas (y0, y1) con contexto, alto múltiplo de 8 y ≤ tope de VRAM."""
    tope = int(TOPE_FRANJA_PX * 720 / W) // 8 * 8
    grupos = np.split(filas, np.where(np.diff(filas) > margen)[0] + 1) if len(filas) else []
    out = []
    for gr in grupos:
        r0, r1 = int(gr[0]), int(gr[-1]) + 1
        util = max(8, tope - 2 * margen)
        for a in range(r0, r1, util):
            b = min(r1, a + util)
            y0 = max(0, a - margen); y1 = min(H, b + margen)
            h8 = max(8, ((y1 - y0) // 8) * 8)
            if a - y0 >= (y1 - y0) - h8:     # recortar el sobrante arriba (hay contexto) o abajo, nunca filas con texto
                y0 = y1 - h8
            else:
                y1 = y0 + h8
            out.append((y0, y1, a, b))
    return out


def propainter(fr, mk, tmp, gpu_quien, sub_len=30):
    """ProPainter sobre una franja (fr: [n,h,W,3] rgb · mk: [n,h,W] bool) -> rellenado [n,h,W,3]."""
    from comun.gpu_lock import gpu
    n, h, W, _ = fr.shape
    d = Path(tempfile.mkdtemp(prefix="pp_", dir=tmp)); (d / "f").mkdir(); (d / "m").mkdir()
    for i in range(n):
        cv2.imwrite(str(d / "f" / f"{i:05d}.png"), fr[i][:, :, ::-1])
        cv2.imwrite(str(d / "m" / f"{i:05d}.png"), (mk[i] * 255).astype(np.uint8))
    cmd = [str(PY_BENCH), "inference_propainter.py", "-i", str(d / "f"), "-m", str(d / "m"), "-o", str(d / "out"), "--fp16",
           "--subvideo_length", str(sub_len), "--neighbor_length", "10", "--ref_stride", "10", "--save_frames",
           "--width", str(W), "--height", str(h)]
    with gpu(gpu_quien):
        r = subprocess.run(cmd, cwd=PROP, capture_output=True, text=True, **kwargs_sin_ventana())
    outf = sorted((d / "out").rglob("frames/*.png"))
    if r.returncode or len(outf) != n:
        raise RuntimeError(f"ProPainter rc={r.returncode} devolvió {len(outf)}/{n} cuadros: {(r.stderr or '')[-600:]}")
    res = np.stack([cv2.imread(str(p))[:, :, ::-1] for p in outf])
    shutil.rmtree(d, ignore_errors=True)
    return res


def pegar(orig, rell, mk):
    """Pega el relleno sólo dentro de la máscara, con borde suave."""
    peso = cv2.GaussianBlur(cv2.dilate(mk.astype(np.uint8) * 255, np.ones((5, 5), np.uint8)), (0, 0), 3).astype(np.float32) / 255
    w = peso[..., None]
    return np.clip(np.round(orig * (1 - w) + rell * w), 0, 255).astype(np.uint8)


def piel(fr):
    """Fracción de piel (YCrCb) — para avisar relleno sobre cara/manos."""
    ycc = cv2.cvtColor(fr, cv2.COLOR_RGB2YCrCb)
    return ((ycc[..., 1] >= 135) & (ycc[..., 1] <= 175) & (ycc[..., 2] >= 85) & (ycc[..., 2] <= 135))


# --- otros textos -------------------------------------------------------------------------------------------------------------


def norm(t):
    return re.sub(r"[^A-Z0-9]", "", t.upper())


def agrupar_otros(otros_por_cuadro, pl, fps, min_lect=2):
    """Otros textos (no subtítulo) agrupados por plano + lugar: [{t0,t1,x,y,texto,n}]."""
    pl_de = {}
    for k, (a, b) in enumerate(pl):
        for i in range(a, b):
            pl_de[i] = k
    g = defaultdict(list)
    for i, rs in otros_por_cuadro.items():
        for r in rs:
            if r["sc"] < 0.75 or len(norm(r["txt"])) < 2:
                continue
            g[(pl_de.get(i, -1), round(r["xc"] * 5), round(r["yc"] * 8))].append((i, r))
    out = []
    for (k, _, _), v in g.items():
        if len(v) < min_lect:
            continue
        txt = Counter(r["txt"] for _, r in v).most_common(1)[0][0]
        out.append(dict(t0=round(min(i for i, _ in v) / fps, 2), t1=round(max(i for i, _ in v) / fps, 2), plano=k,
                        x=round(float(np.mean([r["xc"] for _, r in v])), 2), y=round(float(np.mean([r["yc"] for _, r in v])), 2),
                        h=round(float(np.mean([r["h"] for _, r in v])), 3), texto=txt, n=len(v)))
    return sorted(out, key=lambda o: (o["t0"], o["y"]))


def clasificar_todo(lect, cal, todo, pl_de, paso):
    subs_c, otros_c = {}, {}
    for i, rs in lect.items():
        subs_c[i], otros_c[i] = clasificar(rs, cal, todo)
    vecinos_temporales(subs_c, otros_c, cal, pl_de, paso)
    return subs_c, otros_c


def comparar(lect_a, lect_b, cal, todo, pl_de, paso):
    """Cuadros con subtítulo antes/después (misma clasificación) + cuadros donde el OCR del limpio lee CUALQUIER texto en el
    lugar de un subtítulo de antes (resto) + lecturas de otros textos (etiquetas) conservadas."""
    sub_a = sub_b = con_resto = 0
    otros_a = otros_b = 0
    restos = []
    sa_c, oa_c = clasificar_todo(lect_a, cal, todo, pl_de, paso)
    sb_c, _ = clasificar_todo(lect_b, cal, todo, pl_de, paso)
    for i, ra in lect_a.items():
        rb = lect_b.get(i, [])
        sa, oa, sb = sa_c[i], oa_c[i], sb_c.get(i, [])
        sub_a += bool(sa); sub_b += bool(sb)
        quedan = [q for q in rb if q["sc"] >= 0.5 and any(mismo_lugar(q, s) for s in sa)]
        con_resto += bool(quedan)
        if sb or quedan:
            restos.append((i, sorted({r["txt"] for r in sb + quedan})))
        oa = [r for r in oa if r["sc"] >= 0.75 and len(norm(r["txt"])) >= 2]
        otros_a += len(oa)
        for r in oa:      # ¿la misma lectura sigue en el limpio? (mismo lugar ± medio alto, texto parecido)
            if any(abs(q["yc"] - r["yc"]) < r["h"] and abs(q["xc"] - r["xc"]) < 0.06 and
                   (norm(q["txt"])[:4] == norm(r["txt"])[:4] or norm(r["txt"]) in norm(q["txt"])) for q in rb):
                otros_b += 1
    return dict(cuadros_ocr=len(lect_a), cuadros_con_sub_antes=sub_a, cuadros_con_sub_despues=sub_b,
                cuadros_con_texto_en_lugar_de_sub=con_resto, otros_lecturas_antes=otros_a,
                otros_lecturas_conservadas=otros_b, restos=restos[:40])


# --- principal ------------------------------------------------------------------------------------------------------------------


def main():
    ap = argparse.ArgumentParser(description="Quita los subtítulos quemados de un anuncio de referencia (OCR + ProPainter por plano)")
    ap.add_argument("video")
    ap.add_argument("--salida")
    ap.add_argument("--todo-texto", action="store_true", help="borra TODO texto que lee el OCR (etiquetas incluidas)")
    ap.add_argument("--paso-ocr", type=int, default=2)
    ap.add_argument("--estilo", choices=["auto", "contorno", "caja"], default="auto")
    ap.add_argument("--sin-verificar", action="store_true")
    ap.add_argument("--seco", action="store_true", help="sólo OCR + calibración + lista de textos, sin rellenar")
    ap.add_argument("--ocr-cache", help="json donde guardar/reusar la 1.ª pasada de OCR (afinar con --seco sin releer)")
    a = ap.parse_args()
    src = Path(a.video).resolve()
    dst = Path(a.salida).resolve() if a.salida else src.parent / "_sin_subs" / src.name
    if dst == src:
        sys.exit("!! la salida pisa el original")
    dst.parent.mkdir(parents=True, exist_ok=True)
    W, H, fps_s, fps = probe(src)
    T = {}
    t0 = time.time()
    lect, difs, n, de_cache = ocr_con_cache(src, W, H, a.paso_ocr, a.ocr_cache)
    T["ocr_s"] = round(time.time() - t0, 1)
    if de_cache:
        print(f"OCR de la cache {a.ocr_cache}", flush=True)
    cal = calibrar(lect, None if a.estilo == "auto" else a.estilo)
    if cal is None and not a.todo_texto:
        sys.exit("!! no encontré renglones con estilo de subtítulo (probá --estilo o --todo-texto)")
    pl, fuente_cortes, propios = planos(src, n, fps, difs)
    pl_de = {i: k for k, (x, y) in enumerate(pl) for i in range(x, y)}
    subs_c, otros_c = clasificar_todo(lect, cal, a.todo_texto, pl_de, a.paso_ocr)
    con_sub = sum(1 for s in subs_c.values() if s)
    print(f"{src.name}: {W}x{H} {fps:.3f} fps {n} cuadros · OCR {len(lect)} cuadros en {T['ocr_s']} s · estilo {cal and cal['estilo']} "
          f"(letra {cal and round(cal['h'] * H)} px, mayúsculas {cal and cal['mayusculas']}, votos {cal and cal['votos']}) · "
          f"subtítulo en {con_sub}/{len(lect)} cuadros OCR · {len(pl)} planos (cortes: {fuente_cortes}; +{len(propios)} propios)",
          flush=True)
    otros = agrupar_otros(otros_c, pl, fps)
    inf = dict(video=str(src), salida=str(dst), W=W, H=H, fps=fps_s, cuadros=n, calibracion=cal, todo_texto=a.todo_texto,
               paso_ocr=a.paso_ocr, cortes_fuente=fuente_cortes, cortes_propios=propios,
               planos=[[round(x / fps, 3), round(y / fps, 3)] for x, y in pl], otros_textos=otros, tiempos=T,
               cuadros_sub={str(i): " / ".join(r["txt"] for r in s) for i, s in sorted(subs_c.items()) if s})
    json_out = dst.with_suffix(".json")
    if a.seco:
        json_out.write_text(json.dumps(inf, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"seco → {json_out}")
        return

    # --- relleno plano a plano (2.ª decodificación, en streaming) ---
    t0 = time.time()
    tmp = Path(tempfile.mkdtemp(prefix="qsubs_"))
    margen = max(48, int(64 * W / 720))
    d = a.paso_ocr
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", fps_s,
                            "-i", "-", "-i", str(src), "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14",
                            "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", str(dst)],
                           stdin=subprocess.PIPE, **kwargs_sin_ventana())
    gen = cuadros(src, W, H)
    planos_inf, rects = [], {}
    try:
        for k, (pa, pb) in enumerate(pl):
            fr = np.stack([next(gen) for _ in range(pb - pa)]).copy()
            nf = len(fr)
            mk = np.zeros((nf, H, W), bool)
            for j in range(nf):
                i = pa + j
                for io in range(i - d, i + d + 1):      # ±paso: la entrada/salida animada que el OCR no lee
                    for q, r in enumerate(subs_c.get(io, [])):
                        if (io, q) not in rects:        # la caja se mide sobre el cuadro del OCR (o el actual si es de otro plano)
                            fm = fr[io - pa] if pa <= io < pb else fr[j]
                            rects[(io, q)] = rect_mascara(r, cal, cv2.cvtColor(fm, cv2.COLOR_RGB2GRAY),
                                                          cv2.cvtColor(fm, cv2.COLOR_RGB2HSV)[..., 1], W, H)
                        x0, x1, y0, y1 = rects[(io, q)]
                        mk[j, y0:y1, x0:x1] = True
            info = dict(plano=k, t0=round(pa / fps, 2), t1=round(pb / fps, 2), cuadros=nf,
                        cuadros_con_mascara=int(mk.any(axis=(1, 2)).sum()), franjas=[], metodo=None, piel_en_mascara=0.0)
            if mk.any():
                filas = np.where(mk.any(axis=(0, 2)))[0]
                fj = franjas(filas, H, W, margen)
                pielm = []
                for (y0, y1, r0, r1) in fj:
                    m2 = np.zeros((nf, y1 - y0, W), bool)
                    m2[:, r0 - y0:r1 - y0] = mk[:, r0:r1]
                    if not m2.any():
                        continue
                    t1 = time.time()
                    if nf >= MIN_CUADROS_PP:
                        rell = propainter(fr[:, y0:y1], m2, tmp, f"quitar_subs {src.stem} plano {k}")
                        info["metodo"] = "propainter"
                    else:
                        rell = np.stack([cv2.inpaint(fr[j, y0:y1], m2[j].astype(np.uint8) * 255, 5, cv2.INPAINT_TELEA)
                                         for j in range(nf)])
                        info["metodo"] = "telea (plano corto)"
                    for j in range(nf):
                        if m2[j].any():
                            pielm.append(float(piel(fr[j, y0:y1])[m2[j]].mean()))
                            fr[j, y0:y1] = pegar(fr[j, y0:y1], rell[j], m2[j])
                    info["franjas"].append([y0, y1, round(time.time() - t1, 1)])
                info["piel_en_mascara"] = round(float(np.mean(pielm)), 2) if pielm else 0.0
                print(f"  plano {k:2d} {info['t0']:6.2f}-{info['t1']:6.2f} s · {info['cuadros_con_mascara']}/{nf} cuadros con texto · "
                      f"{len(info['franjas'])} franja(s) {[f[:2] for f in info['franjas']]} · {info['metodo']} · "
                      f"piel {info['piel_en_mascara']:.0%}", flush=True)
            planos_inf.append(info)
            enc.stdin.write(fr.tobytes())
    finally:
        enc.stdin.close(); enc.wait()
        shutil.rmtree(tmp, ignore_errors=True)
    T["relleno_s"] = round(time.time() - t0, 1)
    inf["planos"] = planos_inf
    inf["planos_piel"] = [dict(t0=p["t0"], t1=p["t1"], piel=p["piel_en_mascara"]) for p in planos_inf if p["piel_en_mascara"] >= 0.25]
    print(f"relleno {T['relleno_s']} s → {dst}", flush=True)

    if not a.sin_verificar:
        t0 = time.time()
        lect_b, _, n_b = pasada_ocr(dst, W, H, a.paso_ocr)
        T["verificar_s"] = round(time.time() - t0, 1)
        v = comparar(lect, lect_b, cal, a.todo_texto, pl_de, a.paso_ocr)
        v["cuadros_salida"] = n_b
        inf["verificacion"] = v
        print(f"VERIFICADO: subtítulo en {v['cuadros_con_sub_antes']} → {v['cuadros_con_sub_despues']} cuadros OCR · texto en el "
              f"lugar de un subtítulo: {v['cuadros_con_texto_en_lugar_de_sub']} cuadros · otros textos "
              f"{v['otros_lecturas_conservadas']}/{v['otros_lecturas_antes']} lecturas conservadas · cuadros {n} → {n_b}"
              + (f" · RESTOS: {v['restos'][:6]}" if v["restos"] else ""), flush=True)
    T["total_s"] = round(sum(x for x in T.values()), 1)
    json_out.write_text(json.dumps(inf, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"informe → {json_out}")


if __name__ == "__main__":
    main()
