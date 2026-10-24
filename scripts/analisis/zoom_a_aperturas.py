# -*- coding: utf-8 -*-
"""zoom_a_aperturas.py — vuelca UN zoom medido (medir_zoom_apertura.py --json) a `scripts/comun/decisiones/aperturas.json` como DATOS.

Crea `zoom_kf[<nombre>]` (keyframes por cuadro: [t_rel_s, Z, sigma_frac]) y un tipo `tipos[<nombre>]` con los flags de fx_pass.
Z = escala relativa al encuadre BASE (siempre >= 1): zoom-in -> base = antes del zoom; zoom-out -> base = al terminar.
sigma_frac = sigma del gblur como fracción del ANCHO (la muestra lo multiplica por el ancho de la pieza).
Uso: python scripts/analisis/zoom_a_aperturas.py <medicion.json> --nombre zoom_in_v03 --plano 0 --cuadros 29 70 --vuelve|--queda
         [--evento N (índice del evento para el punto fijo; default el 1.º del rango)] [--whoosh|--sin-whoosh] [--fuente "texto"]
--queda: el zoom se mantiene hasta el 1.er corte de la pieza (fx_pass lee los cortes); --vuelve: los keyframes ya traen la vuelta."""
import argparse
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
AP = RAIZ / "scripts" / "comun" / "decisiones" / "aperturas.json"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("medicion")
    ap.add_argument("--nombre", required=True)
    ap.add_argument("--cuadros", nargs=2, type=int, required=True, help="cuadro inicial (S de base) y final del tramo a copiar")
    ap.add_argument("--vuelve", action="store_true")
    ap.add_argument("--queda", action="store_true")
    ap.add_argument("--out", action="store_true", help="zoom-out (base = al terminar)")
    ap.add_argument("--evento", type=int, default=None)
    ap.add_argument("--whoosh", action="store_true")
    ap.add_argument("--fuente", default="")
    ap.add_argument("--nota", default="")
    a = ap.parse_args()
    r = json.loads(Path(a.medicion).read_text(encoding="utf-8"))
    fps = r["fps"]
    c0, c1 = a.cuadros
    ser = {d["c"]: d for d in r["serie"]}
    tramo = [ser[c] for c in range(c0, c1 + 1) if ser[c].get("S") is not None]
    S = [d["S"] for d in tramo]
    base = S[-1] if a.out else S[0]
    Z = [s / base for s in S]
    if a.vuelve:                                   # la deriva de la cámara no se copia: la vuelta cierra EXACTO en 1
        Z[-1] = 1.0
    kf = [[round((d["c"] - c0) / fps, 4), round(z, 4), round(d.get("sigma_frac", 0.0), 5)] for d, z in zip(tramo, Z)]
    ev = [e for e in r["eventos"] if c0 <= e["cuadro_ini"] <= c1]
    e = ev[a.evento if a.evento is not None else 0] if ev else {}
    pvc = e.get("punto_vs_cabeza") or {}
    ent = dict(
        _fuente=a.fuente or f"{r['video']} (medido con scripts/analisis/medir_zoom_apertura.py, cuadros {c0}-{c1} @ {fps} fps)",
        fps_ref=fps, arranca_s=round(c0 / fps, 4), queda=bool(a.queda), keyframes=kf,
        z_max=round(max(Z), 4), duracion_s=kf[-1][0],
        punto_fijo_ref=e.get("punto_fijo"), punto_fijo_en_cabezas=[pvc.get("dx_cabezas", 0.0), pvc.get("dy_cabezas", 0.0)],
        punto_fijo_dispersion=e.get("punto_fijo_dispersion"),
        escala_persona_ref=e.get("escala_persona"))
    d = json.loads(AP.read_text(encoding="utf-8"))
    d.setdefault("zoom_kf", {})[a.nombre] = ent
    d["tipos"][a.nombre] = {"flags": ["--apertura", "zoom_kf", "--zoom-kf", a.nombre], "whoosh": bool(a.whoosh),
                            "nota": a.nota or ("COPIA EXACTA de la referencia (24-10): " + ("se queda hasta el 1.er corte" if a.queda else "vuelve") +
                                               f", Z max {ent['z_max']}, centrado en la CABEZA de la pieza. Keyframes en zoom_kf[{a.nombre}]")}
    if not a.whoosh:
        d["tipos"][a.nombre]["flags"] += ["--sin-whoosh"]
    s = json.dumps(d, ensure_ascii=False, indent=2)
    s = re.sub(r"\[\s*([^\[\]{}]*?)\s*\]", lambda m: "[" + re.sub(r"\s*\n\s*", " ", m.group(1)) + "]", s)   # listas planas en 1 renglón
    AP.write_text(s + "\n", encoding="utf-8")
    print(f"{a.nombre}: {len(kf)} keyframes, arranca {ent['arranca_s']} s, Z max {ent['z_max']}, queda={ent['queda']}, "
          f"punto fijo en cabezas {ent['punto_fijo_en_cabezas']}")


if __name__ == "__main__":
    main()
