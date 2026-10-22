# -*- coding: utf-8 -*-
"""guion_desde_crudo.py — el GUIÓN de una grabación en crudo, sacado del propio crudo (sin guión escrito).

    .venv-voz/Scripts/python.exe scripts/crudo/guion_desde_crudo.py <PROYECTO> F1 [F2 …] [--marca mentra]
                                 [--contra <guion aprobado.md>] [--sin-escucha]
    (.venv-voz: la 2ª escucha usa Gemini — el python del sistema no trae truststore/google-genai)

2ª ESCUCHA (default): Gemini oye cada oración que queda en su tramo y corrige SOLO palabras mal oídas por Whisper
(«convivilo», «Y no están así»); se acepta si se parece ≥ 75 % a lo de Whisper (si reescribió, se descarta).

Leandro 03-10: «simplemente darte un video en crudo y lo editas como te parezca» · «quiero que lo hagas vos sin que
yo tenga que decirte dónde y cómo». En FOUNDER R2 el guión «sale de la transcripción, tomando la ÚLTIMA toma
completa de cada frase; afuera los arranques abandonados» se escribía a mano (y Leandro lo aprobó): acá es un script.

ENTRADA  <PROYECTO>/../<PROYECTO>-CRUDOS/transcripts/FN.json   (de `tomas_founder.py <P> FN --transcribir`: Whisper
         medium SIN arrastre de contexto; con arrastre alucina repeticiones)
SALIDA   guiones/<PROYECTO>/guion-<proyecto>.md   `## FN · auto «…» (m:ss)` + `**HOOK** — …` `**CUERPO** — …`
         `**CTA** — …` (el formato que lee `tomas_founder.py`) + `guiones/<PROYECTO>/_guion_auto.json` (cada oración:
         queda o sale, y por qué).
CRITERIO (las reglas de la casa, nada a mano)
  · oraciones = cortes en . ? ! o «...» (Whisper marca así la toma abandonada) o pausa ≥ PAUSA_S;
  · REPETIDA (`reglas/FOUNDER-GRABACION-REAL.md` §3, Leandro 01-10: «queda SIEMPRE el ÚLTIMO intento»): una oración
    cuyo arranque reaparece en una de las 3 siguientes (≥ 70 % de los primeros 8 tokens, o ≥ 75 % de ella contenida en
    la siguiente) es un intento previo → sale;
  · ARRANQUE ABANDONADO: < 4 tokens cortado o charla de grabación («de vuelta», «otra vez», «corto»…) → sale;
  · MARCA mal oída: «mientras» + gotero/gotas/sublingual/fórmula en las 4 siguientes → «Mentra» (`--marca`);
  · HOOK = primeras oraciones hasta ≥ HOOK_S de voz (máx. 3) — FOUNDER: hook ≥ 7-8 s; CTA = desde la 1ª oración del
    último 40 % con «link / enlace / abajo / tocá / probá / comprá / aprovechá / así que»; CUERPO = el resto.
`--contra <md>`: compara con un guión aprobado (verdad de prueba) y dice cuánto coincide por sección.
"""
import argparse
import json
import re
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[2]
PAUSA_S = 1.2
HOOK_S = 7.0
META = re.compile(r"^(de vuelta|otra vez|de nuevo|corto|perdon|perdón|arranco de nuevo|una mas|una más|ahi va|ahí va|bueno)\b", re.I)
CTA = re.compile(r"\b(link|enlace|abajo|toca|tocá|proba|probá|compra|comprá|aprovecha|aprovechá|asi que|así que)\b", re.I)
PRODUCTO = {"gotero", "gotas", "gotitas", "sublingual", "formula", "fórmula", "suplemento"}


def norm(t):
    t = unicodedata.normalize("NFD", (t or "").lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9 ]+", " ", t).split()


def palabras(js):
    d = json.loads(Path(js).read_text(encoding="utf-8"))
    ws = d["words"] if isinstance(d, dict) and "words" in d else [w for s in d.get("segments", []) for w in s.get("words", [])]
    return [{"t": (w.get("text") or w.get("word") or "").strip(), "s": w["start"], "e": w["end"]} for w in ws
            if (w.get("text") or w.get("word") or "").strip()]


def oraciones(ws):
    out, cur = [], []
    for i, w in enumerate(ws):
        cur.append(i)
        fin = re.search(r"(\.\.\.|…|[.?!])[\"»”]?$", w["t"])
        pausa = i + 1 < len(ws) and ws[i + 1]["s"] - w["e"] >= PAUSA_S
        if fin or pausa or i == len(ws) - 1:
            txt = " ".join(ws[j]["t"] for j in cur)
            cortada = bool(re.search(r"(\.\.\.|…)$", w["t"])) or (pausa and not fin)
            out.append({"i0": cur[0], "i1": cur[-1], "texto": txt, "cortada": cortada, "s": ws[cur[0]]["s"], "e": w["e"]})
            cur = []
    return out


def es_intento_previo(a, b):
    """¿la oración a es un intento anterior de b? (arranque que reaparece, o a contenida casi entera en b)"""
    ta, tb = norm(a["texto"]), norm(b["texto"])
    if len(ta) < 3 or len(tb) < 3: return False
    n = min(8, len(ta), len(tb))
    if SequenceMatcher(None, ta[:n], tb[:n], autojunk=False).ratio() >= 0.7: return True
    m = sum(x.size for x in SequenceMatcher(None, ta, tb, autojunk=False).get_matching_blocks())
    return m / len(ta) >= 0.75


def corregir_marca(txt, marca):
    if not marca: return txt
    toks = txt.split(" ")
    for k, tok in enumerate(toks):
        if norm(tok) == ["mientras"] and any(norm(x) and norm(x)[0] in {norm(p)[0] for p in PRODUCTO} for x in toks[k + 1:k + 5]):
            toks[k] = marca.capitalize() + ("," if not tok.endswith(",") else ",")
    return re.sub(r",\s*,", ",", " ".join(toks))


CONECTOR = {"pero", "y", "que", "porque", "entonces", "o", "ni", "para", "como", "si", "aunque", "mientras"}


def limpiar(txt, cortada=False):
    txt = re.sub(r"\s+", " ", txt).strip()
    txt = re.sub(r"(\.\.\.|…)$", "", txt).strip()
    if cortada:   # «…recuperaron algo de control, pero...» + oración nueva: el conector colgado no se dijo de corrido
        toks = txt.split(" ")
        while len(toks) > 3 and norm(toks[-1]) and norm(toks[-1])[0] in CONECTOR: toks.pop()
        txt = " ".join(toks).rstrip(",;:")
    if txt and not re.search(r"[.?!]$", txt): txt += "."
    return txt[:1].upper() + txt[1:]


def derivar(ws, marca, video=None):
    ors = oraciones(ws)
    for k, o in enumerate(ors):
        o["queda"], o["por"] = True, ""
        if META.match(" ".join(norm(o["texto"]))) and len(norm(o["texto"])) <= 4:
            o["queda"], o["por"] = False, "charla de grabación"
            continue
        sig = [p for p in ors[k + 1:k + 4]]
        rep = next((p for p in sig if es_intento_previo(o, p)), None)
        if rep is not None:
            o["queda"], o["por"] = False, f"intento previo de «{rep['texto'][:40]}…» (queda el último)"
        elif o["cortada"] and len(norm(o["texto"])) < 4:
            o["queda"], o["por"] = False, "arranque abandonado"
    qs = [o for o in ors if o["queda"]]
    for o in qs: o["final"] = limpiar(corregir_marca(o["texto"], marca), o["cortada"])
    if video: derivar.cambios = escuchar(video, qs)
    # secciones
    t_ini = qs[0]["s"] if qs else 0
    hook = []
    for o in qs:
        if len(hook) < 3 and (not hook or sum(x["e"] - x["s"] for x in hook) < HOOK_S): hook.append(o)
        else: break
    resto = qs[len(hook):]
    corte = int(len(resto) * 0.6)
    k_cta = next((k for k, o in enumerate(resto) if k >= corte and CTA.search(o["final"])), None)
    cuerpo, cta = (resto[:k_cta], resto[k_cta:]) if k_cta is not None else (resto, [])
    return ors, hook, cuerpo, cta


ESCUCHA = """Sos transcriptor. En este video habla una persona en español rioplatense. Te paso oraciones que transcribió
Whisper, cada una con su tramo de tiempo. Escuchá CADA tramo y devolvé el texto EXACTO que se dice ahí.
Reglas: corregí SOLO palabras mal oídas (p. ej. «convivilo» → «convivirlo» si se dice así). NO cambies el orden, NO
agregues ni quites palabras que no se digan, NO corrijas la gramática ni el estilo del hablante, NO juntes ni partas
oraciones. Nombres: la marca es «Mentra»; vocabulario: gotero sublingual, ginkgo, melisa, selenio, B6, B9, B12, D3,
tinnitus, zumbido, pitido, 2x1. Números como se dicen en cifras (5000, 60, 15).
Respondé SOLO JSON: {"oraciones": [{"k": <número>, "texto": "<lo que se dice>", "cambios": ["<antes → después>", …]}]}
ORACIONES:
"""


def escuchar(video, qs):
    """2ª escucha con Gemini (sin tokens de Claude): corrige las palabras que Whisper oyó mal en las oraciones que
    quedan. Guarda: sólo se acepta si se parece ≥ 75 % a lo de Whisper (si no, Gemini reescribió: se descarta)."""
    sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
    import gemini
    lista = "\n".join(f"{k} [{o['s']:.1f}-{o['e']:.1f} s] {o['final']}" for k, o in enumerate(qs))
    r = gemini.preguntar([{"video": Path(video), "fps": 1}, ESCUCHA + lista], modelo=gemini.MEDIDO, timeout=600,
                         media_resolution="LOW", temperatura=0)
    j = r["json"] if isinstance(r["json"], dict) else {}
    cambios = []
    for x in j.get("oraciones", []):
        k = x.get("k")
        if not isinstance(k, int) or not (0 <= k < len(qs)) or not x.get("texto"): continue
        nuevo = limpiar(str(x["texto"]))
        sim = SequenceMatcher(None, norm(qs[k]["final"]), norm(nuevo), autojunk=False).ratio()
        if nuevo != qs[k]["final"] and sim >= 0.75:
            cambios.append({"k": k, "antes": qs[k]["final"], "despues": nuevo, "sim": round(sim, 2), "gemini": x.get("cambios")})
            qs[k]["final"] = nuevo
        elif sim < 0.75:
            cambios.append({"k": k, "descartado": nuevo, "sim": round(sim, 2)})
    print(f"   2ª escucha ({r['modelo']}, {r['seg']:.0f} s): {sum(1 for c in cambios if 'despues' in c)} oraciones corregidas"
          + (f", {sum(1 for c in cambios if 'descartado' in c)} descartadas por reescribir" if any('descartado' in c for c in cambios) else ""))
    for c in cambios:
        if "despues" in c: print(f"     {c['k']}: " + "; ".join(c.get("gemini") or []) )
    return cambios


def comparar(md, pieza, secciones):
    txt = Path(md).read_text(encoding="utf-8")
    m = re.search(rf"^## {pieza}\b.*?(?=^## F\d|\Z)", txt, re.S | re.M)
    if not m: return None
    ver = {s: " ".join(re.findall(rf"^\*\*{s}\*\* — (.+)$", m.group(0), re.M)) for s in ("HOOK", "CUERPO", "CTA")}
    out = {}
    for s in ("HOOK", "CUERPO", "CTA"):
        a, b = norm(ver[s]), norm(" ".join(o["final"] for o in secciones[s]))
        out[s] = round(SequenceMatcher(None, a, b, autojunk=False).ratio(), 3)
    a, b = norm(" ".join(ver.values())), norm(" ".join(o["final"] for s in secciones.values() for o in s))
    out["TODO"] = round(SequenceMatcher(None, a, b, autojunk=False).ratio(), 3)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("proyecto"); ap.add_argument("piezas", nargs="+")
    ap.add_argument("--marca", default="mentra"); ap.add_argument("--contra")
    ap.add_argument("--sin-escucha", action="store_true", help="sin la 2ª escucha de Gemini (default: con)")
    a = ap.parse_args()
    P = Path(a.proyecto).resolve(); C = P.parent / (P.name + "-CRUDOS")
    gdir = RAIZ / "guiones" / P.name; gdir.mkdir(parents=True, exist_ok=True)
    md = [f"# {P.name} — guión sacado del CRUDO (automático, `scripts/crudo/guion_desde_crudo.py`)", "",
          "> Última toma completa de cada frase; afuera intentos previos, arranques abandonados y charla de grabación.",
          "> Es habla real: va como se dijo (no se corrige el copy, sólo la marca mal oída).", ""]
    log = {}
    for pz in a.piezas:
        ws = palabras(C / "transcripts" / f"{pz}.json")
        derivar.cambios = []
        ors, hook, cuerpo, cta = derivar(ws, a.marca, None if a.sin_escucha else C / f"{pz}.mp4")
        dur = ws[-1]["e"] - ws[0]["s"] if ws else 0
        titulo = " ".join((hook[0]["final"] if hook else "").split()[:6])
        md += [f"## {pz} · auto «{titulo}…» ({int(dur // 60)}:{int(dur % 60):02d})"]
        for nom, sec in (("HOOK", hook), ("CUERPO", cuerpo), ("CTA", cta)):
            if sec: md.append(f"**{nom}** — " + " ".join(o["final"] for o in sec))
        md.append("")
        log[pz] = {"oraciones": [{"s": round(o["s"], 2), "e": round(o["e"], 2), "texto": o["texto"], "queda": o["queda"],
                                  "por": o["por"], "final": o.get("final")} for o in ors], "escucha": derivar.cambios}
        sale = [o for o in ors if not o["queda"]]
        print(f"== {pz}: {len(ors)} oraciones · quedan {len(ors) - len(sale)} · salen {len(sale)} · "
              f"HOOK {len(hook)} ({sum(o['e'] - o['s'] for o in hook):.1f} s) · CUERPO {len(cuerpo)} · CTA {len(cta)}")
        for o in sale: print(f"   sale {o['s']:6.2f}-{o['e']:6.2f} «{o['texto'][:60]}» — {o['por']}")
        if a.contra:
            c = comparar(a.contra, pz, {"HOOK": hook, "CUERPO": cuerpo, "CTA": cta})
            if c: print(f"   contra el guión aprobado: " + " · ".join(f"{k} {v:.0%}" for k, v in c.items()))
    dst = gdir / f"guion-{P.name.lower()}.md"
    dst.write_text("\n".join(md), encoding="utf-8")
    (gdir / "_guion_auto.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"→ {dst}")


if __name__ == "__main__":
    main()
