
// ---------------- escenarios del grupo «bajada» (26-10, arreglo de la revisión Cola Flow v2c): H1 (descarga + freno) y H7 (sin Escape/texto con aviso de cuenta)
// Se concatena con arnes_v2c.js (maqueta_bajada.js). Hooks del arnés: FLOW.demoraBajada(k) = ms entre el clic de calidad y el arranque de Chrome,
// FLOW.alCalidad(k) = el clic de calidad de la k-ésima descarga, FLOW.demoraFin, TECLAS (teclas de la extensión).
const apagarVigia = () => { W.MutationObserver = class { observe() {} disconnect() {} takeRecords() { return []; } }; };   // sólo valen los chequeos SINCRÓNICOS
function limpio(esperados) {   // ninguna tarjeta bajada 2 veces, todo con nombre de la cola, cada archivo de su ítem, y nada huérfano en el SW
  const claves = BAJADO.map((b) => (b.verdad || {}).clave);
  const rep = claves.filter((k, i) => k && claves.indexOf(k) !== i);
  chequeo(!rep.length, 'la MISMA tarjeta se bajó 2 veces: ' + rep.join(','));
  const sinNombre = BAJADO.filter((b) => !/__v\d+\.\w+$/.test(b.final));
  chequeo(!sinNombre.length, 'archivo SIN el nombre de la cola: ' + sinNombre.map((b) => b.final).join(','));
  chequeo(BAJADO.length === esperados, 'archivos ' + BAJADO.length + ' (esperaba ' + esperados + ')');
  chequeo(!(store.nombres || []).length && !Object.keys(store.bajadas || {}).length, 'quedó en el SW: nombres ' + JSON.stringify(store.nombres) + ' bajadas ' + JSON.stringify(store.bajadas));
  verdadOk();
  return 'archivos ' + BAJADO.length + ': ' + BAJADO.map((b) => b.final.split('/').pop()).join(' ');
}
async function frenarTrasCalidad(demoraMs, que) {   // la calidad se pulsa, 200 ms después Leandro toca Frenar, y la descarga arranca recién a los demoraMs
  await cargar({ ugc: 2, aLaVez: 1 });
  FLOW.demoraBajada = (k) => (k === 1 ? demoraMs : 120);
  let fr = null;
  FLOW.alCalidad = (k) => { if (k === 1) setTimeout(() => { fr = panel('frenar'); }, 200); };
  await panel('empezar');
  await hasta(() => fr, 60e3, 'Frenar tras pulsar la calidad');
  await hasta(() => estado() === 'frenado', 15e3, 'frenado');
  chequeo(BAJADO.length === 0, que + ': ya había bajado ' + BAJADO.length);
  return !!fr;
}
const E = {
  async 'bajada-parar-pendiente'() {   // H1: Frenar con la calidad pulsada y la descarga SIN arrancar (8 s) → Empezar enseguida → se espera ESA descarga, no se baja otra
    if (!(await frenarTrasCalidad(8000, 'parar pendiente'))) return '';
    const pend = (store.nombres || []).filter((n) => n.dlId == null).length;
    chequeo(pend === 1, 'el nombre pendiente no quedó en el SW (pendientes ' + pend + ')');
    const r = await panel('empezar');
    chequeo(r && r.ok, 'empezar: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo((store.log || []).some((l) => /antes de recargar/.test(l)), 'no adoptó la descarga pedida antes de frenar');
    return limpio(6);
  },
  async 'bajada-sw-reinicio'() {   // H1: igual, y el service worker se reinicia mientras la descarga no arrancó: el nombre vive en storage, el SW nuevo se lo pone
    if (!(await frenarTrasCalidad(5000, 'SW'))) return '';
    reiniciarSW();
    await hasta(() => BAJADO.length === 1, 20e3, 'la descarga arranca con el SW nuevo');
    chequeo(BAJADO.length === 1 && /__v1\.mp4$/.test((BAJADO[0] || {}).final || ''), 'la 1.ª descarga no salió con el nombre de la cola: ' + ((BAJADO[0] || {}).final));
    await esperar(1500);
    const r = await panel('empezar');
    chequeo(r && r.ok, 'empezar: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo((store.log || []).some((l) => /antes de recargar/.test(l)), 'no adoptó la descarga empezada antes del reinicio');
    return limpio(6);
  },
  async 'bajada-pendiente-vencido'() {   // H1: la calidad se pulsó pero la descarga NUNCA arranca (clic perdido): tras 1 min se baja de nuevo UNA vez, sin colgarse 120 s
    if (!(await frenarTrasCalidad(900e3, 'vencido'))) return '';
    RELOJ.off += 61e3;
    NOTAS.push(seg() + ' reloj +61 s');
    const t0 = Date.now();
    const r = await panel('empezar');
    chequeo(r && r.ok, 'empezar: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 100e3, 'terminado (no esperar los 120 s de un pendiente que nunca arrancó)');
    chequeo(Date.now() - t0 < 100e3, 'tardó ' + Math.round((Date.now() - t0) / 1000) + ' s');
    return limpio(6);
  },
  async 'bajada-cambio-url'() {   // H1: otra página de Flow en plena bajada (mismo corte que Frenar) → al volver y seguir se adopta la descarga
    await cargar({ ugc: 2, aLaVez: 1 });
    FLOW.demoraBajada = (k) => (k === 1 ? 4000 : 120);
    const url0 = W.location.pathname;
    FLOW.alCalidad = (k) => { if (k === 1) setTimeout(() => { W.history.pushState({}, '', '/project/otro-proyecto'); }, 200); };
    await panel('empezar');
    await hasta(() => estado() === 'frenado' && /Cambió la página/.test(run().msg || ''), 60e3, 'frenado por cambio de página');
    W.history.pushState({}, '', url0);
    await hasta(() => BAJADO.length === 1, 20e3, 'la descarga ya pedida termina con la pestaña frenada');
    chequeo(/__v1\.mp4$/.test((BAJADO[0] || {}).final || ''), 'la 1.ª descarga no salió con el nombre de la cola: ' + ((BAJADO[0] || {}).final));
    await esperar(1500);
    const r = await panel('empezar');
    chequeo(r && r.ok, 'empezar: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    return limpio(6);
  },
  async 'bajada-antes-calidad'() {   // H1 (control): el aviso llega con el menú abierto y SIN pulsar la calidad → no salió nada: el nombre se olvida (nada pendiente) y sin Escape
    await cargar({ ugc: 2, aLaVez: 1 });
    let a = null;
    let n0 = 0;
    FLOW.alMenu = (t, n) => { if (n === 1) { n0 = TECLAS.length; a = aviso('status', 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.'); } };
    await panel('empezar');
    await hasta(() => a, 40e3, 'aviso puesto');
    if (!a) return '';
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, 'freno de cuenta');
    await esperar(1500);
    chequeo(!(store.nombres || []).length && !Object.keys(store.bajadas || {}).length, 'quedó un nombre sin descarga en el SW: ' + JSON.stringify(store.nombres));
    chequeo(BAJADO.length === 0, 'bajó ' + BAJADO.length + ' con el aviso puesto');
    chequeo(TECLAS.length === n0, (TECLAS.length - n0) + ' tecla(s) de la extensión DESPUÉS del aviso');
    await seguirPanelHastaFin(a, 'menú abierto', 120e3);
    return limpio(6);
  },
  async 'bajada-texto-prompt'() {   // H7: vigía APAGADO y un aviso de cuenta aparece justo antes de escribir el prompt → ni una letra (escribirPrompt)
    apagarVigia();
    await recargar();
    await cargar({ broll: 1 });
    let a = null;
    let n0 = 0;
    const TEXTOS = [];
    const exec = d.execCommand;
    d.execCommand = (cmd, ui, val) => { if (a) TEXTOS.push(cmd + ':' + String(val || '').slice(0, 20)); return exec(cmd, ui, val); };
    // el aviso sale con el último clic antes de escribir (cerrar los ajustes): el vigía apagado no lo ve, sólo un chequeo sincrónico
    const alCerrar = () => { if (!a && $('#aj').hasAttribute('hidden')) { n0 = TECLAS.length; a = aviso('status', 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.'); } };
    if (!L.nueva) $('[aria-label="' + L.ajustes + '"]').addEventListener('click', alCerrar);
    else {   // (0.7.0) es-419: el botón sólo ABRE y lo que cierra el panel es el clic en el FONDO de la capa → el aviso sale con ESE clic
      let abierto = false;
      d.addEventListener('click', () => { abierto = !$('#aj').hasAttribute('hidden'); }, true);
      $('.cdk-overlay-backdrop').addEventListener('click', () => { if (abierto) alCerrar(); });
    }
    await panel('empezar');
    await hasta(() => a, 40e3, 'aviso puesto');
    if (!a) return '';
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 20e3, 'freno de cuenta');
    await esperar(1500);
    const nT = TEXTOS.length;   // (lo que se escribe DESPUÉS de seguir es normal: se cuenta acá)
    const nK = TECLAS.length - n0;
    chequeo(!nT, 'texto escrito DESPUÉS del aviso de cuenta: ' + TEXTOS.join(' | '));
    chequeo(!nK, nK + ' tecla(s) DESPUÉS del aviso');
    chequeo(ENVIOS.length === 0, ENVIOS.length + ' envío(s) con el aviso');
    await seguirPanelHastaFin(a, 'texto', 150e3);
    chequeo(ENVIOS.length === 2, 'tras seguir: envíos ' + ENVIOS.length);
    verdadOk();
    return 'texto tras el aviso ' + nT + ' · teclas ' + nK;
  },
  async 'bajada-texto-sondeo'() {   // H7: vigía APAGADO y el aviso aparece justo al empezar «Reutilizar petición» (sondear) → no se toca la caja del prompt
    FLOW.reut = true;
    await cargar({ ugc: 4 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 3, 30e3, '3 en vuelo');
    await esperar(800);
    apagarVigia();
    await recargar();
    await hasta(() => estado() === 'pausa' && /recarg/i.test(run().msg || ''), 8e3, 'en pausa tras recargar');
    let a = null;
    let n0 = 0;
    const TEXTOS = [];
    const exec = d.execCommand;
    d.execCommand = (cmd, ui, val) => { if (a) TEXTOS.push(cmd + ':' + String(val || '').slice(0, 20)); return exec(cmd, ui, val); };
    // (0.7.0) sondear busca el botón con buscarCss (querySelectorAll: el original «Reutilizar petición» primero y, si no está,
    // el sustituto) en vez de querySelector: se vigilan los dos; el original va siempre primero, así que es el MISMO momento
    const qs = W.Element.prototype.querySelector;
    const qsa = W.Element.prototype.querySelectorAll;
    const vigia = (s) => { if (!a && /Reutilizar/.test(String(s))) { n0 = TECLAS.length; a = aviso('status', 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.'); } };
    W.Element.prototype.querySelector = function (s) { vigia(s); return qs.apply(this, arguments); };
    W.Element.prototype.querySelectorAll = function (s) { vigia(s); return qsa.apply(this, arguments); };
    await panel('seguir');
    await hasta(() => a, 90e3, 'empieza «Reutilizar petición»');
    if (!a) return '';
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 20e3, 'freno de cuenta');
    await esperar(1500);
    chequeo(!TEXTOS.length, 'la caja del prompt se tocó DESPUÉS del aviso de cuenta: ' + TEXTOS.join(' | '));
    chequeo(TECLAS.length === n0, (TECLAS.length - n0) + ' tecla(s) DESPUÉS del aviso');
    return 'texto tras el aviso ' + TEXTOS.length + ' · teclas ' + (TECLAS.length - n0);
  },
  async 'bajada-texto-lista'() {   // H7: vigía APAGADO y el aviso sale al abrir la lista de recursos → no se escribe en «Buscar recursos» (escribirEn)
    apagarVigia();
    await recargar();
    await CF.cargarPegado(S, { tipo: 'ugc', texto: UGC(1), imagen: 'nadie-xyz' });   // sin tarjeta con ese título: va por la lista y escribe en la búsqueda
    await CF.ajustarCfg(S, { a_la_vez: 1 });
    let a = null;
    let n0 = 0;
    const TEXTOS = [];
    const exec = d.execCommand;
    d.execCommand = (cmd, ui, val) => { if (a) TEXTOS.push(cmd + ':' + String(val || '').slice(0, 20)); return exec(cmd, ui, val); };
    $('[aria-label="' + L.ingrediente + '"]').addEventListener('click', (e) => { if (e.__cdp && !a) { n0 = TECLAS.length; a = aviso('status', 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.'); } });
    await panel('empezar');
    await hasta(() => a, 60e3, 'aviso puesto al abrir la lista');
    if (!a) return '';
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 20e3, 'freno de cuenta');
    await esperar(1500);
    chequeo(!TEXTOS.length, 'se escribió DESPUÉS del aviso de cuenta: ' + TEXTOS.join(' | '));
    chequeo(TECLAS.length === n0, (TECLAS.length - n0) + ' tecla(s) DESPUÉS del aviso');
    return 'texto tras el aviso ' + TEXTOS.length + ' · teclas ' + (TECLAS.length - n0);
  },
};

(async () => {
  let resumen = '';
  try {
    if (!E[MODO]) throw new Error('escenario desconocido: ' + MODO);
    CF = require(EXT + 'comun.js');
    store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0] };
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
