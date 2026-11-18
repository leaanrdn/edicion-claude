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
  DURACIÓN: ⛔ 17-11 (Leandro «si, pasalo», ritmo Magic Clean v6) SIN TOPE FIJO — el b-roll dura lo que se tarda en decir sus
  palabras ancla (`tope_broll.ventana_ancla`); B3 (> 2,6 s) ya no existe · aviso si < 0,5 s (`TB.PISO_BROLL_S`)
  HOOK (B10) aviso: primer bloque (con `_lectura.json`: bloque HOOK; sin él: entra antes de 7 s)
  Con `edit/_lectura.json` (esquema del doc): TENSIÓN (B5) ROJO si pisa un tramo `tension` · REMATE (B4) ROJO si es FINAL
  en una oración con `remate_con_cara`.
  B6 ROJO (aviso 11-10 → rojo 17-11): tapa habla de DOS oraciones (`TB.cruza_frase`, el techo del b-roll anclado) · por pieza
  (aviso): b-roll full > 80 % del video (la cara tiene que volver) y rachas de > 3 b-roll full seguidos (split / verde con la
  persona no cuentan, 23-10 — `TB.tapa_persona`); el promedio queda informativo.
  --solo-duracion (07-10, Leandro; 17-11 sin tope fijo): GATE NO DECLARABLE sobre TODO b-roll (full, cutaway, split, fondo/esquina
  de pantalla verde; endcard afuera): ROJO si cruza el FIN DE FRASE o si una persona CAMINANDO pasa 2,0 s —
  `scripts/comun/tope_broll.py`; lo corre `cierre_pieza.py`. (Antes: tope 2,2 s del 10-10 + 1 estirado a 2,6 s del 20-10.)
Los b-roll de formato `pip`/`split` se miden igual y se marcan en su formato. VO/slideshow: «fuera».
INSERTS (01-11, Leandro; reglas/BROLL.md § «INSERTS: su tramo + hasta 2 tramos más»): un INSERT = b-roll CHICO sobre el
a-roll con la persona en cuadro → FUERA del tope 2,2 s, de B3/B6 y de las cuentas (n.º, promedio, cortos, tolerancia de
estirado). Son insert: plano `insert` de split_aroll (persona ampliada detrás) · recuadro de compose.json que NO ocupa el
ancho (`tope_broll.zona_es_recuadro`; sin `card`, fuera del panel de `marco`) · post_fx `insert_recuadro`/`insert_oido`
(`_edicion.json[adN].post_fx`, ventana del registro de post_fx.py) · `edit/inserts_detras.json` (el par izq/der a la vez = 1
ventana; tiempo del a-roll + prefijo) · `edit/_insert_oido.json` suelto. NO son insert (siguen con tope): el FONDO de un
pip/croma (insert de compose a pantalla completa o franja a todo el ancho), los planos `split`/`full`, `_broll_extra`
(fondo/esquina/cutaway) y los cutaways del job. CONTROL NUEVO (en --solo-duracion, NO declarable): rojo si un insert abarca
más de 3 tramos (`TRAMOS_INSERT_MAX`: el suyo + 2); tramo = `tramos_sentido.tramos` (la unidad del editor de retoques, con
los ajustes de Leandro) y un tramo cuenta si el punto medio de alguna de sus palabras cae adentro. Vale también para el
insert de producto del CTA (la regla no lo exceptúa; `huecos_broll` sí, para SU cuenta). «Cambio de objeto» NO se mide (no
es determinista): lo mira el coordinador. Aviso «~» si un insert pisa un b-roll full/split/verde.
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
if str(Path(__file__).resolve().parent) not in sys.path:      # 01-11: tramos_minipausa (inserts) al importarlo desde otro script
    sys.path.append(str(Path(__file__).resolve().parent))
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


INSERT_SPLIT = "insert de split (persona ampliada detrás)"
INSERT_COMPOSE = "recuadro de compose.json (no ocupa el ancho)"


def marcar_inserts(r, bs, o=0.0):
    """01-11 (Leandro): pone `insert` (motivo) en los b-roll de la lista que son INSERT (b-roll chico sobre el a-roll con la
    persona en cuadro): plano `insert` de split_aroll y recuadro de compose.json que no ocupa el ancho. NUNCA marca el fondo
    de un pip/croma (insert de compose a pantalla completa o franja), una card, lo de adentro del panel de `marco`, un plano
    `split`/`full` ni `_broll_extra`. `o` = prefijo (los tiempos de la lista ya lo traen)."""
    comp = LT._j(r / "edit" / "compose.json") or {}
    comp = comp if isinstance(comp, dict) else {}
    zd = comp.get("zona_default")
    chicos = set()
    for x in comp.get("inserts", []) or []:
        if not isinstance(x, dict) or x.get("card") or (comp.get("marco") and x.get("marco", True)):
            continue
        if TB.zona_es_recuadro(x.get("zona") or zd):
            try:
                chicos.add((round(float(x["t0"]) + o, 3), round(float(x["t1"]) + o, 3), Path(str(x.get("src", ""))).name))
            except (KeyError, TypeError, ValueError):
                continue
    for b in bs:
        if b.get("exento"):
            continue
        if b.get("formato") == "insert" and str(b.get("fuente", "")).startswith("split"):
            b["insert"] = INSERT_SPLIT
        elif b.get("fuente") == "compose.json" and (round(b["t0"], 3), round(b["t1"], 3), b.get("clip")) in chicos:
            b["insert"] = INSERT_COMPOSE
    return bs


def _ventanas_extra(T, p, r, o):
    """inserts que NO están en `broll_entregado`: post_fx `insert_*` de `_edicion.json[p]` (tiempo del entregable, ventana del
    registro de post_fx.py, como `huecos_broll`), `edit/inserts_detras.json` (tiempo del a-roll + prefijo; ventanas iguales =
    UNA, el par izq/der) y `edit/_insert_oido.json` si ningún paso de post_fx lo declara. → [{t0, t1, clip, fuente, insert}]"""
    e = r / "edit"
    out = []
    ed = LT._j(r.parent / "_edicion.json") or {}
    ed = (ed.get(p) or {}) if isinstance(ed, dict) else {}
    pfx = [x for x in (ed.get("post_fx") or []) if isinstance(x, dict) and str(x.get("paso", "")).startswith("insert_")]
    if pfx:
        try:
            sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "componer"))
            import post_fx as _PF
            reg = _PF.fase("post_fx")["pasos"]
        except Exception:  # noqa: BLE001 — sin registro: desde/hasta del paso (como huecos_broll)
            _PF, reg = None, {}
        for x in pfx:
            spec = reg.get(x["paso"]) or {"ventana": ["desde", "hasta"]}
            v = _PF.ventana_de(x, spec, e) if _PF else (
                (float(x["desde"]), float(x["hasta"])) if "desde" in x and "hasta" in x else None)
            nom = next((str(x[k]) for k in ("imagen", "video", "fuente", "src", "clip") if x.get(k)), x["paso"])
            out.append({"t0": round(v[0], 3) if v else None, "t1": round(v[1], 3) if v else None, "clip": Path(nom).name,
                        "fuente": f"post_fx {x['paso']}", "insert": "post_fx"})
    dj = LT._j(e / "inserts_detras.json") or {}
    vs = {}
    for x in (dj.get("inserts") or []) if isinstance(dj, dict) else []:
        try:
            k = (round(float(x["t0"]) + o, 3), round(float(x["t1"]) + o, 3))
        except (KeyError, TypeError, ValueError):
            continue
        vs.setdefault(k, []).append(Path(str(x.get("fuente", ""))).name)
    for (a, b), ns in sorted(vs.items()):
        out.append({"t0": a, "t1": b, "clip": " + ".join(ns), "fuente": "inserts_detras", "insert": "detrás de la persona"})
    io = LT._j(e / "_insert_oido.json") or {}
    if isinstance(io, dict) and io.get("desde") is not None and not any(x["paso"] == "insert_oido" for x in pfx):
        try:
            out.append({"t0": round(float(io["desde"]), 3), "t1": round(float(io["hasta"]), 3),
                        "clip": Path(str(io.get("imagen") or io.get("video") or "_insert_oido")).name,
                        "fuente": "_insert_oido.json", "insert": "insert_oido"})
        except (KeyError, TypeError, ValueError):
            pass
    return out


def inserts_pieza(T, p, bs=None):
    """TODOS los inserts de la pieza (01-11): los marcados en `broll_pantalla` + `_ventanas_extra`, sin repetidos (misma
    ventana ±0,05 s). → [{t0, t1, clip, fuente, insert}] por t0 (t0/t1 None = paso de post_fx sin ventana)."""
    r = LT.raiz(T, p)
    o = LT._off(LT._tl(T, p))
    bs = broll_pantalla(T, p) if bs is None else bs
    res = [{"t0": b["t0"], "t1": b["t1"], "clip": b.get("clip", ""), "fuente": b.get("fuente", ""), "insert": b["insert"]}
           for b in bs if b.get("insert") and not b.get("exento")]
    for x in _ventanas_extra(T, p, r, o):
        if x["t0"] is not None and any(y["t0"] is not None and abs(y["t0"] - x["t0"]) < 0.05 and abs(y["t1"] - x["t1"]) < 0.05
                                       for y in res):
            continue
        res.append(x)
    return sorted(res, key=lambda x: (x["t0"] if x["t0"] is not None else -1, x["t1"] or 0))


def tramos_pieza(T, p):
    """los TRAMOS de la pieza = `tramos_sentido.tramos` (la unidad del editor de retoques de Leandro, con sus ajustes
    partir/unir) sobre los bordes de voz de `tramos_minipausa.bordes`. → {"words", "bordes", "tramos", "voz"}."""
    import tramos_minipausa as TM
    import tramos_sentido as TS
    W, Bv, _ = TM.bordes(T, p)
    return TS.tramos(T, p, W=W, voz_bordes=Bv)


def control_inserts(T, p, bs):
    """01-11: imprime cada insert y devuelve (n_inserts, n_rojos). Rojo («!!») si abarca más de `TRAMOS_INSERT_MAX` tramos;
    también si no se pudieron leer/medir (un insert sin medir no pasa en verde). `bs` = `broll_pantalla` de la pieza."""
    try:
        ins = inserts_pieza(T, p, bs)
    except Exception as ex:  # noqa: BLE001
        print(f"  !! {p} inserts sin leer ({type(ex).__name__}: {ex}) → revisar compose.json / _edicion.json post_fx / inserts_detras.json")
        return 0, 1
    if not ins:
        return 0, 0
    medibles = [x for x in ins if x["t0"] is not None]
    trs, words = [], []
    if medibles:
        try:
            ts = tramos_pieza(T, p)
            trs, words = ts["tramos"], ts["words"]
        except Exception as ex:  # noqa: BLE001
            print(f"  !! {p} {len(medibles)} insert(s) sin medir tramos ({type(ex).__name__}: {ex}) → correr tramos_sentido.py {T} {p}")
            return len(ins), 1
    otros = [b for b in bs if not b.get("insert") and not b.get("exento") and not TB.es_endcard(b.get("clip", ""))]
    n_r = 0
    for x in ins:
        if x["t0"] is None:
            print(f"  ~ {p} insert sin ventana ({x['fuente']} · {x['clip'][:40]}) → no se mide")
            continue
        d = x["t1"] - x["t0"]
        ks = TB.tramos_de_ventana(trs, words, x["t0"], x["t1"])
        if len(ks) > TB.TRAMOS_INSERT_MAX:
            n_r += 1
            txt = " | ".join(trs[k]["texto"] for k in ks)
            print(f"  !! {p} {x['t0']:.2f}-{x['t1']:.2f} insert abarca {len(ks)} tramos > {TB.TRAMOS_INSERT_MAX} (su tramo + 2) "
                  f"({x['fuente']} · {x['clip'][:40]}) «{txt[:90]}» → cortarlo en el cambio de objeto, entre palabras")
        else:
            print(f"  · {p} {x['t0']:.2f}-{x['t1']:.2f} insert {d:.2f} s · {len(ks)} tramo(s) ({x['fuente']} · {x['clip'][:40]}) "
                  f"· fuera del fin de frase y del tope de caminando (Leandro 01-11)")
        for b in otros:
            if min(b["t1"], x["t1"]) - max(b["t0"], x["t0"]) > 0.1:
                print(f"  ~ {p} insert {x['t0']:.2f}-{x['t1']:.2f} pisa un b-roll {b['formato']} {b['t0']:.2f}-{b['t1']:.2f} "
                      f"({b['clip'][:30]}) → el insert corta en el cambio de formato")
    return len(ins), n_r


def ventana_insert(T, p, i0, i1=None, mas=None, ts=None, ignorar=None, ocupados=None):
    """PLANEADOR (01-11): ventana de un insert que entra en la palabra `i0` (y nombra hasta `i1`): su tramo + `mas` tramos
    siguientes LIBRES (default `TRAMOS_INSERT_MAS_DEFAULT` = 1, máximo 2). Bordes: entra ≤ 0,08 s antes de la palabra (dentro
    de la minipausa si la hay) y sale ≤ 0,04 s después de la última palabra del último tramo (como `plan_broll.lado`), al
    cuadro. «Libre» = no pisa otro b-roll/insert/plano (cambio de b-roll o de formato); el endcard también frena.
    `ignorar` = (t0, t1) del propio insert si ya existe. → dict {t0, t1, k0, k1, tramos, mas_pedido, mas_dado, avisos}."""
    mas = TB.TRAMOS_INSERT_MAS_DEFAULT if mas is None else max(0, min(int(mas), TB.TRAMOS_INSERT_MAX - 1))
    ts = ts or tramos_pieza(T, p)
    W, trs = ts["words"], ts["tramos"]
    B = {b["i"]: b for b in ts["bordes"]}
    i1 = i0 if i1 is None else max(i0, i1)
    k0 = next(k for k, t in enumerate(trs) if t["i0"] <= i0 <= t["i1"])
    kt = next(k for k, t in enumerate(trs) if t["i0"] <= i1 <= t["i1"])
    avisos = []
    if kt - k0 > TB.TRAMOS_INSERT_MAX - 1:
        avisos.append(f"el texto ya abarca {kt - k0 + 1} tramos > {TB.TRAMOS_INSERT_MAX}: partirlo en dos inserts")
        kt = k0 + TB.TRAMOS_INSERT_MAX - 1
    fps = float(getattr(LT, "FPS", 30) or 30)

    def fr(t):
        return round(round(t * fps) / fps, 3)

    def entra(i):
        if i <= 0:
            return fr(max(0.0, W[0]["s"] - 0.08))
        b = B.get(i - 1)
        if b and b.get("silencio"):
            return fr(min(max(W[i]["s"] - 0.08, b["lo"]), b["hi"]))
        gap = max(0.0, W[i]["s"] - W[i - 1]["e"])
        return fr(W[i]["s"] - min(0.08, gap / 2))

    def sale(k):
        i = trs[k]["i1"]
        if i >= len(W) - 1:
            return fr(W[i]["e"] + 0.04)
        b = B.get(i)
        if b and b.get("silencio"):
            return fr(max(min(W[i]["e"] + 0.04, b["hi"]), b["lo"]))
        gap = max(0.0, W[i + 1]["s"] - W[i]["e"])
        return fr(W[i]["e"] + min(0.04, gap / 2))

    t0 = entra(i0)
    if ocupados is None:
        bs = broll_pantalla(T, p)
        ocupados = [(b["t0"], b["t1"], f"{'insert' if b.get('insert') else b['formato']} {Path(b.get('clip', '')).name[:30]}")
                    for b in bs]
        ocupados += [(x["t0"], x["t1"], f"insert {x['clip'][:30]}") for x in inserts_pieza(T, p, bs)
                     if x["t0"] is not None and (x["fuente"] in ("inserts_detras", "_insert_oido.json")
                                                 or str(x["fuente"]).startswith("post_fx"))]
    if ignorar:
        ocupados = [o_ for o_ in ocupados if not (o_[0] is not None and abs(o_[0] - ignorar[0]) < 0.1 and abs(o_[1] - ignorar[1]) < 0.1)]
    ocupados = [o_ for o_ in ocupados if o_[0] is not None]
    sol = 2.0 / fps + 0.005     # solape ≤ 2 cuadros = relevo en el borde (uno sale cuando el otro entra), no «sobre»
    for a, b, lab in ocupados:
        if a <= t0 + 0.02 and b - t0 > sol:
            avisos.append(f"ENTRA sobre {lab} ({a:.2f}-{b:.2f}): cambio de formato, mover el insert")
    k_obj = min(max(kt, k0 + mas), len(trs) - 1, k0 + TB.TRAMOS_INSERT_MAX - 1)
    k1 = k_obj
    while k1 > kt:
        t1 = sale(k1)
        choca = [(a, b, lab) for a, b, lab in ocupados if a > t0 + 0.02 and min(b, t1) - max(a, t0) > sol]
        if not choca:
            break
        avisos.append(f"no se extiende a «{trs[k1]['texto'][:40]}»: lo ocupa {choca[0][2]} ({choca[0][0]:.2f}-{choca[0][1]:.2f})")
        k1 -= 1
    t1 = sale(k1)
    choca = [(a, b, lab) for a, b, lab in ocupados if a > t0 + 0.02 and min(b, t1) - max(a, t0) > sol]
    if choca:
        avisos.append(f"su propio tramo choca con {choca[0][2]} ({choca[0][0]:.2f}-{choca[0][1]:.2f}): cortar el insert ahí o moverlo")
    if k0 + mas > len(trs) - 1:
        avisos.append("no hay más tramos (fin del habla)")
    return {"t0": t0, "t1": t1, "k0": k0, "k1": k1, "tramos": [trs[k]["texto"] for k in range(k0, k1 + 1)],
            "mas_pedido": mas, "mas_dado": k1 - k0, "avisos": avisos}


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
    bs = marcar_inserts(LT.raiz(T, p), marcar_exentos(LT.raiz(T, p), LT.broll_entregado(T, p)), LT._off(LT._tl(T, p)))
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
        ins = b.get("insert")         # 01-11 (Leandro): INSERT sobre el a-roll → sin tope (B3) y PUEDE cruzar el punto (B6)
        if ex:
            avisos.append(ex)
        if ins:
            avisos.append(f"insert ({ins}): fuera del tope y puede cruzar el punto (Leandro 01-11)")
        # 17-11 (Leandro «si, pasalo», ritmo Magic Clean): B3 (> 2,6 s) ya no existe — sin tope fijo, salvo caminando (2,0 s,
        # lo mide --solo-duracion). B6 «nunca cruza un punto» pasa de AVISO a ROJO: el fin de frase es el techo del b-roll
        # (`TB.cruza_frase`, la misma medida que el gate y que plan_broll). Insert / pizarra exenta siguen afuera.
        cf = None if (ex or ins) else TB.cruza_frase(t0, t1, w)
        if cf:
            rojos.append(f"B6 cruza el fin de frase {cf}")
        if d < TB.PISO_BROLL_S:
            avisos.append(f"dura {d:.2f} s (< {TB.PISO_BROLL_S})")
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
                    "rojos": rojos, "avisos": avisos, **({"exento": ex} if ex else {}), **({"insert": ins} if ins else {})})
    return res


def broll_pantalla(T, p):
    """TODO b-roll en pantalla de la pieza (full/cutaway, planos del split, inserts de compose, fondos y esquinas de pantalla
    verde de `_broll_extra.json`). [{t0, t1, clip, formato}] sin duplicados. Lo usan el gate de 3,0 s y `tramos_minipausa.py`.
    01-11: los INSERTS quedan en la lista con `insert` (motivo) → el tope los saca; bordes/sonido los siguen viendo."""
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
    return sorted(marcar_inserts(LT.raiz(T, p), marcar_exentos(LT.raiz(T, p), res), o), key=lambda x: (x["t0"], x["t1"]))


def solo_duracion(args, js=False):
    """GATE NO DECLARABLE (Leandro 07-10; 17-11 sin tope fijo): ningún b-roll que cruce el FIN DE FRASE ni persona caminando
    > 2,0 s (endcard afuera). exit 1 si hay alguno.
    27-10: la pizarra animada marcada en `split` queda EXENTA (no cuenta, no gasta la tolerancia de estirado) y se informa."""
    T, piezas = args[0], args[1:]
    _dlx(T, True)                                  # 16-10: sin carpeta de tanda NO pasa en verde (corta rc 1)
    if not piezas:
        piezas = sorted(d.name for d in (_dlx(T, True)).glob("ad*") if (d / "edit" / "timeline.json").exists())
    malos, n_tot, n_ex, salida = 0, 0, 0, {}
    n_ins_tot, malos_ins = 0, 0
    for p in piezas:
        try:
            bs = broll_pantalla(T, p)
        except LT.NoAplica as e:
            print(f"{p}: fuera ({e})")
            continue
        # 01-11 (Leandro): los INSERTS salen del tope y de la tolerancia de estirado; su control es «≤ 3 tramos»
        n_ins, r_ins = control_inserts(T, p, bs)
        n_ins_tot += n_ins
        malos_ins += r_ins
        exs = [b for b in bs if b.get("exento")]
        bs = [b for b in bs if not b.get("exento") and not b.get("insert")]
        for b in exs:
            print(f"  ~ {p} {b['t0']:.2f}-{b['t1']:.2f} dura {b['t1'] - b['t0']:.2f} s · {b['exento']} ({b['formato']} · {b['clip'][:40]})")
        n_ex += len(exs)
        n_tot += len(bs)
        # 17-11 (Leandro «si, pasalo», ritmo Magic Clean v6; pisa el tope 2,2 / 2,6 s del 10-10 y la tolerancia de estirado del
        # 20-10): el b-roll del a-roll NO tiene tope fijo — dura lo que se tarda en decir sus palabras ancla y su TECHO es el FIN
        # DE FRASE (`TB.cruza_frase`); la persona caminando sigue con 2,0 s. Un tramo de `_broll_extra` con N clips: caminando
        # se mide por clip (largo medio) y el fin de frase queda en aviso (sus cortes internos no están anotados).
        try:
            W = LT.palabras(T, p)
        except LT.NoAplica:
            W = []
        viol = []
        for b in bs:
            n, dur = b.get("n", 1), b["t1"] - b["t0"]
            if TB.es_endcard(b["clip"]) or TB.es_captura_fondo(b["clip"]):
                continue
            if TB.excede(dur / n, b["clip"], anclado=True):
                viol.append(b)
                print(f"  !! {p} {b['t0']:.2f}-{b['t1']:.2f} dura {dur / n:.2f} s > {TB.TOPE_CAMINANDO_S} persona caminando "
                      f"({b['formato']} · {b['clip'][:40]}) → recortarla o 2.º clip")
                continue
            cf = TB.cruza_frase(b["t0"], b["t1"], W)
            if cf and n > 1:
                print(f"  ~ {p} {b['t0']:.2f}-{b['t1']:.2f} {n} clips: cruza el fin de frase {cf} (cortes internos sin anotar: "
                      f"el corte tiene que caer en el punto) ({b['formato']} · {b['clip'][:40]})")
            elif cf:
                viol.append(b)
                print(f"  !! {p} {b['t0']:.2f}-{b['t1']:.2f} cruza el fin de frase {cf} ({b['formato']} · {b['clip'][:40]}) "
                      f"→ cortarlo en el punto (o 2.º clip para la oración siguiente)")
        malos += len(viol)
        salida[p] = viol
        print(f"{p}: {len(bs)} b-roll · {len(viol)} rojo(s) (cruza el fin de frase / caminando > {TB.TOPE_CAMINANDO_S} s)"
              + (f" · {len(exs)} exento(s): pizarra animada en split" if exs else "")
              + (f" · {n_ins} insert(s) fuera del tope · {r_ins} > {TB.TRAMOS_INSERT_MAX} tramos" if n_ins or r_ins else ""))
    if js:
        print(json.dumps(salida, ensure_ascii=False))
    print(f"b-roll_3s: {n_tot} b-roll · {malos} cruzan el fin de frase o pasan {TB.TOPE_CAMINANDO_S} s persona caminando "
          f"(NO declarable; sin tope fijo desde el 17-11)"
          + (f" · {n_ex} exento(s): pizarra animada en split (Leandro 27-10)" if n_ex else "")
          + (f" · {n_ins_tot} insert(s) fuera del tope (Leandro 01-11) · {malos_ins} > {TB.TRAMOS_INSERT_MAX} tramos o sin medir"
             if n_ins_tot or malos_ins else ""))
    return 1 if (malos or malos_ins) else 0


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
        # 01-11: los INSERTS (fuera del tope, pueden cruzar el punto) tampoco entran en promedio/cortos/>2,5/cruzan un punto
        v = [x for x in todos_ if not x.get("exento") and not x.get("insert")]
        nins = sum(1 for x in todos_ if x.get("insert") and not x.get("exento"))
        nex = len(todos_) - len(v) - nins
        for x in v:
            c[x["pos"]] += 1
        gt = sum(1 for x in v if any(r.startswith("B6") for r in x["rojos"]))
        print(f"   {len(v)} b-roll · INICIO {c['INICIO']} DELAY {c['DELAY']} FINAL {c['FINAL']} MEDIO {c['MEDIO']} · "
              f"bordes a mitad de palabra {mitad} · cruzan el fin de frase {gt} · con rojo {rj}"
              + (f" · {nex} exento(s): pizarra animada en split" if nex else "")
              + (f" · {nins} insert(s) aparte: fuera del tope (Leandro 01-11)" if nins else ""))
        # 17-11 (Leandro «si, pasalo», ritmo Magic Clean; pisa el promedio ~1,9 s / cortos < 1,5 s del 10-10): la duración la
        # da el ancla. AVISOS que quedan: la cara tiene que volver (cobertura ≤ 80 %) y ≤ 3 b-roll seguidos sin la persona.
        if v:
            prom = sum(x["dur"] for x in v) / len(v)
            Wp = LT.palabras(T, p)
            fin = max([x["e"] for x in Wp[-1:]] + [x["t1"] for x in todos_])
            cob = TB.cobertura(todos_, fin)
            enu = []
            rch = TB.rachas(v, W=Wp, enumeraciones=enu)  # 17-11 Leandro «se puede»: en una enumeración valen > 3 seguidos
            marca = "  ← aviso" if (cob > TB.SIN_CARA_MAX or rch) else ""
            print(f"   promedio {prom:.2f} s (informativo) · sin la persona (b-roll full) {cob:.0%} del video (≤ {TB.SIN_CARA_MAX:.0%}) · "
                  f"rachas > {TB.RACHA_MAX} seguidos: {len(rch)}"
                  + "".join(f" [{a:.2f}-{b:.2f} ×{n}]" for a, b, n in rch)
                  + "".join(f" · enumeración {a:.2f}-{b:.2f} ×{n} (vale, 17-11)" for a, b, n in enu) + marca)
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
          f"FINAL {tot['FINAL']} MEDIO {tot['MEDIO']} · a mitad de palabra {tot['mitad']} · cruzan el fin de frase {tot['gt25']} · "
          f"con rojo {tot['rojo']}" + (f" · {tot['ex']} exento(s): pizarra animada en split (Leandro 27-10)" if tot["ex"] else ""))
    return 1 if tot["rojo"] else 0


if __name__ == "__main__":
    sys.exit(main())
