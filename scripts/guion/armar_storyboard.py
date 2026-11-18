# -*- coding: utf-8 -*-
"""armar_storyboard.py — el `storyboard.json` de una pieza VO SOBRE B-ROLL, derivado en LOCAL (sin modelo).

    python scripts/guion/armar_storyboard.py <TANDA> <pieza> [--seco] [--out X] [--forzar]

Nació el 04-10: en R68 escribir configs a mano costó ~30 M tokens (storyboard/_edicion/job/compose). Esto arma
lo mecánico y deja al coordinador sólo el criterio (banco, punch-in, 2º `in`).
  · `audio`  = el VO de la pieza (.mp3/.wav/.m4a que no sea música). Si hay varios (VO-C2.mp3, VO-C2p.wav,
               VO-C2b.wav…) gana el del `storyboard.json` existente; si no, el más NUEVO, y lo dice.
  · `guion`  = {md, n} de `_edicion.json` (pieza o `_default`).
  · `music`  = la de `_edicion.json` de la pieza o, si no, `_referencias/_musica.json` `piezas` (misma precedencia
               que `editar.py`: la de la pieza manda).
  · `beats`  = un beat por clip del PLAN, en su orden: `guiones/<T>/_raw/c<n>-planos.md` (`### ▸ Clip NN · …`
               con su frase «…», medio VIDEO/IMAGEN/BANCO, «ref a-b s» y «≈X s»). Clip → archivo de la pieza por
               las palabras del nombre de Flow contra título + prompts (ES→EN), uno a uno. BANCO sin archivo →
               `FALTA-BANCO-NN` + el comando de búsqueda (no se elige a ciegas).
  · `t`      = la VO dice la frase del clip: frase → guión (orden) → transcripción de la VO (`edit/transcripts/
               <vo>.json`, Whisper con tiempos) → `max(fin de la palabra anterior, inicio − 0,10 s)` (la regla
               medida en los storyboards a mano de R68 ad2/ad3/ad4: −0,10 s, sin morder la anterior).
               Clips SIN frase propia o con la MISMA frase que el anterior (ráfagas) reparten el tramo de esa
               frase según «≈X s» del plan o, si no, el largo del plano en la referencia; el corte se pega a una
               palabra.
  · ≤ 4 s:   tramo > 3 s → ⚠ (build_av frena: 2º `in` del mismo clip o un clip del banco); > 4 s → ⛔ «agregar
               clip del banco» (Leandro 04-10). El último (endcard) queda exento con `max_plano` propio.
  · NOMBRE = ID (`scripts/flow/`): un archivo que se llama EXACTAMENTE `c<N>-<NN>` (o `c<N>-<NN>__vK`) se asigna directo a ese
               clip del plan, antes del heurístico por nombre de Flow (los viejos siguen por el heurístico, igual que antes).
Sin plan: los archivos por NOMBRE, uno por oración del guión, y lo dice.
`--seco` no escribe: imprime el storyboard derivado y, si ya hay `storyboard.json`, el DIFF (clips, orden, Δt).
Sin `--seco` escribe `<pieza>/storyboard.json` (o `--out`); si ya existe, sólo con `--forzar` (backup al lado).
Si falta la transcripción de la VO: `python scripts/audio/transcribir_vo.py <pieza> <vo>` (no la corre solo).
"""
import argparse
import difflib
import json
import re
import shutil
import sys
import time
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.path.insert(0, str(EDIC / "scripts"))
sys.path.append(str(EDIC / "scripts" / "flow"))   # flow_ids: nombre de archivo = id del plano
sys.path.append(str(EDIC / "scripts" / "comun"))
import tope_broll as TB  # noqa: E402

AUDIO = {".mp3", ".wav", ".m4a"}
VIDEO = {".mp4", ".mov", ".webm"}
IMAGEN = {".jpg", ".jpeg", ".png", ".webp"}
LEAD = 0.10        # el corte va 0,10 s antes de la palabra (mediana medida en R68 ad2/ad3/ad4)
TOPE_PLANO = 3.0   # build_av MAX_PLANO por default
TOPE_DURO = 3.0    # ningún b-roll > 3,0 s salvo endcard (Leandro 07-10; antes 4 s del 04-10) — scripts/comun/tope_broll.py

NUM = {"cero": "0", "un": "1", "uno": "1", "una": "1", "dos": "2", "tres": "3", "cuatro": "4", "cinco": "5",
       "seis": "6", "siete": "7", "ocho": "8", "nueve": "9", "diez": "10", "once": "11", "doce": "12",
       "quince": "15", "veinte": "20", "treinta": "30", "cuarenta": "40", "cincuenta": "50", "sesenta": "60"}
# ES → EN para cruzar el título/prompt en castellano con el nombre que pone Flow (en inglés)
ES2EN = {
    "hombre": "man", "mujer": "woman", "medico": "doctor", "doctor": "doctor", "paciente": "patient", "anciano": "old",
    "joven": "young", "persona": "person", "raton": "mice", "ratones": "mice", "cientificos": "scientist",
    "frasco": "bottle", "gotero": "dropper", "gotas": "drops", "gota": "drop", "pastilla": "pill", "pastillas": "pill",
    "capsula": "pill", "oido": "ear", "oreja": "ear", "oidos": "ear", "cerebro": "brain", "nervio": "nerve",
    "cabeza": "head", "cuello": "neck", "ojos": "eyes", "ojo": "eye", "mano": "hand", "manos": "hands", "dedo": "finger",
    "dedos": "finger", "pulgar": "thumb", "lengua": "tongue", "boca": "mouth", "sienes": "temples", "nariz": "nose",
    "gimnasio": "gym", "camion": "truck", "cabina": "truck", "cocina": "kitchen", "living": "living", "sala": "room",
    "oficina": "office", "avion": "airplane", "bandeja": "tray", "mesa": "table", "escritorio": "desk",
    "computadora": "computer", "compu": "computer", "laptop": "laptop", "notebook": "laptop", "celular": "phone",
    "pantalla": "screen", "teclado": "keyboard", "comentarios": "comments", "foro": "forum", "guitarra": "guitar",
    "audifono": "hearing", "audifonos": "hearing", "espejo": "mirror", "selfie": "selfie", "placa": "placa",
    "rojo": "red", "roja": "red", "azul": "blue", "verde": "green", "naranja": "orange", "dorado": "golden",
    "dorada": "golden", "rosa": "pink", "blanco": "white", "negro": "black", "brillo": "glowing", "brilla": "glowing",
    "iluminado": "glowing", "iluminada": "glowing", "sonrie": "smiling", "sonriente": "smiling", "sonriendo": "smiling",
    "cansado": "tired", "cansada": "tired", "parado": "standing", "pie": "standing", "sentado": "sitting",
    "acostado": "lying", "sostiene": "holding", "levanta": "lifting", "sube": "raising", "gira": "rotates",
    "girando": "rotates", "rota": "rotates", "lee": "reading", "leyendo": "reading", "tipea": "types", "tocando": "touching",
    "toca": "touches", "aprieta": "presses", "trago": "swallowing", "traga": "swallowing", "agua": "water",
    "liquido": "liquid", "vierte": "pours", "tetera": "teapot", "luz": "light", "sol": "daylight", "dia": "day",
    "guante": "gloved", "guantes": "gloved", "mandibula": "jaw", "silueta": "silhouette", "esfera": "sphere",
    "descargas": "electric", "electricas": "electric", "remolino": "swirl", "obrero": "worker", "trabajador": "worker",
    "camino": "pathway", "recorrido": "pathway", "ondas": "waves", "onda": "wave", "tubo": "tube", "disuelve": "dissolves",
    "holografico": "holographic", "vuela": "glides", "flota": "floating", "botella": "bottle", "producto": "bottle",
    "pellizca": "pinching", "tabique": "bridge", "aparta": "away", "mira": "looking", "explica": "explaining",
    "explicando": "explaining", "pixar": "pixar", "anuncio": "anuncio", "publicitario": "publicitario",
}
STOP = set("the and with of in on at to a an his her its from into slowly while then for by over under near is are "
           "de la el los las un una y con en sin del al que se su sus por para lo le muy mas "
           # genéricas de los prompts (R68-ad2: `ugc_2026…mp4` se pegaba a cualquier «ugc, iphone shot»)
           "ugc iphone shot static camera dialogue nanobanana veo pro primer plano medio mira camara boca cerrada "
           "texto argentino argentina anos years old".split())


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def _raiz(w):
    for suf in ("ing", "es", "ed", "s"):
        if len(w) > 4 and w.endswith(suf):
            w = w[: -len(suf)]
            break
    return w[:5]


def _sin_tildes(s):
    s = unicodedata.normalize("NFD", (s or "").lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def toks_habla(s):
    """Palabras de lo DICHO, normalizadas (números en dígitos: «siete» = «7», «5.000» = «5000»)."""
    out = []
    for w in re.findall(r"[a-zñ0-9][a-zñ0-9.,]*", _sin_tildes(s)):
        w = w.strip(".,")
        w = w.replace(".", "") if re.fullmatch(r"\d+(\.\d{3})+", w) else w
        w = re.sub(r"[.,]", "", w)
        if w:
            out.append(NUM.get(w, w))
    return out


def stems(s, traducir=True):
    out = set()
    for w in re.findall(r"[a-zñ]+", _sin_tildes(s)):
        if len(w) < 3 or w in STOP:
            continue
        out.add(_raiz(w))
        if traducir and w in ES2EN:
            out.add(_raiz(ES2EN[w]))
    return out


def _f(x):
    return f"{x:.2f}"


# ------------------------------------------------------------------ fuentes
def leer_json(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8")) if Path(p).exists() else {}
    except Exception as ex:  # noqa: BLE001
        print(f"!! {p} no se pudo leer ({ex})")
        return {}


def tanda_dir(T):
    p = Path(T)
    return p if p.is_absolute() and p.exists() else _dlx(T)


def plan_de(T, n):
    """`guiones/<T>/_raw/c<n>-planos.md` -> [clip] o None."""
    md = EDIC / "guiones" / Path(T).name / "_raw" / f"c{n}-planos.md"
    if not md.exists():
        return None, md
    clips, cur = [], None
    for ln in md.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^### ▸ Clip \*\*([^\s·*]+)\s*·\s*(.*?)\*\*\s*—\s*(.*)$", ln)
        if m:
            resto = m.group(3)
            p0 = resto.split(" — **", 1)[0]
            fr = re.search(r"«(.*)»", p0)
            med = re.search(r"\*\*(VIDEO|IMAGEN[^*]*|BANCO)\*\*", resto)
            ref = re.search(r"ref ([\d,]+)\s*-\s*([\d,]+) s", resto)
            ap = re.search(r"≈\s*([\d,]+) s", resto)
            etq = re.search(r"`\[([^\]]+)\]`", p0)
            cur = {"num": m.group(1), "titulo": m.group(2).strip(), "frase": fr.group(1).strip() if fr else None,
                   "medio": (med.group(1).split()[0] if med else "VIDEO"), "etq": etq.group(1) if etq else "",
                   "ref": (float(ref.group(1).replace(",", ".")), float(ref.group(2).replace(",", "."))) if ref else None,
                   "aprox": float(ap.group(1).replace(",", ".")) if ap else None, "cuerpo": "", "linea": ln}
            clips.append(cur)
        elif cur is not None and not ln.startswith("### "):
            cur["cuerpo"] += " " + ln
    return clips, md


def vo_de(pdir, sb_viejo):
    """-> (Path del VO, aviso)."""
    if sb_viejo.get("audio") and (pdir / sb_viejo["audio"]).exists():
        return pdir / sb_viejo["audio"], f"el del storyboard existente (`{sb_viejo['audio']}`)"
    cand = [p for p in pdir.iterdir() if p.is_file() and p.suffix.lower() in AUDIO
            and not re.match(r"(music|musica)", p.name.lower())] if pdir.exists() else []
    if not cand:
        return None, "no hay VO (.mp3/.wav/.m4a) en la pieza: si es a-roll, el storyboard no aplica (va `job.json`)"
    cand.sort(key=lambda p: p.stat().st_mtime)
    av = "único" if len(cand) == 1 else (f"⚠ {len(cand)} audios ({' · '.join(c.name for c in cand)}): elijo el más NUEVO; "
                                         "los `t` quedan en el tiempo de ESE audio")
    return cand[-1], av


def palabras_vo(pdir, vo):
    tr = pdir / "edit" / "transcripts" / f"{vo.stem}.json"
    if not tr.exists():
        return None, tr
    j = leer_json(tr)
    return [w for w in j.get("words", []) if w.get("type", "word") == "word"], tr


def media_de(pdir):
    out = []
    for d in (pdir, pdir / "b-roll", pdir / "broll"):
        if d.exists():
            out += [f for f in d.iterdir() if f.is_file() and f.suffix.lower() in VIDEO | IMAGEN
                    and not f.name.startswith(("_", "MUESTRA"))]
    return sorted(out, key=lambda f: f.name.lower())


# ------------------------------------------------------------------ clip -> archivo
def _stems_archivo(f):
    base = re.sub(r"_\d{8,}.*$", "", f.stem)          # «…_20261003232257» (sello de Flow)
    return stems(base.replace("_", " "), traducir=False)


ENDCARD = re.compile(r"endcard|placa", re.I)
UMBRAL = 0.34


def _sello(f):
    m = re.search(r"_(\d{12,14})", f.stem)
    return m.group(1) if m else f.name


def puntajes(clips, archivos):
    """Matriz clip × archivo: fracción de las palabras del NOMBRE del archivo que dice el clip (título + prompts)."""
    orden = {f: k / max(len(archivos) - 1, 1) for k, f in enumerate(sorted(archivos, key=_sello))}
    M = []
    for i, c in enumerate(clips):
        cs = stems(c["titulo"] + " " + c["cuerpo"])
        if ENDCARD.search(c["titulo"]):
            cs |= {"placa", "anunc", "publi", "endca", "anima"}   # Flow titula «Animate_lightly…» / «Placa_publicitaria…»
        fila = []
        for f in archivos:
            fs = _stems_archivo(f)
            es_img = f.suffix.lower() in IMAGEN
            if c["medio"] == "VIDEO" and es_img:   # un VIDEO no se arma con su foto de apertura
                fila.append(-1.0)
                continue
            s = len(fs & cs) / len(fs) if fs else 0.0   # nombre genérico (`ugc_2026…`): sólo por orden
            if c["medio"] == "IMAGEN":
                s += 0.25 if es_img else -0.05
            if c["medio"] == "BANCO":
                s -= 0.2                                      # el banco vive afuera: sólo si el nombre lo dice claro
            s += 0.1 * (1 - abs(orden[f] - i / max(len(clips) - 1, 1)))   # Flow genera casi en el orden del plan
            fila.append(s)
        M.append(fila)
    return M


def asignar_archivos(clips, archivos, ids=None):
    """NOMBRE = ID primero (06-10, `scripts/flow/`): un archivo que se llama EXACTAMENTE `<id>` o `<id>__vK`
    (id = `flow_ids.id_faceless(n, num)`, `ids[i]` por clip) va directo a su plano, antes del heurístico. El resto
    (nombres de Flow: `Man_rubs_ear_…_2026….mp4`) sigue por `_asignar_heuristico`, SOLO entre lo que queda
    (si ningún archivo se llama como un id, es exactamente lo de siempre). -> {idx_clip: Path}, sobrantes, por_orden."""
    fijos = {}
    if ids:
        import flow_ids
        usados = set()
        for i, id_ in enumerate(ids):
            hits = [f for f in flow_ids.buscar_por_id(archivos, id_) if f not in usados] if id_ else []
            if hits:
                fijos[i] = hits[0]
                usados.add(hits[0])
    if not fijos:
        return _asignar_heuristico(clips, archivos)
    idx = [i for i in range(len(clips)) if i not in fijos]
    resto = [f for f in archivos if f not in fijos.values()]
    asign_r, sobran, por_orden_r = _asignar_heuristico([clips[i] for i in idx], resto)
    asign = dict(fijos)
    asign.update({idx[j]: f for j, f in asign_r.items()})
    return asign, sobran, [idx[j] for j in por_orden_r]


def _asignar_heuristico(clips, archivos):
    """Uno a uno, ÓPTIMO sobre toda la pieza (no clip por clip: con empates el greedy cruzaba camión↔living en
    R68-ad2). Lo que no llega al umbral y queda suelto se reparte por ORDEN (sello de Flow ↔ orden del plan) entre
    los clips no-BANCO sin archivo (nombres genéricos: `ugc_2026….mp4`). -> {idx_clip: Path}, sobrantes, por_orden."""
    if not clips or not archivos:
        return {}, list(archivos), []
    M = puntajes(clips, archivos)
    try:
        from scipy.optimize import linear_sum_assignment
        import numpy as np
        filas, cols = linear_sum_assignment(-np.array(M))
        pares = list(zip(filas.tolist(), cols.tolist()))
    except Exception:  # noqa: BLE001 — sin scipy: greedy
        pares, usados_i, usados_j = [], set(), set()
        for s, i, j in sorted(((M[i][j], i, j) for i in range(len(clips)) for j in range(len(archivos))), reverse=True):
            if i not in usados_i and j not in usados_j:
                pares.append((i, j))
                usados_i.add(i)
                usados_j.add(j)
    asign = {i: archivos[j] for i, j in pares if M[i][j] >= UMBRAL}
    sueltos = sorted((f for f in archivos if f not in asign.values()), key=_sello)
    libres = [i for i in range(len(clips)) if i not in asign and clips[i]["medio"] != "BANCO"]
    por_orden = []
    if libres and len(libres) == len(sueltos):          # sólo si cuadran: si no, se listan y decide el coordinador
        for i, f in zip(libres, sueltos):
            if M[i][archivos.index(f)] >= 0:
                asign[i] = f
                por_orden.append(i)
    return asign, [f for f in archivos if f not in asign.values()], por_orden


# ------------------------------------------------------------------ tiempos
def alinear(g, w):
    """g, w: listas de tokens -> lista g_idx -> w_idx (interpolado donde no hay match)."""
    sm = difflib.SequenceMatcher(None, g, w, autojunk=False)
    m = {}
    for a, b, k in sm.get_matching_blocks():
        for d in range(k):
            m[a + d] = b + d
    out, conocidos = [], sorted(m)
    for i in range(len(g)):
        if i in m:
            out.append(m[i])
            continue
        izq = max((k for k in conocidos if k < i), default=None)
        der = min((k for k in conocidos if k > i), default=None)
        if izq is None and der is None:
            out.append(round(i * len(w) / max(len(g), 1)))
        elif izq is None:
            out.append(max(0, m[der] - (der - i)))
        elif der is None:
            out.append(min(len(w) - 1, m[izq] + (i - izq)))
        else:
            out.append(round(m[izq] + (m[der] - m[izq]) * (i - izq) / (der - izq)))
    return [min(max(x, 0), len(w) - 1) for x in out]


def ubicar(frase, G, desde):
    """Índice en G donde empieza la frase (≥ desde)."""
    P = toks_habla(frase)[:6]
    if not P:
        return None
    mejor, arg = 0.0, None
    for s in range(desde, len(G)):
        r = difflib.SequenceMatcher(None, P, G[s:s + len(P)], autojunk=False).ratio()
        if r > mejor + 0.05:
            mejor, arg = r, s
        if r == 1.0:
            break
    return arg if mejor >= 0.5 else None


def t_corte(W, k):
    st = W[k]["start"]
    prev = W[k - 1]["end"] if k > 0 else 0.0
    return 0.0 if k == 0 else max(prev, st - LEAD)


def guion_tokens(T, P, clips):
    try:
        import estructura_referencia as er
        bl, _, _ = er.guion_pieza(T, P)
    except Exception:  # noqa: BLE001
        bl = []
    texto = " ".join(t for _, t in bl) if bl else " ".join(c["frase"] or "" for c in clips or [])
    return toks_habla(texto), ("guión de la pieza" if bl else "frases del plan")


def tiempos(clips, W, G):
    """-> [t por clip], avisos."""
    avisos = []
    wt = [toks_habla(w["text"]) for w in W]
    wflat, widx = [], []
    for k, ts in enumerate(wt):
        for x in ts:
            wflat.append(x)
            widx.append(k)
    g2w = alinear(G, wflat) if G and wflat else []
    # grupos: clip con frase propia (distinta de la anterior) abre grupo; sin frase o repetida, se suma
    grupos, prev = [], None
    for i, c in enumerate(clips):
        fr = " ".join(toks_habla(c["frase"] or ""))
        if not grupos or (fr and fr != prev):
            grupos.append({"ids": [i], "frase": c["frase"]})
        else:
            grupos[-1]["ids"].append(i)
        prev = fr or prev
    cursor = 0
    for gr in grupos:
        s = ubicar(gr["frase"], G, cursor) if gr["frase"] else None
        if s is None:
            gr["k"] = None
            if gr["frase"]:
                avisos.append(f"⚠ clip {clips[gr['ids'][0]]['num']}: no encontré «{gr['frase'][:50]}» en el guión → por posición")
            continue
        cursor = s + 1
        gr["k"] = widx[g2w[s]] if g2w else 0
    # grupos sin ubicar: interpolar entre vecinos
    ks = [g["k"] for g in grupos]
    for j, g in enumerate(grupos):
        if g["k"] is None:
            a = next((ks[x] for x in range(j - 1, -1, -1) if ks[x] is not None), 0)
            b = next((ks[x] for x in range(j + 1, len(ks)) if ks[x] is not None), len(W) - 1)
            g["k"] = ks[j] = min(len(W) - 1, a + 1) if a < b else a
    ts = [None] * len(clips)
    fin_vo = W[-1]["end"]
    for j, g in enumerate(grupos):
        t0 = t_corte(W, g["k"]) if j else 0.0
        t1 = t_corte(W, grupos[j + 1]["k"]) if j + 1 < len(grupos) else fin_vo
        ids = g["ids"]
        ts[ids[0]] = t0
        if len(ids) > 1:
            pesos = [clips[i]["aprox"] or ((clips[i]["ref"][1] - clips[i]["ref"][0]) if clips[i]["ref"] else 1.0) for i in ids]
            acc = t0
            for i, p in zip(ids[1:], pesos[:-1]):
                acc += (t1 - t0) * p / sum(pesos)
                # pegar a la palabra más cercana dentro del tramo
                cand = [k for k in range(len(W)) if t0 + 0.3 < W[k]["start"] < t1 - 0.3]
                k = min(cand, key=lambda k: abs(W[k]["start"] - acc)) if cand else None
                ts[i] = t_corte(W, k) if k is not None else acc
    # monotonía
    for i in range(1, len(ts)):
        if ts[i] <= ts[i - 1] + 0.2:
            avisos.append(f"⚠ clip {clips[i]['num']}: cae encima del anterior ({_f(ts[i])} s) → +0,5 s; revisar")
            ts[i] = ts[i - 1] + 0.5
    return ts, avisos


# ------------------------------------------------------------------ armado
def armar(T, P, quiet=False):
    tdir = tanda_dir(T)
    pdir = tdir / P
    n = int(re.sub(r"\D", "", P) or 0)
    ecfg = leer_json(tdir / "_edicion.json")
    ep, ed = ecfg.get(P, {}) or {}, ecfg.get("_default", {}) or {}
    sbp = pdir / "storyboard.json"
    viejo = leer_json(sbp) if sbp.exists() else {}
    log = []
    vo, av = vo_de(pdir, viejo)
    if not vo:
        return None, [f"⛔ {av}"], viejo
    log.append(f"- VO: `{vo.name}` ({av})")
    W, tr = palabras_vo(pdir, vo)
    if not W:
        return None, log + [f"⛔ falta la transcripción `{tr}` → `python scripts/audio/transcribir_vo.py {pdir} {vo.name}`"], viejo
    gmd = ep.get("guion") or ed.get("guion")
    # 16-11: "music": "" de la pieza = sin música (gana, como en editar.Cfg.get); ref PARCIAL → "" (Leandro, H77)
    from comun import musica_ref_pendiente as MRP
    musica = ep["music"] if "music" in ep else MRP.piezas_musica(leer_json(tdir / "_referencias" / "_musica.json")).get(P)
    clips, md = plan_de(T, n)
    archivos = media_de(pdir)
    beats, avisos = [], []
    if clips:
        log.append(f"- Plan: `{md.relative_to(EDIC)}` ({len(clips)} clips)")
        import flow_ids
        asign, sobran, por_orden = asignar_archivos(
            clips, archivos, ids=[flow_ids.id_faceless(n, c["num"]) for c in clips])   # `c1-03.mp4` va directo a su plano
        for i in por_orden:
            avisos.append(f"⚠ clip {clips[i]['num']} ← `{asign[i].name[:45]}` POR ORDEN (el nombre no dice nada): confirmar")
        G, fuente_g = guion_tokens(T, P, clips)
        ts, av2 = tiempos(clips, W, G)
        avisos += av2
        for i, c in enumerate(clips):
            f = asign.get(i)
            clip = (f.relative_to(pdir).as_posix() if f else f"FALTA-{c['medio']}-{c['num']}")
            b = {"t": round(ts[i], 3), "clip": clip, "in": 0.0,
                 "_b": f"{c['num']} {c['titulo'][:60]}" + (f" («{c['frase'][:60]}»)" if c["frase"] else "")}
            beats.append(b)
            if not f:
                if c["medio"] == "BANCO":
                    avisos.append(f"⚠ clip {c['num']} BANCO sin archivo → buscar por CONTENIDO: `python scripts/banco/buscar_broll.py "
                                  f"\"<{c['titulo'][:50]} en inglés>\"` (sin usar, ledger) y poner la ruta en el beat")
                else:
                    avisos.append(f"⛔ clip {c['num']} ({c['medio']}) «{c['titulo'][:50]}»: NO hay archivo en la pieza → avisar a Leandro")
        if sobran:
            avisos.append(f"⚠ {len(sobran)} archivo(s) sin clip del plan: " + " · ".join(f.name[:45] for f in sobran))
        log.append(f"- Frases ubicadas en: {fuente_g} → transcripción `{tr.name}` ({len(W)} palabras, {_f(W[-1]['end'])} s)")
    else:
        log.append(f"- ⚠ sin plan (`{md.relative_to(EDIC) if md else '—'}` no existe): archivos por NOMBRE, uno por oración")
        G, _ = guion_tokens(T, P, None)
        oraciones = [k for k in range(len(W)) if k == 0 or re.search(r"[.?!…]$", W[k - 1]["text"])]
        for i, f in enumerate([f for f in archivos]):
            k = oraciones[min(len(oraciones) - 1, i * len(oraciones) // max(len(archivos), 1))]
            beats.append({"t": round(t_corte(W, k), 3), "clip": f.relative_to(pdir).as_posix(), "in": 0.0, "_b": f.stem[:50]})
        beats.sort(key=lambda b: b["t"])
    # largos
    fin = W[-1]["end"] + 0.3
    for i, b in enumerate(beats):
        t1 = beats[i + 1]["t"] if i + 1 < len(beats) else fin
        d = t1 - b["t"]
        ult = i == len(beats) - 1
        if ult and d > TOPE_PLANO:
            b["max_plano"] = round(d + 0.3, 1)
            if d > 4.5:
                c = clips[-1] if clips else None
                rd = f" (en la ref dura {_f(c['ref'][1] - c['ref'][0])} s)" if c and c.get("ref") else ""
                avisos.append(f"⚠ el último plano (endcard) sostiene {_f(d)} s{rd}: ¿adelantar el plano anterior o sumar uno "
                              "del banco antes? (R68-ad2: el endcard entró en «60 días» y N6 del banco cubrió «15 a la mañana»)")
            continue
        if TB.es_caminando(b.get("clip", "")) and d > TB.TOPE_CAMINANDO_S + 0.04:
            avisos.append(f"⛔ beat {i} ({b['_b'][:30]}): {_f(d)} s > 2 s con un clip de PERSONA CAMINANDO → AGREGAR otro clip "
                          "(Leandro 08-10: «muy monótono»; comun/tope_broll.py)")
        elif d > TOPE_DURO + 0.04:
            avisos.append(f"⛔ beat {i} ({b['_b'][:30]}): {_f(d)} s > 3 s → AGREGAR clip del banco (regla 07-10; ref con menos texto → más planos)")
        elif d > TOPE_PLANO:
            avisos.append(f"⚠ beat {i} ({b['_b'][:30]}): {_f(d)} s > 3 s → build_av frena: 2º `in` del mismo clip (zoom) o clip del banco")
    sb = {"_comentario": f"Armado por scripts/guion/armar_storyboard.py {time.strftime('%d-%m %H:%M')} — revisar los ⚠ del informe.",
          "audio": vo.name, "language": "es", "fps": 30, "w": 1080, "h": 1920}
    if gmd:
        sb["guion"] = {"md": gmd, "n": ep.get("n", n)}
    if musica:
        sb["music"] = musica
    sb["beats"] = beats
    return sb, log + avisos, viejo


def diff(sb, viejo):
    """-> líneas de comparación contra el storyboard existente."""
    nb = lambda c: Path(str(c)).name  # noqa: E731
    vb = viejo.get("beats", [])
    out = [f"== DIFF contra el storyboard existente ({len(vb)} beats) — derivado {len(sb['beats'])} beats"]
    for k in ("audio", "music"):
        if sb.get(k) != viejo.get(k):
            out.append(f"- {k}: derivado `{sb.get(k)}` · existente `{viejo.get(k)}`")
    if sb.get("guion") != {k: v for k, v in (viejo.get("guion") or {}).items()}:
        out.append(f"- guion: derivado {sb.get('guion')} · existente {viejo.get('guion')}")
    vnames = [nb(b["clip"]) for b in vb]
    comunes = [b for b in sb["beats"] if nb(b["clip"]) in vnames]
    dts = []
    for b in comunes:
        j = vnames.index(nb(b["clip"]))
        dts.append((b["t"] - vb[j]["t"], b, vb[j]))
    orden_d = [nb(b["clip"]) for b in comunes]
    orden_v = list(dict.fromkeys(x for x in vnames if x in orden_d))   # un clip repetido (2º `in`) cuenta una vez
    rep = len([x for x in vnames if x in orden_d]) - len(orden_v)
    if rep:
        out.append(f"- El existente repite {rep} clip(s) con otro `in`/zoom (criterio del coordinador)")
    ok = sum(1 for d, _, _ in dts if abs(d) <= 0.3)
    out.append(f"- Clips por nombre: {len(comunes)} del derivado están en el existente · orden {'IGUAL' if orden_d == orden_v else 'DISTINTO'} · "
               f"Δt ±0,3 s: {ok}/{len(dts)}" + (f" · |Δt| mediana {sorted(abs(d) for d, _, _ in dts)[len(dts) // 2]:.2f} s" if dts else ""))
    solo_d = [nb(b["clip"]) for b in sb["beats"] if nb(b["clip"]) not in vnames]
    solo_v = [x for x in vnames if x not in [nb(b["clip"]) for b in sb["beats"]]]
    if orden_d != orden_v:
        k = next(k for k, (x, y) in enumerate(zip(orden_d, orden_v)) if x != y)
        out.append(f"- Orden: difiere desde el {k + 1}º común — derivado `{orden_d[k][:35]}` · existente `{orden_v[k][:35]}`")
    if solo_d:
        out.append("- Sólo en el derivado: " + " · ".join(x[:40] for x in solo_d))
    if solo_v:
        out.append("- Sólo en el existente: " + " · ".join(x[:40] for x in solo_v))
    for d, b, v in dts:
        if abs(d) > 0.3:
            out.append(f"  - Δt {d:+.2f} s · {nb(b['clip'])[:40]} · derivado {_f(b['t'])} · existente {_f(v['t'])}")
    # por tiempo: cada beat existente contra el corte derivado más cercano
    cerca = [min(abs(b["t"] - x["t"]) for x in sb["beats"]) for b in vb] if sb["beats"] else []
    if cerca:
        out.append(f"- Cortes del existente con un corte derivado a ±0,3 s: {sum(1 for c in cerca if c <= 0.3)}/{len(cerca)}")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--seco", action="store_true")
    ap.add_argument("--out")
    ap.add_argument("--forzar", action="store_true")
    a = ap.parse_args()
    sb, log, viejo = armar(a.tanda, a.pieza)
    print(f"# storyboard {a.tanda} {a.pieza}")
    print("\n".join(log))
    if sb is None:
        return 1
    print("- beats: " + " | ".join(f"{_f(b['t'])} {Path(b['clip']).name[:22]}" for b in sb["beats"]))
    if viejo:
        print("\n".join(diff(sb, viejo)))
    txt = json.dumps(sb, ensure_ascii=False, indent=1)
    if a.seco:
        print("(--seco: no se escribe nada)")
        return 0
    dst = Path(a.out) if a.out else tanda_dir(a.tanda) / a.pieza / "storyboard.json"
    if dst.exists() and not a.forzar:
        print(f"!! {dst} ya existe → no se pisa (usar --out o --forzar)")
        return 1
    if dst.exists():
        shutil.copy2(dst, dst.with_suffix(f".json.bak{time.strftime('%m%d%H%M')}"))
    dst.write_text(txt + "\n", encoding="utf-8")
    print(f"OK -> {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
