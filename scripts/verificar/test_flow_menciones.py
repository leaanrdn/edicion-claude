# -*- coding: utf-8 -*-
"""test_flow_menciones.py — Cola Flow pone cada imagen de referencia con «@nombre» en la caja del prompt, NUNCA con el «+» (26-11).

Leandro 26-11 ~21:0x: «no debes de apretar en el signo + de la caja del prompt. debes poner @[nombre de la imagen de referencia
que está subida o generada] … lo guardas bien en el sistema para que nunca se te olvide y reemplazas como lo hacías antes.»
Además (CHIARA V4, 26-11): Flow PINTÓ los nombres de las imágenes como texto en el fondo («CH4 CAFE VIDRIERA» en el vidrio,
«CH4 CAFE BARRA2» en un delantal) porque el prompt los citaba entre comillas «…».

Medido en Flow real (26-11, Claude in Chrome, sin generar): «@» tipeado en la caja abre el selector «Buscar activos» con el foco
en la búsqueda; la búsqueda filtra por nombre; un clic en la opción inserta `span.mention-chip[data-mention-id]
[data-reference-type=media]` con el nombre + un espacio, y agrega el ingrediente (`flow-image-ingredient-chip`); la 2.ª mención
de la misma imagen reusa el mismo data-mention-id y NO duplica el ingrediente; Escape cierra y Flow borra el «@».

La decisión de DÓNDE va cada mención vive en UNA función pura, `CF.mencionesDelPrompt` (comun.js), probada acá con node
(forma: test_aroll_ingredientes.py) + chequeos de texto del consumidor (content.js: el «+» ya no es el camino de los
ingredientes en «Ingredientes» ni en «Imagen»; queda sólo de RESPALDO con renglón 🔴).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

SCR = Path(__file__).resolve().parents[1]
EXT = SCR / "flow" / "extension-v2"
COMUN = EXT / "comun.js"
CONTENT = EXT / "content.js"
fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


JS = r"""
const CF = require(process.argv[1]);
const f = (p, n, o) => (typeof CF.mencionesDelPrompt === 'function' ? CF.mencionesDelPrompt(p, n, o) : 'NO_EXISTE');
const out = {};
// el caso REAL de CHIARA ch4-B7 (recortado): «…» de un ingrediente → mención en su lugar; el diálogo «…» queda como texto;
// «CH4 CAFE CONTRA» citado y NO adjunto → queda texto y se avisa
const B7 = ['CH MADRE CHIARA.jpg', 'CH4 HOJA RAUL', 'CH4 CAFE VIDRIERA2', 'CH4 CAFE BARRA2'];
out.b7 = f('una barra con azulejos («CH4 CAFE BARRA2»); la vidriera («CH4 CAFE VIDRIERA2»); la puerta («CH4 CAFE CONTRA»). '
  + 'SHOT 1 [fondo: «CH4 CAFE VIDRIERA2»]. DICE Chiara: «Un cortado, Raúl.»', B7, { otros: ['CH4 CAFE CONTRA', 'CH4 COCINA'] });
// @[nombre] explícito, con y sin «.jpg» (el nombre de Flow es el de la lista)
out.arroba = f('Chiara (@[CH MADRE CHIARA]) sirve a Raúl (@[CH4 HOJA RAUL]).', ['CH MADRE CHIARA.jpg', 'CH4 HOJA RAUL']);
// @[nombre] que no está en la lista: igual va como mención (lo pidió el prompt)
out.extra = f('fondo @[CH4 COCINA] y nada más', ['CH4 HOJA RAUL']);
// sin ninguna cita: todas al principio, en su orden
out.sin_citas = f('Plano medio de Chiara sonriendo.', ['CH MADRE CHIARA.jpg', 'productoMentra.png']);
// sin imágenes: el prompt tal cual (un solo texto)
out.vacio = f('Plano medio.', []);
// nombre repetido en la lista: una sola vez
out.dup = f('x', ['A.png', 'A', 'B']);
console.log(JSON.stringify(out));
"""

p = subprocess.run(["node", "-e", JS, str(COMUN)], capture_output=True, text=True, encoding="utf-8")
try:
    r = json.loads(p.stdout.strip().splitlines()[-1])
except Exception:
    r = {}
    chk("node corre comun.js", False, (p.stderr or p.stdout)[-300:])


def segs(x):
    return (x or {}).get("segs") if isinstance(x, dict) else None


def menciones(x):
    return [s["m"] for s in (segs(x) or []) if "m" in s]


def texto(x):
    return "".join(s.get("t", "") for s in (segs(x) or []))


b7 = r.get("b7")
chk("CF.mencionesDelPrompt existe", isinstance(b7, dict), repr(b7)[:120])
# las que el prompt no cita van AL PRINCIPIO, en su orden; las citadas, en su lugar (cada vez que aparecen)
chk("b7 · menciones en orden (sin citar al principio, citadas en su lugar)",
    menciones(b7) == ["CH MADRE CHIARA.jpg", "CH4 HOJA RAUL", "CH4 CAFE BARRA2", "CH4 CAFE VIDRIERA2", "CH4 CAFE VIDRIERA2"],
    repr(menciones(b7)))
chk("b7 · ningún nombre de ingrediente queda como TEXTO (Flow lo pinta)",
    not any(n in texto(b7) for n in ("CH4 CAFE BARRA2", "CH4 CAFE VIDRIERA2", "CH4 HOJA RAUL", "CH MADRE CHIARA")), texto(b7)[:200])
chk("b7 · sin las comillas «» que rodeaban la mención", "«»" not in texto(b7) and "[fondo: «" not in texto(b7), texto(b7)[:200])
chk("b7 · el diálogo «Un cortado, Raúl.» queda tal cual", "«Un cortado, Raúl.»" in texto(b7), texto(b7)[-60:])
chk("b7 · «CH4 CAFE CONTRA» (no es ingrediente) queda texto y se AVISA", "«CH4 CAFE CONTRA»" in texto(b7)
    and isinstance(b7, dict) and b7.get("citasSueltas") == ["CH4 CAFE CONTRA"], repr(b7.get("citasSueltas") if isinstance(b7, dict) else b7))
chk("b7 · el texto que sigue a una mención no arranca con espacio (Flow ya pone uno)",
    all(not segs(b7)[i + 1].get("t", "x").startswith(" ") for i, s in enumerate(segs(b7) or []) if "m" in s and i + 1 < len(segs(b7))),
    repr(segs(b7))[:300])
ar = r.get("arroba")
chk("@[nombre] · usa el nombre de la lista (con «.jpg»)", menciones(ar) == ["CH MADRE CHIARA.jpg", "CH4 HOJA RAUL"], repr(menciones(ar)))
chk("@[nombre] · sin «@[» ni «]» en el texto", "@[" not in texto(ar) and "]" not in texto(ar), texto(ar))
chk("@[nombre] fuera de la lista · igual es mención (la de la lista sin citar, al principio)",
    menciones(r.get("extra")) == ["CH4 HOJA RAUL", "CH4 COCINA"], repr(menciones(r.get("extra"))))
chk("sin citas · todas al principio", menciones(r.get("sin_citas")) == ["CH MADRE CHIARA.jpg", "productoMentra.png"]
    and texto(r.get("sin_citas")) == "Plano medio de Chiara sonriendo.", repr(segs(r.get("sin_citas"))))
chk("sin imágenes · el prompt tal cual", segs(r.get("vacio")) == [{"t": "Plano medio."}], repr(segs(r.get("vacio"))))
chk("nombre repetido (A.png / A) · una sola vez", menciones(r.get("dup")) == ["A.png", "B"], repr(menciones(r.get("dup"))))

# el consumidor: content.js arma los ingredientes por MENCIÓN; el «+» (porLista / ponerImagen) sólo como RESPALDO con 🔴
src = CONTENT.read_text(encoding="utf-8")
chk("content.js · escribirPromptConMenciones existe", "async function escribirPromptConMenciones" in src)
chk("content.js · usa CF.mencionesDelPrompt", "CF.mencionesDelPrompt(" in src)
env_v = src[src.find("async function enviarVideo"):src.find("// las tarjetas de un envío terminado")]
env_i = src[src.find("async function enviarImagen"):src.find("async function enviarImagen") + 2500]
chk("enviarVideo · Ingredientes por mención (no ponerAdjuntos + escribirPrompt)",
    "escribirPromptConMenciones(" in env_v and "ponerAdjuntos(item, modo)" not in env_v, "")
chk("enviarImagen · por mención (no ponerAdjuntos + escribirPrompt)",
    "escribirPromptConMenciones(" in env_i and "ponerAdjuntos(item, 'Imagen')" not in env_i, "")
chk("el respaldo del camino viejo se anuncia con 🔴", re.search(r"log\('🔴 RESPALDO", src) is not None)
man = json.loads((EXT / "manifest.json").read_text(encoding="utf-8"))
chk("manifest · versión subida (> 0.7.2.38)", tuple(map(int, man["version"].split("."))) > (0, 7, 2, 38), man["version"])

print("\n" + ("TODO VERDE" if not fallas else f"{len(fallas)} FALLA(S): " + " · ".join(fallas)))
sys.exit(1 if fallas else 0)
