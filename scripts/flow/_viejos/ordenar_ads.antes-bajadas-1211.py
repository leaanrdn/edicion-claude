# -*- coding: utf-8 -*-
"""ordenar_ads.py — cada renovada con UNA carpeta por ad y nada suelto en Descargas.

Nació el 07-11 (Leandro: «donde tienes ordenados los clips? no quiero que esten en la carpeta Descargas, y menos
desorganizados, sueltos» · «haces una carpeta de cada ad, dentro de cada renovada. en la carpeta de cada ad ubicas los
clips que correspondan entre b-rolls y a-roll. y con el resto de info necesaria para la edición»).

    python -P scripts/flow/ordenar_ads.py H70 H71 H72 H73            # informa: nada se mueve ni se escribe
    python -P scripts/flow/ordenar_ads.py H70 H71 H72 H73 --aplicar  # mueve + escribe adN/_CLIPS.md
    python -P scripts/flow/ordenar_ads.py --deshacer <T>/_flow/_MOVIDOS-<fecha>.json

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
    for i, etq, dice in p["bloques"]:
        id_ = FI.id_aroll(p["n"], etq)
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
        for p in ps:
            txt, (oa, na, ob, nb, estado) = hoja(TD, T, p, ident)
            print(f"  ad{p['n']}: a-roll {oa}/{na} · b-roll {ob}/{nb} · {estado[:70]}")
            if a.aplicar:
                (TD / f"ad{p['n']}" / "_CLIPS.md").write_text(txt, encoding="utf-8")
    if not a.aplicar:
        print("\n(seco: nada se movió ni se escribió; --aplicar para hacerlo)")


if __name__ == "__main__":
    main()
