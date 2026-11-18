// ---------------- escenarios F1b (28-10, cola-flow 0.6.1 · revisión R1 + R3 · reescritos en 0.7.2 T5): la ESPERA POR LÍMITE
// no se pierde si la pestaña se recarga. (0.7.2 T5) Sin LIM: un límite SIN nada nuestro en curso es la máquina BLOQUEO (T3), cuya
// memoria vive en chrome.storage (`bloqMem`) y la restaura el arranque de la corrida (restaurarBloq); CON algo en curso son los
// CUPOS (cuentas[].cupos, escenarios_cupos.js). El RITMO de 0.6.1 ya no existe (v2j-ritmo prueba que no queda nada de él).
//  · F5 --forzar en pleno bloqueo + Seguir del puente · Frenar + Empezar · recargar tras las tarjetas de ERROR «límite de uso»:
//    la sonda NO sale antes de su hora; un bloqueo VIEJO (pasó su hora + V.bloqueo_olvido_s) no traba nada;
//  · TOPE POR ÍTEM (T5: el de los CUPOS): un ítem que Flow sigue rechazando con «límite de uso» y algo nuestro en curso vuelve a la
//    cola hasta V.limite_max_reintentos veces y después queda en «error» (PARADO: lo reintenta Leandro / Claude). Sin nada en curso
//    lo frena la máquina BLOQUEO (3 cortos + 3 enfriadas → pausa: v2j-limite-no-se-va), que no suma a este tope.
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
// (0.7.2 T5) los cortos del BLOQUEO largos (30 s): la memoria se ve; las enfriadas largas para que restaurarBloq (que recorta la
// hora a lo sumo a una enfriada) no la achique. Sale CFG_LIM (limite_esperas_s / limite_cartel_s / limite_tope_s / limite_olvido_s /
// limite_ritmo: el LIM de 0.7.1)
Object.assign(V2J, { limite_nada_s: 4, recordatorio_generando_s: 4, vistazo_frenado_s: 1, bloqueo_cortos_s: [30, 30, 30], bloqueo_enfriar_s: [60, 60, 60] });
if (MODO === 'f1b-memoria-vieja') V2J.bloqueo_olvido_s = 60;   // la hora (30 s) + el olvido (60 s) < los 200 s que salta el reloj
if (MODO === 'f1b-tope-por-item') Object.assign(V2J, { bloqueo_cortos_s: [1, 1, 1], bloqueo_enfriar_s: [2, 2, 2], limite_max_reintentos: 1 });
const LIM_TXT = 'Has alcanzado tu límite de uso. Inténtalo de nuevo más tarde.';
const LIM_TARJ = 'Error Has alcanzado tu límite de uso. Inténtalo de nuevo más tarde. No se te ha cobrado por esta generación.';
const logTiene = (re) => (store.log || []).some((l) => re.test(l));
const imagenes = () => ENVIOS.filter((e) => !e.video);
const deItem = (prompt) => items().find((i) => i.prompt_video === prompt || i.prompt_imagen === prompt) || null;
const archivosOk = () => {   // cada archivo bajado es de SU ítem (acá el reenvío del límite es lo esperado)
  const porV = new Map(items().map((i) => [i.prompt_video, i.id]));
  const porI = new Map(items().map((i) => [i.prompt_imagen, i.id]));
  for (const b of BAJADO) {
    const id = (/([^/]+?)__v\d+\.\w+$/.exec(b.final) || [0, '?'])[1];
    const de = b.verdad && (b.verdad.video ? porV.get(b.verdad.prompt) : porI.get(b.verdad.prompt));
    chequeo(de === id, `ARCHIVO EQUIVOCADO ${b.final} es de ${de}`);
  }
};
const sinCupos = (que) => {   // sin nada en curso es BLOQUEO, nunca un cupo
  const cs = ((store.cuentas || {})['leannnroldan@gmail.com'] || {}).cupos || {};
  chequeo(!Object.keys(cs).length && !logTiene(/▦ cupos: /), que + ': aprendió un cupo sin nada en curso: ' + JSON.stringify(cs).slice(0, 200));
};
let toast = null;   // el aviso de límite de Flow (toast SIN role, como el real)
const ponerToast = () => { if (toast && toast.el.isConnected) toast.el.remove(); toast = aviso('', LIM_TXT); return toast; };
const sacarToast = () => { if (toast && toast.el.isConnected) toast.el.remove(); };
let tClic = 0;   // segundos (seg()) del clic de la 1.ª imagen: de ahí corre la hora de la sonda
// 1 imagen con el límite y NADA nuestro en curso: 'toast' = el aviso sale con el clic y NO aparece nada (→ «no salió nada»);
// 'error' = las tarjetas vuelven en ERROR «límite… No se te ha cobrado». En los dos → BLOQUEO (corto 1 de 3, 30 s): la imagen
// vuelve a la cola y la sonda (su reenvío) espera su hora
async function limiteEnEspera(como) {
  await cargar({ broll: 1 });
  FLOW.alEnviar = (g, info) => (info.video || g !== 1 ? null
    : como === 'error' ? { rechazo: LIM_TARJ, dura: 800, alClic: () => { tClic = parseFloat(seg()); } }
      : { marcadores: 'no', alClic: () => { tClic = parseFloat(seg()); ponerToast(); setTimeout(sacarToast, 5000); } });
  await panel('empezar');
  await hasta(() => logTiene(/↻ .*vuelve a la cola/), 40e3, '«↻ … vuelve a la cola»');
  await hasta(() => !toast || !toast.el.isConnected, 10e3, 'Flow sacó el toast');
  const b = run().bloqueo;
  chequeo(b && b.clase === 'limite' && b.tipo === 'imagen' && b.fase === 'corto', 'run.bloqueo (esperaba el límite de las imágenes, corto): ' + JSON.stringify(b || null).slice(0, 200));
  chequeo(imagenes().length === 1, 'imágenes antes de cortar: ' + imagenes().length);
  chequeo(!store.frenoCuenta, 'FRENO DE CUENTA por un límite: ' + JSON.stringify(store.frenoCuenta || null).slice(0, 200));
  sinCupos('el límite');
  return parseFloat(seg()) - tClic;
}
// el bloqueo volvió de bloqMem (lo dice el registro y run.bloqueo)
async function recuperado(que) {
  await hasta(() => run().bloqueo && run().bloqueo.clase === 'limite' && run().bloqueo.tipo === 'imagen', 8e3, que + ': run.bloqueo con el límite de las imágenes recuperado');
  // (run.bloqueo ya viene puesto desde la carga de la pestaña: fotoBloq) el registro lo dice cuando arranca la corrida (restaurarBloq)
  await hasta(() => logTiene(/⏳ recupero el bloqueo que había antes de cortar \(recarga · F5 · Frenar\): .*las imágenes.* — no mando nada de eso antes de hora/), 8e3, que + ': «⏳ recupero el bloqueo …» en el registro');
}
// tras cortar la corrida y seguirla: NADA sale hasta la hora de la sonda; la sonda (2.ª imagen) sale después, destraba y todo termina bien
async function sigueEsperando(que, minimo) {
  const t = parseFloat(seg());
  await esperar(Math.max(0, Math.min(4000, (tClic + minimo - 3 - t) * 1000)));
  chequeo(imagenes().length === 1, que + ': mandó una imagen en pleno bloqueo (' + imagenes().length + ' imágenes, a ' + (parseFloat(seg()) - tClic).toFixed(1) + ' s del límite; la sonda no sale antes de ' + minimo + ' s)');
  await hasta(() => imagenes().length >= 2, 60e3, '2.ª imagen (la sonda) a su hora');
  const dt = parseFloat((imagenes()[1] || { t: '0' }).t) - tClic;
  chequeo(dt >= minimo - 1, que + ': la sonda salió a ' + dt.toFixed(1) + ' s del límite (debía esperar ≥ ' + minimo + ' s)');
  await hasta(() => estado() === 'terminado', 150e3, 'terminado');
  chequeo(logTiene(/✓ se destrabó el límite de las imágenes en leannnroldan/), que + ': sin «✓ se destrabó el límite de las imágenes …»');
  chequeo(imagenes().length === 2, que + ': imágenes ' + imagenes().length + ' (2: la del límite + la sonda)');
  chequeo(!store.frenoCuenta, que + ': FRENO DE CUENTA');
  sinCupos(que);
  archivosOk();
  return 'la sonda a ' + dt.toFixed(1) + ' s del límite';
}

const E = {
  // Claude hace `f5 --forzar` en pleno bloqueo por límite y después `seguir`: el bloqueo NO se reinicia ni se olvida (R3 / R1-memoria)
  async 'f1b-memoria-f5-forzado'() {
    const t0 = await limiteEnEspera('toast');
    chequeo(t0 < 20, 'ya pasó casi todo el corto antes del F5 (la prueba no prueba nada): ' + t0.toFixed(1) + ' s');
    const r0 = await puente('f5', { todas: true });
    chequeo(r0 && !r0.ok && r0.en_vuelo, 'f5 sin --forzar en pleno bloqueo NO se rechazó: ' + JSON.stringify(r0).slice(0, 250));
    const r1 = await puente('f5', { todas: true, forzar: true });
    chequeo(r1 && r1.ok && r1.forzado, 'f5 --forzar: ' + JSON.stringify(r1).slice(0, 250));
    await hasta(() => RECARGAS.f5.length >= 1 && /Se recargó la pestaña/.test(run().msg || ''), 10e3, 'la pestaña se recargó y quedó en pausa');
    chequeo(estado() === 'pausa' && imagenes().length === 1, 'tras el F5: ' + estado() + ' · imágenes ' + imagenes().length);
    chequeo(/ · había un bloqueo de Flow \(límite de las imágenes, reintento desde las \d\d:\d\d\): el Seguir lo respeta$/.test(run().msg || ''), 'la pausa tras el F5 no avisa del bloqueo abierto: ' + String(run().msg || '').slice(0, 250));
    const s = await puente('seguir');
    chequeo(s && s.ok, 'Seguir del PUENTE tras el F5: ' + JSON.stringify(s));
    await recuperado('F5 forzado');
    return await sigueEsperando('F5 forzado', 30);
  },
  // Frenar + Empezar (o un reinicio de la corrida) con el bloqueo abierto: sigue (Frenar guarda bloqMem; Empezar lo restaura)
  async 'f1b-memoria-frenar-empezar'() {
    await limiteEnEspera('toast');
    await panel('frenar');
    await hasta(() => estado() === 'frenado', 15e3, 'frenada');
    const e = await panel('empezar');
    chequeo(e && e.ok, 'Empezar tras Frenar: ' + JSON.stringify(e));
    await recuperado('Frenar + Empezar');
    return await sigueEsperando('Frenar + Empezar', 30);
  },
  // (0.7.2 T5, era f1b-memoria-ritmo: el ritmo ya no existe) las tarjetas de ERROR «límite de uso» sin nada en curso → bloqueo; se
  // RECARGA la pestaña (no F5 del puente) y el Seguir del puente lo recupera: la sonda tampoco sale antes de hora
  async 'f1b-memoria-tarjetas'() {
    await limiteEnEspera('error');
    chequeo(!logTiene(/espacio los envíos/), 'quedó el RITMO de 0.6.1 («espacio los envíos …»)');
    await recargar();
    await hasta(() => estado() === 'pausa', 8e3, 'pausa tras recargar');
    chequeo(/ · había un bloqueo de Flow \(límite de las imágenes, reintento desde las \d\d:\d\d\): el Seguir lo respeta$/.test(run().msg || ''), 'la pausa tras recargar no avisa del bloqueo abierto: ' + String(run().msg || '').slice(0, 250));
    const s = await puente('seguir');
    chequeo(s && s.ok, 'Seguir del PUENTE tras recargar: ' + JSON.stringify(s));
    await recuperado('tarjetas tras recargar');
    return await sigueEsperando('tarjetas tras recargar', 30);
  },
  // un bloqueo VIEJO (pasó su hora + el olvido) no traba: la corrida sale ya, sin «recupero»
  async 'f1b-memoria-vieja'() {
    await limiteEnEspera('toast');
    await panel('frenar');
    await hasta(() => estado() === 'frenado', 15e3, 'frenada');
    RELOJ.off += 200e3;   // pasaron 200 s: la hora del corto (30 s) + el olvido (60 s) ya se vencieron
    const t = parseFloat(seg());
    await panel('empezar');
    await hasta(() => imagenes().length >= 2, 30e3, '2.ª imagen sin esperar');
    chequeo(parseFloat(imagenes()[1].t) - t < 12, 'un bloqueo viejo trabó el envío ' + (parseFloat(imagenes()[1].t) - t).toFixed(1) + ' s');
    chequeo(!logTiene(/recupero el bloqueo/), 'recuperó un bloqueo vencido: ' + (store.log || []).filter((l) => /recupero/.test(l)).join(' | ').slice(0, 300));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    archivosOk();
    return 'la 2.ª imagen salió a ' + (parseFloat(imagenes()[1].t) - t).toFixed(1) + ' s del Empezar';
  },
  // TOPE POR ÍTEM (0.7.2 T5: el de los CUPOS): la imagen del 3.er ítem vuelve SIEMPRE con tarjetas de «límite de uso» y siempre sale
  // con algo nuestro en curso (las imágenes largas de los otros dos: 6 tarjetas, después 3) → CUPOS (tope 6 → 3), no bloqueo. Con
  // V.limite_max_reintentos = 1: 1 envío + 1 reenvío y queda en «error» (PARADO); el puente `reintentar` le limpia el contador
  async 'f1b-tope-por-item'() {
    await cargar({ broll: 3, aLaVez: 3 });
    const [a1, a2, i1] = items();
    FLOW.alEnviar = (g, info) => {
      const it = deItem(info.prompt);
      if (info.video || !it) return null;
      return it.id === i1.id ? { rechazo: LIM_TARJ, dura: 800 } : it.id === a1.id ? { dura: 30000 } : it.id === a2.id ? { dura: 50000 } : null;
    };
    await panel('empezar');
    if (!await hasta(() => prog(i1.id).estado === 'error', 120e3, i1.id + ' pasa a «error» por el tope de reenvíos')) return 'sin tope: ' + i1.id + ' imagen ×' + envDe(i1) + ' · ' + (store.log || []).slice(-6).join(' | ').slice(0, 500);
    chequeo(/^Flow siguió diciendo «límite de uso» en 2 envíos de este ítem \(tope 1 reenvíos\): lo dejo PARADO/.test(prog(i1.id).error || ''), 'el error no dice por qué: ' + prog(i1.id).error);
    chequeo(envDe(i1) === 2 && prog(i1.id).reintentos_limite === 2, i1.id + ': envíos ' + envDe(i1) + ' (2: 1 + 1 reenvío) · reintentos_limite ' + prog(i1.id).reintentos_limite);
    const cl = (store.log || []).filter((l) => /▦ cupos: /.test(l)).map((l) => l.replace(/^\d\d:\d\d:\d\d /, ''));
    chequeo(cl.length === 2 && /^▦ cupos: Flow aceptó 6 imágenes a la vez en leannnroldan; /.test(cl[0]) && /^▦ cupos: Flow aceptó 3 imágenes a la vez en leannnroldan; /.test(cl[1]), 'los cupos (esperaba 6 y después 3 imágenes: siempre con algo en curso): ' + JSON.stringify(cl));
    chequeo(!run().bloqueo && !logTiene(/no hay nada nuestro en curso/), 'lo tomó como BLOQUEO (sin nada en curso): ' + JSON.stringify(run().bloqueo || null).slice(0, 200));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado (los otros 2 siguen)');
    chequeo(envDe(i1) === 2, i1.id + ' se siguió reenviando tras el tope: ' + envDe(i1));
    for (const a of [a1, a2]) chequeo(prog(a.id).estado === 'hecho' && envDe(a) === 1 && envDe(a, true) === 1, a.id + ': ' + prog(a.id).estado + ' · imagen ×' + envDe(a) + ' · video ×' + envDe(a, true));
    chequeo(prog(i1.id).estado === 'error' && !/✓ LISTA TERMINADA BIEN/.test(run().msg || ''), 'la lista terminó BIEN con un ítem parado: ' + prog(i1.id).estado + ' · ' + String(run().msg || '').slice(0, 160));
    // Leandro / Claude lo reintentan a mano cuando Flow deja generar: arranca de cero (sin el contador)
    FLOW.alEnviar = null;
    const r = await puente('reintentar', { items: [i1.id] });
    chequeo(r && r.ok && (r.reintentar || []).includes(i1.id), 'reintentar del parado: ' + JSON.stringify(r).slice(0, 250));
    chequeo(!prog(i1.id).reintentos_limite, 'reintentar no limpió el contador: ' + prog(i1.id).reintentos_limite);
    await panel('empezar');
    await hasta(() => prog(i1.id).estado === 'hecho', 150e3, i1.id + ' hecho tras reintentar');
    chequeo(envDe(i1) === 3 && envDe(i1, true) === 1, i1.id + ': imagen ×' + envDe(i1) + ' · video ×' + envDe(i1, true));
    archivosOk();
    return i1.id + ' imagen ×' + envDe(i1) + ' (2 + 1 a mano) · cupos ' + cl.map((l) => (/aceptó (\d+)/.exec(l) || [])[1]).join(' → ');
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
