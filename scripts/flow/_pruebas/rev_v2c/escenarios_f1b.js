// ---------------- escenarios F1b (28-10, cola-flow 0.6.1 · revisión R1 + R3): la ESPERA POR LÍMITE
// (Leandro 27-10: «límite de uso» = esperar y reintentar, sin mandar NADA mientras) no se pierde si la pestaña se recarga:
//  · F5 --forzar en plena espera + Seguir del puente · Frenar + Empezar · el RITMO (espacio entre envíos tras un límite);
//    la memoria (LIM, LIM_ANTES, RITMO) vive en chrome.storage (`limMem`) y la restaura el arranque de la corrida;
//    una memoria VIEJA (pasó la espera + V.limite_olvido_s) no traba nada;
//  · TOPE POR ÍTEM: un ítem cuya tarjeta de error repite «límite de uso» se reenvía hasta V.limite_max_reintentos veces
//    (def. 10) y después queda en «error» (parado: lo reintenta Leandro / Claude), no se reenvía para siempre.
// Misma forma que escenarios_v2j.js sobre el MISMO arnés (arnes_v2c.js). Se corren con maqueta_f1b.js. FALLA = hallazgo abierto.
// (0.6.1 fusión F1b+F3) `f5` del puente mira las pestañas de Flow antes de actuar (control.js traba, F3): sin que la pestaña conteste
// «señales» se rechaza con «no pude MIRAR» y el F5 forzado del escenario nunca ocurre. Como en la extensión real, la instancia carga
// también mirar.js y tabs.sendMessage llega a TODOS los listeners (mismos dos parches que escenarios_v2g.js / escenarios_v2l.js)
const SRC_MIRAR = fs.existsSync(EXT + 'mirar.js') ? fs.readFileSync(EXT + 'mirar.js', 'utf8') : '';
const nuevaInstancia0 = nuevaInstancia;
nuevaInstancia = function () {   // eslint-disable-line no-func-assign
  const C = nuevaInstancia0();
  delete W.__colaFlowMirar;
  if (SRC_MIRAR) W.eval('(function (chrome, setTimeout, setInterval, clearTimeout, clearInterval) {\n' + SRC_MIRAR + '\n})(window.__chromeInst, window.__tInst.setTimeout, window.__tInst.setInterval, window.__tInst.clearTimeout, window.__tInst.clearInterval);');
  return C;
};
aContenido = function (msg) {   // eslint-disable-line no-func-assign
  const I = INST.actual;
  if (!I || I.muerta || !I.onMsg.length) return Promise.reject(new Error('Could not establish connection. Receiving end does not exist.'));
  return new Promise((res) => {
    let done = false;
    let espera = false;
    const cb = (x) => { if (!done) { done = true; res(x); } };
    for (const f of [...I.onMsg]) {
      let r;
      try { r = f(msg, {}, cb); } catch (e) { NOTAS.push(seg() + ' listener roto: ' + e.message); }
      if (r === true) espera = true;
    }
    if (!espera && !done) res(undefined);
  });
};
const CFG_LIM = { limite_esperas_s: [30, 60, 120], limite_nada_s: 4, limite_cartel_s: 6, limite_tope_s: 600, limite_olvido_s: 60,
  limite_ritmo: { inicio_s: 2, factor: 2, tope_s: 8, aflojar_tras: 2 }, recordatorio_generando_s: 4, vistazo_frenado_s: 1 };
if (MODO === 'f1b-memoria-ritmo') Object.assign(V2J, CFG_LIM, { limite_esperas_s: [1, 1, 1], limite_olvido_s: 1, limite_ritmo: { inicio_s: 12, factor: 2, tope_s: 24, aflojar_tras: 3 } });   // la espera del límite se vence y se OLVIDA: sólo queda el ritmo
else if (MODO === 'f1b-tope-por-item') Object.assign(V2J, CFG_LIM, { limite_esperas_s: [2, 4, 8], limite_max_reintentos: 2 });
else Object.assign(V2J, CFG_LIM);
const LIM_TXT = 'Has alcanzado tu límite de uso. Inténtalo de nuevo más tarde.';
const LIM_TARJ = 'Error Has alcanzado tu límite de uso. Inténtalo de nuevo más tarde. No se te ha cobrado por esta generación.';
const logTiene = (re) => (store.log || []).some((l) => re.test(l));
const imagenes = () => ENVIOS.filter((e) => !e.video);
const archivosOk = () => {   // cada archivo bajado es de SU ítem (acá el reenvío del límite es lo esperado)
  const porV = new Map(items().map((i) => [i.prompt_video, i.id]));
  const porI = new Map(items().map((i) => [i.prompt_imagen, i.id]));
  for (const b of BAJADO) {
    const id = (/([^/]+?)__v\d+\.\w+$/.exec(b.final) || [0, '?'])[1];
    const de = b.verdad && (b.verdad.video ? porV.get(b.verdad.prompt) : porI.get(b.verdad.prompt));
    chequeo(de === id, `ARCHIVO EQUIVOCADO ${b.final} es de ${de}`);
  }
};
let toast = null;   // el aviso de límite de Flow (toast SIN role, como el real)
const ponerToast = () => { if (toast && toast.el.isConnected) toast.el.remove(); toast = aviso('', LIM_TXT); return toast; };
const sacarToast = () => { if (toast && toast.el.isConnected) toast.el.remove(); };
let tClic = 0;   // segundos (seg()) del clic de la 1.ª imagen: de ahí corren la espera del límite y el ritmo
// 1 imagen con el límite: 'toast' = el aviso sale con el clic y NO aparece nada (→ «no salió nada»); 'error' = las tarjetas vuelven en ERROR
// «límite… No se te ha cobrado». En los dos la imagen vuelve a la cola y su reenvío espera (espera creciente + ritmo).
async function limiteEnEspera(como) {
  await cargar({ broll: 1 });
  FLOW.alEnviar = (g, info) => (info.video || g !== 1 ? null
    : como === 'error' ? { rechazo: LIM_TARJ, dura: 800, alClic: () => { tClic = parseFloat(seg()); } }
      : { marcadores: 'no', alClic: () => { tClic = parseFloat(seg()); ponerToast(); setTimeout(sacarToast, 5000); } });
  await panel('empezar');
  await hasta(() => logTiene(/↻ .*vuelve a la cola/), 40e3, '«↻ … vuelve a la cola»');
  await hasta(() => !toast || !toast.el.isConnected, 10e3, 'Flow sacó el toast');
  chequeo(imagenes().length === 1, 'imágenes antes de cortar: ' + imagenes().length);
  chequeo(!store.frenoCuenta, 'FRENO DE CUENTA por un límite: ' + JSON.stringify(store.frenoCuenta || null).slice(0, 200));
  return parseFloat(seg()) - tClic;
}
// tras cortar la corrida y seguirla: NADA sale hasta que pasa la espera; la 2.ª imagen sale después y todo termina bien
async function sigueEsperando(que, minimo, desde) {
  const t = parseFloat(seg());
  await esperar(Math.max(0, Math.min(4000, (tClic + minimo - 3 - t) * 1000)));
  chequeo(imagenes().length === 1, que + ': mandó una imagen en plena espera por límite (' + imagenes().length + ' imágenes, a ' + (parseFloat(seg()) - tClic).toFixed(1) + ' s del límite; debía esperar ' + minimo + ' s)');
  await hasta(() => imagenes().length >= 2, 60e3, '2.ª imagen pasada la espera');
  const dt = parseFloat((imagenes()[1] || { t: '0' }).t) - tClic;
  chequeo(dt >= minimo - 1, que + ': la 2.ª imagen salió a ' + dt.toFixed(1) + ' s del límite (debía esperar ≥ ' + minimo + ' s)');
  await hasta(() => estado() === 'terminado', 150e3, 'terminado');
  chequeo(!store.frenoCuenta, que + ': FRENO DE CUENTA');
  archivosOk();
  return 'la 2.ª imagen a ' + dt.toFixed(1) + ' s del límite';
}

const E = {
  // Claude hace `f5 --forzar` en plena espera por límite y después `seguir`: la espera NO se reinicia (R3 / R1-memoria)
  async 'f1b-memoria-f5-forzado'() {
    const t0 = await limiteEnEspera('toast');
    chequeo(t0 < 20, 'ya pasó casi toda la espera antes del F5 (la prueba no prueba nada): ' + t0.toFixed(1) + ' s');
    const r0 = await puente('f5', { todas: true });
    chequeo(r0 && !r0.ok && r0.en_vuelo, 'f5 sin --forzar en plena espera NO se rechazó: ' + JSON.stringify(r0).slice(0, 250));
    const r1 = await puente('f5', { todas: true, forzar: true });
    chequeo(r1 && r1.ok && r1.forzado, 'f5 --forzar: ' + JSON.stringify(r1).slice(0, 250));
    await hasta(() => RECARGAS.f5.length >= 1 && /Se recargó la pestaña/.test(run().msg || ''), 10e3, 'la pestaña se recargó y quedó en pausa');
    chequeo(estado() === 'pausa' && imagenes().length === 1, 'tras el F5: ' + estado() + ' · imágenes ' + imagenes().length);
    chequeo(/Flow tenía un límite de uso abierto \(las imágenes: reintento desde las \d\d:\d\d\)/.test(run().msg || ''), 'la pausa tras el F5 no avisa del límite abierto: ' + String(run().msg || '').slice(0, 250));
    const s = await puente('seguir');
    chequeo(s && s.ok, 'Seguir del PUENTE tras el F5: ' + JSON.stringify(s));
    await hasta(() => run().limite && run().limite.tipos && run().limite.tipos.imagen, 6e3, 'run.limite con el límite de las imágenes recuperado');
    chequeo(logTiene(/recupero el límite/), 'sin «recupero el límite» en el registro');
    return await sigueEsperando('F5 forzado', 30);
  },
  // Frenar + Empezar (o un reinicio de la corrida) con el límite abierto: la espera sigue
  async 'f1b-memoria-frenar-empezar'() {
    await limiteEnEspera('toast');
    await panel('frenar');
    await hasta(() => estado() === 'frenado', 15e3, 'frenada');
    const e = await panel('empezar');
    chequeo(e && e.ok, 'Empezar tras Frenar: ' + JSON.stringify(e));
    await hasta(() => run().limite && run().limite.tipos && run().limite.tipos.imagen, 8e3, 'run.limite con el límite de las imágenes recuperado');
    return await sigueEsperando('Frenar + Empezar', 30);
  },
  // el RITMO (espacio entre dos envíos del mismo tipo tras un límite) también: la espera del límite ya se venció y se olvidó (olvido 1 s)
  async 'f1b-memoria-ritmo'() {
    await limiteEnEspera('error');
    chequeo(logTiene(/espacio los envíos a 12 s/), 'sin «espacio los envíos a 12 s» (ritmo)');
    await recargar();
    await hasta(() => estado() === 'pausa', 8e3, 'pausa tras recargar');
    const s = await puente('seguir');
    chequeo(s && s.ok, 'Seguir del PUENTE tras recargar: ' + JSON.stringify(s));
    return await sigueEsperando('ritmo tras recargar', 12);
  },
  // una memoria VIEJA (pasó la espera + el olvido) no traba: la corrida sale ya, sin «recupero»
  async 'f1b-memoria-vieja'() {
    await limiteEnEspera('toast');
    await panel('frenar');
    await hasta(() => estado() === 'frenado', 15e3, 'frenada');
    RELOJ.off += 200e3;   // pasaron 200 s: la espera (30 s) + el olvido (60 s) ya se vencieron
    const t = parseFloat(seg());
    await panel('empezar');
    await hasta(() => imagenes().length >= 2, 30e3, '2.ª imagen sin esperar');
    chequeo(parseFloat(imagenes()[1].t) - t < 12, 'una memoria vieja trabó el envío ' + (parseFloat(imagenes()[1].t) - t).toFixed(1) + ' s');
    chequeo(!logTiene(/recupero el límite/), 'recuperó un límite vencido');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    archivosOk();
    return 'la 2.ª imagen salió a ' + (parseFloat(imagenes()[1].t) - t).toFixed(1) + ' s del Empezar';
  },
  // TOPE POR ÍTEM: la imagen 1 vuelve SIEMPRE con tarjetas de «límite de uso»; V.limite_max_reintentos = 2 → 1 envío + 2 reenvíos y queda en «error»
  async 'f1b-tope-por-item'() {
    await cargar({ broll: 2 });
    const [i1, i2] = items();
    FLOW.alEnviar = (g, info) => (!info.video && info.prompt === i1.prompt_imagen ? { rechazo: LIM_TARJ, dura: 800 } : null);
    await panel('empezar');
    if (!await hasta(() => prog(i1.id).estado === 'error', 90e3, i1.id + ' pasa a «error» por el tope de reenvíos')) return 'sin tope: ' + i1.id + ' imagen ×' + envDe(i1);
    chequeo(/límite/.test(prog(i1.id).error || '') && /reintent|reenv/i.test(prog(i1.id).error || ''), 'el error no dice por qué: ' + prog(i1.id).error);
    chequeo(envDe(i1) === 3 && prog(i1.id).reintentos_limite === 3, i1.id + ': envíos ' + envDe(i1) + ' (3: 1 + 2 reenvíos) · reintentos_limite ' + prog(i1.id).reintentos_limite);
    await hasta(() => estado() === 'terminado', 150e3, 'terminado (el 2.º ítem sigue)');
    chequeo(envDe(i1) === 3, i1.id + ' se siguió reenviando tras el tope: ' + envDe(i1));
    chequeo(prog(i2.id).estado === 'hecho' && envDe(i2) === 1 && envDe(i2, true) === 1, i2.id + ': ' + prog(i2.id).estado + ' · imagen ×' + envDe(i2) + ' · video ×' + envDe(i2, true));
    chequeo(prog(i1.id).estado === 'error' && !/✓ LISTA TERMINADA BIEN/.test(run().msg || ''), 'la lista terminó BIEN con un ítem parado: ' + prog(i1.id).estado + ' · ' + String(run().msg || '').slice(0, 160));
    // Leandro / Claude lo reintentan a mano cuando Flow deja generar: arranca de cero (sin el contador)
    FLOW.alEnviar = null;
    const r = await puente('reintentar', { items: [i1.id] });
    chequeo(r && r.ok && (r.reintentar || []).includes(i1.id), 'reintentar del parado: ' + JSON.stringify(r).slice(0, 250));
    chequeo(!prog(i1.id).reintentos_limite, 'reintentar no limpió el contador: ' + prog(i1.id).reintentos_limite);
    await panel('empezar');
    await hasta(() => prog(i1.id).estado === 'hecho', 150e3, i1.id + ' hecho tras reintentar');
    chequeo(envDe(i1) === 4 && envDe(i1, true) === 1, i1.id + ': imagen ×' + envDe(i1) + ' · video ×' + envDe(i1, true));
    archivosOk();
    return i1.id + ' imagen ×' + envDe(i1) + ' (3 + 1 a mano) · ' + i2.id + ' ok';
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
