// Cola Flow — service worker. SÓLO servicios para content.js (la cola corre en la pestaña):
//   · clic real (isTrusted) por chrome.debugger + Input.dispatchMouseEvent
//   · nombre de cada descarga de Flow (<T>/<carpeta>/_variantes/<id>__vK.ext) con onDeterminingFilename
//   · guardar el manifiesto JSON de cada ítem · leer selectores.json
// El service worker de MV3 se duerme: TODO lo que tiene que sobrevivir (nombres pendientes, resultado de cada
// descarga) vive en chrome.storage.local, y los listeners se registran arriba de todo (así lo despiertan).
'use strict';

const S = chrome.storage.local;
const DE_FLOW = /^(blob:)?https:\/\/(flow\.google\.com|flow-content\.google)\//;
const VIDA_NOMBRE_MS = 5 * 60e3;   // un nombre pendiente que nadie usó en 5 min no se aplica a nada

function panelAlClic() {
  chrome.sidePanel.setPanelBehavior({ openPanelOnActionClick: true }).catch(() => {});
}
chrome.runtime.onInstalled.addListener(panelAlClic);
chrome.runtime.onStartup.addListener(panelAlClic);
panelAlClic();

// ---------------------------------------------------------------- serie (una cosa a la vez sobre storage)
let cerrojo = Promise.resolve();
function enSerie(fn) {
  const p = cerrojo.then(() => fn());
  cerrojo = p.catch(() => {});
  return p;
}

// ---------------------------------------------------------------- clic real (CDP)
const adjuntas = new Set();
chrome.debugger.onDetach.addListener((src, motivo) => {
  adjuntas.delete(src.tabId);
  if (src.tabId && motivo === 'canceled_by_user') {
    chrome.tabs.sendMessage(src.tabId, { type: 'depuracion_cancelada' }).catch(() => {});
  }
});

async function adjuntar(tabId) {
  if (adjuntas.has(tabId)) return;
  try {
    await chrome.debugger.attach({ tabId }, '1.3');
  } catch (e) {
    // tras dormirse el service worker la sesión puede seguir viva: «already attached» es nuestra
    if (!/already attached/i.test(String((e && e.message) || e))) throw e;
  }
  adjuntas.add(tabId);
}

async function raton(tabId, type, x, y) {
  const p = { type, x, y, pointerType: 'mouse' };
  if (type === 'mouseMoved') Object.assign(p, { button: 'none', buttons: 0 });
  else Object.assign(p, { button: 'left', buttons: type === 'mousePressed' ? 1 : 0, clickCount: 1 });
  await adjuntar(tabId);
  try {
    await chrome.debugger.sendCommand({ tabId }, 'Input.dispatchMouseEvent', p);
  } catch (e) {
    const m = String((e && e.message) || e);
    if (!/not attached|detached/i.test(m)) throw e;
    adjuntas.delete(tabId);
    await adjuntar(tabId);
    try {
      await chrome.debugger.sendCommand({ tabId }, 'Input.dispatchMouseEvent', p);
    } catch (e2) {
      throw new Error('otra herramienta está depurando la pestaña (¿DevTools o Claude in Chrome?): cerrala');
    }
  }
}

async function soltar(tabId) {
  adjuntas.delete(tabId);
  try { await chrome.debugger.detach({ tabId }); } catch (e) { /* ya estaba suelta */ }
}

// ---------------------------------------------------------------- nombres de descarga
// storage.local:
//   nombres: [{name, tipo: 'video'|'imagen', t, dlId|null, final}]   (el content encola ANTES de tocar «720p»)
//   bajadas: {name: {estado: 'en curso'|'listo', ok, archivo, error, t}}  (el content lo mira hasta 'listo')
const EXT_IMG = { 'image/png': '.png', 'image/jpeg': '.jpg', 'image/webp': '.webp' };

function extImagen(item) {
  const m = /\.(png|jpe?g|webp)$/i.exec(item.filename || '');
  if (m) return '.' + m[1].toLowerCase().replace('jpeg', 'jpg');
  return EXT_IMG[item.mime] || '.png';
}

function encolar(name, tipo) {
  return enSerie(async () => {
    const { nombres = [], bajadas = {} } = await S.get(['nombres', 'bajadas']);
    const ahora = Date.now();
    const vivos = nombres.filter((n) => ahora - n.t < VIDA_NOMBRE_MS && n.name !== name);
    vivos.push({ name, tipo, t: ahora, dlId: null, final: null });
    delete bajadas[name];
    await S.set({ nombres: vivos, bajadas });
  });
}

function olvidar(name) {
  return enSerie(async () => {
    const { nombres = [], bajadas = {} } = await S.get(['nombres', 'bajadas']);
    delete bajadas[name];
    await S.set({ nombres: nombres.filter((n) => n.name !== name), bajadas });
  });
}

chrome.downloads.onDeterminingFilename.addListener((item, suggest) => {
  if (item.byExtensionId === chrome.runtime.id) { suggest(); return; }   // nuestro manifiesto: ya trae nombre
  const origen = [item.url, item.finalUrl, item.referrer].filter(Boolean);
  if (!origen.some((u) => DE_FLOW.test(u))) { suggest(); return; }        // no es de Flow: no lo tocamos
  enSerie(async () => {
    const { nombres = [], bajadas = {} } = await S.get(['nombres', 'bajadas']);
    const ahora = Date.now();
    const esVideo = /^video\//.test(item.mime || '') || /\.(mp4|webm|mov)$/i.test(item.filename || '');
    const esImagen = /^image\//.test(item.mime || '') || /\.(png|jpe?g|webp)$/i.test(item.filename || '');
    const e = nombres.find((n) => n.dlId === null && ahora - n.t < VIDA_NOMBRE_MS &&
      (n.tipo === 'video' ? !esImagen : !esVideo));
    if (!e) return null;                                                  // una descarga de Flow que hizo Leandro
    e.dlId = item.id;
    e.final = e.tipo === 'imagen' ? e.name.replace(/\.[^./]+$/, '') + extImagen(item) : e.name;
    bajadas[e.name] = { estado: 'en curso', t: ahora };
    await S.set({ nombres, bajadas });
    return e.final;
  }).then(
    (final) => (final ? suggest({ filename: final, conflictAction: 'uniquify' }) : suggest()),  // uniquify: nunca pisa
    () => suggest(),
  );
  return true;   // suggest asíncrono
});

chrome.downloads.onChanged.addListener((d) => {
  if (!d.state || !['complete', 'interrupted'].includes(d.state.current)) return;
  enSerie(async () => {
    const { nombres = [], bajadas = {} } = await S.get(['nombres', 'bajadas']);
    const e = nombres.find((n) => n.dlId === d.id);
    if (!e) return;
    if (d.state.current === 'complete') {
      const [it] = await chrome.downloads.search({ id: d.id });
      const base = it && it.filename ? it.filename.split(/[\\/]/).pop() : e.final.split('/').pop();
      const dir = e.final.includes('/') ? e.final.slice(0, e.final.lastIndexOf('/') + 1) : '';
      bajadas[e.name] = { estado: 'listo', ok: true, archivo: dir + base, t: Date.now() };   // relativo a Descargas
    } else {
      bajadas[e.name] = { estado: 'listo', ok: false, error: (d.error && d.error.current) || 'interrumpida', t: Date.now() };
    }
    await S.set({ nombres: nombres.filter((n) => n !== e), bajadas });
  });
});

// mayor K ya bajado para un id (historial de descargas de Chrome, aunque el archivo se haya movido)
async function mayorK(id) {
  const esc = id.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const items = await chrome.downloads.search({ filenameRegex: esc + '__v\\d+', limit: 0 });
  const rx = new RegExp('(^|[\\\\/])' + esc + '__v(\\d+)( \\(\\d+\\))?\\.[A-Za-z0-9]+$');
  let k = 0;
  for (const it of items) {
    const m = rx.exec(it.filename || '');
    if (m) k = Math.max(k, parseInt(m[2], 10));
  }
  return k;
}

// ---------------------------------------------------------------- mensajes del content script
async function manejar(msg, sender) {
  const tabId = sender.tab && sender.tab.id;
  switch (msg.type) {
    case 'quien':
      return { ok: true, tabId };
    case 'adjuntar':
      await adjuntar(tabId);
      return { ok: true };
    case 'mover':
      await raton(tabId, 'mouseMoved', msg.x, msg.y);
      return { ok: true };
    case 'clic':
      await raton(tabId, 'mouseMoved', msg.x, msg.y);
      await raton(tabId, 'mousePressed', msg.x, msg.y);
      await raton(tabId, 'mouseReleased', msg.x, msg.y);
      return { ok: true };
    case 'soltar':
      await soltar(tabId);
      return { ok: true };
    case 'nombre':
      await encolar(msg.name, msg.tipo === 'imagen' ? 'imagen' : 'video');
      return { ok: true };
    case 'olvidar':
      await olvidar(msg.name);
      return { ok: true };
    case 'mayorK':
      return { ok: true, k: await mayorK(msg.id) };
    case 'json': {
      const url = 'data:application/json;charset=utf-8,' + encodeURIComponent(JSON.stringify(msg.data, null, 1));
      const id = await chrome.downloads.download({ url, filename: msg.path, conflictAction: 'overwrite', saveAs: false });
      return { ok: true, id };
    }
    case 'selectores': {
      const r = await fetch(chrome.runtime.getURL('selectores.json'));
      return { ok: true, data: await r.json() };
    }
    default:
      return { ok: false, error: 'mensaje desconocido: ' + msg.type };
  }
}

chrome.runtime.onMessage.addListener((msg, sender, responder) => {
  if (!msg || !sender.tab) return false;   // el panel no le habla al service worker
  manejar(msg, sender).then(responder, (e) => responder({ ok: false, error: String((e && e.message) || e) }));
  return true;
});
