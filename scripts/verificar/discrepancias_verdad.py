#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""discrepancias_verdad.py — ¿dónde COINCIDEN analistas INDEPENDIENTES contra la verdad de prueba? (solo texto, sin modelo, sin GPU)

La verdad (`analisis/verdad-referencias/<serie>-jjN.json` + `.md`) la hizo Claude a ojo sobre tiras a 2 fps. Si analistas de FAMILIAS
distintas coinciden entre sí (mismo valor alternativo) y contra la verdad, lo más probable es que la verdad —o su convención— esté mal.

Uso (python del sistema, PYTHONUTF8=1):
    python scripts/verificar/discrepancias_verdad.py [--serie R68] [--out analisis/verdad-referencias/_discrepancias]
        [--muestras DIR] [--max-muestras 25]

Familias (esta herramienta sólo LEE: no edita la verdad ni el código de otros):
  G  Gemini: `_piloto-gemini/` (todo el esquema) y la 2.ª lectura de `_paso-ABC2/` (clase de cada grupo de OCR; en transiciones sólo
     aporta POSITIVOS: `segunda_lectura.aplicar` no agrega lo que el paso B ya tenía, así que no opina donde B vio algo).
  L  modelos locales sobre la segmentación de la verdad: Gemma-4-E4B (`_banco/C/gemma2_*`), Qwen2.5-VL (`_banco/C2/qwen25vl_*` y
     `_banco/C3/qwen25vl*`), Gemma-26B (`_banco/C2/gemma26b_*`, muestras) y cualquier `<modelo>_<tarea>.json` que aparezca en `_banco/C3/`.
     UN modelo con varias variantes de prompt = UN analista (pluralidad; empate = abstiene).
  D  deterministas: `_paso-B` (transiciones), `_paso-A`/`_paso-E` (OCR del subtítulo), banco A (medio por `diff`, bn por saturación,
     estilo), banco B (`sistema/`: quien/composición/costura/caja; `sistema_cortes/`: cortes; boca: habla; persona).
  S  `_sin-gemini/` (si existe): sistema integrado = D+L juntos; se muestra pero NO cuenta como familia.
Campos: cortes · quien · composicion · costura · caja · medio · bn · tipo · habla · transiciones (+_tipo) · overlays (+_tipo) ·
subtitulo (y_centro, altura_fija, estilo, color_caja, karaoke, mayusculas) · persona (mirada, orient, postura: sólo lo que el `.md`
afirma, tabla VERDAD_MD de `scripts/analisis/banco_b_persona.py`).
Reglas:
  · Se empareja por TIEMPO: el plano del analista con mayor solape que cubra >= 50 % del plano de la verdad (si no, abstiene).
  · Cortes: |dt| <= 0,25 s = igual; 0,25-0,60 = «corrido» (menos de un intervalo de la tira a 2 fps); más = «falta» / «sobra».
  · Un analista está EN CONTRA si su valor difiere; los en-contra COINCIDEN si dan el mismo valor alternativo (en campos de sí/no, siempre).
  · Familia en contra = tiene analistas en contra en el grupo coincidente y no son minoría dentro de su familia. FUERZA = (familias en el
    mayor grupo coincidente, analistas en él). Tier A = ≥2 familias coincidentes · B = 1 familia con ≥3 analistas coincidentes · C = el resto.
  · ⚠ Los analistas D/G/L se AJUSTARON sobre R68: que coincidan CON la verdad está inflado; que coincidan CONTRA ella, no.
Salida: `_discrepancias/<serie>.json` + `<serie>.md` (+ con --muestras: cuadros PNG por ffmpeg y LEEME.md para que Leandro decida).
"""
import argparse
import ast
import collections
import json
import re
import subprocess
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
import esquema_referencia as ESQ  # noqa: E402  (vocabulario unico: la verdad v2 y las salidas viejas se comparan por clase v2)
import sistema_vs_auditoria as SVA  # noqa: E402  (tolerancias, iou, solape, A_VISUAL, recorta)

BASE = RAIZ / "analisis" / "verdad-referencias"
VIDEOS = RAIZ / "referencias" / "verdad"
TOL_IGUAL = SVA.TOL_CORTE           # 0,25 s
TOL_CORRIDO = 0.60                  # (0,25 , 0,60]: corrido (un intervalo de la tira a 2 fps = 0,5 s)
TOL_FALSO_SCENE = 0.10
TOL_TRANS = 0.5                     # agrupar eventos de transición
U_MEZCLA = 0.7                      # = banco_c_eval2.U_MEZCLA3 (dos cuadros seguidos)
U_FORMA = 0.5
RACHA_FORMA = 2
FRONTERA_FOTO, FRONTERA_VIDEO = 0.6, 1.5   # = paso_c.UMBRAL_FOTO / UMBRAL_VIDEO (entre las dos: abstiene)
U_BN_HSV = 12.0                     # = banco_a_05_bn
FAMILIAS_CONTADAS = ("G", "L", "D")
G_A_VISUAL = {"3d": "3d", "2d": "2d", "selfie": "selfie", "selfie_espejo": "selfie", "pov": "pov", "producto": "producto",
              "endcard": "placa", "persona": "persona", "otro": "otro"}
CAMPOS = ["cortes", "quien", "composicion", "costura", "caja", "medio", "bn", "tipo", "habla", "transiciones", "transiciones_tipo",
          "overlays", "overlays_tipo", "subtitulo", "persona"]
COMPOSICIONES_CON_A_ROLL = ("split_h", "split_v", "insert", "pip", "apilado")


# ------------------------------------------------------------------------------------------------------------------ utilidades
def jl(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf8"))
    except Exception:  # noqa: BLE001  (ausente, a medio escribir por otro agente, JSON roto: el analista abstiene)
        return None


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return "".join(c for c in s if c.isalnum())


def norm_txt(s):
    return unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()


def parecido(a, b):
    """Cuánto del texto `b` está en `a` (0-1): mayor bloque común / largo de b (= banco_c_cand.parecido)."""
    a, b = norm(a), norm(b)
    if not a or not b:
        return 0.0
    m = SequenceMatcher(None, a, b).find_longest_match(0, len(a), 0, len(b))
    return m.size / len(b)


def solape(a, b):
    return max(0.0, min(a["t1"], b["t1"]) - max(a["t0"], b["t0"]))


def plural(vals):
    """Valor más votado entre las variantes (None no vota); empate en el primer puesto = None (abstiene)."""
    c = collections.Counter(v for v in vals if v is not None)
    if not c:
        return None
    (v, n), *resto = c.most_common()
    if resto and resto[0][1] == n:
        return None
    return v


def fmt(v):
    if v is None:
        return "-"
    if isinstance(v, bool):
        return "sí" if v else "no"
    if isinstance(v, float):
        return f"{v:.2f}"
    if isinstance(v, (list, tuple)):
        return "[" + ",".join(fmt(x) for x in v) + "]"
    return str(v)


# ------------------------------------------------------------------------------------------------------------------ verdad
def refs_de(serie):
    return sorted(p.stem for p in BASE.glob(f"{serie}-*.json") if not p.name.startswith("_"))


def cargar_verdad(serie):
    out = {}
    for ref in refs_de(serie):
        v = jl(BASE / f"{ref}.json")
        T = v.get("auditado_hasta_s")
        v["_T"] = float(T) if T is not None else float(v["dur_s"])
        v["_planos"] = SVA.recorta(v["planos"], T)
        v["_md"] = (BASE / f"{ref}.md").read_text(encoding="utf8") if (BASE / f"{ref}.md").exists() else ""
        out[ref] = v
    return out


def a_visual(t):
    return (ESQ.clase_visual(t) or "otro") if t is not None else None


def valor_verdad(campo, p):
    if campo in ("quien", "composicion", "costura", "caja", "medio", "bn"):
        return p.get(campo)
    if campo == "tipo":
        return a_visual(p.get("tipo_imagen")) if p.get("tipo_imagen") is not None else None
    if campo == "habla":
        if p.get("toma"):   # selfie/pov: antes no entraban en habla/vo
            return None
        return {"habla_a_camara": "habla", "persona_muda": "vo", "persona": "vo"}.get(p.get("tipo_imagen"))
    return None


def iguales(campo, vt, va):
    if campo == "costura":
        return abs(vt - va) <= SVA.TOL_COSTURA
    if campo == "caja":
        return SVA.iou(vt, va) >= SVA.IOU_MIN
    return vt == va


def mismo_alt(campo, x, y):
    """¿dos analistas en contra dan el MISMO valor alternativo?"""
    if x is None or y is None:
        return False
    if campo == "costura" or (campo == "subtitulo" and isinstance(x, float)):
        return abs(x - y) <= 0.05
    if campo == "caja":
        return SVA.iou(x, y) >= SVA.IOU_MIN
    return x == y


def mejor_seg(segs, p, minfrac=0.5):
    """Segmento del analista con mayor solape con el plano `p` de la verdad; None si no cubre >= 50 % del plano."""
    best, bo = None, 0.0
    for s in segs or []:
        o = solape(s, p)
        if o > bo:
            best, bo = s, o
    if best is None or bo < minfrac * (p["t1"] - p["t0"]) - 1e-9:
        return None
    return best


# ------------------------------------------------------------------------------------------------------------------ analistas
FAM = {}      # nombre -> familia


def reg(nombre, fam):
    FAM[nombre] = fam
    return nombre


A_PILOTO = reg("gemini_piloto", "G")
A_G2A = reg("gemini_2a_lectura", "G")
A_BANCO_B = reg("banco_B_geometria", "D")
A_CORTES_B = reg("detector_cortes_B", "D")
A_MEDIO_A = reg("banco_A_medio_diff", "D")
A_MEDIO_E = reg("paso_E_movimiento", "D")
A_BN_A = reg("banco_A_bn_hsv", "D")
A_TRANS_B = reg("transiciones_B", "D")
A_OCR = reg("ocr_texto", "D")
A_SUB_A = reg("paso_A_ocr_sub", "D")
A_SUB_E = reg("paso_E_ocr_sub", "D")
A_ESTILO = reg("banco_A_estilo", "D")
A_ESTILO_W = reg("banco_A_estilo_windows", "D")
A_HABLA = reg("habla_boca", "D")
A_PERS_MP = reg("persona_mediapipe", "D")
A_PERS_YOLO = reg("persona_yolo", "D")
A_SG = reg("sin_gemini", "S")

_CACHE = {}


def cache(k, f):
    if k not in _CACHE:
        _CACHE[k] = f()
    return _CACHE[k]


def piloto(ref):
    return cache(("piloto", ref), lambda: jl(BASE / "_piloto-gemini" / f"{ref}.json"))


def abc2(ref):
    return cache(("abc2", ref), lambda: jl(BASE / "_paso-ABC2" / f"{ref}.json"))


def abc(ref):
    return cache(("abc", ref), lambda: jl(BASE / "_paso-ABC" / f"{ref}.json"))


def candidatos():
    return cache("cand", lambda: jl(BASE / "_banco" / "C" / "candidatos.json") or {})


def modelos_l():
    """{modelo: {tarea: [archivos]}} (E4B, Qwen2.5-VL, Gemma-26B y lo que haya en C3)."""
    def f():
        C, C2, C3 = BASE / "_banco" / "C", BASE / "_banco" / "C2", BASE / "_banco" / "C3"
        m = {
            "gemma_e4b": {"tipo": [C / f"gemma2_tipo{x}.json" for x in ("1", "3", "1r", "3r")],
                          "overlays": [C / "gemma2_overlays.json"],
                          "mezcla": [C / x for x in ("gemma2_mezcla3.json", "gemma2_mezcla3_280.json", "gemma2_mezcla3_70.json")],
                          "formas": [C / "gemma2_formas2.json"],
                          "bn": [C / "gemma_tipo1.json", C / "gemma_tipo3.json"]},
            "qwen25vl": {"tipo": [C2 / "qwen25vl_tipo.json", C2 / "qwen25vl_tipo_gb.json"],
                         "overlays": [C2 / x for x in ("qwen25vl_overlays.json", "qwen25vl_overlays_gb.json", "qwen25vl_overlays2.json",
                                                       "qwen25vl_overlays2_gb.json")],
                         "mezcla": [C2 / "qwen25vl_transiciones.json", C2 / "qwen25vl_transiciones_gb.json"]},
            "gemma_26b": {"tipo": [C2 / "gemma26b_tipo_muestra.json"], "overlays": [C2 / "gemma26b_overlays.json"],
                          "mezcla": [C2 / "gemma26b_transiciones_dificil.json"]},
        }
        for p in sorted(C3.glob("*.json")) if C3.exists() else []:
            mm = re.match(r"^(?P<m>.+?)_(?P<t>overlays2?|transiciones|tipo)\.json$", p.name)
            if not mm:
                continue
            nombre = "qwen25vl" if mm["m"].startswith("qwen25vl") else mm["m"]
            tarea = {"overlays2": "overlays", "transiciones": "mezcla"}.get(mm["t"], mm["t"])
            m.setdefault(nombre, {}).setdefault(tarea, []).append(p)
        for nombre in m:
            reg("L:" + nombre, "L")
        return m
    return cache("modelos_l", f)


def filas_l(modelo, tarea):
    out = []
    for p in modelos_l().get(modelo, {}).get(tarea, []):
        d = jl(p)
        if d and d.get("filas"):
            out.append(d["filas"])
    return out


def voto_tipo_l(modelo):
    """{(ref, t0 redondeado): clase visual} por pluralidad de variantes."""
    vs = collections.defaultdict(list)
    for filas in filas_l(modelo, "tipo"):
        for f in filas:
            vs[(f["ref"], round(f["t0"], 2))].append(ESQ.clase_visual(str(f.get("tipo"))) or "render_3d")
    return {k: plural(v) for k, v in vs.items()}


def voto_bn_l():
    vs = collections.defaultdict(list)
    for filas in filas_l("gemma_e4b", "bn"):
        for f in filas:
            b = (f.get("json") or {}).get("bn")
            vs[(f["ref"], round(f["t0"], 2))].append(b if isinstance(b, bool) else None)
    return {k: plural(v) for k, v in vs.items()}


def voto_overlay_l(modelo):
    """{(ref, i): es_edicion} (op 'A' = edición), pluralidad de variantes."""
    vs = collections.defaultdict(list)
    for filas in filas_l(modelo, "overlays"):
        for f in filas:
            vs[(f["ref"], f["i"])].append(f.get("op") == "A")
    return {k: plural(v) for k, v in vs.items()}


def puntaje_mezcla(pA):
    x = [v for v in pA if v is not None]
    if len(x) == len(pA):
        x = x[1:-1]
    if len(x) < 2:
        return max(x) if x else None
    return max(min(a, b) for a, b in zip(x, x[1:]))


def voto_mezcla_l(modelo):
    """{(ref, i): hay_mezcla (disolvencia)} sobre los eventos candidatos de `candidatos.json`."""
    vs = collections.defaultdict(list)
    for filas in filas_l(modelo, "mezcla"):
        for f in filas:
            s = puntaje_mezcla(f.get("pA") or [])
            vs[(f["ref"], f["i"])].append(None if s is None else s >= U_MEZCLA)
    return {k: plural(v) for k, v in vs.items()}


# ------------------------------------------------------------------------------------------------------------------ unidades
def unidad(campo, ref, t0, t1, verdad, votos, subtipo=None, **extra):
    """votos = {analista: (valor_mostrado, ok[, alternativo])}. `alternativo` = clave para decidir si dos en-contra COINCIDEN."""
    u = {"campo": campo, "ref": ref, "t0": round(float(t0), 2), "t1": round(float(t1), 2), "verdad": verdad, "subtipo": subtipo,
         "analistas": {a: v[0] for a, v in votos.items()}, "_ok": {a: v[1] for a, v in votos.items()},
         "_alt": {a: (v[2] if len(v) > 2 else v[0]) for a, v in votos.items()}}
    u.update(extra)
    return u


def famila_de(a):
    return FAM.get(a) or ("L" if a.startswith("L:") else "D")


def agrega(u):
    """Familias en contra COINCIDENTES. Familia en contra = no es minoría (en contra >= a favor) dentro de su familia."""
    campo = u["campo"]
    ok = {a: v for a, v in u["_ok"].items() if v is not None and famila_de(a) in FAMILIAS_CONTADAS}
    contra = [a for a, v in ok.items() if v is False]
    favor = [a for a, v in ok.items() if v is True]
    fam_c = collections.Counter(famila_de(a) for a in contra)
    fam_f = collections.Counter(famila_de(a) for a in favor)
    fam_ok = {f for f in fam_c if fam_c[f] >= fam_f.get(f, 0)}
    cand = [a for a in contra if famila_de(a) in fam_ok]
    # mayor grupo de analistas en contra que dan el mismo alternativo (en SÍ/NO y categorías: igualdad; numéricos: tolerancia)
    mejor = []
    for a in cand:
        g = [b for b in cand if b == a or mismo_alt(campo, u["_alt"][a], u["_alt"][b])]
        if (len({famila_de(x) for x in g}), len(g)) > (len({famila_de(x) for x in mejor}), len(mejor)):
            mejor = g
    u["familias_en_contra"] = sorted({famila_de(a) for a in mejor})
    u["analistas_en_contra"] = sorted(mejor)
    u["n_familias_en_contra"] = len(u["familias_en_contra"])
    u["n_en_contra"] = len(mejor)
    u["n_en_familia_max"] = max(collections.Counter(famila_de(a) for a in mejor).values(), default=0)
    u["valor_alternativo"] = fmt(u["_alt"][mejor[0]]) if mejor else None
    # coincidencia cruzada SIN el filtro de minoría: dos analistas de familias distintas en contra dando el mismo valor
    u["coincidencia_cruzada"] = any(famila_de(a) != famila_de(b) and mismo_alt(campo, u["_alt"][a], u["_alt"][b])
                                    for a in contra for b in contra if a != b)
    u["otros_en_contra"] = sorted(a for a in contra if a not in mejor)
    u["familias_a_favor"] = sorted(f for f in fam_f if fam_f[f] > fam_c.get(f, 0))
    u["analistas_a_favor"] = sorted(favor)
    u["n_analistas"] = len(ok)
    u["n_contra_total"] = len(contra)
    return u


def tier(u):
    if u["n_familias_en_contra"] >= 2:
        return "A"
    if u["n_familias_en_contra"] == 1 and u["n_en_familia_max"] >= 3:
        return "B"
    return "C"


# ------------------------------------------------------------------------------------------------------------------ plano a plano
def segs_planos(planos, fn):
    return [{"t0": p["t0"], "t1": p["t1"], "v": fn(p)} for p in planos or []]


def proveedores_plano(ref, campo):
    """{analista: [segmentos {t0,t1,v}]} para un campo por plano."""
    out = {}
    pl = piloto(ref)
    if pl:
        if campo == "tipo":
            out[A_PILOTO] = segs_planos(pl["planos"], lambda p: a_visual(p.get("tipo_imagen")))
        elif campo == "habla":
            out[A_PILOTO] = segs_planos(pl["planos"], lambda p: {"habla_a_camara": "habla", "persona_muda": "vo"}.get(p.get("tipo_imagen")))
        else:
            out[A_PILOTO] = segs_planos(pl["planos"], lambda p: p.get(campo))
    if campo in ("quien", "composicion", "costura", "caja"):
        d = jl(BASE / "_banco" / "B" / "sistema" / f"{ref}.json")
        if d:
            out[A_BANCO_B] = segs_planos(d["planos"], lambda p: p.get(campo))
    if campo == "medio":
        d = cache("medio_A", lambda: jl(BASE / "_banco" / "A" / "03_medio.json"))
        if d:
            def medio_de(p):
                x = p.get("diff")
                if x is None:
                    return None
                return "foto" if x < FRONTERA_FOTO else ("video" if x >= FRONTERA_VIDEO else None)
            out[A_MEDIO_A] = segs_planos([p for p in d["planos"] if p["ref"] == ref], medio_de)
        e = jl(BASE / "_paso-E" / f"{ref}.json")
        if e:
            out[A_MEDIO_E] = segs_planos(e["planos"], lambda p: {"video": "video", "fijo": "foto"}.get(p.get("movimiento")))
    if campo == "bn":
        d = cache("bn_A", lambda: jl(BASE / "_banco" / "A" / "05_bn.json"))
        if d:
            out[A_BN_A] = segs_planos([p for p in d["planos"] if p["ref"] == ref],
                                      lambda p: None if p.get("hsv_s_media") is None else p["hsv_s_media"] < U_BN_HSV)
        vb = voto_bn_l()
        if vb:
            out["L:gemma_e4b"] = [{"t0": t0, "t1": t0 + 0.01, "v": v, "_clave": True} for (r, t0), v in vb.items() if r == ref]
    if campo == "tipo":
        for mod in modelos_l():
            vt = voto_tipo_l(mod)
            if vt:
                out["L:" + mod] = [{"t0": t0, "t1": t0 + 0.01, "v": v, "_clave": True} for (r, t0), v in vt.items() if r == ref]
    if campo == "habla":
        d = cache("habla_filas", lambda: jl(BASE / "_banco" / "B" / "habla_filas.json"))
        if d:
            U = d["res"]["combo"]["umbral"]
            out[A_HABLA] = segs_planos([f for f in d["filas"] if f["ref"] == ref and f.get("combo") is not None],
                                       lambda f: "habla" if f["combo"] >= U else "vo")
    sg = jl(BASE / "_sin-gemini" / f"{ref}.json") if (BASE / "_sin-gemini").exists() else None
    if sg and sg.get("planos"):
        if campo in ("quien", "composicion", "costura", "caja", "medio", "bn"):
            out[A_SG] = segs_planos(sg["planos"], lambda p: p.get(campo))
        elif campo == "tipo":
            out[A_SG] = segs_planos(sg["planos"], lambda p: a_visual(p.get("tipo_imagen")))
    return out


def valor_clave(segs, p):
    """Variantes keyed por t0 de plano de la verdad (L): el valor cuyo t0 coincide (|d| <= 0,06) con el del plano."""
    for s in segs:
        if abs(s["t0"] - p["t0"]) < 0.06:
            return s
    return None


def unidades_plano(campo, V):
    out = []
    for ref, ver in V.items():
        prov = proveedores_plano(ref, campo)
        for k, p in enumerate(ver["_planos"]):
            vt = valor_verdad(campo, p)
            if vt is None:
                continue
            votos = {}
            for a, segs in prov.items():
                s = valor_clave(segs, p) if segs and segs[0].get("_clave") else mejor_seg(segs, p)
                if s is None or s["v"] is None:
                    continue
                votos[a] = (fmt(s["v"]), iguales(campo, vt, s["v"]), s["v"])
            out.append(unidad(campo, ref, p["t0"], p["t1"], fmt(vt), votos, k=k, plano=p))
    return out


# ------------------------------------------------------------------------------------------------------------------ cortes
def unidades_cortes(V):
    out = []
    for ref, ver in V.items():
        T = ver["_T"]
        vc = [p["t0"] for p in ver["_planos"][1:]]
        falsos = ver.get("cortes_falsos_scene") or []
        an = {}
        pl = piloto(ref)
        if pl:
            an[A_PILOTO] = [p["t0"] for p in SVA.recorta(pl["planos"], T)[1:]]
        d = jl(BASE / "_banco" / "B" / "sistema_cortes" / f"{ref}.json")
        if d:
            an[A_CORTES_B] = [p["t0"] for p in SVA.recorta(d["planos"], T)[1:]]
        sg = jl(BASE / "_sin-gemini" / f"{ref}.json") if (BASE / "_sin-gemini").exists() else None
        if sg and sg.get("planos"):
            an[A_SG] = [p["t0"] for p in SVA.recorta(sg["planos"], T)[1:]]

        def es_falso(t):
            # = sistema_vs_auditoria: un corte DENTRO de una ventana de falso scene es falso, salvo que sea un corte real (<= 0,25 s de la verdad)
            return any(a - TOL_FALSO_SCENE <= t <= b + TOL_FALSO_SCENE for a, b in falsos) and all(abs(t - c) > TOL_IGUAL for c in vc)
        for a in an:
            an[a] = [t for t in an[a] if not es_falso(t)]
        for t in vc:   # 1) cada corte de la verdad
            votos = {}
            for a, cs in an.items():
                if not cs:
                    continue
                c = min(cs, key=lambda x: abs(x - t))
                dt = c - t
                if abs(dt) <= TOL_IGUAL:
                    votos[a] = (f"{c:.2f}", True)
                elif abs(dt) <= TOL_CORRIDO:
                    votos[a] = (f"{c:.2f} ({dt:+.2f})", False, "corrido " + ("después" if dt > 0 else "antes"))
                else:
                    votos[a] = ("sin corte", False, "sin corte")
            malos = [a for a, v in votos.items() if v[1] is False]
            sub = "ok" if not malos else ("corrido" if all(votos[a][2].startswith("corrido") for a in malos) else
                                          ("falta" if all(votos[a][2] == "sin corte" for a in malos) else "mixto"))
            deltas = {a: float(re.search(r"\(([+-][\d.]+)\)", votos[a][0]).group(1)) for a in malos if votos[a][2].startswith("corrido")}
            out.append(unidad("cortes", ref, t, t, f"{t:.2f}", votos, subtipo=sub, deltas=deltas))
        extra = sorted((c, a) for a, cs in an.items() for c in cs if all(abs(c - t) > TOL_CORRIDO for t in vc))
        grupos = []
        for c, a in extra:   # 2) cortes de analistas que la verdad no tiene
            if grupos and c - grupos[-1][-1][0] <= 0.4:
                grupos[-1].append((c, a))
            else:
                grupos.append([(c, a)])
        for g in grupos:
            tm = sum(c for c, _ in g) / len(g)
            votos = {}
            for a, cs in an.items():
                if not cs:
                    continue
                hit = [c for c, aa in g if aa == a]
                votos[a] = (f"{hit[0]:.2f}", False, "corte") if hit else ("sin corte", True)
            out.append(unidad("cortes", ref, tm, tm, "sin corte", votos, subtipo="sobra"))
    return out


# ------------------------------------------------------------------------------------------------------------------ transiciones
def eventos_trans(ref, ver):
    T = ver["_T"]
    an = {}
    pl = piloto(ref)
    if pl:
        an[A_PILOTO] = [(x["t"], x["tipo"]) for x in pl.get("transiciones") or [] if x["t"] <= T]
    b = jl(BASE / "_paso-B" / f"{ref}.json")
    if b:
        an[A_TRANS_B] = [(x["t"], x["tipo"]) for x in b.get("transiciones") or [] if x["t"] <= T]
    a2 = abc2(ref)
    if a2:
        an[A_G2A] = [(x["t"], x["tipo"]) for x in a2.get("transiciones") or [] if x.get("fuente") == "segunda_lectura" and x["t"] <= T]
    sg = jl(BASE / "_sin-gemini" / f"{ref}.json") if (BASE / "_sin-gemini").exists() else None
    if sg and sg.get("transiciones") is not None:
        an[A_SG] = [(x["t"], x["tipo"]) for x in sg["transiciones"] if x["t"] <= T]
    return an


def unidades_transiciones(V):
    ex, tp = [], []
    cand = candidatos()
    mezclas = {m: voto_mezcla_l(m) for m in modelos_l()}
    for ref, ver in V.items():
        T = ver["_T"]
        vt = [(x["t"], x["tipo"]) for x in ver.get("transiciones") or [] if x["t"] <= T]
        an = eventos_trans(ref, ver)
        evs = (cand.get(ref) or {}).get("eventos", [])
        items = [(t, "T", tipo) for t, tipo in vt]
        for a, ev in an.items():
            items += [(t, a, tipo) for t, tipo in ev]
        for m, vm in mezclas.items():
            for i, e in enumerate(evs):
                if e["t"] < T and vm.get((ref, i)):
                    items.append((e["t"], "L:" + m, "disolvencia"))
        items.sort(key=lambda x: x[0])
        grupos = []
        for it in items:
            if grupos and it[0] - grupos[-1][-1][0] <= TOL_TRANS:
                grupos[-1].append(it)
            else:
                grupos.append([it])
        for g in grupos:
            tv = [(t, tipo) for t, s, tipo in g if s == "T"]
            tc = tv[0][0] if tv else sorted(t for t, _, _ in g)[len(g) // 2]
            tipo_v = tv[0][1] if tv else "ninguna"
            existe_v = bool(tv)
            alt_exist = "no existe" if existe_v else "existe"
            votos, votos_tipo = {}, {}
            for a in an:
                hit = [(t, tipo) for t, s, tipo in g if s == a]
                if hit:
                    votos[a] = (hit[0][1], existe_v, alt_exist)
                    if existe_v:
                        votos_tipo[a] = (hit[0][1], hit[0][1] == tipo_v)
                elif a != A_G2A:           # la 2.ª lectura sólo suma positivos
                    votos[a] = ("ninguna", not existe_v, alt_exist)
            for m, vm in mezclas.items():   # L: sólo opina sobre eventos candidatos cercanos y sólo distingue disolvencia
                cercanos = [i for i, e in enumerate(evs) if abs(e["t"] - tc) <= 0.8 and e["t"] < T]
                vv = [vm.get((ref, i)) for i in cercanos if vm.get((ref, i)) is not None]
                if not vv or (existe_v and tipo_v != "disolvencia"):
                    continue
                pos = any(vv)
                votos["L:" + m] = ("disolvencia" if pos else "ninguna", pos == (existe_v and tipo_v == "disolvencia"), alt_exist)
            t0, t1 = min(t for t, _, _ in g), max(t for t, _, _ in g)
            ex.append(unidad("transiciones", ref, t0, t1, f"{tipo_v}" + (f" {tc:.2f}" if existe_v else ""), votos,
                             subtipo=("existe" if existe_v else "sobra")))
            if len(votos_tipo) >= 1:
                tp.append(unidad("transiciones_tipo", ref, t0, t1, tipo_v, votos_tipo))
    return ex + tp


# ------------------------------------------------------------------------------------------------------------------ overlays
def agrupar(overlays):
    """= segunda_lectura.agrupar (copiada para no importar cv2): une líneas de un mismo cartel."""
    grupos = []
    for o in sorted(overlays, key=lambda o: (o["t0"], (o.get("caja") or [0, 0])[1])):
        for g in grupos:
            sol = min(g["t1"], o["t1"]) - max(g["t0"], o["t0"])
            if sol <= 0.6 * min(g["t1"] - g["t0"], o["t1"] - o["t0"]) or bool(g["texto"]) != bool(o.get("texto")):
                continue
            a, b = g["caja"], o["caja"]
            hueco = max(a[1], b[1]) - min(a[3], b[3])
            if hueco <= 0.04 and min(a[2], b[2]) - max(a[0], b[0]) > 0:
                g["caja"] = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]
                g["t0"], g["t1"] = min(g["t0"], o["t0"]), max(g["t1"], o["t1"])
                g["texto"] = (g["texto"] + " / " + o["texto"]) if o.get("texto") else g["texto"]
                break
        else:
            grupos.append({"t0": o["t0"], "t1": o["t1"], "caja": list(o["caja"]), "texto": o.get("texto") or "", "tipo": o.get("tipo")})
    return grupos


def clases_g2a(ref):
    """Grupos del ABC (los que vio Gemini en la 2.ª lectura) con su clase: [{t0,t1,caja,texto,clase}] o [] si no cuadra la cuenta."""
    a, a2 = abc(ref), abc2(ref)
    if not a or not a2:
        return []
    resp = ((a2.get("_meta_segunda_lectura") or {}).get("respuesta") or {}).get("overlays") or []
    gr = agrupar([o for o in a.get("overlays") or [] if o.get("caja")])
    if len(gr) != len(resp):
        return []
    cl = {int(x["id"]): x["clase"] for x in resp}
    for i, g in enumerate(gr):
        g["clase"] = cl.get(i)
    return gr


def caja_roza(a, b):
    return bool(a and b and min(a[2], b[2]) - max(a[0], b[0]) > 0 and min(a[3], b[3]) - max(a[1], b[1]) > 0)


def g2a_de(grupos, g):
    for h in grupos:
        if solape(g, h) > 0 and ((g["texto"] and g["texto"] == h["texto"]) or (not g["texto"] and caja_roza(g["caja"], h["caja"]))):
            return h
    return None


def piloto_overlay(ref, g):
    for o in (piloto(ref) or {}).get("overlays") or []:
        if solape(g, o) > 0 and (caja_roza(g.get("caja"), o.get("caja")) or
                                 (g.get("texto") and o.get("texto") and parecido(g["texto"], o["texto"]) >= 0.5)):
            return o
    return None


def racha_forma(ref, tipo):
    filas = filas_l("gemma_e4b", "formas")
    if not filas:
        return []
    clave = "pF" if tipo == "flecha" else "pC"
    pos = sorted(f["t"] for f in filas[0] if f["ref"] == ref and f.get(clave, 0) >= U_FORMA)
    rachas, cur = [], []
    for t in pos:
        if cur and t - cur[-1] > 1.01:
            rachas.append(cur)
            cur = []
        cur.append(t)
    if cur:
        rachas.append(cur)
    return [r for r in rachas if len(r) >= RACHA_FORMA]


def unidades_overlays(V):
    out_e, out_t = [], []
    cand = candidatos()
    votos_l = {m: voto_overlay_l(m) for m in modelos_l()}
    for ref, ver in V.items():
        T = ver["_T"]
        # sin `tipo` = error de formato de la verdad (R69-f2): fuera, igual que en `sistema_vs_auditoria` (filtra por OVERLAY_TIPO)
        vo = [o for o in ver.get("overlays") or [] if o["t0"] < T and o.get("tipo")]
        grupos = (cand.get(ref) or {}).get("grupos") or []
        g2a = clases_g2a(ref)
        pl = piloto(ref) or {}
        usados_g = set()
        for o in vo:   # U1: cada overlay de la verdad
            votos = {}
            conj = [i for i, g in enumerate(grupos) if solape(g, o) > 0 and o.get("texto") and parecido(g["texto"], o["texto"]) >= 0.5]
            usados_g.update(conj)
            po = next((x for x in pl.get("overlays") or [] if solape(x, o) > 0 and
                       (x.get("tipo") == o["tipo"] or caja_roza(x.get("caja"), o.get("caja")) or not o.get("caja"))), None)
            if pl:
                votos[A_PILOTO] = (po["tipo"] if po else "no lo ve", bool(po), "no overlay")
            gi = None
            if conj:
                gi = max(conj, key=lambda j: parecido(grupos[j]["texto"], o["texto"]))
                g = grupos[gi]
                votos[A_OCR] = ("texto visto", True)
                h = g2a_de(g2a, g)
                if h and h.get("clase"):
                    votos[A_G2A] = (h["clase"], h["clase"] == "edicion", "no overlay")
                for m, vm in votos_l.items():
                    if vm.get((ref, gi)) is not None:
                        votos["L:" + m] = ("edicion" if vm[(ref, gi)] else "imagen", bool(vm[(ref, gi)]), "no overlay")
            elif o.get("texto"):
                votos[A_OCR] = ("no lo ve", False, "no overlay")
            else:   # forma sin texto (flecha, círculo): D no tiene detector; L las busca con `formas`
                h = next((h for h in g2a if not h["texto"] and solape(h, o) > 0 and caja_roza(h["caja"], o.get("caja"))), None)
                if h and h.get("clase"):
                    votos[A_G2A] = (h["clase"], h["clase"] == "edicion", "no overlay")
                if o["tipo"] in ("flecha", "circulo") and filas_l("gemma_e4b", "formas"):
                    hit = any(r[-1] + 1.0 >= o["t0"] - 0.5 and r[0] <= o["t1"] + 0.5 for r in racha_forma(ref, o["tipo"]))
                    votos["L:gemma_e4b"] = ("forma vista" if hit else "no la ve", hit, "no overlay")
            sub = "texto" if conj else ("forma" if not o.get("texto") else "texto_sin_ocr")
            out_e.append(unidad("overlays", ref, o["t0"], o["t1"], o["tipo"] + (f" «{o['texto']}»" if o.get("texto") else ""),
                                votos, subtipo=sub, overlay=o))
            vt = {}
            if po:
                vt[A_PILOTO] = (po["tipo"], po["tipo"] == o["tipo"])
            if gi is not None and grupos[gi].get("tipo"):
                vt[A_OCR] = (grupos[gi]["tipo"], grupos[gi]["tipo"] == o["tipo"])
            if vt:
                out_t.append(unidad("overlays_tipo", ref, o["t0"], o["t1"], o["tipo"], vt, overlay=o))
        for i, g in enumerate(grupos):   # U2: grupos de OCR que la verdad no tiene como overlay
            if i in usados_g or g["t0"] >= T:
                continue
            if any(solape(g, o) > 0 and o.get("texto") and parecido(g["texto"], o["texto"]) >= 0.5 for o in vo):
                continue
            votos = {}
            h = g2a_de(g2a, g)
            if h and h.get("clase"):
                votos[A_G2A] = (h["clase"], h["clase"] != "edicion", "overlay")
            if pl:
                po = piloto_overlay(ref, g)
                votos[A_PILOTO] = (po["tipo"] if po else "no es overlay", not po, "overlay")
            for m, vm in votos_l.items():
                if vm.get((ref, i)) is not None:
                    votos["L:" + m] = ("edicion" if vm[(ref, i)] else "imagen", not vm[(ref, i)], "overlay")
            out_e.append(unidad("overlays", ref, g["t0"], g["t1"], f"no es overlay: «{g['texto'][:40]}»", votos, subtipo="grupo_ocr", grupo=g))
        for x in pl.get("overlays") or []:   # U3: overlays de Gemini sin contraparte en la verdad ni en los grupos del OCR
            if x["t0"] >= T or any(solape(x, o) > 0 for o in vo):
                continue
            if any(solape(x, g) > 0 and (caja_roza(x.get("caja"), g["caja"]) or
                                          (x.get("texto") and parecido(g["texto"], x["texto"]) >= 0.5)) for g in grupos):
                continue
            out_e.append(unidad("overlays", ref, x["t0"], x["t1"], f"no es overlay (Gemini: {x['tipo']}"
                                + (f" «{(x.get('texto') or '')[:50]}»" if x.get("texto") else "") + ")",
                                {A_PILOTO: (x["tipo"], False, "overlay")}, subtipo="extra_gemini", overlay=x))
    return out_e + out_t


# ------------------------------------------------------------------------------------------------------------------ subtítulo
SUB_ATTRS = ["y_centro", "altura_fija", "estilo", "color_caja", "karaoke", "mayusculas"]


def proveedores_sub(ref):
    out = {}
    pl = piloto(ref)
    if pl and pl.get("subtitulo"):
        out[A_PILOTO] = pl["subtitulo"]
    a = jl(BASE / "_paso-A" / f"{ref}.json")
    if a and a.get("subtitulo"):
        out[A_SUB_A] = {k: a["subtitulo"].get(k) for k in ("y_centro", "altura_fija")}
    e = jl(BASE / "_paso-E" / f"{ref}.json")
    if e and e.get("subtitulo"):
        out[A_SUB_E] = {k: e["subtitulo"].get(k) for k in ("y_centro", "altura_fija")}
    for nom, fn in ((A_ESTILO, "04_estilo.json"), (A_ESTILO_W, "04_estilo_windows.json")):
        d = jl(BASE / "_banco" / "A" / fn)
        if d and d.get(ref):
            out[nom] = {k: d[ref].get(k) for k in ("estilo", "color_caja", "karaoke", "mayusculas")}
    sg = jl(BASE / "_sin-gemini" / f"{ref}.json") if (BASE / "_sin-gemini").exists() else None
    if sg and sg.get("subtitulo"):
        out[A_SG] = sg["subtitulo"]
    return out


def unidades_subtitulo(V):
    out = []
    for ref, ver in V.items():
        vs = ver.get("subtitulo") or {}
        if not vs.get("hay"):
            continue
        prov = proveedores_sub(ref)
        for attr in SUB_ATTRS:
            vt = vs.get(attr)
            if vt is None:
                continue
            votos = {}
            for a, d in prov.items():
                va = d.get(attr)
                if va is None:
                    continue
                ok = (abs(va - vt) <= SVA.TOL_Y) if attr == "y_centro" else (va == vt)
                votos[a] = (fmt(va), ok, va)
            out.append(unidad("subtitulo", ref, 0.0, ver["dur_s"], f"{attr}={fmt(vt)}", votos, subtipo=attr, attr=attr))
    return out


# ------------------------------------------------------------------------------------------------------------------ persona
def verdad_md():
    src = (RAIZ / "scripts" / "analisis" / "banco_b_persona.py").read_text(encoding="utf8")
    m = re.search(r"VERDAD_MD\s*=\s*(\[.*?\n\])", src, re.S)
    return ast.literal_eval(m.group(1)) if m else []


def parse_fallos(path):
    """{(ref, k, campo): valor_del_sistema} de un persona*.json del banco B (sólo lo que falló; lo demás coincide con la verdad)."""
    d = jl(path) or {}
    out = {}
    for campo, r in d.items():
        for s in (r or {}).get("fallos") or []:
            m = re.match(r"(\S+)\s+k(\d+)\s+\S+\s+verdad=(\S+)\s+sis=(\S+)(?:\s+yaw=(\S+))?", s)
            if m:
                out[(m.group(1), int(m.group(2)), campo)] = ({"True": True, "False": False, "None": None}.get(m.group(4), m.group(4)), m.group(5))
    return out


def unidades_persona(V):
    out = []
    mp = parse_fallos(BASE / "_banco" / "B" / "persona.json")
    yo = parse_fallos(BASE / "_banco" / "B" / "persona_yolo.json")
    gp = jl(BASE / "_banco" / "C" / "gemma2_persona.json") or {"filas": []}
    gp2 = jl(BASE / "_banco" / "C" / "gemma2_persona2.json") or {"filas": []}
    gmap = {(f["ref"], f["k"]): f for f in gp["filas"]}
    gmap2 = {(f["ref"], f["k"]): f for f in gp2["filas"]}
    for ref, k, campo, val in verdad_md():
        if ref not in V or k >= len(V[ref]["planos"]):
            continue
        p = V[ref]["planos"][k]
        votos, yaw = {}, ""
        for nom, fal in ((A_PERS_MP, mp), (A_PERS_YOLO, yo)):
            if (ref, k, campo) in fal:
                v, yw = fal[(ref, k, campo)]
                if v is not None:
                    votos[nom] = (fmt(v), False, v)
                    if yw and nom == A_PERS_MP:
                        yaw = f"(yaw {yw}, perfil desde 0,30) "
            else:
                votos[nom] = (fmt(val), True)
        g = gmap.get((ref, k))
        if g is not None:
            pr = g.get(campo)
            if campo == "orient":
                pr = None if pr == "espalda" else pr
                pr = plural([pr, (gmap2.get((ref, k)) or {}).get("orient")]) or pr
            if pr is not None:
                ok = (pr == val) or (campo == "orient" and val == "frente" and pr == "diagonal")
                votos["L:gemma_e4b"] = (fmt(pr), ok, pr)
        out.append(unidad("persona", ref, p["t0"], p["t1"], f"{campo}={fmt(val)}", votos, subtipo=campo, k=k, plano=p, detalle_yaw=yaw))
    return out


# ------------------------------------------------------------------------------------------------------------------ cita del .md
def _num(s):
    return float(s.replace(",", "."))


def cita_md(ver, t0, t1, k=None, max_chars=340):
    """Líneas del .md de la verdad (y `no_determinado` del json) que hablan de ese tramo (por tiempo; en persona, también por n.º de plano)."""
    if t1 - t0 > 0.3:
        lo, hi = t0 + 0.1 * (t1 - t0), t1 - 0.1 * (t1 - t0)
    else:
        lo, hi = t0 - 0.3, t1 + 0.3
    pat_s = re.compile(r"(\d+(?:[.,]\d+)?)\s*(?:[-–]\s*(\d+(?:[.,]\d+)?))?\s*s\b")
    out = []
    seccion = 0
    for ln in ver["_md"].splitlines():
        s = ln.strip()
        if not s:
            continue
        mh = re.match(r"^##\s*(\d+)", s)
        if mh:
            seccion = int(mh.group(1))
            continue
        # sólo las secciones que DESCRIBEN el video (1 planos, 2 elementos, 3 subtítulo/transiciones, 6 no determinado):
        # la 4 («errores del sistema») y la 5 (plan nuestro vs referencia) no son verdad
        if s.startswith("#") or seccion in (4, 5):
            continue
        hit = False
        if s.startswith("|"):
            for c in [c.strip() for c in s.strip("|").split("|")][:3]:
                m = re.match(r"^\(?~?(\d+(?:[.,]\d+)?)\s*[-–]\s*~?(\d+(?:[.,]\d+)?)", c)
                if m:
                    a, b = _num(m.group(1)), _num(m.group(2))
                    hit = b >= a and b <= ver["dur_s"] + 1 and a < hi and b > lo
                    break
        else:
            for m in pat_s.finditer(s):
                a = _num(m.group(1))
                b = _num(m.group(2)) if m.group(2) else a
                if b >= a and b - a <= 8 and b <= ver["dur_s"] + 1 and a <= hi and b >= lo:
                    hit = True
                    break
            if not hit and re.search(r"transici|disolv|luz|corte|desenfoq|zoom|aparece|entra|sale", norm_txt(s)):
                hit = any(lo - 0.1 <= _num(m.group(1)) <= hi + 0.1 for m in re.finditer(r"~?(\d{1,3},\d{1,2})(?![\d%x])", s))
        if hit:
            out.append(s)
    for nd in ver.get("no_determinado") or []:
        if k is not None and re.search(rf"\bplano {k + 1}\b", nd):
            out.append("[no_determinado] " + nd)
            continue
        for m in pat_s.finditer(nd):
            a = _num(m.group(1))
            b = _num(m.group(2)) if m.group(2) else a
            if b >= a and b - a <= 8 and a <= hi and b >= lo:
                out.append("[no_determinado] " + nd)
                break
    vistos, res = set(), []
    for s in out:
        if s not in vistos:
            vistos.add(s)
            res.append(s if len(s) <= max_chars else s[:max_chars - 1] + "…")
    return " ¦ ".join(res[:3])


# ------------------------------------------------------------------------------------------------------------------ coherencia INTERNA de la verdad
def coherencia_plano(p):
    av = []
    comp, q = p.get("composicion"), p.get("quien")
    if q == "aroll" and comp not in ("full", None):
        av.append(f"quien=aroll con composicion={comp}")
    if comp in COMPOSICIONES_CON_A_ROLL and q == "aroll":
        av.append(f"{comp} cuenta como broll (README) y está como aroll")
    if p.get("costura") is not None and comp not in ("split_h", "split_v", "apilado"):
        av.append(f"costura con composicion={comp}")
    if p.get("caja") is not None and comp not in ("insert", "pip"):
        av.append(f"caja con composicion={comp}")
    d = norm_txt(p.get("desc", ""))
    if p.get("medio") == "video" and re.search(r"parece foto|foto con zoom|casi quiet|casi fij", d):
        av.append("medio=video pero la desc dice foto/casi quieta")
    if p.get("medio") == "foto" and re.search(r"\bvideo\b|se mueve|movimiento", d):
        av.append("medio=foto pero la desc habla de video/movimiento")
    return av


PERSONA_EN_DESC = re.compile(r"\b(hombre|mujer|medic[oa]|doctor[a]?|anciano|joven|paciente|nuca|oreja|macro|sienes|menton|mejilla|frente(?! a)|rodillas|"
                             r"3d|pixar|render|selfie|espejo|gimnasio|habla|placa|endcard|titulo|titular|boton)\b")


def manos_mixto(V):
    """{(ref, k): {tipo: n}} para los planos de SÓLO MANOS (la desc dice manos y no nombra a una persona) cuando la verdad los etiqueta con
    más de un tipo_imagen: la convención de «manos» no es la misma en todos sus planos."""
    grupo = collections.defaultdict(list)
    for ref, ver in V.items():
        for k, p in enumerate(ver["_planos"]):
            d = norm_txt(p.get("desc", ""))
            if re.search(r"\bmanos?\b", d) and not PERSONA_EN_DESC.search(d) and p.get("tipo_imagen"):
                grupo[p["tipo_imagen"]].append((ref, k))
    if len(grupo) < 2:
        return {}
    dist = {t: len(v) for t, v in grupo.items()}
    return {rk: dist for v in grupo.values() for rk in v}


def coherencia_interna(V):
    """Contradicciones de la verdad CONSIGO MISMA (sin ningún analista): a revisar aunque nadie discrepe."""
    out = []
    mm = manos_mixto(V)
    for ref, ver in V.items():
        for k, p in enumerate(ver["_planos"]):
            for av in coherencia_plano(p):
                out.append({"ref": ref, "t0": p["t0"], "t1": p["t1"], "campo": "plano", "aviso": av, "k": k})
            if (ref, k) in mm:
                out.append({"ref": ref, "t0": p["t0"], "t1": p["t1"], "campo": "tipo", "k": k,
                            "aviso": f"plano de sólo manos («{p['desc'][:45]}») etiquetado «{p['tipo_imagen']}»; los planos de sólo manos de la verdad "
                                     f"llevan {mm[(ref, k)]}"})
        for o in ver.get("overlays") or []:
            if o["t0"] >= ver["_T"]:
                continue
            for p in ver["_planos"]:
                if p.get("composicion") in COMPOSICIONES_CON_A_ROLL and abs(p["t0"] - o["t0"]) <= 0.45 and abs(p["t1"] - o["t1"]) <= 0.45:
                    out.append({"ref": ref, "t0": o["t0"], "t1": o["t1"], "campo": "overlays",
                                "aviso": f"overlay «{o.get('texto') or o['tipo']}» ({o['tipo']}) con la ventana exacta del {p['composicion']} "
                                         f"{p['t0']:.2f}-{p['t1']:.2f}: entra y sale con él = texto DEL insert, no de la edición"})
    return out


# ------------------------------------------------------------------------------------------------------------------ lectura probable
HEDGE = re.compile(r"no se ve claro|no se ve bien|no se determina|dudos|no determin|no se distingue|debil|muy tenue", re.I)


def plano_en(ver, t0, t1):
    best, bo = None, 0.0
    for p in ver["_planos"]:
        o = solape({"t0": t0, "t1": t1 if t1 > t0 else t0 + 0.01}, p)
        if o > bo:
            best, bo = p, o
    return best


def lectura(u, ver, mm=None):
    """Lectura probable SÓLO con datos (cita del .md, tiempos, coherencia con otros campos del mismo plano). -> {clase, razon}.
    clase: error_verdad · convencion_ambigua · error_comun_sistemas · indeterminado."""
    mm = mm or {}
    c, sub, cita = u["campo"], u.get("subtipo"), u.get("cita_md") or ""
    cont, alt = u["analistas_en_contra"], u.get("valor_alternativo")
    p = u.get("plano") or plano_en(ver, u["t0"], u["t1"]) or {}
    desc = norm_txt(p.get("desc", ""))
    hedge = HEDGE.search(cita)

    def R(clase, razon):
        return {"clase": clase, "razon": razon + (" (el .md duda en ese tramo)" if hedge and clase != "error_verdad" else "")}
    if c == "cortes":
        d = u.get("deltas") or {}
        if sub == "corrido":
            ds = sorted(d.values())
            return R("error_verdad", f"los analistas ponen el corte {alt.split()[-1]} ({ds[0]:+.2f}..{ds[-1]:+.2f} s): dentro de un intervalo de la tira a 2 fps (0,5 s); "
                                     "el instante exacto lo dan los detectores.")
        if sub == "sobra":
            tr = [x for x in ver.get("transiciones") or [] if abs(x["t"] - u["t0"]) <= 0.8]
            if tr:
                return R("error_verdad", f"cambio de plano a {u['t0']:.2f} s pegado a la transición anotada ({tr[0]['tipo']} {tr[0]['t']:.2f} s): la verdad anotó la transición y no el corte.")
            pl = plano_en(ver, u["t0"] - 0.2, u["t0"] + 0.2) or {}
            if pl.get("tipo_imagen") in ("endcard", "otro"):
                return R("convencion_ambigua", f"cambio dentro de un plano de placa/endcard ({pl['t0']:.2f}-{pl['t1']:.2f}): la verdad lo toma como un solo plano con elementos que entran.")
            return R("error_verdad", f"{len(cont)} analistas de familias distintas ven un cambio de plano a {u['t0']:.2f} s que la verdad no tiene.")
        return R("error_comun_sistemas", "corte de la verdad que los analistas no ven (plano muy corto o sin salto de color).")
    if c in ("quien", "composicion", "costura", "caja"):
        av = coherencia_plano(p)
        if av:
            return R("convencion_ambigua", "la verdad se contradice sola: " + "; ".join(av) + ".")
        if c == "composicion" and alt in COMPOSICIONES_CON_A_ROLL and u["verdad"] in COMPOSICIONES_CON_A_ROLL:
            return R("convencion_ambigua", f"{u['verdad']} contra {alt}: formatos con a-roll visible que se parecen; la verdad lo decidió a ojo (ver cita).")
        return R("indeterminado", "sin contradicción interna en la verdad; hay que mirar el tramo.")
    if c == "medio":
        if p.get("tipo_imagen") == "endcard":
            return R("convencion_ambigua", f"placa/endcard de {u['t1'] - u['t0']:.2f} s con elementos que entran (la verdad la toma por foto quieta; los analistas miden movimiento: "
                                           "el cambio con el plano anterior cae dentro de un plano de menos de 1 s).")
        if u["verdad"] == "foto":
            return R("error_verdad", "la verdad dice FOTO y ≥2 familias miden movimiento: una tira a 2 fps no ve micro-movimientos / zoom lento.")
        return R("error_comun_sistemas", "la verdad dice VIDEO y ≥2 familias ven imagen quieta (foto con zoom, o movimiento que no se mide).")
    if c == "bn":
        return R("indeterminado", "b/n contra color tenue: ver cita.")
    if c == "tipo":
        comp = p.get("composicion")
        if (u["ref"], u.get("k")) in mm:
            return R("convencion_ambigua", f"la verdad se contradice sola: planos de sólo MANOS («{p.get('desc', '')[:40]}») con tipos {mm[(u['ref'], u.get('k'))]}; "
                                           f"los analistas coinciden en «{alt}».")
        if alt == "persona" and comp in COMPOSICIONES_CON_A_ROLL:
            return R("error_comun_sistemas", f"el plano es {comp}: los analistas ven a la persona del a-roll y no al b-roll (banco_c_region.py ya lo documenta).")
        if alt == "persona" and u["verdad"] == "3d":
            return R("error_comun_sistemas", "render 3D con personajes: los analistas lo leen como persona; el README define 3d = cualquier render 3D.")
        if u["verdad"] == "otro" and alt in ("2d", "3d"):
            return R("convencion_ambigua", f"la verdad usa «otro» para «{p.get('desc', '')[:50]}…» y los analistas coinciden en «{alt}»: «otro» como comodín de la imagen IA.")
        if u["verdad"] in ("2d", "3d") and alt in ("2d", "3d"):
            return R("convencion_ambigua", "2d contra 3d: ilustración con volumen; el README no fija el límite.")
        return R("indeterminado", f"verdad «{u['verdad']}», los analistas coinciden en «{alt}»; la desc de la verdad no lo contradice.")
    if c == "habla":
        return R("indeterminado", "habla contra voz en off sale de la boca; ver cita.")
    if c in ("transiciones", "transiciones_tipo"):
        if sub == "sobra":
            return R("error_verdad", "transición que ≥2 familias ven y la verdad no anotó: una tira a 2 fps no ve destellos ni desenfoques de <0,5 s.")
        if u["verdad"].startswith("disolvencia"):
            return R("error_comun_sistemas", "disolvencia entre renders oscuros: los detectores no la separan de un movimiento suave (README paso B).")
        if "luz" in u["verdad"]:
            return R("convencion_ambigua", "luz contra barra de luz: el mismo destello con dos nombres.")
        return R("indeterminado", "ver cita.")
    if c in ("overlays", "overlays_tipo"):
        for q in ver["_planos"]:
            if q.get("composicion") in COMPOSICIONES_CON_A_ROLL and abs(q["t0"] - u["t0"]) <= 0.45 and abs(q["t1"] - u["t1"]) <= 0.45:
                return R("convencion_ambigua", f"la ventana {u['t0']:.2f}-{u['t1']:.2f} s es la del {q['composicion']} {q['t0']:.2f}-{q['t1']:.2f}: entra y sale con él = texto DEL insert, no overlay de edición.")
        if sub == "extra_gemini":
            return R("convencion_ambigua", "Gemini cuenta texto/botón de una placa o endcard como overlay; la verdad no cuenta el texto de las placas.")
        if sub == "texto_sin_ocr":
            return R("indeterminado", "overlay que la verdad anota y ni Gemini ni el OCR ven (el .md lo marca débil/translúcido): ver cita.")
        if sub == "grupo_ocr":
            return R("convencion_ambigua", "texto de la imagen (lámina, etiqueta, pantalla) que unos analistas toman por overlay.")
        return R("indeterminado", "ver cita.")
    if c == "subtitulo":
        if u.get("attr") == "y_centro":
            return R("convencion_ambigua", "el y del subtítulo cambia por tramo; la verdad guarda un valor dominante y los analistas miden otro promedio.")
        return R("indeterminado", "ver cita.")
    if c == "persona":
        if u.get("subtipo") == "orient" and alt in ("diagonal", "frente", "perfil") and u["verdad"].endswith(("perfil", "frente")):
            return R("convencion_ambigua", f"perfil / diagonal / frente no tienen límite en la verdad (CLAUDE.md: diagonal = «no mira a cámara»); los analistas miden «{alt}» "
                                           f"{u.get('detalle_yaw', '')}contra «{u['verdad'].split('=')[1]}» del .md.")
        return R("indeterminado", "mirada/orientación/postura salen de una frase del .md (VERDAD_MD); ver cita.")
    return R("indeterminado", "")


# ------------------------------------------------------------------------------------------------------------------ resumen y salida
def construir(serie):
    V = cargar_verdad(serie)
    if not V:
        raise SystemExit(f"no hay {serie}-*.json en {BASE}")
    uni = unidades_cortes(V)
    for campo in ("quien", "composicion", "costura", "caja", "medio", "bn", "tipo", "habla"):
        uni += unidades_plano(campo, V)
    uni += unidades_transiciones(V) + unidades_overlays(V) + unidades_subtitulo(V) + unidades_persona(V)
    for u in uni:
        agrega(u)
    return V, uni


def resumen(uni):
    res = {}
    for c in CAMPOS:
        us = [u for u in uni if u["campo"] == c]
        con = [u for u in us if u["n_analistas"] > 0]
        r = {"unidades": len(us), "con_dato": len(con), "sin_dato": len(us) - len(con),
             "0_familias_en_contra": sum(1 for u in con if u["n_familias_en_contra"] == 0),
             "1_familia_en_contra": sum(1 for u in con if u["n_familias_en_contra"] == 1),
             "2+_familias_en_contra": sum(1 for u in con if u["n_familias_en_contra"] >= 2),
             "1_familia_con_3+_analistas": sum(1 for u in con if tier(u) == "B"),
             "algun_analista_en_contra": sum(1 for u in con if u["n_contra_total"] >= 1)}
        subs = collections.defaultdict(lambda: [0, 0, 0])
        for u in con:
            subs[u.get("subtipo") or "-"][min(u["n_familias_en_contra"], 2)] += 1
        r["por_subtipo(0/1/2+)"] = {k: v for k, v in sorted(subs.items())}
        res[c] = r
    return res


def fuerza(u):
    return (-u["n_familias_en_contra"], -u["n_en_contra"], -u["n_contra_total"], u["ref"], u["t0"])


def fallos_familias(uni):
    """Por familia y por analista: cuántos de sus FALLOS contra la verdad están respaldados por OTRA familia (mismo valor alternativo)
    y qué lectura probable tienen (si la verdad se corrigiera, esos fallos pasarían a ser aciertos salvo los `error_comun_sistemas`)."""
    out = {}
    for fam in FAMILIAS_CONTADAS:
        an = collections.defaultdict(lambda: {"fallos": 0, "respaldados_por_otra_familia": 0, "sin_respaldo": 0, "respaldados_por_lectura": collections.Counter()})
        unicos = {"fallos": set(), "respaldados": set(), "respaldados_por_lectura": collections.defaultdict(set)}
        for i, u in enumerate(uni):
            for a, ok in u["_ok"].items():
                if ok is not False or famila_de(a) != fam:
                    continue
                d = an[a]
                d["fallos"] += 1
                unicos["fallos"].add(i)
                resp = any(b != a and famila_de(b) in FAMILIAS_CONTADAS and famila_de(b) != fam and u["_ok"].get(b) is False and
                           mismo_alt(u["campo"], u["_alt"][a], u["_alt"][b]) for b in u["_ok"])
                if resp:
                    d["respaldados_por_otra_familia"] += 1
                    unicos["respaldados"].add(i)
                    cl = (u.get("lectura") or {}).get("clase", "sin_lectura")
                    d["respaldados_por_lectura"][cl] += 1
                    unicos["respaldados_por_lectura"][cl].add(i)
                else:
                    d["sin_respaldo"] += 1
        out[fam] = {"por_analista": {a: dict(v, respaldados_por_lectura=dict(v["respaldados_por_lectura"])) for a, v in sorted(an.items())},
                    "total_pares_analista_unidad": sum(v["fallos"] for v in an.values()),
                    "respaldados_por_otra_familia": sum(v["respaldados_por_otra_familia"] for v in an.values()),
                    "unidades_con_algun_fallo": len(unicos["fallos"]), "unidades_respaldadas": len(unicos["respaldados"]),
                    "unidades_respaldadas_por_lectura": {k: len(v) for k, v in unicos["respaldados_por_lectura"].items()}}
    return out


def patrones(casos):
    """Cuenta de lecturas por (campo, clase) en los casos con lectura."""
    c = collections.Counter((u["campo"], u["lectura"]["clase"]) for u in casos if u.get("lectura") and (tier(u) in ("A", "B") or u.get("coincidencia_cruzada")))
    return [{"campo": k[0], "clase": k[1], "n": n} for k, n in sorted(c.items())]


def limpia(u):
    d = {k: v for k, v in u.items() if not k.startswith("_") and k not in ("plano", "overlay", "grupo", "k", "attr")}
    d["tier"] = tier(u)
    return d


def escribir(serie, V, uni, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    casos = sorted((u for u in uni if u["n_contra_total"] >= 1), key=fuerza)
    mm = manos_mixto(V)
    for i, u in enumerate(casos, 1):
        u["id"] = i
        ver = V[u["ref"]]
        u["cita_md"] = cita_md(ver, u["t0"], u["t1"], k=u.get("k"))
        if tier(u) in ("A", "B") or u.get("coincidencia_cruzada"):
            u["lectura"] = lectura(u, ver, mm)
    res = resumen(uni)
    interna = coherencia_interna(V)
    J = {"serie": serie, "analistas": {a: famila_de(a) for a in sorted({a for u in uni for a in u["analistas"]})},
         "avisos": [f"2.ª lectura de Gemini: el mapa de grupos de OCR no cuadra en {ref}; sin voto G2a ahí" for ref in V
                    if abc2(ref) and not clases_g2a(ref) and (((abc2(ref).get("_meta_segunda_lectura") or {}).get("respuesta") or {}).get("overlays"))
                    and agrupar([o for o in (abc(ref) or {}).get("overlays") or [] if o.get("caja")])],
         "convenciones": {"tol_corte_igual": TOL_IGUAL, "tol_corte_corrido": TOL_CORRIDO, "solape_min_plano": 0.5,
                          "familias_contadas": list(FAMILIAS_CONTADAS),
                          "nota": "familia en contra = analistas suyos en contra >= a favor, en el mayor grupo que da el MISMO valor alternativo; "
                                  "tier A = >=2 familias coincidentes; B = 1 familia con >=3 analistas coincidentes; C = el resto"},
         "resumen": res, "fallos_por_familia": fallos_familias(uni), "patrones": patrones(casos),
         "coherencia_interna_de_la_verdad": interna, "casos": [limpia(u) for u in casos]}
    (out_dir / f"{serie}.json").write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf8")
    (out_dir / f"{serie}.md").write_text(md_tabla(serie, J), encoding="utf8")
    return casos, res


def celda(s, n=70):
    s = (s or "").replace("|", "/").replace("\n", " ")
    return s if len(s) <= n else s[:n - 1] + "…"


def md_tabla(serie, J):
    L = [f"# Discrepancias verdad de prueba vs analistas independientes — {serie}", "",
         "Generado por `scripts/verificar/discrepancias_verdad.py` (sólo texto). Un caso = una unidad donde algún analista discrepa de la verdad. "
         "Familias: G Gemini · L modelos locales · D deterministas. **Tier A** = ≥2 familias que dan el MISMO valor alternativo; **B** = 1 familia con ≥3 "
         "analistas coincidentes; C = resto (sólo en el JSON). ⚠ Los analistas se ajustaron sobre R68: su acuerdo CON la verdad está inflado; su acuerdo "
         "CONTRA ella, no.", "", "## Por campo: unidades con 0 / 1 / ≥2 familias en contra", "",
         "| campo | con dato | 0 | 1 | ≥2 | (1 fam. ≥3 analistas) | sin dato |", "|---|---|---|---|---|---|---|"]
    tot = collections.Counter()
    for c, r in J["resumen"].items():
        L.append(f"| {c} | {r['con_dato']} | {r['0_familias_en_contra']} | {r['1_familia_en_contra']} | {r['2+_familias_en_contra']} | "
                 f"{r['1_familia_con_3+_analistas']} | {r['sin_dato']} |")
        for k in ("con_dato", "0_familias_en_contra", "1_familia_en_contra", "2+_familias_en_contra", "1_familia_con_3+_analistas", "sin_dato"):
            tot[k] += r[k]
    L.append(f"| **total** | {tot['con_dato']} | {tot['0_familias_en_contra']} | {tot['1_familia_en_contra']} | {tot['2+_familias_en_contra']} | "
             f"{tot['1_familia_con_3+_analistas']} | {tot['sin_dato']} |")
    for t, tit in (("A", "Casos fuertes (≥2 familias coincidentes en contra)"), ("B", "Una familia unánime (≥3 analistas) — evidencia media")):
        cs = [c for c in J["casos"] if c["tier"] == t]
        L += ["", f"## {tit}: {len(cs)}", "", "| # | campo | ref | t | verdad | en contra (valor) | a favor | lectura probable |", "|---|---|---|---|---|---|---|---|"]
        for c in cs:
            lec = c.get("lectura") or {}
            contra = ", ".join(c["analistas_en_contra"])
            L.append(f"| {c['id']} | {c['campo']}{('/' + c['subtipo']) if c.get('subtipo') else ''} | {c['ref'][-3:]} | {c['t0']:.2f}-{c['t1']:.2f} | "
                     f"{celda(c['verdad'], 34)} | {c['n_familias_en_contra']}f · {c['n_en_contra']} de {c['n_analistas']} analistas dicen «{celda(c.get('valor_alternativo'), 20)}»: "
                     f"{celda(contra, 80)} | {','.join(c['familias_a_favor']) or '-'} | **{lec.get('clase', '')}**: {celda(lec.get('razon', ''), 190)} |")
    L += ["", "## Citas del .md de la verdad en los casos fuertes (A)", ""]
    for c in [c for c in J["casos"] if c["tier"] == "A"]:
        L.append(f"- **#{c['id']}** {c['campo']} {c['ref'][-3:]} {c['t0']:.2f}-{c['t1']:.2f}: {c.get('cita_md') or '(el .md no dice nada en ese tramo)'}")
    L += ["", "## Fallos de cada familia que otra familia comparte (si la verdad se corrigiera, serían aciertos)", "",
          "| familia | fallos (analista × unidad) | respaldados por otra familia | de esos: lectura | unidades con fallo | unidades respaldadas |", "|---|---|---|---|---|---|"]
    for fam, d in J["fallos_por_familia"].items():
        L.append(f"| {fam} | {d['total_pares_analista_unidad']} | {d['respaldados_por_otra_familia']} | {d['unidades_respaldadas_por_lectura']} | "
                 f"{d['unidades_con_algun_fallo']} | {d['unidades_respaldadas']} |")
    L += ["", "Por modelo local:", ""]
    for a, v in J["fallos_por_familia"]["L"]["por_analista"].items():
        L.append(f"- `{a}`: {v['fallos']} fallos, {v['respaldados_por_otra_familia']} respaldados por otra familia ({v['respaldados_por_lectura']}), {v['sin_respaldo']} sin respaldo")
    if J.get("patrones"):
        L += ["", "## Patrones (lecturas de los casos con coincidencia cruzada)", ""]
        L += [f"- {p['campo']}: {p['clase']} × {p['n']}" for p in J["patrones"]]
    if J["coherencia_interna_de_la_verdad"]:
        L += ["", "## La verdad se contradice sola (sin ningún analista)", ""]
        for x in J["coherencia_interna_de_la_verdad"]:
            L.append(f"- {x['ref'][-3:]} {x['t0']:.2f}-{x['t1']:.2f} ({x['campo']}): {x['aviso']}")
    return "\n".join(L) + "\n"


# ------------------------------------------------------------------------------------------------------------------ muestras
def cuadro(video, t, destino):
    destino.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(t, 0):.3f}", "-i", str(video), "-frames:v", "1", str(destino)],
                       capture_output=True)
    return r.returncode == 0 and destino.exists()


def tiempos_muestra(c):
    t0, t1 = c["t0"], c["t1"]
    if c["campo"] in ("transiciones", "transiciones_tipo"):
        tc = (t0 + t1) / 2
        return [tc - 0.3, tc, tc + 0.3]
    if c["campo"] == "cortes":
        return [t0 - 0.25, t0 + 0.25]
    if c["campo"] == "medio":
        d = t1 - t0
        return [t0 + 0.2 * d, t0 + 0.8 * d]
    return [(t0 + t1) / 2]


GLOSA = {  # palabras del sistema -> castellano simple (para las preguntas a Leandro)
    "persona": "una persona", "pov": "cámara en primera persona, se ven manos u objetos desde los ojos de quien filma", "producto": "primer plano del producto",
    "3d": "render 3D", "2d": "ilustración 2D", "otro": "imagen hecha con IA u otra cosa", "placa": "placa gráfica con texto", "selfie": "selfie",
    "aroll": "la persona que habla, sola en cuadro", "broll": "otra imagen, no la persona hablando sola", "full": "pantalla completa",
    "split_h": "pantalla dividida arriba y abajo", "split_v": "pantalla dividida izquierda y derecha", "insert": "recuadro sobre la persona hablando",
    "pip": "persona chica recortada sobre una imagen", "apilado": "dos imágenes apiladas", "foto": "foto quieta", "video": "se mueve",
    "habla": "habla con la boca", "vo": "voz en off, no mueve la boca", "perfil": "de lado", "diagonal": "a tres cuartos", "frente": "de frente",
    "sello": "sello", "rotulo": "rótulo", "cartel": "cartel", "boton": "botón", "globo": "globo de diálogo", "flecha": "flecha", "circulo": "círculo",
}
AMIGABLE = {"gemini_piloto": "Gemini", "gemini_2a_lectura": "Gemini (2.ª lectura)", "L:gemma_26b": "Gemma 26B", "L:gemma_e4b": "Gemma E4B",
            "L:qwen25vl": "Qwen2.5-VL", "L:qwen3vl8b": "Qwen3-VL", "banco_A_medio_diff": "el medidor de movimiento", "paso_E_movimiento": "el medidor de movimiento 2",
            "transiciones_B": "el detector de transiciones", "detector_cortes_B": "el detector de cortes", "ocr_texto": "el lector de texto (OCR)",
            "persona_mediapipe": "el medidor de cara", "persona_yolo": "el medidor de pose", "habla_boca": "el medidor de boca",
            "banco_B_geometria": "el medidor de geometría", "banco_A_bn_hsv": "el medidor de color", "banco_A_estilo": "el medidor de estilo",
            "banco_A_estilo_windows": "el medidor de estilo 2", "paso_A_ocr_sub": "el lector del subtítulo", "paso_E_ocr_sub": "el lector del subtítulo 2"}


def gl(x):
    x = str(x).split("=")[-1].strip("«» ")
    return f"«{x}» ({GLOSA[x]})" if x in GLOSA else f"«{x}»"


def pregunta(c):
    """Pregunta cerrada en castellano simple para Leandro (A = lo que dijo Claude, B = lo que dicen los sistemas)."""
    camp, sub, v, alt = c["campo"], c.get("subtipo"), c["verdad"], c.get("valor_alternativo")
    quien = " y ".join(AMIGABLE.get(a, a.replace("L:", "")) for a in c["analistas_en_contra"])
    quien = quien[:1].upper() + quien[1:]
    tc = (c["t0"] + c["t1"]) / 2
    if camp.startswith("transiciones"):
        v = v.split()[0]
    if camp == "cortes":
        if sub == "corrido":
            return f"Claude puso el corte de plano en {c['t0']:.2f} s; {quien} lo ponen {alt}. ¿Cuándo cambia el plano? A) en {c['t0']:.2f} s B) {alt}"
        if sub == "sobra":
            return f"Claude no anotó ningún corte aquí; {quien} ven uno en {c['t0']:.2f} s. ¿Cambia el plano entre la foto 'antes' y la 'después'? A) no, es el mismo plano B) sí, es otro plano"
        return f"Claude anotó un corte en {c['t0']:.2f} s que {quien} no ven. ¿Cambia el plano entre 'antes' y 'después'? A) sí B) no"
    if camp in ("quien", "composicion", "tipo", "habla", "overlays_tipo", "transiciones_tipo"):
        return f"Claude anotó {gl(v)}; {quien} dicen {gl(alt)}. ¿Qué es? A) {gl(v)} B) {gl(alt)}"
    if camp == "medio":
        return f"Claude dijo {gl(v)}; {quien} dicen {gl(alt)}. Mirá las dos fotos: ¿la imagen se mueve? A) es una foto quieta B) es un video que se mueve"
    if camp == "bn":
        return f"Claude dijo blanco y negro = {v}; {quien} dicen {alt}. ¿El plano es blanco y negro? A) sí B) no, tiene color"
    if camp == "transiciones":
        if sub == "sobra":
            return f"Claude no anotó ninguna transición en {tc:.2f} s; {quien} ven una. ¿Hay un efecto (destello, desenfoque o mezcla) entre 'antes', 'durante' y 'despues'? A) no, es un corte seco B) sí, hay efecto"
        return f"Claude anotó «{v}»; {quien} no la ven. ¿Hay un efecto (mezcla, destello) entre 'antes', 'durante' y 'despues'? A) sí, hay efecto B) no, es un corte seco"
    if camp == "overlays":
        if sub in ("texto", "texto_sin_ocr"):
            return f"Claude anotó {v} como algo que PONE la edición encima; {quien} no lo ven así. ¿Se ve ese texto/sello en la foto? A) sí, lo puso la edición B) no se ve, o es parte de la imagen"
        if sub == "forma":
            return f"Claude anotó {v}; {quien} no lo ven igual. ¿Hay una marca dibujada (flecha o círculo) encima del video? A) sí B) no"
        return f"Claude NO anotó {v}; {quien} dicen que sí es un overlay. ¿Es texto o gráfico puesto por la edición? A) no, es parte de la imagen o de la placa B) sí, lo puso la edición"
    if camp == "persona":
        if sub == "orient":
            return f"Claude dijo que la persona está {gl(v)}; {quien} dicen {gl(alt)}. ¿Cómo está? A) {gl(v)} B) {gl(alt)}"
        if sub == "mirada":
            return f"Claude dijo que {'mira' if v.endswith('sí') else 'NO mira'} a cámara; {quien} dicen lo contrario. ¿Mira a cámara? A) {'sí' if v.endswith('sí') else 'no'} B) {'no' if v.endswith('sí') else 'sí'}"
        return f"Claude dijo {v}; {quien} dicen {alt}. A) {v} B) {alt}"
    return f"Claude dijo {gl(v)}; {quien} dicen {gl(alt)}. A) Claude B) los sistemas"


def muestras(casos, V, d, max_n):
    d.mkdir(parents=True, exist_ok=True)
    fuertes = [c for c in casos if tier(c) == "A"][:max_n]
    serie = fuertes[0]["ref"].split("-")[0] if fuertes else ""
    L = [f"# Disputas {serie}: Claude contra los sistemas", "",
         "Cada caso: dos o más sistemas de familias distintas (Gemini, modelos locales, medidores) coinciden entre sí y NO con lo que anotó Claude "
         "(la verdad de prueba). Las fotos están en esta carpeta, con nombre `NN-jjX-campo-<segundo>s.png`. Elegí A o B en cada caso y escribilo al final.", ""]
    for c in fuertes:
        ref = c["ref"]
        nombres = []
        for t in tiempos_muestra(c):
            t = min(max(t, 0.0), V[ref]["dur_s"] - 0.05)
            f = d / f"{c['id']:02d}-{ref.split('-')[-1]}-{c['campo']}-{t:.2f}s.png"
            if cuadro(VIDEOS / f"{ref}.mp4", t, f):
                nombres.append(f.name)
        L.append(f"{c['id']:02d} · {ref.split('-')[-1]} · {c['t0']:.2f} s · {pregunta(c)}  (fotos: {', '.join(nombres) or 'sin fotos'})")
    L += ["", "Mis respuestas (completá con A o B): " + " ".join(f"{c['id']:02d}=_" for c in fuertes)]
    (d / "LEEME.md").write_text("\n".join(L) + "\n", encoding="utf8")
    return fuertes


def main(argv):
    ap = argparse.ArgumentParser(description="Discrepancias entre la verdad de prueba y analistas independientes de familias distintas.")
    ap.add_argument("--serie", default="R68")
    ap.add_argument("--out", default=str(BASE / "_discrepancias"))
    ap.add_argument("--muestras", default=None, help="carpeta donde sacar 1-3 cuadros por caso fuerte (ffmpeg) + LEEME.md")
    ap.add_argument("--max-muestras", type=int, default=25)
    a = ap.parse_args(argv)
    V, uni = construir(a.serie)
    casos, res = escribir(a.serie, V, uni, Path(a.out))
    nA, nB = sum(1 for c in casos if tier(c) == "A"), sum(1 for c in casos if tier(c) == "B")
    print(f"{a.serie}: {len(uni)} unidades · {len(casos)} con algún analista en contra · {nA} fuertes (≥2 familias coincidentes) · {nB} de una familia unánime")
    for c, r in res.items():
        print(f"  {c:18s} dato {r['con_dato']:4d} | 0 fam {r['0_familias_en_contra']:4d} | 1 fam {r['1_familia_en_contra']:3d} | ≥2 fam {r['2+_familias_en_contra']:3d}")
    if a.muestras:
        fs = muestras(casos, V, Path(a.muestras), a.max_muestras)
        print(f"muestras: {len(fs)} casos en {a.muestras}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
