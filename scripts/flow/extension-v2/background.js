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
chrome.runtime.onStartup.addListener(() => { panelAlClic(); alarma(); });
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
chrome.downloads.onDeterminingFilename.addListener((item, suggest) => {
  if (item.byExtensionId === chrome.runtime.id) { suggest(); return; }   // nuestro manifiesto: ya trae nombre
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
      bajadas[e.name] = { estado: 'listo', ok: true, archivo: dir + base, t: Date.now() };   // relativo a Descargas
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
function avisar(m) {
  return chrome.notifications.create('colaflow-' + (m.clave || 'aviso'), {
    type: 'basic', iconUrl: ICONO, title: m.titulo || 'Cola Flow', message: String(m.texto || '').slice(0, 300),
    priority: 2, requireInteraction: m.clave !== 'terminado',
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
    case 'nombre': await encolar(msg.name, msg.tipo === 'imagen' ? 'imagen' : 'video'); return { ok: true };
    case 'olvidar': await olvidar(msg.name); return { ok: true };
    case 'mayorK': return { ok: true, k: await mayorK(msg.id) };
    case 'json': {
      const url = 'data:application/json;charset=utf-8,' + encodeURIComponent(JSON.stringify(msg.data, null, 1));
      const id = await chrome.downloads.download({ url, filename: msg.path, conflictAction: 'overwrite', saveAs: false });
      return { ok: true, id };
    }
    case 'selectores': return { ok: true, data: await selectores() };
    case 'archivo': return traerArchivo(msg.ruta);   // (27-10 v2g) una imagen del disco, por el puente (lista blanca + clave)
    case 'avisar': await avisar(msg); empujarPronto(); return { ok: true };
    default: return { ok: false, error: 'mensaje desconocido: ' + msg.type };
  }
}
chrome.runtime.onMessage.addListener((msg, sender, responder) => {
  if (!msg) return false;
  if (msg.type === 'tick') { tickPuente(); responder({ ok: true }); return false; }
  if (msg.type === 'puente_ya') { proximo = 0; tickPuente().then(() => responder({ ok: true })); return true; }
  if (msg.type === 'orden' && !sender.tab) {   // el panel: las mismas órdenes que el puente (misma pestaña, misma lógica)
    ejecutar({ accion: msg.tipo, datos: msg, origen: 'panel' }).then(responder, (e) => responder({ ok: false, error: String((e && e.message) || e) }));
    return true;
  }
  if (!sender.tab) return false;
  manejar(msg, sender).then(responder, (e) => responder({ ok: false, error: String((e && e.message) || e) }));
  return true;
});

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
async function configPuente() {
  if (puLeido) return PU;
  try { PU = { ...PU, ...((await (await fetch(chrome.runtime.getURL('selectores-v2.json'))).json()).puente || {}) }; } catch (e) { /* default */ }
  puLeido = true;
  return PU;
}
async function pedir(path, body, ms) {
  const { puenteClave } = await S.get('puenteClave');
  const h = { 'Content-Type': 'application/json' };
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
      const r = await pedir('/api/emparejar', { extension: chrome.runtime.id });
      if (r.status === 200 && r.d.clave) { await S.set({ puenteClave: r.d.clave }); puenteClave = r.d.clave; }
      else { await marcarPuente(false, r.d.error || 'sin clave: pegala en Avanzado'); proximo = Date.now() + PU.reintento_s * 1000; return; }
    }
    const r = await pedir('/api/pendientes');
    if (r.status === 401 || r.status === 403) {   // cambió la clave del puente: se vuelve a emparejar
      await S.remove('puenteClave');
      await marcarPuente(false, 'clave vieja: me vuelvo a emparejar');
      return;
    }
    if (r.status !== 200) throw new Error('HTTP ' + r.status);
    await marcarPuente(true);
    const tareas = r.d.tareas || [];
    for (const t of tareas) {
      let res;
      // origen FORZADO: lo que manda el puente nunca pasa por «panel» (aunque la tarea lo diga)
      try { res = await ejecutar({ accion: t.accion, datos: t.datos, origen: 'puente', task: t.task_id }); } catch (e) { res = { ok: false, error: String((e && e.message) || e) }; }
      res = res || { ok: false, error: 'sin respuesta' };
      await pedir('/api/resultado', { task_id: t.task_id, ok: !!res.ok, error: res.ok ? null : res.error || 'falló', datos: res });
    }
    if (tareas.length || sucio || Date.now() - ultimoEmpuje > 10e3) await empujar();
    if (recargaProg) recargarYa();   // (27-10 v2g) el resultado y la foto ya salieron: ahora sí se recarga
  } catch (e) {
    await marcarPuente(false, 'apagado');
    proximo = Date.now() + PU.reintento_s * 1000;
  } finally {
    enCurso = false;
  }
}
async function pestana() {
  const { run } = await S.get('run');
  if (run && run.tabId && CF.vivo(run)) {
    const t = await chrome.tabs.get(run.tabId).catch(() => null);
    if (t) return t.id;
  }
  const flows = await chrome.tabs.query({ url: 'https://flow.google.com/project/*' });
  if (flows.length === 1) return flows[0].id;
  const act = flows.find((t) => t.active);
  return act ? act.id : null;
}
async function aTab(tab, cmd) {
  try {
    // 26-10 v2c: «type» al FINAL — la orden del panel trae type:'orden' y pisaba 'cmd' (Reintentar en pausa no llegaba)
    const r = await chrome.tabs.sendMessage(tab, { ...cmd, type: 'cmd' });
    return r || { ok: false, error: 'Flow no contestó' };
  } catch (e) {
    return { ok: false, error: 'Recargá la pestaña de Flow (la extensión no está adentro)' };
  }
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
        const toca = ['a_la_vez', 'pausa_envio', 'pausa_accion', 'modelo_imagen', 'modelo_video', 'producto', 'bajar_videos'].filter((k) => d[k] !== undefined);
        const { run } = await S.get('run');
        if (toca.length && CF.corriendo(run)) return { ok: false, error: 'Con la corrida en marcha ' + toca.join(', ') + ' lo cambia sólo Leandro, desde el panel' };
        // piso a las pausas que pone el PUENTE (antes de Empezar): 0 s entre envíos/acciones apura la cuenta; bajar de ahí lo hace Leandro, en el panel
        const piso = (r, min) => (Array.isArray(r) && r.length === 2 ? r.map((x) => (Number.isFinite(+x) ? Math.max(+x, min) : x)) : r);
        return CF.ajustarCfg(S, { ...d, ...(d.pausa_envio !== undefined ? { pausa_envio: piso(d.pausa_envio, 4) } : {}), ...(d.pausa_accion !== undefined ? { pausa_accion: piso(d.pausa_accion, 0.8) } : {}) });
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
    case 'alternar': {
      const { run, prog = {}, frenoCuenta } = await S.get(['run', 'prog', 'frenoCuenta']);
      const origen = t.origen === 'panel' ? 'panel' : 'puente';
      const p = prog[d.item] || {};
      // (lente pausa) también el «dudoso en potencia»: salió, no se vio llegar y la recarga todavía no lo marcó
      const dudoso = p.estado === 'dudoso' || (!CF.SALTEAR.includes(p.estado) && CF.sinCompletar(p) && CF.sinCompletar(p) !== 'está generando');
      if (origen !== 'panel' && dudoso && frenoCuenta) return { ok: false, error: d.item + ': dudoso con un FRENO DE CUENTA puesto (' + frenoCuenta.motivo + '): no lo toco; sigue Leandro, desde el panel' };
      if (origen !== 'panel' && p.rechazo) return { ok: false, error: 'Flow lo rechazó: lo reintenta o saltea Leandro desde el panel (mirá Flow)' };
      const tab = CF.corriendo(run) || (origen !== 'panel' && dudoso) ? await pestana() : null;
      if (tab) return aTab(tab, { tipo: 'alternar', item: d.item, origen });
      const r = await CF.alternar(S, d.item, origen);
      if (r && r.ok && r.era_dudoso && origen !== 'panel') await CF.anotar(S, 'Dudoso ' + d.item + ' salteado (Claude, puente)');
      return r;
    }
    // «Claude elige» (Leandro 26-10): APAGADO por defecto; lo prende o apaga SÓLO Leandro, desde el panel
    case 'claude_elige': {
      if (t.origen !== 'panel') return { ok: false, error: 'Claude elige: sólo se cambia desde el panel (Leandro)' };
      await S.set({ claudeElige: !!d.si });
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
        if (frenoCuenta || run.soloPanel) return { ok: false, error: 'Frenó por: ' + (frenoCuenta ? frenoCuenta.motivo + ' — «' + String(frenoCuenta.texto || '').slice(0, 120) + '»' : run.soloPanel) + '. Sólo Leandro puede seguir, desde el panel' };
      }
      // elegir por el puente (Claude) sólo con «Claude elige» prendido; el número del panel y el ❤ en Flow, siempre.
      // (27-10 v2j) `elegir --de-leandro`: la elección de LEANDRO que Claude pasa del chat («P02 la 2») = el número del panel
      if (t.accion === 'elegir' && origen !== 'panel' && d.de_leandro !== true && !(await S.get('claudeElige')).claudeElige) return { ok: false, error: 'Claude elige: apagado en el panel' };
      const tab = await pestana();
      if (!tab) {
        if (t.accion === 'frenar') { const { run = {} } = await S.get('run'); await S.set({ run: { ...run, estado: 'frenado', msg: '' } }); return { ok: true }; }
        return { ok: false, error: 'No hay una pestaña de Flow abierta (abrí el proyecto y dejala al frente)' };
      }
      return aTab(tab, { tipo: t.accion, item: d.item, n: d.n, origen, ...(t.accion === 'elegir' && d.de_leandro === true ? { de_leandro: true } : {}) });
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
async function foto() {
  const todo = await S.get(['cola', 'prog', 'run', 'log', 'cfg', 'opciones', 'resumen', 'puente', 'frenoCuenta', 'claudeElige', ...CF.CLAVES_OCUPADO]);
  const { cola, prog = {}, run = {}, log = [], cfg = {}, opciones, resumen, puente, frenoCuenta, claudeElige, recarga } = todo;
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
      // (27-10 v2i) qué pasa en Flow con el ítem, en palabras: `estado` y el panel nunca muestran un «en curso» pelado
      vuelo: CF.vueloDe(p), estado_texto: CF.estadoTexto(p, it), fin: p.estado === 'hecho' ? CF.finDe(p) : null,
      // (0.6.1 v2q) listo en Flow sin bajar (los baja Leandro): cuántos videos + las huellas de sus tarjetas (sin URLs)
      en_flow: p.en_flow ? { n: p.en_flow.n || 0, tarjetas: (p.en_flow.tarjetas || []).slice(0, 12), favorito: p.en_flow.favorito || null, t: p.en_flow.t || null } : null,
    };
  });
  return {
    version: chrome.runtime.getManifest().version, t: CF.hora(),
    lista: cola ? { origen: cola.origen, tanda: cola.tanda || null, corrida: cola.corrida || null, items: cola.items.length, pieza: cfg.filtroPieza || '' } : null,
    run: { ...run, cortado: ['corriendo', 'espera'].includes(run.estado) && !CF.vivo(run) },
    cfg: { aLaVez: cfg.aLaVez || null, pausaEnvio: cfg.pausaEnvio || null, pausaAccion: cfg.pausaAccion || null, modeloImagen: cfg.modeloImagen || null, modeloVideo: CF.MODELO_VIDEO /* (0.6.0 v2r) FIJO: cfg.modeloVideo viejo se ignora */, producto: cfg.producto || 'auto', avisos: cfg.avisos !== false, bajarVideos: cfg.bajarVideos === true /* (0.6.1 v2q) */ },
    items, opciones: opciones || null,
    necesita_mano: run.estado === 'espera' && run.mano ? run.msg : null,
    freno_cuenta: frenoCuenta || null, solo_panel: run.soloPanel || null, claude_elige: !!claudeElige,
    resumen: resumen || null, log: log.slice(-30), puente: puente || null,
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
const INTERNAS = new Set(['puente', 'puenteClave', 'nombres', 'bajadas', 'ugcImagen', 'borrador', 'productoSubido']);
chrome.storage.onChanged.addListener((ch, area) => {
  if (area === 'local' && (ch.run || ch.frenoCuenta)) insignia();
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
  for (const t of await chrome.tabs.query({ url: 'https://flow.google.com/project/*' }).catch(() => [])) out.set(t.id, t);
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
