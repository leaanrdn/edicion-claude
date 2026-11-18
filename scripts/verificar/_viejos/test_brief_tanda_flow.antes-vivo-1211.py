# -*- coding: utf-8 -*-
"""test_brief_tanda_flow.py — `scripts/flow/brief_tanda_flow.py` arma el brief de Flow de una tanda DESDE EL DOC (12-11,
HERRAMIENTA). Antes las tablas de `Downloads/<T>/_flow/brief-<t>.md` (madres, Iniciar, adjuntos de b-roll, copias)
se escribían a mano. Copia la forma de test_vigilar_bajadas.py (chk + fallas + exit 1).
PARIDAD con `Downloads/H74/_flow/brief-h74.md`, que se lee y NO se escribe: el doc se arma en un temporal con
`test_doc_flow_adjuntos.armar` + `doc_pdf` (el spec de H74 con los campos nuevos). Toda diferencia con el brief a mano
tiene que estar EXPLICADA en `ALIAS` como un error del coordinador o un dato que el spec no tiene. Si no, FALLA.
"""
import io
import re
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(EDIC / "scripts" / "flow"))
BRIEF = DL / "H74" / "_flow" / "brief-h74.md"

# brief a mano → lo que da el spec, y por qué difiere
ALIAS = {
    "H74c3 Garita MADRE": ("H74c3 GuardiaGarita MADRE", "nombre corto del coordinador; el spec llama la imagen «Guardia en la garita»"),
    "H74c5 Taller MADRE": ("H74c5 MecanicoTaller MADRE", "nombre corto del coordinador; el spec dice «Mecanico en el taller»"),
    "H74c6 Dormitorio MADRE": ("H74c6 EnfermeraDormitorio MADRE", "nombre corto del coordinador; el spec dice «Enfermera en el dormitorio»"),
    "H74c1 Pizarra MADRE": ("H74c1 PizarraBlanco MADRE", "nombre corto del coordinador; el spec dice «Pizarra en blanco»"),
    "H74c1 CicloCerrado": ("H74c1 Circulo", "nombre propio del coordinador (él mismo anota «el doc la llama «Círculo»»)"),
    "H74c1 CicloAbierto": ("H74c1 CirculoAbierto", "nombre propio del coordinador; el spec dice «Círculo abierto»"),
}
CASO = "sólo mayúsculas: el doc muestra «Bocaventilador» (legible), el spec dice «BocaVentilador»"

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


def _celdas(ln):
    return [c.strip() for c in ln.strip().strip("|").split("|")]


def _nombres(cel):
    """«`a` + `b`» → {a, b} · «nada» / «— (sin adjuntos)» → set()."""
    return {x for x in re.findall(r"`([^`]+)`", cel)}


def a_mano(txt):
    """El brief a mano → (img {(pieza, imgN): (renombrar, adjuntos|None, copia_de|None)}, ini {(pieza, bK): ren},
    broll {(pieza, K): adjuntos})."""
    img, ini, br = {}, {}, {}
    sec = ""
    for ln in txt.splitlines():
        if ln.startswith("## "):
            sec = ln[3:]
            continue
        if not ln.startswith("|") or set(ln) <= set("|-: "):
            continue
        c = _celdas(ln)
        if c[0] in ("etiqueta", "pieza", "bloques"):
            continue
        if sec.startswith("Madres"):                       # | `ad3 img1` | `ren` | `a` + `b` |
            p, im = c[0].strip("`").split()
            img[(p, im)] = (c[1].strip("`"), _nombres(c[2]), None)
        elif sec.startswith("Fotograma"):                   # | ad3 | `b1`–`b9` | `ren` |
            a, b = (int(x) for x in re.findall(r"b(\d+)", c[1]))
            for k in range(a, b + 1):
                ini[(c[0], f"b{k}")] = c[2].strip("`")
        elif sec.startswith("Adjuntos"):                    # | ad3 | B2 · B4 · B5 (…) | nada | … |
            for k in re.findall(r"B(\d+)", c[1].split("(")[0]):
                br[(c[0], int(k))] = _nombres(c[2])
        elif sec.startswith("ad1"):
            if len(c) == 3 and c[0].startswith("`img"):     # | `img2 derivada` | `ren` | `copia de` |
                im = c[0].strip("`").split()[0]
                de = re.findall(r"`([^`]+)`", c[2])
                img[("ad1", im)] = (c[1].strip("`"), set() if not de else None, de[0] if de else None)
            elif len(c) == 2:                               # | `b2` · `b3` | `ren` |
                for k in re.findall(r"b(\d+)", c[0]):
                    ini[("ad1", f"b{k}")] = c[1].strip("`")
        elif sec.startswith("ad4") and len(c) == 4:         # | `img1` | `ren` | `avatar` | `b1` |
            im = c[0].strip("`")
            img[("ad4", im)] = (c[1].strip("`"), _nombres(c[2]), None)
            ini[("ad4", c[3].strip("`"))] = c[1].strip("`")
    return img, ini, br


def del_doc(D):
    """`brief_tanda_flow.datos` → el mismo formato que `a_mano`."""
    img, ini, br = {}, {}, {}
    for n, p in D.items():
        pz = f"ad{n}"
        for x in p["img"]:
            img[(pz, x["et"])] = (x["ren"], set(x["adj"]) if x["adj"] is not None else None, x["copia"])
        for k, r in p["ini"].items():
            ini[(pz, k)] = r
        for x in p["broll"]:
            br[(pz, x["K"])] = set(x["adj"]) if x["adj"] is not None else {x["copia"]}
    return img, ini, br


def igual(a, b, expl):
    """¿`a` (a mano) y `b` (del doc) son lo mismo, salvo diferencias explicadas? Anota la explicación en `expl`."""
    if a == b:
        return True
    if isinstance(a, str) and isinstance(b, str):
        if a in ALIAS and ALIAS[a][0] == b:
            expl.add(f"«{a}» → «{b}»: {ALIAS[a][1]}")
            return True
        if a.lower() == b.lower():
            expl.add(f"«{a}» → «{b}»: {CASO}")
            return True
        return False
    if isinstance(a, set) and isinstance(b, set):
        return len(a) == len(b) and all(any(igual(x, y, expl) for y in b) for x in a)
    if isinstance(a, tuple) and isinstance(b, tuple):
        return len(a) == len(b) and all(igual(x, y, expl) for x, y in zip(a, b))
    return False


if __name__ == "__main__":
    try:
        import brief_tanda_flow as BT
    except ImportError as e:
        chk("existe scripts/flow/brief_tanda_flow.py", False, f"({e})")
        print(f"\n{len(fallas)} FALLA(S): " + " · ".join(fallas))
        sys.exit(1)
    from test_doc_flow_adjuntos import armar, doc_pdf

    antes = BRIEF.stat().st_mtime if BRIEF.exists() else None
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        r, bmd = armar(td)
        chk("el doc de H74 se arma en el temporal", r.returncode == 0, r.stdout[-300:])
        md = doc_pdf(td, bmd)
        D = BT.datos("H74", [md])
        hi, hn, hb = a_mano(BRIEF.read_text(encoding="utf-8"))
        di, dn, db = del_doc(D)
        expl = set()
        for nombre, H, Dd in (("imágenes (renombrar · adjuntos · copia de)", hi, di),
                              ("Iniciar de cada bloque a-roll", hn, dn), ("adjuntos de b-roll y clips mudos", hb, db)):
            falta = sorted(set(H) - set(Dd))
            sobra = sorted(set(Dd) - set(H))
            mal = [(k, H[k], Dd[k]) for k in sorted(set(H) & set(Dd), key=str) if not igual(H[k], Dd[k], expl)]
            chk(f"paridad · {nombre}: {len(H)} del brief a mano", not falta and not sobra and not mal,
                f"(faltan {falta[:4]} · sobran {sobra[:4]} · distintas {mal[:3]})")
        chk("los videos de b-roll van con Iniciar = su imagen «H74c<N> B<K>»",
            all(x["ini_video"] == f"H74c{n}" + f" B{x['K']}" for n, p in D.items() for x in p["broll"]))
        print("\n  diferencias explicadas:")
        for e in sorted(expl):
            print("   ·", e)

        # el brief: plantilla + tablas, sin marcadores sin llenar
        txt = BT.armar_brief("H74", [md], doc_rel="../MENTRA-H74-PRODUCCION.md", x1="ad1")
        chk("el brief sale de la plantilla con las tablas", "| `ad3 img1` |" in txt and "H74c6 B3" in txt
            and "vigilar_bajadas.py H74 --doc ../MENTRA-H74-PRODUCCION.md --x1 ad1" in txt
            and not re.search(r"\{(T|t|DOC|X1|TABLAS|FECHA|CARPETA)\}", txt), f"({len(txt)} car.)")

        # la CLI: stdout por defecto; --out no pisa sin --pisar; con --pisar, copia en _viejos/
        cli = [sys.executable, "-P", str(EDIC / "scripts/flow/brief_tanda_flow.py"), "H74", "--doc", str(md)]
        env = {**__import__("os").environ, "PYTHONIOENCODING": "utf-8"}
        r1 = subprocess.run(cli, capture_output=True, text=True, encoding="utf-8", env=env)
        chk("sin --out imprime y no escribe", r1.returncode == 0 and "## Imágenes" in r1.stdout)
        out = td / "brief-h74.md"
        out.write_text("a mano\n", encoding="utf-8")
        r2 = subprocess.run(cli + ["--out", str(out)], capture_output=True, text=True, encoding="utf-8", env=env)
        chk("--out sobre un brief existente sin --pisar → no lo toca", r2.returncode != 0
            and out.read_text(encoding="utf-8") == "a mano\n", r2.stdout[-200:] + r2.stderr[-200:])
        r3 = subprocess.run(cli + ["--out", str(out), "--pisar"], capture_output=True, text=True, encoding="utf-8", env=env)
        viejos = list((td / "_viejos").glob("brief-h74*.md"))
        chk("--pisar escribe y deja el anterior en _viejos/", r3.returncode == 0 and "## Imágenes" in
            out.read_text(encoding="utf-8") and viejos and viejos[0].read_text(encoding="utf-8") == "a mano\n")
    chk("brief-h74.md (el de los agentes) no se tocó", (BRIEF.stat().st_mtime if BRIEF.exists() else None) == antes)

    print("\n" + ("OK" if not fallas else f"{len(fallas)} FALLA(S): " + " · ".join(fallas)))
    sys.exit(1 if fallas else 0)
