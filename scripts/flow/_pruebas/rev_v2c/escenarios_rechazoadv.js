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
  // (0.6.1 F2a, R2 alta) el HECHO con sus videos en Flow sin bajar es el ÚNICO rastro (nada en el disco): cargar_cola con `reemplazar` o
  // OTRA tanda lo borraba (prog = {}) y el siguiente pedido lo regeneraba (cuota). Ahora se guarda por tanda y se repone si el prompt es el mismo.
  async 'rechazoadv-enflow-reemplazar'() {
    const PA = 'Mujer argentina de 45 años en su cocina, frasco sobre la mesada.';
    const PB = 'Hombre argentino de 50 años en su patio, gotero sobre la mesa.';
    const colaDe = (tanda, pa) => ({ tanda, piezas: { c6: {} }, items: [
      { id: 'c6-IMG-A', pieza: 'c6', carpeta: 'c6', tipo: 'imagen', prompt_imagen: pa || PA },
      { id: 'c6-IMG-B', pieza: 'c6', carpeta: 'c6', tipo: 'imagen', prompt_imagen: PB }] });
    FAV.add(PA); FAV.add(PB);
    let r = await puente('cargar_cola', { cola: colaDe('H29') });
    chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
    // A quedó «listo en Flow» (3 videos sin bajar) en una corrida anterior; B sigue pendiente
    await S.set({ prog: { 'c6-IMG-A': { estado: 'hecho', fase: 'hecho', k0: 1, g_vid: { seq: 1, clic: '2026-10-28 10:00:00', llegada: '2026-10-28 10:00:30', completo: true, n: 3, pedidas: 3 },
      en_flow: { n: 3, tarjetas: ['m:aaa', 'm:bbb', 'm:ccc'], favorito: null, t: '2026-10-28 10:05:00' } } } });
    r = await puente('cargar_cola', { cola: colaDe('H29'), reemplazar: true });
    chequeo(r && r.ok && (r.conservados || []).join() === 'c6-IMG-A', 'cargar_cola reemplazar no dijo qué conservó: ' + JSON.stringify(r));
    chequeo(prog('c6-IMG-A').estado === 'hecho' && prog('c6-IMG-A').en_flow && prog('c6-IMG-A').en_flow.n === 3, 'reemplazar PERDIÓ el «listo en Flow» de A: ' + JSON.stringify(prog('c6-IMG-A')).slice(0, 160));
    chequeo(!prog('c6-IMG-B').estado, 'B (pendiente) debía quedar limpio: ' + JSON.stringify(prog('c6-IMG-B')));
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado tras reemplazar');
    chequeo(envDe({ prompt_imagen: PA }, false) === 0, 'REGENERÓ lo que ya estaba en Flow (A): envíos de A ' + envDe({ prompt_imagen: PA }, false));
    chequeo(envDe({ prompt_imagen: PB }, false) >= 1, 'B (pendiente) no salió');
    // OTRA tanda: lo de H29 no se pierde ni se mezcla con H30 (mismos ids); al volver a H29, A vuelve
    r = await puente('cargar_cola', { cola: colaDe('H30') });
    chequeo(r && r.ok && !(r.conservados || []).length, 'H30 no tiene nada que conservar: ' + JSON.stringify(r));
    chequeo(!prog('c6-IMG-A').estado, 'el «listo en Flow» de H29 se coló en H30: ' + JSON.stringify(prog('c6-IMG-A')).slice(0, 120));
    r = await puente('cargar_cola', { cola: colaDe('H29') });
    chequeo(r && r.ok && (r.conservados || []).join() === 'c6-IMG-A', 'al volver a H29 no repuso A: ' + JSON.stringify(r));
    chequeo(prog('c6-IMG-A').estado === 'hecho' && prog('c6-IMG-A').en_flow, 'otra tanda y vuelta PERDIÓ el «listo en Flow» de A: ' + JSON.stringify(prog('c6-IMG-A')).slice(0, 120));
    // prompt CAMBIADO: el video que hay en Flow ya no es el pedido → A vuelve a pendiente (y se avisa)
    r = await puente('cargar_cola', { cola: colaDe('H29', PA + ' Con luz de mañana.'), reemplazar: true });
    chequeo(r && r.ok && (r.cambiaron_de_prompt || []).join() === 'c6-IMG-A' && !(r.conservados || []).length, 'con el prompt cambiado debía avisar y no conservar: ' + JSON.stringify(r));
    chequeo(!prog('c6-IMG-A').estado, 'A conservado con OTRO prompt: ' + JSON.stringify(prog('c6-IMG-A')).slice(0, 120));
    return 'conservó A en reemplazar y en otra tanda · prompt cambiado → pendiente · A ×' + envDe({ prompt_imagen: PA }, false) + ' B ×' + envDe({ prompt_imagen: PB }, false);
  },
  // (0.6.1 F2a, R2 media) `--pieza c1` sin `reemplazar` saltaba toda traba: lo de c6 (rechazo, dudoso, envío sin terminar) queda fuera de ITEMS
  // (hayDudoso/gruposActivos no lo ven) y c1 salía en el proyecto de c6. Ahora: misma traba que el `reemplazar` (cola y ajustes --pieza → empezar).
  async 'rechazoadv-pieza-otra'() {
    const PA = 'Mujer argentina de 45 años en su cocina, frasco sobre la mesada.';
    const PB = 'Hombre argentino de 50 años en su patio, gotero sobre la mesa.';
    const cola = { tanda: 'H29', piezas: { c6: {}, c1: {} }, items: [
      { id: 'c6-IMG-A', pieza: 'c6', carpeta: 'c6', tipo: 'imagen', prompt_imagen: PA },
      { id: 'c1-IMG-B', pieza: 'c1', carpeta: 'c1', tipo: 'imagen', prompt_imagen: PB }] };
    FAV.add(PB);
    let r = await puente('cargar_cola', { cola, pieza: 'c6' });
    chequeo(r && r.ok, 'cargar_cola c6: ' + JSON.stringify(r));
    FLOW.alEnviar = (g, info) => (info.prompt === PA ? { rechazo: true } : null);
    await panel('empezar');
    await hasta(() => prog('c6-IMG-A').rechazo && !CF.corriendo(run()), 90e3, 'A (c6) rechazado y la corrida terminada');
    FLOW.alEnviar = null;
    // 1) cargar_cola --pieza c1 (sin reemplazar) desde el puente: negado, y el filtro NO cambia
    r = await puente('cargar_cola', { cola, pieza: 'c1' });
    chequeo(r && !r.ok && /otra pieza/.test(r.error || '') && /panel/.test(r.error || '') && /c6-IMG-A: rechazado/.test(r.error || ''), 'cargar_cola --pieza c1 con un rechazado de c6 debía negarse: ' + JSON.stringify(r));
    chequeo((store.cfg || {}).filtroPieza === 'c6', 'el filtro cambió pese al rechazo: ' + JSON.stringify((store.cfg || {}).filtroPieza));
    chequeo(prog('c6-IMG-A').rechazo, 'el rechazo de c6 se perdió');
    // 2) por `ajustes --pieza c1` (otro camino al mismo filtro) el Empezar del PUENTE sigue frenado
    r = await puente('ajustes', { pieza: 'c1' });
    chequeo(r && r.ok && store.cfg.filtroPieza === 'c1', 'ajustes pieza: ' + JSON.stringify(r));
    r = await puente('empezar');
    await esperar(3000);
    chequeo(r && !r.ok && /otra pieza/.test(r.error || '') && /panel/.test(r.error || ''), 'empezar del puente con un rechazado de c6 debía frenarse: ' + JSON.stringify(r));
    chequeo(envDe({ prompt_imagen: PB }, false) === 0, 'c1 salió pese al rechazado de c6: envíos ' + envDe({ prompt_imagen: PB }, false));
    // 3) Leandro, desde el panel (mirando Flow), sí puede pasar a c1
    r = await panel('empezar');
    chequeo(r && r.ok, 'el panel debía poder empezar c1: ' + JSON.stringify(r));
    await hasta(() => envDe({ prompt_imagen: PB }, false) >= 1, 60e3, 'c1 sale desde el panel');
    await hasta(() => estado() === 'terminado', 60e3, 'terminado c1');
    chequeo(prog('c6-IMG-A').rechazo, 'el panel borró el rechazo de c6');
    return 'puente negado (cola y ajustes→empezar) · panel libre · B ×' + envDe({ prompt_imagen: PB }, false);
  },
  // aviso pieza/proyecto: c6 ya salió en este proyecto y la pestaña sigue ahí → `cola --pieza c1` lo dice; el Empezar lo anota en el registro
  async 'rechazoadv-pieza-aviso'() {
    const PA = 'Mujer argentina de 45 años en su cocina, frasco sobre la mesada.';
    const PB = 'Hombre argentino de 50 años en su patio, gotero sobre la mesa.';
    const cola = { tanda: 'H29', piezas: { c6: {}, c1: {} }, items: [
      { id: 'c6-IMG-A', pieza: 'c6', carpeta: 'c6', tipo: 'imagen', prompt_imagen: PA },
      { id: 'c1-IMG-B', pieza: 'c1', carpeta: 'c1', tipo: 'imagen', prompt_imagen: PB }] };
    FAV.add(PA); FAV.add(PB);
    let r = await puente('cargar_cola', { cola, pieza: 'c6' });
    chequeo(r && r.ok && !r.aviso, 'la 1.ª carga no debía avisar: ' + JSON.stringify(r));
    await panel('empezar');
    await hasta(() => estado() === 'terminado' && prog('c6-IMG-A').estado === 'hecho', 90e3, 'c6 hecho');
    r = await puente('cargar_cola', { cola, pieza: 'c1' });
    chequeo(r && r.ok && /MISMO proyecto/.test(r.aviso || '') && /c6/.test(r.aviso || '') && /c1/.test(r.aviso || ''), 'cargar_cola --pieza c1 debía avisar pieza/proyecto: ' + JSON.stringify(r));
    r = await panel('empezar');
    chequeo(r && r.ok, 'empezar c1: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado' && prog('c1-IMG-B').estado === 'hecho', 90e3, 'c1 hecho');
    chequeo((store.log || []).some((l) => /⚠ c1 va a salir en el MISMO proyecto de Flow donde ya salió c6/.test(l)), 'sin el aviso en el registro: ' + (store.log || []).slice(0, 8).join(' | ').slice(0, 300));
    // con `reemplazar` no hay aviso (corrida y proyecto nuevos)
    r = await puente('cargar_cola', { cola, pieza: 'c1', reemplazar: true });
    chequeo(r && r.ok && !r.aviso, 'con reemplazar no debía avisar: ' + JSON.stringify(r));
    return 'aviso en la carga y en el registro · sin aviso con reemplazar';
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
