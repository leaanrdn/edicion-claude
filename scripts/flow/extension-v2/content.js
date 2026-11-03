// Cola Flow v2 — content script: corre la lista (B-ROLL FACTORY · UGC IA · cola de tanda) DENTRO de la pestaña de
// Flow, con VARIOS envíos a la vez («a la vez» 1-3). El service worker (background.js) hace el clic real, nombra las
// descargas, guarda los manifiestos, avisa y habla con el puente. Selectores: selectores.json (+ selectores-v2.json).
// ⚠ 26-10: probado contra una MAQUETA del DOM medido (jsdom), NO contra Flow real (FLOW-MAPA § Extensión v2).
// Es RITMO, no camuflaje: no falsea nada ni resuelve desafíos. Desafío, «actividad inusual», error nuevo de Flow,
// costo ≠ 0 o tarjetas que no sé de qué envío son → frena, avisa y NO reintenta sola.
//
// ATRIBUCIÓN (el riesgo central con varios en vuelo): cada envío saca una FOTO de la grilla justo antes de apretar
// y espera sus marcadores («NN %»): las tarjetas que aparecen y no estaban en la foto ni son de otro envío son SUYAS
// (se siguen por identidad del elemento hasta que terminan; al terminar se anota su clave estable: data-media-id).
// Si Flow rehace las tarjetas (se pierde la identidad): un solo envío de ese tipo sin resolver → toma las nuevas si
// son justo las que faltan; dos o más → prompt escrito en la tarjeta, o «Reutilizar petición» (lee el prompt en la
// caja); si nada lo resuelve → FRENA y pide la mano (nunca adivina) y lo que sigue va de a 1 por tipo.
(() => {
  'use strict';
  if (window.__colaFlow2) return;
  window.__colaFlow2 = true;

  const CF = window.ColaFlow;
  const S = chrome.storage.local;
  const VERSION = chrome.runtime.getManifest().version;
  const SESION = Math.random().toString(36).slice(2, 8);

  let SEL = null;   // selectores.json
  let X = {};       // su «ext»
  let V = {};       // selectores-v2.json
  let T = {};       // «tiempos»
  let N = 3;        // variantes por envío
  let CFG = {};
  let TAB = null;
  let COLA = null;
  let corriendo = false;
  let cerrando = false;       // (0.6.1 G1) la corrida terminó o frenó y se está desmontando (corriendo sigue true hasta el finally)
  let parar = null;
  let pausa = null;           // PAUSA SUAVE {motivo, auto, soloPanel}: no manda nada nuevo; lo que ya vuela termina y se baja
  let levantadas = 0;         // cuántas pausas se levantaron (26-10 v2c: el bucle lo cuenta; mirar «pausa» entre dos vueltas perdía un Seguir rápido)
  let alarma = null;          // FRENO DE CUENTA {motivo, texto}: ni un clic ni una descarga más; sigue SÓLO Leandro (panel)
  let enEnvio = false;        // preparando un envío (antes del clic): una pausa lo deja para después, sin mandar nada
  let enEnvioTipo = null;     // (27-10 v2o) de qué tipo es el envío que se prepara (vale sólo con enEnvio): a quién se le anota un límite sin clic
  let listo = false;          // iniciar() terminó de revisar la corrida anterior: antes no se acepta Empezar/Seguir (26-10 v2d, H3)
  let ventana = [];           // los últimos envíos [{seq, id, rechazo}]: 3 rechazos en 5 → pausa (sigue sólo Leandro)
  let fallos = { clave: '', n: 0, que: '' };   // fallas de PÁGINA seguidas por el MISMO motivo: 2 → pausa sola
  let mano = null;
  let msgEspera = '';
  let urlInicio = '';
  let escala = 1;
  let latido = null;
  let msPausa = 0;            // ms en pausa o esperando la mano (no cuentan para los tiempos de espera)
  let grillaInestable = false;
  let SEQ = 0;
  let SUBIDA_T = null;        // sello de la foto del sujeto subida en el panel (UGC IA), leída al arrancar
  const MEM = new Map();      // `${id}:${tipo}` → {anclas: [Element], snap: WeakSet} (sólo esta carga de la página)
  const rechazadas = [];      // raíces de las tarjetas de error de un clip RECHAZADO: siguen siendo «nuestras» aunque se reenvíe (H6)
  const ELECCION = new Map(); // id → n pedido desde el panel / el puente
  const ELECCION_DE = new Map(); // (27-10 v2j) id → 'Leandro, por chat': la elección de Leandro que Claude pasa por el puente (--de-leandro)
  const PEDIDOS = [];         // reintentar / alternar pedidos mientras corre (se aplican en serie)
  let DRENAJE = Promise.resolve();   // (0.6.1 fusión G) los pedidos que el cierre de la corrida aplica sin await (G4)
  let CIERRE = Promise.resolve();    // (0.6.1 fusión G) el cierre ENTERO de la última corrida (finally + DRENAJE): la próxima lo espera
  const insignias = [];

  class Corte extends Error {}       // corta el paso entero (blando() no lo traga)
  class Stop extends Corte {}        // frena la lista: los ítems quedan en su fase y Seguir retoma
  class Aplazar extends Corte {}     // pausa ANTES del clic: el ítem queda como estaba (no salió nada) y vuelve al seguir
  class Dudoso extends Corte {}      // el clic pudo haber salido sin confirmar: el ítem queda «dudoso», nunca se reenvía solo
  class PorLimite extends Corte {}   // (27-10 v2j) el clic salió con un LÍMITE de Flow y no apareció NADA: el ítem vuelve a la cola
  class Repreparar extends Error {}  // justo antes del clic la petición no es la del ítem: se prepara de nuevo (1 vez)
  class Salteo extends Error {}      // el ítem no se puede correr: «inválido» y la lista sigue

  // (0.6.0 v2l) HUÉRFANO: recargada la extensión, este content script VIEJO pierde su contexto (chrome.runtime.id se va;
  // storage y mensajes tiran «Extension context invalidated»). Corta bucle, latido, vigía y timers EN SILENCIO: cero
  // «Uncaught (in promise)». El nuevo (F5 de trasRecarga, o el próximo F5) arranca solo.
  let huerfano = false;
  const esHuerfano = () => { try { return !(chrome.runtime && chrome.runtime.id); } catch (e) { return true; } };
  const deContexto = (e) => /context invalidated/i.test(String((e && e.message) || e || ''));
  function morir() {
    if (huerfano) return;
    huerfano = true;
    parar = parar || 'la extensión se recargó (este content script quedó huérfano)';
    pausa = null;
    clearInterval(revisaHuerfano);
    try { clearInterval(latido); clearTimeout(vigiaProg); vigia.disconnect(); } catch (e) { /* todavía no existían */ }
    try { if (mano) mano.rej(new Stop(parar)); } catch (e) { /* nada */ }
  }
  const callar = (ev) => {
    const e = ev && (ev.reason !== undefined ? ev.reason : ev.error || ev.message);
    if (huerfano || deContexto(e) || esHuerfano()) { try { ev.preventDefault(); } catch (x) { /* nada */ } morir(); }
  };
  const silencio = (e) => { if (huerfano || deContexto(e) || esHuerfano()) { morir(); return; } console.error('Cola Flow', e); };
  window.addEventListener('unhandledrejection', callar);
  window.addEventListener('error', callar);
  const revisaHuerfano = setInterval(() => { if (esHuerfano()) morir(); }, 2000);

  // ------------------------------------------------------------------ utilidades
  const raw = (ms) => new Promise((r) => setTimeout(r, ms));
  const azar = (rg) => {
    const a = Number(rg && rg[0]) || 0;
    const b = Number(rg && rg[1]);
    return a + Math.random() * Math.max(0, (Number.isFinite(b) ? b : a) - a);
  };
  const norm = CF.norm;
  const txt = (el) => String((el && (el.innerText != null ? el.innerText : el.textContent)) || '').replace(/\s+/g, ' ').trim();
  const qsa = (sel, root) => Array.from((root || document).querySelectorAll(sel));
  // (lente cuenta) shadow roots ABIERTOS: el toast de un web component no se ve con querySelectorAll/TreeWalker del documento
  function sombras() {
    const out = [];
    const mirar = (raiz) => { for (const e of raiz.querySelectorAll('*')) if (e.shadowRoot && out.length < 40) { out.push(e.shadowRoot); mirar(e.shadowRoot); } };
    mirar(document);
    return out;
  }
  const rx = (s, f) => new RegExp(s, f || '');
  const corto = (s) => String(s || '').split('/').pop();
  const hora = () => CF.hora();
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
  function huella(u) {   // huella de una URL sin query ni sufijo de tamaño: compara medios SIN guardar URLs
    const s = String(u || '').split(/[?#]/)[0].replace(/=[\w-]+$/, '');
    if (!s) return '';
    let h = 0x811c9dc5;
    for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; }
    return h.toString(16);
  }
  const idsElem = new WeakMap();
  let nElem = 0;
  const idElem = (el) => { if (!idsElem.has(el)) idsElem.set(el, ++nElem); return idsElem.get(el); };

  // ------------------------------------------------------------------ estado (chrome.storage.local), en serie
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
  let ultimoLogMs = 0;   // (27-10 v2i) la última línea del registro: el recordatorio «sigue generando» sale sólo si hubo silencio
  const anotar = async (m) => {
    const l = (await leer('log')) || [];
    l.push(hora().slice(11) + ' ' + m);
    ultimoLogMs = Date.now();
    await S.set({ log: l.slice(-200) });
  };
  const log = (m) => enSerie(() => anotar(m));
  // (27-10 v2i) «↳ qué quedó en Flow» tras un freno o una pausa: se lee el storage EN SERIE (ve todo setProg anterior);
  // con la lista sin cargar en memoria (recién recargada) mira todo `prog`. accion: 'pausa' | 'frenada'
  const logEnFlow = (accion) => enSerie(async () => {
    const P = (await leer('prog')) || {};
    await anotar('↳ ' + CF.enFlowTexto(CF.enFlow(P, ITEMS.length ? ITEMS.map((i) => i.id) : null), accion));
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
  const avisar = (clave, titulo, texto) => { if (CFG.avisos !== false) bg({ type: 'avisar', clave, titulo, texto }); };

  // ------------------------------------------------------------------ ritmo, pausa y frenado
  // PAUSA SUAVE: plan() no arma envíos nuevos y un envío a medio preparar se deja para después (Aplazar, antes del
  // clic: no salió nada). Lo que ya vuela se sigue mirando, se elige y se baja. Devuelve 0 (no frena el reloj).
  async function gate() {
    if (alarma) throw new Stop(alarma.motivo);
    if (parar) throw new Stop(parar);
    if (urlInicio && location.href.split(/[?#]/)[0] !== urlInicio) {
      // 26-10 v2d (H3) → 27-10 v2j (Leandro): tras un cambio de página Claude PUEDE seguir por el puente (lo mira antes con `estado`)
      throw new Stop('Cambió la página de Flow: frené (Seguir: Claude por el puente o vos en el panel, en el proyecto de la lista)');
    }
    if (pausa && enEnvio) throw new Aplazar('pausa');
    return 0;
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
  const blando = (p, def = null) => p.catch((e) => { if (e instanceof Corte) throw e; return def; });

  // ------------------------------------------------------------------ señales de frenado (26-10: avisos de Flow)
  // Dos clases. Las listas viven en selectores-v2.json › avisos_flow (se comparan sin mayúsculas ni tildes, por pedazo):
  //  · CUENTA (desafío, «actividad inusual», límite/cuota, demasiadas solicitudes, verificá que sos vos, costo ≠ 0):
  //    FRENO TOTAL al instante — ni un clic ni una descarga más — y sigue SÓLO Leandro, desde el panel. Nunca sola.
  //  · FALLO (no se pudo generar, políticas, algo salió mal…): en la tarjeta de UN envío nuestro = rechazo de ese ítem
  //    (se marca y sigue; 3 en los últimos 5 envíos → pausa); en cualquier otro lado = «error nuevo» → pausa suave.
  // Dónde: toasts/alertas/diálogos/banners a la vista, nuestras tarjetas y (sólo las frases fuertes) el texto de la
  // página. Lo nuestro (la caja del prompt, los prompts de la lista, las insignias) nunca cuenta.
  const AV = () => V.avisos_flow || {};
  const listaAv = (k, def) => (AV()[k] || def || []).map(norm).filter(Boolean);
  // (27-10 v2j, Leandro: «flow no 'corta con la cuenta'; es un impedimento más») LÍMITE (límite de uso, cuota, demasiadas
  // solicitudes, «inténtalo más tarde») = IMPEDIMENTO TEMPORAL, no freno: avisos_flow.limite / limite_pagina se RESTAN de
  // cuenta / cuenta_pagina (la 0.4.x las lee enteras y frena). Sin esas claves = como antes (frena). CUENTA queda en:
  // desafío (reCAPTCHA, actividad inusual, verificá que sos vos), cuenta suspendida/restringida, créditos insuficientes, sesión.
  const SEN_LIMITE = () => listaAv('limite');
  const SEN_LIMITE_PAGINA = () => listaAv('limite_pagina');
  const menos = (a, b) => { const s = new Set(b); return a.filter((x) => !s.has(x)); };
  const SEN_CUENTA = () => menos(listaAv('cuenta', X.senales_desafio), SEN_LIMITE());
  const SEN_CUENTA_PAGINA = () => menos(listaAv('cuenta_pagina', X.senales_desafio), SEN_LIMITE_PAGINA().concat(SEN_LIMITE()));
  const SEN_FALLO = () => listaAv('fallo', X.senales_error);
  const conocida = (t, lista) => lista.find((s) => t.includes(s)) || null;
  // (lente cuenta) raíces de cuenta/cuota/sesión en un aviso NUEVO que no es un contador ni un límite del prompt
  // (un contador —«Créditos: 120», «120 créditos»— cambia en cada generación: no es un aviso)
  const sospechaCuenta = (t) => !!conocida(t, listaAv('cuenta_sospecha')) && !conocida(t, listaAv('cuenta_benigno')) && !/:\s*\d/.test(t) && !/^\D{0,24}\d[\d.,]*\s*\D{0,14}$/.test(t);
  function nuestrasRaices() {
    const out = [];
    for (const m of MEM.values()) for (const A of m.anclas) if (A.isConnected) out.push(A);
    for (const R of rechazadas) if (R.isConnected) out.push(R);   // (H6) las de error de un rechazo, aunque su ítem se reenvíe y suelte sus anclas
    return out;
  }
  const editores = () => (SEL ? qsa(SEL.sel.prompt.css) : []);
  const deNosotros = (el, eds) => !!el.closest('[data-cola-flow]') || eds.some((ed) => ed.contains(el));
  const seVe = (el) => { const r = el.getBoundingClientRect(); return r.width > 4 && r.height > 4 && vis(el); };   // un «visually-hidden» de 1 px no
  // el texto de un aviso SIN lo nuestro (la caja del prompt, las insignias): un aviso puede envolver al composer
  function textoSinNuestro(e, eds) {
    if (!eds.some((ed) => e.contains(ed)) && !e.querySelector('[data-cola-flow]')) return txt(e);
    const partes = [];
    const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) if (n.parentElement && !deNosotros(n.parentElement, eds)) partes.push(n.nodeValue);
    return partes.join(' ').replace(/\s+/g, ' ').trim();
  }
  // [{el, t, crudo}] de toasts, alertas, diálogos y banners A LA VISTA. conComposer (sólo CUENTA, 26-10 v2c): también
  // los que Flow pone junto a la caja del prompt («alcanzaste el límite» en el composer); la caja misma nunca cuenta
  function textosAviso(conComposer) {
    const css = AV().donde_css || '[role=alert],[role=alertdialog],[role=dialog],[role=status],[aria-live=assertive],[aria-live=polite]';
    const eds = editores();
    const out = [];
    for (const e of qsa(css).concat(...sombras().map((r) => qsa(css, r)))) {
      if (conComposer ? deNosotros(e, eds) : e.closest('[data-cola-flow]') || enComposer(e)) continue;
      // un panel de controles (ajustes, menús, la lista de recursos) no es un aviso
      if (e.querySelector('[role=radio],[role=menuitem],[role=option]') || e.closest('[role=menu],[role=listbox]')) continue;
      if (!seVe(e)) continue;
      const crudo = (conComposer ? textoSinNuestro(e, eds) : txt(e)).slice(0, 300);
      if (crudo) out.push({ el: e, t: norm(crudo), crudo });
    }
    return out;
  }
  // una frase FUERTE de cuenta en el texto de la página (sin la caja del prompt, las insignias ni los prompts de la
  // lista), SÓLO si se ve: un aria-live «visually-hidden» que guarda un aviso viejo no frena para siempre. → {s, crudo}
  // con el texto TAL CUAL del elemento más chico que dice la frase entera (lo que se guarda en frenoCuenta)
  function enPaginaVisible(lista, saltar) {   // saltar(el, s) (27-10 v2j): esa aparición no cuenta (el límite DENTRO de una tarjeta)
    if (!lista.length) return null;
    const eds = editores();
    const partes = [];
    const nodos = [];
    let len = 0;
    for (const raiz of [document.body, ...sombras()]) {   // (lente cuenta) también el texto dentro de shadow roots abiertos
      const w = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT);
      for (let n = w.nextNode(); n; n = w.nextNode()) {
        const el = n.parentElement;
        if (!el || !n.nodeValue.trim() || deNosotros(el, eds)) continue;
        const s = norm(n.nodeValue);
        if (!s) continue;
        nodos.push({ el, ini: len });
        partes.push(s);
        len += s.length + 1;
      }
    }
    let t = partes.join(' ');
    for (const it of ITEMS) for (const p of [it.prompt_imagen, it.prompt_video]) { const np = p && norm(p); if (np) t = t.split(np).join(' '.repeat(np.length)); }
    for (const s of lista) {
      for (let i = t.indexOf(s); i >= 0; i = t.indexOf(s, i + 1)) {
        let lo = 0;
        let hi = nodos.length - 1;
        while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (nodos[mid].ini <= i) lo = mid; else hi = mid - 1; }
        const el0 = nodos[lo] && nodos[lo].el;
        if (!el0 || !seVe(el0) || (saltar && saltar(el0, s))) continue;
        let el = el0;
        for (let k = 0; k < 6 && !norm(txt(el)).includes(s) && el.parentElement && el.parentElement !== document.body; k++) el = el.parentElement;
        // el texto EXACTO: si la frase está en un pedazo EN LÍNEA (<b>, <span>…), se toma el párrafo/caja que lo contiene
        for (let k = 0; k < 4 && el.parentElement && el.parentElement !== document.body && /^(inline|contents)/.test(getComputedStyle(el).display || '') && txt(el.parentElement).length <= 400; k++) el = el.parentElement;
        return { s, crudo: txt(el).slice(0, 300), el };   // (27-10 v2i) el: para decir en el registro DÓNDE estaba el texto
      }
    }
    return null;
  }
  // → {motivo, texto, el, s, limite?, tarjeta?} o null · extra: tarjetas nuestras ({t: normalizado, crudo} o texto).
  // UNA pasada: primero CUENTA (freno), después LÍMITE (27-10 v2j: espera, no freno); un texto con las dos es CUENTA
  function señalAviso(extra) {
    if (hayDesafio()) return { motivo: 'desafío de Google (reCAPTCHA) a la vista', texto: 'reCAPTCHA' };
    const sc = SEN_CUENTA();
    const sl = SEN_LIMITE();
    let lim = null;
    // (27-10 v2j) el LÍMITE escrito EN una tarjeta (13:46: sus tarjetas de error quedan para siempre) es de ESE envío: lo ve
    // observar() (reencola). Como aviso de página no cuenta: si no, las tarjetas viejas abrirían un límite eterno
    let raices = null;
    const enTarjeta = (el) => (raices || (raices = tiles().map((t) => t.root).concat(nuestrasRaices()))).some((R) => R.contains(el) || el.contains(R));
    for (const a of textosAviso(true)) {
      const s = conocida(a.t, sc);
      if (s) return { motivo: 'Flow avisa «' + s + '»', texto: a.crudo, el: a.el, s };
      const s2 = !lim && conocida(a.t, sl);
      if (s2 && !enTarjeta(a.el)) lim = { motivo: 'Flow avisa «' + s2 + '»', texto: a.crudo, el: a.el, s: s2, limite: true };
    }
    for (const x of extra || []) {
      const o = typeof x === 'string' ? { t: norm(x), crudo: x } : x;
      const s = conocida(o.t, sc);
      if (s) return { motivo: 'una tarjeta dice «' + s + '»', texto: String(o.crudo || o.t).slice(0, 300), s };
      const s2 = !lim && conocida(o.t, sl);
      if (s2) lim = { motivo: 'una tarjeta dice «' + s2 + '»', texto: String(o.crudo || o.t).slice(0, 300), el: null, s: s2, limite: true, tarjeta: true };
    }
    const lp = SEN_LIMITE_PAGINA();
    const v = enPaginaVisible(SEN_CUENTA_PAGINA().concat(lim ? [] : lp), (el, s) => lp.includes(s) && enTarjeta(el));
    if (v && !lp.includes(v.s)) return { motivo: 'Flow dice «' + v.s + '»', texto: v.crudo, el: v.el, s: v.s };
    if (lim) return lim;
    return v ? { motivo: 'Flow dice «' + v.s + '»', texto: v.crudo, el: v.el, s: v.s, limite: true } : null;
  }
  const señalCuenta = (extra) => { const s = señalAviso(extra); return s && !s.limite ? s : null; };
  // freno de CUENTA → lo devuelve (el que llama frena) · LÍMITE → lo anota (notarLimite), sin frenar
  function mirarSeñales(extra) {
    const s = señalAviso(extra);
    if (s && !s.limite) return s;
    if (s) notarLimite(s);
    else limiteFuera();
    return null;
  }
  function dispararCuenta(sc, id) {   // FRENO DE CUENTA: se anota todo ANTES de cualquier otra cosa
    if (alarma) return alarma;
    alarma = { tipo: 'cuenta', motivo: 'FRENO DE CUENTA: ' + sc.motivo + ' — no toco nada más; seguí vos desde el panel', texto: sc.texto, t: hora() };
    if (mano) mano.rej(new Stop(alarma.motivo));
    S.set({ frenoCuenta: { motivo: sc.motivo, texto: sc.texto, t: alarma.t, item: id || null } });
    setRun({ estado: 'frenado', msg: alarma.motivo, mano: false });
    log('⛔ ' + alarma.motivo + ' · texto de Flow: «' + sc.texto + '»');
    rastroCuenta(sc, alarma.t);
    bg({ type: 'avisar', clave: 'cuenta', titulo: 'Cola Flow FRENÓ: ' + sc.motivo, texto: '«' + String(sc.texto).slice(0, 200) + '» — mirá Flow; sólo vos seguís (panel)' });
    return alarma;
  }
  // (27-10 v2i, caso 13:14) el RASTRO de un freno de cuenta: el último clic de envío (de qué, a qué hora), si aparecieron sus
  // tarjetas y DÓNDE estaba el texto de Flow (en una tarjeta nuestra o fuera). Al registro y a frenoCuenta.rastro. Sólo mira.
  let ultimoClic = null;   // {id, tipo, g, m, t, ms}: lo anota enviar() justo antes de apretar «Iniciar generación»
  function rastroCuenta(sc, t, lim) {   // lim (27-10 v2j): es un LÍMITE (espera, no freno): el final de la línea lo dice
    try {
      const u = ultimoClic;
      let donde = '';
      if (sc.el) {
        const mia = nuestrasRaices().find((R) => R.contains(sc.el) || sc.el.contains(R));
        donde = mia ? ' (el texto está en una tarjeta nuestra' + (u && u.m.anclas.includes(mia) ? ', la de ' + u.id : '') + ')' : ' (el texto está fuera de nuestras tarjetas)';
      }
      let txt;
      if (!u) txt = 'no hubo un clic de envío desde que se cargó la pestaña' + donde;
      else {
        const s = Math.max(0, Math.round((Date.now() - u.ms) / 1000));
        const n = u.g.pedidas || u.g.n;
        let tarjetas;
        if (u.g.llegada) {
          tarjetas = 'aparecieron ' + (u.g.nAnclas || n) + ' de ' + n + ' tarjetas' + (u.g.t_llegada ? ' (' + u.g.t_llegada.slice(11) + ')' : '')
            + (u.g.completo ? ' y terminaron' : lim ? ': ese ítem sigue normal (lo miro y lo bajo)' : ': quedan en Flow; si el límite las corta, lo dicen sus tarjetas al seguir');
        } else {
          const ajenas = anclasAjenas(u.id, u.tipo);
          const nuevas = tiles().filter((x) => !esFinal(x) && !u.m.snap.has(x.root) && !ajenas.some((A) => ligado(A, x.root))).length;
          tarjetas = (nuevas ? 'se ven ' + nuevas + ' tarjeta(s) nueva(s) sin confirmar' : 'no apareció ninguna tarjeta')
            + (lim ? ': lo miro hasta ' + (V.limite_nada_s || 60) + ' s desde el clic; si no salió nada, lo reenvío (una vez)' : ': ⚠ no sé si salió, mirá Flow');
        }
        txt = 'el último clic: ' + u.id + ' (' + u.tipo + ' ×' + n + ') a las ' + u.t.slice(11) + ', ' + s + ' s antes del aviso → ' + tarjetas + donde;
      }
      log('↳ ' + txt);
      enSerie(async () => { const fc = await leer('frenoCuenta'); if (fc && fc.t === t) await S.set({ frenoCuenta: { ...fc, rastro: txt } }); });
    } catch (e) { /* el rastro nunca rompe el freno */ }
  }
  // FALLO fuera de nuestras tarjetas: cuántos textos de la lista hay (contra la foto del arranque: lo viejo no salta)
  let baseErr = {};
  let errorVisto = null;      // un «error nuevo» que vio el vigía (un toast puede irse antes del próximo vistazo)
  const avisosVistos = new Set();
  function fallosFuera(propias) {
    const roots = nuestrasRaices().concat(propias || []);
    const sf = SEN_FALLO();
    const c = {};
    const ej = {};
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      const s0 = n.nodeValue;
      if (!s0 || s0.length > 400) continue;
      const s = conocida(norm(s0), sf);
      const el = s && n.parentElement;
      if (!el || enComposer(el) || el.closest('[data-cola-flow]') || roots.some((R) => R.contains(el))) continue;
      c[s] = (c[s] || 0) + 1;
      ej[s] = s0.trim().slice(0, 200);
    }
    return { c, ej };
  }
  function marcarBase() {
    baseErr = fallosFuera().c;
    errorVisto = null;
    avisosVistos.clear();
    for (const a of textosAviso()) avisosVistos.add(a.t);
  }
  function errorNuevo(propias) {   // → {s, texto} o null; deja la foto al día (no vuelve a saltar por lo mismo)
    const { c, ej } = fallosFuera(propias);
    let nuevo = errorVisto;
    for (const k of Object.keys(c)) if (!nuevo && c[k] > (baseErr[k] || 0)) nuevo = { s: k, texto: ej[k] };
    for (const k of Object.keys(c)) baseErr[k] = Math.max(baseErr[k] || 0, c[k]);
    errorVisto = null;
    return nuevo;
  }
  // VIGÍA: cada cambio de la página se mira enseguida (un toast de «límite alcanzado» dura segundos)
  let vigiaT = 0;
  let vigiaProg = null;
  function mirarAhora() {
    vigiaProg = null;
    vigiaT = Date.now();
    if (!corriendo || alarma) return;
    try {
      const sc = mirarSeñales();   // (27-10 v2j) un LÍMITE se anota (espera), no frena
      if (sc) { dispararCuenta(sc); return; }
      const mias = nuestrasRaices();
      const sl = SEN_LIMITE();
      const reP = rx(V.progreso_regex || '^\\s*\\d{1,3}\\s?%\\s*$');
      for (const a of textosAviso()) {
        // (una región aria-live que ENVUELVE nuestras tarjetas es la grilla, no un aviso)
        if (avisosVistos.has(a.t) || mias.some((R) => R.contains(a.el) || a.el.contains(R)) || reP.test(a.crudo)) continue;
        avisosVistos.add(a.t);
        if (avisosVistos.size < 60) log('· aviso de Flow: «' + a.crudo.slice(0, 200) + '»');   // TEXTUAL: así se aprenden
        if (conocida(a.t, sl)) continue;   // (27-10 v2j) el LÍMITE ya lo anotó mirarSeñales: no es un «error nuevo» («inténtalo de nuevo» suena a error)
        // 26-10 v2c: un error DESCONOCIDO igual frena (pausa suave): suena a error (error_debil) o es una ventana MODAL
        // (0.6.1 F3, R3) las palabras de cuenta se miran ANTES que lo de «ventana»: un modal que dice «verificación», «restringido»,
        // «human»… (un desafío con una frase que ninguna lista sabe) es SÓLO PANEL; antes caía en 'ventana de Flow' y el puente seguía
        const s = conocida(a.t, SEN_FALLO()) || conocida(a.t, listaAv('error_debil'))
          || (sospechaCuenta(a.t) ? 'aviso que suena a cuenta' : null)   // (lente cuenta) palabras de cuenta que ninguna lista sabe: pausa SÓLO PANEL
          || (a.el.closest('[role=alertdialog],[aria-modal=true]') ? 'ventana de Flow' : null);
        // (si en el mismo vistazo hay uno de la lista y uno desconocido, queda el DESCONOCIDO: es el que sólo levanta el panel, H4)
        // (0.6.1 F3) y entre dos desconocidos gana el que suena a cuenta (un modal «Mantenimiento» no tapa a su «verificación» en otro nodo)
        if (s && (!errorVisto || (SEN_FALLO().includes(errorVisto.s) && !SEN_FALLO().includes(s)) || (s === 'aviso que suena a cuenta' && errorVisto.s !== s))) errorVisto = { s, texto: a.crudo.slice(0, 200) };
      }
    } catch (e) { /* el vigía nunca rompe nada */ }
  }
  const vigia = new MutationObserver(() => {
    if (!corriendo || alarma || vigiaProg) return;
    vigiaProg = setTimeout(mirarAhora, Math.max(120, 400 - (Date.now() - vigiaT)));
  });
  function hayDesafio() {
    // reCAPTCHA + (26-10 v2c H9) iframes de Cuentas de Google / «/sorry/» a la vista: la misma prueba para todos
    return qsa([X.recaptcha_css || "iframe[src*='recaptcha'][src*='bframe']", V.iframe_cuenta_css].filter(Boolean).join(', ')).some((f) => {
      if (!vis(f) || !enPantalla(f)) return false;
      if (X.recaptcha_ignorar_css && f.closest(X.recaptcha_ignorar_css)) return false;
      const r = f.getBoundingClientRect();
      return r.width >= 150 && r.height >= 60;
    });
  }
  // propias: tarjetas que ya son de un envío nuestro aunque todavía no estén ancladas (las que están llegando)
  function frenos(propias, extra) {
    if (alarma) throw new Stop(alarma.motivo);
    const sc = mirarSeñales(extra);   // (27-10 v2j) un LÍMITE se anota (espera), no frena
    if (sc) throw new Stop(dispararCuenta(sc).motivo);
    if (parar) throw new Stop(parar);
    const en = errorNuevo(propias);
    if (en) {
      log('⚠ ERROR NUEVO de Flow (fuera de una tarjeta nuestra): «' + en.texto + '»');
      // 26-10 v2d (H4) → 27-10 v2j (Leandro: Claude sigue «también tras un error nuevo»): un error, conocido o DESCONOCIDO, es
      // pausa suave que el puente puede Seguir. Sólo el aviso que SUENA A CUENTA (raíces sin lista: puede ser un desafío) queda sólo panel
      pausarSuave('Flow dice «' + en.texto + '» fuera de una tarjeta nuestra: no mando nada nuevo (mirá Flow y tocá Seguir)', 'error', en.s === 'aviso que suena a cuenta');
      if (enEnvio) throw new Aplazar('error nuevo');
    }
  }
  // PAUSA SUAVE automática (con aviso). soloPanel: el «Seguir» del puente se rechaza; sólo Leandro, desde el panel.
  // (27-10 v2j) Sin soloPanel (undefined) = el puente PUEDE seguir (antes: 'error' = sólo panel, H4). Sólo panel queda para
  // rechazos de políticas y el aviso que suena a cuenta (y, fuera de acá, la Pausa del panel y la depuración cancelada)
  function pausarSuave(motivo, clave, soloPanel) {
    if (soloPanel === undefined) soloPanel = false;
    if (pausa && pausa.motivo === motivo && (!soloPanel || pausa.soloPanel)) return;
    pausa = { auto: true, motivo, soloPanel: !!(soloPanel || (pausa && pausa.soloPanel)) };
    setRun({ estado: 'pausa', msg: motivo, ...(soloPanel ? { soloPanel: motivo } : {}) });
    log('PAUSA: ' + motivo);
    logEnFlow('pausa');   // (27-10 v2i) qué sigue generándose en Flow (en pausa se mira y se baja)
    if (soloPanel) bg({ type: 'avisar', clave: clave || 'pausa', titulo: 'Cola Flow se pausó (seguís vos)', texto: motivo });
    else avisar(clave || 'pausa', 'Cola Flow se pausó', motivo);
  }
  // todo clic «a mano» del script pasa por acá: con un freno de cuenta encima no sale NINGUNO
  // 26-10 v2c: la página se mira JUSTO ANTES de cada clic (el vigía tarda 120-400 ms: en ese hueco salía un clic)
  function cuentaYa() {
    if (alarma) throw new Stop(alarma.motivo);
    const sc = señalCuenta();
    if (sc) throw new Stop(dispararCuenta(sc).motivo);
  }
  function pulsar(el) {
    cuentaYa();
    if (parar) throw new Stop(parar);
    el.click();
  }

  // ------------------------------------------------------------------ clic real (chrome.debugger) — v1
  let ultimoMov = null;
  window.addEventListener('mousemove', (e) => { if (e.isTrusted) ultimoMov = { x: e.clientX, y: e.clientY, t: e.target }; }, true);
  const centro = (el) => { const r = el.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; };
  const contiene = (el, h) => !!h && (h === el || el.contains(h));
  async function moverA(x, y) {
    if (alarma) throw new Stop(alarma.motivo);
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
  // o (sólo el envío): antes() anota «el clic sale» ANTES de mandarlo · ultimo() = el último chequeo, sin esperas
  // (si falla, desmarcar() borra la marca: no salió nada)
  async function clicReal(el, que, o) {
    for (let i = 0; i < 4; i++) {
      await gate();
      if (!el.isConnected) throw new Error('Se fue de la página: ' + que);
      if (el.scrollIntoView) el.scrollIntoView({ block: 'center', inline: 'center' });
      await raw(200);
      if (!vis(el)) throw new Error('No se ve ' + que);
      const { x, y } = centro(el);
      if (!contiene(el, document.elementFromPoint(x, y))) { await raw(500); continue; }
      const ev = await moverA(x, y);
      if (!ev) throw new Error('El clic real no llega a la página (' + que + ')');
      if (Math.abs(ev.x - x) > 3 || Math.abs(ev.y - y) > 3) {
        const kx = ev.x > 20 ? (x * escala) / ev.x : null;
        const ky = ev.y > 20 ? (y * escala) / ev.y : null;
        const k = kx && ky ? (Math.abs(kx - ky) / kx < 0.05 ? (kx + ky) / 2 : null) : kx || ky;
        if (k && k > 0.2 && k < 5) { escala = k; await log('Clic real: escala ' + k.toFixed(3)); }
        continue;
      }
      if (!contiene(el, ev.t)) { await raw(400); continue; }
      cuentaYa();
      if (o && o.antes) await o.antes();
      try {
        cuentaYa();
        if (parar) throw new Stop(parar);
        if (o && o.ultimo) o.ultimo();
      } catch (e) {
        if (o && o.desmarcar) await o.desmarcar();
        throw e;
      }
      const r = await bg({ type: 'clic', x: x * escala, y: y * escala });
      if (r.freno) {   // (lente cuenta) el SW miró la página justo antes de apretar y había un aviso de cuenta: el clic NO salió
        if (o && o.desmarcar) await o.desmarcar();
        cuentaYa();
      }
      if (!r.ok) throw new Error('Clic real: ' + r.error);
      await raw(250);
      return;
    }
    throw new Error('No pude hacer clic real en ' + que);
  }
  function escape() {
    if (alarma) return;   // 26-10 (revisor H7): con el freno de cuenta puesto ni una tecla: un Escape cierra el diálogo de cuenta de Flow
    const sc = señalCuenta();   // aviso ya a la vista pero el vigía todavía sin alarma (120-400 ms): se frena acá, sin throw (se llama desde finally)
    if (sc) { dispararCuenta(sc); return; }
    const t = document.activeElement || document.body;
    for (const type of ['keydown', 'keyup']) {
      t.dispatchEvent(new KeyboardEvent(type, { key: 'Escape', code: 'Escape', keyCode: 27, bubbles: true, cancelable: true }));
    }
  }

  // ------------------------------------------------------------------ la mano de Leandro
  async function pedirMano(msg) {
    msgEspera = msg;
    await setRun({ estado: 'espera', msg, mano: true });
    await log('Falta tu mano: ' + msg);
    avisar('mano', 'Cola Flow: falta tu mano', msg);
    const t0 = Date.now();
    try {
      await new Promise((res, rej) => { mano = { res, rej }; });
    } finally {
      mano = null;
      msgEspera = '';
      msPausa += Date.now() - t0;
    }
    await setRun({ estado: pausa ? 'pausa' : 'corriendo', msg: '', mano: false });
  }

  // ------------------------------------------------------------------ que NO se rompa: una falla = ese ítem, no la cola
  async function limpiar() {   // deja Flow como para el próximo envío (menús, listas, ajustes abiertos)
    try {
      if (qsa(X.menu_items_css || '[role=menuitem]').some(vis) || opciones().length) escape();
      await raw(250);
      if (radios().length) await cerrarAjustes();
    } catch (e) { /* lo que se pueda */ }
  }
  // una falla de PÁGINA (no aparece un botón, un menú, una descarga): el ítem queda en error y la cola sigue;
  // 2 seguidas por el MISMO motivo → pausa sola (¿cambió Flow?). Un paso del mismo tipo que sale bien la borra.
  async function registrarFallo(it, motivo, que) {
    const clave = norm(it ? motivo.split(it.id).join('<id>') : motivo).replace(/\d+/g, 'N');
    fallos = clave === fallos.clave ? { clave, n: fallos.n + 1, que } : { clave, n: 1, que };
    if (fallos.n >= 2) pausarSuave('2 seguidos fallaron igual («' + motivo.slice(0, 90) + '»): ¿cambió Flow? Mirá y tocá Seguir', 'pausa');
  }

  // insignias doradas «P02·1» sobre las imágenes que esperan elección
  function pintarInsignias(lista) {   // [{el, texto}]
    lista.forEach((o, i) => {
      let b = insignias[i];
      if (!b) {
        b = document.createElement('div');
        b.setAttribute('data-cola-flow', '');
        b.style.cssText = 'position:fixed;z-index:2147483647;pointer-events:none;background:#C8941E;color:#1A1A1A;' +
          'font:700 16px/1 system-ui,sans-serif;padding:5px 9px;border-radius:12px;box-shadow:0 1px 4px rgba(0,0,0,.45)';
        document.documentElement.appendChild(b);   // fuera de <body>: no entra en el texto que se vigila
        insignias[i] = b;
      }
      const r = o.el.getBoundingClientRect();
      b.textContent = o.texto;
      b.style.left = Math.round(r.left + 8) + 'px';
      b.style.top = Math.round(r.top + 8) + 'px';
      b.style.display = r.width > 0 && r.bottom > 0 && r.top < innerHeight ? 'block' : 'none';
    });
    insignias.slice(lista.length).forEach((b) => { b.style.display = 'none'; });
  }
  function quitarInsignias() { insignias.splice(0).forEach((b) => b.remove()); }

  // ------------------------------------------------------------------ ajustes y modelo — v1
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
    pulsar(b);
    await esperar(() => radios().length > 0, T.timeout_selector_s || 15, 'el panel de ajustes');
    await raw(250);
  }
  async function cerrarAjustes() {
    if (!radios().length) return;
    const b = qsa(SEL.sel.ajustes.css).find(vis);
    if (b) pulsar(b);
    await raw(400);
    if (radios().length) escape();
    await raw(300);
  }
  async function ajuste(label) {
    await abrirAjustes();
    const r = radio(label);
    if (!r) throw new Error('No encuentro el ajuste «' + label + '»');
    if (r.getAttribute('aria-checked') === 'true') return;
    pulsar(r);
    await esperar(() => { const x = radio(label); return x && x.getAttribute('aria-checked') !== 'false'; }, 5, 'que quede «' + label + '»');
    await pausaAccion();
  }
  async function modoSigue(label) {
    await abrirAjustes();
    const r = radio(label);
    const v = r ? r.getAttribute('aria-checked') : null;
    await cerrarAjustes();
    return v === null ? null : v === 'true';
  }
  // (0.6.0 v2l) el modelo de VIDEO (CF.MODELO_VIDEO, fijo) que no se puede SELECCIONAR o CONFIRMAR → PAUSA sin enviar, con
  // el motivo en el registro. Nunca otro modelo (ni Fast, ni Quality, ni «Lite» a secas): se espera a que Leandro mire.
  async function pausaModelo(que) {
    const motivo = 'No puedo poner el modelo de video ' + CF.MODELO_VIDEO + ' (' + que + '): no mando nada con otro modelo (regla de Leandro). Mirá Flow y tocá Seguir';
    escape();
    await log('⏸ MODELO: ' + motivo);
    pausarSuave(motivo, 'modelo');
    throw new Aplazar('modelo');
  }
  async function modelo(nombre) {
    const fijo = nombre === CF.MODELO_VIDEO;
    const n = norm(nombre);
    const lp = n.includes('lower priority');
    const ok = (t) => { t = norm(t); return t.includes(n) && (lp || !t.includes('lower priority')); };
    let b = qsa(SEL.sel.modelo.css).find(vis);
    if (!b) { await abrirAjustes(); b = qsa(SEL.sel.modelo.css).find(vis); }
    if (!b) { if (fijo) await pausaModelo('no encuentro el selector de modelo'); throw new Error('No encuentro el selector de modelo'); }
    if (ok(txt(b))) return;
    pulsar(b);
    const menu = await blando(esperar(() => qsa(SEL.sel.modelo.opcion).some(vis), T.timeout_selector_s || 15, 'el menú de modelos'), false);
    if (!menu) { if (fijo) await pausaModelo('no se abrió el menú de modelos'); throw new Error('No aparece el menú de modelos'); }
    const ops = qsa(SEL.sel.modelo.opcion).filter((e) => vis(e) && ok(txt(e))).sort((a, c) => txt(a).length - txt(c).length);
    if (!ops.length) { escape(); if (fijo) await pausaModelo('Flow no lo ofrece en el menú'); throw new Error('No hay modelo «' + nombre + '»'); }
    pulsar(ops[0]);
    const listo = await blando(esperar(() => { const x = qsa(SEL.sel.modelo.css).find(vis); return x && ok(txt(x)); }, 5, 'el modelo'), false);
    if (!listo && fijo) await pausaModelo('lo elegí y el compositor no lo muestra');
    if (!listo) await log('⚠ no pude confirmar el modelo «' + nombre + '» (el costo igual se lee antes de enviar)');
    await pausaAccion();
  }

  // ------------------------------------------------------------------ la grilla: tarjetas terminadas y en curso
  const MENU = () => SEL.sel.menu_tarjeta.css;
  const fuera = (e) => !!e.closest(X.fuera_de_grilla_css || '[role=listbox],[role=menu],[role=dialog]') || !!e.closest('[data-cola-flow]');
  let ZONA = null;   // la caja del prompt + «Iniciar generación»: nada de ahí es una tarjeta
  function zonaComposer() {
    if (ZONA && ZONA.isConnected) return ZONA;
    const ed = qsa(SEL.sel.prompt.css)[0];
    const b = qsa(SEL.sel.enviar.css)[0];
    ZONA = null;
    if (ed && b) for (let a = ed.parentElement; a && a !== document.body; a = a.parentElement) if (a.contains(b)) { ZONA = a; break; }
    return ZONA;
  }
  const enComposer = (el) => { const z = zonaComposer(); return !!z && z.contains(el); };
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
  function claveVideo(tile, el) {
    const m = tile.querySelector('[data-media-id]');
    if (m) return 'm:' + m.getAttribute('data-media-id');
    const v = tile.querySelector('video');
    const s = v && (v.currentSrc || v.getAttribute('src') || (v.querySelector('source[src]') || {}).src || v.getAttribute('poster'));
    const i = tile.querySelector('img[src]');
    const u = s || (i && (i.currentSrc || i.src));
    if (u) return 'u:' + huella(u);
    return 'e:' + SESION + ':' + idElem(el);   // sin medio a la vista: identidad (sólo esta carga)
  }
  // Una «tarjeta» = el ancestro MÁS ALTO que contiene una sola señal (imagen, video o marcador «NN %»/«en cola»/error).
  // Así el marcador de un envío y el medio que lo reemplaza caen en el MISMO elemento (si Flow no rehace la celda).
  function tiles() {
    const prim = [];
    const marc = [];
    const vistos = new Set();
    for (const img of qsa(SEL.sel.tarjeta_imagen.css)) {
      if (vistos.has(img) || fuera(img) || enComposer(img) || img.closest(X.tile_video_css || 'flow-video-tile')) continue;
      if (!img.getAttribute('data-media-id')) continue;
      vistos.add(img);
      prim.push({ el: img, clase: 'imagen' });
    }
    for (const t of qsa(X.tile_video_css || 'flow-video-tile')) {
      if (vistos.has(t) || fuera(t) || enComposer(t)) continue;
      vistos.add(t);
      prim.push({ el: t, clase: 'video' });
    }
    const reP = rx(V.progreso_regex || '^\\s*\\d{1,3}\\s?%\\s*$');
    const enc = (X.senales_en_curso || []).map(norm);
    // 26-10 v2c: + las frases FUERTES de rechazo (una tarjeta que dice sólo «infringe nuestras políticas» es rechazo)
    // (27-10 v2j, 13:46 real) + las frases FUERTES de LÍMITE: «Error · Has alcanzado tu límite de uso… · No se te ha cobrado» en la
    // tarjeta = tarjeta TERMINADA CON ERROR (nunca candidata de atribución ni de elección); observar() la reencola, no la rechaza
    const err = (X.senales_error || []).concat(AV().fallo_tarjeta || []).map(norm).filter(Boolean);
    const errLim = (AV().limite_pagina || []).map(norm).filter(Boolean);
    const avisoCss = AV().donde_css || '[role=alert],[role=alertdialog],[role=dialog],[role=status],[aria-live=assertive],[aria-live=polite]';
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      const s = n.nodeValue;
      if (!s || s.length > 160) continue;
      const t = norm(s);
      if (!t) continue;
      const lim = !reP.test(s) && !enc.includes(t) && !err.some((e) => t.includes(e)) && errLim.some((e) => t.includes(e));
      const clase = reP.test(s) || enc.includes(t) ? 'curso' : err.some((e) => t.includes(e)) || lim ? 'error' : null;
      const el = clase && n.parentElement;
      if (!el || vistos.has(el) || fuera(el) || enComposer(el)) continue;
      // (27-10 v2k) el TOAST de límite de la página (13:14) NO es una tarjeta: si no, era «4 tarjetas de 3» (ambiguo) y, siendo
      // «tarjeta», señalAviso lo salteaba (nunca abría el límite). Sólo cuenta dentro de una celda con botones (13:46: ↻/reuse/basura)
      if (lim && el.closest(avisoCss)) continue;
      vistos.add(el);
      marc.push({ el, clase, lim });
    }
    const todas = prim.concat(marc);
    const cuenta = new Map();
    for (const c of todas) for (let a = c.el.parentElement; a && a !== document.body; a = a.parentElement) cuenta.set(a, (cuenta.get(a) || 0) + 1);
    const z = zonaComposer();
    const raiz = (el) => {
      let r = el;
      for (let a = el.parentElement, i = 0; a && a !== document.body && i < 12; a = a.parentElement, i++) {
        if (cuenta.get(a) !== 1 || (z && a.contains(z))) break;
        r = a;
      }
      return r;
    };
    const out = [];
    const porRaiz = new Map();
    for (const c of prim) {
      const o = { el: c.el, clase: c.clase, root: raiz(c.el) };
      porRaiz.set(o.root, o);
      out.push(o);
    }
    for (const c of marc) {
      let root = raiz(c.el);
      if (c.lim && !root.querySelector('button,[role=button]')) continue;   // (v2k) texto de límite suelto (toast), no una celda
      // marcador DENTRO de una tarjeta con medio (p. ej. video que todavía procesa): es la misma tarjeta, en curso
      const p = root.parentElement;
      const hermana = p && cuenta.get(p) === 2 && p.querySelectorAll(MENU()).length <= 1 ? out.find((o) => o.root.parentElement === p && o.clase !== 'curso') : null;
      if (hermana && (hermana.clase === 'imagen' || hermana.clase === 'video')) {
        hermana.root = p;
        hermana.clase = c.clase === 'error' ? 'error' : 'curso';
        continue;
      }
      if (porRaiz.has(root)) { const o = porRaiz.get(root); o.clase = c.clase === 'error' ? 'error' : 'curso'; continue; }
      const o = { el: c.el, clase: c.clase, root };
      porRaiz.set(root, o);
      out.push(o);
    }
    for (const o of out) {
      o.key = o.clase === 'imagen' ? 'm:' + o.el.getAttribute('data-media-id') : o.clase === 'video' ? claveVideo(o.root, o.el) : null;
      o.srcH = o.clase === 'imagen' ? huella(o.el.currentSrc || o.el.src) : '';
      o.tile = o.root;   // compatibilidad con las funciones de la v1 (menú, ❤, descarga)
    }
    return out;
  }
  const esFinal = (t) => t.clase === 'imagen' || t.clase === 'video';
  const claveFirme = (k) => !!k && !k.startsWith('e:');
  const ligado = (A, R) => A === R || A.contains(R) || R.contains(A);
  const tarjetasImagen = () => tiles().filter((t) => t.clase === 'imagen');
  const esFavorito = (o) => !!o.tile.querySelector(SEL.sel.favorito.si);
  async function botonMenu(o) {
    let b = o.tile.querySelector(MENU());
    if (!b || !vis(b)) {
      await blando(hover(o.tile));
      await raw(600);
      b = o.tile.querySelector(MENU());
    }
    return b;
  }
  const itemMenu = (re) => qsa(X.menu_items_css || '[role=menuitem]').find((e) => vis(e) && rx(re).test(norm(txt(e))));
  const botonRx = (re) => qsa('button, [role=button]').find((b) => vis(b) && rx(re).test(norm(txt(b))));
  function scrollGrilla() {
    let s = window.scrollY || 0;
    const t = tiles().find(esFinal);
    for (let a = t && t.root.parentElement; a && a !== document.body; a = a.parentElement) {
      if (a.scrollHeight > a.clientHeight + 4 && /(auto|scroll)/.test(getComputedStyle(a).overflowY)) { s += a.scrollTop; break; }
    }
    return s;
  }

  // ------------------------------------------------------------------ ingredientes / fotograma — v1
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
    const cat = (o) => norm(txt(o) + ' ' + (o.getAttribute('aria-label') || '') + ' ' + qsa('img[alt]', o).map((i) => i.getAttribute('alt')).join(' '));
    let m = ops.filter((o) => cat(o).includes(t));
    if (m.length > 1) {   // (lente nombres) «sujeto» también calza con «sujeto2»: el nombre ENTERO gana antes que el ❤
      const ex = m.filter((o) => (' ' + cat(o) + ' ').includes(' ' + t + ' '));
      if (ex.length) m = ex;
    }
    if (m.length > 1) {
      const f = m.filter((o) => /(^| )favorite( |$)/.test(norm(txt(o))));
      if (f.length) m = f;
    }
    return m.length === 1 ? m[0] : null;
  }
  const inicioVacio = () => {
    const b = botonRx(X.inicio_regex || '^(\\S+ )?inicio$');
    return !!b && !b.querySelector('img');
  };
  async function escribirEn(el, texto) {
    cuentaYa();   // 26-10 (revisor H7): con un aviso de cuenta (puesto o recién aparecido) no se escribe nada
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
  async function porMenu(t, antes, modo) {
    const mb = await botonMenu(t);
    if (!mb) return false;
    pulsar(mb);
    const it = await blando(esperar(() => itemMenu(X.anadir_menu_regex || 'anadir a (la )?peticion'), 5, '«Añadir a la petición»'));
    if (!it) { escape(); return false; }
    pulsar(it);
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
  async function porLista(ref, antes, modo) {
    const abridor = modo === 'Fotogramas' ? botonRx(X.inicio_regex || '^(\\S+ )?inicio$') : qsa(SEL.sel.ingrediente.css).find(vis);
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
  async function ponerImagen(ref, modo, que, idRef) {
    const antes = chips().length;
    let como = null;
    // (27-10 v2g) el PRODUCTO: si ya lo subí a este proyecto, lo busco por su tarjeta (clave/huella), no sólo por el nombre
    const esProducto = !ref.key && !!X.producto_nombre && norm(ref.titulo || '') === norm(X.producto_nombre);
    if (esProducto) ref = (await productoConocido()) || ref;
    const t = buscarTarjeta(ref);
    let sub = null;
    if (t && (await blando(porMenu(t, antes, modo), false))) como = 'el menú de la tarjeta';
    else if (await blando(porLista(ref, antes, modo), false)) como = 'la lista';
    else if (esProducto && (sub = await subirProducto(modo, antes)).ok) como = 'la subida automática (' + V.producto_archivo + ')';
    else {
      if (sub && !sub.ok) await log('· ' + que + ': no lo subí solo (' + sub.motivo + '): te pido la mano');
      await pedirMano(sub && sub.chipPuesto ? 'Subí ' + X.producto_nombre + ' y lo puse, pero no pude confirmar que el ingrediente sea ése: revisalo en la petición y tocá Seguir'
        : 'Poné ' + que + (ref.titulo ? ' («' + ref.titulo + '»)' : '') + ' y tocá Seguir');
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
  async function refDe(id) {
    const p = await prog(id);
    return p.elegida || p.ref_aprendida || { titulo: id };
  }

  // ------------------------------------------------------------------ (27-10 v2g) SUBIR una imagen del disco (la da el puente)
  // Mismo drop sintético que subirSujeto (FLOW-MAPA «subir archivo»: DragEvent drop con File en el centro, aparece a los
  // ~10 s). La subida = una tarjeta de IMAGEN nueva (no estaba antes del drop, no es de un envío nuestro): por su NOMBRE
  // primero; si no, la ÚNICA nueva. Dos o más sin nombre → no adivina. Nunca con un aviso de cuenta (cuentaYa antes del drop).
  let ocupadoEn = '';                               // subiendo ahora (lo mira «recargar» / «subir» del puente)
  let PRODUCTO = { falta: false, fallo: null };     // falta = no está en el proyecto y espera a que no haya imágenes generándose
  const proyecto = () => location.origin + location.pathname;
  async function productoConocido() {
    const p = ((await leer('productoSubido')) || {})[proyecto()];
    return p && p.ref && p.ref.key ? { ...p.ref } : null;
  }
  const imagenEnVuelo = () => gruposActivos().some((a) => a.g.tipo === 'imagen' && a.g.clic && !a.g.completo);
  async function soltarYEsperar(a, o) {   // a = {nombre, mime, b64} (null = ya se soltó: sólo espera) · → {t, porNombre} | {error}
    const vigilar = async () => {
      if (alarma) throw new Stop(alarma.motivo);
      if (parar) throw new Stop(parar);
      if (o.corrida && urlInicio && location.href.split(/[?#]/)[0] !== urlInicio) await gate();   // cambio de página: gate() frena (sólo panel)
      cuentaYa();
    };
    const ts = tiles();
    const keys = new Set(o.keys || ts.map((t) => t.key).filter(Boolean));
    const snap = new WeakSet(o.keys ? [] : ts.map((t) => t.root));
    const base = norm(String(o.nombre || (a && a.nombre) || '').replace(/\.[^.]+$/, ''));
    if (a) {
      const bin = atob(a.b64);
      const bytes = new Uint8Array(bin.length);
      for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
      const file = new File([bytes], a.nombre, { type: a.mime || 'image/png' });
      const dt = new DataTransfer();
      dt.items.add(file);
      const dest = document.elementFromPoint(innerWidth / 2, innerHeight / 2) || document.body;
      await vigilar();
      if (o.antes) await o.antes([...keys]);   // marca «ya se soltó» ANTES del drop (un corte en la espera no la suelta 2 veces)
      cuentaYa();
      for (const type of ['dragenter', 'dragover', 'drop']) dest.dispatchEvent(new DragEvent(type, { bubbles: true, cancelable: true, dataTransfer: dt }));
      await log('Subiendo ' + a.nombre + ' (aparece a los ~10 s)…');
    }
    const ajena = (x) => [...MEM.values()].some((m) => m.anclas.some((A) => A.isConnected && ligado(A, x.root)));
    const conocidas = new Set(ITEMS.flatMap((it) => ['g_img', 'g_vid'].flatMap((c) => ((PROG[it.id] || {})[c] || {}).keys || [])));
    const t0 = Date.now();
    let varias = 0;
    for (;;) {
      await vigilar();
      const c = tiles().filter((x) => x.clase === 'imagen' && x.key && !keys.has(x.key) && !snap.has(x.root) && !conocidas.has(x.key) && !ajena(x));
      const porNombre = base ? c.filter((x) => norm(tituloTarjeta(x.tile) + ' ' + (x.el.getAttribute('alt') || '')).includes(base)) : [];
      if (porNombre.length === 1) return { t: porNombre[0], porNombre: true };
      if (c.length === 1) return { t: c[0], porNombre: false };
      if (c.length > 1 && ++varias >= 3) return { error: 'tras subir aparecieron ' + c.length + ' imágenes nuevas y ninguna (o más de una) dice «' + base + '»: no sé cuál es' };
      if (Date.now() - t0 > (V.subida_espera_s || 90) * 1000) return { error: 'la imagen subida no apareció en ' + (V.subida_espera_s || 90) + ' s' };
      await raw(1000);
    }
  }
  // el producto no está en el proyecto (ni por la tarjeta ni por la lista): lo sube solo desde el disco (V.producto_archivo),
  // lo pone como ingrediente y verifica el chip por la HUELLA de la imagen. Algo falla → {ok:false} y ponerImagen pide la mano.
  async function subirProducto(modo, antes) {
    if (V.producto_subir === false || !V.producto_archivo) return { ok: false, motivo: 'subida automática apagada' };
    if (PRODUCTO.fallo) return { ok: false, motivo: PRODUCTO.fallo };
    // una imagen NUESTRA generándose: su tarjeta podría confundirse con la subida → el ítem vuelve a la cola sin mandar
    // nada (Aplazar) y plan() no manda lo que pide el producto hasta que no quede ninguna generándose
    if (imagenEnVuelo()) {
      if (!PRODUCTO.falta) await log('· ' + X.producto_nombre + ' no está en el proyecto: lo subo cuando terminen las imágenes que se generan');
      PRODUCTO.falta = true;
      throw new Aplazar('producto');
    }
    PRODUCTO.falta = true;
    const proy = proyecto();
    const todo = (await leer('productoSubido')) || {};
    const prev = todo[proy] || {};
    const reanuda = !!(prev.subiendo && Date.now() - (prev.subiendo.t || 0) < 5 * 60e3);   // se soltó y un corte cortó la espera
    let a = null;
    if (!reanuda) {
      a = await bg({ type: 'archivo', ruta: V.producto_archivo });
      if (!a.ok) { PRODUCTO.fallo = 'no pude traer ' + V.producto_archivo + ': ' + a.error; return { ok: false, motivo: PRODUCTO.fallo }; }
      a.nombre = X.producto_nombre + (/\.[a-z0-9]+$/i.exec(a.nombre || '') || ['.png'])[0];
    }
    const guardar = async (x) => { const m = (await leer('productoSubido')) || {}; m[proy] = x; await S.set({ productoSubido: m }); };
    ocupadoEn = 'subiendo ' + X.producto_nombre;
    let r;
    try {
      r = await soltarYEsperar(a, { corrida: true, nombre: X.producto_nombre, keys: reanuda ? prev.subiendo.keys : null,
        antes: (keys) => guardar({ ...prev, subiendo: { t: Date.now(), keys } }) });
    } finally { ocupadoEn = ''; }
    if (r.error) { await guardar({ ...prev, subiendo: null }); PRODUCTO.fallo = r.error; return { ok: false, motivo: r.error }; }
    const ref = { key: r.t.key, srcH: r.t.srcH, titulo: tituloTarjeta(r.t.tile) || X.producto_nombre, porNombre: r.porNombre };
    await guardar({ ref, t: Date.now(), subiendo: null });
    await log('· ' + X.producto_nombre + ' subido al proyecto (' + (r.porNombre ? 'por su nombre' : 'la única imagen nueva') + ')');
    await raw(1500);
    let puesto = chips().length > antes;   // ¿el drop ya lo puso en la petición? (SIN PROBAR en Flow real)
    if (!puesto) {
      const tt = tiles().find((x) => x.clase === 'imagen' && x.key === ref.key);
      puesto = (tt && (await blando(porMenu(tt, antes, modo), false))) || (await blando(porLista(ref, antes, modo), false));
    }
    if (!puesto) { PRODUCTO.fallo = 'lo subí pero no lo pude poner en la petición'; return { ok: false, motivo: PRODUCTO.fallo }; }
    const ch = chips()[chips().length - 1];
    const im = ch && ch.querySelector('img:not([alt=cancel])');
    const h = im ? huella(im.currentSrc || im.src) : '';
    if (chips().length !== antes + 1 || !h || h !== ref.srcH) {
      await log('⚠ el ingrediente no calza con la imagen subida (chips ' + antes + '→' + chips().length + ', huella ' + (h || '-') + ' ≠ ' + (ref.srcH || '-') + ')');
      PRODUCTO.fallo = 'el chip no calza con la imagen subida';
      return { ok: false, motivo: PRODUCTO.fallo, chipPuesto: true };
    }
    PRODUCTO.falta = false;
    return { ok: true };
  }

  // ------------------------------------------------------------------ prompt y costo — v1
  async function prepararModo(modo, extras, nombreModelo) {
    await abrirAjustes();
    await ajuste(modo);
    for (const a of extras) await ajuste(a);
    await modelo(nombreModelo);
    await cerrarAjustes();
    await quitarChips();
  }
  const cajaPrompt = () => qsa(SEL.sel.prompt.css).find(vis);
  async function escribirPrompt(texto) {
    const ed = await esperar(cajaPrompt, T.timeout_selector_s || 15, 'la caja del prompt');
    cuentaYa();   // (H7) ídem: ni texto con el freno de cuenta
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
    for (const e of qsa(ATR.map((a) => `[${a}*="onsumir"]`).join(','))) fuentes.push(norm(ATR.map((a) => e.getAttribute(a) || '').join(' ')));
    const out = [];
    for (const f of fuentes) for (const m of f.matchAll(re)) out.push(parseInt(m[1], 10));
    return out;
  }
  async function leerCosto(boton) {
    let c = costos();
    if (!c.length) { await blando(hover(boton)); await raw(900); c = costos(); }
    if (!c.length) { await abrirAjustes(); await raw(300); c = costos(); await cerrarAjustes(); }
    if (!c.length) throw new Stop(dispararCuenta({ motivo: 'no veo «La generación consumirá N puntos» (¿cambió Flow o cobra?)', texto: 'sin texto de costo' }).motivo);
    return Math.max(...c);
  }

  // ------------------------------------------------------------------ ENVÍO + llegada de sus marcadores
  const memDe = (id, tipo) => {
    const k = id + ':' + tipo;
    if (!MEM.has(k)) MEM.set(k, { anclas: [], snap: new WeakSet(), snapOk: false, cursoFoto: [], st: null, raras: new WeakMap(), cand: '', demas: 0, dudas: 0 });
    return MEM.get(k);
  };
  const campoDe = (tipo) => (tipo === 'imagen' ? 'g_img' : 'g_vid');
  // (0.6.1 F1a) el envío que volvió a la cola por «no salió nada» a los 60 s (PorLimite): su g y su foto de la grilla, para volver a
  // mirar ANTES de reenviarlo (unas tarjetas tardías serían suyas: dudoso, nunca un 2.º envío). ítem:tipo → {g, snap, prompt}
  // (0.6.1 G1, revisión H1) la RAM sola NO alcanzaba: un F5 en plena espera la vaciaba y Frenar + `cola --estado` + Empezar (corrida
  // nueva) la descartaba → el reenvío salía igual con las tardías a la vista (el mismo prompt generado DOS veces). Ahora el envío
  // perdido queda también en el STORAGE (prog[id].perdido_img|perdido_vid = {g, prompt, t}: sobrevive al F5, a Frenar y a volver a
  // cargar la cola con su estado). La RAM (misma página) mira por IDENTIDAD de nodo, como antes y sin mirar la corrida; sin RAM se
  // mira por CLAVES y por CUENTA (tardiasSinFoto). Se borra recién cuando el reenvío SALE (antes del clic) o al volverse dudoso.
  const PERDIDOS = new Map();
  const perdidoK = (tipo) => (tipo === 'video' ? 'perdido_vid' : 'perdido_img');
  const promptDe = (it, tipo) => (tipo === 'imagen' ? it.prompt_imagen : it.prompt_video) || '';
  function anclasAjenas(id, tipo) {
    const out = [];
    for (const [k, m] of MEM) if (k !== id + ':' + tipo) for (const a of m.anclas) if (a.isConnected) out.push(a);
    return out;
  }
  // (0.6.1 G1) sin la foto de la grilla del envío perdido (tras un F5): ¿hay tarjetas que no estaban al enviarlo y que no son de
  // otro envío? fin = terminadas de su tipo con clave nueva (fuera de su foto de claves y de las claves de todo envío conocido) ·
  // curso = en curso sin dueño, menos las que esperan otros envíos en vuelo sin tarjetas · ciega = no veo NINGUNA de las tarjetas
  // que había al enviarlo (Flow cambió la grilla: no se puede comparar). Cualquiera > 0 o ciega → dudoso (nunca un 2.º envío).
  function tardiasSinFoto(item, tipo, g, ts) {
    const propias = new Set(Object.values(PROG).flatMap((p) => ['g_img', 'g_vid'].flatMap((c) => (((p || {})[c] || {}).keys || [])))
      .concat(((PROG || {})._subida || {}).keys || []));   // + la subida del producto (su tarjeta no es de ningún envío)
    const anclada = (t) => [...MEM.values()].some((m) => m.anclas.some((A) => A.isConnected && ligado(A, t.root)));
    const libre = (t) => !anclada(t) && !rechazadas.some((R) => ligado(R, t.root));
    const antes = Array.isArray(g.snapKeys) ? g.snapKeys : [];
    const fin = ts.filter((t) => t.clase === tipoK(tipo) && claveFirme(t.key) && !antes.includes(t.key) && !propias.has(t.key) && libre(t)).length;
    let ajenas = 0;   // marcadores «NN %» que esperan otros envíos ya salidos (sin sus tarjetas ancladas todavía)
    for (const a of gruposActivos()) if (a.item.id !== item.id && a.g.clic && !a.g.completo && !a.m.anclas.some((A) => A.isConnected)) ajenas += Math.max(0, (a.g.pedidas || a.g.n || 0) - (a.g.keys || []).length);
    const curso = Math.max(0, ts.filter((t) => t.clase === 'curso' && libre(t)).length - ajenas);
    const ciega = !!antes.length && !ts.some((t) => antes.includes(t.key));
    return { n: fin + curso, fin, curso, ciega };
  }
  function ambiguo(ids, msg) {
    grillaInestable = true;
    for (const id of ids) setProg(id, { ambiguo: true });
    avisar('frenado', 'Cola Flow frenó', msg);
    const s = new Stop(msg + ' — no adivino: bajalas a mano o tocá el ítem para reenviarlo; Seguir sigue con el resto de a 1.');
    s.ambiguo = true;
    return s;
  }
  // ¿el texto de la tarjeta trae el prompt? (n-gramas de 4 palabras propios de ese prompt; null = no se sabe)
  function gramas(s) {
    const w = norm(s).replace(/[^a-z0-9 ]/g, ' ').split(' ').filter(Boolean);
    const out = new Set();
    for (let i = 0; i + 4 <= w.length; i++) out.add(w.slice(i, i + 4).join(' '));
    return out;
  }
  function textoTarjeta(root) {
    return norm(root.textContent + ' ' + qsa('[aria-label],[title],[alt]', root).map((e) => [e.getAttribute('aria-label'), e.getAttribute('title'), e.getAttribute('alt')].join(' ')).join(' '));
  }
  function dueñoPorPrompt(root, grupos) {   // grupos: [{id, prompt}] → id o null
    const t = gramas(textoTarjeta(root));
    if (t.size < 3) return null;
    const gs = grupos.map((g) => ({ id: g.id, g: gramas(g.prompt) }));
    const hits = gs.map((x) => {
      let h = 0;
      for (const q of x.g) if (t.has(q) && !gs.some((y) => y !== x && y.g.has(q))) h++;
      return { id: x.id, h };
    }).sort((a, b) => b.h - a.h);
    return hits[0] && hits[0].h >= 3 && (!hits[1] || hits[1].h === 0) ? hits[0].id : null;
  }
  const botonEnviar = () => { const x = qsa(SEL.sel.enviar.css).find(vis); return x && !x.disabled && x.getAttribute('aria-disabled') !== 'true' ? x : null; };
  // lo que TIENE que estar puesto al apretar: lo anota la preparación y enviar() lo re-chequea justo antes del clic
  function huellasChips() { return chips().map((ch) => { const i = ch.querySelector('img:not([alt=cancel])'); return i ? huella(i.currentSrc || i.src) : '?'; }); }
  const modeloOk = (nombre, t) => { const n = norm(nombre); t = norm(t); return t.includes(n) && (n.includes('lower priority') || !t.includes('lower priority')); };
  const esperado = (etiquetas, nombreModelo, prompt, fotogramas) => ({ etiquetas, modelo: nombreModelo, prompt: norm(prompt), chips: huellasChips(), inicio: fotogramas ? !inicioVacio() : null });
  function difRapida(esp) {   // SIN esperas: lo que se ve sin abrir nada (la caja, las imágenes de la petición, «Inicio»)
    const dif = [];
    const ed = cajaPrompt();
    const a = ed ? norm(txt(ed)) : '';
    if (!ed || (a !== esp.prompt && !(a.startsWith(esp.prompt.slice(0, 40)) && a.endsWith(esp.prompt.slice(-20))))) dif.push('el prompt');
    if (huellasChips().join(',') !== esp.chips.join(',')) dif.push('las imágenes de la petición');
    if (esp.inicio !== null && esp.inicio !== !inicioVacio()) dif.push('«Inicio»');
    return dif;
  }
  async function verificar(esp) {   // los ajustes y el modelo (abre y cierra el panel de ajustes) + lo rápido
    const dif = [];
    await abrirAjustes();
    for (const l of esp.etiquetas) { const r = radio(l); if (!r || r.getAttribute('aria-checked') !== 'true') dif.push('«' + l + '»'); }
    const mb = qsa(SEL.sel.modelo.css).find(vis);
    if (esp.modelo && (mb ? !modeloOk(esp.modelo, txt(mb)) : esp.modelo === CF.MODELO_VIDEO)) dif.push('el modelo');   // (0.6.0 v2l) video: sin botón = sin confirmar
    await cerrarAjustes();
    return dif.concat(difRapida(esp));
  }
  async function dudoso(item, campo, g, motivo, pausar) {   // el clic salió (o pudo salir) sin ver llegar sus tarjetas
    g.dudoso = motivo;
    await setProg(item.id, { [campo]: g, estado: 'dudoso', error: motivo });
    await log('⚠ DUDOSO ' + item.id + ': ' + motivo + ' — no lo reenvío; si llegan sus tarjetas, las tomo');
    if (pausar) pausarSuave(CF.etiqueta(item) + ' quedó dudoso (' + motivo.slice(0, 120) + '): mirá Flow y tocá Seguir; ese ítem no se reenvía solo', 'mano');
  }
  const rechazosCfg = () => (Array.isArray(V.rechazos_freno) && V.rechazos_freno.length === 2 ? V.rechazos_freno : [3, 5]);
  // «3 rechazos en los últimos 5 envíos» = los últimos 5 CON RESULTADO (listo o rechazado). 26-10 v2c: los que vuelan
  // no cuentan (antes contaban como «no rechazados» y con 3 a la vez 1R·2ok·3R·4R no frenaba)
  const resueltos = () => ventana.filter((x) => x.listo || x.rechazo);
  function podarVentana() {
    const res = resueltos().sort((a, b) => a.seq - b.seq).slice(-rechazosCfg()[1]);
    ventana = ventana.filter((x) => !x.listo && !x.rechazo).concat(res).sort((a, b) => a.seq - b.seq);
  }
  async function sumarVentana(item, g) {   // cada envío confirmado entra a la ventana
    if (!ventana.some((x) => x.seq === g.seq)) ventana.push({ seq: g.seq, id: item.id, rechazo: false, listo: false });
    podarVentana();
    await setRun({ ventana });
  }
  async function resolverVentana(item, g, rechazo) {
    const e = ventana.find((x) => x.seq === g.seq);
    if (e) Object.assign(e, rechazo ? { rechazo: true } : { listo: true });
    else ventana.push({ seq: g.seq, id: item.id, rechazo: !!rechazo, listo: !rechazo });
    podarVentana();
    await setRun({ ventana });
  }
  async function enviar(item, tipo, fase, esp) {
    await dormir(azar(CFG.pausaEnvio) * 1000);
    await gate();
    frenos();
    if (frenoLimite() || ritmoTraba(tipo)) throw new Aplazar('limite');   // (27-10 v2j) apareció un límite mientras se preparaba (0.6.1 G1: de CUALQUIER tipo)
    let b = await esperar(botonEnviar, T.timeout_selector_s || 15, '«Iniciar generación» habilitado');
    const puntos = await leerCosto(b);
    if (puntos !== 0) throw new Stop(dispararCuenta({ motivo: 'esta generación cuesta ' + puntos + ' puntos', texto: puntos + ' puntos' }, item.id).motivo);
    // RE-CHEQUEO (hallazgo 5): todo lo del ítem, justo antes del clic; si algo cambió (p. ej. en una pausa), se prepara de nuevo
    const dif = esp ? await verificar(esp) : [];
    if (dif.length) throw new Repreparar(dif.join(', '));
    b = await esperar(botonEnviar, 5, '«Iniciar generación» habilitado');
    const pdK = perdidoK(tipo);
    const pd = ((await prog(item.id)) || {})[pdK] || null;   // (0.6.1 G1) el envío perdido guardado (se lee ACÁ: abajo, sin esperas)
    // desde acá hasta el clic, SIN esperas: el último vistazo, la foto de la grilla y la marca «el clic sale»
    await gate();
    frenos();
    if (frenoLimite()) throw new Aplazar('limite');   // (0.6.1 G1) un límite de cualquier tipo
    const d2 = esp ? difRapida(esp) : [];
    if (d2.length) throw new Repreparar(d2.join(', '));
    const ts = tiles();
    const m = memDe(item.id, tipo);
    // (0.6.1 F1a) este ítem volvió a la cola por «no salió nada» (PorLimite): ANTES de reenviarlo se mira de nuevo la grilla con la
    // foto del envío perdido. Si apareció algo (tarjetas tardías: Flow lento) pudieron ser SUYAS → vuelve a ser un dudoso (si sus
    // tarjetas están en curso, observar() las toma como «llegaron tarde»); un 2.º envío del mismo prompt generaría dos veces
    // (0.6.1 G1) también tras un F5 o Frenar + `cola --estado` (corrida nueva): el envío perdido sale del storage (prog[id].perdido_*)
    const kPerdido = item.id + ':' + tipoK(tipo);
    const prompt = promptDe(item, tipo);
    const guardado = pd && pd.g && pd.prompt === prompt ? pd : null;   // otro prompt (lo cambiaron) = otro envío: no cuenta
    const ram = PERDIDOS.get(kPerdido);
    const perdido = ram && ram.prompt === prompt ? ram : null;
    if (ram && !perdido) PERDIDOS.delete(kPerdido);
    let tarde = null;
    if (perdido) {   // misma página: por IDENTIDAD de nodo (la foto de la grilla del envío perdido)
      const ajenas = anclasAjenas(item.id, tipo);
      const n = ts.filter((t) => !perdido.snap.has(t.root) && !(t.key && perdido.g.snapKeys.includes(t.key))
        && !ajenas.some((A) => ligado(A, t.root)) && !rechazadas.some((R) => ligado(R, t.root))).length;
      if (n) tarde = 'aparecieron ' + n + ' tarjeta(s) nueva(s) en Flow: pudieron ser del envío anterior (Flow lento)';
    } else if (guardado) {   // sin la foto (F5, Chrome reiniciado): por CLAVES y por CUENTA
      const r = tardiasSinFoto(item, tipo, guardado.g, ts);
      if (r.n) tarde = 'hay ' + r.n + ' tarjeta(s) que no estaban al enviarlo (' + r.fin + ' terminada(s), ' + r.curso + ' en curso) y no son de otro envío: pudieron ser suyas (Flow lento; la pestaña se recargó desde entonces, así que miro por claves)';
      else if (r.ciega) tarde = 'no veo ninguna de las ' + guardado.g.snapKeys.length + ' tarjetas que había al enviarlo (la grilla cambió desde entonces): no puedo saber si salió';
    }
    if (tarde) {
      const g0 = (perdido || guardado).g;
      const motivo = 'tras volver a la cola por «no salió nada»' + (guardado && guardado.t ? ' (' + String(guardado.t).slice(11, 16) + ')' : '') + ' ' + tarde;
      PERDIDOS.delete(kPerdido);
      if (perdido) { m.snap = perdido.snap; m.snapOk = true; } else { m.snap = new WeakSet(); m.snapOk = false; }   // sin foto: observar() las busca como «tras recargar»
      m.anclas = [];
      m.st = null;
      m.cand = '';
      m.demas = 0;
      await limpiar();
      await setProg(item.id, { limite: null, [pdK]: null });
      await dudoso(item, campoDe(tipo), g0, motivo, true);
      throw new Dudoso(item.id + ': ' + motivo);
    }
    m.anclas = [];
    m.snap = new WeakSet(ts.map((t) => t.root));
    m.snapOk = true;
    m.cursoFoto = ts.filter((t) => t.clase === 'curso').map((t) => t.root);   // para ver si Flow redibuja algo ajeno
    m.st = null;
    m.cand = '';
    m.demas = 0;
    m.dudas = 0;
    const g = {
      tipo, n: N, seq: ++SEQ, t0: Date.now(), p0: msPausa, llegada: false, completo: false, atrib: null, clic: null,
      snapKeys: ts.map((t) => t.key).filter(claveFirme), keys: [], ordenKeys: [], orden: null,
      viejaKey: (ts.find((t) => esFinal(t) && claveFirme(t.key)) || {}).key || null,
      pedidas: N,   // (27-10 v2i) las que se pidieron (g.n puede bajar si llegan menos): «✓ TERMINÓ BIEN · 3 de 3»
    };
    const campo = campoDe(tipo);
    const antes = await prog(item.id);
    const clicAntes = ultimoClic;
    await setProg(item.id, { fase, [campo]: g, ['t_' + fase]: hora(), ['puntos_' + tipo]: puntos, limite: null });
    let prueba = null;   // (27-10 v2j) con un límite en curso, este envío es el de PRUEBA
    try {
      await clicReal(b, '«Iniciar generación»', {
        // (0.6.1 G1) el envío perdido se olvida recién cuando el reenvío SALE (si el último vistazo lo aplaza, desmarcar lo repone)
        antes: async () => { g.clic = hora(); g.clicMs = Date.now(); PERDIDOS.delete(kPerdido); await setProg(item.id, { [campo]: g, ...(pd ? { [pdK]: null } : {}) }); },
        ultimo: () => {
          if (pausa) throw new Aplazar('pausa');
          if (frenoLimite()) throw new Aplazar('limite');   // (0.6.1 G1) un límite de cualquier tipo
          const d3 = esp ? difRapida(esp) : [];
          if (d3.length) throw new Repreparar(d3.join(', '));
          // 26-10 v2d (H17): el costo se relee en el ÚLTIMO vistazo (la lectura de arriba es de antes de verificar()); sin lectura no frena
          const cobra = costos().filter((x) => x !== 0);
          if (cobra.length) {
            const n = Math.max(...cobra);
            throw new Stop(dispararCuenta({ motivo: 'esta generación cuesta ' + n + ' puntos', texto: n + ' puntos' }, item.id).motivo);
          }
          ultimoClic = { id: item.id, tipo, g, m, t: g.clic, ms: g.clicMs };   // (27-10 v2i) pasó el último vistazo: el clic sale ahora
          ritmoDe(tipo).ultimo = Date.now();
          // (0.6.1 G1, revisión RB M1) UNA prueba para TODOS los límites abiertos (de cualquier tipo): hasta que TERMINE no sale nada más
          const abiertos = limites();
          if (abiertos.length) {
            prueba = { id: item.id, seq: g.seq, tipo: tipoK(tipo), ms: Date.now(), llego: 0, aviso: false };
            for (const L of abiertos) L.prueba = prueba;
            log('· ' + item.id + ': envío de PRUEBA con ' + abiertos.map((L) => 'el límite de ' + tipoTxt(L.tipo) + ' (intento ' + L.k + ')').join(' y ') + ': no mando ' + NADA_TXT + ' hasta que termine');
          }
        },
        desmarcar: async () => { g.clic = null; g.clicMs = null; ultimoClic = clicAntes; soltarPrueba(prueba); if (perdido) PERDIDOS.set(kPerdido, perdido); await setProg(item.id, { [campo]: g, ...(pd ? { [pdK]: pd } : {}) }); },
      });
    } catch (e) {
      if (!g.clic) { await setProg(item.id, { fase: antes.fase || null, [campo]: antes[campo] || null }); throw e; }
      // (hallazgo 1) el clic pudo haber salido: NUNCA se deshace ni se reenvía solo
      enEnvio = false;
      soltarPrueba(prueba);
      await dudoso(item, campo, g, 'el clic de envío pudo haber salido (' + String((e && e.message) || e) + ')', !(e instanceof Stop));
      throw e instanceof Stop ? e : new Dudoso(item.id + ': el clic de envío pudo haber salido');
    }
    enEnvio = false;   // ya salió: desde acá una pausa no frena nada (hay que ver llegar sus tarjetas)
    try {
      await llegada(item, g, m);
    } catch (e) {
      if (e instanceof PorLimite) {   // (27-10 v2j) no salió nada: vuelve a la cola
        // (0.6.1 F1a) para mirar de nuevo antes del reenvío · (G1) también en el storage: sobrevive al F5 y a una corrida nueva
        PERDIDOS.set(kPerdido, { g, snap: m.snap, prompt });
        await reencolarLimite(item, campo, g, e.message, [], { [pdK]: { g, prompt, t: hora() } });
        throw e;
      }
      soltarPrueba(prueba);
      if (!g.llegada && !e.ambiguo) await dudoso(item, campo, g, String((e && e.message) || e), e instanceof Dudoso);
      throw e;
    }
    await setProg(item.id, { [campo]: g });
    await sumarVentana(item, g);
    // (27-10 v2j) llegaron sus tarjetas: si son de ERROR de límite las reencola observar(); si no, el límite (si había) terminó o sigue
    // (0.6.1 G1, revisión RB M1) la PRUEBA ya no se da por buena al LLEGAR (los marcadores): se juzga al TERMINAR, en observar()
    // (finPruebaLimite); hasta entonces no sale nada (el 13:46 real, las tarjetas terminaron en ERROR de límite)
    const deLimite = m.anclas.some((A) => conocida(norm(txt(A)), SEN_LIMITE_PAGINA()));
    if (prueba) prueba.llego = Date.now();
    if (!deLimite && !LIM[tipoK(tipo)]) ritmoOk(tipo);
    return g;
  }
  // las tarjetas que aparecen tras apretar y no estaban en la foto ni son de otro envío = las de ESTE envío
  // ¿cuáles son las tarjetas de ESTE envío? (sin esperar: lo usa llegada() y, para un DUDOSO, observar())
  // Un envío nace como marcador («NN %», «en cola»): una tarjeta YA terminada que aparece es de otro envío que Flow
  // volvió a dibujar, nunca de éste. Hallazgo 4: si desde la foto se fue alguna tarjeta EN CURSO (Flow la redibujó)
  // y no apareció una terminada en su lugar, entre las «nuevas» hay una ajena → por identidad NO se atribuye.
  function evaluarLlegada(item, g, m, ts, st) {
    if (!st.keys) st.keys = new Set(g.snapKeys);
    const ajenas = anclasAjenas(item.id, g.tipo);
    const nuevos = ts.filter((t) => !esFinal(t) && !m.snap.has(t.root) && !(t.key && st.keys.has(t.key)) && !ajenas.some((A) => ligado(A, t.root)));
    const firma = nuevos.map((t) => idElem(t.root)).join(',');
    st.estable = firma && firma === st.prev ? st.estable + 1 : 0;
    st.prev = firma;
    if (nuevos.length && !st.tPrimero) st.tPrimero = Date.now();
    const seFueron = (m.cursoFoto || []).filter((R) => !R.isConnected).length;
    const nuevosFin = ts.filter((t) => esFinal(t) && !m.snap.has(t.root) && !(t.key && st.keys.has(t.key))).length;
    const redibujadas = Math.max(0, seFueron - nuevosFin);
    const vc = V.vueltas_confirmar || 3;
    // (0.6.1 F1a) tarjetas YA TERMINADAS que aparecieron desde la foto y no son de otro envío ni la redibujada de una en curso:
    // pueden ser de ÉSTE (salió y terminó entre dos vueltas: pestaña en segundo plano). `nuevos` no las cuenta; llegada() las usa
    // para no dar por «no salió nada» (= reenviar) un envío que dejó tarjetas en la grilla (el mismo criterio de vistazoDe)
    const finSueltos = Math.max(0, ts.filter((t) => esFinal(t) && !m.snap.has(t.root) && !(t.key && st.keys.has(t.key)) && !ajenas.some((A) => ligado(A, t.root))).length - seFueron);
    const r = { nuevos, redibujadas, finSueltos };
    // (lente nombres) otro envío llegó PARCIAL (le falta un marcador que puede aparecer ahora): si las nuevas de ÉSTE fueron creciendo
    // hasta las que pidió (2 → 3), la de más puede ser de aquél → no se toma por identidad (prompt o ambiguo: nunca adivina)
    if (nuevos.length && st.primero == null) st.primero = nuevos.length;
    const reserva = st.primero < g.n && gruposActivos().some((a) => a.item.id !== item.id && a.g.atrib === 'identidad-parcial' && !a.g.completo && (a.g.nAnclas || 0) < a.g.n);
    if (!redibujadas && !reserva && nuevos.length === g.n && st.estable >= 1) return { ...r, lista: nuevos, como: 'identidad' };
    if (nuevos.length >= g.n && (nuevos.length > g.n || redibujadas || reserva) && st.estable >= vc) {
      const pp = nuevos.filter((t) => dueñoPorPrompt(t.root, [{ id: item.id, prompt: promptDe(item, g.tipo) }, ...otrosPrompts(item.id)]) === item.id);
      if (pp.length === g.n) return { ...r, lista: pp, como: 'prompt' };
      if (reserva && !redibujadas) return { ...r, ambiguo: 'Mientras llegaban las de ' + item.id + ', a otro envío que llegó parcial le faltaba un marcador: no sé cuáles son suyas' };
      return { ...r, ambiguo: redibujadas ? 'Mientras llegaban las de ' + item.id + ', Flow volvió a dibujar ' + redibujadas + ' tarjeta(s) en curso de otro envío: no sé cuáles son suyas'
        : 'Tras enviar ' + item.id + ' aparecieron ' + nuevos.length + ' tarjetas nuevas y pedí ' + g.n };
    }
    const parcial = st.tPrimero && Date.now() - st.tPrimero > (V.llegada_parcial_s || 15) * 1000;
    if (!redibujadas && nuevos.length && nuevos.length < g.n && st.estable >= vc && parcial) return { ...r, lista: nuevos, como: 'identidad-parcial' };
    return r;
  }
  function asignarLlegada(g, m, ts, lista, como) {
    m.anclas = lista.map((t) => t.root);
    g.llegada = true;
    g.t_llegada = hora();   // (27-10 v2i) cuándo aparecieron sus tarjetas (el rastro de un freno lo cuenta)
    g.atrib = como;
    g.nAnclas = lista.length;
    const vieja = ts.find((t) => t.key && t.key === g.viejaKey);
    if (vieja && lista.length) g.orden = lista[0].root.compareDocumentPosition(vieja.root) & Node.DOCUMENT_POSITION_FOLLOWING ? 'primero' : 'ultimo';
    return g;
  }
  // las tarjetas que aparecen tras apretar y no estaban en la foto ni son de otro envío = las de ESTE envío
  async function llegada(item, g, m) {
    const t0 = Date.now();
    const st = (m.st = { prev: '', estable: 0, tPrimero: 0 });
    for (;;) {
      await gate();
      const ts = tiles();
      const r = evaluarLlegada(item, g, m, ts, st);
      // un error en una tarjeta que está llegando es de este envío (rechazo), no un «error nuevo» de la página
      frenos(r.nuevos.map((t) => t.root), r.nuevos.map((t) => ({ t: textoTarjeta(t.root), crudo: textoSuelto(t.root) || txt(t.root) })));
      if (r.ambiguo) throw ambiguo([item.id], r.ambiguo);
      if (r.lista) {
        if (r.como === 'identidad-parcial') await log('⚠ ' + item.id + ': aparecieron ' + r.lista.length + ' marcadores de ' + g.n + ' (sigo con esos)');
        return asignarLlegada(g, m, ts, r.lista, r.como);
      }
      if (Date.now() - t0 > (X.espera_arranque_s || 45) * 1000) {
        // timeout de GENERACIÓN («no arrancó»): algo pudo salir y llegar tarde → dudoso + pausa, nunca se reenvía solo
        // (27-10 v2j) con un LÍMITE de Flow: se mira hasta V.limite_nada_s (60 s) desde el clic y, sin NINGUNA tarjeta nueva (el
        // mismo 👁 «no salió nada»), vuelve a la cola: se reenvía ese ítem (no hay duplicado posible: no apareció nada)
        // (v2k) el límite de SU tipo; o, si el de OTRO tipo está a la vista ahora, también es de éste (Flow no generó nada)
        // (0.6.1 F1a) «no salió nada» = ninguna tarjeta nueva, NI en curso NI ya terminada (r.finSueltos): una terminada que
        // apareció entre dos vueltas es algo que salió → dudoso (como la 0.4.0), nunca reenvío
        const sinNada = !r.nuevos.length && !r.finSueltos;
        let Lt = sinNada && LIM[tipoK(g.tipo)];
        if (sinNada && !Lt && limites().length) {
          const sv = señalAviso();
          // (0.6.1 F1a) el cartel que ya era del límite del OTRO tipo y estaba a la vista ANTES del clic de éste no prueba nada
          // de éste (un video lento con el cartel viejo de las imágenes no es «límite»); uno que Flow volvió a mostrar tras el clic, sí
          const Lo = LIM[otroK(tipoK(g.tipo))];
          const delOtro = !!(sv && sv.el && Lo && Lo.el === sv.el && Lo.visible < (g.clicMs || t0));
          if (sv && sv.limite && !delOtro) { notarLimite(sv, g.tipo); Lt = LIM[tipoK(g.tipo)]; }
        }
        if (!r.nuevos.length && Lt) {
          const nada = (V.limite_nada_s || 60) * 1000;
          const dt = Date.now() - (g.clicMs || t0);
          if (dt >= nada) {
            await log('👁 ' + item.id + ': no salió nada (ninguna tarjeta nueva en ' + Math.round(dt / 1000) + ' s desde el clic de las ' + String(g.clic || '').slice(11, 19) + ')');
            throw new PorLimite('Flow dijo «' + Lt.s + '» y no salió nada');
          }
        } else if (!r.nuevos.length) throw new Dudoso(r.finSueltos ? 'tras enviar ' + item.id + ' hay ' + r.finSueltos + ' tarjeta(s) ya terminada(s) que no confirmé como suyas (algo pudo salir y llegar tarde)'
          : 'la generación de ' + item.id + ' no arrancó en ' + (X.espera_arranque_s || 45) + ' s (algo pudo salir y llegar tarde)');
        if (r.nuevos.length && Date.now() - t0 > (X.espera_arranque_s || 45) * 2000) throw ambiguo([item.id], 'Las tarjetas de ' + item.id + ' no se quedan quietas');
      }
      await raw(V.llegada_estable_ms || 700);
    }
  }
  let ITEMS = [];
  let PROG = {};
  const otrosPrompts = (id) => ITEMS.filter((i) => i.id !== id && ((PROG[i.id] || {}).g_img || (PROG[i.id] || {}).g_vid))
    .flatMap((i) => [i.prompt_imagen, i.prompt_video].filter(Boolean).map((p) => ({ id: i.id, prompt: p })));

  // ------------------------------------------------------------------ OBSERVAR: qué tarjetas son de qué envío
  // grupos activos = envíos con llegada hecha y (sin terminar) o (terminados que todavía hay que bajar/elegir)
  const parado = (p) => ['error', 'dudoso'].includes((p || {}).estado);   // esperan la mano de Leandro
  function gruposActivos() {
    const out = [];
    for (const it of ITEMS) {
      const p = PROG[it.id] || {};
      if (CF.SALTEAR.includes(p.estado) || p.ambiguo) continue;
      for (const campo of ['g_img', 'g_vid']) {
        const g = p[campo];
        if (!g || g.fallo) continue;   // rechazado por Flow (un dudoso NO sale de acá por tiempo: 26-10 v2c)
        const necesita = campo === 'g_img' ? !p.elegida || (it.tipo === 'imagen' && !Object.keys(p.bajados || {}).length) : !p.vid_bajado;
        if (necesita) out.push({ item: it, p, g, campo, m: memDe(it.id, g.tipo) });
      }
    }
    return out;
  }
  const PENDIENTES_SONDA = [];   // tarjetas para «Reutilizar petición» (las lee la acción, fuera de la observación)
  async function observar() {
    const grupos = gruposActivos();
    if (!grupos.length) return grupos;
    const ts = tiles();
    const scr = scrollGrilla();
    const scrolleo = observar.scr !== undefined && observar.scr !== scr;
    observar.scr = scr;
    // DUDOSOS (el clic salió sin ver sus tarjetas): si llegan tarde y se pueden atribuir, son suyas; si no, a los
    // timeout_*_s desde el clic dejan de esperarse (quedan dudosos para Leandro; nunca se reenvían solos)
    for (const a of grupos) {
      if (a.g.llegada || !a.g.clic) continue;
      if (a.m.snapOk) {
        const r = evaluarLlegada(a.item, a.g, a.m, ts, a.m.st || (a.m.st = { prev: '', estable: 0, tPrimero: 0 }));
        if (r.ambiguo) throw ambiguo([a.item.id], r.ambiguo);
        if (r.lista) {
          asignarLlegada(a.g, a.m, ts, r.lista, r.como + '-tarde');
          await recuperado(a, 'sus tarjetas llegaron tarde y son suyas (' + a.g.atrib + ')');
          continue;
        }
      }
      // 26-10 v2c (coordinador): un dudoso BLOQUEA todo envío nuevo (v2d/H2: de imagen o de video) hasta que Leandro lo resuelve en el panel o sus tarjetas
      // llegan y se identifican sin ambigüedad. NUNCA se desbloquea por tiempo: al vencer timeout_*_s sólo AVISA
      if (!a.g.avisado && Date.now() - (a.g.clicMs || 0) > limiteDe(a.g.tipo)) {
        a.g.avisado = hora();
        await setProg(a.item.id, { [a.campo]: a.g });
        const min = Math.round((Date.now() - (a.g.clicMs || 0)) / 60000);
        const tipos = 'imágenes ni videos nuevos';   // un dudoso (de imagen o de video) frena los dos (H2)
        await log('⚠ ' + a.item.id + ': dudoso hace ' + min + ' min (no aparecieron sus tarjetas): no mando ' + tipos + ' hasta que lo resuelvas en el panel');
        avisar('dudoso', 'Cola Flow: ' + CF.etiqueta(a.item) + ' dudoso hace ' + min + ' min', 'Resolvelo en el panel: mirá Flow; si no salió nada, tocá la fila (1 toque = saltear, 2 = reenviar). Mientras, no mando ' + tipos + '.');
      }
    }
    const tardeSinFoto = (a) => !a.g.llegada && a.g.clic && !a.m.snapOk;   // dudoso tras recargar
    const dueño = new Map();
    for (const a of grupos) {
      a.ligadas = [];
      const keys = new Set(a.g.keys || []);
      const vivas = a.m.anclas.filter((x) => x.isConnected);
      a.perdio = a.m.anclas.length > vivas.length || (!a.m.anclas.length && a.g.llegada) || tardeSinFoto(a);
      if (a.m.anclas.length > vivas.length && !scrolleo && !a.g.completo) grillaInestable = true;
      a.m.anclas = vivas;
      for (const t of ts) {
        if (!((t.key && keys.has(t.key)) || vivas.some((A) => ligado(A, t.root)))) continue;
        if (dueño.has(t.root) && dueño.get(t.root) !== a) throw ambiguo([a.item.id, dueño.get(t.root).item.id], 'Una tarjeta parece de ' + a.item.id + ' y de ' + dueño.get(t.root).item.id);
        dueño.set(t.root, a);
        a.ligadas.push(t);
      }
    }
    // recuperar los que perdieron la identidad (Flow rehízo la celda o se recargó la pestaña)
    // libres = terminadas que no son de NADIE: ni de un envío activo, ni de uno ya resuelto (su clave o su ancla)
    const conocidas = new Set(ITEMS.flatMap((it) => ['g_img', 'g_vid'].flatMap((c) => ((PROG[it.id] || {})[c] || {}).keys || [])));
    const anclada = (t) => [...MEM.values()].some((m) => m.anclas.some((A) => A.isConnected && ligado(A, t.root)));
    const libres = ts.filter((t) => esFinal(t) && !dueño.has(t.root) && !(t.key && conocidas.has(t.key)) && !anclada(t));
    for (const tipo of ['imagen', 'video']) {
      const faltan = grupos.filter((a) => a.g.tipo === tipo && (a.g.llegada || tardeSinFoto(a)) && !a.g.completo && a.perdio && a.ligadas.filter(esFinal).length < a.g.n);
      if (!faltan.length) continue;
      const nuevaPara = (t, a) => t.clase === tipo && !(t.key && a.g.snapKeys.includes(t.key)) && !a.m.snap.has(t.root);
      if (faltan.length === 1) {
        const a = faltan[0];
        const need = a.g.n - a.ligadas.filter(esFinal).length;
        const cand = libres.filter((t) => nuevaPara(t, a));
        const firma = cand.map((t) => t.key || idElem(t.root)).sort().join(',');
        const quieto = firma === a.m.cand;
        a.m.cand = firma;
        if (cand.length === need && quieto) {
          for (const t of cand) { a.m.anclas.push(t.root); a.ligadas.push(t); dueño.set(t.root, a); }
          a.g.atrib = (a.g.atrib || '') + '+unica';
          if (!a.g.llegada) { a.g.llegada = true; await recuperado(a, 'sus tarjetas aparecieron (única sin resolver de su tipo)'); }
          await log('· ' + a.item.id + ': tarjetas re-encontradas (única sin resolver de su tipo)');
        } else if (cand.length > need) {
          a.m.demas = quieto ? a.m.demas + 1 : 0;
          if (a.m.demas >= (V.vueltas_confirmar || 3)) throw ambiguo([a.item.id], 'Hay más tarjetas nuevas de las ' + need + ' que faltan de ' + a.item.id + ' (¿generaste algo a mano?)');
        }
      } else {
        const ps = faltan.map((a) => ({ id: a.item.id, prompt: promptDe(a.item, tipo) }));
        const cand = libres.filter((t) => faltan.some((a) => nuevaPara(t, a)));
        let sinDueño = 0;
        for (const t of cand) {
          const id = dueñoPorPrompt(t.root, ps);
          const a = id && faltan.find((x) => x.item.id === id);
          if (a && a.ligadas.filter(esFinal).length < a.g.n) {
            a.m.anclas.push(t.root); a.ligadas.push(t); dueño.set(t.root, a); a.g.atrib = (a.g.atrib || '') + '+prompt';
            if (!a.g.llegada) { a.g.llegada = true; await recuperado(a, 'una tarjeta suya apareció (por su prompt)'); }
          }
          else { sinDueño++; if (V.sonda_reutilizar !== false && t.clase && !PENDIENTES_SONDA.some((x) => x.root === t.root)) PENDIENTES_SONDA.push({ root: t.root, t, ids: faltan.map((x) => x.item.id), tipo }); }
        }
        if (sinDueño) {
          for (const a of faltan) a.m.dudas++;
          const peor = Math.max(...faltan.map((a) => a.m.dudas));
          if (peor >= (V.vueltas_confirmar || 3) * 4 || (V.sonda_reutilizar === false && peor >= (V.vueltas_confirmar || 3))) {
            throw ambiguo(faltan.map((a) => a.item.id), 'No sé de cuál envío son ' + sinDueño + ' tarjetas nuevas (' + faltan.map((a) => a.item.id).join(', ') + ')');
          }
        }
      }
    }
    // terminados: todas sus tarjetas con medio y ninguna en curso
    for (const a of grupos) {
      const fin = a.ligadas.filter(esFinal);
      const curso = a.ligadas.filter((t) => t.clase === 'curso');
      for (const t of fin) if (claveFirme(t.key) && !a.g.keys.includes(t.key)) a.g.keys.push(t.key);
      a.fin = fin;
      if (!a.g.llegada) continue;
      const errs = a.ligadas.filter((t) => t.clase === 'error');
      if (errs.length) {   // CUENTA escrita en una tarjeta nuestra («límite alcanzado» en la celda) → freno total
        const sc = señalCuenta(errs.map((t) => ({ t: textoTarjeta(t.root), crudo: textoSuelto(t.root) || txt(t.root) })));
        if (sc) throw new Stop(dispararCuenta(sc, a.item.id).motivo);
      }
      // RECHAZO: Flow dijo que no (políticas, «no se pudo generar»…) y ya no queda nada en curso
      if (!a.g.completo && errs.length && !curso.length && fin.length + errs.length >= Math.min(a.g.n, a.g.nAnclas || a.g.n)) {
        const texto = textoSuelto(errs[0].root) || txt(errs[0].root).slice(0, 200) || 'error';
        // (27-10 v2j, 13:46 real) «Error · Has alcanzado tu límite de uso… · No se te ha cobrado»: NO es un rechazo de políticas
        // (no cuenta para 3 de 5), ni un freno: vuelve a la cola y se reenvía tras la espera; sus tarjetas de error quedan
        if (!fin.length && errs.some((x) => conocida(norm(textoSuelto(x.root) || txt(x.root)), SEN_LIMITE_PAGINA().concat(SEN_LIMITE())))) {
          const tl = (errs.map((x) => textoSuelto(x.root) || txt(x.root)).find((t) => conocida(norm(t), SEN_LIMITE_PAGINA().concat(SEN_LIMITE()))) || texto).slice(0, 240);
          a.g.completo = true;
          a.g.fallo = 'límite';
          await reencolarLimite(a.item, a.campo, a.g, 'sus ' + errs.length + ' tarjetas dicen «' + tl + '»', (a.m.anclas || []).concat(errs.map((x) => x.root)));
          continue;
        }
        if (!fin.length) { await rechazar(a, texto); continue; }
        a.g.n = fin.length;   // salieron algunas: se usan esas; la que falló queda anotada
        a.g.parcial = texto;
        await setProg(a.item.id, { error: errs.length + ' de ' + (fin.length + errs.length) + ' fallaron en Flow: «' + texto + '»' });
        await log('⚠ ' + a.item.id + ': ' + errs.length + ' de ' + (fin.length + errs.length) + ' fallaron («' + texto + '»): sigo con ' + fin.length);
      }
      // una tarjeta nuestra que no muestra NADA conocido (ni medio, ni «NN %», ni un error de la lista) con texto:
      // ¿un aviso nuevo de Flow? → pausa suave con el texto TEXTUAL (no vuelve a saltar por el mismo texto)
      if (!a.g.completo) {
        for (const A of a.m.anclas) {
          if (!A.isConnected || ts.some((t) => ligado(A, t.root))) { a.m.raras.delete(A); continue; }
          const tx = textoSuelto(A);
          if (!tx) continue;
          let r0 = a.m.raras.get(A);
          if (!r0 || r0.texto !== tx) { r0 = { t0: Date.now(), texto: tx, avisado: false }; a.m.raras.set(A, r0); }
          if (r0.avisado || Date.now() - r0.t0 < (V.tarjeta_rara_s || 8) * 1000) continue;
          r0.avisado = true;
          const sc = señalCuenta([tx]);
          if (sc) throw new Stop(dispararCuenta(sc, a.item.id).motivo);
          // (0.6.1 F1a) sólo si NADA más de este envío se genera ni terminó (curso/fin): SEN_LIMITE trae subcadenas genéricas («cuota»,
          // «slow down»…) y una hermana en curso o terminada prueba que el envío salió → reenviarlo generaría dos veces; cae al texto raro
          if (!curso.length && !fin.length && conocida(norm(tx), SEN_LIMITE())) {   // (27-10 v2j) su tarjeta dice «límite»: vuelve a la cola (no es «texto raro»)
            a.g.completo = true;
            a.g.fallo = 'límite';
            await reencolarLimite(a.item, a.campo, a.g, 'su tarjeta dice «' + tx.slice(0, 200) + '»', a.m.anclas.slice());
            break;
          }
          await setProg(a.item.id, { error: 'su tarjeta dice «' + tx.slice(0, 150) + '»' });
          await log('⚠ ' + a.item.id + ': su tarjeta muestra un texto que no conozco: «' + tx.slice(0, 200) + '»');
          pausarSuave(CF.etiqueta(a.item) + ': su tarjeta dice «' + tx.slice(0, 120) + '» (no lo conozco): no mando nada nuevo; mirá Flow y tocá Seguir', 'error');
        }
      }
      // tiempo de GENERACIÓN vencido → pausa con aviso (nunca sigue con menos sin que Leandro mire). Tras su Seguir
      // (g.visto) y sin nada en curso, sigue con las que llegaron.
      if (!a.g.completo && a.g.visto && !curso.length && fin.length && fin.length < a.g.n && Date.now() - (a.g.reloj || a.g.t0) > 3000) {
        await log('⚠ ' + a.item.id + ': sigo con las ' + fin.length + ' de ' + a.g.n + ' que llegaron (tocaste Seguir tras el aviso)');
        a.g.n = fin.length;
      }
      if (!a.g.completo && fin.length >= a.g.n && !curso.length) {
        if (fin.length > a.g.n) throw ambiguo([a.item.id], a.item.id + ' tiene ' + fin.length + ' tarjetas y pedí ' + a.g.n);
        a.g.completo = true;
        a.g.ordenKeys = fin.map((t) => t.key);
        a.g.t_listo = hora();
        const tc = a.g.tipo === 'imagen' ? 't_img_listas' : 't_vid_listos';
        await setProg(a.item.id, { [a.campo]: a.g, [tc]: hora(), fase: a.g.tipo === 'imagen' ? 'img_lista' : 'vid_lista' });
        await resolverVentana(a.item, a.g, false);
        await log((a.g.tipo === 'imagen' ? 'Imágenes listas · ' : 'Videos listos · ') + a.item.id + ' (' + a.g.atrib + ')');
        // (0.6.1 G1, revisión RB M1) era el envío de PRUEBA de los límites abiertos: terminó → se juzga (una tarjeta suya en error de
        // límite, con otras bien, cuenta como aviso)
        const pr = pruebaDe(a.item.id, a.g.seq);
        if (pr) await finPruebaLimite(a.item, a.g.tipo, pr, !!(a.g.parcial && conocida(norm(a.g.parcial), SEN_LIMITE_PAGINA().concat(SEN_LIMITE()))));
      } else if (!a.g.completo) {
        await setProg(a.item.id, { [a.campo]: a.g });
      }
      const lim = limiteDe(a.g.tipo);
      if (!a.g.completo && !a.g.vencido && Date.now() - (a.g.reloj || a.g.t0) - (msPausa - (a.g.p0 || 0)) > lim) {
        a.g.vencido = hora();
        a.g.visto = false;
        await setProg(a.item.id, { [a.campo]: a.g });
        pausarSuave('Pasaron ' + Math.round(lim / 60000) + ' min y de ' + a.item.id + ' llegaron ' + fin.length + ' de ' + a.g.n + ': no mando nada nuevo. Mirá Flow; Seguir sigue esperando' + (fin.length ? ' (o sigue con las que llegaron, si no queda nada en curso)' : ''), 'mano');
      }
    }
    return grupos;
  }
  const limiteDe = (tipo) => (tipo === 'imagen' ? T.timeout_imagen_s || 300 : T.timeout_video_s || 900) * 1000;
  async function recuperado(a, como) {   // un dudoso cuyas tarjetas aparecieron: vuelve a ser un envío normal
    a.g.dudoso = null;
    a.g.reloj = Date.now();   // su tiempo de generación corre desde que aparecieron (si no, llega «vencido» y pausa)
    a.g.p0 = msPausa;
    await setProg(a.item.id, { [a.campo]: a.g, estado: 'en curso', error: null });
    await sumarVentana(a.item, a.g);
    await log('· ' + a.item.id + ': ' + como + ': sigue');
    await logGenerando(a.item, a.g, como);
  }
  async function rechazar(a, texto) {   // Flow rechazó el envío entero: el clip queda en error y NO se reenvía solo
    soltarPrueba(pruebaDe(a.item.id, a.g.seq));   // (0.6.1 G1, RB M1) si era la prueba de un límite, no dice nada: el próximo envío prueba
    a.g.completo = true;
    a.g.fallo = texto;
    a.g.t_listo = hora();
    // (H6) sus tarjetas de error siguen siendo NUESTRAS: si Leandro lo reintenta desde el panel, enviar() suelta las anclas
    // y esas tarjetas viejas saltarían como «error nuevo» de la página (pausa falsa)
    for (let i = rechazadas.length - 1; i >= 0; i--) if (!rechazadas[i].isConnected) rechazadas.splice(i, 1);
    const eran = (a.m.anclas || []).concat((a.ligadas || []).filter((t) => t.clase === 'error').map((t) => t.root));
    for (const R of eran) if (R.isConnected && !rechazadas.includes(R)) rechazadas.push(R);
    await setProg(a.item.id, { [a.campo]: a.g, estado: 'error', rechazo: true, error: 'Flow lo rechazó: «' + texto + '»', fase: a.g.tipo === 'imagen' ? 'img_rechazada' : 'vid_rechazado' });
    await log('✗ RECHAZO de Flow · ' + a.item.id + ': «' + texto + '» (no lo reenvío)');
    await log(CF.finTexto(a.item.id, await prog(a.item.id)));   // (27-10 v2i) «⚠ TERMINÓ CON FALLAS · <id>: 0 de 3 …»
    await resolverVentana(a.item, a.g, true);
    const [k, n] = rechazosCfg();
    const malos = resueltos().filter((x) => x.rechazo).length;
    if ((V.fallo_item || 'sigue') === 'frena') pausarSuave(CF.etiqueta(a.item) + ': Flow lo rechazó («' + texto + '»). Frené lo nuevo (fallo_item = frena): mirá y seguí desde el panel', 'rechazo', true);
    else if (malos >= k) pausarSuave(malos + ' rechazos de Flow en los últimos ' + n + ' envíos (el último: ' + CF.etiqueta(a.item) + ' «' + texto + '»): frené lo nuevo; seguí vos desde el panel', 'rechazo', true);
    else avisar('rechazo', 'Cola Flow: Flow rechazó ' + CF.etiqueta(a.item), '«' + texto + '» — sigo con el resto (no lo reenvío)');
  }
  function textoSuelto(root) {   // el texto de una tarjeta sin sus botones ni íconos
    const out = [];
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      const el = n.parentElement;
      if (!el || el.closest('button,[role=button],[aria-hidden=true],i,mat-icon,[class*=icon],[class*=symbol]')) continue;
      out.push(n.nodeValue);
    }
    return out.join(' ').replace(/\s+/g, ' ').trim().slice(0, 300);
  }
  async function reanudarRelojes(todos) {   // tras Seguir: lo que vuela tiene una ventana de tiempo nueva
    for (const it of ITEMS) {
      const p = PROG[it.id] || {};
      for (const campo of ['g_img', 'g_vid']) {
        const g = p[campo];
        if (!g || !g.llegada || g.completo || (!todos && !g.vencido)) continue;
        g.reloj = Date.now();
        g.p0 = msPausa;
        if (g.vencido) { g.visto = true; g.vencido = null; }
        await setProg(it.id, { [campo]: g });
      }
    }
  }

  // ------------------------------------------------------------------ ELEGIR (no frena a los demás)
  let avisoEleccion = { t: 0, ids: '' };
  async function revisarElecciones(grupos) {
    const esperan = grupos.filter((a) => a.campo === 'g_img' && a.g.completo && !a.g.fallo && !a.p.elegida && !parado(PROG[a.item.id] || a.p));
    const marcas = [];
    for (const a of esperan) {
      const ts = (a.g.ordenKeys || []).map((k) => (a.fin || []).find((t) => t.key === k)).filter(Boolean);
      let elegida = ts.find(esFavorito);
      let como = elegida ? '❤' : null;
      const n = ELECCION.get(a.item.id);
      if (!elegida && n && ts[n - 1]) { elegida = ts[n - 1]; como = 'panel'; }
      if (!elegida) {
        ts.forEach((t, i) => marcas.push({ el: t.el, texto: CF.etiqueta(a.item) + '·' + (i + 1) }));
        continue;
      }
      ELECCION.delete(a.item.id);
      const quien = como === 'panel' ? ELECCION_DE.get(a.item.id) : null;   // (27-10 v2j) «Leandro, por chat» (puente elegir --de-leandro)
      ELECCION_DE.delete(a.item.id);
      if (como === 'panel' && !esFavorito(elegida)) {   // deja el ❤ en Flow: así la lista de recursos la distingue
        const b = elegida.tile.querySelector(SEL.sel.favorito.no);
        if (b) { pulsar(b); await raw(1200); }
      }
      // (0.6.1 F3, R1) `--de-leandro` lo DECLARA Claude y nadie lo verifica: la procedencia queda en prog.elegida.como (y de ahí en la
      // foto, el manifiesto y el resumen), distinta de 'panel' (el número que tocó Leandro en el panel)
      const ref = { key: elegida.key, srcH: elegida.srcH || '', titulo: tituloTarjeta(elegida.tile), como: quien ? 'chat (lo declaró Claude: --de-leandro)' : como };
      a.p.elegida = ref;
      await setProg(a.item.id, { elegida: ref, fase: 'elegida', estado: 'en curso', t_elegida: hora() });
      await log('Elegida (' + (quien || como) + ') · ' + a.item.id + (quien ? ' · ' + n + ' · declarada por Claude (--de-leandro), sin verificar' : ''));
    }
    pintarInsignias(marcas);
    const quedan = esperan.filter((a) => !a.p.elegida);
    const ops = quedan.map((a) => ({ id: a.item.id, etiqueta: CF.etiqueta(a.item), n: (a.g.ordenKeys || []).length }));
    const firma = ops.map((o) => o.id + o.n).join(',');
    if (firma !== revisarElecciones.firma) {
      revisarElecciones.firma = firma;
      await S.set({ opciones: ops.length ? { items: ops } : null });
      for (const a of quedan) if ((PROG[a.item.id] || {}).estado !== 'espera') await setProg(a.item.id, { estado: 'espera' });
    }
    const ids = quedan.map((a) => CF.etiqueta(a.item)).join(', ');
    if (ids && ids !== avisoEleccion.ids && Date.now() - avisoEleccion.t > (V.eleccion_aviso_s || 60) * 1000) {
      avisoEleccion = { t: Date.now(), ids };
      avisar('eleccion', 'Cola Flow: elegí imagen', 'Esperan tu elección: ' + ids + ' (❤ en Flow o número en el panel)');
    }
    return quedan;
  }

  // ------------------------------------------------------------------ BAJAR con el id — v1
  // 26-10 (verificador H1): el SW reparte los nombres por FIFO (la 1.ª entrada sin descarga). Si quedó un nombre CONSERVADO
  // de otro ítem sin dlId (su descarga todavía no arrancó, o nunca arranca), la descarga de ESTE se lo llevaría: archivos
  // cruzados. Nunca hay dos pendientes a la vez: uno joven se espera a que Chrome lo tome (tope 60 s), uno de > 60 s se olvida.
  // (lente nombres) antes se olvidaba a los 20 s: Chrome lo tomaba después (28 s) y se llevaba el nombre de la descarga siguiente.
  async function despejarPendientes(nombre) {
    const t0 = Date.now();
    for (;;) {
      await gate();
      const otros = (((await S.get(['nombres'])).nombres) || []).filter((n) => n.name !== nombre && n.dlId == null);
      if (!otros.length) return;
      const viejo = Date.now() - t0 > 60e3;
      let quedan = false;
      for (const n of otros) {
        if (viejo || Date.now() - n.t > 60e3) { await bg({ type: 'olvidar', name: n.name }); await raw(3000); }   // (unos segundos de aire tras olvidar: si Chrome lo toma justo ahora, que no sea con el nombre siguiente)
        else quedan = true;
      }
      await raw(quedan ? 500 : 100);   // (si se olvidó alguno, se vuelve a mirar)
    }
  }
  async function bajar(o, nombre, esImagen, anotar) {
    await despejarPendientes(nombre);
    const r0 = await bg({ type: 'nombre', name: nombre, tipo: esImagen ? 'imagen' : 'video' });
    if (!r0.ok) throw new Error('No pude preparar el nombre: ' + r0.error);
    const estado = async () => ((await leer('bajadas')) || {})[nombre];
    // 26-10 (revisor H1): con la calidad ya pulsada la descarga está PEDIDA y Chrome la baja aunque frenemos (cuenta,
    // Frenar, otra página). Si el freno (Corte) llega ahí, el nombre se CONSERVA en el SW (bajarUna adopta el archivo al
    // seguir); olvidarlo dejaba el archivo sin nombre de la cola y la misma tarjeta se bajaba otra vez.
    let pedida = false;   // pedida y todavía sin anotar
    let guardar = false;
    try {
      const mb = await botonMenu(o);
      if (!mb) throw new Error('La tarjeta no tiene «Más opciones»');
      pulsar(mb);
      const d = await esperar(() => itemMenu(X.descargar_regex || '^(\\S+ )?descargar\\b'), T.timeout_selector_s || 15, '«Descargar»');
      pulsar(d);
      const rq = rx(esImagen ? X.descarga_calidad_imagen_regex || 'original' : X.descarga_calidad_video_regex || '720p');
      const q = await esperar(async () => {
        if (await estado()) return 'directa';
        return qsa(X.menu_items_css || '[role=menuitem]').find((e) => vis(e) && rq.test(norm(txt(e))) && !/punto/.test(norm(txt(e))));
      }, T.timeout_selector_s || 15, 'la calidad de descarga');
      if (q !== 'directa') pulsar(q);
      pedida = true;
      const fin = await esperar(async () => { const b = await estado(); return b && b.estado === 'listo' ? b : null; },
        X.timeout_descarga_s || 120, 'la descarga (¿Chrome pregunta dónde guardar?)', 500);
      if (!fin.ok) throw new Error('La descarga de ' + corto(nombre) + ' falló: ' + fin.error);
      if (anotar) await anotar(fin.archivo);   // anotado ANTES de olvidar el nombre (una recarga en el medio no la duplica)
      pedida = false;
      await log('Bajado ' + corto(fin.archivo));
      await dormir(azar(T.pausa_entre_descargas_s) * 1000);
      return fin.archivo;
    } catch (e) {
      if (pedida && e instanceof Corte) guardar = true;
      else if (pedida) {   // (lente nombres) se rindió por tiempo con la descarga YA tomada por Chrome (dlId): el archivo llega solo → el nombre se CONSERVA (bajarUna lo adopta al reintentar)
        const n = ((await blando(S.get(['nombres']), {})).nombres || []).find((x) => x.name === nombre);
        if (n && n.dlId != null) guardar = true;
      }
      throw e;
    } finally {
      if (qsa(X.menu_items_css || '[role=menuitem]').some(vis)) escape();   // (con el freno de cuenta, escape() no hace nada)
      if (!guardar) await bg({ type: 'olvidar', name: nombre });
    }
  }
  // 26-10 v2c: una RECARGA (o la pestaña muerta) en plena bajada dejaba el archivo en disco sin anotar y la instancia
  // nueva bajaba la MISMA tarjeta otra vez como __v<k+1> (duplicado). Antes de pulsar se anota qué nombre lleva cada
  // tarjeta (prog.bajando) y el archivo se anota (anotar) ANTES de olvidar el nombre en el SW; al volver, si el SW la
  // tiene bajada (o bajando), se adopta ese archivo.
  async function bajarUna(item, k0, o, ext, esImagen, anotar) {
    const pend = k0 !== 'x' && ((await prog(item.id)).bajando || {})[k0];
    if (pend) {
      // lo que el SW sabe de ese nombre: bajada en curso / lista, o entrada PENDIENTE (Chrome todavía no empezó: pasa con un
      // freno justo tras pulsar la calidad, 26-10 H1) · nada = 'no' · un pendiente de > 60 s no arrancó: se olvida y se baja de nuevo
      const b = await esperar(async () => {
        const v = await S.get(['bajadas', 'nombres']);
        const x = (v.bajadas || {})[pend];
        if (x) return x.estado === 'listo' ? x : null;
        const n = (v.nombres || []).find((e) => e.name === pend);
        if (!n) return 'no';
        if (n.dlId == null && Date.now() - n.t > 60e3) { await bg({ type: 'olvidar', name: pend }); return 'no'; }
        return null;
      }, X.timeout_descarga_s || 120, 'la descarga de ' + corto(pend) + ' (empezada antes de recargar)', 500);
      if (b !== 'no' && b.ok) {
        await anotar(b.archivo);
        await bg({ type: 'olvidar', name: pend });
        await log('Bajado ' + corto(b.archivo) + ' (empezado antes de recargar)');
        return b.archivo;
      }
    }
    const nombre = `${item.ruta}__v${await siguienteK(item)}${ext}`;
    if (k0 !== 'x') await setProg(item.id, { bajando: { ...((await prog(item.id)).bajando || {}), [k0]: nombre } });
    return bajar(o, nombre, esImagen, anotar);
  }
  async function siguienteK(item) {
    const p = await prog(item.id);
    const r = await bg({ type: 'mayorK', id: item.ruta });
    const ya = Object.values(p.bajados || {}).map((a) => /__v(\d+)/.exec(a)).filter(Boolean).map((m) => +m[1]);
    return Math.max(p.k0 || 0, (r.ok && r.k) || 0, ...ya) + 1;
  }

  // ------------------------------------------------------------------ manifiestos
  const horasDe = (p) => ({
    inicio: p.t_inicio || null, envio_imagen: p.t_img_enviada || null, imagenes_listas: p.t_img_listas || null,
    elegida: p.t_elegida || null, envio_video: p.t_vid_enviada || null, videos_listos: p.t_vid_listos || null,
    bajadas: p.t_bajadas || [], bajado: p.t_bajado || null, fin: p.t_fin || null,
  });
  const modelosDe = (it) => ({ imagen: it.modelo_imagen || CFG.modeloImagen || X.modelo_imagen, video: CF.MODELO_VIDEO });   // (0.6.0 v2l) video FIJO
  async function manifiestoItem(item, d) {   // cola de tanda: el mismo contrato de la v1 (registrar_bajadas.py)
    if (alarma) return;   // (lente cuenta) ídem manifiestosCorrida
    const p = await prog(item.id);
    const m = {
      id: item.id, tipo: item.tipo, pieza: item.pieza, carpeta: item.carpeta, tanda: COLA.tanda, destino: item.destino,
      variantes: (d.variantes || []).filter(Boolean).map((a) => 'Downloads/' + a),
      favorito_leandro: d.favorito_leandro || null,
      // (0.6.1 v2q) sin bajar: N videos quedaron en Flow (los baja Leandro) + las huellas de sus tarjetas, para reconocerlos
      en_flow: d.en_flow || p.en_flow || null,
      // (0.6.1 G2) con qué prompts salió: `cola --estado` repone un «listo en Flow» sólo si la cola pide lo mismo
      prompt_imagen: item.prompt_imagen || null, prompt_video: item.prompt_video || null,
      imagen_elegida: p.elegida ? { titulo: p.elegida.titulo || null, como: p.elegida.como } : null,
      horas: { ...horasDe(p), fin: hora() },
      puntos: { imagen: p.puntos_imagen ?? null, video: p.puntos_video ?? null },
      modelos: modelosDe(item), a_la_vez: CFG.aLaVez, atribucion: { imagen: (p.g_img || {}).atrib || null, video: (p.g_vid || {}).atrib || null },
      extension: VERSION,
    };
    const r = await bg({ type: 'json', path: `${COLA.tanda}/_flow/extension/${item.id}.json`, data: m });
    if (!r.ok) await log('⚠ el manifiesto de ' + item.id + ' no bajó: ' + r.error);
  }
  let ultimoManifiesto = 0;
  async function manifiestosCorrida(forzar) {   // lista pegada: UNO por carpeta, con el prompt COMPLETO de cada archivo
    if (!COLA || alarma || (!forzar && Date.now() - ultimoManifiesto < 60e3)) return;   // (lente cuenta) con el freno de cuenta puesto, ni una descarga: el manifiesto baja cuando Leandro sigue
    ultimoManifiesto = Date.now();
    const P = (await leer('prog')) || {};
    const resumen = (await leer('resumen')) || null;
    if (COLA.origen !== 'pegado') {
      if (!forzar) return;
      const r = await bg({ type: 'json', path: `${COLA.tanda}/_flow/extension/_corrida-${CF.selloCompacto(COLA.corrida)}.json`, data: { corrida: COLA.corrida, tanda: COLA.tanda, pieza: CFG.filtroPieza || null, extension: VERSION, a_la_vez: CFG.aLaVez, resumen, items: ITEMS.map((it) => ({ id: it.id, tipo: it.tipo, estado: (P[it.id] || {}).estado || 'pendiente', horas: horasDe(P[it.id] || {}), variantes: Object.values((P[it.id] || {}).bajados || {}).map((a) => 'Downloads/' + a) })) } });
      if (!r.ok) await log('⚠ el resumen de la corrida no bajó: ' + r.error);
      return;
    }
    const bases = [...new Set(ITEMS.map((i) => i.base))];
    for (const base of bases) {
      const its = ITEMS.filter((i) => i.base === base);
      const archivos = [];
      const items = its.map((it) => {
        const p = P[it.id] || {};
        const vs = Object.values(p.bajados || {}).map((a) => 'Downloads/' + a);
        for (const a of vs) archivos.push({ archivo: a, id: it.id, tipo: it.tipo, prompt_imagen: it.prompt_imagen || null, prompt_video: it.prompt_video || null, imagen: it.imagen || null });
        return {
          id: it.id, bloque: it.bloque, origen: it.origen, tipo: it.tipo, estado: p.estado || 'pendiente', error: p.error || null,
          prompt_imagen: it.prompt_imagen || null, prompt_video: it.prompt_video || null, duracion: it.dur || null,
          modo: it.modo || (it.tipo === 'video_broll' ? 'Fotogramas' : null), producto: it.producto || null, imagen: it.imagen || null,
          imagen_elegida: p.elegida ? { titulo: p.elegida.titulo || null, como: p.elegida.como } : null,
          variantes: vs, favorito_leandro: p.favorito || null, en_flow: p.en_flow || null /* (0.6.1 v2q) */, horas: horasDe(p),
          puntos: { imagen: p.puntos_imagen ?? null, video: p.puntos_video ?? null },
          atribucion: { imagen: (p.g_img || {}).atrib || null, video: (p.g_vid || {}).atrib || null },
        };
      });
      const data = { corrida: COLA.corrida, carpeta: base, extension: VERSION, modelos: { imagen: CFG.modeloImagen || X.modelo_imagen, video: CF.MODELO_VIDEO }, a_la_vez: CFG.aLaVez, escrito: hora(), resumen, archivos, items };
      const r = await bg({ type: 'json', path: `${base}/_cola-flow-${CF.selloCompacto(COLA.corrida)}.json`, data });
      if (!r.ok) await log('⚠ el manifiesto de ' + base + ' no bajó: ' + r.error);
    }
  }

  // ------------------------------------------------------------------ ACCIONES (una a la vez: la caja y los menús son uno)
  const producto = (it, prompt) => {
    const modo = it.producto || CFG.producto || 'auto';
    return modo === 'siempre' || (modo === 'auto' && rx(X.producto_regex || 'mentra', 'i').test(norm(prompt)));
  };
  // prepara y envía; si justo antes del clic la petición no es la del ítem (p. ej. la tocaron en una pausa), la prepara
  // de nuevo UNA vez; si vuelve a pasar, error del ítem (no se manda nada distinto de lo pedido)
  async function conRepreparar(item, preparar, tipo, fase) {
    for (let i = 0; ; i++) {
      const esp = await preparar();
      try { return await enviar(item, tipo, fase, esp); }
      catch (e) {
        if (!(e instanceof Repreparar)) throw e;
        if (i >= 1 && tipo === 'video' && /el modelo/.test(e.message)) await pausaModelo('el compositor no lo confirma justo antes de enviar');   // (0.6.0 v2l)
        if (i >= 1) throw new Error('La petición cambió dos veces antes de enviar (' + e.message + '): no envié');
        await log('· ' + item.id + ': antes de enviar cambió ' + e.message + ': lo preparo de nuevo');
      }
    }
  }
  async function enviarImagen(item) {
    if (!item.prompt_imagen) throw new Salteo('sin prompt de imagen');
    enEnvio = true;
    enEnvioTipo = 'imagen';
    await setProg(item.id, { estado: 'en curso', error: null, t_inicio: (await prog(item.id)).t_inicio || hora() });
    const nombre = item.modelo_imagen || CFG.modeloImagen || X.modelo_imagen;
    const ajustes = [X.relacion || '9:16', 'x' + N];
    const g = await conRepreparar(item, async () => {
      await prepararModo('Imagen', ajustes, nombre);
      if (item.derivada_de) await ponerImagen(await refDe(item.derivada_de), 'Imagen', 'la imagen madre', item.derivada_de);
      if (producto(item, item.prompt_imagen)) await ponerImagen({ titulo: X.producto_nombre }, 'Imagen', 'el producto');
      await escribirPrompt(item.prompt_imagen);
      return esperado(['Imagen', ...ajustes], nombre, item.prompt_imagen, false);
    }, 'imagen', 'img_enviada');
    await log('Imagen enviada · ' + item.id + ' (' + g.atrib + ')');
    await logGenerando(item, g);
  }
  // (27-10 v2i) «▶ GENERANDO · <id> · imagen ×3 · desde HH:MM»: sus tarjetas aparecieron en Flow (el envío salió de verdad)
  function logGenerando(item, g, como) {
    const n = g.pedidas || g.n;
    const vistas = g.nAnclas || g.n;
    return log('▶ GENERANDO · ' + item.id + ' · ' + g.tipo + ' ×' + n + ' · desde ' + CF.hhmm(g.clic) + ' ('
      + (como || (vistas < n ? 'aparecieron ' + vistas + ' de ' + n + ' tarjetas' : 'aparecieron sus ' + vistas + ' tarjetas')) + ')');
  }
  async function refVideo(item) {
    if (item.tipo === 'video_broll') return (await prog(item.id)).elegida;
    if (item.origen === 'ugc') return item.imagen && item.imagen.subida ? subirSujeto() : { titulo: (item.imagen || {}).titulo };
    return refDe((item.depende_de || [])[0]);
  }
  async function enviarVideo(item) {
    if (!item.prompt_video) throw new Salteo('sin prompt de video');
    enEnvio = true;
    enEnvioTipo = 'video';
    await setProg(item.id, { estado: 'en curso', error: null, t_inicio: (await prog(item.id)).t_inicio || hora() });
    const broll = item.tipo === 'video_broll';
    const modo = broll ? 'Fotogramas' : item.modo || 'Ingredientes';
    const dur = item.dur || (broll ? X.duracion_broll || '4 s' : item.origen === 'ugc' ? V.duracion_ugc || '8 s' : X.duracion_aroll || '8 s');
    const ref = await refVideo(item);
    if (!ref || (!ref.key && !ref.titulo)) throw new Salteo('sin imagen para el video');
    const ajustes = [modo, X.relacion || '9:16', dur, 'x' + N];
    const nombre = CF.MODELO_VIDEO;   // (0.6.0 v2l) FIJO (regla de Leandro): ni cfg.modeloVideo ni selectores.json
    const g = await conRepreparar(item, async () => {
      await prepararModo('Vídeo', ajustes, nombre);
      await ponerImagen(ref, modo, modo === 'Fotogramas' ? 'la imagen en «Inicio»' : 'la imagen de la pieza', broll || item.origen === 'ugc' ? null : (item.depende_de || [])[0]);
      if (modo === 'Ingredientes' && (item.origen === 'ugc' ? producto(item, item.prompt_video) : X.producto_en_aroll && producto(item, item.prompt_video))) {
        await ponerImagen({ titulo: X.producto_nombre }, modo, 'el producto');
      }
      await escribirPrompt(item.prompt_video);
      return esperado(['Vídeo', ...ajustes], nombre, item.prompt_video, modo === 'Fotogramas');
    }, 'video', 'vid_enviada');
    await log('Video enviado · ' + item.id + ' · ' + dur + ' (' + g.atrib + ')');
    await logGenerando(item, g);
  }
  // las tarjetas de un envío terminado, AHORA (plan() arma los grupos de nuevo): por su clave estable o por su ancla viva
  function tarjetasDe(a, para, para2) {   // (bajar: los textos de siempre, «para bajarlas» / «para bajar»)
    const item = a.item;
    const m = memDe(item.id, a.g.tipo);
    const mias = tiles().filter((t) => esFinal(t) && ((t.key && (a.g.keys || []).includes(t.key)) || m.anclas.some((A) => A.isConnected && ligado(A, t.root))));
    const orden = (a.g.ordenKeys || []).map((k) => mias.find((t) => t.key === k)).filter(Boolean);
    const lista = orden.length === mias.length ? orden : mias;
    if (!lista.length) throw new Error('No veo las tarjetas de ' + item.id + ' para ' + para + ' (¿se movió la grilla?)');
    if (lista.length > a.g.n) throw ambiguo([item.id], item.id + ' tiene ' + lista.length + ' tarjetas para ' + para2 + ' y pedí ' + a.g.n);
    return lista;
  }
  // (0.6.1 v2q) «bajar videos» APAGADO (por defecto; Leandro 27-10 14:45: «no tiene que descargar los videos, YO los
  // descargo»): sus tarjetas aparecieron en Flow → el ítem queda HECHO como «listo en Flow», sin bajar nada (ni registrar
  // ni elegir). Se anotan las HUELLAS de sus tarjetas (la clave estable: media-id o huella de la URL, nunca la URL) para
  // reconocer después lo que baje Leandro. Las mismas trabas que bajar: sin tarjetas o con tarjetas de más → no se marca.
  async function listoEnFlow(a) {
    const item = a.item;
    const lista = tarjetasDe(a, 'anotarlas', 'anotar');
    const tarjetas = lista.map((o) => o.key).filter((k) => /^[mu]:/.test(k || ''));   // «e:…» = sólo esta carga: no sirve después
    const fav = lista.findIndex(esFavorito);
    const enFlow = { n: lista.length, tarjetas, favorito: fav >= 0 ? fav + 1 : null, t: hora() };
    await setProg(item.id, { en_flow: enFlow, estado: 'hecho', fase: 'hecho', t_fin: hora() });
    if (COLA.origen === 'cola') await manifiestoItem(item, { variantes: [], en_flow: enFlow });
    else await manifiestosCorrida(false);
    await log('✓ Listo · ' + item.id + ' · ' + lista.length + ' video' + (lista.length === 1 ? '' : 's') + ' en Flow — los bajás vos');
    await log(CF.finTexto(item.id, await prog(item.id)));
  }
  async function bajarVideos(a) {
    const item = a.item;
    const p = await prog(item.id);
    const bajados = { ...(p.bajados || {}) };
    const tb = (p.t_bajadas || []).slice();
    const lista = tarjetasDe(a, 'bajarlas', 'bajar');
    for (const o of lista) {
      const k0 = o.key || 'x';
      if (bajados[k0]) continue;
      await bajarUna(item, k0, o, '.mp4', false, async (arch) => {
        bajados[k0] = arch;
        tb.push(hora());
        await setProg(item.id, { bajados, t_bajadas: tb, t_bajado: hora() });
      });
    }
    const fav = lista.find(esFavorito);
    const favorito = fav ? corto(bajados[fav.key || 'x']) : null;
    await setProg(item.id, { vid_bajado: true, favorito, estado: 'hecho', fase: 'hecho', t_fin: hora() });
    if (COLA.origen === 'cola') await manifiestoItem(item, { variantes: lista.map((o) => bajados[o.key || 'x']), favorito_leandro: favorito });
    else await manifiestosCorrida(false);
    await log('Listo · ' + item.id);
    await log(CF.finTexto(item.id, await prog(item.id)));   // (27-10 v2i) ✓ TERMINÓ BIEN · <id>: 3 de 3 videos listos y bajados
  }
  async function bajarImagen(a) {
    const item = a.item;
    const p = await prog(item.id);
    const bajados = { ...(p.bajados || {}) };
    const ref = p.elegida;
    if (!bajados[ref.key]) {
      const o = buscarTarjeta(ref);
      if (!o) throw new Error('No veo la imagen elegida de ' + item.id + ' para bajarla');
      await bajarUna(item, ref.key || 'x', o, '.png', true, async (arch) => {
        bajados[ref.key] = arch;
        await setProg(item.id, { bajados, t_bajadas: [hora()], t_bajado: hora(), favorito: corto(arch), estado: 'hecho', fase: 'hecho', t_fin: hora() });
      });
    }
    await setProg(item.id, { bajados, t_bajadas: [hora()], t_bajado: hora(), favorito: corto(bajados[ref.key]), estado: 'hecho', fase: 'hecho', t_fin: hora() });
    if (COLA.origen === 'cola') await manifiestoItem(item, { variantes: [bajados[ref.key]], favorito_leandro: corto(bajados[ref.key]) });
    await log('Listo · ' + item.id);
    await log(CF.finTexto(item.id, await prog(item.id)));   // (27-10 v2i) ✓ TERMINÓ BIEN · <id>: 3 de 3 imágenes · bajé la elegida
  }
  // «Reutilizar petición» en una tarjeta: pone SU prompt en la caja (no envía) → se compara con los prompts en vuelo
  async function sondear(s) {
    if (!s.root.isConnected) return;
    const b = s.root.querySelector(V.reutilizar_css || 'button[aria-label="Reutilizar petición"]');
    const ed = cajaPrompt();
    if (!b || !ed) { s.sinBoton = true; return; }
    const enCursoAntes = tiles().filter((t) => t.clase === 'curso').length;
    cuentaYa();   // (H7) ídem: con el freno de cuenta no se toca la caja del prompt
    // la caja se VACÍA antes: si no, la 2.ª tarjeta del mismo envío trae el mismo prompt y «no cambia nada»
    ed.focus();
    document.execCommand('selectAll', false, null);
    document.execCommand('insertText', false, '');
    await raw(150);
    const antes = norm(txt(ed));
    pulsar(b);
    let leido = await blando(esperar(() => { const t = norm(txt(ed)); return t && t !== antes ? t : null; }, 4, 'el prompt reutilizado'));
    if (!leido) { await blando(clicReal(b, '«Reutilizar petición»')); leido = await blando(esperar(() => { const t = norm(txt(ed)); return t && t !== antes ? t : null; }, 4, 'el prompt reutilizado')); }
    await raw(600);
    if (tiles().filter((t) => t.clase === 'curso').length > enCursoAntes) throw new Stop('«Reutilizar petición» mandó una generación: frené');
    if (!leido) { s.sinBoton = true; return; }
    const cand = ITEMS.filter((i) => s.ids.includes(i.id) && norm(promptDe(i, s.tipo)) === leido);
    if (cand.length !== 1) return;
    const g = (PROG[cand[0].id] || {})[campoDe(s.tipo)];
    const m = memDe(cand[0].id, s.tipo);
    m.anclas.push(s.root);
    if (g && claveFirme(s.t.key) && !g.keys.includes(s.t.key)) { g.keys.push(s.t.key); g.atrib = (g.atrib || '') + '+reutilizar'; await setProg(cand[0].id, { [campoDe(s.tipo)]: g }); }
    await log('· tarjeta atribuida a ' + cand[0].id + ' por «Reutilizar petición»');
  }

  // ------------------------------------------------------------------ SUBIR la imagen del sujeto (UGC IA)
  async function subirSujeto() {
    const up = await leer('ugcImagen');
    if (!up || !up.data) throw new Salteo('UGC: no hay imagen subida en el panel');
    const pr = await prog('_subida');
    if (pr.ref && pr.t === up.t) return pr.ref;
    // (26-10 v2c H12, repar.) la foto YA se soltó y una pausa/freno cortó la espera: al seguir NO se vuelve a soltar,
    // se espera la tarjeta nueva contra las keys guardadas antes del drop
    const ya = !!(pr.subiendo && pr.t === up.t);
    const ts = tiles();
    const snap = new WeakSet(ya ? [] : ts.map((t) => t.root));
    const keys = new Set(ya ? pr.keys || [] : ts.map((t) => t.key).filter(Boolean));
    const [cab, b64] = up.data.split(',');
    const bin = atob(b64);
    const bytes = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    const file = new File([bytes], up.nombre, { type: up.mime || (/data:([^;]+)/.exec(cab) || [0, 'image/png'])[1] });
    const dt = new DataTransfer();
    dt.items.add(file);
    const dest = document.elementFromPoint(innerWidth / 2, innerHeight / 2) || document.body;
    if (!ya) {
      await gate();   // (26-10 v2c H12) pausa / freno / cambio de página ANTES de soltar la foto…
      await setProg('_subida', { subiendo: true, ref: null, t: up.t, keys: [...keys] });   // marca: ya se soltó
      try { cuentaYa(); } catch (e) { await setProg('_subida', { subiendo: false }); throw e; }   // …y la cuenta mirada SINCRÓNICO justo antes del drop (como cada clic)
      for (const type of ['dragenter', 'dragover', 'drop']) dest.dispatchEvent(new DragEvent(type, { bubbles: true, cancelable: true, dataTransfer: dt }));
      await log('Subiendo ' + up.nombre + ' (aparece a los ~10 s)…');
    } else await log('Subiendo ' + up.nombre + ': ya estaba soltada, espero la tarjeta…');
    // plan() sólo sube con NINGUNA imagen nuestra en vuelo; igual se descartan las tarjetas de otros envíos
    const ajena = (x) => [...MEM.values()].some((m) => m.anclas.some((A) => A.isConnected && ligado(A, x.root)));
    const conocidas = new Set(ITEMS.flatMap((it) => ['g_img', 'g_vid'].flatMap((c) => ((PROG[it.id] || {})[c] || {}).keys || [])));
    const base = norm(up.nombre.replace(/\.[^.]+$/, ''));
    const t = await esperar(() => {
      const c = tiles().filter((x) => x.clase === 'imagen' && (!ya || x.key) && !keys.has(x.key) && !snap.has(x.root) && !conocidas.has(x.key) && !ajena(x));
      if (!c.length) return null;
      const porNombre = c.filter((x) => norm(tituloTarjeta(x.tile) + ' ' + (x.el.getAttribute('alt') || '')).includes(base));
      if (porNombre.length === 1) return porNombre[0];
      if (c.length === 1) return c[0];
      throw new Stop('Tras subir ' + up.nombre + ' aparecieron ' + c.length + ' imágenes nuevas: no sé cuál es la tuya (ponela a mano)');
    }, 90, 'la imagen subida en el proyecto', 1000).catch(async (e) => {
      if (!(e instanceof Corte)) await setProg('_subida', { subiendo: false });   // nunca apareció: el próximo intento la suelta de nuevo
      throw e;
    });
    const ref = { key: t.key, srcH: t.srcH, titulo: tituloTarjeta(t.tile) || up.nombre.replace(/\.[^.]+$/, '') };
    await setProg('_subida', { ref, t: up.t, subiendo: false });
    await log('· imagen del sujeto subida (' + ref.titulo + ')');
    return ref;
  }

  // ------------------------------------------------------------------ el PLAN: qué hacer ahora
  const enVuelo = () => gruposActivos().filter((a) => a.g.llegada && !a.g.completo);
  // (27-10 v2i) RECORDATORIO: con algo generándose y el registro callado V.recordatorio_generando_s (180 s), UNA línea con
  // qué sigue generando y desde cuándo (cualquier otra línea corre el reloj: nunca inunda)
  async function recordar() {
    if (Date.now() - ultimoLogMs < (V.recordatorio_generando_s || 180) * 1000) return;
    const ef = CF.enFlow(PROG, ITEMS.map((i) => i.id));
    if (!ef.generando.length && !ef.sinConfirmar.length) return;
    const hace = (v) => (v.ms ? ', hace ' + Math.max(0, Math.round((Date.now() - v.ms) / 60000)) + ' min' : '');
    const gen = ef.generando.map((v) => v.id + ' (' + v.tipo + (v.n ? ' ×' + v.n : '') + ', desde ' + CF.hhmm(v.desde) + hace(v) + ')');
    await log((gen.length ? '▶ sigue generando · ' + gen.join(' · ') : '▷ nada generándose')
      + (ef.sinConfirmar.length ? ' · ⚠ sin confirmar: ' + ef.sinConfirmar.map((v) => v.id + ' (clic ' + CF.hhmm(v.desde) + ')').join(', ') + ': mirá Flow' : '')
      + (pausa ? ' · en pausa: no mando nada nuevo' : ''));
  }
  function dependencia(it) {   // true = lista · false = esperar · string = no se puede
    const dep = it.tipo === 'video_aroll' && it.origen !== 'ugc' ? (it.depende_de || [])[0] : it.derivada_de;
    if (it.tipo === 'video_aroll' && it.origen !== 'ugc' && !dep) return 'a-roll sin imagen (depende_de vacío)';
    if (!dep) return true;
    const d = ITEMS.find((i) => i.id === dep);
    if (!d) return true;   // fuera de la lista: se busca por su nombre
    const pd = PROG[dep] || {};
    if (pd.elegida || pd.ref_aprendida || ['hecho', 'en disco', 'salteado', 'saltear'].includes(pd.estado)) return true;
    if (['inválido', 'error'].includes(pd.estado) || pd.ambiguo) return 'su imagen (' + dep + ') no salió';
    return false;
  }
  function plan() {
    const grupos = gruposActivos().filter((a) => !parado(a.p));   // (hallazgo 6) error/dudoso no vuelven solos
    // 1) bajar lo terminado (asegura el resultado y libera la grilla) — también en PAUSA
    const v = grupos.find((a) => a.campo === 'g_vid' && a.g.completo && !a.p.vid_bajado);
    // (0.6.1 v2q) «bajar videos» apagado (por defecto) → el ítem queda LISTO EN FLOW, sin bajar nada
    if (v) return { que: 'bajar', a: v, fn: () => (CFG.bajarVideos ? bajarVideos(v) : listoEnFlow(v)) };
    const im = grupos.find((a) => a.campo === 'g_img' && a.g.completo && a.p.elegida && a.item.tipo === 'imagen' && !Object.keys(a.p.bajados || {}).length);
    if (im) return { que: 'bajar', a: im, fn: () => bajarImagen(im) };
    if (pausa) return null;   // PAUSA SUAVE: nada nuevo (tampoco «Reutilizar petición», que usa la caja del prompt)
    // 2) leer prompts dudosos («Reutilizar petición»)
    const s = PENDIENTES_SONDA.find((x) => !x.hecho && !x.sinBoton);
    if (s) return { que: 'sondear', fn: async () => { s.hecho = true; await sondear(s); } };
    // 3) enviar, si hay lugar · (27-10 v2j) con un LÍMITE de Flow (a la vista o en su espera) no sale nada nuevo
    // (0.6.1 G1, revisión H2) de NINGÚN tipo: con el límite de las imágenes tampoco salen videos, ni al revés (antes, v2k, iba por tipo)
    const traba = frenoLimite();
    const vuelo = enVuelo();
    const K = Math.max(1, Math.min(3, CFG.aLaVez || V.a_la_vez || 3));
    if (vuelo.length >= K) return null;
    // (hallazgo 3) un envío con el clic hecho y sin llegada (dudoso) BLOQUEA todo envío nuevo: sus tarjetas pueden
    // llegar tarde y otro envío se las quedaría. Se libera si llegan o si Leandro lo resuelve en el panel.
    // (revisor H2, v2d) de CUALQUIER tipo: los marcadores «NN %» no dicen su tipo (un video dudoso y una imagen derivada
    // mandada después se cruzaban las tarjetas). Los envíos van en serie: bloqueado el plan, el cruce es imposible.
    const hayDudoso = gruposActivos().some((a) => a.g.clic && !a.g.llegada);
    const libre = (tipo) => !hayDudoso && (!grillaInestable || !vuelo.some((a) => a.g.tipo === tipo)) && !ritmoTraba(tipo) && !traba;   // (v2j) + RITMO de ese tipo y LÍMITE (G1: de cualquiera)
    const corre = (p) => !CF.SALTEAR.includes(p.estado) && !parado(p) && !p.ambiguo;
    const invalido = (it, dep) => ({ que: 'invalido', item: it, fn: async () => { throw new Salteo(dep); } });
    // ORDEN (Leandro 26-10, v2d): PRIMERO las imágenes de TODOS los ítems (b-roll + el IMG del que dependen los a-roll),
    // DESPUÉS los videos de lo ya elegido. Nunca «imagen → esperar la elección → video → siguiente» (proceso tardío).
    // 3a) imágenes: la que más dependientes tiene primero (el IMG de una tanda), después en orden de cola
    const dependientes = (id) => ITEMS.filter((i) => (i.depende_de || []).includes(id) || i.derivada_de === id).length;
    const imgs = ITEMS.filter((it) => { const p = PROG[it.id] || {}; return ['video_broll', 'imagen'].includes(it.tipo) && !p.g_img && !p.g_vid && !p.elegida && corre(p); })
      .map((it, i) => ({ it, i, d: dependientes(it.id) })).sort((x, y) => y.d - x.d || x.i - y.i);
    let faltaImagen = false;
    for (const { it } of imgs) {
      const dep = dependencia(it);
      if (dep === false) continue;   // espera la elección de su madre: eso no frena los videos
      if (typeof dep === 'string') return invalido(it, dep);
      if (hayDudoso) break;   // un DUDOSO (de imagen o de video) frena las imágenes y los videos (abajo)
      if (traba || ritmoTraba('imagen')) break;   // LÍMITE de Flow (G1: de cualquier tipo) o ritmo de las imágenes: esperan (con un límite, los videos también)
      faltaImagen = true;
      // (27-10 v2g) falta el producto en el proyecto: lo que lo pide espera a que no haya imágenes nuestras generándose (así la subida no se confunde)
      if (PRODUCTO.falta && producto(it, it.prompt_imagen) && imagenEnVuelo()) continue;
      if (libre('imagen')) return { que: 'imagen', item: it, fn: () => enviarImagen(it) };
      break;
    }
    // 3b) videos: recién sin imágenes por mandar, generándose NI DUDOSAS (lista, rechazada o con error = terminada).
    // (revisor H2, coordinador 26-10) una imagen dudosa se podía quedar con las tarjetas de un video enviado después
    // (los marcadores «NN %» no dicen su tipo): los videos esperan a que Leandro la resuelva en su fila o a que sus
    // tarjetas lleguen y se identifiquen sin ambigüedad (y un video dudoso frena igual, v2d)
    if (faltaImagen || hayDudoso || vuelo.some((a) => a.g.tipo === 'imagen' && !parado(a.p)) || !libre('video')) return null;
    // en ORDEN DE COLA; lo que espera una elección no frena a los demás (al elegirla, su video entra a la cola)
    const subidaHecha = !!(PROG._subida && PROG._subida.ref && PROG._subida.t === SUBIDA_T);
    for (const it of ITEMS) {
      const p = PROG[it.id] || {};
      if (p.g_vid || !corre(p)) continue;
      if (it.tipo === 'video_broll') {   // NUNCA de una imagen sin elegir
        if (p.elegida) return { que: 'video', item: it, fn: () => enviarVideo(it) };
        continue;
      }
      if (it.tipo !== 'video_aroll' || p.g_img || p.elegida) continue;
      // subir la foto del sujeto: sólo sin imágenes nuestras en vuelo (si no, no se sabe cuál tarjeta nueva es la subida)
      if (it.origen === 'ugc' && it.imagen && it.imagen.subida && !subidaHecha && vuelo.some((a) => a.g.tipo === 'imagen')) continue;
      const dep = dependencia(it);
      if (dep === false) continue;   // su IMG espera la elección de Leandro
      if (typeof dep === 'string') return invalido(it, dep);
      return { que: 'video', item: it, fn: () => enviarVideo(it) };
    }
    return null;
  }

  // ------------------------------------------------------------------ la corrida
  async function refrescar() {
    PROG = (await leer('prog')) || {};
    for (const it of ITEMS) {
      const p = PROG[it.id] || {};
      for (const campo of ['g_img', 'g_vid']) if (p[campo]) SEQ = Math.max(SEQ, p[campo].seq || 0);
    }
    for (const x of ventana) SEQ = Math.max(SEQ, x.seq || 0);   // (revisor H16) un ítem reintentado ya no tiene su seq en prog: no repetir el de la ventana
  }
  async function aplicarPedidos(lista) {   // (0.6.1 G4) `lista`: los que quedaron sin aplicar al terminar la corrida (finally de principal)
    const qs = lista || PEDIDOS;
    while (qs.length) {
      const q = qs.shift();
      try { q.res(await q.fn()); } catch (e) { q.res({ ok: false, error: String((e && e.message) || e) }); }
    }
  }
  const terminal = (p) => CF.SALTEAR.includes(p.estado) || p.ambiguo;
  async function resumen(final) {
    const P = (await leer('prog')) || {};
    const r = { fin: hora(), final, lista: COLA.origen === 'cola' ? COLA.tanda + (CFG.filtroPieza ? ' · ' + CFG.filtroPieza : '') : COLA.corrida, a_la_vez: CFG.aLaVez, grilla: grillaInestable ? 'inestable (de a 1 por tipo)' : 'estable', listos: [], errores: [], esperan: [], parados: [], invalidos: [], dudosos: [], en_curso: [], rechazados: [], pendientes: [], salteados: 0, clips: 0, con_fallas: [] };
    let t0 = null;
    let t1 = null;
    let serie = 0;
    const ms = (s) => (s ? new Date(s.replace(' ', 'T')).getTime() : null);
    for (const it of ITEMS) {
      const p = P[it.id] || {};
      const e = p.estado || 'pendiente';
      if (e === 'hecho') {
        r.listos.push(it.id);
        r.clips += Object.keys(p.bajados || {}).length || (p.en_flow ? p.en_flow.n || 0 : 0);   // (0.6.1 v2q) + los que quedaron en Flow
        if (p.en_flow && !Object.keys(p.bajados || {}).length) (r.en_flow = r.en_flow || []).push(it.id);
        const f = CF.finDe(p);   // (27-10 v2i) hecho pero con menos de las pedidas → «⚠ LISTA TERMINADA CON FALLAS»
        if (!f.bien) r.con_fallas.push({ id: it.id, motivo: f.salieron + ' de ' + f.pedidas + (f.motivo ? ', ' + f.motivo : '') });
      }
      else if (e === 'error') { r.errores.push({ id: it.id, error: p.error || '' }); if (p.rechazo) r.rechazados.push(it.id); }
      else if (e === 'dudoso') r.dudosos.push({ id: it.id, error: p.error || '' });
      else if (e === 'en curso') r.en_curso.push(it.id);
      else if (e === 'pendiente') r.pendientes.push(it.id);
      else if (e === 'espera') r.esperan.push(it.id);
      else if (p.ambiguo || e === 'parado') r.parados.push(it.id);
      else if (e === 'inválido') r.invalidos.push({ id: it.id, error: p.error || '' });
      else if (['salteado', 'saltear', 'en disco'].includes(e)) r.salteados++;
      const a = ms(p.t_inicio);
      const b = ms(p.t_fin || p.t_bajado);
      if (a) t0 = t0 === null ? a : Math.min(t0, a);
      if (b) t1 = t1 === null ? b : Math.max(t1, b);
      if (a && b) serie += b - a;
    }
    if (t0 && t1) {
      r.minutos = +((t1 - t0) / 60e3).toFixed(1);
      r.min_por_item = r.listos.length ? +((t1 - t0) / 60e3 / r.listos.length).toFixed(2) : null;
      r.suma_items_min = +(serie / 60e3).toFixed(1);   // ≈ lo que habría tardado en serie (cada ítem de punta a punta)
    }
    await S.set({ resumen: r });
    return r;
  }
  const resumenTexto = (r) => `${r.listos.length} listos · ${r.errores.length} con error` + (r.rechazados.length ? ` (${r.rechazados.length} rechazados por Flow)` : '') + ` · ${r.esperan.length} esperan elección`
    + (r.dudosos.length ? ` · ${r.dudosos.length} DUDOSOS` : '') + (r.en_curso.length ? ` · ${r.en_curso.length} en curso` : '') + (r.pendientes.length ? ` · ${r.pendientes.length} pendientes` : '')
    + (r.parados.length ? ` · ${r.parados.length} parados` : '') + (r.minutos ? ` · ${r.minutos} min` : '');

  async function principal() {
    if (corriendo) return;
    corriendo = true;
    cerrando = false;
    parar = null;
    pausa = null;
    urlInicio = '';
    PRODUCTO = { falta: false, fallo: null };   // (27-10 v2g) cada corrida vuelve a probar la subida automática del producto
    latido = setInterval(() => { setRun({ vivo: Date.now() }); }, 5000);
    let ultimoEstado = '';
    let frenadaAhora = false;   // (27-10 v2i) terminó frenada → VISTAZO a la grilla (sólo mira) hasta el próximo Seguir
    pararVistazo();
    const previo = CIERRE;
    let cerrado = () => {};
    CIERRE = new Promise((r) => { cerrado = r; });
    try {
      // (0.6.1 fusión G, G4 × G1) un Empezar/Seguir que esperó el cierre (cerrando, o Frenar: alarma||parar) arranca apenas el
      // finally viejo pone corriendo=false, con ese finally todavía en sus await: (1) el drenaje de pedidos (G4, sin await): si esta
      // corrida lee `prog` antes, un `reintentar` contestado «ok» no sale y un alternar/reintentar escrito tarde pisa lo anotado;
      // (2) su cola (soltar → guardar el límite → sinLimites → limite:null): con el storage lento le BORRA a esta corrida el límite
      // que ya restauró (F1b) y el próximo envío sale en plena espera (gf-seguir-cerrando-limite-cola). Primero el cierre ENTERO
      // (tope 10 s: un cierre trabado, p. ej. pestaña huérfana, no traba el arranque). No adelanta corriendo=false (ventana inversa)
      await Promise.race([previo, raw(10e3)]);
      COLA = await leer('cola');
      aplicarCfg(await leer('cfg'));
      ITEMS = COLA.items.filter((it) => !CFG.filtroPieza || it.pieza === CFG.filtroPieza);
      SUBIDA_T = ITEMS.some((i) => i.imagen && i.imagen.subida) ? ((await leer('ugcImagen')) || {}).t || null : null;
      const P0 = (await leer('prog')) || {};
      const vuela0 = (x) => ['g_img', 'g_vid'].some((c) => { const g = (P0[x.id] || {})[c]; return g && g.seq === x.seq && g.clic && !g.completo; });
      ventana = (((await leer('run')) || {}).ventana || []).filter((x) => x.listo || x.rechazo || vuela0(x));
      podarVentana();
      alarma = null;   // (orden() ya chequeó que no haya un freno de cuenta sin levantar desde el panel)
      fallos = { clave: '', n: 0, que: '' };
      await setRun({ estado: 'corriendo', msg: 'Arrancando…', tabId: TAB, vivo: Date.now(), activos: [], mano: false, soloPanel: null, proyecto: location.origin + location.pathname, vistazo: null });
      await esperar(() => qsa(SEL.sel.prompt.css).some(vis), 30, 'la caja del prompt (¿proyecto abierto?)');
      urlInicio = location.href.split(/[?#]/)[0];
      const a = await bg({ type: 'adjuntar' });
      if (!a.ok) throw new Stop('No pude activar el clic real: ' + a.error);
      await raw(1200);
      // (27-10 v2j) un límite a la vista al arrancar lo anota frenos() (espera; no frena)
      // (0.6.1 F1b) y el límite / el ritmo que tenía la corrida anterior (recarga, F5 forzado, Frenar + Empezar) se RECUPERAN del storage
      await restaurarMemLimite();
      await setRun({ limite: fotoLimite() });
      marcarBase();
      frenos();
      await refrescar();
      for (const it of ITEMS) {   // los dudosos de la vez anterior quedan parados (no se adivina); las fijas se saltean
        const p = PROG[it.id] || {};
        if (p.ambiguo && p.estado !== 'parado') await setProg(it.id, { estado: 'parado', error: 'atribución dudosa: bajalo a mano o tocá para reenviar' });
        if (it.tipo === 'imagen_fija' && !p.estado) await setProg(it.id, { estado: 'salteado' });
        // SEGUIR tras recarga / Chrome cerrado: un envío con el clic hecho y sin llegada anotada NUNCA se reenvía
        for (const campo of ['g_img', 'g_vid']) {
          const g = p[campo];
          if (g && g.clic && !g.llegada && !CF.SALTEAR.includes(p.estado) && p.estado !== 'dudoso') {
            await setProg(it.id, { estado: 'dudoso', error: 'su envío salió y no se vio llegar (¿se recargó la pestaña?): no lo reenvío' });
          } else if (g && !g.clic && !g.llegada && !g.completo && p.estado === 'en curso' && !p.ambiguo) {
            // (revisor H13) recarga ENTRE «g sin clic» y el clic: no salió nada → vuelve a la cola (si no, queda «en curso» y la lista termina sin él)
            await setProg(it.id, { [campo]: null, estado: 'pendiente', fase: campo === 'g_vid' && p.elegida ? 'elegida' : null });
            await log('· ' + it.id + ': se cortó antes del clic (no salió nada): vuelve a la cola');
          }
        }
      }
      await refrescar();
      await reanudarRelojes(true);   // lo que vuela: ventana de tiempo nueva (no lo estuvimos mirando)
      // (revisor H10) también ATRIBUTOS, TODOS (sin lista: un aviso puede mostrarse con hidden, class, style, data-state, aria-…): el
      // debounce de 400 ms deja mirarAhora en ≤ 2,5 por segundo; si en Flow real molesta el CPU, subir ese debounce (no recortar atributos)
      vigia.observe(document.body, { childList: true, subtree: true, characterData: true, attributes: true });
      await setRun({ msg: '' });
      await log('Empieza · ' + (COLA.origen === 'cola' ? COLA.tanda : COLA.corrida) + (CFG.filtroPieza ? ' · ' + CFG.filtroPieza : '') + ' · a la vez ' + CFG.aLaVez);
      let errObs = 0;
      let levVistas = levantadas;
      for (;;) {
        await gate();
        await aplicarPedidos();
        await refrescar();
        // se levantó una pausa (aunque haya sido entre dos vueltas): lo vencido tiene otra ventana (y g.visto)
        if (levantadas !== levVistas && !pausa) { levVistas = levantadas; await reanudarRelojes(false); }
        let grupos;
        let quedan;
        try {   // que NO se rompa: mirar la grilla puede fallar una vez; 3 seguidas → freno
          frenos();
          grupos = await observar();
          await refrescar();
          quedan = await revisarElecciones(grupos);
          await refrescar();
          errObs = 0;
        } catch (e) {
          if (e instanceof Corte) throw e;
          if (++errObs >= 3) throw new Stop('Mirar la grilla falló 3 veces seguidas: ' + String((e && e.message) || e));
          await log('⚠ mirar la grilla falló (' + String((e && e.message) || e) + '): pruebo de nuevo');
          await dormir(2000);
          continue;
        }
        const activos = gruposActivos().map((x) => x.item.id);
        const paso = plan();
        if (paso) {
          // con un límite abierto, un envío (la PRUEBA: G1, ningún otro sale) es «corriendo» (el msg dice qué espera); bajar/sondear no cambian el estado
          const conLim = limites().length && paso.que !== 'imagen' && paso.que !== 'video';
          if (!pausa && !conLim) await setRun({ activos: [...new Set(activos.concat(paso.item ? [paso.item.id] : []))], estado: 'corriendo', msg: limites().length ? msgLimites() : '' });
          ultimoEstado = pausa ? 'pausa' : conLim ? ultimoEstado : 'corriendo';
          const it = paso.item || (paso.a && paso.a.item) || null;
          const id = it && it.id;
          try {
            await paso.fn();
            if (paso.que === fallos.que) fallos = { clave: '', n: 0, que: '' };
          } catch (e) {
            enEnvio = false;
            if (e instanceof Salteo) {
              if (id) await setProg(id, { estado: 'inválido', error: e.message });
              await log('Salteado ' + id + ': ' + e.message);
              continue;
            }
            if (e instanceof Aplazar) {   // pausa (o error nuevo) ANTES del clic: no salió nada; vuelve al seguir
              await limpiar();
              await log('· ' + (id || paso.que) + (e.message === 'producto' ? ' espera la subida de ' + X.producto_nombre + ' (no salió nada)'
                : e.message === 'limite' ? ' espera a que Flow deje generar (límite; no salió nada)' : ' queda para cuando sigas (no salió nada)'));
              continue;
            }
            if (e instanceof PorLimite) continue;   // (27-10 v2j) ya volvió a la cola (reencolarLimite)
            if (e instanceof Dudoso) continue;   // ya quedó anotado: dudoso + pausa + aviso
            if (e instanceof Stop) {
              if (id) { const p = await prog(id); if (!parado(p) && !p.ambiguo) await setProg(id, { estado: 'parado' }); }
              throw e;
            }
            // falla de PÁGINA (no aparece un botón, una descarga…): ese ítem queda en error y la cola SIGUE
            const msg = String((e && e.message) || e);
            await limpiar();
            if (id) await setProg(id, { estado: 'error', error: msg });
            await log('✗ ' + (id || paso.que) + ': ' + msg + ' — la cola sigue (reintentalo a mano)');
            await registrarFallo(it, msg, paso.que);
            if (!(e instanceof Repreparar) && !/^(No |El |La |Se |Pasaron|Clic real)/.test(msg)) console.error('Cola Flow', e);
            continue;
          } finally {
            enEnvio = false;
          }
          continue;
        }
        const vuelo = enVuelo();
        const dudosos = gruposActivos().filter((a) => a.g.clic && !a.g.llegada);
        const pendientes = ITEMS.some((x) => { const p = PROG[x.id] || {}; return !CF.SALTEAR.includes(p.estado) && !parado(p) && !p.ambiguo && x.tipo !== 'imagen_fija'; });
        if (pausa && ultimoEstado !== 'pausa:' + pausa.motivo) {
          ultimoEstado = 'pausa:' + pausa.motivo;
          await setRun({ estado: 'pausa', msg: pausa.motivo + (vuelo.length ? ' · termino lo que ya genera (' + vuelo.length + ')' : ''), activos });
          await resumen(false);
        }
        // (27-10 v2j) LÍMITE de Flow: V.limite_tope_s sin irse → pausa normal (el puente puede Seguir)
        // (v2k) mientras quede otra cosa (lo que vuela, una elección, un dudoso, el OTRO tipo esperando su ritmo) sigo con eso; la
        // pausa, cuando sólo queda lo limitado · (0.6.1 G1) con el freno total nada NUEVO sale mientras dura, de ningún tipo: lo que
        // vuela se termina de mirar y bajar, y las elecciones de Leandro se anotan (sus envíos salen después de la prueba)
        const topes = pausa ? [] : limites().filter((L) => Date.now() - L.t0 > (V.limite_tope_s || 3000) * 1000);
        if (topes.length) {
          const ritmoOtro = pendientes && ['imagen', 'video'].filter((t) => !LIM[t]).map(ritmoTraba).some(Boolean);
          if (!vuelo.length && !quedan.length && !dudosos.length && !ritmoOtro) { await topeLimite(); continue; }
          for (const L of topes) if (!L.topeDicho) { L.topeDicho = true; await log('⏳ ' + tipoTxt(L.tipo) + ': Flow sigue con «' + L.s + '» hace ' + minTxt(Date.now() - L.t0) + ': sigo con lo demás y pauso cuando sólo quede eso'); }
        }
        // RITMO: lo que espera su turno (espacio entre envíos tras un límite) tampoco es «terminó»
        const ritmo = pendientes && ['imagen', 'video'].map(ritmoTraba).filter(Boolean).sort()[0];
        // terminó: nada en vuelo, nada que elegir, ningún dudoso por llegar y (si está en pausa / límite / ritmo) nada pendiente
        if (!vuelo.length && !quedan.length && !dudosos.length && !((pausa || limites().length || ritmo) && pendientes)) break;
        if (pausa) { await recordar(); await dormir(1000 * Math.max(1, Math.min(5, T.poll_s || 5))); continue; }
        // (v2k) orden de lo que se dice: dudoso > elección de Leandro > límite > ritmo (con un límite abierto, se suma al final)
        const limTxt = limites().length ? msgLimites() : '';
        if (dudosos.length && !vuelo.length) {   // un dudoso frena más que una elección: va primero (lo resuelve Leandro)
          const img = dudosos.some((a) => a.g.tipo === 'imagen');   // imagen dudosa: tampoco salen videos (H2)
          const msg = 'Dudoso: ' + dudosos.map((a) => CF.etiqueta(a.item)).join(', ') + (img ? ' — resolvelo para seguir con los videos' : ' — no mando envíos nuevos hasta que lo resuelvas')
            + ' (mirá Flow; si no salió nada, tocá su fila en el panel · Claude: `reintentar <id>` mira Flow y lo reenvía si no salió nada, `alternar <id>` lo saltea)' + (limTxt ? ' · ' + limTxt : '');
          if (ultimoEstado !== msg) {
            ultimoEstado = msg;
            await setRun({ estado: 'espera', msg, activos, mano: false, limite: fotoLimite() });
            await resumen(false);
          }
        } else if (quedan.length && !vuelo.length) {
          const msg = 'Esperan tu elección: ' + quedan.map((q) => CF.etiqueta(q.item)).join(', ') + (limTxt ? ' · ' + limTxt : '');
          if (ultimoEstado !== msg) {
            ultimoEstado = msg;
            await setRun({ estado: 'espera', msg, activos, mano: false, limite: fotoLimite() });
            await resumen(false);
            await manifiestosCorrida(true);
          }
        } else if (limTxt || (ritmo && !vuelo.length)) {
          const msg = limTxt || '⏳ espacio los envíos (Flow limitó hace poco): el próximo a las ' + hhmmDe(ritmo);
          if (ultimoEstado !== msg) {
            ultimoEstado = msg;
            await setRun({ estado: 'espera', msg, activos, mano: false, limite: fotoLimite() });
          }
        } else if (ultimoEstado !== 'corriendo') {
          ultimoEstado = 'corriendo';
          await setRun({ estado: 'corriendo', msg: '', activos });
        }
        await recordar();
        await dormir(1000 * Math.max(1, Math.min(5, T.poll_s || 5)));
      }
      cerrando = true;   // (0.6.1 G1) desde acá un Empezar/Seguir espera a que termine (no cae en «límite: pruebo ya / ya espero sola»)
      const r = await resumen(true);
      const fin = CF.finLista(r);   // (27-10 v2i) «✓ LISTA TERMINADA BIEN · N ítems · M clips» o «⚠ LISTA TERMINADA CON FALLAS · …»
      await setRun({ estado: 'terminado', msg: fin, activos: [] });
      await log(fin);
      await manifiestosCorrida(true);
      avisar('terminado', 'Cola Flow terminó', resumenTexto(r));
    } catch (e) {
      cerrando = true;   // (0.6.1 G1) ídem: frenó (Frenar, Stop, cambio de página…) y se desmonta
      const msg = String((e && e.message) || e);
      frenadaAhora = true;
      const r = COLA ? await resumen(false).catch(() => null) : null;
      await setRun({ estado: 'frenado', msg: msg === 'Frenada' ? '' : msg, mano: false });
      await log(msg === 'Frenada' ? 'Frenada por vos' : 'FRENÉ: ' + msg);
      await logEnFlow('frenada');   // (27-10 v2i) «↳ en Flow se sigue generando X (…): lo tomo al seguir» · «no quedó nada generándose» · «⚠ no sé si X salió»
      if (msg !== 'Frenada') avisar('frenado', 'Cola Flow frenó', msg + (r ? ' · ' + resumenTexto(r) : ''));
      if (COLA) await manifiestosCorrida(true).catch(() => {});
      if (!(e instanceof Stop)) console.error('Cola Flow', e);
    } finally {
      clearInterval(latido);
      vigia.disconnect();
      enEnvio = false;
      corriendo = false;
      cerrando = false;
      // (0.6.1 G4) un alternar/reintentar que entró a PEDIDOS después del último aplicarPedidos() del bucle (fin normal: setRun
      // 'terminado' → log → manifiestos → acá; Frenar, freno de cuenta, cambio de página o cualquier excepción) no lo contestaba
      // nadie: SW/puente/panel colgados y el pedido se aplicaba en el PRÓXIMO arranque. Se aplica YA, con corriendo=false = igual
      // que si hubiera llegado un instante después (los que llegan desde ahora van directo por orden()). Sólo toca `prog` (y una
      // mirada a la grilla): ningún envío sale de acá; el próximo pasa por Empezar/Seguir y todas sus trabas. Sin await, como un
      // pedido directo: no demora el resto del cierre; splice: una corrida nueva no comparte esta tanda con su bucle.
      DRENAJE = aplicarPedidos(PEDIDOS.splice(0)).catch(silencio);
      quitarInsignias();
      if (qsa(X.menu_items_css || '[role=menuitem]').some(vis)) escape();
      await S.set({ opciones: null });
      revisarElecciones.firma = '';
      await bg({ type: 'soltar' });
      // (0.6.1 F1b) al cortar se GUARDA el límite abierto: el próximo arranque lo recupera. (fusión G, revisión RC F6) si la corrida
      // NUEVA ya arrancó (este cierre tardó más que el tope de 10 s de CIERRE), su límite restaurado es SUYO: el cierre viejo no lo borra
      if (limites().length && !corriendo) { await guardarMemLimite(); if (!corriendo) { sinLimites(); await setRun({ limite: null }); } }
      if (frenadaAhora && !corriendo) empezarVistazo();
      DRENAJE.then(cerrado, cerrado);   // (0.6.1 fusión G) recién acá la próxima corrida arranca (CIERRE)
    }
  }

  // (27-10 v2j) LÍMITE DE FLOW = IMPEDIMENTO TEMPORAL (Leandro 27-10: «flow no 'corta con la cuenta'; es un impedimento más que
  // luego de unos intentos (no se si un par de intentos o varios minutos despues)»). Absorbe la espera del toast de la v2i.
  // Reales: 13:14 toast «Has alcanzado tu límite de uso. Inténtalo de nuevo más tarde.» 2 s después del clic y las 3 imágenes
  // salieron igual · 13:44 P02 bien · 13:46 las 3 tarjetas de P04 en ERROR con ese texto + «No se te ha cobrado» (RITMO).
  // · NO frena: mientras Flow lo muestra y durante la espera no sale NINGÚN envío nuevo; lo que vuela se mira y se baja.
  // · El último clic: con sus tarjetas, sigue normal. Sin NINGUNA tarjeta nueva a V.limite_nada_s (60 s) del clic, o con sus
  //   tarjetas en error de límite → vuelve a la cola: ESE ítem se reenvía por la caja del prompt (nunca el ↻ de la tarjeta; las
  //   tarjetas de error quedan, terminadas: nunca se borran). Algo nuevo sin confirmar → dudoso, como siempre.
  // · Esperas crecientes V.limite_esperas_s (60 → 120 → 240 → 480 → 900 s); el envío de PRUEBA que sale sin aviso nuevo termina
  //   el límite. El aviso pegado > V.limite_cartel_s (300 s) es un cartel viejo (13:30 «el cartel sigue ahí»): se prueba igual.
  // · RITMO (V.limite_ritmo): tras un límite, entre dos envíos del MISMO tipo inicio_s (120 s), ×factor (2) por límite, hasta
  //   tope_s (600 s); afloja ÷factor cada aflojar_tras (3) envíos de ese tipo sin límite.
  // · V.limite_tope_s (3000 s) sin irse → PAUSA NORMAL (el puente puede Seguir).
  // · (27-10 v2k) UN LÍMITE POR TIPO (su espera, su prueba, su cuenta de intentos y su ritmo): una tarjeta es de su envío; un
  //   aviso de página es del límite que ya lo mostraba o, si es nuevo, del tipo del último clic (≤ 30 s; si no, del único
  //   límite abierto o del último clic ≤ 120 s; si no, imagen).
  // · (0.6.1 G1, revisión H2) pero el FRENO es TOTAL (frenoLimite): con un límite de cualquier tipo no sale NINGÚN envío nuevo
  //   (en v2k el de las imágenes dejaba salir los videos y al revés: la regla es no mandar nada mientras dura).
  // · (0.6.1 G1, revisión RB M1) y al vencer, UNA prueba: el 1.er envío (de cualquier tipo) es la prueba COMPARTIDA de todos los
  //   límites abiertos y no sale nada más hasta que TERMINE (sus tarjetas listas; antes se daba por buena al llegar y el otro
  //   tipo salía en ráfaga sin prueba). Sin aviso: se cierra el límite de su tipo y el de un tipo sin nada por mandar; el de un
  //   tipo con algo por mandar sigue y el próximo envío es otra prueba (de a uno) hasta que sale uno de ese tipo.
  const LIM = { imagen: null, video: null };          // {s, texto, t0, desde, k, hasta, el, visible, fuera, prueba, tipo, item, viejo, topeDicho}
  const LIM_ANTES = { imagen: null, video: null };    // {k, t0, fin}: el anterior de ese tipo (uno nuevo dentro de V.limite_olvido_s sigue su cuenta)
  const tipoK = (tipo) => (tipo === 'video' ? 'video' : 'imagen');
  const otroK = (t) => (t === 'video' ? 'imagen' : 'video');
  const limites = () => [LIM.imagen, LIM.video].filter(Boolean);
  const sinLimites = () => { LIM.imagen = null; LIM.video = null; };
  const soltarPrueba = (pr) => { if (pr) for (const L of limites()) if (L.prueba === pr) L.prueba = null; };
  // (0.6.1 G1, RB M1) la prueba compartida de ESE envío (observar() trae copias del storage: se reconoce por ítem + n.º de envío)
  const pruebaDe = (id, seq) => { for (const L of limites()) if (L.prueba && L.prueba.id === id && L.prueba.seq === seq) return L.prueba; return null; };
  function pendienteDe(t, P) {   // (RB M1) ¿queda algo de ese tipo por MANDAR? (lo parado, salteado o ambiguo no cuenta; como plan()) · P: prog recién leído
    return ITEMS.some((it) => {
      const p = (P || PROG)[it.id] || {};
      if (CF.SALTEAR.includes(p.estado) || parado(p) || p.ambiguo) return false;
      return t === 'video' ? ['video_broll', 'video_aroll'].includes(it.tipo) && !p.g_vid : ['video_broll', 'imagen'].includes(it.tipo) && !p.g_img && !p.g_vid && !p.elegida;
    });
  }
  // (0.6.1 F1b) `ultimo` (el clic del último envío de ese tipo) es un acceso: si hay espaciado, lo guarda en el storage (limMem) sin
  // tocar el sitio donde se anota; `reponer` lo pone todo de golpe (al restaurar) sin escribir
  const nuevoRitmo = () => { let u = 0; return { gap: 0, ok: 0, get ultimo() { return u; }, set ultimo(v) { u = v; if (this.gap) guardarMemLimite(); }, reponer(g, o, v) { this.gap = g; this.ok = o; u = v; } }; };
  const RITMO = { imagen: nuevoRitmo(), video: nuevoRitmo() };
  const ritmoDe = (tipo) => RITMO[tipo === 'video' ? 'video' : 'imagen'];
  const esperaLimite = (k) => { const e = Array.isArray(V.limite_esperas_s) && V.limite_esperas_s.length ? V.limite_esperas_s : [60, 120, 240, 480, 900]; return e[Math.min(Math.max(1, k), e.length) - 1] * 1000; };
  const hhmmDe = (ms) => CF.hora(new Date(ms)).slice(11, 16);
  const minTxt = (ms) => (ms >= 60e3 ? Math.round(ms / 6000) / 10 + ' min' : Math.round(ms / 1000) + ' s');
  const tipoTxt = (tipo) => (tipo === 'video' ? 'los videos' : 'las imágenes');
  const NADA_TXT = 'nada nuevo (ni imágenes ni videos)';   // (0.6.1 G1) freno total: un límite de cualquier tipo frena los dos
  const msgLimite = (L) => '⏳ Flow dice «' + L.s + '» (' + tipoTxt(L.tipo) + '): no mando ' + NADA_TXT + '; reintento a las ' + hhmmDe(L.hasta) + ' (intento ' + L.k + ')';
  const msgLimites = () => limites().map(msgLimite).join(' · ');
  const fotoUno = (L) => ({ tipo: L.tipo, s: L.s, texto: String(L.texto || '').slice(0, 200), desde: L.desde, k: L.k, hasta: CF.hora(new Date(L.hasta)), item: L.item || null, msg: msgLimite(L) });
  const fotoLimite = () => {   // run.limite: el primero arriba (forma de la 0.5.0) + tipos {imagen, video}
    const ls = limites();
    if (!ls.length) return null;
    const f = Object.assign(fotoUno(ls[0]), { msg: msgLimites(), tipos: {} });
    for (const L of ls) f.tipos[L.tipo] = fotoUno(L);
    return f;
  };
  const guardarLimite = () => { guardarMemLimite(); return setRun({ limite: fotoLimite() }); };
  // (0.6.1 F1b) MEMORIA DEL LÍMITE EN EL STORAGE (`limMem`; revisión R1 + R3): LIM, LIM_ANTES y RITMO vivían sólo en RAM, así que
  // recargar la pestaña (F5, `f5 --forzar` con la corrida en espera, Chrome reiniciado) o Frenar + Empezar los perdían y el 1.er
  // envío salía ya, sin la espera creciente ni el espaciado, en pleno límite de uso (regla: «límite de uso» = esperar y reintentar,
  // SIN mandar nada mientras). Se guarda en cada cambio (guardarLimite · el acceso `ultimo` del ritmo) y la corrida lo RESTAURA al
  // arrancar (principal). No se guarda el nodo del cartel (`el`): si Flow lo vuelve a mostrar cuenta como un aviso nuevo y renueva
  // la espera. Un límite se recupera si su espera venció hace < V.limite_olvido_s (el mismo «olvido» de LIM_ANTES); el ritmo,
  // si el último envío de ese tipo fue hace < V.limite_mem_s (6 h).
  const MEM_LIMITE = 'limMem';
  const LIM_GUARDA = ['s', 'texto', 't0', 'desde', 'k', 'hasta', 'visible', 'item', 'viejo', 'topeDicho'];
  function guardarMemLimite() {
    try {
      const m = { ms: Date.now(), lim: {}, antes: {}, ritmo: {} };
      for (const t of ['imagen', 'video']) {
        const L = LIM[t];
        if (L) { m.lim[t] = {}; for (const c of LIM_GUARDA) m.lim[t][c] = c === 'texto' ? String(L.texto || '').slice(0, 300) : L[c] === undefined ? null : L[c]; }
        const A = LIM_ANTES[t];
        if (A) m.antes[t] = { k: A.k, t0: A.t0, fin: A.fin };
        const r = RITMO[t];
        if (r.gap) m.ritmo[t] = { gap: r.gap, ok: r.ok, ultimo: r.ultimo };
      }
      return Promise.resolve(S.set({ [MEM_LIMITE]: m })).catch(() => {});
    } catch (e) { return Promise.resolve(); }   // pestaña huérfana (la extensión se recargó): no hay storage
  }
  async function restaurarMemLimite() {   // al arrancar la corrida: LIM / LIM_ANTES / RITMO como los dejó la anterior (lo que venció se olvida)
    sinLimites();
    const m = await leer(MEM_LIMITE);
    for (const t of ['imagen', 'video']) { LIM_ANTES[t] = null; RITMO[t].reponer(0, 0, 0); }
    if (!m || typeof m !== 'object') return;
    const now = Date.now();
    const olvido = (V.limite_olvido_s || 600) * 1000;
    const num = (x) => typeof x === 'number' && Number.isFinite(x);
    for (const t of ['imagen', 'video']) {
      const g = (m.lim || {})[t];
      if (g && num(g.hasta) && num(g.t0) && now - g.hasta < olvido) {   // hasta en el futuro lejano (reloj cambiado): a lo sumo la espera más larga
        LIM[t] = { s: String(g.s || 'limite de uso'), texto: String(g.texto || ''), t0: Math.min(g.t0, now), desde: g.desde || hora(), k: Math.max(1, Math.round(+g.k) || 1), hasta: Math.min(g.hasta, now + esperaLimite(99)),
          el: null, visible: num(g.visible) ? g.visible : 0, fuera: 0, prueba: null, tipo: t, item: g.item || null, viejo: !!g.viejo, topeDicho: !!g.topeDicho };
      }
      const a = (m.antes || {})[t];
      if (a && num(a.fin) && num(a.t0) && now - a.fin < olvido) LIM_ANTES[t] = { k: Math.max(1, Math.round(+a.k) || 1), t0: a.t0, fin: a.fin };
      const r = (m.ritmo || {})[t];
      if (r && num(r.gap) && r.gap > 0 && num(r.ultimo) && now - r.ultimo < (V.limite_mem_s || 21600) * 1000) RITMO[t].reponer(Math.min(r.gap, ((V.limite_ritmo || {}).tope_s || 600) * 1000), Math.max(0, Math.round(+r.ok) || 0), Math.min(r.ultimo, now));
    }
    if (limites().length) await log('⏳ recupero el límite de Flow que había antes de cortar (recarga · F5 · Frenar): ' + msgLimites() + ' — no mando nada de eso hasta entonces');
  }
  async function textoMemLimite() {   // para el aviso de la pausa tras recargar: ¿había un límite de Flow abierto? (el Seguir lo respeta)
    try {
      const m = (await leer(MEM_LIMITE)) || {};
      const ok = (g) => g && Number.isFinite(g.hasta) && Date.now() - g.hasta < (V.limite_olvido_s || 600) * 1000;
      const ls = ['imagen', 'video'].filter((t) => ok((m.lim || {})[t])).map((t) => tipoTxt(t) + ': reintento desde las ' + hhmmDe(m.lim[t].hasta));
      return ls.length ? ' · Flow tenía un límite de uso abierto (' + ls.join(' · ') + '): el Seguir lo respeta, no manda nada antes' : '';
    } catch (e) { return ''; }
  }
  // cada vez que se VE un aviso de límite (vigía, frenos, antes del clic) · sin esperas · tipo: el del envío (tarjeta)
  function notarLimite(sl, tipo) {
    const now = Date.now();
    const u = ultimoClic && now - ultimoClic.ms < 120e3 ? ultimoClic : null;
    let t = tipo ? tipoK(tipo) : null;
    if (!t && sl.el) t = ['imagen', 'video'].find((x) => LIM[x] && LIM[x].el === sl.el) || null;
    // (27-10 v2o) sin clic reciente ni límite abierto: el del envío que se está PREPARANDO (antes caía en «imagen» y un
    // límite visto al escribir un VIDEO dejaba salir ese video en pleno límite)
    if (!t) t = u && now - u.ms < 30e3 ? tipoK(u.tipo) : limites().length === 1 ? limites()[0].tipo : enEnvio && enEnvioTipo ? tipoK(enEnvioTipo) : u ? tipoK(u.tipo) : 'imagen';
    let L = LIM[t];
    if (!L) {
      const A = LIM_ANTES[t];
      const sigue = A && now - A.fin < (V.limite_olvido_s || 600) * 1000;
      const k = sigue ? A.k + 1 : 1;
      L = LIM[t] = { s: sl.s, texto: sl.texto, t0: sigue ? A.t0 : now, desde: hora(), k, hasta: now + esperaLimite(k), el: sl.tarjeta ? null : sl.el || null, visible: now, fuera: 0, prueba: null, tipo: t, item: u && tipoK(u.tipo) === t ? u.id : null };
      log('⏳ ' + (sl.tarjeta ? 'una tarjeta dice' : 'Flow dice') + ' «' + sl.s + '» («' + String(sl.texto).slice(0, 160) + '»): NO es un freno — no mando ' + NADA_TXT + ' (lo que ya genera lo sigo mirando y bajando); reintento a las ' + hhmmDe(L.hasta) + ' (intento ' + k + ')');
      rastroCuenta(sl, null, true);
      subirRitmo(t);
      guardarLimite();
      avisar('limite', 'Cola Flow espera: Flow dice «' + sl.s + '»', 'No es un freno: no mando ' + NADA_TXT + ' y reintento sola a las ' + hhmmDe(L.hasta));
      return;
    }
    if (sl.tarjeta) return;   // la tarjeta en error la resuelve observar() (reencolarLimite)
    const nuevo = sl.el !== L.el || (L.fuera && now - L.fuera >= 2000);
    L.fuera = 0;
    if (!nuevo) return;
    Object.assign(L, { el: sl.el || null, visible: now, texto: sl.texto, s: sl.s, viejo: false });
    if (L.prueba) { L.prueba.aviso = true; return; }   // lo resuelve el envío de prueba al terminar (observar → finPruebaLimite / reencolarLimite)
    const h = now + esperaLimite(L.k);
    if (h > L.hasta + 5000) { L.hasta = h; log(msgLimite(L) + ' (Flow volvió a mostrarlo)'); guardarLimite(); }
  }
  function limiteFuera() { for (const L of limites()) if (!L.fuera) L.fuera = Date.now(); }
  // ¿sale un envío NUEVO de ese tipo? → null (sí) o el motivo (no) · plan(), enviar() y el último vistazo antes del clic
  // (sin tipo: de cualquiera) · (0.6.1 G1) plan() y enviar() preguntan SIN tipo, por frenoLimite(): un límite frena los dos
  function limiteTraba(tipo) {
    const ts = tipo ? [tipoK(tipo)] : ['imagen', 'video'];
    if (!ts.some((t) => LIM[t])) return null;
    const s = señalAviso();
    if (s && s.limite) notarLimite(s);
    else if (!s) limiteFuera();
    const now = Date.now();
    for (const t of ts) {
      const L = LIM[t];
      if (!L) continue;
      // nunca se queda trabado · (RB M1) la prueba se juzga al TERMINAR: con sus tarjetas llegadas, a lo sumo su tiempo de generación
      const pr = L.prueba;
      if (pr && now > (pr.llego ? pr.llego + limiteDe(pr.tipo) : pr.ms + 3 * (V.limite_nada_s || 60) * 1000)) soltarPrueba(pr);
      if (L.prueba) return 'prueba';
      if (now < L.hasta) return 'espera';
      if (s && s.limite && !L.fuera && (!s.el || s.el === L.el)) {   // el aviso a la vista es de ESTE límite
        if (now - L.visible < (V.limite_cartel_s || 300) * 1000) return 'cartel';
        if (!L.viejo) { L.viejo = true; log('· Flow sigue mostrando «' + L.s + '» hace ' + minTxt(now - L.visible) + ' (cartel viejo, como el 27-10 13:30): pruebo ' + tipoTxt(t) + ' igual (intento ' + L.k + ')'); }
      }
    }
    return null;
  }
  // (0.6.1 G1, revisión H2) FRENO TOTAL: la regla es «límite de uso» = esperar y reintentar SIN mandar NADA mientras dura, y el
  // límite iba por tipo (con el de las imágenes salían videos y al revés). Con un límite abierto de CUALQUIER tipo no sale ningún
  // envío nuevo mientras corre su espera, su cartel, su envío de prueba o el espaciado (ritmo) de ese tipo antes de la prueba.
  // Al vencer: UN envío de prueba para todos y nada más hasta que termine (RB M1). null = puede salir · si no, el motivo
  function frenoLimite() {
    const tr = limiteTraba();
    if (tr) return tr;
    return limites().some((L) => ritmoTraba(L.tipo)) ? 'ritmo' : null;
  }
  function subirRitmo(tipo) {
    const R = V.limite_ritmo || {};
    const r = ritmoDe(tipo);
    const antes = r.gap;
    r.gap = Math.min((R.tope_s || 600) * 1000, r.gap ? r.gap * (R.factor || 2) : (R.inicio_s || 120) * 1000);
    r.ok = 0;
    if (r.gap !== antes) log('⏳ Flow limitó ' + tipoTxt(tipo) + ': espacio los envíos a ' + minTxt(r.gap));
  }
  function ritmoOk(tipo) {   // un envío de ese tipo salió sin límite
    const R = V.limite_ritmo || {};
    const r = ritmoDe(tipo);
    if (!r.gap || ++r.ok < (R.aflojar_tras || 3)) return;
    r.ok = 0;
    const g = r.gap / (R.factor || 2);
    r.gap = g < (R.inicio_s || 120) * 1000 ? 0 : g;
    log(r.gap ? '· Flow deja generar ' + tipoTxt(tipo) + ': espacio los envíos a ' + minTxt(r.gap) : '✓ Flow deja generar ' + tipoTxt(tipo) + ' sin límite: vuelvo al ritmo normal');
  }
  const ritmoTraba = (tipo) => { const r = ritmoDe(tipo); return r.gap && Date.now() - r.ultimo < r.gap ? r.ultimo + r.gap : 0; };
  // (0.6.1 G1, revisión RB M1) el envío de PRUEBA TERMINÓ (sus tarjetas listas, no de error de límite) · pr: la prueba COMPARTIDA
  // de todos los límites que estaban abiertos al salir. Con un aviso nuevo (o una tarjeta suya en error de límite): otra espera.
  // Si no: se cierra el límite de SU tipo y el de un tipo sin nada por mandar (antes quedaba abierto para siempre, RB
  // rb-toast-sin-pendiente); el de un tipo con algo por mandar sigue (el próximo envío es otra prueba, de a uno)
  async function finPruebaLimite(item, tipo, pr, avisoTarjeta) {
    const Ls = limites().filter((L) => L.prueba === pr);
    soltarPrueba(pr);
    if (!Ls.length) return;
    const t = tipoK(tipo);
    if (pr.aviso || avisoTarjeta) {
      const L = Ls.find((x) => x.tipo === t) || Ls[0];
      L.k++;
      L.hasta = Date.now() + esperaLimite(L.k);
      subirRitmo(L.tipo);
      await log('⏳ ' + item.id + ' salió, pero Flow volvió a decir «' + L.s + '» (' + tipoTxt(L.tipo) + '): no mando ' + NADA_TXT + ' hasta las ' + hhmmDe(L.hasta) + ' (intento ' + L.k + ')');
      await guardarLimite();
      return;
    }
    const cerrar = (L) => { LIM_ANTES[L.tipo] = { k: L.k, t0: L.t0, fin: Date.now() }; LIM[L.tipo] = null; };
    const P = Ls.some((L) => L.tipo !== t) ? ((await leer('prog')) || PROG) : PROG;   // el storage al día (PROG se refresca por vuelta)
    for (const L of Ls) {
      const lt = L.tipo;
      const dura = ' (duró ' + minTxt(Date.now() - L.t0) + ', ' + L.k + ' intento' + (L.k === 1 ? '' : 's') + ')';
      if (lt === t) {
        const r = ritmoDe(lt);
        await log('✓ Flow volvió a dejar generar ' + tipoTxt(lt) + ': ' + item.id + ' salió sin aviso de límite' + dura + ': sigo' + (r.gap ? ', espaciando ' + tipoTxt(lt) + ' a ' + minTxt(r.gap) : ' normal'));
        cerrar(L);
        ritmoOk(lt);
      } else if (!pendienteDe(lt, P)) {
        await log('✓ cierro el límite de ' + tipoTxt(lt) + dura + ': ' + item.id + ' salió sin aviso y no queda ' + (lt === 'video' ? 'ningún video' : 'ninguna imagen') + ' por mandar');
        cerrar(L);
      } else {
        await log('· ' + item.id + ' salió sin aviso de límite; el de ' + tipoTxt(lt) + ' sigue abierto: ' + (lt === 'video' ? 'el próximo video' : 'la próxima imagen') + ' lo prueba (hasta entonces, de a un envío y esperando que termine)');
      }
    }
    await guardarLimite();
  }
  // el envío NO salió por el límite (0 tarjetas a V.limite_nada_s del clic, o sus tarjetas en error de límite): vuelve a la cola
  // ESE ítem (se reenvía por la caja del prompt). eran: sus tarjetas de error (quedan en Flow, terminadas; nunca se borran)
  // (0.6.1 G1) extra: campos que se suman a prog[id] (el envío perdido, perdido_img|perdido_vid, cuando no salió nada)
  async function reencolarLimite(item, campo, g, motivo, eran, extra) {
    const now = Date.now();
    const t = tipoK(g ? g.tipo : ultimoClic && ultimoClic.tipo);
    if (!LIM[t]) notarLimite({ s: 'limite de uso', texto: motivo, tarjeta: true }, t);
    const limite = LIM[t];
    const pr = limite.prueba;   // su límite tenía una prueba en vuelo: el error la consume (como antes)
    soltarPrueba(pr);
    soltarPrueba(g ? pruebaDe(item.id, g.seq) : null);   // (0.6.1 G1, RB M1) ESTE envío era la prueba compartida (de otro límite también)
    if (pr) { limite.k++; limite.hasta = Math.max(limite.hasta, now + esperaLimite(limite.k)); subirRitmo(t); }
    for (let i = rechazadas.length - 1; i >= 0; i--) if (!rechazadas[i].isConnected) rechazadas.splice(i, 1);
    for (const R of eran || []) if (R && R.isConnected && !rechazadas.includes(R)) rechazadas.push(R);   // NUESTRAS (no son un «error nuevo»), nunca candidatas
    if (g) { ventana = ventana.filter((x) => x.seq !== g.seq); await setRun({ ventana }); }   // no cuenta para «3 rechazos de 5»
    const p = await prog(item.id);
    const cobro = /no se te ha cobrado|no se cobr|not (been )?charged/.test(norm(motivo));
    const n = (p.reintentos_limite || 0) + 1;
    // (0.6.1 F1b, revisión R1) TOPE POR ÍTEM: un ítem cuya tarjeta de error repite una frase de límite (o que nunca muestra tarjetas) se
    // reenviaba en cada ciclo —el tope de 3000 s pausa y el Seguir de Claude arranca otra vez en 60 s—, sin fin. Más de
    // V.limite_max_reintentos (10) reenvíos por límite → queda PARADO en «error» (lo reintenta Leandro / Claude; reintentar limpia el contador)
    const max = V.limite_max_reintentos || 10;
    if (n > max) {
      const m = 'Flow siguió diciendo «límite de uso» en ' + n + ' envíos de este ítem (tope ' + max + ' reenvíos por límite): lo dejo PARADO en vez de reenviarlo para siempre — cuando Flow deje generar, reintentalo (panel: tocá su fila · Claude: `reintentar ' + item.id + '`)';
      await setProg(item.id, { [campo]: null, fase: campo === 'g_vid' && p.elegida ? 'elegida' : null, estado: 'error', error: m, limite: null, reintentos_limite: n, ...(extra || {}) });
      await log('⛔ ' + item.id + ': ' + motivo.slice(0, 160) + ' → ' + m);
      await guardarLimite();
      return;
    }
    const nota = '⏳ límite de Flow' + (cobro ? ' (no se cobró)' : '') + ': lo reenvío a las ' + hhmmDe(limite.hasta) + ' (intento ' + limite.k + ')';
    await setProg(item.id, { [campo]: null, fase: campo === 'g_vid' && p.elegida ? 'elegida' : null, estado: 'pendiente', error: null, limite: nota, reintentos_limite: n, ...(extra || {}) });
    await log('↻ ' + item.id + ': ' + motivo.slice(0, 200) + ' → vuelve a la cola · ' + nota);
    await guardarLimite();
  }
  async function topeLimite() {   // V.limite_tope_s sin irse y nada más que hacer → PAUSA NORMAL (el puente puede Seguir)
    const m = 'Flow sigue con ' + limites().map((L) => '«' + L.s + '» (' + tipoTxt(L.tipo) + ') hace ' + minTxt(Date.now() - L.t0) + ' (' + L.k + ' intento' + (L.k === 1 ? '' : 's') + ')').join(' y ')
      + ': pausa normal — Seguir lo toca Claude (puente) o vos (panel)';
    sinLimites();
    LIM_ANTES.imagen = null;
    LIM_ANTES.video = null;
    await guardarMemLimite();   // (0.6.1 F1b) el Seguir que viene arranca de cero (60 s): lo que se guardó se borra también
    await setRun({ limite: null });
    pausarSuave(m, 'limite', false);
  }

  // (27-10 v2i) VISTAZO con la corrida FRENADA: cada V.vistazo_frenado_s (5 s) se MIRA la grilla —sin tocar nada— de lo que
  // había salido y se dice (cuando cambia) en el registro y en run.vistazo (`estado`, panel):
  // «X: en Flow salieron 3 de 3 (las tomo al seguir)» · «no salió nada» · «⚠ no sé (…)». Termina con el próximo Seguir.
  let vistazoT = null;
  const vistazoUltimo = new Map();
  function pararVistazo() {
    if (vistazoT) clearInterval(vistazoT);
    vistazoT = null;
    vistazoUltimo.clear();
  }
  function empezarVistazo() {
    pararVistazo();
    vistazoT = setInterval(() => { vistazo().catch(() => {}); }, (V.vistazo_frenado_s || 5) * 1000);
    vistazo().catch(() => {});
  }
  function vistazoDe(it, p, v) {
    const m = MEM.get(it.id + ':' + v.tipo);
    const g = p[v.tipo === 'imagen' ? 'g_img' : 'g_vid'] || {};
    const n = g.pedidas || g.n || v.n;
    if (!m || !m.snapOk) return '⚠ no sé (no tengo sus tarjetas en memoria: ¿se recargó la pestaña?)';
    const ts = tiles();
    if (g.llegada) {
      const lig = ts.filter((x) => m.anclas.some((A) => A.isConnected && ligado(A, x.root)));
      const fin = lig.filter(esFinal).length;
      const curso = lig.filter((x) => x.clase === 'curso').length;
      const err = lig.filter((x) => x.clase === 'error').length;
      if (!lig.length) return '⚠ no sé (sus tarjetas ya no se ven en la grilla)';
      if (!curso && !err) return 'en Flow salieron ' + fin + ' de ' + n + ' (las tomo al seguir)';
      if (!curso) return 'en Flow salieron ' + fin + ' de ' + n + ' y ' + err + ' con error (lo veo al seguir)';
      return 'en Flow se está generando (' + fin + ' de ' + n + ' listas por ahora)';
    }
    const ajenas = anclasAjenas(it.id, v.tipo);
    const nuevas = ts.filter((x) => !m.snap.has(x.root) && !ajenas.some((A) => ligado(A, x.root))).length;
    if (nuevas) return '⚠ no sé (hay ' + nuevas + ' tarjeta(s) nueva(s) que no confirmé como suyas: mirá Flow)';
    // (0.6.1 F2b) «no salió nada» usa el MISMO detector que no vio las tarjetas: si es ciego no vale. Control: (a) de las tarjetas
    // que había al enviar (g.snapKeys, claves firmes) tiene que ver alguna (grilla ilegible, scroll, selector roto → «no sé») y
    // (b) ningún nodo de antes puede mostrar ahora otra cosa (celda reciclada: lo nuevo podría estar ahí, fuera de m.snap)
    const antes = Array.isArray(g.snapKeys) ? g.snapKeys : [];
    if (antes.length && !ts.some((x) => antes.includes(x.key))) return '⚠ no sé (ya no veo ninguna de las ' + antes.length + ' tarjetas que había al enviar: ¿la grilla cambió o no la leo bien? mirá Flow)';
    const cambiadas = ts.filter((x) => m.snap.has(x.root) && !ajenas.some((A) => ligado(A, x.root)) && ((claveFirme(x.key) && !antes.includes(x.key)) || (x.clase === 'curso' && !(m.cursoFoto || []).includes(x.root)))).length;
    if (cambiadas) return '⚠ no sé (' + cambiadas + ' tarjeta(s) de antes ahora muestran otra cosa: mirá Flow)';
    return v.ms && Date.now() - v.ms > 60e3 ? 'no salió nada (ninguna tarjeta nueva desde el clic de las ' + CF.hhmm(v.desde) + ')' : '⚠ no sé (todavía no aparece ninguna tarjeta)';
  }
  async function vistazo() {
    if (corriendo) return pararVistazo();
    const P = (await leer('prog')) || {};
    const out = {};
    let cambio = false;
    for (const it of ITEMS) {
      const p = P[it.id] || {};
      const v = CF.vueloDe(p);
      if (!v) continue;
      const t = vistazoDe(it, p, v);
      out[it.id] = t;
      if (vistazoUltimo.get(it.id) !== t) { vistazoUltimo.set(it.id, t); cambio = true; await log('👁 ' + it.id + ': ' + t); }
    }
    if (corriendo) return pararVistazo();
    if (cambio) await setRun({ vistazo: { t: hora(), items: out } });
    const ids = Object.keys(out);
    if (!ids.length || ids.every((id) => /^en Flow salieron /.test(out[id]))) pararVistazo();   // ya no va a cambiar: queda lo último
  }

  // (27-10 v2m) DUDOSO desde el PUENTE (Claude). `alternar` = SALTEAR (el 1.er toque del panel) · `reintentar` = REENVIAR (el
  // 2.º toque) SÓLO si una MIRADA A DEMANDA a Flow —la misma lectura de tarjetas del vistazo de la corrida frenada, hecha al
  // recibir la orden: en «espera» el vistazo no corre— dice con certeza «no salió nada». «Salieron» → se toman (no se
  // reenvía); «no sé» → rechazo con ese motivo. Con un desafío o un costo (freno de cuenta, o la señal a la vista) no se toca.
  async function trabaCuentaDudoso() {
    if (alarma) return 'un FRENO DE CUENTA (' + String(alarma.motivo || '').replace(/^FRENO DE CUENTA: /, '').split(' — ')[0] + ')';
    const fc = await leer('frenoCuenta');
    if (fc) return 'un FRENO DE CUENTA (' + fc.motivo + ')';
    const sc = señalCuenta();
    return sc ? 'un desafío o aviso de cuenta a la vista (' + sc.motivo + ')' : null;
  }
  function miradaDudoso(it, dg) {   // → {que: 'nada' | 'salieron' | 'no_se', texto} · sólo mira
    const g = dg && dg.g;
    if (!g || !g.clic) return { que: 'no_se', texto: '⚠ no sé (no tengo anotado su envío)' };
    const tipo = g.tipo || (dg.campo === 'g_img' ? 'imagen' : 'video');
    const v = { tipo, n: g.pedidas || g.n, desde: g.clic, ms: g.clicMs };
    const t = vistazoDe(it, { [tipo === 'imagen' ? 'g_img' : 'g_vid']: g }, v);
    return { que: /^no salió nada/.test(t) ? 'nada' : /^en Flow salieron /.test(t) ? 'salieron' : 'no_se', texto: t };
  }
  async function reintentarPuente(c) {
    if (c.origen === 'panel' || c.fallados) return CF.reintentar(S, c);
    const [cola, P] = [(await leer('cola')) || { items: [] }, (await leer('prog')) || {}];
    const pedidos = Array.isArray(c.items) ? c.items : [];
    const dud = pedidos.filter((id) => CF.dudosoG(P[id]));
    const no = [];
    // un dudoso cuyas tarjetas ya aparecieron y son suyas (la corrida las tomó): salieron → se toman, no se reenvía
    for (const id of pedidos) {
      const g = (P[id] || {}).g_vid && !(P[id] || {}).g_vid.completo ? P[id].g_vid : (P[id] || {}).g_img;
      if (!dud.includes(id) && g && g.llegada && !g.completo && /-tarde$/.test(g.atrib || '')) no.push(id + ' (en Flow salieron y son suyas: las tomo; no lo reenvío)');
    }
    if (!dud.length) {
      const resto0 = pedidos.filter((id) => !no.some((x) => x.startsWith(id + ' ')));
      if (!resto0.length && no.length) return { ok: false, error: no.join(' · '), reintentar: [], no };
      const r = await CF.reintentar(S, { ...c, items: resto0 });
      return { ...r, no: no.concat(r.no || []) };
    }
    const traba = await trabaCuentaDudoso();
    const mirados = [];
    const miradas = {};
    for (const id of dud) {
      const it = cola.items.find((i) => i.id === id) || { id };
      if (traba) { no.push(id + ' (dudoso con ' + traba + ': no lo toco; sigue Leandro, desde el panel)'); continue; }
      const m = miradaDudoso(it, CF.dudosoG(P[id]));
      miradas[id] = m.texto;
      if (m.que === 'nada') { mirados.push(id); await log('Dudoso ' + id + ' reenviado (Claude, puente): miré Flow: ' + m.texto); continue; }
      const motivo = m.que === 'salieron' ? m.texto : m.texto + (corriendo ? '' : ' — si son suyas, las tomo al seguir');
      no.push(id + ' (dudoso, no lo reenvío: ' + motivo + ')');
      await log('Dudoso ' + id + ': no lo reenvío (Claude, puente): ' + motivo);
    }
    const resto = pedidos.filter((id) => mirados.includes(id) || (!dud.includes(id) && !no.some((x) => x.startsWith(id + ' '))));
    const r = resto.length ? await CF.reintentar(S, { items: resto, todo: !!c.todo, origen: c.origen }, mirados) : { ok: true, reintentar: [], no: [] };
    const out = { ...r, no: no.concat(r.no || []), miradas };
    if (!(out.reintentar || []).length && no.length) return { ...out, ok: false, error: no.join(' · ') };
    return out;
  }
  async function alternarPuente(id, origen) {
    const p = (await leer('prog')) || {};
    const dg = origen !== 'panel' && !['saltear', 'salteado'].includes((p[id] || {}).estado) ? CF.dudosoG(p[id]) : null;
    if (dg) {
      const traba = await trabaCuentaDudoso();
      if (traba) return { ok: false, error: id + ': dudoso con ' + traba + ': no lo toco; sigue Leandro, desde el panel' };
    }
    const r = await alternar(id, origen);
    if (r && r.ok && r.era_dudoso && origen !== 'panel') await log('Dudoso ' + id + ' salteado (Claude, puente)');
    return r;
  }

  // ------------------------------------------------------------------ órdenes del panel y del puente
  function frenar(motivo) {
    parar = motivo;
    pausa = null;
    if (mano) mano.rej(new Stop(motivo));
  }
  async function puedoArrancar(origen) {
    const cola = await leer('cola');
    if (!cola || !Array.isArray(cola.items) || !cola.items.length) return 'Cargá una lista primero';
    if (!rx(X.url_proyecto_regex || SEL.url_proyecto_regex).test(location.origin + location.pathname)) return 'Abrí un proyecto de Flow en esta pestaña';
    const run0 = (await leer('run')) || {};
    if (run0.tabId && run0.tabId !== TAB && CF.ACTIVOS.includes(run0.estado) && Date.now() - (run0.vivo || 0) < 90e3) return 'Ya corre en otra pestaña de Flow';
    // SEGUIR sólo en el MISMO proyecto de Flow: las tarjetas de lo que ya salió viven allá
    const aqui = location.origin + location.pathname;
    if (run0.proyecto && run0.proyecto !== aqui) {
      const P = (await leer('prog')) || {};
      if (Object.values(P).some((p) => p && (p.g_img || p.g_vid || p.t_inicio))) return 'Esta lista corre en OTRO proyecto de Flow (…' + run0.proyecto.slice(-12) + '): abrí ese. Para usar este, cargala de nuevo';
    }
    // (0.6.1 F2a) con una PIEZA elegida (`--pieza`, por `cola` o por `ajustes`) lo de las otras piezas queda fuera de ITEMS: ni hayDudoso ni
    // gruposActivos lo ven. (1) Lo que resuelve Leandro en otra pieza (rechazo, dudoso, envío sin terminar) frena el Empezar/Seguir del
    // PUENTE como el `reemplazar`; el panel (Leandro, mirando) no. (2) Aviso en el registro si esta pieza sale en el proyecto de otra.
    const filtro = ((await leer('cfg')) || {}).filtroPieza || '';
    if (filtro) {
      const P = (await leer('prog')) || {};
      const fuera = cola.items.filter((it) => it.pieza !== filtro && P[it.id]);
      const malos = origen !== 'panel' ? fuera.filter((it) => CF.resueltoDeLeandro(P[it.id])) : [];
      if (malos.length) {
        return 'Hay rechazados/dudosos o envíos sin terminar en otra pieza (' + malos.slice(0, 4).map((it) => it.id + ': ' + (P[it.id].rechazo ? 'rechazado' : P[it.id].estado === 'dudoso' ? 'dudoso' : CF.sinCompletar(P[it.id]))).join(' · ') + (malos.length > 4 ? '…' : '') + '): los resuelve Leandro desde el panel antes de pasar a ' + filtro;
      }
      const salio = (it) => { const x = P[it.id]; return !!x && !!(x.g_img || x.g_vid || x.t_inicio); };
      const antes = [...new Set(fuera.filter((it) => it.pieza && salio(it)).map((it) => it.pieza))];
      if (antes.length && run0.proyecto === aqui && !cola.items.some((it) => it.pieza === filtro && salio(it))) {
        await log('⚠ ' + filtro + ' va a salir en el MISMO proyecto de Flow donde ya salió ' + antes.join(', ') + ' (…' + aqui.slice(-12) + '). Para otro proyecto: abrilo y cargá la lista con --reemplazar');
      }
    }
    return null;
  }
  // un freno que levanta SÓLO Leandro: el Seguir del puente se rechaza. (27-10 v2j) Quedan: freno de cuenta (desafío de Google,
  // costo ≠ 0 o sin texto de costo, cuenta suspendida, créditos), rechazos de políticas, la Pausa del panel, la depuración
  // cancelada y el aviso que suena a cuenta. Ya NO: recarga/corte, cambio de página, error desconocido, límite de uso.
  async function trabaSoloPanel() {
    if (alarma) return alarma.motivo;   // H15: el freno en memoria vale aunque el storage no lo tenga (el S.set de dispararCuenta no se espera)
    const { frenoCuenta, run = {} } = await S.get(['frenoCuenta', 'run']);
    if (frenoCuenta) return frenoCuenta.motivo + (frenoCuenta.texto ? ' — «' + String(frenoCuenta.texto).slice(0, 120) + '»' : '');
    if (run.soloPanel) return run.soloPanel;
    if (pausa && pausa.soloPanel) return pausa.motivo;
    return null;
  }
  const enCola = (fn) => new Promise((res) => PEDIDOS.push({ fn, res }));
  // clic en un ítem (CF.alternar). Sus tarjetas viejas siguen en MEM como «ajenas»: así nadie las toma por nuevas.
  const alternar = (id, origen) => CF.alternar(S, id, origen);
  async function orden(c) {
    if (!SEL) return { ok: false, error: 'La extensión no cargó: recargá la pestaña' };
    switch (c.tipo) {
      case 'empezar':
      case 'seguir': {
        if (!listo) return { ok: false, error: 'Cola Flow está revisando la corrida anterior: probá de nuevo en un momento' };
        const traba = await trabaSoloPanel();
        if (traba && c.origen !== 'panel') return { ok: false, error: 'Frenó por: ' + traba + '. Sólo Leandro puede seguir, desde el panel (después de mirar Flow)' };
        // (27-10 v2p, coordinador) un desafío / «actividad inusual» / aviso de cuenta A LA VISTA = sólo Leandro, aunque el freno de
        // cuenta todavía no esté anotado (mismo criterio que el dudoso: trabaCuentaDudoso mira la pantalla)
        const vista = !traba && c.origen !== 'panel' ? await trabaCuentaDudoso() : null;
        if (vista) return { ok: false, error: 'Flow muestra ' + vista + '. Sólo Leandro sigue, desde el panel (después de mirar Flow)' };
        // (27-10 v2j, Leandro) la corrida cortada (recarga, Chrome reiniciado, pestaña nueva) la puede seguir Claude por el puente (antes: sólo Leandro)
        // con un LÍMITE en curso la corrida ya espera sola: el Seguir del puente no fuerza nada; el del panel prueba ya
        // (27-10 v2o) SÓLO sin traba: con un freno de cuenta desmontándose, el Seguir del panel no es «probá el límite ya»
        // (antes devolvía ok y el freno quedaba puesto: el Seguir de Leandro se perdía)
        // (0.6.1 G1, triaje rev2c) SÓLO con la corrida viva: si se está desmontando (Frenar, Stop, terminó), el Empezar/Seguir caía acá,
        // devolvía ok sin arrancar nada (quedaba FRENADA) y el del panel adelantaba la espera (hasta = ahora, guardado en limMem) → el
        // próximo Empezar mandaba la prueba en plena espera. Ahora espera a que termine de frenar (abajo) y arranca como una corrida parada
        if (!traba && corriendo && !cerrando && !parar && !alarma && limites().length && !pausa && !mano) {
          if (c.origen !== 'panel') return { ok: true, nota: msgLimites() + ' — ya espero sola: no hace falta Seguir' };
          for (const L of limites()) { L.hasta = Date.now(); L.visible = 0; }
          await log('· Seguir del panel con el límite: pruebo ya (' + limites().map((L) => tipoTxt(L.tipo) + ', intento ' + L.k).join(' · ') + ')');
          return { ok: true };
        }
        // (lente pausa) un freno que está terminando de desmontarse (Frenar / freno de cuenta) no se «sigue» a mitad de camino: borraría el freno y la corrida igual terminaría frenada
        // → se ESPERA a que termine de frenar (unos cientos de ms) y recién entonces se sigue como una corrida parada
        if (corriendo && (alarma || parar || cerrando)) {   // (0.6.1 G1) + cerrando: terminó o frenó por un Stop sin `parar`
          for (let i = 0; i < 100 && corriendo; i++) await raw(50);
          if (corriendo) return { ok: false, error: 'Está terminando de frenar: probá de nuevo en un momento' };
        }
        // (lente pausa) si no puede arrancar (otro proyecto, otra pestaña, sin lista) el Seguir FALLA sin tocar nada: el freno de cuenta sigue puesto
        if (!corriendo) {
          const no = await puedoArrancar(c.origen);
          if (no) return { ok: false, error: no };
        }
        if (traba) {
          // (27-10 v2j) la espera del toast de la v2i ya no hace falta: el límite no frena; un DESAFÍO todavía a la vista vuelve a frenar
          await S.remove('frenoCuenta');
          // Leandro miró: la cuenta de rechazos arranca de cero. (lente pausa) también tras una recarga: la ventana vive en el storage y la traba ya no dice «rechazos»
          const vSt = ((await leer('run')) || {}).ventana || [];
          const porRechazos = /rechazos/.test(traba) || vSt.filter((x) => x.rechazo).length >= rechazosCfg()[0];
          if (porRechazos) ventana = (corriendo ? ventana : vSt).filter((x) => !x.listo && !x.rechazo);
          await setRun(porRechazos ? { soloPanel: null, ventana } : { soloPanel: null });
          await log('Seguir desde el panel tras: ' + traba);
          alarma = null;
          if (pausa) pausa.soloPanel = false;
        }
        if (!corriendo) {
          principal().catch(silencio);   // (0.6.0 v2l) huérfano a mitad de la corrida: su catch/finally ya no tiene storage
          return { ok: true };
        }
        if (mano) { pausa = null; levantadas++; mano.res(); return { ok: true }; }
        if (pausa) { pausa = null; levantadas++; setRun({ estado: msgEspera ? 'espera' : 'corriendo', msg: msgEspera, soloPanel: null }); log('Sigue (pausa levantada)'); }
        return { ok: true };
      }
      case 'pausa':   // PAUSA SUAVE: no manda nada nuevo; lo que ya genera termina y se baja
        if (corriendo) {
          // (lente pausa) la pausa que pide Leandro desde el panel la levanta SÓLO él; la que pide el puente, el puente
          const delPanel = c.origen === 'panel';
          pausa = { auto: false, motivo: 'En pausa (pedida): no mando nada nuevo; lo que ya genera termina y se baja', soloPanel: !!(delPanel || (pausa && pausa.soloPanel)) };
          if (mano) mano.rej(new Aplazar('pausa'));
          setRun({ estado: 'pausa', msg: pausa.motivo, ...(delPanel ? { soloPanel: 'Pausaste vos desde el panel: seguí vos (tocá Seguir)' } : {}) });
          log('Pausa pedida');
          logEnFlow('pausa');   // (27-10 v2i)
        }
        return { ok: true };
      case 'frenar':
        if (corriendo) frenar('Frenada');
        else setRun({ estado: 'frenado', msg: '' });
        return { ok: true };
      case 'elegir': {
        const ops = (await leer('opciones')) || {};
        const it = (ops.items || []).find((o) => o.id === c.item) || (!c.item && (ops.items || []).length === 1 ? ops.items[0] : null);
        if (!it) return { ok: false, error: (c.item || '?') + ' no espera elección' };
        const n = Math.round(Number(c.n));
        if (!(n >= 1 && n <= it.n)) return { ok: false, error: 'número 1 a ' + it.n };
        ELECCION.set(it.id, n);
        if (c.de_leandro && c.origen !== 'panel') ELECCION_DE.set(it.id, 'Leandro, por chat'); else ELECCION_DE.delete(it.id);
        return { ok: true, item: it.id, n };
      }
      // (lente nombres) rehacer/alternar borra la elección pendiente del ítem (al recibir la orden Y al aplicarla): un número elegido con la lista VIEJA no se aplica a las imágenes nuevas
      case 'reintentar': {
        const sinEl = () => { for (const id of c.fallados ? [...ELECCION.keys()] : c.items || []) ELECCION.delete(id); };
        sinEl();
        return corriendo ? enCola(() => { sinEl(); return reintentarPuente(c); }) : reintentarPuente(c);
      }
      case 'alternar':
        ELECCION.delete(c.item);
        return corriendo ? enCola(() => { ELECCION.delete(c.item); return alternarPuente(c.item, c.origen); }) : alternarPuente(c.item, c.origen);
      case 'ping':
        return { ok: true, corriendo, url: location.href };
      // (27-10 v2g) lo que sólo esta pestaña sabe (en memoria): ¿se puede recargar / subir ahora?
      case 'ocupado': {
        const m = [];
        if (alarma) m.push('freno de cuenta puesto: lo levanta Leandro, desde el panel');
        if (ocupadoEn) m.push(ocupadoEn);
        if (corriendo) {
          if (!pausa) m.push('la corrida está corriendo (pausala y esperá a que termine lo que genera)');
          if (enEnvio) m.push('preparando un envío');
          if (mano) m.push('espera tu mano: ' + String(msgEspera || '').slice(0, 80));
          const v = gruposActivos().filter((a) => a.g.clic && !a.g.completo);
          if (v.length) m.push('generándose o dudoso: ' + v.map((a) => CF.etiqueta(a.item)).join(', '));
          if (gruposActivos().some((a) => a.campo === 'g_vid' && a.g.completo && !a.p.vid_bajado && !parado(a.p))) m.push(CFG.bajarVideos ? 'hay videos listos para bajar' : 'hay videos listos (los anoto en Flow)');
        }
        return { ok: true, corriendo, motivos: m };
      }
      // (27-10 v2g) subir una imagen del disco al proyecto (puente_flow.py subir): SÓLO sin nada en vuelo y en un proyecto
      case 'subir': {
        if (alarma || (await leer('frenoCuenta'))) return { ok: false, error: 'Freno de cuenta puesto: no subo nada (sigue Leandro, desde el panel)' };
        if (corriendo && (!pausa || enEnvio || mano || ocupadoEn || gruposActivos().some((a) => a.g.clic && !a.g.completo))) return { ok: false, error: 'La corrida tiene algo en vuelo: pausala y esperá a que termine lo que genera' };
        if (ocupadoEn) return { ok: false, error: 'Ya estoy ' + ocupadoEn };
        if (!rx(X.url_proyecto_regex || SEL.url_proyecto_regex).test(proyecto())) return { ok: false, error: 'Abrí un proyecto de Flow en esta pestaña' };
        if (!c.b64) return { ok: false, error: 'sin archivo' };
        // (27-10 v2h) sin corrida, `parar` es el resto de un Frenar viejo («Poné el producto» → Frenar → `subir` fallaba con
        // «Frenada»): se limpia como al empezar una corrida; un Frenar DURANTE esta subida la sigue cortando
        if (!corriendo) parar = null;
        const t0 = Date.now();
        ocupadoEn = 'subiendo ' + (c.nombre || 'una imagen');
        try {
          const r = await soltarYEsperar({ nombre: c.nombre || 'imagen.png', mime: c.mime, b64: c.b64 }, { corrida: false, nombre: c.nombre });
          if (r.error) { await log('✗ subir ' + c.nombre + ': ' + r.error); return { ok: false, error: r.error }; }
          const ref = { key: r.t.key, srcH: r.t.srcH, titulo: tituloTarjeta(r.t.tile) || String(c.nombre || '').replace(/\.[^.]+$/, ''), porNombre: r.porNombre };
          if (X.producto_nombre && norm(String(c.nombre || '').replace(/\.[^.]+$/, '')) === norm(X.producto_nombre)) {
            const m = (await leer('productoSubido')) || {};
            m[proyecto()] = { ref, t: Date.now(), subiendo: null };
            await S.set({ productoSubido: m });
          }
          await log('· subida ' + c.nombre + ' (' + (r.porNombre ? 'por su nombre' : 'la única imagen nueva') + ')');
          return { ok: true, titulo: ref.titulo, por_nombre: r.porNombre, segundos: Math.round((Date.now() - t0) / 1000) };
        } catch (e) {
          return { ok: false, error: String((e && e.message) || e) };
        } finally { ocupadoEn = ''; }
      }
      default:
        return { ok: false, error: 'orden desconocida' };
    }
  }
  chrome.runtime.onMessage.addListener((msg, sender, responder) => {
    if (!msg) return false;
    if (msg.type === 'depuracion_cancelada') {
      if (corriendo) {
        frenar('Cancelaste la depuración: frené');
        setRun({ soloPanel: 'Cancelaste la depuración de Chrome: seguí vos desde el panel' });   // (lente pausa) lo cancelaste vos: el puente no lo re-arranca
      }
      return false;
    }
    if (msg.type === 'cuenta_ya') {   // (lente cuenta) el SW está por apretar un clic real: ¿entró un aviso de cuenta mientras esperaba?
      try { cuentaYa(); responder({ ok: true }); } catch (e) { responder({ ok: true, freno: true }); }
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
      aLaVez: [1, 2, 3].includes(c.aLaVez) ? c.aLaVez : V.a_la_vez || 3,
      producto: c.producto || 'auto',
      avisos: c.avisos !== undefined ? c.avisos : V.avisos !== false,
      bajarVideos: c.bajarVideos === true,   // (0.6.1 v2q) APAGADO por defecto: los videos los baja Leandro
    };
  }

  async function frenoSiVuelveDeGoogle(como) {
    const ref = document.referrer || '';
    const nav = (performance.getEntriesByType && performance.getEntriesByType('navigation')[0]) || null;
    if ((!nav || nav.type === 'navigate') && /^https?:\/\/(accounts\.google\.[a-z.]+\/|(www\.)?google\.[a-z.]+\/sorry)/i.test(ref)) {
      const quien = ref.split(/[?#]/)[0].slice(0, 120);
      await S.set({ frenoCuenta: { motivo: 'la pestaña volvió de una página de Google (¿pide verificar tu cuenta?)', texto: como + ' viniendo de ' + quien, t: hora(), item: null } });
      await log('⛔ ' + como + ' viniendo de ' + quien + ' · freno de cuenta hasta que sigas vos desde el panel');
    }
  }
  async function iniciar() {
    const r = await bg({ type: 'selectores' });
    if (!r.ok) { console.warn('Cola Flow: sin selectores', r.error); return; }
    SEL = r.data;
    X = SEL.ext || {};
    V = SEL.v2 || {};
    T = SEL.tiempos || {};
    N = X.variantes || 3;
    TAB = (await bg({ type: 'quien' })).tabId || null;
    aplicarCfg(await leer('cfg'));
    chrome.storage.onChanged.addListener((ch, area) => { if (area === 'local' && ch.cfg) aplicarCfg(ch.cfg.newValue); });
    const run = await leer('run');
    // SEGUIR tras recargar la pestaña o cerrar Chrome/la PC: la corrida queda EN PAUSA (no arranca sola) y «Seguir»
    // retoma donde quedó; lo que tenía el clic hecho y no se vio llegar queda dudoso (nunca se reenvía)
    // (26-10 v2d, H3: también si la pestaña volvió en OTRA ruta de Flow —la home tras un login—: al entrar después al proyecto no debe seguir sola)
    if (run && CF.ACTIVOS.includes(run.estado) && (run.tabId === TAB || !CF.vivo(run))) {
      const como = run.tabId === TAB ? 'Se recargó la pestaña' : 'Se cortó (¿se cerró Chrome?)';
      // 26-10 v2d (H3): la pestaña pudo irse a «Verificá que sos vos» de Google y volver: no sé qué pasó → sigue SÓLO Leandro, desde el panel
      // (27-10 v2j, Leandro) ya no es sólo panel: Claude puede Seguir por el puente (antes mira con `estado`)
      await setRun({ estado: 'pausa', tabId: TAB, mano: false, msg: como + ': Seguir (Claude por el puente o vos en el panel) y retomo donde quedó (no reenvío nada)' + (await textoMemLimite()), limite: null });
      await log(como + ' · en pausa hasta Seguir');
      await logEnFlow('frenada');   // (27-10 v2i) hasta Seguir no se mira nada: lo que genera se toma al seguir
      // corrida viva cortada Y la pestaña llega de una página de Google (accounts / «sorry») → freno de CUENTA (rojo, con el motivo)
      // (un F5 conserva el referrer de la 1.ª carga: sólo cuenta una navegación nueva, no 'reload' ni 'back_forward')
      await frenoSiVuelveDeGoogle(como);
    } else if (run && run.estado === 'frenado') {   // (lente cuenta) también la corrida FRENADA (Frenar, error): si la pestaña vuelve de Google, el puente no la arranca
      await frenoSiVuelveDeGoogle('Corrida frenada: pestaña nueva');
    }
    // (27-10 v2j) un freno de la 0.4.x por un LÍMITE de uso (hoy espera, no freno) se saca al cargar: así Claude puede Seguir
    const fcv = await leer('frenoCuenta');
    const tfc = fcv && fcv.texto ? norm(fcv.texto) : '';
    if (tfc && SEN_LIMITE().length && conocida(tfc, SEN_LIMITE().concat(SEN_LIMITE_PAGINA())) && !conocida(tfc, SEN_CUENTA()) && !/puntos|recaptcha|costo|google/.test(norm(fcv.motivo || ''))) {
      await S.remove('frenoCuenta');
      await log('· el freno viejo «' + String(fcv.texto).slice(0, 120) + '» era un LÍMITE de Flow: desde la 0.5.0 es una espera, no un freno (lo saqué; Seguir: Claude o vos)');
    }
    // el puente: la pestaña despierta al service worker cada pocos segundos (así consulta al puente)
    const tick = setInterval(() => {
      try { chrome.runtime.sendMessage({ type: 'tick' }, () => void chrome.runtime.lastError); } catch (e) { clearInterval(tick); }
    }, 1000 * ((V.puente && V.puente.tick_s) || 3));
  }
  iniciar().finally(() => { listo = true; });

  // (0.6.0 v2l) LECTORES sin efectos para mirar.js (el otro content script; mismo mundo aislado, la página no los ve):
  // los MISMOS que usa la cola (tarjetas, avisos, desafío, costo), así `puente_flow.py mirar` ve lo que ve la extensión
  const dueñoDe = (root) => { for (const [k, m] of MEM) for (const A of m.anclas) if (A.isConnected && (A === root || A.contains(root) || root.contains(A))) return k; return null; };
  window.ColaFlowLeer = Object.freeze({
    listo: () => !!SEL && !huerfano, sel: () => SEL, corriendo: () => corriendo, huerfano: () => huerfano || esHuerfano(),
    tiles, textosAviso, señalCuenta, señalAviso: typeof señalAviso === 'function' ? señalAviso : null, hayDesafio, costos,
    textoSuelto, tituloTarjeta, esFavorito, enComposer, dueñoDe, txt, vis, norm,
  });
})();
