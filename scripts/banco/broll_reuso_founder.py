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

⛔⛔ HOOKS FOUNDER H66-H69 (27-10, Leandro: «solo para h66-h69»; reglas/BROLL.md § FOUNDER, último párrafo) — regla APARTE
para las piezas de HOOK de esas renovadas (sus R1…R4): (a) NINGÚN clip del banco (ninguna carpeta, tampoco pitido/ ni
sublingual/) → ROJO; (b) NINGÚN clip ya usado en NINGÚN entregado de Downloads (FOUNDER o no: `ad*/edit/{compose,split,
job,storyboard}.json` + `_BROLL-USADOS*.md` de cualquier proyecto; `FINAL CLAUDE/` sólo tiene los mp4 finales: sus
proyectos se leen por sus json) → ROJO, misma clave de nombre (una COPIA es el mismo clip, stock por ID).
No son b-roll (no cuentan): lo de `edit/` de la pieza (`_compose/`, `_anim/`, cascada, buscador), pizarra/checklist/cifra/
placa, endcard, comments, a-roll (`01.mp4`), finales. Excepción: stock NUEVO adoptado al banco (`stock/<x>.json` con
«adoptado» ≥ `stock_adoptado_desde`) vale si nadie más lo usó.
Quién es HOOK H66-H69: `es_hook_sin_banco()` — proyecto FOUNDER cuyo nombre trae H66…H69 y NO empieza con
`FOUNDER-CUERPO-` (los cuerpos siguen con la regla vieja). Rango y prefijo en `scripts/comun/decisiones/exenciones_reuso.json`
§ hooks_sin_banco; un proyecto se pisa con `_edicion.json` → "regla_broll_hook": "sin_banco" | "vieja". H65 y anteriores
y H70 en adelante: regla vieja, salida idéntica. Índice de todo Downloads con caché por mtime
(`analisis/_cache/broll_entregados.json`). `BRF_RAIZ=<carpeta>` cambia la raíz (sólo para `test_hooks_sin_banco.py`).
27-10 22:xx (HERRAMIENTA, H66 ad4/ad5: 6 clips que salían en el video y `--donde` daba 0) — el índice de entregados lee
TAMBIÉN: `adN/edit/_insert_oido.json` (imagen = clip, o "origen"), `adN/edit/_post_fx.json` («imagen=X.mp4» en los pasos),
`<proy>/_edicion.json` (post_fx / insert_recuadro por pieza; `_default` = pieza «?») y en los `_BROLL-USADOS*.md` las rutas
SIN extensión (`_stock/…/pexels_123`, `frasco/real/x`). Copia local (blur, crop, espejo, PNG sacado de un clip) = se registra
su ORIGEN con `scripts/banco/registrar_broll.py` (fila en `_BROLL-USADOS.md`); el gate de un hook avisa «COPIA SIN ORIGEN»
si una copia local no figura en ningún ledger del proyecto. Caché versionada (`CACHE_VER`): un cambio de parser re-lee todo.
"""
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

DL = Path(os.environ.get("BRF_RAIZ") or r"C:\Users\user\Downloads")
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
DECL = set()   # 07-11: (proy, pieza, stem) reusado DECLARADO «como la ref» (`reuso_ref`): no es REP, se lista aparte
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


def _decl_ok(d):
    v = d.get("reuso_ref") if isinstance(d, dict) else None
    return isinstance(v, str) and v.strip() != ""


def claves_json(o, out, decl=None):
    """Cuenta cada clip del banco usado por un plano/beat (`src`/`clip`) en `out` (Counter de stems).
    ⛔ 07-11 (Leandro: en las RÉPLICAS, donde la ref reusa, espeja o arma un mosaico con un clip, la edición hace lo mismo):
    un plano con `reuso_ref` (texto no vacío, «S05 P26 = P7») es un reuso DECLARADO → va a `decl` (no a `out`), así el
    REPETIDO de abajo (`out[st] > 1`) sólo ve los usos sin declarar; un `mosaico` [4 clips] cuenta UNA vez cada archivo
    distinto. Sin `decl` (llamada vieja) todo va a `out`, como antes."""
    if isinstance(o, dict):
        mos = o.get("mosaico") if isinstance(o.get("mosaico"), list) else None
        cl = next((o[k] for k in CLAVES if isinstance(o.get(k), str)), None)
        if cl is not None and (mos or _decl_ok(o)):
            dest = decl if (decl is not None and _decl_ok(o)) else out
            for st in {stem(r) for r in (rel_banco(x) for x in (mos or [cl]) if isinstance(x, str)) if r}:
                dest[st] += 1
            for k, v in o.items():
                if k not in CLAVES and k not in ("mosaico", "mosaico_in"):
                    claves_json(v, out, decl)
            return
        for k, v in o.items():
            if k in CLAVES and isinstance(v, str):
                r = rel_banco(v)
                if r:
                    out[stem(r)] += 1
            else:
                claves_json(v, out, decl)
    elif isinstance(o, list):
        for v in o:
            claves_json(v, out, decl)


def declarados_pieza(pdir, pz):
    """07-11: stems del banco que la pieza reusa DECLARADOS «como la ref» (`reuso_ref`) en sus json de edición: plano de
    split/compose, beat del storyboard, y `broll_fx[ix]` del job.json (el archivo de `broll[ix]` + los de su `mosaico`).
    Lo usa `hook_mas_cuerpo.broll_repetido` para no marcar como REPETIDO lo que la ref repite a propósito."""
    out = set()
    for fn in JSONS_ED:
        j = Path(pdir) / pz / "edit" / fn
        if not j.is_file():
            continue
        try:
            o = json.loads(j.read_text(encoding="utf8", errors="ignore"))
        except Exception:  # noqa: BLE001
            continue
        s, dcl = Counter(), Counter()
        claves_json(o, s, dcl)
        out |= set(dcl)
        if isinstance(o, dict) and isinstance(o.get("broll"), dict) and isinstance(o.get("broll_fx"), dict):
            for ix, d in o["broll_fx"].items():
                if not _decl_ok(d):
                    continue
                for x in [ix] + [str(q) for q in (d.get("mosaico") or [])]:
                    r = rel_banco(str(o["broll"].get(str(x)) or ""))
                    if r:
                        out.add(stem(r))
    return out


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
                        s, dcl = Counter(), Counter()   # 07-11: dcl = usos con `reuso_ref` (no cuentan para REP)
                        claves_json(json.loads(f.read_text(encoding="utf8", errors="ignore")), s, dcl)
                    except Exception:
                        continue
                    for st in set(s) | set(dcl):
                        add(st, proy, pieza, fn)
                        if s[st] > 1:
                            REP.add((proy, pieza, st))
                        if dcl[st]:
                            DECL.add((proy, pieza, st))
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
    pd_ = dir_proyecto(proy_arg)
    if es_cuerpo(pd_):   # 27-10 20:5x: un CUERPO reutiliza; sólo se excluye lo de los hooks que se le pegan (misma H)
        hk = {proy_rel(d) for d in hooks_de_cuerpo(pd_)}
        return {st for st, v in reunir_entregados().items() if any(pr in hk for (pr, _, _, _) in v)}
    proy = nombre_proyecto(pd_)
    pieza = pieza.lower() if pieza else None
    out = set()
    pit = pitidos()
    for st, v in reunir().items():
        if st in pit:
            continue
        if any(not (pr == proy and (p == "?" or p == pieza)) for (pr, p, _) in v):
            out.add(st)
    return out


# ═══════════════ 27-10 (Leandro) HOOKS FOUNDER H66-H69: sin banco y sin nada ya entregado (ver docstring) ═══════════════
CACHE = (Path(__file__).resolve().parents[2] / "analisis" / "_cache" / "broll_entregados.json"
         if not os.environ.get("BRF_RAIZ") else DL / "_cache_broll_entregados.json")
CACHE_VER = 2   # 27-10 22:xx: sube si cambia CÓMO se parsea una fuente (la caché por mtime no se entera sola)
# 27-10 22:xx: + `_insert_oido.json` (imagen = clip / "origen") y `_post_fx.json` (pasos «imagen=X.mp4»): antes no se leían
JSONS_PIEZA = ("compose.json", "split.json", "job.json", "storyboard.json", "_insert_oido.json", "_post_fx.json")
JSONS_ED = JSONS_PIEZA + ("_edicion.json",)   # fuentes «del video» (hook_mas_cuerpo.broll_repetido filtra por estos nombres)
RE_PIEZA_LED = re.compile(r"^\s*(?:\|\s*|[-*]\s+)(adh?\d+)\s*[:|]", re.I)
RE_CLIP_MD = re.compile(r"(?:[A-Za-z]:[\\/])?[^|`\n()\[\]<>\"]*?\.(?:mp4|mov|webm|mkv|m4v)\b", re.I)
RE_EMBEBIDO = re.compile(r"(?:imagen|video|clip|src|origen)\s*=\s*([^,;=]+?\.(?:mp4|mov|webm|mkv|m4v))\b", re.I)
NO_BROLL_RUTA = ("/edit/", "_compose/", "_anim/", "comments/", "cuerpo+ctanoche", "endcard", "final claude/", "-crudos/",
                 "/_preview/", "_split_aroll")
NO_BROLL_NOMBRE = re.compile(r"pizarra|checklist|cifra|placa|endcard|card_comentario|negro_ondas|^final($|[_ -])|"
                             r"^av_nosubs|^video_concat|^spine|^\d{1,3}$|^toma_?\d+$|^_insert_oido|^_pre_post|"
                             # 27-10 (H67-R1 ad2/ad4): placas generadas por `onda_placa.py` (<x>-onda-oN) y
                             # `contador_placa.py` (<x>-contador-kN): no son clips del banco ni copias (siguen con tope)
                             r"(^|[-_ ])onda-o\d+$|(^|[-_ ])contador-k\d+$", re.I)
NO_ENTRAR = {"banco clips mentra labs", "edicionclaude", "final claude", "node_modules", ".git", "__pycache__", "segs",
             "transcripts", "fonts", "pip", "_preview", "$recycle.bin"}


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
# 28-10 (H66 errores A1): regla_hooks / numero_h / es_cuerpo viven en `scripts/comun/tipo_pieza.py` (una sola fuente;
# la usan también editar.py, cierre_pieza.py, hook_mas_cuerpo.py y ficha_pieza.py)
from comun.tipo_pieza import regla_hooks, numero_h, es_cuerpo  # noqa: E402,F401


MODOS_HOOK = ("sin_banco", "banco_nunca_usado")


def modo_hook(proy):
    """-> (modo, motivo). modo None = regla vieja · "sin_banco" = HOOK H66-H69: ni banco ni nada ya entregado ·
    "banco_nunca_usado" (27-10 20:4x, Leandro, H en `hooks_sin_banco.banco_nunca_usado`, hoy [66]): el banco vale SÓLO
    si el clip nunca salió en ningún video (índice de todo Downloads = 0 usos); lo ya usado sigue ROJO."""
    try:
        pd = proy if isinstance(proy, Path) and proy.is_dir() else dir_proyecto(str(proy))
    except SystemExit:
        return None, "proyecto no encontrado"
    try:
        ed = json.loads((pd / "_edicion.json").read_text(encoding="utf8"))
        marca = ed.get("regla_broll_hook") if isinstance(ed, dict) else None
    except Exception:
        marca = None
    if marca in MODOS_HOOK + ("vieja",):
        return (marca if marca != "vieja" else None), f'_edicion.json "regla_broll_hook": "{marca}"'
    r = regla_hooks()
    nom = pd.name.upper()
    if not nom.startswith("FOUNDER"):
        return None, "no es FOUNDER"
    if nom.startswith(r["prefijo_cuerpo"].upper()):
        return None, "CUERPO (regla vieja)"
    h = numero_h(pd.name)
    if h is None:
        return None, "sin número H en el nombre (regla vieja)"
    if r["h_desde"] <= h <= r["h_hasta"]:
        if r.get("modo") == "banco_nunca_usado" or h in (r.get("banco_nunca_usado") or []):
            return "banco_nunca_usado", f"HOOK H{h} (banco SÓLO lo nunca usado en ningún video; nada ya entregado)"
        return "sin_banco", f"HOOK H{h} (H{r['h_desde']}-H{r['h_hasta']}: sin banco ni nada ya entregado)"
    return None, f"H{h} fuera de H{r['h_desde']}-H{r['h_hasta']} (regla vieja)"


def es_hook_sin_banco(proy):
    """-> (bool, motivo). True = pieza de HOOK FOUNDER de H66-H69 (cualquiera de los dos modos). `proy` = carpeta o nombre."""
    m, mot = modo_hook(proy)
    return m is not None, mot


def es_broll(ref):
    """¿la ruta es un b-roll? (no: lo generado por código en edit/, placas, endcard, comments, a-roll, finales)"""
    s = ref.replace("\\", "/").strip()
    low = s.lower()
    if not low.endswith(EXT) or low.startswith("edit/") or any(x in low for x in NO_BROLL_RUTA):
        return False
    nm = s.rsplit("/", 1)[-1].rsplit(".", 1)[0].strip()
    return bool(nm) and not NO_BROLL_NOMBRE.search(nm)


def es_del_banco(ref):
    """-> ruta relativa al banco si la ruta apunta al banco (absoluta, o relativa con una carpeta del banco), si no None."""
    s = ref.replace("\\", "/").strip()
    low = s.lower()
    i = low.find("banco clips mentra labs/")
    if i >= 0:
        return s[i + len("banco clips mentra labs/"):]
    return s if s.split("/")[0].lower() in CARPETAS else None


def stock_nuevo_adoptado(rel, desde):
    """stock/<x>.mp4 del banco con su <x>.json «adoptado» ≥ desde (stock_video.py --adoptar de ESTA tanda) = stock nuevo."""
    if not rel.lower().startswith("stock/"):
        return False
    try:
        d = json.loads((BANCO / rel).with_suffix(".json").read_text(encoding="utf8"))
        return str(d.get("adoptado", "")) >= desde
    except Exception:
        return False


def refs_json(o, out):
    if isinstance(o, dict):
        for v in o.values():
            refs_json(v, out)
    elif isinstance(o, list):
        for v in o:
            refs_json(v, out)
    elif isinstance(o, str) and len(o) < 500 and o.strip().lower().endswith(EXT):
        out.append(o.strip())


def refs_md(texto):
    """-> [(pieza|'?', ref)] de un `_BROLL-USADOS*.md` (filas «| adN |» o «- adN: …»)"""
    out = []
    for ln in texto.splitlines():
        if "_BROLL-USADOS" in ln:
            continue
        m = RE_PIEZA_LED.match(ln)
        pz = m.group(1).lower() if m else "?"
        cuerpo = re.sub(r"(?i)first pitido/", "first_pitido/", RE_PIEZA_LED.sub("", ln, count=1))
        for r in RE_CLIP_MD.findall(cuerpo):
            r = re.sub(r"^[\s\-–—·,;:>*|]+", "", r).replace("first_pitido/", "first pitido/")
            if r:
                out.append((pz, r))
        for r in refs_sin_ext(RE_CLIP_MD.sub(" ", cuerpo)):   # 27-10 22:xx: «_stock/h66-ad4-farmacia/pexels_7754395» (sin .mp4)
            out.append((pz, r))
    return out


def refs_sin_ext(texto):
    """27-10 22:xx (H66 ad4/ad5): rutas del banco o de `_stock/` escritas SIN extensión en un ledger (el coordinador anotó
    `frasco/real/x` y `_stock/…/pexels_123`; RE_CLIP_MD exige «.mp4» y las salteaba). Token = desde la 1.ª carpeta del banco
    (o `_stock`) hasta el nombre; se le suma «.mp4» para que `es_broll`/`stem` lo traten como clip (la clave es el nombre).
    No mira el disco: una tanda cerrada borra los medios y el ledger tiene que seguir valiendo."""
    out = []
    for tok in re.split(r"[\s|`,;()\[\]<>\"]+", texto):
        if not tok or tok.endswith(("/", "\\")):
            continue
        segs = [s for s in tok.replace("\\", "/").split("/") if s]
        i = next((j for j, s in enumerate(segs) if s.lower() in CARPETAS or s.lower() == "_stock"), None)
        if i is None or i == len(segs) - 1:
            continue
        nm = segs[-1].rstrip(".:")
        if len(nm) < 4 or nm.lower() in CARPETAS or re.search(r"\.\w{2,4}$", nm):
            continue
        out.append("/".join(segs[i:-1] + [nm]).replace("first_pitido/", "first pitido/") + ".mp4")
    return out


def refs_post_fx(txt):
    """`adN/edit/_post_fx.json`: rutas sueltas + las metidas en el texto de los pasos («insert_recuadro … imagen=X.mp4»)."""
    out = []
    d = json.loads(txt)
    refs_json(d, out)
    pila = [d]
    while pila:
        o = pila.pop()
        if isinstance(o, dict):
            pila += list(o.values())
        elif isinstance(o, list):
            pila += o
        elif isinstance(o, str) and not o.strip().lower().endswith(EXT):
            out += [m.strip() for m in RE_EMBEBIDO.findall(o)]
    return out


def refs_edicion(txt):
    """`<proy>/_edicion.json` → [(pieza|'?', ref)]: post_fx (insert_recuadro «imagen»), y cualquier clip por pieza; las claves
    que no son una pieza (`_default`, …) → «?» (no cuentan contra el propio proyecto)."""
    d = json.loads(txt)
    out = []
    for k, v in (d.items() if isinstance(d, dict) else []):
        refs = []
        refs_json(v, refs)
        pz = k.lower() if PIEZA_RE.match(k) else "?"
        out += [(pz, r) for r in refs]
    return out


def _fuentes_entregados():
    """-> ([(pieza_dir, json)], [md]) de TODO Downloads: piezas `ad*`/`adh*` hasta 4 niveles, sin banco/repo/finales/
    carpetas `_`/`.`/CRUDOS/bak/old (shadow, pruebas y respaldos no son entregados). 27-10 22:xx: el `_edicion.json` del
    proyecto que tiene piezas entra como (carpeta_proyecto, _edicion.json)."""
    jsons, mds, pila, eds = [], [], [(DL, 0)], set()
    while pila:
        d, prof = pila.pop()
        try:
            it = list(os.scandir(d))
        except OSError:
            continue
        for e in it:
            n = e.name.lower()
            if e.is_file():
                if prof >= 1 and n.startswith("_broll-usados") and n.endswith(".md"):
                    mds.append(Path(e.path))
                continue
            if not e.is_dir() or n in NO_ENTRAR or n.startswith(("_", ".")) or n.endswith("crudos") or "bak" in n \
                    or n.startswith("old"):
                continue
            if PIEZA_RE.match(e.name):
                for fn in JSONS_PIEZA:
                    f = Path(e.path) / "edit" / fn
                    if f.is_file():
                        jsons.append((Path(e.path), f))
                if d not in eds:
                    eds.add(d)
                    f = Path(d) / "_edicion.json"
                    if f.is_file():
                        jsons.append((Path(d), f))
            elif prof < 3:
                pila.append((Path(e.path), prof + 1))
    return jsons, mds


def proy_rel(p):
    try:
        return Path(p).resolve().relative_to(DL.resolve()).as_posix()
    except ValueError:
        return Path(p).as_posix()


def reunir_entregados():
    """-> {stem: {(proyecto_rel, pieza, fuente, ref)}} de todo b-roll (banco o no) de TODO Downloads. Caché por mtime."""
    jsons, mds = _fuentes_entregados()
    try:
        cache = json.loads(CACHE.read_text(encoding="utf8"))
    except Exception:
        cache = {}
    if cache.get("_v") != CACHE_VER:   # 27-10 22:xx: parser nuevo → nada de lo cacheado vale (antes un md ya leído quedaba con [])
        cache = {}
    cache.pop("_v", None)
    nuevo, cambio = {}, False

    def leer(f, parse):
        nonlocal cambio
        st = f.stat()
        k = str(f)
        c = cache.get(k)
        if c and c[0] == st.st_mtime_ns and c[1] == st.st_size:
            nuevo[k] = c
            return c[2]
        try:
            refs = parse(f.read_text(encoding="utf8", errors="ignore"))
        except Exception:
            refs = []
        nuevo[k] = [st.st_mtime_ns, st.st_size, refs]
        cambio = True
        return refs

    def pj(txt):
        out = []
        refs_json(json.loads(txt), out)
        return out

    uso = {}
    for pdir, f in jsons:
        if f.name == "_edicion.json":   # 27-10 22:xx: del proyecto, por pieza (post_fx insert_recuadro «imagen»)
            proy = proy_rel(pdir)
            for pz, r in leer(f, refs_edicion):
                if es_broll(r):
                    uso.setdefault(stem(r), set()).add((proy, pz, f.name, r))
            continue
        proy, pz = proy_rel(pdir.parent), pdir.name.lower()
        for r in leer(f, refs_post_fx if f.name == "_post_fx.json" else pj):
            if es_broll(r):
                uso.setdefault(stem(r), set()).add((proy, pz, f.name, r))
    for md in mds:
        proy = proy_rel(md.parent)
        for pz, r in leer(md, refs_md):
            if es_broll(r):
                uso.setdefault(stem(r), set()).add((proy, pz, md.name, r))
    if cambio or len(nuevo) != len(cache):
        try:
            CACHE.parent.mkdir(parents=True, exist_ok=True)
            CACHE.write_text(json.dumps({"_v": CACHE_VER, **nuevo}, ensure_ascii=False), encoding="utf8")
        except OSError:
            pass
    return uso


def prohibidos_hook(proy_arg, pieza=None):
    """Para los que ELIGEN (plan_broll / elegir_broll): -> (es_hook, motivo, stems ya usados en otro entregado).
    Si es_hook, ningún clip del banco vale y tampoco ninguno de esos stems."""
    pd = dir_proyecto(proy_arg)
    modo, motivo = modo_hook(pd)
    if not modo:
        return None, motivo, set()
    proy, pieza = proy_rel(pd), (pieza or "").lower() or None
    usados = {st for st, v in reunir_entregados().items()
              if any(not (pr == proy and (p == "?" or p == pieza)) for (pr, p, _, _) in v)}
    return modo, motivo, usados   # modo (truthy) = "sin_banco" | "banco_nunca_usado"


def copias_sin_origen(propios, proy_dir, ledger_txt):
    """27-10 22:xx (H66 ad4 `ad4/broll/h66-ad4-c1-blur.mp4`, ad5 `ad5/broll/f1.mp4`): b-roll que vive DENTRO del proyecto (no
    banco, no `_stock/`, no stock por ID) y cuyo nombre no figura en ningún `_BROLL-USADOS*.md` del proyecto = copia de la que
    el gate no conoce el clip de origen. -> {nombre}."""
    raiz = proy_dir.resolve().as_posix().lower() + "/"
    out = set()
    for st, refs in propios.items():
        rs = [r.replace("\\", "/") for r in refs]
        # el clip ya se conoce por su ruta del banco / `_stock/` (p. ej. el nombre suelto de `_post_fx.json` «imagen=X.mp4»)
        if st.startswith("stock:") or any(es_del_banco(s) or "/_stock/" in s.lower() or s.lower().startswith("_stock/")
                                          for s in rs):
            continue
        for s in rs:
            absr = (Path(s) if Path(s).is_absolute() else proy_dir / s).as_posix().lower()
            nm = s.rsplit("/", 1)[-1]
            if (absr.startswith(raiz) or not Path(s).is_absolute()) and nm.lower() not in ledger_txt:   # con extensión («f1» solo
                # aparecería en «fondo F1»): registrar_broll.py anota la copia con su nombre entero
                out.add(nm)
    return out


def main_hook(proy_dir, solo, motivo, modo="sin_banco"):
    """Gate de la regla H66-H69 sobre las piezas de un proyecto de HOOK: rc 1 si hay algo ya entregado, o banco en modo
    "sin_banco" (en "banco_nunca_usado" el banco vale si el clip tiene 0 usos fuera de esta pieza)."""
    proy = proy_rel(proy_dir)
    desde = regla_hooks().get("stock_adoptado_desde", "9999")
    uso = reunir_entregados()
    piezas = sorted({p for v in uso.values() for (pr, p, _, _) in v if pr == proy and p != "?"}
                    | {d.name.lower() for d in proy_dir.iterdir() if d.is_dir() and PIEZA_RE.match(d.name)})
    if solo:
        piezas = [solo]
    rc = 0
    print(f"(regla {motivo})")
    led = " ".join(m.read_text(encoding="utf8", errors="ignore") for m in proy_dir.glob("_BROLL-USADOS*.md")).lower()
    for pz in piezas:
        propios = {st: {r for (pr, p, _, r) in v if pr == proy and p == pz} for st, v in uso.items()
                   if any(pr == proy and p == pz for (pr, p, _, _) in v)}
        for c in sorted(copias_sin_origen(propios, proy_dir, led)):   # 27-10 22:xx: aviso, no rojo (FLOW nuevo también es local)
            print(f"   ~ AVISO {pz}: COPIA SIN ORIGEN «{c}» (blur/crop/espejo/PNG de un clip: el gate no sabe de qué clip salió) "
                  f"→ `python scripts/banco/registrar_broll.py {proy_dir.name} {pz} <clip de origen> --copia <ruta>` "
                  f"(FLOW/clip nuevo: `--nuevo <ruta>`)")
        rojas, nb = [], 0
        for st in sorted(propios):
            bancos = [es_del_banco(r) for r in propios[st] if es_del_banco(r)]
            bancos_no = [b for b in bancos if not stock_nuevo_adoptado(b, desde)] if modo == "sin_banco" else []
            otros = sorted({(pr, p) for (pr, p, _, _) in uso[st] if not (pr == proy and p in (pz, "?"))})
            if bancos_no:
                rojas.append(f"   - BANCO  {bancos_no[0]}  (del banco: en un hook H66-H69 va FLOW nuevo o STOCK NUEVO)")
            elif bancos:
                nb += 1
            if otros:
                rojas.append(f"   - USADO  {st}  ->  " + " · ".join(f"{pr} {p}" for pr, p in otros[:6])
                             + (f" (+{len(otros) - 6})" if len(otros) > 6 else ""))
        if rojas:
            rc = 1
            print(f"!! {proy_dir.name} {pz}: {len(rojas)} b-roll(s) prohibidos en HOOK H66-H69 (NO declarable: FLOW nuevo "
                  f"o STOCK NUEVO nunca usado)")
            print("\n".join(rojas))
        else:
            print(f"OK {proy_dir.name} {pz}: {len(propios)} clips, ninguno "
                  + ("ya entregado" if modo == "banco_nunca_usado" else "del banco ni ya entregado")
                  + (f" ({nb} del banco NUNCA usado)" if nb and modo == "banco_nunca_usado"
                     else f" ({nb} stock nuevo adoptado al banco)" if nb else ""))
    return rc


def hooks_de_cuerpo(proy_dir):
    """Proyectos de HOOK FOUNDER que se pegan a este cuerpo = misma H (FOUNDER-CUERPO-H66-FR ↔ FOUNDER-H66-R1..R4)."""
    h = numero_h(Path(proy_dir).name)
    if h is None or not FOUNDER.is_dir():
        return []
    return [d for d in FOUNDER.iterdir() if d.is_dir() and d.name.upper().startswith("FOUNDER") and numero_h(d.name) == h
            and not es_cuerpo(d) and not d.name.upper().endswith("CRUDOS")
            and any(PIEZA_RE.match(x.name) for x in d.iterdir() if x.is_dir())]   # sin piezas (FOUNDER-H66-H69 = plan) no


def main_cuerpo(proy_dir, solo):
    """27-10 20:5x (Leandro): un CUERPO + CTA PUEDE reutilizar b-roll de otras renovadas (el cruce entre proyectos ya no
    frena); ROJO sólo si (a) el clip se repite dentro de la misma pieza o (b) lo usa alguno de los HOOKS que se le pegan
    (misma H): en el completo quedaría el mismo b-roll dos veces en un video."""
    proy, nom = proy_rel(proy_dir), nombre_proyecto(proy_dir)
    uso = reunir_entregados()
    reunir()   # llena REP (mismo clip 2+ veces en un json de la pieza)
    hooks = {proy_rel(d): d.name for d in hooks_de_cuerpo(proy_dir)}
    piezas = sorted({p for v in uso.values() for (pr, p, _, _) in v if pr == proy and p != "?"}
                    | {d.name.lower() for d in proy_dir.iterdir() if d.is_dir() and PIEZA_RE.match(d.name)})
    if solo:
        piezas = [solo]
    rc = 0
    print(f"(regla CUERPO: reutiliza entre renovadas; nunca un clip de sus hooks {', '.join(sorted(hooks.values())) or '(ninguno)'})")
    for pz in piezas:
        propios = sorted({st for st, v in uso.items() if any(pr == proy and p == pz for (pr, p, _, _) in v)}
                         | {st for (pr, p, st) in REP if pr == nom and p == pz})
        rojas = []
        for st in propios:
            if (nom, pz, st) in REP:
                rojas.append(f"   - {st}  ->  {nom} {pz} (REPETIDO dentro del video)")
            con = sorted({(hooks[pr], p) for (pr, p, _, _) in uso.get(st, ()) if pr in hooks})
            if con:
                rojas.append(f"   - {st}  ->  " + " · ".join(f"{h} {p}" for h, p in con)
                             + " (REPETIDO en el completo: hook que se pega a este cuerpo)")
        for st in propios:   # 07-11: el reuso declarado («como la ref») pasa y se lista
            if (nom, pz, st) in DECL:
                print(f"   reuso como la ref: {nom} {pz} {st} (`reuso_ref` en el json de la pieza)")
        if rojas:
            rc = 1
            print(f"!! {proy_dir.name} {pz}: {len(rojas)} b-roll(s) repetidos en el mismo video (NO declarable)")
            print("\n".join(rojas))
        else:
            print(f"OK {proy_dir.name} {pz}: {len(propios)} clips, ninguno reusado")
    return rc


def indice_gemini():
    f = BANCO / "_INDICE_GEMINI.json"
    try:
        d = json.loads(f.read_text(encoding="utf8"))
    except Exception:
        return {}
    items = d.items() if isinstance(d, dict) else [(x.get("clip") or x.get("archivo"), x) for x in d]
    return {k.replace("\\", "/"): v for k, v in items if isinstance(k, str)}


def libres(carpeta, n, nunca_usados=False):
    uso = reunir()
    for st in pitidos():
        uso.pop(st, None)
    if nunca_usados:   # 27-10 modo «banco_nunca_usado»: 0 usos en TODO Downloads (sin exentos)
        uso = reunir_entregados()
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
    if argv[0] == "--donde":   # 27-10: ¿dónde se usó este clip? (índice de TODO Downloads, la fuente de la regla H66-H69)
        uso = reunir_entregados()
        if len(argv) < 2:
            pr = {p for v in uso.values() for (p, _, _, _) in v}
            print(f"índice de entregados: {len(uso)} clips distintos · {len(pr)} proyectos · caché {CACHE}")
            return 0
        q = stem(argv[1])
        hits = {st: v for st, v in uso.items() if q in st}
        for st, v in sorted(hits.items())[:30]:
            print(f"{st}:\n" + "\n".join(f"   {pr} {p} ({f})" for pr, p, f, _ in sorted(v)))
        print(f"{len(hits)} clip(s) con «{q}»")
        return 1 if hits else 0
    if "--libres" in argv:
        i = argv.index("--libres")
        n = int(argv[argv.index("--n") + 1]) if "--n" in argv else 40
        if i > 0:   # 27-10: `<proy> --libres …` con un HOOK H66-H69
            m, mot = modo_hook(argv[0])
            if m == "sin_banco":
                print(f"!! {argv[0]}: {mot} → el banco NO vale en este hook; FLOW nuevo o STOCK NUEVO (stock_video.py)")
                return 2
            if m == "banco_nunca_usado":   # sólo lo que NUNCA salió en ningún video (índice de todo Downloads)
                return libres(argv[i + 1], n, nunca_usados=True)
        return libres(argv[i + 1], n)
    proy_dir = dir_proyecto(argv[0])
    solo = argv[1].lower() if len(argv) > 1 and not argv[1].startswith("--") else None
    modo, motivo = modo_hook(proy_dir)
    if modo:
        return main_hook(proy_dir, solo, motivo, modo)
    if es_cuerpo(proy_dir):   # 27-10 20:5x: cuerpos reutilizan; rojo sólo repetido en el video (pieza o hooks pegados)
        return main_cuerpo(proy_dir, solo)
    proy = nombre_proyecto(proy_dir)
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
