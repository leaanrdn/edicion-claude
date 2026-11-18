// ---------------- escenarios v2q (27-10, cola-flow-v2q): «Cola Flow v2» 0.6.1 — «bajar videos» APAGADO por defecto
// (Leandro 27-10 14:45: «no tiene que descargar los videos, YO los descargo» · «por default»). Apagada: cuando aparecen
// las tarjetas de video el ítem queda HECHO «listo en Flow» (0 descargas de video), con las huellas de sus tarjetas y
// «✓ Listo · <id> · N videos en Flow — los bajás vos»; nunca se reenvía. Prendida (panel, o el puente con la corrida
// quieta) = lo de siempre: ×3 bajados. Misma forma que escenarios_v2j.js sobre el MISMO arnés (arnes_v2c.js).
// Se corren con maqueta_v2q.js. FALLA = hallazgo abierto.
// (0.7.1 parte B) CAMBIO DE PRUEBA: la regla 03-11 pisa «los videos los baja Leandro» y la opción viene PRENDIDA. Estas
// pruebas siguen midiendo el camino APAGADO (que sigue existiendo: el interruptor del panel / `ajustes --bajar-videos no`),
// ahora con la opción apagada EXPLÍCITA en el arranque. El defecto prendido lo mide escenarios_cuentas.js (cu-destino)
BAJAR_EN_ARRANQUE = 'no';
const logTiene = (re) => (store.log || []).some((l) => re.test(l));
const mp4 = () => BAJADO.filter((b) => /\.mp4$/.test(b.final));
const listoEnFlowOk = (it, que) => {   // el ítem quedó «listo en Flow»: hecho, 3 huellas distintas sin URL, sin bajar nada
  const p = prog(it.id);
  const ef = p.en_flow || {};
  chequeo(p.estado === 'hecho' && ef.n === 3 && (ef.tarjetas || []).length === 3 && new Set(ef.tarjetas).size === 3, que + ': ' + it.id + ' no quedó listo en Flow con 3 huellas: ' + p.estado + ' ' + JSON.stringify(ef));
  chequeo((ef.tarjetas || []).every((k) => /^[mu]:/.test(k)) && !/https?:|flow\.google|=s\d/i.test(JSON.stringify(ef)), que + ': ' + it.id + ' huellas con URL o de «sólo esta carga»: ' + JSON.stringify(ef.tarjetas));
  chequeo(!p.vid_bajado && !Object.keys(p.bajados || {}).length && !p.t_bajado, que + ': ' + it.id + ' figura bajado: ' + JSON.stringify(p.bajados || {}));
  chequeo(logTiene(new RegExp('✓ Listo · ' + it.id + ' · 3 videos en Flow — los bajás vos')), que + ': ' + it.id + ' sin «✓ Listo · … · 3 videos en Flow — los bajás vos»');
};

const E = {
  async 'v2q-defecto'() {   // la opción como viene → 0 videos bajados · listo en Flow · el puente no la cambia con la corrida viva
    await cargar({ ugc: 2 });
    chequeo(store.cfg.bajarVideos === false, 'la prueba no arrancó con la opción apagada: ' + JSON.stringify(store.cfg));
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1 && CF.corriendo(run()), 30e3, '1 envío con la corrida viva');
    const r = await puente('ajustes', { bajar_videos: true });
    chequeo(r && !r.ok && /panel/.test(r.error || '') && store.cfg.bajarVideos !== true, 'ajustes --bajar-videos del PUENTE con la corrida viva NO se rechazó: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    chequeo(mp4().length === 0 && BAJADO.length === 0, 'bajó con la opción apagada: ' + BAJADO.map((b) => b.final).join(' '));
    for (const it of items()) listoEnFlowOk(it, 'defecto');
    chequeo(/✓ LISTA TERMINADA BIEN/.test(run().msg || '') && /en Flow: los bajás vos/.test(run().msg || ''), 'la lista no terminó BIEN (en Flow): ' + String(run().msg || '').slice(0, 200));
    const f = await SW.actual.ctx.foto();
    chequeo(f.cfg && f.cfg.bajarVideos === false, '/estado: cfg.bajarVideos ' + JSON.stringify(f.cfg));
    chequeo(f.items.length === 2 && f.items.every((i) => i.en_flow && i.en_flow.n === 3 && i.en_flow.tarjetas.length === 3 && !i.horas.bajado), '/estado: en_flow ' + JSON.stringify(f.items.map((i) => i.en_flow)));
    // sin reenvíos: `reintentar --fallados` no lo toma · otro Empezar no manda ni baja nada
    const rf = await puente('reintentar', { fallados: true });
    chequeo(rf && rf.ok && (rf.reintentar || []).length === 0, 'reintentar --fallados tomó un «listo en Flow»: ' + JSON.stringify(rf));
    const n0 = ENVIOS.length;
    await panel('empezar');
    await esperar(3000);
    chequeo(ENVIOS.length === n0 && BAJADO.length === 0, 'otro Empezar mandó/bajó algo: ' + (ENVIOS.length - n0) + ' envíos · ' + BAJADO.length + ' bajadas');
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  },
  async 'v2q-panel-prende'() {   // a mitad de corrida Leandro prende «Bajar videos» en el panel → el 2.º ítem baja ×3, el 1.º queda en Flow
    await cargar({ ugc: 2, aLaVez: 1 });
    await panel('empezar');
    await hasta(() => items().some((i) => prog(i.id).en_flow), 60e3, '1.º listo en Flow');
    const [A, B] = items().slice().sort((x, y) => (prog(x.id).en_flow ? -1 : 1) - (prog(y.id).en_flow ? -1 : 1));
    chequeo(!prog(B.id).g_vid || !prog(B.id).g_vid.completo, 'el 2.º ya había terminado (la prueba no prueba el cambio en vivo)');
    const r = await CF.ajustarCfg(S, { bajar_videos: true });   // lo que hace el interruptor del panel (directo, con la corrida viva)
    chequeo(r && r.ok && store.cfg.bajarVideos === true, 'el panel no prendió «bajar videos»: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    listoEnFlowOk(A, 'panel-prende');
    chequeo(mp4().length === 3 && mp4().every((b) => new RegExp(B.id + '__v[1-3]\\.mp4$').test(b.final)), 'el 2.º no bajó ×3 tras prender: ' + BAJADO.map((b) => b.final).join(' '));
    chequeo(prog(B.id).vid_bajado && !prog(B.id).en_flow && logTiene(new RegExp('✓ TERMINÓ BIEN · ' + B.id + ': 3 de 3 videos listos y bajados')), 'el 2.º no quedó bajado como siempre: ' + JSON.stringify(prog(B.id).bajados || {}));
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  },
  async 'v2q-prendida'() {   // el PUENTE la prende con la corrida QUIETA → igual que antes: ×3 bajados con su id, sin «en Flow»
    await cargar({ broll: 2 });
    const r = await puente('ajustes', { bajar_videos: true });
    chequeo(r && r.ok && store.cfg.bajarVideos === true, 'ajustes --bajar-videos si del puente con la corrida quieta: ' + JSON.stringify(r));
    const mal = await puente('ajustes', { bajar_videos: 'si' });
    chequeo(mal && !mal.ok, 'bajar_videos que no es true/false pasó: ' + JSON.stringify(mal));
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    chequeo(mp4().length === 6 && items().every((it) => mp4().filter((b) => new RegExp(it.id + '__v[1-3]\\.mp4$').test(b.final)).length === 3), 'prendida: no bajó ×3 por ítem: ' + BAJADO.map((b) => b.final).join(' '));
    chequeo(items().every((it) => prog(it.id).vid_bajado && !prog(it.id).en_flow), 'prendida: quedó algo «en Flow»');
    chequeo(!logTiene(/en Flow — los bajás vos/), 'prendida: el registro dice «en Flow — los bajás vos»');
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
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
    console.log('LOG\n  ' + (store.log || []).slice(-40).join('\n  '));
    console.log('NOTAS ' + NOTAS.join(' | ').slice(0, 1200));
  }
  console.log(`VEREDICTO ${MODO} ${FALLAS.length ? 'FALLA' : 'OK'} · ${resumen || ''}` + (FALLAS.length ? '\n  - ' + [...new Set(FALLAS)].slice(0, 10).join('\n  - ') : ''));
  process.exit(0);
})();
