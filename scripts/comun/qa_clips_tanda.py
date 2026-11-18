# -*- coding: utf-8 -*-
"""qa_clips_tanda.py — `qa_clips` UNA vez por set de clips, sus rojos a la lista de la tanda (14-11, Ola 1 · ítem 3)

    sys.path.insert(0, "<EdicionClaude>/scripts"); from comun import qa_clips_tanda as QT
    QT.firma(tdir, pieza, guion)          -> str    lo que mira el control de esa pieza (cambia → se vuelve a juzgar)
    QT.leer(tdir) / QT.guardar(tdir, c)   -> dict   `<T>/_logs/_qa_clips.json` {pieza: {firma, ts, guion, rojos}}
    QT.rojos_por_pieza(salida)            -> dict   la salida de `qa_clips_generados.py` → {pieza: [renglones «!!»]}
    QT.pendientes(tdir, declarada)        -> dict   {pieza: rojos} sin cerrar (`declarada(p)` → True la saca)
    QT.escribir_lista(tdir, declarada)    -> dict   escribe `<T>/_CLIPS-A-DECIDIR.md` y devuelve los pendientes

POR QUÉ (revisión real 14-11 B.5): `qa_clips_generados` frenaba la pieza en `editar.py` («se para») por cosas del CLIP
o del DOC (FALTAN / BLOQUES SIN CLIP, DRIFT, ACENTO, EDICIÓN MANUAL) que la edición no arregla: 16 piezas paradas, y las
16 siguieron con `--saltear qa_clips` / `--seguir`. Ahora el paso `qa_clips` de `editar.py` (el disparo vive del lado de
la EDICIÓN; nada de Flow) juzga cada pieza una sola vez por set de clips, deja los rojos acá y NO frena. El control no
se afloja: los rojos quedan en la lista de la tanda, `scripts/estado/estado_reno.py` se los muestra al coordinador, y
salen sólo regenerando el clip (cambia la firma → se vuelve a juzgar), adoptando la edición al .md (cambia el guión →
ídem) o con la declaración de siempre en `_edicion.json`: `"_cierre_clips": "aceptado <pieza>: <motivo>"`.
Firma = el patrón del sello de `editar.test_cortes_al_dia` (nombre:mtime de lo que el control lee).
Test: scripts/verificar/test_qa_clips_tanda.py.
"""
import hashlib
import json
import re
import time
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
QA = EDIC / "qa_clips_generados.py"
CACHE = Path("_logs") / "_qa_clips.json"
LISTA = "_CLIPS-A-DECIDIR.md"
CLIP = (".mp4", ".mov", ".webm")          # = los que `qa_clips_generados` busca para no tratar un transcript de FANTASMA


def firma(tdir, pieza, guion):
    """Lo que `qa_clips_generados` lee de la pieza: sus transcripts, qué clips hay, su `bloques_omitidos`, el texto del
    guión y el control mismo. Si algo de eso cambia, la pieza se vuelve a juzgar; si no, el veredicto ya está."""
    d = Path(tdir) / pieza
    partes = [f"qa:{QA.stat().st_mtime_ns if QA.exists() else 0}"]
    g = Path(guion)
    partes.append("g:" + (hashlib.sha1(g.read_bytes()).hexdigest() if g.exists() else "-"))
    tr = d / "edit" / "transcripts"
    if tr.is_dir():
        partes += sorted(f"t:{p.name}:{p.stat().st_size}:{p.stat().st_mtime_ns}" for p in tr.glob("*.json"))
    if d.is_dir():
        partes += sorted(f"c:{p.name}:{p.stat().st_size}:{p.stat().st_mtime_ns}"
                         for p in d.iterdir() if p.is_file() and p.suffix.lower() in CLIP)
    try:
        ed = json.loads((Path(tdir) / "_edicion.json").read_text(encoding="utf-8"))
        partes.append(f"o:{(ed.get(pieza) or {}).get('bloques_omitidos') or []}")
    except Exception:  # noqa: BLE001
        partes.append("o:-")
    return hashlib.sha1("\n".join(partes).encode("utf-8")).hexdigest()[:16]


def leer(tdir):
    try:
        return json.loads((Path(tdir) / CACHE).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}


def guardar(tdir, cache):
    p = Path(tdir) / CACHE
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")


def rojos_por_pieza(salida):
    """Secciones «=== adN …» de `qa_clips_generados` → {pieza: [renglones «!!» + su detalle «guión:/clip :/dicho:»]}.
    Una pieza sin rojos (o «sin transcripts todavía») queda con []."""
    out, cur, detalle = {}, None, False
    for ln in (salida or "").splitlines():
        m = re.match(r"^=== ((?:ad|c)\d+)\b", ln.strip(), re.I)
        if m:
            cur, detalle = m.group(1), False
            out.setdefault(cur, [])
            continue
        if cur is None:
            continue
        if ln.strip().startswith("!!"):
            out[cur].append(ln.strip())
            detalle = True
        elif detalle and re.match(r"^\s{5,}\S", ln):
            out[cur].append("    " + ln.strip())
        else:
            detalle = False
    return out


def anotar(cache, tdir, piezas, guion, salida):
    """Guarda el veredicto de las `piezas` recién juzgadas (con la firma de AHORA)."""
    rojos = {k.lower(): v for k, v in rojos_por_pieza(salida).items()}
    ts = time.strftime("%Y-%m-%d %H:%M")
    for p in piezas:
        cache[p] = {"firma": firma(tdir, p, guion), "ts": ts, "guion": str(guion), "rojos": rojos.get(p.lower(), [])}
    return cache


def pendientes(tdir, declarada=lambda p: False):
    """{pieza: rojos} que siguen abiertos: con rojos, la carpeta todavía existe y no está declarada."""
    return {p: v["rojos"] for p, v in sorted(leer(tdir).items())
            if isinstance(v, dict) and v.get("rojos") and (Path(tdir) / p).is_dir() and not declarada(p)}


def escribir_lista(tdir, declarada=lambda p: False):
    tdir = Path(tdir)
    ab = pendientes(tdir, declarada)
    cache = leer(tdir)
    L = [f"# {tdir.name} · clips a regenerar o decidir (qa_clips)", "",
         "Lo escribe `editar.py` (paso `qa_clips`) cada vez que cambia el set de clips de una pieza. Son cosas del CLIP o "
         "del DOC, no de la edición: la pieza se edita igual (no frena).",
         "Se cierra cada pieza: regenerando el clip (se vuelve a juzgar sola) · adoptando la edición al .md · o "
         "declarándola en `_edicion.json` → `\"_cierre_clips\": \"aceptado <pieza>: <motivo>\"` (sale de esta lista).", ""]
    if not ab:
        L.append("✓ nada pendiente.")
    for p, rojos in ab.items():
        L += [f"## {p} · juzgada {cache.get(p, {}).get('ts', '')}", ""] + [f"    {r}" for r in rojos] + [""]
    (tdir / LISTA).write_text("\n".join(L) + "\n", encoding="utf-8")
    return ab
