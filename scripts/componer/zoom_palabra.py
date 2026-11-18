# -*- coding: utf-8 -*-
"""zoom_palabra.py — zoom ANCLADO A LO QUE SE DICE: cada tramo entra EN la palabra que lo justifica y dura esa idea.
P6a rehecho 17-11 (Leandro rechazó los zooms alternados cada 0,7 s: «spameaba mucho el recurso») → regla
reglas/TRANSICIONES-RITMO-SONIDO.md § «ZOOM = LO QUE SE DICE, nunca ritmo ni cantidad». Sin palabra ancla = sin zoom.

    python -P scripts/componer/zoom_palabra.py <edit/>                               anclas de _edicion.json[adN].zoom_palabra
    python -P scripts/componer/zoom_palabra.py <edit/> --ancla "nunca más" --ancla "Mentra#2" [--tipo seco] [--f 1.12] [--dura efimero]
    python -P scripts/componer/zoom_palabra.py <edit/> --sugerir                     SÓLO imprime candidatas (nunca escribe)
    opciones: --out X.json (default <edit>/zooms.json) · --probar (imprime los tramos, no escribe)
    después, como siempre:  python -P scripts/componer/zoom_tramos.py <edit/> <edit>/zooms.json --aplicar

ANCLAS (las elige quien LEYÓ el guión; la herramienta nunca elige sola):
  _edicion.json[adN].zoom_palabra: [{"por": "<palabras TEXTUALES>", "tipo": "seco"|"progresivo"|"seguir", "f": 1.07-1.17,
                                     "dura": "efimero"|"frase", "n": <ocurrencia, sólo si el texto se repite>}]
  (defaults tipo seco · f 1,12 · dura efimero; «Mentra#2» = "n": 2). --ancla pisa a _edicion.json.
  "seguir" (P6b, el recorte sigue la cara; Leandro 17-11: también por palabra): f 1,0-techo (default 1,16; techo default 1,3 =
  zoom_tramos.TECHO_SEGUIR, el gotero en cuadro; "techo" del ancla 1,0-2,0) y TODO otro parámetro del ancla (`saltos_en:
  [{"por", "f"}]` = escalones EN palabras, ancla, techo, tol…) pasa TAL CUAL a zooms.json; los aplica zoom_tramos. Acá (XC 17-11,
  fix 3: lo que zoom_tramos cortaba recién en el paso fx, ahora al anclar): cada `saltos_en` con "por" («texto#n» = n-ésima vez
  DENTRO del tramo; repetido sin #n → ERROR con las candidatas) y f 1,0-techo · "deriva"/"saltos" (escala por RELOJ) → ERROR.
  Búsqueda en timeline.json `words`, normalizada (minúscula, sin tildes ni puntuación). No está o está más de una vez sin "n"
  → ERROR con las candidatas (nunca adivina). Sin anclas → no escribe nada.
TRAMO: t0 = arranque de la 1.ª palabra − 1 cuadro · t1 = fin de la última (efímero, ≤ 3 palabras) o fin de la ORACIÓN que la
  contiene (frase: hasta «.» «?» «!» «…»). A la grilla de cuadros. Esquema de zoom_tramos.py (docstring l.10-16) +
  "por": "<palabras>", "dura", "_por": "zoom_palabra". progresivo = 1,00 → f a lo largo del tramo y vuelve en seco en t1 (zoom_tramos).
DÓNDE (sólo a-roll FULL; mismos datos que zoom_tramos / huecos_broll): [0, out_end − prefijo_s] menos `huecos_broll.cobertura`
  (split · PIP · fondo · cutaway · insert full · placas), los INSERTS (compose.json —aun chicos: van horneados en av_nosubs y el
  zoom los agrandaría—, inserts_detras.json, cards/insert_oido/post_fx de `huecos_broll.eventos`) y los zooms que ya están; partido
  en cada corte (`cortes_aroll.cortes`) y `cortes_forzados` (job.json y _edicion.json[adN]). La 1.ª palabra bajo b-roll/insert →
  ERROR. Un tramo que cruza un corte o un b-roll se RECORTA ahí (corte a la grilla; borde de b-roll = su t, el que mira
  zoom_tramos) y si queda < 0,4 s → ERROR.
FUSIÓN: los zooms ajenos NO se tocan (se esquivan y se avisa; sin "por" → aviso de la regla 17-11); los de este script
  (`_por` "zoom_palabra") se regeneran → re-correr es idempotente.
FRENO ANTI-SPAM (no es cuota): dos zooms a < 2 s → AVISO. Escala: nunca < 1,0 (gate aroll_escala).
--sugerir: cifras · negaciones fuertes · dolor/producto (regex `preferidas` de scripts/comun/decisiones/keywords.json, la de P2a) ·
  revelaciones · remates (oración ≤ 3 palabras) · preguntas cortas; con su tiempo, la oración y si cae en a-roll full.
Pedido para el cableado (coordinador): `_edicion.json[adN].zoom_palabra` (arriba). Test: scripts/verificar/test_zoom_palabra.py.
Exit: 0 ok (también «sin anclas») · 2 error de ancla o de entrada (no escribe nada).
"""
import argparse
import contextlib
import copy
import io
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
for _d in (AQUI.parent / "verificar", AQUI.parent / "comun"):
    if str(_d) not in sys.path:
        sys.path.insert(0, str(_d))
import cortes_aroll as CA  # noqa: E402
import huecos_broll as HB  # noqa: E402
import anclas as AN  # noqa: E402  (fix 7 XC 17-11: anclas compartidas — norm · ocurrencias · contexto · resolver · ErrorAncla)

POR = "zoom_palabra"
F_MIN, F_MAX, F_DEF = 1.07, 1.17, 1.12
TECHO_SEGUIR = 1.3                              # = zoom_tramos.TECHO_SEGUIR (P6b v2 17-11: gotero entero en cuadro; test_cableado_xc J)
F_SEGUIR = (1.0, TECHO_SEGUIR, 1.16)            # seguir: 1,0-techo (nunca < 1,0: aroll_escala); el ancla puede traer "techo" 1,0-2,0
RELOJ = ("deriva", "saltos")                     # escala por reloj / en los cortes: rechazadas (Leandro 17-11 «ZOOM = LO QUE SE DICE»)
TIPOS = ("seco", "progresivo", "seguir")
PROPIAS = {"por", "n", "tipo", "f", "dura", "t0", "t1", "_por"}   # el resto del ancla pasa tal cual (saltos_en, deriva, …)
TRAMO_MIN = 0.4        # s: menos que esto no se lee como zoom (y roza micro_plano 0,3)
EFIMERO_MAX = 3        # palabras
CERCA_S = 2.0          # s: dos zooms más cerca → AVISO de spam
INS = ("insert", "card", "post_fx insert_")      # etiquetas de huecos_broll.eventos que son inserts (pares «X» / «X fin»)
ENTREGABLE = ("insert oído", "post_fx")          # ésas están en tiempo del entregable (se les resta el prefijo)
FIN_ORACION = (".", "?", "!", "…")
PUNT = ".,¿?¡!:;\"“”«»…()[]'"                    # = keywords_auto.PUNT (P2a)
KEYWORDS = AQUI.parent / "comun" / "decisiones" / "keywords.json"
NUMEROS = {"dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once", "doce", "quince", "veinte",
           "treinta", "cuarenta", "cincuenta", "sesenta", "setenta", "ochenta", "noventa", "cien", "ciento", "mil", "millon",
           "millones", "medio", "mitad", "doble", "triple", "porciento"}
NEGACIONES = {"nunca", "jamas", "nadie", "nada", "ningun", "ninguna", "ninguno", "tampoco", "basta"}
REVELA = {"secreto", "verdad", "resulta", "descubri", "entendi", "clave", "realmente", "posta", "sabias"}
EPS = 1e-6


ErrorAncla = AN.ErrorAncla
limpio, norm, ocurrencias, contexto = AN.limpio, AN.norm, AN.ocurrencias, AN.contexto


def lee(p, default):
    p = Path(p)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def fin_oracion(txt):
    return str(txt or "").strip().rstrip('"”\'»').endswith(FIN_ORACION)


def ventanas_insert(E, pre):
    """[(t0, t1, qué)] de todo insert de la pieza, en tiempo del a-roll."""
    out = [(float(i["t0"]), float(i["t1"]), "insert compose") for i in lee(E / "compose.json", {}).get("inserts") or []]
    out += [(float(i["t0"]), float(i["t1"]), "insert detrás") for i in lee(E / "inserts_detras.json", {}).get("inserts") or []]
    with contextlib.redirect_stdout(io.StringIO()):          # sus avisos (presets sin resolver) no son de acá
        ev, _anim = HB.eventos(E)
    abiertos = {}
    for t, q in ev:
        base = q[:-4] if q.endswith(" fin") else None
        if base is not None and base in abiertos:
            t0 = abiertos.pop(base)
            d = pre if base.startswith(ENTREGABLE) else 0.0
            out.append((t0 - d, float(t) - d, base))
        elif base is None and q.startswith(INS):
            abiertos[q] = float(t)
    return out


def cortes_forzados(E, ed):
    cf = [float(x) for x in lee(E / "job.json", {}).get("cortes_forzados") or []]
    return sorted(set(cf + [float(x) for x in ed.get("cortes_forzados") or []]))


def segmentos(E, fin, ajenos, pre, ed):
    """[(a, b, borde_a, borde_b)] de a-roll FULL entre cortes; borde = "corte" | "cobertura". + lo tapado [(t0, t1, qué)]."""
    tapado = HB.cobertura(E) + ventanas_insert(E, pre) + [
        (float(z["t0"]), float(z.get("t_fin", fin)) if z.get("mantener") else float(z["t1"]), f"zoom {z.get('tipo', 'progresivo')}")
        for z in ajenos]
    corte = sorted({round(c["t"], 6) for c in CA.cortes(E)} | set(cortes_forzados(E, ed)))
    segs = []
    for s0, s1 in HB.tramos_aroll_full(tapado, fin):
        lim = [(s0, "cobertura")] + [(c, "corte") for c in corte if s0 + EPS < c < s1 - EPS] + [(s1, "cobertura")]
        segs += [(x, y, kx, ky) for (x, kx), (y, ky) in zip(lim, lim[1:]) if y - x > EPS]
    return segs, tapado


def anclas_de(a, ed):
    """[{por, n, tipo, f, dura, extra}] de --ancla (pisa) o de _edicion.json[adN].zoom_palabra."""
    if a.ancla:
        crudas = [{"por": x, "tipo": a.tipo, "dura": a.dura, **({"f": a.f} if a.f is not None else {})} for x in a.ancla]
    else:
        crudas = ed.get("zoom_palabra") or []
        if isinstance(crudas, dict):
            crudas = [crudas]
    out = []
    for k, c in enumerate(crudas):
        c = {"por": c} if isinstance(c, str) else dict(c)
        por = str(c.get("por") or "").strip()
        if not por:
            raise ErrorAncla(f"ancla {k + 1}: sin `por` (cada zoom lleva las palabras que lo justifican; sin palabra = sin zoom)")
        por, n = AN.partir_por(por, c.get("n"))
        tipo, dura = c.get("tipo", "seco"), c.get("dura", "efimero")
        if tipo not in TIPOS:
            raise ErrorAncla(f"«{por}»: tipo {tipo!r} ({' | '.join(TIPOS)})")
        lo, hi, fd = F_SEGUIR if tipo == "seguir" else (F_MIN, F_MAX, F_DEF)
        techo = ""
        if tipo == "seguir":                     # XC 17-11 (fix 3): el techo de zoom_tramos, no 2,0
            try:
                hi = float(c.get("techo", TECHO_SEGUIR))
            except (TypeError, ValueError):
                raise ErrorAncla(f"«{por}»: techo {c.get('techo')!r} no es un número")
            if not 1.0 - EPS <= hi <= 2.0 + EPS:
                raise ErrorAncla(f"«{por}»: techo {hi:g} fuera de 1,0-2,0")
            techo = f"; techo {hi:g}{'' if 'techo' in c else ' default'}: más saca el gotero de cuadro"
        try:
            f = float(c.get("f", fd))
        except (TypeError, ValueError):
            raise ErrorAncla(f"«{por}»: f {c.get('f')!r} no es un número")
        if dura not in ("efimero", "frase"):
            raise ErrorAncla(f"«{por}»: dura {dura!r} (efimero | frase)")
        if not lo - EPS <= f <= hi + EPS:
            raise ErrorAncla(f"«{por}»: f {f:g} fuera de {lo:g}-{hi:g} ({tipo}; nunca < 1,0: gate aroll_escala{techo})")
        extra = {k: copy.deepcopy(v) for k, v in c.items() if k not in PROPIAS}
        for v in RELOJ:
            if v in extra:
                raise ErrorAncla(f"«{por}»: \"{v}\" = escala por RELOJ / en los cortes: ya no va (Leandro 17-11 «los zooms SIEMPRE "
                                 "tienen que ver con lo que se dice»): escalones EN palabras con \"saltos_en\": [{\"por\": …, \"f\": …}]")
        for k, s in enumerate(extra.get("saltos_en") or []):
            if not isinstance(s, dict) or not str(s.get("por") or "").strip():
                raise ErrorAncla(f"«{por}»: saltos_en[{k}] sin `por` (cada escalón entra en una palabra)")
            try:
                fs = float(s.get("f", f))
            except (TypeError, ValueError):
                raise ErrorAncla(f"«{por}»: saltos_en[{k}] f {s.get('f')!r} no es un número")
            if fs < 1.0 - EPS:
                raise ErrorAncla(f"«{por}»: saltos_en[{k}] f {s['f']} < 1,0 (gate aroll_escala)")
            if tipo == "seguir" and fs > hi + EPS:
                raise ErrorAncla(f"«{por}»: saltos_en[{k}] «{s['por']}» f {fs:g} pasa el techo {hi:g} (más saca el gotero de cuadro; \"techo\" en el ancla para subirlo, hasta 2,0)")
        out.append({"por": por, "n": int(n) if n else None, "tipo": tipo, "f": f, "dura": dura, "extra": extra})
    return out


def donde(t, segs, tapado):
    for x, y, _, _ in segs:
        if x - EPS <= t < y - EPS:
            return None
    q = [f"{w} {a:.2f}-{b:.2f}" for a, b, w in tapado if a - EPS <= t < b + EPS]
    return " · ".join(q) or "fuera del a-roll / pegado a un corte"


def tramo(words, i0, i1, dura, fps, segs, tapado):
    """(t0, t1, nota) a la grilla, dentro del segmento de a-roll full donde arranca la 1.ª palabra."""
    s = float(words[i0]["s"])
    j = i1
    if dura == "frase":
        while j < len(words) - 1 and not fin_oracion(words[j]["text"]):
            j += 1
    t0 = (round(s * fps) - 1) / fps
    t1 = round(float(words[j]["e"]) * fps) / fps
    seg = [g for g in segs if g[0] - EPS <= s < g[1] - EPS]
    if not seg:
        raise ErrorAncla(f"cae sobre {donde(s, segs, tapado)}: el zoom va sólo sobre a-roll a pantalla completa")
    a, b, ka, kb = seg[0]
    nota = ""
    t0 = max(t0, round(a * fps) / fps if ka == "corte" else a)
    if t1 > b + EPS:
        t1 = round(b * fps) / fps if kb == "corte" else b
        nota = f"recortado al {'corte' if kb == 'corte' else 'b-roll/insert'} de {b:.2f} s"
    if t1 - t0 < TRAMO_MIN - EPS:
        raise ErrorAncla(f"queda de {t1 - t0:.2f} s (< {TRAMO_MIN:g}) {nota or 'por lo que dura la palabra'}: sumá la palabra "
                         "de al lado o usá dura frase")
    return round(t0, 4), round(t1, 4), nota


def resolver(anclas, words, fps, segs, tapado):
    toks = [(i, norm(w.get("text"))) for i, w in enumerate(words)]
    toks = [(i, t) for i, t in toks if t]
    nuevos, errores = [], []
    for an in anclas:
        por, n, tipo, f, dura = an["por"], an["n"], an["tipo"], an["f"], an["dura"]
        obj = [norm(x) for x in por.split() if norm(x)]
        try:
            if not obj:
                raise ErrorAncla("sin palabras")
            if dura == "efimero" and len(obj) > EFIMERO_MAX:
                raise ErrorAncla(f"efímero es ≤ {EFIMERO_MAX} palabras ({len(obj)}): acortá el ancla o usá dura frase")
            i0, i1 = AN.resolver(words, por, n, toks=toks,
                                 etiqueta=lambda i: donde(float(words[i]["s"]), segs, tapado) or "a-roll full")
            t0, t1, nota = tramo(words, i0, i1, dura, fps, segs, tapado)
            dentro = [(i, t) for i, t in toks if t0 - EPS <= float(words[i]["s"]) < t1 - EPS]
            for k, s in enumerate(an["extra"].get("saltos_en") or []):
                # XC 17-11 (fix 3): «texto#n» = la n-ésima vez DENTRO del tramo (como zoom_tramos.palabras); repetida sin #n →
                # ERROR con las candidatas acá (antes: aviso, y zoom_tramos cortaba recién en el paso fx)
                sp, sn = AN.partir_por(s["por"])
                o = ocurrencias(dentro, AN.objetivo(sp))
                if not o:
                    raise ErrorAncla(f"saltos_en[{k}] «{s['por']}» no está dentro del tramo {t0:.2f}-{t1:.2f} s")
                if sn is None and len(o) > 1:
                    raise ErrorAncla(f"saltos_en[{k}] «{sp}» está {len(o)} veces en el tramo {t0:.2f}-{t1:.2f} s: elegí con «{sp}#n»: "
                                     + " · ".join(f"#{j + 1} {float(words[i_]['s']):.2f} s {contexto(words, i_, j_)}"
                                                  for j, (i_, j_) in enumerate(o)))
                if sn is not None and not 1 <= sn <= len(o):
                    raise ErrorAncla(f"saltos_en[{k}] «{s['por']}»: #{sn}, pero está {len(o)} vez/veces en el tramo {t0:.2f}-{t1:.2f} s")
            nuevos.append(({"t0": t0, "t1": t1, "f": f, "tipo": tipo, **an["extra"], "por": por, "dura": dura, "_por": POR}, nota))
        except ErrorAncla as e:
            errores.append(f"«{por}{'#' + str(n) if n else ''}»: {e}")
    return nuevos, errores


def sugerir(words, segs, tapado):
    try:
        pref = [re.compile(p) for p in lee(KEYWORDS, {}).get("preferidas") or []]
    except re.error:
        pref = []
    cuenta = {}
    for w in words:
        cuenta[norm(w.get("text"))] = cuenta.get(norm(w.get("text")), 0) + 1
    oraciones, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        if fin_oracion(w.get("text")) or i == len(words) - 1:
            oraciones.append(cur)
            cur = []
    filas = []
    for ora in oraciones:
        frase = " ".join(str(words[i]["text"]) for i in ora)
        txts = [norm(words[i].get("text")) for i in ora]
        if len(ora) <= 3:
            filas.append((ora[0], ora[-1], "remate/respuesta corta", "frase", frase))
        if frase.strip().endswith("?") and len(ora) <= 5:
            filas.append((ora[0], ora[-1], "pregunta que pega", "frase", frase))
        for i, t in zip(ora, txts):
            if not t:
                continue
            cat = ("cifra" if re.search(r"\d", t) or t in NUMEROS else "negación fuerte" if t in NEGACIONES
                   else "revelación" if t in REVELA else "dolor/producto" if any(p.search(limpio(words[i].get("text"))) for p in pref)
                   else None)
            if cat:
                filas.append((i, i, cat, "efimero", frase))
    print(f"== candidatas a zoom ({len(filas)}) · SÓLO para leer: el que elige lee el guión y escribe _edicion.json[adN].zoom_palabra")
    vistas = set()
    for i0, i1, cat, dura, frase in sorted(filas):
        if (i0, i1) in vistas:
            continue
        vistas.add((i0, i1))
        por = " ".join(str(words[j]["text"]).strip(PUNT) for j in range(i0, i1 + 1))
        rep = sum(1 for k in range(len(words)) if norm(words[k].get("text")) == norm(words[i0].get("text")) and k <= i0)
        tag = f"#{rep}" if i0 == i1 and cuenta.get(norm(words[i0].get("text")), 0) > 1 else ""
        s = float(words[i0]["s"])
        lugar = donde(s, segs, tapado)
        print(f"   {s:6.2f} s  {cat:<22} «{por}{tag}» ({dura})  {'a-roll full' if lugar is None else '✗ ' + lugar}  · {frase[:70]}")


def letterbox_toda_la_pieza(lb, fin):
    """¿`_letterbox.json` (None = no hay) cubre TODA la pieza? Entonces el zoom va con `letterbox.py --zoom` y acá se frena. Por
    TRAMO (17-11 XC) fuera de la ventana el cuadro es el de siempre: sigue, y un zoom que cae adentro lo frena letterbox.choque_zoom
    (antes cualquier _letterbox.json frenaba: toda re-corrida `--desde build` de una pieza con letterbox por tramo daba rojo)."""
    if lb is None:
        return False
    tr = lb.get("tramo") if isinstance(lb, dict) else None
    return not tr or (float(tr[0]) <= 0.05 and float(tr[1]) >= float(fin) - 0.1)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("edit")
    ap.add_argument("--ancla", action="append", help="palabras TEXTUALES del guión (repetible; «texto#n» = n-ésima vez)")
    ap.add_argument("--tipo", default="seco", choices=TIPOS, help="para las --ancla (default seco)")
    ap.add_argument("--f", type=float, help=f"para las --ancla ({F_MIN:g}-{F_MAX:g}, default {F_DEF:g}; seguir 1-{TECHO_SEGUIR:g}, default 1,16)")
    ap.add_argument("--dura", default="efimero", choices=("efimero", "frase"), help="para las --ancla (default efimero)")
    ap.add_argument("--out", help="default: <edit>/zooms.json (se FUSIONA con lo que ya tenga)")
    ap.add_argument("--probar", action="store_true", help="imprime los tramos; no escribe nada")
    ap.add_argument("--sugerir", action="store_true", help="imprime candidatas para el que elige; no escribe nada")
    a = ap.parse_args()
    E = Path(a.edit)
    if E.name != "edit" and (E / "edit").exists():
        E = E / "edit"
    tl = lee(E / "timeline.json", None)
    if not tl or not tl.get("words"):
        print(f"!! {E}: sin timeline.json con `words` (hace falta el build)")
        return 2
    if letterbox_toda_la_pieza(lee(E / "_letterbox.json", None), float(tl.get("out_end") or 0.0)):
        print("!! pieza LETTERBOX: su zoom va adentro de la ventana (letterbox.py --zoom), no con zoom_tramos")
        return 2
    ed = lee(E.parent.parent / "_edicion.json", {}).get(E.parent.name) or {}
    OUT = Path(a.out) if a.out else E / "zooms.json"
    fps = CA.fps_de(E)
    pre = float(tl.get("prefijo_s") or 0.0)
    fin = float(tl.get("out_end") or 0.0) - pre
    words = [w for w in tl["words"] if float(w["s"]) < fin]
    Z0 = lee(E / "zooms.json", [])
    Z0 = Z0 if isinstance(Z0, list) else (Z0.get("zooms") or [])
    propios = [z for z in Z0 if z.get("_por") == POR]
    ajenos = [z for z in Z0 if z.get("_por") != POR]
    segs, tapado = segmentos(E, fin, ajenos, pre, ed)

    if a.sugerir:
        sugerir(words, segs, tapado)
        return 0
    try:
        anclas = anclas_de(a, ed)
    except ErrorAncla as e:
        print(f"!! ERROR {e}")
        return 2
    if not anclas:
        print(f"   sin anclas (ni --ancla ni _edicion.json[{E.parent.name}].zoom_palabra) = sin zoom: no escribo nada"
              + (f" (⚠ quedan {len(propios)} tramo(s) zoom_palabra de antes en zooms.json)" if propios else ""))
        return 0
    if a.ancla and ed.get("zoom_palabra"):
        print(f"   (--ancla pisa a _edicion.json[{E.parent.name}].zoom_palabra)")
    if ajenos:
        print(f"   ⚠ ya hay {len(ajenos)} zoom(s) en zooms.json: se FUSIONA sin pisarlos (las anclas los esquivan): " + " · ".join(
            f"{z['t0']}-{z.get('t_fin', z['t1']) if z.get('mantener') else z['t1']} {z.get('tipo', 'progresivo')}"
            + ("" if z.get("por") else " (sin «por»: la regla 17-11 pide la palabra que lo justifica)") for z in ajenos))

    nuevos, errores = resolver(anclas, words, fps, segs, tapado)
    if errores:
        print("!! ERROR de ancla (no escribo nada):\n" + "\n".join(f"   {x}" for x in errores))
        return 2
    Z = sorted(ajenos + [z for z, _ in nuevos], key=lambda z: z["t0"])
    for x, y in zip(Z, Z[1:]):
        fx = float(x.get("t_fin", fin)) if x.get("mantener") else x["t1"]
        if y["t0"] < fx - EPS:
            print(f"!! ERROR: se pisan «{x.get('por', x.get('_por', '?'))}» {x['t0']}-{fx} / «{y.get('por', '?')}» {y['t0']}-{y['t1']}")
            return 2
    print(f"== zoom por palabra · {E.parent.name} · {len(nuevos)} tramo(s)")
    for z, nota in nuevos:
        print(f"   {z['t0']:7.3f}-{z['t1']:7.3f}  {z['tipo']:<10} ×{z['f']:g}  {z['dura']:<8} «{z['por']}»" + (f"  ({nota})" if nota else ""))
    for x, y in zip(Z, Z[1:]):
        fx = float(x.get("t_fin", fin)) if x.get("mantener") else x["t1"]
        if y["t0"] - fx < CERCA_S - EPS and (x.get("_por") == POR or y.get("_por") == POR):
            print(f"   ⚠ AVISO spam: «{x.get('por', 'zoom ajeno')}» y «{y.get('por', 'zoom ajeno')}» a {y['t0'] - fx:.2f} s (< {CERCA_S:g} s): "
                  "¿las dos ideas piden zoom? (pocos y con motivo)")
    if a.probar:
        return 0
    txt = json.dumps(Z, ensure_ascii=False, indent=1) + "\n"
    nl = "\r\n" if OUT.exists() and b"\r\n" in OUT.read_bytes() else "\n"
    with open(OUT, "w", encoding="utf-8", newline=nl) as fh:          # conserva el fin de línea que tenía
        fh.write(txt)
    print(f"   → {OUT}  (aplicar: zoom_tramos.py {E} {OUT} --aplicar; después borrar _cabeza_cuello.json/_rasgos_cara.json)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
