// ---------------- escenarios v2s (28-10, T2): ENSAYO de la actualización del vivo 0.4.0 → 0.6.1 sobre un storage tipo H29 c6.
// 0.4.0 = v2i/_base/flow/extension-v2 (idéntico al vivo) · 0.6.1 = ESTA carpeta. Se corren con maqueta_v2s.js (arnés v2c + arnes_v2s.js).
// El storage de c6 lo escribe LA 0.4.0 en este mismo arnés (modo gen-c6 → _ensayo/storage-c6-{dudoso,real}.json); los escenarios lo cargan,
// cambian de versión (arranque en frío = Chrome cerrado; recarga en caliente = chrome.runtime.reload) y miden. FALLA = hallazgo abierto.
BAJAR_EN_ARRANQUE = false;   // la 0.4.0 no conoce la opción; la 0.6.1 la deja como viene (apagada)
const RAIZ_ENS = path.resolve(__dirname, '..', '..', '..', '..');   // v2s-ensayo
const DIR061 = path.join(RAIZ_ENS, 'scripts', 'flow', 'extension-v2');
// (0.7.0) la versión NUEVA = la del manifest de esta carpeta (antes '0.6.1' fijo; con la 0.7.0 daba rojo sin nada roto)
const VER_NUEVA = JSON.parse(fs.readFileSync(path.join(DIR061, 'manifest.json'), 'utf8')).version;
const DIR040 = 'C:/Users/user/Downloads/ESTRATEGIA-2026-10-26/v2rev/v2i/_base/flow/extension-v2';
const ENS = path.join(RAIZ_ENS, '_ensayo');
const INFO = [];
const info = (...a) => INFO.push(a.join(' '));
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const http2 = require('http');
const MODELO_LP = 'Veo 3.1 - Lite [Lower Priority]';
const P04 = 'c6-P04-SILLON-ZUMBIDO';
const c6Items = () => items().filter((i) => i.pieza === 'c6');
const itemDe = (id) => items().find((i) => i.id === id);
const logTiene = (re) => (store.log || []).some((l) => re.test(l));
const PROCS = [];

// ---------- storage tipo c6, ESCRITO POR LA 0.4.0 (modo gen-c6)
function volcar(nombre, extra) {
  const D = { generado: new Date().toISOString(), version_que_lo_escribio: MANIF.version, store: clone(store), grid: $('#grilla').innerHTML, enviosGen: ENVIOS.length, bajadosGen: BAJADO.length, ...(extra || {}) };
  fs.writeFileSync(path.join(ENS, 'storage-c6-' + nombre + '.json'), JSON.stringify(D));
  info('volcado', nombre, 'prog c6:', Object.keys(store.prog || {}).length, 'hechos:', c6Items().filter((i) => prog(i.id).estado === 'hecho').length, 'run:', estado());
}
async function genC6() {
  v2sFuentes(DIR040);
  CF = v2sCF();
  chequeo(MANIF.version === '0.4.0', 'el generador no corre la 0.4.0: ' + MANIF.version);
  store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0] };
  arrancarSW();
  nuevaInstancia();
  await esperar(400);
  const cola = JSON.parse(fs.readFileSync(path.join(ENS, 'cola-H29.json'), 'utf8'));
  let r = await puente('cargar_cola', { cola, pieza: 'c6' });   // como `puente_flow.py cola H29 --pieza c6`: 169 ítems, filtro c6
  chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
  await CF.ajustarCfg(S, { a_la_vez: 3 });
  c6Items().filter((i) => i.prompt_imagen).forEach((i) => FAV.add(i.prompt_imagen));   // las imágenes las «elige» el ❤ (Leandro)
  const p04 = itemDe(P04);
  r = await puente('alternar', { item: P04 });   // P04 fuera por ahora: salen los otros 11
  chequeo(r && r.ok && r.estado === 'saltear', 'alternar P04 (1): ' + JSON.stringify(r));
  r = await puente('empezar');
  chequeo(r && r.ok, 'empezar: ' + JSON.stringify(r));
  await hasta(() => estado() === 'terminado', 900e3, 'los 11 terminados');
  const hechos = c6Items().filter((i) => prog(i.id).estado === 'hecho').length;
  chequeo(hechos === 11, 'hechos ' + hechos + ' (esperaba 11)');
  r = await puente('alternar', { item: P04 });   // P04 vuelve a pendiente
  chequeo(r && r.ok && r.estado === 'pendiente', 'alternar P04 (2): ' + JSON.stringify(r));
  FLOW.alEnviar = (g, inf) => (inf.video && inf.prompt === p04.prompt_video ? { marcadores: 'nunca' } : null);   // su video sale y NUNCA se ven sus tarjetas
  r = await puente('empezar');
  chequeo(r && r.ok, 'empezar (P04): ' + JSON.stringify(r));
  await hasta(() => prog(P04).estado === 'dudoso', 300e3, 'P04 dudoso');
  await hasta(() => estado() === 'pausa', 30e3, 'pausa tras el dudoso');
  const g = prog(P04).g_vid || {};
  chequeo(g.clic && !g.llegada && Array.isArray(g.snapKeys) && g.snapKeys.length > 5 && g.clicMs && g.n === 3, 'P04 sin g {n,snapKeys,clicMs}: ' + JSON.stringify({ n: g.n, sk: (g.snapKeys || []).length, c: g.clicMs }));
  await CF.ajustarCfg(S, { modelo_video: 'Veo 3.1 - Lite' });   // valor «viejo» en el storage (la 0.4.0 lo permite desde el panel)
  await CF.ajustarCfg(S, { a_la_vez: 3 });
  await esperar(1500);
  volcar('dudoso', { p04_g: g });   // = el pedido del coordinador: 11 hechos + P04 dudoso + a la vez 3 + modeloVideo viejo + filtro c6
  // variante REAL (manifiestos de Downloads/descarga (9|13).json): P04 quedó «saltear» (Leandro lo salteó desde el panel) y c6 terminó con a_la_vez 1
  r = await panel('alternar', { item: P04 });
  chequeo(r && r.ok && r.estado === 'saltear', 'alternar P04 desde el panel: ' + JSON.stringify(r));
  // (sin `seguir`: con nada pendiente la 0.4.0 cierra SOLA —«Lista terminada»—; un Seguir DESPUÉS dejaba run «corriendo» con el lazo muerto)
  await hasta(() => estado() === 'terminado', 60e3, 'terminado con P04 salteado');
  await CF.ajustarCfg(S, { a_la_vez: 1 });
  volcar('real', { nota: 'P04 salteado con 1 toque (como los manifiestos reales de 27-10)' });
  return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length + ' · 11 hechos + P04';
}
function cargarDump(nombre, o = {}) {
  const D = JSON.parse(fs.readFileSync(path.join(ENS, 'storage-c6-' + nombre + '.json'), 'utf8'));
  for (const k of Object.keys(store)) delete store[k];
  Object.assign(store, clone(D.store));
  $('#grilla').innerHTML = D.grid;
  if (o.horas) {   // pasaron horas con Chrome cerrado: el pulso de la corrida y el clic de P04 quedan viejos
    const ms = o.horas * 3600e3;
    if (store.run && store.run.vivo) store.run.vivo -= ms;
    const g = (store.prog[P04] || {}).g_vid;
    if (g && g.clicMs) g.clicMs -= ms;
  }
  return D;
}
const tileVideo = (k) => { const t = d.createElement('div'); t.className = 'tile'; t.innerHTML = '<flow-video-tile><video src="https://flow.google.com/asb/' + k + '=s512"></video></flow-video-tile>' + botones(); return t; };
const ponerTiles = (ks) => ks.forEach((k) => $('#grilla').prepend(tileVideo(k)));
const progC6 = () => Object.fromEntries(c6Items().map((i) => [i.id, clone(prog(i.id))]));
const nadaSalio = (que) => {
  chequeo(ENVIOS.length === 0, que + ': ' + ENVIOS.length + ' envío(s): ' + ENVIOS.map((e) => (e.prompt || '').slice(0, 30)).join(' | '));
  chequeo(CLICS.length === 0, que + ': ' + CLICS.length + ' clic(s): ' + CLICS.map((c) => c.que).join(','));
  chequeo(BAJADO.length === 0 && descargas.length === 0, que + ': bajó ' + BAJADO.length);
};
async function levantarPuente(puerto, nombre) {
  const casa = path.join(ENS, '_casa-' + nombre);
  const dl = path.join(ENS, '_dl-' + nombre);
  fs.mkdirSync(casa, { recursive: true });
  fs.mkdirSync(dl, { recursive: true });
  const P = v2sPuenteProc(path.join(RAIZ_ENS, 'scripts', 'flow'), puerto, casa, dl);
  PROCS.push(P);
  for (let i = 0; i < 60; i++) {
    const ok = await new Promise((r) => { const q = http2.get({ host: '127.0.0.1', port: puerto, path: '/' }, (rs) => { rs.resume(); r(true); }); q.on('error', () => r(false)); });
    if (ok) break;
    await esperar(250);
  }
  v2sProxyPuente(puerto);
  P.dl = dl;
  return P;
}
async function fotoEnPuente(P, ms) {   // espera a que la extensión haya empujado su foto al puente
  const t = Date.now();
  while (Date.now() - t < (ms || 30e3)) {
    const r = await P.cli(['estado', '--json'], 20000);
    try { const j = JSON.parse(r.out.slice(r.out.indexOf('{'))); if (j && j.version) return j; } catch (e) { /* aún no */ }
    await esperar(1000);
  }
  return null;
}

const E = {
  // 1 ---- arranque en frío 0.4.0 → 0.6.1 sobre el storage de c6
  async 'frio-c6'() {
    v2sFuentes(DIR040); CF = v2sCF();
    for (const v of ['dudoso']) {
      const D = cargarDump(v, { horas: 12 });
      store.run.estado = 'corriendo';   // Chrome se cerró en pleno «corriendo» (lo que deja un cierre abrupto): debe quedar en PAUSA, sin «sólo panel»
      const antes = clone(store);
      const ver = await v2sArranqueFrio(DIR061);
      chequeo(ver === VER_NUEVA, 'versión cargada ' + ver + ' (esperaba ' + VER_NUEVA + ')');
      await esperar(4000);
      const f = await SW.actual.ctx.foto();
      chequeo(f.version === VER_NUEVA, 'la foto dice ' + f.version);
      chequeo(INST.actual && !INST.actual.muerta, 'sin content script nuevo');
      const hechos = Object.keys(antes.prog).filter((id) => antes.prog[id].estado === 'hecho');
      chequeo(hechos.length === 11, 'dump: hechos ' + hechos.length);
      for (const id of hechos) chequeo(same(store.prog[id], antes.prog[id]), 'cambió el prog de ' + id);
      chequeo(f.items.filter((i) => i.estado === 'hecho').length === 11, '/estado: hechos ' + f.items.filter((i) => i.estado === 'hecho').length);
      chequeo(prog(P04).estado === 'dudoso' && same(prog(P04).g_vid, antes.prog[P04].g_vid), 'P04 cambió: ' + prog(P04).estado + ' ' + JSON.stringify(prog(P04).g_vid).slice(0, 160));
      nadaSalio('frío');
      chequeo(store.cfg.bajarVideos === undefined && f.cfg.bajarVideos === false, 'bajar videos: storage ' + store.cfg.bajarVideos + ' · foto ' + f.cfg.bajarVideos);
      chequeo(f.cfg.modeloVideo === MODELO_LP && store.cfg.modeloVideo === 'Veo 3.1 - Lite', 'modelo: foto ' + f.cfg.modeloVideo + ' · storage viejo ' + store.cfg.modeloVideo);
      chequeo(f.cfg.aLaVez === 3 && store.cfg.filtroPieza === 'c6', 'cfg: a la vez ' + f.cfg.aLaVez + ' pieza ' + store.cfg.filtroPieza);
      chequeo(estado() === 'pausa' && !run().soloPanel && !f.solo_panel, 'la corrida activa no quedó en pausa sin sólo-panel: ' + estado() + ' soloPanel=' + run().soloPanel);
      info('run.msg', String(run().msg || '').slice(0, 140));
      const r = await puente('seguir');   // lo que haría Claude después de mirar: Seguir con P04 dudoso y sin sus tarjetas
      info('seguir →', JSON.stringify(r).slice(0, 160));
      await esperar(4000);
      nadaSalio('tras Seguir');
      chequeo(prog(P04).estado === 'dudoso', 'P04 dejó de ser dudoso: ' + prog(P04).estado);
    }
    // freno de cuenta: el que era LÍMITE (0.4.x) se saca; desafío / costo / mixto NO
    const FRENOS = [
      { n: 'limite', fc: { motivo: 'aviso de Flow', texto: 'Has alcanzado tu límite de uso. Inténtalo de nuevo más tarde.', t: '2026-10-27 13:46:00', item: P04 }, quita: true },
      { n: 'desafio', fc: { motivo: 'Flow pide verificar la cuenta', texto: 'Verifica que eres tú para continuar', t: '2026-10-27 13:46:00', item: null }, quita: false },
      { n: 'costo', fc: { motivo: 'esta generación cuesta 10 puntos', texto: '10 puntos', t: '2026-10-27 13:46:00', item: P04 }, quita: false },
      { n: 'mixto', fc: { motivo: 'aviso de Flow', texto: 'Límite de uso alcanzado. Verifica que eres tú', t: '2026-10-27 13:46:00', item: null }, quita: false },
    ];
    for (const F of FRENOS) {
      cargarDump('dudoso', { horas: 12 });
      store.frenoCuenta = clone(F.fc);
      await v2sArranqueFrio(DIR061);
      await esperar(2500);
      chequeo(F.quita ? !store.frenoCuenta : same(store.frenoCuenta, F.fc), 'frenoCuenta «' + F.n + '»: ' + (F.quita ? 'debía borrarse' : 'NO debía tocarse') + ' → ' + JSON.stringify(store.frenoCuenta));
      nadaSalio('freno ' + F.n);
    }
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  },

  // 2 ---- las tarjetas de P04 están en la grilla y quietas → empezar/seguir las re-encuentra; 0 envíos
  async 'p04-tarjetas-quietas'() {
    v2sFuentes(DIR040); CF = v2sCF();
    cargarDump('dudoso', { horas: 12 });
    await v2sArranqueFrio(DIR061);
    await esperar(1500);
    ponerTiles(['vP04_0', 'vP04_1', 'vP04_2']);   // Flow las dibuja al abrir el proyecto: las 3 del video de P04 (terminadas)
    const r = await puente('seguir');
    info('seguir →', JSON.stringify(r).slice(0, 160));
    await hasta(() => prog(P04).estado === 'hecho' || (prog(P04).g_vid || {}).llegada, 60e3, 'P04 re-encontrado');
    await esperar(3000);
    const p = prog(P04);
    chequeo(p.estado === 'hecho' && p.en_flow && p.en_flow.n === 3 && (p.en_flow.tarjetas || []).length === 3, 'P04 no quedó listo en Flow: ' + p.estado + ' ' + JSON.stringify(p.en_flow));
    chequeo(logTiene(/re-encontradas|aparecieron|llegaron tarde/), 'sin la línea de re-encuentro en el registro');
    nadaSalio('p04 quietas');
    chequeo(!p.exDudoso && !p.error, 'P04 hecho con restos: ' + JSON.stringify({ e: p.error, x: !!p.exDudoso }));
    const f = await SW.actual.ctx.foto();
    chequeo(f.items.filter((i) => i.estado === 'hecho').length === 12, '/estado: hechos ' + f.items.filter((i) => i.estado === 'hecho').length + ' de 12');
    return 'P04 ' + p.estado + ' · en_flow ' + JSON.stringify(p.en_flow && p.en_flow.n);
  },

  // 3 ---- nada salió en Flow: sigue dudoso, nunca reenvía solo; reintentar → «no sé»; alternar → saltear; 2.º toque → pendiente → UNA vez
  async 'p04-sin-tarjetas'() {
    v2sFuentes(DIR040); CF = v2sCF();
    cargarDump('dudoso', { horas: 12 });
    FAV.add(itemDe(P04).prompt_imagen);
    await v2sArranqueFrio(DIR061);
    await esperar(1500);
    let r = await puente('seguir');
    info('seguir →', JSON.stringify(r).slice(0, 140));
    await esperar(8000);
    chequeo(prog(P04).estado === 'dudoso', 'P04 dejó de ser dudoso solo: ' + prog(P04).estado);
    nadaSalio('seguir sin tarjetas');
    r = await puente('reintentar', { items: [P04] });
    info('reintentar →', JSON.stringify(r).slice(0, 300));
    await esperar(1500);
    const txt = JSON.stringify(r);
    chequeo(r && (!r.ok || (r.no || []).length > 0 || (r.reintentar || []).length === 0), 'reintentar reenvió: ' + txt.slice(0, 200));
    chequeo(/no s[eé]|memoria|mirar|pesta/i.test(txt), 'reintentar no dijo «no sé»/memoria: ' + txt.slice(0, 200));
    chequeo(prog(P04).estado === 'dudoso', 'tras reintentar P04 quedó ' + prog(P04).estado);
    nadaSalio('reintentar');
    r = await puente('alternar', { item: P04 });   // el 1.er toque desde el puente: saltear
    info('alternar →', JSON.stringify(r).slice(0, 200));
    chequeo(r && r.ok && r.estado === 'saltear', 'alternar del puente: ' + JSON.stringify(r));
    chequeo(prog(P04).estado === 'saltear' && prog(P04).exDudoso, 'sin exDudoso tras saltear: ' + JSON.stringify(prog(P04)).slice(0, 200));
    r = await puente('alternar', { item: P04 });   // 2.º toque DESDE EL PUENTE: no vuelve a pendiente (hay que reintentar tras mirar Flow)
    info('alternar (2.º, puente) →', JSON.stringify(r).slice(0, 220));
    chequeo(r && !r.ok && prog(P04).estado === 'saltear', 'el 2.º toque del PUENTE reenvió/aflojó: ' + JSON.stringify(r) + ' → ' + prog(P04).estado);
    nadaSalio('alternar');
    r = await panel('alternar', { item: P04 });   // 2.º toque DEL PANEL (Leandro): pendiente
    chequeo(r && r.ok && r.estado === 'pendiente', '2.º toque del panel: ' + JSON.stringify(r));
    nadaSalio('2.º toque (todavía no empezó)');
    r = await puente('seguir');
    info('seguir (tras 2.º toque) →', JSON.stringify(r).slice(0, 140));
    await hasta(() => prog(P04).estado === 'hecho', 150e3, 'P04 reenviado y hecho');
    const vi = ENVIOS.filter((e) => e.video && e.prompt === itemDe(P04).prompt_video);
    const im = ENVIOS.filter((e) => !e.video && e.prompt === itemDe(P04).prompt_imagen);
    chequeo(vi.length === 1, 'el VIDEO de P04 salió ' + vi.length + ' veces (debía ser 1)');
    chequeo(im.length <= 1 && ENVIOS.length === im.length + vi.length, 'envíos: ' + ENVIOS.length + ' (imagen ' + im.length + ' + video ' + vi.length + ')');
    chequeo(vi[0] && vi[0].modelo === MODELO_LP, 'modelo del video: ' + (vi[0] && vi[0].modelo) + ' (storage viejo: ' + store.cfg.modeloVideo + ')');
    chequeo(BAJADO.length === 0, 'bajó videos: ' + BAJADO.length);
    verdadOk();
    info('imagen de P04 regenerada:', im.length, '· envíos totales', ENVIOS.length);
    return 'envíos ' + ENVIOS.length + ' (imagen ' + im.length + ' + video ' + vi.length + ')';
  },

  // 4 ---- tarjetas AJENAS (generadas a mano después del envío de P04): no se toman
  async 'p04-tarjetas-ajenas'() {
    v2sFuentes(DIR040); CF = v2sCF();
    // (i) las 3 de P04 + 3 hechas a mano → 6 candidatas para 3 que faltan
    cargarDump('dudoso', { horas: 12 });
    await v2sArranqueFrio(DIR061);
    ponerTiles(['vP04_0', 'vP04_1', 'vP04_2', 'vMANO_0', 'vMANO_1', 'vMANO_2']);
    let r = await puente('seguir');
    await esperar(14000);
    const a = prog(P04);
    info('(i) 6 candidatas →', a.estado, a.ambiguo ? 'ambiguo' : '', (a.g_vid || {}).llegada ? 'llegada' : 'sin llegada', String(a.error || '').slice(0, 100), '· run', estado());
    chequeo(a.estado !== 'hecho' && !(a.g_vid || {}).llegada, '(i) tomó tarjetas con 6 candidatas para 3: ' + a.estado);
    nadaSalio('(i) ajenas+suyas');
    // (ii) SOLO las 3 de la mano (P04 no llegó a salir / está fuera de la vista): indistinguibles de las suyas por cantidad
    cargarDump('dudoso', { horas: 12 });
    await v2sArranqueFrio(DIR061);
    ponerTiles(['vMANO_0', 'vMANO_1', 'vMANO_2']);
    r = await puente('seguir');
    await esperar(12000);
    const b = prog(P04);
    info('(ii) 3 ajenas →', b.estado, (b.g_vid || {}).llegada ? 'LLEGADA TOMADA' : 'sin llegada', (b.g_vid || {}).atrib || '', ' en_flow:', JSON.stringify(b.en_flow || null).slice(0, 120));
    chequeo(b.estado !== 'hecho' && !(b.g_vid || {}).llegada, '(ii) TOMÓ 3 tarjetas ajenas como si fueran de P04 (única sin resolver de su tipo): ' + b.estado + ' ' + JSON.stringify(b.en_flow || {}).slice(0, 100));
    nadaSalio('(ii) ajenas');
    return '(i) ' + a.estado + ' · (ii) ' + b.estado;
  },

  // 5 ---- CALIENTE con un dudoso: la extensión 0.4.0 corre, el puente es el 0.6.1 → recargar se niega (409) en el puente y en la extensión
  async 'caliente-con-dudoso'() {
    v2sFuentes(DIR040); CF = v2sCF();
    cargarDump('dudoso');
    arrancarSW(); nuevaInstancia(); await esperar(800);
    const P = await levantarPuente(9010, 'cal-dudoso');
    const j = await fotoEnPuente(P);
    chequeo(j && j.version === '0.4.0', 'la foto en el puente no es de la 0.4.0: ' + (j && j.version));
    v2sProgramarRecarga(DIR061);
    const antes = clone({ prog: store.prog, cola: store.cola, cfg: store.cfg });
    const rc = await P.cli(['recargar', '--sin-chequeo', '--esperar', '15'], 40000);
    info('CLI recargar →', rc.code, rc.out.replace(/\s+/g, ' ').slice(0, 300));
    chequeo(rc.code !== 0 && /dudoso|en vuelo|ocupad|409/i.test(rc.out) && !/recargada/i.test(rc.out), 'el puente NO rechazó recargar: ' + rc.out.slice(0, 200));
    const re = await puente('recargar');   // 2.ª llave: la extensión 0.4.0 misma
    info('extensión recargar →', JSON.stringify(re).slice(0, 260));
    chequeo(re && !re.ok && /dudoso|vuelo|ocupad/i.test(JSON.stringify(re)), 'la extensión NO rechazó recargar: ' + JSON.stringify(re));
    await esperar(3000);
    chequeo(RECARGAS.ext.length === 0 && RECARGAS.f5.length === 0, 'recargó igual: ' + JSON.stringify(RECARGAS));
    chequeo(MANIF.version === '0.4.0' && (await SW.actual.ctx.foto()).version === '0.4.0', 'cambió la versión');
    chequeo(same(store.prog, antes.prog) && same(store.cola, antes.cola) && same(store.cfg, antes.cfg), 'cambió el storage (prog/cola/cfg)');
    nadaSalio('caliente con dudoso');
    return 'recargar: puente ' + rc.code + ' · ext ' + (re && re.ok);
  },

  // 6 ---- CALIENTE limpio (P04 salteado, como los manifiestos reales): recargar 0.4.0 → 0.6.1 OK
  async 'caliente-limpio'() {
    v2sFuentes(DIR040); CF = v2sCF();
    cargarDump('real');
    arrancarSW(); nuevaInstancia(); await esperar(800);
    const P = await levantarPuente(9011, 'cal-limpio');
    const j = await fotoEnPuente(P);
    chequeo(j && j.version === '0.4.0', 'la foto en el puente no es de la 0.4.0: ' + (j && j.version));
    info('ocupado según la 0.4.0:', JSON.stringify(j && j.ocupado));
    v2sProgramarRecarga(DIR061);
    const antes = clone({ prog: store.prog, cola: store.cola });
    const rc = await P.cli(['recargar', '--esperar', '60'], 120000);
    info('CLI recargar →', rc.code, rc.out.replace(/\s+/g, ' ').slice(0, 400));
    chequeo(rc.code === 0 && /recargada/i.test(rc.out) && /0\.4\.0/.test(rc.out) && rc.out.includes(VER_NUEVA), 'no dijo «recargada: v0.4.0 → v' + VER_NUEVA + '»: ' + rc.out.slice(0, 250));
    chequeo(RECARGAS.ext.length === 1 && RECARGAS.f5.length >= 1, 'recargas ' + JSON.stringify(RECARGAS));
    await esperar(2500);
    const f = await SW.actual.ctx.foto();
    chequeo(f.version === VER_NUEVA && MANIF.version === VER_NUEVA, 'versión tras recargar ' + f.version);
    chequeo(INST.actual && !INST.actual.muerta, 'sin content script nuevo tras el F5');
    chequeo(!run().soloPanel && !f.solo_panel, 'quedó «sólo panel»: ' + run().soloPanel);
    chequeo(f.recarga && f.recarga.estado === 'hecha', 'recarga: ' + JSON.stringify(f.recarga));
    chequeo(same(store.prog, antes.prog) && same(store.cola, antes.cola), 'cambió prog/cola al recargar');
    nadaSalio('caliente limpio');
    return rc.out.replace(/\s+/g, ' ').slice(0, 160);
  },

  // 7 ---- VENTANA MIXTA: puente 0.6.1 + extensión 0.4.0
  async 'ventana-mixta'() {
    v2sFuentes(DIR040); CF = v2sCF();
    cargarDump('real');
    arrancarSW(); nuevaInstancia(); await esperar(800);
    const P = await levantarPuente(9012, 'mixta');
    const j = await fotoEnPuente(P);
    chequeo(j && j.version === '0.4.0', 'estado de la 0.4.0 con el puente 0.6.1: ' + (j && j.version));
    const e = await P.cli(['estado'], 30000);
    chequeo(e.code === 0 && /0\.4\.0/.test(e.out), '`estado` falló: ' + e.out.slice(0, 200));
    info('estado →', e.out.replace(/\s+/g, ' ').slice(0, 200));
    const cmds = [['mirar'], ['captura'], ['pestanas'], ['f5'], ['enfocar', '7'], ['abrir', 'https://flow.google.com/project/aaaaaaaa-1111-2222-3333-bbbbbbbbbbbb']];
    for (const c of cmds) {
      const t0 = Date.now();
      const r = await P.cli([...c, '--esperar', '15'], 60000);
      info(c[0], '→', r.code, ((Date.now() - t0) / 1000).toFixed(1) + 's', r.out.replace(/\s+/g, ' ').slice(0, 160));
      chequeo(Date.now() - t0 < 25000, c[0] + ' se colgó ' + ((Date.now() - t0) / 1000) + ' s');
      chequeo(r.code !== 0 && /desconocid|no la conoce|0\.4\.0|vieja|no soporta/i.test(r.out) && !/Traceback/.test(r.out), c[0] + ': no dijo «acción desconocida» limpio: ' + r.out.replace(/\s+/g, ' ').slice(0, 220));
    }
    chequeo(RECARGAS.f5.length === 0, 'hizo F5 en una extensión que no lo conoce');
    const aj = await P.cli(['ajustes', '--bajar-videos', 'si', '--esperar', '15'], 60000);
    info('ajustes --bajar-videos si →', aj.code, aj.out.replace(/\s+/g, ' ').slice(0, 260), '· cfg.bajarVideos en el storage 0.4.0:', store.cfg.bajarVideos);
    chequeo(!/Traceback/.test(aj.out), 'ajustes --bajar-videos rompió: ' + aj.out.slice(0, 200));
    const e2 = await P.cli(['estado'], 30000);
    chequeo(e2.code === 0, '`estado` ya no responde tras los comandos nuevos');
    chequeo(same(store.prog, clone(store.prog)) && Object.keys(store.prog).length > 0, 'prog');
    nadaSalio('ventana mixta');
    return 'comandos nuevos ante la 0.4.0: ver INFO';
  },

  // 8 ---- c1 después de c6 (con la 0.6.1 ya cargada, storage de c6)
  async 'c1-tras-c6'() {
    v2sFuentes(DIR040); CF = v2sCF();
    cargarDump('real');
    const P0 = await (async () => { cargarDump('real'); return null; })();
    await v2sArranqueFrio(DIR061);
    const P = await levantarPuente(9013, 'c1');
    const dlH = path.join(P.dl, 'H29', '_flow');
    fs.mkdirSync(dlH, { recursive: true });
    fs.copyFileSync(path.join(ENS, 'cola-H29.json'), path.join(dlH, 'cola.json'));
    const hechosAntes = c6Items().filter((i) => prog(i.id).estado === 'hecho').map((i) => i.id);
    chequeo(hechosAntes.length === 11, 'dump real: hechos ' + hechosAntes.length);
    const c6Antes = progC6();
    const runAntes = clone(store.run);
    // (a) sin --reemplazar: lo de c6 se conserva; en la pestaña de OTRO proyecto no corre
    let r = await P.cli(['cola', 'H29', '--pieza', 'c1', '--esperar', '40'], 90000);
    info('(a) cola H29 --pieza c1 →', r.code, r.out.replace(/\s+/g, ' ').slice(0, 260));
    chequeo(r.code === 0 && store.cfg.filtroPieza === 'c1', '(a) no cargó el filtro c1: ' + r.out.slice(0, 160) + ' filtro=' + store.cfg.filtroPieza);
    chequeo(same(progC6(), c6Antes), '(a) cambió el prog de c6 (algo volvió a pendiente)');
    chequeo(same(store.run.proyecto, runAntes.proyecto) && !!store.run.proyecto, '(a) run.proyecto: ' + store.run.proyecto);
    dom.reconfigure({ url: 'https://flow.google.com/project/aaaaaaaa-1111-2222-3333-bbbbbbbbbbbb' });   // la pestaña del proyecto NUEVO
    await recargar();
    const rOtro = await panel('empezar');
    info('(a) empezar en otro proyecto →', JSON.stringify(rOtro).slice(0, 220));
    chequeo(rOtro && !rOtro.ok && /OTRO proyecto/i.test(JSON.stringify(rOtro)), '(a) NO rechazó correr en OTRO proyecto: ' + JSON.stringify(rOtro).slice(0, 200));
    nadaSalio('(a)');
    // (b) con --reemplazar y P04 DUDOSO (storage 'dudoso') → ERR_RESUELTOS
    cargarDump('dudoso', { horas: 12 });
    dom.reconfigure({ url: 'https://flow.google.com/project/25c52755-2314-493b-8349-f910aa55fc9d' });
    await v2sArranqueFrio(DIR061);
    const antesB = clone({ prog: store.prog, cola: store.cola });
    r = await P.cli(['cola', 'H29', '--pieza', 'c1', '--reemplazar', '--esperar', '40'], 90000);
    info('(b) cola --reemplazar con P04 dudoso →', r.code, r.out.replace(/\s+/g, ' ').slice(0, 260));
    chequeo(r.code !== 0 && /dudosos|rechazados/i.test(r.out), '(b) --reemplazar con un dudoso no dio ERR_RESUELTOS: ' + r.out.slice(0, 200));
    chequeo(same(store.prog, antesB.prog) && same(store.cola, antesB.cola), '(b) tocó el storage');
    // (b2) con P04 salteado (storage 'real') --reemplazar SÍ pasa y BORRA prog: el registro de c6 en la extensión se pierde
    cargarDump('real');
    await v2sArranqueFrio(DIR061);
    r = await P.cli(['cola', 'H29', '--pieza', 'c1', '--reemplazar', '--esperar', '40'], 90000);
    const sobra = Object.keys(store.prog || {}).length;
    info('(b2) cola --reemplazar (P04 salteado) →', r.code, r.out.replace(/\s+/g, ' ').slice(0, 200), '· ítems con prog tras reemplazar:', sobra);
    chequeo(r.code === 0 && sobra === 0, '(b2) --reemplazar sin dudosos debía pasar y vaciar prog (' + sobra + ')');
    // (c) --estado con un estado.json de TU Downloads falso: lo bajado queda «en disco» y sólo corren los que faltan
    const bajados = ['c1-P02-POTE-GENERICO', 'c1-P03-CAJA-MENTRA', 'c1-P05-SACA-FRASCO'];
    const c6Bajados = c6Antes ? Object.keys(c6Antes).filter((id) => c6Antes[id].estado === 'hecho') : [];
    const est = {};
    for (const id of bajados) est[id] = { estado: 'bajado', variantes: [1, 2, 3].map((k) => 'Downloads/H29/ad1/_variantes/' + id + '__v' + k + '.mp4'), intentos: 1 };
    for (const id of c6Bajados) est[id] = { estado: 'bajado', variantes: [1, 2, 3].map((k) => 'Downloads/H29/ad6/_variantes/' + id + '__v' + k + '.mp4'), intentos: 1 };
    fs.writeFileSync(path.join(dlH, 'estado.json'), JSON.stringify(est));
    cargarDump('real');
    await v2sArranqueFrio(DIR061);
    await CF.ajustarCfg(S, { a_la_vez: 2 });
    r = await P.cli(['cola', 'H29', '--pieza', 'c1', '--estado', '--reemplazar', '--esperar', '40'], 90000);
    info('(c) cola --pieza c1 --estado --reemplazar →', r.code, r.out.replace(/\s+/g, ' ').slice(0, 240));
    chequeo(r.code === 0, '(c) falló: ' + r.out.slice(0, 200));
    const enDisco = (ids) => ids.filter((id) => prog(id).estado === 'en disco').length;
    chequeo(enDisco(bajados) === 3, '(c) c1 bajados «en disco»: ' + enDisco(bajados) + ' de 3');
    chequeo(enDisco(c6Bajados) === c6Bajados.length, '(c) c6 bajados «en disco» tras --reemplazar: ' + enDisco(c6Bajados) + ' de ' + c6Bajados.length);
    const f = await SW.actual.ctx.foto();
    chequeo(f.items.length === 25 && f.items.every((i) => i.id.startsWith('c1-')), '(c) /estado no muestra sólo c1: ' + f.items.length);
    FAV.add(itemDe('c1-IMG-ComedorDosEnvases').prompt_imagen);
    const rr = await puente('empezar');
    info('(c) empezar →', JSON.stringify(rr).slice(0, 160));
    await hasta(() => ENVIOS.length >= 3, 90e3, '(c) 3 envíos de c1');
    await puente('pausa');
    const prom = new Set(ENVIOS.map((x) => x.prompt));
    const ajenos = items().filter((i) => i.pieza !== 'c1' || bajados.includes(i.id)).filter((i) => prom.has(i.prompt_imagen) || prom.has(i.prompt_video));
    chequeo(ajenos.length === 0, '(c) salieron envíos de ítems que no debían: ' + ajenos.map((i) => i.id).join(','));
    info('(c) primeros envíos:', ENVIOS.map((x) => (x.prompt || '').slice(0, 25)).join(' | '));
    return '(a) conserva c6 · (b) ERR_RESUELTOS · (c) en disco ' + enDisco(bajados);
  },
};

(async () => {
  let resumen = '';
  try {
    if (MODO === 'gen-c6') resumen = await genC6();
    else {
      if (!E[MODO]) throw new Error('escenario desconocido: ' + MODO);
      resumen = await E[MODO]();
    }
    chequeo(!NOTAS.some((x) => /NO REAL/.test(x)), 'clic no real');
  } catch (e) {
    FALLAS.push('EXCEPCIÓN ' + (e && e.stack));
  }
  console.log('INFO\n  ' + INFO.join('\n  '));
  if (FALLAS.length) {
    console.log('LOG\n  ' + (store.log || []).slice(-30).join('\n  '));
    console.log('NOTAS ' + NOTAS.join(' | ').slice(0, 1500));
  }
  console.log(`VEREDICTO ${MODO} ${FALLAS.length ? 'FALLA' : 'OK'} · ${resumen || ''}` + (FALLAS.length ? '\n  - ' + [...new Set(FALLAS)].slice(0, 14).join('\n  - ') : ''));
  PROCS.forEach((p) => p.parar());
  process.exit(0);
})();
