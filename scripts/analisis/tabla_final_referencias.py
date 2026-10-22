# -*- coding: utf-8 -*-
"""tabla_final_referencias.py — tabla de una tanda (sistema sin Gemini contra la verdad), PLANOS y CARTELES primero (Leandro: son
«absolutamente fundamentales»), con la corrida previa al lado. Suma las métricas de `sistema_vs_auditoria.medir` y agrega las de
PERSONA que la verdad de R70/R71 anota en texto libre (ánimo, mirada, orientación, postura, toma): plano de la verdad -> plano del
sistema con mayor solape. El tono de la imagen no se puntúa: la verdad no lo anota.

Uso (.venv-voz, PYTHONUTF8=1):
    python scripts/analisis/tabla_final_referencias.py R71 <dir_sistema> [--previo <dir>] [--verdad analisis/verdad-referencias] [--json out]
"""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
import sistema_vs_auditoria as SVA  # noqa: E402

ORDEN = [("cortes_R", "planos: límites encontrados (R)"), ("cortes_P", "planos: límites de más (P)"),
         ("overlays", "carteles R"), ("overlays_P", "carteles P"),
         ("ap_R", "aperturas R"), ("ap_P", "aperturas P"), ("ap_tipo", "apertura tipo"),
         ("trans_R", "transiciones R"), ("trans_P", "transiciones P"), ("trans_tipo", "transición tipo"),
         ("composicion", "composición"), ("quien", "quién (habla/VO)"), ("medio", "medio"), ("tipo", "tipo de imagen"),
         ("manos_desc", "manos: objeto+acción"),
         ("p_animo", "persona: ánimo"), ("p_mirada", "persona: mirada"), ("p_orient", "persona: orientación"),
         ("p_postura", "persona: postura"), ("p_toma", "toma (selfie/espejo)"),
         ("sub_estilo", "subtítulo estilo"), ("sub_y", "subtítulo altura"), ("sub_fija", "subtítulo fija"),
         ("estructura", "estructura (b-roll hasta)")]
ANIMO_KW = {"serio": ("serio", "concentr", "ceno", "explica", "didact"), "preocupado": ("preocup", "inquiet", "agobi"),
            "dolorido": ("dolor", "molest", "agobi"), "cansado": ("cansad", "desvel", "agobi", "no puede dormir"),
            "frustrado": ("frustr", "molest"), "resignado": ("resign",), "tranquilo": ("tranquil", "seren", "calma", "relaj",
                                                                                     "didact", "descans", "dormid"),
            "sonriente": ("sonri", "feliz"), "aliviado": ("alivi", "calma", "relaj")}


def plano_txt(s):
    s = unicodedata.normalize("NFKD", str(s or "").lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def postura_de(s):
    t = plano_txt(s)
    for k, rx in (("acostado", r"acostad|reclinad|durmiendo"), ("sentado", r"sentad"), ("de_pie", r"de pie|caminando")):
        if re.search(rx, t):
            return k
    return None


def cargar_sis(d, fn):
    for p in (Path(d) / fn, Path(d) / fn.split("-", 1)[-1]):
        if p.exists():
            return json.loads(p.read_text(encoding="utf8"))
    return None


def persona(sis, ver, M):
    for k in ("p_animo", "p_mirada", "p_orient", "p_postura", "p_toma"):
        M.setdefault(k, [0, 0])
    T = ver.get("auditado_hasta_s") or 1e9
    sp = sis.get("planos") or []
    for q in ver.get("planos") or []:
        if q["t0"] >= T or not sp:
            continue
        s = max(sp, key=lambda p: min(p["t1"], q["t1"]) - max(p["t0"], q["t0"]))
        if min(s["t1"], q["t1"]) - max(s["t0"], q["t0"]) < 0.5 * (q["t1"] - q["t0"]):
            continue
        pe = s.get("persona") or {}
        if q.get("animo"):
            M["p_animo"][1] += 1
            M["p_animo"][0] += bool(pe.get("animo")) and any(w in plano_txt(q["animo"]) for w in ANIMO_KW.get(pe["animo"], ()))
        mv = q.get("mirada_a_camara", q.get("mira_a_camara"))
        if mv is not None and q.get("tipo_imagen") in ("persona", "habla_a_camara"):
            M["p_mirada"][1] += 1
            M["p_mirada"][0] += pe.get("mirada") is not None and bool(pe.get("mirada")) == bool(mv)
        if q.get("orientacion"):
            cl = lambda o: "frente" if o == "frente" else ("no_mira" if o in ("perfil", "no_mira_a_camara") else o)  # noqa: E731
            M["p_orient"][1] += 1
            M["p_orient"][0] += cl(s.get("orientacion") or pe.get("orientacion")) == cl(q["orientacion"])
        if postura_de(q.get("postura")):
            M["p_postura"][1] += 1
            M["p_postura"][0] += pe.get("postura") == postura_de(q["postura"])
        if q.get("toma") or s.get("toma"):
            M["p_toma"][1] += 1
            M["p_toma"][0] += q.get("toma") == s.get("toma")


def medir_tanda(tanda, d, verdad, refs_sin_verdad=()):
    tot, fallos = {}, {}
    for fv in sorted(Path(verdad).glob(f"{tanda}-*.json")):
        sis = cargar_sis(d, fv.name)
        if sis is None:
            continue
        ver = json.loads(fv.read_text(encoding="utf8"))
        M = SVA.medir(sis, json.loads(json.dumps(ver)))
        P = {}
        persona(sis, ver, P)
        for k, _ in ORDEN:
            if k in M:
                a, b = M[k]["num"], M[k]["den"]
                fallos.setdefault(k, []).extend(f"{fv.stem[-3:]} {x}" for x in M[k]["fallos"][:6])
            else:
                a, b = P.get(k, [0, 0])
            t = tot.setdefault(k, [0, 0])
            t[0] += a
            t[1] += b
    return tot, fallos


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda")
    ap.add_argument("sistema")
    ap.add_argument("--previo")
    ap.add_argument("--verdad", default=str(RAIZ / "analisis" / "verdad-referencias"))
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    nue, fal = medir_tanda(a.tanda, a.sistema, a.verdad)
    pre = medir_tanda(a.tanda, a.previo, a.verdad)[0] if a.previo else {}
    print(f"| {a.tanda} | hoy | previo |\n|---|---|---|")
    for k, nom in ORDEN:
        c = lambda t: f"{t[0]}/{t[1]}" if t and t[1] else "—"  # noqa: E731
        print(f"| {nom} | {c(nue.get(k))} | {c(pre.get(k))} |")
    if a.json:
        Path(a.json).parent.mkdir(parents=True, exist_ok=True)
        Path(a.json).write_text(json.dumps({"hoy": nue, "previo": pre, "fallos": fal}, ensure_ascii=False, indent=1), encoding="utf8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
