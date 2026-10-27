// ---------------- escenarios ADVERSARIOS del grupo «freno» (26-10, verificador de la revisión Cola Flow v2c): H3, H4, H15, H17
// Cada escenario busca un camino que el arreglo NO cubre o una regresión contra la base. FALLA = problema reproducible.
//   frenoadv-ventana-recarga · frenoadv-ruta-otra · frenoadv-upgrade-error · frenoadv-carrera-iniciar · frenoadv-costo-broll
const rechazadosEnVentana = () => (run().ventana || []).filter((x) => x.rechazo).length;
const E = {
  // H3 (regresión): tras una recarga, el «Seguir» del panel borra la ventana de rechazos que estaba en el storage
  // (orden() filtra la variable de memoria, vacía en la instancia nueva, y la guarda con setRun({ventana})).
  // Base: 2 rechazos + recarga + Seguir + 1 rechazo más = 3 de 5 → pausa sólo panel con 3 envíos. G: la cuenta arranca de cero.
  async 'frenoadv-ventana-recarga'() {
    await cargar({ ugc: 6, aLaVez: 1 });
    FLOW.alEnviar = (g) => (g <= 3 ? { rechazo: true, dura: 1500 } : null);
    await panel('empezar');
    await hasta(() => ENVIOS.length === 2, 40e3, '2 envíos');
    await panel('pausa');   // nada nuevo; lo que vuela termina
    await hasta(() => rechazadosEnVentana() === 2, 20e3, '2 rechazos en la ventana');
    chequeo(ENVIOS.length === 2, 'mandó un 3.º antes de la recarga: ' + ENVIOS.length);
    await recargar();
    await hasta(() => estado() === 'pausa' && /recarg/i.test(run().msg || ''), 8e3, 'en pausa tras recargar');
    chequeo(rechazadosEnVentana() === 2, 'la recarga perdió la ventana ya antes del Seguir: ' + JSON.stringify(run().ventana));
    const r = await panel('seguir');
    chequeo(r && r.ok, 'seguir del panel: ' + JSON.stringify(r));
    await hasta(() => ENVIOS.length >= 3, 30e3, '3.º envío');
    await esperar(2500);
    await hasta(() => estado() === 'pausa' && run().soloPanel, 30e3, 'pausa por 3 rechazos de 5 (2 antes de la recarga + 1)');
    chequeo(ENVIOS.length === 3, 'la cuenta de rechazos se perdió con la recarga: ' + ENVIOS.length + ' envíos al frenar (esperaba 3) · soloPanel ' + JSON.stringify(run().soloPanel));
    return 'envíos ' + ENVIOS.length + ' · ventana ' + JSON.stringify(run().ventana);
  },

  // H3 (hueco): la recarga cae en OTRA ruta de Flow (la home), la corrida «viva» queda sin tocar (no coincide el proyecto) y
  // al volver al proyecto por navegación interna (sin recarga) el puente Empieza/Sigue solo.
  async 'frenoadv-ruta-otra'() {
    await cargar({ ugc: 5 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 2, 40e3, '2 envíos');
    const url0 = W.location.pathname;
    INST.actual.muerta = true;   // la pestaña se va (el content viejo calla) y vuelve en otra ruta de Flow
    W.history.pushState({}, '', '/fx/tools/flow');
    await recargar();
    await esperar(1500);
    NOTAS.push(seg() + ' run tras la recarga en otra ruta: ' + estado() + ' · soloPanel ' + JSON.stringify(run().soloPanel));
    W.history.pushState({}, '', url0);   // Leandro (o un redirect) entra al proyecto SIN recargar
    await esperar(300);
    const n0 = ENVIOS.length;
    for (const acc of ['seguir', 'empezar']) {
      const r = await puente(acc);
      chequeo(r && !r.ok && /Leandro/.test(r.error || ''), 'tras la recarga en otra ruta y volver al proyecto, el PUENTE pudo ' + acc + ': ' + JSON.stringify(r));
    }
    await esperar(12000);
    NOTAS.push(seg() + ' tras el puente: estado ' + estado() + ' · log ' + (store.log || []).slice(-6).join(' // '));
    chequeo(ENVIOS.length === n0, 'el puente reanudó la corrida solo: envíos ' + n0 + '→' + ENVIOS.length + ' · estado ' + estado());
    return 'envíos ' + ENVIOS.length;
  },

  // H4: un error de la LISTA (puente sigue) y después uno DESCONOCIDO con otro texto → la pausa pasa a sólo panel; y al revés queda sólo panel
  async 'frenoadv-upgrade-error'() {
    await cargar({ ugc: 6 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 1, 30e3, '1 envío');
    const a1 = aviso('status', 'Función no disponible por ahora.');
    await hasta(() => estado() === 'pausa', 15e3, 'pausa por error de la lista');
    chequeo(!run().soloPanel, 'error de la lista: soloPanel ' + JSON.stringify(run().soloPanel));
    await esperar(2500);   // (juntos en el mismo vistazo del vigía: otro escenario)
    const a2 = aviso('dialog', '', { html: '<h2>Mantenimiento</h2><p>Flow se reinicia a las 3 de la mañana.</p><button>Entendido</button>', attrs: { 'aria-modal': 'true' } });
    await hasta(() => run().soloPanel, 15e3, 'el desconocido sube la pausa a sólo panel');
    a1.el.remove();
    a2.el.remove();
    const n0 = ENVIOS.length;
    const rp = await puente('seguir');
    chequeo(rp && !rp.ok && /Leandro/.test(rp.error || ''), 'el puente levantó una pausa con un error desconocido encima: ' + JSON.stringify(rp));
    await esperar(1500);
    chequeo(ENVIOS.length === n0 && estado() === 'pausa', 'tras el puente: ' + estado() + ' · +' + (ENVIOS.length - n0));
    // al revés: desconocido primero, después uno de la lista → sigue sólo panel
    const r = await panel('seguir');
    chequeo(r && r.ok, 'seguir del panel: ' + JSON.stringify(r));
    await hasta(() => ENVIOS.length > n0, 30e3, 'sigue');
    await esperar(300);
    const b1 = aviso('dialog', '', { html: '<h2>Aviso</h2><p>Flow cambia mañana.</p><button>Entendido</button>', attrs: { 'aria-modal': 'true' } });
    await hasta(() => estado() === 'pausa' && run().soloPanel, 15e3, 'pausa sólo panel por el modal');
    const b2 = aviso('status', 'Uy, hubo un problema al procesar tu solicitud.');
    await esperar(3000);
    chequeo(!!run().soloPanel, 'el error de la lista bajó la pausa de sólo panel: ' + JSON.stringify(run().soloPanel));
    b1.el.remove();
    b2.el.remove();
    const n1 = ENVIOS.length;
    const rq = await puente('seguir');
    chequeo(rq && !rq.ok, 'el puente levantó la pausa sólo-panel por un error de la lista encima: ' + JSON.stringify(rq));
    await esperar(1000);
    chequeo(ENVIOS.length === n1, 'mandó con la pausa sólo-panel: +' + (ENVIOS.length - n1));
    const r2 = await panel('seguir');
    chequeo(r2 && r2.ok, 'seguir del panel (2): ' + JSON.stringify(r2));
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    verdadOk();
    return 'envíos ' + ENVIOS.length;
  },

  // H4: un error de la LISTA y uno DESCONOCIDO aparecen en el MISMO vistazo del vigía (mirarAhora guarda sólo el 1.º y da el otro por visto)
  async 'frenoadv-error-juntos'() {
    await cargar({ ugc: 4 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 1, 30e3, '1 envío');
    await esperar(300);
    const a1 = aviso('status', 'Función no disponible por ahora.');
    const a2 = aviso('dialog', '', { html: '<h2>Mantenimiento</h2><p>Flow se reinicia a las 3 de la mañana.</p><button>Entendido</button>', attrs: { 'aria-modal': 'true' } });
    await hasta(() => estado() === 'pausa', 15e3, 'pausa');
    await esperar(1500);
    chequeo(!!run().soloPanel, 'con un modal DESCONOCIDO a la vista (junto a un error de la lista) la pausa quedó levantable por el puente: soloPanel ' + JSON.stringify(run().soloPanel));
    a1.el.remove();
    a2.el.remove();
    const rp = await puente('seguir');
    chequeo(rp && !rp.ok && /Leandro/.test(rp.error || ''), 'el puente levantó la pausa: ' + JSON.stringify(rp));
    return 'soloPanel ' + JSON.stringify(run().soloPanel);
  },

  // H3 (carrera): entre que el content script de la pestaña nueva ya contesta órdenes (SEL cargado) y iniciar() marca la pausa sólo-panel,
  // un «Seguir» del puente pasa (run.soloPanel todavía no existe) y arranca la corrida; después iniciar() la pisa con «pausa»
  async 'frenoadv-carrera-iniciar'() {
    await cargar({ ugc: 4 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 2, 40e3, '2 envíos');
    await esperar(300);
    const orig = storageDe;
    let lento = true;
    storageDe = (C) => {   // sólo la instancia nueva: la 1.ª lectura de 'run' (la de iniciar) tarda 2 s
      const o = orig(C);
      if (!lento || !/^ct/.test(C.nombre)) return o;
      const get = o.local.get;
      o.local.get = (k) => {
        if (k === 'run' && lento) { lento = false; return new Promise((res) => W.setTimeout(() => res(get(k)), 2000)); }
        return get(k);
      };
      return o;
    };
    const rec = recargar();
    await esperar(700);   // SEL ya está, iniciar() espera su lectura de 'run'
    const n0 = ENVIOS.length;
    const r = await puente('seguir');
    await rec;
    storageDe = orig;
    await esperar(12000);
    NOTAS.push(seg() + ' puente seguir en la ventana de iniciar: ' + JSON.stringify(r) + ' · estado ' + estado());
    chequeo(r && !r.ok, 'el PUENTE arrancó la corrida en la ventana de iniciar() tras la recarga: ' + JSON.stringify(r));
    chequeo(ENVIOS.length === n0, 'envíos +' + (ENVIOS.length - n0) + ' sin que Leandro tocara el panel · estado ' + estado() + ' · soloPanel ' + JSON.stringify(run().soloPanel));
    return 'envíos ' + ENVIOS.length;
  },

  // H17 con b-roll: el costo cambia después de verificar() también en la fase de VIDEO (las imágenes ya salieron)
  async 'frenoadv-costo-broll'() {
    await cargar({ broll: 1 });
    const b = $('[aria-label="Iniciar generación"]');
    let tocado = false;
    b.addEventListener('mousemove', (e) => {
      if (!e.__cdp || tocado || !marcado('Vídeo')) return;
      tocado = true;
      $('#costo').textContent = 'La generación consumirá 20 puntos';
      NOTAS.push(seg() + ' el costo pasó a 20 puntos (fase video)');
    });
    await panel('empezar');
    await hasta(() => tocado, 90e3, 'costo cambiado en la fase de video');
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, 'freno de cuenta por el costo');
    await esperar(1500);
    chequeo(/20 puntos/.test((store.frenoCuenta || {}).motivo || ''), 'motivo: ' + (store.frenoCuenta || {}).motivo);
    chequeo(ENVIOS.length === 1 && !ENVIOS.some((e) => e.video), 'salió un video con el costo en 20: ' + JSON.stringify(ENVIOS.map((e) => e.video)));
    const r = await puente('seguir');
    chequeo(r && !r.ok && /Leandro/.test(r.error || ''), 'el PUENTE pudo seguir: ' + JSON.stringify(r));
    return 'envíos ' + ENVIOS.length;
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
