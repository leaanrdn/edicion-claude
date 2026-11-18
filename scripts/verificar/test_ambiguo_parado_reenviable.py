# -*- coding: utf-8 -*-
"""test_ambiguo_parado_reenviable.py — 15-11 23:05 H77 ref6-aroll-V4r (Leandro 23:1x: «tenes que hacerlo vos. te dije que debe
ser como mcp»).

Con el tipeo a la mitad (35 s/envío) V4r y V5r volaron juntos; el reparto de tarjetas tiró `ambiguo` («Hay más tarjetas nuevas
de las 2 que faltan de V4r… tocá el ítem para reenviarlo») y V4r quedó PARADO + ambiguo con `g_vid` = llegada sin completo. El loop
ya no sigue a un ambiguo (content.js: `corre`/`terminal` lo excluyen) → nadie le pone `completo` nunca → `CF.sinCompletar` decía
«está generando» PARA SIEMPRE: `reintentar` («está generando»), `alternar` («Ese ítem está generando: esperá a que termine» —
también desde el PANEL, el toque que el mismo freno pide), `recargar` (CF.ocupado) y `cola --reemplazar` (resueltoDeLeandro)
quedaban negados. Callejón sin salida.

Arreglo de raíz en la función compartida `CF.sinCompletar` (comun.js): un AMBIGUO ya no «está generando» (sus tarjetas llegaron
pero no son atribuibles; el loop no lo sigue). Consumidores: CF.ocupado · CF.reintentar · CF.alternar · CF.resueltoDeLeandro /
motivoDeLeandro · background.js `alternar` (dudoso) · content.js cargar con filtro. Lo demás no cambia: un envío SIN llegada sigue
siendo dudoso (mirada de Flow antes de reenviar) y un ítem «en curso» con su generación viva sigue «está generando».
Forma copiada de test_reintento_rechazado_pedido.py (corre comun.js de verdad con node).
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
const mk = () => { const store = {}; return { store, S: { get: async (ks) => { const o = {}; for (const k of [].concat(ks)) o[k] = store[k]; return o; },
                                                        set: async (o) => Object.assign(store, o) } }; };
const G = { n: 2, clic: 1, llegada: 1, completo: false, keys: ['k1', 'k2'] };
const V4r = () => ({ estado: 'parado', fase: 'vid_enviada', ambiguo: true, error: 'atribución dudosa: bajalo a mano o tocá para reenviar', g_vid: { ...G } });
const base = (st, p) => { st.cola = { origen: 'cola', tanda: 'H77', items: [{ id: 'v', tipo: 'video_aroll' }] }; st.prog = { v: p }; st.run = { estado: 'terminado' }; };
(async () => {
  const out = {};
  out.sc = CF.sinCompletar(V4r());
  out.ocu = CF.ocupado({ run: { estado: 'terminado' }, prog: { v: V4r() } });
  out.deLeandro = CF.resueltoDeLeandro(V4r());
  const A = mk(); base(A.store, V4r());
  out.re = await CF.reintentar(A.S, { items: ['v'], origen: 'puente' });
  out.progA = A.store.prog.v;
  const B = mk(); base(B.store, V4r());
  out.altPanel = await CF.alternar(B.S, 'v', 'panel');
  out.progB = B.store.prog.v;
  // controles: lo que NO cambia
  out.vivo = CF.sinCompletar({ estado: 'en curso', g_vid: { ...G } });
  out.sinLlegadaAmb = CF.sinCompletar({ estado: 'parado', ambiguo: true, g_vid: { n: 2, clic: 1 } });
  const C = mk(); base(C.store, { estado: 'en curso', g_vid: { ...G } });
  out.reVivo = await CF.reintentar(C.S, { items: ['v'], origen: 'puente' });
  console.log(JSON.stringify(out));
})().catch((e) => { console.log(JSON.stringify({ error: String(e && e.stack || e) })); });
"""
p = subprocess.run(["node", "-e", JS, str(COMUN)], capture_output=True, text=True, encoding="utf-8")
try:
    out = json.loads(p.stdout.strip().splitlines()[-1])
except Exception:
    print(p.stdout, p.stderr)
    sys.exit(1)
if out.get("error"):
    print(out["error"])
    sys.exit(1)

chk("un ambiguo parado ya no «está generando»", out["sc"] != "está generando", repr(out["sc"]))
chk("no traba `recargar` (CF.ocupado)", not any("v:" in m for m in out["ocu"]), out["ocu"])
chk("no traba `cola --reemplazar` (resueltoDeLeandro)", out["deLeandro"] is False, repr(out["deLeandro"]))
chk("`reintentar` del puente lo vuelve a la cola", "v" in (out["re"].get("reintentar") or []), str(out["re"])[:200])
chk("…sin el ambiguo ni el g_vid viejo", not out["progA"].get("ambiguo") and not out["progA"].get("g_vid") and not out["progA"].get("estado"), str(out["progA"])[:200])
chk("el toque del PANEL (lo que pide el freno) lo reenvía", out["altPanel"].get("ok") is True and not out["progB"].get("estado"), str(out["altPanel"])[:200])
chk("control: un «en curso» con su generación viva sigue «está generando»", out["vivo"] == "está generando", repr(out["vivo"]))
chk("control: un ambiguo SIN llegada sigue dudoso (mirada antes de reenviar)", bool(out["sinLlegadaAmb"]) and "dudoso" in out["sinLlegadaAmb"], repr(out["sinLlegadaAmb"]))
chk("control: `reintentar` de uno vivo sigue negado", "v" not in (out["reVivo"].get("reintentar") or []), str(out["reVivo"])[:200])

print("\n✓ todo pasa" if not fallas else f"\n✗ {len(fallas)} falla(s)")
sys.exit(1 if fallas else 0)
