# -*- coding: utf-8 -*-
"""vo_editor.py — MODO VO del editor de retoques (11-10): una pieza «VO sobre b-roll» (`<proy>/<p>/storyboard.json`) traducida a lo
que la página YA entiende (b-roll `full` uno al lado del otro, subtítulo, textos en pantalla, inserts). Sólo funciones puras que arman
estructuras para `<id>.json`; el export (proxies, sugeridos, audio) vive en `exportar_editor.exportar_pieza_vo`.

CONTRATO VO de `<id>.json` (lo usa el aplicador VO, fase aparte). `vo: true` y:
  origen {storyboard, titulos_marca, timeline, base (av_nosubs.mp4), entregado (vN.mp4), palabras (vN.mp4.palabras.json), proyecto, pieza}
  broll[]   un `full` por beat: {id:"b<i>", beat:<i del storyboard.beats>, in:<segundo de entrada del clip|null>, t0/t1 = timeline.beats[i].out}
            + capas (`capa:true`, se dibujan ENCIMA de los beats; modo `insert` con `caja` 0-1):
              {id:"ins<k>", origen:{insert:<k de titulos_marca.insert>}}   (video redondeado; t0/t1 = palabra desde/hasta del sub)
              {id:"logo<k>", img:"<id>_logo<k>.png", origen:{logo:<k de titulos_marca.logo>}}   (PNG; ancho/cy del json → caja)
  carteles[] UNA LÍNEA de título = un cartel: {id:"t<k>l<r>", origen:{titulo:<k>, linea:<r>, dir, ret, curva, t_ent, push, partes}}
            texto/pal (color + fuente por palabra) salen de `titulos[k].lineas[r].partes`; desde = t0 del título + ret; hasta = t1.
  subs[]    UNA palabra por chunk (= `<entregado>.palabras.json`, 1:1 con los tokens del guión), `texto` ya en MAYÚSCULAS si la palabra
            está en `subs.mayus`, `partes` con el color de `subs.colores_palabra`; y = 1350 (base_y − 34, como el .ass de la marca).
  words[]   tokens del guión (con puntuación) con los tiempos de salida del timeline; `tw` = índice de la palabra del timeline
            (un `fix` que parte una palabra en dos comparte el mismo `tw`).
"""
import json
import re
import unicodedata
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
FONTS = EDIC / "fonts"
BLANCO, DORADO = "#E8EDF5", "#C1914C"
COL_TITULO = {None: BLANCO, "blanco": BLANCO, "dorado": DORADO}
TAM = {"rh": 92, "RH": 84, "serif": 118, "serifN": 118, "serifR": 118}      # = armar_video.TAM
TIT_ESCALA = 1.2                                                              # = titulos_marca.TIT_ESCALA
RH_ARCH, SERIF_IT_ARCH, SERIF_ARCH = "RedHatDisplay.ttf", "InstrumentSerif-Italic.ttf", "InstrumentSerif-Regular.ttf"
ARCH = {"rh": RH_ARCH, "RH": RH_ARCH, "serif": SERIF_IT_ARCH, "serifN": SERIF_IT_ARCH, "serifR": SERIF_ARCH}
# (familia, archivo relativo a EDIC/fonts, peso) — se SUMAN a `exportar_editor.FUENTES` sólo en la página global
FUENTES_VO = [
    ("Red Hat Display", "_candidatas2/RedHatDisplay[wght].ttf", 800),
    ("Instrument Serif Italic", "InstrumentSerif/InstrumentSerif-Italic.ttf", 400),
]
ESTILO_CARTEL_MARCA = {"id": "marca", "caja": None, "borde": None, "letra": BLANCO, "contorno": None, "contorno_fr": None, "acento": None}
ESTILO_SUB_MARCA = {"id": "marca", "font": "Red Hat Display", "peso": "ExtraBold", "mayus": False, "sub_bord": 0, "sub_shadow": 0,
                    "shadow_style": "silueta", "caja": False, "sub": 96, "tracking_pct": 0, "silueta_fuerza": 1.0, "karaoke": False,
                    "karaoke_caja": None, "karaoke_color": None, "una_palabra": True}
SUB_Y = 1350            # base_y 1384 − 34 (lo que escribe titulos_marca.ass_palabras)
CAJA_TOP_K = 1.34       # top del div del cartel = línea de base − 1,34·fs (padding 0,34 fs + línea de base ≈ 1,0 fs)
ANCHO_UTIL = 1080 - 2 * 70
ENTRADA = {"izq": "izquierda", "der": "derecha", "abajo": "sube", "arriba": "baja"}   # V21: `dir` = de dónde VIENE (arriba = entra bajando = «baja»; abajo = entra subiendo = «sube»)
SALIDA = {"arriba": "sube", "abajo": "baja", "izq": "izquierda", "der": "derecha"}    # V21: `dir_sal` = hacia dónde SE VA (sin la clave: hacia donde entró, con fundido = «fundido»)


def j(p, defecto=None):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return defecto


def norm(s):
    s = unicodedata.normalize("NFD", str(s).lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def palabras_guion(tl, guion_md, fix):
    """Tokens del guión con los tiempos de SALIDA del timeline (misma lógica que `titulos_marca.palabras_sub`, sin el hold)."""
    rep = {norm(a): b for a, b in (fix or {}).items()}
    wl = []
    for tw, w in enumerate(tl["words"]):
        partes = (rep.get(norm(w["text"])) or w["text"]).split()
        d = (w["e"] - w["s"]) / len(partes)
        for i, _ in enumerate(partes):
            wl.append((w["s"] + i * d, w["s"] + (i + 1) * d, tw))
    gtok = []
    for ln in Path(guion_md).read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*`\[[A-ZÁÉÍÓÚ ]+ \d+/\d+\]`\s*(.*)", ln)
        if m:
            gtok += m.group(1).split()
    if len(gtok) != len(wl):
        raise ValueError(f"guión {len(gtok)} palabras vs voz {len(wl)}")
    return [{"text": g, "s": round(s, 3), "e": round(e, 3), "tw": tw} for g, (s, e, tw) in zip(gtok, wl)]


def pal_sub(W, palabras_json, hold_max=0.3):
    """[(palabra, t0, t1)] del subtítulo: el `.palabras.json` que dejó titulos_marca.py; sin él, se recalcula (hold_max)."""
    pj = j(palabras_json) if palabras_json else None
    if pj and len(pj) == len(W):
        return [(w, float(s), float(e)) for w, s, e in pj]
    out = []
    for i, w in enumerate(W):
        sig = W[i + 1]["s"] if i + 1 < len(W) else 1e9
        out.append((w["text"].rstrip(".,;:"), w["s"], round(min(sig, w["e"] + hold_max), 3)))
    return out


def subs_marca(pal, cfg_subs):
    """Chunks `subs` de la página: una palabra por chunk, MAYÚSCULAS y color por palabra como titulos_marca.py."""
    cpal = {norm(k): v.upper() for k, v in (cfg_subs.get("colores_palabra") or {}).items()}
    my = cfg_subs.get("mayus", False)
    mayus = set(cpal) if my is True else {norm(k) for k in (my or [])}
    base_y = (cfg_subs.get("base_y", 1384)) - 34
    out = []
    for w, s, e in pal:
        txt = w.upper() if norm(w) in mayus else w
        col = cpal.get(norm(w))
        out.append({"t0": round(s, 3), "t1": round(e, 3), "texto": txt, "partes": [[txt, col]] if col else None, "y": float(base_y)})
    return out


def _font(clave, size):
    from PIL import ImageFont
    if clave in ("serif", "serifN"):
        return ImageFont.truetype(str(FONTS / "InstrumentSerif" / "InstrumentSerif-Italic.ttf"), size)
    if clave == "serifR":
        return ImageFont.truetype(str(FONTS / "InstrumentSerif" / "InstrumentSerif-Regular.ttf"), size)
    f = ImageFont.truetype(str(FONTS / "_candidatas2" / "RedHatDisplay[wght].ttf"), size)
    try:
        f.set_variation_by_axes([800])
    except Exception:  # noqa: BLE001
        pass
    return f


def ancho_linea(partes, esc):
    tot = 0.0
    for txt, _c, cl, *_x in partes:
        f = _font(cl, int(TAM[cl] * esc))
        tr = -0.015 * f.size if cl in ("rh", "RH") else 0.0
        tot += sum(f.getlength(c) for c in txt) + tr * max(0, len(txt) - 1)
    return tot


def carteles_titulos(tm, bt, esc_t=None):
    """UNA LÍNEA de cada título de marca = un cartel (la página tiene `entrada` por cartel; el título tiene una por línea)."""
    esc_t = esc_t if esc_t is not None else tm.get("escala_titulos", TIT_ESCALA)
    out = []
    for k, tit in enumerate(tm.get("titulos") or []):
        bs = tit.get("beats")
        t0 = tit["t0"] if "t0" in tit else float(bt[bs[0]][0])
        t1 = tit["t1"] if "t1" in tit else float(bt[bs[-1]][1])
        for r, ln in enumerate(tit.get("lineas") or []):
            partes = [(p[0], p[1], p[2]) for p in ln["partes"]]
            esc = esc_t
            tot = ancho_linea(partes, esc)
            if tot > ANCHO_UTIL:                       # png_renglon: si no entra en el ancho útil, achica todo
                esc *= ANCHO_UTIL / tot
            fs = round(TAM[partes[0][2]] * esc, 1)
            base = tit.get("base_y", 460) + int(r * tit.get("interlinea", 110) * esc_t)
            toks, pal, n = [], [], 0
            for txt, c, cl in partes:
                for w in txt.split():
                    e = {"k": n, "w": w, "color": COL_TITULO.get(c, BLANCO), "font": ARCH[cl]}
                    rel = round(TAM[cl] * esc / fs, 3)
                    if abs(rel - 1) > 0.005:
                        e["escala"] = rel
                    pal.append(e)
                    toks.append(w)
                    n += 1
            t_ent = tit.get("t_ent", 0.65)
            sal = tit.get("salida", 0.3)
            d_ = ln.get("dir", "izq")
            out.append({"id": f"t{k}l{r}", "texto": " ".join(toks), "auto": False, "opts": "",
                        "desde": round(t0 + ln.get("ret", 0.0), 2), "hasta": round(t1, 3),
                        "y": round(base - CAJA_TOP_K * fs, 1), "x": 540.0, "fs": fs, "estilo": "marca", "pal": pal,
                        "entrada": {"tipo": ENTRADA.get(d_, "fundido"), "ms": int(round(t_ent * 1000))},
                        "salida": {"tipo": SALIDA.get(ln.get("dir_sal"), "fundido"), "ms": int(round(sal * 1000))},
                        "oculta_sub": False, "nowrap": True,
                        "origen": {"titulo": k, "linea": r, "dir": d_, "dir_sal": ln.get("dir_sal"), "ret": ln.get("ret", 0.0), "curva": tit.get("curva", "cubica"),
                                   "t_ent": t_ent, "push": tit.get("push"), "base_y": tit.get("base_y", 460),
                                   "partes": [[p[0], p[1], p[2]] for p in ln["partes"]]}})
    return out


def caja_cuadrada(lado, cy, W=1080, H=1920):
    return [round((W - lado) / 2 / W, 4), round((cy - lado / 2) / H, 4), round((W + lado) / 2 / W, 4), round((cy + lado / 2) / H, 4)]


def bloques_broll(bm, tl, tm, pal, banco_idx, es_caminando, tope_para, out_dir, id_):
    """16 beats `full` + capas (insert/logo). `bm` = LT.broll_vo(); `pal` = [(palabra, t0, t1)] del sub."""
    broll = []
    for b in bm:
        x = {"id": f"b{b['beat']}", "t0": b["t0"], "t1": b["t1"], "modo": "full", "clip": b["clip"],
             "banco": banco_idx.get(b["clip"].lower()), "fuente": b["fuente"], "orig": True, "beat": b["beat"], "in": b.get("in"),
             "caminando": es_caminando(b["clip"]), "tope": tope_para(b["clip"]),
             "entrada": {"tipo": "corte"}, "salida": {"tipo": "corte"}}
        broll.append(x)
    bt = [bb["out"] for bb in tl["beats"]]
    wp = {}
    for w, s, e in pal:
        wp.setdefault(norm(w), []).append((s, e))
    for k, ins in enumerate(tm.get("insert") or []):
        t0 = wp[norm(ins["desde_palabra"])][0][0] if "desde_palabra" in ins else ins["t0"]
        t1 = wp[norm(ins["hasta_palabra"])][-1][1] if "hasta_palabra" in ins else ins["t1"]
        clip = Path(str(ins["clip"])).name
        broll.append({"id": f"ins{k}", "t0": round(t0, 3), "t1": round(t1, 3), "modo": "insert", "clip": clip,
                      "banco": banco_idx.get(clip.lower()), "fuente": "titulos_marca.json", "orig": True, "capa": True,
                      "caja": caja_cuadrada(ins.get("lado", 560), ins.get("cy", 470)), "caminando": False, "tope": 99,
                      "entrada": {"tipo": "asienta", "ms": int(round(ins.get("t_ent", 0.25) * 1000))}, "salida": {"tipo": "corte"},
                      "origen": {"insert": k, "in": ins.get("in", 0), "radio": ins.get("radio", 32), "fade": ins.get("fade", 0.2)}})
    for k, lg in enumerate(tm.get("logo") or []):
        bs = lg.get("beats")
        t0 = lg["t0"] if "t0" in lg else float(bt[bs[0]][0])
        t1 = lg["t1"] if "t1" in lg else float(bt[bs[-1]][1])
        from PIL import Image
        im = Image.open(lg["png"]).convert("RGBA")
        im = im.crop(im.getchannel("A").getbbox())
        ancho = lg.get("ancho", 620)
        alto = round(im.height * ancho / im.width)
        web = im.resize((min(ancho, 620) // 2 * 2, max(2, round(alto * (min(ancho, 620) // 2 * 2) / ancho))), Image.LANCZOS)
        nombre = f"{id_}_logo{k}.png"
        web.save(Path(out_dir) / nombre, optimize=True)
        cy = lg.get("cy", 470)
        broll.append({"id": f"logo{k}", "t0": round(t0, 3), "t1": round(t1, 3), "modo": "insert", "clip": Path(lg["png"]).name, "banco": None,
                      "fuente": "titulos_marca.json", "orig": True, "capa": True, "img": nombre,
                      "caja": [round((1080 - ancho) / 2 / 1080, 4), round((cy - alto / 2) / 1920, 4),
                               round((1080 + ancho) / 2 / 1080, 4), round((cy + alto / 2) / 1920, 4)],
                      "caminando": False, "tope": 99, "entrada": {"tipo": "corte"}, "salida": {"tipo": "corte"},
                      "origen": {"logo": k, "ancho": ancho, "cy": cy, "t_ent": lg.get("t_ent", 0.9), "salida": lg.get("salida", 0.3)}})
    return broll


def entregado_de(r, dl):
    """El mp4 que Leandro vio: `Downloads/MUESTRA-*.mp4` cuyo tamaño = algún `edit/vN.mp4` (el de mayor N); si no, el vN más alto.
    → (ruta del mp4 en edit/, título = nombre de la MUESTRA o del vN)."""
    e = r / "edit"
    vs = sorted(e.glob("v[0-9]*.mp4"), key=lambda q: int(re.sub(r"\D", "", q.stem) or 0))
    muestras = [m for m in dl.glob("MUESTRA-*.mp4") if not m.name.endswith(".palabras.json")]
    for v in reversed(vs):
        for m in muestras:
            if m.stat().st_size == v.stat().st_size:
                return v, m.stem
    return (vs[-1], vs[-1].stem) if vs else (None, None)
