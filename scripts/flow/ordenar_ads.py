# -*- coding: utf-8 -*-
"""ordenar_ads.py — cada renovada con UNA carpeta por ad y nada suelto en Descargas.

Nació el 07-11 (Leandro: «donde tienes ordenados los clips? no quiero que esten en la carpeta Descargas, y menos
desorganizados, sueltos» · «haces una carpeta de cada ad, dentro de cada renovada. en la carpeta de cada ad ubicas los
clips que correspondan entre b-rolls y a-roll. y con el resto de info necesaria para la edición»).

    python -P scripts/flow/ordenar_ads.py H70 H71 H72 H73            # informa: nada se mueve ni se escribe
    python -P scripts/flow/ordenar_ads.py H70 H71 H72 H73 --aplicar  # mueve + escribe adN/_CLIPS.md
    python -P scripts/flow/ordenar_ads.py --deshacer <T>/_flow/_MOVIDOS-<fecha>.json
    python -P scripts/flow/ordenar_ads.py H74 --doc ../MENTRA-H74-PRODUCCION.md --aplicar   # + copia el b-roll de Flow

1. Crea `<T>/adN/` para cada pieza del doc de producción (`analisis/_pdf-<t>-produccion.json`).
2. Mueve lo SUELTO que nombra un `<T>/_ORDEN-*.json` ([{origen, destino}]) o la identificación de a-roll
   (`<T>/_flow/_IDENTIFICACION*.json`, entradas `tipo` a-roll con `id` y `pieza`; va a la raíz del ad, como
   `mapear_pieza.py`):
   · destino libre → se mueve ahí;
   · destino con una copia IDÉNTICA (se copió antes) → el original va a `<T>/_flow/originales-flow/adN/`: ni el
     original ni la copia se borran (b-roll jamás, ni repetido — Leandro 04-11), y fuera del ad no infla el conteo de
     clips de `estado_reno.py` (cuenta recursivo);
   · destino con OTRO archivo → no se toca y se avisa.
   Cada movida queda en `<T>/_flow/_MOVIDOS-<fecha>.json` (origen → destino); `--deshacer` la revierte.
3. Escribe `adN/_CLIPS.md`: qué es cada clip, dónde va (bloque · B-ROLL n con su oración, el tramo en negrita) y qué
   FALTA. La numeración de B-ROLL es la del PDF de producción (`scripts/pdf/legible.py`). La ficha del editor
   (`_FICHA.md`, `ficha_pieza.py`) se arma aparte, al preparar la edición.
4. (12-11, H74) COPIA el b-roll que bajó de Flow (`<T>/_flow/bajadas-*/broll/ad<N>-B<K>[-j].mp4`, `bajada_flow.py`)
   a `adN/<id>.mp4`: BK = B-ROLL K del PDF (clip mudo «0K ·» = BK, como lo pega `asistido_flow`); `-j` (nombre ocupado
   al bajar) → `adN/_variantes/<id>__v<j>.mp4`. COPIA, no mueve: los agentes de Flow siguen mirando `bajadas-*`
   (`vigilar_bajadas.py --estado`). Idéntico ya en el ad → nada; otro archivo con ese nombre → no se toca y se avisa.
   Sólo con el doc de Flow (`--doc`, o `<T>/_flow/<t>.md`) y en las piezas donde numera los b-roll IGUAL que el PDF
   (H29: doc 21, PDF 20 → el B<K> no es el B-ROLL K; esa pieza se avisa y va a mano).
   El a-roll de `bajadas-*/aroll|zips` lo extrae `desempacar_aroll.py` (antes de esto, así `_CLIPS.md` lo cuenta).
   Los CLIPS MUDOS (text-stack / VO sobre b-roll) cuentan como su b-roll: id = `flow_ids.id_faceless(N, "01")`.
   Test: `scripts/verificar/test_bajadas_a_pieza.py`.
"""
import argparse
import copy
import filecmp
import json
import re
import shutil
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
for _p in ("scripts/comun", "scripts/pdf", "scripts/flow"):
    sys.path.insert(0, str(EDIC / _p))
import tanda_nombre as TN  # noqa: E402
import legible as LG  # noqa: E402
import flow_ids as FI  # noqa: E402

MEDIA = {".mp4", ".mov", ".m4v", ".webm", ".wav", ".mp3", ".m4a", ".aac", ".png", ".jpg", ".jpeg", ".webp"}
AUDIO = {".wav", ".mp3", ".m4a", ".aac"}
IMG = {".png", ".jpg", ".jpeg", ".webp"}
FINAL = DL / "FINAL CLAUDE"


def _txt(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()


def _md(s):
    """HTML del PDF → markdown de una línea: el tramo en azul queda en **negrita**."""
    s = re.sub(r"<font color='#1565C0'><b>(.*?)</b></font>", r"**\1**", s or "", flags=re.S)
    return _txt(s).replace("|", "/")


def piezas(T):
    """[{n, titulo, ref, bloques[(n, etiqueta, dice)], vo, brolls[{n, id, que, va, ora, banco}]}] desde el config."""
    t = re.match(r"[RH]\d+", T).group(0).lower()
    f = EDIC / "analisis" / f"_pdf-{t}-produccion.json"
    cfg = json.loads(f.read_text(encoding="utf-8"))
    leg = LG.legible(cfg)                       # copia numerada como el PDF (B-ROLL n, «va en el BLOQUE k», oración)
    out = []
    for n, (v, vl) in enumerate(zip(cfg["videos"], leg["videos"]), 1):
        secs, secs_l = v.get("secciones") or [], vl.get("secciones") or []
        p = {"n": n, "titulo": _txt(v.get("archivo", "")), "ref": "", "bloques": [], "vo": "", "brolls": [], "pov": []}
        m = re.search(r"Referencia <b>([^<]+)</b>", v.get("meta", ""))
        p["ref"] = m.group(1).strip() if m else ""
        dice = dict((i, d) for i, d in LG._guion(secs) if i)
        nb = 0
        for s, sl in zip(secs, secs_l):
            tt, tb, tbl = str(s.get("t", "")), s.get("tabla"), sl.get("tabla")
            if tt.startswith("EL VO") and s.get("cita"):
                p["vo"] = _txt(s["cita"].replace("<br/>", " "))
            if not tb:
                continue
            if tt.startswith("BLOQUES DE PRODUCCIÓN"):
                for i, fila in enumerate(tb["rows"], 1):
                    partes = fila[0].split("<br/>")
                    p["bloques"].append((i, _txt(partes[2]) if len(partes) >= 3 else "", dice.get(i, "")))
            elif tt.startswith("BLOQUES A-ROLL (POV"):
                for fila in tb["rows"]:
                    p["pov"].append(LG._ident(fila[0]))
            elif tt.startswith("B-ROLL"):
                for fila, fl in zip(tb["rows"], tbl["rows"]):
                    nb += 1
                    partes = fila[0].split("<br/>")
                    va = re.search(r"<font size=7 color='#666666'>(.*?)</font>", fl[0], re.S)
                    ora = re.search(r"<font size=8 color='#333333'>(.*?)</font>(?=<br/>|$)", fl[0], re.S)
                    banco = re.search(r"DEL BANCO \(no se genera\):</b>\s*<code>([^<]+)</code>", fila[1])
                    p["brolls"].append({"n": nb, "id": LG._ident(fila[0]), "que": _txt(partes[1]) if len(partes) > 1 else "",
                                        "va": _txt(va.group(1)) if va else "", "ora": _md(ora.group(1)) if ora else "",
                                        "banco": banco.group(1) if banco else ""})
            elif tt.startswith("CLIPS MUDOS"):
                # 12-11 (H74 ad2, text-stack): «01 · …» = el clip mudo 1 = Flow B1 (asistido_flow) → id `c2-01`, como
                # armar_storyboard/cola (`id_faceless`); antes no se contaban y la pieza daba «0/0 material completo»
                for fila in tb["rows"]:
                    m = re.match(r"\s*<b>\s*(\d+)\s*·\s*(.*?)</b>", fila[0], re.S)
                    if not m:
                        continue
                    nb += 1
                    va = re.search(r"\[([^\]]+)\]", fila[0])
                    p["brolls"].append({"n": nb, "id": FI.id_faceless(n, m.group(1)), "que": _txt(m.group(2)),
                                        "va": f"[{va.group(1)}]" if va else "", "ora": "", "banco": ""})
        out.append(p)
    return out


def identificaciones(TD):
    """nombre de archivo → (pieza 'cN', id) de las identificaciones de a-roll de la tanda."""
    r = {}
    for f in sorted(list(TD.glob("_IDENTIFICACION*.json")) + list((TD / "_flow").glob("_IDENTIFICACION*.json"))):
        try:
            for a in json.loads(f.read_text(encoding="utf-8")).get("archivos", []):
                if a.get("tipo") == "a-roll" and a.get("id") and a.get("pieza") and a.get("clase_final", a.get("clase")) not in ("DUDOSO",):
                    r[a["nombre"]] = (a["pieza"], a["id"], a.get("origen"))
        except Exception:
            pass
    return r


def plan_movidas(TD, ps, ident):
    """[(origen, destino)] de lo suelto en Descargas que ya sabemos de qué ad es."""
    mov = []
    for f in sorted(TD.glob("_ORDEN-*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        for e in (d if isinstance(d, list) else d.get("movidas", [])):
            mov.append((Path(e["origen"]), Path(e["destino"])))
    for nombre, (pz, _id, origen) in ident.items():
        n = int(pz[1:])
        if origen and n <= len(ps):
            mov.append((Path(origen), TD / f"ad{n}" / nombre))
    vistos, out = set(), []
    for o, d in mov:
        if o.parent == DL and o.exists() and str(o) not in vistos:     # sólo lo SUELTO en la raíz de Descargas
            vistos.add(str(o))
            out.append((o, d))
    return out


def resolver_movida(TD, o, d):
    """-> (destino final, motivo) · destino None = no se toca."""
    if not d.exists():
        return d, "al ad"
    if d.stat().st_size == o.stat().st_size and filecmp.cmp(o, d, shallow=False):
        ad = d.parent.name if d.parent.name.startswith("ad") else d.parent.parent.name
        td = next((x for x in d.parents if x.parent == DL), TD)    # un `_ORDEN` de H70 también lleva clips de H71
        dd = td / "_flow" / "originales-flow" / ad / o.name
        return (dd, "original de una copia idéntica") if not dd.exists() else (None, "ya hay uno igual en originales-flow")
    return None, f"el destino {d.name} ya existe y es OTRO archivo"


def numera_igual(T, p, docs):
    """None si el doc de Flow numera los b-roll de la pieza IGUAL que el PDF (B<K> de Flow = B-ROLL K); si no, el motivo.
    H29 (réplica, doc armado aparte): doc 21 b-roll, PDF 20 → por número, cada clip se llevaba el id de OTRO plano."""
    from asistido_flow import seccion, unidades
    secs = [x for x in (seccion(Path(d), T, p["n"]) for d in docs) if x]
    if not secs:
        return f"ad{p['n']}: sin «## {T} · c{p['n']}» en el doc de Flow (--doc) → no se sabe si su B<K> es el B-ROLL K del PDF"
    ks = sorted({int(e[1:].split("-")[0]) for c, e, _ in unidades(secs[0]) if c == "broll" and e[1:].split("-")[0].isdigit()})
    ns = sorted(b["n"] for b in p["brolls"] if not b["banco"])
    if ks != ns:
        return f"ad{p['n']}: el doc numera B{ks[:3]}… ({len(ks)}) y el PDF ({len(ns)}): B<K> ≠ B-ROLL K → a mano"
    return None


def plan_copias(TD, T, ps, docs):
    """[(origen, destino | None, motivo)] del b-roll bajado de Flow (`_flow/bajadas-*/broll/`) → `adN/<id>.mp4` (punto 4).
    Sólo las piezas cuyo doc de Flow (`docs`) numera igual que el PDF (`numera_igual`)."""
    por_n = {p["n"]: {b["n"]: b for b in p["brolls"] if not b["banco"]} for p in ps}
    no_va = {p["n"]: numera_igual(T, p, docs) for p in ps if p["brolls"]}
    out = []
    # 13-11 (H76): también la IMAGEN fija bajada (`ad<N>-B<K>.jpg`, cola.cola_desde_doc) → `adN/<id>.jpg`
    for f in sorted(x for x in TD.glob("_flow/bajadas-*/broll/*") if x.suffix.lower() in (".mp4", ".jpg", ".png", ".webp")):
        m = re.fullmatch(r"ad(\d+)-B(\d+)(?:-(\d+))?\.(?:mp4|jpg|png|webp)", f.name, re.I)
        if m and no_va.get(int(m.group(1))):
            out.append((f, None, no_va[int(m.group(1))]))
            continue
        b = por_n.get(int(m.group(1)), {}).get(int(m.group(2))) if m else None
        if not b:
            out.append((f, None, "no es un B-ROLL del PDF"))
            continue
        ad = TD / f"ad{m.group(1)}"
        ext = f.suffix.lower()
        d = ad / "_variantes" / f"{b['id']}__v{m.group(3)}{ext}" if m.group(3) else ad / f"{b['id']}{ext}"
        tam = f.stat().st_size
        igual = next((x for c in (ad, ad / "_variantes", ad / "b-roll") if c.is_dir() for x in c.glob(f"*{ext}")
                      if FI.es_id(x.stem, b["id"]) and x.stat().st_size == tam and filecmp.cmp(f, x, shallow=False)), None)
        if igual:
            out.append((f, None, "ya está"))
        elif d.exists():
            out.append((f, None, f"{d.relative_to(ad).as_posix()} ya existe y es OTRO archivo"))
        else:
            out.append((f, d, "copia"))
    return out


def copiar(plan):
    for o, d, _ in plan:
        if d and not d.exists():
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(o, d)


def hoja(TD, T, p, ident):
    """El `_CLIPS.md` de una pieza (texto) + resumen (a-roll ok/total, b-roll ok/total)."""
    ad = TD / f"ad{p['n']}"
    archivos = [f for f in ad.iterdir() if f.is_file() and f.suffix.lower() in MEDIA] if ad.is_dir() else []
    var = list((ad / "_variantes").glob("*")) if (ad / "_variantes").is_dir() else []
    usados = set()
    L = [f"# {TD.name} · ad{p['n']} — {p['titulo']}", ""]
    entregado = FINAL / f"{TD.name}-ad{p['n']}.mp4"
    guion = ""
    ed = TD / "_edicion.json"
    if ed.exists():
        guion = json.loads(ed.read_text(encoding="utf-8")).get("_default", {}).get("guion", "")
    if not guion:
        g = next((x for x in sorted(TN.guiones_dir(T).glob("mentra-*.md")) if "avatar-bloques" not in x.name), None)
        guion = str(g.relative_to(EDIC)).replace("\\", "/") if g else "—"
    t = re.match(r"[RH]\d+", T).group(0)
    refv = TD / "_referencias" / f"{p['ref']}.mp4"
    filas_a, filas_b, ok_a, ok_b, tot_b = [], [], 0, 0, 0
    # a-roll: por nombre = id (`c3-HOOK.mp4`) o por la identificación (voz contra el guión)
    # ids como los escribe desempacar_aroll (`ids_bloques`: etiqueta repetida → `-B<k>`; 12-11)
    for (i, etq, dice), id_ in zip(p["bloques"], FI.ids_bloques(p["n"], [e for _, e, _ in p["bloques"]])):
        hits = [f for f in archivos if FI.es_id(f.stem, id_)] + \
               [f for f in archivos if ident.get(f.name, ("", ""))[1] == id_]
        if hits:
            ok_a += 1
            usados.update(h.name for h in hits)
        filas_a.append(f"| {i} · {etq} | {dice.replace('|', '/')} | {' · '.join(sorted({h.name for h in hits})) or '**FALTA**'} |")
    for id_ in p["pov"]:
        hits = [f for f in archivos if FI.es_id(f.stem, id_)]
        ok_a += bool(hits)
        usados.update(h.name for h in hits)
        filas_a.append(f"| {id_} | (POV) | {' · '.join(h.name for h in hits) or '**FALTA**'} |")
    for b in p["brolls"]:
        va = b["va"] + (f" — «{b['ora']}»" if b["ora"] else "")
        if b["banco"]:
            filas_b.append(f"| {b['n']} | {b['que']} | {va} | del BANCO (no se genera): `{b['banco']}` |")
            continue
        tot_b += 1
        hits = [f for f in archivos if FI.es_id(f.stem, b["id"])]
        vs = [f for f in var if FI.es_id(f.stem, b["id"])]
        if hits:
            ok_b += 1
            usados.update(h.name for h in hits)
        clip = hits[0].name if hits else f"**FALTA** — prompt: MENTRA-{t}-PRODUCCION.pdf, pieza {p['n']}, B-ROLL {b['n']}"
        filas_b.append(f"| {b['n']} | {b['que']} | {va} | {clip}{f' (+{len(vs)} en _variantes)' if vs else ''} |")
    n_a = len(p["bloques"]) + len(p["pov"])
    audio = [f for f in archivos if f.suffix.lower() in AUDIO]
    falta = []
    if n_a and ok_a < n_a:
        falta.append(f"{n_a - ok_a} a-roll")
    if p["vo"] and not audio:
        falta.append("el audio del VO (.mp3/.wav de ElevenLabs)")
    if ok_b < tot_b:
        falta.append(f"{tot_b - ok_b} b-roll")
    if entregado.exists():
        estado = f"✅ ENTREGADO — `FINAL CLAUDE/{entregado.name}`"
    elif falta:
        estado = "falta " + " · ".join(falta) + " → todavía no se edita"
    elif (ad / "_FICHA.md").exists():
        estado = "✅ LISTO PARA EDITAR (clips mapeados a sus bloques; la ficha del editor está en `_FICHA.md`)"
    else:
        estado = "✅ material completo → preparar la edición (`mapear_pieza.py` → `ficha_pieza.py` → editor)"
    L += [f"- **Estado:** {estado}",
          f"- **Material:** a-roll {ok_a}/{n_a}" + (" · VO: " + ("audio ✓" if audio else "falta el audio") if p["vo"] else "")
          + f" · b-roll {ok_b}/{tot_b}" + (f" (+{len(p['brolls']) - tot_b} del banco)" if len(p["brolls"]) > tot_b else ""),
          f"- **Guión:** `EdicionClaude/{guion}` (sección «## {p['n']} ·»)",
          f"- **Doc de producción:** `MENTRA-{t}-PRODUCCION.pdf` (pieza {p['n']})",
          f"- **Referencia:** `{TD.name}/_referencias/{refv.name}`" + ("" if refv.exists() else " (⚠ no está en disco)")]
    if (ad / "_FICHA.md").exists():
        L.append("- **Ficha del editor:** `_FICHA.md` (se rehace antes de editar)")
    if p["vo"]:
        L += ["", "## VO (una sola lectura, verbatim)", "", p["vo"]]
    if filas_a:
        L += ["", "## A-roll", "", "| bloque | dice | clip |", "|---|---|---|"] + filas_a
    if filas_b:
        L += ["", "## B-roll", "", "| B-ROLL | qué es | va en | clip |", "|---|---|---|---|"] + filas_b
    otros = sorted(f.name for f in archivos if f.name not in usados)
    for sub in ("_imagenes",):
        if (ad / sub).is_dir():
            otros += [f"{sub}/{f.name}" for f in sorted((ad / sub).iterdir()) if f.is_file()]
    if otros:
        L += ["", "## Otros archivos en la carpeta", ""] + [f"- `{o}`" + ("  ← audio del VO" if Path(o).suffix.lower() in AUDIO
                                                                           else "  ← imagen madre del a-roll" if Path(o).suffix.lower() in IMG
                                                                           else "") for o in otros]
    L += ["", f"_Generado por `scripts/flow/ordenar_ads.py` el {time.strftime('%d-%m %H:%M')}; se rehace con el mismo comando._", ""]
    return "\n".join(L), (ok_a, n_a, ok_b, tot_b, estado)


def deshacer(f):
    d = json.loads(Path(f).read_text(encoding="utf-8"))
    n = 0
    for e in reversed(d["movidas"]):
        o, de = Path(e["origen"]), Path(e["destino"])
        if de.exists() and not o.exists():
            o.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(de), str(o))
            n += 1
    print(f"deshechas {n} de {len(d['movidas'])} movidas")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tandas", nargs="*")
    ap.add_argument("--aplicar", action="store_true")
    ap.add_argument("--deshacer")
    ap.add_argument("--doc", action="append", default=[], help="doc de Flow (el de asistido_flow/vigilar_bajadas); "
                    "sin él, <T>/_flow/<t>.md. Hace falta para copiar el b-roll de bajadas-*")
    a = ap.parse_args()
    if a.deshacer:
        return deshacer(a.deshacer)
    for T in a.tandas:
        TD = TN.dl_o(T, estricto=True)
        ps = piezas(TN.resolver(T).canon if TN.resolver(T) else T)
        ident = identificaciones(TD)
        print(f"\n=== {TD.name}: {len(ps)} piezas")
        nuevas = [f"ad{p['n']}" for p in ps if not (TD / f"ad{p['n']}").is_dir()]
        if nuevas:
            print("  carpetas nuevas: " + " ".join(nuevas))
        movidas, saltadas = [], []
        for o, d in plan_movidas(TD, ps, ident):
            dd, motivo = resolver_movida(TD, o, d)
            (movidas if dd else saltadas).append((o, dd or d, motivo))
        por = {}
        for o, dd, m in movidas:
            por.setdefault(m, []).append(o)
        for m, l in por.items():
            print(f"  mover ({m}): {len(l)}")
        for o, d, m in saltadas:
            print(f"  ⚠ NO se mueve {o.name}: {m}")
        docs = a.doc or [x for x in [TD / "_flow" / f"{re.match(r'[RH]\d+', TD.name).group(0).lower()}.md"] if x.exists()]
        copias = plan_copias(TD, re.match(r"[RH]\d+", TD.name).group(0), ps, docs)
        if copias:
            nc = sum(1 for _, d, _ in copias if d)
            print(f"  b-roll de _flow/bajadas-*: copiar {nc} · ya están {sum(1 for *_, m in copias if m == 'ya está')}")
            avisados = set()
            for o, d, m in copias:
                if not d and m != "ya está" and m not in avisados:
                    avisados.add(m)
                    print(f"  ⚠ NO se copia " + (m if m.startswith("ad") else f"{o.parent.parent.name}/broll/{o.name}: {m}"))
        if a.aplicar:
            for p in ps:
                (TD / f"ad{p['n']}").mkdir(exist_ok=True)
            log = []
            for o, dd, m in movidas:
                dd.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(o), str(dd))
                log.append({"origen": str(o), "destino": str(dd), "motivo": m})
            if log:
                f = TD / "_flow" / f"_MOVIDOS-{time.strftime('%Y%m%d-%H%M')}.json"
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(json.dumps({"generado": time.strftime("%F %T"), "movidas": log}, ensure_ascii=False, indent=1),
                             encoding="utf-8")
                print(f"  movidos {len(log)} · deshacer: python -P scripts/flow/ordenar_ads.py --deshacer \"{f}\"")
            copiar(copias)                       # COPIA: el original queda en bajadas-* (no entra en _MOVIDOS)
        for p in ps:
            txt, (oa, na, ob, nb, estado) = hoja(TD, T, p, ident)
            print(f"  ad{p['n']}: a-roll {oa}/{na} · b-roll {ob}/{nb} · {estado[:70]}")
            if a.aplicar:
                (TD / f"ad{p['n']}" / "_CLIPS.md").write_text(txt, encoding="utf-8")
    if not a.aplicar:
        print("\n(seco: nada se movió ni se escribió; --aplicar para hacerlo)")


if __name__ == "__main__":
    main()
