# -*- coding: utf-8 -*-
"""test_memoria_caja.py — la extensión RECUERDA cómo dejó la caja de prompt (13-11, Leandro 23:10).

Leandro 13-11 ~23:10: «que la extensión tenga conciencia de la configuración de la caja de prompt que hay y no tenga que estar
constantemente verificando. esto se puede ya que no cambia a menos que vos lo cambies» (y 03-11: «si ya lo selecciona
correctamente que no lo vuelva a chequear, es perdida de tiempo»). La decisión de abrir o no el panel de ajustes, qué cambiar y
cómo limpiar los ingredientes vive en comun.js (CF.cajaGrupo / cajaGrupos / cajaResumen / cajaContradice / cajaPlan), probada
acá con node, sin DOM. La lectura pasiva del botón cerrado («Vídeo · 720p · 8 s · ▯ · x1», Flow real 13-11 23:15) es la alarma.
El recorrido entero (aperturas por envío, F5, cambio a mano) es la maqueta: `node maqueta_flow_v2.js cola-v2-caja`.
Forma: test_quitar_ingrediente_fotograma.py.
"""
import json
import subprocess
import sys
from pathlib import Path

FLOW = Path(__file__).resolve().parents[1] / "flow"
COMUN = FLOW / "extension-v2" / "comun.js"
fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


JS = r"""
const CF = require(process.argv[1]);
const FN = ['cajaGrupo', 'cajaGrupos', 'cajaResumen', 'cajaContradice', 'cajaPlan'];
const falta = FN.filter((f) => typeof CF[f] !== 'function');
if (falta.length) { console.log(JSON.stringify({ falta })); process.exit(0); }
const LP = 'Veo 3.1 - Lite [Lower Priority]';
const ET = ['Vídeo', 'Fotogramas', '9:16', '8 s', 'x1'];
const MEM = { grupos: CF.cajaGrupos(ET), modelo: LP, chips: ['h1'], resumen: CF.cajaResumen('Vídeo · 720p · 8 s · crop_9_16 · x1') };
const Q = (o) => ({ etiquetas: ET, modelo: LP, chips: [], leido: MEM.resumen, ...(o || {}) });
const out = {
  resumen: {
    real: CF.cajaResumen('Vídeo · 720p · 8 s · ▯ · x1'),
    viejo: CF.cajaResumen('Video · 360p · 4 s crop_9_16 x1'),
    imagen: CF.cajaResumen('Imagen · crop_16_9 · x3'),
    icono: CF.cajaResumen('tune'),
    vacio: CF.cajaResumen(''),
  },
  grupos: CF.cajaGrupos(['Vídeo', 'Fotogramas', '9:16', '8 s', '720p', 'x2']),
  plan: {
    nula: CF.cajaPlan(null, Q()),
    nula_chips: CF.cajaPlan(null, Q({ chips: ['h1'] })),
    igual: CF.cajaPlan(MEM, Q()),
    x2: CF.cajaPlan(MEM, Q({ etiquetas: ['Vídeo', 'Fotogramas', '9:16', '8 s', 'x2'] })),
    modelo: CF.cajaPlan(MEM, Q({ modelo: 'Veo 3.1 - Fast' })),
    a_imagen: CF.cajaPlan(MEM, Q({ etiquetas: ['Imagen', '9:16', 'x3'], modelo: 'Nano Banana 2.1' })),
    dur_mano: CF.cajaPlan(MEM, Q({ leido: CF.cajaResumen('Vídeo · 720p · 6 s · crop_9_16 · x1') })),
    boton_mudo: CF.cajaPlan(MEM, Q({ leido: CF.cajaResumen('') })),
    ambos_mudos: CF.cajaPlan({ ...MEM, resumen: {} }, Q({ leido: CF.cajaResumen('') })),
    chips_mios: CF.cajaPlan(MEM, Q({ chips: ['h1'] })),
    chips_ajenos: CF.cajaPlan(MEM, Q({ chips: ['h1', 'h9'] })),
    chip_sin_huella: CF.cajaPlan({ ...MEM, chips: ['?'] }, Q({ chips: ['?'] })),
    mano_con_chips: CF.cajaPlan(MEM, Q({ leido: CF.cajaResumen('Vídeo · 720p · 6 s · crop_9_16 · x1'), chips: ['h1'] })),
    motor_mano: CF.cajaPlan(MEM, Q({ leido: CF.cajaResumen('Imagen · crop_9_16 · x1'), chips: ['h1'] })),
  },
  contradice: {
    igual: CF.cajaContradice(MEM, MEM.resumen),
    sin_memoria: CF.cajaContradice(null, CF.cajaResumen('Vídeo · 720p · 6 s · x1')),
  },
  // (23-11, FORMATOS-13) el botón contra LO PEDIDO: pedí 11 s y dice 14 s (p02-b3 real)
  desacuerdo: typeof CF.cajaDesacuerdo !== 'function' ? null : {
    omni14: CF.cajaDesacuerdo(['Vídeo', 'Ingredientes', '9:16', '11 s', 'x1'], CF.cajaResumen('Vídeo · 720p · 14 s · x1')),
    igual: CF.cajaDesacuerdo(['Vídeo', 'Ingredientes', '9:16', '11 s', 'x1'], CF.cajaResumen('Vídeo · 720p · 11 s · crop_9_16 · x1')),
    mudo: CF.cajaDesacuerdo(['Vídeo', 'Ingredientes', '9:16', '11 s', 'x1'], CF.cajaResumen('tune')),
    x2: CF.cajaDesacuerdo(['Vídeo', 'Fotogramas', '9:16', '8 s', 'x2'], CF.cajaResumen('Vídeo · 8 s · crop_16_9 · x1')),
  },
};
console.log(JSON.stringify(out));
"""

p = subprocess.run(["node", "-e", JS, str(COMUN)], capture_output=True, text=True, encoding="utf-8")
try:
    r = json.loads(p.stdout.strip().splitlines()[-1])
except Exception:
    print(p.stdout, p.stderr)
    sys.exit(1)

if "falta" in r:
    for n in ["cajaResumen lee el botón cerrado", "cajaGrupos", "cajaPlan: sin memoria / igual / cambia / contradice / chips"]:
        chk(n, False, "comun.js no tiene " + ", ".join("CF." + f for f in r["falta"]))
    print(f"\n✗ {len(fallas)} falla(s)")
    sys.exit(1)

R = r["resumen"]
chk("botón real «Vídeo · 720p · 8 s · ▯ · x1»", R["real"] == {"motor": "video", "res": "720p", "dur": "8 s", "x": "x1"}, json.dumps(R["real"], ensure_ascii=False))
chk("botón con el ícono crop_9_16 → 9:16", R["viejo"] == {"motor": "video", "res": "360p", "dur": "4 s", "x": "x1", "rel": "9:16"}, json.dumps(R["viejo"], ensure_ascii=False))
chk("botón de Imagen", R["imagen"] == {"motor": "imagen", "x": "x3", "rel": "16:9"}, json.dumps(R["imagen"], ensure_ascii=False))
chk("botón con sólo el ícono «tune» → nada", R["icono"] == {} and R["vacio"] == {}, json.dumps([R["icono"], R["vacio"]]))
chk("cajaGrupos", r["grupos"] == {"motor": "video", "variante": "fotogramas", "r": "9:16", "d": "8 s", "p": "720p", "x": "x2"}, json.dumps(r["grupos"], ensure_ascii=False))

P = r["plan"]
def pl(k):
    return json.dumps(P[k], ensure_ascii=False)
chk("sin memoria (F5) → abre y revisa entera", P["nula"]["abrir"] and P["nula"]["completa"] and P["nula"]["chips"] is None, pl("nula"))
chk("sin memoria con ingredientes → por Imagen (C7)", P["nula_chips"]["abrir"] and P["nula_chips"]["chips"] == "por-imagen", pl("nula_chips"))
chk("la MISMA caja → NO abre", P["igual"]["abrir"] is False and P["igual"]["cambia"] == [] and P["igual"]["completa"] is False, pl("igual"))
chk("×1 → ×2: abre y cambia SÓLO x2", P["x2"]["abrir"] and P["x2"]["cambia"] == ["x2"] and P["x2"]["completa"] is False, pl("x2"))
chk("otro modelo: abre y cambia sólo el modelo", P["modelo"]["abrir"] and P["modelo"]["cambia"] == ["modelo"], pl("modelo"))
c = P["a_imagen"]["cambia"]
chk("de Vídeo a Imagen: motor, ×3 y modelo; no la proporción", P["a_imagen"]["abrir"] and "Imagen" in c and "x3" in c and "modelo" in c and "9:16" not in c, pl("a_imagen"))
chk("el botón dice 6 s (a mano) → revisión ENTERA", P["dur_mano"]["abrir"] and P["dur_mano"]["completa"] and P["dur_mano"]["contradice"] == ["dur"], pl("dur_mano"))
chk("el botón ya no dice nada (y antes sí) → revisión entera", P["boton_mudo"]["abrir"] and P["boton_mudo"]["completa"], pl("boton_mudo"))
chk("el botón nunca dijo nada → no es alarma", P["ambos_mudos"]["abrir"] is False, pl("ambos_mudos"))
chk("ingredientes que puso la extensión → se sacan directo", P["chips_mios"]["chips"] == "quitar" and P["chips_mios"]["abrir"] is False, pl("chips_mios"))
chk("un ingrediente que no puso la extensión → por Imagen", P["chips_ajenos"]["chips"] == "por-imagen", pl("chips_ajenos"))
chk("ingrediente sin huella → por Imagen", P["chip_sin_huella"]["chips"] == "por-imagen", pl("chip_sin_huella"))
chk("a mano la duración, el motor sigue: los míos se sacan directo", P["mano_con_chips"]["completa"] and P["mano_con_chips"]["chips"] == "quitar", pl("mano_con_chips"))
chk("a mano el MOTOR → por Imagen", P["motor_mano"]["completa"] and "motor" in P["motor_mano"]["contradice"] and P["motor_mano"]["chips"] == "por-imagen", pl("motor_mano"))
C = r["contradice"]
chk("cajaContradice: igual → nada · sin memoria → nada", C["igual"] == [] and C["sin_memoria"] == [], json.dumps(C))
D = r.get("desacuerdo")
chk("cajaDesacuerdo existe (el botón contra lo pedido, 23-11)", D is not None, "comun.js no tiene CF.cajaDesacuerdo")
if D is not None:
    chk("cajaDesacuerdo: pedí 11 s, el botón dice 14 s → ['dur'] (FORMATOS-13 p02-b3)", D["omni14"] == ["dur"], json.dumps(D["omni14"]))
    chk("cajaDesacuerdo: igual → nada · botón mudo → nada", D["igual"] == [] and D["mudo"] == [], json.dumps([D["igual"], D["mudo"]]))
    chk("cajaDesacuerdo: ×2 y 9:16 pedidos, dice ×1 y 16:9 → rel y x", sorted(D["x2"]) == ["rel", "x"], json.dumps(D["x2"]))

print("\n✓ todo pasa" if not fallas else f"\n✗ {len(fallas)} falla(s)")
sys.exit(1 if fallas else 0)
