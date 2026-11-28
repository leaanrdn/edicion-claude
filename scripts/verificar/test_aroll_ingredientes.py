# -*- coding: utf-8 -*-
"""test_aroll_ingredientes.py — el a-roll va SIEMPRE en Video · «Ingredientes», NUNCA en «Fotogramas»/«Iniciar» (15-11).

Leandro, 15-11 (prueba Magic Clean, en mayúsculas): «los a-roll SIEMPRE PERO SIEMPRE, con INGREDIENTS; NUNCA FOTOGRAMA
CON A-ROLL». Hasta 0.7.2.18 Cola Flow elegía «Fotogramas» para todo a-roll con `iniciar` (la cola del doc, cola.py --doc)
y el panel UGC dejaba elegir «Fotogramas»; el PROCEDIMIENTO, el brief común, brief_tanda_flow y asistido_flow decían
«Fotogramas» para el a-roll. La decisión vive en UNA función, `CF.modoVideo` (comun.js), probada acá con node (forma:
test_quitar_ingrediente_fotograma.py) + chequeos de texto de los consumidores.
Pizarra faceless (modelo «omni»): sigue en Fotogramas hasta que Leandro confirme (choque abierto 15-11, ver reporte).
"""
import json
import subprocess
import sys
from pathlib import Path

SCR = Path(__file__).resolve().parents[1]
FLOW = SCR / "flow"
EXT = FLOW / "extension-v2"
COMUN = EXT / "comun.js"
sys.path.insert(0, str(FLOW))
fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


JS = r"""
const CF = require(process.argv[1]);
const casos = {
  aroll_con_iniciar: { tipo: 'video_aroll', iniciar: 'H70c7 Roberto MADRE', modelo: 'lp' },
  aroll_sin_iniciar: { tipo: 'video_aroll', modelo: 'lp' },
  aroll_modo_fotogramas: { tipo: 'video_aroll', modo: 'Fotogramas', modelo: 'lp' },
  ugc_fotogramas: { tipo: 'video_aroll', origen: 'ugc', modo: 'Fotogramas' },
  broll: { tipo: 'video_broll', iniciar: 'H70c7 B3', modelo: 'lp' },
  pizarra_omni: { tipo: 'video_aroll', iniciar: 'H76c2 PIZARRA', modelo: 'omni' },
  omni_ingredientes: { tipo: 'video_aroll', modelo: 'omni', modo: 'Ingredientes', adjuntos: ['velia-paquete.png'] },
  // (27-11 LAUCA) b-roll que ANIMA una imagen ya elegida (la ❤ de Leandro): va como a-roll (depende_de/iniciar) pero en «Inicio»
  animar_imagen: { tipo: 'video_aroll', modelo: 'veo-lite', animar_imagen: true, iniciar: 'LAUCA P3 b10' },
};
const out = {};
for (const [k, it] of Object.entries(casos)) out[k] = typeof CF.modoVideo === 'function' ? CF.modoVideo(it) : 'NO_EXISTE';
// (23-11, FORMATOS-13) el ítem como queda TRAS cargarlo (CF.CAMPOS + CF.adjuntosDe, lo de cargarCola): la cola hecha a mano trae
// modo «Ingredientes» e `ingredientes` (sin `adjuntos`)
const crudo = { tipo: 'video_aroll', modelo: 'omni', modo: 'Ingredientes', dur: '11 s', iniciar: 'F13 p02 PRODUCTO', ingredientes: ['F13 p02 PRODUCTO.png', 'F13 p02 MADRE RAYOS X'], adjuntos: [] };
const cargado = Object.fromEntries(CF.CAMPOS.map((k) => [k, crudo[k] ?? null]));
if (typeof CF.adjuntosDe === 'function') cargado.adjuntos = CF.adjuntosDe(crudo);
out.cargado_modo = CF.modoVideo(cargado);
out.cargado_adjuntos = cargado.adjuntos;
out.adjuntos_gana = typeof CF.adjuntosDe === 'function' ? CF.adjuntosDe({ adjuntos: ['a.png'], ingredientes: ['b'] }) : null;
// (23-11, CHIARA ch-B1..B10) la madre por depende_de[0] (SIN iniciar) y además en `ingredientes`: enviarVideo ya la pone como «la
// imagen de la pieza»; como adjunto se buscaba OTRA vez y la lista ya no la ofrecía → «No encuentro «CH MADRE FAMILIA»… agregalo vos»
const ITS = [{ id: 'ch-IMG-FAMILIA', tipo: 'imagen', ren: 'CH MADRE FAMILIA' }, { id: 'ch-IMG-OTRA', tipo: 'imagen', ren: 'CH OTRA' }];
const sinPieza = (it) => typeof CF.adjuntosSinLaPieza === 'function' ? CF.adjuntosSinLaPieza(it, ITS) : 'NO_EXISTE';
out.chiara = sinPieza({ tipo: 'video_aroll', modelo: 'omni', modo: 'Ingredientes', depende_de: ['ch-IMG-FAMILIA'], iniciar: null, adjuntos: ['CH MADRE FAMILIA.png', 'productoMentra.png'] });
out.chiara_otra_dep = sinPieza({ tipo: 'video_aroll', depende_de: ['ch-IMG-FAMILIA', 'ch-IMG-OTRA'], adjuntos: ['CH OTRA'] });   // la 2.ª dependencia SÍ va
out.iniciar_nombre = sinPieza({ tipo: 'video_aroll', iniciar: 'H75c4 B5', depende_de: [], adjuntos: ['H75c4 B5', 'productoMentra.png'] });
out.imagen_derivada = sinPieza({ tipo: 'imagen', derivada_de: 'ch-IMG-FAMILIA', depende_de: ['ch-IMG-FAMILIA'], adjuntos: ['CH MADRE FAMILIA', 'x.png'] });
out.imagen_dep_adjunto = sinPieza({ tipo: 'imagen', derivada_de: null, depende_de: ['ch-IMG-FAMILIA'], adjuntos: ['CH MADRE FAMILIA'] });   // sin derivada: el adjunto ES la madre
out.broll_adj = sinPieza({ tipo: 'video_broll', depende_de: ['ch-IMG-FAMILIA'], adjuntos: ['CH MADRE FAMILIA'] });
// (23-11, CHIARA ch-IMG-CHIARA: «modelo_imagen»: «Nano Banana Pro» salió con 2.1) CF.CAMPOS tiraba `modelo_imagen` al cargar la cola
out.campos_modelo_imagen = CF.CAMPOS.includes('modelo_imagen');
out.animar_cargado = CF.modoVideo(Object.fromEntries(CF.CAMPOS.map((k) => [k, casos.animar_imagen[k] ?? null])));
console.log(JSON.stringify(out));
"""

p = subprocess.run(["node", "-e", JS, str(COMUN)], capture_output=True, text=True, encoding="utf-8")
try:
    r = json.loads(p.stdout.strip().splitlines()[-1])
except Exception:
    r = {}
    chk("node corre comun.js", False, (p.stderr or p.stdout)[-300:])
for k in ("aroll_con_iniciar", "aroll_sin_iniciar", "aroll_modo_fotogramas", "ugc_fotogramas"):
    chk(f"CF.modoVideo · {k} → Ingredientes", r.get(k) == "Ingredientes", repr(r.get(k)))
chk("CF.modoVideo · b-roll → Fotogramas", r.get("broll") == "Fotogramas", repr(r.get("broll")))
chk("CF.modoVideo · pizarra faceless (omni) → Fotogramas (pendiente de Leandro)", r.get("pizarra_omni") == "Fotogramas",
    repr(r.get("pizarra_omni")))
# 15-11 H77 VELIA (Leandro: «los vas a generar con OMNI INGREDIENTS estos videos ugc»): Omni con modo «Ingredientes» explícito
chk("CF.modoVideo · omni con modo Ingredientes (H77 VELIA) → Ingredientes", r.get("omni_ingredientes") == "Ingredientes",
    repr(r.get("omni_ingredientes")))
# 27-11 LAUCA (Leandro: «lo que yo le di me gusta, generalo en clip»): animar la imagen ❤ ya hecha → Fotogramas (también tras cargar)
chk("CF.modoVideo · animar_imagen → Fotogramas", r.get("animar_imagen") == "Fotogramas", repr(r.get("animar_imagen")))
chk("cargarCola · animar_imagen sobrevive a CF.CAMPOS", r.get("animar_cargado") == "Fotogramas", repr(r.get("animar_cargado")))

# 23-11 FORMATOS-13: CF.CAMPOS tiraba `modo` al cargar → todo Omni «Ingredientes» salía en Fotogramas con sólo su iniciar
chk("cargarCola · Omni con modo Ingredientes SIGUE en Ingredientes tras cargarlo (CF.CAMPOS lleva modo)",
    r.get("cargado_modo") == "Ingredientes", repr(r.get("cargado_modo")))
chk("cargarCola · `ingredientes` sin adjuntos → adjuntos = ingredientes menos el iniciar",
    r.get("cargado_adjuntos") == ["F13 p02 MADRE RAYOS X"], repr(r.get("cargado_adjuntos")))
chk("CF.adjuntosDe · si trae `adjuntos`, mandan esos", r.get("adjuntos_gana") == ["a.png"], repr(r.get("adjuntos_gana")))

# 23-11 CHIARA: la madre de depende_de[0] (sin iniciar) no se vuelve a buscar como adjunto
chk("CF.adjuntosSinLaPieza · Omni con la madre por depende_de[0] y en ingredientes → sin la madre (CHIARA ch-B1)",
    r.get("chiara") == ["productoMentra.png"], repr(r.get("chiara")))
chk("CF.adjuntosSinLaPieza · la 2.ª dependencia sí va como adjunto", r.get("chiara_otra_dep") == ["CH OTRA"], repr(r.get("chiara_otra_dep")))
chk("CF.adjuntosSinLaPieza · con iniciar por nombre (no es ren de la cola) → sin el iniciar", r.get("iniciar_nombre") == ["productoMentra.png"],
    repr(r.get("iniciar_nombre")))
chk("CF.adjuntosSinLaPieza · imagen derivada → sin la madre de derivada_de", r.get("imagen_derivada") == ["x.png"], repr(r.get("imagen_derivada")))
chk("CF.adjuntosSinLaPieza · imagen SIN derivada_de: el adjunto de depende_de va (es la única vía)", r.get("imagen_dep_adjunto") == ["CH MADRE FAMILIA"],
    repr(r.get("imagen_dep_adjunto")))
chk("CF.adjuntosSinLaPieza · b-roll: no toca", r.get("broll_adj") == ["CH MADRE FAMILIA"], repr(r.get("broll_adj")))
chk("CF.CAMPOS lleva `modelo_imagen` (CHIARA ch-IMG-CHIARA salió con el default)", r.get("campos_modelo_imagen") is True,
    repr(r.get("campos_modelo_imagen")))

content = (EXT / "content.js").read_text(encoding="utf-8")
chk("content.js · enviarVideo decide el modo con CF.modoVideo", "const modo = CF.modoVideo(item);" in content)
# 15-11 H77: el a-roll en Ingredientes con `adjuntos` de la cola pone ESOS (el paquete VELIA), no X.producto_nombre (productoMentra)
# (0.7.2.39, Leandro 26-11) los adjuntos ya no se PONEN con el «+» (ponerAdjuntos): entran como mención «@nombre»
# (refsAdjuntos → escribirPromptConMenciones). Lo de la mención: test_flow_menciones.py
chk("content.js · a-roll Ingredientes con adjuntos → refsAdjuntos (mención «@»)", "if (Array.isArray(item.adjuntos) && item.adjuntos.length) refs.push(...(await refsAdjuntos(item)));" in content
    and "await escribirPromptConMenciones(item.prompt_video, refs, modo)" in content)
chk("content.js · ya no hay «con Iniciar → Fotogramas»", "broll || item.iniciar ? 'Fotogramas'" not in content)
comun = COMUN.read_text(encoding="utf-8")
chk("comun.js · el panel UGC no deja elegir Fotogramas", "o.modo === 'Fotogramas' ? 'Fotogramas'" not in comun)
html = (EXT / "panel.html").read_text(encoding="utf-8")
chk("panel.html · sin opción «Fotogramas» en Modo", "<option>Fotogramas</option>" not in html)

import brief_tanda_flow as BT  # noqa: E402
tab = BT._tablas({3: {"img": [], "ini": {"b1": "H99c3 Ana MADRE", "b2": "H99c3 Ana MADRE"}, "broll": [], "aroll": [], "avisos": []}}, set())
chk("brief_tanda_flow · la tabla del a-roll es de INGREDIENTES", "Ingrediente" in tab and "Fotograma «Iniciar» de cada bloque a-roll" not in tab,
    tab.split("\n## ")[1][:80] if "\n## " in tab else tab[:80])
asis = (FLOW / "asistido_flow.py").read_text(encoding="utf-8")
chk("asistido_flow · el a-roll se anuncia en Ingredientes", "(a-roll: Veo 3.1 - Lite [Lower Priority], Fotogramas" not in asis
    and "Ingredientes" in asis)
proc = (FLOW / "PROCEDIMIENTO-FLOW-CHROME.md").read_text(encoding="utf-8")
chk("PROCEDIMIENTO §3 = a-roll en Ingredientes", "## 3 · Videos a-roll — SIEMPRE «Ingredientes»" in proc
    and "Chip de ajustes → **Video** → **Fotogramas**" not in proc)
brief = (FLOW / "BRIEF-FLOW-COMUN.md").read_text(encoding="utf-8")
chk("BRIEF-FLOW-COMUN · a-roll Ingredientes", "a-roll **Ingredientes** · b-roll **Fotogramas**" in brief)

print(f"\n{'OK' if not fallas else 'FALLAN ' + str(len(fallas))}")
sys.exit(1 if fallas else 0)
