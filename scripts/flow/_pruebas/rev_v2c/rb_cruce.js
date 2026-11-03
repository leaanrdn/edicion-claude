// RB (28-10): CRUCE de origen al soltar una lista. comun.js PURO (storage en memoria), sin arnés, sin Flow, sin puente.
// ¿Lo anotado al soltar una lista de COLA (por tanda) se repone si Leandro pega los MISMOS bloques en el panel (por firma)? ¿y al revés?
//   node rb_cruce.js <carpeta-extension-v2>
'use strict';
const path = require('path');
const EXT = path.resolve(process.argv[2] || path.join(__dirname, '..', '..', 'extension-v2'));
const CF = require(path.join(EXT, 'comun.js'));
const clon = (x) => (x === undefined ? undefined : JSON.parse(JSON.stringify(x)));
function mkS(init) {
  const st = clon(init || {});
  return {
    st,
    get: async (ks) => { const o = {}; for (const k of [].concat(ks)) if (st[k] !== undefined) o[k] = clon(st[k]); return o; },
    set: async (o) => { Object.assign(st, clon(o)); },
    remove: async (k) => { for (const x of [].concat(k)) delete st[x]; },
  };
}
const TXT = 'Plano lamp 1\nNanobanana Pro: UGC iPhone shot of a brass lamp on a wooden table, warm light, no text.\nVeo 3.1: Static camera, the brass lamp slowly turns on, no dialogue. 8s';
const EF = { n: 3, tarjetas: ['m:a', 'm:b', 'm:c'], favorito: null, t: '2026-10-28 09:00:00' };
const HECHO = { estado: 'hecho', fase: 'hecho', en_flow: EF, elegida: { titulo: 'x', como: 'leandro' }, g_vid: { tipo: 'video', n: 3, clic: '2026-10-28 08:50:00', llegada: true, completo: true } };
const PERDIDO = (prompt) => ({ k0: 0, perdido_img: { g: { tipo: 'imagen', n: 3, seq: 1, snapKeys: ['m:z'] }, prompt, t: '2026-10-28 09:00:00' } });
const pegar = (S) => CF.cargarPegado(S, { tipo: 'broll', texto: TXT, carpeta: 'PRUEBA-RB/ad1', origen: 'panel' });
let fallas = 0;
const ver = (ok, que) => { console.log((ok ? 'OK    ' : 'FALLA ') + que); if (!ok) fallas++; };

(async () => {
  const S0 = mkS({});
  await pegar(S0);
  const it0 = S0.st.cola.items[0];
  const cola = { tanda: 'H97', piezas: { c9: {} }, items: [{ id: 'c9-B01', pieza: 'c9', carpeta: 'c9', tipo: 'video_broll', prompt_imagen: it0.prompt_imagen, prompt_video: it0.prompt_video, depende_de: [], derivada_de: null, destino: null }] };
  for (const [nombre, progDe] of [['listo en Flow', () => clon(HECHO)], ['envío perdido', (pi) => PERDIDO(pi)]]) {
    // cola (Claude) → Vaciar (panel) → pegar los mismos bloques (Leandro)
    let S = mkS({});
    let r = await CF.cargarCola(S, { cola, pieza: 'c9', origen: 'puente', estado: {} });
    S.st.prog = { 'c9-B01': progDe(it0.prompt_imagen) };
    const rv = await CF.vaciar(S);
    r = await pegar(S);
    const rep = (r.conservados || []).length + (r.perdidos || []).length;
    ver(rep === 1, '[' + nombre + '] cola → Vaciar → pegar el mismo bloque: repuestos ' + rep + ' (1) · vaciar ' + JSON.stringify(rv) + ' · prog ' + JSON.stringify(S.st.prog).slice(0, 120));
    // pegado (Leandro) → Vaciar → cola de la tanda con el mismo bloque (Claude)
    S = mkS({});
    await pegar(S);
    const id = S.st.cola.items[0].id;
    S.st.prog = { [id]: progDe(it0.prompt_imagen) };
    const rv2 = await CF.vaciar(S);
    r = await CF.cargarCola(S, { cola, pieza: 'c9', origen: 'puente', estado: {} });
    const rep2 = (r.conservados || []).length + (r.perdidos || []).length;
    ver(rep2 === 1, '[' + nombre + '] pegado → Vaciar → cola con el mismo bloque: repuestos ' + rep2 + ' (1) · vaciar ' + JSON.stringify(rv2) + ' · prog ' + JSON.stringify(S.st.prog).slice(0, 120));
  }
  console.log(fallas ? fallas + ' FALLA(S)' : 'TODO OK');
})().catch((e) => { console.error(e); process.exit(2); });
