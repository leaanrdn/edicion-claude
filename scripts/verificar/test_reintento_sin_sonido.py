# -*- coding: utf-8 -*-
"""test_reintento_sin_sonido.py — un b-roll que falló con el error de AUDIO se reintenta con «Proporcionar vídeos silenciosos»
PRENDIDO, también cuando el reintento lo pide Leandro desde el panel (13-11, H76 c2-broll-B12).

Leandro 13-11 22:3x: «ese error sale cuando el clip tiene predisposición a generarse sin sonido … debes ir a ajustes y activar la
opción que habilita generar clips sin sonido». Antes, `sinSonidoQuiero` (content.js) miraba sólo `prog.reintento.motivo` (fallo
pasajero) y `CF.reintentar` (comun.js) arma un `prog` nuevo sin el error: el reintento del panel salía CON sonido, volvía a fallar
y recién el 2.º reintento salía mudo. Ahora la decisión vive en comun.js (`CF.sinSonidoQuiero`) y el reintento guarda el texto
del fallo (`fallo_previo`). Corre comun.js de verdad con node (misma carga que la maqueta). Forma: test_avisos_flow_audio.py.
"""
import json
import subprocess
import sys
from pathlib import Path

FLOW = Path(__file__).resolve().parents[1] / "flow"
COMUN = FLOW / "extension-v2" / "comun.js"
RX = json.loads((FLOW / "extension-v2" / "selectores-v2.json").read_text(encoding="utf-8"))["sin_sonido"]["audio_error_regex"]
fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


JS = r"""
const CF = require(process.argv[1]);
const RX = process.argv[2];
const store = {};
const S = { get: async (ks) => { const o = {}; for (const k of [].concat(ks)) o[k] = store[k]; return o; },
            set: async (o) => Object.assign(store, o) };
const AUDIO = 'Flow mostró un error que no conozco: «Error No se ha podido generar el audio. Prueba con otra petición o envíanos tus comentarios.»';
(async () => {
  store.cola = { origen: 'cola', tanda: 'H76', items: [
    { id: 'b-audio', tipo: 'video_broll' }, { id: 'b-otro', tipo: 'video_broll' }, { id: 'a-roll', tipo: 'video_aroll' },
    { id: 'b-pasajero', tipo: 'video_broll' }] };
  store.prog = {
    'b-audio': { estado: 'error', rechazo: true, error: AUDIO, elegida: { titulo: 'H76c2 B12' } },
    'b-otro': { estado: 'error', rechazo: true, error: 'Flow mostró un error que no conozco: «Algo salió mal»' },
    'a-roll': { estado: 'error', rechazo: true, error: AUDIO },
    'b-pasajero': { estado: 'error', reintento: { motivo: 'No se pudo generar el audio' } } };
  const r = await CF.reintentar(S, { items: ['b-audio', 'b-otro', 'a-roll', 'b-pasajero'], origen: 'panel' });
  const quiere = {};
  for (const it of store.cola.items) quiere[it.id] = typeof CF.sinSonidoQuiero === 'function' ? CF.sinSonidoQuiero(it, store.prog[it.id], RX) : 'NO_EXISTE';
  // antes del reintento (fallo pasajero vivo): la decisión de siempre
  const vivo = typeof CF.sinSonidoQuiero === 'function' ? CF.sinSonidoQuiero({ tipo: 'video_broll' }, { reintento: { motivo: 'No se pudo generar el audio' } }, RX) : 'NO_EXISTE';
  console.log(JSON.stringify({ r, quiere, vivo, prog: store.prog }));
})().catch((e) => { console.log(JSON.stringify({ error: String(e && e.stack || e) })); });
"""

p = subprocess.run(["node", "-e", JS, str(COMUN), RX], capture_output=True, text=True, encoding="utf-8")
try:
    out = json.loads(p.stdout.strip().splitlines()[-1])
except Exception:
    print(p.stdout, p.stderr)
    sys.exit(1)
if out.get("error"):
    print(out["error"])
    sys.exit(1)
q = out["quiere"]
chk("reintentar (panel) acepta los 4", sorted(out["r"]["reintentar"]) == ["a-roll", "b-audio", "b-otro", "b-pasajero"], str(out["r"]))
chk("b-roll rechazado por AUDIO → reintento con «sin sonido» PRENDIDO", q["b-audio"] is True, f"(salió {q['b-audio']!r})")
chk("b-roll rechazado por otro error → no se toca (null)", q["b-otro"] is None, f"(salió {q['b-otro']!r})")
chk("a-roll → siempre APAGADO (false)", q["a-roll"] is False, f"(salió {q['a-roll']!r})")
chk("b-roll de fallo pasajero de audio, tras reintentar → PRENDIDO", q["b-pasajero"] is True, f"(salió {q['b-pasajero']!r})")
chk("fallo pasajero vivo (prog.reintento.motivo) → PRENDIDO, como antes", out["vivo"] is True, f"(salió {out['vivo']!r})")
chk("el reintento conserva la imagen elegida (sin --todo)", (out["prog"]["b-audio"].get("elegida") or {}).get("titulo") == "H76c2 B12",
    str(out["prog"]["b-audio"])[:200])

print("\n✓ todo pasa" if not fallas else f"\n✗ {len(fallas)} falla(s)")
sys.exit(1 if fallas else 0)
