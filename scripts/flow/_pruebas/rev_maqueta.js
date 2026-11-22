// Maqueta de REVISIÓN (revisor, 26-10): misma Flow falsa que _pruebas/maqueta_flow_v2.js, con escenarios que esa
// maqueta no cubre. NO abre Flow ni navegador. Uso: node rev_maqueta.js <escenario> <carpeta extension-v2>
// escenarios: reintentar · clicperdido · tarde · rerender · pausa · pausasec · pausacambio · errorcodigo · doble
'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const vm = require('vm');
const crypto = require('crypto');
const { JSDOM } = require('C:/Users/user/Downloads/EdicionClaude/hyperframes/node_modules/.bun/jsdom@29.1.1/node_modules/jsdom');
const MODO = process.argv[2];
const EXT = path.resolve(process.argv[3]) + path.sep;
const TMP = fs.mkdtempSync(path.join(os.tmpdir(), 'colaflow-rev-'));
const DESCARGAS = path.join(TMP, 'Downloads');
const clone = (v) => (v === undefined ? undefined : JSON.parse(JSON.stringify(v)));
const esperar = (ms) => new Promise((r) => setTimeout(r, ms));
const T0 = Date.now();
const seg = () => ((Date.now() - T0) / 1000).toFixed(1) + 's';
const SELJ = JSON.parse(fs.readFileSync(EXT + 'selectores.json', 'utf8'));
Object.assign(SELJ.tiempos, { poll_s: 1, pausa_entre_descargas_s: [0, 0], pausa_accion_s: [0, 0], pausa_entre_envios_s: [0, 0], timeout_imagen_s: 60, timeout_video_s: 60, timeout_selector_s: 6 });
SELJ.ext.espera_arranque_s = 10;
Object.assign(SELJ.ext, { variantes_video: 3, forzar_hl: false });   // (0.7.1 parte B) las pruebas viejas: video ×3 y sin la recarga ?hl=es (su tabs.update no navega)
const V = require('./variante_flow.js');   // (0.7.1 parte B) SÓLO la cuenta (V.cuenta) y los costos (V.costoDe): la página sigue siendo la es de siempre
const TRAMPAS = [];
const V2J = JSON.parse(fs.readFileSync(EXT + 'selectores-v2.json', 'utf8'));
Object.assign(V2J, { llegada_estable_ms: 150, llegada_parcial_s: 3, eleccion_aviso_s: 1, mano_espera_s: 20, puente: { url: 'http://127.0.0.1:1', reintento_s: 999, tick_s: 1, empuje_s: 0.3 } });
const MANIF = JSON.parse(fs.readFileSync(EXT + 'manifest.json', 'utf8'));
const EXT_ID = crypto.createHash('sha256').update(Buffer.from(MANIF.key, 'base64')).digest('hex').slice(0, 32).replace(/./g, (c) => String.fromCharCode(97 + parseInt(c, 16)));

// ---------------- chrome falso
const store = {};
const chLs = [];
const storage = { local: {
  async get(k) { const ks = k == null ? Object.keys(store) : [].concat(k); const o = {}; ks.forEach((x) => { if (x in store) o[x] = clone(store[x]); }); return o; },
  async set(o) { const ch = {}; for (const [k, v] of Object.entries(o)) { ch[k] = { oldValue: store[k], newValue: clone(v) }; store[k] = clone(v); } chLs.forEach((f) => setTimeout(() => f(ch, 'local'), 0)); },
  async remove(k) { const ch = {}; for (const x of [].concat(k)) { ch[x] = { oldValue: store[x] }; delete store[x]; } chLs.forEach((f) => setTimeout(() => f(ch, 'local'), 0)); },
} };
const ev = () => { const ls = []; return { addListener: (f) => ls.push(f), ls }; };
const bgMsg = ev(), ctMsg = ev(), detEv = ev(), detNombre = ev(), dlCambio = ev(), alarmas = ev(), notifClic = ev();
const descargas = [];
const BAJADO = [];
const AVISOS = [];
let dlId = 0;
function bajar(item) {
  item.id = ++dlId;
  descargas.push(item);
  const fin = (s) => {
    const rel = ((s && s.filename) || item.filename).replace(/\\/g, '/');
    item.filename = 'C:\\Users\\user\\Downloads\\' + rel.replace(/\//g, '\\');
    if (item.url && item.url.startsWith('data:')) {
      const dst = path.join(DESCARGAS, rel);
      fs.mkdirSync(path.dirname(dst), { recursive: true });
      fs.writeFileSync(dst, decodeURIComponent(item.url.slice(item.url.indexOf(',') + 1)));
    } else BAJADO.push({ final: rel, verdad: item.__verdad, t: seg() });
    setTimeout(() => dlCambio.ls.forEach((f) => f({ id: item.id, state: { current: 'complete' } })), 30);
  };
  if (!detNombre.ls.length) { fin(); return item.id; }
  let r = false;
  const sug = (s) => { if (!r) { r = true; fin(s); } };
  const ret = detNombre.ls[0](item, sug);
  if (ret !== true && !r) sug();
  return item.id;
}
function fetchFalso(url) {
  if (String(url).startsWith('ext://')) {
    const f = String(url).slice(6);
    const data = f === 'selectores.json' ? SELJ : f === 'selectores-v2.json' ? V2J : null;
    return Promise.resolve({ ok: !!data, status: data ? 200 : 404, json: async () => clone(data), text: async () => JSON.stringify(data) });
  }
  return Promise.reject(new Error('puente apagado (a propósito)'));
}
let win;
let perderRespuestaClic = MODO === 'clicperdido';
function chromeDe(ctx) {
  const rt = {
    id: EXT_ID, lastError: undefined, getManifest: () => ({ version: MANIF.version }), getURL: (p) => 'ext://' + p,
    onInstalled: ev(), onStartup: ev(), onMessage: ctx === 'bg' ? bgMsg : ctMsg,
    sendMessage(msg, cb) {
      let done = false;
      let perder = false;
      if (ctx === 'ct' && msg && msg.type === 'clic' && perderRespuestaClic) {
        const el = win.document.elementFromPoint(msg.x, msg.y);
        if (el && el.closest && el.closest('[aria-label="Iniciar generación"]')) { perder = true; perderRespuestaClic = false; }
      }
      const resp = (r) => {
        if (done) return;
        done = true;
        setTimeout(() => {
          if (perder) { rt.lastError = { message: 'The message port closed before a response was received.' }; NOTAS.push(seg() + ' respuesta del clic PERDIDA (el clic sí llegó)'); }
          try { cb && cb(perder ? undefined : r); } finally { rt.lastError = undefined; }
        }, 0);
      };
      const ret = bgMsg.ls[0](msg, ctx === 'panel' ? {} : { tab: { id: 7 } }, resp);
      if (ret !== true && !done) resp(undefined);
    },
  };
  return {
    storage: { local: storage.local, onChanged: { addListener: (f) => chLs.push(f) } },
    runtime: rt,
    tabs: {
      async sendMessage(tab, msg) { return new Promise((res) => { const ret = ctMsg.ls[0](msg, {}, res); if (ret !== true) res(undefined); }); },
      async get(id) { return { id, windowId: 1, active: true }; },
      async query() { return [{ id: 7, windowId: 1, active: true, url: 'https://flow.google.com/project/x' }]; },
      async update() {},
    },
    windows: { async update() {} },
    sidePanel: { setPanelBehavior: async () => {} },
    alarms: { get: async () => null, create: () => {}, onAlarm: alarmas },
    notifications: { create: async (id, o) => { AVISOS.push({ id, ...o }); return id; }, clear: async () => true, onClicked: notifClic },
    debugger: {
      onDetach: detEv, async attach() {}, async detach() {},
      async sendCommand(t, m, p) {
        const d = win.document;
        const el = d.elementFromPoint(p.x, p.y) || d.body;
        const mk = (type) => { const e = new win.MouseEvent(type, { bubbles: true, cancelable: true, clientX: p.x, clientY: p.y }); e.__cdp = true; el.dispatchEvent(e); };
        if (p.type === 'mouseMoved') mk('mousemove');
        if (p.type === 'mousePressed') mk('mousedown');
        if (p.type === 'mouseReleased') { mk('mouseup'); mk('click'); }
      },
    },
    downloads: {
      onDeterminingFilename: detNombre, onChanged: dlCambio,
      async search(q) { if (q.id) return descargas.filter((x) => x.id === q.id); const re = new RegExp(q.filenameRegex); return descargas.filter((x) => re.test(x.filename)); },
      async download(o) { return bajar({ url: o.url, filename: o.filename, byExtensionId: EXT_ID, mime: 'application/json' }); },
    },
  };
}
const NOTAS = [];
const bgCtx = { chrome: chromeDe('bg'), console, setTimeout, clearTimeout, setInterval, clearInterval, URL, AbortController, fetch: fetchFalso };
bgCtx.self = bgCtx;
bgCtx.importScripts = (f) => vm.runInContext(fs.readFileSync(EXT + f, 'utf8'), bgCtx);
vm.createContext(bgCtx);
vm.runInContext(fs.readFileSync(EXT + 'background.js', 'utf8'), bgCtx);

// ---------------- la página de Flow (igual que la maqueta del constructor)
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
<div id="composer">
 <div id="chips"></div>
 <button id="inicio">Inicio</button>
 <button aria-label="Añadir ingredientes a ventana para peticiones">add</button>
 <div class="ProseMirror" contenteditable="true"></div>
 <div id="costo">La generación consumirá 0 puntos</div>
 <button aria-label="Iniciar generación">arrow_forward</button>
</div></body></html>`, { pretendToBeVisual: true, runScripts: 'outside-only', url: 'https://flow.google.com/project/25c52755-2314-493b-8349-f910aa55fc9d' });
win = dom.window;
const W = win;
const d = W.document;
const $ = (s) => d.querySelector(s);
const pos = new W.WeakMap();
const porCentro = new Map();
let celda = 0;
const oculto = (el) => { for (let e = el; e && e.nodeType === 1; e = e.parentElement) if (e.hasAttribute('hidden') || e.style.display === 'none') return true; return false; };
W.Element.prototype.getBoundingClientRect = function () {
  if (!this.isConnected || oculto(this)) return { left: 0, top: 0, right: 0, bottom: 0, width: 0, height: 0, x: 0, y: 0 };
  if (!pos.has(this)) { const i = celda++; const r = { left: (i % 40) * 25 + 2, top: Math.floor(i / 40) * 25 + 2, width: 20, height: 20 }; pos.set(this, r); porCentro.set((r.left + 10) + ',' + (r.top + 10), new W.WeakRef(this)); }
  const r = pos.get(this);
  return { ...r, right: r.left + r.width, bottom: r.top + r.height, x: r.left, y: r.top };
};
d.elementFromPoint = (x, y) => { const w = porCentro.get(Math.round(x) + ',' + Math.round(y)); const el = w && w.deref(); return el && el.isConnected && !oculto(el) ? el : null; };
W.Element.prototype.scrollIntoView = function () {};
Object.defineProperty(W.HTMLElement.prototype, 'innerText', { get() { return oculto(this) ? '' : this.textContent; } });
let alEscribirPrompt = null, selTodo = null;
// (0.7.2.16) como el NAVEGADOR: después de selectAll (en un input, también su select()), insertText REEMPLAZA; si no, AGREGA al final
d.execCommand = (cmd, ui, val) => {
  const a = d.activeElement;
  if (cmd === 'selectAll') { selTodo = a; return true; }
  if (cmd !== 'insertText' || !a) return true;
  const inp = 'value' in a;
  const antes = selTodo === a || (inp && a.selectionStart === 0 && a.selectionEnd === a.value.length) ? '' : inp ? a.value : a.textContent;
  selTodo = null;
  if (inp) a.value = antes + val; else a.textContent = antes + val;
  if (a.classList && a.classList.contains('ProseMirror') && val && alEscribirPrompt) alEscribirPrompt(val);
  return true;
};
const add = W.EventTarget.prototype.addEventListener;
W.EventTarget.prototype.addEventListener = function (t, f, o) {
  const g = typeof f === 'function' ? (e) => f(e.__cdp ? new Proxy(e, { get: (x, p) => (p === 'isTrusted' ? true : (typeof x[p] === 'function' ? x[p].bind(x) : x[p])) }) : e) : f;
  return add.call(this, t, g, o);
};
const radioDe = (l) => [...d.querySelectorAll('[role=radio]')].find((r) => r.textContent.trim().endsWith(l));
const marcado = (l) => radioDe(l).getAttribute('aria-checked') === 'true';
let modelo = 'Nano Banana Pro';
// (0.7.1 parte B) el costo de V.costoDe (Fast 20 · Lite 10 · LP e imágenes 0) y la cuenta de la pestaña con saldo de sobra (no rota)
const costo = () => { $('#costo').textContent = 'La generación consumirá ' + V.costoDe(modelo, null, null) + ' puntos'; };
V.cuenta(d, { email: 'leaaroldan@gmail.com',   // (0.7.2.17 A1) la cuenta de fábrica (CF.CUENTAS_DEF)
  nombre: 'Leandro', saldo: 1000, renueva: '20:42', es419: false, avisar: (t) => { TRAMPAS.push(t); NOTAS.push(seg() + ' ' + t); } });
const VERDAD = new Map();
const ENVIOS = [];
const GENS = new Map();
let gen = 0;
const FAV = new Set();
const claveDeSrc = (s) => (/asb\/([\w-]+)=/.exec(s || '') || [0, ''])[1];
$('[aria-label="Activador de ajustes"]').addEventListener('click', () => { $('#aj').toggleAttribute('hidden'); });
d.querySelectorAll('[role=radio]').forEach((r) => r.addEventListener('click', () => {
  d.querySelectorAll(`[role=radio][g=${r.getAttribute('g')}]`).forEach((o) => o.setAttribute('aria-checked', String(o === r)));
}));
$('[aria-label="Seleccionar familia de modelos"]').addEventListener('click', () => {
  const ops = marcado('Imagen') ? ['Nano Banana Pro', 'Nano Banana 2 Lite', 'Nano Banana 2.1'] : ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Veo 3.1 - Lite [Lower Priority]'];
  $('#mm').innerHTML = ops.map((o) => `<div role="menuitem">${o}</div>`).join('');
  $('#mm').querySelectorAll('[role=menuitem]').forEach((m) => m.addEventListener('click', () => { modelo = m.textContent; $('[aria-label="Seleccionar familia de modelos"]').textContent = modelo; $('#mm').hidden = true; costo(); }));
  $('#mm').hidden = false;
});
d.addEventListener('keydown', (e) => { if (e.key === 'Escape') { $('#mm').hidden = true; $('#mt').hidden = true; } });
function chip(src) {
  const c = d.createElement('flow-image-ingredient-chip');
  c.innerHTML = `<img src="${src}"><img alt="cancel">`;
  c.querySelector('[alt=cancel]').addEventListener('click', (e) => { if (e.__cdp) { c.remove(); $('#inicio').innerHTML = 'Inicio'; } });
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
function menuTarjeta(tile) {
  const img = tile.querySelector('img[data-media-id]');
  const vid = tile.querySelector('video');
  $('#mt').innerHTML = (img ? '<div role="menuitem" id="an">add Añadir a la petición</div>' : '') + '<div role="menuitem" id="de">download Descargar</div>';
  $('#mt').hidden = false;
  if (img) $('#an').addEventListener('click', () => {
    chip(img.src);
    if (marcado('Fotogramas') && marcado('Vídeo')) $('#inicio').innerHTML = `<img src="${img.src}">Inicio`;
    $('#mt').hidden = true;
  });
  $('#de').addEventListener('click', () => {
    $('#mt').innerHTML = img ? '<div role="menuitem">1K Tamaño original</div>' : V.calidadesVideo().map((q) => '<div role="menuitem">' + q + '</div>').join('');   // (22-11) el submenú REAL de hoy (con la 1080p)
    $('#mt').querySelectorAll('[role=menuitem]').forEach((q) => q.addEventListener('click', () => {
      $('#mt').hidden = true;
      const k = claveDeSrc(img ? img.src : vid && vid.getAttribute('src'));
      setTimeout(() => bajar({ url: 'blob:https://flow.google.com/abc', mime: img ? 'image/png' : 'video/mp4', filename: img ? 'Woman.png' : 'Woman_20261026.mp4', __verdad: { clave: k, ...(VERDAD.get(k) || {}) } }), 120);
    }));
  });
}
d.addEventListener('click', (e) => { const b = e.target.closest && e.target.closest('[aria-label="Más opciones"]'); if (b) menuTarjeta(b.closest('.tile')); });
d.addEventListener('click', (e) => { const b = e.target.closest && e.target.closest('[aria-label="Marcar como favorito"]'); if (b) { b.setAttribute('aria-label', 'Eliminar favorito'); b.textContent = 'favorite'; } });
const botones = () => '<button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button>';
// comportamiento por escenario: cuándo aparecen los marcadores de cada envío y qué pasa con los de otros
function marcador(g, i) { const t = d.createElement('div'); t.className = 'tile'; t.innerHTML = '<span>12 %</span><button aria-label="Más opciones">more</button>'; t.__g = g; t.__i = i; return t; }
function completar(g) {
  const G = GENS.get(g);
  G.tiles = G.tiles.map((t, i) => {
    const k = (G.video ? 'v' : 'g') + g + '_' + i;
    VERDAD.set(k, { prompt: G.prompt, g, i, video: G.video });
    t.innerHTML = G.video ? `<flow-video-tile><video src="https://flow.google.com/asb/${k}=s512"></video></flow-video-tile>${botones()}` : `<img data-media-id="${k}" src="https://flow.google.com/asb/${k}=s512" alt="Generated image">${botones()}`;
    return t;
  });
  G.listo = true;
  if (!G.video && FAV.has(G.prompt)) setTimeout(() => { const b = G.tiles[1].querySelector('[aria-label="Marcar como favorito"]'); if (b) b.click(); }, 600);
}
let enEspera = null;   // escenario «tarde»: el envío 1 no muestra nada hasta que sale el 2
$('[aria-label="Iniciar generación"]').addEventListener('click', (e) => {
  if (!e.__cdp) return;
  const video = marcado('Vídeo');
  const prompt = $('.ProseMirror').textContent;
  const g = ++gen;
  ENVIOS.push({ g, t: seg(), video, prompt, modelo, x3: marcado('x3'), r916: marcado('9:16'), inicio: claveDeSrc(($('#inicio img') || {}).src), chips: [...d.querySelectorAll('#chips img:not([alt=cancel])')].map((i) => claveDeSrc(i.src)), puntos: +(/(\d+) puntos/.exec($('#costo').textContent) || [0, -1])[1] });
  const tiles = [0, 1, 2].map((i) => marcador(g, i));
  GENS.set(g, { tiles, prompt, video, listo: false });
  const dura = video ? 9000 : 7000;
  const poner = (lista) => lista.forEach((t) => $('#grilla').prepend(t));
  if (MODO === 'tarde' && g === 1) { enEspera = () => poner(tiles); NOTAS.push(seg() + ' envío 1: Flow no muestra marcadores todavía'); setTimeout(() => {}, 0); }
  else if (MODO === 'tarde' && g === 2) {
    setTimeout(() => { if (enEspera) { enEspera(); NOTAS.push(seg() + ' aparecen TARDE los 3 marcadores del envío 1'); setTimeout(() => completar(1), dura); } }, 500);
    setTimeout(() => { poner(tiles); NOTAS.push(seg() + ' aparecen los 3 marcadores del envío 2'); }, 2500);
    setTimeout(() => completar(g), dura + 2500);
    return;
  } else if (MODO === 'rerender' && g === 2) {
    poner(tiles.slice(0, 2));
    NOTAS.push(seg() + ' envío 2: 2 marcadores ya');
    setTimeout(() => {   // Flow redibuja UNA tarjeta en curso del envío 1 (elemento nuevo, mismo contenido)
      const G1 = GENS.get(1);
      if (!G1.listo) { const viejo = G1.tiles[2]; const nuevo = marcador(1, 2); viejo.replaceWith(nuevo); G1.tiles[2] = nuevo; NOTAS.push(seg() + ' Flow REDIBUJA una tarjeta en curso del envío 1'); }
    }, 300);
    setTimeout(() => { poner([tiles[2]]); NOTAS.push(seg() + ' envío 2: 3.er marcador'); }, 2500);
  } else poner(tiles);
  if (!(MODO === 'tarde' && g === 1)) setTimeout(() => completar(g), dura + (MODO === 'rerender' && g === 1 ? 4000 : 0));
});
const BROLL3 = `Nanobanana Pro: Primer plano de una oreja con luz cálida, fondo desenfocado de living.
Veo 3.1: Static camera. Slow push-in on the ear. Warm light flickers.

Nanobanana Pro: Hombre mayor caminando por una plaza al atardecer con palomas.
Veo 3.1: Tracking shot, the man walks toward the camera.

Nanobanana Pro: Taza de té humeante sobre una mesa de madera junto a la ventana.
Veo 3.1: Steam rises slowly from the cup.`;
const BROLL4 = BROLL3 + `

Nanobanana Pro: Perro dormido sobre una alfombra roja en un living soleado.
Veo 3.1: The dog breathes slowly while sleeping.`;
const UGC4 = [1, 2, 3, 4].map((i) => `[UGC, FEMALE, 45, ARGENTINIAN.] Mujer en su cocina, toma ${i}. Audioline: "Frase número ${i} del bloque, distinta de las otras."`).join('\n\n');
const CF = require(EXT + 'comun.js');
const panel = (tipo, extra) => new Promise((res) => bgMsg.ls[0]({ type: 'orden', tipo, ...(extra || {}) }, {}, res));
const estado = () => (store.run || {}).estado;
async function hasta(cond, ms, que) { const t = Date.now(); while (!cond()) { if (Date.now() - t > ms) { NOTAS.push(seg() + ' ⏱ no pasó: ' + que); return false; } await esperar(200); } return true; }
const promptDeKey = (k) => (VERDAD.get(String(k || '').replace(/^m:/, '')) || {}).prompt;

(async () => {
  const out = [];
  const R = (s) => out.push(s);
  try {
    store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0], bajarVideos: true, bajarImagenes: true };   // (0.7.2.13) también el camino de BAJAR la imagen elegida (viene apagado)   // (0.6.1 v2q) prueban el camino de BAJAR: la opción, prendida
    W.chrome = chromeDe('ct');
    W.eval(fs.readFileSync(EXT + 'comun.js', 'utf8'));
    W.eval(fs.readFileSync(EXT + 'content.js', 'utf8'));
    await esperar(400);
    const S = storage.local;
    if (MODO === 'pausa' || MODO === 'errorcodigo') await CF.cargarPegado(S, { tipo: 'ugc', texto: UGC4, imagen: 'sujeto' });
    else await CF.cargarPegado(S, { tipo: 'broll', texto: ['reintentar', 'doble'].includes(MODO) ? BROLL3 : BROLL4 });
    await CF.ajustarCfg(S, { a_la_vez: 3 });
    const items = store.cola.items;
    let r;
    if (MODO === 'doble') {   // Empezar + Seguir + Seguir casi juntos (panel y puente a la vez)
      const rs = await Promise.all([panel('empezar'), panel('seguir'), panel('seguir')]);
      R('3 órdenes juntas → ' + JSON.stringify(rs));
    } else {
      r = await panel('empezar');
      R('empezar → ' + JSON.stringify(r));
    }
    if (MODO === 'doble') {
      await hasta(() => ENVIOS.length >= 3, 30e3, '3 envíos');
      await esperar(3000);
      R('envíos de imagen: ' + ENVIOS.filter((e) => !e.video).length + ' (esperado 3) · prompts distintos: ' + new Set(ENVIOS.map((e) => e.prompt)).size);
    }
    if (MODO === 'reintentar') {
      await hasta(() => ENVIOS.length >= 3, 30e3, '3 envíos de imagen en vuelo');
      R(seg() + ' en vuelo: ' + ENVIOS.length + ' envíos');
      r = await panel('frenar');
      await hasta(() => estado() === 'frenado', 15e3, 'frenado');
      R(seg() + ' frenada con 3 en vuelo · estados: ' + items.map((i) => (store.prog[i.id] || {}).estado).join(','));
      r = await panel('reintentar', { fallados: true });
      R('reintentar fallados → ' + JSON.stringify(r));
      r = await panel('seguir');
      R('seguir → ' + JSON.stringify(r));
      await esperar(9000);
      R(seg() + ' envíos de imagen: ' + ENVIOS.filter((e) => !e.video).length + ' (3 ítems) → ' + (ENVIOS.length > 3 ? 'REENVIÓ ' + (ENVIOS.length - 3) + ' que seguían generando' : 'no reenvió'));
    }
    if (MODO === 'clicperdido') {
      await hasta(() => ['frenado', 'pausa'].includes(estado()) || ENVIOS.length >= 2, 30e3, 'frenado o 2.º envío');
      R(seg() + ' run ' + estado() + ' · ' + ((store.run || {}).msg || '').slice(0, 120));
      R('ítem 1: ' + JSON.stringify(Object.fromEntries(Object.entries(store.prog[items[0].id] || {}).filter(([k]) => /estado|fase|g_img|error/.test(k))).g_img ? 'con g_img' : 'SIN g_img (revertido)') + ' · estado ' + (store.prog[items[0].id] || {}).estado);
      if (estado() === 'frenado') { r = await panel('seguir'); R('seguir → ' + JSON.stringify(r)); }
      await esperar(8000);
      const n1 = ENVIOS.filter((e) => e.prompt === items[0].prompt_imagen).length;
      R(seg() + ' envíos con el prompt del ítem 1: ' + n1 + (n1 > 1 ? ' → REENVÍO DUPLICADO' : ''));
    }
    if (MODO === 'tarde') {
      await hasta(() => ['frenado'].includes(estado()), 30e3, 'frenado por «no arrancó»');
      R(seg() + ' run ' + estado() + ' · ' + ((store.run || {}).msg || '').slice(0, 100));
      r = await panel('seguir');
      R('seguir → ' + JSON.stringify(r));
      await hasta(() => GENS.size >= 2 && GENS.get(2).listo && GENS.get(1).listo, 40e3, 'envíos 1 y 2 terminados');
      await esperar(2500);
      const p2 = store.prog[items[1].id] || {};
      const g = p2.g_img || {};
      R('ítem 2 (' + items[1].id + '): atrib ' + g.atrib + ' · llegada ' + g.llegada + ' · completo ' + g.completo + ' · prompts de SUS tarjetas: ' + (g.keys || []).map(promptDeKey).map((p) => (p === items[1].prompt_imagen ? 'propio' : p === items[0].prompt_imagen ? 'DEL ÍTEM 1' : '?')).join(','));
      R('ítem 1: estado ' + (store.prog[items[0].id] || {}).estado + ' · en resumen: ' + JSON.stringify(store.resumen && Object.fromEntries(Object.entries(store.resumen).filter(([k]) => ['listos', 'errores', 'esperan', 'parados'].includes(k)))));
    }
    if (MODO === 'rerender') {
      await hasta(() => GENS.size >= 2 && GENS.get(1).listo && GENS.get(2).listo, 40e3, 'envíos 1 y 2 terminados');
      await esperar(3000);
      for (const [n, it] of [[1, items[0]], [2, items[1]]]) {
        const g = (store.prog[it.id] || {}).g_img || {};
        R('ítem ' + n + ': atrib ' + g.atrib + ' · prompts de sus tarjetas: ' + (g.keys || []).map(promptDeKey).map((p) => (p === it.prompt_imagen ? 'propio' : 'AJENO')).join(','));
      }
      R('run ' + estado() + ' · ' + ((store.run || {}).msg || '').slice(0, 140));
    }
    if (MODO === 'pausa') {
      await hasta(() => ENVIOS.length >= 3, 30e3, '3 envíos de video en vuelo');
      r = await panel('pausa');
      R(seg() + ' PAUSA con ' + ENVIOS.length + ' en vuelo → ' + JSON.stringify(r));
      await esperar(16000);
      R(seg() + ' en pausa: envíos ' + ENVIOS.length + ' (esperado 3) · bajados ' + BAJADO.length + ' (req. 1: los 9 de lo que ya generaba) · estado ' + estado());
      r = await panel('seguir');
      await hasta(() => ['terminado', 'frenado'].includes(estado()), 40e3, 'fin');
      R(seg() + ' fin: ' + estado() + ' · envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length);
    }
    if (MODO === 'pausasec' || MODO === 'pausacambio') {
      let n = 0;
      alEscribirPrompt = (val) => {   // al escribir el prompt del 2.º envío: Leandro aprieta Pausa
        if (++n !== 2) return;
        NOTAS.push(seg() + ' PAUSA justo después de escribir el prompt 2');
        panel('pausa');
        if (MODO === 'pausacambio') setTimeout(() => {   // y en la pausa usa Flow a mano
          $('.ProseMirror').textContent = 'PROMPT QUE ESCRIBIÓ LEANDRO A MANO';
          radioDe('16:9').click();
          $('[aria-label="Seleccionar familia de modelos"]').click();
          [...d.querySelectorAll('#mm [role=menuitem]')].find((m) => m.textContent === 'Nano Banana 2 Lite').click();
          NOTAS.push(seg() + ' en la pausa Leandro escribió otro prompt y puso 16:9');
        }, 500);
      };
      await hasta(() => estado() === 'pausa', 30e3, 'pausa');
      await esperar(5000);
      R(seg() + ' en pausa: envíos ' + ENVIOS.length + ' (si es 2, mandó el 2.º DESPUÉS de pausar)');
      r = await panel('seguir');
      await esperar(6000);
      const e2 = ENVIOS[1];
      R(seg() + ' tras Seguir, envío 2: ' + (e2 ? JSON.stringify({ prompt: e2.prompt.slice(0, 40), r916: e2.r916, modelo: e2.modelo }) : 'ninguno'));
      if (e2) R(e2.prompt === items[1].prompt_imagen && e2.r916 ? 'envío 2 correcto' : 'ENVÍO 2 EQUIVOCADO (mandó lo que dejó Leandro con el nombre de ' + items[1].id + ')');
    }
    if (MODO === 'errorcodigo') {   // el botón «Iniciar generación» queda deshabilitado 12 s sólo para el 2.º envío
      const b = $('[aria-label="Iniciar generación"]');
      let n = 0;
      alEscribirPrompt = () => { if (++n === 2) { b.disabled = true; NOTAS.push(seg() + ' botón deshabilitado (falla de UN ítem)'); setTimeout(() => { b.disabled = false; }, 12000); } };
      await hasta(() => ['terminado', 'frenado'].includes(estado()) || BAJADO.length >= 9, 60e3, 'fin o 9 bajados');
      await esperar(2000);
      R(seg() + ' run ' + estado() + ' · ' + ((store.run || {}).msg || '').slice(0, 120));
      R('estados: ' + items.map((i) => i.id.slice(0, 7) + '=' + ((store.prog[i.id] || {}).estado || 'pendiente')).join(' · ') + ' · envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length);
    }
  } catch (e) {
    R('EXCEPCIÓN ' + (e && e.stack));
  } finally {
    if (TRAMPAS.length) out.push('FALLA ' + TRAMPAS.join(' | '));   // (0.7.1) tocó algo del panel de la cuenta que NUNCA se toca
    console.log('=== ' + MODO + ' · ' + EXT);
    console.log(out.join('\n'));
    console.log('NOTAS: ' + NOTAS.join(' | '));
    console.log('LOG: ' + (store.log || []).slice(-25).join(' | '));
    try { fs.rmSync(TMP, { recursive: true, force: true }); } catch (e) { /* windows */ }
    process.exit(0);
  }
})();
