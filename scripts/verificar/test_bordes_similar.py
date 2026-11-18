# -*- coding: utf-8 -*-
"""`bordes_broll` con un b-roll PARECIDO al a-roll (16-11, HERRAMIENTA B).

    python -P scripts/verificar/test_bordes_similar.py      (exit 0 = todo pasa)

⛔ POR QUÉ EXISTE. El gate NO declarable decía «a-roll asoma» cuando la MEDIANA de |entregable − base| (54×96 gris) era
≤ 14. Un b-roll del MISMO cuarto / la misma persona que el a-roll (H70-LEAN ad4: ginkgo con el fondo oscuro del a-roll;
H29 ad5: la misma mujer en su cuarto) queda en 3-12 aunque esté bien pegado → «B-ROLL AUSENTE 0 %», «A-ROLL ASOMA» y
«CORTE DESFASADO» falsos (IMPREVISTOS 10-11 H70-LEAN ad4 y 11-11 H29 ad5; 25 % de rojo tras re-chequeo el 16-11).
La regla nueva vive en UNA función (`bordes_broll.aroll_asoma`) que usan los 3 chequeos de adentro del tramo: el cuadro
muestra a-roll si, además de la mediana baja, se parece MÁS a la base que a su propio b-roll (el cuadro del tramo más
«b-roll» a 2-10 cuadros). Una fuga de verdad (a-roll + subtítulo dentro del tramo) tiene que seguir en rojo.

Fixture: `fixtures_bordes_similar/` = cuadros REALES copiados de los dos entregables (no se tocó ninguna entrega).
Copié la forma de `scripts/verificar/test_fx_cuts_comas.py:14-36` (sys.path + `chequeo`) y la de
`test_cabeza_ruido.py` (fixture real + controles que no deben cambiar).
"""
import contextlib
import io
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
sys.path.insert(0, str(AQUI))
FIX = AQUI / "fixtures_bordes_similar"

import bordes_broll as BB  # noqa: E402

ok = True


def chequeo(bien, nom, detalle):
    global ok
    ok &= bool(bien)
    print(f"  {'✅' if bien else '⛔'} {nom}\n       {detalle}")


Z = np.load(FIX / "bordes_similar.npz")
META = json.loads((FIX / "bordes_similar.json").read_text(encoding="utf-8"))
TMP = Path(tempfile.mkdtemp())
(TMP / "ad1" / "edit").mkdir(parents=True)
VID, BASE = TMP / "entregable.mp4", TMP / "base.mp4"
VID.write_bytes(b""); BASE.write_bytes(b"")


def correr(V, B, fa, fb, corte=None):
    """revisar() real con la lectura de video, los tramos, las luces y los cortes del a-roll servidos por el test."""
    BB.leer = lambda p: (V if Path(p).name == VID.name else B).astype(np.int16)
    BB.tramos = lambda e: ([(fa / BB.FPS, fb / BB.FPS, "full")], 1056)
    BB.luces_fx = lambda proy, ad, e: ([], 0)
    tc = None if corte is None else corte / BB.FPS
    BB.CA.cortes = lambda e: [] if tc is None else [tc]
    BB.CA.palabras = lambda e: []
    BB.CA.fps_de = lambda e: BB.FPS
    BB.CA.toca_otro_broll = lambda *a, **k: False
    BB.CA.evaluar = lambda t, tipo, *a: (None if tc is None or abs(t - tc) > 0.25 else
                                         {"ok": True, "corte": tc, "lo": tc - 0.1, "hi": tc + 0.1, "motivo": ""})
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        n = BB.revisar(TMP, "ad1", VID, BASE)
    lineas = [x.strip() for x in out.getvalue().splitlines() if "!!" in x]
    return n, lineas


def fuga(V, B, cuadros):
    """a-roll de verdad dentro del tramo: la base + un subtítulo blanco (2 renglones, ~15 % del cuadro) + ruido de códec."""
    V = V.astype(np.int16).copy()
    rng = np.random.default_rng(7)
    for f in cuadros:
        x = B[f].astype(np.int16) + rng.integers(-2, 3, B[f].shape)
        x[58:72, 6:48] = 235
        V[f] = np.clip(x, 0, 255)
    return V


print("=== 1. b-roll PARECIDO, bien pegado (cuadros reales) → verde\n")
for c, nom in (("h70_ad4_t5", "H70-LEAN ad4 tramo 20,700-22,367 (ginkgo, fondo oscuro)"),
               ("h29_ad5_t8", "H29 ad5 tramo 26,733-28,900 (la misma mujer, corte del a-roll en 28,867)")):
    V, B = Z[f"{c}_V"], Z[f"{c}_B"]
    fa, fb = META[c]["tramo_en_ventana"]
    n, lin = correr(V, B, fa, fb, META[c].get("corte_en_ventana"))
    chequeo(n == 0, nom, f"{n} rojo(s)" + ("".join(f"\n         {x}" for x in lin[:4]) if lin else " — verde"))

print("\n=== 2. controles: una fuga REAL sigue en rojo\n")
c = "h70_ad4_t5"
V, B = Z[f"{c}_V"], Z[f"{c}_B"]
fa, fb = META[c]["tramo_en_ventana"]
n, lin = correr(fuga(V, B, (fa, fa + 1)), B, fa, fb)
asoma = sorted({round(float(x.split("t=")[1].split("s")[0]) * BB.FPS) for x in lin if "ASOMA" in x})
chequeo(asoma == [fa, fa + 1], "2 cuadros de a-roll (con sub) en la ENTRADA del b-roll parecido → «A-ROLL ASOMA» en esos 2",
        f"ASOMA en cuadros {asoma} (esperado {[fa, fa + 1]})")
n, lin = correr(fuga(V, B, (fb - 2, fb - 1)), B, fa, fb)
asoma = sorted({round(float(x.split("t=")[1].split("s")[0]) * BB.FPS) for x in lin if "ASOMA" in x})
chequeo(asoma == [fb - 2, fb - 1], "2 cuadros de a-roll en la SALIDA → «A-ROLL ASOMA» en esos 2",
        f"ASOMA en cuadros {asoma} (esperado {[fb - 2, fb - 1]})")
n, lin = correr(fuga(V, B, range(fa, fb)), B, fa, fb)
chequeo(any("AUSENTE" in x for x in lin), "b-roll que FALTA en todo el tramo (a-roll + sub) → «B-ROLL AUSENTE»",
        next((x for x in lin if "AUSENTE" in x), f"sin AUSENTE: {lin[:2]}"))
c = "h29_ad5_t8"
V, B = Z[f"{c}_V"], Z[f"{c}_B"]
fa, fb = META[c]["tramo_en_ventana"]
fc = META[c]["corte_en_ventana"]
n, lin = correr(fuga(V, B, (fc - 3, fc - 2)), B, fa, fb, fc)
des = sorted({int(x.split("en el cuadro ")[1].split()[0]) for x in lin if "CORTE DESFASADO: a-roll asoma" in x})
chequeo(des == [fc - 3, fc - 2], "a-roll 2 cuadros junto al CORTE del a-roll, dentro del tramo → «CORTE DESFASADO»",
        f"cuadros {des} (esperado {[fc - 3, fc - 2]})")

print("\n" + ("✅ PASA" if ok else "⛔ FALLA"))
sys.exit(0 if ok else 1)
