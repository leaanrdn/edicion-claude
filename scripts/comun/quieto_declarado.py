# -*- coding: utf-8 -*-
"""quieto_declarado.py — dónde una pieza está QUIETA A PROPÓSITO: el congelado medido ahí es dato, no rojo (14-11).

⛔ POR QUÉ EXISTE (Ola 1 · ítem 4b/4c de la revisión real 14-11). Los dos controles de congelado frenaban por cuadros
quietos que la pieza TIENE que tener:
  · la ENDCARD reciclada (placa de Veo con cuadros repetidos) — H75 ad2 12-11: `build_av.py` 9 de 10 corridas en rc 4; la
    última «!! CONGELADO medido en video_concat: 39.20s (0.10)» = beat 19 `H74-ENDCARD.mp4` (out 36,50-39,60). Se
    «arregló» con un zoom 1,0→1,04 a la placa para que se mueva.
  · las placas/tarjetas del SUFIJO de `prefijo_sufijo.py` (texto quieto + logo + endcard) — H74 ad4 12-11: el cierre
    «!! CONGELADO medido: 5.77s (1.00s), 6.77s (1.00s), 7.77s (1.80s)» dentro del sufijo 5,17-13,57 s → declarado a mano.
REGLA: el control de congelado NO mira la ventana de la endcard ni la de las placas declaradas (el sufijo). Un congelado
que cae ENTERO adentro (± `TOL`) se informa como dato; uno que empieza o termina afuera (a-roll o b-roll congelado, zoompan
mal armado, clip que no alcanza) sigue en rojo. El PREFIJO de `prefijo_sufijo.py` (plano mudo que SE MUEVE: b-roll con
SFX) sigue medido, y una placa que no se declara como endcard tampoco se descuenta.

VENTANAS (en el tiempo del video medido):
  · cada beat de `timeline.json` (VO sobre b-roll: build_av) cuyo `clip`/`_b` es endcard según `tope_broll.es_endcard` —
    el mismo criterio que ya usan broll_vs_reglas, sonido_broll y el banco. Sub-beats seguidos se unen.
  · el sufijo de `prefijo_sufijo.py` si `--aplicar` corrió (`prefijo_s` en timeline.json): [max(out_end, fin − sufijo_s),
    fin] — el mismo borde que `huecos_broll.prefijo_sufijo_cub`; un video sin el sufijo compuesto no tiene ventana.

CONSUMIDORES: `~/.claude/skills/ugc-broll-ad/build_av.py` (freezedetect final sobre video_concat) ·
`scripts/verificar/cierre_pieza.py` (`veredicto_freeze`, paso 5 sobre el entregable y la etapa av).
TEST: `scripts/verificar/test_congelado_quieto.py`.
"""
import re
import sys
from pathlib import Path

_AQUI = str(Path(__file__).resolve().parent)
if _AQUI not in sys.path:
    sys.path.insert(0, _AQUI)
import tope_broll as TB  # noqa: E402

TOL = 0.07      # s ≈ 2 cuadros a 30 fps: los bordes de beat van redondeados a 3 decimales y freezedetect a 1 cuadro


def congelados(stderr, fin=None):
    """[(t0, t1)] de la salida de `ffmpeg … freezedetect`. Un `freeze_start` sin `freeze_end` = quieto hasta el último
    cuadro (ffmpeg no lo cierra) → t1 = `fin` (None si no se sabe: entonces no cae entero en ninguna ventana)."""
    out, abierto = [], None
    for k, v in re.findall(r"freeze_(start|end): (-?[\d.]+)", stderr or ""):
        if k == "start":
            if abierto is not None:          # dos inicios seguidos (no debería pasar): el 1.º queda sin fin → rojo
                out.append((abierto, None))
            abierto = float(v)
        elif abierto is not None:
            out.append((abierto, float(v)))
            abierto = None
    if abierto is not None:                  # quieto hasta el último cuadro
        out.append((abierto, float(fin) if fin else None))
    return out


def ventanas(tl, fin=None):
    """[(t0, t1, qué)] donde la pieza está quieta a propósito (ver docstring). `tl` = timeline.json (dict)."""
    tl = tl or {}
    vs = []
    for b in tl.get("beats") or []:
        o = b.get("out") or []
        if len(o) == 2 and (TB.es_endcard(b.get("clip")) or TB.es_endcard(b.get("_b"))):
            vs.append([float(o[0]), float(o[1]), f"endcard {Path(str(b.get('clip'))).name}"])
    if "prefijo_s" in tl:
        try:
            E = float(tl.get("sufijo_s") or 0.0)
            tot = float(fin) if fin else float(tl.get("out_total") or 0.0)
            a = max(float(tl.get("out_end") or 0.0), tot - E)
        except (TypeError, ValueError):
            E, a, tot = 0.0, 0.0, 0.0
        if E > 0.05 and tot - a > 0.05:
            vs.append([a, tot, "sufijo (prefijo_sufijo.py)"])
    vs.sort()
    unidas = []
    for v in vs:
        if unidas and v[0] <= unidas[-1][1] + TOL:
            unidas[-1][1] = max(unidas[-1][1], v[1])
            if v[2] not in unidas[-1][2]:
                unidas[-1][2] += " + " + v[2]
        else:
            unidas.append(v)
    return [tuple(v) for v in unidas]


def separar(congs, vents, tol=TOL):
    """(rojos [(t0, t1)], quietos [(t0, t1, qué)]): quieto = cae ENTERO en una ventana (± tol); lo demás, rojo."""
    rojos, quietos = [], []
    for a, b in congs:
        w = next((v for v in vents if b is not None and a >= v[0] - tol and b <= v[1] + tol), None)
        if w:
            quietos.append((a, b, w[2]))
        else:
            rojos.append((a, b))
    return rojos, quietos


def fmt(a, b, unidad=""):
    """«39.20s (0.10)» como lo escribían los dos controles (`unidad`="s" → «(1.00s)», el formato del cierre)."""
    return f"{a:.2f}s ({b - a:.2f}{unidad})" if b is not None else f"{a:.2f}s (hasta el último cuadro)"


def linea_quietos(quietos, unidad=""):
    """La línea de DATO: no empieza con «!!» ni trae las palabras de rojo del cierre (`cierre_pieza.PROBLEMA`: «congelado»,
    «largo»…), así ningún control ni resumen la toma por el rojo."""
    return ("~ quieto a propósito (endcard / sufijo declarado, es dato): "
            + ", ".join(f"{fmt(a, b, unidad)} en {q}" for a, b, q in quietos)) if quietos else ""
