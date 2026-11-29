// ---------------- escenarios v2l (27-10, cola-flow-v2n): la 0.6.0 «control total» desde el puente — mirar (texto del DOM),
// captura (JPEG por el depurador), pestanas / f5 / enfocar / abrir (sólo flow.google.com), huellas SHA-256 en la foto,
// content huérfano callado y el modelo de video FIJO «Veo 3.1 - Lite [Lower Priority]». Mismo arnés (arnes_v2c.js) con
// tres parches de acá: la instancia carga también mirar.js · tabs.sendMessage llega a TODOS los listeners (mirar.js es
// el 2.º) · el SW tiene pestañas con url/título, depurador con Page.*, crypto y fetch de sus archivos (huellas).
// Se corren con maqueta_v2l.js; prefijo «v2l-». Escenario en FALLA = hallazgo abierto.
// «v2l-limite-postfusion»: en la base 0.4.0 un aviso de LÍMITE es señal de cuenta (= desafío para mirar); con la 0.5.0
// fusionada (señalAviso) es «límite (espera)». (0.6.0 v2r) ya fusionada → está en la lista de maqueta_v2l.js.
const SRC_MIRAR = fs.existsSync(EXT + 'mirar.js') ? fs.readFileSync(EXT + 'mirar.js', 'utf8') : '';   // sin mirar.js (una base vieja): sólo para ver que el escenario la AGARRA
const JPG_B64 = Buffer.from([0xff, 0xd8, 0xff, 0xe0, 0, 16, 0x4a, 0x46, 0x49, 0x46, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0xff, 0xd9]).toString('base64');
const DESAFIO_TXT = 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.';
const LIMITE_TXT = 'Has alcanzado tu límite de uso. Vuelve a intentarlo más tarde.';
const LP = () => CF.MODELO_VIDEO;
// (0.7.1 parte B) la MÁS BARATA sin LP: es = Lite (10 puntos; esa Flow no trae Omni) · es-419 = Omni 1.1 Flash 360p (V.costoDe:
// 4 s → 4 · 8 s → 6 créditos), más barata que Lite 10
const baratoSinLP = (dur) => {
  if (!L.nueva) return { modelo: 'Veo 3.1 - Lite', costo: 10, txt: 'Veo 3.1 - Lite · 10 puntos', re: /🎬 video .*Veo 3\.1 - Lite · 10 puntos/ };
  const c = V.costoDe('Omni 1.1 Flash', '360p', dur);
  return { modelo: 'Omni 1.1 Flash', costo: c, txt: 'Omni 1.1 Flash 360p · ' + c + ' ' + L.unidad, re: new RegExp('🎬 video .*Omni 1\\.1 Flash 360p · ' + c + ' ' + L.unidad) };
};
// (0.7.2.24) la 9 vive en OTRA ventana (la 2, de Leandro): la ventana 1 es la PROPIA de Cola Flow con su única pestaña, la 7
const TABS_EXTRA = [{ id: 9, windowId: 2, active: false, url: 'https://www.google.com/search?q=secreto9', title: 'secreto9 - Buscar con Google' }];
const CREADAS = [];      // chrome.tabs.create
const ENFOCADAS = [];    // chrome.tabs.update(…, {active: true})
let CAPTURA_MUDA = false;   // (0.7.2.34) getLayoutMetrics que nunca contesta (la GPU de Brave colgada, en vivo 23-11)
const DBGL = [];        // attach / detach / Page.* del depurador (0.7.2.13: DBGL; DBG es del arnés desde la revisión B6 y el choque no dejaba cargar la maqueta)
const SIN_ATRAPAR = [];  // (huérfano) rechazos y errores que NADIE atajó en la página
const ANTES = {};        // lo que un escenario necesita ANTES de arrancar el SW y el content script
const CALLADAS = new Set();   // (0.6.1 G3) pestañas extra cuyo content script no contesta (descartada o huérfana); vacío = como siempre
const F5_CALLADAS = [];       // F5 pedidos a esas pestañas (no recargan la página de la maqueta)
const VENTANAS = [];          // (17-11, HERRAMIENTA I) chrome.windows.create (lo que se pidió: url, focused, type)
const CERRADAS = [];          // (17-11) chrome.tabs.remove
const NORMALES = [{ id: 1, type: 'normal' }];   // (17-11) las ventanas normales del perfil (vacío = ninguna: abrir crea una)
const WUPD = [];              // (0.7.2.24) chrome.windows.update (mover / enfocar una ventana: nunca la de otro)
const LUGARES = {};           // (0.7.2.24) bounds pedidos a windows.create, por id de ventana (windows.get los devuelve)
let TAB7_VENTANA = 1;         // (0.7.2.24) la ventana de la pestaña 7 (la página): windows.create({tabId: 7}) la muda
const MOVIDAS = [];           // (29-11) chrome.tabs.move (a la ventana propia que ya había)

// ---- parche 1: la instancia carga mirar.js después de content.js (mismo «mundo aislado», mismo chrome)
const nuevaInstancia0 = nuevaInstancia;
nuevaInstancia = function () {   // eslint-disable-line no-func-assign
  const C = nuevaInstancia0();
  delete W.__colaFlowMirar;
  if (SRC_MIRAR) W.eval('(function (chrome, setTimeout, setInterval, clearTimeout, clearInterval) {\n' + SRC_MIRAR + '\n})(window.__chromeInst, window.__tInst.setTimeout, window.__tInst.setInterval, window.__tInst.clearTimeout, window.__tInst.clearInterval);');
  return C;
};
// ---- parche 2: tabs.sendMessage → TODOS los listeners de la instancia (como Chrome: el primero que contesta gana)
aContenido = function (msg) {   // eslint-disable-line no-func-assign
  const I = INST.actual;
  if (!I || I.muerta || !I.onMsg.length) return Promise.reject(new Error('Could not establish connection. Receiving end does not exist.'));
  return new Promise((res) => {
    let done = false;
    let espera = false;
    const cb = (x) => { if (!done) { done = true; res(x); } };
    for (const f of [...I.onMsg]) {
      let r;
      try { r = f(msg, {}, cb); } catch (e) { NOTAS.push(seg() + ' listener roto: ' + e.message); }
      if (r === true) espera = true;
    }
    if (!espera && !done) res(undefined);
  });
};
// ---- parche 3: el SW con pestañas de verdad (url + título), depurador con Page.*, crypto y fetch de sus archivos
const globRx = (g) => new RegExp('^' + String(g).replace(/[.+?^${}()|[\]\\]/g, '\\$&').replace(/\*/g, '.*') + '$');
const tab7 = () => ({ id: 7, windowId: TAB7_VENTANA, active: true, url: W.location.href, title: d.title || 'Google Flow' });
const todasTabs = () => [tab7(), ...TABS_EXTRA.map(clone)];
function parcharSW(C) {
  const ch = C.ctx.chrome;
  ch.tabs.query = async (q = {}) => todasTabs().filter((t) => (!q.url || [].concat(q.url).some((u) => globRx(u).test(t.url))) && (q.active === undefined || t.active === q.active)
    && (q.windowId === undefined || t.windowId === q.windowId));
  ch.tabs.get = async (id) => { const t = todasTabs().find((x) => x.id === id); if (!t) throw new Error('No tab with id: ' + id + '.'); return t; };
  ch.tabs.create = async (o) => { const t = { id: 100 + CREADAS.length, windowId: 1, active: !!o.active, url: o.url, title: '' }; CREADAS.push(clone(t)); TABS_EXTRA.push(t); return t; };
  ch.tabs.update = async (id, o) => { if (o && o.active) ENFOCADAS.push(id); return ch.tabs.get(id); };
  const sm0 = ch.tabs.sendMessage, rl0 = ch.tabs.reload;   // (0.6.1 G3) una pestaña CALLADA no contesta (como en Chrome) y su F5 se anota
  ch.tabs.sendMessage = (id, msg) => (CALLADAS.has(id) ? Promise.reject(new Error('Could not establish connection. Receiving end does not exist.')) : sm0(id, msg));
  ch.tabs.reload = async (id) => { if (CALLADAS.has(id)) { F5_CALLADAS.push(id); return; } return rl0(id); };
  // (17-11, HERRAMIENTA I) ventanas: getAll (las normales) · create (con su pestaña) · tabs.remove (sólo las extra: la 7 es la página)
  ch.windows.getAll = async () => NORMALES.map(clone);
  // (0.7.2.24) create con url = ventana nueva con su pestaña (200+) · con tabId = MUDA esa pestaña (mismo id, sin recargar)
  ch.windows.create = async (o) => {
    const id = 50 + VENTANAS.length;
    let t = null;
    if (o.tabId !== undefined) {
      if (o.tabId === 7) { TAB7_VENTANA = id; t = tab7(); }
      else { t = TABS_EXTRA.find((x) => x.id === o.tabId); if (!t) throw new Error('No tab with id: ' + o.tabId + '.'); t.windowId = id; }
    } else { t = { id: 200 + VENTANAS.length, windowId: id, active: true, url: o.url, title: '' }; TABS_EXTRA.push(t); }
    VENTANAS.push(clone(o));
    if (['left', 'top', 'width', 'height'].every((k) => Number.isFinite(o[k]))) LUGARES[id] = { left: o.left, top: o.top, width: o.width, height: o.height };
    return { id, focused: !!o.focused, type: 'normal', tabs: [clone(t)] };
  };
  ch.windows.get = async (id) => {   // existe mientras tenga alguna pestaña (como Chrome: la última que se va la cierra)
    if (!todasTabs().some((t) => t.windowId === id)) throw new Error('No window with id: ' + id + '.');
    return { id, ...(LUGARES[id] || { left: 0, top: 0, width: 1600, height: 900 }), state: 'normal', focused: false, type: 'normal' };
  };
  const wu0 = ch.windows.update;
  ch.windows.update = async (id, o) => { WUPD.push([id, clone(o)]); return wu0 ? wu0(id, o) : {}; };
  // (29-11) tabs.move a otra ventana (mismo id, sin recargar): la 7 es la página
  ch.tabs.move = async (id, o) => {
    MOVIDAS.push([id, clone(o)]);
    if (id === 7) TAB7_VENTANA = o.windowId;
    else { const t = TABS_EXTRA.find((x) => x.id === id); if (!t) throw new Error('No tab with id: ' + id + '.'); t.windowId = o.windowId; }
    return ch.tabs.get(id);
  };
  ch.tabs.remove = async (id) => {
    const k = TABS_EXTRA.findIndex((x) => x.id === id);
    if (k < 0) throw new Error('No tab with id: ' + id + '.');
    TABS_EXTRA.splice(k, 1);
    CERRADAS.push(id);
  };
  const dbg = ch.debugger;
  const at0 = dbg.attach, de0 = dbg.detach, sc0 = dbg.sendCommand;
  dbg.attach = async (t, v) => { DBGL.push('attach:' + t.tabId); return at0(t, v); };
  dbg.detach = async (t) => { DBGL.push('detach:' + t.tabId); return de0(t); };
  dbg.sendCommand = async (t, m, p) => {
    if (m === 'Page.getLayoutMetrics' && CAPTURA_MUDA) { DBGL.push(m + ':muda'); return new Promise(() => {}); }   // (0.7.2.34) GPU colgada
    if (m === 'Page.getLayoutMetrics') { DBGL.push(m); return { cssVisualViewport: { clientWidth: 1600, clientHeight: 900, pageX: 0, pageY: 0 }, visualViewport: { clientWidth: 1600, clientHeight: 900 } }; }
    if (m === 'Page.captureScreenshot') { DBGL.push(m + ':' + JSON.stringify(p)); return { data: JPG_B64 }; }
    return sc0(t, m, p);
  };
  C.ctx.crypto = crypto.webcrypto;
  C.ctx.URLSearchParams = URLSearchParams;   // (17-11) CF.urlFlow en el SW (abrir sin url); el SW de Chrome la tiene, el ctx del arnés no
  const f0 = C.ctx.fetch;
  C.ctx.fetch = (url, opts) => {
    const u = String(url);
    if (!u.startsWith('ext://')) return f0(url, opts);
    const f = u.slice(6);
    if (!/^[\w.-]+$/.test(f) || !fs.existsSync(EXT + f)) return Promise.resolve({ ok: false, status: 404, arrayBuffer: async () => new ArrayBuffer(0) });
    const b = fs.readFileSync(EXT + f);
    const ab = async () => b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength);
    if (/^selectores(-v2)?\.json$/.test(f)) return f0(url, opts).then((r) => ({ ...r, arrayBuffer: ab }));   // json() = el de la maqueta (V2J)
    return Promise.resolve({ ok: true, status: 200, arrayBuffer: ab, text: async () => b.toString('utf8') });
  };
}
const arrancarSW0 = arrancarSW;
arrancarSW = function () { const C = arrancarSW0(); parcharSW(C); return C; };   // eslint-disable-line no-func-assign

// ---- ayudas
const logTiene = (re) => (store.log || []).some((l) => re.test(l));
function tarjeta(html) { const t = d.createElement('div'); t.className = 'tile'; t.innerHTML = html; $('#grilla').prepend(t); return t; }
async function mirarTxt(que, datos) {
  const r = await puente('mirar', datos);
  chequeo(r && r.ok && typeof r.texto === 'string', que + ': mirar no anduvo: ' + JSON.stringify(r).slice(0, 300));
  return (r && r.texto) || '';
}
const dice = (txt, re, que) => chequeo(re.test(txt), que + ': mirar no dice ' + re + ' →\n' + txt.slice(0, 1600));
const adjunta = (id) => vm.runInContext('adjuntas.has(' + Number(id) + ')', SW.actual.ctx);
async function rechaza(acc, datos, re, que) {
  const r = await puente(acc, datos);
  chequeo(r && !r.ok, que + ': ' + acc + ' ' + JSON.stringify(datos || {}) + ' NO se rechazó: ' + JSON.stringify(r).slice(0, 300));
  if (re) chequeo(r && re.test(r.error || ''), que + ': ' + acc + ': el motivo no dice ' + re + ': ' + JSON.stringify(r && r.error));
  return r || {};
}
const nadaActuo = (que, f50) => {
  chequeo(RECARGAS.f5.length === f50, que + ': hubo F5: ' + JSON.stringify(RECARGAS.f5));
  chequeo(!CREADAS.length, que + ': se abrió una pestaña: ' + JSON.stringify(CREADAS));
  chequeo(!ENFOCADAS.length, que + ': se enfocó una pestaña: ' + JSON.stringify(ENFOCADAS));
};
const videos = () => ENVIOS.filter((e) => e.video);
const todosLP = (que) => { const m = videos().filter((e) => e.modelo !== LP()); chequeo(!m.length, que + ': video(s) con OTRO modelo: ' + m.map((e) => e.g + ':' + e.modelo).join(', ')); };
function sinRastros(txt, que) {   // nada de query strings, firmas ni medios
  for (const re of [/token/i, /Signature/, /SECRETO\d/, /SIG\d/, /flow-content/i, /authuser/, /secreto9/, /#frag/]) chequeo(!re.test(txt), que + ': sale ' + re + ' →\n' + txt.slice(0, 1600));
}

const E = {
  async 'v2l-mirar-tarjetas'() {   // texto ≤ 60 renglones: generando / error / ❤ / video / costo / desafío; mirar no toca NADA
    for (let k = 0; k < 40; k++) tarjeta(`<img data-media-id="x${k}" src="https://flow.google.com/asb/x${k}=s512" alt="Generated image"><button aria-label="${L.favNo}">favorite_border</button><button aria-label="Más opciones">more</button>`);
    tarjeta(`<flow-video-tile><video src="https://flow.google.com/asb/vid1=s512"></video></flow-video-tile><button aria-label="${L.favNo}">favorite_border</button><button aria-label="Más opciones">more</button>`);
    tarjeta(`<img data-media-id="fav1" src="https://flow.google.com/asb/fav1=s512" alt="Generated image"><button aria-label="${L.favSi}">favorite</button><button aria-label="Más opciones">more</button>`);
    tarjeta(`<span>${RECHAZO_TXT}</span><button aria-label="Más opciones">more</button>`);
    tarjeta('<span>57 %</span><button aria-label="Más opciones">more</button>');
    // (0.7.0) en la Flow es-419 el costo vive DENTRO del panel de ajustes: lo abre la MAQUETA (como lo tendría abierto Leandro)
    // ANTES de la foto de la página; mirar sigue sin tocar nada. Con el panel cerrado dice «SIN TEXTO de costo» (v2l-abrir)
    if (L.nueva) $('#aj').hidden = false;
    await esperar(800);
    const c0 = CLICS.length, t0 = TECLAS.length, html0 = d.body.innerHTML;
    const r = await puente('mirar');
    const txt = (r && r.texto) || '';
    chequeo(r && r.ok && r.pestana === 7, 'mirar: ' + JSON.stringify(r).slice(0, 300));
    const ren = txt.split('\n');
    chequeo(ren.length <= 60 && r.renglones === ren.length, 'renglones ' + ren.length + ' (≤ 60) · dice ' + (r && r.renglones));
    dice(txt, /generando 57 %/, 'en curso');
    dice(txt, /error «No se pudo generar/, 'error');
    dice(txt, /lista ❤/, 'favorito');
    dice(txt, /^\s+\d+ video\s/m, 'video');
    dice(txt, new RegExp('costo 0 ' + L.unidad), 'costo');   // (0.7.0) la palabra de Flow: puntos / créditos
    dice(txt, /Desafío: no/, 'desafío');
    dice(txt, /Tarjetas: 46 \(1 generando · 44 listas · 1 con error · 1 ❤\) — muestro 30/, 'cuenta de tarjetas');
    chequeo(r.desafio === false && r.costo === 0, 'mirar.desafio/costo: ' + r.desafio + ' / ' + r.costo);
    await esperar(600);
    chequeo(CLICS.length === c0 && TECLAS.length === t0, 'mirar hizo ' + (CLICS.length - c0) + ' clic(s) / ' + (TECLAS.length - t0) + ' tecla(s)');
    chequeo(d.body.innerHTML === html0, 'mirar cambió la página');
    chequeo(!ENVIOS.length, 'envíos ' + ENVIOS.length);
    const p = await puente('pestanas');
    chequeo(p && p.ok && p.pestanas.length === 1 && p.pestanas[0].id === 7 && p.pestanas[0].proyecto === '25c52755-2314-493b-8349-f910aa55fc9d', 'pestanas (sólo Flow): ' + JSON.stringify(p).slice(0, 300));
    return ren.length + ' renglones · ' + ren[1].slice(0, 90);
  },
  async 'v2l-mirar-corrida'() {   // mientras genera: la cola CORRE acá, el id del ítem + el prompt; captura con el depurador ya adjunto no lo suelta
    await cargar({ broll: 1 });
    FLOW.alEnviar = (g) => (g === 1 ? { dura: 14000 } : null);
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 40e3, '1 envío');
    await esperar(2500);
    const it = items()[0];
    const txt = await mirarTxt('corriendo');
    dice(txt, /la cola CORRE acá/, 'corriendo');
    dice(txt, /generando 12 %/, 'generando');
    chequeo(txt.includes(it.id.slice(0, 30)), 'mirar no nombra el ítem ' + it.id + ' →\n' + txt.slice(0, 1200));
    chequeo(txt.includes(it.prompt_imagen.slice(0, 30)), 'mirar no trae el prompt →\n' + txt.slice(0, 1200));
    const ya = adjunta(7);
    const nd = DBGL.filter((x) => x === 'detach:7').length;
    const c = await puente('captura');
    chequeo(c && c.ok && c.jpg_b64 === JPG_B64 && c.ancho <= 1280, 'captura en la corrida: ' + JSON.stringify(c).slice(0, 200));
    chequeo(!ya || DBGL.filter((x) => x === 'detach:7').length === nd, 'captura SOLTÓ el depurador que la corrida tenía adjunto');
    chequeo(adjunta(7) === ya, 'adjuntas(7) antes ' + ya + ' / después ' + adjunta(7));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    verdadOk();
    return 'adjunto ' + ya + ' · ' + txt.split('\n').filter((l) => /CORRE|generando/.test(l)).join(' | ').slice(0, 160);
  },
  async 'v2l-desafio'() {   // desafío a la vista: mirar «Desafío: SÍ», captura y pestanas andan; f5 / enfocar / abrir NUNCA (ni --forzar)
    await cargar({ ugc: 1 });
    const a = aviso('alertdialog', DESAFIO_TXT);
    await esperar(1200);
    const txt = await mirarTxt('desafío');
    dice(txt, /Desafío: SÍ/, 'desafío');
    chequeo(txt.includes('actividad inusual'), 'mirar no trae el texto del desafío →\n' + txt.slice(0, 800));
    const c = await puente('captura');
    chequeo(c && c.ok && c.jpg_b64 === JPG_B64, 'captura con desafío: ' + JSON.stringify(c).slice(0, 200));
    chequeo(DBGL.includes('attach:7') && DBGL.includes('detach:7'), 'captura sin depurador previo: adjunta y SUELTA (' + DBGL.join(',') + ')');
    const shot = DBGL.find((x) => x.startsWith('Page.captureScreenshot')) || '';
    chequeo(/"format":"jpeg"/.test(shot) && /"quality":70/.test(shot) && /"scale":0\.8/.test(shot) && c.ancho === 1280, 'captura: ' + shot + ' · ancho ' + c.ancho);
    const p = await puente('pestanas');
    chequeo(p && p.ok && p.pestanas.length === 1, 'pestanas con desafío: ' + JSON.stringify(p).slice(0, 200));
    const re = /DESAFÍO|FRENO DE CUENTA/;
    const m = [];
    for (const [acc, dd] of [['f5', {}], ['f5', { forzar: true }], ['f5', { todas: true, forzar: true }], ['enfocar', { pestana: 7 }], ['enfocar', { pestana: 7, forzar: true }], ['abrir', { url: 'https://flow.google.com/project/otro' }], ['abrir', { url: 'https://flow.google.com/', forzar: true }]]) {
      const r = await rechaza(acc, dd, re, 'desafío');
      chequeo(r.traba === true, 'desafío: ' + acc + ' sin traba:true');
      m.push((/DESAFÍO|FRENO/.exec(r.error || '') || ['?'])[0]);
    }
    await esperar(1500);
    nadaActuo('desafío', 0);
    quietoTras(a, 'desafío');
    return 'motivos ' + [...new Set(m)].join('/') + ' · freno de cuenta ' + !!store.frenoCuenta;
  },
  async 'v2l-url-query'() {   // la URL con query sale sin query; título, tarjetas y avisos con medios → «[medio]»
    dom.reconfigure({ url: W.location.href.split(/[?#]/)[0] + '?token=SECRETO1&authuser=0#frag' });
    d.title = 'Proyecto https://flow-content.google/x/y?Signature=SIG2 — Flow';
    TABS_EXTRA.push({ id: 8, windowId: 2, active: false, url: 'https://flow.google.com/?token=SECRETO5#frag', title: 'Flow https://flow-content.google/z?Signature=SIG6' });
    tarjeta('<img data-media-id="med1" src="https://flow-content.google/image/abc?Signature=SIG3&Expires=9" alt="Generated image"><div aria-label="https://flow-content.google/image/abc?Signature=SIG3&amp;Expires=9"></div><button aria-label="Más opciones">more</button>');
    aviso('status', 'Mirá https://flow-content.google/video/abc?Signature=SIG4&Expires=1 o https://flow.google.com/project/p?token=SECRETO4');
    await esperar(1200);
    const r = await puente('mirar');
    const txt = (r && r.texto) || '';
    chequeo(r && r.ok, 'mirar: ' + JSON.stringify(r).slice(0, 200));
    sinRastros(JSON.stringify(r), 'mirar');
    dice(txt, /\[medio\]/, 'medio');
    // (0.7.0) es-419: la pestaña está en /u/0/project/<id> y mirar muestra la ruta TAL CUAL (sin query); la identidad sin /u/N/ es otra cosa
    dice(txt, L.nueva ? /flow\.google\.com\/u\/0\/project\/25c52755-2314-493b-8349-f910aa55fc9d/ : /flow\.google\.com\/project\/25c52755-2314-493b-8349-f910aa55fc9d/, 'ruta sin query');
    dice(txt, /flow\.google\.com\/project\/p\b/, 'aviso con la URL de Flow sin query');
    const p = await puente('pestanas');
    sinRastros(JSON.stringify(p), 'pestanas');
    const ids = ((p && p.pestanas) || []).map((x) => x.id).join();
    chequeo(p && p.ok && ids === '7,8', 'pestanas (sólo Flow: 7 y 8): ' + ids);
    const p8 = ((p && p.pestanas) || []).find((x) => x.id === 8) || {};
    chequeo(p8.ruta === 'https://flow.google.com/' && /\[medio\]/.test(p8.titulo || ''), 'pestaña 8: ' + JSON.stringify(p8));
    const r2 = await puente('mirar', { pestana: 9 });
    chequeo(r2 && !r2.ok && /no es de Flow/.test(r2.error || ''), 'mirar de una pestaña que no es de Flow: ' + JSON.stringify(r2));
    sinRastros(JSON.stringify(r2), 'mirar 9');
    return 'pestañas ' + ids + ' · ' + txt.split('\n')[0].slice(0, 110);
  },
  async 'v2l-f5-en-vuelo'() {   // corriendo: f5 rechazado (en vuelo); --forzar → F5 una vez, con registro; nada se reenvía
    await cargar({ ugc: 2 });
    FLOW.alEnviar = (g) => (g === 1 ? { dura: 15000 } : null);
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 40e3, '1 envío');
    await esperar(1500);
    const [u1] = items();
    let r = await rechaza('f5', {}, /en vuelo/, 'en vuelo');
    chequeo(Array.isArray(r.en_vuelo) && r.en_vuelo.length, 'en_vuelo vacío: ' + JSON.stringify(r));
    await rechaza('f5', { pestana: 7 }, /en vuelo/, 'en vuelo (pestaña 7)');
    await rechaza('f5', { todas: true }, /en vuelo/, 'en vuelo (todas)');
    chequeo(!RECARGAS.f5.length, 'F5 sin --forzar: ' + JSON.stringify(RECARGAS.f5));
    r = await puente('f5', { forzar: true });
    chequeo(r && r.ok && (r.f5 || []).join() === '7' && r.forzado === true, 'f5 --forzar: ' + JSON.stringify(r).slice(0, 300));
    await esperar(1500);
    chequeo(RECARGAS.f5.length === 1 && RECARGAS.f5[0].id === 7, 'F5: ' + JSON.stringify(RECARGAS.f5));
    chequeo(logTiene(/F5 de la pestaña 7 .*\(Claude, puente\).*FORZADO/), 'registro sin «F5 de la pestaña 7 … (Claude, puente) · FORZADO»: ' + (store.log || []).slice(-6).join(' | '));
    const n0 = ENVIOS.length;
    await esperar(40000);
    chequeo(envDe(u1, true) === 1, 'u1 salió ' + envDe(u1, true) + ' veces tras el F5 forzado (1)');
    verdadOk();
    return 'en vuelo «' + String((r && r.f5) || '') + '» · envíos ' + n0 + ' → ' + ENVIOS.length + ' · estado ' + estado() + ' · u1 ' + (prog(u1.id).estado || '?');
  },
  async 'v2l-f5-sin-contestar'() {   // la pestaña no contesta (content viejo): sin poder MIRAR no se actúa sobre ella (0.6.1 F3); abrir (no la toca) va con nota
    const I = INST.actual;
    const ls = I.onMsg.splice(0);
    let r = await puente('mirar');
    chequeo(r && !r.ok && /no contestó/.test(r.error || '') && !/f5 --pestana/.test(r.error || ''), 'mirar sin content (no tiene que recomendar un F5 a ciegas): ' + JSON.stringify(r));
    // (0.6.1 F3, R1) antes: f5 / enfocar sobre una pestaña huérfana iban igual (con una nota): un reCAPTCHA ahí se recargaba a ciegas
    for (const [acc, dd] of [['f5', {}], ['f5', { pestana: 7 }], ['f5', { forzar: true }], ['f5', { todas: true, forzar: true }], ['enfocar', { pestana: 7 }], ['enfocar', { pestana: 7, forzar: true }]]) {
      r = await rechaza(acc, dd, /no pude MIRAR la pestaña 7/, 'sin contestar');
      chequeo(r.traba === true, 'sin contestar: ' + acc + ' ' + JSON.stringify(dd) + ' sin traba:true');
    }
    await esperar(1500);
    nadaActuo('sin contestar', 0);
    r = await puente('abrir', { url: 'https://flow.google.com/project/nuevo' });   // no toca la pestaña 7: va, y dice que no pudo mirarla
    chequeo(r && r.ok && (r.sin_mirar || []).join() === '7' && /no pude mirar/.test(r.nota || ''), 'abrir con una pestaña sin contestar: ' + JSON.stringify(r).slice(0, 300));
    CREADAS.length = 0;
    const iNueva = TABS_EXTRA.findIndex((t) => t.id === r.pestana);   // (0.7.2.24) la nueva vive en su ventana PROPIA (pestana() la elige): se cierra, como antes CREADAS
    if (iNueva >= 0) TABS_EXTRA.splice(iNueva, 1);
    I.onMsg.push(...ls);   // la pestaña vuelve a contestar (Leandro la recargó o el content cargó)
    r = await puente('f5');
    chequeo(r && r.ok && (r.f5 || []).join() === '7' && !(r.sin_mirar || []).length, 'f5 con la pestaña contestando: ' + JSON.stringify(r).slice(0, 300));
    await esperar(1500);
    chequeo(RECARGAS.f5.length === 1, 'F5: ' + JSON.stringify(RECARGAS.f5));
    chequeo(INST.actual !== I && INST.actual.onMsg.length >= 2, 'instancia nueva con content + mirar: ' + (INST.actual === I) + ' · ' + INST.actual.onMsg.length);
    const txt = await mirarTxt('tras el F5');
    dice(txt, /Desafío: no/, 'tras el F5');
    return 'rechazos correctos · f5 con la pestaña contestando';
  },
  async 'v2l-recargar-desafio'() {   // (0.6.1 F3, R1) `recargar` hace F5 de las pestañas de Flow: con un desafío a la vista (sin corrida: no hay freno anotado) o una pestaña sin mirar, NO
    await cargar({ ugc: 1 });
    const a = aviso('alertdialog', DESAFIO_TXT);
    await esperar(1200);
    const txt = await mirarTxt('desafío');
    dice(txt, /Desafío: SÍ/, 'desafío');
    chequeo(!store.frenoCuenta, 'sin corrida no hay freno de cuenta anotado: ' + JSON.stringify(store.frenoCuenta));
    let r = await rechaza('recargar', {}, /DESAFÍO a la vista/, 'desafío');
    chequeo(r.traba === true, 'recargar con desafío sin traba:true: ' + JSON.stringify(r).slice(0, 200));
    await esperar(2500);
    chequeo(RECARGAS.ext.length === 0 && RECARGAS.f5.length === 0, 'recargó con el desafío a la vista: ext ' + RECARGAS.ext.length + ' · f5 ' + RECARGAS.f5.length);
    chequeo(!store.recarga || store.recarga.estado !== 'pedida', 'quedó una recarga «pedida»: ' + JSON.stringify(store.recarga));
    a.el.remove();
    await esperar(800);
    const I = INST.actual;
    const ls = I.onMsg.splice(0);   // sin desafío, pero la pestaña no contesta: tampoco a ciegas
    r = await rechaza('recargar', {}, /no pude MIRAR la pestaña 7/, 'sin contestar');
    chequeo(r.traba === true, 'recargar sin contestar sin traba:true');
    await esperar(2500);
    chequeo(RECARGAS.ext.length === 0 && RECARGAS.f5.length === 0, 'recargó sin poder mirar: ext ' + RECARGAS.ext.length + ' · f5 ' + RECARGAS.f5.length);
    I.onMsg.push(...ls);
    r = await puente('recargar');   // todo claro: recarga + F5 como siempre
    chequeo(r && r.ok && r.recargando, 'recargar sin desafío: ' + JSON.stringify(r).slice(0, 300));
    await hasta(() => store.recarga && store.recarga.estado === 'hecha', 15e3, 'recarga hecha');
    await esperar(1200);
    chequeo(RECARGAS.ext.length === 1 && RECARGAS.f5.length === 1, 'recarga + F5: ext ' + RECARGAS.ext.length + ' · f5 ' + RECARGAS.f5.length);
    return 'rechazos correctos · recarga limpia ext ' + RECARGAS.ext.length + ' · f5 ' + RECARGAS.f5.length;
  },
  async 'v2l-descartada'() {   // (0.6.1 G3, O1 #5) una pestaña de Flow DESCARTADA por Chrome (ahorro de memoria) no contesta: no frena `recargar`
    // ni `f5 --todas` (no muestra nada: ningún desafío a la vista), pero lo que tenga en vuelo lo dice el STORAGE: con un video enviado
    // sin terminar, ni recargar ni su F5. Una HUÉRFANA (cargada, no contesta) sigue frenando (F3 R1)
    await cargar({ ugc: 1 });
    const t11 = { id: 11, windowId: 1, active: false, discarded: true, url: 'https://flow.google.com/project/dormida', title: 'Google Flow' };
    TABS_EXTRA.push(t11);
    CALLADAS.add(11);
    const p0 = clone(store.prog || {});
    const g = { seq: 1, clic: CF.hora(), llegada: CF.hora(), completo: false, n: 0, pedidas: 3 };
    await S.set({ prog: { ...p0, 'zz-dormido': { estado: 'video', fase: 'vid_enviada', g_vid: g } }, run: { ...(store.run || {}), tabId: 11, vivo: 0 } });
    await esperar(300);
    let r = await rechaza('recargar', {}, /en vuelo.*zz-dormido/, 'dormida + video en vuelo');
    r = await rechaza('f5', { pestana: 11 }, /en vuelo.*zz-dormido/, 'dormida + video en vuelo');
    r = await rechaza('f5', { todas: true }, /en vuelo.*zz-dormido/, 'dormida + video en vuelo (--todas)');
    await esperar(1500);
    chequeo(RECARGAS.ext.length === 0 && RECARGAS.f5.length === 0 && !F5_CALLADAS.length, 'actuó con un video en vuelo: ext ' + RECARGAS.ext.length + ' · f5 ' + JSON.stringify(RECARGAS.f5) + ' · dormida ' + F5_CALLADAS.join());
    await S.set({ prog: p0 });
    await esperar(300);
    r = await puente('f5', { todas: true });
    chequeo(r && r.ok && (r.f5 || []).includes(7) && (r.descartadas || []).join() === '11' && !(r.sin_mirar || []).length, 'f5 --todas quieta con una dormida: ' + JSON.stringify(r).slice(0, 300));
    await esperar(1500);
    r = await puente('recargar');
    chequeo(r && r.ok && r.recargando, 'recargar quieta con una pestaña dormida: ' + JSON.stringify(r).slice(0, 300));
    await hasta(() => store.recarga && store.recarga.estado === 'hecha', 15e3, 'recarga hecha');
    await esperar(1500);
    chequeo(RECARGAS.ext.length === 1, 'recarga de la extensión: ' + RECARGAS.ext.length);
    t11.discarded = false;   // la misma pestaña, ahora cargada pero callada (content huérfano): sin mirar no se actúa
    r = await rechaza('recargar', {}, /no pude MIRAR la pestaña 11/, 'huérfana');
    chequeo(r.traba === true, 'huérfana: recargar sin traba:true');
    await esperar(1500);
    chequeo(RECARGAS.ext.length === 1, 'recargó con una huérfana: ' + RECARGAS.ext.length);
    return 'dormida: en vuelo → no · quieta → f5 ' + JSON.stringify(RECARGAS.f5.map((x) => x.id)) + ' + recarga · F5 a la dormida ' + F5_CALLADAS.join() + ' · huérfana → no';
  },
  async 'v2l-f5-freno'() {   // freno de cuenta: f5 / enfocar / abrir NUNCA (ni --forzar); mirar, captura, pestanas sí
    await cargar({ ugc: 1 });
    await S.set({ frenoCuenta: { motivo: 'Flow dice «actividad inusual»', texto: 'Detectamos actividad inusual en tu cuenta.', t: Date.now() } });
    await esperar(800);
    for (const [acc, dd] of [['f5', {}], ['f5', { forzar: true }], ['f5', { todas: true, forzar: true }], ['enfocar', { pestana: 7, forzar: true }], ['abrir', { url: 'https://flow.google.com/project/otro', forzar: true }]]) {
      const r = await rechaza(acc, dd, /FRENO DE CUENTA/, 'freno');
      chequeo(r.traba === true, 'freno: ' + acc + ' sin traba:true');
    }
    const txt = await mirarTxt('freno');
    dice(txt, /Compositor:/, 'freno');
    const c = await puente('captura');
    chequeo(c && c.ok, 'captura con freno: ' + JSON.stringify(c).slice(0, 200));
    const p = await puente('pestanas');
    chequeo(p && p.ok, 'pestanas con freno: ' + JSON.stringify(p).slice(0, 200));
    await esperar(1000);
    nadaActuo('freno', 0);
    chequeo(!ENVIOS.length && !CLICS.length, 'freno: envíos ' + ENVIOS.length + ' · clics ' + CLICS.length);
    return 'rechazos OK · freno «' + store.frenoCuenta.motivo + '»';
  },
  async 'v2l-enfocar-corriendo'() {   // con la cola corriendo: enfocar otra pestaña de la misma ventana se rechaza (--forzar sí); abrir va ATRÁS
    await cargar({ ugc: 2 });
    FLOW.alEnviar = (g) => (g === 1 ? { dura: 12000 } : null);
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 40e3, '1 envío');
    // (0.7.2.24) la 8 aparece con la corrida YA andando (al Empezar la 7 estaba sola en su ventana propia: no se mudó nada)
    TABS_EXTRA.push({ id: 8, windowId: 1, active: false, url: 'https://flow.google.com/project/otro', title: 'Otro — Flow' });
    chequeo(!VENTANAS.length, 'Empezar con la 7 sola en su ventana propia mudó algo: ' + JSON.stringify(VENTANAS));
    await rechaza('enfocar', { pestana: 8 }, /quedaría atrás/, 'enfocar 8');
    await rechaza('enfocar', {}, /falta el número/, 'enfocar sin número');
    chequeo(!ENFOCADAS.length, 'se enfocó sin --forzar: ' + ENFOCADAS.join());
    let r = await puente('enfocar', { pestana: 8, forzar: true });
    chequeo(r && r.ok && r.pestana === 8 && ENFOCADAS.join() === '8', 'enfocar 8 --forzar: ' + JSON.stringify(r) + ' · ' + ENFOCADAS.join());
    chequeo(logTiene(/Al frente la pestaña 8 \/project\/otro \(Claude, puente\)/), 'registro sin «Al frente la pestaña 8»');
    r = await puente('abrir', { url: 'https://flow.google.com/project/nuevo' });
    // (0.7.2.24, Leandro 20-11 «ventana particular») abrir = SIEMPRE una ventana propia nueva, sin foco (nunca una pestaña en otra)
    chequeo(r && r.ok && r.al_frente === false && r.ventana_nueva === true && !CREADAS.length && VENTANAS.length === 1 && VENTANAS[0].focused === false && VENTANAS[0].state === 'normal',
      'abrir con la cola corriendo (ventana propia sin foco): ' + JSON.stringify(r) + ' · ' + JSON.stringify({ CREADAS, VENTANAS }));
    chequeo(logTiene(/Abrí https:\/\/flow\.google\.com\/project\/nuevo en una ventana propia nueva \(sin foco\) \(Claude, puente\)/), 'registro sin «Abrí … en una ventana propia nueva (sin foco)»');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(RECARGAS.f5.length === 0, 'F5: ' + JSON.stringify(RECARGAS.f5));
    verdadOk();
    return 'enfocadas ' + ENFOCADAS.join() + ' · ventanas ' + VENTANAS.map((v) => String(v.url).split('?')[0].slice(-12) + (v.focused ? '▶' : '·')).join();
  },
  async 'v2l-abrir'() {   // abrir SÓLO https://flow.google.com (sin puerto, sin usuario); sin texto de costo, F5 y abrir van (decisión 1)
    $('#costo').textContent = '';
    const malas = ['https://evil.com/project/x', 'http://flow.google.com/project/x', 'https://flow.google.com.evil.com/x', 'https://user@flow.google.com/x', 'https://user:pw@flow.google.com/x',
      'https://flow.google.com:444/x', 'https://flow.google.com:8443/x', 'javascript:alert(1)', 'chrome://extensions', 'file:///C:/x', 'flow.google.com/project/x', '', 'https://labs.google/fx/tools/flow'];
    for (const u of malas) await rechaza('abrir', { url: u }, /Sólo abro https:\/\/flow\.google\.com/, 'abrir «' + u + '»');
    chequeo(!CREADAS.length && !VENTANAS.length, 'se abrió una URL mala: ' + JSON.stringify({ CREADAS, VENTANAS }));
    let r = await puente('abrir', { url: 'https://flow.google.com/project/nuevo?token=SECRETO7#x' });
    // (0.7.2.24) ventana PROPIA nueva, SIN foco (nunca robarle el foco a Leandro; al frente sólo con --forzar)
    chequeo(r && r.ok && r.ruta === 'https://flow.google.com/project/nuevo' && r.al_frente === false && r.ventana_nueva === true && !CREADAS.length && VENTANAS.length === 1
      && VENTANAS[0].focused === false && VENTANAS[0].url === 'https://flow.google.com/project/nuevo?token=SECRETO7#x', 'abrir Flow: ' + JSON.stringify(r) + ' · ' + JSON.stringify(VENTANAS));
    sinRastros(JSON.stringify(r) + (store.log || []).join('\n'), 'abrir');
    chequeo(logTiene(/Abrí https:\/\/flow\.google\.com\/project\/nuevo en una ventana propia nueva \(sin foco\) \(Claude, puente\)/), 'registro sin «Abrí … en una ventana propia nueva»');
    const txt = await mirarTxt('sin costo', { pestana: 7 });
    dice(txt, /costo SIN TEXTO de costo/, 'sin costo');
    r = await puente('f5', { pestana: 7 });   // sin número iría a la PROPIA más nueva (la de recién)
    chequeo(r && r.ok && (r.f5 || []).join() === '7', 'f5 sin texto de costo (decisión 1: va): ' + JSON.stringify(r).slice(0, 300));
    await esperar(1500);
    chequeo(RECARGAS.f5.length === 1, 'F5: ' + JSON.stringify(RECARGAS.f5));
    r = await puente('enfocar', { pestana: 7 });
    chequeo(r && r.ok && ENFOCADAS.join() === '7', 'enfocar 7 sin costo: ' + JSON.stringify(r));
    return malas.length + ' URLs malas rechazadas · abrió ventana ' + VENTANAS.length + (VENTANAS[0] && VENTANAS[0].focused ? ' (con foco)' : ' (sin foco)');
  },
  // ---- (17-11, HERRAMIENTA I, Leandro «que cola flow (mcp) pueda abrir directamente la pestaña (ventana también si es necesario)»)
  async 'v2l-abrir-mentra'() {   // abrir SIN url = el proyecto «Mentra Labs» (el anotado de la cuenta; si no, CF.PROYECTO_MENTRA) con ?hl=es
    const ID = '909da10e-2bbb-4588-99c0-b3ee45161f45';
    const MENTRA = 'https://flow.google.com/project/' + ID;
    chequeo(CF.PROYECTO_MENTRA === ID, 'CF.PROYECTO_MENTRA = ' + CF.PROYECTO_MENTRA + ' (esperaba ' + ID + ')');
    let r = await puente('abrir', {});
    chequeo(r && r.ok && r.ruta === MENTRA && r.al_frente === false && VENTANAS.length === 1 && VENTANAS[0].url === MENTRA + '?hl=es' && VENTANAS[0].focused === false && !CREADAS.length,
      'abrir sin url: ' + JSON.stringify(r) + ' · ' + JSON.stringify(VENTANAS));
    chequeo(logTiene(new RegExp('Abrí ' + MENTRA.replace(/[./]/g, '\\$&') + ' en una ventana propia nueva \\(sin foco\\) \\(Claude, puente\\)')), 'registro sin «Abrí ' + MENTRA + ' en una ventana propia nueva»: ' + (store.log || []).slice(-4).join(' | '));
    // con una pestaña de Mentra Labs en /u/1/ (otra sesión de Google; la de recién se cerró): la nueva va a la MISMA /u/1/ y sin la query de la vieja
    TABS_EXTRA.splice(TABS_EXTRA.findIndex((t) => t.id === 200), 1);
    TABS_EXTRA.push({ id: 12, windowId: 1, active: false, url: 'https://flow.google.com/u/1/project/' + ID + '?hl=es&token=SECRETO8', title: 'Mentra Labs — Flow' });
    r = await puente('abrir', {});
    chequeo(r && r.ok && VENTANAS.length === 2 && VENTANAS[1].url === 'https://flow.google.com/u/1/project/' + ID + '?hl=es', 'abrir sin url con una /u/1/: ' + JSON.stringify(r) + ' · ' + JSON.stringify(VENTANAS[1]));
    // el proyecto ANOTADO de la cuenta (cfg.proyectos, el que usa la cola; la 1.ª de CF.cuentasDe) manda sobre la constante
    const OTRO = '11111111-2222-4333-8444-555555555555';
    const CTA = CF.cuentasDe(store.cfg)[0];
    await S.set({ cfg: { ...store.cfg, proyectos: { [CTA]: OTRO } } });
    r = await puente('abrir', {});
    chequeo(r && r.ok && r.ruta === 'https://flow.google.com/project/' + OTRO && VENTANAS.length === 3 && VENTANAS[2].url === 'https://flow.google.com/project/' + OTRO + '?hl=es', 'abrir sin url con proyecto anotado: ' + JSON.stringify(r));
    await S.set({ cfg: { ...store.cfg, proyectos: { [CTA]: '../../x?@' } } });   // un anotado raro no se usa
    r = await puente('abrir', {});
    chequeo(r && r.ok && r.ruta === 'https://flow.google.com/u/1/project/' + ID, 'anotado raro → la constante (en la /u/1/ donde ya está abierta): ' + JSON.stringify(r));
    r = await puente('abrir', { url: 'https://flow.google.com/project/nuevo' });   // con url, como siempre
    chequeo(r && r.ok && r.ruta === 'https://flow.google.com/project/nuevo', 'abrir con url: ' + JSON.stringify(r));
    await rechaza('abrir', { url: '' }, /Sólo abro https:\/\/flow\.google\.com/, 'url vacía (≠ sin url)');
    sinRastros(JSON.stringify(r) + (store.log || []).join('\n'), 'abrir sin url');
    return 'ventanas ' + VENTANAS.map((v) => String(v.url).split('?')[0].slice(-20)).join(' · ');
  },
  // (0.7.2.24, Leandro 20-11 «que la pestaña de Flow sea en una ventana particular. NUNCA agarrar una ventana ya abierta») abrir =
  // SIEMPRE chrome.windows.create (con o sin --ventana, con o sin ventanas normales), sin foco salvo --forzar, y la anota como PROPIA
  async 'v2l-abrir-ventana'() {
    const MENTRA = 'https://flow.google.com/project/' + CF.PROYECTO_MENTRA;
    await rechaza('abrir', { url: 'https://evil.com/x', ventana: true }, /Sólo abro https:\/\/flow\.google\.com/, 'ventana con url mala');
    chequeo(!VENTANAS.length && !CREADAS.length, 'url mala con ventana: se abrió algo: ' + JSON.stringify({ VENTANAS, CREADAS }));
    let r = await puente('abrir', { ventana: true });
    chequeo(r && r.ok && r.ventana_nueva === true && r.pestana === 200 && r.ventana === 50 && r.ruta === MENTRA && VENTANAS.length === 1 && VENTANAS[0].url === MENTRA + '?hl=es' && VENTANAS[0].focused === false && !CREADAS.length,
      'abrir ventana:true: ' + JSON.stringify(r) + ' · ' + JSON.stringify(VENTANAS));
    chequeo(logTiene(/Abrí https:\/\/flow\.google\.com\/project\/\S+ en una ventana propia nueva \(sin foco\) \(Claude, puente\)/), 'registro sin «… en una ventana propia nueva (sin foco) (Claude, puente)»: ' + (store.log || []).slice(-3).join(' | '));
    chequeo((store.ventanasPropias || []).some((x) => x.id === 50), 'la ventana 50 no quedó anotada como propia: ' + JSON.stringify(store.ventanasPropias));
    NORMALES.length = 0;   // ninguna ventana normal: igual una ventana
    r = await puente('abrir', {});
    chequeo(r && r.ok && r.ventana_nueva === true && VENTANAS.length === 2 && !CREADAS.length, 'abrir sin ventanas normales: ' + JSON.stringify(r) + ' · ' + JSON.stringify(VENTANAS));
    NORMALES.push({ id: 1, type: 'normal' });
    r = await puente('abrir', { url: 'https://flow.google.com/project/nuevo' });   // CON una ventana normal: igual ventana propia (antes: pestaña ahí)
    chequeo(r && r.ok && r.ventana_nueva === true && !CREADAS.length && VENTANAS.length === 3, 'abrir con una ventana normal → ventana propia igual: ' + JSON.stringify(r));
    r = await puente('abrir', { forzar: true });   // --forzar = al frente (lo pidió Leandro)
    chequeo(r && r.ok && r.al_frente === true && VENTANAS.length === 4 && VENTANAS[3].focused === true, 'abrir --forzar → al frente: ' + JSON.stringify(r));
    chequeo(!WUPD.length, 'abrir movió o enfocó una ventana existente: ' + JSON.stringify(WUPD));
    return 'ventanas ' + VENTANAS.length + ' · pestañas ' + CREADAS.length;
  },
  async 'v2l-abrir-traba'() {   // con FRENO DE CUENTA o un DESAFÍO a la vista no se abre nada (ni pestaña, ni ventana) ni se cierra una huérfana
    TABS_EXTRA.push({ id: 11, windowId: 1, active: false, url: 'https://flow.google.com/project/' + CF.PROYECTO_MENTRA, title: 'Mentra Labs — Flow' });
    CALLADAS.add(11);
    await S.set({ frenoCuenta: { motivo: 'Flow dice «actividad inusual»', texto: 'Detectamos actividad inusual en tu cuenta.', t: Date.now() } });
    await esperar(800);
    for (const dd of [{}, { ventana: true }, { cerrar_huerfanas: true }, { forzar: true, ventana: true, cerrar_huerfanas: true }]) {
      const r = await rechaza('abrir', dd, /FRENO DE CUENTA/, 'freno');
      chequeo(r.traba === true, 'freno: abrir ' + JSON.stringify(dd) + ' sin traba:true');
    }
    await S.remove('frenoCuenta');
    const a = aviso('alertdialog', DESAFIO_TXT);
    await esperar(1200);
    for (const dd of [{}, { ventana: true }, { cerrar_huerfanas: true }]) {
      const r = await rechaza('abrir', dd, /DESAFÍO a la vista/, 'desafío');
      chequeo(r.traba === true, 'desafío: abrir ' + JSON.stringify(dd) + ' sin traba:true');
    }
    await esperar(1000);
    chequeo(!CREADAS.length && !VENTANAS.length && !CERRADAS.length, 'con traba se abrió o cerró algo: ' + JSON.stringify({ CREADAS, VENTANAS, CERRADAS }));
    a.el.remove();
    return 'freno y desafío: nada abierto ni cerrado';
  },
  async 'v2l-abrir-huerfana'() {   // una HUÉRFANA (content que no contesta) no traba abrir; con cerrar_huerfanas y NADA en vuelo se cierra después de que la nueva contesta
    const MENTRA = 'https://flow.google.com/project/' + CF.PROYECTO_MENTRA;
    TABS_EXTRA.push({ id: 11, windowId: 1, active: false, url: MENTRA + '?hl=es', title: 'Mentra Labs — Flow' });
    CALLADAS.add(11);
    let r = await rechaza('f5', { pestana: 11 }, /no pude MIRAR la pestaña 11/, 'huérfana');
    chequeo(/cerrar.huerfanas/.test(r.error || ''), 'el rechazo por huérfana no ofrece «abrir una nueva y cerrar la huérfana»: ' + r.error);
    r = await puente('abrir', {});
    chequeo(r && r.ok && (r.sin_mirar || []).join() === '11' && VENTANAS.length === 1 && !CERRADAS.length && !(r.cerradas || []).length, 'abrir con una huérfana (sin cerrar_huerfanas): ' + JSON.stringify(r));
    r = await puente('abrir', { cerrar_huerfanas: true });
    chequeo(r && r.ok && VENTANAS.length === 2 && (r.cerradas || []).join() === '11' && CERRADAS.join() === '11', 'abrir + cerrar_huerfanas: ' + JSON.stringify(r) + ' · cerradas ' + CERRADAS.join());
    chequeo(logTiene(/Cerré la pestaña huérfana 11 \/project\/\S+ \(no contestaba; nada en vuelo\) \(Claude, puente\)/), 'registro sin «Cerré la pestaña huérfana 11 …»: ' + (store.log || []).slice(-3).join(' | '));
    const p = await puente('pestanas');
    chequeo(p && p.ok && !(p.pestanas || []).some((x) => x.id === 11), 'la huérfana sigue en pestanas: ' + JSON.stringify(p).slice(0, 300));
    r = await puente('abrir', { cerrar_huerfanas: true });   // sin huérfanas: abre y no cierra nada
    chequeo(r && r.ok && !(r.cerradas || []).length && CERRADAS.length === 1, 'cerrar_huerfanas sin huérfanas: ' + JSON.stringify(r));
    sinRastros(JSON.stringify(r) + (store.log || []).join('\n'), 'huérfana');
    return 'cerradas ' + CERRADAS.join() + ' · ventanas ' + VENTANAS.length;
  },
  async 'v2l-abrir-huerfana-vuelo'() {   // con algo EN VUELO la huérfana NO se cierra (abrir va igual, atrás); ventana:true con la cola corriendo = sin foco
    // (0.7.2.24) la huérfana en OTRA ventana (la 3): la 7 sigue sola en su ventana propia y Empezar no muda nada
    TABS_EXTRA.push({ id: 11, windowId: 3, active: false, url: 'https://flow.google.com/project/' + CF.PROYECTO_MENTRA, title: 'Mentra Labs — Flow' });
    CALLADAS.add(11);
    await cargar({ ugc: 2 });
    FLOW.alEnviar = (g) => (g === 1 ? { dura: 12000 } : null);
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 40e3, '1 envío');
    let r = await puente('abrir', { cerrar_huerfanas: true });
    chequeo(r && r.ok && r.al_frente === false && !(r.cerradas || []).length && !CERRADAS.length && /en vuelo/.test(r.no_cerre || ''), 'abrir + cerrar_huerfanas con algo en vuelo: ' + JSON.stringify(r).slice(0, 400));
    r = await puente('abrir', { ventana: true });
    chequeo(r && r.ok && r.al_frente === false && VENTANAS.length === 2 && VENTANAS.every((v) => v.focused === false && v.url), 'ventana con la cola corriendo (sin foco): ' + JSON.stringify(r) + ' · ' + JSON.stringify(VENTANAS));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(!CERRADAS.length, 'se cerró la huérfana con algo en vuelo: ' + CERRADAS.join());
    verdadOk();
    return 'no cerré: «' + String((r && r.no_cerre) || '').slice(0, 60) + '» · ventanas ' + VENTANAS.length + ' · estado ' + estado();
  },
  // (0.7.2.24, Leandro 20-11 «que la pestaña de Flow sea en una ventana particular. NUNCA agarrar una ventana ya abierta») hay una
  // ventana AJENA de Brave (la 1: la de Leandro, con su búsqueda, la 9) con la pestaña de Flow → no se toca (ni windows.update), se
  // CREA una propia en el lugar del puente (ventanaObjetivo, DIP), sin foco; al Empezar la pestaña de la corrida se MUDA a una
  // propia (con nada en vuelo); con algo en vuelo, NO se muda (lo dice)
  async 'v2l-ventana-ajena'() {
    const MENTRA = 'https://flow.google.com/project/' + CF.PROYECTO_MENTRA;
    const vc = async () => (await SW.actual.ctx.foto()).ventana_corrida || {};
    let v = await vc();
    chequeo(v.windowId === 1 && v.propia === false && v.pestanas === 2, 'foto: la ventana de Leandro no se dice ajena: ' + JSON.stringify(v));
    let r = await puente('abrir', {});
    const o = VENTANAS[0] || {};
    chequeo(r && r.ok && r.ventana_nueva === true && r.ventana === 50 && VENTANAS.length === 1 && o.url === MENTRA + '?hl=es' && o.focused === false && o.state === 'normal'
      && o.left === 1173 && o.top === 0 && o.width === 754 && o.height === 1039, 'abrir con una ventana ajena: ' + JSON.stringify(r) + ' · ' + JSON.stringify(VENTANAS));
    chequeo(!WUPD.length && !ENFOCADAS.length && !CREADAS.length, 'se tocó una ventana/pestaña existente: ' + JSON.stringify({ WUPD, ENFOCADAS, CREADAS }));
    chequeo((store.ventanasPropias || []).some((x) => x.id === 50), 'la 50 no quedó anotada como propia: ' + JSON.stringify(store.ventanasPropias));
    v = await vc();
    chequeo(v.windowId === 50 && v.propia === true && v.pestanas === 1 && v.left === 1173 && v.width === 754, 'foto tras abrir: la de Cola Flow no es la propia nueva: ' + JSON.stringify(v));
    // Leandro cierra la propia; Empezar con la pestaña de la corrida (la 7) en SU ventana → se muda a una propia nueva, sin foco
    TABS_EXTRA.splice(TABS_EXTRA.findIndex((t) => t.id === 200), 1);
    await cargar({ ugc: 1 });
    FLOW.alEnviar = (g) => (g === 1 ? { dura: 12000 } : null);
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 40e3, '1 envío');
    const m = VENTANAS[1] || {};
    chequeo(VENTANAS.length === 2 && m.tabId === 7 && m.focused === false && m.state === 'normal' && m.left === 1173 && !m.url && TAB7_VENTANA === 51, 'Empezar no mudó la 7 a una propia: ' + JSON.stringify(VENTANAS) + ' · ventana de la 7 ' + TAB7_VENTANA);
    chequeo(logTiene(/Mudé la pestaña 7 \S+ a una ventana propia \(51\)/), 'registro sin «Mudé la pestaña 7 … a una ventana propia (51)»: ' + (store.log || []).slice(-5).join(' | '));
    chequeo(TABS_EXTRA.find((t) => t.id === 9).windowId === 1 && !WUPD.length, 'la ventana de Leandro cambió: ' + JSON.stringify({ WUPD, t9: TABS_EXTRA.find((t) => t.id === 9) }));
    v = await vc();
    chequeo(v.windowId === 51 && v.propia === true && v.pestanas === 1, 'foto tras mudar: ' + JSON.stringify(v));
    const aPropia = (id) => vm.runInContext('self.ColaFlowControl.aPropia(' + Number(id) + ')', SW.actual.ctx);
    chequeo((await aPropia(7)) === null && VENTANAS.length === 2, 'ya sola en su propia: aPropia no debía hacer nada: ' + JSON.stringify(VENTANAS.length));
    TABS_EXTRA.push({ id: 13, windowId: 51, active: false, url: 'https://www.google.com/search?q=otra', title: 'otra' });   // alguien abre otra pestaña ahí
    const no = await aPropia(7);
    chequeo(typeof no === 'string' && /en vuelo/.test(no) && VENTANAS.length === 2, 'con algo en vuelo se mudó (o no lo dijo): ' + JSON.stringify(no) + ' · ' + VENTANAS.length);
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    verdadOk();
    return 'propia ' + o.left + ',' + o.top + ' ' + o.width + '×' + o.height + ' · mudó la 7 a ' + TAB7_VENTANA + ' · en vuelo: «' + String(no).slice(0, 50) + '»';
  },
  // (29-11, Leandro «arreglá y dejá clean el re-sizing de las ventanas: ventana ÚNICA de Cola Flow en el tercio derecho») el caso de
  // todos los días: la corrida en PAUSA con un video generándose, su pestaña en la ventana de Leandro (la 2, con su búsqueda, la 9) y
  // una propia de un `abrir` con su pestaña de Flow. Seguir → la pestaña de la corrida ENTRA a esa propia (tabs.move, sin ventana
  // nueva), la otra pestaña de Flow de la propia se cierra, queda UNA propia anotada y la ventana de Leandro, intacta. Antes: «hay algo
  // en vuelo» (la pausa y el video generándose) → no mudaba nunca, el puente no fijaba nada y quedaban dos ventanas de Flow.
  async 'v2l-seguir-a-propia'() {
    await cargar({ ugc: 2, aLaVez: 1 });
    FLOW.alEnviar = (g) => (g === 1 ? { dura: 20000 } : null);
    await panel('empezar');
    await hasta(() => estado() === 'corriendo', 40e3, 'corriendo');
    await esperar(2500);   // (29-11: la maqueta ya no llega a ENVIOS ≥ 1 ni con la extensión de HEAD; v2l-ventana-ajena igual) armando el 1.º
    let r = await puente('pausa');
    chequeo(r && r.ok, 'pausa: ' + JSON.stringify(r));
    await hasta(() => estado() === 'pausa', 10e3, 'pausa');
    TAB7_VENTANA = 2;   // Leandro arrastró la pestaña de Flow a SU ventana (la 1, propia, se cierra sola: sin pestañas)
    r = await puente('abrir', {});
    chequeo(r && r.ok && r.ventana === 50 && VENTANAS.length === 1, 'abrir: ' + JSON.stringify(r));
    r = await puente('abrir', {});   // un 2.º abrir: UNA sola propia anotada (la última)
    chequeo(r && r.ok && r.ventana === 51 && JSON.stringify((store.ventanasPropias || []).map((x) => x.id)) === '[51]', '2.º abrir: propias ' + JSON.stringify(store.ventanasPropias));
    const sw = vm.runInContext('self.ColaFlowControl', SW.actual.ctx);
    chequeo(JSON.stringify(await sw.propias()) === '[51]', 'propias() tras 2 abrir: ' + JSON.stringify(await sw.propias()));
    const vuelo = await vm.runInContext('ocupadoAhora()', SW.actual.ctx);   // el criterio de RECARGAR (el que usaba la mudanza antes)
    chequeo(vuelo.length > 0, 'la prueba no tiene nada «en vuelo» para recargar (debía: la pausa con el video generándose): ' + JSON.stringify(vuelo));
    r = await puente('seguir');
    chequeo(r && r.ok, 'seguir: ' + JSON.stringify(r));
    await hasta(() => TAB7_VENTANA === 51 || logTiene(/no mudé/), 10e3, 'mudanza');
    chequeo(TAB7_VENTANA === 51 && MOVIDAS.length === 1 && VENTANAS.length === 2, 'Seguir no metió la 7 en la propia 51: ventana ' + TAB7_VENTANA + ' · ' + JSON.stringify({ MOVIDAS, VENTANAS: VENTANAS.length }) + ' · ' + (store.log || []).filter((l) => /mud/i.test(l)).slice(-2).join(' | '));
    chequeo(CERRADAS.includes(201) && !CERRADAS.includes(9), 'cerradas: ' + JSON.stringify(CERRADAS));
    chequeo(logTiene(/Mudé la pestaña 7 \S+ a la ventana propia \(51\) y cerré su otra pestaña de Flow 201/), 'registro: ' + (store.log || []).slice(-4).join(' | '));
    chequeo(TABS_EXTRA.find((t) => t.id === 9).windowId === 2 && !WUPD.length && !ENFOCADAS.length, 'la ventana de Leandro cambió: ' + JSON.stringify({ WUPD, ENFOCADAS }));
    const v = (await SW.actual.ctx.foto()).ventana_corrida || {};
    chequeo(v.windowId === 51 && v.propia === true && v.pestanas === 1, 'foto tras Seguir: ' + JSON.stringify(v));
    chequeo((await sw.aPropia(7)) === null && MOVIDAS.length === 1 && VENTANAS.length === 2, 'ya sola en la propia: aPropia volvió a mover');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    return 'la 7 en ' + TAB7_VENTANA + ' · ventanas ' + VENTANAS.length + ' · cerradas ' + CERRADAS.join();
  },
  // (20-11, Leandro «esta reorganización que sea SOLO cuando debas generar en google flow con colaflow») las fotos REALES de cada
  // fase de una corrida → MAQ_FOTOS (json); test_ventana_solo_corrida.py las clasifica con ventana_flow.corrida y las pasa al
  // Fijador. Acá sólo que cada fase llegue y que la pausa pedida (panel y puente) sea la que corrida() reconoce (sin cartel,
  // msg «En pausa (pedida)…»). El freno de cuenta: como frenaYSigue (escenarios_avisos.js): aviso → frenado → Leandro sigue.
  async 'v2l-corrida-ventana'() {
    const FOTOS = [];
    const sacar = async (fase) => {
      const f = await SW.actual.ctx.foto();
      FOTOS.push({ fase, run: f.run || null, freno_cuenta: f.freno_cuenta || null, inusual: f.inusual || null, necesita_mano: f.necesita_mano || null, solo_panel: f.solo_panel || null });
    };
    const pedida = (que) => chequeo(estado() === 'pausa' && !run().cartel && /^En pausa \(pedida\)/.test(run().msg || ''), que + ': la pausa pedida no es «En pausa (pedida)…» sin cartel: ' + JSON.stringify(run()).slice(0, 300));
    await sacar('antes');
    await cargar({ ugc: 4, aLaVez: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'corriendo' && ENVIOS.length >= 1, 40e3, 'corriendo');
    await sacar('corriendo');
    await panel('pausa');
    await hasta(() => estado() === 'pausa', 10e3, 'pausa del panel');
    pedida('panel');
    await sacar('pausa_panel');
    let r = await panel('seguir');
    chequeo(r && r.ok, 'Seguir del panel: ' + JSON.stringify(r));
    await hasta(() => estado() === 'corriendo', 10e3, 'corriendo tras Seguir del panel');
    await sacar('seguir');
    r = await puente('pausa');
    chequeo(r && r.ok, 'Pausa del puente: ' + JSON.stringify(r));
    await hasta(() => estado() === 'pausa', 10e3, 'pausa del puente');
    pedida('puente');
    await sacar('pausa_puente');
    r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del puente: ' + JSON.stringify(r));
    await hasta(() => estado() === 'corriendo', 10e3, 'corriendo tras Seguir del puente');
    await sacar('seguir_puente');
    const a = aviso('alertdialog', DESAFIO_TXT);
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, 'freno de cuenta');
    await sacar('freno_cuenta');
    a.el.remove();
    r = await panel('seguir');   // lo levanta Leandro, desde el panel
    chequeo(r && r.ok, 'Seguir del panel tras el freno: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado' && !store.frenoCuenta, 150e3, 'terminado');
    await sacar('terminado');
    verdadOk();
    const n = ENVIOS.length;
    await cargar({ ugc: 2, aLaVez: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'corriendo' && ENVIOS.length > n, 40e3, 'corriendo (2.ª corrida)');
    await sacar('empezar2');
    await panel('frenar');
    await hasta(() => estado() === 'frenado', 10e3, 'frenada');
    await sacar('frenado');
    if (process.env.MAQ_FOTOS) fs.writeFileSync(process.env.MAQ_FOTOS, JSON.stringify(FOTOS, null, 1), 'utf8');
    return FOTOS.map((x) => x.fase + ':' + ((x.run || {}).estado || '-') + (x.freno_cuenta ? '+freno' : '')).join(' ');
  },
  async 'v2l-costo'() {   // costo ≠ 0 en la pestaña: f5 / enfocar de ESA pestaña no; mirar lo marca ⚠
    $('#costo').textContent = L.costo(20);
    if (L.nueva) $('#aj').hidden = false;   // (0.7.0) es-419: el costo, dentro del panel → abierto por la maqueta (ver v2l-mirar-tarjetas)
    await esperar(500);
    const txt = await mirarTxt('costo');
    const u = L.unidad;   // (0.7.0) puntos / créditos, en el mirar y en el rechazo del puente
    dice(txt, new RegExp('costo 20 ' + u + ' ⚠ ≠ 0'), 'costo');
    await rechaza('f5', {}, new RegExp('COSTO de 20 ' + u), 'costo');
    await rechaza('f5', { forzar: true }, new RegExp('COSTO de 20 ' + u), 'costo --forzar');
    await rechaza('enfocar', { pestana: 7, forzar: true }, new RegExp('COSTO de 20 ' + u), 'costo enfocar');
    await esperar(800);
    nadaActuo('costo', 0);
    return txt.split('\n')[1].slice(0, 120);
  },
  // (0.7.1 ronda 2, §12.3: Leandro «dale») un costo ≠ 0 a la vista que es el de la opción que la cola ELIGIÓ para su ítem en
  // curso, en esa pestaña → enfocar pasa y f5 frena sólo por lo que está en vuelo (no por el costo). Otro costo a la vista, o el
  // mismo con el ítem ya hecho → «COSTO de N» como siempre. Sin LP (que cuesta 0): es = Lite 10 · es-419 = Omni 360p 8 s (6)
  async 'v2l-costo-elegido'() {
    const nombreM = (m) => m.getAttribute('data-m') || m.textContent.trim();
    const quitar = new W.MutationObserver(() => { for (const m of [...d.querySelectorAll('#mm [role=menuitem]')]) if (/Lower Priority/.test(nombreM(m))) m.remove(); });
    quitar.observe($('#mm'), { childList: true, subtree: true });
    const B = baratoSinLP('8 s');
    const u = L.unidad;
    await cargar({ ugc: 1 });
    const [it] = items();
    FLOW.alEnviar = () => ({ dura: 30000 });
    await panel('empezar');
    await hasta(() => videos().length >= 1, 120e3, 'el video enviado');
    chequeo(prog(it.id).estado === 'en curso', 'el ítem no está en curso: ' + JSON.stringify(prog(it.id)).slice(0, 200));
    const verCosto = (n) => { $('#costo').textContent = L.costo(n); if (L.nueva) $('#aj').hidden = false; };   // es-419: el costo, dentro del panel
    // 1) a la vista, el costo de la opción elegida
    verCosto(B.costo);
    await esperar(400);
    let r = await puente('enfocar', { pestana: 7 });
    chequeo(r && r.ok && ENFOCADAS.join() === '7', 'enfocar 7 con el costo de la opción elegida (' + B.costo + '): ' + JSON.stringify(r) + ' · ' + ENFOCADAS.join());
    r = await rechaza('f5', {}, /hay algo en vuelo/, 'f5 con el costo elegido');
    chequeo(!/COSTO/.test(r.error || ''), 'f5 frenó por el COSTO elegido: ' + r.error);
    // 2) otro costo a la vista: frena como siempre
    verCosto(B.costo + 5);
    await esperar(400);
    await rechaza('enfocar', { pestana: 7 }, new RegExp('COSTO de ' + (B.costo + 5) + ' ' + u), 'otro costo, enfocar');
    await rechaza('f5', { forzar: true }, new RegExp('COSTO de ' + (B.costo + 5) + ' ' + u), 'otro costo, f5 --forzar');
    verCosto(B.costo);
    if (L.nueva) $('#aj').hidden = true;
    // 3) el ítem ya hecho: el mismo costo a la vista frena otra vez
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    quitar.disconnect();
    chequeo(prog(it.id).estado === 'hecho', 'el ítem no quedó hecho: ' + prog(it.id).estado);
    verCosto(B.costo);
    await esperar(400);
    await rechaza('enfocar', { pestana: 7 }, new RegExp('COSTO de ' + B.costo + ' ' + u), 'ítem hecho, enfocar');
    if (L.nueva) $('#aj').hidden = true;
    chequeo(RECARGAS.f5.length === 0 && ENFOCADAS.join() === '7', 'F5 ' + JSON.stringify(RECARGAS.f5) + ' · enfocadas ' + ENFOCADAS.join());
    chequeo(videos().length === 1 && videos()[0].modelo === B.modelo && videos()[0].costo === B.costo, 'videos ' + JSON.stringify(videos().map((e) => [e.modelo, e.costo])));
    verdadOk();
    return 'elegida ' + B.txt + ': enfocar OK, f5 «en vuelo»; ' + (B.costo + 5) + ' y tras hecho: COSTO';
  },
  // (0.7.1 ronda 2, §12.6 / §11: Leandro «creo que no hay videos que no haya opciones de duracion») la duración desaparece
  // de Flow apenas sale el 1.er video: el 2.º (mismo modelo, ya ELEGIDO) NO sale con una duración adivinada → «⏸ DURACIÓN: No
  // encuentro la duración del video: ¿cambió Flow?»; el Seguir del puente vuelve a pausar; vuelta la duración, sale con la suya
  async 'v2l-sin-duracion'() {
    let sinDur = false;
    const ocultar = () => { for (const r of d.querySelectorAll('#aj [role=radio][g=d]')) r.style.display = sinDur ? 'none' : ''; };
    const obs = new W.MutationObserver(() => { if (sinDur) ocultar(); });   // es-419: el panel redibuja la duración por modelo
    obs.observe($('#aj'), { childList: true, subtree: true });
    await cargar({ ugc: 2 });
    FLOW.alEnviar = (g, info) => { if (info && info.video && !sinDur) { sinDur = true; ocultar(); } return null; };
    await panel('empezar');
    await hasta(() => estado() === 'pausa', 150e3, 'pausa por la duración');
    const re = /⏸ DURACIÓN: No encuentro la duración del video: ¿cambió Flow\? .* no muestra ninguna opción de duración .*: no mando nada con una duración adivinada \(pedí 8 s\)/;
    chequeo(logTiene(re), 'sin «⏸ DURACIÓN: No encuentro la duración del video: ¿cambió Flow? … (pedí 8 s)»: ' + (store.log || []).slice(-5).join(' | '));
    chequeo(/^No encuentro la duración del video: ¿cambió Flow\?/.test(run().msg || ''), 'la pausa no lo dice: ' + run().msg);
    await esperar(1500);
    chequeo(videos().length === 1, 'salió el 2.º video sin duración: ' + JSON.stringify(videos().map((e) => [e.modelo, e.dur])));
    const n = (store.log || []).filter((l) => /⏸ DURACIÓN/.test(l)).length;
    let r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del puente: ' + JSON.stringify(r));
    await hasta(() => (store.log || []).filter((l) => /⏸ DURACIÓN/.test(l)).length > n && estado() === 'pausa', 60e3, '2.ª pausa por la duración');
    chequeo(videos().length === 1, 'tras Seguir salió sin duración: ' + videos().length);
    sinDur = false;
    ocultar();
    r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del puente (2): ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    obs.disconnect();
    chequeo(videos().length === 2 && videos().every((e) => e.dur === '8 s'), 'videos: ' + JSON.stringify(videos().map((e) => [e.modelo, e.dur])));
    verdadOk();
    return 'pausas ' + (store.log || []).filter((l) => /⏸ DURACIÓN/.test(l)).length + ' · videos ' + videos().map((e) => e.modelo + ' ' + e.dur).join(' · ');
  },
  // (0.7.2.34, en vivo 23-11: la GPU de Brave colgada → captura y getLayoutMetrics sin respuesta, grilla «Cargando…», clics que no
  // salen) a las 2 capturas SEGUIDAS sin respuesta: el error y la foto (→ `estado`) dicen «Brave no dibuja (¿GPU colgada?)» con la
  // receta; 1 sola no avisa; una captura que sale lo apaga. Nada automático (ningún proceso se toca)
  async 'v2l-captura-no-dibuja'() {
    await cargar({ ugc: 1 });
    await esperar(800);
    const nd = async () => ((await SW.actual.ctx.foto()).control || {}).no_dibuja;
    CAPTURA_MUDA = true;
    const c1 = await puente('captura');
    chequeo(c1 && !c1.ok && /getLayoutMetrics no contestó/.test(c1.error || '') && !/Brave no dibuja/.test(c1.error || ''), '1.ª captura muda: ' + JSON.stringify(c1).slice(0, 220));
    chequeo(!(await nd()), 'avisó con UNA sola captura muda: ' + JSON.stringify(await nd()));
    const c2 = await puente('captura');
    chequeo(c2 && !c2.ok && /Brave no dibuja \(¿GPU colgada\?\)/.test(c2.error || '') && /Proceso de GPU/.test(c2.error || '') && c2.gpu_colgada === true, '2.ª captura muda sin el aviso: ' + JSON.stringify(c2).slice(0, 260));
    const a = await nd();
    chequeo(a && a.n === 2 && /Brave no dibuja/.test(a.aviso || '') && a.que === 'Page.getLayoutMetrics', 'la foto (→ estado) sin no_dibuja: ' + JSON.stringify(a));
    CAPTURA_MUDA = false;
    const c3 = await puente('captura');
    chequeo(c3 && c3.ok, 'la captura que sale: ' + JSON.stringify(c3).slice(0, 160));
    chequeo(!(await nd()), 'el aviso sigue tras una captura que salió: ' + JSON.stringify(await nd()));
    return String(c2.error || '').slice(0, 140) + ' · foto n=' + (a && a.n);
  },
  async 'v2l-huellas'() {   // foto().control.archivos = SHA-256 de cada archivo de la extensión (los que faltan: null)
    const f = await SW.actual.ctx.foto();
    const a = (f.control || {}).archivos || {};
    const lista = ['background.js', 'comun.js', 'content.js', 'control.js', 'mirar.js', 'panel.html', 'panel.js', 'panel.css', 'selectores.json', 'selectores-v2.json'];
    chequeo(Object.keys(a).sort().join() === lista.slice().sort().join(), 'archivos con huella: ' + Object.keys(a).join());
    const mal = [];
    for (const n of lista) {
      const esp = fs.existsSync(EXT + n) ? crypto.createHash('sha256').update(fs.readFileSync(EXT + n)).digest('hex') : null;
      if (a[n] !== esp) mal.push(n + ' ' + String(a[n]).slice(0, 12) + ' ≠ ' + String(esp).slice(0, 12));
    }
    chequeo(!mal.length, 'huellas distintas: ' + mal.join(' · '));
    const f2 = await SW.actual.ctx.foto();
    chequeo(JSON.stringify(f2.control) === JSON.stringify(f.control), 'la 2.ª foto dio otras huellas');
    return Object.values(a).filter(Boolean).length + '/' + lista.length + ' con huella';
  },
  async 'v2l-huerfano'() {   // recargada la extensión con la corrida viva: el content viejo se calla (0 sin atajar) y deja de tocar el storage
    await cargar({ ugc: 2 });
    FLOW.alEnviar = (g) => (g === 1 ? { dura: 12000 } : null);
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 40e3, '1 envío');
    await esperar(800);
    process.on('unhandledRejection', (reason, p) => {
      const ev = new W.Event('unhandledrejection', { cancelable: true });
      ev.reason = reason;
      ev.promise = p;
      W.dispatchEvent(ev);
      if (!ev.defaultPrevented) SIN_ATRAPAR.push('rechazo: ' + String((reason && reason.message) || reason).slice(0, 120));
    });
    W.addEventListener('error', (e) => { if (!e.defaultPrevented) SIN_ATRAPAR.push('error: ' + String(e.message || e.error).slice(0, 120)); });
    const I = INST.actual;
    const ch = W.__chromeInst;
    const llamadas = [];
    const muerto = () => Promise.reject(new Error('Extension context invalidated.'));
    for (const k of ['get', 'set', 'remove']) ch.storage.local[k] = () => { llamadas.push(Date.now()); return muerto(); };
    ch.runtime.sendMessage = () => { llamadas.push(Date.now()); throw new Error('Extension context invalidated.'); };
    ch.runtime.id = undefined;
    CTXS.delete(I);          // ya no le llegan los cambios del storage
    INST.actual = null;      // el SW nuevo no lo alcanza (hasta un F5)
    const t0 = Date.now();
    const n0 = ENVIOS.length, c0 = CLICS.length;
    reiniciarSW();           // la extensión recargada: SW nuevo
    await esperar(10000);
    const tarde = llamadas.filter((t) => t - t0 > 3000).length;
    chequeo(!SIN_ATRAPAR.length, SIN_ATRAPAR.length + ' sin atajar: ' + [...new Set(SIN_ATRAPAR)].slice(0, 4).join(' | '));
    chequeo(tarde === 0, tarde + ' llamada(s) a chrome.* del huérfano DESPUÉS de +3 s (de ' + llamadas.length + ')');
    chequeo(ENVIOS.length === n0 && CLICS.length === c0, 'el huérfano siguió: envíos ' + n0 + ' → ' + ENVIOS.length + ' · clics ' + c0 + ' → ' + CLICS.length);
    const L = W.ColaFlowLeer;
    chequeo(L && L.huerfano() === true && L.listo() === false, 'ColaFlowLeer: huérfano ' + (L && L.huerfano()) + ' · listo ' + (L && L.listo()));
    return 'llamadas ' + llamadas.length + ' (tras +3 s: ' + tarde + ') · sin atajar ' + SIN_ATRAPAR.length;
  },
  async 'v2l-modelo-cfg-viejo'() {   // cfg.modeloVideo viejo «Veo 3.1 - Fast» en el storage: se ignora, todo video sale con Lite [Lower Priority]
    await cargar({ broll: 1, ugc: 1 });
    chequeo(store.cfg.modeloVideo === 'Veo 3.1 - Fast', 'el escenario no puso el cfg viejo');
    const f0 = await SW.actual.ctx.foto();   // (0.6.0 v2r) la foto informa el modelo FIJO, nunca el cfg viejo
    chequeo(f0.cfg.modeloVideo === LP(), 'foto().cfg.modeloVideo = ' + f0.cfg.modeloVideo + ' (debe ser el fijo)');
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(videos().length === 2, 'videos ' + videos().length + ' (2)');
    todosLP('cfg viejo');
    verdadOk();
    const man = (store.log || []).find((l) => /Fast/.test(l));
    chequeo(!man, 'el registro nombra Fast: ' + man);
    return 'videos ' + videos().map((e) => e.modelo).join(' | ');
  },
  async 'v2l-modelo-ajustes'() {   // ajustes: otro modelo de video → rechazo (atómico); el exacto (o el mismo con otras mayúsculas) → ok y borra el viejo
    await S.set({ cfg: { ...store.cfg, modeloVideo: 'Veo 3.1 - Fast' } });
    for (const m of ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Veo 3.1 - Quality', 'Veo 3.1 - Lite [Lower Priority] x']) {
      const r = await rechaza('ajustes', { modelo_video: m, a_la_vez: 1 }, null, 'ajustes «' + m + '»');
      chequeo(r.error === CF.ERR_MODELO_VIDEO, 'ajustes «' + m + '»: ' + JSON.stringify(r.error));
    }
    chequeo(store.cfg.aLaVez !== 1, 'el rechazo dejó pasar a_la_vez (no es atómico): ' + JSON.stringify(store.cfg));
    let r = await puente('ajustes', { modelo_video: 'veo 3.1 - lite [lower priority]' });
    chequeo(r && r.ok && !('modeloVideo' in store.cfg), 'ajustes con el mismo (minúsculas): ' + JSON.stringify(r) + ' · ' + JSON.stringify(store.cfg));
    await S.set({ cfg: { ...store.cfg, modeloVideo: 'Veo 3.1 - Fast' } });
    r = await puente('ajustes', { modelo_video: LP() });
    chequeo(r && r.ok && !('modeloVideo' in store.cfg), 'ajustes exacto: ' + JSON.stringify(r) + ' · ' + JSON.stringify(store.cfg));
    r = await panel('ajustes', { modelo_video: 'Veo 3.1 - Fast' });
    chequeo(r && !r.ok && r.error === CF.ERR_MODELO_VIDEO, 'ajustes del PANEL con otro modelo: ' + JSON.stringify(r));
    const html = fs.readFileSync(EXT + 'panel.html', 'utf8');
    const inp = (/<input[^>]*id="modeloVideo"[^>]*>/.exec(html) || [''])[0];
    chequeo(/\breadonly\b/.test(inp) && inp.includes(LP()), 'panel.html: el campo de modelo de video no es sólo lectura con el nombre fijo: ' + inp);
    const pj = fs.readFileSync(EXT + 'panel.js', 'utf8');
    chequeo(!/modelo_video\s*:/.test(pj), 'panel.js todavía manda modelo_video');
    chequeo(CF.MODELO_VIDEO === 'Veo 3.1 - Lite [Lower Priority]', 'CF.MODELO_VIDEO = ' + CF.MODELO_VIDEO);
    return 'rechazo «' + CF.ERR_MODELO_VIDEO + '»';
  },
  // (0.7.1 parte B) CAMBIO DE PRUEBA: la regla 03-11 pisa «video SIEMPRE Lite [Lower Priority]» (BRIEF-PARTE-B § reglas). Antes:
  // sin LP → pausa. Ahora: sin NINGÚN modelo de video → pausa «⏸ MODELO: Ninguna opción…» (sin videos; el Seguir del puente
  // REINTENTA y vuelve a pausar); Flow ofrece Fast y Lite pero no LP → sale la MÁS BARATA (Lite, 10), sin pausa.
  // es-419 (0311): el ítem lleva el ícono delante («volume_up Veo …»: se mira data-m) y la Flow falsa ofrece también Omni →
  // la más barata que cumple 4 s · 360p es Omni 1.1 Flash 360p (4 créditos)
  async 'v2l-modelo-no-esta'() {
    let quitarRe = /^(Veo|Omni)/;   // primero: ningún modelo de video
    const nombreM = (m) => m.getAttribute('data-m') || m.textContent.trim();
    const quitar = new W.MutationObserver(() => { for (const m of [...d.querySelectorAll('#mm [role=menuitem]')]) if (quitarRe.test(nombreM(m))) m.remove(); });
    quitar.observe($('#mm'), { childList: true, subtree: true });
    await cargar({ broll: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'pausa', 150e3, 'pausa por el modelo');
    chequeo(logTiene(/⏸ MODELO: Ninguna opción de video cumple/), 'registro sin «⏸ MODELO: Ninguna opción…»: ' + (store.log || []).slice(-5).join(' | '));
    chequeo(/Ninguna opción/.test(run().msg || ''), 'la pausa no lo dice: ' + run().msg);
    await esperar(3000);
    chequeo(estado() === 'pausa' && !videos().length && ENVIOS.some((e) => !e.video), 'pausa ' + estado() + ' · videos ' + videos().length + ' · imágenes ' + ENVIOS.filter((e) => !e.video).length);
    const nPausas = (store.log || []).filter((l) => /⏸ MODELO/.test(l)).length;
    let r = await puente('seguir');   // el Seguir del puente sólo REINTENTA: sigue sin modelos → otra pausa, 0 videos
    chequeo(r && r.ok, 'Seguir del puente con la pausa del modelo: ' + JSON.stringify(r));
    await hasta(() => (store.log || []).filter((l) => /⏸ MODELO/.test(l)).length > nPausas && estado() === 'pausa', 60e3, '2.ª pausa por el modelo');
    chequeo(!videos().length, 'tras Seguir salió video sin modelos: ' + videos().map((e) => e.modelo).join());
    quitarRe = /Lower Priority/;   // Flow ofrece Fast y Lite, no LP
    r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del puente (2): ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    quitar.disconnect();
    const B = baratoSinLP('4 s');
    chequeo(videos().length === 1 && videos()[0].modelo === B.modelo && videos()[0].costo === B.costo, 'el video no salió con la más barata que ofrece Flow (' + B.txt + '): ' + JSON.stringify(videos().map((e) => [e.modelo, e.costo])));
    chequeo(logTiene(B.re), 'registro sin «🎬 … ' + B.txt + '»: ' + (store.log || []).filter((l) => /🎬/.test(l)).join(' | '));
    verdadOk();
    return 'pausas ' + (store.log || []).filter((l) => /⏸ MODELO/.test(l)).length + ' · videos ' + videos().map((e) => e.modelo + ' ' + e.costo).join();
  },
  // (0.7.1 parte B) CAMBIO DE PRUEBA, mismo motivo: el compositor no confirma Lite LP (vuelve a «Lite» a secas). Antes: pausa.
  // Ahora LP queda «no se pudo poner» y sale la más barata que SÍ se pone y se confirma (Lite, 10), con el costo leído
  async 'v2l-modelo-no-confirma'() {
    const boton = $('[aria-label="Seleccionar familia de modelos"]');
    const volver = new W.MutationObserver(() => { if (/Lower Priority/.test(boton.textContent)) boton.textContent = 'Veo 3.1 - Lite'; });
    volver.observe(boton, { childList: true, characterData: true, subtree: true });
    await cargar({ ugc: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    volver.disconnect();
    chequeo(!logTiene(/⏸ MODELO/), 'pausó por el modelo: ' + (store.log || []).filter((l) => /⏸ MODELO/.test(l)).join(' | '));
    const linea = (store.log || []).find((l) => /🎬 video/.test(l)) || '';
    const B = baratoSinLP('8 s');
    chequeo(B.re.test(linea) && /Lower Priority\]: no se pudo poner/.test(linea), 'registro (esperaba ' + B.txt + '): ' + linea);
    chequeo(videos().length === 1 && videos()[0].modelo === B.modelo && videos()[0].costo === B.costo, 'videos ' + JSON.stringify(videos().map((e) => [e.modelo, e.costo])));
    verdadOk();
    return linea.slice(0, 160);
  },
  async 'v2l-modelo-reintento'() {   // 1.er video rechazado; Flow vuelve a Fast; panel reintenta → el 2.º envío de u1 también con Lite LP
    await cargar({ ugc: 2 });
    FLOW.alEnviar = (g) => (g === 1 ? { rechazo: true } : null);
    const [u1] = items();
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    chequeo(prog(u1.id).rechazo, 'u1 no quedó rechazado');
    FLOW.alEnviar = null;
    modelo = 'Veo 3.1 - Fast';   // Flow volvió solo a Fast (20 puntos)
    $('[aria-label="Seleccionar familia de modelos"]').textContent = modelo;
    costo();
    const r1 = await panel('reintentar', { items: [u1.id] });
    chequeo(r1 && r1.ok && (r1.reintentar || []).join() === u1.id, 'reintentar del panel: ' + JSON.stringify(r1));
    await panel('seguir');
    await hasta(() => ENVIOS.length === 3, 60e3, 'u1 sale otra vez');
    await hasta(() => estado() === 'terminado', 120e3, 'terminado 2');
    chequeo(envDe(u1, true) === 2, 'u1 salió ' + envDe(u1, true) + ' veces (2)');
    todosLP('reintento');
    return 'videos ' + videos().map((e) => e.g + ':' + e.modelo).join(' | ');
  },
  async 'v2l-limite-postfusion'() {   // ⚠ POST-FUSIÓN (necesita señalAviso de la 0.5.0): un aviso de LÍMITE es «límite (espera)», NO desafío
    chequeo(W.ColaFlowLeer && typeof W.ColaFlowLeer.señalAviso === 'function', 'post-fusión: falta ColaFlowLeer.señalAviso (correr DESPUÉS de fusionar con la 0.5.0)');
    aviso('status', LIMITE_TXT);
    await esperar(1200);
    const txt = await mirarTxt('límite');
    dice(txt, /Límite de Flow \(espera, no es desafío\): «Has alcanzado tu límite de uso/, 'límite');
    dice(txt, /Desafío: no/, 'límite');
    dice(txt, /Avisos: 1\n\s+«Has alcanzado tu límite de uso/, 'aviso textual');
    const c = await puente('captura');
    chequeo(c && c.ok, 'captura con límite: ' + JSON.stringify(c).slice(0, 200));
    return txt.split('\n').filter((l) => /Límite|Desafío/.test(l)).join(' | ').slice(0, 200);
  },
};
ANTES['v2l-modelo-cfg-viejo'] = () => { store.cfg.modeloVideo = 'Veo 3.1 - Fast'; };
ANTES['v2l-ventana-ajena'] = () => {   // ninguna ventana propia; la 7 y la 9 en la ventana 1 de Leandro; el puente ya dio el lugar
  store.ventanasPropias = [];
  TABS_EXTRA[0].windowId = 1;
  store.ventanaObjetivo = { left: 1173, top: 0, width: 754, height: 1039 };
};

(async () => {
  let resumen = '';
  try {
    if (!E[MODO]) throw new Error('escenario desconocido: ' + MODO);
    CF = require(EXT + 'comun.js');
    store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0] };
    store.ventanasPropias = [{ id: 1, t: 0 }];   // (0.7.2.24) la ventana 1 (la de la página, la 7) la abrió Cola Flow
    if (ANTES[MODO]) ANTES[MODO]();
    arrancarSW();
    nuevaInstancia();
    await esperar(400);
    resumen = await E[MODO]();
    chequeo(!NOTAS.some((x) => /NO REAL/.test(x)), 'clic no real');
  } catch (e) {
    FALLAS.push('EXCEPCIÓN ' + (e && e.stack));
  }
  if (FALLAS.length) {
    console.log('LOG\n  ' + (store.log || []).slice(-30).join('\n  '));
    console.log('NOTAS ' + NOTAS.join(' | ').slice(0, 1200));
  }
  console.log(`VEREDICTO ${MODO} ${FALLAS.length ? 'FALLA' : 'OK'} · ${resumen || ''}` + (FALLAS.length ? '\n  - ' + [...new Set(FALLAS)].slice(0, 10).join('\n  - ') : ''));
  process.exit(0);
})();
