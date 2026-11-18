// ---------------- escenarios F2b (28-10, cola-flow 0.6.1 · revisión R2 «dudoso: alternar y mirada»): tres hallazgos de la revisión
// 0.4.0 → 0.6.1 sobre lo que el PUENTE (Claude) puede hacer con un dudoso o con un «listo en Flow»:
//   1. `alternar` ×2 de un ítem AMBIGUO/parado con el clic hecho y sin llegada (el caso «No sé de cuál envío son 6 tarjetas»)
//      lo reenviaba sin mirar Flow (dudosoG daba null si p.ambiguo → el 1.er toque no guardaba exDudoso) → ahora el 2.º se
//      rechaza («fue DUDOSO … reintentar») como con cualquier dudoso, y `reintentar` mira Flow antes de reenviar.
//   2. la MIRADA del dudoso usa el mismo detector que no vio las tarjetas: si es ciego (la grilla ya no se lee, o un nodo de
//      antes ahora muestra otra cosa) NO puede decir «no salió nada» → «no sé»; con la grilla bien leída sigue reenviando.
//   3. `alternar` del PUENTE sobre un «listo en Flow» (hecho + en_flow, nada en disco) borraba el único registro y volvía a
//      generar → se rechaza (lo hace Leandro desde el panel, que confirma, o `reintentar --todo`).
// Misma forma que escenarios_v2j.js sobre el MISMO arnés (arnes_v2c.js). Se corren con maqueta_f2b.js. FALLA = hallazgo abierto.
Object.assign(V2J, { limite_nada_s: 4, vistazo_frenado_s: 1 });
BAJAR_EN_ARRANQUE = 'no';   // «bajar videos» APAGADO (0.7.1: viene prendido; acá se apaga explícita): los videos quedan «listos en Flow»
const logTiene = (re) => (store.log || []).some((l) => re.test(l));
// A (b-roll: su IMAGEN) dudosa con «marc» y B (UGC: un video) frenado por ella; la corrida en «espera» (= v2m en escenarios_v2j.js)
async function dudosoEnEspera(marc, sinFav) {
  await cargar({ broll: 1, ugc: 1 });
  if (sinFav) FAV.clear();
  FLOW.alEnviar = (g) => (g === 1 ? { marcadores: marc } : null);
  const [A, B] = items();
  await panel('empezar');
  await hasta(() => prog(A.id).estado === 'dudoso' && estado() === 'pausa', 40e3, 'A dudoso + pausa');
  const r = await puente('seguir');
  chequeo(r && r.ok, 'seguir del puente: ' + JSON.stringify(r));
  await hasta(() => estado() === 'espera' && /Dudoso: /.test(run().msg || ''), 30e3, '«espera» por el dudoso');
  chequeo(envDe(B, true) === 0, 'B salió con una imagen dudosa');
  return [A, B];
}

const E = {
  // ---- 1. alternar ×2 de un AMBIGUO con el clic hecho y sin llegada
  async 'f2b-alternar-ambiguo'() {
    await cargar({ ugc: 2 });
    const [A, B] = items();
    const g = { tipo: 'video', n: 3, pedidas: 3, seq: 1, t0: Date.now(), llegada: false, completo: false, clic: CF.hora(), clicMs: Date.now() - 120e3, snapKeys: [] };
    store.prog = { [A.id]: { estado: 'parado', ambiguo: true, error: 'atribución dudosa: bajalo a mano o tocá para reenviar', g_vid: g, fase: 'vid_enviada' } };
    await esperar(300);
    const r1 = await puente('alternar', { item: A.id });
    chequeo(r1 && r1.ok && r1.estado === 'saltear', '1.er alternar del puente sobre el ambiguo (saltear): ' + JSON.stringify(r1));
    chequeo(!!((prog(A.id).exDudoso || {}).g || {}).clic, 'el salteado no guardó su envío dudoso (exDudoso): ' + JSON.stringify(prog(A.id)).slice(0, 200));
    const r2 = await puente('alternar', { item: A.id });   // el 2.º toque (salteado → pendiente = REENVÍO) sin mirar Flow: NO
    chequeo(r2 && !r2.ok && /fue DUDOSO/.test(r2.error || ''), '2.º alternar del puente sobre el ex ambiguo lo volvió a pendiente (REENVÍO sin mirar): ' + JSON.stringify(r2));
    chequeo(['saltear', 'salteado'].includes(prog(A.id).estado), 'el ex ambiguo no quedó salteado: ' + prog(A.id).estado);
    const r3 = await puente('reintentar', { items: [A.id] });   // reintentar mira Flow: sin sus tarjetas en memoria → «no sé»
    chequeo(r3 && !r3.ok && /no sé/.test(r3.error || '') && ['saltear', 'salteado'].includes(prog(A.id).estado), 'reintentar del puente sobre el ex ambiguo: ' + JSON.stringify(r3).slice(0, 300));
    await esperar(1500);
    chequeo(ENVIOS.length === 0, 'se mandó algo sin mirar Flow: ' + ENVIOS.length + ' envío(s) · B ' + prog(B.id).estado);
    return 'alternar ' + JSON.stringify([r1 && r1.ok, r2 && r2.ok, r3 && r3.ok]) + ' · estado ' + prog(A.id).estado + ' · envíos ' + ENVIOS.length;
  },
  // ---- 2. la mirada con un detector CIEGO no dice «no salió nada»
  async 'f2b-mirada-ciega'() {   // A dudoso; ya pasó el minuto; la grilla deja de leerse (selector roto / scroll): «no sé» · con la grilla bien leída: «no salió nada» → reenvío
    const [A, B] = await dudosoEnEspera('nunca', false);
    RELOJ.off += 2 * 60e3;
    const previas = [...d.querySelectorAll('#grilla > .tile')];
    previas.forEach((t) => t.remove());   // tiles() ya no ve ninguna de las tarjetas que había al enviar (grilla ilegible / scroll)
    let r = await puente('reintentar', { items: [A.id] });
    chequeo(r && !r.ok && /no sé/.test(r.error || '') && prog(A.id).estado === 'dudoso', 'reintentar con la grilla ilegible: ' + JSON.stringify(r).slice(0, 300));
    await esperar(1500);
    chequeo(envDe(A, false) === 1, 'reenvió con el detector ciego: A ×' + envDe(A, false));
    previas.slice().reverse().forEach((t) => $('#grilla').prepend(t));   // la grilla vuelve a leerse (mismos nodos)
    r = await puente('reintentar', { items: [A.id] });
    chequeo(r && r.ok && (r.reintentar || []).includes(A.id) && /no salió nada/.test((r.miradas || {})[A.id] || ''), 'reintentar con la grilla bien leída: ' + JSON.stringify(r).slice(0, 300));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(envDe(A, false) === 2 && envDe(B, true) === 1, 'envíos: A img ×' + envDe(A, false) + ' (esperaba 2: el dudoso + el reenvío) · B ×' + envDe(B, true));
    return 'A img ×' + envDe(A, false) + ' · ' + String(((r || {}).miradas || {})[A.id] || '').slice(0, 70);
  },
  async 'f2b-mirada-reciclada'() {   // A dudoso; Flow recicla el nodo de una tarjeta de antes (misma celda, otro medio): ahí puede estar lo de A → «no sé»
    const [A, B] = await dudosoEnEspera('nunca', false);
    RELOJ.off += 2 * 60e3;
    const img = $('#grilla img[data-media-id="suj0"]');
    chequeo(!!img, 'condición de la prueba: la tarjeta «suj0» de antes no está');
    img.setAttribute('data-media-id', 'nuevo9');
    img.setAttribute('src', 'https://flow.google.com/asb/nuevo9=s512');
    let r = await puente('reintentar', { items: [A.id] });
    chequeo(r && !r.ok && /no sé/.test(r.error || '') && prog(A.id).estado === 'dudoso', 'reintentar con un nodo de antes mostrando otra cosa: ' + JSON.stringify(r).slice(0, 300));
    await esperar(1500);
    chequeo(envDe(A, false) === 1, 'reenvió con un nodo reciclado: A ×' + envDe(A, false));
    img.setAttribute('data-media-id', 'suj0');
    img.setAttribute('src', 'https://flow.google.com/asb/suj0=s512');
    r = await puente('reintentar', { items: [A.id] });
    chequeo(r && r.ok && (r.reintentar || []).includes(A.id) && /no salió nada/.test((r.miradas || {})[A.id] || ''), 'reintentar con la grilla como al enviar: ' + JSON.stringify(r).slice(0, 300));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(envDe(A, false) === 2 && envDe(B, true) === 1, 'envíos: A img ×' + envDe(A, false) + ' · B ×' + envDe(B, true));
    return 'A img ×' + envDe(A, false);
  },
  // ---- 3. alternar del PUENTE sobre un «listo en Flow»
  async 'f2b-alternar-en-flow'() {   // hecho + en_flow (nada en disco): el puente no lo vuelve a pendiente (borraba el único registro); el panel sí (Leandro confirma); reintentar lo conserva
    await cargar({ ugc: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    const A = items()[0];
    const ef0 = JSON.stringify(prog(A.id).en_flow || null);
    chequeo(prog(A.id).estado === 'hecho' && !!prog(A.id).en_flow && BAJADO.length === 0, 'condición de la prueba: no quedó «listo en Flow»: ' + JSON.stringify(prog(A.id)).slice(0, 200));
    const n0 = ENVIOS.length;
    const r1 = await puente('alternar', { item: A.id });
    chequeo(r1 && !r1.ok && /listo en Flow/.test(r1.error || ''), 'alternar del puente sobre un listo en Flow: ' + JSON.stringify(r1));
    chequeo(prog(A.id).estado === 'hecho' && JSON.stringify(prog(A.id).en_flow || null) === ef0 && !!(prog(A.id).g_vid || {}).completo, 'alternar del puente borró el registro de lo que está en Flow: ' + JSON.stringify(prog(A.id)).slice(0, 200));
    // (0.6.1 G2) `reintentar --todo` del puente lo generaría DE NUEVO: sin «de_nuevo» explícito (lo pide Leandro) no se toca
    const r1b = await puente('reintentar', { items: [A.id], todo: true });
    chequeo(r1b && !(r1b.reintentar || []).includes(A.id) && /--de-nuevo/.test(JSON.stringify(r1b)) && prog(A.id).estado === 'hecho' && JSON.stringify(prog(A.id).en_flow || null) === ef0,
      'reintentar --todo del puente sobre un listo en Flow (sin --de-nuevo): ' + JSON.stringify(r1b).slice(0, 200) + ' · ' + JSON.stringify(prog(A.id)).slice(0, 120));
    // (fusión G, revisión RC F1) `reintentar` SIN --todo del puente tampoco lo toca (antes «conservaba lo generado», pero uno repuesto
    // del manifiesto no tiene nada que conservar y se GENERABA DE NUEVO): está terminado; sólo `--todo --de-nuevo` si Leandro lo pide
    const r2 = await puente('reintentar', { items: [A.id] });
    chequeo(r2 && !(r2.reintentar || []).includes(A.id) && /--de-nuevo/.test(JSON.stringify(r2)) && prog(A.id).estado === 'hecho' && JSON.stringify(prog(A.id).en_flow || null) === ef0, 'reintentar (sin --todo) del puente sobre un listo en Flow: ' + JSON.stringify(r2).slice(0, 200) + ' · ' + JSON.stringify(prog(A.id)).slice(0, 160));
    await panel('empezar');
    await hasta(() => !!prog(A.id).en_flow && estado() === 'terminado', 120e3, 'de nuevo listo en Flow');
    NOTAS.push('DIAG prog ' + JSON.stringify(prog(A.id)).slice(0, 700) + ' · log ' + (store.log || []).slice(-6).join(' // '));
    chequeo(ENVIOS.length === n0, 'reintentar sin --todo generó de nuevo: ' + (ENVIOS.length - n0) + ' envío(s) de más');
    // el panel (Leandro, que confirma «vuelve a pendiente y se genera de nuevo») conserva su poder
    const r3 = await panel('alternar', { item: A.id });
    chequeo(r3 && r3.ok && r3.estado === 'pendiente', 'alternar del panel (Leandro) sobre un listo en Flow: ' + JSON.stringify(r3));
    return 'puente alternar ' + String((r1 || {}).error).slice(0, 50) + ' · reintentar ' + (r2 && r2.ok) + ' · panel ' + (r3 && r3.estado);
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
