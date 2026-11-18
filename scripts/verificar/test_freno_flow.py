# -*- coding: utf-8 -*-
"""test_freno_flow.py — el turno del portapapeles y el FRENO de Flow viven en el repo, no en un scratchpad (12-11).

Antes `portapapeles.py` era una copia en el scratchpad de cada sesión y `seguir_flow.py` (el botón SEGUIR de Leandro)
tenía que buscar el freno con un glob sobre TODOS los scratchpads. Ahora: `scripts/flow/portapapeles.py` deja
`_FRENO-FLOW.txt` al lado de `_SIGUE-FLOW.txt`, y `seguir_flow.py` lo levanta de ahí (y de los scratchpads viejos).
Copia la forma de test_aroll_escala.py (chk + fallas + exit 1).
"""
import contextlib
import io
import json
import sys
import tempfile
import time
from fnmatch import fnmatch
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "flow"))
import seguir_flow as S  # noqa: E402

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


try:
    import portapapeles as P  # noqa: E402
except ImportError as e:
    P = None
    chk("existe scripts/flow/portapapeles.py", False, f"({e})")

pats = S.FRENOS if isinstance(S.FRENOS, list) else [S.FRENOS]
if P:
    chk("el freno queda al lado de _SIGUE-FLOW.txt", P.FRENO.parent == S.SIGUE.parent, f"({P.FRENO})")
    chk("seguir_flow busca el freno del repo",
        any(fnmatch(str(P.FRENO).replace("\\", "/"), p.replace("\\", "/")) for p in pats), f"({pats})")
chk("seguir_flow sigue levantando frenos de scratchpads viejos", any("scratchpad" in p for p in pats))

with tempfile.TemporaryDirectory() as td:
    td = Path(td)
    if P:
        P.LOCK, P.FRENO = td / "_portapapeles.lock", td / "_FRENO-FLOW.txt"
        with contextlib.redirect_stdout(io.StringIO()):
            r = [P.tomar("p1"), P.soltar("p1"), P.tomar("p2")]
        chk("turno: p1 toma, suelta y p2 toma", r == [0, 0, 0])
        P.LOCK.write_text(json.dumps({"quien": "p1", "t": time.time() - P.VENCE - 5}), encoding="utf-8")
        t0 = time.time()
        with contextlib.redirect_stdout(io.StringIO()):
            r = P.tomar("p2")
        chk("turno vencido de la otra pestaña: se toma enseguida", r == 0 and time.time() - t0 < 3)
        with contextlib.redirect_stdout(io.StringIO()):
            P.frenar("p1", "actividad inusual (prueba)")
            r = P.tomar("p2")
        chk("con FRENO puesto, tomar sale con 2 (no se pega)", r == 2)
    f = td / "_FRENO-FLOW.txt"
    f.write_text("prueba", encoding="utf-8")
    S.FRENOS = [str(f)]
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            S.main(True)
        chk("SEGUIR (--probar) encuentra el freno", "movería el FRENO «prueba»" in out.getvalue())
    except Exception as e:
        chk("SEGUIR (--probar) encuentra el freno", False, f"({type(e).__name__}: {e})")

print("\n" + ("OK" if not fallas else f"{len(fallas)} FALLA(S): " + " · ".join(fallas)))
sys.exit(1 if fallas else 0)
