// Maqueta de Flow (DOM medido 26-10) + chrome.* falso: corre background.js y content.js de punta a punta.
'use strict';
const fs = require('fs');
const vm = require('vm');
const { JSDOM } = require('C:/Users/user/Downloads/EdicionClaude/hyperframes/node_modules/.bun/jsdom@29.1.1/node_modules/jsdom');
const EXT = 'C:/Users/user/Downloads/EdicionClaude/scripts/flow/extension/';
const MODO = process.argv[2] || 'ok';   // ok | costo | error

const SELJ = JSON.parse(fs.readFileSync(EXT + 'selectores.json', 'utf8'));
SELJ.tiempos.poll_s = 1; SELJ.tiempos.pausa_entre_descargas_s = [0, 0]; SELJ.tiempos.pausa_accion_s = [0, 0];

// ---------------- chrome falso
const store = {};
const chLs = [];
const clone = (v) => (v === undefined ? undefined : JSON.parse(JSON.stringify(v)));
const storage = { local: {
  async get(k) { const ks = k == null ? Object.keys(store) : [].concat(k); const o = {}; ks.forEach((x) => { if (x in store) o[x] = clone(store[x]); }); return o; },
  async set(o) { const ch = {}; for (const [k, v] of Object.entries(o)) { ch[k] = { oldValue: store[k], newValue: clone(v) }; store[k] = clone(v); } chLs.forEach((f) => setTimeout(() => f(ch, 'local'), 0)); },
} };
const ev = () => { const ls = []; return { addListener: (f) => ls.push(f), ls }; };
const bgMsg = ev(), ctMsg = ev(), detEv = ev(), detNombre = ev(), dlCambio = ev();
const descargas = [];
let dlId = 0;
const archivos = [];
function bajar(item) {
  item.id = ++dlId; descargas.push(item);
  const fin = (s) => {
    item.filename = 'C:\\Users\\user\\Downloads\\' + ((s && s.filename) || item.filename).replace(/\//g, '\\');
    archivos.push(item.filename);
    setTimeout(() => dlCambio.ls.forEach((f) => f({ id: item.id, state: { current: 'complete' } })), 30);
  };
  if (!detNombre.ls.length) return fin();
  let r = false;
  const sug = (s) => { if (!r) { r = true; fin(s); } };
  const ret = detNombre.ls[0](item, sug);
  if (ret !== true && !r) sug();
  return item.id;
}
let win;
function chromeDe(ctx) {
  return {
    storage: { local: storage.local, onChanged: { addListener: (f) => chLs.push(f) } },
    runtime: {
      id: 'EXTID', lastError: undefined, getManifest: () => ({ version: '0.2.0' }), getURL: (p) => 'ext://' + p,
      onInstalled: ev(), onStartup: ev(), onMessage: ctx === 'bg' ? bgMsg : ctMsg,
      sendMessage(msg, cb) {   // sólo content → bg
        let done = false;
        const resp = (r) => { if (!done) { done = true; setTimeout(() => cb && cb(r), 0); } };
        const ret = bgMsg.ls[0](msg, { tab: { id: 7 } }, resp);
        if (ret !== true && !done) resp(undefined);
      },
    },
    tabs: { async sendMessage(tab, msg) { return new Promise((res) => { const ret = ctMsg.ls[0](msg, {}, res); if (ret !== true) res(undefined); }); } },
    sidePanel: { setPanelBehavior: async () => {} },
    debugger: {
      onDetach: detEv, async attach() {}, async detach() {},
      async sendCommand(t, m, p) {
        const d = win.document; const el = d.elementFromPoint(p.x, p.y) || d.body;
        const mk = (type) => { const e = new win.MouseEvent(type, { bubbles: true, cancelable: true, clientX: p.x, clientY: p.y }); e.__cdp = true; el.dispatchEvent(e); };
        if (p.type === 'mouseMoved') mk('mousemove');
        if (p.type === 'mousePressed') mk('mousedown');
        if (p.type === 'mouseReleased') { mk('mouseup'); mk('click'); }
      },
    },
    downloads: {
      onDeterminingFilename: detNombre, onChanged: dlCambio,
      async search(q) { if (q.id) return descargas.filter((d) => d.id === q.id); const re = new RegExp(q.filenameRegex); return descargas.filter((d) => re.test(d.filename)); },
      async download(o) { return bajar({ url: o.url, filename: o.filename, byExtensionId: 'EXTID', mime: 'application/json' }); },
    },
  };
}

// ---------------- background
const bgCtx = { chrome: chromeDe('bg'), console, setTimeout, clearTimeout, URL,
  fetch: async () => ({ json: async () => clone(SELJ) }) };
vm.createContext(bgCtx);
vm.runInContext(fs.readFileSync(EXT + 'background.js', 'utf8'), bgCtx);

// ---------------- página de Flow
const dom = new JSDOM(`<!doctype html><html><body>
<button aria-label="Activador de ajustes">tune</button>
<div id="aj" hidden>
 <div role="radio" g="m" aria-checked="true">image Imagen</div><div role="radio" g="m" aria-checked="false">videocam Vídeo</div>
 <div role="radio" g="f" aria-checked="false">crop_free Fotogramas</div><div role="radio" g="f" aria-checked="true">chrome_extension Ingredientes</div>
 <div role="radio" g="r" aria-checked="false">crop_16_9 16:9</div><div role="radio" g="r" aria-checked="false">crop_9_16 9:16</div>
 <div role="radio" g="d" aria-checked="false">4 s</div><div role="radio" g="d" aria-checked="true">8 s</div>
 <div role="radio" g="x" aria-checked="false">x1</div><div role="radio" g="x" aria-checked="false">x3</div>
 <button aria-label="Seleccionar familia de modelos">Nano Banana Pro</button>
</div>
<div id="mm" role="menu" hidden></div>
<div id="mt" role="menu" hidden></div>
<div class="ProseMirror" contenteditable="true"></div>
<div id="costo">La generación consumirá 0 puntos</div>
<button aria-label="Añadir ingredientes a ventana para peticiones">add</button>
<button id="inicio">Inicio</button>
<div id="chips"></div>
<button aria-label="Iniciar generación">arrow_forward</button>
<div id="grilla">
 <div class="tile"><img data-media-id="prod1" src="https://flow.google.com/asb/prod1=s512" alt="productoMentra"><button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button></div>
 <div class="tile"><img data-media-id="madre1" src="https://flow.google.com/asb/madre1=s512" alt="c9-IMG-Madre"><button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button></div>
 ${MODO === 'error' ? '<div class="tile"><span>No se pudo generar</span><button aria-label="Más opciones">more</button></div>' : ''}
 <div class="tile"><flow-video-tile><video src="https://flow.google.com/asb/viejo=s512"></video></flow-video-tile><button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button></div>
</div></body></html>`, { pretendToBeVisual: true, runScripts: 'outside-only', url: 'https://flow.google.com/project/25c52755-2314-493b-8349-f910aa55fc9d' });
win = dom.window;
const d = win.document;
const $ = (s) => d.querySelector(s);
const W = win;
// layout falso: cada elemento consultado recibe una celda propia; oculto = rect 0
const pos = new W.WeakMap(); const porCentro = new Map(); let celda = 0;
const oculto = (el) => { for (let e = el; e && e.nodeType === 1; e = e.parentElement) if (e.hasAttribute('hidden') || e.style.display === 'none') return true; return false; };
W.Element.prototype.getBoundingClientRect = function () {
  if (!this.isConnected || oculto(this)) return { left: 0, top: 0, right: 0, bottom: 0, width: 0, height: 0, x: 0, y: 0 };
  if (!pos.has(this)) { const i = celda++; const r = { left: (i % 40) * 25 + 2, top: Math.floor(i / 40) * 25 + 2, width: 20, height: 20 }; pos.set(this, r); porCentro.set((r.left + 10) + ',' + (r.top + 10), new W.WeakRef(this)); }
  const r = pos.get(this); return { ...r, right: r.left + r.width, bottom: r.top + r.height, x: r.left, y: r.top };
};
d.elementFromPoint = (x, y) => { const w = porCentro.get(Math.round(x) + ',' + Math.round(y)); const el = w && w.deref(); return el && el.isConnected && !oculto(el) ? el : null; };
W.Element.prototype.scrollIntoView = function () {};
Object.defineProperty(W.HTMLElement.prototype, 'innerText', { get() { return oculto(this) ? '' : this.textContent; } });
d.execCommand = (cmd, ui, val) => { const a = d.activeElement; if (cmd !== 'insertText' || !a) return true; if ('value' in a) a.value = val; else a.textContent = val; return true; };
// isTrusted: los eventos de CDP falso llegan como reales a los listeners del content script
const add = W.EventTarget.prototype.addEventListener;
W.EventTarget.prototype.addEventListener = function (t, f, o) {
  const g = typeof f === 'function' ? (e) => f(e.__cdp ? new Proxy(e, { get: (x, p) => (p === 'isTrusted' ? true : (typeof x[p] === 'function' ? x[p].bind(x) : x[p])) }) : e) : f;
  return add.call(this, t, g, o);
};

// ---------------- comportamiento de la maqueta
const radioDe = (l) => [...d.querySelectorAll('[role=radio]')].find((r) => r.textContent.trim().endsWith(l));
const marcado = (l) => radioDe(l).getAttribute('aria-checked') === 'true';
let modelo = 'Nano Banana Pro';
const costo = () => { $('#costo').textContent = 'La generación consumirá ' + (modelo === 'Veo 3.1 - Lite' || MODO === 'costo' && modelo.includes('Lower') ? 10 : 0) + ' puntos'; };
const hecho = [];
const nota = (s) => hecho.push(s);
$('[aria-label="Activador de ajustes"]').addEventListener('click', () => { $('#aj').toggleAttribute('hidden'); });
d.querySelectorAll('[role=radio]').forEach((r) => r.addEventListener('click', () => {
  d.querySelectorAll(`[role=radio][g=${r.getAttribute('g')}]`).forEach((o) => o.setAttribute('aria-checked', String(o === r)));
}));
$('[aria-label="Seleccionar familia de modelos"]').addEventListener('click', () => {
  const imagen = marcado('Imagen');
  const ops = imagen ? ['Nano Banana Pro', 'Nano Banana 2 Lite', 'Nano Banana 2.1'] : ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Veo 3.1 - Lite [Lower Priority]'];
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
// lista de recursos: opciones SIN data-media-id (título + marca «favorite»), elegir = clic real, + «Añadir a petición»
function abrirLista(e) {
  if (!e.__cdp) return nota('lista: CLIC NO REAL');
  const recursos = [...d.querySelectorAll('#grilla img[data-media-id]')].map((i) => ({ src: i.src, t: i.alt, fav: !!i.closest('.tile').querySelector('[aria-label="Eliminar favorito"]') }));
  recursos.push({ src: 'https://flow.google.com/asb/otra=s512', t: 'c9-IMG-Otra', fav: false });
  let lb = $('#lb'); if (lb) lb.remove();
  lb = d.createElement('div'); lb.id = 'lb'; lb.setAttribute('role', 'listbox');
  lb.innerHTML = '<input placeholder="Buscar recursos">' + recursos.map((r) => `<div role="option"><img src="${r.src.replace('=s512', '=s128')}"><span>${r.t}</span>${r.fav ? '<i>favorite</i>' : ''}</div>`).join('');
  d.body.appendChild(lb);
  lb.querySelectorAll('[role=option]').forEach((o) => o.addEventListener('click', (ev2) => {
    if (!ev2.__cdp) return nota('opción: CLIC NO REAL');
    const b = d.createElement('button'); b.textContent = 'Añadir a petición'; d.body.appendChild(b);
    b.addEventListener('click', (ev3) => {
      if (!ev3.__cdp) return;
      const src = o.querySelector('img').src; chip(src);
      const fot = marcado('Fotogramas') && marcado('Vídeo');
      if (fot) $('#inicio').innerHTML = `<img src="${src}">Inicio`;
      nota('chip ' + o.textContent.trim() + (fot ? ' (Inicio, lista)' : ' (lista)'));
      b.remove(); lb.remove();
    });
  }));
}
$('#inicio').addEventListener('click', abrirLista);
$('[aria-label="Añadir ingredientes a ventana para peticiones"]').addEventListener('click', abrirLista);
let gen = 0;
function menuTarjeta(tile) {
  const img = tile.querySelector('img[data-media-id]');
  $('#mt').innerHTML = (img ? '<div role="menuitem" id="an">add Añadir a la petición</div>' : '') + '<div role="menuitem" id="de">download Descargar</div>';
  $('#mt').hidden = false;
  if (img) $('#an').addEventListener('click', () => {
    chip(img.src);
    const fot = marcado('Fotogramas') && marcado('Vídeo');
    if (fot) $('#inicio').innerHTML = `<img src="${img.src}">Inicio`;
    nota('chip ' + img.dataset.mediaId + (fot ? ' (Inicio, menú)' : ' (menú)')); $('#mt').hidden = true;
  });
  $('#de').addEventListener('click', () => {
    $('#mt').innerHTML = img ? '<div role="menuitem">1K Tamaño original</div><div role="menuitem">4K 50 puntos</div>' : '<div role="menuitem">270p GIF animado</div><div role="menuitem">720p Tamaño original</div><div role="menuitem">4K 50 puntos</div>';
    $('#mt').querySelectorAll('[role=menuitem]').forEach((q) => q.addEventListener('click', () => {
      $('#mt').hidden = true;
      nota('descarga ' + q.textContent);
      setTimeout(() => bajar({ url: 'blob:https://flow.google.com/abc', mime: img ? 'image/png' : 'video/mp4', filename: img ? 'Woman.png' : 'Woman_20261026.mp4' }), 200);
    }));
  });
}
d.addEventListener('click', (e) => { const b = e.target.closest && e.target.closest('[aria-label="Más opciones"]'); if (b) menuTarjeta(b.closest('.tile')); });
d.addEventListener('click', (e) => { const b = e.target.closest && e.target.closest('[aria-label="Marcar como favorito"]'); if (b) { b.setAttribute('aria-label', 'Eliminar favorito'); b.textContent = 'favorite'; } });
$('[aria-label="Iniciar generación"]').addEventListener('click', (e) => {
  if (!e.__cdp) return nota('CLIC NO REAL ignorado');
  const video = marcado('Vídeo');
  nota('envío ' + (video ? 'video ' + modelo + (marcado('Fotogramas') ? ' Fotogramas' : ' Ingredientes') + (marcado('4 s') ? ' 4s' : ' 8s') : 'imagen ' + modelo) +
    (marcado('9:16') ? ' 9:16' : ' ¿relación?') + (marcado('x3') ? ' x3' : ' ¿x?') + ' chips=' + $('#chips').children.length + ' prompt=' + $('.ProseMirror').textContent.slice(0, 25));
  const g = ++gen;
  const tiles = [0, 1, 2].map(() => { const t = d.createElement('div'); t.className = 'tile'; t.innerHTML = '<span>12 %</span><button aria-label="Más opciones">more</button>'; $('#grilla').prepend(t); return t; });
  setTimeout(() => tiles.forEach((t, i) => {
    t.innerHTML = video
      ? `<flow-video-tile><video src="https://flow.google.com/asb/v${g}${i}=s512"></video></flow-video-tile><button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button>`
      : `<img data-media-id="g${g}${i}" src="https://flow.google.com/asb/g${g}${i}=s512" alt="Woman by window"><button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button>`;
    if (!video && i === 1) setTimeout(() => t.querySelector('[aria-label="Marcar como favorito"]').click(), 1500);   // Leandro pone ❤ a la 2
  }), 1500);
});

// ---------------- content script + corrida
const cola = { tanda: 'H99', piezas: { c9: 'ad9' }, items: [
  { id: 'c9-P01-FRASCO', pieza: 'c9', carpeta: 'ad9', tipo: 'video_broll', prompt_imagen: 'ugc, frasco de gotero Mentra sobre la mesa', prompt_video: 'Static camera. Light shifts.', depende_de: [], derivada_de: null, destino: 'Downloads/H99/ad9/c9-P01-FRASCO.mp4' },
  { id: 'c9-HOOK', pieza: 'c9', carpeta: 'ad9', tipo: 'video_aroll', prompt_imagen: null, prompt_video: '[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Hola."', depende_de: ['c9-IMG-Madre'], derivada_de: null, destino: 'Downloads/H99/ad9/a-roll/c9-HOOK.mp4' },
  { id: 'c9-DOLOR', pieza: 'c9', carpeta: 'ad9', tipo: 'video_aroll', prompt_imagen: null, prompt_video: '[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Chau."', depende_de: ['c9-IMG-Otra'], derivada_de: null, destino: 'Downloads/H99/ad9/a-roll/c9-DOLOR.mp4' },
  { id: 'c9-P25-ENDCARD', pieza: 'c9', carpeta: 'ad9', tipo: 'imagen_fija', destino: 'x' },
] };
store.cola = cola; store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0] };
Object.assign(W, { chrome: chromeDe('ct') });
W.eval(fs.readFileSync(EXT + 'content.js', 'utf8'));
(async () => {
  await new Promise((r) => setTimeout(r, 300));
  const r = await chromeDe('panel').tabs.sendMessage(7, { type: 'cmd', tipo: 'empezar' });
  console.log('empezar →', JSON.stringify(r));
  const t0 = Date.now();
  while (!['terminado', 'frenado'].includes((store.run || {}).estado) && Date.now() - t0 < 150e3) await new Promise((q) => setTimeout(q, 500));
  console.log('RUN', JSON.stringify(store.run));
  console.log('MAQUETA\n  ' + hecho.join('\n  '));
  console.log('ARCHIVOS\n  ' + archivos.join('\n  '));
  console.log('LOG\n  ' + (store.log || []).join('\n  '));
  console.log('PROG', JSON.stringify(Object.fromEntries(Object.entries(store.prog || {}).map(([k, v]) => [k, { estado: v.estado, fase: v.fase, error: v.error, bajados: v.bajados && Object.values(v.bajados) }]))));
  process.exit(0);
})();
