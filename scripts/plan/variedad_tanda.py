# -*- coding: utf-8 -*-
"""variedad_tanda.py — GATE DE VARIEDAD de una renovada (N1, 24-10). Piezas DIFERENTES entre sí.

    python scripts/plan/variedad_tanda.py <T> [--aviso] [--plan ARCHIVO] [--contra <T0>] [--json]
    python scripts/plan/variedad_tanda.py <T> --despues [--dir <carpeta con _edicion.json y adN/edit/job.json>]

ANTES de lanzar editores: lee `Downloads/<T>/_PLAN-EDICION.md` (o el `_PLAN-EDICION-V<n>.md` más nuevo), UNA fila por
video, y lo valida EN COLUMNA: formato de arranque (una vez por renovada), apertura (§26: la misma en 3+ = ROJO), acento,
tamaño GRANDE/CHICO mezclados, letra del sub, animación validada contra el MODO (2 renglones / 1 renglón / palabra por
encuadre; FOUNDER sin karaoke ni k-bold), el «cómo» de los recursos especiales. ROJO = no se lanza.
DESPUÉS de editar (`--despues`): `_edicion.json` + `adN/edit/job.json` contra el plan (en H61-V1 el plan no llegó al job).

- RÉPLICAS: fuera del gate (§29, manda el plano a plano de la referencia) -> «NO APLICA».
- Contra la renovada anterior sólo si COMPARTEN CUERPO (§30): `--contra <T0>` y el plan dice `Cuerpo: …` en las dos.
- `--aviso`: la 1.ª tanda (24-10) corre en modo AVISO: los ROJO se imprimen pero el código de salida es 0.
- Lo que fija el guion o el material se declara en el plan: `VARIEDAD DECLARADA: <dimensión> — <motivo>`
  (formato · apertura · acento · tamano · letra · animacion · estilo_sub · cartel · recurso). Las reglas duras de
  modo/FOUNDER/caja NO se declaran.
- FUERA del sorteo (no son variedad): el tono, la familia de b-roll del pitido, el insert del oído.
- DATOS: `scripts/plan/catalogo_plan.json` (animaciones por modo, formatos, recursos, acentos) y
  `scripts/comun/decisiones/variedad.json` (umbrales con fuente y fecha). Una opción nueva = una entrada.
Códigos de salida: 0 verde/avisos/no aplica (o --aviso) · 1 ROJO · 2 no hay plan / tanda.
"""
import argparse
import colorsys
import json
import os
import re
import sys
import unicodedata
from collections import Counter, OrderedDict
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass

EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
CAT = json.loads((Path(__file__).with_name("catalogo_plan.json")).read_text(encoding="utf-8"))
DEC = EDIC / "scripts" / "comun" / "decisiones"
UMBRALES = json.loads((DEC / "variedad.json").read_text(encoding="utf-8"))
DIMS = UMBRALES["dimensiones"]
ROJO, AVISO, DECL, INFO = "ROJO", "AVISO", "DECLARADO", "INFO"


# ------------------------------------------------------------------ utilidades
def norm(s):
    s = unicodedata.normalize("NFD", str(s or "")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", s.replace("-", " ").replace("_", " ")).strip()


def nospace(s):
    return re.sub(r"[^a-z0-9]", "", norm(s))


def _alias_letras():
    out = []
    for k, v in CAT["tipografias"].items():
        for a in v.get("alias", []) + [k]:
            out.append((nospace(a), k))
    return sorted(set(out), key=lambda x: -len(x[0]))


ALIAS_LETRA = _alias_letras()
PESOS = r"\b(thin|light|regular|medium|semibold|semi bold|bold|extrabold|extra bold|black|heavy|italic|cursiva|oblique)\b"


def letra_de(txt):
    """texto de una tipografía -> clave del catálogo (REDHAT, MONTSERRAT…) o None."""
    t = nospace(re.sub(PESOS, " ", norm(txt)))
    if not t:
        return None
    for al, k in ALIAS_LETRA:
        if t == al:
            return k
    for al, k in ALIAS_LETRA:
        if t.startswith(al):
            return k
    return None


def _anim_alias():
    out = []
    for k, v in CAT["animaciones"].items():
        for a in v.get("alias", []) + [k]:
            out.append((norm(a), k))
    return sorted(set(out), key=lambda x: -len(x[0]))


ALIAS_ANIM = _anim_alias()


def animaciones_en(txt):
    """-> lista de animaciones del catálogo nombradas en el texto (la más larga primero; sin repetir un mismo trozo)."""
    t = " " + norm(txt) + " "
    hallo = []
    for al, k in ALIAS_ANIM:
        pat = r"(?<![a-z0-9])" + re.escape(al) + r"(?![a-z0-9])"
        if re.search(pat, t):
            t = re.sub(pat, " ", t)
            if k not in hallo:
                hallo.append(k)
    return hallo


def familia_hex(h):
    """'#FF5FA2' -> 'rosa' (por tono); None si es casi gris/blanco/negro."""
    h = h.lstrip("#")
    if len(h) != 6:
        return None
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hh, ss, vv = colorsys.rgb_to_hsv(r, g, b)
    if ss < 0.28 or vv < 0.25:
        return None
    ang = hh * 360
    for fam, (a, b2) in CAT["acentos"]["familias"].items():
        if a > b2:
            if ang >= a or ang < b2:
                return fam
        elif a <= ang < b2:
            return fam
    return None


def bgr_a_hex(s):
    """'&H00D8FF' (ASS, BGR) -> '#FFD800'."""
    m = re.fullmatch(r"&H([0-9A-Fa-f]{2})?([0-9A-Fa-f]{2})([0-9A-Fa-f]{2})([0-9A-Fa-f]{2})", str(s))
    if not m:
        m = re.fullmatch(r"&H([0-9A-Fa-f]{2})([0-9A-Fa-f]{2})([0-9A-Fa-f]{2})", str(s))
        if not m:
            return None
        bb, gg, rr = m.groups()
    else:
        _, bb, gg, rr = m.groups()
    return f"#{rr}{gg}{bb}".upper()


# ------------------------------------------------------------------ aperturas (datos de otra rama o respaldo)
def cargar_aperturas():
    p = Path(os.environ.get("VARIEDAD_APERTURAS") or (DEC / "aperturas.json"))   # el env sólo para pruebas
    mini = CAT["aperturas_minimas"]
    if p.exists():
        d = json.loads(p.read_text(encoding="utf-8"))
        tipos = list(d.get("tipos", {}))
        return {"tipos": tipos, "alias": d.get("alias", {}), "default": "zoom_out_borroso",
                "propios": set(d.get("arranques_propios", mini["arranques_propios_grupos"])), "fuente": "aperturas.json", "nota": None}
    return {"tipos": mini["tipos"], "alias": mini["alias"], "default": mini["default"],
            "propios": set(mini["arranques_propios_grupos"]), "fuente": "catalogo_plan.json (aperturas_minimas)",
            "nota": "no existe scripts/comun/decisiones/aperturas.json en esta rama: uso la lista mínima del catálogo"}


APERT = cargar_aperturas()


def apertura_tipo(txt):
    toks = re.findall(r"[a-z]+", norm(txt))
    cand = []
    for n in (4, 3, 2, 1):   # lo más largo primero: «zoom out borroso» antes que «zoom out»
        cand += ["-".join(toks[i:i + n]) for i in range(0, max(0, len(toks) - n + 1))]
    for c in cand:
        c2 = c.replace("-", "_")
        if c2 in APERT["tipos"]:
            return c2
        if c in APERT["alias"]:
            return APERT["alias"][c]
        if c2 in APERT["alias"]:
            return APERT["alias"][c2]
    return None


# ------------------------------------------------------------------ resolver tanda / tipo
def resolver(T):
    p = Path(str(T))
    if p.is_dir():
        return p
    for base in (DL, DL / "FOUNDER"):
        if (base / T).is_dir():
            return base / T
    hits = [d for d in DL.glob(f"*/{T}") if d.is_dir()]
    return hits[0] if hits else DL / T


def tipo_de(tdir, texto_plan=""):
    n = tdir.name.upper()
    m = re.search(r"TIPO\s*:\s*(REPLICA|RÉPLICA|FOUNDER|GENERICO|GENÉRICO)", texto_plan, re.I)
    if m:
        return norm(m.group(1)).upper().replace("REPLICA", "REPLICA")
    if re.match(r"^R\d+(-|$)", n) or re.search(r"(^|-)REF(-|$)", n) or "REPLICA" in n:
        return "REPLICA"
    if "FOUNDER" in n or "FOUNDER" in str(tdir.parent).upper():
        return "FOUNDER"
    return "GENERICO"


def archivo_plan(tdir, arg=None):
    if arg:
        return Path(arg)
    base = tdir / "_PLAN-EDICION.md"
    vs = sorted(tdir.glob("_PLAN-EDICION*.md"), key=lambda p: (int((re.search(r"V(\d+)", p.stem) or [0, 0])[1]), p.stat().st_mtime))
    if vs:
        return vs[-1]
    return base


# ------------------------------------------------------------------ leer el plan
def _celdas(linea):
    return [c.strip() for c in linea.strip().strip("|").split("|")]


def _rol(h):
    n = norm(h)
    if n.startswith("video") or n == "pieza":
        return "video"
    if "arranque" in n or n.startswith("receta") or n.startswith("formato"):
        return "arranque"
    if n.startswith("resto"):
        return "resto"
    if n.startswith("sub") or n.startswith("letra"):
        return "sub"
    if "acento" in n or n.startswith("color"):
        return "acento"
    if "cartel" in n:
        return "cartel"
    if n.startswith("apertura"):
        return "apertura"
    if n.startswith("corrige"):
        return "corrige"
    return "otro_" + nospace(n)[:12]


def leer_plan(texto):
    """-> {'filas': [{'id','celdas':{rol:texto}}], 'declaradas': {dim: motivo}, 'cuerpo': str|None, 'apertura_global': (tipo,fuente)|None}"""
    lineas = texto.splitlines()
    filas, i = [], 0
    while i < len(lineas):
        ln = lineas[i]
        if ln.lstrip().startswith("|") and i + 1 < len(lineas) and re.match(r"^\s*\|[\s:\-|]+\|\s*$", lineas[i + 1]):
            cab = _celdas(ln)
            roles = [_rol(h) for h in cab]
            if roles and roles[0] == "video":
                i += 2
                while i < len(lineas) and lineas[i].lstrip().startswith("|"):
                    c = _celdas(lineas[i])
                    m = re.search(r"\b(ad\d+|c\d+|h\d+)\b", c[0].lower()) if c else None
                    if m and len(c) >= 3:
                        celdas = {}
                        for r, v in zip(roles, c):
                            celdas[r] = (celdas.get(r, "") + " " + v).strip()
                        filas.append({"id": m.group(1), "celdas": celdas})
                    i += 1
                continue
        i += 1
    decl = OrderedDict()
    for m in re.finditer(r"VARIEDAD DECLARADA\s*:\s*([^\n—–\-]+?)\s*[—–\-]+\s*([^\n]+)", texto, re.I):
        for dim in re.split(r"[,/+]", m.group(1)):
            d = nospace(dim)
            # el nombre que imprime el gate (formato_arranque, arranque_aroll…) también vale: nospace le saca el «_»
            d = {**{nospace(k): k for k in DIMS}, "formato": "formato_arranque", "arranque": "formato_arranque",
                 "tamano": "tamano", "tamaño": "tamano", "estilosub": "estilo_sub"}.get(d, d)
            if d:
                decl[d] = m.group(2).strip()
    cuerpo = None
    for ln in lineas:
        if re.search(r"\bcuerpo\b", ln, re.I):
            mm = re.search(r"FOUNDER-CUERPO-[A-Z0-9\-]+", ln)
            if mm:
                cuerpo = re.sub(r"-(sin)?musica$", "", mm.group(0), flags=re.I).upper()
                break
    glob = None
    m = re.search(r"^\W*APERTURA\s*:\s*([^\n]+)", texto, re.I | re.M)
    if m:
        t = apertura_tipo(m.group(1))
        glob = (t, "APERTURA:") if t else None
    if not glob and re.search(r"sin apertura en (los|las) \d|--apertura off|sin apertura en todas", norm(texto)):
        glob = ("sin", "plan: «sin apertura en las N»")
    return {"filas": filas, "declaradas": decl, "cuerpo": cuerpo, "apertura_global": glob}


# ------------------------------------------------------------------ extraer campos de una fila
def clasificar_formato(txt):
    t = norm(txt)
    for fid, d in CAT["formatos_arranque"].items():
        if fid.startswith("_"):
            continue
        if re.search(norm(d["regex"]).replace("\\ ", " "), t):
            return fid
    return None


def titulo_arranque(c):
    m = re.search(r"\*\*(.+?)\*\*", c)
    return m.group(1) if m else c[:140]


def parse_sub(cel):
    seg = [s.strip() for s in re.split(r"·", cel)]
    out = {"letra": None, "letra_txt": seg[0] if seg else "", "modo": None, "anim": None, "anims": [], "tamano": None, "raw": cel}
    out["letra"] = letra_de(seg[0]) if seg else None
    n = norm(cel)
    m = re.search(r"(\d)\s*rengl", n)
    if m:
        out["modo"] = {"1": "1r", "2": "2r"}.get(m.group(1))
    if re.search(r"palabras? por encuadre|palabra a la vez|una palabra|1 palabra", n):
        out["modo"] = "palabra"
    resto = " · ".join(seg[1:]) if len(seg) > 1 else cel
    resto = re.sub(r"(?i)palabra(s)? por encuadre|\d\s*rengl\w*|\bpalabra a la vez\b", " ", resto)   # el MODO no es la animación
    an = animaciones_en(resto)
    out["anims"] = an
    out["anim"] = an[0] if an else None
    t = re.search(r"\b(grande|chico)\b", n)
    out["tamano"] = t.group(1).upper() if t else None
    return out


def parse_acento(cel):
    n = norm(cel)
    pal = CAT["acentos"]["palabras"]
    fams = []
    for m in re.finditer(r"#[0-9a-fA-F]{6}|\b(" + "|".join(pal) + r")\b", cel if cel else "", re.I):
        tok = m.group(0)
        f = familia_hex(tok) if tok.startswith("#") else pal.get(norm(tok))
        if f and f not in fams:
            fams.append(f)
    sin = bool(re.search(r"\bsin (color de )?acento|todo blanco|ningun acento|\bsin color\b", n))
    return {"familias": [] if sin and not fams else fams, "sin": sin and not fams, "domina": bool(re.search(r"domina|principal|dominante", n)), "raw": cel}


def parse_cartel(cel):
    n = norm(cel)
    if not n or re.search(r"\bsin cartel|^sin\b|nunca", n):
        return {"estilo": None, "caja": False, "color": None}
    for k, v in CAT["carteles"].items():
        if k != "SIN" and re.search(r"\b" + norm(k) + r"\b", n):
            col = {"ROJA": "rojo", "AMARILLA": "amarillo", "ALERTA": "amarillo", "VERDE": "verde", "LAVANDA": "violeta"}.get(k)
            return {"estilo": k, "caja": bool(v.get("caja")), "color": col}
    return {"estilo": "OTRO", "caja": False, "color": None}


def recursos_en(celdas):
    """-> {recurso_id: momento}. Una negación inmediata («sin desenfoque») no cuenta."""
    out = {}
    for rid, d in CAT["recursos_especiales"].items():
        if rid.startswith("_"):
            continue
        rx = re.compile(norm(d["regex"]).replace("\\ ", " "))
        for rol, txt in celdas.items():
            if rol in ("sub", "acento", "corrige", "video"):
                continue
            t = norm(txt)
            for m in rx.finditer(t):
                if re.search(r"\bsin\s+(el\s+|los\s+|la\s+)?(\w+\s+){0,1}$", t[max(0, m.start() - 22):m.start()]):
                    continue
                mom = "arranque" if rol == "arranque" else "resto"
                if rid not in out or mom == "arranque":
                    out[rid] = mom
                break
    return out


def pieza_del_plan(fila, tipo, glob):
    c = fila["celdas"]
    arr = c.get("arranque", "")
    tit = titulo_arranque(arr)
    fid = clasificar_formato(tit) or clasificar_formato(arr[:200])
    grupo, propio, base = (None, False, None)
    if fid:
        grupo = CAT["formatos_arranque"][fid]["grupo"]
        propio = bool(CAT["formatos_arranque"][fid]["propio"]) and grupo in APERT["propios"] | {"inserts"}
        base = CAT["formatos_arranque"][fid].get("base")
    else:
        fid = "otro:" + nospace(tit)[:24]
    sub = parse_sub(c["sub"]) if c.get("sub") else parse_sub("")
    ac = parse_acento(c.get("acento", ""))
    ca = parse_cartel(c.get("cartel", ""))
    # apertura
    ap, fuente = None, None
    if c.get("apertura"):
        ap, fuente = apertura_tipo(c["apertura"]), "columna"
        if ap is None:   # una apertura propia que el catálogo no tiene (p. ej. «onda dorada»): cuenta como única
            ap = "otra:" + nospace(c["apertura"])[:20]
    if propio:
        ap, fuente = "sin", "formato propio"
    elif ap is None and glob and glob[0]:
        ap, fuente = glob[0], "declarada: " + glob[1]
    elif ap is None:
        ap, fuente = APERT["default"], "IMPLÍCITA (el motor aplica su default)"
    return {"id": fila["id"], "formato": fid, "grupo": grupo, "propio": propio, "base": base, "sub": sub, "acento": ac, "cartel": ca,
            "recursos": recursos_en(c), "apertura": ap, "apertura_fuente": fuente, "letra": sub["letra"], "modo": sub["modo"],
            "anim": sub["anim"], "tamano": sub["tamano"], "origen": "plan", "tipo": tipo,
            "formato_grueso": False}


# ------------------------------------------------------------------ chequeos
class Hallazgos:
    def __init__(self, declaradas):
        self.l = []
        self.decl = declaradas

    def add(self, nivel, dim, msg, declarable=True):
        motivo = self.decl.get(dim) if declarable else None
        if motivo and nivel in (ROJO, AVISO):
            self.l.append({"nivel": DECL, "dim": dim, "msg": f"{msg}  [VARIEDAD DECLARADA: {motivo}]", "era": nivel})
        else:
            extra = "" if (declarable or nivel == INFO) else "  (regla dura: no se declara)"
            self.l.append({"nivel": nivel, "dim": dim, "msg": msg + extra})

    def nivel(self):
        if any(h["nivel"] == ROJO for h in self.l):
            return ROJO
        if any(h["nivel"] == AVISO for h in self.l):
            return AVISO
        return "VERDE"


def _ids(ps):
    return ", ".join(p["id"] for p in ps)


def chequear(piezas, tipo, declaradas, despues=False):
    H = Hallazgos(declaradas)
    N = len(piezas)
    minp = UMBRALES["min_piezas"]
    founder = tipo == "FOUNDER"
    etq = "real" if despues else "plan"

    # --- reglas duras por pieza (no declarables)
    sin_anim, sin_modo = [], []
    for p in piezas:
        a = p["anim"]
        d = CAT["animaciones"].get(a) if a else None
        if len(p["sub"].get("anims", [])) > 1:
            H.add(ROJO, "animacion", f"{p['id']}: más de una animación de sub nombrada ({', '.join(p['sub']['anims'])}): UNA por video", False)
        if a and d:
            if founder and not d["founder"]:
                H.add(ROJO, "animacion", f"{p['id']}: {a} (karaoke/k-bold) en FOUNDER", False)
            if p["modo"] and p["modo"] not in d["modos"]:
                lista = sorted(k for k, v in CAT["animaciones"].items() if p["modo"] in v["modos"] and (v["founder"] or not founder))
                H.add(ROJO, "animacion", f"{p['id']}: {a} no vale en modo «{p['modo']}» (lista cerrada: {', '.join(lista)})", False)
        elif not a:
            sin_anim.append(p["id"])
        if not p["modo"] and not despues:
            sin_modo.append(p["id"])
        if p["modo"] == "palabra" and p["tamano"] == "CHICO":
            H.add(ROJO, "tamano", f"{p['id']}: palabra por encuadre en CHICO (va SÓLO GRANDE)", False)
        if p["letra"] == "SERIF" and p["tamano"] == "CHICO":
            H.add(ROJO, "tamano", f"{p['id']}: Instrument Serif en CHICO (va SÓLO GRANDE)", False)
        ac = p["acento"]["familias"]
        if len(ac) > 2:
            H.add(ROJO, "acento", f"{p['id']}: {len(ac)} colores de acento ({', '.join(ac)}); máximo 2 si uno domina", False)
        elif len(ac) == 2 and not p["acento"].get("domina") and not despues:
            H.add(AVISO, "acento", f"{p['id']}: 2 acentos ({', '.join(ac)}) sin decir cuál domina (anotarlo en la paleta)")
        col = p["cartel"].get("color")
        if col and ac and col not in ac:
            H.add(AVISO, "acento", f"{p['id']}: el cartel {p['cartel']['estilo']} es {col} y el acento es {', '.join(ac)}: el cartel entra en la cuenta de acentos (acoplarlos)")
        if p["sub"].get("letra_txt") and not p["letra"] and not despues:
            H.add(AVISO, "letra", f"{p['id']}: tipografía «{p['sub']['letra_txt']}» no está en el catálogo (agregar una entrada)")
        if p["formato"].startswith("otro:") and not despues:
            H.add(AVISO, "formato_arranque", f"{p['id']}: formato de arranque no catalogado («{p['formato'][5:]}»); agregarlo al catálogo para que cuente")

    if sin_anim:
        H.add(AVISO, "animacion", f"sin animación de sub identificable ({etq}) en {', '.join(sin_anim)}")
    if sin_modo:
        H.add(AVISO, "animacion", f"el modo del sub (1 renglón / 2 renglones / palabra por encuadre) no está en la celda de {', '.join(sin_modo)}: no se puede validar la animación contra el modo")
    if N < minp:
        H.add(INFO, "tanda", f"{N} pieza(s) < {minp}: no se miden las dimensiones de reparto entre piezas", False)
        return H

    # --- formato de arranque
    t = DIMS["formato_arranque"]
    cnt = Counter(p["formato"] for p in piezas if not p.get("formato_grueso") and not p["formato"].startswith("otro:"))
    for fid, k in cnt.items():
        if k >= t["rojo_desde"]:
            H.add(ROJO, "formato_arranque", f"formato de arranque «{fid}» en {k} de {N} piezas ({_ids([p for p in piezas if p['formato'] == fid])}): UNA vez por renovada")
    # 24-10 noche (Leandro, H61-V2 «HICISTE TODO A-ROLL»): el FORMATO de BASE es el diferenciador; zoom, cifra, desenfoque,
    # inserts, íconos, cartel y textos van ENCIMA del a-roll → cuentan como a-roll. Como mucho UNA pieza arranca en a-roll.
    t = DIMS.get("arranque_aroll")
    if t:
        ar = [p for p in piezas if p.get("base") == "aroll" and not p.get("formato_grueso")]
        if len(ar) >= t["rojo_desde"]:
            H.add(ROJO, "arranque_aroll", f"{len(ar)} de {N} piezas arrancan en A-ROLL con un recurso encima ({_ids(ar)}: "
                  f"{', '.join(p['formato'] for p in ar)}): el FORMATO visual es el diferenciador, como mucho 1 en a-roll "
                  f"(split · PIP esquina · PIP centro · croma · b-roll full/ráfaga)")
    if despues:
        gr = [p["id"] for p in piezas if p.get("formato_grueso")]
        if gr:
            H.add(INFO, "formato_arranque", f"{', '.join(gr)}: formato real sólo a-roll liso en lo medido en disco (no distinguible: inserts/b-roll viven en job); no cuenta", False)

    # --- apertura (§26)
    t = DIMS["apertura"]
    cap = Counter(p["apertura"] for p in piezas if p["apertura"] != "sin" and not p.get("propio") or (despues and p["apertura"] != "sin"))
    for ap, k in cap.items():
        if k >= t["rojo_desde"]:
            ps = [p for p in piezas if p["apertura"] == ap and (despues or not p.get("propio"))]
            imp = [p["id"] for p in ps if "IMPL" in str(p.get("apertura_fuente"))]
            nota = f" — NO declarada en el plan: el motor aplica su default en {len(imp)} ({_ids([p for p in ps if p['id'] in imp])}); agregá la columna APERTURA o `VARIEDAD DECLARADA: apertura — <motivo>`" if imp else ""
            H.add(ROJO, "apertura", f"apertura «{ap}» en {k} de {N} piezas ({_ids(ps)}): la misma en 3+ es ROJO (§26){nota}")
    if all(p["apertura"] == "sin" for p in piezas):
        H.add(INFO, "apertura", "ninguna pieza lleva apertura (sin zoom ni whoosh)", False)
    if APERT["nota"] and not despues:
        H.add(INFO, "apertura", APERT["nota"], False)

    # --- acento
    t = DIMS["acento"]
    prin = Counter(p["acento"]["familias"][0] for p in piezas if p["acento"]["familias"])
    for fam, k in prin.items():
        if k >= t["rojo_desde"]:
            H.add(ROJO, "acento", f"el acento «{fam}» es el principal en {k} de {N} piezas: distinto por pieza ('sin acento' vale)")
        elif k >= t["aviso_desde"]:
            H.add(AVISO, "acento", f"el acento «{fam}» es el principal en {k} de {N} piezas ({_ids([p for p in piezas if p['acento']['familias'][:1] == [fam]])})")

    # --- tamaño
    t = DIMS["tamano"]
    ct = Counter(p["tamano"] for p in piezas if p["tamano"] in CAT["tamanos"])
    nt = sum(ct.values())
    if nt < N:
        H.add(AVISO, "tamano", f"{N - nt} pieza(s) sin tamaño GRANDE/CHICO clasificable: {_ids([p for p in piezas if p['tamano'] not in CAT['tamanos']])}")
    if nt >= minp:
        falta = [s for s in CAT["tamanos"] if ct[s] == 0]
        if falta and t["rojo_si_falta_un_tamano"]:
            H.add(ROJO, "tamano", f"los {nt} subs son {max(ct, key=ct.get)}: GRANDE y CHICO tienen que ir mezclados")
        else:
            men = min(ct.values()) / nt
            if men < t["aviso_minoria_menor_a"]:
                s = min(ct, key=ct.get)
                H.add(AVISO, "tamano", f"sólo {ct[s]} de {nt} en {s}: poca mezcla GRANDE/CHICO")

    # --- letra
    t = DIMS["letra"]
    cl = Counter(p["letra"] for p in piezas if p["letra"])
    for lt, k in cl.items():
        if k >= t["aviso_desde"]:
            H.add(AVISO, "letra", f"la letra del sub {lt} se repite en {k} de {N} piezas")

    # --- animación (reparto)
    ca = Counter(p["anim"] for p in piezas if p["anim"])
    if sum(ca.values()) >= minp:
        if len(ca) == 1 and DIMS["animacion"]["rojo_si_una_sola"]:
            H.add(ROJO, "animacion", f"la misma animación de sub ({next(iter(ca))}) en las {sum(ca.values())} piezas")
        elif len(ca) == 2 and sum(ca.values()) >= 5 and DIMS["animacion"]["aviso_si_dos_en_5_o_mas"]:
            H.add(AVISO, "animacion", f"sólo 2 animaciones distintas en {sum(ca.values())} piezas ({', '.join(ca)})")

    # --- estilo del sub = letra x animación x tamaño
    trip = {}
    for p in piezas:
        if p["letra"] and p["anim"] and p["tamano"]:
            trip.setdefault((p["letra"], p["anim"], p["tamano"]), []).append(p["id"])
    for k, ids in trip.items():
        if len(ids) >= DIMS["estilo_sub"]["rojo_desde"]:
            H.add(ROJO, "estilo_sub", f"mismo estilo de sub (letra {k[0]} · {k[1]} · {k[2]}) en {', '.join(ids)}")

    # --- cartel (el SIN puede repetirse)
    cc = Counter(p["cartel"]["estilo"] for p in piezas if p["cartel"]["estilo"])
    for st, k in cc.items():
        if k >= DIMS["cartel"]["aviso_desde"]:
            H.add(AVISO, "cartel", f"el cartel «{st}» se repite en {k} de {N} piezas (el cartel SIN puede repetirse)")

    # --- recursos especiales: el «cómo»
    t = DIMS["recurso"]
    usos = {}
    for p in piezas:
        for rid, mom in p["recursos"].items():
            usos.setdefault(rid, []).append((p["id"], mom))
    for rid, us in usos.items():
        nom = CAT["recursos_especiales"][rid]["nombre"]
        moms = Counter(m for _, m in us)
        for mom, k in moms.items():
            if k >= t["rojo_si_mismo_como"]:
                H.add(ROJO, "recurso", f"{nom}: el mismo «cómo» (momento {mom}) en {', '.join(i for i, m in us if m == mom)}; cada repetición va de OTRA manera (otro momento y motivo)")
        if len(us) >= t["aviso_desde_usos"]:
            H.add(AVISO, "recurso", f"{nom} en {len(us)} de {N} piezas: de vez en cuando, no muletilla")
        if len(us) == N:
            H.add(ROJO, "recurso", f"{nom} en TODAS las piezas")
    return H


# ------------------------------------------------------------------ contra la renovada anterior (§30)
def contra_anterior(piezas, cuerpo, otro_dir, declaradas):
    H = Hallazgos(declaradas)
    pf = archivo_plan(otro_dir)
    if not pf.exists():
        H.add(INFO, "contra", f"{otro_dir.name}: sin _PLAN-EDICION.md, no se compara", False)
        return H
    pl = leer_plan(pf.read_text(encoding="utf-8"))
    if not cuerpo or not pl["cuerpo"] or cuerpo != pl["cuerpo"]:
        H.add(INFO, "contra", f"no comparten cuerpo declarado ({cuerpo or '—'} vs {pl['cuerpo'] or '—'}): no se compara contra {otro_dir.name} (§30)", False)
        return H
    ant = {}
    for f in pl["filas"]:
        q = pieza_del_plan(f, "FOUNDER", pl["apertura_global"])
        ant.setdefault(q["formato"], []).append(f"{otro_dir.name} {q['id']}")
    for p in piezas:
        if p["formato"] in ant and not p["formato"].startswith("otro:"):
            H.add(AVISO, "contra_anterior", f"{p['id']}: el arranque «{p['formato']}» ya lo usó {', '.join(ant[p['formato']])} (mismo cuerpo {cuerpo})")
    return H


# ------------------------------------------------------------------ lo REAL del disco (--despues)
def _fs_esperado(letra, tam):
    """fs ASS esperado de GRANDE/CHICO con ESA tipografía (texto_estandar.fs_sub); None si no se puede."""
    try:
        sys.path.insert(0, str(EDIC / "scripts" / "comun"))
        import texto_estandar as te  # noqa: PLC0415
        d = CAT["tipografias"].get(letra or "MONTSERRAT", {})
        ruta = d.get("texto")
        if not ruta:
            return None
        pth = EDIC / ruta
        if pth.is_dir():
            c = sorted(pth.glob("*ExtraBold*.ttf")) or sorted(pth.glob("*.ttf"))
            if not c:
                return None
            pth = c[0]
        return te.fs_sub(tam, str(pth))
    except Exception:  # noqa: BLE001
        return None


def clasificar_tamano(job, ed, letra):
    tam = str(job.get("sub_tamano", "")).lower()
    if tam in ("grande", "chico"):
        return tam.upper(), "job.sub_tamano"
    sub = job.get("sub")
    if isinstance(sub, (int, float)):
        g, c = _fs_esperado(letra, "grande"), _fs_esperado(letra, "chico")
        if g and c:
            return ("GRANDE" if abs(sub - g) <= abs(sub - c) else "CHICO"), f"job.sub={sub} (grande {g} / chico {c} con {letra})"
        return ("CHICO" if sub < 117 else "GRANDE"), f"job.sub={sub} (umbral 117, ESTIMADO)"
    return "GRANDE", "sin sub_tamano ni sub en el job: el motor usa GRANDE (134)"


def anim_real(job):
    est = str(job.get("estilo", "")).lower()
    se = job.get("sub_entrada") if isinstance(job.get("sub_entrada"), dict) else {}
    if job.get("karaoke_caja") or est in ("4", "5"):
        return "KBOLD-ROJO"
    if job.get("karaoke") is True or est in ("1", "2", "3"):
        return "KARAOKE-LIMON"
    if job.get("revela_seco"):
        return "REVELA-SECO"
    if job.get("revela"):
        return "REVELA"
    if est in ("palabra", "single", "1palabra"):
        t = se.get("tipo")
        return "POP" if t == "pop" else "SUBE" if t == "sube" else "SECO"
    return "ESTANDAR"


def real_de_pieza(tdir, pid, ed, tipo):
    ep = ed.get(pid, {}) if isinstance(ed.get(pid), dict) else {}
    jp = tdir / pid / "edit" / "job.json"
    job = json.loads(jp.read_text(encoding="utf-8")) if jp.exists() else {}
    notas = []
    if not job:
        notas.append("sin edit/job.json")
    fam_txt = job.get("font") or ep.get("font") or ""
    letra = letra_de(fam_txt) if fam_txt else None
    if not letra:
        letra = letra_de(job.get("estilo", "")) or ("MONTSERRAT" if not fam_txt else None)
    an = anim_real(job) if job else (anim_real(ep) if ep else None)
    tam, tam_fuente = clasificar_tamano(job, ep, letra)
    # acentos reales: colores con tono en cartel/eventuales y en palabras_estilo
    hexes = []
    for c in ep.get("cartel", []) if isinstance(ep.get("cartel"), list) else []:
        hexes += re.findall(r"#[0-9a-fA-F]{6}", c.get("opts", "") if isinstance(c, dict) else "")
    for w in job.get("palabras_estilo") or []:
        col = w.get("color") if isinstance(w, dict) else None
        if col:
            hexes.append(col if col.startswith("#") else (bgr_a_hex(col) or ""))
    fams = []
    for h in hexes:
        f = familia_hex(h) if h else None
        if f and f not in fams:
            fams.append(f)
    # apertura real (flags de fx)
    fx = str(ep.get("fx") or (ed.get("_default", {}) or {}).get("fx") or "")
    m = re.search(r"--apertura\s+(\S+)", fx)
    ap = (apertura_tipo(m.group(1)) or m.group(1)) if m else APERT["default"]
    if m and ap == "corte_seco" and "--no-audio" in fx:
        ap = "sin"
    if "--sin-whoosh" in fx and m and apertura_tipo(m.group(1)) == "corte_seco":
        ap = "sin"
    # 17-11 (XC consolidación, fix 5): la clave `apertura` / `arranque_formato` de la pieza (o `_default`) MANDA — editar.py suma sus
    # flags DESPUÉS del fx (argparse: gana el último --apertura). Antes sólo se leía el fx y «enfoque» salía como el default.
    _d = ed.get("_default", {}) if isinstance(ed.get("_default"), dict) else {}
    _av, _af = ep.get("apertura", _d.get("apertura")), ep.get("arranque_formato", _d.get("arranque_formato"))
    if _av or _af:
        if str(EDIC / "scripts") not in sys.path:
            sys.path.insert(0, str(EDIC / "scripts"))
        from comun import apertura_fx as _apf
        try:
            _t, _ = _apf.tipo_de(_av, _af)
            ap = _t or ap
        except ValueError as e:
            notas.append(f"apertura: {e}")
    # formato grueso
    fmt, grueso = "aroll", True
    sp = tdir / pid / "edit" / "split.json"
    cartel = ep.get("cartel") if isinstance(ep.get("cartel"), list) else []
    try:
        s = json.loads(sp.read_text(encoding="utf-8")) if sp.exists() else {}
        pl = s.get("planos") or []
        if pl and float(pl[0].get("t0", 1)) == 0.0:
            if pl[0].get("modo") == "split":
                fmt, grueso = "split", False
            elif pl[0].get("modo") == "full":
                n_full = sum(1 for q in pl if q.get("modo") == "full" and float(q.get("t0", 9)) < 3.0)
                fmt, grueso = ("rafaga_broll" if n_full >= 2 else "broll_full"), False
    except Exception:  # noqa: BLE001
        pass
    if fmt == "aroll":
        # sólo el cartel FIJO a t=0 es definitivo; un eventual puede ir sobre croma/inserts que viven en otras capas
        for c in cartel:
            if not isinstance(c, dict):
                continue
            mm = re.search(r"--desde ([\d.]+)", c.get("opts", ""))
            d0 = float(mm.group(1)) if mm else 0.0
            if d0 <= 0.1 and not c.get("eventual"):
                fmt, grueso = "aroll_cartel", False
                break
    # cartel/eventuales
    caja_ev = []
    nube_ent = []
    for c in cartel:
        if not isinstance(c, dict):
            continue
        o = c.get("opts", "")
        est = (re.search(r"--estilo (\S+)", o) or [0, ""])[1]
        if c.get("eventual") and est in {v["estilo"] for v in CAT["carteles"].values() if v.get("caja")}:
            caja_ev.append(f"{pid} «{str(c.get('texto'))[:18]}» estilo {est}")
        ent = (re.search(r"--entrada (\S+)", o) or [0, ""])[1]
        if "--sombra nube" in o and ent and ent != "corte":
            nube_ent.append(f"{pid} «{str(c.get('texto'))[:18]}» entrada {ent}")
    p = {"id": pid, "formato": fmt, "grupo": fmt, "propio": False, "sub": {"anims": [an] if an else [], "letra_txt": fam_txt, "raw": ""},
         "acento": {"familias": fams[:], "sin": not fams, "domina": True, "raw": ""}, "cartel": {"estilo": None, "caja": False, "color": None},
         "recursos": {}, "apertura": ap, "apertura_fuente": "fx del _edicion.json: " + (fx or "—"), "letra": letra,
         "modo": "palabra" if str(job.get("estilo", "")).lower() == "palabra" else None, "anim": an, "tamano": tam,
         "tamano_fuente": tam_fuente, "origen": "real", "tipo": tipo, "formato_grueso": grueso, "notas": notas,
         "caja_ev": caja_ev, "nube_ent": nube_ent, "ed_sub": ep.get("sub"), "ed_anim": anim_real(ep) if ep else None,
         "job_tiene": bool(job), "job_sub": job.get("sub")}
    return p


def comparar_plan_real(plan_ps, real_ps, declaradas):
    H = Hallazgos(declaradas)
    R = {p["id"]: p for p in real_ps}
    for p in plan_ps:
        r = R.get(p["id"])
        if not r:
            H.add(ROJO, "plan_vs_job", f"{p['id']}: está en el plan y no tiene pieza en disco", False)
            continue
        if not r["job_tiene"]:
            H.add(ROJO, "plan_vs_job", f"{p['id']}: sin edit/job.json (no se puede comparar)", False)
            continue
        if p["letra"] and r["letra"] and p["letra"] != r["letra"]:
            H.add(ROJO, "plan_vs_job", f"{p['id']}: el plan dice letra {p['letra']} y el job tiene {r['letra']}", False)
        if p["anim"] and r["anim"] and p["anim"] != r["anim"]:
            H.add(ROJO, "plan_vs_job", f"{p['id']}: el plan dice {p['anim']} y el job renderiza {r['anim']}" + (f" (el _edicion.json sí traía {r['ed_anim']}: no llegó al job)" if r.get("ed_anim") not in (None, "ESTANDAR", r["anim"]) else ""), False)
        if p["tamano"] and r["tamano"] and p["tamano"] != r["tamano"]:
            H.add(ROJO, "plan_vs_job", f"{p['id']}: el plan dice {p['tamano']} y el job tiene {r['tamano']} ({r['tamano_fuente']})", False)
        if p["acento"]["familias"] and r["acento"]["familias"] and p["acento"]["familias"][0] not in r["acento"]["familias"]:
            H.add(AVISO, "plan_vs_job", f"{p['id']}: el plan dice acento {p['acento']['familias'][0]} y lo medido en cartel/palabras es {', '.join(r['acento']['familias'])}")
        if p["acento"]["sin"] and r["acento"]["familias"]:
            H.add(AVISO, "plan_vs_job", f"{p['id']}: el plan dice SIN acento y en disco hay {', '.join(r['acento']['familias'])}")
        if p["apertura"] != r["apertura"] and not (p["apertura"] == "sin" and r["apertura"] == "sin"):
            lo = "(propio del formato)" if p.get("propio") else ""
            H.add(AVISO if p.get("propio") else ROJO, "plan_vs_job", f"{p['id']}: el plan dice apertura «{p['apertura']}» {lo} y el fx real da «{r['apertura']}»", p.get("propio", False))
        if p["formato"] == "split" and r["formato"] != "split":
            H.add(ROJO, "plan_vs_job", f"{p['id']}: el plan arranca en split y edit/split.json no lo tiene a t=0", False)
        if p["tipo"] == "FOUNDER" and p["propio"] is False:
            pass
    return H


def checks_reales(real_ps):
    """Reglas de texto sobre lo medido en disco (no necesitan plan): eventual con caja · nube + entrada."""
    H = Hallazgos({})
    for r in real_ps:
        for s in r.get("caja_ev", []):
            H.add(ROJO, "caja_eventual", f"texto EVENTUAL con caja ({s}): jamás con caja", False)
    gap = []
    for r in real_ps:
        if not r.get("job_tiene"):
            continue
        if r.get("ed_anim") not in (None, "ESTANDAR") and r["anim"] != r["ed_anim"]:
            gap.append(f"{r['id']}: _edicion.json {r['ed_anim']} -> job {r['anim']}")
        if isinstance(r.get("ed_sub"), (int, float)) and isinstance(r.get("job_sub"), (int, float)) and r["ed_sub"] != r["job_sub"]:
            gap.append(f"{r['id']}: _edicion.json sub {r['ed_sub']} -> job sub {r['job_sub']}")
    if gap:
        H.add(AVISO, "edicion_vs_job", f"{len(gap)} campo(s) de _edicion.json que no llegaron al job (BACKLOG X3): " + "; ".join(gap[:5]), False)
    nube = [s.replace("\n", " ") for r in real_ps for s in r.get("nube_ent", [])]
    if nube:
        H.add(AVISO, "nube_entrada", f"{len(nube)} texto(s) con --sombra nube Y --entrada (la entrada se ignora, texto_pantalla.py:938-939; NUBE no se combina con una entrada): "
              + "; ".join(nube[:4]) + (" …" if len(nube) > 4 else ""), False)
    return H


# ------------------------------------------------------------------ salida
def tabla(piezas):
    cab = ["pieza", "formato", "apertura", "sub: letra · modo · anim · tamaño", "acento"]
    filas = [cab]
    for p in piezas:
        ap = p["apertura"] + ("*" if "IMPL" in str(p.get("apertura_fuente")) else "")
        filas.append([p["id"], p["formato"][:22], ap, f"{p['letra'] or '?'} · {p['modo'] or '?'} · {p['anim'] or '?'} · {p['tamano'] or '?'}",
                      "/".join(p["acento"]["familias"]) or "sin"])
    w = [max(len(str(f[i])) for f in filas) for i in range(len(cab))]
    return "\n".join("  " + "  ".join(str(f[i]).ljust(w[i]) for i in range(len(cab))).rstrip() for f in filas)


def informe(titulo, tipo, piezas, H, aviso=False, extra=None):
    niv = H.nivel()
    L = [f"{titulo} · {tipo} · {len(piezas)} pieza(s)", tabla(piezas)]
    if any("IMPL" in str(p.get("apertura_fuente")) for p in piezas):
        L.append("  (* apertura implícita: el plan no la declara)")
    for h in H.l:
        mark = {ROJO: "ROJO ", AVISO: "aviso", DECL: "decl.", INFO: "info "}[h["nivel"]]
        L.append(f"  [{mark}] {h['dim']}: {h['msg']}")
    n = Counter(h["nivel"] for h in H.l)
    res = f"VARIEDAD {niv}" + (f" ({n[ROJO]} rojo, {n[AVISO]} aviso, {n[DECL]} declarado)" if H.l else "")
    if niv == ROJO and aviso:
        res += " — modo AVISO: no frena (1.ª tanda, 24-10)"
    elif niv == ROJO:
        res += " — NO lanzar editores: corregir el plan"
    L.append(res)
    return "\n".join(L)


def correr(T, plan=None, despues=False, dir_real=None, contra=None, aviso=False, como_json=False):
    tdir = resolver(T)
    base = Path(dir_real) if dir_real else tdir
    if not despues and not tdir.is_dir() and not plan:
        print(f"!! no encuentro la tanda «{T}» ({tdir})")
        return 2, None
    pf = archivo_plan(tdir, plan)
    txt = pf.read_text(encoding="utf-8") if pf.exists() else ""
    tipo = tipo_de(tdir, txt)
    if tipo == "REPLICA":
        msg = f"{tdir.name}: NO APLICA — réplica: manda el plano a plano de la referencia (CHOQUES §29, Leandro 24-10). Sólo se puede variar lo que la ref no fija (letra del sub, acento)."
        print(msg)
        return 0, {"nivel": "NO APLICA", "tipo": tipo, "hallazgos": []}
    plan_d = leer_plan(txt) if txt else {"filas": [], "declaradas": OrderedDict(), "cuerpo": None, "apertura_global": None}
    plan_ps = [pieza_del_plan(f, tipo, plan_d["apertura_global"]) for f in plan_d["filas"]]
    if despues:
        edp = base / "_edicion.json"
        if not edp.exists():
            print(f"!! {edp} no existe")
            return 2, None
        ed = json.loads(edp.read_text(encoding="utf-8"))
        ids = sorted((k for k in ed if re.fullmatch(r"(ad|c)\d+", k)), key=lambda x: int(re.sub(r"\D", "", x)))
        real_ps = [real_de_pieza(base, k, ed, tipo) for k in ids]
        H = chequear(real_ps, tipo, plan_d["declaradas"], despues=True)
        H.l += checks_reales(real_ps).l
        if plan_ps:
            H.l += comparar_plan_real(plan_ps, real_ps, plan_d["declaradas"]).l
        else:
            H.l.append({"nivel": INFO, "dim": "plan_vs_job", "msg": f"sin plan ({pf.name}): sólo se mide lo entregado, no se compara contra el plan"})
        titulo = f"{tdir.name if not dir_real else base.name} — DESPUÉS de editar (job/_edicion.json)" + (f" · plan {pf.name}" if plan_ps else "")
        piezas = real_ps
    else:
        if not plan_ps:
            print(f"!! {pf} no existe o no tiene una tabla con una fila por video (columna «video»). "
                  "Escribilo antes de lanzar editores (reglas/FILOSOFIA-EDICION-RENOVADAS.md § 8).")
            return 2, None
        H = chequear(plan_ps, tipo, plan_d["declaradas"])
        if contra:
            H.l += contra_anterior(plan_ps, plan_d["cuerpo"], resolver(contra), plan_d["declaradas"]).l
        titulo = f"{tdir.name} — ANTES de lanzar editores · {pf.name}"
        piezas = plan_ps
    if como_json:
        print(json.dumps({"tanda": tdir.name, "tipo": tipo, "nivel": H.nivel(), "hallazgos": H.l,
                          "piezas": [{k: v for k, v in p.items() if k not in ("sub",)} for p in piezas]}, ensure_ascii=False, indent=1, default=str))
    else:
        print(informe(titulo, tipo, piezas, H, aviso))
    rc = 1 if (H.nivel() == ROJO and not aviso) else 0
    return rc, {"nivel": H.nivel(), "tipo": tipo, "hallazgos": H.l}


def resumen_para_ficha(T, aviso=True):
    """Para ficha_pieza.py: (nivel, [líneas cortas]) o None si no hay plan / es réplica. Nunca rompe a quien lo llama."""
    try:
        tdir = resolver(T)
        pf = archivo_plan(tdir)
        if not pf.exists():
            return None
        txt = pf.read_text(encoding="utf-8")
        tipo = tipo_de(tdir, txt)
        if tipo == "REPLICA":
            return ("NO APLICA", ["réplica: fuera del gate de variedad (manda el plano a plano de la referencia)"])
        pl = leer_plan(txt)
        ps = [pieza_del_plan(f, tipo, pl["apertura_global"]) for f in pl["filas"]]
        if not ps:
            return None
        H = chequear(ps, tipo, pl["declaradas"])
        L = [f"[{h['nivel']}] {h['dim']}: {h['msg']}" for h in H.l if h["nivel"] in (ROJO, AVISO)]
        return (H.nivel(), L[:6])
    except Exception as e:  # noqa: BLE001
        return ("ERROR", [f"variedad_tanda no pudo leer el plan: {e}"])


def main(argv=None):
    ap = argparse.ArgumentParser(description="Gate de variedad de una renovada (N1)")
    ap.add_argument("tanda")
    ap.add_argument("--aviso", action="store_true", help="modo AVISO: imprime los ROJO pero sale con 0 (1.ª tanda)")
    ap.add_argument("--despues", action="store_true", help="compara _edicion.json + adN/edit/job.json contra el plan")
    ap.add_argument("--dir", help="con --despues: carpeta con _edicion.json y adN/edit/job.json (otra que la tanda)")
    ap.add_argument("--plan", help="archivo de plan (si no es _PLAN-EDICION[-Vn].md de la tanda)")
    ap.add_argument("--contra", help="tanda anterior; sólo se compara si comparten cuerpo (§30)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    rc, _ = correr(a.tanda, a.plan, a.despues, a.dir, a.contra, a.aviso, a.json)
    return rc


if __name__ == "__main__":
    sys.exit(main())
