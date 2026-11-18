# -*- coding: utf-8 -*-
"""test_ver_candidatas.py — Claude puede VER las candidatas de un ítem que espera elección (13-11, H76 c1-B12/B16/B17).

Flow real 13-11 22:5x: las imágenes de c1-broll-B12/B16/B17 quedaron abajo en la grilla (la más nueva va primero) y la
`captura` sólo ve la pantalla. Además las insignias de las 3 decían «broll·1-3» (CF.etiqueta cortaba «c1-broll-B12» en «broll»):
no se sabía de cuál era cada fila. Ahora:
  · CF.etiqueta de un ítem de la cola del doc (cola.py: pieza + etiqueta) = «c1B12» (distinta entre ítems y entre piezas)
  · `puente_flow.py ver <id>` → la extensión CENTRA las candidatas de ese ítem (sin clic) y después `captura` las ve.
Forma: test_quitar_ingrediente_fotograma.py (node con comun.js de verdad) + contrato del puente y la extensión.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

FLOW = Path(__file__).resolve().parents[1] / "flow"
EXT = FLOW / "extension-v2"
fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


JS = r"""
const CF = require(process.argv[1]);
const casos = [
  { id: 'c1-broll-B12', pieza: 'c1', etiqueta: 'B12' }, { id: 'c1-broll-B16', pieza: 'c1', etiqueta: 'B16' },
  { id: 'c2-broll-B12', pieza: 'c2', etiqueta: 'B12' }, { id: 'c1-aroll-b1', pieza: 'c1', etiqueta: 'b1' },
  { id: 'c1-broll-B7' }, { id: 'bf-01-mujer-cocina' }, { id: 'c6-IMG-Cocina' }, { id: 'c9-P01-OREJA' }];
console.log(JSON.stringify(casos.map((c) => CF.etiqueta(c))));
"""
p = subprocess.run(["node", "-e", JS, str(EXT / "comun.js")], capture_output=True, text=True, encoding="utf-8")
try:
    e = json.loads(p.stdout.strip().splitlines()[-1])
except Exception:
    print(p.stdout, p.stderr)
    sys.exit(1)
chk("c1-broll-B12 → «c1B12»", e[0] == "c1B12", repr(e[0]))
chk("c1-broll-B16 → «c1B16» (distinta de B12)", e[1] == "c1B16", repr(e[1]))
chk("c2-broll-B12 → «c2B12» (distinta entre piezas)", e[2] == "c2B12", repr(e[2]))
chk("c1-aroll-b1 → «c1b1»", e[3] == "c1b1", repr(e[3]))
chk("sin etiqueta, c1-broll-B7 → «c1B7» (sale del id)", e[4] == "c1B7", repr(e[4]))
chk("las de antes no cambian: bf-01 → «B01» · c6-IMG-Cocina → «IMG-Coci» · c9-P01-OREJA → «P01»",
    e[5:] == ["B01", "IMG-Coci", "P01"], repr(e[5:]))

# el puente: `ver <id>` existe y es una acción (no necesita foto: sólo mueve la vista, nada se manda a Flow)
h = subprocess.run([sys.executable, "-P", "-X", "utf8", str(FLOW / "puente_flow.py"), "ver", "--help"],
                   capture_output=True, text=True, encoding="utf-8")
chk("puente_flow.py ver --help", h.returncode == 0 and "item" in h.stdout, (h.stdout + h.stderr)[-160:])
src_p = (FLOW / "puente_flow.py").read_text(encoding="utf-8")
m = re.search(r"^ACCIONES = \{(.*?)\}", src_p, re.S | re.M)
chk("«ver» está en ACCIONES del puente", bool(m) and '"ver"' in m.group(1))
# la extensión: background lo lleva a la pestaña y content lo atiende (centra las candidatas guardadas, sin clic)
bg = (EXT / "background.js").read_text(encoding="utf-8")
ct = (EXT / "content.js").read_text(encoding="utf-8")
chk("background.js lleva «ver» a la pestaña", re.search(r"case 'elegir':\s*case 'ver':|case 'ver':", bg) is not None)
mv = re.search(r"case 'ver': \{(.*?)\n      \}", ct, re.S)
chk("content.js atiende «ver» centrando (centrar) sin clic", bool(mv) and "centrar(" in mv.group(1)
    and "clicReal(" not in mv.group(1) and "pulsar(" not in mv.group(1))

print("\n✓ todo pasa" if not fallas else f"\n✗ {len(fallas)} falla(s)")
sys.exit(1 if fallas else 0)
