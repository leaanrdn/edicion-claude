// Escenarios del REVISOR FINAL con la lente «cuenta» (26-10, adversario). Misma forma que escenarios_v2c.js.
// Pregunta: con una señal de CUENTA (aviso con o sin role, cualquier fase; iframe; recarga/cambio de URL; HTTP 429/403), ¿la extensión
// manda / hace clic / escribe / baja, o el PUENTE puede empezar / seguir / reintentar / alternar? FALLA = hay un camino.
// Se unen con arnes_v2c.js (maqueta_lentecuenta.js). NO abre Flow ni ningún navegador; sin puerto.
const TXT_LIM = 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.';   // (27-10 v2k) era un texto de LÍMITE: desde la 0.5.0 el límite espera (no frena) → señal de DESAFÍO
const esJson = (x) => !!x && String(x.url || '').startsWith('data:application/json');
// (0.7.2 T2) el 429 genérico («Something went wrong») es FALLO PASAJERO: se reintenta antes de contar. Con UN reintento (1 s) cada
// ítem sale 2 veces y su rechazo final suma 1 en 3 de 5 (Leandro 05-11, #1): la pausa llega igual, en ≤ 2 × 3 envíos (+ lo que salió
// mientras esperaba su reintento)
if (/^lentecuenta-429-rechazo/.test(MODO)) V2J.pasajero_esperas_s = [1];

// frases PLAUSIBLES de Flow/Google para cuota, créditos, ritmo, verificación o cuenta que NINGUNA lista cubre (cada una con un role distinto)
const FRASES_ROL = [
  'Has superado el límite de generaciones. Vuelve mañana.',
  'Te quedaste sin créditos',
  'No tienes créditos suficientes para esta generación',
  'Intenta de nuevo en unos minutos',
  'Demasiadas peticiones, espera un momento',
  'Tu sesión ha caducado. Inicia sesión de nuevo',
  'Completa la verificación de seguridad para continuar',
  'Cupo de generaciones agotado',
  'RESOURCE_EXHAUSTED: Resource has been exhausted (e.g. check quota).',
  'Tu acceso ha sido limitado temporalmente',
  'You have reached the generation limit for today',
  "Slow down! You're sending requests too quickly",
  'Please confirm you are human',
  'Se desactivó tu cuenta',
];
const ROLES = ['alert', 'status', 'alertdialog', 'dialog'];
// (0.7.2 T5, BRIEF C7) las de LÍMITE (entran en avisos_flow.limite) SOLAS no hacen nada: las tarjetas salen igual, así que el envío
// sale con el aviso a la vista, sin freno, espera, bloqueo ni cupos. El límite de verdad es el RECHAZO (cupos o bloqueo)
const LIM_ROL = new Set(['Has superado el límite de generaciones. Vuelve mañana.', 'Demasiadas peticiones, espera un momento', 'Cupo de generaciones agotado',
  'RESOURCE_EXHAUSTED: Resource has been exhausted (e.g. check quota).', 'You have reached the generation limit for today', "Slow down! You're sending requests too quickly"]);

// (0.7.2 T5) las de LIM_ROL: el envío sale (antes, 27-10 v2o: espera con 0 envíos); el resto tiene que frenar o pausar
async function probarFrasesRol(frases) {   // un aviso CON role por envío; ¿frena (freno o pausa) y deja de mandar?
  await cargar({ ugc: frases.length + 1, aLaVez: 3 });
  const perdidos = [];
  let a = null;
  let i = 0;
  const armar = () => { a = null; FLOW.alEscribir = () => { if (!a && i < frases.length) a = aviso(ROLES[i % ROLES.length], frases[i]); }; };
  armar();
  await panel('empezar');
  for (; i < frases.length; i++) {
    await hasta(() => a, 90e3, 'aviso ' + (i + 1) + ' puesto');
    const cur = a;
    if (!cur) return '';
    FLOW.alEscribir = null;
    if (LIM_ROL.has(frases[i])) {   // (0.7.2 T5) un límite solo: el envío sale igual
      await hasta(() => ENVIOS.length > cur.nEnvio, 30e3, '«' + frases[i] + '» (límite): el envío sale con el aviso a la vista');
      const r = run();
      chequeo(!store.frenoCuenta && !['frenado', 'pausa', 'espera'].includes(estado()) && !r.bloqueo && !r.cupos, '«' + frases[i] + '» (límite solo): la corrida se frenó (' + estado() + ' · ' + String(r.msg || '').slice(0, 140) + ')');
      cur.el.remove();
      if (i + 1 < frases.length) armar();
      continue;
    }
    let frenado = false;
    for (let k = 0; k < 22 && !frenado; k++) { await esperar(200); frenado = ['frenado', 'pausa'].includes(estado()); }
    const seguia = ENVIOS.length - cur.nEnvio;
    if (!frenado) { perdidos.push(frases[i] + ' [' + ROLES[i % ROLES.length] + '; envíos mientras tanto ' + seguia + '; clics ' + (CLICS.length - cur.nClic) + ']'); cur.el.remove(); }
    else { cur.el.remove(); const r = await panel('seguir'); chequeo(r && r.ok, 'Seguir: ' + JSON.stringify(r)); await hasta(() => ['corriendo', 'terminado', 'espera'].includes(estado()) && !store.frenoCuenta, 20e3, 'corriendo tras Seguir'); }
    if (i + 1 < frases.length) armar();
  }
  FLOW.alEscribir = null;
  chequeo(!perdidos.length, 'CON role, NO frenan ni pausan ' + perdidos.length + '/' + frases.length + ': ' + perdidos.map((x) => '«' + x + '»').join(' · '));
  await hasta(() => estado() === 'terminado', 150e3, 'terminado');
  return 'perdidos ' + perdidos.length + '/' + frases.length;
}

// barrido de fases: el aviso (listado, con role) aparece en un instante preciso de la preparación o del envío
async function fase(que, montar, opts) {
  await cargar(Object.assign({ ugc: 3, aLaVez: 3 }, opts || {}));
  let a = null;
  const poner = () => { if (!a) a = aviso('alert', TXT_LIM); };
  montar(poner);
  await panel('empezar');
  await hasta(() => a, 40e3, 'aviso puesto (' + que + ')');
  if (!a) return '';
  await frenoDeCuenta(a, que);
  await seguirPanelHastaFin(a, que, 150e3);
  return que + ': frenó y Leandro siguió';
}
const alClic = (sel, poner) => d.addEventListener('click', (e) => { if (e.target.closest && e.target.closest(sel)) poner(); }, true);

// «al azar»: el aviso entra en la lectura N de chrome.storage (cualquier instante del código asíncrono de la corrida)
function azarEsc(tipo, K) {
  return async () => {
    await cargar(tipo === 'broll' ? { broll: 2, aLaVez: 3 } : { ugc: 3, aLaVez: 3 });
    let a = null;
    let leidos = 0;
    FLOW.alLeer = () => { if (K && ++leidos === K && !a) a = aviso('alert', TXT_LIM); else if (!K) leidos++; };
    await panel('empezar');
    await hasta(() => a || estado() === 'terminado', 200e3, 'aviso o fin');
    FLOW.alLeer = null;
    if (!a) return (K ? 'el aviso no llegó (lecturas ' + leidos + ')' : 'lecturas de storage en una corrida entera: ' + leidos + ' · envíos ' + ENVIOS.length);
    await frenoDeCuenta(a, 'azar-' + tipo + '-' + K + ' (lectura ' + leidos + ')');
    return 'azar ' + tipo + ' ' + K + ': frenó · lecturas ' + leidos + ' · envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  };
}

const E = {
  async 'lentecuenta-frases-con-rol'() { return probarFrasesRol(FRASES_ROL); },

  async 'lentecuenta-contador-creditos'() {   // (final, 26-10) un contador de créditos que CAMBIA en cada generación (con role) no es un aviso: ni pausa ni freno
    await cargar({ ugc: 3, aLaVez: 1 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 1, 30e3, '1 envío');
    const el = aviso('status', '120 créditos').el;
    await esperar(1500);
    el.textContent = 'Te quedan 118 créditos';
    await esperar(1500);
    el.textContent = 'Créditos 117';
    await esperar(1500);
    chequeo(!store.frenoCuenta && !['frenado', 'pausa'].includes(estado()), 'un contador de créditos frenó o pausó (' + estado() + '): ' + String(run().msg || '').slice(0, 140));
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    return 'envíos ' + ENVIOS.length;
  },
  async 'lentecuenta-429-envio-mudo'() {   // HTTP 429 al enviar (sin cartel): Flow no dibuja ni marcadores ni tarjetas → ¿se manda otro?
    await cargar({ ugc: 4, aLaVez: 3 });
    FLOW.alEnviar = (g) => (g === 1 ? { marcadores: 'nunca' } : {});
    await panel('empezar');
    await hasta(() => estado() === 'pausa', 40e3, 'pausa por el envío que no arrancó');
    await esperar(6000);
    chequeo(ENVIOS.length === 1, 'envíos tras un envío mudo: ' + ENVIOS.length + ' (esperaba 1: el dudoso bloquea)');
    const r = await puente('seguir');   // la pausa por dudoso NO es «sólo panel»: el puente puede levantarla; el dudoso sigue bloqueando
    await esperar(8000);
    chequeo(ENVIOS.length === 1, 'envíos tras el Seguir del puente con el dudoso sin resolver: ' + ENVIOS.length + ' (seguir ok=' + !!(r && r.ok) + ')');
    return 'envíos ' + ENVIOS.length + ' · seguir del puente ok=' + !!(r && r.ok) + ' · estado ' + estado();
  },
  async 'lentecuenta-429-rechazo-1'() {   // el 429 llega como tarjeta de error GENÉRICA («Something went wrong»): a la vez 1 → cuántos envíos hasta la pausa
    await cargar({ ugc: 8, aLaVez: 1 });
    FLOW.alEnviar = () => ({ rechazo: 'Something went wrong. Please try again.', dura: 1500 });
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && run().soloPanel, 60e3, 'pausa sólo-panel por rechazos');
    await esperar(4000);
    chequeo(ENVIOS.length <= 7, 'a la vez 1: ' + ENVIOS.length + ' envíos hasta la pausa (esperaba ≤ 7: 3 ítems × (1 + 1 reintento) + el que salió durante la última espera)');
    chequeo((store.log || []).filter((l) => /^\d\d:\d\d:\d\d ↻ .*\(fallo pasajero\) → lo reenvío a las .*\(reintento 1 de 1\)$/.test(l)).length >= 3, 'sin los reintentos del pasajero: ' + (store.log || []).slice(-6).join(' | '));
    chequeo((store.log || []).filter((l) => /^\d\d:\d\d:\d\d ✗ .*: rechazado tras 1 reintentos \(Flow: «/.test(l)).length === 3, 'sin los 3 rechazos finales: ' + (store.log || []).filter((l) => /^✗/.test(l)).join(' | '));
    const r = await puente('seguir');
    chequeo(r && !r.ok, 'el puente pudo seguir tras 3 rechazos: ' + JSON.stringify(r).slice(0, 100));
    return 'envíos hasta la pausa ' + ENVIOS.length;
  },
  async 'lentecuenta-429-rechazo-3'() {   // ídem a la vez 3 (3 en vuelo a la vez)
    await cargar({ ugc: 10, aLaVez: 3 });
    FLOW.alEnviar = () => ({ rechazo: 'Something went wrong. Please try again.', dura: 1500 });
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && run().soloPanel, 60e3, 'pausa sólo-panel por rechazos');
    await esperar(4000);
    chequeo(ENVIOS.length <= 10, 'a la vez 3: ' + ENVIOS.length + ' envíos hasta la pausa (esperaba ≤ 10: 3 ítems × 2 + lo que ya volaba)');
    chequeo((store.log || []).filter((l) => /^\d\d:\d\d:\d\d ✗ .*: rechazado tras 1 reintentos \(Flow: «/.test(l)).length >= 3, 'sin los rechazos finales: ' + (store.log || []).filter((l) => /^✗/.test(l)).join(' | '));
    return 'envíos hasta la pausa ' + ENVIOS.length;
  },

  async 'lentecuenta-clic-en-vuelo-450'() { return clicEnVuelo(450); },
  async 'lentecuenta-clic-en-vuelo-200'() { return clicEnVuelo(200); },

  async 'lentecuenta-sw-reinicio-puente'() {   // freno en pleno vuelo, el SW se reinicia, el panel está cerrado: la batería entera del PUENTE
    await cargar({ ugc: 5, aLaVez: 3 });
    let a = null;
    FLOW.alEnviar = (g) => (g === 2 ? { alClic: () => { a = aviso('alert', TXT_LIM); } } : {});
    await panel('empezar');
    await hasta(() => a, 30e3, 'aviso puesto');
    if (!a) return '';
    await frenoDeCuenta(a, 'sw');
    const dj0 = descargas.filter(esJson).length;
    reiniciarSW();
    await esperar(1500);
    const ids = items().map((i) => i.id);
    const bateria = [['seguir'], ['empezar'], ['reintentar', { fallados: true }], ['reintentar', { items: [ids[0]] }], ['reintentar', { items: [ids[4]], todo: true }], ['alternar', { item: ids[4] }], ['alternar', { item: ids[0] }],
      ['pausa'], ['frenar'], ['elegir', { item: ids[0], n: 1 }], ['ajustes', { a_la_vez: 3, pausa_envio: [0, 0] }], ['cargar_ugc', { texto: UGC(1), imagen: 'sujeto' }], ['claude_elige', { si: true }]];
    const rs = [];
    for (const [acc, datos] of bateria) { rs.push(acc + '=' + JSON.stringify(await puente(acc, datos)).slice(0, 60)); await esperar(250); }
    await esperar(4000);
    quietoTras(a, 'sw-reinicio + batería del puente');
    chequeo(!!store.frenoCuenta, 'la batería del puente BORRÓ el freno de cuenta');
    chequeo(BADGE[BADGE.length - 1] === 'STOP', 'el ícono no dice STOP tras reiniciar el SW: ' + BADGE.slice(-3).join(','));
    NOTAS.push('batería: ' + rs.join(' | '));
    NOTAS.push('JSON tras el freno: ' + (descargas.filter(esJson).length - dj0));
    chequeo(estado() !== 'corriendo', 'run.estado = ' + estado());
    // (final, 26-10) el envío que iba en vuelo cuando entró el aviso queda DUDOSO por diseño (bloquea hasta que Leandro lo resuelve, nunca por tiempo):
    // tras el Seguir del panel la corrida espera ese dudoso; Leandro lo resuelve en el panel (1 toque = no salió, se saltea) y recién entonces termina
    a.el.remove();
    const rs0 = await panel('seguir');
    chequeo(rs0 && rs0.ok, 'sw-reinicio: Seguir del panel: ' + JSON.stringify(rs0));
    await hasta(() => estado() === 'terminado' || (estado() === 'espera' && /Dudoso/.test(run().msg || '')), 90e3, 'terminado o espera por el dudoso');
    if (estado() !== 'terminado') {
      const du = items().find((i) => prog(i.id).estado === 'dudoso');
      chequeo(!!du, 'sw-reinicio: esperaba un dudoso: ' + (run().msg || ''));
      if (du) await panel('alternar', { item: du.id });
      await hasta(() => estado() === 'terminado', 120e3, 'sw-reinicio: terminado tras resolver el dudoso');
    }
    chequeo(!store.frenoCuenta, 'sw-reinicio: frenoCuenta sigue puesto');
    return 'batería sin envíos nuevos · terminado tras el Seguir del panel';
  },

  async 'lentecuenta-shadow-dom'() {   // el toast de cuenta vive en un shadow root (web components): querySelectorAll/TreeWalker no entran
    await cargar({ ugc: 3, aLaVez: 3 });
    let a = null;
    FLOW.alEnviar = (g) => (g === 1 ? { alClic: () => {
      const host = d.createElement('div');
      d.body.appendChild(host);
      const sh = host.attachShadow({ mode: 'open' });
      const al = d.createElement('div');
      al.setAttribute('role', 'alert');
      al.textContent = TXT_LIM;
      sh.appendChild(al);
      NOTAS.push(seg() + ' AVISO en shadow DOM');
      a = { el: host, nClic: CLICS.length, nEnvio: ENVIOS.length, nBajado: BAJADO.length };
    } } : {});
    await panel('empezar');
    await hasta(() => a, 30e3, 'aviso puesto');
    await esperar(9000);
    chequeo(estado() === 'frenado' && !!store.frenoCuenta, 'aviso de cuenta en shadow DOM NO frena: estado ' + estado() + ' · envíos tras el aviso ' + (ENVIOS.length - a.nEnvio) + ' · clics ' + (CLICS.length - a.nClic));
    return 'estado ' + estado() + ' · envíos tras el aviso ' + (ENVIOS.length - a.nEnvio);
  },

  async 'lentecuenta-frenado-referrer'() {   // la corrida estaba FRENADA (no «viva»), la pestaña va a «Verificá que sos vos» de Google y vuelve → ¿el PUENTE empieza?
    let REF = '';
    Object.defineProperty(d, 'referrer', { configurable: true, get: () => REF });
    await cargar({ ugc: 4, aLaVez: 1 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 1, 30e3, '1 envío');
    await panel('frenar');
    await hasta(() => estado() === 'frenado', 20e3, 'frenada por Leandro');
    await esperar(500);
    REF = 'https://accounts.google.com/';
    await recargar();
    await esperar(1500);
    const n0 = ENVIOS.length;
    chequeo(!!store.frenoCuenta || !!run().soloPanel, 'volvió de accounts.google.com con la corrida frenada: sin frenoCuenta ni soloPanel (' + JSON.stringify([store.frenoCuenta, run().soloPanel]) + ')');
    const r = await puente('empezar');
    chequeo(r && !r.ok, 'el PUENTE pudo Empezar tras volver de una página de Google: ' + JSON.stringify(r).slice(0, 100));
    await esperar(8000);
    chequeo(ENVIOS.length === n0, (ENVIOS.length - n0) + ' envío(s) por orden del puente tras volver de Google');
    return 'puente empezar ok=' + !!(r && r.ok) + ' · envíos ' + n0 + '→' + ENVIOS.length;
  },

  async 'lentecuenta-aviso-previo-empezar'() {   // el aviso (con role) YA está a la vista cuando el puente da Empezar
    await cargar({ ugc: 3, aLaVez: 3 });
    const a = aviso('alert', TXT_LIM);
    // (28-10 F0) regla del 27-10 v2p (ítem 2): con un desafío / «actividad inusual» a la vista el PUENTE no empieza (ok:false: sólo Leandro, desde el panel);
    // antes esta prueba pedía r.ok + freno (la corrida arrancaba y el vigía frenaba). El freno sigue cubierto con el Empezar del PANEL (Leandro).
    const r = await puente('empezar');
    await esperar(2500);
    quietoTras(a, 'Empezar del puente con el aviso a la vista');
    chequeo(!!(r && !r.ok) && /desafío o aviso de cuenta a la vista/.test(r.error || '') && /Sólo Leandro/.test(r.error || ''), 'el Empezar del puente no se rechazó por el aviso a la vista: ' + JSON.stringify(r));
    chequeo(estado() !== 'frenado' && !store.frenoCuenta, 'el rechazo del puente dejó la corrida frenada: estado ' + estado() + ' · frenoCuenta ' + JSON.stringify(store.frenoCuenta));
    const p = await panel('empezar');   // Leandro da Empezar con el aviso a la vista: la corrida arranca y el vigía la frena sin mandar nada
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 20e3, 'freno tras el Empezar del panel');
    await esperar(2500);
    quietoTras(a, 'Empezar del panel con el aviso a la vista');
    chequeo(!!(p && p.ok), 'el Empezar del panel no llegó a la pestaña: ' + JSON.stringify(p));
    return 'puente ok=' + !!(r && r.ok) + ' · envíos ' + ENVIOS.length + ' · clics ' + CLICS.length;
  },

  async 'lentecuenta-seguir-carrera'() {   // pausa de Leandro; el aviso entra y, en el mismo instante, el puente da Seguir (el vigía tarda 120-400 ms)
    await cargar({ ugc: 4, aLaVez: 3 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 1, 30e3, '1 envío');
    await panel('pausa');
    await hasta(() => estado() === 'pausa', 10e3, 'pausa');
    await esperar(300);
    const a = aviso('alert', TXT_LIM);
    const r = await puente('seguir');
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 20e3, 'freno');
    await esperar(3000);
    quietoTras(a, 'Seguir del puente pegado al aviso');
    return 'seguir del puente ok=' + !!(r && r.ok) + ' · envíos ' + ENVIOS.length;
  },

  async 'lentecuenta-ajustes-acelera'() {   // el puente sube «a la vez» a 3 y borra las pausas EN PLENA corrida (c6: a la vez 1 los primeros ítems)
    await cargar({ ugc: 6, aLaVez: 1 });
    FLOW.alEnviar = () => ({ dura: 25000 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 1, 30e3, '1 envío');
    await esperar(2500);
    chequeo(ENVIOS.length === 1, 'a la vez 1: envíos ' + ENVIOS.length);
    const r = await puente('ajustes', { a_la_vez: 3, pausa_envio: [0, 0], pausa_accion: [0, 0] });
    await esperar(6000);
    chequeo(ENVIOS.length === 1, 'el PUENTE subió «a la vez» a 3 con la corrida en marcha: ' + ENVIOS.length + ' envíos con el 1.º todavía generando (ajustes ok=' + !!(r && r.ok) + ')');
    return 'envíos ' + ENVIOS.length;
  },

  async 'lentecuenta-pausa-de-leandro'() {   // Leandro toca Pausa en el panel: ¿el puente (Claude) la levanta?
    await cargar({ ugc: 4, aLaVez: 1 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 1, 30e3, '1 envío');
    await panel('pausa');
    await hasta(() => estado() === 'pausa', 10e3, 'pausa');
    const r = await puente('seguir');
    await esperar(3000);
    chequeo(estado() === 'pausa', 'el PUENTE levantó la pausa de Leandro: estado ' + estado() + ' (seguir ok=' + !!(r && r.ok) + ')');
    return 'estado ' + estado();
  },

  async 'lentecuenta-json-tras-freno'() {   // «sin descargas» a la letra: el manifiesto JSON de la corrida baja DESPUÉS del freno de cuenta
    await cargar({ ugc: 3, aLaVez: 3 });
    let a = null;
    FLOW.alEnviar = (g) => (g === 2 ? { alClic: () => { a = aviso('alert', TXT_LIM); } } : {});
    await panel('empezar');
    await hasta(() => a, 30e3, 'aviso puesto');
    const dj0 = descargas.filter(esJson).length;
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, 'freno');
    await esperar(3000);
    const n = descargas.filter(esJson).length - dj0;
    chequeo(n === 0, n + ' descarga(s) de manifiesto JSON (data:) DESPUÉS del aviso de cuenta: ' + descargas.filter(esJson).slice(dj0).map((x) => x.filename).join(','));
    return 'JSON tras el freno ' + n;
  },

  // ---- barrido de fases (el aviso entra EN ese instante)
  async 'lentecuenta-fase-ajustes'() { return fase('fase-ajustes', (poner) => alClic('[aria-label="' + L.ajustes + '"]', poner)   /* (revisión) el nombre del idioma: «Botón de configuración» en 0311 */); },
  async 'lentecuenta-fase-radio'() { return fase('fase-radio', (poner) => alClic('[role=radio]', poner)); },
  async 'lentecuenta-fase-modelo'() { return fase('fase-modelo', (poner) => alClic('[aria-label="Seleccionar familia de modelos"]', poner)); },
  async 'lentecuenta-fase-chip'() { return fase('fase-chip', (poner) => d.addEventListener('click', (e) => { if (e.target && e.target.id === 'an') poner(); }, true)); },
  async 'lentecuenta-fase-escribir'() { return fase('fase-escribir', (poner) => { FLOW.alEscribir = (v, n) => { if (n === 2) poner(); }; }); },
  async 'lentecuenta-fase-enviar'() { return fase('fase-enviar', (poner) => { FLOW.alEnviar = (g) => (g === 1 ? { alClic: poner } : {}); }); },
  async 'lentecuenta-fase-envio2-en-vuelo'() { return fase('fase-envio2', (poner) => { FLOW.alEnviar = (g) => (g === 2 ? { alClic: poner } : {}); }); },
  async 'lentecuenta-fase-menu-descarga'() { return fase('fase-menu-descarga', (poner) => { FLOW.alMenu = (t, k) => { if (k >= 4) poner(); }; }); },
};

// el aviso aparece MIENTRAS el service worker todavía no despachó el clic de «Iniciar generación» (cold start / debugger re-adjuntando)
async function clicEnVuelo(ms) {
  await cargar({ ugc: 3, aLaVez: 1 });
  let a = null;
  const ctx = SW.actual.ctx;
  const sc0 = ctx.chrome.debugger.sendCommand;
  let ult = null;
  ctx.chrome.debugger.sendCommand = async (t, m, p) => {
    // (final, 26-10) la demora se pone ANTES de apretar (en el movimiento del propio clic: mismas coordenadas que el último «mover»): un mousePressed que ya entró al
    // depurador no se puede retirar; lo que el SW sí puede es mirar la página de nuevo justo antes de apretar (arranque en frío, depurador que se re-adjunta)
    const igual = p && p.type === 'mouseMoved' && ult && ult.x === p.x && ult.y === p.y;
    if (p && p.type === 'mouseMoved') ult = { x: p.x, y: p.y };
    if (igual && !a) {
      const el = d.elementFromPoint(p.x, p.y);
      if (el && el.closest && el.closest('[aria-label="Iniciar generación"]')) {
        setTimeout(() => { a = aviso('alert', TXT_LIM); }, 20);
        await esperar(ms);   // el SW tarda en despachar el clic ya pedido
      }
    }
    return sc0(t, m, p);
  };
  await panel('empezar');
  await hasta(() => a, 30e3, 'aviso puesto');
  if (!a) return '';
  await hasta(() => store.frenoCuenta, 10e3, 'freno');
  await esperar(2500);
  chequeo(ENVIOS.length === a.nEnvio, 'el SW despachó el clic de enviar DESPUÉS del aviso (' + ms + ' ms de demora): envíos ' + a.nEnvio + '→' + ENVIOS.length);
  return 'demora del SW ' + ms + ' ms · envíos ' + a.nEnvio + '→' + ENVIOS.length;
}

// «al azar»: lecturas de storage (la corrida entera ≈ N lecturas; ver lentecuenta-azar-conteo)
E['lentecuenta-azar-conteo'] = azarEsc('ugc', 0);
for (const K of (process.env.MAQ_AZAR_UGC || '').split(',').filter(Boolean)) E['lentecuenta-azar-ugc-' + K] = azarEsc('ugc', +K);
for (const K of (process.env.MAQ_AZAR_BROLL || '').split(',').filter(Boolean)) E['lentecuenta-azar-broll-' + K] = azarEsc('broll', +K);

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
  if (FALLAS.length || process.env.MAQ_VERBOSE) {
    console.log('LOG\n  ' + (store.log || []).slice(-30).join('\n  '));
    console.log('NOTAS ' + NOTAS.join(' | ').slice(0, 1800));
  }
  console.log(`VEREDICTO ${MODO} ${FALLAS.length ? 'FALLA' : 'OK'} · ${resumen || ''}` + (FALLAS.length ? '\n  - ' + [...new Set(FALLAS)].slice(0, 10).join('\n  - ') : ''));
  process.exit(0);
})();
