# -*- coding: utf-8 -*-
"""fuente_texto.py — qué TIPOGRAFÍA (familia + peso + itálica) tienen los textos de una referencia, con un modelo LOCAL.
Sin Claude ni Gemini: Storia `font-classify` (EfficientNet-B3, ONNX, 3.473 variantes de Google Fonts, licencia MIT del
modelo en Hugging Face `storia/font-classify-onnx`; se baja una vez, ~64 MB, a la caché de Hugging Face).

    .venv-voz/Scripts/python.exe scripts/verificar/fuente_texto.py <Downloads/RNN> [--solo G7,G9] [--n 6]
    .venv-voz/Scripts/python.exe scripts/verificar/fuente_texto.py --imagen recorte.png [--imagen otro.png]

Origen: Leandro 03-10 («busca una herramienta en local que identifique tipografías»): `tipografia_referencia.py` mide
bien color/contorno/sombra/alto pero la FAMILIA no salía confiable con carteles de plano entero. Alternativas vistas:
mixfont/lens (más completa, >1.000 familias, pero licencia NO COMERCIAL) · gaborcselle/font-identifier (MIT, 48 fuentes).
Por referencia: las líneas de texto del OCR crudo de la corrida del análisis (mismo criterio que `tipografia_tanda.py`),
hasta `--n` líneas distintas con confianza ≥ 0,95, recortadas del cuadro con margen; cada recorte entra DOS veces al
modelo: tal cual y como TINTA (la letra sola en negro sobre blanco: el modelo se entrenó con texto liso y un contorno
grueso lo confunde). Se suma la probabilidad de cada fuente sobre los recortes → ranking de la referencia.
Salida: `_referencias/_FUENTES.md` + `_referencias/_tipografia/<ref>.fuentes.json` + recortes en `_tipografia/recortes/`.
⚠ Sólo conoce Google Fonts: una fuente comercial (Helvetica, Gotham, la de TikTok) sale como su pariente de Google más
cercano; la probabilidad lo dice (< 0,3 en el primero = parecido, no identificación).
"""
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
import yaml

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
REPO = "storia/font-classify-onnx"


CACHE = Path.home() / ".cache" / "mentra-modelos" / "font-classify"


def _bajar(nombre):
    """Descarga directa (03-10: `hf_hub_download` moría con «client has been closed» en `.venv-voz`)."""
    p = CACHE / nombre
    if not p.exists():
        import urllib.request
        try:
            import truststore
            truststore.inject_into_ssl()
        except Exception:  # noqa: BLE001
            pass
        CACHE.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(p.suffix + ".part")
        urllib.request.urlretrieve(f"https://huggingface.co/{REPO}/resolve/main/{nombre}", tmp)
        tmp.replace(p)
    return p


def modelo():
    import onnxruntime as ort
    cfg = yaml.safe_load(open(_bajar("model_config.yaml"), encoding="utf-8"))
    # CPU: el CUDA de `.venv-voz` falla en la primera Conv («RequireCudnn», 03-10) y la red es chica (EfficientNet-B3)
    ses = ort.InferenceSession(str(_bajar("model.onnx")), providers=["CPUExecutionProvider"])
    return ses, cfg


LENS = Path.home() / ".cache" / "mentra-modelos" / "lens"


def motor_lens():
    """mixfont/lens (ResNet18, >1.000 familias / >5.000 variantes con peso e itálica; repo clonado en `LENS`). Elegido
    por Leandro 03-10 («mixfont/lens, ya que es únicamente para subir a redes sociales»). Licencia del repo: uso
    personal/académico/no comercial; uso comercial con permiso escrito (hello@mixfont.com). Sin Tesseract: la palabra
    la recorta este script con las cajas del OCR del análisis."""
    if not (LENS / "model" / "font_classifier.pt").exists():
        subprocess.run(["git", "clone", "--depth", "1", "https://github.com/mixfont/lens.git", str(LENS)], check=True)
    sys.path.insert(0, str(LENS))
    import lens_inference as LI
    from PIL import Image
    bundle = LI.get_model_bundle(LENS / "model" / "font_classifier.pt")

    def clf(rgb, top=5):
        out = []
        for m in LI.run_model(Image.fromarray(rgb), bundle, top_k=top):
            fs = m.get("fonts") or []
            nombre = fs[0].get("full_name") if fs and fs[0].get("full_name") else m.get("name")
            out.append((nombre, float(m.get("score", 0))))
        return out
    return clf


def motor_storia():
    ses, cfg = modelo()
    return lambda rgb, top=5: clasificar(ses, cfg, rgb, top)


def palabra_mas_ancha(rgb):
    """La palabra más ancha de un recorte de LÍNEA (los modelos se entrenaron con UNA palabra): columnas sin tinta
    separadas ≥ 0,3 × el alto de la letra = espacio entre palabras. Sin separación clara devuelve la línea."""
    m = mascara(rgb)
    col = m.sum(axis=0) > 0
    filas = np.nonzero(m.any(axis=1))[0]
    if not col.any() or len(filas) < 3:
        return rgb
    alto = filas[-1] - filas[0] + 1
    segs, ini, hueco = [], None, 0
    for x, c in enumerate(col):
        if c:
            if ini is None:
                ini = x
            hueco = 0
            fin = x
        elif ini is not None:
            hueco += 1
            if hueco >= max(3, int(0.3 * alto)):
                segs.append((ini, fin)); ini = None
    if ini is not None:
        segs.append((ini, fin))
    if len(segs) < 2:
        return rgb
    a, b = max(segs, key=lambda s: s[1] - s[0])
    pad = int(0.15 * alto)
    return rgb[:, max(0, a - pad):min(rgb.shape[1], b + pad + 1)]


def preparar(rgb, size):
    """CutMax(1024) + ResizeWithPad(size, blanco) + normalización ImageNet, igual que `infer_pretrained.py`."""
    im = rgb[:1024, :1024]
    r = float(size) / max(im.shape[1], im.shape[0])
    im = cv2.resize(im, (max(1, int(im.shape[1] * r)), max(1, int(im.shape[0] * r))))
    dh, dw = size - im.shape[0], size - im.shape[1]
    im = cv2.copyMakeBorder(im, dh // 2, dh - dh // 2, dw // 2, dw - dw // 2, cv2.BORDER_CONSTANT, value=(255, 255, 255))
    x = (im.astype(np.float32) / 255.0 - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
    return np.transpose(x.astype(np.float32), (2, 0, 1))[None]


def mascara(rgb):
    """True donde está la LETRA: relleno claro (casi blanco, poco saturado); < 3 % claro = no hay letra clara y > 45 %
    claro = es una CAJA clara con texto oscuro (subtítulo caja blanca) → la letra es lo oscuro."""
    lum = rgb.mean(axis=2)
    sat = rgb.max(axis=2).astype(int) - rgb.min(axis=2)
    m = (lum > 200) & (sat < 45)
    if m.sum() < 0.03 * m.size or m.sum() > 0.45 * m.size:
        m = lum < 80
    return m


def tinta(rgb):
    """La letra sola, NEGRA sobre BLANCO: texto claro (relleno casi blanco/poco saturado) o, si no hay, el más oscuro."""
    m = mascara(rgb)
    out = np.full_like(rgb, 255)
    out[m] = 0
    # SUAVIZADA (03-10): la máscara binaria de un video de 720p sale con bordes en escalera y los dos modelos la leían
    # como fuente de píxel (Jersey 20, DotGothic16, PixelifySans). Se agranda ×3 y se desenfoca: borde antialiasado.
    out = cv2.resize(out, (out.shape[1] * 3, out.shape[0] * 3), interpolation=cv2.INTER_CUBIC)
    return cv2.GaussianBlur(out, (5, 5), 1.2)


def clasificar(ses, cfg, rgb, top=5):
    x = preparar(rgb, cfg.get("size", 320))
    z = ses.run(None, {ses.get_inputs()[0].name: x})[0][0]
    p = np.exp(z - z.max()); p /= p.sum()
    idx = np.argsort(-p)[:top]
    return [(cfg["classnames"][i], float(p[i])) for i in idx]


def cuadro(video, t):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1",
                        "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
    a = cv2.imdecode(np.frombuffer(r.stdout, np.uint8), cv2.IMREAD_COLOR)
    return None if a is None else cv2.cvtColor(a, cv2.COLOR_BGR2RGB)


def lineas_de(R, ref, video, n):
    import tipografia_tanda as TT
    o = TT.ocr_de(R, ref, video)
    if not o:
        return []
    # fuera la ENDCARD: esa placa la generamos como imagen con sus textos (sus fuentes decorativas sólo meten ruido)
    placa = []
    an = R / "_analisis" / f"{ref}.json"
    if an.exists():
        placa = [(float(p["t0"]), float(p["t1"])) for p in json.loads(an.read_text(encoding="utf-8")).get("planos", [])
                 if p.get("quien") == "placa" or p.get("tipo_imagen") in ("placa", "producto")]
    ls = [l for l in json.loads(o.read_text(encoding="utf-8"))["lineas"] if l.get("sc", 0) >= 0.95 and len(TT.norm(l["txt"])) >= 6
          and not any(a <= l["t"] < b for a, b in placa)]
    vistas, sel = set(), []
    for l in sorted(ls, key=lambda l: l["t"]):
        s = TT.norm(l["txt"])
        if s not in vistas:
            vistas.add(s)
            sel.append(l)
    if len(sel) > n:
        paso = len(sel) / n
        sel = [sel[int(i * paso)] for i in range(n)]
    return sel


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        return 2
    # default STORIA: medido 03-10 sobre R71 G7/G8/G9 con la misma «tinta» suavizada, Storia dio sans geométricas negritas
    # (Be Vietnam Pro Bold 0,84-0,96, Poppins Bold, Almarai ExtraBold: la familia y el PESO de la auditoría) y Lens,
    # fuentes decorativas (Jersey 20, Kablammo, Butterfly Kids) también con el recorte tal cual. `--motor lens` lo prueba.
    if "--informe" in a:          # sólo rehace la ELECCIÓN desde los `.fuentes.json` ya medidos (sin correr el modelo)
        R = Path(a[0]) / "_referencias"
        md = [f"# Tipografía de las referencias de {Path(a[0]).name} — `fuente_texto.py` (informe desde lo ya medido)\n"] + informe(R)
        (R / "_FUENTES.md").write_text("\n".join(md) + "\n", encoding="utf-8")
        print(f"-> {R / '_FUENTES.md'}")
        return 0
    motor = a[a.index("--motor") + 1] if "--motor" in a else "storia"
    clf = motor_lens() if motor == "lens" else motor_storia()
    if "--imagen" in a:
        for i, x in enumerate(a):
            if x == "--imagen":
                rgb = cv2.cvtColor(cv2.imread(a[i + 1]), cv2.COLOR_BGR2RGB)
                print(a[i + 1], "· tal cual:", ", ".join(f"{f} {p:.2f}" for f, p in clf(rgb)),
                      "· tinta:", ", ".join(f"{f} {p:.2f}" for f, p in clf(tinta(rgb))))
        return 0
    R = Path(a[0]) / "_referencias"
    solo = set(a[a.index("--solo") + 1].split(",")) if "--solo" in a else None
    n = int(a[a.index("--n") + 1]) if "--n" in a else 6
    rec = R / "_tipografia" / "recortes"
    rec.mkdir(parents=True, exist_ok=True)
    nom = ("mixfont/lens (>1.000 familias, >5.000 variantes con peso e itálica)" if motor == "lens"
           else "Storia font-classify, MIT (3.473 variantes de Google Fonts)")
    md = [f"# Tipografía de las referencias de {Path(a[0]).name} — modelo LOCAL (`fuente_texto.py --motor {motor}`: {nom})\n",
          "> Por línea se toma la PALABRA más ancha (los modelos se entrenaron con una palabra). «tinta» = la letra sola en "
          "negro sobre blanco (sin contorno ni fondo). Vale lo que se repite en varias líneas con puntaje alto.\n"]
    for v in sorted(R.glob("*.mp4"), key=lambda p: int(re.sub(r"\D", "", p.stem) or 0)):
        ref = v.stem
        if solo and ref not in solo:
            continue
        sel = lineas_de(R, ref, v, n)
        if not sel:
            md.append(f"## {ref}\n- sin texto medible\n")
            print(f"{ref}: sin texto medible")
            continue
        suma = {"tal cual": defaultdict(float), "tinta": defaultdict(float)}
        filas, det = [], []
        for l in sel:
            A = cuadro(v, l["t"])
            if A is None:
                continue
            H, W = A.shape[:2]
            h = (l["y1"] - l["y0"]) * H
            y0, y1 = int(max(0, l["y0"] * H - 0.25 * h)), int(min(H, l["y1"] * H + 0.25 * h))
            x0, x1 = int(max(0, l["x0"] * W - 0.25 * h)), int(min(W, l["x1"] * W + 0.25 * h))
            c = A[y0:y1, x0:x1]
            if c.size == 0:
                continue
            c = palabra_mas_ancha(c)
            cv2.imwrite(str(rec / f"{ref}_{l['t']:.2f}.png"), cv2.cvtColor(c, cv2.COLOR_RGB2BGR))
            r1, r2 = clf(c), clf(tinta(c))
            for f, p in r1:
                suma["tal cual"][f] += p
            for f, p in r2:
                suma["tinta"][f] += p
            filas.append({"t": l["t"], "ocr": l["txt"], "letra": letra(c), "tal_cual": r1, "tinta": r2})
            det.append(f"- {l['t']:.2f} s «{l['txt']}» · tinta: " + ", ".join(f"{f} {p:.2f}" for f, p in r2[:3])
                       + " · tal cual: " + ", ".join(f"{f} {p:.2f}" for f, p in r1[:2]))
        k = max(1, len(filas))
        rk = {m: sorted(((f, s / k) for f, s in d.items()), key=lambda x: -x[1])[:5] for m, d in suma.items()}
        (R / "_tipografia" / f"{ref}.fuentes.json").write_text(json.dumps({"ref": ref, "motor": motor, "lineas": filas, "ranking": rk},
                                                                          ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{ref}: {len(filas)} líneas · tinta: " + " · ".join(f"{f} {p:.2f}" for f, p in rk["tinta"][:3]))
    # ⛔ LA FUENTE ELEGIDA de cada referencia (Leandro 03-10: «cuando hay ruido, poner la tipografía que más se use»)
    md += informe(R)
    (R / "_FUENTES.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"-> {R / '_FUENTES.md'}")
    return 0


# Fuentes que en estas lecturas son RUIDO (letra sucia sobre fondo cargado → píxel, glitch, stencil, boceto, resaltado,
# mono): no votan. Medido 03-10 sobre R70/R71.
RUIDO = re.compile(r"pixel|glitch|gothic16|codystar|jersey|kablammo|sketch|highlight|redacted|subrayada|mono|bubbles|"
                   r"stalinist|tourney|mosaic|butterfly|agu ?display|londrina|rubikiso|wallpoet|postnobills|phetsarath|"
                   r"konkhmer|zentokyo|cherryswash|gochi|lovey?a", re.I)
P_MIN = 0.5


def familia(variante):
    """«BeVietnamPro-ExtraBold» → «BeVietnamPro» · «Figtree[wght]» → «Figtree» · «Be Vietnam Pro Bold» (lens) → igual."""
    v = variante.split("[")[0]
    return v.split("-")[0] if "-" in v else re.sub(r"\s+(Thin|ExtraLight|Light|Regular|Medium|SemiBold|Bold|ExtraBold|Black)"
                                                     r"(\s+Italic)?$", "", v)


def letra(rgb):
    """«clara» (texto claro sobre la imagen, con o sin contorno) u «oscura» (texto oscuro, típicamente en caja clara)."""
    lum = rgb.mean(axis=2)
    sat = rgb.max(axis=2).astype(int) - rgb.min(axis=2)
    fr = ((lum > 200) & (sat < 45)).mean()
    return "clara" if 0.03 <= fr <= 0.45 else "oscura"


def estilo_linea(R, ref, l):
    if l.get("letra"):
        return l["letra"]
    p = R / "_tipografia" / "recortes" / f"{ref}_{l['t']:.2f}.png"
    im = cv2.imread(str(p))
    return letra(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)) if im is not None else "?"


def votos(js, R=None, ref=None):
    """Lecturas CONFIABLES de una referencia: (estilo de letra, 1.ª opción de la «tinta») con p ≥ 0,5 y sin ruido."""
    out = []
    for l in js.get("lineas", []):
        f, p = (l.get("tinta") or [[None, 0]])[0]
        if f and p >= P_MIN and not RUIDO.search(f):
            out.append((estilo_linea(R, ref, l) if R else l.get("letra", "?"), f))
    return out


def informe(R):
    """Por referencia: la fuente MEDIDA (una familia con ≥ 2 lecturas confiables) o, si hay ruido, LA MÁS USADA — la
    familia con más lecturas confiables en la tanda; si la tanda no tiene ninguna, en todas las tandas medidas
    (`Downloads/R*/_referencias/_tipografia`); último recurso Poppins."""
    from collections import Counter
    jss = {p.stem.replace(".fuentes", ""): json.loads(p.read_text(encoding="utf-8"))
           for p in sorted((R / "_tipografia").glob("*.fuentes.json"))}
    vot = {ref: votos(js, R, ref) for ref, js in jss.items()}
    tanda = Counter((e, familia(f)) for vs in vot.values() for e, f in vs)
    todas, variantes = Counter(), Counter()
    for p in R.parents[1].glob("R*/_referencias/_tipografia/*.fuentes.json"):
        RR, rf = p.parents[1], p.stem.replace(".fuentes", "")
        vs_ = votos(json.loads(p.read_text(encoding="utf-8")), RR, rf)
        todas.update((e, familia(f)) for e, f in vs_)
        variantes.update(f for _, f in vs_)          # el PESO más usado de la familia elegida, también en todas

    def mas_usada(estilo):
        """La familia más usada para ESE estilo de letra, contada en TODAS las tandas medidas (incluye ésta: con 1-2 lecturas
        la tanda sola elegía la de un único video, R70-G1 heredaba la condensada de G4) → la tanda → Poppins."""
        for cnt, de in ((todas, "todas las tandas medidas"), (tanda, "la tanda")):
            c = Counter({fam: n for (e, fam), n in cnt.items() if e == estilo})
            if c:
                return c.most_common(1)[0][0], f"{de}, letra {estilo}"
        if tanda:
            return Counter({fam: n for (_, fam), n in tanda.items()}).most_common(1)[0][0], "la tanda, cualquier letra"
        return "Poppins", "último recurso"

    resumen = ", ".join(f"{fam} ({e}) ×{n}" for (e, fam), n in tanda.most_common(5)) or "—"
    out = [f"> **La más usada** se cuenta por ESTILO de letra («clara» = sobre la imagen, «oscura» = en caja clara), "
           f"con lecturas confiables (p ≥ {P_MIN}, sin ruido). En la tanda: {resumen}.\n"]
    for ref, js in sorted(jss.items(), key=lambda kv: int(re.sub(r"\D", "", kv[0]) or 0)):
        vs = vot[ref]
        estilos = Counter(estilo_linea(R, ref, l) for l in js.get("lineas", []))
        est = estilos.most_common(1)[0][0] if estilos else "?"
        c = Counter(familia(f) for _, f in vs)
        if c and c.most_common(1)[0][1] >= 2:
            fam = c.most_common(1)[0][0]
            var = Counter(f for _, f in vs if familia(f) == fam).most_common(1)[0][0]
            eleg, estado = var, f"MEDIDA ({c[fam]} de {len(js.get('lineas', []))} líneas)"
        else:
            fam, de = mas_usada(est)
            var = [v for v, _ in variantes.most_common() if familia(v) == fam]
            eleg, estado = (var[0] if var else fam), f"RUIDO → la más usada ({de})"
        js["elegida"] = {"fuente": eleg, "familia": familia(eleg), "estado": estado, "letra": est}
        (R / "_tipografia" / f"{ref}.fuentes.json").write_text(json.dumps(js, ensure_ascii=False, indent=1), encoding="utf-8")
        rk = js.get("ranking", {})
        out.append(f"## {ref}\n- ⭐ **fuente elegida: {eleg}** · {estado}\n- tinta: "
                   + " · ".join(f"{f} {p:.2f}" for f, p in rk.get("tinta", []))
                   + "\n" + "\n".join(f"- {l['t']:.2f} s «{l['ocr']}» · " + ", ".join(f"{f} {p:.2f}" for f, p in l["tinta"][:3])
                                      for l in js.get("lineas", [])) + "\n")
        print(f"   {ref}: {eleg} · {estado}")
    return out


if __name__ == "__main__":
    sys.exit(main())
