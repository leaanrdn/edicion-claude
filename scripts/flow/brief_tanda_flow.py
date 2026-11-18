# -*- coding: utf-8 -*-
"""brief_tanda_flow.py — el brief de Flow de una tanda (lo propio: madres, derivadas, Iniciar de cada bloque, adjuntos
de cada b-roll) armado DESDE EL DOC de producción.

12-11: hasta H74 esas tablas las escribía el coordinador A MANO en `Downloads/<T>/_flow/brief-<t>.md`, copiando del
doc y de su cabeza (el doc sólo decía «adjuntá la foto del frasco»: el avatar y los renombres no estaban en ningún
lado). Ahora el doc trae, en cada imagen, la línea `_adjuntá: … → renombrar «…»` que sale del SPEC
(`scripts/pdf/avatar_a_adjuntar.adjuntos_flow`), y esto la lee con el MISMO parser que pegan los agentes
(`asistido_flow.unidades`, como `vigilar_bajadas.py`). La parte fija es `BRIEF-TANDA-PLANTILLA.md`.

    python -P scripts/flow/brief_tanda_flow.py <T> --doc <md> [--doc …] [--x1 ad1,ad4] [--out <brief.md> [--pisar]]
        --doc    el doc de producción (el mismo de `asistido_flow.py --doc`); se puede repetir
        --x1     piezas con a-roll ×1 (pizarra faceless = Omni 10 s ×1); pasa igual a la línea de `vigilar_bajadas.py`
        --out    escribe ahí (sin --out, imprime). Si ya existe, NO lo pisa salvo --pisar (y el anterior va a _viejos/)

El criterio de cada pieza, las pestañas y la endcard no están en el spec: los agrega el coordinador abajo del brief.
Test: `scripts/verificar/test_brief_tanda_flow.py` (paridad con brief-h74.md, el último escrito a mano).
"""
import argparse
import os
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import asistido_flow as A  # noqa: E402

DL = Path.home() / "Downloads"
EDIC = Path(__file__).resolve().parents[2]
PLANTILLA = Path(__file__).resolve().parent / "BRIEF-TANDA-PLANTILLA.md"
FLOW_RE = re.compile(r"^_(?:adjuntá: (?P<adj>.*?)|copia de «(?P<copia>[^»]+)»(?: \+ adjuntá (?P<mas>.*?))?)_"
                     r" → renombrar «(?P<ren>[^»]+)»\s*$", re.M)
PASO_RE = re.compile(r"^#### Paso \d+ · (?:madre|derivada de .+?) — (?P<nom>.+) \(Nanobanana\)\s*$", re.M)
TIT_RE = re.compile(r"^\*\*(?:B-ROLL \d+[a-z]? · |\d{1,2} · )(?P<tit>.+?)(?: · va en | · \[| — |\*\*\s*$)", re.M)


def _adjuntos(s):
    """«`a` + `b`» → [a, b] · «la imagen «X»» → [X] · «nada (sólo texto)» → [] · None → None."""
    if s is None:
        return None
    if s.startswith("nada"):
        return []
    out = []
    for parte in re.split(r"\s+\+\s+", s.strip()):
        m = re.fullmatch(r"`([^`]+)`|la imagen «([^»]+)»", parte.strip())
        out.append((m.group(1) or m.group(2)) if m else parte.strip())
    return out


def _en_orden(sec):
    """«El video, en orden» → {n.º de bloque: nombre de su imagen} (la columna «imagen», sin «(madre …)»)."""
    m = re.search(r"^### El video, en orden\s*$(.*?)(?=^#|\Z)", sec, re.M | re.S)
    out = {}
    for ln in (m.group(1) if m else "").splitlines():
        c = [x.strip() for x in ln.strip().strip("|").split("|")]
        if len(c) >= 4 and c[0].isdigit():
            out[int(c[0])] = re.sub(r"\s*\((?:madre|derivada de)[^)]*\)\s*$", "", c[-1])
    return out


def _pieza(sec):
    p = {"img": [], "ini": {}, "broll": [], "aroll": [], "avisos": []}
    ren_de, bloques = {}, []
    for clase, et, t, ctx in A.unidades(sec, con_ctx=True):
        f = list(FLOW_RE.finditer(ctx))
        f = f[-1] if f else None
        if clase == "aroll":
            bloques.append(et)
            p["aroll"].append({"b": et, "prompt": t})       # (13-11, Cola Flow 0.7.2.18) el texto, para cola.py
            continue
        if clase == "broll" and et.endswith(("-video", "-fija")):
            for x in p["broll"]:                            # (13-11) el «Veo:» va con SU imagen (el B<K> de arriba)
                if x["K"] == int(re.match(r"B(\d+)", et).group(1)):
                    if et.endswith("-fija"):                # (13-11, H76) IMAGEN fija: no hay video, se baja la imagen
                        x["fija"] = True
                    else:
                        x["prompt_video"] = t
            continue
        if not f:
            p["avisos"].append(f"{et}: el doc no trae la línea «adjuntá … → renombrar» (¿doc armado antes del 12-11?)")
            continue
        adj = _adjuntos(f["adj"]) if f["copia"] is None else _adjuntos(f["mas"])
        if clase == "img":
            mp = list(PASO_RE.finditer(ctx))
            nom = mp[-1].group("nom").strip() if mp else et
            ren_de[nom] = f["ren"]
            p["img"].append({"et": et.split()[0], "nombre": nom, "ren": f["ren"], "adj": adj, "copia": f["copia"],
                             "prompt": t})
        else:
            mt = list(TIT_RE.finditer(ctx))
            p["broll"].append({"K": int(re.match(r"B(\d+)", et).group(1)), "titulo": mt[-1].group("tit").strip()
                               if mt else "", "ren": f["ren"], "adj": adj, "copia": f["copia"], "ini_video": f["ren"],
                               "prompt_imagen": t, "prompt_video": None})
        p["avisos"] += [f"{et}: {a}" for a in adj or [] if a.startswith("⚠")]
    orden = _en_orden(sec)
    for b in bloques:
        nom = orden.get(int(b[1:]))
        if nom in ren_de:
            p["ini"][b] = ren_de[nom]
        else:
            p["avisos"].append(f"{b}: no encuentro su imagen («{nom}») en «El video, en orden»")
    return p


def datos(T, docs):
    """{N: {img: [{et, nombre, ren, adj, copia, prompt}], ini: {bK: renombre}, broll: [{K, titulo, ren, adj, copia,
    ini_video, prompt_imagen, prompt_video}], aroll: [{b, prompt}], encabezado, avisos}} de cada pieza `## <T> · c<N>`
    de los docs. adj = None en una copia sin adjuntos extra. (13-11, 0.7.2.18) los textos y el encabezado son para
    `cola.py` (la cola de Cola Flow sale de acá, no de una 2.ª lectura del doc); el brief no los usa."""
    out = {}
    for d in docs:
        txt = Path(d).read_text(encoding="utf-8", errors="replace")
        for n in sorted({int(m) for m in re.findall(rf"^## {re.escape(T)} · c(\d+)\b", txt, re.M)}):
            if n not in out:
                out[n] = _pieza(A.seccion(Path(d), T, n))
                enc = re.search(rf"^## {re.escape(T)} · c{n}\b(.*)$", txt, re.M)
                out[n]["encabezado"] = enc.group(1).strip(" ·") if enc else ""
    return out


def _c(xs):
    return " + ".join(f"`{x}`" for x in xs) if xs else "nada"


def _tablas(D, x1):
    L = ["## Imágenes (madres y derivadas)", "", "| etiqueta | renombrar | adjuntos / copia de |", "|---|---|---|"]
    for n, p in D.items():
        for x in p["img"]:
            q = (f"copia de `{x['copia']}`" + (f" + {_c(x['adj'])}" if x["adj"] else "")) if x["copia"] else _c(x["adj"])
            L.append(f"| `ad{n} {x['et']}` | `{x['ren']}` | {q} |")
    # 15-11 Leandro: a-roll SIEMPRE Video · Ingredientes; la madre/derivada va como INGREDIENTE, NUNCA en «Iniciar»
    L += ["", "## Ingrediente (madre/derivada) de cada bloque a-roll — Video · Ingredientes, NUNCA en «Iniciar»", "",
          "| pieza | bloques | ingrediente | × |", "|---|---|---|---|"]
    for n, p in D.items():
        tramos = []                                      # bloques seguidos con el mismo Iniciar, en una fila
        for b, r in p["ini"].items():
            if tramos and tramos[-1][1] == r and int(b[1:]) == int(tramos[-1][0][-1][1:]) + 1:
                tramos[-1][0].append(b)
            else:
                tramos.append(([b], r))
        for bs, r in tramos:
            rango = f"`{bs[0]}`" + (f"–`{bs[-1]}`" if len(bs) > 1 else "")
            L.append(f"| ad{n} | {rango} | `{r}` | {'1' if f'ad{n}' in x1 else '2'} |")
    L += ["", "## B-roll y clips mudos: qué se adjunta en la imagen", "",
          "| pieza | b-roll | adjuntos / copia de | Iniciar del video |", "|---|---|---|---|"]
    for n, p in D.items():
        for x in p["broll"]:
            q = (f"copia de `{x['copia']}`" + (f" + {_c(x['adj'])}" if x["adj"] else "")) if x["copia"] else _c(x["adj"])
            ini = "— IMAGEN fija: no se anima, se baja la imagen" if x.get("fija") else f"`{x['ini_video']}`"   # 13-11, H76
            L.append(f"| ad{n} | B{x['K']}" + (f" ({x['titulo']})" if x["titulo"] else "") + f" | {q} | {ini} |")
    av = [f"- ad{n} {a}" for n, p in D.items() for a in p["avisos"]]
    if av:
        L += ["", "## ⚠ Avisos (corregir el spec y rearmar el doc)", ""] + av
    return "\n".join(L)


def _carpeta(T):
    """`Downloads/<T>-LEAN/` o `Downloads/<T>/` — la regla de `bitacora_flow.carpeta`, sin crear nada."""
    lean = DL / f"{T}-LEAN"
    return f"Downloads/{T}-LEAN/" if lean.is_dir() or not (DL / T).is_dir() else f"Downloads/{T}/"


def armar_brief(T, docs, doc_rel=None, x1=""):
    T = T.upper().removesuffix("-LEAN")
    x1s = {x.strip() for x in str(x1 or "").split(",") if x.strip()}
    D = datos(T, docs)
    if not D:
        raise SystemExit(f"✗ ninguna sección «## {T} · c<N>» en {', '.join(map(str, docs))}")
    if doc_rel is None:
        doc_rel = os.path.relpath(Path(docs[0]).resolve(), EDIC).replace("\\", "/")
    rep = {"{T}": T, "{t}": T.lower(), "{DOC}": doc_rel, "{X1}": f" --x1 {','.join(sorted(x1s))}" if x1s else "",
           "{CARPETA}": _carpeta(T), "{FECHA}": datetime.now().strftime("%d-%m"), "{TABLAS}": _tablas(D, x1s)}
    txt = PLANTILLA.read_text(encoding="utf-8")
    for k, v in rep.items():
        txt = txt.replace(k, v)
    return txt


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("T")
    ap.add_argument("--doc", action="append", required=True)
    ap.add_argument("--x1", default="")
    ap.add_argument("--out")
    ap.add_argument("--pisar", action="store_true")
    a = ap.parse_args(argv)
    txt = armar_brief(a.T, a.doc, x1=a.x1)
    if not a.out:
        print(txt)
        return 0
    out = Path(a.out)
    if out.exists():
        if not a.pisar:
            print(f"✗ {out} ya existe (puede ser el brief a mano que leen los agentes): no lo piso. --pisar para "
                  f"reemplazarlo (el anterior queda en {out.parent / '_viejos'}).")
            return 1
        (out.parent / "_viejos").mkdir(exist_ok=True)
        shutil.copy2(out, out.parent / "_viejos" / f"{out.stem}.antes-{datetime.now():%Y%m%d-%H%M%S}{out.suffix}")
    out.write_text(txt, encoding="utf-8")
    print(f"OK -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
