# -*- coding: utf-8 -*-
"""emoji_sticker.py — STICKER / EMOJI 3D que entra EN la palabra que lo justifica (XCEPTION 17-11, P3 STICKERS-CHIPS: E01 · C02;
entradas I01 «desde abajo con blur» e I03 «sube+opacidad»). Regla 17-11 (Leandro): un recurso de énfasis entra POR LO QUE SE DICE,
nunca por ritmo, densidad ni cuota: cada sticker lleva `por` = las palabras TEXTUALES del guión que lo piden (lo elige quien lee el
guión; `--sugerir` sólo imprime candidatas); dos elementos a < 2 s → AVISO anti-spam.

    python -P scripts/componer/emoji_sticker.py <edit/> [--sticker EMOJI "PALABRAS[#n]"]... [--pos auto|sup-der|…|x,y]
        [--ancho 14] [--entrada pop|resorte|sube|sube_blur|seco] [--dura efimero|frase|fin|<s>] [--retraso 0] [--borde 0]
        [--video <edit>/final.mp4] [--sin-medir] [--probar] [--sugerir] [--out <edit>/stickers.json]
    python -P scripts/componer/emoji_sticker.py <edit/> --aplicar --video IN.mp4 --out-video OUT.mp4 [--forzar]

Sin --sticker lee `_edicion.json[adN].stickers`: [{"emoji": "oreja", "por": "oído sensible", "n"?, "pos"?, "ancho"?, "entrada"?,
"dura"?, "retraso"?, "borde"?}]. EMOJI = nombre de `recursos/emoji3d/` (oreja, campana, durmiendo, luna, silencio…) o un .png RGBA.
C02 (emoji suelto al final del renglón de un cartel) = un sticker con `pos` «x,y» y `ancho` chico (el alto del texto).

Qué hace: resuelve el ancla contra timeline.json (no está → ERROR con parecidas · repetida → ERROR con candidatas, elegir «texto#n»);
entra a la grilla en la 1.ª palabra (+ retraso 0-1 s), dura 1,5 s / la oración / hasta el fin; MIDE sobre el video (default
<edit>/final.mp4, tiene que ser 1080x1920) la cara (zonas: YuNet + cajas_de_cara, la definición del gate texto_vs_cara_final), el
PRODUCTO (zonas NO lo ve: YOLO COCO bottle/cup/vase, el gotero Mentra sale «bottle»), el texto quemado (|final − av_nosubs|) y los
otros elementos de stickers.json; `pos` auto = la 1.ª libre, `pos` dada que tapa algo → ERROR «tapa la cara / el producto». Sin
video → AVISO «no medí». Escribe `<edit>/stickers/<…>.mov` (ProRes 4444 con alfa, lienzo justo, round(dura·fps) cuadros: la entrada,
quieto, y la salida) y FUSIONA `<edit>/stickers.json` (regenera sólo sus entradas `_por` emoji_sticker; las de chip_pildora quedan).
Cada entrada trae `post_fx` = el paso `overlay_card` de post_fx.json (overlay_alfa.py imagen/desde/hasta/x/y) para el coordinador.
`--aplicar` encadena overlay_alfa.py con TODAS las entradas de stickers.json (stickers y chips) sobre --video → --out-video.

Curvas de entrada: SÓLO `scripts/comun/decisiones/entradas.json` por `comun/entradas.py` (pop = overlay_pop 4 cuadros sin rebote,
resorte = overlay_resorte, sube = overlay_sube, sube_blur = overlay_sube_blur). Medidas y posiciones: `decisiones/stickers.json`.
Sin caja (el sticker es el dibujo + sombra suave), sin LUZ. Exit 0 ok · 2 error (no escribe nada).

Forma copiada de: `zoom_palabra.py` (anclas `por`/#n con sus primitivas importadas, mensajes de error, --sugerir, fusión por `_por`,
AVISO spam < 2 s, fin de línea conservado) · `card_redonda.py` (`escribir_mov` ProRes 4444 BT.709, sombra suave, alfa premultiplicado)
· `iconos_tachados.py` (emoji de recursos/emoji3d por nombre). Lo reusa `chip_pildora.py` (C05 · C06 · I08).
"""
import argparse
import difflib
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

AQUI = Path(__file__).resolve().parent
REPO = AQUI.parents[1]
for _d in (AQUI, AQUI.parent):
    if str(_d) not in sys.path:
        sys.path.insert(0, str(_d))
import zoom_palabra as ZP  # noqa: E402  (anclas: norm · ocurrencias · contexto · fin_oracion · ErrorAncla · lee · CA)
from card_redonda import escribir_mov  # noqa: E402
from comun import decisiones as D  # noqa: E402
from comun import entradas as EN  # noqa: E402
from comun import zonas as Z  # noqa: E402

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass

POR = "emoji_sticker"
CFG = D.leer("stickers")
W, H = Z.W, Z.H
EPS = 1e-6
ErrorAncla = ZP.ErrorAncla
OVERLAY = AQUI / "overlay_alfa.py"
REPOSO = {"u": 1.0, "avance": 1.0, "blur_px": 0.0, "alfa": 1.0, "escala": 1.0, "giro": 0.0, "dy": 0.0, "dx": 0.0}


# ---------------------------------------------------------------- anclas (forma de zoom_palabra.anclas_de / resolver)
def partir_por(por, n=None):
    """«texto#n» → (texto, n)."""
    por = str(por or "").strip()
    m = re.fullmatch(r"(.*?)#(\d+)", por)
    if m:
        por, n = m.group(1).strip(), int(m.group(2))
    return por, (int(n) if n else None)


def resolver(words, por, n):
    """(i0, i1) de words: la ocurrencia n de `por`. Mismos errores que zoom_palabra.resolver (con sus primitivas)."""
    toks = [(i, ZP.norm(w.get("text"))) for i, w in enumerate(words)]
    toks = [(i, t) for i, t in toks if t]
    obj = [ZP.norm(x) for x in por.split() if ZP.norm(x)]
    if not obj:
        raise ErrorAncla("sin palabras")
    occ = ZP.ocurrencias(toks, obj)
    if not occ:
        frases = {" ".join(t for _, t in toks[p:p + len(obj)]): toks[p][0] for p in range(len(toks) - len(obj) + 1)}
        cerca = difflib.get_close_matches(" ".join(obj), list(frases), n=5, cutoff=0.6)
        raise ErrorAncla("no está en timeline.json (words). Parecidas: " + (" · ".join(
            f"«{c}» {float(words[frases[c]]['s']):.2f} s" for c in cerca) or "ninguna"))
    if n is None and len(occ) > 1:
        raise ErrorAncla(f"está {len(occ)} veces: elegí con «{por}#n» o \"n\": " + " · ".join(
            f"#{k + 1} {float(words[i0]['s']):.2f} s {ZP.contexto(words, i0, i1)}" for k, (i0, i1) in enumerate(occ)))
    if n is not None and not 1 <= n <= len(occ):
        raise ErrorAncla(f"#{n}: hay {len(occ)} ocurrencia(s)")
    return occ[(n or 1) - 1]


def grilla(t, fps):
    return round(float(t) * fps) / fps


def tiempos(words, i0, i1, el, fps, fin):
    """(t0, t1) en tiempo del a-roll, a la grilla: entra en la 1.ª palabra (+ retraso), dura según `dura`, nunca pasa el fin."""
    t0 = grilla(float(words[i0]["s"]) + el["retraso"], fps)
    dura = el["dura"]
    if dura == "efimero":
        t1 = t0 + el["dura_s"]
    elif dura == "frase":
        j = i1
        while j < len(words) - 1 and not ZP.fin_oracion(words[j].get("text")):
            j += 1
        t1 = max(float(words[j]["e"]), t0 + 0.5)
    elif dura == "fin":
        t1 = fin
    else:
        t1 = t0 + float(dura)
    t1 = min(grilla(t1, fps), math.floor(fin * fps + EPS) / fps)
    if t1 - t0 < 0.3 - EPS:
        raise ErrorAncla(f"entra a {t0:.2f} s y el a-roll termina a {fin:.2f} s: queda < 0,3 s en pantalla")
    return t0, t1


def validar_dura(d, por):
    if d in ("efimero", "frase", "fin"):
        return d
    try:
        x = float(d)
    except (TypeError, ValueError):
        raise ErrorAncla(f"«{por}»: dura {d!r} (efimero | frase | fin | segundos)")
    if x <= 0:
        raise ErrorAncla(f"«{por}»: dura {x:g} ≤ 0")
    return x


def tipo_entrada(nombre, aplica):
    """nombre corto (stickers.json `entradas`) o tipo de entradas.json → tipo, o None = seco."""
    if nombre in (None, "", "seco"):
        return None
    t = CFG["entradas"].get(nombre, nombre)
    if t is None:
        return None
    if t not in EN.tipos(aplica):
        raise ErrorAncla(f"entrada {nombre!r}: {' | '.join(CFG['entradas'])} (o un tipo de entradas.json para {aplica}: "
                         f"{', '.join(EN.tipos(aplica))})")
    return t


def centro_de(pos):
    if pos in CFG["posiciones"]:
        return tuple(CFG["posiciones"][pos])
    m = re.fullmatch(r"\s*([0-9.]+)\s*,\s*([0-9.]+)\s*", str(pos))
    if m:
        x, y = float(m.group(1)), float(m.group(2))
        if 0 <= x <= 1 and 0 <= y <= 1:
            return x, y
    raise ErrorAncla(f"pos {pos!r}: auto | {' | '.join(CFG['posiciones'])} | «x,y» en fracción del cuadro (0-1)")


def emoji_png(nombre):
    p = Path(str(nombre))
    if p.suffix.lower() == ".png" and p.exists():
        return p
    carpeta = REPO / CFG["sticker"]["carpeta"]
    q = carpeta / f"{nombre}.png"
    if q.exists():
        return q
    raise ErrorAncla(f"emoji «{nombre}» no existe en {CFG['sticker']['carpeta']}/: "
                     + " · ".join(sorted(x.stem for x in carpeta.glob("*.png"))) + " (o la ruta de un .png RGBA)")


# ---------------------------------------------------------------- pieza / plan
def cargar(edit, out=None):
    E = Path(edit)
    if E.name != "edit" and (E / "edit").exists():
        E = E / "edit"
    tl = ZP.lee(E / "timeline.json", None)
    if not tl or not tl.get("words"):
        raise ErrorAncla(f"{E}: sin timeline.json con `words` (hace falta el build)")
    pre = float(tl.get("prefijo_s") or 0.0)
    fin = float(tl.get("out_end") or 0.0) - pre
    return {"E": E, "tl": tl, "ed": ZP.lee(E.parent.parent / "_edicion.json", {}).get(E.parent.name) or {}, "fps": ZP.CA.fps_de(E),
            "pre": pre, "fin": fin, "words": [w for w in tl["words"] if float(w["s"]) < fin],
            "OUT": Path(out) if out else E / "stickers.json"}


def leer_plan(OUT):
    P = ZP.lee(OUT, [])
    return P if isinstance(P, list) else (P.get("elementos") or [])


def escribir_plan(OUT, P):
    txt = json.dumps(P, ensure_ascii=False, indent=1) + "\n"
    nl = "\r\n" if OUT.exists() and b"\r\n" in OUT.read_bytes() else "\n"
    with open(OUT, "w", encoding="utf-8", newline=nl) as fh:          # conserva el fin de línea que tenía
        fh.write(txt)


# ---------------------------------------------------------------- medir: cara · producto · texto quemado
class Medidor:
    """Obstáculos [(t, qué, caja 1080, margen)] sobre el video entregable, cada `muestreo_s`."""

    def __init__(self, video, nosubs=None):
        self.video = Path(video)
        cap = cv2.VideoCapture(str(video))
        w, h, self.vfps, n = (int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
                              cap.get(cv2.CAP_PROP_FPS) or 30.0, int(cap.get(cv2.CAP_PROP_FRAME_COUNT)))
        cap.release()
        if (w, h) != (W, H):
            raise ErrorAncla(f"{self.video.name} mide {w}x{h}: las medidas (zonas, posiciones) son de {W}x{H} → escalalo antes")
        self.avisos = []
        self.nosubs = None
        if nosubs and Path(nosubs).exists():
            c2 = cv2.VideoCapture(str(nosubs))
            w2, h2, n2 = int(c2.get(cv2.CAP_PROP_FRAME_WIDTH)), int(c2.get(cv2.CAP_PROP_FRAME_HEIGHT)), int(c2.get(cv2.CAP_PROP_FRAME_COUNT))
            c2.release()
            if (w2, h2) == (w, h) and abs(n2 - n) <= 1:
                self.nosubs = Path(nosubs)
            else:
                self.avisos.append(f"texto quemado sin medir: {Path(nosubs).name} no dura/mide igual que {self.video.name}")
        else:
            self.avisos.append("texto quemado sin medir: no hay av_nosubs.mp4 al lado del video")
        self.det = Z.detector_caras()
        if self.det is None:
            self.avisos.append("caras sin medir: falta YuNet (modelos/face_detection_yunet_2023mar.onnx)")
        self._yolo = None
        self.cache = {}

    def yolo(self):
        if self._yolo is None:
            o = CFG["obstaculos"]["producto"]
            try:
                from ultralytics import YOLO
                self._yolo = YOLO(str(REPO / o["pesos"]))
            except Exception as e:  # noqa: BLE001
                self._yolo = False
                self.avisos.append(f"producto sin medir: YOLO no carga ({str(e)[:80]})")
        return self._yolo

    @staticmethod
    def _leer(path, idxs):
        cap = cv2.VideoCapture(str(path))
        cap.set(cv2.CAP_PROP_POS_FRAMES, idxs[0])
        out, k, quiero = {}, idxs[0], set(idxs)
        while k <= idxs[-1]:
            if k in quiero:
                ok, fr = cap.read()
                if not ok:
                    break
                out[k] = fr
            elif not cap.grab():
                break
            k += 1
        cap.release()
        return out

    def _medir(self, idxs):
        fin = self._leer(self.video, idxs)
        sin = self._leer(self.nosubs, idxs) if self.nosubs else {}
        oc = CFG["obstaculos"]
        y = self.yolo()
        for i in idxs:
            fr = fin.get(i)
            obs = []
            if fr is None:
                self.cache[i] = obs
                continue
            t = i / self.vfps
            rgb = cv2.resize(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB), (540, 960), interpolation=cv2.INTER_AREA)
            for f in Z.caras_grandes(self.det, rgb):
                for nombre, caja, mg in Z.cajas_de_cara(f):
                    obs.append((t, "la cara" if nombre == "cara" else "el cuello", tuple(float(v) for v in caja), mg))
            if y:
                p = oc["producto"]
                r = y.predict(fr, classes=p["clases"], conf=p["conf"], verbose=False)[0]
                for b in r.boxes.xyxy.tolist():
                    obs.append((t, "el producto", tuple(float(v) for v in b), p["margen"]))
            s = sin.get(i)
            if s is not None:
                tx = oc["texto"]
                m = (cv2.absdiff(fr, s).max(axis=2) > tx["umbral"]).astype(np.uint8)
                if m.mean() > tx["max_frac"]:
                    if not any(a.startswith("texto quemado") for a in self.avisos):
                        self.avisos.append(f"texto quemado sin medir a {t:.2f} s: final y av_nosubs difieren en {m.mean():.0%} del cuadro")
                else:
                    m = cv2.dilate(m, np.ones((15, 15), np.uint8))
                    n, _, st, _ = cv2.connectedComponentsWithStats(m)
                    for k in range(1, n):
                        x, yy, w, h, a = st[k]
                        if a >= tx["area_min"]:
                            obs.append((t, "el texto quemado", (float(x), float(yy), float(x + w), float(yy + h)), tx["margen"]))
            self.cache[i] = obs

    def obstaculos(self, desde, hasta):
        paso = float(CFG["muestreo_s"])
        idxs = sorted({int(round(t * self.vfps)) for t in np.arange(desde, hasta - EPS, paso)} | {int(round((hasta - 0.05) * self.vfps))})
        falta = [i for i in idxs if i not in self.cache]
        if falta:
            self._medir(falta)
        return [o for i in idxs for o in self.cache.get(i, [])], len(idxs)

    def resumen(self, desde, hasta):
        obs, n = self.obstaculos(desde, hasta)
        c = {q: len({o[0] for o in obs if o[1] == q}) for q in ("la cara", "el producto", "el texto quemado")}
        return f"medido en {n} cuadros: cara {c['la cara']} · producto {c['el producto']} · texto {c['el texto quemado']}"


def medidor_de(P, a):
    if getattr(a, "sin_medir", False):
        return None, "no medí (--sin-medir): revisá la MUESTRA"
    v = Path(a.video) if a.video else P["E"] / "final.mp4"
    if not v.exists():
        return None, f"no medí cara/producto/texto (no existe {v}): pasá --video o mirá la MUESTRA"
    return Medidor(v, v.parent / "av_nosubs.mp4"), None


def ubicar(med, size, el, desde, hasta, otros):
    """(bx, by, pos, nota): esquina sup-izq del elemento en reposo. pos dada que tapa algo → ErrorAncla; auto → la 1.ª libre."""
    w, h = size
    mb = CFG["margen_borde"]
    if w > W - 2 * mb or h > H - 2 * mb:
        raise ErrorAncla(f"mide {w}x{h} px: no entra en el cuadro")
    obst = med.obstaculos(desde, hasta)[0] if med else []
    mg_el = CFG["obstaculos"]["elemento_margen"]
    obst = obst + [(max(desde, o["desde"]), f"el elemento «{o.get('por')}» ({o.get('emoji') or o.get('tipo')})", tuple(o["caja"]), mg_el)
                   for o in otros if o.get("caja") and o["desde"] < hasta - EPS and desde < o["hasta"] - EPS]

    def probar(p):
        cx, cy = centro_de(p)
        bx = int(min(max(round(cx * W - w / 2), mb), W - mb - w))
        by = int(min(max(round(cy * H - h / 2), mb), H - mb - h))
        caja = (bx, by, bx + w, by + h)
        return bx, by, [o for o in obst if Z.holgura(caja, o[2]) < o[3] - EPS]

    if el["pos"] != "auto":
        bx, by, malos = probar(el["pos"])
        if malos:
            libres = [p for p in el["auto"] if p != el["pos"] and not probar(p)[2]]
            vistos = sorted({o[1] for o in malos})
            raise ErrorAncla(f"pos {el['pos']}: tapa {' + '.join(vistos)} ({malos[0][0]:.2f} s, caja {[int(v) for v in malos[0][2]]})"
                             + (f" → libre: {libres[0]}" if libres else " → ninguna posición de `auto` queda libre"))
        return bx, by, el["pos"], ""
    choques = []
    for p in el["auto"]:
        bx, by, malos = probar(p)
        if not malos:
            return bx, by, p, ("corrido: " + " · ".join(choques)) if choques else ""
        choques.append(f"{p} tapa {' + '.join(sorted({o[1] for o in malos}))}")
    raise ErrorAncla("ninguna posición libre: " + " · ".join(choques))


# ---------------------------------------------------------------- render (alfa premultiplicado, forma de card_redonda)
def premult(img):
    a = np.asarray(img.convert("RGBA"), dtype=np.float32) / 255.0
    a[..., :3] *= a[..., 3:4]
    return a


def a_imagen(pm):
    al = np.clip(pm[..., 3:4], 0, 1)
    rgb = np.where(al > 1e-6, pm[..., :3] / np.maximum(al, 1e-6), 0.0)
    return Image.fromarray((np.concatenate([np.clip(rgb, 0, 1), al], axis=-1) * 255.0 + 0.5).astype(np.uint8), "RGBA")


def achicar(img, ancho):
    """RGBA a `ancho` px (alto proporcional), premultiplicado (sin halo oscuro)."""
    alto = max(1, round(img.height * ancho / img.width))
    return img.convert("RGBa").resize((int(ancho), int(alto)), Image.LANCZOS).convert("RGBA")


def estados(curva, n, fps):
    return [EN.estado(curva, k * 1000.0 / fps) if curva else dict(REPOSO) for k in range(n)]


def _corrimiento(curva, st, by, ch):
    dy = st["dy"]
    borde = (curva or {}).get("desde_borde")
    if borde == "abajo":
        dy += (H - by) * (1.0 - st["avance"])
    elif borde == "arriba":
        dy -= (by + ch) * (1.0 - st["avance"])
    return st["dx"], dy


def lienzo(size, bx, by, curva, n, fps, sombra):
    """(X0, Y0, CW, CH): el lienzo justo que cubre todos los cuadros (entrada + sombra + blur), recortado al cuadro, en pares."""
    cw, ch = size
    ps = (3 * float(sombra["sigma"]) + abs(float(sombra["dy"]))) if sombra else 0.0
    x0 = y0 = 9e9
    x1 = y1 = -9e9
    for st in estados(curva, n, fps):
        s, th = st["escala"], math.radians(st["giro"])
        hw = s * (abs(cw * math.cos(th)) + abs(ch * math.sin(th))) / 2
        hh = s * (abs(cw * math.sin(th)) + abs(ch * math.cos(th))) / 2
        dx, dy = _corrimiento(curva, st, by, ch)
        cx, cy = bx + cw / 2 + dx, by + ch / 2 + dy
        pad = ps + 3 * st["blur_px"] + 2
        x0, y0, x1, y1 = min(x0, cx - hw - pad), min(y0, cy - hh - pad), max(x1, cx + hw + pad), max(y1, cy + hh + pad)
    X0, Y0 = max(0, int(math.floor(x0)) // 2 * 2), max(0, int(math.floor(y0)) // 2 * 2)
    X1, Y1 = min(W, -(-int(math.ceil(x1)) // 2) * 2), min(H, -(-int(math.ceil(y1)) // 2) * 2)
    return X0, Y0, X1 - X0, Y1 - Y0


def cuadros(cuerpo, bx, by, curva, n, fps, fade, sombra, lz):
    """Generador de los n cuadros RGBA (PIL) del lienzo `lz`: entrada (curva de entradas.json) · quieto · salida en fade."""
    X0, Y0, CW, CH = lz
    cw, ch = cuerpo.size
    pm = premult(cuerpo)
    quieto = None
    vacio = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    for k, st in enumerate(estados(curva, n, fps)):
        fac = min(1.0, (n - 1 - k) / float(fade)) if fade and k >= n - fade else 1.0
        reposo = st["u"] >= 1.0 - EPS
        if reposo and fac >= 1.0 and quieto is not None:
            yield quieto
            continue
        if st["escala"] < 0.02 or st["alfa"] * fac <= 0.004:
            yield vacio
            continue
        M = cv2.getRotationMatrix2D((cw / 2.0, ch / 2.0), -st["giro"], st["escala"])     # giro − = antihorario
        dx, dy = _corrimiento(curva, st, by, ch)
        M[0, 2] += bx + dx - X0
        M[1, 2] += by + dy - Y0
        out = cv2.warpAffine(pm, M, (CW, CH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        if st["blur_px"] > 0.25:
            out = cv2.GaussianBlur(out, (0, 0), st["blur_px"])
        if sombra:
            a = out[..., 3]
            sh = cv2.GaussianBlur(a, (0, 0), float(sombra["sigma"])) * float(sombra["alfa"])
            d = int(round(float(sombra["dy"])))
            if d > 0:
                sh = np.vstack([np.zeros((d, CW), np.float32), sh[:-d]])
            out[..., 3] = a + (1.0 - a) * sh
        img = a_imagen(out)
        a8 = np.asarray(img).copy()
        a8[..., 3] = np.round(a8[..., 3].astype(np.float32) * st["alfa"] * fac).astype(np.uint8)
        img = Image.fromarray(a8, "RGBA")
        if reposo and fac >= 1.0:
            quieto = img
        yield img


def cuerpo_emoji(el):
    """El emoji recortado a su alfa y llevado a `ancho` % del cuadro (+ borde blanco opcional)."""
    im = Image.open(el["png"]).convert("RGBA")
    im = im.crop(im.getchannel("A").getbbox())
    px = int(round(el["ancho"] / 100.0 * W))
    avisos = [f"el PNG mide {im.width} px y va a {px} px (×{px / im.width:.1f}): se ve blando"] if px > 1.3 * im.width else []
    im = achicar(im, px)
    b = int(el.get("borde") or 0)
    if b > 0:
        a = np.pad(np.asarray(im.getchannel("A")), b)
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * b + 1, 2 * b + 1))
        fondo = Image.new("RGBA", (im.width + 2 * b, im.height + 2 * b), (255, 255, 255, 0))
        fondo.putalpha(Image.fromarray(cv2.dilate(a, k)))
        fondo.alpha_composite(im, (b, b))
        im = fondo
    return im, avisos


# ---------------------------------------------------------------- el recorrido común (stickers y chips)
def correr(P, elems, por_tag, armar, a, aplica):
    """Resuelve, mide, ubica, (renderiza) y FUSIONA. -> rc. Cualquier error → rc 2 sin escribir nada."""
    E, fps, pre, fin, words, OUT = P["E"], P["fps"], P["pre"], P["fin"], P["words"], P["OUT"]
    P0 = leer_plan(OUT)
    propios = [e for e in P0 if e.get("_por") == por_tag]
    ajenos = [e for e in P0 if e.get("_por") != por_tag]
    errores, listos = [], []
    for el in elems:
        tag = f"«{el['por']}{'#' + str(el['n']) if el['n'] else ''}»"
        try:
            i0, i1 = resolver(words, el["por"], el["n"])
            t0, t1 = tiempos(words, i0, i1, el, fps, fin)
            cuerpo, avisos = armar(el)
            listos.append((el, t0, t1, cuerpo, avisos))
        except ErrorAncla as e:
            errores.append(f"{tag}: {e}")
    if errores:
        print("!! ERROR (no escribo nada):\n" + "\n".join(f"   {x}" for x in errores))
        return 2
    try:
        med, aviso_med = medidor_de(P, a)
    except ErrorAncla as e:
        print(f"!! ERROR {e}")
        return 2
    nuevos = []
    for el, t0, t1, cuerpo, avisos in sorted(listos, key=lambda x: x[1]):
        desde, hasta = grilla(t0 + pre, fps), grilla(t1 + pre, fps)
        tag = f"«{el['por']}{'#' + str(el['n']) if el['n'] else ''}»"
        try:
            bx, by, pos, nota = ubicar(med, cuerpo.size, el, desde, hasta, ajenos + nuevos)
        except ErrorAncla as e:
            errores.append(f"{tag}: {e}")
            continue
        n = int(round((hasta - desde) * fps))
        curva = EN.curva(el["entrada"]) if el["entrada"] else None
        lz = lienzo(cuerpo.size, bx, by, curva, n, fps, el["sombra"])
        nombre = f"{el['slug']}-{int(round(desde * 1000)):06d}.mov"
        e = {"por": el["por"], **({"n": el["n"]} if el["n"] else {}), **el["datos"],
             "desde": round(desde, 3), "hasta": round(hasta, 3), "pos": pos, "caja": [bx, by, bx + cuerpo.width, by + cuerpo.height],
             "x": lz[0], "y": lz[1], "entrada": el["entrada"] or "seco", "cuadros": n, "mov": f"stickers/{nombre}",
             "medido": med.resumen(desde, hasta) if med else aviso_med, **({"pos_nota": nota} if nota else {}),
             "post_fx": {"paso": "overlay_card", "imagen": str((E / "stickers" / nombre).resolve()), "desde": round(desde, 3),
                         "hasta": round(hasta, 3), "x": lz[0], "y": lz[1]},
             "_por": por_tag}
        nuevos.append(e)
        el["_render"] = (cuerpo, bx, by, curva, n, el["salida_fade"], el["sombra"], lz, avisos)
        e["_el"] = el
    if errores:
        print("!! ERROR de posición (no escribo nada):\n" + "\n".join(f"   {x}" for x in errores))
        return 2
    print(f"== {por_tag} · {E.parent.name} · {len(nuevos)} elemento(s)" + (f"  (⚠ {aviso_med})" if aviso_med else ""))
    for e in nuevos:
        r = e["_el"]["_render"]
        print(f"   {e['desde']:7.3f}-{e['hasta']:7.3f}  {e.get('emoji') or e.get('tipo'):<12} {e['pos']:<10} caja {e['caja']}  "
              f"{e['entrada']:<18} «{e['por']}»  [{e['medido']}]" + (f"  ({e['pos_nota']})" if e.get("pos_nota") else "")
              + "".join(f"\n      ⚠ {x}" for x in r[8]))
    for x in (med.avisos if med else []):
        print(f"   ⚠ {x}")
    todos = sorted(ajenos + nuevos, key=lambda z: z["desde"])
    sp = float(CFG["anti_spam_s"])
    for x, y in zip(todos, todos[1:]):
        if y["desde"] - x["desde"] < sp - EPS and (x.get("_por") == por_tag or y.get("_por") == por_tag):
            print(f"   ⚠ AVISO spam: «{x.get('por')}» y «{y.get('por')}» entran a {y['desde'] - x['desde']:.2f} s (< {sp:g} s): "
                  "¿las dos ideas piden un elemento? (pocos y con motivo)")
    if a.probar:
        return 0
    (E / "stickers").mkdir(exist_ok=True)
    for e in nuevos:
        cuerpo, bx, by, curva, n, fade, sombra, lz, _ = e.pop("_el")["_render"]
        escribir_mov(cuadros(cuerpo, bx, by, curva, n, fps, fade, sombra, lz), (lz[2], lz[3]), fps, E / e["mov"])
    vivos = {e["mov"] for e in nuevos}
    for e in propios:
        m = E / str(e.get("mov") or "")
        if e.get("mov") and e["mov"] not in vivos and m.parent == E / "stickers" and m.exists():
            m.unlink()
    escribir_plan(OUT, sorted(ajenos + nuevos, key=lambda z: (z["desde"], z.get("_por", ""), str(z.get("por")))))
    print(f"   → {OUT}  (aplicar: emoji_sticker.py {E} --aplicar --video IN --out-video OUT · o post_fx `overlay_card` por entrada)")
    return 0


def aplicar(P, a):
    """overlay_alfa.py encadenado con TODAS las entradas de stickers.json (stickers + chips)."""
    E, OUT = P["E"], P["OUT"]
    plan = sorted(leer_plan(OUT), key=lambda z: z["desde"])
    if not plan:
        print(f"!! {OUT}: sin elementos para aplicar")
        return 2
    if not a.video or not a.out_video:
        print("!! --aplicar necesita --video IN y --out-video OUT")
        return 2
    vid, out = Path(a.video), Path(a.out_video)
    if out.exists() and not a.forzar:
        print(f"!! ya existe {out} (no se pisa; otro nombre o --forzar)")
        return 2
    if out.resolve() == vid.resolve():
        print("!! --out-video no puede ser el mismo archivo que --video")
        return 2
    tmp = Path(tempfile.mkdtemp(prefix="stickers_aplicar_"))
    try:
        src = vid
        for k, e in enumerate(plan):
            dst = out if k == len(plan) - 1 else tmp / f"p{k}.mp4"
            cmd = [sys.executable, "-P", str(OVERLAY), str(E / e["mov"]), "--video", str(src), "--out-video", str(dst),
                   "--t0", f"{e['desde']:.4f}", "--hasta", f"{e['hasta']:.4f}", "--x", str(e["x"]), "--y", str(e["y"]), "--forzar"]
            r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
            if r.returncode:
                print(f"!! overlay_alfa «{e.get('por')}»: {(r.stdout + r.stderr)[-600:]}")
                return 2
            src = dst
        print(f"   aplicados {len(plan)} elemento(s) → {out}")
        return 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def sugerir(words, mapas, titulo, clave):
    """Imprime candidatas (regex de stickers.json `sugerir`) — SÓLO para leer: elige quien lee el guión."""
    cuenta = {}
    for w in words:
        cuenta[ZP.norm(w.get("text"))] = cuenta.get(ZP.norm(w.get("text")), 0) + 1
    oraciones, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        if ZP.fin_oracion(w.get("text")) or i == len(words) - 1:
            oraciones.append(cur)
            cur = []
    filas = []
    for ora in oraciones:
        frase = " ".join(str(words[i]["text"]) for i in ora)
        txt, pos = "", []
        for i in ora:
            pos.append((len(txt), i))
            txt += ZP.limpio(words[i].get("text")) + " "
        for nombre, rx in mapas.items():
            for m in re.finditer(rx, txt) if not rx.startswith("^") else []:
                i0 = max(i for p, i in pos if p <= m.start())
                i1 = max(i for p, i in pos if p < m.end())
                filas.append((i0, i1, nombre, frase))
            if rx.startswith("^"):
                for i in ora:
                    if re.search(rx, ZP.limpio(words[i].get("text"))):
                        filas.append((i, i, nombre, frase))
    print(f"== candidatas a {titulo} ({len(filas)}) · SÓLO para leer: el que elige lee el guión y escribe _edicion.json[adN].{clave}")
    for i0, i1, nombre, frase in sorted(filas):
        por = " ".join(str(words[j]["text"]).strip(ZP.PUNT) for j in range(i0, i1 + 1))
        rep = sum(1 for k in range(i0 + 1) if ZP.norm(words[k].get("text")) == ZP.norm(words[i0].get("text")))
        tag = f"#{rep}" if i0 == i1 and cuenta.get(ZP.norm(words[i0].get("text")), 0) > 1 else ""
        print(f"   {float(words[i0]['s']):6.2f} s  {nombre:<14} «{por}{tag}»  · {frase[:80]}")


# ---------------------------------------------------------------- stickers
def stickers_de(a, ed):
    sc = CFG["sticker"]
    if a.sticker:
        crudas = [{"emoji": em, "por": por, **{k: v for k, v in (("pos", a.pos), ("ancho", a.ancho), ("entrada", a.entrada),
                  ("dura", a.dura), ("retraso", a.retraso), ("borde", a.borde)) if v is not None}} for em, por in a.sticker]
    else:
        crudas = ed.get("stickers") or []
        if isinstance(crudas, dict):
            crudas = [crudas]
    out = []
    for k, c in enumerate(crudas):
        c = dict(c) if isinstance(c, dict) else {}
        por, n = partir_por(c.get("por"), c.get("n"))
        if not por:
            raise ErrorAncla(f"sticker {k + 1}: sin `por` (cada sticker lleva las palabras que lo justifican; sin palabra = sin sticker)")
        if not c.get("emoji"):
            raise ErrorAncla(f"«{por}»: sin `emoji` ({', '.join(sorted(x.stem for x in (REPO / sc['carpeta']).glob('*.png')))})")
        png = emoji_png(c["emoji"])
        try:
            ancho = float(c.get("ancho", sc["ancho_pct"]))
            retraso = float(c.get("retraso", sc["retraso_s"]))
            borde = int(c.get("borde", sc["borde_px"]))
        except (TypeError, ValueError):
            raise ErrorAncla(f"«{por}»: ancho/retraso/borde no son números")
        if not sc["ancho_min"] - EPS <= ancho <= sc["ancho_max"] + EPS:
            raise ErrorAncla(f"«{por}»: ancho {ancho:g} % fuera de {sc['ancho_min']}-{sc['ancho_max']} % (E01)")
        if not 0 <= retraso <= sc["retraso_max"] + EPS:
            raise ErrorAncla(f"«{por}»: retraso {retraso:g} s fuera de 0-{sc['retraso_max']:g} s (E01: en la palabra o ≈1 s después)")
        pos = str(c.get("pos") or "auto")
        if pos != "auto":
            centro_de(pos)
        out.append({"por": por, "n": n, "png": png, "ancho": ancho, "borde": borde, "retraso": retraso, "pos": pos,
                    "auto": list(sc["auto"]), "entrada": tipo_entrada(c.get("entrada", sc["entrada"]), "overlay"),
                    "dura": validar_dura(c.get("dura", "efimero"), por), "dura_s": float(sc["dura_s"]),
                    "salida_fade": int(sc["salida_fade"]), "sombra": sc["sombra"], "slug": f"sticker-{png.stem}",
                    "datos": {"emoji": str(c["emoji"]), "ancho": ancho, **({"borde": borde} if borde else {})}})
    return out


def comunes(ap):
    ap.add_argument("edit")
    ap.add_argument("--pos", help="auto (default) | " + " | ".join(CFG["posiciones"]) + " | «x,y» en fracción")
    ap.add_argument("--entrada", help="pop | resorte | sube | sube_blur | crece | baja | seco (curvas de entradas.json)")
    ap.add_argument("--dura", help="efimero (default) | frase | fin | segundos")
    ap.add_argument("--retraso", type=float, help="s después de la palabra (0-1)")
    ap.add_argument("--video", help="video a MEDIR (default <edit>/final.mp4, 1080x1920) · con --aplicar: el de entrada")
    ap.add_argument("--sin-medir", action="store_true", help="no mide cara/producto/texto (AVISO)")
    ap.add_argument("--out", help="default <edit>/stickers.json (se FUSIONA)")
    ap.add_argument("--probar", action="store_true", help="imprime; no escribe nada")
    ap.add_argument("--sugerir", action="store_true", help="imprime candidatas para el que elige; no escribe nada")
    ap.add_argument("--aplicar", action="store_true", help="pega TODO stickers.json sobre --video → --out-video (overlay_alfa.py)")
    ap.add_argument("--out-video")
    ap.add_argument("--forzar", action="store_true", help="con --aplicar: pisa --out-video si existe")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    comunes(ap)
    ap.add_argument("--sticker", nargs=2, action="append", metavar=("EMOJI", "POR"),
                    help="emoji de recursos/emoji3d + palabras TEXTUALES del guión («texto#n» = n-ésima vez); repetible")
    ap.add_argument("--ancho", type=float, help="% del ancho del cuadro (6-24, default 14)")
    ap.add_argument("--borde", type=int, help="borde blanco en px (ficha 33: 6; default 0)")
    a = ap.parse_args()
    try:
        P = cargar(a.edit, a.out)
    except ErrorAncla as e:
        print(f"!! {e}")
        return 2
    if a.aplicar:
        return aplicar(P, a)
    if a.sugerir:
        sugerir(P["words"], CFG["sugerir"]["emoji"], "sticker", "stickers")
        return 0
    try:
        elems = stickers_de(a, P["ed"])
    except ErrorAncla as e:
        print(f"!! ERROR {e}")
        return 2
    if not elems:
        propios = [e for e in leer_plan(P["OUT"]) if e.get("_por") == POR]
        print(f"   sin anclas (ni --sticker ni _edicion.json[{P['E'].parent.name}].stickers) = sin sticker: no escribo nada"
              + (f" (⚠ quedan {len(propios)} de antes en stickers.json)" if propios else ""))
        return 0
    if a.sticker and P["ed"].get("stickers"):
        print(f"   (--sticker pisa a _edicion.json[{P['E'].parent.name}].stickers)")
    return correr(P, elems, POR, cuerpo_emoji, a, "overlay")


if __name__ == "__main__":
    sys.exit(main())
