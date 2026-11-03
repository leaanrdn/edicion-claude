// ---------------- escenarios ADVERSARIALES del verificador del grupo «dudoso» (26-10): dudosoadv-*. Escenario en FALLA = problema reproducible.
const D = { MAD1: 'c9-MAD1', VID: 'c9-A01', MAD2: 'c9-MAD2', DER2: 'c9-DER2' };
const colaDeriv = () => ({ tanda: 'H99', piezas: { c9: {} }, items: [
  { id: D.MAD1, pieza: 'c9', carpeta: 'c9', tipo: 'imagen', prompt_imagen: 'Mujer argentina de 45 años en su cocina, frasco de vidrio sobre la mesada, luz de mañana.' },
  { id: D.VID, pieza: 'c9', carpeta: 'c9', tipo: 'video_aroll', depende_de: [D.MAD1], prompt_video: '[UGC, FEMALE, 45, ARGENTINIAN.] Toma 1 en la cocina. Audioline: "Frase 1 de la pieza c9, distinta."' },
  { id: D.MAD2, pieza: 'c9', carpeta: 'c9', tipo: 'imagen', prompt_imagen: 'Hombre mayor en un sillón de cuero con los ojos cerrados, gesto de molestia por un zumbido.' },
  { id: D.DER2, pieza: 'c9', carpeta: 'c9', tipo: 'imagen', derivada_de: D.MAD2, prompt_imagen: 'El mismo hombre mayor sonriendo aliviado en su sillón, luz cálida de la tarde.' },
] });

const E = {
  async 'dudosoadv-sinclic-img'() {   // H13 en una IMAGEN: recarga entre «g_img sin clic» y el clic → al seguir vuelve a la cola y sale UNA vez
    await cargar({ broll: 2, aLaVez: 1 });
    const its = items();
    const im = its.filter((i) => i.prompt_imagen);
    let recargo = false;
    $('[aria-label="Iniciar generación"]').addEventListener('mousemove', (e) => {
      const g = prog(im[0].id).g_img;
      if (!e.__cdp || recargo || !g || g.clic) return;
      recargo = true;
      NOTAS.push(seg() + ' RECARGA justo antes del clic de ' + im[0].id);
      recargar().catch(() => {});
    });
    await panel('empezar');
    await hasta(() => recargo, 90e3, 'la recarga justo antes del clic de la 1.ª imagen');
    if (!recargo) return '';
    await hasta(() => estado() === 'pausa', 15e3, 'pausa tras recargar');
    chequeo(ENVIOS.length === 0, 'salió algo antes de seguir: ' + ENVIOS.length);
    const r = await panel('seguir');
    chequeo(r && r.ok, 'seguir: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(its.every((i) => prog(i.id).estado === 'hecho'), 'estados: ' + its.map((i) => prog(i.id).estado).join(','));
    chequeo(im.every((i) => envDe(i, false) === 1), 'imágenes enviadas: ' + im.map((i) => envDe(i, false)).join(','));
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · ' + its.map((i) => prog(i.id).estado).join(',');
  },
  async 'dudosoadv-sinclic-broll'() {   // H13 en el VIDEO de un b-roll (con imagen elegida): vuelve a la cola con su elegida y sale UNA vez
    await cargar({ broll: 1, aLaVez: 1 });
    const its = items();
    const vid = its.find((i) => i.tipo === 'video_broll');
    let recargo = false;
    $('[aria-label="Iniciar generación"]').addEventListener('mousemove', (e) => {
      const g = prog(vid.id).g_vid;
      if (!e.__cdp || recargo || !g || g.clic) return;
      recargo = true;
      NOTAS.push(seg() + ' RECARGA justo antes del clic de ' + vid.id);
      recargar().catch(() => {});
    });
    await panel('empezar');
    await hasta(() => recargo, 120e3, 'la recarga justo antes del clic del video');
    if (!recargo) return '';
    await hasta(() => estado() === 'pausa', 15e3, 'pausa tras recargar');
    const e0 = ENVIOS.length;
    const r = await panel('seguir');
    chequeo(r && r.ok, 'seguir: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(its.every((i) => prog(i.id).estado === 'hecho'), 'estados: ' + its.map((i) => prog(i.id).estado).join(',') + ' ' + its.map((i) => prog(i.id).error || '').join('|'));
    chequeo(envDe(vid, true) === 1 && ENVIOS.length === e0 + 1, 'video enviado ×' + envDe(vid, true) + ' · envíos nuevos ' + (ENVIOS.length - e0));
    chequeo(!!prog(vid.id).elegida, 'perdió su imagen elegida');
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · ' + its.map((i) => prog(i.id).estado).join(',');
  },
  async 'dudosoadv-3vuelo'() {   // H2 con a_la_vez 3: el envío 1 vuela, el 2 queda dudoso → el 3 NO sale; lo 1.º se baja igual; saltear el 2 → sale el 3
    await cargar({ ugc: 3, aLaVez: 3 });
    FLOW.alEnviar = (g) => (g === 1 ? { dura: 25000 } : g === 2 ? { marcadores: 'nunca' } : null);
    const [u1, u2, u3] = items();
    await panel('empezar');
    await hasta(() => prog(u2.id).estado === 'dudoso', 60e3, 'el 2 dudoso');
    await puente('seguir');
    await esperar(12000);
    chequeo(envDe(u3, true) === 0 && ENVIOS.length === 2, 'con un dudoso salió el 3: envíos ' + ENVIOS.length);
    await hasta(() => prog(u1.id).estado === 'hecho', 60e3, 'u1 hecho con el dudoso en pie');
    chequeo(ENVIOS.length === 2, 'después de bajar el 1 salió algo: ' + ENVIOS.length);
    chequeo(estado() !== 'terminado', 'terminó con un dudoso');
    const r = await panel('alternar', { item: u2.id });
    chequeo(r && r.ok, 'alternar: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(envDe(u3, true) === 1 && ENVIOS.length === 3, 'envíos ' + ENVIOS.length);
    return 'envíos ' + ENVIOS.length + ' · ' + [u1, u2, u3].map((i) => prog(i.id).estado).join(',');
  },
  async 'dudosoadv-reenviar'() {   // un dudoso se REENVÍA con 2 toques: no deja hayDudoso colgado y sale una vez más
    await cargar({ ugc: 2, aLaVez: 1 });
    FLOW.alEnviar = (g) => (g === 1 ? { marcadores: 'nunca' } : null);
    const [u1, u2] = items();
    await panel('empezar');
    await hasta(() => prog(u1.id).estado === 'dudoso' && estado() === 'pausa', 60e3, 'u1 dudoso + pausa');
    await puente('seguir');
    await esperar(3000);
    let r = await panel('alternar', { item: u1.id });
    chequeo(r && r.ok && r.estado === 'saltear', '1.er toque: ' + JSON.stringify(r));
    r = await panel('alternar', { item: u1.id });
    chequeo(r && r.ok && (!r.estado || r.estado === 'pendiente'), '2.º toque: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(prog(u1.id).estado === 'hecho' && prog(u2.id).estado === 'hecho', 'estados ' + prog(u1.id).estado + ',' + prog(u2.id).estado);
    chequeo(envDe(u1, true) === 2 && envDe(u2, true) === 1, 'envíos u1 ×' + envDe(u1, true) + ' u2 ×' + envDe(u2, true));
    return 'envíos ' + ENVIOS.length;
  },
  async 'dudosoadv-dudoso-recarga'() {   // H2 + arranque: video dudoso POR RECARGA (clic hecho, sin llegada) + derivada habilitada → la derivada NO sale tras empezar
    let r = await puente('cargar_cola', { cola: colaDeriv(), reemplazar: true });
    chequeo(r && r.ok, 'cargar_cola');
    await CF.ajustarCfg(S, { a_la_vez: 3 });
    const its = items();
    const de = (id) => its.find((i) => i.id === id);
    FAV.add(de(D.DER2).prompt_imagen);
    let rec = false;
    FLOW.alEnviar = (g, info) => (info.video ? { marcadores: 'nunca', alClic: () => { if (!rec) { rec = true; setTimeout(() => recargar().catch(() => {}), 300); } } } : null);
    r = await puente('empezar');
    chequeo(r && r.ok, 'empezar');
    await hasta(() => ((store.opciones || {}).items || []).length === 2, 90e3, 'madres esperan elección');
    r = await panel('elegir', { item: D.MAD1, n: 1 });
    await hasta(() => rec, 60e3, 'recarga tras el clic del video');
    await esperar(2500);
    r = await panel('empezar');
    chequeo(r && r.ok, 'empezar tras recargar: ' + JSON.stringify(r));
    await hasta(() => prog(D.VID).estado === 'dudoso', 30e3, 'video dudoso por recarga');
    r = await panel('elegir', { item: D.MAD2, n: 1 });
    await hasta(() => !!prog(D.MAD2).elegida, 30e3, 'MAD2 elegida');
    const n0 = ENVIOS.length;
    await esperar(9000);
    chequeo(ENVIOS.length === n0 && envDe(de(D.DER2), false) === 0, 'salió un envío con el video dudoso tras recarga: ' + (ENVIOS.length - n0));
    r = await panel('alternar', { item: D.VID });
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(envDe(de(D.DER2), false) === 1, D.DER2 + ' ×' + envDe(de(D.DER2), false));
    return 'envíos ' + ENVIOS.length;
  },
  async 'dudosoadv-seq-2'() {   // H16: 2 rechazos, reintentar los dos, recarga → ningún seq repetido ni rechazada+lista
    await cargar({ ugc: 3, aLaVez: 1 });
    FLOW.alEnviar = (g) => (g === 2 || g === 3 ? { rechazo: true } : null);
    const [, u2, u3] = items();
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado con 2 rechazos');
    FLOW.alEnviar = null;
    let r = await panel('reintentar', { items: [u2.id, u3.id] });
    chequeo(r && r.ok, 'reintentar ' + JSON.stringify(r));
    await recargar();
    r = await panel('empezar');
    chequeo(r && r.ok, 'empezar: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado' && prog(u2.id).estado === 'hecho' && prog(u3.id).estado === 'hecho', 200e3, 'reenviados');
    const vent = run().ventana || [];
    chequeo(!vent.some((x) => x.rechazo && x.listo), 'rechazada y lista a la vez: ' + JSON.stringify(vent));
    chequeo(new Set(vent.map((x) => x.seq)).size === vent.length, 'seq repetidos: ' + vent.map((x) => x.seq).join(','));
    const s2 = (prog(u2.id).g_vid || {}).seq;
    const s3 = (prog(u3.id).g_vid || {}).seq;
    chequeo(s2 && s3 && s2 !== s3 && ![2, 3].includes(s2) && ![2, 3].includes(s3), 'seq reenvíos ' + s2 + ',' + s3);
    return 'ventana ' + vent.map((x) => x.seq + (x.rechazo ? 'R' : '') + (x.listo ? 'L' : '')).join(' ');
  },
  async 'dudosoadv-churn'() {   // medida (no falla): cuántas veces mira el vigía con un elemento cuyo style cambia cada 30 ms (barra de progreso)
    SELJ.tiempos.poll_s = 5;
    await recargar();
    await cargar({ ugc: 2, aLaVez: 1 });
    FLOW.alEnviar = (g) => (g === 1 ? { dura: 60000 } : null);
    const [u1] = items();
    const barra = d.createElement('div');
    d.body.appendChild(barra);
    await panel('empezar');
    await hasta(() => (store.log || []).some((l) => l.includes('Video enviado · ' + u1.id)), 60e3, 'envío 1');
    await esperar(1500);
    let n = 0;
    const orig = W.getComputedStyle;
    W.getComputedStyle = function (...a) { n++; return orig.apply(this, a); };
    const tm = setInterval(() => { barra.style.width = (Math.random() * 100) + '%'; }, 30);
    await esperar(4000);
    clearInterval(tm);
    const conChurn = n;
    n = 0;
    await esperar(4000);
    W.getComputedStyle = orig;
    return 'getComputedStyle con churn en 4 s: ' + conChurn + ' · sin churn en 4 s: ' + n;
  },
  async 'dudosoadv-vigia-datastate'() {   // H10: aviso de cuenta oculto con [data-state=closed] (Radix) que pasa a open 2 s: ¿el vigía lo ve?
    SELJ.tiempos.poll_s = 5;
    await recargar();
    await cargar({ ugc: 2, aLaVez: 1 });
    FLOW.alEnviar = (g) => (g === 1 ? { dura: 60000 } : null);
    const [u1] = items();
    const st = d.createElement('style');
    st.textContent = '[data-state=closed]{display:none}';
    d.head.appendChild(st);
    const a = aviso('status', 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.', { attrs: { 'data-state': 'closed' } });
    await panel('empezar');
    await hasta(() => (store.log || []).some((l) => l.includes('Video enviado · ' + u1.id)), 60e3, 'envío 1');
    await esperar(2500);
    const t0 = Date.now();
    a.el.setAttribute('data-state', 'open');
    setTimeout(() => a.el.setAttribute('data-state', 'closed'), 2000);
    const visto = await hasta(() => store.frenoCuenta, 4000, 'freno de cuenta con data-state');
    return visto ? 'freno a los ' + (Date.now() - t0) + ' ms' : 'sin freno (data-state)';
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
