// ---------------- escenarios del grupo «clases» (0.7.2 T1, BRIEF-072 §5): la CLASE del aviso de Flow, el «NN %», Queued y la
// alarma del % quieto, la base del inusual viejo, el freno de cuenta que NO cambia y los literales que salieron al json (regla 05-11 a).
//   E1 clases-politicas-en · E2 clases-politicas-es · E3 clases-desconocida (+ K8 real) · E4 clases-queued · E5 clases-pct
//   E6 clases-pct-quieto · E7 clases-inusual-viejo · E8 clases-freno-cuenta · J1 clases-json-pasajero · J2 clases-json-lp
//   J2-b clases-json-lp-marca · (prueba real 05-11) clases-pct-generando · clases-informativos
// Interino de la T1: pasajero y políticas = rechazo (no se reenvía), desconocida = pausa con el texto EXACTO, inusual = FRENO
// (clase 'inusual'). La T2 cambia J1 (el pasajero se reintenta) y la T3 el inusual (BLOQUEO).

// (E1/E2) la marca por TÍTULO se nota por el TIEMPO: sin el título, la tarjeta no es «error» y la toma el camino de la tarjeta
// rara (tarjeta_rara_s después). Con 60 s, un rechazo que tarda más de 10 s desde que la tarjeta terminó = el título no marcó
if (MODO === 'clases-politicas-en' || MODO === 'clases-politicas-es') V2J.tarjeta_rara_s = 60;
// (E6) la alarma del % quieto en 3 s (la de fábrica: 120 s imagen / 300 s video)
if (MODO === 'clases-pct-quieto') V2J.pct_quieto_s = { imagen: 3, video: 3 };
// (J2) Flow renombra el LP: el json lo sigue (sel.modelo.gratis + lp_nombre) sin tocar código
const LP_NUEVO = 'Veo 3.1 - Lite [Prioridad baja]';
if (MODO === 'clases-json-lp' || MODO === 'clases-json-lp-marca') Object.assign(SELJ.sel.modelo, { gratis: LP_NUEVO, lp_nombre: 'prioridad baja' });

const LOG = () => store.log || [];
const logTiene = (re) => LOG().some((l) => re.test(l));
const ultimas = (n) => LOG().slice(-(n || 6)).join(' | ').slice(0, 900);
const videos = () => ENVIOS.filter((e) => e.video);
const itemDeG = (g) => { const e = ENVIOS.find((x) => x.g === g); return e ? items().find((i) => i.prompt_video === e.prompt || i.prompt_imagen === e.prompt) || null : null; };
const rechazosVentana = () => (run().ventana || []).filter((x) => x.rechazo).length;
// mira cada 150 ms: pausas, el texto de cada fila (CF.estadoTexto, el mismo de `estado` y el panel), los % de g_vid, cuándo terminó
// cada envío en la Flow falsa (G.listo) y cuándo cada ítem quedó en error
function vigia() {
  const o = { pausa: false, textos: new Map(), pcts: new Map(), listo: {}, error: {} };
  const iv = setInterval(() => {
    if (estado() === 'pausa') o.pausa = true;
    for (const it of items()) {
      const p = prog(it.id);
      if (!o.textos.has(it.id)) o.textos.set(it.id, new Set());
      o.textos.get(it.id).add(CF.estadoTexto(p, it));
      if (!o.pcts.has(it.id)) o.pcts.set(it.id, new Set());
      for (const x of (p.g_vid && p.g_vid.pcts) || []) o.pcts.get(it.id).add(x);
      if (p.estado === 'error' && !o.error[it.id]) o.error[it.id] = Date.now();
    }
    for (const [g, G] of GENS) if (G.listo && !o.listo[g]) o.listo[g] = Date.now();
  }, 150);
  o.parar = () => clearInterval(iv);
  o.de = (id) => [...(o.textos.get(id) || [])];
  return o;
}
// las tarjetas de error de Flow tal como las dibuja (BRIEF §5 avisos 6 y 8): bloques = renglones, {a} = un link aparte
const AV6 = ['Failed', ['This prompt might violate our ', { a: 'policies' }, ' about generating prominent people. Please try a different prompt or send feedback.']];
const AV6_TITULO = ['Failed', ['This prompt may break our ', { a: 'policies' }, ' about generating public figures.']];   // sin frase nodo por nodo
const AV8 = ['No se pudo completar la acción', ['Es posible que esta instrucción incumpla nuestras ', { a: 'políticas' }, ' sobre generación de contenido sexual. Prueba con otro o envíanos comentarios.'], 'No se te cobró por esta generación.'];
const AV8_TITULO = ['No se pudo completar la acción', ['Esta instrucción no respeta nuestras ', { a: 'políticas' }, ' de uso.']];
const textoDe = (nodos) => nodos.map((b) => (Array.isArray(b) ? b.map((s) => (typeof s === 'object' ? s.a : s)).join('') : b)).join(' ').replace(/\s+/g, ' ').trim();

// E1 / E2: dos ítems con la tarjeta de políticas (uno con la frase en un nodo, otro que sólo se reconoce por el título + el texto
// entero con el link) → los dos rechazados al toque, por políticas, sin pausa, sin el ↻ de la tarjeta; los otros dos salen
async function politicas(nA, nB, sinCobro) {
  await cargar({ ugc: 4 });
  FLOW.alEnviar = (g) => (g === 1 ? { nodos: nA } : g === 2 ? { nodos: nB } : null);
  const v = vigia();
  await panel('empezar');
  await hasta(() => estado() === 'terminado', 150e3, 'terminado');
  v.parar();
  const ids = [1, 2].map((g) => (itemDeG(g) || {}).id);
  for (const [k, g] of [[0, 1], [1, 2]]) {
    const id = ids[k];
    const p = prog(id);
    chequeo(p.estado === 'error' && p.rechazo, 'g' + g + ' (' + id + '): no quedó rechazado: ' + JSON.stringify({ estado: p.estado, rechazo: p.rechazo, error: p.error }));
    const dt = v.error[id] && v.listo[g] ? (v.error[id] - v.listo[g]) / 1000 : null;
    chequeo(dt !== null && dt < 10, 'g' + g + ' (' + id + '): el rechazo tardó ' + dt + ' s desde que la tarjeta terminó (¿el título no la marcó? va por la tarjeta rara)');
    const tx = textoDe(g === 1 ? nA : nB);
    chequeo(LOG().some((l) => l.includes('✗ ' + id + ': Flow lo rechazó por políticas: «' + tx + '» (no lo reenvío)')), 'g' + g + ': sin «✗ ' + id + ': Flow lo rechazó por políticas: «' + tx + '»»: ' + ultimas(8));
    chequeo(LOG().some((l) => l.includes('· aviso de Flow (politicas) en ' + id + ': «' + tx.slice(0, 200) + '»' + (sinCobro && g === 1 ? ' (no se cobró)' : ''))), 'g' + g + ': sin la línea de la clase: ' + LOG().filter((l) => /aviso de Flow/.test(l)).join(' | '));
  }
  chequeo(rechazosVentana() === 2, 'rechazos en la ventana ' + rechazosVentana() + ' (esperaba 2)');
  chequeo(!v.pausa, 'pausó: ' + LOG().filter((l) => /PAUSA/.test(l)).join(' | '));
  chequeo(!REHACER.some((x) => !x.maq), 'tocó el ↻ de una tarjeta de error ' + REHACER.length + ' vez/veces (se reenvía SÓLO por la caja del prompt)');
  chequeo(ENVIOS.length === 4 && BAJADO.length === 6, 'envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length + ' (esperaba 4 y 6)');
  verdadOk();
  return 'rechazados ' + ids.join(', ') + ' en ' + [1, 2].map((g) => ((v.error[ids[g - 1]] - v.listo[g]) / 1000).toFixed(1) + ' s').join(' / ') + ' · ventana ' + rechazosVentana() + ' · ' + estado();
}

const E = {
  // E1: los avisos 6 (inglés) por políticas → rechazo
  async 'clases-politicas-en'() { return politicas(AV6, AV6_TITULO, false); },
  // E2: el aviso 8 (es, con «No se te cobró») y uno que sólo casa por el título y el texto entero
  async 'clases-politicas-es'() { return politicas(AV8, AV8_TITULO, true); },

  // E3: tarjeta con título + texto que NINGUNA lista conoce → el clip queda en error (no cuenta como rechazo), PAUSA con cartel
  // 'rara', el texto EXACTO de Flow y la pista de la clave del json; el Seguir del panel borra el cartel (K8 real) y sigue
  async 'clases-desconocida'() {
    const N = ['No se pudo completar la acción', 'La solicitud quedó en un estado inesperado (código 12).'];
    const TX = textoDe(N);
    await cargar({ ugc: 3 });
    FLOW.alEnviar = (g) => (g === 1 ? { nodos: N } : null);
    const nAv = AVISOS.length;
    await panel('empezar');
    if (!(await hasta(() => estado() === 'pausa', 60e3, 'pausa por el error que no conozco'))) return '';
    const id = (itemDeG(1) || {}).id;
    const ct = run().cartel || {};
    chequeo(ct.clave === 'rara' && ct.corto === CF.CORTO_PAUSA.rara, 'cartel ' + JSON.stringify(ct));
    chequeo(ct.flow === TX, 'cartel.flow «' + ct.flow + '» (esperaba «' + TX + '»)');
    chequeo(/no conozco/.test(ct.largo || '') && (ct.largo || '').includes(TX.slice(0, 60)), 'cartel.largo ' + ct.largo);
    chequeo(LOG().some((l) => l.includes('✗ ' + id + ': Flow mostró un error que no conozco: «' + TX + '»') && /avisos_flow\.pasajero/.test(l) && /avisos_flow\.politicas/.test(l)), 'registro sin el texto exacto + la pista: ' + ultimas(8));
    chequeo(LOG().some((l) => l.includes('· aviso de Flow (desconocida) en ' + id)), 'registro sin «aviso de Flow (desconocida)»: ' + ultimas(8));
    chequeo(prog(id).estado === 'error', id + ' no quedó en error: ' + JSON.stringify(prog(id)).slice(0, 200));
    chequeo(rechazosVentana() === 0, 'contó como rechazo: ventana ' + rechazosVentana());
    chequeo(AVISOS.slice(nAv).some((x) => x.id === 'colaflow-rara'), 'sin la notificación colaflow-rara: ' + AVISOS.slice(nAv).map((x) => x.id).join(','));
    const n0 = ENVIOS.length;
    await esperar(3000);
    chequeo(estado() === 'pausa' && ENVIOS.length === n0, 'mandó en la pausa: ' + (ENVIOS.length - n0));
    const r = await panel('seguir');
    chequeo(r && r.ok, 'Seguir del panel: ' + JSON.stringify(r));
    await esperar(600);
    chequeo(!run().cartel, 'K8: el cartel quedó tras el Seguir: ' + JSON.stringify(run().cartel));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado tras el Seguir');
    chequeo(prog(id).estado === 'error' && ENVIOS.length === 3, 'tras el Seguir: ' + id + ' ' + prog(id).estado + ' · envíos ' + ENVIOS.length + ' (no se reenvía solo)');
    verdadOk();
    return id + ' en error · cartel ' + ct.corto + ' «' + String(ct.flow).slice(0, 50) + '» · tras Seguir ' + estado();
  },

  // E4: «Queued» con ✕ antes del % → la fila dice «en cola de Flow», después «generándose · 20 %»; nunca rara ni alarma ni pausa
  async 'clases-queued'() {
    await cargar({ ugc: 1 });
    FLOW.alEnviar = (g) => (g === 1 ? { queued: 4000, pcts: [20, 60], pctMs: 1500, dura: 9000 } : null);
    const v = vigia();
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    v.parar();
    const [it] = items();
    const ts = v.de(it.id);
    chequeo(ts.includes('en cola de Flow'), 'la fila nunca dijo «en cola de Flow»: ' + ts.join(' | '));
    chequeo(ts.some((t) => /^generándose · 20 %/.test(t)), 'la fila nunca dijo «generándose · 20 %»: ' + ts.join(' | '));
    chequeo(ts.indexOf('en cola de Flow') < ts.findIndex((t) => /^generándose · 20 %/.test(t)), 'el orden: ' + ts.join(' | '));
    chequeo(!AVISOS.some((x) => /^colaflow-pct-/.test(x.id)), 'alarma del % en Queued: ' + AVISOS.map((x) => x.id).join(','));
    chequeo(!v.pausa, 'pausó: ' + LOG().filter((l) => /PAUSA/.test(l)).join(' | '));
    chequeo(BAJADO.length === 3, 'bajados ' + BAJADO.length);
    verdadOk();
    return ts.filter((t) => /cola|generándose/.test(t)).join(' → ').slice(0, 200);
  },

  // E5: el % de cada tarjeta llega a la fila (y a g_vid.pcts, lo que lee el puente) mientras cambia: 5 → 37 → 80
  async 'clases-pct'() {
    await cargar({ ugc: 1 });
    FLOW.alEnviar = (g) => (g === 1 ? { pcts: [5, 37, 80], pctMs: 2500, dura: 9000 } : null);
    const v = vigia();
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    v.parar();
    const [it] = items();
    const ts = v.de(it.id);
    chequeo(ts.some((t) => /^generándose · 37 %/.test(t)), 'la fila nunca dijo «37 %»: ' + ts.join(' | '));
    chequeo(ts.some((t) => /^generándose · 80 %/.test(t)), 'la fila nunca dijo «80 %»: ' + ts.join(' | '));
    chequeo((v.pcts.get(it.id) || new Set()).has(37), 'g_vid.pcts nunca tuvo 37: ' + [...(v.pcts.get(it.id) || [])].join(','));
    chequeo(!v.pausa && !AVISOS.some((x) => /^colaflow-pct-/.test(x.id)), 'pausa ' + v.pausa + ' · avisos ' + AVISOS.map((x) => x.id).join(','));
    verdadOk();
    return ts.filter((t) => /generándose/.test(t)).map((t) => t.replace(/ · (\d+ %) · \1 · \1/, ' · $1 ×3')).join(' → ');
  },

  // E6: el % quieto (3 s en la prueba) → UNA línea «⚠ … en 37 % (no pauso)», UNA notificación pct-<id>, la fila con «⚠»; el %
  // se mueve (52) y se rearma: otra notificación. Nunca pausa
  async 'clases-pct-quieto'() {
    await cargar({ ugc: 1 });
    FLOW.alEnviar = (g) => (g === 1 ? { pcts: [37, 52], pctMs: 6000, dura: 13000 } : null);
    const v = vigia();
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    v.parar();
    const [it] = items();
    const nots = AVISOS.filter((x) => x.id === 'colaflow-pct-' + it.id);
    chequeo(nots.length === 2, 'notificaciones del % quieto: ' + nots.length + ' (esperaba 2: 37 y, rearmada, 52) · ' + nots.map((x) => x.t + ' ' + x.message).join(' | '));
    chequeo(nots.every((x) => !x.requireInteraction), 'la notificación del % pide interacción');
    const l37 = LOG().filter((l) => l.includes('⚠ ' + it.id + ': ') && / en 37 % \(no pauso\)/.test(l));
    const l52 = LOG().filter((l) => l.includes('⚠ ' + it.id + ': ') && / en 52 % \(no pauso\)/.test(l));
    chequeo(l37.length === 1 && l52.length === 1, 'líneas del % quieto: 37 ×' + l37.length + ' · 52 ×' + l52.length + ' · ' + LOG().filter((l) => /no pauso/.test(l)).join(' | '));
    const ts = v.de(it.id);
    chequeo(ts.some((t) => /^generándose · 37 %.* · ⚠ .* en 37 %$/.test(t)), 'la fila nunca mostró «⚠ … en 37 %»: ' + ts.join(' | '));
    chequeo(!v.pausa, 'PAUSÓ por el % quieto: ' + LOG().filter((l) => /PAUSA/.test(l)).join(' | '));
    verdadOk();
    return 'avisos ' + nots.length + ' · ' + (l37[0] || '').replace(/^.*?⚠/, '⚠').slice(0, 80) + ' · ' + (ts.find((t) => /⚠/.test(t)) || '').slice(0, 80);
  },

  // E7: actividad inusual VIEJA a la vista al arrancar (una tarjeta de la grilla, un aviso con role y el texto suelto de la página)
  // → no cuenta (base del inusual): los ítems corren y terminan, sin freno (en la T3, sin BLOQUEO)
  async 'clases-inusual-viejo'() {
    const t = d.createElement('div');
    t.className = 'tile';
    t.innerHTML = htmlNodos(['Failed', ['We noticed some unusual activity. Please visit the ', { a: 'Help Center' }, ' for more information.']]);
    $('#grilla').prepend(t);
    const al = aviso('alert', 'We noticed some unusual activity. Please visit the Help Center for more information.');
    const p = d.createElement('p');
    p.textContent = 'Detectamos actividad inusual en esta red.';
    d.body.appendChild(p);
    await recargar();   // la pestaña ya los mostraba antes de que la extensión se cargara
    await cargar({ ugc: 2 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'frenado', 150e3, 'terminado');
    chequeo(estado() === 'terminado' && !store.frenoCuenta, 'FRENÓ por el inusual viejo: ' + estado() + ' · ' + JSON.stringify(store.frenoCuenta || null));
    chequeo(logTiene(/· actividad inusual ya a la vista al arrancar \([23]\): no la cuento/), 'el registro no anota la base del inusual: ' + ultimas(10));
    chequeo(ENVIOS.length === 2 && BAJADO.length === 6, 'envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length);
    verdadOk();
    al.el.remove();
    return 'base: «' + (LOG().find((l) => /ya a la vista al arrancar/.test(l)) || '').replace(/^.*?· /, '').slice(0, 70) + '» · ' + estado();
  },

  // E8 (regresión 26-10): «unusual traffic» (/sorry/), «verificá que sos vos» y el iframe de /sorry/ → FRENO de cuenta, clase
  // 'cuenta' (no 'inusual'); sólo el panel sigue
  async 'clases-freno-cuenta'() {
    await cargar({ ugc: 4, aLaVez: 1 });
    const A = {};
    FLOW.alEnviar = (g) => {
      if (g === 1) return { alClic: () => { A[1] = aviso('alert', 'Our systems have detected unusual traffic from your computer network.'); } };
      if (g === 2) return { alClic: () => { A[2] = aviso('alert', 'Verificá que sos vos para seguir usando Flow.'); } };
      if (g === 3) return { alClic: () => { A[3] = aviso('', '', { tag: 'iframe', attrs: { src: 'https://www.google.com/sorry/index?continue=https%3A%2F%2Flabs.google%2Ffx%2Ftools%2Fflow', 'data-maq-w': '420', 'data-maq-h': '520' } }); } };
      return null;
    };
    await panel('empezar');
    const dijo = [];
    for (const [k, que] of [[1, 'unusual traffic'], [2, 'verificá que sos vos'], [3, 'iframe /sorry/']]) {
      if (!(await hasta(() => A[k], 90e3, que + ': puesto'))) return '';
      if (k < 3) await frenoDeCuenta(A[k], que);
      else {
        await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, que + ': freno de cuenta');
        await esperar(1500);
        quietoTras(A[k], que);
      }
      const fc = store.frenoCuenta || {};
      chequeo(fc.clase === 'cuenta', que + ': frenoCuenta.clase = ' + fc.clase + ' (esperaba cuenta)');
      dijo.push(que + ' → ' + (fc.clase || '?'));
      A[k].el.remove();
      const r = await panel('seguir');
      chequeo(r && r.ok, que + ': Seguir del panel: ' + JSON.stringify(r));
      await hasta(() => !store.frenoCuenta && estado() !== 'frenado', 15e3, que + ': sigue tras el Seguir del panel');
    }
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(!logTiene(/clase: inusual/), 'el registro dice «clase: inusual»: ' + LOG().filter((l) => /⛔/.test(l)).join(' | '));
    chequeo(ENVIOS.length === 4, 'envíos ' + ENVIOS.length);
    verdadOk();
    return dijo.join(' · ') + ' · ' + estado();
  },

  // J1 (regla 05-11 a): un texto nuevo de Flow → pausa con la pista; Leandro lo suma a avisos_flow.pasajero, recarga y sigue →
  // el MISMO texto en el envío siguiente ya es pasajero: (0.7.2 T2) se REINTENTA (reintento 1 de 10) y sale bien, sin pausa
  async 'clases-json-pasajero'() {
    const N = ['Failed', 'Flow tuvo un hipo (código 42).'];
    const TX = textoDe(N);
    await cargar({ ugc: 3, aLaVez: 1 });
    FLOW.alEnviar = (g) => (g === 1 || g === 2 ? { nodos: N } : null);
    await panel('empezar');
    if (!(await hasta(() => estado() === 'pausa', 60e3, 'pausa por el texto nuevo'))) return '';
    const i1 = (itemDeG(1) || {}).id;
    chequeo((run().cartel || {}).clave === 'rara' && (run().cartel || {}).flow === TX, 'cartel ' + JSON.stringify(run().cartel));
    chequeo(LOG().some((l) => l.includes('«' + TX + '»') && /avisos_flow\.pasajero/.test(l)), 'sin el texto exacto + la pista: ' + ultimas(6));
    V2J.avisos_flow.pasajero = V2J.avisos_flow.pasajero.concat('flow tuvo un hipo');   // lo que hace Leandro con la pista
    await recargar();
    await esperar(1500);
    const r = await panel('seguir');
    chequeo(r && r.ok, 'Seguir tras recargar: ' + JSON.stringify(r));
    const v = vigia();
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    v.parar();
    const i2 = (itemDeG(2) || {}).id;
    chequeo(i2 && i2 !== i1, 'el 2.º envío es de ' + i2);
    const it2 = items().find((x) => x.id === i2);
    chequeo(prog(i2).estado === 'hecho' && !prog(i2).rechazo && it2 && envDe(it2, true) === 2, i2 + ': ' + JSON.stringify({ estado: prog(i2).estado, rechazo: prog(i2).rechazo, envios: it2 && envDe(it2, true) }) + ' (esperaba hecho tras UN reintento)');
    chequeo(LOG().some((l) => l.includes('· aviso de Flow (pasajero) en ' + i2 + ': «' + TX + '»')), 'sin «aviso de Flow (pasajero)»: ' + LOG().filter((l) => /aviso de Flow/.test(l)).join(' | '));
    chequeo(LOG().some((l) => l.includes('↻ ' + i2 + ': Flow dijo «' + TX + '» (fallo pasajero) → lo reenvío a las ') && l.endsWith('(reintento 1 de 10)')), 'sin el reintento 1 de 10: ' + ultimas(8));
    chequeo(!LOG().some((l) => l.includes('✗ RECHAZO de Flow · ' + i2)), 'lo rechazó: ' + ultimas(8));
    chequeo(!v.pausa, 'pausó con el texto ya en el json: ' + LOG().filter((l) => /PAUSA/.test(l)).slice(-2).join(' | '));
    chequeo(ENVIOS.length === 4, 'envíos ' + ENVIOS.length + ' (esperaba 4: los 3 + el reintento de ' + i2 + ')');
    return i1 + ': pausa «' + TX + '» → json → ' + i2 + ': pasajero → reintento 1 de 10 → hecho · ' + estado();
  },

  // J2 (regla 05-11 a, §2.14): Flow renombra el LP a «… [Prioridad baja]»; el json (sel.modelo.gratis / lp_nombre) lo sigue → el
  // video sale con el LP nuevo, a 0, sin pasar por «Lower Priority»
  async 'clases-json-lp'() {
    const nombreM = (m) => m.getAttribute('data-m') || m.textContent.trim();
    const ren = new W.MutationObserver(() => {
      for (const m of [...d.querySelectorAll('#mm [role=menuitem]')]) {
        if (!/Lower Priority/.test(nombreM(m))) continue;
        if (m.hasAttribute('data-m')) m.setAttribute('data-m', m.getAttribute('data-m').replace('Lower Priority', 'Prioridad baja'));
        m.textContent = m.textContent.replace('Lower Priority', 'Prioridad baja');
      }
    });
    ren.observe($('#mm'), { childList: true, subtree: true });
    Object.defineProperty(PRECIOS, 'lite', { configurable: true, enumerable: true, get: () => (/Prioridad baja/.test(modelo) ? 0 : 10) });
    await cargar({ ugc: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    ren.disconnect();
    const linea = LOG().find((l) => /🎬 video/.test(l)) || '';
    chequeo(videos().length === 1 && videos()[0].modelo === LP_NUEVO && videos()[0].costo === 0, 'videos ' + JSON.stringify(videos().map((e) => [e.modelo, e.costo])));
    chequeo(linea.includes(LP_NUEVO) && !/Lower Priority|no se pudo poner|no lo ofrece/.test(linea), '🎬: ' + linea);
    chequeo(!logTiene(/Lower Priority/), 'el registro nombra «Lower Priority»: ' + LOG().filter((l) => /Lower Priority/.test(l)).join(' | '));
    chequeo(!logTiene(/⏸ MODELO/), 'pausó por el modelo: ' + ultimas(4));
    verdadOk();
    return linea.replace(/^.*?🎬/, '🎬').slice(0, 140);
  },

  // J2-b: la MARCA del LP también sale del json (lp_nombre): con el LP renombrado a 50 y «Veo 3.1 - Lite» a 10 (sólo esos dos en el
  // menú), probar Lite tiene que CAMBIAR el modelo (el botón muestra el LP nuevo, que contiene «Veo 3.1 - Lite») → sale Lite a 10
  async 'clases-json-lp-marca'() {
    const nombreM = (m) => m.getAttribute('data-m') || m.textContent.trim();
    const ren = new W.MutationObserver(() => {
      for (const m of [...d.querySelectorAll('#mm [role=menuitem]')]) {
        const n = nombreM(m);
        if (/Lower Priority/.test(n)) {
          if (m.hasAttribute('data-m')) m.setAttribute('data-m', m.getAttribute('data-m').replace('Lower Priority', 'Prioridad baja'));
          m.textContent = m.textContent.replace('Lower Priority', 'Prioridad baja');
        } else if (/^(Veo|Omni)/.test(n) && !/^Veo 3\.1 - Lite( \[Prioridad baja\])?$/.test(n)) m.remove();
      }
    });
    ren.observe($('#mm'), { childList: true, subtree: true });
    Object.defineProperty(PRECIOS, 'lite', { configurable: true, enumerable: true, get: () => (/Prioridad baja/.test(modelo) ? 50 : 10) });
    await cargar({ ugc: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    ren.disconnect();
    const linea = LOG().find((l) => /🎬 video/.test(l)) || '';
    chequeo(videos().length === 1 && videos()[0].modelo === 'Veo 3.1 - Lite' && videos()[0].costo === 10, 'videos ' + JSON.stringify(videos().map((e) => [e.modelo, e.costo])) + ' (esperaba Veo 3.1 - Lite a 10)');
    chequeo(/: Veo 3\.1 - Lite · 10 /.test(linea) && linea.includes(LP_NUEVO + ' 50'), '🎬: ' + linea);
    verdadOk();
    return linea.replace(/^.*?🎬/, '🎬').slice(0, 160);
  },
  // (prueba real 05-11) las tarjetas de VIDEO dicen «generando 3 %» en UN nodo: es «en curso» y el número sale igual (progreso_regex
  // del json); nunca tarjeta rara ni pausa
  async 'clases-pct-generando'() {
    await cargar({ ugc: 1 });
    FLOW.alEnviar = (g) => (g === 1 ? { pcts: [3, 41, 77], pctMs: 2500, dura: 9000, pctPre: 'generando ' } : null);
    const v = vigia();
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    v.parar();
    const [it] = items();
    const ts = v.de(it.id);
    chequeo(ts.some((t) => /^generándose · 41 %/.test(t)), 'la fila nunca dijo «41 %» (con «generando 41 %» en la tarjeta): ' + ts.join(' | '));
    chequeo((v.pcts.get(it.id) || new Set()).has(77), 'g_vid.pcts nunca tuvo 77: ' + [...(v.pcts.get(it.id) || [])].join(','));
    chequeo(!v.pausa && !logTiene(/no conozco|DUDOSO/), 'pausa ' + v.pausa + ' · ' + ultimas(6));
    chequeo(videos().length === 1, 'videos ' + videos().length + ' (1)');
    verdadOk();
    return ts.filter((t) => /generándose/.test(t)).map((t) => t.replace(/ · (\d+ %) · \1 · \1/, ' · $1 ×3')).join(' → ');
  },

  // (prueba real 05-11, lang es) al bajar, Flow muestra «Descargando tu vídeo… Cerrar» y «check_circle ¡Tu vídeo se ha descargado!
  // Cerrar» (con role=status): avisos_flow.informativos → ni pausa, ni pasajero, ni «· aviso de Flow» en el registro
  async 'clases-informativos'() {
    await cargar({ ugc: 1 });
    const toast = (html) => { const el = d.createElement('div'); el.setAttribute('role', 'status'); el.className = 'toast'; el.innerHTML = html; d.body.appendChild(el); TOASTS.push(el); NOTAS.push(seg() + ' TOAST informativo'); };
    FLOW.alEnviar = (g) => (g === 1 ? { alClic: () => {
      setTimeout(() => toast('<span>Descargando tu vídeo…</span><button>Cerrar</button>'), 1500);
      setTimeout(() => toast('<mat-icon>check_circle</mat-icon><span>¡Tu vídeo se ha descargado!</span><button>Cerrar</button>'), 3000);
    } } : null);
    const v = vigia();
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    v.parar();
    chequeo(TOASTS.filter((t) => t.isConnected).length >= 2, 'los avisos informativos no quedaron a la vista (la prueba no prueba nada)');
    chequeo(!v.pausa, 'pausó con los avisos informativos: ' + ultimas(6));
    chequeo(!logTiene(/[Dd]escarg(ando tu|ado!)/), 'los anotó como aviso: ' + LOG().filter((l) => /escarg/.test(l)).join(' | '));
    chequeo(!logTiene(/pasajero|reintento \d+ de/), 'los tomó como pasajero: ' + ultimas(6));
    chequeo(videos().length === 1 && BAJADO.length === 3, 'videos ' + videos().length + ' · bajados ' + BAJADO.length);
    verdadOk();
    return 'informativos a la vista ' + TOASTS.filter((t) => t.isConnected).length + ' · ' + estado();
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
