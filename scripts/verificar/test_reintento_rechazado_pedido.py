# -*- coding: utf-8 -*-
"""test_reintento_rechazado_pedido.py — un clip RECHAZADO por Flow lo reintenta Claude por el puente SÓLO con la llave
`--lo-pidio-leandro` (13-11, H76 c2-broll-B12; Leandro: «solo reintenta c2-B12 tú»).

La traba (H6) sigue: sin la llave, puente (`traba_puente`) y extensión (`CF.reintentar`) lo niegan como siempre. Con la llave
(mismo trato que `--de-nuevo` y `--avisado`: Claude la pone sólo cuando Leandro lo pide en el chat) pasan las dos, el reintento
guarda el fallo (`fallo_previo`) y, si fue el error de AUDIO, sale con «sin sonido».
(0.7.2.20, Leandro 15-11 «acceso completo») `alternar` (saltear / volver a pendiente) de un rechazado: la MISMA llave (antes
seguía siendo sólo del panel aun con la llave); sin la llave, se niega como siempre. Lo demás de la 0.7.2.20:
test_puente_acceso_0720.py. Forma copiada de test_reintento_sin_sonido.py (corre comun.js de verdad con node).
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

os.environ["COLA_FLOW_HOME"] = tempfile.mkdtemp(prefix="cf-rechazado-")   # (0.7.2.20) ANTES del import: nunca la casa del puente vivo

FLOW = Path(__file__).resolve().parents[1] / "flow"
sys.path.insert(0, str(FLOW))
COMUN = FLOW / "extension-v2" / "comun.js"
RX = json.loads((FLOW / "extension-v2" / "selectores-v2.json").read_text(encoding="utf-8"))["sin_sonido"]["audio_error_regex"]
fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


# ── 1) el puente (2.ª llave) ──
import puente_flow as PF  # noqa: E402

AUDIO = ("Flow mostró un error que no conozco: «Error No se ha podido generar el audio. Prueba con otra petición o envíanos "
         "tus comentarios.»")
foto = {"version": PF.version_disco(),   # la foto de una extensión al día (si no, la traba de versión contesta antes)
        "items": [{"id": "c2-broll-B12", "estado": "error", "rechazo": True, "error": AUDIO},
                  {"id": "c2-broll-B13", "estado": "error"}]}
t0 = PF.traba_puente(foto, "reintentar", {"items": ["c2-broll-B12"]})
chk("puente sin la llave: niega el rechazado", bool(t0) and "RECHAZ" in t0, repr(t0))
t1 = PF.traba_puente(foto, "reintentar", {"items": ["c2-broll-B12"], "lo_pidio_leandro": True})
chk("puente con la llave: deja pasar", t1 is None, repr(t1))
t2 = PF.traba_puente(foto, "alternar", {"item": "c2-broll-B12", "lo_pidio_leandro": True})
chk("puente: `alternar` un rechazado CON la llave pasa (0.7.2.20)", t2 is None, repr(t2))
t2b = PF.traba_puente(foto, "alternar", {"item": "c2-broll-B12"})
chk("puente: `alternar` un rechazado SIN la llave sigue siendo de Leandro", bool(t2b) and "RECHAZ" in t2b, repr(t2b))
t3 = PF.traba_puente(foto, "reintentar", {"items": ["c2-broll-B12"], "lo_pidio_leandro": "si"})
chk("puente: la llave es True de verdad (no un texto)", bool(t3) and "RECHAZ" in t3, repr(t3))
ayuda = subprocess.run([sys.executable, "-P", "-X", "utf8", str(FLOW / "puente_flow.py"), "reintentar", "-h"],
                       capture_output=True, text=True, encoding="utf-8").stdout
chk("`reintentar --lo-pidio-leandro` existe", "--lo-pidio-leandro" in ayuda, ayuda[-300:])

# ── 2) la extensión (CF.reintentar, 3.ª llave) ──
JS = r"""
const CF = require(process.argv[1]);
const RX = process.argv[2];
const AUDIO = process.argv[3];
const mk = () => { const store = {}; return { store, S: { get: async (ks) => { const o = {}; for (const k of [].concat(ks)) o[k] = store[k]; return o; },
                                                        set: async (o) => Object.assign(store, o) } }; };
const base = (st) => { st.cola = { origen: 'cola', tanda: 'H76', items: [{ id: 'b', tipo: 'video_broll' }] };
                       st.prog = { b: { estado: 'error', rechazo: true, error: AUDIO, elegida: { titulo: 'H76c2 B12' } } }; };
(async () => {
  const A = mk(); base(A.store);
  const sin = await CF.reintentar(A.S, { items: ['b'], origen: 'puente' });
  const B = mk(); base(B.store);
  const con = await CF.reintentar(B.S, { items: ['b'], origen: 'puente', lo_pidio_leandro: true });
  const C = mk(); base(C.store);
  const txt = await CF.reintentar(C.S, { items: ['b'], origen: 'puente', lo_pidio_leandro: 'si' });
  const D = mk(); base(D.store);
  const alt = await CF.alternar(D.S, 'b', 'puente');
  const E = mk(); base(E.store);
  const altLl = await CF.alternar(E.S, 'b', 'puente', { lo_pidio_leandro: true });   // (0.7.2.20) la misma llave
  const quiere = CF.sinSonidoQuiero({ tipo: 'video_broll' }, B.store.prog.b, RX);
  console.log(JSON.stringify({ sin, con, txt, alt, altLl, quiere, progB: B.store.prog.b, reg: (B.store.registro || []).slice(-3) }));
})().catch((e) => { console.log(JSON.stringify({ error: String(e && e.stack || e) })); });
"""
p = subprocess.run(["node", "-e", JS, str(COMUN), RX, AUDIO], capture_output=True, text=True, encoding="utf-8")
try:
    out = json.loads(p.stdout.strip().splitlines()[-1])
except Exception:
    print(p.stdout, p.stderr)
    sys.exit(1)
if out.get("error"):
    print(out["error"])
    sys.exit(1)
chk("extensión sin la llave: no lo reintenta", "b" not in (out["sin"].get("reintentar") or []), str(out["sin"])[:200])
chk("extensión con la llave: lo reintenta", "b" in (out["con"].get("reintentar") or []), str(out["con"])[:200])
chk("extensión: la llave es True de verdad", "b" not in (out["txt"].get("reintentar") or []), str(out["txt"])[:200])
chk("extensión: `alternar` desde el puente SIN la llave sigue negado", out["alt"].get("ok") is False, str(out["alt"])[:200])
chk("extensión: `alternar` desde el puente CON la llave pasa (0.7.2.20)", out["altLl"].get("ok") is True, str(out["altLl"])[:200])
chk("el reintento pedido sale con «sin sonido» (error de audio)", out["quiere"] is True, f"(salió {out['quiere']!r})")
chk("conserva la imagen elegida (sin --todo)", (out["progB"].get("elegida") or {}).get("titulo") == "H76c2 B12", str(out["progB"])[:200])
chk("ya no figura como rechazado", not out["progB"].get("rechazo"), str(out["progB"])[:200])

print("\n✓ todo pasa" if not fallas else f"\n✗ {len(fallas)} falla(s)")
sys.exit(1 if fallas else 0)
