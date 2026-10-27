// ---------------- escenarios del grupo «rechazo» (26-10, revisión v2c · H6 y H14). Mismo arnés que el del revisor.
// Un clip RECHAZADO por Flow lo reintenta o saltea SÓLO Leandro (panel); la pausa «sólo panel» sobrevive a cargar una lista.
const E = {
  async 'rechazo-panel-reintenta'() {   // H6 (huérfanas): u1 y u2 rechazados → panel reintentar(u1) + seguir → u1 sale UNA vez más, sin pausa falsa
    await cargar({ ugc: 3 });
    FLOW.alEnviar = (g) => (g === 1 || g === 2 ? { rechazo: true } : null);
    const [u1, u2, u3] = items();
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo(prog(u1.id).rechazo && prog(u2.id).rechazo && prog(u3.id).estado === 'hecho', 'no quedaron 2 rechazados + 1 hecho');
    FLOW.alEnviar = null;
    const r1 = await panel('reintentar', { items: [u1.id] });
    chequeo(r1 && r1.ok && (r1.reintentar || []).join() === u1.id && !(r1.no || []).length, 'reintentar del panel: ' + JSON.stringify(r1));
    chequeo(!prog(u1.id).rechazo && prog(u2.id).rechazo, 'tras reintentar: u1 rechazo=' + prog(u1.id).rechazo + ' · u2 rechazo=' + prog(u2.id).rechazo);
    const r2 = await panel('seguir');
    chequeo(r2 && r2.ok, 'seguir del panel: ' + JSON.stringify(r2));
    await hasta(() => ENVIOS.length === 4, 40e3, 'u1 sale otra vez');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 60e3, 'terminado 2');
    await esperar(1500);
    sinPausaFalsa('tras reintentar desde el panel');
    chequeo(estado() === 'terminado' && !run().soloPanel, 'estado ' + estado() + ': ' + String(run().msg || '').slice(0, 100));
    chequeo(envDe(u1, true) === 2 && envDe(u2, true) === 1 && envDe(u3, true) === 1, 'envíos u1 ' + envDe(u1, true) + ' (2) · u2 ' + envDe(u2, true) + ' (1) · u3 ' + envDe(u3, true) + ' (1)');
    chequeo(prog(u1.id).estado === 'hecho' && prog(u2.id).rechazo, 'u1 ' + prog(u1.id).estado + ' · u2 rechazo=' + prog(u2.id).rechazo);
    chequeo(BAJADO.length === 6, 'archivos ' + BAJADO.length + ' (6)');
    const rv = (run().ventana || []).filter((x) => x.rechazo).length;
    // 2.ª vuelta: Leandro toca la FILA del otro rechazado (alternar del panel) y sigue → también sale una vez más, sin pausa falsa
    const r3 = await panel('alternar', { item: u2.id });
    chequeo(r3 && r3.ok && !prog(u2.id).rechazo, 'alternar del panel sobre el rechazado: ' + JSON.stringify(r3));
    await panel('seguir');
    await hasta(() => ENVIOS.length === 5, 40e3, 'u2 sale otra vez');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 60e3, 'terminado 3');
    await esperar(1500);
    sinPausaFalsa('tras alternar desde el panel');
    chequeo(estado() === 'terminado' && prog(u2.id).estado === 'hecho' && envDe(u2, true) === 2, 'u2 ' + prog(u2.id).estado + ' ×' + envDe(u2, true) + ' · ' + estado());
    chequeo(BAJADO.length === 9, 'archivos ' + BAJADO.length + ' (9)');
    bajadasOk();
    return 'envíos ' + ENVIOS.length + ' · u1 ×' + envDe(u1, true) + ' · u2 ×' + envDe(u2, true) + ' · rechazos en la ventana tras la 1.ª vuelta ' + rv;
  },
  async 'rechazo-viva'() {   // H6 con la corrida VIVA: puente (y origen falso «panel») NO reintenta/alterna el rechazado; el panel sí, sin pausa falsa
    await cargar({ ugc: 6 });
    FLOW.alEnviar = (g) => (g === 1 ? { rechazo: true, dura: 3000 } : null);
    const [u1, ...otros] = items();
    await panel('empezar');
    await hasta(() => prog(u1.id).rechazo, 60e3, 'u1 rechazado');
    chequeo(['corriendo', 'espera'].includes(estado()), 'la corrida ya no estaba viva: ' + estado());
    let r = await puente('reintentar', { items: [u1.id] });
    chequeo(r && r.ok && !(r.reintentar || []).length && /rechazado/.test((r.no || []).join()), 'puente reintentar (viva): ' + JSON.stringify(r));
    r = await puente('reintentar', { items: [u1.id], origen: 'panel' });   // el cuerpo del puente no puede declararse «panel»
    chequeo(r && r.ok && !(r.reintentar || []).length && /rechazado/.test((r.no || []).join()), 'puente reintentar con origen «panel» falso: ' + JSON.stringify(r));
    r = await puente('reintentar', { fallados: true });
    chequeo(r && r.ok && !(r.reintentar || []).includes(u1.id), 'puente --fallados reintentó al rechazado: ' + JSON.stringify(r));
    r = await puente('alternar', { item: u1.id });
    chequeo(r && !r.ok && /Leandro/.test(r.error || ''), 'puente alternar (SW): ' + JSON.stringify(r));
    r = await aContenido({ type: 'cmd', tipo: 'alternar', item: u1.id, origen: 'puente' });   // 3.ª llave: el content, sin pasar por el SW
    chequeo(r && !r.ok && /Leandro/.test(r.error || ''), 'content alternar origen puente: ' + JSON.stringify(r));
    r = await aContenido({ type: 'cmd', tipo: 'reintentar', items: [u1.id] });   // sin origen = no es el panel
    chequeo(r && r.ok && !(r.reintentar || []).length && /rechazado/.test((r.no || []).join()), 'content reintentar sin origen: ' + JSON.stringify(r));
    chequeo(prog(u1.id).rechazo && prog(u1.id).estado === 'error', 'el puente le cambió algo al rechazado: ' + prog(u1.id).estado);
    r = await panel('reintentar', { items: [u1.id] });
    chequeo(r && r.ok && (r.reintentar || []).join() === u1.id, 'reintentar del panel (viva): ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 120e3, 'terminado');
    await esperar(1500);
    sinPausaFalsa('corrida viva');
    chequeo(estado() === 'terminado', 'estado ' + estado() + ': ' + String(run().msg || '').slice(0, 100));
    chequeo(envDe(u1, true) === 2 && otros.every((it) => envDe(it, true) === 1), 'envíos u1 ' + envDe(u1, true) + ' (2) · otros ' + otros.map((it) => envDe(it, true)).join(','));
    chequeo(prog(u1.id).estado === 'hecho', 'u1 ' + prog(u1.id).estado);
    bajadasOk();
    return 'envíos ' + ENVIOS.length + ' · u1 ×' + envDe(u1, true) + ' · archivos ' + BAJADO.length;
  },
  async 'rechazo-fallados-puente'() {   // H6: puente reintentar --fallados deja a los rechazados en `no` y reintenta los comunes; el panel (Leandro) incluye a todos
    await cargar({ ugc: 3 });
    const b = $('[aria-label="Iniciar generación"]');
    FLOW.alEnviar = (g) => (g === 1 ? { rechazo: true } : null);
    FLOW.alEscribir = (v, n) => { if (n === 2) { b.disabled = true; setTimeout(() => { b.disabled = false; }, 7000); } };   // u2: falla de PÁGINA (no rechazo)
    const [u1, u2, u3] = items();
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo(prog(u1.id).rechazo && prog(u2.id).estado === 'error' && !prog(u2.id).rechazo && prog(u3.id).estado === 'hecho', 'estados: ' + [u1, u2, u3].map((i) => prog(i.id).estado + (prog(i.id).rechazo ? '/rechazo' : '')).join(' '));
    FLOW.alEscribir = null;
    let r = await puente('reintentar', { fallados: true });
    chequeo(r && r.ok && (r.reintentar || []).join() === u2.id, 'puente --fallados: debía reintentar sólo ' + u2.id + ': ' + JSON.stringify(r));
    chequeo((r.no || []).some((x) => x.startsWith(u1.id) && /rechazado/.test(x)), 'puente --fallados: el rechazado no vino en `no`: ' + JSON.stringify(r));
    chequeo(prog(u1.id).rechazo && prog(u1.id).estado === 'error', 'el rechazado cambió: ' + prog(u1.id).estado);
    r = await puente('empezar');
    chequeo(r && r.ok, 'empezar del puente: ' + JSON.stringify(r));
    await hasta(() => prog(u2.id).estado === 'hecho', 90e3, u2.id + ' hecho');
    await hasta(() => estado() === 'terminado', 60e3, 'terminado 2');
    chequeo(envDe(u1, true) === 1 && envDe(u2, true) === 1, 'envíos u1 ' + envDe(u1, true) + ' (1) · u2 ' + envDe(u2, true) + ' (1)');
    r = await panel('reintentar', { fallados: true });   // Leandro: «Reintentar fallados» del panel SÍ incluye al rechazado
    chequeo(r && r.ok && (r.reintentar || []).join() === u1.id, 'panel --fallados debía incluir al rechazado: ' + JSON.stringify(r));
    await panel('seguir');
    await hasta(() => ENVIOS.length === 4, 40e3, 'u1 sale desde el panel');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 60e3, 'terminado 3');
    await esperar(1500);
    sinPausaFalsa('tras el panel');
    chequeo(estado() === 'terminado' && prog(u1.id).estado === 'hecho' && envDe(u1, true) === 2, 'u1 ' + prog(u1.id).estado + ' ×' + envDe(u1, true) + ' · ' + estado());
    bajadasOk();
    return 'envíos ' + ENVIOS.length + ' · archivos ' + BAJADO.length;
  },
  async 'rechazo-carga-muerta'() {   // H14: pausa sólo-panel por 3 rechazos + pestaña muerta (> 90 s) → cargar cola / b-roll / UGC con reemplazar NO la borra
    await cargar({ ugc: 7 });
    FLOW.alEnviar = (g) => (g <= 3 ? { rechazo: true } : null);
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && run().soloPanel, 60e3, 'pausa sólo-panel por 3 rechazos');
    await recargar();   // la pestaña se recargó…
    store.run = { ...store.run, vivo: 0 };   // …y pasaron > 90 s sin latido (pestaña muerta)
    const sp = run().soloPanel;
    chequeo(!!sp && !CF.corriendo(run()), 'no quedó sólo-panel con la pestaña muerta: ' + JSON.stringify(run()).slice(0, 160));
    const mini = { tanda: 'H29', piezas: { c6: {} }, items: [{ id: 'c6-IMG-X', pieza: 'c6', carpeta: 'c6', tipo: 'imagen', prompt_imagen: 'Mujer argentina de 45 años en su cocina, frasco sobre la mesada.' }] };
    let r = await puente('cargar_cola', { cola: mini, reemplazar: true });
    chequeo(r && !r.ok && /panel/.test(r.error || ''), 'con rechazados el puente no debía reemplazar la lista: ' + JSON.stringify(r));
    store.prog = Object.fromEntries(Object.entries(store.prog).map(([k, p]) => [k, { ...p, rechazo: undefined, estado: 'hecho' }]));   // Leandro los resolvió desde el panel
    r = await puente('cargar_cola', { cola: mini, reemplazar: true });
    chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
    chequeo(run().soloPanel === sp, 'cargar_cola borró la pausa sólo-panel: ' + JSON.stringify(run().soloPanel));
    r = await puente('cargar_broll', { texto: BR[0], reemplazar: true });
    chequeo(r && r.ok, 'cargar_broll: ' + JSON.stringify(r));
    chequeo(run().soloPanel === sp, 'cargar_broll borró la pausa sólo-panel: ' + JSON.stringify(run().soloPanel));
    store.prog = Object.fromEntries(items().map((i) => [i.id, { estado: 'hecho' }]));   // lista terminada → la siguiente arranca de cero
    r = await puente('cargar_ugc', { texto: UGC(2), imagen: 'sujeto', reemplazar: true });
    chequeo(r && r.ok && r.lista === 'nueva', 'cargar_ugc: ' + JSON.stringify(r));
    chequeo(run().soloPanel === sp, 'cargar_ugc borró la pausa sólo-panel: ' + JSON.stringify(run().soloPanel));
    const f = await SW.actual.ctx.foto();
    chequeo(f.solo_panel === sp, '/estado sin solo_panel (el puente dejaría Empezar): ' + JSON.stringify(f.solo_panel));
    const n0 = ENVIOS.length;
    r = await puente('empezar');
    chequeo(r && !r.ok && /Leandro/.test(r.error || ''), 'el PUENTE pudo Empezar tras cargar con la pestaña muerta: ' + JSON.stringify(r));
    r = await puente('seguir');
    chequeo(r && !r.ok, 'el PUENTE pudo Seguir: ' + JSON.stringify(r));
    await esperar(5000);
    chequeo(ENVIOS.length === n0 && run().soloPanel === sp, 'mandó ' + (ENVIOS.length - n0) + ' envío(s) por orden del puente');
    r = await panel('empezar');   // Leandro, desde el panel, sí arranca
    chequeo(r && r.ok, 'empezar del panel: ' + JSON.stringify(r));
    await hasta(() => ENVIOS.length > n0, 40e3, 'el panel arranca la lista');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo(!run().soloPanel, 'el Empezar del panel no limpió soloPanel');
    return 'pausa «' + String(sp).slice(0, 40) + '…» intacta tras 3 cargas · puente rechazado · panel arrancó (' + (ENVIOS.length - n0) + ' envíos)';
  },
};
function sinPausaFalsa(que) {   // ni «error nuevo» ni pausa de ningún tipo en el registro
  const malas = (store.log || []).filter((l) => /ERROR NUEVO|PAUSA:/.test(l));
  chequeo(!malas.length, que + ': pausa/error falsos en el registro: ' + malas.map((l) => l.slice(0, 140)).join(' | '));
}
function bajadasOk() {   // cada archivo es de SU ítem y ninguna tarjeta se bajó dos veces (un ítem reintentado sí sale dos veces: no se exige «una sola»)
  const porV = new Map(items().map((i) => [i.prompt_video, i.id]));
  const porI = new Map(items().map((i) => [i.prompt_imagen, i.id]));
  for (const b of BAJADO) {
    const id = (/([^/]+?)__v\d+\.\w+$/.exec(b.final) || [0, '?'])[1];
    const de = b.verdad && (b.verdad.video ? porV.get(b.verdad.prompt) : porI.get(b.verdad.prompt));
    chequeo(de === id, `ARCHIVO EQUIVOCADO ${b.final} es de ${de}`);
  }
  const claves = BAJADO.map((b) => (b.verdad || {}).clave);
  const rep = claves.filter((k, i) => k && claves.indexOf(k) !== i);
  chequeo(!rep.length, 'la MISMA tarjeta se bajó 2 veces: ' + rep.join(','));
}

(async () => {
  let resumen = '';
  try {
    if (!E[MODO]) throw new Error('escenario desconocido: ' + MODO);
    CF = require(EXT + 'comun.js');
    store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0] };
    arrancarSW(); nuevaInstancia(); await esperar(400);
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
