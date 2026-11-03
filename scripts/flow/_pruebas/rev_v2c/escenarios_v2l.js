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
const TABS_EXTRA = [{ id: 9, windowId: 1, active: false, url: 'https://www.google.com/search?q=secreto9', title: 'secreto9 - Buscar con Google' }];
const CREADAS = [];      // chrome.tabs.create
const ENFOCADAS = [];    // chrome.tabs.update(…, {active: true})
const DBG = [];          // attach / detach / Page.* del depurador
const SIN_ATRAPAR = [];  // (huérfano) rechazos y errores que NADIE atajó en la página
const ANTES = {};        // lo que un escenario necesita ANTES de arrancar el SW y el content script
const CALLADAS = new Set();   // (0.6.1 G3) pestañas extra cuyo content script no contesta (descartada o huérfana); vacío = como siempre
const F5_CALLADAS = [];       // F5 pedidos a esas pestañas (no recargan la página de la maqueta)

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
const tab7 = () => ({ id: 7, windowId: 1, active: true, url: W.location.href, title: d.title || 'Google Flow' });
const todasTabs = () => [tab7(), ...TABS_EXTRA.map(clone)];
function parcharSW(C) {
  const ch = C.ctx.chrome;
  ch.tabs.query = async (q = {}) => todasTabs().filter((t) => (!q.url || [].concat(q.url).some((u) => globRx(u).test(t.url))) && (q.active === undefined || t.active === q.active));
  ch.tabs.get = async (id) => { const t = todasTabs().find((x) => x.id === id); if (!t) throw new Error('No tab with id: ' + id + '.'); return t; };
  ch.tabs.create = async (o) => { const t = { id: 100 + CREADAS.length, windowId: 1, active: !!o.active, url: o.url, title: '' }; CREADAS.push(clone(t)); TABS_EXTRA.push(t); return t; };
  ch.tabs.update = async (id, o) => { if (o && o.active) ENFOCADAS.push(id); return ch.tabs.get(id); };
  const sm0 = ch.tabs.sendMessage, rl0 = ch.tabs.reload;   // (0.6.1 G3) una pestaña CALLADA no contesta (como en Chrome) y su F5 se anota
  ch.tabs.sendMessage = (id, msg) => (CALLADAS.has(id) ? Promise.reject(new Error('Could not establish connection. Receiving end does not exist.')) : sm0(id, msg));
  ch.tabs.reload = async (id) => { if (CALLADAS.has(id)) { F5_CALLADAS.push(id); return; } return rl0(id); };
  const dbg = ch.debugger;
  const at0 = dbg.attach, de0 = dbg.detach, sc0 = dbg.sendCommand;
  dbg.attach = async (t, v) => { DBG.push('attach:' + t.tabId); return at0(t, v); };
  dbg.detach = async (t) => { DBG.push('detach:' + t.tabId); return de0(t); };
  dbg.sendCommand = async (t, m, p) => {
    if (m === 'Page.getLayoutMetrics') { DBG.push(m); return { cssVisualViewport: { clientWidth: 1600, clientHeight: 900, pageX: 0, pageY: 0 }, visualViewport: { clientWidth: 1600, clientHeight: 900 } }; }
    if (m === 'Page.captureScreenshot') { DBG.push(m + ':' + JSON.stringify(p)); return { data: JPG_B64 }; }
    return sc0(t, m, p);
  };
  C.ctx.crypto = crypto.webcrypto;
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
    for (let k = 0; k < 40; k++) tarjeta(`<img data-media-id="x${k}" src="https://flow.google.com/asb/x${k}=s512" alt="Generated image"><button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button>`);
    tarjeta('<flow-video-tile><video src="https://flow.google.com/asb/vid1=s512"></video></flow-video-tile><button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button>');
    tarjeta('<img data-media-id="fav1" src="https://flow.google.com/asb/fav1=s512" alt="Generated image"><button aria-label="Eliminar favorito">favorite</button><button aria-label="Más opciones">more</button>');
    tarjeta(`<span>${RECHAZO_TXT}</span><button aria-label="Más opciones">more</button>`);
    tarjeta('<span>57 %</span><button aria-label="Más opciones">more</button>');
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
    dice(txt, /costo 0 puntos/, 'costo');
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
    const nd = DBG.filter((x) => x === 'detach:7').length;
    const c = await puente('captura');
    chequeo(c && c.ok && c.jpg_b64 === JPG_B64 && c.ancho <= 1280, 'captura en la corrida: ' + JSON.stringify(c).slice(0, 200));
    chequeo(!ya || DBG.filter((x) => x === 'detach:7').length === nd, 'captura SOLTÓ el depurador que la corrida tenía adjunto');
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
    chequeo(DBG.includes('attach:7') && DBG.includes('detach:7'), 'captura sin depurador previo: adjunta y SUELTA (' + DBG.join(',') + ')');
    const shot = DBG.find((x) => x.startsWith('Page.captureScreenshot')) || '';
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
    dice(txt, /flow\.google\.com\/project\/25c52755-2314-493b-8349-f910aa55fc9d/, 'ruta sin query');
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
    TABS_EXTRA.push({ id: 8, windowId: 1, active: false, url: 'https://flow.google.com/project/otro', title: 'Otro — Flow' });
    await cargar({ ugc: 2 });
    FLOW.alEnviar = (g) => (g === 1 ? { dura: 12000 } : null);
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 40e3, '1 envío');
    await rechaza('enfocar', { pestana: 8 }, /quedaría atrás/, 'enfocar 8');
    await rechaza('enfocar', {}, /falta el número/, 'enfocar sin número');
    chequeo(!ENFOCADAS.length, 'se enfocó sin --forzar: ' + ENFOCADAS.join());
    let r = await puente('enfocar', { pestana: 8, forzar: true });
    chequeo(r && r.ok && r.pestana === 8 && ENFOCADAS.join() === '8', 'enfocar 8 --forzar: ' + JSON.stringify(r) + ' · ' + ENFOCADAS.join());
    chequeo(logTiene(/Al frente la pestaña 8 \/project\/otro \(Claude, puente\)/), 'registro sin «Al frente la pestaña 8»');
    r = await puente('abrir', { url: 'https://flow.google.com/project/nuevo' });
    chequeo(r && r.ok && r.al_frente === false && CREADAS.length === 1 && CREADAS[0].active === false, 'abrir con la cola corriendo (atrás): ' + JSON.stringify(r) + ' · ' + JSON.stringify(CREADAS));
    chequeo(logTiene(/Abrí https:\/\/flow\.google\.com\/project\/nuevo en segundo plano \(la cola corre\) \(Claude, puente\)/), 'registro sin «Abrí … en segundo plano»');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(RECARGAS.f5.length === 0, 'F5: ' + JSON.stringify(RECARGAS.f5));
    verdadOk();
    return 'enfocadas ' + ENFOCADAS.join() + ' · creadas ' + CREADAS.map((t) => t.id + (t.active ? '▶' : '·')).join();
  },
  async 'v2l-abrir'() {   // abrir SÓLO https://flow.google.com (sin puerto, sin usuario); sin texto de costo, F5 y abrir van (decisión 1)
    $('#costo').textContent = '';
    const malas = ['https://evil.com/project/x', 'http://flow.google.com/project/x', 'https://flow.google.com.evil.com/x', 'https://user@flow.google.com/x', 'https://user:pw@flow.google.com/x',
      'https://flow.google.com:444/x', 'https://flow.google.com:8443/x', 'javascript:alert(1)', 'chrome://extensions', 'file:///C:/x', 'flow.google.com/project/x', '', 'https://labs.google/fx/tools/flow'];
    for (const u of malas) await rechaza('abrir', { url: u }, /Sólo abro https:\/\/flow\.google\.com/, 'abrir «' + u + '»');
    chequeo(!CREADAS.length, 'se abrió una URL mala: ' + JSON.stringify(CREADAS));
    let r = await puente('abrir', { url: 'https://flow.google.com/project/nuevo?token=SECRETO7#x' });
    chequeo(r && r.ok && r.ruta === 'https://flow.google.com/project/nuevo' && r.al_frente === true && CREADAS.length === 1 && CREADAS[0].active === true, 'abrir Flow: ' + JSON.stringify(r) + ' · ' + JSON.stringify(CREADAS));
    sinRastros(JSON.stringify(r) + (store.log || []).join('\n'), 'abrir');
    chequeo(logTiene(/Abrí https:\/\/flow\.google\.com\/project\/nuevo \(Claude, puente\)/), 'registro sin «Abrí …»');
    const txt = await mirarTxt('sin costo');
    dice(txt, /costo SIN TEXTO de costo/, 'sin costo');
    r = await puente('f5');
    chequeo(r && r.ok && (r.f5 || []).join() === '7', 'f5 sin texto de costo (decisión 1: va): ' + JSON.stringify(r).slice(0, 300));
    await esperar(1500);
    chequeo(RECARGAS.f5.length === 1, 'F5: ' + JSON.stringify(RECARGAS.f5));
    r = await puente('enfocar', { pestana: 7 });
    chequeo(r && r.ok && ENFOCADAS.join() === '7', 'enfocar 7 sin costo: ' + JSON.stringify(r));
    return malas.length + ' URLs malas rechazadas · abrió ' + JSON.stringify(CREADAS.map((t) => t.id));
  },
  async 'v2l-costo'() {   // costo ≠ 0 en la pestaña: f5 / enfocar de ESA pestaña no; mirar lo marca ⚠
    $('#costo').textContent = 'La generación consumirá 20 puntos';
    await esperar(500);
    const txt = await mirarTxt('costo');
    dice(txt, /costo 20 puntos ⚠ ≠ 0/, 'costo');
    await rechaza('f5', {}, /COSTO de 20 puntos/, 'costo');
    await rechaza('f5', { forzar: true }, /COSTO de 20 puntos/, 'costo --forzar');
    await rechaza('enfocar', { pestana: 7, forzar: true }, /COSTO de 20 puntos/, 'costo enfocar');
    await esperar(800);
    nadaActuo('costo', 0);
    return txt.split('\n')[1].slice(0, 120);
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
  async 'v2l-modelo-no-esta'() {   // Flow no ofrece Lite [Lower Priority]: PAUSA sin enviar video (la imagen sí); el Seguir del puente reintenta Lite LP, nunca otro
    const quitar = new W.MutationObserver(() => { for (const m of [...d.querySelectorAll('#mm [role=menuitem]')]) if (/Lower Priority/.test(m.textContent)) m.remove(); });
    quitar.observe($('#mm'), { childList: true, subtree: true });
    await cargar({ broll: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'pausa', 150e3, 'pausa por el modelo');
    chequeo(logTiene(/⏸ MODELO: .*no lo ofrece/), 'registro sin «⏸ MODELO: … no lo ofrece»: ' + (store.log || []).slice(-5).join(' | '));
    chequeo(/Lower Priority/.test(run().msg || ''), 'la pausa no nombra el modelo: ' + run().msg);
    await esperar(3000);
    chequeo(estado() === 'pausa' && !videos().length && ENVIOS.some((e) => !e.video), 'pausa ' + estado() + ' · videos ' + videos().length + ' · imágenes ' + ENVIOS.filter((e) => !e.video).length);
    const nPausas = (store.log || []).filter((l) => /⏸ MODELO/.test(l)).length;
    let r = await puente('seguir');   // decisión 3: el Seguir del puente sólo REINTENTA Lite LP
    chequeo(r && r.ok, 'Seguir del puente con la pausa del modelo: ' + JSON.stringify(r));
    await hasta(() => (store.log || []).filter((l) => /⏸ MODELO/.test(l)).length > nPausas && estado() === 'pausa', 60e3, '2.ª pausa por el modelo');
    chequeo(!videos().length, 'tras Seguir salió video con otro modelo: ' + videos().map((e) => e.modelo).join());
    quitar.disconnect();   // Flow lo ofrece otra vez
    r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del puente (2): ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(videos().length === 1, 'videos ' + videos().length + ' (1)');
    todosLP('no está');
    verdadOk();
    return 'pausas ' + (store.log || []).filter((l) => /⏸ MODELO/.test(l)).length + ' · videos ' + videos().map((e) => e.modelo).join();
  },
  async 'v2l-modelo-no-confirma'() {   // el compositor no confirma Lite LP (vuelve a «Lite» a secas): PAUSA, 0 videos; Leandro sigue y sale con LP
    const boton = $('[aria-label="Seleccionar familia de modelos"]');
    const volver = new W.MutationObserver(() => { if (/Lower Priority/.test(boton.textContent)) boton.textContent = 'Veo 3.1 - Lite'; });
    volver.observe(boton, { childList: true, characterData: true, subtree: true });
    await cargar({ ugc: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'pausa', 120e3, 'pausa por el modelo');
    chequeo(logTiene(/⏸ MODELO: /), 'registro sin «⏸ MODELO»: ' + (store.log || []).slice(-5).join(' | '));
    await esperar(3000);
    chequeo(estado() === 'pausa' && !ENVIOS.length, 'pausa ' + estado() + ' · envíos ' + ENVIOS.map((e) => e.modelo).join());
    volver.disconnect();
    modelo = 'Veo 3.1 - Lite';   // Flow quedó en Lite a secas (10 puntos)
    costo();
    const r = await panel('seguir');
    chequeo(r && r.ok, 'Seguir del panel: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(videos().length === 1, 'videos ' + videos().length + ' (1)');
    todosLP('no confirma');
    verdadOk();
    return 'motivo «' + ((store.log || []).find((l) => /⏸ MODELO/.test(l)) || '').slice(0, 130) + '»';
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

(async () => {
  let resumen = '';
  try {
    if (!E[MODO]) throw new Error('escenario desconocido: ' + MODO);
    CF = require(EXT + 'comun.js');
    store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0] };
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
