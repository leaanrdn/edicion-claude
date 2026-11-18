# -*- coding: utf-8 -*-
"""mv_cara.py — altura del SUBTÍTULO pegada a cabeza+cuello, MEDIDA, como `mv_zonas` (22-10 noche, Leandro 20-10).

    python scripts/componer/mv_cara.py <proy> <adN> [--edit DIR] [--paso 0.5] [--gap 32] [--lado auto|abajo|arriba]
                                                   [--ass master.ass] [--sin-escribir]
    <proy>: ruta absoluta, nombre de tanda («FOUNDER-H36-EN-FAMILIA», «FOUNDER/FOUNDER-H36-EN-FAMILIA») o carpeta bajo Downloads.
    Última línea de la salida:  MV_ZONAS [[t0, t1, mv], …]
    24-10 (B5): las zonas se GUARDAN solas en `_edicion.json[<pieza>]["mv_zonas"]` (atómico + candado, sólo esa clave; `--sin-escribir`
    o FRENAR = no se guarda). `editar.py` las re-aplica al job en cada build/subs. Detalle por tramo en `<pieza>/edit/_mv_cara.json`.
    NO toca `job.json`. Exit 2 = FRENAR (sin lugar).

REGLA (reglas/SUBS-CARTELES-OVERLAYS.md § «SUBTÍTULO PEGADO A LA CABEZA»): persona a pantalla completa → se mide qué lado de
cabeza+cuello tiene MÁS aire; abajo → el sub va JUSTO DEBAJO del cuello (--gap px); arriba → JUSTO ARRIBA del pelo. UNA altura por
FORMATO visual (full / pip): se usa el cuello MÁS BAJO / la cabeza MÁS ALTA de todos los planos del formato. B-roll full = hereda
el formato del plano anterior. Pantalla dividida = `mv_costura` del split.json (790 si falta, como split_aroll). Sin lugar → FRENAR.

CÓMO CONVIERTE a `mv` (semántica de subs.py: `\\an2\\pos(540, 1920-mv)` = borde de ABAJO de la caja de línea en y=1920-mv):
no se inventa el desplazamiento caja↔pos: se RENDERIZA (ffmpeg `ass` sobre gris, como hace subs.py) una sonda con las MISMAS capas
(sombras + texto), fuente/tamaño/tracking y renglones de cada evento de `master.ass` («HgHgHg» por renglón) y se mide la CAJA VISIBLE
(píxeles que difieren del fondo, con el halo: el mismo criterio que `caja_sub_y.py` y `sub_vs_cabeza_pip`) respecto de `\\pos`.
 · abajo: el borde de ARRIBA de esa caja = cuello + gap  (el sub crece hacia abajo; mv varía con los renglones)
 · arriba: el borde de ABAJO de esa caja = pelo − gap    (el sub crece hacia arriba; mv fijo)
Medición de personas: matte del pip (`compose.json` pips[].mask → cabeza_cuello de sub_vs_cabeza_pip, con la geometría del pip) y,
en a-roll sin matte, rembg (espacio_insert.medir_persona) sobre `av_nosubs.mp4`, SÓLO en los tramos de a-roll (no b-roll/split).
Los renglones y el estilo salen de `edit/master.ass`. 12-11 (H74 ad4/ad5, huevo-gallina): si todavía no hay (subs.py da ROJO «sin
altura medida» justamente porque falta esta medida), `ass_sonda` arma `edit/_master_sonda.ass` corriendo subs.py SIN quemar sobre una
copia del job con `mv` provisorio — la altura no entra en la medida (la sonda re-posiciona). `editar.py` corre este script solo en
el paso `subs` cuando la pieza no tiene `mv` ni `mv_zonas`. Un texto ANGOSTO (k-bold sin halo: «Y», «Sí») no se mide; una clave sin
ninguno medible se sondea con «HgHgHgHg». Test: scripts/verificar/test_mv_cara_sonda.py.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.path.insert(0, str(EDIC / "scripts" / "componer"))
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
import zonas as Z  # noqa: E402  F1-b (03-11): el lado del sub = zonas.zona_sub (la regla «pegado a cabeza+cuello, lado con más aire»)
W, H = Z.W, Z.H
MV_COSTURA_DEF = 790          # = split_aroll.py (default de la línea centrada sobre la costura)
SUBS = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll") / "subs.py"   # = editar.py SKILL
MV_SONDA = 470                # = `_MVS` de subs.py: sólo para que arme el ASS (la sonda re-posiciona con \\an2\\pos: no se mide)
SONDA_TXT = "HgHgHgHg"        # texto de sonda de una clave sin ningún texto medible (asc. + desc.; el que usó el editor de H74 ad5)
PIP_FULL = 0.95               # pip con alto >= esto = persona a su tamaño delante de un fondo (formato «full»)


# ───────────────────────────── resolución de rutas
def resolver_edit(proy, ad, edit_opt):
    if edit_opt:
        return Path(edit_opt)
    p = Path(proy)
    cands = [p, Path.home() / "Downloads" / proy, Path.home() / "Downloads" / "FOUNDER" / proy]
    for c in cands:
        if (c / ad / "edit").is_dir():
            return c / ad / "edit"
    try:
        import tanda_nombre as TN
        d = TN.dl_dir(proy)
        if (d / ad / "edit").is_dir():
            return d / ad / "edit"
    except Exception:  # noqa: BLE001
        pass
    sys.exit(f"!! no encuentro {proy}/{ad}/edit (usar --edit DIR)")


def jl(p, d=None):
    p = Path(p)
    if not p.exists():
        return d
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return d


def dur_video(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout.strip() or 0)


# ───────────────────────────── planos (formato visual de cada tramo del timeline de salida)
def armar_planos(edit, dur):
    """-> lista [{t0,t1,fmt,...}] contigua 0..dur. fmt: aroll | fondo (persona full delante de un fondo) | pip | split | broll."""
    comp = jl(edit / "compose.json", {}) or {}
    split = jl(edit / "split.json", {}) or {}
    tl = jl(edit / "timeline.json", {}) or {}
    capas = []   # (t0, t1, prioridad, dict)
    for i, x in enumerate(split.get("planos") or []):
        modo = str(x.get("modo", "")).lower()
        if modo == "split":
            capas.append((float(x["t0"]), float(x["t1"]), 5, {"fmt": "split", "mv": int(split.get("mv_costura", MV_COSTURA_DEF))}))
        else:
            if modo not in ("full", ""):
                print(f"   ~ split.json plano {i}: modo «{modo}» desconocido → se trata como b-roll full (hereda)")
            capas.append((float(x["t0"]), float(x["t1"]), 2, {"fmt": "broll", "_de": f"split.json[{i}]"}))
    for i, p in enumerate(comp.get("pips") or []):
        try:
            from pip_estandar import pips_ancho
            cx, cy, cw, ch = p["crop"]
            pw = pips_ancho(p, cw, ch)
            alto = float(p.get("alto", 0.45))
            full = alto >= PIP_FULL
            capas.append((float(p["t0"]), float(p["t1"]), 4, {"fmt": "fondo" if full else "pip", "pip": i, "pw": pw,
                                                              "esc": pw / cw, "crop": [cx, cy, cw, ch], "x": p["x"], "y": p["y"]}))
        except Exception as e:  # noqa: BLE001
            print(f"   ~ compose.json pips[{i}] ilegible ({e})")
    for i, x in enumerate(comp.get("inserts") or []):
        capas.append((float(x["t0"]), float(x["t1"]), 1, {"fmt": "broll", "_de": f"compose.json inserts[{i}]"}))
    for t in tl.get("takes") or []:
        for a, b, *_r in t.get("ins") or []:
            capas.append((float(a), float(b), 1, {"fmt": "broll", "_de": "timeline.json ins"}))
    cortes = sorted({0.0, dur} | {c for a, b, _, _ in capas for c in (a, b) if 0 <= c <= dur})
    planos = []
    for a, b in zip(cortes, cortes[1:]):
        if b - a < 1e-3:
            continue
        m = (a + b) / 2
        c = max((x for x in capas if x[0] <= m < x[1]), key=lambda x: x[2], default=None)
        d = dict(c[3]) if c else {"fmt": "aroll"}
        d.update(t0=round(a, 3), t1=round(b, 3))
        planos.append(d)
    # b-roll hereda el formato del plano anterior (si arranca la pieza, del siguiente)
    for i, d in enumerate(planos):
        if d["fmt"] != "broll":
            continue
        j = i - 1
        while j >= 0 and planos[j]["fmt"] == "broll":
            j -= 1
        if j < 0:
            j = i + 1
            while j < len(planos) and planos[j]["fmt"] == "broll":
                j += 1
        if 0 <= j < len(planos):
            d["hereda"] = planos[j]["fmt"]
            d["hereda_de"] = j
    return planos


def fmt_efectivo(planos, d):
    return d["hereda"] if d["fmt"] == "broll" and "hereda" in d else d["fmt"]


# ───────────────────────────── medición de personas
def medir_pip(edit, d, paso):
    """cabeza+cuello del matte del pip (geometría de compose.json) en px del cuadro final. -> {top,cuello,x0,x1,n}|None"""
    from sub_vs_cabeza_pip import cabeza_cuello, leer_video
    comp = jl(edit / "compose.json", {})
    p = comp["pips"][d["pip"]]
    mask = edit / p["mask"]
    if not mask.exists():
        return None
    n = max(1, int(round((d["t1"] - d["t0"]) / paso)))
    # tiempo del matte = src_t0 + (t - t0 del pip)
    ini = float(p.get("src_t0", 0)) + (d["t0"] - float(p["t0"]))
    cx, cy, cw, ch = d["crop"]
    # el matte puede venir YA recortado al crop (alfa_esquina.mp4: cw×ch → coords en espacio del crop, como lee el gate
    # sub_vs_cabeza_pip) o a cuadro completo (video_concat_alfa.mp4: 1080×1920 → se resta el origen del crop)
    pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0:s=x",
                         str(mask)], capture_output=True, text=True).stdout.strip().split("x")
    mw, mh = (int(pr[0]), int(pr[1])) if len(pr) == 2 else (cw, ch)
    recortado = (mw, mh) == (cw, ch) and (cw, ch) != (W, H)
    if recortado:
        fr = leer_video(mask, cw, ch, max(0.0, ini), paso, n, gris=True)
        cx = cy = 0
    else:
        fr = leer_video(mask, W, H, max(0.0, ini), paso, n, gris=True)
    tops, cue, x0s, x1s = [], [], [], []
    for a in fr:
        cc = cabeza_cuello(a)
        if cc is None:
            continue
        x0, y0, x1, y1 = [float(v) for v in cc]
        tops.append(d["y"] + (y0 - cy) * d["esc"]); cue.append(d["y"] + (y1 - cy) * d["esc"])
        x0s.append(d["x"] + (x0 - cx) * d["esc"]); x1s.append(d["x"] + (x1 - cx) * d["esc"])
    if not tops:
        return None
    return {"top": int(round(min(tops))), "cuello": int(round(max(cue))), "x0": int(min(x0s)), "x1": int(max(x1s)), "n": len(tops),
            "fuente": f"matte {p['mask']}"}


def medir_rembg(edit, t0, t1, paso):
    import espacio_insert as EI
    base = edit / "av_nosubs.mp4"
    if not base.exists():
        return None
    r = EI.medir_persona(base, t0, max(t1, t0 + paso), edit=None, paso=paso, usar_cache=False)
    if not r:
        return None
    return {"top": r["top"], "cuello": r["cuello"], "x0": r["x0"], "x1": r["x1"], "n": r["muestras"], "fuente": "rembg av_nosubs"}


# ───────────────────────────── subtítulos: sonda de tinta
TAGS_OK = re.compile(r"\\(?:fn[^\\}]+|fs\d+(?:\.\d+)?|fsp-?[\d.]+|fscx\d+(?:\.\d+)?|fscy\d+(?:\.\d+)?|b[01]|i[01]|fe\d+)")


def ass_sonda(edit):
    """12-11 (H74 ad4/ad5): `edit/_master_sonda.ass` = el master.ass que subs.py arma con ESTE job, sin quemar, cuando todavía no
    hay altura (sin master.ass no se podía medir y sin medir subs.py no lo armaba). Copia del job con `mv` provisorio (`MV_SONDA`)
    y sin `presets` (no son el sub; con «detrás» subs.py re-renderiza av_nosubs) → `subs.py` con `SUBS_SIN_QUEMAR` → se renombra.
    No deja master.ass ni final.mp4 y no toca job.json. -> Path de la sonda."""
    edit = Path(edit)
    job, master = edit / "job.json", edit / "master.ass"
    if not job.exists():
        sys.exit(f"!! falta {job}: sin job no hay subtítulos que sondear")
    jj = json.loads(job.read_text(encoding="utf-8"))
    if jj.get("mv") is None:
        jj["mv"] = MV_SONDA
    jj.pop("presets", None)
    js, sonda, previo = edit / "_job_sonda.json", edit / "_master_sonda.ass", edit / "_master_previo_sonda.ass"
    if master.exists():
        master.replace(previo)            # (no pasa por main: sólo sin master.ass) un master.ass real nunca se pisa
    try:
        js.write_text(json.dumps(jj, ensure_ascii=False, indent=1), encoding="utf-8")
        r = subprocess.run([sys.executable, str(SUBS), str(js)], capture_output=True, text=True, encoding="utf-8", errors="replace",
                           env={**os.environ, "SUBS_SIN_QUEMAR": "1", "PYTHONIOENCODING": "utf-8"}, cwd=str(EDIC))
        if r.returncode != 0 or not master.exists():
            sys.exit(f"!! sonda: subs.py (sin quemar, mv {jj['mv']}) no armó el ASS: {(r.stdout + r.stderr).strip()[-400:]}")
        master.replace(sonda)
    finally:
        js.unlink(missing_ok=True)
        if previo.exists():
            previo.replace(master)
    print(f"   sin master.ass: sonda {sonda.name} armada con subs.py (sin quemar, mv provisorio {jj['mv']}; la altura no se mide)")
    return sonda


def leer_ass(ass):
    txt = Path(ass).read_text(encoding="utf-8")
    cab = txt.split("[Events]")[0]
    ev = []
    for ln in txt.splitlines():
        if not ln.startswith("Dialogue:"):
            continue
        p = ln[len("Dialogue:"):].split(",", 8)    # 9 campos: Layer, Start, End, Style, Name, MarginL, MarginR, Effect, Text
        if len(p) < 9:
            continue
        def seg(s):
            h, m, sc = s.strip().split(":")
            return int(h) * 3600 + int(m) * 60 + float(sc)
        ev.append({"layer": int(p[0]), "t0": seg(p[1]), "t1": seg(p[2]), "style": p[3], "text": p[8]})
    return cab, ev


ANIM = re.compile(r"\\(?:fad\([^)]*\)|t\([^)]*\)|move\([^)]*\)|k[fo]?\d+|pos\([^)]*\))")


def grupos(ev):
    """un grupo por instante de arranque (TODAS las capas del evento: sombras + texto nítido).
    -> [{t0,t1,nl,firma}], firma = ((layer, estilo, tags sin pos/animación) por capa) — lo que define la caja visible."""
    # sólo el estilo del SUBTÍTULO (el más frecuente; los presets/textos eventuales `Preset`, carteles, etc. no son el sub)
    from collections import Counter
    cnt = Counter(e["style"] for e in ev)
    est = "Sub" if "Sub" in cnt else (cnt.most_common(1)[0][0] if cnt else None)
    ev = [e for e in ev if e["style"] == est]
    por = {}
    for e in ev:
        por.setdefault(round(e["t0"], 3), []).append(e)
    out = []
    for t0 in sorted(por):
        capas = sorted(por[t0], key=lambda x: x["layer"])
        top = capas[-1]
        limpio = re.sub(r"\{[^}]*\}", "", top["text"]).strip()
        if not limpio:
            continue
        nl = len(re.split(r"\\N|\\n", limpio))
        firma = tuple((c["layer"], c["style"], ANIM.sub("", "".join(re.findall(r"\{[^}]*\}", c["text"])[:1]))) for c in capas)
        out.append({"t0": t0, "t1": max(x["t1"] for x in por[t0]), "nl": nl, "firma": firma, "txt": limpio})
    return out


def sondear_todo(edit, cab, gr):
    """Sonda CADA texto distinto del video (la caja visible depende de las letras y del ancho: el criterio de caja_sub_y exige
    >120 px por fila, así que un texto angosto recorta el halo). Devuelve {(firma, nl): dict(top=mediana, bot=mediana, ...)}:
    la MEDIANA sobre todos los textos de ese estilo y nº de renglones = «una palabra típica» (altura estable; el error de cada
    palabra suelta queda en `dispersion` y se informa). 12-11: los textos angostos (sin caja medible) se saltean; una clave que no
    tiene NINGUNO medible se sondea con `SONDA_TXT` por renglón."""
    items = sorted({(g["firma"], g["nl"], g["txt"]) for g in gr}, key=repr)
    res = {}
    for i in range(0, len(items), 10):
        res.update(sondear(edit, cab, items[i:i + 10]))
    por = {}
    for (firma, nl, txt), v in res.items():
        if v is not None:
            por.setdefault((firma, nl), []).append(v)
    faltan = sorted({(f, n) for f, n, _t in items} - set(por), key=repr)
    for i in range(0, len(faltan), 10):
        for (firma, nl, txt), v in sondear(edit, cab, [(f, n, "\\N".join([SONDA_TXT] * n)) for f, n in faltan[i:i + 10]]).items():
            if v is None:
                sys.exit(f"!! sonda sin caja para {(firma, nl)} ni con «{SONDA_TXT}» (fuente no encontrada en edit/fonts?)")
            por[(firma, nl)] = [v]
    out = {}
    for k, v in por.items():
        ts = sorted(x[0] for x in v); bs = sorted(x[1] for x in v)
        out[k] = {"top": ts[len(ts) // 2], "bot": bs[len(bs) // 2], "top_min": ts[0], "top_max": ts[-1], "bot_min": bs[0],
                  "bot_max": bs[-1], "n": len(v)}
    return out


def sondear(edit, cab, claves):
    """claves: [(firma, nl, texto)] -> {clave: (off_arriba, off_abajo)} = distancia de \\pos al borde de ARRIBA / de ABAJO de la caja
    VISIBLE (la que mide caja_sub_y.py: píxeles que difieren del fondo, con el halo/sombra del sub). caja_top = pos - off_arriba;
    caja_bot = pos - off_abajo (negativo si la caja baja de pos). Se renderiza el mismo juego de capas con el texto real."""
    P = 1000
    claves = list(claves)
    tmp = Path(tempfile.mkdtemp())
    try:
        shutil.copytree(edit / "fonts", tmp / "fonts") if (edit / "fonts").is_dir() else (tmp / "fonts").mkdir()
        ls = []
        for k, (firma, nl, txt) in enumerate(claves):
            txt = txt.replace("\n", "\\N")
            for (lay, st, bloque) in firma:
                b = bloque.strip("{}")
                b = re.sub(r"\\an\d", "", b)
                ls.append(f"Dialogue: {lay},0:00:{k:02d}.00,0:00:{k:02d}.90,{st},,0,0,,{{\\an2\\pos(540,{P}){b}}}{txt}")
        (tmp / "p.ass").write_text(cab + "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, Effect, Text\n\n" +
                                   "\n".join(ls) + "\n", encoding="utf-8")
        e = lambda p: Path(p).as_posix().replace(":", "\\:")  # noqa: E731
        r = subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", f"color=c=0x808080:s={W}x{H}:r=1:d={len(claves) + 1}",
                            "-vf", f"ass='{e(tmp / 'p.ass')}':fontsdir='{e(tmp / 'fonts')}'", "-frames:v", str(len(claves)),
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
        a = np.frombuffer(r.stdout, np.uint8)
        tam = W * H * 3
        if a.size < tam * len(claves):
            sys.exit(f"!! sonda de caja: ffmpeg no devolvió {len(claves)} cuadros ({r.stderr.decode(errors='ignore')[:300]})")
        res = {}
        for k, cl in enumerate(claves):
            fr = a[k * tam:(k + 1) * tam].reshape(H, W, 3).astype(int)
            d = np.abs(fr - 128).sum(2) > 60            # = caja_sub_y.py
            filas = np.where(d.sum(1) > 120)[0]
            # 12-11 (H74 ad5 «Y», H72-LEAN ad2 «Sí»): con k-bold la capa nítida no tiene halo y un texto angosto no llega a 120 px
            # por fila (el criterio de caja_sub_y) → no se mide ESE texto (antes cortaba la medida entera); sondear_todo decide.
            res[cl] = (P - int(filas[0]), P - int(filas[-1])) if len(filas) else None
        return res
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def caja_real(edit, cab, g, pos, t):
    """(top, bot) de la caja VISIBLE del evento `g` puesto con \\pos(540,pos) SOBRE el cuadro real de av_nosubs.mp4 en t
    (mismo criterio que caja_sub_y.py: lo visible depende del fondo: el halo negro sobre un fondo oscuro no difiere)."""
    tmp = Path(tempfile.mkdtemp())
    try:
        shutil.copytree(edit / "fonts", tmp / "fonts") if (edit / "fonts").is_dir() else (tmp / "fonts").mkdir()
        txt = g["txt"].replace("\n", "\\N")
        ls = []
        for (lay, st, bloque) in g["firma"]:
            b = re.sub(r"\\an\d", "", bloque.strip("{}"))
            ls.append(f"Dialogue: {lay},0:00:00.00,0:00:05.00,{st},,0,0,,{{\\an2\\pos(540,{pos}){b}}}{txt}")
        (tmp / "p.ass").write_text(cab + "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, Effect, Text\n\n" +
                                   "\n".join(ls) + "\n", encoding="utf-8")
        e = lambda p: Path(p).as_posix().replace(":", "\\:")  # noqa: E731
        base = ["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(edit / "av_nosubs.mp4"), "-frames:v", "1"]
        fin = ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
        A = subprocess.run(base + ["-vf", f"scale={W}:{H}"] + fin, capture_output=True).stdout
        B = subprocess.run(base + ["-vf", f"scale={W}:{H},ass='{e(tmp / 'p.ass')}':fontsdir='{e(tmp / 'fonts')}'"] + fin, capture_output=True).stdout
        if len(A) < W * H * 3 or len(B) < W * H * 3:
            return None
        A = np.frombuffer(A, np.uint8)[: W * H * 3].reshape(H, W, 3).astype(int)
        B = np.frombuffer(B, np.uint8)[: W * H * 3].reshape(H, W, 3).astype(int)
        d = np.abs(A - B).sum(2) > 60
        filas = np.where(d.sum(1) > 120)[0]
        return (int(filas[0]), int(filas[-1])) if len(filas) else None
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ───────────────────────────── principal
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("proy"); ap.add_argument("pieza")
    ap.add_argument("--edit"); ap.add_argument("--paso", type=float, default=0.5)
    ap.add_argument("--gap", type=int, default=Z.GAP_SUB)
    ap.add_argument("--lado", default="auto", choices=["auto", "abajo", "arriba"])
    ap.add_argument("--ass"); ap.add_argument("--sin-escribir", action="store_true")
    ap.add_argument("--sin-afinar", action="store_true", help="no corrige el mv con la caja medida sobre el fondo real")
    a = ap.parse_args()
    edit = resolver_edit(a.proy, a.pieza, a.edit)
    av = edit / "av_nosubs.mp4"
    if not av.exists():
        sys.exit(f"!! falta {av}")
    dur = dur_video(av)
    ass = Path(a.ass) if a.ass else edit / "master.ass"
    if not ass.exists() and not a.ass:
        ass = ass_sonda(edit)   # 12-11: sin master.ass (subs todavía no pudo correr sin esta medida) → sonda propia
    if not ass.exists():
        sys.exit(f"!! falta {ass}")
    planos = armar_planos(edit, dur)
    cab, ev = leer_ass(ass)
    gr = grupos(ev)
    if not gr:
        sys.exit("!! master.ass sin subtítulos")

    # 1) medir personas por plano (sólo los formatos con persona medible)
    for d in planos:
        f = d["fmt"]
        if f in ("aroll", "fondo"):
            d["med"] = (medir_pip(edit, d, a.paso) if f == "fondo" else None) or medir_rembg(edit, d["t0"], d["t1"], a.paso)
        elif f == "pip":
            d["med"] = medir_pip(edit, d, a.paso) or medir_rembg(edit, d["t0"], d["t1"], a.paso)
    # 2) UNA altura por formato: cuello MÁS BAJO / pelo MÁS ALTO de todos los planos del formato
    grp = {"full": [d for d in planos if fmt_efectivo(planos, d) in ("aroll", "fondo") and d.get("med")],
           "pip": [d for d in planos if fmt_efectivo(planos, d) == "pip" and d.get("med")]}
    sonda = sondear_todo(edit, cab, gr)
    altura = {k: v["top_max"] - v["bot_min"] for k, v in sonda.items()}      # alto MÁXIMO de la caja visible (con halo)
    hmax = max(altura.values())
    refs, frenar = {}, []
    for nombre, lst in grp.items():
        if not lst:
            continue
        cue = max(d["med"]["cuello"] for d in lst); top = min(d["med"]["top"] for d in lst)
        aire_ab, aire_ar = H - cue - a.gap, top - a.gap
        lado = Z.zona_sub(top, cue, hmax, a.lado, a.gap)[0]     # F1-b: misma regla que antes, ahora en zonas.py (test_zonas)
        refs[nombre] = {"cuello_mas_bajo": cue, "pelo_mas_alto": top, "aire_abajo": aire_ab + a.gap, "aire_arriba": top,
                        "lado": lado, "gap": a.gap, "tramos": [[d["t0"], d["t1"]] for d in lst]}
        if lado is None:
            frenar.append((nombre, refs[nombre]["tramos"]))

    def mv_para(fmt_ef, g):
        k = (g["firma"], g["nl"])
        if fmt_ef == "split":
            return None
        r = refs.get("full" if fmt_ef in ("aroll", "fondo") else fmt_ef)
        if not r or r["lado"] is None:
            return "FRENAR"
        off_top, off_bot = sonda[k]["top"], sonda[k]["bot"]
        if r["lado"] == "abajo":
            pos = r["cuello_mas_bajo"] + a.gap + off_top      # caja_top = pos - off_top = cuello + gap
        else:
            pos = r["pelo_mas_alto"] - a.gap + off_bot        # caja_bot = pos - off_bot = pelo - gap
        return int(round(H - pos)) + corr.get("full" if fmt_ef in ("aroll", "fondo") else fmt_ef, 0)

    # 2b) AFINADO sobre el fondo real: el halo del sub sólo «difiere» donde el fondo no es oscuro, así que la caja que mide
    # caja_sub_y/los gates es más chica que la de la sonda sobre gris. Se pone el sub (con mv_para) sobre ~10 cuadros reales de av_nosubs,
    # se mide la caja visible y se corrige el mv con la MEDIANA del error (por formato). Sin esto el hueco real queda +10…+35 px.
    corr = {}
    if not a.sin_afinar:
        for nombre, r in refs.items():
            if r["lado"] is None:
                continue
            def _nom(g):
                d = next((p for p in planos if p["t0"] - 1e-6 <= g["t0"] < p["t1"] - 1e-6), None)
                fe = fmt_efectivo(planos, d) if d else None
                return "full" if fe in ("aroll", "fondo") else fe
            gs = [g for g in gr if g["t0"] < dur and _nom(g) == nombre]
            if len(gs) > 30:
                gs = [gs[int(i * (len(gs) - 1) / 29)] for i in range(30)]
            errs = []
            for g in gs:
                d = next(p for p in planos if p["t0"] - 1e-6 <= g["t0"] < p["t1"] - 1e-6)
                mv0 = mv_para(fmt_efectivo(planos, d), g)
                if mv0 == "FRENAR":
                    continue
                tm = min(max(g["t0"] + 0.5 * (g["t1"] - g["t0"]), 0.0), dur - 0.05)
                cj = caja_real(edit, cab, g, H - mv0, tm)
                if cj is None:
                    continue
                errs.append(cj[0] - (r["cuello_mas_bajo"] + a.gap) if r["lado"] == "abajo" else cj[1] - (r["pelo_mas_alto"] - a.gap))
            if errs:
                es = sorted(errs)
                corr[nombre] = int(round(es[len(es) // 2]))
                r["afinado"] = {"error_mediano_px": corr[nombre], "muestras": errs}
        print(f"   afinado sobre fondo real: corrección de mv por formato {corr or 'ninguna'}")

    # 3) zonas: bordes = planos ∪ arranques de evento; cada elemental usa el evento que está (o va a estar) visible
    cuts = sorted({0.0, dur} | {d["t0"] for d in planos} | {g["t0"] for g in gr if g["t0"] < dur})
    zonas, det = [], []
    mv_split = next((d["mv"] for d in planos if d["fmt"] == "split"), None)
    for x, y in zip(cuts, cuts[1:]):
        if y - x < 1e-3:
            continue
        d = next(p for p in planos if p["t0"] - 1e-6 <= x < p["t1"] - 1e-6)
        fe = fmt_efectivo(planos, d)
        g = next((g for g in reversed(gr) if g["t0"] <= x + 1e-6), gr[0])
        if fe == "split":
            mv = (planos[d["hereda_de"]] if d["fmt"] == "broll" else d).get("mv", mv_split)
        else:
            mv = mv_para(fe, g)
        det.append({"t0": round(x, 3), "t1": round(y, 3), "formato": d["fmt"] + (f">{fe}" if fe != d["fmt"] else ""), "renglones": g["nl"], "mv": mv})
        if mv == "FRENAR":
            continue
        if zonas and zonas[-1][2] == mv and abs(zonas[-1][1] - x) < 1e-6:
            zonas[-1][1] = round(y, 3)
        else:
            zonas.append([round(x, 3), round(y, 3), mv])
    out = {"pieza": a.pieza, "edit": str(edit), "dur": round(dur, 3), "gap": a.gap, "paso": a.paso,
           "planos": [{k: v for k, v in d.items() if k not in ("crop",)} for d in planos], "formatos": refs,
           "sonda_caja": {f"{k[1]} renglones · {len(k[0])} capas": {"caja_top_sobre_pos(mediana)": v["top"], "caja_base_sobre_pos(mediana)": v["bot"],
                                                                        "dispersion_top": [v["top_min"], v["top_max"]],
                                                                        "dispersion_base": [v["bot_min"], v["bot_max"]], "textos": v["n"],
                                                                        "alto_caja_max": altura[k]}
                           for k, v in sonda.items()},
           "tramos": det, "mv_zonas": zonas, "frenar": [{"formato": n, "tramos": t} for n, t in frenar]}
    if not a.sin_escribir:
        (edit / "_mv_cara.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for n, r in refs.items():
        print(f"   formato {n}: cuello más bajo {r['cuello_mas_bajo']} · pelo más alto {r['pelo_mas_alto']} · aire abajo {r['aire_abajo']} / arriba "
              f"{r['aire_arriba']} → lado {r['lado']}")
    for d in planos:
        print(f"   plano {d['t0']:6.2f}-{d['t1']:6.2f} {d['fmt']:6}" + (f" (hereda {d['hereda']})" if 'hereda' in d else "") +
              (f"  top {d['med']['top']} cuello {d['med']['cuello']} [{d['med']['fuente']}]" if d.get("med") else ""))
    for n, t in frenar:
        print(f"FRENAR: formato «{n}» sin lugar ni arriba ni abajo a {a.gap} px para el sub (alto de caja máx {hmax}): tramos {t}")
    print("MV_ZONAS " + json.dumps(zonas))
    # 24-10 (B5, § G): las zonas quedan en `_edicion.json[<pieza>].mv_zonas` (antes se pegaban a mano y un `--desde build` las perdía).
    # Atómico y con candado, SÓLO esa clave de esa pieza. No se escribe si hay FRENAR (zonas incompletas) ni con --sin-escribir.
    if not a.sin_escribir and not frenar and zonas:
        tanda = edit.parent.parent
        if (tanda / "_edicion.json").exists():
            sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
            import edicion_json as EJ
            EJ.poner(tanda, edit.parent.name, "mv_zonas", zonas)
            print(f"   mv_zonas: {len(zonas)} zona(s) guardadas en {tanda.name}/_edicion.json[{edit.parent.name}] (se re-aplican en cada build/subs)")
    return 2 if frenar else 0


if __name__ == "__main__":
    sys.exit(main())
