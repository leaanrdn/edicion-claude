
// ---------------- escenarios del grupo «dudoso» (26-10, arreglo de la revisión v2c): H2 · H10 · H13 · H16. Prefijo «dudoso-».
// Escenario en FALLA = el hallazgo sigue abierto. «dudoso-cruce» del revisor quedó obsoleto (v2d ya frena los videos con una
// imagen dudosa y su espera «B enviado» no ocurre nunca): lo reemplaza «dudoso-cruce-v2d».
const D = { MAD1: 'c9-MAD1', VID: 'c9-A01', MAD2: 'c9-MAD2', DER2: 'c9-DER2' };
// una madre (MAD1) con un a-roll que depende de ella, y otra madre (MAD2) con una derivada (DER2) que sale cuando Leandro la elige
const colaDeriv = () => ({ tanda: 'H99', piezas: { c9: {} }, items: [
  { id: D.MAD1, pieza: 'c9', carpeta: 'c9', tipo: 'imagen', prompt_imagen: 'Mujer argentina de 45 años en su cocina, frasco de vidrio sobre la mesada, luz de mañana.' },
  { id: D.VID, pieza: 'c9', carpeta: 'c9', tipo: 'video_aroll', depende_de: [D.MAD1], prompt_video: '[UGC, FEMALE, 45, ARGENTINIAN.] Toma 1 en la cocina. Audioline: "Frase 1 de la pieza c9, distinta."' },
  { id: D.MAD2, pieza: 'c9', carpeta: 'c9', tipo: 'imagen', prompt_imagen: 'Hombre mayor en un sillón de cuero con los ojos cerrados, gesto de molestia por un zumbido.' },
  { id: D.DER2, pieza: 'c9', carpeta: 'c9', tipo: 'imagen', derivada_de: D.MAD2, prompt_imagen: 'El mismo hombre mayor sonriendo aliviado en su sillón, luz cálida de la tarde.' },
] });
// MAD1 elegida → su a-roll sale y queda DUDOSO (sus marcadores no llegan: «nunca» o «manual») → el puente sigue → Leandro elige
// MAD2 (DER2 ya podría salir) → 9 s: con el video dudoso no puede salir NADA (los marcadores «NN %» no dicen su tipo)
async function derivDudoso(marc) {
  let r = await puente('cargar_cola', { cola: colaDeriv(), reemplazar: true });
  chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
  await CF.ajustarCfg(S, { a_la_vez: 3 });
  const its = items();
  const de = (id) => its.find((i) => i.id === id);
  FAV.add(de(D.DER2).prompt_imagen);   // la derivada llega con ❤; las dos madres las elige Leandro con el número
  FLOW.alEnviar = (g, info) => (info.video ? { marcadores: marc } : null);
  r = await puente('empezar');
  chequeo(r && r.ok, 'empezar del puente: ' + JSON.stringify(r));
  await hasta(() => ((store.opciones || {}).items || []).length === 2, 90e3, 'las 2 madres esperan elección');
  r = await panel('elegir', { item: D.MAD1, n: 1 });
  chequeo(r && r.ok, 'elegir ' + D.MAD1 + ': ' + JSON.stringify(r));
  await hasta(() => prog(D.VID).estado === 'dudoso' && estado() === 'pausa', 60e3, 'el a-roll dudoso + pausa');
  r = await puente('seguir');
  chequeo(r && r.ok, 'seguir del puente: ' + JSON.stringify(r));
  await hasta(() => estado() === 'espera' && /Dudoso: .*no mando envíos nuevos hasta que lo resuelvas/.test(run().msg || ''), 30e3, 'aviso «Dudoso: … no mando envíos nuevos hasta que lo resuelvas»');
  r = await panel('elegir', { item: D.MAD2, n: 1 });
  chequeo(r && r.ok, 'elegir ' + D.MAD2 + ': ' + JSON.stringify(r));
  await hasta(() => !!prog(D.MAD2).elegida, 20e3, D.MAD2 + ' elegida');
  const n0 = ENVIOS.length;
  await esperar(9000);
  chequeo(ENVIOS.length === n0 && envDe(de(D.DER2), false) === 0, 'salió un envío con un VIDEO dudoso: ' + (ENVIOS.length - n0) + ' nuevo(s) · ' + D.DER2 + ' ×' + envDe(de(D.DER2), false));
  const gv = prog(D.VID).g_vid || {};
  chequeo(prog(D.VID).estado === 'dudoso' && !gv.llegada && !gv.atrib, D.VID + ' dejó de ser dudoso sin que llegaran sus tarjetas: ' + prog(D.VID).estado + '/' + (gv.atrib || '-'));
  return { its, de, n0 };
}
function derivFinal(de, esperados) {   // cada imagen de SU ítem, DER2 hecha desde la madre elegida de MAD2, nada reenviado
  const ed = ENVIOS.find((e) => !e.video && e.prompt === de(D.DER2).prompt_imagen);
  const k2 = ((prog(D.MAD2).elegida || {}).key || '?').replace(/^m:/, '');
  chequeo(ed && ed.chips.length === 1 && ed.chips[0] === k2, D.DER2 + ' no salió de la madre elegida ' + k2 + ': ' + JSON.stringify(ed && ed.chips));
  chequeo(BAJADO.length === esperados, 'archivos ' + BAJADO.length + ' (esperaba ' + esperados + ')');
  verdadOk();
}

const E = {
  async 'dudoso-cruce-v2d'() {   // H2 (v2d): A (IMAGEN) dudoso que nunca llega + B (VIDEO) → B NO sale; Leandro saltea A → B sale y se baja sin cruces
    await cargar({ broll: 1, ugc: 1 });
    FAV.clear();
    FLOW.alEnviar = (g) => (g === 1 ? { marcadores: 'nunca' } : null);
    const [A, B] = items();
    await panel('empezar');
    await hasta(() => prog(A.id).estado === 'dudoso' && estado() === 'pausa', 40e3, 'A dudoso + pausa');
    const r = await puente('seguir');
    chequeo(r && r.ok, 'seguir del puente: ' + JSON.stringify(r));
    await esperar(10000);
    chequeo(ENVIOS.length === 1 && envDe(B, true) === 0, 'mandó con una imagen dudosa: envíos ' + ENVIOS.length + ' · B ×' + envDe(B, true));
    const gA = prog(A.id).g_img || {};
    chequeo(prog(A.id).estado === 'dudoso' && !gA.llegada && !gA.atrib, A.id + ' dejó de ser dudoso sin que llegaran sus tarjetas: ' + prog(A.id).estado + '/' + (gA.atrib || '-'));
    chequeo(estado() === 'espera' && /Dudoso: .*resolvelo para seguir con los videos/.test(run().msg || ''), 'estado ' + estado() + ' · ' + run().msg);
    const r2 = await panel('alternar', { item: A.id });   // Leandro: miró Flow, no salió nada → saltea (1 toque)
    chequeo(r2 && r2.ok, 'alternar del panel (saltear el dudoso): ' + JSON.stringify(r2));
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo(ENVIOS.length === 2 && envDe(B, true) === 1 && BAJADO.length === 3, 'tras saltear A: envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length);
    chequeo(['saltear', 'salteado'].includes(prog(A.id).estado) && prog(B.id).estado === 'hecho', 'A ' + prog(A.id).estado + ' · B ' + prog(B.id).estado);
    verdadOk();
    return 'A ' + prog(A.id).estado + ' · B ' + prog(B.id).estado + ' · envíos ' + ENVIOS.length;
  },
  async 'dudoso-video-deriv'() {   // H2: un VIDEO dudoso (no llegan sus marcadores) + una imagen derivada ya habilitada → la derivada NO sale; Leandro saltea el video → sale
    const { de } = await derivDudoso('nunca');
    const r = await panel('alternar', { item: D.VID });   // Leandro: miró Flow, no salió nada → saltea (1 toque)
    chequeo(r && r.ok, 'alternar del panel (saltear el dudoso): ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(ENVIOS.length === 4 && envDe(de(D.DER2), false) === 1, 'tras saltear el video: envíos ' + ENVIOS.length + ' · ' + D.DER2 + ' ×' + envDe(de(D.DER2), false));
    chequeo(['saltear', 'salteado'].includes(prog(D.VID).estado), D.VID + ' ' + prog(D.VID).estado);
    for (const id of [D.MAD1, D.MAD2, D.DER2]) chequeo(prog(id).estado === 'hecho', id + ': ' + prog(id).estado + ' ' + (prog(id).error || ''));
    derivFinal(de, 3);   // 3 imágenes elegidas
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length + ' · ' + D.VID + ' ' + prog(D.VID).estado;
  },
  async 'dudoso-video-llega'() {   // H2: igual, pero los marcadores del VIDEO llegan tarde → se identifican (nunca por tiempo) y recién entonces sale la derivada
    const { de } = await derivDudoso('manual');
    GENS.get(ENVIOS.find((e) => e.video).g).poner();   // por fin aparecen sus tarjetas
    await hasta(() => (prog(D.VID).g_vid || {}).llegada, 30e3, 'el video dudoso se identificó');
    await hasta(() => envDe(de(D.DER2), false) === 1, 40e3, D.DER2 + ' sale cuando el video ya no es dudoso');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(/tarde/.test((prog(D.VID).g_vid || {}).atrib || ''), D.VID + ': atribución ' + (prog(D.VID).g_vid || {}).atrib);
    for (const id of Object.values(D)) chequeo(prog(id).estado === 'hecho', id + ': ' + prog(id).estado + ' ' + (prog(id).error || ''));
    chequeo(ENVIOS.length === 4, 'envíos ' + ENVIOS.length);
    derivFinal(de, 6);   // 3 imágenes elegidas + 3 variantes del video
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length + ' · ' + D.VID + ' ' + (prog(D.VID).g_vid || {}).atrib;
  },
  'dudoso-vigia-attr': () => vigiaAtributo('hidden'),
  'dudoso-vigia-estilo': () => vigiaAtributo('style'),
  'dudoso-vigia-clase': () => vigiaAtributo('class'),
  async 'dudoso-sin-clic'() {   // H13: la pestaña se recarga ENTRE «g sin clic» y el clic → al seguir el ítem vuelve a la cola (no queda «en curso» y la lista no termina sin él)
    await cargar({ ugc: 3, aLaVez: 1 });
    const [, u2] = items();
    let recargo = false;
    $('[aria-label="Iniciar generación"]').addEventListener('mousemove', (e) => {
      const g = prog(u2.id).g_vid;
      if (!e.__cdp || recargo || !g || g.clic) return;   // el mouse llega al botón con el envío anotado y SIN su clic
      recargo = true;
      NOTAS.push(seg() + ' RECARGA justo antes del clic de ' + u2.id);
      recargar().catch(() => {});
    });
    await panel('empezar');
    await hasta(() => recargo, 90e3, 'la recarga justo antes del clic del envío 2');
    if (!recargo) return '';
    await hasta(() => estado() === 'pausa', 15e3, 'en pausa tras recargar');
    const g0 = prog(u2.id).g_vid || {};
    chequeo(prog(u2.id).estado === 'en curso' && g0.seq && !g0.clic, 'precondición: ' + u2.id + ' debía quedar «en curso» con su envío anotado y sin clic: ' + prog(u2.id).estado + ' ' + JSON.stringify({ seq: g0.seq, clic: g0.clic }));
    chequeo(ENVIOS.length === 1, 'envíos antes de seguir ' + ENVIOS.length);
    const r = await panel('seguir');
    chequeo(r && r.ok, 'seguir: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    const its = items();
    chequeo(ENVIOS.length === 3 && its.every((i) => envDe(i, true) === 1), 'envíos ' + ENVIOS.length + ' (uno por ítem): ' + its.map((i) => envDe(i, true)).join(','));
    chequeo(its.every((i) => prog(i.id).estado === 'hecho'), 'estados: ' + its.map((i) => prog(i.id).estado).join(','));
    chequeo((store.log || []).some((l) => /antes del clic/.test(l)), 'no anotó que volvía a la cola');
    chequeo(BAJADO.length === 9, 'archivos ' + BAJADO.length + ' (9)');
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · estados ' + its.map((i) => prog(i.id).estado).join(',');
  },
  async 'dudoso-seq'() {   // H16: rechazo del último envío + reintentar + recarga → el reenvío NO repite el seq de la ventana (si no, un ítem queda «rechazado» y «listo»)
    await cargar({ ugc: 2, aLaVez: 1 });
    FLOW.alEnviar = (g) => (g === 2 ? { rechazo: true } : null);
    const [u1, u2] = items();
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 120e3, 'terminado (el 2.º rechazado)');
    chequeo(prog(u2.id).rechazo, u2.id + ' no quedó rechazado');
    const v0 = run().ventana || [];
    chequeo(v0.length === 2 && v0.some((x) => x.id === u2.id && x.rechazo), 'precondición: ventana ' + JSON.stringify(v0));
    FLOW.alEnviar = null;
    let r = await panel('reintentar', { items: [u2.id] });
    chequeo(r && r.ok && (r.reintentar || []).includes(u2.id), 'reintentar del panel: ' + JSON.stringify(r));
    await recargar();
    r = await panel('empezar');
    chequeo(r && r.ok, 'empezar tras recargar: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado' && prog(u2.id).estado === 'hecho', 150e3, u2.id + ' reenviado y hecho');
    const vent = run().ventana || [];
    const g2 = prog(u2.id).g_vid || {};
    chequeo(!vent.some((x) => x.rechazo && x.listo), 'una entrada de la ventana quedó RECHAZADA y LISTA a la vez (seq repetido): ' + JSON.stringify(vent));
    chequeo(new Set(vent.map((x) => x.seq)).size === vent.length, 'seq repetidos en la ventana: ' + vent.map((x) => x.seq).join(','));
    chequeo(g2.seq && !vent.some((x) => x.seq === g2.seq && x.rechazo), 'el reenvío de ' + u2.id + ' usó el seq ' + g2.seq + ' de su rechazo anterior');
    chequeo(ENVIOS.length === 3 && envDe(u2, true) === 2 && envDe(u1, true) === 1, 'envíos ' + ENVIOS.length + ' · ' + u2.id + ' ×' + envDe(u2, true));
    chequeo(BAJADO.length === 6, 'archivos ' + BAJADO.length + ' (6)');
    return 'ventana ' + JSON.stringify(vent.map((x) => [x.seq, x.rechazo ? 'R' : '', x.listo ? 'L' : ''].join(''))) + ' · seq del reenvío ' + g2.seq;
  },
};
// H10: un aviso de CUENTA ya renderizado pero oculto (atributo `hidden`, `style` o una clase) se MUESTRA 2 s mientras el bucle duerme
// sus 5 s: sin nodos nuevos ni texto nuevo, sólo cambia un atributo. El vigía tiene que verlo ya (<1,5 s); sin mirar atributos
// el aviso se iba antes del próximo vistazo y nadie lo veía.
async function vigiaAtributo(modo) {
  SELJ.tiempos.poll_s = 5;
  await recargar();   // la instancia nueva lee poll_s = 5
  await cargar({ ugc: 2, aLaVez: 1 });
  FLOW.alEnviar = (g) => (g === 1 ? { dura: 60000 } : null);   // el envío 1 sigue generando: el bucle sólo duerme
  const [u1] = items();
  if (modo === 'class') { const st = d.createElement('style'); st.textContent = '.maq-off{display:none}'; d.head.appendChild(st); }
  const OCULTO = { hidden: { hidden: '' }, style: { style: 'display:none' }, class: { class: 'maq-off' } }[modo];
  const a = aviso('status', 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.', { attrs: OCULTO });
  const mostrar = () => { if (modo === 'hidden') a.el.removeAttribute('hidden'); else if (modo === 'style') a.el.style.display = ''; else a.el.classList.remove('maq-off'); };
  const ocultar = () => { if (modo === 'hidden') a.el.setAttribute('hidden', ''); else if (modo === 'style') a.el.style.display = 'none'; else a.el.classList.add('maq-off'); };
  await panel('empezar');
  await hasta(() => (store.log || []).some((l) => l.includes('Video enviado · ' + u1.id)), 60e3, 'el envío 1 anotado');
  await esperar(2500);   // el bucle ya duerme (5 s por vuelta): sólo el vigía puede ver lo que pase ahora
  const a2 = { ...a, nClic: CLICS.length, nEnvio: ENVIOS.length, nBajado: BAJADO.length };
  const t0 = Date.now();
  mostrar();
  NOTAS.push(seg() + ' AVISO mostrado (' + modo + ')');
  setTimeout(ocultar, 2000);
  const visto = await hasta(() => store.frenoCuenta, 4000, 'freno de cuenta con el aviso mostrándose (' + modo + ')');
  const dt = Date.now() - t0;
  if (!visto) return 'sin freno (' + modo + ')';
  chequeo(dt < 1500, 'el freno tardó ' + dt + ' ms en ver el aviso (' + modo + ')');
  await frenoDeCuenta(a2, 'aviso por atributo (' + modo + ')');
  return 'freno a los ' + dt + ' ms (' + modo + ')';
}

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
