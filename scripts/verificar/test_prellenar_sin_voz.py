# -*- coding: utf-8 -*-
"""test_prellenar_sin_voz.py — una pieza MUDA (text-stack: carteles «…» sobre clips mudos + música) es SIN VOZ (12-11, H74).

`prellenar_edicion.es_sin_voz` (la única regla; la usa también `ficha_pieza.py`) pedía «(sin voz» en el título y
NINGÚN bloque `[ETIQUETA]`. H74 ad2 se titula «FACELESS · TEXT-STACK MUDO» y sus bloques `[HEADER]`… son sólo carteles
«…» (texto quemado, nadie habla) → prellenar le proponía `estilo "1"` + karaoke. Copia la forma de
test_vigilar_bajadas.py (chk + fallas + exit 1) y la regresión contra `_viejos/` de test_asistido_clips_mudos.py.
  1. H74: ad2 sin voz; ad1, ad3–ad6 con voz.
  2. Regresión: en TODOS los guiones en disco la respuesta nueva = la vieja, salvo H74 ad2.
  3. `calcular` para H74 ad2: `sin_voz`, `cartel_auto: false`, `_formato` slideshow y nada de estilo/karaoke.
"""
import copy
import importlib.util
import json
import re
import sys
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "guion"))

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


import prellenar_edicion as P  # noqa: E402

_sp = importlib.util.spec_from_file_location("prellenar_viejo", EDIC / "scripts" / "guion" / "_viejos" /
                                             "prellenar_edicion.antes-mudo-1211.py")
V = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(V)

G74 = EDIC / "guiones" / "H74" / "mentra-h74-jueves-6.md"
t74 = G74.read_text(encoding="utf-8")
sv = {n: P.es_sin_voz(t74, n) for n in range(1, 7)}
chk("H74: ad2 sin voz, el resto con voz", sv == {1: False, 2: True, 3: False, 4: False, 5: False, 6: False}, f"({sv})")

cambian, total = [], 0
for md in sorted((EDIC / "guiones").glob("*/*.md")):
    if re.search(r"bloques|placas|produccion", md.name):
        continue
    txt = md.read_text(encoding="utf-8", errors="replace")
    for n in sorted({int(x) for x in re.findall(r"^## (\d+) ·", txt, re.M)}):
        total += 1
        if P.es_sin_voz(txt, n) != V.es_sin_voz(txt, n):
            cambian.append(f"{md.parent.name}/{md.name} §{n}")
chk("regresión: sólo cambia H74 ad2", cambian == ["H74/mentra-h74-jueves-6.md §2"],
    f"({total} secciones · cambian: {cambian})")

tdir = Path.home() / "Downloads" / "H74"
ecfg = json.loads((tdir / "_edicion.json").read_text(encoding="utf-8")) if (tdir / "_edicion.json").exists() else {}
ecfg = copy.deepcopy(ecfg)
ecfg.pop("ad2", None)
try:
    agrega, _av = P.calcular("H74", tdir, ecfg, ["ad2"], True, {})
    a2 = {k: v for k, (v, _por) in agrega.get("ad2", {}).items()}
    chk("calcular H74 ad2: sin_voz · cartel_auto false · _formato slideshow",
        a2.get("sin_voz") is True and a2.get("cartel_auto") is False and "SLIDESHOW SIN VOZ" in str(a2.get("_formato")),
        f"({sorted(a2)})")
    chk("calcular H74 ad2: ni estilo ni karaoke", not ({"estilo", "karaoke", "karaoke_caja"} & set(a2)),
        f"(estilo {a2.get('estilo')} · karaoke {a2.get('karaoke')})")
except Exception as e:  # noqa: BLE001
    chk("calcular H74 ad2", False, f"({type(e).__name__}: {e})")

print("\nOK" if not fallas else f"\n{len(fallas)} FALLA(S): " + " · ".join(fallas))
sys.exit(1 if fallas else 0)
