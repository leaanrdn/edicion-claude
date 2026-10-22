# -*- coding: utf-8 -*-
"""cortes_aroll.py — dónde SALTA el a-roll de una pieza (fin de toma / recorte interno) y qué borde de b-roll es válido ahí.

Regla (Leandro 07-10, reglas/BROLL.md § «B-ROLL EN UN CORTE DEL A-ROLL = CUBRE EL CORTE»):
  SALIDA  = cuadro del corte o hasta 3 cuadros DESPUÉS (ceil), nunca antes, y ≤ ataque de la 1.ª palabra del clip nuevo.
  ENTRADA = cuadro del corte o hasta 3 cuadros ANTES (floor), nunca después, y ≥ fin de la última palabra del clip anterior.
  Un borde a > 0,25 s de un corte no se toca (sigue la regla de las tres posiciones).

API: cortes(edit_dir) · palabras(edit_dir) · evaluar(t, tipo, cortes, words, fps) · fps_de(edit_dir)
Lo usan scripts/componer/snap_broll_cortes.py (propone/aplica) y scripts/verificar/bordes_broll.py (gate).
"""
import json
import math
from pathlib import Path

CERCA = 0.25      # s: un borde a ≤ CERCA de un corte «cae en el corte»
MARGEN_F = 3      # cuadros de sesgo permitidos hacia el clip que se debe ver
EPS = 1e-3
VOZ_EPS = 0.03  # s: holgura al decidir si hay voz entre el borde y el corte


def _tl(edit_dir):
    return json.loads((Path(edit_dir) / "timeline.json").read_text(encoding="utf-8"))


def fps_de(edit_dir, default=30):
    try:
        t = _tl(edit_dir)
        tk = t["takes"][0]
        d = tk["out1"] - tk["out0"]
        return round(tk["frames"] / d) if d > 0 else default
    except Exception:
        return default


def palabras(edit_dir):
    return _tl(edit_dir).get("words", [])


def cortes(edit_dir):
    """[{t, tipo: 'take'|'recorte', take}] en tiempo de SALIDA, ordenados.
    t_out = out0 + (a − cut0 − Σ duración de los `removed` anteriores dentro del take, recortados a [cut0, ∞))."""
    out = []
    for tk in _tl(edit_dir)["takes"]:
        o0, c0 = tk["out0"], tk.get("cut0") or 0.0
        if o0 > EPS:
            out.append({"t": o0, "tipo": "take", "take": tk["i"]})
        previo = 0.0
        for a, b in sorted(tk.get("removed", [])):
            a2, b2 = max(a, c0), max(b, c0)       # lo anterior a cut0 ya no está en el crudo usado
            if b2 <= a2:
                continue
            t = tk["out0"] + (a2 - c0 - previo)
            # t < 0,3 s = recorte de cabeza del 1.er take (cae dentro de «¿Le», no es un salto visible)
            if 0.3 < t < tk["out1"] - EPS:            # un recorte pegado al final del take = el corte del take siguiente
                out.append({"t": t, "tipo": "recorte", "take": tk["i"]})
            previo += b2 - a2
    return sorted(out, key=lambda c: c["t"])


def _ventana_voz(t, words):
    """(fin de la última palabra que termina ≤ corte, ataque de la 1.ª palabra que empieza ≥ corte)."""
    prev = [w["e"] for w in words if w["e"] <= t + 0.03]
    sig = [w["s"] for w in words if w["s"] >= t - 0.03]
    return (max(prev) if prev else None), (min(sig) if sig else None)


def toca_otro_broll(t, tipo, propio, tramos, fps=30):
    """True si en `t` el borde de `propio` (t0,t1) se TOCA con el de OTRO b-roll (salida de uno = entrada del otro, ±1 cuadro,
    misma zona/modo): ahí nunca se ve a-roll -> borde EXENTO (07-10). `tramos` = [(t0,t1,modo)] (bordes_broll.tramos)."""
    if not tramos:
        return False
    mp = [m for a, b, m in tramos if abs(a - propio[0]) < EPS and abs(b - propio[1]) < EPS]
    mp = mp[0] if mp else None
    tol = 1.0 / fps + EPS
    for a, b, m in tramos:
        if abs(a - propio[0]) < EPS and abs(b - propio[1]) < EPS:
            continue
        otro = b if tipo == "entrada" else a      # entrada <-> salida del anterior · salida <-> entrada del siguiente
        # 17-10 (H35 ad5, split `clip_arriba` → insert verde): un split que TERMINA donde empieza un b-roll de CUADRO ENTERO
        # (verde-centro / full) tampoco muestra el corte: lo tapa ese b-roll. Antes exigía el mismo modo y el split pedía salir
        # en corte+1 cuadro mientras el verde pedía entrar en corte−1 (solape de 1 cuadro = micro-plano + cuadro intruso).
        if abs(otro - t) <= tol and (mp is None or m == mp or (mp in ("split", "split-inv") and m in ("verde", "full"))):
            return True
    return False


def evaluar(t, tipo, cs, words, fps=30):
    """Borde de b-roll en `t` (tipo 'entrada'|'salida'). Devuelve None si no cae en un corte (±CERCA), o
    dict {corte, ok, propuesto, motivo, lo, hi} con la ventana válida en segundos (cuadros exactos)."""
    cand = [c for c in cs if abs(c["t"] - t) <= CERCA]
    if not cand:
        return None
    c = min(cand, key=lambda c: abs(c["t"] - t))["t"]
    # 07-10 (coordinador): «en el corte» = SIN voz entre el borde y el corte. Con una palabra que empieza/termina en medio es una
    # posición elegida (INICIO CON DELAY tras 1-2 palabras, o FINAL que termina con la frase): no se toca, sigue las tres posiciones.
    a, b = min(t, c) + VOZ_EPS, max(t, c) - VOZ_EPS
    if b > a and any(w["s"] < b and w["e"] > a for w in words):   # alguna palabra se solapa con el tramo borde↔corte
        return None
    fin_prev, ataque = _ventana_voz(c, words)
    cf_ceil, cf_floor = math.ceil(c * fps - EPS), math.floor(c * fps + EPS)
    if tipo == "salida":
        lo = cf_ceil
        hi = lo + MARGEN_F
        if ataque is not None:
            hi = min(hi, math.floor(ataque * fps + EPS))
        hi = max(lo, hi)
    else:
        hi = cf_floor
        lo = hi - MARGEN_F
        if fin_prev is not None:
            lo = max(lo, math.ceil(fin_prev * fps - EPS))
        lo = min(lo, hi)
    f = round(t * fps)
    ok = lo <= f <= hi
    prop = min(max(f, lo), hi)
    motivo = ""
    if not ok:
        if tipo == "salida":
            motivo = ("sale ANTES del corte (asoma el clip viejo y salta)" if f < lo else
                      "sigue tras el ataque de la 1.ª palabra del clip nuevo" if (ataque is not None and f > math.floor(ataque * fps + EPS))
                      else "sale >3 cuadros después del corte")
        else:
            motivo = ("entra DESPUÉS del corte (asoma el clip nuevo sin b-roll)" if f > hi else
                      "entra antes del fin de la última palabra del clip anterior" if (fin_prev is not None and f < math.ceil(fin_prev * fps - EPS))
                      else "entra >3 cuadros antes del corte")
    return {"corte": c, "ok": ok, "propuesto": prop / fps, "motivo": motivo, "lo": lo / fps, "hi": hi / fps,
            "fin_prev": fin_prev, "ataque": ataque}
