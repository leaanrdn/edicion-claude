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
  let PASO_ID = null;         // (0.7.2.20) el ítem del paso que corre ahora (el que puede pedir la mano): `alternar` de ESE ítem la resuelve ya
  let urlInicio = '';
  let escala = 1;
  let latido = null;
  let msPausa = 0;            // ms en pausa o esperando la mano (no cuentan para los tiempos de espera)
  let grillaInestable = false;
  let SEQ = 0;
  let SUBIDA_T = null;        // sello de la foto del sujeto subida en el panel (UGC IA), leída al arrancar
  // (0.7.1 parte B, 03-11) CUENTAS · SALDO · MODELO MÁS BARATO
  let NV = 1;                 // variantes por envío de VIDEO (Leandro 03-11: video ×1; ext.variantes_video). Imágenes: N
  let CUENTA = null;          // email de la cuenta de la pestaña (aria-label de «Cuenta de Google»), leído al arrancar
  let CTAS = {};              // espejo de storage 'cuentas': email → {saldo, unidad, renueva, renueva_txt, idioma, t_saldo, n, …}
  let rotar = null;           // {costo, tipo, id, motivo}: el saldo (o el límite, T3) de esta cuenta no alcanza → en un punto limpio, la próxima cuenta
  // (0.7.2 T3) MÁQUINA BLOQUEO (BRIEF §2.4): 'inusual@cuenta' / 'limite:imagen|video@cuenta' → {clave, clase, tipo, cuenta,
  // fase: 'corto'|'enfriando'|'pausa', k, e, hasta, texto, item, sonda: {id, seq, ms}|null, golpes: ['id#seq'], t0}. Se guarda en storage 'bloqMem'
  const BLOQ = new Map();
  // (0.7.2.14 G, coordinador 06-11) PRUDENCIA al PRIMER «actividad inusual» (cualquier cuenta): FRENO TOTAL (V.inusual_freno_total,
  // por defecto true; false = la máquina T3 para el inusual: 3 cortos con sonda + 3 enfriadas). INU_RUN = {ms, t, cuenta, permiso}: hubo
  // un inusual con el freno total (storage 'inuRun', vale V.inusual_cuenta_olvido_s): NINGÚN cambio de cuenta solo; cada uno lo
  // autoriza un Seguir (permiso) y lo consume
  // (0.7.2.15, Leandro 06-11 «Freno + 2 h» · «También Claude») la ventana es de 2 h (inusual_cuenta_olvido_s 7200, antes 6 h) y el
  // Seguir de CLAUDE por el puente también destraba el freno y autoriza el cambio de cuenta (antes: sólo el panel). Claude le avisa a
  // Leandro ANTES de mandarlo: INU_RUN.espera = 'freno' | 'cuenta' mientras esa pausa espera un Seguir; el puente lo ve
  // (foto.inusual) y puente_flow.py pide `seguir --avisado`. INU_RUN.permiso = 'panel' | 'puente' (de quién fue el Seguir)
  let INU_RUN = null;
  const inuFreno = () => V.inusual_freno_total !== false;
  // (0.7.2.14 A, coordinador 06-11) con la pestaña de Flow OCULTA (Chrome minimizado, otra pestaña al frente) no sale NADA nuevo:
  // V.mandar_oculta true = como 0.7.2.13 (manda igual). ret: esta vez ya se dijo (UNA línea por vez oculta) · vuelta: cuántas veces
  // volvió a la vista con algo retenido (despierta la espera de la vuelta principal: sigue sola, sin Seguir)
  const OCULTA = { ret: false, vuelta: 0 };
  const retenerOculta = () => !!document.hidden && V.mandar_oculta !== true;
  const MSG_OCULTA = '⏸ Chrome minimizado / pestaña de Flow detrás: no mando nada nuevo hasta que la mires';
  let LIMV = null;            // el último aviso de LÍMITE que se vio en la página {ms, s, texto, el}
  // (0.7.2 T5 · 0.6.1 F1a R1) un aviso de límite con el que un envío nuestro SALIÓ (llegaron sus tarjetas) quedó DESMENTIDO: no
  // rechaza a un envío que se mandó DESPUÉS de verlo (un video lento con el cartel viejo de las imágenes no es «límite»). Un aviso
  // que Flow muestra de nuevo tras el clic es otro elemento: ése sí cuenta
  const LIM_VISTO = new WeakMap();   // aviso de límite → ms de la 1.ª vez que se vio
  const LIM_OK = new WeakSet();      // avisos de límite desmentidos por un envío que salió con ellos a la vista
  const limViejoOk = (el, desde) => !!el && LIM_OK.has(el) && (LIM_VISTO.get(el) || Infinity) < desde;
  let INUV = null;            // el último aviso de ACTIVIDAD INUSUAL que se vio en la página {ms, s, texto}
  const INU_VISTOS = new WeakSet();   // los avisos inusuales de página que ya golpearon la máquina (uno por elemento)
  let modeloElegido = null;   // el modelo de video que eligió elegirVideo para ESTE envío (el más barato que cumple)
  const COSTOS = new Map();   // `${email}|${modelo}|${res}|${dur}` → costo LEÍDO en esta corrida (nunca uno fijo)
  let costoAdentro = false;   // el texto de costo vive dentro del panel de ajustes (es-419): leerCosto va directo al panel
  // (13-11, Leandro 23:10) MEMORIA DE LA CAJA: lo que la extensión DEJÓ puesto en el panel de ajustes al cerrarlo (cajaCerrar)
  // {donde, grupos, modelo, chips, resumen, costo}; null = no se sabe (revisión entera). Ver cajaSabe / planCaja (antes de prepararModo)
  let CAJA = null;
  let costoFuera = false;     // (13-11) el costo ya se leyó con el panel cerrado: cajaCerrar no lo lee adentro
  // (0.7.1 ronda 2, §12.3: Leandro «dale») la opción que ESTA pestaña eligió para el ítem que está armando ({id, costo}): con
  // eso control.js acepta un costo ≠ 0 a la vista si es ÉSE (f5 / enfocar / recargar). Una imagen lo borra (cuesta 0 o frena)
  let enCompositor = null;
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
  class PorNada extends Corte {}     // (0.7.2 T2) IMAGEN: el clic salió y en Flow no apareció NADA (la mirada de `reintentar`): se reenvía sola, UNA vez
  class Repreparar extends Error {}  // justo antes del clic la petición no es la del ítem: se prepara de nuevo (1 vez)
  class Salteo extends Error {}      // el ítem no se puede correr: «inválido» y la lista sigue
  class Rotar extends Aplazar {}     // (0.7.1) el saldo no alcanza: el ítem vuelve tal cual y se cambia de cuenta en un punto limpio
  class Bloqueo extends Corte {}     // (0.7.2 T3) el clic salió, Flow avisó ACTIVIDAD INUSUAL y no apareció nada: el ítem vuelve a la cola y manda la máquina BLOQUEO
  class Reevaluar extends Error {    // (0.7.1) el costo del botón no es el que eligió elegirVideo: se re-evalúa UNA vez
    constructor(leido, esperado) { super('costo ' + leido + ' ≠ ' + esperado); this.leido = leido; this.esperado = esperado; }
  }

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
    try { quitarInsignias(); } catch (e) { /* nada */ }   // (0.7.2.13 BAJA 5) huérfano: sus insignias no quedan pegadas en Flow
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
  // (0.7.2.13, Chrome minimizado) cada espera queda anotada: el «tic» del SW (chrome.tabs.sendMessage, que Chrome no frena) despierta
  // las vencidas aunque el timer de la pestaña oculta tarde (~1 s; tras 5 min oculta, hasta 1 min)
  const DORMIDAS = new Set();
  const raw = (ms) => new Promise((r) => {
    const o = { hasta: Date.now() + (Number(ms) || 0), fin: null };
    const tm = setTimeout(() => o.fin(), ms);
    o.fin = () => { clearTimeout(tm); DORMIDAS.delete(o); r(); };
    DORMIDAS.add(o);
  });
  function despertar() { const t = Date.now(); for (const o of [...DORMIDAS]) if (o.hasta <= t) o.fin(); }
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

  // ------------------------------------------------------------------ (0.7.0) ORIGINAL primero, SUSTITUTOS después
  // Corrección de Leandro (03-11): «que sean sustitutos por si los que buscás no se encuentran; tal vez es el idioma». Cada
  // valor de selectores*.json sigue en su campo y es lo PRIMERO que se busca; lo de la Flow del 03-11 vive al lado, en
  // «<campo>_sustitutos» (lista), y se prueba en la MISMA vuelta del sondeo si el original no aparece — nunca después de
  // esperar el timeout del original. Las dos variantes CONVIVEN (pueden ser cuentas en español de España y latino a la vez).
  // El registro anota, por clave, qué encontró: «original» o «sustituto n.º k» (la primera vez y cada vez que cambia).
  const ENCONTRADO = {};
  function notaClave(clave, k) {
    if (ENCONTRADO[clave] === k) return;
    ENCONTRADO[clave] = k;
    log('🔎 ' + clave + ': ' + (typeof k === 'string' ? k : k ? 'sustituto n.º ' + k : 'original')).catch(() => {});
  }
  // [original, sustituto 1, sustituto 2…] de un campo del json (o = el objeto, campo = su nombre, def = el de fábrica)
  function conSust(o, campo, def) {
    const s = o && o[campo + '_sustitutos'];
    return [(o && o[campo]) || def, ...(Array.isArray(s) ? s : s ? [s] : [])].filter(Boolean);
  }
  // CSS: el primer elemento que pasa el filtro (visible, si no se dice otro) con el original; si ninguno, con el sustituto 1, 2…
  function buscarCss(clave, lista, filtro, raiz) {
    const f = filtro || vis;
    for (let k = 0; k < lista.length; k++) {
      const e = qsa(lista[k], raiz).find((x) => f(x));
      if (e) { notaClave(clave, k); return e; }
    }
    return null;
  }
  // REGEX (sobre el texto normalizado): el primer candidato que cumple el original; si ninguno, el que cumple el sustituto 1, 2…
  function buscarRx(clave, lista, candidatos, texto) {
    const t = texto || ((e) => norm(txt(e)));
    for (let k = 0; k < lista.length; k++) {
      const r = rx(lista[k]);
      const e = candidatos.find((c) => r.test(t(c)));
      if (e) { notaClave(clave, k); return e; }
    }
    return null;
  }
  // (filtros, no búsquedas: «¿cumple alguna variante?»)
  const algunaRx = (lista, s) => lista.some((r) => rx(r).test(s));
  // el idioma de la página, UNA vez por pestaña (sessionStorage sobrevive a la recarga). Flow sigue el idioma de la CUENTA, no el
  // del navegador (03-11, medido con ?hl=): «es» = los nombres del 26-10, «es-419» = los del 03-11
  async function anotarIdioma() {
    let ya = !!anotarIdioma.hecho;
    try { ya = ya || sessionStorage.getItem('colaFlowIdioma') === '1'; sessionStorage.setItem('colaFlowIdioma', '1'); } catch (e) { /* sin storage: una vez por carga */ }
    anotarIdioma.hecho = true;
    if (!ya) await log('🌐 Flow en lang «' + (document.documentElement.lang || '(sin lang)') + '» · navegador ' + (navigator.language || '?'));
  }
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
    if (urlInicio && CF.proyectoDe(location.href) !== urlInicio) {   // (0.7.0) /u/N/project/<id> = /project/<id>
      // 26-10 v2d (H3) → 27-10 v2j (Leandro): tras un cambio de página Claude PUEDE seguir por el puente (lo mira antes con `estado`)
      throw new Stop('Cambió la página de Flow: frené (Seguir: Claude por el puente o vos en el panel, en el proyecto de la lista)');
    }
    if (pausa && enEnvio) throw new Aplazar('pausa');
    // (0.7.2.14 A) la pestaña se ocultó con un envío a medio preparar: vuelve a la cola ANTES del clic (no salió nada; al volver a la
    // vista se arma de nuevo y espera la pausa entre envíos entera). Terminarlo oculto sería justo lo que A no quiere
    if (enEnvio && retenerOculta()) throw new Aplazar('oculta');
    return 0;
  }
  async function dormir(ms, corta) {   // (0.7.2.14 A) corta(): termina antes (la espera de la vuelta principal, al volver la pestaña)
    let fin = Date.now() + ms;
    for (;;) {
      fin += await gate();
      const r = fin - Date.now();
      if (r <= 0 || (corta && corta())) return;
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
  // (0.7.2 T1, BRIEF §2.1) INUSUAL («we noticed some unusual activity») es su propia clase: se RESTA de cuenta / cuenta_pagina (la
  // 0.4.x las lee enteras). (T3) ya no frena: va a la máquina BLOQUEO (reintentos cortos, enfriadas, pausa; nunca rota).
  // «unusual traffic» (/sorry/, captcha) NO está en inusual: sigue FRENO
  const SEN_INUSUAL = () => listaAv('inusual');
  const SEN_CUENTA = () => menos(menos(listaAv('cuenta', X.senales_desafio), SEN_LIMITE()), SEN_INUSUAL());
  const SEN_CUENTA_PAGINA = () => menos(menos(listaAv('cuenta_pagina', X.senales_desafio), SEN_LIMITE_PAGINA().concat(SEN_LIMITE())), SEN_INUSUAL());
  const SEN_FALLO = () => [...new Set(listaAv('fallo', X.senales_error).concat(listaAv('pasajero'), listaAv('politicas')))];   // (0.7.2) + pasajero y políticas
  const conocida = (t, lista) => lista.find((s) => t.includes(s)) || null;
  // (0.7.2 T1, BRIEF §2.1) la CLASE de una tarjeta de error por su texto ENTERO (textoSuelto: todos sus nodos, links incluidos, sin
  // botones ni íconos) → {clase, s, noCobro}. Prioridad: cuenta > inusual > politicas > limite_modelo > limite (general) > pasajero >
  // desconocida. Cada lista anota con notaClave qué casó (así el registro dice qué clave del json reconoció el texto)
  const CLASES = ['cuenta', 'inusual', 'politicas', 'limite_modelo', 'limite', 'pasajero', 'desconocida'];
  function claseTarjeta(crudo) {
    const t = norm(crudo || '');
    const noCobro = !!conocida(t, listaAv('no_cobro'));
    const pruebas = [['cuenta', SEN_CUENTA(), 'avisos_flow.cuenta'], ['inusual', SEN_INUSUAL(), 'avisos_flow.inusual'], ['politicas', listaAv('politicas'), 'avisos_flow.politicas'],
      ['limite_modelo', listaAv('limite_modelo'), 'avisos_flow.limite_modelo'], ['limite', SEN_LIMITE_PAGINA().concat(SEN_LIMITE()), 'avisos_flow.limite'], ['pasajero', listaAv('pasajero'), 'avisos_flow.pasajero']];
    for (const [clase, lista, clave] of pruebas) {
      const s = t && conocida(t, lista);
      if (s) { notaClave(clave, '«' + s + '»'); return { clase, s, noCobro }; }
    }
    return { clase: 'desconocida', s: null, noCobro };
  }
  // la clase de un ENVÍO = la de su tarjeta de error más grave → {clase, s, noCobro, texto (el de esa tarjeta)}
  function claseEnvio(errs) {
    let peor = null;
    for (const x of errs) {
      const texto = textoSuelto(x.root) || txt(x.root).slice(0, 300) || 'error';
      const c = { ...claseTarjeta(texto), texto };
      if (!peor || CLASES.indexOf(c.clase) < CLASES.indexOf(peor.clase)) peor = c;
    }
    return peor;
  }
  // la pista de la clave para un texto que ninguna lista conoce (regla 05-11 a: se arregla por datos, sin tocar código)
  const PISTA_CLAVE = 'si es un fallo pasajero → avisos_flow.pasajero; políticas → avisos_flow.politicas; límite de un modelo → avisos_flow.limite_modelo; '
    + 'límite de uso → avisos_flow.limite; actividad inusual → avisos_flow.inusual (selectores-v2.json; recargá la extensión y la pestaña)';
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
  // (0.7.1 parte B) el PANEL DE LA CUENTA (saldo, «se renuevan…», «Cerrar sesión en todas las cuentas») NO es un aviso: dice
  // «créditos» y «sesión» (sonaría a cuenta). Se ubica por su botón «Cerrar el panel de la cuenta» y se sube hasta el diálogo (o
  // el primer contenedor con el saldo o con «Cerrar sesión…»). Abierto (por leerSaldo o a mano), nada de adentro cuenta para
  // avisos, frenos ni fallos. Se mira una vez por barrido (excluidos()), no por nodo
  function panelCuenta() {
    if (!SEL) return null;
    const c = X.cuenta || {};
    let cerrar = null;
    for (const css of conSust(c, 'cerrar_css', '[aria-label="Cerrar el panel de la cuenta"]')) { cerrar = document.querySelector(css); if (cerrar) break; }
    if (!cerrar) return null;
    const rs = conSust(c, 'saldo_regex', '').map((r) => rx(r));
    const salir = norm(c.salir_texto || 'cerrar sesion en todas las cuentas');
    let p = cerrar.parentElement;
    for (let i = 0; p && p !== document.body && i < 12; i++, p = p.parentElement) {
      if (p.getAttribute('role') === 'dialog') return p;
      const t = norm(p.textContent || '');
      if (rs.some((r) => r.test(t)) || t.includes(salir)) return p;
    }
    return cerrar.closest('[role=dialog]') || cerrar.parentElement || cerrar;
  }
  const excluidos = () => { const e = editores(); const pc = panelCuenta(); return pc ? e.concat(pc) : e; };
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
    const eds = excluidos();   // (0.7.1) + el panel de la cuenta
    const pc = panelCuenta();
    const out = [];
    for (const e of qsa(css).concat(...sombras().map((r) => qsa(css, r)))) {
      if (conComposer ? deNosotros(e, eds) : e.closest('[data-cola-flow]') || enComposer(e)) continue;
      if (pc && (pc.contains(e) || e.contains(pc))) continue;   // (0.7.1) el panel de la cuenta no es un aviso
      // un panel de controles (ajustes, menús, la lista de recursos) no es un aviso
      if (e.querySelector('[role=radio],[role=menuitem],[role=option]') || e.closest('[role=menu],[role=listbox]')) continue;
      if (!seVe(e)) continue;
      const crudo = (conComposer ? textoSinNuestro(e, eds) : txt(e)).slice(0, 300);
      // (0.7.2, prueba real 05-11) los avisos INFORMATIVOS de Flow («Descargando tu vídeo…», «¡Tu vídeo se ha descargado!»,
      // avisos_flow.informativos) no son avisos: nunca pausan ni cuentan como pasajero / límite / cuenta
      if (crudo && conocida(norm(crudo), listaAv('informativos'))) continue;
      if (crudo) out.push({ el: e, t: norm(crudo), crudo });
    }
    return out;
  }
  // una frase FUERTE de cuenta en el texto de la página (sin la caja del prompt, las insignias ni los prompts de la
  // lista), SÓLO si se ve: un aria-live «visually-hidden» que guarda un aviso viejo no frena para siempre. → {s, crudo}
  // con el texto TAL CUAL del elemento más chico que dice la frase entera (lo que se guarda en frenoCuenta)
  function enPaginaVisible(lista, saltar) {   // saltar(el, s) (27-10 v2j): esa aparición no cuenta (el límite DENTRO de una tarjeta)
    if (!lista.length) return null;
    const eds = excluidos();   // (0.7.1) + el panel de la cuenta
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
  // (0.7.2 T1) INUSUAL: {inusual: true} (desde T3 va a la máquina BLOQUEO: señalCuenta / mirarSeñales / observar / llegada). Cuenta sólo en una tarjeta NUESTRA (extra) o
  // en un aviso NUEVO: lo que ya se veía al arrancar (baseInusual, como avisosVistos para errorNuevo) y las tarjetas de la grilla no.
  // Un aviso con inusual nunca se lee como límite. Prioridad: cuenta > inusual > límite
  function señalAviso(extra) {
    if (hayDesafio()) return { motivo: 'desafío de Google (reCAPTCHA) a la vista', texto: 'reCAPTCHA' };
    const sc = SEN_CUENTA();
    const sl = SEN_LIMITE();
    const si = SEN_INUSUAL();
    let lim = null;
    let inus = null;
    // (27-10 v2j) el LÍMITE escrito EN una tarjeta (13:46: sus tarjetas de error quedan para siempre) es de ESE envío: lo ve
    // observar() (reencola). Como aviso de página no cuenta: si no, las tarjetas viejas abrirían un límite eterno
    let raices = null;
    const enTarjeta = (el) => (raices || (raices = tiles().map((t) => t.root).concat(nuestrasRaices()))).some((R) => R.contains(el) || el.contains(R));
    for (const a of textosAviso(true)) {
      const s = conocida(a.t, sc);
      if (s) return { motivo: 'Flow avisa «' + s + '»', texto: a.crudo, el: a.el, s };
      const sI = conocida(a.t, si);
      if (sI) {
        if (!inus && !baseInusual.has('r:' + a.t) && !enTarjeta(a.el)) inus = { motivo: 'Flow avisa «' + sI + '»', texto: a.crudo, el: a.el, s: sI, inusual: true };
        continue;
      }
      const s2 = !lim && conocida(a.t, sl);
      if (s2 && !enTarjeta(a.el)) lim = { motivo: 'Flow avisa «' + s2 + '»', texto: a.crudo, el: a.el, s: s2, limite: true };
    }
    for (const x of extra || []) {
      const o = typeof x === 'string' ? { t: norm(x), crudo: x } : x;
      const s = conocida(o.t, sc);
      if (s) return { motivo: 'una tarjeta dice «' + s + '»', texto: String(o.crudo || o.t).slice(0, 300), s };
      const sI = conocida(o.t, si);
      if (sI) {
        if (!inus || !inus.tarjeta) inus = { motivo: 'una tarjeta dice «' + sI + '»', texto: String(o.crudo || o.t).slice(0, 300), el: null, s: sI, inusual: true, tarjeta: true };
        continue;
      }
      const s2 = !lim && conocida(o.t, sl);
      if (s2) lim = { motivo: 'una tarjeta dice «' + s2 + '»', texto: String(o.crudo || o.t).slice(0, 300), el: null, s: s2, limite: true, tarjeta: true };
    }
    const lp = SEN_LIMITE_PAGINA();
    // (0.7.2) el inusual en el texto de la página (sin role): sólo si es NUEVO y no está en una tarjeta (la nuestra la mira observar)
    const v = enPaginaVisible(SEN_CUENTA_PAGINA().concat(inus ? [] : si, lim ? [] : lp),
      (el, s) => (lp.includes(s) && enTarjeta(el)) || (si.includes(s) && (enTarjeta(el) || baseInusual.has('p:' + clavePagina(el)))));
    if (v && !lp.includes(v.s) && !si.includes(v.s)) return { motivo: 'Flow dice «' + v.s + '»', texto: v.crudo, el: v.el, s: v.s };
    if (inus) return inus;
    if (v && si.includes(v.s)) return { motivo: 'Flow dice «' + v.s + '»', texto: v.crudo, el: v.el, s: v.s, inusual: true };
    if (lim) return lim;
    return v ? { motivo: 'Flow dice «' + v.s + '»', texto: v.crudo, el: v.el, s: v.s, limite: true } : null;
  }
  // (0.7.2 T3) el INUSUAL ya no es freno de cuenta: va a la máquina BLOQUEO (mirarSeñales / observar / llegada)
  const señalCuenta = (extra) => { const s = señalAviso(extra); return s && !s.limite && !s.inusual ? s : null; };
  // freno de CUENTA → lo devuelve (el que llama frena) · LÍMITE → lo anota (LIMV), sin frenar
  // (0.7.2 T3) INUSUAL de página → golpea la máquina BLOQUEO (inusualPagina); el de una tarjeta nuestra lo ve observar()
  // (0.7.2 T5) LÍMITE → sólo se anota cuándo se vio (LIMV): lo usa llegada() para el «no salió nada» de ESTE envío. Un aviso solo no
  // frena nada ni abre ninguna espera (el 27-10 13:14 el toast salió y las 3 imágenes también): decide el RECHAZO de un envío nuestro
  function mirarSeñales(extra) {
    const s = señalAviso(extra);
    if (s && s.inusual) { if (!s.tarjeta) inusualPagina(s); return null; }
    if (s && !s.limite) return s;
    if (s) {
      if (s.el && !s.tarjeta && !LIM_VISTO.has(s.el)) LIM_VISTO.set(s.el, Date.now());
      LIMV = { ms: Date.now(), s: s.s, texto: s.texto, el: (!s.tarjeta && s.el) || null };
    }
    return null;
  }
  function dispararCuenta(sc, id) {   // FRENO DE CUENTA: se anota todo ANTES de cualquier otra cosa
    if (alarma) return alarma;
    CAJA = null;   // (13-11) un desafío / aviso de cuenta: la caja ya no se sabe
    alarma = { tipo: 'cuenta', motivo: 'FRENO DE CUENTA: ' + sc.motivo + ' — no toco nada más; seguí vos desde el panel', texto: sc.texto, t: hora() };
    if (mano) mano.rej(new Stop(alarma.motivo));
    // (0.7.2 T1) clase: 'cuenta' (desafío, verificá, suspendida). (T3) el inusual ya no llega acá (máquina BLOQUEO): 'inusual' queda por si acaso
    S.set({ frenoCuenta: { motivo: sc.motivo, texto: sc.texto, t: alarma.t, item: id || null, clase: sc.inusual ? 'inusual' : 'cuenta' } });
    setRun({ estado: 'frenado', msg: alarma.motivo, mano: false });
    log('⛔ ' + alarma.motivo + ' · texto de Flow: «' + sc.texto + '»' + (sc.inusual ? ' · clase: inusual' : ''));
    rastroCuenta(sc, alarma.t);
    bg({ type: 'avisar', clave: 'cuenta', titulo: 'Cola Flow FRENÓ: ' + sc.motivo, texto: '«' + String(sc.texto).slice(0, 200) + '» — mirá Flow; sólo vos seguís (panel)' });
    return alarma;
  }
  // (27-10 v2i, caso 13:14) el RASTRO de un freno de cuenta: el último clic de envío (de qué, a qué hora), si aparecieron sus
  // tarjetas y DÓNDE estaba el texto de Flow (en una tarjeta nuestra o fuera). Al registro y a frenoCuenta.rastro. Sólo mira.
  let ultimoClic = null;   // {id, tipo, g, m, t, ms}: lo anota enviar() justo antes de apretar «Iniciar generación»
  // (0.7.2 H5) el ARMADO de un envío: desde el último ingrediente puesto («· el producto: por …») hasta el clic, por tramos (prompt,
  // pausa, botón, costo, verificar, clic) y cuánto estuvo oculta la pestaña (Chrome frena los timers de una pestaña oculta)
  const ARM = { ms: 0, oc: 0, ult: 0, tr: [] };
  let ocultoMs = 0;
  let ocultoDesde = document.hidden ? Date.now() : 0;
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) { CAJA = null; if (!ocultoDesde) ocultoDesde = Date.now(); } else if (ocultoDesde) { ocultoMs += Date.now() - ocultoDesde; ocultoDesde = 0; }   // (13-11) CAJA: otra pestaña, la caja ya no se sabe
    avisarOculta();
    if (!document.hidden && OCULTA.ret) {   // (0.7.2.14 A) volvió a la vista con algo retenido: sigue SOLA (sin Seguir)
      OCULTA.ret = false;
      OCULTA.vuelta++;
      log('▶ volvió la pestaña de Flow a la vista: sigo (lo nuevo sale tras la pausa entre envíos)').catch(() => {});
    }
  }, true);
  function retenidaOculta() {   // (0.7.2.14 A) UNA línea por vez oculta (registro y run.msg, en la vuelta principal)
    if (OCULTA.ret) return;
    OCULTA.ret = true;
    log(MSG_OCULTA).catch(() => {});
  }
  // (0.7.2.13, Chrome minimizado) al SW: «oculta y corriendo» → que mande el tic (tic_oculta_ms) · también en cada «tick» y al
  // arrancar / terminar la corrida (un SW que se durmió vuelve a armarlo con el próximo tick)
  const ocultaYCorre = () => !!(document.hidden && corriendo);
  const ticMs = () => Number(V.tic_oculta_ms) || 500;
  function avisarOculta() {
    try { chrome.runtime.sendMessage({ type: 'oculta', si: ocultaYCorre(), ms: ticMs() }, () => void chrome.runtime.lastError); } catch (e) { /* huérfano */ }
  }
  const ocultoTotal = () => ocultoMs + (ocultoDesde ? Date.now() - ocultoDesde : 0);
  function armarDesde() { ARM.ms = ARM.ult = Date.now(); ARM.oc = ocultoTotal(); ARM.tr = []; }
  function tramo(que) {
    if (!ARM.ms) return;
    const t = Date.now();
    const x = ARM.tr.find((o) => o.que === que);
    if (x) x.ms += t - ARM.ult; else ARM.tr.push({ que, ms: t - ARM.ult });
    ARM.ult = t;
  }
  const armadoFin = () => (ARM.ms ? { total: Date.now() - ARM.ms, oculto: ocultoTotal() - ARM.oc, tramos: ARM.tr.map((o) => ({ que: o.que, ms: o.ms })) } : null);
  const seg1 = (ms) => String(Math.round(ms / 100) / 10).replace('.', ',');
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
  // (0.7.2 hotfix H4) > 0 mientras se sube una imagen (soltarYEsperar / subirSujeto): ahí un cartel CONOCIDO lo cierra la subida y el
  // vigía no lo cuenta. Fuera de una subida nadie lo cierra solo (y taparía los clics de la cola): es una ventana de Flow como
  // cualquier otra (pausa «Flow dice…», como la 0.7.2.10)
  let enSubida = 0;
  const avisosVistos = new Set();
  // (0.7.2 T1, BRIEF §2.1 «inusual vieja») los avisos con inusual que YA se veían al arrancar (marcarBase): 'r:' + texto de un aviso con
  // role, 'p:' + clavePagina(el) de una aparición en el texto de la página. Hace de avisosVistos para el inusual: lo viejo no dispara
  const baseInusual = new Set();
  const clavePagina = (el) => norm(txt(el)).slice(0, 160);
  function fallosFuera(propias) {
    const roots = nuestrasRaices().concat(propias || []);
    const pc = panelCuenta();   // (0.7.1) el panel de la cuenta no es un fallo
    if (pc) roots.push(pc);
    const sf = SEN_FALLO();
    const c = {};
    const ej = {};
    const aj = tarjetasAjenas();   // (29-11 Chiara) con cola.ignorar_ajenas: las tarjetas de la grilla (las viejas del proyecto) no cuentan
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      const s0 = n.nodeValue;
      if (!s0 || s0.length > 400) continue;
      const s = conocida(norm(s0), sf);
      const el = s && n.parentElement;
      if (!el || enComposer(el) || el.closest('[data-cola-flow]') || roots.some((R) => R.contains(el)) || aj.some((R) => R.contains(el))) continue;
      c[s] = (c[s] || 0) + 1;
      ej[s] = s0.trim().slice(0, 200);
    }
    return { c, ej };
  }
  // (29-11, HERRAMIENTA Chiara) con una lista que pide ignorar_ajenas (por defecto, la que trae su `proyecto`): las raíces de TODAS las
  // tarjetas de la grilla. Un texto de error dentro de una tarjeta que no es nuestra (un rechazo viejo del proyecto que Flow vuelve a
  // montar al desplazar la grilla) no es un «error nuevo» de la página. Lo nuestro sigue por sus anclas; toasts y ventanas, igual.
  // Sin el flag (MAYLEN, toda cola vieja): [] = como siempre
  function tarjetasAjenas() {
    if (!(COLA && COLA.ignorar_ajenas)) return [];
    try { return tiles().map((t) => t.root); } catch (e) { return []; }
  }
  function marcarBase() {
    baseErr = fallosFuera().c;
    errorVisto = null;
    avisosVistos.clear();
    for (const a of textosAviso()) avisosVistos.add(a.t);
  }
  // (0.7.2 T1, E7) la BASE del inusual se toma al ENTRAR a principal(), antes del primer clic: leer el saldo abre el panel de la
  // cuenta (pulsar → cuentaYa → señalAviso) y, con la base todavía vacía, un aviso inusual VIEJO frenaba ahí mismo
  function marcarBaseInusual() {
    baseInusual.clear();
    const si = SEN_INUSUAL();
    if (si.length) {
      for (const a of textosAviso(true)) if (conocida(a.t, si)) baseInusual.add('r:' + a.t);
      enPaginaVisible(si, (el) => { baseInusual.add('p:' + clavePagina(el)); return true; });   // junta TODAS las apariciones (saltea cada una)
      if (baseInusual.size) log('· actividad inusual ya a la vista al arrancar (' + baseInusual.size + '): no la cuento; sólo un aviso nuevo o una tarjeta nuestra').catch(() => {});
    }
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
      const aj = tarjetasAjenas();   // (29-11 Chiara) [] salvo cola.ignorar_ajenas
      const sl = SEN_LIMITE();
      const reP = rx(V.progreso_regex || '^\\s*\\d{1,3}\\s?%\\s*$');
      for (const a of textosAviso()) {
        // (una región aria-live que ENVUELVE nuestras tarjetas es la grilla, no un aviso)
        if (avisosVistos.has(a.t) || mias.some((R) => R.contains(a.el) || a.el.contains(R)) || aj.some((R) => R.contains(a.el)) || reP.test(a.crudo)) continue;
        avisosVistos.add(a.t);
        if (avisosVistos.size < 60) log('· aviso de Flow: «' + a.crudo.slice(0, 200) + '»');   // TEXTUAL: así se aprenden
        if (enSubida && conocida(a.t, titulosCarteles())) continue;   // (0.7.2 hotfix H1 → H4) un cartel conocido (derechos, novedades) EN una subida: lo cierra ella
        if (conocida(a.t, sl)) continue;   // (27-10 v2j) el LÍMITE ya lo anotó mirarSeñales: no es un «error nuevo» («inténtalo de nuevo» suena a error)
        if (conocida(a.t, SEN_INUSUAL())) continue;   // (0.7.2) el INUSUAL lo ve señalAviso (nuevo) o es viejo (baseInusual): no es un «error nuevo»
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
    if (insigLista.length) reInsignias();   // (H5) una tarjeta que se fue: su insignia se esconde en el cuadro siguiente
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
    if (enEnvio && bloqNoSale(enEnvioTipo)) throw new Aplazar('bloqueo');   // (0.7.2 T3) un inusual (o un bloqueo) apareció mientras se preparaba
    const en = errorNuevo(propias);
    if (en) {
      log('⚠ ERROR NUEVO de Flow (fuera de una tarjeta nuestra): «' + en.texto + '»');
      // 26-10 v2d (H4) → 27-10 v2j (Leandro: Claude sigue «también tras un error nuevo»): un error, conocido o DESCONOCIDO, es
      // pausa suave que el puente puede Seguir. Sólo el aviso que SUENA A CUENTA (raíces sin lista: puede ser un desafío) queda sólo panel
      pausarSuave('Flow dice «' + en.texto + '» fuera de una tarjeta nuestra: no mando nada nuevo (mirá Flow y tocá Seguir)', 'aviso', en.s === 'aviso que suena a cuenta', null, en.texto);
      if (enEnvio) throw new Aplazar('error nuevo');
    }
  }
  // PAUSA SUAVE automática (con aviso). soloPanel: el «Seguir» del puente se rechaza; sólo Leandro, desde el panel.
  // (27-10 v2j) Sin soloPanel (undefined) = el puente PUEDE seguir (antes: 'error' = sólo panel, H4). Sólo panel queda para
  // rechazos de políticas y el aviso que suena a cuenta (y, fuera de acá, la Pausa del panel y la depuración cancelada)
  // (0.7.2 T1, BRIEF §2.13) toda pausa automática deja run.cartel = {corto, largo, flow, t, clave, soloPanel}: el panel pinta el cartel
  // ámbar con el motivo corto (CF.CORTO_PAUSA[clave] o el corto que se pasa), el largo visible y el texto de Flow. Se borra al seguir
  const cartelDe = (clave, largo, flow, soloPanel, corto) => ({ corto: corto || CF.CORTO_PAUSA[clave] || CF.CORTO_PAUSA.pausa, largo: String(largo || '').slice(0, 400),
    flow: flow ? String(flow).slice(0, 300) : null, t: hora(), clave: clave || 'pausa', soloPanel: !!soloPanel });
  function pausarSuave(motivo, clave, soloPanel, corto, flow, nid) {   // (0.7.2 T3) nid: la clave de la notificación (el bloqueo la reemplaza)
    if (soloPanel === undefined) soloPanel = false;
    if (pausa && pausa.motivo === motivo && (!soloPanel || pausa.soloPanel)) return;
    CAJA = null;   // (13-11) en una pausa Leandro puede tocar Flow: la caja ya no se sabe
    // (0.7.2 T3, revisión T1-T3 #4) otra pausa encima de la PAUSA final del bloqueo conserva su `bloq` (sin él, el Seguir del panel
    // levantaba la pausa y la clave quedaba en fase 'pausa': «Corriendo» sin mandar nada y el cartel «Reintento sola», falso)
    pausa = { auto: true, motivo, soloPanel: !!(soloPanel || (pausa && pausa.soloPanel)), ...(pausa && pausa.bloq ? { bloq: pausa.bloq } : {}) };
    setRun({ estado: 'pausa', msg: motivo, cartel: cartelDe(clave, motivo, flow, pausa.soloPanel, corto), ...(soloPanel ? { soloPanel: motivo } : {}) });
    log('PAUSA: ' + motivo);
    logEnFlow('pausa');   // (27-10 v2i) qué sigue generándose en Flow (en pausa se mira y se baja)
    if (soloPanel) bg({ type: 'avisar', clave: nid || clave || 'pausa', titulo: 'Cola Flow se pausó (seguís vos)', texto: motivo });
    else avisar(nid || clave || 'pausa', 'Cola Flow se pausó', motivo);
  }
  // todo clic «a mano» del script pasa por acá: con un freno de cuenta encima no sale NINGUNO
  // 26-10 v2c: la página se mira JUSTO ANTES de cada clic (el vigía tarda 120-400 ms: en ese hueco salía un clic)
  function cuentaYa() {
    if (alarma) throw new Stop(alarma.motivo);
    const sc = señalCuenta();
    if (sc) throw new Stop(dispararCuenta(sc).motivo);
  }
  function pulsar(el) {
    // (0.7.1 parte B) el huérfano se mira JUSTO ANTES del clic (el vigía de 2 s deja un hueco: con la elección del modelo más
    // barato, que abre y lee el panel, en ese hueco salía un clic del content script viejo)
    if (huerfano || esHuerfano()) { morir(); throw new Stop(parar); }
    cuentaYa();
    if (parar) throw new Stop(parar);
    el.click();
  }

  // ------------------------------------------------------------------ clic real (chrome.debugger) — v1
  let ultimoMov = null;
  // (0.7.2.13, coordinador 05-11) el ECO del ratón real se espera por EVENTO, con tope (antes: 24 vueltas de raw(25); con la pestaña
  // oculta Chrome frena los timers y cada vuelta tardaba ≥ 1 s). clicObjetivo / clicEco: dónde cayó el mousedown del clic de envío
  // rápido (se mira EN el evento: después el botón puede redibujarse y ya no contener lo que se apretó)
  let ecoEsperas = [];
  let clicObjetivo = null;
  let clicEco = null;
  let escalaOk = false;   // (0.7.2.13) un eco del ratón ya cayó donde apuntamos, con la escala de ahora
  const avisarEco = () => { const w = ecoEsperas; ecoEsperas = []; for (const f of w) f(); };
  window.addEventListener('mousemove', (e) => { if (e.isTrusted) { ultimoMov = { x: e.clientX, y: e.clientY, t: e.target }; avisarEco(); } }, true);
  window.addEventListener('mousedown', (e) => { if (e.isTrusted && clicObjetivo) { clicEco = { t: e.target, dentro: contiene(clicObjetivo, e.target) }; avisarEco(); } }, true);
  function esperarEco(listo, ms) {   // → true si llegó (listo()), false al tope
    if (listo()) return Promise.resolve(true);
    return new Promise((ok) => {
      let tm = 0;
      const chk = () => { if (listo()) { tm = 0; ok(true); } else ecoEsperas.push(chk); };
      tm = 1;
      raw(ms).then(() => { if (!tm) return; ecoEsperas = ecoEsperas.filter((f) => f !== chk); ok(!!listo()); });   // el tope también lo despierta el tic
      ecoEsperas.push(chk);
    });
  }
  const queEs = (t) => String((t && t.getAttribute && (t.getAttribute('aria-label') || t.getAttribute('title'))) || (t && t.textContent) || (t && t.tagName) || '?').replace(/\s+/g, ' ').trim().slice(0, 40);
  const centro = (el) => { const r = el.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; };
  const contiene = (el, h) => !!h && (h === el || el.contains(h));

  // ------------------------------------------------------------------ (0.7.2 H5) la VISTA de Leandro
  // Lo que Leandro mira en Flow (la primera tarjeta a la vista y cuánto la corrió) se guarda antes de cada paso nuestro y se le
  // devuelve al terminar, POR ANCLA: si arriba aparecen tarjetas nuevas, la que miraba queda en su lugar. Si él movió la página
  // (rueda, dedo, teclas de scroll, la barra) no se la pisamos. Flow sube la grilla al enviar: se devuelve enseguida. Un salto de
  // salto_vista_px o más (0.7.2.13: 150) dentro de un paso nuestro deja UNA línea en el registro (con el paso y quién la movió)
  let movLeandro = 0;   // ms del último movimiento de Leandro (eventos de verdad: isTrusted)
  let movNuestro = 0;   // cuántas veces movimos la vista nosotros (observar: no es «grilla inestable»)
  let ultNuestro = { ms: 0, que: '', sc: null, y: 0 };
  let SALTO = null;     // el paso que cuida la vista: {que, base, max, quien, trasClic}
  let vigiaVista = null;
  let insigLista = [];  // (H5) las insignias pintadas: se vuelven a ubicar con el scroll
  let insigCuadro = 0;
  const saltosDichos = new Map();
  const TECLAS_SCROLL = ['ArrowUp', 'ArrowDown', 'PageUp', 'PageDown', 'Home', 'End', ' ', 'Spacebar'];
  const enEditable = (t) => !!(t && t.closest && t.closest('input,textarea,select,[contenteditable=""],[contenteditable=true]'));
  const cuidaVista = () => V.devolver_vista !== false;
  let barraApretada = 0;   // (0.7.2.13) ms del mousedown de Leandro en una barra de scroll o con el botón del medio (hasta el mouseup)
  let clicNuestro = 0;     // (0.7.2.13) ms de nuestro último clic real (chrome.debugger: también es isTrusted)
  function marcaLeandro(e) {
    if (!e.isTrusted) return;   // nuestros clics reales también son isTrusted: sólo cuentan rueda, dedo, teclas de scroll y la barra
    if (e.type === 'mouseup') { barraApretada = 0; return; }
    if (e.type === 'keydown' && (!TECLAS_SCROLL.includes(e.key) || enEditable(e.target))) return;
    if (e.type === 'mousedown') {   // (0.7.2.13, coordinador 05-11) un clic NO es un scroll: el mousedown sólo ARMA la barra (o el
      // botón del medio); a Leandro lo marca el scroll que venga con ella apretada (el listener de 'scroll', abajo)
      const t = e.target;
      const barra = t && t.clientWidth > 0 && (e.offsetX > t.clientWidth || e.offsetY > t.clientHeight);
      barraApretada = (e.button === 1 || barra) && Date.now() - clicNuestro > 300 ? Date.now() : 0;
      return;
    }
    movLeandro = Date.now();
  }
  for (const ty of ['wheel', 'touchmove', 'keydown', 'mousedown', 'mouseup']) window.addEventListener(ty, marcaLeandro, { capture: true, passive: true });
  let scCache = null;
  function scroller() {   // el contenedor que scrollea la grilla (el mismo criterio que scrollGrilla); null = la página
    if (scCache && scCache.isConnected && scCache.scrollHeight > scCache.clientHeight + 4) return scCache;
    scCache = null;
    const ts = tiles();
    const t = ts.find(esFinal) || ts[0];
    for (let a = t && t.root.parentElement; a && a !== document.body; a = a.parentElement) {
      if (a.scrollHeight > a.clientHeight + 4 && /(auto|scroll)/.test(getComputedStyle(a).overflowY)) { scCache = a; break; }
    }
    return scCache;
  }
  const paginaScrollea = () => { const s = document.scrollingElement; return !!s && s.scrollHeight > innerHeight + 4 && typeof window.scrollTo === 'function'; };
  const posDe = (sc) => (sc ? sc.scrollTop : window.scrollY || 0);
  const topDe = (sc) => (sc ? sc.getBoundingClientRect().top : 0);
  // (0.7.2.13 BAJA 3) un movimiento nuestro cuenta (movNuestro → observar: «no es grilla inestable») SÓLO si la posición cambió
  // (≥ 1 px), enseguida o a los 400 ms (un scroll suave). Antes contaba siempre: un centrar que no movía nada tapaba una grilla inestable
  function contarMov(foto) {
    const a = foto();
    let contado = false;
    const mirar = () => { if (contado) return; const b = foto(); if (b.length !== a.length || b.some((x, i) => Math.abs(x - a[i]) >= 1)) { contado = true; movNuestro++; } };
    return () => { mirar(); if (!contado) setTimeout(mirar, 400); };
  }
  function ponerPos(sc, y, que) {
    if (que !== 'devolver la vista') rebaseVista();   // (0.7.2.13)
    const contar = contarMov(() => [posDe(sc)]);
    if (sc) sc.scrollTop = Math.max(0, y);
    else if (paginaScrollea()) window.scrollTo(window.scrollX || 0, Math.max(0, y));
    contar();
    ultNuestro = { ms: Date.now(), que, sc, y: posDe(sc) };
  }
  const esNuestro = () => Date.now() - ultNuestro.ms < 700 && Math.abs(posDe(ultNuestro.sc && ultNuestro.sc.isConnected ? ultNuestro.sc : null) - ultNuestro.y) < 2;
  function vistaAhora() {   // {sc, y, wy, ancla: {el, key, off}, t}: la primera tarjeta a la vista y su distancia al borde de arriba
    const sc = scroller();
    const top = topDe(sc);
    let a = null;
    for (const t of tiles()) {
      const r = t.root.getBoundingClientRect();
      if (!(r.height > 0) || r.bottom <= top + 1) continue;
      if (!a || r.top < a.r.top) a = { el: t.root, key: claveFirme(t.key) ? t.key : null, r };
    }
    return { sc, y: sc ? sc.scrollTop : 0, wy: window.scrollY || 0, ancla: a && { el: a.el, key: a.key, off: a.r.top - top, vtop: a.r.top }, t: Date.now() };
  }
  // (0.7.2.13) Leandro movió la página DURANTE el paso, antes de que la movamos nosotros: lo que se le devuelve al terminar es SU vista
  // nueva (antes: «la moviste vos, no la toco» y la página quedaba donde la dejábamos nosotros)
  function rebaseVista() {
    const S = SALTO;
    if (!S || !S.base || !(movLeandro > S.base.t)) return;
    S.base = vistaAhora();
    S.max = 0;
    S.quien = '';
  }
  const hayScroll = (v) => (v.sc ? v.sc.scrollTop > 0 : false) || (window.scrollY || 0) > 0;
  function anclaDe(v) {
    const A = v.ancla;
    if (!A) return null;
    let el = A.el && A.el.isConnected ? A.el : null;
    if (!el && A.key) el = (tiles().find((t) => t.key === A.key) || {}).root || null;
    return el && el.getBoundingClientRect().height > 0 ? el : null;
  }
  function desvio(v) {   // cuánto se corrió lo que Leandro miraba (barato: sin tiles())
    if (!v) return 0;
    const sc = v.sc && v.sc.isConnected ? v.sc : null;
    if (v.sc && !sc) return 0;
    const w = sc ? Math.abs((window.scrollY || 0) - v.wy) : 0;
    const y0 = sc ? v.y : v.wy;
    if (y0 <= 4) return w + posDe(sc);   // estaba arriba de todo: lo nuevo que aparece arriba es lo que quiere ver
    const a = v.ancla && v.ancla.el && v.ancla.el.isConnected ? v.ancla.el : null;
    const r = a && a.getBoundingClientRect();
    // (0.7.2.13) + cuánto se corrió EN LA PANTALLA (si lo movió un contenedor de afuera, el de la grilla no lo ve)
    if (r && r.height > 0) return Math.max(w + Math.abs(r.top - topDe(sc) - v.ancla.off), Number.isFinite(v.ancla.vtop) ? Math.abs(r.top - v.ancla.vtop) : 0);
    return w + Math.abs(posDe(sc) - y0);
  }
  function devolverVista(v) {   // → 'igual' | 'devuelta' | 'leandro' (la movió él después: no se toca)
    if (!v || huerfano || !cuidaVista()) return 'igual';
    if (movLeandro > v.t) return 'leandro';
    let hizo = false;
    if (v.sc && paginaScrollea() && Math.abs((window.scrollY || 0) - v.wy) >= 2) { ponerPos(null, v.wy, 'devolver la vista'); hizo = true; }
    const sc = v.sc && v.sc.isConnected ? v.sc : null;
    if (sc || (!v.sc && paginaScrollea())) {
      const y0 = sc ? v.y : v.wy;
      let y = y0;
      const a = y0 > 4 ? anclaDe(v) : null;
      if (a) y = posDe(sc) + (a.getBoundingClientRect().top - topDe(sc)) - v.ancla.off;
      if (Math.abs(y - posDe(sc)) >= 2) { ponerPos(sc, y, 'devolver la vista'); hizo = true; }
    }
    return hizo ? 'devuelta' : 'igual';
  }
  // (0.7.2.13) lo NUESTRO primero (posición incluida): antes, una rueda de Leandro de hace < 1,5 s se llevaba nuestro salto
  const quienMovio = () => (esNuestro() ? 'nosotros: ' + ultNuestro.que : Date.now() - movLeandro < 1500 ? 'Leandro' : 'Flow');
  window.addEventListener('scroll', () => {
    if (huerfano) return;
    if (barraApretada && Date.now() - barraApretada < 120e3 && !esNuestro()) movLeandro = Date.now();   // (0.7.2.13) Leandro arrastra la barra
    reInsignias();
    const S = SALTO;
    if (!S || !S.base) return;
    const d = desvio(S.base);
    if (d > S.max) { S.max = d; S.quien = quienMovio(); }
    // tras el clic de envío Flow sube la grilla: se devuelve enseguida (si no fue Leandro ni nosotros)
    if (S.trasClic && d >= 2 && !S.prog && movLeandro <= S.base.t && !esNuestro()) {
      S.prog = true;
      setTimeout(() => { S.prog = false; if (SALTO === S) devolverVista(S.base); }, 80);
    }
  }, { capture: true, passive: true });
  function centrar(el, forzar, que) {   // antes: scrollIntoView SIEMPRE (la vista de Leandro saltaba en cada clic y cada hover)
    if (!el.scrollIntoView) return;
    if (!forzar) {
      const r = el.getBoundingClientRect();
      if (r.width > 0 && r.height > 0 && contiene(el, document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2))) return;
    }
    pararVigiaVista();
    rebaseVista();   // (0.7.2.13)
    const anc = [];   // (0.7.2.13 BAJA 3) la página y cada ancestro que scrollea (también a través de un shadow root)
    for (let a = el.parentElement || (el.getRootNode && el.getRootNode().host) || null; a; a = a.parentElement || (a.getRootNode && a.getRootNode().host) || null) anc.push(a);
    const contar = contarMov(() => [window.scrollX || 0, window.scrollY || 0, ...anc.flatMap((a) => [a.scrollTop, a.scrollLeft])]);
    el.scrollIntoView({ block: 'center', inline: 'center' });
    contar();
    const sc = scroller();
    ultNuestro = { ms: Date.now(), que: que || 'centrar', sc, y: posDe(sc) };
  }
  async function conVista(que, fn) {
    if (SALTO || huerfano || !cuidaVista()) return fn();
    const vv = vigiaVista && vigiaVista.v;
    const v = vv && movLeandro <= vv.t ? vv : vistaAhora();
    pararVigiaVista();
    const S = (SALTO = { que, base: v, max: 0, quien: '', trasClic: false, prog: false, callar: false });
    try {
      return await fn();
    } finally {
      if (SALTO === S) SALTO = null;
      if (!huerfano) {
        try {
          const r = devolverVista(S.base);   // (0.7.2.13) S.base: la de Leandro si la movió durante el paso (rebaseVista)
          const lim = Number(V.salto_vista_px) || 150;   // (0.7.2.13) desde 150 px (antes: más de 300)
          if (S.max >= lim && !S.callar && S.quien !== 'Leandro') {
            const k = String(que).split(' ')[0] + '|' + String(S.quien).split(':')[0];
            if (!(Date.now() - (saltosDichos.get(k) || 0) < 600e3)) {
              saltosDichos.set(k, Date.now());
              log('↕ la vista saltó ' + Math.round(S.max) + ' px en «' + que + '» (' + S.quien + ')'
                + (r === 'leandro' ? ': la moviste vos, no la toco' : ': la devolví a donde estaba')).catch(() => {});
            }
          }
          if (r !== 'leandro') armarVigiaVista(S.base);
        } catch (e) { /* la vista nunca rompe un paso */ }
      }
    }
  }
  function armarVigiaVista(v) {   // unos segundos después del paso (las tarjetas nuevas siguen llegando arriba): la vista queda
    pararVigiaVista();
    const t0 = Date.now();
    const ms = Number(V.vigia_vista_ms) || 3000;
    const o = { v, iv: null };
    o.iv = setInterval(() => {
      if (huerfano || movLeandro > v.t || Date.now() - t0 > ms) { if (vigiaVista === o) pararVigiaVista(); else clearInterval(o.iv); return; }
      if (SALTO) return;
      try { if (desvio(v) >= 2) devolverVista(v); } catch (e) { /* nada */ }
    }, 150);
    vigiaVista = o;
  }
  function pararVigiaVista() { if (vigiaVista) { clearInterval(vigiaVista.iv); vigiaVista = null; } }
  function vistaTrasClic() {
    if (!SALTO) return;
    SALTO.trasClic = true;
    try { devolverVista(SALTO.base); } catch (e) { /* nada */ }
  }
  async function moverA(x, y, tr) {   // tr (sólo el clic de envío): los tramos «ratón» y «eco» del armado (0.7.2.13)
    if (alarma) throw new Stop(alarma.motivo);
    let r = await bg({ type: 'mover', x: Math.max(0, x - 4) * escala, y: Math.max(0, y - 4) * escala });
    if (!r.ok) throw new Error('Clic real: ' + r.error);
    await raw(40);
    ultimoMov = null;
    r = await bg({ type: 'mover', x: x * escala, y: y * escala });
    if (!r.ok) throw new Error('Clic real: ' + r.error);
    if (tr) tramo('ratón');
    await esperarEco(() => !!ultimoMov, 600);   // (0.7.2.13) por EVENTO, con tope (también el hover: «acercar el ratón»)
    if (tr) tramo('eco');
    return ultimoMov;
  }
  async function hover(el) {
    centrar(el, false, 'acercar el ratón');   // (H5) sólo si no se ve: si no, la vista de Leandro saltaba en cada hover
    await raw(150);
    const c = centro(el);
    return moverA(c.x, c.y);
  }
  // o (sólo el envío): antes() anota «el clic sale» ANTES de mandarlo · ultimo() = el último chequeo, sin esperas
  // (si falla, desmarcar() borra la marca: no salió nada)
  // (0.7.2.13, coordinador 05-11) el clic de ENVÍO con la pestaña OCULTA y la escala ya confirmada sale sin esperas: sin el raw(200)
  // tras centrar, sin el raw(40) del acercamiento ni el eco del ratón (con la pestaña oculta cada espera era ≥ 1 s; PRUEBA-072F P02:
  // 7 s de clic). Lo que no se mira antes se mira DESPUÉS: dónde cayó el mousedown. Fuera del botón = no salió nada → se repite UNA
  // vez por el camino normal. Sin eco no hay prueba de que no salió: NO se repite (sería un envío doble). clic_oculto_rapido: false = como antes
  async function clicReal(el, que, o) {
    // (0.7.2.17 A4) el panel de la cuenta ABIERTO tapa la caja / el botón: antes de un clic FUERA del panel se cierra con su X
    // (cerrarPanelCuenta: sólo «Cerrar el panel de la cuenta», y espera a que se vaya). Los clics DENTRO del panel (leerSaldo, el
    // cambio de cuenta) no lo cierran. Consumidores: todos los clicReal (envío, caja, ajustes, menús, tarjetas, descargas, proyectos)
    const pv = panelVisible();
    if (pv && !pv.contains(el)) await cerrarPanelCuenta();
    const envio = !!(o && o.antes);
    let rapido = envio && document.hidden && escalaOk && V.clic_oculto_rapido !== false;
    for (let i = 0; i < 4; i++) {
      await gate();
      if (!el.isConnected) throw new Error('Se fue de la página: ' + que);
      centrar(el, i > 0, que);   // (H5) sólo si no se ve (el reintento sí lo centra)
      if (!rapido) await raw(200);
      if (envio) tramo('centrar');   // (0.7.2.13) el clic de envío por tramos: centrar · ratón · eco · clic
      if (!vis(el)) throw new Error('No se ve ' + que);
      const { x, y } = centro(el);
      if (!contiene(el, document.elementFromPoint(x, y))) { rapido = false; await raw(500); continue; }
      if (rapido) {   // el acercamiento, sin esperar el eco (el clic del SW lleva su propio mouseMoved al punto)
        const r0 = await bg({ type: 'mover', x: Math.max(0, x - 4) * escala, y: Math.max(0, y - 4) * escala });
        if (!r0.ok) throw new Error('Clic real: ' + r0.error);
        tramo('ratón');
      } else {
        const ev = await moverA(x, y, envio);
        if (!ev) throw new Error('El clic real no llega a la página (' + que + ')');
        if (Math.abs(ev.x - x) > 3 || Math.abs(ev.y - y) > 3) {
          escalaOk = false;
          const kx = ev.x > 20 ? (x * escala) / ev.x : null;
          const ky = ev.y > 20 ? (y * escala) / ev.y : null;
          const k = kx && ky ? (Math.abs(kx - ky) / kx < 0.05 ? (kx + ky) / 2 : null) : kx || ky;
          if (k && k > 0.2 && k < 5) { escala = k; await log('Clic real: escala ' + k.toFixed(3)); }
          continue;
        }
        escalaOk = true;
        if (!contiene(el, ev.t)) { await raw(400); continue; }
      }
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
      clicNuestro = Date.now();   // (0.7.2.13) nuestro mousedown no arma «la barra»
      clicEco = null;
      if (rapido) clicObjetivo = el;
      try {
        const r = await bg({ type: 'clic', x: x * escala, y: y * escala });
        if (r.freno) {   // (lente cuenta) el SW miró la página justo antes de apretar y había un aviso de cuenta: el clic NO salió
          if (o && o.desmarcar) await o.desmarcar();
          cuentaYa();
        }
        if (!r.ok) throw new Error('Clic real: ' + r.error);
        if (rapido) await esperarEco(() => !!clicEco, 1500);   // el mousedown de nuestro clic (por evento; en la práctica llega con el clic)
      } finally {
        clicObjetivo = null;
      }
      if (rapido) {
        const ce = clicEco;
        clicEco = null;
        rapido = false;   // UNA vez: lo que siga va por el camino normal
        if (ce && !ce.dentro && o.desmarcar) {   // cayó en otra cosa (un cartel, un tooltip encima del botón): «Iniciar» no se apretó
          await o.desmarcar();
          await log('· el clic de ' + que + ' (pestaña oculta, sin esperas) cayó en «' + queEs(ce.t) + '», no en el botón: no salió nada — lo repito una vez por el camino normal');
          continue;
        }
        return;
      }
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
    let soltada = false;
    try {
      await new Promise((res, rej) => { mano = { res: () => { soltada = true; res(); }, rej }; });
    } finally {
      mano = null;
      msgEspera = '';
      msPausa += Date.now() - t0;
      CAJA = null;   // (13-11) pasó la mano de Leandro: la caja ya no se sabe
      // (0.7.2.20) la mano CORTADA (Pausa, Frenar, `alternar` de su ítem, freno de cuenta) no pasaba por el setRun de abajo: run.mano
      // quedaba en true para siempre (el panel y `estado` seguían viendo «falta tu mano»). Sin await (nunca trabar el que la cortó);
      // el estado sólo se toca si sigue en «espera» y nadie frenó (el freno escribe el suyo)
      if (!soltada) {
        enSerie(async () => {
          const run = (await leer('run')) || {};
          await S.set({ run: { ...run, mano: false, ...(run.estado === 'espera' && !parar && !alarma ? { estado: pausa ? 'pausa' : 'corriendo', msg: pausa ? pausa.motivo || '' : '' } : {}) } });
        }).catch(silencio);
      }
    }
    await setRun({ estado: pausa ? 'pausa' : 'corriendo', msg: '', mano: false });
  }

  // ------------------------------------------------------------------ que NO se rompa: una falla = ese ítem, no la cola
  async function limpiar() {   // deja Flow como para el próximo envío (menús, listas, ajustes abiertos)
    try {
      if (qsa(X.menu_items_css || '[role=menuitem]').some(vis) || opciones().length) escape();
      await raw(250);
      await cerrarFondo();   // (0.7.0) Flow del 03-11: el Escape sintético no cerró el menú → el fondo de la capa
      if (radios().length) await cerrarAjustes();
    } catch (e) { /* lo que se pueda */ }
  }
  // una falla de PÁGINA (no aparece un botón, un menú, una descarga): el ítem queda en error y la cola sigue;
  // 2 seguidas por el MISMO motivo → pausa sola (¿cambió Flow?). Un paso del mismo tipo que sale bien la borra.
  async function registrarFallo(it, motivo, que) {
    const clave = norm(it ? motivo.split(it.id).join('<id>') : motivo).replace(/\d+/g, 'N');
    fallos = clave === fallos.clave ? { clave, n: fallos.n + 1, que } : { clave, n: 1, que };
    if (fallos.n >= 2) pausarSuave('2 seguidos fallaron igual («' + motivo.slice(0, 90) + '»): ¿cambió Flow? Mirá y tocá Seguir', 'falla');
  }

  // insignias doradas «P02·1» sobre las imágenes que esperan elección
  // (0.7.2 H5) la lista queda guardada y se vuelve a ubicar con el scroll (captura, pasivo) y el resize, en el cuadro siguiente
  // (una vez por cuadro); la de una tarjeta que se fue se esconde
  function pintarInsignias(lista) {   // [{el, texto}]
    if (huerfano) return;   // (0.7.2.13 BAJA 5)
    insigLista = lista.slice();
    dibujarInsignias();
  }
  function dibujarInsignias() {
    const lista = insigLista;
    const sc = scCache && scCache.isConnected ? scCache : null;   // la ventana de la grilla (sin tiles(): esto corre en cada cuadro)
    const cr = sc ? sc.getBoundingClientRect() : null;
    const arriba = cr && cr.height > 0 ? Math.max(0, cr.top) : 0;
    const abajo = cr && cr.height > 0 ? Math.min(innerHeight, cr.bottom) : innerHeight;
    // (0.7.2.13 BAJA 5) primero se leen TODAS las posiciones y después se escribe, y sólo lo que cambió: leer-escribir-leer forzaba
    // un layout por insignia en cada cuadro de scroll, y reescribir lo mismo era trabajo (y mutaciones) para nada
    const rs = lista.map((o) => o.el.getBoundingClientRect());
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
      const r = rs[i];
      const left = Math.round(r.left + 8) + 'px';
      const top = Math.round(r.top + 8) + 'px';
      const disp = o.el.isConnected && r.width > 0 && r.bottom > arriba && r.top < abajo ? 'block' : 'none';
      if (b.textContent !== o.texto) b.textContent = o.texto;
      if (b.style.left !== left) b.style.left = left;
      if (b.style.top !== top) b.style.top = top;
      if (b.style.display !== disp) b.style.display = disp;
    });
    insignias.slice(lista.length).forEach((b) => { if (b.style.display !== 'none') b.style.display = 'none'; });
  }
  function reInsignias() {
    if (insigCuadro || huerfano || !insigLista.length) return;
    const f = () => { insigCuadro = 0; if (!huerfano) { try { dibujarInsignias(); } catch (e) { /* nada */ } } };
    insigCuadro = typeof requestAnimationFrame === 'function' ? requestAnimationFrame(f) : setTimeout(f, 16);
  }
  window.addEventListener('resize', () => reInsignias(), { passive: true });
  function quitarInsignias() { insigLista = []; insignias.splice(0).forEach((b) => b.remove()); }

  // ------------------------------------------------------------------ ajustes y modelo — v1
  // (0.7.0) las DOS variantes de Flow conviven: la del 26-10 («Activador de ajustes», «Vídeo», 4/6/8 s) y la del 03-11
  // («Botón de configuración», «Video», resolución 360p/720p y 4·6·8·10 s SÓLO en Omni). sel.ajustes.textos sigue igual y
  // es lo primero; textos_sustitutos (por etiqueta) se prueba después; textos_nuevos = radios que sólo trae la del 03-11
  // (se reconocen, no reemplazan nada). Un radio del 03-11 trae un ícono DETRÁS del texto («360p info»): sel.ajustes.sufijos
  const AJ = () => SEL.sel.ajustes || {};
  const sustDe = (label) => { const m = AJ().textos_sustitutos || {}; return Array.isArray(m[label]) ? m[label] : []; };
  const ETIQUETAS = () => {
    const t = AJ().textos || [];
    return [...t, ...t.flatMap(sustDe), ...(AJ().textos_nuevos || [])].map(norm);
  };
  const SUFIJOS = () => (AJ().sufijos || []).map(norm).filter(Boolean);
  const sinSufijo = (t) => { for (const s of SUFIJOS()) if (t.endsWith(' ' + s)) return t.slice(0, -(s.length + 1)); return t; };
  const igual = (t, l) => t === l || t.endsWith(' ' + l);
  const coincide = (t, label) => { t = norm(t); const l = norm(label); return igual(t, l) || igual(sinSufijo(t), l); };
  const radios = () => {
    const et = ETIQUETAS();
    return qsa(AJ().radios || '[role=radio]').filter((r) => vis(r) && (!et.length || et.some((l) => coincide(txt(r), l))));
  };
  // la etiqueta pedida tal cual (original) y, si no aparece, sus sustitutos en orden — en la misma vuelta
  const radio = (label) => {
    const rs = radios();
    const lista = [label, ...sustDe(label)];
    for (let k = 0; k < lista.length; k++) {
      const e = rs.find((x) => coincide(txt(x), lista[k]));
      if (e) { if (k) notaClave('sel.ajustes.textos «' + label + '»', k); return e; }
    }
    return null;
  };
  // la etiqueta conocida que muestra un radio: «crop_9_16 9:16» → «9:16», «360p info» → «360p»
  const etiquetaDe = (r) => [...(AJ().textos || []), ...(AJ().textos_nuevos || [])].find((l) => coincide(txt(r), l)) || txt(r);
  const botonAjustes = () => buscarCss('sel.ajustes.css', conSust(AJ(), 'css'));
  async function abrirAjustes() {
    if (radios().length) return;
    const b = botonAjustes();
    if (!b) throw new Error('No encuentro el botón de ajustes');
    const t0 = Date.now();
    const oc0 = !!document.hidden;
    pulsar(b);
    try {
      await esperar(() => radios().length > 0, T.timeout_selector_s || 15, 'el panel de ajustes');
    } catch (e) {
      if (e instanceof Aplazar || e instanceof Stop || e instanceof Corte || !/^No aparece el panel de ajustes/.test(String((e && e.message) || ''))) throw e;
      // (0.7.2.14 B, PRUEBA 06-11 «✗ P03-IMG: No aparece el panel de ajustes», con la pestaña oculta tras P01) el clic no abrió el
      // panel. Causa SIN VERIFICAR (¿el clic se perdió / Flow redibujó el botón / el panel no se pinta con la pestaña oculta / los timers
      // frenados?). UN 2.º clic, sólo si el panel no dice estar abierto (aria-expanded ≠ "true": un 2.º clic sobre un panel que se está
      // abriendo lo cerraría) y al botón de AHORA. El renglón y el error dicen lo que falta para saber la causa. Con mandar_oculta
      // false (el default) un envío nunca llega acá con la pestaña oculta (se aplaza antes)
      const b2 = b.isConnected ? b : botonAjustes();
      const exp = b2 ? b2.getAttribute('aria-expanded') : null;
      const diag = 'botón ' + (b.isConnected ? 'el mismo' : b2 ? 'redibujado' : 'no está') + ' · aria-expanded ' + (exp == null ? '-' : exp)
        + ' · capas ' + qsa(X.capa_fondo_css || '.cdk-overlay-backdrop').length + ' · pestaña ' + (oc0 || document.hidden ? 'oculta' : 'a la vista')
        + ' · ' + ((Date.now() - t0) / 1000).toFixed(1) + ' s';
      if (radios().length) return;
      if (!b2 || exp === 'true') throw new Error('No aparece el panel de ajustes (' + diag + ')');
      await log('· el panel de ajustes no se abrió con el clic (' + diag + '): pruebo UNA vez más');
      pulsar(b2);
      try {
        await esperar(() => radios().length > 0, T.timeout_selector_s || 15, 'el panel de ajustes');
      } catch (e2) {
        if (e2 instanceof Aplazar || e2 instanceof Stop || e2 instanceof Corte) throw e2;
        throw new Error('No aparece el panel de ajustes, tampoco con un 2.º clic (' + diag + ')');
      }
    }
    await raw(250);
  }
  // (0.7.0) lo APRENDIDO en esta pestaña: si el botón y el Escape no cerraron el panel y el fondo sí (Flow del 03-11), de ahí en
  // más se va derecho al fondo (≈0,3 s por cierre en vez de ≈1,2 s: con 3 videos a la vez, la diferencia entre llegar o no a
  // mandar el tercero mientras corren los otros). Si el fondo no alcanzó, lo de siempre. Con lo viejo nunca se prende: el
  // botón ya cerró. Sólo si no hay un menú encima (el fondo cerraría ése) y sin el freno de cuenta
  let fondoAjustes = false;
  async function cerrarAjustes() {
    if (!radios().length) return;
    if (fondoAjustes && !capaAbierta() && !alarma && !señalCuenta()) {
      const f = qsa(X.capa_fondo_css || '.cdk-overlay-backdrop').filter(vis).pop();
      if (f) {
        try { pulsar(f); } catch (e) { /* lo de siempre */ }
        await raw(300);
        if (!radios().length) return;
      }
    }
    const b = botonAjustes();
    if (b) pulsar(b);
    await raw(400);
    if (radios().length) escape();
    await raw(300);
    if (radios().length) {
      await cerrarFondo(true);   // (0.7.0) el panel del 03-11 es una capa (cdk-overlay): su fondo, por JS
      if (!radios().length) fondoAjustes = true;
    }
  }
  // (0.7.0) Flow del 03-11 (es-419): un Escape SINTÉTICO no cierra el menú de la tarjeta (la tecla real sí; medido). Si
  // DESPUÉS del Escape de siempre sigue abierto un menú, una lista o (con ajustes=true) el panel de ajustes → un clic por JS
  // en el FONDO de la capa (ext.capa_fondo_css), nunca en otra cosa. Con lo viejo el Escape ya cerró: no hace nada ni espera.
  // Sin throw (se llama desde finally) y con el freno de cuenta, nada
  const capaAbierta = () => qsa((X.menu_items_css || '[role=menuitem]') + ',' + (X.opciones_css || '[role=listbox] [role=option]')).some(vis);
  async function cerrarFondo(ajustes) {
    const abierto = () => (ajustes ? radios().length > 0 : capaAbierta());
    if (!abierto()) return;
    await raw(200);
    if (!abierto() || alarma || señalCuenta()) return;
    const f = qsa(X.capa_fondo_css || '.cdk-overlay-backdrop').filter(vis).pop();
    if (!f) return;
    try { pulsar(f); } catch (e) { return; }
    await raw(300);
  }
  // el Escape de siempre (si hay algo abierto) y, si no alcanzó, el fondo
  async function cerrarCapa() {
    if (!capaAbierta()) return;
    escape();
    await cerrarFondo();
  }
  // (0.7.0) un ajuste PEDIDO que el modelo elegido no ofrece (en la Flow del 03-11 los Veo no tienen duración ni resolución:
  // «4 s» en Veo) → PAUSA sin enviar, con el motivo y lo que sí ofrece. Nunca otro ajuste ni otro modelo en su lugar
  const clase = (l) => (/^\d+ s$/.test(l) ? 'd' : /^\d+p$/.test(l) ? 'p' : /^x\d$/.test(l) ? 'x' : /^\d+:\d+$/.test(l) ? 'r' : '');
  async function pausaAjuste(label, nombreModelo) {
    const k = clase(norm(label));
    const hay = [...new Set(radios().map(etiquetaDe).filter((l) => !k || clase(norm(l)) === k))];
    const motivo = 'El modelo ' + nombreModelo + ' no ofrece «' + label + '» en Flow (' + (hay.length ? 'ofrece: ' + hay.join(' · ') : 'no ofrece ninguno de ésos')
      + '): no mando nada con otro ajuste ni otro modelo (regla de Leandro). Mirá Flow y tocá Seguir';
    await cerrarAjustes();
    await log('⏸ AJUSTE: ' + motivo);
    pausarSuave(motivo, 'ajuste');
    throw new Aplazar('ajuste');
  }
  async function ajuste(label, nombreModelo) {
    await abrirAjustes();
    let r = radio(label);
    // (0.7.0) con el modelo ya elegido, Flow redibuja los radios (resolución / duración): se le da un momento antes de decir «no está»
    if (!r && nombreModelo) r = await blando(esperar(() => radio(label), 3, '«' + label + '»'), null);
    if (!r && nombreModelo) await pausaAjuste(label, nombreModelo);
    if (!r) throw new Error('No encuentro el ajuste «' + label + '»');
    if (r.getAttribute('aria-checked') === 'true') return;
    CAJA = null;   // (13-11) un ajuste cambia: la memoria se vuelve a anotar al cerrar (cajaCerrar)
    pulsar(r);
    await esperar(() => { const x = radio(label); return x && x.getAttribute('aria-checked') !== 'false'; }, 5, 'que quede «' + label + '»');
    await pausaAccion();
  }
  async function modoSigue(label) {
    // (13-11) memoria de la caja: la variante es la que dejé y la imagen quedó en «Inicio» (la prueba de que sigue en Fotogramas) →
    // no se abre el panel. Ingredientes (o sin memoria): como siempre
    const m = label === 'Fotogramas' && !inicioVacio() ? cajaSabe() : null;
    if (m && (m.grupos || {}).variante === norm(label)) return true;
    await abrirAjustes();
    const r = radio(label);
    const v = r ? r.getAttribute('aria-checked') : null;
    await cerrarAjustes();
    return v === null ? null : v === 'true';
  }
  // (0.6.0 v2l) el modelo de VIDEO (CF.MODELO_VIDEO, fijo) que no se puede SELECCIONAR o CONFIRMAR → PAUSA sin enviar, con
  // el motivo en el registro. Nunca otro modelo (ni Fast, ni Quality, ni «Lite» a secas): se espera a que Leandro mire.
  // (0.7.0) ENGANCHE de la parte B: el modelo de video sale SIEMPRE de acá (hoy, el fijo de la 0.6.1); el más barato por cuenta
  // se decide en este único lugar
  // (0.7.1 parte B, regla 03-11) el de 0 créditos o, si no hay, el MÁS BARATO que cumple duración, resolución mínima y proporción:
  // lo elige prepararVideo() por cuenta (modeloElegido); CF.MODELO_VIDEO es el preferido (se prueba primero) y el de las fotos
  // (0.7.2 T1, §2.14) el LP sale del json (sel.modelo.gratis; CF.MODELO_VIDEO es sólo la red) y también su marca (sel.modelo.lp_nombre)
  const MODELO_LP = () => (SEL && SEL.sel.modelo && SEL.sel.modelo.gratis) || CF.MODELO_VIDEO;
  const LP_TXT = () => norm((SEL && SEL.sel.modelo && SEL.sel.modelo.lp_nombre) || 'lower priority');
  const modeloVideo = () => modeloElegido || MODELO_LP();
  async function pausaModelo(que, nombre) {
    const motivo = 'No puedo poner el modelo de video ' + (nombre || modeloVideo()) + ' (' + que + '): no mando nada con otro modelo (regla de Leandro). Mirá Flow y tocá Seguir';
    escape();
    await cerrarFondo();   // (0.7.0) si el Escape sintético no cerró el menú (Flow del 03-11)
    await log('⏸ MODELO: ' + motivo);
    pausarSuave(motivo, 'modelo');
    throw new Aplazar('modelo');
  }
  // (0.7.0) los modelos que ofrece el menú abierto, sin el ícono de adelante ni el de atrás: «volume_up Veo 3.1 - Lite» →
  // «Veo 3.1 - Lite», «🍌 Nano Banana 2.1» → «Nano Banana 2.1». Es lo que se muestra cuando el pedido no está
  const sinIcono = (t) => {
    let s = String(t || '').trim();
    for (let i = 0; i < 2; i++) s = s.replace(/^(?:[a-z][a-z0-9]*(?:_[a-z0-9]+)*|[^\p{L}\p{N}\s[]+)\s+/u, '');
    return s.replace(/\s+(?:[a-z]+(?:_[a-z]+)+|check|done)$/, '').trim();
  };
  // (0.7.2.18, captura 13-11) sin el 2.º renglón de aviso: «Omni 1.1 Flash Dejará de estar disponible el 5 dic» → «Omni 1.1 Flash»
  // (si no, modelo() lo elige y no lo reconoce en el compositor). selectores-v2 modelo_nota_regex
  const sinNota = (t) => t.replace(rx(V.modelo_nota_regex || '\\s+dejar[aá] de estar disponible\\b.*$', 'i'), '').trim();
  const ofrecidos = () => [...new Set(qsa(SEL.sel.modelo.opcion).filter(vis).map((e) => sinNota(sinIcono(txt(e)))).filter(Boolean))];
  // (0.7.1 parte B) sondeo = probar un modelo para el más barato: lo que no se puede poner o confirmar → false (sin pausa: se
  // prueba el siguiente). Sin sondeo, como siempre (el de video elegido que no se pone = pausa)
  async function modelo(nombre, sondeo) {
    const fijo = !sondeo && nombre === modeloVideo();
    const n = norm(nombre);
    const LP = LP_TXT();
    const lp = n.includes(LP);
    const ok = (t) => { t = norm(t); return t.includes(n) && (lp || !t.includes(LP)); };
    let b = qsa(SEL.sel.modelo.css).find(vis);
    if (!b) { await abrirAjustes(); b = qsa(SEL.sel.modelo.css).find(vis); }
    if (!b) { if (sondeo) return false; if (fijo) await pausaModelo('no encuentro el selector de modelo'); throw new Error('No encuentro el selector de modelo'); }
    if (ok(txt(b))) return true;
    pulsar(b);
    const menu = await blando(esperar(() => qsa(SEL.sel.modelo.opcion).some(vis), T.timeout_selector_s || 15, 'el menú de modelos'), false);
    if (!menu) { if (sondeo) return false; if (fijo) await pausaModelo('no se abrió el menú de modelos'); throw new Error('No aparece el menú de modelos'); }
    if (sondeo) modelo.vistos = ofrecidos();
    const ops = qsa(SEL.sel.modelo.opcion).filter((e) => vis(e) && ok(txt(e))).sort((a, c) => txt(a).length - txt(c).length);
    if (!ops.length) {
      // (0.7.0) el nombre que falta Y los que sí hay (la cuenta gratis del 03-11 no tiene «Lower Priority»)
      const hay = ofrecidos();
      const cuales = hay.length ? 'ofrece: ' + hay.join(' · ') : 'el menú vino vacío';
      escape();
      await cerrarFondo();
      if (sondeo) { await log('· ' + nombre + ': Flow no lo ofrece en esta cuenta (' + cuales + ')'); return false; }
      if (fijo) await pausaModelo('Flow no lo ofrece en el menú; ' + cuales, nombre);
      throw Object.assign(new Error('No hay modelo «' + nombre + '» (Flow ' + cuales + ')'), { noOfrece: nombre, cuales });   // (revisión T4 #6)
    }
    CAJA = null;   // (13-11) otro modelo: la memoria se vuelve a anotar al cerrar (cajaCerrar)
    pulsar(ops[0]);
    const listo = await blando(esperar(() => { const x = qsa(SEL.sel.modelo.css).find(vis); return x && ok(txt(x)); }, 5, 'el modelo'), false);
    if (!listo && sondeo) { await log('· ' + nombre + ': lo elegí y el compositor no lo muestra: no lo uso'); return false; }
    if (!listo && fijo) await pausaModelo('lo elegí y el compositor no lo muestra', nombre);
    if (!listo) await log('⚠ no pude confirmar el modelo «' + nombre + '» (el costo igual se lee antes de enviar)');
    await pausaAccion();
    return true;
  }
  // los modelos del menú (abre y cierra; sin elegir nada)
  async function listaModelos() {
    const b = qsa(SEL.sel.modelo.css).find(vis);
    if (!b) return [];
    pulsar(b);
    const menu = await blando(esperar(() => qsa(SEL.sel.modelo.opcion).some(vis), T.timeout_selector_s || 15, 'el menú de modelos'), false);
    const hay = menu ? ofrecidos() : [];
    escape();
    await cerrarFondo();
    return hay;
  }

  // ------------------------------------------------------------------ la grilla: tarjetas terminadas y en curso
  const MENU = () => SEL.sel.menu_tarjeta.css;
  const fuera = (e) => !!e.closest(X.fuera_de_grilla_css || '[role=listbox],[role=menu],[role=dialog]') || !!e.closest('[data-cola-flow]') || noTocar(e);
  // (0.7.0) Flow del 03-11: `flow-batch-info` (a la derecha) trae su PROPIO «Descargar» (sin menú: baja el lote), «Volver a usar» y
  // «Enviar lote a la papelera». NADA de ahí se toca ni se lee como tarjeta (ext.no_tocar_css)
  function noTocar(e) { const c = X.no_tocar_css || 'flow-batch-info'; return !!(e && e.closest && e.closest(c)); }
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
    const malos = rx(V.botones_tarjeta_evitar || 'favorito|petici|opciones|reutilizar|descargar|eliminar|reproducir|play', 'i');   // (0.7.2 T1, §2.14)
    const malos2 = X.titulo_malos_regex_sustitutos || [];   // (0.7.0) los botones de la variante es-419 («Volver a usar la instrucción»…)
    for (const e of qsa('[aria-label]', tile)) {
      const a = (e.getAttribute('aria-label') || '').trim();
      if (a && !malos.test(a) && !algunaRx(malos2, norm(a)) && !GENERICO.test(a)) return a;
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
    // (0.7.2 T1) + las frases de pasajero y políticas (BRIEF §1.2) · cola = «Queued»/«en cola» · tits = títulos de tarjeta de error
    err.push(...listaAv('pasajero'), ...listaAv('politicas'));
    const cola = (X.senales_cola || ['en cola', 'queued']).map(norm).filter(Boolean);
    const tits = listaAv('titulos_tarjeta');
    const titulos = [];
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      const s = n.nodeValue;
      if (!s || s.length > 160) continue;
      const t = norm(s);
      if (!t) continue;
      const lim = !reP.test(s) && !enc.includes(t) && !err.some((e) => t.includes(e)) && errLim.some((e) => t.includes(e));
      const clase = reP.test(s) || enc.includes(t) ? 'curso' : err.some((e) => t.includes(e)) || lim ? 'error' : null;
      if (!clase) { if (tits.includes(t)) titulos.push(n); continue; }
      const el = n.parentElement;
      if (!el || vistos.has(el) || fuera(el) || enComposer(el)) continue;
      // (27-10 v2k) el TOAST de límite de la página (13:14) NO es una tarjeta: si no, era «4 tarjetas de 3» (ambiguo) y, siendo
      // «tarjeta», señalAviso lo salteaba (nunca abría el límite). Sólo cuenta dentro de una celda con botones (13:46: ↻/reuse/basura)
      if (lim && el.closest(avisoCss)) continue;
      vistos.add(el);
      // (0.7.2 T1, BRIEF §2.11) en curso: el número del «NN %» (pct) o «Queued»/«en cola» (cola: nunca rara ni alarma del %)
      // (0.7.2, prueba real 05-11) el número del «NN %» aunque el nodo diga «generando 3 %» (tarjetas de VIDEO; progreso_regex del json)
      marc.push({ el, clase, lim, pct: clase === 'curso' && reP.test(s) ? parseInt((/(\d{1,3})\s?%/.exec(s) || [])[1], 10) : null, cola: clase === 'curso' && cola.includes(t) });
    }
    // (0.7.2 T1, BRIEF §2.1) TÍTULO de tarjeta de error: un nodo cuyo texto ENTERO está en titulos_tarjeta («Failed»…) marca su celda
    // como 'error' aunque el texto del aviso no case nodo por nodo («our <a>policies</a>»). Sólo dentro de una celda con botones,
    // fuera de avisoCss y si esa celda no tiene ya otra señal (medio, «NN %», error, límite). La clase la decide observar (texto entero)
    for (const n of titulos) {
      const el = n.parentElement;
      if (!el || vistos.has(el) || fuera(el) || enComposer(el) || el.closest(avisoCss) || el.closest('button,[role=button]')) continue;
      let celda = null;
      for (let a = el.parentElement, i = 0; a && a !== document.body && i < 12; a = a.parentElement, i++) if (a.querySelector('button,[role=button]')) { celda = a; break; }
      if (!celda || prim.some((c) => celda.contains(c.el)) || marc.some((c) => celda.contains(c.el))) continue;
      vistos.add(el);
      marc.push({ el, clase: 'error', lim: false, titulo: true });
    }
    const todas = prim.concat(marc);
    const cuenta = new Map();
    for (const c of todas) for (let a = c.el.parentElement; a && a !== document.body; a = a.parentElement) cuenta.set(a, (cuenta.get(a) || 0) + 1);
    const z = zonaComposer();
    const nt = X.no_tocar_css || 'flow-batch-info';
    const raiz = (el) => {
      let r = el;
      for (let a = el.parentElement, i = 0; a && a !== document.body && i < 12; a = a.parentElement, i++) {
        if (cuenta.get(a) !== 1 || (z && a.contains(z)) || a.querySelector(nt)) break;   // (0.7.0) una tarjeta nunca abarca flow-batch-info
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
        if (hermana.clase === 'curso') { hermana.pct = c.pct; hermana.cola = c.cola; }
        continue;
      }
      if (porRaiz.has(root)) {
        const o = porRaiz.get(root);
        o.clase = c.clase === 'error' ? 'error' : 'curso';
        if (o.clase === 'curso') { if (Number.isFinite(c.pct)) o.pct = c.pct; o.cola = !!(o.cola || c.cola); }
        continue;
      }
      const o = { el: c.el, clase: c.clase, root, pct: c.pct, cola: c.cola };
      porRaiz.set(root, o);
      out.push(o);
    }
    for (const o of out) {
      o.key = o.clase === 'imagen' ? 'm:' + o.el.getAttribute('data-media-id') : o.clase === 'video' ? claveVideo(o.root, o.el) : null;
      o.srcH = o.clase === 'imagen' ? huella(o.el.currentSrc || o.el.src) : '';
      o.tile = o.root;   // compatibilidad con las funciones de la v1 (menú, ❤, descarga)
    }
    // (0.7.2.13 MEDIA 1) esta carga de la grilla: un proyecto nuevo en la misma pestaña (sin recargar) la vuelve a cargar
    const pr = (/\/project\/([0-9a-f-]{36})/.exec(location.pathname) || [])[1] || null;
    if (pr !== CARGA.proy) { if (CARGA.proy !== undefined) CARGA.vistas.clear(); CARGA.proy = pr; }
    for (const o of out) if (claveMedia(o.key)) CARGA.vistas.add(o.key);
    return out;
  }
  const esFinal = (t) => t.clase === 'imagen' || t.clase === 'video';
  const claveFirme = (k) => !!k && !k.startsWith('e:');
  // (0.7.2.13 MEDIA 1, revisión H4-H5 #1) para «la grilla vino incompleta» sólo valen las claves m: (data-media-id): la u: de un
  // video sale de su src, y Flow se lo cambia (un F5 trae otra URL firmada). CARGA = esta carga de la grilla: las tarjetas m: que ya
  // se vieron en ella. Este content script arranca con la página (document_idle, sin inyección a mano): un F5 = una CARGA nueva
  const claveMedia = (k) => !!k && k.startsWith('m:');
  const CARGA = { proy: undefined, vistas: new Set() };
  const ligado = (A, R) => A === R || A.contains(R) || R.contains(A);
  const tarjetasImagen = () => tiles().filter((t) => t.clase === 'imagen');
  // (0.7.0) el ❤ de la tarjeta: «Eliminar favorito» / «Marcar como favorito» primero; «Quitar de favoritos» / «Agregar a Favoritos»
  // (es-419) si no están
  const FAV = () => SEL.sel.favorito || {};
  const botonFav = (o, campo) => buscarCss('sel.favorito.' + campo, conSust(FAV(), campo), (e) => !noTocar(e), o.tile);
  const esFavorito = (o) => !!botonFav(o, 'si');
  async function botonMenu(o) {
    let b = o.tile.querySelector(MENU());
    if (!b || !vis(b)) {
      await blando(hover(o.tile));
      await raw(600);
      b = o.tile.querySelector(MENU());
    }
    return b;
  }
  // (0.7.0) re = una regex (como siempre) o [original, sustitutos…] con su clave para el registro (ver buscarRx)
  const itemsMenu = () => qsa(X.menu_items_css || '[role=menuitem]').filter((e) => vis(e) && !noTocar(e));
  const itemMenu = (re, clave) => (Array.isArray(re) ? buscarRx(clave, re, itemsMenu()) : itemsMenu().find((e) => rx(re).test(norm(txt(e)))));
  const botones = () => qsa('button, [role=button]').filter((b) => vis(b) && !noTocar(b));
  const botonRx = (re, clave) => (Array.isArray(re) ? buscarRx(clave, re, botones()) : botones().find((b) => rx(re).test(norm(txt(b)))));
  // (0.7.0) «Inicio» del fotograma (es) o «Iniciar» (es-419), siempre ANCLADO ^…$: jamás «Iniciar generación» (= ENVIAR, gasta
  // créditos) — y por las dudas el botón de enviar queda afuera aunque un día su texto calzara. Tampoco la casita (innerText «home»;
  // aria-label «Inicio» en es, «Página principal» en es-419): si un día dijera «home Inicio», ext.inicio_excluir_regex la deja afuera
  const botonInicio = () => {
    const env = SEL.sel.enviar.css;
    const casa = rx(X.inicio_excluir_regex || '^home( |$)');
    return buscarRx('ext.inicio_regex', conSust(X, 'inicio_regex', '^(\\S+ )?inicio$'), botones().filter((b) => !b.matches(env) && !b.closest(env) && !casa.test(norm(txt(b)))));
  };
  // (0.7.0) el ❤ por el menú de la tarjeta (Flow del 03-11 lo lista ahí: «Agregar a Favoritos»). No es fatal: sólo ayuda a la lista
  async function favoritoPorMenu(o) {
    const mb = await botonMenu(o);
    if (!mb) return false;
    pulsar(mb);
    const it = await blando(esperar(() => itemMenu(conSust(X, 'favorito_menu_regex'), 'ext.favorito_menu_regex'), 4, '«Agregar a Favoritos»'));
    if (!it) { await cerrarCapa(); return false; }
    pulsar(it);
    await raw(1200);
    await cerrarCapa();
    return true;
  }
  const botonIngrediente = () =>buscarCss('sel.ingrediente.css', conSust(SEL.sel.ingrediente, 'css'), (e) => vis(e) && !noTocar(e));
  function scrollGrilla() {
    let s = window.scrollY || 0;
    const t = tiles().find(esFinal);
    for (let a = t && t.root.parentElement; a && a !== document.body; a = a.parentElement) {
      if (a.scrollHeight > a.clientHeight + 4 && /(auto|scroll)/.test(getComputedStyle(a).overflowY)) { s += a.scrollTop; break; }
    }
    return s;
  }

  // ------------------------------------------------------------------ ingredientes / fotograma — v1
  // (prueba real 05-11) la Flow real muestra también los ingredientes de cada tanda VIEJA en la grilla (flow-batch-info ›
  // .ingredients-list, ícono «add»: tocarlo los AGREGA a la petición). Sólo cuentan los de la petición: nunca los de no_tocar_css.
  const chips = () => qsa(X.chip_css).filter((c) => vis(c) && !noTocar(c));
  const opciones = () => qsa(X.opciones_css || '[role=listbox] [role=option]').filter(vis);
  // la cruz de un ingrediente (img[alt=cancel] o el mat-icon «cancel», ext.chip_quitar_textos); sin cruz (13-11: el que quedó en un
  // fotograma de Vídeo) se toca el ingrediente mismo. Un «add» NUNCA. La elección: CF.quitarDeChip (comun.js)
  // (28-11 MAYLEN, ~40 % «No encuentro la cruz…» al pasar del b-roll con madre a Vídeo; el reintento andaba = timing) antes: SÓLO
  // chips()[0], una mirada, y error. Ahora (CF.quitarDeChips): un «add» no cuenta (no es un ingrediente de la petición), la cruz se
  // busca en TODOS los chips; sin cruz se acerca el ratón (la cruz es un hover-icon) y se vuelve a mirar tras cada espera de
  // ext.chip_quitar_esperas_ms (0,6 / 1,2 / 2,5 s); recién en la última vuelta se toca el ingrediente (respaldo 13-11) y, si ni eso,
  // el error (con lo que había, para la próxima). Un clic que no lo sacó vuelve a intentarse (hasta 10 vueltas), no corta
  const ingredientes = () => chips().filter((c) => !CF.chipEsAgregar(c, X));
  const descChips = () => chips().map((c) => '«' + String(c.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 30) + '»' + (CF.chipEsAgregar(c, X) ? ' (add)' : '')).join(', ');
  async function quitarChips() {
    const esperas = (Array.isArray(X.chip_quitar_esperas_ms) && X.chip_quitar_esperas_ms.length ? X.chip_quitar_esperas_ms : CF.CHIP_ESPERAS_MS).map(Number);
    // (0.7.2.42, 29-11 «No encuentro la cruz…» intermitente: la ✕ sólo aparece con hover) RONDAS (ext.chip_quitar_rondas, 2): si la
    // 1.ª no la ve (hover sólo en el 1.º ingrediente), la 2.ª saca el ratón, lo pasa por CADA ingrediente y vuelve a mirar tras cada
    // espera; recién después de la última ronda, el respaldo (tocarlo) y el error
    const rondas = Math.max(1, +X.chip_quitar_rondas || 2);
    for (let i = 0; i < 10 && ingredientes().length; i++) {
      let q = null;
      for (let ronda = 0; ronda < rondas && !q; ronda++) {
        const ultima = ronda === rondas - 1;
        if (ronda > 0) { await blando(Promise.resolve().then(() => moverA(2, 2))); await raw(250); }   // el ratón afuera: el hover vuelve a entrar
        for (let r = 0; r <= esperas.length && !q; r++) {
          q = CF.quitarDeChips(ingredientes(), X, ultima && r === esperas.length);
          if (q || r === esperas.length) break;
          const cs = ingredientes();
          const c0 = ronda === 0 ? cs[0] : ingredientes()[(r % Math.max(1, cs.length))];
          if (c0) await blando(hover(c0));
          await raw(esperas[r]);
          if (!ingredientes().length) return;
        }
        if (!q && !ultima) await log('· no veo la cruz del ingrediente (ronda ' + (ronda + 1) + ' de ' + rondas + '): paso el ratón por cada uno y miro de nuevo');
      }
      if (!q) throw new Error('No encuentro la cruz para sacar el ingrediente (tras ' + esperas.length + ' esperas; chips: ' + descChips() + ')');
      if (q.como === 'tocar') await log('· sin la cruz del ingrediente tras ' + esperas.length + ' esperas: lo toco (respaldo 13-11)');
      const n = ingredientes().length;
      await clicReal(q.el, q.como === 'cruz' ? 'la cruz del ingrediente' : 'el ingrediente (se quita al tocarlo)');
      await blando(esperar(() => ingredientes().length < n, 6, 'que se vaya el ingrediente'));
      await pausaAccion();
    }
    if (ingredientes().length) throw new Error('No aparece que se vaya el ingrediente (10 vueltas; chips: ' + descChips() + ')');
  }
  // (0.7.2.31) + la HUELLA (srcH, la que guarda en_flow.elegida) después de la clave · soloClave (desdeAbajo): con clave o huella,
  // SÓLO por ellas — bajando la grilla aparecen otras imágenes con el mismo nombre (una regenerada); sin las dos, el nombre como siempre
  function buscarTarjeta(ref, soloClave) {
    const ts = tarjetasImagen();
    if (ref.key) {
      const t = ts.find((o) => o.key === ref.key);
      if (t) return t;
    }
    if (ref.srcH) {
      const m = ts.filter((o) => o.srcH === ref.srcH);
      if (m.length === 1) return m[0];
    }
    if (soloClave && (ref.key || ref.srcH)) return null;
    if (ref.titulo) {
      const t = norm(ref.titulo);
      const m = ts.filter((o) => (ref.exacto ? norm(tituloTarjeta(o.tile)) === t || norm(o.el.getAttribute('alt') || '') === t
        : norm(tituloTarjeta(o.tile) + ' ' + (o.el.getAttribute('alt') || '')).includes(t)));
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
    // (0.7.2.18, captura 13-11) ref.exacto (adjuntos e «Iniciar» de la cola del doc): la búsqueda de Flow es por PEDAZO y deja
    // preseleccionada la 1.ª fila; cada opción trae un genérico con el NOMBRE entero (en pantalla, cortado) y otro con el tipo.
    // Vale sólo la opción con un texto (hoja), alt o aria-label IGUAL al nombre; ninguna o más de una = null (→ la mano)
    // (0.7.2.25, Flow nueva 22-11) la lista del «+» trae también VIDEOS (pestañas Todo · Imágenes · Vídeos…; el genérico del tipo
    // dice «Vídeo»/«Video»): un video con el MISMO nombre que la imagen no la deja en empate → se descarta (sólo si hay empate)
    const sinVideos = (m) => { if (m.length < 2) return m; const f = m.filter((o) => !qsa('*', o).some((e) => !e.children.length && /^video$/.test(norm(e.textContent)))); return f.length ? f : m; };
    if (ref.exacto) {
      const igual = (o) => [o, ...qsa('*', o)].some((e) => (!e.children.length && norm(e.textContent) === t) || norm(e.getAttribute('aria-label') || '') === t || norm(e.getAttribute('alt') || '') === t);
      const m = sinVideos(ops.filter(igual));
      return m.length === 1 ? m[0] : null;
    }
    const cat = (o) => norm(txt(o) + ' ' + (o.getAttribute('aria-label') || '') + ' ' + qsa('img[alt]', o).map((i) => i.getAttribute('alt')).join(' '));
    let m = ops.filter((o) => cat(o).includes(t));
    if (m.length > 1) {   // (lente nombres) «sujeto» también calza con «sujeto2»: el nombre ENTERO gana antes que el ❤
      const ex = m.filter((o) => (' ' + cat(o) + ' ').includes(' ' + t + ' '));
      if (ex.length) m = ex;
    }
    m = sinVideos(m);
    if (m.length > 1) {
      const f = m.filter((o) => /(^| )favorite( |$)/.test(norm(txt(o))));
      if (f.length) m = f;
    }
    return m.length === 1 ? m[0] : null;
  }
  const inicioVacio = () => {
    const b = botonInicio();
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
    const it = await blando(esperar(() => itemMenu(conSust(X, 'anadir_menu_regex', 'anadir a (la )?peticion'), 'ext.anadir_menu_regex'), 5, '«Añadir a la petición»'));
    if (!it) { escape(); await cerrarFondo(); return false; }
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
  // (0.7.2.13, coordinador 05-11; captura de Leandro) el RESPALDO de la lista: si la imagen no está entre las que trae (Flow pone
  // primero las recientes y los títulos se repiten), ANTES de escribir en «Buscar recursos» se ordena por «Favoritos» (la elegida
  // siempre tiene ❤) y se toca la pestaña «Imágenes» si se sabe cuál estaba elegida. El orden y la pestaña vuelven a como estaban
  // ANTES de «Añadir a petición» (la elegida queda elegida). Sin el desplegable (otra Flow): como antes, sin error.
  // SIN VERIFICAR en Flow real: los textos y selectores son ext.lista_* (selectores.json), comparados sin tildes ni íconos
  const sinIconos = (s) => ' ' + norm(s).split(' ').filter((w) => w && !/_|^[▴▾▲▼⏶⏷]$/.test(w) && !(X.lista_iconos || ['check', 'done']).includes(w)).join(' ') + ' ';
  const textoSI = (e) => sinIconos(txt(e)).trim();
  function panelRecursos() {   // lo que envuelve «Buscar recursos» y las opciones de la lista
    const c = cajaRecursos();
    if (!c) return null;
    const o = opciones()[0];
    let p = c.parentElement;
    while (o && p && p !== document.body && !p.contains(o)) p = p.parentElement;
    return p && p !== document.body ? p : c.parentElement;
  }
  function ordenLista() {   // el desplegable del orden («Recientes ▴»)
    const P = panelRecursos();
    if (!P) return null;
    const cs = qsa(X.lista_orden_css || 'button, [role=button], [role=combobox], mat-select', P).filter((e) => vis(e) && !noTocar(e) && !e.closest('[role=option]'));
    return buscarRx('ext.lista_orden_regex', conSust(X, 'lista_orden_regex', '^(\\S+ )?(recientes|mas usados|mas recientes|mas antiguos|favoritos)$'), cs, textoSI);
  }
  const itemsOrden = (dd) => qsa(X.lista_orden_items_css || '[role=option], [role=menuitem], [role=menuitemradio], mat-option')
    .filter((e) => vis(e) && e !== dd && !dd.contains(e) && !e.contains(dd) && !e.querySelector('img') && !noTocar(e));
  async function ponerOrden(cual, que) {   // abre el desplegable y toca cual(ítems) → true si el desplegable quedó en ése
    const dd = ordenLista();
    if (!dd) return false;
    await clicReal(dd, 'el orden de la lista');
    const it = await blando(esperar(() => cual(itemsOrden(dd)), 4, que));
    if (!it) { await blando(clicReal(dd, 'el orden de la lista (cerrarlo)')); return false; }
    const t = textoSI(it);
    await clicReal(it, que);
    return !!(await blando(esperar(() => { const d2 = ordenLista(); return !!d2 && textoSI(d2) === t; }, 4, que + ' puesto'), false));
  }
  const pestanaElegida = (e) => !!e && (['aria-selected', 'aria-pressed'].some((a) => e.getAttribute(a) === 'true') || !!(e.getAttribute('aria-current') && e.getAttribute('aria-current') !== 'false'));
  function pestanas() {   // {im: «Imágenes», antes: la elegida ahora (null = no se sabe: no se toca)}
    const P = panelRecursos();
    if (!P) return null;
    const cs = qsa(X.lista_pestanas_css || '[role=tab], button, [role=button], a, li', P).filter((e) => vis(e) && !noTocar(e) && !e.closest('[role=option]') && !e.querySelector('img'));
    const im = buscarRx('ext.lista_pestana_regex', conSust(X, 'lista_pestana_regex', '^(\\S+ )?imagenes$'), cs, textoSI);
    if (!im) return null;
    return { im, antes: cs.filter((e) => e.parentElement === im.parentElement).find(pestanaElegida) || null };
  }
  async function filtrarFavoritos() {   // → {orden, pestana…} lo de antes (para devolverlo) · null = no hay con qué filtrar (como antes)
    const dd = ordenLista();
    if (!dd) return null;
    const favRx = conSust(X, 'lista_favoritos_regex', '^(\\S+ )?favoritos$');
    if (algunaRx(favRx, textoSI(dd))) return null;   // ya está en «Favoritos»: no hay más que filtrar
    const f = { orden: textoSI(dd), pestana: null, pestanaTx: '', devuelto: false };
    if (!(await ponerOrden((its) => buscarRx('ext.lista_favoritos_regex', favRx, its, textoSI), '«Favoritos» en el orden de la lista'))) {
      await devolverOrden(f);
      return null;
    }
    const p = pestanas();
    if (p && p.antes && p.antes !== p.im) {
      f.pestana = p.antes;
      f.pestanaTx = textoSI(p.antes);
      await clicReal(p.im, 'la pestaña «Imágenes»');
      await raw(300);
    }
    await log('· no la veo en la lista: la busco en «Favoritos»' + (f.pestana ? ' · «Imágenes»' : ''));
    return f;
  }
  async function devolverOrden(f) {   // el orden y la pestaña como estaban (antes de cerrar la lista)
    if (!f || f.devuelto) return;
    f.devuelto = true;
    if (f.pestana) {
      const p = pestanas();
      const e = f.pestana.isConnected ? f.pestana : p && [...p.im.parentElement.children].find((x) => textoSI(x) === f.pestanaTx);
      if (e && !pestanaElegida(e)) await blando(clicReal(e, 'la pestaña de antes'));
    }
    const dd = ordenLista();
    if (!dd || textoSI(dd) === f.orden) return;
    if (!(await blando(ponerOrden((its) => its.find((e) => textoSI(e) === f.orden), 'el orden de antes en la lista'), false)))
      await log('⚠ no pude devolver el orden de la lista de recursos a «' + f.orden + '»: quedó en «Favoritos» (cambialo a mano si molesta)');
  }
  async function porLista(ref, antes, modo) {   // → true | 'favoritos' (la encontró con el filtro) | false
    const abridor = modo === 'Fotogramas' ? botonInicio() : botonIngrediente();
    if (!abridor) return false;
    await clicReal(abridor, modo === 'Fotogramas' ? '«Inicio»' : '«Añadir ingredientes»');
    if (!(await blando(esperar(() => opciones().length > 0, T.timeout_selector_s || 15, 'la lista de recursos'), false))) {
      await cerrarRecursos();   // (0.7.2 hotfix H4) vacía (el proyecto sin imágenes): antes quedaba ABIERTA y tapaba el drop de la subida
      return false;
    }
    await pausaAccion();
    let op = opcionDe(ref);
    let fav = null;
    try {
      if (!op) {   // (0.7.2.13) antes de escribir en la búsqueda: «Favoritos»
        fav = await blando(filtrarFavoritos());
        if (fav) op = await blando(esperar(() => opcionDe(ref), 4, 'la imagen en «Favoritos»'));
        if (!op && fav) { await devolverOrden(fav); fav = null; }   // la búsqueda va sobre la lista de siempre
      }
      if (!op && ref.titulo) {
        const caja = qsa(X.buscar_recursos_css || "input[placeholder*='Buscar recursos']").find(vis);
        if (caja) {
          await escribirEn(caja, ref.titulo);
          op = await blando(esperar(() => opcionDe(ref), 6, 'la imagen en la lista'));
        }
      }
      if (!op) { escape(); await cerrarFondo(); return false; }
      await clicReal(op, 'la imagen de la lista');
      await pausaAccion();
      if (fav) await devolverOrden(fav);   // (0.7.2.13) antes de cerrar: el orden y la pestaña como estaban
      const anadir = () => botonRx(conSust(X, 'anadir_boton_regex', '^(\\S+ )?anadir a (la )?peticion$'), 'ext.anadir_boton_regex');
      let conf = await blando(esperar(anadir, 4, '«Añadir a petición»'));
      if (!conf && fav && chips().length <= antes) {   // Flow soltó la imagen al volver al orden de antes: otra vez por «Favoritos», y ahí queda
        const f2 = await blando(filtrarFavoritos());
        const op2 = f2 && (await blando(esperar(() => opcionDe(ref), 4, 'la imagen en «Favoritos»')));
        if (op2) { await clicReal(op2, 'la imagen de la lista'); await pausaAccion(); conf = await blando(esperar(anadir, 4, '«Añadir a petición»')); }
        if (conf) await log('⚠ la lista de recursos quedó ordenada por «Favoritos»: al volver al orden de antes Flow soltaba la imagen (cambialo a mano si molesta)');
      }
      if (conf) { await clicReal(conf, '«Añadir a petición»'); await pausaAccion(); }
      const ok = !!(await blando(esperar(() => chips().length > antes, 6, 'el ingrediente'), false));
      return ok && fav ? 'favoritos' : ok;
    } finally {
      if (fav && !fav.devuelto && cajaRecursos()) await blando(devolverOrden(fav));
    }
  }
  // (0.7.2.13, coordinador 05-11) la tarjeta YA se ve: su centro a la vista (dentro de la grilla que scrollea) y sin nada encima =
  // el criterio de centrar(): el hover y los 3 puntitos no mueven la página. (Fuera de la ventana, elementFromPoint no ve nada)
  function tarjetaSeVe(o) {
    const el = o && o.tile;
    if (!el || !el.isConnected) return false;
    const r = el.getBoundingClientRect();
    if (!(r.width > 0 && r.height > 0)) return false;
    const x = r.left + r.width / 2;
    const y = r.top + r.height / 2;
    const sc = scroller();
    const q = sc && sc.getBoundingClientRect();
    if (q && q.height > 0 && (y < q.top || y > q.bottom || x < q.left || x > q.right)) return false;
    return contiene(el, document.elementFromPoint(x, y));
  }
  // el ORDEN para poner una imagen de la grilla en la petición sin mover la página de Leandro (él prefiere los 3 puntitos: «es más
  // práctica»): (1) la tarjeta ya se ve → su menú, como siempre · (2) no se ve o no está cargada → la lista del «+» (no mueve la
  // grilla; con «Favoritos» si hace falta) · (3) sólo si la lista falla → el menú trayendo la tarjeta (centrar/hover): la vista de
  // Leandro vuelve al terminar el paso (conVista) con su renglón «↕ … (nosotros: …)» si saltó. Después, la subida / la mano
  const COMO_PUSE = { menu: 'el menú de la tarjeta', lista: 'la lista', favoritos: 'la lista (filtrada por «Favoritos»)', lejos: 'el menú de la tarjeta (no se veía: la traje a la vista)', abajo: 'el menú de la tarjeta (estaba abajo en la grilla: bajé a buscarla)' };
  // (0.7.2.38, en vivo 23-11 CHIARA: «la encontré bajando… su menú no la puso en la petición» → «No encuentro «CH MADRE FAMILIA»»)
  // true = la TARJETA apareció y su menú no la puso (no es que no esté): la mano lo dice así (ponerImagen, op.mano como función)
  let TARJETA_SIN_PONER = false;
  async function ponerDeGrilla(t, ref, antes, modo) {   // → 'menu' | 'lista' | 'favoritos' | 'lejos' | 'abajo' | false
    TARJETA_SIN_PONER = false;
    const ve = !!t && tarjetaSeVe(t);
    if (ve && (await blando(porMenu(t, antes, modo), false))) return 'menu';
    const l = await blando(porLista(ref, antes, modo), false);
    if (l) return l === 'favoritos' ? 'favoritos' : 'lista';
    if (ve) { TARJETA_SIN_PONER = true; return false; }   // su menú ya falló con la tarjeta a la vista
    const t2 = buscarTarjeta(ref) || (t && t.tile.isConnected ? t : null);
    if (t2) { const r = await blando(porMenu(t2, antes, modo), false); if (!r) TARJETA_SIN_PONER = true; return r ? 'lejos' : false; }
    return (await desdeAbajo(ref, antes, modo)) ? 'abajo' : false;   // (0.7.2.31) no está en el DOM: la grilla es perezosa
  }
  // (0.7.2.31, FORMATOS-13 23-11 «F13 p02 PRODUCTO» / «MADRE HOMBRE») la grilla de Flow es PEREZOSA y VIRTUAL (`mirar`: 7 tarjetas
  // y «Cargando…» con ~120 en el proyecto; Flow ordena por última modificación): una elegida de hace horas no está en el DOM, ni en
  // la lista del «+», y la búsqueda de recursos no busca por nombre → antes, la mano (un F5 no alcanza). Ahora se baja la grilla
  // de a pasos (ponerPos: cuenta como movimiento nuestro, observar no lo toma por «grilla inestable») hasta que su tarjeta se
  // dibuja — por su CLAVE / huella si las tiene (soloClave), si no por su nombre —, se pone por su menú (porMenu, como 'lejos') y
  // la grilla VUELVE a donde estaba ANTES del envío (aunque devolver_vista sea false: con la grilla abajo y virtual, la llegada no
  // vería las tarjetas nuevas de arriba). Patrón: conBarra (vistaAhora → ponerPos → devolverVista en el finally + su renglón).
  // Tope: ext.buscar_abajo_s (90 s) · paso = ext.buscar_abajo_paso (0,8 × la altura de la grilla) · en el fondo espera
  // ext.buscar_abajo_carga_s (4 s) a que cargue más; si no crece = el final de la grilla. buscar_abajo: false = como antes (la mano)
  // (0.7.2.34, 02:09 en vivo: 481 pasos, 183 s, 3244 tarjetas buscando el ID CRUDO de una imagen pedida DE NUEVO → «actividad
  // inusual», FRENO TOTAL) tope BAJO por defecto (25 pasos / 30 s) y NUNCA por el id de la cola (ref.soloId de refDe: sin clave,
  // huella ni nombre en Flow no hay nada que reconocer; buscarlo recorría la grilla entera)
  // (0.7.2.36) `hacer` (opcional, reelegirPuente): lo que se hace con la tarjeta encontrada en vez de ponerla en la petición → su
  // verdad = ok. Sin `hacer`, como siempre (porMenu)
  async function desdeAbajo(ref, antes, modo, hacer) {
    if (X.buscar_abajo === false || !(ref.key || ref.srcH || ref.titulo)) return false;
    if (ref.soloId) { await log('↓ no bajo la grilla a buscar «' + ref.titulo + '»: no tengo su tarjeta (ni clave, ni huella, ni su nombre en Flow; sólo el id de la cola)'); return false; }
    const v = vistaAhora();
    if (!v.sc && !paginaScrollea()) return false;
    const nom = ref.titulo || ref.key || ref.srcH;
    const busca = () => { const o = buscarTarjeta(ref, true); return o && o.tile && o.tile.isConnected ? o : null; };
    const tope = (Number(X.buscar_abajo_s) || 30) * 1000;   // (0.7.2.34) era 180
    const carga = Number(X.buscar_abajo_carga_s) || 4;
    const frac = Number(X.buscar_abajo_paso) || 0.8;
    const quieto = Number(X.buscar_abajo_quieto_ms) || 250;   // (0.7.2.32) el paso sigue cuando la grilla dejó de cambiar
    const cadaLog = Number(X.buscar_abajo_log_pasos) || 25;
    const y0 = v.sc ? v.y : v.wy;
    const t0 = Date.now();
    await log('↓ «' + nom + '» no está cargada en la grilla: la bajo a buscarla (' + (ref.key ? 'por su clave' : ref.srcH ? 'por su huella' : 'por su nombre')
      + ', hasta ' + Math.round(tope / 1000) + ' s; después vuelve a donde estaba)');
    pararVigiaVista();
    if (SALTO) SALTO.callar = true;   // este salto lo cuentan los renglones «↓» (como conBarra)
    let pasos = 0;
    let t = null;
    let motivo = 'el tope de ' + Math.round(tope / 1000) + ' s';
    let ok = false;
    let trabada = 0;
    // (0.7.2.32, en vivo 23-11: 96 pasos en 90 s sin llegar) lo que se recorrió, para el renglón: claves distintas vistas, la última
    // tarjeta (su nombre dice hasta qué hora de Flow llegó) y dónde quedó la barra
    const vistas = new Set();
    let ultima = '';
    const sc0 = () => (v.sc && v.sc.isConnected ? v.sc : scroller());
    const dondeTx = () => { const s = sc0(); const se = document.scrollingElement; return Math.round(posDe(s)) + ' de ' + Math.round(s ? s.scrollHeight : se ? se.scrollHeight : 0) + ' px'; };
    const anotar = () => { for (const o of tiles()) if (o.key && !vistas.has(o.key)) { vistas.add(o.key); ultima = tituloTarjeta(o.tile) || ultima; } };
    const firma = () => tiles().map((o) => o.key || '?').join(',');
    // (0.7.2.32) antes se esperaban 0,8 s FIJOS por paso aunque no estuviera (96 × 0,94 s): ahora se sigue apenas la grilla deja de
    // cambiar (las tarjetas dibujadas iguales durante `quieto` ms; tope 1,2 s). Una tarjeta que se sigue dibujando no se saltea
    const asentada = () => { let f = null, desde = 0; return () => { if (busca()) return true; const g = firma(); const ahora = Date.now(); if (g !== f) { f = g; desde = ahora; return false; } return ahora - desde >= quieto; }; };
    try {
      for (;;) {
        await gate();   // pausa / frenar / alarma: corta acá (Corte)
        anotar();
        if ((t = busca())) break;
        if (Date.now() - t0 > tope) break;
        if (pasos >= (Number(X.buscar_abajo_pasos) || 25)) { motivo = pasos + ' pasos'; break; }   // (0.7.2.34) era 600
        const sc = sc0();
        const se = document.scrollingElement;
        const pos = posDe(sc);
        const alto = sc ? sc.clientHeight : innerHeight;
        const total = sc ? sc.scrollHeight : se ? se.scrollHeight : 0;
        if (pos + alto >= total - 4) {   // el fondo: que cargue más (o que aparezca), si no = el final de la grilla
          const mas = await blando(esperar(() => busca() || (sc ? sc.scrollHeight : se ? se.scrollHeight : 0) > total + 4, carga, 'más tarjetas abajo', 200), null);
          if (!mas) { motivo = 'el final de la grilla'; break; }
          continue;
        }
        ponerPos(sc, pos + Math.max(150, Math.round(alto * frac)), 'buscar «' + nom + '» abajo');
        pasos++;
        // (0.7.2.32) la barra no bajó (otro contenedor, la grilla la frena): 3 seguidas = no sigo gastando el tope
        if (Math.abs(posDe(sc) - pos) < 2) { if (++trabada >= 3) { motivo = 'la grilla no baja (la barra queda en ' + Math.round(pos) + ' px)'; break; } } else trabada = 0;
        await blando(esperar(asentada(), 1.2, '«' + nom + '» en la grilla', 80), null);   // que se dibuje lo nuevo
        if (pasos % cadaLog === 0) { anotar(); await log('↓ … sigo bajando: ' + pasos + ' pasos (' + ((Date.now() - t0) / 1000).toFixed(0) + ' s) · ' + dondeTx() + ' · ' + vistas.size + ' tarjetas vistas' + (ultima ? ' · la última «' + ultima.slice(0, 50) + '»' : '')); }
      }
      if (!t) return false;
      await log('↓ la encontré bajando ' + pasos + ' paso' + (pasos === 1 ? '' : 's') + ' (' + ((Date.now() - t0) / 1000).toFixed(1) + ' s)' + (hacer ? '' : ': la pongo por su menú'));
      ok = !!(await blando(hacer ? hacer(t) : porMenu(t, antes, modo), false));
      return ok;
    } finally {
      const dondeAntes = dondeTx();   // hasta dónde bajó (antes de volver)
      const r = devolverVista(v);
      const sc = v.sc && v.sc.isConnected ? v.sc : v.sc ? scroller() : null;
      if (r !== 'leandro' && !huerfano && Math.abs(posDe(sc) - y0) >= 2) ponerPos(sc, y0, 'devolver la vista');   // aunque devolver_vista sea false
      if (!t) await blando(log('↓ no encontré «' + nom + '»' + (ref.key ? ' (' + ref.key.slice(0, 14) + '…)' : '') + ' bajando la grilla (' + pasos + ' pasos, ' + ((Date.now() - t0) / 1000).toFixed(1) + ' s, cortó ' + motivo
        + ' · llegué a ' + dondeAntes + ' · ' + vistas.size + ' tarjetas vistas' + (ultima ? ', la última «' + ultima.slice(0, 50) + '»' : '') + ')'
        + (r === 'leandro' ? ': la moviste vos, no la devuelvo' : ': te devolví la vista')));
      else if (!ok && !hacer) { TARJETA_SIN_PONER = true; await blando(log('↓ la encontré abajo pero su menú no la puso en la petición: te devolví la vista')); }
    }
  }
  // op (0.7.2.18, los adjuntos de la cola del doc) = {sinSubir, mano}: sinSubir = nunca la subida automática (aunque sea el
  // producto); mano = el texto de la PAUSA cuando no está en el proyecto. Sin op, como siempre
  async function ponerImagen(ref, modo, que, idRef, op) {
    const antes = chips().length;
    let como = null;
    // (27-10 v2g) el PRODUCTO: si ya lo subí a este proyecto, lo busco por su tarjeta (clave/huella), no sólo por el nombre
    const esProducto = !ref.key && !!X.producto_nombre && norm(String(ref.titulo || '').replace(/\.(png|jpe?g|webp)$/i, '')) === norm(X.producto_nombre);   // (captura 13-11) «productoMentra.png»
    if (esProducto) ref = (await productoConocido()) || ref;
    const t = buscarTarjeta(ref);
    let sub = null;
    const por = await ponerDeGrilla(t, ref, antes, modo);   // (0.7.2.13) los 3 puntitos sólo si la tarjeta ya se ve; si no, la lista
    if (por) como = COMO_PUSE[por];
    else if (esProducto && !(op && op.sinSubir) && (sub = await subirProducto(modo, antes)).ok) como = 'la subida automática (' + V.producto_archivo + ')';
    else if (!esProducto && idRef && !(op && op.sinSubir) && (sub = await resubirElegida(idRef, modo, antes)).ok) como = 'la re-subida del disco (' + sub.ruta + ')';   // (0.7.2.35 B)
    else {
      if (sub && !sub.ok) await log('· ' + que + ': no lo subí solo (' + sub.motivo + '): te pido la mano');
      await pedirMano(sub && sub.chipPuesto && esProducto ? 'Subí ' + X.producto_nombre + ' y lo puse, pero no pude confirmar que el ingrediente sea ése: revisalo en la petición y tocá Seguir'
        : (op && (typeof op.mano === 'function' ? op.mano(TARJETA_SIN_PONER) : op.mano)) || 'Poné ' + que + (ref.titulo ? ' («' + ref.titulo + '»)' : '') + ' y tocá Seguir');
      if (chips().length <= antes) throw new Error('No quedó ' + que + ' en la petición');
      como = 'tu mano';
    }
    await log('· ' + que + ': por ' + como);
    armarDesde();   // (H5) desde acá hasta el clic = el armado (⏱ si tarda)
    await aprenderRef(idRef, ref, chips()[chips().length - 1]);
  }
  // (0.7.2.39) lo que ponerImagen aprendía del ingrediente recién puesto (su huella → la tarjeta): también lo usa la mención
  async function aprenderRef(idRef, ref, ch) {
    if (!idRef || ref.key || !ch) return;
    const img = ch.querySelector('img:not([alt=cancel])');
    const h = img ? huella(img.currentSrc || img.src) : '';
    const tile = h && tarjetasImagen().find((o) => o.srcH === h);
    if (h) await setProg(idRef, { ref_aprendida: { key: tile ? tile.key : null, srcH: h, titulo: ref.titulo || idRef } });
  }
  // (0.7.2.13) la elegida de un ítem: la de esta corrida o la que quedó en Flow (en_flow.elegida: clave + huella), si tiene con qué buscarla
  const elegidaDe = (p) => (p && p.elegida) || (p && p.en_flow && p.en_flow.elegida && (p.en_flow.elegida.key || p.en_flow.elegida.srcH) ? p.en_flow.elegida : null);
  async function refDe(id) {
    const p = await prog(id);
    // (0.7.2.13) la elegida que quedó en Flow (no se baja): si el `prog` se repuso del manifiesto (`cola --estado`, otra lista) sólo
    // queda en en_flow.elegida (clave + huella): con eso la derivada / el a-roll la buscan por su tarjeta, sin archivo en disco
    const ef = p.en_flow && p.en_flow.elegida && (p.en_flow.elegida.key || p.en_flow.elegida.srcH) ? { ...p.en_flow.elegida, titulo: p.en_flow.elegida.titulo || id } : null;
    const base = p.elegida || p.ref_aprendida;
    if (base && !base.key && !base.srcH && ef) return { ...base, key: ef.key, srcH: ef.srcH || '' };   // (0.7.2.32) sin clave → la de en_flow
    return base || ef || { titulo: id, soloId: true };   // (0.7.2.34) soloId: desdeAbajo NO recorre la grilla por el id crudo
  }

  // ------------------------------------------------------------------ (27-10 v2g) SUBIR una imagen del disco (la da el puente)
  // Mismo drop sintético que subirSujeto (FLOW-MAPA «subir archivo»: DragEvent drop con File en el centro, aparece a los
  // ~10 s). La subida = una tarjeta de IMAGEN nueva (no estaba antes del drop, no es de un envío nuestro): por su NOMBRE
  // primero; si no, la ÚNICA nueva. Dos o más sin nombre → no adivina. Nunca con un aviso de cuenta (cuentaYa antes del drop).
  let ocupadoEn = '';                               // subiendo ahora (lo mira «recargar» / «subir» del puente)
  let PRODUCTO = { falta: false, fallo: null };     // falta = no está en el proyecto y espera a que no haya imágenes generándose
  const proyecto = () => CF.proyectoDe(location.origin + location.pathname);   // (0.7.0) sin el /u/N/ (ENGANCHE parte B: + la cuenta)
  // (0.7.0) ¿es un proyecto de Flow? ext.url_proyecto_regex (original) y, si no calza, sus sustitutos (/u/N/project/<id>)
  const esUrlProyecto = (u) => {
    const l = conSust(X, 'url_proyecto_regex', SEL.url_proyecto_regex);
    for (let k = 0; k < l.length; k++) if (rx(l[k]).test(u)) { notaClave('ext.url_proyecto_regex', k); return true; }
    return false;
  };
  async function productoConocido() {
    const p = ((await leer('productoSubido')) || {})[proyecto()];
    return p && p.ref && p.ref.key ? { ...p.ref } : null;
  }
  const imagenEnVuelo = () => gruposActivos().some((a) => a.g.tipo === 'imagen' && a.g.clic && !a.g.completo);
  // (0.7.2 hotfix H1 → H4, prueba real 05-11) los CARTELES QUE TRABAN una subida: Flow abre un diálogo y la imagen subida no
  // aparece (o el drop cae ADENTRO del cartel) hasta cerrarlo. Antes: 90 s esperando a ciegas → «Poné el producto».
  //  · el AVISO DE DERECHOS «Derechos para usar esta imagen» (botón «Aceptar»; kojicobeauty 16:00, sale tras el drop, una vez por cuenta)
  //  · el cartel de NOVEDADES «Ver todos los registros de cambios» (botón «Empezar»; lean.rldn 16:59, ya estaba al abrir el proyecto)
  // Los conocidos viven en v2.carteles_que_traban.lista ({nombre, titulos, botones, hecho, mano, puente}): se reconocen por un texto
  // de `titulos` y se toca SÓLO un botón de ADENTRO de ese diálogo con el texto EXACTO de `botones` (en ese orden; clic real), nunca
  // uno suelto de la página. CUALQUIER otro diálogo modal a la vista (o uno que tape el centro, donde cae el drop) se anota con su
  // texto y se pide la mano nombrándolo, sin esperar. Se mira ANTES del drop y en cada vuelta de la espera de la subida. Puede ser
  // de primera vez por cuenta: no se lo espera; si no está, no pasa nada. Sin botón conocido, o si no se cierra → la mano, con el motivo
  const CT = () => V.carteles_que_traban || {};
  const CARTEL_DERECHOS = { nombre: 'aviso de derechos', titulos: ['Derechos para usar esta imagen'], botones: ['Aceptar'], hecho: 'acepté el aviso de derechos de Flow',
    mano: 'Flow pide aceptar el aviso de derechos: tocá Aceptar en Flow y Seguir',
    puente: 'Flow pide aceptar el aviso de derechos: tocá Aceptar en Flow (la imagen aparece en el proyecto después; no hace falta subirla de nuevo)' };
  function cartelesConocidos() {
    const ad = V.aviso_derechos;   // (el json de la 0.7.2.9 traía sólo el de derechos)
    const l = Array.isArray(CT().lista) ? CT().lista
      : [ad ? { ...CARTEL_DERECHOS, titulos: ad.titulos || CARTEL_DERECHOS.titulos, botones: ad.aceptar || CARTEL_DERECHOS.botones } : CARTEL_DERECHOS];
    return l.filter((c) => c && Array.isArray(c.titulos)).map((c) => ({ ...c, nombre: c.nombre || 'cartel',
      ts: c.titulos.map(norm).filter(Boolean), bs: (Array.isArray(c.botones) ? c.botones : []).map(norm).filter(Boolean) }));
  }
  const titulosCarteles = () => cartelesConocidos().flatMap((c) => c.ts);
  const masChico = (ds) => ds.find((e) => !ds.some((o) => o !== e && e.contains(o))) || null;   // lo que lo envuelve también dice el texto
  // (0.7.2 hotfix H4, 17:02 lean.rldn) el panel de RECURSOS que abre porLista para poner un ingrediente: con el proyecto vacío no trae
  // opciones, capaAbierta() no lo ve y quedaba ABIERTO; abierto tapa el centro de la página y el drop de la subida caía adentro.
  // No es un cartel de Flow: lo cerramos nosotros (Escape y, si sigue, el fondo de la capa) antes de soltar
  const cajaRecursos = () => qsa(X.buscar_recursos_css || "input[placeholder*='Buscar recursos']").find(vis) || null;
  async function cerrarRecursos() {
    if (!cajaRecursos() || alarma || señalCuenta()) return false;
    escape();
    await raw(400);
    if (cajaRecursos()) {
      const f = qsa(X.capa_fondo_css || '.cdk-overlay-backdrop').filter(vis).pop();
      if (f) { try { pulsar(f); } catch (e) { /* nada */ } await raw(400); }
    }
    return true;
  }
  // (0.7.2.13 BAJA 6) un cartel que no conozco DURANTE la espera de la subida se mira cartel_desconocido_ms (2 s, ~2 vueltas) antes
  // de pedir la mano: si se va solo, no la pide (queda «se fue solo» en el registro y el vigía no lo cuenta como «error nuevo»)
  const DESC = Symbol('cartel desconocido, lo miro otra vuelta');
  let cartelPend = null;   // {texto, ms}: el desconocido que se está mirando
  const crudoDe = (dlg) => txt(dlg).replace(/\s+/g, ' ').trim();
  function mismoCartel(t, u) { const a = norm(String(t || '')).slice(0, 120), b = norm(String(u || '')).slice(0, 120); return !!a && !!b && (a.startsWith(b) || b.startsWith(a)); }
  function cartelAhora() {   // → {dlg, c} (c = el conocido; null = uno que no conozco) | null
    const css = CT().donde_css || (V.aviso_derechos || {}).donde_css || '[role=dialog],[role=alertdialog],[aria-modal=true],dialog';
    const pc = panelCuenta();
    const ds = qsa(css).concat(...sombras().map((r) => qsa(css, r)))
      .filter((e) => !e.closest('[data-cola-flow]') && !enComposer(e) && !(pc && (pc.contains(e) || e.contains(pc))) && seVe(e));
    if (!ds.length) return null;
    for (const c of cartelesConocidos()) {
      const d = masChico(ds.filter((e) => c.ts.some((t) => norm(txt(e)).includes(t))));
      if (d) return { dlg: d, c };
    }
    if (CT().desconocidos === false) return null;
    const cx = innerWidth / 2;
    const cy = innerHeight / 2;
    const tapa = (e) => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && r.left <= cx && r.right >= cx && r.top <= cy && r.bottom >= cy; };
    const raices = tiles().map((x) => x.root);
    const cr = cajaRecursos();
    // (un panel de controles, un menú, nuestro panel de recursos o lo que envuelve la grilla no es un cartel)
    const u = ds.filter((e) => txt(e) && !e.querySelector('[role=radio],[role=menuitem],[role=option]') && !e.closest('[role=menu],[role=listbox]') && !(cr && e.contains(cr))
      && !raices.some((R) => e.contains(R)) && (e.matches('[role=alertdialog],[aria-modal=true],dialog') || !!e.closest('[aria-modal=true]') || tapa(e)));
    const d = masChico(u);
    return d ? { dlg: d, c: null } : null;
  }
  const botonesVisibles = (dlg) => qsa('button,[role=button]', dlg).filter((b) => seVe(b) && !b.disabled && b.getAttribute('aria-disabled') !== 'true');
  const nombresBotones = (bs) => (bs.length ? bs.map((x) => '«' + (txt(x) || x.getAttribute('aria-label') || '?') + '»').join(', ') : 'ninguno');
  function botonDeCartel(dlg, c) {   // → {b, bs}: el botón de cerrar que dice `c.botones` (el 1.º de la lista que esté) y los que se vieron
    const sinIcono = (b) => { const k = b.cloneNode(true); for (const i of k.querySelectorAll('i,mat-icon,[aria-hidden=true],[class*=icon],[class*=symbol]')) i.remove(); return norm(k.textContent || ''); };
    const bs = botonesVisibles(dlg);
    const dice = (x) => [norm(txt(x)), sinIcono(x), norm(x.getAttribute('aria-label') || '')].filter(Boolean);
    let b = null;
    for (const w of c.bs) { b = bs.find((x) => dice(x).includes(w)) || null; if (b) break; }
    return { b, bs };
  }
  // → false (no hay) · true (cerrado, o Leandro tocó Seguir tras la mano: la espera de la subida vuelve a empezar) · {error} (sin
  // corrida, `subir` del puente: no hay mano que pedir; lo resuelve Leandro en Flow). antes = todavía no se soltó la imagen
  // · vueltas = (revisión B7) {nombre del cartel: veces cerrado} de ESTA subida: el que vuelve después de cerrarlo 2 veces no se toca
  //   más (mano / error). Sin tope, un «Aceptar» que no queda tocaba sin fin y la espera de la subida volvía a empezar cada vez
  // · (0.7.2.13 BAJA 6) → DESC: un desconocido en la espera de la subida, todavía mirándolo (la espera sigue) · donde = 'al arrancar'
  //   (BAJA 7) o nada (la subida)
  async function despejarCartel(corrida, antes, vueltas, donde) {
    const k = cartelAhora();
    const P = cartelPend;
    if (P && (!k || k.c || !mismoCartel(P.texto, crudoDe(k.dlg)))) {
      cartelPend = null;
      if (!k || k.c) {
        await log('· Flow mostró un cartel que no conozco durante la subida y se fue solo (' + Math.round((Date.now() - P.ms) / 1000) + ' s): «' + P.texto.slice(0, 200) + '»');
        if (errorVisto && errorVisto.s === 'ventana de Flow' && mismoCartel(errorVisto.texto, P.texto)) errorVisto = null;   // se fue solo: no es un «error nuevo»
      }
    }
    if (!k) return false;
    const { dlg, c } = k;
    const crudo = crudoDe(dlg);
    const sigo = corrida ? 'te pido la mano' : donde === 'al arrancar' ? 'lo dejo como está' : 'no subo';
    // lo resolvió la mano: no es además un «error nuevo». (suites 0.7.2.12) también si el vigía lo anotó con otra clase (un texto
    // que suena a cuenta, p. ej. «Más tarde»): es el MISMO cartel (mismo texto) que Leandro ya cerró. Otro texto queda
    const mismo = (t) => mismoCartel(t, crudo);
    const viejo = () => { if (errorVisto && (errorVisto.s === 'ventana de Flow' || mismo(errorVisto.texto))) errorVisto = null; };
    if (!c) {
      cuentaYa();   // una señal de CUENTA (desafío, verificación) es el freno de cuenta, no un «cerralo»
      // (0.7.2.13 BAJA 6) en la ESPERA de la subida (antes de soltar no: el drop caería adentro) se mira cartel_desconocido_ms antes de la mano
      const ms = typeof V.cartel_desconocido_ms === 'number' && V.cartel_desconocido_ms >= 0 ? V.cartel_desconocido_ms : 2000;
      if (!antes && vueltas && ms > 0) { if (!cartelPend) cartelPend = { texto: crudo, ms: Date.now() }; if (Date.now() - cartelPend.ms < ms) return DESC; }
      cartelPend = null;
      const corto = crudo.slice(0, 120);
      await log('· Flow muestra un cartel que no conozco ' + (antes ? 'antes de soltar la imagen' : 'durante la subida') + ': «' + crudo.slice(0, 200) + '» (botones: '
        + nombresBotones(botonesVisibles(dlg)) + '; si es de los que se cierran siempre igual, va en v2.carteles_que_traban): ' + sigo);
      if (!corrida) return { error: 'Flow muestra un cartel «' + corto + '»: cerralo en Flow' + (antes ? ' y volvé a subir' : ' (si la imagen no aparece en el proyecto, subila de nuevo)') };
      await pedirMano('Flow muestra un cartel «' + corto + '»: cerralo y tocá Seguir');
      viejo();
      return true;
    }
    const { b, bs } = botonDeCartel(dlg, c);
    let porque = 'no tiene un botón que conozca (vi ' + nombresBotones(bs) + '; v2.carteles_que_traban)';
    const n = vueltas ? vueltas[c.nombre] || 0 : 0;
    if (b && n >= 2) {   // (revisión B7) vuelve por 3.ª vez en esta subida: no lo toco más
      const que = txt(b) || b.getAttribute('aria-label') || c.nombre;
      const dice = 'El ' + c.nombre + ' vuelve después de «' + que + '» (' + n + ' veces en esta subida): mirá Flow';
      await log('· ' + dice + ': no lo toco más, ' + sigo);
      if (!corrida) return { error: dice + (antes ? ' y volvé a subir' : ' (si la imagen no aparece en el proyecto, subila de nuevo)') };
      await pedirMano(dice + ', cerralo y tocá Seguir');
      viejo();
      return true;
    }
    if (b) {
      const que = txt(b) || b.getAttribute('aria-label') || c.nombre;
      const sigue = () => { const k2 = cartelAhora(); return !!(k2 && k2.c && k2.c.nombre === c.nombre); };
      try {
        await clicReal(b, '«' + que + '» del ' + c.nombre);
        if (await blando(esperar(() => !sigue(), 5, 'que se cierre el ' + c.nombre), false)) {
          if (vueltas) vueltas[c.nombre] = n + 1;
          await log('✓ ' + (c.hecho || 'cerré el ' + c.nombre + ' de Flow') + ' (' + (donde || 'subida') + ')');
          viejo();
          return true;
        }
        porque = 'siguió abierto tras tocar «' + que + '»';
      } catch (e) {
        if (e instanceof Corte) throw e;
        porque = 'no pude tocar «' + que + '» (' + String((e && e.message) || e).slice(0, 120) + ')';
      }
    }
    await log('· el ' + c.nombre + ' de Flow ' + porque + ': ' + sigo);
    if (!corrida) return { error: !antes && c.puente ? c.puente : 'Flow muestra el ' + c.nombre + ': cerralo en Flow' + (antes ? ' y volvé a subir' : '') };
    await pedirMano(c.mano || 'Flow muestra el ' + c.nombre + ': cerralo en Flow y tocá Seguir');
    viejo();
    return true;
  }
  async function soltarYEsperar(a, o) { enSubida++; try { return await soltarYEsperar0(a, o); } finally { enSubida--; cartelPend = null; } }   // (H4) enSubida
  async function soltarYEsperar0(a, o) {   // a = {nombre, mime, b64} (null = ya se soltó: sólo espera) · → {t, porNombre} | {error}
    const vigilar = async () => {
      if (alarma) throw new Stop(alarma.motivo);
      if (parar) throw new Stop(parar);
      if (o.corrida && urlInicio && CF.proyectoDe(location.href) !== urlInicio) await gate();   // cambio de página: gate() frena (sólo panel)
      cuentaYa();
    };
    const ts = tiles();
    const keys = new Set(o.keys || ts.map((t) => t.key).filter(Boolean));
    const snap = new WeakSet(o.keys ? [] : ts.map((t) => t.root));
    const base = norm(String(o.nombre || (a && a.nombre) || '').replace(/\.[^.]+$/, ''));
    const vueltas = {};   // (revisión B7) los carteles cerrados en esta subida
    if (a) {
      const bin = atob(a.b64);
      const bytes = new Uint8Array(bin.length);
      for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
      const file = new File([bytes], a.nombre, { type: a.mime || 'image/png' });
      const dt = new DataTransfer();
      dt.items.add(file);
      for (;;) {   // (0.7.2 hotfix H4) nuestro panel de recursos o un cartel a la vista ANTES de soltar: el drop caería adentro
        await vigilar();
        if (await cerrarRecursos()) await log('· cerré la lista de recursos que había quedado abierta (el drop caía adentro)');
        const ca = await despejarCartel(o.corrida, true, vueltas);
        if (ca && ca.error) return ca;
        if (!ca) break;
      }
      const dest = document.elementFromPoint(innerWidth / 2, innerHeight / 2) || document.body;
      await vigilar();
      if (o.antes) await o.antes([...keys]);   // marca «ya se soltó» ANTES del drop (un corte en la espera no la suelta 2 veces)
      cuentaYa();
      for (const type of ['dragenter', 'dragover', 'drop']) dest.dispatchEvent(new DragEvent(type, { bubbles: true, cancelable: true, dataTransfer: dt }));
      await log('Subiendo ' + a.nombre + ' (aparece a los ~10 s)…');
    }
    const ajena = (x) => [...MEM.values()].some((m) => m.anclas.some((A) => A.isConnected && ligado(A, x.root)));
    const conocidas = new Set(ITEMS.flatMap((it) => ['g_img', 'g_vid'].flatMap((c) => ((PROG[it.id] || {})[c] || {}).keys || [])));
    let t0 = Date.now();
    let varias = 0;
    for (;;) {
      await vigilar();
      const ad = await despejarCartel(o.corrida, false, vueltas);   // (0.7.2 hotfix H1 → H4)
      if (ad && ad.error) return ad;
      if (ad && ad !== DESC) { t0 = Date.now(); continue; }   // (DESC: lo sigo mirando; la espera sigue y mira la tarjeta)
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
      puesto = !!(await ponerDeGrilla(tt || null, ref, antes, modo));   // (0.7.2.13) el mismo orden: sin mover la página de Leandro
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
  // (0.7.2.35 B, Leandro 23-11 «Cola Flow AUTÓNOMA» paso 5) la ELEGIDA de un ítem que no aparece en la grilla (desdeAbajo cortó en su
  // tope de 25 pasos, o se movió a otra cuenta) se RE-SUBE sola desde el disco (<tanda>/_flow/elegidas/<id>.png, la bajó
  // elegidaADisco al elegirla) con su nombre y sigue, en vez de «Poné la imagen madre» (la mano). ALINEADO con subirProducto: el
  // mismo /api/archivo del puente + soltarYEsperar (por su NOMBRE) + ponerDeGrilla; la tarjeta subida se anota como subida
  // (anotarSubida: nunca es la salida de un envío) y queda como la elegida del ítem (key/srcH nuevas) para el próximo que la pida
  async function resubirElegida(id, modo, antes) {
    if (X.elegidas_a_disco === false) return { ok: false, motivo: 'elegidas a disco apagado (ext.elegidas_a_disco)' };
    const p = await prog(id);
    const ruta = (p.en_flow && p.en_flow.disco) || (p.elegida && p.elegida.disco) || null;
    if (!ruta) return { ok: false, motivo: 'no la tengo en disco (' + id + ' se eligió antes de la 0.7.2.35 o no se pudo bajar)' };
    const a = await bg({ type: 'archivo', ruta });
    if (!a || !a.ok) return { ok: false, motivo: 'no pude traer ' + ruta + ': ' + ((a && a.error) || 'sin respuesta') };
    const nombre = String(ruta).split('/').pop();
    a.nombre = nombre;
    ocupadoEn = 'subiendo ' + nombre;
    let r;
    try { r = await soltarYEsperar(a, { corrida: true, nombre }); } finally { ocupadoEn = ''; }
    if (r.error) return { ok: false, motivo: r.error };
    await anotarSubida(r.t.key, nombre);
    const ref = { key: r.t.key, srcH: r.t.srcH, titulo: tituloTarjeta(r.t.tile) || nombre, como: 'subida', disco: ruta };
    await setProg(id, { elegida: { ...(p.elegida || (p.en_flow && p.en_flow.elegida) || {}), ...ref }, ...(p.en_flow ? { en_flow: { ...p.en_flow, elegida: { ...(p.en_flow.elegida || {}), key: ref.key, srcH: ref.srcH } } } : {}) });
    await log('· ' + id + ': no estaba en la grilla → la re-subí del disco (' + corto(ruta) + ', ' + (r.porNombre ? 'por su nombre' : 'la única imagen nueva') + ')');
    await raw(1500);
    let puesto = chips().length > antes;
    if (!puesto) {
      const tt = tiles().find((x) => x.clase === 'imagen' && x.key === ref.key);
      puesto = !!(await ponerDeGrilla(tt || null, ref, antes, modo));
    }
    if (!puesto) return { ok: false, motivo: 'la re-subí pero no la pude poner en la petición' };
    return { ok: true, ruta: corto(ruta) };
  }

  // ------------------------------------------------------------------ prompt y costo — v1
  // (0.7.0) orden: modo → variante (Fotogramas / Ingredientes) → MODELO → el resto (relación, duración, resolución, cantidad).
  // (0.7.1 parte B, regla 03-11 f) el VIDEO va con radiosVideo(): tras el modelo, resolución → duración → variante → relación →
  // cantidad (lo que el modelo o la resolución puedan resetear se marca DESPUÉS de ellos).
  // En la Flow del 03-11 los radios de duración y resolución dependen del modelo (Omni sí, los Veo no) y cada modo recuerda su
  // modelo; la cantidad x1-x4 es UNA para Imagen y Video (por eso se pone en CADA envío). Lo pedido que el modelo no ofrece =
  // pausa con el motivo (ajuste(a, nombreModelo) → pausaAjuste); nunca otro modelo ni otro ajuste en su lugar
  // (13-11, Leandro 23:10: «que la extensión tenga conciencia de la configuración de la caja de prompt que hay y no tenga que estar
  // constantemente verificando … no cambia a menos que vos lo cambies») MEMORIA DE LA CAJA. CAJA = lo que la extensión DEJÓ al
  // cerrar el panel (cajaCerrar): motor, variante, proporción, duración, resolución, ×N, modelo, el costo leído adentro, el resumen
  // del botón cerrado y (esperado) los ingredientes que puso. Igual a lo pedido → el panel NO se abre (prepararModo / prepararVideo
  // / leerCosto / verificar / modoSigue); distinto → se abre UNA vez y ajuste() toca sólo lo que cambia. La decisión: CF.cajaPlan
  // (comun.js, verificar/test_memoria_caja.py; maqueta cola-v2-caja). Se OLVIDA (CAJA = null): al cargar el content script (F5,
  // navegar), otra cuenta o proyecto (cajaDonde), la pestaña oculta, la mano de Leandro (pedirMano, pausarSuave, su Seguir), un
  // desafío / aviso de cuenta / actividad inusual, un envío que falló, Repreparar / Reevaluar, Frenar, y antes de todo clic propio en
  // un ajuste (ajuste, modelo, Longitud). ALARMA pasiva: el botón cerrado («Vídeo · 720p · 8 s · ▯ · x1») se lee antes de decidir; si
  // contradice lo anotado → «la caja cambió sin mí» y revisión entera. El modelo y Fotogramas/Ingredientes no salen en el botón
  // (los cubre sólo la memoria). selectores-v2 memoria_caja: false = como antes (siempre abre) · memoria_caja_costo: false = el costo
  // se relee abriendo el panel antes de cada clic
  const cajaOn = () => V.memoria_caja !== false;
  const cajaDonde = () => (CUENTA || '') + '|' + (idProyecto() || '');
  const VARIANTES = () => AJ().variantes || ['Fotogramas', 'Ingredientes'];
  const cajaLeer = () => { const b = botonAjustes(); return b ? CF.cajaResumen(txt(b)) : {}; };
  function cajaCambio(campos) {
    const b = botonAjustes();
    CAJA = null;
    log('· la caja cambió sin mí (el botón dice «' + (b ? txt(b) : '—').slice(0, 60) + '»: ' + campos.join(', ') + '): la reviso entera').catch(() => {});
  }
  // la memoria, si sigue valiendo (misma cuenta y proyecto, y el botón cerrado dice lo mismo que al anotarla); si no, la olvida
  function cajaSabe() {
    if (!CAJA) return null;
    if (!cajaOn() || CAJA.donde !== cajaDonde()) { CAJA = null; return null; }
    const c = CF.cajaContradice(CAJA, cajaLeer());
    if (c.length) { cajaCambio(c); return null; }
    return CAJA;
  }
  // ¿hace falta abrir el panel para dejar etiquetas + modelo? (CF.cajaPlan con los ingredientes de AHORA y el botón cerrado)
  function planCaja(etiquetas, nombreModelo) {
    const mem = cajaOn() && CAJA && CAJA.donde === cajaDonde() ? CAJA : null;
    const p = CF.cajaPlan(mem, { etiquetas, modelo: nombreModelo, chips: huellasChips(), leido: mem ? cajaLeer() : null, variantes: VARIANTES() });
    if (p.contradice.length) cajaCambio(p.contradice);
    if (!mem) CAJA = null;
    return p;
  }
  // cierra el panel como siempre y anota lo que quedó. Con el costo sólo adentro (es-419) lo lee ANTES de cerrar (costoEstable): así
  // leerCosto no vuelve a abrir el panel. Los ingredientes los anota esperado() (los que puso la extensión para ESTE envío)
  async function cajaCerrar(etiquetas, nombreModelo) {
    const costo = radios().length && !costoFuera && cajaOn() ? await costoEstable() : null;
    await cerrarAjustes();
    if (costo !== null && !costos().length) costoAdentro = true;
    if (!cajaOn()) { CAJA = null; return; }
    await raw(250);   // el botón cerrado redibuja su resumen
    CAJA = { donde: cajaDonde(), grupos: CF.cajaGrupos(etiquetas, VARIANTES()), modelo: nombreModelo || null, chips: [], resumen: cajaLeer(), costo, t: Date.now() };
    // (23-11, FORMATOS-13) el botón dice OTRA cosa que lo pedido (pedí 11 s, dice 14 s): nada se anota (verificar abre y mira todo)
    const d = desacuerdoCaja(etiquetas, CAJA.resumen);
    if (d.length) { CAJA = null; await log('⚠ al cerrar los ajustes el botón dice otra cosa que lo pedido (' + d.join(', ') + '): no lo anoto, lo reviso antes del clic'); }
  }
  // (23-11) los campos en que el botón cerrado contradice LO PEDIDO (CF.cajaDesacuerdo). Sólo video: es donde mintió (la «Longitud» de
  // Omni); las imágenes, como antes
  const desacuerdoCaja = (etiquetas, leido) => (CF.cajaGrupos(etiquetas, VARIANTES()).motor === 'video' ? CF.cajaDesacuerdo(etiquetas, leido, VARIANTES()) : []);
  // lo esperado de un envío ya está en la caja según la memoria (ajustes y modelo; lo demás lo mira difRapida sin abrir nada)
  function cajaTiene(esp) {
    const m = esp && cajaSabe();
    return !!m && !CF.cajaPlan(m, { etiquetas: esp.etiquetas, modelo: esp.modelo, leido: m.resumen, variantes: VARIANTES() }).abrir;
  }
  async function prepararModo(modo, extras, nombreModelo) {
    const VAR = (AJ().variantes || ['Fotogramas', 'Ingredientes']).map(norm);
    const variante = extras.filter((a) => VAR.includes(norm(a)));
    const resto = extras.filter((a) => !VAR.includes(norm(a)));
    // (13-11) memoria de la caja: lo pedido ya está puesto (y el botón cerrado no dice otra cosa) → el panel no se abre
    const plan = planCaja([modo, ...extras], nombreModelo);
    if (!plan.abrir) { await quitarChips(); return; }
    CAJA = null;
    await abrirAjustes();
    await ajuste(modo);
    for (const a of variante) await ajuste(a);
    await modelo(nombreModelo);
    for (const a of resto) await ajuste(a, nombreModelo);
    await cajaCerrar([modo, ...extras], nombreModelo);
    await quitarChips();
  }
  // (0.7.1 parte B, regla 03-11) el VIDEO: con los ajustes abiertos, la opción MÁS BARATA que cumple la duración del ítem, la
  // resolución mínima (cfg.resolucionMinima: 360p hoy, 720p cuando Leandro pague) y la proporción. Un modelo de 0 gana y corta
  // la búsqueda (el preferido, CF.MODELO_VIDEO, se prueba primero). Los costos se LEEN de la página (nunca a fuego) y quedan
  // en COSTOS (cuenta|modelo|res|dur) por la corrida; la elección, en ELEGIDO (cuenta|modo|dur|res mínima|proporción). Sin
  // radios de resolución = 720p, SIN VERIFICAR. (0.7.1 ronda 2, §12.6: Leandro «creo que no hay videos que no haya opciones de
  // duracion») un modelo SIN opciones de duración nunca se usa (antes: «= 8 s»): nada sale con una duración adivinada; si
  // por eso no queda ninguno, PAUSA «No encuentro la duración del video: ¿cambió Flow?». Las duraciones = los radios con una
  // etiqueta de selectores.json (sel.ajustes.textos / textos_nuevos / sustitutos) de la forma «N s» (durs, clase 'd').
  // Nada cumple → pausa con lo que se vio (nunca algo más caro «para que salga», nunca otro ajuste)
  const ELEGIDO = new Map();
  const resN = (l) => parseInt(l, 10) || 0;
  const durs = () => [...new Set(radios().map(etiquetaDe).map(norm).filter((l) => clase(l) === 'd'))];
  const resols = () => [...new Set(radios().map(etiquetaDe).map(norm).filter((l) => clase(l) === 'p'))];
  // (0.7.2.18, captura 13-11) Omni 1.2 Flash (la pizarra) no trae radios de duración: una barra «Longitud» (input type=range 4-15 s,
  // paso 1, con «N s» al lado; selectores-v2 longitud). Sus duraciones cuentan como las de los radios (dursVideo → hayDurs y
  // masBarato), se pone con ponerLongitud (radiosVideo) y se re-chequea con durMarcada (verificar, antes del clic)
  const longitudEl = () => buscarCss('v2.longitud.css', conSust(V.longitud || {}, 'css', "input[type=range][aria-label='Longitud']"));
  // (23-11, FORMATOS-13: ffprobe de TODOS los Omni = pedido + 3 s; p02-b3 pedido 11 s → el botón «Vídeo · 720p · 14 s · x1» y el mp4
  // de 14 s) el value de la barra NO es lo que Flow manda: lo que vale es lo que DICE. Los segundos = aria-valuetext · si no, el ÚNICO
  // «N s» junto a la barra (hasta 3 niveles arriba; dos distintos = no se sabe) · si no, el botón cerrado (cajaLeer) · recién al
  // final el value (como antes). Maqueta: cola-v2-omni-lon (el «N s» = value + 3)
  function segLongitud(el) {
    el = el || longitudEl();
    if (!el) return NaN;
    const de = (t) => { const m = /^(\d{1,2}) ?s$/.exec(norm(t || '')); return m ? parseInt(m[1], 10) : NaN; };
    const vt = de(el.getAttribute('aria-valuetext'));
    if (Number.isFinite(vt)) return vt;
    const propio = (x) => [...x.childNodes].filter((n) => n.nodeType === 3).map((n) => n.textContent).join(' ');   // su texto, sin el de los hijos
    for (let p = el.parentElement, i = 0; p && i < 3; p = p.parentElement, i++) {
      const ns = [...new Set([p, ...p.querySelectorAll('*')].filter((x) => x !== el).map((x) => de(propio(x))).filter(Number.isFinite))];
      if (ns.length === 1) return ns[0];
      if (ns.length > 1) break;
    }
    const b = parseInt(cajaLeer().dur, 10);
    return Number.isFinite(b) ? b : parseInt(el.value, 10);
  }
  // lo que la barra dice menos su value (0 = dice su value): corre el rango de dursLongitud a lo que se ve
  const desfaseLongitud = (el) => { const s = segLongitud(el); const v = parseInt(el.value, 10); return Number.isFinite(s) && Number.isFinite(v) ? s - v : 0; };
  function dursLongitud(el) {
    const n = (a, d) => { const v = parseFloat(el.getAttribute(a)); return Number.isFinite(v) ? v : d; };
    const off = desfaseLongitud(el);
    const out = [];
    for (let s = n('min', 0), p = n('step', 1) || 1; s <= n('max', 100) && out.length < 61; s += p) out.push(Math.round(s + off) + ' s');
    return out;
  }
  const dursVideo = () => { const d = durs(); if (d.length) return d; const l = longitudEl(); return l ? dursLongitud(l) : []; };
  const durMarcada = (l) => { const e = !durs().length && clase(norm(l)) === 'd' ? longitudEl() : null; return !!e && segLongitud(e) === parseInt(l, 10); };
  // (0.7.1 ronda 2, §12.6) Flow redibuja la duración según el modelo: se le da un momento (1,5 s) antes de decir «no hay»
  const SIN_DURACION = 'No encuentro la duración del video: ¿cambió Flow?';
  // (0.7.2 T8, §2.9 y hallazgo 4) hayDurs recibe los ms: al LP (el de 0 créditos: MODELO_LP o el que dice «Lower Priority») se le
  // esperan lp_durs_s (5 s: tarda más en redibujar la duración) y a los demás, los 1,5 s de siempre
  const hayDurs = async (ms = 1500) => dursVideo().length > 0 || !!(await blando(esperar(() => dursVideo().length > 0, ms / 1000, 'la duración del video'), false));
  const esLP = (m) => m != null && (norm(m) === norm(MODELO_LP()) || norm(m).includes(LP_TXT()));
  const lpDursS = () => (Number.isFinite(V.lp_durs_s) && V.lp_durs_s > 0 ? V.lp_durs_s : 5);
  const msDurs = (m) => (esLP(m) ? Math.max(1.5, lpDursS()) * 1000 : 1500);
  // «No encuentro la duración del video: ¿cambió Flow? <modelos> no muestra(n) ninguna opción de duración en <cuenta> (…): no
  // mando nada con una duración adivinada (pedí N s). Mirá Flow y tocá Seguir»
  const motivoSinDur = (modelos, dur, extra) => SIN_DURACION + ' ' + modelos.join(' · ') + (modelos.length > 1 ? ' no muestran' : ' no muestra')
    + ' ninguna opción de duración en ' + (CUENTA ? CF.usuario(CUENTA) : 'esta cuenta') + (extra ? ' (' + extra + ')' : '')
    + ': no mando nada con una duración adivinada (pedí ' + dur + '). Mirá Flow y tocá Seguir';
  async function pausaSinDuracion(motivo) {
    await cerrarAjustes();
    await log('⏸ DURACIÓN: ' + motivo);
    pausarSuave(motivo, 'duracion');
    throw new Aplazar('duracion');
  }
  async function costoEstable() {   // el texto se actualiza ~250 ms después de cada radio: dos lecturas iguales seguidas
    let a;
    for (let i = 0; i < 8; i++) {
      await raw(i ? 250 : 350);
      const c = costos();
      const v = c.length ? Math.max(...c) : null;
      if (i && v === a) return v;
      a = v;
    }
    return a;
  }
  // (0.7.1 parte B, regla 03-11 f: BIEN DE ENTRADA, sin re-lectura nueva) con el modelo ya puesto, en el orden que no pisa lo
  // elegido: si en la Flow nueva el modelo o la resolución resetean la variante o la duración (al pasar de Imagen a Video el
  // modo salta a «Ingredientes», medido 03-11; lo del modelo, SIN VER), esos radios se marcan DESPUÉS. La variante también se
  // marca ANTES del modelo (prepararVideo: el menú de modelos puede depender de ella); acá, si quedó, ajuste() sale sin clic
  // (0.7.2.18, cola del doc) las COPIAS de un video = las del ítem (a-roll 2 · b-roll 1 · pizarra 1; cola.py --doc), si no NV (el
  // json, ×1). Omni = el bloque de pizarra faceless (modelo «omni»: Omni 10 s ×1, PROCEDIMIENTO «PIZARRA FACELESS», Leandro 10-11)
  const copiasDe = (it) => (it && Number.isInteger(it.copias) && it.copias > 0 ? it.copias : NV);
  const esOmni = (it) => !!it && norm(String(it.modelo || '')) === 'omni';
  async function radiosVideo(modo, dur, res, rel, nombre, nv) {
    if (res) await ajuste(res, nombre);
    // (0.7.1 ronda 2, §12.6) sin opciones de duración no se adivina (antes: se seguía «= 8 s»): pausa sin enviar
    if (!(await hayDurs(msDurs(nombre)))) await pausaSinDuracion(motivoSinDur([nombre], dur, esLP(nombre) ? 'le esperé ' + lpDursS() + ' s' : ''));
    if (!durs().length && longitudEl()) await ponerLongitud(dur, nombre);   // (0.7.2.18) Omni 1.2 Flash
    else await ajuste(dur, nombre);
    await ajuste(modo, nombre);
    await ajuste(rel, nombre);
    await ajuste('x' + (nv || NV), nombre);
  }
  // (0.7.2.18, captura 13-11) la «Longitud» de Omni: clic real (le da el foco; si cae en la pista puede mover el valor: SIN VERIFICAR
  // en Flow real) y ←/→ reales (bg tecla, CDP, de a 1 s) hasta la pedida, mirando el foco antes de cada flecha como ponerTitulo
  // antes del Enter. Fuera de rango, sin foco o sin llegar → PAUSA ⏸ AJUSTE (nunca otra duración)
  async function ponerLongitud(dur, nombre) {
    const quiero = parseInt(dur, 10);
    const val = () => { const e = longitudEl(); return e ? segLongitud(e) : NaN; };   // (23-11) lo que DICE, no el value
    if (val() === quiero) return;
    const el = longitudEl();
    let por = '';
    const rango = dursLongitud(el);
    if (!rango.includes(quiero + ' s')) por = 'va de ' + rango[0] + ' a ' + rango[rango.length - 1];
    else {
      CAJA = null;   // (13-11) la duración cambia: la memoria se vuelve a anotar al cerrar (cajaCerrar)
      await clicReal(el, '«Longitud»');
      const a = await bg({ type: 'adjuntar' });
      if (!a.ok) por = 'las flechas: ' + a.error;
      for (let i = 0; !por && i < 25 && val() !== quiero; i++) {
        if (document.activeElement !== longitudEl()) { por = 'la barra no tiene el foco: no aprieto flechas'; break; }
        const r = await bg({ type: 'tecla', tecla: val() < quiero ? 'ArrowRight' : 'ArrowLeft' });
        if (!r.ok) { por = 'flecha: ' + r.error; break; }
        await raw(150);
      }
      if (!por && val() !== quiero) por = 'quedó en ' + val() + ' s';
    }
    if (!por) { await pausaAccion(); return; }
    const motivo = 'No pude dejar la «Longitud» de ' + nombre + ' en ' + dur + ' (' + por + '): no mando nada con otra duración. Mirá Flow y tocá Seguir';
    await cerrarAjustes();
    await log('⏸ AJUSTE: ' + motivo);
    pausarSuave(motivo, 'ajuste');
    throw new Aplazar('ajuste');
  }
  // op (0.7.2.18) = {nv: copias, omni}: sin op, como siempre (NV y sólo el LP)
  async function prepararVideo(modo, dur, forzar, op) {
    const nv = (op && op.nv) || NV;
    const omni = !!(op && op.omni);
    const rel = X.relacion || '9:16';
    const min = norm((COLA && CF.RESOLUCIONES.includes(COLA.resolucion_minima) && COLA.resolucion_minima) || CFG.resolucionMinima || '360p');   // (29-11 Chiara) la de la lista pisa la del panel
    const k = [CUENTA, modo, norm(dur), min, rel, 'x' + nv, omni ? 'omni' : ''].join('|');
    const eti = (e) => ['Vídeo', modo, rel, dur, ...(e && e.res ? [e.res] : []), 'x' + nv];
    // (13-11, memoria de la caja) con el modelo ya elegido para esta combinación y la caja como la dejó la extensión → el panel NO se
    // abre; los ingredientes que puso la extensión se sacan directo (sin pasar por Imagen). Los ajenos o sin huella → por Imagen (C7)
    const el0 = !forzar && ELEGIDO.get(k);
    const plan = planCaja(eti(el0), el0 ? el0.modelo : null);
    if (el0 && !plan.abrir && plan.chips !== 'por-imagen') {
      if (plan.chips === 'quitar') await quitarChips();
      modeloElegido = el0.modelo;
      return { ...el0, dur, etiquetas: eti(el0) };
    }
    CAJA = null;
    if (plan.chips === 'quitar') await quitarChips();   // los míos con el motor como está: el bloque de Imagen de abajo ya no hace falta
    await abrirAjustes();
    // (13-11 H76 c1-B18/B21, captura 22:50) Flow no borra la caja al enviar: los ingredientes de la imagen anterior, al pasar a Vídeo,
    // caen en los fotogramas SIN cruz. Se sacan con el motor en IMAGEN (Leandro: «con únicamente cambiar a imagen nanobanana 2.1 ya
    // está»): ahí tienen su cruz. Nada se vuelve a poner. Maqueta: cola-v2 C7
    if (chips().length) {
      await ajuste('Imagen');
      await cerrarAjustes();
      await quitarChips();
      await abrirAjustes();
    }
    await ajuste('Vídeo');
    await ajuste(modo);
    let el = !forzar && ELEGIDO.get(k);
    if (el) {
      modeloElegido = el.modelo;
      await modelo(el.modelo);   // el elegido que ya no se puede poner = pausa (como el fijo de antes)
      await raw(300);
      await radiosVideo(modo, dur, el.res, rel, el.modelo, nv);
    } else el = await masBarato(k, modo, dur, min, rel, { nv, omni });
    await cajaCerrar(eti(el), el.modelo);   // (13-11) cierra y anota la caja (con el costo de adentro, si sólo se ve ahí)
    if (el.costo !== null && !costos().length) costoAdentro = true;   // es-419: el costo sólo se ve con el panel abierto
    await quitarChips();
    // (0.7.1 ronda 2) la duración va SIEMPRE en lo esperado: sin opciones de duración ya se pausó (radiosVideo / masBarato)
    return { ...el, dur, etiquetas: eti(el) };
  }
  // (0.7.2 H5, coordinador 17:56) un modelo sin selector de duración (Lite) tiene su duración FIJA: se anota cuál es (del json
  // modelos_duracion_fija, o «8s» en su nombre). No se usa igual: no hay radio que lo confirme antes de enviar
  function duracionFija(m) {
    const t = V.modelos_duracion_fija || {};
    for (const [k, d] of Object.entries(t)) if (!k.startsWith('_') && norm(k) === norm(m)) return String(d);
    const r = /\b(\d{1,2})\s?s(eg)?\b/i.exec(String(m));
    return r ? r[1] + ' s' : null;
  }
  const notaFija = (fijas, m, dur) => (fijas.get(m) ? ' (la suya es fija: ' + fijas.get(m) + '; pedí ' + dur + ')' : '');
  async function masBarato(k, modo, dur, min, rel, op) {
    const nv = (op && op.nv) || NV;
    const omni = !!(op && op.omni);
    const vistos = [];
    const fuera = [];
    const sinDur = [];   // (0.7.1 ronda 2) los que no mostraron NINGUNA opción de duración
    const fijas = new Map();   // (H5) su duración fija, si se sabe
    let ultimoPuesto = null;   // (ronda 3, hallazgo 2) el ÚLTIMO modelo que se intentó poner (aunque se descarte después, o modelo() diga false)
    const cola = omni ? [] : [MODELO_LP()];
    // (0.7.2.16, Leandro 12-11 «para video que use siempre veo ilimitado (Lite Low Priority)») video_solo_lp (el default): la cola es
    // SÓLO el LP; sin el LP a 0 → PAUSA ⏸ MODELO, nunca otro modelo. false = el más barato de 0.7.1 (cuentas gratis o sin el LP)
    // (0.7.2.18) la pizarra faceless (omni) NO es «sólo LP»: el Omni más barato que haga su duración (modelo_pizarra_regex), y nada más
    const soloLP = !omni && V.video_solo_lp !== false;
    let lista = null;
    if (omni) {
      lista = await listaModelos();
      const pz = rx(V.modelo_pizarra_regex || '^omni 1\\.2 flash\\b');   // (captura 13-11) por NOMBRE: Omni 1.1 se va el 5 dic
      for (const o of lista) if (pz.test(norm(o))) cola.push(o);
      if (!cola.length) fuera.push('el menú no ofrece ningún Omni (' + (lista.join(' · ') || 'sin modelos') + ')');
    }
    for (let i = 0; i < cola.length; i++) {
      const m = cola[i];
      modelo.vistos = null;
      const puesto = await modelo(m, true);
      ultimoPuesto = m;
      if (!lista) {
        lista = modelo.vistos || (await listaModelos());
        const fam = rx(V.modelos_video_familias || '^(veo|omni)\\b');   // (0.7.2 T1, §2.14) la familia de modelos de video, del json
        if (!soloLP) for (const o of lista) if (!cola.some((c) => norm(c) === norm(o)) && fam.test(norm(o))) cola.push(o);
      }
      if (!puesto) { fuera.push(m + ': no se pudo poner'); continue; }
      await raw(300);   // Flow redibuja duración y resolución según el modelo
      // (0.7.1 ronda 2, §12.6) sin opciones de duración: no se adivina ninguna (antes: «= 8 s»); ese modelo no se usa
      // (0.7.2 T8, §2.9) salvo el LP: se le esperan lp_durs_s y, si no la muestra, PAUSA «⏸ DURACIÓN» (antes se salteaba y salía un
      // modelo PAGO): un modelo de 0 créditos no pierde nunca por un timing
      const ds = (await hayDurs(msDurs(m))) ? dursVideo() : [];   // (0.7.2.18) radios o la «Longitud» de Omni
      if (!ds.length && esLP(m) && (CTAS[CUENTA] || {}).ultra !== false) await pausaSinDuracion(motivoSinDur([m], dur, 'le esperé ' + lpDursS() + ' s: el de 0 créditos no se saltea'));
      if (!ds.length) { sinDur.push(m); fijas.set(m, duracionFija(m)); continue; }   // (revisión bajo 9) el LP de una cuenta que no es Ultra (cobra) también
      if (!ds.includes(norm(dur))) { fuera.push(m + ': sin ' + dur + ' (' + ds.join('·') + ')'); continue; }
      const rs = resols();
      const opciones = rs.length ? rs.filter((r) => resN(r) >= resN(min)).sort((a, b) => resN(a) - resN(b)) : resN('720p') >= resN(min) ? [null] : [];
      if (!opciones.length) { fuera.push(m + ': sin ' + min + ' o más' + (rs.length ? ' (' + rs.join('·') + ')' : '')); continue; }
      if (!radio(modo)) { fuera.push(m + ': sin «' + modo + '»'); continue; }   // (0.7.1) la variante va tras el modelo: si no la ofrece, otro
      for (const r of opciones) {
        await radiosVideo(modo, dur, r, rel, m, nv);   // el costo se lee con TODO lo pedido ya marcado (res → dur → variante → …)
        const c = await costoEstable();
        COSTOS.set([CUENTA, m, r || '720p', norm(dur)].join('|'), c);
        vistos.push({ modelo: m, res: r, costo: c });
        if (c === 0 || omni) break;   // (0.7.2.18) la pizarra: la resolución más baja que cumple (360p · 10 s = 10 puntos), sin probar 720p
      }
      if (vistos.some((v) => v.costo === 0) || (omni && vistos.length)) break;
    }
    await marcarUltra(lista, vistos);   // (0.7.2 T8, §2.9)
    const conCosto = vistos.filter((v) => v.costo !== null);
    const gana = conCosto.length ? conCosto.reduce((a, b) => (b.costo < a.costo ? b : a)) : vistos[0];   // sin texto: enviar() frena como siempre
    const caro = soloLP && gana && gana.costo > 0;   // (0.7.2.16) el LP que cobra no sale (costo null = sin texto: enviar() frena como siempre)
    if (!gana || caro) {
      // (0.7.1 ronda 2, §12.6) si algún modelo no mostró la duración, la pausa es ésa, con el texto de Leandro (y lo demás que se vio)
      if (!gana && sinDur.length) {
        const nf = sinDur.filter((m) => fijas.get(m));   // (H5) la duración fija de los que no tienen selector (Lite), en una línea aparte
        if (nf.length) await log('· ' + nf.map((m) => m + ': no tiene selector de duración, la suya es fija (' + fijas.get(m) + '); pedí ' + dur).join(' · '));
        await pausaSinDuracion(motivoSinDur(sinDur, dur, fuera.join('; ')));
      }
      const quien = CUENTA ? CF.usuario(CUENTA) : 'esta cuenta';
      const motivo = soloLP
        ? 'Sólo ' + MODELO_LP() + ' (regla de Leandro 12-11): ' + (caro ? gana.modelo + (gana.res ? ' ' + gana.res : '') + ' cuesta ' + gana.costo + ' ' + unidadCosto : fuera.join('; '))
          + ' (pedí ' + dur + ' · ' + min + ' o más · ' + rel + ' en ' + quien + '): no mando nada con otro modelo. Mirá Flow y tocá Seguir'
        : 'Ninguna opción de video cumple ' + dur + ' · ' + min + ' o más · ' + rel + ' en ' + quien
          + ' (' + (fuera.join('; ') || 'el menú no ofrece modelos') + '): no mando nada con otro ajuste. Mirá Flow y tocá Seguir';
      await cerrarAjustes();
      await log('⏸ MODELO: ' + motivo);
      pausarSuave(motivo, 'modelo', undefined, soloLP ? 'Video sólo con ' + MODELO_LP() : 'Ningún modelo de video cumple ' + dur);
      throw new Aplazar('modelo');
    }
    modeloElegido = gana.modelo;
    // quedó puesta otra (la última probada, o un modelo puesto DESPUÉS y descartado: sin duración, sin resolución…): a la elegida
    if (ultimoPuesto !== gana.modelo || vistos[vistos.length - 1] !== gana) {
      await modelo(gana.modelo);
      await raw(300);
      await radiosVideo(modo, dur, gana.res, rel, gana.modelo, nv);
    }
    ELEGIDO.set(k, gana);
    await log('🎬 video ' + dur + ' en ' + (CUENTA ? CF.usuario(CUENTA) : '?') + ': ' + gana.modelo + (gana.res ? ' ' + gana.res : '') + ' · ' + (gana.costo === null ? 'sin texto de costo' : gana.costo + ' ' + unidadCosto)
      + (vistos.length > 1 || fuera.length || sinDur.length ? ' (vi: ' + [...vistos.filter((v) => v !== gana).map((v) => v.modelo + (v.res ? ' ' + v.res : '') + ' ' + (v.costo === null ? '?' : v.costo)), ...fuera,
        ...sinDur.map((m) => m + ': sin opciones de duración' + notaFija(fijas, m, dur) + ', no lo uso')].join(' · ') + ')' : ''));
    return gana;
  }
  // (0.7.2 T8, §2.9) Ultra = el LP OFRECIDO con su costo LEÍDO en 0: queda en cuentas[e].ultra (el panel dice «Ultra · 0 créditos»
  // y candidata la pone primera para los videos). Se borra sólo con lo contrario VISTO: el LP con costo leído > 0, o la lista de
  // modelos leída sin el LP. Lo que no se pudo ver (el LP sin la duración pedida, sin texto de costo…) no cambia nada
  async function marcarUltra(lista, vistos) {
    if (!CUENTA) return;
    const lp = vistos.find((v) => esLP(v.modelo) && v.costo !== null);
    const ultra = lp ? lp.costo === 0 : lista && lista.length && !lista.some(esLP) ? false : null;
    if (ultra === null || !!(CTAS[CUENTA] || {}).ultra === ultra) return;
    await setCuenta(CUENTA, { ultra });
    await log(ultra ? '⭐ ' + CF.usuario(CUENTA) + ' es Ultra: ' + MODELO_LP() + ' a 0 ' + unidadCosto + ' (va primera para los videos al cambiar de cuenta)'
      : '· ' + CF.usuario(CUENTA) + ' ya no es Ultra (' + (lp ? MODELO_LP() + ' cuesta ' + lp.costo + ' ' + unidadCosto : 'el menú no ofrece ' + MODELO_LP()) + ')');
  }
  // (0.7.2 T6, §12.6) el menor costo de video LEÍDO en esta cuenta para esta duración (COSTOS: lo que midió masBarato en esta
  // página, cualquier modelo y resolución); null = ninguno medido
  function costoMinimo(dur) {
    if (!CUENTA) return null;
    const fin = '|' + norm(dur);
    let m = null;
    for (const [k, c] of COSTOS) if (k.startsWith(CUENTA + '|') && k.endsWith(fin) && Number.isFinite(c) && (m === null || c < m)) m = c;
    return m;
  }
  const cajaPrompt = () => qsa(SEL.sel.prompt.css).find(vis);
  // ENGANCHE: cómo entra el prompt (lo puede cambiar Leandro). Contrato: al volver, la caja tiene el prompt COMPLETO y exacto; no
  // aprieta Generar ni toca otra cosa de la página; si falla, tira Error.
  // (tipeo 13-11) hoy: se TIPEA carácter por carácter con execCommand('insertText'), el único camino que ProseMirror toma como
  // tecleo de verdad (con textContent no dispara beforeinput/input: lo revierte o lo ignora). Ritmo variable, pausas de frase y
  // typos que se corrigen. Si al terminar el texto no quedó EXACTO (menú «/», autocompletado, regla de entrada), se pega entero
  // como en la 0.7.2.16 y decide la revisión de escribirPrompt: nunca peor que antes. Los números se tocan en TIPEO.
  const TIPEO = {
    // 15-11 (Leandro: «menos tiempo de pausa (mitad al menos), porque cuando escribe el prompt hasta enviar a generar tarda
    // muchísimo»): todo a la mitad. Medido H77: prompt 55–59 s + pausa 10–11 s. Era ms 15 · presupuesto 45 · frase [20,70] ·
    // error [40,160] · salto [120,280]. Test: scripts/verificar/test_tipeo_mitad.py
    ms: 7,                   // base por carácter: 900 caracteres ≈ 6 s
    presupuesto_s: 22,       // techo del tipeo: con más caracteres baja ms
    maxCaracteres: 2500,     // más que esto no se tipea: se pega (2.500 × 7 ms ≈ 18 s)
    error: 0.02,             // typo por carácter; 0.05 = uno cada 20 letras: se nota muchísimo
    pausaFrase: [10, 35],    // extra tras espacio o signo
    pausaError: [20, 80],    // «darse cuenta» del error y corregirlo
    teclas: {                // teclas vecinas (QWERTY) por letra; la que no está, no se equivoca
      a: 'sqz', b: 'vgn', c: 'xvd', d: 'sfe', e: 'wrd', f: 'dgr', g: 'fht', h: 'gjy', i: 'uok',
      j: 'huk', k: 'jil', l: 'kop', m: 'njk', n: 'bmh', o: 'ipl', p: 'olñ', q: 'wa', r: 'etf',
      s: 'adw', t: 'ryg', u: 'yij', v: 'cbg', w: 'qes', x: 'zsc', y: 'tuh', z: 'axs',
    },
  };
  const teclaDe = (c) => c.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');   // «Á» → 'a'; la 'ñ' queda 'ñ'
  const tipearEnCaja = (s) => document.execCommand('insertText', false, s);
  // Ctrl+A + Supr DENTRO del editor: el selectAll de execCommand ya lo usa escribirEn y no toma la página
  function vaciarCaja() {
    document.execCommand('selectAll', false, null);
    document.execCommand('delete', false, null);
  }
  const cajaEnfocada = (ed) => !!ed && (document.activeElement === ed || ed.contains(document.activeElement));
  // Tipeo realista en la caja. Emoji: Array.from (texto[i] parte los pares surrogados). Las esperas van con dormir(): respetan
  // gate() —un freno, una pausa o la pestaña oculta cortan el tipeo al instante— así no se sigue tecleando con un aviso de cuenta
  async function escribirRealista(ed, texto) {
    const chars = Array.from(String(texto).replace(/\r\n?/g, '\n'));
    const ms = Math.min(TIPEO.ms, (TIPEO.presupuesto_s * 1000) / Math.max(1, chars.length));
    for (let i = 0; i < chars.length; i++) {
      if (i % 20 === 0 && !cajaEnfocada(ed)) throw new Error('La caja del prompt perdió el foco durante el tipeo: no sigo a ciegas');
      const c = chars[i];
      const opciones = TIPEO.teclas[teclaDe(c)];
      if (opciones && Math.random() < TIPEO.error) {
        let mala = opciones[Math.floor(Math.random() * opciones.length)];
        if (c !== c.toLowerCase()) mala = mala.toUpperCase();   // el typo de una mayúscula se ve como tecleo, no como minúscula
        tipearEnCaja(mala);                                     // la letra equivocada
        await dormir(ms + azar(TIPEO.pausaError));              // la ve
        document.execCommand('delete', false, null);            // Backspace
        await dormir(ms * 0.8 + azar(TIPEO.pausaError));
      }
      tipearEnCaja(c);
      let d = ms * (0.4 + Math.random() * 1.2);                 // ritmo variable
      if (/[ ,;:.!?…]/.test(c)) d += azar(TIPEO.pausaFrase);    // pausa de frase
      if (c === '\n') d += azar([60, 140]);
      await dormir(d);
    }
  }
  async function ponerPromptEnCaja(ed, texto) {
    ed.focus();
    if (!cajaEnfocada(ed)) throw new Error('La caja del prompt no tomó el foco: no tipeo a ciegas');
    vaciarCaja();
    if (String(texto).length > TIPEO.maxCaracteres) {
      await log('· el prompt tiene ' + String(texto).length + ' caracteres: lo pego entero (no se tipea)');
      tipearEnCaja(texto);
      return;
    }
    await escribirRealista(ed, texto);
    // RED DE SEGURIDAD: el tipeo tiene que dejar el texto EXACTO (espacios y saltos se comparan colapsados). Si el editor lo
    // cambió, se pega entero (camino 0.7.2.16) y la revisión de escribirPrompt decide: nunca peor que antes
    if (txt(ed) !== String(texto).replace(/\s+/g, ' ').trim()) {
      await log('· el tipeo no dejó el prompt exacto (¿menú o autocompletado?): lo pego entero');
      vaciarCaja();
      tipearEnCaja(texto);
    }
  }
  async function escribirPrompt(texto) {
    if (!ARM.ms) armarDesde();   // (H5) sin ingredientes, el armado empieza acá
    const ed = await esperar(cajaPrompt, T.timeout_selector_s || 15, 'la caja del prompt');
    cuentaYa();   // (H7) ídem: ni texto con el freno de cuenta
    ed.focus();
    await ponerPromptEnCaja(ed, texto);
    // (0.7.2.16) la revisión ESPERA a que la caja tenga el prompt completo (antes: 400 ms y una sola mirada); con el pegado de hoy,
    // al instante. Tope tiempos.timeout_prompt_s
    const b = norm(texto);
    const completo = () => { const a = norm(txt(ed)); return a === b || (a.startsWith(b.slice(0, 40)) && a.endsWith(b.slice(-20))); };
    if (!(await blando(esperar(completo, T.timeout_prompt_s || 60, 'el prompt completo')))) throw new Error('El prompt no quedó bien escrito');
    await pausaAccion();
    tramo('prompt');
  }
  // ENGANCHE parte B (dónde se LEE el costo): «La generación consumirá N puntos» (es) primero; «La generación usará N créditos»
  // (es-419, DENTRO del panel de ajustes: leerCosto lo abre en su 3.er intento) con ext.costo_regex_sustitutos si el original no
  // aparece. unidadCosto = la palabra de Flow (puntos / créditos) para el registro, el freno y el «mirar»
  let unidadCosto = 'puntos';
  function costos() {
    const lista = conSust(X, 'costo_regex', 'consumira\\s+(\\d+)\\s+punto');
    const fuentes = [textoPagina()];
    const ATR = ['aria-label', 'title', 'data-tooltip', 'aria-description', 'mattooltip'];
    const RAIZ = ['onsumir', ...(X.costo_atributo_sustitutos || [])];
    for (const e of qsa(ATR.flatMap((a) => RAIZ.map((r) => `[${a}*="${r}"]`)).join(','))) fuentes.push(norm(ATR.map((a) => e.getAttribute(a) || '').join(' ')));
    for (let k = 0; k < lista.length; k++) {
      const re = rx(lista[k], 'g');
      const out = [];
      let u = null;   // (0.7.2 T1, §2.14) la unidad sale de ext.cuenta.unidades (unidadDe)
      for (const f of fuentes) for (const m of f.matchAll(re)) { out.push(parseInt(m[1], 10)); if (!u || u === UNIDAD_DEF()) u = unidadDe(m[0]); }
      if (out.length) { notaClave('ext.costo_regex', k); unidadCosto = u || UNIDAD_DEF(); return out; }
    }
    return [];
  }
  // ENGANCHE parte B (el freno «costo ≠ 0»): hoy sólo pasa el 0 (regla de Leandro); la parte B decide acá cuánto se acepta por cuenta
  // (0.7.1 parte B) las IMÁGENES siguen así (×3 mientras cuesten 0). El video sale con el costo de la opción elegida (enviar)
  const costoOk = (n) => n === 0;
  const frenoCosto = (n, id, esperado) => new Stop(dispararCuenta(esperado === undefined
    ? { motivo: 'esta generación cuesta ' + n + ' ' + unidadCosto, texto: n + ' ' + unidadCosto }
    : { motivo: 'el costo de este envío es ' + n + ' ' + unidadCosto + ' y elegí la opción de ' + (esperado === null ? '(sin texto de costo al elegir)' : esperado) + ' (lo elegí dos veces): no envío', texto: n + ' ≠ ' + esperado + ' ' + unidadCosto }, id).motivo);
  // (0.7.1 parte B) costoAdentro (es-419: el costo vive en el panel de ajustes) → derecho al panel, sin el hover de 0,9 s; con
  // dejarAbierto el panel queda abierto para verificar() (que lo abre igual): un abrir/cerrar menos por envío
  // (13-11, memoria de la caja) esp: con el costo sólo adentro (es-419) y la caja tal cual la dejó la extensión, el costo es el que
  // cajaCerrar leyó con el panel abierto al dejarla así: no se abre otra vez (selectores-v2 memoria_caja_costo: false = releerlo)
  async function leerCosto(boton, dejarAbierto, esp) {
    if (costoAdentro && esp && V.memoria_caja_costo !== false && CAJA && CAJA.costo != null && cajaTiene(esp)) return CAJA.costo;
    let c = costoAdentro ? [] : costos();
    if (!c.length && !costoAdentro) { await blando(hover(boton)); await raw(900); c = costos(); }
    if (c.length) costoFuera = true;   // (13-11) se ve con el panel cerrado: cajaCerrar no lo lee adentro
    if (!c.length) {
      await abrirAjustes(); await raw(300); c = costos();
      if (c.length) { costoAdentro = true; costoFuera = false; }
      if (!dejarAbierto || !c.length) await cerrarAjustes();
    }
    if (!c.length) throw new Stop(dispararCuenta({ motivo: 'no veo «La generación consumirá N puntos» ni «La generación usará N créditos» (¿cambió Flow o cobra?)', texto: 'sin texto de costo' }).motivo);
    return Math.max(...c);
  }

  // ------------------------------------------------------------------ ENVÍO + llegada de sus marcadores
  const memDe = (id, tipo) => {
    const k = id + ':' + tipo;
    if (!MEM.has(k)) MEM.set(k, { anclas: [], snap: new WeakSet(), snapOk: false, cursoFoto: [], st: null, raras: new WeakMap(), cand: '', demas: 0, dudas: 0, tope: false });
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
  const modeloOk = (nombre, t) => { const n = norm(nombre); const LP = LP_TXT(); t = norm(t); return t.includes(n) && (n.includes(LP) || !t.includes(LP)); };
  const esperado = (etiquetas, nombreModelo, prompt, fotogramas) => {
    const chs = huellasChips();
    if (CAJA) CAJA.chips = chs.slice();   // (13-11, memoria de la caja) los ingredientes que puso la extensión: el próximo envío los saca directo
    return { etiquetas, modelo: nombreModelo, prompt: norm(prompt), chips: chs, inicio: fotogramas ? !inicioVacio() : null };
  };
  function difRapida(esp) {   // SIN esperas: lo que se ve sin abrir nada (la caja, las imágenes de la petición, «Inicio»)
    const dif = [];
    const ed = cajaPrompt();
    const a = ed ? norm(txt(ed)) : '';
    if (!ed || (a !== esp.prompt && !(a.startsWith(esp.prompt.slice(0, 40)) && a.endsWith(esp.prompt.slice(-20))))) dif.push('el prompt');
    if (huellasChips().join(',') !== esp.chips.join(',')) dif.push('las imágenes de la petición');
    if (esp.inicio !== null && esp.inicio !== !inicioVacio()) dif.push('«Inicio»');
    // (23-11, FORMATOS-13: pedido 11 s, salió con «14 s» en el botón y nadie lo vio) el botón cerrado contra lo pedido, justo antes del clic
    const bd = desacuerdoCaja(esp.etiquetas || [], cajaLeer());
    if (bd.length) { const b = botonAjustes(); dif.push('el botón de ajustes («' + (b ? txt(b) : '').slice(0, 50) + '»: ' + bd.join(', ') + ')'); }
    return dif;
  }
  async function verificar(esp) {   // los ajustes y el modelo (abre y cierra el panel de ajustes) + lo rápido
    // (13-11, memoria de la caja) la caja está como la dejó la extensión (y el botón cerrado no dice otra cosa): sólo lo rápido
    if (!radios().length && cajaTiene(esp)) return difRapida(esp);
    const dif = [];
    await abrirAjustes();
    for (const l of esp.etiquetas) { const r = radio(l); if (r ? r.getAttribute('aria-checked') !== 'true' : !durMarcada(l)) dif.push('«' + l + '»'); }   // (0.7.2.18) sin radio: la «Longitud»
    const mb = qsa(SEL.sel.modelo.css).find(vis);
    if (esp.modelo && (mb ? !modeloOk(esp.modelo, txt(mb)) : esp.modelo === modeloVideo())) dif.push('el modelo');   // (0.6.0 v2l) video: sin botón = sin confirmar
    await cerrarAjustes();
    return dif.concat(difRapida(esp));
  }
  async function dudoso(item, campo, g, motivo, pausar) {   // el clic salió (o pudo salir) sin ver llegar sus tarjetas
    g.dudoso = motivo;
    await setProg(item.id, { [campo]: g, estado: 'dudoso', error: motivo });
    await log('⚠ DUDOSO ' + item.id + ': ' + motivo + ' — no lo reenvío; si llegan sus tarjetas, las tomo');
    // (0.7.2.42, 27/28-11: un dudoso pausaba TODA la corrida hasta un Seguir, 20-40 min por tanda) sin pausa: frena los envíos nuevos
    // sólo sus primeros ext.dudoso_tope_s (CF.dudosoFrena) y la corrida lo resuelve sola (autoDudosos). ext.dudoso_pausa true = como antes
    if (pausar && X.dudoso_pausa === true) pausarSuave(CF.etiqueta(item) + ' quedó dudoso (' + motivo.slice(0, 120) + '): mirá Flow y tocá Seguir; ese ítem no se reenvía solo', 'mano');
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
    // (0.7.2.14 E, Leandro 06-11: «al abrirse el slot, no debes mandar instantáneamente la siguiente generación») RITMO: menos pedidos
    // por minuto, nunca un envío pegado a otro. Cada envío espera una pausa AL AZAR de CFG.pausaEnvio contada desde AHORA, cuando el
    // ítem ya puede salir (se abrió el cupo, se eligió la madre, terminó una enfriada / un reintento / un Seguir, volvió la pestaña):
    // nunca 0 «porque ya pasó tiempo» (vale para la sonda, los reintentos, alternar y el 1.er envío tras Empezar). El mínimo desde el
    // último clic sale solo: ahora es después de ese clic, así que entre dos clics hay al menos la pausa sorteada (≥ el mínimo del
    // rango) más el armado. pausa_desde_ultimo_clic true = la de H5 (0.7.2.13): se descontaba lo ya esperado desde el último clic
    // (0.7.2.42, Leandro 29-11) con el ritmo por minuto, los envíos de una tanda salen seguidos: 1-3 s (ext.ritmo_minuto.pausa_s); el
    // minuto entre tandas lo pone tandaTraba. Pisa la pausa del panel (CFG.pausaEnvio, que puede haber quedado guardada en [8, 25])
    const pz = azar(RMIN() ? RMIN().pausa_s : CFG.pausaEnvio) * 1000;
    const h5 = V.pausa_desde_ultimo_clic === true;
    const ya = h5 && ultimoClic && ultimoClic.ms ? Date.now() - ultimoClic.ms : 0;
    if (!ARM.ms) armarDesde();
    await dormir(Math.max(0, pz - ya));
    tramo('pausa');
    await gate();
    frenos();
    if (cupoTraba(tipo, tipo === 'video' ? copiasDe(item) : N)) throw new Aplazar('cupo');   // (0.7.2 T5) no entra en el tope de Flow aprendido en esta cuenta: espera un cupo
    if (bloqNoSale(tipo)) throw new Aplazar('bloqueo');   // (0.7.2 T3) la máquina BLOQUEO de esta cuenta (inusual, o el límite de este tipo)
    let b = await esperar(botonEnviar, T.timeout_selector_s || 15, '«Iniciar generación» habilitado');
    tramo('botón');
    const puntos = await leerCosto(b, !!esp, esp);
    tramo('costo');
    // (0.7.1 parte B, regla 03-11) video: sale SÓLO si el costo de la página es IGUAL al de la opción elegida (distinto =
    // Reevaluar: conRepreparar vuelve a elegir UNA vez; la 2.ª, freno con los dos números). Imagen: sólo 0 (si cobra, frena y se
    // le pregunta a Leandro)
    const elegido = tipo === 'video' && esp && esp.costo !== undefined;
    if (elegido && puntos !== esp.costo) { await cerrarAjustes(); throw new Reevaluar(puntos, esp.costo); }
    if (elegido) esp.costo = puntos;
    if (!elegido && !costoOk(puntos)) throw frenoCosto(puntos, item.id);
    // RE-CHEQUEO (hallazgo 5): todo lo del ítem, justo antes del clic; si algo cambió (p. ej. en una pausa), se prepara de nuevo
    const dif = esp ? await verificar(esp) : [];
    tramo('verificar');
    if (dif.length) throw new Repreparar(dif.join(', '));
    b = await esperar(botonEnviar, 5, '«Iniciar generación» habilitado');
    await anotarEnVuelo();   // (0.7.2.21) lo que termino mientras se armaba este envio (observar() no corre en el armado)
    const pdK = perdidoK(tipo);
    const pd = ((await prog(item.id)) || {})[pdK] || null;   // (0.6.1 G1) el envío perdido guardado (se lee ACÁ: abajo, sin esperas)
    // desde acá hasta el clic, SIN esperas: el último vistazo, la foto de la grilla y la marca «el clic sale»
    await gate();
    frenos();
    if (cupoTraba(tipo, tipo === 'video' ? copiasDe(item) : N)) throw new Aplazar('cupo');   // (0.7.2 T5)
    if (bloqNoSale(tipo)) throw new Aplazar('bloqueo');   // (0.7.2 T3)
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
    m.errFoto = ts.filter((t) => t.clase === 'error').map((t) => ({ root: t.root, f: firmaError(t.root) }));   // (0.7.2.41) ídem, las de ERROR
    m.st = null;
    m.cand = '';
    m.demas = 0;
    m.dudas = 0;
    m.tope = false;   // (0.7.2.21) porOrden: se anota de nuevo al ver sus tarjetas
    const g = {
      tipo, n: tipo === 'video' ? copiasDe(item) : N, seq: ++SEQ, t0: Date.now(), p0: msPausa, llegada: false, completo: false, atrib: null, clic: null,
      snapKeys: ts.map((t) => t.key).filter(claveFirme), keys: [], ordenKeys: [], orden: null,
      viejaKey: (ts.find((t) => esFinal(t) && claveFirme(t.key)) || {}).key || null,
      snapNueva: nuevaDe(ts),   // (H5) la tarjeta MÁS NUEVA a la vista al enviar (la primera en la página): si después no está, la grilla vino incompleta
      pedidas: tipo === 'video' ? copiasDe(item) : N,   // (27-10 v2i) las que se pidieron (g.n puede bajar si llegan menos): «✓ TERMINÓ BIEN · 3 de 3»
      cuenta: CUENTA, proyecto: idProyecto(),   // (0.7.1 parte B) dónde se envió: sus tarjetas se buscan y se bajan SÓLO ahí
      modelo: (esp && esp.modelo) || null,   // (0.7.2 T4) con qué modelo salió (el límite diario sin nombre de modelo usa éste)
    };
    const campo = campoDe(tipo);
    const antes = await prog(item.id);
    const clicAntes = ultimoClic;
    await setProg(item.id, { fase, [campo]: g, ['t_' + fase]: hora(), ['puntos_' + tipo]: puntos, limite: null,
      ['cuenta_' + tipo]: CUENTA, ['proyecto_' + tipo]: idProyecto(), ...(tipo === 'video' && esp ? { modelo_video: esp.modelo, res_video: esp.res || null } : {}) });
    tramo('foto');   // (0.7.2.13) el botón habilitado, el último vistazo, la foto de la grilla y la marca en el storage
    try {
      await clicReal(b, '«Iniciar generación»', {
        // (0.6.1 G1) el envío perdido se olvida recién cuando el reenvío SALE (si el último vistazo lo aplaza, desmarcar lo repone)
        antes: async () => { tramo('clic'); g.clic = hora(); g.clicMs = Date.now(); PERDIDOS.delete(kPerdido); await setProg(item.id, { [campo]: g, ...(pd ? { [pdK]: null } : {}) }); },
        ultimo: () => {
          if (pausa) throw new Aplazar('pausa');
          if (retenerOculta()) throw new Aplazar('oculta');   // (0.7.2.14 A) se ocultó durante el armado: el clic no sale (vuelve a la cola)
          if (cupoTraba(tipo, g.n, true)) throw new Aplazar('cupo');   // (0.7.2 T5) con la grilla de AHORA (la preparación pudo tardar)
          const bq = bloqTraba(tipo);   // (0.7.2 T3) 'listo' = este envío es la SONDA del bloqueo; otra cosa que no sea null = no sale
          if (bq && bq !== 'listo') throw new Aplazar('bloqueo');
          const d3 = esp ? difRapida(esp) : [];
          if (d3.length) throw new Repreparar(d3.join(', '));
          // 26-10 v2d (H17): el costo se relee en el ÚLTIMO vistazo (la lectura de arriba es de antes de verificar()); sin lectura no frena
          // (revisión, bajo 10) es-419 (costoAdentro): con el panel cerrado (y para este clic tiene que estarlo) costos() no lee nada;
          // la última lectura posible es la de leerCosto, que ya pasó su chequeo arriba (usarla acá no cambia nada). Lo que cambie
          // entre esa lectura y el clic, es-419 no lo muestra: límite conocido (PROGRESO-072, CHOQUE bajo 10)
          const cobra = costos().filter((x) => (elegido ? x !== esp.costo : !costoOk(x)));
          if (cobra.length && elegido) throw frenoCosto(Math.max(...cobra), item.id, esp.costo);
          if (cobra.length) throw frenoCosto(Math.max(...cobra), item.id);
          ultimoClic = { id: item.id, tipo, g, m, t: g.clic, ms: g.clicMs };   // (27-10 v2i) pasó el último vistazo: el clic sale ahora
          tandaAnotarTipo(tipo);   // (0.7.2.42) el ritmo por minuto: este envío entra en la tanda de su tipo
          if (bq === 'listo') marcarSonda(item.id, g.seq, tipo);
          // (0.7.2 T5) lo NUESTRO en curso en esta cuenta cuando sale el clic (por envío): si Flow rechaza ESTE envío por el límite,
          // el tope aprendido es lo que había en curso ENTONCES (decidirLimite), no lo que salió después
          g.antes = enCursoLista(true);
        },
        desmarcar: async () => { g.clic = null; g.clicMs = null; ultimoClic = clicAntes; soltarSonda(item.id, g.seq); if (perdido) PERDIDOS.set(kPerdido, perdido); await setProg(item.id, { [campo]: g, ...(pd ? { [pdK]: pd } : {}) }); },
      });
    } catch (e) {
      if (!g.clic) { await setProg(item.id, { fase: antes.fase || null, [campo]: antes[campo] || null }); throw e; }
      // (hallazgo 1) el clic pudo haber salido: NUNCA se deshace ni se reenvía solo
      enEnvio = false;
      await dudoso(item, campo, g, 'el clic de envío pudo haber salido (' + String((e && e.message) || e) + ')', !(e instanceof Stop));
      throw e instanceof Stop ? e : new Dudoso(item.id + ': el clic de envío pudo haber salido');
    }
    enEnvio = false;   // ya salió: desde acá una pausa no frena nada (hay que ver llegar sus tarjetas)
    vistaTrasClic();   // (H5) Flow sube la grilla al enviar: la vista de Leandro vuelve a donde estaba
    g.armado = armadoFin();
    ARM.ms = 0;
    if (g.armado) {
      const A = g.armado;
      const pa = (A.tramos.find((x) => x.que === 'pausa') || {}).ms || 0;
      const lim = Number.isFinite(V.demora_aviso_s) ? V.demora_aviso_s : 15;
      if (A.total - pa > lim * 1000) {
        await log('⏱ ' + item.id + ' · ' + tipo + ': ' + seg1(A.total) + ' s del armado al clic (' + A.tramos.filter((x) => x.ms >= 300).map((x) => x.que + ' ' + seg1(x.ms) + ' s').join(' · ')
          + (A.oculto >= 1000 ? '; la pestaña estuvo oculta ' + seg1(A.oculto) + ' s' : '') + ')');
      }
    }
    await descontar(puntos);   // (0.7.1 parte B) saldo estimado = lectura − lo mandado (se relee cuando hace falta: alcanza)
    try {
      await llegada(item, g, m);
    } catch (e) {
      if (e instanceof PorLimite) {   // (27-10 v2j) no salió nada: vuelve a la cola
        // (0.6.1 F1a) para mirar de nuevo antes del reenvío · (G1) también en el storage: sobrevive al F5 y a una corrida nueva
        PERDIDOS.set(kPerdido, { g, snap: m.snap, prompt });
        // (0.7.2 T5) decidirLimite: con algo nuestro en curso al salir el clic → CUPOS; sin nada → máquina BLOQUEO
        // (revisión T4 #3) una IMAGEN con el aviso 5 a la vista (toast, sin tarjeta: avisos_flow.limite_modelo) es el límite de ESE
        // modelo → porLimiteModelo (el siguiente Nano Banana; sin modelo capturable ni el del envío, cae ahí mismo al general). Antes
        // iba al general: aprendía un cupo falso (con algo en curso) o abría un bloqueo, y reintentaba con el MISMO modelo
        const deModelo = tipoK(g.tipo) === 'imagen' && !!conocida(norm(e.texto || ''), listaAv('limite_modelo'));
        if (deModelo) RECH_LIM.add(g.seq);
        await (deModelo ? porLimiteModelo : decidirLimite)(item, campo, g, e.message, [], { [pdK]: { g, prompt, t: hora() } }, e.s, e.texto);
        throw e;
      }
      if (e instanceof Bloqueo) {   // (0.7.2 T3) no salió nada y Flow avisó ACTIVIDAD INUSUAL tras el clic: vuelve a la cola (la sonda del bloqueo)
        PERDIDOS.set(kPerdido, { g, snap: m.snap, prompt });
        await porInusual(item, campo, g, e.message, [], { [pdK]: { g, prompt, t: hora() } }, e.s, e.texto);
        throw e;
      }
      if (e instanceof PorNada) {   // (0.7.2 T2) imagen sin nada en Flow: vuelve a la cola UNA vez (el reenvío mira antes la grilla: F1a)
        PERDIDOS.set(kPerdido, { g, snap: m.snap, prompt });
        await setProg(item.id, { [campo]: null, fase: antes.fase || null, estado: 'pendiente', error: null, reenvio_nada: { t: hora(), texto: e.message.slice(0, 200) }, [pdK]: { g, prompt, t: hora() } });
        await log('↻ ' + item.id + ': la imagen no apareció en Flow (' + e.message.slice(0, 160) + '): la reenvío sola, UNA vez (las imágenes no cuestan; un video nunca se reenvía solo)');
        throw e;
      }
      if (!g.llegada && !e.ambiguo) await dudoso(item, campo, g, String((e && e.message) || e), e instanceof Dudoso);
      throw e;
    }
    await setProg(item.id, { [campo]: g });
    await sumarVentana(item, g);
    // (27-10 v2j) llegaron sus tarjetas: si son de ERROR de límite las reencola observar() (0.7.2 T5: decidirLimite → cupos o bloqueo)
    return g;
  }
  // las tarjetas que aparecen tras apretar y no estaban en la foto ni son de otro envío = las de ESTE envío
  // ¿cuáles son las tarjetas de ESTE envío? (sin esperar: lo usa llegada() y, para un DUDOSO, observar())
  // Un envío nace como marcador («NN %», «en cola»): una tarjeta YA terminada que aparece es de otro envío que Flow
  // volvió a dibujar, nunca de éste. Hallazgo 4: si desde la foto se fue alguna tarjeta EN CURSO (Flow la redibujó)
  // y no apareció una terminada en su lugar, entre las «nuevas» hay una ajena → por identidad NO se atribuye.
  // (0.7.2.41, 28-11 MAYLEN 22:13-22:30: CADA video «aparecieron 2 tarjetas nuevas y pedí 1») una tarjeta de ERROR no es final ni tiene
  // clave: si Flow la vuelve a dibujar (elemento nuevo) o la monta (otra página de la grilla), `nuevos` la contaba como de ESTE envío.
  // firmaError = su medio (si trae) + su texto: la que se fue desde la foto y vuelve con la misma firma es la misma tarjeta
  function firmaError(root) {
    const md = root.querySelector('[data-media-id]');
    const v = md ? null : root.querySelector('video[src],img[src]');
    return (md ? md.getAttribute('data-media-id') : v ? huella(v.getAttribute('src') || '') : '') + '|' + norm(textoSuelto(root)).slice(0, 200);
  }
  // (0.7.2.41) las de error que NO son de este envío: (1) la redibujada de una de la foto (se fue y volvió con su firma) y (2) con más
  // nuevas que las pedidas, la de error SEPARADA de todo marcador en curso nuevo por una tarjeta vieja (un envío llega en bloque)
  function errAjenasLlegada(m, st, ts, ajenas) {
    const viejo = (t) => m.snap.has(t.root) || !!(t.key && st.keys.has(t.key)) || ajenas.some((A) => ligado(A, t.root));
    const out = new Set();
    const idas = (m.errFoto || []).filter((e) => !e.root.isConnected).map((e) => e.f);
    for (const t of ts) {
      if (!idas.length) break;
      if (t.clase !== 'error' || viejo(t)) continue;
      const i = idas.indexOf(firmaError(t.root));
      if (i >= 0) { idas.splice(i, 1); out.add(t.root); }
    }
    return { out, viejo };
  }
  function errSueltas(g, ts, nuevos, viejo) {
    if (nuevos.length <= g.n || !nuevos.some((t) => t.clase === 'curso') || !nuevos.some((t) => t.clase === 'error')) return nuevos;
    const orden = ts.slice().sort((a, b) => (a.root === b.root ? 0 : a.root.compareDocumentPosition(b.root) & Node.DOCUMENT_POSITION_FOLLOWING ? -1 : 1));
    const pos = new Map(orden.map((t, i) => [t.root, i]));
    const viejos = orden.map((t, i) => (viejo(t) ? i : -1)).filter((i) => i >= 0);
    const curso = nuevos.filter((t) => t.clase === 'curso').map((t) => pos.get(t.root));
    const pegada = (i) => curso.some((c) => !viejos.some((k) => k > Math.min(c, i) && k < Math.max(c, i)));
    return nuevos.filter((t) => t.clase !== 'error' || pegada(pos.get(t.root)));
  }
  function evaluarLlegada(item, g, m, ts, st) {
    if (!st.keys) st.keys = new Set(g.snapKeys);
    const ajenas = anclasAjenas(item.id, g.tipo);
    const ea = errAjenasLlegada(m, st, ts, ajenas);
    const nuevos = errSueltas(g, ts, ts.filter((t) => !esFinal(t) && !m.snap.has(t.root) && !(t.key && st.keys.has(t.key)) && !ajenas.some((A) => ligado(A, t.root)) && !ea.out.has(t.root)), ea.viejo);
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
        : 'Tras enviar ' + item.id + ' aparecieron ' + nuevos.length + ' tarjetas nuevas y pedí ' + g.n
          + ' (' + nuevos.map((t) => t.clase + (t.clase === 'error' ? ' «' + textoSuelto(t.root).slice(0, 50) + '»' : '')).join(', ') + ')' };   // (0.7.2.41) cuáles: la próxima se sabe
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
  // (0.7.2 H5) la tarjeta más nueva (la primera en la página) entre las terminadas con clave m: (0.7.2.13 MEDIA 1: antes, firme)
  function nuevaDe(ts) {
    let n = null;
    for (const t of ts) if (esFinal(t) && claveMedia(t.key) && (!n || (t.root.compareDocumentPosition(n.root) & Node.DOCUMENT_POSITION_FOLLOWING))) n = t;
    return n ? n.key : null;
  }
  // (0.7.2 H5) ¿la grilla vino INCOMPLETA? (Flow tras recargar puede no traer la última tanda): no está la tarjeta más nueva que había
  // al enviar, o no está ninguna de las del último envío anterior (mismo proyecto y cuenta, < 3 h). → texto, o null
  // (0.7.2.13 MEDIA 1) sólo claves m:, y sólo cuenta una tarjeta que NO se vio en esta carga de la grilla: la que se vio y ya no
  // está la borró Leandro (o Flow la sacó), no es una grilla que vino sin lo último. Así el chequeo vale sólo si la grilla se cargó
  // DESPUÉS de ese envío (un F5, volver al proyecto): antes, borrar las tarjetas del último envío dejaba DUDOSO y frenaba todo
  function grillaIncompleta(g, ts) {
    if (!g) return null;
    const ks = new Set(ts.map((t) => t.key).filter(claveMedia));
    const noVista = (k) => !ks.has(k) && !CARGA.vistas.has(k);
    if (claveMedia(g.snapNueva) && noVista(g.snapNueva)) return 'no veo la tarjeta más nueva que había al enviar';
    const hasta = g.clicMs || Date.now();
    let ult = null;
    for (const it of ITEMS) {
      const p = PROG[it.id] || {};
      for (const c of ['g_img', 'g_vid']) {
        const o = p[c];
        if (!o || o.fallo || !o.clicMs || !(o.clicMs < hasta) || hasta - o.clicMs > 3 * 3600e3) continue;
        if ((o.proyecto || null) !== (g.proyecto || null) || (o.cuenta || null) !== (g.cuenta || null)) continue;
        const k = (o.keys || []).filter(claveMedia);
        if (k.length && (!ult || o.clicMs > ult.o.clicMs)) ult = { o, k, id: it.id };
      }
    }
    if (ult && ult.k.every(noVista)) return 'no veo las tarjetas de ' + ult.id + ', lo último que salió';
    return null;
  }
  // las tarjetas que aparecen tras apretar y no estaban en la foto ni son de otro envío = las de ESTE envío
  async function llegada(item, g, m) {
    const t0 = Date.now();
    const st = (m.st = { prev: '', estable: 0, tPrimero: 0 });
    // (0.7.2 T2, coordinador 05-11; real 03:46: clic real con la flecha habilitada y en 45 s ni aviso ni tarjeta) una IMAGEN sin NADA
    // nuevo en Flow se reenvía sola UNA vez por ítem (las imágenes no cuestan). El video sigue igual: dudoso, nunca se reenvía solo
    const reNada = V.reenvio_imagen_nada !== false && g.tipo === 'imagen' && !((await prog(item.id)) || {}).reenvio_nada;   // (T3) + el interruptor del json (las suites de los dudosos de antes de T2 lo apagan)
    for (;;) {
      await gate();
      const ts = tiles();
      const r = evaluarLlegada(item, g, m, ts, st);
      // un error en una tarjeta que está llegando es de este envío (rechazo), no un «error nuevo» de la página
      frenos(r.nuevos.map((t) => t.root), r.nuevos.map((t) => ({ t: textoTarjeta(t.root), crudo: textoSuelto(t.root) || txt(t.root) })));
      if (r.ambiguo) throw ambiguo([item.id], r.ambiguo);
      if (r.lista) {
        if (r.como === 'identidad-parcial') await log('⚠ ' + item.id + ': aparecieron ' + r.lista.length + ' marcadores de ' + g.n + ' (sigo con esos)');
        const svOk = señalAviso();   // (0.7.2 T5 · F1a R1) salió con un aviso de límite a la vista: ese aviso queda desmentido (LIM_OK)
        if (svOk && svOk.limite && !svOk.tarjeta && svOk.el) { if (!LIM_VISTO.has(svOk.el)) LIM_VISTO.set(svOk.el, Date.now()); LIM_OK.add(svOk.el); }
        return asignarLlegada(g, m, ts, r.lista, r.como);
      }
      if (Date.now() - t0 > (X.espera_arranque_s || 45) * 1000) {
        // timeout de GENERACIÓN («no arrancó»): algo pudo salir y llegar tarde → dudoso + pausa, nunca se reenvía solo
        // (27-10 v2j) con un LÍMITE de Flow: se mira hasta V.limite_nada_s (60 s) desde el clic y, sin NINGUNA tarjeta nueva (el
        // mismo 👁 «no salió nada»), vuelve a la cola: se reenvía ese ítem (no hay duplicado posible: no apareció nada)
        // (0.6.1 F1a) «no salió nada» = ninguna tarjeta nueva, NI en curso NI ya terminada (r.finSueltos): una terminada que
        // apareció entre dos vueltas es algo que salió → dudoso (como la 0.4.0), nunca reenvío
        const sinNada = !r.nuevos.length && !r.finSueltos;
        let Lt = null;
        // (0.7.2 T3 · T5) cuenta el aviso que está a la vista o el que se vio DESPUÉS del clic (LIMV · INUV, los anota mirarSeñales).
        // Inusual → Bloqueo (máquina BLOQUEO); límite → PorLimite (enviar → decidirLimite: cupos o bloqueo)
        // (T5 · 0.6.1 F1a R1) menos el aviso de límite que ya se veía ANTES de este clic y que un envío nuestro desmintió (limViejoOk):
        // sin él, este envío sin tarjetas es un dudoso (video: nunca se reenvía solo), no un «no salió nada» por límite
        let In = null;
        let inc = null;
        const sv0 = sinNada ? señalAviso() : null;
        const desde = g.clicMs || t0;
        if (sinNada && ((sv0 && sv0.inusual && !sv0.tarjeta) || (INUV && INUV.ms >= desde))) { In = sv0 && sv0.inusual && !sv0.tarjeta ? sv0 : INUV; Lt = null; }
        if (sinNada && !In) {
          if (sv0 && sv0.limite && !sv0.tarjeta && !limViejoOk(sv0.el, desde)) Lt = { s: sv0.s, texto: sv0.texto };
          else if (LIMV && LIMV.ms >= desde && !limViejoOk(LIMV.el, desde)) Lt = LIMV;
        }
        if (!r.nuevos.length && (Lt || In)) {
          const nada = (V.limite_nada_s || 60) * 1000;
          const dt = Date.now() - (g.clicMs || t0);
          if (dt >= nada) {
            await log('👁 ' + item.id + ': no salió nada (ninguna tarjeta nueva en ' + Math.round(dt / 1000) + ' s desde el clic de las ' + String(g.clic || '').slice(11, 19) + ')');
            const A = In || Lt;
            const e = In ? new Bloqueo('Flow avisó «' + In.s + '» y no salió nada') : new PorLimite('Flow dijo «' + Lt.s + '» y no salió nada');
            e.s = A.s;
            e.texto = A.texto || null;
            throw e;
          }
        } else if (!r.nuevos.length && reNada && !r.finSueltos && Date.now() - (g.clicMs || t0) <= (V.vistazo_nada_s || 60) * 1000) {
          // (0.7.2 T2) imagen: se sigue mirando hasta V.vistazo_nada_s desde el clic (lo que pide la mirada de `reintentar` para decir «no salió nada»)
        } else if (!r.nuevos.length && reNada && !r.finSueltos && (inc = grillaIncompleta(g, ts))) {
          // (0.7.2 H5) sin lo último que había, «no veo nada nuevo» no prueba nada: dudoso, nunca un reenvío a ciegas
          await log('⚠ ' + item.id + ': la grilla vino incompleta (' + inc + '): no concluyo «no salió nada» y no la reenvío');
          throw new Dudoso('la grilla de Flow vino incompleta (' + inc + '): no sé si ' + item.id + ' salió. Mirá Flow (si dice «Cargando…», un F5) y tocá Seguir');
        } else if (!r.nuevos.length && reNada && !r.finSueltos && miradaDudoso(item, { g, campo: 'g_img' }).que === 'nada') {
          throw new PorNada(miradaDudoso(item, { g, campo: 'g_img' }).texto);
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
        if (g.proyecto && parado(p) && g.proyecto !== idProyecto()) continue;   // (0.7.1 parte B) su tarjeta vive en el proyecto de otra cuenta
        // (0.7.2.13) una imagen «lista en Flow» (en_flow: la elegida no se baja) no necesita nada más
        const necesita = campo === 'g_img' ? !p.elegida || (it.tipo === 'imagen' && !Object.keys(p.bajados || {}).length && !p.en_flow) : !p.vid_bajado;
        if (necesita) out.push({ item: it, p, g, campo, m: memDe(it.id, g.tipo) });
      }
    }
    return out;
  }
  const PENDIENTES_SONDA = [];   // tarjetas para «Reutilizar petición» (las lee la acción, fuera de la observación)
  // (0.7.2.21, 15-11 H77 ref6-aroll-V4r) las CLAVES de las tarjetas terminadas de un envio. UNA funcion para los dos que las anotan:
  // observar() (cada vuelta) y anotarEnVuelo() (justo antes de la foto de cada envio). Consumidores de g.keys: observar (ligadas y
  // conocidas), tardiasSinFoto (propias), grillaIncompleta (claveMedia) y, via ordenKeys, la bajada y la eleccion.
  function sumarClaves(g, fin) {
    let n = 0;
    for (const t of fin) if (claveFirme(t.key) && !g.keys.includes(t.key)) { g.keys.push(t.key); n++; }
    return n;
  }
  // (0.7.2.21) la grilla desde el lado NUEVO (g.orden: 'primero' = lo nuevo arriba, como Flow; 'ultimo' = abajo). Mismo criterio de
  // posicion que asignarLlegada (g.orden) y nuevaDe (compareDocumentPosition).
  const desdeLoNuevo = (ts, orden) => {
    const w = ts.slice().sort((x, y) => (x.root === y.root ? 0 : x.root.compareDocumentPosition(y.root) & Node.DOCUMENT_POSITION_FOLLOWING ? -1 : 1));
    return orden === 'ultimo' ? w.reverse() : w;
  };
  // (0.7.2.21) es verdad que las tarjetas de `a` (a.ligadas, con su ancla viva) son las PRIMERAS desde el lado nuevo, salvo las de envios
  // posteriores (seq mayor, con dueno)? -> true/false. Se anota en a.m.tope cada vez que se lo ve entero (observar, anotarEnVuelo); porOrden lo exige.
  function alTope(a, ts, dueño) {
    if (!a.g.orden || !a.ligadas.length) return false;
    const mias = new Set(a.ligadas.map((t) => t.root));
    const w = desdeLoNuevo(ts, a.g.orden);
    let i = 0;
    for (; i < w.length && !mias.has(w[i].root); i++) {
      const b = dueño.get(w[i].root);
      if (!b || b === a || b.g.seq <= a.g.seq) return false;   // arriba de las suyas hay algo que no es de un envio posterior
    }
    for (; i < w.length && mias.has(w[i].root); i++) mias.delete(w[i].root);
    return mias.size === 0;   // y las suyas, juntas
  }
  // (0.7.2.21) ORDEN DE LLEGADA (recuperacion de observar, rama "unica" con mas candidatas que las que faltan): `a` perdio TODAS sus
  // anclas (Flow redibujo la grilla) y sus claves no aparecen (otra url). Flow pone lo nuevo de un lado: si la ultima vez que se lo vio
  // entero sus tarjetas eran las primeras despues de las de envios posteriores (a.m.tope) y ahora las de TODOS los envios posteriores
  // activos estan juntas en ese lado y ancladas, las suyas son las `need` que siguen, y tienen que ser todas candidatas (terminadas, sin
  // dueno, nuevas para su foto). Si algo no cierra -> null: sigue el freno de siempre (nunca adivina).
  function porOrden(a, grupos, ts, dueño, cand, need) {
    if (!a.m.tope || !a.g.orden || a.ligadas.length || need !== a.g.n) return null;
    const despues = grupos.filter((b) => b !== a && b.g.seq > a.g.seq);
    if (!despues.length || despues.some((b) => b.perdio || !b.ligadas.length)) return null;
    const suyas = new Set(despues.flatMap((b) => b.ligadas.map((t) => t.root)));
    const w = desdeLoNuevo(ts, a.g.orden);
    let i = 0;
    for (; i < w.length && suyas.has(w[i].root); i++) suyas.delete(w[i].root);
    if (suyas.size) return null;
    const run = w.slice(i, i + need);
    const c = new Set(cand.map((t) => t.root));
    return run.length === need && run.every((t) => c.has(t.root)) ? run : null;
  }
  // (0.7.2.21, 15-11 H77: V4r termino MIENTRAS se armaba V5r; con el tipeo a la mitad son ~35 s sin observar()) JUSTO ANTES DE LA FOTO
  // de cada envio: las claves de lo que termino en vuelo (sumarClaves) y a.m.tope (alTope), con las anclas todavia vivas. Si Flow
  // redibuja la grilla al llegar las tarjetas del envio nuevo, observar() las reconoce por clave (o por orden) en vez de frenar.
  async function anotarEnVuelo() {
    const grupos = gruposActivos().filter((a) => a.g.llegada && !a.g.completo);
    if (!grupos.length) return;
    const ts = tiles();
    const dueño = new Map();
    for (const a of grupos) {
      const keys = new Set(a.g.keys || []);
      a.ligadas = ts.filter((t) => (t.key && keys.has(t.key)) || a.m.anclas.some((A) => A.isConnected && ligado(A, t.root)));
      for (const t of a.ligadas) dueño.set(t.root, dueño.has(t.root) && dueño.get(t.root) !== a ? null : a);
    }
    for (const a of grupos) {
      if (a.ligadas.some((t) => dueño.get(t.root) !== a)) continue;   // una tarjeta de dos envios: lo decide observar() (ambiguo)
      a.m.tope = alTope(a, ts, dueño);
      if (sumarClaves(a.g, a.ligadas.filter(esFinal))) await setProg(a.item.id, { [a.campo]: a.g });
    }
  }
  async function observar() {
    const grupos = gruposActivos();
    if (!grupos.length) return grupos;
    const ts = tiles();
    const scr = scrollGrilla();
    // (H5) + lo que movimos nosotros (devolver la vista, centrar una tarjeta) entre dos vueltas: tampoco es «grilla inestable»
    const scrolleo = (observar.scr !== undefined && observar.scr !== scr) || (observar.mov !== undefined && observar.mov !== movNuestro);
    observar.scr = scr;
    observar.mov = movNuestro;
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
        // (0.7.2.42) pasados ext.dudoso_tope_s ya NO frena (CF.dudosoFrena): ocupa sólo su lugar y la corrida lo mira sola
        const frena = CF.dudosoFrena(a.g, Date.now(), X.dudoso_tope_s);
        const sigue = frena ? 'no mando imágenes ni videos nuevos hasta que lo resuelvas en el panel' : 'ya no frena la cola (ocupa sólo su lugar; la corrida lo mira sola y lo reenvía UNA vez si no salió nada)';
        await log('⚠ ' + a.item.id + ': dudoso hace ' + min + ' min (no aparecieron sus tarjetas): ' + sigue);
        avisar('dudoso', 'Cola Flow: ' + CF.etiqueta(a.item) + ' dudoso hace ' + min + ' min', 'Mirá Flow; si no salió nada, tocá la fila (1 toque = saltear, 2 = reenviar). ' + (frena ? 'Mientras, no mando imágenes ni videos nuevos.' : 'La cola sigue con lo demás.'));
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
    for (const a of grupos) if (!a.perdio && a.ligadas.length) a.m.tope = alTope(a, ts, dueño);   // (0.7.2.21) para porOrden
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
          const run = quieto ? porOrden(a, grupos, ts, dueño, cand, need) : null;   // (0.7.2.21) el orden de llegada, si alcanza
          if (run) {
            for (const t of run) { a.m.anclas.push(t.root); a.ligadas.push(t); dueño.set(t.root, a); }
            a.g.atrib = (a.g.atrib || '') + '+orden';
            await log('· ' + a.item.id + ': tarjetas re-encontradas por ORDEN de llegada (las ' + need + ' que siguen a las de los envíos posteriores; había ' + cand.length + ' candidatas)');
          } else {
            a.m.demas = quieto ? a.m.demas + 1 : 0;
            if (a.m.demas >= (V.vueltas_confirmar || 3)) throw ambiguo([a.item.id], 'Hay más tarjetas nuevas de las ' + need + ' que faltan de ' + a.item.id + ' (¿generaste algo a mano?)');
          }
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
    // (28-11 MAYLEN may1383-P21) ERROR HUÉRFANO: la recuperación de arriba mira sólo TERMINADAS (esFinal); un envío que perdió su
    // identidad (F5 / pestaña reabierta) y cuya tarjeta salió en ERROR («actividad inusual…») quedaba «generando» para siempre. Una
    // tarjeta de error sin dueño se le atribuye a un perdido SIN tarjetas cuando (1) su texto es el de SU prompt (dueñoPorPrompt contra
    // los prompts de imagen y video de TODOS los ítems: los 4-gramas compartidos no cuentan), (2) ninguna tarjeta generando puede ser
    // suya (cursoQuePuedeSer) y (3) lo mismo dos vueltas seguidas. Sin el texto del prompt → «Reutilizar petición» (PENDIENTES_SONDA,
    // como el reparto de abajo). Atribuida, la sigue el camino de siempre (claseEnvio → porInusual / reintentoPasajero / rechazar)
    const perdidosSin = grupos.filter((a) => (a.g.llegada || tardeSinFoto(a)) && !a.g.completo && a.perdio && !a.ligadas.length);
    if (perdidosSin.length) {
      const enRech = (t) => rechazadas.some((R) => R.isConnected && (R === t.root || ligado(R, t.root)));
      const errLibres = ts.filter((t) => t.clase === 'error' && !dueño.has(t.root) && !(t.key && conocidas.has(t.key)) && !anclada(t) && !enRech(t));
      const ps = ITEMS.flatMap((i) => [['imagen', i.prompt_imagen], ['video', i.prompt_video]].filter((x) => x[1]).map(([tipo, prompt]) => ({ id: i.id + '\u0001' + tipo, prompt })));
      const porA = new Map();
      for (const t of errLibres) {
        const w = dueñoPorPrompt(t.root, ps);
        const a = w && perdidosSin.find((x) => x.item.id + '\u0001' + x.g.tipo === w);
        if (a) { if (!(t.key && (a.g.snapKeys || []).includes(t.key))) porA.set(a, (porA.get(a) || []).concat(t)); continue; }
        if (w || V.sonda_reutilizar === false || !t.clase) continue;
        for (const tipo of [...new Set(perdidosSin.map((x) => x.g.tipo))]) {
          if (PENDIENTES_SONDA.some((x) => x.root === t.root && x.tipo === tipo) || PENDIENTES_SONDA.filter((x) => !x.hecho).length >= 4) continue;
          PENDIENTES_SONDA.push({ root: t.root, t, ids: perdidosSin.filter((x) => x.g.tipo === tipo).map((x) => x.item.id), tipo });
        }
      }
      for (const a of perdidosSin) {
        const sus = (porA.get(a) || []).slice(0, a.g.n || 1);
        const firma = sus.map((t) => t.key || idElem(t.root)).sort().join(',');
        const quieto = !!firma && firma === a.m.errFirma;
        a.m.errFirma = firma;
        if (!quieto || cursoQuePuedeSer(ts, a.item.id, a.g.tipo).n) continue;
        for (const t of sus) { a.m.anclas.push(t.root); a.ligadas.push(t); dueño.set(t.root, a); }
        a.g.atrib = (a.g.atrib || '') + '+error-prompt';
        if (!a.g.llegada) { a.g.llegada = true; await recuperado(a, 'su tarjeta de ERROR apareció (por su prompt)'); }
        await log('· ' + a.item.id + ': su tarjeta de ERROR re-encontrada por su prompt (se había perdido la atribución): la tomo');
      }
    }
    // (0.7.2 T5) los rechazos por LÍMITE de esta vuelta se anotan ANTES de decidir ninguno (RECH_LIM): Flow no los dejó generar, así
    // que no ocupaban cupo; el tope que aprende uno no cuenta a otro rechazado en la misma vuelta (sea cual sea el orden de la cola)
    for (const a of grupos) {
      if (!a.g.llegada || a.g.completo || a.ligadas.some((t) => t.clase === 'curso' || esFinal(t))) continue;
      const errs = a.ligadas.filter((t) => t.clase === 'error');
      const cl = errs.length ? claseEnvio(errs) : null;
      if (cl && (cl.clase === 'limite' || cl.clase === 'limite_modelo')) RECH_LIM.add(a.g.seq);
    }
    // terminados: todas sus tarjetas con medio y ninguna en curso
    for (const a of grupos) {
      const fin = a.ligadas.filter(esFinal);
      const curso = a.ligadas.filter((t) => t.clase === 'curso');
      sumarClaves(a.g, fin);   // (0.7.2.21) la misma que anotarEnVuelo
      a.fin = fin;
      a.m.curso = { seq: a.g.seq, n: curso.length };   // (0.7.2 T5) sus tarjetas en curso (Queued incluidas) en esta vuelta: los cupos
      if (!a.g.llegada) continue;
      // (28-11, may1383-P21) desde cuándo NO se ve ninguna tarjeta suya (g.sinVer; null al volver a verlas): CF.huerfano lo lee
      // (`alternar --forzar`, recargar). Se guarda sólo al cambiar
      const sinTarjetas = a.ligadas.length === 0;
      if (!a.g.completo && sinTarjetas !== Number.isFinite(a.g.sinVer)) {
        a.g.sinVer = sinTarjetas ? Date.now() : null;
        await setProg(a.item.id, { [a.campo]: a.g });
      }
      if (!a.g.completo) await verPct(a, curso);
      const errs = a.ligadas.filter((t) => t.clase === 'error');
      if (errs.length) {   // CUENTA escrita en una tarjeta nuestra («límite alcanzado» en la celda) → freno total
        const sc = señalCuenta(errs.map((t) => ({ t: textoTarjeta(t.root), crudo: textoSuelto(t.root) || txt(t.root) })));
        if (sc) throw new Stop(dispararCuenta(sc, a.item.id).motivo);
      }
      // (0.7.2 T1, BRIEF §2.1) la CLASE del aviso (la de su tarjeta más grave) va al registro una vez por cambio. En T1 hace lo de la
      // 0.7.1 (pasajero y políticas = rechazo; límite = vuelve a la cola) salvo «desconocida» (pausa con el texto EXACTO y la pista)
      const cl = errs.length ? claseEnvio(errs) : null;
      if (cl && a.m.claseLog !== cl.clase + '|' + cl.texto) {
        a.m.claseLog = cl.clase + '|' + cl.texto;
        await log('· aviso de Flow (' + cl.clase + ') en ' + a.item.id + ': «' + cl.texto.slice(0, 200) + '»' + (cl.noCobro ? ' (no se cobró)' : ''));
      }
      // (0.7.2 T3) máquina BLOQUEO: una tarjeta suya TERMINÓ, o el error es de OTRA clase (Flow aceptó el envío) → la sonda salió bien
      if (!a.g.completo && (fin.length || (cl && ['pasajero', 'politicas', 'desconocida'].includes(cl.clase)))) bloqueoOk(a.item.id, a.g.seq, fin.length ? 'terminó una tarjeta' : 'trajo un error de otra clase (' + cl.clase + ')');
      // INUSUAL en una tarjeta nuestra y nada terminado → la máquina, AL INSTANTE (aunque otras tarjetas del envío sigan en curso)
      if (!a.g.completo && cl && cl.clase === 'inusual' && !fin.length) bloqueoGolpe('inusual', null, { id: a.item.id, seq: a.g.seq }, cl.texto, cl.s, a.item.id);
      // RECHAZO: Flow dijo que no (políticas, «no se pudo generar»…) y ya no queda nada en curso
      if (!a.g.completo && errs.length && !curso.length && fin.length + errs.length >= Math.min(a.g.n, a.g.nAnclas || a.g.n)) {
        const texto = cl.texto;
        // (27-10 v2j, 13:46 real) «Error · Has alcanzado tu límite de uso… · No se te ha cobrado»: NO es un rechazo de políticas
        // (no cuenta para 3 de 5), ni un freno: vuelve a la cola y se reenvía tras la espera; sus tarjetas de error quedan
        // (0.7.2 T4) límite de un MODELO de imagen («daily limit for Nano Banana Pro…») → el siguiente Nano Banana (porLimiteModelo);
        // el de un modelo de VIDEO sigue como límite general (BRIEF §2.6, A CONFIRMAR #5: nunca se pasa a un modelo más caro)
        if (!fin.length && (cl.clase === 'limite' || cl.clase === 'limite_modelo')) {
          const tl = texto.slice(0, 240);
          a.g.completo = true;
          a.g.fallo = 'límite';
          // (0.7.2 T5) decidirLimite: con algo nuestro en curso al salir su clic → CUPOS; sin nada → máquina BLOQUEO
          await (cl.clase === 'limite_modelo' && tipoK(a.g.tipo) === 'imagen' ? porLimiteModelo : decidirLimite)(a.item, a.campo, a.g, 'sus ' + errs.length + ' tarjetas dicen «' + tl + '»', (a.m.anclas || []).concat(errs.map((x) => x.root)), null, cl.s, texto);
          continue;
        }
        if (!fin.length && cl.clase === 'inusual') {   // (0.7.2 T3) actividad inusual: vuelve a la cola (la máquina ya golpeó arriba)
          a.g.completo = true;
          a.g.fallo = 'inusual';
          await porInusual(a.item, a.campo, a.g, 'sus ' + errs.length + ' tarjetas dicen «' + texto.slice(0, 240) + '»', (a.m.anclas || []).concat(errs.map((x) => x.root)), null, cl.s, texto);
          continue;
        }
        if (!fin.length && cl.clase === 'desconocida') { await errorDesconocido(a, texto); continue; }
        // (0.7.2 T2, BRIEF §2.2) TODAS sus tarjetas = fallo PASAJERO → vuelve a la cola con su hora (reintento k de 10); políticas → rechazo
        if (!fin.length && cl.clase === 'pasajero') { await reintentoPasajero(a, texto, cl.noCobro, errs.map((x) => x.root)); continue; }
        if (!fin.length) { await rechazar(a, texto, cl.clase); continue; }
        a.g.n = fin.length;   // salieron algunas: se usan esas; la que falló queda anotada
        a.g.parcial = texto;
        await setProg(a.item.id, { error: errs.length + ' de ' + (fin.length + errs.length) + ' fallaron en Flow: «' + texto + '»' });
        await log('⚠ ' + a.item.id + ': ' + errs.length + ' de ' + (fin.length + errs.length) + ' fallaron («' + texto + '», ' + cl.clase + '): sigo con ' + fin.length);
        if (cl.clase === 'desconocida') {
          await log('· ' + a.item.id + ': ' + PISTA_CLAVE);
          pausarSuave(CF.etiqueta(a.item) + ': Flow mostró un error que no conozco en ' + errs.length + ' de sus tarjetas: «' + texto.slice(0, 120) + '». Sigo con las ' + fin.length
            + ' que salieron; no mando nada nuevo: mirá Flow y tocá Seguir', 'rara', undefined, null, texto);
        }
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
          // (0.7.2 T1) la CLASE del texto: límite → vuelve a la cola; políticas / pasajero → rechazo (como una tarjeta de error en T1);
          // las dos, sólo si NADA más de este envío se genera ni terminó. Lo demás → pausa con el texto EXACTO (y la pista de la clave)
          const ct = claseTarjeta(tx);
          if (ct.clase !== 'desconocida' && a.m.claseLog !== ct.clase + '|' + tx) {
            a.m.claseLog = ct.clase + '|' + tx;
            await log('· aviso de Flow (' + ct.clase + ') en ' + a.item.id + ': «' + tx.slice(0, 200) + '»' + (ct.noCobro ? ' (no se cobró)' : ''));
          }
          if (!curso.length && !fin.length && (ct.clase === 'limite' || ct.clase === 'limite_modelo')) {   // (27-10 v2j) su tarjeta dice «límite»: vuelve a la cola (no es «texto raro»)
            a.g.completo = true;
            a.g.fallo = 'límite';
            await (ct.clase === 'limite_modelo' && tipoK(a.g.tipo) === 'imagen' ? porLimiteModelo : decidirLimite)(a.item, a.campo, a.g, 'su tarjeta dice «' + tx.slice(0, 200) + '»', a.m.anclas.slice(), null, ct.s, tx);   // (0.7.2 T3 · T4 · T5)
            break;
          }
          if (!curso.length && !fin.length && ct.clase === 'inusual') {   // (0.7.2 T3) actividad inusual → máquina BLOQUEO y vuelve a la cola
            a.g.completo = true;
            a.g.fallo = 'inusual';
            await porInusual(a.item, a.campo, a.g, 'su tarjeta dice «' + tx.slice(0, 200) + '»', a.m.anclas.slice(), null, ct.s, tx);
            break;
          }
          if (!curso.length && !fin.length && ct.clase === 'pasajero') { await reintentoPasajero(a, tx.slice(0, 300), ct.noCobro, a.m.anclas.slice()); break; }   // (0.7.2 T2)
          if (!curso.length && !fin.length && ct.clase === 'politicas') { await rechazar(a, tx.slice(0, 300), ct.clase); break; }
          const nuevo = ct.clase === 'desconocida';
          const dice = nuevo ? 'Flow mostró un error que no conozco: «' + tx.slice(0, 120) + '»' : 'su tarjeta dice «' + tx.slice(0, 120) + '» (' + ct.clase + ') y otras del envío siguen o ya salieron';
          await setProg(a.item.id, { error: nuevo ? 'Flow mostró un error que no conozco: «' + tx.slice(0, 150) + '»' : 'su tarjeta dice «' + tx.slice(0, 150) + '»' });
          await log('⚠ ' + a.item.id + ': ' + (nuevo ? 'Flow mostró un error que no conozco: «' + tx.slice(0, 200) + '» · ' + PISTA_CLAVE : dice));
          pausarSuave(CF.etiqueta(a.item) + ': ' + dice + '. No mando nada nuevo; mirá Flow y tocá Seguir', 'rara', undefined, null, tx);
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
        // (0.7.2 T2) salió en un reintento del fallo pasajero: el reintento se borra (el próximo envío del ítem arranca de 1)
        // (0.7.2 T3, revisión T1-T3 #3) también el contador de reenvíos por límite (reintentos_limite): el tope por ítem vale por FASE (antes los reenvíos
        // por el límite de la imagen de un video_broll seguían contando para su video)
        const rk = (await prog(a.item.id)).reintento;
        await setProg(a.item.id, { [a.campo]: a.g, [tc]: hora(), fase: a.g.tipo === 'imagen' ? 'img_lista' : 'vid_lista', reintento: null, reenvio_nada: null, reintentos_limite: null });
        if (rk && rk.k) await log('· ' + a.item.id + ': salió en el reintento ' + rk.k + ' de ' + (rk.n || 10) + ' (Flow había dicho «' + String(rk.motivo || '').slice(0, 80) + '»)');
        await resolverVentana(a.item, a.g, false);
        await log((a.g.tipo === 'imagen' ? 'Imágenes listas · ' : 'Videos listos · ') + a.item.id + ' (' + a.g.atrib + ')');
      } else if (!a.g.completo) {
        await setProg(a.item.id, { [a.campo]: a.g });
      }
      const lim = limiteDe(a.g.tipo);
      if (!a.g.completo && !a.g.vencido && Date.now() - (a.g.reloj || a.g.t0) - (msPausa - (a.g.p0 || 0)) > lim) {
        a.g.vencido = hora();
        a.g.visto = false;
        await setProg(a.item.id, { [a.campo]: a.g });
        pausarSuave('Pasaron ' + Math.round(lim / 60000) + ' min y de ' + a.item.id + ' llegaron ' + fin.length + ' de ' + a.g.n + ': no mando nada nuevo. Mirá Flow; Seguir sigue esperando' + (fin.length ? ' (o sigue con las que llegaron, si no queda nada en curso)' : ''), 'tarde');
      }
    }
    return grupos;
  }
  const limiteDe = (tipo) => (tipo === 'imagen' ? T.timeout_imagen_s || 300 : T.timeout_video_s || 900) * 1000;
  // (0.7.2 T1, BRIEF §2.11) «NN %» por tarjeta en curso: g.pcts (la fila del panel y el estado del puente), g.cola (todas en
  // «Queued»/«en cola») y la ALARMA del % quieto: una tarjeta (no en cola) que no cambia su % en pct_quieto_s[tipo] → UNA línea y
  // UNA notificación (pct-<id>, sin requireInteraction), la fila con «⚠ 5 min en 37 %»; se rearma cuando el % se mueve. NUNCA pausa
  async function verPct(a, curso) {
    const m = a.m.pct || (a.m.pct = new Map());
    const ahora = Date.now();
    const lim = (((V.pct_quieto_s || {})[a.g.tipo]) || (a.g.tipo === 'imagen' ? 120 : 300)) * 1000;
    const vivos = new Set();
    let quieto = null;
    let nuevo = null;   // la tarjeta que se quedó quieta en ESTA vuelta (varias a la vez = una línea y una notificación)
    for (const t of curso) {
      vivos.add(t.root);
      if (t.cola || !Number.isFinite(t.pct)) { m.delete(t.root); continue; }
      let e = m.get(t.root);
      if (e && e.v !== t.pct) bloqueoOk(a.item.id, a.g.seq, 'avanza (' + e.v + ' → ' + t.pct + ' %)');   // (0.7.2 T3) su % se movió: la sonda salió bien
      if (!e || e.v !== t.pct) { e = { v: t.pct, ms: ahora, avisado: false }; m.set(t.root, e); }
      if (ahora - e.ms < lim) continue;
      if (!quieto || e.ms < quieto.desde) quieto = { pct: e.v, desde: e.ms };
      if (e.avisado) continue;
      e.avisado = true;
      if (!nuevo || e.ms < nuevo.ms) nuevo = e;
    }
    if (nuevo) {
      const dur = CF.durTexto(ahora - nuevo.ms);
      await log('⚠ ' + a.item.id + ': ' + dur + ' en ' + nuevo.v + ' % (no pauso)');
      avisar('pct-' + a.item.id, 'Cola Flow: ' + CF.etiqueta(a.item) + ' no avanza', 'Lleva ' + dur + ' en ' + nuevo.v + ' %' + (CUENTA ? ' en ' + CF.usuario(CUENTA) : '') + '. No pauso: mirá Flow si querés.');
    }
    for (const k of [...m.keys()]) if (!vivos.has(k)) m.delete(k);
    const ps = curso.filter((t) => !t.cola && Number.isFinite(t.pct)).map((t) => t.pct);
    const pcts = ps.length ? ps : null;
    const cola = curso.length > 0 && curso.every((t) => t.cola);
    // se guarda (setProg) sólo cuando CAMBIA: el %, la cola o la marca del % quieto
    const firma = JSON.stringify([pcts, cola, quieto && quieto.pct, quieto && quieto.desde]);
    a.g.pcts = pcts;
    a.g.cola = cola;
    a.g.quieto = quieto;
    if (a.m.pctFirma !== firma) {
      a.m.pctFirma = firma;
      await setProg(a.item.id, { [a.campo]: a.g });
    }
  }
  async function recuperado(a, como) {   // un dudoso cuyas tarjetas aparecieron: vuelve a ser un envío normal
    a.g.dudoso = null;
    a.g.reloj = Date.now();   // su tiempo de generación corre desde que aparecieron (si no, llega «vencido» y pausa)
    a.g.p0 = msPausa;
    await setProg(a.item.id, { [a.campo]: a.g, estado: 'en curso', error: null });
    await sumarVentana(a.item, a.g);
    await log('· ' + a.item.id + ': ' + como + ': sigue');
    await logGenerando(a.item, a.g, como);
  }
  // el envío entero termina en error (rechazo o error que no conozco): no se reenvía solo
  function cerrarEnError(a, texto) {
    a.g.completo = true;
    a.g.fallo = texto;
    a.g.t_listo = hora();
    // (H6) sus tarjetas de error siguen siendo NUESTRAS: si Leandro lo reintenta desde el panel, enviar() suelta las anclas
    // y esas tarjetas viejas saltarían como «error nuevo» de la página (pausa falsa)
    for (let i = rechazadas.length - 1; i >= 0; i--) if (!rechazadas[i].isConnected) rechazadas.splice(i, 1);
    const eran = (a.m.anclas || []).concat((a.ligadas || []).filter((t) => t.clase === 'error').map((t) => t.root));
    for (const R of eran) if (R.isConnected && !rechazadas.includes(R)) rechazadas.push(R);
  }
  // (0.7.2 T1) clase = la de claseTarjeta: 'politicas' lo dice el registro · (0.7.2 T2) tras = n: el rechazo FINAL del fallo pasajero,
  // después de sus n reintentos: suma 1 en 3 de 5 (Leandro 05-11, #1) y es la ÚNICA notificación del pasajero (pasajero-<id>)
  async function rechazar(a, texto, clase, tras) {   // Flow rechazó el envío entero: el clip queda en error y NO se reenvía solo
    cerrarEnError(a, texto);
    // (29-11, HERRAMIENTA Chiara) rechazo por MENORES («…menores de edad», «minors»): el ítem queda marcado reescribir = 'menores'
    // (el coordinador cambia la frase con scripts/chiara/chiara.py y lo vuelve a cargar); nunca se reenvía igual
    const menores = clase === 'politicas' && /\bmenor(es)?\b|\bminors?\b|\bchild(ren)?\b/i.test(String(texto || ''));
    if (menores) await log('✎ REESCRIBIR ' + a.item.id + ': Flow lo rechazó por MENORES (cambiar el prompt; no lo reenvío igual)');
    await setProg(a.item.id, { [a.campo]: a.g, estado: 'error', rechazo: true, reintento: null, fase: a.g.tipo === 'imagen' ? 'img_rechazada' : 'vid_rechazado',
      reescribir: menores ? 'menores' : null,
      error: tras ? 'Flow falló ' + (tras + 1) + ' veces seguidas (fallo pasajero): «' + texto + '»' : 'Flow lo rechazó: «' + texto + '»' });
    await log(tras ? '✗ ' + a.item.id + ': rechazado tras ' + tras + ' reintentos (Flow: «' + texto + '»)'
      : clase === 'politicas' ? '✗ ' + a.item.id + ': Flow lo rechazó por políticas: «' + texto + '» (no lo reenvío)'
        : '✗ RECHAZO de Flow · ' + a.item.id + ': «' + texto + '» (no lo reenvío' + (clase ? '; clase: ' + clase : '') + ')');
    await log(CF.finTexto(a.item.id, await prog(a.item.id)));   // (27-10 v2i) «⚠ TERMINÓ CON FALLAS · <id>: 0 de 3 …»
    await resolverVentana(a.item, a.g, true);
    if (tras) avisar('pasajero-' + a.item.id, 'Cola Flow: ' + CF.etiqueta(a.item) + ' rechazado', 'Flow falló ' + (tras + 1) + ' veces seguidas con «' + texto.slice(0, 120) + '». Sigo con el resto.');
    const [k, n] = rechazosCfg();
    const malos = resueltos().filter((x) => x.rechazo).length;
    if ((V.fallo_item || 'sigue') === 'frena') pausarSuave(CF.etiqueta(a.item) + ': Flow lo rechazó («' + texto + '»). Frené lo nuevo (fallo_item = frena): mirá y seguí desde el panel', 'rechazo', true, 'Rechazo (fallo_item = frena)', texto);
    else if (malos >= k) pausarSuave(malos + ' rechazos de Flow en los últimos ' + n + ' envíos (el último: ' + CF.etiqueta(a.item) + ' «' + texto + '»): frené lo nuevo; seguí vos desde el panel', 'rechazo', true, malos + ' rechazos de ' + n, texto);
    else if (!tras) avisar('rechazo', 'Cola Flow: Flow rechazó ' + CF.etiqueta(a.item), '«' + texto + '» — sigo con el resto (no lo reenvío)');
  }
  // (0.7.2 T2, BRIEF §2.2) TODAS las tarjetas de un envío nuestro = fallo PASAJERO de Flow («Oops, something went wrong!», «Sorry, this
  // video failed to generate»…): el ítem vuelve a la cola con prog.reintento = {k, n, ms, motivo} (en el storage: sobrevive a recargas) y
  // plan() no lo toma antes de ms; sale como un envío NORMAL, por la caja del prompt (nunca el ↻ de la tarjeta). Cada espera
  // (pasajero_esperas_s[k-1]) se cuenta desde que se VIO la falla. No suma en 3 de 5 (su seq sale de la ventana) y no traba a los
  // demás. Tras el n.º reintento (10), rechazo: rechazar(…, n). eran = sus tarjetas de error (NUESTRAS: nunca «error nuevo» ni candidatas)
  async function reintentoPasajero(a, texto, noCobro, eran) {
    const esp = (Array.isArray(V.pasajero_esperas_s) && V.pasajero_esperas_s.length ? V.pasajero_esperas_s : [30, 30, 30, 60, 60, 180, 180, 180, 180, 180]).map(Number);
    const n = esp.length;
    const p = await prog(a.item.id);
    const k = ((p.reintento && p.reintento.k) || 0) + 1;
    if (k > n) { await rechazar(a, texto, 'pasajero', n); return; }
    cerrarEnError(a, texto);   // sus tarjetas de error quedan en `rechazadas` y suelta la prueba de límite si era ella
    for (const R of eran || []) if (R && R.isConnected && !rechazadas.includes(R)) rechazadas.push(R);
    a.g.fallo = 'pasajero';
    ventana = ventana.filter((x) => x.seq !== a.g.seq);   // no cuenta para «3 rechazos de 5»
    await setRun({ ventana });
    const ms = Date.now() + (esp[k - 1] || 0) * 1000;
    await setProg(a.item.id, { [a.campo]: null, fase: a.campo === 'g_vid' && p.elegida ? 'elegida' : null, estado: 'pendiente', error: null,
      reintento: { k, n, ms, motivo: texto.slice(0, 200), t: hora(), tipo: a.g.tipo } });
    await log('↻ ' + a.item.id + ': Flow dijo «' + texto.slice(0, 160) + '» (fallo pasajero' + (noCobro ? ', no se cobró' : '') + ') → lo reenvío a las '
      + CF.hora(new Date(ms)).slice(11, 19) + ' (reintento ' + k + ' de ' + n + ')');
  }
  // (0.7.2 T1, BRIEF §2.1 clase 7 y §2.14) TODAS las tarjetas de un envío nuestro en error con un texto que ninguna lista conoce: el
  // clip queda en error (lo resuelve Leandro desde el panel, como un rechazo), NO cuenta en la ventana de rechazos y la cola pausa con
  // el texto EXACTO de Flow y la pista de qué lista del json lo reconocería (regla 05-11 a: se arregla por datos, sin tocar código)
  async function errorDesconocido(a, texto) {
    cerrarEnError(a, texto);
    await setProg(a.item.id, { [a.campo]: a.g, estado: 'error', rechazo: true, error: 'Flow mostró un error que no conozco: «' + texto + '»', fase: a.g.tipo === 'imagen' ? 'img_rechazada' : 'vid_rechazado' });
    ventana = ventana.filter((x) => x.seq !== a.g.seq);
    await setRun({ ventana });
    await log('✗ ' + a.item.id + ': Flow mostró un error que no conozco: «' + texto + '» (no lo reenvío; no cuenta como rechazo) · ' + PISTA_CLAVE);
    await log(CF.finTexto(a.item.id, await prog(a.item.id)));
    pausarSuave(CF.etiqueta(a.item) + ': Flow mostró un error que no conozco: «' + texto.slice(0, 160) + '». No mando nada nuevo; mirá Flow y tocá Seguir (el clip queda en error: lo reintentás o salteás vos desde el panel)', 'rara', undefined, null, texto);
  }
  function textoSuelto(root) {   // el texto de una tarjeta sin sus botones ni íconos
    const out = [];
    const iconos = V.icono_css || 'button,[role=button],[aria-hidden=true],i,mat-icon,[class*=icon],[class*=symbol]';   // (0.7.2 T1, §2.14)
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      const el = n.parentElement;
      if (!el || el.closest(iconos)) continue;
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
  const CANDIDATAS = new Map();   // (13-11) id → las tarjetas candidatas que esperan elección (las insignias «c1B12·n»)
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
        CANDIDATAS.set(a.item.id, ts.map((t) => t.el));   // (13-11) para `puente_flow.py ver <id>`
        continue;
      }
      ELECCION.delete(a.item.id);
      const quien = como === 'panel' ? ELECCION_DE.get(a.item.id) : null;   // (27-10 v2j) «Leandro, por chat» (puente elegir --de-leandro)
      ELECCION_DE.delete(a.item.id);
      if (como === 'panel' && !esFavorito(elegida)) {   // deja el ❤ en Flow: así la lista de recursos la distingue
        const b = botonFav(elegida, 'no');
        if (b) { pulsar(b); await raw(1200); }
        else await blando(conVista('elegir ' + a.item.id, () => favoritoPorMenu(elegida)), false);   // (0.7.0) sin ❤ en la tarjeta: «Más opciones» › «Agregar a Favoritos»
      }
      // (0.6.1 F3, R1) `--de-leandro` lo DECLARA Claude y nadie lo verifica: la procedencia queda en prog.elegida.como (y de ahí en la
      // foto, el manifiesto y el resumen), distinta de 'panel' (el número que tocó Leandro en el panel)
      const ref = { key: elegida.key, srcH: elegida.srcH || '', titulo: tituloTarjeta(elegida.tile), como: quien ? 'chat (lo declaró Claude: --de-leandro)' : como };
      a.p.elegida = ref;
      await setProg(a.item.id, { elegida: ref, fase: 'elegida', estado: 'en curso', t_elegida: hora() });
      await log('Elegida (' + (quien || como) + ') · ' + a.item.id + (quien ? ' · ' + n + ' · declarada por Claude (--de-leandro), sin verificar' : ''));
      if (a.item.ren && ref.titulo !== a.item.ren) await renombrarElegida(a.item, elegida, ref);   // (0.7.2.18) la cola del doc: su nombre en Flow
    }
    pintarInsignias(marcas);
    const quedan = esperan.filter((a) => !a.p.elegida);
    const ops = quedan.map((a) => ({ id: a.item.id, etiqueta: CF.etiqueta(a.item), n: (a.g.ordenKeys || []).length }));
    const firma = ops.map((o) => o.id + o.etiqueta + o.n).join(',');   // (13-11) con la etiqueta: si cambia («broll» → «c1B12») se reescribe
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
  // (0.7.2.46, Leandro 29-11: «la bajada tiene que correr EN PARALELO»; ejemplo más cercano = flow_rapido.js bajar() + mirarBajando())
  // la 1080p se PIDE y se SUELTA: bajar() clica la calidad, persiste {nombre,id,campo,k0,j,directo,t0,intento} en storage
  // `bajando1080` (sobrevive F5) y sale; vigia1080() (cada vuelta, antes de plan()) la anota cuando el SW la tiene `listo`.
  // UNA a la vez (el SW reparte un nombre por tipo): con B1080 vivo pasoBajada no ofrece otra bajada de VIDEO; envíos, elecciones e
  // imágenes siguen. repedir = vencida → re-pedirla (mismo nombre) · a720 = vencida 2 veces → la 720p (CF.calidadBajada)
  let B1080 = null;
  const PENDIENTE_1080 = Symbol('pendiente-1080');
  const leerB1080 = async () => (B1080 = (await leer('bajando1080')) || null);
  const ponerB1080 = async (v) => { B1080 = v || null; if (v) await S.set({ bajando1080: v }); else await S.remove('bajando1080'); };
  async function despejarPendientes(nombre) {
    const t0 = Date.now();
    for (;;) {
      await gate();
      // (0.7.2.46) el nombre de la 1080p en vuelo NO se olvida (Flow tarda ~1 min en reescalarla: sin dlId todo ese rato)
      const otros = (((await S.get(['nombres'])).nombres) || []).filter((n) => n.name !== nombre && n.dlId == null && !(B1080 && n.name === B1080.nombre));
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
  // ENGANCHE parte B (la descarga): «Más opciones» → «Descargar» (es-419: «Descargar ▸», submenú en cascada) → la calidad.
  // (0.7.0) La calidad: el ORIGINAL de siempre (video «720p», imagen «original|1k|2k») primero; si no está, los sustitutos
  // (ext.descarga_calidad_*_regex_sustitutos: «Tamaño original»); si tampoco, la resolución MÁS ALTA. Todas sin costo (ni
  // «puntos» ni «créditos») y sin GIF (ext.descarga_excluir_regex). Nunca el «Descargar» de flow-batch-info (itemsMenu lo deja afuera)
  // (05-11, prueba REAL lang es, video 360p) el submenú trajo «270p GIF animado · 360p Tamaño original · 720p Resolución mejorada»
  // con la 720p GRIS y un botón «Actualizar»: se pulsaba esa (el «720p» de antes) y no bajaba nada (120 s → error). El original
  // del video es «Tamaño original» (720p = sustituto) y una opción DESHABILITADA (o con «Actualizar») nunca es candidata
  const deshabilitada = (e) => !!e.closest('[aria-disabled="true"],[disabled]');
  // (0.7.2.25, Leandro 22-11: «que se descargue el 1080p y no en 720») VIDEO = la «1080p» del submenú (es «1080p Resolución
  // mejorada», es-419 «1080p Reescalado»; ext.descarga_video_preferida_regex). Flow la REESCALA al pedirla (aviso «Mejorando la
  // resolución del vídeo…», medido 22-11 en Veo 3.1 - Lite [Lower Priority] 8 s: ~42 s y 0 puntos) y recién ahí baja
  // `<Título>_<8 hex>_1080p.mp4`. Si la 1080p COBRA (medido: Omni 1.2 Flash 12 s «1080p Reescalado · 2 créditos»), está gris /
  // con «Actualizar» o no está → PAUSA nombrando lo que vio: nunca la 720p en silencio. ext.descarga_video_sin_preferida =
  // "original" (no es el default) baja el original de siempre CON un ⚠ en el registro. La imagen, como antes.
  const cobra = (e) => /\b(punto|credito)s?\b/.test(norm(txt(e)));
  let prefVista = null;   // {el, t, ms}: la 1080p se pide recién estable (≥ 400 ms con el mismo texto: un costo que llega tarde no se saltea)
  // (0.7.2.26, Leandro 22-11 18:15 «1-si») la 1080p de un video OMNI que cobra EXACTAMENTE ext.descarga_1080_omni_costo_autorizado
  // (2; null/0 = apagado; 0.7.2.28 Leandro 22-11 22:5x «autorizar 3»: también una LISTA [2, 3] — Omni de 13 s cobra 3) se pide igual. Sólo ese caso: otro costo, un Veo que cobre o el 4K siguen en pausa.
  const costoDe1080 = (e) => { const m = norm(txt(e)).match(/(\d+)\s*(punto|credito)s?\b/); return m ? +m[1] : null; };
  function calidadDescarga(d, esImagen, omni, sin1080) {   // (0.7.2.46) sin1080 = la 1080p ya venció 2 veces: la 720p (CF.calidadBajada)
    let sinPref = false;
    let autorizada = '';
    if (!esImagen && X.descarga_video_preferida_regex && !sin1080) {
      const pref = rx(X.descarga_video_preferida_regex);
      const p = itemsMenu().find((e) => e !== d && pref.test(norm(txt(e))));
      if (!p) { prefVista = null; if ((X.descarga_video_sin_preferida || 'pausa') !== 'original') return null; sinPref = true; }   // pausa: → «ninguna» a los 1,5 s
      else {
        const aut = X.descarga_1080_omni_costo_autorizado === undefined ? 2 : X.descarga_1080_omni_costo_autorizado;
        if (cobra(p)) {
          const c = costoDe1080(p);
          if (!(omni && (Array.isArray(aut) ? aut.includes(c) : (aut && c === aut)))) return { pausa: 'la 1080p COBRA («' + txt(p) + '»)' + (omni && aut ? ' y no es lo autorizado (Omni ' + aut + ')' : '') + ': no la pido (el costo lo decide Leandro)' };
          autorizada = '1080p · ' + c + ' créditos (Omni, autorizado 22-11)';
        }
        if (deshabilitada(p) || /actualizar/.test(norm(txt(p)))) return { pausa: 'la 1080p está deshabilitada («' + txt(p) + '»)' };
        if (!prefVista || prefVista.el !== p || prefVista.t !== txt(p)) { prefVista = { el: p, t: txt(p), ms: Date.now() }; return null; }
        if (Date.now() - prefVista.ms < 400) return null;
        prefVista = null;
        notaClave('ext.descarga_video_preferida_regex', 0);
        return { el: p, mejorada: true, autorizada };
      }
    }
    // (0.7.2.42, Leandro 26-11 «BAJAR en 720p, siempre») la elección vive en CF.calidadBajada (comun.js, probada con node): el video
    // nunca en 1080p / 4K / «Resolución mejorada» / «Reescalado» (reescalar tarda ~45-60 s por clip y frenaba el envío siguiente) y el
    // respaldo «la más alta» nunca pasa de 720p. Sin ninguna que sirva → «ninguna» → pausa con lo que se vio (como antes)
    const campo = esImagen ? 'descarga_calidad_imagen_regex' : 'descarga_calidad_video_regex';
    const ops = itemsMenu().filter((e) => e !== d && !deshabilitada(e));
    const i = CF.calidadBajada(ops.map((e) => norm(txt(e))), esImagen, X);
    if (i < 0) return null;
    notaClave('ext.' + campo, txt(ops[i]));
    return { el: ops[i], sinPref };
  }
  // lo que mostró el submenú (los ítems fuera del menú de «Descargar»; si el submenú REEMPLAZÓ al menú, todos)
  const submenuDe = (d) => { const m = d.isConnected ? d.closest('[role=menu]') : null; return itemsMenu().filter((e) => e !== d && !(m && m.contains(e))); };
  // (0.7.2.34, Leandro 23-11: p02-b2 «listo 23:40 · bajado 00:06») la pausa «sin calidad» traba SÓLO a su ítem: «id:campo» →
  // `levantadas` del momento; plan() lo saltea hasta el próximo Seguir y los DEMÁS terminados se bajan al instante. Antes una
  // guarda GLOBAL acá (`pausa.motivo === pausaBajada` → Aplazar) + el `find` de plan() dejaban toda bajada detrás de la decisión
  const BAJA_ESPERA = new Map();
  const bajaEspera = (a) => BAJA_ESPERA.get(a.item.id + ':' + a.campo) === levantadas;
  // (0.7.2.47, IMPREVISTOS 22-11 «el submenú de la tarjeta ANTERIOR seguía abierto» → leyó «1080p · 2 créditos» en una que no cobra;
  // con la 1080p en paralelo se abren menús más seguido) ANTES de abrir el menú de una tarjeta no queda NINGÚN menú abierto: Escape,
  // el fondo y verificación; si sigue abierto, no se abre (calidadDescarga / submenuDe leen TODO menuitem visible = sólo el de ESA)
  const menuAbierto = () => qsa('[role=menu]').some(vis) || itemsMenu().length > 0;
  async function sinMenuAbierto(nombre) {
    if (!menuAbierto()) return;
    escape();
    await raw(200);
    if (menuAbierto()) await cerrarFondo();
    if (await blando(esperar(() => !menuAbierto(), 1.5, 'que se cierre el menú que quedó abierto', 100), false)) return;
    throw new Error('Quedó abierto un menú de otra tarjeta y no se cerró: no abro el de ' + corto(nombre) + ' (leería su calidad / costo)');
  }
  // (0.7.2.46) par = {id, k0, j, campo, directo, intento} (sólo bajarVideos): con él la 1080p se pide y se SUELTA (→ PENDIENTE_1080)
  async function bajar(o, nombre, esImagen, anotar, omni, par, sin1080) {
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
      await sinMenuAbierto(nombre);   // (0.7.2.47) ningún menú de otra tarjeta abierto
      const mb = await botonMenu(o);
      if (!mb) throw new Error('La tarjeta no tiene «Más opciones»');
      pulsar(mb);
      const d = await esperar(() => itemMenu(conSust(X, 'descargar_regex', '^(\\S+ )?descargar\\b'), 'ext.descargar_regex'), T.timeout_selector_s || 15, '«Descargar»');
      pulsar(d);
      prefVista = null;
      // (0.7.0) el submenú apareció y NINGUNA calidad sirve (1,5 s seguidos) → pausa con lo que se vio; nunca otra cosa
      let visto = 0;
      let vi = [];
      const q = await esperar(async () => {
        if (await estado()) return 'directa';
        const c = calidadDescarga(d, esImagen, omni, sin1080);
        if (c) return c;
        vi = submenuDe(d);
        if (!vi.length) { visto = 0; return null; }
        if (!visto) visto = Date.now();
        return Date.now() - visto > 1500 ? 'ninguna' : null;
      }, T.timeout_selector_s || 15, 'la calidad de descarga');
      if (q === 'ninguna' || (q && q.pausa)) {
        const vio = (q && q.pausa ? submenuDe(d) : vi).map((e) => '«' + txt(e) + '»').join(' · ');
        const motivo = (q && q.pausa ? 'No bajo ' + corto(nombre) + ': ' + q.pausa + ' (vi: ' + vio + ')'
          : 'No hay una calidad de descarga que sirva' + (!esImagen && X.descarga_video_preferida_regex ? ' (1080p sin costo)' : '') + ' para ' + corto(nombre) + ' (vi: ' + vio + ')')
          + ': no bajo otra cosa. Mirá Flow y tocá Seguir';
        await log('⏸ DESCARGA: ' + motivo);
        pausarSuave(motivo, 'descarga');
        throw new Aplazar('descarga');
      }
      const mejorada = !!(q && q.mejorada);
      if (mejorada && !par) throw new Error('La 1080p de ' + corto(nombre) + ' se pidió sin su ítem (bajada en paralelo): no la pido');   // (0.7.2.46) antes del clic
      if (q && q.sinPref) await log('⚠ DESCARGA: ' + corto(nombre) + ' sin 1080p: bajo «' + txt(q.el) + '» (ext.descarga_video_sin_preferida = original)');
      if (q !== 'directa') pulsar(q.el);
      pedida = true;
      const t0 = Date.now();
      if (mejorada) {
        // (0.7.2.46) pedida y SUELTA (antes: esperar() hasta 270 s acá, ~1 min por clip sin enviar ni elegir nada): el nombre queda en
        // el SW (guardar) y vigia1080 la anota cuando llegue (o la re-pide / baja la 720p al vencer: CF.bajada1080). Sólo videos (par)
        await ponerB1080({ nombre, id: par.id, campo: par.campo, k0: par.k0, j: par.j, directo: par.directo || null, t0, intento: par.intento || 1, autorizada: q.autorizada || '' });
        guardar = true;
        await log('⏳ ' + (q.autorizada || '1080p') + ': Flow mejora la resolución de ' + corto(nombre) + (par.intento > 1 ? ' (2.º pedido)' : '') + ' — sigo con lo demás y lo anoto cuando llegue');
        return PENDIENTE_1080;
      }
      const fin = await esperar(async () => { const b = await estado(); return b && b.estado === 'listo' ? b : null; },
        X.timeout_descarga_s || 120, 'la descarga (¿Chrome pregunta dónde guardar?)', 500);
      if (!fin.ok) throw new Error('La descarga de ' + corto(nombre) + ' falló: ' + fin.error);
      if (anotar) await anotar(fin.archivo);   // anotado ANTES de olvidar el nombre (una recarga en el medio no la duplica)
      pedida = false;
      await log('Bajado ' + corto(fin.archivo) + (sin1080 ? ' (720p: la 1080p no llegó 2 veces)' : ''));
      await avisarFuera(fin);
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
      await cerrarFondo().catch(() => {});   // (0.7.0) el menú (y el submenú «Descargar ▸») que el Escape sintético no cerró
      if (!guardar) await bg({ type: 'olvidar', name: nombre });
    }
  }
  // 26-10 v2c: una RECARGA (o la pestaña muerta) en plena bajada dejaba el archivo en disco sin anotar y la instancia
  // nueva bajaba la MISMA tarjeta otra vez como __v<k+1> (duplicado). Antes de pulsar se anota qué nombre lleva cada
  // tarjeta (prog.bajando) y el archivo se anota (anotar) ANTES de olvidar el nombre en el SW; al volver, si el SW la
  // tiene bajada (o bajando), se adopta ese archivo.
  async function bajarUna(item, k0, o, ext, esImagen, anotar, nombreFijo, par) {   // (0.7.1 parte B) nombreFijo = el destino (×1) · (0.7.2.46) par: ver bajar()
    // (0.7.2.46) la 1080p de ESTA tarjeta venció (vigia1080): se re-pide con el MISMO nombre (nunca dos archivos) o se baja la 720p
    const re = par && B1080 && (B1080.repedir || B1080.a720) && B1080.id === item.id && B1080.k0 === k0 ? B1080 : null;
    const pend = !re && k0 !== 'x' && ((await prog(item.id)).bajando || {})[k0];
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
        await avisarFuera(b);
        return b.archivo;
      }
    }
    const nombre = re ? re.nombre : (nombreFijo || `${CF.rutaLimpia(item.ruta)}__v${await siguienteK(item)}${ext}`);   // (0.7.2.38) sin «./» (CHIARA)
    if (k0 !== 'x' && !re) await setProg(item.id, { bajando: { ...((await prog(item.id)).bajando || {}), [k0]: nombre } });
    if (!re) return bajar(o, nombre, esImagen, anotar, esOmni(item), par ? { ...par, id: item.id, k0 } : null);
    try {
      const r = await bajar(o, nombre, esImagen, anotar, esOmni(item), { ...par, id: item.id, k0, intento: re.intento + 1 }, !!re.a720);
      if (r !== PENDIENTE_1080) await ponerB1080(null);   // la 720p llegó: libre
      return r;
    } catch (e) {
      if (B1080 === re) await ponerB1080(null);   // no se pudo re-pedir: no traba las demás bajadas (el ítem queda con su error / pausa)
      throw e;
    }
  }
  // (0.7.2.38, CHIARA 23-11) la bajada que Chrome dejó en otra carpeta (background: CF.bajadaFuera) se AVISA, no se calla
  async function avisarFuera(b) {
    if (b && b.fuera) await log('⚠ BAJADA FUERA DEL DESTINO: pedí «' + b.pedida + '» y Chrome la dejó en «' + b.archivo + '» (relativo a Descargas). Movela a mano o corré el ordenador de bajadas');
  }
  async function siguienteK(item) {
    const p = await prog(item.id);
    const r = await bg({ type: 'mayorK', id: CF.rutaLimpia(item.ruta) });
    const ya = Object.values(p.bajados || {}).map((a) => /__v(\d+)/.exec(a)).filter(Boolean).map((m) => +m[1]);
    return Math.max(p.k0 || 0, (r.ok && r.k) || 0, ...ya) + 1;
  }

  // ------------------------------------------------------------------ manifiestos
  const horasDe = (p) => ({
    inicio: p.t_inicio || null, envio_imagen: p.t_img_enviada || null, imagenes_listas: p.t_img_listas || null,
    elegida: p.t_elegida || null, envio_video: p.t_vid_enviada || null, videos_listos: p.t_vid_listos || null,
    bajadas: p.t_bajadas || [], bajado: p.t_bajado || null, fin: p.t_fin || null,
  });
  // (0.7.1 parte B) el video, con el modelo con el que SALIÓ (el más barato de su cuenta) · cuentas = dónde se generó cada cosa
  // (0.7.2 T4) la imagen: el modelo con el que salió de verdad (g_img.modelo), si se cambió por el límite diario de un Nano Banana
  const modelosDe = (it, p) => ({ imagen: (p && p.g_img && p.g_img.modelo) || it.modelo_imagen || CFG.modeloImagen || X.modelo_imagen, video: (p && p.modelo_video) || modeloVideo(), res_video: (p && p.res_video) || null });
  const cuentasDe = (p) => ({ imagen: p.cuenta_imagen || null, video: p.cuenta_video || null, proyecto_imagen: p.proyecto_imagen || null, proyecto_video: p.proyecto_video || null });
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
      modelos: modelosDe(item, p), a_la_vez: CFG.aLaVez, atribucion: { imagen: (p.g_img || {}).atrib || null, video: (p.g_vid || {}).atrib || null },
      cuentas: cuentasDe(p),
      // (0.7.1 parte B) ×1: el único video bajó DIRECTO a `destino` (sin _variantes/ ni elegir.py): registrar_bajadas lo da por elegido
      directo_a_destino: d.directo && (d.directos || []).length <= 1 ? item.destino : null,
      // (0.7.2.18) ×N directo (el a-roll ×2 de la cola del doc): sus N nombres finales. registrar_bajadas todavía no lo lee (quedan «bajados»)
      directos_a_destino: d.directos && d.directos.length > 1 ? d.directos.map((x) => 'Downloads/' + x) : null,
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
          modo: CF.modoVideo(it), producto: it.producto || null, imagen: it.imagen || null,
          imagen_elegida: p.elegida ? { titulo: p.elegida.titulo || null, como: p.elegida.como } : null,
          variantes: vs, favorito_leandro: p.favorito || null, en_flow: p.en_flow || null /* (0.6.1 v2q) */, horas: horasDe(p),
          puntos: { imagen: p.puntos_imagen ?? null, video: p.puntos_video ?? null },
          atribucion: { imagen: (p.g_img || {}).atrib || null, video: (p.g_vid || {}).atrib || null },
          modelos: modelosDe(it, p), cuentas: cuentasDe(p),
        };
      });
      const data = { corrida: COLA.corrida, carpeta: base, extension: VERSION, modelos: { imagen: CFG.modeloImagen || X.modelo_imagen, video: modeloVideo() }, a_la_vez: CFG.aLaVez, escrito: hora(), resumen, archivos, items };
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
    let otraVez = false;
    for (let i = 0; ; i++) {
      const esp = await preparar(otraVez);
      try { return await enviar(item, tipo, fase, esp); }
      catch (e) {
        if (e instanceof Reevaluar) {   // (0.7.1 parte B) el costo de la página ≠ el de la opción elegida
          CAJA = null;   // (13-11) memoria de la caja: el costo no era el anotado → revisión entera
          if (otraVez) throw frenoCosto(e.leido, item.id, e.esperado);
          otraVez = true;
          i--;
          for (const k of [...ELEGIDO.keys()]) if (k.startsWith(CUENTA + '|')) ELEGIDO.delete(k);
          for (const k of [...COSTOS.keys()]) if (k.startsWith(CUENTA + '|')) COSTOS.delete(k);
          await log('· ' + item.id + ': el costo de la página es ' + e.leido + ' y elegí ' + e.esperado + ': vuelvo a elegir (una vez)');
          continue;
        }
        if (!(e instanceof Repreparar)) throw e;
        CAJA = null;   // (13-11) memoria de la caja: algo cambió antes del clic → se prepara de nuevo revisando todo
        if (i >= 1 && tipo === 'video' && /el modelo/.test(e.message)) await pausaModelo('el compositor no lo confirma justo antes de enviar');   // (0.6.0 v2l)
        if (i >= 1) throw new Error('La petición cambió dos veces antes de enviar (' + e.message + '): no envié');
        await log('· ' + item.id + ': antes de enviar cambió ' + e.message + ': lo preparo de nuevo');
      }
    }
  }
  // (0.7.2.45, Leandro 29-11) imagen estándar = Nano Banana 2.1 con «Nivel de pensamiento» = «Medio» (ext.calidad_imagen; el ítem
  // puede traer calidad_imagen). MEDIDO en vivo 29-11: con Nano Banana 2.1 aparecen 3 [role=radio] «Bajo» · «Medio» · «Alto»
  // (default Alto; aria-checked el elegido; 0 créditos); Pro y 2 Lite no lo muestran → sólo con 2.1. Se marca con ajuste() (texto
  // exacto, en sel.ajustes.textos) y se verifica aria-checked; si no quedó, ⚠ una vez y la imagen sale igual (nunca pausa por esto)
  let AVISO_CALIDAD = false;
  async function calidadImagen(item, nombre) {
    const c = (item && item.calidad_imagen) || X.calidad_imagen;
    if (!c || !/nano banana 2\.1/.test(norm(nombre || ''))) return;
    try { await ajuste(c); } catch (e) { /* abajo lo dice */ }
    const r = radio(c);
    const ok = !!r && r.getAttribute('aria-checked') === 'true';
    await cerrarAjustes();
    if (!ok && !AVISO_CALIDAD) { AVISO_CALIDAD = true; await log('⚠ no pude marcar «' + c + '» (Nivel de pensamiento de ' + nombre + '): la imagen sale con lo que tenga Flow'); }
  }
  async function enviarImagen(item) {
    if (!item.prompt_imagen) throw new Salteo('sin prompt de imagen');
    enEnvio = true;
    enEnvioTipo = 'imagen';
    enCompositor = null;   // (ronda 2, §12.3) la imagen cuesta 0 (o frena): ningún costo ≠ 0 se acepta por ella
    // (0.7.2 T4, BRIEF §2.6) el elegido, o el siguiente Nano Banana sin su límite diario en esta cuenta (ninguno → modelosAgotados)
    // (revisión T4 #8) ANTES del «en curso»: con la pausa de los modelos el ítem no queda horas «en curso» sin ningún envío
    const pref = item.modelo_imagen || CFG.modeloImagen || X.modelo_imagen;
    const nombre = modeloImagenPara(item, CUENTA);
    if (!nombre) { await modelosAgotados(); throw new Aplazar('modelos'); }
    const antes = await prog(item.id);
    await setProg(item.id, { estado: 'en curso', error: null, t_inicio: antes.t_inicio || hora() });
    if (norm(nombre) !== norm(pref)) await log('🍌 ' + item.id + ': sale con ' + nombre + ' (' + modelosLimitados(CUENTA).map((m) => m + (noOfreceEn(CUENTA, m) ? ' (Flow no lo ofrece)' : '')).join(' · ') + ' con su límite diario en ' + CF.usuario(CUENTA) + ')');
    const ajustes = [X.relacion || '9:16', 'x' + N];
    await alcanza(0, item, 'imagen');   // (0.7.1 parte B) sin saldo leído no sale nada en esta cuenta
    const g = await conRepreparar(item, async () => {
      try { await prepararModo('Imagen', ajustes, nombre); }
      catch (e) { if (e && e.noOfrece && norm(e.noOfrece) === norm(nombre)) await modeloNoOfrecido(item, nombre, e.cuales, antes); throw e; }
      await calidadImagen(item, nombre);   // (0.7.2.45) «Medio» de Nano Banana 2.1 (Nivel de pensamiento)
      // (0.7.2.39, Leandro 26-11) la madre + los adjuntos (o el producto) como MENCIÓN «@nombre» en la caja, nunca con el «+»
      // (escribirPromptConMenciones; el camino viejo sólo de RESPALDO 🔴)
      const refs = [];
      if (item.derivada_de) refs.push({ nombre: '', ref: await refDe(item.derivada_de), que: 'la imagen madre', idRef: item.derivada_de, op: undefined });
      if (Array.isArray(item.adjuntos)) refs.push(...(await refsAdjuntos(item)));   // (0.7.2.18) la cola del doc: sus adjuntos y nada más
      else if (producto(item, item.prompt_imagen)) refs.push({ nombre: X.producto_nombre, ref: { titulo: X.producto_nombre }, que: 'el producto', idRef: null, op: undefined });
      const quedo = await escribirPromptConMenciones(item.prompt_imagen, refs, 'Imagen');
      return esperado(['Imagen', ...ajustes], nombre, quedo, false);
    }, 'imagen', 'img_enviada');
    await log('Imagen enviada · ' + item.id + ' (' + g.atrib + ')');
    await logGenerando(item, g);
  }
  // (revisión T4 #6) un Nano Banana que el menú de ESTA cuenta no ofrece (la gratis del 03-11 tampoco tenía todo): antes, el ítem a
  // error (y cada imagen de esa cuenta, igual, con otro libre). Ahora queda salteado ACÁ modelo_no_ofrece_s (6 h: no es el día del
  // límite; si Flow lo vuelve a ofrecer, vuelve solo) con la nota «no lo ofrece», el ítem vuelve como estaba (no salió nada) y la
  // vuelta siguiente sale con el siguiente. Sin ninguno libre: la pausa (o la rotación) de los modelos, como con el aviso 5
  // (0.7.2.38, 23-11 CHIARA ch-IMG-CHIARA) el `modelo_imagen` que pide EL ÍTEM (la cola) y Flow no ofrece → PAUSA nombrándolo y lo que
  // sí hay: nunca otro modelo en silencio (el salteo de 6 h y el siguiente quedan para el modelo del panel / selectores)
  async function modeloNoOfrecido(item, nombre, cuales, antes) {
    if (item.modelo_imagen && norm(item.modelo_imagen) === norm(nombre)) {
      await setProg(item.id, { estado: (antes && antes.estado) || 'pendiente', error: (antes && antes.error) || null, t_inicio: (antes && antes.t_inicio) || null });
      const motivo = item.id + ' pide «' + nombre + '» (modelo_imagen de la cola) y Flow no lo ofrece en ' + CF.usuario(CUENTA) + ' (' + (cuales || '?')
        + '): no la mando con otro modelo. Corregí el nombre en la cola (o el ítem) y tocá Seguir';
      await log('⏸ MODELO: ' + motivo);
      pausarSuave(motivo, 'modelo');
      throw new Aplazar('modelo');
    }
    const s = Number(V.modelo_no_ofrece_s) || 21600;
    await limitarModelo(CUENTA, nombre, Date.now() + s * 1000);
    await setCuenta(CUENTA, { modelos_nota: { ...((CTAS[CUENTA] || {}).modelos_nota || {}), [nombre]: 'no lo ofrece · ' + hora() } });
    await setProg(item.id, { estado: (antes && antes.estado) || 'pendiente', error: (antes && antes.error) || null, t_inicio: (antes && antes.t_inicio) || null });
    const sig = modeloImagenPara(item, CUENTA);
    await log('🍌 ' + nombre + ': Flow no lo ofrece en ' + CF.usuario(CUENTA) + ' (' + (cuales || '?') + '): lo salteo acá unas ' + Math.max(1, Math.round(s / 3600)) + ' h'
      + (sig ? ' y sigo con ' + sig : ' y no queda otro Nano Banana'));
    if (!sig) { await modelosAgotados(); throw new Aplazar('modelos'); }
    throw new Aplazar('modelo-no');
  }
  // (revisión T4 #6) el modelo está salteado en e porque Flow no lo ofrece ahí (no por el aviso 5)
  const noOfreceEn = (e, m) => limitadoEn(e, m) && /^no lo ofrece/.test(String((((CTAS[e] || {}).modelos_nota) || {})[m] || ''));
  // (27-10 v2i) «▶ GENERANDO · <id> · imagen ×3 · desde HH:MM»: sus tarjetas aparecieron en Flow (el envío salió de verdad)
  function logGenerando(item, g, como) {
    const n = g.pedidas || g.n;
    const vistas = g.nAnclas || g.n;
    return log('▶ GENERANDO · ' + item.id + ' · ' + g.tipo + ' ×' + n + ' · desde ' + CF.hhmm(g.clic) + ' ('
      + (como || (vistas < n ? 'aparecieron ' + vistas + ' de ' + n + ' tarjetas' : 'aparecieron sus ' + vistas + ' tarjetas')) + ')');
  }
  // (0.7.2.18, cola del doc: PROCEDIMIENTO-FLOW-CHROME «adjuntos») los ADJUNTOS por su nombre, en su orden. El de otra imagen de esta
  // cola (su `ren`) = su elegida, por su tarjeta; el resto se busca en el proyecto como cualquier recurso (ponerImagen: grilla →
  // lista → búsqueda por nombre EXACTO, opcionDe). No está → PAUSA con la mano nombrándolo. NUNCA se sube nada (ni el producto)
  // (0.7.2.32, en vivo 23-11 p02-img-madre-dormitorio) el adjunto que es la imagen de un ítem de `depende_de` va SIEMPRE por su
  // elegida (clave + huella, refDe), aunque el nombre no calce letra por letra (mayúsculas, «.jpg» que Flow le agrega): el nombre en
  // Flow puede no ser el `ren` (renombre fallido → título automático) y por nombre no se encuentra. Primero los de depende_de
  // (patrón: refVideo, iniciar ↔ depende_de). No se adivina por posición: un adjunto que no es ningún `ren` es un recurso del proyecto
  const sinExt = (s) => norm(String(s || '').replace(/\.(png|jpe?g|webp)$/i, ''));
  function itemDeAdjunto(item, nom) {
    const otros = ITEMS.filter((o) => o.id !== item.id && o.ren);
    const dep = (item.depende_de || []).map((id) => otros.find((o) => o.id === id)).filter(Boolean);
    return otros.find((o) => o.ren === nom) || dep.find((o) => sinExt(o.ren) === sinExt(nom)) || otros.find((o) => sinExt(o.ren) === sinExt(nom)) || null;
  }
  // (0.7.2.38, en vivo 23-11 CHIARA ch-B1..B10) sin «la imagen de la pieza» (CF.adjuntosSinLaPieza): la madre de depende_de[0] que
  // la cola trae también en `ingredientes` ya está en la petición y la lista de Flow no la vuelve a ofrecer → antes, la mano «No encuentro»
  // (0.7.2.39) ya no los PONE: devuelve sus referencias {nombre, ref, que, idRef, op} para escribirPromptConMenciones (la mención «@»);
  // op (sinSubir + la mano) queda para el RESPALDO (ponerImagen, el camino viejo) si la mención falla
  async function refsAdjuntos(item) {
    const lista = CF.adjuntosSinLaPieza(item, ITEMS);
    const fuera = item.adjuntos.filter((n) => !lista.includes(n));
    if (fuera.length) await log('· ' + item.id + ': ' + fuera.map((n) => '«' + n + '»').join(', ') + ' ya va como la imagen de la pieza: no lo pongo otra vez');
    const out = [];
    for (const nom of lista) {
      const de = itemDeAdjunto(item, nom);
      const ref = de ? await refDe(de.id) : { titulo: String(nom), exacto: true };   // (captura 13-11) el nombre entero, con la extensión
      out.push({ nombre: String(nom), ref, que: 'el adjunto «' + nom + '»', idRef: null, op: {
        sinSubir: true,
        // (0.7.2.38) si la tarjeta apareció y su menú no la puso, la mano dice ESO (no «no encuentro»: en CHIARA la madre estaba)
        mano: (vista) => (vista
          ? 'Encontré «' + nom + '» en Flow pero su menú no la puso en la petición (¿ya está puesta? Flow no repite una imagen en la misma petición): revisá la petición, agregala vos si falta y tocá Seguir'
          : 'No encuentro «' + nom + '» en el proyecto «' + MARCA() + '» (lo busqué por su nombre; no subo nada): agregalo vos a la petición y tocá Seguir'),
      } });
    }
    return out;
  }
  // ------------------------------------------------------------------ (0.7.2.39) las imágenes por MENCIÓN «@nombre»
  // Leandro 26-11 ~21:0x: «no debes de apretar en el signo + de la caja del prompt. debes poner @[nombre de la imagen de referencia
  // que está subida o generada] … reemplazas como lo hacías antes». MEDIDO en Flow real (26-11, Claude in Chrome, sin generar):
  //  · «@» tipeado en la caja (execCommand insertText) abre el selector «Buscar activos» (flow-add-menu-popover-content) con el FOCO
  //    en su búsqueda (input.search-input, aria-label «Buscar activos»), que filtra por nombre (pedazo)
  //  · un clic en la opción (button[role=option], real o sintético) cierra el selector, reemplaza el «@» por
  //    span.mention-chip[data-mention-id][data-reference-type=media] con el NOMBRE + un espacio, vuelve el foco a la caja y agrega el
  //    ingrediente (flow-image-ingredient-chip): huellasChips / esperado siguen igual
  //  · la misma imagen mencionada 2 veces = el mismo data-mention-id, el ingrediente NO se duplica
  //  · Escape en la búsqueda: cierra y Flow BORRA el «@» · vaciar el texto (selectAll + delete) NO saca el ingrediente
  // Selectores en selectores-v2 `mencion` (con sus defaults acá). Sin selector / sin opción EXACTA → la mención falla y la imagen va
  // por el camino viejo (ponerImagen: el ⋮ de la tarjeta / la lista del «+») con su renglón 🔴 RESPALDO: nunca en silencio
  const MENC = () => V.mencion || {};
  const buscadorMencion = () => qsa(MENC().buscar_css || "flow-add-menu-popover-content input, input[aria-label='Buscar activos'], input[placeholder*='Buscar activos']").find(vis) || null;
  const chipsMencion = (ed) => (ed ? qsa(MENC().chip_css || 'span.mention-chip', ed) : []);
  const sinExtCrudo = (s) => String(s || '').replace(/\.(png|jpe?g|webp)$/i, '').trim();
  // el nombre con el que la imagen aparece en «Buscar activos»: el de la cola (exacto / su `ren`) o, si sólo hay clave/huella, el
  // título de su tarjeta (sin el genérico «Imagen generada»). '' = no hay con qué mencionarla → el camino viejo (🔴)
  function nombreMencion(ref) {
    if (!ref) return '';
    if (ref.exacto || (ref.titulo && !ref.soloId && !ref.key && !ref.srcH)) return String(ref.titulo || '').trim();
    const t = buscarTarjeta(ref, true);
    const tt = t ? tituloTarjeta(t.tile) : '';
    if (tt && !GENERICO.test(tt)) return tt;
    return ref.soloId ? '' : String(ref.titulo || '').trim();
  }
  // (0.7.2.39, MEDIDO 26-11 en Flow real) tras una mención fallida el cursor de ProseMirror volvía al PRINCIPIO de la caja (el texto
  // siguiente quedaba adelante y la mención siguiente también): antes de CADA inserción (texto o «@») el cursor va al FINAL
  // (MEDIDO) con selectAllChildren + collapseToEnd en la caja VACÍA el cursor quedaba después del <br> final y el «@» no abría nada:
  // va dentro del último párrafo, antes de sus <br> del final
  function alFinal(ed) {
    if (!cajaEnfocada(ed)) ed.focus();
    const s = getSelection();
    if (!s) return;
    const p = ed.lastElementChild || ed;
    let n = p.childNodes.length;
    while (n > 0 && p.childNodes[n - 1].nodeName === 'BR') n--;
    const r = document.createRange();
    r.setStart(p, n);
    r.collapse(true);
    s.removeAllRanges();
    s.addRange(r);
  }
  // (0.7.2.39, MEDIDO 26-11 en Flow real) el «@» abre «Buscar activos» SÓLO con la caja vacía o justo después de un ESPACIO; pegado
  // a una letra, a «(», a «:» o tras un salto de línea queda como texto. → '' o ' ' (el espacio que se tipeó antes del «@»)
  function espacioAntesDelArroba(ed) {
    const p = ed.lastElementChild || ed;
    if (!txt(ed) || /[  ]$/.test(p.textContent || '')) return '';
    tipearEnCaja(' ');
    return ' ';
  }
  // (0.7.2.39, MEDIDO 26-11) la búsqueda de «Buscar activos» filtra ~0,1 s DESPUÉS de escribir y REEMPLAZA los nodos de la lista: la
  // opción tomada antes (de la lista sin filtrar) queda desconectada y el clic no hace nada (= «sin mención»). Se espera la lista
  // FILTRADA: todas las opciones con lo buscado, o la misma lista quieta mencion.quieta_ms (500 ms) — tope opcion_s
  function listaFiltrada(buscado) {
    const b = norm(buscado);
    let firma = null;
    let desde = 0;
    const t0 = Date.now();
    return () => {
      const os = opciones();
      const f = os.map((o) => norm(txt(o))).join('|');
      const ahora = Date.now();
      if (f !== firma) { firma = f; desde = ahora; }
      if (ahora - t0 < 150) return false;
      if (os.length && os.every((o) => norm(txt(o)).includes(b)) && ahora - desde >= 150) return true;
      return ahora - desde >= (Number(MENC().quieta_ms) || 500);
    };
  }
  // → {ok, texto (lo que dice el chip), ch (el ingrediente nuevo, si sumó uno)} | {ok: false, motivo}
  async function mencionar(nombre, ref) {
    const ed = cajaPrompt();
    if (!ed) return { ok: false, motivo: 'no veo la caja del prompt' };
    alFinal(ed);
    if (!cajaEnfocada(ed)) return { ok: false, motivo: 'la caja no tomó el foco' };
    cuentaYa();
    const n0 = chipsMencion(ed).length;
    const c0 = chips().length;
    // (MEDIDO 26-11) tras una mención FALLIDA (Escape con «No se encontró ningún recurso») y con menciones antes, el «@» siguiente no
    // abre nada hasta que la caja pierde el foco: no abrió → se borra el «@», blur, se vuelve a enfocar y 2.º intento
    let inp = null;
    for (let k = 0; k < 2 && !inp; k++) {
      if (k) { const e1 = cajaPrompt(); if (!e1) break; e1.blur(); await raw(300); alFinal(e1); }
      tipearEnCaja('@');
      inp = await blando(esperar(buscadorMencion, Number(MENC().abrir_s) || 4, 'el buscador de la mención («Buscar activos»)'), null);
      if (!inp) { const e2 = cajaPrompt(); if (e2 && /@$/.test(txt(e2))) { alFinal(e2); document.execCommand('delete', false, null); } }
    }
    if (!inp) return { ok: false, motivo: 'el «@» no abrió «Buscar activos» (2 intentos)' };
    await escribirEn(inp, sinExtCrudo(nombre));
    await blando(esperar(listaFiltrada(sinExtCrudo(nombre)), Number(MENC().opcion_s) || 6, 'la lista filtrada por «' + sinExtCrudo(nombre) + '»', 50), null);
    // el nombre EXACTO (opcionDe exacto: la búsqueda es por pedazo, «VIDRIERA» también trae «VIDRIERA2»); la cola puede traerlo con
    // o sin la extensión que Flow le dejó al subirla («CH MADRE CHIARA.jpg»): se prueba tal cual, sin extensión y con las comunes
    const base = sinExtCrudo(nombre);
    const alts = [nombre, base, ...['.jpg', '.png', '.jpeg', '.webp'].map((x) => base + x)].filter((n, k, a) => n && a.indexOf(n) === k);
    const op = await blando(esperar(() => opcionDe({ ...ref, titulo: nombre, exacto: true }) || alts.slice(1).map((n) => opcionDe({ titulo: n, exacto: true })).find(Boolean) || null,
      Number(MENC().opcion_s) || 6, '«' + nombre + '» en «Buscar activos»'), null);
    if (!op) {
      const n = opciones().length;
      escape();   // Flow cierra el selector y borra el «@» (medido)
      await blando(esperar(() => !buscadorMencion(), 3, 'que se cierre «Buscar activos»'), null);
      const e2 = cajaPrompt();
      if (e2 && /@$/.test(txt(e2))) { alFinal(e2); document.execCommand('delete', false, null); }
      return { ok: false, motivo: n ? n + ' opciones y ninguna se llama exactamente «' + nombre + '»' : 'no hay ninguna imagen con ese nombre' };
    }
    const conMencion = () => { const e = cajaPrompt(); return e && chipsMencion(e).length > n0 ? e : null; };
    await clicReal(op, '«' + nombre + '» en «Buscar activos»');
    let e3 = await blando(esperar(conMencion, 4, 'la mención «@' + nombre + '» en la caja'), null);
    if (!e3 && buscadorMencion()) {   // el selector sigue abierto: la opción se redibujó bajo el clic → se busca de nuevo y otro clic
      const op2 = alts.map((n) => opcionDe({ titulo: n, exacto: true })).find(Boolean);
      if (op2) { await clicReal(op2, '«' + nombre + '» en «Buscar activos» (2.º clic)'); e3 = await blando(esperar(conMencion, 4, 'la mención «@' + nombre + '» en la caja'), null); }
    }
    if (!e3) {
      if (buscadorMencion()) { escape(); await raw(400); }
      const e4 = cajaPrompt();
      if (e4 && /@$/.test(txt(e4))) { alFinal(e4); document.execCommand('delete', false, null); }
      return { ok: false, motivo: 'toqué la opción y no apareció la mención en la caja' };
    }
    // la mención nueva = la que no estaba antes; por las dudas, la ÚLTIMA de la caja (el cursor va siempre al final)
    const cs = chipsMencion(e3);
    alFinal(e3);
    await pausaAccion();
    return { ok: true, texto: txt(cs[cs.length - 1]), ch: chips().length > c0 ? chips()[chips().length - 1] : null };
  }
  // El prompt + sus imágenes de referencia, en UNA pasada por la caja: el texto se tipea (o se pega si es largo) y cada imagen entra
  // como «@nombre» donde la cita el prompt («@[nombre]» o «…» con el nombre: CF.mencionesDelPrompt) o, si no la cita, al principio.
  // refs = [{nombre, ref, que, idRef, op}] (la imagen de la pieza, los adjuntos, el producto). La que no se puede mencionar va por el
  // camino VIEJO (ponerImagen: ⋮ de la tarjeta / «+») con su renglón 🔴 RESPALDO. → el texto que quedó en la caja (para esperado())
  async function escribirPromptConMenciones(texto, refs, modo) {
    if (!ARM.ms) armarDesde();
    const ed = await esperar(cajaPrompt, T.timeout_selector_s || 15, 'la caja del prompt');
    cuentaYa();
    ed.focus();
    if (!cajaEnfocada(ed)) throw new Error('La caja del prompt no tomó el foco: no tipeo a ciegas');
    vaciarCaja();
    for (const r of refs) if (!r.nombre) r.nombre = nombreMencion(r.ref);
    const conNombre = refs.filter((r) => r.nombre);
    const otros = ITEMS.map((o) => o.ren).filter(Boolean);
    const plan = CF.mencionesDelPrompt(texto, conNombre.map((r) => r.nombre), { otros });
    if (plan.citasSueltas.length) await log('⚠ el prompt cita ' + plan.citasSueltas.map((n) => '«' + n + '»').join(', ') + ' y no va adjunta: queda como TEXTO (Flow puede pintarla en el video). Que la cola la saque del prompt o la sume a sus ingredientes');
    const largo = String(texto).length > TIPEO.maxCaracteres;
    if (largo) await log('· el prompt tiene ' + String(texto).length + ' caracteres: lo pego entero (no se tipea), con sus menciones');
    const puesto = [];
    const fallidas = refs.filter((r) => !r.nombre);
    for (const s of plan.segs) {
      if (s.t != null) {
        const e = cajaPrompt();
        if (!e) throw new Error('La caja del prompt desapareció mientras escribía');
        alFinal(e);
        if (largo) tipearEnCaja(s.t); else await escribirRealista(e, s.t);
        puesto.push(s.t);
        continue;
      }
      const r = conNombre.find((x) => CF.mismoNombre(x.nombre, s.m)) || { nombre: s.m, ref: { titulo: s.m, exacto: true }, que: 'la mención «' + s.m + '» del prompt', idRef: null, op: { sinSubir: true } };
      const e0 = cajaPrompt();
      if (!e0) throw new Error('La caja del prompt desapareció mientras escribía');
      alFinal(e0);
      puesto.push(espacioAntesDelArroba(e0));   // sin espacio antes, el «@» no abre la mención (medido)
      const m = await mencionar(r.nombre, r.ref);
      if (m.ok) {
        puesto.push(m.texto + ' ');
        if (!r.mencionada) await log('· ' + r.que + ': por la mención «@' + m.texto + '»');
        r.mencionada = true;
        if (m.ch) await aprenderRef(r.idRef, r.ref, m.ch);
        continue;
      }
      await log('🔴 ' + r.que + ': la mención «@' + r.nombre + '» no anduvo (' + m.motivo + ')');
      const e = cajaPrompt();
      if (e) { e.blur(); await raw(300); alFinal(e); }   // (medido) sin el blur, el «@» siguiente no abre
      tipearEnCaja(r.nombre);   // la frase no queda sin su referencia; la imagen va por el respaldo
      puesto.push(r.nombre);
      if (!fallidas.includes(r) && !r.mencionada) fallidas.push(r);
    }
    const b = norm(puesto.join('').replace(/\s+/g, ' ').trim());
    const ed2 = () => cajaPrompt();
    const completo = () => { const e = ed2(); const a = e ? norm(txt(e)) : ''; return a === b || (a.startsWith(b.slice(0, 40)) && a.endsWith(b.slice(-20))); };
    if (!(await blando(esperar(completo, T.timeout_prompt_s || 60, 'el prompt completo con sus menciones')))) throw new Error('El prompt con menciones no quedó bien escrito');
    for (const r of fallidas) {
      if (r.mencionada) continue;
      await log('🔴 RESPALDO: ' + r.que + ' va por el camino VIEJO (⋮ de la tarjeta / el «+» de la caja), no por la mención «@' + (r.nombre || '?') + '»');
      await ponerImagen(r.ref, modo, r.que, r.idRef, r.op);
    }
    await pausaAccion();
    tramo('prompt');
    return txt(cajaPrompt());
  }
  // (0.7.2.18, PROCEDIMIENTO «Generar videos sin sonido») APAGADO antes del 1.er a-roll; PRENDIDO para reintentar un b-roll que volvió
  // con «No se pudo generar el audio» (fallo pasajero: reintentoPasajero lo deja en prog.reintento.motivo). null = no se toca
  // (13-11) la decisión vive en comun.js (CF.sinSonidoQuiero, probada con node): también el reintento del panel (fallo_previo)
  async function sinSonidoQuiero(item) {
    return CF.sinSonidoQuiero(item, await prog(item.id), (V.sin_sonido || {}).audio_error_regex);
  }
  let SIN_SONIDO = null;   // lo último que se dejó puesto en esta corrida (null = no se sabe)
  let SIN_RUEDA = false;   // ya se avisó en esta corrida que la página no tiene el ⚙ «Ajustes» (una vez por corrida)
  // (captura 13-11) ⚙ «Ajustes» de la barra de arriba → el interruptor «Proporcionar vídeos silenciosos» (button role=switch, aria
  // «Interruptor de …»; selectores-v2 sin_sonido; «Generar videos sin sonido» del PROCEDIMIENTO queda de sustituto). Clics REALES; los
  // otros 3 interruptores no se tocan nunca. El estado: aria-checked y, si no está, data-state (SIN VERIFICAR en Flow real cuál de los
  // dos lleva). Si no se puede leer o no cambia → la mano de Leandro (nunca un video con el sonido adivinado)
  const SS = () => V.sin_sonido || {};
  function estadoSwitch(e) {
    const a = e.getAttribute('aria-checked');
    if (a === 'true' || a === 'false') return a === 'true';
    const d = norm(e.getAttribute('data-state') || '');
    return d === 'checked' || d === 'on' ? true : d === 'unchecked' || d === 'off' ? false : null;
  }
  const interruptorSilencio = () => buscarRx('v2.sin_sonido.nombre_regex', conSust(SS(), 'nombre_regex', 'proporcionar videos silenciosos'),
    qsa(SS().switch_css || '[role=switch]').filter((e) => vis(e) && !noTocar(e)), (e) => norm((e.getAttribute('aria-label') || '') + ' ' + txt(e)));
  const ruedaAjustes = () => buscarCss('v2.sin_sonido.abrir_css', conSust(SS(), 'abrir_css', "button[aria-label='Ajustes']"), (e) => vis(e) && !noTocar(e) && !enComposer(e));
  // (14-11, H76 c2-B12 real: «⚠ No veo el ⚙» y el b-roll volvió a fallar sin audio) dos PUERTAS al interruptor, en este orden:
  // 1) el ⚙ de la barra: «Ajustes» (es) o «Configuración» (es-419, MEDIDO con Claude in Chrome el 14-11) · 2) el link «configuración»
  // de la tarjeta del error de audio («Puedes actualizar la configuración para generar vídeos silenciosos», captura 01:09; en Flow
  // real del 14-11 01:34 NO se encontró, SIN MEDIR por qué). (14-11, MEDIDO) Brave angosto no muestra el ⚙ y el ⋮ «Más opciones» de
  // arriba NO trae «Ajustes» (ni angosto ni ancho: Descargar proyecto · Ayuda · Centro de Ayuda · registros · Flow Music · Flow TV ·
  // Información): esa puerta se sacó. Sin puerta → la mano de Leandro (agrandar Brave) y después SE VUELVE A MIRAR (ponerSinSonido)
  const linkTarjeta = () => {
    const ctx = rx(SS().link_contexto_regex || 'silencios|sin sonido|silent');
    const cerca = (e) => [e.parentElement, e.parentElement && e.parentElement.parentElement].some((p) => !!p && ctx.test(norm(p.textContent || '')));
    return buscarRx('v2.sin_sonido.link_regex', conSust(SS(), 'link_regex', '^(la )?(configuracion|ajustes)$'),
      qsa('a, button, [role=link], [role=button]').filter((e) => vis(e) && !noTocar(e) && !enComposer(e) && cerca(e)));
  };
  const verInterruptor = () => blando(esperar(interruptorSilencio, 5, '«Proporcionar vídeos silenciosos»'), null);
  // → '' = el interruptor quedó a la vista · texto = abrí algo y no apareció · null = ninguna puerta
  async function abrirSilencio() {
    const g = ruedaAjustes();
    if (g) {
      await clicReal(g, '⚙ «Ajustes»');
      return (await verInterruptor()) ? '' : 'abrí el ⚙ y no veo el interruptor';
    }
    const l = linkTarjeta();
    if (l) {
      await clicReal(l, 'link «configuración» de la tarjeta del error');
      if (await verInterruptor()) { await log('⚙ por el link «configuración» de la tarjeta del error de audio: no hay ⚙ en la barra'); return ''; }
      return 'toqué el link «configuración» de la tarjeta y no veo el interruptor';
    }
    return null;
  }
  // (14-11 01:36, H76 c2-B12 real) tras la mano de Leandro NO se da por hecho: se VUELVE A MIRAR (trasMano). Él agrandó Brave y tocó
  // Seguir, la extensión anotó «PRENDIDO (a mano)» sin mirarlo, el interruptor seguía APAGADO y el reintento salió CON sonido.
  // Lo último que se dejó queda en storage (sin_sonido_flow) para la corrida siguiente: sin puerta y con PRENDIDO de antes, un a-roll
  // saldría mudo → la mano (antes sólo se sabía dentro de la misma corrida)
  async function dejarSinSonido(quiero, detalle) {
    SIN_SONIDO = quiero;
    await S.set({ sin_sonido_flow: { v: quiero, t: Date.now() } });
    await log('🔇 «Proporcionar vídeos silenciosos» ' + (quiero ? 'PRENDIDO' : 'APAGADO') + ' (' + detalle + ')');
  }
  async function ponerSinSonido(quiero, trasMano = false) {
    if (quiero === null || SIN_SONIDO === quiero) return;
    const que = (v) => (v ? 'PRENDIDO' : 'APAGADO');
    let sw = interruptorSilencio();
    let abri = false;
    let antes = null;
    let por = '';
    if (!sw) {
      const r = await abrirSilencio();
      if (r === null) {
        // ninguna puerta (Brave angosto sin tarjeta de error, otra Flow, las maquetas viejas). No se adivina el estado:
        // · tras la mano y sigue sin puerta: lo dejó él a mano (no hay cómo mirarlo)
        // · PRENDIDO pedido (un b-roll que volvió sin audio): el reintento saldría igual y fallaría otra vez (H76 c2-B12) → la mano
        // · APAGADO pedido y lo último que se dejó (esta corrida o la anterior) es PRENDIDO: el a-roll saldría mudo → la mano
        // · si no: se avisa UNA vez por corrida y se sigue como antes de 0.7.2.18 (en Flow real venía APAGADO)
        if (trasMano) return dejarSinSonido(quiero, 'a mano: Leandro tocó Seguir y sigo sin ver el ⚙');
        const ultimo = SIN_SONIDO !== null ? SIN_SONIDO : ((await S.get('sin_sonido_flow')).sin_sonido_flow || {}).v;
        if (quiero === true || ultimo === true) por = 'no veo el ⚙: ¿Brave angosto?';
        else {
          if (!SIN_RUEDA) await log('⚠ No veo el ⚙ «Ajustes» de Flow (ni el link de una tarjeta): no puedo dejar «Proporcionar vídeos silenciosos» ' + que(quiero) + '; sigo sin tocarlo (lo último que dejé: ' + (ultimo === false ? 'APAGADO' : 'no sé') + ')');
          SIN_RUEDA = true;
          return;
        }
      } else {
        abri = true;
        sw = r ? null : interruptorSilencio();
        if (!sw) por = r || 'no veo el interruptor';
      }
    }
    if (sw) antes = estadoSwitch(sw);
    if (sw && antes === null) por = 'no puedo leer si está prendido';
    if (!por && antes !== quiero) {
      await clicReal(sw, '«Proporcionar vídeos silenciosos»');
      const ok = await blando(esperar(() => { const x = interruptorSilencio(); return !!x && estadoSwitch(x) === quiero; }, 5, 'que quede ' + que(quiero)), false);
      if (!ok) por = 'lo toqué y no cambió';
    }
    if (abri || interruptorSilencio()) {   // se cierra como se abrió: Escape y, si el menú sigue, el ⚙ otra vez (sin ⚙: el fondo de la capa)
      escape();
      await raw(400);
      const g = interruptorSilencio() && ruedaAjustes();
      if (g) { await clicReal(g, '⚙ «Ajustes» (cerrar)'); await raw(400); }
      else if (interruptorSilencio()) {
        const f = qsa(X.capa_fondo_css || '.cdk-overlay-backdrop').filter(vis).pop();
        if (f) { pulsar(f); await raw(400); }
        if (interruptorSilencio()) await log('⚠ El panel de «sin sonido» quedó abierto (Escape y el fondo no lo cerraron)');
      }
    }
    if (por) {
      await pedirMano('No pude dejar «Proporcionar vídeos silenciosos» ' + que(quiero) + ' en ⚙ «Ajustes» de Flow (' + por + '): agrandá Brave hasta que se vea el ⚙ (o dejalo ' + que(quiero) + ' vos) y tocá Seguir');
      if (!trasMano) return ponerSinSonido(quiero, true);   // (14-11 01:36 real) se VUELVE A MIRAR
      return dejarSinSonido(quiero, 'a mano: ' + por);
    }
    return dejarSinSonido(quiero, antes === quiero ? 'ya estaba' : 'estaba ' + que(antes));
  }
  // (0.7.2.18, PROCEDIMIENTO «renombrar»; captura 13-11) la elegida pasa a llamarse su `ren`: ⋮ › «Cambiar nombre» › la caja › el
  // nombre › Enter REAL. Copiado de favoritoPorMenu (el ⋮ y su ítem) y de ponerTitulo (el foco y el valor se miran otra vez justo antes
  // del Enter: si Flow movió el foco a la caja del prompt, el Enter mandaría una generación). No frena: si falla se anota «⚠ … no la
  // renombré» y «Iniciar» / los adjuntos de esta cola la toman por su tarjeta (refVideo / refsAdjuntos → refDe). SIN VERIFICAR en
  // Flow real: la caja del nombre (selectores-v2 renombrar.caja_css) y que el Enter la cierre
  // (0.7.2.20, real 15-11 esp11 HABITACION) en «Cambiar nombre» el ✓ NO guarda y el Enter SÍ: acá se confirma SÓLO con Enter (el ✓
  // nunca se toca). Y el renombre SUBE la tarjeta arriba de la grilla: Flow puede reusar los nodos, así que el `elegida.tile` de antes
  // sigue conectado pero muestra OTRA imagen (se miraba el título de la tarjeta equivocada → «⚠ no la renombré» con el nombre puesto).
  // La tarjeta se busca SIEMPRE por su clave (m: + data-media-id), esté donde esté; el nodo guardado vale sólo si sigue mostrando esa imagen
  // (0.7.2.36) el procedimiento, para CUALQUIER tarjeta ({key, tile}) → '' (quedó con ese nombre) o el motivo. Consumidores:
  // renombrarElegida (la elegida pasa a su `ren`) · reelegirPuente (la nueva pasa a su `ren`; la vieja deja de llamarse así)
  async function renombrarElegida(item, elegida, ref) {
    const ren = String(item.ren);
    const por = await renombrarTarjeta(item.id, elegida, ren);
    if (!por) {
      ref.titulo = ren;
      await setProg(item.id, { elegida: ref });
      await log('✏ ' + item.id + ': la elegida se llama «' + ren + '» en Flow (⋮ › «Cambiar nombre»)');
      return;
    }
    await log('⚠ ' + item.id + ': no la renombré a «' + ren + '» (' + por + '): «Iniciar» y los adjuntos la toman por su tarjeta');
  }
  async function renombrarTarjeta(id, elegida, nombre) {
    const ren = String(nombre);
    const R = V.renombrar || {};
    const conImg = (t) => (t.matches && t.matches('img[data-media-id]') ? [t] : []).concat(qsa('img[data-media-id]', t));
    const mismaImg = (t) => !!t && !!t.isConnected && (!claveMedia(elegida.key) || conImg(t).some((i) => 'm:' + i.getAttribute('data-media-id') === elegida.key));
    const tile = () => { const o = elegida.key ? tarjetasImagen().find((x) => x.key === elegida.key) : null; if (o) return o.tile; return mismaImg(elegida.tile) ? elegida.tile : null; };
    const esCaja = (e) => !!e && !!e.matches && e.matches(R.caja_css || 'input:not([type=range]):not([type=checkbox]):not([type=radio]), textarea')
      && vis(e) && !enComposer(e) && e !== cajaPrompt() && !noTocar(e);
    const caja = () => {
      if (esCaja(document.activeElement)) return document.activeElement;
      const t = tile();
      return (t ? qsa('input, textarea', t) : []).concat(qsa('[role=dialog] input, [role=dialog] textarea')).find(esCaja) || null;
    };
    const hecho = () => { const t = tile(); return !!t && (norm(tituloTarjeta(t)) === norm(ren) || (t.matches && t.matches('img[alt]') ? [t] : []).concat(qsa('img[alt]', t)).some((i) => norm(i.getAttribute('alt') || '') === norm(ren))); };
    let por;
    try {
      por = await conVista('renombrar ' + id, async () => {
        const t = tile();
        const mb = t && (await botonMenu({ ...elegida, tile: t }));
        if (!mb) return 'no veo el ⋮ de la tarjeta';
        pulsar(mb);
        const it = await blando(esperar(() => itemMenu(conSust(R, 'menu_regex', '^(\\S+ )?cambiar nombre$'), 'v2.renombrar.menu_regex'), 4, '«Cambiar nombre»'), null);
        if (!it) { await cerrarCapa(); return 'el ⋮ no trae «Cambiar nombre»'; }
        pulsar(it);
        const inp = await blando(esperar(caja, 4, 'la caja del nombre'), null);
        if (!inp) return 'no veo la caja del nombre';
        if (document.activeElement !== inp) await clicReal(inp, 'la caja del nombre');
        await escribirEn(inp, ren);
        if (document.activeElement !== inp) return 'la caja del nombre no quedó con el foco: no aprieto Enter';
        if (norm(inp.value) !== norm(ren)) return 'escribí y la caja dice «' + String(inp.value).slice(0, 40) + '»';
        const a = await bg({ type: 'adjuntar' });
        if (!a.ok) return 'Enter: ' + a.error;
        if (document.activeElement !== inp || norm(inp.value) !== norm(ren)) return 'la caja cambió antes del Enter: no aprieto Enter';
        const r = await bg({ type: 'tecla', tecla: 'Enter' });
        if (!r.ok) return 'Enter: ' + r.error;
        return (await blando(esperar(hecho, 5, 'el nombre nuevo'), false)) ? '' : 'después del Enter la tarjeta no dice «' + ren + '»';
      });
    } catch (e) {
      if (e instanceof Corte) throw e;
      por = String((e && e.message) || e).slice(0, 120);
    }
    if (!por) return '';
    escape();
    await cerrarFondo();
    return por;
  }
  async function refVideo(item) {
    // (0.7.2.18) «Iniciar» por nombre (cola del doc): la elegida de la imagen de esta cola que se llama así; si no, por su nombre
    // (0.7.2.38) la decisión vive en CF.imagenDeLaPieza (la misma que saca la madre de los adjuntos: refsAdjuntos)
    const pieza = CF.imagenDeLaPieza(item, ITEMS);
    if (pieza && !pieza.id) return { titulo: pieza.nombre, exacto: true };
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
    const modo = CF.modoVideo(item);   // (0.7.2.19, Leandro 15-11) a-roll SIEMPRE Ingredientes (la madre de `iniciar` = ingrediente) · b-roll Fotogramas
    const op = { nv: copiasDe(item), omni: esOmni(item) };   // (0.7.2.18) ×2 a-roll · ×1 b-roll / pizarra · la pizarra con Omni
    await ponerSinSonido(await sinSonidoQuiero(item));
    const dur = item.dur || (broll ? X.duracion_broll || '4 s' : item.origen === 'ugc' ? V.duracion_ugc || '8 s' : X.duracion_aroll || '8 s');
    const ref0 = await refVideo(item);
    if (!ref0 || (!ref0.key && !ref0.titulo)) throw new Salteo('sin imagen para el video');
    // (0.7.2 T6, §12.6) ANTES de abrir el menú de modelos: si el saldo conocido no paga ni lo más barato que ya se midió en esta
    // cuenta para esta duración, Rotar('saldo') sin prepararVideo. Antes, una cuenta que no muestra la duración (la «sólo Veo»)
    // PAUSABA «⏸ DURACIÓN» aunque no tuviera saldo. alcanza relee el saldo si es viejo o si el estimado queda a menos de
    // saldo_releer_factor × ese costo (y si la lectura alcanza, sigue como siempre). Sin ningún costo medido, como antes
    const minimo = costoMinimo(dur);
    const c0 = CTAS[CUENTA] || {};
    if (minimo !== null && c0.saldo != null && c0.saldo < minimo) await alcanza(minimo, item, 'video', true);
    // (0.7.1 parte B) la opción más barata que cumple (prepararVideo) y que ESTA cuenta pueda pagar (alcanza: si no, Rotar);
    // la imagen de otra cuenta se sube a este proyecto ANTES de armar el video
    let el = await prepararVideo(modo, dur, false, op);
    enCompositor = { id: item.id, costo: el.costo };   // (ronda 2, §12.3) lo que control.js acepta a la vista
    await alcanza(el.costo || 0, item, 'video');
    const ref = await imagenDeOtraCuenta(item, ref0);
    if (ref !== ref0 && ref.como === 'subida') await quitarChips();   // (por si el drop la puso en la petición: SIN PROBAR en Flow real)
    let primera = true;
    const g = await conRepreparar(item, async (forzar) => {
      if (!primera || forzar) el = await prepararVideo(modo, dur, forzar, op);
      enCompositor = { id: item.id, costo: el.costo };
      if (forzar) await alcanza(el.costo || 0, item, 'video');
      primera = false;
      const idPieza = broll || item.origen === 'ugc' || ref.como === 'subida' ? null : (item.depende_de || [])[0];
      if (modo === 'Fotogramas') {   // b-roll: su imagen en «Inicio» (no es un ingrediente: sin mención) y el prompt solo
        await ponerImagen(ref, modo, 'la imagen en «Inicio»', idPieza);
        await escribirPrompt(item.prompt_video);
        return { ...esperado(el.etiquetas, el.modelo, item.prompt_video, true), costo: el.costo, res: el.res };
      }
      // (0.7.2.39, Leandro 26-11) Ingredientes: la imagen de la pieza + los adjuntos (o el producto) como MENCIÓN «@nombre» en la
      // caja, nunca con el «+» (escribirPromptConMenciones; el «+» sólo de RESPALDO 🔴). La subida (otra cuenta) no tiene nombre
      // seguro: va por el camino de siempre (es la imagen recién soltada en el proyecto)
      // (15-11 H77 VELIA) la cola trae los adjuntos del a-roll (el paquete de OTRA marca): ésos y nada más, como enviarImagen;
      // sin adjuntos (cola.py --doc los deja []), el producto de siempre (X.producto_nombre)
      const refs = [];
      if (ref.como === 'subida') await ponerImagen(ref, modo, 'la imagen de la pieza', idPieza);
      else refs.push({ nombre: '', ref, que: 'la imagen de la pieza', idRef: idPieza, op: undefined });
      if (Array.isArray(item.adjuntos) && item.adjuntos.length) refs.push(...(await refsAdjuntos(item)));
      else if (item.origen === 'ugc' ? producto(item, item.prompt_video) : X.producto_en_aroll && producto(item, item.prompt_video)) {
        refs.push({ nombre: X.producto_nombre, ref: { titulo: X.producto_nombre }, que: 'el producto', idRef: null, op: undefined });   // ponerImagen (respaldo) busca solo el ya subido
      }
      const quedo = await escribirPromptConMenciones(item.prompt_video, refs, modo);
      return { ...esperado(el.etiquetas, el.modelo, quedo, false), costo: el.costo, res: el.res };
    }, 'video', 'vid_enviada');
    RITMO.desde += copiasDe(item);   // (0.7.2.18) la cuenta del ritmo (un ×2 cuenta 2)
    await log('Video enviado · ' + item.id + ' · ' + dur + ' · ' + el.modelo + (el.res ? ' ' + el.res : '') + ' · ' + (el.costo ?? '?') + ' ' + unidadCosto + ' (' + g.atrib + ')');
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
  // (0.7.1 parte B, regla 03-11) ×1 de una cola de tanda con `destino` («Downloads/…»): el único video va DIRECTO ahí, con su
  // nombre final (uniquify: si ya hay uno, Chrome le suma « (1)» y registrar_bajadas avisa en vez de darlo por elegido)
  // (0.7.2.18, cola del doc) → la LISTA de nombres, uno por tarjeta: ×1 como siempre; ×N (las copias del ítem, p. ej. el a-roll ×2)
  // sólo si el destino trae «{j}» (= 1..N: `aroll/ad1-b1-{j}.mp4`, PROCEDIMIENTO §bajadas). Si no, null (a _variantes/, como antes)
  // (0.7.2.44) + «{-j}» (b-roll ×2: la 1.ª = el principal sin sufijo) → CF.nombresCopias
  function destinoDirecto(item, lista) {
    const n = copiasDe(item);
    if (COLA.origen !== 'cola' || lista.length !== n || !item.destino) return null;
    const m = /^downloads\/(.+)$/i.exec(String(item.destino).replace(/\\/g, '/'));
    if (!m || /(^|\/)\.\.(\/|$)|[:*?"<>|]/.test(m[1])) return null;
    const d = /\.[a-z0-9]{2,4}$/i.test(m[1]) ? m[1] : m[1] + '.mp4';
    return CF.nombresCopias(d, n);
  }
  // (0.7.2.46) anota UNA variante bajada (leyendo el prog del momento: la usa también vigia1080, una vuelta después del pedido)
  async function anotarVideo(id, k0, arch, directo) {
    const p = await prog(id);
    await setProg(id, { bajados: { ...(p.bajados || {}), [k0]: arch }, t_bajadas: (p.t_bajadas || []).concat(hora()), t_bajado: hora(), ...(directo ? { directo } : {}) });
  }
  // (0.7.2.46) la 1080p pedida y soltada: cada vuelta, ANTES de plan(), mira lo que el SW tiene en `bajadas[nombre]` (CF.bajada1080).
  // listo → se anota (mismo log «Bajado … (1080p, N s)» que antes) y queda libre · vencida → re-pedirla una vez (pasoBajada la toma) ·
  // vencida otra vez → la 720p con ⚠. Tras una recarga hace lo mismo con lo persistido: lo que ya llegó se anota, nunca se re-pide
  async function vigia1080() {
    if (!B1080) return;
    const B = B1080;
    if (B.repedir || B.a720) {   // espera a que pasoBajada la tome; si su ítem ya no está para bajar (otra lista, error, salteado) → libre
      const sigue = gruposActivos().some((x) => x.item.id === B.id && x.campo === 'g_vid' && x.g.completo && !x.p.vid_bajado && !parado(x.p));
      if (!sigue) { await ponerB1080(null); await log('· la 1080p de ' + corto(B.nombre) + ' quedó sin pedir de nuevo: su ítem ya no está para bajar'); }
      return;
    }
    const b = ((await leer('bajadas')) || {})[B.nombre];
    const d = CF.bajada1080({ t0: B.t0, intento: B.intento, bajada: b }, Date.now(), X);
    if (d === 'esperar') return;
    if (d === 'listo') {
      await anotarVideo(B.id, B.k0, b.archivo, B.directo);   // anotado ANTES de olvidar el nombre (una recarga en el medio no la duplica)
      await bg({ type: 'olvidar', name: B.nombre });
      await ponerB1080(null);
      await log('Bajado ' + corto(b.archivo) + ' (' + (B.autorizada || '1080p') + ', ' + Math.round((Date.now() - B.t0) / 1000) + ' s)');
      await avisarFuera(b);
      return;
    }
    const porque = b && b.estado === 'listo' && !b.ok ? 'se cortó (' + (b.error || '?') + ')' : 'no llegó en ' + (X.timeout_descarga_mejorada_s || 270) + ' s';
    if (d === 'reintentar') {
      await log('⚠ 1080p de ' + corto(B.nombre) + ' ' + porque + ': la pido una vez más (mismo nombre)');
      await ponerB1080({ ...B, repedir: true });
      return;
    }
    await log('⚠ 1080p de ' + corto(B.nombre) + ' ' + porque + ' otra vez: la bajo en 720p');
    await ponerB1080({ ...B, a720: true });
  }
  // (0.7.2.47) la 1080p que vigia1080 manda re-pedir (o bajar en 720p) y su tarjeta ya NO está dibujada (la grilla de Flow es
  // virtual, ~7 tarjetas; IMPREVISTOS 22/23-11): antes tarjetasDe tiraba «No veo las tarjetas» → el ítem en ERROR, o (con otras
  // copias a la vista) se cerraba «hecho» SIN esa copia. Ahora: la búsqueda ACOTADA de siempre (desdeAbajo: buscar_abajo_pasos 25 /
  // buscar_abajo_s 30, vuelve la vista; nunca por el id crudo — 23-11 02:09 recorrer la grilla = «actividad inusual») y, si no
  // aparece, ⚠ + el ítem queda LISTO SIN BAJAR (fase vid_lista, `sin_bajar`, su ⚠ en `estado`): B1080 libre (las demás bajadas
  // siguen), nada se regenera y se reintenta al próximo Seguir / Empezar (BAJA_ESPERA). s = B1080 (re-pedido) o una entrada de
  // `sin_bajar` ({k0, nombre, j, directo}, el reintento). Consumidor: bajarVideos
  async function rebajarFuera(a, s) {
    const item = a.item;
    let r = null;
    let err = null;
    const hacer = async (o) => {
      try {
        r = await bajarUna(item, s.k0, o, '.mp4', false, (arch) => anotarVideo(item.id, s.k0, arch, s.directo), s.directo || s.nombre, { campo: a.campo, j: s.j, directo: s.directo || null });
        return true;
      } catch (e) { if (e instanceof Corte || e instanceof Stop) throw e; err = e; return false; }
    };
    const ok = /^[mu]:/.test(s.k0 || '') && (await desdeAbajo({ key: s.k0 }, 0, null, hacer));   // «e:»/«x» = sólo esta carga: no hay qué buscar
    if (ok && r === PENDIENTE_1080) { await setProg(item.id, { fase: 'bajando' }); return; }
    if (ok && !err) return;   // la 720p llegó: la vuelta siguiente cierra el ítem con las demás copias
    if (B1080 && B1080.id === item.id && B1080.k0 === s.k0) await ponerB1080(null);
    const p = await prog(item.id);
    const msg = '1080p de ' + corto(s.nombre) + ' SIN BAJAR: su tarjeta no aparece en la grilla (búsqueda acotada' + (err ? '; ' + String(err.message || err).slice(0, 80) : '')
      + '). Queda LISTA EN FLOW (no se regenera): se reintenta al tocar Seguir / Empezar';
    const sb = (p.sin_bajar || []).filter((x) => x.k0 !== s.k0).concat({ k0: s.k0, nombre: s.nombre, j: s.j, directo: s.directo || null });
    await setProg(item.id, { fase: 'vid_lista', sin_bajar: sb, error: '⚠ ' + msg });
    await log('⚠ ' + item.id + ': ' + msg);
    throw new Aplazar('descarga');   // BAJA_ESPERA: sólo ÉL espera el Seguir; las demás bajadas siguen
  }
  async function bajarVideos(a) {
    const item = a.item;
    const re = B1080 && (B1080.repedir || B1080.a720) && B1080.id === item.id ? B1080 : null;
    // (0.7.2.47) el reintento de lo que quedó LISTO SIN BAJAR: si la 1080p llegó tarde se anota; si no, su pedido viejo se olvida
    // (bajarUna no espera 120 s un nombre muerto) y se busca de nuevo (a la vista: el bucle; fuera: rebajarFuera)
    const p0 = await prog(item.id);
    const falta = (p0.sin_bajar || []).filter((s) => s && s.k0 && !(p0.bajados || {})[s.k0]);
    for (const s of falta) {
      const b = ((await leer('bajadas')) || {})[s.nombre];
      if (b && b.estado === 'listo' && b.ok) { await anotarVideo(item.id, s.k0, b.archivo, s.directo); await bg({ type: 'olvidar', name: s.nombre }); await log('Bajado ' + corto(b.archivo) + ' (la 1080p llegó tarde)'); continue; }
      await bg({ type: 'olvidar', name: s.nombre });
      const bj = { ...((await prog(item.id)).bajando || {}) };
      delete bj[s.k0];
      await setProg(item.id, { bajando: bj });
    }
    let lista;
    try {
      lista = tarjetasDe(a, 'bajarlas', 'bajar');
    } catch (e) {
      if (!/^No veo las tarjetas/.test(String((e && e.message) || e))) throw e;
      if (re) return rebajarFuera(a, re);
      const bj0 = (await prog(item.id)).bajados || {};
      const s = falta.find((x) => !bj0[x.k0]);
      if (s) return rebajarFuera(a, s);
      throw e;
    }
    if (re && !lista.some((o) => (o.key || 'x') === re.k0)) return rebajarFuera(a, re);   // las otras copias se ven, ÉSA no
    for (const s of falta) {
      if (!((await prog(item.id)).bajados || {})[s.k0] && !lista.some((o) => o.key === s.k0)) return rebajarFuera(a, s);
    }
    const directos = destinoDirecto(item, lista);   // (0.7.2.18) uno por tarjeta, en su orden
    for (const [j, o] of lista.entries()) {
      const k0 = o.key || 'x';
      if (((await prog(item.id)).bajados || {})[k0]) continue;
      const directo = directos ? directos[j] : null;
      const r = await bajarUna(item, k0, o, '.mp4', false, (arch) => anotarVideo(item.id, k0, arch, directo), directo, { campo: a.campo, j, directo });
      if (r === PENDIENTE_1080) {   // (0.7.2.46) la 1080p se reescala en Flow: el ítem queda «bajando» y la acción termina (la corrida sigue)
        await setProg(item.id, { fase: 'bajando' });
        return;
      }
    }
    const bajados = (await prog(item.id)).bajados || {};
    const fav = lista.find(esFavorito);
    const favorito = fav ? corto(bajados[fav.key || 'x']) : null;
    // (0.7.2.47) lo que quedó «sin bajar» y ya bajó: fuera su ⚠; sus archivos también van al manifiesto (su tarjeta no estaba a la vista)
    const fuera = (p0.sin_bajar || []).map((s) => bajados[s.k0]).filter((f) => f && !lista.some((o) => bajados[o.key || 'x'] === f));
    await setProg(item.id, { vid_bajado: true, favorito, estado: 'hecho', fase: 'hecho', t_fin: hora(), ...((p0.sin_bajar || []).length ? { sin_bajar: null, error: null } : {}) });
    if (COLA.origen === 'cola') await manifiestoItem(item, { variantes: lista.map((o) => bajados[o.key || 'x']).concat(fuera), favorito_leandro: favorito, directo: !!directos, directos });
    else await manifiestosCorrida(false);
    await log('Listo · ' + item.id);
    await log(CF.finTexto(item.id, await prog(item.id)));   // (27-10 v2i) ✓ TERMINÓ BIEN · <id>: 3 de 3 videos listos y bajados
  }
  // (0.7.2.13, Leandro 05-11 ~23:00: «no es necesario descargar la imagen, no lo hagas») ¿esta imagen elegida se BAJA? Por defecto
  // NO: queda en Flow y la derivada / el video la toman de ahí («Más opciones» › «Añadir a la petición», o la lista de recursos).
  // Sí: `bajarImagenes: true` en la cola (o en cfg) o `"bajar": true` en el ítem; `"bajar": false` en el ítem la apaga igual
  const bajaImagen = (it) => (it && it.bajar === true) || (!(it && it.bajar === false) && (CFG.bajarImagenes === true || !!(COLA && COLA.bajarImagenes === true)));
  // (0.7.2.13) la imagen ❤ elegida queda LISTA EN FLOW: sin hover, sin «Descargar», sin tocar la grilla (la vista no se mueve). Se
  // anota su clave firme (m:/u:; la e: es sólo de esta carga) y la elegida entera (refDe la usa si el `prog` se repone del manifiesto)
  async function listoEnFlowImagen(a) {
    const item = a.item;
    const p = await prog(item.id);
    const el = p.elegida || {};
    const enFlow = {
      n: 1, imagen: true, tarjetas: /^[mu]:/.test(el.key || '') ? [el.key] : [], favorito: 1, de: (a.g && a.g.n) || null,
      elegida: { key: el.key || null, srcH: el.srcH || '', titulo: el.titulo || null, como: el.como || null }, proyecto: idProyecto() || null, t: hora(),
    };
    const disco = await elegidaADisco(item, el);   // (0.7.2.35 B) además, a disco (para re-subirla si después no aparece)
    if (disco) enFlow.disco = disco;
    await setProg(item.id, { en_flow: enFlow, estado: 'hecho', fase: 'hecho', t_fin: hora() });
    if (COLA.origen === 'cola') await manifiestoItem(item, { variantes: [], en_flow: enFlow });
    else await manifiestosCorrida(false);
    await log('✓ Listo · ' + item.id + ' · imagen elegida en Flow — no la bajo');   // (0.7.2.35) «no la bajo» como variante: la copia de B la dice elegidaADisco
    await log(CF.finTexto(item.id, await prog(item.id)));   // ✓ TERMINÓ BIEN · <id>: 2 de 2 imágenes · la elegida queda en Flow (no la bajo)
  }
  // (0.7.2.35 B, Leandro 23-11 «Cola Flow AUTÓNOMA» paso 5: «toda imagen elegida se BAJA a disco al elegirla»; pisa el «no la bajes»
  // del 05-11 SÓLO en esto) la elegida sigue LISTA EN FLOW (la derivada y el video la toman de la grilla primero) y además queda una
  // copia con nombre fijo en <tanda>/_flow/elegidas/<id>.png: si después no aparece en la grilla, resubirElegida la sube de ahí.
  // Sólo con la cola de tanda (la pegada no tiene carpeta). Falla → un renglón y sigue (nunca frena el «listo»).
  // ext.elegidas_a_disco false = como 0.7.2.34. Devuelve la ruta bajada (relativa a Downloads) o null
  async function elegidaADisco(item, el) {
    if (X.elegidas_a_disco === false || !COLA || COLA.origen !== 'cola' || !COLA.tanda) return null;
    const o = el && (el.key || el.srcH) ? buscarTarjeta(el) : null;
    if (!o) { await log('· ' + item.id + ': no veo la elegida para guardar su copia en disco (sigue en Flow)'); return null; }
    let arch = null;
    try {
      await bajarUna(item, 'x', o, '.png', true, async (a) => { arch = a; }, COLA.tanda + '/_flow/elegidas/' + item.id + '.png');
    } catch (e) {
      if (e instanceof Corte || e instanceof Stop) throw e;
      await log('· ' + item.id + ': no pude guardar la copia de la elegida en disco (' + String((e && e.message) || e).slice(0, 120) + '): sigue en Flow');
      return null;
    }
    if (arch) await log('· ' + item.id + ': copia de la elegida en disco → ' + corto(arch) + ' (para re-subirla si no aparece en la grilla)');
    return arch;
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
    // (0.7.0) «Reutilizar petición» (es) primero; «Volver a usar la instrucción» (es-419) si no está. Nunca el de flow-batch-info
    const b = buscarCss('v2.reutilizar_css', conSust(V, 'reutilizar_css', 'button[aria-label="Reutilizar petición"]'), (e) => !noTocar(e), s.root);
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
  async function subirSujeto() { enSubida++; try { return await subirSujeto0(); } finally { enSubida--; cartelPend = null; } }   // (0.7.2 hotfix H4) enSubida
  async function subirSujeto0() {
    const up = await leer('ugcImagen');
    if (!up || !up.data) throw new Salteo('UGC: no hay imagen subida en el panel');
    const pr = await prog('_subida');
    // (0.7.1 parte B) una subida por PROYECTO (cada cuenta tiene el suyo): la de otro proyecto no sirve acá
    const aca = !pr.proyecto || pr.proyecto === idProyecto();
    if (pr.ref && pr.t === up.t && aca) return pr.ref;
    // (26-10 v2c H12, repar.) la foto YA se soltó y una pausa/freno cortó la espera: al seguir NO se vuelve a soltar,
    // se espera la tarjeta nueva contra las keys guardadas antes del drop
    const ya = !!(pr.subiendo && pr.t === up.t && aca);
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
    const vueltas = {};   // (revisión B7) los carteles cerrados en esta subida
    if (!ya) {
      await gate();   // (26-10 v2c H12) pausa / freno / cambio de página ANTES de soltar la foto…
      if (await cerrarRecursos()) await log('· cerré la lista de recursos que había quedado abierta (el drop caía adentro)');   // (0.7.2 hotfix H4)
      while (await despejarCartel(true, true, vueltas)) await gate();   // (0.7.2 hotfix H4) un cartel a la vista: el drop caería adentro
      const dest = document.elementFromPoint(innerWidth / 2, innerHeight / 2) || document.body;
      await setProg('_subida', { subiendo: true, ref: null, t: up.t, keys: [...keys], proyecto: idProyecto() });   // marca: ya se soltó
      try { cuentaYa(); } catch (e) { await setProg('_subida', { subiendo: false }); throw e; }   // …y la cuenta mirada SINCRÓNICO justo antes del drop (como cada clic)
      for (const type of ['dragenter', 'dragover', 'drop']) dest.dispatchEvent(new DragEvent(type, { bubbles: true, cancelable: true, dataTransfer: dt }));
      await log('Subiendo ' + up.nombre + ' (aparece a los ~10 s)…');
    } else await log('Subiendo ' + up.nombre + ': ya estaba soltada, espero la tarjeta…');
    // plan() sólo sube con NINGUNA imagen nuestra en vuelo; igual se descartan las tarjetas de otros envíos
    const ajena = (x) => [...MEM.values()].some((m) => m.anclas.some((A) => A.isConnected && ligado(A, x.root)));
    const conocidas = new Set(ITEMS.flatMap((it) => ['g_img', 'g_vid'].flatMap((c) => ((PROG[it.id] || {})[c] || {}).keys || [])));
    const base = norm(up.nombre.replace(/\.[^.]+$/, ''));
    const nueva = () => {
      const c = tiles().filter((x) => x.clase === 'imagen' && (!ya || x.key) && !keys.has(x.key) && !snap.has(x.root) && !conocidas.has(x.key) && !ajena(x));
      if (!c.length) return null;
      const porNombre = c.filter((x) => norm(tituloTarjeta(x.tile) + ' ' + (x.el.getAttribute('alt') || '')).includes(base));
      if (porNombre.length === 1) return porNombre[0];
      if (c.length === 1) return c[0];
      throw new Stop('Tras subir ' + up.nombre + ' aparecieron ' + c.length + ' imágenes nuevas: no sé cuál es la tuya (ponela a mano)');
    };
    // (0.7.2 hotfix H1 → H4) un cartel de Flow corta la espera (esperar devuelve 'cartel'): se cierra (o la mano) y la espera de
    // 90 s vuelve a empezar
    let t = null;
    try {
      for (let t0 = Date.now(); !t;) {
        const dc = await despejarCartel(true, false, vueltas);
        if (dc === DESC) {   // (0.7.2.13 BAJA 6) lo sigo mirando: la espera de los 90 s sigue (y la tarjeta, si aparece, sirve)
          await gate();
          await raw(1000);
          t = nueva();
          if (!t && Date.now() - t0 > 90e3) throw new Error('No aparece la imagen subida en el proyecto');
          continue;
        }
        if (dc) t0 = Date.now();
        t = await esperar(() => nueva() || (cartelAhora() ? 'cartel' : null), Math.max(0, 90 - (Date.now() - t0) / 1000), 'la imagen subida en el proyecto', 1000);
        if (t === 'cartel') t = null;
      }
    } catch (e) {
      if (!(e instanceof Corte)) await setProg('_subida', { subiendo: false });   // nunca apareció: el próximo intento la suelta de nuevo
      throw e;
    }
    const ref = { key: t.key, srcH: t.srcH, titulo: tituloTarjeta(t.tile) || up.nombre.replace(/\.[^.]+$/, '') };
    await setProg('_subida', { ref, t: up.t, subiendo: false, proyecto: idProyecto() });
    await log('· imagen del sujeto subida (' + ref.titulo + ')');
    return ref;
  }

  // ------------------------------------------------------------------ (0.7.1 parte B) CUENTAS · SALDO · ?hl=es
  // Leandro 03-11: 4 cuentas con sesión en el perfil «leo» (cfg.cuentas, en orden). La de la pestaña sale del aria-label de
  // «Cuenta de Google» (nunca de la URL). El saldo, del panel de la cuenta: SÓLO se abre, se lee y se cierra (nunca «Actualizar»,
  // «Gestionar/Administrar suscripción», «Cambiar de cuenta» ni «Cerrar sesión…»). Cambiar de cuenta = /u/N/ + hl=es (CF.urlFlow)
  // y se CONFIRMA el email; nunca AccountChooser, ni un inicio de sesión, ni otro perfil, ni un email en la dirección
  const XC = () => X.cuenta || {};
  // (0.7.2 T1, §2.14) la unidad del saldo y del costo por su texto: ext.cuenta.unidades [{regex, nombre}] (sin coincidencia, unidad_defecto)
  const UNIDAD_DEF = () => XC().unidad_defecto || 'puntos';
  function unidadDe(t) {
    const us = Array.isArray(XC().unidades) ? XC().unidades : [{ regex: 'credito', nombre: 'créditos' }];
    const n = norm(t || '');
    for (const u of us) if (u && u.regex && u.nombre && rx(u.regex).test(n)) return u.nombre;
    return UNIDAD_DEF();
  }
  const lang = () => String(document.documentElement.lang || '').toLowerCase();
  const esEs = () => /^es(-es)?$/.test(lang());
  const nDeUrl = (u) => { const m = /^\/u\/(\d+)(?=\/|$)/.exec(new URL(u || location.href).pathname); return m ? +m[1] : 0; };   // sin /u/ = la 0
  const idProyecto = () => (/\/project\/([0-9a-f-]{36})/.exec(location.pathname) || [])[1] || null;
  function cuentaDePagina() {
    const b = buscarCss('ext.cuenta.boton_css', conSust(XC(), 'boton_css', '[aria-label^="Cuenta de Google"]'), () => true);
    if (!b) return null;
    const t = b.getAttribute('aria-label') || '';
    for (const r of conSust(XC(), 'email_regex', '\\(([^()\\s]+@[^()\\s]+)\\)')) { const m = rx(r).exec(t); if (m) return m[1].toLowerCase(); }
    return null;
  }
  // lo que NUNCA se toca en el panel de la cuenta (ni por error: el filtro va en cada búsqueda)
  const prohibido = (el) => /actualizar|gestionar|administrar|suscripcion|cambiar de cuenta|cerrar sesion|agregar otra cuenta|anadir otra cuenta/
    .test(norm((el.getAttribute('aria-label') || '') + ' ' + txt(el)));
  function abridorCuenta() {
    const ok = (e) => vis(e) && !prohibido(e);
    return buscarCss('ext.cuenta.abrir_css', conSust(XC(), 'abrir_css', 'div[role=button][aria-label="Información de la cuenta"]'), ok)
      || buscarRx('ext.cuenta.abrir_texto_regex', conSust(XC(), 'abrir_texto_regex', '^informacion de la cuenta$|^detalles de la cuenta$'),
        qsa('[role=button]').filter(ok), (e) => norm(e.getAttribute('aria-label') || txt(e)));
  }
  const botonCerrarCuenta = () => buscarCss('ext.cuenta.cerrar_css', conSust(XC(), 'cerrar_css', '[aria-label="Cerrar el panel de la cuenta"]'), (e) => !prohibido(e));
  // «14 puntos de Google Flow» / «14 créditos de Google Flow» · «… a diario a las 20:42» / «… todos los días a la(s) 8:42 p.m.»
  function leerPanel(pc) {
    const t = norm(pc.textContent || '');
    const out = { saldo: null, unidad: null, renueva: null, renueva_txt: null };
    const ls = conSust(XC(), 'saldo_regex', '(\\d[\\d.,]*)\\s*puntos de google flow');
    for (let k = 0; k < ls.length && out.saldo === null; k++) {
      const m = rx(ls[k]).exec(t);
      if (m) { out.saldo = parseInt(m[1].replace(/[.,]/g, ''), 10); out.unidad = unidadDe(m[0]); notaClave('ext.cuenta.saldo_regex', k); }
    }
    if (!Number.isFinite(out.saldo)) out.saldo = null;
    const lr = conSust(XC(), 'renueva_regex', 'se actualizan a diario a las (\\d{1,2}):(\\d{2})');
    for (let k = 0; k < lr.length && !out.renueva; k++) {
      const m = rx(lr[k]).exec(t);
      if (!m) continue;
      let h = +m[1];
      const ap = String(m[3] || '').toLowerCase();
      if (ap === 'p' && h < 12) h += 12;
      if (ap === 'a' && h === 12) h = 0;
      out.renueva = String(h).padStart(2, '0') + ':' + m[2];
      out.renueva_txt = m[0];
      notaClave('ext.cuenta.renueva_regex', k);
    }
    return out;
  }
  // (0.7.1 ronda 3, hallazgo 6) con un freno de cuenta encima no se toca NADA: el motivo le dice a Leandro que cierre el panel
  const PANEL_ABIERTO = ' · quedó abierto el panel de la cuenta: cerralo con la X';
  function avisoPanelAbierto() {
    if (!alarma || String(alarma.motivo || '').includes(PANEL_ABIERTO)) return;
    alarma.motivo += PANEL_ABIERTO;
    enSerie(async () => {
      const fc = await leer('frenoCuenta');
      const run = (await leer('run')) || {};
      await S.set({ ...(fc && !String(fc.motivo || '').includes(PANEL_ABIERTO) ? { frenoCuenta: { ...fc, motivo: String(fc.motivo || '') + PANEL_ABIERTO } } : {}),
        ...(!String(run.msg || '').includes(PANEL_ABIERTO) ? { run: { ...run, msg: String(run.msg || '') + PANEL_ABIERTO } } : {}) });
      await anotar('⚠ quedó abierto el panel de la cuenta: con el freno de cuenta no lo toco — cerralo vos con la X (no «Cerrar sesión»)');
    }).catch(() => {});
  }
  // (ronda 3, hallazgo 6 b) ¿el panel está A LA VISTA? Si Flow lo deja en el DOM al cerrarlo (oculto), panelCuenta() lo sigue
  // encontrando: para cerrar y vigilar cuenta lo que se ve (checkVisibility de Chrome: display:none propio o de arriba = cerrado;
  // sin checkVisibility, el atributo hidden). La LECTURA sigue con panelCuenta(), como antes
  const panelVisible = () => { const p = panelCuenta(); return p && (typeof p.checkVisibility === 'function' ? p.checkVisibility() : !p.closest('[hidden]')) ? p : null; };
  async function cerrarPanelCuenta() {   // sin throw: SÓLO «Cerrar el panel de la cuenta» (JS .click(), medido 03-11)
    for (let i = 0; i < 2 && panelVisible(); i++) {
      if (huerfano || esHuerfano()) return;
      if (alarma) { avisoPanelAbierto(); return; }
      const x = botonCerrarCuenta();   // nunca otro botón (prohibido(): ni «Cerrar sesión», ni cambiar / agregar cuenta)
      if (!x) return;
      // (ronda 3, hallazgo 6) con Frenar (parar) se cierra IGUAL, con la X directo: pulsar() tira con parar y el panel quedaba
      // abierto, con «Cerrar sesión» al lado de donde Leandro va a tocar
      if (parar) x.click();
      else {
        try { pulsar(x); } catch (e) {
          if (alarma) { avisoPanelAbierto(); return; }
          if (!parar || huerfano) return;
          x.click();
        }
      }
      for (let j = 0; j < 10 && panelVisible(); j++) await raw(100);
    }
  }
  // (ronda 3, hallazgo 6 b) el panel que abre TARDE (después de los 5 s de lectura): 3 s más mirando; si aparece, se cierra igual
  function vigilarPanelCuenta() {
    const t0 = Date.now();
    const iv = setInterval(() => {
      if (huerfano || Date.now() - t0 > 3000) { clearInterval(iv); return; }
      if (!panelVisible()) return;
      clearInterval(iv);
      cerrarPanelCuenta().then(() => log(panelVisible() ? '⚠ el panel de la cuenta abrió tarde y quedó abierto: cerralo vos con la X' : '· el panel de la cuenta abrió tarde: lo cerré')).catch(() => {});
    }, 200);
  }
  const setCuenta = (email, patch) => enSerie(async () => {
    const t = (await leer('cuentas')) || {};
    t[email] = { ...(t[email] || {}), ...patch };
    await S.set({ cuentas: t });
    CTAS = t;
    return t[email];
  });
  // (0.7.2 T4) un modelo de imagen con su límite diario en esa cuenta (sólo quedan los vigentes; en serie con setCuenta)
  const limitarModelo = (email, m, hasta) => enSerie(async () => {
    const t = (await leer('cuentas')) || {};
    const c = t[email] || {};
    const M = Object.fromEntries(Object.entries(c.modelos_limitados || {}).filter(([, h]) => Number.isFinite(h) && h > Date.now()));
    t[email] = { ...c, modelos_limitados: { ...M, [m]: hasta } };
    await S.set({ cuentas: t });
    CTAS = t;
  });
  // abre el panel (JS .click() en «Información/Detalles de la cuenta»), lee saldo y renovación y lo CIERRA siempre
  // (0.7.2 H5) la barra de arriba de Flow (saldo, cuenta, proyecto) no se ve con la página corrida: se sube, se lee y se le devuelve
  // la vista a Leandro, sin pausa. Si ni así aparece, alcanza pide la mano con el motivo
  let saldoSinBarra = false;   // la última lectura subió la página y ni así apareció «Información de la cuenta»
  const saldoAvisado = new Map();   // (0.7.2.13 BAJA 4) CUENTA → {ms, dicho}: ya frenó UNA vez por el saldo sin leer y Leandro siguió
  // (0.7.2.13 BAJA 4) el círculo de la cuenta adentro de OTRO contenedor que scrollea (ni la grilla ni la página): conBarra sube también
  // ése y le devuelve su posición. → [{el, y}]: los ancestros del botón de la cuenta con scrollTop > 0 (hasta 6)
  function scrollsCabecera(v) {
    let b = null;
    try { for (const sel of [...conSust(XC(), 'abrir_css', 'div[role=button][aria-label="Información de la cuenta"]'), ...conSust(XC(), 'boton_css', '[aria-label^="Cuenta de Google"]')]) { b = qsa(sel).find((e) => !prohibido(e)); if (b) break; } } catch (e) { return []; }
    const out = [];
    const se = document.scrollingElement;
    for (let a = b && (b.parentElement || (b.getRootNode && b.getRootNode().host) || null); a && out.length < 6; a = a.parentElement || (a.getRootNode && a.getRootNode().host) || null) {
      if (a === v.sc || a === se || a === document.body || a === document.documentElement) continue;
      if (a.scrollTop > 0) out.push({ el: a, y: a.scrollTop });
    }
    return out;
  }
  async function seguirSinSaldo() {
    const av = saldoAvisado.get(CUENTA);
    if (av && !av.dicho) { av.dicho = true; await log('⚠ ' + CF.usuario(CUENTA) + ': sigo SIN leer el saldo (ya te avisé y seguiste): mando igual; si no alcanza, Flow lo va a decir y ahí paro'); }
    return true;
  }
  const BARRA = { movi: false, vio: true };
  async function conBarra(hay, fn, que) {
    BARRA.movi = false;
    BARRA.vio = true;
    for (let i = 0; i < 20 && Date.now() - movLeandro < 1500; i++) await raw(150);   // ≤ 3 s: Leandro está moviendo la página
    const v = vistaAhora();
    const extra = scrollsCabecera(v);   // (0.7.2.13 BAJA 4) la cabecera en otro contenedor que scrollea
    if (!hayScroll(v) && !extra.length) return fn();
    pararVigiaVista();
    if (SALTO) SALTO.callar = true;   // este salto lo cuenta la línea de abajo
    let movi = false;
    if (v.sc && v.sc.scrollTop > 0) { ponerPos(v.sc, 0, 'ver ' + que); movi = true; }
    if (paginaScrollea() && (window.scrollY || 0) > 0) { ponerPos(null, 0, 'ver ' + que); movi = true; }
    for (const x of extra) { ponerPos(x.el, 0, 'ver ' + que); movi = true; }
    let vio = false;
    for (let i = 0; i < 14 && !(vio = !!hay()); i++) await raw(150);
    BARRA.movi = movi;
    BARRA.vio = vio;
    try {
      return await fn();
    } finally {
      const r = devolverVista(v);
      if (r !== 'leandro' && cuidaVista() && !huerfano) for (const x of extra) if (x.el.isConnected && Math.abs(x.el.scrollTop - x.y) >= 2) ponerPos(x.el, x.y, 'devolver la vista');
      if (movi) await log('↕ subí la página para ver ' + que + (vio ? '' : ' (ni así aparece)') + (r === 'leandro' ? ': la moviste vos, no la devuelvo' : ' y te devolví la vista'));
    }
  }
  async function leerSaldo(por) {
    saldoSinBarra = false;
    if (!CUENTA || abridorCuenta()) return leerSaldo0(por);
    const c = await conBarra(() => abridorCuenta(), () => leerSaldo0(por), '«Información de la cuenta»');
    saldoSinBarra = !c && BARRA.movi && !BARRA.vio;
    return c;
  }
  async function leerSaldo0(por) {
    const email = CUENTA;
    if (!email) return null;
    const b = abridorCuenta();
    let r = null;
    if (b) {
      pulsar(b);
      for (let i = 0; i < 34 && !alarma && !parar; i++) {
        await raw(150);
        const pc = panelCuenta();
        if (pc) { r = leerPanel(pc); if (r.saldo !== null && r.renueva) break; }
      }
      await cerrarPanelCuenta();
      if (!panelVisible()) vigilarPanelCuenta();
    }
    if (!r || r.saldo === null) {
      await setCuenta(email, { saldo: null, sin_leer: hora(), ms_sin_leer: Date.now(), idioma: lang(), n: nDeUrl() });
      await log('⚠ saldo sin leer en ' + CF.usuario(email) + ' (' + (b ? 'el panel no trae «N puntos/créditos de Google Flow»' : 'no veo «Información/Detalles de la cuenta»') + ', ' + por + ')');
      return null;
    }
    const c = await setCuenta(email, { ...r, idioma: lang(), n: nDeUrl(), t_saldo: hora(), ms_saldo: Date.now(), estimado: false, sin_leer: null, ms_sin_leer: null, no_esta: false });
    saldoAvisado.delete(email);   // (0.7.2.13 BAJA 4) se leyó: si vuelve a fallar, frena (una vez) de nuevo
    await log('💳 ' + CF.usuario(email) + ': ' + r.saldo + ' ' + r.unidad + (r.renueva ? ' · se renuevan ' + r.renueva : '') + ' (' + por + ')');
    return c;
  }
  // ¿pasó la renovación diaria desde la lectura? (la hora de Flow es la local)
  function pasoRenovacion(c) {
    if (!c || !c.renueva || !c.ms_saldo) return false;
    const [h, m] = c.renueva.split(':').map(Number);
    const d = new Date(c.ms_saldo);
    d.setHours(h, m, 0, 0);
    if (d.getTime() <= c.ms_saldo) d.setDate(d.getDate() + 1);
    return Date.now() >= d.getTime();
  }
  const saldoViejo = (c) => !c || !c.ms_saldo || Date.now() - c.ms_saldo > (XC().saldo_viejo_min || 15) * 60e3 || pasoRenovacion(c);
  const proximaRenovacion = (hhmm) => { const [h, m] = hhmm.split(':').map(Number); const d = new Date(); d.setHours(h, m, 0, 0); if (d.getTime() <= Date.now()) d.setDate(d.getDate() + 1); return d.getTime(); };
  function primeraRenovacion() {
    let mejor = null;
    for (const e of CFG.cuentas) {
      const c = CTAS[e] || {};
      if (c.no_esta || !c.renueva) continue;
      const ms = proximaRenovacion(c.renueva);
      if (!mejor || ms < mejor.ms) mejor = { email: e, renueva: c.renueva, ms };
    }
    return mejor;
  }
  // antes de MANDAR: ¿esta cuenta paga `costo`? Sin saldo leído no sale nada en esta cuenta (pausa). Saldo viejo (> 15 min o
  // pasó la renovación) o el ESTIMADO (lectura − lo mandado) no alcanza → se relee. No alcanza → Rotar (otra cuenta, en un punto limpio)
  // (0.7.2 T6, §12.11 / BRIEF §8 #10, Leandro 05-11) el estimado se relee también cuando queda a menos de saldo_releer_factor (2)
  // × el costo: lo que se gastó fuera de la cola (a mano en la misma cuenta) se ve antes de que Flow rechace. Cada relectura
  // abre y cierra el panel de la cuenta una vez. `minimo` = costo es lo más barato medido en esta cuenta (enviarVideo, §12.6)
  const releerFactor = () => (Number.isFinite(V.saldo_releer_factor) && V.saldo_releer_factor >= 1 ? V.saldo_releer_factor : 2);
  // (0.7.2.17 A1, Leandro 13-11: UNA cuenta) ¿la cuenta de la pestaña está FUERA de la lista (CFG.cuentas = CF.cuentasDe(cfg); sin
  // lista, CF.CUENTAS_DEF = leaaroldan)? Fuera: PAUSA con el motivo, 0 envíos y nunca cambia de cuenta sola. Consumidores: alcanza
  // (antes de cada envío de imagen o video) y cambiarCuenta (la rotación). Entre cuentas DE la lista, la rotación sigue igual
  const fueraDeLista = (email) => !!email && Array.isArray(CFG.cuentas) && CFG.cuentas.length > 0 && !CFG.cuentas.includes(String(email).trim().toLowerCase());
  const pausaFueraDeLista = (email) => pausarSuave('La pestaña está en ' + email + ', que no está en tu lista de cuentas (' + CFG.cuentas.join(', ') + '): no mando nada y no cambio de cuenta. Abrí Flow en una cuenta de la lista (o sumala en Avanzado › Cuentas) y tocá Seguir', 'cuenta_fuera');
  async function alcanza(costo, item, tipo, minimo) {
    if (!CUENTA) {
      // (0.7.2 T4 · revisión T1-T3 #7) el avatar se pintó DESPUÉS del arranque (p. ej. el Seguir tras «no veo la cuenta»): se adopta
      // la cuenta, el bloqueo que golpeó sin ella (…@?) pasa a ser suyo y el plan vuelve a decidir (antes, el Seguir volvía a pausar)
      const vista = cuentaDePagina();
      if (vista) {
        CUENTA = vista;
        await log('👤 Cuenta: ' + CF.usuario(CUENTA) + ' (/u/' + nDeUrl() + '/) · la veo recién ahora');
        await setCuenta(CUENTA, { n: nDeUrl(), idioma: lang(), no_esta: false });
        await adoptarProyecto(false);
        await setRun({ cuenta: CUENTA });
        await adoptarBloqSinCuenta();
        await guardarBloq();
        throw new Aplazar('cuenta-vista');
      }
      pausarSuave('No veo la cuenta de Google de esta pestaña («Cuenta de Google» en Flow): no mando nada. Mirá Flow y tocá Seguir', 'sin_cuenta');
      throw new Aplazar('sin-cuenta');
    }
    if (fueraDeLista(CUENTA)) { pausaFueraDeLista(CUENTA); throw new Aplazar('cuenta-fuera'); }   // (0.7.2.17 A1)
    let c = CTAS[CUENTA] || {};
    // (0.7.2.13 BAJA 4) el saldo sin leer frena UNA vez por cuenta y corrida (la mano o la pausa); tras el Seguir se manda igual sin
    // leerlo (créditos insuficientes es un freno de cuenta: lo dice Flow). Se reintenta leer cada 5 min, sin frenar.
    // saldo_sin_leer_sigue: false = como antes (frena cada vez)
    const sigue = V.saldo_sin_leer_sigue !== false;
    const av = saldoAvisado.get(CUENTA);
    const puede = () => sigue && saldoAvisado.has(CUENTA) && !alarma && !parar;
    if (c.saldo == null && av && puede() && Date.now() - av.ms < 5 * 60e3) return seguirSinSaldo();
    if (c.saldo == null || (costo > 0 && (saldoViejo(c) || (c.estimado && c.saldo < releerFactor() * costo)))) c = (await leerSaldo('antes de mandar ' + item.id)) || {};
    if (c.saldo == null && av && puede()) { av.ms = Date.now(); return seguirSinSaldo(); }
    if (c.saldo == null && saldoSinBarra && CUENTA && !alarma && !parar) {   // (H5) ni subiendo la página aparece el círculo de la cuenta
      await pedirMano('No veo «Información de la cuenta» de Flow (el círculo con tu foto, arriba a la derecha) ni subiendo la página: subí Flow hasta arriba para que se vea y tocá Seguir');
      if (sigue) saldoAvisado.set(CUENTA, { ms: Date.now(), dicho: false });
      c = (await leerSaldo('tras tu Seguir')) || {};
      if (c.saldo == null && puede()) return seguirSinSaldo();
    }
    if (c.saldo == null) {
      if (sigue) saldoAvisado.set(CUENTA, { ms: 0, dicho: false });   // ms 0: tras el Seguir se relee UNA vez
      pausarSuave('Saldo sin leer en ' + CF.usuario(CUENTA) + ': ' + (sigue ? 'frené. Mirá el panel de la cuenta en Flow y tocá Seguir: mando igual, sin leerlo (si no alcanza, Flow lo dice y ahí paro)' : 'no mando nada en esta cuenta. Mirá el panel de la cuenta en Flow y tocá Seguir'), 'saldo');
      throw new Aplazar('saldo-sin-leer');
    }
    if (c.saldo >= costo) return true;
    rotar = { motivo: 'saldo', costo, tipo, id: item.id };   // (0.7.2 T3) + el motivo (cambiarCuenta: 'saldo' | 'limite')
    // (revisión T1-T3 #1) con actividad inusual no se cambia de cuenta (plan / cambiarCuenta): el renglón no lo promete
    await log('💳 ' + CF.usuario(CUENTA) + ': ' + c.saldo + ' ' + (c.unidad || unidadCosto) + (c.estimado ? ' (estimado)' : '') + ' y ' + item.id
      + (minimo ? ' cuesta al menos ' + costo + ' (lo más barato que medí en esta cuenta)' : ' cuesta ' + costo) + ': '
      + (inusualVivo() ? 'con actividad inusual no cambio de cuenta (sigue el bloqueo; el cambio, cuando se destrabe)' : 'cambio de cuenta apenas no quede nada en vuelo'));
    throw new Rotar('saldo');
  }
  async function descontar(costo) {   // tras el clic: lectura − costo (se relee cuando hace falta: alcanza)
    if (!CUENTA || !costo) return;
    const c = CTAS[CUENTA] || {};
    if (c.saldo == null) return;
    await setCuenta(CUENTA, { saldo: Math.max(0, c.saldo - costo), estimado: true });
  }
  // PUNTO LIMPIO: nada preparándose, nada en vuelo (ni dudoso, ni por bajar o elegir), ninguna sonda, ninguna subida
  function limpio() {
    if (enEnvio || mano || ocupadoEn || navegando) return false;
    const ga = gruposActivos();
    if (ga.some((a) => a.g.clic && !a.g.llegada) || ga.some((a) => !parado(a.p))) return false;
    if (PENDIENTES_SONDA.some((x) => !x.hecho && !x.sinBoton)) return false;
    return !(PROG._subida && PROG._subida.subiendo);
  }
  // ?hl=es: Flow no está en es y la dirección NO trae hl → UNA recarga con hl=es (una por carga de la página). Si la dirección
  // YA trae hl=es y Flow sigue sin es, Google lo ignora en ESA cuenta (/u/N/): queda anotada para la pestaña (sessionStorage
  // sobrevive a las recargas) y se sigue con los sustitutos es-419, sin recargar más ahí. Se anota sólo el FRACASO:
  // - (prueba real 05-11, §13 7a) antes era UNA por pestaña: Leandro pasó A MANO a otra cuenta (selector de Google, sin hl) y
  //   decía «Google ignoró hl» sin haberlo probado ahí;
  // - (prueba real 05-11, §13 paso 6) después se anotaba la cuenta como PROBADA al irse: abrir y cerrar una tarjeta o la galería
  //   le SACA hl a la dirección (sin recargar: sigue en es), un F5 vuelve sin hl en es-419 y decía «Google ignoró hl» sin
  //   recargar (kojicobeauty /u/3/, 05:56). Ahora hl perdido = otra recarga.
  // El cambio de cuenta de la extensión (CF.urlFlow, siempre con hl) no suma recargas: la dirección nueva ya trae hl
  let navegando = false;
  let hlDicho = false;
  const HL_MEM = new Set();   // las cuentas con recarga hl pedida en ESTA carga: si la página no se fue, no se reintenta
  const hlClave = (u) => 'u' + nDeUrl(u);
  const hlEnUrl = () => { try { return new URL(location.href).searchParams.get('hl') === 'es'; } catch (e) { return false; } };
  const hlIgnoran = () => { try { return String(sessionStorage.getItem('colaFlowHlNo') || '').split(',').filter((x) => /^u\d+$/.test(x)); } catch (e) { return []; } };
  const hlIgnorado = () => { const k = hlClave(), m = hlIgnoran(); if (m.includes(k)) return; try { sessionStorage.setItem('colaFlowHlNo', m.concat(k).join(',')); } catch (e) { /* una vez por carga */ } };
  const marcarHl = (url) => { HL_MEM.add(hlClave(url)); };
  function pasoHl() {
    if (X.forzar_hl === false || esEs()) return null;
    const conHl = hlEnUrl();
    if (conHl || HL_MEM.has(hlClave()) || hlIgnoran().includes(hlClave())) {
      if (conHl) hlIgnorado();   // con hl=es en la dirección y sin es: eso sí es Google ignorándolo, en esta cuenta
      if (!hlDicho) { hlDicho = true; log('🌐 Google ignoró hl (lang «' + (lang() || '(sin lang)') + '»): sigo con los sustitutos es-419, sin recargar más').catch(() => {}); }
      return null;
    }
    return limpio() ? { que: 'hl', fn: () => navegar({ motivo: 'hl' }, CF.urlFlow({ base: location.href })) } : null;
  }
  // (0.7.1 ronda 3, hallazgo 1) una PAUSA o un FRENAR que llega mientras la corrida cambia de página (?hl=es, otra cuenta, volver)
  // NO se pierde: queda guardada en storage (`ordenNav` {tipo, origen, tab, ms, nav, url}) y la página nueva la RESPETA (iniciar,
  // retomarNav, arrancar y principal no arrancan; nada escribe «corriendo» encima). `url` = la página donde ya se aplicó: ahí Seguir
  // retoma ESE cambio de página (retomarNav). `previa` = lo que esta página estaba retomando cuando se pidió (si no llega a irse)
  const MSG_PAUSA = 'En pausa (pedida): no mando nada nuevo; lo que ya genera termina y se baja';
  const SOLO_PANEL_PAUSA = CF.SOLO_PANEL_PAUSA;   // (0.7.2 T1) en comun.js: el panel la reconoce (la pausa que pidió Leandro no lleva cartel)
  const txtNav = (nav) => (!nav ? 'navegar' : nav.motivo === 'hl' ? '?hl=es' : nav.motivo === 'cuenta' ? 'pasar a ' + CF.usuario(nav.email)
    : nav.motivo === 'proyecto' ? 'entrar a «' + MARCA() + '»' : 'volver');   // (0.7.2 T7) + 'proyecto'
  const decirOrdenNav = (o) => (o.tipo === 'frenar' ? '⏹ Frenar pedido' : '⏸ Pausa pedida') + ' durante el cambio de página (' + txtNav(o.nav) + '): no arranco en esta página' + (o.tipo === 'frenar' ? '' : ' · Seguir retoma');
  async function navFresca() {
    const n = await leer('navegacion');
    return n && TAB && n.tab === TAB && Date.now() - (n.ms || 0) <= 60e3 ? n : null;
  }
  async function ordenNavDe() {
    const o = await leer('ordenNav');
    return o && TAB && o.tab === TAB ? o : null;
  }
  // DENTRO de enSerie (storage directo, sin setRun/log): escribe el estado que pidió la orden (pausa —con soloPanel si es del
  // panel— o frenado) y, si es ESTA página (aqui), anota dónde se aplicó. true = es la primera vez que se aplica en esta página
  async function aplicarOrdenNav(o, aqui) {
    const frena = o.tipo === 'frenar';
    const nuevo = !(aqui && o.url === location.href);
    const run = (await leer('run')) || {};
    await S.set({
      ordenNav: aqui ? { ...o, url: location.href } : o,
      run: { ...run, estado: frena ? 'frenado' : 'pausa', msg: frena ? '' : MSG_PAUSA + ' · la pediste durante el cambio de página (' + txtNav(o.nav) + '): Seguir retoma',
        mano: false, cartel: null, ...(aqui && TAB ? { tabId: TAB, vivo: Date.now() } : {}), ...(!frena && o.origen === 'panel' ? { soloPanel: SOLO_PANEL_PAUSA } : {}) },
    });
    return nuevo;
  }
  // ¿llegó una Pausa / Frenar durante el cambio de página? → se aplica acá y NO se arranca (en serie con orden()). alAplicar corre
  // dentro de la serie (principal: corriendo = false, así la orden que llegue después la ve sin corrida)
  const porOrdenNav = (alAplicar) => enSerie(async () => {
    const o = await ordenNavDe();
    if (!o) return false;
    if (alAplicar) alAplicar();
    RETOMAR = null;
    if (await aplicarOrdenNav(o, true)) await anotar(decirOrdenNav(o));
    return true;
  });
  // la orden guardada mientras me iba, y NO me fui: con la corrida viva vale en memoria (como siempre); sin corrida (retomarNav)
  // queda en ESTA página, con lo que se estaba retomando (Seguir lo retoma)
  async function ordenSinIrme(o) {
    if (!corriendo) { await S.set({ ordenNav: { ...o, nav: o.previa || o.nav || null, previa: null, url: location.href } }); return; }
    await S.remove('ordenNav');
    if (pausa || parar) return;
    if (o.tipo === 'frenar') { frenar('Frenada'); return; }
    pausa = { auto: false, motivo: MSG_PAUSA, soloPanel: o.origen === 'panel' };
    setRun({ estado: 'pausa', msg: MSG_PAUSA, cartel: null, ...(o.origen === 'panel' ? { soloPanel: SOLO_PANEL_PAUSA } : {}) });
  }
  // a otra dirección de Flow por el SW (chrome.tabs.update de ESTA pestaña). La marca en storage le dice a la página nueva que
  // fuimos nosotros (iniciar → retomarNav). Si en 20 s la página no se fue, pausa
  async function navegar(marca, url) {
    if (alarma || (await leer('frenoCuenta'))) throw new Stop((alarma && alarma.motivo) || 'freno de cuenta puesto: no cambio de página');
    if (/@|%40/i.test(url)) throw new Stop('la dirección de Flow traía un email: no navego');
    navegando = true;   // (ronda 3, hallazgo 1) desde ACÁ una Pausa / Frenar se guarda para la página nueva (ordenPausaFrenar)
    await S.set({ navegacion: { ...marca, tab: TAB, ms: Date.now(), url } });
    await log('↻ ' + (marca.motivo === 'hl' ? 'recargo con ?hl=es (Flow en lang «' + (lang() || '(sin lang)') + '»)'
      : marca.motivo === 'cuenta' ? 'paso a la cuenta ' + CF.usuario(marca.email) + ' (/u/' + marca.n + '/)'
      : marca.motivo === 'proyecto' ? (marca.id ? 'voy al proyecto de ' + CF.usuario(marca.email) + ' (…' + marca.id.slice(-12) + ')' : 'voy a la lista de proyectos de ' + CF.usuario(marca.email) + ' (para entrar a «' + MARCA() + '»)')
      : 'vuelvo a ' + CF.usuario(marca.email)));
    // (0.7.1 ronda 3, hallazgo 1) JUSTO antes de irse (el log de arriba va en serie: toda orden anterior ya se aplicó): una Pausa /
    // Frenar de la corrida viva, o una guardada → no se va
    const o = await ordenNavDe();
    if ((corriendo && (pausa || parar)) || o) {
      navegando = false;
      await S.remove('navegacion');
      if (o) await ordenSinIrme(o);
      await log('· no ' + (marca.motivo === 'hl' ? 'recargo con ?hl=es' : 'cambio de página') + ': ' + ((corriendo && parar) || (o && o.tipo === 'frenar') ? 'frenaste' : 'pausaste') + ' antes de que me fuera');
      throw new Aplazar('navegar');
    }
    marcarHl(url);   // sólo en ESTA carga: si la página no se va, no se reintenta acá (la página nueva decide por su dirección, que trae hl)
    const r = await bg({ type: 'navegar', url });
    if (r.ok) await raw(20e3);   // la página se va: este content script termina acá
    navegando = false;
    await S.remove('navegacion');
    const o2 = await ordenNavDe();   // (ronda 3) la orden que llegó mientras esperaba irme (y no me fui)
    if (o2) await ordenSinIrme(o2);
    const motivo = r.ok ? 'Pedí ir a otra página de Flow (' + marca.motivo + ') y la pestaña no se fue: mirá Flow y tocá Seguir' : 'No pude ir a otra página de Flow (' + marca.motivo + '): ' + r.error;
    if (!(o2 && o2.tipo === 'frenar' && !corriendo)) pausarSuave(motivo, 'nav');
    throw new Aplazar('navegar');
  }
  // la próxima cuenta (en el orden de cfg.cuentas, después de `de`) que PUEDE pagar: ni «no está en el perfil», ni saldo fresco corto
  // (0.7.2 T3, BRIEF §2.7) tipo: saltea las cuentas «en límite» de ese tipo (limite_general[tipo].hasta > ahora)
  function candidata(costo, de, excluir, tipo) {
    const L = CFG.cuentas;
    const i0 = L.indexOf(de);
    const orden0 = i0 < 0 ? L : [...L.slice(i0 + 1), ...L.slice(0, i0)];
    // (0.7.2 T8, §2.9) para videos, las Ultra primero (el LP a 0 créditos); cada grupo, en el orden de siempre. El saldo leído de
    // una Ultra la sigue frenando como a cualquiera (sin excepción: no se arma un ida y vuelta si su LP deja de estar)
    const orden = tipo === 'video' ? [...orden0.filter(esUltra), ...orden0.filter((e) => !esUltra(e))] : orden0;
    for (const e of orden) {
      if (e === de || (excluir || []).includes(e)) continue;
      const c = CTAS[e] || {};
      if (c.no_esta) continue;
      if (tipo && enLimiteCuenta(e, tipo)) continue;
      if (tipo && tipoK(tipo) === 'imagen' && modelosTodos(e)) continue;   // (0.7.2 T4) también con limite_modelo_todos = "pausa"
      if (c.saldo != null && !saldoViejo(c) && c.saldo < costo) continue;
      if (c.saldo == null && c.ms_sin_leer && Date.now() - c.ms_sin_leer < 15 * 60e3) continue;
      return e;
    }
    return null;
  }
  // /u/N/ a probar para un email: la pista (lo último visto) primero y después 0..(cuentas − 1), tope 9. Siempre se confirma
  // (0.7.1 parte B) qué /u/N/ probar: su pista primero, después las N donde no se vio OTRA cuenta y, AL FINAL, las de otra (no se
  // descartan: si Leandro cambia el orden de las sesiones en Chrome, las pistas guardadas quedan viejas). Una navegación menos
  // por cambio en lo común (cada /u/N/ es una carga de Flow); siempre se confirma por el email
  function siguienteN(email, probados) {
    const pista = (CTAS[email] || {}).n;
    // (0.7.2 T3, #11 sin respuesta: recomendación) hasta /u/max(u_max, cuentas − 1)/: las sesiones de Chrome pueden ser más que cfg.cuentas
    const max = Math.min(9, Math.max(Number.isFinite(V.u_max) ? V.u_max : 5, CFG.cuentas.length - 1));
    const todas = Array.from({ length: max + 1 }, (_, i) => i);
    const deOtra = new Set(Object.entries(CTAS).filter(([e, c]) => e !== email && c && Number.isInteger(c.n)).map(([, c]) => c.n));
    const lista = [...(Number.isInteger(pista) && pista <= 9 ? [pista] : []), ...todas.filter((n) => !deOtra.has(n)), ...todas.filter((n) => deOtra.has(n))];
    return lista.find((n) => !probados.includes(n)) ?? null;
  }
  function urlCuenta(email, n) {
    const p = (CFG.proyectos || {})[email] || null;
    return CF.urlFlow({ base: location.href, n, proyecto: p, inicio: !p });
  }
  async function irACuenta(email, costo, de, volver, excluir) {
    const n = siguienteN(email, []);
    await navegar({ motivo: 'cuenta', email, n, probados: [n], de, volver, costo, excluir: excluir || [] }, urlCuenta(email, n));
  }
  function sinCreditos() {
    const ren = primeraRenovacion();
    pausarSuave('Sin créditos en ninguna cuenta' + (ren ? ' · la primera se renueva a las ' + ren.renueva + ' (' + CF.usuario(ren.email) + ')' : '')
      + ': no mando nada más (no sigo sola; tocá Seguir cuando se renueve)', 'creditos');
  }
  // plan() → en un punto limpio. Antes, la imagen de lo que va a salir en OTRA cuenta baja a disco (se sube allá)
  // (0.7.2 T3) rotar.motivo: 'saldo' (no paga lo que sigue) | 'limite' (la máquina BLOQUEO: esta cuenta quedó «en límite» de un tipo)
  // | (T4) 'modelos' (los Nano Banana, todos con su límite diario acá, con limite_modelo_todos = "rotar").
  // §12.12: si una imagen elegida de un video pendiente NO quedó en disco, PAUSA acá (en la cuenta de ORIGEN, donde la tarjeta
  // todavía se puede buscar) en vez de rotar y descubrirlo allá
  async function cambiarCuenta() {
    // (0.7.2.17 A1) desde una cuenta FUERA de la lista no se rota a ninguna: la misma pausa de alcanza (nunca cambia de cuenta sola)
    if (fueraDeLista(CUENTA)) { pausaFueraDeLista(CUENTA); await dormir(1000); return; }
    const r = rotar;
    // (0.7.2 T3, revisión T1-T3 #1) el inusual NUNCA rota (tampoco por saldo): `rotar` queda puesto para cuando se destrabe
    // (revisión T1-T3 #1) defensa: plan() no llega acá con el inusual vivo; si llegara, hace lo mismo que plan() (el bloqueo avanza
    // sin sonda) y no gira en vacío (un renglón por minuto, 1 s de espera por vuelta)
    if (inusualVivo()) {
      const Bi = BLOQ.get(claveBloq('inusual'));
      if (Bi && estadoB(Bi) === 'listo') avanzarBloq(Bi, 'no hay saldo para la sonda y con actividad inusual no cambio de cuenta');
      if (!(cambiarCuenta.dicho > Date.now() - 60e3)) { cambiarCuenta.dicho = Date.now(); await log('⚠ con actividad inusual en ' + CF.usuario(CUENTA || '?') + ' no cambio de cuenta: sigue el bloqueo (el cambio queda para cuando se destrabe)'); }
      await dormir(1000);
      return;
    }
    const sig = candidata(r.costo, CUENTA, [], r.tipo);
    // (0.7.2.14 G) tras un inusual con el FRENO TOTAL (esta corrida o las últimas inusual_cuenta_olvido_s): NINGÚN cambio de cuenta solo.
    // Pausa (0.7.2.15: ya no sólo panel); un Seguir autoriza UN cambio: el de Leandro en el panel o el de Claude por el puente (que le
    // avisa antes). Sin cuenta a la que pasar, como siempre
    if (sig && INU_RUN && inuFreno()) {
      const cuando = String(INU_RUN.t || '').slice(11, 16) || '?';
      if (!INU_RUN.permiso) {
        const por = r.motivo === 'saldo' ? 'el saldo de ' + CF.usuario(CUENTA || '?') + ' no alcanza' : r.motivo === 'modelos' ? 'los Nano Banana tienen su límite diario acá' : 'límite de ' + tipoTxt(r.tipo) + ' en ' + CF.usuario(CUENTA || '?');
        const m = 'Tras la actividad inusual de las ' + cuando + ' en ' + CF.usuario(INU_RUN.cuenta || '?') + ' no cambio de cuenta sola (' + por + '): tocá Seguir en el panel para pasar a ' + CF.usuario(sig) + ' (o Frenar; también puede seguir Claude, avisándote antes)';
        const ya = pausa && pausa.inuCuenta;
        pausarSuave(m, 'inusual', false);
        if (pausa) pausa.inuCuenta = true;
        if (INU_RUN.espera !== 'cuenta') { INU_RUN.espera = 'cuenta'; await guardarInu(); }
        // la pausa ya no es sólo panel (pausarSuave no avisa): el aviso va acá, UNA vez por pausa
        if (!ya) bg({ type: 'avisar', clave: 'inusual-cuenta', titulo: 'Cola Flow: no cambio de cuenta sola', texto: m });
        return;   // rotar sigue puesto: el Seguir da el permiso y la próxima vuelta rota
      }
      const de = INU_RUN.permiso === 'puente' ? 'el Seguir de Claude (puente)' : 'tu Seguir del panel';
      INU_RUN.permiso = false;   // un Seguir = UN cambio de cuenta
      await guardarInu();
      await log('· paso a ' + CF.usuario(sig) + ' con ' + de + ' (tras la actividad inusual de las ' + cuando + ' no cambio de cuenta sola)');
    }
    if (!sig) {
      rotar = null;
      if (r.motivo === 'modelos') { await modelosAgotados(true); return; }   // (0.7.2 T4) los Nano Banana sin otra cuenta: pausa
      if (r.motivo === 'limite') { await log('⏳ ya no hay otra cuenta con saldo y sin límite de ' + tipoTxt(r.tipo) + ': me quedo en ' + CF.usuario(CUENTA) + ' (espera a que venza su límite)'); return; }
      sinCreditos();
      return;
    }
    const faltan = await imagenesADisco();
    if (faltan.length) {
      pausarSuave('Voy a pasar a ' + CF.usuario(sig) + ' y no tengo en disco la imagen elegida de ' + faltan.join(', ') + ': bajala (o elegí otra) y tocá Seguir', 'imagen_disco');
      return;   // rotar sigue puesto: el Seguir vuelve a intentarlo (y si la imagen ya está en disco, rota)
    }
    rotar = null;
    await guardarBloq();
    await irACuenta(sig, r.costo, CUENTA, CF.urlFlow({ base: location.href }));
  }
  // de qué ítem es la imagen que lleva un video: la ❤ propia (B-ROLL) o la de su imagen (A-ROLL); el UGC sale del panel (subirSujeto)
  const fuenteImg = (it) => (it.tipo === 'video_broll' ? it.id : it.tipo === 'video_aroll' && it.origen !== 'ugc' ? (it.depende_de || [])[0] || null : null);
  async function imagenesADisco() {
    const P = (await leer('prog')) || {};
    const hechas = new Set();
    for (const it of ITEMS) {
      const src = fuenteImg(it);
      const p = P[it.id] || {};
      if (!src || hechas.has(src) || p.g_vid || CF.SALTEAR.includes(p.estado)) continue;
      hechas.add(src);
      const ps = P[src] || {};
      const el = elegidaDe(ps);   // (0.7.2.13) o la que quedó en Flow (en_flow.elegida, repuesta del manifiesto)
      if (!el || (ps.img_disco && ps.img_disco.archivo)) continue;
      const o = buscarTarjeta(el);
      if (!o) { await log('⚠ ' + it.id + ': no veo su imagen (' + src + ') para llevarla a la otra cuenta'); continue; }   // (0.7.2 T3) → queda en «faltan» (§12.12)
      const nombre = 'COLA-FLOW/_entre-cuentas/' + src + '.png';
      await blando(bajar(o, nombre, true, async (arch) => {
        await setProg(src, { img_disco: { archivo: arch, proyecto: idProyecto(), cuenta: CUENTA, t: hora() } });
        await log('· ' + src + ': su imagen bajó a ' + arch + ' (para subirla en la otra cuenta)');
      }));
    }
    // (0.7.2 T3, §12.12) → las imágenes elegidas (de videos por mandar) que siguen SIN archivo en disco
    const P2 = (await leer('prog')) || {};
    return [...hechas].filter((src) => { const ps = P2[src] || {}; return elegidaDe(ps) && !(ps.img_disco && ps.img_disco.archivo); });
  }
  // la imagen del video vive en el proyecto de OTRA cuenta: se sube a éste desde el disco (una vez por proyecto) por el camino
  // de «subir» (soltarYEsperar, como subirProducto). Sin archivo en disco → como siempre (ponerImagen la busca y, si no, pide la mano)
  async function imagenDeOtraCuenta(item, ref) {
    const src = fuenteImg(item);
    if (!src) return ref;
    const p = await prog(src);
    const d = p.img_disco;
    // (0.7.1 ronda 3, hallazgo 3) la imagen elegida se generó en el proyecto de OTRA cuenta y no está en disco: NO se busca por título
    // acá (podría calzar una ajena y el video saldría con una imagen que Leandro no eligió) → pausa, sin enviar
    const donde = p.proyecto_imagen || (p.g_img && p.g_img.proyecto) || null;
    if ((!d || !d.archivo) && donde && idProyecto() && donde !== idProyecto()) {
      pausarSuave('no tengo en disco la imagen elegida de ' + src + (src !== item.id ? ' (para ' + item.id + ')' : '') + ': se generó en otra cuenta y no la busco por título en este proyecto; no mando su video. Resolvelo vos y tocá Seguir', 'imagen_disco');
      throw new Aplazar('imagen-disco');
    }
    if (!d || !d.archivo || d.proyecto === idProyecto()) return ref;
    const ya = (p.img_subida || {})[idProyecto()];
    if (ya && ya.key) return ya;   // (nada de buscarla por título acá: en otro proyecto podría calzar una ajena)
    if (imagenEnVuelo()) throw new Aplazar('subida');   // una imagen nuestra generándose se confundiría con la subida (como subirProducto)
    const a = await bg({ type: 'archivo', ruta: d.archivo });
    if (!a.ok) throw new Error('No pude traer ' + d.archivo + ' para subirla a este proyecto: ' + a.error);
    ocupadoEn = 'subiendo la imagen de ' + src;
    let r;
    try { r = await soltarYEsperar({ nombre: src + (/\.[a-z0-9]+$/i.exec(a.nombre || '') || ['.png'])[0], mime: a.mime, b64: a.b64 }, { corrida: true, nombre: src }); } finally { ocupadoEn = ''; }
    if (r.error) throw new Error('No pude subir la imagen de ' + src + ' a este proyecto (' + r.error + ')');
    const nuevo = { key: r.t.key, srcH: r.t.srcH, titulo: tituloTarjeta(r.t.tile) || src, como: 'subida' };
    await setProg(src, { img_subida: { ...(p.img_subida || {}), [idProyecto()]: nuevo } });
    await log('· ' + src + ': subí su imagen (generada en ' + CF.usuario(d.cuenta) + ') a este proyecto, antes del video');
    return nuevo;
  }
  // la cuenta de la pestaña adopta el proyecto abierto si no tenía uno anotado (uno por cuenta). (0.7.2 T7) Pisa el «nunca se
  // crean proyectos» de la 0.7.1: sin anotado ni ninguno «MentraLabs» en la lista, entrarProyectoMarca lo crea y lo adopta acá
  // (29-11, HERRAMIENTA Chiara) el proyecto propio de la LISTA cargada (cola.proyecto, CF.proyectoLista) o null. Con él, la lista corre
  // SÓLO ahí (rutaProyecto) y la cuenta NO lo adopta: su anotado («Mentra Labs») sigue para las listas de siempre
  async function proyectoDeLista() {
    const c = await leer('cola');
    return (c && CF.proyectoLista(c.proyecto)) || null;
  }
  async function adoptarProyecto(forzar) {
    if (await proyectoDeLista()) return;   // (29-11 Chiara) el proyecto de una lista no pisa el de la cuenta
    const id = idProyecto();
    const antes = (CFG.proyectos || {})[CUENTA];
    if (!CUENTA || !id || antes === id || (antes && !forzar)) return;
    await enSerie(async () => {
      const c = (await leer('cfg')) || {};
      c.proyectos = { ...(c.proyectos || {}), [CUENTA]: id };
      await S.set({ cfg: c });
      CFG.proyectos = c.proyectos;
    });
    await log('📁 proyecto de ' + CF.usuario(CUENTA) + ': …' + id.slice(-12));
  }
  // ------------------------------------------------------------------ (0.7.2 T7, BRIEF §2.8) el proyecto «MentraLabs» de cada cuenta
  // Cada cuenta trabaja en SU proyecto «MentraLabs» (v2.proyecto_marca). Empezar/Seguir en la página de INICIO de Flow (la lista de
  // proyectos), o un cambio de cuenta que cae en el inicio (la cuenta sin proyecto anotado): el ANOTADO primero; si no hay, se busca
  // en la lista el título EXACTO «MentraLabs» (normalizado: ni «MentraLabs 2» ni «Mentra») → 1 = se entra · 2 o más = pausa (no
  // elijo) · 0 = se crea con «Nuevo proyecto» y se le pone el nombre (clic real + escribir + Enter por el depurador). La marca
  // `creandoProyecto` {cuenta, t, ms, ids, id} queda en storage desde ANTES del clic en «Nuevo proyecto» hasta que el proyecto tiene
  // su nombre (ids = las tarjetas que había al clic; id = el proyecto que se abrió). Con la marca puesta no se crea otro mientras el
  // creado pueda estar en la lista (pausa: renombrarlo). (revisión M2) Si el creado ya no está y no apareció ninguna tarjeta nueva
  // (lo borraron, o el clic no creó nada), se borra la marca y se crea de nuevo; y la marca VENCE a los v2.proyecto_creando_s (15 min).
  // Empezar en un proyecto que NO es el anotado de la cuenta: si su título no es «MentraLabs», al anotado (o a la lista). Sin título
  // legible, como la 0.7.1 (trabaja en el abierto y lo adopta). Todo SIN VERIFICAR contra la Flow real (ext.proyecto)
  const XP = () => X.proyecto || {};
  const MARCA = () => String(V.proyecto_marca || 'Mentra Labs');   // (0.7.2.17 A2) antes «MentraLabs» (sin el espacio es OTRO proyecto)
  const esMarca = (t) => t != null && norm(String(t)) === norm(MARCA());
  function esInicioFlow() {
    if (location.origin !== 'https://flow.google.com') return false;
    return conSust(XP(), 'home_ruta_regex', '^/(u/\\d+/?)?$').some((r) => rx(r).test(location.pathname));
  }
  const idDeHref = (h) => (/\/project\/([0-9a-f-]{36})/.exec(String(h || '')) || [])[1] || null;
  // el título de una tarjeta de la lista: su elemento de título (ext.proyecto.titulo_css) o su aria-label / title. null = no se lee.
  // (0.7.2.18, Flow REAL 13-11, leaaroldan es) el <a> de la tarjeta es un overlay «Abrir proyecto» SIN texto y el nombre va en un
  // elemento HERMANO, junto a los botones «Editar título del proyecto» / «Eliminar proyecto» (íconos). La 0.7.2.17 leía «Abrir
  // proyecto» en las 21 tarjetas y pausaba sin «Mentra Labs». Ahora: el aria-label genérico (ext.proyecto.abrir_textos) no cuenta, y
  // se sube nivel por nivel desde el <a> (hasta 4, sin llegar a la raíz de la lista ni a un nivel con OTRO proyecto) buscando el
  // título (titulo_css, y si no el 1.er texto propio visible) FUERA de enlaces, botones e íconos
  const enControl = (e, tope) => {
    for (let x = e; x && x !== tope; x = x.parentElement) {
      if (x.matches('a, button, [role=button], [role=menuitem], [aria-hidden="true"], svg, i')) return true;
      if (/icon|symbol/i.test(typeof x.className === 'string' ? x.className : '')) return true;
    }
    return false;
  };
  const textoPropio = (e) => Array.from(e.childNodes).filter((n) => n.nodeType === 3).map((n) => n.nodeValue).join(' ').replace(/\s+/g, ' ').trim();
  // el texto de `x` SIN lo que está dentro de botones / enlaces / íconos (16:39 Flow real: «Mentra Labs edit», el lápiz va adentro)
  const textoSinControles = (x) => {
    const partes = [];
    const w = document.createTreeWalker(x, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) if (n.parentElement && !enControl(n.parentElement, x.parentElement)) partes.push(n.nodeValue);
    return partes.join(' ').replace(/\s+/g, ' ').trim();
  };
  function tituloDeTarjeta(el, raiz, id) {
    for (const s of conSust(XP(), 'titulo_css', '[class*=title], [class*=Title], h2, h3')) {
      const t = qsa(s, el).map((e) => txt(e)).find(Boolean);
      if (t) return t;
    }
    const abrir = (Array.isArray(XP().abrir_textos) && XP().abrir_textos.length ? XP().abrir_textos : ['Abrir proyecto', 'Open project']).map((t) => norm(t));
    const aria = (el.getAttribute('aria-label') || el.getAttribute('title') || '').trim();
    if (aria && !abrir.includes(norm(aria))) return aria;
    let e = el.parentElement;
    for (let k = 0; k < 4 && e && e !== raiz && e !== document.body; k++, e = e.parentElement) {
      if (qsa('a[href*="/project/"]', e).some((a) => { const o = idDeHref(a.getAttribute('href')); return o && o !== id; })) break;
      for (const s of conSust(XP(), 'titulo_css', '[class*=title], [class*=Title], h2, h3')) {
        const t = qsa(s, e).filter((x) => vis(x) && !enControl(x, e)).map(textoSinControles).find(Boolean);
        if (t) return t;
      }
      const p = qsa('*', e).filter((x) => vis(x) && !enControl(x, e)).map(textoPropio).find(Boolean);
      if (p) return p;
    }
    return null;
  }
  // las tarjetas de la lista de proyectos: [{el, id, titulo}] (las que tienen el id en su enlace) · null = no veo la lista
  function tarjetasProyecto() {
    const raiz = buscarCss('ext.proyecto.lista_css', conSust(XP(), 'lista_css', 'main'), () => true);
    if (!raiz) return null;
    const vistos = new Set();
    const out = [];
    for (const s of conSust(XP(), 'tarjeta_css', 'a[href*="/project/"]')) {
      for (const el of qsa(s, raiz)) {
        if (!vis(el)) continue;
        const a = el.matches('a[href]') ? el : el.closest('a[href]') || el.querySelector('a[href*="/project/"]');
        const id = idDeHref(a && a.getAttribute('href'));
        if (!id || vistos.has(id)) continue;
        vistos.add(id);
        out.push({ el, id, titulo: tituloDeTarjeta(el, raiz, id) });
      }
      if (out.length) break;
    }
    return out;
  }
  // el botón «Nuevo proyecto» (ext.proyecto.nuevo_textos, por aria-label o texto; con o sin el ícono delante), fuera de las tarjetas
  function botonNuevo() {
    const textos = (Array.isArray(XP().nuevo_textos) && XP().nuevo_textos.length ? XP().nuevo_textos : ['Nuevo proyecto', 'New project']).map((t) => norm(t));
    return qsa('button, a, [role=button]').find((b) => {
      if (!vis(b) || prohibido(b)) return false;
      const a = b.closest('a[href]');
      if (a && idDeHref(a.getAttribute('href'))) return false;
      const t = norm(b.getAttribute('aria-label') || txt(b));
      return textos.some((x) => t === x || t.endsWith(' ' + x));
    }) || null;
  }
  // la caja del NOMBRE del proyecto abierto (FLOW-MAPA 26-10: input «Texto editable» + Enter). Fuera de la caja del prompt, de los
  // diálogos y menús. Dos que calzan = no adivino (null)
  function tituloInput() {
    const caja = cajaPrompt();
    const l = conSust(XP(), 'titulo_input_css', 'input[type=text][aria-label="Texto editable"]');
    for (let k = 0; k < l.length; k++) {
      const c = qsa(l[k]).filter((e) => vis(e) && !(caja && caja.contains(e)) && !e.closest('[role=dialog],[role=menu],[role=listbox],[data-cola-flow]'));
      if (c.length === 1) { notaClave('ext.proyecto.titulo_input_css', k); return c[0]; }
      if (c.length > 1) return null;
    }
    return null;
  }
  const tituloProyecto = () => { const i = tituloInput(); return i ? String(i.value || '').trim() : null; };
  // (revisión M2) la marca de la creación a medias de `cuenta` (o null). VENCE a los v2.proyecto_creando_s (15 min desde el clic):
  // vencida se borra, con su línea, y no frena nada (sin vencimiento, un «Proyecto sin título» borrado dejaba cada Seguir en la pausa)
  const creandoS = () => (Number.isFinite(V.proyecto_creando_s) ? V.proyecto_creando_s : 900);
  const venceCreando = (cp) => CF.hora(new Date((Number(cp.ms) || 0) + 1000 * creandoS())).slice(11, 16);
  async function creandoDe(cuenta) {
    const cp = (await leer('creandoProyecto')) || null;
    if (!cp || cp.cuenta !== cuenta) return null;
    if (Date.now() - (Number(cp.ms) || 0) < 1000 * creandoS()) return cp;
    await S.remove('creandoProyecto');
    await log('📁 ' + CF.usuario(cuenta) + ': la creación de «' + MARCA() + '» de las ' + String(cp.t || '').slice(11, 16) + ' venció (más de ' + Math.round(creandoS() / 60) + ' min sin terminar): la doy por perdida; si no hay «' + MARCA() + '», lo creo de nuevo');
    return null;
  }
  // las pausas del camino al proyecto (sin corrida viva): con su cartel, su aviso y el depurador suelto
  async function pausaProyecto(cuenta, msg, corto) {
    navegando = false;
    await setRun({ estado: 'pausa', msg, cuentaPendiente: cuenta, cuenta, tabId: TAB, mano: false, vivo: Date.now(), cartel: cartelDe('proyecto', msg, null, false, corto) });
    await log('PAUSA: ' + msg);
    avisar('proyecto', 'Cola Flow se pausó', msg);
    bg({ type: 'soltar' });
  }
  // en la LISTA de proyectos de `cuenta`: entra a su «MentraLabs», o lo crea. tok = lo que esta página está retomando (RETOMAR): una
  // Pausa / Frenar en el camino lo cambia y no se toca nada más. La lista se lee cuando queda QUIETA (2 s con tarjetas; sin ninguna,
  // recién al agotar proyecto_lista_s, 15 s, y sin cambios los últimos 5 s): una tarjeta sin título legible o una lista que no se
  // asienta = pausa (nunca se crea a ciegas). (revisión M3) Antes, 0 tarjetas quietas 5 s = «no hay MentraLabs»: una lista lenta o
  // perezosa (el botón primero, las tarjetas por un fetch de más de 5 s) creaba un «MentraLabs» repetido, que no tiene vuelta
  async function entrarProyectoMarca(cuenta, como, tok) {
    CUENTA = cuenta;
    urlInicio = '';
    if (!corriendo) parar = null;   // (un Frenar viejo: principal() lo borra igual al arrancar)
    const u = CF.usuario(cuenta);
    const fin = Date.now() + 1000 * (Number.isFinite(V.proyecto_lista_s) ? V.proyecto_lista_s : 15);
    let firma, desde = 0, ts = null, quieta = false, lim = fin;
    while (Date.now() < lim) {
      ts = tarjetasProyecto();
      const f = ts === null ? null : ts.map((x) => x.id + '=' + (x.titulo || '')).join('|') + (botonNuevo() ? '+N' : '');
      if (f !== firma) {
        firma = f; desde = Date.now();
        if (ts && ts.length) lim = Math.max(lim, Math.min(desde + 2500, fin + 5000));   // tarjetas que llegan sobre el tope: 2 s para asentarse
      } else if (f !== null && ts.length && Date.now() - desde >= 2000) { quieta = true; break; }
      await raw(250);
    }
    // (revisión M3) 0 tarjetas: quieta recién al agotar el tope, sin cambios los últimos 5 s (una lista lenta no se da por vacía a los 5 s)
    if (!quieta && ts !== null && !ts.length && Date.now() - desde >= 5000) quieta = true;
    if ((await porOrdenNav()) || RETOMAR !== tok) return;
    if (!quieta || ts === null || ts.some((x) => !x.titulo)) {
      return pausaProyecto(cuenta, 'No encuentro la lista de proyectos de Flow en ' + u + ' (o hay una tarjeta sin nombre a la vista): no entro ni creo «' + MARCA() + '» a ciegas. ¿Cambió Flow? Abrí «' + MARCA() + '» vos y tocá Seguir', 'No veo la lista de proyectos');
    }
    const ex = ts.filter((x) => esMarca(x.titulo));
    if (ex.length > 1) return pausaProyecto(cuenta, 'Hay ' + ex.length + ' proyectos «' + MARCA() + '» en ' + u + ': no elijo uno. Dejá uno solo (o abrí el que va) y tocá Seguir', 'Proyectos repetidos');
    if (ex.length === 1) {
      await log('📁 ' + u + ': entro a «' + MARCA() + '» (…' + ex[0].id.slice(-12) + ')');
      return irAProyecto(ex[0].el, { fase: 'entrar', cuenta, como, id: ex[0].id, tok, que: 'el proyecto «' + MARCA() + '»' });
    }
    // (0.7.2.17 A2, Leandro 13-11: siempre «Mentra Labs», nunca uno nuevo) sin el proyecto en la lista: PAUSA y 0 envíos; NO lo crea.
    // El camino de crear (0.7.2 T7: «Nuevo proyecto» UNA vez, con su nombre) queda detrás de crear_proyecto (selectores-v2.json, false)
    // (0.7.2.18) la pausa nombra los títulos que leyó (hasta 8): si Flow cambia la tarjeta, se ve QUÉ leyó (13-11: 21 × «Abrir proyecto»)
    const leidos = ts.slice(0, 8).map((x) => '«' + x.titulo + '»').join(', ') + (ts.length > 8 ? ' y ' + (ts.length - 8) + ' más' : '');
    if (V.crear_proyecto !== true) return pausaProyecto(cuenta, 'No encuentro el proyecto «' + MARCA() + '» en ' + u + ' (' + ts.length + ' proyecto' + (ts.length === 1 ? '' : 's') + ' en la lista' + (ts.length ? ': ' + leidos : '') + '): no lo creo. Abrilo vos (o crealo con ese nombre) y tocá Seguir', 'Sin «' + MARCA() + '»');
    const cp = await creandoDe(cuenta);
    if (cp) {
      // (revisión M2) ¿está en la lista el que creé (cp.id), o alguna tarjeta que no estaba al clic (cp.ids)?
      const hm = String(cp.t || '').slice(11, 16);
      const mio = cp.id ? ts.find((x) => x.id === cp.id) : null;
      const nuevos = Array.isArray(cp.ids) ? ts.filter((x) => !cp.ids.includes(x.id)) : null;
      const vence = ' (a las ' + venceCreando(cp) + ' esta marca vence y un Seguir lo crea solo)';
      if (mio) return pausaProyecto(cuenta, 'Creé un proyecto en ' + u + ' (…' + cp.id.slice(-12) + ', a las ' + hm + ') y quedó con el nombre «' + mio.titulo + '», no «' + MARCA() + '»: no creo otro. Renombralo «' + MARCA() + '» y tocá Seguir' + vence, 'Proyecto sin nombre');
      if (!nuevos || nuevos.length) return pausaProyecto(cuenta, 'Empecé a crear «' + MARCA() + '» en ' + u + ' (' + hm + ') y no lo encuentro en la lista: no creo otro. Si quedó un «Proyecto sin título», renombralo «' + MARCA() + '»; si no hay ninguno, crealo vos y tocá Seguir' + vence, 'Proyecto a medio crear');
      await S.remove('creandoProyecto');
      await log('📁 ' + u + ': el proyecto que empecé a crear a las ' + hm + (cp.id ? ' (…' + cp.id.slice(-12) + ')' : '') + ' ya no está en la lista (ni ninguno nuevo): creo «' + MARCA() + '» de nuevo');
    }
    const b = botonNuevo();
    if (!b) return pausaProyecto(cuenta, 'No encuentro el botón «Nuevo proyecto» en la lista de proyectos de ' + u + ' (y no hay ningún «' + MARCA() + '»): ¿cambió Flow? Crealo vos y tocá Seguir', 'Sin «Nuevo proyecto»');
    await log('📁 ' + u + ': no tiene «' + MARCA() + '» (' + ts.length + ' proyecto' + (ts.length === 1 ? '' : 's') + ' en la lista): lo creo (0 créditos)');
    return irAProyecto(b, { fase: 'crear', cuenta, como, id: null, tok, que: '«Nuevo proyecto»', ids: ts.map((x) => x.id) });
  }
  // el clic real en la tarjeta (o en «Nuevo proyecto»). La marca `navegacion` va ANTES del clic: si Flow carga una página nueva, el
  // content script nuevo retoma (retomarNav → enProyecto); si cambia sin recargar (SPA), sigue ésta. «Nuevo proyecto»: la marca
  // creandoProyecto se escribe justo antes del clic (antes()) y se borra si el clic no sale (desmarcar())
  async function irAProyecto(el, o) {
    const u = CF.usuario(o.cuenta);
    const a = await bg({ type: 'adjuntar' });
    if (!a.ok) return pausaProyecto(o.cuenta, 'No pude activar el clic real para entrar a «' + MARCA() + '» en ' + u + ': ' + a.error, 'Sin clic real');
    if ((await porOrdenNav()) || RETOMAR !== o.tok) return;
    const crear = o.fase === 'crear';
    const marca = { motivo: 'proyecto', fase: o.fase, email: o.cuenta, como: o.como, id: o.id || null };
    navegando = true;   // desde acá una Pausa / Frenar se guarda para la página nueva (ordenPausaFrenar)
    await S.set({ navegacion: { ...marca, tab: TAB, ms: Date.now(), url: location.href } });
    try {
      await clicReal(el, o.que, {
        ...(crear ? { antes: () => S.set({ creandoProyecto: { cuenta: o.cuenta, t: hora(), ms: Date.now(), ids: o.ids || [] } }), desmarcar: () => S.remove('creandoProyecto') } : {}),
        ultimo: () => { if (RETOMAR !== o.tok) throw new Stop('Pausa / Frenar pedido antes del clic'); },
      });
    } catch (e) {
      navegando = false;
      await S.remove('navegacion');
      if (await porOrdenNav()) return;
      if (e instanceof Stop) { await log('· no toqué ' + o.que + ': ' + e.message); return; }
      return pausaProyecto(o.cuenta, 'No pude tocar ' + o.que + ' en ' + u + ' (' + String((e && e.message) || e).slice(0, 120) + '): mirá Flow y tocá Seguir', 'No pude entrar al proyecto');
    }
    for (let i = 0; i < 80 && !idProyecto(); i++) await raw(250);
    navegando = false;
    await S.remove('navegacion');
    if (!idProyecto()) {
      if (await porOrdenNav()) return;
      return pausaProyecto(o.cuenta, 'Toqué ' + o.que + ' en ' + u + ' y no se abrió ningún proyecto en 20 s: mirá Flow y tocá Seguir', 'No se abrió el proyecto');
    }
    return enProyecto(marca, o.tok);
  }
  // ya en el proyecto (por SPA o en la página nueva): espera la caja del prompt, le pone el nombre si es el recién creado, lo adopta
  // como el proyecto de la cuenta y arranca (como tras un cambio de cuenta: 'cuenta' relee el saldo)
  async function enProyecto(nav, tok) {
    tok = tok || nav;
    const u = CF.usuario(nav.email);
    for (let i = 0; i < 120 && !qsa(SEL.sel.prompt.css).some(vis); i++) await raw(250);
    if ((await porOrdenNav()) || RETOMAR !== tok) return;
    if (!qsa(SEL.sel.prompt.css).some(vis)) return pausaProyecto(nav.email, 'Entré a un proyecto de ' + u + ' y no apareció la caja del prompt en 30 s: mirá Flow y tocá Seguir', 'No cargó el proyecto');
    const id = idProyecto();
    if (nav.fase === 'crear') {
      const cp = (await leer('creandoProyecto')) || null;   // (revisión M2) el proyecto que abrió «Nuevo proyecto»
      if (cp && cp.cuenta === nav.email && id && cp.id !== id) await S.set({ creandoProyecto: { ...cp, id } });
      if (!(await ponerTitulo(nav.email, tok))) return;
    } else if (nav.id && nav.id !== id) {
      return pausaProyecto(nav.email, 'Fui al proyecto …' + nav.id.slice(-12) + ' de ' + u + ' y la pestaña quedó en …' + String(id).slice(-12) + ': mirá Flow y tocá Seguir', 'Otro proyecto');
    }
    CUENTA = nav.email;
    await adoptarProyecto(true);
    if (nav.fase === 'entrar' || nav.fase === 'crear') {
      const cp = (await leer('creandoProyecto')) || null;
      if (cp && cp.cuenta === nav.email) await S.remove('creandoProyecto');
    }
    return arrancar(nav.como === 'cuenta' ? 'cuenta' : 'proyecto');
  }
  // el nombre del proyecto recién creado: clic real en su caja, escribir «MentraLabs» y Enter REAL (CDP, el SW: sólo Enter). Antes del
  // Enter, el foco TIENE que estar en esa caja (un Enter en la caja del prompt mandaría una generación). false = pausó
  async function ponerTitulo(cuenta, tok) {
    const u = CF.usuario(cuenta);
    const falla = async (por) => { await pausaProyecto(cuenta, 'Creé un proyecto en ' + u + ' y no pude ponerle el nombre «' + MARCA() + '» (' + por + '): ponéselo vos («' + MARCA() + '») y tocá Seguir', 'Proyecto sin nombre'); return false; };
    let inp = null;
    for (let i = 0; i < 20 && !(inp = tituloInput()); i++) await raw(250);
    if (!inp) return falla('no veo la caja del nombre');
    if (esMarca(inp.value)) return true;
    try {
      await clicReal(inp, 'el nombre del proyecto', { ultimo: () => { if (RETOMAR !== tok) throw new Stop('Pausa / Frenar pedido'); } });
      await escribirEn(inp, MARCA());
      if (RETOMAR !== tok) throw new Stop('Pausa / Frenar pedido');
      if (document.activeElement !== inp) return falla('la caja del nombre no quedó con el foco: no aprieto Enter');
      if (!esMarca(inp.value)) return falla('escribí y la caja dice «' + String(inp.value).slice(0, 40) + '»');
      const a = await bg({ type: 'adjuntar' });
      if (!a.ok) return falla('Enter: ' + a.error);
      // (revisión B5) adjuntar puede tardar: el foco y el valor se miran de nuevo justo antes del Enter (si Flow movió el foco a la
      // caja del prompt, el Enter mandaría una generación)
      if (RETOMAR !== tok) throw new Stop('Pausa / Frenar pedido');
      if (document.activeElement !== inp) return falla('la caja del nombre perdió el foco antes del Enter: no aprieto Enter');
      if (!esMarca(inp.value)) return falla('antes del Enter la caja dice «' + String(inp.value).slice(0, 40) + '»');
      const r = await bg({ type: 'tecla', tecla: 'Enter' });
      if (!r.ok) return falla('Enter: ' + r.error);
      await raw(1000);
      if (document.activeElement === inp) inp.blur();
      await raw(500);
    } catch (e) {
      if ((await porOrdenNav()) || RETOMAR !== tok) return false;
      if (e instanceof Stop) { if (!alarma) await log('· no le puse el nombre al proyecto: ' + e.message); return false; }
      return falla(String((e && e.message) || e).slice(0, 120));
    }
    const ok = tituloInput();
    if (!ok || !esMarca(ok.value)) return falla('después del Enter dice «' + (ok ? String(ok.value).slice(0, 40) : '?') + '»');
    await log('📁 Creé el proyecto «' + MARCA() + '» en ' + u + ' (…' + String(idProyecto()).slice(-12) + ', 0 créditos)');
    return true;
  }
  // Empezar / Seguir SIN corrida viva (orden): en el INICIO de Flow va al proyecto anotado de la cuenta o busca «MentraLabs» en la
  // lista; en un proyecto que no es el anotado (Empezar) o con la creación a medias, mira su título. Si no, principal() como siempre
  async function rutaProyecto(tipo) {
    const cta = cuentaDePagina();
    if (!cta) return principal();
    const anotado = (CFG.proyectos || {})[cta] || null;
    const creando = !!(await creandoDe(cta));   // (revisión M2) vencida = no hay
    const id = idProyecto();
    const u = CF.usuario(cta);
    const enMarcha = () => setRun({ estado: 'corriendo', msg: 'Busco «' + MARCA() + '» de ' + u + '…', tabId: TAB, vivo: Date.now(), mano: false, soloPanel: null, cartel: null });
    // navegar() pausa sola si la pestaña no se va (Aplazar); un freno de cuenta / una alarma (Stop) no la deja salir: pausa acá
    const ir = async (marca, url) => {
      await enMarcha();
      return navegar(marca, url).catch((e) => {
        if (e instanceof Stop) return pausaProyecto(cta, 'No fui al proyecto «' + MARCA() + '» de ' + u + ': ' + e.message, 'No cambié de página');
      });
    };
    // (29-11, HERRAMIENTA Chiara) la lista trae SU proyecto (cola.proyecto): ahí y sólo ahí; ni «Mentra Labs» ni el anotado de la cuenta
    const dl = await proyectoDeLista();
    if (dl) {
      if (id === dl) return principal();
      await log('📁 ' + u + ': esta lista va a su proyecto (…' + dl.slice(-12) + '), no al de la cuenta: voy ahí');
      return ir({ motivo: 'proyecto', fase: 'anotado', email: cta, como: 'proyecto', id: dl }, CF.urlFlow({ base: location.href, proyecto: dl }));
    }
    if (id) {
      const mirar = creando || (tipo === 'empezar' && anotado !== id);
      const t = mirar ? tituloProyecto() : null;
      if (!mirar || esMarca(t) || (t === null && !creando)) {
        if (creando && esMarca(t)) await S.remove('creandoProyecto');
        return principal();
      }
      const donde = '«' + (t === null ? '(sin nombre a la vista)' : t) + '» (…' + id.slice(-12) + ')';
      if (anotado && !creando && anotado !== id) {
        await log('📁 ' + u + ': la pestaña está en ' + donde + ', no en su proyecto: voy a ese (…' + anotado.slice(-12) + ')');
        return ir({ motivo: 'proyecto', fase: 'anotado', email: cta, como: 'proyecto', id: anotado }, CF.urlFlow({ base: location.href, proyecto: anotado }));
      }
      await log('📁 ' + u + ': la pestaña está en ' + donde + ', no en «' + MARCA() + '»: lo busco en la lista de proyectos');
      return ir({ motivo: 'proyecto', fase: 'lista', email: cta, como: 'proyecto' }, CF.urlFlow({ base: location.href, inicio: true }));
    }
    if (!esInicioFlow()) return principal();
    const run = (await leer('run')) || {};
    const como = run.cuentaPendiente === cta ? 'cuenta' : 'proyecto';
    if (anotado && !creando) {
      await log('📁 ' + u + ': la pestaña está en la lista de proyectos: voy a su proyecto (…' + anotado.slice(-12) + ')');
      return ir({ motivo: 'proyecto', fase: 'anotado', email: cta, como, id: anotado }, CF.urlFlow({ base: location.href, proyecto: anotado }));
    }
    await enMarcha();
    return retomar({ motivo: 'proyecto', fase: 'lista', email: cta, como });
  }
  // la página NUEVA tras navegar(): ¿es lo que pedimos? (hl / cuenta confirmada por su email / vuelta)
  async function retomarNav(nav) {
    await S.remove('navegacion');
    // (0.7.1 ronda 3, hallazgo 5) tras pasar a otra cuenta se espera la CUENTA (el avatar «Cuenta de Google», hasta 30 s), no el
    // prompt: Flow puede pintar el prompt antes que la barra de Google. Sin avatar NO se concluye «está otra» ni se prueban otras /u/N/
    const listoNav = nav.motivo === 'cuenta' || nav.motivo === 'proyecto' ? () => !!cuentaDePagina() : () => !!cuentaDePagina() || qsa(SEL.sel.prompt.css).some(vis);
    for (let i = 0; i < 100 && !listoNav(); i++) await raw(300);
    await raw(500);
    if (await porOrdenNav()) return;   // (ronda 3, hallazgo 1) una Pausa / Frenar durante el cambio de página: no se arranca
    const aqui = cuentaDePagina();
    const n = nDeUrl();
    CTAS = (await leer('cuentas')) || {};
    if (nav.motivo === 'cuenta' && !aqui) {
      const msg = 'No veo la cuenta de la página (sin «Cuenta de Google» en 30 s) tras pasar a ' + CF.usuario(nav.email) + ' (/u/' + n + '/): no pruebo otras sesiones. Mirá la pestaña y tocá Seguir';
      await setRun({ estado: 'pausa', msg, cuentaPendiente: nav.email, tabId: TAB, mano: false, vivo: Date.now(), cartel: cartelDe('sin_cuenta', msg) });
      await log('PAUSA: ' + msg);
      avisar('cuenta', 'Cola Flow se pausó', msg);
      return;
    }
    if (nav.motivo === 'proyecto') {
      // (0.7.2 T7) hacia el proyecto «MentraLabs» de la cuenta: el anotado, la lista de proyectos o el que se acaba de abrir / crear
      if (!aqui || aqui !== nav.email) {
        return pausaProyecto(nav.email, (aqui ? 'La pestaña quedó en la cuenta ' + CF.usuario(aqui) : 'No veo la cuenta de la página (sin «Cuenta de Google» en 30 s)')
          + ' yendo al proyecto «' + MARCA() + '» de ' + CF.usuario(nav.email) + ': mirá la pestaña y tocá Seguir', aqui ? 'Otra cuenta en la pestaña' : 'No veo la cuenta de Google');
      }
      CUENTA = aqui;
      if (nav.fase !== 'entrar' && nav.fase !== 'crear') await log('👤 Cuenta: ' + CF.usuario(aqui) + ' (/u/' + n + '/) · lang «' + (lang() || '(sin lang)') + '»');
      if (idProyecto() && nav.fase !== 'lista') return enProyecto(nav);
      if (esInicioFlow()) return entrarProyectoMarca(aqui, nav.como, nav);
      return pausaProyecto(aqui, 'Fui a ' + (nav.fase === 'lista' ? 'la lista de proyectos' : 'el proyecto «' + MARCA() + '»') + ' de ' + CF.usuario(aqui) + ' y la pestaña quedó en otra página de Flow: abrí «' + MARCA() + '» y tocá Seguir', 'Otra página de Flow');
    }
    if (nav.motivo === 'cuenta') {
      // la pista email → N (se confirma siempre). La que aparece en una /u/N/ AJENA y ya tenía su N (Google muestra otra cuenta
      // cuando esa sesión no existe) conserva la suya: se corrige sólo cuando se la busca a ELLA y no está donde decía
      if (aqui) await setCuenta(aqui, aqui === nav.email || !Number.isInteger((CTAS[aqui] || {}).n) ? { n, idioma: lang() } : { idioma: lang() });
      if (aqui !== nav.email) {
        const probados = [...(nav.probados || []), n];
        const sig = siguienteN(nav.email, probados);
        await log('· en /u/' + n + '/ está ' + (aqui ? CF.usuario(aqui) : '(sin cuenta a la vista)') + ', no ' + CF.usuario(nav.email));
        if (sig !== null) return navegar({ ...nav, n: sig, probados: [...probados, sig] }, urlCuenta(nav.email, sig)).catch(silencio);
        await setCuenta(nav.email, { no_esta: true, t_no_esta: hora() });
        const msg = CF.usuario(nav.email) + ' no está en el perfil de Chrome: la salteo (sumarla al perfil es cosa de Leandro)';
        await log('⚠ ' + msg);
        avisar('cuenta-no-esta', 'Cola Flow', msg);
        const otra = candidata(nav.costo || 0, nav.de, [...(nav.excluir || []), nav.email]);
        // la que quedó a la vista sirve SÓLO en SU proyecto (la dirección de ahora es la del proyecto de la que no está)
        if (otra && otra === aqui && idProyecto() && idProyecto() === (CFG.proyectos || {})[aqui]) { CUENTA = aqui; return arrancar('cuenta'); }
        // (0.7.2.14 G) tras un inusual con el freno total el Seguir autorizó pasar a ESA cuenta, no a otra: vuelve (como sin otra)
        if (otra && INU_RUN && inuFreno()) await log('· tras la actividad inusual no salto sola a ' + CF.usuario(otra) + ': vuelvo a ' + CF.usuario(nav.de || '?'));
        else if (otra) return irACuenta(otra, nav.costo, nav.de, nav.volver, [...(nav.excluir || []), nav.email]).catch(silencio);
        return navegar({ motivo: 'volver', email: nav.de, sinCreditos: true }, nav.volver || CF.urlFlow({ base: location.href })).catch(silencio);
      }
      CUENTA = aqui;
      await log('👤 Cuenta: ' + CF.usuario(aqui) + ' (/u/' + n + '/) · lang «' + (lang() || '(sin lang)') + '»');
      if (!esUrlProyecto(location.origin + location.pathname)) {
        // (0.7.2 T7) la cuenta sin proyecto anotado cae en SU inicio (urlCuenta): busca o crea «MentraLabs» (antes: esta pausa)
        if (esInicioFlow()) return entrarProyectoMarca(aqui, 'cuenta', nav);
        const msg = 'Abrí un proyecto de ' + aqui + ' en esta pestaña y tocá Seguir';
        await setRun({ estado: 'pausa', msg, cuentaPendiente: aqui, cuenta: aqui, tabId: TAB, mano: false, vivo: Date.now(), cartel: cartelDe('proyecto', msg, null, false, 'Falta abrir un proyecto') });
        await log('PAUSA: ' + msg);
        avisar('cuenta', 'Cola Flow se pausó', msg);
        return;
      }
      return arrancar('cuenta');
    }
    if (nav.motivo === 'hl') {
      if (!esEs()) hlIgnorado();   // (§13 paso 6) aunque Flow ya le haya sacado hl a la dirección: esta cuenta no se recarga más
      await log('🌐 tras ?hl=es: lang «' + (lang() || '(sin lang)') + '»' + (esEs() ? '' : ' (Google ignoró hl: sustitutos es-419)'));
    }
    if (nav.motivo === 'volver') {
      CUENTA = aqui;
      if (nav.sinCreditos) { await setRun({ estado: 'pausa', tabId: TAB, vivo: Date.now() }); sinCreditos(); return; }
    }
    return arrancar(nav.motivo);
  }
  // (ronda 3) RETOMAR = lo que esta página está retomando (una Pausa / Frenar en ese rato se guarda: ordenPausaFrenar)
  async function retomar(nav) {
    RETOMAR = nav;
    try { await retomarNav(nav); } finally { if (RETOMAR === nav) RETOMAR = null; }
  }
  async function arrancar(como) {
    if (await porOrdenNav()) return;   // (ronda 3, hallazgo 1) ídem, antes de puedoArrancar (su pausa pisaría un «frenado»)
    const no = await puedoArrancar('navegacion');
    if (no) {
      await setRun({ estado: 'pausa', msg: no + ' (tras ' + como + ')', tabId: TAB, mano: false, cartel: cartelDe('nav', no + ' (tras ' + como + ')', null, false, 'No arranqué tras cambiar de página') });
      await log('PAUSA: ' + no + ' (tras ' + como + ')');
      return;
    }
    entrada = como;
    principal().catch(silencio);
  }
  let entrada = null;

  // ------------------------------------------------------------------ el PLAN: qué hacer ahora
  const enVuelo =() => gruposActivos().filter((a) => a.g.llegada && !a.g.completo);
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
    const aroll = it.tipo === 'video_aroll' && it.origen !== 'ugc';
    // (0.7.2.18, cola del doc) con «Iniciar» = un recurso que ya está en el proyecto (no de esta cola), no espera a nadie: refVideo lo busca por su nombre exacto
    if (aroll && !(it.depende_de || [])[0]) return it.iniciar ? true : 'a-roll sin imagen (depende_de vacío)';
    // (0.7.2.27, 22-11 FORMATOS-13) espera a TODAS sus dependencias (depende_de + derivada_de), en cualquier tipo:
    // antes una imagen miraba sólo derivada_de → p10-IMG-PRODSTICK salió antes que «F13 p10 PRODUCTO» y pidió la mano
    const deps = [...new Set([...(it.depende_de || []), ...(it.derivada_de ? [it.derivada_de] : [])])].filter((x) => x && x !== it.id);
    let esperar = false;
    for (const dep of deps) {
      if (!ITEMS.some((i) => i.id === dep)) continue;   // fuera de la lista: se busca por su nombre
      const pd = PROG[dep] || {};
      // (0.7.2.34, en vivo 23-11 p05-b1) su imagen se pidió DE NUEVO (`reintentar --todo --de-nuevo`: en_flow → en_flow_antes, sin
      // elegida) y después quedó SALTEADA: la vieja ya no es la suya y la nueva no existe → no sale (ni la busca por su id: 481 pasos)
      if (['salteado', 'saltear'].includes(pd.estado) && pd.en_flow_antes && !pd.elegida && !pd.ref_aprendida && !(pd.en_flow && pd.en_flow.elegida))
        return 'su imagen (' + dep + ') se pidió DE NUEVO y quedó salteada: no salgo con la vieja. Reintentá ' + dep + ' (o sacala de depende_de) y después éste';
      if (pd.elegida || pd.ref_aprendida || ['hecho', 'en disco', 'salteado', 'saltear'].includes(pd.estado)) continue;
      if (['inválido', 'error'].includes(pd.estado) || pd.ambiguo) return 'su imagen (' + dep + ') no salió';
      esperar = true;
    }
    return !esperar;
  }
  // (0.7.2 T2, BRIEF §2.2) un ítem que espera su reintento del fallo pasajero (prog.reintento.ms en el futuro)
  const esperaReintento = (p) => !!(p && p.estado === 'pendiente' && p.reintento && p.reintento.ms > Date.now());
  function plan() {
    CUPO_ESP = null;   // (0.7.2 T5) lo que espera un cupo lo vuelve a decir esta vuelta
    const baja = pasoBajada();
    if (!baja) return planEnvio();
    if (pausa) return baja;
    // (0.7.2.42, Leandro 29-11; H79/CHIARA: la extensión esperaba la bajada antes de mandar el próximo) un ENVÍO que puede salir YA
    // (imagen o video) va antes que la bajada: lo terminado queda en la grilla y se baja en la vuelta siguiente. Lo demás que decide
    // planEnvio (sonda, cambio de cuenta, ?hl, modelos) sigue esperando a que no quede nada por bajar, como antes.
    // ext.enviar_antes_de_bajar false = como antes (primero la bajada)
    if (X.enviar_antes_de_bajar === false) return baja;
    const e = planEnvio();
    return e && (e.que === 'imagen' || e.que === 'video') ? e : baja;
  }
  // 1) bajar lo terminado (asegura el resultado y libera la grilla) — también en PAUSA
  function pasoBajada() {
    const grupos = gruposActivos().filter((a) => !parado(a.p));   // (hallazgo 6) error/dudoso no vuelven solos
    // (0.7.2.46) con una 1080p en vuelo (B1080) no sale otra bajada de video: sólo su ítem, cuando hay que re-pedirla o bajar la 720p
    const libre1080 = (a) => !B1080 || ((B1080.repedir || B1080.a720) && B1080.id === a.item.id);
    const v = grupos.find((a) => a.campo === 'g_vid' && a.g.completo && !a.p.vid_bajado && !bajaEspera(a) && libre1080(a));   // (0.7.2.34) el que espera SU decisión no tapa a los demás
    // (0.6.1 v2q) «bajar videos» apagado (por defecto) → el ítem queda LISTO EN FLOW, sin bajar nada
    if (v) return { que: 'bajar', a: v, fn: () => (CFG.bajarVideos ? bajarVideos(v) : listoEnFlow(v)) };
    const im = grupos.find((a) => a.campo === 'g_img' && a.g.completo && a.p.elegida && a.item.tipo === 'imagen' && !Object.keys(a.p.bajados || {}).length && !a.p.en_flow && !bajaEspera(a));
    // (0.7.2.13) la elegida NO se baja (por defecto): «lista en Flow», sin hover ni scroll; bajarla sólo si la cola o el ítem lo piden
    if (im) return { que: 'bajar', a: im, fn: () => (bajaImagen(im.item) ? bajarImagen(im) : listoEnFlowImagen(im)) };
    return null;
  }
  // 2) …) lo nuevo: sonda, cuenta, envíos (sin pausa)
  function planEnvio() {
    if (pausa) return null;   // PAUSA SUAVE: nada nuevo (tampoco «Reutilizar petición», que usa la caja del prompt)
    // (0.7.2.14 A) la pestaña de Flow OCULTA: nada nuevo (ni prompt, ni clic de envío, ni subida, ni la sonda del bloqueo, ni cambio de
    // cuenta, ni ?hl=es). Lo que ya genera sigue: arriba se baja; observar / revisarElecciones lo ven llegar y toman el ❤
    // La línea «⏸» sólo si queda algo de la lista sin terminar (la última vuelta de una lista terminada oculta no la dice)
    if (retenerOculta()) {
      if (ITEMS.some((x) => { const p = PROG[x.id] || {}; return !CF.SALTEAR.includes(p.estado) && !parado(p) && !p.ambiguo && x.tipo !== 'imagen_fija'; })) retenidaOculta();
      return null;
    }
    // 2) leer prompts dudosos («Reutilizar petición»)
    const s = PENDIENTES_SONDA.find((x) => !x.hecho && !x.sinBoton);
    if (s) return { que: 'sondear', fn: async () => { s.hecho = true; await sondear(s); } };
    // (0.7.1 parte B) esta cuenta no paga lo que sigue (alcanza → Rotar): nada nuevo; se cambia de cuenta recién en un PUNTO
    // LIMPIO (nada preparándose, en vuelo, dudoso, por bajar o por elegir). Y la recarga con ?hl=es, también sólo ahí
    // (0.7.2 T3) rotar.motivo 'limite' (máquina BLOQUEO): esta cuenta quedó «en límite» de UN tipo → primero sale lo del OTRO tipo
    // que quede acá (Leandro #3: «se cambia de cuenta recién cuando no queda nada que mandar ahí»); si el límite ya venció, no rota
    // (0.7.2 T3) `rotar` vive en memoria: tras una recarga / F5 / Frenar + Empezar con esta cuenta «en límite» (cuentas[].limite_general,
    // en el storage) se vuelve a armar si queda algo de ese tipo acá y otra cuenta lo puede mandar (si no, se espera a que venza)
    // (con el costo de lo que espera acá, como rotarPorLimite: si cambiarCuenta no encuentra a quién pasar, no se vuelve a armar en falso)
    if (!rotar && CUENTA) for (const t of ['video', 'imagen']) {
      const L = enLimiteCuenta(CUENTA, t);
      const costo = t === 'video' ? Math.max(0, ...ITEMS.map((it) => PROG[it.id] || {}).filter((p) => !p.g_vid && !CF.SALTEAR.includes(p.estado)).map((p) => p.puntos_video).filter(Number.isFinite)) : 0;
      const sig = L && quedaAca(t) ? candidata(costo, CUENTA, [], t) : null;
      if (!sig) continue;
      rotar = { motivo: L.modelos ? 'modelos' : 'limite', costo, tipo: t, id: null };   // (0.7.2 T4) 'modelos': los Nano Banana (BRIEF §2.6)
      log((L.modelos ? '🍌 ' + CF.usuario(CUENTA) + ' tiene ' + L.s + ' (el primero vuelve ' + CF.aLasTxt(L.hasta) + ')'   // (revisión T4 #5) con su día
        : '⏳ ' + CF.usuario(CUENTA) + ' sigue «en límite» de ' + tipoTxt(t) + ' (' + CF.aLasTxt(L.hasta, true) + ')') + ': paso a ' + CF.usuario(sig) + ' apenas no quede nada que mandar ni en vuelo acá').catch(() => {});
      break;
    }
    if (rotar && porTipoR(rotar) && !enLimiteCuenta(CUENTA, rotar.tipo)) {
      log((rotar.motivo === 'modelos' ? '· volvió un Nano Banana sin límite en ' : '· venció el límite de ' + tipoTxt(rotar.tipo) + ' de ') + CF.usuario(CUENTA || '?') + ' antes de cambiar de cuenta: sigo acá').catch(() => {});
      rotar = null;
    }
    // (0.7.2 T3, revisión T1-T3 #1) con ACTIVIDAD INUSUAL en esta cuenta tampoco se rota por SALDO (BRIEF:217 y :660: «no rota: no se
    // manda nada igual. Al final pausa»): `rotar` queda puesto (si se destraba, rota entonces) y, si la sonda no tiene con qué salir
    // (esta cuenta no paga lo que sigue), el bloqueo avanza igual: cortos → enfriadas → PAUSA sólo panel
    if (rotar && !porTipoR(rotar)) {
      const Bi = BLOQ.get(claveBloq('inusual'));
      if (Bi) {
        if (estadoB(Bi) === 'listo') avanzarBloq(Bi, 'no hay saldo para la sonda y con actividad inusual no cambio de cuenta');
        return null;
      }
      return limpio() ? { que: 'cuenta', fn: cambiarCuenta } : null;
    }
    const hl = pasoHl();
    if (hl) return hl;
    // 3) enviar, si hay lugar (aLaVez envíos) · (0.7.2 T5) y si entra en los CUPOS de Flow aprendidos en esta cuenta (cupoTraba): lo
    // que no entra espera a que termine algo nuestro (CUPO_ESP: el estado y su fila lo dicen). Un aviso de límite solo no frena nada
    const vuelo = enVuelo();
    // (0.7.2.42) con el ritmo por minuto el cupo de VIDEOS es el tope de seguridad (vuelo_max, 6: dos tandas superpuestas); lo que
    // espacia es el minuto (tandaTraba), no esperar a que termine la tanda anterior
    const K = RMIN() && RMIN().videos ? Math.max(1, +RMIN().vuelo_max || 6) : Math.max(1, Math.min(4, CFG.aLaVez || V.a_la_vez || 3));   // (0.7.2.41, Leandro 28-11 «genera 4 en lugar de 3») tope 4
    // (0.7.2.40, Leandro 28-11 «cupo separado 3 videos + 4 imágenes» / «debes mandar más generaciones»): `a la vez` = el cupo de
    // VIDEOS; las imágenes tienen el suyo (ext.a_la_vez_imagen, 4). Sin a_la_vez_imagen = como antes (K envíos de cualquier tipo).
    const KI = Math.max(0, +X.a_la_vez_imagen || 0);
    const cupoTipo = (tipo) => !KI || vuelo.filter((a) => a.g.tipo === tipo).length < (tipo === 'imagen' ? KI : K);
    if (vuelo.length >= (KI ? K + KI : K)) return null;
    // (hallazgo 3) un envío con el clic hecho y sin llegada (dudoso) BLOQUEA todo envío nuevo: sus tarjetas pueden
    // llegar tarde y otro envío se las quedaría. Se libera si llegan o si Leandro lo resuelve en el panel.
    // (revisor H2, v2d) de CUALQUIER tipo: los marcadores «NN %» no dicen su tipo (un video dudoso y una imagen derivada
    // mandada después se cruzaban las tarjetas). Los envíos van en serie: bloqueado el plan, el cruce es imposible.
    // (0.7.2.42) sólo sus primeros ext.dudoso_tope_s (300 s, «ninguna acción en Flow > 5 min»): después ocupa SÓLO su lugar
    const hayDudoso = gruposActivos().some((a) => CF.dudosoFrena(a.g, Date.now(), X.dudoso_tope_s));
    // (0.7.2 T3) + la máquina BLOQUEO de esta cuenta (inusual: ningún tipo; límite: el suyo; «en límite» tras rotar: ese tipo)
    const libre = (tipo) => !hayDudoso && cupoTipo(tipo) && (!grillaInestable || !vuelo.some((a) => a.g.tipo === tipo)) && !bloqNoSale(tipo);
    const corre = (p) => !CF.SALTEAR.includes(p.estado) && !parado(p) && !p.ambiguo;
    // (0.7.2 T2) esperaReintento(p): espera su reintento del fallo pasajero → no es candidato hasta su hora (los demás siguen)
    const invalido = (it, dep) => ({ que: 'invalido', item: it, fn: async () => { throw new Salteo(dep); } });
    // (0.7.2 T3) la SONDA del bloqueo (el ítem rechazado) va PRIMERO; si no puede salir (su tipo trabado, espera una elección), sale
    // lo primero de la cola y ESE envío es la sonda (enviar → marcarSonda)
    const sondaId = itemSonda();
    const r = (sondaId && envio(sondaId)) || envio(null);
    if (r) return r;
    if (rotar) {   // motivo 'limite': nada más sale ahora
      const Bi = BLOQ.get(claveBloq('inusual'));
      if (Bi) {   // con actividad inusual NO se cambia de cuenta: si la sonda no tiene con qué salir (lo que queda es del tipo en límite), igual avanza
        if (estadoB(Bi) === 'listo' && !quedaAcaLibre(otroK(rotar.tipo))) avanzarBloq(Bi, 'no hay con qué mandar la sonda: lo que queda es ' + tipoTxt(rotar.tipo) + ' y ' + CF.usuario(CUENTA || '?') + ' está en límite; con actividad inusual no cambio de cuenta');
        return null;
      }
      // (revisión T1-T3 #2) lo del otro tipo cuenta sólo si ese tipo NO está también «en límite» acá (con los dos en límite no sale
      // nada: antes esperaba hasta que venciera el primero, ≤ 30 min, con otra cuenta libre y el cartel diciendo «paso a …»)
      if (quedaAcaLibre(otroK(rotar.tipo))) return null;   // queda algo del otro tipo por mandar acá (espera su ritmo, una elección, un reintento): primero eso
      return limpio() ? { que: 'cuenta', fn: cambiarCuenta } : null;
    }
    // (0.7.2 T4) TODOS los Nano Banana limitados acá, imágenes por mandar y nada del otro tipo, sin otra cuenta a la que pasar (si la
    // hubiera, `rotar` estaría puesto): PAUSA (CHOQUE T4: no se espera ~24 h a que vuelva un modelo)
    if (CUENTA && modelosTodos(CUENTA) && quedaAca('imagen') && !quedaAcaLibre('video')) return { que: 'modelos', fn: () => modelosAgotados(true) };
    return null;
    // solo: el id del único ítem candidato (la sonda) · null = toda la cola
    function envio(solo) {
    // ORDEN (Leandro 26-10, v2d): PRIMERO las imágenes de TODOS los ítems (b-roll + el IMG del que dependen los a-roll),
    // DESPUÉS los videos de lo ya elegido. Nunca «imagen → esperar la elección → video → siguiente» (proceso tardío).
    // 3a) imágenes: la que más dependientes tiene primero (el IMG de una tanda), después en orden de cola
    // (0.7.2.33, Leandro 23-11 ~01:50: PISA el «primero todas las imágenes» del 26-10) ORDEN POR PIEZA: apenas una imagen queda
    // elegida, SU video (el b-roll del mismo ítem o el a-roll que depende de ella) sale ANTES que las imágenes siguientes → la imagen
    // está arriba de la grilla (Flow ordena por modificación y la grilla es virtual: una vieja no se encuentra, en vivo 23-11).
    // Salvaguarda: hayDudoso (un envío con el clic y SIN sus tarjetas identificadas) sigue frenando TODO envío nuevo, así un video y
    // una imagen nunca tienen tarjetas sin dueño a la vez. ext.orden_por_pieza false = como antes
    // Y una imagen nueva NO sale mientras otra ya lista espera su elección y tiene un video por salir (la grilla real muestra ~7
    // tarjetas: 3 imágenes nuevas encima ya la dejarían fuera). Los videos en curso no frenan nada (el paralelismo sigue ahí)
    const porPieza = X.orden_por_pieza !== false;
    if (porPieza && !hayDudoso) { const v0 = videoAhora(); if (v0) return v0; }
    const conVideo = (id) => ITEMS.some((i) => { const q = PROG[i.id] || {}; return !q.g_vid && corre(q) && ((i.id === id && i.tipo === 'video_broll') || (i.tipo === 'video_aroll' && (i.depende_de || []).includes(id))); });
    // (0.7.2.40, Leandro 28-11 21:1x «debes hacer 1 tanda de 3»): TANDA de `lote_imagenes` (3) — salen hasta 3 imágenes juntas
    // (enviadas, generándose, esperando elección o elegidas sin su video), se eligen y salen sus 3 videos; recién al soltar una
    // entra la imagen siguiente. lote_imagenes 1 = como 0.7.2.33 (imagen → elección → video → siguiente).
    const LOTE = Math.max(1, +X.lote_imagenes || 1);
    const enLote = ITEMS.filter((i) => { const q = PROG[i.id] || {}; return q.g_img && !q.g_img.fallo && corre(q) && conVideo(i.id); });
    const esperaEleccion = porPieza && (LOTE > 1 ? enLote.length >= LOTE
      : ITEMS.some((i) => { const q = PROG[i.id] || {}; return q.g_img && q.g_img.completo && !q.g_img.fallo && !q.elegida && corre(q) && conVideo(i.id); }));
    const dependientes = (id) => ITEMS.filter((i) => (i.depende_de || []).includes(id) || i.derivada_de === id).length;
    const imgs = ITEMS.filter((it) => { const p = PROG[it.id] || {}; return (!solo || it.id === solo) && ['video_broll', 'imagen'].includes(it.tipo) && !p.g_img && !p.g_vid && !p.elegida && corre(p) && !esperaReintento(p); })
      .map((it, i) => ({ it, i, d: dependientes(it.id) })).sort((x, y) => y.d - x.d || x.i - y.i);
    let faltaImagen = false;
    for (const { it } of imgs) {
      const dep = dependencia(it);
      if (dep === false) continue;   // espera la elección de su madre: eso no frena los videos
      if (typeof dep === 'string') return invalido(it, dep);
      if (hayDudoso) break;   // un DUDOSO (de imagen o de video) frena las imágenes y los videos (abajo)
      if (esperaEleccion) { faltaImagen = true; break; }   // (0.7.2.33) orden por pieza: primero la elección y el video de la anterior
      if (bloqNoSale('imagen')) break;   // (0.7.2 T3) BLOQUEO de las imágenes en esta cuenta: esperan, y los videos SÍ siguen (Leandro #3; un inusual los traba en libre)
      if (CUENTA && modelosTodos(CUENTA)) break;   // (revisión T4 #7) los 3 Nano Banana limitados acá (también con "pausa"): los videos que puedan salir, primero; la pausa, al final
      faltaImagen = true;
      // (27-10 v2g) falta el producto en el proyecto: lo que lo pide espera a que no haya imágenes nuestras generándose (así la subida no se confunde)
      if (PRODUCTO.falta && producto(it, it.prompt_imagen) && imagenEnVuelo()) continue;
      if (libre('imagen') && !tandaTraba('imagen', N)) {   // (0.7.2 T5) todas piden N: si ésta no entra en el cupo, ninguna (espera la primera de la cola) · (0.7.2.42) + la tanda del minuto
        const c = cupoTraba('imagen', N);
        if (!c) return { que: 'imagen', item: it, fn: () => enviarImagen(it) };
        CUPO_ESP = { ...c, id: it.id };
      }
      break;
    }
    // 3b) videos: recién sin imágenes por mandar, generándose NI DUDOSAS (lista, rechazada o con error = terminada).
    // (revisor H2, coordinador 26-10) una imagen dudosa se podía quedar con las tarjetas de un video enviado después
    // (los marcadores «NN %» no dicen su tipo): los videos esperan a que Leandro la resuelva en su fila o a que sus
    // tarjetas lleguen y se identifiquen sin ambigüedad (y un video dudoso frena igual, v2d)
    if (faltaImagen || hayDudoso || vuelo.some((a) => a.g.tipo === 'imagen' && !parado(a.p)) || !libre('video')) return null;
    return videoAhora();
    // (0.7.2.33) el video que puede salir YA (orden de cola), o null: lo usan el orden por pieza (arriba) y el de siempre (acá)
    function videoAhora() {
    if (!libre('video')) return null;
    // en ORDEN DE COLA; lo que espera una elección no frena a los demás (al elegirla, su video entra a la cola)
    const subidaHecha = !!(PROG._subida && PROG._subida.ref && PROG._subida.t === SUBIDA_T);
    // (0.7.2 T5) el primero de la cola que puede salir espera un cupo · (0.7.2.18) cada uno pide SUS copias (a-roll ×2, b-roll ×1) y,
    // además del cupo de Flow, el RITMO de la pestaña (ritmoTraba: en curso ≤ 8 con ×2 / ≤ 6 con ×1 y la pausa cada ~15 videos)
    if (RITMO.hasta > Date.now()) return null;   // en la pausa del ritmo no sale ningún video (las imágenes ya salieron arriba)
    const vid = (it) => {
      const cv = cupoTraba('video', copiasDe(it)) || ritmoTraba(it) || tandaTraba('video', copiasDe(it));   // (0.7.2.42) + la tanda del minuto
      if (!cv) return { que: 'video', item: it, fn: () => enviarVideo(it) };
      if (cv.k) CUPO_ESP = { ...cv, id: it.id };
      return null;
    };
    for (const it of ITEMS) {
      const p = PROG[it.id] || {};
      if (solo && it.id !== solo) continue;
      if (p.g_vid || !corre(p) || esperaReintento(p)) continue;   // (0.7.2 T2) + su reintento con hora
      if (it.tipo === 'video_broll') {   // NUNCA de una imagen sin elegir
        if (p.elegida) return vid(it);
        continue;
      }
      if (it.tipo !== 'video_aroll' || p.g_img || p.elegida) continue;
      // subir la foto del sujeto: sólo sin imágenes nuestras en vuelo (si no, no se sabe cuál tarjeta nueva es la subida)
      if (it.origen === 'ugc' && it.imagen && it.imagen.subida && !subidaHecha && vuelo.some((a) => a.g.tipo === 'imagen')) continue;
      const dep = dependencia(it);
      if (dep === false) continue;   // su IMG espera la elección de Leandro
      if (typeof dep === 'string') return invalido(it, dep);
      return vid(it);
    }
    return null;
    }
    }
  }
  const porTipoR = (r) => !!r && (r.motivo === 'limite' || r.motivo === 'modelos');   // (0.7.2 T4) la rotación por tipo: límite general o los Nano Banana
  // (0.7.2 T3, Leandro #3) ¿queda algo de ese tipo por mandar EN ESTA CUENTA, sin una imagen nueva? (la rotación por límite espera
  // a que no quede): imágenes listas para salir · videos con su imagen elegida, o generada acá esperando la elección, o UGC
  // (revisión T1-T3 #2) … y ese tipo no está «en límite» en esta cuenta (si lo está, lo que queda de él tampoco sale acá)
  const quedaAcaLibre = (t) => quedaAca(t) && !(CUENTA && enLimiteCuenta(CUENTA, t));
  function quedaAca(t) {
    return ITEMS.some((it) => {
      const p = PROG[it.id] || {};
      if (CF.SALTEAR.includes(p.estado) || parado(p) || p.ambiguo) return false;
      if (t === 'imagen') return ['video_broll', 'imagen'].includes(it.tipo) && !p.g_img && !p.g_vid && !p.elegida && dependencia(it) === true;
      if (p.g_vid || !['video_broll', 'video_aroll'].includes(it.tipo)) return false;
      if (it.tipo === 'video_broll') return !!(p.elegida || p.g_img);
      if (it.origen === 'ugc') return true;
      const pd = PROG[(it.depende_de || [])[0]] || {};
      return !!(pd.elegida || pd.g_img || pd.ref_aprendida);
    });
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
    const r = { fin: hora(), final, lista: COLA.origen === 'cola' ? COLA.tanda + (CFG.filtroPieza ? ' · ' + CFG.filtroPieza : '') : COLA.corrida, a_la_vez: CFG.aLaVez, grilla: grillaInestable ? 'inestable (de a 1 por tipo)' : 'estable', listos: [], errores: [], esperan: [], parados: [], invalidos: [], dudosos: [], en_curso: [], rechazados: [], pendientes: [], salteados: 0, clips: 0, unidad: ITEMS.length && ITEMS.every((it) => it.tipo === 'imagen') ? 'imagen' : 'clip', con_fallas: [] };   // (BAJA 5) sólo imágenes: «N imágenes»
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
        // (0.7.2.13) la imagen elegida en Flow no es «los bajás vos» (no hay nada que bajar): no entra en r.en_flow
        if (p.en_flow && !p.en_flow.imagen && !Object.keys(p.bajados || {}).length) (r.en_flow = r.en_flow || []).push(it.id);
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
    BAJA_ESPERA.clear();   // (0.7.2.34) Empezar = nueva decisión: lo que esperaba su calidad se vuelve a mirar
    rotar = null;   // (0.7.1 parte B)
    const porNav = entrada;   // (0.7.1 parte B) arrancó sola tras navegar (hl / cambio de cuenta / vuelta): no adopta a la fuerza
    entrada = null;
    // (ronda 3, hallazgo 1) la última ventana antes de arrancar: una Pausa / Frenar guardada durante el cambio de página → no arranca
    if (porNav && (await porOrdenNav(() => { corriendo = false; }))) return;
    urlInicio = '';
    PRODUCTO = { falta: false, fallo: null };   // (27-10 v2g) cada corrida vuelve a probar la subida automática del producto
    RITMO = { desde: 0, hasta: 0 };   // (0.7.2.18) el ritmo y «sin sonido» se cuentan / se ponen de nuevo en cada corrida
    TANDA = { video: { inicio: 0, n: 0 }, imagen: { inicio: 0, n: 0 } };   // (0.7.2.42) el ritmo por minuto, también
    SIN_SONIDO = null;
    CAJA = null;   // (13-11) memoria de la caja: cada corrida la revisa entera la 1.ª vez
    SIN_RUEDA = false;
    if (!porNav) saldoAvisado.clear();   // (0.7.2.13 BAJA 4) el freno del saldo sin leer: una vez por cuenta y corrida
    latido = setInterval(() => { setRun({ vivo: Date.now() }); }, 5000);
    avisarOculta();   // (0.7.2.13) Empezar con Chrome minimizado: el tic desde ya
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
      marcarBaseInusual();   // (0.7.2 T1, E7) antes de cualquier clic (el del panel de la cuenta incluido)
      fallos = { clave: '', n: 0, que: '' };
      // (ronda 3, hallazgo 1) una Pausa / Frenar que llegó con la corrida ya viva (en memoria) no se pisa con «corriendo»
      await setRun({ ...(pausa ? { estado: 'pausa', msg: pausa.motivo } : parar ? {} : { estado: 'corriendo', msg: 'Arrancando…' }), tabId: TAB, vivo: Date.now(), activos: [], mano: false,
        ...(pausa && pausa.soloPanel ? {} : { soloPanel: null }), ...(pausa ? {} : { cartel: null }), proyecto: proyecto(), vistazo: null });
      await anotarIdioma();
      await esperar(() => qsa(SEL.sel.prompt.css).some(vis), 30, 'la caja del prompt (¿proyecto abierto?)');
      urlInicio = CF.proyectoDe(location.href);
      const a = await bg({ type: 'adjuntar' });
      if (!a.ok) throw new Stop('No pude activar el clic real: ' + a.error);
      await raw(1200);
      // (0.7.1 parte B) la cuenta de la pestaña (aria-label de «Cuenta de Google») y su saldo, del panel de la cuenta (sólo se lee)
      CTAS = (await leer('cuentas')) || {};
      // (0.7.2 T4 · revisión T1-T3 #7) el avatar «Cuenta de Google» puede pintarse DESPUÉS de la caja del prompt: se lo espera un
      // rato (cuenta_espera_s) antes de dar la cuenta por perdida. Un golpe que llegue en ese rato queda en la clave «…@?» y
      // restaurarBloq la pasa a esta cuenta (adoptarBloqSinCuenta): el primer envío es la SONDA, no un envío libre
      CUENTA = cuentaDePagina() || (await blando(esperar(() => cuentaDePagina(), V.cuenta_espera_s || 10, 'la cuenta de Google', 250)));
      if (CUENTA) {
        await adoptarProyecto(!porNav);   // Empezar/Seguir de Leandro o Claude: el proyecto abierto ES el de esta cuenta
        if (!porNav) await log('👤 Cuenta: ' + CF.usuario(CUENTA) + ' (/u/' + nDeUrl() + '/) · lang «' + (lang() || '(sin lang)') + '»');
        await setCuenta(CUENTA, { n: nDeUrl(), idioma: lang(), no_esta: false });
        // el saldo se LEE si no hay una lectura de esta cuenta de los últimos 15 min (o pasó la renovación) y SIEMPRE tras un cambio
        // de cuenta. Con una fresca no se abre el panel: un Seguir no tarda ~2 s más ni se acerca a «Cerrar sesión» sin necesidad
        // (si el estimado no alcanza, `alcanza` lo relee igual antes de mandar)
        const c0 = CTAS[CUENTA] || {};
        if (porNav !== 'cuenta' && c0.saldo != null && !saldoViejo(c0)) {
          await log('💳 ' + CF.usuario(CUENTA) + ': ' + c0.saldo + ' ' + (c0.unidad || UNIDAD_DEF()) + (c0.estimado ? ' (estimado)' : '') + ' · leído a las ' + String(c0.t_saldo || '').slice(11, 16) + ': no abro el panel');
        } else await blando(leerSaldo('al arrancar'));
      } else await log('⚠ no veo la cuenta de Google de esta pestaña («Cuenta de Google»): no mando nada hasta verla');
      await setRun({ cuenta: CUENTA, cuentaPendiente: null });
      // (0.7.2 T5) el LIM de 0.7.1 (espera por reloj, prueba, ritmo) ya no existe: su foto vieja (run.limite) y su memoria (limMem)
      // se borran. Los CUPOS aprendidos viven por cuenta (cuentas[].cupos) y se olvidan solos (cupos_olvido_s)
      await S.remove('limMem');
      await setRun({ limite: null, cupos: null });
      await restaurarBloq();   // (0.7.2 T3) y la máquina BLOQUEO (bloqMem): no manda antes de hora (B9)
      await restaurarInu();   // (0.7.2.14 G) un inusual reciente con el freno total: ningún cambio de cuenta solo
      OCULTA.ret = false;   // (0.7.2.14 A) la línea «⏸ … oculta» se dice de nuevo en esta corrida
      marcarBase();
      // (0.7.2.13 BAJA 7) un cartel CONOCIDO ya abierto al arrancar (novedades, derechos) se cierra ahora con su botón (clic real),
      // antes del primer clic de la cola. Sin su botón, o si no se cierra, queda como antes (sin mano). al_arrancar: false (por cartel) lo apaga
      const vArr = {};
      for (let i = 0; i < 2; i++) {
        const k0 = cartelAhora();
        if (!k0 || !k0.c || k0.c.al_arrancar === false || !botonDeCartel(k0.dlg, k0.c).b) break;
        if ((await despejarCartel(false, true, vArr, 'al arrancar')) !== true) break;
      }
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
      // (0.7.2.46) recarga en plena 1080p: la retoma el vigía (lista en el SW → se anota sin re-pedir; sin vencer → espera; vencida → 1 vez más)
      if (await leerB1080()) await log('⏳ retomo la 1080p pedida antes de recargar: ' + corto(B1080.nombre) + ' (' + B1080.id + ')');
      await reanudarRelojes(true);   // lo que vuela: ventana de tiempo nueva (no lo estuvimos mirando)
      // (revisor H10) también ATRIBUTOS, TODOS (sin lista: un aviso puede mostrarse con hidden, class, style, data-state, aria-…): el
      // debounce de 400 ms deja mirarAhora en ≤ 2,5 por segundo; si en Flow real molesta el CPU, subir ese debounce (no recortar atributos)
      vigia.observe(document.body, { childList: true, subtree: true, characterData: true, attributes: true });
      await setRun({ msg: pausa ? pausa.motivo : '' });
      await log('Empieza · ' + (COLA.origen === 'cola' ? COLA.tanda : COLA.corrida) + (CFG.filtroPieza ? ' · ' + CFG.filtroPieza : '') + ' · a la vez ' + CFG.aLaVez);
      let errObs = 0;
      let levVistas = levantadas;
      for (;;) {
        await gate();
        await aplicarPedidos();
        await refrescar();
        // se levantó una pausa (aunque haya sido entre dos vueltas): lo vencido tiene otra ventana (y g.visto)
        if (levantadas !== levVistas && !pausa) { levVistas = levantadas; CAJA = null; await reanudarRelojes(false); }   // (13-11) tras un Seguir: la caja se revisa entera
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
        try {   // (0.7.2.46) la 1080p pedida y soltada: ¿llegó, venció? (nunca rompe la vuelta)
          await vigia1080();
        } catch (e) {
          if (e instanceof Corte || e instanceof Stop) throw e;
          await log('⚠ mirar la 1080p en vuelo falló (' + String((e && e.message) || e).slice(0, 120) + '): pruebo en la vuelta siguiente');
        }
        const paso = plan();
        if (paso) {
          if (!pausa) await setRun({ activos: [...new Set(activos.concat(paso.item ? [paso.item.id] : []))], estado: 'corriendo', msg: '', cupos: null });
          ultimoEstado = pausa ? 'pausa' : 'corriendo';
          const it = paso.item || (paso.a && paso.a.item) || null;
          const id = it && it.id;
          try {
            ARM.ms = 0;
            PASO_ID = id || null;   // (0.7.2.20) si este paso pide la mano, `alternar <id>` la resuelve (alternarConMano)
            await conVista((paso.que || 'paso') + (id ? ' ' + id : ''), paso.fn);   // (H5) la vista de Leandro vuelve a donde estaba
            if (paso.que === fallos.que) fallos = { clave: '', n: 0, que: '' };
          } catch (e) {
            enEnvio = false;
            // (13-11) memoria de la caja: un envío que no salió bien (pausa, error, dudoso, aviso, bloqueo…) → la próxima la revisa entera.
            // Sólo «sin prompt» (no tocó nada) y «espera un cupo» (aplazado antes de tocar nada distinto) la conservan
            if (!(e instanceof Salteo) && !(e instanceof Aplazar && e.message === 'cupo')) CAJA = null;
            if (e instanceof Salteo) {
              if (id) await setProg(id, { estado: 'inválido', error: e.message });
              await log('Salteado ' + id + ': ' + e.message);
              continue;
            }
            if (e instanceof Aplazar) {   // pausa (o error nuevo) ANTES del clic: no salió nada; vuelve al seguir
              if (e.message === 'descarga' && paso.a) BAJA_ESPERA.set(paso.a.item.id + ':' + paso.a.campo, levantadas);   // (0.7.2.34) sólo ÉL espera el Seguir
              await limpiar();
              await log('· ' + (id || paso.que) + (e.message === 'producto' ? ' espera la subida de ' + X.producto_nombre + ' (no salió nada)'
                : e.message === 'cupo' ? ' espera un cupo de Flow (no salió nada)'
                  : e.message === 'saldo' ? ' espera el cambio de cuenta (saldo; no salió nada)'
                    : e.message === 'bloqueo' ? ' espera el reintento del bloqueo de Flow (no salió nada)'
                      : e.message === 'cuenta-vista' ? ' vuelve a la cola: recién veo la cuenta y el plan decide de nuevo (no salió nada)'
                        : e.message === 'modelos' ? ' espera: los Nano Banana tienen su límite diario en esta cuenta (no salió nada)'
                          : e.message === 'modelo-no' ? ' vuelve a la cola: sale con el Nano Banana siguiente (no salió nada)'
                            : e.message === 'oculta' ? ' vuelve a la cola: la pestaña de Flow se ocultó antes del clic (no salió nada)'
                              : e.message === 'alternado' ? ' salteado mientras esperaba la mano: lo dejo (no salió nada)' : ' queda para cuando sigas (no salió nada)'));
              continue;
            }
            if (e instanceof PorLimite) continue;   // (27-10 v2j) ya volvió a la cola (0.7.2 T5: decidirLimite, cupos o bloqueo)
            if (e instanceof PorNada) continue;   // (0.7.2 T2) la imagen sin nada ya volvió a la cola (una vez)
            if (e instanceof Bloqueo) continue;   // (0.7.2 T3) actividad inusual sin nada: ya volvió a la cola (porInusual) y manda la máquina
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
            PASO_ID = null;
          }
          continue;
        }
        const vuelo = enVuelo();
        const dudosos = gruposActivos().filter((a) => a.g.clic && !a.g.llegada);
        // (0.7.2.42) los VENCIDOS (más de ext.dudoso_tope_s desde el clic) se miran aunque haya algo en vuelo: antes sólo con la
        // corrida vacía, y con envíos generando no llegaba nunca a mirarlos
        const dudososVencidos = dudosos.filter((a) => !CF.dudosoFrena(a.g, Date.now(), X.dudoso_tope_s));
        const dudososFrenan = dudosos.filter((a) => !dudososVencidos.includes(a));
        if (!pausa && (!vuelo.length || dudososVencidos.length) && (await autoDudosos(dudosos))) continue;   // (0.7.2.35 A) los resuelve la corrida sola
        const pendientes = ITEMS.some((x) => { const p = PROG[x.id] || {}; return !CF.SALTEAR.includes(p.estado) && !parado(p) && !p.ambiguo && x.tipo !== 'imagen_fija'; });
        if (pausa && ultimoEstado !== 'pausa:' + pausa.motivo) {
          ultimoEstado = 'pausa:' + pausa.motivo;
          await setRun({ estado: 'pausa', msg: pausa.motivo + (vuelo.length ? ' · termino lo que ya genera (' + vuelo.length + ')' : ''), activos, cupos: null });
          await resumen(false);
        }
        // terminó: nada en vuelo, nada que elegir, ningún dudoso por llegar y (si está en pausa / bloqueo / rotando) nada pendiente
        // (0.7.2 T5) un cupo que espera SIEMPRE tiene algo nuestro en vuelo (cupoTraba cuenta sólo lo que vuela): nunca llega acá solo
        // (0.7.2 T2) un reintento del fallo pasajero esperando su hora también es trabajo que queda
        const reint = ITEMS.filter((x) => esperaReintento(PROG[x.id]));
        if (!B1080 && !vuelo.length && !quedan.length && !dudosos.length && !reint.length && !((pausa || rotar || bloqVivo() || enLimiteAca() || retenerOculta() || RITMO.hasta > Date.now()) && pendientes)) break;   // (0.7.1) + rotar · (0.7.2 T3) + el bloqueo y la cuenta «en límite» · (0.7.2.14 A) + la pestaña oculta
        if (pausa) { await recordar(); await dormir(1000 * Math.max(1, Math.min(5, T.poll_s || 5))); continue; }
        // (v2k) orden de lo que se dice: dudoso > elección de Leandro > bloqueo > cupos > reintentos (el bloqueo se suma al final)
        const limTxt = bloqTxt();   // (0.7.2 T3) la máquina BLOQUEO
        const cu = CUPO_ESP && vuelo.length ? CUPO_ESP : null;   // (0.7.2 T5) lo primero de la cola espera un cupo de Flow
        if (OCULTA.ret && retenerOculta()) {   // (0.7.2.14 A) la pestaña oculta retiene lo nuevo: lo dice (y lo que ya genera, y lo que espera el ❤)
          const msg = MSG_OCULTA + (vuelo.length ? ' · termino lo que ya genera (' + vuelo.length + ')' : '') + (quedan.length ? ' · esperan tu elección: ' + quedan.map((q) => CF.etiqueta(q.item)).join(', ') : '');
          if (ultimoEstado !== msg) {
            ultimoEstado = msg;
            await setRun({ estado: 'espera', msg, activos, mano: false, cupos: null });
          }
        } else if ((dudososFrenan.length || (dudosos.length && !quedan.length)) && !vuelo.length) {   // un dudoso que frena va antes que una elección (uno vencido, después)
          const img = dudososFrenan.some((a) => a.g.tipo === 'imagen');   // imagen dudosa: tampoco salen videos (H2)
          const tope = Math.round((Number(X.dudoso_tope_s) || 300) / 60);
          const msg = (dudososFrenan.length ? 'Dudoso: ' + dudososFrenan.map((a) => CF.etiqueta(a.item)).join(', ') + (img ? ' — resolvelo para seguir con los videos' : ' — no mando envíos nuevos hasta que lo resuelvas') + ' (a los ' + tope + ' min deja de frenar)'
            : 'Dudoso en su lugar (ya no frena la cola; la corrida lo mira sola): ' + dudososVencidos.map((a) => CF.etiqueta(a.item)).join(', '))
            + ' (mirá Flow; si no salió nada, tocá su fila en el panel · Claude: `reintentar <id>` mira Flow y lo reenvía si no salió nada, `alternar <id>` lo saltea)' + (limTxt ? ' · ' + limTxt : '');
          if (ultimoEstado !== msg) {
            ultimoEstado = msg;
            await setRun({ estado: 'espera', msg, activos, mano: false, cupos: null });
            await resumen(false);
          }
        } else if (quedan.length && !vuelo.length) {
          const msg = 'Esperan tu elección: ' + quedan.map((q) => CF.etiqueta(q.item)).join(', ') + (limTxt ? ' · ' + limTxt : '');
          if (ultimoEstado !== msg) {
            ultimoEstado = msg;
            await setRun({ estado: 'espera', msg, activos, mano: false, cupos: null });
            await resumen(false);
            await manifiestosCorrida(true);
          }
        } else if (limTxt) {
          const msg = limTxt;
          if (ultimoEstado !== msg) {
            ultimoEstado = msg;
            await setRun({ estado: 'espera', msg, activos, mano: false, cupos: null });
          }
        } else if (cu) {   // (0.7.2 T5, BRIEF §2.5) sigue CORRIENDO: lo nuestro genera y lo que espera sale apenas termine algo
          const it = ITEMS.find((x) => x.id === cu.id);
          const msg = cupoMsg(cu) + (it ? ' · ' + CF.etiqueta(it) + ' espera un cupo' : '');
          if (ultimoEstado !== msg) {
            ultimoEstado = msg;
            await setRun({ estado: 'corriendo', msg, activos, cupos: { cuenta: CF.usuario(CUENTA || '?'), tipo: cu.k, ya: cu.ya, tope: cu.tope, item: cu.id, etiqueta: it ? CF.etiqueta(it) : null } });
          }
          if (((PROG[cu.id] || {}).limite || null) !== FILA_CUPO) await setProg(cu.id, { limite: FILA_CUPO });
        } else if (reint.length && !vuelo.length) {   // (0.7.2 T2) sólo quedan reintentos del fallo pasajero esperando su hora
          const msg = '⏳ fallo pasajero de Flow (no cobra): ' + reint.map((x) => { const r = PROG[x.id].reintento; return CF.etiqueta(x) + ' reintento ' + r.k + ' de ' + (r.n || 10) + ' a las ' + CF.hora(new Date(r.ms)).slice(11, 16); }).join(' · ');
          if (ultimoEstado !== msg) {
            ultimoEstado = msg;
            await setRun({ estado: 'espera', msg, activos, mano: false, cupos: null });
          }
        } else if (ultimoEstado !== 'corriendo') {
          ultimoEstado = 'corriendo';
          await setRun({ estado: 'corriendo', msg: '', activos, cupos: null });
        }
        await recordar();
        const v0 = OCULTA.vuelta;
        await dormir(1000 * Math.max(1, Math.min(5, T.poll_s || 5)), () => OCULTA.vuelta !== v0);   // (0.7.2.14 A) volvió la pestaña: ya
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
      avisarOculta();   // (0.7.2.13) sin corrida, sin tic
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
      await cerrarFondo().catch(() => {});   // (0.7.0)
      await S.set({ opciones: null });
      revisarElecciones.firma = '';
      await bg({ type: 'soltar' });
      // (fusión G, revisión RC F6) si la corrida NUEVA ya arrancó (este cierre tardó más que el tope de 10 s de CIERRE), lo restaurado
      // es SUYO: el cierre viejo no lo borra · (0.7.2 T5) nadie espera un cupo (los topes aprendidos quedan en cuentas[].cupos)
      if (!corriendo) await setRun({ cupos: null });
      if (!corriendo) { await guardarBloq(); if (!corriendo) { BLOQ.clear(); await setRun({ bloqueo: null }); } }   // (0.7.2 T3) bloqMem queda: el próximo arranque lo restaura
      if (frenadaAhora && !corriendo) empezarVistazo();
      DRENAJE.then(cerrado, cerrado);   // (0.6.1 fusión G) recién acá la próxima corrida arranca (CIERRE)
    }
  }

  // ------------------------------------------------------------------ (0.7.2 T5) CUPOS DE FLOW (BRIEF §2.5, 04-11 c)
  // El LIM de 0.7.1 (espera por reloj creciente, envío de PRUEBA, ritmo entre envíos, tope de 50 min, limMem) ya no existe. Leandro:
  // «se cuenta por GENERACIÓN = tarjeta; ×1 ocupa 1, ×3 ocupa 3; el tope se aprende por cuenta y tipo». Un envío nuestro RECHAZADO
  // por el límite general (sus tarjetas lo dicen, o «no salió nada» con el aviso a la vista) → decidirLimite (abajo, con reencolar):
  // · había generaciones NUESTRAS en curso en esta cuenta cuando salió su clic (g.antes, sin las que Flow también rechazó) → CUPOS:
  //   tope[cuenta][su tipo] = min(tope, las de su tipo). El ítem vuelve a la cola sin reloj (sí suma al tope por ítem
  //   limite_max_reintentos)
  // · nada nuestro en curso DE SU TIPO (aunque haya del otro) → la máquina BLOQUEO de ese tipo (abajo). (revisión M1) Antes, con 0
  //   de su tipo y algo del otro, aprendía un tope 'total' (imágenes + videos): con las imágenes trabadas y 3 videos en curso bajaba
  //   3 → 2 → 1 y dejaba los videos de a uno 6 h. Ya no se aprende ni se mira (uno guardado por una versión anterior no frena nada)
  // Con tope: un envío de n generaciones sale sólo si lo de su clase en curso + n ≤ tope (y vuelo < aLaVez); con 0 en curso sale
  // siempre (también si n > tope). Lo en curso se CALCULA de las tarjetas de lo que vuela (no hay contador aparte): cada una que
  // termina o falla libera su cupo, así que un cupo que espera SIEMPRE tiene algo nuestro en vuelo (nunca traba una corrida vacía).
  // El tope vive en cuentas[].cupos[imagen|video] = {tope, ms, hasta, t, n}: se olvida a los cupos_olvido_s (6 h, Leandro
  // 05-11 #12) y nunca sube solo. Un aviso de límite que no rechaza nada (el toast del 27-10 13:14) no hace NADA.
  const tipoK = (tipo) => (tipo === 'video' ? 'video' : 'imagen');
  const otroK = (t) => (t === 'video' ? 'imagen' : 'video');
  const hhmmDe = (ms) => CF.hora(new Date(ms)).slice(11, 16);
  const minTxt = (ms) => (ms >= 60e3 ? Math.round(ms / 6000) / 10 + ' min' : Math.round(ms / 1000) + ' s');
  const tipoTxt = (tipo) => (tipo === 'video' ? 'los videos' : 'las imágenes');
  const ningunoTxt = (tipo) => (tipo === 'video' ? 'ningún video nuestro' : 'ninguna imagen nuestra');   // (revisión M1)
  const olvidoCupos = () => (Number.isFinite(V.cupos_olvido_s) ? V.cupos_olvido_s : 21600) * 1000;
  const FILA_CUPO = '⏳ espera un cupo de Flow';
  let CUPO_ESP = null;   // lo que plan() dejó esperando un cupo en esta vuelta: {k, tope, ya, tipo, id}
  // (0.7.2.18, 13-11) el RITMO de UNA pestaña (PROCEDIMIENTO §3b = cupos_flow.UNA_PESTANA; selectores-v2.json `ritmo_video`, CF.ritmo):
  // desde = videos enviados desde la última pausa (un ×2 cuenta 2) · hasta = fin de la pausa en curso (ms). Cada corrida empieza en 0
  let RITMO = { desde: 0, hasta: 0 };
  // (0.7.2.42, Leandro 29-11) RITMO POR MINUTO (ext.ritmo_minuto, CF.ritmoMinuto): cada minuto una tanda de 3 videos mandados seguidos
  // (1-3 s entre uno y otro) y, aparte, una de 3 imágenes; ≤ vuelo_max (6) videos generándose. TANDA = la tanda en curso de cada tipo
  // (se anota al clic: tandaAnotarTipo). null/false = como antes (a la vez + pausa_entre_envios_s + la pausa cada 15 videos)
  const RMIN = () => (X.ritmo_minuto && (X.ritmo_minuto.videos || X.ritmo_minuto.imagenes) ? X.ritmo_minuto : null);
  let TANDA = { video: { inicio: 0, n: 0 }, imagen: { inicio: 0, n: 0 } };
  function tandaAnotarTipo(tipo) {
    const t = tipoK(tipo);
    if (RMIN()) TANDA[t] = CF.tandaAnotar(TANDA[t], Date.now(), RMIN(), t);
  }
  // (0.7.2.45, Leandro 29-11, 2.º cambio: la tanda siguiente sale apenas la anterior TERMINA DE GENERARSE; la bajada 1080p va en
  // paralelo) los envíos de ESE tipo todavía GENERÁNDOSE (en gruposActivos y sin g.completo); los parados (error / dudoso, esperan
  // la mano de Leandro) no traban la tanda siguiente
  const sinGenerar = (t) => gruposActivos().filter((a) => (a.campo === 'g_vid' ? 'video' : 'imagen') === t && !parado(a.p) && !a.g.completo).length;
  // null = sale · {tanda: true} = espera el minuto, la bajada de la tanda anterior o el tope de videos en vuelo
  function tandaTraba(tipo, copias) {
    const r = RMIN();
    if (!r) return null;
    const t = tipoK(tipo);
    const vuelo = t === 'video' ? sumaCurso(enCursoLista(false)).video : 0;
    const d = CF.ritmoMinuto(r, TANDA[t], Date.now(), vuelo, copias, t, sinGenerar(t));
    return d.sale ? null : { tanda: true, espera_ms: d.espera_ms, vuelo: !!d.vuelo, generacion: !!d.generacion };
  }
  // null = sale · {ritmo: true} = espera (videos nuestros en curso de ESTA cuenta) · si toca la pausa, la arranca acá y lo anota
  function ritmoTraba(it) {
    const r = V.ritmo_video;
    if (!r) return null;
    const enCurso = sumaCurso(enCursoLista(false)).video;
    // (0.7.2.42) con el ritmo por minuto, la pausa cada ~15 videos sobra (el minuto ya espacia): sólo el tope de en curso
    const d = CF.ritmo(RMIN() ? { ...r, pausa_cada: null } : r, enCurso, copiasDe(it), RITMO.desde);
    if (d.pausa) {
      const s = azar(r.pausa_s || [35, 50]);
      RITMO = { desde: 0, hasta: Date.now() + s * 1000 };
      log('⏸ ritmo: ' + r.pausa_cada + ' videos desde la última pausa → pausa de ' + Math.round(s) + ' s (las imágenes no esperan)');
      return { ritmo: true, pausa: true };
    }
    return d.sale ? null : { ritmo: true, tope: d.tope, ya: enCurso };
  }
  const RECH_LIM = new Set();   // seq de los envíos que Flow rechazó por el límite: no ocupaban cupo (no cuentan para el tope de otro)
  function cupoDe(e, k) {   // el tope vigente de esa cuenta y clase (imagen | video | total), o null
    const c = (((e && CTAS[e]) || {}).cupos || {})[k];
    return c && Number.isFinite(c.tope) && c.tope >= 1 && Number.isFinite(c.ms) && Date.now() - c.ms < olvidoCupos() ? c : null;
  }
  const cupoTxt = (k, n) => n + ' ' + (k === 'video' ? (n === 1 ? 'video' : 'videos') : k === 'imagen' ? (n === 1 ? 'imagen' : 'imágenes') : n === 1 ? 'generación' : 'generaciones');
  const cupoMsg = (c) => 'cupos: ' + c.ya + '/' + c.tope + ' ' + (c.k === 'video' ? 'videos' : c.k === 'imagen' ? 'imágenes' : 'generaciones (imágenes y videos)')
    + ' en curso (tope de Flow en ' + CF.usuario(CUENTA || '?') + ')';
  // las tarjetas EN CURSO (Queued incluidas) de un envío en vuelo: de la grilla ahora (ts) o las que contó observar() en su vuelta
  function cursoDe(a, ts) {
    const vivas = ts ? (a.m.anclas || []).filter((A) => A.isConnected) : [];
    if (vivas.length) return ts.filter((t) => t.clase === 'curso' && vivas.some((A) => ligado(A, t.root))).length;
    return a.m.curso && a.m.curso.seq === a.g.seq ? a.m.curso.n : a.g.nAnclas || a.g.n || 1;
  }
  // lo NUESTRO en curso en esta cuenta, por envío: [{seq, k, n}] (sólo lo que vuela: llegó y no terminó ni falló)
  function enCursoLista(fresco) {
    const ts = fresco ? tiles() : null;
    const out = [];
    for (const a of enVuelo()) {
      const g = a.g;
      if (g.fallo || (g.cuenta || null) !== (CUENTA || null)) continue;
      const n = cursoDe(a, ts);
      if (n > 0) out.push({ seq: g.seq, k: tipoK(g.tipo), n });
    }
    return out;
  }
  const sumaCurso = (l) => { const o = { imagen: 0, video: 0 }; for (const x of l || []) o[x.k === 'video' ? 'video' : 'imagen'] += x.n; return o; };
  function cupoTraba(tipo, n, fresco) {   // null = sale · {k, tope, ya, tipo} = espera un cupo (fresco: de la grilla ahora)
    if (!CUENTA) return null;
    const t = tipoK(tipo);
    const ec = sumaCurso(enCursoLista(!!fresco));
    for (const k of [t]) {   // (revisión M1) sólo el de SU tipo: un 'total' guardado por la 0.7.2.11 o antes no frena nada
      const c = cupoDe(CUENTA, k);
      if (!c) continue;
      const ya = ec[t];
      if (ya > 0 && ya + (n || 1) > c.tope) return { k, tope: c.tope, ya, tipo: t };   // con 0 en curso sale siempre
    }
    return null;
  }
  const aprenderCupo = (email, k, val) => enSerie(async () => {   // en serie con setCuenta (no pisa el saldo ni lo demás)
    const t = (await leer('cuentas')) || {};
    const c = t[email] || {};
    t[email] = { ...c, cupos: { ...(c.cupos || {}), [k]: val } };
    await S.set({ cuentas: t });
    CTAS = t;
  });

  // ------------------------------------------------------------------ (0.7.2 T3) MÁQUINA BLOQUEO (BRIEF §2.4, 04-11 b2 y e)
  // ACTIVIDAD INUSUAL (en una tarjeta nuestra, o un aviso de página NUEVO tras nuestro clic) y LÍMITE GENERAL con 0 generaciones
  // nuestras en curso (de ningún tipo; con algo en curso → CUPOS, decidirLimite). La CLAVE (inusual@cuenta frena los dos
  // tipos; limite:imagen|video@cuenta sólo el suyo, Leandro #3) no manda nada nuevo y reintenta sola: CORTO k=1..3
  // (bloqueo_cortos_s) → 1 SONDA (el ítem rechazado, primero en la cola) → sale bien (una tarjeta termina, su % se mueve, o un error
  // de OTRA clase) = LIBRE · falla = k+1. Al fallar el 3.er corto: límite en cuenta GRATIS con otra cuenta con saldo y sin límite →
  // ROTA (esta cuenta queda «en límite» limite_cuenta_olvido_s para ese tipo; antes se manda lo del otro tipo que quede acá) ·
  // inusual (nunca rota) / Ultra (nunca rota) / todas en límite → ENFRIANDO e=1..3 (bloqueo_enfriar_s) → PAUSA sólo panel.
  // Notificación con id FIJO por cuenta (colaflow-bloqueo-<usuario>): cada estado reemplaza al anterior; LIBRE la reemplaza por
  // «se destrabó» sin requireInteraction. El inusual saltea CFG.avisos (Leandro #7); el límite lo respeta.
  // Se guarda en storage 'bloqMem' y se restaura al arrancar la corrida
  const esUltra = (e) => !!((CTAS[e] || {}).ultra || CFG.ultra);   // (0.7.2 T8) la escribe marcarUltra (el LP a 0 en masBarato)
  const listaSeg = (k, def) => (Array.isArray(V[k]) && V[k].length ? V[k] : def);
  const nCortos = () => listaSeg('bloqueo_cortos_s', [30, 30, 30]).length;
  const nEnfriar = () => listaSeg('bloqueo_enfriar_s', [300, 300, 300]).length;
  const msCorto = (k) => { const a = listaSeg('bloqueo_cortos_s', [30, 30, 30]); return a[Math.min(Math.max(1, k), a.length) - 1] * 1000; };
  const msEnfriar = (e) => { const a = listaSeg('bloqueo_enfriar_s', [300, 300, 300]); return a[Math.min(Math.max(1, e), a.length) - 1] * 1000; };
  const cuentaB = () => CUENTA || '?';
  const claveBloq = (clase, tipo) => (clase === 'inusual' ? 'inusual' : 'limite:' + tipoK(tipo)) + '@' + cuentaB();
  const quienB = (B) => (B.cuenta && B.cuenta !== '?' ? CF.usuario(B.cuenta) : 'esta cuenta');
  const nidBloq = (cuenta) => 'bloqueo-' + (cuenta && cuenta !== '?' ? CF.usuario(cuenta) : 'cuenta');
  const bloqDeCuenta = () => [...BLOQ.values()].filter((B) => B.cuenta === cuentaB());
  const bloqVivo = () => bloqDeCuenta().length > 0;
  const inusualVivo = () => BLOQ.has(claveBloq('inusual'));
  const pasoB = (B) => (B.freno ? 'freno total al primer aviso' : B.fase === 'enfriando' ? 'enfriada ' + B.e + ' de ' + nEnfriar() : 'reintento ' + B.k + ' de ' + nCortos());   // (0.7.2.14 G) + el freno total
  const queB = (B) => (B.clase === 'inusual' ? 'la actividad inusual' : 'el límite de ' + tipoTxt(B.tipo));
  // la cuenta quedó «en límite» de ese tipo (se decidió rotar): no se manda ese tipo acá hasta que venza (o se cambie de cuenta)
  const enLimiteGeneral = (e, t) => { const L = ((CTAS[e] || {}).limite_general || {})[tipoK(t)]; return L && Number.isFinite(L.hasta) && L.hasta > Date.now() ? L : null; };
  // (0.7.2 T4, BRIEF §2.6) el LÍMITE DIARIO DE UN MODELO de imagen: cuentas[e].modelos_limitados = {modelo: hasta (ms)}, por
  // modelo_limitado_s (86400). Los modelos son los de V.modelos_imagen (Nano Banana 2.1 · Pro · 2 Lite)
  const modelosImg = () => (Array.isArray(V.modelos_imagen) ? V.modelos_imagen : []).filter(Boolean);
  const modoModelos = () => (V.limite_modelo_todos === 'pausa' ? 'pausa' : 'rotar');   // (Leandro 05-11, BRIEF §9 #4) rotar, salvo "pausa"
  const modelosLimitados = (e) => { const M = ((e && CTAS[e]) || {}).modelos_limitados || {}; return Object.keys(M).filter((m) => Number.isFinite(M[m]) && M[m] > Date.now()); };
  const limitadoEn = (e, m) => modelosLimitados(e).some((x) => norm(x) === norm(m));
  function modelosTodos(e) {   // TODOS los Nano Banana limitados en e → {hasta (el primero que vence), t, s, modelos: true} · si no, null
    const ms = modelosImg();
    if (!e || !ms.length) return null;
    const M = (CTAS[e] || {}).modelos_limitados || {};
    let hasta = Infinity;
    for (const m of ms) {
      const k = Object.keys(M).find((x) => norm(x) === norm(m));
      const h = k ? M[k] : NaN;
      if (!(Number.isFinite(h) && h > Date.now())) return null;
      hasta = Math.min(hasta, h);
    }
    return { hasta, t: 'imagen', s: 'los ' + ms.length + ' Nano Banana con su límite diario', modelos: true };
  }
  // el modelo de imagen de un ítem en la cuenta e: el elegido (ítem › panel › selectores.json, por defecto Nano Banana 2.1) y después
  // el resto de modelos_imagen, sin repetir y sin los limitados ahí · null = ninguno libre
  function modeloImagenPara(item, e) {
    const vistos = new Set();
    for (const m of [item.modelo_imagen || CFG.modeloImagen || X.modelo_imagen, ...modelosImg()]) {
      if (!m || vistos.has(norm(m))) continue;
      vistos.add(norm(m));
      if (!limitadoEn(e, m)) return m;
    }
    return null;
  }
  // el modelo que nombra el aviso («daily limit for Nano Banana Pro generations», limite_modelo_regex) → el de modelos_imagen con
  // ese nombre · null (sin nombre capturable, o uno que no está en la lista: usa el del envío, g.modelo)
  // (revisión T4 #4) Flow lo escribe CON el 🍌 delante («daily limit for 🍌 Nano Banana Pro generations»): sin sacar el ícono
  // (sinIcono, como en el menú de modelos) no coincidía con ninguno y siempre se limitaba el del envío
  function modeloDelAviso(texto) {
    let cap = null;
    try { const r = rx(AV().limite_modelo_regex || 'daily limit for (.+?) generations', 'i').exec(String(texto || '')); cap = r && r[1] ? norm(sinIcono(r[1])) : null; } catch (e) { cap = null; }
    return cap ? modelosImg().find((m) => norm(m) === cap) || null : null;
  }
  // con limite_modelo_todos = "rotar", una cuenta con TODOS los Nano Banana limitados queda «en límite» de las imágenes: el mismo camino
  // que el límite general de T3 (las imágenes no salen ahí, primero sale lo del otro tipo y después rota, motivo 'modelos'). Con
  // "pausa", no: la imagen siguiente no encuentra modelo (modeloImagenPara) y pausa (modelosAgotados)
  const enLimiteCuenta = (e, t) => enLimiteGeneral(e, t) || (tipoK(t) === 'imagen' && modoModelos() === 'rotar' ? modelosTodos(e) : null);
  const enLimiteAca = () => !!CUENTA && ['imagen', 'video'].some((t) => enLimiteCuenta(CUENTA, t));   // (fin de la corrida: es trabajo que espera)
  function msgBloq(B) {
    if (B.freno) return '🛑 Flow avisa actividad inusual en ' + quienB(B) + ': freno total, no mando nada (seguís vos desde el panel, o Claude avisándote)';   // (0.7.2.14 G · 0.7.2.15)
    if (B.fase === 'pausa') return '⏸ Flow sigue con «' + B.s + '» en ' + quienB(B) + ': pausa (seguí vos, desde el panel)';
    const h = hhmmDe(B.hasta);
    return B.clase === 'inusual' ? '⚠ Flow avisa actividad inusual en ' + quienB(B) + ': no mando nada más ahí; ' + pasoB(B) + ' a las ' + h
      : '⏳ Flow dice «' + B.s + '» en ' + quienB(B) + ' (' + tipoTxt(B.tipo) + ', ' + (B.otro ? 'sin ' + ningunoTxt(B.tipo) + ' en curso; ' + tipoTxt(otroK(B.tipo)) + ' siguen' : 'sin nada nuestro en curso') + '): no mando ' + tipoTxt(B.tipo) + ' ahí; ' + pasoB(B) + ' a las ' + h;
  }
  const bloqTxt = () => {
    const ms = bloqDeCuenta().map(msgBloq);
    for (const t of ['imagen', 'video']) {
      const L = enLimiteCuenta(CUENTA, t);
      if (L) ms.push((L.modelos ? '🍌 ' + CF.usuario(CUENTA) + ' con ' + L.s + ' (el primero vuelve ' + CF.aLasTxt(L.hasta) : '⏳ ' + CF.usuario(CUENTA) + ' en límite de ' + tipoTxt(t) + ' (' + CF.aLasTxt(L.hasta, true)) + '): ' + (porTipoR(rotar) ? 'paso a otra cuenta apenas no quede nada que mandar ni en vuelo acá' : 'no hay otra cuenta con saldo y sin límite; espero a que venza'));
    }
    return ms.join(' · ');
  };
  const notaBloq = (B) => (!B ? '⏳ bloqueo de Flow: vuelve a la cola' : B.fase === 'pausa' ? '⏸ bloqueo de Flow: espera tu Seguir' : '⏳ ' + (B.clase === 'inusual' ? 'actividad inusual' : 'límite de uso') + ': lo reintento a las ' + hhmmDe(B.hasta) + ' (' + pasoB(B) + ')');
  function avisoBloq(B, titulo, texto, suave) {
    if (B.clase !== 'inusual' && CFG.avisos === false) return;
    bg({ type: 'avisar', clave: nidBloq(B.cuenta), titulo, texto, suave: !!suave });
  }
  // run.bloqueo (la fila ámbar del panel, panel.js filaBloqueo): la clave más relevante de ESTA cuenta
  function fotoBloq() {
    const Bs = bloqDeCuenta();
    if (!Bs.length) return null;
    const B = Bs.find((x) => x.fase === 'pausa') || Bs.find((x) => x.clase === 'inusual') || Bs.slice().sort((a, b) => a.hasta - b.hasta)[0];
    const enf = B.fase === 'enfriando';
    return { clase: B.clase, clave: B.clave, cuenta: B.cuenta, tipo: B.tipo, fase: B.fase, k: enf ? B.e : B.k, n: enf ? nEnfriar() : nCortos(), ms: B.hasta,
      flow: String(B.texto || '').slice(0, 300), msg: msgBloq(B), t: B.desde, item: B.item || null, otras: Bs.length - 1 };
  }
  function guardarBloq() {
    const b = [...BLOQ.values()].map((B) => ({ ...B, golpes: (B.golpes || []).slice(-20) }));
    let g = Promise.resolve();
    try { g = Promise.resolve(S.set({ bloqMem: { ms: Date.now(), b } })).catch(() => {}); } catch (e) { /* pestaña huérfana */ }
    return Promise.all([g, setRun({ bloqueo: fotoBloq() }).catch(() => {})]);
  }
  // (revisión T1-T3 #8) clave propia (limite_olvido_s era del LIM de 0.7.1, que T5 sacó)
  const olvidoBloq = () => (V.bloqueo_olvido_s || 600) * 1000;
  async function restaurarBloq() {   // al arrancar: lo que dejó la corrida anterior (recarga, F5, Frenar + Empezar). La PAUSA final no vuelve (la levantó el panel)
    BLOQ.clear();
    const m = await leer('bloqMem');
    const now = Date.now();
    const olvido = olvidoBloq();
    for (const B of (m && Array.isArray(m.b) ? m.b : [])) {
      if (!B || typeof B.clave !== 'string' || !Number.isFinite(B.hasta) || B.fase === 'pausa' || now - B.hasta > olvido) continue;
      BLOQ.set(B.clave, { ...B, hasta: Math.min(B.hasta, now + msEnfriar(99)), golpes: Array.isArray(B.golpes) ? B.golpes : [], sonda: B.sonda || null });
    }
    if (bloqVivo()) await log('⏳ recupero el bloqueo que había antes de cortar (recarga · F5 · Frenar): ' + bloqTxt() + ' — no mando nada de eso antes de hora');
    if (CUENTA) await adoptarBloqSinCuenta();
    await guardarBloq();
  }
  // (0.7.2 T4 · revisión T1-T3 #7) un golpe ANTES de ver la cuenta (el avatar se pintó tarde) quedó en la clave «…@?», que
  // bloqDeCuenta no ve: al conocer la cuenta, esa clave pasa a ser SUYA (si ya tenía la misma, se UNEN: unirBloq).
  // CHOQUE: se adopta la cuenta que se ve al arrancar; si el «?» venía de otra, frena de más acá (una sonda), nunca manda de más
  async function adoptarBloqSinCuenta() {
    for (const [k, B] of [...BLOQ]) {
      if (!B || B.cuenta !== '?') continue;
      BLOQ.delete(k);
      const clave = k.replace(/@\?$/, '@' + CUENTA);
      const ya = BLOQ.get(clave);
      BLOQ.set(clave, ya ? { ...unirBloq(ya, B), clave, cuenta: CUENTA } : { ...B, clave, cuenta: CUENTA });
      await log('· el bloqueo de antes de ver la cuenta (' + (B.clase === 'inusual' ? 'actividad inusual' : 'límite de ' + tipoTxt(B.tipo)) + ') es de ' + CF.usuario(CUENTA));
    }
  }
  // (revisión T4 #10) dos claves de la misma cuenta (la de antes de cortar y la «@?» de un aviso nuevo antes del avatar): queda la MÁS
  // AVANZADA (pausa > enfriando > corto; después la enfriada y el reintento) con el «hasta» más tarde, los golpes de las dos y la
  // sonda en vuelo de cualquiera. Antes, la de «hasta» más tarde pisaba todo: un reintento 1 nuevo borraba una enfriada (la máquina
  // volvía a k=1: ≤ 6 sondas más con actividad inusual) y la sonda en vuelo de la vieja ya no se reconocía
  const rangoBloq = (B) => ({ pausa: 3, enfriando: 2, corto: 1 }[B.fase] || 0) * 1e6 + (B.e || 0) * 1e3 + (B.k || 0);
  function unirBloq(a, b) {
    const [m, o] = rangoBloq(b) > rangoBloq(a) ? [b, a] : [a, b];
    return { ...m, hasta: Math.max(m.hasta || 0, o.hasta || 0), golpes: [...new Set([...(a.golpes || []), ...(b.golpes || [])])],
      sonda: m.sonda || o.sonda || null, item: m.item || o.item || null, texto: m.texto || o.texto || '' };
  }
  async function textoMemBloq() {   // para el aviso de la pausa tras recargar
    try {
      const m = (await leer('bloqMem')) || {};
      const vivos = (m.b || []).filter((B) => B && Number.isFinite(B.hasta) && Date.now() - B.hasta < olvidoBloq());
      const bs = vivos.filter((B) => B.fase !== 'pausa');
      const qn = (B) => (B.clase === 'inusual' ? 'actividad inusual' : 'límite de ' + tipoTxt(B.tipo));
      // (revisión T1-T3 #5) recargar en la PAUSA final del bloqueo: el aviso lo dice (la pausa final no se restaura; sigue sólo Leandro)
      const ps = vivos.filter((B) => B.fase === 'pausa');
      return (ps.length ? ' · venía de la pausa final del bloqueo de Flow (' + ps.map((B) => qn(B) + (B.cuenta && B.cuenta !== '?' ? ' en ' + CF.usuario(B.cuenta) : '')).join(' · ') + '): mirá Flow antes de seguir' : '')
        + (bs.length ? ' · había un bloqueo de Flow (' + bs.map((B) => qn(B) + ', reintento desde las ' + hhmmDe(B.hasta)).join(' · ') + '): el Seguir lo respeta' : '');
    } catch (e) { return ''; }
  }
  function limpiarBloq(motivo) {   // Seguir del panel con la corrida viva y el bloqueo puesto: vuelve a LIBRE y manda ya
    const Bs = bloqDeCuenta();
    if (!Bs.length) return false;
    for (const B of Bs) BLOQ.delete(B.clave);
    log('· ' + motivo + ' (' + Bs.map((B) => queB(B) + ', ' + pasoB(B)).join(' · ') + ')');
    guardarBloq();
    return true;
  }
  function limpiarFreno(motivo) {   // (0.7.2.15) el Seguir del puente con el FRENO TOTAL: sólo las claves del freno (un límite sigue con su hora)
    const Bs = bloqDeCuenta().filter((B) => B.freno);
    if (!Bs.length) return false;
    for (const B of Bs) BLOQ.delete(B.clave);
    log('· ' + motivo + ' (' + Bs.map((B) => queB(B) + ', ' + pasoB(B)).join(' · ') + ')');
    guardarBloq();
    return true;
  }
  // el estado de una clave para mandar: 'pausa' | 'sonda' (la suya está en vuelo) | 'espera' (antes de hora) | 'listo' (sale UNA sonda)
  function estadoB(B) {
    if (B.fase === 'pausa') return 'pausa';
    const sd = B.sonda;
    if (sd) {
      const now = Date.now();
      const viva = now - sd.ms < 10e3 || gruposActivos().some((a) => a.item.id === sd.id && a.g.seq === sd.seq && !a.g.completo && !parado(a.p));
      if (viva && now < sd.ms + limiteDe(sd.tipo || B.tipo || 'imagen') + 2 * (V.limite_nada_s || 60) * 1000) return 'sonda';
      log('· la sonda de ' + queB(B) + ' (' + sd.id + ') ya no está en vuelo sin decir nada: la próxima es otra sonda').catch(() => {});
      B.sonda = null;
      guardarBloq();
    }
    return Date.now() < B.hasta ? 'espera' : 'listo';
  }
  // ¿sale un envío NUEVO de ese tipo en esta cuenta? → null (sí) · 'listo' (sí: es la SONDA) · 'sonda' | 'espera' | 'pausa' | 'rotar' (no)
  function bloqTraba(tipo) {
    const t = tipoK(tipo);
    const orden = ['listo', 'sonda', 'espera', 'rotar', 'pausa'];
    let peor = null;
    const sube = (r) => { if (r && (!peor || orden.indexOf(r) > orden.indexOf(peor))) peor = r; };
    for (const B of bloqDeCuenta()) if (B.clase === 'inusual' || B.tipo === t) sube(estadoB(B));
    if (CUENTA && enLimiteCuenta(CUENTA, t)) sube('rotar');
    return peor;
  }
  const bloqNoSale = (tipo) => { const r = bloqTraba(tipo); return r && r !== 'listo' ? r : null; };
  // el ítem que va primero como sonda (el rechazado) para ese tipo, si alguna clave está 'listo'
  function itemSonda() {
    for (const B of bloqDeCuenta()) if (B.item && !B.sonda && B.fase !== 'pausa' && Date.now() >= B.hasta) return B.item;
    return null;
  }
  function marcarSonda(id, seq, tipo) {   // el clic sale: este envío es la sonda de las claves 'listo' de su tipo
    const t = tipoK(tipo);
    const Bs = bloqDeCuenta().filter((B) => (B.clase === 'inusual' || B.tipo === t) && estadoB(B) === 'listo');
    if (!Bs.length) return;
    for (const B of Bs) B.sonda = { id, seq, ms: Date.now(), tipo: t };
    log('· ' + id + ': SONDA de ' + Bs.map((B) => queB(B) + ' (' + pasoB(B) + ')').join(' y ') + ' en ' + quienB(Bs[0]) + ': no mando nada más ahí hasta ver cómo sale').catch(() => {});
    guardarBloq();
  }
  function soltarSonda(id, seq) {   // el último vistazo aplazó el clic: no salió
    let cambio = false;
    for (const B of BLOQ.values()) if (B.sonda && B.sonda.id === id && B.sonda.seq === seq) { B.sonda = null; cambio = true; }
    if (cambio) guardarBloq();
  }
  const titB = (B) => (B.clase === 'inusual' ? 'Cola Flow: Flow avisa actividad inusual' : 'Cola Flow: límite de uso de Flow');
  // un envío nuestro chocó con el bloqueo (su tarjeta, o «no salió nada» con el aviso a la vista) · envio: {id, seq} o null (aviso suelto)
  // · otro: (revisión M1, límite) cuántas generaciones nuestras DEL OTRO TIPO había en curso al clic (siguen: no se frenan)
  function bloqueoGolpe(clase, tipo, envio, texto, s, itemId, otro) {
    CAJA = null;   // (13-11) memoria de la caja: un aviso de Flow (inusual, límite) → la próxima la revisa entera
    const clave = claveBloq(clase, tipo);
    const id = envio ? envio.id + '#' + envio.seq : null;
    const now = Date.now();
    let B = BLOQ.get(clave);
    if (B && id && B.golpes.includes(id)) return B;   // el mismo envío ya golpeó: varias tarjetas en la misma ventana = UN intento
    const flow = String(texto || '').slice(0, 300);
    // (0.7.2.42, regla de Leandro 28-11) «actividad inusual» en la tarjeta de UN envío nuestro = se reintenta ESE ítem y la cola SIGUE:
    // ni FRENO TOTAL ni la máquina BLOQUEO (Flow se recupera solo). El ítem vuelve a la cola por porInusual/reencolar, que CUENTA el
    // reintento (tope V.limite_max_reintentos, 10: nunca para siempre). Sin envío (un aviso de página suelto) = como antes. Freno de
    // verdad sólo desafío / captcha / costo ≠ 0 (señalCuenta). V.inusual_tarjeta_reintenta false = como 0.7.2.41
    if (clase === 'inusual' && envio && V.inusual_tarjeta_reintenta !== false && !B) {
      const k = 'inu-tarjeta:' + id;
      if (!INU_TARJ.has(k)) { INU_TARJ.add(k); log('↻ Flow dice actividad inusual en ' + (itemId || envio.id) + ': «' + flow.slice(0, 160) + '» — reintento ESE ítem y sigo con la cola (regla 28-11: no frena)').catch(() => {}); }
      return null;
    }
    // (0.7.2.14 G) el PRIMER inusual (una clave nueva, o una de T3 que no llegó a su pausa): FRENO TOTAL, sin sonda
    if (clase === 'inusual' && inuFreno() && (!B || B.fase !== 'pausa')) return frenoInusual(B, clave, id, flow, s, itemId || (envio && envio.id) || null);
    if (!B) {
      B = { clave, clase, tipo: clase === 'inusual' ? null : tipoK(tipo), cuenta: cuentaB(), fase: 'corto', k: 1, e: 0, hasta: now + msCorto(1),
        s: s || (clase === 'inusual' ? 'actividad inusual' : 'limite de uso'), texto: flow, item: itemId || (envio && envio.id) || null, sonda: null, golpes: id ? [id] : [], t0: now, desde: hora(),
        otro: clase === 'inusual' ? 0 : Math.max(0, Number(otro) || 0) };
      BLOQ.set(clave, B);
      const h = hhmmDe(B.hasta);
      if (clase === 'inusual') {
        log('⚠ Flow avisa actividad inusual en ' + quienB(B) + ': «' + flow.slice(0, 200) + '». No mando nada más ahí; reintento 1 de ' + nCortos() + ' a las ' + h + (B.item ? ' (con ' + B.item + ')' : ''));
        avisoBloq(B, titB(B), 'En ' + quienB(B) + '. No cambio de cuenta. Reintento a las ' + h + ' (1 de ' + nCortos() + ').');
      } else {
        const sig = !esUltra(B.cuenta) && candidata(0, B.cuenta, [], B.tipo);
        // (revisión M1) con generaciones del OTRO tipo en curso: «no hay ninguna imagen nuestra en curso (2 videos sí: siguen)»
        const sigue = B.otro ? ' (' + cupoTxt(otroK(B.tipo), B.otro) + ' sí: ' + (B.otro === 1 ? 'sigue' : 'siguen') + ')' : '';
        log('⏳ Flow dice «' + B.s + '» en ' + quienB(B) + ' (' + tipoTxt(B.tipo) + ') y no hay ' + (B.otro ? ningunoTxt(B.tipo) : 'nada nuestro') + ' en curso' + sigue + ': no mando ' + tipoTxt(B.tipo) + ' ahí; reintento 1 de ' + nCortos() + ' a las ' + h + (B.item ? ' (con ' + B.item + ')' : '') + ' · texto de Flow: «' + flow.slice(0, 160) + '»');
        avisoBloq(B, titB(B), 'En ' + quienB(B) + ' (' + tipoTxt(B.tipo) + '), sin ' + (B.otro ? ningunoTxt(B.tipo) : 'nada nuestro') + ' en curso' + sigue + '. Reintento a las ' + h + ' (1 de ' + nCortos() + '). '
          + (sig ? 'Si sigue, paso a ' + CF.usuario(sig) + '.' : 'Si sigue, enfrío ' + minTxt(msEnfriar(1)) + ' (hasta ' + nEnfriar() + ' veces).'));
      }
      guardarBloq();
      return B;
    }
    if (!B.item && itemId) B.item = itemId;
    if (id) B.golpes.push(id);
    if (flow) B.texto = flow;
    // sólo la SONDA cuenta como intento (lo que ya estaba en vuelo cuando se abrió la clave, o un aviso suelto, no avanza la cuenta)
    if (B.fase === 'pausa' || !envio || !B.sonda || B.sonda.id !== envio.id || B.sonda.seq !== envio.seq) { guardarBloq(); return B; }
    B.sonda = null;
    if (itemId) B.item = itemId;
    avanzarBloq(B);
    return B;
  }
  // (0.7.2.14 G, coordinador 06-11) PRUDENCIA: al PRIMER «actividad inusual» (en cualquier cuenta) FRENO TOTAL: ni sonda, ni reintentos,
  // ni enfriadas solas; nada más en NINGUNA cuenta y sin cambiar de cuenta (INU_RUN); lo que ya se genera se baja y se elige. Sigue
  // Leandro desde el panel o (0.7.2.15, «También Claude») Claude por el puente, que le avisa antes (`seguir --avisado`). La clave queda en
  // fase 'pausa' (como la pausa final de T3: el Seguir la limpia, limpiarBloq / limpiarFreno). CHOQUE con T3 en PROGRESO-072 §0.7.2.14.
  // inusual_freno_total false = la máquina T3
  function frenoInusual(B0, clave, id, flow, s, item) {
    const now = Date.now();
    const B = B0 || { clave, clase: 'inusual', tipo: null, cuenta: cuentaB(), k: 1, e: 0, s: s || 'actividad inusual', texto: flow, item, sonda: null, golpes: [], t0: now, desde: hora(), otro: 0 };
    Object.assign(B, { fase: 'pausa', hasta: now, sonda: null, freno: true });
    if (id && !B.golpes.includes(id)) B.golpes.push(id);
    if (flow) B.texto = flow;
    if (!B.item && item) B.item = item;
    BLOQ.set(clave, B);
    INU_RUN = { ms: now, t: hora(), cuenta: B.cuenta, permiso: false, espera: 'freno' };
    guardarInu();
    const m = '🛑 Flow avisa actividad inusual en ' + quienB(B) + ': FRENO TOTAL. No mando nada más en ninguna cuenta ni cambio de cuenta, sin reintentos ni enfriadas solas; lo que ya se genera lo bajo y se puede elegir. Seguís vos desde el panel (después de mirar Flow), o Claude avisándote antes';
    log(m + ' · texto de Flow: «' + flow.slice(0, 200) + '»' + (B.item ? ' (' + B.item + ' vuelve a la cola)' : ''));
    pausarSuave(m, 'inusual', false, null, flow, nidBloq(B.cuenta));
    if (pausa) pausa.bloq = B.clave;
    bg({ type: 'avisar', clave: nidBloq(B.cuenta), titulo: 'Cola Flow: actividad inusual — FRENO TOTAL', texto: 'En ' + quienB(B) + '. No mando nada más (en ninguna cuenta) ni cambio de cuenta. Mirá Flow; seguís vos desde el panel (o Claude, avisándote antes).' });
    guardarBloq();
    return B;
  }
  function guardarInu() {
    try { return Promise.resolve(S.set({ inuRun: INU_RUN })).catch(() => {}); } catch (e) { return Promise.resolve(); }   // pestaña huérfana
  }
  async function restaurarInu() {
    const r = await leer('inuRun');
    const olvido = (Number(V.inusual_cuenta_olvido_s) || 7200) * 1000;   // (0.7.2.15, Leandro «Freno + 2 h») antes 21600
    INU_RUN = inuFreno() && r && Number.isFinite(r.ms) && Date.now() - r.ms < olvido ? r : null;
    if (r && !INU_RUN) await S.set({ inuRun: null });   // vencido (o sin freno total): el puente ya no lo ve
    if (INU_RUN) await log('· hubo actividad inusual a las ' + String(INU_RUN.t || '').slice(11, 16) + ' en ' + CF.usuario(INU_RUN.cuenta || '?') + ': no cambio de cuenta sola (cada cambio, con un Seguir: tuyo del panel o de Claude avisándote)');
  }
  // (0.7.2.15) un Seguir / Empezar aceptado con una pausa del inusual esperando: se apaga `espera` (el puente deja de pedir --avisado)
  async function inuAtendido() {
    if (INU_RUN && INU_RUN.espera) { INU_RUN.espera = null; await guardarInu(); }
  }
  function avanzarBloq(B, sinSonda) {
    const now = Date.now();
    const por = sinSonda ? ' (' + sinSonda + ')' : ' (la sonda volvió a fallar)';
    if (B.fase === 'corto' && B.k < nCortos()) {
      B.k++;
      B.hasta = now + msCorto(B.k);
      log(msgBloq(B) + por);
      avisoBloq(B, titB(B), 'En ' + quienB(B) + (B.clase === 'inusual' ? '' : ' (' + tipoTxt(B.tipo) + ')') + '. Reintento a las ' + hhmmDe(B.hasta) + ' (' + B.k + ' de ' + nCortos() + ').');
      return guardarBloq();
    }
    if (B.fase === 'corto') {
      // (b) límite en cuenta GRATIS con otra cuenta con saldo y sin límite → ROTA (Leandro #3: antes se manda lo del otro tipo que quede acá)
      const sig = B.clase === 'limite' && !esUltra(B.cuenta) ? candidata(costoRotar(B), B.cuenta, [], B.tipo) : null;
      if (sig) return rotarPorLimite(B, sig);
      B.fase = 'enfriando';
      B.e = 1;
      B.hasta = now + msEnfriar(1);
      const pq = B.clase === 'inusual' ? 'con actividad inusual no cambio de cuenta' : esUltra(B.cuenta) ? 'cuenta Ultra: no cambio de cuenta' : 'no hay otra cuenta con saldo y sin límite';
      log(msgBloq(B) + por + ' — ' + pq);
      avisoBloq(B, titB(B), 'Enfrío ' + minTxt(msEnfriar(1)) + ' en ' + quienB(B) + ' (1 de ' + nEnfriar() + '). Pruebo a las ' + hhmmDe(B.hasta) + '.');
      return guardarBloq();
    }
    if (B.fase === 'enfriando' && B.e < nEnfriar()) {
      B.e++;
      B.hasta = now + msEnfriar(B.e);
      log(msgBloq(B) + por);
      avisoBloq(B, titB(B), 'Enfrío ' + minTxt(msEnfriar(B.e)) + ' en ' + quienB(B) + ' (' + B.e + ' de ' + nEnfriar() + '). Pruebo a las ' + hhmmDe(B.hasta) + '.');
      return guardarBloq();
    }
    // la última enfriada falló → PAUSA sólo panel («espera a Leandro»)
    B.fase = 'pausa';
    const tot = listaSeg('bloqueo_cortos_s', [30, 30, 30]).concat(listaSeg('bloqueo_enfriar_s', [300, 300, 300])).reduce((x, y) => x + y, 0) * 1000;
    const m = 'Flow sigue con «' + B.s + '» en ' + quienB(B) + ' tras ' + nCortos() + ' reintentos y ' + nEnfriar() + ' enfriadas (~' + (tot >= 60e3 ? Math.round(tot / 60e3) + ' min' : Math.round(tot / 1000) + ' s') + '). Mirá Flow y tocá Seguir';
    log('⏸ ' + m + por);
    pausarSuave(m, B.clase === 'inusual' ? 'inusual' : 'limite', true, null, B.texto, nidBloq(B.cuenta));
    if (pausa) pausa.bloq = B.clave;
    return guardarBloq();
  }
  const costoRotar = (B) => { if (B.tipo !== 'video' || !B.item) return 0; const p = PROG[B.item] || {}; return Number.isFinite(p.puntos_video) ? p.puntos_video : 0; };
  async function rotarPorLimite(B, sig) {
    const t = B.tipo;
    const olvido = (V.limite_cuenta_olvido_s || 1800) * 1000;
    const prev = ((CTAS[B.cuenta] || {}).limite_general) || {};
    const hasta = Date.now() + olvido;
    BLOQ.delete(B.clave);
    rotar = { motivo: 'limite', costo: costoRotar(B), tipo: t, id: B.item };
    await setCuenta(B.cuenta, { limite_general: { ...prev, [t]: { hasta, t: hora(), s: B.s } } });
    await log('⏳ Flow sigue con «' + B.s + '» en ' + quienB(B) + ' (' + tipoTxt(t) + ') tras ' + nCortos() + ' reintentos: queda «en límite» ' + CF.aLasTxt(hasta, true)
      + ' y paso a ' + CF.usuario(sig) + ' apenas no quede nada que mandar ni en vuelo acá');
    avisoBloq(B, titB(B), 'En ' + quienB(B) + ' (' + tipoTxt(t) + ') sigue el límite tras ' + nCortos() + ' reintentos. Paso a ' + CF.usuario(sig) + '.');
    await guardarBloq();
  }
  // LIBRE: la sonda (o un envío que había golpeado) salió bien: una tarjeta terminó, su % se movió, o vino un error de OTRA clase
  // (revisión T4 #2) soloLimite: el aviso 5 (límite diario de UN modelo) dice que Flow tomó el envío para ese modelo, nada de la
  // ACTIVIDAD INUSUAL: libera las claves de LÍMITE, y al inusual sólo le suelta la sonda (estadoB → 'listo': la próxima es otra sonda;
  // si Flow repite el inusual, la máquina avanza k → enfriadas → pausa). Antes lo borraba: salían envíos durante el inusual y,
  // con el último Nano Banana, ROTABA («inusual nunca rota», BRIEF-072:127/:298)
  function bloqueoOk(id, seq, por, soloLimite) {
    const k = id + '#' + seq;
    for (const B of [...BLOQ.values()]) {
      if (B.cuenta !== cuentaB() || B.fase === 'pausa') continue;
      const esSonda = B.sonda && B.sonda.id === id && B.sonda.seq === seq;
      if (!esSonda && !(B.golpes || []).includes(k)) continue;
      if (soloLimite && B.clase === 'inusual') {
        if (esSonda) { B.sonda = null; guardarBloq(); }
        continue;
      }
      BLOQ.delete(B.clave);
      const h = hhmmDe(Date.now());
      log('✓ se destrabó ' + queB(B) + ' en ' + quienB(B) + ' a las ' + h + ': ' + id + ' ' + por + ' (' + pasoB(B) + ', duró ' + minTxt(Date.now() - B.t0) + '): sigo');
      avisoBloq(B, 'Cola Flow: se destrabó', 'En ' + quienB(B) + ' se destrabó ' + queB(B) + ' a las ' + h + '. Sigo con la cola.', true);
      guardarBloq();
    }
  }
  // el ítem vuelve a la cola (bloqueo, límite de un modelo, cupos): sus tarjetas de error quedan
  // nuestras, no cuenta para «3 de 5», sí para el tope por ítem (limite_max_reintentos) · → true (volvió) o false (quedó PARADO)
  // (0.7.2 T3, CHOQUE en PROGRESO-072) porBloqueo: la máquina BLOQUEO ya tiene su propio tope (3 cortos + rotar | 3 enfriadas → pausa),
  // así que lo suyo NO suma ni corta: con 2 cuentas en límite son 4 + 7 = 11 envíos del mismo ítem y el tope 10 lo dejaba PARADO
  // (y la corrida TERMINABA con error) justo antes de la pausa final que pide B5
  async function reencolar(item, campo, g, motivo, eran, extra, nota, frase, porBloqueo) {
    for (let i = rechazadas.length - 1; i >= 0; i--) if (!rechazadas[i].isConnected) rechazadas.splice(i, 1);
    for (const R of eran || []) if (R && R.isConnected && !rechazadas.includes(R)) rechazadas.push(R);
    if (g) { ventana = ventana.filter((x) => x.seq !== g.seq); await setRun({ ventana }); }
    const p = await prog(item.id);
    const n = (p.reintentos_limite || 0) + (porBloqueo ? 0 : 1);
    const max = V.limite_max_reintentos || 10;
    if (!porBloqueo && n > max) {
      const m = 'Flow siguió diciendo «' + (frase || 'límite de uso') + '» en ' + n + ' envíos de este ítem (tope ' + max + ' reenvíos): lo dejo PARADO en vez de reenviarlo para siempre — cuando Flow deje generar, reintentalo (panel: tocá su fila · Claude: `reintentar ' + item.id + '`)';
      await setProg(item.id, { [campo]: null, fase: campo === 'g_vid' && p.elegida ? 'elegida' : null, estado: 'error', error: m, limite: null, reintentos_limite: n, ...(extra || {}) });
      await log('⛔ ' + item.id + ': ' + motivo.slice(0, 160) + ' → ' + m);
      return false;
    }
    await setProg(item.id, { [campo]: null, fase: campo === 'g_vid' && p.elegida ? 'elegida' : null, estado: 'pendiente', error: null, limite: nota, reintentos_limite: n, ...(extra || {}) });
    await log('↻ ' + item.id + ': ' + motivo.slice(0, 200) + ' → vuelve a la cola · ' + nota);
    return true;
  }
  // (0.7.2 T5, BRIEF §2.5) LÍMITE GENERAL de un envío nuestro (no salió nada con el aviso, o sus tarjetas lo dicen): ¿había algo
  // NUESTRO DE SU TIPO en curso en esta cuenta cuando salió su clic (g.antes, sin lo que Flow también rechazó)? sí → CUPOS: se aprende
  // el tope de su tipo y el ítem vuelve a la cola sin reloj · no (o sin cuenta) → la máquina BLOQUEO de ese tipo; lo del otro tipo
  // sigue (revisión M1: antes, con 0 de su tipo y algo del otro, aprendía un 'total' que frenaba a los dos)
  async function decidirLimite(item, campo, g, motivo, eran, extra, s, texto) {
    const t = tipoK(g ? g.tipo : 'imagen');
    if (g) RECH_LIM.add(g.seq);
    const antes = !g ? [] : Array.isArray(g.antes) ? g.antes : enCursoLista(true).filter((x) => x.seq < g.seq);   // sin g.antes (de antes de T5): lo de antes que sigue
    const ec = sumaCurso(antes.filter((x) => !RECH_LIM.has(x.seq)));
    const nT = ec[t];
    const nTot = ec.imagen + ec.video;
    if (!CUENTA || !nT) {
      const B = bloqueoGolpe('limite', t, g ? { id: item.id, seq: g.seq } : null, texto || motivo, s, item.id, CUENTA ? nTot - nT : 0);
      return reencolar(item, campo, g, motivo, eran, extra, notaBloq(B), null, true);
    }
    const k = t;
    const n = nT;
    const prev = cupoDe(CUENTA, k);
    const tope = prev ? Math.min(prev.tope, n) : n;   // nunca sube solo
    const now = Date.now();
    await aprenderCupo(CUENTA, k, { tope, ms: now, hasta: now + olvidoCupos(), t: hora(), n });
    const quien = CF.usuario(CUENTA);
    const frase = '▦ cupos: Flow aceptó ' + cupoTxt(k, tope) + ' a la vez en ' + quien + (k === 'total' ? ' (imágenes y videos juntos)' : '') + '; mando de a lo que entre';
    if (!prev || prev.tope !== tope) await log(frase);
    if (!prev) avisar('cupos-' + quien + '-' + k, 'Cola Flow: cupos de Flow', frase);   // la 1.ª vez por cuenta y clase (sin requireInteraction)
    if (g) soltarSonda(item.id, g.seq);   // si era la SONDA de un bloqueo, no dice nada de él: Flow la rechazó por los cupos (la próxima es otra)
    return reencolar(item, campo, g, motivo, eran, extra, FILA_CUPO, 'límite de uso', false);
  }
  // (0.7.2 T4, BRIEF §2.6) LÍMITE DIARIO DE UN MODELO de imagen: ese modelo queda salteado en esta cuenta modelo_limitado_s y el
  // ítem vuelve a la cola SIN rechazo, sin «3 de 5», sin tope y sin espera: sale enseguida con el siguiente (modeloImagenPara). Sin
  // notificación («no es problema»). Flow tomó el envío: si era la sonda de un bloqueo, salió bien. Todos limitados → modelosAgotados
  async function porLimiteModelo(item, campo, g, motivo, eran, extra, s, texto) {
    let m = modeloDelAviso(texto) || (g && g.modelo) || null;
    // (anti-cuelgue: acá no hay tope de reenvíos) un modelo YA limitado acá no salió (modeloImagenPara lo saltea): si el aviso nombra
    // uno así, el limitado es el del envío. Cada aviso limita uno NUEVO → a lo sumo un aviso por modelo y después la pausa / rotación
    if (m && CUENTA && g && g.modelo && norm(m) !== norm(g.modelo) && limitadoEn(CUENTA, m)) {
      await log('⚠ ' + item.id + ': Flow nombra ' + m + ' (ya con su límite acá) y salió con ' + g.modelo + ': limito ' + g.modelo);
      m = g.modelo;
    }
    if (!m || !CUENTA) return decidirLimite(item, campo, g, motivo, eran, extra, s, texto);   // sin modelo (ni el del envío) o sin cuenta: como el general
    if (g) bloqueoOk(item.id, g.seq, 'trajo el límite diario de un modelo (Flow tomó el envío)', true);   // (revisión T4 #2) el inusual sigue
    await limitarModelo(CUENTA, m, Date.now() + (V.modelo_limitado_s || 86400) * 1000);
    const sig = modeloImagenPara(item, CUENTA);
    await reencolar(item, campo, g, motivo, eran, extra, '🍌 ' + m + ' con su límite diario en ' + CF.usuario(CUENTA) + (sig ? ': sale con ' + sig : ''), null, true);
    await log('🍌 ' + m + ' llegó a su límite diario en ' + CF.usuario(CUENTA) + ': ' + (sig ? 'sigo con ' + sig : 'no queda ningún Nano Banana sin límite acá'));
    if (!sig) await modelosAgotados();
  }
  // TODOS los Nano Banana limitados en esta cuenta. limite_modelo_todos = "rotar" con otra cuenta que pueda → nada acá: plan() la da
  // «en límite» de las imágenes (enLimiteCuenta) y rota (motivo 'modelos') cuando no quede nada del otro tipo · "pausa", o sin otra
  // cuenta (sinOtra / candidata null; CHOQUE T4: pausa en vez de esperar 24 h a que vuelva uno) → PAUSA
  async function modelosAgotados(sinOtra) {
    const MT = modelosTodos(CUENTA);
    if (!MT) return;
    const rota = modoModelos() === 'rotar';
    if (rota && !sinOtra && candidata(0, CUENTA, [], 'imagen')) return;
    // (revisión T4 #7) queda un VIDEO que puede salir acá (un UGC, un b-roll ya elegido): primero ése; la pausa la pone plan() cuando
    // no quede ninguno (su último paso, «modelos»). Antes, con "pausa", llegaba con el último aviso 5 y el video esperaba al Seguir
    if (quedaAcaLibre('video')) return;
    pausarSuave('Los ' + modelosImg().length + ' Nano Banana llegaron a su límite diario en ' + CF.usuario(CUENTA) + ' (el primero vuelve ' + CF.aLasTxt(MT.hasta) + ')'
      + (rota ? ' y no hay otra cuenta con saldo y sin ese límite' : '') + ': no mando imágenes acá. Mirá Flow y tocá Seguir en el panel para probarlos ya (o pasá a otra cuenta)', 'modelos');
  }
  // ACTIVIDAD INUSUAL en un envío nuestro → BLOQUEO (nunca freno, nunca rota) y el ítem vuelve a la cola
  async function porInusual(item, campo, g, motivo, eran, extra, s, texto) {
    const B = bloqueoGolpe('inusual', null, g ? { id: item.id, seq: g.seq } : null, texto || motivo, s, item.id);
    // (0.7.2.42) sin bloqueo (inusual en UNA tarjeta, regla 28-11) el reintento CUENTA contra el tope de reenvíos (nunca para siempre)
    await reencolar(item, campo, g, motivo, eran, extra, notaBloq(B), 'actividad inusual', !!B);
  }
  const INU_TARJ = new Set();   // (0.7.2.42) los envíos con inusual en su tarjeta ya dichos en el registro (una línea por envío)
  // un aviso de página NUEVO con inusual (el vigía, frenos): golpea UNA vez por elemento; es del último clic si fue hace < 2 min
  function inusualPagina(s) {
    INUV = { ms: Date.now(), s: s.s, texto: s.texto };
    if (s.el) { if (INU_VISTOS.has(s.el)) return; INU_VISTOS.add(s.el); }
    const u = ultimoClic && Date.now() - ultimoClic.ms < 120e3 ? ultimoClic : null;
    bloqueoGolpe('inusual', null, u ? { id: u.id, seq: u.g.seq } : null, s.texto, s.s, u ? u.id : null);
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
    const nuevas = ts.filter((x) => !m.snap.has(x.root) && !ajenas.some((A) => ligado(A, x.root)) && !noPuedeSer(x, v.tipo, it.id, promptDe(it, v.tipo))).length;   // (0.7.2.35 A)
    if (nuevas) return '⚠ no sé (hay ' + nuevas + ' tarjeta(s) nueva(s) que no confirmé como suyas: mirá Flow)';
    // (0.6.1 F2b) «no salió nada» usa el MISMO detector que no vio las tarjetas: si es ciego no vale. Control: (a) de las tarjetas
    // que había al enviar (g.snapKeys, claves firmes) tiene que ver alguna (grilla ilegible, scroll, selector roto → «no sé») y
    // (b) ningún nodo de antes puede mostrar ahora otra cosa (celda reciclada: lo nuevo podría estar ahí, fuera de m.snap)
    const antes = Array.isArray(g.snapKeys) ? g.snapKeys : [];
    if (antes.length && !ts.some((x) => antes.includes(x.key))) return '⚠ no sé (ya no veo ninguna de las ' + antes.length + ' tarjetas que había al enviar: ¿la grilla cambió o no la leo bien? mirá Flow)';
    const inc = grillaIncompleta(g, ts);   // (H5)
    if (inc) return '⚠ no sé (la grilla vino incompleta: ' + inc + ')';
    const cambiadas = ts.filter((x) => m.snap.has(x.root) && !ajenas.some((A) => ligado(A, x.root)) && ((claveFirme(x.key) && !antes.includes(x.key)) || (x.clase === 'curso' && !(m.cursoFoto || []).includes(x.root)))).length;
    if (cambiadas) return '⚠ no sé (' + cambiadas + ' tarjeta(s) de antes ahora muestran otra cosa: mirá Flow)';
    return v.ms && Date.now() - v.ms > (V.vistazo_nada_s || 60) * 1000 ? 'no salió nada (ninguna tarjeta nueva desde el clic de las ' + CF.hhmm(v.desde) + ')' : '⚠ no sé (todavía no aparece ninguna tarjeta)';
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
  // (0.7.2.34, coordinador 23-11: GPU de Brave colgada → clics que no salen → 5 dudosos; tras el F5, `reintentar` decía «no tengo sus
  // tarjetas en memoria» PARA SIEMPRE) la mirada SIN la memoria del envío (MEM se pierde al recargar), sólo con lo guardado en `prog`:
  // «no salió nada» si (a) ninguna tarjeta de la grilla está generando, (b) toda tarjeta más nueva que la más nueva que había al
  // enviar (g.snapNueva, el orden de la grilla = más nueva primero, nuevaDe) es de ANTES (g.snapKeys) o de otro ítem (sus keys), y
  // (c) se ve todo lo que hay entre su envío y lo de después: g.snapNueva a la vista y, encima, una tarjeta de un envío POSTERIOR o
  // la grilla arriba del todo. Sin (c) → «no sé», salvo `no_salio` (`reintentar ID --no-salio`: Claude VIO que no salió, p. ej. el
  // prompt seguía en la caja): entonces alcanzan (a) y (b) sobre lo que se ve
  // (0.7.2.35 A, en vivo 23-11: `reintentar --no-salio` se negaba por «2-6 tarjetas más nuevas sin dueño» que eran imágenes SUBIDAS por
  // el puente («F13 p04 MADRE RUBEN.jpg», «F13 p03 MADRE MUJER.jpg») y tarjetas con ERROR de otro ítem («actividad inusual» de
  // p04-img-madre-marta-tomi)) una tarjeta que NUNCA puede ser la salida de un envío: con error (un envío que salió deja su medio o
  // su «NN %»; el error de un envío propio = no salió nada), una SUBIDA (su clave anotada al subir —puente `subir`, re-subida de una
  // elegida, producto/sujeto— o su nombre con extensión de archivo, como Flow nombra lo subido), del OTRO tipo (imagen para un video y
  // al revés) o con texto legible (≥3 cuaternas) que no comparte NINGUNA con su prompt. Consumidores: miradaSinMemoria, vistazoDe
  // (y, por ellos, `reintentar` del puente y autoDudosos de la corrida)
  const EXT_ARCHIVO = /\.(jpe?g|png|webp|gif|heic|avif|bmp)$/i;
  const SUBIDAS_K = new Set();
  async function cargarSubidas() {
    const [m, ps] = [(await leer('subidas')) || {}, (await leer('productoSubido')) || {}];
    for (const k of Object.keys(m)) SUBIDAS_K.add(k);
    for (const v of Object.values(ps)) if (v && v.ref && v.ref.key) SUBIDAS_K.add(v.ref.key);
  }
  async function anotarSubida(key, nombre) {
    if (!key) return;
    SUBIDAS_K.add(key);
    const m = (await leer('subidas')) || {};
    m[key] = { nombre: String(nombre || ''), t: hora() };
    const ks = Object.keys(m);
    for (const k of ks.slice(0, Math.max(0, ks.length - 400))) delete m[k];
    await S.set({ subidas: m });
  }
  function esSubida(x) {
    if (x.key && (SUBIDAS_K.has(x.key) || (((PROG || {})._subida || {}).keys || []).includes(x.key))) return true;
    // (0.7.2.36) + el nombre en el alt / title de la tarjeta (una subida A MANO no pasa por anotarSubida: sólo la delata su nombre)
    const nombres = [tituloTarjeta(x.root), ...qsa('img[alt],[title]', x.root).map((e) => e.getAttribute('alt') || e.getAttribute('title'))];
    return x.clase === 'imagen' && nombres.some((s) => EXT_ARCHIVO.test(String(s || '').trim()));
  }
  // (0.7.2.36) el TIPO de una tarjeta: el de su medio; una en curso o con error, video si trae un <video> / flow-video-tile (la misma
  // prueba que tipoDe de mirar.js), si no null (no se sabe: puede ser de cualquiera)
  function tipoTarjeta(x) {
    if (esFinal(x)) return x.clase;
    const css = 'video, ' + (X.tile_video_css || 'flow-video-tile');
    return x.root && ((x.root.matches && x.root.matches(css)) || x.root.querySelector(css)) ? 'video' : null;
  }
  // (0.7.2.36, en vivo 23-11 con la corrida ANDANDO: «sin memoria tras recargar y hay N tarjeta(s) generando: puede ser una suya» y
  // eran de p07-img-producto, un ítem en vuelo) las tarjetas GENERANDO que pueden ser de `id`: fuera las ANCLADAS a otro ítem
  // (anclasAjenas + ligado, como vistazoDe y observar: la memoria de esta carga), las del OTRO tipo (tipoTarjeta) y tantas como
  // marcadores esperan los envíos en vuelo de otros ítems que todavía no anclaron (la cuenta de tardiasSinFoto: `ajenas`).
  // → {n, ancladas, otroTipo, enVuelo}
  function cursoQuePuedeSer(ts, id, tipo) {
    const cur = ts.filter((x) => x.clase === 'curso');
    const ajenasA = anclasAjenas(id, tipo);
    const anc = cur.filter((x) => ajenasA.some((A) => ligado(A, x.root)));
    const otro = cur.filter((x) => !anc.includes(x) && tipoTarjeta(x) === otroK(tipoK(tipo)));
    const libres = cur.length - anc.length - otro.length;
    const aj = { [tipoK(tipo)]: 0, [otroK(tipoK(tipo))]: 0 };
    for (const a of gruposActivos()) {
      if (a.item.id === id || a.p.estado === 'dudoso' || !a.g.clic || a.g.completo || a.m.anclas.some((A) => A.isConnected)) continue;
      aj[tipoK(a.g.tipo)] += Math.max(0, (a.g.pedidas || a.g.n || 0) - (a.g.keys || []).length);
    }
    const enVuelo = aj[tipoK(tipo)] + Math.max(0, aj[otroK(tipoK(tipo))] - otro.length);
    return { n: Math.max(0, libres - enVuelo), ancladas: anc.length, otroTipo: otro.length, enVuelo: Math.min(libres, enVuelo) };
  }
  // (0.7.2.36) las claves conocidas (CF.clavesDe, comun.js) de cada ítem: otras = de OTROS ítems (clave → clicMs de su envío, 0 si
  // no se sabe) · viejas = las de `id` mismo menos las del envío que se mira (gEste: el suyo nunca trae claves; por las dudas)
  function clavesConocidas(P, id, gEste) {
    const otras = new Map();
    const viejas = new Set();
    const deEste = new Set((gEste && Array.isArray(gEste.keys)) ? gEste.keys : []);
    for (const [oid, op] of Object.entries(P || {})) {
      if (!op || typeof op !== 'object' || oid.startsWith('_')) continue;
      for (const [k, ms] of CF.clavesDe(op)) {
        if (oid !== id) otras.set(k, Math.max(otras.get(k) || 0, ms));
        else if (!deEste.has(k)) viejas.add(k);
      }
    }
    return { otras, viejas };
  }
  // «otro prompt» = la tarjeta se ATRIBUYE por su texto a OTRO ítem (el mismo dueñoPorPrompt de observar). Un texto que no se
  // parece al prompt NO alcanza (Flow muestra «Veo 3.1 - Lite»…: m13-dudoso-f5-salio descartaba sus propias 3 tarjetas)
  function noPuedeSer(x, tipo, id, prompt) {
    if (x.clase === 'error') return 'con error';
    if (x.clase === (tipo === 'video' ? 'imagen' : 'video')) return 'de otro tipo';
    if (esSubida(x)) return 'subida';
    if (prompt && id && x.clase !== 'curso') {
      const d = dueñoPorPrompt(x.root, [{ id, prompt }, ...otrosPrompts(id)]);
      if (d && d !== id) return 'otro prompt';
    }
    return null;
  }
  function miradaSinMemoria(id, g, tipo, P, noSalio, prompt) {
    if (g.clicMs && Date.now() - g.clicMs < (V.vistazo_nada_s || 60) * 1000) return '⚠ no sé (todavía no aparece ninguna tarjeta)';
    const ts = tiles();
    if (!ts.length) return '⚠ no sé (no veo ninguna tarjeta en la grilla: ¿cargó Flow?)';
    // (0.7.2.36) noSalio: false · '--no-salio' (Claude VIO que no salió) · 'regenerar' (la orden de Leandro de rehacer la pieza; misma prueba)
    const etiqueta = noSalio === true ? '--no-salio' : noSalio || '';
    // (a) generando: sólo cuentan las que PUEDEN ser suyas (fuera las de ítems en vuelo y las del otro tipo; cursoQuePuedeSer)
    const cq = cursoQuePuedeSer(ts, id, tipo);
    const aparte = [cq.ancladas && cq.ancladas + ' anclada(s) a otro ítem', cq.otroTipo && cq.otroTipo + ' del otro tipo', cq.enVuelo && cq.enVuelo + ' de envíos en vuelo'].filter(Boolean);
    if (cq.n) return '⚠ no sé (sin memoria tras recargar y hay ' + cq.n + ' tarjeta(s) generando en Flow que no son de ningún ítem en vuelo: puede ser una suya' + (aparte.length ? '; aparte ' + aparte.join(', ') : '') + ')';
    // (b) las más nuevas que su envío: fuera las de antes (snapKeys + sus claves viejas), las de otros ítems (CF.clavesDe: también las
    // de un prog rehecho por reintentar/regenerar —keys_antes— y lo que quedó en Flow) y las ancladas a otro ítem en esta carga
    const kc = clavesConocidas(P, id, g);
    const antes = new Set([...(Array.isArray(g.snapKeys) ? g.snapKeys : []), ...kc.viejas]);
    const otras = kc.otras;   // key → clicMs del envío (de otro ítem) que la tomó
    const S = g.snapNueva ? ts.find((x) => x.key === g.snapNueva) : null;
    const arriba = S ? ts.filter((x) => x !== S && (x.root.compareDocumentPosition(S.root) & Node.DOCUMENT_POSITION_FOLLOWING)) : ts;
    const ajenasA = anclasAjenas(id, tipo);
    const libres = arriba.filter((x) => x.clase !== 'curso' && !(x.key && (antes.has(x.key) || otras.has(x.key))) && !ajenasA.some((A) => ligado(A, x.root)));
    const motivo = new Map(libres.map((x) => [x, noPuedeSer(x, tipo, id, prompt)]));
    const sinDueno = libres.filter((x) => !motivo.get(x));   // (0.7.2.35 A) subidas, errores, otro tipo u otro prompt: no son suyas
    const descartados = libres.filter((x) => motivo.get(x));
    const descartes = descartados.length ? ' · descarté ' + descartados.length + ' que no pueden ser su salida (' + [...new Set(descartados.map((x) => motivo.get(x)))].join(', ') + ')' : '';
    let ignore = '';
    if (sinDueno.length) {
      if (!etiqueta) return '⚠ no sé (hay ' + sinDueno.length + ' tarjeta(s) más nueva(s) que su envío que no son de ningún otro ítem: pueden ser suyas; mirá Flow. Si VISTE que no salió (el prompt seguía en la caja), `reintentar ' + id + ' --no-salio`)';
      // (0.7.2.36, coordinador 23-11) con --no-salio / regenerar las TERMINADAS sin dueño no frenan (restos de otra franja): se ignoran
      // y se nombran. Salvo que su texto sea el de SU prompt (dueñoPorPrompt): ésas son suyas → salió
      const suyas = prompt ? sinDueno.filter((x) => dueñoPorPrompt(x.root, [{ id, prompt }, ...otrosPrompts(id)]) === id) : [];
      if (suyas.length) return '⚠ no sé (hay ' + suyas.length + ' tarjeta(s) más nueva(s) que su envío con el texto de SU prompt: salió; mirá Flow)';
      const desc = sinDueno.map((x) => x.clase + ' ' + String(tituloTarjeta(x.root) || x.key || '¿sin clave?').slice(0, 40));
      ignore = '; ' + etiqueta + ': ignoré ' + sinDueno.length + ' tarjeta(s) terminada(s) sin dueño (' + desc.join(', ') + ')';
    }
    if (!etiqueta) {
      if (!S) return '⚠ no sé (sin memoria tras recargar y no veo la tarjeta más nueva que había al enviarlo: la grilla vino corta o abajo). Si VISTE que no salió (el prompt seguía en la caja), `reintentar ' + id + ' --no-salio`';
      const despues = arriba.some((x) => (otras.get(x.key) || 0) > (g.clicMs || 0));
      if (!despues && posDe(scroller()) > 4) return '⚠ no sé (sin memoria tras recargar y la grilla no está arriba: subila y probá de nuevo)';
    }
    return 'no salió nada (sin memoria tras recargar: en Flow ninguna tarjeta suya generando' + (aparte.length ? ' (aparte ' + aparte.join(', ') + ')' : '') + (ignore ? '' : ' ni ninguna sin dueño más nueva que su envío') + ' de las ' + CF.hhmm(g.clic) + (etiqueta && !ignore ? '; ' + etiqueta : '') + descartes + ignore + ')';
  }
  function miradaDudoso(it, dg, sinMem) {   // → {que: 'nada' | 'salieron' | 'no_se', texto} · sólo mira · sinMem = {P, noSalio} (sólo `reintentar`)
    const g = dg && dg.g;
    if (!g || !g.clic) return { que: 'no_se', texto: '⚠ no sé (no tengo anotado su envío)' };
    const tipo = g.tipo || (dg.campo === 'g_img' ? 'imagen' : 'video');
    const m0 = MEM.get(it.id + ':' + tipo);
    if (sinMem && !g.llegada && (!m0 || !m0.snapOk)) {
      const t0 = miradaSinMemoria(it.id, g, tipo, sinMem.P, sinMem.noSalio, promptDe(it, tipo));
      return { que: /^no salió nada/.test(t0) ? 'nada' : 'no_se', texto: t0 };
    }
    const v = { tipo, n: g.pedidas || g.n, desde: g.clic, ms: g.clicMs };
    const t = vistazoDe(it, { [tipo === 'imagen' ? 'g_img' : 'g_vid']: g }, v);
    return { que: /^no salió nada/.test(t) ? 'nada' : /^en Flow salieron /.test(t) ? 'salieron' : 'no_se', texto: t };
  }
  // (0.7.2.35 A, Leandro 23-11 «que la propia corrida resuelva sola sus dudosos») cada ext.dudoso_auto_s (30 s), con la corrida sin
  // nada en vuelo, la corrida hace la MISMA mirada que `reintentar` del puente sobre sus dudosos —y sobre los que el puente salteó
  // (exDudoso, por ≠ panel; ext.dudoso_auto_salteados)— y reenvía los que «no salió nada». Un desafío/costo (trabaCuentaDudoso) no
  // se toca. ext.dudoso_auto false = como antes (Claude con `reintentar`). → true si reenvió alguno
  const AUTO_DUD = { ms: 0, dicho: new Map() };
  async function autoDudosos(dudosos) {
    if (X.dudoso_auto === false || Date.now() - AUTO_DUD.ms < (Number(X.dudoso_auto_s) || 30) * 1000) return false;
    const salt = X.dudoso_auto_salteados === false ? [] : ITEMS.filter((it) => { const p = PROG[it.id] || {}; return ['saltear', 'salteado'].includes(p.estado) && p.exDudoso && p.exDudoso.por !== 'panel'; }).map((it) => it.id);
    // (0.7.2.42, Leandro 29-11 «si no salió, reenvía una vez») cada ítem se reenvía solo hasta ext.dudoso_auto_reenvios (1) veces
    // (prog.dud_auto, que sobrevive al registro nuevo de CF.reintentar); después queda dudoso EN SU LUGAR (no frena: CF.dudosoFrena)
    const maxR = Number.isFinite(+X.dudoso_auto_reenvios) ? +X.dudoso_auto_reenvios : 1;
    const ya = (id) => (PROG[id] || {}).dud_auto || 0;
    const todos = [...new Set(dudosos.map((a) => a.item.id).concat(salt))];
    for (const id of todos.filter((i) => ya(i) >= maxR)) {
      if (AUTO_DUD.dicho.get(id) === 'tope') continue;
      AUTO_DUD.dicho.set(id, 'tope');
      await log('Dudoso ' + id + ': ya lo reenvié sola ' + ya(id) + ' vez/veces; queda en su lugar (no frena la cola) para Leandro o `reintentar ' + id + '`');
    }
    const ids = todos.filter((i) => ya(i) < maxR);
    if (!ids.length) return false;
    AUTO_DUD.ms = Date.now();
    const antes = Object.fromEntries(ids.map((i) => [i, ya(i)]));
    const r = await reintentarPuente({ items: ids, origen: 'corrida' });
    for (const id of (r && r.reintentar) || []) await setProg(id, { dud_auto: (antes[id] || 0) + 1 });
    return !!(r && (r.reintentar || []).length);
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
    const auto = c.origen === 'corrida';   // (0.7.2.35 A) autoDudosos: la corrida sola (nadie llamó a reintentar)
    const quien = auto ? 'la corrida, sola' : 'Claude, puente';
    await cargarSubidas();
    for (const id of dud) {
      const it = cola.items.find((i) => i.id === id) || { id };
      if (traba) { no.push(id + ' (dudoso con ' + traba + ': no lo toco; sigue Leandro, desde el panel)'); continue; }
      // (0.7.2.34) + sin memoria tras un F5 · (0.7.2.36) `regenerar` (la orden de Leandro) usa la misma prueba que --no-salio
      const m = miradaDudoso(it, CF.dudosoG(P[id]), { P, noSalio: c.no_salio === true ? '--no-salio' : c.regenerar === true ? 'regenerar' : false });
      miradas[id] = m.texto;
      if (m.que === 'nada') { mirados.push(id); AUTO_DUD.dicho.delete(id); await log('Dudoso ' + id + ' reenviado (' + quien + '): miré Flow: ' + m.texto); continue; }
      const motivo = m.que === 'salieron' ? m.texto : m.texto + (corriendo ? '' : ' — si son suyas, las tomo al seguir');
      no.push(id + ' (dudoso, no lo reenvío: ' + motivo + ')');
      if (!auto || AUTO_DUD.dicho.get(id) !== m.texto) await log('Dudoso ' + id + ': no lo reenvío (' + quien + '): ' + motivo);   // la corrida lo dice UNA vez por motivo
      if (auto) AUTO_DUD.dicho.set(id, m.texto);
    }
    const resto = pedidos.filter((id) => mirados.includes(id) || (!dud.includes(id) && !no.some((x) => x.startsWith(id + ' '))));
    const r = resto.length ? await CF.reintentar(S, { items: resto, todo: !!c.todo, origen: c.origen }, mirados) : { ok: true, reintentar: [], no: [] };
    const out = { ...r, no: no.concat(r.no || []), miradas };
    if (!(out.reintentar || []).length && no.length) return { ...out, ok: false, error: no.join(' · ') };
    return out;
  }
  // (0.7.2.36, Leandro 23-11 11:4x «Monje = la 1, rehacé»: cambió la elección de p13-img-monje de la 2 a la 1 y `elegir` decía «no
  // espera elección») `puente_flow.py reelegir <id> <n> --de-leandro`: la candidata n DE ESE ENVÍO (g_img.ordenKeys = el orden de
  // las insignias ·1…·n de revisarElecciones) pasa a ser la elegida. Orden: (1) la nueva, por su clave (si no está cargada, bajando
  // la grilla: desdeAbajo con `hacer`), toma el ❤ — no está → ✗ sin tocar nada · (2) la vieja pierde el ❤ y su nombre («DESCARTADA
  // <id>»: dos tarjetas con el mismo `ren` dejan a la lista del «+» en empate) · (3) la nueva toma su `ren` (renombrarTarjeta) ·
  // (4) prog.elegida / en_flow / el manifiesto, la copia a _flow/elegidas/<id>.png (la vieja la movió el puente a _old/ antes) ·
  // (5) los que la usan (CF.dependientesDe: derivadas, adjuntos, «Iniciar», videos) vuelven a PENDIENTE de nuevo (CF.reintentar
  // todo + de_nuevo, la misma llave de `reintentar --todo --de-nuevo`). Un renombre que falla no frena (la cola toma la elegida por
  // su clave: refDe): queda en `avisos` y en el registro. Nunca con un freno de cuenta
  async function reelegirPuente(c) {
    if (alarma || (await leer('frenoCuenta'))) return { ok: false, error: 'Freno de cuenta puesto: no toco nada (sigue Leandro, desde el panel)' };
    if (c.origen !== 'panel' && c.de_leandro !== true) return { ok: false, error: 'cambiar una elección ya hecha lo pide Leandro: `reelegir ' + (c.item || '<id>') + ' <n> --de-leandro`' };
    if (ocupadoEn) return { ok: false, error: 'Ya estoy ' + ocupadoEn };
    const [cola, P] = [(await leer('cola')) || { items: [] }, (await leer('prog')) || {}];
    const item = (cola.items || []).find((i) => i.id === c.item);
    if (!item) return { ok: false, error: (c.item || '?') + ' no está en la lista' };
    if (item.tipo !== 'imagen') return { ok: false, error: item.id + ' es ' + item.tipo + ': reelegir es para una imagen de la cola' };
    const p = P[item.id] || {};
    const vieja = elegidaDe(p);
    if (!vieja) return { ok: false, error: item.id + ' todavía no tiene elegida: `elegir ' + item.id + ' <n> --de-leandro`' };
    const sc = CF.sinCompletar(p);
    if (sc) return { ok: false, error: item.id + ': ' + sc };
    const orden = ((p.g_img || {}).ordenKeys || []).slice();
    if (!orden.length) return { ok: false, error: item.id + ': no sé cuáles eran sus candidatas (su registro no guarda el orden del envío: se repuso del manifiesto o es de otra corrida)' };
    const n = Math.round(Number(c.n));
    if (!(n >= 1 && n <= orden.length)) return { ok: false, error: 'número 1 a ' + orden.length };
    const key = orden[n - 1];
    if (!/^[mu]:/.test(key || '')) return { ok: false, error: item.id + ': la candidata ' + n + ' no tiene clave firme («' + String(key).slice(0, 16) + '»): tras una recarga no la reconozco' };
    if (key === vieja.key) return { ok: false, error: item.id + ': la ' + n + ' ya es la elegida' };
    // (como `subir`) sin corrida: el resto de un Frenar viejo no corta esto · COLA (la carga sólo una corrida) prestada mientras dura:
    // elegidaADisco y manifiestoItem la leen (tanda, origen); al terminar vuelve a null si nadie la cambió
    const prestada = !corriendo && !COLA;
    if (!corriendo) parar = null;
    if (prestada) COLA = cola;
    const conTarjeta = async (ref, fn) => { const o = buscarTarjeta(ref, true); return o ? !!(await fn(o)) : desdeAbajo(ref, 0, null, fn); };
    const avisos = [];
    const quien = c.origen === 'panel' ? 'panel' : 'chat (lo declaró Claude: --de-leandro)';
    const ref = { key, srcH: '', titulo: null, como: 'reelegida · ' + quien };
    ocupadoEn = 'cambiando la elegida de ' + item.id;
    try {
      await log('↺ ' + item.id + ': la elegida pasa a la ' + n + ' (' + quien + '; antes ' + String(vieja.key || vieja.srcH || '?').slice(0, 16) + ')');
      const okN = await conTarjeta({ key }, async (o) => {
        ref.srcH = o.srcH || '';
        ref.titulo = tituloTarjeta(o.tile) || null;
        if (!esFavorito(o)) {
          const b = botonFav(o, 'no');
          if (b) { pulsar(b); await raw(1200); } else await blando(favoritoPorMenu(o), false);
        }
        return true;
      });
      if (!okN) return { ok: false, error: item.id + ': no encuentro en la grilla la candidata ' + n + ' (' + key.slice(0, 16) + '…): no toqué nada' };
      const okV = await conTarjeta(vieja, async (o) => {
        const b = botonFav(o, 'si');
        if (b) { pulsar(b); await raw(800); }
        if (item.ren) { const por = await renombrarTarjeta(item.id, o, 'DESCARTADA ' + item.id); if (por) avisos.push('la vieja sigue llamándose «' + item.ren + '» (' + por + ')'); }
        return true;
      });
      if (!okV) avisos.push('no encontré la vieja en la grilla' + (item.ren ? ' (sigue llamándose «' + item.ren + '»)' : '') + ': la cola toma la nueva por su clave');
      if (item.ren) {
        let por = 'no la encontré para renombrarla';
        await conTarjeta({ key }, async (o) => { por = await renombrarTarjeta(item.id, o, item.ren); return true; });
        if (por) avisos.push('la nueva no quedó con el nombre «' + item.ren + '» (' + por + ')'); else ref.titulo = String(item.ren);
      }
      const p2 = await prog(item.id);
      const ef = p2.en_flow ? { ...p2.en_flow, tarjetas: [key], elegida: { key, srcH: ref.srcH, titulo: ref.titulo, como: ref.como }, t: hora() } : null;
      if (ef) delete ef.disco;
      await setProg(item.id, { elegida: ref, ...(ef ? { en_flow: ef } : {}), reelegida: { antes: vieja.key || vieja.srcH || null, n, t: hora(), quien } });
      const disco = await elegidaADisco(item, ref);
      if (ef) {
        if (disco) ef.disco = disco;
        await setProg(item.id, { en_flow: ef });
        if (COLA && COLA.origen === 'cola') await manifiestoItem(item, { variantes: [], en_flow: ef });
      } else if (Object.keys(p2.bajados || {}).length) avisos.push('la elegida de antes se había BAJADO como variante: la nueva queda en Flow' + (disco ? ' y en ' + corto(disco) : ''));
      // (5) los que la usan, de nuevo
      const deps = CF.dependientesDe(cola.items, item.id);
      const bajadosViejos = {};
      for (const d of deps) { ELECCION.delete(d); const b = Object.values((P[d] || {}).bajados || {}).filter(Boolean); if (b.length) bajadosViejos[d] = b; }
      const r = deps.length ? await CF.reintentar(S, { items: deps, todo: true, de_nuevo: true, origen: c.origen === 'panel' ? 'panel' : 'puente' }) : { ok: true, reintentar: [], no: [] };
      await log('✓ ' + item.id + ': elegida la ' + n + (ref.titulo ? ' «' + ref.titulo + '»' : '') + (disco ? ' · copia ' + corto(disco) : '')
        + (deps.length ? ' · de nuevo: ' + ((r.reintentar || []).join(', ') || 'ninguno') + ((r.no || []).length ? ' · no: ' + r.no.join(' · ') : '') : ' · nadie la usa')
        + (avisos.length ? ' · ⚠ ' + avisos.join(' · ') : ''));
      return { ok: true, item: item.id, n, antes: vieja.key || null, elegida: key, titulo: ref.titulo, disco: disco || null,
        dependientes: deps, de_nuevo: r.reintentar || [], no: r.no || [], bajados_viejos: bajadosViejos, avisos };
    } finally {
      ocupadoEn = '';
      if (prestada && COLA === cola) COLA = null;
    }
  }
  // (0.7.2.20) `c`: la orden entera (lo_pidio_leandro: un RECHAZADO por Flow también desde el puente, si Leandro lo pidió en el chat)
  async function alternarPuente(id, origen, c = {}) {
    const p = (await leer('prog')) || {};
    const dg = origen !== 'panel' && !['saltear', 'salteado'].includes((p[id] || {}).estado) ? CF.dudosoG(p[id]) : null;
    if (dg) {
      const traba = await trabaCuentaDudoso();
      if (traba) return { ok: false, error: id + ': dudoso con ' + traba + ': no lo toco; sigue Leandro, desde el panel' };
    }
    const pidio = origen !== 'panel' && c.lo_pidio_leandro === true;
    const forzar = c.forzar === true;   // (28-11) `alternar <id> --forzar`: suelta un HUÉRFANO (CF.huerfano) y lo vuelve a la cola
    const r = await alternar(id, origen, { ...(pidio ? { lo_pidio_leandro: true } : {}), ...(forzar ? { forzar: true } : {}) });
    if (r && r.ok && r.huerfano_soltado) {
      MEM.delete(id + ':imagen');
      MEM.delete(id + ':video');
      await log('↻ ' + id + ': estaba «generando» sin ninguna tarjeta a la vista hace más de ' + CF.durTexto(CF.HUERFANO_MS) + ' → lo solté y vuelve a la cola (' + (origen === 'panel' ? 'Leandro, panel' : 'Claude, puente, --forzar') + ')');
    }
    if (r && r.ok && r.era_dudoso && origen !== 'panel') await log('Dudoso ' + id + ' salteado (Claude, puente)');
    if (r && r.ok && pidio && (p[id] || {}).rechazo) await log('↷ ' + id + ' (rechazado por Flow) → ' + r.estado + ' (Claude, puente, lo pidió Leandro)');
    return r;
  }
  // (0.7.2.20, deadlock real 15-11 esp11-CASA) `alternar` del ítem cuyo paso está PARADO ESPERANDO LA MANO: antes iba a la cola de
  // pedidos (enCola), que sólo se vacía cuando el loop vuelve… y el loop no vuelve hasta que alguien da la mano → nadie contestaba y
  // el puente quedaba trabado. Ahora: se saltea (no salió nada: el ítem estaba «en curso» sin envío → sinEnvio) y la mano se corta
  // con un Aplazar (como la Pausa: el paso se deshace antes del clic y el loop sigue con el próximo). Vale igual desde el panel (la fila)
  async function alternarConMano(c) {
    const pidio = c.origen !== 'panel' && c.lo_pidio_leandro === true;
    // en serie: el loop está parado en la mano, pero los vigías pueden estar escribiendo `prog` (setProg también va en serie)
    const r = await enSerie(() => alternar(c.item, c.origen, { sinEnvio: true, ...(pidio ? { lo_pidio_leandro: true } : {}) }));
    if (!r || !r.ok) return r;
    const m = mano;
    if (m) m.rej(new Aplazar('alternado'));
    await log('· ' + c.item + ' → ' + r.estado + ' mientras esperaba tu mano (' + (c.origen === 'panel' ? 'Leandro, panel' : 'Claude, puente' + (pidio ? ', lo pidió Leandro' : '')) + '): no salió nada; la mano queda resuelta');
    return { ...r, mano_resuelta: !!m };
  }

  // ------------------------------------------------------------------ órdenes del panel y del puente
  function frenar(motivo) {
    parar = motivo;
    pausa = null;
    CAJA = null;   // (13-11) memoria de la caja: tras Frenar la próxima corrida la revisa entera
    if (mano) mano.rej(new Stop(motivo));
  }
  // (0.7.1 ronda 3, hallazgo 1) Pausa / Frenar. Con la corrida viva, en memoria (como siempre). Durante un cambio de página propio
  // (navegando, o esta página antes de arrancar: RETOMAR / marca fresca) además se GUARDA (ordenNav) y se escribe el estado: la
  // página nueva no arranca. Sin corrida y sin cambio de página la Pausa NO contesta ok (no había nada que pausar)
  const ordenPausaFrenar = (c) => enSerie(async () => {
    const frena = c.tipo === 'frenar';
    const delPanel = c.origen === 'panel';
    const marca = navegando || !corriendo ? await navFresca() : null;
    const enNav = navegando || (!corriendo && !!(RETOMAR || marca));
    if (corriendo) {
      if (frena) frenar('Frenada');
      else {
        // (0.7.2 T3, revisión T1-T3 #4) ya en la PAUSA final del bloqueo (sólo panel): queda ESA (su cartel, su `bloq`); la Pausa no la pisa
        if (pausa && pausa.bloq && !enNav) { const yc = bloqDeCuenta().some((B) => B.freno) ? ', o Claude avisándole' : ''; if (mano) mano.rej(new Aplazar('pausa')); log('Pausa pedida: ya estoy en la pausa del bloqueo de Flow (sigue Leandro, desde el panel' + yc + ')'); return { ok: true, nota: 'ya estaba en pausa (la del bloqueo de Flow: sigue Leandro, desde el panel' + yc + ')' }; }   // (0.7.2.15) + el freno total: también Claude
        // (lente pausa) la pausa que pide Leandro desde el panel la levanta SÓLO él; la que pide el puente, el puente
        pausa = { auto: false, motivo: MSG_PAUSA, soloPanel: !!(delPanel || (pausa && pausa.soloPanel)) };
        if (mano) mano.rej(new Aplazar('pausa'));
        setRun({ estado: 'pausa', msg: pausa.motivo, cartel: null, ...(delPanel ? { soloPanel: SOLO_PANEL_PAUSA } : {}) });
        log('Pausa pedida');
        logEnFlow('pausa');   // (27-10 v2i)
      }
    }
    if (enNav) {
      const o = { tipo: c.tipo, origen: delPanel ? 'panel' : 'puente', tab: TAB, ms: Date.now(), nav: (navegando && marca) || RETOMAR || marca || null, previa: navegando && !corriendo ? RETOMAR : null, url: null };
      if (!corriendo || frena) await aplicarOrdenNav(o, !navegando);
      else await S.set({ ordenNav: o });
      if (!corriendo) RETOMAR = null;
      await anotar(navegando ? (frena ? '⏹ Frenar pedido' : '⏸ Pausa pedida') + ' mientras cambio de página (' + txtNav(o.nav) + '): queda guardada, la página nueva no arranca' : decirOrdenNav(o));
      return { ok: true, guardada: true };
    }
    if (corriendo) return { ok: true };
    const run = (await leer('run')) || {};
    if (frena) { await S.set({ run: { ...run, estado: 'frenado', msg: '' } }); return { ok: true }; }
    if (run.estado === 'pausa') return { ok: true, nota: 'ya estaba en pausa' };
    return { ok: false, error: 'No está corriendo' + (run.estado ? ' (' + run.estado + ')' : '') + ': no hay nada que pausar' };
  });
  async function puedoArrancar(origen) {
    const cola = await leer('cola');
    if (!cola || !Array.isArray(cola.items) || !cola.items.length) return 'Cargá una lista primero';
    // (0.7.2 T7) en el INICIO de Flow (la lista de proyectos) con la cuenta a la vista se puede: rutaProyecto va a su «MentraLabs»
    const enInicio = !esUrlProyecto(location.origin + location.pathname);
    if (enInicio && !(esInicioFlow() && cuentaDePagina())) return 'Abrí un proyecto de Flow en esta pestaña';
    const run0 = (await leer('run')) || {};
    if (run0.tabId && run0.tabId !== TAB && CF.ACTIVOS.includes(run0.estado) && Date.now() - (run0.vivo || 0) < 90e3) return 'Ya corre en otra pestaña de Flow';
    // SEGUIR sólo en el MISMO proyecto de Flow: las tarjetas de lo que ya salió viven allá
    // (0.7.2 T7) en el inicio, «aquí» = el proyecto anotado de la cuenta ('' sin anotado: lo busca rutaProyecto)
    const cta = cuentaDePagina();
    const anot = cta ? (CFG.proyectos || {})[cta] || null : null;
    const aqui = !enInicio ? proyecto() : anot ? CF.proyectoDe(CF.urlFlow({ proyecto: anot })) : '';
    // (0.7.1 parte B) cada cuenta tiene SU proyecto: tras un cambio de cuenta (nuestro, o Leandro abrió el de la cuenta pendiente,
    // o la pestaña ya está en otra cuenta) el proyecto distinto es lo esperado. En la MISMA cuenta, la traba de siempre
    const otraCuenta = origen === 'navegacion' || (cta && (run0.cuentaPendiente === cta || (run0.cuenta && run0.cuenta !== cta)));
    if (!otraCuenta && aqui && run0.proyecto && CF.proyectoDe(run0.proyecto) !== aqui) {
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
  // (0.7.2.20) con TOPE: un pedido espera al loop (aplicarPedidos), y el loop puede estar parado (la mano de Leandro, un paso largo).
  // Pasado TOPE_COLA_MS contesta la verdad —aceptada: se aplica cuando el loop vuelva— y el pedido SIGUE en la cola; cuando se
  // aplica, deja su renglón en el registro (el que encargó ya no lo espera). Copia de la carrera de ocupadoAhora (background.js)
  const TOPE_COLA_MS = 8000;
  const enCola = (fn, que) => new Promise((res) => {
    let contestada = false;
    const to = setTimeout(() => {
      contestada = true;
      res({ ok: true, encolada: true, nota: (que || 'la orden') + ': aceptada, se aplica cuando el loop vuelva' + (mano ? ' (ahora espera la mano: ' + String(msgEspera || '').slice(0, 80) + ')' : '') + ' — no la repitas; mirá `estado`' });
    }, TOPE_COLA_MS);
    PEDIDOS.push({ fn, res: (r) => {
      clearTimeout(to);
      if (!contestada) return res(r);
      log('↳ ' + (que || 'orden') + ' (aceptada antes) se aplicó: ' + (r && r.ok ? 'ok' + (r.estado ? ' → ' + r.estado : '') : '✗ ' + ((r && r.error) || 'falló'))).catch(silencio);
    } });
  });
  const limpiarNoEsta = () => enSerie(async () => {
    const t = (await leer('cuentas')) || {};
    for (const e of Object.keys(t)) if (t[e] && t[e].no_esta) t[e] = { ...t[e], no_esta: false };
    await S.set({ cuentas: t });
    CTAS = t;
  });
  // clic en un ítem (CF.alternar). Sus tarjetas viejas siguen en MEM como «ajenas»: así nadie las toma por nuevas.
  const alternar = (id, origen, o) => CF.alternar(S, id, origen, o);
  async function orden(c) {
    // (ronda 3, hallazgo 1) Pausa / Frenar con la página nueva todavía cargando: «cargando» → el SW la guarda si hay un cambio de página
    // (0.7.2 T0, R3-1) SÓLO sin corrida: con la corrida viva y TAB en null (falló el «quien» de iniciar, p. ej. el SW reiniciándose)
    // la orden se aplica en memoria como siempre (antes contestaba «cargando» y la corrida seguía mandando hasta recargar)
    const pf = c.tipo === 'pausa' || c.tipo === 'frenar';
    if (!SEL || (pf && !TAB && !corriendo)) return { ok: false, error: SEL ? 'La extensión está cargando: probá de nuevo' : 'La extensión no cargó: recargá la pestaña', ...(pf ? { cargando: true } : {}) };
    switch (c.tipo) {
      case 'empezar':
      case 'seguir': {
        if (!listo) return { ok: false, error: 'Cola Flow está revisando la corrida anterior: probá de nuevo en un momento' };
        const traba = await trabaSoloPanel();
        // (0.7.2.20, Leandro 15-11 «acceso completo») la PAUSA SÓLO PANEL la levanta también Claude si Leandro lo pidió en el chat
        // (`seguir --lo-pidio-leandro`). El FRENO DE CUENTA nunca: ni en memoria (alarma) ni en el storage (frenoCuenta)
        const pidio = !!traba && c.origen !== 'panel' && c.lo_pidio_leandro === true && !alarma && !(await leer('frenoCuenta'));
        if (traba && c.origen !== 'panel' && !pidio) return { ok: false, error: 'Frenó por: ' + traba + '. Sólo Leandro puede seguir, desde el panel (después de mirar Flow)' };
        // (27-10 v2p, coordinador) un desafío / aviso de cuenta A LA VISTA = sólo Leandro, aunque el freno de
        // cuenta todavía no esté anotado (mismo criterio que el dudoso: trabaCuentaDudoso mira la pantalla). (0.7.2 T3) la «actividad
        // inusual» ya no: es de la máquina BLOQUEO (reintenta sola; abajo, el Seguir del puente con el bloqueo se rechaza con la nota)
        // (0.7.2.20) con la llave también se mira la pantalla: un desafío a la vista sigue siendo sólo de Leandro
        const vista = (!traba || pidio) && c.origen !== 'panel' ? await trabaCuentaDudoso() : null;
        if (vista) return { ok: false, error: 'Flow muestra ' + vista + '. Sólo Leandro sigue, desde el panel (después de mirar Flow)' };
        // (revisión T4 #1) Seguir del PANEL con los 3 Nano Banana limitados en esta cuenta = «probalos ya»: se borra su marca de 24 h
        // (cuentas[].modelos_limitados; cuándo repone Flow de verdad está SIN VERIFICAR). Si Flow sigue, cada modelo trae su aviso 5
        // otra vez y vuelve LA MISMA pausa con cartel (≤ 3 imágenes a 0 créditos por Seguir): nunca un bucle sin cartel, porque sólo un
        // Seguir de Leandro la borra. El Seguir del PUENTE no la borra (vuelve a la pausa sin mandar nada)
        if (c.tipo === 'seguir' && c.origen === 'panel' && CUENTA && modelosTodos(CUENTA)) {
          await setCuenta(CUENTA, { modelos_limitados: {} });
          await log('· Seguir del panel con los 3 Nano Banana limitados: los vuelvo a probar (si Flow sigue, vuelve la pausa)');
        }
        // (0.7.2.14 G) el Seguir en la pausa «no cambio de cuenta sola» (tras un inusual con el freno total) autoriza UN cambio
        // (antes del camino del bloqueo: si otra clave sigue viva, ese camino levanta la pausa y vuelve; el permiso ya quedó)
        // (0.7.2.15, Leandro «También Claude») también el del puente: Claude le avisó antes (puente_flow.py pide `seguir --avisado`)
        if (c.tipo === 'seguir' && pausa && pausa.inuCuenta && INU_RUN) { INU_RUN.permiso = c.origen === 'panel' ? 'panel' : 'puente'; await guardarInu(); }
        await inuAtendido();
        // (0.7.2.15) el FRENO TOTAL del inusual lo destraba también Claude (puente): sólo las claves del freno (un límite de la misma
        // cuenta sigue con su hora) y levanta la pausa. El panel sigue por el camino de abajo (limpiarBloq: todo, «mandá ya»)
        if (c.tipo === 'seguir' && c.origen !== 'panel' && corriendo && !cerrando && !parar && !alarma && !mano && bloqDeCuenta().some((B) => B.freno)) {
          limpiarFreno('Seguir de Claude (puente) con el freno total del inusual: sigo');
          if (pausa) { pausa = null; levantadas++; await setRun({ estado: 'corriendo', msg: '', soloPanel: null, cartel: null }); }
          return { ok: true };
        }
        // (27-10 v2j, Leandro) la corrida cortada (recarga, Chrome reiniciado, pestaña nueva) la puede seguir Claude por el puente (antes: sólo Leandro)
        // (0.7.2 T3, BRIEF §2.4 y B7) la máquina BLOQUEO ya reintenta sola. Seguir del PANEL = «mandá ya»: vuelve a LIBRE (también desde
        // su pausa final, que es sólo panel) y levanta la pausa. Seguir del PUENTE en CORTO / ENFRIANDO (sin otra pausa) → rechazado con
        // la nota; con OTRA pausa puesta la levanta como siempre (el bloqueo sigue con su hora). Sin corrida viva, el arranque restaura
        // bloqMem y lo respeta (B9)
        // (revisión T1-T3 #4) + una clave en su PAUSA final aunque la pausa en memoria no diga `bloq` (otra pausa la pisó, o ya no hay pausa)
        if (corriendo && !cerrando && !parar && !alarma && !mano && bloqVivo() && (!traba || (pausa && pausa.bloq) || bloqDeCuenta().some((B) => B.fase === 'pausa'))) {
          if (c.origen === 'panel') {
            limpiarBloq('Seguir del panel con el bloqueo: mando ya');
            if (pausa) { pausa = null; levantadas++; await setRun({ estado: 'corriendo', msg: '', soloPanel: null, cartel: null }); }
            else if (traba) await setRun({ soloPanel: null, cartel: null });   // (revisión T1-T3 #4) la pausa final sin `pausa` en memoria: su «sólo panel» también se va
            return { ok: true };
          }
          if (!pausa) {
            const B = fotoBloq();
            if (B.fase === 'pausa') {   // (revisión T1-T3 #4) la pausa final del bloqueo nadie la reintenta: espera a Leandro
              const nota = 'el bloqueo de Flow (' + (B.clase === 'inusual' ? 'actividad inusual' : 'límite de ' + tipoTxt(B.tipo)) + ') está en su pausa final: espera a Leandro (Seguir en el panel, después de mirar Flow)';
              return { ok: false, error: nota, nota };
            }
            const nota = 'ya reintento sola a las ' + hhmmDe(B.ms) + ' (' + (B.clase === 'inusual' ? 'actividad inusual' : 'límite de ' + tipoTxt(B.tipo)) + ', ' + (B.fase === 'enfriando' ? 'enfriada ' : 'reintento ') + B.k + ' de ' + B.n + ')';
            return { ok: false, error: nota + ': el Seguir del puente no adelanta el bloqueo de Flow (lo adelanta Leandro, desde el panel)', nota };
          }
        }
        // (lente pausa) un freno que está terminando de desmontarse (Frenar / freno de cuenta) no se «sigue» a mitad de camino: borraría el freno y la corrida igual terminaría frenada
        // → se ESPERA a que termine de frenar (unos cientos de ms) y recién entonces se sigue como una corrida parada
        if (corriendo && (alarma || parar || cerrando)) {   // (0.6.1 G1) + cerrando: terminó o frenó por un Stop sin `parar`
          for (let i = 0; i < 100 && corriendo; i++) await raw(50);
          if (corriendo) return { ok: false, error: 'Está terminando de frenar: probá de nuevo en un momento' };
        }
        // (lente pausa) si no puede arrancar (otro proyecto, otra pestaña, sin lista) el Seguir FALLA sin tocar nada: el freno de cuenta sigue puesto
        // (ronda 3, hallazgo 1) tras una Pausa / Frenar pedida durante un cambio de página, Seguir retoma ESE cambio (retomarNav, que
        // hace sus propios chequeos y pausa si algo no da)
        // (0.7.2 T0, R3-2) SÓLO Seguir retoma la orden guardada: Empezar pasa por puedoArrancar, la descarta y arranca de cero
        const ver = corriendo || c.tipo !== 'seguir' ? null : await ordenNavDe();
        const reanudar = ver && ver.nav && ver.url === location.href ? ver : null;
        if (!corriendo && !reanudar) {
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
          await setRun(porRechazos ? { soloPanel: null, cartel: null, ventana } : { soloPanel: null, cartel: null });
          await log((pidio ? 'Seguir tras: ' + traba + ' (Claude, puente, lo pidió Leandro)' : 'Seguir desde el panel tras: ' + traba));
          alarma = null;
          if (pausa) pausa.soloPanel = false;
        }
        if (!corriendo) {
          if (c.tipo === 'empezar') await limpiarNoEsta();   // (0.7.1 parte B) Empezar: las «no está en el perfil» se vuelven a probar
          // (ronda 3, hallazgo 1) la orden guardada se consume acá; si retomarNav ya está en curso, sigue ELLA (nada arranca dos veces)
          const t = await enSerie(async () => {
            const o = await ordenNavDe();
            if (o) await S.remove('ordenNav');
            return { o, nav: RETOMAR };
          });
          if (t.nav) {
            if (t.o) { await setRun({ estado: 'corriendo', msg: 'Retomo tras ' + txtNav(t.nav) + '…', mano: false, cartel: null }); await log('Sigue: retomo tras ' + txtNav(t.nav)); }
            return { ok: true, nota: 'retomo sola tras ' + txtNav(t.nav) };
          }
          if (c.tipo === 'seguir' && t.o && t.o.nav && t.o.url === location.href) {
            await setRun({ estado: 'corriendo', msg: 'Sigo: retomo tras ' + txtNav(t.o.nav) + '…', soloPanel: null, cartel: null, tabId: TAB, vivo: Date.now(), mano: false });
            await log('Sigue: retomo tras ' + txtNav(t.o.nav) + ' (' + (t.o.tipo === 'frenar' ? 'Frenar' : 'Pausa') + ' pedido durante el cambio de página)');
            retomar(t.o.nav).catch(silencio);
            return { ok: true };
          }
          // (0.7.2 T0, R3-2) Empezar con una orden guardada: ya se sacó del storage (arriba, en serie); no se retoma ese cambio de página
          if (t.o && c.tipo === 'empezar') await log('· Empezar: descarto la orden guardada (' + (t.o.tipo === 'frenar' ? 'Frenar' : 'Pausa') + ' pedido durante ' + txtNav(t.o.nav) + ') y arranco de cero');
          // (0.7.2 T7) rutaProyecto: en el inicio de Flow / en otro proyecto, primero «MentraLabs»; si no, principal() como siempre
          // (0.7.2.17 A3) Empezar LIMPIO: la cuenta que recordaba la corrida anterior (run.cuenta, cuentaPendiente) se borra y se relee de
          // la pestaña (después de puedoArrancar, que la usa para la traba del proyecto). principal() la vuelve a anotar al arrancar
          if (c.tipo === 'empezar') await setRun({ cuenta: cuentaDePagina() || null, cuentaPendiente: null });
          rutaProyecto(c.tipo).catch(silencio);   // (0.6.0 v2l) huérfano a mitad de la corrida: su catch/finally ya no tiene storage
          return { ok: true };
        }
        if (mano) { pausa = null; levantadas++; mano.res(); return { ok: true }; }
        if (pausa) { pausa = null; levantadas++; setRun({ estado: msgEspera ? 'espera' : 'corriendo', msg: msgEspera, soloPanel: null, cartel: null }); log('Sigue (pausa levantada)'); }
        return { ok: true };
      }
      case 'pausa':   // PAUSA SUAVE: no manda nada nuevo; lo que ya genera termina y se baja
      case 'frenar':
        return ordenPausaFrenar(c);   // (ronda 3, hallazgo 1) también durante un cambio de página
      case 'elegir': {
        const ops = (await leer('opciones')) || {};
        const L = ops.items || [];
        let it = L.find((o) => o.id === c.item) || (!c.item && L.length === 1 ? L[0] : null);
        // (0.7.2.20, Leandro 15-11) el id CORTO («P01», «Profe», «c1B12»: CF.idCorto) si no es ambiguo entre los que esperan
        // elección; ambiguo → ✗ con los ids enteros (nunca se adivina)
        if (!it && c.item) {
          const r = CF.idCorto(L, c.item);
          if (r.ambiguos) return { ok: false, error: c.item + ' es ambiguo: ' + r.ambiguos.join(', ') + ' (usá el id entero)' };
          it = r.it || null;
        }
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
        return corriendo ? enCola(() => { sinEl(); return reintentarPuente(c); }, 'reintentar ' + (c.fallados ? 'los fallados' : (c.items || []).join(', '))) : reintentarPuente(c);
      }
      // (0.7.2.36) `puente_flow.py reelegir <id> <n> --de-leandro`: cambia la elección ya hecha (reelegirPuente) — con la corrida, entre pasos
      case 'reelegir':
        ELECCION.delete(c.item);
        return corriendo ? enCola(() => reelegirPuente(c), 'reelegir ' + c.item) : reelegirPuente(c);
      // (13-11 H76 c1-B12/B16/B17) `puente_flow.py ver <id>`: centra en pantalla las candidatas de un ítem que espera elección
      // (la grilla va de la más nueva a la más vieja: las de antes quedan abajo y `captura` sólo ve la pantalla). Sin clic: sólo la vista
      case 'ver': {
        // mover la vista mientras la extensión hace sus clics le corre el objetivo (13-11 23:15 real: `ver` con el video de B12 preparándose)
        if (enEnvio || ocupadoEn || mano) return { ok: false, error: 'ahora no (' + (enEnvio ? 'preparando un envío' : ocupadoEn || 'espera tu mano') + '): mover la vista le corre el clic; probá en unos segundos' };
        const els = (CANDIDATAS.get(c.item) || []).filter((e) => e && e.isConnected);
        if (!els.length) return { ok: false, error: (c.item || '?') + ' no tiene candidatas a la vista que esperen elección' };
        // la del MEDIO (o la n pedida): con la 1.ª al centro, las de la fila siguiente quedaban bajo la caja de prompt (23:10 real)
        const i = c.n ? Math.min(els.length, Math.max(1, +c.n)) - 1 : Math.floor((els.length - 1) / 2);
        centrar(els[i], true, 'ver las candidatas de ' + c.item);
        await raw(900);
        return { ok: true, item: c.item, n: els.length, centrada: i + 1, etiqueta: CF.etiqueta({ id: c.item }) };
      }
      case 'alternar':
        ELECCION.delete(c.item);
        if (corriendo && mano && PASO_ID && PASO_ID === c.item) return alternarConMano(c);   // (0.7.2.20) el ítem que espera la mano
        return corriendo ? enCola(() => { ELECCION.delete(c.item); return alternarPuente(c.item, c.origen, c); }, 'alternar ' + c.item) : alternarPuente(c.item, c.origen, c);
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
          const v = gruposActivos().filter((a) => a.g.clic && !a.g.completo && !CF.huerfanoG(a.g));   // (28-11) un huérfano no traba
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
        if (!esUrlProyecto(location.origin + location.pathname)) return { ok: false, error: 'Abrí un proyecto de Flow en esta pestaña' };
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
          await anotarSubida(r.t.key, c.nombre);   // (0.7.2.35 A) una subida nunca es la salida de un envío
          await log('· subida ' + c.nombre + ' (' + (r.porNombre ? 'por su nombre' : 'la única imagen nueva') + ')');
          return { ok: true, titulo: ref.titulo, por_nombre: r.porNombre, segundos: Math.round((Date.now() - t0) / 1000) };
        } catch (e) {
          return { ok: false, error: String((e && e.message) || e) };
        } finally {
          ocupadoEn = '';
          if (!corriendo) bg({ type: 'soltar' });   // (revisión B6) sin corrida nadie más lo suelta (el «Aceptar» del aviso lo adjuntó)
        }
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
    if (msg.type === 'tic') {   // (0.7.2.13) el tic del SW con la pestaña oculta: despierta las esperas vencidas
      despertar();
      responder({ ok: true, sigue: ocultaYCorre() });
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
      pausaEnvio: rango(c.pausaEnvio, T.pausa_entre_envios_s || [4, 12]),   // 15-11 Leandro «mitad al menos»: era [8, 25]
      filtroPieza: c.filtroPieza || '',
      modeloImagen: c.modeloImagen || '',
      modeloVideo: c.modeloVideo || '',
      aLaVez: [1, 2, 3, 4].includes(c.aLaVez) ? c.aLaVez : V.a_la_vez || 3,
      producto: c.producto || 'auto',
      avisos: c.avisos !== undefined ? c.avisos : V.avisos !== false,
      // (0.7.1 parte B, Leandro 03-11) PRENDIDO por defecto: «los videos los baja Leandro» (27-10) ya no rige. El interruptor sigue
      bajarVideos: c.bajarVideos !== false,
      bajarImagenes: c.bajarImagenes === true,   // (0.7.2.13) APAGADO por defecto: la elegida queda en Flow (también `bajarImagenes` de la cola)
      cuentas: CF.cuentasDe(c),                                  // (0.7.1) las cuentas, en orden
      resolucionMinima: CF.RESOLUCIONES.includes(c.resolucionMinima) ? c.resolucionMinima : '360p',
      proyectos: c.proyectos && typeof c.proyectos === 'object' ? c.proyectos : {},   // email → <id> (uno por cuenta)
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
    NV = X.variantes_video || 1;      // (0.7.1, Leandro 03-11) video ×1
    TAB = (await bg({ type: 'quien' })).tabId || null;
    aplicarCfg(await leer('cfg'));
    chrome.storage.onChanged.addListener((ch, area) => { if (area === 'local' && ch.cfg) aplicarCfg(ch.cfg.newValue); });
    const run = await leer('run');
    // (0.7.1 parte B) la página nueva tras navegar() (?hl=es, cambio de cuenta, vuelta): la marca fresca de ESTA pestaña dice que
    // fuimos nosotros → no es «se recargó»: retoma sola (retomarNav, tras `listo`). Igual se mira si vuelve de una página de Google
    const nav = await leer('navegacion');
    if (nav && (nav.tab !== TAB || Date.now() - (nav.ms || 0) > 60e3)) await S.remove('navegacion');
    const navOk = !!nav && nav.tab === TAB && Date.now() - (nav.ms || 0) <= 60e3;
    // (ronda 3, hallazgo 1) una orden de un cambio de página que NO es éste (F5, recarga, otra carga): ya no vale («Se recargó» manda)
    if (!navOk) { const o = await leer('ordenNav'); if (o && (o.tab === TAB || Date.now() - (o.ms || 0) > 3600e3)) await S.remove('ordenNav'); }
    if (navOk) {
      await frenoSiVuelveDeGoogle('Tras ' + (nav.motivo === 'hl' ? 'recargar con ?hl=es' : nav.motivo === 'proyecto' ? 'entrar al proyecto «' + MARCA() + '»' : 'cambiar de cuenta'));
      if (await leer('frenoCuenta')) {
        await S.remove(['navegacion', 'ordenNav']);
        await setRun({ estado: 'pausa', tabId: TAB, mano: false, cartel: null, msg: 'Frené tras navegar (' + nav.motivo + '): freno de cuenta, sigue Leandro desde el panel' });
      } else {
        // (ronda 3, hallazgo 1) una Pausa / Frenar pedida durante el cambio de página (en la vieja, o al SW mientras ésta cargaba) se
        // RESPETA: no se retoma. En serie con orden(): la que llega después ve RETOMAR y también se guarda
        await enSerie(async () => {
          let o = await ordenNavDe();
          if (!o) {
            RETOMAR = nav;
            const r0 = (await leer('run')) || {};
            await S.set({ run: { ...r0, estado: 'corriendo', tabId: TAB, vivo: Date.now(), mano: false, msg: 'Retomo tras ' + txtNav(nav) + '…' } });
            o = await ordenNavDe();   // la del SW pudo caer recién (el SW no va en esta serie)
            if (!o) return;
          }
          RETOMAR = null;
          await S.remove('navegacion');
          if (await aplicarOrdenNav(o, true)) await anotar(decirOrdenNav(o));
        });
      }
    } else
    // SEGUIR tras recargar la pestaña o cerrar Chrome/la PC: la corrida queda EN PAUSA (no arranca sola) y «Seguir»
    // retoma donde quedó; lo que tenía el clic hecho y no se vio llegar queda dudoso (nunca se reenvía)
    // (26-10 v2d, H3: también si la pestaña volvió en OTRA ruta de Flow —la home tras un login—: al entrar después al proyecto no debe seguir sola)
    if (run && CF.ACTIVOS.includes(run.estado) && (run.tabId === TAB || !CF.vivo(run))) {
      // (0.7.2.13) document.wasDiscarded: Chrome la DESCARTÓ (memoria; p. ej. minimizado mucho rato) y la recargó al volver a ella
      const desc = run.tabId === TAB && !!document.wasDiscarded;
      const como = run.tabId === TAB ? (desc ? 'Chrome descartó la pestaña de Flow (memoria) y la recargó' : 'Se recargó la pestaña') : 'Se cortó (¿se cerró Chrome?)';
      // 26-10 v2d (H3): la pestaña pudo irse a «Verificá que sos vos» de Google y volver: no sé qué pasó → sigue SÓLO Leandro, desde el panel
      // (27-10 v2j, Leandro) ya no es sólo panel: Claude puede Seguir por el puente (antes mira con `estado`)
      // (revisión T1-T3 #5) con una pausa SÓLO PANEL guardada (run.soloPanel: la pausa final del bloqueo, la Pausa del panel, un
      // rechazo…) el Seguir del puente se rechaza: el aviso no invita a Claude
      const soloP = !!run.soloPanel;
      const msgR = como + ': Seguir (' + (soloP ? 'sólo vos, desde el panel' : 'Claude por el puente o vos en el panel') + ') y retomo donde quedó (no reenvío nada)' + (await textoMemBloq());
      await setRun({ estado: 'pausa', tabId: TAB, mano: false, msg: msgR, limite: null, cartel: cartelDe('recarga', msgR, null, soloP, como), descartada: desc ? hora() : null });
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
    if (tfc && SEN_LIMITE().length && conocida(tfc, SEN_LIMITE().concat(SEN_LIMITE_PAGINA())) && !conocida(tfc, SEN_CUENTA()) && !/puntos|creditos|cuesta|recaptcha|costo|google/.test(norm(fcv.motivo || ''))) {
      await S.remove('frenoCuenta');
      await log('· el freno viejo «' + String(fcv.texto).slice(0, 120) + '» era un LÍMITE de Flow: desde la 0.5.0 es una espera, no un freno (lo saqué; Seguir: Claude o vos)');
    }
    // el puente: la pestaña despierta al service worker cada pocos segundos (así consulta al puente)
    const tick = setInterval(() => {
      try { chrome.runtime.sendMessage({ type: 'tick', oculta: ocultaYCorre(), ms: ticMs() }, () => void chrome.runtime.lastError); } catch (e) { clearInterval(tick); }
    }, 1000 * ((V.puente && V.puente.tick_s) || 3));
  }
  let RETOMAR = null;
  iniciar().finally(() => { listo = true; if (RETOMAR && !huerfano) retomar(RETOMAR).catch(silencio); });

  // (0.6.0 v2l) LECTORES sin efectos para mirar.js (el otro content script; mismo mundo aislado, la página no los ve):
  // los MISMOS que usa la cola (tarjetas, avisos, desafío, costo), así `puente_flow.py mirar` ve lo que ve la extensión
  const dueñoDe = (root) => { for (const [k, m] of MEM) for (const A of m.anclas) if (A.isConnected && (A === root || A.contains(root) || root.contains(A))) return k; return null; };
  window.ColaFlowLeer = Object.freeze({
    listo: () => !!SEL && !huerfano, sel: () => SEL, corriendo: () => corriendo, huerfano: () => huerfano || esHuerfano(),
    tiles, textosAviso, señalCuenta, señalAviso: typeof señalAviso === 'function' ? señalAviso : null, hayDesafio, costos,
    textoSuelto, tituloTarjeta, esFavorito, enComposer, dueñoDe, txt, vis, norm,
    // (0.7.0) las dos variantes de Flow (es / es-419): qué unidad dijo el costo, el botón de ajustes y el «Inicio»/«Iniciar» del fotograma
    unidadCosto: () => unidadCosto, botonAjustes, botonInicio,
    // (0.7.1 parte B) la cuenta de la pestaña, su panel (si está abierto) y el idioma de la página
    cuentaDePagina, panelCuenta, lang,
    // (0.7.1 ronda 2, §12.3) la opción elegida para el ítem que se está armando ({id, costo}) o null
    elegida: () => (enCompositor ? { id: enCompositor.id, costo: enCompositor.costo } : null),
  });
})();
