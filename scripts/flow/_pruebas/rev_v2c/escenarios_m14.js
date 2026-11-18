// ---------------- escenarios del grupo «m14» (Cola Flow 0.7.2.14, coordinador 06-11): lo nuevo de la 0.7.2.14
//   G (prudencia al PRIMER «actividad inusual»: FRENO TOTAL, inusual_freno_total = true, el default; el arnés lo apaga para los
//      grupos viejos y acá se vuelve a prender)
//     m14-inusual-freno: el inusual en un envío con OTRO en vuelo → ni sonda, ni reintento, ni enfriada: nada sale en 5 s; pausa (0.7.2.15:
//       ya no sólo panel) con el aviso «FRENO TOTAL» (id fijo); lo que ya generaba se baja en la pausa; inuRun.espera 'freno'; el Seguir
//       del PUENTE (0.7.2.15, Leandro «También Claude») la destraba (el ítem del inusual se manda de nuevo) y la lista termina
//     m14-inusual-cuenta: tras el inusual (y el Seguir del panel), el saldo pide cambiar de cuenta → NO cambia sola: pausa «no cambio de
//       cuenta sola» (no sólo panel, con su aviso; inuRun.espera 'cuenta'); el Seguir del PUENTE autoriza UN cambio (pasa a /u/1/)
//     m14-inusual-2h: (0.7.2.15, Leandro «Freno + 2 h») un inusual de hace 1 h 55 min frena el cambio de cuenta; uno de hace 2 h 05 min
//       ya no (cambia sola a /u/1/ y el inuRun vencido se borra)
//   E (la pausa entre envíos contada desde que el ítem PUEDE salir, nunca 0 porque ya pasó tiempo)
//     m14-pausa-cupo-tarde: a la vez 1, pausa 3 s, cada imagen tarda 7 s: el cupo se abre tarde y cada envío espera igual su pausa
//       entera (tramo «pausa» ≥ 2,9 s; entre dos clics ≥ 3 s). Con H5 (desde el último clic) el 2.º y el 3.º salían sin pausa
//   A (mandar_oculta = false, el default: con la pestaña de Flow oculta no sale NADA nuevo)
//     m14-oculta-retiene: se oculta tras el clic de R1 → R1 llega, toma su ❤ y termina oculto; R2 NO sale; UNA línea «⏸ …» y el
//       estado la dice; al volver a la vista sigue sola (sin Seguir), con «▶ volvió …»
//     m14-oculta-vuelve: poll_s 5; dos veces oculta / a la vista: cada vez su «⏸» y su «▶», y lo nuevo arranca enseguida al volver
//       (la espera de la vuelta principal se despierta: no espera los 5 s)
//     m14-oculta-armando: se oculta mientras se escribe el prompt de A2 → A2 vuelve a la cola ANTES del clic (no salió nada, sin
//       dudoso); al volver sale una vez
//   B (✗ P03-IMG del 06-11: «No aparece el panel de ajustes»)
//     m14-ajustes-reintento: el 1.er clic en el botón de ajustes se pierde → UN 2.º clic (con su renglón) y la lista termina
//     m14-oculta-sonda: el límite en la única cuenta (la máquina T3, corto de 4 s): oculta en el corto → la SONDA no sale oculta;
//       al volver sale y la lista termina
// Sobre el arnés de siempre (arnes_v2c.js); los de cuentas sobre la Flow MULTICUENTA (como escenarios_bloqueo.js). Sin puerto.
// NADA de Chrome, perfiles ni extensiones de verdad: todo es la página falsa de jsdom.
if (/^m14-inusual-/.test(MODO)) V2J.inusual_freno_total = true;   // G: el default de selectores-v2.json (el arnés lo apaga)
if (/^m14-(pausa|oculta-(retiene|vuelve|armando))/.test(MODO)) BAJAR_IMG_EN_ARRANQUE = false;   // «bajar imágenes» como viene: APAGADO
if (MODO === 'm14-oculta-vuelve') SELJ.tiempos.poll_s = 5;   // la espera de la vuelta principal como la de verdad (5 s)
if (MODO === 'm14-oculta-sonda') V2J.bloqueo_cortos_s = [4, 4, 4];   // el corto se distingue de «no salió la sonda»

const LOG = () => (store.log || []).map((l) => String(l).replace(/^\d\d:\d\d:\d\d /, ''));
const logTiene = (re) => LOG().some((l) => re.test(l));
const idxLog = (re) => LOG().findIndex((l) => re.test(l));
const ultimas = (n) => LOG().slice(-(n || 8)).join(' | ').slice(0, 1400);
const fin = () => ['terminado', 'pausa', 'frenado', 'error'].includes(estado()) || (estado() === 'espera' && /^Dudoso/.test(run().msg || ''));
const MSG_OC = '⏸ Chrome minimizado / pestaña de Flow detrás: no mando nada nuevo hasta que la mires';
const nOc = () => LOG().filter((l) => l === MSG_OC).length;
const RE_VUELVE = /^▶ volvió la pestaña de Flow a la vista: sigo \(lo nuevo sale tras la pausa entre envíos\)$/;
const nVuelve = () => LOG().filter((l) => RE_VUELVE.test(l)).length;
const deItem = (prompt) => items().find((i) => i.prompt_video === prompt || i.prompt_imagen === prompt) || null;
const enviosDe = (id, video) => ENVIOS.filter((e) => (deItem(e.prompt) || {}).id === id && (video === undefined || e.video === video));
const mp4 = () => BAJADO.filter((b) => /\.mp4$/.test(b.final));
const navsCuenta = () => NAVS.filter((n) => /\/u\/\d+\//.test(new URL(n.url).pathname + '/'));
const prom = (e) => String(e.prompt || '').slice(0, 24);

// ---- la Flow multicuenta (copia de escenarios_bloqueo.js: este archivo se une sólo con el arnés)
const CU = ['leannnroldan@gmail.com', 'leaaroldan@gmail.com', 'lean.rldn@gmail.com', 'kojicobeauty@gmail.com'];
const PROY = ['25c52755-2314-493b-8349-f910aa55fc9d', '3a1f0c2e-7b4d-4e8a-9c61-0d2e5f7a8b90', '4b2e1d3f-8c5e-4f9b-8d72-1e3f6a8b9c01', '5c3f2e4a-9d6f-4a0c-9e83-2f4a7b9c0d12'];
const PAGA = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Veo 3.1 - Lite [Lower Priority]', 'Omni 1.1 Flash'];
const PAGA_SIN_LP = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Omni 1.1 Flash'];
const SOLO_VEO = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Veo 3.1 - Quality'];
function perfil(cambios = {}) {
  const P = [
    { email: CU[0], nombre: 'Leandro', lang: 'es', saldo: 500, renueva: '20:42', vid: PAGA_SIN_LP },
    { email: CU[1], nombre: 'Lea', lang: 'es-419', saldo: 50, renueva: '08:42', vid: PAGA },
    { email: CU[2], nombre: 'Lean', lang: 'es-419', ignoraHl: true, saldo: 0, renueva: '19:10', vid: SOLO_VEO, gratis: true },
    { email: CU[3], nombre: 'Koji', lang: 'es', saldo: 7, renueva: '06:05', vid: PAGA_SIN_LP },
  ];
  for (const [i, c] of Object.entries(cambios)) Object.assign(P[i], c);
  return P;
}
async function montar(pf, cfg) {
  MULTI.perfil = pf;
  FLOW.alNavegar = (url) => navegarA(url);
  dom.reconfigure({ url: 'https://flow.google.com/project/' + PROY[0] });
  pintarPagina();
  store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0], cuentas: CU.slice(), proyectos: Object.fromEntries(CU.map((e, i) => [e, PROY[i]])), ...(cfg || {}) };
  arrancarSW();
  nuevaInstancia();
  await esperar(400);
}
const U0 = 'leannnroldan';
const NID0 = 'colaflow-bloqueo-' + U0;
const INUS = ['Failed', 'We noticed some unusual activity. Please try again later.'];
const LIMN = ['Failed', 'Alcanzaste el límite de uso. Inténtalo más tarde.'];
const sinFreno = (que) => {   // el inusual NUNCA es freno de cuenta (eso es el desafío de Google: otra cosa)
  chequeo(!store.frenoCuenta, que + ': quedó un FRENO DE CUENTA: ' + JSON.stringify(store.frenoCuenta || null));
  chequeo(!AVISOS.some((a) => a.id === 'colaflow-cuenta'), que + ': salió el aviso de FRENO DE CUENTA');
};
const TENV = {};   // g → Date.now() del clic
function planPorItem(fn) {
  const veces = {};
  FLOW.alEnviar = (g, info) => {
    TENV[g] = Date.now();
    const it = deItem(info.prompt);
    const k = (it ? it.id : '?') + (info.video ? ':v' : ':i');
    veces[k] = (veces[k] || 0) + 1;
    return (it && fn(it, veces[k], info)) || null;
  };
}
const RE_FRENO = /^🛑 Flow avisa actividad inusual en leannnroldan: FRENO TOTAL\. No mando nada más en ninguna cuenta ni cambio de cuenta/;
// lo que la máquina T3 hubiera hecho (cualquiera de estos = no hubo freno total)
const RE_T3 = /SONDA de la actividad inusual|reintento 1 de 3 a las|enfriada 1 de 3/;

// ---- la página simple (como escenarios_m13.js)
async function colaM14(tanda, its, extra, aLaVez) {
  const cola = { tanda, piezas: { m14: {} }, items: its.map((x) => ({ pieza: 'm14', carpeta: 'm14', tipo: 'imagen', ...x })), ...(extra || {}) };
  const r = await puente('cargar_cola', { cola, reemplazar: true });
  chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
  await CF.ajustarCfg(S, { a_la_vez: aLaVez || 1 });
  return its.map((x) => items().find((i) => i.id === x.id));
}
const P_1 = 'Plano detalle de un reloj despertador que marca las tres de la mañana sobre una mesa de luz.';
const P_2 = 'Vaso de agua con hielo sobre una mesa de madera, luz de la mañana.';
const P_3 = 'Mujer de 50 años sentada en la cama de noche, se tapa un oído con la mano, gesto cansado.';
const clicDe = (id) => ((prog(id) || {}).g_img || {}).clicMs || null;
const pausaDe = (id) => { const A = ((prog(id) || {}).g_img || {}).armado; return A ? ((A.tramos.find((t) => t.que === 'pausa') || {}).ms ?? null) : null; };
// el 1.er momento en que se escribió cada prompt (la caja ProseMirror de la Flow falsa)
const ESCRITO = {};
function anotarEscritos(extra) {
  FLOW.alEscribir = (val, n) => { if (ESCRITO[val] == null) ESCRITO[val] = Date.now(); if (extra) extra(val, n); };
}
// ocultar la pestaña JUSTO después del clic de envío de ese prompt (el clic ya salió a la vista)
function ocultarTrasClic(prompts, tic) {
  const hecho = new Set();
  FLOW.alEnviar = (g, info) => {
    if (prompts.includes(info.prompt) && !hecho.has(info.prompt)) { hecho.add(info.prompt); setTimeout(() => pestanaOculta(true, tic || 1000), 20); }
    return null;
  };
}

const E = {
  // ============ G ============
  async 'm14-inusual-freno'() {
    await montar(perfil(), { avisos: false });
    await cargar({ ugc: 3, aLaVez: 2 });
    const [i1, i2, i3] = items();
    planPorItem((it, vez) => (it.id === i1.id && vez === 1 ? { nodos: INUS, dura: 12000 } : it.id === i2.id && vez === 1 ? { dura: 18000 } : null));
    await panel('empezar');
    if (!(await hasta(() => logTiene(RE_FRENO), 150e3, 'el «🛑 … FRENO TOTAL»'))) return ultimas();
    const tF = Date.now(), n0 = ENVIOS.length;
    chequeo(enviosDe(i2.id).length === 1 && enviosDe(i3.id).length === 0, '(precondición) al llegar el inusual: ' + i2.id + ' ' + enviosDe(i2.id).length + ' envío(s) (esperaba 1, en vuelo) · ' + i3.id + ' ' + enviosDe(i3.id).length);
    await hasta(() => estado() === 'pausa', 5e3, 'la pausa del freno');
    chequeo(estado() === 'pausa' && !run().soloPanel && RE_FRENO.test(run().msg || ''), 'no es la pausa del freno (0.7.2.15: sin «sólo panel»): ' + estado() + ' · soloPanel ' + run().soloPanel + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    chequeo(/Seguís vos desde el panel \(después de mirar Flow\), o Claude avisándote antes( · |$)/.test(run().msg || ''), 'el texto del freno no dice que también sigue Claude: «' + String(run().msg || '').slice(-120) + '»');
    const b = run().bloqueo || {};
    chequeo(b.clase === 'inusual' && b.fase === 'pausa' && b.cuenta === CU[0], 'run.bloqueo: ' + JSON.stringify(b));
    const av = AVISOS.filter((a) => a.id === NID0);
    chequeo(av.length && av[av.length - 1].title === 'Cola Flow: actividad inusual — FRENO TOTAL' && /^En leannnroldan\. No mando nada más \(en ninguna cuenta\) ni cambio de cuenta\. Mirá Flow; seguís vos desde el panel \(o Claude, avisándote antes\)\.$/.test(av[av.length - 1].message || ''),
      'la notificación del freno (id fijo, avisos apagados): ' + JSON.stringify(av.map((a) => [a.title, a.message])));
    // lo que ya generaba se baja en la pausa
    await hasta(() => mp4().some((x) => x.final.includes('/' + i2.id + '__v')) && prog(i2.id).estado === 'hecho', 60e3, i2.id + ' bajado y hecho durante la pausa');
    chequeo(logTiene(/^· aviso de Flow \(inusual\) en /) && !logTiene(/^⚠ Flow avisa actividad inusual/), 'el golpe no fue el del freno (¿T3?): ' + ultimas());
    const quieto = Math.max(0, 6000 - (Date.now() - tF));
    await esperar(quieto);
    chequeo(ENVIOS.length === n0, 'en el freno salió ' + (ENVIOS.length - n0) + ' envío(s) (esperaba 0: ni sonda, ni reintento): ' + ENVIOS.slice(n0).map(prom).join(' · '));
    chequeo(!logTiene(RE_T3), 'la máquina T3 siguió (sonda / reintento / enfriada): ' + LOG().filter((l) => RE_T3.test(l)).join(' | '));
    chequeo(navsCuenta().length === 0 && ENVIOS.every((e) => e.cuenta === CU[0]), 'cambió de cuenta: ' + JSON.stringify(navsCuenta().map((n) => n.url)));
    chequeo(estado() === 'pausa' && prog(i2.id).estado === 'hecho', 'en la pausa: ' + estado() + ' · ' + i2.id + ' ' + prog(i2.id).estado + ' (esperaba hecho: lo que ya generaba termina)');
    chequeo(prog(i1.id).estado === 'pendiente', i1.id + ' no volvió a la cola: ' + JSON.stringify(prog(i1.id)).slice(0, 200));
    chequeo(store.inuRun && store.inuRun.espera === 'freno', 'inuRun.espera en el freno (el puente pide --avisado): ' + JSON.stringify(store.inuRun || null));
    // (0.7.2.15, Leandro «También Claude») el Seguir del PUENTE destraba el freno (que Claude le avise antes lo exige puente_flow.py)
    const r = await puente('seguir');
    chequeo(r && r.ok !== false, 'el Seguir del PUENTE en el freno se rechazó: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado tras el Seguir del puente');
    chequeo(logTiene(/^· Seguir de Claude \(puente\) con el freno total del inusual: sigo \(/), 'sin «· Seguir de Claude (puente) con el freno total …»: ' + ultimas());
    chequeo(enviosDe(i1.id).length === 2 && enviosDe(i2.id).length === 1 && enviosDe(i3.id).length === 1, 'envíos ' + [i1, i2, i3].map((i) => i.id + ' ' + enviosDe(i.id).length).join(' · ') + ' (esperaba 2 · 1 · 1)');
    chequeo(mp4().length === 3 && navsCuenta().length === 0 && !run().bloqueo, 'mp4 ' + mp4().length + ' · navs ' + navsCuenta().length + ' · run.bloqueo ' + JSON.stringify(run().bloqueo || null));
    chequeo(store.inuRun && store.inuRun.cuenta === CU[0] && store.inuRun.permiso === false && !store.inuRun.espera, 'inuRun (el inusual de la corrida, para el cambio de cuenta; espera apagada): ' + JSON.stringify(store.inuRun || null));
    sinFreno('G1');
    return 'freno a ' + (tF - (TENV[(enviosDe(i1.id)[0] || {}).g] || tF)) + ' ms del clic · ' + n0 + ' envíos al frenar, 0 en ' + ((Date.now() - tF) / 1000).toFixed(0) + ' s de pausa · ' + i2.id + ' bajó en la pausa · Seguir del puente → terminado';
  },
  async 'm14-inusual-cuenta'() {
    await montar(perfil({ 0: { saldo: 8 }, 1: { saldo: 500 } }), { cuentas: [CU[0], CU[1]] });
    await cargar({ ugc: 1, aLaVez: 1 });
    const [i1] = items();
    planPorItem((it, vez, info) => (info.cuenta === CU[0] ? { nodos: INUS, dura: 1500 } : null));
    await panel('empezar');
    if (!(await hasta(() => logTiene(RE_FRENO) && estado() === 'pausa', 120e3, 'el freno total'))) return ultimas();
    const n0 = ENVIOS.length;
    await esperar(2500);
    chequeo(ENVIOS.length === n0 && navsCuenta().length === 0, 'en el freno: envíos ' + n0 + '→' + ENVIOS.length + ' · navs ' + navsCuenta().length);
    await panel('seguir');   // Leandro miró Flow: sigue → el ítem no se paga en A0 → pide cambiar de cuenta
    if (!(await hasta(() => estado() === 'pausa' && /no cambio de cuenta sola/.test(run().msg || ''), 60e3, 'la pausa «no cambio de cuenta sola»'))) return ultimas();
    const m = run().msg || '';
    chequeo(/^Tras la actividad inusual de las \d\d:\d\d en leannnroldan no cambio de cuenta sola \(el saldo de leannnroldan no alcanza\): tocá Seguir en el panel para pasar a leaaroldan \(o Frenar; también puede seguir Claude, avisándote antes\)$/.test(m), 'el texto de la pausa: «' + m + '»');
    chequeo(!run().soloPanel, 'la pausa del cambio de cuenta quedó SÓLO PANEL (0.7.2.15: también Claude): ' + JSON.stringify(run().soloPanel));
    chequeo(store.inuRun && store.inuRun.espera === 'cuenta', 'inuRun.espera en la pausa del cambio de cuenta: ' + JSON.stringify(store.inuRun || null));
    const avC = () => AVISOS.filter((a) => a.id === 'colaflow-inusual-cuenta');
    chequeo(avC().length === 1 && avC()[0].title === 'Cola Flow: no cambio de cuenta sola' && avC()[0].message === m, 'el aviso de la pausa del cambio de cuenta (uno, con el texto de la pausa): ' + JSON.stringify(avC().map((a) => [a.title, a.message])));
    await esperar(2500);
    chequeo(navsCuenta().length === 0 && estado() === 'pausa', 'cambió de cuenta sola tras el inusual: ' + JSON.stringify(navsCuenta().map((n) => n.url)) + ' · ' + estado());
    chequeo(avC().length === 1, 'el aviso del cambio de cuenta se repitió en la pausa: ' + avC().length);
    const n1 = ENVIOS.length;
    const r = await puente('seguir');   // (0.7.2.15) el permiso, UN cambio de cuenta: ahora también con el Seguir de Claude
    chequeo(r && r.ok !== false, 'el Seguir del PUENTE en la pausa del cambio de cuenta se rechazó: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado en leaaroldan');
    const nc = navsCuenta();
    chequeo(nc.length === 1 && new URL(nc[0].url).pathname === '/u/1/project/' + PROY[1], 'cambios de cuenta (esperaba 1, a /u/1/): ' + JSON.stringify(nc.map((n) => n.url)));
    chequeo(ENVIOS.length === n1 + 1 && (ENVIOS[ENVIOS.length - 1] || {}).cuenta === CU[1] && enviosDe(i1.id).length === 2, 'tras el permiso: ' + ENVIOS.slice(n1).map((e) => prom(e) + '@' + CF.usuario(e.cuenta || '?')).join(' · ') + ' · ' + i1.id + ' ' + enviosDe(i1.id).length);
    chequeo(logTiene(/^· paso a leaaroldan con el Seguir de Claude \(puente\) \(tras la actividad inusual de las \d\d:\d\d no cambio de cuenta sola\)$/), 'sin «· paso a leaaroldan con el Seguir de Claude (puente) …»: ' + ultimas());
    chequeo(store.inuRun && store.inuRun.permiso === false && !store.inuRun.espera, 'el permiso no se consumió (o quedó la espera): ' + JSON.stringify(store.inuRun || null));
    chequeo(mp4().length === 1, 'mp4 ' + mp4().length + ' (esperaba 1)');
    sinFreno('G2');
    return 'freno → Seguir del panel → «' + m.slice(0, 90) + '…» → Seguir del puente → /u/1/ → terminado';
  },
  async 'm14-inusual-2h'() {
    // (0.7.2.15, Leandro «Freno + 2 h») tras un inusual, la ventana sin cambio de cuenta solo es de 2 h (inusual_cuenta_olvido_s 7200)
    chequeo(Number(V2J.inusual_cuenta_olvido_s) === 7200, '(precondición) inusual_cuenta_olvido_s en selectores-v2.json: ' + V2J.inusual_cuenta_olvido_s + ' (esperaba 7200)');
    await montar(perfil({ 0: { saldo: 4 }, 1: { saldo: 500 } }), { cuentas: [CU[0], CU[1]] });   // A0 no paga ni Omni 360p 8 s (6)
    const inu = (min) => { const ms = Date.now() - min * 60e3; return { ms, t: CF.hora(new Date(ms)), cuenta: CU[0], permiso: false }; };
    store.inuRun = inu(115);   // hace 1 h 55 min: vale
    await cargar({ ugc: 1, aLaVez: 1 });
    const [i1] = items();
    await panel('empezar');
    if (!(await hasta(() => estado() === 'pausa' && /no cambio de cuenta sola/.test(run().msg || ''), 90e3, 'la pausa «no cambio de cuenta sola» (1 h 55 min)'))) return ultimas();
    chequeo(navsCuenta().length === 0 && ENVIOS.every((e) => e.cuenta === CU[0]), 'a 1 h 55 min del inusual cambió de cuenta: navs ' + JSON.stringify(navsCuenta().map((n) => n.url)) + ' · envíos ' + ENVIOS.map((e) => CF.usuario(e.cuenta || '?')).join(','));
    chequeo(logTiene(/^· hubo actividad inusual a las \d\d:\d\d en leannnroldan: no cambio de cuenta sola \(cada cambio, con un Seguir: tuyo del panel o de Claude avisándote\)$/), 'sin «· hubo actividad inusual …»: ' + ultimas());
    const n0 = ENVIOS.length;
    await panel('frenar');
    if (!(await hasta(() => estado() === 'frenado', 30e3, 'frenado'))) return ultimas();
    // el reloj sólo se puede adelantar en storage: la pestaña se recarga (si no, el INU_RUN en memoria, con su hora real, es el que vale)
    await recargar();
    store.inuRun = inu(125);   // hace 2 h 05 min: vencido
    const nl = (store.log || []).length;
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado en leaaroldan (2 h 05 min)');
    const nc = navsCuenta();
    chequeo(nc.length === 1 && new URL(nc[0].url).pathname === '/u/1/project/' + PROY[1], 'a 2 h 05 min: cambios de cuenta (esperaba 1, solo, a /u/1/): ' + JSON.stringify(nc.map((n) => n.url)));
    chequeo(!LOG().slice(nl).some((l) => /no cambio de cuenta sola|hubo actividad inusual/.test(l)), 'a 2 h 05 min todavía frenó el cambio de cuenta: ' + ultimas());
    chequeo(!store.inuRun, 'el inuRun vencido no se borró: ' + JSON.stringify(store.inuRun || null));
    chequeo(mp4().length === 1 && ENVIOS.length === n0 + 1 && (ENVIOS[ENVIOS.length - 1] || {}).cuenta === CU[1] && enviosDe(i1.id).length === n0 + 1, 'mp4 ' + mp4().length + ' · envíos ' + ENVIOS.map((e) => prom(e) + '@' + CF.usuario(e.cuenta || '?')).join(' · '));
    sinFreno('G3');
    return '1 h 55 min → pausa «no cambio de cuenta sola» (' + n0 + ' envío(s) en A0) · Frenar · 2 h 05 min → /u/1/ sola → terminado · inuRun borrado';
  },

  // ============ E ============
  async 'm14-pausa-cupo-tarde'() {
    store.cfg.pausaEnvio = [3, 3];
    const its = await colaM14('M14P', [{ id: 'm14-P1', prompt_imagen: P_1 }, { id: 'm14-P2', prompt_imagen: P_2 }, { id: 'm14-P3', prompt_imagen: P_3 }], null, 1);
    its.forEach((x) => FAV.add(x.prompt_imagen));
    await panel('empezar');
    await hasta(() => fin(), 240e3, 'terminado');
    chequeo(estado() === 'terminado' && its.every((x) => prog(x.id).estado === 'hecho'), 'no terminó: ' + estado() + ' · ' + its.map((x) => x.id + ' ' + prog(x.id).estado).join(' · ') + ' · ' + String(run().msg || '').slice(0, 160));
    const pz = its.map((x) => pausaDe(x.id));
    const cl = its.map((x) => clicDe(x.id));
    chequeo(pz.every((p) => p != null && p >= 2900), 'la pausa de cada envío (tramo «pausa», ms; esperaba ≥ 2900 cada una, también con el cupo abierto tarde): ' + pz.join(' / '));
    const gaps = cl.slice(1).map((c, i) => (c && cl[i] ? c - cl[i] : null));
    chequeo(gaps.every((g) => g != null && g >= 3000), 'entre dos clics (ms; esperaba ≥ 3000): ' + gaps.join(' / '));
    chequeo(ENVIOS.length === 3, ENVIOS.length + ' envíos (esperaba 3)');
    return 'pausas ' + pz.join('/') + ' ms · clic a clic ' + gaps.join('/') + ' ms';
  },

  // ============ A ============
  async 'm14-oculta-retiene'() {
    const [r1, r2] = await colaM14('M14R', [{ id: 'm14-R1', prompt_imagen: P_1 }, { id: 'm14-R2', prompt_imagen: P_2 }]);
    FAV.add(P_1); FAV.add(P_2);   // el ❤ del arnés (600 ms tras la tanda): oculta, el estado no dice «Esperan tu elección»
    ocultarTrasClic([P_1]);
    await panel('empezar');
    if (!(await hasta(() => PEST.oculta && prog(r1.id).estado === 'hecho', 90e3, r1.id + ' hecho con la pestaña oculta'))) return ultimas();
    await esperar(4000);
    chequeo(ENVIOS.length === 1, 'con la pestaña oculta salió algo nuevo: ' + ENVIOS.length + ' envíos (esperaba 1) · ' + ENVIOS.map(prom).join(' · '));
    chequeo(!clicDe(r2.id), r2.id + ' tiene clic con la pestaña oculta');
    chequeo(nOc() === 1, 'la línea «⏸ …» salió ' + nOc() + ' vez/veces (esperaba 1) · ' + ultimas(6));
    chequeo(estado() === 'espera' && String(run().msg || '').startsWith(MSG_OC), 'el estado con la pestaña oculta: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    const enVuelo = LOG().length;
    pestanaOculta(false);
    const tVis = Date.now();
    await hasta(() => fin(), 90e3, 'terminado al volver a la vista');
    chequeo(estado() === 'terminado' && prog(r2.id).estado === 'hecho', 'no terminó sola al volver: ' + estado() + ' · ' + r2.id + ' ' + prog(r2.id).estado + ' · ' + String(run().msg || '').slice(0, 160));
    chequeo(ENVIOS.length === 2 && enviosDe(r2.id).length === 1 && clicDe(r2.id) > tVis, 'al volver: ' + ENVIOS.length + ' envíos · ' + r2.id + ' clic ' + (clicDe(r2.id) ? clicDe(r2.id) - tVis : '-') + ' ms tras volver');
    chequeo(nVuelve() === 1 && idxLog(RE_VUELVE) >= enVuelo - 2, 'la línea «▶ volvió …»: ' + nVuelve() + ' · ' + ultimas(6));
    chequeo(!logTiene(/pudo haber salido|^↻ /), 'dudoso / reenvío: ' + ultimas());
    return 'oculta tras el clic de R1 · R1 hecho oculto · 0 envíos en 4 s · «⏸» 1 · R2 sale ' + (clicDe(r2.id) - tVis) + ' ms tras volver';
  },
  async 'm14-oculta-vuelve'() {
    const its = await colaM14('M14V', [{ id: 'm14-V1', prompt_imagen: P_1 }, { id: 'm14-V2', prompt_imagen: P_2 }, { id: 'm14-V3', prompt_imagen: P_3 }]);
    its.forEach((x) => FAV.add(x.prompt_imagen));
    anotarEscritos();
    const plan = ocultarTrasClic;
    plan([P_1, P_2]);
    await panel('empezar');
    const lat = [];
    for (const [k, x] of [[1, its[0]], [2, its[1]]]) {
      if (!(await hasta(() => PEST.oculta && prog(x.id).estado === 'hecho' && nOc() >= k, 120e3, x.id + ' hecho oculto y su «⏸»'))) return ultimas();
      await esperar(2500);
      const n = ENVIOS.length;
      chequeo(n === k, 'oculta (' + k + '): ' + n + ' envíos (esperaba ' + k + ')');
      pestanaOculta(false);
      const tVis = Date.now();
      const sig = its[k];
      await hasta(() => ESCRITO[sig.prompt_imagen] != null, 30e3, 'el prompt de ' + sig.id + ' al volver');
      lat.push(ESCRITO[sig.prompt_imagen] != null ? ESCRITO[sig.prompt_imagen] - tVis : null);
    }
    await hasta(() => fin(), 120e3, 'terminado');
    chequeo(estado() === 'terminado' && its.every((x) => prog(x.id).estado === 'hecho'), 'no terminó: ' + estado() + ' · ' + its.map((x) => x.id + ' ' + prog(x.id).estado).join(' · '));
    chequeo(nOc() === 2 && nVuelve() === 2, '«⏸» ' + nOc() + ' · «▶» ' + nVuelve() + ' (esperaba 2 y 2: cada vez oculta dice lo suyo) · ' + LOG().filter((l) => l === MSG_OC || RE_VUELVE.test(l)).join(' | '));
    chequeo(lat.every((ms) => ms != null && ms < 3000), 'del «a la vista» al prompt siguiente (ms; esperaba < 3000: la espera de 5 s se despierta): ' + lat.join(' / '));
    chequeo(ENVIOS.length === 3, ENVIOS.length + ' envíos (esperaba 3)');
    return 'dos vueltas · «⏸» ' + nOc() + ' «▶» ' + nVuelve() + ' · prompt siguiente a ' + lat.join('/') + ' ms de volver (poll_s 5)';
  },
  async 'm14-oculta-armando'() {
    const [a1, a2] = await colaM14('M14A', [{ id: 'm14-A1', prompt_imagen: P_1 }, { id: 'm14-A2', prompt_imagen: P_2 }]);
    FAV.add(P_1); FAV.add(P_2);
    let tOc = null;
    anotarEscritos((val) => { if (tOc == null && val === P_2) { tOc = Date.now(); pestanaOculta(true, 1000); } });
    await panel('empezar');
    const RE_AP = /^· m14-A2 vuelve a la cola: la pestaña de Flow se ocultó antes del clic \(no salió nada\)$/;
    if (!(await hasta(() => logTiene(RE_AP), 90e3, '«· m14-A2 vuelve a la cola: la pestaña de Flow se ocultó antes del clic …»'))) return ultimas();
    await esperar(3500);
    chequeo(ENVIOS.length === 1 && !clicDe(a2.id), 'con la pestaña oculta (en el armado) salió el clic: ' + ENVIOS.length + ' envíos · ' + ENVIOS.map(prom).join(' · '));
    chequeo(!logTiene(/pudo haber salido|^↻ /) && estado() !== 'pausa', 'dudoso / reenvío / pausa: ' + estado() + ' · ' + ultimas());
    chequeo(nOc() === 1, '«⏸» ' + nOc() + ' (esperaba 1)');
    pestanaOculta(false);
    const tVis = Date.now();
    await hasta(() => fin(), 90e3, 'terminado');
    chequeo(estado() === 'terminado' && prog(a1.id).estado === 'hecho' && prog(a2.id).estado === 'hecho', 'no terminó: ' + estado() + ' · ' + [a1, a2].map((x) => x.id + ' ' + prog(x.id).estado).join(' · '));
    chequeo(ENVIOS.length === 2 && enviosDe(a2.id).length === 1 && clicDe(a2.id) > tVis, 'al volver: ' + ENVIOS.length + ' envíos (esperaba 2) · ' + a2.id + ' ' + enviosDe(a2.id).length);
    return 'oculta al escribir A2 → vuelve a la cola sin clic · al volver sale una vez (' + (clicDe(a2.id) - tVis) + ' ms)';
  },
  async 'm14-oculta-sonda'() {
    await montar(perfil(), { cuentas: [CU[0]] });
    await cargar({ ugc: 1, aLaVez: 1 });
    const [i1] = items();
    planPorItem((it, vez) => (vez === 1 ? { nodos: LIMN, dura: 1500 } : null));
    await panel('empezar');
    if (!(await hasta(() => (run().bloqueo || {}).fase === 'corto', 90e3, 'el corto del límite (T3)'))) return ultimas();
    // con la pestaña oculta los timers van de a ≥ 1 s: el armado de la sonda (menú de la madre, ajustes, prompt) tarda; 20 s oculta
    // alcanzan para que, si la sonda se armara oculta, su clic salga oculto. Y tampoco se ESCRIBE nada oculta (ni el prompt)
    let escrOc = 0;
    FLOW.alEscribir = () => { if (d.hidden) escrOc++; };
    pestanaOculta(true, 1000);
    const n0 = ENVIOS.length;
    await esperar(20000);   // el corto es de 4 s: la sonda salía a los ~4 s
    const sOc = ENVIOS.length - n0;
    chequeo(sOc === 0, 'la SONDA salió con la pestaña oculta: envíos ' + n0 + '→' + ENVIOS.length);
    chequeo(escrOc === 0, 'con la pestaña oculta se escribió el prompt (la sonda se armó oculta): ' + escrOc + ' escrituras');
    chequeo(nOc() === 1, '«⏸» ' + nOc() + ' (esperaba 1) · ' + ultimas(5));
    pestanaOculta(false);
    const tVis = Date.now();
    await hasta(() => estado() === 'terminado', 120e3, 'terminado tras volver');
    const e1 = enviosDe(i1.id);
    chequeo(e1.length === 2 && TENV[e1[1].g] > tVis, 'la sonda: ' + e1.length + ' envíos de ' + i1.id + ' (esperaba 2) · ' + (e1[1] ? (TENV[e1[1].g] - tVis) + ' ms tras volver' : 'no salió'));
    chequeo(logTiene(/^✓ se destrabó el límite/), 'sin «✓ se destrabó el límite …»: ' + ultimas());
    chequeo(mp4().length === 1 && navsCuenta().length === 0, 'mp4 ' + mp4().length + ' · navs ' + navsCuenta().length);
    sinFreno('A-sonda');
    return 'corto de 4 s oculto 20 s: ' + sOc + ' sondas, ' + escrOc + ' escrituras ocultas · al volver la sonda a ' + (e1[1] ? TENV[e1[1].g] - tVis : '?') + ' ms → terminado';
  },

  // ============ B ============
  // el 1.er clic en el botón de ajustes NO abre el panel (se pierde: como el ✗ P03-IMG del 06-11) → UN 2.º clic, con su renglón, y
  // la lista termina; sin el 2.º clic el ítem caía con «No aparece el panel de ajustes»
  async 'm14-ajustes-reintento'() {
    const its = await colaM14('M14K', [{ id: 'm14-K1', prompt_imagen: P_1 }, { id: 'm14-K2', prompt_imagen: P_2 }]);
    its.forEach((x) => FAV.add(x.prompt_imagen));
    const sel = '[aria-label="' + L.ajustes + '"]';
    let tragar = 1, tragados = 0, clics = 0;
    d.addEventListener('click', (e) => {
      const t = e.target && e.target.closest && e.target.closest(sel);
      if (!t) return;
      clics++;
      if (tragar > 0) { tragar--; tragados++; e.stopImmediatePropagation(); NOTAS.push(seg() + ' clic de ajustes PERDIDO'); }
    }, true);
    await panel('empezar');
    await hasta(() => fin(), 150e3, 'terminado');
    chequeo(tragados === 1, '(precondición) no se perdió el clic de ajustes (' + tragados + ')');
    chequeo(estado() === 'terminado' && its.every((x) => prog(x.id).estado === 'hecho'), 'no terminó: ' + estado() + ' · ' + its.map((x) => x.id + ' ' + prog(x.id).estado).join(' · ') + ' · ' + String(run().msg || '').slice(0, 160));
    const RE_R = /^· el panel de ajustes no se abrió con el clic \(botón el mismo · aria-expanded \S+ · capas \d+ · pestaña a la vista · \d+\.\d s\): pruebo UNA vez más$/;
    const rr = LOG().filter((l) => RE_R.test(l));
    chequeo(rr.length === 1, 'el renglón del 2.º clic: ' + rr.length + ' (esperaba 1) · ' + LOG().filter((l) => /panel de ajustes/.test(l)).join(' | '));
    chequeo(!logTiene(/No aparece el panel de ajustes/), 'cayó con «No aparece el panel de ajustes»: ' + ultimas());
    chequeo(ENVIOS.length === 2, ENVIOS.length + ' envíos (esperaba 2)');
    return 'clic perdido → ' + (rr[0] || '').slice(0, 140) + ' · ' + clics + ' clics de ajustes en total';
  },
};

const MULTI_ESC = ['m14-inusual-freno', 'm14-inusual-cuenta', 'm14-inusual-2h', 'm14-oculta-sonda'];
(async () => {
  let resumen = '';
  try {
    if (!E[MODO]) throw new Error('escenario desconocido: ' + MODO);
    CF = require(EXT + 'comun.js');
    if (MULTI_ESC.includes(MODO)) {
      Object.assign(SELJ.ext, { variantes_video: 1, forzar_hl: true });   // los de fábrica (como escenarios_bloqueo.js)
      BAJAR_EN_ARRANQUE = false;   // «bajar videos» como viene: PRENDIDO
    } else {
      store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0] };
      arrancarSW();
      nuevaInstancia();
      await esperar(400);
    }
    resumen = await E[MODO]();
    chequeo(!NOTAS.some((x) => /NO REAL/.test(x)), 'clic no real');
    chequeo(!REHACER.some((x) => !x.maq), 'tocó el ↻ de una tarjeta: ' + JSON.stringify(REHACER));
    if (MULTI_ESC.includes(MODO)) {
      for (const n of NAVS) {   // nunca un email en la dirección; siempre hl=es; nunca AccountChooser ni otra página
        const u = new URL(n.url);
        chequeo(!/@|%40/i.test(n.url), 'EMAIL en la dirección: ' + n.url);
        chequeo(u.origin === 'https://flow.google.com' && u.searchParams.get('hl') === 'es' && !u.searchParams.has('authuser'), 'dirección rara: ' + n.url);
      }
      chequeo(!CUENTA_PAG || !CUENTA_PAG.abierto(), 'quedó abierto el panel de la cuenta');
    }
  } catch (e) {
    FALLAS.push('EXCEPCIÓN ' + (e && e.stack));
  }
  if (FALLAS.length) {
    console.log('LOG\n  ' + LOG().slice(-45).join('\n  '));
    console.log('NOTAS ' + NOTAS.join(' | ').slice(-2500));
  }
  console.log(`VEREDICTO ${MODO} ${FALLAS.length ? 'FALLA' : 'OK'} · ${resumen || ''}` + (FALLAS.length ? '\n  - ' + [...new Set(FALLAS)].slice(0, 12).join('\n  - ') : ''));
  process.exit(0);
})();
