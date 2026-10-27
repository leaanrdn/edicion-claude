// ---------------- escenarios ADVERSARIOS (verificador) — grupo «rechazo» (H6, H14). Mismo arnés que el del revisor.
const E = {
  async 'rechazoadv-reemplazar'() {   // cargar_cola con reemplazar borra prog: el rechazado "vuelve" a pendiente y el PUENTE lo reenvía con empezar
    const cola = { tanda: 'H29', piezas: { c6: {} }, items: [
      { id: 'c6-IMG-A', pieza: 'c6', carpeta: 'c6', tipo: 'imagen', prompt_imagen: 'Mujer argentina de 45 años en su cocina, frasco sobre la mesada.' }] };
    let r = await puente('cargar_cola', { cola });
    chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
    const [a] = items();
    FLOW.alEnviar = (g, info) => (info.prompt === a.prompt_imagen ? { rechazo: true } : null);
    await panel('empezar');
    await hasta(() => prog(a.id).rechazo && !CF.corriendo(run()), 90e3, 'A rechazado y la corrida terminada');
    chequeo(prog(a.id).rechazo, 'A no quedó rechazado: ' + JSON.stringify(prog(a.id)).slice(0, 120));
    const n0 = envDe(a, false);
    FLOW.alEnviar = null;
    r = await puente('cargar_cola', { cola, reemplazar: true });
    chequeo(r && !r.ok && /panel/.test(r.error || ''), 'cargar_cola reemplazar con un rechazado debía negarse (sólo panel): ' + JSON.stringify(r));
    chequeo(prog(a.id).rechazo, 'el rechazo se perdió tras el reemplazo negado');
    r = await puente('empezar');
    await hasta(() => estado() !== 'inactivo', 20e3, 'el puente arranca la lista nueva');
    await esperar(8000);
    chequeo(envDe(a, false) === n0, 'el PUENTE reenvió al RECHAZADO A (cargar_cola reemplazar + empezar): envíos ' + n0 + ' → ' + envDe(a, false) + ' · empezar=' + JSON.stringify(r));
    return 'envíos de A ' + envDe(a, false) + ' · empezar=' + JSON.stringify(r) + ' · prog ' + JSON.stringify(prog(a.id)).slice(0, 100) + ' · estado ' + estado();
  },
  async 'rechazoadv-pegado'() {   // lo mismo por cargar_broll / cargar_ugc sobre una cola de tanda con un rechazado; el panel, directo, sí puede
    const cola = { tanda: 'H29', piezas: { c6: {} }, items: [
      { id: 'c6-IMG-A', pieza: 'c6', carpeta: 'c6', tipo: 'imagen', prompt_imagen: 'Mujer argentina de 45 años en su cocina, frasco sobre la mesada.' }] };
    await puente('cargar_cola', { cola });
    const [a] = items();
    FLOW.alEnviar = (g, info) => (info.prompt === a.prompt_imagen ? { rechazo: true } : null);
    await panel('empezar');
    await hasta(() => estado() === 'terminado' && prog(a.id).rechazo, 90e3, 'terminado con A rechazado');
    chequeo(prog(a.id).rechazo, 'A no quedó rechazado');
    const n0 = envDe(a, false);
    FLOW.alEnviar = null;
    let r = await puente('cargar_ugc', { texto: UGC(2), imagen: 'sujeto', reemplazar: true });
    chequeo(r && !r.ok && /panel/.test(r.error || ''), 'cargar_ugc del puente con un rechazado: ' + JSON.stringify(r));
    r = await puente('cargar_broll', { texto: BR[0], reemplazar: true });
    chequeo(r && !r.ok && /panel/.test(r.error || ''), 'cargar_broll del puente con un rechazado: ' + JSON.stringify(r));
    chequeo(prog(a.id).rechazo, 'el rechazo se perdió');
    await puente('empezar');
    await esperar(5000);
    chequeo(envDe(a, false) === n0, 'el puente reenvió al rechazado: ' + n0 + ' → ' + envDe(a, false));
    r = await CF.cargarPegado(S, { tipo: 'ugc', texto: UGC(2), imagen: 'sujeto', reemplazar: true });   // el panel llama directo, sin origen
    chequeo(r && r.ok, 'el panel debía poder reemplazar: ' + JSON.stringify(r));
    return 'puente negado · panel libre · A ×' + n0;
  },
  async 'rechazoadv-tipo-elegir'() {   // el cuerpo del puente trae tipo:'elegir' y `...d` pisa el tipo del comando (reintentar) → salta «Claude elige apagado»
    await cargar({ ugc: 4 });
    FLOW.alEnviar = (g) => (g === 1 ? { rechazo: true, dura: 3000 } : { dura: 14000 });
    const [u1, u2] = items();
    await panel('empezar');
    await hasta(() => prog(u1.id).rechazo, 60e3, 'u1 rechazado');
    chequeo(['corriendo', 'espera'].includes(estado()), 'ya no vivo: ' + estado());
    chequeo(!store.claudeElige, 'claudeElige debía estar apagado');
    await S.set({ opciones: { items: [{ id: u2.id, n: 3 }] } });
    const r = await puente('reintentar', { tipo: 'elegir', item: u2.id, n: 2 });
    chequeo(!(r && (r.n || r.item)) && !((r && r.reintentar) || []).length, 'el PUENTE eligió (n=2) con «Claude elige» apagado vía reintentar{tipo:"elegir"}: ' + JSON.stringify(r));
    return JSON.stringify(r);
  },
  async 'rechazoadv-tipo-alternar'() {   // tipo:'alternar' en /reintentar sobre el rechazado, corrida viva: no debe tocarlo
    await cargar({ ugc: 6 });
    FLOW.alEnviar = (g) => (g === 1 ? { rechazo: true, dura: 3000 } : null);
    const [u1] = items();
    await panel('empezar');
    await hasta(() => prog(u1.id).rechazo, 60e3, 'u1 rechazado');
    let r = await puente('reintentar', { tipo: 'alternar', item: u1.id });
    chequeo(!((r && r.reintentar) || []).length && !(r && r.item), 'reintentar{tipo:alternar} sobre rechazado: ' + JSON.stringify(r));
    r = await puente('reintentar', { tipo: 'reintentar', items: [u1.id], origen: 'panel', fallados: false });
    chequeo(!((r && r.reintentar) || []).length, 'reintentar{tipo,origen}: ' + JSON.stringify(r));
    chequeo(prog(u1.id).rechazo && prog(u1.id).estado === 'error', 'el puente cambió al rechazado: ' + prog(u1.id).estado);
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 120e3, 'fin');
    chequeo(envDe(u1, true) === 1, 'u1 se reenvió ' + envDe(u1, true));
    return 'u1 ×' + envDe(u1, true);
  },
  async 'rechazoadv-doble-rechazo'() {   // el reintento desde el panel se RECHAZA otra vez: sin pausa falsa; el 3.º sale; el puente no lo toca entre medio
    await cargar({ ugc: 3 });
    const [u1] = items();
    let c = 0;
    FLOW.alEnviar = (g, info) => (info.prompt === u1.prompt_video && ++c <= 2 ? { rechazo: true } : null);
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado 1');
    chequeo(prog(u1.id).rechazo, 'u1 no rechazado');
    let r = await puente('alternar', { item: u1.id });
    chequeo(r && !r.ok, 'puente alternar (terminado): ' + JSON.stringify(r));
    r = await aContenido({ type: 'cmd', tipo: 'alternar', item: u1.id });
    chequeo(r && !r.ok, 'content alternar sin origen: ' + JSON.stringify(r));
    r = await panel('reintentar', { items: [u1.id] });
    chequeo(r && r.ok && (r.reintentar || []).join() === u1.id, 'panel reintentar 1: ' + JSON.stringify(r));
    await panel('seguir');
    await hasta(() => prog(u1.id).rechazo && envDe(u1, true) === 2, 60e3, 'u1 rechazado otra vez');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 60e3, 'terminado 2');
    await esperar(1500);
    sinPausaFalsa('tras el 2.º rechazo');
    chequeo(estado() === 'terminado', 'estado ' + estado() + ': ' + String(run().msg || '').slice(0, 100));
    r = await puente('reintentar', { items: [u1.id] });
    chequeo(r && !((r.reintentar || []).length), 'puente reintentar tras 2.º rechazo: ' + JSON.stringify(r));
    r = await panel('alternar', { item: u1.id });
    chequeo(r && r.ok, 'panel alternar: ' + JSON.stringify(r));
    await panel('seguir');
    await hasta(() => prog(u1.id).estado === 'hecho', 60e3, 'u1 hecho');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 60e3, 'terminado 3');
    await esperar(1500);
    sinPausaFalsa('tras el 3.er envío');
    chequeo(envDe(u1, true) === 3, 'u1 envíos ' + envDe(u1, true));
    return 'u1 ×' + envDe(u1, true);
  },
  async 'rechazoadv-recarga-pierde'() {   // rechazo → RECARGA de la pestaña → panel reintenta + empieza: ¿las tarjetas de error viejas saltan como «error nuevo»?
    await cargar({ ugc: 3 });
    const [u1] = items();
    let c = 0;
    FLOW.alEnviar = (g, info) => (info.prompt === u1.prompt_video && ++c <= 1 ? { rechazo: true } : null);
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado 1');
    await recargar();
    let r = await panel('reintentar', { items: [u1.id] });
    chequeo(r && r.ok && (r.reintentar || []).join() === u1.id, 'panel reintentar: ' + JSON.stringify(r));
    r = await panel('empezar');
    chequeo(r && r.ok, 'panel empezar: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 90e3, 'fin');
    await esperar(1500);
    sinPausaFalsa('tras recarga + reintento');
    chequeo(prog(u1.id).estado === 'hecho' && envDe(u1, true) === 2, 'u1 ' + prog(u1.id).estado + ' ×' + envDe(u1, true));
    return 'u1 ×' + envDe(u1, true);
  },
  async 'rechazoadv-fallados-viva-puente'() {   // 3 en vuelo, un rechazado: --fallados(+todo) del puente repetido no lo toca
    await cargar({ ugc: 6 });
    FLOW.alEnviar = (g) => (g === 1 ? { rechazo: true, dura: 3000 } : { dura: 12000 });
    const [u1] = items();
    await panel('empezar');
    await hasta(() => prog(u1.id).rechazo, 60e3, 'u1 rechazado');
    for (let i = 0; i < 3; i++) {
      const r = await puente('reintentar', { fallados: true, todo: true });
      chequeo(r && !((r.reintentar) || []).includes(u1.id), 'fallados+todo reintentó al rechazado: ' + JSON.stringify(r));
      await esperar(500);
    }
    chequeo(prog(u1.id).rechazo, 'u1 perdió el rechazo');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 150e3, 'fin');
    chequeo(envDe(u1, true) === 1, 'u1 reenviado ' + envDe(u1, true));
    return 'u1 ×' + envDe(u1, true);
  },
};
function sinPausaFalsa(que) {   // ni «error nuevo» ni pausa de ningún tipo en el registro
  const malas = (store.log || []).filter((l) => /ERROR NUEVO|PAUSA:/.test(l));
  chequeo(!malas.length, que + ': pausa/error falsos en el registro: ' + malas.map((l) => l.slice(0, 140)).join(' | '));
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
