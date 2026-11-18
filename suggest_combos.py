#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""suggest_combos.py — PROPONE qué fragmentos del audio merecen un COMBO, desde un transcript
por palabra. Hermano de `suggest_broll.py`, con la misma filosofía: es el punto de partida para
no arrancar de cero, y se ajusta a mano lo justo.

⛔ EL ORDEN DE DECISIÓN NO SE INVIERTE: primero el FRAGMENTO a enfatizar, después el combo
([[combos-dependen-del-fragmento]]). Un combo REEMPLAZA a la transcripción y ocupa el cuadro, así
que ponerlo sobre el fragmento equivocado no es un adorno de más: es tapar lo que importaba.

EL CRITERIO, derivado de cruzar los 8 combos de v3 contra el audio dicho:
  · LLEVA combo la frase que **se sostiene sola como titular**. Las ocho de v3 lo hacen.
  · NO llevan: los conectores, la elaboración descriptiva, y **las enumeraciones** — las tres de
    v3 quedaron afuera. Tiene mecanismo: una lista de tres necesitaría tres combos o uno amontonado.
    La enumeración se escucha; no se lee.
  · UN DATO POR ARGUMENTO, no todos los datos: v3 dejó pasar «1 in 2 companies switched providers»
    0,5 s después del bloque de datos C03+C04. El tercero seguido ya no enfatiza, satura.

⚠ EL TEST DEL TITULAR NO SE AUTOMATIZA. El script propone por forma —número, pregunta, cuantificador
universal, palabra de marca, cierre— y descarta por forma. Leer cada candidato y preguntarse si,
sacado del video, se sostiene: eso lo hace una persona.

    python suggest_combos.py <transcript.json> [--marca "superpower,connection"] [--dur 53.9]
"""
import argparse, json, re, sys, unicodedata
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")

# --- lo que HACE candidato a un fragmento (medido en v3) ---
# ⚠ SIN «one»/«uno» sueltos: «one of the main strategies» no es un dato, es una enumeración
# encubierta, y entraba como combo de número. El dígito y el «%» son la señal confiable; los
# ordinales quedan porque el ranking SÍ es un dato («the FIRST reason they stay with a vendor»).
# …y sin «double»/«triple»: «double down on» es un modismo, no una cantidad — la misma familia que
# «one of». Lo que queda son cardinales explícitos y ordinales de ranking.
NUM = {"two","three","four","five","six","seven","eight","nine","ten","half","first","second",
       "third","dos","tres","cuatro","cinco","seis","siete","ocho","nueve",
       "diez","mitad","primero","primera"}
UNIV = {"everyone","everybody","everything","nobody","nothing","anyone","always","never","all",
        "todos","todo","nadie","nada","siempre","nunca","cualquiera"}
DIF  = {"cant","cannot","wont","unlike","only","replicate","reemplaza","reemplazar","ningun",
        "ninguna","puede","imposible"}
# --- lo que lo DESCARTA ---
CONECTOR = {"because","so","and","but","then","porque","entonces","asi","pero","y","despues"}

FAMILIA_TPL = {
 "pregunta":     "la pregunta que abre — escalera, y la palabra clave cierra el combo",
 "dato":         "el número, GRANDE. Si no hay nadie en cuadro va en PLACA con tipeo",
 "marca":        "el concepto de marca — itálica serif con slide, SIEMPRE (nunca seca, nunca tipeo)",
 "categorica":   "la afirmación categórica — zigzag, dos bloques en diagonal",
 "diferenciador":"el diferenciador — zigzag; el contraste es el argumento",
 "cierre":       "el cierre — espejo del hook: mismo plano, misma estructura, la palabra afirmada",
}
# prioridad cuando hay que recortar: el hook, la marca y el cierre son la columna de la pieza
PRIOR = {"cierre": 4, "pregunta": 4, "marca": 4, "dato": 3, "diferenciador": 2, "categorica": 2}

MIN_DUR, MAX_DUR = 1.0, 3.8      # medidos en v3
# …y el tope de PALABRAS, que es el que de verdad decide si entra en el cuadro: los ocho combos de
# v3 van de 2 a 9 palabras (mediana 5). Un fragmento de 11 sale en 6 líneas y deja de ser un combo
# —es un párrafo tapando la mitad de abajo—, aunque dure menos de 3,8 s.
MAX_PAL = 9
DATO_VENTANA = 8.0               # s: después de un bloque de dato, el dato siguiente se suprime
TOPE_COBERTURA = 0.35            # v3 = 31 %


# El ancla de recorte de la casa y cómo la oye Whisper. NO es contenido: es un marcador de fin
# ([[corte-ancla-recorte]]). Sin sacarla, el selector la propone DENTRO de un combo y la palabra
# «Corte» termina impresa en el cuadro — que es peor que un subtítulo mal, porque el combo es grande.
# 12-11: QUÉ es ancla = `scripts/comun/ancla.py` (UNA regla; «courting/cording/quarting» viven ahí).
sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts"))
from comun.ancla import es_ancla  # noqa: E402

def load(p):
    j = json.load(open(p, encoding="utf-8"))
    ws = j["words"] if isinstance(j, dict) and j.get("words") else j
    out = []
    for w in ws:
        t = (w.get("t") or w.get("text") or w.get("word") or "").strip()
        if t: out.append({"t": t, "s": float(w.get("s", w.get("start", 0))),
                          "e": float(w.get("e", w.get("end", 0)))})
    # se saca sólo si está en las DOS últimas palabras: «courting» es una palabra real del inglés
    # y en el medio de una frase puede ser contenido de verdad.
    while out and len(out) > 2 and es_ancla(out, len(out) - 1):
        out.pop()
    return out


def oraciones(W):
    """Corta por fin de oración. El fragmento de un combo puede ser MEDIA oración (C03/C04 de v3
    parten una sola frase larga en dos combos), así que después se subdivide por cláusula."""
    out, cur = [], []
    for w in W:
        cur.append(w)
        if re.search(r"[.?!]$", w["t"]):
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out


def clasificar(frag, marca):
    txt = " ".join(w["t"] for w in frag)
    pal = [re.sub(r"[^\w%]", "", norm(w["t"])) for w in frag]
    if any(p and p in marca for p in pal): return "marca"
    if txt.rstrip().endswith("?"): return "pregunta"
    # UN AÑO NO ES UN DATO: «2026 is hiring people» entraba como estadística. El dígito es la señal
    # confiable para una cifra, no para una fecha.
    def cifra(p):
        if "%" in p: return True
        if p in NUM: return True
        m = re.fullmatch(r"\d+", p)
        if not m: return bool(re.search(r"\d", p))
        return not (len(p) == 4 and 1900 <= int(p) <= 2100)
    if any(cifra(p) for p in pal): return "dato"
    if any(p in UNIV for p in pal): return "categorica"
    if any(p in DIF for p in pal): return "diferenciador"
    return None


def es_enumeracion(frag):
    """3+ tramos separados por coma, o una cadena de relativos («who… who… who…»).
    Las tres enumeraciones de v3 quedaron fuera de combo: una lista no se lee, se escucha."""
    txt = " ".join(w["t"] for w in frag)
    if txt.count(",") >= 2: return True
    rel = len(re.findall(r"\b(who|that|which|que|quien)\b", norm(txt)))
    return rel >= 3


def es_conector(frag):
    pal = [re.sub(r"[^\w]", "", norm(w["t"])) for w in frag]
    return len(pal) <= 6 and pal and pal[0] in CONECTOR


def sin_conector(frag):
    """Le saca al fragmento la CLÁUSULA CONECTORA de adelante. El combo real de v3 empieza en
    «everyone can do almost everything», no en «Because in the era of AI, everyone…»: el conector
    ubica, no enfatiza, y el combo tapa la transcripción — gastarlo en un «because» es perderlo.
    Sólo corta si queda fragmento suficiente después de la coma."""
    pal = [re.sub(r"[^\w]", "", norm(w["t"])) for w in frag]
    if not pal or pal[0] not in CONECTOR: return frag
    for i, w in enumerate(frag[:-2]):
        if w["t"].endswith(",") and i < len(frag) - 3:
            resto = frag[i+1:]
            if resto[-1]["e"] - resto[0]["s"] >= MIN_DUR: return resto
            break
    return frag


def partir(frag):
    """Si el fragmento pasa MAX_DUR, se parte en la coma/cláusula más cercana al medio —
    así sale el par C03+C04 en vez de un combo de 6,6 s que no entra en el cuadro."""
    d = frag[-1]["e"] - frag[0]["s"]
    if (d <= MAX_DUR and len(frag) <= MAX_PAL) or len(frag) < 6: return [frag]
    cortes = [i for i, w in enumerate(frag[:-2]) if w["t"].endswith(",")] or \
             [i for i, w in enumerate(frag) if MIN_DUR < w["e"] - frag[0]["s"] < d - MIN_DUR]
    if not cortes: return [frag]
    medio = frag[0]["s"] + d / 2
    k = min(cortes, key=lambda i: abs(frag[i]["e"] - medio))
    return partir(frag[:k+1]) + partir(frag[k+1:])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("transcript")
    ap.add_argument("--marca", default="", help="palabras del concepto de marca, separadas por coma")
    ap.add_argument("--dur", type=float, default=0)
    a = ap.parse_args()
    W = load(a.transcript)
    if not W: sys.exit("transcript sin palabras")
    dur = a.dur or W[-1]["e"]
    marca = {norm(x.strip()) for x in a.marca.split(",") if x.strip()}

    cands, descartes = [], []
    ors = oraciones(W)
    for i, o in enumerate(ors):
        if es_enumeracion(o):
            # RESCATE DEL CONCEPTO DE MARCA. Una enumeración se descarta entera… salvo cuando
            # ARRANCA con la palabra de marca: ahí el énfasis está en esa primera cláusula y la
            # lista es lo que viene detrás. «Yours, your hours, your meetings, your goals» es el
            # título de la pieza sepultado en una enumeración — descartarlo entero pierde el
            # fragmento más importante del video.
            cab = []
            for w in o:
                cab.append(w)
                if w["t"].endswith(","): break
            pal = {re.sub(r"[^\w]", "", norm(w["t"])) for w in cab}
            if marca & pal and len(cab) < len(o):
                # …y si la cláusula de marca es UNA palabra, no alcanza para un combo (el mínimo
                # medido es 1,0 s): se le antepone la oración anterior, que es su setup.
                # «Yours,» dura 0,40 s sola; con su setup es «I work for one company. Yours.» —
                # 1,70 s, y es literalmente el título de la pieza.
                blo = cab
                if cab[-1]["e"] - cab[0]["s"] < MIN_DUR and i > 0:
                    prev = ors[i-1]
                    if not any(abs(c["t0"] - prev[0]["s"]) < 0.05 for c in cands) and \
                       cab[-1]["e"] - prev[0]["s"] <= MAX_DUR:
                        blo = prev + cab
                if blo[-1]["e"] - blo[0]["s"] >= MIN_DUR - 0.15:
                    cands.append({"t0": round(blo[0]["s"], 2), "t1": round(blo[-1]["e"], 2),
                                  "familia": "marca",
                                  "dice": " ".join(w["t"] for w in blo).rstrip(",")})
                    descartes.append(("la lista, sin su cabeza", o[len(cab):])); continue
            descartes.append(("enumeración", o)); continue
        if es_conector(o):
            descartes.append(("conector", o)); continue
        for fr in partir(sin_conector(o)):
            if fr[-1]["e"] - fr[0]["s"] < MIN_DUR - 0.15: continue
            fam = clasificar(fr, marca)
            if i == len(ors) - 1 and fam in (None, "marca", "diferenciador", "categorica"):
                fam = "cierre"
            if not fam:
                descartes.append(("sin peso propio", fr)); continue
            cands.append({"t0": round(fr[0]["s"], 2), "t1": round(fr[-1]["e"], 2),
                          "familia": fam, "dice": " ".join(w["t"] for w in fr)})

    # UN DATO POR ARGUMENTO — pero el BLOQUE es de DOS, no de uno. v3 puso C03+C04 pegados (89 %
    # de compradores + la primera razón: 6,6 s seguidos) y recién dejó pasar el TERCERO, que caía
    # 0,5 s después. Con el tope en uno, este script mataba C04, que es un combo real.
    fin_dato, en_bloque, keep = -99, 0, []
    for c in sorted(cands, key=lambda x: x["t0"]):
        if c["familia"] == "dato":
            contiguo = fin_dato > 0 and c["t0"] - fin_dato < DATO_VENTANA
            en_bloque = en_bloque + 1 if contiguo else 1
            if en_bloque > 2:
                descartes.append(("3er dato seguido — satura", c)); continue
            fin_dato = c["t1"]
        keep.append(c)

    # tope de cobertura: se recorta por prioridad, no por orden de aparición
    keep.sort(key=lambda x: (-PRIOR.get(x["familia"], 1), x["t0"]))
    fin, cob = [], 0.0
    for c in keep:
        d = c["t1"] - c["t0"]
        if (cob + d) / dur <= TOPE_COBERTURA or PRIOR.get(c["familia"], 1) >= 4:
            fin.append(c); cob += d
    fin.sort(key=lambda x: x["t0"])

    for c in fin: c["combo"] = FAMILIA_TPL[c["familia"]]
    out = Path(a.transcript).parent / "combos_plan.json"
    json.dump({"dur": round(dur, 2), "n": len(fin), "cobertura_pct": round(100 * cob / dur),
               "plan": fin}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    print(f"\n# COMBOS PROPUESTOS — {len(fin)} en {dur:.1f}s "
          f"({60*len(fin)/dur:.1f}/min · {round(100*cob/dur)}% del video)  -> {out.name}")
    print(f"  referencia v3: 8,9/min · 31 % · combo de 1,0 a 3,8 s\n")
    for c in fin:
        print(f"  {c['t0']:5.1f}-{c['t1']:5.1f} ({c['t1']-c['t0']:.1f}s) [{c['familia']:<13}] «{c['dice'][:58]}»")
        print(f"          → {c['combo']}")
    if descartes:
        print(f"\n  descartados ({len(descartes)}):")
        for m, fr in descartes[:10]:
            d = fr["dice"][:52] if isinstance(fr, dict) else (" ".join(w["t"] for w in fr)[:52] if fr else "")
            print(f"    [{m:<24}] «{d}»")
    print("\n  ⚠ EL TEST FINAL LO HACÉS VOS: leé cada fragmento SIN el video. Si no se sostiene "
          "solo como titular, sacalo — el script propone por forma, no entiende el argumento.")


if __name__ == "__main__":
    main()
