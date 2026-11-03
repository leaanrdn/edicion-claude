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
const EXT = path.resolve(EXTARG) + path.sep;
const T0 = Date.now();
const seg = () => ((Date.now() - T0) / 1000).toFixed(1) + 's';
const esperar = (ms) => new Promise((r) => setTimeout(r, ms));
const clone = (v) => (v === undefined ? undefined : JSON.parse(JSON.stringify(v)));
const SELJ = JSON.parse(fs.readFileSync(EXT + 'selectores.json', 'utf8'));
Object.assign(SELJ.tiempos, { poll_s: 1, pausa_entre_descargas_s: [0, 0], pausa_accion_s: [0, 0], pausa_entre_envios_s: [0, 0], timeout_imagen_s: 60, timeout_video_s: 60, timeout_selector_s: 6 });
SELJ.ext.espera_arranque_s = 10;
const V2J = JSON.parse(fs.readFileSync(EXT + 'selectores-v2.json', 'utf8'));
const V2_REAL = clone(V2J);
Object.assign(V2J, { llegada_estable_ms: 150, llegada_parcial_s: 3, eleccion_aviso_s: 1, tarjeta_rara_s: 3, puente: { url: 'http://127.0.0.1:1', reintento_s: 999, tick_s: 1, empuje_s: 0.3 } });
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
    setTimeout(() => { const C2 = SW.actual; if (C2 && !C2.muerta) C2.dl.forEach((f) => f({ id: item.id, state: { current: 'complete' } })); }, (typeof FLOW !== 'undefined' && FLOW.demoraFin) || 30);
  };
  if (!C || C.muerta || !C.det.length) { fin(); return item.id; }
  let r = false;
  const sug = (s) => { if (!r) { r = true; fin(s); } };
  if (C.det[0](item, sug) !== true && !r) sug();
  return item.id;
}
// (0.6.1 v2q) «bajar videos» viene APAGADO por defecto; las pruebas viejas prueban el camino de BAJAR: la opción se PRENDE
// EXPLÍCITA en el arranque (el 1.er arrancarSW, después del `store.cfg = …` de cada escenarios_*.js). Las de v2q la dejan
// como viene (BAJAR_EN_ARRANQUE = false en escenarios_v2q.js).
let BAJAR_EN_ARRANQUE = true;
let arrancoSW = false;
function arrancarSW() {
  if (!arrancoSW && BAJAR_EN_ARRANQUE) store.cfg = { ...(store.cfg || {}), bajarVideos: true };
  arrancoSW = true;
  const C = nuevoCtx('sw', { setTimeout, setInterval, clearTimeout, clearInterval });
  Object.assign(C, { det: [], dl: [], detach: [], alarm: [], notif: [] });
  const chrome = {
    storage: storageDe(C),
    runtime: { id: EXT_ID, lastError: undefined, getManifest: () => ({ version: MANIF.version }), getURL: (p) => 'ext://' + p, onInstalled: lst([]), onStartup: lst([]), onMessage: lst(C.onMsg),
      // (27-10 v2h) chrome.runtime.reload(): muere ESTE SW, el content script queda huérfano y arranca un SW nuevo (recargarExtension)
      reload: () => { if (C.muerta) return; RECARGAS.ext.push(seg()); setTimeout(recargarExtension, 0); } },
    tabs: { sendMessage: (tab, msg) => (C.muerta ? nunca() : aContenido(msg)), get: async (id) => ({ id, windowId: 1, active: true }), query: async () => [{ id: 7, windowId: 1, active: true, url: 'https://flow.google.com/project/x' }], update: async () => {},
      // (27-10 v2h) F5 de la pestaña = la recarga de siempre del arnés (página redibujada + content script nuevo)
      reload: async (id) => { if (C.muerta) return nunca(); RECARGAS.f5.push({ id, t: seg() }); setTimeout(() => { recargar(); }, 0); } },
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
const dom = new JSDOM(`<!doctype html><html><body>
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
</div></body></html>`, { pretendToBeVisual: true, runScripts: 'outside-only', url: 'https://flow.google.com/project/25c52755-2314-493b-8349-f910aa55fc9d' });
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
// (G4/H12) jsdom no trae DataTransfer ni DragEvent: subirSujeto() los usa para soltar la foto del sujeto (como maqueta_flow_v2.js)
if (!W.DataTransfer) W.DataTransfer = class { constructor() { const files = []; this.files = files; this.items = { add: (f) => files.push(f) }; } };
if (!W.DragEvent) W.DragEvent = class extends W.Event { constructor(t, o = {}) { super(t, o); this.dataTransfer = o.dataTransfer; } };
Object.defineProperty(W.HTMLElement.prototype, 'innerText', { get() { return oculto(this) ? '' : this.textContent; } });
const FLOW = { alEnviar: null, alEscribir: null, alMenu: null, reut: false, perderClic: false };
let nEscrito = 0;
d.execCommand = (cmd, ui, val) => {
  const a = d.activeElement;
  if (cmd !== 'insertText' || !a) return true;
  if ('value' in a) a.value = val; else a.textContent = val;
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
const marcado = (l) => radioDe(l).getAttribute('aria-checked') === 'true';
let modelo = 'Nano Banana Pro';
const costo = () => { $('#costo').textContent = 'La generación consumirá ' + (/Fast/.test(modelo) ? 20 : modelo === 'Veo 3.1 - Lite' ? 10 : 0) + ' puntos'; };
const VERDAD = new Map();
const GENS = new Map();
const FAV = new Set();
let gen = 0;
const claveDeSrc = (s) => (/asb\/([\w-]+)=/.exec(s || '') || [0, ''])[1];
$('[aria-label="Activador de ajustes"]').addEventListener('click', () => { $('#aj').toggleAttribute('hidden'); });
d.querySelectorAll('[role=radio]').forEach((r) => r.addEventListener('click', () => { d.querySelectorAll(`[role=radio][g=${r.getAttribute('g')}]`).forEach((o) => o.setAttribute('aria-checked', String(o === r))); }));
$('[aria-label="Seleccionar familia de modelos"]').addEventListener('click', () => {
  const ops = marcado('Imagen') ? ['Nano Banana Pro', 'Nano Banana 2 Lite', 'Nano Banana 2.1'] : ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Veo 3.1 - Lite [Lower Priority]'];
  $('#mm').innerHTML = ops.map((o) => `<div role="menuitem">${o}</div>`).join('');
  $('#mm').querySelectorAll('[role=menuitem]').forEach((m) => m.addEventListener('click', () => { modelo = m.textContent; $('[aria-label="Seleccionar familia de modelos"]').textContent = modelo; $('#mm').hidden = true; costo(); }));
  $('#mm').hidden = false;
});
d.addEventListener('keydown', (e) => { if (e.key === 'Escape') { $('#mm').hidden = true; $('#mt').hidden = true; } });
function chip(src) {
  const c = d.createElement('flow-image-ingredient-chip');
  // 27-10: como la Flow real (la «×» es un mat-icon «cancel» transparente hasta el hover, no un img[alt=cancel])
  c.innerHTML = `<button class="chip-container" aria-label="Ingrediente"><div class="chip-image-wrapper"><img alt="Imagen del ingrediente" class="chip-image" src="${src}"></div><div class="hover-icon-overlay" style="opacity:0"><mat-icon role="img" class="mat-icon hover-icon google-symbols" aria-hidden="true">cancel</mat-icon></div></button>`;
  c.querySelector('mat-icon.hover-icon').addEventListener('click', (e) => { if (e.__cdp) { c.remove(); $('#inicio').innerHTML = 'Inicio'; } });
  $('#chips').appendChild(c);
}
function abrirLista(e) {
  if (!e.__cdp) return;
  const recursos = [...d.querySelectorAll('#grilla img[data-media-id]')].map((i) => ({ src: i.src, t: i.alt, fav: !!i.closest('.tile').querySelector('[aria-label="Eliminar favorito"]') }));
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
    b.textContent = 'Añadir a petición';
    d.body.appendChild(b);
    b.addEventListener('click', (ev3) => {
      if (!ev3.__cdp) return;
      const src = o.querySelector('img').src;
      chip(src);
      if (marcado('Fotogramas') && marcado('Vídeo')) $('#inicio').innerHTML = `<img src="${src}">Inicio`;
      b.remove();
      lb.remove();
    });
  }));
}
$('#inicio').addEventListener('click', abrirLista);
$('[aria-label="Añadir ingredientes a ventana para peticiones"]').addEventListener('click', abrirLista);
let nMenu = 0;
let nCalidad = 0;
const TECLAS = [];
d.addEventListener('keydown', (e) => { if (!MAQ) TECLAS.push({ t: seg(), key: e.key }); }, true);
function menuTarjeta(tile) {
  const img = tile.querySelector('img[data-media-id]');
  const vid = tile.querySelector('video');
  if (FLOW.alMenu) FLOW.alMenu(tile, ++nMenu);
  $('#mt').innerHTML = (img ? '<div role="menuitem" id="an">add Añadir a la petición</div>' : '') + '<div role="menuitem" id="de">download Descargar</div>';
  $('#mt').hidden = false;
  if (img) $('#an').addEventListener('click', () => { chip(img.src); if (marcado('Fotogramas') && marcado('Vídeo')) $('#inicio').innerHTML = `<img src="${img.src}">Inicio`; $('#mt').hidden = true; });
  $('#de').addEventListener('click', () => {
    $('#mt').innerHTML = img ? '<div role="menuitem">1K Tamaño original</div>' : '<div role="menuitem">720p Tamaño original</div>';
    $('#mt').querySelectorAll('[role=menuitem]').forEach((q) => q.addEventListener('click', () => {
      $('#mt').hidden = true;
      const k = claveDeSrc(img ? img.src : vid && vid.getAttribute('src'));
      if (FLOW.alCalidad) FLOW.alCalidad(++nCalidad); setTimeout(() => bajar({ url: 'blob:https://flow.google.com/abc', mime: img ? 'image/png' : 'video/mp4', filename: img ? 'Woman.png' : 'Woman_20261026.mp4', __verdad: { clave: k, ...(VERDAD.get(k) || {}) } }), FLOW.demoraBajada ? FLOW.demoraBajada(nCalidad) : 120);
    }));
  });
}
d.addEventListener('click', (e) => { const b = e.target.closest && e.target.closest('[aria-label="Más opciones"]'); if (b) menuTarjeta(b.closest('.tile')); });
d.addEventListener('click', (e) => { const b = e.target.closest && e.target.closest('[aria-label="Marcar como favorito"]'); if (b) { b.setAttribute('aria-label', 'Eliminar favorito'); b.textContent = 'favorite'; } });
d.addEventListener('click', (e) => { const b = e.target.closest && e.target.closest('[aria-label="Reutilizar petición"]'); if (b) $('.ProseMirror').textContent = b.closest('.tile').__prompt || ''; });
const botones = () => '<button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button>' + (FLOW.reut ? '<button aria-label="Reutilizar petición">reuse</button>' : '');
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
  if (!pl.rechazo && !G.video && FAV.has(G.prompt)) setTimeout(() => { const b = G.tiles[1].querySelector('[aria-label="Marcar como favorito"]'); if (b) { MAQ++; b.click(); MAQ--; } }, 600);
}
$('[aria-label="Iniciar generación"]').addEventListener('click', (e) => {
  if (!e.__cdp) { NOTAS.push('CLIC NO REAL en enviar'); return; }
  const video = marcado('Vídeo');
  const prompt = $('.ProseMirror').textContent;
  const g = ++gen;
  const info = { g, t: seg(), video, prompt, modelo, x3: marcado('x3'), r916: marcado('9:16'),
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
  $('#inicio').innerHTML = 'Inicio';
  for (const s of ['#aj', '#mm', '#mt']) $(s).hidden = true;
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
