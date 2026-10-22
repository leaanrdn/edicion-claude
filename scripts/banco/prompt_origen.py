# -*- coding: utf-8 -*-
"""Mapa clip del BANCO -> PROMPT DE ORIGEN (el con que se generó), para R64-R69 (y las que sigan).

    python scripts/banco/prompt_origen.py            # todas las tandas con Downloads/RNN/_publicar_banco.json
    python scripts/banco/prompt_origen.py R68 R69    # sólo esas (el resto del JSON se conserva)
    python scripts/banco/prompt_origen.py --resumen  # sólo imprime el conteo del JSON existente

Escribe `BANCO CLIPS MENTRA LABS/_PROMPT_ORIGEN.json`:
    {ruta_relativa_en_el_banco: {tanda, pieza, plano, plano_titulo, prompt_imagen, prompt_video, ref_tramo,
                                 confianza, como, fuente, src}}
confianza: alta  = el nombre del archivo ES el id del plano (c1-HOOK-GINKGO, c5-ACT2_otoscopio) o «pNN_» (R64);
           media = asignación óptima por palabras del nombre de Flow vs. título+prompts del plano (puntaje >= UMBRAL
                   de armar_storyboard, importado, no copiado);
           baja  = relleno por orden/puntaje débil: NO usar para decidir «casi idéntico»;
           ninguna = sin prompt (p. ej. R65-ad1: clips REUSADOS del banco, copiados con `_origen.json`).
Fuentes del prompt: `guiones/RNN/_raw/broll-planos.json` · `_bloques-rnn.json` (broll) · `_raw/c<n>-planos.md` ·
tablas de `Downloads/MENTRA-R6x-R6y-PRODUCCION.md` («| **NN · título** … | **Nanobanana:** … · **Veo:** … |») ·
`guiones/R64/mentra-r64-broll-replica-nanobanana.md` («### N · a–b s …» + bloques ```). Pieza -> grupo: `adN`/`cN` -> `cN`.

ENGANCHE (sin tocar publicar.py): `publicar.py`/`armar_publicar_banco.py --publicar`, después de copiar, deben correr
    from prompt_origen import construir; construir(["R70"])      # o:  python scripts/banco/prompt_origen.py R70
`banco_para_doc._prompt_original()` lee este JSON primero (si existe) y sólo si no, usa su heurística vieja.
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
BANCO = DL / "BANCO CLIPS MENTRA LABS"
SALIDA = BANCO / "_PROMPT_ORIGEN.json"
sys.path.insert(0, str(EDIC / "scripts" / "guion"))
import armar_storyboard as AS  # noqa: E402  (asignación óptima nombre de Flow <-> plano; no se copia)

DOCS = {"R64": "MENTRA-R64-R65-PRODUCCION.md", "R65": "MENTRA-R64-R65-PRODUCCION.md",
        "R66": "MENTRA-R66-R67-PRODUCCION.md", "R67": "MENTRA-R66-R67-PRODUCCION.md",
        "R68": "MENTRA-R68-R69-PRODUCCION.md", "R69": "MENTRA-R68-R69-PRODUCCION.md"}


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def _tramo(txt):
    m = re.search(r"([\d]+(?:,\d+)?)\s*[-–]\s*([\d]+(?:,\d+)?)\s*s", txt or "")
    return [float(m.group(1).replace(",", ".")), float(m.group(2).replace(",", "."))] if m else None


def _leer(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return None


def planos_json(T):
    """broll-planos.json + _bloques (broll) -> registros."""
    out, vistos = [], set()
    g = EDIC / "guiones" / T
    fuentes = [(f, _leer(f)) for f in sorted(g.glob("_raw/*.json"))]
    b = _leer(g / f"_bloques-{T.lower()}.json") or {}
    fuentes.append((g / f"_bloques-{T.lower()}.json", b.get("broll") or []))
    for f, lst in fuentes:
        for x in (lst if isinstance(lst, list) else []):
            if not isinstance(x, dict) or not x.get("id") or x["id"] in vistos:
                continue
            vistos.add(x["id"])
            grp = (str(x.get("para", "")).split() or [x["id"].split("-")[0]])[0]
            out.append({"grp": grp, "id": x["id"], "titulo": x.get("titulo", ""), "nano": x.get("nanobanana", ""),
                        "veo": x.get("veo", ""), "ref": _tramo(x.get("nota", "")), "medio": "VIDEO",
                        "fuente": f.name})
    return out


def planos_md_raw(T):
    out = []
    for md in sorted((EDIC / "guiones" / T / "_raw").glob("c*-planos.md")):
        n = re.match(r"c(\d+)-planos", md.name).group(1)
        clips, _ = AS.plan_de(T, n)
        for c in clips or []:
            cu = c["cuerpo"]
            nb = re.search(r"`Nanobanana Pro:`\s*`(.+?)`", cu, re.S)
            ve = re.search(r"`Veo 3\.1:`\s*`(.+?)`", cu, re.S)
            out.append({"grp": f"c{n}", "id": f"c{n}-{c['num']}", "titulo": c["titulo"],
                        "nano": nb.group(1).strip() if nb else "", "veo": ve.group(1).strip() if ve else "",
                        "ref": list(c["ref"]) if c.get("ref") else None, "medio": c["medio"],
                        "fuente": md.name, "num": c["num"]})
    return out


def planos_doc_tabla(T, vistos):
    """Filas `| **NN · título** … | **Nanobanana:** X · **Veo:** Y |` del doc de producción, por sección `## Rxx · cN`."""
    doc = DL / DOCS.get(T, "")
    if not doc.exists():
        return []
    out, grp = [], None
    for ln in doc.read_text(encoding="utf-8").splitlines():
        h = re.match(rf"## {T} · c(\d+) ·", ln)
        if h:
            grp = f"c{h.group(1)}"
            continue
        if ln.startswith("## "):
            grp = None
        if not grp or not ln.startswith("|"):
            continue
        m = re.match(r"\|\s*\*\*(\d+)\s*·\s*([^*]+?)\*\*(.*?)\|\s*\*\*Nanobanana:\*\*\s*(.*?)\s*·\s*\*\*Veo:\*\*\s*(.*?)\s*\|\s*$", ln)
        if m:
            pid = f"{grp}-{m.group(1)}"
            if pid in vistos:
                continue
            out.append({"grp": grp, "id": pid, "titulo": m.group(2).strip(), "nano": m.group(4).strip(),
                        "veo": m.group(5).strip(), "ref": None, "medio": "VIDEO", "fuente": doc.name,
                        "num": m.group(1)})
    return out


def planos_r64_doc():
    """`### N · a–b s · d s · estilo — «NOMBRE»` + bloques ``` (Nanobanana / Veo), secciones `# R64 · cN`."""
    f = EDIC / "guiones" / "R64" / "mentra-r64-broll-replica-nanobanana.md"
    if not f.exists():
        return []
    out, grp = [], None
    for sec in re.split(r"\n(?=#{1,3} )", f.read_text(encoding="utf-8")):
        h = re.match(r"# R64 · c(\d+)", sec)
        if h:
            grp = f"c{h.group(1)}"
            continue
        m = re.match(r"### (\d+) ·([^\n]*)", sec)
        if not (m and grp):
            continue
        codes = re.findall(r"```(?:\w*\n)?(.*?)```", sec, re.S)
        if not codes:
            continue
        out.append({"grp": grp, "id": f"{grp}-p{int(m.group(1)):02d}", "titulo": m.group(2).strip(),
                    "nano": codes[0].strip(), "veo": codes[1].strip() if len(codes) > 1 else "",
                    "ref": _tramo(m.group(2)), "medio": "VIDEO", "fuente": f.name, "num": int(m.group(1))})
    return out


def planos_de(T):
    P = planos_json(T) + planos_md_raw(T)
    vistos = {p["id"] for p in P}
    P += planos_doc_tabla(T, vistos)
    if T == "R64":
        P += planos_r64_doc()
    return P


def _clave(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def grupo_de(pieza):
    m = re.match(r"(?:ad|c)(\d+)$", pieza)
    return f"c{m.group(1)}" if m else pieza


def registro(T, pieza, src, dest, p, conf, como):
    return {"tanda": T, "pieza": pieza, "plano": p["id"] if p else None,
            "plano_titulo": p["titulo"] if p else None, "prompt_imagen": p["nano"] if p else None,
            "prompt_video": p["veo"] if p else None, "ref_tramo": p["ref"] if p else None,
            "confianza": conf, "como": como, "fuente": p["fuente"] if p else None, "src": src}


def construir(tandas=None, verbose=True):
    previo = _leer(SALIDA) or {}
    res = {k: v for k, v in previo.items() if tandas and v.get("tanda") not in tandas}
    resumen = {}
    for pub in sorted(DL.glob("R*/_publicar_banco.json")):
        T = pub.parent.name
        if tandas and T not in tandas:
            continue
        cp = _leer(pub).get("copiar", {})
        P = planos_de(T)
        por_pieza = {}
        for src, dest in cp.items():
            por_pieza.setdefault(src.split("/")[0], []).append((src, dest))
        for pieza, lst in por_pieza.items():
            grp = grupo_de(pieza)
            pl = [p for p in P if p["grp"] == grp]
            pool = [p for p in pl if p["medio"] == "VIDEO"]
            sin = []
            # reuso del banco (b-roll copiado de otro clip, con _origen.json): no hay prompt propio
            reuso = (_dlx(T) / pieza / "broll" / "_origen.json").exists()
            archivos = []
            for src, dest in lst:
                stem = Path(src).stem
                base = re.sub(r"_\d{8,}.*$", "", stem)
                if reuso and Path(src).parent.name == "broll":
                    res[dest] = registro(T, pieza, src, dest, None, "ninguna", "clip REUSADO del banco (_origen.json)")
                    continue
                directo = None
                mp = re.match(r"p(\d+)[a-z]?_", stem)
                mn = re.match(r"(\d{1,2})(?:[a-z]*)$", stem)   # «12asd», «1»: el número ES el clip NN (R67-c6)
                if mn:
                    for p in pool:
                        if p["id"] == f"{grp}-{int(mn.group(1)):02d}":
                            directo = (p, "número del nombre = clip NN")
                for p in pool:
                    if _clave(base) == _clave(p["id"]) or _clave(base).startswith(_clave(p["id"])):
                        directo = (p, "nombre = id del plano")
                    elif mp and p["id"] == f"{grp}-p{int(mp.group(1)):02d}":
                        directo = (p, "pNN del nombre = plano NN del doc")
                    if directo:
                        break
                if directo:
                    res[dest] = registro(T, pieza, src, dest, directo[0], "alta", directo[1])
                else:
                    archivos.append((src, dest))
            if not archivos:
                continue
            usados = {r["plano"] for r in res.values() if r["tanda"] == T and r["pieza"] == pieza and r["plano"]}
            cand = [p for p in pool if p["id"] not in usados]
            files = [_dlx(T) / s for s, _ in archivos]
            clips = [{"num": p["id"], "titulo": p["titulo"], "cuerpo": p["nano"] + " " + p["veo"],
                      "medio": "VIDEO", "etq": ""} for p in cand]
            asign, _sob, por_orden = AS.asignar_archivos(clips, files) if clips else ({}, files, [])
            M = AS.puntajes(clips, files) if clips else []
            hechos = set()
            for i, f in asign.items():
                k = files.index(f)
                s, d = archivos[k]
                conf, como = ("baja", "relleno por ORDEN de generación") if i in por_orden else \
                    ("media", f"asignación óptima por palabras (puntaje {M[i][k]:.2f})")
                res[d] = registro(T, pieza, s, d, cand[i], conf, como)
                hechos.add(k)
            for k, (s, d) in enumerate(archivos):
                if k not in hechos:
                    # sin umbral: el plano de mayor puntaje, marcado «baja» (no decide «casi idéntico»)
                    mejor = max(range(len(cand)), key=lambda i: M[i][k], default=None)
                    if mejor is not None and M[mejor][k] >= 0.2:
                        res[d] = registro(T, pieza, s, d, cand[mejor], "baja", f"mejor puntaje {M[mejor][k]:.2f} (< umbral)")
                    else:
                        res[d] = registro(T, pieza, s, d, None, "ninguna", "sin plano que case")
        n = {}
        for r in res.values():
            if r["tanda"] == T:
                n[r["confianza"]] = n.get(r["confianza"], 0) + 1
        resumen[T] = n
    # sólo se guardan las rutas que existen en el banco
    res = {k: v for k, v in res.items() if (BANCO / k).exists() or v["confianza"] == "ninguna"}
    SALIDA.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    if verbose:
        for T, n in resumen.items():
            print(T, n)
        print(f"-> {SALIDA} · {len(res)} clips")
    return res


def prompt_de(ruta_rel):
    """Para banco_para_doc: el registro del clip si hay prompt (alta/media), si no None."""
    r = (_leer(SALIDA) or {}).get(str(ruta_rel).replace("\\", "/"))
    return r if r and r.get("prompt_imagen") is not None and r["confianza"] in ("alta", "media") else None


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if "--resumen" in sys.argv:
        import collections
        d = _leer(SALIDA) or {}
        print(collections.Counter((v["tanda"], v["confianza"]) for v in d.values()))
    else:
        construir([x.upper() for x in a] or None)
