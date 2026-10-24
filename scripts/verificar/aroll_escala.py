# -*- coding: utf-8 -*-
"""aroll_escala.py — GATE del cierre NO DECLARABLE (21-10, Leandro, H36 ad1: «ERROR DE ENCUADRE, NO DEBE IR JAMAS»).

    python scripts/verificar/aroll_escala.py <proy> <adN> [--split X.json]     (rc 0 verde · rc 1 ROJO)

EXCEPCION (24-10, §35-C): `_edicion.json[<pieza>].aroll_ventana = [{t0, t1, formato: ventana|pip, motivo}]` + escala UNIFORME
del a-roll ENTERO (sin crop / borde blureado / titular_bajo) en un plano dentro del tramo. Para un titular sigue ROJO.

REGLA (reglas/FOUNDER-GRABACION-REAL.md 12-10 H26 ad7, 13-10 H32 ad7, 21-10): JAMAS se achica el encuadre original del a-roll
(nada de `bajar_aroll_titular`, ni borde blureado/espejado alrededor). ROJO si `edit/split.json` tiene un plano con
`titular_bajo`, un clip `*titular_bajo*`, o escala/zoom_aroll/scale < 1,0. Sin split.json = verde (no aplica).
"""
import argparse
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DL = Path.home() / "Downloads"
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import decisiones as _D  # noqa: E402  (umbrales y listas: scripts/comun/decisiones/aroll_escala.json)
CLAVES_ESCALA = tuple(_D.valor("aroll_escala", "claves_escala"))


def _num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def escala_uniforme(p):
    """True si el plano escala el a-roll ENTERO de forma uniforme: todas las claves de escala presentes valen lo mismo, sin
    escala por eje distinta (escala_x/escala_y/sx/sy), sin recorte (crop) ni borde blureado/espejado, entre 0,2 y 1."""
    vals = [_num(p[k]) for k in CLAVES_ESCALA if k in p]
    if not vals or any(v is None for v in vals) or max(vals) - min(vals) > 1e-6 or not (_D.valor("aroll_escala", "escala_min") <= vals[0] < 0.999):
        return False
    for kx, ky in (("escala_x", "escala_y"), ("sx", "sy"), ("scale_x", "scale_y")):
        if (kx in p or ky in p) and (_num(p.get(kx)) is None or _num(p.get(ky)) is None or abs(_num(p[kx]) - _num(p[ky])) > 1e-6):
            return False
    if any(p.get(k) for k in _D.valor("aroll_escala", "claves_que_invalidan")):
        return False
    return True


def tramos_declarados(tdir, pieza):
    """§35-C (Leandro 24-10): `_edicion.json[<pieza>].aroll_ventana = [{"t0":..,"t1":..,"formato":"ventana"|"pip","motivo":"…"}]`
    = el a-roll ENTERO pasa a ventana/PIP como CAMBIO DE FORMATO (no para dejarle lugar a un titular). Sin motivo = no vale."""
    try:
        ed = json.loads((Path(tdir) / "_edicion.json").read_text(encoding="utf-8"))
    except Exception:
        return []
    out = []
    for d in (ed.get(pieza, {}) or {}).get("aroll_ventana", []) or []:
        if (isinstance(d, dict) and _num(d.get("t0")) is not None and _num(d.get("t1")) is not None
                and str(d.get("formato", "")).lower() in _D.valor("aroll_escala", "formatos_validos") and str(d.get("motivo", "")).strip()):
            out.append((_num(d["t0"]), _num(d["t1"])))
    return out


def rojos_de(split, declarados=()):
    out = []
    _M = _D.valor("aroll_escala", "margen_tramo_s")
    for i, p in enumerate(split.get("planos", []) if isinstance(split, dict) else []):
        if not isinstance(p, dict):
            continue
        t = f"plano {i} ({p.get('t0')}-{p.get('t1')}s)"
        a, b = _num(p.get("t0")), _num(p.get("t1"))
        if (a is not None and b is not None and escala_uniforme(p) and "titular_bajo" not in str(p.get("clip", "")).lower()
                and any(a >= d0 - _M and b <= d1 + _M for d0, d1 in declarados)):
            continue          # §35-C: a-roll entero en ventana/PIP, cambio de formato DECLARADO y escala uniforme
        if p.get("titular_bajo"):
            out.append(f"{t}: titular_bajo (a-roll achicado con borde blureado)")
        if "titular_bajo" in str(p.get("clip", "")).lower():
            out.append(f"{t}: clip de titular bajo ({Path(str(p['clip'])).name})")
        for k in CLAVES_ESCALA:
            try:
                if k in p and float(p[k]) < 0.999:
                    out.append(f"{t}: {k}={p[k]} < 1,0 (a-roll achicado)")
            except (TypeError, ValueError):
                pass
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda"); ap.add_argument("pieza"); ap.add_argument("--split")
    a = ap.parse_args()
    t = Path(a.tanda)
    tdir = t if t.is_absolute() else DL / a.tanda
    if not tdir.is_dir():
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
        import tanda_nombre as _TN
        tdir = _TN.dl_dir(a.tanda)
    sj = Path(a.split) if a.split else tdir / a.pieza / "edit" / "split.json"
    if not sj.exists():
        print(f"aroll_escala {a.tanda} {a.pieza}: OK - sin split.json (no aplica)")
        return 0
    try:
        S = json.loads(sj.read_text(encoding="utf-8"))
    except Exception as ex:
        print(f"aroll_escala {a.tanda} {a.pieza}: ROJO - no pude leer {sj}: {ex}")
        return 1
    r = rojos_de(S, tramos_declarados(tdir, a.pieza))
    if r:
        print(f"aroll_escala {a.tanda} {a.pieza}: ROJO - a-roll achicado (JAMAS, reglas 12-10/13-10/21-10); "
              "`bajar_aroll_titular.py --quitar` y rehacer desde plan_broll/split")
        for x in r:
            print("   - " + x)
        return 1
    print(f"aroll_escala {a.tanda} {a.pieza}: OK - ningun tramo de a-roll achicado")
    return 0


if __name__ == "__main__":
    sys.exit(main())
