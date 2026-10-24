"""Gate: ningun b-roll ya usado en OTRO proyecto FOUNDER (ni en otra pieza de la misma renovada). NO declarable (11-10).

Uso:
  python scripts/banco/broll_reuso_founder.py FOUNDER/FOUNDER-H22 ad3      # una pieza (rc 1 si hay reuso)
  python scripts/banco/broll_reuso_founder.py FOUNDER/FOUNDER-H22          # todas las piezas del proyecto
  python scripts/banco/broll_reuso_founder.py FOUNDER/FOUNDER-H22 --libres sublingual/3d [--n 40]
El proyecto puede ser nombre relativo a Downloads, ruta absoluta, o el nombre suelto (FOUNDER-H22).

Clave = nombre de archivo (stem, minusculas). Fuentes del uso:
  <proy>/ad*/edit/{compose,split,job}.json (claves src/clip, tambien en pips[]/fondos/inserts), `_BROLL-USADOS.md` de cada
  proyecto (Downloads/FOUNDER/*, FOUNDER/GON/*), `ALEJO-EDIT/_HISTORIAL.md`, y los compose.json de ALEJO-EDIT/adh*/edit.
Excluye capturas (comments/), cuerpo compartido (CUERPO+CTANOCHE), endcard y todo lo que no sea del banco.
"""
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

DL = Path(r"C:\Users\user\Downloads")
FOUNDER = DL / "FOUNDER"
BANCO = DL / "BANCO CLIPS MENTRA LABS"
EXT = (".mp4", ".mov", ".webm", ".mkv", ".m4v")
CARPETAS = {p.name.lower() for p in BANCO.iterdir() if p.is_dir() and not p.name.startswith("_")} if BANCO.is_dir() else set()
CARPETAS |= {"aislamiento", "alivio", "frasco", "ingredientes", "insomnio", "medico", "niebla-fatiga", "oido", "otros",
             "pastillas", "pitido", "stock", "sublingual", "web-carrito"}
_DIRS = "|".join(re.escape(c) for c in sorted(CARPETAS, key=len, reverse=True))
RE_MD = re.compile(r"(?:%s)/[^|`\n]*?\.(?:mp4|mov|webm|mkv|m4v)|(?:%s)/[^\s|`]+" % (_DIRS, _DIRS), re.I)
EXCL = ("comments", "cuerpo+ctanoche", "endcard")
CLAVES = ("src", "clip")
REP = set()    # (proy, pieza, stem): el MISMO clip 2+ veces dentro de un json de la pieza (repeticion dentro del video)
PIEZA_RE = re.compile(r"^adh?\d+$", re.I)


STOCK_ID = re.compile(r"(pexels|mixkit)[_-]?(\d{5,})")
COPIA = re.compile(r"(?:\s*\(\d+\)|\s+-\s+copia(?:\s*\(\d+\))?)+$", re.I)


def stem(p):
    """Clave del clip = nombre de archivo sin extensión, en minúsculas y SIN sufijo de copia (« (1)», « - copia»):
    11-10 (H21 ad3) `--libres` dio `Hands_lift_…633 (1).mp4` como libre siendo copia del original usado en R2-GON/LEJO,
    y el gate sólo lo agarró porque el ledger cortó el nombre en el espacio. Una copia es el MISMO clip."""
    n = re.split(r"[\\/]", p.strip())[-1]
    if n.lower().endswith(EXT):
        n = n.rsplit(".", 1)[0]
    n = COPIA.sub("", n).lower()
    m = STOCK_ID.search(n)          # 21-10: stock por ID (pexels_<id>/mixkit_<id>): mismo clip con otro nombre/descripcion = el MISMO
    return "stock:%s_%s" % (m.group(1), m.group(2)) if m else n


def rel_banco(p):
    """-> ruta relativa al banco si 's' es un clip del banco; si no None."""
    s = p.replace("\\", "/")
    low = s.lower()
    if any(x in low for x in EXCL):
        return None
    i = low.find("banco clips mentra labs/")
    if i >= 0:
        s = s[i + len("banco clips mentra labs/"):]
    elif "clips mentra labs/" in low:
        s = s[low.find("clips mentra labs/") + len("clips mentra labs/"):]
    if s.split("/")[0].lower() not in CARPETAS:
        return None
    if not s.lower().endswith(EXT):
        return None
    return s


def claves_json(o, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in CLAVES and isinstance(v, str):
                r = rel_banco(v)
                if r:
                    out[stem(r)] += 1
            else:
                claves_json(v, out)
    elif isinstance(o, list):
        for v in o:
            claves_json(v, out)


def clips_de_md(texto):
    texto = re.sub(r"(?i)first pitido/", "first_pitido/", texto)   # la unica carpeta del banco con espacio
    return {stem(m) for m in RE_MD.findall(texto) if not any(x in m.lower() for x in EXCL)}


def pitidos():
    """21-10 (Leandro, reglas/BROLL.md § Origen del b-roll): clips de PITIDO EN EL OIDO (banco `pitido/`, `pitido/first pitido/`)
    se pueden usar SIEMPRE aunque ya salieran en otro FOUNDER; dentro de un mismo video siguen sin repetirse."""
    return exentos()


def _stems_de(carpeta):
    b = BANCO / carpeta
    return {stem(f.name) for f in b.rglob("*") if f.is_file() and f.suffix.lower() in EXT} if b.is_dir() else set()


def exentos():
    """Clips de las carpetas EXENTAS del gate: la lista vive en scripts/comun/decisiones/exenciones_reuso.json (pitido/ 21-10;
    sublingual 3D 24-10, §33): se pueden usar aunque ya salieran en otra renovada FOUNDER; dentro del mismo video no se repiten."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from comun import decisiones
    out = set()
    for c in decisiones.valor("exenciones_reuso", "carpetas_exentas"):
        out |= _stems_de(c)
    return out


def sublinguales():
    return _stems_de("sublingual")


def nombre_proyecto(p):
    r = p.relative_to(FOUNDER).parts
    return "GON/" + r[1] if r[0] == "GON" and len(r) > 1 else r[0]


def dir_proyecto(arg):
    a = Path(arg)
    for c in (a, DL / arg, FOUNDER / arg, FOUNDER / "GON" / arg):
        if c.is_dir():
            return c
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))   # 16-10: carpeta con el TIPO (FOUNDER-H39-FIN-DE-ANIO)
    import tanda_nombre as _TN
    c = _TN.dl_dir(arg)
    if c.is_dir():
        return c
    sys.exit(f"!! no encuentro el proyecto {arg}")


def reunir():
    """-> uso: {stem: set((proyecto, pieza, fuente))}"""
    uso = {}

    def add(st, proy, pieza, fuente):
        uso.setdefault(st, set()).add((proy, pieza, fuente))

    # ledgers
    # 24-10: también `_BROLL-USADOS-H60.md` / `-H63.md` (con sufijo); antes no se leían y lo entregado de una V1 quedaba libre
    mds = list(FOUNDER.glob("*/_BROLL-USADOS*.md")) + list(FOUNDER.glob("GON/*/_BROLL-USADOS*.md"))
    for md in mds:
        proy = nombre_proyecto(md.parent)
        for ln in md.read_text(encoding="utf8", errors="ignore").splitlines():
            if "_BROLL-USADOS" in ln:
                continue
            pieza = "?"
            m = re.match(r"\|\s*(ad[\w-]*)\s*\|", ln, re.I)
            if m:
                pieza = m.group(1).lower()
            for st in clips_de_md(ln):
                add(st, proy, pieza, "ledger")
    h = FOUNDER / "ALEJO-EDIT" / "_HISTORIAL.md"
    if h.exists():
        for ln in h.read_text(encoding="utf8", errors="ignore").splitlines():
            for st in clips_de_md(ln):
                add(st, "ALEJO-EDIT", "?", "historial")
    # jsons de edicion (solo ad*/edit directo; se podan carpetas _bak/_old/_backup)
    for raiz, dirs, files in os.walk(FOUNDER):
        rp = Path(raiz)
        dirs[:] = [d for d in dirs if not d.startswith("_") and not d.endswith("CRUDOS") and "bak" not in d.lower()
                   and d not in ("node_modules", "segs", "transcripts", "pip", "fonts")]
        if rp.name == "edit" and PIEZA_RE.match(rp.parent.name):
            proy = nombre_proyecto(rp)
            pieza = rp.parent.name.lower()
            for fn in ("compose.json", "split.json", "job.json"):
                f = rp / fn
                if f.exists():
                    try:
                        s = Counter()
                        claves_json(json.loads(f.read_text(encoding="utf8", errors="ignore")), s)
                    except Exception:
                        continue
                    for st in s:
                        add(st, proy, pieza, fn)
                        if s[st] > 1:
                            REP.add((proy, pieza, st))
            dirs[:] = []
    return uso


def es_founder(proy):
    """True si el proyecto (nombre/ruta) es de la familia FOUNDER (Downloads/FOUNDER/... o nombre FOUNDER-*)."""
    a = str(proy).replace("\\", "/").strip("/").upper()
    return a.startswith("FOUNDER") or "/FOUNDER/" in a or a.startswith("GON/")


def usados_por_otros(proy_arg, pieza=None):
    """-> set de stems que el gate marcaria como reuso para (proy, pieza): usados en otro proyecto FOUNDER (incl. GON/*)
    o en otra pieza del mismo proyecto. Misma fuente (`reunir`) y misma regla que el gate. pieza=None: se excluye lo de
    toda pieza con nombre del propio proyecto (conservador). Fila de ledger sin pieza ('?') del propio proyecto no cuenta."""
    proy = nombre_proyecto(dir_proyecto(proy_arg))
    pieza = pieza.lower() if pieza else None
    out = set()
    pit = pitidos()
    for st, v in reunir().items():
        if st in pit:
            continue
        if any(not (pr == proy and (p == "?" or p == pieza)) for (pr, p, _) in v):
            out.add(st)
    return out


def indice_gemini():
    f = BANCO / "_INDICE_GEMINI.json"
    try:
        d = json.loads(f.read_text(encoding="utf8"))
    except Exception:
        return {}
    items = d.items() if isinstance(d, dict) else [(x.get("clip") or x.get("archivo"), x) for x in d]
    return {k.replace("\\", "/"): v for k, v in items if isinstance(k, str)}


def libres(carpeta, n):
    uso = reunir()
    for st in pitidos():
        uso.pop(st, None)
    idx = indice_gemini()
    base = BANCO / carpeta
    if not base.is_dir():
        sys.exit(f"!! no existe {base}")
    pref = carpeta.replace("\\", "/").strip("/") + "/"
    total = sin_uso = con_desc = 0
    filas = []
    for f in sorted(base.rglob("*")):
        if not f.is_file() or f.suffix.lower() not in EXT:
            continue
        total += 1
        if stem(f.name) in uso:
            continue
        sin_uso += 1
        rel = f.relative_to(BANCO).as_posix()
        e = idx.get(rel)
        desc = (e or {}).get("descripcion", "") if isinstance(e, dict) else ""
        if not desc:
            continue
        con_desc += 1
        filas.append((rel, " ".join(desc.split())[:150]))
    print(f"{carpeta}: {total} clips · {sin_uso} sin uso en FOUNDER · {con_desc} LIBRES con descripcion")
    for rel, d in filas[:n]:
        print(f"  {rel}\n      {d}")
    return 0


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    if "--libres" in argv:
        i = argv.index("--libres")
        n = int(argv[argv.index("--n") + 1]) if "--n" in argv else 40
        return libres(argv[i + 1], n)
    proy_dir = dir_proyecto(argv[0])
    proy = nombre_proyecto(proy_dir)
    solo = argv[1].lower() if len(argv) > 1 else None
    uso = reunir()
    pit = pitidos()
    piezas = sorted({p for st in uso for (pr, p, _) in uso[st] if pr == proy and p != "?"}
                    | {d.name.lower() for d in proy_dir.iterdir() if d.is_dir() and PIEZA_RE.match(d.name)})
    if solo:
        piezas = [solo]
    rc = 0
    for pz in piezas:
        propios = sorted(st for st, v in uso.items() if any(pr == proy and p == pz for (pr, p, _) in v))
        rojas = []
        for st in propios:
            otros = sorted({(pr, p) for (pr, p, _) in uso[st] if not (pr == proy and p == pz)
                            and not (pr == proy and p == "?")})
            if st in pit:
                if (proy, pz, st) in REP:
                    rojas.append((st, [(proy, pz + " (exento repetido dentro del video)")]))
            elif otros:
                rojas.append((st, otros))
        if rojas:
            rc = 1
            print(f"!! {proy} {pz}: {len(rojas)} clip(s) ya usados en otro proyecto/pieza FOUNDER (NO declarable: elegir otro, 3D si no sabes)")
            for st, otros in rojas:
                print(f"   - {st}  ->  " + " · ".join(f"{pr} {p}" for pr, p in otros))
        else:
            print(f"OK {proy} {pz}: {len(propios)} clips, ninguno reusado")
    return rc


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    sys.exit(main(sys.argv[1:]))
