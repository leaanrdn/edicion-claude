// ---------------- escenarios del grupo «cupos» (0.7.2 T5, BRIEF-072 §2.5): los CUPOS DE FLOW. La tarjeta «Has alcanzado tu límite
// de uso» CON algo nuestro en curso en esa cuenta = Flow no acepta más generaciones A LA VEZ: el tope de ese tipo (imagen | video,
// o 'total' si no había nada de ese tipo) = lo que estaba en curso al clic (g.antes, sin los envíos que Flow también rechazó), se
// (revisión M1: con 0 de su tipo en curso, aunque haya del otro, es la máquina BLOQUEO de ese tipo; ya no se aprende un 'total')
// guarda en cuentas[email].cupos (sólo baja; se olvida a las cupos_olvido_s), lo que no entra espera a que termine algo nuestro
// (la corrida sigue «corriendo», run.cupos + la fila «⏳ espera un cupo de Flow») y cada rechazo suma al tope por ítem
// (limite_max_reintentos). SIN nada nuestro en curso es la máquina BLOQUEO (T3). Un aviso de límite solo (sin tarjetas) no hace nada.
//   C1 cu-imagenes · C2 cu-videos · C3 cu-por-tipo · C4 cu-cero-bloqueo · C5 cu-tope-item · C6 cu-olvido · C7 cu-aviso-solo
//   C8 cu-tope-chico · C9 cu-total · C10 cu-indep-siguen (lo independiente sigue sin la elección de la madre; sin cupos)
//   C11 cu-traba-imagenes · C12 cu-total-viejo (revisión M1)
// Sobre la Flow MULTICUENTA de arnes_v2c.js con UNA cuenta (leannnroldan): FLOW.cupos = {imagen, video, total} = cuántas TARJETAS
// acepta la Flow falsa a la vez; el envío que no entra (con algo en curso) sale con las tarjetas de «límite de uso» a los
// FLOW.cupoDura ms (CUPO_RECH los anota; ENVIOS[i].enCurso = lo que había en curso en Flow al clic). Prefijo «cu-».
// NADA de Chrome, perfiles ni extensiones de verdad: todo es la página falsa de jsdom (regla 03-11 e).
if (MODO === 'cu-tope-item') V2J.limite_max_reintentos = 1;   // C5: el 2.º rechazo del mismo ítem lo deja PARADO
if (MODO === 'cu-olvido') V2J.cupos_olvido_s = 6;   // C6: el tope se olvida a los 6 s (real 21600)
// C9 / C11: el bloqueo de las imágenes dura más que lo que le queda al video en curso (real: 30 s ×3 y 5 min ×3; un video tarda 1-3 min)
if (MODO === 'cu-total' || MODO === 'cu-traba-imagenes') V2J.bloqueo_enfriar_s = [4, 4, 4];

const CU = ['leannnroldan@gmail.com', 'leaaroldan@gmail.com', 'lean.rldn@gmail.com', 'kojicobeauty@gmail.com'];
const PROY = ['25c52755-2314-493b-8349-f910aa55fc9d', '3a1f0c2e-7b4d-4e8a-9c61-0d2e5f7a8b90', '4b2e1d3f-8c5e-4f9b-8d72-1e3f6a8b9c01', '5c3f2e4a-9d6f-4a0c-9e83-2f4a7b9c0d12'];
const LP_ = 'Veo 3.1 - Lite [Lower Priority]';
const PAGA = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', LP_, 'Omni 1.1 Flash'];
const PAGA_SIN_LP = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Omni 1.1 Flash'];
const SOLO_VEO = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Veo 3.1 - Quality'];
function perfil(cambios = {}) {   // el perfil «leo» (4 cuentas) de escenarios_bloqueo.js; acá corre sólo leannnroldan
  const P = [
    { email: CU[0], nombre: 'Leandro', lang: 'es', saldo: 500, renueva: '20:42', vid: PAGA_SIN_LP },
    { email: CU[1], nombre: 'Lea', lang: 'es-419', saldo: 50, renueva: '08:42', vid: PAGA },
    { email: CU[2], nombre: 'Lean', lang: 'es-419', ignoraHl: true, saldo: 0, renueva: '19:10', vid: SOLO_VEO, gratis: true },
    { email: CU[3], nombre: 'Koji', lang: 'es', saldo: 7, renueva: '06:05', vid: PAGA_SIN_LP },
  ];
  for (const [i, c] of Object.entries(cambios)) Object.assign(P[i], c);
  return P;
}
async function montar(pf, cfg) {
  MULTI.perfil = pf;
  FLOW.alNavegar = (url) => navegarA(url);
  dom.reconfigure({ url: 'https://flow.google.com/project/' + PROY[0] });
  pintarPagina();
  store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0], cuentas: [CU[0]], proyectos: Object.fromEntries(CU.map((e, i) => [e, PROY[i]])), ...(cfg || {}) };
  arrancarSW();
  nuevaInstancia();
  await esperar(400);
}
const LOG = () => (store.log || []).map((l) => String(l).replace(/^\d\d:\d\d:\d\d /, ''));   // sin la hora del renglón
const logTiene = (re) => LOG().some((l) => re.test(l));
const ultimas = (n) => LOG().slice(-(n || 8)).join(' | ').slice(0, 1400);
const navsCuenta = () => NAVS.filter((n) => /\/u\/\d+\//.test(new URL(n.url).pathname + '/'));
const deItem = (prompt) => items().find((i) => i.prompt_video === prompt || i.prompt_imagen === prompt) || null;
const enviosDe = (id, video) => ENVIOS.filter((e) => (deItem(e.prompt) || {}).id === id && (video === undefined || e.video === video));
const imagenesE = () => ENVIOS.filter((e) => !e.video);
const videosE = () => ENVIOS.filter((e) => e.video);
const mp4 = () => BAJADO.filter((b) => /\.mp4$/.test(b.final));
const sinFreno = (que) => {
  chequeo(!store.frenoCuenta, que + ': quedó un FRENO DE CUENTA: ' + JSON.stringify(store.frenoCuenta || null));
  chequeo(!logTiene(/^⛔ FRENO DE CUENTA/), que + ': el registro dice FRENO DE CUENTA');
};
const LIM_TX = 'Has alcanzado tu límite de uso. Inténtalo de nuevo más tarde.';
const FILA = '⏳ espera un cupo de Flow';
const reCupoLog = /^▦ cupos: /;
const cuposLog = () => LOG().filter((l) => reCupoLog.test(l));
const aprendido = (k) => ((((store.cuentas || {})[CU[0]] || {}).cupos || {})[k]) || null;
const TENV = {};   // g → Date.now() del clic
// el plan por envío: fn(item, vez, info) → plan de la Flow falsa (vez = 1.ª, 2.ª… vez que sale ESE ítem con ESE tipo); sin nodos,
// la Flow falsa aplica sus cupos (FLOW.cupos) a ese envío
function planPorItem(fn) {
  const veces = {};
  FLOW.alEnviar = (g, info) => {
    TENV[g] = Date.now();
    const it = deItem(info.prompt);
    const k = (it ? it.id : '?') + (info.video ? ':v' : ':i');
    veces[k] = (veces[k] || 0) + 1;
    return (it && fn(it, veces[k], info)) || null;
  };
}
// cada archivo bajado es de SU ítem (acá un rechazo repite el prompt a propósito)
function archivosOk() {
  const porV = new Map(items().map((i) => [i.prompt_video, i.id]));
  const porI = new Map(items().map((i) => [i.prompt_imagen, i.id]));
  for (const b of BAJADO) {
    if (/\/_entre-cuentas\//.test(b.final)) continue;
    const id = (/([^/]+?)__v\d+\.\w+$/.exec(b.final) || [0, '?'])[1];
    const de = b.verdad && (b.verdad.video ? porV.get(b.verdad.prompt) : porI.get(b.verdad.prompt));
    chequeo(de === id, `ARCHIVO EQUIVOCADO ${b.final} es de ${de}`);
  }
}
// lo que se ve en el storage cada 100 ms: los estados de la corrida, run.cupos (cada cambio), las filas «espera un cupo», el
// primer momento en que aparece cada tope aprendido, el primer run.bloqueo y los textos de cada «espera» (C9: la elección de MAD)
function muestreo() {
  const o = { estados: new Set(), cupos: [], filas: new Set(), aprendio: {}, bloqueo: null, esperas: new Set() };
  const iv = setInterval(() => {
    const r = run();
    o.estados.add(r.estado);
    if (r.estado === 'espera') o.esperas.add(String(r.msg || '').slice(0, 90));
    if (r.cupos) {
      const k = JSON.stringify(r.cupos) + '#' + r.estado + '#' + r.msg;
      if (!o.cupos.length || o.cupos[o.cupos.length - 1].k !== k) o.cupos.push({ k, c: { ...r.cupos }, estado: r.estado, msg: String(r.msg || ''), ms: Date.now() });
    }
    for (const [id, p] of Object.entries(store.prog || {})) if (p && p.limite === FILA) o.filas.add(id);
    const cs = ((store.cuentas || {})[CU[0]] || {}).cupos || {};
    for (const k of Object.keys(cs)) if (!o.aprendio[k] && cs[k]) o.aprendio[k] = { ...cs[k], visto: Date.now() };
    if (r.bloqueo && !o.bloqueo) o.bloqueo = { ...r.bloqueo, ms: Date.now() };
  }, 100);
  o.parar = () => clearInterval(iv);
  return o;
}
// los envíos que Flow aceptó y que salieron DESPUÉS de aprender el tope (ms): ninguno pasa del tope (enCurso + x ≤ tope)
const despuesDe = (ms, video) => ENVIOS.filter((e) => !!e.video === !!video && !e.rechCupo && TENV[e.g] > ms + 300);
const todoHecho = () => items().length > 0 && items().every((i) => prog(i.id).estado === 'hecho');
const finOk = (que) => {
  chequeo(estado() === 'terminado', que + ': no terminó: ' + estado() + ' · ' + String(run().msg || '').slice(0, 200));
  chequeo(!run().cupos, que + ': run.cupos quedó puesto al terminar: ' + JSON.stringify(run().cupos || null));
};

const E = {
  // C1. IMÁGENES: Flow acepta 4 tarjetas de imagen a la vez; con 3 ×3 a la vez, el 2.º envío (3 en curso + 3) vuelve con «límite de
  //     uso» → aprende «3 imágenes a la vez» (lo que había en curso al clic), lo dice UNA vez (registro + una notificación sin clic),
  //     lo que no entra espera (la corrida sigue CORRIENDO: run.cupos 3/3 + la fila «⏳ espera un cupo de Flow») y desde ahí ningún
  //     envío pasa el tope ni vuelve a chocar. Todo sale
  async 'cu-imagenes'() {
    await montar(perfil());
    await cargar({ broll: 3, aLaVez: 3 });
    FLOW.cupos = { imagen: 4 };
    planPorItem(() => null);
    const m = muestreo();
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 240e3, 'terminado');
    m.parar();
    const ap = m.aprendio.imagen;
    const cl = cuposLog();
    chequeo(cl.length === 1 && cl[0] === '▦ cupos: Flow aceptó 3 imágenes a la vez en leannnroldan; mando de a lo que entre', 'el aprendizaje (esperaba UNA vez «▦ cupos: Flow aceptó 3 imágenes a la vez en leannnroldan; mando de a lo que entre»): ' + JSON.stringify(cl));
    const c = aprendido('imagen');
    chequeo(c && c.tope === 3 && c.hasta > Date.now() + 3600e3 && !aprendido('video') && !aprendido('total'), 'cuentas.cupos (esperaba imagen 3, nada más): ' + JSON.stringify(((store.cuentas || {})[CU[0]] || {}).cupos || null));
    chequeo(CUPO_RECH.length >= 1 && ap && CUPO_RECH.every((r) => TENV[r.g] <= ap.ms + 300), 'Flow rechazó por el cupo DESPUÉS de aprenderlo: ' + JSON.stringify(CUPO_RECH.map((r) => ({ g: r.g, ya: r.ya, ms: ap ? TENV[r.g] - ap.ms : null }))));
    const pasa = ap ? despuesDe(ap.ms, false).filter((e) => e.enCurso.imagen + e.x > 3) : [];
    chequeo(ap && !pasa.length, 'imágenes por encima del tope aprendido (3): ' + JSON.stringify(pasa.map((e) => ({ g: e.g, enCurso: e.enCurso, x: e.x }))));
    const vc = m.cupos.find((x) => x.c.tipo === 'imagen' && x.c.ya === 3 && x.c.tope === 3 && x.c.cuenta === 'leannnroldan');
    chequeo(vc && vc.estado === 'corriendo' && /^cupos: 3\/3 imágenes en curso \(tope de Flow en leannnroldan\) · .+ espera un cupo$/.test(vc.msg), 'run.cupos / el estado de la espera (esperaba corriendo «cupos: 3/3 imágenes en curso (tope de Flow en leannnroldan) · … espera un cupo»): ' + JSON.stringify(m.cupos.slice(0, 3).map((x) => [x.estado, x.msg, x.c])));
    chequeo(m.filas.size >= 1, 'ninguna fila dijo «' + FILA + '»');
    chequeo(!m.estados.has('espera') && !m.estados.has('pausa') && !m.bloqueo, 'la corrida se frenó (estados ' + [...m.estados].join(',') + ' · bloqueo ' + JSON.stringify(m.bloqueo) + ')');
    const av = AVISOS.filter((a) => a.id === 'colaflow-cupos-leannnroldan-imagen');
    chequeo(av.length === 1 && av[0].requireInteraction === false, 'la notificación de los cupos (esperaba UNA, sin clic): ' + JSON.stringify(AVISOS.map((a) => [a.id, a.requireInteraction])));
    chequeo(todoHecho() && mp4().length === 3, 'no salió todo: ' + items().map((i) => i.id + ' ' + prog(i.id).estado).join(' · ') + ' · mp4 ' + mp4().length);
    finOk('C1');
    sinFreno('C1');
    archivosOk();
    return 'rechazos ' + CUPO_RECH.length + ' · tope ' + (c ? c.tope : '?') + ' · ' + (vc ? vc.msg.slice(0, 90) : '(sin run.cupos)');
  },
  // C2. VIDEOS: Flow acepta 2 videos a la vez; con 5 ugc (×1, de 30 s: un ugc se prepara en ~5 s) y «a la vez» 3, el 3.º vuelve
  //     con «límite de uso» → «2 videos a la vez»; el resto sale de a 2 (run.cupos 2/2 videos mientras espera). Todo sale
  async 'cu-videos'() {
    await montar(perfil());
    await cargar({ ugc: 5, aLaVez: 3 });
    FLOW.cupos = { video: 2 };
    planPorItem((it, vez, info) => (info.video ? { dura: 30000 } : null));
    const m = muestreo();
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 240e3, 'terminado');
    m.parar();
    const ap = m.aprendio.video;
    const cl = cuposLog();
    chequeo(cl.length === 1 && cl[0] === '▦ cupos: Flow aceptó 2 videos a la vez en leannnroldan; mando de a lo que entre', 'el aprendizaje (esperaba UNA vez «… 2 videos a la vez en leannnroldan …»): ' + JSON.stringify(cl));
    const c = aprendido('video');
    chequeo(c && c.tope === 2 && !aprendido('imagen') && !aprendido('total'), 'cuentas.cupos (esperaba video 2, nada más): ' + JSON.stringify(((store.cuentas || {})[CU[0]] || {}).cupos || null));
    const pasa = ap ? despuesDe(ap.ms, true).filter((e) => e.enCurso.video + e.x > 2) : [];
    chequeo(ap && !pasa.length, 'videos por encima del tope aprendido (2): ' + JSON.stringify(pasa.map((e) => ({ g: e.g, enCurso: e.enCurso }))));
    chequeo(CUPO_RECH.length >= 1 && ap && CUPO_RECH.every((r) => TENV[r.g] <= ap.ms + 300), 'Flow rechazó por el cupo DESPUÉS de aprenderlo: ' + JSON.stringify(CUPO_RECH.map((r) => ({ g: r.g, ya: r.ya }))));
    const vc = m.cupos.find((x) => x.c.tipo === 'video' && x.c.ya === 2 && x.c.tope === 2);
    chequeo(vc && vc.estado === 'corriendo' && /^cupos: 2\/2 videos en curso \(tope de Flow en leannnroldan\) · .+ espera un cupo$/.test(vc.msg), 'run.cupos (esperaba corriendo «cupos: 2/2 videos en curso (tope de Flow en leannnroldan) · … espera un cupo»): ' + JSON.stringify(m.cupos.slice(0, 3).map((x) => [x.estado, x.msg, x.c])));
    chequeo(!m.estados.has('espera') && !m.estados.has('pausa') && !m.bloqueo, 'la corrida se frenó (estados ' + [...m.estados].join(',') + ' · bloqueo ' + JSON.stringify(m.bloqueo) + ')');
    chequeo(todoHecho() && mp4().length === 5, 'no salió todo: ' + items().map((i) => i.id + ' ' + prog(i.id).estado).join(' · ') + ' · mp4 ' + mp4().length);
    finOk('C2');
    sinFreno('C2');
    archivosOk();
    return 'rechazos ' + CUPO_RECH.length + ' · ' + (vc ? vc.msg.slice(0, 80) : '(sin run.cupos)');
  },
  // C3. POR TIPO: un tope de IMÁGENES de 2 ya aprendido en leannnroldan (más chico que un envío ×3: salen de a una) y los videos sin
  //     tope: el de las imágenes NO frena los videos (llegan a 3 a la vez, los 3 ítems con su video largo en curso) ni se aprende
  //     nada de videos. (Con un tope compartido entre tipos, el 3.er video esperaría: 2 en curso + 1 > 2)
  async 'cu-por-tipo'() {
    await montar(perfil());
    const now = Date.now();
    store.cuentas = { ...(store.cuentas || {}), [CU[0]]: { ...((store.cuentas || {})[CU[0]] || {}), cupos: { imagen: { tope: 2, ms: now, hasta: now + 3600e3, t: '', n: 2 } } } };
    await cargar({ broll: 3, aLaVez: 3 });
    FLOW.cupos = { imagen: 3 };
    planPorItem((it, vez, info) => (info.video ? { dura: 45000 } : null));   // (las imágenes salen de a una, ~10 s cada una)
    const m = muestreo();
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 240e3, 'terminado');
    m.parar();
    chequeo(!cuposLog().length && !CUPO_RECH.length, 'aprendió / chocó: ' + JSON.stringify(cuposLog()));
    chequeo(imagenesE().length === 3 && imagenesE().every((e) => e.enCurso.imagen === 0), 'las imágenes no salieron de a una: ' + JSON.stringify(imagenesE().map((e) => e.enCurso)));
    const c = aprendido('imagen');
    chequeo(c && c.tope === 2 && !aprendido('video') && !aprendido('total'), 'cuentas.cupos (esperaba imagen 2, nada más): ' + JSON.stringify(((store.cuentas || {})[CU[0]] || {}).cupos || null));
    const maxV = Math.max(0, ...videosE().map((e) => e.enCurso.video + e.x));
    chequeo(maxV === 3, 'los videos no llegaron a 3 a la vez (el tope de las imágenes frenó los videos): máx ' + maxV + ' · ' + JSON.stringify(videosE().map((e) => e.enCurso)));
    chequeo(!CUPO_RECH.some((r) => r.video), 'Flow rechazó un video: ' + JSON.stringify(CUPO_RECH));
    chequeo(todoHecho() && mp4().length === 3, 'no salió todo: ' + items().map((i) => i.id + ' ' + prog(i.id).estado).join(' · ') + ' · mp4 ' + mp4().length);
    finOk('C3');
    sinFreno('C3');
    archivosOk();
    return 'imágenes ' + (c ? c.tope : '?') + ' a la vez · videos ' + maxV + ' a la vez';
  },
  // C4. CUPO 0 (la cuenta en su tope del día: Flow rechaza TODO, aunque no haya nada en curso). Los 3 envíos de imagen salen antes de
  //     que vuelva el 1.er rechazo (cupoDura 6 s): el 1.º no tenía nada antes → BLOQUEO (límite general, T3); el 2.º y el 3.º tenían
  //     en curso sólo envíos que Flow TAMBIÉN rechazó (RECH_LIM) → nada nuestro en curso de verdad → también BLOQUEO, nunca «Flow
  //     aceptó 3 imágenes». Con una sola cuenta: 3 cortos + 3 enfriadas → pausa sólo panel. Ningún cupo aprendido
  async 'cu-cero-bloqueo'() {
    await montar(perfil());
    await cargar({ broll: 3, aLaVez: 3 });
    FLOW.cupos = { imagen: 0 };
    FLOW.cupoDura = 6000;
    planPorItem(() => null);
    const m = muestreo();
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && run().soloPanel, 280e3, 'la pausa final del bloqueo (sólo panel)');
    m.parar();
    const b = m.bloqueo || {};
    const antesB = m.bloqueo ? imagenesE().filter((e) => TENV[e.g] < m.bloqueo.ms).length : 0;
    chequeo(antesB >= 2, '(precondición) salieron ' + antesB + ' imágenes antes de ver el 1.er rechazo (esperaba ≥ 2: si no, el escenario no prueba lo que dice)');
    chequeo(b.clase === 'limite' && b.tipo === 'imagen' && b.cuenta === CU[0], 'run.bloqueo (esperaba límite de imágenes en leannnroldan): ' + JSON.stringify(m.bloqueo));
    chequeo(!cuposLog().length, 'aprendió un cupo con todo rechazado: ' + JSON.stringify(cuposLog()));
    chequeo(!Object.keys(m.aprendio).length && !Object.keys(((store.cuentas || {})[CU[0]] || {}).cupos || {}).length, 'cuentas.cupos quedó con algo: ' + JSON.stringify(m.aprendio));
    chequeo(!m.cupos.length, 'run.cupos (esperaba nada): ' + JSON.stringify(m.cupos.slice(0, 2)));
    chequeo(logTiene(/^⏳ Flow dice «.+» en leannnroldan \(las imágenes\) y no hay nada nuestro en curso: no mando las imágenes ahí; reintento 1 de 3 a las \d\d:\d\d/), 'sin el golpe del límite general: ' + ultimas(12));
    chequeo(!videosE().length, 'salió un video: ' + videosE().length);
    sinFreno('C4');
    return 'imágenes ' + imagenesE().length + ' (' + antesB + ' antes del 1.er rechazo) · ' + String(run().msg || '').slice(0, 90);
  },
  // C5. TOPE POR ÍTEM: Flow acepta 2 videos a la vez y, después del 1.er rechazo, BAJA a 1 (lo de Flow cambia en la corrida). U3
  //     vuelve con «límite de uso» (U1 y U2 en curso) → tope 2; cuando termina U1 sale de nuevo (U2 en curso) y Flow lo rechaza
  //     otra vez (cupo 1) → el tope baja a 1 (lo dice) y U3 llegó a 2 rechazos con limite_max_reintentos = 1 → PARADO con el «Flow
  //     siguió diciendo…» (anti-cuelgue: cada rechazo de cupos suma al tope por ítem). Los otros 3 salen (U4 de a uno).
  //     («a la vez» es 3 como máximo; un ugc se prepara en ~5 s; un video de más de 1 min sin llegar es la pausa de «Pasaron 1 min»)
  async 'cu-tope-item'() {
    await montar(perfil());
    await cargar({ ugc: 4, aLaVez: 3 });
    const [i1, i2, i3, i4] = items();
    FLOW.cupos = { video: 2 };
    planPorItem((it, vez, info) => {
      if (CUPO_RECH.length) FLOW.cupos = { video: 1 };   // después del 1.er rechazo, Flow acepta 1
      return it.id === i1.id ? { dura: 15000 } : it.id === i2.id ? { dura: 45000 } : null;
    });
    const m = muestreo();
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 240e3, 'terminado');
    m.parar();
    const p3 = prog(i3.id);
    chequeo(p3.estado === 'error' && /^Flow siguió diciendo «límite de uso» en 2 envíos de este ítem \(tope 1 reenvíos\): lo dejo PARADO/.test(p3.error || ''), i3.id + ' (esperaba PARADO «Flow siguió diciendo «límite de uso» en 2 envíos de este ítem (tope 1 reenvíos)…»): ' + p3.estado + ' · ' + String(p3.error || '').slice(0, 200));
    chequeo(enviosDe(i3.id, true).length === 2, i3.id + ' salió ' + enviosDe(i3.id, true).length + ' veces (esperaba 2)');
    const cl = cuposLog();
    chequeo(cl.length === 2 && cl[0] === '▦ cupos: Flow aceptó 2 videos a la vez en leannnroldan; mando de a lo que entre' && cl[1] === '▦ cupos: Flow aceptó 1 video a la vez en leannnroldan; mando de a lo que entre', 'los aprendizajes (esperaba 2 y después 1): ' + JSON.stringify(cl));
    chequeo((aprendido('video') || {}).tope === 1, 'el tope no bajó a 1: ' + JSON.stringify(aprendido('video')));
    chequeo([i1, i2, i4].every((i) => prog(i.id).estado === 'hecho') && mp4().length === 3, 'los otros 3 no salieron: ' + items().map((i) => i.id + ' ' + prog(i.id).estado).join(' · '));
    chequeo(enviosDe(i4.id, true).length === 1 && enviosDe(i4.id, true).every((e) => e.enCurso.video === 0), i4.id + ' no salió solo (tope 1): ' + JSON.stringify(enviosDe(i4.id, true).map((e) => e.enCurso)));
    chequeo(LOG().some((l) => l.startsWith('⛔ ' + i3.id + ': ') && l.includes(' → Flow siguió diciendo «límite de uso» en 2 envíos')), 'sin el «⛔ … PARADO» en el registro: ' + JSON.stringify(LOG().filter((l) => /⛔/.test(l))));
    finOk('C5');
    sinFreno('C5');
    return i3.id + ' PARADO tras ' + enviosDe(i3.id, true).length + ' envíos · topes ' + cl.map((l) => (/aceptó (\d+)/.exec(l) || [])[1]).join(' → ');
  },
  // C6. OLVIDO: el tope aprendido se olvida a las cupos_olvido_s (6 s acá; real 6 h): con 2 videos largos en curso, el 3.º vuelve con
  //     «límite de uso» (tope 2); a los 6 s, olvidado, sale de nuevo (Flow todavía tiene 2 en curso) → otro rechazo y lo aprende de
  //     nuevo (lo dice otra vez). Nunca un tope para siempre. Todo sale
  async 'cu-olvido'() {
    await montar(perfil());
    await cargar({ ugc: 3, aLaVez: 3 });
    FLOW.cupos = { video: 2 };
    planPorItem((it, vez, info) => (info.video ? { dura: 30000 } : null));
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 240e3, 'terminado');
    const cl = cuposLog();
    chequeo(CUPO_RECH.length >= 2, 'el tope no se olvidó (esperaba ≥ 2 rechazos de cupos): ' + CUPO_RECH.length);
    chequeo(cl.length >= 2 && cl.every((l) => l === '▦ cupos: Flow aceptó 2 videos a la vez en leannnroldan; mando de a lo que entre'), 'los aprendizajes (esperaba ≥ 2 «… 2 videos a la vez …»): ' + JSON.stringify(cl));
    chequeo(todoHecho() && mp4().length === 3, 'no salió todo: ' + items().map((i) => i.id + ' ' + prog(i.id).estado).join(' · ') + ' · mp4 ' + mp4().length);
    finOk('C6');
    sinFreno('C6');
    return 'rechazos ' + CUPO_RECH.length + ' · aprendido ' + cl.length + ' veces';
  },
  // C7. AVISO SOLO: «Has alcanzado tu límite de uso…» como aviso de PÁGINA (toast) tras el clic de la 1.ª imagen, y las tarjetas
  //     salen bien: no pasa NADA (ni cupo, ni bloqueo, ni espera, ni reenvío). Todo sale una vez
  async 'cu-aviso-solo'() {
    await montar(perfil());
    await cargar({ broll: 2, aLaVez: 2 });
    const [i1] = items();
    planPorItem((it, vez, info) => (it.id === i1.id && !info.video && vez === 1 ? { toast: LIM_TX, toastMs: 800, alClic: () => setTimeout(() => TOASTS.splice(0).forEach((t) => t.remove()), 4500) } : null));
    const m = muestreo();
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 200e3, 'terminado');
    m.parar();
    chequeo(NOTAS.some((x) => /TOAST «Has alcanzado tu límite de uso/.test(x)), '(precondición) el toast no salió');
    chequeo(!m.bloqueo && !m.estados.has('espera') && !m.estados.has('pausa'), 'el aviso solo frenó algo (estados ' + [...m.estados].join(',') + ' · bloqueo ' + JSON.stringify(m.bloqueo) + ')');
    chequeo(!cuposLog().length && !Object.keys(m.aprendio).length && !m.cupos.length, 'el aviso solo aprendió un cupo: ' + JSON.stringify([cuposLog(), m.aprendio]));
    chequeo(!logTiene(/^⏳|^⚠ Flow avisa|SONDA|vuelve a la cola/), 'el aviso solo hizo algo: ' + LOG().filter((l) => /^⏳|^⚠|SONDA|vuelve a la cola/.test(l)).join(' | ').slice(0, 500));
    for (const it of items()) chequeo(enviosDe(it.id, false).length === 1 && enviosDe(it.id, true).length === 1, it.id + ' salió ' + enviosDe(it.id, false).length + ' imagen(es) y ' + enviosDe(it.id, true).length + ' video(s) (esperaba 1 y 1)');
    chequeo(todoHecho() && mp4().length === 2, 'no salió todo: ' + items().map((i) => i.id + ' ' + prog(i.id).estado).join(' · ') + ' · mp4 ' + mp4().length);
    finOk('C7');
    sinFreno('C7');
    archivosOk();
    return 'envíos ' + ENVIOS.length + ' · estados ' + [...m.estados].join(',');
  },
  // C8. TOPE MÁS CHICO QUE UN ENVÍO (anti-cuelgue): un tope guardado de 2 imágenes y envíos de ×3. Con nada en curso SIEMPRE se
  //     manda (un envío solo nunca espera para siempre): las imágenes salen de a una (0 en curso en cada clic) y todo sale
  async 'cu-tope-chico'() {
    await montar(perfil());
    const now = Date.now();
    store.cuentas = { ...(store.cuentas || {}), [CU[0]]: { ...((store.cuentas || {})[CU[0]] || {}), cupos: { imagen: { tope: 2, ms: now, hasta: now + 3600e3, t: '', n: 2 } } } };
    await cargar({ broll: 3, aLaVez: 3 });
    planPorItem(() => null);
    const m = muestreo();
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 240e3, 'terminado');
    m.parar();
    const im = imagenesE();
    chequeo(im.length === 3 && im.every((e) => e.enCurso.imagen === 0 && e.x === 3), 'las imágenes no salieron de a una (×3 con 0 en curso): ' + JSON.stringify(im.map((e) => ({ x: e.x, enCurso: e.enCurso }))));
    chequeo(m.cupos.length >= 1 && m.cupos.every((x) => x.c.tipo === 'imagen' && x.c.tope === 2 && x.estado === 'corriendo'), 'run.cupos (esperaba imagen tope 2, corriendo): ' + JSON.stringify(m.cupos.slice(0, 3).map((x) => [x.estado, x.msg, x.c])));
    chequeo(!cuposLog().length && !CUPO_RECH.length, 'aprendió / chocó: ' + JSON.stringify(cuposLog()));
    chequeo(todoHecho() && mp4().length === 3, 'no salió todo (¿quedó esperando un cupo para siempre?): ' + items().map((i) => i.id + ' ' + prog(i.id).estado + (prog(i.id).limite ? ' «' + prog(i.id).limite + '»' : '')).join(' · ') + ' · mp4 ' + mp4().length);
    finOk('C8');
    sinFreno('C8');
    archivosOk();
    return 'imágenes de a una: ' + im.map((e) => e.enCurso.imagen).join(',') + ' en curso al clic';
  },
  // C9. (revisión M1) SIN TOPE 'TOTAL': Flow cuenta imágenes y videos JUNTOS (FLOW.cupos.total 3) y rechaza una IMAGEN que sale con 0
  //     imágenes nuestras en curso y el video de B01 en curso (precondición) → la máquina BLOQUEO de LAS IMÁGENES («no hay ninguna
  //     imagen nuestra en curso (1 video sí: sigue)»), nunca un cupo 'total' (antes lo aprendía: con las imágenes trabadas bajaba de a
  //     uno y frenaba los videos 6 h). El video sigue y termina; con él terminado la sonda de la imagen sale y todo sale, sin pausa.
  //     Cómo se llega: el plan NUNCA manda un video con imágenes por mandar o en curso (ORDEN de Leandro 26-10), así que el choque es
  //     una IMAGEN que sale con un video en curso = derivadas que se habilitan después (el patrón de g1-m1): B01 (b-roll, elegido
  //     solo) + MAD (la elige el panel) + D1-D3 derivadas de MAD. Con un tope de 3 imágenes YA aprendido las imágenes van de a una.
  //     Sale el video de B01 (15 s) → recién ahí se elige MAD → la imagen de D1 sale con 0 imágenes y el video en curso → choca
  async 'cu-total'() {
    await montar(perfil());
    const now = Date.now();
    store.cuentas = { ...(store.cuentas || {}), [CU[0]]: { ...((store.cuentas || {})[CU[0]] || {}), cupos: { imagen: { tope: 3, ms: now, hasta: now + 3600e3, t: '', n: 3 } } } };
    const cola = { tanda: 'C9T', piezas: { c9: {} }, items: [
      { id: 'c9-B01', pieza: 'c9', carpeta: 'c9', tipo: 'video_broll', prompt_imagen: 'Primer plano de una oreja con luz cálida, fondo desenfocado de living.', prompt_video: 'Static camera. Slow push-in on the ear.' },
      { id: 'c9-MAD', pieza: 'c9', carpeta: 'c9', tipo: 'imagen', prompt_imagen: 'Hombre mayor en un sillón de cuero con los ojos cerrados, gesto de molestia por un zumbido.' },
      { id: 'c9-D1', pieza: 'c9', carpeta: 'c9', tipo: 'imagen', derivada_de: 'c9-MAD', prompt_imagen: 'El mismo hombre mayor sonriendo aliviado en su sillón, luz cálida de la tarde.' },
      { id: 'c9-D2', pieza: 'c9', carpeta: 'c9', tipo: 'imagen', derivada_de: 'c9-MAD', prompt_imagen: 'El mismo hombre mayor leyendo el diario junto a la ventana, gesto tranquilo.' },
      { id: 'c9-D3', pieza: 'c9', carpeta: 'c9', tipo: 'imagen', derivada_de: 'c9-MAD', prompt_imagen: 'El mismo hombre mayor tomando mate en el patio, mañana soleada.' },
    ] };
    let r = await puente('cargar_cola', { cola, reemplazar: true });
    chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
    await CF.ajustarCfg(S, { a_la_vez: 3 });
    const de = (id) => items().find((i) => i.id === id);
    const B1 = de('c9-B01'), MAD = de('c9-MAD'), Ds = ['c9-D1', 'c9-D2', 'c9-D3'].map(de);
    FAV.add(B1.prompt_imagen);
    Ds.forEach((x) => FAV.add(x.prompt_imagen));   // MAD la elige el panel, recién con el video de B01 en curso
    FLOW.cupos = { total: 3 };
    planPorItem((it, vez, info) => (info.video ? { dura: 15000 } : null));
    const m = muestreo();
    await panel('empezar');
    await hasta(() => videosE().length >= 1 && ((store.opciones || {}).items || []).some((o) => o.id === MAD.id), 120e3, 'el video de B01 salió y MAD espera la elección');
    const tVid = Date.now();
    r = await panel('elegir', { item: MAD.id, n: 1 });
    chequeo(r && r.ok, 'elegir MAD: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 240e3, 'terminado');
    m.parar();
    const r0 = CUPO_RECH[0];
    chequeo(r0 && r0.ya === 0 && r0.tot > 0 && !r0.video && TENV[r0.g] > tVid, '(precondición) el 1.er rechazo no fue una imagen con 0 imágenes y el video en curso: ' + JSON.stringify(CUPO_RECH.slice(0, 3)));
    chequeo(!cuposLog().length && !aprendido('total') && !aprendido('video') && (aprendido('imagen') || {}).tope === 3, 'aprendió un cupo (esperaba sólo la imagen 3 de antes, sin «▦ cupos» ni total): ' + JSON.stringify(cuposLog()) + ' · ' + JSON.stringify(((store.cuentas || {})[CU[0]] || {}).cupos || null));
    chequeo(!m.aprendio.total, 'cuentas.cupos.total apareció en la corrida: ' + JSON.stringify(m.aprendio.total || null));
    const b = m.bloqueo || {};
    chequeo(b.clase === 'limite' && b.tipo === 'imagen' && b.cuenta === CU[0], 'run.bloqueo (esperaba el límite de LAS IMÁGENES en leannnroldan): ' + JSON.stringify(m.bloqueo));
    const sig9 = !r0 ? '?' : r0.tot === 1 ? '1 video sí: sigue' : r0.tot + ' videos sí: siguen';   // las generaciones del video en curso
    chequeo(logTiene(new RegExp('^⏳ Flow dice «.+» en leannnroldan \\(las imágenes\\) y no hay ninguna imagen nuestra en curso \\(' + sig9 + '\\): no mando las imágenes ahí; reintento 1 de 3 a las \\d\\d:\\d\\d')), 'sin el golpe «… (las imágenes) y no hay ninguna imagen nuestra en curso (' + sig9 + '): no mando las imágenes ahí; reintento 1 de 3 …»: ' + ultimas(12));
    chequeo(!logTiene(/\(los videos\) y no hay/), 'abrió un bloqueo de VIDEOS: ' + ultimas(8));
    chequeo(!CUPO_RECH.some((x) => x.video) && envDe(B1, true) === 1, 'el video se rechazó o salió de nuevo: ' + JSON.stringify(CUPO_RECH.filter((x) => x.video)) + ' · video ×' + envDe(B1, true));
    chequeo(!m.estados.has('pausa') && !m.estados.has('frenado'), 'la corrida se frenó (estados ' + [...m.estados].join(',') + ')');
    chequeo(!AVISOS.some((a) => /^colaflow-cupos-/.test(a.id)), 'una notificación de cupos: ' + JSON.stringify(AVISOS.map((a) => a.id)));
    chequeo(todoHecho() && mp4().length === 1, 'no salió todo: ' + items().map((i) => i.id + ' ' + prog(i.id).estado).join(' · ') + ' · mp4 ' + mp4().length);
    chequeo(envDe(B1) === 1 && envDe(MAD) === 1 && Ds.every((x) => envDe(x) >= 1) && Ds.reduce((a, x) => a + envDe(x), 0) >= 4, 'envíos: B01 ' + envDe(B1) + ' · MAD ' + envDe(MAD) + ' · derivadas ' + Ds.map((x) => envDe(x)).join('/') + ' (esperaba 1 · 1 · al menos una derivada rechazada)');
    finOk('C9');
    sinFreno('C9');
    archivosOk();
    return 'rechazos ' + CUPO_RECH.length + ' (1.º ' + (r0 ? (r0.video ? 'video' : 'imagen') + ' con ' + r0.ya + '/' + r0.tot + ' en curso' : '?') + ') · bloqueo ' + (b.tipo || '?') + ' · sin total';
  },
  // C10 (0.7.2, pedido de Leandro 05-11: «si hay imágenes que no dependen de una madre, debés seguir generándolas aunque yo no
  //     elija la madre de la que tenés derivadas pendientes»; en real lo vio bien PRUEBA-072D, esto es para que no se rompa sin que
  //     nadie lo note). MAD SIN ❤ y sin elegir del panel; D1 derivada de MAD ANTES de las independientes I1-I3 en la cola; A01 un
  //     a-roll de MAD (ANTES de V01) y V01 un b-roll independiente; 1 a la vez. Sin cupos (FLOW.cupos sin poner)
  //     (a) MAD lista y sin elegir: D1 queda pendiente y salen I1, I2, I3 y la imagen de V01 de a una, en ese orden; «Esperan tu
  //         elección» NUNCA con algo en vuelo · (d) el video de V01 sale mientras MAD espera, el de A01 no · (b) con todo hecho
  //         menos D1 y A01: «Esperan tu elección: MAD» · (c) el ❤ de MAD en Flow → D1 sale enseguida (≤ 20 s) y después A01; termina
  //     Mutantes: el `continue` de la imagen que espera a su madre (envio 3a) → `break` = I1-I3 esperan a MAD; el del a-roll (3b)
  //     → `break` = el video de V01 espera a MAD
  async 'cu-indep-siguen'() {
    await montar(perfil());
    const cola = { tanda: 'C10T', piezas: { c10: {} }, items: [
      { id: 'c10-MAD', pieza: 'c10', carpeta: 'c10', tipo: 'imagen', prompt_imagen: 'Mujer de 50 años sentada en la cama de noche, se tapa un oído con la mano, gesto cansado.' },
      { id: 'c10-D1', pieza: 'c10', carpeta: 'c10', tipo: 'imagen', derivada_de: 'c10-MAD', prompt_imagen: 'La misma mujer durmiendo tranquila en su cama, luz tenue de velador.' },
      { id: 'c10-I1', pieza: 'c10', carpeta: 'c10', tipo: 'imagen', prompt_imagen: 'Plano detalle de un reloj despertador que marca las tres de la mañana sobre una mesa de luz.' },
      { id: 'c10-I2', pieza: 'c10', carpeta: 'c10', tipo: 'imagen', prompt_imagen: 'Calle de barrio vacía de noche con faroles encendidos y la vereda mojada.' },
      { id: 'c10-I3', pieza: 'c10', carpeta: 'c10', tipo: 'imagen', prompt_imagen: 'Taza de té de manzanilla humeante sobre una mesa de cocina, luz cálida.' },
      { id: 'c10-A01', pieza: 'c10', carpeta: 'c10', tipo: 'video_aroll', depende_de: ['c10-MAD'], prompt_video: '[UGC, FEMALE, 50, ARGENTINIAN.] Sentada en la cama, habla a cámara. Audioline: "Hace meses que no duermo una noche entera por este zumbido."' },
      { id: 'c10-V01', pieza: 'c10', carpeta: 'c10', tipo: 'video_broll', prompt_imagen: 'Ventana de un dormitorio con cortinas que se mueven con la brisa, luna llena afuera.', prompt_video: 'Static camera. The curtains sway gently in the breeze.' },
    ] };
    let r = await puente('cargar_cola', { cola, reemplazar: true });
    chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
    await CF.ajustarCfg(S, { a_la_vez: 1 });
    const de = (id) => items().find((i) => i.id === id);
    const MAD = de('c10-MAD'), D1 = de('c10-D1'), A01 = de('c10-A01'), V01 = de('c10-V01');
    const Is = ['c10-I1', 'c10-I2', 'c10-I3'].map(de);
    [...Is, V01, D1].forEach((x) => FAV.add(x.prompt_imagen));   // el ❤ automático de la maqueta; MAD no: Leandro no la elige
    planPorItem(() => null);   // sólo para la hora de cada clic (TENV)
    const enFlow = () => [...GENS.values()].filter((G) => !G.listo && !G.rechCupo).length;
    const esp = [];   // cada vistazo con «Esperan tu elección»: lo que la Flow falsa tenía generándose
    const iv = setInterval(() => { const x = run(); if (x.estado === 'espera' && /^Esperan tu elección: /.test(x.msg || '')) esp.push({ ms: Date.now(), enFlow: enFlow(), envios: ENVIOS.length, msg: String(x.msg) }); }, 100);
    const m = muestreo();
    await panel('empezar');
    // la espera QUIETA 3 s: con la imagen de V01 lista y su ❤ (el de la maqueta, a los 600 ms) en camino, la corrida dice un
    // momento «Esperan tu elección: MAD, V01», y es cierto; lo que se mira es la espera que queda cuando todo lo independiente salió
    let desdeEsp = 0;
    await hasta(() => {
      if (!(estado() === 'espera' && /^Esperan tu elección: /.test(run().msg || ''))) { desdeEsp = 0; return false; }
      if (!desdeEsp) desdeEsp = Date.now();
      return Date.now() - desdeEsp >= 3000;
    }, 240e3, '«Esperan tu elección» quieta 3 s (todo lo independiente hecho)');
    const et = (it, video) => CF.etiqueta(it) + (video ? ':v' : '');
    const orden = ENVIOS.map((x) => { const it = deItem(x.prompt); return it ? et(it, x.video) : '?'; });
    // (a) + (d) lo que salió ANTES de elegir MAD: MAD, I1, I2, I3, la imagen de V01 y su video, de a uno y en ese orden
    const esperado = ['MAD', 'I1', 'I2', 'I3', 'V01', 'V01:v'];
    chequeo(JSON.stringify(orden) === JSON.stringify(esperado), '(a/d) sin elegir MAD salió ' + JSON.stringify(orden) + ' (esperaba ' + JSON.stringify(esperado) + ': lo independiente no espera a MAD)');
    chequeo([...Is, V01].every((x) => prog(x.id).estado === 'hecho') && envDe(D1) === 0 && envDe(A01, true) === 0, '(a) al «Esperan…»: ' + items().map((i) => CF.etiqueta(i) + ' ' + (prog(i.id).estado || '-')).join(' · ') + ' (esperaba I1-I3 y V01 hechos, D1 y A01 sin salir)');
    chequeo(ENVIOS.every((x) => x.enCurso.imagen + x.enCurso.video === 0), '(a) 1 a la vez: un envío salió con algo en curso: ' + JSON.stringify(ENVIOS.filter((x) => x.enCurso.imagen + x.enCurso.video).map((x) => ({ g: x.g, enCurso: x.enCurso }))));
    // (b) la espera nombra a la madre y a nadie más
    const msgB = String(run().msg || '');
    chequeo(/^Esperan tu elección: MAD( · |$)/.test(msgB), '(b) la espera dice «' + msgB.slice(0, 160) + '» (esperaba «Esperan tu elección: MAD»)');
    // (c) el ❤ de MAD en Flow (como Leandro: en su tarjeta 2) → D1 sale enseguida, después el video de A01
    const GM = [...GENS.values()].find((G) => !G.video && G.prompt === MAD.prompt_imagen);
    const bf = GM && GM.tiles[1] && GM.tiles[1].querySelector('[aria-label="' + L.favNo + '"]');
    chequeo(!!bf, '(c) no encontré el ❤ de la tarjeta de MAD');
    const tCor = Date.now();
    if (bf) { MAQ++; bf.click(); MAQ--; }
    await hasta(() => envDe(D1) >= 1, 60e3, 'D1 sale después del ❤ de MAD');
    const eD1 = ENVIOS.find((x) => x.prompt === D1.prompt_imagen);
    const tarda = eD1 ? TENV[eD1.g] - tCor : null;
    chequeo(eD1 && tarda >= 0 && tarda <= 20e3, '(c) D1 salió ' + (tarda == null ? 'nunca' : Math.round(tarda / 1000) + ' s') + ' después del ❤ (esperaba ≤ 20 s)');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 240e3, 'terminado');
    clearInterval(iv);
    m.parar();
    // (a) «Esperan tu elección» nunca con algo generándose en Flow, nunca antes de que salgan las imágenes independientes (MAD,
    // I1-I3 y la de V01: 5 envíos) y nunca nombrando a I1-I3 (V01 sí, el momento entre su imagen lista y su ❤)
    const mal = esp.filter((x) => x.enFlow > 0 || x.envios < 5 || /\bI[123]\b/.test(x.msg.replace(/^Esperan tu elección: /, '')));
    chequeo(!mal.length, '(a) «Esperan tu elección» con algo en vuelo o antes de lo independiente: ' + JSON.stringify(mal.slice(0, 3)));
    const eA = ENVIOS.find((x) => x.video && x.prompt === A01.prompt_video);
    const eV = ENVIOS.find((x) => x.video && x.prompt === V01.prompt_video);
    chequeo(eV && TENV[eV.g] < tCor && eA && TENV[eA.g] > tCor && (!eD1 || TENV[eA.g] > TENV[eD1.g]), '(d) el video de V01 antes del ❤ y el de A01 después de D1: ' + JSON.stringify({ V01: eV ? TENV[eV.g] - tCor : null, A01: eA ? TENV[eA.g] - tCor : null, D1: tarda }));
    const otras = [...m.esperas].filter((x) => !/^Esperan tu elección: /.test(x));
    chequeo(!otras.length && !m.estados.has('pausa') && !m.bloqueo, 'la corrida se frenó por otra cosa (estados ' + [...m.estados].join(',') + ' · esperas ' + JSON.stringify([...m.esperas]) + ')');
    chequeo(todoHecho() && mp4().length === 2, 'no salió todo: ' + items().map((i) => i.id + ' ' + prog(i.id).estado).join(' · ') + ' · mp4 ' + mp4().length);
    const imgs = [MAD, D1, ...Is, V01];
    chequeo(imgs.every((x) => envDe(x) === 1) && envDe(A01, true) === 1 && envDe(V01, true) === 1 && ENVIOS.length === 8, 'envíos (esperaba uno por imagen y por video, 8): ' + imgs.map((x) => CF.etiqueta(x) + ' ' + envDe(x)).join(' · ') + ' · A01:v ' + envDe(A01, true) + ' · V01:v ' + envDe(V01, true));
    chequeo(!CUPO_RECH.length && !cuposLog().length, 'cupos sin FLOW.cupos: ' + JSON.stringify(CUPO_RECH.slice(0, 2)));
    finOk('C10');
    sinFreno('C10');
    archivosOk();
    return 'antes del ❤ ' + orden.join(' → ') + ' · «' + msgB.slice(0, 60) + '» · D1 ' + (tarda == null ? '?' : Math.round(tarda / 100) / 10 + ' s') + ' después del ❤ · esperas ' + esp.length;
  },
  // C11. (revisión M1; el 27-10 13:46 con la T5 puesta) LAS IMÁGENES TRABADAS CON VIDEOS EN CURSO. B1 y B2 (b-roll, ❤) mandan sus
  //     videos (20 s) mientras MAD espera la elección; el panel la elige y D1 (derivada de MAD, ❤) sale con los 2 videos en curso.
  //     Flow rechaza TODA imagen mientras haya un video en curso (la traba: cupo de imágenes 0) y después destraba. Cada rechazo es con
  //     0 imágenes nuestras en curso → la máquina BLOQUEO de LAS IMÁGENES («no hay ninguna imagen nuestra en curso (2 videos sí:
  //     siguen)»), NUNCA un cupo (ni 'total' ni de imágenes: antes aprendía total 2 → 1 y dejaba todo de a uno 6 h). Los videos
  //     siguen y terminan; la sonda sale cuando Flow destraba y las otras dos imágenes salen JUNTAS (una con otra imagen en curso),
  //     sin la fila «espera un cupo de Flow», sin pausa. Todo sale
  async 'cu-traba-imagenes'() {
    await montar(perfil());
    const cola = { tanda: 'C11T', piezas: { c11: {} }, items: [
      { id: 'c11-B1', pieza: 'c11', carpeta: 'c11', tipo: 'video_broll', prompt_imagen: 'Primer plano de una oreja con luz cálida, fondo desenfocado de living.', prompt_video: 'Static camera. Slow push-in on the ear.' },
      { id: 'c11-B2', pieza: 'c11', carpeta: 'c11', tipo: 'video_broll', prompt_imagen: 'Manos de una mujer mayor sosteniendo una taza de té junto a la ventana.', prompt_video: 'Static camera. Steam rises slowly from the cup.' },
      { id: 'c11-MAD', pieza: 'c11', carpeta: 'c11', tipo: 'imagen', prompt_imagen: 'Hombre mayor en un sillón de cuero con los ojos cerrados, gesto de molestia por un zumbido.' },
      { id: 'c11-D1', pieza: 'c11', carpeta: 'c11', tipo: 'imagen', derivada_de: 'c11-MAD', prompt_imagen: 'El mismo hombre mayor sonriendo aliviado en su sillón, luz cálida de la tarde.' },
      { id: 'c11-D2', pieza: 'c11', carpeta: 'c11', tipo: 'imagen', derivada_de: 'c11-MAD', prompt_imagen: 'El mismo hombre mayor leyendo el diario junto a la ventana, gesto tranquilo.' },
      { id: 'c11-D3', pieza: 'c11', carpeta: 'c11', tipo: 'imagen', derivada_de: 'c11-MAD', prompt_imagen: 'El mismo hombre mayor tomando mate en el patio, mañana soleada.' },
    ] };
    let r = await puente('cargar_cola', { cola, reemplazar: true });
    chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
    await CF.ajustarCfg(S, { a_la_vez: 3 });
    const de = (id) => items().find((i) => i.id === id);
    const Bs = ['c11-B1', 'c11-B2'].map(de), MAD = de('c11-MAD'), Ds = ['c11-D1', 'c11-D2', 'c11-D3'].map(de);
    Bs.forEach((x) => FAV.add(x.prompt_imagen));
    Ds.forEach((x) => FAV.add(x.prompt_imagen));   // MAD la elige el panel, recién con los 2 videos en curso
    // la traba de Flow: con un video nuestro en curso NINGUNA imagen pasa (cupo de imágenes 0); sin videos en curso, destraba
    planPorItem((it, vez, info) => {
      FLOW.cupos = !info.video && enCursoFlow(info.cuenta).video > 0 ? { imagen: 0 } : null;
      return info.video ? { dura: 20000 } : null;
    });
    const m = muestreo();
    await panel('empezar');
    await hasta(() => videosE().length >= 2 && ((store.opciones || {}).items || []).some((o) => o.id === MAD.id), 150e3, 'los 2 videos salieron y MAD espera la elección');
    const tVid = Date.now();
    r = await panel('elegir', { item: MAD.id, n: 1 });
    chequeo(r && r.ok, 'elegir MAD: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 240e3, 'terminado');
    m.parar();
    const r0 = CUPO_RECH[0];
    const vAntes = r0 ? videosE().filter((e) => TENV[e.g] < TENV[r0.g] && !e.rechCupo).length : 0;
    chequeo(r0 && r0.ya === 0 && r0.tot >= 2 && !r0.video && TENV[r0.g] > tVid && vAntes === 2, '(precondición) el 1.er rechazo no fue una imagen con 0 imágenes y los 2 videos en curso: ' + JSON.stringify(CUPO_RECH.slice(0, 3)) + ' · videos antes ' + vAntes);
    chequeo(!cuposLog().length && !Object.keys(m.aprendio).length && !Object.keys(((store.cuentas || {})[CU[0]] || {}).cupos || {}).length, 'aprendió un cupo con las imágenes trabadas (esperaba ninguno: ni total ni de imágenes): ' + JSON.stringify(cuposLog()) + ' · ' + JSON.stringify(m.aprendio));
    const b = m.bloqueo || {};
    chequeo(b.clase === 'limite' && b.tipo === 'imagen' && b.cuenta === CU[0], 'run.bloqueo (esperaba el límite de LAS IMÁGENES en leannnroldan): ' + JSON.stringify(m.bloqueo));
    const sig11 = (r0 ? r0.tot : '?') + ' videos sí: siguen';   // las generaciones de los 2 videos en curso
    chequeo(logTiene(new RegExp('^⏳ Flow dice «.+» en leannnroldan \\(las imágenes\\) y no hay ninguna imagen nuestra en curso \\(' + sig11 + '\\): no mando las imágenes ahí; reintento 1 de 3 a las \\d\\d:\\d\\d')), 'sin el golpe «… (las imágenes) y no hay ninguna imagen nuestra en curso (' + sig11 + '): …»: ' + ultimas(12));
    chequeo(!logTiene(/\(los videos\) y no hay/) && !CUPO_RECH.some((x) => x.video) && Bs.every((x) => envDe(x, true) === 1), 'los videos se frenaron: ' + Bs.map((x) => envDe(x, true)).join('/') + ' · ' + JSON.stringify(CUPO_RECH.filter((x) => x.video)));
    const rech = new Set(CUPO_RECH.map((x) => x.g));
    const okD = ENVIOS.filter((e) => !e.video && !rech.has(e.g) && Ds.some((x) => x.prompt_imagen === e.prompt));
    chequeo(okD.length === 3 && okD.some((e) => e.enCurso.imagen >= 1), 'las imágenes no salieron juntas al destrabar (esperaba 3, una con otra imagen en curso): ' + JSON.stringify(okD.map((e) => e.enCurso)));
    chequeo(!Ds.some((x) => m.filas.has(x.id)), 'una derivada dijo «' + FILA + '» (filas: ' + [...m.filas].join(',') + ')');
    chequeo(!m.cupos.length, 'run.cupos (esperaba nada): ' + JSON.stringify(m.cupos.slice(0, 2).map((x) => [x.estado, x.msg, x.c])));
    chequeo(!m.estados.has('pausa') && !m.estados.has('frenado'), 'la corrida se frenó (estados ' + [...m.estados].join(',') + ')');
    chequeo(todoHecho() && mp4().length === 2, 'no salió todo: ' + items().map((i) => i.id + ' ' + prog(i.id).estado).join(' · ') + ' · mp4 ' + mp4().length);
    finOk('C11');
    sinFreno('C11');
    archivosOk();
    return 'rechazos ' + CUPO_RECH.length + ' (1.º con ' + (r0 ? r0.ya + '/' + r0.tot : '?') + ' en curso) · bloqueo ' + (b.tipo || '?') + ' · al destrabar ' + okD.map((e) => e.enCurso.imagen).join(',') + ' imágenes en curso al clic';
  },
  // C12. (revisión M1) UN 'TOTAL' VIEJO: cuentas.cupos.total = 1 guardado por la 0.7.2.11 (vigente) no frena nada: 3 b-roll con
  //     «a la vez» 3 sacan las imágenes y los videos (45 s) de a 3 (con el total mirado, todo salía de a uno). No aprende nada
  async 'cu-total-viejo'() {
    await montar(perfil());
    const now = Date.now();
    const viejo = { tope: 1, ms: now, hasta: now + 3600e3, t: '', n: 1 };
    store.cuentas = { ...(store.cuentas || {}), [CU[0]]: { ...((store.cuentas || {})[CU[0]] || {}), cupos: { total: viejo } } };
    await cargar({ broll: 3, aLaVez: 3 });
    planPorItem((it, vez, info) => (info.video ? { dura: 45000 } : null));
    const m = muestreo();
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 240e3, 'terminado');
    m.parar();
    const maxI = Math.max(0, ...imagenesE().map((e) => e.enCurso.imagen + e.x));
    const maxV = Math.max(0, ...videosE().map((e) => e.enCurso.video + e.x));
    chequeo(maxV === 3, 'los videos no llegaron a 3 a la vez (el total viejo los frenó): máx ' + maxV + ' · ' + JSON.stringify(videosE().map((e) => e.enCurso)));
    chequeo(imagenesE().some((e) => e.enCurso.imagen > 0), 'las imágenes salieron de a una (el total viejo las frenó): ' + JSON.stringify(imagenesE().map((e) => e.enCurso)) + ' · máx ' + maxI);
    chequeo(!m.cupos.length && !m.filas.size, 'run.cupos / la fila «' + FILA + '» con el total viejo: ' + JSON.stringify(m.cupos.slice(0, 2).map((x) => [x.estado, x.msg, x.c])) + ' · filas ' + [...m.filas].join(','));
    chequeo(!cuposLog().length && !CUPO_RECH.length, 'aprendió / chocó: ' + JSON.stringify(cuposLog()));
    chequeo(todoHecho() && mp4().length === 3, 'no salió todo: ' + items().map((i) => i.id + ' ' + prog(i.id).estado).join(' · ') + ' · mp4 ' + mp4().length);
    finOk('C12');
    sinFreno('C12');
    archivosOk();
    return 'con el total viejo (1): videos ' + maxV + ' a la vez · imágenes hasta ' + maxI + ' tarjetas';
  },
};

(async () => {
  let resumen = '';
  try {
    if (!E[MODO]) throw new Error('escenario desconocido: ' + MODO);
    CF = require(EXT + 'comun.js');
    Object.assign(SELJ.ext, { variantes_video: 1, forzar_hl: true });   // los de fábrica (como escenarios_cuentas.js)
    BAJAR_EN_ARRANQUE = false;   // «bajar videos» como viene: PRENDIDO (regla 03-11)
    resumen = await E[MODO]();
    chequeo(!NOTAS.some((x) => /NO REAL/.test(x)), 'clic no real');
    chequeo(!REHACER.some((x) => !x.maq), 'tocó el ↻ de una tarjeta (se reenvía sólo por la caja del prompt): ' + JSON.stringify(REHACER));
    chequeo(navsCuenta().length === 0, 'cambió de cuenta (corre con UNA): ' + JSON.stringify(navsCuenta().map((n) => n.url)));
    for (const n of NAVS) {   // regla 03-11 d: nunca un email en la dirección; siempre hl=es; nunca AccountChooser ni otra página
      const u = new URL(n.url);
      chequeo(!/@|%40/i.test(n.url), 'EMAIL en la dirección: ' + n.url);
      chequeo(u.origin === 'https://flow.google.com' && u.searchParams.get('hl') === 'es' && !u.searchParams.has('authuser'), 'dirección rara: ' + n.url);
    }
    chequeo(!CUENTA_PAG || !CUENTA_PAG.abierto(), 'quedó abierto el panel de la cuenta');
  } catch (e) {
    FALLAS.push('EXCEPCIÓN ' + (e && e.stack));
  }
  if (FALLAS.length) {
    console.log('LOG\n  ' + LOG().slice(-45).join('\n  '));
    console.log('NOTAS ' + NOTAS.join(' | ').slice(-2500));
  }
  console.log(`VEREDICTO ${MODO} ${FALLAS.length ? 'FALLA' : 'OK'} · ${resumen || ''}` + (FALLAS.length ? '\n  - ' + [...new Set(FALLAS)].slice(0, 12).join('\n  - ') : ''));
  process.exit(0);
})();
