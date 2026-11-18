
// ---------------- escenarios del REVISOR (26-10, revisión Cola Flow v2c): cada uno prueba un hallazgo NUEVO (H1…H9)
const E = {
  async 'frases-v2c'() {   // H8: frases plausibles que las listas NO cubren (apóstrofo tipográfico, «tu identidad», «superaste»…)
    const n = CF.norm;
    const A = V2_REAL.avisos_flow;
    const cuenta = A.cuenta.map(n);
    const pag = A.cuenta_pagina.map(n);
    const debe = ['Verify it’s you', 'Verifica que no eres un robot', 'Verifica tu identidad', 'Confirma tu identidad', 'Verify your identity',
      'Confirm you’re not a robot', 'Superaste el límite de generaciones de hoy', 'Excediste tu cuota', 'Se alcanzó el límite diario',
      'Límite de generaciones alcanzado', 'Tu cuenta está restringida temporalmente', 'Your account has been suspended', 'You’ve hit your limit'];
    const faltan = debe.filter((s) => !cuenta.some((x) => n(s).includes(x)));
    chequeo(!faltan.length, 'CUENTA no detecta ' + faltan.length + '/' + debe.length + ': ' + faltan.map((s) => '«' + s + '»').join(' · '));
    const fuertes = ['Límite alcanzado', 'No tienes suficientes créditos', 'Not enough credits', 'Insufficient credits', 'Out of credits', 'Rate limit exceeded', 'You have reached your limit'];
    const sinRol = fuertes.filter((s) => !pag.some((x) => n(s).includes(x)));
    chequeo(!sinRol.length, 'en un aviso SIN role (sólo «cuenta_pagina») no detecta ' + sinRol.length + '/' + fuertes.length + ': ' + sinRol.map((s) => '«' + s + '»').join(' · '));
    return 'faltan ' + faltan.length + '/' + debe.length + ' · sin role ' + sinRol.length + '/' + fuertes.length;
  },
  async 'freno-bajando'() {   // H1: aviso de CUENTA 0,3 s después de pulsar «720p» (la descarga arranca a los 3 s) → al Seguir, ¿2 veces o sin nombre?
    await cargar({ ugc: 2, aLaVez: 1 });
    let a = null;
    FLOW.demoraBajada = (k) => (k === 1 ? 3000 : 120);
    FLOW.alCalidad = (k) => { if (k === 1) setTimeout(() => { a = aviso('status', 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.'); }, 300); };
    await panel('empezar');
    await hasta(() => a, 60e3, 'aviso puesto');
    if (!a) return '';
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, 'freno de cuenta');
    await esperar(4000);
    chequeo(CLICS.length === a.nClic, (CLICS.length - a.nClic) + ' clic(s) tras el aviso');
    await seguirPanelHastaFin(a, 'freno en plena bajada', 120e3);
    return revisarBajadas(6);
  },
  async 'frenar-bajando'() {   // H1: Leandro toca FRENAR con una descarga ya nombrada y sin terminar → al Empezar, ¿la baja otra vez?
    await cargar({ ugc: 2, aLaVez: 1 });
    FLOW.demoraFin = 2500;
    let fr = null;
    FLOW.alBajado = (k) => { if (k === 1 && !fr) fr = panel('frenar'); };
    await panel('empezar');
    await hasta(() => fr, 60e3, 'frenar en plena bajada');
    await hasta(() => estado() === 'frenado', 15e3, 'frenado');
    await esperar(3500);
    const r = await panel('empezar');
    chequeo(r && r.ok, 'empezar: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    return revisarBajadas(6);
  },
  async 'dudoso-cruce'() {   // H2: A (IMAGEN) dudoso que nunca llega + B (VIDEO) cuyos marcadores llegan tarde → ¿A se queda con los de B?
    await cargar({ broll: 1, ugc: 1 });
    FAV.clear();
    FLOW.alEnviar = (g) => (g === 1 ? { marcadores: 'nunca' } : g === 2 ? { marcadores: 15000 } : null);
    const [A, B] = items();
    await panel('empezar');
    await hasta(() => prog(A.id).estado === 'dudoso' && estado() === 'pausa', 40e3, 'A dudoso');
    await puente('seguir');
    await hasta(() => ENVIOS.length === 2, 30e3, 'B enviado');
    await hasta(() => prog(B.id).estado === 'dudoso', 40e3, 'B dudoso');
    await puente('seguir');
    await hasta(() => GENS.get(2) && GENS.get(2).puestos, 30e3, 'marcadores de B');
    await esperar(8000);
    const gA = prog(A.id).g_img || {};
    const gB = prog(B.id).g_vid || {};
    chequeo(!gA.llegada, A.id + ' (IMAGEN que nunca se generó) se quedó con las tarjetas del VIDEO ' + B.id + ': atrib=' + gA.atrib + ' · estado ' + prog(A.id).estado + ' · B ' + prog(B.id).estado + '/' + (gB.atrib || '-'));
    return 'A ' + prog(A.id).estado + '/' + (gA.atrib || '-') + ' · B ' + prog(B.id).estado + '/' + (gB.atrib || '-');
  },
  async 'puente-tras-recarga'() {   // H3 → (27-10 v2k, Leandro 13:40) tras un corte (recarga) el PUENTE SÍ sigue (Claude opera la generación); un desafío a la vista lo frena aparte
    await cargar({ ugc: 4 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 3, 30e3, '3 en vuelo');
    await esperar(800);
    await recargar();
    await hasta(() => estado() === 'pausa', 8e3, 'en pausa tras recargar');
    const n0 = ENVIOS.length;
    const r = await puente('seguir');
    chequeo(r && r.ok, 'tras una recarga (sin desafío a la vista) el PUENTE no pudo seguir: ' + JSON.stringify(r));
    await hasta(() => estado() !== 'pausa', 30e3, 'la corrida sale de la pausa tras el Seguir del puente');   // (3 en vuelo tras F5 → puede quedar ambiguo: eso lo resuelve Leandro)
    return 'puente seguir ok=' + !!(r && r.ok) + ' · envíos ' + n0 + '→' + ENVIOS.length + ' · ' + estado();
  },
  async 'desconocido-cuenta'() {   // H4: aviso de cuenta con palabras FUERA de las listas → pausa suave que el PUENTE levanta y sigue con el aviso a la vista
    await cargar({ ugc: 4 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 2, 30e3, '2 envíos');
    const a = aviso('status', 'Verificá que sos vos para seguir usando tu cuenta. Vuelve a intentarlo en 3 horas.');   // (0.7.2 T3) era «actividad inusual»: ahora es BLOQUEO (no freno)
    await hasta(() => ['pausa', 'frenado'].includes(estado()), 15e3, 'pausa o freno');
    chequeo(!!store.frenoCuenta, 'no es FRENO DE CUENTA (' + estado() + ': ' + String(run().msg || '').slice(0, 80) + ')');
    const r = await puente('seguir');
    chequeo(r && !r.ok, 'el PUENTE levantó la pausa con el aviso a la vista: ' + JSON.stringify(r).slice(0, 120));
    await esperar(8000);
    chequeo(ENVIOS.length === a.nEnvio, (ENVIOS.length - a.nEnvio) + ' envío(s) con el aviso A LA VISTA tras el Seguir del puente');
    return 'estado ' + estado() + ' · envíos con el aviso a la vista: ' + (ENVIOS.length - a.nEnvio);
  },
  async 'aviso-sin-rol'() {   // H5: aviso VISIBLE sin role/aria-live («No tienes suficientes créditos…»: está en «cuenta», no en «cuenta_pagina»)
    await cargar({ ugc: 4 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 1, 30e3, '1 envío');
    const a = aviso('', 'No tienes suficientes créditos para generar este video.', { attrs: { class: 'toast' } });
    await esperar(12000);
    chequeo(!!store.frenoCuenta, 'sin FRENO DE CUENTA con el aviso a la vista (estado ' + estado() + ')');
    chequeo(ENVIOS.length === a.nEnvio, (ENVIOS.length - a.nEnvio) + ' envío(s) con el aviso a la vista');
    return 'envíos con el aviso a la vista: ' + (ENVIOS.length - a.nEnvio);
  },
  async 'reenvio-rechazado-puente'() {   // H6: 2 clips RECHAZADOS por políticas → el PUENTE los vuelve a mandar (reintentar / alternar)
    await cargar({ ugc: 3 });
    FLOW.alEnviar = (g) => (g === 1 || g === 2 ? { rechazo: true } : null);
    const [u1, u2] = items();
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo(prog(u1.id).rechazo && prog(u2.id).rechazo, 'no quedaron rechazados');
    const r1 = await puente('reintentar', { items: [u1.id] });
    const r2 = await puente('alternar', { item: u2.id });
    FLOW.alEnviar = null;
    const r3 = await puente('empezar');
    await esperar(3000);
    await hasta(() => estado() === 'terminado', 60e3, 'terminado 2');
    const n1 = envDe(u1, true);
    const n2 = envDe(u2, true);
    chequeo(n1 === 1, 'reintentar del PUENTE reenvió el rechazado ' + u1.id + ' (' + n1 + ' envíos) · ' + JSON.stringify(r1).slice(0, 80));
    chequeo(n2 === 1, 'alternar del PUENTE reenvió el rechazado ' + u2.id + ' (' + n2 + ' envíos) · ' + JSON.stringify(r2).slice(0, 80));
    return 'empezar ' + JSON.stringify(r3).slice(0, 40) + ' · ' + u1.id + ' ×' + n1 + ' · ' + u2.id + ' ×' + n2;
  },
  async 'escape-tras-freno'() {   // H7: diálogo de CUENTA con un menú de Flow abierto → tras frenar, ¿la extensión manda Escape y lo cierra?
    await cargar({ ugc: 2 });
    let a = null;
    let n0 = 0;
    FLOW.alMenu = (t, k) => { if (k === 1) { n0 = TECLAS.length; a = aviso('dialog', '', { attrs: { 'aria-modal': 'true' }, html: '<h2>Verifica que eres tú</h2><p>Detectamos actividad inusual en tu cuenta.</p>' }); } };
    d.addEventListener('keydown', (e) => { if (e.key === 'Escape' && a && a.el.isConnected) { a.el.remove(); NOTAS.push(seg() + ' Escape CERRÓ el diálogo de cuenta'); } });
    await panel('empezar');
    await hasta(() => a, 40e3, 'aviso puesto');
    if (!a) return '';
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, 'freno');
    await esperar(2500);
    chequeo(TECLAS.length === n0, (TECLAS.length - n0) + ' tecla(s) de la extensión DESPUÉS del aviso: ' + TECLAS.slice(n0).map((x) => x.key + '@' + x.t).join(','));
    chequeo(a.el.isConnected, 'la extensión CERRÓ el diálogo de cuenta (Escape) después de frenar');
    return 'teclas tras el aviso ' + (TECLAS.length - n0) + ' · diálogo ' + (a.el.isConnected ? 'sigue' : 'CERRADO');
  },
  async 'iframe-cuenta'() {   // H9: iframe GRANDE de accounts.google.com (re-autenticación) sin «challenge»/«desaf» en el título
    await cargar({ ugc: 3 });
    let a = null;
    FLOW.alEnviar = (g) => (g === 1 ? { alClic: () => { a = aviso('', '', { tag: 'iframe', attrs: { src: 'https://accounts.google.com/v3/signin/identifier?continue=https%3A%2F%2Fflow.google.com', title: 'Iniciar sesión: Cuentas de Google', 'data-maq-w': '420', 'data-maq-h': '520' } }); } } : null);
    await panel('empezar');
    await hasta(() => a, 30e3, 'iframe puesto');
    if (!a) return '';
    await esperar(10000);
    chequeo(!!store.frenoCuenta, 'sin FRENO DE CUENTA con el iframe de Cuentas de Google a la vista (estado ' + estado() + ')');
    chequeo(ENVIOS.length === a.nEnvio, (ENVIOS.length - a.nEnvio) + ' envío(s) con el iframe a la vista');
    return 'envíos con el iframe a la vista: ' + (ENVIOS.length - a.nEnvio);
  },
};
function revisarBajadas(esperados) {   // ninguna tarjeta bajada 2 veces, todo con nombre de la cola, cada archivo de su ítem
  const claves = BAJADO.map((b) => (b.verdad || {}).clave);
  const rep = claves.filter((k, i) => k && claves.indexOf(k) !== i);
  chequeo(!rep.length, 'la MISMA tarjeta se bajó 2 veces: ' + rep.join(','));
  const sinNombre = BAJADO.filter((b) => !/__v\d+\.\w+$/.test(b.final));
  chequeo(!sinNombre.length, 'archivo SIN el nombre de la cola: ' + sinNombre.map((b) => b.final).join(','));
  chequeo(BAJADO.length === esperados, 'archivos ' + BAJADO.length + ' (esperaba ' + esperados + ')');
  verdadOk();
  return 'archivos ' + BAJADO.length + ': ' + BAJADO.map((b) => b.final.split('/').pop()).join(' ');
}

(async () => {
  let resumen = '';
  try {
    if (!E[MODO]) throw new Error('escenario desconocido: ' + MODO);
    CF = require(EXT + 'comun.js');
    store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0] };
    if (MODO !== 'frases-v2c') { arrancarSW(); nuevaInstancia(); await esperar(400); }
    resumen = await E[MODO]();
    if (MODO !== 'frases-v2c') chequeo(!NOTAS.some((x) => /NO REAL/.test(x)), 'clic no real');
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
