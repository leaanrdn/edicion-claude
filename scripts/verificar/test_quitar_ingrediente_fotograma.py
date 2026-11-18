# -*- coding: utf-8 -*-
"""test_quitar_ingrediente_fotograma.py — el ingrediente que sobra en el fotograma de VIDEO se quita TOCÁNDOLO (13-11, H76).

Flow real 13-11 22:42: tras las imágenes de c1-broll-B18/B21 (madre + productoMentra.png), al pasar a «Vídeo» el producto quedó en
el fotograma final y `quitarChips` (content.js) cortó con «No encuentro la cruz para sacar el ingrediente» (2 seguidos → PAUSA):
ese fotograma no trae la cruz «cancel». Leandro 22:4x: «si apretás en el ingrediente que está, se quita. sólo debés apretar en él».
La elección de QUÉ tocar vive en comun.js (`CF.quitarDeChip`), probada acá con node y elementos falsos (sin DOM real).
Forma: test_reintento_sin_sonido.py.
"""
import json
import subprocess
import sys
from pathlib import Path

FLOW = Path(__file__).resolve().parents[1] / "flow"
COMUN = FLOW / "extension-v2" / "comun.js"
X = json.loads((FLOW / "extension-v2" / "selectores.json").read_text(encoding="utf-8"))
fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


JS = r"""
const CF = require(process.argv[1]);
const X = JSON.parse(process.argv[2]);
const el = (tag, texto, hijos = [], cls = '') => ({ tagName: tag, textContent: texto, nombre: tag + (cls ? '.' + cls : '') + ':' + texto,
  hijos, querySelectorAll: () => hijos, querySelector: () => hijos[0] || null });
const casos = {
  cruz_img: el('FLOW-IMAGE-INGREDIENT-CHIP', '', [el('IMG', '', [], 'cancel')]),
  cruz_icono: el('FLOW-IMAGE-INGREDIENT-CHIP', 'cancel', [el('MAT-ICON', 'cancel', [], 'hover-icon')]),
  fotograma_sin_cruz: el('FLOW-IMAGE-INGREDIENT-CHIP', '', []),
  fotograma_otro_icono: el('FLOW-IMAGE-INGREDIENT-CHIP', 'do_not_disturb_on', [el('MAT-ICON', 'do_not_disturb_on', [], 'hover-icon')]),
  add: el('FLOW-IMAGE-INGREDIENT-CHIP', 'add', [el('MAT-ICON', 'add', [], 'hover-icon')]),
};
const out = {};
for (const [k, ch] of Object.entries(casos)) {
  if (typeof CF.quitarDeChip !== 'function') { out[k] = 'NO_EXISTE'; continue; }
  const r = CF.quitarDeChip(ch, X);
  out[k] = r ? { como: r.como, el: r.el === ch ? 'CHIP' : r.el.nombre } : null;
}
const apagado = typeof CF.quitarDeChip === 'function' ? CF.quitarDeChip(casos.fotograma_sin_cruz, { ...X, chip_quitar_tocando: false }) : 'NO_EXISTE';
console.log(JSON.stringify({ out, apagado }));
"""

p = subprocess.run(["node", "-e", JS, str(COMUN), json.dumps(X)], capture_output=True, text=True, encoding="utf-8")
try:
    r = json.loads(p.stdout.strip().splitlines()[-1])
except Exception:
    print(p.stdout, p.stderr)
    sys.exit(1)
o = r["out"]
chk("cruz img[alt=cancel] → la cruz", isinstance(o["cruz_img"], dict) and o["cruz_img"]["como"] == "cruz", str(o["cruz_img"]))
chk("cruz mat-icon «cancel» → la cruz", isinstance(o["cruz_icono"], dict) and o["cruz_icono"]["como"] == "cruz", str(o["cruz_icono"]))
chk("fotograma SIN cruz → se toca el ingrediente", isinstance(o["fotograma_sin_cruz"], dict) and o["fotograma_sin_cruz"]["como"] == "tocar"
    and o["fotograma_sin_cruz"]["el"] == "CHIP", str(o["fotograma_sin_cruz"]))
chk("fotograma con otro ícono → se toca el ingrediente", isinstance(o["fotograma_otro_icono"], dict)
    and o["fotograma_otro_icono"]["como"] == "tocar", str(o["fotograma_otro_icono"]))
chk("un «add» NUNCA se toca", o["add"] is None, str(o["add"]))
chk("chip_quitar_tocando: false → no toca (vuelve el error de antes)", r["apagado"] is None, str(r["apagado"]))

print("\n✓ todo pasa" if not fallas else f"\n✗ {len(fallas)} falla(s)")
sys.exit(1 if fallas else 0)
