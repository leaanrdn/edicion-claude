# -*- coding: utf-8 -*-
"""broll_vs_reglas.py — mide el b-roll ENTREGADO de piezas a-roll contra las reglas B1-B5 del cerebro.

    python scripts/verificar/broll_vs_reglas.py <TANDA> [pieza …] [--json]
    (sin piezas = todas las adN de la tanda con edit/timeline.json; exit 1 si hay rojo → sirve de gate)

Por qué: Leandro 06-10 dictó DÓNDE entra un b-roll sobre el a-roll (`analisis/CEREBRO-EDICION.md`, B1-B5) y nada lo
medía sobre lo ya entregado. Todo sale de `scripts/cerebro/linea_tiempo.py` (palabras y b-roll en tiempos de SALIDA).

Por b-roll:
  POSICIÓN (B1) en su oración (oraciones = palabras partidas por . ? !):
      INICIO = entra con la 1.ª palabra · DELAY = entra tras la 1.ª o 2.ª · FINAL = termina con la última (±0,15 s) · MEDIO = ninguna
      (entrar = el borde cae entre fin de la palabra anterior −0,05 y inicio de la siguiente +0,15)
  A MITAD DE PALABRA (B2) ROJO: un borde dentro de [s+0,04, e−0,04] de una palabra (se dice la palabra y los ms al borde más cercano)
  DURACIÓN (B3) ROJO si > 2,6 s (2,5 + 0,1 de tolerancia) · aviso si < 0,8 s · «>2,5» se cuenta aparte
  HOOK (B10) aviso: primer bloque (con `_lectura.json`: bloque HOOK; sin él: entra antes de 7 s)
  Con `edit/_lectura.json` (esquema del doc): TENSIÓN (B5) ROJO si pisa un tramo `tension` · REMATE (B4) ROJO si es FINAL
  en una oración con `remate_con_cara`.
  B6 (11-10) aviso: cruza un fin de oración · por pieza (aviso): promedio (~1,9 s) y cuántos < 1,5 s.
  --solo-duracion (07-10, Leandro; tope 2,2 s desde el 10-10): GATE NO DECLARABLE «ningún b-roll > 2,2 s en pantalla» sobre TODO b-roll (full, cutaway, split,
  fondo/esquina de pantalla verde; endcard afuera) — `scripts/comun/tope_broll.py`; lo corre `cierre_pieza.py`.
Los b-roll de formato `pip`/`split`/`insert` se miden igual y se marcan en su formato. VO/slideshow: «fuera».
EXENTA (27-10, Leandro, H66-R1 ad2): la PIZARRA ANIMADA de `pizarra_placa.py` en un plano `split` (marca = sidecar
`<mp4>.json` «origen: pizarra_placa» con bytes/sha1 del mp4, `tope_broll.exento_tope`): fuera del tope 2,2 s, de B3/B6 y de
las cuentas (n.º de b-roll, promedio, cortos, tolerancia de estirado); se informa «~ … exento: pizarra animada en split
(Leandro 27-10)». A pantalla completa, o sin marca válida, sigue con tope.
"""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")   # (11-10) «→» rompía en la consola cp1252 sin PYTHONUTF8
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cerebro"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import linea_tiempo as LT  # noqa: E402
import tope_broll as TB  # noqa: E402

DL = Path.home() / "Downloads"
TOL_ENTRA_ANT, TOL_ENTRA_POST, TOL_FINAL = 0.05, 0.15, 0.15
MARGEN = 0.04


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def _rutas_clip(r, nombre):
    """rutas candidatas del clip de un plano (split_modos/linea_tiempo dan sólo el NOMBRE): las de `edit/split.json` con ese
    nombre (relativas a la pieza, como `split_aroll.src`); si no figura ahí, <pieza>/broll · <pieza> · <pieza>/edit."""
    sj = LT._j(r / "edit" / "split.json") or {}
    rs = []
    for x in sj.get("planos", []) if isinstance(sj, dict) else []:
        c = Path(str(x.get("clip", "")))
        if c.name == nombre:
            q = c if c.is_absolute() else r / c
            if q not in rs:
                rs.append(q)
    return rs or [q for q in (r / "broll" / nombre, r / nombre, r / "edit" / nombre) if q.exists()]


def marcar_exentos(r, bs):
    """27-10 (Leandro): pone `exento` (motivo) en los planos `split` cuyo clip es una PIZARRA ANIMADA marcada por
    `pizarra_placa.py` (`tope_broll.exento_tope`). Si el nombre resuelve a varias rutas, TODAS deben estar marcadas."""
    for b in bs:
        if b.get("formato") != "split":
            continue
        rs = _rutas_clip(r, b.get("clip", ""))
        mot = [TB.exento_tope(b["formato"], q) for q in rs]
        if rs and all(mot):
            b["exento"] = mot[0]
    return bs


def oraciones(w):
    """lista de (w0, w1) índices inclusive; corta tras una palabra que termina en . ? ! (o …)."""
    res, a = [], 0
    for i, x in enumerate(w):
        t = x["text"].rstrip('"»”)\'')
        if t.endswith((".", "?", "!", "…")) or i == len(w) - 1:
            res.append((a, i))
            a = i + 1
    return res


def _palabra_borde(w, b):
    for x in w:
        if x["s"] + MARGEN < b < x["e"] - MARGEN:
            return x, round(min(b - x["s"], x["e"] - b) * 1000)
    return None, 0


def medir(T, p):
    w = LT.palabras(T, p)
    bs = marcar_exentos(LT.raiz(T, p), LT.broll_entregado(T, p))
    ors = oraciones(w)
    lect = LT._j(_dlx(T, True) / p / "edit" / "_lectura.json") or {}
    lor = lect.get("oraciones", [])
    res = []
    for k, b in enumerate(bs):
        t0, t1 = b["t0"], b["t1"]
        a = next((i for i, x in enumerate(w) if x["e"] > t0 + MARGEN), len(w) - 1)
        z = max((i for i, x in enumerate(w) if x["s"] < t1 - MARGEN), default=a)
        z = max(z, a)
        oi = next(i for i, (a0, a1) in enumerate(ors) if a0 <= a <= a1)
        o0, o1 = ors[oi]
        rel = a - o0
        entra = w[a]["s"] + TOL_ENTRA_POST >= t0 and (a == 0 or t0 >= w[a - 1]["e"] - TOL_ENTRA_ANT)
        zo = next(i for i, (a0, a1) in enumerate(ors) if a0 <= z <= a1)
        if entra and rel == 0:
            pos = "INICIO"
        elif entra and rel in (1, 2) and zo == oi:
            pos = "DELAY"
        elif abs(t1 - w[ors[zo][1]]["e"]) <= TOL_FINAL and z == ors[zo][1]:
            pos = "FINAL"
        else:
            pos = "MEDIO"
        rojos, avisos = [], []
        for nom_, bd in (("entra", t0), ("sale", t1)):
            pw, ms = _palabra_borde(w, bd)
            if pw:
                rojos.append(f"B2 {nom_} a mitad de «{pw['text']}» ({ms} ms)")
        d = t1 - t0
        ex = b.get("exento")          # 27-10: pizarra animada en split → sin tope (B3) ni B6 (puede durar todo el hook)
        if ex:
            avisos.append(ex)
        if d > 2.6 and not ex:
            rojos.append(f"B3 dura {d:.2f} s")
        # (11-10) B6 «nunca cruza un punto» (reglas/BROLL.md): un fin de oración ADENTRO del b-roll. AVISO hasta probarlo.
        for a0_, a1_ in ors[:-1] if not ex else []:
            fin_ = (w[a1_]["e"] + w[a1_ + 1]["s"]) / 2
            if t0 + 0.05 < fin_ < t1 - 0.05:
                avisos.append(f"B6 cruza el punto tras «{w[a1_]['text']}»")
        if d < 0.8:
            avisos.append(f"dura {d:.2f} s (<0,8)")
        # bloque HOOK / lectura
        hook = False
        lo = next((x for x in lor if x.get("w0", -1) <= a <= x.get("w1", -2)), None)
        if lor:
            hook = bool(lo and lo.get("bloque") == "HOOK")
        else:
            hook = t0 < 7.0
        if hook:
            avisos.append("en el HOOK (B10)")
        if lor:
            for tn in [tn for x in lor for tn in (x.get("tension") or [])]:
                ta, tb = w[tn["w0"]]["s"], w[min(tn["w1"], len(w) - 1)]["e"]
                if min(t1, tb) - max(t0, ta) > 0.05:
                    rojos.append(f"B5 pisa tensión «{tn.get('por', '')[:30]}»")
            lz = next((x for x in lor if x.get("w0", -1) <= z <= x.get("w1", -2)), None)
            if pos == "FINAL" and lz and lz.get("remate_con_cara"):
                rojos.append("B4 FINAL en remate con cara")
        res.append({"n": k, "t0": t0, "t1": t1, "dur": round(d, 2), "formato": b["formato"], "clip": b["clip"],
                    "oracion": oi, "texto": " ".join(x["text"] for x in w[o0:min(o1, o0 + 7) + 1]), "pos": pos,
                    "rojos": rojos, "avisos": avisos, **({"exento": ex} if ex else {})})
    return res


def broll_pantalla(T, p):
    """TODO b-roll en pantalla de la pieza (full/cutaway, planos del split, inserts de compose, fondos y esquinas de pantalla
    verde de `_broll_extra.json`). [{t0, t1, clip, formato}] sin duplicados. Lo usan el gate de 3,0 s y `tramos_minipausa.py`."""
    res = list(LT.broll_entregado(T, p))
    o = LT._off(LT._tl(T, p))
    bx = LT._j(_dlx(T, True) / p / "edit" / "_broll_extra.json") or {}
    for x in bx.get("tramos", []):
        a, b = x["t0"] + o, x["t1"] + o
        # un tramo de `_broll_extra` que ya está cubierto por inserts/planos (≥ 50 % de su largo) es el MISMO b-roll
        cub = sum(max(0.0, min(b, y["t1"]) - max(a, y["t0"])) for y in res)
        if cub >= 0.5 * (b - a):
            continue
        src = str(x.get("src", ""))
        n = src.split("(")[0].count(" + ") + 1      # varios clips en un tramo: «clipA + clipB (nota)»
        res.append({"t0": round(a, 3), "t1": round(b, 3), "clip": Path(src.split(" + ")[0]).name, "n": n,
                    "fuente": "_broll_extra", "formato": {"fondo": "verde", "esquina": "verde-esq", "cutaway": "full"}.get(x.get("tipo"), "full")})
    # 27-10: la pizarra animada en split queda en la lista (bordes, sonido) pero con `exento` → fuera del tope y de las cuentas
    return sorted(marcar_exentos(LT.raiz(T, p), res), key=lambda x: (x["t0"], x["t1"]))


def solo_duracion(args, js=False):
    """GATE NO DECLARABLE (Leandro 07-10): ningún b-roll > 2,2 s en pantalla (endcard afuera). exit 1 si hay alguno.
    27-10: la pizarra animada marcada en `split` queda EXENTA (no cuenta, no gasta la tolerancia de estirado) y se informa."""
    T, piezas = args[0], args[1:]
    _dlx(T, True)                                  # 16-10: sin carpeta de tanda NO pasa en verde (corta rc 1)
    if not piezas:
        piezas = sorted(d.name for d in (_dlx(T, True)).glob("ad*") if (d / "edit" / "timeline.json").exists())
    malos, n_tot, n_ex, salida = 0, 0, 0, {}
    for p in piezas:
        try:
            bs = broll_pantalla(T, p)
        except LT.NoAplica as e:
            print(f"{p}: fuera ({e})")
            continue
        exs = [b for b in bs if b.get("exento")]
        bs = [b for b in bs if not b.get("exento")]
        for b in exs:
            print(f"  ~ {p} {b['t0']:.2f}-{b['t1']:.2f} dura {b['t1'] - b['t0']:.2f} s · {b['exento']} ({b['formato']} · {b['clip'][:40]})")
        n_ex += len(exs)
        n_tot += len(bs)
        # tramo de `_broll_extra` con N clips: se mide el largo medio por clip (los cortes internos no están anotados)
        # 20-10 (Leandro): UN b-roll por video puede estirarse hasta 2,6 s si no hay otra (tope_broll.evaluar_estirado); el resto sigue en 2,2 s
        ev = {i: (e, av) for i, e, av in TB.evaluar_estirado([(i, (b["t1"] - b["t0"]) / b.get("n", 1), b["clip"]) for i, b in enumerate(bs)])}
        viol = [b for i, b in enumerate(bs) if i in ev and ev[i][0] == "rojo"]
        for i, (e, av) in ev.items():
            if e == "tolerancia":
                print(f"  ~ {p} {bs[i]['t0']:.2f}-{bs[i]['t1']:.2f} {av} (anotar en el informe)")
        malos += len(viol)
        salida[p] = viol
        for b in viol:
            print(f"  !! {p} {b['t0']:.2f}-{b['t1']:.2f} dura {b['t1'] - b['t0']:.2f} s > {TB.tope_para(b['clip'])} ({b['formato']} · {b['clip'][:40]}) → agregar 2.º clip")
        print(f"{p}: {len(bs)} b-roll · {len(viol)} > {TB.TOPE_BROLL_S} s" + (f" · {len(exs)} exento(s): pizarra animada en split" if exs else ""))
    if js:
        print(json.dumps(salida, ensure_ascii=False))
    print(f"b-roll_3s: {n_tot} b-roll · {malos} violan el tope de {TB.TOPE_BROLL_S} s / {TB.TOPE_CAMINANDO_S} s persona caminando (NO declarable)"
          + (f" · {n_ex} exento(s): pizarra animada en split (Leandro 27-10)" if n_ex else ""))
    return 1 if malos else 0


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    js = "--json" in sys.argv
    if "--solo-duracion" in sys.argv and args:
        return solo_duracion(args, js)
    if not args:
        print(__doc__)
        return 2
    T, piezas = args[0], args[1:]
    _dlx(T, True)                                  # 16-10: sin carpeta de tanda NO pasa en verde (corta rc 1)
    if not piezas:
        piezas = sorted(d.name for d in (_dlx(T, True)).glob("ad*") if (d / "edit" / "timeline.json").exists())
    todo, fuera = {}, []
    if len(args) == 1:   # tanda entera: las adN sin timeline (VO/slideshow/sin armar) se listan como «fuera»
        fuera += [f"{d.name}: fuera (sin edit/timeline.json: VO/slideshow/sin armar)" for d in sorted((_dlx(T, True)).glob("ad*"))
                  if d.is_dir() and not (d / "edit" / "timeline.json").exists()]
    for p in piezas:
        try:
            todo[p] = medir(T, p)
        except LT.NoAplica as e:
            fuera.append(f"{p}: fuera ({e})")
    if js:
        print(json.dumps({"pieza": todo, "fuera": fuera}, ensure_ascii=False, indent=1))
        return 1 if any(x["rojos"] for v in todo.values() for x in v) else 0
    tot = {"INICIO": 0, "DELAY": 0, "FINAL": 0, "MEDIO": 0, "n": 0, "mitad": 0, "gt25": 0, "rojo": 0, "ex": 0}
    for p, todos_ in todo.items():
        c = {"INICIO": 0, "DELAY": 0, "FINAL": 0, "MEDIO": 0}
        print(f"== {T}/{p}")
        for x in todos_:
            marca = ("ROJO " + "; ".join(x["rojos"])) if x["rojos"] else ""
            av = (" aviso " + "; ".join(x["avisos"])) if x["avisos"] else ""
            print(f" {x['t0']:6.2f}-{x['t1']:6.2f} {x['dur']:4.1f}s {x['formato']:6} {x['pos']:6} o{x['oracion']:<2} «{x['texto'][:34]}» {marca}{av}")
        mitad = sum(1 for x in todos_ for r in x["rojos"] if r.startswith("B2"))
        rj = sum(1 for x in todos_ if x["rojos"])
        # 27-10: la pizarra animada en split NO es b-roll para las cuentas (n.º, posiciones, >2,5, promedio, cortos)
        v = [x for x in todos_ if not x.get("exento")]
        nex = len(todos_) - len(v)
        for x in v:
            c[x["pos"]] += 1
        gt = sum(1 for x in v if x["dur"] > 2.5)
        print(f"   {len(v)} b-roll · INICIO {c['INICIO']} DELAY {c['DELAY']} FINAL {c['FINAL']} MEDIO {c['MEDIO']} · "
              f"bordes a mitad de palabra {mitad} · >2,5 s {gt} · con rojo {rj}"
              + (f" · {nex} exento(s): pizarra animada en split" if nex else ""))
        # (11-10, Leandro 10-10) promedio ~1,9 s · cortos (< 1,5 s) sólo en enumeraciones o clips sin narrativa — AVISO
        if v:
            prom = sum(x["dur"] for x in v) / len(v)
            cortos = sum(1 for x in v if x["dur"] < 1.5)
            pto = sum(1 for x in v if any(a.startswith("B6") for a in x["avisos"]))
            marca = "  ← aviso" if (prom < 1.6 or prom > 2.2 or cortos > max(1, 0.3 * len(v)) or pto) else ""
            print(f"   promedio {prom:.2f} s (~1,9) · < 1,5 s: {cortos} de {len(v)} · cruzan un punto: {pto}{marca}")
        for k in c:
            tot[k] += c[k]
        tot["n"] += len(v)
        tot["mitad"] += mitad
        tot["gt25"] += gt
        tot["rojo"] += rj
        tot["ex"] += nex
    for f in fuera:
        print(f)
    print(f"== TANDA {T}: {len(todo)} piezas · {tot['n']} b-roll · INICIO {tot['INICIO']} DELAY {tot['DELAY']} "
          f"FINAL {tot['FINAL']} MEDIO {tot['MEDIO']} · a mitad de palabra {tot['mitad']} · >2,5 s {tot['gt25']} · "
          f"con rojo {tot['rojo']}" + (f" · {tot['ex']} exento(s): pizarra animada en split (Leandro 27-10)" if tot["ex"] else ""))
    return 1 if tot["rojo"] else 0


if __name__ == "__main__":
    sys.exit(main())
