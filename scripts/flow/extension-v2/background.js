// Cola Flow v2 — service worker. La cola corre en content.js (dentro de la pestaña de Flow); acá sólo:
//   · clic real (isTrusted) por chrome.debugger + Input.dispatchMouseEvent        (igual que la v1)
//   · nombre de cada descarga de Flow (onDeterminingFilename) y manifiestos JSON   (igual que la v1)
//   · PUENTE local (scripts/flow/puente_flow.py, 127.0.0.1:8790): la extensión CONSULTA, el puente nunca llama.
//   · avisos de Chrome (necesita la mano, frenó, esperan elección, terminó)
// El service worker de MV3 se DUERME a los ~30 s sin eventos. Lo despiertan: (1) el content script de la pestaña
// de Flow, que le manda un «tick» cada 3 s; (2) el panel abierto (otro tick); (3) chrome.alarms cada 30 s (cuando
// no hay ni pestaña ni panel); (4) los cambios de chrome.storage. Todo lo que tiene que sobrevivir vive en
// chrome.storage.local y los listeners se registran arriba de todo (así lo despiertan).
'use strict';
importScripts('comun.js');
importScripts('control.js');   // (0.6.0 v2l) mirar · captura · pestañas · huellas: self.ColaFlowControl
const CF = self.ColaFlow;
const S = chrome.storage.local;
const DE_FLOW = /^(blob:)?https:\/\/(flow\.google\.com|flow-content\.google)\//;
const VIDA_NOMBRE_MS = 5 * 60e3;   // un nombre pendiente que nadie usó en 5 min no se aplica a nada
const ICONO = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAYAAACqaXHeAAAA20lEQVR42u3bwRHDIAwFUdfBIVWnqHSVVJAMxBgj6WmGu3fRxejrOJRaVq21d88pB5xKyCzocDKuBt9WxMhHv56PrhNGxCzgs0LSgm8p4g7wERG3wK8C7xVRAn6phF3hl0jYHf5yCRHgf0koAz9dQkT4qRKiwn+TUOb2p3RBdPhTXZDh9k91QRb4v7ugtIBs8MMSCCCgsICs8N0SCCCAAAIIIIAAAsoK8C9AAAEEeBMkwLO4wYjRmOGo8biAhIiMkJSYnKCkqKywtLi8hQkrM5amrM1ZnLQ6q3LXB0HuHcV2vWJvAAAAAElFTkSuQmCC';

function panelAlClic() {
  chrome.sidePanel.setPanelBehavior({ openPanelOnActionClick: true }).catch(() => {});
}
function alarma() {
  chrome.alarms.get('puente').then((a) => { if (!a) chrome.alarms.create('puente', { periodInMinutes: 0.5 }); }).catch(() => {});
}
chrome.runtime.onInstalled.addListener(() => { panelAlClic(); alarma(); });
// (0.7.2.24) los id de ventana no sobreviven a un reinicio de Brave: las ventanasPropias anotadas se olvidan (una vieja podría
// coincidir con una ventana de Leandro)
chrome.runtime.onStartup.addListener(() => { panelAlClic(); alarma(); S.remove('ventanasPropias').catch(() => {}); });
panelAlClic();
alarma();

// ---------------------------------------------------------------- serie (una cosa a la vez sobre storage)
let cerrojo = Promise.resolve();
function enSerie(fn) {
  const p = cerrojo.then(() => fn());
  cerrojo = p.catch(() => {});
  return p;
}

// ---------------------------------------------------------------- clic real (CDP) — igual que la v1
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
    if (!/already attached/i.test(String((e && e.message) || e))) throw e;   // tras dormirse, la sesión sigue: es nuestra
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
      throw new Error('otra herramienta está depurando la pestaña (¿DevTools, Claude in Chrome o la v1 prendida?): cerrala');
    }
  }
}
// (0.7.2 T7) Enter REAL (CDP) para el nombre del proyecto recién creado: el content script ya puso el foco en esa caja.
// (0.7.2.18) + ←/→ SÓLO para la barra «Longitud» de Omni 1.2 Flash (la pizarra, 10 s), y Enter también cierra «Cambiar nombre».
// Nada de texto: la lista es cerrada (TECLAS) y el tipeo del prompt sigue siendo el de siempre.
const TECLAS = {
  Enter: { key: 'Enter', code: 'Enter', windowsVirtualKeyCode: 13, nativeVirtualKeyCode: 13, texto: '\r' },
  ArrowLeft: { key: 'ArrowLeft', code: 'ArrowLeft', windowsVirtualKeyCode: 37, nativeVirtualKeyCode: 37 },
  ArrowRight: { key: 'ArrowRight', code: 'ArrowRight', windowsVirtualKeyCode: 39, nativeVirtualKeyCode: 39 },
};
async function tecla(tabId, nombre = 'Enter') {
  const { texto, ...base } = TECLAS[nombre];
  await adjuntar(tabId);
  const baja = texto ? { type: 'keyDown', ...base, text: texto, unmodifiedText: texto } : { type: 'rawKeyDown', ...base };
  for (const p of [baja, { type: 'keyUp', ...base }]) {
    try {
      await chrome.debugger.sendCommand({ tabId }, 'Input.dispatchKeyEvent', p);
    } catch (e) {
      const m = String((e && e.message) || e);
      if (!/not attached|detached/i.test(m)) throw e;
      adjuntas.delete(tabId);
      await adjuntar(tabId);
      try {
        await chrome.debugger.sendCommand({ tabId }, 'Input.dispatchKeyEvent', p);
      } catch (e2) {
        throw new Error('otra herramienta está depurando la pestaña (¿DevTools, Claude in Chrome o la v1 prendida?): cerrala');
      }
    }
  }
}
async function soltar(tabId) {
  adjuntas.delete(tabId);
  try { await chrome.debugger.detach({ tabId }); } catch (e) { /* ya estaba suelta */ }
}

// ---------------------------------------------------------------- nombres de descarga — igual que la v1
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
// (0.7.2 hotfix H2, prueba real 05-11) los JSON de la extensión (el manifiesto de cada ítem, `_corrida-…`, `_cola-flow-…`)
// llegaban a Descargas como «descarga (N).json» y no a `<T>/_flow/extension/`: con un onDeterminingFilename registrado, un
// suggest() SIN nombre deja el nombre por defecto de Chrome/Brave y se pierde el `filename` de downloads.download(). Ahora el
// handler 'json' anota url → ruta ANTES de bajar y el listener se la vuelve a sugerir (overwrite, como se pidió)
const PEDIDOS = [];   // [{url, ruta, t}] en el orden en que se pidieron (dos JSON iguales a rutas distintas: uno cada uno)
function pedirJson(url, ruta) {
  const ahora = Date.now();
  for (let i = PEDIDOS.length - 1; i >= 0; i--) if (ahora - PEDIDOS[i].t > VIDA_NOMBRE_MS) PEDIDOS.splice(i, 1);
  const p = { url, ruta, t: ahora };
  PEDIDOS.push(p);
  return p;
}
function rutaPedida(item) {   // la ruta que pidió la extensión para esta descarga (por su url; si no, la más vieja sin usar)
  let i = PEDIDOS.findIndex((p) => p.url === item.url || p.url === item.finalUrl);
  if (i < 0) i = PEDIDOS.findIndex((p) => Date.now() - p.t < 60e3);
  return i < 0 ? null : PEDIDOS.splice(i, 1)[0].ruta;
}
chrome.downloads.onDeterminingFilename.addListener((item, suggest) => {
  if (item.byExtensionId === chrome.runtime.id) {   // nuestro JSON: la ruta que pidió el handler 'json' (hotfix H2)
    const ruta = rutaPedida(item);
    if (ruta) suggest({ filename: ruta, conflictAction: 'overwrite' }); else suggest();
    return;
  }
  const origen = [item.url, item.finalUrl, item.referrer].filter(Boolean);
  if (!origen.some((u) => DE_FLOW.test(u))) { suggest(); return; }        // no es de Flow: no lo tocamos
  enSerie(async () => {
    const { nombres = [], bajadas = {} } = await S.get(['nombres', 'bajadas']);
    const ahora = Date.now();
    const esVideo = /^video\//.test(item.mime || '') || /\.(mp4|webm|mov)$/i.test(item.filename || '');
    const esImagen = /^image\//.test(item.mime || '') || /\.(png|jpe?g|webp)$/i.test(item.filename || '');
    const e = nombres.find((n) => n.dlId === null && ahora - n.t < VIDA_NOMBRE_MS && (n.tipo === 'video' ? !esImagen : !esVideo));
    if (!e) return null;                                                  // una descarga de Flow que hizo Leandro
    e.dlId = item.id;
    e.final = e.tipo === 'imagen' ? e.name.replace(/\.[^./]+$/, '') + extImagen(item) : e.name;
    bajadas[e.name] = { estado: 'en curso', t: ahora };
    await S.set({ nombres, bajadas });
    return e.final;
  }).then(
    (final) => (final ? suggest({ filename: final, conflictAction: 'uniquify' }) : suggest()),   // uniquify: nunca pisa
    () => suggest(),
  );
  return true;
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
      // (0.7.2.38, CHIARA 23-11) si Chrome la dejó en OTRA carpeta (rechazó la ruta pedida y cayó al default), se anota DÓNDE
      // quedó de verdad + fuera/pedida: content.js lo avisa en el log (antes se anotaba «pedida + nombre real», una ruta que no existe)
      const f = CF.bajadaFuera(e.final, it && it.filename);
      bajadas[e.name] = f.fuera
        ? { estado: 'listo', ok: true, archivo: f.archivo || base, fuera: true, pedida: e.final, t: Date.now() }
        : { estado: 'listo', ok: true, archivo: dir + base, t: Date.now() };   // relativo a Descargas
    } else {
      bajadas[e.name] = { estado: 'listo', ok: false, error: (d.error && d.error.current) || 'interrumpida', t: Date.now() };
    }
    await S.set({ nombres: nombres.filter((n) => n !== e), bajadas });
  });
});
async function mayorK(ruta) {   // mayor K ya bajado para un prefijo (historial de Chrome, aunque el archivo se haya movido)
  // por la RUTA completa (<carpeta>/<id>__vK): dos listas de días distintos con el mismo 1.er bloque no se cruzan
  const id = String(ruta).split('/').pop();
  const quita = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const esc = quita(id);
  const dir = String(ruta).split('/').slice(0, -1).filter(Boolean).map(quita).join('[\\\\/]');
  const items = await chrome.downloads.search({ filenameRegex: esc + '__v\\d+', limit: 0 });
  const rx = new RegExp('(^|[\\\\/])' + (dir ? dir + '[\\\\/]' : '') + esc + '__v(\\d+)( \\(\\d+\\))?\\.[A-Za-z0-9]+$');
  let k = 0;
  for (const it of items) {
    const m = rx.exec(it.filename || '');
    if (m) k = Math.max(k, parseInt(m[2], 10));
  }
  return k;
}
async function selectores() {
  const a = await (await fetch(chrome.runtime.getURL('selectores.json'))).json();
  a.v2 = await (await fetch(chrome.runtime.getURL('selectores-v2.json'))).json();
  return a;
}

// ---------------------------------------------------------------- avisos de Chrome
async function avisar(m) {
  const id = 'colaflow-' + (m.clave || 'aviso');
  // (0.7.2 T3) suave: reemplaza al aviso anterior con la misma clave (p. ej. «se destrabó» pisa al del bloqueo) y no espera un clic
  if (m.suave) await chrome.notifications.clear(id).catch(() => {});
  return chrome.notifications.create(id, {
    type: 'basic', iconUrl: ICONO, title: m.titulo || 'Cola Flow', message: String(m.texto || '').slice(0, 300),
    priority: 2, requireInteraction: !m.suave && m.clave !== 'terminado' && !/^(pct|cupos)-/.test(m.clave || ''),   // (0.7.2 T1) el % quieto y los cupos no esperan un clic
  }).catch(() => {});
}
chrome.notifications.onClicked.addListener(async (nid) => {
  const { run } = await S.get('run');
  const t = run && run.tabId ? await chrome.tabs.get(run.tabId).catch(() => null) : null;
  if (t) { chrome.tabs.update(t.id, { active: true }).catch(() => {}); chrome.windows.update(t.windowId, { focused: true }).catch(() => {}); }
  chrome.notifications.clear(nid).catch(() => {});
});

// ---------------------------------------------------------------- mensajes del content script
async function manejar(msg, sender) {
  const tabId = sender.tab && sender.tab.id;
  switch (msg.type) {
    case 'quien': return { ok: true, tabId };
    case 'adjuntar': await adjuntar(tabId); return { ok: true };
    case 'mover': await raton(tabId, 'mouseMoved', msg.x, msg.y); return { ok: true };
    case 'clic':
      await raton(tabId, 'mouseMoved', msg.x, msg.y);
      {   // (lente cuenta) el SW pudo tardar (arranque en frío, depurador que se re-adjunta): el content mira la página DE NUEVO antes de apretar
        const c = await Promise.race([chrome.tabs.sendMessage(tabId, { type: 'cuenta_ya' }).catch(() => null), new Promise((ok) => setTimeout(() => ok(null), 2000))]);
        if (c && c.freno) return { ok: false, freno: true, error: 'freno de cuenta' };
      }
      await raton(tabId, 'mousePressed', msg.x, msg.y);
      await raton(tabId, 'mouseReleased', msg.x, msg.y);
      return { ok: true };
    case 'soltar': await soltar(tabId); return { ok: true };
    case 'tecla': {   // (0.7.2 T7) Enter (+ ←/→ desde 0.7.2.18, sólo «Longitud»); como el clic, la página se mira de nuevo antes de apretar
      if (!Object.prototype.hasOwnProperty.call(TECLAS, msg.tecla)) return { ok: false, error: 'tecla no permitida: ' + String(msg.tecla).slice(0, 20) };
      const c = await Promise.race([chrome.tabs.sendMessage(tabId, { type: 'cuenta_ya' }).catch(() => null), new Promise((ok) => setTimeout(() => ok(null), 2000))]);
      if (c && c.freno) return { ok: false, freno: true, error: 'freno de cuenta' };
      await tecla(tabId, msg.tecla);
      return { ok: true };
    }
    case 'nombre': await encolar(msg.name, msg.tipo === 'imagen' ? 'imagen' : 'video'); return { ok: true };
    case 'olvidar': await olvidar(msg.name); return { ok: true };
    case 'mayorK': return { ok: true, k: await mayorK(msg.id) };
    case 'json': {
      const url = 'data:application/json;charset=utf-8,' + encodeURIComponent(JSON.stringify(msg.data, null, 1));
      const p = pedirJson(url, msg.path);   // (0.7.2 hotfix H2) antes de download(): el listener lo necesita para el nombre
      try {
        const id = await chrome.downloads.download({ url, filename: msg.path, conflictAction: 'overwrite', saveAs: false });
        return { ok: true, id };
      } catch (e) {
        const i = PEDIDOS.indexOf(p);
        if (i >= 0) PEDIDOS.splice(i, 1);
        throw e;
      }
    }
    case 'selectores': return { ok: true, data: await selectores() };
    case 'archivo': return traerArchivo(msg.ruta);   // (27-10 v2g) una imagen del disco, por el puente (lista blanca + clave)
    case 'avisar': await avisar(msg); empujarPronto(); return { ok: true };
    // (0.7.1 parte B) ?hl=es y cambio de cuenta (/u/N/): la MISMA pestaña que lo pide, sólo a flow.google.com y nunca con un
    // email en la dirección (las arma CF.urlFlow). Nunca AccountChooser, ni un inicio de sesión, ni otro perfil
    case 'navegar': {
      const u = String(msg.url || '');
      if (!tabId || !/^https:\/\/flow\.google\.com\//.test(u) || /@|%40/i.test(u)) return { ok: false, error: 'dirección no permitida: ' + u.slice(0, 80) };
      await chrome.tabs.update(tabId, { url: u });
      return { ok: true };   // (ronda 3, hallazgo 7) si termina fuera de Flow, lo ve chrome.tabs.onUpdated (abajo)
    }
    default: return { ok: false, error: 'mensaje desconocido: ' + msg.type };
  }
}
// (0.7.1 ronda 3, hallazgo 7) tras `navegar` (?hl=es, /u/N/, volver), si la pestaña termina FUERA de Flow (¿una página de Google para
// iniciar sesión o elegir la cuenta?) ningún content script corre ahí: el SW PAUSA (sólo panel) y AVISA, como los demás frenos. Sin el
// permiso «tabs», tab.url sólo se ve en las direcciones de host_permissions (Flow): sin url = fuera de Flow. La dirección no se anota
const FUERA_DE_FLOW = 'La pestaña quedó fuera de Flow (¿una página de Google para iniciar sesión o elegir la cuenta?): no toques nada ahí. Volvé a Flow y seguí vos desde el panel';
async function fueraDeFlow(tabId) {
  const { navegacion: nav, run = {} } = await S.get(['navegacion', 'run']);
  if (!nav || nav.tab !== tabId || Date.now() - (nav.ms || 0) > 120e3) return;
  await S.remove('navegacion');
  // (0.7.2 T1, BRIEF §2.13) con su cartel ámbar (motivo corto «Fuera de Flow»; Seguir sólo del panel)
  const cartel = { corto: CF.CORTO_PAUSA.fuera, largo: FUERA_DE_FLOW, flow: null, t: CF.hora(), clave: 'fuera', soloPanel: true };
  await S.set({ run: { ...run, estado: 'pausa', msg: FUERA_DE_FLOW, soloPanel: FUERA_DE_FLOW, mano: false, cartel } });
  await CF.anotar(S, '⛔ ' + FUERA_DE_FLOW);
  await avisar({ clave: 'fuera-de-flow', titulo: 'Cola Flow se pausó (seguís vos)', texto: FUERA_DE_FLOW });
}
if (chrome.tabs && chrome.tabs.onUpdated) {
  chrome.tabs.onUpdated.addListener((tabId, info, tab) => {
    if (!info || info.status !== 'complete') return;
    if (/^https:\/\/flow\.google\.com\//.test(String((tab && tab.url) || ''))) return;
    fueraDeFlow(tabId).catch(() => {});
  });
}
chrome.runtime.onMessage.addListener((msg, sender, responder) => {
  if (!msg) return false;
  if (msg.type === 'tick') { tickPuente(); if (sender.tab && 'oculta' in msg) ticOculta(sender.tab.id, !!msg.oculta, msg.ms); responder({ ok: true }); return false; }
  if (msg.type === 'oculta') { if (sender.tab) ticOculta(sender.tab.id, !!msg.si, msg.ms); responder({ ok: true }); return false; }   // (0.7.2.13)
  if (msg.type === 'puente_ya') { proximo = 0; tickPuente().then(() => responder({ ok: true })); return true; }
  if (msg.type === 'orden' && !sender.tab) {   // el panel: las mismas órdenes que el puente (misma pestaña, misma lógica)
    ejecutar({ accion: msg.tipo, datos: msg, origen: 'panel' }).then(responder, (e) => responder({ ok: false, error: String((e && e.message) || e) }));
    return true;
  }
  if (!sender.tab) return false;
  manejar(msg, sender).then(responder, (e) => responder({ ok: false, error: String((e && e.message) || e) }));
  return true;
});

// ---------------------------------------------------------------- (0.7.2.13, coordinador 05-11) CHROME MINIMIZADO
// Con la pestaña de Flow OCULTA Chrome frena sus timers (~1/s; tras 5 min oculta, 1/min): la cola daba un paso por minuto. La pestaña
// avisa «oculta y corriendo» (al ocultarse, al arrancar y en cada tick) y el SW le manda un «tic» por chrome.tabs.sendMessage cada
// tic_oculta_ms (def. 500): cada tic despierta las esperas vencidas del content script (un mensaje no se frena). La pestaña contesta
// si sigue haciendo falta (sigue: false → se apaga). SIN VERIFICAR en Chrome real: que las llamadas a la API mantengan despierto al SW
// (Chrome ≥ 110); si se duerme, el próximo tick de la pestaña lo vuelve a armar
const TIC = { tab: null, iv: null, ms: 500 };
function ticOculta(tab, si, ms) {
  if (!si || !tab) { if (TIC.iv && (!tab || tab === TIC.tab)) { clearInterval(TIC.iv); TIC.iv = null; TIC.tab = null; } return; }
  const m = Math.min(5000, Math.max(100, Number(ms) || 500));
  if (TIC.iv && TIC.tab === tab && TIC.ms === m) return;
  if (TIC.iv) clearInterval(TIC.iv);
  Object.assign(TIC, { tab, ms: m });
  TIC.iv = setInterval(() => {
    chrome.tabs.sendMessage(tab, { type: 'tic' }).then((r) => { if (r && r.sigue === false) ticOculta(tab, false); }, () => ticOculta(tab, false));
  }, m);
}
// mientras hay una corrida viva (corriendo / espera / pausa, sin freno de cuenta) la pestaña de la corrida NO se descarta
// (chrome.tabs.update autoDiscardable: false; no pide permiso «tabs»). Al terminar, frenar o con el freno de cuenta vuelve a true
let ndUlt = null;   // {tab, no}: lo último que se le dijo a Chrome (en memoria: un SW nuevo lo repite, es idempotente)
let ndCadena = Promise.resolve();
function cuidarDescarte() {
  ndCadena = ndCadena.then(async () => {
    const { run = {}, frenoCuenta } = await S.get(['run', 'frenoCuenta']);
    const tab = run.tabId || null;
    const no = !!tab && CF.ACTIVOS.includes(run.estado) && !frenoCuenta;
    if (ndUlt && ndUlt.tab === tab && ndUlt.no === no) return;
    if (ndUlt && ndUlt.no && ndUlt.tab && ndUlt.tab !== tab) await chrome.tabs.update(ndUlt.tab, { autoDiscardable: true }).catch(() => {});
    if (tab) await chrome.tabs.update(tab, { autoDiscardable: !no }).catch(() => {});
    ndUlt = { tab, no };
  }).catch(() => {});
}

// ---------------------------------------------------------------- PUENTE local (patrón G-Labs, al revés: consulto yo)
// Contrato (scripts/flow/puente_flow.py): POST /api/emparejar (sin clave; el puente la da SÓLO al Origin
// chrome-extension://<id de esta extensión>, fijo por la «key» del manifest) · GET /api/pendientes (X-API-Key) →
// tareas · POST /api/resultado · POST /api/estado (la foto que lee Claude con `puente_flow.py estado`).
let PU = { url: 'http://127.0.0.1:8790', reintento_s: 15, empuje_s: 2 };
let puLeido = false;
let enCurso = false;
let proximo = 0;
let ultimoEmpuje = 0;
let sucio = false;   // cambió algo desde la última foto que vio el puente
let empujeProg = null;
// (0.7.2.20, deadlock real 15-11 esp11-CASA: la corrida pidió la mano, el puente mandó `alternar esp11-CASA` y después `pausa` /
// `seguir`, y TODO quedó «en_cola» para siempre) tickPuente ya no ESPERA ninguna tarea. Antes el `for` corría cada una adentro de
// tickPuente con enCurso = true: una colgada (el alternar, detrás de la mano) trababa el sondeo entero y la foto dejaba de salir.
// Ahora: los frenos y las lecturas (RAPIDAS) corren apenas llegan, cada una por su lado; el resto va en FILA (PU_CADENA: el orden de
// siempre), cada una con tope (aTab tiene el suyo; TOPE_CADENA_MS es el cinturón). Lo que está en vuelo va en la foto (puente_vuelo)
const RAPIDAS = new Set(['pausa', 'frenar', 'seguir', 'mirar', 'captura', 'pestanas', 'ver']);
const TOPE_CADENA_MS = 45e3;
const PU_VUELO = new Map();   // task_id → {accion, item, desde}: lo que el puente le dio a la extensión y todavía no contestó
let PU_CADENA = Promise.resolve();
const dormirBg = (ms) => new Promise((ok) => setTimeout(ok, ms));
async function configPuente() {
  if (puLeido) return PU;
  try { PU = { ...PU, ...((await (await fetch(chrome.runtime.getURL('selectores-v2.json'))).json()).puente || {}) }; } catch (e) { /* default */ }
  puLeido = true;
  return PU;
}
// (0.7.1 parte B, punto 7) id de ESTA instalación (otro perfil de Chrome = otro storage = otro id). Va en cada pedido al puente
// (emparejar y latido): el puente acepta UNA dueña y a la otra le contesta 409. Nada de mirar perfiles ni extensiones
let instP = null;
const instancia = () => instP || (instP = (async () => {
  const { instanciaId } = await S.get('instanciaId');
  if (instanciaId) return instanciaId;
  const id = self.crypto && crypto.randomUUID ? crypto.randomUUID() : Date.now().toString(36) + Math.random().toString(36).slice(2);
  await S.set({ instanciaId: id });
  return id;
})());
async function otraInstancia(r) {   // 409 del puente: «Hay otra Cola Flow conectada (otro perfil de Chrome): apagá una»
  const msg = (r.d && r.d.error) || 'Hay otra Cola Flow conectada (otro perfil de Chrome): apagá una';
  const { otraInstancia: o } = await S.get('otraInstancia');
  if (!o || o.msg !== msg) await S.set({ otraInstancia: { msg, t: Date.now() } });
  await marcarPuente(false, msg);
  proximo = Date.now() + PU.reintento_s * 1000;
}
async function pedir(path, body, ms) {
  const { puenteClave } = await S.get('puenteClave');
  const h = { 'Content-Type': 'application/json', 'X-Cola-Instancia': await instancia() };
  if (puenteClave) h['X-API-Key'] = puenteClave;
  const ctl = new AbortController();
  const to = setTimeout(() => ctl.abort(), ms || 8000);
  try {
    const r = await fetch(PU.url + path, { method: body ? 'POST' : 'GET', headers: h, body: body ? JSON.stringify(body) : undefined, signal: ctl.signal, cache: 'no-store' });
    let d = null;
    try { d = JSON.parse(await r.text()); } catch (e) { /* sin cuerpo */ }
    return { status: r.status, d: d || {} };
  } finally { clearTimeout(to); }
}
async function marcarPuente(ok, error) {
  const { puente } = await S.get('puente');
  if (!puente || puente.ok !== ok || puente.error !== (error || null)) await S.set({ puente: { ok, error: error || null, t: Date.now() } });
}
async function tickPuente() {
  await configPuente();
  if (enCurso || Date.now() < proximo) return;
  enCurso = true;
  try {
    let { puenteClave } = await S.get('puenteClave');
    if (!puenteClave) {
      const r = await pedir('/api/emparejar', { extension: chrome.runtime.id, instancia: await instancia() });
      if (r.status === 409) { await otraInstancia(r); return; }
      if (r.status === 200 && r.d.clave) { await S.set({ puenteClave: r.d.clave }); puenteClave = r.d.clave; }
      else { await marcarPuente(false, r.d.error || 'sin clave: pegala en Avanzado'); proximo = Date.now() + PU.reintento_s * 1000; return; }
    }
    const r = await pedir('/api/pendientes');
    if (r.status === 401 || r.status === 403) {   // cambió la clave del puente: se vuelve a emparejar
      await S.remove('puenteClave');
      await marcarPuente(false, 'clave vieja: me vuelvo a emparejar');
      return;
    }
    if (r.status === 409) { await otraInstancia(r); return; }   // (0.7.1) sin ítems ni acciones: la dueña es la otra
    if (r.status !== 200) throw new Error('HTTP ' + r.status);
    if ((await S.get('otraInstancia')).otraInstancia) await S.remove('otraInstancia');
    await marcarPuente(true);
    // (0.7.2.24) dónde nace la ventana PROPIA (DIP; null = --ventana-fija no): lo calcula el puente (ventana_flow.objetivo)
    if (r.d && 'ventana_objetivo' in r.d) {
      const { ventanaObjetivo: vo } = await S.get('ventanaObjetivo');
      if (JSON.stringify(vo || null) !== JSON.stringify(r.d.ventana_objetivo || null)) await S.set({ ventanaObjetivo: r.d.ventana_objetivo || null });
    }
    const tareas = r.d.tareas || [];
    for (const t of tareas) {   // (0.7.2.20) sin await: ninguna tarea traba el sondeo (ver RAPIDAS)
      if (RAPIDAS.has(t.accion)) correrTarea(t);
      else PU_CADENA = PU_CADENA.then(() => Promise.race([correrTarea(t), dormirBg(TOPE_CADENA_MS)]));
    }
    if (tareas.length || sucio || Date.now() - ultimoEmpuje > 10e3) await empujar();
  } catch (e) {
    await marcarPuente(false, 'apagado');
    proximo = Date.now() + PU.reintento_s * 1000;
  } finally {
    enCurso = false;
  }
}
// (0.7.2.20) UNA tarea del puente, de punta a punta: ejecutar → resultado → la foto de después (como antes: el que encargó lee
// `estado` enseguida) → la recarga pedida, si la hay. Nunca tira: la fila (PU_CADENA) sigue aunque ésta falle
async function correrTarea(t) {
  const d = t.datos || {};
  PU_VUELO.set(t.task_id, { accion: t.accion, item: d.item || (Array.isArray(d.items) ? d.items.slice(0, 4).join(',') : null), desde: Date.now() });
  let res;
  try {
    // origen FORZADO: lo que manda el puente nunca pasa por «panel» (aunque la tarea lo diga)
    res = await ejecutar({ accion: t.accion, datos: t.datos, origen: 'puente', task: t.task_id });
  } catch (e) {
    res = { ok: false, error: String((e && e.message) || e) };
  } finally {
    PU_VUELO.delete(t.task_id);
  }
  res = res || { ok: false, error: 'sin respuesta' };
  try {
    await pedir('/api/resultado', { task_id: t.task_id, ok: !!res.ok, error: res.ok ? null : res.error || 'falló', datos: res });
    await empujar();
  } catch (e) {
    sucio = true;
    empujarPronto();
  }
  if (recargaProg) recargarYa();   // (27-10 v2g) el resultado y la foto ya salieron: ahora sí se recarga
}
async function pestana(conInicio) {   // (0.7.2 T7) conInicio: Empezar / Seguir también en el INICIO de Flow
  const { run } = await S.get('run');
  if (run && run.tabId && CF.vivo(run)) {
    const t = await chrome.tabs.get(run.tabId).catch(() => null);
    if (t) return t.id;
  }
  // (0.7.2.24, Leandro 20-11 «ventana particular») primero la de una ventana PROPIA de Cola Flow (la más nueva; su activa)
  const pv = self.ColaFlowControl && self.ColaFlowControl.propias ? await self.ColaFlowControl.propias() : [];
  const enPropia = (ts) => { for (const w of pv) { const x = ts.filter((t) => t.windowId === w); if (x.length) return (x.find((t) => t.active) || x[0]).id; } return null; };
  const flows = await chrome.tabs.query({ url: CF.URLS_PROYECTO });   // (0.7.0) también /u/N/project/<id>
  const fp = enPropia(flows);
  if (fp != null) return fp;
  if (flows.length === 1) return flows[0].id;
  const act = flows.find((t) => t.active);
  if (act || flows.length || !conInicio) return act ? act.id : null;
  // (0.7.2 T7) sin pestaña de proyecto: la del INICIO de Flow (la lista de proyectos), donde Empezar busca «MentraLabs»
  const inicio = (await chrome.tabs.query({ url: 'https://flow.google.com/*' })).filter((t) => /^https:\/\/flow\.google\.com\/(u\/\d+\/?)?([?#]|$)/.test(t.url || ''));
  const ip = enPropia(inicio);
  if (ip != null) return ip;
  if (inicio.length === 1) return inicio[0].id;
  const ia = inicio.find((t) => t.active);
  return ia ? ia.id : null;
}
// (0.7.2.20) con TOPE: la pestaña puede estar parada (la mano de Leandro, un paso largo) y el puente no espera para siempre. Pasado
// el tope contesta la verdad: la orden LLEGÓ y puede aplicarse igual cuando la pestaña se destrabe (no repetirla). Copia del
// Promise.race de ocupadoAhora. `subir` tarda (la CLI espera 120 s) y `reintentar` de un dudoso mira Flow antes de contestar
// (0.7.2.36) reelegir: hasta 3 búsquedas bajando la grilla (30 s c/u) + 2 renombres + la copia a disco
const TOPE_TAB_MS = { subir: 110e3, reintentar: 60e3, reelegir: 170e3 };
async function aTab(tab, cmd) {
  const ms = TOPE_TAB_MS[cmd.tipo] || 25e3;
  let to = null;
  const tope = new Promise((ok) => {
    to = setTimeout(() => ok({ ok: false, sin_confirmar: true, error: 'La pestaña de Flow recibió «' + cmd.tipo + '»' + (cmd.item ? ' (' + cmd.item + ')' : '') + ' y no contestó en ' + Math.round(ms / 1000) + ' s: puede aplicarse igual cuando se destrabe — no la repitas; mirá `estado`' }), ms);
  });
  try {
    // 26-10 v2c: «type» al FINAL — la orden del panel trae type:'orden' y pisaba 'cmd' (Reintentar en pausa no llegaba)
    const r = await Promise.race([chrome.tabs.sendMessage(tab, { ...cmd, type: 'cmd' }), tope]);
    return r || { ok: false, error: 'Flow no contestó', sinContent: true };
  } catch (e) {
    return { ok: false, error: 'Recargá la pestaña de Flow (la extensión no está adentro)', sinContent: true };
  } finally {
    clearTimeout(to);
  }
}
// (0.7.1 ronda 3, hallazgo 1) Pausa / Frenar mientras la pestaña cambia de página (?hl=es, /u/N/, volver) y el content script nuevo
// todavía no está (o está cargando): con la marca `navegacion` fresca de ESA pestaña la orden queda GUARDADA (ordenNav) y el estado
// escrito; la página nueva la respeta (no arranca). Sin marca: la respuesta de siempre
async function ordenEnNavegacion(tab, tipo, origen) {
  const { navegacion: nav, run = {} } = await S.get(['navegacion', 'run']);
  if (!nav || nav.tab !== tab || Date.now() - (nav.ms || 0) > 60e3) return null;
  const frena = tipo === 'frenar';
  const donde = nav.motivo === 'hl' ? '?hl=es' : nav.motivo === 'cuenta' ? 'pasar a ' + CF.usuario(nav.email) : nav.motivo === 'proyecto' ? 'entrar al proyecto de ' + CF.usuario(nav.email) : 'volver';
  await S.set({
    ordenNav: { tipo, origen, tab, ms: Date.now(), nav, previa: null, url: null },
    run: { ...run, estado: frena ? 'frenado' : 'pausa', mano: false, cartel: null,
      msg: frena ? '' : 'En pausa (pedida): no mando nada nuevo; lo que ya genera termina y se baja · la pediste durante el cambio de página (' + donde + '): Seguir retoma',
      ...(!frena && origen === 'panel' ? { soloPanel: CF.SOLO_PANEL_PAUSA } : {}) },
  });
  await CF.anotar(S, (frena ? '⏹ Frenar pedido' : '⏸ Pausa pedida') + ' mientras la pestaña cambia de página (' + donde + '): queda guardada, la página nueva no arranca');
  return { ok: true, guardada: true, nota: 'la pestaña está cambiando de página: la orden quedó guardada' };
}
async function ejecutar(t) {
  const d = t.datos || {};
  switch (t.accion) {
    // (H6) `origen` forzado y al final: cargar «reemplazar» no puede soltar un RECHAZADO/DUDOSO sin pasar por el panel
    case 'cargar_cola': return CF.cargarCola(S, { ...d, origen: t.origen === 'panel' ? 'panel' : 'puente' });
    case 'cargar_broll': return CF.cargarPegado(S, { ...d, tipo: 'broll', origen: t.origen === 'panel' ? 'panel' : 'puente' });
    case 'cargar_ugc': {
      const sub = d.subida && d.subida.b64 ? d.subida : null;
      if (sub) await S.set({ ugcImagen: { nombre: sub.nombre || 'sujeto.png', mime: sub.mime || 'image/png', data: `data:${sub.mime || 'image/png'};base64,${sub.b64}`, t: Date.now() } });
      return CF.cargarPegado(S, { ...d, tipo: 'ugc', subida: !!sub, origen: t.origen === 'panel' ? 'panel' : 'puente' });
    }
    case 'ajustes': {
      // (lente cuenta) con la corrida viva el PUENTE no toca el ritmo (a la vez, pausas) ni el modelo: acelerar la cuenta lo decide Leandro, en el panel
      if (t.origen !== 'panel') {
        // (0.6.1 v2q) + bajar_videos: con la corrida viva, «bajar videos» lo cambia sólo Leandro (el interruptor del panel)
        // (0.7.1 parte B) + las cuentas, la resolución mínima (720p cuesta más) y olvidar el proyecto de una cuenta
        // (0.7.2.20, Leandro 15-11 «acceso completo») lo que el PANEL deja cambiar con la corrida viva («Bajar videos», «A la vez»
        // y el ritmo) también lo cambia Claude, SÓLO si Leandro lo pidió en el chat (`ajustes … --lo-pidio-leandro`): mismo patrón
        // que `reintentar --lo-pidio-leandro` (13-11), con su renglón en el registro. El modelo (fijo) y las cuentas (el panel
        // también las apaga con la corrida viva) siguen sin llave. El piso de las pausas del puente (abajo) sigue con la llave
        const CON_LLAVE = ['bajar_videos', 'a_la_vez', 'pausa_envio', 'pausa_accion'];
        const llave = d.lo_pidio_leandro === true;
        const toca = ['a_la_vez', 'pausa_envio', 'pausa_accion', 'modelo_imagen', 'modelo_video', 'producto', 'bajar_videos', 'cuentas', 'resolucion_minima', 'olvidar_proyecto'].filter((k) => d[k] !== undefined && !(llave && CON_LLAVE.includes(k)));
        const { run } = await S.get('run');
        if (toca.length && CF.corriendo(run)) return { ok: false, error: 'Con la corrida en marcha ' + toca.join(', ') + ' lo cambia sólo Leandro, desde el panel' + (toca.some((k) => CON_LLAVE.includes(k)) ? ' (o Claude con --lo-pidio-leandro, si Leandro se lo pidió en el chat)' : '') };
        // piso a las pausas que pone el PUENTE (antes de Empezar): 0 s entre envíos/acciones apura la cuenta; bajar de ahí lo hace Leandro, en el panel
        const piso = (r, min) => (Array.isArray(r) && r.length === 2 ? r.map((x) => (Number.isFinite(+x) ? Math.max(+x, min) : x)) : r);
        const { lo_pidio_leandro: _ll, ...dd } = d;   // la llave no es un ajuste
        const r = await CF.ajustarCfg(S, { ...dd, ...(d.pausa_envio !== undefined ? { pausa_envio: piso(d.pausa_envio, 4) } : {}), ...(d.pausa_accion !== undefined ? { pausa_accion: piso(d.pausa_accion, 0.8) } : {}) });
        if (llave && r && r.ok && CON_LLAVE.some((k) => d[k] !== undefined)) {
          const c = r.cfg || {};
          const rg = (x) => (Array.isArray(x) ? x.join('–') + ' s' : '?');
          const partes = [...(d.bajar_videos !== undefined ? ['⬇ Bajar videos: ' + (d.bajar_videos ? 'sí' : 'no')] : []), ...(d.a_la_vez !== undefined ? ['⚙ A la vez: ' + c.aLaVez] : []),
            ...(d.pausa_envio !== undefined ? ['⚙ Pausa entre envíos: ' + rg(c.pausaEnvio)] : []), ...(d.pausa_accion !== undefined ? ['⚙ Pausa entre acciones: ' + rg(c.pausaAccion)] : [])];
          await CF.anotar(S, partes.join(' · ') + ' (Claude, puente, lo pidió Leandro)');
        }
        return r;
      }
      return CF.ajustarCfg(S, d);
    }
    // (H6) `origen` va al FINAL y forzado (lo que diga el cuerpo del puente no cuenta): un clip RECHAZADO por Flow se
    // reintenta o se salta SÓLO desde el panel (aquí, en el content y en CF.* — 3 llaves)
    // (27-10 v2m) un DUDOSO desde el PUENTE (Claude): `alternar` = SALTEAR (el 1.er toque del panel) siempre, salvo un freno de
    // cuenta (desafío / costo); `reintentar` = REENVIAR (el 2.º toque) SÓLO si la pestaña mira Flow en ese momento y dice «no
    // salió nada» → va SIEMPRE a la pestaña (también con la corrida frenada: lo que es de cada envío vive en su memoria)
    case 'reintentar': {
      const { run, prog = {}, frenoCuenta } = await S.get(['run', 'prog', 'frenoCuenta']);
      const origen = t.origen === 'panel' ? 'panel' : 'puente';
      const ids = Array.isArray(d.items) ? d.items : [];
      const dud = origen !== 'panel' && !d.fallados ? ids.filter((id) => CF.dudosoG(prog[id])) : [];
      if (dud.length && frenoCuenta) return { ok: false, error: dud.join(', ') + ': dudoso con un FRENO DE CUENTA puesto (' + frenoCuenta.motivo + '): no lo toco; sigue Leandro, desde el panel' };
      const tab = CF.corriendo(run) || dud.length ? await pestana() : null;
      if (dud.length && !tab) return { ok: false, error: dud.join(', ') + ': para reenviar un dudoso tengo que mirar Flow y no hay una pestaña de Flow abierta (abrí el proyecto y dejala al frente)' };
      const { mirados, ...dd } = d;   // (nunca del cuerpo del puente)
      return tab ? aTab(tab, { ...dd, tipo: 'reintentar', origen }) : CF.reintentar(S, { ...dd, origen });
    }
    // (0.7.2.36, Leandro 23-11 «Monje = la 1, rehacé») cambiar una elección ya hecha: siempre en la pestaña (toca la grilla de Flow:
    // ❤, nombres, la copia a disco); los dependientes vuelven a pendiente allá mismo (reelegirPuente). Copia de `alternar` (el freno de
    // cuenta lo corta acá también)
    case 'reelegir': {
      const { frenoCuenta } = await S.get('frenoCuenta');
      const origen = t.origen === 'panel' ? 'panel' : 'puente';
      if (frenoCuenta && origen !== 'panel') return { ok: false, error: 'Freno de cuenta puesto (' + frenoCuenta.motivo + '): no toco la grilla; sigue Leandro, desde el panel' };
      const tab = await pestana();
      if (!tab) return { ok: false, error: 'para cambiar la elegida tengo que tocar Flow y no hay una pestaña de Flow abierta (abrí el proyecto y dejala al frente)' };
      return aTab(tab, { tipo: 'reelegir', item: d.item, n: d.n, de_leandro: d.de_leandro === true, origen });
    }
    case 'alternar': {
      const { run, prog = {}, frenoCuenta } = await S.get(['run', 'prog', 'frenoCuenta']);
      const origen = t.origen === 'panel' ? 'panel' : 'puente';
      const p = prog[d.item] || {};
      // (lente pausa) también el «dudoso en potencia»: salió, no se vio llegar y la recarga todavía no lo marcó
      const dudoso = p.estado === 'dudoso' || (!CF.SALTEAR.includes(p.estado) && CF.sinCompletar(p) && CF.sinCompletar(p) !== 'está generando');
      if (origen !== 'panel' && dudoso && frenoCuenta) return { ok: false, error: d.item + ': dudoso con un FRENO DE CUENTA puesto (' + frenoCuenta.motivo + '): no lo toco; sigue Leandro, desde el panel' };
      // (0.7.2.20, Leandro 15-11) un RECHAZADO por Flow lo alterna Claude SÓLO si Leandro lo pidió en el chat (`alternar ITEM
      // --lo-pidio-leandro`): copia de `reintentar --lo-pidio-leandro` (13-11). Sin la llave, como siempre: sólo el panel
      const pidio = origen !== 'panel' && d.lo_pidio_leandro === true;
      if (origen !== 'panel' && p.rechazo && !pidio) return { ok: false, error: 'Flow lo rechazó: lo reintenta o saltea Leandro desde el panel (mirá Flow), o Claude con --lo-pidio-leandro si Leandro se lo pidió en el chat' };
      const forzar = d.forzar === true;   // (28-11) `alternar <id> --forzar`: suelta un HUÉRFANO generando (CF.huerfano, comun.js)
      const op = { ...(pidio ? { lo_pidio_leandro: true } : {}), ...(forzar ? { forzar: true } : {}) };
      const tab = CF.corriendo(run) || (origen !== 'panel' && dudoso) ? await pestana() : null;
      if (tab) return aTab(tab, { tipo: 'alternar', item: d.item, origen, ...op });
      const r = await CF.alternar(S, d.item, origen, op);
      if (r && r.ok && r.huerfano_soltado) await CF.anotar(S, '↻ ' + d.item + ': huérfano «generando» soltado, vuelve a la cola (' + (origen === 'panel' ? 'panel' : 'Claude, puente, --forzar') + ')');
      if (r && r.ok && r.era_dudoso && origen !== 'panel') await CF.anotar(S, 'Dudoso ' + d.item + ' salteado (Claude, puente)');
      if (r && r.ok && pidio && p.rechazo) await CF.anotar(S, '↷ ' + d.item + ' (rechazado por Flow) → ' + r.estado + ' (Claude, puente, lo pidió Leandro)');
      return r;
    }
    // (0.7.2.20, Leandro 15-11 «acceso completo») el «Vaciar lista» del panel, por el puente: SÓLO con la llave (`vaciar
    // --lo-pidio-leandro`) y, como el panel, nunca con la corrida viva (CF.vaciar ya lo niega: la misma función que usa el panel)
    case 'vaciar': {
      if (t.origen !== 'panel' && d.lo_pidio_leandro !== true) return { ok: false, error: 'Vaciar la lista lo hace Leandro desde el panel, o Claude con --lo-pidio-leandro si Leandro se lo pidió en el chat' };
      const r = await CF.vaciar(S);
      if (r && r.ok && t.origen !== 'panel') await CF.anotar(S, '🗑 Lista vaciada' + (r.anotados ? ' · ' + r.anotados + ' listos en Flow anotados' : '') + (r.perdidos ? ' · ' + r.perdidos + ' envíos perdidos anotados' : '') + ' (Claude, puente, lo pidió Leandro)');
      return r;
    }
    // «Claude elige» (Leandro 26-10): APAGADO por defecto; lo prende o apaga Leandro desde el panel y (0.7.2.16, Leandro 12-11
    // «claude hace todo») también Claude por el puente (`puente_flow.py claude-elige si|no`), con su renglón en el registro
    case 'claude_elige': {
      await S.set({ claudeElige: !!d.si });
      if (t.origen !== 'panel') await CF.anotar(S, '🤖 Claude elige: ' + (d.si ? 'prendido' : 'apagado') + ' (Claude, puente)');
      return { ok: true, claude_elige: !!d.si };
    }
    // (27-10 v2g) Claude recarga la extensión (relee los archivos del disco) + F5 de la pestaña de Flow, SÓLO sin nada en
    // vuelo (CF.ocupado + lo que la pestaña tiene en memoria). El estado vive en chrome.storage: no se pierde. Al volver,
    // Empezar / Seguir quedan SÓLO del panel (trasRecarga).
    case 'recargar': {
      const motivos = await ocupadoAhora();
      if (motivos.length) return { ok: false, error: 'No recargo: hay algo en vuelo — ' + motivos.join(' · '), en_vuelo: motivos };
      if (typeof chrome.runtime.reload !== 'function') return { ok: false, error: 'chrome.runtime.reload no está' };
      const de = chrome.runtime.getManifest().version;
      const tabs = await pestanasFlow();
      // (0.6.1 F3, R1) la recarga hace F5 de estas pestañas (trasRecarga): la misma 1.ª llave que `f5` — un DESAFÍO a la vista (en
      // cualquiera), un costo ≠ 0, o una pestaña que no se puede mirar = no se recarga (recargar podría hacer desaparecer el desafío)
      const tr = self.ColaFlowControl && self.ColaFlowControl.traba ? await self.ColaFlowControl.traba(tabs.map((x) => x.id)) : null;
      if (typeof tr === 'string') return { ok: false, error: 'No recargo: ' + tr, traba: true };
      await S.set({ recarga: { estado: 'pedida', t: Date.now(), hora: CF.hora(), de, sw: SWID, task: t.task || null, tabs: tabs.map((x) => x.id), origen: t.origen || 'puente' } });
      if (!recargaProg) recargaProg = setTimeout(recargarYa, 1500);   // el puente: tickPuente recarga apenas sale el resultado
      return { ok: true, recargando: true, de, pestanas: tabs.length };
    }
    // (27-10 v2g) subir una imagen del disco al proyecto abierto (el archivo lo da el puente: lista blanca + clave)
    case 'subir': {
      const motivos = await ocupadoAhora();
      if (motivos.length) return { ok: false, error: 'No subo: hay algo en vuelo — ' + motivos.join(' · '), en_vuelo: motivos };
      const tab = await pestana();
      if (!tab) return { ok: false, error: 'No hay una pestaña de Flow abierta (abrí el proyecto y dejala al frente)' };
      const a = await traerArchivo(d.ruta);
      if (!a.ok) return a;
      return aTab(tab, { tipo: 'subir', nombre: d.nombre || a.nombre, mime: a.mime, b64: a.b64, origen: t.origen === 'panel' ? 'panel' : 'puente' });
    }
    case 'ver': {   // (13-11) centra las candidatas de un ítem (sólo la vista, ningún clic): después `captura` las ve
      const tab = await pestana();
      if (!tab) return { ok: false, error: 'No hay una pestaña de Flow abierta (abrí el proyecto y dejala al frente)' };
      return aTab(tab, { tipo: 'ver', item: d.item, n: d.n, origen: t.origen === 'panel' ? 'panel' : 'puente' });
    }
    case 'empezar': case 'seguir': case 'pausa': case 'frenar': case 'elegir': {
      const origen = t.origen === 'panel' ? 'panel' : 'puente';
      if (['empezar', 'seguir'].includes(t.accion)) {   // (27-10 v2g) con una recarga pedida (≤ 1,5 s) no arranca nada: se recarga primero
        const { recarga } = await S.get('recarga');
        if (recarga && recarga.estado === 'pedida' && Date.now() - (recarga.t || 0) < 120e3) return { ok: false, error: 'Claude está recargando la extensión: esperá unos segundos y tocá de nuevo' };
      }
      // (27-10 v2j, Leandro) el puente (Claude) sigue en TODO estado salvo un freno de cuenta (desafío de Google, costo ≠ 0 / sin
      // costo) o una pausa de Leandro (sólo panel: su Pausa, depuración cancelada, rechazos, aviso que suena a cuenta). Una corrida
      // cortada (Chrome reiniciado, pestaña cerrada) ya NO es sólo panel
      if (['empezar', 'seguir'].includes(t.accion) && origen !== 'panel') {
        const { frenoCuenta, run = {} } = await S.get(['frenoCuenta', 'run']);
        // (0.7.2.20, Leandro 15-11) la PAUSA SÓLO PANEL la levanta Claude si Leandro lo pidió en el chat (`seguir --lo-pidio-leandro`).
        // El FRENO DE CUENTA (desafío de Google / costo ≠ 0) NO: ése es sólo de Leandro, sin llave posible
        if (frenoCuenta || (run.soloPanel && d.lo_pidio_leandro !== true)) return { ok: false, error: 'Frenó por: ' + (frenoCuenta ? frenoCuenta.motivo + ' — «' + String(frenoCuenta.texto || '').slice(0, 120) + '»' : run.soloPanel) + '. Sólo Leandro puede seguir, desde el panel' + (frenoCuenta ? '' : ' (o Claude con --lo-pidio-leandro, si Leandro se lo pidió en el chat)') };
      }
      // elegir por el puente (Claude) sólo con «Claude elige» prendido; el número del panel y el ❤ en Flow, siempre.
      // (27-10 v2j) `elegir --de-leandro`: la elección de LEANDRO que Claude pasa del chat («P02 la 2») = el número del panel
      if (t.accion === 'elegir' && origen !== 'panel' && d.de_leandro !== true && !(await S.get('claudeElige')).claudeElige) return { ok: false, error: 'Claude elige: apagado en el panel' };
      const tab = await pestana(['empezar', 'seguir'].includes(t.accion));
      if (!tab) {
        if (t.accion === 'frenar') { const { run = {} } = await S.get('run'); await S.set({ run: { ...run, estado: 'frenado', msg: '' } }); return { ok: true }; }
        return { ok: false, error: 'No hay una pestaña de Flow abierta (abrí el proyecto y dejala al frente)' };
      }
      // (0.7.2.24, Leandro 20-11 «ventana particular · NUNCA agarrar una ventana ya abierta») la corrida en una ventana PROPIA: si su
      // pestaña está en otra (la de Leandro, o la propia con más pestañas), se MUDA a una nueva, sin foco, SÓLO con nada en vuelo
      if (['empezar', 'seguir'].includes(t.accion) && self.ColaFlowControl && self.ColaFlowControl.aPropia) {
        const no = await self.ColaFlowControl.aPropia(tab).catch((e) => 'no mudé la pestaña a una ventana propia: ' + String((e && e.message) || e).slice(0, 120));
        if (no) await CF.anotar(S, '🪟 ' + no + ' (el puente no la fija: queda donde está)');
      }
      const r = await aTab(tab, { tipo: t.accion, item: d.item, n: d.n, origen, ...(t.accion === 'elegir' && d.de_leandro === true ? { de_leandro: true } : {}), ...(['empezar', 'seguir'].includes(t.accion) && origen !== 'panel' && d.lo_pidio_leandro === true ? { lo_pidio_leandro: true } : {}) });
      if ((t.accion === 'pausa' || t.accion === 'frenar') && r && !r.ok && (r.sinContent || r.cargando)) return (await ordenEnNavegacion(tab, t.accion, origen)) || r;
      return r;
    }
    default: return self.ColaFlowControl && self.ColaFlowControl.ACCIONES.has(t.accion) ? self.ColaFlowControl.ejecutar(t) : { ok: false, error: 'acción desconocida: ' + t.accion };
  }
}
const horasDe = (p) => ({
  inicio: p.t_inicio || null, envio_imagen: p.t_img_enviada || null, imagenes_listas: p.t_img_listas || null,
  elegida: p.t_elegida || null, envio_video: p.t_vid_enviada || null, videos_listos: p.t_vid_listos || null,
  bajadas: p.t_bajadas || [], bajado: p.t_bajado || null, fin: p.t_fin || null,
});
// un dudoso (26-10 v2c): qué tipo bloquea, desde cuándo (el clic) y si ya avisó que venció su espera
function dudosoDe(p) {
  const c = p.g_vid && p.g_vid.clic && !p.g_vid.llegada ? 'g_vid' : p.g_img && p.g_img.clic && !p.g_img.llegada ? 'g_img' : p.g_vid ? 'g_vid' : p.g_img ? 'g_img' : null;
  const g = c ? p[c] : {};
  return { tipo: c ? (c === 'g_img' ? 'imagen' : 'video') : null, desde: g.clic || null, motivo: p.error || null, avisado: g.avisado || null };
}
// (0.7.2.23, Leandro 20-11 «la ventana de google Flow SIEMPRE adelante de todo … 1/3 … del lado derecho») QUÉ ventana es la de
// Cola Flow: la de la pestaña que usa (run.tabId, o la que usaría sin corrida: pestana(true)). Sólo la DICE (bounds en DIP, como
// chrome.windows; estado; título de la pestaña activa para desempatar): el puente (ventana_flow.py) la busca entre las de Brave por
// este lugar y la ubica + fija con user32 SIN activarla. Acá no se mueve: chrome.windows.update con state restaura con SC_RESTORE (activa).
// (0.7.2.24, Leandro 20-11 «NUNCA agarrar una ventana ya abierta») + si es PROPIA (la creó Cola Flow) y cuántas pestañas tiene: el
// puente fija SÓLO una propia con 1 pestaña; de otra no manda el lugar (no hay nada que buscar: no se toca)
async function ventanaCorrida() {
  try {
    const id = await pestana(true);
    if (id == null) return null;
    const t = await chrome.tabs.get(id);
    const w = await chrome.windows.get(t.windowId);
    const ts = await chrome.tabs.query({ windowId: t.windowId });
    const act = ts.find((x) => x.active);
    const propia = (self.ColaFlowControl && self.ColaFlowControl.propias ? await self.ColaFlowControl.propias() : []).includes(w.id);
    return { windowId: w.id, tabId: t.id, state: w.state, focused: !!w.focused, propia, pestanas: ts.length,
      ...(propia ? { left: w.left, top: w.top, width: w.width, height: w.height, titulo: String((act && act.title) || '').slice(0, 120) } : {}) };
  } catch (e) { return null; }
}
async function foto() {
  const todo = await S.get(['cola', 'prog', 'run', 'log', 'cfg', 'opciones', 'resumen', 'puente', 'frenoCuenta', 'claudeElige', 'cuentas', 'otraInstancia', 'inuRun', ...CF.CLAVES_OCUPADO]);
  const { cola, prog = {}, run = {}, log = [], cfg = {}, opciones, resumen, puente, frenoCuenta, claudeElige, recarga, cuentas = {}, otraInstancia: otra, inuRun } = todo;
  const items = (cola ? cola.items : []).filter((it) => !cfg.filtroPieza || it.pieza === cfg.filtroPieza).map((it) => {
    const p = prog[it.id] || {};
    return {
      id: it.id, etiqueta: CF.etiqueta(it), tipo: it.tipo, pieza: it.pieza,
      estado: p.estado || (it.tipo === 'imagen_fija' ? 'salteado' : 'pendiente'), fase: p.fase || null, error: p.error || null,
      variantes: Object.values(p.bajados || {}), favorito: p.favorito || null,
      elegida: p.elegida ? { titulo: p.elegida.titulo || null, como: p.elegida.como || null } : null,
      horas: horasDe(p), puntos: { imagen: p.puntos_imagen ?? null, video: p.puntos_video ?? null },
      atribucion: { imagen: (p.g_img || {}).atrib || null, video: (p.g_vid || {}).atrib || null }, ambiguo: !!p.ambiguo,
      rechazo: !!p.rechazo, dudoso: p.estado === 'dudoso' ? dudosoDe(p) : null,
      // (0.7.2 T2) el reintento del fallo pasajero que espera su hora: {k, n, a_las, motivo} (null si no hay)
      reintento: p.reintento && p.reintento.k ? { k: p.reintento.k, n: p.reintento.n || 10, a_las: p.reintento.ms ? CF.hora(new Date(p.reintento.ms)) : null, motivo: p.reintento.motivo || null } : null,
      // (27-10 v2i) qué pasa en Flow con el ítem, en palabras: `estado` y el panel nunca muestran un «en curso» pelado
      vuelo: CF.vueloDe(p), estado_texto: CF.estadoTexto(p, it), fin: p.estado === 'hecho' ? CF.finDe(p) : null,
      // (0.6.1 v2q) listo en Flow sin bajar (los baja Leandro): cuántos videos + las huellas de sus tarjetas (sin URLs)
      en_flow: p.en_flow ? { n: p.en_flow.n || 0, tarjetas: (p.en_flow.tarjetas || []).slice(0, 12), favorito: p.en_flow.favorito || null, t: p.en_flow.t || null, ...(p.en_flow.imagen ? { imagen: true } : {}) } : null,   // (0.7.2.13) imagen: la elegida, en Flow (no se baja)
      // (0.7.1 parte B) en qué cuenta salió cada cosa (usuario sin dominio), con qué modelo el video y si bajó directo a `destino`
      cuentas: { imagen: p.cuenta_imagen ? CF.usuario(p.cuenta_imagen) : null, video: p.cuenta_video ? CF.usuario(p.cuenta_video) : null },
      modelo_video: p.modelo_video ? p.modelo_video + (p.res_video ? ' ' + p.res_video : '') : null, directo: p.directo || null,
    };
  });
  // (0.7.2 T3) la rotación por límite: {imagen|video: 'AAAA-MM-DD HH:MM:SS' (hasta cuándo)} de los que siguen vigentes, o null
  const enLimiteDe = (c) => { const L = c.limite_general || {}; const o = {}; for (const t of ['imagen', 'video']) if (L[t] && Number.isFinite(L[t].hasta) && L[t].hasta > Date.now()) o[t] = CF.hora(new Date(L[t].hasta)); return Object.keys(o).length ? o : null; };
  // (0.7.2 T4) los Nano Banana con su límite diario en esa cuenta: {modelo: 'AAAA-MM-DD HH:MM:SS' (hasta cuándo)} de los vigentes, o null
  // (0.7.2 T5) los CUPOS de Flow aprendidos en esa cuenta: {imagen|video: tope} de los vigentes, o null (revisión M1: el 'total'
  // ya no se aprende ni frena; uno guardado por una versión anterior no se muestra)
  const cuposDe = (c) => { const o = {}; for (const k of ['imagen', 'video']) { const x = (c.cupos || {})[k]; if (x && Number.isFinite(x.tope) && Number.isFinite(x.hasta) && x.hasta > Date.now()) o[k] = x.tope; } return Object.keys(o).length ? o : null; };
  const modelosLimDe = (c) => { const o = {}; for (const [m, h] of Object.entries(c.modelos_limitados || {})) if (Number.isFinite(h) && h > Date.now()) o[m] = CF.hora(new Date(h)); return Object.keys(o).length ? o : null; };
  // (0.7.1 parte B) por cuenta, en el orden de cfg.cuentas: usuario, idioma, saldo + unidad, renovación, proyecto, «no está»
  const listaCuentas = CF.cuentasDe(cfg).map((e) => {
    const c = cuentas[e] || {};
    const pr = (cfg.proyectos || {})[e];
    return { usuario: CF.usuario(e), actual: run.cuenta === e, idioma: c.idioma || null, saldo: c.saldo ?? null, unidad: c.unidad || null,
      estimado: !!c.estimado, t_saldo: c.t_saldo || null, sin_leer: c.sin_leer || null, renueva: c.renueva || null, renueva_txt: c.renueva_txt || null,
      proyecto: pr ? '…' + String(pr).slice(-12) : null, no_esta: !!c.no_esta, n: Number.isInteger(c.n) ? c.n : null, en_limite: enLimiteDe(c), modelos_limitados: modelosLimDe(c), cupos: cuposDe(c), ultra: !!c.ultra };
  });
  return {
    version: chrome.runtime.getManifest().version, t: CF.hora(),
    lista: cola ? { origen: cola.origen, tanda: cola.tanda || null, corrida: cola.corrida || null, items: cola.items.length, pieza: cfg.filtroPieza || '' } : null,
    run: { ...run, cortado: ['corriendo', 'espera'].includes(run.estado) && !CF.vivo(run) },
    // (0.7.1 parte B) bajarVideos PRENDIDO por defecto (regla 03-11) · modeloVideo = el PREFERIDO (sale el más barato que cumple)
    cfg: { aLaVez: cfg.aLaVez || null, pausaEnvio: cfg.pausaEnvio || null, pausaAccion: cfg.pausaAccion || null, modeloImagen: cfg.modeloImagen || null, modeloVideo: CF.MODELO_VIDEO, producto: cfg.producto || 'auto', avisos: cfg.avisos !== false, bajarVideos: cfg.bajarVideos !== false,
      resolucionMinima: cfg.resolucionMinima || '360p', cuentas: CF.cuentasDe(cfg).map(CF.usuario), ventanaFija: cfg.ventanaFija !== false },
    // (0.7.2.23/24) cuál es la ventana de Cola Flow (el puente la busca por este lugar y la fija a la derecha, 1/3 + 100 px, si es PROPIA)
    ventana_corrida: await ventanaCorrida(),
    cuenta: run.cuenta ? CF.usuario(run.cuenta) : null, cuentas: listaCuentas,
    instancia: String(await instancia()).slice(0, 8), otra_instancia: otra || null,
    items, opciones: opciones || null,
    necesita_mano: run.estado === 'espera' && run.mano ? run.msg : null,
    freno_cuenta: frenoCuenta || null, solo_panel: run.soloPanel || null, claude_elige: !!claudeElige,
    // (0.7.2.15) el inusual con FRENO TOTAL (storage 'inuRun'): hora, cuenta y si una pausa suya espera un Seguir ('freno' | 'cuenta').
    // Con `espera`, puente_flow.py pide `seguir --avisado` (Claude le avisa a Leandro antes de destrabar)
    inusual: inuRun && Number.isFinite(inuRun.ms) ? { t: inuRun.t || null, ms: inuRun.ms, cuenta: inuRun.cuenta ? CF.usuario(inuRun.cuenta) : null, espera: inuRun.espera || null } : null,
    resumen: resumen || null, log: log.slice(-30), puente: puente || null,
    // (0.7.2.20) las tareas del puente que la extensión está corriendo y todavía no contestó (qué, de qué ítem, desde cuándo):
    // `estado` avisa si una lleva más de 20 s (el deadlock del 15-11 no se veía: todo decía «en_cola»)
    puente_vuelo: [...PU_VUELO.entries()].map(([task, v]) => ({ task, accion: v.accion, item: v.item || null, desde: CF.hora(new Date(v.desde)).slice(11), hace_s: Math.round((Date.now() - v.desde) / 1000) })),
    // (27-10 v2g) lo que el puente mira antes de encargar `recargar` / `subir` (2.ª llave) y cómo volvió la última recarga
    ocupado: CF.ocupado(todo),
    recarga: recarga ? { estado: recarga.estado, hora: recarga.hora || null, de: recarga.de || null, task: recarga.task || null, hecha: recarga.hecha || null } : null,
    control: self.ColaFlowControl ? await self.ColaFlowControl.foto() : null,   // (0.6.0 v2l) huellas de los archivos
  };
}
async function empujar() {
  ultimoEmpuje = Date.now();
  sucio = false;
  const r = await pedir('/api/estado', { estado: await foto() });
  if (r.status === 409) return otraInstancia(r);
  if (r.status !== 200) throw new Error('HTTP ' + r.status);
}
function empujarPronto() {
  if (empujeProg) return;
  empujeProg = setTimeout(async () => {
    empujeProg = null;
    const { puente } = await S.get('puente');
    if (!puente || !puente.ok || Date.now() < proximo) return;
    try { await empujar(); } catch (e) { await marcarPuente(false, 'apagado'); proximo = Date.now() + PU.reintento_s * 1000; }
  }, (PU.empuje_s || 2) * 1000);
}
// ---------------------------------------------------------------- TEXTO DEL ÍCONO (no depende de las notificaciones,
// que Windows puede esconder con «No molestar»): STOP freno de cuenta · ! frenó · ? falta tu mano/elección · II pausa
async function insignia() {
  try {
    const { run = {}, frenoCuenta } = await S.get(['run', 'frenoCuenta']);
    const vivo = CF.vivo(run);
    let t = '', c = '#6B7280', titulo = 'Cola Flow v2';
    if (frenoCuenta) { t = 'STOP'; c = '#E53935'; titulo = 'FRENÓ (cuenta): ' + frenoCuenta.motivo + ' — seguí vos desde el panel'; }
    else if (run.estado === 'frenado' && run.msg) { t = '!'; c = '#E53935'; titulo = 'Frenó: ' + run.msg; }
    else if (run.estado === 'espera' || run.mano) { t = '?'; c = '#C8941E'; titulo = run.msg || 'Espera tu elección'; }
    else if (run.estado === 'pausa') { t = 'II'; c = '#C8941E'; titulo = run.msg || 'En pausa'; }
    else if (run.estado === 'corriendo') { t = vivo ? 'ON' : '?'; c = vivo ? '#43A047' : '#C8941E'; titulo = vivo ? 'Corriendo' : 'Se cortó: recargá la pestaña de Flow'; }
    else if (run.estado === 'terminado') { t = 'OK'; c = '#43A047'; titulo = run.msg || 'Terminó'; }
    await chrome.action.setBadgeText({ text: t });
    await chrome.action.setBadgeBackgroundColor({ color: c });
    await chrome.action.setTitle({ title: titulo.slice(0, 250) });
  } catch (e) { /* sin ícono no se rompe nada */ }
}
insignia();
const INTERNAS = new Set(['puente', 'puenteClave', 'nombres', 'bajadas', 'ugcImagen', 'borrador', 'productoSubido', 'navegacion', 'instanciaId', 'otraInstancia', 'ventanaObjetivo', 'ventanasPropias']);   // (0.7.2.24) + las 2 de la ventana propia
chrome.storage.onChanged.addListener((ch, area) => {
  if (area === 'local' && (ch.run || ch.frenoCuenta)) { insignia(); cuidarDescarte(); }   // (0.7.2.13) + autoDiscardable
  if (area === 'local' && Object.keys(ch).some((k) => !INTERNAS.has(k))) { sucio = true; empujarPronto(); }
});
chrome.alarms.onAlarm.addListener((a) => { if (a.name === 'puente') tickPuente(); });

// ---------------------------------------------------------------- (27-10 v2g) RECARGAR la extensión y SUBIR archivos
const SWID = Math.random().toString(36).slice(2, 10);   // este arranque del service worker (la recarga lo cambia)
let recargaProg = null;
function recargarYa() {
  clearTimeout(recargaProg);
  recargaProg = null;
  try { chrome.runtime.reload(); } catch (e) { /* sin reload: queda «pedida» y vence sola a los 120 s */ }
}
// las pestañas de Flow con el content script viejo (huérfano tras la recarga): las de un proyecto + la de la corrida
async function pestanasFlow() {
  const out = new Map();
  for (const t of await chrome.tabs.query({ url: CF.URLS_PROYECTO }).catch(() => [])) out.set(t.id, t);   // (0.7.0) + /u/N/project/<id>
  const { run } = await S.get('run');
  if (run && run.tabId && !out.has(run.tabId)) {
    const t = await chrome.tabs.get(run.tabId).catch(() => null);
    if (t && /^https:\/\/flow\.google\.com\//.test(t.url || '')) out.set(t.id, t);
  }
  return [...out.values()];
}
// en vuelo = lo del storage (CF.ocupado) + lo que la pestaña tiene en memoria (preparando un envío, tu mano, bajando, subiendo)
async function ocupadoAhora() {
  const m = CF.ocupado(await S.get(CF.CLAVES_OCUPADO));
  for (const t of await pestanasFlow()) {
    const r = await Promise.race([aTab(t.id, { tipo: 'ocupado' }), new Promise((ok) => setTimeout(() => ok(null), 3000))]);
    if (r && r.ok && Array.isArray(r.motivos)) m.push(...r.motivos);
  }
  return [...new Set(m)];
}
async function traerArchivo(ruta) {
  await configPuente();
  try {
    const r = await pedir('/api/archivo', { ruta: String(ruta || '') }, 30000);
    if (r.status === 409) { await otraInstancia(r); return { ok: false, error: r.d.error || 'otra Cola Flow conectada' }; }
    if (r.status !== 200 || !r.d.b64) return { ok: false, error: 'el puente no lo dio (' + r.status + '): ' + (r.d.error || 'sin archivo') };
    return { ok: true, nombre: r.d.nombre, mime: r.d.mime || 'image/png', b64: r.d.b64, bytes: r.d.bytes || null };
  } catch (e) {
    return { ok: false, error: 'puente apagado (python scripts/flow/puente_flow.py prender)' };
  }
}
// al arrancar DESPUÉS de una recarga pedida: F5 de las pestañas de Flow, «hecha» para el puente (27-10 v2j: Empezar/Seguir también por el puente)
async function trasRecarga() {
  const hizo = await enSerie(async () => {
    const { recarga, run, cola, frenoCuenta } = await S.get(['recarga', 'run', 'cola', 'frenoCuenta']);
    if (!recarga || recarga.estado !== 'pedida' || recarga.sw === SWID) return false;
    if (Date.now() - (recarga.t || 0) > 120e3) { await S.set({ recarga: { ...recarga, estado: 'vencida' } }); return false; }
    const version = chrome.runtime.getManifest().version;
    // (27-10 v2j, Leandro) tras la recarga Seguir/Empezar los toca Claude por el puente (o vos en el panel): ya no es sólo panel
    // (una pausa sólo-panel que ya estaba —la Pausa de Leandro, rechazos— se conserva: no se toca run; `estado` dice «Última recarga»)
    void run; void cola;
    await S.set({ recarga: { ...recarga, estado: 'recargando', sw: SWID } });
    let n = 0;
    if (!frenoCuenta) for (const t of await pestanasFlow()) { await chrome.tabs.reload(t.id).then(() => n++, () => {}); }   // con freno de cuenta, ni un F5
    await S.set({ recarga: { ...recarga, estado: 'hecha', sw: SWID, hecha: { hora: CF.hora(), version, pestanas: n } } });
    return true;
  }).catch(() => false);
  if (hizo) { proximo = 0; tickPuente(); }
}
trasRecarga();
