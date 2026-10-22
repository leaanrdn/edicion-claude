# -*- coding: utf-8 -*-
"""linea_tiempo.py — la línea de tiempo REAL de una pieza a-roll, en tiempos de SALIDA del entregable.

    python scripts/cerebro/linea_tiempo.py <TANDA> <pieza>          # resumen (≤ 40 líneas)
    from linea_tiempo import palabras, modos, broll_entregado      # módulo (lo usan el cerebro y los verificadores)

Por qué existe (cerebro de edición, 06-10, `analisis/CEREBRO-EDICION.md`): cada capa decide SOLA y el b-roll
vive en un lugar distinto según la ÉPOCA de la pieza; leerlo a mano costó tokens (R68). Acá hay UNA lectura:

    palabras(T, p)         [{i, text, s, e}]   de `edit/timeline.json` → `words` (+ `prefijo_s` si la pieza lo trae)
    modos(T, p)            [{t0, t1, modo, clip?}]  modo ∈ full | split | pip | broll | otro   (huecos = full = persona)
    broll_entregado(T, p)  [{t0, t1, clip, fuente, formato}]  b-roll del entregable; formato ∈ full | split | insert | pip

Fuentes de b-roll, de la más nueva a la más vieja (todas se leen, se juntan):
  1. `edit/split_modos.json` (lo que `split_aroll.py` APLICÓ, bordes ya redondeados a cuadro; es la verdad) o, si no
     existe, `edit/split.json` → `planos` (full = b-roll a pantalla completa · split/insert = el plano de b-roll de una
     pantalla dividida / imagen superpuesta, marcado en `formato`). Las `placas` NO son b-roll.
  2. `edit/compose.json` → `inserts` (imagen a pantalla completa) con `pips` (persona achicada) → formato «pip».
  3. `edit/job.json` → `inserts` ({take: [[ols, dur, clave, no_snap]…]}, `broll` = clave→clip): `ols` es tiempo de
     FUENTE del take y el `snap` de `build.py` lo mueve; el tiempo real queda en los cortes de `edit/segs/v_<take>_<cuadro>.mp4`
     (borde de segmento = inicio y fin del insert). Se elige el par de bordes cuyo largo = `dur` y más cerca de `ols`.
VO sobre b-roll (storyboard.json) y slideshow: FUERA de alcance v1 (`NoAplica`).
Piezas con `prefijo_s` (R70-ad2: prefijo de la referencia antes del a-roll): los tiempos se corren esa cantidad.
Sólo LEE; sin GPU ni frames.
"""
import json
import re
import sys
from pathlib import Path

DL = Path.home() / "Downloads"
FPS = 30.0


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


class NoAplica(Exception):
    pass


def _j(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return None


def raiz(T, p):
    return _dlx(T, True) / p            # 16-10: tanda que no se halla = corte con error (antes «no aplica» = verde)


def _tl(T, p, vo=False):
    """`vo=True` (11-10, editor de retoques MODO VO): una pieza VO sobre b-roll (storyboard.json) NO tira NoAplica; devuelve el
    timeline con `takes: []` y `vo: True` (sus `beats[i].out` son los planos de b-roll). Sin `vo` todo igual que antes."""
    r = raiz(T, p)
    tl = _j(r / "edit" / "timeline.json")
    if not tl or "words" not in tl:
        raise NoAplica("sin edit/timeline.json (pieza sin a-roll armado)")
    if (r / "storyboard.json").exists() and "takes" not in tl:
        if vo:
            return {**tl, "takes": [], "vo": True}
        raise NoAplica("VO sobre b-roll (storyboard): fuera de alcance v1")
    if "takes" not in tl:
        raise NoAplica("timeline sin takes (VO/slideshow): fuera de alcance v1")
    return tl


def _off(tl):
    return float(tl.get("prefijo_s") or 0.0)


def broll_vo(T, p):
    """(11-10) VO sobre b-roll: un `full` por beat del storyboard, uno al lado del otro. → [{t0, t1, clip, fuente, formato, beat, in}]."""
    tl = _tl(T, p, vo=True)
    res = []
    for b in tl.get("beats") or []:
        t0, t1 = b["out"]
        res.append({"t0": round(float(t0), 3), "t1": round(float(t1), 3), "clip": Path(str(b["clip"])).name, "fuente": "storyboard.json",
                    "formato": "full", "beat": b["i"], "in": b.get("in")})
    return res


def palabras(T, p, vo=False):
    tl = _tl(T, p, vo)
    o = _off(tl)
    return [{"i": i, "text": w["text"], "s": round(w["s"] + o, 3), "e": round(w["e"] + o, 3)}
            for i, w in enumerate(tl["words"])]


def _planos_split(r):
    """b-roll de la capa split. Devuelve [(t0, t1, modo, clip)] con modo full|split|insert."""
    m = _j(r / "edit" / "split_modos.json")
    out = []
    if isinstance(m, list) and m:
        for x in m:
            if x.get("modo") in ("full", "split", "insert") and not str(x.get("clip", "")).startswith("_titular_bajo"):
                out.append((x["t0"], x["t1"], x["modo"], x.get("clip", "")))
        return out
    s = _j(r / "edit" / "split.json") or {}
    for x in s.get("planos", []):
        # (10-10) `_titular_bajo.mp4` = el a-roll bajado/achicado bajo el titular (bajar_aroll_titular.py): NO es b-roll
        if x.get("modo") in ("full", "split", "insert") and "_titular_bajo" not in str(x.get("clip", "")):
            out.append((x["t0"], x["t1"], x["modo"], x.get("clip", "")))
    return out


def _inserts_job(r, tl, o):
    """b-roll del `job.json` → inserts, con el tiempo REAL sacado de los bordes de segmento de `edit/segs`."""
    job = _j(r / "edit" / "job.json") or {}
    ins = job.get("inserts") or {}
    if not isinstance(ins, dict) or not ins:
        return []
    bro = job.get("broll") or {}
    res = []
    for t in tl["takes"]:
        for e in ins.get(t.get("m"), []):
            ols, od, ix = float(e[0]), float(e[1]), e[2]
            ti = t["i"]
            quitado = 0.0
            for rm in t.get("removed") or []:
                try:
                    a, b = float(rm[0]), float(rm[1])
                except Exception:  # noqa: BLE001
                    continue
                if a < ols:
                    quitado += min(b, ols) - a
            base = ols - float(t.get("cut0") or 0.0) - quitado
            c_obj = base * FPS
            bord = sorted({int(m.group(1)) for f in (r / "edit" / "segs").glob(f"v_{ti:02d}_*.mp4")
                           for m in [re.match(rf"v_{ti:02d}_(\d+)\.mp4$", f.name)] if m})
            n = round(od * FPS)
            pares = [(b, b + n) for b in bord if (b + n) in bord or (b + n) >= round((t["out1"] - t["out0"]) * FPS) - 1]
            if pares:
                c0, c1 = min(pares, key=lambda q: abs(q[0] - c_obj))
                t0 = t["out0"] + c0 / FPS
                t1 = t["out0"] + c1 / FPS
                src = "job.inserts+segs"
            else:
                t0 = t["out0"] + base
                t1 = t0 + od
                src = "job.inserts(aprox, sin snap)"
            res.append({"t0": round(t0 + o, 3), "t1": round(t1 + o, 3),
                        "clip": Path(str(bro.get(ix, ix))).name, "fuente": src, "formato": "full"})
    return res


def broll_entregado(T, p):
    tl = _tl(T, p)
    o = _off(tl)
    r = raiz(T, p)
    res = []
    for t0, t1, modo, clip in _planos_split(r):
        res.append({"t0": round(t0 + o, 3), "t1": round(t1 + o, 3), "clip": Path(str(clip)).name,
                    "fuente": "split_modos" if (r / "edit" / "split_modos.json").exists() else "split.json",
                    "formato": modo})
    comp = _j(r / "edit" / "compose.json") or {}
    for x in comp.get("inserts", []):
        res.append({"t0": round(x["t0"] + o, 3), "t1": round(x["t1"] + o, 3), "clip": Path(str(x.get("src", ""))).name,
                    "fuente": "compose.json", "formato": "pip" if comp.get("pips") else "full"})
    res += _inserts_job(r, tl, o)
    return sorted(res, key=lambda x: (x["t0"], x["t1"]))


def modos(T, p):
    tl = _tl(T, p)
    o = _off(tl)
    r = raiz(T, p)
    tr = []
    for t0, t1, modo, clip in _planos_split(r):
        tr.append({"t0": t0 + o, "t1": t1 + o, "modo": {"full": "broll", "split": "split"}.get(modo, "otro"),
                   "clip": Path(str(clip)).name, **({"detalle": "insert"} if modo == "insert" else {})})
    comp = _j(r / "edit" / "compose.json") or {}
    for x in comp.get("pips", []):
        tr.append({"t0": x["t0"] + o, "t1": x["t1"] + o, "modo": "pip", "clip": Path(str(x.get("src", ""))).name})
    for b in _inserts_job(r, tl, o):
        tr.append({"t0": b["t0"], "t1": b["t1"], "modo": "broll", "clip": b["clip"]})
    tr.sort(key=lambda x: (x["t0"], x["t1"]))
    # el pip manda sobre los inserts de compose (la persona sigue en cuadro, achicada): se quita el broll que lo solapa
    out, cur = [], 0.0
    fin = float(tl.get("out_total") or tl.get("out_end") or (tl["words"][-1]["e"] + o))
    for x in tr:
        if x["t0"] > cur + 0.01:
            out.append({"t0": round(cur, 3), "t1": round(x["t0"], 3), "modo": "full"})
        out.append({**x, "t0": round(max(x["t0"], cur), 3), "t1": round(x["t1"], 3)})
        cur = max(cur, x["t1"])
    if fin > cur + 0.01:
        out.append({"t0": round(cur, 3), "t1": round(fin, 3), "modo": "full"})
    return out


def _resumen(T, p):
    L = []
    w = palabras(T, p)
    L.append(f"## {T}/{p} · {len(w)} palabras · {w[0]['s']:.2f}-{w[-1]['e']:.2f} s")
    L.append("palabras: " + " ".join(f"{x['text']}" for x in w[:14]) + " …")
    ms = modos(T, p)
    L.append(f"modos ({len(ms)} tramos): " + " · ".join(f"{m['t0']:.1f}-{m['t1']:.1f} {m['modo']}" for m in ms[:12])
             + (" …" if len(ms) > 12 else ""))
    bs = broll_entregado(T, p)
    L.append(f"b-roll entregado: {len(bs)}  (fuentes: {', '.join(sorted({b['fuente'] for b in bs})) or '—'})")
    for b in bs[:24]:
        L.append(f"  {b['t0']:6.2f}-{b['t1']:6.2f} {b['t1'] - b['t0']:4.1f}s {b['formato']:6} {b['clip'][:44]}")
    if len(bs) > 24:
        L.append(f"  … {len(bs) - 24} más")
    return L[:40]


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    try:
        print("\n".join(_resumen(sys.argv[1], sys.argv[2])))
    except NoAplica as e:
        print(f"fuera de alcance: {e}")
        sys.exit(3)
