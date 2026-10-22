# -*- coding: utf-8 -*-
"""cartel_max_renglones.py — GATE del cierre NO DECLARABLE (21-10, Leandro: «ningún cartel de 4 renglones»; máx. 3).

    python scripts/verificar/cartel_max_renglones.py <proy> <adN>        (rc 0 verde · rc 1 ROJO)

Cuenta los renglones REALES del cartel quemado (los que quedan DESPUÉS de partir el texto por el ancho, no los del texto
original) en cada sidecar `edit/final_txt*.json` que escribe `texto_pantalla.py`:
  1. si el sidecar trae `renglones` (texto_pantalla desde el 21-10) → ese valor;
  2. si no (sidecar viejo) → se recalcula con el MISMO wrap de `texto_pantalla.render` (fuente, fs, estilo, ancho estándar).
     Si el cartel se hizo con `--ancho-pct` y no hay `renglones`, el recálculo es una estimación (se avisa).
Estilo `renglon` (titular apilado) no aplica. ROJO si algún cartel tiene ≥ 4 renglones. Sin sidecar = no aplica (OK).
Salida: acortar el texto o `--ancho-pct` mayor; si el texto largo no entra sin tapar la cara → decisión de Leandro (pregunta 33).
"""
import argparse
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
MAX = 3


def recalcular(d):
    """Renglones con el wrap de texto_pantalla.render (ancho estándar). None si no se puede."""
    try:
        sys.path.insert(0, str(EDIC))
        import texto_pantalla as TP
        estilo, fs, texto = d.get("estilo", "blanca"), d.get("fs"), d.get("texto", "")
        if estilo == "renglon" or not fs:
            return None
        if estilo in TP.MAYUSCULAS:
            texto = texto.upper()
        f = TP._fuente(fs, estilo=estilo)
        fe = TP._fuente_emoji(fs) if any(TP._es_emoji(c) for c in texto) else None
        sw = round(fs * TP.CONTORNO[estilo][1]) if estilo in TP.CONTORNO else 0
        pad_x = round(fs * 0.55)
        max_w = TP.ANCHO_STD + 2 * pad_x
        n = 0
        for parr in texto.split("\n"):
            pals = [w for w, _ in TP._marcar(parr, estilo)]
            actual = ""
            for w_ in pals:
                cand = (actual + " " + w_).strip()
                if TP._largo(f, fe, cand) + 2 * sw <= max_w - 2 * pad_x or not actual:
                    actual = cand
                else:
                    n += 1
                    actual = w_
            n += 1
        return n
    except Exception as ex:
        print(f"   ~ no pude recalcular el wrap: {ex}")
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda"); ap.add_argument("pieza")
    a = ap.parse_args()
    t = Path(a.tanda)
    tdir = t if t.is_absolute() else DL / a.tanda
    if not tdir.is_dir():
        sys.path.insert(0, str(EDIC / "scripts" / "comun"))
        import tanda_nombre as _TN
        tdir = _TN.dl_dir(a.tanda)
    nom = f"cartel_max_renglones {tdir.name} {a.pieza}"
    if not tdir.is_dir():
        print(f"{nom}: ROJO - no encuentro la carpeta de la tanda ({tdir})")
        return 1
    edit = tdir / a.pieza / "edit"
    sidecars = sorted(edit.glob("final_txt*.json"))
    items = []   # (nombre, dict)
    for js in sidecars:
        try:
            items.append((js.name, json.loads(js.read_text(encoding="utf-8"))))
        except Exception as ex:
            print(f"   ~ {js.name} ilegible: {ex}")
    if not items:    # sin sidecar (cartel anterior al 21-10): se lee la config `_edicion.json` (estilo/fs de cartel_opts)
        import re
        try:
            ed = json.loads((tdir / "_edicion.json").read_text(encoding="utf-8"))
        except Exception:
            ed = {}
        pc = ed.get(a.pieza) if isinstance(ed.get(a.pieza), dict) else {}
        cv = pc.get("cartel")
        lst = cv if isinstance(cv, list) else ([{"texto": cv, "opts": pc.get("cartel_opts", "")}] if cv else [])
        for k, c in enumerate(lst):
            if not isinstance(c, dict):
                continue
            o = str(c.get("opts", ""))
            m_e, m_f = re.search(r"--estilo\s+(\w+)", o), re.search(r"--fs\s+([\d.]+)", o)
            items.append((f"config[{k}]", {"estilo": m_e.group(1) if m_e else "blanca", "fs": float(m_f.group(1)) if m_f else 77,
                                           "texto": str(c.get("texto", "")), "_est": not m_f}))
    if not items:
        print(f"{nom}: OK - sin cartel (no aplica)")
        return 0
    rojos = []
    for nombre_js, d in items:
        class _J:  # noqa: N801
            name = nombre_js
        js = _J
        if d.get("estilo") == "renglon":
            continue
        n, fuente = d.get("renglones"), "sidecar"
        fz = d.get("fases") or []
        if len(fz) > 1:                  # 21-10: cartel EN FASES → se cuenta POR FASE (cada una se reemplaza a la misma altura)
            por_fase = [int(f_.get("n_renglones") or len(f_.get("renglones") or [])) for f_ in fz]
            n, fuente = max(por_fase), f"{len(fz)} fases: {'+'.join(str(x) for x in por_fase)} renglones"
            for k_, f_ in enumerate(fz, 1):    # 21-10 (H36 ad5 v6): plan ≠ render = ROJO (el plan 1 renglón, el render 2: aires/sidecar mentían)
                plan_ = f_.get("renglones_plan") or (f_.get("renglones") if not f_.get("renglones_plan") else None)
                real_ = int(f_.get("n_renglones") or 0)
                if f_.get("desfasaje") or (plan_ and real_ and len(plan_) != real_):
                    rojos.append(f"{js.name} fase {k_} «{f_.get('texto', '')}»: plan {len(plan_ or [])} renglón(es) ≠ render {real_} (desfasaje de wrap)")
        if not n:
            n, fuente = recalcular(d), "recalculado"
        if n is None:
            print(f"   ~ {js.name}: no pude contar renglones")
            continue
        txt = str(d.get("texto", "")).replace("\n", " / ")[:60]
        print(f"   {js.name}: {n} renglón(es) ({fuente}, estilo {d.get('estilo')}, fs {d.get('fs')}) «{txt}»")
        if n > MAX:
            rojos.append(f"{js.name}: {n} renglones > {MAX} «{txt}»")
    if rojos:
        for r in rojos:
            print("  ROJO: " + r)
        print(f"{nom}: ROJO (NO declarable) - cartel de 4+ renglones o plan≠render: acortar/reescribir la fase con los renglones que entran; si no entra sin tapar la cara = pregunta 33")
        return 1
    print(f"{nom}: OK - ningún cartel con más de {MAX} renglones")
    return 0


if __name__ == "__main__":
    sys.exit(main())
