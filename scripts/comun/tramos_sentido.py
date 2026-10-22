# -*- coding: utf-8 -*-
"""tramos_sentido.py — TRAMOS DE SENTIDO: la unidad a la que se pegan b-roll, presets, textos y zooms (Leandro 10-10).

    python scripts/comun/tramos_sentido.py <TANDA> <pieza> [--json] [--sin-ajustes]
    python scripts/comun/tramos_sentido.py R74 ad2              → «No compres mentra | si no querés volver ~ a dormir…»
    from tramos_sentido import tramos                           → {"words", "bordes", "tramos"}

Un tramo es una unidad de SENTIDO, no de silencio (editor de retoques, plan `~/.claude/plans/no-se-si-un-goofy-goblet.md`):
  · el artículo / posesivo / demostrativo va pegado a su sustantivo (nunca borde después de «el», «la», «mi»…)
  · `que / para / porque / si` (y cuando, aunque, entonces…) CIERRAN el tramo anterior: borde ANTES de ellos
  · `y / pero / de / con / sin` ABREN tramo: borde permitido antes, nunca después
  · coma (o ; :) con sentido cierra aunque la voz no pare
  · pausa de voz dentro de una idea NO corta (sólo suma un poco); corte de toma suma mucho (un preset no lo cruza)
  · 2-6 palabras, ≤34 letras · número pegado a su sustantivo · nombres compuestos (Ginkgo Biloba, Mentra Labs) no se parten
  · fin de oración (. ? ! …) siempre es borde
Se resuelve con programación dinámica por oración: costo por tramo (largo) + costo por borde (gramática, coma, voz).
Cada borde dice si cae en SILENCIO (coincide con un borde de voz de `tramos_minipausa.bordes`) o EN PLENA VOZ (entre
dos palabras sin pausa): ahí el corte va al hueco entre palabras y el editor avisa.

AJUSTES de Leandro (clic entre dos palabras en el editor): `Downloads/<T>/_editor/ajustes_tramos.json`
  {"<pieza>": {"partir": [i, …], "unir": [i, …]}}   i = índice de la palabra TRAS la cual cae el borde.
`partir` fuerza borde, `unir` lo prohíbe. `aplicar_editor.py` los copia acá y los suma a
`scripts/comun/tramos_sentido_correcciones.jsonl` (con el texto alrededor) para afinar la regla después.
Sólo LEE; sin GPU.
"""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.path.insert(0, str(EDIC / "scripts" / "cerebro"))

MIN_PAL, MAX_PAL, MAX_LETRAS = 2, 6, 34
CORRECCIONES = EDIC / "scripts" / "comun" / "tramos_sentido_correcciones.jsonl"

# nunca borde DESPUÉS de estas (se pegan a lo que sigue)
PEGADAS = set("""el la los las un una unos unas lo al del mi mis tu tus su sus nuestro nuestra nuestros nuestras
este esta estos estas ese esa esos esas aquel aquella cada otro otra otros otras todo toda todos todas
a ante bajo con contra de desde en entre hacia hasta para por sin sobre tras según
y e o u ni pero que si porque como cuando donde aunque mientras sino
me te se le les nos os no muy tan más menos
puede pueden podés voy vas va vamos van""".split())     # (verbo + infinitivo: «le puede pasar», «voy a dejar»)
# «debajo de la lengua», «algo de todo eso»: nunca borde entre estas y el «de» que sigue
ANTES_DE = set("debajo encima antes después cerca lejos adentro dentro fuera delante detrás además algo nada mucho poco".split())
# borde ANTES de estas = cierra el tramo anterior (bonus fuerte)
CIERRAN = {"que": 2.0, "para": 2.0, "porque": 2.4, "si": 2.2, "cuando": 2.0, "aunque": 2.2, "mientras": 1.8,
           "entonces": 1.8, "donde": 1.4, "sino": 1.6}
# borde ANTES de estas = abre tramo (bonus suave)
ABREN = {"y": 0.9, "e": 0.9, "pero": 1.6, "de": 0.5, "con": 0.8, "sin": 0.8, "o": 0.7, "ni": 0.7, "como": 0.6,
         "a": 0.3, "en": 0.4, "por": 0.5, "hasta": 0.6, "desde": 0.6}
NUMEROS = set("""uno una dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis
veinte treinta cuarenta cincuenta sesenta setenta ochenta noventa cien ciento doscientos trescientos quinientos mil
millones medio media""".split())
COMPUESTOS = {("mentra", "labs"), ("ginkgo", "biloba"), ("envío", "gratis"), ("dos", "por"), ("por", "uno"),
              ("mesita", "de"), ("de", "luz"), ("página", "oficial"), ("sitio", "oficial")}
_PUNT = '"«»“”\'()¿¡'


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def norm(t):
    return t.strip(_PUNT + ".,;:!?…").lower()


def letras(txt):
    return len(re.sub(r"[^\wáéíóúüñÁÉÍÓÚÜÑ ]", "", txt).strip())


def es_numero(t):
    n = norm(t)
    return bool(re.fullmatch(r"\d[\d.,x]*", n)) or n in NUMEROS


def fin_oracion(t):
    return t.rstrip('"»”)\'').endswith((".", "?", "!", "…"))


def _mayus(t):
    s = t.lstrip(_PUNT)
    return bool(s) and s[0].isupper()


def costo_borde(W, i, voz, proper):
    """Costo de poner borde tras W[i] (negativo = conviene). None = prohibido."""
    a, b = W[i]["text"], W[i + 1]["text"]
    na, nb = norm(a), norm(b)
    if a.rstrip().endswith((",", ";", ":")):
        c = -3.0                                             # la coma con sentido manda sobre la gramática
    else:
        if na in PEGADAS and not (na in ("más", "menos") and i > 0 and es_numero(W[i - 1]["text"])):
            return None                                     # («y cinco más | que…»: ahí «más» cierra)
        if es_numero(a) and (nb not in CIERRAN and nb not in ABREN):   # «siete activos», «60 días», «cinco más»
            return None
        if na in ANTES_DE and nb == "de":
            return None
        if (na, nb) in COMPUESTOS or (na in proper and nb in proper):
            return None
        if _mayus(a) and _mayus(b) and i > 0 and not fin_oracion(W[i - 1]["text"]):
            return None                                     # nombre compuesto con mayúsculas
        c = 1.0                                             # costo base de partir
        c -= CIERRAN.get(nb, 0.0) or ABREN.get(nb, 0.0)
        if b.lstrip().startswith(('"', "«", "“")):
            c -= 1.2                                        # se abre una cita
    v = voz.get(i)
    if v:
        if v["tipo"] == "corte":
            c -= 2.5
        else:
            c -= 0.4 + (0.5 if (v["hi"] - v["lo"]) >= 0.28 else 0.0)
    return c


def costo_tramo(W, a, b, sola):
    n = b - a + 1
    L = letras(" ".join(w["text"] for w in W[a:b + 1]))
    c = abs(n - 3.5) * 0.15
    if n < MIN_PAL and not sola:
        c += 4.0
    if n > MAX_PAL:
        c += 3.0 + 1.0 * (n - MAX_PAL)
    if L > MAX_LETRAS:
        c += 3.0 + 0.2 * (L - MAX_LETRAS)
    return c


def _oraciones(W):
    out, a = [], 0
    for i, w in enumerate(W):
        if fin_oracion(w["text"]) or i == len(W) - 1:
            out.append((a, i))
            a = i + 1
    return out


def segmentar(W, voz=None, proper=(), partir=(), unir=()):
    """W = [{text, s, e}] · voz = {i: {lo, hi, tipo}} · → set de índices i con borde tras W[i] (incluye fines de oración)."""
    voz = voz or {}
    proper = {norm(x) for x in proper}
    partir, unir = set(partir), set(unir)
    cortes = set()
    for a, b in _oraciones(W):
        sola = a == b
        best = {a - 1: (0.0, None)}                         # best[j] = costo hasta W[j] con borde tras j
        for j in range(a, b + 1):
            opts = []
            for k in range(max(a - 1, j - 12), j):          # tramo W[k+1..j]
                if k not in best:
                    continue
                if any(x in partir for x in range(k + 1, j)):
                    continue                                # un borde forzado no puede quedar adentro
                if k >= a:
                    if k in unir:
                        continue
                    cb = -5.0 if k in partir else costo_borde(W, k, voz, proper)
                    if cb is None:
                        cb = 50.0                           # prohibido: sólo si no queda otra
                else:
                    cb = 0.0
                opts.append((best[k][0] + cb + costo_tramo(W, k + 1, j, sola), k))
            if opts:
                best[j] = min(opts)
        j = b
        while j is not None and j >= a:
            cortes.add(j)
            j = best[j][1]
    return {i for i in cortes if i < len(W) - 1}


def _proper(T, p):
    try:
        job = json.loads((_dlx(T) / p / "edit" / "job.json").read_text(encoding="utf-8"))
        return [x for x in job.get("proper", []) if isinstance(x, str)]
    except Exception:  # noqa: BLE001
        return []


def ajustes_de(T, p):
    f = _dlx(T) / "_editor" / "ajustes_tramos.json"
    try:
        return json.loads(f.read_text(encoding="utf-8")).get(p) or {}
    except Exception:  # noqa: BLE001
        return {}


def tramos(T, p, ajustes=None, W=None, voz_bordes=None, vo=False):
    """→ {"words": [...], "bordes": [{i, t, lo, hi, tipo, silencio, motivo}], "tramos": [{i0, i1, t0, t1, texto, letras,
    oracion}]}. Tiempos de SALIDA (los de `linea_tiempo.palabras`). `vo=True` (11-10): pieza VO sobre b-roll (storyboard)."""
    if W is None or voz_bordes is None:
        import tramos_minipausa as TM
        W, voz_bordes, _ = TM.bordes(T, p, vo=vo, W=W)
    voz = {b["i"]: b for b in voz_bordes}
    aj = ajustes if ajustes is not None else ajustes_de(T, p)
    cortes = segmentar(W, voz, _proper(T, p), aj.get("partir", ()), aj.get("unir", ()))
    B = []
    for i in sorted(cortes):
        a, b = W[i]["text"], W[i + 1]["text"]
        v = voz.get(i)
        if fin_oracion(a):
            motivo = "oración"
        elif i in set(aj.get("partir", ())):
            motivo = "Leandro"
        elif a.rstrip().endswith((",", ";", ":")):
            motivo = "coma"
        elif norm(b) in CIERRAN:
            motivo = f"cierra «{norm(b)}»"
        elif norm(b) in ABREN:
            motivo = f"abre «{norm(b)}»"
        elif v and v["tipo"] == "corte":
            motivo = "corte de toma"
        else:
            motivo = "largo"
        if v:
            lo, hi = float(v["lo"]), float(v["hi"])
        else:
            lo, hi = float(W[i]["e"]), float(W[i + 1]["s"])
        B.append({"i": i, "t": round((lo + hi) / 2, 3), "lo": round(lo, 3), "hi": round(hi, 3),
                  "tipo": v["tipo"] if v else "plena_voz", "silencio": bool(v), "motivo": motivo})
    T_ = []
    a, orac = 0, 0
    bi = {b["i"] for b in B}
    for i, w in enumerate(W):
        if i in bi or i == len(W) - 1:
            txt = " ".join(x["text"] for x in W[a:i + 1])
            T_.append({"i0": a, "i1": i, "t0": W[a]["s"], "t1": W[i]["e"], "texto": txt, "letras": letras(txt),
                       "oracion": orac})
            a = i + 1
        if fin_oracion(w["text"]):
            orac += 1
    return {"words": [{"i": i, "text": w["text"], "s": w["s"], "e": w["e"]} for i, w in enumerate(W)],
            "bordes": B, "tramos": T_,
            "voz": [{"i": b["i"], "lo": round(float(b["lo"]), 3), "hi": round(float(b["hi"]), 3), "tipo": b["tipo"]}
                    for b in voz_bordes]}


def texto_marcado(r):
    """«a b | c d ~ e f ¶ …»: | borde en silencio · ~ borde en plena voz · ¶ fin de oración."""
    bi = {b["i"]: b for b in r["bordes"]}
    out = []
    for w in r["words"]:
        out.append(w["text"])
        b = bi.get(w["i"])
        if b:
            out.append("¶" if b["motivo"] == "oración" else ("|" if b["silencio"] else "~"))
    return " ".join(out)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--sin-ajustes", action="store_true", help="ignora los ajustes de Leandro (regla pura)")
    a = ap.parse_args()
    r = tramos(a.tanda, a.pieza, ajustes={} if a.sin_ajustes else None)
    if a.json:
        print(json.dumps(r, ensure_ascii=False))
        return
    n = len(r["tramos"])
    pv = sum(1 for b in r["bordes"] if not b["silencio"])
    largos = [t for t in r["tramos"] if len(t["texto"].split()) > MAX_PAL or t["letras"] > MAX_LETRAS]
    print(f"## {a.tanda}/{a.pieza} · {n} tramos · {pv} bordes en plena voz (~) · {len(largos)} tramos largos")
    print(texto_marcado(r))
    for t in largos:
        print(f"  largo: «{t['texto']}» ({len(t['texto'].split())} pal., {t['letras']} letras)")


if __name__ == "__main__":
    main()
