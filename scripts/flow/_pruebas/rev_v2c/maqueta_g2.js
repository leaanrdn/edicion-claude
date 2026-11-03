// Maqueta G2 (28-10, cola-flow 0.6.1): cargar listas sin perder lo que ya está en Flow. comun.js PURO (storage en memoria):
// sin arnés, sin navegador, sin puente, sin Flow. Escenario en FALLA = hallazgo abierto.
//   node maqueta_g2.js todos [carpeta-extension-v2] [--j N]          (--j se ignora: es instantánea)
//   node maqueta_g2.js <esc>[,<esc>…] [carpeta-extension-v2] [--vivo <storage-vivo.json>]
// --vivo suma «g2-vivo-founder»: la lista FOUNDER REAL (storage exportado) toda hecha en Flow → cola H29 → volver a pegarla.
'use strict';
const fs = require('fs');
const path = require('path');

const argv = process.argv.slice(2);
const pos = [];
let VIVO = null;
for (let i = 0; i < argv.length; i++) {
  if (argv[i] === '--j') { i++; continue; }
  if (argv[i] === '--vivo') { VIVO = argv[++i]; continue; }
  pos.push(argv[i]);
}
const MODO = pos[0] || 'todos';
const EXT = path.resolve(pos[1] || path.join(__dirname, '..', '..', 'extension-v2'));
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
const EF = (n) => ({ n: n || 3, tarjetas: ['m:a', 'm:b', 'm:c'].slice(0, n || 3), favorito: null, t: '2026-10-28 09:00:00' });
const hechoEnFlow = () => ({ estado: 'hecho', fase: 'hecho', en_flow: EF(3), elegida: { titulo: 'x', como: 'leandro' },
  g_vid: { tipo: 'video', n: 3, clic: '2026-10-28 08:50:00', llegada: true, completo: true } });
const BLOQUES = (pref, n) => Array.from({ length: n }, (_, i) => `Plano ${pref} ${i + 1}\nNanobanana Pro: UGC iPhone shot of a ${pref} object number ${i + 1} on a wooden table, no text.\nVeo 3.1: Static camera, the ${pref} object ${i + 1} slowly rotates, no dialogue. 8s`).join('\n\n');
const pegar = (S, texto, extra) => CF.cargarPegado(S, { tipo: 'broll', texto, carpeta: 'PRUEBA-G2/ad1', origen: 'puente', ...(extra || {}) });
const ids = (S) => (S.st.cola ? S.st.cola.items.map((i) => i.id) : []);
const TANDA = {
  tanda: 'H99', piezas: {},
  items: ['c6', 'c1'].flatMap((pz) => [1, 2, 3, 4].map((k) => ({ id: `${pz}-P0${k}-x`, pieza: pz, carpeta: pz === 'c6' ? 'ad6' : 'ad1', tipo: 'video_broll',
    prompt_imagen: `img ${pz} ${k}`, prompt_video: `vid ${pz} ${k}`, depende_de: [], derivada_de: null, destino: null }))),
};
const pegado = (S) => !!S.st.cola && S.st.cola.origen === 'pegado';

const E = {
  // H1 (O3 #1 + O1 #4): lista PEGADA toda «listo en Flow» (bajar videos: no) → `cola` encima. Antes la borraba sin pedir nada y,
  // al volver a pegarla, se generaba de nuevo. Ahora: pide --reemplazar diciendo qué se anota; con él, se anota por firma y se repone
  async 'g2-pegada-hecha-cola'(F) {
    const S = mkS({});
    const txt = BLOQUES('lamp', 3);
    const r0 = await pegar(S, txt);
    F(r0.ok && ids(S).length === 3, 'pegar: ' + JSON.stringify(r0).slice(0, 160));
    S.st.prog = Object.fromEntries(ids(S).map((id) => [id, hechoEnFlow()]));
    const progAntes = clon(S.st.prog);
    const r1 = await CF.cargarCola(S, { cola: TANDA, pieza: 'c6', origen: 'puente', estado: {} });
    F(!r1.ok && /reemplaz/i.test(r1.error || '') && /3 listos en Flow/.test(r1.error || ''), '(sin --reemplazar) cargó encima de 3 «listo en Flow» sin pedir --reemplazar ni decir qué se suelta: ' + JSON.stringify(r1).slice(0, 220));
    F(pegado(S) && JSON.stringify(S.st.prog) === JSON.stringify(progAntes), '(sin --reemplazar) tocó la lista pegada');
    const r2 = await CF.cargarCola(S, { cola: TANDA, pieza: 'c6', origen: 'puente', estado: {}, reemplazar: true });
    F(r2.ok && !pegado(S), '(--reemplazar) no cargó la cola: ' + JSON.stringify(r2).slice(0, 200));
    const g = ((S.st.enFlowGuardado || {})['(pegado)']) || {};
    F(Object.keys(g).length === 3, '(--reemplazar) los 3 listos en Flow no quedaron anotados: ' + Object.keys(g).length);
    const r3 = await pegar(S, txt, { reemplazar: true });
    const rep = ids(S).filter((id) => (S.st.prog[id] || {}).estado === 'hecho' && (S.st.prog[id] || {}).en_flow);
    F(r3.ok && (r3.conservados || []).length === 3 && rep.length === 3, 'volver a pegarla: ' + (r3.conservados || []).length + ' repuestos (3) · ' + JSON.stringify(r3).slice(0, 200));
    F(!((S.st.enFlowGuardado || {})['(pegado)']), 'lo repuesto sigue anotado (se repondría dos veces)');
    return 'traba ' + !r1.ok + ' · anotados ' + Object.keys(g).length + ' · repuestos ' + (r3.conservados || []).length;
  },

  // H1 (backlog «cargarPegado pierde hecho+en_flow»): pegada terminada en Flow → otra pegada (lista nueva) → volver a pegar la 1.ª
  async 'g2-pegada-sobre-pegada'(F) {
    const S = mkS({});
    const A = BLOQUES('cup', 2);
    await pegar(S, A);
    const idsA = ids(S);
    S.st.prog = Object.fromEntries(idsA.map((id) => [id, hechoEnFlow()]));
    const r1 = await pegar(S, BLOQUES('shoe', 2));
    F(r1.ok && r1.lista === 'nueva', 'la 2.ª pegada no armó lista nueva: ' + JSON.stringify(r1).slice(0, 160));
    const r2 = await pegar(S, A);
    F(r2.ok && r2.lista === 'sumada' && (r2.conservados || []).length === 2, 'volver a pegar la 1.ª: ' + (r2.conservados || []).length + ' repuestos (2) — se generarían de nuevo · ' + JSON.stringify(r2).slice(0, 200));
    const n = ids(S).filter((id) => (S.st.prog[id] || {}).en_flow).length;
    F(n === 2, 'en prog quedaron ' + n + ' listos en Flow (2)');
    // una UGC con imagen SUBIDA no se reconoce por firma: no se repone (y la traba lo dice)
    return 'repuestos ' + (r2.conservados || []).length;
  },

  // H1 (backlog «Vaciar no limpia enFlowGuardado»): Vaciar anota los listos en Flow antes de borrar; enFlowGuardado NO se borra
  async 'g2-vaciar'(F) {
    const S = mkS({});
    const A = BLOQUES('pen', 2);
    await pegar(S, A);
    S.st.prog = Object.fromEntries(ids(S).map((id) => [id, hechoEnFlow()]));
    S.st.enFlowGuardado = { H98: { 'x-1': { p: hechoEnFlow(), pv: 'a', pi: 'b' } } };
    F(typeof CF.vaciar === 'function', 'no hay CF.vaciar (el panel borra el storage directo y pierde los listos en Flow)');
    if (typeof CF.vaciar !== 'function') return 'sin CF.vaciar';
    const r = await CF.vaciar(S);
    F(r.ok && r.anotados === 2 && !S.st.cola && !S.st.prog, 'vaciar: ' + JSON.stringify(r));
    F(!!(S.st.enFlowGuardado || {}).H98, 'vaciar borró lo anotado de otra tanda');
    const r2 = await pegar(S, A);
    F((r2.conservados || []).length === 2, 'tras vaciar, volver a pegarla: ' + (r2.conservados || []).length + ' repuestos (2)');
    S.st.run = { estado: 'corriendo', vivo: Date.now() };
    const r3 = await CF.vaciar(S);
    F(!r3.ok && !!S.st.cola, 'vaciar con la corrida corriendo');
    return 'anotados ' + r.anotados + ' · repuestos ' + (r2.conservados || []).length;
  },

  // H2 (O3 #3): P04 de c6 con la imagen ELEGIDA y el video re-encolado por un límite → `cola --pieza c1 --reemplazar` (otro proyecto).
  // Antes: lo soltaba (imagen otra vez + Leandro elige otra vez) y el aviso decía «lo que ya está en Flow se conserva»
  async 'g2-a-medias'(F) {
    const p04 = 'c6-P04-x';
    const prog = {};
    for (const it of TANDA.items) if (it.pieza === 'c6') prog[it.id] = { estado: 'en disco', k0: 3 };
    prog['c6-P01-x'] = hechoEnFlow();
    prog[p04] = { estado: 'pendiente', fase: 'elegida', elegida: { titulo: 'c6-P04 img 2', como: 'leandro' },
      g_img: { tipo: 'imagen', n: 3, clic: '2026-10-28 10:00:00', llegada: true, completo: true }, g_vid: null,
      limite: '⏳ límite de Flow: lo reenvío a las 11:00 (intento 1)', reintentos_limite: 1 };
    const cola = { origen: 'cola', tanda: 'H99', corrida: '2026-10-28_1000', piezas: {}, items: TANDA.items.map((i) => ({ ...i, ruta: 'H99/' + i.carpeta + '/_variantes/' + i.id })) };
    const ini = { cola, prog, cfg: { filtroPieza: 'c6' }, run: { estado: 'frenado', msg: '', proyecto: 'https://labs.google/fx/es/tools/flow/project/C6' } };
    let S = mkS(ini);
    const r1 = await CF.cargarCola(S, { cola: TANDA, pieza: 'c1', origen: 'puente', estado: {} });
    F(r1.ok && !/se conserva/.test(r1.aviso || '') && (r1.aviso || '').includes(p04), 'aviso al pasar a c1: no dice exacto qué pasa con P04 (a medias): ' + (r1.aviso || r1.error));
    const r2 = await CF.cargarCola(S, { cola: TANDA, pieza: 'c1', origen: 'puente', estado: {}, reemplazar: true });
    F(!r2.ok && (r2.error || '').includes(p04) && /A MEDIAS/.test(r2.error || ''), '--reemplazar desde el puente soltó P04 a medias (imagen elegida, video por el límite): ' + JSON.stringify(r2).slice(0, 200));
    F(JSON.stringify(S.st.prog[p04]) === JSON.stringify(prog[p04]), 'P04 cambió: ' + String(JSON.stringify(S.st.prog[p04] || null)).slice(0, 160));
    // otra tanda / una pegada encima, desde el puente: tampoco
    const r3 = await CF.cargarCola(S, { cola: { ...TANDA, tanda: 'H98' }, pieza: 'c1', origen: 'puente', estado: {} });
    F(!r3.ok && /A MEDIAS/.test(r3.error || ''), 'otra tanda soltó P04 a medias: ' + JSON.stringify(r3).slice(0, 160));
    const r4 = await pegar(S, BLOQUES('box', 1), { reemplazar: true });
    F(!r4.ok && /A MEDIAS/.test(r4.error || ''), 'una pegada con --reemplazar soltó P04 a medias: ' + JSON.stringify(r4).slice(0, 160));
    const r5 = await pegar(S, BLOQUES('box', 1));
    F(!r5.ok && r5.pedirReemplazo && /A MEDIAS/.test(r5.error || '') && /1 listo en Flow/.test(r5.error || ''), 'el «¿La reemplazo?» del panel no dice qué se pierde: ' + JSON.stringify(r5).slice(0, 200));
    // el PANEL (Leandro ya leyó qué se pierde y confirmó) sí puede
    S = mkS(ini);
    const r6 = await CF.cargarCola(S, { cola: TANDA, pieza: 'c1', origen: 'panel', estado: {}, reemplazar: true });
    F(r6.ok, 'el panel no pudo reemplazar: ' + JSON.stringify(r6).slice(0, 160));
    // control (F2a): sin nada a medias, --reemplazar pasa y el listo en Flow se conserva
    const ini2 = clon(ini);
    ini2.prog[p04] = { estado: 'en disco', k0: 3 };
    S = mkS(ini2);
    const r7 = await CF.cargarCola(S, { cola: TANDA, pieza: 'c1', origen: 'puente', estado: {}, reemplazar: true });
    F(r7.ok && (r7.conservados || []).includes('c6-P01-x'), 'sin nada a medias, --reemplazar no pasó o perdió el listo en Flow: ' + JSON.stringify(r7).slice(0, 200));
    return 'traba ' + !r2.ok + ' · panel ' + r6.ok + ' · control ' + r7.ok;
  },

  // H4 (O3 #4): `cola --estado` trae {estado:'en flow', en_flow} de un manifiesto → «hecho» + en_flow (no se regenera, no «en disco»)
  async 'g2-estado-en-flow'(F) {
    const S = mkS({});
    const prog = { 'c6-P02-x': { estado: 'pendiente', g_img: { tipo: 'imagen', completo: true, n: 3 } }, 'c6-P03-x': { estado: 'pendiente', en_flow_antes: [EF(2)] } };
    S.st.cola = { origen: 'cola', tanda: 'H99', corrida: 'x', piezas: {}, items: TANDA.items.map((i) => ({ ...i })) };
    S.st.prog = prog;
    const est = { 'c6-P01-x': { estado: 'en flow', en_flow: EF(3) }, 'c6-P02-x': { estado: 'en flow', en_flow: EF(3) }, 'c6-P03-x': { estado: 'en flow', en_flow: EF(3) },
      'c6-P04-x': { estado: 'bajado', variantes: ['Downloads/H99/ad6/_variantes/c6-P04-x__v2.mp4'] } };
    const r = await CF.cargarCola(S, { cola: TANDA, pieza: 'c6', origen: 'puente', estado: est });
    const p1 = S.st.prog['c6-P01-x'] || {};
    F(r.ok && p1.estado === 'hecho' && p1.en_flow && p1.en_flow.n === 3 && !CF.SALTEAR.includes('en flow'), 'P01 (manifiesto en_flow, sin archivos): quedó ' + JSON.stringify(p1));
    F((r.en_flow || []).length === 1, 'la respuesta no cuenta los listos en Flow: ' + JSON.stringify(r).slice(0, 200));
    F((S.st.prog['c6-P02-x'] || {}).estado === 'pendiente' && !(S.st.prog['c6-P02-x'] || {}).en_flow, 'P02 (con su imagen lista) lo pisó el manifiesto');
    F((S.st.prog['c6-P03-x'] || {}).estado === 'pendiente', 'P03 (Leandro lo volvió a pendiente) lo pisó el manifiesto');
    F((S.st.prog['c6-P04-x'] || {}).estado === 'en disco' && r.enDisco === 1, 'bajado → en disco se rompió');
    return 'P01 ' + p1.estado + ' · en_flow ' + (r.en_flow || []).length;
  },

  // H5 (O2 #3): `reintentar <id> --todo` del puente sobre un listo en Flow lo generaba de nuevo y borraba sus huellas
  async 'g2-reintentar-todo'(F) {
    const it = { id: 'bf-01-x', pieza: 'P', carpeta: 'P', tipo: 'video_broll', prompt_imagen: 'a', prompt_video: 'b' };
    const ini = { cola: { origen: 'pegado', tanda: '', corrida: 'x', items: [it] }, prog: { 'bf-01-x': hechoEnFlow() } };
    let S = mkS(ini);
    const r1 = await CF.reintentar(S, { items: ['bf-01-x'], todo: true, origen: 'puente' });
    F(!(r1.reintentar || []).includes('bf-01-x') && /--de-nuevo/.test((r1.no || []).join(' ')), '--todo del puente sobre un listo en Flow: ' + JSON.stringify(r1).slice(0, 200));
    F(S.st.prog['bf-01-x'].estado === 'hecho' && !!S.st.prog['bf-01-x'].en_flow, 'el listo en Flow cambió');
    const r2 = await CF.reintentar(S, { items: ['bf-01-x'], todo: true, de_nuevo: true, origen: 'puente' });
    const q = S.st.prog['bf-01-x'];
    F((r2.reintentar || []).includes('bf-01-x') && !q.en_flow && (q.en_flow_antes || []).length === 1 && q.en_flow_antes[0].n === 3, '--todo --de-nuevo: ' + JSON.stringify(q).slice(0, 200));
    S = mkS(ini);
    const r3 = await CF.alternar(S, 'bf-01-x', 'puente');
    F(!r3.ok && !/--todo`/.test(r3.error || '') && /Leandro/.test(r3.error || ''), 'el rechazo de alternar recomienda `--todo` sin --de-nuevo: ' + (r3.error || ''));
    const r4 = await CF.alternar(S, 'bf-01-x', 'panel');
    F(r4.ok && (S.st.prog['bf-01-x'].en_flow_antes || []).length === 1, 'alternar del panel borró el rastro de lo que está en Flow: ' + JSON.stringify(S.st.prog['bf-01-x']));
    // (fusión G, revisión RC F1) SIN --todo tampoco se toca (antes «conservaba lo generado»; uno repuesto del manifiesto no tiene nada que conservar)
    S = mkS(ini);
    const r5 = await CF.reintentar(S, { items: ['bf-01-x'], origen: 'puente' });
    F(!(r5.reintentar || []).includes('bf-01-x') && /--de-nuevo/.test((r5.no || []).join(' ')) && S.st.prog['bf-01-x'].estado === 'hecho' && !!S.st.prog['bf-01-x'].en_flow, 'reintentar sin --todo del puente sobre un listo en Flow: ' + JSON.stringify(r5).slice(0, 200));
    return 'sin de_nuevo ' + !(r1.reintentar || []).length + ' · con de_nuevo ' + (r2.reintentar || []).length;
  },

  // la FOUNDER REAL (storage exportado del Chrome de Leandro) toda «listo en Flow» → cola H29 c6 → volver a pegarla
  async 'g2-vivo-founder'(F) {
    const vivo = JSON.parse(fs.readFileSync(VIVO, 'utf8')).store;
    const bf = vivo.cola.items.map((i) => i.id);
    const S = mkS({ ...vivo, prog: Object.fromEntries(bf.map((id) => [id, hechoEnFlow()])) });
    const r1 = await CF.cargarCola(S, { cola: TANDA, pieza: 'c6', origen: 'puente', estado: {} });
    F(!r1.ok && /reemplaz/i.test(r1.error || '') && new RegExp(bf.length + ' listos en Flow').test(r1.error || ''), 'FOUNDER hecha en Flow: ' + JSON.stringify(r1).slice(0, 200));
    const r2 = await CF.cargarCola(S, { cola: TANDA, pieza: 'c6', origen: 'puente', estado: {}, reemplazar: true });
    const g = ((S.st.enFlowGuardado || {})['(pegado)']) || {};
    F(r2.ok && Object.keys(g).length === bf.length, '--reemplazar: anotados ' + Object.keys(g).length + ' de ' + bf.length);
    // volver a PEGAR los mismos bloques (se pegaron en tandas por «producto»: se repiten igual) → se reponen, no se piden de nuevo
    let rep = 0;
    for (const prod of [...new Set(vivo.cola.items.map((i) => i.producto))]) {
      const its = vivo.cola.items.filter((i) => i.producto === prod);
      const txt = its.map((i) => (i.titulo ? i.titulo + '\n' : '') + 'Nanobanana Pro: ' + i.prompt_imagen + '\nVeo 3.1: ' + i.prompt_video + (i.dur ? ' ' + i.dur + 's' : '')).join('\n\n');
      const r = await CF.cargarPegado(S, { tipo: 'broll', texto: txt, carpeta: vivo.cola.items[0].carpeta, producto: prod, modeloImagen: its[0].modelo_imagen, origen: 'puente', reemplazar: true });
      F(r.ok, 'volver a pegar (' + prod + '): ' + JSON.stringify(r).slice(0, 160));
      rep += (r.conservados || []).length;
    }
    F(rep === bf.length, 'volver a pegar la FOUNDER real: ' + rep + ' de ' + bf.length + ' repuestos (el resto se generaría de nuevo)');
    return 'traba ' + !r1.ok + ' · anotados ' + Object.keys(g).length + ' · repuestos ' + rep;
  },
};

(async () => {
  const todos = Object.keys(E).filter((k) => k !== 'g2-vivo-founder' || VIVO);
  const escs = MODO === 'todos' ? todos : MODO.split(',');
  let malos = 0;
  for (const esc of escs) {
    const fallas = [];
    let res = '';
    try {
      if (!E[esc]) throw new Error('escenario desconocido: ' + esc);
      res = await E[esc]((c, que) => { if (!c) fallas.push(que); });
    } catch (e) {
      fallas.push('EXCEPCIÓN ' + (e && e.stack ? e.stack.split('\n').slice(0, 3).join(' | ') : e));
    }
    if (fallas.length) malos++;
    console.log('VEREDICTO ' + esc + ' ' + (fallas.length ? 'FALLA · ' + res + '\n  - ' + fallas.join('\n  - ') : 'OK · ' + res));
  }
  process.exit(malos ? 1 : 0);
})();
