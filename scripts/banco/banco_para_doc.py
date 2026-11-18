# -*- coding: utf-8 -*-
"""¿Qué planos de b-roll de un DOC DE PRODUCCIÓN pueden salir del BANCO de Mentra en vez de generarse?

    python scripts/banco/banco_para_doc.py <TANDA> [--piezas 3,4] [--n 3]       # propone (no toca nada)
    python scripts/banco/banco_para_doc.py <TANDA> [--piezas 3,4] --aplicar     # aplica guiones/<T>/_banco/decisiones.json

Regla (Leandro 04-10, `reglas/BROLL.md` § «B-roll del BANCO en los docs de producción»):
  · REPETICIÓN (corregida por Leandro el mismo 04-10): un clip ya usado por otros videos/renovadas SÍ vale; dentro
    de la PIEZA, ningún clip dos veces y a lo sumo UN clip por video de ORIGEN (claves del ledger que lo usaron +
    el video que lo generó, prefijo «rNN-<pieza>_»). `--solo-libres` = la versión estricta vieja;
  · CASI IDÉNTICO (Leandro 04-10): mismo sujeto (sexo/edad), acción, estilo, encuadre y lugar compatible que el
    prompt nuestro; la tabla muestra nuestro prompt, la descripción del índice y el prompt ORIGINAL del clip
    (`prompt_original`, si salió de una tanda); parecido temático no alcanza → se genera;
  · NINGÚN clip del banco en un plano que arranca antes de 7 s del video (con margen: t0 ≥ 7,5 s);
  · la suma de lo que dura el banco ≤ 24 % de la duración ESTIMADA del video.

TIEMPOS ESTIMADOS (el doc todavía no tiene video):
  dur_voz  = Σ fonemas del guión de cada bloque (sin relleno) / 15 fon/s  (más rápido que los 13,3 del PDF a
             propósito: video más corto ⇒ el 24 % y los 7 s quedan del lado seguro); VO corrida: palabras / 3,2.
  ref_tot  = el fin del último plano de la referencia citado en la pieza («ref a-b s» de cada nota/clip).
  · VOZ CONTINUA (la voz cubre el video: PIP, VO corrida, a-roll largo) si dur_voz ≥ 0,6 × ref_tot:
        escala = min(1, dur_voz / ref_tot) · video = max(dur_voz, ref_tot × escala)
        t0 = min(a × escala, inicio del bloque al que entra = Σ dur de los bloques anteriores)
  · LÍNEA DE TIEMPO DE LA REF (sin voz, o la voz es un tramo: R70/R71): escala = 1 · video = max(ref_tot, dur_voz)
        t0 = a
  dur del plano = (b − a) × escala.  Elegible si t0 ≥ 7,5 s · dur ≤ 4,5 s · no es endcard/placa/imagen fundida/split.
CANDIDATOS: SigLIP (texto en inglés: el prompt de Veo + palabras clave traducidas) + coincidencia de palabras con la
descripción del índice (`_INDICE_GEMINI.json`) + estilo compatible (3D · producto · selfie · acting/manos) + sexo y
edad de la persona + filtros (texto visible, noche, exterior, habla, gotero en la boca, quieto, cuarentena de
`_RESUMEN_BANCO.json`, clip más corto que el plano). Sin descripción en el índice → no se propone (no se puede
juzgar en texto). El CRITERIO (¿cubre contenido Y estilo?) lo pone Opus leyendo la tabla y escribe
`guiones/<T>/_banco/decisiones.json` = {"<id del plano>": "<ruta relativa al banco>"}; en la duda, se genera.
--aplicar: re-valida (libre · 7 s · 24 % · sin repetir), hace backup, reemplaza en el spec (b-roll a-roll:
`_raw/broll-planos.json` → `"banco"`; clip VO: `_raw/cN-planos.md` → «**BANCO**» + línea «Clip del banco: …») y
RESERVA los clips en el ledger (`<t>-c<n>`, `"reservado": true`). Después: `armar_bloques.py` + el PDF.
"""
import argparse
import json
import math
import re
import shutil
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
if __name__ == "__main__" and "--aplicar" not in sys.argv:
    # 05-10 (R72): proponer usa SigLIP (torch); con el `python` de Git Bash caía ModuleNotFoundError → se relanza
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    from interprete import asegurar  # noqa: E402
    asegurar("torch")
DL = EDIC.parent
BANCO = DL / "BANCO CLIPS MENTRA LABS"
LEDGER = EDIC / "MENTRALABS B-ROLL" / "_LEDGER.json"
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
sys.path.insert(0, str(Path(__file__).resolve().parent))  # 06-11 (SPEC H70): con `python -P` faltaba buscar_broll
import tanda_nombre as tn  # noqa: E402  (16-10: nombres H<NN> y R<NN>)


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def _gdirs(T):
    """carpetas de guiones/ de la tanda: `H29`, `R75*` (R75-H19) y su alias."""
    r = tn.resolver(T)
    out = []
    for n in (r.nombres if r else [T]):
        for d in sorted((EDIC / "guiones").glob(f"{n}*")):
            if d not in out:
                out.append(d)
    return out


sys.path.insert(0, str(EDIC / "scripts" / "pdf"))
from fonemas import fonemas  # noqa: E402

FON_S, PAL_S = 15.0, 3.2
# Repetición (CORRECCIÓN de Leandro 04-10, pisa el «nunca repetido»): un clip YA USADO por otros videos/renovadas
# SÍ se puede volver a usar; dentro de la pieza, ningún clip dos veces y a lo sumo UN clip por video de origen.
# `--solo-libres` vuelve a la versión estricta (sólo clips que nadie usó).
SOLO_LIBRES = False
# Umbral del hook: Leandro 04-10 «pone 9 por las dudas» (antes 7 s). (a) nada del banco en planos que arrancan antes
# de 9 s de NUESTRO video (margen 0,5 → t0 ≥ 9,5); (b) «los de los primeros 7 [9] segundos deben ser b-rolls únicos sí
# o sí, el resto puede repetir»: un clip que en un video de origen entró antes de 9 s queda fuera del pool.
UMBRAL_HOOK = 9.0
T_MIN, TOPE, DUR_MAX = UMBRAL_HOOK + 0.5, 0.24, 4.5
# MODO --alternativa (Leandro 04-10, «esto es muy importante»; elegido para R69 c3-c6 y R70-R71): primeros 9 s =
# b-roll único generado · después del 9 TODO puede ser banco (sin el 24 %) · «puedes tomar de un mismo video clips
# b-roll hasta en un 25 % de la duración del video (sin contar los primeros 9 segundos)» · cada clip casi idéntico.
ALT = False
ALT_ORIGEN = 0.25

DIC = {  # palabras clave es→en para SigLIP (modelo en inglés)
    "hombre": "man", "mujer": "woman", "médico": "male doctor", "médica": "female doctor", "doctor": "doctor",
    "pareja": "couple", "duerme": "sleeping", "dormido": "sleeping", "durmiendo": "sleeping", "cama": "bed",
    "siesta": "napping", "sillón": "armchair", "frasco": "dropper bottle", "gotero": "dropper", "oído": "ear",
    "oreja": "ear", "cerebro": "brain", "nervio": "nerve", "sangre": "blood", "glóbulos": "red blood cells",
    "vaso": "blood vessel", "arteria": "artery", "translúcida": "translucent", "transparente": "transparent",
    "cabeza": "head", "mano": "hand", "manos": "hands", "pastillas": "pills", "cápsulas": "capsules",
    "estómago": "stomach", "lengua": "tongue", "sublingual": "drops under the tongue", "celular": "phone",
    "selfie": "selfie", "cocina": "kitchen", "living": "living room", "café": "coffee", "ventana": "window",
    "consultorio": "doctor office", "bata": "white coat", "hojas": "leaves", "ginkgo": "ginkgo leaves",
    "melisa": "lemon balm sprig", "nueces": "brazil nuts", "vitaminas": "vitamin capsules", "fábrica": "factory",
    "volante": "steering wheel car", "pixar": "pixar animated character", "verde": "green", "rojo": "red",
    "naranja": "orange", "ondas": "waves", "partículas": "particles", "cóclea": "cochlea", "mandíbula": "jaw",
    "radiografía": "x-ray", "columna": "spine", "bosteza": "yawning", "estira": "stretching",
    "despierta": "waking up", "feliz": "happy", "sereno": "calm", "cansado": "tired", "tele": "television",
    "televisor": "television", "seguridad": "security camera black and white", "camina": "walking",
    "avión": "airplane", "mesa": "table", "flotando": "floating", "anteojos": "glasses", "abrazada": "hugging",
    "quirófano": "operating room", "estetoscopio": "stethoscope", "bandeja": "metal tray", "cuello": "neck",
}
STOP = set("""de la el los las un una y o en con sin por para al del que se su sus lo es a sobre mira
cámara plano luz día ref acá estilo fondo nadie cuadro texto sin no mismo misma muy más como pero desde
vertical render realista años argentino argentina ugc iphone shot static camera dialogue""".split())


def num(s):
    return float(s.replace(",", "."))


def palabras(s):
    s = s.lower()
    return {w[:6] for w in re.findall(r"[a-záéíóúüñ]{4,}", s) if w not in STOP}


def tramo(s):
    m = (re.search(r"(\d+(?:,\d+)?)\s*-\s*(\d+(?:,\d+)?)\s*s\b", s)
         or re.search(r"\bde (\d+(?:,\d+)?) a (\d+(?:,\d+)?)\b", s))     # «de 0,00 a 2,65» (R70-c2)
    return (num(m.group(1)), num(m.group(2))) if m else None


def cat_plano(txt, estilo):
    t, e = txt.lower(), (estilo or "").upper()
    if re.search(r"endcard|placa final|placa de diseño|imagen fundida|del split|mitad de (arriba|abajo)", t):
        return None
    if "pixar" in t:
        return "pixar"
    if "GOLDEN" in e:
        return "golden"
    if "3D" in e or "render 3d" in t:
        return "3d"
    if "PRODUCT" in e:
        return "producto"
    if "SELFIE" in e or "selfie" in t[:200]:
        return "selfie"
    if re.search(r"\bmanos? (con|tira|sostiene)|\(pov\)", t):
        return "manos"
    return "acting"


def cat_clip(g):
    e = (g.get("estilo") or "").lower()
    if "dorado" in e: return "golden"
    if "3d" in e: return "3d"
    # «otro» con descripción de render/animación 3D (los r64 sublinguales salen «otro» en el índice)
    if e.startswith("otro") and re.search(r"\b3d\b|render|animaci", str(g.get("descripcion", "")).lower()):
        return "3d"
    if "producto" in e: return "producto"
    if "selfie" in e: return "selfie"
    if "acting" in e: return "acting"
    if "sin-persona" in e: return "escena"
    return "otro"


COMPAT = {"3d": {"3d"}, "golden": {"golden"}, "pixar": {"golden", "3d"}, "producto": {"producto"},
          "selfie": {"selfie"}, "acting": {"acting"}, "manos": {"producto", "acting"}}


def persona(txt):
    """(sexo, edad|None) de la persona del prompt, o None si no hay."""
    t = txt.lower()
    m = re.search(r"\b(hombre|mujer|médico|médica|doctor)\b[^.]{0,40}?(\d{2}) años", t)
    if m:
        return ("mujer" if m.group(1) in ("mujer", "médica") else "hombre", int(m.group(2)))
    m = re.search(r"\b(hombre|mujer|médico|médica)\b", t)
    if m and "nadie" not in t:
        return ("mujer" if m.group(1) in ("mujer", "médica") else "hombre", None)
    return None


# ------------------------------------------------------------------ planos del doc
def bloques_pieza(T, n, spec_c):
    from pdf_produccion_desde_bloques import piezas_del_doc
    md = next(tn.guiones_dir(T).glob("*avatar-bloques.md"))
    p = piezas_del_doc(md).get(n, {})
    rel = {**(spec_c.get("relleno") or {}), **{}}
    reli = spec_c.get("relleno_inicio") or {}
    out = []
    for _img, et, pr in p.get("bloques", []):
        dicho = " ".join(re.findall(r'"([^"]+)"', pr.split("Expresiones:")[0]))
        for r in (rel.get(et), reli.get(et)):
            if r and isinstance(r, str):
                dicho = dicho.replace(r, "")
        out.append((et, fonemas(dicho) / FON_S))
    return out


def planos(T, piezas):
    G = tn.guiones_dir(T)
    spec = json.loads(next(G.glob("_bloques-*.json")).read_text(encoding="utf-8"))
    broll = []
    for f in spec.get("broll_files", []):
        broll += json.loads((G / f).read_text(encoding="utf-8"))
    res = {}
    for k, c in spec["creativos"].items():
        n = int(k)
        if piezas and n not in piezas:
            continue
        lista = []
        dur_voz = 0.0
        if c.get("raw_file"):
            raw = (G / c["raw_file"]).read_text(encoding="utf-8")
            vo = re.search(r"### ▸ \*\*EL VO.*?```(.*?)```", str(c.get("raw", "")), re.S)
            if vo:
                dur_voz = len(re.findall(r"\w+", vo.group(1))) / PAL_S
            for m in re.finditer(r"^### ▸ Clip \*\*([^*]+)\*\* — `\[([^\]]+)\]`\s*(.*)$", raw, re.M):
                cuerpo = raw[m.end():].split("\n### ", 1)[0]
                nb = re.search(r"^`Nanobanana Pro:` `(.+)`", cuerpo, re.M)
                veo = re.search(r"^`Veo 3\.1:` `(.+)`", cuerpo, re.M)
                h = m.group(3)
                num_clip = m.group(1).split("·")[0].strip()
                tipo = "IMG" if "IMAGEN" in h else ("BANCO" if "BANCO" in h else "VID")
                est = re.search(r"estilo ref: ([^·]+)", h)
                # BANCO «genérico» = marcado del banco pero sin un clip concreto (R68/R69: «3D … del banco,
                # índice local [sin usar]»): no garantiza clip libre ni respeta los 7 s / 24 % → se revisa
                generico = tipo == "BANCO" and "Clip del banco: `" not in cuerpo
                lista.append({"id": f"c{n}-clip{num_clip}", "pieza": n, "fuente": "vo", "titulo": m.group(1),
                              "etq": m.group(2), "head": h, "tramo": tramo(h), "tipo": tipo,
                              "texto": " ".join(x for x in (m.group(1), est.group(1) if est else "",
                                                             nb.group(1) if nb else "", cuerpo[:400] if generico
                                                             else "") if x),
                              "veo": veo.group(1) if veo else "", "estilo": "",
                              "ya_banco": tipo == "BANCO" and not generico, "generico": generico,
                              "ruta_banco": (re.search(r"Clip del banco: `([^`]+)`", cuerpo) or [None, None])[1]})
            bl = []
        else:
            bl = bloques_pieza(T, n, c)
            dur_voz = sum(d for _, d in bl)
        for b in broll:
            m = re.match(r"\s*c(\d+)", str(b.get("para", "")))
            if not m or int(m.group(1)) != n:
                continue
            lista.append({"id": b["id"], "pieza": n, "fuente": "aroll", "titulo": b["titulo"],
                          "etq": b["para"].split(" ", 1)[-1].strip("[] "), "tramo": tramo(b.get("nota", "")),
                          "tipo": "VID" if b.get("veo") else "IMG", "head": b.get("nota", ""),
                          "texto": f"{b['titulo']} {b.get('nanobanana', '')}", "veo": b.get("veo", ""),
                          "estilo": b.get("estilo", ""), "ya_banco": bool(b.get("banco")),
                          "ruta_banco": b.get("banco"),
                          "generico": not b.get("banco") and str(b.get("nanobanana", "")).startswith("BANCO")})
        ref_tot = max((p["tramo"][1] for p in lista if p["tramo"]), default=0.0)
        continua = ref_tot > 0 and dur_voz >= 0.6 * ref_tot
        esc = min(1.0, dur_voz / ref_tot) if continua else 1.0
        video = max(dur_voz, ref_tot * esc) if continua else max(ref_tot, dur_voz)
        # inicio de cada bloque (voz continua): Σ de los anteriores
        ini, acc = {}, 0.0
        for et, d in bl:
            ini.setdefault(et, acc)
            acc += d
        for p in lista:
            if not p["tramo"]:
                p["t0"], p["dur"] = None, None
                continue
            a, b_ = p["tramo"]
            t0 = a * esc
            if continua and bl:
                cand = ([v for et, v in ini.items() if et == p["etq"]]
                        or [v for et, v in ini.items() if et.startswith(p["etq"].split(" ")[0])])
                if cand:
                    t0 = min(t0, min(cand))
            p["t0"], p["dur"] = round(t0, 2), round((b_ - a) * esc, 2)
        res[n] = {"planos": lista, "video": round(video, 1), "dur_voz": round(dur_voz, 1), "ref": ref_tot,
                  "modo": "voz continua" if continua else "línea de tiempo de la ref", "escala": round(esc, 2)}
    return res


def motivo_no_elegible(p):
    if p["ya_banco"]: return "ya marcado BANCO"
    if cat_plano(p["texto"] + " " + p["head"], p["estilo"]) is None: return "endcard/placa/imagen fundida/split"
    if p["t0"] is None: return "sin tramo «ref a-b s»"
    if p["t0"] < T_MIN: return f"arranca a {p['t0']:.1f} s (< {T_MIN} s)"
    if p["dur"] > DUR_MAX: return f"dura {p['dur']:.1f} s (> {DUR_MAX} s: un clip no alcanza)"
    return None


# ------------------------------------------------------------------ banco
def _sufijos(nombre):
    partes = nombre.split("__")
    return {"__".join(partes[i:]) for i in range(len(partes))}


def quien_usa(excluir_clave=None):
    """{nombre (y cada sufijo tras «__»): {claves del ledger / carpetas de edición que lo usan}}."""
    led = json.loads(LEDGER.read_text(encoding="utf-8")) if LEDGER.exists() else {}
    us = {}
    for k, v in (led.get("videos") or {}).items():
        if k == excluir_clave:
            continue
        for r in (v.get("clips") if isinstance(v, dict) else v) or []:
            for s in _sufijos(Path(str(r)).name):
                us.setdefault(s, set()).add(k)
    for js in [j for pat in ("R*", "H*") for j in DL.glob(pat + "/*/edit/*.json")]:
        if js.name in ("timeline.json", "timeline_raw.json"):
            continue
        for m in re.findall(r'[^"/\\]+\.mp4', js.read_text(encoding="utf-8", errors="ignore")):
            for s in _sufijos(m):
                us.setdefault(s, set()).add(f"{js.parents[2].name}/{js.parents[1].name}")
    return us


def _norm_video(k):
    """«r64-c4_broll-vo_tinn6» · «R68/ad1» · «r68-ad1» → «r64-c4» / «r68-ad1» (la pieza); otra clave, tal cual."""
    m = re.search(r"(r\d+[a-z]?)[-/_ ]?((?:c|ad)\d+)", str(k).lower())
    return f"{m.group(1)}-{m.group(2)}" if m else str(k).lower()


def origenes(ruta, quien):
    """Videos de ORIGEN de un clip (corrección de Leandro 04-10): los que lo usaron (ledger + ediciones) y el que
    lo GENERÓ (prefijo «rNN-<pieza>_» del nombre). Dos clips que comparten un origen no van en la misma pieza."""
    nom = Path(ruta).name
    out = {_norm_video(k) for s in _sufijos(nom) for k in quien.get(s, ())}
    m = re.search(r"(?:^|__)(r\d+[a-z]?-(?:c|ad)\d+)[_-]", nom.lower())
    if m:
        out.add(m.group(1))
    return out


_ENTRADAS = None
_TIEMPO_KEYS = ("t", "start", "desde", "t0", "ini", "inicio", "at")


def _tiempo(d):
    for k in _TIEMPO_KEYS:
        v = d.get(k)
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            return float(v)
    o = d.get("out")
    if isinstance(o, list) and o and isinstance(o[0], (int, float)):
        return float(o[0])
    return None


def entradas():
    """{nombre de archivo: [(video, t de entrada en ese video)]} desde TODAS las configs de edición de
    `Downloads/R*/<pieza>/edit/*.json` (timeline · storyboard · job con sus alias de `broll` · split · compose…)
    + los planos de las piezas publicadas SIN editar (`guiones/RNN/_raw/cN-planos.md`, «ref a-b s»: el clip que
    salió de ese plano se reconoce por el prompt). Es lo que mide la regla (b) del umbral."""
    global _ENTRADAS
    if _ENTRADAS is not None:
        return _ENTRADAS
    out = {}

    def anotar(nombre, video, t):
        out.setdefault(Path(str(nombre)).name, []).append((video, t))

    for js in [j for pat in ("R*", "H*") for j in DL.glob(pat + "/*/edit/*.json")]:
        try:
            data = json.loads(js.read_text(encoding="utf-8", errors="ignore"))
        except Exception:
            continue
        video = f"{js.parents[2].name}/{js.parents[1].name}"
        alias = data.get("broll") if isinstance(data, dict) and isinstance(data.get("broll"), dict) else {}

        def walk(x):
            if isinstance(x, dict):
                t = _tiempo(x)
                if t is not None:
                    for v in x.values():
                        if isinstance(v, str):
                            if v.lower().endswith(".mp4"):
                                anotar(v, video, t)
                            elif v in alias and str(alias[v]).lower().endswith(".mp4"):
                                anotar(alias[v], video, t)
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        walk(data)
    _ENTRADAS = out
    return out


def t_origen(ruta):
    """(t mínimo de entrada en algún video de origen, de dónde) o (None, motivo). Cruza el nombre del banco y, si
    el clip se publicó desde una tanda, su archivo FUENTE (`_publicar_banco.json`) dentro de esa pieza."""
    ent = entradas()
    nom = Path(ruta).name
    vistos = [(v, t) for s in _sufijos(nom) for v, t in ent.get(s, [])]
    po = prompt_original(ruta) or {}
    src = po.get("fuente")
    m = re.search(r"(?:^|__)[rh](\d+)[a-z]?-((?:c|ad)\d+)[_-]", nom.lower())
    if src and m:
        pieza_dir = src.split("/")[0]
        vistos += [(v, t) for v, t in ent.get(Path(src).name, []) if v.lower().endswith("/" + pieza_dir.lower())]
    if po.get("ref_t0") is not None:            # pieza publicada sin editar: el tramo de su plano en la ref
        vistos.append((f"{tn.canon('R' + m.group(1))}-{m.group(2)} (plano, sin editar)" if m else "plano", po["ref_t0"]))
    if not vistos:
        return None, "sin tiempo"
    v, t = min(vistos, key=lambda x: x[1])
    return t, v


_PROMPTS_CACHE = {}


_PO_CACHE = {}


def prompt_original(ruta):
    if ruta not in _PO_CACHE:
        _PO_CACHE[ruta] = _prompt_original(ruta)
    return _PO_CACHE[ruta]


def sintetico(k, loc, po):
    """Clip SIN descripción en el índice pero con su prompt ORIGINAL: una ficha mínima desde el índice local
    (SigLIP zero-shot + OCR) para que pase por los mismos filtros. El criterio lo pone el prompt original."""
    zs = ((loc.get("siglip") or {}).get("zero_shot") or {})
    return {"descripcion": "(sin descripción en el índice) prompt original: " + po["nanobanana"][:150],
            "estilo": "3d-limpio-esquema" if zs.get("render3d", 0) > 0.5 or "/3d/" in k else "acting",
            "noche": zs.get("noche", 0) > 0.8, "exterior": zs.get("exterior", 0) > 0.8,
            "texto_visible": "", "personas": [], "pasa_algo": "si", "_sintetico": True}


def _prompt_original(ruta):
    """El prompt con que se GENERÓ un clip del banco publicado desde una tanda («rNN-<pieza>_…»), por el nombre:
    `Downloads/RNN/_publicar_banco.json` da el archivo fuente (título de Flow = resumen del prompt de Veo) y se
    elige, entre los planos de esa pieza en `guiones/RNN*/`, el de más palabras en común. None si no se encuentra.
    (Leandro 04-10: el clip del banco sólo entra si es CASI IDÉNTICO al prompt nuestro.)"""
    # 04-10: primero el MAPA persistente `_PROMPT_ORIGEN.json` (scripts/banco/prompt_origen.py): prompt de la tanda
    # ligado al archivo (id/pNN/nº del nombre o asignación óptima) con su confianza; la heurística de abajo es respaldo.
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import prompt_origen as _PO
        r = _PO.prompt_de(ruta)
        if r:
            sin_ed = not (_dlx(r["tanda"]) / r["src"].split("/")[0] / "edit").exists()
            rt = r.get("ref_tramo")
            return {"fuente": r["src"], "nanobanana": r["prompt_imagen"] or "", "veo": r["prompt_video"] or "",
                    "coinciden": 99, "ref_t0": (rt[0] if rt and sin_ed else None), "confianza": r["confianza"], "plano": r["plano"],
                    "ref_tramo": r.get("ref_tramo"), "tanda": r["tanda"], "pieza": r["pieza"]}
    except Exception:  # noqa: BLE001
        pass
    m = re.search(r"(?:^|__)([rh])(\d+)[a-z]?-(c|ad)(\d+)[_-]", Path(ruta).name.lower())
    if not m:
        return None
    T, num = f"{m.group(1).upper()}{m.group(2)}", m.group(4)
    pub = tn.dl_dir(T) / "_publicar_banco.json"
    src = None
    if pub.exists():
        cp = cargar_json(pub).get("copiar", {})
        src = next((s for s, d in cp.items() if d == ruta), None)
    slug = set(re.findall(r"[a-z]{3,}", (src or Path(ruta).stem).lower().replace("_", " "))) - {"mp4"}
    if (T, num) not in _PROMPTS_CACHE:
        cand = []
        for d in _gdirs(T):
            for f in d.glob("_raw/*.json"):
                try:
                    for b in json.loads(f.read_text(encoding="utf-8")):
                        if re.match(rf"\s*c{num}\b", str(b.get("para", ""))):
                            tr = tramo(b.get("nota", ""))
                            cand.append((b.get("nanobanana", ""), b.get("veo", ""), tr[0] if tr else None))
                except Exception:
                    pass
            for f in d.glob(f"_raw/c{num}*.md"):
                t = f.read_text(encoding="utf-8")
                for blk in t.split("### ▸ Clip")[1:]:
                    nb = re.search(r"`Nanobanana Pro:` `(.+?)`\s*$", blk, re.M)
                    ve = re.search(r"`Veo 3\.1:` `(.+?)`\s*$", blk, re.M)
                    tr = tramo(blk.split("\n", 1)[0])
                    if nb or ve:
                        cand.append((nb.group(1) if nb else "", ve.group(1) if ve else "", tr[0] if tr else None))
        _PROMPTS_CACHE[(T, num)] = cand
    best, bs, ref_t0 = None, 0, None
    for nb, ve, t0 in _PROMPTS_CACHE[(T, num)]:
        s = len(slug & set(re.findall(r"[a-z]{3,}", ve.lower())))
        if s > bs:
            best, bs, ref_t0 = (nb, ve), s, t0
    # pieza publicada SIN editar (no hay `Downloads/RNN/<pieza>/edit/`): vale el «ref a» de su plano (04-10)
    pieza_dir = (src or "").split("/")[0]
    sin_editar = bool(pieza_dir) and not (tn.dl_dir(T) / pieza_dir / "edit").exists()
    # R64-R66: el doc de b-roll es un .md con «### NN · …» + bloques ``` (Nanobanana / Veo) y la fuente se llama
    # «c4/src/p10_gota_sublingual.mp4» → se busca la sección NN cuyo texto comparte más palabras con la fuente
    mp = re.search(r"/p(\d+)[a-z]?_([^/]+)\.mp4$", src or "")
    if mp and bs < 3:
        nn, pal = int(mp.group(1)), set(re.findall(r"[a-záéíóúñ]{3,}", mp.group(2).replace("_", " ")))
        for d in _gdirs(T):
            for f in d.glob("*.md"):
                t = f.read_text(encoding="utf-8")
                for sec in re.split(r"\n(?=### )", t):
                    h = re.match(r"### (\d+) ·", sec)
                    if not h or int(h.group(1)) != nn:
                        continue
                    codes = re.findall(r"```(?:\w*\n)?(.*?)```", sec, re.S)
                    s = len(pal & set(re.findall(r"[a-záéíóúñ]{3,}", sec.lower()))) + 3
                    if codes and s > bs:
                        best, bs, ref_t0 = (codes[0].strip(), codes[1].strip() if len(codes) > 1 else ""), s, None
    if best and bs >= 3:
        return {"fuente": src, "nanobanana": best[0], "veo": best[1], "coinciden": bs,
                "ref_t0": ref_t0 if sin_editar else None}
    return {"fuente": src} if src else None


def usados_banco(excluir_clave=None):
    """Nombres (con sufijos) de clips usados o reservados. `excluir_clave`: la reserva de la pieza misma."""
    return set(quien_usa(excluir_clave))


def banco_ocupado():
    """¿Hay un publicar / indexar / armar_publicar_banco vivo? (escriben el ledger o los índices)"""
    import subprocess
    patron = r"armar_publicar_banco|publicar\.py|indexar_local|indexar_gemini"
    try:  # sin ventana y sin lanzar procesos: psutil si está
        import psutil
        for p in psutil.process_iter(["name", "cmdline"]):
            if (p.info.get("name") or "").lower().startswith("python") and \
                    re.search(patron, " ".join(p.info.get("cmdline") or [])):
                return True
        return False
    except ImportError:
        pass
    except Exception:
        return False
    try:
        sys.path.insert(0, str(EDIC / "scripts" / "sistema"))
        from sin_ventana import kwargs_sin_ventana
        out = subprocess.run(["powershell", "-NoProfile", "-Command",
                              "Get-CimInstance Win32_Process -Filter \"Name like 'python%'\" | "
                              "Select-Object -ExpandProperty CommandLine"],
                             capture_output=True, text=True, timeout=60,
                             **kwargs_sin_ventana()).stdout
    except Exception:
        return False
    return bool(re.search(r"armar_publicar_banco|publicar\.py|indexar_local|indexar_gemini", out))


def cargar_json(p, intentos=5):
    for i in range(intentos):
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            time.sleep(2)
    return {}


OFERTA_RE = re.compile(r"2\s?x\s?1|garant[ií]a|60\s*d[ií]as|env[ií]o|consegu[ií]|precio|\d\s?%|oferta|descuento|"
                       r"compr[aá]|\$\s?\d|gratis|stock", re.I)
ENDCARD_RE = re.compile(r"endcard|placa[_ -]publicit|placa publicit", re.I)


def es_oferta(k, g, loc):
    """07-10 (R4-MADRE: `r69-c2_frascos-sobre-musgo-en-bosque` salió como b-roll con «2x1 / 60 días de garantía»):
    una ENDCARD / texto de oferta se descarta SIEMPRE, aunque el texto diga «mentra» o haya frasco en cuadro."""
    ocr = " ".join(map(str, ((loc or {}).get("ocr") or {}).get("textos") or []))
    txt = f"{g.get('texto_visible') or ''} {ocr}"
    return bool(g.get("es_endcard") is True or ENDCARD_RE.search(k) or ENDCARD_RE.search(g.get("descripcion") or "")
                or OFERTA_RE.search(txt))


def filtros(k, g, loc, motivos, p, pers):
    if k in motivos: return "cuarentena: " + ",".join(motivos[k])[:30]
    if es_oferta(k, g, loc): return "endcard/oferta"
    if g.get("texto_visible") and "mentra" not in str(g["texto_visible"]).lower(): return "texto visible"
    if (loc.get("ocr") or {}).get("tiene_texto") and not g.get("frasco_mentra", {}).get("aparece"): return "OCR texto"
    if g.get("noche"): return "noche"
    if g.get("exterior") or g.get("calle"): return "exterior"
    if str(g.get("pasa_algo", "")).lower() == "no": return "quieto"
    ps = g.get("personas") or []
    if any(x.get("boca_se_mueve_como_hablando") for x in ps): return "habla"
    ga = g.get("gotero_en_boca") or {}
    if ga.get("aparece") and "sublingual" not in p["texto"].lower(): return "gotero en la boca"
    if ga.get("lengua_afuera") or ga.get("cabeza_atras"): return "lengua/cabeza atrás"
    fr = g.get("frasco_mentra") or {}
    if "ámbar" in str(fr.get("liquido_color", "")).lower(): return "líquido ámbar"
    dur = (loc.get("meta") or {}).get("dur") or 0
    if dur and dur + 0.05 < min(p["dur"], 4.0): return f"clip corto ({dur:.1f} s)"
    cp = cat_plano(p["texto"] + " " + p["head"], p["estilo"])
    cc = cat_clip(g)
    if cc not in COMPAT.get(cp, set()): return f"estilo {cc} ≠ {cp}"
    if cp == "manos" and not re.search(r"\bmanos?\b", json.dumps(g, ensure_ascii=False).lower()): return "sin manos"
    if pers and cp in ("acting", "selfie"):
        sexos = {x.get("genero") for x in ps}
        if not ps: return "sin persona"
        if pers[0] not in sexos: return f"sexo {'/'.join(map(str, sexos))} ≠ {pers[0]}"
        if pers[1]:
            edades = [x.get("edad_aprox") for x in ps if x.get("genero") == pers[0] and x.get("edad_aprox")]
            if edades and min(abs(e - pers[1]) for e in edades) > 15: return f"edad {edades} ≠ {pers[1]}"
    if cp == "selfie" and not any(x.get("mira_a_camara") for x in ps): return "no mira a cámara"
    if "frasco de gotero mentra" in p["texto"].lower() and cp in ("producto", "manos", "selfie", "acting") \
            and not fr.get("aparece"):
        return "sin frasco Mentra"
    return None


def desc_corta(g):
    return (g.get("descripcion") or "")[:170]


def proponer(T, piezas, n_top):
    res = planos(T, piezas)
    G = cargar_json(BANCO / "_INDICE_GEMINI.json")
    L = cargar_json(BANCO / "_INDICE_LOCAL.json")
    motivos = cargar_json(BANCO / "_RESUMEN_BANCO.json").get("motivos", {})
    quien = quien_usa()
    usados = set(quien)
    # los BANCO genéricos se buscan SIEMPRE (aunque caigan en los 7 s): hay que saber si el clip que
    # describen sigue libre o ya lo usó otra pieza
    elig = [p for r in res.values() for p in r["planos"]
            if not motivo_no_elegible(p) or (p.get("generico") and p["t0"] is not None)]
    frases = {}
    for p in elig:
        kw = " ".join(dict.fromkeys(DIC[w] for w in re.findall(r"[a-záéíóúüñ]+", p["texto"].lower()) if w in DIC))
        base = p["veo"] or ("3d digital representation, medical render" if "3D" in p["texto"] else "")
        frases[p["id"]] = (base + " " + kw).strip()[:300]
    sig = {}
    if frases:
        import buscar_broll
        sig = buscar_broll.buscar(sorted(set(frases.values())), n=2000, todos=True)
    for p in elig:
        pers = persona(p["texto"])
        qw = palabras(p["texto"] + " " + p["head"])
        cands, desc_fuera = [], 0
        from collections import Counter
        rech = Counter()
        ya_usados = []
        for s, k, _t, _v in sig.get(frases[p["id"]], []):
            g = G.get(k)
            if g and not g.get("descripcion"):      # entrada fallida del índice (429): cuenta como sin descripción
                g = None
            usado = _sufijos(Path(k).name) & usados
            if usado and SOLO_LIBRES:
                rech["usado"] += 1
                # el mejor YA USADO que también pasaría los filtros: «el clip que el doc tenía en mente»
                if g and len(ya_usados) < 2 and not filtros(k, g, L.get(k, {}), motivos, p, pers):
                    ya_usados.append({"ruta": k, "sig": round(s, 3), "desc": desc_corta(g)[:110],
                                      "por": sorted(set().union(*(quien[x] for x in usado)))[:3]})
                continue
            if not g and re.search(r"(?:^|__)r\d+[a-z]?-(?:c|ad)\d+[_-]", Path(k).name.lower()):
                po = prompt_original(k)
                if po and po.get("nanobanana"):
                    g = sintetico(k, L.get(k, {}), po)
            if not g:
                desc_fuera += 1
                continue
            f = filtros(k, g, L.get(k, {}), motivos, p, pers)
            if f:
                rech[re.sub(r"\d.*", "", f).strip()] += 1
                continue
            t_or, de = t_origen(k)
            if t_or is not None and t_or < UMBRAL_HOOK:      # regla (b): fue hook en su video → único de ese video
                rech["hook en su video de origen"] += 1
                continue
            dw = palabras(" ".join([g.get("descripcion", ""), " ".join(x.get("que_pasa", "") for x in
                                    g.get("linea_de_tiempo") or []), " ".join(g.get("tags") or []),
                                    str((g.get("punto_focal") or {}).get("que", ""))]))
            lex = len(qw & dw) / math.sqrt(max(1, len(qw)) * max(1, len(dw)))
            cands.append({"ruta": k, "score": round(s + 0.5 * lex, 3), "sig": round(s, 3), "lex": round(lex, 3),
                          "dur": (L.get(k, {}).get("meta") or {}).get("dur"), "estilo": g.get("estilo"),
                          "desc": desc_corta(g), "origen": sorted(origenes(k, quien)),
                          "t_origen": t_or, "t_origen_de": de})
        cands.sort(key=lambda c: -c["score"])
        # prompt NUESTRO vs. prompt de ORIGEN del clip (Leandro 04-10): se suma al puntaje y reordena
        pw = palabras(p["texto"] + " " + p["veo"])
        for c in cands:
            po = prompt_original(c["ruta"]) or {}
            if po.get("nanobanana") and po.get("confianza") in ("alta", "media"):
                ow = palabras(po["nanobanana"] + " " + po.get("veo", ""))
                c["lexp"] = round(len(pw & ow) / math.sqrt(max(1, len(pw)) * max(1, len(ow))), 3)
                c["score"] = round(c["score"] + c["lexp"], 3)
        cands.sort(key=lambda c: -c["score"])
        for c in cands[:max(n_top, 12)]:
            c["prompt_original"] = prompt_original(c["ruta"])
        p["cands"] = cands[:12]
        p["ya_usados"] = ya_usados
        p["sin_desc"] = desc_fuera
        p["rechazos"] = dict(rech.most_common(5))
    # asignación automática (propuesta): por pieza, primero los planos con mejor candidato, tope 24 %
    for n, r in res.items():
        # dentro de la PIEZA: ningún clip dos veces y a lo sumo un clip por video de ORIGEN (Leandro 04-10)
        tomados, orig_tomados = set(), set()
        tope, acc = TOPE * r["video"], 0.0
        seg_orig = {}                       # --alternativa: segundos de banco por video de origen
        tope_o = ALT_ORIGEN * max(0.0, r["video"] - UMBRAL_HOOK)
        for p in sorted([p for p in r["planos"] if p.get("cands") and not motivo_no_elegible(p)],
                        key=lambda p: -p["cands"][0]["score"]):
            # piso de la propuesta automática: algo de SigLIP y algo de palabras en común (04-10: sin piso
            # proponía «mujer abre un cajón» para «mujer disfruta un café» con puntaje negativo)
            if ALT:
                c = next((c for c in p["cands"] if c["ruta"] not in tomados and c["sig"] >= 0.03
                          and c["lex"] >= 0.08 and c.get("t_origen") is not None
                          and all(seg_orig.get(o, 0.0) + p["dur"] <= tope_o + 1e-6 for o in c["origen"])), None)
                if c:
                    p["auto"] = c["ruta"]
                    tomados.add(c["ruta"])
                    for o in c["origen"]:
                        seg_orig[o] = seg_orig.get(o, 0.0) + p["dur"]
                    acc += p["dur"]
                continue
            c = next((c for c in p["cands"] if c["ruta"] not in tomados and c["sig"] >= 0.03
                      and c["lex"] >= 0.08 and not set(c["origen"]) & orig_tomados
                      and c.get("t_origen") is not None), None)
            if c and acc + p["dur"] <= tope:
                p["auto"] = c["ruta"]
                tomados.add(c["ruta"])
                orig_tomados |= set(c["origen"])
                acc += p["dur"]
        r["auto_pct"] = round(100 * acc / r["video"], 1) if r["video"] else 0
    return res, n_top


def imprimir(T, res, n_top):
    for n, r in sorted(res.items()):
        print(f"\n=== {T} · c{n} · video ≈{r['video']} s ({r['modo']}, escala {r['escala']}; voz ≈{r['dur_voz']} s,"
              f" ref {r['ref']} s) · "
              + (f"ALT: ≤{ALT_ORIGEN * max(0, r['video'] - UMBRAL_HOOK):.1f} s por origen"
                 if ALT else f"tope 24 % = {TOPE * r['video']:.1f} s") + f" · auto {r.get('auto_pct', 0)} %")
        for p in r["planos"]:
            mot = motivo_no_elegible(p)
            t0 = f"{p['t0']:.1f}" if p["t0"] is not None else "?"
            du = f"{p['dur']:.1f}" if p["dur"] is not None else "?"
            gen = " ⚠ BANCO GENÉRICO (sin clip concreto)" if p.get("generico") else ""
            if mot and not p.get("generico"):
                print(f"  · {p['id'][:28]:28} t{t0:>5} d{du:>4}  — {mot}")
                continue
            print(f"  ▸ {p['id'][:28]:28} t{t0:>5} d{du:>4}  {p['titulo'][:70]}{gen}"
                  + (f" — {mot}: SE GENERA" if mot else "")
                  + (f"   [auto → {p['auto']}]" if p.get("auto") else ""))
            if p.get("cands"):
                print(f"       nuestro: {p['texto'][:230]}")
            for c in p.get("cands", [])[:n_top]:
                print(f"       {c['score']:.3f} (sig {c['sig']:.3f} lex {c['lex']:.2f}) {c['ruta']} "
                      f"[{c['dur']} s · {c['estilo']} · origen {','.join(c.get('origen') or ['—'])} · "
                      + (f"entró a {c['t_origen']:.1f} s en {c['t_origen_de']}" if c.get("t_origen") is not None
                         else "SIN TIEMPO") + "] "
                      f"{c['desc'][:150]}")
                po = c.get("prompt_original") or {}
                if po.get("nanobanana") or po.get("veo"):
                    print(f"            ↳ PROMPT ORIGEN [{po.get('confianza', 'heurística')} · lexp {c.get('lexp', '—')}]: "
                          f"{po.get('nanobanana', '')[:230]} | {po.get('veo', '')[:110]}")
            if not p.get("cands"):
                print(f"       (sin candidatos libres que pasen los filtros · sin descripción {p.get('sin_desc', 0)}"
                      f" · rechazos {p.get('rechazos')})")
            for c in p.get("ya_usados", []) if p.get("generico") else []:
                print(f"       ✗ ya usado por {', '.join(c['por'])}: {c['ruta']} (sig {c['sig']:.3f}) {c['desc']}")


# ------------------------------------------------------------------ aplicar
def aplicar(T, piezas):
    G = tn.guiones_dir(T)
    dec_f = G / "_banco" / ("decisiones-alternativa.json" if ALT else "decisiones.json")
    if not dec_f.exists():
        sys.exit(f"falta {dec_f} — escribirlo (Write) con {{id del plano: ruta del banco}} después del criterio")
    dec = {k: v for k, v in json.loads(dec_f.read_text(encoding="utf-8")).items() if not k.startswith("_")}
    res = planos(T, piezas)
    por_id = {p["id"]: (n, p) for n, r in res.items() for p in r["planos"]}
    Gi = cargar_json(BANCO / "_INDICE_GEMINI.json")
    Li = cargar_json(BANCO / "_INDICE_LOCAL.json")
    tl = T.lower()
    # decisión = "<ruta del banco>" (sale del banco) o {"generar": {"nanobanana", "veo"}, "motivo"} (un plano
    # «BANCO genérico» sin clip libre que lo cubra, o en los primeros 7 s, pasa a generarse con su prompt)
    generar = {k: v for k, v in dec.items() if isinstance(v, dict)}
    dec = {k: v for k, v in dec.items() if isinstance(v, str)}
    errores, por_pieza = [], {}
    for pid in generar:
        if pid not in por_id:
            errores.append(f"{pid}: no es un plano de {T}")
        elif not generar[pid].get("generar", {}).get("nanobanana"):
            errores.append(f"{pid}: «generar» sin prompt de Nanobanana")
        elif por_id[pid][1]["fuente"] != "aroll":
            errores.append(f"{pid}: «generar» sólo está implementado para b-roll a-roll (broll-planos.json)")
    for pid, ruta in dec.items():
        if pid not in por_id:
            errores.append(f"{pid}: no es un plano de {T} {sorted(piezas) if piezas else ''}")
            continue
        n, p = por_id[pid]
        mot = motivo_no_elegible(p)
        if mot and mot != "ya marcado BANCO":
            errores.append(f"{pid}: {mot}")
        if not (BANCO / ruta).exists():
            errores.append(f"{pid}: no existe {ruta}")
        if SOLO_LIBRES and bool(_sufijos(Path(ruta).name) & usados_banco(excluir_clave=f"{tl}-c{n}")):
            errores.append(f"{pid}: {ruta} ya está usado/reservado")
        t_or, de = t_origen(ruta)
        if t_or is not None and t_or < UMBRAL_HOOK and not de.lower().startswith(f"{T.lower()}/c{n}"):
            errores.append(f"{pid}: {ruta} entró a {t_or:.1f} s en {de} (hook de su video: único)")
        elif t_or is None:
            print(f"⚠ {pid}: {Path(ruta).name} SIN TIEMPO de entrada en su origen — sólo si es claramente de cuerpo")
        por_pieza.setdefault(n, []).append((p, ruta))
    # dentro de la PIEZA (corrección de Leandro 04-10): ningún clip dos veces · a lo sumo uno por video de origen
    quien = quien_usa(excluir_clave=None)
    for n, r in res.items():
        rutas_p = [ru for _, ru in por_pieza.get(n, [])] + [p["ruta_banco"] for p in r["planos"]
                                                            if p.get("ruta_banco") and p["id"] not in dec]
        if len(set(rutas_p)) != len(rutas_p):
            errores.append(f"c{n}: un clip del banco repetido en la pieza")
        visto = {}
        qn = {k: {x for x in v if _norm_video(x) != f"{tl}-c{n}"} for k, v in quien.items()}
        if ALT:    # varios clips del mismo origen mientras sumen ≤ 25 % de (video − 9 s)
            dur_de = {p["ruta_banco"]: p["dur"] for p in r["planos"] if p.get("ruta_banco")}
            dur_de.update({ru: p["dur"] for p, ru in por_pieza.get(n, [])})
            seg = {}
            for ru in set(rutas_p):
                for o in origenes(ru, qn):
                    seg[o] = seg.get(o, 0.0) + (dur_de.get(ru) or 0)
            for o, s in seg.items():
                if s > ALT_ORIGEN * (r["video"] - UMBRAL_HOOK) + 1e-6:
                    errores.append(f"c{n}: origen {o} aporta {s:.1f} s > 25 % de ({r['video']} − 9) s")
            continue
        for ru in rutas_p:
            for o in origenes(ru, qn):
                if o in visto and visto[o] != ru:
                    errores.append(f"c{n}: {Path(ru).name} y {Path(visto[o]).name} comparten el video de origen {o}")
                visto.setdefault(o, ru)
    for n, r in res.items():
        # el 24 % cuenta TODO lo del banco de la pieza: lo nuevo + lo que ya tenía un clip concreto
        # (en --alternativa NO hay tope total: sólo el 25 % por origen, arriba)
        lst = por_pieza.get(n, [])
        previos = [p for p in r["planos"] if p["ya_banco"] and p["id"] not in dec and p["dur"]]
        s = sum(p["dur"] for p, _ in lst) + sum(p["dur"] for p in previos)
        if not ALT and s > TOPE * r["video"] + 1e-6:
            errores.append(f"c{n}: banco {s:.1f} s > 24 % de {r['video']} s")
        sueltos = [p["id"] for p in r["planos"] if p.get("generico") and p["id"] not in generar and p["id"] not in dec]
        if sueltos:
            errores.append(f"c{n}: BANCO genérico sin decidir (clip concreto o «generar»): {sueltos}")
    if errores:
        sys.exit("NO se aplica:\n  " + "\n  ".join(errores))
    # backup
    bk = G / "_backup" / ("antes-banco-" + time.strftime("%m%d-%H%M%S"))
    (bk / "_raw").mkdir(parents=True, exist_ok=True)
    for f in list(G.glob("_bloques-*.json")) + list(G.glob("*avatar-bloques.md")):
        shutil.copy2(f, bk / f.name)
    for f in (G / "_raw").glob("*"):
        shutil.copy2(f, bk / "_raw" / f.name)
    spec = json.loads(next(G.glob("_bloques-*.json")).read_text(encoding="utf-8"))
    # b-roll a-roll
    for bf in spec.get("broll_files", []):
        lst = json.loads((G / bf).read_text(encoding="utf-8"))
        cambio = False
        for b in lst:
            if b["id"] in dec:
                ruta = dec[b["id"]]
                b["banco"] = ruta
                b["banco_desc"] = desc_corta(Gi.get(ruta, {}))
                b["banco_dur"] = (Li.get(ruta, {}).get("meta") or {}).get("dur")
                b["nota"] = re.sub(r"SE GENERA \([^)]*\)[^·]*?04-10\)", "DEL BANCO (04-10)", b.get("nota", ""))
                b["nota"] = b["nota"].replace("GENERADO (no del banco)", "del BANCO")
                cambio = True
            elif b["id"] in generar and b.get("nanobanana") != generar[b["id"]]["generar"]["nanobanana"]:
                g = generar[b["id"]]
                b["_antes_banco"] = b.get("nanobanana", "")
                b["nanobanana"] = g["generar"]["nanobanana"]
                if g["generar"].get("veo"):
                    b["veo"] = g["generar"]["veo"]
                else:
                    b.pop("veo", None)
                aviso = f"SE GENERA ({g.get('motivo', 'ningún clip LIBRE del banco lo cubre')}; 04-10)"
                nota = b.get("nota", "")
                nota = (re.sub(r"DEL BANCO(?: \([^)]*\))?", aviso, nota, count=1) if "DEL BANCO" in nota
                        else (nota + " · " + aviso).strip(" ·"))
                b["nota"] = re.sub(r"\bdel BANCO\b", "GENERADO (no del banco)", nota)
                cambio = True
        if cambio:
            (G / bf).write_text(json.dumps(lst, ensure_ascii=False, indent=1), encoding="utf-8")
    # clips VO
    for k, c in spec["creativos"].items():
        if not c.get("raw_file"):
            continue
        f = G / c["raw_file"]
        raw = f.read_text(encoding="utf-8")
        nuevo = raw
        for pid, ruta in dec.items():
            m = re.match(rf"c{k}-clip(.+)$", pid)
            if not m:
                continue
            hm = re.search(rf"^### ▸ Clip \*\*{re.escape(m.group(1))} ·[^\n]*$", nuevo, re.M)
            if not hm:
                sys.exit(f"{pid}: no encuentro el clip en {f.name}")
            h = hm.group(0)
            h2 = h.replace("— **VIDEO** ·", "— **BANCO** ·") if "**VIDEO**" in h else h + " — **BANCO**"
            ini, fin = hm.end(), nuevo.find("\n### ", hm.end())
            fin = len(nuevo) if fin < 0 else fin
            cuerpo = nuevo[ini:fin]
            if "Clip del banco: `" in cuerpo:          # ya aplicado (idempotente)
                continue
            cuerpo = re.sub(r"^`(Nanobanana Pro|Veo 3\.1):` `.+`\n*", "", cuerpo, flags=re.M)
            dur = (Li.get(ruta, {}).get("meta") or {}).get("dur")
            linea = (f"Clip del banco: `{ruta}` ({dur} s) — {desc_corta(Gi.get(ruta, {}))} "
                     f"Anotado en el ledger como {tl}-c{k}.")
            nuevo = nuevo[:hm.start()] + h2 + "\n\n" + linea + "\n" + cuerpo.rstrip("\n") + "\n" + nuevo[fin:]
        if nuevo != raw:
            f.write_text(nuevo, encoding="utf-8")
    # ledger (sólo si hay clips que reservar; nunca con publicar/indexar vivos: pisaríamos su escritura)
    if por_pieza and banco_ocupado():
        sys.exit("!! hay un publicar/indexar del banco corriendo: el spec quedó aplicado, el ledger NO — "
                 "re-correr --aplicar cuando termine (re-aplica igual: es idempotente)")
    led = json.loads(LEDGER.read_text(encoding="utf-8"))
    for n, lst in por_pieza.items():
        # se ANOTA (no bloquea a otros: la corrección de Leandro permite repetir entre videos); la publicación
        # de la pieza al cerrarla pisa esta entrada con lo que el armado use de verdad
        clave = f"{tl}-c{n}"
        e = led.setdefault("videos", {}).get(clave)
        if e and not e.get("_del_doc"):
            for _, ruta in lst:
                if ruta not in e["clips"]:
                    e["clips"].append(ruta)
        else:
            led["videos"][clave] = {"reno": tl, "clips": [r for _, r in lst], "_del_doc": True,
                                    "_nota": "anotado por banco_para_doc.py desde el doc de producción (04-10)"}
    if por_pieza:
        LEDGER.write_text(json.dumps(led, ensure_ascii=False, indent=1), encoding="utf-8")
    for n, lst in sorted(por_pieza.items()):
        s = sum(p["dur"] for p, _ in lst)
        print(f"{T} · c{n}: {len(lst)} plano(s) del banco · {s:.1f} s de ≈{res[n]['video']} s "
              f"= {100 * s / res[n]['video']:.0f} %")
    for pid in generar:
        print(f"{T} · {pid}: BANCO genérico → SE GENERA ({generar[pid].get('motivo', '')})")
    print(f"backup: {bk}\nsiguiente: python armar_bloques.py <guión de {T}> · pdf_produccion_desde_bloques.py · "
          f"pdf_auditoria.py")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda")
    ap.add_argument("--piezas", help="números separados por coma (default: todas)")
    ap.add_argument("--n", type=int, default=3, help="candidatos por plano en la tabla")
    ap.add_argument("--aplicar", action="store_true")
    ap.add_argument("--libres", action="store_true", help="lista los clips libres con su descripción y sale")
    ap.add_argument("--solo-libres", action="store_true", help="versión estricta: sólo clips que nadie usó")
    ap.add_argument("--alternativa", action="store_true",
                    help="regla ALTERNATIVA (04-10): >9 s todo puede ser banco, ≤25 %% de (video−9 s) por origen; "
                         "decisiones-alternativa.json / propuesta-alternativa.json")
    a = ap.parse_args()
    T = tn.canon(a.tanda) if tn.resolver(a.tanda) else a.tanda.upper()
    piezas = {int(x) for x in a.piezas.split(",")} if a.piezas else None
    global SOLO_LIBRES, ALT
    SOLO_LIBRES = a.solo_libres
    ALT = a.alternativa
    if a.libres:      # inventario de lo libre con su descripción (para el criterio)
        G, L = cargar_json(BANCO / "_INDICE_GEMINI.json"), cargar_json(BANCO / "_INDICE_LOCAL.json")
        mot = cargar_json(BANCO / "_RESUMEN_BANCO.json").get("motivos", {})
        us = usados_banco()
        lib = sorted(k for k in L if not (_sufijos(Path(k).name) & us))
        print(f"{len(lib)} libres (ledger + edit/*.json de Downloads/R*/) · {sum(k in G for k in lib)} con descripción")
        for k in lib:
            g = G.get(k, {})
            print(f"  {k} [{(L[k].get('meta') or {}).get('dur')} s · {g.get('estilo', '¿?')}"
                  f"{' · CUARENTENA ' + ','.join(mot[k]) if k in mot else ''}] {desc_corta(g)[:140]}")
        return
    if a.aplicar:
        return aplicar(T, piezas)
    res, n_top = proponer(T, piezas, a.n)
    imprimir(T, res, n_top)
    out = tn.guiones_dir(T) / "_banco" / ("propuesta-alternativa.json" if ALT else "propuesta.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    tot = sum(1 for r in res.values() for p in r["planos"] if p.get("auto"))
    print(f"\npropuesta: {out} · {tot} planos con candidato automático (el criterio va en _banco/decisiones.json)")


if __name__ == "__main__":
    main()
