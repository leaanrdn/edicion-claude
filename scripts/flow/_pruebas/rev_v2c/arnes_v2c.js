const fs = require('fs');
const path = require('path');
const vm = require('vm');
const crypto = require('crypto');
const { execFile } = require('child_process');
const ESCS = ['frases-v2c', 'freno-bajando', 'frenar-bajando', 'dudoso-cruce', 'puente-tras-recarga', 'desconocido-cuenta', 'aviso-sin-rol', 'reenvio-rechazado-puente', 'escape-tras-freno', 'iframe-cuenta'];
const MODO = process.argv[2] || 'todos';
const EXTARG = process.argv[3] && !process.argv[3].startsWith('--') ? process.argv[3] : path.join(__dirname, '..', '..', 'extension-v2');   // (26-10) por defecto, la extensión del MISMO repo: scripts/flow/_pruebas/rev_v2c/ → scripts/flow/extension-v2
if (MODO === 'todos' || MODO.includes(',')) {
  const lista = MODO === 'todos' ? (process.env.MAQ_ESCS ? process.env.MAQ_ESCS.split(',') : ESCS) : MODO.split(',');   // MAQ_ESCS: la lista propia de cada maqueta_<grupo>.js
  const iJ = process.argv.indexOf('--j');
  const J = Math.max(1, +(iJ > 0 ? process.argv[iJ + 1] : 5) || 5);
  const res = {};
  let i = 0;
  const uno = () => {
    if (i >= lista.length) return Promise.resolve();
    const m = lista[i++];
    const t0 = Date.now();
    return new Promise((ok) => execFile(process.execPath, [__filename, m, EXTARG], { windowsHide: true, timeout: 300e3, maxBuffer: 30e6 }, (e, so, se) => {
      const out = String(so) + String(se);
      res[m] = ((out.match(/^VEREDICTO .*$/m) || ['VEREDICTO ' + m + ' FALLA (sin veredicto) ' + out.slice(-800)])[0]) + ` (${((Date.now() - t0) / 1000).toFixed(0)} s)`;
      if (!/ OK/.test(res[m])) res[m] += '\n' + out.split('\n').filter((l) => /^ {2}- |^LOG|^NOTAS/.test(l)).join('\n').slice(0, 2500);
      ok();
    })).then(uno);
  };
  Promise.all(Array.from({ length: J }, uno)).then(() => {
    const malos = lista.filter((m) => !/ OK/.test(res[m].split('\n')[0]));
    lista.forEach((m) => console.log(res[m]));
    console.log(`\n${lista.length - malos.length}/${lista.length} OK` + (malos.length ? ' · FALLAN: ' + malos.join(', ') : ''));
    process.exit(malos.length ? 1 : 0);
  });
  return;
}
// (0.6.1 G4, pedido de V-final) UN escenario suelto no tenía tope (el lote de arriba mata a los 300 s): una corrida colgada quedaba
// viva para siempre. Mismo tope acá, con su VEREDICTO FALLA a la vista. MAQ_TOPE_S=<s> lo cambia; 0 lo apaga.
{
  const tope = +(process.env.MAQ_TOPE_S || 300);
  if (tope > 0) setTimeout(() => { console.log(`VEREDICTO ${MODO} FALLA · tope de ${tope} s sin veredicto (colgado)`); process.exit(1); }, tope * 1000).unref();
}

const { JSDOM } = require('C:/Users/user/Downloads/EdicionClaude/hyperframes/node_modules/.bun/jsdom@29.1.1/node_modules/jsdom');
// (0.7.0) COLA_FLOW_DOM=0311 → la MISMA Flow falsa en es-419 (variante_flow.js, en _pruebas/: __dirname es el de la maqueta
// que me junta con sus escenarios, acá en rev_v2c/). Sin la variable, la de siempre (es), igual byte a byte. Tocar una TRAMPA
// (flow-batch-info, la casita, «Configuración», un ítem del menú que la cola no usa) = FALLA del escenario que corre
const V = require(path.join(__dirname, '..', 'variante_flow.js'));
const L = V.L;
const EXT = path.resolve(EXTARG) + path.sep;
const T0 = Date.now();
const seg = () => ((Date.now() - T0) / 1000).toFixed(1) + 's';
const esperar = (ms) => new Promise((r) => setTimeout(r, ms));
const clone = (v) => (v === undefined ? undefined : JSON.parse(JSON.stringify(v)));
const SELJ = JSON.parse(fs.readFileSync(EXT + 'selectores.json', 'utf8'));
Object.assign(SELJ.tiempos, { poll_s: 1, pausa_entre_descargas_s: [0, 0], pausa_accion_s: [0, 0], pausa_entre_envios_s: [0, 0], timeout_imagen_s: 60, timeout_video_s: 60, timeout_selector_s: 6 });
SELJ.ext.espera_arranque_s = 10;
// (0.7.1 parte B) los grupos viejos: video ×3 (crean 3 tarjetas siempre) y sin la recarga ?hl=es (su página es SIEMPRE la
// misma). escenarios_cuentas.js los vuelve a los de fábrica (×1 y forzar hl) para la Flow multicuenta
Object.assign(SELJ.ext, { variantes_video: 3, forzar_hl: false });
// (0.7.2.25) el video baja en 1080p (la Flow falsa la trae, abajo) y esa espera usa timeout_descarga_mejorada_s: acá ES la de
// timeout_descarga_s, así los grupos que la achican para probar la descarga que se rinde (lentenombres, bajadaadv) siguen midiendo lo mismo
Object.defineProperty(SELJ.ext, 'timeout_descarga_mejorada_s', { get() { return SELJ.ext.timeout_descarga_s; }, enumerable: true, configurable: true });
const V2J = JSON.parse(fs.readFileSync(EXT + 'selectores-v2.json', 'utf8'));
const V2_REAL = clone(V2J);
Object.assign(V2J, { llegada_estable_ms: 150, llegada_parcial_s: 3, eleccion_aviso_s: 1, tarjeta_rara_s: 3, puente: { url: 'http://127.0.0.1:1', reintento_s: 999, tick_s: 1, empuje_s: 0.3 } });
// (cierre T3) los parches de V2J de T2 / T3 en UNA función: arnes_v2s.js (v2sFuentes) re-lee el json y los vuelve a poner con
// ella (antes los perdía y gfusion corría el límite con la máquina BLOQUEO y sus esperas reales). Un parche nuevo de V2J va ACÁ
function parchesV2J(v) {
  // (0.7.2 T2) el calendario del reintento del fallo pasajero, en segundos de prueba (el real: 30,30,30,60,60,180×5)
  v.pasajero_esperas_s = [1, 1, 1, 2, 2, 3, 3, 3, 3, 3];
  // (0.7.2 T3) el BLOQUEO de Flow (§2.4) en segundos de prueba (el real: 30,30,30 y 300,300,300; 30 min el «en límite»). (T5) el
  // LIM de 0.7.1 ya no existe: el límite sin nada nuestro en curso es SIEMPRE la máquina BLOQUEO; con algo en curso, los CUPOS
  v.reenvio_imagen_nada = false;   // (0.7.2 T3) los dudosos de IMAGEN como antes de T2 (DUDOSO + pausa); el reenvío solo de la imagen sin nada se prueba en escenarios_pasajero.js
  v.bloqueo_cortos_s = [1, 1, 1];
  v.bloqueo_enfriar_s = [2, 2, 2];
  v.limite_cuenta_olvido_s = 60;
  // (0.7.2.14 G) los grupos viejos prueban la máquina T3 del inusual (3 cortos + 3 enfriadas): el FRENO TOTAL (el default nuevo) se
  // prueba en escenarios_m14.js (m14-inusual-*), que lo vuelve a prender
  v.inusual_freno_total = false;
  // (0.7.2.16) los grupos viejos prueban el modelo MÁS BARATO de 0.7.1 parte B (cuentas sin el LP o gratis): «sólo el LP» (el default
  // nuevo, Leandro 12-11) se prueba en maqueta_flow_v2.js (sin-modelo, sin-4s) y en escenarios_cuentas.js (cu-u1*, cu-u2, cu-u4), que lo vuelve a prender
  v.video_solo_lp = false;
  return v;
}
parchesV2J(V2J);
const MANIF = JSON.parse(fs.readFileSync(EXT + 'manifest.json', 'utf8'));
const EXT_ID = crypto.createHash('sha256').update(Buffer.from(MANIF.key, 'base64')).digest('hex').slice(0, 32).replace(/./g, (c) => String.fromCharCode(97 + parseInt(c, 16)));
const SRC_COMUN = fs.readFileSync(EXT + 'comun.js', 'utf8');
const SRC_CONTENT = fs.readFileSync(EXT + 'content.js', 'utf8');
const MSG_PERDIDO = 'The message port closed before a response was received.';

// ---------------- chrome falso con contextos que se pueden MATAR
const store = {};
const CTXS = new Set();
const nunca = () => new Promise(() => {});
const BAJADO = [], AVISOS = [], BADGE = [], NOTAS = [], ENVIOS = [], CLICS = [], descargas = [];
const HOVERS = [];   // (0.7.2.13) cada movida del ratón REAL (CDP) que cae sobre una tarjeta de la grilla: {t, ms, que}
const DBG = { att: 0, det: 0, pegado: false };   // (revisión B6) chrome.debugger: adjuntados / soltados y si quedó adjuntado
const PRY = [];   // (0.7.2 T7) lo que se tocó de la LISTA de proyectos: { t, que: 'tarjeta' | 'nuevo-clic' | 'nuevo' | 'nombre', id, titulo, cuenta }
const DESCARTE = [];   // (0.7.2.13) chrome.tabs.update(id, {autoDiscardable}) del SW: {t, id, v}
const TIC_N = { n: 0, apagado: false, perdidos: 0 };   // (0.7.2.13) los «tic» del SW a la pestaña (chrome.tabs.sendMessage {type:'tic'}) · apagado: el SW «dormido», sus tic no llegan (perdidos)
const NAVS = [];   // (0.7.1 parte B) cada chrome.tabs.update de la pestaña (?hl=es, cambio de cuenta /u/N/): { t, url, enVuelo, bajando, registros }
// «bajando» = los archivos de la PÁGINA (videos / imágenes de Flow) a medio bajar; «registros» = los JSON data: que escribe el
// SW con chrome.downloads (el registro de la corrida): son del navegador, una navegación de la pestaña no los corta
const lst = (arr) => ({ addListener: (f) => arr.push(f), removeListener: (f) => { const i = arr.indexOf(f); if (i >= 0) arr.splice(i, 1); }, hasListener: (f) => arr.includes(f) });
function nuevoCtx(nombre, tm) {
  const C = { nombre, muerta: false, onMsg: [], chLs: [], pend: new Set() };
  C.t = {
    setTimeout: (f, ms, ...a) => (C.muerta ? 0 : tm.setTimeout(() => { if (!C.muerta) f(...a); }, ms)),
    setInterval: (f, ms, ...a) => (C.muerta ? 0 : tm.setInterval(() => { if (!C.muerta) f(...a); }, ms)),
    clearTimeout: (id) => tm.clearTimeout(id), clearInterval: (id) => tm.clearInterval(id),
  };
  CTXS.add(C);
  return C;
}
function avisarCambio(ch) { for (const C of CTXS) if (!C.muerta) for (const f of C.chLs) setTimeout(() => { if (!C.muerta) f(ch, 'local'); }, 0); }
function storageDe(C) {
  return {
    local: {
      get(k) { if (C.muerta) return nunca(); const ks = k == null ? Object.keys(store) : [].concat(k); const o = {}; ks.forEach((x) => { if (FLOW.alLeer) FLOW.alLeer(x); /* gancho G4/H12: FLOW.alLeer(k) se asigna desde el escenario */ if (x in store) o[x] = clone(store[x]); }); return Promise.resolve(o); },
      set(o) { if (C.muerta) return nunca(); const ch = {}; for (const [k, v] of Object.entries(o)) { ch[k] = { oldValue: store[k], newValue: clone(v) }; store[k] = clone(v); } avisarCambio(ch); return Promise.resolve(); },
      remove(k) { if (C.muerta) return nunca(); const ch = {}; for (const x of [].concat(k)) { ch[x] = { oldValue: store[x] }; delete store[x]; } avisarCambio(ch); return Promise.resolve(); },
    },
    onChanged: { addListener: (f) => C.chLs.push(f) },
  };
}
const CH = nuevoCtx('maqueta', { setTimeout, setInterval, clearTimeout, clearInterval });
const S = storageDe(CH).local;
// (27-10 v2h) respuesta HTTP falsa (para FLOW.alFetch: el escenario hace de puente, p. ej. /api/archivo)
const respuesta = (status, obj) => ({ ok: status < 400, status, json: async () => clone(obj), text: async () => JSON.stringify(obj) });
function fetchFalso(url, opts) {
  if (String(url).startsWith('ext://')) {
    const f = String(url).slice(6);
    const data = f === 'selectores.json' ? SELJ : f === 'selectores-v2.json' ? V2J : null;
    return Promise.resolve({ ok: !!data, status: data ? 200 : 404, json: async () => clone(data), text: async () => JSON.stringify(data) });
  }
  // (27-10 v2h) gancho: FLOW.alFetch(url, opts) → respuesta(…) para fingir el puente; null/undefined = apagado, como siempre
  if (typeof FLOW !== 'undefined' && FLOW.alFetch) {
    let body = null;
    try { body = opts && opts.body ? JSON.parse(opts.body) : null; } catch (e) { /* sin JSON */ }
    const r = FLOW.alFetch(String(url).replace(/^https?:\/\/[^/]+/, ''), body, opts || {});
    if (r) return Promise.resolve(r);
  }
  return Promise.reject(new Error('puente apagado (a propósito)'));
}
const SW = { actual: null };
const INST = { actual: null, n: 0 };
function aSW(msg, sender, cb) {   // runtime.sendMessage (pestaña o panel) → el service worker de AHORA
  if (FLOW.alMensajeSW) FLOW.alMensajeSW(msg);   // (revisión B5) lo que Flow hace MIENTRAS el SW atiende (p. ej. mover el foco)
  const C = SW.actual;
  if (!C || C.muerta || !C.onMsg.length) { setTimeout(() => cb && cb(undefined, MSG_PERDIDO), 0); return; }
  let done = false;
  const p = { fin: (r, err) => { if (done) return; done = true; C.pend.delete(p); setTimeout(() => cb && cb(r, err), 0); } };
  C.pend.add(p);
  const ret = C.onMsg[0](msg, sender, (r) => p.fin(r));
  if (ret !== true) p.fin(undefined);
}
function aContenido(msg) {   // tabs.sendMessage → la instancia VIVA del content script
  const I = INST.actual;
  if (!I || I.muerta || !I.onMsg.length) return Promise.reject(new Error('Could not establish connection. Receiving end does not exist.'));
  return new Promise((res) => { let done = false; const r = I.onMsg[0](msg, {}, (x) => { if (!done) { done = true; res(x); } }); if (r !== true && !done) res(undefined); });
}
let dlId = 0;
// (0.7.2 hotfix H2, prueba real 05-11) como Chrome/Brave: un downloads.download() de la extensión con `filename` (item.__pedido)
// llega al onDeterminingFilename con el nombre POR DEFECTO («descarga.json») y, si ningún listener le sugiere un nombre, queda
// ése (uniquify: «descarga (N).json» suelto en Descargas). Sin listeners, Chrome usa el `filename` pedido
let nPorDefecto = 0;
const porDefecto = () => (nPorDefecto++ ? 'descarga (' + (nPorDefecto - 1) + ').json' : 'descarga.json');
function bajar(item) {
  item.id = ++dlId;
  descargas.push(item);
  const C = SW.actual;
  const fin = (s, sinListener) => {
    const rel = ((s && s.filename) || (item.__pedido ? (sinListener ? item.__pedido : porDefecto()) : item.filename)).replace(/\\/g, '/');
    item.filename = 'C:\\Users\\user\\Downloads\\' + rel.replace(/\//g, '\\');
    if (!(item.url && item.url.startsWith('data:'))) { BAJADO.push({ final: rel, verdad: item.__verdad, t: seg() }); if (FLOW.alBajado) FLOW.alBajado(BAJADO.length); }
    setTimeout(() => { item.__fin = true; const C2 = SW.actual; if (C2 && !C2.muerta) C2.dl.forEach((f) => f({ id: item.id, state: { current: 'complete' } })); }, (typeof FLOW !== 'undefined' && FLOW.demoraFin) || 30);
  };
  if (!C || C.muerta || !C.det.length) { fin(null, true); return item.id; }
  let r = false;
  const sug = (s) => { if (!r) { r = true; fin(s); } };
  if (C.det[0](item, sug) !== true && !r) sug();
  return item.id;
}
// (0.6.1 v2q) «bajar videos» viene APAGADO por defecto; las pruebas viejas prueban el camino de BAJAR: la opción se PRENDE
// EXPLÍCITA en el arranque (el 1.er arrancarSW, después del `store.cfg = …` de cada escenarios_*.js). Las de v2q la dejan
// como viene (BAJAR_EN_ARRANQUE = false en escenarios_v2q.js).
// (0.7.1 parte B) la regla 03-11 la PRENDE por defecto: false = como viene (= prendida; la usa escenarios_cuentas.js para
// probar el defecto) · 'no' = APAGADA explícita en el arranque (los grupos que prueban «listo en Flow»: f2b, gfusion, v2q)
let BAJAR_EN_ARRANQUE = true;
// (0.7.2.13) «bajar imágenes» viene APAGADO (la elegida queda en Flow); las pruebas viejas prueban el camino de BAJAR la elegida:
// se PRENDE en el arranque (como BAJAR_EN_ARRANQUE). false = como viene (los escenarios de la 0.7.2.13 que miden el «no la bajo»)
let BAJAR_IMG_EN_ARRANQUE = true;
let arrancoSW = false;
// (0.7.2.17 A1) CF.CUENTAS_DEF quedó con UNA cuenta (leaaroldan) y la pestaña de los grupos viejos es leannnroldan: las 4 de antes van
// EXPLÍCITAS en el 1.er arrancarSW si el escenario no puso `cuentas` (un escenario que quiere la de fábrica pone `cuentas: []`)
const CUENTAS_VIEJAS = ['leannnroldan@gmail.com', 'leaaroldan@gmail.com', 'lean.rldn@gmail.com', 'kojicobeauty@gmail.com'];
// (0.7.2.17 A5: b-roll 8 s, Leandro/procedimiento 10-11) los grupos de rev2c miden modelo · costo · duración · saldo con el b-roll de
// 4 s de antes (Omni 4 s = 4, «pedí 4 s», rotar por saldo): se les pide EXPLÍCITO. El default de 8 s lo prueba la suite flow
SELJ.ext.duracion_broll = '4 s';
// (0.7.2 T7) FLOW.filtrarTabs: la pestaña falsa tiene la dirección de la página (W.location) y chrome.tabs.query filtra por sus
// patrones (como Chrome: * = cualquier cosa). Sin eso, lo de siempre (una pestaña de proyecto)
const globTab = (p) => new RegExp('^' + String(p).replace(/[.+?^${}()|[\]\\]/g, '\\$&').replace(/\*/g, '.*') + '$');
function tabMaq(id) { return typeof FLOW !== 'undefined' && FLOW.filtrarTabs ? { id, windowId: 1, active: true, url: W.location.href } : { id, windowId: 1, active: true }; }
function tabsMaq(q) {
  if (typeof FLOW === 'undefined' || !FLOW.filtrarTabs) return [{ id: 7, windowId: 1, active: true, url: V.url('https://flow.google.com/project/x') }];
  const t = tabMaq(7);
  const pats = q && q.url ? [].concat(q.url) : null;
  return !pats || pats.some((p) => globTab(p).test(t.url)) ? [t] : [];
}
function arrancarSW() {
  if (!arrancoSW && BAJAR_EN_ARRANQUE) store.cfg = { ...(store.cfg || {}), bajarVideos: BAJAR_EN_ARRANQUE !== 'no' };
  if (!arrancoSW && BAJAR_IMG_EN_ARRANQUE) store.cfg = { ...(store.cfg || {}), bajarImagenes: true };   // (0.7.2.13)
  if (!arrancoSW && !(store.cfg && 'cuentas' in store.cfg)) store.cfg = { ...(store.cfg || {}), cuentas: CUENTAS_VIEJAS.slice() };   // (0.7.2.17 A1)
  arrancoSW = true;
  const C = nuevoCtx('sw', { setTimeout, setInterval, clearTimeout, clearInterval });
  Object.assign(C, { det: [], dl: [], detach: [], alarm: [], notif: [], upd: [] });   // (ronda 3) upd = chrome.tabs.onUpdated
  const chrome = {
    storage: storageDe(C),
    runtime: { id: EXT_ID, lastError: undefined, getManifest: () => ({ version: MANIF.version }), getURL: (p) => 'ext://' + p, onInstalled: lst([]), onStartup: lst([]), onMessage: lst(C.onMsg),
      // (27-10 v2h) chrome.runtime.reload(): muere ESTE SW, el content script queda huérfano y arranca un SW nuevo (recargarExtension)
      reload: () => { if (C.muerta) return; RECARGAS.ext.push(seg()); setTimeout(recargarExtension, 0); } },
    tabs: { onUpdated: lst(C.upd), sendMessage: (tab, msg) => (C.muerta ? nunca() : (msg && msg.type === 'tic' && TIC_N.apagado) ? (TIC_N.perdidos++, Promise.resolve(undefined)) : ((msg && msg.type === 'tic' && TIC_N.n++), aContenido(msg))), get: async (id) => tabMaq(id), query: async (q) => tabsMaq(q),   // (0.7.2 T7) tabMaq / tabsMaq
      // (0.7.1 parte B) ?hl=es y el cambio de cuenta: la pestaña SE VA (muere el content script, página nueva, content script nuevo)
      update: async (id, o) => { if (C.muerta) return nunca(); if (o && !('url' in o) && 'autoDiscardable' in o) { DESCARTE.push({ t: seg(), id, v: o.autoDiscardable }); return { id, autoDiscardable: o.autoDiscardable }; }   // (0.7.2.13) no navega
        const url = String((o && o.url) || ''); NAVS.push({ t: seg(), ms: Date.now(), url, enVuelo: [...GENS.values()].filter((G) => !G.listo).length, bajando: descargas.filter((x) => !x.__fin && !String(x.url).startsWith('data:')).length, registros: descargas.filter((x) => !x.__fin && String(x.url).startsWith('data:')).length }); NOTAS.push(seg() + ' NAVEGA ' + url); setTimeout(() => { (FLOW.alNavegar || navegarA)(url); }, 0); return { id }; },
      // (27-10 v2h) F5 de la pestaña = la recarga de siempre del arnés (página redibujada + content script nuevo)
      reload: async (id) => { if (C.muerta) return nunca(); RECARGAS.f5.push({ id, t: seg() }); setTimeout(() => { recargar(); }, 0); } },
    windows: { update: async () => {} },
    action: { setBadgeText: async (o) => { if (!C.muerta && BADGE[BADGE.length - 1] !== o.text) BADGE.push(o.text); }, setBadgeBackgroundColor: async () => {}, setTitle: async () => {} },
    sidePanel: { setPanelBehavior: async () => {} },
    alarms: { get: async () => null, create: () => {}, onAlarm: lst(C.alarm) },
    notifications: { create: async (id, o) => { if (!C.muerta) AVISOS.push({ id, ...o, t: seg() }); return id; }, clear: async () => true, onClicked: lst(C.notif) },
    debugger: { onDetach: lst(C.detach), attach: async () => { if (!C.muerta) { DBG.att++; DBG.pegado = true; } }, detach: async () => { if (!C.muerta) { DBG.det++; DBG.pegado = false; } }, sendCommand: async (t, m, p) => { if (C.muerta) return nunca(); if (m === 'Input.dispatchKeyEvent') teclaCdp(p); else raton(p); } },
    downloads: {
      onDeterminingFilename: lst(C.det), onChanged: lst(C.dl),
      search: async (q) => { if (q.id) return descargas.filter((x) => x.id === q.id); const re = new RegExp(q.filenameRegex); return descargas.filter((x) => re.test(x.filename)); },
      download: async (o) => bajar({ url: o.url, filename: 'descarga.json', __pedido: o.filename, byExtensionId: EXT_ID, mime: 'application/json' }),   // (hotfix H2) Chrome no le pasa el pedido al listener
    },
  };
  const ctx = { chrome, console, setTimeout: C.t.setTimeout, clearTimeout: C.t.clearTimeout, setInterval: C.t.setInterval, clearInterval: C.t.clearInterval, URL, AbortController, fetch: fetchFalso };
  ctx.self = ctx;
  ctx.importScripts = (f) => vm.runInContext(fs.readFileSync(EXT + f, 'utf8'), ctx);
  vm.createContext(ctx);
  vm.runInContext(fs.readFileSync(EXT + 'background.js', 'utf8'), ctx);
  C.ctx = ctx;
  SW.actual = C;
  return C;
}
function reiniciarSW() {
  const C = SW.actual;
  C.muerta = true;
  CTXS.delete(C);
  for (const p of [...C.pend]) p.fin(undefined, MSG_PERDIDO);
  NOTAS.push(seg() + ' REINICIO del service worker');
  arrancarSW();
}
// (27-10 v2h) chrome.runtime.reload() de verdad: el SW muere, el content script de cada pestaña queda HUÉRFANO (sin chrome.*:
// acá, muerto) hasta un F5 (chrome.tabs.reload → recargar()), y arranca un SW nuevo con los archivos del disco
// (FLOW.versionNueva = la versión que «trae el disco»). El storage queda.
const RECARGAS = { ext: [], f5: [] };
function recargarExtension() {
  const C = SW.actual;
  C.muerta = true;
  CTXS.delete(C);
  for (const p of [...C.pend]) p.fin(undefined, MSG_PERDIDO);
  const I = INST.actual;
  if (I && !I.muerta) { I.muerta = true; CTXS.delete(I); }
  if (typeof FLOW !== 'undefined' && FLOW.versionNueva) MANIF.version = FLOW.versionNueva;
  NOTAS.push(seg() + ' RECARGA de la EXTENSIÓN (v' + MANIF.version + ')');
  arrancarSW();
}

// ---------------- la página de Flow (la de rev_maqueta.js) + ganchos por escenario
// (0.7.1 parte B) la plantilla queda en PAGINA: la Flow multicuenta (navegarA) la redibuja en el idioma de cada cuenta
const PAGINA = `<!doctype html><html><body>
<button aria-label="Activador de ajustes">tune</button>
<div id="aj" hidden>
 <div role="radio" g="m" aria-checked="true">image Imagen</div><div role="radio" g="m" aria-checked="false">videocam Vídeo</div>
 <div role="radio" g="f" aria-checked="false">crop_free Fotogramas</div><div role="radio" g="f" aria-checked="true">chrome_extension Ingredientes</div>
 <div role="radio" g="r" aria-checked="false">crop_16_9 16:9</div><div role="radio" g="r" aria-checked="false">crop_9_16 9:16</div>
 <div role="radio" g="d" aria-checked="false">4 s</div><div role="radio" g="d" aria-checked="false">6 s</div><div role="radio" g="d" aria-checked="true">8 s</div>
 <div role="radio" g="x" aria-checked="false">x1</div><div role="radio" g="x" aria-checked="false">x3</div>
 <button aria-label="Seleccionar familia de modelos">Nano Banana Pro</button>
</div>
<div id="mm" role="menu" hidden></div>
<div id="mt" role="menu" hidden></div>
<main id="grilla">
 <div class="tile"><img data-media-id="prod1" src="https://flow.google.com/asb/prod1=s512" alt="productoMentra"><button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button></div>
 <div class="tile"><img data-media-id="suj0" src="https://flow.google.com/asb/suj0=s512" alt="sujeto"><button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button></div>
</main>
<footer><a href="#">Política de privacidad</a> · <a href="#">Condiciones del servicio</a></footer>
<div id="composer">
 <div id="chips"></div>
 <button id="inicio">Inicio</button>
 <button aria-label="Añadir ingredientes a ventana para peticiones">add</button>
 <div class="ProseMirror" contenteditable="true"></div>
 <div id="costo">La generación consumirá 0 puntos</div>
 <button aria-label="Iniciar generación">arrow_forward</button>
</div></body></html>`;
const dom = new JSDOM(V.html(PAGINA), { pretendToBeVisual: true, runScripts: 'outside-only', url: V.url('https://flow.google.com/project/25c52755-2314-493b-8349-f910aa55fc9d') });
const W = dom.window;
const d = W.document;
const $ = (s) => d.querySelector(s);
const RELOJ = { off: 0 };
const realNow = W.Date.now.bind(W.Date);
W.Date.now = () => realNow() + RELOJ.off;
const pos = new W.WeakMap();
const porCentro = new Map();
let celda = 0;
const oculto = (el) => { for (let e = el; e && e.nodeType === 1; e = e.parentElement) if (e.hasAttribute('hidden') || e.style.display === 'none') return true; return false; };
W.Element.prototype.getBoundingClientRect = function () {
  if (!this.isConnected || oculto(this)) return { left: 0, top: 0, right: 0, bottom: 0, width: 0, height: 0, x: 0, y: 0 };
  if (!pos.has(this)) {
    const i = celda++;
    const r = { left: (i % 40) * 25 + 2, top: Math.floor(i / 40) * 25 + 2, width: +this.getAttribute('data-maq-w') || 20, height: +this.getAttribute('data-maq-h') || 20 };
    pos.set(this, r);
    porCentro.set((r.left + r.width / 2) + ',' + (r.top + r.height / 2), new W.WeakRef(this));
  }
  const r = pos.get(this);
  return { ...r, right: r.left + r.width, bottom: r.top + r.height, x: r.left, y: r.top };
};
d.elementFromPoint = (x, y) => { const w = porCentro.get(x + ',' + y) || porCentro.get(Math.round(x) + ',' + Math.round(y)); const el = w && w.deref(); return el && el.isConnected && !oculto(el) ? el : null; };
W.Element.prototype.scrollIntoView = function () {};
// (0.7.2 H5) la GRILLA QUE SCROLLEA, como la de Flow. Opt-in (scrActivar, desde escenarios_vista.js): con SCR.on apagado todo queda
// igual byte a byte. #grilla = un contenedor overflow-y:auto de SCR.alto px a la derecha (x ≥ SCR.x0, lejos de las celdas de
// siempre), una fila de SCR.fila px por tarjeta (la más nueva arriba, como Flow; SIN el «scroll anchoring» de Chrome: lo que se
// agrega arriba corre lo de abajo, el peor caso); scrollTop / scrollHeight / clientHeight de verdad; elementFromPoint sólo ve lo
// que queda DENTRO de la ventana de la grilla; scrollIntoView de una tarjeta la centra. Cada movimiento queda en SCR.movs
// ({de: 'ext' (scrollTop de la extensión) | 'ext-siv' (su scrollIntoView) | 'Flow' | 'Leandro', desde, a}) y dispara un 'scroll'.
// SCR.barra: la barra de la cuenta (#barra-cuenta) se esconde con la grilla corrida (la «barra de arriba» fuera de la vista) ·
// SCR.subeAlEnviar: Flow sube la grilla a 0 a los SCR.subeMs (300) ms de cada envío · SCR.menuHover: «Más opciones» de una
// tarjeta sólo se ve con el ratón encima (como en Flow) · scrollLeandro(y) = la rueda de Leandro (wheel isTrusted + el scroll)
const SCR = { on: false, y0: 100, alto: 600, fila: 100, x0: 1100, top: 0, barra: false, subeAlEnviar: false, subeMs: 300, menuHover: false, sobre: null, movs: [] };
const filasScr = () => [...d.querySelectorAll('#grilla > .tile')];
const enGrilla = (el) => { const G = d.getElementById('grilla'); return !!G && (el === G || G.contains(el)); };
const mkR = (l, t, w, h) => ({ left: l, top: t, width: w, height: h, right: l + w, bottom: t + h, x: l, y: t });
function rectScr(el) {
  if (!el.isConnected || oculto(el)) return mkR(0, 0, 0, 0);
  if (el.id === 'grilla') return mkR(SCR.x0 - 10, SCR.y0, 520, SCR.alto);
  const tile = el.closest('#grilla > .tile');
  if (!tile) return mkR(SCR.x0 - 10, SCR.y0, 520, 0);
  const tt = SCR.y0 + filasScr().indexOf(tile) * SCR.fila - SCR.top;
  if (el === tile) return mkR(SCR.x0, tt, 500, SCR.fila - 4);
  if (SCR.menuHover && el.matches('[aria-label="Más opciones"]') && tile !== SCR.sobre) return mkR(0, 0, 0, 0);
  const k = [...tile.querySelectorAll('*')].indexOf(el);
  return mkR(SCR.x0 + 5 + (k % 16) * 30, tt + 5 + Math.floor(k / 16) * 30, 20, 20);
}
{
  const rectBase = W.Element.prototype.getBoundingClientRect;
  W.Element.prototype.getBoundingClientRect = function () { return SCR.on && enGrilla(this) ? rectScr(this) : rectBase.call(this); };
  const efpBase = d.elementFromPoint;
  d.elementFromPoint = (x, y) => {
    if (SCR.on && x >= SCR.x0 - 10) {
      if (y < SCR.y0 || y >= SCR.y0 + SCR.alto) return null;
      for (const t of filasScr()) {
        const r = rectScr(t);
        if (!(r.height > 0) || y < r.top || y >= r.bottom || x < r.left || x >= r.right) continue;
        for (const e of [...t.querySelectorAll('*')].reverse()) { const q = rectScr(e); if (q.width > 0 && x >= q.left && x < q.right && y >= q.top && y < q.bottom) return e; }
        return t;
      }
      return d.getElementById('grilla');
    }
    const el = efpBase(x, y);
    return el && SCR.on && enGrilla(el) ? null : el;   // una celda vieja de la grilla (de antes de prenderla) ya no está ahí
  };
}
function barraScr() { const b = d.getElementById('barra-cuenta'); if (b && SCR.barra) b.style.display = SCR.top > 0 ? 'none' : ''; }
function moverGrilla(v, de) {
  const max = Math.max(0, filasScr().length * SCR.fila - SCR.alto);
  const y = Math.max(0, Math.min(max, Math.round(+v || 0)));
  if (y === SCR.top) return false;
  SCR.movs.push({ t: seg(), ms: Date.now(), de, desde: SCR.top, a: y });
  SCR.top = y;
  barraScr();
  setTimeout(() => { const G = d.getElementById('grilla'); if (G) G.dispatchEvent(new W.Event('scroll')); }, 0);
  perezosaCargar();
  return true;
}
// (0.7.2.31, FORMATOS-13 23-11) SCR.perezosa = {lote, ms}: la grilla PEREZOSA de la Flow real (`mirar`: 7 tarjetas y «Cargando…»
// con ~120 en el proyecto). SCR.pend = las tarjetas que todavía NO están en el DOM (en orden, la más nueva primero): llegan de a
// `lote`, `ms` después de que la grilla toca el fondo. Sin SCR.perezosa, igual byte a byte
function perezosaCargar() {
  const P = SCR.perezosa;
  if (!P || !SCR.pend || !SCR.pend.length || SCR.cargando) return;
  if (SCR.top + SCR.alto < filasScr().length * SCR.fila - 1) return;
  SCR.cargando = true;
  setTimeout(() => { SCR.cargando = false; const G = d.getElementById('grilla'); if (G) G.append(...SCR.pend.splice(0, P.lote || 7)); }, P.ms || 400);
}
W.Element.prototype.scrollIntoView = function () {
  if (!SCR.on || !enGrilla(this) || this.id === 'grilla') return;
  const t = this.closest('#grilla > .tile');
  if (t) moverGrilla(filasScr().indexOf(t) * SCR.fila + SCR.fila / 2 - SCR.alto / 2, 'ext-siv');
};
function scrActivar(o = {}) {
  Object.assign(SCR, o, { on: true });
  const G = d.getElementById('grilla');
  G.style.overflowY = 'auto';
  Object.defineProperty(G, 'scrollTop', { configurable: true, get: () => SCR.top, set: (v) => { moverGrilla(v, 'ext'); } });
  Object.defineProperty(G, 'scrollHeight', { configurable: true, get: () => filasScr().length * SCR.fila });
  Object.defineProperty(G, 'clientHeight', { configurable: true, get: () => SCR.alto });
  const n = o.relleno == null ? 10 : o.relleno;   // tarjetas viejas del proyecto (arriba de prod1 y suj0), para que haya que scrollear
  for (let i = n; i >= 1; i--) {
    const t = d.createElement('div');
    t.className = 'tile';
    t.innerHTML = `<img data-media-id="f${i}" src="https://flow.google.com/asb/f${i}=s512" alt="Generated image">${botones()}`;
    G.prepend(t);
  }
  barraScr();
}
function scrollLeandro(y) {
  const G = d.getElementById('grilla');
  const e = W.WheelEvent ? new W.WheelEvent('wheel', { bubbles: true, cancelable: true, deltaY: y - SCR.top }) : new W.Event('wheel', { bubbles: true, cancelable: true });
  e.__cdp = true;   // isTrusted (el proxy de addEventListener): es la rueda de Leandro
  G.dispatchEvent(e);
  moverGrilla(y, 'Leandro');
}
// la primera tarjeta a la vista de la grilla (lo que mira Leandro) y su distancia al borde de arriba
function primeraVisible() {
  for (const t of filasScr()) { const r = rectScr(t); if (r.height > 0 && r.bottom > SCR.y0 + 1) return { el: t, off: r.top - SCR.y0, i: filasScr().indexOf(t) }; }
  return null;
}
// (G4/H12) jsdom no trae DataTransfer ni DragEvent: subirSujeto() los usa para soltar la foto del sujeto (como maqueta_flow_v2.js)
if (!W.DataTransfer) W.DataTransfer = class { constructor() { const files = []; this.files = files; this.items = { add: (f) => files.push(f) }; } };
if (!W.DragEvent) W.DragEvent = class extends W.Event { constructor(t, o = {}) { super(t, o); this.dataTransfer = o.dataTransfer; } };
Object.defineProperty(W.HTMLElement.prototype, 'innerText', { get() { return oculto(this) ? '' : L.nueva ? V.textoVisible(this, oculto) : this.textContent; } });   // (0.7.0) es-419: sin lo oculto, como Chrome
const FLOW = { alEnviar: null, alEscribir: null, alMenu: null, reut: false, perderClic: false, cupos: null, cupoDura: 0 };
let nEscrito = 0, selTodo = null;
// (0.7.2.16) como el NAVEGADOR (= maqueta_cortes_v2.js): después de selectAll (en un input, también su select()), insertText
// REEMPLAZA; si no, AGREGA al final
d.execCommand = (cmd, ui, val) => {
  const a = d.activeElement;
  if (cmd === 'selectAll') { selTodo = a; return true; }
  if (cmd !== 'insertText' || !a) return true;
  const inp = 'value' in a;
  const antes = selTodo === a || (inp && a.selectionStart === 0 && a.selectionEnd === a.value.length) ? '' : inp ? a.value : a.textContent;
  selTodo = null;
  if (inp) a.value = antes + val; else a.textContent = antes + val;
  if (a.classList && a.classList.contains('ProseMirror') && val && FLOW.alEscribir) FLOW.alEscribir(val, ++nEscrito);
  return true;
};
const add = W.EventTarget.prototype.addEventListener;
W.EventTarget.prototype.addEventListener = function (t, f, o) {
  const g = typeof f === 'function' ? (e) => f(e.__cdp ? new Proxy(e, { get: (x, p) => (p === 'isTrusted' ? true : (typeof x[p] === 'function' ? x[p].bind(x) : x[p])) }) : e) : f;
  return add.call(this, t, g, o);
};
let MAQ = 0;   // > 0: el clic lo hace la maqueta («Leandro» o Flow), no la extensión
const descr = (el) => (el && el.getAttribute && (el.getAttribute('aria-label') || '')) || String((el && el.textContent) || '').trim().slice(0, 30);
d.addEventListener('click', (e) => { if (!MAQ) CLICS.push({ t: seg(), que: descr(e.target), cdp: !!e.__cdp }); }, true);
// (0.7.2.13) FLOW.alRaton(p, el) → otro elemento = el evento cae ahí (un cartel encima del botón) · FLOW.ecoTarde (ms): el eco del
// mousemove llega tarde (timers del arnés, sin frenar)
function raton(p) {
  const el0 = d.elementFromPoint(p.x, p.y) || d.body;
  const el = (FLOW.alRaton && FLOW.alRaton(p, el0)) || el0;
  const mk = (type) => { const e = new W.MouseEvent(type, { bubbles: true, cancelable: true, clientX: p.x, clientY: p.y }); e.__cdp = true; el.dispatchEvent(e); };
  if (p.type === 'mouseMoved') { if (FLOW.ecoTarde > 0) setTimeout(() => mk('mousemove'), FLOW.ecoTarde); else mk('mousemove'); }
  if (p.type === 'mouseMoved' && el.closest && el.closest('.tile')) HOVERS.push({ t: seg(), ms: Date.now(), que: descr(el) || el.tagName });   // (0.7.2.13)
  if (p.type === 'mouseMoved' && SCR.on) SCR.sobre = (el.closest && el.closest('#grilla > .tile')) || null;   // (H5) el hover de la tarjeta
  if (p.type === 'mousePressed') mk('mousedown');
  if (p.type === 'mouseReleased') { mk('mouseup'); mk('click'); }
}
// (0.7.2 T7) una tecla REAL por el depurador (Input.dispatchKeyEvent): al elemento con el foco, isTrusted (como el ratón)
function teclaCdp(p) {
  const el = d.activeElement || d.body;
  const e = new W.KeyboardEvent(p.type === 'keyUp' ? 'keyup' : 'keydown', { key: p.key, code: p.code, keyCode: p.windowsVirtualKeyCode, bubbles: true, cancelable: true });
  e.__cdp = true;
  if (p.type !== 'keyUp') NOTAS.push(seg() + ' TECLA real ' + p.key + ' en ' + (descr(el) || el.tagName));
  el.dispatchEvent(e);
}
// (0.7.2 hotfix H1) el diálogo modal «Derechos para usar esta imagen» que Flow abre al SUBIR una imagen (prueba real 05-11 16:00):
// la subida no sigue hasta tocar su botón con un clic REAL (uno sintético = «CLIC NO REAL» y no cierra). o.boton (def. «Aceptar», el
// texto que vio Leandro) · o.cancelar (def. «Cancelar») · o.veces (cuántas subidas lo muestran; def. 1: la primera de la cuenta) ·
// o.vuelve (revisión B7: tras un «Aceptar» NUESTRO se vuelve a abrir a los 300 ms, como si no quedara; D.basta() lo corta).
// → D: D.alSoltar(seguir) en el drop (lo abre, o sigue si ya no toca) · D.abierto() · D.aceptarMano() (Leandro lo toca en Flow) ·
// contadores D.abiertos / D.aceptados / D.cancelados / D.noReal / D.vueltas
function derechosFalso(o = {}) {
  const D = { abiertos: 0, aceptados: 0, cancelados: 0, noReal: 0, vueltas: 0, el: null, mano: false, vuelve: !!o.vuelve };
  const boton = o.boton || 'Aceptar';
  D.abierto = () => !!(D.el && D.el.isConnected);
  D.basta = () => { D.vuelve = false; };
  D.alSoltar = (seguir) => {
    if (D.abiertos >= (o.veces || 1)) { seguir(); return; }
    abrir(seguir);
  };
  const abrir = (seguir) => {
    D.abiertos++;
    const w = d.createElement('div');
    w.className = 'cdk-overlay-pane';
    w.innerHTML = `<div role="dialog" aria-modal="true" aria-labelledby="der-t"><h2 id="der-t">Derechos para usar esta imagen</h2><p>Asegúrate de tener los derechos necesarios del contenido o los archivos que subas, incluido el contenido de menores de edad. No generes contenido que infrinja los derechos de otras personas.</p><div><button class="der-cancelar">${o.cancelar || 'Cancelar'}</button><button class="der-aceptar">${boton}</button></div></div>`;
    d.body.appendChild(w);
    D.el = w;
    NOTAS.push(seg() + ' AVISO DE DERECHOS abierto');
    w.querySelector('.der-aceptar').addEventListener('click', (e) => {
      if (!e.isTrusted && !D.mano) { D.noReal++; NOTAS.push(seg() + ' CLIC NO REAL en «' + boton + '» del aviso de derechos'); return; }
      D.aceptados++;
      NOTAS.push(seg() + ' AVISO DE DERECHOS aceptado' + (D.mano ? ' (Leandro)' : ''));
      w.remove();
      D.el = null;
      if (D.vuelve && !D.mano) { D.vueltas++; setTimeout(() => abrir(seguir), 300); return; }   // (revisión B7) no quedó: vuelve
      seguir();
    });
    w.querySelector('.der-cancelar').addEventListener('click', () => { D.cancelados++; NOTAS.push(seg() + ' AVISO DE DERECHOS cancelado'); w.remove(); D.el = null; });
  };
  D.aceptarMano = () => {
    if (!D.abierto()) return false;
    D.mano = true;
    MAQ++;
    try { D.el.querySelector('.der-aceptar').click(); } finally { MAQ--; D.mano = false; }
    return true;
  };
  return D;
}
// (0.7.2 hotfix H4) un CARTEL de Flow cualquiera (el de NOVEDADES «Ver todos los registros de cambios · Empezar» de lean.rldn 16:59,
// o uno que la extensión no conoce): o.titulo · o.texto · o.boton (el que lo cierra, con clic REAL; uno sintético = «CLIC NO REAL») ·
// o.otros (más botones: tocarlos se cuenta en D.tocados y no lo cierra) · o.veces (cuántos drops lo abren; def. 1) · o.tapa
// (mientras está abierto, un drop NO llega a la página: cae adentro del cartel, como el drop al centro en la Flow real).
// → D: D.abrir(seguir) · D.alSoltar(seguir) · D.abierto() · D.cerrarMano() (Leandro lo cierra en Flow) · D.abiertos / D.cerrados /
// D.noReal / D.tocados
const TAPAN = [];
function cartelFalso(o = {}) {
  const D = { abiertos: 0, cerrados: 0, noReal: 0, tocados: [], el: null, mano: false };
  const boton = o.boton || 'Cerrar';
  const nombre = o.titulo || 'cartel';
  D.abierto = () => !!(D.el && D.el.isConnected);
  D.abrir = (seguir) => {
    D.abiertos++;
    const w = d.createElement('div');
    w.className = 'cdk-overlay-pane';
    const otros = (o.otros || []).map((x) => `<button class="cartel-otro">${x}</button> `).join('');
    w.innerHTML = `<div role="dialog" aria-modal="true"><h2>${nombre}</h2> <p>${o.texto || ''}</p> <div>${otros}<button class="cartel-cerrar">${boton}</button></div></div>`;
    d.body.appendChild(w);
    D.el = w;
    NOTAS.push(seg() + ' CARTEL «' + nombre + '» abierto');
    w.querySelector('.cartel-cerrar').addEventListener('click', (e) => {
      if (!e.isTrusted && !D.mano) { D.noReal++; NOTAS.push(seg() + ' CLIC NO REAL en «' + boton + '» del cartel «' + nombre + '»'); return; }
      D.cerrados++;
      NOTAS.push(seg() + ' CARTEL «' + nombre + '» cerrado' + (D.mano ? ' (Leandro)' : ''));
      w.remove();
      D.el = null;
      if (seguir) seguir();
    });
    w.querySelectorAll('.cartel-otro').forEach((b) => b.addEventListener('click', () => { D.tocados.push(b.textContent); NOTAS.push(seg() + ' tocó «' + b.textContent + '» del cartel «' + nombre + '»'); }));
  };
  // (o.tarde ms: sale A MITAD de la espera de la subida, no junto con el drop)
  D.alSoltar = (seguir) => { if (D.abiertos >= (o.veces || 1)) { seguir(); return; } if (o.tarde) setTimeout(() => D.abrir(seguir), o.tarde); else D.abrir(seguir); };
  D.cerrarMano = () => {
    if (!D.abierto()) return false;
    D.mano = true;
    MAQ++;
    try { D.el.querySelector('.cartel-cerrar').click(); } finally { MAQ--; D.mano = false; }
    return true;
  };
  if (o.tapa) TAPAN.push(D);
  return D;
}
// lo que tapa el centro de la página: un cartel con tapa abierto o (FLOW.listaTapa, lean.rldn 17:02, el proyecto vacío) la lista de recursos
const tapado = () => (TAPAN.some((c) => c.abierto()) ? 'un cartel' : FLOW.listaTapa && $('#lb') ? 'la lista de recursos' : '');
const cartelTxt = (c) => 'abiertos ' + c.abiertos + ' · cerrados ' + c.cerrados + ' · no reales ' + c.noReal + ' · tocados ' + (c.tocados.join('/') || '0');
const radioDe = (l) => [...d.querySelectorAll('[role=radio]')].find((r) => r.textContent.trim().endsWith(l));
const marcado = (l) => { const r = radioDe(l); return !!r && r.getAttribute('aria-checked') === 'true'; };   // (0.7.0) el radio puede no estar (duración según el modelo)
let modelo = 'Nano Banana Pro';
// (0.7.1 parte B) el costo de V.costoDe (Fast 20 · Lite 10 · LP e imágenes 0 · Omni según resolución y duración). Diferido: el
// panel es-419 redibuja duración y resolución DESPUÉS del modelo; también con cada radio. PRECIOS = lo que cambia la cuenta de
// la página (la Flow multicuenta); FLOW.subaAlAbrir() = cuánto MÁS muestra la página al ABRIR el panel sin tocar nada (el
// «costo distinto al elegido» de escenarios_cuentas) · FLOW.extraCosto = cuánto más cobra la página AHORA (todos los modelos)
const PRECIOS = {};
const costoAhora = () => { const r = V.marcados(d); return V.costoDe(modelo, r.res, r.dur, PRECIOS) + (FLOW.extraCosto || 0); };
const costoTxt = (extra) => { const c = $('#costo'); if (c) c.textContent = L.costo(costoAhora() + (extra || 0)); };
const costo = () => setTimeout(() => costoTxt(0), 0);
d.addEventListener('click', (e) => { if (e.target.closest && e.target.closest('[role=radio]')) costo(); });
const VERDAD = new Map();
const GENS = new Map();
const RESETEOS = [];   // (0.7.1 parte B) lo que la Flow falsa pisó al elegir el modelo / la resolución (cuenta con «resetea»)
const FAV = new Set();
const TOASTS = [];
let gen = 0;
const claveDeSrc = (s) => (/asb\/([\w-]+)=/.exec(s || '') || [0, ''])[1];
// (0.7.1 parte B) ct = la cuenta de la página en la Flow multicuenta: V.ajustes con SUS modelos en los dos idiomas (en es, el
// botón abre y cierra y los nombres van sin ícono, como la de siempre). Sin ct, lo de siempre
function montarAjustes(ct) {
if (ct) {
  V.ajustes({ d, marcado, getModelo: () => modelo, setModelo: (m) => { modelo = m; $('[aria-label="Seleccionar familia de modelos"]').textContent = m; costo(); },
    vid: ct.vid, img: ct.img, gratis: !!ct.gratis, toggle: !L.nueva, sinIcono: !L.nueva, alAbrir: () => setTimeout(() => costoTxt(FLOW.subaAlAbrir ? FLOW.subaAlAbrir() : 0), 0),
    resetea: !!ct.resetea, alResetear: (que) => { RESETEOS.push({ t: seg(), que }); NOTAS.push(seg() + ' RESETEA ' + que); } });
  if (L.nueva) V.capas(d, (t) => { NOTAS.push(seg() + ' ' + t); if (/^TRAMPA/.test(t)) FALLAS.push(t); });
} else if (!L.nueva) {   // la de siempre (es)
  $('[aria-label="Activador de ajustes"]').addEventListener('click', () => { $('#aj').toggleAttribute('hidden'); });
  d.querySelectorAll('[role=radio]').forEach((r) => r.addEventListener('click', () => { d.querySelectorAll(`[role=radio][g=${r.getAttribute('g')}]`).forEach((o) => o.setAttribute('aria-checked', String(o === r))); }));
  $('[aria-label="Seleccionar familia de modelos"]').addEventListener('click', () => {
    const ops = marcado('Imagen') ? ['Nano Banana Pro', 'Nano Banana 2 Lite', 'Nano Banana 2.1'] : ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Veo 3.1 - Lite [Lower Priority]'];
    $('#mm').innerHTML = ops.map((o) => `<div role="menuitem">${o}</div>`).join('');
    $('#mm').querySelectorAll('[role=menuitem]').forEach((m) => m.addEventListener('click', () => { modelo = m.textContent; $('[aria-label="Seleccionar familia de modelos"]').textContent = modelo; $('#mm').hidden = true; costo(); }));
    $('#mm').hidden = false;
  });
} else {   // (0.7.0) es-419: panel que sólo abre, radios según el modelo, menús con ícono y capas con fondo (variante_flow.js)
  V.ajustes({ d, marcado, getModelo: () => modelo, setModelo: (m) => { modelo = m; $('[aria-label="Seleccionar familia de modelos"]').textContent = m; costo(); } });
  V.capas(d, (t) => { NOTAS.push(seg() + ' ' + t); if (/^TRAMPA/.test(t)) FALLAS.push(t); });   // cada escenario tiene su FALLAS: la trampa cae ahí
}
}
montarAjustes(null);
// (0.7.0) es-419: un Escape SINTÉTICO no cierra nada (medido en el menú de la tarjeta); la tecla real, sí
d.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && (!L.nueva || e.isTrusted)) {
    $('#mm').hidden = true; $('#mt').hidden = true;
    if (FLOW.listaTapa && $('#lb')) { $('#lb').remove(); for (const f of [...d.querySelectorAll('.cdk-overlay-backdrop')]) f.remove(); NOTAS.push(seg() + ' LISTA cerrada (Escape)'); }   // (0.7.2 hotfix H4)
  }
});
function chip(src) {
  const c = d.createElement('flow-image-ingredient-chip');
  // 27-10: como la Flow real (la «×» es un mat-icon «cancel» transparente hasta el hover, no un img[alt=cancel])
  c.innerHTML = `<button class="chip-container" aria-label="Ingrediente"><div class="chip-image-wrapper"><img alt="Imagen del ingrediente" class="chip-image" src="${src}"></div><div class="hover-icon-overlay" style="opacity:0"><mat-icon role="img" class="mat-icon hover-icon google-symbols" aria-hidden="true">cancel</mat-icon></div></button>`;
  c.querySelector('mat-icon.hover-icon').addEventListener('click', (e) => { if (e.__cdp) { c.remove(); if ($('#inicio')) $('#inicio').innerHTML = L.inicio; } });
  $('#chips').appendChild(c);
}
// (0.7.2.13) FLOW.ordenLista: la lista trae el desplegable del orden («Recientes ▴» → un menú aparte: Recientes / Más usados / Más
// recientes / Más antiguos / Favoritos) y las pestañas (Todo / Imágenes / Vídeos), como la captura de Leandro del 05-11. LISTA = lo
// elegido (Flow lo recuerda entre aperturas); cada cambio queda en NOTAS («ORDEN x» / «PESTAÑA x») · FLOW.listaMax: la lista trae
// sólo las N primeras (las más recientes de la grilla). Sin nada de eso, la lista de siempre (byte a byte)
const LISTA = { orden: 'Recientes', pestana: 'Todo' };
const ORDENES = ['Recientes', 'Más usados', 'Más recientes', 'Más antiguos', 'Favoritos'];
const PESTANAS = [['grid_view', 'Todo'], ['image', 'Imágenes'], ['videocam', 'Vídeos']];
function abrirLista(e) {
  if (!e.__cdp) return;
  const htmlOpciones = () => {
    let recursos = [...d.querySelectorAll('#grilla img[data-media-id]')].map((i) => ({ src: i.src, t: i.alt, fav: !!i.closest('.tile').querySelector('[aria-label="' + L.favSi + '"]') }));
    if (FLOW.ordenLista && LISTA.orden === 'Favoritos') recursos = recursos.filter((r) => r.fav);
    if (FLOW.ordenLista && LISTA.pestana === 'Vídeos') recursos = [];
    if (FLOW.listaMax) recursos = recursos.slice(0, FLOW.listaMax);
    return recursos.map((r) => `<div role="option"><img src="${r.src.replace('=s512', '=s128')}"><span>${r.t}</span>${r.fav ? '<i>favorite</i>' : ''}</div>`).join('');
  };
  let lb = $('#lb');
  if (lb) lb.remove();
  lb = d.createElement('div');
  lb.id = 'lb';
  lb.setAttribute('role', 'listbox');
  if (!FLOW.ordenLista) lb.innerHTML = '<input placeholder="Buscar recursos">' + htmlOpciones();
  else {
    lb.innerHTML = '<input placeholder="Buscar recursos"><div class="lb-nav">' + PESTANAS.map(([ic, n]) => `<button role="tab" aria-selected="${LISTA.pestana === n}">${ic} ${n}</button>`).join('')
      + `</div><button id="lb-orden">${LISTA.orden} <i>arrow_drop_up</i></button><div id="lb-ops">${htmlOpciones()}</div>`;
    const repintar = () => { lb.querySelector('#lb-ops').innerHTML = htmlOpciones(); atarOpciones(); };
    lb.querySelectorAll('[role=tab]').forEach((b) => b.addEventListener('click', () => {
      LISTA.pestana = b.textContent.replace(/^\S+ /, '');
      lb.querySelectorAll('[role=tab]').forEach((x) => x.setAttribute('aria-selected', String(x === b)));
      NOTAS.push(seg() + ' PESTAÑA ' + LISTA.pestana);
      repintar();
    }));
    const dd = lb.querySelector('#lb-orden');
    dd.addEventListener('click', () => {
      let m = d.getElementById('lb-menu');
      if (m) { m.remove(); return; }   // abierto: el desplegable lo cierra
      m = d.createElement('div');
      m.id = 'lb-menu';
      m.setAttribute('role', 'menu');
      m.innerHTML = ORDENES.map((n) => `<div role="menuitem">${n}</div>`).join('');
      d.body.appendChild(m);
      m.querySelectorAll('[role=menuitem]').forEach((it) => it.addEventListener('click', () => {
        LISTA.orden = it.textContent;
        dd.innerHTML = LISTA.orden + ' <i>arrow_drop_up</i>';
        m.remove();
        NOTAS.push(seg() + ' ORDEN ' + LISTA.orden);
        repintar();
      }));
    });
  }
  d.body.appendChild(lb);
  if (FLOW.listaTapa) {   // (0.7.2 hotfix H4)
    for (const f of [...d.querySelectorAll('.cdk-overlay-backdrop')]) f.remove();
    const f = d.createElement('div');
    f.className = 'cdk-overlay-backdrop';
    f.addEventListener('click', () => { lb.remove(); f.remove(); NOTAS.push(seg() + ' LISTA cerrada (fondo)'); });
    d.body.appendChild(f);
    NOTAS.push(seg() + ' LISTA abierta (' + lb.querySelectorAll('[role=option]').length + ' opciones)');
  }
  const atarOpciones = () => lb.querySelectorAll('[role=option]').forEach((o) => o.addEventListener('click', (ev2) => {
    if (!ev2.__cdp) return;
    const b = d.createElement('button');
    b.textContent = L.confirmar;
    d.body.appendChild(b);
    b.addEventListener('click', (ev3) => {
      if (!ev3.__cdp) return;
      const src = o.querySelector('img').src;
      chip(src);
      if (marcado('Fotogramas') && marcado(L.video)) $('#inicio').innerHTML = `<img src="${src}">${L.inicio}`;
      b.remove();
      lb.remove();
    });
  }));
  atarOpciones();
}
const montarLista = () => { $('#inicio').addEventListener('click', abrirLista); $('[aria-label="' + L.ingrediente + '"]').addEventListener('click', abrirLista); };
montarLista();
let nMenu = 0;
let nCalidad = 0;
const TECLAS = [];
d.addEventListener('keydown', (e) => { if (!MAQ) TECLAS.push({ t: seg(), key: e.key }); }, true);
// (0.7.2.34, Leandro 23-11) FLOW.cobra1080(clave) = cuánto cobra la 1080p de ESA tarjeta de video (0/null = gratis, como siempre)
const cobraDe = (vid) => { const c = FLOW.cobra1080 && vid ? FLOW.cobra1080(claveDeSrc(vid.getAttribute('src'))) : 0; return c ? { cobra1080: c } : {}; };
function menuTarjeta(tile) {
  const img = tile.querySelector('img[data-media-id]');
  const vid = tile.querySelector('video');
  if (FLOW.alMenu) FLOW.alMenu(tile, ++nMenu);
  const anadir = () => { chip(img.src); if (marcado('Fotogramas') && marcado(L.video)) $('#inicio').innerHTML = `<img src="${img.src}">${L.inicio}`; };
  const elegir = () => {
    const k = claveDeSrc(img ? img.src : vid && vid.getAttribute('src'));
    if (FLOW.alCalidad) FLOW.alCalidad(++nCalidad); setTimeout(() => bajar({ url: 'blob:https://flow.google.com/abc', mime: img ? 'image/png' : 'video/mp4', filename: img ? 'Woman.png' : 'Woman_20261026.mp4', __verdad: { clave: k, ...(VERDAD.get(k) || {}) } }), FLOW.demoraBajada ? FLOW.demoraBajada(nCalidad) : 120);
  };
  if (L.nueva) {   // (0.7.0) es-419: el menú medido; «Descargar ▸» abre un SUBMENÚ aparte (SIN VER: lo que trae; variante_flow.js)
    V.menuTarjeta(d, { img: !!img, calidades: img ? ['1K Tamaño original', '4K 50 ' + L.unidad] : V.calidadesVideo(cobraDe(vid)), anadir, alElegir: elegir,   // (22-11) el submenú REAL de hoy (con la 1080p)
      fav: () => { const b = tile.querySelector('[aria-label="' + L.favNo + '"]'); if (b) { MAQ++; b.click(); MAQ--; } } });
    return;
  }
  $('#mt').innerHTML = (img ? '<div role="menuitem" id="an">add Añadir a la petición</div>' : '') + '<div role="menuitem" id="de">download Descargar</div>';
  $('#mt').hidden = false;
  if (img) $('#an').addEventListener('click', () => { anadir(); $('#mt').hidden = true; });
  $('#de').addEventListener('click', () => {
    $('#mt').innerHTML = img ? '<div role="menuitem">1K Tamaño original</div>' : V.calidadesVideo(cobraDe(vid)).map((q) => '<div role="menuitem">' + q + '</div>').join('');   // (22-11) con la 1080p
    $('#mt').querySelectorAll('[role=menuitem]').forEach((q) => q.addEventListener('click', () => {
      $('#mt').hidden = true;
      elegir();
    }));
  });
}
d.addEventListener('click', (e) => { const b = e.target.closest && e.target.closest('[aria-label="Más opciones"]'); if (b) menuTarjeta(b.closest('.tile')); });
d.addEventListener('click', (e) => { const b = e.target.closest && e.target.closest('[aria-label="' + L.favNo + '"]'); if (b) { b.setAttribute('aria-label', L.favSi); b.textContent = 'favorite'; } });
d.addEventListener('click', (e) => { const b = e.target.closest && e.target.closest('[aria-label="' + L.reutilizar + '"]'); if (b && b.closest('.tile')) $('.ProseMirror').textContent = b.closest('.tile').__prompt || ''; });
const botones = () => `<button aria-label="${L.favNo}">favorite_border</button><button aria-label="Más opciones">more</button>` + (FLOW.reut ? `<button aria-label="${L.reutilizar}">reuse</button>` : '');
// (0.7.2 T1, BRIEF §5) el plan del envío puede pedir: queued (ms en «Queued» con ✕ antes del %) · pcts ([5, 37, 80]: un valor cada
// pctMs, el último queda) o pct (fijo, para la alarma del % quieto). Sin nada, «12 %» como siempre
const pctIni = (pl) => (Array.isArray(pl.pcts) ? pl.pcts[0] : pl.pct != null ? pl.pct : 12);
function marcador(g, i, pl) {
  const t = d.createElement('div'); t.className = 'tile';
  pl = pl || {};
  t.innerHTML = pl.queued ? `<span>${pl.queuedTxt || 'Queued'}</span><button aria-label="Cancelar">close</button><button aria-label="Más opciones">more</button>`
    : `<span>${pl.pctPre || ''}${pctIni(pl)} %</span><button aria-label="Más opciones">more</button>`;   // (0.7.2) pl.pctPre: «generando 3 %» (real 05-11, video)
  t.__g = g; t.__i = i; return t;
}
function correrPcts(G) {
  const pl = G.plan;
  const poner = (v) => G.tiles.forEach((t) => { if (G.listo) return; const s = t.querySelector('span'); if (s) s.textContent = (pl.pctPre || '') + v + ' %'; });
  const arrancar = () => {
    if (G.listo) return;
    if (pl.queued) { G.tiles.forEach((t) => { const c = t.querySelector('[aria-label="Cancelar"]'); if (c) c.remove(); }); poner(pctIni(pl)); NOTAS.push(seg() + ' envío ' + G.g + ': sale de Queued'); }
    if (!Array.isArray(pl.pcts)) return;
    pl.pcts.slice(1).forEach((v, k) => setTimeout(() => { if (!G.listo) { poner(v); G.pctVistos = (G.pctVistos || []).concat(v); } }, (k + 1) * (pl.pctMs || 1500)));
  };
  if (pl.queued) setTimeout(arrancar, pl.queued); else arrancar();
}
// (0.7.2 T1) CLICS en el ↻ de una tarjeta de error (la cola reenvía SÓLO por la caja del prompt: tiene que quedar en 0)
const REHACER = [];
d.addEventListener('click', (e) => { const b = e.target.closest && e.target.closest('[aria-label="Reintentar"]'); if (b) REHACER.push({ t: seg(), maq: !!MAQ }); }, true);
// nodos = la tarjeta de error como en Flow (BRIEF §5): cada bloque es un renglón aparte; un bloque string = un nodo de texto; un
// bloque array = segmentos de un mismo renglón (string = texto, {a: 't'} = un LINK, nodo aparte). P. ej. ['Failed', ['This prompt
// might violate our ', {a: 'policies'}, ' about …'], 'You have not been charged for this generation.']
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const htmlNodos = (nodos) => '<div class="err">' + nodos.map((b) => '<div>' + (Array.isArray(b) ? b.map((s) => (s && typeof s === 'object' ? `<a href="#">${esc(s.a)}</a>` : esc(s))).join('') : esc(b)) + '</div>').join('')
  + '</div><button aria-label="Reintentar">refresh</button><button aria-label="Más opciones">more</button>';
const RECHAZO_TXT = 'No se pudo generar: infringe nuestras políticas';
function completar(g) {
  const G = GENS.get(g);
  if (!G || G.listo) return;
  const pl = G.plan;
  // (0.7.2 T1) pl.fallan = [índices]: SÓLO esas tarjetas salen con error (las demás terminan bien); sin fallan, todas (como siempre)
  const falla = (i) => (pl.rechazo || pl.nodos) && (!Array.isArray(pl.fallan) || pl.fallan.includes(i));
  G.tiles.forEach((t, i) => {
    if ((pl.quedan || []).includes(i)) { const s = t.querySelector('span'); if (s) s.textContent = '57 %'; return; }
    const k = (G.video ? 'v' : 'g') + g + '_' + i;
    if (!falla(i)) VERDAD.set(k, { prompt: G.prompt, g, i, video: G.video });
    t.innerHTML = falla(i) && pl.nodos ? htmlNodos(typeof pl.nodos === 'function' ? pl.nodos(i) : pl.nodos)
      : falla(i) ? `<span>${typeof pl.rechazo === 'string' ? pl.rechazo : RECHAZO_TXT}</span><button aria-label="Más opciones">more</button>`
      : G.video ? `<flow-video-tile><video src="https://flow.google.com/asb/${k}=s512"></video></flow-video-tile>${botones()}` : `<img data-media-id="${k}" src="https://flow.google.com/asb/${k}=s512" alt="Generated image">${botones()}`;
    t.__prompt = G.prompt;
  });
  G.listo = true;
  if (!falla(1) && !G.video && FAV.has(G.prompt) && G.tiles[1]) setTimeout(() => { const b = G.tiles[1].querySelector('[aria-label="' + L.favNo + '"]'); if (b) { MAQ++; b.click(); MAQ--; } }, 600);
}
// (0.7.1 parte B) las tarjetas = la cantidad marcada (x1-x4; sin ninguna, 3) · ENVIOS anota también x, resolución, duración,
// costo, cuenta y proyecto (la Flow multicuenta descuenta el costo del saldo de la cuenta de la página)
const nTarjetas = () => [1, 2, 3, 4].find((k) => marcado('x' + k)) || 3;
// (0.7.2 T5, BRIEF §2.5) los CUPOS de Flow: FLOW.cupos = {imagen, video, total} (o {[email]: {imagen, video, total}}) = cuántas
// GENERACIONES (tarjetas) acepta Flow a la vez en esa cuenta. Un envío que no entra, con algo en curso, sale con las tarjetas de
// «límite de uso» a los FLOW.cupoDura ms (1500; como el 27-10 13:46 real). Con 0 en curso Flow acepta siempre, salvo cupo 0 (la
// cuenta en su tope del día: rechaza todo). En curso = las tarjetas de los envíos de esa cuenta que no terminaron (ni fueron
// rechazados por el cupo ni «no salió nada»). CUPO_RECH anota cada rechazo; info.enCurso (ENVIOS) lo que había en curso al clic
const CUPO_RECH = [];
const CUPO_NODOS = ['Failed', 'Has alcanzado tu límite de uso. Inténtalo de nuevo más tarde.', 'No se te ha cobrado por esta generación.'];
function enCursoFlow(cuenta) {
  const o = { imagen: 0, video: 0 };
  for (const H of GENS.values()) if (!H.listo && !H.rechCupo && H.plan.marcadores !== 'nunca' && H.cuenta === cuenta) o[H.video ? 'video' : 'imagen'] += H.tiles.length;
  return o;
}
function cupoFlow(info) {
  const c = FLOW.cupos;
  if (!c) return null;
  const m = info.cuenta && c[info.cuenta] && typeof c[info.cuenta] === 'object' ? c[info.cuenta] : ['imagen', 'video', 'total'].some((k) => k in c) ? c : null;
  if (!m) return null;
  const n = (x) => (Number.isFinite(x) ? x : null);
  return { tipo: n(m[info.video ? 'video' : 'imagen']), total: n(m.total) };
}
function alIniciar(e) {
  if (!e.__cdp) { NOTAS.push('CLIC NO REAL en enviar'); return; }
  const video = marcado(L.video);
  const prompt = $('.ProseMirror').textContent;
  const g = ++gen;
  const info = { g, t: seg(), video, prompt, modelo, x3: marcado('x3'), r916: marcado('9:16'),
    chips: [...d.querySelectorAll('#chips flow-image-ingredient-chip img:not([alt=cancel])')].map((i) => claveDeSrc(i.src)), inicio: claveDeSrc(($('#inicio img') || {}).src),
    x: nTarjetas(), variante: video ? (['Fotogramas', 'Ingredientes'].find((v) => marcado(v)) || null) : null, res: ['360p', '720p'].find((r) => marcado(r + ' info')) || null, dur: video ? (['4 s', '6 s', '8 s', '10 s'].find((x) => marcado(x)) || null) : null,
    costo: costoAhora(), cuenta: MULTI.actual ? MULTI.actual.email : null, proyecto: MULTI.proyecto };
  if (MULTI.actual) MULTI.actual.saldo = Math.max(0, MULTI.actual.saldo - info.costo);
  ENVIOS.push(info);
  const pl = Object.assign({ marcadores: 'si', dura: video ? 9000 : 7000 }, (FLOW.alEnviar && FLOW.alEnviar(g, info)) || {});
  if (pl.sinNada) pl.marcadores = 'nunca';   // (0.7.2 T1) el clic salió y Flow no muestra NADA (ni tarjetas)
  info.enCurso = enCursoFlow(info.cuenta);   // (0.7.2 T5) lo de esa cuenta en curso en Flow al clic
  const cup = cupoFlow(info);
  if (cup && !pl.nodos && !pl.rechazo && !pl.sinNada) {
    const ec = info.enCurso;
    const ya = video ? ec.video : ec.imagen;
    const tot = ec.imagen + ec.video;
    const no = (tope, n) => tope != null && (tope === 0 || (n > 0 && n + info.x > tope));
    if (no(cup.tipo, ya) || no(cup.total, tot)) {
      Object.assign(pl, { nodos: CUPO_NODOS, dura: FLOW.cupoDura || 1500, rechCupo: true });
      delete pl.fallan;
      delete pl.quedan;
      CUPO_RECH.push({ g, t: seg(), video, ya, tot, x: info.x, cupo: cup, cuenta: info.cuenta, prompt });
      NOTAS.push(seg() + ' CUPO: Flow rechaza el envío ' + g + ' (' + (video ? 'video' : 'imagen') + ' ×' + info.x + ', en curso ' + ya + '/' + tot + ')');
    }
  }
  info.rechCupo = !!pl.rechCupo;
  const G = { g, tiles: Array.from({ length: info.x }, (_, i) => marcador(g, i, pl)), prompt, video, listo: false, plan: pl, puestos: false, rechCupo: !!pl.rechCupo, cuenta: info.cuenta };
  GENS.set(g, G);
  G.poner = () => {
    if (G.puestos) return;
    G.puestos = true;
    G.tiles.forEach((t) => $('#grilla').prepend(t));
    NOTAS.push(seg() + ' marcadores del envío ' + g);
    if (pl.texto) setTimeout(() => { const s = G.tiles[0].querySelector('span'); if (s && !G.listo) s.textContent = pl.texto; }, 2000);
    if (pl.queued || Array.isArray(pl.pcts)) correrPcts(G);
    setTimeout(() => completar(g), pl.dura);
  };
  if (pl.marcadores === 'si') G.poner();
  else if (typeof pl.marcadores === 'number') setTimeout(G.poner, pl.marcadores);
  // (0.7.2 T1) toast = un aviso de PÁGINA sin role tras el clic (pl.toastMs, 500 ms por defecto); queda en TOASTS para sacarlo
  if (pl.toast) setTimeout(() => { const el = d.createElement('div'); el.className = 'toast'; el.textContent = pl.toast; d.body.appendChild(el); TOASTS.push(el); NOTAS.push(seg() + ' TOAST «' + pl.toast.slice(0, 60) + '»'); }, pl.toastMs || 500);
  if (pl.alClic) pl.alClic(G);
  if (SCR.on && SCR.subeAlEnviar) setTimeout(() => moverGrilla(0, 'Flow'), SCR.subeMs || 300);   // (H5) Flow sube la grilla al enviar
}
$('[aria-label="Iniciar generación"]').addEventListener('click', alIniciar);
// la cuenta de la pestaña (V.cuenta): saldo de sobra (no rota nunca en los grupos viejos); tocar algo del panel = TRAMPA = FALLA
const avisarCuenta = (t) => { NOTAS.push(seg() + ' ' + t); if (/^TRAMPA/.test(t)) FALLAS.push(t); };
let CUENTA_PAG = V.cuenta(d, { email: 'leannnroldan@gmail.com', nombre: 'Leandro', saldo: 1000, renueva: '20:42', avisar: avisarCuenta });

// ---------------- instancias del content script (recarga = matar la vieja + página redibujada + una nueva)
// (0.7.2.13) la PESTAÑA OCULTA (Chrome minimizado u otra pestaña al frente): pestanaOculta(true, tic) → document.hidden /
// visibilityState + 'visibilitychange'; con tic, cada timer del content script (setTimeout / setInterval) tarda AL MENOS tic ms (Chrome
// frena los timers de una pestaña oculta: ~1 s; tras 5 min, hasta 1 min). Un setInterval ya armado sigue a su ritmo. Opt-in: sin
// llamarla, todo igual (pretendToBeVisual: document.hidden es false)
const PEST = { oculta: false, tic: 0 };
Object.defineProperty(d, 'wasDiscarded', { configurable: true, get: () => !!FLOW.descartada });   // (0.7.2.13) la recarga tras un descarte
Object.defineProperty(d, 'hidden', { configurable: true, get: () => PEST.oculta });
Object.defineProperty(d, 'visibilityState', { configurable: true, get: () => (PEST.oculta ? 'hidden' : 'visible') });
function pestanaOculta(si, tic) {
  PEST.oculta = !!si;
  PEST.tic = si ? Number(tic) || 0 : 0;
  NOTAS.push(seg() + ' PESTAÑA ' + (si ? 'OCULTA' + (PEST.tic ? ' (timers ≥ ' + PEST.tic + ' ms)' : '') : 'A LA VISTA'));
  d.dispatchEvent(new W.Event('visibilitychange'));
}
const demoraOc = (ms) => (PEST.oculta && PEST.tic ? Math.max(Number(ms) || 0, PEST.tic) : ms);
function nuevaInstancia() {
  const C = nuevoCtx('ct' + (++INST.n), { setTimeout: (f, ms, ...x) => W.setTimeout(f, demoraOc(ms), ...x), setInterval: (f, ms, ...x) => W.setInterval(f, demoraOc(ms), ...x), clearTimeout: W.clearTimeout.bind(W), clearInterval: W.clearInterval.bind(W) });
  const rt = {
    id: EXT_ID, lastError: undefined, getManifest: () => ({ version: MANIF.version }), getURL: (p) => 'ext://' + p, onMessage: lst(C.onMsg),
    sendMessage(msg, cb) {
      if (C.muerta) return;
      let perder = false;
      if (FLOW.perderClic && msg && msg.type === 'clic') { const el = d.elementFromPoint(msg.x, msg.y); if (el && el.closest && el.closest('[aria-label="Iniciar generación"]')) { perder = true; FLOW.perderClic = false; } }
      aSW(msg, { tab: { id: 7 } }, (r, err) => {
        if (C.muerta) return;
        if (perder) { err = MSG_PERDIDO; r = undefined; NOTAS.push(seg() + ' respuesta del clic PERDIDA (el clic sí llegó)'); }
        if (err) rt.lastError = { message: err };
        try { if (cb) cb(r); } finally { rt.lastError = undefined; }
      });
    },
  };
  W.__chromeInst = { storage: storageDe(C), runtime: rt };
  W.__tInst = C.t;
  W.eval(SRC_COMUN);
  W.eval('(function (chrome, setTimeout, setInterval, clearTimeout, clearInterval) {\n' + SRC_CONTENT + '\n})(window.__chromeInst, window.__tInst.setTimeout, window.__tInst.setInterval, window.__tInst.clearTimeout, window.__tInst.clearInterval);');
  INST.actual = C;
  return C;
}
async function recargar() {
  const I = INST.actual;
  I.muerta = true;
  CTXS.delete(I);
  NOTAS.push(seg() + ' RECARGA de la pestaña');
  for (const t of [...d.querySelectorAll('#grilla > .tile')]) {   // elementos nuevos: se pierde la identidad, no la data-media-id
    const c = t.cloneNode(true);
    c.__prompt = t.__prompt;
    t.replaceWith(c);
    for (const G of GENS.values()) G.tiles = G.tiles.map((x) => (x === t ? c : x));
  }
  $('.ProseMirror').textContent = '';
  $('#chips').innerHTML = '';
  $('#inicio').innerHTML = L.inicio;
  for (const s of ['#aj', '#mm', '#mt', '#panel-cuenta', ...(L.nueva ? ['#sub'] : [])]) if ($(s)) $(s).hidden = true;   // (0.7.0) es-419: también el submenú · (0.7.1) y el panel de la cuenta
  [...d.querySelectorAll('#lb, [data-cola-flow]')].forEach((x) => x.remove());
  delete W.__colaFlow2;
  nuevaInstancia();
  await esperar(800);
}

// ---------------- (0.7.1 parte B) la Flow MULTICUENTA (escenarios_cuentas.js). MULTI.perfil = las cuentas con sesión en el perfil
// de Chrome, por /u/N/: { email, nombre, lang ('es' | 'es-419'), saldo, renueva 'HH:MM', vid (sus modelos de video), gratis,
// precios, ignoraHl, ausente, sinPanel, sinTexto }. Sin `hl=es` cada cuenta muestra SU idioma; con `hl=es`, es (salvo ignoraHl).
// Un /u/N/ sin sesión (o «ausente») muestra la primera cuenta (SIN VER qué hace Google). Cada proyecto guarda SU grilla (la
// imagen de otra cuenta no se ve acá). Sin perfil (los grupos viejos) navegarA sólo recarga la misma página.
const MULTI = { perfil: null, ignoraHl: false, actual: null, proyecto: null, spa: false };   // (0.7.2 T7) spa: la lista de proyectos cambia de página SIN recargar
const GRILLAS = new Map();
const proyectoDeUrl = (u) => (/\/project\/([0-9a-f-]{36})/.exec(new URL(u).pathname) || [])[1] || null;
const nDeUrlMaq = (u) => +((/^\/u\/(\d+)(?=\/|$)/.exec(new URL(u).pathname) || [0, 0])[1]);
function cuentaEn(n) { const P = MULTI.perfil; return P[n] && !P[n].ausente ? P[n] : P.find((c) => !c.ausente); }
const idiomaDe = (u, ct) => (ct.lang === 'es' || (new URL(u).searchParams.get('hl') === 'es' && !MULTI.ignoraHl && !ct.ignoraHl) ? 'es' : 'es-419');
function pintarPagina() {
  const u = W.location.href;
  const ct = cuentaEn(nDeUrlMaq(u));
  const lang = idiomaDe(u, ct);
  V.idioma(lang !== 'es');
  const g = $('#grilla');
  if (MULTI.proyecto && g) GRILLAS.set(MULTI.proyecto, g);   // la grilla del proyecto que se deja (con sus tarjetas vivas)
  const proy = proyectoDeUrl(u);
  d.body.innerHTML = /<body>([\s\S]*)<\/body>/.exec(V.html(PAGINA))[1];
  d.documentElement.lang = lang;
  MULTI.actual = ct;
  MULTI.proyecto = proy;
  modelo = ct.img && !ct.img.includes('Nano Banana Pro') ? ct.img[0] : 'Nano Banana Pro';   // (revisión T4 #6) la que ofrece
  for (const k of Object.keys(PRECIOS)) delete PRECIOS[k];
  Object.assign(PRECIOS, ct.precios || {});
  if (proy) {
    if (GRILLAS.has(proy)) $('#grilla').replaceWith(GRILLAS.get(proy));
    montarAjustes(ct);
    montarLista();
    $('[aria-label="Iniciar generación"]').addEventListener('click', alIniciar);
    if (Array.isArray(ct.proyectos)) cabeceraProyecto(ct, proy);   // (0.7.2 T7) el nombre del proyecto
  } else {   // la página de inicio de la cuenta (la lista de proyectos): sin compositor, ni grilla, ni ajustes
    for (const s of ['#composer', '#grilla', '#aj', '[aria-label="' + L.ajustes + '"]']) { const x = $(s); if (x) x.remove(); }
    const m = d.createElement('main');
    m.id = 'proyectos';
    m.innerHTML = '<h1>Proyectos</h1>';
    d.body.appendChild(m);
    if (Array.isArray(ct.proyectos)) listaProyectos(ct, m);   // (0.7.2 T7) las tarjetas y «Nuevo proyecto»
  }
  CUENTA_PAG = V.cuenta(d, { email: ct.email, nombre: ct.nombre, saldo: () => ct.saldo, renueva: ct.renueva, sinPanel: ct.sinPanel, sinTexto: ct.sinTexto, avisar: avisarCuenta });
  costo();
  NOTAS.push(seg() + ' PÁGINA ' + (proy ? 'proyecto …' + proy.slice(-6) : 'inicio') + ' · ' + ct.email.split('@')[0] + ' · lang ' + lang);
}
// (0.7.2 T7) la LISTA de proyectos de la cuenta (ct.proyectos = [{id, titulo}], el más nuevo primero) y «Nuevo proyecto». SIN VER
// la Flow real: tarjetas <a href=".../project/<id>"> con su título en un div; el botón con el ícono «add» delante (ct.nuevoTxt).
// ct.listaMs = las tarjetas llegan tarde (la lista carga después del botón). Sólo clic REAL (CDP); uno sintético = «NO REAL».
// «Nuevo proyecto» → a FLOW.nuevoMs (800) un proyecto «Proyecto sin título» y la página va a él (FLOW.alNuevo(id, url) === true:
// el escenario decide). Tarjeta → a FLOW.irMs (300). MULTI.spa: sin recargar (el content script sigue), si no, navegarA
const uuidMaq = () => [8, 4, 4, 4, 12].map((n) => Array.from({ length: n }, () => Math.floor(Math.random() * 16).toString(16)).join('')).join('-');
function spaA(url) {
  dom.reconfigure({ url });
  pintarPagina();
  NOTAS.push(seg() + ' SPA → ' + url);
}
function irProyectoMaq(url) { setTimeout(() => { if (MULTI.spa) spaA(url); else navegarA(url); }, FLOW.irMs || 300); }
function listaProyectos(ct, m) {
  const pre = (/^\/u\/\d+/.exec(new URL(W.location.href).pathname) || [''])[0];
  const irA = (id) => 'https://flow.google.com' + pre + '/project/' + id + new URL(W.location.href).search;
  const b = d.createElement('button');
  b.className = 'nuevo-proyecto';
  b.innerHTML = '<i class="google-symbols">add</i> ' + (ct.nuevoTxt || 'Nuevo proyecto');
  m.appendChild(b);
  const lista = d.createElement('section');
  lista.className = 'lista-proyectos';
  m.appendChild(lista);
  const tarjetas = () => {
    if (!lista.isConnected) return;
    for (const p of ct.proyectos) {
      const t = d.createElement('a');
      t.className = 'tarjeta-proyecto';
      t.setAttribute('href', 'https://flow.google.com' + pre + '/project/' + p.id);
      if (ct.tarjetaReal) {
        // (0.7.2.18, Flow REAL 13-11, leaaroldan es) la tarjeta de verdad: el <a> es un overlay «Abrir proyecto» SIN texto; el nombre
        // va en un elemento HERMANO junto a los botones «Editar título del proyecto» / «Eliminar proyecto» (íconos). 16:39 la Flow real
        // dio «Mentra Labs edit»: el contenedor del título (acá una clase con «title») encierra también el botón del lápiz («edit»)
        t.setAttribute('aria-label', 'Abrir proyecto');
        const caja = d.createElement('div');
        caja.className = 'kx-tarjeta';
        caja.innerHTML = '<img alt="miniatura de imagen de un proyecto de Flow"><div class="kx-card-title"><span class="kx-nombre"></span><button aria-label="Editar título del proyecto"><i class="google-symbols">edit</i></button></div><button aria-label="Eliminar proyecto"><i class="google-symbols">delete</i></button>';
        caja.querySelector('.kx-nombre').textContent = p.titulo;
        caja.insertBefore(t, caja.firstChild);
        for (const b of caja.querySelectorAll('button')) b.addEventListener('click', () => PRY.push({ t: seg(), que: 'boton-tarjeta', boton: b.getAttribute('aria-label'), id: p.id }));
        lista.appendChild(caja);
      } else {
        t.innerHTML = '<div class="project-title"></div><div class="fecha">Editado hace 2 días</div>';
        t.querySelector('.project-title').textContent = p.titulo;
      }
      t.addEventListener('click', (e) => {
        e.preventDefault();
        if (!e.isTrusted) { NOTAS.push(seg() + ' CLIC NO REAL en la tarjeta «' + p.titulo + '»'); return; }
        PRY.push({ t: seg(), que: 'tarjeta', id: p.id, titulo: p.titulo, cuenta: ct.email });
        NOTAS.push(seg() + ' TARJETA «' + p.titulo + '»');
        irProyectoMaq(irA(p.id));
      });
      if (!ct.tarjetaReal) lista.appendChild(t);   // (la real ya quedó adentro de su caja)
    }
  };
  if (ct.listaMs) setTimeout(tarjetas, ct.listaMs); else tarjetas();
  b.addEventListener('click', (e) => {
    if (!e.isTrusted) { NOTAS.push(seg() + ' CLIC NO REAL en «Nuevo proyecto»'); return; }
    PRY.push({ t: seg(), que: 'nuevo-clic', cuenta: ct.email });
    setTimeout(() => {
      const id = uuidMaq();
      ct.proyectos.unshift({ id, titulo: 'Proyecto sin título' });
      PRY.push({ t: seg(), que: 'nuevo', id, cuenta: ct.email });
      NOTAS.push(seg() + ' NUEVO PROYECTO …' + id.slice(-6) + ' de ' + ct.email.split('@')[0]);
      const u = irA(id);
      if (FLOW.alNuevo && FLOW.alNuevo(id, u) === true) return;
      if (MULTI.spa) spaA(u); else navegarA(u);
    }, FLOW.nuevoMs || 800);
  });
}
// el nombre del proyecto abierto (FLOW-MAPA 26-10: input «Texto editable»; ct.tituloAria = otro aria-label): se guarda con un Enter
// REAL; al perder el foco sin Enter vuelve al nombre guardado
function cabeceraProyecto(ct, proy) {
  let p = ct.proyectos.find((x) => x.id === proy);
  if (!p) { p = { id: proy, titulo: 'Proyecto sin título' }; ct.proyectos.push(p); }
  const h = d.createElement('header');
  h.id = 'cabecera';
  const inp = d.createElement('input');
  inp.type = 'text';
  inp.setAttribute('aria-label', ct.tituloAria || 'Texto editable');
  inp.value = p.titulo;
  h.appendChild(inp);
  d.body.prepend(h);
  inp.addEventListener('keydown', (e) => {
    if (e.key !== 'Enter') return;
    if (!e.isTrusted) { NOTAS.push(seg() + ' ENTER NO REAL en el nombre del proyecto'); return; }
    p.titulo = inp.value;
    PRY.push({ t: seg(), que: 'nombre', id: proy, titulo: inp.value, cuenta: ct.email });
    NOTAS.push(seg() + ' NOMBRE del proyecto «' + inp.value + '»');
    inp.blur();
  });
  inp.addEventListener('blur', () => { inp.value = p.titulo; });
}
// la pestaña se va a `url`: muere el content script, la página se redibuja (otra cuenta, otro idioma, otra grilla) y entra uno nuevo
async function navegarA(url) {
  const I = INST.actual;
  if (I && !I.muerta) { I.muerta = true; CTXS.delete(I); }
  dom.reconfigure({ url });
  if (MULTI.perfil) pintarPagina();
  else { $('.ProseMirror').textContent = ''; $('#chips').innerHTML = ''; for (const x of ['#aj', '#mm', '#mt', '#panel-cuenta']) if ($(x)) $(x).hidden = true; }
  [...d.querySelectorAll('#lb, [data-cola-flow]')].forEach((x) => x.remove());
  delete W.__colaFlow2;
  nuevaInstancia();
  await esperar(300);
}

// ---------------- ayudas de los escenarios
const FALLAS = [];
const chequeo = (ok, que) => { if (!ok) FALLAS.push(que); return ok; };
const run = () => store.run || {};
const estado = () => run().estado;
const prog = (id) => (store.prog || {})[id] || {};
const items = () => (store.cola ? store.cola.items : []);
// (0.7.1 parte B) ¿la caja de la petición tiene YA este prompt? (freno-costo / frenoadv-costo-broll en es-419)
const conPrompt = (p) => { const n = (s) => String(s || '').replace(/\s+/g, ' ').trim(); return !!n(p) && n($('.ProseMirror').textContent).includes(n(p).slice(0, 40)); };
const panel = (tipo, extra) => new Promise((res) => aSW({ type: 'orden', tipo, ...(extra || {}) }, {}, (r, err) => res(err ? { ok: false, error: err } : r)));
const puente = (accion, datos) => SW.actual.ctx.ejecutar({ accion, datos: datos || {}, origen: 'puente' });
async function hasta(cond, ms, que) { const t = Date.now(); while (!cond()) { if (Date.now() - t > ms) { FALLAS.push('⏱ no pasó: ' + que + ' (run ' + estado() + ' · ' + String(run().msg || '').slice(0, 120) + ')'); return false; } await esperar(200); } return true; }
function aviso(rol, texto, o = {}) {
  const el = d.createElement(o.tag || 'div');
  if (rol) el.setAttribute('role', rol);
  for (const [k, v] of Object.entries(o.attrs || {})) el.setAttribute(k, v);
  if (o.html) el.innerHTML = o.html; else el.textContent = texto;
  d.body.appendChild(el);
  NOTAS.push(seg() + ' AVISO «' + el.textContent.slice(0, 60) + '»');
  return { el, exacto: el.textContent.replace(/\s+/g, ' ').trim(), nClic: CLICS.length, nEnvio: ENVIOS.length, nBajado: BAJADO.length };
}
const UGC = (n) => Array.from({ length: n }, (_, i) => `[UGC, FEMALE, 45, ARGENTINIAN.] Mujer en su cocina, toma ${i + 1}. Audioline: "Frase número ${i + 1} del bloque, distinta de las otras."`).join('\n\n');
const BR = ['Nanobanana Pro: Primer plano de una oreja con luz cálida, fondo desenfocado de living.\nVeo 3.1: Static camera. Slow push-in on the ear.',
  'Nanobanana Pro: Hombre mayor caminando por una plaza al atardecer con palomas.\nVeo 3.1: Tracking shot, the man walks toward the camera.',
  'Nanobanana Pro: Taza de té humeante sobre una mesa de madera junto a la ventana.\nVeo 3.1: Steam rises slowly from the cup.'];
async function cargar(o) {
  if (o.broll) await CF.cargarPegado(S, { tipo: 'broll', texto: BR.slice(0, o.broll).join('\n\n') });
  if (o.ugc) await CF.cargarPegado(S, { tipo: 'ugc', texto: UGC(o.ugc), imagen: 'sujeto' });
  items().filter((i) => i.prompt_imagen).forEach((i) => FAV.add(i.prompt_imagen));
  await CF.ajustarCfg(S, { a_la_vez: o.aLaVez || 3 });
}
const envDe = (it, video) => ENVIOS.filter((e) => e.prompt === (video ? it.prompt_video : it.prompt_imagen)).length;
function verdadOk() {   // cada archivo bajado es de SU ítem y cada prompt salió UNA vez
  const porV = new Map(items().map((i) => [i.prompt_video, i.id]));
  const porI = new Map(items().map((i) => [i.prompt_imagen, i.id]));
  for (const b of BAJADO) {
    const id = (/([^/]+?)__v\d+\.\w+$/.exec(b.final) || [0, '?'])[1];
    const de = b.verdad && (b.verdad.video ? porV.get(b.verdad.prompt) : porI.get(b.verdad.prompt));
    chequeo(de === id, `ARCHIVO EQUIVOCADO ${b.final} es de ${de}`);
  }
  const vistos = new Map();
  ENVIOS.forEach((e) => vistos.set(e.prompt, (vistos.get(e.prompt) || 0) + 1));
  for (const [p, n] of vistos) chequeo(n === 1, `REENVÍO: «${p.slice(0, 40)}» salió ${n} veces`);
}
const quietoTras = (a, que) => {   // 0 clics, 0 envíos y 0 bajadas desde que apareció el aviso
  chequeo(CLICS.length === a.nClic, que + ': ' + (CLICS.length - a.nClic) + ' clic(s) DESPUÉS del aviso: ' + CLICS.slice(a.nClic).map((c) => c.que).join(','));
  chequeo(ENVIOS.length === a.nEnvio, que + ': ' + (ENVIOS.length - a.nEnvio) + ' envío(s) después del aviso');
  chequeo(BAJADO.length === a.nBajado, que + ': ' + (BAJADO.length - a.nBajado) + ' bajada(s) después del aviso');
};
async function frenoDeCuenta(a, que) {   // lo que TIENE que pasar con una señal de cuenta
  await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, que + ': freno de cuenta');
  await esperar(1500);
  quietoTras(a, que);
  const fc = store.frenoCuenta || {};
  chequeo(fc.texto === a.exacto, que + ': frenoCuenta.texto = «' + fc.texto + '» (esperaba «' + a.exacto + '»)');
  chequeo(AVISOS.some((x) => x.id === 'colaflow-cuenta'), que + ': sin aviso de cuenta');
  chequeo(BADGE.includes('STOP'), que + ': el ícono no dijo STOP (' + BADGE.join(',') + ')');
  const f = await SW.actual.ctx.foto();
  chequeo(f.freno_cuenta && f.freno_cuenta.texto === a.exacto, que + ': /estado sin freno_cuenta');
  let r = await puente('seguir');
  chequeo(r && !r.ok && /Leandro/.test(r.error || ''), que + ': el Seguir del PUENTE no se rechazó: ' + JSON.stringify(r));
  r = await puente('empezar');
  chequeo(r && !r.ok, que + ': el Empezar del PUENTE no se rechazó');
  await esperar(1500);
  quietoTras(a, que + ' (tras el puente)');
}
async function seguirPanelHastaFin(a, que, ms) {
  if (a) a.el.remove();
  const r = await panel('seguir');
  chequeo(r && r.ok, que + ': Seguir del panel: ' + JSON.stringify(r));
  await hasta(() => estado() === 'terminado', ms || 90e3, que + ': terminado tras Seguir del panel');
  chequeo(!store.frenoCuenta, que + ': frenoCuenta sigue puesto');
}
let CF = null;

// ---------------- escenarios
