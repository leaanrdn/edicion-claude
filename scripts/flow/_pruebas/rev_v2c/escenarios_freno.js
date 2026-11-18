
// ---------------- escenarios del grupo «freno» (26-10, arreglo de la revisión Cola Flow v2c): quién levanta cada freno
//   H3 freno-url · freno-referrer · H4 freno-desconocido · H15 freno-alarma-puente · H17 freno-costo
// (Los del revisor puente-tras-recarga y desconocido-cuenta viven en escenarios_v2c.js.) Fallan en la base, pasan con el arreglo.
const E = {
  // (27-10 v2m, regla Leandro 27-10 ~13:40) ANTES: cambio de página = frenada SÓLO PANEL y el puente rechazado ×4. AHORA: frena
  // igual (nada sale en la otra ruta) pero SIN sólo-panel; en la otra ruta el puente no arranca nada; al volver, Claude sigue
  async 'freno-url'() {   // H3: cambia la ruta de la pestaña con la corrida viva → frenada (sin clics en la otra ruta); al volver el PUENTE sigue
    await cargar({ ugc: 4 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 2, 30e3, '2 envíos');
    await esperar(1200);   // el 3.º ya está preparándose (todavía sin clic)
    const url0 = W.location.pathname;
    W.history.pushState({}, '', url0 + '/edit');   // otra ruta del proyecto (la pestaña se fue a otra pantalla de Flow)
    await hasta(() => estado() === 'frenado', 15e3, 'frenada por el cambio de página');
    chequeo(/Cambió la página/.test(run().msg || ''), 'msg: ' + run().msg);
    chequeo(!run().soloPanel, 'soloPanel tras el cambio de URL (regla 27-10: el puente puede seguir): ' + JSON.stringify(run().soloPanel));
    const f = await SW.actual.ctx.foto();
    chequeo(!f.solo_panel, '/estado con solo_panel tras el cambio de URL');
    const n1 = ENVIOS.length;
    await esperar(2500);
    chequeo(ENVIOS.length === n1 && estado() === 'frenado', 'salió algo en la OTRA ruta: envíos ' + n1 + '→' + ENVIOS.length + ' · estado ' + estado());
    W.history.pushState({}, '', url0);   // vuelve al proyecto
    await esperar(800);
    const r = await puente('seguir');   // Claude (antes lo mira con `estado`)
    chequeo(r && r.ok, 'seguir del PUENTE al volver al proyecto: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado tras el Seguir del puente');
    chequeo(!run().soloPanel, 'soloPanel sigue puesto al terminar: ' + JSON.stringify(run().soloPanel));
    chequeo(ENVIOS.length === 4 && BAJADO.length === 12, 'envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length);
    verdadOk();
    return 'frenada con ' + n1 + ' envíos · nada en la otra ruta · el puente sigue · total ' + ENVIOS.length;
  },
  async 'freno-desconocido'() {   // H4: aviso DESCONOCIDO (modal sin palabras de ninguna lista, o con una palabra de error_debil) → pausa SÓLO PANEL; uno de la lista sigue siendo pausa suave
    await cargar({ ugc: 5 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 1, 30e3, '1 envío');
    const casos = [
      // (27-10 v2o, regla de Leandro 27-10 ~13:40: Claude sigue «también tras un error nuevo») antes `true` (H4: sólo panel);
      // ahora pausa suave que el puente sigue. Sigue exigiendo 0 envíos en la pausa (chequeo «mandó en la pausa»)
      ['modal sin palabras de ninguna lista', 'dialog', '', '<h2>Mantenimiento</h2><p>Flow se reinicia a las 3 AM.</p><button>Entendido</button>', false],
      ['status con «failed» (error_debil)', 'status', 'Sync failed for 2 projects.', '', false],
      // (de la lista «fallo» pero NO de las frases de tarjeta: tiles() toma por tarjeta de error cualquier texto del body con «algo salió mal»…)
      ['error de la LISTA («no disponible»)', 'status', 'Función no disponible por ahora.', '', false],
    ];
    for (const [nombre, rol, texto, html, solo] of casos) {
      await esperar(300);
      const nAv = AVISOS.length;
      const a = aviso(rol, texto, html ? { html, attrs: { 'aria-modal': 'true' } } : {});
      await hasta(() => estado() === 'pausa', 15e3, nombre + ': pausa');
      chequeo(!!run().soloPanel === solo, nombre + ': soloPanel ' + JSON.stringify(run().soloPanel) + ' (esperaba ' + (solo ? 'sí' : 'no') + ')');
      chequeo(AVISOS.slice(nAv).some((x) => x.id === 'colaflow-aviso' && /seguís vos/.test(x.title || '') === solo), nombre + ': el aviso de Chrome ' + (solo ? 'no dijo «seguís vos»' : 'dijo «seguís vos» sin necesidad'));
      const f = await SW.actual.ctx.foto();
      chequeo(!!f.solo_panel === solo, nombre + ': /estado solo_panel ' + JSON.stringify(f.solo_panel));
      const n0 = ENVIOS.length;
      await esperar(3000);
      chequeo(ENVIOS.length === n0, nombre + ': mandó en la pausa');
      a.el.remove();   // (el aviso se fue: aun así el puente no levanta una pausa por error desconocido)
      if (solo) {
        for (const acc of ['seguir', 'empezar']) {
          const rp = await puente(acc);
          chequeo(rp && !rp.ok && /Leandro/.test(rp.error || ''), nombre + ': el PUENTE pudo ' + acc + ': ' + JSON.stringify(rp));
        }
        await esperar(1500);
        chequeo(estado() === 'pausa' && ENVIOS.length === n0, nombre + ': tras el rechazo del puente ' + estado() + ' · envíos +' + (ENVIOS.length - n0));
      }
      const r = await (solo ? panel('seguir') : puente('seguir'));
      chequeo(r && r.ok, nombre + ': ' + (solo ? 'el panel' : 'el puente') + ' no pudo seguir: ' + JSON.stringify(r));
      await hasta(() => estado() !== 'pausa' && (ENVIOS.length > n0 || estado() === 'terminado'), 30e3, nombre + ': sigue');
      chequeo(!run().soloPanel, nombre + ': soloPanel sigue puesto tras Seguir');
    }
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo(ENVIOS.length === 5 && BAJADO.length === 15, 'envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length);
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · modal y «failed»: sólo panel · «no disponible» (lista): el puente sigue';
  },
  async 'freno-alarma-puente'() {   // H15: el freno de cuenta está en memoria aunque el storage no lo tenga (dispararCuenta no espera su S.set) → el puente no sigue
    await cargar({ ugc: 3 });
    let a = null;
    FLOW.alEnviar = (g) => (g === 1 ? { alClic: () => { a = aviso('alert', 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.'); } } : null);
    await panel('empezar');
    await hasta(() => a, 30e3, 'aviso puesto');
    if (!a) return '';
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, 'freno de cuenta');
    await esperar(1000);
    a.el.remove();   // el aviso se fue y el storage "perdió" el freno (modela el S.set que no llegó)
    delete store.frenoCuenta;
    const n0 = ENVIOS.length;
    const nB = BAJADO.length;
    for (const acc of ['seguir', 'empezar']) {
      const r = await puente(acc);
      chequeo(r && !r.ok && /Leandro/.test(r.error || ''), 'con el freno SÓLO en memoria el PUENTE pudo ' + acc + ': ' + JSON.stringify(r));
    }
    await esperar(4000);
    chequeo(ENVIOS.length === n0 && BAJADO.length === nB, 'tras el puente: envíos +' + (ENVIOS.length - n0) + ' · bajadas +' + (BAJADO.length - nB));
    chequeo(estado() === 'frenado', 'estado ' + estado());
    const r = await panel('seguir');
    chequeo(r && r.ok, 'seguir del panel: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 120e3, 'terminado tras Seguir del panel');
    chequeo(ENVIOS.length === 3 && BAJADO.length === 9, 'envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length);
    verdadOk();
    return 'puente rechazado ×2 con el freno sólo en memoria · panel sigue · envíos ' + ENVIOS.length;
  },
  async 'freno-costo'() {   // H17: el costo cambia DESPUÉS de verificar() (al acercar el mouse al botón) → freno de cuenta SIN clic de envío
    await cargar({ ugc: 2 });
    const b = $('[aria-label="Iniciar generación"]');
    let tocado = false;
    const subir = (por) => { tocado = true; $('#costo').textContent = L.costo(20); NOTAS.push(seg() + ' el costo pasó a 20 ' + L.unidad + por); };
    // (0.7.1 parte B) es-419: el costo vive DENTRO del panel de ajustes; con el panel cerrado no está en la página y el último
    // vistazo no lo puede ver (tampoco en A: A pasaba porque su hover de 0,9 s caía ANTES de leer el panel; la 0.7.1 va derecho
    // al panel, costoAdentro). El cambio va donde es-419 lo muestra: al abrir el panel con la petición ya escrita (la ÚLTIMA
    // lectura, la de enviar). Los ugc son VIDEOS: con un costo ≠ al elegido la 0.7.1 vuelve a elegir UNA vez (Reevaluar), así que
    // sube en CADA apertura hasta que «Leandro lo arregló» (abajo). La vara es la misma: con 20 a la vista no sale ningún clic y
    // frena la cuenta. En es, como siempre
    let sube = true;
    if (L.nueva) {
      $('[aria-label="' + L.ajustes + '"]').addEventListener('click', () => {
        if (sube && items().some((it) => conPrompt(it.prompt_video) || conPrompt(it.prompt_imagen))) setTimeout(() => subir(' (al abrir el panel con la petición escrita)'), 0);
      });
    } else {
      b.addEventListener('mousemove', (e) => {
        if (!e.__cdp || tocado) return;
        subir('');
      });
    }
    await panel('empezar');
    await hasta(() => tocado, 40e3, 'costo cambiado');
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, 'freno de cuenta por el costo');
    await esperar(1500);
    const fc = store.frenoCuenta || {};
    chequeo(new RegExp('20 ' + L.unidad).test(fc.motivo || ''), 'motivo: ' + fc.motivo);   // (0.7.0) la palabra de Flow: puntos / créditos
    chequeo(ENVIOS.length === 0 && !CLICS.some((c) => c.que === 'Iniciar generación'), 'el clic de envío SALIÓ con el costo en 20: envíos ' + ENVIOS.length);
    chequeo(AVISOS.some((x) => x.id === 'colaflow-cuenta'), 'sin aviso de cuenta');
    const r = await puente('seguir');
    chequeo(r && !r.ok && /Leandro/.test(r.error || ''), 'el PUENTE pudo seguir con el costo en 20: ' + JSON.stringify(r));
    sube = false;   // (es-419) ya no sube al abrir el panel
    $('#costo').textContent = L.costo(0);   // Leandro lo arregló en Flow
    await seguirPanelHastaFin(null, 'costo', 120e3);
    chequeo(ENVIOS.length === 2 && BAJADO.length === 6, 'tras seguir: envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length);
    verdadOk();
    return 'costo 20 antes del clic → 0 envíos · tras seguir ' + ENVIOS.length;
  },
  async 'freno-referrer'() {   // H3 (opcional): corrida viva cortada Y la pestaña llega de accounts.google.com → FRENO DE CUENTA; sin esas dos cosas, no
    let REF = '';
    Object.defineProperty(d, 'referrer', { configurable: true, get: () => REF });
    FLOW.reut = true;
    REF = 'https://accounts.google.com/';
    await recargar();   // 1) SIN corrida viva: un login normal NO frena
    await esperar(1000);
    chequeo(!store.frenoCuenta && !run().soloPanel, 'frenó SIN corrida viva (un login normal): ' + JSON.stringify([store.frenoCuenta, run().soloPanel]));
    await cargar({ ugc: 4 });
    REF = '';
    await panel('empezar');
    await hasta(() => ENVIOS.length === 3, 30e3, '3 en vuelo');
    await esperar(800);
    REF = 'https://www.google.com/';   // 2) corrida viva cortada, pero llega de una búsqueda de Google: pausa sólo-panel, sin freno de cuenta
    await recargar();
    await hasta(() => estado() === 'pausa' && /recarg/i.test(run().msg || ''), 8e3, 'en pausa tras recargar (referrer de Google, no de cuentas)');
    // (27-10 v2o, regla 27-10 ~13:40: tras una recarga el puente sigue) antes: soloPanel (H3). Ahora pausa normal, sin freno de cuenta
    chequeo(!run().soloPanel && !store.frenoCuenta, 'referrer de búsqueda: soloPanel ' + JSON.stringify(run().soloPanel) + ' · frenoCuenta ' + JSON.stringify(store.frenoCuenta));
    REF = 'https://accounts.google.com/';   // 2b) F5 (navegación 'reload'): el referrer es el de la 1.ª carga, no una visita nueva a Google → sin freno de cuenta
    W.performance.getEntriesByType = (t) => (t === 'navigation' ? [{ type: 'reload' }] : []);
    await recargar();
    await hasta(() => estado() === 'pausa' && /recarg/i.test(run().msg || ''), 8e3, 'en pausa tras un F5 con referrer de cuentas');
    chequeo(!run().soloPanel && !store.frenoCuenta, 'F5 con referrer viejo de Google (v2o: pausa normal): soloPanel ' + JSON.stringify(run().soloPanel) + ' · frenoCuenta ' + JSON.stringify(store.frenoCuenta));
    delete W.performance.getEntriesByType;
    // 3) corrida viva cortada Y llega de accounts.google.com (navegación nueva) → freno de cuenta
    await recargar();
    await hasta(() => store.frenoCuenta, 8e3, 'freno de cuenta por el referrer');
    const fc = store.frenoCuenta || {};
    chequeo(/Google/.test(fc.motivo || '') && /accounts\.google\.com/.test(fc.texto || ''), 'frenoCuenta: ' + JSON.stringify(fc));
    await esperar(500);
    chequeo(BADGE.includes('STOP'), 'el ícono no dijo STOP (' + BADGE.join(',') + ')');
    const f = await SW.actual.ctx.foto();
    chequeo(f.freno_cuenta && /accounts\.google\.com/.test(f.freno_cuenta.texto || ''), '/estado sin freno_cuenta');
    const n0 = ENVIOS.length;
    const r = await puente('seguir');
    chequeo(r && !r.ok && /Leandro/.test(r.error || ''), 'el PUENTE pudo seguir tras volver de Google: ' + JSON.stringify(r));
    await esperar(3000);
    chequeo(ENVIOS.length === n0, 'envíos +' + (ENVIOS.length - n0) + ' tras volver de Google');
    REF = '';
    const r2 = await panel('seguir');   // 4) Leandro mira Flow y sigue desde el panel
    chequeo(r2 && r2.ok, 'seguir del panel: ' + JSON.stringify(r2));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(!store.frenoCuenta && !run().soloPanel, 'quedó el freno tras Seguir: ' + JSON.stringify([store.frenoCuenta, run().soloPanel]));
    chequeo(ENVIOS.length === 4 && BAJADO.length === 12, 'envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length);
    verdadOk();
    REF = 'https://accounts.google.com/';   // 5) con la corrida ya terminada, otra recarga desde Google no frena nada
    await recargar();
    await esperar(1000);
    chequeo(!store.frenoCuenta && !run().soloPanel && estado() === 'terminado', 'frenó con la corrida terminada: ' + estado() + ' ' + JSON.stringify([store.frenoCuenta, run().soloPanel]));
    return 'sin corrida: no frena · búsqueda: sólo panel · accounts.google.com: freno de cuenta · envíos ' + ENVIOS.length;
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
