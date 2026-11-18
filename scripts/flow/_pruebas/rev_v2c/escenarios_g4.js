// ---------------- escenarios G4 (28-10, cola-flow 0.6.1): un alternar / reintentar que entra a PEDIDOS cuando la corrida ya no
// los va a aplicar (el único aplicarPedidos() está DENTRO del bucle) tiene que recibir respuesta SIEMPRE, y comportarse como si
// hubiera llegado un instante después con la corrida terminada (corriendo=false): ni colgado ni guardado para el PRÓXIMO arranque.
// La ventana se FUERZA (determinista): el S.set del content que escribe run.estado 'terminado' / 'frenado' tarda 2,5 s en
// resolver (el storage ya lo dice, la pestaña sigue con corriendo=true), o el pedido y la excepción salen en el MISMO tick.
//   g4-alternar-al-terminar     fin normal (el rojo de V-final: rechazoadv-doble-rechazo, content alternar tras «terminado»)
//   g4-reintentar-al-terminar   ídem con reintentar (puente y panel)
//   g4-pedido-y-frenar          excepción en el bucle (Frenar = Stop) con el pedido ya encolado: nunca llega a aplicarPedidos()
//   g4-pedido-y-desafio         freno de CUENTA (desafío a la vista): pedido en la ventana de «frenado»; nada sale a Flow
//   g4-pedido-y-cambio-pagina   excepción sin `parar` (cambió la página) con el pedido ya encolado
// Mismo arnés (arnes_v2c.js); se corren con maqueta_g4.js. FALLA = hallazgo abierto (en la base cuelgan: «SIN RESPUESTA»).
const TOPE_MS = 15e3;
const conTope = (p, ms) => Promise.race([p, esperar(ms || TOPE_MS).then(() => 'COLGADO')]);
const cmd = (tipo, extra) => aContenido({ type: 'cmd', tipo, ...(extra || {}) });
const ping = () => cmd('ping');
const J = (x) => JSON.stringify(x);
// el S.set del CONTENT que escribe run.estado = `est` resuelve `ms` después (una sola vez): el storage ya dice `est`, la pestaña todavía no salió
function atrasarEstado(est, ms) {
  const L = W.__chromeInst.storage.local;
  const set0 = L.set.bind(L);
  let hecho = false;
  L.set = (o) => {
    const p = set0(o);
    if (!hecho && o && o.run && o.run.estado === est) { hecho = true; NOTAS.push(seg() + ' VENTANA abierta: setRun «' + est + '» tarda ' + ms + ' ms'); return p.then(() => esperar(ms)); }
    return p;
  };
}
async function ventanaAbierta(que) {   // la prueba sólo vale si el pedido entra con corriendo=true
  const pg = await conTope(ping(), 5000);
  return chequeo(pg && pg !== 'COLGADO' && pg.corriendo === true, que + ': la ventana NO estaba abierta (ping ' + J(pg) + '): la prueba no prueba nada');
}
async function terminoDelTodo(que) {   // la pestaña salió del todo (corriendo=false)
  const t = Date.now();
  let pg = null;
  while (Date.now() - t < 20e3) { pg = await conTope(ping(), 3000); if (pg && pg.corriendo === false) return true; await esperar(200); }
  chequeo(false, que + ': la pestaña sigue con corriendo=true (' + J(pg) + ')');
  return false;
}

const E = {
  async 'g4-alternar-al-terminar'() {   // el rojo de V-final, forzado: rechazoadv-doble-rechazo líneas 174-179 con la ventana abierta
    await cargar({ ugc: 3 });
    const [u1, u2] = items();
    let c = 0;
    FLOW.alEnviar = (g, info) => (info.prompt === u1.prompt_video && ++c <= 2 ? { rechazo: true } : null);
    atrasarEstado('terminado', 2500);
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado 1');
    chequeo(prog(u1.id).rechazo, 'u1 no rechazado');
    await ventanaAbierta('alternar');
    const t0 = Date.now();
    // u1 (rechazado, sin origen = como el de rechazoadv) y u2 (hecho, desde el puente: vuelve a pendiente)
    const [r1, r2] = await Promise.all([conTope(cmd('alternar', { item: u1.id })), conTope(cmd('alternar', { item: u2.id, origen: 'puente' }))]);
    const seg1 = ((Date.now() - t0) / 1000).toFixed(1);
    chequeo(r1 !== 'COLGADO', 'content alternar ' + u1.id + ' en la ventana: SIN RESPUESTA en ' + TOPE_MS / 1000 + ' s (colgado)');
    chequeo(r2 !== 'COLGADO', 'content alternar ' + u2.id + ' (puente) en la ventana: SIN RESPUESTA en ' + TOPE_MS / 1000 + ' s (colgado)');
    chequeo(r1 && !r1.ok && /rechaz/.test(r1.error || ''), 'content alternar sin origen (rechazado): ' + J(r1));
    chequeo(r2 && r2.ok && r2.estado === 'pendiente', 'alternar ' + u2.id + ' (hecho) debía volverlo a pendiente: ' + J(r2));
    chequeo(prog(u2.id).estado !== 'hecho', 'el alternar de ' + u2.id + ' no se APLICÓ al contestar (quedó para el próximo arranque): ' + J(prog(u2.id)).slice(0, 120));
    await terminoDelTodo('alternar');
    // el MISMO pedido un instante después (corriendo=false): la misma respuesta
    const r1b = await conTope(cmd('alternar', { item: u1.id }));
    chequeo(J(r1b) === J(r1), 'en la ventana ≠ con la corrida terminada: ' + J(r1) + ' vs ' + J(r1b));
    const r2b = await conTope(cmd('alternar', { item: u2.id, origen: 'puente' }));
    chequeo(r2b && r2b.ok && r2b.estado === 'saltear', '2.º alternar de ' + u2.id + ' (pendiente → saltear): ' + J(r2b));
    // un arranque nuevo NO aplica nada viejo: u2 sigue salteado y no se reenvía
    const n2 = envDe(u2, true);
    const r = await panel('seguir');
    chequeo(r && r.ok, 'seguir: ' + J(r));
    await esperar(1500);
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 60e3, 'terminado 2');
    await terminoDelTodo('seguir');
    chequeo(['saltear', 'salteado'].includes(prog(u2.id).estado) && envDe(u2, true) === n2, 'el arranque nuevo tocó a ' + u2.id + ' (pedido viejo aplicado tarde): ' + prog(u2.id).estado + ' · envíos ' + n2 + ' → ' + envDe(u2, true));
    return 'respuestas en ' + seg1 + ' s · ' + J(r1).slice(0, 70) + ' · ' + u2.id + ' ' + r2.estado + ' → ' + r2b.estado;
  },
  async 'g4-reintentar-al-terminar'() {
    await cargar({ ugc: 2 });
    const [u1] = items();
    let c = 0;
    FLOW.alEnviar = (g, info) => (info.prompt === u1.prompt_video && ++c <= 1 ? { rechazo: true } : null);
    atrasarEstado('terminado', 2500);
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado 1');
    chequeo(prog(u1.id).rechazo, 'u1 no rechazado');
    await ventanaAbierta('reintentar');
    const [rp, rl] = await Promise.all([conTope(cmd('reintentar', { items: [u1.id], origen: 'puente' })), conTope(cmd('reintentar', { items: [u1.id], origen: 'panel' }))]);
    chequeo(rp !== 'COLGADO', 'reintentar del PUENTE en la ventana: SIN RESPUESTA en ' + TOPE_MS / 1000 + ' s (colgado)');
    chequeo(rl !== 'COLGADO', 'reintentar del PANEL en la ventana: SIN RESPUESTA en ' + TOPE_MS / 1000 + ' s (colgado)');
    chequeo(rp && !(rp.reintentar || []).length && /rechazado/.test(J(rp.no || rp.error || '')), 'reintentar del puente sobre el rechazado: ' + J(rp));
    chequeo(rl && rl.ok && (rl.reintentar || []).join() === u1.id, 'reintentar del panel: ' + J(rl));
    chequeo(!prog(u1.id).rechazo && !prog(u1.id).estado, 'el reintentar del panel no se APLICÓ al contestar: ' + J(prog(u1.id)).slice(0, 120));
    await terminoDelTodo('reintentar');
    // el del puente, un instante después y sobre el MISMO estado (rechazado otra vez a mano): misma respuesta
    const P = store.prog; P[u1.id] = { ...(P[u1.id] || {}), estado: 'error', rechazo: true, error: 'Flow lo rechazó' };
    await S.set({ prog: P });
    const rp2 = await conTope(cmd('reintentar', { items: [u1.id], origen: 'puente' }));
    chequeo(J(rp2) === J(rp), 'en la ventana ≠ con la corrida terminada: ' + J(rp) + ' vs ' + J(rp2));
    return 'puente ' + J(rp).slice(0, 80) + ' · panel ' + J(rl).slice(0, 60);
  },
  async 'g4-pedido-y-frenar'() {   // el pedido ENCOLADO y el Frenar en el mismo tick: el bucle tira Stop en su próximo gate(), antes de aplicarPedidos()
    await cargar({ ugc: 3, aLaVez: 1 });
    const [u1, , u3] = items();
    FLOW.alEnviar = (g, info) => (info.video ? { dura: 25000 } : null);
    await panel('empezar');
    await hasta(() => !!(prog(u1.id).g_vid || {}).clic, 60e3, 'u1 enviado');
    await esperar(1500);
    await ventanaAbierta('frenar');
    const nEnv = ENVIOS.length;
    const pa = conTope(cmd('alternar', { item: u3.id, origen: 'puente' }));
    const pf = cmd('frenar');
    const [ra, rf] = await Promise.all([pa, pf]);
    chequeo(rf && rf.ok, 'frenar: ' + J(rf));
    chequeo(ra !== 'COLGADO', 'alternar encolado y Frenar: SIN RESPUESTA en ' + TOPE_MS / 1000 + ' s (colgado)');
    chequeo(ra && ra.ok && ra.estado === 'saltear', 'alternar de ' + u3.id + ' (pendiente → saltear): ' + J(ra));
    await hasta(() => estado() === 'frenado', 20e3, 'frenado');
    chequeo(prog(u3.id).estado === 'saltear', u3.id + ' no quedó salteado al contestar (quedó para el próximo arranque): ' + J(prog(u3.id)).slice(0, 120));
    await terminoDelTodo('frenar');
    await esperar(1500);
    chequeo(ENVIOS.length === nEnv, 'salió algo a Flow después del Frenar: ' + (ENVIOS.length - nEnv));
    return 'alternar → ' + J(ra).slice(0, 80) + ' · estado ' + estado();
  },
  async 'g4-pedido-y-desafio'() {   // desafío de cuenta: el pedido entra en la ventana de «frenado» (setRun tarda): contesta y NADA sale
    await cargar({ ugc: 3, aLaVez: 1 });
    const [u1, , u3] = items();
    FLOW.alEnviar = (g, info) => (info.video ? { dura: 25000 } : null);
    await panel('empezar');
    await hasta(() => !!(prog(u1.id).g_vid || {}).clic, 60e3, 'u1 enviado');
    await esperar(1000);
    atrasarEstado('frenado', 2500);
    const a = aviso('status', 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.');
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, 'freno de cuenta');
    await ventanaAbierta('desafío');
    const ra = await conTope(cmd('alternar', { item: u3.id, origen: 'puente' }));
    chequeo(ra !== 'COLGADO', 'alternar en la ventana del freno de cuenta: SIN RESPUESTA en ' + TOPE_MS / 1000 + ' s (colgado)');
    chequeo(ra && ra.ok && ra.estado === 'saltear', 'alternar de ' + u3.id + ' (pendiente, no dudoso) con el freno: ' + J(ra));
    await terminoDelTodo('desafío');
    await esperar(1500);
    quietoTras(a, 'desafío');
    chequeo(!!store.frenoCuenta && estado() === 'frenado', 'el freno de cuenta se levantó: ' + estado() + ' ' + J(store.frenoCuenta || null).slice(0, 80));
    return 'alternar → ' + J(ra).slice(0, 80) + ' · ' + estado() + ' · frenoCuenta ' + !!store.frenoCuenta;
  },
  async 'g4-pedido-y-cambio-pagina'() {   // excepción SIN `parar` (gate: «Cambió la página») con el pedido ya encolado
    await cargar({ ugc: 3, aLaVez: 1 });
    const [u1, , u3] = items();
    FLOW.alEnviar = (g, info) => (info.video ? { dura: 25000 } : null);
    await panel('empezar');
    await hasta(() => !!(prog(u1.id).g_vid || {}).clic, 60e3, 'u1 enviado');
    await esperar(1500);
    await ventanaAbierta('cambio de página');
    const nEnv = ENVIOS.length;
    const pa = conTope(cmd('alternar', { item: u3.id, origen: 'puente' }));
    W.history.pushState({}, '', '/project/otro-proyecto');
    NOTAS.push(seg() + ' CAMBIÓ LA URL');
    const ra = await pa;
    chequeo(ra !== 'COLGADO', 'alternar encolado y cambio de página: SIN RESPUESTA en ' + TOPE_MS / 1000 + ' s (colgado)');
    chequeo(ra && ra.ok && ra.estado === 'saltear', 'alternar de ' + u3.id + ': ' + J(ra));
    await hasta(() => estado() === 'frenado' && /Cambió la página/.test(run().msg || ''), 20e3, 'frenado por cambio de página');
    chequeo(prog(u3.id).estado === 'saltear', u3.id + ' no quedó salteado al contestar: ' + J(prog(u3.id)).slice(0, 120));
    await terminoDelTodo('cambio de página');
    chequeo(ENVIOS.length === nEnv, 'salió algo a Flow después del cambio de página: ' + (ENVIOS.length - nEnv));
    return 'alternar → ' + J(ra).slice(0, 80) + ' · ' + String(run().msg || '').slice(0, 50);
  },
};

(async () => {
  let resumen = '';
  try {
    if (!E[MODO]) throw new Error('escenario desconocido: ' + MODO);
    CF = require(EXT + 'comun.js');
    store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0] };
    arrancarSW(); nuevaInstancia(); await esperar(400);
    resumen = await E[MODO]();
    chequeo(!NOTAS.some((x) => /NO REAL/.test(x)), 'clic no real');
  } catch (e) {
    FALLAS.push('EXCEPCIÓN ' + (e && e.stack));
  }
  if (FALLAS.length) {
    console.log('LOG\n  ' + (store.log || []).slice(-30).join('\n  '));
    console.log('NOTAS ' + NOTAS.join(' | ').slice(0, 1200));
  }
  console.log(`VEREDICTO ${MODO} ${FALLAS.length ? 'FALLA' : 'OK'} · ${resumen || ''}` + (FALLAS.length ? '\n  - ' + [...new Set(FALLAS)].slice(0, 10).join('\n  - ') : ''));
  process.exit(0);
})();
