// ---------------- escenarios F1a (28-10, cola-flow 0.6.1): revisión R1/R2 — el REENVÍO tras un LÍMITE y la llegada de tarjetas.
// Un ítem sólo vuelve a la cola por «no salió nada» si de verdad no apareció NINGUNA tarjeta; si apareció algo (terminada, tardía)
// o la tarjeta «rara» tiene hermanas generando, el envío SALIÓ: dudoso / pausa con el texto, nunca un 2.º envío del mismo prompt.
//   f1a-limite-tarjeta-terminada   (R1 alta)  la tarjeta salió y terminó entre dos vueltas: 0 «en curso» pero 3 terminadas nuevas
//   f1a-cartel-otro-tipo           (R1 media) un video lento con el cartel VIEJO de las imágenes a la vista no es «límite»
//   f1a-tarjeta-rara-hermanas      (R1 media) una tarjeta que dice «cuota» con hermanas en curso: pausa con el texto, no reenvío
//   f1a-error-hermanas-generando   (R1 media) la de ERROR de límite con hermanas en curso tampoco reencola (ya estaba cubierto)
//   f1a-tarjeta-tardia-reenvio     (R2 media) tarjetas que llegan > limite_nada_s después, ANTES del reenvío: dudoso, no 2.º envío
// Misma forma que escenarios_v2j.js sobre el MISMO arnés (arnes_v2c.js). Se corren con maqueta_f1a.js. FALLA = hallazgo abierto.
// (0.7.2 T5) sin LIM: sale limite_esperas_s / limite_cartel_s / limite_tope_s / limite_olvido_s / limite_ritmo. Un «no salió nada»
// con el aviso a la vista va a decidirLimite (cupos con algo nuestro en curso; BLOQUEO sin nada)
Object.assign(V2J, { limite_nada_s: 4, recordatorio_generando_s: 4, vistazo_frenado_s: 1 });
const sinBloqVideo = (que) => {   // (T5) ni bloqueo ni cupo de los VIDEOS (lo que antes era «un límite de videos»)
  const b = run().bloqueo;
  const cup = ((store.cuentas || {})['leannnroldan@gmail.com'] || {}).cupos || {};
  chequeo(!(b && b.tipo === 'video') && !cup.video && !(store.log || []).some((l) => /⏳ .*los videos|▦ cupos: .*video/.test(l)), que + ': ' + JSON.stringify({ bloqueo: b || null, cupos: cup }).slice(0, 250));
};
const LIM_TXT = 'Has alcanzado tu límite de uso. Inténtalo de nuevo más tarde.';
const LIM_TARJ = 'Error Has alcanzado tu límite de uso. Inténtalo de nuevo más tarde. No se te ha cobrado por esta generación.';
const logTiene = (re) => (store.log || []).some((l) => re.test(l));
const sinReencolar = (que) => {
  chequeo(!logTiene(/↻ .*vuelve a la cola/), que + ': el ítem VOLVIÓ A LA COLA (se reenvía): ' + (store.log || []).filter((l) => /↻/.test(l)).join(' | ').slice(0, 300));
  chequeo(!logTiene(/👁 .*no salió nada/), que + ': dio por «no salió nada» un envío que dejó tarjetas');
};
let toast = null;   // el aviso de límite de Flow (toast SIN role, como el real)
const ponerToast = () => { if (toast && toast.el.isConnected) toast.el.remove(); toast = aviso('', LIM_TXT); return toast; };
const sacarToast = () => { if (toast && toast.el.isConnected) toast.el.remove(); };

const E = {
  async 'f1a-limite-tarjeta-terminada'() {   // R1 alta: límite abierto + el envío de prueba; su tarjeta aparece YA terminada (sin pasar por «en curso») → dudoso, no reenvío
    await cargar({ broll: 1 });
    FLOW.alEnviar = (g, info) => (!info.video && g === 1 ? { marcadores: 'no', alClic: (G) => { ponerToast(); setTimeout(() => { G.poner(); completar(G.g); }, 3000); } } : null);
    await panel('empezar');
    const it = items()[0];
    await hasta(() => prog(it.id).estado === 'dudoso' || logTiene(/👁 .*no salió nada/), 40e3, 'dudoso (con el arreglo) o «no salió nada» (sin él)');
    await esperar(2500);
    chequeo(prog(it.id).estado === 'dudoso', 'estado de la imagen: ' + prog(it.id).estado + ' (esperaba dudoso: salieron 3 tarjetas ya terminadas)');
    chequeo(/ya terminada/.test(String(prog(it.id).error || '')), 'motivo del dudoso: ' + String(prog(it.id).error || '').slice(0, 200));
    chequeo(envDe(it) === 1, 'la imagen salió ' + envDe(it) + ' veces (1: la que dejó 3 tarjetas terminadas en Flow)');
    sinReencolar('tarjeta terminada');
    chequeo(!store.frenoCuenta, 'FRENO DE CUENTA por un límite: ' + JSON.stringify(store.frenoCuenta || null).slice(0, 200));
    return 'imagen ×' + envDe(it) + ' · estado ' + prog(it.id).estado;
  },
  // (0.7.2 T5) sin LIM no hay «cartel de un tipo»: el cartel quedó DESMENTIDO cuando la imagen salió con él a la vista (LIM_OK), y
  // un envío que se manda DESPUÉS de verlo no lo cuenta (limViejoOk) → el video lento es un dudoso, no un bloqueo de los videos
  async 'f1a-cartel-otro-tipo'() {   // R1 media: el cartel de las IMÁGENES sigue a la vista y el VIDEO (lento) no muestra tarjetas en 10 s → dudoso, no «límite de videos»
    await cargar({ broll: 1 });
    const it0 = items()[0];
    FLOW.alEnviar = (g, info) => (info.video ? { marcadores: 13000 } : { alClic: () => ponerToast() });   // la imagen sale normal con el toast; el video aparece a los 13 s
    await panel('empezar');
    await hasta(() => envDe(it0, true) >= 1, 60e3, 'el video sale con el cartel de las imágenes a la vista');
    chequeo(toast && toast.el.isConnected, 'el cartel ya no estaba (la prueba no prueba nada)');
    await hasta(() => prog(it0.id).estado === 'dudoso' || logTiene(/👁 .*no salió nada/), 40e3, 'dudoso (con el arreglo) o «no salió nada» (sin él)');
    await esperar(2000);
    chequeo(!logTiene(/↻ .*vuelve a la cola/), 'el video VOLVIÓ A LA COLA por el cartel de las imágenes: ' + (store.log || []).filter((l) => /↻|👁/.test(l)).join(' | ').slice(0, 300));
    sinBloqVideo('abrió un bloqueo / cupo de VIDEOS con el cartel de las imágenes (T5: el cartel viejo ya desmentido por la imagen no cuenta)');
    chequeo(envDe(it0, true) === 1, 'el video salió ' + envDe(it0, true) + ' veces (1)');
    // sus tarjetas llegan a los 13 s: la corrida las toma como suyas (tarde) y termina con UN video
    sacarToast();
    FLOW.alEnviar = null;
    const r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del PUENTE: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(envDe(it0, true) === 1 && envDe(it0) === 1, 'envíos: imagen ×' + envDe(it0) + ' · video ×' + envDe(it0, true) + ' (1 y 1)');
    verdadOk();
    return 'imagen ×' + envDe(it0) + ' · video ×' + envDe(it0, true) + ' · ' + (prog(it0.id).g_vid || {}).atrib;
  },
  async 'f1a-tarjeta-rara-hermanas'() {   // R1 media: una de las 3 tarjetas dice «cuota» (texto desconocido) y las otras 2 siguen EN CURSO → pausa con el texto, ítem NO reenviado
    await cargar({ ugc: 1 });
    FLOW.alEnviar = (g) => (g === 1 ? { texto: 'Cola por cuota de uso: tu video puede tardar unos minutos', dura: 14000 } : null);
    await panel('empezar');
    const it = items()[0];
    await hasta(() => (estado() === 'pausa' && /Cola por cuota/.test(run().msg || '')) || logTiene(/↻ .*vuelve a la cola/), 40e3, 'pausa con el texto (con el arreglo) o «vuelve a la cola» (sin él)');
    await esperar(3000);
    chequeo(estado() === 'pausa' && /Cola por cuota/.test(run().msg || ''), 'no pausó con el texto de la tarjeta: ' + estado() + ' · ' + String(run().msg || '').slice(0, 160));
    sinReencolar('tarjeta rara');
    chequeo(envDe(it, true) === 1, 'el video salió ' + envDe(it, true) + ' veces (1: sus otras 2 tarjetas generaban)');
    chequeo(!run().bloqueo && !Object.keys(((store.cuentas || {})['leannnroldan@gmail.com'] || {}).cupos || {}).length, 'abrió un bloqueo / cupo por el texto de UNA tarjeta con hermanas generando: ' + JSON.stringify(run().bloqueo || null).slice(0, 200));
    const r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del PUENTE tras la pausa por la tarjeta rara: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(envDe(it, true) === 1, 'envíos de video tras seguir: ' + envDe(it, true));
    verdadOk();
    return 'video ×' + envDe(it, true) + ' · bajados ' + BAJADO.length;
  },
  async 'f1a-error-hermanas-generando'() {   // R1 media (1526): UNA tarjeta en ERROR «límite de uso» y las otras 2 EN CURSO → no reencola (ya estaba cubierto: `!curso.length`)
    await cargar({ ugc: 1 });
    FLOW.alEnviar = (g) => (g === 1 ? { rechazo: LIM_TARJ, dura: 1500, quedan: [1, 2] } : null);   // la 0 termina en error; la 1 y la 2 quedan al 57 %
    await panel('empezar');
    const it = items()[0];
    await hasta(() => envDe(it, true) >= 1, 30e3, 'el video sale');
    await esperar(7000);
    sinReencolar('error con hermanas');
    chequeo(!logTiene(/RECHAZO/), 'lo contó como RECHAZO');
    chequeo(envDe(it, true) === 1, 'el video salió ' + envDe(it, true) + ' veces (1)');
    sinBloqVideo('abrió un bloqueo / cupo de VIDEOS con hermanas generando');
    return 'video ×' + envDe(it, true) + ' · estado ' + estado();
  },
  async 'f1a-tarjeta-tardia-reenvio'() {   // R2 media: no salió nada a los 60 s (→ cola) pero sus tarjetas aparecen DESPUÉS y ANTES del reenvío → dudoso, no 2.º envío
    await cargar({ broll: 1 });
    const it = items()[0];
    let tardias = 0;
    FLOW.alEnviar = (g, info) => (!info.video && !tardias ? { marcadores: 'no', alClic: (G) => { tardias++; ponerToast(); setTimeout(() => G.poner(), 13000); setTimeout(sacarToast, 15000); } } : null);
    await panel('empezar');
    await hasta(() => logTiene(/👁 .*no salió nada/), 40e3, '«👁 no salió nada» (a los ~10 s: el envío perdido vuelve a la cola)');
    await hasta(() => prog(it.id).estado === 'dudoso' || envDe(it) >= 2, 60e3, 'dudoso (con el arreglo) o el 2.º envío (sin él)');
    await esperar(2500);
    chequeo(prog(it.id).estado === 'dudoso' || (prog(it.id).g_img || {}).llegada, 'tras las tarjetas tardías el ítem no quedó dudoso ni las tomó: ' + prog(it.id).estado);
    chequeo(envDe(it) === 1, 'la imagen salió ' + envDe(it) + ' veces (2 = generó dos veces: el envío perdido + el reenvío)');
    FLOW.alEnviar = null;
    sacarToast();
    if (estado() === 'pausa') {
      const r = await puente('seguir');
      chequeo(r && r.ok, 'Seguir del PUENTE: ' + JSON.stringify(r));
    }
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(envDe(it) === 1 && envDe(it, true) === 1, 'envíos: imagen ×' + envDe(it) + ' · video ×' + envDe(it, true) + ' (1 y 1)');
    verdadOk();
    return 'imagen ×' + envDe(it) + ' · video ×' + envDe(it, true) + ' · ' + (prog(it.id).g_img || {}).atrib;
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
