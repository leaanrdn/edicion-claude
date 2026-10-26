// Cola Flow — content script: corre la cola de una tanda DENTRO de la pestaña de Flow, con Leandro mirando.
// El service worker (background.js) sólo hace el clic real, nombra las descargas y guarda el manifiesto.
// Selectores, textos y tiempos: selectores.json (si Flow cambia la página, se arregla AHÍ). Mapa: ../FLOW-MAPA.md.
// ⚠ 26-10: probado contra una MAQUETA del DOM medido (jsdom), NO contra Flow real.
// Es RITMO, no camuflaje: no falsea nada ni resuelve desafíos. Desafío a la vista, «actividad inusual», error de
// Flow o costo ≠ 0 → frena la cola, avisa en el panel y NO reintenta sola.
(() => {
  'use strict';
  if (window.__colaFlow) return;
  window.__colaFlow = true;

  const S = chrome.storage.local;
  const VERSION = chrome.runtime.getManifest().version;
  const SESION = Math.random().toString(36).slice(2, 8);   // para claves de tarjeta que sólo valen en esta carga

  let SEL = null;          // selectores.json
  let X = {};              // su sección «ext»
  let T = {};              // sus «tiempos»
  let N = 3;               // variantes por envío (x3)
  let CFG = {};
  let TAB = null;
  let TANDA = '';
  let corriendo = false;
  let parar = null;        // motivo del frenado, o null
  let enPausa = false;
  let mano = null;         // {res, rej} mientras se espera la mano de Leandro
  let eleccion = null;     // fn(n) mientras se espera la elección desde el panel
  let msgEspera = '';
  let urlInicio = '';
  let escala = 1;          // px CSS → coordenadas de CDP (se calibra con el mousemove real)
  let latido = null;
  const insignias = [];

  class Stop extends Error {}     // frena la cola: el ítem queda «parado» y retoma desde su fase
  class Salteo extends Error {}   // el ítem no se puede correr (le faltan datos): queda «inválido» y la cola sigue

  // ------------------------------------------------------------------ utilidades
  const raw = (ms) => new Promise((r) => setTimeout(r, ms));
  const azar = (rg) => {
    const a = Number(rg && rg[0]) || 0;
    const b = Number(rg && rg[1]);
    const hi = Number.isFinite(b) ? b : a;
    return a + Math.random() * Math.max(0, hi - a);
  };
  const norm = (s) => String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '')
    .replace(/[‐-―−]/g, '-').toLowerCase().replace(/\s+/g, ' ').trim();
  const txt = (el) => String((el && (el.innerText != null ? el.innerText : el.textContent)) || '').replace(/\s+/g, ' ').trim();
  const qsa = (sel, root) => Array.from((root || document).querySelectorAll(sel));
  const rx = (s, f) => new RegExp(s, f || '');
  const corto = (s) => String(s || '').split('/').pop();
  const hora = () => {
    const d = new Date();
    const p = (n) => String(n).padStart(2, '0');
    return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())} ${p(d.getHours())}:${p(d.getMinutes())}:${p(d.getSeconds())}`;
  };
  function vis(el) {
    if (!el || !el.isConnected) return false;
    const r = el.getBoundingClientRect();
    if (!(r.width > 0 && r.height > 0)) return false;
    const cs = getComputedStyle(el);
    return cs.visibility !== 'hidden' && cs.display !== 'none';
  }
  const enPantalla = (el) => {
    const r = el.getBoundingClientRect();
    return r.bottom > 0 && r.right > 0 && r.top < innerHeight && r.left < innerWidth;
  };
  const textoPagina = () => {
    const b = document.body;
    return norm(b ? (b.innerText != null ? b.innerText : b.textContent) : '');
  };
  // huella de una URL sin query ni sufijo de tamaño (=s512-rw): compara medios SIN guardar URLs
  function huella(u) {
    const s = String(u || '').split(/[?#]/)[0].replace(/=[\w-]+$/, '');
    if (!s) return '';
    let h = 0x811c9dc5;
    for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; }
    return h.toString(16);
  }

  // ------------------------------------------------------------------ estado (chrome.storage.local)
  // leer-modificar-escribir EN SERIE: el latido, el log y el progreso no se pisan entre sí
  let cerrojo = Promise.resolve();
  function enSerie(fn) {
    const p = cerrojo.then(() => fn());
    cerrojo = p.catch(() => {});
    return p;
  }
  const leer = async (k) => (await S.get(k))[k];
  const setRun = (patch) => enSerie(async () => {
    const run = (await leer('run')) || {};
    await S.set({ run: { ...run, ...patch } });
  });
  const log = (m) => enSerie(async () => {
    const l = (await leer('log')) || [];
    l.push(hora().slice(11) + ' ' + m);
    await S.set({ log: l.slice(-150) });
  });
  async function prog(id) { return ((await leer('prog')) || {})[id] || {}; }
  const setProg = (id, patch) => enSerie(async () => {
    const p = (await leer('prog')) || {};
    p[id] = { ...(p[id] || {}), ...patch };
    await S.set({ prog: p });
    return p[id];
  });

  function bg(msg) {
    return new Promise((res) => {
      try {
        chrome.runtime.sendMessage(msg, (r) => {
          const e = chrome.runtime.lastError;
          res(e ? { ok: false, error: e.message } : r || { ok: false, error: 'sin respuesta' });
        });
      } catch (e) {
        res({ ok: false, error: 'la extensión se recargó: recargá esta pestaña' });
      }
    });
  }

  // ------------------------------------------------------------------ ritmo, pausa y frenado
  async function gate() {   // devuelve los ms que estuvo en pausa (para no comerse los tiempos de espera)
    if (parar) throw new Stop(parar);
    if (urlInicio && location.href.split(/[?#]/)[0] !== urlInicio) throw new Stop('Cambió la página de Flow: frené');
    let ms = 0;
    while (enPausa) {
      await raw(300);
      ms += 300;
      if (parar) throw new Stop(parar);
    }
    return ms;
  }
  async function dormir(ms) {
    let fin = Date.now() + ms;
    for (;;) {
      fin += await gate();
      const r = fin - Date.now();
      if (r <= 0) return;
      await raw(Math.min(250, r));
    }
  }
  const pausaAccion = () => dormir(azar(CFG.pausaAccion) * 1000);
  async function esperar(fn, seg, que, cadaMs) {
    let t0 = Date.now();
    for (;;) {
      t0 += await gate();
      const v = await fn();
      if (v) return v;
      if (Date.now() - t0 > seg * 1000) throw new Error('No aparece ' + que);
      await raw(cadaMs || 300);
    }
  }
  // un intento que puede fallar sin frenar (pero un Stop siempre pasa)
  const blando = (p, def = null) => p.catch((e) => { if (e instanceof Stop) throw e; return def; });

  // ------------------------------------------------------------------ señales de frenado
  function contar(t, lista) {
    const c = {};
    for (const s of lista || []) {
      const n = norm(s);
      let k = 0;
      for (let i = t.indexOf(n); n && i >= 0; i = t.indexOf(n, i + n.length)) k++;
      c[n] = k;
    }
    return c;
  }
  let baseErr = {};   // los errores que YA estaban en la página (tarjetas viejas) no frenan; uno NUEVO sí
  const marcarBase = () => { baseErr = contar(textoPagina(), X.senales_error); };
  function hayDesafio() {
    return qsa(X.recaptcha_css || "iframe[src*='recaptcha'][src*='bframe']").some((f) => {
      if (!vis(f) || !enPantalla(f)) return false;
      if (X.recaptcha_ignorar_css && f.closest(X.recaptcha_ignorar_css)) return false;   // el sello chico de abajo
      const r = f.getBoundingClientRect();
      return r.width >= 150 && r.height >= 60;
    });
  }
  function frenos() {
    if (hayDesafio()) throw new Stop('Desafío de Google a la vista: frené');
    const t = textoPagina();
    for (const s of X.senales_desafio || []) if (t.includes(norm(s))) throw new Stop('Flow dice «' + s + '»: frené');
    const c = contar(t, X.senales_error);
    for (const k of Object.keys(c)) {
      if (c[k] > (baseErr[k] || 0)) throw new Stop('Flow dice «' + k + '»: frené (tocá el ítem para reenviarlo)');
    }
  }
  function contarEnCurso() {
    const t = textoPagina();
    let n = (t.match(/\b\d{1,3} ?%/g) || []).length;
    for (const v of Object.values(contar(t, X.senales_en_curso))) n += v;
    return n;
  }
  const enCurso = (tile) => {
    const t = norm(txt(tile));
    return /\b\d{1,3} ?%/.test(t) || (X.senales_en_curso || []).some((s) => t.includes(norm(s)));
  };

  // ------------------------------------------------------------------ clic real (chrome.debugger)
  let ultimoMov = null;
  window.addEventListener('mousemove', (e) => {
    if (e.isTrusted) ultimoMov = { x: e.clientX, y: e.clientY, t: e.target };
  }, true);
  const centro = (el) => {
    const r = el.getBoundingClientRect();
    return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
  };
  const contiene = (el, h) => !!h && (h === el || el.contains(h));

  // mueve el mouse de CDP a (x, y) en px CSS y devuelve el mousemove REAL que llegó a la página
  async function moverA(x, y) {
    let r = await bg({ type: 'mover', x: Math.max(0, x - 4) * escala, y: Math.max(0, y - 4) * escala });
    if (!r.ok) throw new Error('Clic real: ' + r.error);
    await raw(40);
    ultimoMov = null;
    r = await bg({ type: 'mover', x: x * escala, y: y * escala });
    if (!r.ok) throw new Error('Clic real: ' + r.error);
    for (let i = 0; i < 24 && !ultimoMov; i++) await raw(25);
    return ultimoMov;
  }
  async function hover(el) {
    if (el.scrollIntoView) el.scrollIntoView({ block: 'center', inline: 'center' });
    await raw(150);
    const c = centro(el);
    return moverA(c.x, c.y);
  }

  async function clicReal(el, que) {
    for (let i = 0; i < 4; i++) {
      await gate();
      if (!el.isConnected) throw new Error('Se fue de la página: ' + que);
      if (el.scrollIntoView) el.scrollIntoView({ block: 'center', inline: 'center' });
      await raw(200);
      if (!vis(el)) throw new Error('No se ve ' + que);
      const { x, y } = centro(el);
      if (!contiene(el, document.elementFromPoint(x, y))) { await raw(500); continue; }   // algo lo tapa
      const ev = await moverA(x, y);
      if (!ev) throw new Error('El clic real no llega a la página (' + que + ')');
      if (Math.abs(ev.x - x) > 3 || Math.abs(ev.y - y) > 3) {
        // la página escalada (devicePixelRatio, zoom): recalibro con lo que llegó y vuelvo a medir
        const kx = ev.x > 20 ? (x * escala) / ev.x : null;
        const ky = ev.y > 20 ? (y * escala) / ev.y : null;
        const k = kx && ky ? (Math.abs(kx - ky) / kx < 0.05 ? (kx + ky) / 2 : null) : kx || ky;
        if (k && k > 0.2 && k < 5) { escala = k; await log('Clic real: escala ' + k.toFixed(3)); }
        continue;
      }
      if (!contiene(el, ev.t)) { await raw(400); continue; }
      const r = await bg({ type: 'clic', x: x * escala, y: y * escala });
      if (!r.ok) throw new Error('Clic real: ' + r.error);
      await raw(250);
      return;
    }
    throw new Error('No pude hacer clic real en ' + que);
  }

  function escape() {
    const t = document.activeElement || document.body;
    for (const type of ['keydown', 'keyup']) {
      t.dispatchEvent(new KeyboardEvent(type, { key: 'Escape', code: 'Escape', keyCode: 27, bubbles: true, cancelable: true }));
    }
  }

  // ------------------------------------------------------------------ la mano de Leandro / elección
  async function pedirMano(msg) {
    msgEspera = msg;
    await setRun({ estado: 'espera', msg });
    await log('Falta tu mano: ' + msg);
    try {
      await new Promise((res, rej) => { mano = { res, rej }; });
    } finally {
      mano = null;
      msgEspera = '';
    }
    await setRun({ estado: 'corriendo', msg: '' });
  }

  function pintarInsignias(ns) {
    ns.forEach((o, i) => {
      let b = insignias[i];
      if (!b) {
        b = document.createElement('div');
        b.setAttribute('data-cola-flow', '');
        b.style.cssText = 'position:fixed;z-index:2147483647;pointer-events:none;background:#C8941E;color:#1A1A1A;' +
          'font:700 18px/1 system-ui,sans-serif;padding:5px 10px;border-radius:12px;box-shadow:0 1px 4px rgba(0,0,0,.45)';
        document.documentElement.appendChild(b);   // fuera de <body>: no entra en el texto que se vigila
        insignias[i] = b;
      }
      const r = o.el.getBoundingClientRect();
      b.textContent = String(i + 1);
      b.style.left = Math.round(r.left + 8) + 'px';
      b.style.top = Math.round(r.top + 8) + 'px';
      b.style.display = r.width > 0 && r.bottom > 0 && r.top < innerHeight ? 'block' : 'none';
    });
    insignias.slice(ns.length).forEach((b) => { b.style.display = 'none'; });
  }
  function quitarInsignias() { insignias.splice(0).forEach((b) => b.remove()); }

  // ------------------------------------------------------------------ ajustes y modelo
  const ETIQUETAS = () => ((SEL.sel.ajustes && SEL.sel.ajustes.textos) || []).map(norm);
  const coincide = (t, label) => { t = norm(t); const l = norm(label); return t === l || t.endsWith(' ' + l); };
  const radios = () => {
    const et = ETIQUETAS();
    return qsa(SEL.sel.ajustes.radios).filter((r) => vis(r) && (!et.length || et.some((l) => coincide(txt(r), l))));
  };
  const radio = (label) => radios().find((e) => coincide(txt(e), label));

  async function abrirAjustes() {
    if (radios().length) return;
    const b = qsa(SEL.sel.ajustes.css).find(vis);
    if (!b) throw new Error('No encuentro el botón de ajustes');
    b.click();
    await esperar(() => radios().length > 0, T.timeout_selector_s || 15, 'el panel de ajustes');
    await raw(250);
  }
  async function cerrarAjustes() {
    if (!radios().length) return;
    const b = qsa(SEL.sel.ajustes.css).find(vis);
    if (b) b.click();
    await raw(400);
    if (radios().length) escape();
    await raw(300);
  }
  async function ajuste(label) {
    await abrirAjustes();
    const r = radio(label);
    if (!r) throw new Error('No encuentro el ajuste «' + label + '»');
    if (r.getAttribute('aria-checked') === 'true') return;
    r.click();
    await esperar(() => { const x = radio(label); return x && x.getAttribute('aria-checked') !== 'false'; }, 5, 'que quede «' + label + '»');
    await pausaAccion();
  }
  async function modoSigue(label) {   // ¿sigue marcado ese modo? (null = no se pudo saber)
    await abrirAjustes();
    const r = radio(label);
    const v = r ? r.getAttribute('aria-checked') : null;
    await cerrarAjustes();
    return v === null ? null : v === 'true';
  }

  async function modelo(nombre) {
    const n = norm(nombre);
    const lp = n.includes('lower priority');
    const ok = (t) => { t = norm(t); return t.includes(n) && (lp || !t.includes('lower priority')); };
    let b = qsa(SEL.sel.modelo.css).find(vis);
    if (!b) { await abrirAjustes(); b = qsa(SEL.sel.modelo.css).find(vis); }
    if (!b) throw new Error('No encuentro el selector de modelo');
    if (ok(txt(b))) return;
    b.click();
    await esperar(() => qsa(SEL.sel.modelo.opcion).some(vis), T.timeout_selector_s || 15, 'el menú de modelos');
    const ops = qsa(SEL.sel.modelo.opcion).filter((e) => vis(e) && ok(txt(e))).sort((a, c) => txt(a).length - txt(c).length);
    if (!ops.length) { escape(); throw new Error('No hay modelo «' + nombre + '»'); }
    ops[0].click();
    const listo = await blando(esperar(() => { const x = qsa(SEL.sel.modelo.css).find(vis); return x && ok(txt(x)); }, 5, 'el modelo'), false);
    if (!listo) await log('⚠ no pude confirmar el modelo «' + nombre + '» (el costo igual se lee antes de enviar)');
    await pausaAccion();
  }

  // ------------------------------------------------------------------ tarjetas de la grilla
  const MENU = () => SEL.sel.menu_tarjeta.css;
  const fuera = (e) => !!e.closest(X.fuera_de_grilla_css || '[role=listbox],[role=menu],[role=dialog]');
  // la tarjeta = el ancestro más chico que tiene UN «Más opciones»
  function contenedor(el) {
    let e = el;
    for (let i = 0; i < 10 && e && e !== document.body; i++) {
      const n = e.querySelectorAll(MENU()).length;
      if (n === 1) return e;
      if (n > 1) return null;
      e = e.parentElement;
    }
    return null;
  }
  const GENERICO = /^(generated image|imagen generada|image|imagen|video|v[ií]deo|cancel)$/i;
  function tituloTarjeta(tile) {
    const malos = /favorito|petici|opciones|reutilizar|descargar|eliminar|reproducir|play/i;
    for (const e of qsa('[aria-label]', tile)) {
      const a = (e.getAttribute('aria-label') || '').trim();
      if (a && !malos.test(a) && !GENERICO.test(a)) return a;
    }
    for (const i of qsa('img[alt]', tile)) {
      const a = (i.getAttribute('alt') || '').trim();
      if (a && !GENERICO.test(a)) return a;
    }
    return '';
  }
  function tarjetasImagen() {
    const vistos = new Set();
    const out = [];
    for (const img of qsa(SEL.sel.tarjeta_imagen.css)) {
      if (fuera(img) || img.closest(X.tile_video_css || 'flow-video-tile')) continue;
      const id = img.getAttribute('data-media-id');
      if (!id || vistos.has(id)) continue;
      // sin «Más opciones» en el DOM (¿sólo aparece con el mouse?): el ítem de grilla más cercano
      const tile = contenedor(img) || img.closest('[role=listitem],[role=gridcell],li') || img.parentElement;
      if (!tile) continue;
      vistos.add(id);
      out.push({ key: 'm:' + id, el: img, tile, srcH: huella(img.currentSrc || img.src) });
    }
    return out;
  }
  const idsElem = new WeakMap();
  let nElem = 0;
  function claveVideo(tile, el) {
    const m = tile.querySelector('[data-media-id]');
    if (m) return 'm:' + m.getAttribute('data-media-id');
    const v = tile.querySelector('video');
    const s = v && (v.currentSrc || v.getAttribute('src') || (v.querySelector('source[src]') || {}).src || v.getAttribute('poster'));
    const i = tile.querySelector('img[src]');
    const u = s || (i && (i.currentSrc || i.src));
    if (u) return 'u:' + huella(u);
    if (!idsElem.has(el)) idsElem.set(el, ++nElem);   // sin medio a la vista: identidad del elemento (sólo esta carga)
    return 'e:' + SESION + ':' + idsElem.get(el);
  }
  function tarjetasVideo() {
    return qsa(X.tile_video_css || 'flow-video-tile').filter((t) => !fuera(t)).map((t) => {
      const tile = contenedor(t) || t;
      return { key: claveVideo(tile, t), el: t, tile };
    });
  }
  const lista = (tipo) => (tipo === 'imagen' ? tarjetasImagen() : tarjetasVideo());
  const esFavorito = (o) => !!o.tile.querySelector(SEL.sel.favorito.si);
  const terminada = (o) => !enCurso(o.tile) && (o.key.startsWith('m:') || !!o.tile.querySelector('video, img'));

  function foto(tipo) {
    return { tipo, keys: lista(tipo).map((o) => o.key), orden: null, enCurso: contarEnCurso() };
  }
  function fotoValida(snap) {   // tras recargar: ¿las claves de la foto siguen sirviendo?
    if (!snap || !Array.isArray(snap.keys)) return false;
    if (!snap.keys.length) return true;
    const ks = new Set(lista(snap.tipo).map((o) => o.key));
    return snap.keys.some((k) => ks.has(k));
  }
  // tarjetas que no estaban en la foto. Las nuevas salen todas juntas arriba (o abajo): lo que aparece del otro lado
  // de las viejas es una tarjeta vieja que entró al DOM por scroll (grilla virtual), no una nueva.
  function nuevas(snap) {
    const todas = lista(snap.tipo);
    const ks = new Set(snap.keys);
    let ns = todas.filter((o) => !ks.has(o.key));
    const viejas = todas.filter((o) => ks.has(o.key));
    if (ns.length && viejas.length) {
      if (!snap.orden) {
        snap.orden = ns[0].tile.compareDocumentPosition(viejas[0].tile) & Node.DOCUMENT_POSITION_FOLLOWING ? 'primero' : 'ultimo';
      }
      const ref = snap.orden === 'primero' ? viejas[0].tile : viejas[viejas.length - 1].tile;
      ns = ns.filter((o) => (snap.orden === 'primero'
        ? o.tile.compareDocumentPosition(ref) & Node.DOCUMENT_POSITION_FOLLOWING
        : ref.compareDocumentPosition(o.tile) & Node.DOCUMENT_POSITION_FOLLOWING));
    }
    return ns;
  }
  async function botonMenu(o) {
    let b = o.tile.querySelector(MENU());
    if (!b || !vis(b)) {
      await blando(hover(o.tile));   // los controles de la tarjeta pueden aparecer recién con el mouse encima
      await raw(600);
      b = o.tile.querySelector(MENU());
    }
    return b;
  }
  const itemMenu = (re) => qsa(X.menu_items_css || '[role=menuitem]').find((e) => vis(e) && rx(re).test(norm(txt(e))));
  const botonRx = (re) => qsa('button, [role=button]').find((b) => vis(b) && rx(re).test(norm(txt(b))));

  // ------------------------------------------------------------------ ingredientes / fotograma
  const chips = () => qsa(X.chip_css).filter(vis);
  const opciones = () => qsa(X.opciones_css || '[role=listbox] [role=option]').filter(vis);

  async function quitarChips() {
    for (let i = 0; i < 10 && chips().length; i++) {
      const n = chips().length;
      const x = chips()[0].querySelector(X.chip_quitar_css || 'img[alt=cancel]');
      if (!x) throw new Error('No encuentro la cruz para sacar el ingrediente');
      await clicReal(x, 'la cruz del ingrediente');
      await esperar(() => chips().length < n, 6, 'que se vaya el ingrediente');
      await pausaAccion();
    }
  }
  function buscarTarjeta(ref) {
    const ts = tarjetasImagen();
    if (ref.key) {
      const t = ts.find((o) => o.key === ref.key);
      if (t) return t;
    }
    if (ref.titulo) {
      const t = norm(ref.titulo);
      const m = ts.filter((o) => norm(tituloTarjeta(o.tile) + ' ' + (o.el.getAttribute('alt') || '')).includes(t));
      if (m.length === 1) return m[0];
    }
    return null;
  }
  function opcionDe(ref) {
    const ops = opciones();
    if (ref.srcH) {
      const m = ops.filter((o) => qsa('img', o).some((i) => huella(i.currentSrc || i.src) === ref.srcH));
      if (m.length === 1) return m[0];
    }
    if (!ref.titulo) return null;
    const t = norm(ref.titulo);
    let m = ops.filter((o) => norm(txt(o) + ' ' + (o.getAttribute('aria-label') || '') + ' ' +
      qsa('img[alt]', o).map((i) => i.getAttribute('alt')).join(' ')).includes(t));
    if (m.length > 1) {   // mismo título (las 3 de un envío): manda la marca «favorite» (el ❤)
      const f = m.filter((o) => /(^| )favorite( |$)/.test(norm(txt(o))));
      if (f.length) m = f;
    }
    return m.length === 1 ? m[0] : null;   // ambiguo → no adivina
  }
  const inicioVacio = () => {
    const b = botonRx(X.inicio_regex || '^(\\S+ )?inicio$');
    return !!b && !b.querySelector('img');
  };
  async function escribirEn(el, texto) {
    el.focus();
    if (el.select) el.select(); else document.execCommand('selectAll', false, null);
    document.execCommand('insertText', false, texto);
    if ('value' in el && el.value !== texto) {
      const d = Object.getOwnPropertyDescriptor(Object.getPrototypeOf(el), 'value');
      if (d && d.set) d.set.call(el, texto);
      el.dispatchEvent(new Event('input', { bubbles: true }));
    }
    await raw(700);
  }

  // A) la tarjeta → «Más opciones» → «Añadir a la petición»
  async function porMenu(t, antes, modo) {
    const mb = await botonMenu(t);
    if (!mb) return false;
    mb.click();
    const it = await blando(esperar(() => itemMenu(X.anadir_menu_regex || 'anadir a (la )?peticion'), 5, '«Añadir a la petición»'));
    if (!it) { escape(); return false; }
    it.click();
    if (!(await blando(esperar(() => chips().length > antes, 6, 'el ingrediente'), false))) return false;
    if (modo === 'Imagen') { await pausaAccion(); return true; }
    const sigue = await modoSigue(modo);
    const enInicio = modo !== 'Fotogramas' || !inicioVacio();
    if (sigue !== false && enInicio) { await pausaAccion(); return true; }
    await log('· el menú la puso en otro lugar: la saco y voy por la lista');
    await quitarChips();
    await ajuste(modo);
    await cerrarAjustes();
    return false;
  }
  // B) «Inicio» / «Añadir ingredientes» → lista de recursos → la opción → «Añadir a petición»
  async function porLista(ref, antes, modo) {
    const abridor = modo === 'Fotogramas'
      ? botonRx(X.inicio_regex || '^(\\S+ )?inicio$')
      : qsa(SEL.sel.ingrediente.css).find(vis);
    if (!abridor) return false;
    await clicReal(abridor, modo === 'Fotogramas' ? '«Inicio»' : '«Añadir ingredientes»');
    await esperar(() => opciones().length > 0, T.timeout_selector_s || 15, 'la lista de recursos');
    await pausaAccion();
    let op = opcionDe(ref);
    if (!op && ref.titulo) {
      const caja = qsa(X.buscar_recursos_css || "input[placeholder*='Buscar recursos']").find(vis);
      if (caja) {
        await escribirEn(caja, ref.titulo);
        op = await blando(esperar(() => opcionDe(ref), 6, 'la imagen en la lista'));
      }
    }
    if (!op) { escape(); return false; }
    await clicReal(op, 'la imagen de la lista');
    await pausaAccion();
    const conf = await blando(esperar(() => botonRx(X.anadir_boton_regex || '^(\\S+ )?anadir a (la )?peticion$'), 4, '«Añadir a petición»'));
    if (conf) { await clicReal(conf, '«Añadir a petición»'); await pausaAccion(); }
    return !!(await blando(esperar(() => chips().length > antes, 6, 'el ingrediente'), false));
  }
  // pone una imagen del proyecto como ingrediente (Imagen / Ingredientes) o como fotograma «Inicio» (Fotogramas).
  // idRef = el ítem dueño de esa imagen: si no la conocíamos por clave, se aprende del chip que quedó (así el
  // 2.º a-roll de la pieza ya no pide la mano).
  async function ponerImagen(ref, modo, que, idRef) {
    const antes = chips().length;
    let como = null;
    const t = buscarTarjeta(ref);
    if (t && (await blando(porMenu(t, antes, modo), false))) como = 'el menú de la tarjeta';
    else if (await blando(porLista(ref, antes, modo), false)) como = 'la lista';
    else {
      await pedirMano('Poné ' + que + (ref.titulo ? ' («' + ref.titulo + '»)' : '') + ' y tocá Seguir');
      if (chips().length <= antes) throw new Error('No quedó ' + que + ' en la petición');
      como = 'tu mano';
    }
    await log('· ' + que + ': por ' + como);
    if (idRef && !ref.key) {
      const ch = chips()[chips().length - 1];
      const img = ch && ch.querySelector('img:not([alt=cancel])');
      const h = img ? huella(img.currentSrc || img.src) : '';
      const tile = h && tarjetasImagen().find((o) => o.srcH === h);
      if (h) await setProg(idRef, { ref_aprendida: { key: tile ? tile.key : null, srcH: h, titulo: ref.titulo || idRef } });
    }
  }
  async function refDe(id) {   // la imagen de otro ítem: la elegida en esta corrida, la aprendida, o por su nombre
    const p = await prog(id);
    return p.elegida || p.ref_aprendida || { titulo: id };
  }

  // ------------------------------------------------------------------ prompt, costo y envío
  async function prepararModo(modo, extras, nombreModelo) {
    await abrirAjustes();
    await ajuste(modo);
    for (const a of extras) await ajuste(a);
    await modelo(nombreModelo);
    await cerrarAjustes();
    await quitarChips();
  }
  async function escribirPrompt(texto) {
    const ed = await esperar(() => qsa(SEL.sel.prompt.css).find(vis), T.timeout_selector_s || 15, 'la caja del prompt');
    ed.focus();
    document.execCommand('selectAll', false, null);
    document.execCommand('insertText', false, texto);
    await raw(400);
    const a = norm(txt(ed));
    const b = norm(texto);
    if (a !== b && !(a.startsWith(b.slice(0, 40)) && a.endsWith(b.slice(-20)))) throw new Error('El prompt no quedó bien escrito');
    await pausaAccion();
  }
  function costos() {
    const re = rx(X.costo_regex || 'consumira\\s+(\\d+)\\s+punto', 'g');
    const fuentes = [textoPagina()];
    const ATR = ['aria-label', 'title', 'data-tooltip', 'aria-description', 'mattooltip'];
    for (const e of qsa(ATR.map((a) => `[${a}*="onsumir"]`).join(','))) {
      fuentes.push(norm(ATR.map((a) => e.getAttribute(a) || '').join(' ')));
    }
    const out = [];
    for (const f of fuentes) for (const m of f.matchAll(re)) out.push(parseInt(m[1], 10));
    return out;
  }
  async function leerCosto(boton) {
    let c = costos();
    if (!c.length) { await blando(hover(boton)); await raw(900); c = costos(); }       // ¿tooltip del botón?
    if (!c.length) { await abrirAjustes(); await raw(300); c = costos(); await cerrarAjustes(); }   // ¿panel de ajustes?
    if (!c.length) throw new Stop('No veo «La generación consumirá N puntos»: frené por las dudas');
    return Math.max(...c);
  }
  // envía y deja la foto de la grilla (persistida ANTES del clic: si la pestaña se recarga, no se reenvía)
  async function enviar(item, tipo, fase, campo) {
    await dormir(azar(CFG.pausaEnvio) * 1000);
    frenos();
    const b = await esperar(() => {
      const x = qsa(SEL.sel.enviar.css).find(vis);
      return x && !x.disabled && x.getAttribute('aria-disabled') !== 'true' ? x : null;
    }, T.timeout_selector_s || 15, '«Iniciar generación» habilitado');
    const puntos = await leerCosto(b);
    if (puntos !== 0) throw new Stop('Esta generación cuesta ' + puntos + ' puntos: frené');
    marcarBase();
    const snap = foto(tipo);
    const antes = (await prog(item.id)).fase || null;
    await setProg(item.id, { fase, [campo]: snap, ['t_' + fase]: hora(), ['puntos_' + tipo]: puntos });
    try {
      await clicReal(b, '«Iniciar generación»');
    } catch (e) {
      await setProg(item.id, { fase: antes });
      throw e;
    }
    return snap;
  }
  async function esperarGeneracion(item, snap, seg, campo) {
    const persistirOrden = async () => {
      if (snap.orden && !snap._guardada) { snap._guardada = true; await setProg(item.id, { [campo]: snap }); }
    };
    await esperar(() => { frenos(); return nuevas(snap).length > 0 || contarEnCurso() > (snap.enCurso || 0); },
      X.espera_arranque_s || 45, 'la generación', 1000)
      .catch((e) => { if (e instanceof Stop) throw e; throw new Stop('La generación no arrancó: mirá Flow'); });
    const cada = 1000 * Math.max(1, Math.min(5, T.poll_s || 5));
    let demas = 0;   // vueltas seguidas con MÁS tarjetas nuevas que las pedidas
    const listas = await blando(esperar(async () => {
      frenos();
      const ns = nuevas(snap);
      await persistirOrden();
      demas = ns.length > N ? demas + 1 : 0;
      if (demas >= 3) throw new Stop('Hay más tarjetas nuevas de las ' + N + ' pedidas (¿generaste algo a mano?): frené');
      const hechas = ns.filter(terminada);
      return hechas.length === N && ns.length === N ? hechas : null;
    }, seg, 'las ' + N + ' generaciones', cada));
    if (listas) return listas;
    const hay = nuevas(snap).filter(terminada);
    if (hay.length && snap.tipo === 'imagen') {
      await log('⚠ ' + item.id + ': llegaron ' + hay.length + ' de ' + N + ' imágenes a tiempo');
      return hay;
    }
    throw new Error('Pasaron ' + Math.round(seg / 60) + ' min sin las ' + N + ' generaciones: mirá Flow');
  }

  // ------------------------------------------------------------------ elegir imagen (❤ en Flow o número en el panel)
  async function elegir(item, snap, listas) {
    msgEspera = 'Elegí: ❤ en Flow o número acá';
    await setRun({ estado: 'espera', msg: msgEspera });
    await log('Esperando tu elección · ' + item.id);
    const ver = () => {
      const ns = nuevas(snap).filter(terminada);
      return ns.length ? ns : listas.filter((o) => o.tile.isConnected);
    };
    let elegida = null;
    let como = null;
    let nPanel = -1;
    try {
      while (!elegida) {
        await gate();
        frenos();
        const ns = ver();
        if (ns.length !== nPanel) { nPanel = ns.length; await S.set({ opciones: { id: item.id, n: nPanel } }); }
        pintarInsignias(ns);
        const fav = ns.find(esFavorito);
        if (fav) { elegida = fav; como = '❤'; break; }
        const n = await new Promise((res) => { eleccion = res; setTimeout(() => res(null), 1500); });
        eleccion = null;
        if (n && ns[n - 1]) { elegida = ns[n - 1]; como = 'panel'; }
      }
    } finally {
      eleccion = null;
      msgEspera = '';
      quitarInsignias();
      await S.set({ opciones: null });
    }
    if (como === 'panel' && !esFavorito(elegida)) {   // deja el ❤ en Flow: así la lista de recursos la distingue
      const b = elegida.tile.querySelector(SEL.sel.favorito.no);
      if (b) { b.click(); await raw(1500); }
    }
    await setRun({ estado: 'corriendo', msg: '' });
    return { key: elegida.key, srcH: elegida.srcH || '', titulo: tituloTarjeta(elegida.tile), como };
  }

  // ------------------------------------------------------------------ bajar con el id de la cola
  async function bajar(o, nombre, esImagen) {
    const r0 = await bg({ type: 'nombre', name: nombre, tipo: esImagen ? 'imagen' : 'video' });
    if (!r0.ok) throw new Error('No pude preparar el nombre: ' + r0.error);
    const estado = async () => ((await leer('bajadas')) || {})[nombre];
    try {
      const mb = await botonMenu(o);
      if (!mb) throw new Error('La tarjeta no tiene «Más opciones»');
      mb.click();
      const d = await esperar(() => itemMenu(X.descargar_regex || '^(\\S+ )?descargar\\b'), T.timeout_selector_s || 15, '«Descargar»');
      d.click();
      const rq = rx(esImagen ? X.descarga_calidad_imagen_regex || 'original' : X.descarga_calidad_video_regex || '720p');
      const q = await esperar(async () => {
        if (await estado()) return 'directa';   // bajó sin submenú de calidad
        return qsa(X.menu_items_css || '[role=menuitem]').find((e) => vis(e) && rq.test(norm(txt(e))) && !/punto/.test(norm(txt(e))));
      }, T.timeout_selector_s || 15, 'la calidad de descarga');
      if (q !== 'directa') q.click();
      const fin = await esperar(async () => { const b = await estado(); return b && b.estado === 'listo' ? b : null; },
        X.timeout_descarga_s || 120, 'la descarga (¿Chrome pregunta dónde guardar?)', 500);
      if (!fin.ok) throw new Error('La descarga de ' + corto(nombre) + ' falló: ' + fin.error);
      await log('Bajado ' + corto(fin.archivo));
      await dormir(azar(T.pausa_entre_descargas_s) * 1000);
      return fin.archivo;   // relativo a Descargas: «H29/ad4/_variantes/<id>__v1.mp4»
    } finally {
      if (qsa(X.menu_items_css || '[role=menuitem]').some(vis)) escape();
      await bg({ type: 'olvidar', name: nombre });
    }
  }
  async function siguienteK(id) {
    const p = await prog(id);
    const r = await bg({ type: 'mayorK', id });
    const yaBajados = Object.values(p.bajados || {}).map((a) => /__v(\d+)/.exec(a)).filter(Boolean).map((m) => +m[1]);
    return Math.max(p.k0 || 0, (r.ok && r.k) || 0, ...yaBajados) + 1;
  }

  async function manifiesto(item, d) {
    const p = await prog(item.id);
    const m = {
      id: item.id, tipo: item.tipo, pieza: item.pieza, carpeta: item.carpeta, tanda: TANDA, destino: item.destino,
      variantes: (d.variantes || []).filter(Boolean).map((a) => 'Downloads/' + a),
      favorito_leandro: d.favorito_leandro || null,
      imagen_elegida: p.elegida ? { titulo: p.elegida.titulo || null, como: p.elegida.como } : null,
      horas: {
        inicio: p.t_inicio || null, envio_imagen: p.t_img_enviada || null, imagenes_listas: p.t_img_listas || null,
        elegida: p.t_elegida || null, envio_video: p.t_vid_enviada || null, videos_listos: p.t_vid_listos || null, fin: hora(),
      },
      puntos: { imagen: p.puntos_imagen ?? null, video: p.puntos_video ?? null },
      modelos: { imagen: CFG.modeloImagen || X.modelo_imagen, video: CFG.modeloVideo || X.modelo_video },
      extension: VERSION,
    };
    const r = await bg({ type: 'json', path: `${TANDA}/_flow/extension/${item.id}.json`, data: m });
    if (!r.ok) await log('⚠ el manifiesto de ' + item.id + ' no bajó: ' + r.error);
  }

  // ------------------------------------------------------------------ etapas de un ítem
  async function etapaImagen(item) {
    const p = await prog(item.id);
    let snap = p.snap_img;
    if (p.fase !== 'img_enviada' || !snap) {
      if (!item.prompt_imagen) throw new Salteo('sin prompt de imagen');
      await prepararModo('Imagen', [X.relacion || '9:16', 'x' + N], CFG.modeloImagen || X.modelo_imagen);
      if (item.derivada_de) await ponerImagen(await refDe(item.derivada_de), 'Imagen', 'la imagen madre', item.derivada_de);
      if (rx(X.producto_regex || 'mentra', 'i').test(norm(item.prompt_imagen))) {
        await ponerImagen({ titulo: X.producto_nombre }, 'Imagen', 'el producto');
      }
      await escribirPrompt(item.prompt_imagen);
      snap = await enviar(item, 'imagen', 'img_enviada', 'snap_img');
      await log('Imagen enviada · ' + item.id);
    } else if (!fotoValida(snap)) {
      throw new Stop('Tras recargar no reconozco las imágenes de ' + item.id + ': tocá el ítem para reenviarlo');
    }
    const listas = await esperarGeneracion(item, snap, T.timeout_imagen_s || 300, 'snap_img');
    await setProg(item.id, { t_img_listas: hora() });
    const ref = await elegir(item, snap, listas);
    await setProg(item.id, { fase: 'elegida', elegida: ref, t_elegida: hora() });
    await log('Elegida (' + ref.como + ') · ' + item.id);
    return ref;
  }

  async function etapaVideo(item, ref, modo, dur, idRef) {
    let p = await prog(item.id);
    let snap = p.snap_vid;
    if (p.fase !== 'vid_enviada' || !snap) {
      if (!item.prompt_video) throw new Salteo('sin prompt de video');
      await prepararModo('Vídeo', [modo, X.relacion || '9:16', dur, 'x' + N], CFG.modeloVideo || X.modelo_video);
      await ponerImagen(ref, modo, modo === 'Fotogramas' ? 'la imagen elegida en «Inicio»' : 'la imagen de la pieza', idRef);
      if (modo === 'Ingredientes' && X.producto_en_aroll && rx(X.producto_regex || 'mentra', 'i').test(norm(item.prompt_video))) {
        await ponerImagen({ titulo: X.producto_nombre }, modo, 'el producto');
      }
      await escribirPrompt(item.prompt_video);
      snap = await enviar(item, 'video', 'vid_enviada', 'snap_vid');
      await log('Video enviado · ' + item.id);
    } else if (!fotoValida(snap)) {
      throw new Stop('Tras recargar no reconozco los videos de ' + item.id + ': bajalos a mano o tocá el ítem para reenviarlo');
    }
    const listos = await esperarGeneracion(item, snap, T.timeout_video_s || 900, 'snap_vid');
    await setProg(item.id, { t_vid_listos: hora() });
    p = await prog(item.id);
    const bajados = { ...(p.bajados || {}) };   // clave de tarjeta → archivo (si se corta a mitad, no rebaja)
    for (const o of listos) {
      if (bajados[o.key]) continue;
      const k = await siguienteK(item.id);
      bajados[o.key] = await bajar(o, `${TANDA}/${item.carpeta}/_variantes/${item.id}__v${k}.mp4`, false);
      await setProg(item.id, { bajados });
    }
    const fav = listos.find(esFavorito);
    return { variantes: listos.map((o) => bajados[o.key]), favorito_leandro: fav ? corto(bajados[fav.key]) : null };
  }

  async function correr(item) {
    const p = await prog(item.id);
    if (!p.t_inicio) await setProg(item.id, { t_inicio: hora() });
    if (item.tipo === 'video_broll') {
      const ref = (p.fase === 'elegida' || p.fase === 'vid_enviada') && p.elegida ? p.elegida : await etapaImagen(item);
      const r = await etapaVideo(item, ref, 'Fotogramas', X.duracion_broll || '4 s');
      await manifiesto(item, r);
    } else if (item.tipo === 'video_aroll') {
      const dep = (item.depende_de || [])[0];
      if (!dep) throw new Salteo('a-roll sin imagen (depende_de vacío)');
      const r = await etapaVideo(item, await refDe(dep), 'Ingredientes', X.duracion_aroll || '8 s', dep);
      await manifiesto(item, r);
    } else if (item.tipo === 'imagen') {
      const ref = p.fase === 'elegida' && p.elegida ? p.elegida : await etapaImagen(item);
      const q = await prog(item.id);
      const bajados = { ...(q.bajados || {}) };
      if (!bajados[ref.key]) {
        const o = buscarTarjeta(ref);
        if (!o) throw new Error('No veo la imagen elegida para bajarla');
        const k = await siguienteK(item.id);
        bajados[ref.key] = await bajar(o, `${TANDA}/${item.carpeta}/_variantes/${item.id}__v${k}.png`, true);
        await setProg(item.id, { bajados });
      }
      await manifiesto(item, { variantes: [bajados[ref.key]], favorito_leandro: corto(bajados[ref.key]) });
    } else {
      throw new Salteo('el tipo «' + item.tipo + '» no se genera');
    }
    await setProg(item.id, { estado: 'hecho', fase: 'hecho', t_fin: hora() });
    await log('Listo · ' + item.id);
  }

  // ------------------------------------------------------------------ la cola
  const SALTEAR = ['hecho', 'salteado', 'saltear', 'en disco', 'inválido'];
  async function principal() {
    if (corriendo) return;
    corriendo = true;
    parar = null;
    enPausa = false;
    urlInicio = '';
    latido = setInterval(() => { setRun({ vivo: Date.now() }); }, 5000);
    try {
      const cola = await leer('cola');
      TANDA = cola.tanda;
      aplicarCfg(await leer('cfg'));
      await setRun({ estado: 'corriendo', msg: 'Arrancando…', tabId: TAB, vivo: Date.now(), itemId: null });
      await esperar(() => qsa(SEL.sel.prompt.css).some(vis), 30, 'la caja del prompt (¿proyecto abierto?)');
      urlInicio = location.href.split(/[?#]/)[0];
      const a = await bg({ type: 'adjuntar' });
      if (!a.ok) throw new Stop('No pude activar el clic real: ' + a.error);
      await raw(1200);   // la barra «está depurando este navegador» corre la página: que se acomode
      marcarBase();      // ANTES de frenos(): una tarjeta vieja que dice «no se pudo generar» no frena
      frenos();
      await setRun({ msg: '' });
      await log('Empieza · ' + TANDA + (CFG.filtroPieza ? ' · ' + CFG.filtroPieza : ''));
      let piezaAnt = null;
      for (const item of cola.items) {
        if (CFG.filtroPieza && item.pieza !== CFG.filtroPieza) continue;
        const p = await prog(item.id);
        if (SALTEAR.includes(p.estado)) continue;
        if (item.tipo === 'imagen_fija') { await setProg(item.id, { estado: 'salteado' }); continue; }
        if (piezaAnt && piezaAnt !== item.pieza) await dormir(azar(T.pausa_entre_piezas_s) * 1000);
        piezaAnt = item.pieza;
        await setRun({ itemId: item.id });
        await setProg(item.id, { estado: 'en curso', error: null });
        try {
          await correr(item);
        } catch (e) {
          if (e instanceof Salteo) {
            await setProg(item.id, { estado: 'inválido', error: e.message });
            await log('Salteado ' + item.id + ': ' + e.message);
            continue;
          }
          await setProg(item.id, e instanceof Stop ? { estado: 'parado' } : { estado: 'error', error: String(e.message || e) });
          throw e;
        }
      }
      await setRun({ estado: 'terminado', msg: 'Cola lista', itemId: null });
      await log('Cola terminada');
    } catch (e) {
      const msg = String((e && e.message) || e);
      await setRun({ estado: 'frenado', msg: msg === 'Frenada' ? '' : msg });
      await log(msg === 'Frenada' ? 'Frenada por vos' : 'FRENÉ: ' + msg);
      if (!(e instanceof Stop)) console.error('Cola Flow', e);
    } finally {
      clearInterval(latido);
      corriendo = false;
      eleccion = null;
      quitarInsignias();
      if (qsa(X.menu_items_css || '[role=menuitem]').some(vis)) escape();
      await S.set({ opciones: null });
      await bg({ type: 'soltar' });
    }
  }

  // ------------------------------------------------------------------ órdenes del panel
  function frenar(motivo) {
    parar = motivo;
    enPausa = false;
    if (mano) mano.rej(new Stop(motivo));
    if (eleccion) eleccion(null);
  }
  // antes de arrancar: lo que falta se contesta al panel, SIN tocar el estado (que puede ser de otra pestaña)
  async function puedoArrancar() {
    const cola = await leer('cola');
    if (!cola || !Array.isArray(cola.items)) return 'Cargá una cola primero';
    if (!rx(X.url_proyecto_regex || SEL.url_proyecto_regex).test(location.origin + location.pathname)) {
      return 'Abrí un proyecto de Flow en esta pestaña';
    }
    const run0 = (await leer('run')) || {};
    if (run0.tabId && run0.tabId !== TAB && ['corriendo', 'espera', 'pausa'].includes(run0.estado) &&
        Date.now() - (run0.vivo || 0) < 90e3) return 'Ya corre en otra pestaña de Flow';
    return null;
  }
  async function orden(c) {
    if (!SEL) return { ok: false, error: 'La extensión no cargó: recargá la pestaña' };
    switch (c.tipo) {
      case 'empezar':
      case 'seguir': {
        if (!corriendo) {
          const no = await puedoArrancar();
          if (no) return { ok: false, error: no };
          principal();
          return { ok: true };
        }
        if (mano) { enPausa = false; mano.res(); return { ok: true }; }   // pedirMano deja el estado
        if (enPausa) { enPausa = false; setRun({ estado: msgEspera ? 'espera' : 'corriendo', msg: msgEspera }); }
        return { ok: true };
      }
      case 'pausa':
        if (corriendo) { enPausa = true; setRun({ estado: 'pausa', msg: '' }); }
        return { ok: true };
      case 'frenar':
        if (corriendo) frenar('Frenada');
        else setRun({ estado: 'frenado', msg: '' });
        return { ok: true };
      case 'elegir':
        if (eleccion) eleccion(Number(c.n));
        return { ok: true };
      case 'ping':
        return { ok: true, corriendo, url: location.href };
      default:
        return { ok: false, error: 'orden desconocida' };
    }
  }
  chrome.runtime.onMessage.addListener((msg, sender, responder) => {
    if (!msg) return false;
    if (msg.type === 'depuracion_cancelada') {
      if (corriendo) frenar('Cancelaste la depuración: frené');
      return false;
    }
    if (msg.type !== 'cmd') return false;
    orden(msg).then(responder, (e) => responder({ ok: false, error: String((e && e.message) || e) }));
    return true;
  });

  function aplicarCfg(c) {
    c = c || {};
    const rango = (r, def) => (Array.isArray(r) && r.length === 2 && r.every(Number.isFinite) && r[0] <= r[1] ? r : def);
    CFG = {
      pausaAccion: rango(c.pausaAccion, T.pausa_accion_s || [1.2, 3.5]),
      pausaEnvio: rango(c.pausaEnvio, T.pausa_entre_envios_s || [8, 25]),
      filtroPieza: c.filtroPieza || '',
      modeloImagen: c.modeloImagen || '',
      modeloVideo: c.modeloVideo || '',
    };
  }

  async function iniciar() {
    const r = await bg({ type: 'selectores' });
    if (!r.ok) { console.warn('Cola Flow: sin selectores', r.error); return; }
    SEL = r.data;
    X = SEL.ext || {};
    T = SEL.tiempos || {};
    N = X.variantes || 3;
    TAB = (await bg({ type: 'quien' })).tabId || null;
    aplicarCfg(await leer('cfg'));
    chrome.storage.onChanged.addListener((ch, area) => {
      if (area === 'local' && ch.cfg) aplicarCfg(ch.cfg.newValue);
    });
    const run = await leer('run');
    if (run && run.tabId === TAB && ['corriendo', 'espera', 'pausa'].includes(run.estado)) {
      await setRun({ estado: 'pausa', msg: 'Se recargó la pestaña: Seguir retoma' });
      await log('Pestaña recargada');
    }
  }
  iniciar();
})();
