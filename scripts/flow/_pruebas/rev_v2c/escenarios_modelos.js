// ---------------- escenarios del grupo «modelos» (0.7.2 T4, BRIEF-072 §2.6, Leandro #4 y #5): el LÍMITE DIARIO DE UN MODELO de
// imagen. Flow dice «You've reached the daily limit for Nano Banana Pro generations. Try using a different model.» en la tarjeta:
// ese modelo queda limitado en ESA cuenta modelo_limitado_s y el ítem vuelve a la cola SIN rechazo, sin «3 de 5», sin tope y sin
// espera; sale ya con el modelo siguiente de modelos_imagen. Los 3 limitados: limite_modelo_todos = "rotar" (otra cuenta) o
// "pausa". Un VIDEO con ese aviso sigue siendo límite general (nunca pasa a un modelo más caro, #5).
//   N1 md-sigue-otro · N1b md-aviso-otro (anti-cuelgue) · N2 md-todos-pausa / md-todos-rotar · N3 md-sin-nombre · N4 md-video-general
//   (revisión T1-T3 #7) md-cuenta-tarde (avatar a los 3 s) · md-cuenta-sin (no llega: «@?» → la cuenta) · md-cuenta-seguir
// Sobre la Flow MULTICUENTA de arnes_v2c.js (como escenarios_bloqueo.js). FLOW.limitados = { 'Nano Banana Pro': true } hace que la
// Flow falsa rechace con el aviso 5 cada IMAGEN que sale con ese modelo (limitadosEn). Se corren con maqueta_modelos.js; prefijo «md-».
// NADA de Chrome, perfiles ni extensiones de verdad: todo es la página falsa de jsdom (regla 03-11 e).
V2J.modelo_limitado_s = 5;   // (BRIEF §2.6: real 86400, prueba 5) los escenarios que necesitan que dure toda la prueba lo pisan abajo
V2J.limite_modelo_todos = 'rotar';   // (Leandro 05-11, BRIEF §9 #4) el default del json; md-todos-pausa lo pisa
if (['md-sigue-otro', 'md-todos-pausa', 'md-todos-rotar', 'md-sin-nombre', 'md-aviso-otro', 'md-inusual-modelo', 'md-toast-modelo', 'md-no-ofrece', 'md-pausa-video'].includes(MODO)) V2J.modelo_limitado_s = 300;
if (MODO === 'md-toast-modelo') V2J.limite_nada_s = 6;   // (revisión T4 #3) el «no salió nada» con el toast, sin esperar 60 s
if (['md-todos-pausa', 'md-pausa-video'].includes(MODO)) V2J.limite_modelo_todos = 'pausa';
if (['md-cuenta-sin', 'md-cuenta-seguir', 'md-cuenta-choque'].includes(MODO)) V2J.cuenta_espera_s = 2;   // (#7 b/c) el avatar no llega a tiempo
if (MODO === 'md-todos-rotar') V2J.limite_modelo_todos = 'rotar';
if (MODO === 'md-cuenta-choque') V2J.bloqueo_cortos_s = [30, 30, 30];   // (revisión T4 #10) el «@?» nuevo, con su «hasta» MÁS TARDE que la enfriada

const CU = ['leannnroldan@gmail.com', 'leaaroldan@gmail.com', 'lean.rldn@gmail.com', 'kojicobeauty@gmail.com'];
const PROY = ['25c52755-2314-493b-8349-f910aa55fc9d', '3a1f0c2e-7b4d-4e8a-9c61-0d2e5f7a8b90', '4b2e1d3f-8c5e-4f9b-8d72-1e3f6a8b9c01', '5c3f2e4a-9d6f-4a0c-9e83-2f4a7b9c0d12'];
const LP_ = 'Veo 3.1 - Lite [Lower Priority]';
const PAGA = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', LP_, 'Omni 1.1 Flash'];
const PAGA_SIN_LP = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Omni 1.1 Flash'];
const SOLO_VEO = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Veo 3.1 - Quality'];
function perfil(cambios = {}) {   // el perfil «leo» (4 cuentas) de escenarios_bloqueo.js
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
  store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0], cuentas: CU.slice(), proyectos: Object.fromEntries(CU.map((e, i) => [e, PROY[i]])), ...(cfg || {}) };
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
const INUS_TX = 'We noticed some unusual activity. Please try again later.';
// el aviso 5 de Flow (BRIEF §2.6, medido): la tarjeta de la imagen dice esto con el modelo limitado · (revisión T4 #4) CON el 🍌
// delante del nombre, como lo muestra Flow (regla-flow-limite-diario-modelo.json:7, diff-vivo-071.txt:107)
const AVISO5 = (m) => ['Failed', "You've reached the daily limit for " + (/^Nano Banana/.test(m) ? '🍌 ' : '') + m + ' generations. Try using a different model.'];
const AVISO5_SIN = ['Failed', "You've reached the daily limit. Try using a different model."];   // N3: sin nombre de modelo capturable
const sinFreno = (que) => {
  chequeo(!store.frenoCuenta, que + ': quedó un FRENO DE CUENTA: ' + JSON.stringify(store.frenoCuenta || null));
  chequeo(!logTiene(/^⛔ FRENO DE CUENTA/), que + ': el registro dice FRENO DE CUENTA');
};
const TENV = {};   // g → Date.now() del clic
// el plan por envío: fn(item, vez, info) → plan de la Flow falsa (vez = 1.ª, 2.ª… vez que sale ESE ítem con ESE tipo). Con
// FLOW.limitados, la IMAGEN que sale con un modelo limitado se rechaza con el aviso 5 (FLOW.aviso5(modelo) cambia el texto)
function planPorItem(fn) {
  const veces = {};
  FLOW.alEnviar = (g, info) => {
    TENV[g] = Date.now();
    const it = deItem(info.prompt);
    const k = (it ? it.id : '?') + (info.video ? ':v' : ':i');
    veces[k] = (veces[k] || 0) + 1;
    const p = (it && fn(it, veces[k], info)) || null;
    if (p) return p;
    if (!info.video && FLOW.limitados && FLOW.limitados[info.modelo]) return { nodos: (FLOW.aviso5 || AVISO5)(info.modelo), dura: 1500 };
    return null;
  };
}
// cada archivo bajado es de SU ítem (acá el reintento repite el prompt a propósito)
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

const E = {
  // (revisión T1-T3 #7, a) el avatar «Cuenta de Google» recién a los 3 s del arranque y un aviso de ACTIVIDAD INUSUAL nuevo en ese
  //     rato: la corrida ESPERA la cuenta (cuenta_espera_s, 10 s) en vez de pausarse «sin cuenta», y el inusual golpea en ELLA → el
  //     1.er envío es la SONDA (run.bloqueo.clase = inusual, en leannnroldan), no un envío libre. Sin el arreglo: «No veo la cuenta»
  //     → pausa (se hace lo de Leandro: Frenar + Empezar con el avatar ya a la vista, y se mira el 1.er envío de esa corrida)
  async 'md-cuenta-tarde'() {
    await montar(perfil());
    await cargar({ ugc: 1, aLaVez: 1 });
    const [i1] = items();
    let alPrimero = null;
    planPorItem((it, vez, info) => { if (!alPrimero) alPrimero = { bloqueo: run().bloqueo ? { ...run().bloqueo } : null, cuenta: info.cuenta, video: info.video }; return null; });
    const barra = $('#barra-cuenta');
    barra.remove();
    NOTAS.push(seg() + ' SIN avatar');
    await panel('empezar');
    if (!(await hasta(() => /Arrancando/.test(run().msg || ''), 10e3, 'la corrida arrancando'))) return ultimas();
    aviso('alert', INUS_TX);   // NUEVO: después de la base del inusual (marcarBaseInusual), con la cuenta todavía sin ver
    setTimeout(() => { d.body.prepend(barra); NOTAS.push(seg() + ' vuelve el avatar'); }, 3000);
    await hasta(() => ENVIOS.length > 0 || (estado() === 'pausa' && /No veo la cuenta/.test(run().msg || '')), 90e3, 'el 1.er envío (o la pausa sin cuenta)');
    const pausoSinCuenta = !ENVIOS.length;
    if (pausoSinCuenta) {   // lo de Leandro: Frenar + Empezar (el avatar ya está)
      FALLAS.push('se pausó «sin cuenta» aunque el avatar apareció a los 3 s: ' + String(run().msg || '').slice(0, 160));
      await panel('frenar');
      await hasta(() => !['corriendo', 'pausa'].includes(estado()), 20e3, 'frenada');
      await esperar(500);
      await panel('empezar');
      await hasta(() => ENVIOS.length > 0, 90e3, 'el 1.er envío tras Frenar + Empezar');
    }
    const b = (alPrimero && alPrimero.bloqueo) || {};
    chequeo(logTiene(/^⚠ Flow avisa actividad inusual en (leannnroldan|esta cuenta): /), 'el aviso inusual no golpeó (la prueba no prueba nada): ' + LOG().filter((l) => /inusual/.test(l)).join(' | ').slice(0, 600));
    chequeo(b.clase === 'inusual' && b.cuenta === CU[0], 'el 1.er envío salió LIBRE (sin el bloqueo inusual de leannnroldan): ' + JSON.stringify(alPrimero));
    chequeo(logTiene(/^· .+: SONDA de la actividad inusual \(reintento 1 de 3\) en leannnroldan: no mando nada más ahí hasta ver cómo sale$/), 'el 1.er envío no es la SONDA de la actividad inusual en leannnroldan: ' + ultimas(12));
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    chequeo(logTiene(/^✓ se destrabó la actividad inusual en leannnroldan/), 'sin «✓ se destrabó la actividad inusual en leannnroldan»: ' + ultimas());
    chequeo(enviosDe(i1.id).length === 1, 'la sonda salió bien y es el único envío de ' + i1.id + ': ' + enviosDe(i1.id).length);
    sinFreno('#7');
    archivosOk();
    return (pausoSinCuenta ? 'PAUSA sin cuenta · ' : 'sin pausa · ') + '1.er envío con bloqueo ' + JSON.stringify({ clase: b.clase, fase: b.fase, cuenta: b.cuenta });
  },
  // (revisión T1-T3 #7, b) el avatar NO llega en cuenta_espera_s (pisado a 2 s): «No veo la cuenta» → pausa, y el inusual nuevo
  //     golpea SIN cuenta (clave inusual@?). Leandro hace Frenar + Empezar con el avatar ya a la vista: ese bloqueo es de la cuenta
  //     que se ve (adoptarBloqSinCuenta) → el 1.er envío es la SONDA, no un envío libre (antes, la clave «@?» no la veía nadie)
  async 'md-cuenta-sin'() {
    await montar(perfil());
    await cargar({ ugc: 1, aLaVez: 1 });
    const [i1] = items();
    let alPrimero = null;
    planPorItem((it, vez, info) => { if (!alPrimero) alPrimero = { bloqueo: run().bloqueo ? { ...run().bloqueo } : null, cuenta: info.cuenta, video: info.video }; return null; });
    const barra = $('#barra-cuenta');
    barra.remove();
    NOTAS.push(seg() + ' SIN avatar');
    await panel('empezar');
    if (!(await hasta(() => /Arrancando/.test(run().msg || ''), 10e3, 'la corrida arrancando'))) return ultimas();
    aviso('alert', INUS_TX);
    if (!(await hasta(() => estado() === 'pausa' && /No veo la cuenta/.test(run().msg || ''), 60e3, 'la pausa «No veo la cuenta»'))) return ultimas(12);
    await esperar(800);
    chequeo(!ENVIOS.length, 'mandó sin ver la cuenta: ' + ENVIOS.length);
    chequeo(logTiene(/^⚠ Flow avisa actividad inusual en esta cuenta: /), 'el aviso no golpeó con la cuenta sin ver (la prueba no prueba nada): ' + LOG().filter((l) => /inusual/.test(l)).join(' | ').slice(0, 600));
    d.body.prepend(barra);
    NOTAS.push(seg() + ' vuelve el avatar');
    await panel('frenar');
    await hasta(() => !['corriendo', 'pausa'].includes(estado()), 20e3, 'frenada');
    await esperar(500);
    await panel('empezar');
    await hasta(() => ENVIOS.length > 0, 90e3, 'el 1.er envío tras Frenar + Empezar');
    const b = (alPrimero && alPrimero.bloqueo) || {};
    chequeo(b.clase === 'inusual' && b.cuenta === CU[0], 'el 1.er envío salió LIBRE (la clave «@?» no pasó a leannnroldan): ' + JSON.stringify(alPrimero));
    chequeo(logTiene(/^· el bloqueo de antes de ver la cuenta \(actividad inusual\) es de leannnroldan$/), 'sin «· el bloqueo de antes de ver la cuenta (actividad inusual) es de leannnroldan»: ' + ultimas(12));
    chequeo(logTiene(/^· .+: SONDA de la actividad inusual \(reintento 1 de 3\) en leannnroldan: no mando nada más ahí hasta ver cómo sale$/), 'el 1.er envío no es la SONDA de la actividad inusual en leannnroldan: ' + ultimas(12));
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    chequeo(logTiene(/^✓ se destrabó la actividad inusual en leannnroldan/), 'sin «✓ se destrabó la actividad inusual en leannnroldan»: ' + ultimas());
    chequeo(enviosDe(i1.id).length === 1, 'la sonda salió bien y es el único envío de ' + i1.id + ': ' + enviosDe(i1.id).length);
    sinFreno('#7');
    archivosOk();
    return '1.er envío con bloqueo ' + JSON.stringify({ clase: b.clase, fase: b.fase, cuenta: b.cuenta });
  },
  // (revisión T1-T3 #7, c) «No veo la cuenta» → pausa (el cartel dice «tocá Seguir»); el avatar vuelve y Leandro toca SEGUIR: la
  //     corrida ve la cuenta y manda (antes no la releía: el Seguir volvía a pausar «sin cuenta» y había que Frenar + Empezar)
  async 'md-cuenta-seguir'() {
    await montar(perfil());
    await cargar({ ugc: 1, aLaVez: 1 });
    const [i1] = items();
    const barra = $('#barra-cuenta');
    barra.remove();
    NOTAS.push(seg() + ' SIN avatar');
    await panel('empezar');
    if (!(await hasta(() => estado() === 'pausa' && /No veo la cuenta/.test(run().msg || ''), 60e3, 'la pausa «No veo la cuenta»'))) return ultimas(12);
    d.body.prepend(barra);
    NOTAS.push(seg() + ' vuelve el avatar');
    await esperar(500);
    const rs = await panel('seguir');
    chequeo(rs && rs.ok, 'el Seguir del panel: ' + JSON.stringify(rs));
    const t0 = Date.now();
    await hasta(() => estado() === 'terminado' || (Date.now() - t0 > 5000 && estado() === 'pausa' && /No veo la cuenta/.test(run().msg || '')), 90e3, 'terminado tras el Seguir');
    chequeo(estado() === 'terminado', 'tras el Seguir no terminó (¿volvió a pausar «sin cuenta»?): ' + estado() + ' · ' + String(run().msg || '').slice(0, 160) + ' · envíos ' + ENVIOS.length);
    chequeo(enviosDe(i1.id).length === 1, 'envíos de ' + i1.id + ' tras el Seguir: ' + enviosDe(i1.id).length);
    chequeo(logTiene(/^👤 Cuenta: leannnroldan \(\/u\/0\/\) · la veo recién ahora$/), 'sin «👤 Cuenta: leannnroldan (/u/0/) · la veo recién ahora»: ' + ultimas(12));
    chequeo(ENVIOS.every((e) => e.cuenta === CU[0]), 'salió en otra cuenta: ' + ENVIOS.map((e) => e.cuenta).join(' · '));
    sinFreno('#7c');
    archivosOk();
    return estado() + ' tras el Seguir · envíos ' + ENVIOS.length;
  },
  // (revisión T4 #10) CHOQUE de claves al conocer la cuenta: la corrida anterior dejó un inusual de leannnroldan ENFRIANDO (bloqMem:
  //     enfriada 1, tras los 3 reintentos); sin el avatar (no llega: «No veo la cuenta», como md-cuenta-sin) un aviso inusual nuevo
  //     abre «inusual@?» en reintento 1 con su hora MÁS TARDE. Frenar + Empezar con el avatar: al ver la cuenta queda la MÁS AVANZADA
  //     (enfriada 1) con la hora más tarde y los golpes de las dos. Sin el arreglo, la «@?» pisaba todo: la máquina volvía a
  //     «reintento 1 de 3» (≤ 6 sondas más con actividad inusual)
  async 'md-cuenta-choque'() {
    await montar(perfil());
    await cargar({ ugc: 1, aLaVez: 1 });
    const ahora = Date.now();
    store.bloqMem = { ms: ahora, b: [{ clave: 'inusual@' + CU[0], clase: 'inusual', tipo: null, cuenta: CU[0], fase: 'enfriando', k: 3, e: 1, hasta: ahora + 60e3,
      s: 'actividad inusual', texto: INUS_TX, item: null, sonda: null, golpes: ['viejo#1'], t0: ahora - 120e3, desde: '2026-11-05 00:00:00' }] };
    let alPrimero = null;
    planPorItem(() => {
      if (!alPrimero) {
        const m = ((store.bloqMem || {}).b || []).find((x) => x.clave === 'inusual@' + CU[0]) || null;
        alPrimero = { bloqueo: run().bloqueo ? { ...run().bloqueo } : null, golpes: m ? m.golpes : null, claves: ((store.bloqMem || {}).b || []).map((x) => x.clave) };
      }
      return null;
    });
    const barra = $('#barra-cuenta');
    barra.remove();
    NOTAS.push(seg() + ' SIN avatar');
    await panel('empezar');
    if (!(await hasta(() => /Arrancando/.test(run().msg || ''), 10e3, 'la corrida arrancando'))) return ultimas();
    aviso('alert', INUS_TX);
    if (!(await hasta(() => estado() === 'pausa' && /No veo la cuenta/.test(run().msg || ''), 60e3, 'la pausa «No veo la cuenta»'))) return ultimas(12);
    await esperar(800);
    chequeo(logTiene(/^⚠ Flow avisa actividad inusual en esta cuenta: /), 'el aviso no golpeó con la cuenta sin ver (la prueba no prueba nada): ' + LOG().filter((l) => /inusual/.test(l)).join(' | ').slice(0, 400));
    d.body.prepend(barra);
    NOTAS.push(seg() + ' vuelve el avatar');
    await panel('frenar');
    await hasta(() => !['corriendo', 'pausa'].includes(estado()), 20e3, 'frenada');
    await esperar(500);
    await panel('empezar');
    await hasta(() => ENVIOS.length > 0, 120e3, 'el 1.er envío (la sonda)');
    const b = (alPrimero && alPrimero.bloqueo) || {};
    chequeo(logTiene(/^· el bloqueo de antes de ver la cuenta \(actividad inusual\) es de leannnroldan$/), 'no hubo choque de claves (la prueba no prueba nada): ' + ultimas(12));
    chequeo(b.clase === 'inusual' && b.cuenta === CU[0] && b.fase === 'enfriando' && b.k === 1, 'al conocer la cuenta el bloqueo volvió atrás (esperaba la enfriada 1): ' + JSON.stringify({ fase: b.fase, k: b.k, cuenta: b.cuenta }));
    chequeo(alPrimero && Array.isArray(alPrimero.golpes) && alPrimero.golpes.includes('viejo#1'), 'se perdieron los golpes de la clave de la cuenta: ' + JSON.stringify(alPrimero && alPrimero.golpes));
    chequeo(alPrimero && !alPrimero.claves.some((k) => /@\?$/.test(k)), 'quedó una clave «@?»: ' + JSON.stringify(alPrimero && alPrimero.claves));
    chequeo(logTiene(/^· .+: SONDA de la actividad inusual \(enfriada 1 de 3\) en leannnroldan: /), 'la sonda no es la de la enfriada 1: ' + LOG().filter((l) => /SONDA/.test(l)).join(' | ').slice(0, 300));
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    sinFreno('#10');
    return 'al 1.er envío ' + JSON.stringify({ fase: b.fase, k: b.k }) + ' · golpes ' + JSON.stringify(alPrimero && alPrimero.golpes);
  },
  // N1 (BRIEF §2.6). el ítem sale con Nano Banana Pro (el elegido en el panel) y Flow trae el aviso 5 «daily limit for Nano Banana
  //     Pro generations»: Pro queda limitado en leannnroldan y el ítem se reenvía ENSEGUIDA con Nano Banana 2.1 (el 1.º libre de
  //     modelos_imagen), sin rechazo (ventana), sin «3 de 5», sin tope (reintentos_limite) y sin bloqueo / espera
  async 'md-sigue-otro'() {
    await montar(perfil(), { modeloImagen: 'Nano Banana Pro' });
    await cargar({ broll: 1, aLaVez: 1 });
    const [it] = items();
    FLOW.limitados = { 'Nano Banana Pro': true };
    planPorItem(() => null);
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 150e3, 'terminado');
    const im = imagenesE();
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · ' + String(run().msg || '').slice(0, 200));
    chequeo(im.length === 2 && im[0].modelo === 'Nano Banana Pro' && im[1].modelo === 'Nano Banana 2.1', 'las imágenes (esperaba Pro con el aviso y después 2.1): ' + im.map((e) => e.modelo).join(' · '));
    const gap = im.length >= 2 && TENV[im[0].g] && TENV[im[1].g] ? TENV[im[1].g] - TENV[im[0].g] : null;
    chequeo(gap !== null && gap < 1500 + 12e3, 'el reenvío con el otro modelo no salió enseguida: ' + (gap === null ? '(no salió)' : (gap / 1000).toFixed(1) + ' s'));
    const ml = ((store.cuentas || {})[CU[0]] || {}).modelos_limitados || {};
    chequeo(Number.isFinite(ml['Nano Banana Pro']) && ml['Nano Banana Pro'] > Date.now(), 'Pro no quedó limitado en leannnroldan: ' + JSON.stringify(ml));
    chequeo(!ml['Nano Banana 2.1'], '2.1 quedó limitado sin aviso: ' + JSON.stringify(ml));
    chequeo(!(run().ventana || []).some((x) => x.rechazo), 'contó un RECHAZO (3 de 5): ' + JSON.stringify(run().ventana));
    chequeo(!((store.prog || {})[it.id] || {}).reintentos_limite, 'sumó al tope por ítem (reintentos_limite): ' + JSON.stringify((store.prog || {})[it.id]));
    chequeo(logTiene(/^🍌 Nano Banana Pro llegó a su límite diario en leannnroldan: sigo con Nano Banana 2\.1$/), 'sin «🍌 Nano Banana Pro llegó a su límite diario en leannnroldan: sigo con Nano Banana 2.1»: ' + ultimas(12));
    chequeo(logTiene(new RegExp('^🍌 ' + it.id + ': sale con Nano Banana 2\\.1 \\(Nano Banana Pro con su límite diario en leannnroldan\\)$')), 'sin «🍌 ' + it.id + ': sale con Nano Banana 2.1 (…)»: ' + ultimas(12));
    chequeo(!logTiene(/^⏳ Flow dice|^⚠ Flow avisa|SONDA/), 'lo trató como un bloqueo (límite general): ' + LOG().filter((l) => /^⏳|^⚠|SONDA/.test(l)).join(' | ').slice(0, 500));
    chequeo(!AVISOS.some((x) => /bloqueo|limite|modelos/.test(x.id || '')), 'notificó (un modelo con su límite «no es problema»): ' + AVISOS.map((x) => x.id).join(','));
    chequeo(navsCuenta().length === 0, 'cambió de cuenta: ' + JSON.stringify(navsCuenta().map((n) => n.url)));
    chequeo(videosE().length === 1, 'videos ' + videosE().length + ' (esperaba 1)');
    sinFreno('N1');
    archivosOk();
    return im.map((e) => e.modelo.replace(/^Nano Banana /, '')).join(' → ') + ' · reenvío a ' + (gap === null ? '?' : (gap / 1000).toFixed(1)) + ' s';
  },
  // (revisión T4 #6) una cuenta cuyo menú de imagen NO tiene Nano Banana Pro (la gratis del 03-11 tampoco tenía todo): 2.1 da el
  //     aviso 5 → el siguiente es Pro → Flow no lo ofrece → queda marcado «no lo ofrece» en ESA cuenta (modelo_no_ofrece_s, horas, no
  //     el día del límite) y el ítem vuelve a la cola SIN error y sin quedar «en curso» → sale con 2 Lite y termina, sin cambiar de
  //     cuenta. Sin el arreglo: «No hay modelo «Nano Banana Pro»» → el ítem a error (y cada imagen de esa cuenta, igual)
  async 'md-no-ofrece'() {
    await montar(perfil({ 0: { img: ['Nano Banana 2.1', 'Nano Banana 2 Lite'] } }));
    await cargar({ broll: 1, aLaVez: 1 });
    const [it] = items();
    FLOW.limitados = { 'Nano Banana 2.1': true };
    planPorItem(() => null);
    const estados = [];
    const iv = setInterval(() => { const e = ((store.prog || {})[it.id] || {}).estado || '-'; if (estados[estados.length - 1] !== e) estados.push(e); }, 50);
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 150e3, 'terminado');
    clearInterval(iv);
    const im = imagenesE();
    const p = (store.prog || {})[it.id] || {};
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · ' + String(run().msg || '').slice(0, 200));
    chequeo(!estados.includes('error') && !logTiene(/^✗ /), 'el ítem pasó por ERROR: ' + estados.join(' → ') + ' · ' + LOG().filter((l) => /^✗ /.test(l)).join(' | ').slice(0, 300));
    chequeo(im.length === 2 && im[0].modelo === 'Nano Banana 2.1' && im[1].modelo === 'Nano Banana 2 Lite', 'las imágenes (esperaba 2.1 con el aviso y después 2 Lite): ' + im.map((e) => e.modelo).join(' · '));
    const c0 = (store.cuentas || {})[CU[0]] || {};
    const ml = c0.modelos_limitados || {};
    chequeo(Number.isFinite(ml['Nano Banana Pro']) && ml['Nano Banana Pro'] - Date.now() > 3600e3, 'Pro no quedó salteado (unas horas) en leannnroldan: ' + JSON.stringify(ml));
    chequeo(Number.isFinite(ml['Nano Banana 2.1']) && ml['Nano Banana 2.1'] > Date.now(), '2.1 no quedó limitado: ' + JSON.stringify(ml));
    chequeo(/no lo ofrece/.test(String((c0.modelos_nota || {})['Nano Banana Pro'] || '')), 'sin la nota «no lo ofrece» de Pro: ' + JSON.stringify(c0.modelos_nota || null));
    chequeo(logTiene(/^🍌 Nano Banana Pro: Flow no lo ofrece en leannnroldan \(ofrece: [^)]*\): lo salteo acá unas \d+ h y sigo con Nano Banana 2 Lite$/), 'sin «🍌 Nano Banana Pro: Flow no lo ofrece en leannnroldan (…): lo salteo acá … y sigo con Nano Banana 2 Lite»: ' + ultimas(12));
    chequeo(logTiene(new RegExp('^🍌 ' + it.id + ': sale con Nano Banana 2 Lite \\(Nano Banana 2\\.1 · Nano Banana Pro \\(Flow no lo ofrece\\) con su límite diario en leannnroldan\\)$')), 'sin «🍌 ' + it.id + ': sale con Nano Banana 2 Lite (… Pro (Flow no lo ofrece) …)»: ' + ultimas(12));
    chequeo(!(run().ventana || []).some((x) => x.rechazo), 'contó un RECHAZO (3 de 5): ' + JSON.stringify(run().ventana));
    chequeo(!p.reintentos_limite, 'sumó al tope por ítem (reintentos_limite): ' + JSON.stringify(p));
    chequeo(!logTiene(/^⏳ Flow dice|^⚠ Flow avisa|SONDA/), 'lo trató como un bloqueo: ' + LOG().filter((l) => /^⏳|^⚠|SONDA/.test(l)).join(' | ').slice(0, 500));
    chequeo(navsCuenta().length === 0, 'cambió de cuenta: ' + JSON.stringify(navsCuenta().map((n) => n.url)));
    chequeo(videosE().length === 1, 'videos ' + videosE().length + ' (esperaba 1)');
    sinFreno('#6');
    archivosOk();
    return im.map((e) => e.modelo.replace(/^Nano Banana /, '')).join(' → ') + ' · estados ' + estados.join('→');
  },
  // N2 (pausa). los 3 Nano Banana dan el aviso 5 en leannnroldan (con limite_modelo_todos = "pausa" y OTRA cuenta disponible): sale
  //     con 2.1, Pro y 2 Lite (uno por aviso) y después PAUSA «Los 3 Nano Banana llegaron a su límite diario…», sin cambiar de cuenta.
  //     (revisión T4 #1) el Seguir del PUENTE vuelve a la misma pausa sin mandar nada (no borra la marca de 24 h); el Seguir del PANEL
  //     = «probalos ya»: borra modelos_limitados de esta cuenta, sale una imagen por modelo (Flow sigue: aviso 5 en las 3) y vuelve LA
  //     MISMA pausa, con cartel. Nunca un bucle: sin otro Seguir no sale nada más
  async 'md-todos-pausa'() {
    await montar(perfil({ 1: { saldo: 500, lang: 'es' } }), { cuentas: [CU[0], CU[1]] });
    await cargar({ broll: 1, aLaVez: 1 });
    const [it] = items();
    FLOW.limitados = { 'Nano Banana 2.1': true, 'Nano Banana Pro': true, 'Nano Banana 2 Lite': true };
    planPorItem(() => null);
    await panel('empezar');
    const reP = /^Los 3 Nano Banana llegaron a su límite diario en leannnroldan \(el primero vuelve (mañana )?a las \d\d:\d\d\): no mando imágenes acá\. Mirá Flow y tocá Seguir en el panel para probarlos ya \(o pasá a otra cuenta\)$/;
    await hasta(() => estado() === 'pausa' || estado() === 'terminado', 120e3, 'la pausa de los 3 Nano Banana');
    await esperar(1500);
    const im = imagenesE();
    chequeo(estado() === 'pausa' && reP.test(run().msg || ''), 'la pausa no es la de los 3 Nano Banana: ' + estado() + ' · ' + String(run().msg || '').slice(0, 220));
    chequeo(im.length === 3 && new Set(im.map((e) => e.modelo)).size === 3, 'las imágenes (esperaba 3, una por modelo): ' + im.map((e) => e.modelo).join(' · '));
    chequeo(navsCuenta().length === 0, 'cambió de cuenta con "pausa": ' + JSON.stringify(navsCuenta().map((n) => n.url)));
    const ml = ((store.cuentas || {})[CU[0]] || {}).modelos_limitados || {};
    chequeo(['Nano Banana 2.1', 'Nano Banana Pro', 'Nano Banana 2 Lite'].every((m) => ml[m] > Date.now()), 'no quedaron los 3 limitados: ' + JSON.stringify(ml));
    chequeo(!(run().ventana || []).some((x) => x.rechazo), 'contó un RECHAZO (3 de 5): ' + JSON.stringify(run().ventana));
    chequeo(!((store.prog || {})[it.id] || {}).reintentos_limite, 'sumó al tope por ítem: ' + JSON.stringify((store.prog || {})[it.id]));
    chequeo(logTiene(/^🍌 Nano Banana 2 Lite llegó a su límite diario en leannnroldan: no queda ningún Nano Banana sin límite acá$/) || logTiene(/llegó a su límite diario en leannnroldan: no queda ningún Nano Banana sin límite acá$/), 'sin «… no queda ningún Nano Banana sin límite acá»: ' + ultimas(12));
    const enCurso = (que) => chequeo(((store.prog || {})[it.id] || {}).estado !== 'en curso', '(revisión T4 #8) ' + que + ': en la pausa de los modelos el ítem quedó «en curso» sin envío: ' + JSON.stringify((store.prog || {})[it.id]));
    enCurso('la pausa');
    const n0 = ENVIOS.length;
    const rp = await puente('seguir');   // el Seguir del PUENTE: no borra la marca → la misma pausa, 0 envíos
    chequeo(rp && rp.ok, 'el Seguir del puente: ' + JSON.stringify(rp));
    await esperar(1500);
    await hasta(() => estado() === 'pausa', 20e3, 'otra vez la pausa (puente)');
    await esperar(2000);
    chequeo(estado() === 'pausa' && reP.test(run().msg || ''), 'tras el Seguir del puente no volvió a la pausa de los 3 Nano Banana: ' + estado() + ' · ' + String(run().msg || '').slice(0, 220));
    chequeo(ENVIOS.length === n0, 'tras el Seguir del puente mandó ' + (ENVIOS.length - n0) + ' envío(s) (el puente no borra la marca de 24 h)');
    enCurso('tras el Seguir del puente');
    const ml1 = ((store.cuentas || {})[CU[0]] || {}).modelos_limitados || {};
    chequeo(Object.keys(ml1).length === 3, 'el Seguir del puente borró la marca de los modelos: ' + JSON.stringify(ml1));
    const rs = await panel('seguir');   // el Seguir del PANEL = «probalos ya»
    chequeo(rs && rs.ok, 'el Seguir del panel: ' + JSON.stringify(rs));
    await hasta(() => ENVIOS.length >= n0 + 3 && estado() === 'pausa', 90e3, 'las 3 imágenes de prueba y otra vez la pausa');
    await esperar(3000);
    const im2 = imagenesE().slice(n0);
    chequeo(logTiene(/^· Seguir del panel con los 3 Nano Banana limitados: los vuelvo a probar \(si Flow sigue, vuelve la pausa\)$/), 'sin «· Seguir del panel con los 3 Nano Banana limitados: los vuelvo a probar…»: ' + ultimas(12));
    chequeo(im2.length === 3 && new Set(im2.map((e) => e.modelo)).size === 3 && ENVIOS.length === n0 + 3, 'tras el Seguir del panel (esperaba una imagen por modelo y nada más): ' + ENVIOS.slice(n0).map((e) => (e.video ? 'video' : e.modelo)).join(' · '));
    chequeo(estado() === 'pausa' && reP.test(run().msg || ''), 'tras el Seguir del panel no volvió la pausa de los 3 Nano Banana (con cartel): ' + estado() + ' · ' + String(run().msg || '').slice(0, 220));
    chequeo((run().cartel || {}).clave === 'modelos', 'la pausa sin su cartel: ' + JSON.stringify(run().cartel || null));
    const ml2 = ((store.cuentas || {})[CU[0]] || {}).modelos_limitados || {};
    chequeo(['Nano Banana 2.1', 'Nano Banana Pro', 'Nano Banana 2 Lite'].every((m) => ml2[m] > Date.now()), 'tras probar no quedaron los 3 limitados otra vez: ' + JSON.stringify(ml2));
    chequeo(navsCuenta().length === 0, 'cambió de cuenta con "pausa": ' + JSON.stringify(navsCuenta().map((n) => n.url)));
    sinFreno('N2p');
    return 'puente +0 · panel +' + im2.length + ' (' + im2.map((e) => e.modelo.replace(/^Nano Banana /, '')).join(' · ') + ') · ' + String(run().msg || '').slice(0, 60);
  },
  // (revisión T4 #7) con limite_modelo_todos = "pausa", los 3 Nano Banana con el aviso 5 y un VIDEO que SÍ puede salir acá (un aroll
  //     UGC: su imagen es la subida, no un Nano Banana): primero sale ese video y DESPUÉS la pausa «Los 3 Nano Banana…». Sin el
  //     arreglo la pausa llegaba con el 3.er aviso y el video esperaba al Seguir (frenaba de más)
  async 'md-pausa-video'() {
    await montar(perfil(), { cuentas: [CU[0]] });
    await cargar({ broll: 1, ugc: 1, aLaVez: 1 });
    const br = items().find((i) => i.tipo === 'video_broll');
    const ugc = items().find((i) => i.origen === 'ugc');
    FLOW.limitados = { 'Nano Banana 2.1': true, 'Nano Banana Pro': true, 'Nano Banana 2 Lite': true };
    planPorItem(() => null);
    await panel('empezar');
    const reP = /^Los 3 Nano Banana llegaron a su límite diario en leannnroldan \(el primero vuelve (mañana )?a las \d\d:\d\d\): no mando imágenes acá\./;
    await hasta(() => estado() === 'pausa' || estado() === 'terminado', 150e3, 'la pausa de los 3 Nano Banana');
    await esperar(4000);
    const im = imagenesE(), vi = videosE();
    chequeo(estado() === 'pausa' && reP.test(run().msg || ''), 'la pausa no es la de los 3 Nano Banana: ' + estado() + ' · ' + String(run().msg || '').slice(0, 220));
    chequeo(im.length === 3 && new Set(im.map((e) => e.modelo)).size === 3, 'las imágenes (esperaba 3, una por modelo): ' + im.map((e) => e.modelo).join(' · '));
    chequeo(vi.length === 1 && (deItem(vi[0].prompt) || {}).id === ugc.id, 'el video del UGC no salió antes de la pausa (frena de más): ' + vi.map((e) => (deItem(e.prompt) || {}).id).join(',') + ' · ' + ultimas(10));
    const iPausa = LOG().findIndex((l) => /^⏸|Los 3 Nano Banana llegaron/.test(l));
    const iVideo = LOG().findIndex((l) => l.startsWith('Video enviado · ' + ugc.id));
    chequeo(iVideo >= 0 && (iPausa < 0 || iVideo < iPausa), 'el video del UGC salió DESPUÉS de la pausa (o no salió): video ' + iVideo + ' · pausa ' + iPausa);
    chequeo(((store.prog || {})[br.id] || {}).estado !== 'en curso', '(revisión T4 #8) la imagen quedó «en curso» en la pausa: ' + JSON.stringify((store.prog || {})[br.id]));
    chequeo(navsCuenta().length === 0, 'cambió de cuenta con "pausa": ' + JSON.stringify(navsCuenta().map((n) => n.url)));
    sinFreno('#7');
    return 'imágenes ' + im.map((e) => e.modelo.replace(/^Nano Banana /, '')).join(' · ') + ' · video ' + vi.map((e) => (deItem(e.prompt) || {}).id).join(',') + ' · ' + String(run().msg || '').slice(0, 50);
  },
  // N2 (rotar). lo mismo con limite_modelo_todos = "rotar": leannnroldan queda «en límite» de las imágenes (rotar.motivo = modelos) y
  //     pasa UNA vez a leaaroldan, limpio; allá la imagen sale con 2.1 (allá no hay límite) y el video también. Sin la pausa
  async 'md-todos-rotar'() {
    await montar(perfil({ 1: { saldo: 500, lang: 'es' } }), { cuentas: [CU[0], CU[1]] });
    await cargar({ broll: 1, aLaVez: 1 });
    const [it] = items();
    planPorItem((x, vez, info) => (!info.video && info.cuenta === CU[0] ? { nodos: AVISO5(info.modelo), dura: 1500 } : null));
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 200e3, 'terminado');
    const imA = imagenesE().filter((e) => e.cuenta === CU[0]);
    const imB = imagenesE().filter((e) => e.cuenta === CU[1]);
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · ' + String(run().msg || '').slice(0, 220));
    chequeo(imA.length === 3 && new Set(imA.map((e) => e.modelo)).size === 3, 'las imágenes en leannnroldan (esperaba 3, una por modelo): ' + imA.map((e) => e.modelo).join(' · '));
    chequeo(imB.length === 1 && imB[0].modelo === 'Nano Banana 2.1', 'la imagen en leaaroldan (esperaba 1, con 2.1): ' + imB.map((e) => e.modelo).join(' · '));
    const nc = navsCuenta();
    chequeo(nc.length === 1 && new URL(nc[0].url).pathname === '/u/1/project/' + PROY[1] && nc[0].enVuelo === 0, 'cambios de cuenta (esperaba 1 a /u/1/, limpio): ' + JSON.stringify(nc));
    chequeo(videosE().length === 1 && videosE()[0].cuenta === CU[1], 'el video (esperaba 1, en leaaroldan): ' + videosE().map((e) => e.cuenta).join());
    chequeo(logTiene(/^🍌 leannnroldan tiene los 3 Nano Banana con su límite diario \(el primero vuelve (mañana )?a las \d\d:\d\d\): paso a leaaroldan apenas no quede nada que mandar ni en vuelo acá$/), 'sin «🍌 leannnroldan tiene los 3 Nano Banana … paso a leaaroldan»: ' + ultimas(14));
    chequeo(!logTiene(/^Los 3 Nano Banana llegaron/) && !/Los 3 Nano Banana/.test(String(run().msg || '')), 'pausó con "rotar" y otra cuenta disponible');
    chequeo(!(run().ventana || []).some((x) => x.rechazo), 'contó un RECHAZO (3 de 5): ' + JSON.stringify(run().ventana));
    chequeo(!((store.prog || {})[it.id] || {}).reintentos_limite, 'sumó al tope por ítem: ' + JSON.stringify((store.prog || {})[it.id]));
    sinFreno('N2r');
    archivosOk();
    return 'A0: ' + imA.map((e) => e.modelo.replace(/^Nano Banana /, '')).join(' · ') + ' → A1: ' + imB.map((e) => e.modelo.replace(/^Nano Banana /, '')).join(' · ');
  },
  // N3. el aviso 5 SIN nombre de modelo capturable («You've reached the daily limit. Try using a different model.»): el limitado es
  //     el del envío (g.modelo = Nano Banana 2.1, el de selectores.json) → sale con Pro
  async 'md-sin-nombre'() {
    await montar(perfil());
    await cargar({ broll: 1, aLaVez: 1 });
    const [it] = items();
    FLOW.limitados = { 'Nano Banana 2.1': true };
    FLOW.aviso5 = () => AVISO5_SIN;
    planPorItem(() => null);
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 150e3, 'terminado');
    const im = imagenesE();
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · ' + String(run().msg || '').slice(0, 200));
    chequeo(im.length === 2 && im[0].modelo === 'Nano Banana 2.1' && im[1].modelo === 'Nano Banana Pro', 'las imágenes (esperaba 2.1 con el aviso y después Pro): ' + im.map((e) => e.modelo).join(' · '));
    const ml = ((store.cuentas || {})[CU[0]] || {}).modelos_limitados || {};
    chequeo(ml['Nano Banana 2.1'] > Date.now() && Object.keys(ml).length === 1, 'el limitado no es el del envío (2.1): ' + JSON.stringify(ml));
    chequeo(logTiene(/^🍌 Nano Banana 2\.1 llegó a su límite diario en leannnroldan: sigo con Nano Banana Pro$/), 'sin «🍌 Nano Banana 2.1 llegó a su límite diario en leannnroldan: sigo con Nano Banana Pro»: ' + ultimas(12));
    chequeo(!logTiene(/^⏳ Flow dice|SONDA/), 'lo trató como un límite general: ' + LOG().filter((l) => /^⏳|SONDA/.test(l)).join(' | ').slice(0, 500));
    chequeo(!((store.prog || {})[it.id] || {}).reintentos_limite, 'sumó al tope por ítem: ' + JSON.stringify((store.prog || {})[it.id]));
    sinFreno('N3');
    archivosOk();
    return im.map((e) => e.modelo.replace(/^Nano Banana /, '')).join(' → ');
  },
  // N4 (Leandro #5). un VIDEO con el aviso 5 («daily limit for Veo 3.1 - Fast generations»): sigue siendo LÍMITE GENERAL (bloqueo
  //     límite de videos en leannnroldan, la sonda con el MISMO modelo), nunca un cambio de modelo ni un modelo limitado
  async 'md-video-general'() {
    await montar(perfil());
    await cargar({ broll: 1, aLaVez: 1 });
    const [it] = items();
    const enVid = [];
    planPorItem((x, vez, info) => {
      if (!info.video) return null;
      enVid.push({ modelo: info.modelo, bloqueo: run().bloqueo ? { ...run().bloqueo } : null });
      return vez === 1 ? { nodos: AVISO5(info.modelo), dura: 1500 } : null;
    });
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 150e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · ' + String(run().msg || '').slice(0, 200));
    chequeo(enVid.length === 2 && enVid[1].modelo === enVid[0].modelo, 'los videos (esperaba 2 con el MISMO modelo): ' + enVid.map((v) => v.modelo).join(' · '));
    const b = (enVid[1] && enVid[1].bloqueo) || {};
    chequeo(b.clase === 'limite' && b.tipo === 'video' && b.cuenta === CU[0], 'el 2.º video no es la sonda del límite de videos en leannnroldan: ' + JSON.stringify(enVid[1] || null));
    const ml = ((store.cuentas || {})[CU[0]] || {}).modelos_limitados || {};
    chequeo(!Object.keys(ml).length, 'un video limitó un modelo: ' + JSON.stringify(ml));
    chequeo(!logTiene(/🍌/), 'un video pasó por el límite de un modelo: ' + LOG().filter((l) => /🍌/.test(l)).join(' | ').slice(0, 400));
    chequeo(logTiene(/^✓ se destrabó el límite de .+ en leannnroldan/), 'sin «✓ se destrabó el límite de … en leannnroldan»: ' + ultimas(12));
    sinFreno('N4');
    archivosOk();
    return 'videos ' + enVid.map((v) => v.modelo).join(' · ') + ' · la 2.ª con ' + JSON.stringify({ clase: b.clase, tipo: b.tipo, fase: b.fase });
  },
  // (revisión T4 #2, MEDIA) ACTIVIDAD INUSUAL + el aviso 5 en la SONDA: 2.1 y Pro ya con su límite en Flow (no en la cola), la 1.ª
  //     imagen vuelve con la tarjeta de actividad inusual → bloqueo inusual@leannnroldan; cada sonda que sigue vuelve con el aviso 5
  //     de SU modelo. El aviso 5 dice que Flow tomó el envío para ESE modelo, no que se fue el inusual: suelta la sonda (la próxima es
  //     otra sonda) pero NO lo destraba. Con los 3 limitados y "rotar" (leaaroldan con saldo): con inusual NO se rota → el bloqueo
  //     avanza hasta su pausa final (sólo panel). Antes: «✓ se destrabó la actividad inusual» y navegaba a leaaroldan
  async 'md-inusual-modelo'() {
    await montar(perfil({ 1: { saldo: 500, lang: 'es' } }), { cuentas: [CU[0], CU[1]] });
    await cargar({ broll: 1, aLaVez: 1 });
    const [it] = items();
    FLOW.limitados = { 'Nano Banana 2.1': true, 'Nano Banana Pro': true };
    planPorItem((x, vez, info) => {
      if (info.video) return null;
      if (vez === 1) { FLOW.limitados['Nano Banana 2 Lite'] = true; return { nodos: ['Failed', INUS_TX], dura: 1500 }; }
      return { nodos: AVISO5(info.modelo), dura: 1500 };
    });
    await panel('empezar');
    await hasta(() => (estado() === 'pausa' && run().soloPanel) || estado() === 'terminado' || navsCuenta().length > 0 || imagenesE().length > 8, 150e3, 'la pausa final del bloqueo (o la rotación)');
    await esperar(2000);
    const im = imagenesE();
    chequeo(logTiene(/^⚠ Flow avisa actividad inusual en leannnroldan: /), 'la tarjeta de actividad inusual no golpeó (la prueba no prueba nada): ' + ultimas(12));
    chequeo(navsCuenta().length === 0, 'ROTÓ con actividad inusual: ' + JSON.stringify(navsCuenta().map((n) => n.url)));
    chequeo(!logTiene(/^✓ se destrabó la actividad inusual/), 'el aviso 5 de la sonda destrabó la actividad inusual: ' + LOG().filter((l) => /^✓ se destrabó/.test(l)).join(' | ').slice(0, 400));
    chequeo(estado() === 'pausa' && run().soloPanel && /^Flow sigue con «.+» en leannnroldan tras 3 reintentos y 3 enfriadas/.test(run().msg || ''), 'no terminó en la pausa final del bloqueo (sólo panel): ' + estado() + ' · ' + String(run().msg || '').slice(0, 200));
    chequeo(im.length === 4 && im.slice(1).map((e) => e.modelo).join(' · ') === 'Nano Banana 2.1 · Nano Banana Pro · Nano Banana 2 Lite', 'las imágenes (esperaba la del inusual y una sonda por modelo): ' + im.map((e) => e.modelo).join(' · '));
    chequeo(im.every((e) => e.cuenta === CU[0]), 'una imagen salió en otra cuenta: ' + im.map((e) => e.cuenta).join(' · '));
    const ml = ((store.cuentas || {})[CU[0]] || {}).modelos_limitados || {};
    chequeo(['Nano Banana 2.1', 'Nano Banana Pro', 'Nano Banana 2 Lite'].every((m) => ml[m] > Date.now()), 'no quedaron los 3 limitados: ' + JSON.stringify(ml));
    const sondas = LOG().filter((l) => /: SONDA de la actividad inusual/.test(l)).length;
    chequeo(sondas === 3, 'sondas del inusual ' + sondas + ' (esperaba 3: una por modelo, el aviso 5 la suelta)');
    sinFreno('T4#2');
    return 'navs ' + navsCuenta().length + ' · ' + im.map((e) => e.modelo.replace(/^Nano Banana /, '')).join(' · ') + ' · sondas ' + sondas + ' · ' + String(run().msg || '').slice(0, 80);
  },
  // (revisión T4 #3) el aviso 5 como TOAST (sin tarjeta) y con OTRA imagen nuestra en curso: «no salió nada» con ese aviso es el
  //     límite de ESE modelo (avisos_flow.limite_modelo), no un límite general → 2.1 queda limitado y el ítem sale enseguida con Pro.
  //     Antes iba a decidirLimite: con la otra imagen en curso aprendía un CUPO falso (tope 1) y reintentaba con el MISMO 2.1
  async 'md-toast-modelo'() {
    await montar(perfil());
    await cargar({ broll: 2, aLaVez: 2 });
    const [i1, i2] = items();
    const t5 = AVISO5('Nano Banana 2.1')[1];
    planPorItem((x, vez, info) => {
      if (info.video) return null;
      if (x.id === i1.id && vez === 1) return { dura: 20000 };   // en curso cuando sale el clic de i2
      if (x.id === i2.id && vez === 1) return { sinNada: true, toast: t5, toastMs: 800, alClic: () => setTimeout(() => TOASTS.splice(0).forEach((t) => t.remove()), 4500) };
      return null;
    });
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 200e3, 'terminado');
    const im2 = enviosDe(i2.id, false);
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · ' + String(run().msg || '').slice(0, 200));
    chequeo(NOTAS.some((x) => /TOAST «You've reached the daily limit/.test(x)), 'el toast del aviso 5 no salió (la prueba no prueba nada)');
    chequeo(logTiene(/^🍌 Nano Banana 2\.1 llegó a su límite diario en leannnroldan: sigo con Nano Banana Pro$/), 'sin «🍌 Nano Banana 2.1 llegó a su límite diario en leannnroldan: sigo con Nano Banana Pro»: ' + ultimas(12));
    chequeo(im2.length === 2 && im2[0].modelo === 'Nano Banana 2.1' && im2[1].modelo === 'Nano Banana Pro', 'las imágenes de ' + i2.id + ' (esperaba 2.1 con el toast y después Pro): ' + im2.map((e) => e.modelo).join(' · '));
    const cup = ((store.cuentas || {})[CU[0]] || {}).cupos || {};
    chequeo(!Object.keys(cup).length && !logTiene(/^▦ cupos/), 'aprendió un CUPO por el límite de un modelo: ' + JSON.stringify(cup) + ' · ' + LOG().filter((l) => /^▦/.test(l)).join(' | '));
    chequeo(!logTiene(/^⏳ Flow dice|SONDA/), 'lo trató como un bloqueo (límite general): ' + LOG().filter((l) => /^⏳|SONDA/.test(l)).join(' | ').slice(0, 400));
    const ml = ((store.cuentas || {})[CU[0]] || {}).modelos_limitados || {};
    chequeo(ml['Nano Banana 2.1'] > Date.now(), '2.1 no quedó limitado: ' + JSON.stringify(ml));
    chequeo(navsCuenta().length === 0, 'cambió de cuenta: ' + JSON.stringify(navsCuenta().map((n) => n.url)));
    chequeo(!((store.prog || {})[i2.id] || {}).reintentos_limite, 'sumó al tope por ítem: ' + JSON.stringify((store.prog || {})[i2.id]));
    sinFreno('T4#3');
    archivosOk();
    return i2.id.slice(0, 5) + ': ' + im2.map((e) => e.modelo.replace(/^Nano Banana /, '')).join(' → ') + ' · cupos ' + JSON.stringify(cup) + ' · navs ' + navsCuenta().length;
  },
  // N1b (anti-cuelgue: el límite de un modelo NO tiene tope de reenvíos). el aviso 5 nombra SIEMPRE Nano Banana Pro, salga con el
  //     modelo que salga (Flow no tomó el modelo elegido, o un texto viejo): 1.º sale con 2.1 → Pro limitado (lo dice el texto); el
  //     2.º sale con 2.1 y vuelve a nombrar Pro (YA limitado) → el limitado es el del envío (2.1); el 3.º con 2 Lite → igual → PAUSA de
  //     los 3. A lo sumo un aviso por modelo: nunca un bucle de reenvíos con el mismo modelo. Con UNA sola cuenta y el default
  //     ("rotar"): sin otra cuenta a la que pasar, la pausa lo dice (CHOQUE T4: pausa en vez de esperar ~24 h a que vuelva uno)
  async 'md-aviso-otro'() {
    await montar(perfil(), { cuentas: [CU[0]] });
    await cargar({ broll: 1, aLaVez: 1 });
    const [it] = items();
    planPorItem((x, vez, info) => (!info.video ? { nodos: AVISO5('Nano Banana Pro'), dura: 1500 } : null));
    await panel('empezar');
    await hasta(() => estado() === 'pausa' || estado() === 'terminado' || imagenesE().length > 6, 90e3, 'la pausa de los 3 Nano Banana (o el bucle)');
    await esperar(1500);
    const im = imagenesE();
    chequeo(im.length <= 3, 'BUCLE: ' + im.length + ' imágenes con el aviso de un modelo ya limitado: ' + im.map((e) => e.modelo).join(' · ').slice(0, 300));
    chequeo(estado() === 'pausa' && /^Los 3 Nano Banana llegaron a su límite diario en leannnroldan \(el primero vuelve (mañana )?a las \d\d:\d\d\) y no hay otra cuenta con saldo y sin ese límite: no mando imágenes acá\. /.test(run().msg || ''), 'no terminó en la pausa de los 3 Nano Banana (sin otra cuenta): ' + estado() + ' · ' + String(run().msg || '').slice(0, 200));
    chequeo(im.map((e) => e.modelo).join(' · ') === 'Nano Banana 2.1 · Nano Banana 2.1 · Nano Banana 2 Lite', 'las imágenes (esperaba 2.1 · 2.1 · 2 Lite): ' + im.map((e) => e.modelo).join(' · '));
    chequeo(logTiene(new RegExp('^⚠ ' + it.id + ': Flow nombra Nano Banana Pro \\(ya con su límite acá\\) y salió con Nano Banana 2\\.1: limito Nano Banana 2\\.1$')), 'sin «⚠ … Flow nombra Nano Banana Pro (ya con su límite acá) y salió con Nano Banana 2.1»: ' + ultimas(12));
    chequeo(!((store.prog || {})[it.id] || {}).reintentos_limite, 'sumó al tope por ítem: ' + JSON.stringify((store.prog || {})[it.id]));
    sinFreno('N1b');
    return im.map((e) => e.modelo.replace(/^Nano Banana /, '')).join(' → ') + ' → pausa';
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
