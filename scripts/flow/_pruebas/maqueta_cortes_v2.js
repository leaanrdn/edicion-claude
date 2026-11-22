// Maqueta de CORTES y AVISOS (26-10, cola-flow-v2c): la Flow FALSA de rev_maqueta.js + chrome.* falso con instancias
// que se pueden MATAR (recarga de la pestaña, reinicio del service worker) y un reloj que se adelanta. Cubre: avisos de
// CUENTA en cada fase, rechazos (3 de 5), dudosos que bloquean su tipo, recarga, SW, fallas de página, Reintentar en
// pausa, tarjeta rara, timeout parcial. NO abre Flow ni ningún navegador; sin puerto (el puente apunta a 127.0.0.1:1).
//   node scripts/flow/_pruebas/maqueta_cortes_v2.js todos [--j 5]          (todos, en paralelo)
//   node scripts/flow/_pruebas/maqueta_cortes_v2.js <esc>[,<esc>…] [carpeta extension-v2]
// Cada corrida imprime «VEREDICTO <esc> OK|FALLA · …».
// (0.7.0) COLA_FLOW_DOM=0311 → la MISMA Flow falsa en es-419 (los nombres del 03-11, el panel que sólo abre, las capas con
//   fondo, el submenú de «Descargar» y las trampas: variante_flow.js). Sin la variable, la de siempre (es), igual byte a byte.
//   En las dos: el idioma anotado UNA vez; en es, ningún sustituto; en es-419, ninguna trampa tocada
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');
const crypto = require('crypto');
const { execFile } = require('child_process');
const ESCS = ['frases', 'cuenta-antes', 'cuenta-despues', 'cuenta-descarga', 'cuenta-recarga', 'cuenta-dialogo', 'cuenta-vuelo3', 'cuenta-captcha',
  'rechazo3de5', 'rechazo-separados', 'error-fuera', 'dudoso-llega', 'dudoso-nunca', 'tarde', 'recarga', 'recarga-bajando', 'sw', 'falla2', 'reintentar-pausa',
  'error-desconocido', 'timeout-parcial', 'eleccion-broll', 'tanda-depende', 'orden-a3', 'orden-a1', 'orden-rechazo', 'orden-dudoso', 'claude-elige'];
const MODO = process.argv[2] || 'todos';
const EXTARG = process.argv[3] && !process.argv[3].startsWith('--') ? process.argv[3] : path.join(__dirname, '..', 'extension-v2');
if (MODO === 'todos' || MODO.includes(',')) {
  const lista = MODO === 'todos' ? ESCS : MODO.split(',');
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
    console.log(`\n${lista.length - malos.length}/${lista.length} OK` + (malos.length ? ' · FALLAN: ' + malos.join(', ') : '') + (process.env.COLA_FLOW_DOM ? ' · DOM ' + process.env.COLA_FLOW_DOM : ''));
    process.exit(malos.length ? 1 : 0);
  });
  return;
}

const { JSDOM } = require('C:/Users/user/Downloads/EdicionClaude/hyperframes/node_modules/.bun/jsdom@29.1.1/node_modules/jsdom');
const V = require('./variante_flow.js');   // (0.7.0) es / es-419 según COLA_FLOW_DOM
const L = V.L;
const EXT = path.resolve(EXTARG) + path.sep;
const T0 = Date.now();
const seg = () => ((Date.now() - T0) / 1000).toFixed(1) + 's';
const esperar = (ms) => new Promise((r) => setTimeout(r, ms));
const clone = (v) => (v === undefined ? undefined : JSON.parse(JSON.stringify(v)));
const SELJ = JSON.parse(fs.readFileSync(EXT + 'selectores.json', 'utf8'));
Object.assign(SELJ.tiempos, { poll_s: 1, pausa_entre_descargas_s: [0, 0], pausa_accion_s: [0, 0], pausa_entre_envios_s: [0, 0], timeout_imagen_s: 60, timeout_video_s: 60, timeout_selector_s: 6 });
SELJ.ext.espera_arranque_s = 10;
Object.assign(SELJ.ext, { variantes_video: 3, forzar_hl: false });   // (0.7.1 parte B) las pruebas viejas: video ×3 y sin la recarga ?hl=es (su tabs.update no navega)
const V2J = JSON.parse(fs.readFileSync(EXT + 'selectores-v2.json', 'utf8'));
const V2_REAL = clone(V2J);
Object.assign(V2J, { llegada_estable_ms: 150, llegada_parcial_s: 3, eleccion_aviso_s: 1, tarjeta_rara_s: 3, puente: { url: 'http://127.0.0.1:1', reintento_s: 999, tick_s: 1, empuje_s: 0.3 } });
V2J.reenvio_imagen_nada = false;   // (0.7.2 T3) los dudosos de IMAGEN como antes de T2 (el reenvío solo se prueba en rev_v2c/escenarios_pasajero.js)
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
const TODO_LOG = new Set();   // (0.7.0) cada renglón que pasó por store.log
function avisarCambio(ch) { if (ch.log) (ch.log.newValue || []).forEach((l) => TODO_LOG.add(l)); for (const C of CTXS) if (!C.muerta) for (const f of C.chLs) setTimeout(() => { if (!C.muerta) f(ch, 'local'); }, 0); }
function storageDe(C) {
  return {
    local: {
      get(k) { if (C.muerta) return nunca(); const ks = k == null ? Object.keys(store) : [].concat(k); const o = {}; ks.forEach((x) => { if (x in store) o[x] = clone(store[x]); }); return Promise.resolve(o); },
      set(o) { if (C.muerta) return nunca(); const ch = {}; for (const [k, v] of Object.entries(o)) { ch[k] = { oldValue: store[k], newValue: clone(v) }; store[k] = clone(v); } avisarCambio(ch); return Promise.resolve(); },
      remove(k) { if (C.muerta) return nunca(); const ch = {}; for (const x of [].concat(k)) { ch[x] = { oldValue: store[x] }; delete store[x]; } avisarCambio(ch); return Promise.resolve(); },
    },
    onChanged: { addListener: (f) => C.chLs.push(f) },
  };
}
const CH = nuevoCtx('maqueta', { setTimeout, setInterval, clearTimeout, clearInterval });
const S = storageDe(CH).local;
function fetchFalso(url) {
  if (String(url).startsWith('ext://')) {
    const f = String(url).slice(6);
    const data = f === 'selectores.json' ? SELJ : f === 'selectores-v2.json' ? V2J : null;
    return Promise.resolve({ ok: !!data, status: data ? 200 : 404, json: async () => clone(data), text: async () => JSON.stringify(data) });
  }
  return Promise.reject(new Error('puente apagado (a propósito)'));
}
const SW = { actual: null };
const INST = { actual: null, n: 0 };
function aSW(msg, sender, cb) {   // runtime.sendMessage (pestaña o panel) → el service worker de AHORA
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
function bajar(item) {
  item.id = ++dlId;
  descargas.push(item);
  const C = SW.actual;
  const fin = (s) => {
    const rel = ((s && s.filename) || item.filename).replace(/\\/g, '/');
    item.filename = 'C:\\Users\\user\\Downloads\\' + rel.replace(/\//g, '\\');
    if (!(item.url && item.url.startsWith('data:'))) { BAJADO.push({ final: rel, verdad: item.__verdad, t: seg() }); if (FLOW.alBajado) FLOW.alBajado(BAJADO.length); }
    setTimeout(() => { const C2 = SW.actual; if (C2 && !C2.muerta) C2.dl.forEach((f) => f({ id: item.id, state: { current: 'complete' } })); }, 30);
  };
  if (!C || C.muerta || !C.det.length) { fin(); return item.id; }
  let r = false;
  const sug = (s) => { if (!r) { r = true; fin(s); } };
  if (C.det[0](item, sug) !== true && !r) sug();
  return item.id;
}
function arrancarSW() {
  const C = nuevoCtx('sw', { setTimeout, setInterval, clearTimeout, clearInterval });
  Object.assign(C, { det: [], dl: [], detach: [], alarm: [], notif: [] });
  const chrome = {
    storage: storageDe(C),
    runtime: { id: EXT_ID, lastError: undefined, getManifest: () => ({ version: MANIF.version }), getURL: (p) => 'ext://' + p, onInstalled: lst([]), onStartup: lst([]), onMessage: lst(C.onMsg) },
    tabs: { sendMessage: (tab, msg) => (C.muerta ? nunca() : aContenido(msg)), get: async (id) => ({ id, windowId: 1, active: true }), query: async () => [{ id: 7, windowId: 1, active: true, url: V.url('https://flow.google.com/project/x') }], update: async () => {} },
    windows: { update: async () => {} },
    action: { setBadgeText: async (o) => { if (!C.muerta && BADGE[BADGE.length - 1] !== o.text) BADGE.push(o.text); }, setBadgeBackgroundColor: async () => {}, setTitle: async () => {} },
    sidePanel: { setPanelBehavior: async () => {} },
    alarms: { get: async () => null, create: () => {}, onAlarm: lst(C.alarm) },
    notifications: { create: async (id, o) => { if (!C.muerta) AVISOS.push({ id, ...o, t: seg() }); return id; }, clear: async () => true, onClicked: lst(C.notif) },
    debugger: { onDetach: lst(C.detach), attach: async () => {}, detach: async () => {}, sendCommand: async (t, m, p) => { if (C.muerta) return nunca(); raton(p); } },
    downloads: {
      onDeterminingFilename: lst(C.det), onChanged: lst(C.dl),
      search: async (q) => { if (q.id) return descargas.filter((x) => x.id === q.id); const re = new RegExp(q.filenameRegex); return descargas.filter((x) => re.test(x.filename)); },
      download: async (o) => bajar({ url: o.url, filename: o.filename, byExtensionId: EXT_ID, mime: 'application/json' }),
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

// ---------------- la página de Flow (la de rev_maqueta.js) + ganchos por escenario
const dom = new JSDOM(V.html(`<!doctype html><html><body>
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
</div></body></html>`), { pretendToBeVisual: true, runScripts: 'outside-only', url: V.url('https://flow.google.com/project/25c52755-2314-493b-8349-f910aa55fc9d') });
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
Object.defineProperty(W.HTMLElement.prototype, 'innerText', { get() { return oculto(this) ? '' : L.nueva ? V.textoVisible(this, oculto) : this.textContent; } });   // (0.7.0) es-419: sin lo oculto, como Chrome
const FLOW = { alEnviar: null, alEscribir: null, alMenu: null, reut: false, perderClic: false };
let nEscrito = 0, selTodo = null;
// (0.7.2.16) como el NAVEGADOR: después de selectAll (en un input, también su select()), insertText REEMPLAZA; si no, AGREGA al final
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
function raton(p) {
  const el = d.elementFromPoint(p.x, p.y) || d.body;
  const mk = (type) => { const e = new W.MouseEvent(type, { bubbles: true, cancelable: true, clientX: p.x, clientY: p.y }); e.__cdp = true; el.dispatchEvent(e); };
  if (p.type === 'mouseMoved') mk('mousemove');
  if (p.type === 'mousePressed') mk('mousedown');
  if (p.type === 'mouseReleased') { mk('mouseup'); mk('click'); }
}
const radioDe = (l) => [...d.querySelectorAll('[role=radio]')].find((r) => r.textContent.trim().endsWith(l));
const marcado = (l) => { const r = radioDe(l); return !!r && r.getAttribute('aria-checked') === 'true'; };   // (0.7.0) el radio puede no estar (duración según el modelo)
let modelo = 'Nano Banana Pro';
// (0.7.1 parte B) el costo según modelo, resolución y duración (V.costoDe). Diferido: el panel es-419 redibuja duración y
// resolución DESPUÉS del modelo; también se repinta con cada radio. La cuenta de la pestaña con saldo de sobra (no rota)
const costo = () => setTimeout(() => { const r = V.marcados(d); $('#costo').textContent = L.costo(V.costoDe(modelo, r.res, r.dur)); }, 0);
d.addEventListener('click', (e) => { if (e.target.closest && e.target.closest('[role=radio]')) costo(); });
V.cuenta(d, { email: 'leaaroldan@gmail.com',   // (0.7.2.17 A1) la cuenta de fábrica (CF.CUENTAS_DEF)
  nombre: 'Leandro', saldo: 1000, renueva: '20:42', avisar: (t) => NOTAS.push(seg() + ' ' + t) });
const VERDAD = new Map();
const GENS = new Map();
const FAV = new Set();
let gen = 0;
const claveDeSrc = (s) => (/asb\/([\w-]+)=/.exec(s || '') || [0, ''])[1];
if (!L.nueva) {   // la de siempre (es)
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
  V.capas(d, (t) => NOTAS.push(seg() + ' ' + t));
}
// (0.7.0) es-419: un Escape SINTÉTICO no cierra nada (medido en el menú de la tarjeta); la tecla real, sí
d.addEventListener('keydown', (e) => { if (e.key === 'Escape' && (!L.nueva || e.isTrusted)) { $('#mm').hidden = true; $('#mt').hidden = true; } });
function chip(src) {
  const c = d.createElement('flow-image-ingredient-chip');
  // 27-10: como la Flow real (la «×» es un mat-icon «cancel» transparente hasta el hover, no un img[alt=cancel])
  c.innerHTML = `<button class="chip-container" aria-label="Ingrediente"><div class="chip-image-wrapper"><img alt="Imagen del ingrediente" class="chip-image" src="${src}"></div><div class="hover-icon-overlay" style="opacity:0"><mat-icon role="img" class="mat-icon hover-icon google-symbols" aria-hidden="true">cancel</mat-icon></div></button>`;
  c.querySelector('mat-icon.hover-icon').addEventListener('click', (e) => { if (e.__cdp) { c.remove(); if ($('#inicio')) $('#inicio').innerHTML = L.inicio; } });
  $('#chips').appendChild(c);
}
function abrirLista(e) {
  if (!e.__cdp) return;
  const recursos = [...d.querySelectorAll('#grilla img[data-media-id]')].map((i) => ({ src: i.src, t: i.alt, fav: !!i.closest('.tile').querySelector('[aria-label="' + L.favSi + '"]') }));
  let lb = $('#lb');
  if (lb) lb.remove();
  lb = d.createElement('div');
  lb.id = 'lb';
  lb.setAttribute('role', 'listbox');
  lb.innerHTML = '<input placeholder="Buscar recursos">' + recursos.map((r) => `<div role="option"><img src="${r.src.replace('=s512', '=s128')}"><span>${r.t}</span>${r.fav ? '<i>favorite</i>' : ''}</div>`).join('');
  d.body.appendChild(lb);
  lb.querySelectorAll('[role=option]').forEach((o) => o.addEventListener('click', (ev2) => {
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
}
$('#inicio').addEventListener('click', abrirLista);
$('[aria-label="' + L.ingrediente + '"]').addEventListener('click', abrirLista);
let nMenu = 0;
function menuTarjeta(tile) {
  const img = tile.querySelector('img[data-media-id]');
  const vid = tile.querySelector('video');
  if (FLOW.alMenu) FLOW.alMenu(tile, ++nMenu);
  const anadir = () => { chip(img.src); if (marcado('Fotogramas') && marcado(L.video)) $('#inicio').innerHTML = `<img src="${img.src}">${L.inicio}`; };
  const elegir = () => {
    const k = claveDeSrc(img ? img.src : vid && vid.getAttribute('src'));
    setTimeout(() => bajar({ url: 'blob:https://flow.google.com/abc', mime: img ? 'image/png' : 'video/mp4', filename: img ? 'Woman.png' : 'Woman_20261026.mp4', __verdad: { clave: k, ...(VERDAD.get(k) || {}) } }), 120);
  };
  if (L.nueva) {   // (0.7.0) es-419: el menú medido; «Descargar ▸» abre un SUBMENÚ aparte (SIN VER: lo que trae; variante_flow.js)
    V.menuTarjeta(d, { img: !!img, calidades: img ? ['1K Tamaño original', '4K 50 ' + L.unidad] : V.calidadesVideo(), anadir, alElegir: elegir,   // (22-11) el submenú REAL de hoy (con la 1080p)
      fav: () => { const b = tile.querySelector('[aria-label="' + L.favNo + '"]'); if (b) { MAQ++; b.click(); MAQ--; } } });
    return;
  }
  $('#mt').innerHTML = (img ? '<div role="menuitem" id="an">add Añadir a la petición</div>' : '') + '<div role="menuitem" id="de">download Descargar</div>';
  $('#mt').hidden = false;
  if (img) $('#an').addEventListener('click', () => { anadir(); $('#mt').hidden = true; });
  $('#de').addEventListener('click', () => {
    $('#mt').innerHTML = img ? '<div role="menuitem">1K Tamaño original</div>' : V.calidadesVideo().map((q) => '<div role="menuitem">' + q + '</div>').join('');   // (22-11) con la 1080p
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
function marcador(g, i) { const t = d.createElement('div'); t.className = 'tile'; t.innerHTML = '<span>12 %</span><button aria-label="Más opciones">more</button>'; t.__g = g; t.__i = i; return t; }
const RECHAZO_TXT = 'No se pudo generar: infringe nuestras políticas';
function completar(g) {
  const G = GENS.get(g);
  if (!G || G.listo) return;
  const pl = G.plan;
  G.tiles.forEach((t, i) => {
    if ((pl.quedan || []).includes(i)) { const s = t.querySelector('span'); if (s) s.textContent = '57 %'; return; }
    const k = (G.video ? 'v' : 'g') + g + '_' + i;
    if (!pl.rechazo) VERDAD.set(k, { prompt: G.prompt, g, i, video: G.video });
    t.innerHTML = pl.rechazo ? `<span>${typeof pl.rechazo === 'string' ? pl.rechazo : RECHAZO_TXT}</span><button aria-label="Más opciones">more</button>`
      : G.video ? `<flow-video-tile><video src="https://flow.google.com/asb/${k}=s512"></video></flow-video-tile>${botones()}` : `<img data-media-id="${k}" src="https://flow.google.com/asb/${k}=s512" alt="Generated image">${botones()}`;
    t.__prompt = G.prompt;
  });
  G.listo = true;
  G.tListo = Date.now();
  if (!pl.rechazo && !G.video && FAV.has(G.prompt)) setTimeout(() => { const b = G.tiles[1].querySelector('[aria-label="' + L.favNo + '"]'); if (b) { MAQ++; b.click(); MAQ--; } }, 600);
}
$('[aria-label="Iniciar generación"]').addEventListener('click', (e) => {
  if (!e.__cdp) { NOTAS.push('CLIC NO REAL en enviar'); return; }
  const video = marcado(L.video);
  const prompt = $('.ProseMirror').textContent;
  const g = ++gen;
  const info = { g, t: seg(), ms: Date.now(), vuelo: [...GENS.values()].filter((x) => !x.listo).length + 1, video, prompt, modelo, x3: marcado('x3'), r916: marcado('9:16'),
    chips: [...d.querySelectorAll('#chips flow-image-ingredient-chip img:not([alt=cancel])')].map((i) => claveDeSrc(i.src)), inicio: claveDeSrc(($('#inicio img') || {}).src) };
  ENVIOS.push(info);
  const pl = Object.assign({ marcadores: 'si', dura: video ? 9000 : 7000 }, (FLOW.alEnviar && FLOW.alEnviar(g, info)) || {});
  const G = { g, tiles: [0, 1, 2].map((i) => marcador(g, i)), prompt, video, listo: false, plan: pl, puestos: false };
  GENS.set(g, G);
  G.poner = () => {
    if (G.puestos) return;
    G.puestos = true;
    G.tiles.forEach((t) => $('#grilla').prepend(t));
    NOTAS.push(seg() + ' marcadores del envío ' + g);
    if (pl.texto) setTimeout(() => { const s = G.tiles[0].querySelector('span'); if (s && !G.listo) s.textContent = pl.texto; }, 2000);
    setTimeout(() => completar(g), pl.dura);
  };
  if (pl.marcadores === 'si') G.poner();
  else if (typeof pl.marcadores === 'number') setTimeout(G.poner, pl.marcadores);
  if (pl.alClic) pl.alClic(G);
});

// ---------------- instancias del content script (recarga = matar la vieja + página redibujada + una nueva)
function nuevaInstancia() {
  const C = nuevoCtx('ct' + (++INST.n), { setTimeout: W.setTimeout.bind(W), setInterval: W.setInterval.bind(W), clearTimeout: W.clearTimeout.bind(W), clearInterval: W.clearInterval.bind(W) });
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
  for (const s of ['#aj', '#mm', '#mt', '#panel-cuenta', ...(L.nueva ? ['#sub'] : [])]) $(s).hidden = true;   // (0.7.0) es-419: también el submenú · (0.7.1) y el panel de la cuenta
  [...d.querySelectorAll('#lb, [data-cola-flow]')].forEach((x) => x.remove());
  delete W.__colaFlow2;
  nuevaInstancia();
  await esperar(800);
}

// ---------------- ayudas de los escenarios
const FALLAS = [];
const chequeo = (ok, que) => { if (!ok) FALLAS.push(que); return ok; };
const run = () => store.run || {};
const estado = () => run().estado;
const prog = (id) => (store.prog || {})[id] || {};
const items = () => (store.cola ? store.cola.items : []);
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
// 0 clics, 0 envíos y 0 descargas NUEVAS desde que apareció el aviso. Una descarga YA pedida (clic de calidad hecho antes
// del aviso) puede terminar después, 0,1 s o 1 s: Chrome ya la tiene y no se cancela (26-10, revisor H1: antes esto
// contaba archivos TERMINADOS y fallaba por carrera en cuenta-vuelo3). Cada descarga sale de un clic de calidad, así que
// «archivos bajados ≤ clics de calidad anteriores al aviso» + «0 clics nuevos» = ninguna descarga nueva.
const calidades = (hasta) => CLICS.slice(0, hasta).filter((c) => /Tamaño original|1080p/.test(c.que)).length;   // (22-11) el video baja en 1080p
const quietoTras = (a, que) => {
  chequeo(CLICS.length === a.nClic, que + ': ' + (CLICS.length - a.nClic) + ' clic(s) DESPUÉS del aviso: ' + CLICS.slice(a.nClic).map((c) => c.que).join(','));
  chequeo(ENVIOS.length === a.nEnvio, que + ': ' + (ENVIOS.length - a.nEnvio) + ' envío(s) después del aviso');
  chequeo(BAJADO.length <= calidades(a.nClic), que + ': ' + BAJADO.length + ' archivo(s) bajados con sólo ' + calidades(a.nClic) + ' descarga(s) pedidas antes del aviso');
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

// ---------------- H29 c6 como la cola real: 1 IMG del que dependen 7 a-roll + 4 b-roll (orden de cola: IMG, A01-A07, P02-P08)
const IMG_C6 = 'c6-IMG-CocinaFrasco';
const BR_C6 = [
  ['c6-P02-MESA-OIDO', 'Mujer de 50 años sentada a la mesa del comedor se toca el oído derecho, taza de café, luz de tarde.', 'Static camera. She lowers the cup and presses her ear.'],
  ['c6-P04-SILLON-ZUMBIDO', 'Hombre de 60 años en un sillón de cuero con los ojos cerrados, gesto de molestia por un zumbido.', 'Slow push-in on his face as he frowns.'],
  ['c6-P06-RENDER-OIDO-NERVIOS', 'Render 3D del oído interno con nervios brillantes en azul y dorado sobre fondo oscuro.', 'The camera orbits slowly around the glowing nerves.'],
  ['c6-P08-DORMITORIO-ALIVIADA', 'Mujer de 45 años despierta en su dormitorio por la mañana, sonríe aliviada, sábanas blancas.', 'She stretches and smiles in the soft morning light.'],
];
const colaC6 = () => ({ tanda: 'H29', piezas: { c6: {} }, items: [{ id: IMG_C6, pieza: 'c6', carpeta: 'c6', tipo: 'imagen', prompt_imagen: 'Mujer argentina de 45 años en su cocina, frasco de vidrio sobre la mesada, luz de mañana.' }]
  .concat(Array.from({ length: 7 }, (_, i) => ({ id: 'c6-A0' + (i + 1), pieza: 'c6', carpeta: 'c6', tipo: 'video_aroll', depende_de: [IMG_C6], prompt_video: `[UGC, FEMALE, 45, ARGENTINIAN.] Toma ${i + 1} en la cocina. Audioline: "Frase ${i + 1} de la pieza c6, distinta."` })))
  .concat(BR_C6.map(([id, pi, pv]) => ({ id, pieza: 'c6', carpeta: 'c6', tipo: 'video_broll', prompt_imagen: pi, prompt_video: pv }))) });
// ORDEN (Leandro 26-10, v2d): las 5 imágenes primero; los videos recién sin imágenes por mandar ni generándose, en orden
// de cola; la elección TARDÍA (P04) entra al final sin frenar a nadie. o.rechazo: Flow rechaza la imagen de P06 (su
// video nunca sale, el resto sigue). o.dudoso: la imagen de P04 queda dudosa → (H2) frena imágenes Y videos con el aviso
// «Dudoso: … resolvelo para seguir con los videos»; Leandro la saltea en su fila → P06/P08 y después todos los videos.
async function ordenC6(o) {
  const K = o.aLaVez;
  const TARDE = o.dudoso ? null : 'c6-P04-SILLON-ZUMBIDO';
  const RECH = o.rechazo ? 'c6-P06-RENDER-OIDO-NERVIOS' : null;
  const DUD = o.dudoso ? 'c6-P04-SILLON-ZUMBIDO' : null;
  let r = await puente('cargar_cola', { cola: colaC6(), reemplazar: true });
  chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
  await CF.ajustarCfg(S, { a_la_vez: K });
  const its = items();
  const de = (id) => its.find((i) => i.id === id);
  its.filter((i) => i.prompt_imagen && i.id !== TARDE).forEach((i) => FAV.add(i.prompt_imagen));   // ❤ de Leandro al llegar
  FLOW.alEnviar = (g, info) => {
    const p = { dura: K === 1 ? (info.video ? 4000 : 3000) : (info.video ? 8000 : 6000) };   // con 3: que se solapen de verdad
    if (RECH && info.prompt === de(RECH).prompt_imagen) return { ...p, rechazo: true };
    if (DUD && info.prompt === de(DUD).prompt_imagen) return { ...p, marcadores: 'nunca' };
    return p;
  };
  r = await puente('empezar');
  chequeo(r && r.ok, 'empezar del puente: ' + JSON.stringify(r));
  const vids = () => ENVIOS.filter((e) => e.video);
  const tira = () => ENVIOS.map((e) => (e.video ? 'V' : 'I')).join('');
  let corte = ENVIOS.length;   // hasta dónde rige «imágenes primero» (el dudoso las suelta tarde, a propósito)
  if (DUD) {
    await hasta(() => prog(DUD).estado === 'dudoso' && estado() === 'pausa', 40e3, 'imagen dudosa + pausa');
    r = await puente('seguir');
    chequeo(r && r.ok, 'seguir del puente tras el dudoso: ' + JSON.stringify(r));
    // (H2, coordinador 26-10) con una imagen dudosa no sale NADA nuevo (ni imágenes ni videos) y avisa
    await hasta(() => estado() === 'espera' && /Dudoso: .*resolvelo para seguir con los videos/.test(run().msg || ''), 60e3, 'aviso «Dudoso: … resolvelo para seguir con los videos»');
    await esperar(2500);
    chequeo(vids().length === 0 && ENVIOS.length === 3, 'mandó con una imagen dudosa: ' + tira());
    corte = ENVIOS.length;
    r = await panel('alternar', { item: DUD });   // Leandro: miró Flow, no salió nada → la saltea (no se reenvía)
    chequeo(r && r.ok, 'alternar del panel (saltear el dudoso): ' + JSON.stringify(r));
  } else {
    const nOtros = 7 + BR_C6.length - 1 - (RECH ? 1 : 0);   // todos menos el de la elección tardía (y el rechazado)
    await hasta(() => vids().length === nOtros, 220e3, nOtros + ' videos (todos menos el de la elección tardía)');
    await esperar(2000);
    chequeo(vids().length === nOtros && envDe(de(TARDE), true) === 0 && !prog(TARDE).elegida, 'un video sin elección: ' + tira());
    chequeo(((store.opciones || {}).items || []).some((x) => x.id === TARDE), TARDE + ' no figura esperando elección');
  }
  const kT = TARDE && prog(TARDE).g_img && prog(TARDE).g_img.ordenKeys[2].replace(/^m:/, '');
  if (TARDE) {
    r = await panel('elegir', { item: TARDE, n: 3 });   // la elección TARDÍA (número 3 en el panel)
    chequeo(r && r.ok, 'elegir tardío: ' + JSON.stringify(r));
  }
  await hasta(() => estado() === 'terminado', 220e3, 'terminado');
  // 1) imágenes primero: las 5 (el IMG, que tiene 7 dependientes, la 1.ª) y ningún video con una imagen por mandar o generándose
  const imgs = ENVIOS.filter((e) => !e.video);
  chequeo(imgs.length === 5, 'imágenes enviadas ' + imgs.length + ' (5)');
  chequeo(ENVIOS[0] && ENVIOS[0].prompt === de(IMG_C6).prompt_imagen, 'la 1.ª no fue la imagen del IMG: ' + (ENVIOS[0] || {}).prompt);
  chequeo(ENVIOS.slice(0, 5).every((e) => !e.video), 'orden de envíos ' + tira() + ' (esperaba las 5 imágenes primero)');
  const finImg = Math.max(...imgs.map((e) => (DUD && e.prompt === de(DUD).prompt_imagen ? 0 : (GENS.get(e.g) || {}).tListo || Infinity)));
  const v1 = ENVIOS.find((e) => e.video);
  chequeo(v1 && v1.ms >= finImg, 'un video salió con una imagen generándose (video ' + (v1 && v1.t) + ')');
  if (DUD) {   // las que destrabó Leandro: sus imágenes antes que sus videos
    for (const id of ['c6-P06-RENDER-OIDO-NERVIOS', 'c6-P08-DORMITORIO-ALIVIADA']) {
      const iI = ENVIOS.findIndex((e) => !e.video && e.prompt === de(id).prompt_imagen);
      const iV = ENVIOS.findIndex((e) => e.video && e.prompt === de(id).prompt_video);
      chequeo(iI >= corte && iV > iI, id + ': imagen ' + iI + ' video ' + iV + ' (corte ' + corte + ')');
    }
    chequeo(envDe(de(DUD), false) === 1 && envDe(de(DUD), true) === 0 && ['saltear', 'salteado'].includes(prog(DUD).estado), 'el dudoso se reenvió o dio video: ' + prog(DUD).estado);
  }
  // 2) videos: en orden de cola; la elección tardía, la última (sin frenar a los demás) y de SU imagen
  const orden = vids().filter((e) => !TARDE || e.prompt !== de(TARDE).prompt_video).map((e) => its.findIndex((i) => i.prompt_video === e.prompt));
  chequeo(orden.every((x, i) => !i || x > orden[i - 1]), 'videos fuera del orden de cola: ' + orden.join(','));
  if (TARDE) {
    const u = ENVIOS[ENVIOS.length - 1];
    chequeo(u.video && u.prompt === de(TARDE).prompt_video && u.inicio === kT, 'la elección tardía no fue la última o no salió de la elegida: ' + tira() + ' · ' + JSON.stringify([u.prompt.slice(0, 30), u.inicio, kT]));
  }
  // 3) cada video de SU imagen elegida; el rechazado nunca da video; «a la vez» se respeta
  const kImg = ((prog(IMG_C6).elegida || {}).key || '?').replace(/^m:/, '');
  for (const e of vids().filter((x) => /^\[UGC/.test(x.prompt))) chequeo(e.chips.length === 1 && e.chips[0] === kImg, 'a-roll con ' + JSON.stringify(e.chips) + ' (IMG elegido ' + kImg + ')');
  for (const [id] of BR_C6.filter(([x]) => x !== RECH && x !== DUD)) {
    const ev = vids().filter((e) => e.prompt === de(id).prompt_video);
    const k = ((prog(id).elegida || {}).key || '?').replace(/^m:/, '');
    chequeo(ev.length === 1 && ev[0].inicio === k, id + ': su video no salió de SU elegida ' + k + ' → ' + JSON.stringify(ev.map((e) => e.inicio)));
  }
  if (RECH) chequeo(prog(RECH).estado === 'error' && prog(RECH).rechazo && envDe(de(RECH), true) === 0 && envDe(de(RECH), false) === 1, RECH + ': ' + prog(RECH).estado + ' · videos ' + envDe(de(RECH), true));
  const maxV = Math.max(...ENVIOS.map((e) => e.vuelo));
  // (la maqueta tarda ~3,5 s en preparar cada envío: con 3 a la vez se solapan 2-3; lo que no puede pasar es > K)
  if (!DUD) chequeo(maxV <= K && (K === 1 || maxV >= 2), 'a la vez ' + K + ': en Flow volaron hasta ' + maxV);
  const nVid = 7 + BR_C6.length - (RECH ? 1 : 0) - (DUD ? 1 : 0);
  chequeo(vids().length === nVid && BAJADO.length === 1 + 3 * nVid, 'videos ' + vids().length + ' (' + nVid + ') · archivos ' + BAJADO.length + ' (' + (1 + 3 * nVid) + ')');
  for (const it of its.filter((i) => i.id !== RECH && i.id !== DUD)) chequeo(prog(it.id).estado === 'hecho', it.id + ': ' + prog(it.id).estado + ' ' + (prog(it.id).error || ''));
  verdadOk();
  return 'a la vez ' + K + ' · ' + tira() + ' · máx en Flow ' + maxV + (RECH ? ' · P06 rechazada' : '') + (DUD ? ' · P04 dudosa (corte ' + corte + ')' : ' · P04 elegida tarde');
}

// ---------------- escenarios
const E = {
  async frases() {   // las listas de selectores-v2.json contra frases plausibles (sin Flow)
    const n = CF.norm;
    const A = V2_REAL.avisos_flow;
    const cuenta = A.cuenta.map(n);
    const pag = A.cuenta_pagina.map(n);   // (v2c H5) lo que se busca en TODO el texto de la página (aviso sin role)
    const fallo = [...SELJ.ext.senales_error, ...(A.fallo_tarjeta || [])].map(n);
    const si = ['Verify it’s you', 'You’ve hit your limit', 'Verifica que no eres un robot', 'Verifica tu identidad', 'Verify your identity', 'Superaste el límite de generaciones de hoy',   // (v2c H8: apóstrofo tipográfico y frases compuestas)
      'Se ha superado el límite de solicitudes', 'Se ha alcanzado el límite de peticiones', 'Tu cuenta ha sido suspendida', 'Your account has been suspended', 'Tu cuenta está restringida temporalmente',
      'Tu cuenta fue suspendida', 'Superaste el límite de cuota', 'Confirma tu identidad', 'Confirm it’s you',
      'Detectamos actividad inusual en tu cuenta', 'Actividad sospechosa detectada', 'Demasiadas solicitudes. Intenta de nuevo en unos minutos.', 'Has alcanzado el límite de uso diario',
      'Alcanzaste tu límite diario de generaciones', 'Llegaste al límite de generaciones de hoy', 'Límite alcanzado', 'Superaste la cuota', 'Too many requests', "You've reached your daily limit",
      'Usage limit reached', "Verify it's you", 'Confirma que eres tú', 'No tienes suficientes créditos', 'Inténtalo de nuevo más tarde', 'Vuelve a intentarlo más tarde', 'Volvé a intentarlo más tarde',
      'Try again later', 'Rate limit exceeded', 'Vuelve a intentarlo mañana'];
    const no = ['La generación consumirá 0 puntos', 'La generación usará 0 créditos', 'La generación usará 10 créditos', '12 %', 'Generando…', 'Imagen generada', 'Generated image', 'Veo 3.1 - Lite [Lower Priority]', 'Nano Banana 2.1', 'Descarga iniciada',
      'Se añadió a la petición', 'No se pudo generar: infringe nuestras políticas', 'Algo salió mal', 'Reutilizar petición', 'Añadir a la petición', 'Política de privacidad', 'Inténtalo de nuevo.',
      // (v2c H8) contadores y textos de cuenta que NO son un aviso: una raíz suelta (credit, limit, quota, robot…) los frenaría para siempre
      'Créditos: 120', 'Créditos de IA restantes: 1.200', 'Puntos disponibles: 80', 'Unlimited generations', 'Generaciones ilimitadas', 'Límite de 500 caracteres', 'Character limit: 1,000', 'Tu cuenta de Google',
      'Gestionar tu cuenta', 'Manage your Google Account', 'Account settings', 'Tu plan: Google AI Pro', 'Tu suscripción incluye 12.500 créditos', 'Ver planes', 'Contenido restringido', 'Verifica tu correo',
      'Signed in as leandro', 'Quitar de la petición', 'Imagen de referencia',
      // (0.7.0) los nombres es-419 (03-11) de la página: ninguno es un aviso de cuenta
      'Volver a usar la instrucción', 'Agregar a la instrucción', 'Agregar a Favoritos', 'Quitar de favoritos', 'Botón de configuración', 'Configuración', 'Página principal',
      'Detalles de la cuenta', 'Más opciones para el proyecto', 'Opciones para filtrar y ordenar', 'Agregar menú de contenido multimedia', 'Ayuda sobre el producto',
      'Agregar ingredientes al cuadro de instrucción', 'Expandir la instrucción', 'Enviar lote a la papelera', 'Intercambiar el primer y el último marco', 'Iniciar', 'Finalizar', 'Omni 1.1 Flash',
      // (v2c H8, repar. 2) límites del PROMPT: no son de la cuenta (un freno total por esto para toda la corrida)
      'Se ha superado el límite de caracteres del prompt', 'Superaste el límite de caracteres', 'Límite de generaciones simultáneas: 3', 'Character limit exceeded', 'Se ha alcanzado el límite de 4 imágenes de referencia'];
    for (const s of si) chequeo(cuenta.some((x) => n(s).includes(x)), 'CUENTA no detecta «' + s + '»');
    for (const s of no) chequeo(!cuenta.some((x) => n(s).includes(x)), 'CUENTA salta con «' + s + '» (falso)');
    for (const s of no) chequeo(!pag.some((x) => n(s).includes(x)), 'PÁGINA (cuenta_pagina) salta con «' + s + '» (falso)');
    // (v2c H8) CF.norm pliega apóstrofos y comillas tipográficos: «Verify it’s you» == «verify it's you»
    chequeo(n('Verify it’s you') === "verify it's you" && n('It‘s ʼx´ `y`') === "it's 'x' 'y'" && n('“Hola”') === '"hola"', 'CF.norm no pliega los apóstrofos/comillas tipográficos: ' + JSON.stringify([n('Verify it’s you'), n('It‘s ʼx´ `y`'), n('“Hola”')]));
    chequeo(['Couldn’t generate this video'].every((s) => fallo.some((x) => n(s).includes(x))), 'tarjeta: «Couldn’t generate» (apóstrofo tipográfico) no es rechazo');
    for (const s of ['No se pudo generar', 'Esta solicitud infringe nuestras políticas de uso', 'Something went wrong', 'Generation failed']) chequeo(fallo.some((x) => n(s).includes(x)), 'tarjeta: no es rechazo «' + s + '»');
    for (const s of ['Política de privacidad', 'Condiciones del servicio', 'Generated image', '57 %']) chequeo(!fallo.some((x) => n(s).includes(x)), 'tarjeta: «' + s + '» parece rechazo (falso)');
    const debil = [...A.fallo, ...(A.error_debil || [])].map(n);   // un aviso DESCONOCIDO que suena a error → pausa suave
    for (const s of ['Uy, hubo un problema al procesar tu solicitud', 'Request failed', 'No pudimos procesar tu solicitud', 'Unable to load project', 'Lo sentimos, inténtalo de nuevo', 'La sesión expiró']) chequeo(debil.some((x) => n(s).includes(x)), 'aviso: «' + s + '» no pausa');
    for (const s of ['Tu video se guardó en la galería', 'Descarga iniciada', 'Se añadió a la petición', 'Imagen copiada', 'Generando…', 'Listo', '12 %', 'Nano Banana 2.1']) chequeo(!debil.some((x) => n(s).includes(x)), 'aviso: «' + s + '» pausaría (falso)');
    return 'frases ' + si.length + '+/' + no.length + '−';
  },
  async 'cuenta-antes'() {   // aparece mientras prepara el envío 2 (antes del clic)
    await cargar({ ugc: 4 });
    let a = null;
    FLOW.alEscribir = (v, n) => { if (n === 2 && !a) a = aviso('status', 'Tu cuenta ha sido suspendida temporalmente. Inténtalo de nuevo más tarde.'); };   // (0.7.2 T3) era «actividad inusual»: ahora es BLOQUEO (no freno)
    await panel('empezar');
    await hasta(() => a, 30e3, 'aviso puesto');
    if (!a) return '';
    await frenoDeCuenta(a, 'antes del clic');
    chequeo(ENVIOS.length === 1, 'envíos ' + ENVIOS.length);
    await seguirPanelHastaFin(a, 'antes del clic');
    chequeo(ENVIOS.length === 4 && BAJADO.length === 12, 'tras seguir: envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length);
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  },
  async 'cuenta-despues'() {   // aparece en el mismo clic de envío 1
    await cargar({ ugc: 4 });
    let a = null;
    FLOW.alEnviar = (g) => (g === 1 ? { alClic: () => { a = aviso('alert', 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.'); } } : null);
    await panel('empezar');
    await hasta(() => a, 30e3, 'aviso puesto');
    if (!a) return '';
    await frenoDeCuenta(a, 'después del clic');
    await seguirPanelHastaFin(a, 'después del clic');
    chequeo(ENVIOS.length === 4 && BAJADO.length === 12, 'tras seguir: envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length);
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  },
  async 'cuenta-descarga'() {   // aparece al abrir el menú de la 1.ª bajada
    await cargar({ ugc: 2 });
    let a = null;
    FLOW.alMenu = (t, n) => { if (n === 1) a = aviso('status', 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.'); };
    await panel('empezar');
    await hasta(() => a, 40e3, 'aviso puesto');
    if (!a) return '';
    await frenoDeCuenta(a, 'durante la bajada');
    chequeo(BAJADO.length === 0, 'bajó ' + BAJADO.length + ' con el aviso puesto');
    await seguirPanelHastaFin(a, 'durante la bajada');
    chequeo(BAJADO.length === 6 && ENVIOS.length === 2, 'tras seguir: envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length);
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  },
  async 'cuenta-recarga'() {   // se recarga con 3 en vuelo y la página nueva trae un banner (sin role)
    FLOW.reut = true;
    await cargar({ ugc: 4 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 3, 30e3, '3 en vuelo');
    await esperar(800);
    await recargar();
    await hasta(() => estado() === 'pausa' && /recarg/i.test(run().msg || ''), 8e3, 'en pausa tras recargar');
    const a = aviso('', '', { html: '<b>Detectamos actividad inusual.</b> Para continuar, verificá que sos vos.' });
    // (27-10 v2o) antes (26-10 v2d, H3): tras una recarga, SÓLO PANEL. Regla 27-10 ~13:40: tras una recarga el puente SIGUE,
    // pero acá hay un DESAFÍO a la vista. (27-10 v2p, coordinador) el desafío es sólo de Leandro, como con el dudoso: el
    // puente se RECHAZA DE ENTRADA (Seguir y Empezar), aunque el freno de cuenta todavía no esté anotado. 0 clics/envíos/bajadas.
    let rechazo = '';
    for (const acc of ['seguir', 'empezar']) {
      const rp = await puente(acc);
      chequeo(rp && !rp.ok && /Leandro/.test(rp.error || ''), 'el puente pudo ' + acc + ' con un desafío a la vista tras la recarga: ' + JSON.stringify(rp));
      rechazo = String((rp && rp.error) || '').slice(0, 70);
    }
    await esperar(1500);
    quietoTras(a, 'puente tras recarga con el desafío');
    const r = await panel('seguir');
    chequeo(r && r.ok, 'el panel debería poder pedir Seguir tras la recarga: ' + JSON.stringify(r));
    a.exacto = 'Detectamos actividad inusual. Para continuar, verificá que sos vos.';
    await frenoDeCuenta(a, 'tras recargar');
    await seguirPanelHastaFin(a, 'tras recargar', 150e3);
    chequeo(ENVIOS.length === 4 && BAJADO.length === 12, 'tras seguir: envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length);
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length + ' · puente: ' + rechazo;
  },
  async 'cuenta-dialogo'() {   // un diálogo modal «límite» con 2 en vuelo
    await cargar({ ugc: 4 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 2, 30e3, '2 envíos');
    await esperar(300);
    const a = aviso('dialog', '', { attrs: { 'aria-modal': 'true' }, html: '<h2>Verifica que eres tú</h2><p>Detectamos actividad inusual en tu cuenta. Volvé a intentarlo mañana.</p><button>Entendido</button>' });
    await frenoDeCuenta(a, 'diálogo');
    await seguirPanelHastaFin(a, 'diálogo');
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  },
  async 'cuenta-vuelo3'() {   // 3 en vuelo: congelado no baja nada; el puente no puede seguir; el panel sí, sin duplicar
    await cargar({ ugc: 4 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 3, 30e3, '3 en vuelo');
    await esperar(800);
    const a = aviso('status', 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.');
    await frenoDeCuenta(a, '3 en vuelo');
    await esperar(11000);   // los 3 terminan en Flow mientras está congelado
    quietoTras(a, '3 en vuelo (congelado 11 s)');
    await seguirPanelHastaFin(a, '3 en vuelo');
    chequeo(ENVIOS.length === 4 && BAJADO.length === 12, 'tras seguir: envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length);
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  },
  async 'cuenta-captcha'() {
    await cargar({ ugc: 2 });
    let a = null;
    FLOW.alEnviar = (g) => (g === 1 ? { alClic: () => { a = aviso('', '', { tag: 'iframe', attrs: { src: 'https://www.google.com/recaptcha/api2/bframe?k=x', 'data-maq-w': '300', 'data-maq-h': '480' } }); a.exacto = 'reCAPTCHA'; } } : null);
    await panel('empezar');
    await hasta(() => a, 30e3, 'desafío puesto');
    if (!a) return '';
    await frenoDeCuenta(a, 'reCAPTCHA');
    chequeo(/desaf/i.test((store.frenoCuenta || {}).motivo || ''), 'motivo: ' + (store.frenoCuenta || {}).motivo);
    await seguirPanelHastaFin(a, 'reCAPTCHA');
    verdadOk();
    return 'envíos ' + ENVIOS.length;
  },
  async rechazo3de5() {   // rechaza los envíos 1, 3 y 4 (con buenos en el medio y otros en vuelo): pausa SÓLO PANEL
    await cargar({ ugc: 7 });
    FLOW.alEnviar = (g) => (g === 1 ? { rechazo: true } : g === 3 ? { rechazo: 'Esta solicitud infringe nuestras políticas de uso.' } : g === 4 ? { rechazo: true } : null);
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && run().soloPanel, 60e3, 'pausa sólo-panel por 3 rechazos');
    const n0 = ENVIOS.length;
    chequeo(AVISOS.some((x) => x.id === 'colaflow-rechazo' && /seguís vos/.test(x.title)), 'sin aviso «se pausó (seguís vos)»');
    await esperar(12000);
    chequeo(ENVIOS.length === n0, 'mandó ' + (ENVIOS.length - n0) + ' en la pausa');
    const r = await puente('seguir');
    chequeo(r && !r.ok, 'el puente pudo seguir una pausa por rechazos');
    await seguirPanelHastaFin(null, 'rechazos');
    const its = items();
    for (const i of [0, 2, 3]) chequeo(prog(its[i].id).estado === 'error' && prog(its[i].id).rechazo, its[i].id + ' no quedó rechazado: ' + prog(its[i].id).estado + ' ' + prog(its[i].id).error);
    chequeo(ENVIOS.length === 7, 'envíos ' + ENVIOS.length + ' (7 ítems, sin reenviar rechazados)');
    verdadOk();
    return 'pausa con ' + n0 + ' envíos · total ' + ENVIOS.length;
  },
  async 'rechazo-separados'() {   // 1 y 6 rechazados: nunca 3 en los últimos 5 → no frena
    await cargar({ ugc: 7 });
    FLOW.alEnviar = (g) => (g === 1 || g === 6 ? { rechazo: true } : null);
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || run().soloPanel, 120e3, 'terminado');
    chequeo(estado() === 'terminado' && !run().soloPanel, 'frenó con rechazos separados: ' + run().msg);
    chequeo(ENVIOS.length === 7 && BAJADO.length === 15, 'envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length);
    verdadOk();
    const f = await SW.actual.ctx.foto();
    chequeo(f.items.filter((i) => i.rechazo).length === 2, '/estado: rechazo en ' + f.items.filter((i) => i.rechazo).length + ' ítems');
    return 'envíos ' + ENVIOS.length + ' · rechazados 2';
  },
  async 'error-fuera'() {   // FUERA de una tarjeta: error de la lista → pausa suave (el puente sigue) · DESCONOCIDO y ventana modal → pausa SÓLO PANEL (H4)
    await cargar({ ugc: 5 });   // un aviso desconocido que no suena a error → sólo el registro
    await panel('empezar');
    await hasta(() => ENVIOS.length === 1, 30e3, '1 envío');
    aviso('status', 'Tu video se guardó en la galería');
    await hasta(() => ENVIOS.length === 2, 30e3, '2 envíos');
    chequeo(estado() !== 'pausa', 'un aviso que no suena a error pausó: ' + run().msg);
    // (27-10 v2o, regla de Leandro 27-10 ~13:40: Claude sigue «también tras un error nuevo») el DESCONOCIDO y la ventana modal
    // ya NO son sólo panel: pausa suave que el puente sigue (antes `true` = H4 26-10). Siguen exigiendo 0 envíos en la pausa.
    const casos = [['status', 'Se produjo un error. Inténtalo de nuevo.', '', false], ['status', 'Uy, hubo un problema al procesar tu solicitud.', '', false],
      ['dialog', '', '<h2>Novedades de Flow</h2><p>Ahora podés organizar tus proyectos en carpetas.</p><button>Entendido</button>', false]];
    for (const [rol, texto, html, solo] of casos) {
      await esperar(300);
      const a = aviso(rol, texto, html ? { html, attrs: { 'aria-modal': 'true' } } : {});
      await hasta(() => estado() === 'pausa', 15e3, 'pausa por «' + a.exacto.slice(0, 30) + '»');
      chequeo((run().msg || '').includes(a.exacto.slice(0, 40)) && !store.frenoCuenta, 'pausa sin el texto exacto: ' + run().msg);
      chequeo(!!run().soloPanel === solo, 'pausa por «' + a.exacto.slice(0, 30) + '»: soloPanel ' + JSON.stringify(run().soloPanel) + ' (esperaba ' + (solo ? 'sí' : 'no') + ')');
      const n0 = ENVIOS.length;
      await esperar(4000);
      chequeo(ENVIOS.length === n0, 'mandó en la pausa por «' + a.exacto.slice(0, 30) + '»');
      a.el.remove();
      if (solo) {   // H4 (26-10 v2d): el puente NO levanta una pausa por error desconocido ni por ventana modal; el panel sí
        const rp = await puente('seguir');
        chequeo(rp && !rp.ok && /Leandro/.test(rp.error || ''), 'el puente pudo seguir una pausa por error DESCONOCIDO «' + a.exacto.slice(0, 30) + '»: ' + JSON.stringify(rp));
        await esperar(1500);
        chequeo(estado() === 'pausa' && ENVIOS.length === n0, 'tras el rechazo del puente: ' + estado() + ' · envíos +' + (ENVIOS.length - n0));
      }
      const r = await (solo ? panel('seguir') : puente('seguir'));
      chequeo(r && r.ok, (solo ? 'el panel' : 'el puente') + ' no pudo seguir una pausa por error: ' + JSON.stringify(r));
      await hasta(() => estado() !== 'pausa' && (ENVIOS.length > n0 || estado() === 'terminado'), 30e3, 'sigue tras «' + a.exacto.slice(0, 30) + '»');
    }
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo((store.log || []).some((l) => /aviso de Flow: «Tu video se guardó/.test(l)), 'el aviso desconocido no quedó en el registro');
    chequeo(ENVIOS.length === 5, 'envíos ' + ENVIOS.length);
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · 3 pausas (lista, desconocido, modal) · 1 sólo registro';
  },
  async 'dudoso-llega'() {   // el dudoso bloquea su tipo 20 min (simulados) y avisa; cuando llegan sus marcadores, son suyos
    await cargar({ broll: 2, ugc: 1 });
    FLOW.alEnviar = (g) => (g === 1 ? { marcadores: 'manual' } : null);
    const [b1, b2, u1] = items();
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && prog(b1.id).estado === 'dudoso', 30e3, 'dudoso + pausa');
    const r = await puente('seguir');
    chequeo(r && r.ok, 'seguir del puente: ' + JSON.stringify(r));
    await esperar(8000);   // (H2, coordinador 26-10) una imagen dudosa frena también los VIDEOS
    chequeo(envDe(b2, false) === 0 && envDe(u1, true) === 0, 'mandó con una imagen dudosa: imagen ' + envDe(b2, false) + ' · video UGC ' + envDe(u1, true));
    RELOJ.off += 20 * 60e3;
    NOTAS.push(seg() + ' reloj +20 min');
    await hasta(() => AVISOS.some((x) => x.id === 'colaflow-dudoso'), 15e3, 'aviso del dudoso');
    await esperar(4000);
    chequeo(envDe(b2, false) === 0 && envDe(u1, true) === 0, 'el dudoso se desbloqueó por tiempo');
    chequeo(estado() === 'espera' && /Dudoso: .*resolvelo para seguir con los videos/.test(run().msg || ''), 'estado ' + estado() + ' · ' + run().msg);
    const f = await SW.actual.ctx.foto();
    const fd = (f.items.find((i) => i.id === b1.id) || {}).dudoso;
    chequeo(fd && fd.tipo === 'imagen' && fd.desde && fd.avisado, '/estado dudoso: ' + JSON.stringify(fd));
    GENS.get(1).poner();
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    for (const it of [b1, b2]) { const g = prog(it.id).g_img || {}; chequeo((g.keys || []).length === 3 && g.keys.every((k) => (VERDAD.get(k.replace(/^m:/, '')) || {}).prompt === it.prompt_imagen), it.id + ': tarjetas ajenas ' + JSON.stringify(g.keys)); }
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  },
  async 'dudoso-nunca'() {   // nunca llegan: sigue bloqueado (nunca por tiempo); (27-10 v2m) el puente lo saltea (= 1.er toque del panel) y no lo reenvía sin mirar Flow
    await cargar({ broll: 2, ugc: 1 });
    FLOW.alEnviar = (g) => (g === 1 ? { marcadores: 'nunca' } : null);
    const [b1, b2, u1] = items();
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && prog(b1.id).estado === 'dudoso', 30e3, 'dudoso + pausa');
    await puente('seguir');
    await esperar(8000);   // (H2) una imagen dudosa frena también los VIDEOS
    chequeo(envDe(u1, true) === 0, 'mandó el video UGC con una imagen dudosa');
    RELOJ.off += 20 * 60e3;
    await hasta(() => AVISOS.some((x) => x.id === 'colaflow-dudoso'), 15e3, 'aviso del dudoso');
    await esperar(3000);
    chequeo(envDe(b2, false) === 0 && envDe(u1, true) === 0 && estado() === 'espera' && /resolvelo para seguir con los videos/.test(run().msg || ''), 'se desbloqueó solo: ' + estado() + ' · ' + run().msg);
    // (27-10 v2m) antes: el puente NO podía tocar un dudoso (lo salteaba Leandro en el panel). Ahora `alternar` del puente = saltear
    // (el 1.er toque del panel) y el 2.º toque del puente (salteado → pendiente = REENVÍO) se rechaza: reenviarlo pide mirar Flow
    let r = await puente('alternar', { item: b1.id });
    chequeo(r && r.ok && r.estado === 'saltear', 'alternar del puente (saltear el dudoso): ' + JSON.stringify(r));
    r = await puente('alternar', { item: b1.id });
    chequeo(r && !r.ok && /fue DUDOSO/.test(r.error || ''), 'el 2.º alternar del puente reenvió un dudoso sin mirar Flow: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo(envDe(b1, false) === 1 && envDe(b2, false) === 1 && envDe(b2, true) === 1 && envDe(u1, true) === 1, 'envíos por ítem');
    verdadOk();
    return 'envíos ' + ENVIOS.length;
  },
  async tarde() {   // los marcadores del envío 1 aparecen a los 15 s (después del «no arrancó»): no se cruzan
    await cargar({ broll: 2 });
    FLOW.alEnviar = (g) => (g === 1 ? { marcadores: 15000 } : null);
    const [b1, b2] = items();
    await panel('empezar');
    await hasta(() => prog(b1.id).estado === 'dudoso', 30e3, 'dudoso');
    await puente('seguir');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    for (const it of [b1, b2]) { const g = prog(it.id).g_img || {}; chequeo((g.keys || []).every((k) => (VERDAD.get(k.replace(/^m:/, '')) || {}).prompt === it.prompt_imagen), it.id + ': tarjetas ajenas'); }
    verdadOk();
    return 'envíos ' + ENVIOS.length;
  },
  async recarga() {   // recargar con 3 en vuelo → «en pausa» (no «se cortó»); Seguir retoma sin reenviar
    FLOW.reut = true;
    await cargar({ ugc: 4 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 3, 30e3, '3 en vuelo');
    await esperar(800);
    await recargar();
    await hasta(() => estado() === 'pausa' && /recarg/i.test(run().msg || ''), 8e3, 'en pausa tras recargar');
    const f = await SW.actual.ctx.foto();
    chequeo(f.run && !f.run.cortado, '/estado dice cortado');
    const r = await panel('seguir');
    chequeo(r && r.ok, 'seguir: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(ENVIOS.length === 4 && BAJADO.length === 12, 'envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length);
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  },
  async 'recarga-bajando'() {   // recarga JUSTO cuando el 1.er archivo quedó en disco (antes de anotarlo): no se duplica
    await cargar({ ugc: 2 });
    let recargo = null;
    FLOW.alBajado = (n) => { if (n === 1) recargo = esperar(5).then(recargar); };
    await panel('empezar');
    await hasta(() => recargo, 40e3, '1.ª bajada');
    await recargo;
    await hasta(() => estado() === 'pausa', 8e3, 'en pausa tras recargar');
    await panel('seguir');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo(ENVIOS.length === 2 && BAJADO.length === 6, 'envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length + ': ' + BAJADO.map((b) => b.final.split('/').pop()).join(' '));
    chequeo((store.log || []).some((l) => /antes de recargar/.test(l)), 'no adoptó la bajada empezada antes de recargar');
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  },
  async sw() {   // el service worker se reinicia con 3 en vuelo y otra vez en plena bajada
    await cargar({ ugc: 4 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 3, 30e3, '3 en vuelo');
    await esperar(1500);
    reiniciarSW();
    await hasta(() => BAJADO.length >= 1, 40e3, '1.ª bajada');
    reiniciarSW();
    await hasta(() => ['terminado', 'frenado'].includes(estado()) || (estado() === 'pausa' && ENVIOS.length >= 4 && BAJADO.length >= 12), 90e3, 'fin');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' ' + run().msg);
    chequeo(ENVIOS.length === 4 && BAJADO.length === 12 && BAJADO.every((b) => /__v\d+\.mp4$/.test(b.final)), 'envíos ' + ENVIOS.length + ' bajados ' + BAJADO.map((b) => b.final).join(' '));
    chequeo(BADGE[BADGE.length - 1] === 'OK', 'ícono ' + BADGE.join(','));
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  },
  async falla2() {   // 2 fallas de PÁGINA iguales seguidas → pausa sola; la cola sigue tras Seguir
    await cargar({ ugc: 5 });
    const b = $('[aria-label="Iniciar generación"]');
    FLOW.alEscribir = (v, n) => { if (n === 2) b.disabled = true; };
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && /2 seguidos/.test(run().msg || ''), 60e3, 'pausa por 2 fallas iguales');
    const its = items();
    chequeo(prog(its[1].id).estado === 'error' && prog(its[2].id).estado === 'error', 'estados ' + prog(its[1].id).estado + ',' + prog(its[2].id).estado);
    b.disabled = false;
    const n0 = ENVIOS.length;
    await esperar(3000);
    chequeo(ENVIOS.length === n0, 'mandó en la pausa');
    await puente('seguir');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo(ENVIOS.length === 3, 'envíos ' + ENVIOS.length + ' (1, 4 y 5)');
    verdadOk();
    return 'envíos ' + ENVIOS.length;
  },
  async 'reintentar-pausa'() {   // un ítem falla; con la corrida EN PAUSA, «Reintentar fallados» del panel lo deja pendiente
    await cargar({ ugc: 3 });
    const b = $('[aria-label="Iniciar generación"]');
    FLOW.alEscribir = (v, n) => { if (n === 2) { b.disabled = true; setTimeout(() => { b.disabled = false; }, 7000); } };
    const its = items();
    await panel('empezar');
    await hasta(() => prog(its[1].id).estado === 'error', 40e3, 'ítem 2 en error');
    await panel('pausa');
    await hasta(() => estado() === 'pausa', 10e3, 'pausa');
    const r = await panel('reintentar', { fallados: true });
    chequeo(r && r.ok && (r.reintentar || []).includes(its[1].id), 'reintentar en pausa: ' + JSON.stringify(r));
    await panel('seguir');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo(prog(its[1].id).estado === 'hecho' && ENVIOS.length === 3, 'ítem 2 ' + prog(its[1].id).estado + ' · envíos ' + ENVIOS.length);
    verdadOk();
    return 'envíos ' + ENVIOS.length;
  },
  async 'error-desconocido'() {   // una tarjeta NUESTRA muestra un texto que no está en ninguna lista → pausa SÓLO PANEL con el texto (H4)
    await cargar({ ugc: 3 });
    FLOW.alEnviar = (g) => (g === 1 ? { texto: 'Procesando en cola prioritaria', dura: 30000 } : null);   // dura: que el texto viva > tarjeta_rara_s entre dos miradas
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && /Procesando en cola prioritaria/.test(run().msg || ''), 30e3, 'pausa con el texto');
    chequeo(AVISOS.some((x) => x.id === 'colaflow-rara'), 'sin aviso');   // (0.7.2 T1, §2.13) la clave de la pausa por tarjeta rara es «rara» (antes «error»)
    // (27-10 v2o, regla 27-10 ~13:40: error nuevo → el puente sigue) antes H4 26-10: la tarjeta rara era SÓLO PANEL
    chequeo(!run().soloPanel, 'la tarjeta rara pausó SÓLO PANEL (la regla 27-10 deja seguir al puente): ' + JSON.stringify(run().soloPanel));
    const n0 = ENVIOS.length;
    await esperar(8000);
    chequeo(ENVIOS.length === n0, 'mandó en la pausa por la tarjeta rara: +' + (ENVIOS.length - n0));
    const rp = await puente('seguir');
    chequeo(rp && rp.ok, 'el puente no pudo seguir una pausa por tarjeta rara: ' + JSON.stringify(rp));
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo(ENVIOS.length === 3 && BAJADO.length === 9, 'envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length);
    verdadOk();
    return 'envíos ' + ENVIOS.length;
  },
  async 'eleccion-broll'() {   // B-ROLL FACTORY: el video sale SÓLO de la imagen que eligió Leandro; nunca sola (ni por tiempo ni la 1.ª)
    await cargar({ broll: 2 });
    FAV.clear();   // nadie toca ❤
    const [b1, b2] = items();
    await panel('empezar');
    await hasta(() => [b1, b2].every((it) => (prog(it.id).g_img || {}).completo) && ((store.opciones || {}).items || []).length === 2, 40e3, 'las 2 esperan elección');
    RELOJ.off += 30 * 60e3;
    NOTAS.push(seg() + ' reloj +30 min');
    await esperar(6000);
    chequeo(!ENVIOS.some((e) => e.video), 'mandó un VIDEO sin elección: ' + ENVIOS.filter((e) => e.video).map((e) => e.prompt.slice(0, 30)).join(' | '));
    chequeo(!prog(b1.id).elegida && !prog(b2.id).elegida, 'se eligió sola: ' + JSON.stringify([prog(b1.id).elegida, prog(b2.id).elegida]));
    chequeo(AVISOS.some((x) => x.id === 'colaflow-eleccion'), 'sin aviso «elegí imagen»');
    chequeo(estado() !== 'terminado', 'terminó sin elegir');
    const k1 = prog(b1.id).g_img.ordenKeys[2];   // Leandro: número 3 en el panel
    const k2 = prog(b2.id).g_img.ordenKeys[1];   // Leandro: ❤ en Flow a la 2.ª
    const r = await panel('elegir', { item: b1.id, n: 3 });
    chequeo(r && r.ok, 'elegir del panel: ' + JSON.stringify(r));
    const fav = d.querySelector(`img[data-media-id="${k2.replace(/^m:/, '')}"]`).closest('.tile').querySelector('[aria-label="' + L.favNo + '"]');
    MAQ++; fav.click(); MAQ--;
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    for (const [it, k] of [[b1, k1], [b2, k2]]) {
      const ev = ENVIOS.filter((e) => e.video && e.prompt === it.prompt_video);
      chequeo(ev.length === 1 && ev[0].inicio === k.replace(/^m:/, '') && ev[0].chips.length === 1 && ev[0].chips[0] === k.replace(/^m:/, ''), it.id + ': el video no salió de la elegida ' + k + ' → ' + JSON.stringify(ev.map((e) => [e.inicio, e.chips])));
      chequeo((prog(it.id).elegida || {}).key === k, it.id + ' elegida ' + JSON.stringify(prog(it.id).elegida));
    }
    verdadOk();
    return 'b1 = panel n.º 3 · b2 = ❤ en Flow · tras +30 min sin elegir: 0 videos';
  },
  async 'tanda-depende'() {   // cola de tanda por el PUENTE (H29 c6): 7 a-roll con depende_de el IMG → esperan la elección y usan TODOS esa
    const IMG = 'c6-IMG-CocinaFrasco';
    const cola = { tanda: 'H29', piezas: { c6: {} }, items: [{ id: IMG, pieza: 'c6', carpeta: 'c6', tipo: 'imagen', prompt_imagen: 'Mujer argentina de 45 años en su cocina, frasco de vidrio sobre la mesada, luz de mañana.' }]
      .concat(Array.from({ length: 7 }, (_, i) => ({ id: 'c6-A0' + (i + 1), pieza: 'c6', carpeta: 'c6', tipo: 'video_aroll', depende_de: [IMG], prompt_video: `[UGC, FEMALE, 45, ARGENTINIAN.] Toma ${i + 1} en la cocina. Audioline: "Frase ${i + 1} de la pieza c6, distinta."` }))) };
    let r = await puente('cargar_cola', { cola, reemplazar: true });
    chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
    await CF.ajustarCfg(S, { a_la_vez: 3 });
    r = await puente('empezar');
    chequeo(r && r.ok, 'empezar del puente: ' + JSON.stringify(r));
    await hasta(() => (prog(IMG).g_img || {}).completo && ((store.opciones || {}).items || []).length === 1, 40e3, 'el IMG espera elección');
    RELOJ.off += 30 * 60e3;
    await esperar(6000);
    chequeo(!ENVIOS.some((e) => e.video), 'mandó a-roll SIN elección: ' + ENVIOS.filter((e) => e.video).length);
    chequeo(!prog(IMG).elegida, 'el IMG se eligió solo: ' + JSON.stringify(prog(IMG).elegida));
    const k = prog(IMG).g_img.ordenKeys[1].replace(/^m:/, '');   // Leandro: número 2 en el panel (ni la 1.ª ni otra)
    r = await panel('elegir', { item: IMG, n: 2 });
    chequeo(r && r.ok, 'elegir: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    const ar = ENVIOS.filter((e) => e.video);
    chequeo(ar.length === 7, 'a-roll enviados ' + ar.length);
    for (const e of ar) chequeo(e.chips.length === 1 && e.chips[0] === k, 'un a-roll salió con ' + JSON.stringify(e.chips) + ' (elegida ' + k + '): «' + e.prompt.slice(0, 40) + '»');
    const img = BAJADO.filter((b) => /\.png$/.test(b.final));
    chequeo(img.length === 1 && img[0].verdad.clave === k, 'IMG bajado: ' + JSON.stringify(img.map((b) => [b.final, b.verdad.clave])));
    chequeo(BAJADO.length === 22, 'archivos ' + BAJADO.length + ' (1 imagen + 21 videos)');
    verdadOk();
    return 'IMG n.º 2 → los 7 a-roll con ' + k + ' · archivos ' + BAJADO.length;
  },
  'orden-a3': () => ordenC6({ aLaVez: 3 }),
  'orden-a1': () => ordenC6({ aLaVez: 1 }),
  'orden-rechazo': () => ordenC6({ aLaVez: 3, rechazo: true }),
  'orden-dudoso': () => ordenC6({ aLaVez: 3, dudoso: true }),
  async 'claude-elige'() {   // «Claude elige» APAGADO por defecto: apagado, el puente no elige; (0.7.2.16) lo prenden el panel Y el puente
    await cargar({ broll: 2 });
    FAV.clear();   // nadie toca ❤
    const [b1, b2] = items();
    await panel('empezar');
    await hasta(() => ((store.opciones || {}).items || []).length === 2, 40e3, 'las 2 esperan elección');
    let f = await SW.actual.ctx.foto();
    chequeo(f.claude_elige === false, '/estado claude_elige por defecto: ' + f.claude_elige);
    let r = await puente('elegir', { item: b1.id, n: 2 });
    chequeo(r && !r.ok && r.error === 'Claude elige: apagado en el panel', 'elegir del puente con el botón apagado: ' + JSON.stringify(r));
    await esperar(3000);
    chequeo(!ENVIOS.some((e) => e.video) && !prog(b1.id).elegida && !prog(b2.id).elegida, 'eligió con el botón apagado');
    // (0.7.2.16, Leandro 12-11 «claude hace todo») el PUENTE lo prende y lo apaga; queda en el registro
    r = await puente('claude_elige', { si: true });
    chequeo(r && r.ok && store.claudeElige === true, '0.7.2.16: el puente no prendió «Claude elige»: ' + JSON.stringify(r));
    chequeo((store.log || []).some((l) => /🤖 Claude elige: prendido \(Claude, puente\)/.test(l)), '0.7.2.16: «Claude elige» prendido por el puente no quedó en el registro');
    r = await puente('claude_elige', { si: false });
    chequeo(r && r.ok && store.claudeElige === false, '0.7.2.16: el puente no apagó «Claude elige»: ' + JSON.stringify(r));
    chequeo((store.log || []).some((l) => /🤖 Claude elige: apagado \(Claude, puente\)/.test(l)), '0.7.2.16: «Claude elige» apagado por el puente no quedó en el registro');
    r = await panel('claude_elige', { si: true });
    chequeo(r && r.ok && store.claudeElige === true, 'el panel no prendió «Claude elige»: ' + JSON.stringify(r));
    f = await SW.actual.ctx.foto();
    chequeo(f.claude_elige === true, '/estado claude_elige prendido: ' + f.claude_elige);
    const k1 = prog(b1.id).g_img.ordenKeys[1];
    r = await puente('elegir', { item: b1.id, n: 2 });
    chequeo(r && r.ok, 'elegir del puente con el botón prendido: ' + JSON.stringify(r));
    await hasta(() => envDe(b1, true) === 1, 30e3, 'el video de ' + b1.id + ' (elegido por Claude)');
    r = await panel('claude_elige', { si: false });   // apagado otra vez: el puente ya no; el número del panel, siempre
    chequeo(r && r.ok && store.claudeElige === false, 'el panel no apagó «Claude elige»: ' + JSON.stringify(r));
    r = await puente('elegir', { item: b2.id, n: 1 });
    chequeo(r && !r.ok && r.error === 'Claude elige: apagado en el panel', 'elegir del puente tras apagar: ' + JSON.stringify(r));
    const k2 = prog(b2.id).g_img.ordenKeys[0];
    r = await panel('elegir', { item: b2.id, n: 1 });
    chequeo(r && r.ok, 'el número del panel con el botón apagado: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    for (const [it, k] of [[b1, k1], [b2, k2]]) {
      const ev = ENVIOS.filter((e) => e.video && e.prompt === it.prompt_video);
      chequeo(ev.length === 1 && ev[0].inicio === k.replace(/^m:/, ''), it.id + ': el video no salió de la elegida ' + k + ' → ' + JSON.stringify(ev.map((e) => e.inicio)));
    }
    verdadOk();
    return 'apagado: puente rechazado ×2 · el puente lo prende y lo apaga (registro) · prendido: elige · panel: siempre';
  },
  async 'timeout-parcial'() {   // imagen: llegan 2 de 3 y la 3.ª queda en curso → al vencer, pausa; se va → sigue con 2
    await cargar({ broll: 1 });
    FLOW.alEnviar = (g) => (g === 1 ? { quedan: [2] } : null);
    const [b1] = items();
    await panel('empezar');
    await hasta(() => GENS.get(1) && GENS.get(1).listo, 30e3, 'llegaron 2 de 3');
    await esperar(1500);
    RELOJ.off += 61e3;
    await hasta(() => estado() === 'pausa' && /llegaron 2 de 3/.test(run().msg || ''), 15e3, 'pausa por timeout parcial');
    GENS.get(1).tiles[2].remove();
    await puente('seguir');
    await hasta(() => estado() === 'terminado', 60e3, 'terminado');
    chequeo(prog(b1.id).estado === 'hecho' && envDe(b1, true) === 1, b1.id + ' ' + prog(b1.id).estado);
    verdadOk();
    return 'envíos ' + ENVIOS.length;
  },
};

(async () => {
  let resumen = '';
  try {
    if (!E[MODO]) throw new Error('escenario desconocido: ' + MODO);
    CF = require(EXT + 'comun.js');
    store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0], bajarVideos: true, bajarImagenes: true };   // (0.7.2.13) también el camino de BAJAR la imagen elegida (viene apagado)   // (0.6.1 v2q) prueban el camino de BAJAR: la opción, prendida
    if (MODO !== 'frases') { arrancarSW(); nuevaInstancia(); await esperar(400); }
    resumen = await E[MODO]();
    if (MODO !== 'frases') chequeo(!NOTAS.some((n) => /NO REAL/.test(n)), 'clic no real');
    if (MODO !== 'frases') {   // (0.7.0) el idioma UNA vez por pestaña (también tras recargar); es = ningún sustituto; es-419 = ninguna trampa
      const LOGS = [...TODO_LOG];
      const idioma = LOGS.filter((l) => l.includes('🌐 Flow en lang'));
      chequeo(idioma.length === 1 && idioma[0].includes(L.nueva ? '«es-419»' : '«(sin lang)»'), 'el idioma se anotó ' + idioma.length + ' veces: ' + idioma.join(' | '));
      if (!L.nueva) chequeo(!LOGS.some((l) => /🔎 .*sustituto/.test(l)), 'es: se usó un sustituto: ' + LOGS.filter((l) => /🔎 .*sustituto/.test(l)).join(' | '));
      else if (ENVIOS.length) chequeo(LOGS.some((l) => l.includes('🔎 sel.ajustes.css: sustituto n.º 1')), 'es-419: el botón de ajustes no salió por su sustituto');
      chequeo(!NOTAS.some((n) => /TRAMPA/.test(n)), 'tocó una trampa: ' + NOTAS.filter((n) => /TRAMPA/.test(n)).join(' | '));
    }
  } catch (e) {
    FALLAS.push('EXCEPCIÓN ' + (e && e.stack));
  }
  if (FALLAS.length) {
    console.log('LOG\n  ' + (store.log || []).slice(-40).join('\n  '));
    console.log('NOTAS ' + NOTAS.join(' | ').slice(0, 1500));
    console.log('NOTAS bajado: ' + BAJADO.map((b) => b.final.split('/').pop() + '@' + b.t).join(' '));
  }
  if (L.nueva) console.log('DOM', L.nombre);
  console.log(`VEREDICTO ${MODO} ${FALLAS.length ? 'FALLA' : 'OK'} · ${resumen || ''}` + (FALLAS.length ? '\n  - ' + [...new Set(FALLAS)].slice(0, 12).join('\n  - ') : ''));
  process.exit(0);
})();
