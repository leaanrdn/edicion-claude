# -*- coding: utf-8 -*-
"""keywords_auto.py — P2a KEYWORDS-AUTO (XCEPTION 17-11, técnica S03 de CATALOGO-Y-PLAN § A): 1 keyword de COLOR por bloque
del subtítulo en ≈60 % de los bloques, con `palabras_estilo` de subs.py (lo que ya existe: no es texto dinámico, subs.py no
se toca). Es SUBTÍTULO BÁSICO (REFORMA 17-11).

    python -P scripts/plan/keywords_auto.py <T> <adN> [--densidad 0.6] [--color amarillo] [--escribir] [--quitar]
                                            [--segun-edicion] [--muestra [PNG]]

- BLOQUES = los de subs.py MISMO: se ejecuta subs.py (sin quemar, SUBS_SIN_QUEMAR=1) sobre una copia del edit/ en %TEMP% y
  se leen sus globales: `chunks` (el partido final: chunker + huérfanas + `_parte_un_renglon`), `disp` (lo que se ve),
  `_SE` (tiempos), `_PID` (tramos de preset: no se dibujan) y `_OCU` (sub oculto). No se reimplementa el partido.
- ELIGE 1 palabra en round(densidad × bloques visibles): sustantivo/verbo de peso (no stopword, ≥ min_letras, no «débil» ni
  -mente), PREFIERE las de dolor/producto (zumbido, pitido, oído, dormir, Mentra…), nunca en un bloque con cifra, nunca la
  misma palabra en dos bloques resaltados seguidos, repartidas (castigo al vecino). Parámetros: decisiones/keywords.json.
- ESCRIBE (sólo con --escribir) `palabras_estilo: [{"s", "color", "_palabra", "_origen": "keywords_auto"}]` en edit/job.json
  (subs.py ignora las claves «_»). Las entradas que ya estaban NO se pisan: su bloque cuenta como resaltado. Re-correr borra
  las propias y recalcula (idempotente); --quitar saca sólo las propias. Los `s` cambian con cada build: correrlo DESPUÉS
  del sync de editar.py y ANTES de subs.py (si `_edicion.json[adN]` trae `palabras_estilo`, el sync las vuelve a pisar).
- NO APLICA (AVISO, rc 0, no escribe): k-bold (estilos 4/5, `karaoke_caja`: no admite acento en el sub) y palabra por
  encuadre. Karaoke (1/2/3/montserrat) → AVISO (la palabra activa manda) pero escribe.
- PALETA (SUBS § PALETA: 1 base + ≤2 acentos, uno domina): familias = `#hex` del cartel en `_edicion.json[adN]` + colores de
  `palabras_estilo`/`colores` que ya estaban + karaoke + el nuevo. Más de `max_acentos` → ROJO, no escribe.
- --segun-edicion: corre sólo si `_edicion.json[adN].keywords` = {"modo": "auto", "densidad"?, "color"?}; sin la clave
  imprime «no pedido» y sale 0. Es el gancho para cablearlo al pipeline (editar.py no se toca desde acá).
- --muestra [PNG]: antes/después de 6 bloques renderizados (subs.py sin quemar + ffmpeg sobre av_nosubs.mp4, en %TEMP%).

Forma copiada de: scripts/plan/variedad_tanda.py (DEC = scripts/comun/decisiones/*.json, `familia_hex`/`bgr_a_hex`
importados, códigos de salida), scripts/artifact/aplicar_editor.py `colores_job` (entrada {s, color, _palabra}), editar.py
`es_kbold` y la escritura del job (json indent 1), muestra_subs.py (cuadros con ffmpeg + hoja PIL, la banda del sub).
Códigos de salida: 0 plan/escrito/aviso/no aplica/no pedido · 1 ROJO (paleta) · 2 falta tanda/pieza/archivo o subs.py no corrió.
Test: scripts/verificar/test_keywords_auto.py
"""
import argparse
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass

EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
DEC = EDIC / "scripts" / "comun" / "decisiones"
KW = json.loads((DEC / "keywords.json").read_text(encoding="utf-8"))
SKILL = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll")
SUBS = SKILL / "subs.py"
ORIGEN = "keywords_auto"
KBOLD_ESTILOS = ("4", "5")                      # = editar.KBOLD_ESTILOS
MUESTRA_DEF = DL / "MUESTRA-XC-P2a-keywords.png"
sys.path.insert(0, str(EDIC / "scripts" / "plan"))
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
from variedad_tanda import bgr_a_hex, familia_hex  # noqa: E402

STOP = {w.lower() for w in KW["stopwords"]}
DEBIL = {w.lower() for w in KW["debiles"]}
PREF = [re.compile(p) for p in KW["preferidas"]]
PUNT = ".,¿?¡!:;\"“”«»…()[]'"


# ------------------------------------------------------------------ texto
def limpio(t):
    return str(t or "").strip().strip(PUNT).strip().lower()


def norm(t):
    s = unicodedata.normalize("NFD", limpio(t)).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", s)


def preferida(t):
    w = limpio(t)
    return bool(w) and any(p.search(w) for p in PREF)


def es_candidata(t):
    """palabra que puede llevar el color: de peso (no stopword/débil/-mente, ≥ min_letras) o preferida; nunca con cifra."""
    w = limpio(t)
    if not w or any(ch.isdigit() for ch in w) or " " in w:
        return False
    if preferida(w):
        return True
    if w in STOP or w in DEBIL or w.endswith("mente"):
        return False
    return sum(ch.isalpha() for ch in w) >= int(KW.get("min_letras", 4))


def puntaje(t):
    w = limpio(t)
    if preferida(w):
        return 3.0 + min(len(w), 12) / 100
    return 1.0 + min(len(w), 12) / 24


def misma(a, b):
    """misma palabra para «nunca dos seguidas»: igual o una prefijo de la otra (oído/oídos, pitido/pitidos)."""
    a, b = norm(a), norm(b)
    return bool(a) and bool(b) and (a == b or (min(len(a), len(b)) >= 4 and (a.startswith(b) or b.startswith(a))))


# ------------------------------------------------------------------ job
def es_kbold(jj):
    """k-bold = estilo «4»/«5»/«*bold*» o `karaoke_caja` en el job (copiada de editar.es_kbold)."""
    est = str(jj.get("estilo"))
    return est in KBOLD_ESTILOS or "bold" in est.lower() or bool(jj.get("karaoke_caja"))


def leer_job(jp):
    raw = Path(jp).read_bytes()
    return raw, json.loads(raw)


def escribir_job(jp, jj, raw_antes):
    """json indent 1 como editar.py, con el fin de línea y el cierre que ya tenía el archivo (CRLF se respeta)."""
    eol = "\r\n" if b"\r\n" in raw_antes else "\n"
    txt = json.dumps(jj, ensure_ascii=False, indent=1).replace("\n", eol)
    if raw_antes.endswith(b"\n"):
        txt += eol
    Path(jp).write_bytes(txt.encode("utf-8"))


def propias(e):
    return isinstance(e, dict) and e.get("_origen") == ORIGEN


# ------------------------------------------------------------------ bloques (subs.py mismo)
def bloques_sub(ed, job=None, dest=None):
    """Ejecuta subs.py (SUBS_SIN_QUEMAR=1) sobre una COPIA de `ed` (los *.json + fonts/) y devuelve sus bloques.
    `job` = dict que reemplaza al job.json de la copia; `dest` = carpeta de trabajo que se conserva (para la muestra)."""
    ed = Path(ed)
    jj = dict(job if job is not None else json.loads((ed / "job.json").read_bytes()))
    jj.setdefault("root", str(ed.parent))          # subs lee <root>/../_edicion.json (carteles sobre split): el de la pieza
    base = Path(dest) if dest else Path(tempfile.mkdtemp(prefix="kw_auto_"))
    te = base / "edit"
    ns = {"__name__": "__subs_keywords_auto__", "__file__": str(SUBS)}
    argv0, env0 = sys.argv[:], os.environ.get("SUBS_SIN_QUEMAR")
    buf, rc = io.StringIO(), 0
    try:
        te.mkdir(parents=True, exist_ok=True)
        for f in ed.glob("*.json"):
            shutil.copy2(f, te / f.name)
        if (ed / "fonts").is_dir():
            shutil.copytree(ed / "fonts", te / "fonts", dirs_exist_ok=True)
        (te / "job.json").write_text(json.dumps(jj, ensure_ascii=False, indent=1), encoding="utf-8")
        sys.argv = [str(SUBS), str(te / "job.json")]
        os.environ["SUBS_SIN_QUEMAR"] = "1"
        with redirect_stdout(buf), redirect_stderr(buf):
            exec(compile(SUBS.read_text(encoding="utf-8"), str(SUBS), "exec"), ns)  # noqa: S102
    except SystemExit as e:
        rc = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
        if not isinstance(e.code, (int, type(None))):
            buf.write(str(e.code))
    except Exception as e:  # noqa: BLE001
        rc = 1
        buf.write(f"\n{type(e).__name__}: {e}")
    finally:
        sys.argv = argv0
        if env0 is None:
            os.environ.pop("SUBS_SIN_QUEMAR", None)
        else:
            os.environ["SUBS_SIN_QUEMAR"] = env0
        ass = (te / "master.ass").read_text(encoding="utf-8") if (te / "master.ass").exists() else ""
        if not dest:
            shutil.rmtree(base, ignore_errors=True)
    if "chunks" not in ns or "_SE" not in ns:
        raise RuntimeError(f"subs.py no llegó a partir los bloques (rc {rc}):\n{buf.getvalue()[-800:]}")
    words, disp, SE = ns["words"], ns["disp"], ns["_SE"]
    PID, OCU = ns.get("_PID") or {}, ns.get("_OCU") or []
    bloques = []
    for n, c in enumerate(ns["chunks"]):
        t0, t1 = float(SE[n][0]), float(SE[n][1])
        tapado = sum(max(0.0, min(t1, b) - max(t0, a)) for a, b in OCU)
        texto = " ".join(str(disp[j]) for j in c)
        bloques.append({"n": n, "idx": list(c), "texto": texto, "t0": t0, "t1": t1,
                        "visible": c[0] not in PID and tapado < 0.8 * max(1e-3, t1 - t0),
                        "cifra": any(ch.isdigit() for ch in texto)})
    est = {"estilo": ns.get("_EST"), "kar": bool(ns.get("KAR")), "kcaja": ns.get("KCAJA"), "pal": bool(ns.get("PAL")),
           "kcol": ns.get("KCOL")}
    return {"bloques": bloques, "words": words, "disp": disp, "estado": est, "acol": ns["_acol"],
            "kpal": ns.get("KCAJA_PALETA") or {}, "rc": rc, "salida": buf.getvalue(), "ass": ass}


def bloque_de_s(B, s):
    """índice de palabra y bloque de un `s` (misma vara que subs.py: la más cercana, tolerancia 0,06)."""
    W = B["words"]
    if not W:
        return None, None
    j = min(range(len(W)), key=lambda k: abs(W[k]["s"] - float(s)))
    if abs(W[j]["s"] - float(s)) >= 0.06:
        return None, None
    return j, next((b for b in B["bloques"] if j in b["idx"]), None)


# ------------------------------------------------------------------ color y paleta
def resolver_color(nombre, B):
    """amarillo/dorado (paleta de palabras_estilo de subs.py) · naranja/azul/rosa/verde/rojo (KCAJA_PALETA) · #RRGGBB ·
    &HBBGGRR → «&HBBGGRR» (ya resuelto: así variedad_tanda lo cuenta como acento)."""
    c = str(nombre or "").strip()
    a = B["acol"](c)
    if not str(a).startswith("&H") and c.lower() in B["kpal"]:
        a = B["kpal"][c.lower()]
    a = str(a).rstrip("&").upper()
    return a if re.fullmatch(r"&H[0-9A-F]{6}", a) else None


def familia_ass(col, B):
    a = resolver_color(col, B)
    h = bgr_a_hex(a) if a else None
    return familia_hex(h) if h else None


def paleta(jj, ep, nueva_col, B):
    """[(familia, origen)] de los acentos de la pieza con la keyword nueva."""
    out = []
    for c in (ep.get("cartel") if isinstance(ep.get("cartel"), list) else []):
        for h in re.findall(r"#[0-9a-fA-F]{6}", c.get("opts", "") if isinstance(c, dict) else ""):
            f = familia_hex(h)
            if f:
                out.append((f, "cartel"))
    for k in ("palabras_estilo", "colores"):
        for e in jj.get(k) or []:
            if isinstance(e, dict) and e.get("color") and not propias(e):
                f = familia_ass(e["color"], B)
                if f:
                    out.append((f, k))
    if B["estado"]["kar"] and not B["estado"]["kcaja"]:
        f = familia_ass(B["estado"]["kcol"] or "&H00FFFF", B)
        if f:
            out.append((f, "karaoke"))
    f = familia_hex(bgr_a_hex(nueva_col) or "")
    if f:
        out.append((f, "keywords"))
    return out


# ------------------------------------------------------------------ elección
def elegir(B, jj, densidad):
    """→ (elegidos {n_bloque: j_palabra}, manuales {n_bloque: j}, objetivo, visibles)."""
    W, D = B["words"], B["disp"]
    vis = [b for b in B["bloques"] if b["visible"]]
    objetivo = round(densidad * len(vis))
    manuales = {}
    for k in ("palabras_estilo", "colores"):
        for e in jj.get(k) or []:
            if isinstance(e, dict) and "s" in e and not propias(e):
                j, b = bloque_de_s(B, e["s"])
                if b is not None:
                    manuales.setdefault(b["n"], j)
    cand = {}
    for b in vis:
        if b["cifra"] or b["n"] in manuales:
            continue
        # sólo palabras que subs.py engancha a ELLAS por su `s` (Whisper a veces da dos palabras con el mismo inicio:
        # «el cuerpo» 41,772/41,772 → subs.py pintaría «el», la primera más cercana)
        cs = sorted(((puntaje(D[j]), -j, j) for j in b["idx"]
                     if es_candidata(D[j]) and bloque_de_s(B, round(float(W[j]["s"]), 3))[0] == j), reverse=True)
        if cs:
            cand[b["n"]] = [(p, j) for p, _, j in cs]
    pen = float(KW.get("vecino_penal", 0.85))
    vetados = set()
    for _ in range(len(vis) + 1):
        tomados = set(manuales)
        elegidos = []
        libres = [n for n in cand if n not in vetados]
        while len(tomados) < objetivo and libres:
            def ef(n):
                return cand[n][0][0] * (pen if (n - 1 in tomados or n + 1 in tomados) else 1.0)
            n = max(libres, key=lambda m: (ef(m), -m))
            libres.remove(n)
            tomados.add(n)
            elegidos.append(n)
        # nunca la misma palabra en dos bloques resaltados seguidos (los manuales cuentan)
        res, prev, choque = {}, None, None
        for n in sorted(set(elegidos) | set(manuales)):
            if n in manuales:
                prev = D[manuales[n]]
                continue
            j = next((j for _, j in cand[n] if prev is None or not misma(D[j], prev)), None)
            if j is None:
                choque = n
                break
            res[n], prev = j, D[j]
        if choque is None:
            return res, manuales, objetivo, vis
        vetados.add(choque)
    return res, manuales, objetivo, vis


# ------------------------------------------------------------------ muestra
def muestra(ed, jj_antes, jj_despues, B, elegidos, png, etiqueta):
    """antes/después de 6 bloques seguidos (forma de muestra_subs.py: ffmpeg + hoja PIL; ffmpeg sin fontconfig → PIL)."""
    from PIL import Image, ImageDraw, ImageFont
    video = Path(ed) / "av_nosubs.mp4"
    if not video.exists():
        print(f"  ~ muestra: falta {video} (sin video no hay cuadros)")
        return None
    vis = [b for b in B["bloques"] if b["visible"]]
    mejor, mi = None, None
    for i in range(0, max(1, len(vis) - 5)):
        v = vis[i:i + 6]
        k = sum(1 for b in v if b["n"] in elegidos)
        pref = sum(1 for b in v if b["n"] in elegidos and preferida(B["disp"][elegidos[b["n"]]]))
        sc = (-abs(k - 4) * 10 + pref - (5 if any(b["cifra"] for b in v) else 0), -i)
        if mejor is None or sc > mejor:
            mejor, mi = sc, i
    sel = vis[mi:mi + 6]
    tmp = Path(tempfile.mkdtemp(prefix="kw_muestra_"))
    filas = []
    try:
        for lado, jj in (("antes", jj_antes), ("despues", jj_despues)):
            d = tmp / lado
            bloques_sub(ed, job=jj, dest=d)
            ass = (d / "edit" / "master.ass").as_posix().replace(":", "\\:")
            fdir = (d / "edit" / "fonts").as_posix().replace(":", "\\:")
            for b in sel:
                t = (b["t0"] + b["t1"]) / 2
                p = tmp / f"{lado}-{b['n']}.png"
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-copyts", "-i", str(video),
                                "-vf", f"subtitles='{ass}':fontsdir='{fdir}'", "-frames:v", "1", str(p)],
                               capture_output=True)
        txt = (tmp / "despues" / "edit" / "master.ass").read_text(encoding="utf-8")
        ys = [int(m) for m in re.findall(r"\\pos\(\d+,(\d+)\)", txt)]
        ybase = max(set(ys), key=ys.count) if ys else 1124
        F = EDIC / "fonts" / "Montserrat" / "static" / "Montserrat-Bold.ttf"
        tf, tf2 = ImageFont.truetype(str(F), 30), ImageFont.truetype(str(F), 24)
        ESC, BH, GAP, TOP, LAB = 0.62, 330, 14, 96, 40
        w = int(1080 * ESC)
        h = int(BH * ESC)
        hoja = Image.new("RGB", (GAP * 3 + w * 2, TOP + len(sel) * (LAB + h + GAP) + GAP), (16, 16, 18))
        dr = ImageDraw.Draw(hoja)
        dr.text((GAP, 14), etiqueta, font=tf, fill=(255, 255, 255))
        for x, t in ((GAP, "ANTES (sin keywords)"), (GAP * 2 + w, "DESPUÉS (keywords_auto)")):
            dr.text((x, 58), t, font=tf2, fill=(210, 210, 215))
        for i, b in enumerate(sel):
            y = TOP + i * (LAB + h + GAP)
            kw = B["disp"][elegidos[b["n"]]] if b["n"] in elegidos else "—"
            dr.text((GAP, y + 6), f"{b['t0']:.2f}s  «{b['texto']}»  → {kw}", font=tf2,
                    fill=(255, 220, 90) if b["n"] in elegidos else (170, 170, 175))
            for c, lado in enumerate(("antes", "despues")):
                p = tmp / f"{lado}-{b['n']}.png"
                if not p.exists():
                    continue
                im = Image.open(p).convert("RGB")
                y0 = max(0, ybase - 250)
                cr = im.crop((0, y0, 1080, min(im.height, y0 + BH))).resize((w, h), Image.LANCZOS)
                hoja.paste(cr, (GAP + c * (GAP + w), y + LAB))
        Path(png).parent.mkdir(parents=True, exist_ok=True)
        hoja.save(png)
        filas.append(png)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return filas[0] if filas else None


# ------------------------------------------------------------------ main
def main(argv=None):
    ap = argparse.ArgumentParser(description="1 keyword de color por bloque del sub (palabras_estilo de subs.py)")
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--densidad", type=float)
    ap.add_argument("--color")
    ap.add_argument("--escribir", action="store_true", help="escribe edit/job.json (sin esto sólo imprime el plan)")
    ap.add_argument("--quitar", action="store_true", help="saca sólo las entradas propias (_origen keywords_auto)")
    ap.add_argument("--segun-edicion", action="store_true",
                    help="corre sólo si _edicion.json[adN].keywords = {modo: auto}; si no, «no pedido» (rc 0)")
    ap.add_argument("--muestra", nargs="?", const=str(MUESTRA_DEF), help=f"PNG antes/después (default {MUESTRA_DEF})")
    a = ap.parse_args(argv)

    try:
        from tanda_nombre import dl_o
        tdir = dl_o(a.tanda, estricto=True)
    except SystemExit as e:
        print(e)
        return 2
    ed = tdir / a.pieza / "edit"
    jp = ed / "job.json"
    if not jp.exists() or not (ed / "timeline.json").exists():
        print(f"!! falta {jp if not jp.exists() else ed / 'timeline.json'}")
        return 2
    raw, jj = leer_job(jp)
    try:
        edic = json.loads((tdir / "_edicion.json").read_text(encoding="utf-8")) if (tdir / "_edicion.json").exists() else {}
    except Exception:  # noqa: BLE001
        edic = {}
    ep = edic.get(a.pieza) if isinstance(edic.get(a.pieza), dict) else {}
    pedido = ep.get("keywords") if isinstance(ep.get("keywords"), dict) else None
    tag = f"{tdir.name}/{a.pieza}"

    if a.quitar:
        pe = jj.get("palabras_estilo") or []
        quedan = [e for e in pe if not propias(e)]
        if len(quedan) == len(pe):
            print(f"{tag}: no hay entradas propias de keywords_auto (nada que quitar)")
            return 0
        if quedan:
            jj["palabras_estilo"] = quedan
        else:
            jj.pop("palabras_estilo", None)
        escribir_job(jp, jj, raw)
        print(f"{tag}: quitadas {len(pe) - len(quedan)} entradas de keywords_auto (quedan {len(quedan)} ajenas)")
        return 0
    if a.segun_edicion and not (pedido and str(pedido.get("modo", "auto")).lower() == "auto"):
        print(f"{tag}: keywords no pedido en _edicion.json[{a.pieza}] (sin la clave no corre)")
        return 0

    densidad = a.densidad if a.densidad is not None else float((pedido or {}).get("densidad", KW["densidad"]))
    color = a.color or (pedido or {}).get("color") or KW["color"]
    if es_kbold(jj):
        print(f"AVISO {tag}: k-bold (estilo {jj.get('estilo')}, caja {jj.get('karaoke_caja')}) no admite acento en el sub "
              f"(SUBS § PALETA): keywords_auto no aplica, no se escribe nada")
        return 0
    try:
        B = bloques_sub(ed)
    except Exception as e:  # noqa: BLE001
        print(f"!! {tag}: {e}")
        return 2
    st = B["estado"]
    if st["kcaja"]:
        print(f"AVISO {tag}: k-bold (karaoke_caja del preset {st['estilo']}) no admite acento: no aplica, no se escribe nada")
        return 0
    if st["pal"]:
        print(f"AVISO {tag}: palabra por encuadre (estilo {st['estilo']}): cada bloque es 1 palabra, keywords_auto no aplica")
        return 0
    col = resolver_color(color, B)
    if not col or not familia_hex(bgr_a_hex(col) or ""):
        print(f"!! {tag}: color «{color}» no es un acento (blanco/gris/negro o ilegible)")
        return 2

    elegidos, manuales, objetivo, vis = elegir(B, jj, densidad)
    D, W = B["disp"], B["words"]
    n_cif = sum(1 for b in vis if b["cifra"])
    total = len(elegidos) + len(manuales)
    print(f"PLAN keywords_auto {tag} · estilo {st['estilo']} · color {color} ({col}) · densidad {densidad:.2f}")
    print(f"  bloques visibles {len(vis)} (con cifra {n_cif}) · objetivo {objetivo} · elegidos {len(elegidos)}"
          f" + manuales {len(manuales)} = {total} ({total / max(1, len(vis)):.0%})")
    for b in vis:
        if b["n"] in elegidos:
            j = elegidos[b["n"]]
            print(f"  {b['t0']:7.2f}  «{b['texto']}»  → {limpio(D[j])}{'  ★' if preferida(D[j]) else ''}")
        elif b["n"] in manuales:
            print(f"  {b['t0']:7.2f}  «{b['texto']}»  (manual: {D[manuales[b['n']]]})")
    if total < objetivo:
        print(f"  ~ faltan {objetivo - total}: no hay más bloques con palabra de peso (sin cifra, sin repetir la anterior)")
    fams = paleta(jj, ep, col, B)
    distintas = list(dict.fromkeys(f for f, _ in fams))
    print("  paleta: " + (" + ".join(f"{f} ({'/'.join(sorted({o for g, o in fams if g == f}))})" for f in distintas)
                          or "sin acentos") + f" = {len(distintas)} acento(s), máx {KW.get('max_acentos', 2)}")
    if st["kar"]:
        print(f"AVISO {tag}: karaoke prendido ({st['estilo']}): la palabra activa ({st['kcol']}) manda; la keyword es el "
              f"2.º acento y se ve sólo cuando no es la activa"
              + (" — y es de la MISMA familia que el karaoke: se confunde con la palabra activa (otro --color o sin keywords)"
                 if familia_ass(st["kcol"] or "&H00FFFF", B) == familia_hex(bgr_a_hex(col) or "") else ""))
    if any(isinstance(ep.get(k), list) for k in ("palabras_estilo",)) or \
            isinstance((edic.get("_default") or {}).get("palabras_estilo"), list):
        print(f"AVISO {tag}: _edicion.json trae palabras_estilo → el sync de editar.py las vuelve a poner en el job y pisa "
              f"las de keywords_auto (correrlo DESPUÉS del sync)")
    if len(distintas) > int(KW.get("max_acentos", 2)):
        print(f"ROJO {tag}: {len(distintas)} familias de acento > {KW.get('max_acentos', 2)} (1 base + ≤2 acentos): "
              f"no se escribe; elegí --color de una familia que ya esté ({', '.join(distintas[:-1])})")
        return 1

    nuevo = dict(jj)
    ajenas = [e for e in (jj.get("palabras_estilo") or []) if not propias(e)]
    mias = [{"s": round(float(W[j]["s"]), 3), "color": col, "_palabra": str(D[j]).strip().strip(PUNT).strip(),
             "_origen": ORIGEN} for j in sorted(elegidos.values(), key=lambda k: W[k]["s"])]
    if ajenas or mias:
        nuevo["palabras_estilo"] = ajenas + mias
    else:
        nuevo.pop("palabras_estilo", None)
    if a.muestra:
        p = muestra(ed, jj, nuevo, B, elegidos, Path(a.muestra),
                    f"P2a KEYWORDS-AUTO · {tag} · {color} · {len(elegidos)}/{len(vis)} bloques")
        if p:
            print(f"-> muestra: {p}")
    if not a.escribir:
        print("  (sin --escribir: no se escribió nada)")
        return 0
    if nuevo == jj:
        print(f"{tag}: job.json ya estaba así (idempotente)")
        return 0
    escribir_job(jp, nuevo, raw)
    print(f"{tag}: escritas {len(mias)} palabras_estilo de keywords_auto en {jp}"
          + (f" (se respetaron {len(ajenas)} que ya estaban)" if ajenas else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
