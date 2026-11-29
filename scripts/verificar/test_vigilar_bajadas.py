# -*- coding: utf-8 -*-
"""test_vigilar_bajadas.py — UN vigilar_bajadas.py para todas las tandas, con lo esperado sacado del DOC (12-11).

Hasta H29 cada tanda tenía su copia en el scratchpad con la tabla de bloques/b-roll escrita a mano (guardadas en
`scripts/flow/_viejos/vigilar_bajadas_h73.py`, `_h29.py`). Copia la forma de test_cupos_flow.py (chk + fallas + exit 1).
  1. PARIDAD: la tabla que sale del doc = la tabla a mano de cada copia vieja; la única diferencia permitida es H73
     ad4 B4 (el doc lo pide, se generó y se bajó: la tabla a mano lo había olvidado = el bug que esto saca).
  2. `--estado` sobre las bajadas REALES de H29/H73 imprime lo mismo que la copia vieja (salvo esa línea de H73 ad4).
  3. reglas: ×1 (pizarra) pide sólo `-1` · busca en cualquier `bajadas-*` · avisa una vez y lo guarda en `<T>/_flow/`.
"""
import contextlib
import io
import re
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
VIEJOS = EDIC / "scripts" / "flow" / "_viejos"
DL = Path.home() / "Downloads"
sys.path.insert(0, str(EDIC / "scripts" / "flow"))

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


try:
    import vigilar_bajadas as V  # noqa: E402
except ImportError as e:
    chk("existe scripts/flow/vigilar_bajadas.py", False, f"({e})")
    print(f"\n{len(fallas)} FALLA(S): " + " · ".join(fallas))
    sys.exit(1)


def tabla_vieja(T):
    src = (VIEJOS / f"vigilar_bajadas_{T.lower()}.py").read_text(encoding="utf-8")
    ns = {"range": range, "list": list}
    bloq = eval(re.search(r"^BLOQ = (.+?)(?:\s+#.*)?$", src, re.M).group(1), ns)
    broll = eval(re.search(r"^BROLL = (.+?)(?:\s+#.*)?$", src, re.M).group(1), ns)
    return bloq, broll


DOCS = {"H73": [DL / "H73-LEAN" / "_flow" / "h73.md"], "H29": [DL / "H29" / "_flow" / "h29.md"]}
PERMITIDO = {("H73", 4)}   # ad4 B4: lo pide el doc y está bajado; la tabla a mano lo olvidó

for T, docs in DOCS.items():
    if not all(d.exists() for d in docs):
        chk(f"{T}: paridad", False, f"(falta {docs})")
        continue
    bloq, broll = tabla_vieja(T)
    esp = V.esperado(T, docs)
    dist = []
    for n in sorted(set(bloq) | set(esp)):
        a_n = len(esp.get(n, {}).get("aroll", {}))
        b_n = esp.get(n, {}).get("broll", [])
        if a_n != bloq.get(n) or (sorted(b_n) != sorted(broll.get(n, [])) and (T, n) not in PERMITIDO):
            dist.append(f"ad{n}")
    extra = sorted(set(esp.get(4, {}).get("broll", [])) - set(broll.get(4, []))) if T == "H73" else []
    chk(f"{T}: tabla del doc = tabla a mano", not dist and (T != "H73" or extra == [4]),
        f"({len(esp)} piezas · distintas: {', '.join(dist) or 'ninguna'}" + (f" · H73 ad4 suma B{extra}" if extra else "") + ")")

    viejo = subprocess.run([sys.executable, "-P", str(VIEJOS / f"vigilar_bajadas_{T.lower()}.py"), "--estado"],
                           capture_output=True, text=True, encoding="utf-8").stdout.splitlines()
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        V.main([T, *sum((["--doc", str(d)] for d in docs), []), "--estado", "--copias-10-11"])   # tandas de antes del 29-11
    nuevo = out.getvalue().splitlines()
    sacar = (lambda ls: [x for x in ls if not x.startswith("ad4:")]) if T == "H73" else (lambda ls: ls)
    chk(f"{T}: --estado sobre las bajadas reales = la copia vieja", bool(viejo) and sacar(viejo) == sacar(nuevo),
        f"({len(nuevo)} líneas · viejo {viejo[:1]} · nuevo {nuevo[:1]})")

# 3. reglas, sobre una tanda falsa
H74 = DL / "MENTRA-H74-PRODUCCION.md"
esp = V.esperado("H74", [H74], {"ad1"}, lite=V.COPIAS_10_11)   # H74 = tanda de antes del 29-11
chk("H74: ×1 en ad1 (pizarra), ×2 en el resto",
    set(esp[1]["aroll"].values()) == {1} and all(set(p["aroll"].values()) <= {2} for n, p in esp.items() if n != 1),
    f"({ {n: (len(p['aroll']), len(p['broll'])) for n, p in esp.items()} })")
chk("H74 c2: los clips mudos cuentan como b-roll (B1-B3)",
    esp[2] == {"aroll": {}, "broll": [1, 2, 3], "broll_copias": 1, "fija": []}, f"({esp[2]})")
# 29-11: estándar nuevo (sin --copias-10-11) = Lite a-roll ×3 · b-roll ×2 · el que cobra (x1) ×1
e29 = V.esperado("H74", [H74], {"ad1"})
chk("29-11: Lite a-roll ×3 · b-roll ×2 · cobra ×1",
    set(e29[1]["aroll"].values()) == {1} and all(set(p["aroll"].values()) <= {3} for n, p in e29.items() if n != 1)
    and all(p["broll_copias"] == 2 for p in e29.values()), f"({ {n: p['broll_copias'] for n, p in e29.items()} })")

# 13-11 (H76): b-roll IMAGEN FIJA («Veo: — IMAGEN fija, no se anima») = imagen que se baja como `ad<N>-B<K>.jpg`
H76 = DL / "MENTRA-H76-PRODUCCION.md"
e76 = V.esperado("H76", [H76]) if H76.exists() else {}
chk("H76 c2: B3/B4/B5/B15 son fijas (no b-roll video)", e76.get(2, {}).get("fija") == [3, 4, 5, 15]
    and not {3, 4, 5, 15} & set(e76.get(2, {}).get("broll", [])) and len(e76.get(2, {}).get("broll", [])) == 11,
    f"({ {n: p for n, p in e76.items()} if e76 else 'sin doc'})")

with tempfile.TemporaryDirectory() as td:
    fl = Path(td) / "_flow"
    (fl / "bajadas-1311" / "broll").mkdir(parents=True)
    pf = {"aroll": {}, "broll": [1], "fija": [3]}
    (fl / "bajadas-1311" / "broll" / "ad2-B1.mp4").write_bytes(b"x")
    chk("fija: falta B3 hasta que baja ad2-B3.jpg", V.faltan(fl, 2, pf) == ["B3"], f"({V.faltan(fl, 2, pf)})")
    (fl / "bajadas-1311" / "broll" / "ad2-B3.jpg").write_bytes(b"x")
    chk("fija: con ad2-B3.jpg la pieza queda completa", V.faltan(fl, 2, pf) == [], f"({V.faltan(fl, 2, pf)})")

with tempfile.TemporaryDirectory() as td:
    fl = Path(td) / "_flow"
    p = {"aroll": {1: 2}, "broll": [1]}
    (fl / "bajadas-1211" / "aroll").mkdir(parents=True)
    (fl / "bajadas-1311" / "broll").mkdir(parents=True)
    (fl / "bajadas-1211" / "aroll" / "ad3-b1-1.mp4").write_bytes(b"x")
    chk("falta lo que no está", V.faltan(fl, 3, p) == ["b1-2", "B1"], f"({V.faltan(fl, 3, p)})")
    (fl / "bajadas-1311" / "aroll").mkdir()
    (fl / "bajadas-1311" / "aroll" / "ad3-b1-2.mp4").write_bytes(b"x")
    (fl / "bajadas-1311" / "broll" / "ad3-B1.mp4").write_bytes(b"x")
    chk("busca en cualquier bajadas-* (tanda de dos días)", V.faltan(fl, 3, p) == [])
    chk("×1: basta -1", V.faltan(fl, 3, {"aroll": {1: 1}, "broll": []}) == [])

chk("el estado vive en la tanda", V.carpeta_flow("H74") == DL / "H74" / "_flow")

print("\n" + ("OK" if not fallas else f"{len(fallas)} FALLA(S): " + " · ".join(fallas)))
sys.exit(1 if fallas else 0)
