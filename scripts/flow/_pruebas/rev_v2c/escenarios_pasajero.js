// ---------------- escenarios del grupo «pasajero» (0.7.2 T2, BRIEF-072 §2.2 y §5): el FALLO PASAJERO de Flow («Oops, something
// went wrong!», «Sorry, this video failed to generate») se reintenta hasta 10 veces, por la caja del prompt, con la espera contada
// desde que se VIO la falla; no suma en 3 de 5 (el rechazo final sí: Leandro 05-11, #1); no traba a los demás; el ×3 parcial no se
// reintenta (#2); el k vive en el storage (sobrevive a la recarga).
//   P1 pas-uno · P2 pas-diez · P3 pas-ventana · P4 pas-sigue · P5 pas-parcial · P6 pas-recarga · P7 pas-video-sorry, pas-rara
//   N1 pas-nada-imagen · N2 pas-nada-imagen-dos · N3 pas-nada-video (la imagen sin nada se reenvía sola UNA vez; el video nunca)
// Calendario de prueba (arnés): pasajero_esperas_s [1,1,1,2,2,3,3,3,3,3]; P1, P4 y P6 lo pisan abajo para que la espera se mida.

if (MODO === 'pas-uno') V2J.pasajero_esperas_s = [12, 1, 1, 1, 1, 1, 1, 1, 1, 1];   // P1: 12 s (preparar un envío lleva ~5 s: uno inmediato sale a ~6 s)
if (MODO === 'pas-sigue') V2J.pasajero_esperas_s = [25, 1, 1, 1, 1, 1, 1, 1, 1, 1];   // P4: 25 s de espera, los otros dos salen en el medio
if (MODO === 'pas-recarga') V2J.pasajero_esperas_s = [2, 6, 1, 1, 1, 1, 1, 1, 1, 1];   // P6: se recarga en medio de la 2.ª (6 s)
// (coordinador 05-11, real 03:46) la IMAGEN sin nada en Flow se reenvía sola UNA vez: la mirada de `reintentar` dice «no salió nada»
// a los vistazo_nada_s del clic (60 s de fábrica; 15 en la prueba, con espera_arranque_s 10 del arnés)
if (/^pas-nada-/.test(MODO)) V2J.vistazo_nada_s = 15;
V2J.reenvio_imagen_nada = true;   // (0.7.2 T3) el de fábrica (el arnés lo apaga para las suites de los dudosos de antes de T2)

const LOG = () => (store.log || []).map((l) => String(l).replace(/^\d\d:\d\d:\d\d /, ''));   // sin la hora del renglón
const ultimas = (n) => LOG().slice(-(n || 6)).join(' | ').slice(0, 900);
const deItem = (prompt) => items().find((i) => i.prompt_video === prompt || i.prompt_imagen === prompt) || null;
const enviosDe = (id) => ENVIOS.filter((e) => (deItem(e.prompt) || {}).id === id);
const rechazosVentana = () => (run().ventana || []).filter((x) => x.rechazo);
const OOPS = ['Failed', 'Oops, something went wrong!', 'You have not been charged for this generation.'];
const OOPS_TX = 'Failed Oops, something went wrong! You have not been charged for this generation.';
const SORRY = ['Sorry, this video failed to generate.'];
const AV6 = ['Failed', ['This prompt might violate our ', { a: 'policies' }, ' about generating prominent people. Please try a different prompt or send feedback.']];
const reLinea = (id, tx, k, n) => new RegExp('^↻ ' + id + ': Flow dijo «' + tx.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '» \\(fallo pasajero(, no se cobró)?\\) → lo reenvío a las \\d\\d:\\d\\d:\\d\\d \\(reintento ' + k + ' de ' + n + '\\)$');
// cada archivo bajado es de SU ítem (verdadOk sin el «cada prompt UNA vez»: acá el reintento repite el prompt a propósito)
function archivosOk() {
  const porV = new Map(items().map((i) => [i.prompt_video, i.id]));
  const porI = new Map(items().map((i) => [i.prompt_imagen, i.id]));
  for (const b of BAJADO) {
    const id = (/([^/]+?)__v\d+\.\w+$/.exec(b.final) || [0, '?'])[1];
    const de = b.verdad && (b.verdad.video ? porV.get(b.verdad.prompt) : porI.get(b.verdad.prompt));
    chequeo(de === id, `ARCHIVO EQUIVOCADO ${b.final} es de ${de}`);
  }
}
// cada 100 ms: cuándo terminó cada envío en la Flow falsa (G.listo), el texto de cada fila, el msg del run, pausas, errores
const TENV = {};   // g → Date.now() del clic (lo anota el plan de la Flow falsa)
function vigia() {
  const o = { pausa: null, textos: new Map(), msgs: new Set(), listo: {}, error: {} };
  const iv = setInterval(() => {
    if (estado() === 'pausa' && !o.pausa) o.pausa = Date.now();
    if (run().msg) o.msgs.add(estado() + '|' + run().msg);
    for (const it of items()) {
      const p = prog(it.id);
      if (!o.textos.has(it.id)) o.textos.set(it.id, new Set());
      o.textos.get(it.id).add(CF.estadoTexto(p, it));
      if (p.estado === 'error' && !o.error[it.id]) o.error[it.id] = Date.now();
    }
    for (const [g, G] of GENS) if (G.listo && !o.listo[g]) o.listo[g] = Date.now();
  }, 100);
  o.parar = () => clearInterval(iv);
  o.de = (id) => [...(o.textos.get(id) || [])];
  return o;
}
// el plan por envío: fn(item, vez) → plan de la Flow falsa (vez = 1.ª, 2.ª… vez que sale ESE ítem)
function planPorItem(fn) {
  const veces = {};
  FLOW.alEnviar = (g, info) => {
    TENV[g] = Date.now();
    const it = deItem(info.prompt);
    const id = it ? it.id : '?';
    veces[id] = (veces[id] || 0) + 1;
    return fn(it, veces[id], g) || null;
  };
}
// el hueco entre la falla (la Flow falsa terminó el envío g) y el próximo clic de ESE ítem (ms)
const hueco = (v, g, g2) => (TENV[g2] && v.listo[g] ? TENV[g2] - v.listo[g] : null);
const gsDe = (id) => ENVIOS.filter((e) => (deItem(e.prompt) || {}).id === id).map((e) => e.g);

const E = {
  // P1: «Oops, something went wrong!» (título + no se cobró) y después OK → UN reintento, a ≥ 12 s de la falla (la espera de la prueba),
  // por la caja del prompt (clics en el ↻ = 0); la fila y el msg dicen «⏳ fallo pasajero de Flow (no cobra): reintento 1 de 10 a las»;
  // no suma en la ventana; ninguna notificación (ni pasajero ni rechazo); al salir, se borra el reintento
  async 'pas-uno'() {
    await cargar({ ugc: 1, aLaVez: 1 });
    const it = items()[0];
    planPorItem((x, vez) => (vez === 1 ? { nodos: OOPS, dura: 2000 } : null));
    const v = vigia();
    let fotoR = null;
    await panel('empezar');
    await hasta(() => (prog(it.id).reintento || {}).k === 1, 60e3, 'el reintento 1 anotado');
    try { const f = await SW.actual.ctx.foto(); fotoR = (f.items.find((x) => x.id === it.id) || {}).reintento || null; } catch (e) { fotoR = 'EXC ' + e.message; }
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    v.parar();
    const gs = gsDe(it.id);
    chequeo(gs.length === 2, 'envíos de ' + it.id + ': ' + gs.length + ' (esperaba 2: el original y UN reintento)');
    const h = hueco(v, gs[0], gs[1]);
    chequeo(h !== null && h >= 11800, 'el reintento salió a ' + h + ' ms de la falla (esperaba ≥ 12000: pasajero_esperas_s[0], contada desde que se vio)');
    chequeo(LOG().some((l) => l.includes('· aviso de Flow (pasajero) en ' + it.id + ': «' + OOPS_TX + '» (no se cobró)')), 'sin «aviso de Flow (pasajero)»: ' + LOG().filter((l) => /aviso de Flow/.test(l)).join(' | '));
    chequeo(LOG().some((l) => reLinea(it.id, OOPS_TX, 1, 10).test(l) && /, no se cobró\)/.test(l)), 'sin «↻ … (reintento 1 de 10)»: ' + ultimas(8));
    chequeo(LOG().some((l) => l.startsWith('· ' + it.id + ': salió en el reintento 1 de 10')), 'sin «salió en el reintento 1 de 10»: ' + ultimas(8));
    chequeo(v.de(it.id).some((t) => /^⏳ fallo pasajero de Flow \(no cobra\): reintento 1 de 10 a las \d\d:\d\d$/.test(t)), 'la fila nunca dijo el reintento: ' + v.de(it.id).join(' | '));
    chequeo([...v.msgs].some((m) => /^espera\|⏳ fallo pasajero de Flow \(no cobra\): .*reintento 1 de 10 a las \d\d:\d\d/.test(m)), 'el estado nunca dijo que espera el reintento: ' + [...v.msgs].slice(-4).join(' | '));
    chequeo(fotoR && fotoR.k === 1 && fotoR.n === 10 && /^\d{4}-\d\d-\d\d \d\d:\d\d:\d\d$/.test(fotoR.a_las || ''), '/estado (foto) sin el reintento: ' + JSON.stringify(fotoR));
    chequeo(!REHACER.some((x) => !x.maq), 'tocó el ↻ de la tarjeta ' + REHACER.length + ' vez/veces (se reenvía SÓLO por la caja del prompt)');
    chequeo(prog(it.id).estado === 'hecho' && !prog(it.id).reintento, it.id + ': ' + JSON.stringify({ estado: prog(it.id).estado, reintento: prog(it.id).reintento }));
    chequeo(rechazosVentana().length === 0 && !v.pausa, 'ventana ' + JSON.stringify(run().ventana) + ' · pausa ' + !!v.pausa);
    chequeo(!AVISOS.some((x) => /^colaflow-(pasajero|rechazo)/.test(x.id)), 'notificó: ' + AVISOS.map((x) => x.id).join(','));
    chequeo(BAJADO.length === 3, 'bajados ' + BAJADO.length + ' (esperaba 3)');
    archivosOk();
    return it.id + ': falla → reintento a ' + (h / 1000).toFixed(1) + ' s → OK · ' + estado();
  },

  // P2: pasajero SIEMPRE → exactamente 10 reintentos (11 envíos), con el calendario [1,1,1,2,2,3,3,3,3,3] (las de 3 s, más largas que
  // las de 1 s), y después el rechazo final: «✗ … rechazado tras 10 reintentos (Flow: «…»)», UNA notificación pasajero-<id>, suma 1
  // en la ventana (#1) y no hay notificación de rechazo común
  async 'pas-diez'() {
    await cargar({ ugc: 1, aLaVez: 1 });
    const it = items()[0];
    planPorItem(() => ({ nodos: OOPS, dura: 1200 }));
    const v = vigia();
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 240e3, 'terminado');
    v.parar();
    const gs = gsDe(it.id);
    chequeo(gs.length === 11, 'envíos de ' + it.id + ': ' + gs.length + ' (esperaba 11: el original y 10 reintentos)');
    const huecos = gs.slice(1).map((g2, k) => hueco(v, gs[k], g2));
    const cal = [1, 1, 1, 2, 2, 3, 3, 3, 3, 3];
    huecos.forEach((h, k) => chequeo(h !== null && h >= cal[k] * 1000 - 200, 'reintento ' + (k + 1) + ' a ' + h + ' ms de la falla (esperaba ≥ ' + cal[k] * 1000 + ')'));
    const prom = (xs) => xs.reduce((s, x) => s + x, 0) / xs.length;
    const dif = prom(huecos.slice(5, 10)) - prom(huecos.slice(0, 3));
    chequeo(dif >= 1400, 'las esperas de 3 s no son más largas que las de 1 s (diferencia ' + Math.round(dif) + ' ms): ¿intervalo fijo?');
    for (let k = 1; k <= 10; k++) chequeo(LOG().filter((l) => reLinea(it.id, OOPS_TX, k, 10).test(l)).length === 1, 'línea del reintento ' + k + ' de 10: ' + LOG().filter((l) => l.startsWith('↻ ' + it.id)).length + ' líneas ↻');
    chequeo(!LOG().some((l) => /reintento 11 de/.test(l)), 'hubo un reintento 11');
    chequeo(LOG().some((l) => l === '✗ ' + it.id + ': rechazado tras 10 reintentos (Flow: «' + OOPS_TX + '»)'), 'sin el rechazo final: ' + ultimas(6));
    const p = prog(it.id);
    chequeo(p.estado === 'error' && p.rechazo && !p.reintento && /falló 11 veces seguidas/.test(p.error || ''), it.id + ': ' + JSON.stringify({ estado: p.estado, rechazo: p.rechazo, reintento: p.reintento, error: p.error }));
    const nots = AVISOS.filter((x) => x.id === 'colaflow-pasajero-' + it.id);
    chequeo(nots.length === 1 && /Flow falló 11 veces seguidas con «/.test(nots[0].message || '') && /rechazado/.test(nots[0].title || ''), 'notificación pasajero-<id>: ' + JSON.stringify(nots.map((x) => [x.title, x.message])));
    chequeo(!AVISOS.some((x) => x.id === 'colaflow-rechazo'), 'notificó además el rechazo común: ' + AVISOS.map((x) => x.id).join(','));
    chequeo(rechazosVentana().length === 1, 'el rechazo final suma ' + rechazosVentana().length + ' en la ventana (esperaba 1)');
    chequeo(!REHACER.some((x) => !x.maq), 'tocó el ↻ de una tarjeta');
    return gs.length + ' envíos · huecos ' + huecos.map((h) => (h / 1000).toFixed(1)).join('/') + ' s · ' + estado();
  },

  // P3: 3 ítems con UN pasajero (después OK) + 3 de políticas (+ 1 que queda) → la pausa de «3 rechazos de 5» salta recién con el 3.º de políticas:
  // los pasajeros no suman (antes del 3.º de políticas, nunca hubo pausa)
  async 'pas-ventana'() {
    await cargar({ ugc: 7, aLaVez: 1 });   // el 7.º queda pendiente: con la pausa no sale (sin él, la lista terminaría en vez de pausar)
    const ids = items().map((i) => i.id);
    planPorItem((x, vez) => {
      const k = ids.indexOf(x && x.id);
      if (k <= 2) return vez === 1 ? { nodos: OOPS, dura: 1500 } : { dura: 1500 };
      if (k <= 5) return { nodos: AV6, dura: 1500 };
      return { dura: 1500 };
    });
    const v = vigia();
    await panel('empezar');
    await hasta(() => estado() === 'pausa', 150e3, 'la pausa de 3 rechazos de 5');
    await esperar(1500);
    v.parar();
    const pol = ids.slice(3, 6);
    const tPol = pol.map((id) => v.error[id] || null);
    chequeo(tPol.every(Boolean), 'no se rechazaron los 3 de políticas: ' + JSON.stringify(pol.map((id) => prog(id).estado)));
    const ultimo = Math.max(...tPol.filter(Boolean));
    chequeo(v.pausa && v.pausa >= ultimo - 50, 'la pausa saltó ANTES del 3.º rechazo de políticas (' + (v.pausa ? ((v.pausa - ultimo) / 1000).toFixed(1) + ' s' : 'sin pausa') + ')');
    const ven = rechazosVentana().map((x) => x.id).sort();
    chequeo(JSON.stringify(ven) === JSON.stringify(pol.slice().sort()), 'en la ventana como rechazo: ' + JSON.stringify(ven) + ' (esperaba sólo los de políticas ' + JSON.stringify(pol) + ')');
    chequeo((run().cartel || {}).clave === 'rechazo' && /3 rechazos de 5/.test((run().cartel || {}).corto || ''), 'cartel ' + JSON.stringify(run().cartel));
    const pas = ids.slice(0, 3);
    for (const id of pas) chequeo(LOG().some((l) => reLinea(id, OOPS_TX, 1, 10).test(l)), id + ': sin su reintento 1 de 10');
    chequeo(pas.every((id) => !prog(id).rechazo), 'un pasajero quedó como rechazo: ' + JSON.stringify(pas.map((id) => [prog(id).estado, prog(id).rechazo])));
    return 'pausa tras ' + pol.join(', ') + ' · ventana ' + ven.join(',') + ' · pasajeros ' + pas.map((id) => prog(id).estado).join('/');
  },

  // P4: mientras uno espera su reintento (25 s), los otros salen: sus clics caen ENTRE la falla y el reintento
  async 'pas-sigue'() {
    await cargar({ ugc: 3, aLaVez: 1 });
    const [a, b, c] = items();
    planPorItem((x, vez) => (x && x.id === a.id && vez === 1 ? { nodos: OOPS, dura: 1500 } : { dura: 1500 }));
    const v = vigia();
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    v.parar();
    const ga = gsDe(a.id), gb = gsDe(b.id), gc = gsDe(c.id);
    chequeo(ga.length === 2 && gb.length === 1 && gc.length === 1, 'envíos ' + JSON.stringify([ga, gb, gc]));
    const falla = v.listo[ga[0]], re = TENV[ga[1]];
    chequeo(re - falla >= 24800, 'el reintento salió a ' + (re - falla) + ' ms (esperaba ≥ 25000)');
    for (const [it, g] of [[b, gb[0]], [c, gc[0]]]) chequeo(TENV[g] > falla && TENV[g] < re, it.id + ' no salió durante la espera de ' + a.id + ' (clic ' + ((TENV[g] - falla) / 1000).toFixed(1) + ' s tras la falla; reintento a ' + ((re - falla) / 1000).toFixed(1) + ' s)');
    chequeo([a, b, c].every((it) => prog(it.id).estado === 'hecho'), 'estados ' + [a, b, c].map((it) => prog(it.id).estado).join('/'));
    archivosOk();
    return b.id + ' y ' + c.id + ' a ' + [gb[0], gc[0]].map((g) => ((TENV[g] - falla) / 1000).toFixed(1)).join(' y ') + ' s; reintento de ' + a.id + ' a ' + ((re - falla) / 1000).toFixed(1) + ' s · ' + estado();
  },

  // P5: ×3 con 1 tarjeta pasajero y 2 bien → PARCIAL (sigue con 2), sin reintento (#2)
  async 'pas-parcial'() {
    await cargar({ ugc: 1, aLaVez: 1 });
    const it = items()[0];
    planPorItem(() => ({ nodos: OOPS, fallan: [0], dura: 2000 }));
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    await esperar(2500);   // un reintento (1 s) tendría tiempo de salir
    chequeo(gsDe(it.id).length === 1, 'envíos de ' + it.id + ': ' + gsDe(it.id).length + ' (esperaba 1: el parcial no se reintenta)');
    chequeo(LOG().some((l) => l.startsWith('⚠ ' + it.id + ': 1 de 3 fallaron («' + OOPS_TX + '», pasajero): sigo con 2')), 'sin «1 de 3 fallaron … sigo con 2»: ' + ultimas(8));
    chequeo(!LOG().some((l) => l.startsWith('↻ ' + it.id)), 'hubo una línea de reintento: ' + LOG().filter((l) => l.startsWith('↻')).join(' | '));
    chequeo(prog(it.id).estado === 'hecho' && !prog(it.id).reintento && BAJADO.length === 2, JSON.stringify({ estado: prog(it.id).estado, reintento: prog(it.id).reintento, bajados: BAJADO.length }));
    archivosOk();
    return it.id + ': parcial 2 de 3, sin reintento · ' + estado();
  },

  // P6: falla 3 veces (OK la 4.ª); se RECARGA en medio de la espera del reintento 2 (6 s) → el k se conserva (la 3.ª falla es el
  // «reintento 3 de 10», no el 1) y el envío no sale antes de su hora
  async 'pas-recarga'() {
    await cargar({ ugc: 1, aLaVez: 1 });
    const it = items()[0];
    planPorItem((x, vez) => (vez <= 3 ? { nodos: OOPS, dura: 1500 } : { dura: 1500 }));
    await panel('empezar');
    if (!(await hasta(() => (prog(it.id).reintento || {}).k === 2, 90e3, 'el reintento 2 anotado'))) return '';
    const ms2 = prog(it.id).reintento.ms;
    const n0 = ENVIOS.length;
    await esperar(1000);
    await recargar();
    await esperar(1500);
    const tras = estado();
    if (estado() === 'pausa') { const r = await panel('seguir'); chequeo(r && r.ok, 'Seguir tras recargar: ' + JSON.stringify(r)); }
    chequeo((prog(it.id).reintento || {}).k === 2, 'tras recargar, reintento ' + JSON.stringify(prog(it.id).reintento));
    await hasta(() => ENVIOS.length > n0, 30e3, 'el envío del reintento 2');
    const g3 = ENVIOS[n0] && ENVIOS[n0].g;
    chequeo(TENV[g3] >= ms2 - 100, 'tras recargar salió ' + ((ms2 - TENV[g3]) / 1000).toFixed(1) + ' s ANTES de su hora');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo(gsDe(it.id).length === 4, 'envíos ' + gsDe(it.id).length + ' (esperaba 4)');
    chequeo(LOG().some((l) => reLinea(it.id, OOPS_TX, 3, 10).test(l)), 'la 3.ª falla no es el «reintento 3 de 10» (¿el k se perdió al recargar?): ' + LOG().filter((l) => l.startsWith('↻')).join(' | '));
    chequeo(!LOG().filter((l) => reLinea(it.id, OOPS_TX, 1, 10).test(l)).slice(1).length, 'el «reintento 1 de 10» se repitió: ' + LOG().filter((l) => l.startsWith('↻')).join(' | '));
    chequeo(LOG().some((l) => l.startsWith('· ' + it.id + ': salió en el reintento 3 de 10')), 'sin «salió en el reintento 3 de 10»: ' + ultimas(6));
    chequeo(prog(it.id).estado === 'hecho' && !prog(it.id).reintento, JSON.stringify({ estado: prog(it.id).estado, reintento: prog(it.id).reintento }));
    archivosOk();
    return 'tras recargar (' + tras + '): reintento 3 de 10 · OK al 4.º · ' + estado();
  },

  // P7: «Sorry, this video failed to generate.» (aviso 3, sin título) en un video → reintento (no rechazo de políticas)
  async 'pas-video-sorry'() {
    await cargar({ ugc: 1, aLaVez: 1 });
    const it = items()[0];
    planPorItem((x, vez) => (vez === 1 ? { nodos: SORRY, dura: 1500 } : null));
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo(gsDe(it.id).length === 2, 'envíos ' + gsDe(it.id).length + ' (esperaba 2)');
    chequeo(LOG().some((l) => l.includes('· aviso de Flow (pasajero) en ' + it.id + ': «' + SORRY[0] + '»')), 'sin la clase pasajero: ' + LOG().filter((l) => /aviso de Flow/.test(l)).join(' | '));
    chequeo(LOG().some((l) => reLinea(it.id, SORRY[0], 1, 10).test(l)), 'sin el reintento 1 de 10: ' + ultimas(8));
    chequeo(prog(it.id).estado === 'hecho' && !prog(it.id).rechazo, JSON.stringify({ estado: prog(it.id).estado, rechazo: prog(it.id).rechazo }));
    chequeo(!REHACER.some((x) => !x.maq), 'tocó el ↻ de una tarjeta');
    archivosOk();
    return it.id + ': «' + SORRY[0] + '» → reintento → OK · ' + estado();
  },

  // P7b: el MISMO aviso partido en nodos («Sorry, this <b>video failed</b> to generate.»): ningún nodo solo dice una frase de
  // la lista → la tarjeta no es «de error» para el lector y llega por la TARJETA RARA (texto entero, tarjeta_rara_s): también es
  // pasajero → reintento, nunca la pausa «Flow mostró un error que no conozco»
  async 'pas-rara'() {
    await cargar({ ugc: 1, aLaVez: 1 });
    const it = items()[0];
    const partir = (G) => setTimeout(() => {
      G.listo = true;   // la Flow falsa no la completa: queda con el texto partido
      for (const t of G.tiles) { const s = t.querySelector('span'); if (s) s.innerHTML = 'Sorry, this <b>video failed</b> to generate.'; }
      NOTAS.push(seg() + ' envío ' + G.g + ': aviso PARTIDO en nodos');
    }, 1200);
    planPorItem((x, vez) => (vez === 1 ? { alClic: partir, dura: 60000 } : null));
    const v = vigia();
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 90e3, 'terminado (o la pausa de la tarjeta rara)');
    v.parar();
    chequeo(!v.pausa && estado() === 'terminado', 'pausó (¿el pasajero partido fue a la tarjeta rara?): ' + estado() + ' · ' + String(run().msg || '').slice(0, 160));
    chequeo(gsDe(it.id).length === 2, 'envíos ' + gsDe(it.id).length + ' (esperaba 2)');
    chequeo(LOG().some((l) => new RegExp('^↻ ' + it.id + ': Flow dijo «Sorry, this video failed to generate ?\\.?» \\(fallo pasajero\\) → lo reenvío a las \\d\\d:\\d\\d:\\d\\d \\(reintento 1 de 10\\)$').test(l)), 'sin el reintento 1 de 10 con el texto entero: ' + ultimas(8));
    chequeo(!LOG().some((l) => /error que no conozco/.test(l)), 'lo tomó como error que no conozco: ' + ultimas(8));
    chequeo(prog(it.id).estado === 'hecho' && !prog(it.id).rechazo, JSON.stringify({ estado: prog(it.id).estado, rechazo: prog(it.id).rechazo }));
    chequeo(!REHACER.some((x) => !x.maq), 'tocó el ↻ de una tarjeta');
    archivosOk();
    return it.id + ': aviso partido en nodos → tarjeta rara → pasajero → reintento → OK · ' + estado();
  },

  // (coordinador 05-11; real 03:46: clic real, en 45 s ni aviso ni tarjeta) N1: la IMAGEN no aparece en Flow → a los vistazo_nada_s
  // del clic (la mirada de `reintentar`: «no salió nada») se reenvía SOLA, una vez, sin pausa ni dudoso; sale bien y sigue el video
  async 'pas-nada-imagen'() {
    await cargar({ broll: 1, aLaVez: 1 });
    const it = items()[0];
    let nImg = 0;
    FLOW.alEnviar = (g, info) => { TENV[g] = Date.now(); if (info.video) return null; nImg++; return nImg === 1 ? { sinNada: true } : null; };
    const v = vigia();
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || (estado() === 'pausa' && prog(it.id).estado === 'dudoso'), 150e3, 'terminado (o el dudoso de siempre)');
    v.parar();
    const im = ENVIOS.filter((e) => !e.video);
    chequeo(im.length === 2, 'envíos de imagen ' + im.length + ' (esperaba 2: el que no apareció y UN reenvío)');
    const h = im.length >= 2 ? TENV[im[1].g] - TENV[im[0].g] : null;
    chequeo(h !== null && h >= 15000, 'el reenvío salió a ' + h + ' ms del clic (esperaba ≥ 15000: vistazo_nada_s)');
    chequeo(LOG().some((l) => new RegExp('^↻ ' + it.id + ': la imagen no apareció en Flow \\(no salió nada \\(ninguna tarjeta nueva desde el clic de las \\d\\d:\\d\\d\\)\\): la reenvío sola, UNA vez').test(l)), 'sin «↻ … la reenvío sola, UNA vez»: ' + ultimas(8));
    chequeo(!v.pausa && !LOG().some((l) => /DUDOSO/.test(l)), 'pausa ' + !!v.pausa + ' · ' + LOG().filter((l) => /DUDOSO/.test(l)).join(' | '));
    chequeo(prog(it.id).estado === 'hecho' && !prog(it.id).reenvio_nada && !prog(it.id).perdido_img, JSON.stringify({ estado: prog(it.id).estado, reenvio_nada: prog(it.id).reenvio_nada, perdido_img: !!prog(it.id).perdido_img }));
    chequeo(ENVIOS.filter((e) => e.video).length === 1, 'videos ' + ENVIOS.filter((e) => e.video).length + ' (1)');
    archivosOk();
    return it.id + ': imagen sin nada → reenvío a ' + (h / 1000).toFixed(1) + ' s → OK · ' + estado();
  },

  // N2: tampoco aparece el reenvío → ahí sí DUDOSO + pausa, como siempre (una sola vez por ítem: nunca un 3.er envío)
  async 'pas-nada-imagen-dos'() {
    await cargar({ broll: 1, aLaVez: 1 });
    const it = items()[0];
    FLOW.alEnviar = (g, info) => (info.video ? null : { sinNada: true });
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && prog(it.id).estado === 'dudoso', 150e3, 'dudoso + pausa tras el reenvío');
    await esperar(8000);
    const im = ENVIOS.filter((e) => !e.video);
    chequeo(im.length === 2, 'envíos de imagen ' + im.length + ' (esperaba 2: el original y UN reenvío; el 2.º sin nada = dudoso)');
    chequeo(LOG().filter((l) => /la reenvío sola, UNA vez/.test(l)).length === 1, 'reenvíos solos: ' + LOG().filter((l) => /la reenvío sola/.test(l)).length);
    chequeo(LOG().some((l) => l.startsWith('⚠ DUDOSO ' + it.id + ': ')), 'sin «⚠ DUDOSO»: ' + ultimas(6));
    chequeo(estado() === 'pausa' && prog(it.id).estado === 'dudoso', estado() + ' · ' + prog(it.id).estado);
    return it.id + ': sin nada ×2 → 1 reenvío → dudoso · ' + estado();
  },

  // N3: el VIDEO sin nada sigue como siempre: dudoso + pausa, NUNCA se reenvía solo (cuesta)
  async 'pas-nada-video'() {
    await cargar({ ugc: 1, aLaVez: 1 });
    const it = items()[0];
    FLOW.alEnviar = (g, info) => (info.video ? { sinNada: true } : null);
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && prog(it.id).estado === 'dudoso', 120e3, 'dudoso + pausa');
    await esperar(20000);
    chequeo(ENVIOS.filter((e) => e.video).length === 1, 'videos ' + ENVIOS.filter((e) => e.video).length + ' (esperaba 1: un video nunca se reenvía solo)');
    chequeo(!LOG().some((l) => /la reenvío sola/.test(l)), 'reenvió el video: ' + ultimas(6));
    chequeo(estado() === 'pausa' && prog(it.id).estado === 'dudoso', estado() + ' · ' + prog(it.id).estado);
    return it.id + ': video sin nada → dudoso (no se reenvía) · ' + estado();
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
