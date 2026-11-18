# -*- coding: utf-8 -*-
"""exportar_editor.py — arma `Downloads/<T>/_editor/` para el EDITOR DE RETOQUES (Artifact, una página por tanda).

    python scripts/artifact/exportar_editor.py <T> [pieza …] [--rapido] [--sin-proxies] [--sin-sugeridos]
    python scripts/artifact/exportar_editor.py R74                 → todas las adN con edit/timeline.json

Plan: `~/.claude/plans/no-se-si-un-goofy-goblet.md`. Sale (0 tokens, CPU):
  <pieza>_limpio.mp4     a-roll SIN b-roll ni subs (480×854): la página dibuja encima b-roll, textos y zoom.
                         split.json → `edit/av_nosubs_prebroll.mp4`; job.inserts (b-roll horneado en build) →
                         `av_nosubs.mp4` + PARCHES de la toma original debajo de cada insert (`limpio_parches`).
  <pieza>_broll.mp4      `av_nosubs.mp4` (con el b-roll actual, sin subs): la página lo muestra donde el b-roll no cambió.
  <pieza>_entregado.mp4  `FINAL CLAUDE/<T>-<pieza>.mp4` (botón «ver entregado»).
  <pieza>.json           words · bordes de voz · TRAMOS DE SENTIDO (`comun/tramos_sentido.py`) · b-roll actual
                         (`linea_tiempo.broll_entregado`, con su clave del banco si está) · presets (`job.presets`) ·
                         cartel (`_edicion.json`) · zooms (`edit/zooms.json`) · subtítulo (chunks de `edit/master.ass`, con
                         color por palabra) · cortes de toma · sugeridos de b-roll por tramo (6-8: `banco/elegir_broll.py`
                         rerank Gemma local + léxico; `--rapido` = sólo léxico).
  banco/                 copia de `BANCO CLIPS MENTRA LABS/_EDITOR_MEDIOS/` (`banco_medios.py`): banco.json, reel_NN, sprite_NN.
  editor.json            {tanda, piezas, generado}
Caché de sugeridos: `_editor/_cache_sugeridos.json` (por frase+oración: re-exportar tras mover tramos sólo pide los nuevos).
Página: `_editor/index.html` sale de `scripts/artifact/plantilla_editor/index.html` (si no existe); si difiere NO se pisa:
`--actualizar-pagina` (respaldo .bak-<stamp>). Inverso: `--guardar-plantilla <T>` (mejoras hechas sobre la página de una tanda).
Después: publicar `_editor/index.html` como Artifact (files = todo `_editor/`), `aplicar_editor.py` trae los cambios.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
for sub in ("", "comun", "cerebro", "verificar"):
    sys.path.insert(0, str(EDIC / "scripts" / sub) if sub else str(EDIC / "scripts"))
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402
import linea_tiempo as LT  # noqa: E402
import tope_broll as TB  # noqa: E402
import tramos_sentido as TS  # noqa: E402
import apertura_editor as AP  # noqa: E402  (V8b)
import audio_editor as AE  # noqa: E402  (V19c: bancos de sonido/música, contrato sfx/musica)
import entradas_editor as EN  # noqa: E402  (V9c)
import vo_editor as VO  # noqa: E402  (V20: MODO VO + página global)

MEDIOS = Path(r"C:/Users/user/Downloads/BANCO CLIPS MENTRA LABS/_EDITOR_MEDIOS")
PLANTILLA = EDIC / "scripts" / "artifact" / "plantilla_editor" / "index.html"
PW, PH = 480, 854
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-b:v", "600k", "-maxrate", "800k", "-bufsize", "1200k",
       "-g", "30", "-keyint_min", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k", "-ac", "1",
       "-movflags", "+faststart"]
PY = sys.executable


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          **kwargs_sin_ventana(), **kw)


def _j(p, defecto=None):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return defecto


# ---------- subtítulo: chunks de master.ass con color por palabra ----------
def _t_ass(s):
    h, m, x = s.split(":")
    return int(h) * 3600 + int(m) * 60 + float(x)


def _col(ass):
    m = re.search(r"&H([0-9A-Fa-f]{6})&?", ass)
    if not m:
        return None
    b, g, r = m.group(1)[0:2], m.group(1)[2:4], m.group(1)[4:6]
    return f"#{r}{g}{b}".upper()


def subs_de(e):
    f = e / "master.ass"
    if not f.exists():
        return [], {}
    estilo, out, vistos = {}, [], set()
    nf = 10
    for ln in f.read_text(encoding="utf-8", errors="replace").splitlines():
        # (11-10) subs.py escribe 9 campos (sin MarginV), no los 10 del estándar: partir en 10 cortaba en la coma de
        # `\pos(540,1450)` y la página mostraba «1450)\fsp-10.3\shad0}…». La cantidad sale del `Format:` de [Events].
        if ln.startswith("Format:") and "Text" in ln and "Layer" in ln:
            nf = len(ln.split(":", 1)[1].split(","))
        if ln.startswith("Style:") and not estilo:
            c = ln[6:].split(",")
            estilo = {"font": c[1].strip(), "size": float(c[2]), "color": _col(c[3]) or "#FFFFFF"}
        if not ln.startswith("Dialogue:"):
            continue
        c = ln[9:].split(",", nf - 1)
        if len(c) < nf or c[0].strip() != "1":            # capa 1 = el texto; capa 0 = halos/sombras
            continue
        t0, t1, txt = _t_ass(c[1]), _t_ass(c[2]), c[nf - 1]
        pos = re.search(r"\\pos\(([\d.]+),([\d.]+)\)", txt)
        partes, col = [], None
        for tag, plano in re.findall(r"(\{[^}]*\})|([^{]+)", txt):
            if tag:
                m = re.search(r"\\1c(&H[0-9A-Fa-f]{6}&?)", tag)
                if m:
                    col = _col(m.group(1))
                if "\\r" in tag:
                    col = None
            elif plano:
                partes.append([plano.replace("\\N", " ").replace("\\h", " "), col])
        texto = "".join(p[0] for p in partes).strip()
        k = (round(t0, 2), round(t1, 2), texto)
        if not texto or k in vistos:
            continue
        vistos.add(k)
        out.append({"t0": round(t0, 3), "t1": round(t1, 3), "texto": texto,
                    "partes": [p for p in partes if p[0].strip()] if any(p[1] for p in partes) else None,
                    "y": float(pos.group(2)) if pos else None})
    return out, estilo


# ---------- presets / cartel / zooms ----------
def _buscar(W, frase, desde=0):
    q = [TS.norm(x) for x in str(frase).split() if TS.norm(x)]
    if not q:
        return None
    ws = [TS.norm(w["text"]) for w in W]
    for i in range(desde, len(ws) - len(q) + 1):
        if ws[i:i + len(q)] == q:
            return i
    return None


_LOOK_CLAVES = ("silueta_fuerza", "karaoke", "karaoke_color", "karaoke_caja", "caja", "caja_color")


def look_de(job):
    """(V8a) sombreado / palabra activa / recuadro del subtítulo que el JOB fija hoy. Si el editor ya aplicó algo, `base` = lo que la pieza
    tenía antes (`_sub_look_base`, lo escribe aplicar_editor) y `actual` = lo que el job trae ahora; si no, `base` = el job y `actual` = None."""
    cur = {k: job[k] for k in _LOOK_CLAVES if k in job}
    if "_sub_look_base" in job:
        return {"base": {k: v for k, v in job["_sub_look_base"].items() if k in _LOOK_CLAVES}, "actual": cur}
    return {"base": cur, "actual": None}


def presets_de(job, W):
    out = []
    for k, p in enumerate(job.get("presets") or []):
        i0 = _buscar(W, p.get("desde", ""))
        j = _buscar(W, p.get("hasta", ""), i0 or 0) if i0 is not None else None
        i1 = (j + len(str(p.get("hasta", "")).split()) - 1) if j is not None else i0
        out.append({"id": f"p{k}", "preset": p.get("preset"), "textos": p.get("textos") or [],
                    "acento": p.get("acento"), "desde": p.get("desde"), "hasta": p.get("hasta"),
                    "i0": i0, "i1": i1,
                    "dx": p.get("dx") or 0, "dy": p.get("dy") or 0, "escala": p.get("escala") or 1,   # (V5) lo que el aplicador escribió
                    "sombra": round(float(p["sombra"]) * 100) if p.get("sombra") is not None else 100,   # (V8a) halo de ESTE texto, % (100 = como la pieza)
                    "t0": W[i0]["s"] if i0 is not None else None, "t1": W[i1]["e"] if i1 is not None else None,
                    # (V6) color por palabra del preset (`palabras_color` [{w, color}]) → `pal` de la página
                    "pal": [{"w": e.get("w"), "color": e.get("color")} for e in (p.get("palabras_color") or []) if e.get("w") and e.get("color")],
                    "oculta_sub": p.get("oculta_sub") is not False,   # (V9a) ¿oculta el subtítulo mientras está? default = sí (lo de siempre)
                    "entrada": p.get("entrada") if isinstance(p.get("entrada"), dict) else None,   # (V9c) cómo entra {tipo, ms}; None = la animación del preset
                    "salida": p.get("salida") if isinstance(p.get("salida"), dict) else None,       # (V10a) cómo sale {tipo, ms}; None = de golpe
                    "renglones": [dict(r) for r in (p.get("renglones") or []) if isinstance(r, dict)],   # (V21) renglones extra que Leandro agregó con el «+»
                    "extra": {x: y for x, y in p.items() if x not in ("preset", "desde", "hasta", "textos", "acento")}})
    return out


def _opt(opts, k, defecto=None):
    m = re.search(rf"--{k}\s+(\S+)", opts or "")
    return m.group(1) if m else defecto


def _cartel_uno(texto, o, auto=False, k=0):
    pal = []
    try:        # (V6) `--palabras-estilo` [{"i","color","escala","font"}] → pal [{k, w, ...}] (k = n.º de palabra del texto)
        toks = str(texto).split()
        for e in json.loads(_opt(o, "palabras-estilo", "[]")):
            i = int(e["i"])
            pal.append({"k": i, "w": toks[i] if 0 <= i < len(toks) else "", **{x: e[x] for x in ("color", "escala", "font") if e.get(x) is not None}})
    except (ValueError, KeyError, TypeError):
        pal = []
    return {"id": f"c{k}", "texto": texto, "auto": bool(auto), "opts": o,
            "desde": float(_opt(o, "desde", 0)), "hasta": float(_opt(o, "hasta", 3)),
            "y": float(_opt(o, "y-manual") or _opt(o, "y", 0)) if (_opt(o, "y-manual") or _opt(o, "y")) else None,
            "x": float(_opt(o, "x-manual")) if _opt(o, "x-manual") else None, "fs": float(_opt(o, "fs", 60)),
            "estilo": _opt(o, "estilo", "blanca"), "pal": pal,
            # (V9c) cómo ENTRA el cartel (`--entrada fundido|sube --entrada-ms N`); None = de golpe (lo de siempre)
            "entrada": ({"tipo": _opt(o, "entrada"), "ms": int(float(_opt(o, "entrada-ms", 250)))}
                        if _opt(o, "entrada") in ("fundido", "sube", "baja", "derecha", "izquierda") else None),
            # (V10a) cómo SALE el cartel (`--salida fundido|baja --salida-ms N`); None = de golpe
            "salida": ({"tipo": _opt(o, "salida"), "ms": int(float(_opt(o, "salida-ms", 250)))}
                       if _opt(o, "salida") in ("fundido", "baja", "sube", "derecha", "izquierda") else None)}


def carteles_de(ed, p, job=None):
    """(V6) TODOS los carteles de la pieza: `cartel` string + `cartel_opts`, o lista [{texto, opts}] (editar.py los encadena).
    (V9a) `oculta_sub` = el cartel está en `job.ocultar_sub` [[t0,t1],…] (default False: el cartel no oculta el subtítulo)."""
    c = (ed or {}).get(p) or {}
    if not c.get("cartel"):
        return []
    if isinstance(c["cartel"], list):
        out = [_cartel_uno(x.get("texto", ""), x.get("opts", "--banda arriba"), c.get("cartel_auto"), k) for k, x in enumerate(c["cartel"])]
    else:
        out = [_cartel_uno(c["cartel"], c.get("cartel_opts", ""), c.get("cartel_auto"), 0)]
    ocu = (job or {}).get("ocultar_sub") or []
    for x in out:
        x["oculta_sub"] = any(abs(float(a) - x["desde"]) < 0.06 and abs(float(b) - x["hasta"]) < 0.06 for a, b in ocu)
    return out


def cartel_de(ed, p, job=None):
    """El primero (lo que leía la página anterior a V6)."""
    cs = carteles_de(ed, p, job)
    return cs[0] if cs else None


def estilos_cartel():
    """Catálogo de `texto_pantalla.ESTILOS` (variantes de CARTEL) leído con ast: [{id, caja, borde, letra, contorno, acento}]."""
    import ast
    src = EDIC / "texto_pantalla.py"
    try:
        tree = ast.parse(src.read_text(encoding="utf-8"))
        val = lambda nombre: ast.literal_eval(next(n.value for n in tree.body if isinstance(n, ast.Assign)  # noqa: E731
                                                  and any(isinstance(t, ast.Name) and t.id == nombre for t in n.targets)))
        est, acento, cont = val("ESTILOS"), val("ACENTO"), val("CONTORNO")
    except Exception as ex:  # noqa: BLE001
        print(f"   !! no pude leer ESTILOS de {src}: {ex}")
        return []
    hx = lambda c: None if not c else "#%02X%02X%02X" % tuple(c[:3])  # noqa: E731
    return [{"id": k, "caja": hx(v[0]), "borde": ({"color": hx(v[1][0]), "px": v[1][1]} if v[1] else None), "letra": hx(v[2]),
             "contorno": (hx(cont[k][0]) if k in cont else None), "contorno_fr": (cont[k][1] if k in cont else None),
             "acento": hx(acento.get(k))} for k, v in est.items()]


# ---------- proxies ----------
def _src_toma(r, job, take):
    f = Path(str(take.get("file", "")))
    for c in (f, r / f, r / job.get("clips_dir", ".") / f, r / "clips" / f.name, r / f.name):
        if c.is_file():
            return c
    hits = list(r.rglob(f.name))
    return hits[0] if hits else None


def _fuente(take, x):
    """offset de SALIDA x dentro de la toma → tiempo de FUENTE (deshace `removed`)."""
    s = float(take.get("cut0") or 0.0) + x
    for rm in sorted(take.get("removed") or [], key=lambda q: float(q[0])):
        try:
            a, b = float(rm[0]), float(rm[1])
        except Exception:  # noqa: BLE001
            continue
        if a <= s + 1e-6 and a >= float(take.get("cut0") or 0.0) - 1e-6:
            s += b - a
    return s


def parches_inserts(T, p, r, tl):
    """[(t0, t1, fuente, ss)] — el a-roll que quedó debajo de cada insert de `job.inserts`."""
    job = _j(r / "edit" / "job.json", {}) or {}
    if not job.get("inserts"):
        return []
    o = LT._off(tl)
    out = []
    for b in LT._inserts_job(r, tl, o):
        t0, t1 = b["t0"] - o, b["t1"] - o
        tk = next((t for t in tl["takes"] if float(t["out0"]) - 0.02 <= t0 < float(t["out1"])), None)
        src = _src_toma(r, job, tk) if tk else None
        if src is None:
            print(f"   !! sin toma fuente para el insert {t0:.2f}-{t1:.2f} (queda el b-roll en el limpio)")
            continue
        out.append((b["t0"], b["t1"], src, _fuente(tk, t0 - float(tk["out0"]))))
    return out


def proxy(src, dst, parches=(), forzar=False):
    if dst.exists() and not forzar and dst.stat().st_mtime > Path(src).stat().st_mtime:
        return True
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(src)]
    fc = f"[0:v]scale={PW}:{PH}:force_original_aspect_ratio=decrease,pad={PW}:{PH}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30[b0];"
    cur = "[b0]"
    for k, (t0, t1, f, ss) in enumerate(parches, 1):
        cmd += ["-ss", f"{max(0.0, ss):.3f}", "-t", f"{t1 - t0 + 0.1:.3f}", "-i", str(f)]
        fc += (f"[{k}:v]scale={PW}:{PH}:force_original_aspect_ratio=increase,crop={PW}:{PH},setsar=1,fps=30,"
               f"setpts=PTS-STARTPTS+{t0:.3f}/TB[p{k}];{cur}[p{k}]overlay=eof_action=pass:"
               f"enable='between(t,{t0:.3f},{t1:.3f})'[b{k}];")
        cur = f"[b{k}]"
    cmd += ["-filter_complex", fc.rstrip(";"), "-map", cur, "-map", "0:a?", *ENC, str(dst)]
    r = run(cmd)
    if r.returncode:
        print(f"   !! proxy {dst.name}: {r.stderr[-300:]}")
        return False
    return True


# ---------- V4 (11-10): estilos de subtítulo, fuentes, tira de miniaturas, ondas ----------
SUBS_PY = Path.home() / ".claude" / "skills" / "edicion-aroll" / "subs.py"
FONTS = EDIC / "fonts"
# (familia, archivo relativo a EDIC/fonts, peso CSS). Se copian a `_editor/fuentes/` (≈2,2 MB). La familia es el nombre
# que subs.py escribe en `\fn<familia>`; la página usa `S <familia>` como familia CSS para no chocar con Google Fonts.
FUENTES = [
    ("Montserrat", "Montserrat/static/Montserrat-SemiBold.ttf", 600),
    ("Montserrat", "Montserrat/static/Montserrat-Bold.ttf", 700),
    ("Montserrat", "Montserrat/static/Montserrat-ExtraBold.ttf", 800),
    ("Poppins", "Poppins/Poppins-Bold.ttf", 700),
    ("Inter", "Inter/static/Inter_24pt-Bold.ttf", 700),
    ("Anton", "Anton/Anton-Regular.ttf", 400),
    ("Bebas Neue", "BebasNeue/BebasNeue-Regular.ttf", 400),
    ("Fjalla One", "Fjalla_One/FjallaOne-Regular.ttf", 400),
    ("Passion One", "PassionOne/PassionOne-Bold.ttf", 700),
    ("Instrument Serif", "InstrumentSerif/InstrumentSerif-Regular.ttf", 400),
]


def estilos_sub():
    """Catálogo de `subs.ESTILOS` leído con ast (sin ejecutar subs.py, que es un script)."""
    import ast
    try:
        tree = ast.parse(SUBS_PY.read_text(encoding="utf-8"))
        lit = next(n.value for n in tree.body if isinstance(n, ast.Assign)
                   and any(isinstance(t, ast.Name) and t.id == "ESTILOS" for t in n.targets))
        est = ast.literal_eval(lit)
    except Exception as ex:  # noqa: BLE001
        print(f"   !! no pude leer ESTILOS de {SUBS_PY}: {ex}")
        return [], "montserrat2"
    out = []
    for k, v in est.items():
        out.append({"id": k, "font": v.get("font"), "peso": v.get("peso", "Bold"), "mayus": bool(v.get("mayus")),
                    "sub_bord": v.get("sub_bord", 0), "sub_shadow": v.get("sub_shadow", 0),
                    "shadow_style": v.get("shadow_style", "off"), "caja": bool(v.get("caja")),
                    # extras (la página los usa para la vista previa)
                    "sub": v.get("sub"), "tracking_pct": v.get("tracking_pct", 0),
                    "silueta_fuerza": v.get("silueta_fuerza"), "karaoke": bool(v.get("karaoke")), "karaoke_caja": v.get("karaoke_caja"),
                    "karaoke_color": v.get("karaoke_color"), "una_palabra": bool(v.get("una_palabra"))})
    return out, "montserrat2"


def _ratio_fuente(src, peso):
    """V11 corrección 1: proporción ancho libass / ancho PIL de la fuente (`ratio_fuente.py` del motor, medida con libass y cacheada).
    Igual que `subs.py`: negrita (peso >= 700) = familia del TTF; si no, la de nombre 1 («Montserrat SemiBold»).
    → (ratio, sonda) con la sonda = anchos de tinta que libass dibuja para 4 textos de prueba (la página se calibra con SU canvas
    contra ellos: el canvas aplica kerning como libass, PIL no). (None, None) si no se pudo medir."""
    try:
        sys.path.insert(0, str(SUBS_PY.parent))
        import ratio_fuente as RF
        from PIL import ImageFont
        from fontTools.ttLib import TTFont
        bold = peso >= 700
        fam = ImageFont.truetype(str(src), 64).getname()[0]
        if not bold:
            n1 = TTFont(str(src))["name"].getName(1, 3, 1, 0x409)
            fam = str(n1) if n1 else fam
        return round(RF.ratio(src, fam, bold), 4), RF.sonda(src, fam, bold)
    except Exception as ex:  # noqa: BLE001
        print(f"   !! ratio de {Path(src).name}: {ex} (la página usa 0,642)")
        return None, None


def copiar_fuentes(out, extra=()):
    d = out / "fuentes"
    d.mkdir(exist_ok=True)
    res = []
    for fam, rel, peso in list(FUENTES) + list(extra):
        src = FONTS / rel
        if not src.exists():
            print(f"   !! falta la fuente {rel}")
            continue
        dst = d / src.name.replace("[wght]", "")        # V20: los corchetes de «RedHatDisplay[wght].ttf» no van en una URL
        if not dst.exists() or dst.stat().st_size != src.stat().st_size:
            shutil.copy2(src, dst)
        if src.name.startswith("RedHatDisplay"):        # V20: la marca la dibuja PIL (PNG), no libass → proporción 1 y sin sonda
            rat, sonda = 1.0, None
        else:
            rat, sonda = _ratio_fuente(src, peso)
        res.append({"familia": fam, "archivo": f"fuentes/{dst.name}", "peso": peso, "ratio": rat, "sonda": sonda})
    return res


def tira(video, dst, dur, forzar=False):
    """Tira de miniaturas: 1 por segundo, 54×96, una fila (`fps=1,scale,tile=Nx1`). Devuelve N o 0."""
    import math
    n = int(math.ceil(dur)) + 1
    if dst.exists() and not forzar and dst.stat().st_mtime > Path(video).stat().st_mtime:
        return n
    r = run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vf", f"fps=1,scale=54:96,tile={n}x1",
             "-frames:v", "1", "-q:v", "5", str(dst)])
    if r.returncode or not dst.exists():
        print(f"   !! tira {dst.name}: {r.stderr[-200:]}")
        return 0
    return n


def miniatura(video, dst, forzar=False):
    """(V19a) Miniatura chica de la pieza para el menú de videos: jpg de 120 px de alto (≈68×120) del segundo 1. Devuelve el nombre o None."""
    if dst.exists() and not forzar and dst.stat().st_mtime > Path(video).stat().st_mtime:
        return dst.name
    r = run(["ffmpeg", "-y", "-v", "error", "-ss", "1.0", "-i", str(video), "-frames:v", "1", "-vf", "scale=-2:120", "-q:v", "5", str(dst)])
    if r.returncode or not dst.exists():
        print(f"   !! miniatura {dst.name}: {r.stderr[-200:]}")
        return None
    return dst.name


def piezas_tanda(T, out, hechas):
    """(V19a) TODAS las piezas de la tanda para el menú de la página: las editadas (con video, duración y miniatura) y las que
    todavía no (estado del disco = `estado_reno.py --json`, 'fase'). Orden = el de la tanda."""
    estado = {}
    try:
        r = run([sys.executable, str(EDIC / "scripts" / "estado" / "estado_reno.py"), T, "--json"])
        txt = r.stdout[r.stdout.find("{"):] if "{" in r.stdout else ""
        estado = {x["pieza"]: x for x in (json.loads(txt).get("piezas") or [])}
    except Exception as ex:
        print(f"   ⚠ estado de la tanda no disponible ({ex}): las piezas sin editar salen sin estado")
    ids = sorted(set(estado) | set(hechas) | {x.name for x in (_dlx(T)).glob("ad*") if x.is_dir()})
    res = []
    for p in ids:
        e = estado.get(p) or {}
        ya = p in hechas or (out / f"{p}.json").is_file()      # exportar sólo algunas piezas no borra las otras del menú
        x = {"id": p, "editada": ya, "estado": "" if ya else (e.get("fase") or "sin editar")}
        if ya:
            d = _j(out / f"{p}.json", {}) or {}
            x["dur"] = d.get("dur")
            v = out / ((d.get("medios") or {}).get("limpio") or "")
            x["mini"] = miniatura(v, out / f"{p}_mini.jpg") if v.is_file() else None
        res.append(x)
    return res


def ondas(audio_src, paso=0.05):
    """Picos (abs max) cada `paso` s, normalizados 0-1, de un PCM 8 kHz mono. [] si falla."""
    try:
        import numpy as np
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(audio_src), "-vn", "-ac", "1", "-ar", "8000",
                            "-f", "s16le", "-"], capture_output=True, **kwargs_sin_ventana())
        a = np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32)
        if not a.size:
            return []
        k = int(8000 * paso)
        n = a.size // k
        pk = np.abs(a[:n * k]).reshape(n, k).max(axis=1)
        m = float(np.percentile(pk, 99.5)) or 1.0
        return [round(float(min(1.0, v / m)), 2) for v in pk]
    except Exception as ex:  # noqa: BLE001
        print(f"   !! ondas: {ex}")
        return []


# ---------- (11-10) TRES pistas de audio: VOZ / MÚSICA / SONIDOS ----------
SR8 = 8000
SND_DIR = EDIC / "SONIDOS"
MUS_DIR = EDIC / "MUSIC"
REF_PICO = 0.9      # pico de la mezcla (alimiter 0.9): a esa altura se dibuja la onda de SONIDOS


def _tinnitus_pcm(sonido, dur):
    """(pcm 8 kHz de `dur` s, nombre para el editor) del sonido de tinnitus que registró `_sonido_broll.json` (`sonido`: nombre del
    registro `decisiones/sonidos_tinnitus.json` o ruta; sin la clave = el tono de 4 kHz de siempre). 01-11: antes decía «Tinnitus
    4000 Hz» y dibujaba el tono para TODO tinnitus (H66 R4 ad4 lleva grillo). El grillo dura 1,5 s → se arma con el MISMO loop
    que se mezcló (`sonido_tinnitus.senal`, a 48 kHz) y se dibuja su ENVOLVENTE: a 8 kHz el grillo (4,6 kHz) queda arriba de
    Nyquist y salía MUDO (medido: rms 0,0000). El 4000 (legado) se dibuja como siempre."""
    import numpy as np
    n8 = max(1, int(dur * SR8))
    try:
        import sonido_tinnitus as ST
        spec = ST.resolver(sonido)
    except Exception:  # noqa: BLE001  registro ilegible / sonido que ya no existe → se dice cuál era, sin onda inventada
        if sonido:
            return np.zeros(n8, dtype=np.float32), f"Tinnitus {Path(str(sonido)).stem}"
        spec = None
    if spec is None or spec.get("legado"):
        tono = next((p for p in (SND_DIR / "tinnitus-4000hz.mp3", SND_DIR / "sonido tinnitus" / "tinnitus-4000hz.mp3")
                     if p.exists()), SND_DIR / "sonido tinnitus" / "tinnitus-4000hz.mp3")    # 18-10: vive en la subcarpeta
        return _pcm(tono, 0.0, dur), "Tinnitus 4000 Hz"
    base = Path(spec["nombre"]).stem if spec.get("archivo_suelto") else spec["nombre"]
    nombre = base if base.lower().startswith("tinnitus") else f"Tinnitus {base}"
    try:
        x = ST.senal(spec, n8 * 6, 1, sr=SR8 * 6)[:, 0].astype(np.float64)
    except Exception:  # noqa: BLE001
        return np.zeros(n8, dtype=np.float32), nombre
    # cada ms del sonido real (48 muestras) → 8 muestras: la 1.ª = su PICO y las otras 7 = ±c con la energía que falta, así el pico
    # de 50 ms (`_picos`, lo que se dibuja) y el RMS de los 50 ms más fuertes (`_rms_loud`, la ganancia de `poner`) son EXACTOS
    m = len(x) // 48
    blk = x[:m * 48].reshape(m, 48)
    pk = np.abs(blk).max(axis=1)
    c = np.sqrt(np.maximum(0.0, 8.0 * np.square(blk).mean(axis=1) - pk ** 2) / 7.0)
    a8 = np.empty((m, 8))
    a8[:, 0] = pk
    a8[:, 1:] = c[:, None] * np.array([-1.0, 1.0, -1.0, 1.0, -1.0, 1.0, -1.0])
    a = np.zeros(n8, dtype=np.float32)
    k = min(n8, m * 8)
    a[:k] = a8.reshape(-1)[:k]
    return a, nombre


def _pcm(src, ss=0.0, dur=None):
    """float32 mono 8 kHz de un audio/video; None si no hay pista."""
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", f"{ss:.3f}"] if ss else []) + ["-i", str(src)]
    if dur:
        cmd += ["-t", f"{dur:.3f}"]
    cmd += ["-vn", "-ac", "1", "-ar", str(SR8), "-f", "f32le", "-"]
    r = subprocess.run(cmd, capture_output=True, **kwargs_sin_ventana())
    if r.returncode or not r.stdout:
        return None
    import numpy as np
    return np.frombuffer(r.stdout, dtype=np.float32).copy()


def _picos(a, n, paso=0.05, ref=None):
    """n picos (abs max por ventana de `paso`), / ref (o p99.5 propio) → 0-1; se rellena con 0 hasta n."""
    import numpy as np
    k = int(SR8 * paso)
    m = len(a) // k
    pk = np.abs(a[:m * k]).reshape(m, k).max(axis=1) if m else np.zeros(0, dtype=np.float32)
    if ref is None:
        ref = float(np.percentile(pk, 99.5)) if pk.size else 1.0
    pk = np.minimum(1.0, pk / (ref or 1.0))
    out = [round(float(v), 2) for v in pk[:n]]
    return out + [0.0] * (n - len(out))


def _rms_loud(a):
    """RMS lineal de los 50 ms más fuertes (como sonido_broll.voz_db)."""
    import numpy as np
    k = int(SR8 * 0.05)
    m = len(a) // k
    if not m:
        return 1e-6
    return float(np.sqrt((a[:m * k].reshape(m, k) ** 2).mean(axis=1)).max()) or 1e-6


def _clip_ruta(nombre, r):
    for q in r.rglob(Path(str(nombre)).name):
        return q
    try:
        import first_pitido as FP
        for q in Path(FP.BANCO).rglob(Path(str(nombre)).name):
            return q
    except Exception:  # noqa: BLE001
        pass
    return None


def capas_audio(T, p, r, e, job, fin, tl):
    """Devuelve las claves de audio de <p>.json. Nada se inventa: capa que no se puede separar → [] + motivo."""
    n = int(round(fin / 0.05))
    o = LT._off(tl)
    motivos, res = {}, {}
    # --- VOZ: spine.wav = la voz concatenada ANTES de mezclar música/SFX (build.py: music_mux(vin, spine, …)) ---
    sp = e / "spine.wav"
    if not sp.exists() and tl.get("vo"):
        sp = e / "voice_trimmed.wav"          # V20: VO sobre b-roll — la voz sola, en tiempo de salida (build_av)
    v = _pcm(sp) if sp.exists() else None
    if v is not None and len(v):
        res["ondas_voz"] = _picos(__import__("numpy").concatenate([__import__("numpy").zeros(int(o * SR8), dtype="float32"), v]), n)
        res["voz_fuente"] = "edit/" + sp.name
    else:
        res["ondas_voz"] = []
        motivos["voz"] = "no hay edit/spine.wav (la voz sola no quedó en disco)"
    # --- MÚSICA: job.music dentro de EdicionClaude/MUSIC; build.py la corta de 0 a la duración, loudnorm job.music_lufs ---
    mus, musica = job.get("music"), None
    mf = (MUS_DIR / mus) if mus else None
    if mf and mf.exists():
        m = _pcm(mf, 0.0, fin)
        if m is not None and len(m):
            import numpy as np
            k = int(SR8 * 0.05)
            fr = np.abs(m[:len(m) // k * k]).reshape(-1, k).max(axis=1) if len(m) >= k else np.zeros(0)
            vivo = np.nonzero(fr > 0.01 * (fr.max() if fr.size else 1))[0]
            t_fin = float((vivo[-1] + 1) * 0.05) if vivo.size else 0.0
            t_fin = min(t_fin, fin - o)
            m = m[:int(t_fin * SR8)]
            res["ondas_musica"] = _picos(np.concatenate([np.zeros(int(o * SR8), dtype="float32"), m]), n)
            musica = {"archivo": mf.name, "ruta": str(mus).replace("\\", "/"), "t0": round(o, 3), "t1": round(o + t_fin, 3),
                      "lufs": job.get("music_lufs"), "corta": t_fin < fin - o - 0.1}
        else:
            motivos["musica"] = f"no se pudo leer {mf.name}"
    else:
        motivos["musica"] = "la pieza no lleva música en job.json" if not mus else f"falta el archivo {mus}"
    res.setdefault("ondas_musica", [])
    res["musica"] = musica
    # --- SONIDOS: whoosh de apertura (fx_pass), tinnitus/ambiente (_sonido_broll.json), pop de presets, cama/pausa ---
    import numpy as np
    sfx, buf = [], np.zeros(int(fin * SR8) + SR8, dtype=np.float32)
    vol_ap = None

    def poner(a, t0, t1=None, g=1.0):
        if a is None:
            return
        i = int(max(0.0, t0) * SR8)
        if t1 is not None:
            a = a[:int((t1 - t0) * SR8)]
        a = a[:max(0, len(buf) - i)]
        buf[i:i + len(a)] += a * g

    # V8b: el whoosh es el que declara fx (--apertura-sfx / --sfx-vol), no siempre «Fast Whoosh 10»
    ap_ = AP.leer(AP.fx_de(_j(_dlx(T) / "_edicion.json", {}), p))
    wh = _pcm(AP.sfx_archivo(ap_["sfx"]) or SND_DIR / "Fast Whoosh 10.WAV")
    ab = [q for q in (e / "final.mp4",) if q.exists()]
    if wh is not None and not tl.get("vo") and (DL / "FINAL CLAUDE" / f"{T}-{p}.mp4").exists():     # V20: una pieza VO no pasa por fx_pass (sin whoosh de apertura)
        # V10b: cuando suena DE VERDAD = delay de fx_pass (WHOOSH_DELAY 0,05; con --apertura-sfx el ATAQUE cae donde caía el del
        # Fast Whoosh 10: 0,05 + su onset − onset del asset, ms enteros) + largo AUDIBLE (último >5 % del pico, sin cola muda)
        def _on_fin(a):
            pk = float(np.max(np.abs(a))) or 1.0
            ix = np.nonzero(np.abs(a) >= 0.10 * pk)[0]; jx = np.nonzero(np.abs(a) >= 0.05 * pk)[0]
            return (ix[0] / SR8 if len(ix) else 0.0), ((jx[-1] + 1) / SR8 if len(jx) else len(a) / SR8)
        o_s, f_s = _on_fin(wh)
        dly = 0.05
        if ap_["sfx"].lower() != "fast whoosh 10.wav":
            w0 = _pcm(SND_DIR / "Fast Whoosh 10.WAV")
            if w0 is not None:
                dly = max(0.0, 0.05 + _on_fin(w0)[0] - o_s)
        dly = int(dly * 1000) / 1000.0
        _atk = AE.ataque_pedido(AP.fx_de(_j(_dlx(T) / "_edicion.json", {}), p))      # V19c: apertura movida (`--apertura-ataque`)
        if _atk is not None:
            dly = int(max(0.0, _atk - o_s) * 1000) / 1000.0
        poner(wh, dly, None, ap_["sfx_vol"])
        _ent = _pcm(DL / "FINAL CLAUDE" / f"{T}-{p}.mp4")
        vol_ap = (round(AE.nivel50_db(wh * ap_["sfx_vol"], SR8) - AE.ref_voz_db(_ent, SR8), 1) if _ent is not None and len(_ent) else None)
        sfx.append({"t0": round(dly, 3), "t1": round(dly + f_s, 3), "ataque": round(dly + o_s, 3), "nombre": "Apertura · " + ap_["sfx"].rsplit(".", 1)[0], "tipo": "whoosh"})
    del ab
    sb = _j(e / "_sonido_broll.json", {}) or {}
    for s in sb.get("sonidos") or []:
        t0, t1 = float(s["t0"]), float(s["t1"])
        objetivo = 10 ** ((float(s.get("voz_db", -9)) - float(s.get("db_bajo_voz", 12))) / 20)
        if s.get("tipo") == "tinnitus":
            a, nombre = _tinnitus_pcm(s.get("sonido"), t1 - t0)      # 01-11: el sonido USADO (grillo / 4000 / archivo), no siempre 4000 Hz
        else:
            q = _clip_ruta(s.get("clip", ""), r)
            a, nombre = (_pcm(q, 0.0, t1 - t0) if q else None), "Ambiente del b-roll"
        if a is None or not len(a):
            continue
        poner(a, t0, t1, objetivo / _rms_loud(a))
        sfx.append({"t0": round(t0, 3), "t1": round(t1, 3), "nombre": nombre, "tipo": s.get("tipo"),
                    "db_bajo_voz": s.get("db_bajo_voz")})
    for nom, tipo in (("presets_sfx.json", "pop"), ("sfx_cama.json", "cama")):
        f = e / nom
        if f.exists():
            motivos.setdefault("sfx_extra", f"{nom} presente: sin leer (aún no se grafica)")
    for h in (_j(e / "_sfx_retoques.json", {}) or {}).get("agregados") or []:     # V19c: sonidos sueltos ya aplicados
        a = _pcm(SND_DIR / h["archivo"])
        if a is None or not len(a):
            continue
        poner(a, h["inicio"], None, 10 ** (h["ganancia_db"] / 20))
        sfx.append({"t0": h["inicio"], "t1": round(h["inicio"] + len(a) / SR8, 3), "ataque": h["t"], "nombre": Path(h["archivo"]).stem,
                    "tipo": "agregado", "id": h["id"], "archivo": h["archivo"], "vol_db": h["vol_db"]})
    sfx.sort(key=lambda x: x["t0"])
    if sfx:
        res["ondas_sfx"] = _picos(buf, n, ref=REF_PICO)
    else:
        res["ondas_sfx"] = []
        motivos["sfx"] = "esta pieza no lleva sonidos agregados (ni whoosh de apertura ni sonido_broll)"
    res["sfx"] = sfx
    res["audio_motivos"] = motivos
    return AE.completar(res, vol_apertura_db=vol_ap)       # V19c: id / t / vol_db / borrable de cada sonido + vol_db de la música


# ---------- sugeridos ----------
def _elegir(frase, oracion, T, n, rerank):
    cmd = [PY, str(EDIC / "scripts" / "banco" / "elegir_broll.py"), frase, "--oracion", oracion, "--ledger", T,
           "-n", str(n), "--json", "--forzar"] + ([] if rerank else ["--sin-rerank"])
    r = run(cmd, timeout=240)
    try:
        return json.loads(r.stdout[r.stdout.index("{"):])
    except Exception:  # noqa: BLE001
        return {"clips": [], "error": (r.stderr or r.stdout)[-200:]}


def sugeridos(T, ts, cache, rapido):
    W = ts["words"]
    orac = {}
    for t in ts["tramos"]:
        orac.setdefault(t["oracion"], []).append(t["texto"])
    pedidos = []
    for t in ts["tramos"]:
        o = " ".join(orac[t["oracion"]])
        k = f"{t['texto']}||{o}"
        if k not in cache or (not rapido and not cache[k].get("rerank")):
            pedidos.append((k, t["texto"], o))
    if pedidos:
        print(f"   sugeridos: {len(pedidos)} tramos nuevos ({'léxico' if rapido else 'rerank Gemma local + léxico'}) …",
              flush=True)

    def lex(q):
        return q[0], _elegir(q[1], q[2], T, 8, False)
    with ThreadPoolExecutor(6) as ex:
        lexs = dict(ex.map(lex, pedidos))
    # (11-10) UN llama-server para todo el lote: sin uno vivo, cada `elegir_broll` arrancaba y cerraba el suyo (31 s
    # por tramo en vez de ~6). `servidor()` usa el vivo si hay, o arranca uno (gpu_lock) y lo cierra al salir.
    from contextlib import nullcontext
    try:
        import llama_local as LL
        ctx = nullcontext() if (rapido or not pedidos) else LL.servidor()
    except Exception:  # noqa: BLE001
        ctx = nullcontext()
    with ctx:
        for n, (k, fr, o) in enumerate(pedidos, 1):
            lx = [c["clip"] for c in lexs.get(k, {}).get("clips", [])]
            rr = [] if rapido else [c["clip"] for c in _elegir(fr, o, T, 3, True).get("clips", [])]
            lista = list(dict.fromkeys(rr + lx))[:8]
            cache[k] = {"clips": lista, "rerank": not rapido, "n_rerank": len(rr)}
            if n % 10 == 0:
                print(f"   … {n}/{len(pedidos)}", flush=True)
    out = []
    for t in ts["tramos"]:
        o = " ".join(orac[t["oracion"]])
        c = cache.get(f"{t['texto']}||{o}", {})
        out.append({"clips": c.get("clips", []), "n_rerank": c.get("n_rerank", 0)})
    del W
    return out


# ---------- pieza ----------
def exportar_pieza(T, p, out, banco_idx, args, cache):
    r = _dlx(T, True) / p
    e = r / "edit"
    tl = LT._tl(T, p)
    o = LT._off(tl)
    job = _j(e / "job.json", {}) or {}
    ed = _j(_dlx(T) / "_edicion.json", {})
    ts = TS.tramos(T, p)
    W = ts["words"]
    fin = float(tl.get("out_total") or tl.get("out_end") or W[-1]["e"]) + o
    broll = []
    planos_split = [x for x in ((_j(e / "split.json", {}) or {}).get("planos") or []) if x.get("modo") == "insert" and x.get("caja")]
    luces_v, whips_v = EN.luces_vigentes(e, AP.fx_de(ed, p, e)), EN.leer_whips(e)     # (V9c) cómo ENTRA cada b-roll hoy (20-10: default según pieza nueva/editada)
    # V19d: duración (ms) vigente de cada luz = la pedida (`--luz-ms` del fx) o la de siempre (A ≈417 · B ≈353)
    ms_ov_, ms_df_ = EN.ms_vigentes(AP.fx_de(ed, p, e)), EN.ms_defecto(luces_v, AP.leer(AP.fx_de(ed, p, e))["leak_speed"] or 2.4)
    var_luz_ = EN.variantes(luces_v)

    def _ms_luz(t):
        for d_, fuente_ in ((ms_ov_, True), (ms_df_, False)):
            c_ = [x_ for x_ in d_ if abs(x_ - t) <= 0.06 or (not fuente_ and abs(x_ - t) <= EN.TOL)]
            if c_:
                return int(round(d_[min(c_, key=lambda x_: abs(x_ - t))]))
        return EN.LUZ_MS_DEF
    for k, b in enumerate(LT.broll_entregado(T, p)):
        clave = banco_idx.get(b["clip"].lower())
        x = {"id": f"b{k}", "t0": b["t0"], "t1": b["t1"], "modo": b["formato"], "clip": b["clip"],
             "banco": clave, "fuente": b["fuente"], "orig": True,
             "caminando": TB.es_caminando(b["clip"]), "tope": TB.tope_para(b["clip"], anclado=True)}
        ap_ = 0.2
        if b["formato"] == "insert":      # (V5) caja del insert en split.json ([x0,y0,x1,y1] 0-1) para que la página la dibuje y la mueva
            pl = [q for q in planos_split if Path(str(q.get("clip", ""))).name.lower() == b["clip"].lower()]
            if pl:
                pq_ = min(pl, key=lambda q: abs(float(q["t0"]) + o - b["t0"]))
                x["caja"] = pq_["caja"]
                ap_ = float(pq_.get("apertura", 0.2))      # split_aroll: s en que la imagen se asienta (0 = de golpe)
        # (V9c) entrada vigente: whip (whips.json, mientras el av no cambió) > luz (fx_pass planea una en t0) > asienta (insert) > corte
        t_v = b["t0"] - o
        if EN.cerca(whips_v, t_v):
            x["entrada"] = {"tipo": "whip"}
        elif EN.cerca(luces_v, t_v):
            x["entrada"] = {"tipo": "luz", "ms": _ms_luz(t_v)}
        elif b["formato"] == "insert" and x.get("caja"):
            x["entrada"] = {"tipo": "asienta", "ms": round(ap_ * 1000)} if ap_ > 0 else {"tipo": "corte"}
        else:
            x["entrada"] = {"tipo": "corte"}
        # (V10a) salida vigente: luz (fx_pass planea una en t1, al volver al a-roll) > corte. Un b-roll que termina con el video: corte.
        x["salida"] = {"tipo": "luz", "ms": _ms_luz(b["t1"] - o)} if (EN.cerca(luces_v, b["t1"] - o) and b["t1"] < fin - 0.3) else {"tipo": "corte"}
        broll.append(x)
    zooms = _j(e / "zooms.json", [])
    zooms = zooms if isinstance(zooms, list) else (zooms or {}).get("zooms", [])
    zooms = [{**z, "t0": z["t0"] + o, "t1": z["t1"] + o, "id": f"z{k}"} for k, z in enumerate(zooms)]
    subs, estilo = subs_de(e)
    cortes = [round(float(t["out0"]) + o, 3) for t in tl["takes"] if float(t.get("out0", 0)) > 0.05]
    mecanismo = "split" if (e / "split.json").exists() else ("inserts" if job.get("inserts") else "ninguno")

    medios = {}
    if not args.sin_proxies:
        pre = e / "av_nosubs_prebroll.mp4"
        av = e / "av_nosubs.mp4"
        parches = []
        if pre.exists():
            base = pre
        else:
            base = av
            parches = parches_inserts(T, p, r, tl) if mecanismo == "inserts" else []
        t = time.time()
        if proxy(base, out / f"{p}_limpio.mp4", parches, args.forzar):
            medios["limpio"] = f"{p}_limpio.mp4"
        if av.exists() and proxy(av, out / f"{p}_broll.mp4", (), args.forzar):
            medios["broll"] = f"{p}_broll.mp4"
        fc = DL / "FINAL CLAUDE" / f"{T}-{p}.mp4"
        if fc.exists() and proxy(fc, out / f"{p}_entregado.mp4", (), args.forzar):
            medios["entregado"] = f"{p}_entregado.mp4"
        mb = sum((out / v).stat().st_size for v in medios.values()) / 1e6
        print(f"   proxies {list(medios)} · {mb:.1f} MB · {time.time() - t:.0f} s · base {base.name}"
              f"{f' + {len(parches)} parches' if parches else ''}")
        medios["limpio_parches"] = len(parches)
        medios["zoom_en_base"] = bool(zooms) and not (e / "av_nosubs_sin_zoom.mp4").exists()
    else:
        # (11-10) `--sin-proxies` = no rehacerlos, pero los que ya están en disco se usan (si no, la página queda sin video)
        for k in ("limpio", "broll", "entregado"):
            if (out / f"{p}_{k}.mp4").exists():
                medios[k] = f"{p}_{k}.mp4"
        viejo = out / f"{p}.json"
        if viejo.exists():
            vm = json.loads(viejo.read_text(encoding="utf-8")).get("medios") or {}
            for k in ("limpio_parches", "zoom_en_base"):
                if k in vm:
                    medios[k] = vm[k]
    # V4: tira de miniaturas (del proxy limpio) + forma de onda (del entregado, o del av)
    tira_f, tira_n, onda = None, 0, []
    if medios.get("limpio"):
        tira_n = tira(out / medios["limpio"], out / f"{p}_tira.jpg", fin, args.forzar)
        tira_f = f"{p}_tira.jpg" if tira_n else None
    fc0 = DL / "FINAL CLAUDE" / f"{T}-{p}.mp4"
    fuente_audio = out / medios["entregado"] if medios.get("entregado") else (fc0 if fc0.exists() else (e / "av_nosubs.mp4"))
    if Path(fuente_audio).exists():
        onda = ondas(fuente_audio)
    sug =[] if args.sin_sugeridos else sugeridos(T, ts, cache, args.rapido)
    d = {"tanda": T, "pieza": p, "dur": round(fin, 3), "fps": 30, "mecanismo": mecanismo, "medios": medios,
         "words": W, "bordes": ts["bordes"], "tramos": ts["tramos"], "voz": ts["voz"], "cortes": cortes,
         "broll": broll, "presets": presets_de(job, W), "cartel": cartel_de(ed, p, job), "carteles": carteles_de(ed, p, job), "zooms": zooms,
         "encuadres": [{**z, "t0": z["t0"] + o, "t1": z["t1"] + o} for z in (_j(e / "encuadres.json", []) or [])],   # V7: encuadre del a-roll
         "apertura": AP.leer(AP.fx_de(ed, p, e)), "apertura_sfx": AP.SFX_OFRECIDOS, "apertura_vol_min": AP.SFX_VOL_MIN,   # V8b
         "apertura_luces": AP.hay_luces(AP.fx_de(ed, p, e)),
         # V9c: entrada de las frases del subtítulo (toda la pieza + por tramo) y luces vigentes (para la guarda de 2 s en la página)
         "sub_entrada": job.get("sub_entrada") if isinstance(job.get("sub_entrada"), dict) else None,
         "sub_entradas": [{"t0": round(float(z[0]) + o, 3), "t1": round(float(z[1]) + o, 3), "entrada": {"tipo": z[2], "ms": int(z[3] or 0)}}
                          for z in (job.get("sub_entrada_zonas") or []) if len(z) >= 3],
         # V10a: salida de las frases del subtítulo (espejo de la entrada)
         "sub_salida": job.get("sub_salida") if isinstance(job.get("sub_salida"), dict) else None,
         "sub_salidas": [{"t0": round(float(z[0]) + o, 3), "t1": round(float(z[1]) + o, 3), "salida": {"tipo": z[2], "ms": int(z[3] or 0)}}
                         for z in (job.get("sub_salida_zonas") or []) if len(z) >= 3],
         # V21: renglones extra del subtítulo (el «+» del borde de la caja): [{id, t0, t1, lado, texto, n}] en tiempos de la página
         "sub_renglones": [{"id": f"sr{k}", "t0": round(float(r[0]) + o, 3), "t1": round(float(r[1]) + o, 3), "lado": r[2], "texto": r[3], "n": int(r[4]) if len(r) > 4 and r[4] else 1}
                           for k, r in enumerate(job.get("sub_renglones") or []) if len(r) >= 4],
         "luces": [round(t + o, 3) for t in luces_v],
         # V19d: duración de CADA luz (ms vigente; `propia` = pedida con --luz-ms) + el asset real para la vista previa (screen). Contrato de
         # escritura: b-roll `entrada`/`salida` {"tipo":"luz","ms":N} o `cambios.luces_ms` [{"t","ms"}] (ms 0 = la de siempre; 150-900).
         "luces_ms": [{"t": round(t + o, 3), "ms": _ms_luz(t), "var": var_luz_.get(t, "A"), "propia": EN.cerca(ms_ov_, t, 0.06),
                       "origen": ("entrada" if any(abs(b_["t0"] - o - t) <= EN.TOL for b_ in broll) else
                                  "salida" if any(abs(b_["t1"] - o - t) <= EN.TOL for b_ in broll) else "corte")} for t in luces_v],
         "leak": EN.leak_preview(out),
         "subs": subs, "estilo": {**estilo, "nombre": job.get("estilo") or (ed or {}).get("_default", {}).get("estilo"),
                                  "mv": job.get("mv"), "sub": job.get("sub"), "look": look_de(job)},   # V8a
         "sugeridos": sug, "ajustes_tramos": TS.ajustes_de(T, p),
         "tira": tira_f, "tira_n": tira_n, "ondas": onda, "ondas_paso": 0.05}
    d.update(capas_audio(T, p, r, e, job, fin, tl))
    print(f"   audio: voz {len(d['ondas_voz'])} · música {d['musica'] and d['musica']['archivo']} · "
          f"{len(d['sfx'])} sfx · vacías: {d['audio_motivos'] or '—'}")
    (out / f"{p}.json").write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    pv = sum(1 for b in ts["bordes"] if not b["silencio"])
    print(f"   {p}.json · {len(ts['tramos'])} tramos ({pv} en plena voz) · {len(broll)} b-roll · "
          f"{len(d['presets'])} presets · {len(subs)} subs · {len(zooms)} zooms · cartel {'sí' if d['cartel'] else 'no'}")


def proxy_negro(av, dst, fin, forzar=False):
    """V20 (MODO VO): el «limpio» de una pieza sin persona = fondo negro 480×854 con el audio (VO + música) de `av_nosubs.mp4`; la página
    dibuja encima los b-roll del banco."""
    if dst.exists() and not forzar and dst.stat().st_mtime > Path(av).stat().st_mtime:
        return True
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=c=black:s={PW}x{PH}:r=30", "-i", str(av),
           "-map", "0:v", "-map", "1:a?", "-t", f"{fin:.3f}", *ENC, str(dst)]
    r = run(cmd)
    if r.returncode:
        print(f"   !! proxy negro {dst.name}: {r.stderr[-300:]}")
        return False
    return True


def exportar_pieza_vo(T, p, id_, out, banco_idx, args, cache):
    """V20 — MODO VO: `<T>/<p>` = VO sobre b-roll (`storyboard.json`) + `titulos_marca.json`. Contrato del `<id>.json`: ver vo_editor.py."""
    r = _dlx(T, True) / p
    e = r / "edit"
    tm = _j(r / "titulos_marca.json", {}) or {}
    cs = tm.get("subs") or {}
    tl = LT._tl(T, p, vo=True)
    job = _j(e / "job.json", {}) or {}
    ent, titulo = VO.entregado_de(r, DL)
    W = VO.palabras_guion(tl, cs["guion"], cs.get("fix"))
    pal = VO.pal_sub(W, (str(ent) + ".palabras.json") if ent else None, cs.get("hold_max", 0.3))
    subs = VO.subs_marca(pal, cs)
    ts = TS.tramos(T, p, ajustes={}, W=W, vo=True)
    fin = float(tl["out_end"])
    broll = VO.bloques_broll(LT.broll_vo(T, p), tl, tm, pal, banco_idx, TB.es_caminando, TB.tope_para, out, id_)
    carteles = VO.carteles_titulos(tm, [b["out"] for b in tl["beats"]])
    av = e / "av_nosubs.mp4"
    medios = {}
    if not args.sin_proxies:
        t = time.time()
        if proxy_negro(av, out / f"{id_}_limpio.mp4", fin, args.forzar):
            medios["limpio"] = f"{id_}_limpio.mp4"
        if av.exists() and proxy(av, out / f"{id_}_broll.mp4", (), args.forzar):
            medios["broll"] = f"{id_}_broll.mp4"
        if ent and proxy(ent, out / f"{id_}_entregado.mp4", (), args.forzar):
            medios["entregado"] = f"{id_}_entregado.mp4"
        print(f"   proxies {list(medios)} · {sum((out / v).stat().st_size for v in medios.values()) / 1e6:.1f} MB · {time.time() - t:.0f} s")
    else:
        for k in ("limpio", "broll", "entregado"):
            if (out / f"{id_}_{k}.mp4").exists():
                medios[k] = f"{id_}_{k}.mp4"
    medios["limpio_parches"] = 0
    medios["zoom_en_base"] = False
    tira_f, tira_n = None, 0
    if medios.get("broll"):                      # la tira sale del proxy CON b-roll (el limpio es negro)
        tira_n = tira(out / medios["broll"], out / f"{id_}_tira.jpg", fin, args.forzar)
        tira_f = f"{id_}_tira.jpg" if tira_n else None
    onda = ondas(out / medios["entregado"]) if medios.get("entregado") else []
    sug = [] if args.sin_sugeridos else sugeridos(T, ts, cache, args.rapido)
    d = {"tanda": T, "pieza": p, "id": id_, "vo": True, "titulo": titulo, "dur": round(fin, 3), "fps": 30, "mecanismo": "vo", "medios": medios,
         "origen": {"proyecto": T, "pieza": p, "storyboard": str(r / "storyboard.json"), "titulos_marca": str(r / "titulos_marca.json"),
                    "timeline": str(e / "timeline.json"), "base": str(av), "entregado": str(ent) if ent else None,
                    "palabras": (str(ent) + ".palabras.json") if ent else None},
         "words": ts["words"], "bordes": ts["bordes"], "tramos": ts["tramos"], "voz": ts["voz"], "cortes": [],
         "broll": broll, "presets": [], "cartel": carteles[0] if carteles else None, "carteles": carteles, "zooms": [], "encuadres": [],
         "apertura": None, "apertura_sfx": AP.SFX_OFRECIDOS, "apertura_vol_min": AP.SFX_VOL_MIN, "apertura_luces": False,
         "sub_entrada": None, "sub_entradas": [], "sub_salida": None, "sub_salidas": [], "luces": [], "luces_ms": [], "leak": EN.leak_preview(out),
         "sub_renglones": [{"id": f"sr{k}", "t0": float(r["t0"]), "t1": float(r["t1"]), "lado": r.get("lado"), "texto": r.get("texto"), "n": int(r.get("n") or 1)}
                           for k, r in enumerate(cs.get("renglones") or []) if isinstance(r, dict)],   # V21
         "subs": subs, "estilo": {"font": "Red Hat Display", "size": 96, "color": VO.BLANCO, "nombre": "marca", "mv": None, "sub": 96,
                                  "look": {"base": {}, "actual": None}},
         "sugeridos": sug, "ajustes_tramos": {},
         "tira": tira_f, "tira_n": tira_n, "ondas": onda, "ondas_paso": 0.05}
    d.update(capas_audio(T, p, r, e, job, fin, tl))
    print(f"   audio: voz {len(d['ondas_voz'])} · música {d['musica'] and d['musica']['archivo']} · vacías: {d['audio_motivos'] or '—'}")
    (out / f"{id_}.json").write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    nb = sum(1 for b in broll if not b.get("capa"))
    print(f"   {id_}.json · {len(ts['tramos'])} tramos · {nb} b-roll + {len(broll) - nb} capas · {len(carteles)} carteles · {len(subs)} subs")
    mini = miniatura(out / medios["entregado"], out / f"{id_}_mini.jpg", args.forzar) if medios.get("entregado") else None
    return {"id": id_, "proyecto": T, "titulo": titulo, "editada": True, "estado": "", "dur": d["dur"], "mini": mini}


def main_global(a):
    """`--global PROY/PIEZA …` → `Downloads/_EDITOR/` (UNA página con todos los videos; id = «PROY-PIEZA»). Suma a lo que ya había."""
    out = Path(a.salida) if a.salida else DL / "_EDITOR"
    pagina = out / "index.html"
    stamp = time.strftime("%Y%m%d-%H%M%S")
    out.mkdir(exist_ok=True)
    if not pagina.exists():
        shutil.copy2(PLANTILLA, pagina)
        print(f"   página nueva desde la plantilla → {pagina}")
    elif pagina.read_bytes() != PLANTILLA.read_bytes():
        if a.actualizar_pagina:
            shutil.copy2(pagina, out / f"index.html.bak-{stamp}")
            shutil.copy2(PLANTILLA, pagina)
            print(f"   página reemplazada por la plantilla (respaldo index.html.bak-{stamp})")
        else:
            print("   ⚠ index.html difiere de la plantilla: NO se pisa (--actualizar-pagina)")
    bdir = out / "banco"
    bdir.mkdir(exist_ok=True)
    for f in MEDIOS.glob("*.*"):
        if f.name != "manifest.json" and (not (bdir / f.name).exists() or (bdir / f.name).stat().st_mtime < f.stat().st_mtime):
            shutil.copy2(f, bdir / f.name)
    banco_idx = {Path(x["k"]).name.lower(): x["k"] for x in _j(MEDIOS / "banco.json", [])}
    cache_f = out / "_cache_sugeridos.json"
    cache = _j(cache_f, {}) or {}
    viejo = _j(out / "editor.json", {}) or {}
    tanda_items = {x["id"]: x for x in viejo.get("piezas_tanda") or []}
    for spec in a.global_:
        sp = Path(spec)
        if sp.suffix.lower() == ".mp4":              # un video suelto, sin datos de edición → gris en el menú
            idv = re.sub(r"[^A-Za-z0-9._-]+", "-", sp.stem)
            tanda_items.setdefault(idv, {"id": idv, "proyecto": "Sueltos", "titulo": sp.stem, "editada": False, "sin_datos": True,
                                         "estado": "sin datos de edición"})
            continue
        T, _, p = spec.replace("\\", "/").partition("/")
        id_ = f"{T}-{p}"
        print(f"== {id_}", flush=True)
        r = _dlx(T, True) / p
        try:
            if (r / "storyboard.json").exists() and (r / "titulos_marca.json").exists():
                tanda_items[id_] = exportar_pieza_vo(T, p, id_, out, banco_idx, a, cache)
            else:
                print(f"   !! {spec}: la página global sólo carga piezas VO (storyboard.json + titulos_marca.json) por ahora → gris en el menú")
                tanda_items[id_] = {"id": id_, "proyecto": T, "titulo": id_, "editada": False, "sin_datos": True, "estado": "sin datos de edición"}
        except LT.NoAplica as ex:
            print(f"   fuera de alcance: {ex}")
        cache_f.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
    pt = _j(EDIC / "scripts" / "presets" / "presets_texto.json", {}) or {}
    cat = (pt.get("catalogo") or {}).get("presets") or {}
    catalogo = [{"id": k, "gdr": v.get("gdr"), "familia": v.get("familia"),
                 "origen": (pt.get("presets") or {}).get(k, {}).get("origen", "")} for k, v in cat.items()]
    colores = {k: v for k, v in ((pt.get("comun") or {}).get("colores") or {}).items() if not k.startswith("_")}
    cat_sub, estandar = estilos_sub()
    items = list(tanda_items.values())
    ids = [x["id"] for x in items if x.get("editada")]
    (out / "editor.json").write_text(json.dumps({
        "tanda": "EDITOR", "global": True, "piezas": ids, "piezas_tanda": items, "generado": time.strftime("%Y-%m-%d %H:%M"),
        "banco_grupos": len(list(bdir.glob("reel_*.mp4"))), "presets": catalogo, "colores": colores,
        "estilos_sub": cat_sub + [VO.ESTILO_SUB_MARCA], "estandar": estandar, "fuentes": copiar_fuentes(out, VO.FUENTES_VO),
        "estilos_cartel": estilos_cartel() + [VO.ESTILO_CARTEL_MARCA], "audio": AE.bancos("EDITOR", out, a.forzar)},
        ensure_ascii=False), encoding="utf-8")
    tot = sum(f.stat().st_size for f in out.rglob("*") if f.is_file() and not f.name.startswith("_")) / 1e6
    print(f"OK · {len(ids)} videos · _EDITOR/ = {tot:.1f} MB · {out}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tanda", nargs="?")
    ap.add_argument("--global", dest="global_", nargs="+", metavar="PROY/PIEZA",
                    help="V20: UNA página con todos los videos → Downloads/_EDITOR/ (VO: MAQUETA-1009/p1; un .mp4 suelto = gris «sin datos»)")
    ap.add_argument("--salida", help="carpeta de salida (pruebas; default <T>/_editor o Downloads/_EDITOR)")
    ap.add_argument("piezas", nargs="*")
    ap.add_argument("--rapido", action="store_true", help="sugeridos sólo léxicos (sin Gemma local)")
    ap.add_argument("--sin-proxies", action="store_true")
    ap.add_argument("--sin-sugeridos", action="store_true")
    ap.add_argument("--forzar", action="store_true", help="rehace los proxies aunque estén al día")
    ap.add_argument("--actualizar-pagina", action="store_true",
                    help="reemplaza _editor/index.html por la plantilla (respaldo index.html.bak-<stamp>)")
    ap.add_argument("--guardar-plantilla", action="store_true",
                    help="sentido inverso: copia <T>/_editor/index.html → plantilla (respaldo) y sale")
    a = ap.parse_args()
    if a.global_:
        return main_global(a)
    if not a.tanda:
        ap.error("falta la tanda (o --global PROY/PIEZA)")
    T = a.tanda
    raiz = _dlx(T)
    out = Path(a.salida) if a.salida else raiz / "_editor"
    pagina = out / "index.html"
    stamp = time.strftime("%Y%m%d-%H%M%S")
    if a.guardar_plantilla:
        if not pagina.exists():
            sys.exit(f"!! no existe {pagina}")
        PLANTILLA.parent.mkdir(parents=True, exist_ok=True)
        if PLANTILLA.exists() and PLANTILLA.read_bytes() != pagina.read_bytes():
            shutil.copy2(PLANTILLA, PLANTILLA.with_name(f"index.html.bak-{stamp}"))
        shutil.copy2(pagina, PLANTILLA)
        print(f"OK · plantilla = {pagina} → {PLANTILLA}")
        return
    piezas = a.piezas or sorted(x.name for x in raiz.glob("ad*") if (x / "edit" / "timeline.json").exists())
    out.mkdir(exist_ok=True)
    if not PLANTILLA.exists():
        sys.exit(f"!! falta la plantilla {PLANTILLA}")
    if not pagina.exists():
        shutil.copy2(PLANTILLA, pagina)
        print(f"   página nueva desde la plantilla → {pagina}")
    elif pagina.read_bytes() != PLANTILLA.read_bytes():
        if a.actualizar_pagina:
            shutil.copy2(pagina, out / f"index.html.bak-{stamp}")
            shutil.copy2(PLANTILLA, pagina)
            print(f"   página reemplazada por la plantilla (respaldo index.html.bak-{stamp})")
        else:
            print("   ⚠ index.html difiere de la plantilla: NO se pisa (--actualizar-pagina la reemplaza; --guardar-plantilla R74 hace lo inverso)")
    # banco
    bdir = out / "banco"
    bdir.mkdir(exist_ok=True)
    if not (MEDIOS / "banco.json").exists():
        sys.exit("!! falta BANCO/_EDITOR_MEDIOS → correr antes `python scripts/artifact/banco_medios.py`")
    for f in MEDIOS.glob("*.*"):
        if f.name == "manifest.json":
            continue
        d = bdir / f.name
        if not d.exists() or d.stat().st_mtime < f.stat().st_mtime:
            shutil.copy2(f, d)
    banco = _j(MEDIOS / "banco.json", [])
    banco_idx = {Path(x["k"]).name.lower(): x["k"] for x in banco}
    cache_f = out / "_cache_sugeridos.json"
    cache = _j(cache_f, {}) or {}
    hechas = []
    for p in piezas:
        print(f"== {T}/{p}", flush=True)
        try:
            exportar_pieza(T, p, out, banco_idx, a, cache)
            hechas.append(p)
        except LT.NoAplica as ex:
            print(f"   fuera de alcance: {ex}")
        cache_f.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
    pt = _j(EDIC / "scripts" / "presets" / "presets_texto.json", {}) or {}
    cat = (pt.get("catalogo") or {}).get("presets") or {}
    catalogo = [{"id": k, "gdr": v.get("gdr"), "familia": v.get("familia"),
                 "origen": (pt.get("presets") or {}).get(k, {}).get("origen", "")} for k, v in cat.items()]
    colores = {k: v for k, v in ((pt.get("comun") or {}).get("colores") or {}).items() if not k.startswith("_")}
    cat_sub, estandar = estilos_sub()
    fuentes = copiar_fuentes(out)
    todas = piezas_tanda(T, out, hechas)      # V19a: menú de videos (TODAS las piezas de la tanda)
    (out / "editor.json").write_text(json.dumps({"tanda": T, "piezas": hechas, "piezas_tanda": todas, "generado": time.strftime("%Y-%m-%d %H:%M"),
                                                 "banco_grupos": len(list(bdir.glob("reel_*.mp4"))),
                                                 "presets": catalogo, "colores": colores,
                                                 "estilos_sub": cat_sub, "estandar": estandar, "fuentes": fuentes,
                                                 "estilos_cartel": estilos_cartel(),
                                                 "audio": AE.bancos(T, out, a.forzar)},      # V19c: bancos de sonido/música + vistas previas
                                                ensure_ascii=False), encoding="utf-8")
    tot = sum(f.stat().st_size for f in out.rglob("*") if f.is_file() and not f.name.startswith("_")) / 1e6
    print(f"OK · {len(hechas)} piezas · _editor/ = {tot:.1f} MB · {out}")


if __name__ == "__main__":
    main()
