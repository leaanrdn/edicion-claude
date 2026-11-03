// ---------------- escenarios de la lente «pausa» (26-10, revisor final): Pausa / Seguir / Frenar / recarga / SW / reinicio de Chrome.
// Pregunta: ¿algún camino reenvía lo ya enviado, pierde estado, queda trabado, o donde panel · SW · content · puente no
// coinciden sobre QUIÉN puede seguir (sólo-panel, freno de cuenta, dudoso)? Escenario en FALLA = hallazgo abierto.
const URL_OTRO = '/project/' + '0'.repeat(8) + '-0000-0000-0000-' + '0'.repeat(12);   // otro proyecto de Flow (36 car. hex/guiones)
const CUENTA_TXT = 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.';
const MINI = { tanda: 'H29', piezas: { c6: {} }, items: [{ id: 'c6-IMG-X', pieza: 'c6', carpeta: 'c6', tipo: 'imagen', prompt_imagen: 'Mujer argentina de 45 años en su cocina, frasco sobre la mesada.' }] };
const E = {
  async 'lentepausa-restart-menos90'() {   // Chrome se reinicia (o se reabre la pestaña) en < 90 s: la pestaña vuelve con OTRO id y el latido es reciente → H3 no se aplica
    await cargar({ ugc: 4 });
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 30e3, '1 envío');
    INST.actual.muerta = true;   // el content viejo ya no escribe (la pestaña se fue)
    store.run = { ...store.run, tabId: 99, vivo: Date.now() };   // el id de pestaña de la corrida ya no existe; el último latido es de hace instantes
    await recargar();
    const n0 = ENVIOS.length;
    // (27-10 v2p) antes (H3): el puente rechazado siempre tras el corte. Regla 27-10 13:40: una corrida cortada la sigue el puente.
    // Con el latido FRESCO (la corrida parece viva en otra pestaña) el rechazo «Ya corre en otra pestaña» es correcto: evita dos corridas
    for (const acc of ['seguir', 'empezar']) {   // dentro de los 90 s (el SW todavía ve el latido)
      const r = await puente(acc);
      chequeo(r && !r.ok, 'el PUENTE pudo ' + acc + ' con la corrida «viva» en otra pestaña (latido < 90 s): ' + JSON.stringify(r));
    }
    await esperar(1500);
    chequeo(ENVIOS.length === n0, 'mandó con el latido fresco: +' + (ENVIOS.length - n0) + ' envío(s)');
    store.run = { ...store.run, vivo: Date.now() - 120e3 };   // pasa el tiempo: el latido ya es viejo (panel: «Se cortó»)
    for (const acc of ['seguir', 'empezar']) {
      const r = await puente(acc);
      chequeo(r && r.ok, 'el PUENTE no pudo ' + acc + ' la corrida cortada (latido viejo; regla 13:40: sigue): ' + JSON.stringify(r));
    }
    await hasta(() => ENVIOS.length > n0, 40e3, 'el puente retoma');
    await esperar(1500);
    verdadOk();   // seguir + empezar no duplican nada
    return 'envíos ' + ENVIOS.length + ' · soloPanel ' + JSON.stringify(run().soloPanel);
  },
  async 'lentepausa-seguir-fallido'() {   // freno de cuenta + Leandro toca Seguir en la pestaña EQUIVOCADA (otro proyecto): el Seguir falla pero ¿el freno ya se borró?
    await cargar({ ugc: 4 });
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 30e3, '1 envío');
    const a = aviso('status', CUENTA_TXT);
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, 'freno de cuenta');
    await esperar(1500);
    const url0 = W.location.pathname;
    a.el.remove();   // (en la otra pestaña no está el aviso)
    W.history.pushState({}, '', URL_OTRO);   // el panel manda el Seguir a una pestaña de Flow de OTRO proyecto
    const r = await panel('seguir');
    chequeo(r && !r.ok, 'el Seguir en el proyecto equivocado debía fallar: ' + JSON.stringify(r));
    chequeo(!!store.frenoCuenta, 'el Seguir que FALLÓ borró el freno de cuenta (frenoCuenta ' + JSON.stringify(store.frenoCuenta) + ')');
    chequeo(!!run().soloPanel || !!store.frenoCuenta, 'el Seguir que FALLÓ dejó la corrida sin sólo-panel ni freno');
    W.history.pushState({}, '', url0);   // Leandro vuelve a la pestaña del proyecto
    const n0 = ENVIOS.length;
    const rp = await puente('seguir');
    chequeo(rp && !rp.ok && /Leandro/.test(rp.error || ''), 'el PUENTE siguió tras el freno de cuenta porque un Seguir fallido lo había borrado: ' + JSON.stringify(rp));
    await esperar(3000);
    chequeo(ENVIOS.length === n0, 'envíos +' + (ENVIOS.length - n0) + ' sin que Leandro siguiera');
    return 'freno ' + (store.frenoCuenta ? 'intacto' : 'BORRADO') + ' · envíos +' + (ENVIOS.length - n0);
  },
  async 'lentepausa-pausa-panel-puente'() {   // Leandro toca PAUSA en el panel: ¿el puente (Claude) puede levantarla?
    await cargar({ ugc: 4 });
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 30e3, '1 envío');
    await panel('pausa');
    await hasta(() => estado() === 'pausa', 15e3, 'pausa');
    await esperar(1500);
    const n0 = ENVIOS.length;
    const r = await puente('seguir');
    chequeo(r && !r.ok && /Leandro/.test(r.error || ''), 'el PUENTE levantó la pausa que Leandro pidió desde el panel: ' + JSON.stringify(r));
    await esperar(4000);
    chequeo(estado() === 'pausa' && ENVIOS.length === n0, 'estado ' + estado() + ' · envíos +' + (ENVIOS.length - n0));
    return 'pausa pedida en el panel · el puente ' + (r && r.ok ? 'LA LEVANTÓ' : 'no pudo');
  },
  async 'lentepausa-cancelo-depuracion'() {   // Leandro toca «Cancelar» en el cartel de depuración de Chrome: la corrida frena, ¿el puente la vuelve a arrancar (y re-adjunta el depurador)?
    await cargar({ ugc: 4 });
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 30e3, '1 envío');
    SW.actual.detach.forEach((f) => f({ tabId: 7 }, 'canceled_by_user'));
    await hasta(() => estado() === 'frenado', 15e3, 'frenada por la depuración cancelada');
    chequeo(/depuraci/i.test(run().msg || ''), 'msg: ' + run().msg);
    await esperar(1500);
    const n0 = ENVIOS.length;
    const r = await puente('empezar');
    chequeo(r && !r.ok && /Leandro/.test(r.error || ''), 'el PUENTE re-arrancó la corrida que Leandro canceló en Chrome: ' + JSON.stringify(r));
    await esperar(4000);
    chequeo(ENVIOS.length === n0, 'envíos +' + (ENVIOS.length - n0) + ' tras cancelar la depuración');
    return 'puente ' + (r && r.ok ? 'RE-ARRANCÓ' : 'rechazado') + ' · envíos +' + (ENVIOS.length - n0);
  },
  async 'lentepausa-carga-borra-dudoso'() {   // recarga con un envío que SALIÓ y no se vio llegar (dudoso en potencia) + pestaña muerta: ¿el puente puede reemplazar la lista y borrar ese estado?
    await cargar({ ugc: 3 });
    FLOW.alEnviar = () => ({ marcadores: 'no' });   // el clic sale; sus tarjetas no aparecen
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 30e3, '1 envío');
    await recargar();
    store.run = { ...store.run, vivo: 0 };   // pasaron > 90 s
    const id = items()[0].id;
    const g0 = prog(id).g_vid || prog(id).g_img || {};
    chequeo(!!g0.clic && !g0.llegada, 'condición de la prueba: clic anotado y sin llegada: ' + JSON.stringify(g0).slice(0, 120));
    const r = await puente('cargar_cola', { cola: MINI, reemplazar: true });
    chequeo(r && !r.ok, 'el PUENTE reemplazó la lista con un envío que salió y no se vio llegar: ' + JSON.stringify(r).slice(0, 160));
    const g1 = prog(id).g_vid || prog(id).g_img || {};
    chequeo(!!g1.clic, 'se borró el estado del envío que salió (prog ' + JSON.stringify(store.prog).slice(0, 100) + ')');
    return 'cargar_cola ' + (r && r.ok ? 'BORRÓ el envío' : 'rechazada');
  },
  async 'lentepausa-rechazos-recarga'() {   // 3 rechazos → pausa sólo-panel → la pestaña se recarga → Leandro mira y sigue: ¿la cuenta arranca de cero? (con 1 rechazo nuevo no debe volver a frenar)
    await cargar({ ugc: 7, aLaVez: 1 });   // de a 1: nada vuela cuando se frena (si no, la recarga mezcla tarjetas de otro tema)
    FLOW.alEnviar = (g) => (g <= 3 ? { rechazo: true } : null);
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && run().soloPanel, 90e3, 'pausa por 3 rechazos');
    await recargar();
    FLOW.alEnviar = (g) => (g === 4 ? { rechazo: true } : null);   // sólo UN rechazo nuevo
    const r = await panel('seguir');
    chequeo(r && r.ok, 'Seguir del panel: ' + JSON.stringify(r));
    await hasta(() => ENVIOS.length >= 4, 40e3, 'el 4.º envío');
    await hasta(() => items().some((i) => prog(i.id).rechazo && prog(i.id).g_vid && prog(i.id).g_vid.seq === 4) || estado() === 'terminado', 30e3, 'el 4.º rechazado');
    await esperar(2500);
    chequeo(!(estado() === 'pausa' && /rechazos/.test(run().msg || '')), 'con UN rechazo nuevo tras Seguir volvió a frenar por «' + String(run().msg).slice(0, 90) + '»');
    return 'estado ' + estado() + ' · envíos ' + ENVIOS.length;
  },
  async 'lentepausa-alternar-dudoso-potencial'() {   // recarga con un envío que SALIÓ y no se vio llegar (todavía «en curso», sin marca de dudoso): el PUENTE no debe poder alternarlo (2 toques = pendiente = REENVÍO)
    await cargar({ ugc: 3 });
    FLOW.alEnviar = (g) => (g === 1 ? { marcadores: 'no' } : null);
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 30e3, '1 envío');
    await recargar();
    const id = items()[0].id;
    const g0 = prog(id).g_vid || prog(id).g_img || {};
    chequeo(!!g0.clic && !g0.llegada && prog(id).estado !== 'dudoso', 'condición de la prueba: clic anotado, sin llegada, aún sin marcar: ' + JSON.stringify(prog(id)).slice(0, 160));
    // (27-10 v2m) antes: los 2 alternar del puente se rechazaban. Ahora el 1.º = SALTEAR (el 1.er toque del panel; guarda el envío en
    // exDudoso) y el 2.º (salteado → pendiente = REENVÍO) se rechaza; `reintentar` mira Flow y, tras la recarga (sin sus tarjetas en
    // memoria), dice «no sé» → tampoco reenvía. Lo que NO cambia: el envío que salió nunca se reenvía sin certeza
    const r1 = await puente('alternar', { item: id });
    const r2 = await puente('alternar', { item: id });
    const r3 = await puente('reintentar', { items: [id] });
    chequeo(r1 && r1.ok && r1.estado === 'saltear', '1.er alternar del puente (saltear): ' + JSON.stringify(r1));
    chequeo(!(r2 && r2.ok) && /fue DUDOSO/.test((r2 && r2.error) || ''), 'el 2.º alternar del puente lo volvió a pendiente (REENVÍO): ' + JSON.stringify(r2));
    chequeo(!(r3 && r3.ok) && /no sé/.test((r3 && r3.error) || ''), 'reintentar del puente tras la recarga: ' + JSON.stringify(r3).slice(0, 300));
    chequeo(['saltear', 'salteado'].includes(prog(id).estado) && !!((prog(id).exDudoso || {}).g || {}).clic, 'el salteado perdió su envío dudoso: ' + JSON.stringify(prog(id)).slice(0, 160));
    const n0 = ENVIOS.length;
    await esperar(3000);
    chequeo(ENVIOS.length === n0 && envDe(items()[0], true) + envDe(items()[0], false) === 1, 'se reenvió el envío que salió: ' + (ENVIOS.length - n0) + ' nuevo(s)');
    return 'puente alternar/alternar/reintentar ' + JSON.stringify([r1 && r1.ok, r2 && r2.ok, r3 && r3.ok]) + ' · estado ' + (prog(id).estado || 'pendiente');
  },
  async 'lentepausa-seguir-con-aviso'() {   // control: freno de cuenta, el aviso SIGUE a la vista y Leandro toca Seguir → ni un clic/envío/bajada; vuelve a frenar con el freno puesto
    await cargar({ ugc: 3 });
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 30e3, '1 envío');
    await hasta(() => { const g = prog(items()[0].id).g_vid || prog(items()[0].id).g_img; return g && g.llegada; }, 20e3, 'llegada del 1.º');   // (si el freno corta la llegada, queda dudoso por diseño)
    const a = aviso('status', CUENTA_TXT);
    await frenoDeCuenta(a, 'freno');
    const r = await panel('seguir');
    chequeo(r && r.ok, 'Seguir del panel: ' + JSON.stringify(r));
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 20e3, 'vuelve a frenar con el aviso a la vista');
    await esperar(2500);
    quietoTras(a, 'Seguir con el aviso a la vista');
    const rp = await puente('seguir');
    chequeo(rp && !rp.ok && /Leandro/.test(rp.error || ''), 'el puente pudo seguir: ' + JSON.stringify(rp));
    await seguirPanelHastaFin(a, 'tras quitar el aviso', 120e3);
    verdadOk();
    return 'envíos ' + ENVIOS.length;
  },
  async 'lentepausa-freno-recarga-sw'() {   // control: freno de cuenta + recarga de la pestaña + reinicio del SW → el freno sobrevive (storage); el puente no; el panel sí
    await cargar({ ugc: 2 });
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 30e3, '1 envío');
    await hasta(() => { const g = prog(items()[0].id).g_vid || prog(items()[0].id).g_img; return g && g.llegada; }, 20e3, 'llegada del 1.º');
    const a = aviso('status', CUENTA_TXT);
    await frenoDeCuenta(a, 'freno');
    await recargar();
    reiniciarSW();
    await esperar(800);
    a.el.remove();   // (el aviso era pasajero)
    const n0 = ENVIOS.length;
    const f = await SW.actual.ctx.foto();
    chequeo(!!f.freno_cuenta, '/estado sin freno_cuenta tras recarga + SW nuevo');
    for (const acc of ['seguir', 'empezar']) {
      const rp = await puente(acc);
      chequeo(rp && !rp.ok && /Leandro/.test(rp.error || ''), 'el PUENTE pudo ' + acc + ' tras recarga + SW nuevo: ' + JSON.stringify(rp));
    }
    await esperar(2500);
    chequeo(ENVIOS.length === n0, 'envíos +' + (ENVIOS.length - n0));
    const r = await panel('seguir');
    chequeo(r && r.ok, 'Seguir del panel: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    chequeo(!store.frenoCuenta && !run().soloPanel, 'quedó el freno tras Seguir');
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length;
  },
  async 'lentepausa-seguir-desmontaje'() {   // Seguir del panel en el instante en que el freno de cuenta se está desmontando (estado «frenado», corriendo todavía true)
    await cargar({ ugc: 4 });
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 30e3, '1 envío');
    const a = aviso('status', CUENTA_TXT);
    let r = null;
    const t0 = Date.now();
    while (Date.now() - t0 < 15e3) {
      if (estado() === 'frenado') { r = await panel('seguir'); break; }
      await new Promise((ok) => setTimeout(ok, 1));
    }
    NOTAS.push(seg() + ' Seguir en el desmontaje: ' + JSON.stringify(r));
    await esperar(4000);
    chequeo(!(estado() === 'frenado' && !store.frenoCuenta), 'quedó frenada SIN frenoCuenta (el Seguir del desmontaje lo borró; aviso a la vista ' + !!a.el.isConnected + '): Seguir ' + JSON.stringify(r));
    a.el.remove();
    await esperar(1500);
    const n0 = ENVIOS.length;
    const rp = await puente('seguir');
    chequeo(rp && !rp.ok, 'el PUENTE siguió tras el desmontaje: ' + JSON.stringify(rp));
    await esperar(3000);
    chequeo(ENVIOS.length === n0, 'envíos +' + (ENVIOS.length - n0));
    return 'Seguir en el desmontaje ' + (r ? (r.ok ? 'aceptado' : 'rechazado') : 'no se dio la ventana') + ' · frenoCuenta ' + (store.frenoCuenta ? 'sí' : 'NO');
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
