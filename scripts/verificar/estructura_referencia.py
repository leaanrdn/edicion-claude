# -*- coding: utf-8 -*-
"""estructura_referencia.py — la ESTRUCTURA DE EDICIÓN de una referencia y su MAPEO a NUESTRO guión (03-10).

    python scripts/verificar/estructura_referencia.py <TANDA> <ref> [--pieza adN]      # mapa completo, en texto

Nació del RETRO 02-10 (E1-E3): las réplicas salían con otra edición que su referencia (b-rolls repartidos en vez de
los tramos de la ref, 11 luces contra 0 en R68-ad1, planos faltantes). Para Leandro PLANOS y TEXTOS EN PANTALLA son
«absolutamente fundamentales»: esto los pone en la FICHA del agente `editor` (`ficha_pieza.py`, sección
«ESTRUCTURA DE LA REFERENCIA») y los usa el gate `edicion_vs_referencia.py` contra el entregable.

Fuentes, por prioridad (MANDA la primera que exista):
  1. verdad v2 `analisis/verdad-referencias/<T>-<ref>.json` (+ `Downloads/<T>/_referencias/_auditoria/<ref>.md`)
  2. `Downloads/<T>/_referencias/_analisis/<ref>.json` (sistema local; puede fallar — se dice)
Esquema: `scripts/comun/esquema_referencia.py`. Transcripción: `_referencias/edit/transcripts/<ref>.json`.

MAPEO (sin modelo): oraciones de la ref (Whisper) contra oraciones de nuestro guión, alineadas en ORDEN (DTW
monótono: el hook con el hook y el CTA con el CTA) por palabras de contenido compartidas + posición relativa. Cada
evento (plano, insert, cartel, apertura, transición, endcard) cae en la palabra equivalente de nuestra oración.
`por contenido` = la desc del plano nombra algo que nuestra frase dice · `por frase` = las oraciones comparten
palabras · `≈ posición` = sin palabras en común, va por lugar · `ADAPTAR:` = no se puede copiar (competidor,
noche/calle/vocabulario prohibido, o sin frase equivalente y fuera de lugar). Los `PLANO FUERA: <ref> plano N` del
guión (numeración del PREFLIGHT) se cruzan por tiempo. Si nuestro VO es bastante más corto que la ref, DESCANSO
VISUAL (`reglas/TRANSICIONES-RITMO-SONIDO.md` § Réplica): ráfagas ≤3-4 clips ≤2,2 s + planos de 2,5-4 s.
"""
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
DL = EDIC.parent
for _p in (str(AQUI), str(EDIC / "scripts")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import linea_de_tiempo as lt  # noqa: E402
from comun.esquema_referencia import apertura_tipo, normalizar  # noqa: E402

# «sobre» sólo como ENVASE del competidor («el sobre», «sobre en la mano»), no la preposición («goteando sobre queso»)
COMPET = re.compile(r"tinicalm|parche|floravance|\b(el|un|del|al|su) sobre\b|\bsobre (en|con|tinicalm)\b", re.I)
PROHIB = re.compile(r"\bnoche|nocturn|\bcalle\b|playa|parque|cigarra|grillo|chicharra|caracola|manejando", re.I)
STOP = set(("para pero como cuando donde porque sobre entre desde hasta este esta estos estas todo toda todos todas cada "
            "mucho mucha muchos muchas otro otra otros otras solo tambien ahora entonces aunque luego tiene tienen tenes "
            "estan estas esto eso esos esas ese algo nada nadie mismo misma ellos ellas usted vos nosotros hace hacer dice "
            "decir puede pueden fueron sido siendo despues antes mientras porque pues bien vamos mira mirá sabes sabés "
            "hombre mujer persona manos close plano primer fondo frente video toma camara mirando").split())
GENERICO = {"hombr", "mujer", "perso", "manos", "close", "plano", "prime", "fondo", "frent", "video", "camar", "mirad",
            "detra", "sobre", "mano", "medio", "cerca", "corte", "lento", "luz", "verde", "rojo", "azul"}
SIN = {"zumbi": "tinn", "pitid": "tinn", "silbi": "tinn", "acufe": "tinn", "tinni": "tinn", "ruido": "tinn",
       "capsu": "pasti", "pildo": "pasti", "otorr": "medic", "docto": "medic", "medic": "medic", "cereb": "cereb",
       "oidos": "oido", "orejas": "oreja", "audio": "audif", "audíf": "audif"}
# peso de la POSICIÓN relativa en el DTW (el contenido manda): con 2,0 las 14 primeras oraciones de jj1 (0-44 s)
# caían todas en nuestra 1ª oración aunque «Aquí te explico por qué» / «Soy otorrinolaringóloga» eran idénticas a las
# nuestras 2ª y 3ª (03-10; con 0,5 caen bien; jj3↔c3 da igual con 0,5 que con 0,8).
LAMBDA_POS = 0.5
MODO_ROT = {"persona_sola": "PERSONA SOLA", "capa": "A-ROLL + capa", "broll": "B-ROLL", "placa": "ENDCARD"}


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def _norm(s):
    s = unicodedata.normalize("NFD", (s or "").lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def toks(s):
    out = set()
    for w in re.findall(r"[a-zñ0-9]+", _norm(s)):
        if len(w) < 4 or w in STOP:
            continue
        k = w[:5]
        out.add(SIN.get(k, k))
    return out


def _sim(a, b):
    return len(a & b) / max(1, min(len(a), len(b))) if a and b else 0.0


def _f(x):
    return f"{x:.1f}".replace(".", ",")


# ------------------------------------------------------------------ carga
def tdir_de(T):
    p = Path(T)
    return p if p.is_absolute() and p.exists() else _dlx(T)


def cargar(T, ref):
    """-> dict(doc, fuente, words, tdir, ref, aud) o None. `doc` normalizado al esquema v2."""
    tdir = tdir_de(T)
    v = EDIC / "analisis" / "verdad-referencias" / f"{tdir.name}-{ref}.json"
    aud = tdir / "_referencias" / "_auditoria" / f"{ref}.md"
    an = tdir / "_referencias" / "_analisis" / f"{ref}.json"
    if v.exists():
        doc = json.loads(v.read_text(encoding="utf-8"))
        fuente = f"verdad v2 `analisis/verdad-referencias/{v.name}`" + (f" + auditoría `{aud}`" if aud.exists() else "")
    elif an.exists():
        doc = json.loads(an.read_text(encoding="utf-8"))
        fuente = f"⚠ sistema local `{an}` (SIN verdad auditada: puede fallar)"
    else:
        return None
    doc, _ = normalizar(doc)
    tr = tdir / "_referencias" / "edit" / "transcripts" / f"{ref}.json"
    words = lt._palabras(json.loads(tr.read_text(encoding="utf-8"))) if tr.exists() else []
    return {"doc": doc, "fuente": fuente, "words": words, "tdir": tdir, "ref": ref, "aud": aud if aud.exists() else None}


def guion_pieza(T, pieza):
    """-> (bloques [(etq, texto)], texto_hook | None, md_txt | '') de la pieza según `_edicion.json`."""
    tdir = tdir_de(T)
    n = int(re.sub(r"\D", "", pieza) or 0)
    ep = tdir / "_edicion.json"
    ecfg = json.loads(ep.read_text(encoding="utf-8")) if ep.exists() else {}
    g = (ecfg.get(pieza, {}) or {}).get("guion") or (ecfg.get("_default", {}) or {}).get("guion")
    if not g or not (EDIC / g).exists():
        return [], None, ""
    md = (EDIC / g).read_text(encoding="utf-8")
    m = re.search(rf"^## {n} ·.*?$(.*?)(?=^## \d+ ·|\Z)", md, re.S | re.M)
    if not m:
        return [], None, md
    sec = m.group(1)
    hook = re.search(r"TEXTO HOOK[^:]*:\s*(.+)", sec)
    return re.findall(r"^`\[([^\]]+)\]`\s*(.+)$", sec, re.M), (hook.group(1).strip() if hook else None), md


def winner_de(T, pieza):
    tn = tdir_de(T).name
    n = str(int(re.sub(r"\D", "", pieza) or 0))
    for sp in sorted((EDIC / "guiones" / tn).glob("_bloques-*.json")) if (EDIC / "guiones" / tn).exists() else []:
        cr = (json.loads(sp.read_text(encoding="utf-8")).get("creativos") or {}).get(n, {})
        if cr.get("winner"):
            return cr["winner"]
    return None


def plano_fuera(md, tdir, ref):
    """Planos declarados `PLANO FUERA: <ref> plano N[, M…] — motivo` (numeración del preflight) -> [(t0, t1, n, motivo)]."""
    pf = tdir / "_referencias" / "_preflight" / f"{ref}.planos.txt"
    filas = {int(a): (float(b), float(c)) for a, b, c in
             re.findall(r"^\s*(\d+)\.\s+([\d.]+)-\s*([\d.]+)\s", pf.read_text(encoding="utf-8"), re.M)} if pf.exists() else {}
    out = []
    for l in md.splitlines():
        m = re.match(rf"\s*PLANO FUERA:\s*{re.escape(ref)}\s+planos?\s+([\d,\sy]+?)\s*[—–-]\s*(.*)", l)
        if not m:
            continue
        for k in re.findall(r"\d+", m.group(1)):
            if int(k) in filas:
                out.append((*filas[int(k)], int(k), m.group(2)[:80]))
    return out


# ------------------------------------------------------------------ estructura
def modo(p, hay_aroll):
    q, c = p.get("quien"), p.get("composicion")
    if q == "placa":
        return "placa"
    if q == "aroll" and c in (None, "full"):
        return "persona_sola"
    if q == "aroll" or (hay_aroll and c in ("split_h", "split_v", "insert", "pip")):
        return "capa"
    return "broll"


def ficha_plano(p):
    c = p.get("composicion") or "full"
    if c in ("split_h", "split_v") and p.get("costura"):
        c += f" costura {round(p['costura'] * 100)} %"
    if c == "insert" and p.get("caja"):
        c += " caja " + lt._pct(p["caja"])
    med = {"foto": "IMAGEN", "video": "VIDEO", "animada": "ANIMADA"}.get(p.get("medio"), "¿medio?")
    ap = apertura_tipo(p.get("apertura"))
    return c, med, (f" · apertura {ap}" if ap and ap != "seco" else "")


def resumen(R):
    d = R["doc"]
    pl = sorted(d.get("planos") or [], key=lambda p: p["t0"])
    hay_aroll = any(p.get("quien") == "aroll" for p in pl)
    dur = float(d.get("dur_s") or (pl[-1]["t1"] if pl else 0))
    for p in pl:
        p["_modo"] = modo(p, hay_aroll)
    sola = sum(p["t1"] - p["t0"] for p in pl if p["_modo"] == "persona_sola")
    con_b = [p for p in pl if p["_modo"] in ("broll", "capa")]
    trans = d.get("transiciones") or []
    luces = [x for x in trans if x.get("tipo") in ("luz", "barra_luz")]
    carteles = [o for o in d.get("overlays") or [] if o.get("texto")]
    tins = [(i + 1, ti) for i, p in enumerate(pl) for ti in (p.get("texto_insert") or [])]
    largos = sorted(p["t1"] - p["t0"] for p in con_b)
    return {"planos": pl, "hay_aroll": hay_aroll, "dur": dur, "pct_sola": sola / dur if dur else 0.0,
            "broll_hasta": max((p["t1"] for p in con_b), default=0.0), "trans": trans, "luces": luces,
            "carteles": carteles, "texto_insert": tins, "sub": d.get("subtitulo") or {},
            "placas": [p for p in pl if p["_modo"] == "placa"], "largo_med": largos[len(largos) // 2] if largos else 0.0,
            "auditado": d.get("auditado_hasta_s")}


def estilo_motor(st):
    if not st.get("hay"):
        return "la ref NO tiene subtítulo"
    e, col = _norm(st.get("estilo")), _norm(st.get("color_caja"))
    if st.get("karaoke") or "por_palabra" in e:
        c = {"roja": "rojo", "amarilla": "amarillo"}.get(col, col or "naranja")
        return f'`"estilo": "5"` + `"karaoke_caja": "{c}"` (kbold)'
    if "caja" in e and not re.search(r"sin[_ ]caja", e):     # 06-11: «blanco_sin_caja» contiene «caja» y recomendaba la CAJA
        return '`"estilo": "caja"`' + ("" if col.startswith("blanc") or not col else f" (caja {col}: color más cercano)")
    return "`montserrat2` / `poppins` (blanco sin caja)"


def mv_de(y):
    ypx = round(y * 1920)
    return ypx, max(0, 1920 - ypx - 70)


# ------------------------------------------------------------------ mapeo
def oraciones_ref(words):
    out = []
    if not words:
        return out
    s0, s1 = words[0]["start"], max(words[-1]["end"], words[0]["start"] + 0.1)
    for a, b in lt._oraciones(words):
        tx = " ".join(w["text"] for w in words[a:b + 1])
        t0, t1 = words[a]["start"], words[b]["end"]
        out.append({"i0": a, "i1": b, "t0": t0, "t1": t1, "texto": tx, "tok": toks(tx), "pos": ((t0 + t1) / 2 - s0) / (s1 - s0)})
    return out


def oraciones_nuestras(bloques):
    tx = []
    for _, t in bloques:
        tx += [x.strip() for x in re.split(r"(?<=[.?!…])\s+", t) if x.strip()]
    tot = max(1, sum(len(x) + 1 for x in tx))
    out, acc = [], 0
    for x in tx:
        f0, acc = acc / tot, acc + len(x) + 1
        out.append({"texto": x, "tok": toks(x), "f0": f0, "f1": acc / tot, "pos": (f0 + acc / tot) / 2, "pal": x.split()})
    return out


def alinear(ro, oo):
    """DTW monótono ref->nuestro. -> (asign {i: j}, S matriz de similitud)."""
    n, m = len(ro), len(oo)
    S = [[_sim(r["tok"], o["tok"]) for o in oo] for r in ro]
    INF = float("inf")
    D = [[INF] * m for _ in range(n)]
    B = [[None] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            c = (1 - S[i][j]) + LAMBDA_POS * abs(ro[i]["pos"] - oo[j]["pos"])
            if i == 0 and j == 0:
                D[0][0] = c
                continue
            best, arg = INF, None
            for a, b in ((i - 1, j - 1), (i - 1, j), (i, j - 1)):
                if a >= 0 and b >= 0 and D[a][b] < best:
                    best, arg = D[a][b], (a, b)
            D[i][j], B[i][j] = best + c, arg
    por_ref, ij = {}, (n - 1, m - 1)
    while ij is not None:
        por_ref.setdefault(ij[0], []).append(ij[1])
        ij = B[ij[0]][ij[1]]
    asign = {i: max(js, key=lambda j: (S[i][j], -abs(ro[i]["pos"] - oo[j]["pos"]))) for i, js in por_ref.items()}
    return asign, S


class Mapa:
    """ref t (s) -> fracción de NUESTRO guión (0-1) y frase/palabra equivalente."""

    def __init__(self, words, bloques):
        self.w, self.ro, self.oo = words, oraciones_ref(words), oraciones_nuestras(bloques)
        self.ok = bool(self.ro and self.oo)
        if not self.ok:
            return
        self.asign, self.S = alinear(self.ro, self.oo)
        grupos = {}
        for i in sorted(self.asign):
            grupos.setdefault(self.asign[i], []).append(i)
        xs, fs = [self.ro[0]["t0"]], [0.0]
        for j, iis in sorted(grupos.items()):
            f0, f1 = self.oo[j]["f0"], self.oo[j]["f1"]
            tot = sum(max(self.ro[i]["t1"] - self.ro[i]["t0"], 0.1) for i in iis)
            acc = f0
            for i in iis:
                w = (f1 - f0) * max(self.ro[i]["t1"] - self.ro[i]["t0"], 0.1) / tot
                xs += [self.ro[i]["t0"], self.ro[i]["t1"]]
                fs += [acc, acc + w]
                acc += w
        pares = sorted(zip(xs, fs))
        self.xs, self.fs, top = [], [], 0.0
        for x, f in pares:
            if self.xs and x <= self.xs[-1]:
                continue
            top = max(top, f)
            self.xs.append(x)
            self.fs.append(top)
        self.xs.append(self.ro[-1]["t1"] + 0.01)
        self.fs.append(1.0)

    lineal = None

    def set_lineal(self, t0, t1):
        """La pieza replica sólo el TRAMO [t0, t1] de la ref (ver `tramo_replicado`): ref t -> fracción LINEAL."""
        self.lineal = (t0, t1)
        self.ok = bool(self.oo)

    def frac(self, t):
        if self.lineal:
            a, b = self.lineal
            return min(max((t - a) / max(b - a, 1e-6), 0.0), 1.0)
        if not self.ok:
            return None
        xs, fs = self.xs, self.fs
        if t <= xs[0]:
            return 0.0
        if t >= xs[-1]:
            return 1.0
        k = next(k for k in range(1, len(xs)) if xs[k] >= t)
        return fs[k - 1] + (fs[k] - fs[k - 1]) * (t - xs[k - 1]) / max(xs[k] - xs[k - 1], 1e-6)

    def oracion_de(self, f):
        return next((j for j, o in enumerate(self.oo) if o["f0"] <= f < o["f1"]), len(self.oo) - 1)

    def equivalente(self, t, desc="", lo=0):
        """-> (j, palabra, como, desvío) para un evento de la ref en t. `lo` = oración del evento anterior: el
        mapeo NUNCA vuelve atrás (mismo orden que la ref; 03-10: sin esto «por contenido» saltaba ±2 oraciones)."""
        f = self.frac(t)
        j = max(self.oracion_de(f), lo)
        o = self.oo[j]
        como = "por frase"
        i = next((k for k, r in enumerate(self.ro) if r["t0"] - 0.05 <= t <= r["t1"] + 0.05), None)
        if i is None or self.S[i][self.asign.get(i, j)] == 0:
            como = "≈ posición"
        kw = {k for k in toks(desc) if k not in GENERICO}
        if kw:
            cand = [(len(kw & self.oo[k]["tok"]), -abs(k - j), k) for k in range(max(lo, j - 1), min(len(self.oo), j + 2))]
            best = max(cand)
            if best[0] > 0:
                if best[2] != j:
                    j, o = best[2], self.oo[best[2]]
                como = "por contenido"
        fr = 0.0 if o["f1"] <= o["f0"] else min(max((f - o["f0"]) / (o["f1"] - o["f0"]), 0), 0.999)
        if como == "por contenido":
            hit = next((w for w in o["pal"] if toks(w) & kw), None)
            pal = hit or o["pal"][int(fr * len(o["pal"]))]
        else:
            pal = o["pal"][int(fr * len(o["pal"]))] if o["pal"] else ""
        pos_dif = abs((self.frac(t) or 0) - o["pos"])
        return j, re.sub(r"^[¿¡\W]+|[\W]+$", "", pal), como, pos_dif


def _dur_media(p):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                           capture_output=True, text=True, timeout=30)
        return float(r.stdout.strip())
    except Exception:  # noqa: BLE001
        return None


def dur_vo_nuestra(tdir, pieza, oo):
    """-> (segundos, 'medida'|'estimada')."""
    pd = tdir / pieza
    sb = pd / "storyboard.json"
    cand = []
    if sb.exists():
        a = json.loads(sb.read_text(encoding="utf-8")).get("audio")
        if a:
            cand.append(pd / a)
    cand += sorted(pd.glob("VO*.wav")) + sorted(pd.glob("VO*.mp3")) if pd.exists() else []
    # 03-10 (R68-ad3): la VO llega con el nombre de ElevenLabs («ElevenLabs_…Diego….mp3») y la ficha estimó
    # 77 s por caracteres con la real de 43,9 s en disco → cualquier .mp3/.m4a suelto de la pieza cuenta como VO.
    cand += [p for ext in ("*.mp3", "*.m4a") for p in sorted(pd.glob(ext))
             if not p.name.lower().startswith(("music", "musica"))] if pd.exists() else []
    for c in cand:
        if c.exists():
            d = _dur_media(c)
            if d:
                return d, "medida"
    chars = sum(len(o["texto"]) + 1 for o in oo)
    return chars / 15.0, "estimada: caracteres/15"


def eventos(R, mapa, fuera):
    """Eventos ordenados con su equivalente en nuestro guión."""
    s = resumen(R)
    out = []
    for n, p in enumerate(s["planos"], 1):
        c, med, ap = ficha_plano(p)
        desc = p.get("desc") or ""
        ev = {"t": p["t0"], "t1": p["t1"], "tipo": "plano", "n": n, "modo": p["_modo"],
              "que": f"P{n:02d} {MODO_ROT[p['_modo']]} {c} · {med}{ap} · {desc[:90]}", "desc": desc}
        mid = (p["t0"] + p["t1"]) / 2
        f = next((x for x in fuera if x[0] - 0.05 <= mid <= x[1] + 0.05), None)
        if f:
            ev["fuera"] = f"PLANO FUERA declarado (preflight {f[2]}: {f[3][:50]})"
        out.append(ev)
    for o in s["carteles"]:
        out.append({"t": o["t0"], "t1": o["t1"], "tipo": "cartel", "desc": o["texto"],
                    "que": f"CARTEL «{o['texto']}» {_f(o['t0'])}-{_f(o['t1'])} s · {lt._pct(o.get('caja')) or 'pos ?'} · {o.get('tipo')}"})
    for n, ti in s["texto_insert"]:
        out.append({"t": ti["t0"], "t1": ti["t1"], "tipo": "texto_insert", "desc": ti["texto"],
                    "que": f"TEXTO DEL INSERT P{n:02d} «{ti['texto']}»"})
    for x in s["trans"]:
        out.append({"t": x["t"], "tipo": "transicion", "desc": "", "que": f"TRANSICIÓN {x.get('tipo')}"})
    out.sort(key=lambda e: (e["t"], 0 if e["tipo"] == "plano" else 1))
    ult = 0
    for e in out:
        if mapa.ok:
            j, pal, como, dif = mapa.equivalente(e["t"], e.get("desc", ""), lo=ult)
            ult = j
            e.update(j=j, palabra=pal, como=como)
            txt = (e.get("desc") or "")
            if COMPET.search(txt):
                e["adaptar"] = "competidor → frasco Mentra / lo nuestro"
            elif PROHIB.search(txt):
                e["adaptar"] = "noche/calle/vocabulario prohibido → de día, adentro"
            elif como == "≈ posición" and dif > 0.12 and e["tipo"] != "transicion":
                e["adaptar"] = "sin frase equivalente y fuera de lugar → decidir dónde va o PLANO FUERA"
    return out, s


def descanso_visual(evs, mapa, dur_ours, s):
    """Sugeridos PLANO FUERA por lectura: plano con b-roll que dura < 0,8 s en nuestro tiempo, o ráfaga > 4 rápidos."""
    if not mapa.ok:
        return []
    sug, racha = [], 0
    for e in evs:
        if e["tipo"] != "plano" or e.get("fuera") or e["modo"] not in ("broll", "capa"):
            racha = 0 if e["tipo"] == "plano" and e["modo"] == "persona_sola" else racha
            continue
        d = (mapa.frac(e["t1"]) - mapa.frac(e["t"])) * dur_ours
        e["dur_nuestra"] = d
        if d < 0.8:
            sug.append((e["n"], f"{_f(d)} s en nuestro tiempo: no se llega a leer"))
            continue
        racha = racha + 1 if d <= 2.2 else 0
        if racha > 4:
            sug.append((e["n"], "6ª toma rápida seguida: la ráfaga pasa de 4"))
            racha = 0
    return sug


def tramo_replicado(R, s, pdir=None):
    """TRAMO de la ref que replica la pieza -> (t0, t1, motivo, parcial). Coordinador 03-10: R68-c1 (~68 s) replica
    jj1 0-66,2 s de 333 s; comparar contra la ref ENTERA daba rojo falso («persona sola 60 % contra 85 %»).
    1) `<pieza>/edit/tramo_ref.json` {"t0", "t1"} si existe (declarado) · 2) si la ref TERMINA en una toma larga de la
    persona sin cortes (≥ 20 s y ≥ 30 % de la ref; antes del endcard si lo hay) la ref deja de EDITAR ahí: el tramo
    es hasta el inicio de esa toma y el mapa pasa a LINEAL · 3) si no, la ref entera (mapa por contenido)."""
    if pdir is not None and (Path(pdir) / "edit" / "tramo_ref.json").exists():
        d = json.loads((Path(pdir) / "edit" / "tramo_ref.json").read_text(encoding="utf-8"))
        return float(d["t0"]), float(d["t1"]), "declarado en `edit/tramo_ref.json`", True
    pl = [p for p in s["planos"] if p["_modo"] != "placa"]
    if len(pl) > 1:
        u = pl[-1]
        if u["_modo"] == "persona_sola" and u["t1"] - u["t0"] >= max(20.0, 0.3 * s["dur"]):
            return 0.0, u["t0"], (f"la ref no edita después de {_f(u['t0'])} s (una toma de la persona sin cortes hasta "
                                  f"{_f(u['t1'])} s)"), True
    return 0.0, s["dur"], "la ref entera", False


def resumen_tramo(s, t0, t1):
    """Las métricas de `resumen` medidas SÓLO en [t0, t1] (planos recortados al tramo)."""
    pl = [dict(p, t0=max(p["t0"], t0), t1=min(p["t1"], t1)) for p in s["planos"] if p["t1"] > t0 + 0.05 and p["t0"] < t1 - 0.05]
    largo = t1 - t0
    sola = sum(p["t1"] - p["t0"] for p in pl if p["_modo"] == "persona_sola")
    bs = sorted(p["t1"] - p["t0"] for p in pl if p["_modo"] in ("broll", "capa"))
    return dict(s, planos=pl, dur=largo, pct_sola=sola / largo if largo else 0.0,
                luces=[x for x in s["luces"] if t0 <= x["t"] <= t1], trans=[x for x in s["trans"] if t0 <= x["t"] <= t1],
                carteles=[o for o in s["carteles"] if t0 <= o["t0"] < t1], largo_med=bs[len(bs) // 2] if bs else 0.0,
                broll_hasta=max((p["t1"] for p in pl if p["_modo"] in ("broll", "capa")), default=0.0))


def faltan_planos(T, pieza):
    """Planos de la referencia SIN material (RETRO 02-10 E3: R68-ad1 fue a FINAL CLAUDE con el hook «provisorio»).
    -> [str]; [] = completo. Manda `<pieza>/edit/faltan_planos.json` si existe (lista de str o de {plano, motivo};
    `[]` = completo, apaga el conteo). Si no, el conteo de la ficha: b-roll del spec (`c<n>-…`) contra archivos."""
    tdir = tdir_de(T)
    pdir = tdir / pieza
    dec = pdir / "edit" / "faltan_planos.json"
    if dec.exists():
        d = json.loads(dec.read_text(encoding="utf-8")) or []
        return [x if isinstance(x, str) else f"{x.get('plano')} — {x.get('motivo', '')}" for x in d]
    if not winner_de(T, pieza):
        return []
    n = int(re.sub(r"\D", "", pieza) or 0)
    sp = next(iter(sorted((EDIC / "guiones" / tdir.name).glob("_bloques-*.json"))), None) if (EDIC / "guiones" / tdir.name).exists() else None
    if not sp or not pdir.exists():
        return [] if sp is None else [f"no existe la carpeta {pdir}"]
    sj = json.loads(sp.read_text(encoding="utf-8"))
    todos = list(sj.get("broll", []))
    for bf in sj.get("broll_files", []):
        if (sp.parent / bf).exists():
            todos += json.loads((sp.parent / bf).read_text(encoding="utf-8"))
    esperados = len([b for b in todos if b.get("id", "").startswith(f"c{n}-") or f"c{n} " in b.get("para", "")])
    media = {".mp4", ".mov", ".jpg", ".jpeg", ".png"}
    bdir = next((d for d in (pdir / "b-roll", pdir / "broll") if d.exists()), None)
    nb = sum(1 for f in bdir.iterdir() if f.suffix.lower() in media) if bdir else 0
    nr = sum(1 for f in pdir.iterdir() if f.is_file() and f.suffix.lower() in media)
    if esperados and nb < esperados and nr < esperados:
        return [f"el spec espera {esperados} b-roll de la ref y hay {nb} en b-roll/ ({nr} en la raíz) — faltan {esperados - nb}"]
    return []


# ------------------------------------------------------------------ texto
def mapa_lineas(T, ref, pieza):
    R = cargar(T, ref)
    if not R:
        return [f"— sin verdad ni análisis de `{ref}`"], None
    bl, _, md = guion_pieza(T, pieza) if pieza else ([], None, "")
    mapa = Mapa(R["words"], bl)
    fuera = plano_fuera(md, R["tdir"], ref) if md else []
    evs, s = eventos(R, mapa, fuera)
    ls = [f"# MAPA {tdir_de(T).name} {pieza or ''} ← {ref} · fuente: {R['fuente']}", ""]
    for e in evs:
        eq = (f" → «{e['palabra']}» de «{mapa.oo[e['j']]['texto'][:90]}» [{e['como']}]" if mapa.ok else "")
        marca = f" ✗ {e['fuera']}" if e.get("fuera") else (f" ⚠ ADAPTAR: {e['adaptar']}" if e.get("adaptar") else "")
        ls.append(f"- {_f(e['t'])} s · {e['que']}{eq}{marca}")
    return ls, (R, mapa, evs, s, fuera, bl)


def seccion_ficha(T, pieza, ref, tope=45):
    """Líneas de la sección «ESTRUCTURA DE LA REFERENCIA» de la ficha (≤ tope)."""
    full, ctx = mapa_lineas(T, ref, pieza)
    if ctx is None:
        return ["## ESTRUCTURA DE LA REFERENCIA", f"- {full[0]} → correr `analizar_referencias.py` antes de lanzar", ""], full
    R, mapa, evs, s, fuera, bl = ctx
    tn = tdir_de(T).name
    ws = R["words"]
    voz_ref = (ws[-1]["end"] - ws[0]["start"]) if ws else s["dur"]
    dur_o, como_o = dur_vo_nuestra(R["tdir"], pieza, mapa.oo) if mapa.ok else (None, "")
    L = [f"## ESTRUCTURA DE LA REFERENCIA ({ref}) — manda sobre las reglas de la casa para planos, cortes y textos",
         f"- Fuente: {R['fuente']}" + (f" · auditado hasta {_f(s['auditado'])} s" if s["auditado"] else "")]
    if dur_o:
        r = dur_o / max(voz_ref, 1)
        L.append(f"- Duración: ref {_f(s['dur'])} s (voz {_f(voz_ref)} s) · nuestro VO ≈ {_f(dur_o)} s ({como_o}) → ×{r:.2f}"
                 + (" → **DESCANSO VISUAL** (ráfagas ≤3-4 clips ≤2,2 s + planos de 2,5-4 s que dejan leer)" if r < 0.8 else ""))
    L.append(f"- Estructura: persona sola **{round(s['pct_sola'] * 100)} %** · b-roll/capas hasta {_f(s['broll_hasta'])} s"
             + (f" ({round(s['broll_hasta'] / s['dur'] * 100)} % del video; después persona sola)" if s["hay_aroll"] and s["broll_hasta"] < 0.9 * s["dur"] else "")
             + f" · largo típico de b-roll {_f(s['largo_med'])} s")
    # tramos
    tramos = []
    for p in s["planos"]:
        k = "persona_sola" if p["_modo"] == "persona_sola" else ("placa" if p["_modo"] == "placa" else "broll")
        if tramos and tramos[-1]["k"] == k:
            tramos[-1]["t1"] = p["t1"]
            tramos[-1]["ps"].append(p)
        else:
            tramos.append({"k": k, "t0": p["t0"], "t1": p["t1"], "ps": [p]})
    L.append(f"- Tramos ({len(tramos)}; «voz ref» → nuestra frase equivalente):")
    for tr in tramos[:9]:
        comp = {}
        for p in tr["ps"]:
            c = (p.get("composicion") or "full").split("_")[0]
            comp[c] = comp.get(c, 0) + 1
        dicho = " ".join(w["text"] for w in ws if tr["t0"] <= w["start"] < tr["t1"])
        eq = ""
        if mapa.ok:
            j = mapa.oracion_de(mapa.frac(tr["t0"]))
            eq = f" → «{' '.join(mapa.oo[j]['pal'][:9])}…»"
        rot = {"persona_sola": "PERSONA SOLA", "placa": "ENDCARD", "broll": "B-ROLL"}[tr["k"]]
        L.append(f"  - {_f(tr['t0'])}-{_f(tr['t1'])} {rot}" + (f" ({len(tr['ps'])} planos: " + ", ".join(f"{k}×{v}" for k, v in comp.items()) + ")" if tr["k"] == "broll" else "")
                 + f" · «{' '.join(dicho.split()[:8])}…»{eq}")
    if len(tramos) > 9:
        L.append(f"  - … {len(tramos) - 9} tramos más (mapa completo)")
    # transiciones y aperturas
    if not s["luces"] and not s["trans"]:
        L.append("- Transiciones: **0** → todos los cortes SECOS → `fx --every 0 --solo-apertura` (la apertura no se quita); cada unión de tomas tapada con b-roll full")
    else:
        eqs = {round(e["t"], 2): e.get("palabra") for e in evs if e["tipo"] == "transicion"}
        L.append(f"- Transiciones: {len(s['trans'])} → " + " · ".join(
            f"{_f(x['t'])} s {x.get('tipo')}" + (f" (nuestra «{eqs[round(x['t'], 2)]}»)" if eqs.get(round(x["t"], 2)) else "")
            for x in s["trans"][:8]) + " → sólo ahí (`fx --every 1 --solo-apertura --cuts <t de esas palabras>`; `--every 0` = NINGUNA luz aunque haya --cuts); el resto SECO")
    aps = [(n, p) for n, p in enumerate(s["planos"], 1) if apertura_tipo(p.get("apertura")) not in (None, "seco")]
    if aps:
        L.append("- Aperturas (del plano que entra, no transición): " + " · ".join(f"P{n:02d} {_f(p['t0'])} s {apertura_tipo(p['apertura'])}" for n, p in aps[:6]))
    # carteles y textos
    if s["carteles"]:
        for o in s["carteles"][:4]:
            extra = " ".join(f"{k}={v}" for k, v in o.items() if k not in ("t0", "t1", "texto", "caja", "tipo"))
            L.append(f"- CARTEL {_f(o['t0'])}-{_f(o['t1'])} s · {o.get('tipo')} · {lt._pct(o.get('caja')) or 'pos ?'} {extra} · ref: «{o['texto']}» → el TEXTO es el del cliente, el ESTILO el de la ref")
    else:
        L.append("- Carteles en la ref: **ninguno** → sólo el TEXTO HOOK del cliente si el guión lo trae (estilo lo más parecido a la ref)")
    if s["texto_insert"]:
        L.append("- Texto de insert (va DENTRO del insert): " + " · ".join(f"P{n:02d} «{ti['texto']}» {_f(ti['t0'])}-{_f(ti['t1'])}" for n, ti in s["texto_insert"][:5]))
    st = s["sub"]
    if st.get("y_centro") is not None:
        ypx, mv = mv_de(st["y_centro"])
        L.append(f"- Subtítulo: {st.get('estilo')} ({'MAYÚS' if st.get('mayusculas') else 'minúsc'}{', karaoke' if st.get('karaoke') else ''}) · y_centro {str(round(st['y_centro'], 2)).replace('.', ',')}"
                 f" {'FIJA' if st.get('altura_fija') else 'variable'} → {estilo_motor(st)} · `mv` ≈ {mv} (y {ypx} px) · sin tapar cabeza/cuello (≥30 px)")
    else:
        L.append(f"- Subtítulo: {estilo_motor(st)}")
    for p in s["placas"][:1]:
        tis = " · ".join(f"«{ti['texto']}»" for ti in p.get("texto_insert") or [])
        L.append(f"- ENDCARD {_f(p['t0'])}-{_f(p['t1'])} s · {p.get('medio')} · {(p.get('desc') or '')[:150]}" + (f" · textos {tis}" if tis else "")
                 + " → la PLACA de la ref con la oferta del cliente (`endcard_referencia.py`)")
    # mapa compacto
    if mapa.ok:
        sug = descanso_visual(evs, mapa, dur_o or 0, s) if dur_o and dur_o / max(voz_ref, 1) < 0.8 else []
        if fuera or sug:
            L.append(f"- PLANO FUERA: {len({f[2] for f in fuera})} declarados en el guión (cruzados por tiempo)"
                     + (" · sugeridos además (descanso visual): " + " · ".join(f"P{n:02d} ({m})" for n, m in sug[:6]) if sug else ""))
        cab = "- Mapa ref → NUESTRO guión (mismo orden; [contenido|frase|≈pos]; ✗ = fuera; ⚠ = ADAPTAR):"
        grupos = []
        for e in evs:
            if e["tipo"] == "transicion":
                continue
            if grupos and grupos[-1]["j"] == e["j"]:
                grupos[-1]["es"].append(e)
            else:
                grupos.append({"j": e["j"], "es": [e]})
        resto = tope - len(L) - 4
        L.append(cab)
        for g in grupos[:max(resto, 3)]:
            partes = []
            for e in g["es"]:
                if e["tipo"] == "plano":
                    tag = "✗" if e.get("fuera") else ("⚠" if e.get("adaptar") else "")
                    c, med, ap = ficha_plano(s["planos"][e["n"] - 1])
                    partes.append(f"{tag}P{e['n']:02d} {c.split(' caja')[0].replace(' costura', ' c')}·{med[0]}{ap.replace(' · apertura ', '·')} {(e['desc'] or '')[:28]}")
                else:
                    partes.append(f"{e['tipo'].upper()} «{e['desc'][:40]}»")
            como = {"por contenido": "contenido", "por frase": "frase", "≈ posición": "≈pos"}[g["es"][0]["como"]]
            L.append(f"  - «{mapa.oo[g['j']]['texto'][:60]}…» [{como}] ← " + " | ".join(partes)[:260])
        if len(grupos) > max(resto, 3):
            L.append(f"  - … {len(grupos) - max(resto, 3)} grupos más")
    else:
        L.append("- Mapa a nuestro guión: — falta la transcripción de la ref o el guión de la pieza")
    L.append(f"- Mapa completo: `python scripts/verificar/estructura_referencia.py {tn} {ref} --pieza {pieza}` · gate al cerrar: "
             f"`python scripts/verificar/edicion_vs_referencia.py <entregable> {tn} {ref}` (diferencias a propósito → `{pieza}/edit/diferencias_declaradas.json`)")
    return L[:tope] + [""], full


def main():
    a = sys.argv[1:]
    pieza = None
    if "--pieza" in a:
        i = a.index("--pieza")
        pieza = a[i + 1]
        del a[i:i + 2]
    if len(a) < 2:
        print(__doc__)
        return 2
    sys.stdout.reconfigure(encoding="utf-8")
    ls, _ = mapa_lineas(a[0], a[1], pieza)
    print("\n".join(ls))
    return 0


if __name__ == "__main__":
    sys.exit(main())
