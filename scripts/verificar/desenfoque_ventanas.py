# -*- coding: utf-8 -*-
"""desenfoque_ventanas.py — qué tramos de una pieza están REALMENTE bajo `desenfoque_tramo.py` (24-10, HERRAMIENTA).

Lo usan `texto_vs_cara_final.py` y `capa_vs_persona.py`: sobre un DESENFOQUE la cara no se lee (placa desenfocada y oscurecida), y la
regla de Leandro (24-10) es que el texto eventual va en el CENTRO encima de esa cara. Esas muestras NO cuentan como «texto sobre la cara».

    from desenfoque_ventanas import tramos_aplicados, cubierto, avisos
    vent = tramos_aplicados(edit)           # [(t0, t1), ...] verificados; [] si no hay nada (o el json está vencido)
    cubierto(vent, t)                       # t0 <= t < t1 (el cuadro T1 ya sale nítido: se suelta SECO)

Un tramo cuenta SÓLO si (a) `edit/_desenfoque.json` lo lista, (b) existe `edit/av_nosubs_predesenfoque.mp4` (la copia previa que deja
`desenfoque_tramo.py`) y (c) el av_nosubs actual está de verdad borroso/oscuro en el medio del tramo frente a esa copia (nitidez Laplaciana
< 35 % o brillo < 85 %). Un rebuild que pisó av_nosubs, o una copia previa restaurada, deja el json colgado: (c) lo detecta y el tramo NO cuenta.
27-10: un json de SÓLO OSCURECIDO (`--sigma 0`, «solo_oscurece») no cuenta nunca: la cara se lee, el texto encima sigue en rojo.

    python scripts/verificar/desenfoque_ventanas.py <edit/>      # imprime los tramos verificados (o por qué no)
"""
import json
import sys
from pathlib import Path

import cv2

JSON = "_desenfoque.json"
PRE = "av_nosubs_predesenfoque.mp4"
AV = "av_nosubs.mp4"


def _cuadro(video, t):
    cap = cv2.VideoCapture(str(video))
    try:
        fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
        cap.set(cv2.CAP_PROP_POS_FRAMES, max(0, int(round(t * fps))))
        ok, fr = cap.read()
        if not ok:
            return None
        g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
        return float(cv2.Laplacian(g, cv2.CV_64F).var()), float(g.mean())
    finally:
        cap.release()


def _borroso(av, pre, t0, t1):
    """El av_nosubs actual, en el medio del tramo, ¿está desenfocado/oscurecido frente a la copia previa?"""
    tm = (t0 + t1) / 2
    a, p = _cuadro(av, tm), _cuadro(pre, tm)
    if a is None or p is None:
        return False
    return a[0] < 0.35 * p[0] or a[1] < 0.85 * p[1]


def tramos_aplicados(edit, verbose=True):
    """Tramos [(t0, t1)] del desenfoque realmente aplicado en `edit/` (ver el docstring). [] si nada."""
    if edit is None:
        return []
    edit = Path(edit)
    jf, pre, av = edit / JSON, edit / PRE, edit / AV
    if not jf.exists():
        return []
    if not pre.exists() or not av.exists():
        if verbose:
            print(f"   (desenfoque: {JSON} existe pero falta {PRE if not pre.exists() else AV}: NO se confía en el json)")
        return []
    try:
        js = json.loads(jf.read_text(encoding="utf-8"))
        tr = [(float(a), float(b)) for a, b in js.get("tramos", [])]
    except Exception:  # noqa: BLE001
        return []
    # 27-10 (H67-R1 ad3): `--sigma 0` = SÓLO OSCURECIDO, sin blur → la cara se LEE: el texto encima SÍ es «texto sobre la cara»
    # (antes `_borroso` lo daba por desenfocado por el brillo < 85 % y los gates lo eximían en silencio).
    if js.get("solo_oscurece") or float(js.get("sigma", 7) or 0) <= 0.3:
        if verbose and tr:
            print(f"   (desenfoque: {JSON} es SÓLO OSCURECIDO (sigma {js.get('sigma')}): la cara se lee → no exime nada)")
        return []
    out = []
    for t0, t1 in tr:
        if _borroso(av, pre, t0, t1):
            out.append((t0, t1))
        elif verbose:
            print(f"   (desenfoque {t0:.2f}-{t1:.2f}: el json lo lista pero {AV} NO está desenfocado ahí — json vencido, no cuenta)")
    return out


def cubierto(vent, t):
    """t dentro de un tramo desenfocado. El cuadro T1 es el primero nítido (suelta seco): intervalo semiabierto."""
    return any(t0 - 1e-6 <= t < t1 - 1e-6 for t0, t1 in vent)


def avisos(vent, desde=0.0, hasta=1e9):
    """Líneas «NO APLICA» de los tramos que cruzan la ventana medida [desde, hasta]."""
    return [f"   NO APLICA en {t0:.2f}-{t1:.2f}: desenfoque (cara ilegible)" for t0, t1 in vent if t0 < hasta and t1 > desde]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    v = tramos_aplicados(sys.argv[1])
    print("tramos verificados:", v if v else "ninguno")
