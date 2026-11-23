// prueba_rebajar.js (0.7.2.35 E) — CF.reintentar con `rebajar` (lo manda `puente_flow.py rebajar-1080 --aplicar`): un video HECHO y
// bajado vuelve a «vid_lista» con sus MISMAS tarjetas (g_vid) y bajados vacío, sin generar nada; la numeración __vK sigue (no pisa
// lo bajado); uno sin videos generados se niega. Antes de 0.7.2.35: el `rebajar` se ignoraba y el ítem volvía a pendiente ENTERO
// (sin g_vid = se GENERABA de nuevo). Sin Chrome:  node scripts/flow/_pruebas/prueba_rebajar.js
'use strict';
const path = require('path');
const CF = require(path.join(__dirname, '..', 'extension-v2', 'comun.js'));
let fallas = 0;
const chequeo = (ok, que) => { console.log((ok ? 'OK   ' : 'FALLA ') + que); if (!ok) fallas++; };
const mem = {
  cola: { items: [{ id: 'p01-a1', tipo: 'video_aroll' }, { id: 'p01-a2', tipo: 'video_aroll' }] },
  prog: {
    'p01-a1': { estado: 'hecho', fase: 'hecho', vid_bajado: true, g_vid: { completo: true, keys: ['m:aa', 'm:bb'], clicMs: 1 },
      bajados: { 'm:aa': 'T/p01/flow/p01-a1__v1.mp4', 'm:bb': 'T/p01/flow/p01-a1__v2.mp4' }, t_vid_listos: 'x' },
    'p01-a2': { estado: 'error', error: 'algo' },
  },
};
const S = { get: async (ks) => Object.fromEntries(ks.map((k) => [k, JSON.parse(JSON.stringify(mem[k] || null))])), set: async (o) => Object.assign(mem, o) };
(async () => {
  const r = await CF.reintentar(S, { items: ['p01-a1', 'p01-a2'], rebajar: true, origen: 'puente' });
  const p = mem.prog['p01-a1'];
  chequeo(r.ok && r.reintentar.join() === 'p01-a1', 'reintenta p01-a1: ' + JSON.stringify(r.reintentar));
  chequeo(p.g_vid && p.g_vid.keys.join() === 'm:aa,m:bb', 'conserva sus tarjetas (g_vid): no se genera nada');
  chequeo(p.fase === 'vid_lista' && !p.estado && JSON.stringify(p.bajados) === '{}', 'vuelve a «vid_lista» con bajados vacío');
  chequeo(p.k0 === 2, 'la numeración sigue (k0 = 2: el próximo es __v3, no pisa lo bajado)');
  chequeo((r.no || []).some((x) => x.startsWith('p01-a2 (no tiene videos generados')), 'p01-a2 (sin videos generados) se niega');
  console.log('VEREDICTO:', fallas ? 'FALLA (' + fallas + ')' : 'OK');
  process.exit(fallas ? 1 : 0);
})();
