// ---------------- escenarios «navorden» (0.7.1 ronda 3, 04-11): los hallazgos de REVISION-071.md sobre la MISMA Flow multicuenta
// de arnes_v2c.js (MULTI.perfil) que escenarios_cuentas.js. Se corren con maqueta_navorden.js; prefijo «no-». FALLA = hallazgo abierto.
//  · hallazgo 1 (GRAVE): una Pausa / un Frenar del panel DURANTE una navegación propia (?hl=es, cambio de cuenta /u/N/, «volver»)
//    se perdía y la corrida seguía y mandaba. Tres momentos (los de la revisión): (a) la página vieja sigue en su espera de 20 s;
//    (b) la vieja ya murió y la nueva carga (la orden la toma el SW); (c) la página nueva espera la cuenta / el prompt (retomarNav).
//    En los tres: la orden queda, NADA escribe «corriendo» encima, no sale nada, el Seguir del puente no la levanta (la Pausa del
//    panel) y el Seguir del panel retoma ESE cambio de página. Y la Pausa sin corrida no contesta ok
//  · hallazgo 2: masBarato vuelve a poner la ganadora (cuenta gratis, Omni primero, los Veo sin duración, 720p)
//  · hallazgo 3: tras rotar, sin la imagen elegida en disco → pausa literal, sin enviar (nunca buscarla por título allá)
//  · hallazgo 5: el avatar que tarda no da «no está»; sin avatar → pausa «No veo la cuenta», sin probar otras /u/N/
//  · hallazgo 6: el panel de la cuenta no queda abierto (Frenar mientras se lee; abre tarde) y, con un freno de cuenta, el motivo lo dice
//  · hallazgo 7: /u/N/ que termina FUERA de Flow → pausa (sólo panel) + aviso de Chrome
// En TODOS: ninguna dirección de Flow con un email (ni %40) y todas con hl=es; tocar algo del panel de la cuenta = TRAMPA = FALLA.
// NADA de Chrome, perfiles ni extensiones de verdad: todo es la página falsa de jsdom (regla 03-11 e).
const CU = ['leannnroldan@gmail.com', 'leaaroldan@gmail.com', 'lean.rldn@gmail.com', 'kojicobeauty@gmail.com'];
const PROY = ['25c52755-2314-493b-8349-f910aa55fc9d', '3a1f0c2e-7b4d-4e8a-9c61-0d2e5f7a8b90', '4b2e1d3f-8c5e-4f9b-8d72-1e3f6a8b9c01', '5c3f2e4a-9d6f-4a0c-9e83-2f4a7b9c0d12'];
const LP_ = 'Veo 3.1 - Lite [Lower Priority]';
const PAGA = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', LP_, 'Omni 1.1 Flash'];
const PAGA_SIN_LP = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Omni 1.1 Flash'];
const SOLO_VEO = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Veo 3.1 - Quality'];
const DESAFIO = 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.';
// el perfil «leo» de la prueba (el mismo de escenarios_cuentas.js): 4 cuentas, idiomas mezclados, saldos 14/50/0/7
function perfil(cambios = {}) {
  const P = [
    { email: CU[0], nombre: 'Leandro', lang: 'es', saldo: 14, renueva: '20:42', vid: PAGA_SIN_LP },
    { email: CU[1], nombre: 'Lea', lang: 'es-419', saldo: 50, renueva: '08:42', vid: PAGA },
    { email: CU[2], nombre: 'Lean', lang: 'es-419', ignoraHl: true, saldo: 0, renueva: '19:10', vid: SOLO_VEO, gratis: true },
    { email: CU[3], nombre: 'Koji', lang: 'es', saldo: 7, renueva: '06:05', vid: PAGA_SIN_LP },
  ];
  for (const [i, c] of Object.entries(cambios)) Object.assign(P[i], c);
  return P;
}
async function montar(pf, cfg, antesDeLaPagina) {
  MULTI.perfil = pf;
  FLOW.alNavegar = (url) => navegarA(url);
  dom.reconfigure({ url: 'https://flow.google.com/project/' + PROY[0] });
  pintarPagina();
  store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0], cuentas: CU.slice(), proyectos: Object.fromEntries(CU.map((e, i) => [e, PROY[i]])), ...(cfg || {}) };
  arrancarSW();
  if (antesDeLaPagina) antesDeLaPagina();   // (0.7.2 T0) p. ej. que falle el «quien» del content script nuevo
  nuevaInstancia();
  await esperar(400);
}
const LOG = () => store.log || [];
const logTiene = (re) => LOG().some((l) => re.test(l));
const videosE = () => ENVIOS.filter((e) => e.video);
const mp4 = () => BAJADO.filter((b) => /\.mp4$/.test(b.final));
const ultimas = (n) => LOG().slice(-(n || 8)).join(' | ');
const navsCuenta = () => NAVS.filter((n) => /\/u\/\d+\//.test(new URL(n.url).pathname + '/'));
const camino = (u) => { const x = new URL(u); return x.pathname + x.search; };
// cada escritura de run (estado + msg), con la hora: «corriendo» después de la orden = FALLA
const RUNS = [];
function vigilarRun() {
  storageDe(CH).onChanged.addListener((ch) => {
    if (!ch.run) return;
    const v = ch.run.newValue || {};
    RUNS.push({ ms: Date.now(), t: seg(), estado: v.estado, msg: String(v.msg || '').slice(0, 90) });
  });
}
// la navegación OBJETIVO (por su índice): `como(url)` la reemplaza; las demás, como siempre
const OBJ = { listo: false, url: null, idx: -1 };
function enganchar(esObj, como) {
  let k = 0;
  FLOW.alNavegar = (url) => {
    const i = k++;
    if (OBJ.url === null && esObj(url, i)) { OBJ.url = url; OBJ.idx = i; return como(url, i); }
    return navegarA(url);
  };
}
// sin el avatar «Cuenta de Google» (y, si se pide, sin la caja del prompt): la página nueva «todavía no terminó de pintar»
function ocultar(conPrompt) {
  const barra = $('#barra-cuenta');
  if (barra) barra.remove();
  const pr = conPrompt ? $('.ProseMirror') : null;
  if (pr) pr.style.display = 'none';
  NOTAS.push(seg() + ' SIN avatar' + (pr ? ' ni prompt' : ''));
  return () => { if (barra && !barra.isConnected) d.body.prepend(barra); if (pr) pr.style.display = ''; NOTAS.push(seg() + ' vuelve el avatar' + (pr ? ' y el prompt' : '')); };
}
const matarVieja = () => { const I = INST.actual; if (I && !I.muerta) { I.muerta = true; CTXS.delete(I); } };
const MOMENTO = {
  // (a) la página VIEJA sigue viva (en su espera de 20 s tras pedir la navegación): la orden le llega a ella
  a: async (url) => { OBJ.listo = true; await esperar(1500); await navegarA(url); },
  // (b) la vieja ya se fue y la nueva todavía no tiene content script (carga): la orden la contesta el SW
  b: async (url) => { matarVieja(); NOTAS.push(seg() + ' la pestaña CARGA (sin content script)'); OBJ.listo = true; await esperar(1500); await navegarA(url); },
  // (c) la página NUEVA en retomarNav: espera la cuenta (y el prompt) 3 s
  c: async (url) => { const p = navegarA(url); const vuelve = ocultar(true); OBJ.listo = true; setTimeout(vuelve, 3000); return p; },
};
// las tres navegaciones propias: con qué perfil se llega, cuál es la objetivo y qué dice la página nueva al retomar
const NAV = {
  hl: { pf: () => perfil({ 0: { lang: 'es-419' } }), cfg: null, obj: (u, i) => i === 0, camino: '/project/' + PROY[0] + '?hl=es', retomo: /^Retomo tras \?hl=es/ },
  cuenta: { pf: () => perfil({ 0: { saldo: 2 } }), cfg: null, obj: (u, i) => i === 0, camino: '/u/1/project/' + PROY[1] + '?hl=es', retomo: /^Retomo tras pasar a leaaroldan/ },
  // cuentas [A0, A1] y A1 NO está en el perfil: /u/1/ (está A0) → /u/0/ (A0) → «no está» → VUELVE a A0 sin créditos
  // (0.7.2 T3, #11) A1 se busca hasta /u/max(u_max = 5, cuentas − 1)/ (antes, hasta /u/1/): la vuelta ya no es la 3.ª navegación →
  // la objetivo es LA VUELTA (a /project/<A0> sin /u/N/, después de la 1.ª), no la de un índice fijo
  volver: { pf: () => perfil({ 0: { saldo: 2 }, 1: { ausente: true } }), cfg: { cuentas: [CU[0], CU[1]] }, obj: (u, i) => i > 0 && camino(u) === '/project/' + PROY[0] + '?hl=es', camino: '/project/' + PROY[0] + '?hl=es', retomo: /^Retomo tras volver/ },
};
const RE_MOMENTO = {   // qué camino tomó la orden (para que cada momento pruebe SU camino)
  a: /(⏸ Pausa pedida|⏹ Frenar pedido) mientras cambio de página/,
  b: /(⏸ Pausa pedida|⏹ Frenar pedido) mientras la pestaña cambia de página/,
  c: /(⏸ Pausa pedida|⏹ Frenar pedido) durante el cambio de página \(/,
};
function escNav(nav, tipo, mom) {
  return async () => {
    const C = NAV[nav];
    await montar(C.pf(), C.cfg);
    vigilarRun();
    enganchar(C.obj, MOMENTO[mom]);
    await cargar({ ugc: 1 });
    await panel('empezar');
    if (!(await hasta(() => OBJ.listo && (mom !== 'c' || C.retomo.test(run().msg || '')), 150e3, 'la navegación «' + nav + '» (momento ' + mom + ')'))) return '';
    chequeo(camino(OBJ.url) === C.camino, 'la navegación objetivo no es la esperada: ' + camino(OBJ.url) + ' (esperaba ' + C.camino + ') · ' + NAVS.map((n) => camino(n.url)).join(' → '));
    if (nav === 'volver') chequeo(NAVS.some((n) => /^\/u\/5\//.test(camino(n.url))), 'antes de volver no buscó A1 hasta /u/5/ (u_max): ' + NAVS.map((n) => camino(n.url)).join(' → '));   // (0.7.2 T3, #11)
    await esperar(50);
    const t0 = Date.now(), e0 = ENVIOS.length, n0 = NAVS.length;
    const r = await panel(tipo);
    chequeo(r && r.ok, tipo + ' del panel durante «' + nav + '» (' + mom + ') no contestó ok: ' + JSON.stringify(r));
    const fin = tipo === 'frenar' ? 'frenado' : 'pausa';
    await hasta(() => estado() === fin, 30e3, 'estado ' + fin + ' tras la orden');
    await esperar(6000);   // lo que antes pasaba: la página nueva escribía «corriendo», arrancaba y mandaba
    chequeo(estado() === fin, 'el estado no quedó ' + fin + ': ' + estado() + ' · ' + String(run().msg || '').slice(0, 120));
    chequeo(ENVIOS.length === e0, 'MANDÓ después de la orden: ' + ENVIOS.slice(e0).map((e) => (e.video ? 'video ' : 'imagen ') + e.modelo + ' @' + CF.usuario(e.cuenta || '')).join(' · '));
    chequeo(NAVS.length === n0, 'navegó después de la orden: ' + NAVS.slice(n0).map((n) => camino(n.url)).join(' → '));
    const corr = RUNS.filter((x) => x.ms > t0 && x.estado === 'corriendo');
    chequeo(!corr.length, '«corriendo» escrito ENCIMA de la orden: ' + corr.map((x) => x.t + ' «' + x.msg + '»').join(' | '));
    chequeo(RE_MOMENTO[mom].test(LOG().join('\n')), 'la orden no tomó el camino del momento ' + mom + ' (' + RE_MOMENTO[mom] + '): ' + ultimas(8));
    if (mom === 'c') chequeo(!RE_MOMENTO.a.test(LOG().join('\n')) && !RE_MOMENTO.b.test(LOG().join('\n')), 'momento c contestado por otro camino: ' + ultimas(8));
    chequeo(logTiene(/(⏸ Pausa pedida|⏹ Frenar pedido) durante el cambio de página \(.*\): no arranco en esta página/), 'la página nueva no anotó que respeta la orden: ' + ultimas(8));
    chequeo(store.ordenNav && store.ordenNav.url && store.ordenNav.tipo === tipo, 'la orden no quedó guardada en ESTA página: ' + JSON.stringify(store.ordenNav));
    if (tipo === 'pausa') {
      chequeo(!!run().soloPanel && /En pausa \(pedida\)/.test(run().msg || ''), 'la Pausa del panel sin soloPanel / sin su texto: ' + JSON.stringify({ msg: run().msg, soloPanel: run().soloPanel }));
      const rp = await puente('seguir');
      chequeo(rp && !rp.ok && /Sólo Leandro/.test(rp.error || ''), 'el Seguir del PUENTE no se rechazó tras la Pausa del panel: ' + JSON.stringify(rp));
      await esperar(1500);
      chequeo(ENVIOS.length === e0 && estado() === 'pausa', 'siguió con el Seguir del puente: ' + estado() + ' · envíos ' + (ENVIOS.length - e0));
    }
    const rs = await panel('seguir');
    chequeo(rs && rs.ok, 'el Seguir del panel: ' + JSON.stringify(rs));
    if (nav === 'volver') {
      await hasta(() => estado() === 'pausa' && /Sin créditos en ninguna cuenta/.test(run().msg || ''), 60e3, 'retomó la vuelta (Sin créditos)');
      chequeo(ENVIOS.length === 0, 'mandó algo sin créditos: ' + ENVIOS.length);
    } else {
      await hasta(() => estado() === 'terminado', 150e3, 'terminado tras el Seguir del panel');
      chequeo(videosE().length === 1 && mp4().length === 1, 'videos ' + videosE().length + ' · mp4 ' + mp4().length);
      if (nav === 'cuenta') chequeo(videosE()[0] && videosE()[0].cuenta === CU[1], 'el video no salió en leaaroldan: ' + JSON.stringify(videosE().map((e) => e.cuenta)));
      verdadOk();
    }
    chequeo(!store.ordenNav, 'la orden quedó guardada después del Seguir: ' + JSON.stringify(store.ordenNav));
    return nav + '/' + tipo + '/' + mom + ' · «' + (LOG().find((l) => RE_MOMENTO[mom].test(l)) || '').slice(0, 110) + '» · tras Seguir: ' + estado();
  };
}

async function panelTarde(como) {
  await montar(perfil({ 0: { saldo: 50 } }));
  let demorado = false, abrio = false;
  new W.MutationObserver((ms) => {   // (el panel de AHORA: la página redibujada lo vuelve a crear)
    const P = ms.map((m) => m.target).find((t) => t.id === 'panel-cuenta' && !t.hidden);
    if (demorado || !P) return;
    demorado = true;
    const guardado = d.createDocumentFragment();
    const quitar = como === 'vacio' ? [...P.childNodes] : [...P.querySelectorAll('.saldo, .renueva')];
    const ancla = como === 'vacio' ? null : P.querySelector('.email');
    for (const n of quitar) guardado.appendChild(n);
    P.hidden = true;
    NOTAS.push(seg() + ' el panel de la cuenta abrirá TARDE (' + como + ')');
    const iv = setInterval(() => {   // abre recién cuando la lectura se rindió («⚠ saldo sin leer»), medio segundo después
      if (!logTiene(/⚠ saldo sin leer en leannnroldan/)) return;
      clearInterval(iv);
      setTimeout(() => {
        if (ancla) ancla.after(guardado); else P.appendChild(guardado);
        P.hidden = false;
        abrio = true;
        NOTAS.push(seg() + ' ABRE el panel de la cuenta (tarde)');
      }, 500);
    }, 50);
  }).observe(d.body, { attributes: true, attributeFilter: ['hidden'], subtree: true });
  await cargar({ ugc: 1 });
  await panel('empezar');
  await hasta(() => logTiene(/el panel de la cuenta abrió tarde/), 60e3, '«el panel de la cuenta abrió tarde»');
  await esperar(800);
  chequeo(demorado && abrio, 'la prueba no demoró / no abrió tarde el panel (demorado ' + demorado + ' · abrió ' + abrio + ')');
  chequeo(logTiene(/· el panel de la cuenta abrió tarde: lo cerré/), 'no lo cerró: ' + ultimas(6));
  chequeo(CUENTA_PAG.cierres() >= 1, 'no se cerró con la X: cierres ' + CUENTA_PAG.cierres());
  chequeo(!CUENTA_PAG.abierto(), 'el panel quedó abierto');
  return como + ' · cierres ' + CUENTA_PAG.cierres() + ' · ' + (LOG().find((l) => /abrió tarde/.test(l)) || '');
}

const E = {
  // hallazgo 1 · «orden 'pausa' no contesta ok si no la aplicó»: sin corrida y sin cambio de página, la Pausa NO es ok; el Frenar sí
  // (escribe frenado). Nada queda guardado: el Empezar arranca y termina
  async 'no-pausa-sin-corrida'() {
    await montar(perfil({ 0: { saldo: 50 } }));
    await cargar({ ugc: 1 });
    let r = await panel('pausa');
    chequeo(r && !r.ok && /no hay nada que pausar/.test(r.error || ''), 'la Pausa del panel sin corrida contestó: ' + JSON.stringify(r));
    const dijo = String((r && r.error) || '');
    r = await puente('pausa');
    chequeo(r && !r.ok, 'la Pausa del puente sin corrida contestó: ' + JSON.stringify(r));
    chequeo(estado() !== 'pausa', 'escribió pausa sin corrida');
    r = await panel('frenar');
    chequeo(r && r.ok && estado() === 'frenado', 'el Frenar sin corrida: ' + JSON.stringify(r) + ' · ' + estado());
    r = await panel('pausa');
    chequeo(r && !r.ok, 'la Pausa con la corrida frenada contestó: ' + JSON.stringify(r));
    chequeo(!store.ordenNav, 'guardó una orden sin cambio de página: ' + JSON.stringify(store.ordenNav));
    r = await panel('empezar');
    chequeo(r && r.ok, 'Empezar: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(videosE().length === 1, 'videos ' + videosE().length);
    return 'pausa sin corrida: «' + dijo.slice(0, 70) + '» · ' + estado();
  },
  // hallazgo 2 · la cuenta GRATIS con Omni ANTES de los Veo (que no muestran duración) y mínimo 720p: Omni 720p (12) es la
  // ganadora, después se pusieron los Veo (y se descartaron) → hay que volver a ponerla. Antes: quedaba puesto Veo Quality → freno de costo
  async 'no-barato-720-gratis'() {
    await montar(perfil({ 0: { saldo: 50, gratis: true, vid: ['Omni 1.1 Flash', 'Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Veo 3.1 - Quality'] } }));
    await cargar({ ugc: 1 });
    const r = await CF.ajustarCfg(S, { resolucion_minima: '720p' });
    chequeo(r && r.ok, 'ajustes: ' + JSON.stringify(r));
    await panel('empezar');
    await hasta(() => ['terminado', 'frenado'].includes(estado()), 150e3, 'terminado');
    const v = videosE()[0] || {};
    chequeo(estado() === 'terminado' && !store.frenoCuenta, 'no terminó (¿freno de costo falso?): ' + estado() + ' · ' + JSON.stringify(store.frenoCuenta || null));
    chequeo(v.modelo === 'Omni 1.1 Flash' && v.res === '720p' && v.costo === 12, 'el video no salió en Omni 720p · 12: ' + JSON.stringify(v));
    chequeo(logTiene(/🎬 video 8 s en leannnroldan: Omni 1\.1 Flash 720p · 12/), 'sin «🎬 … Omni 1.1 Flash 720p · 12»: ' + LOG().filter((l) => /🎬/.test(l)).join(' | '));
    chequeo(!logTiene(/el costo de la página es/), 're-eligió por costo: ' + ultimas(6));
    verdadOk();
    return (LOG().find((l) => /🎬/.test(l)) || '').slice(0, 170);
  },
  // hallazgo 3 · rota con la imagen elegida SIN bajar a disco (en A no se ve su tarjeta cuando se la busca) → en B pausa con el
  // texto literal y su video NO sale (en B hay además una tarjeta ajena: nunca se busca por título allá)
  // (0.7.2 T3, §12.12 / R1) desde la T3 la pausa es en la cuenta de ORIGEN (A), ANTES de navegar: allá la tarjeta todavía se puede
  // buscar; B nunca se abre
  async 'no-imagen-sin-disco'() {
    await montar(perfil({ 0: { saldo: 2 }, 1: { lang: 'es' } }));
    await cargar({ broll: 1 });
    const [it] = items();
    let quitada = null;
    FLOW.alLeer = (k) => {   // en cuanto se decide rotar, la tarjeta elegida deja de verse en A
      if (quitada || k !== 'prog' || !logTiene(/cambio de cuenta apenas no quede nada en vuelo/)) return;
      const el = ((store.prog || {})[it.id] || {}).elegida;
      if (!el || !el.key) return;
      const id = String(el.key).replace(/^[a-z]:/, '');
      const img = [...d.querySelectorAll('#grilla img[data-media-id]')].find((i) => i.getAttribute('data-media-id') === id || claveDeSrc(i.src) === id);
      if (!img) return;
      quitada = id;
      img.closest('.tile').remove();
      NOTAS.push(seg() + ' QUITO la tarjeta elegida ' + id + ' (A)');
    };
    enganchar((u) => /\/u\/1\//.test(new URL(u).pathname), async (url) => {
      const p = navegarA(url);
      const t = d.createElement('div');
      t.className = 'tile';
      t.innerHTML = '<img data-media-id="ajena1" src="https://flow.google.com/asb/ajena1=s512" alt="Generated image">' + botones();
      $('#grilla').prepend(t);
      NOTAS.push(seg() + ' tarjeta AJENA en el proyecto de B');
      return p;
    });
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && /no tengo en disco la imagen elegida de/.test(run().msg || ''), 200e3, 'pausa «no tengo en disco la imagen elegida»');
    const msg = run().msg || '';
    chequeo(!!quitada, 'la prueba no quitó la tarjeta en A (no prueba nada)');
    chequeo(msg.startsWith('Voy a pasar a ' + CF.usuario(CU[1]) + ' y no tengo en disco la imagen elegida de ' + it.id), 'la pausa no lo dice literal (en A, antes de rotar): ' + msg);
    chequeo(logTiene(new RegExp('⚠ ' + it.id + ': no veo su imagen')), 'en A no anotó que no veía la imagen: ' + ultimas(8));
    await esperar(3000);
    chequeo(videosE().length === 0, 'salió el video con otra imagen: ' + JSON.stringify(videosE()));
    chequeo(navsCuenta().length === 0 && estado() === 'pausa', 'rotó igual (§12.12: la pausa es en A): navs ' + navsCuenta().length + ' · ' + estado());
    return '«' + msg.slice(0, 150) + '»';
  },
  // hallazgo 5 · el avatar de la página nueva tarda 2,5 s (el prompt ya está): NO es «está otra»; se espera y confirma leaaroldan
  async 'no-avatar-tarde'() {
    await montar(perfil({ 0: { saldo: 2 } }));
    enganchar((u, i) => i === 0, async (url) => { const p = navegarA(url); const vuelve = ocultar(false); setTimeout(vuelve, 2500); return p; });
    await cargar({ ugc: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(navsCuenta().length === 1 && camino(navsCuenta()[0].url) === '/u/1/project/' + PROY[1] + '?hl=es', 'navegaciones: ' + NAVS.map((n) => camino(n.url)).join(' → '));
    chequeo(logTiene(/👤 Cuenta: leaaroldan \(\/u\/1\/\)/), 'sin «👤 Cuenta: leaaroldan (/u/1/)»: ' + LOG().filter((l) => /👤|· en \/u/.test(l)).join(' | '));
    chequeo(!logTiene(/sin cuenta a la vista|no está en el perfil/), 'dio la cuenta por otra / no está: ' + ultimas(8));
    chequeo(videosE().length === 1 && videosE()[0].cuenta === CU[1] && mp4().length === 1, 'videos: ' + JSON.stringify(videosE().map((e) => e.cuenta)));
    chequeo(!((store.cuentas || {})[CU[1]] || {}).no_esta, 'leaaroldan quedó «no está»');
    verdadOk();
    return NAVS.map((n) => camino(n.url)).join(' → ') + ' · ' + (LOG().find((l) => /👤 Cuenta: leaaroldan/.test(l)) || '').slice(0, 80);
  },
  // hallazgo 5 · sin avatar NUNCA (30 s): pausa «No veo la cuenta…» y ninguna otra /u/N/
  async 'no-avatar-nunca'() {
    await montar(perfil({ 0: { saldo: 2 } }));
    enganchar((u, i) => i === 0, async (url) => { const p = navegarA(url); ocultar(false); return p; });
    await cargar({ ugc: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && /^No veo la cuenta de la página/.test(run().msg || ''), 90e3, 'pausa «No veo la cuenta»');
    chequeo(run().cuentaPendiente === CU[1], 'cuentaPendiente: ' + run().cuentaPendiente);
    chequeo(AVISOS.some((x) => x.id === 'colaflow-cuenta'), 'sin aviso: ' + AVISOS.map((x) => x.id).join(','));
    const n0 = NAVS.length;
    await esperar(3000);
    chequeo(NAVS.length === 1 && n0 === 1, 'probó otras sesiones: ' + NAVS.map((n) => camino(n.url)).join(' → '));
    chequeo(!((store.cuentas || {})[CU[1]] || {}).no_esta && !logTiene(/no está en el perfil/), 'leaaroldan quedó «no está»');
    chequeo(ENVIOS.length === 0, 'mandó algo: ' + ENVIOS.length);
    return '«' + String(run().msg || '').slice(0, 140) + '»';
  },
  // hallazgo 6 (a) · Frenar MIENTRAS se lee el saldo (el panel abierto, todavía sin el texto): el panel se CIERRA igual (la X, directo)
  async 'no-panel-frenar'() {
    await montar(perfil({ 0: { saldo: 50, sinTexto: true } }));
    await cargar({ ugc: 1 });
    await panel('empezar');
    if (!(await hasta(() => CUENTA_PAG.abierto(), 60e3, 'el panel de la cuenta abierto'))) return '';
    const r = await panel('frenar');
    chequeo(r && r.ok, 'Frenar: ' + JSON.stringify(r));
    await hasta(() => estado() === 'frenado', 20e3, 'frenado');
    await esperar(1000);
    chequeo(!CUENTA_PAG.abierto() && CUENTA_PAG.cierres() >= 1, 'el panel de la cuenta quedó ABIERTO tras el Frenar (cierres ' + CUENTA_PAG.cierres() + ')');
    chequeo(ENVIOS.length === 0, 'mandó algo: ' + ENVIOS.length);
    return 'aperturas ' + CUENTA_PAG.aperturas() + ' · cierres ' + CUENTA_PAG.cierres();
  },
  // hallazgo 6 (b) · el panel abre TARDE (cuando la lectura ya se rindió): en los 3 s siguientes se cierra. Dos formas de «todavía
  // no abrió»: «vacio» = el clic aún no pintó nada (ni texto ni la X); «oculto» = Flow deja el panel en el DOM, OCULTO y sin el
  // saldo (cerrar / vigilar tienen que mirar lo que se VE, no lo que está en el DOM)
  'no-panel-tarde': () => panelTarde('vacio'),
  'no-panel-tarde-oculto': () => panelTarde('oculto'),
  // hallazgo 6 (c) · un freno de CUENTA con el panel abierto: no se toca nada y el motivo le dice a Leandro que lo cierre con la X
  async 'no-panel-alarma'() {
    await montar(perfil({ 0: { saldo: 50, sinTexto: true } }));
    await cargar({ ugc: 1 });
    await panel('empezar');
    if (!(await hasta(() => CUENTA_PAG.abierto(), 60e3, 'el panel de la cuenta abierto'))) return '';
    const c0 = CUENTA_PAG.cierres();
    const a = aviso('alertdialog', DESAFIO);
    await frenoDeCuenta(a, 'desafío con el panel de la cuenta abierto');
    await esperar(1000);
    const fc = store.frenoCuenta || {};
    chequeo(/quedó abierto el panel de la cuenta: cerralo con la X/.test(fc.motivo || ''), 'el motivo del freno no dice que cierre el panel: ' + fc.motivo);
    chequeo(/quedó abierto el panel de la cuenta: cerralo con la X/.test(run().msg || ''), 'el panel (run.msg) no lo dice: ' + run().msg);
    chequeo(CUENTA_PAG.abierto() && CUENTA_PAG.cierres() === c0, 'con el freno de cuenta tocó el panel (cierres ' + c0 + '→' + CUENTA_PAG.cierres() + ')');
    CUENTA_PAG.panel.hidden = true;   // lo cierra Leandro
    return '«' + String(fc.motivo || '').slice(-90) + '»';
  },
  // hallazgo 7 · /u/1/ termina FUERA de Flow (una página de Google; sin content script; tab.url sin «tabs» = vacío): pausa (sólo
  // panel) + aviso de Chrome. Sin marca de navegación, o en una dirección de Flow, nada
  async 'no-fuera-de-flow'() {
    await montar(perfil({ 0: { saldo: 2 } }));
    const upd = (info, tab) => SW.actual.upd.forEach((f) => f(7, info, { id: 7, ...(tab || {}) }));
    chequeo(SW.actual.upd.length >= 1, 'el SW no escucha chrome.tabs.onUpdated');
    upd({ status: 'complete' });   // otra carga cualquiera, sin navegación nuestra
    await S.set({ navegacion: { motivo: 'hl', tab: 7, ms: Date.now(), url: 'https://flow.google.com/project/' + PROY[0] + '?hl=es' } });
    upd({ status: 'complete' }, { url: 'https://flow.google.com/project/' + PROY[0] + '?hl=es' });   // la nuestra, en Flow
    await esperar(600);
    chequeo(estado() !== 'pausa' && !AVISOS.some((x) => x.id === 'colaflow-fuera-de-flow') && store.navegacion, 'pausó sin estar fuera de Flow: ' + JSON.stringify(run()));
    await S.remove('navegacion');
    enganchar((u, i) => i === 0, async () => {
      matarVieja();
      NOTAS.push(seg() + ' la pestaña cae FUERA de Flow (página de Google, sin content script)');
      OBJ.listo = true;
      await esperar(300);
      upd({ status: 'loading' });
      upd({ status: 'complete' });
    });
    await cargar({ ugc: 1 });
    await panel('empezar');
    await hasta(() => OBJ.listo, 120e3, 'la navegación a /u/1/');
    await hasta(() => estado() === 'pausa' && /quedó fuera de Flow/.test(run().msg || ''), 10e3, 'pausa «fuera de Flow»');
    chequeo(/quedó fuera de Flow/.test(run().soloPanel || ''), 'sin soloPanel: ' + JSON.stringify(run()));
    chequeo(AVISOS.some((x) => x.id === 'colaflow-fuera-de-flow'), 'sin la notificación de Chrome: ' + AVISOS.map((x) => x.id).join(','));
    chequeo(!store.navegacion, 'la marca de navegación quedó');
    chequeo(logTiene(/⛔ La pestaña quedó fuera de Flow/), 'sin el renglón ⛔: ' + ultimas(5));
    const rp = await puente('seguir');
    chequeo(rp && !rp.ok, 'el Seguir del puente no se rechazó: ' + JSON.stringify(rp));
    chequeo(ENVIOS.length === 0, 'mandó algo: ' + ENVIOS.length);
    return '«' + String(run().msg || '').slice(0, 120) + '» · avisos ' + AVISOS.map((x) => x.id).join(',');
  },
};
for (const nav of ['hl', 'cuenta', 'volver']) for (const tipo of ['pausa', 'frenar']) for (const mom of ['a', 'b', 'c']) E['no-' + nav + '-' + tipo + '-' + mom] = escNav(nav, tipo, mom);

// (0.7.2 T0, REVISION-071 ronda 3) R3-1 · el «quien» de iniciar falla (el SW reiniciándose: bg() no tira, devuelve sin tabId) →
// TAB queda en null y la corrida arranca igual. Con la corrida VIVA, la Pausa y el Frenar del panel se aplican (en memoria, como
// siempre). Antes: «La extensión está cargando: probá de nuevo» (y el SW, sin marca de navegación, lo mismo) y seguía mandando
E['no-sin-tab'] = async () => {
  let fallo = 0;
  await montar(perfil({ 0: { saldo: 50 } }), null, () => {
    const C = SW.actual, h = C.onMsg[0];
    C.onMsg[0] = (msg, s, r) => {
      if (msg && msg.type === 'quien' && !fallo++) { NOTAS.push(seg() + ' el «quien» del content script FALLA (SW reiniciándose)'); r(undefined); return; }
      return h(msg, s, r);
    };
  });
  chequeo(fallo === 1, 'la prueba no hizo fallar el «quien» (no prueba nada): ' + fallo);
  vigilarRun();
  await cargar({ broll: 3 });   // 3 b-roll, 3 a la vez: tras el 1.er envío vienen más enseguida (lo que la Pausa tiene que cortar)
  let r = await panel('empezar');
  chequeo(r && r.ok, 'Empezar con TAB null: ' + JSON.stringify(r));
  if (!(await hasta(() => ENVIOS.length >= 1, 90e3, 'el 1.er envío'))) return '';
  await esperar(300);
  const e0 = ENVIOS.length;
  r = await panel('pausa');
  chequeo(r && r.ok, 'la Pausa del panel con la corrida viva y TAB null no contestó ok: ' + JSON.stringify(r));
  await hasta(() => estado() === 'pausa', 10e3, 'pausa tras la Pausa del panel');
  chequeo(logTiene(/Pausa pedida/), 'sin «Pausa pedida» en el registro: ' + ultimas(6));
  await esperar(8000);   // lo que antes pasaba: la pausa no llegaba y salía el video
  chequeo(estado() === 'pausa', 'el estado no quedó en pausa: ' + estado() + ' · ' + String(run().msg || '').slice(0, 100));
  chequeo(ENVIOS.length === e0, 'MANDÓ después de la Pausa: ' + ENVIOS.slice(e0).map((e) => (e.video ? 'video ' : 'imagen ') + e.modelo).join(' · '));
  r = await panel('seguir');
  chequeo(r && r.ok, 'el Seguir del panel: ' + JSON.stringify(r));
  if (!(await hasta(() => ENVIOS.length > e0, 120e3, 'otro envío tras Seguir'))) return '';
  const e1 = ENVIOS.length;
  chequeo(items().length === 3 && e1 < 6, 'la prueba no deja nada por mandar al Frenar (envíos ' + e1 + ')');
  r = await panel('frenar');
  chequeo(r && r.ok, 'el Frenar del panel con la corrida viva y TAB null no contestó ok: ' + JSON.stringify(r));
  await hasta(() => estado() === 'frenado', 20e3, 'frenado tras el Frenar del panel');
  await esperar(3000);
  chequeo(estado() === 'frenado', 'el estado no quedó frenado: ' + estado());
  chequeo(ENVIOS.length === e1, 'MANDÓ después del Frenar: ' + (ENVIOS.length - e1));
  chequeo(!store.ordenNav, 'guardó una orden sin cambio de página: ' + JSON.stringify(store.ordenNav));
  return 'TAB null · Pausa ok (envíos ' + e0 + ' → ' + ENVIOS.length + ') · Frenar ok · ' + estado();
};
// R3-2 · quedó una orden guardada (Pausa del panel durante ?hl=es, ya aplicada en ESTA página: misma url) y Leandro toca EMPEZAR
// en vez de Seguir: Empezar pasa por puedoArrancar (con la lista vacía contesta «Cargá una lista primero» y no toca la orden), y
// con la lista descarta la orden, lo anota y arranca de cero (principal): no «retomo tras ?hl=es» con los datos viejos
E['no-empezar-tras-orden'] = async () => {
  const C = NAV.hl;
  await montar(C.pf(), C.cfg);
  vigilarRun();
  enganchar(C.obj, MOMENTO.c);
  await cargar({ ugc: 1 });
  await panel('empezar');
  if (!(await hasta(() => OBJ.listo && C.retomo.test(run().msg || ''), 150e3, 'la navegación «hl» (momento c)'))) return '';
  await esperar(50);
  let r = await panel('pausa');
  chequeo(r && r.ok, 'la Pausa durante ?hl=es: ' + JSON.stringify(r));
  await hasta(() => estado() === 'pausa' && store.ordenNav && store.ordenNav.url, 30e3, 'la orden aplicada en ESTA página');
  await esperar(3000);
  const o = store.ordenNav || {};
  chequeo(o.url === W.location.href && o.tipo === 'pausa' && !!o.nav, 'la orden no quedó con la url de esta página: ' + JSON.stringify(o));
  // (1) Empezar SIN lista: puedoArrancar manda (antes: «reanudar» se lo salteaba y retomaba con la orden vieja)
  const cola = store.cola;
  await S.set({ cola: { ...cola, items: [] } });
  const n0 = LOG().length, e0 = ENVIOS.length;
  r = await panel('empezar');
  chequeo(r && !r.ok && /Cargá una lista primero/.test(r.error || ''), 'Empezar sin lista con la orden guardada no pasó por puedoArrancar: ' + JSON.stringify(r));
  await esperar(1500);
  chequeo(!LOG().slice(n0).some((l) => /retomo tras/i.test(l)), 'Empezar (sin lista) retomó el cambio de página viejo: ' + LOG().slice(n0).join(' | '));
  chequeo(!!store.ordenNav, 'el Empezar que no arrancó tocó la orden guardada');
  // (2) Empezar con la lista: descarta la orden (renglón), arranca de cero y termina
  await S.set({ cola });
  const n1 = LOG().length;
  r = await panel('empezar');
  chequeo(r && r.ok, 'Empezar con la lista: ' + JSON.stringify(r));
  await esperar(500);
  chequeo(!store.ordenNav, 'la orden quedó guardada tras Empezar: ' + JSON.stringify(store.ordenNav));
  chequeo(LOG().slice(n1).some((l) => /· Empezar: descarto la orden guardada \(Pausa pedido durante \?hl=es\) y arranco de cero/.test(l)), 'sin el renglón «Empezar: descarto la orden guardada…»: ' + LOG().slice(n1).join(' | '));
  await hasta(() => estado() === 'terminado', 150e3, 'terminado tras Empezar');
  chequeo(!LOG().slice(n1).some((l) => /retomo tras/i.test(l)), 'Empezar retomó el cambio de página viejo: ' + LOG().slice(n1).filter((l) => /retomo/i.test(l)).join(' | '));
  chequeo(ENVIOS.length - e0 === 1 && videosE().length === 1 && mp4().length === 1, 'envíos ' + (ENVIOS.length - e0) + ' · videos ' + videosE().length + ' · mp4 ' + mp4().length);
  verdadOk();
  return '«' + (LOG().slice(n1).find((l) => /descarto la orden/.test(l)) || '').slice(0, 120) + '» · ' + estado();
};
// (05-11, pedido del coordinador) los MISMOS R3-1 / R3-2 como los escribió la revisión B en v2u (escenarios_navorden.js de v2u):
// cubren lo que los de arriba no. v2v queda superconjunto; el texto del registro de Empezar es el de v2v.
// R3-1-b · el «quien» falla con un ERROR del puerto (lastError «Receiving end does not exist», no una respuesta vacía como en
// no-sin-tab): Empezar arranca igual; Pausa, Seguir y Frenar del panel con la corrida viva; el registro nunca dice «está cargando»
E['no-sin-tab-b'] = async () => {
  let fallaQuien = true;
  const aSW0 = aSW;
  aSW = (msg, snd, cb) => {
    if (!(fallaQuien && msg && msg.type === 'quien')) return aSW0(msg, snd, cb);
    NOTAS.push(seg() + ' el «quien» del SW FALLA (la pestaña queda sin identificar)');
    setTimeout(() => cb(undefined, 'Could not establish connection. Receiving end does not exist.'), 0);
  };
  await montar(perfil({ 0: { saldo: 50 } }));
  fallaQuien = false;
  chequeo(NOTAS.some((x) => /el «quien» del SW FALLA/.test(x)), 'la prueba no hizo fallar el «quien»');
  await cargar({ ugc: 2 });
  let r = await panel('empezar');
  chequeo(r && r.ok, 'Empezar con la pestaña sin identificar: ' + JSON.stringify(r));
  if (!(await hasta(() => estado() === 'corriendo' && ENVIOS.length >= 1, 120e3, 'la corrida viva, con un envío'))) return '';
  const e0 = ENVIOS.length;
  r = await panel('pausa');
  chequeo(r && r.ok, 'la Pausa del panel con la corrida viva y la pestaña sin identificar: ' + JSON.stringify(r));
  await hasta(() => estado() === 'pausa', 10e3, 'pausa');
  await esperar(5000);
  chequeo(estado() === 'pausa', 'no quedó en pausa: ' + estado() + ' · ' + String(run().msg || '').slice(0, 100));
  chequeo(ENVIOS.length === e0, 'MANDÓ en pausa: ' + ENVIOS.slice(e0).map((e) => (e.video ? 'video ' : 'imagen ') + e.modelo).join(' · '));
  const dijo = String(run().msg || '');
  r = await panel('seguir');
  chequeo(r && r.ok, 'el Seguir del panel: ' + JSON.stringify(r));
  await hasta(() => estado() === 'corriendo' || estado() === 'espera', 10e3, 'corriendo tras el Seguir');
  r = await panel('frenar');
  chequeo(r && r.ok, 'el Frenar del panel con la corrida viva y la pestaña sin identificar: ' + JSON.stringify(r));
  await hasta(() => estado() === 'frenado', 30e3, 'frenado');
  const e1 = ENVIOS.length;
  await esperar(3000);
  chequeo(estado() === 'frenado' && ENVIOS.length === e1, 'tras el Frenar: ' + estado() + ' · envíos ' + (ENVIOS.length - e1));
  chequeo(!LOG().some((l) => /está cargando/.test(l)), 'el registro dice «está cargando»: ' + ultimas(6));
  return 'pausa «' + dijo.slice(0, 60) + '» · después ' + estado() + ' · envíos ' + ENVIOS.length;
};
// R3-2-b · la orden guardada viene del cambio de CUENTA (no de ?hl=es como en no-empezar-tras-orden): Empezar arranca de cero
// («Arrancando…» en run), descarta la orden (renglón de v2v), no retoma, y el video sale en la cuenta nueva
E['no-empezar-tras-orden-b'] = async () => {
  const C = NAV.cuenta;
  await montar(C.pf(), C.cfg);
  vigilarRun();
  enganchar(C.obj, MOMENTO.c);
  await cargar({ ugc: 1 });
  await panel('empezar');
  if (!(await hasta(() => OBJ.listo && C.retomo.test(run().msg || ''), 150e3, 'la navegación «cuenta» (momento c)'))) return '';
  await esperar(50);
  const r = await panel('pausa');
  chequeo(r && r.ok, 'la Pausa del panel durante el cambio de cuenta: ' + JSON.stringify(r));
  await hasta(() => estado() === 'pausa' && store.ordenNav && store.ordenNav.url && logTiene(/⏸ Pausa pedida durante el cambio de página \(.*\): no arranco en esta página/), 30e3, 'la pausa aplicada en la página nueva, con la orden guardada');
  await esperar(3500);   // vuelven el avatar y el prompt (3 s): la página nueva queda quieta en pausa
  chequeo(estado() === 'pausa' && ENVIOS.length === 0, 'antes del Empezar: ' + estado() + ' · envíos ' + ENVIOS.length);
  const guardada = JSON.stringify({ tipo: store.ordenNav && store.ordenNav.tipo, nav: store.ordenNav && store.ordenNav.nav && store.ordenNav.nav.motivo });
  const t0 = Date.now(), l0 = LOG().length;
  const re = await panel('empezar');
  chequeo(re && re.ok, 'Empezar tras la Pausa: ' + JSON.stringify(re));
  await hasta(() => estado() === 'terminado', 150e3, 'terminado tras el Empezar');
  const tras = RUNS.filter((x) => x.ms >= t0);
  chequeo(!tras.some((x) => /retomo tras/i.test(x.msg)), 'Empezar RETOMÓ el cambio de página guardado: ' + tras.filter((x) => /retomo/i.test(x.msg)).map((x) => x.t + ' «' + x.msg + '»').join(' | '));
  chequeo(tras.some((x) => x.estado === 'corriendo' && /^Arrancando/.test(x.msg)), 'Empezar no arrancó de cero («Arrancando…»): ' + tras.map((x) => x.estado + ' «' + x.msg + '»').slice(0, 4).join(' | '));
  chequeo(!LOG().slice(l0).some((l) => /Sigue: retomo tras/.test(l)), 'el registro dice «Sigue: retomo tras»: ' + ultimas(8));
  chequeo(LOG().slice(l0).some((l) => /· Empezar: descarto la orden guardada \(Pausa pedido durante pasar a leaaroldan\) y arranco de cero/.test(l)), 'el registro no dice que descarta la orden: ' + ultimas(8));
  chequeo(!store.ordenNav, 'la orden quedó guardada después del Empezar: ' + JSON.stringify(store.ordenNav));
  chequeo(videosE().length === 1 && videosE()[0].cuenta === CU[1], 'videos ' + JSON.stringify(videosE().map((e) => CF.usuario(e.cuenta || ''))));
  verdadOk();
  return 'orden ' + guardada + ' · Empezar: «' + (LOG().slice(l0).find((l) => /descarto/.test(l)) || '').slice(0, 90) + '» · ' + estado();
};

(async () => {
  let resumen = '';
  try {
    if (!E[MODO]) throw new Error('escenario desconocido: ' + MODO);
    CF = require(EXT + 'comun.js');
    Object.assign(SELJ.ext, { variantes_video: 1, forzar_hl: true });   // los de fábrica (el arnés los pone en ×3 / sin hl para los viejos)
    BAJAR_EN_ARRANQUE = false;   // «bajar videos» como viene: PRENDIDO (regla 03-11)
    resumen = await E[MODO]();
    chequeo(!NOTAS.some((x) => /NO REAL/.test(x)), 'clic no real');
    for (const n of NAVS) {   // regla 03-11 d: nunca un email en la dirección; siempre hl=es; nunca AccountChooser ni otra página
      const u = new URL(n.url);
      chequeo(!/@|%40/i.test(n.url), 'EMAIL en la dirección: ' + n.url);
      chequeo(u.origin === 'https://flow.google.com' && u.searchParams.get('hl') === 'es' && !u.searchParams.has('authuser'), 'dirección rara: ' + n.url);
    }
    chequeo(!CUENTA_PAG || !CUENTA_PAG.abierto(), 'quedó abierto el panel de la cuenta');
  } catch (e) {
    FALLAS.push('EXCEPCIÓN ' + (e && e.stack));
  }
  if (FALLAS.length) {
    console.log('LOG\n  ' + LOG().slice(-40).join('\n  '));
    console.log('NOTAS ' + NOTAS.join(' | ').slice(-2500));
  }
  console.log(`VEREDICTO ${MODO} ${FALLAS.length ? 'FALLA' : 'OK'} · ${resumen || ''}` + (FALLAS.length ? '\n  - ' + [...new Set(FALLAS)].slice(0, 12).join('\n  - ') : ''));
  process.exit(0);
})();
