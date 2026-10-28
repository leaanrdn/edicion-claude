# -*- coding: utf-8 -*-
"""Recalcula la VARA por proceso del medidor de uso (28-10, control de gasto) desde lo MEDIDO:
  · RENOVADA            ← `analisis/_costos/registro-edicion.json` (total_eq_modelo, M) de las renovadas base.
  · EDICION-HOOK/CUERPO/COMPLETO, CORRECCION ← `analisis/_tiempos/procesos.jsonl` (filas «agente»: minutos y, desde el
    28-10, `eqm` = M de EQ_MODELO que escribe `registro_tiempos.py` en SubagentStop). Agentes de la misma
    (tanda, pieza, proceso) se suman (continuaciones).
  · PREPARACION no se recalcula acá (necesita la transcripción del coordinador): queda la provisoria.
Mediana por proceso; lo listado en `_fijo` (p. ej. los 25 min del hook, vara de Leandro) no se toca. Un proceso se
actualiza sólo con n ≥ 3 (tiempo) / n ≥ 5 (tokens).

Uso:
  python scripts/analisis/vara_actualizar.py                    muestra actual → nuevo (no escribe)
  python scripts/analisis/vara_actualizar.py --escribir         escribe analisis/_costos/vara-procesos.json
  python scripts/analisis/vara_actualizar.py --sumar-base H69   suma una renovada sana a la base (y recalcula)
  --raiz <dir>  otro repo (pruebas)
"""
import datetime as _dt
import json
import re
import statistics
import sys
from pathlib import Path

RAIZ_DEF = Path(__file__).resolve().parents[2]
MIN_N_TIEMPO, MIN_N_TOKENS = 3, 5
RE_TAREA = re.compile(r"\[TAREA:\s*([A-ZÁÉÍÓÚÑ_]+)\s*[·\-]\s*([^\]]*?)\s*\]")
RE_PIEZA = re.compile(r"(?<![-\w])(ad\d+|c\d+)\b", re.I)


def clave(tarea):
    m = RE_TAREA.search(tarea or "")
    if not m:
        return None
    tipo, resto = m.group(1).upper(), m.group(2)
    if tipo == "EDICION":
        if re.search(r"cuerpo", resto, re.I):
            return "EDICION-CUERPO"
        if re.search(r"complet", resto, re.I):
            return "EDICION-COMPLETO"
        return "EDICION-HOOK" if RE_PIEZA.search(resto) else None
    return "CORRECCION" if tipo == "CORRECCION" else None


def _en_base(texto, base):
    return any(re.search(rf"(?<![A-Za-z0-9]){re.escape(h)}(?![0-9])", texto or "", re.I) for h in base)


def _med(xs):
    return round(statistics.median(xs), 2) if xs else None


def calcular(raiz, vara):
    base = vara.get("_base_renovadas") or []
    out = {}
    # RENOVADA
    try:
        reg = json.loads((raiz / "analisis" / "_costos" / "registro-edicion.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        reg = {}
    ren = [v["total_eq_modelo"] / 1e6 for k, v in reg.items()
           if isinstance(v, dict) and (v.get("total_eq_modelo") or 0) > 0 and _en_base(k, base)]
    if ren:
        out["RENOVADA"] = {"M": round(statistics.median(ren), 1), "_n": len(ren),
                           "_rango": [round(min(ren), 1), round(max(ren), 1)]}
    # agentes por proceso
    grupos = {}
    try:
        with open(raiz / "analisis" / "_tiempos" / "procesos.jsonl", encoding="utf-8") as f:
            for l in f:
                try:
                    r = json.loads(l)
                except ValueError:
                    continue
                if r.get("tipo") != "agente":
                    continue
                k = clave(r.get("proceso"))
                if not k or not _en_base(f"{r.get('tanda') or ''} {r.get('proceso') or ''}", base):
                    continue
                g = grupos.setdefault((k, r.get("tanda"), r.get("pieza"), r.get("proceso")), {"seg": 0.0, "eqm": None})
                g["seg"] += float(r.get("seg") or 0)
                if r.get("eqm") is not None:
                    g["eqm"] = (g["eqm"] or 0.0) + float(r["eqm"])
    except OSError:
        pass
    for k in ("EDICION-HOOK", "EDICION-CUERPO", "EDICION-COMPLETO", "CORRECCION"):
        gs = [g for (kk, *_r), g in grupos.items() if kk == k]
        mins = [g["seg"] / 60 for g in gs if g["seg"] > 0]
        eqs = [g["eqm"] for g in gs if g["eqm"] is not None]
        d = {}
        if len(mins) >= MIN_N_TIEMPO:
            d["min"] = round(statistics.median(mins))
            d["_n_min"] = len(mins)
        if len(eqs) >= MIN_N_TOKENS:
            d["M"] = round(statistics.median(eqs), 2)
            d["_n_M"] = len(eqs)
        if d:
            out[k] = d
    return out


def aplicar(vara, nuevo):
    v = json.loads(json.dumps(vara))
    for p, d in nuevo.items():
        actual = v.setdefault("procesos", {}).setdefault(p, {})
        fijo = set(actual.get("_fijo") or [])
        for a, b in d.items():
            if a not in fijo:
                actual[a] = b
    v["_actualizado"] = _dt.date.today().isoformat()
    return v


def main(a):
    raiz = Path(a[a.index("--raiz") + 1]) if "--raiz" in a else RAIZ_DEF
    ruta = raiz / "analisis" / "_costos" / "vara-procesos.json"
    try:
        vara = json.loads(ruta.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"no pude leer {ruta}: {e}")
        return 1
    if "--sumar-base" in a:
        h = a[a.index("--sumar-base") + 1].upper()
        if h not in vara.setdefault("_base_renovadas", []):
            vara["_base_renovadas"].append(h)
    nuevo = calcular(raiz, vara)
    print(f"base: {', '.join(vara.get('_base_renovadas') or [])}")
    for p in sorted(set(vara.get("procesos", {})) | set(nuevo)):
        act = vara.get("procesos", {}).get(p, {})
        nv = nuevo.get(p, {})
        cols = []
        for campo in ("M", "min"):
            if campo in act or campo in nv:
                fijo = campo in (act.get("_fijo") or [])
                cols.append(f"{campo} {act.get(campo, '—')} → {act.get(campo) if fijo else nv.get(campo, act.get(campo, '—'))}"
                            + (" (fijo)" if fijo else ""))
        n = nv.get("_n") or nv.get("_n_min") or nv.get("_n_M") or "sin datos nuevos"
        print(f"  {p:<18} " + " · ".join(cols) + f"  [n {n}]")
    if "--escribir" in a:
        v = aplicar(vara, nuevo)
        tmp = ruta.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(v, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        tmp.replace(ruta)
        print(f"escrito {ruta}")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
