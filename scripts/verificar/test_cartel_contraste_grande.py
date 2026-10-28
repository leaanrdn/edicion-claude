# -*- coding: utf-8 -*-
"""test_cartel_contraste_grande.py — 28-10 (regla PERMANENTE de Leandro, H66 caja verde #43A047 con letra blanca = 3,3:1):
`cartel_contraste` usa 3:1 para el CARTEL de letra grande (mayúscula ≥ 50 px) y 4,5 para todo lo demás (eventual, chico, sin
tamaño medible, estilo renglon, sidecar sin cartel en _edicion.json). La fila «!!» no cambia de formato (rojos_entrega.json la
compara textual). Sin videos: se simulan los cuadros y la medida.
Uso: python scripts/verificar/test_cartel_contraste_grande.py   (exit 0 = pasa)"""
import contextlib
import io
import json
import os
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
import cartel_contraste as K  # noqa: E402

fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


T = Path(tempfile.mkdtemp(prefix="test_contraste_grande_"))
E = T / "ad1" / "edit"
E.mkdir(parents=True)
(E / "final_txt_1.json").write_text(json.dumps({"cap_px": 62.0, "fs": 88}), encoding="utf-8")
(E / "final_txt_2.json").write_text(json.dumps({"cap_px": 38.0, "fs": 54}), encoding="utf-8")


def it(nom, opts, estilo="verde", fs=None):
    return {"nombre": nom, "texto": nom, "estilo": estilo, "opts": opts, "fs": fs,
            "fases": [{"texto": nom, "t0": 1.0, "t1": 2.0}]}


# (1) el mínimo de cada texto
chk("decisión leída: 3:1 desde mayúscula 50 px", (K.MINIMO_GRANDE, K.CAP_GRANDE) == (3.0, 50.0), str((K.MINIMO_GRANDE, K.CAP_GRANDE)))
u = K.umbral(E, it("final_txt_1", "--estilo verde --desde 0 --hasta 3"), False)
chk("cartel con cap_px 62 (sidecar) → 3:1", u[0] == 3.0 and "grande" in u[1] and "62" in u[1], str(u))
u = K.umbral(E, it("final_txt_2", "--estilo verde --desde 0 --hasta 3"), False)
chk("cartel con cap_px 38 → 4,5 (chico)", u[0] == 4.5 and "chico" in u[1], str(u))
u = K.umbral(E, it("final_txt_1", "--estilo sombra --desde 22.3 --hasta 23.4"), True)
chk("EVENTUAL grande → 4,5 (la regla no le da 3:1)", u[0] == 4.5 and "eventual" in u[1], str(u))
u = K.umbral(E, it("final_txt_1", ""), False)
chk("sidecar sin cartel en _edicion.json → 4,5", u[0] == 4.5, str(u))
u = K.umbral(E, it("config[0]", "--estilo renglon --desde 0 --hasta 3", estilo="renglon"), False)
chk("estilo renglon sin cap_px → 4,5 (tamaño sin medir)", u[0] == 4.5 and "sin medir" in u[1], str(u))
u = K.umbral(E, it("config[1]", "--estilo negra --desde 0 --hasta 3", estilo="negra"), False)
chk("sin sidecar ni fs → 4,5 (tamaño sin medir)", u[0] == 4.5 and "sin medir" in u[1], str(u))
if (EDIC / "fonts").is_dir():
    u = K.umbral(E, it("config[2]", "--estilo negra --desde 0 --hasta 3 --fs 110", estilo="negra"), False)
    chk("sin sidecar, --fs 110 × alto de la H de la fuente → 3:1", u[0] == 3.0 and "fs 110" in u[1], str(u))
    u = K.umbral(E, it("config[3]", "--estilo negra --desde 0 --hasta 3", estilo="negra", fs=40), False)
    chk("sin sidecar, fs 40 → 4,5 (chico)", u[0] == 4.5 and "chico" in u[1], str(u))
u = K.umbral(E, it("final_txt_1", "--estilo verde --desde 0 --hasta 3"), False, minimo=5.0)
chk("--minimo 5 a mano: el grande sigue en 3", u[0] == 3.0, str(u))
u = K.umbral(E, it("final_txt_1", "--estilo verde --desde 0 --hasta 3"), False, minimo=2.5)
chk("--minimo 2.5 a mano: el grande nunca por ENCIMA del mínimo pedido", u[0] == 2.5, str(u))

# (2) medir_pieza con una medida simulada de 3,3:1 (blanco sobre caja verde)
(E / "final.mp4").write_bytes(b"x")
(E / "final_txt.mp4").write_bytes(b"x")
ahora = time.time()
os.utime(E / "final.mp4", (ahora - 10, ahora - 10))
items = [it("final_txt_1", "--estilo verde --desde 0 --hasta 3"),
         it("final_txt_2", "--estilo verde --desde 4 --hasta 6 --cartel"),
         it("final_txt_1", "--estilo sombra --desde 22.3 --hasta 23.4", estilo="sombra")]
items[2]["nombre"] = "final_txt_1"
o_items, o_cfg, o_cuadro, o_medir, o_rgb = K.CC.armar_items, K.CC._config, K.CC._cuadro, K.medir, K._cuadro_rgb
K.CC.armar_items = lambda tdir, pieza: (items, [])
K.CC._config = lambda tdir, pieza: [1]
K.CC._cuadro = lambda ruta, t: np.zeros((K.CC.H, K.CC.W), np.uint8)
K._cuadro_rgb = lambda ruta, t: None
K.medir = lambda *a, **k: (3.3, 255.0, 92.0, "caja")
r = K.medir_pieza(T, "ad1")
rojos = [x["rojo"] for x in r["textos"]]
chk("3,3:1: cartel grande VERDE · cartel chico ROJO · eventual ROJO", rojos == [False, True, True], str(rojos))
chk("el JSON trae el mínimo de cada texto", [x["minimo"] for x in r["textos"]] == [3.0, 4.5, 4.5],
    str([x.get("minimo") for x in r["textos"]]))
chk("fila «!!» con el formato de siempre (rojos_entrega.json)",
    r["textos"][1]["filas"][0] == "!!   1.15s    3.3:1  (caja: núcleo 255 · anillo 92)", repr(r["textos"][1]["filas"][0]))

argv, sys.argv = sys.argv, ["cartel_contraste.py", str(T), "ad1"]
out = io.StringIO()
with contextlib.redirect_stdout(out):
    rc = K.main()
sys.argv = argv
txt = out.getvalue()
chk("el encabezado dice el mínimo usado y por qué", "mínimo 3:1 (cartel grande: mayúscula 62 px" in txt
    and "mínimo 4.5:1 (cartel chico" in txt and "mínimo 4.5:1 (texto eventual)" in txt, txt)
chk("rc 1 (hay rojos de verdad)", rc == 1)
K.CC.armar_items, K.CC._config, K.CC._cuadro, K.medir, K._cuadro_rgb = o_items, o_cfg, o_cuadro, o_medir, o_rgb

for p in sorted(T.rglob("*"), reverse=True):
    p.unlink() if p.is_file() else p.rmdir()
T.rmdir()
print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
