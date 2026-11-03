// Revisor C (28-10, cola-flow 0.6.1): escenarios mínimos de REFUTACIÓN sobre comun.js PURO (storage en memoria).
// Sin navegador, sin puente, sin Flow, sin puerto. «HALLAZGO» = el camino termina en un envío que ninguna llave frena.
//   node rc_escenarios.js <carpeta-extension-v2> [esc,…]
'use strict';
const path = require('path');
const EXT = path.resolve(process.argv[2]);
const CF = require(path.join(EXT, 'comun.js'));
const SOLO = process.argv[3] ? process.argv[3].split(',') : null;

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
const EF = (n) => ({ n: n || 3, tarjetas: ['m:a', 'm:b', 'm:c'].slice(0, n || 3), favorito: null, t: '2026-10-28 09:00:00' });
const TANDA = {
  tanda: 'H99', piezas: {},
  items: ['c6'].flatMap((pz) => [1, 2, 3].map((k) => ({ id: `${pz}-P0${k}-x`, pieza: pz, carpeta: 'ad6', tipo: 'video_broll',
    prompt_imagen: `img ${pz} ${k}`, prompt_video: `vid ${pz} ${k}`, depende_de: [], derivada_de: null, destino: null }))),
};
const ID = 'c6-P01-x';
const PERD = { g: { tipo: 'imagen', n: 3, snapKeys: ['k1', 'k2'], clic: '2026-10-28 10:00:00' }, prompt: 'img c6 1', t: '2026-10-28 10:00:00' };
const pend = (p) => (p.estado || 'pendiente') === 'pendiente';
const genera = (p) => pend(p) && !p.g_img && !p.g_vid && !p.elegida;   // plan() lo manda desde cero (imagen nueva → video)

const E = {
  // F1: «listo en Flow» repuesto por el MANIFIESTO (G2 `cola --estado`) + `reintentar <id>` SIN --todo desde el puente
  async 'rc-f1-manifiesto-reintentar'(H, OK) {
    const S = mkS({});
    const r0 = await CF.cargarCola(S, { cola: TANDA, pieza: 'c6', origen: 'puente', estado: { [ID]: { estado: 'en flow', en_flow: EF(3) } } });
    const p0 = S.st.prog[ID] || {};
    if (!(r0.ok && p0.estado === 'hecho' && p0.en_flow)) return 'sin G2 (no repone «en flow»): ' + JSON.stringify(p0);
    const ra = await CF.alternar(S, ID, 'puente');
    OK(!ra.ok, 'alternar del puente se niega');
    const aconseja = new RegExp('`reintentar ' + ID + '`').test(ra.error || '');
    const r1 = await CF.reintentar(S, { items: [ID], origen: 'puente' });
    const p1 = S.st.prog[ID] || {};
    H(!((r1.reintentar || []).includes(ID) && genera(p1)), 'reintentar ' + ID + ' (sin --todo, sin --de-nuevo) sobre un listo-en-Flow repuesto del manifiesto → '
      + JSON.stringify(p1) + ' = pendiente SIN nada conservado: plan() lo GENERA DE NUEVO (imagen + video)' + (aconseja ? ' · y el error de alternar ACONSEJA justo `reintentar ' + ID + '` «(conserva lo generado)»' : ''));
    // control: el mismo comando con el `todo` que G2 sí traba
    const S2 = mkS({});
    await CF.cargarCola(S2, { cola: TANDA, pieza: 'c6', origen: 'puente', estado: { [ID]: { estado: 'en flow', en_flow: EF(3) } } });
    const r2 = await CF.reintentar(S2, { items: [ID], todo: true, origen: 'puente' });
    OK(!(r2.reintentar || []).includes(ID), 'control: --todo sin --de-nuevo se niega');
    // (fusión G) control: con `--todo --de-nuevo` (Leandro lo pidió) sí pasa y deja las huellas en `en_flow_antes`
    const r3 = await CF.reintentar(S2, { items: [ID], todo: true, de_nuevo: true, origen: 'puente' });
    const p3 = S2.st.prog[ID] || {};
    OK((r3.reintentar || []).includes(ID) && !p3.en_flow && (p3.en_flow_antes || []).length === 1, 'control: --todo --de-nuevo pasa y guarda en_flow_antes: ' + JSON.stringify(p3).slice(0, 160));
    OK(!aconseja && !/conserva lo generado/.test(ra.error || ''), 'control: el error de alternar no aconseja `reintentar <id>` pelado: ' + (ra.error || '').slice(0, 200));
    return 'alternar aconseja reintentar: ' + aconseja + ' · reintentar → ' + JSON.stringify(r1).slice(0, 160);
  },

  // F3a: G1 deja `perdido_img` en prog; tras el TOPE de reenvíos por límite el ítem queda «error» y su texto pide `reintentar <id>`
  async 'rc-f3-perdido-reintentar'(H) {
    const S = mkS({ cola: { origen: 'cola', tanda: 'H99', corrida: 'x', piezas: {}, items: clon(TANDA.items) },
      prog: { [ID]: { estado: 'error', error: 'Flow siguió diciendo «límite de uso»… reintentar', reintentos_limite: 11, perdido_img: PERD } } });
    const r = await CF.reintentar(S, { items: [ID], origen: 'puente' });
    const p = S.st.prog[ID] || {};
    H(!((r.reintentar || []).includes(ID) && !p.perdido_img), 'reintentar (lo que aconseja el tope de G1) BORRA perdido_img → el reenvío sale sin mirar tarjetas tardías: ' + JSON.stringify(p));
    return JSON.stringify(p);
  },

  // F3b: pendiente re-encolado por límite (con perdido_img) → alternar ×2 (saltear → pendiente) desde el puente
  async 'rc-f3-perdido-alternar'(H) {
    const S = mkS({ cola: { origen: 'cola', tanda: 'H99', corrida: 'x', piezas: {}, items: clon(TANDA.items) },
      prog: { [ID]: { estado: 'pendiente', limite: '⏳ límite de Flow…', reintentos_limite: 1, perdido_img: PERD } } });
    await CF.alternar(S, ID, 'puente');
    const a = clon(S.st.prog[ID]);
    await CF.alternar(S, ID, 'puente');
    const p = S.st.prog[ID] || {};
    H(!(pend(p) && !p.perdido_img), 'alternar ×2 desde el puente → ' + JSON.stringify(a) + ' → ' + JSON.stringify(p) + ' (perdido_img perdido: reenvío sin mirar tardías)');
    return JSON.stringify(p);
  },

  // F3c: `cola --estado --reemplazar` (misma tanda) con un perdido: ¿se niega (como un a medias) o lo suelta en silencio?
  async 'rc-f3-perdido-reemplazar'(H) {
    const S = mkS({ cola: { origen: 'cola', tanda: 'H99', corrida: 'x', piezas: {}, items: clon(TANDA.items) }, cfg: { filtroPieza: 'c6' },
      prog: { [ID]: { estado: 'pendiente', limite: '⏳ límite de Flow…', reintentos_limite: 1, perdido_img: PERD } } });
    const r = await CF.cargarCola(S, { cola: TANDA, pieza: 'c6', origen: 'puente', estado: {}, reemplazar: true });
    const p = (S.st.prog || {})[ID] || {};
    H(!(r.ok && !p.perdido_img), '`cola --estado --reemplazar` misma tanda → ok=' + r.ok + ' y perdido_img ' + (p.perdido_img ? 'queda' : 'SE PIERDE sin aviso') + ' · ' + JSON.stringify(r).slice(0, 160));
    return 'ok ' + r.ok;
  },

  // F3d: lista PEGADA con un perdido → `cola … --reemplazar` → volver a pegar los mismos bloques (G2 repone por firma sólo lo «listo en Flow»)
  async 'rc-f3-perdido-repegar'(H) {
    const S = mkS({});
    const txt = 'Plano 1\nNanobanana Pro: UGC iPhone shot of a lamp on a wooden table, no text.\nVeo 3.1: Static camera, the lamp slowly rotates, no dialogue. 8s';
    const r0 = await CF.cargarPegado(S, { tipo: 'broll', texto: txt, carpeta: 'PRUEBA-RC/ad1', origen: 'puente' });
    if (!r0.ok) return 'no pegó: ' + JSON.stringify(r0).slice(0, 120);
    const id = S.st.cola.items[0].id;
    S.st.prog = { [id]: { estado: 'pendiente', limite: '⏳', reintentos_limite: 1, perdido_img: { ...PERD, prompt: S.st.cola.items[0].prompt_imagen } } };
    const r1 = await CF.cargarCola(S, { cola: TANDA, pieza: 'c6', origen: 'puente', estado: {}, reemplazar: true });
    const r2 = await CF.cargarPegado(S, { tipo: 'broll', texto: txt, carpeta: 'PRUEBA-RC/ad1', origen: 'puente', reemplazar: true });
    const id2 = (S.st.cola.items[0] || {}).id;
    const p = (S.st.prog || {})[id2] || {};
    H(!(r1.ok && r2.ok && genera(p) && !p.perdido_img), 'pegada con un perdido → cola --reemplazar (ok=' + r1.ok + ') → re-pegar (ok=' + r2.ok + ') → ' + JSON.stringify(p) + ': se reenvía sin mirar tardías');
    return 'r1 ' + r1.ok + ' · r2 ' + r2.ok;
  },
};

(async () => {
  for (const esc of SOLO || Object.keys(E)) {
    const hall = [];
    const mal = [];
    let res = '';
    try { res = await E[esc]((c, q) => { if (!c) hall.push(q); }, (c, q) => { if (!c) mal.push(q); }); } catch (e) { mal.push('EXCEPCIÓN ' + (e && e.stack ? e.stack.split('\n').slice(0, 3).join(' | ') : e)); }
    if (hall.length || mal.length) process.exitCode = 1;   // (fusión G, en v2t) HALLAZGO o control MAL = rojo
    console.log('RC ' + esc + ' ' + (hall.length ? 'HALLAZGO' : 'NO-REPRODUCE') + (mal.length ? ' [control MAL: ' + mal.join(' | ') + ']' : '') + ' · ' + res + (hall.length ? '\n  - ' + hall.join('\n  - ') : ''));
  }
})();
