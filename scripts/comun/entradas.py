# -*- coding: utf-8 -*-
"""Curvas de ENTRADA medidas (XCEPTION 17-11, paquete P1 ENTRADAS-TEXTO): lector de `scripts/comun/decisiones/entradas.json`.

Forma copiada de `scripts/comun/apertura_fx.py`: los TIPOS y sus números viven en DATOS (el json, con `_fuente`/`_doc`), este módulo
sólo los lee por `decisiones.leer` y los resuelve. Sumar un tipo = agregar una entrada en `tipos` del json; este módulo no se toca.
Lo usan: presets_texto (`entrada:{tipo, ms?, desde?}` → ASS) y texto_pantalla (`--entrada` → cuadros PNG). Lo leen después
P3 (overlay_resorte / chip_crece), P12, P7, P13 y P2b: NO copien números, pidan la curva acá.

    from comun import entradas as EN
    EN.tipos("texto")                    # ('blur', 'blur_lento', 'sube_borde', 'asienta', 'desliza_blur')
    c = EN.curva("blur")                 # dict: cuadros, ms (150), ease, blur_px, op0, sube_px, lado_px, escala0, giro0, desde_borde…
    c = EN.curva("blur", ms=300)         # la misma curva estirada a 300 ms (un `ms` del pedido manda sobre el medido)
    EN.estado(c, t_ms)                   # {u, avance, blur_px, alfa, escala, giro, dy, dx} en ese instante (t_ms desde que entra)
    EN.por_cuadro(c)                     # [estado del cuadro 0, 1, … N-1, REPOSO] a 30 fps: N cuadros de entrada + el quieto
    EN.blur_ass(px)                      # sigma de glifo (px 1080) → valor de \\blur de libass (medido ×1,2; sólo con \\bord0)

Convenciones (las mismas del json `_doc`): px de 1080x1920; dy + = el elemento está MÁS ABAJO que su lugar; dx + = más a la
derecha; `desde_borde` ('abajo'|'arriba') = el recorrido sale del borde del cuadro: dy vuelve 0 y el consumidor multiplica SU
distancia al borde por (1 − avance). El reposo (t ≥ ms) es siempre blur 0 · alfa 1 · escala 1 · giro 0 · dy dx 0.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import decisiones as _D  # noqa: E402

EASES = {
    "out_quad": lambda u: 1 - (1 - u) ** 2,     # la de la casa (presets_texto._ease, 57/84)
    "out_cubic": lambda u: 1 - (1 - u) ** 3,    # A01 desliza_blur (ficha 01)
    "lineal": lambda u: u,
}
_DEF = {"ease": "out_quad", "blur_px": 0.0, "op0": 1.0, "sube_px": 0.0, "lado_px": 0.0, "escala0": 1.0, "giro0": 0.0,
        "desde_borde": None, "escala_claves": None}


def _cfg():
    return _D.leer("entradas")


def tipos(aplica=None):
    """Tipos de la tabla; `aplica` = 'texto' | 'chip' | 'overlay' filtra por a qué elemento sirven."""
    return tuple(k for k, v in _cfg()["tipos"].items() if aplica is None or aplica in v.get("aplica", ()))


def ease(nombre, u):
    if nombre not in EASES:
        raise ValueError("ease «%s» no existe; válidas: %s" % (nombre, ", ".join(EASES)))
    return EASES[nombre](max(0.0, min(1.0, float(u))))


def curva(tipo, ms=None, **pisar):
    """-> dict con la curva del tipo (defaults + json + `pisar`) y su `ms` (el medido = cuadros·1000/fps, o el pedido)."""
    if isinstance(tipo, dict):          # ya resuelta: se devuelve igual, o se vuelve a resolver con el ms / lo pisado nuevo
        if ms is None and not pisar:
            return tipo
        tipo = tipo["tipo"]
    c = _cfg()
    t = c["tipos"].get(tipo)
    if t is None:
        raise ValueError("entrada «%s» no existe en entradas.json; válidas: %s" % (tipo, ", ".join(c["tipos"])))
    fps = float(c["fps"])
    d = dict(_DEF, tipo=tipo, fps=fps)
    d.update({k: v for k, v in t.items() if k not in ("aplica", "medido")})
    d.update(pisar)
    if ms:
        d["ms"] = int(round(float(ms)))
        d["cuadros"] = d["ms"] * fps / 1000.0
    else:
        d["ms"] = int(round(float(d["cuadros"]) * 1000.0 / fps))
    return d


def _por_claves(claves, u, nombre_ease):
    """Escala por tramos [[u, valor], …]: dentro de cada tramo avanza con el ease (resorte con sobrepaso)."""
    for (ua, va), (ub, vb) in zip(claves[:-1], claves[1:]):
        if u <= ub:
            return va + (vb - va) * ease(nombre_ease, 0.0 if ub <= ua else (u - ua) / (ub - ua))
    return claves[-1][1]


def estado(c, t_ms):
    """Estado del elemento a `t_ms` ms de que empieza a entrar (≥ ms = reposo)."""
    c = curva(c) if isinstance(c, str) else c
    ms = float(c["ms"])
    u = 1.0 if ms <= 0 else max(0.0, min(1.0, float(t_ms) / ms))
    e = ease(c["ease"], u)
    k = 1.0 - e
    esc = _por_claves(c["escala_claves"], u, c["ease"]) if c.get("escala_claves") else 1.0 + (float(c["escala0"]) - 1.0) * k
    return {"u": u, "avance": e, "blur_px": float(c["blur_px"]) * k, "alfa": float(c["op0"]) + (1.0 - float(c["op0"])) * e,
            "escala": esc, "giro": float(c["giro0"]) * k, "dy": 0.0 if c.get("desde_borde") else float(c["sube_px"]) * k,
            "dx": float(c["lado_px"]) * k}


def por_cuadro(c, ms=None, fps=None):
    """[estado en el cuadro 0 … N-1 de la entrada, REPOSO]: N = los `cuadros` medidos (redondeo hacia arriba: 4,5 → 5), más el
    quieto final. `fps` distinto de 30 reparte la MISMA duración en otros cuadros."""
    c = curva(c, ms) if (isinstance(c, str) or ms is not None) else c
    fps = float(fps or c.get("fps") or _cfg()["fps"])
    n = float(c["cuadros"]) * fps / float(c.get("fps") or fps)
    out, k = [], 0
    while k < n - 1e-6:
        out.append(estado(c, k * 1000.0 / fps))
        k += 1
    return out + [estado(c, float(c["ms"]))]


def cuadros(c, ms=None):
    """Cuadros de ENTRADA (sin el de reposo) a 30 fps."""
    return len(por_cuadro(c, ms)) - 1


def blur_ass(px):
    """sigma de glifo en px de 1080 → \\blur de libass (medido 17-11: ×1,2, con \\bord0; ver `_blur_ass_por_px` del json)."""
    return round(max(0.0, float(px)) * float(_cfg()["blur_ass_por_px"]), 1)
