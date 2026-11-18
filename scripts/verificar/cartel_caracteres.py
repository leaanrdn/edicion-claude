# -*- coding: utf-8 -*-
"""cartel_caracteres.py — GATE (PLAYGROUND, 22-10 noche): TODO texto que NO es subtítulo (cartel / texto en pantalla)
cumple el estándar de caracteres, renglones, ancho y tamaño. Leandro: «haz un control entonces. era básico».

    python scripts/verificar/cartel_caracteres.py <proy> <adN> [--json] [--sin-video] [--cuadros 3]
    (rc 0 verde · rc 1 ROJO · «sin medir: motivo» NO es rojo, se dice. <proy> relativo a Downloads o absoluto)

REGLAS QUE MIDE (vigentes 22-10; SUBTÍTULO = lo que se dice · CARTEL = fijo, estático · TEXTO EVENTUAL = énfasis puntual):
  (T2, 22-10 noche — pisa la versión PLAYGROUND «con caja se mide la letra»)
  1. Renglón TODO en MAYÚSCULA ≤ 15 caracteres · renglón en ORACIÓN ≤ 22 (palabras clave en mayúscula no lo vuelven MAYÚS).
     Con espacios y signos; la tilde no suma una letra.
  2. ≤ 3 renglones.
  3. SIN fondo: el renglón más largo mide el 75 % del ancho (810 px de 1080) ± 2 % (788-832 px). CON fondo: la CAJA entera
     al 75 % ± 2 %. (24-10, §15c: con UN SOLO renglón se acepta hasta 94 %; 2-3 renglones, 75 %.) En TINTA REAL: diferencia de cuadros `edit/final_txt.mp4` − `edit/final.mp4`. Excepción «tope»: si la
     mayúscula ya está en el tope de 140 px (palabra corta) puede quedar más angosto → no es rojo. Mayúscula > 140 px = rojo.
  5. Cards (T8): letra ≥ 45 px sólo si cards.json trae el tamaño; las capturas reales se avisan «sin medir».
  4. Tamaño ≥ mínimo por tipografía (`scripts/comun/minimo_tipografia.py`, nivel «piso»: alto de «l» ≥ minimo_px).

DE DÓNDE SALEN LOS DATOS (nada se inventa; si falta algo se dice «sin medir: motivo»):
  · texto / estilo / tipografía / ventana: `<proy>/_edicion.json` (`cartel` str o lista {texto, opts}), enriquecido con el
    sidecar `edit/final_txt*.json` de `texto_pantalla.py` (renglones reales, fs real, fases con t0/t1) cuando el texto coincide.
    Los `final_txt_N.json` que no están en `_edicion.json` son pasos intermedios (H46 ad5): no forman parte del entregable
    y se ignoran (se avisa). Sin ventana en config ni sidecar, se DEDUCE del video (cuándo difieren final_txt y final).
  · renglones y caracteres: del sidecar si trae `renglones`. Sin sidecar se DEDUCEN del video: se cuentan los renglones de la
    tinta y se reparten las palabras del texto entre ellos para que los anchos (PIL) calcen con los del video (error > 8 % →
    «car. sin medir»). El tamaño sin sidecar sale del mismo calce.
  · ancho: SÓLO del video (tinta). Sin `final.mp4`/`final_txt.mp4`, o con `final.mp4` más nuevo que `final_txt.mp4` (la
    diferencia ya no vale) → «sin medir ancho». (16-11) CON caja: la diferencia pierde el borde de una caja clara sobre fondo
    claro y nunca lo inventa → si el PNG quemado (sidecar `ancho_pct`, cartel sin fases) es más ancho, manda el sidecar.
CUBRE: carteles de `_edicion.json`/sidecar con y sin caja, en fases (cada fase con su ventana).
NO CUBRE: estilo `renglon` (titular apilado: cada renglón con su tamaño), textos eventuales / presets (ugc-dinámico, remotion:
  no dejan sidecar ni entrada en `_edicion.json`), rótulos/placas/cards/iconos de `compose.json`, subtítulos (otra clase),
  dos carteles a la vez en pantalla (la diferencia los junta).

CÓMO SE ENCHUFARÍA AL CIERRE (NO hecho: `cierre_pieza.py` tiene cambios de otra sesión): en `scripts/verificar/cierre_pieza.py`,
junto a `cartel_max_renglones` / `cartel_hook_una_altura`, agregar un paso NO declarable
`("cartel_caracteres", [sys.executable, "scripts/verificar/cartel_caracteres.py", tanda, pieza])` (rc 1 = pieza en rojo) y en
`etapa_pieza.py` (etapa «texto», después de quemar el cartel). API para otros scripts: `medir_pieza(tdir, pieza) -> dict`.
"""
import argparse
import itertools
import json
import re
import subprocess
import sys
import time
import unicodedata
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
DL = Path.home() / "Downloads"
W, H = 1080, 1920
MAX_CAR, MAX_ORA, MAX_REN = 15, 22, 3     # T2 22-10 noche: renglón todo MAYÚSCULA <= 15 · renglón en oración <= 22 · <= 3 renglones
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import decisiones as _D  # noqa: E402  (scripts/comun/decisiones/cartel_ancho.json; 24-10 §15c)
PCT, TOL_PCT = _D.valor("cartel_ancho", "pct_default"), _D.valor("cartel_ancho", "tolerancia_pct")
PCT_1R_MAX = _D.valor("cartel_ancho", "pct_max_un_renglon")   # UN solo renglón puede llegar hasta acá (2-3 renglones: PCT ± TOL)


def rango_ancho(renglones):
    """-> (lo, hi) del % de ancho permitido. 1 renglón: de 75-TOL hasta 94 %; 2-3 renglones (o sin medir): 75 % ± TOL."""
    lo, hi = PCT - TOL_PCT, PCT + TOL_PCT
    if renglones == _D.valor("cartel_ancho", "renglones_un_renglon"):
        hi = PCT_1R_MAX
    return lo, hi

PCT_COMPACTA, TOL_COMPACTA = 56.0, 3.0      # CON FONDO, variante «compacta» (H59 ad5): % de la LETRA, no de la caja
CAP_TOPE = 140                             # T2: tope de alto de mayúscula (era 200); más angosto que 75 % POR el tope = OK
LETRA_CARD_MIN = 45                        # T8: letra de una card >= 45 px (sólo si cards.json la trae)


def es_mayus(renglon, estilo=None):
    """Renglón MAYÚSCULA = estilo que fuerza mayúsculas o TODAS sus letras en mayúscula. Una oración con palabras clave en
    mayúscula («tu CEREBRO se acostumbró») NO es MAYÚS: tiene minúsculas."""
    if estilo in MAYUS:
        return True
    letras = [c for c in _norm(renglon) if c.isalpha()]
    return bool(letras) and all(c.isupper() for c in letras)
CON_CAJA = {"blanca", "invertida", "tintada", "amarillo", "roja", "verde", "negra", "amarilla"}
MAYUS = {"mayuscula"}
FUENTE_ESTILO = {"mayuscula": "Montserrat/static/MontserratApretada-ExtraBold.ttf"}
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0


# ───────────────────────── datos de la pieza ─────────────────────────
def _num(o, flag):
    m = re.search(rf"{re.escape(flag)}\s+(-?[\d.]+)", o)
    return float(m.group(1)) if m else None


def _opt(o, flag):
    m = re.search(rf"{re.escape(flag)}\s+(\"[^\"]+\"|'[^']+'|\S+)", o)
    return m.group(1).strip("\"'") if m else None


def _resolver_fuente(opts, estilo):
    f = _opt(opts, "--fuente")
    cand = []
    if f:
        p = Path(f)
        cand += [p] if p.is_absolute() else [EDIC / f, Path("C:/Users/user/Downloads/EdicionClaude") / f]
    elif estilo in FUENTE_ESTILO:
        cand.append(EDIC / "fonts" / FUENTE_ESTILO[estilo])
    else:
        cand.append(EDIC / "fonts" / "Poppins" / "Poppins-Bold.ttf")
    for c in cand:
        if c.exists():
            return c
    return None


def _norm(t):
    return unicodedata.normalize("NFC", str(t))


def _cmp(t):
    return " ".join(_norm(t).replace("\n", " ").replace("*", "").replace("_", "").upper().split())


def _cars(r):
    return len(_norm(r).replace("*", ""))


def _solo_eventuales(tdir, pieza):
    try:
        cv = (json.loads((tdir / "_edicion.json").read_text(encoding="utf-8")).get(pieza) or {}).get("cartel")
    except Exception:
        return False
    return isinstance(cv, list) and bool(cv) and all(isinstance(c, dict) and c.get("eventual") for c in cv)


def _config(tdir, pieza):
    try:
        ed = json.loads((tdir / "_edicion.json").read_text(encoding="utf-8"))
    except Exception:
        return []
    pc = ed.get(pieza) if isinstance(ed.get(pieza), dict) else {}
    cv = pc.get("cartel")
    if isinstance(cv, list):
        # 22-10 noche: `"eventual": true` = TEXTO EVENTUAL (no cartel), no se mide como cartel (H46 ad1 «3»)
        return [{"texto": str(c.get("texto", "")), "opts": str(c.get("opts", ""))} for c in cv
                if isinstance(c, dict) and not c.get("eventual")]
    if cv:
        return [{"texto": str(cv), "opts": str(pc.get("cartel_opts", ""))}]
    return []


def armar_items(tdir, pieza):
    """-> (items, avisos). El entregable es `final_txt.mp4`; los `final_txt_N.mp4` son pasos intermedios que NO forman una
    cadena fiable (medido H46 ad5), así que el video se compara SIEMPRE contra `final.mp4`.
    item = dict(nombre, texto, estilo, opts, fases[{texto, renglones|None, t0, t1}], fs, video, previo)."""
    edit = tdir / pieza / "edit"
    cfg = _config(tdir, pieza)
    avisos = []
    base, video = edit / "final.mp4", edit / "final_txt.mp4"
    sidecars = {}
    for s in sorted(edit.glob("final_txt*.json")):
        if re.fullmatch(r"final_txt(_\d+)?\.json", s.name):
            try:
                sidecars[s.stem] = json.loads(s.read_text(encoding="utf-8"))
            except Exception:
                avisos.append(f"{s.name} ilegible")
    fuentes, usados = [], set()
    if cfg:
        for k, c in enumerate(cfg):
            sc = None
            for nom, d in sidecars.items():
                if nom not in usados and _cmp(d.get("texto", "")) == _cmp(c["texto"]):
                    sc = (nom, d)
                    usados.add(nom)
                    break
            fuentes.append((sc[0] if sc else f"config[{k}]", c["texto"], c["opts"], sc[1] if sc else None))
        sobran = [n for n in sidecars if n not in usados]
        if sobran:
            avisos.append(f"{len(sobran)} sidecar(s) sin cartel en _edicion.json (pasos intermedios; se ignoran): {', '.join(sobran)}")
    elif not _solo_eventuales(tdir, pieza):     # config con sólo textos eventuales → sus sidecars tampoco son carteles
        for nom, d in sidecars.items():
            fuentes.append((nom, d.get("texto", ""), "", d))
    items = []
    for nom, texto, opts, d in fuentes:
        estilo = (d or {}).get("estilo") or _opt(opts, "--estilo") or "blanca"
        fases = []
        for f in ((d or {}).get("fases") or []):
            fases.append({"texto": f.get("texto", ""), "renglones": f.get("renglones") if isinstance(f.get("renglones"), list) else None,
                          "t0": f.get("t0"), "t1": f.get("t1")})
        if not fases:
            ren = d.get("renglones") if d and isinstance(d.get("renglones"), list) else None
            if ren is None and d and isinstance(d.get("renglones_texto"), list):    # 22-10 noche: cartel único (texto_pantalla)
                ren = d["renglones_texto"]
            fases = [{"texto": texto, "renglones": ren, "t0": _num(opts, "--desde"), "t1": _num(opts, "--hasta")}]
        items.append({"nombre": nom, "texto": texto, "estilo": estilo, "opts": opts, "fases": fases,
                      "fs": (d or {}).get("fs"), "video": video, "previo": base,
                      "ancho_pct_png": None if (d or {}).get("fases") else (d or {}).get("ancho_pct"),
                      "colores": (d or {}).get("colores"),       # 16-11: caja/letra quemadas (cartel_contraste.colores_caja)
                      "con_desde": _num(opts, "--desde") is not None or bool((d or {}).get("fases"))})
    return items, avisos


# ───────────────────────── video ─────────────────────────
_CACHE = {}


def _cuadro(ruta, t):
    k = (str(ruta), round(t, 3))
    if k not in _CACHE:
        cmd = ["ffmpeg", "-v", "error", "-ss", f"{max(0.0, t):.3f}", "-i", str(ruta), "-frames:v", "1",
               "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"]
        raw = subprocess.run(cmd, capture_output=True, creationflags=NO_WINDOW).stdout
        _CACHE[k] = np.frombuffer(raw, np.uint8).reshape(H, W) if len(raw) == W * H else None
    return _CACHE[k]


def _baja_res(ruta, fps=4):
    cmd = ["ffmpeg", "-v", "error", "-i", str(ruta), "-vf", f"fps={fps},scale=270:480", "-f", "rawvideo", "-pix_fmt", "gray", "-"]
    raw = subprocess.run(cmd, capture_output=True, creationflags=NO_WINDOW).stdout
    n = len(raw) // (270 * 480)
    return np.frombuffer(raw[: n * 270 * 480], np.uint8).reshape(n, 480, 270)


def detectar_segmentos(previo, video, fps=4):
    """[(t0, t1)] donde final_txt difiere de final (baja resolución, 4 cuadros/s)."""
    A, B = _baja_res(previo, fps), _baja_res(video, fps)
    n = min(len(A), len(B))
    seg, ini = [], None
    for i in range(n):
        hay = int((np.abs(A[i].astype(np.int16) - B[i].astype(np.int16)) > 60).sum()) >= 25
        if hay and ini is None:
            ini = i
        if not hay and ini is not None:
            seg.append((ini / fps, i / fps))
            ini = None
    if ini is not None:
        seg.append((ini / fps, n / fps))
    out = []
    for s in seg:                          # une huecos ≤ 0,3 s
        if out and s[0] - out[-1][1] <= 0.3:
            out[-1] = (out[-1][0], s[1])
        else:
            out.append(s)
    return [s for s in out if s[1] - s[0] >= 0.4]


def _corridas(proj, min_px):
    ys = np.where(proj >= min_px)[0]
    if not len(ys):
        return []
    runs, a, b = [], ys[0], ys[0]
    for y in ys[1:]:
        if y == b + 1:
            b = y
        else:
            runs.append([a, b])
            a = b = y
    runs.append([a, b])
    return runs


def _filas(mask, n=None):
    """mask recortada -> [(y0, y1, x0, x1)] por renglón. n = renglones esperados (agrupa por los n-1 huecos mayores)."""
    runs = _corridas(mask.sum(1), 2)
    if not runs:
        return []
    if n and len(runs) >= n:
        cortes = sorted(sorted(range(len(runs) - 1), key=lambda i: runs[i + 1][0] - runs[i][1], reverse=True)[: n - 1])
    else:
        alto = max(r[1] - r[0] + 1 for r in runs)
        cortes = [i for i in range(len(runs) - 1) if runs[i + 1][0] - runs[i][1] >= 0.16 * alto]
    grupos, ini = [], 0
    for c in cortes + [len(runs) - 1]:
        grupos.append((runs[ini][0], runs[c][1]))
        ini = c + 1
    out = []
    for y0, y1 in grupos:
        cols = np.where(mask[y0:y1 + 1].sum(0) >= 2)[0]
        if len(cols):
            out.append((y0, y1, int(cols.min()), int(cols.max())))
    return out


def medir_cuadro(prev, new, caja, n=None, hint_y=None):
    """-> dict(filas=[(y0,y1,x0,x1) absolutos], bbox, grupos) | {"ruido"} | None.
    Si la diferencia tiene varios elementos separados (rótulo arriba + cartel abajo), se mide el que está más cerca de
    `hint_y` (el `--y-manual` / `y` del cartel) o, sin pista, el de más tinta."""
    df = np.abs(new.astype(np.int16) - prev.astype(np.int16))
    d = df > (60 if caja else 90)
    rows = _corridas(d.sum(1), 12)
    if not rows:
        return None
    cl = [rows[0][:]]
    for r_ in rows[1:]:
        if r_[0] - cl[-1][1] < 80:
            cl[-1][1] = r_[1]
        else:
            cl.append(r_[:])
    if len(cl) > 1:
        if hint_y is not None:
            cl = [min(cl, key=lambda c_: abs(c_[0] - hint_y))]
        else:
            cl = [max(cl, key=lambda c_: int(d[c_[0]:c_[1] + 1].sum()))]
    y0, y1 = int(cl[0][0]), int(cl[0][1])
    c = np.where(d[y0:y1 + 1].sum(0) >= 12)[0]
    if not len(c):
        return None
    x0, x1 = int(c.min()), int(c.max())
    if (y1 - y0) > 1100 or (x1 - x0) < 20:
        return {"ruido": True, "bbox": (x0, y0, x1, y1)}
    if caja:
        m = 12
        sub = new[y0 + m:y1 - m, x0 + m:x1 - m]
        if sub.size == 0:
            return None
        bg = int(np.bincount(sub.ravel()).argmax())
        let = np.zeros_like(d)
        let[y0 + m:y1 - m, x0 + m:x1 - m] = np.abs(sub.astype(np.int16) - bg) > 60
    else:
        let = d
    fil = _filas(let[y0:y1 + 1, x0:x1 + 1], n)
    fil = [(a + y0, b + y0, c_ + x0, e + x0) for a, b, c_, e in fil]
    if not caja:
        # sin caja: las palabras de color (rojas) quedan por debajo del umbral fuerte → el ancho de cada renglón se toma
        # con un umbral más bajo DENTRO de su franja de filas (el halo de la sombra suma ≲ 1-2 %)
        fil2 = []
        for a, b, c_, e in fil:
            cols = np.where((df[a:b + 1] > 45).sum(0) >= 4)[0]
            fil2.append((a, b, min(c_, int(cols.min())) if len(cols) else c_, max(e, int(cols.max())) if len(cols) else e))
        fil = fil2
    fil = [tuple(int(v) for v in f) for f in fil]
    return {"filas": fil, "bbox": (x0, y0, x1, y1)}


def tiempos_muestra(t0, t1, k):
    if t1 is None:
        return [t0 + 1.0]
    d = t1 - t0
    if d < 0.6:
        return [t0 + d / 2]
    ini = t0 + min(0.45, d * 0.3)
    fin = t1 - min(0.12, d * 0.1)
    if k <= 1 or fin - ini < 0.2:
        return [(ini + fin) / 2]
    return [ini + (fin - ini) * i / (k - 1) for i in range(k)]


# ───────────────────────── texto ↔ renglones ─────────────────────────
def _fuente_pil(fuente, fs):
    from PIL import ImageFont
    return ImageFont.truetype(str(fuente), fs)


def _ancho_pil(f, s):
    b = f.getbbox(s)
    return b[2] - b[0]


def deducir_renglones(texto, estilo, fuente, anchos):
    """Reparte las palabras en len(anchos) renglones de modo que los anchos PIL (escala común) calcen con los del video.
    -> (renglones, fs_estimado, error_rel) o None."""
    pal = _norm(texto).replace("*", "").replace("\n", " ").split()
    n = len(anchos)
    if n < 1 or len(pal) < n or len(pal) > 16:
        return None
    f = _fuente_pil(fuente, 200)
    mejor = None
    for cortes in itertools.combinations(range(1, len(pal)), n - 1):
        lim = (0,) + cortes + (len(pal),)
        rs = [" ".join(pal[lim[i]:lim[i + 1]]) for i in range(n)]
        pw = [_ancho_pil(f, r.upper() if estilo in MAYUS else r) for r in rs]
        den = sum(p * p for p in pw)
        if not den:
            continue
        s = sum(p * a for p, a in zip(pw, anchos)) / den
        err = (sum((p * s - a) ** 2 for p, a in zip(pw, anchos)) / sum(a * a for a in anchos)) ** 0.5
        if mejor is None or err < mejor[0]:
            mejor = (err, rs, 200 * s)
    return (mejor[1], mejor[2], mejor[0]) if mejor else None


# ───────────────────────── una pieza ─────────────────────────
def medir_pieza(tdir, pieza, video=True, cuadros=4):
    t_ini = time.time()
    edit = tdir / pieza / "edit"
    items, avisos = armar_items(tdir, pieza)
    res = {"tanda": tdir.name, "pieza": pieza, "textos": [], "avisos": avisos}
    try:
        import minimo_tipografia as MT
        import texto_estandar as TE
    except Exception as ex:  # noqa: BLE001
        res["avisos"].append(f"sin minimo_tipografia/texto_estandar: {ex}")
        MT = TE = None
    base, vtxt = edit / "final.mp4", edit / "final_txt.mp4"
    video_ok, motivo_video = video, None
    if video and not (base.exists() and vtxt.exists()):
        video_ok, motivo_video = False, "falta final.mp4 / final_txt.mp4"
    elif video and base.stat().st_mtime > vtxt.stat().st_mtime + 1:
        video_ok, motivo_video = False, "final.mp4 es más nuevo que final_txt.mp4 (la diferencia ya no vale)"
    elif not video:
        motivo_video = "--sin-video"
    segs = None
    for it in items:
        estilo = it["estilo"]
        hint_y = _num(it["opts"], "--y-manual")
        if hint_y is None:
            hint_y = _num(it["opts"], "--y")
        fuente = _resolver_fuente(it["opts"], estilo)
        for fi, fa in enumerate(it["fases"]):
            r = {"item": it["nombre"], "fase": fi + 1 if len(it["fases"]) > 1 else None, "texto": fa["texto"] or it["texto"],
                 "estilo": estilo, "fuente": fuente.name if fuente else None, "t0": fa["t0"], "t1": fa["t1"],
                 "car": None, "renglones": None, "renglon_textos": None, "ancho_pct": None, "ancho_px": None, "cap_px": None,
                 "alto_l_px": None, "minimo_px": None, "fs": None, "rojos": [], "sin_medir": [], "info": [], "caja": None,
                 "t_muestra": None, "filas_px": None, "veredicto": None}
            res["textos"].append(r)
            if estilo == "renglon":
                r["sin_medir"].append("estilo renglon (titular apilado, cada renglón con su tamaño): no cubierto")
                r["veredicto"] = "SIN MEDIR"
                continue
            rens = [str(x) for x in fa["renglones"]] if fa.get("renglones") else None
            anchos_video = None
            if not video_ok:
                r["sin_medir"].append(f"ancho: {motivo_video}")
            else:
                t0, t1 = fa["t0"], fa["t1"]
                if t0 is None:
                    if segs is None:
                        segs = detectar_segmentos(base, vtxt)
                    if segs:
                        t0, t1 = max(segs, key=lambda s: s[1] - s[0])
                        r["t0"], r["t1"] = round(t0, 2), round(t1, 2)
                        r["info"].append(f"ventana deducida del video ({t0:.1f}-{t1:.1f} s)")
                if t0 is None:
                    r["sin_medir"].append("ancho: no encuentro cuándo está el cartel (final_txt = final)")
                else:
                    muestras = []
                    for t in tiempos_muestra(float(t0), None if t1 is None else float(t1), cuadros):
                        a, b = _cuadro(base, t), _cuadro(vtxt, t)
                        if a is None or b is None:
                            continue
                        m = medir_cuadro(a, b, estilo in CON_CAJA, len(rens) if rens else None, hint_y)
                        if m and m.get("filas"):
                            muestras.append((t, m))
                        elif m and m.get("ruido"):
                            r["info"].append(f"cuadro {t:.2f} s ruidoso (la diferencia abarca demasiado)")
                    if not muestras:
                        r["sin_medir"].append("ancho: no encuentro la tinta del cartel en el video en su ventana")
                    else:
                        # el cuadro con el cartel COMPLETO = el de renglón más largo (en la entrada se va revelando)
                        t_sel, msel = max(muestras, key=lambda tm: max(f[3] - f[2] + 1 for f in tm[1]["filas"]))
                        anchos_video = [f[3] - f[2] + 1 for f in msel["filas"]]
                        r["caja"], r["t_muestra"] = list(msel["bbox"]), round(t_sel, 2)
                        r["filas_px"] = [list(f) for f in msel["filas"]]
            # ── renglones y caracteres
            fs = it["fs"]
            if rens is None and fuente and anchos_video:
                ded = deducir_renglones(r["texto"], estilo, fuente, anchos_video)
                if ded and ded[2] <= 0.08:
                    rens, fs = ded[0], ded[1]
                    r["info"].append(f"renglones deducidos del video (calce {100 * ded[2]:.1f} %)")
                else:
                    r["sin_medir"].append("car.: no logro repartir las palabras en los renglones del video (calce > 8 %)")
            elif rens is None:
                r["sin_medir"].append("car.: sin renglones de sidecar ni video")
            if anchos_video and rens and len(anchos_video) != len(rens):
                r["info"].append(f"el video tiene {len(anchos_video)} renglones y el sidecar {len(rens)}")
            if rens:
                r["renglon_textos"], r["car"], r["renglones"] = rens, [_cars(x) for x in rens], len(rens)
            elif anchos_video:
                r["renglones"] = len(anchos_video)
            # ── reglas 1 y 2
            if r["car"]:
                for k_, (rt_, cn_) in enumerate(zip(rens, r["car"])):
                    lim_, clase_ = (MAX_CAR, "MAYÚSCULA") if es_mayus(rt_, estilo) else (MAX_ORA, "oración")
                    if cn_ > lim_:
                        r["rojos"].append(f"{cn_} caracteres en un renglón {clase_} («{rt_}»): el máximo es {lim_} → reescribir más corto")
            if r["renglones"] and r["renglones"] > MAX_REN:
                r["rojos"].append(f"{r['renglones']} renglones: el máximo es {MAX_REN}")
            # ── tamaño
            if fuente and fs:
                r["fs"] = round(float(fs), 1)
                if TE:
                    r["cap_px"] = round(float(fs) * TE.cap_ratio(fuente), 1)
            # ── regla 3: ancho
            if anchos_video:
                w = max(anchos_video)
                quien = "el renglón más largo"
                if estilo in CON_CAJA and r.get("caja"):      # T2: CON FONDO se mide la CAJA entera (sin fondo, la letra)
                    w = int(r["caja"][2] - r["caja"][0] + 1)
                    quien = "la CAJA"
                    # (16-11, test_cartel_reflow_caja) caja clara sobre fondo claro: la diferencia mide la LETRA (H72-LEAN ad7 70,9 % vs
                    # 74,4 % quemado). Nunca inventa caja → manda el mayor de video y PNG quemado.
                    w_png = round(W * float(it["ancho_pct_png"]) / 100) if it.get("ancho_pct_png") else 0
                    if w_png > w + 4:
                        r["info"].append(f"caja: el video ve {100.0 * w / W:.1f} % (borde perdido contra el fondo); el PNG quemado mide "
                                         f"{it['ancho_pct_png']} %")
                        w = w_png
                r["ancho_px"], r["ancho_pct"] = w, round(100.0 * w / W, 1)
                tope = bool(r["cap_px"] and r["cap_px"] >= CAP_TOPE * 0.97)
                lo, hi = rango_ancho(r.get("renglones"))
                # (22-10 noche, Leandro, punto 10) CON FONDO hay 2 variantes, sin fija: la CAJA al 75 % o la «COMPACTA» de
                # H59 ad5 (letra del renglón más largo ≈56 % del ancho, mayúscula ≈58 px); se elige por el espacio.
                letra_pct = None
                if quien == "la CAJA" and r["fs"] and TE:
                    letra_pct = round(100.0 * (w - 2 * TE.PAD_X_FS * float(fs)) / W, 1)
                if letra_pct is not None and PCT_COMPACTA - TOL_COMPACTA <= letra_pct <= PCT_COMPACTA + TOL_COMPACTA:
                    r["info"].append(f"variante COMPACTA (letra {letra_pct} % del ancho, caja {r['ancho_pct']} %)")
                    r["compacta"] = True
                elif r["ancho_pct"] > hi:
                    r["rojos"].append(f"{quien} mide {r['ancho_pct']} % del ancho: la regla es {PCT:g} % (±{TOL_PCT:g})"
                                      + (f"; con 1 solo renglón hasta {PCT_1R_MAX:g} %" if r.get("renglones") == 1 else f" (hasta {PCT_1R_MAX:g} % sólo con 1 renglón)"))
                elif r["ancho_pct"] < lo:
                    if tope:
                        r["info"].append(f"tope: la mayúscula ya está en el tope de {CAP_TOPE} px (palabra corta), puede quedar más angosto")
                        r["tope"] = True
                    else:
                        r["rojos"].append(f"{quien} mide sólo {r['ancho_pct']} % del ancho: la regla es {PCT:g} % (±{TOL_PCT:g}) → reescribir más largo/corto, nunca bajo el mínimo")
            if r["cap_px"] and r["cap_px"] > CAP_TOPE * 1.03:
                r["rojos"].append(f"la mayúscula mide {r['cap_px']:.0f} px: el tope es {CAP_TOPE} px")
            # ── regla 4: mínimo por tipografía
            if MT and fuente and fs:
                try:
                    r["minimo_px"] = round(MT.minimo_px(fuente, "piso"), 1)
                    r["alto_l_px"] = float(MT._alto_l(str(fuente), int(round(float(fs)))))
                    if r["alto_l_px"] < r["minimo_px"] - 0.5:
                        r["rojos"].append(f"la letra es más chica que el mínimo de su tipografía ({r['alto_l_px']:.0f} px de «l» < {r['minimo_px']:.0f} px)")
                except Exception as ex:  # noqa: BLE001
                    r["sin_medir"].append(f"mínimo por tipografía: {ex}")
            elif not fuente:
                r["sin_medir"].append("mínimo por tipografía: no encuentro el archivo de la fuente")
            elif not fs:
                r["sin_medir"].append("mínimo por tipografía: sin tamaño")
            r["veredicto"] = "ROJO" if r["rojos"] else ("OK" if not r["sin_medir"] else "OK (parcial)")
            if not r["rojos"] and r["ancho_pct"] is None and r["car"] is None:
                r["veredicto"] = "SIN MEDIR"
    # T8 (22-10 noche): cards con letra >= 45 px, SI se puede medir (cards.json con letra_px/font_px/fs; las capturas reales no la traen)
    try:
        cj = json.loads((tdir / pieza / "cards" / "cards.json").read_text(encoding="utf-8"))

        def _letras(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k in ("letra_px", "font_px", "fontsize", "fs") and isinstance(v, (int, float)):
                        yield float(v)
                    else:
                        yield from _letras(v)
            elif isinstance(o, list):
                for v in o:
                    yield from _letras(v)
        ls = list(_letras(cj))
        if ls and min(ls) < LETRA_CARD_MIN:
            res["textos"].append({"item": "cards", "fase": None, "texto": "cards.json", "estilo": "card", "rojos":
                                  [f"card con letra de {min(ls):.0f} px: el mínimo es {LETRA_CARD_MIN} px"], "sin_medir": [], "info": [],
                                  "car": None, "renglones": None, "ancho_pct": None, "cap_px": None, "minimo_px": None, "veredicto": "ROJO"})
        elif not ls:
            res["avisos"].append("cards: letra >= 45 px sin medir (capturas reales, cards.json sin tamaño de letra)")
    except Exception:  # noqa: BLE001
        pass
    res["segundos"] = round(time.time() - t_ini, 1)
    res["rojo"] = any(t["rojos"] for t in res["textos"])
    return res


def linea(r):
    car = "/".join(str(c) for c in r["car"]) if r["car"] else "?"
    ren = r["renglones"] if r["renglones"] else "?"
    pct = f"{r['ancho_pct']:.0f} %" if r["ancho_pct"] is not None else "?"
    cap = f"{r['cap_px']:.0f} px" if r["cap_px"] else "?"
    mn = f"{r['minimo_px']:.0f} px de «l»" if r["minimo_px"] else "?"
    fase = f" f{r['fase']}" if r["fase"] else ""
    mot = "; ".join(r["rojos"] + [f"sin medir: {s}" for s in r["sin_medir"]]) or "cumple"
    return (f"  [{r['veredicto']}] {r['item']}{fase} «{str(r['texto']).replace(chr(10), ' / ')[:40]}» · car./renglón {car} · {ren} renglón(es) · "
            f"ancho {pct} · mayúscula {cap} · mínimo {mn} · {mot}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--sin-video", action="store_true")
    ap.add_argument("--cuadros", type=int, default=4)
    a = ap.parse_args()
    t = Path(a.tanda)
    tdir = t if t.is_absolute() else DL / a.tanda
    if not tdir.is_dir():
        try:
            import tanda_nombre as _TN
            tdir = _TN.dl_dir(a.tanda)
        except Exception:  # noqa: BLE001
            pass
    if not tdir.is_dir():
        print(f"cartel_caracteres {a.tanda} {a.pieza}: ROJO - no encuentro la carpeta de la tanda ({tdir})")
        return 1
    res = medir_pieza(tdir, a.pieza, video=not a.sin_video, cuadros=a.cuadros)
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1, default=str))
        return 1 if res["rojo"] else 0
    if not res["textos"]:
        print(f"cartel_caracteres {tdir.name} {a.pieza}: OK - sin cartel (no aplica)")
        return 0
    for r in res["textos"]:
        print(linea(r))
        for i in r["info"]:
            print(f"       · {i}")
    for av in res["avisos"]:
        print(f"   ~ {av}")
    n_r = sum(1 for r in res["textos"] if r["rojos"])
    print(f"cartel_caracteres {tdir.name} {a.pieza}: {'ROJO' if n_r else 'OK'} ({len(res['textos'])} texto(s), {n_r} en rojo, {res['segundos']} s)")
    return 1 if n_r else 0


if __name__ == "__main__":
    sys.exit(main())
