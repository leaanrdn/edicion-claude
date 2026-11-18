// ---------------- escenarios del grupo «bloqueo» (0.7.2 T3, BRIEF-072 §2.4, §2.7, §12.12 y §5): la máquina BLOQUEO de Flow.
// ACTIVIDAD INUSUAL (tarjeta nuestra o aviso de página nuevo tras el clic) y LÍMITE GENERAL sin nada nuestro en curso: no se manda
// nada nuevo en esa cuenta, se reintenta sola (3 cortos con UNA sonda cada uno → 3 enfriadas → pausa sólo panel); el límite en una
// cuenta que no es Ultra ROTA a otra con saldo y sin límite (la que deja queda «en límite» de ese tipo); el inusual NUNCA rota (ni
// frena: ya no es freno de cuenta) y avisa aunque los avisos estén apagados (Leandro #7); cada estado reemplaza la notificación
// fija colaflow-bloqueo-<usuario>; el Seguir del panel manda ya, el del puente no adelanta nada; recargar no lo olvida (bloqMem).
//   B1 bl-inusual · B2 bl-inusual-ok · B3 bl-toast · B4 bl-limite-rota · B5 bl-limite-todas · B6 bl-ultra · B7 bl-seguir
//   B8 bl-limite-tipo · B9 bl-recarga · R1 bl-imagen-disco · R2 bl-en-limite-guardado · R3 bl-en-limite-espera
//   (revisión T1-T3) RV1 bl-inusual-saldo · RV1b bl-inusual-saldo-vuelo · RV2 bl-pausa-encima · RV3 bl-recarga-pausa · RV4 bl-limite-dos-tipos
// Sobre la Flow MULTICUENTA de arnes_v2c.js (como escenarios_cuentas.js). Calendario de prueba (arnés): cortos [1,1,1], enfriadas
// [2,2,2], «en límite» 60 s; los que lo necesitan lo pisan abajo. Se corren con maqueta_bloqueo.js; prefijo «bl-».
// NADA de Chrome, perfiles ni extensiones de verdad: todo es la página falsa de jsdom (regla 03-11 e).
if (MODO === 'bl-inusual') V2J.bloqueo_enfriar_s = [8, 8, 8];   // B1: la enfriada se distingue del corto (preparar un envío lleva ~5 s)
if (MODO === 'bl-seguir') V2J.bloqueo_cortos_s = [30, 30, 30];   // B7: el Seguir cae en medio de un corto largo
if (MODO === 'bl-recarga') V2J.bloqueo_enfriar_s = [20, 20, 20];   // B9: se recarga en medio de la 1.ª enfriada
if (MODO === 'bl-toast') V2J.limite_nada_s = 4;   // B3: «no salió nada» a los espera_arranque_s (10 s del arnés)
if (MODO === 'bl-limite-tipo') V2J.bloqueo_cortos_s = [12, 12, 12];   // B8: en el corto de las imágenes sale un video entero
if (['bl-limite-rota', 'bl-limite-todas', 'bl-imagen-disco'].includes(MODO)) V2J.limite_cuenta_olvido_s = 300;   // el «en límite» dura toda la prueba

const CU = ['leannnroldan@gmail.com', 'leaaroldan@gmail.com', 'lean.rldn@gmail.com', 'kojicobeauty@gmail.com'];
const PROY = ['25c52755-2314-493b-8349-f910aa55fc9d', '3a1f0c2e-7b4d-4e8a-9c61-0d2e5f7a8b90', '4b2e1d3f-8c5e-4f9b-8d72-1e3f6a8b9c01', '5c3f2e4a-9d6f-4a0c-9e83-2f4a7b9c0d12'];
const LP_ = 'Veo 3.1 - Lite [Lower Priority]';
const PAGA = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', LP_, 'Omni 1.1 Flash'];
const PAGA_SIN_LP = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Omni 1.1 Flash'];
const SOLO_VEO = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Veo 3.1 - Quality'];
// el perfil «leo» de escenarios_cuentas.js (4 cuentas); acá A0 con saldo de sobra (no rota por saldo)
function perfil(cambios = {}) {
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
const U0 = 'leannnroldan';
const NID0 = 'colaflow-bloqueo-' + U0;
const LOG = () => (store.log || []).map((l) => String(l).replace(/^\d\d:\d\d:\d\d /, ''));   // sin la hora del renglón
const logTiene = (re) => LOG().some((l) => re.test(l));
const idxLog = (re) => LOG().findIndex((l) => re.test(l));
const ultimas = (n) => LOG().slice(-(n || 8)).join(' | ').slice(0, 1400);
const videosE = () => ENVIOS.filter((e) => e.video);
const mp4 = () => BAJADO.filter((b) => /\.mp4$/.test(b.final));
const navsCuenta = () => NAVS.filter((n) => /\/u\/\d+\//.test(new URL(n.url).pathname + '/'));
const deItem = (prompt) => items().find((i) => i.prompt_video === prompt || i.prompt_imagen === prompt) || null;
const enviosDe = (id, video) => ENVIOS.filter((e) => (deItem(e.prompt) || {}).id === id && (video === undefined || e.video === video));
const reEsc = (s) => String(s).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const INUS_TX = 'We noticed some unusual activity. Please try again later.';
const INUS = ['Failed', INUS_TX];
const LIMN = ['Failed', 'Alcanzaste el límite de uso. Inténtalo más tarde.'];
const sinFreno = (que) => {   // el inusual / el límite NUNCA son freno de cuenta
  chequeo(!store.frenoCuenta, que + ': quedó un FRENO DE CUENTA: ' + JSON.stringify(store.frenoCuenta || null));
  chequeo(!AVISOS.some((a) => a.id === 'colaflow-cuenta'), que + ': salió el aviso de FRENO DE CUENTA');
  chequeo(!logTiene(/^⛔ FRENO DE CUENTA/), que + ': el registro dice FRENO DE CUENTA');
};
// cada archivo bajado es de SU ítem (acá el reintento repite el prompt a propósito: sin el «cada prompt UNA vez»)
function archivosOk() {
  const porV = new Map(items().map((i) => [i.prompt_video, i.id]));
  const porI = new Map(items().map((i) => [i.prompt_imagen, i.id]));
  for (const b of BAJADO) {
    if (/\/_entre-cuentas\//.test(b.final)) continue;   // la imagen que pasa de cuenta (no es un archivo del ítem)
    const id = (/([^/]+?)__v\d+\.\w+$/.exec(b.final) || [0, '?'])[1];
    const de = b.verdad && (b.verdad.video ? porV.get(b.verdad.prompt) : porI.get(b.verdad.prompt));
    chequeo(de === id, `ARCHIVO EQUIVOCADO ${b.final} es de ${de}`);
  }
}
// el plan por envío: fn(item, vez, info) → plan de la Flow falsa (vez = 1.ª, 2.ª… vez que sale ESE ítem con ESE tipo)
const TENV = {};   // g → Date.now() del clic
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
// cada 50 ms: cuándo terminó cada envío (G.listo), cuándo llegó cada notificación, cada cambio de run.bloqueo, el toast y la pausa
function vigia() {
  const o = { listo: {}, avisos: [], fases: [], toast: null, pausa: null };
  let nA = 0;
  const iv = setInterval(() => {
    for (const [g, G] of GENS) if (G.listo && !o.listo[g]) o.listo[g] = Date.now();
    while (nA < AVISOS.length) o.avisos.push({ ...AVISOS[nA++], ms: Date.now() });
    const b = run().bloqueo || null;
    const k = b ? [b.clase, b.fase, b.k, b.item, b.cuenta].join('|') : '-';
    if (!o.fases.length || o.fases[o.fases.length - 1].k !== k) o.fases.push({ k, ms: Date.now(), b: b ? { ...b } : null });
    if (!o.toast && d.querySelector('.toast')) o.toast = Date.now();
    if (!o.pausa && estado() === 'pausa') o.pausa = Date.now();
  }, 50);
  o.parar = () => clearInterval(iv);
  o.bloq = (u) => o.avisos.filter((a) => a.id === 'colaflow-bloqueo-' + (u || U0));
  return o;
}
// el hueco entre la falla de un envío (la Flow falsa lo terminó) y el clic del siguiente (ms)
const huecos = (v, gs) => gs.slice(1).map((g, i) => (TENV[g] && v.listo[gs[i]] ? TENV[g] - v.listo[gs[i]] : null));
const finalOk = (que) => chequeo(/^Flow sigue con «.+» en .+ tras 3 reintentos y 3 enfriadas \(~\d+ s\)\. Mirá Flow y tocá Seguir$/.test(run().msg || '') && !!run().soloPanel,
  que + ': la pausa final no es la del bloqueo (sólo panel): ' + estado() + ' · ' + run().msg + ' · soloPanel ' + run().soloPanel);

// (revisión T1-T3 #2) la imagen hecha en otra cuenta: el «puente» da el archivo (/api/archivo) y la Flow falsa recibe el drop
//     (copia de escenarios_cuentas.js, con otros nombres: este archivo se une sólo con el arnés)
const PNG_BL = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==';
const ARCH_BL = [];
const DROPS_BL = [];
function puenteArchivoBl() {
  FLOW.alFetch = (url, body) => {
    if (url !== '/api/archivo') return null;
    ARCH_BL.push(body && body.ruta);
    return respuesta(200, { nombre: String((body && body.ruta) || 'x.png').split(/[\\/]/).pop(), mime: 'image/png', b64: PNG_BL, bytes: 68 });
  };
}
function prepararDropBl() {
  d.addEventListener('drop', (e) => {
    const f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
    const n = DROPS_BL.length + 1;
    DROPS_BL.push({ t: seg(), nombre: f && f.name, envios: ENVIOS.length, proyecto: MULTI.proyecto, cuenta: MULTI.actual && MULTI.actual.email });
    NOTAS.push(seg() + ' DROP ' + (f && f.name));
    setTimeout(() => {
      const t = d.createElement('div');
      t.className = 'tile';
      t.innerHTML = `<img data-media-id="up${n}" src="https://flow.google.com/asb/up${n}=s512" alt="${String(f && f.name).replace(/\.[^.]+$/, '')}"><button aria-label="${L.favNo}">favorite_border</button><button aria-label="Más opciones">more</button>`;
      $('#grilla').prepend(t);
    }, 900);
  });
}

// (revisión T1-T3 #1) el inusual con la cuenta sin saldo para lo que sigue: nada rota, nada sale en A1, el bloqueo terminó en su pausa final
function inusualSinRotar(que, n0, v0) {
  chequeo(navsCuenta().length === 0 && ENVIOS.every((e) => e.cuenta === CU[0]), que + ': cambió de cuenta con actividad inusual: ' + JSON.stringify(navsCuenta().map((n) => n.url)) + ' · ' + ENVIOS.map((e) => e.cuenta).join());
  chequeo(videosE().length === 1, que + ': videos ' + videosE().length + ' (esperaba 1: el que volvió con la actividad inusual; lo que sigue no se paga en A0)');
  chequeo(ENVIOS.length === n0 && NAVS.length === v0, que + ': después de la pausa final: envíos ' + n0 + '→' + ENVIOS.length + ' · navs ' + v0 + '→' + NAVS.length);
  chequeo(logTiene(/^💳 leannnroldan: \d+ \S+( \(estimado\))? y .+ cuesta (al menos )?\d+( \(lo más barato que medí en esta cuenta\))?: /), que + ': el saldo nunca pidió rotar (la prueba no prueba nada): ' + ultimas());
  chequeo(logTiene(/\(no hay saldo para la sonda y con actividad inusual no cambio de cuenta\)/), que + ': sin «(no hay saldo para la sonda y con actividad inusual no cambio de cuenta)»: ' + ultimas());
  const b = run().bloqueo || {};
  chequeo(b.clase === 'inusual' && b.fase === 'pausa' && b.cuenta === CU[0], que + ': run.bloqueo: ' + JSON.stringify(b));
  finalOk(que);
  sinFreno(que);
  return 'videos ' + videosE().length + ' · navs ' + navsCuenta().length + ' · ' + String(run().msg).slice(0, 100);
}

const E = {
  // B1. ACTIVIDAD INUSUAL en la tarjeta de un envío nuestro, siempre: 3 cortos + 3 enfriadas con UNA sonda cada uno (sólo el
  //     ítem rechazado; el otro NO sale), nunca cambia de cuenta, nunca es freno de cuenta, avisa al toque aunque los avisos estén
  //     apagados (#7) con el id fijo, y termina en la pausa SÓLO PANEL (el Seguir del puente se rechaza); en la ventana no suma
  async 'bl-inusual'() {
    await montar(perfil(), { avisos: false });
    await cargar({ ugc: 2, aLaVez: 1 });
    const [i1, i2] = items();
    planPorItem((it) => (it.id === i1.id ? { nodos: INUS, dura: 1500 } : null));
    const v = vigia();
    await panel('empezar');
    if (!(await hasta(() => estado() === 'pausa' && run().soloPanel, 200e3, 'la pausa final del bloqueo (sólo panel)'))) { v.parar(); return ultimas(); }
    const r = await puente('seguir');
    const n0 = ENVIOS.length;
    await esperar(4000);
    v.parar();
    const e1 = enviosDe(i1.id);
    chequeo(e1.length === 7 && enviosDe(i2.id).length === 0, 'envíos: ' + i1.id + ' ' + e1.length + ' (esperaba 7: 1 + 3 cortos + 3 enfriadas) · ' + i2.id + ' ' + enviosDe(i2.id).length + ' (esperaba 0)');
    chequeo(ENVIOS.every((e) => e.cuenta === CU[0]) && navsCuenta().length === 0, 'cambió de cuenta con actividad inusual: ' + JSON.stringify(navsCuenta().map((n) => n.url)) + ' · ' + ENVIOS.map((e) => e.cuenta).join());
    chequeo(ENVIOS.length === n0, 'mandó ' + (ENVIOS.length - n0) + ' envío(s) DESPUÉS de la pausa final');
    const av = v.bloq();
    const g1 = (e1[0] || {}).g;
    chequeo(av.length && v.listo[g1] && av[0].ms - v.listo[g1] <= 3000, 'el aviso del bloqueo no salió al toque (avisos apagados, #7): ' + (av[0] && v.listo[g1] ? (av[0].ms - v.listo[g1]) + ' ms' : 'no salió') + ' · ' + JSON.stringify(v.avisos.map((a) => a.id)));
    chequeo(av.length && av[0].title === 'Cola Flow: Flow avisa actividad inusual' && /^En leannnroldan\. No cambio de cuenta\. Reintento a las \d\d:\d\d \(1 de 3\)\.$/.test(av[0].message), 'el 1.er aviso: ' + JSON.stringify(av[0] || null));
    chequeo(av.length >= 2 && av[av.length - 1].title === 'Cola Flow se pausó (seguís vos)', 'el último aviso con el id fijo no es la pausa: ' + JSON.stringify(av.map((a) => a.title)));
    chequeo(!v.avisos.some((a) => a.id !== NID0), 'otros avisos (con los avisos apagados sólo el del bloqueo): ' + JSON.stringify(v.avisos.map((a) => a.id)));
    const hs = huecos(v, e1.map((e) => e.g));
    chequeo(hs.length === 6 && hs.slice(0, 3).every((h) => h >= 1000) && hs.slice(3).every((h) => h >= 8000), 'esperas entre la falla y la sonda (ms; cortos ≥ 1000, enfriadas ≥ 8000): ' + hs.join(', '));
    chequeo(LOG().filter((l) => /^· .+: SONDA de la actividad inusual \((reintento|enfriada) \d de 3\) en leannnroldan: no mando nada más ahí hasta ver cómo sale$/.test(l)).length === 6, 'sondas (esperaba 6): ' + LOG().filter((l) => /SONDA/.test(l)).join(' | '));
    chequeo(logTiene(/^⚠ Flow avisa actividad inusual en leannnroldan: «.*We noticed some unusual activity.*»\. No mando nada más ahí; reintento 1 de 3 a las \d\d:\d\d \(con /), 'sin el renglón del golpe: ' + ultimas());
    chequeo(logTiene(/enfriada 1 de 3 a las \d\d:\d\d \(la sonda volvió a fallar\) — con actividad inusual no cambio de cuenta$/), 'sin «… — con actividad inusual no cambio de cuenta»: ' + ultimas());
    finalOk('B1');
    chequeo(r && r.ok === false, 'el Seguir del PUENTE en la pausa final no se rechazó: ' + JSON.stringify(r));
    sinFreno('B1');
    chequeo(!(run().ventana || []).some((x) => x.rechazo), 'la actividad inusual sumó en «3 de 5»: ' + JSON.stringify(run().ventana));
    chequeo(prog(i1.id).estado === 'pendiente' && !(prog(i1.id).reintentos_limite > 0), i1.id + ' no volvió a la cola limpio: ' + JSON.stringify(prog(i1.id)).slice(0, 300));
    chequeo(!REHACER.some((x) => !x.maq), 'tocó el ↻ de una tarjeta: ' + JSON.stringify(REHACER));
    return 'envíos ' + e1.length + ' · huecos ' + hs.map((h) => (h / 1000).toFixed(1)).join('/') + ' s · 1.er aviso a ' + (av[0] && v.listo[g1] ? av[0].ms - v.listo[g1] : '?') + ' ms · avisos ' + av.length;
  },
  // B2. la sonda SALE BIEN (una tarjeta termina) → LIBRE: «✓ se destrabó …» y la notificación fija pasa a «se destrabó» (suave);
  //     un inusual NUEVO después arranca de cero (reintento 1 de 3, no el k que había)
  async 'bl-inusual-ok'() {
    await montar(perfil());
    await cargar({ ugc: 3, aLaVez: 1 });
    const [i1, i2, i3] = items();
    planPorItem((it, vez) => ((it.id === i1.id && vez <= 2) || (it.id === i3.id && vez === 1) ? { nodos: INUS, dura: 1500 } : null));
    const v = vigia();
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    await esperar(300);
    v.parar();
    const ok = LOG().filter((l) => /^✓ se destrabó la actividad inusual en leannnroldan a las \d\d:\d\d: /.test(l));
    chequeo(ok.length === 2 && new RegExp(': ' + reEsc(i1.id) + ' terminó una tarjeta \\(reintento 2 de 3, duró \\d+ s\\): sigo$').test(ok[0] || ''), 'el 1.er «✓ se destrabó» (esperaba ' + i1.id + ', reintento 2 de 3): ' + JSON.stringify(ok));
    chequeo(new RegExp(': ' + reEsc(i3.id) + ' terminó una tarjeta \\(reintento 1 de 3, duró \\d+ s\\): sigo$').test(ok[1] || ''), 'el 2.º «✓ se destrabó» (esperaba ' + i3.id + ', reintento 1 de 3: el k arranca de cero): ' + JSON.stringify(ok));
    const golpes = LOG().filter((l) => /^⚠ Flow avisa actividad inusual en leannnroldan: «/.test(l));
    chequeo(golpes.length === 2 && new RegExp('reintento 1 de 3 a las \\d\\d:\\d\\d \\(con ' + reEsc(i3.id) + '\\)$').test(golpes[1] || ''), 'los golpes: ' + JSON.stringify(golpes));
    const f3 = v.fases.find((f) => f.b && f.b.item === i3.id);
    chequeo(f3 && f3.b.fase === 'corto' && f3.b.k === 1 && f3.b.n === 3, 'run.bloqueo del 2.º golpe (esperaba corto 1 de 3): ' + JSON.stringify(f3 && f3.b));
    const av = v.bloq().map((a) => a.title + (a.requireInteraction ? '' : ' (suave)'));
    const INU = 'Cola Flow: Flow avisa actividad inusual', OK = 'Cola Flow: se destrabó (suave)';
    chequeo(JSON.stringify(av) === JSON.stringify([INU, INU, OK, INU, OK]), 'la notificación fija (esperaba inusual, inusual, se destrabó, inusual, se destrabó): ' + JSON.stringify(av));
    const okAv = v.bloq().find((a) => a.title === 'Cola Flow: se destrabó');
    chequeo(okAv && /^En leannnroldan se destrabó la actividad inusual a las \d\d:\d\d\. Sigo con la cola\.$/.test(okAv.message), 'el texto de «se destrabó»: ' + JSON.stringify(okAv || null));
    chequeo(enviosDe(i1.id).length === 3 && enviosDe(i2.id).length === 1 && enviosDe(i3.id).length === 2, 'envíos ' + [i1, i2, i3].map((i) => i.id + ' ' + enviosDe(i.id).length).join(' · ') + ' (esperaba 3 · 1 · 2)');
    chequeo(mp4().length === 3 && navsCuenta().length === 0 && !run().bloqueo, 'mp4 ' + mp4().length + ' · cambios de cuenta ' + navsCuenta().length + ' · run.bloqueo ' + JSON.stringify(run().bloqueo || null));
    sinFreno('B2');
    archivosOk();
    return ok.map((l) => l.replace(/^✓ se destrabó la actividad inusual en leannnroldan a las \d\d:\d\d: /, '')).join(' | ');
  },
  // B3. el inusual llega como un AVISO DE PÁGINA (un toast sin role tras el clic) y no aparece ninguna tarjeta: golpe al ver el toast
  //     (no a los 10 s), «👁 no salió nada» lo devuelve a la cola sin contar dos veces, la sonda sale bien → LIBRE. Nunca freno de cuenta
  async 'bl-toast'() {
    await montar(perfil());
    await cargar({ ugc: 1, aLaVez: 1 });
    const [i1] = items();
    planPorItem((it, vez) => (vez === 1 ? { sinNada: true, toast: INUS_TX, toastMs: 800, alClic: () => setTimeout(() => TOASTS.splice(0).forEach((t) => t.remove()), 4500) } : null));
    const v = vigia();
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    v.parar();
    const golpes = LOG().filter((l) => /^⚠ Flow avisa actividad inusual en leannnroldan: «/.test(l));
    chequeo(golpes.length === 1 && new RegExp('«We noticed some unusual activity\\. Please try again later\\.»\\. No mando nada más ahí; reintento 1 de 3 a las \\d\\d:\\d\\d \\(con ' + reEsc(i1.id) + '\\)$').test(golpes[0]), 'el golpe del toast (esperaba UNO, con ' + i1.id + '): ' + JSON.stringify(golpes));
    const av = v.bloq();
    chequeo(v.toast && av.length && av[0].ms - v.toast <= 3000, 'el aviso del bloqueo no salió al ver el toast: ' + (v.toast && av[0] ? (av[0].ms - v.toast) + ' ms' : 'toast ' + v.toast + ' · avisos ' + JSON.stringify(v.avisos.map((a) => a.id))));
    chequeo(logTiene(new RegExp('^👁 ' + reEsc(i1.id) + ': no salió nada')), 'sin «👁 ' + i1.id + ': no salió nada»: ' + ultimas());
    chequeo(logTiene(new RegExp('^↻ ' + reEsc(i1.id) + ': Flow avisó «.+» y no salió nada → vuelve a la cola · ⏳ actividad inusual: lo reintento a las \\d\\d:\\d\\d \\(reintento 1 de 3\\)$')), 'sin «↻ … vuelve a la cola · ⏳ actividad inusual …»: ' + ultimas());
    chequeo(logTiene(new RegExp('^· ' + reEsc(i1.id) + ': SONDA de la actividad inusual \\(reintento 1 de 3\\)')), 'sin la SONDA: ' + ultimas());
    chequeo(logTiene(new RegExp('^✓ se destrabó la actividad inusual en leannnroldan a las \\d\\d:\\d\\d: ' + reEsc(i1.id) + ' terminó una tarjeta \\(reintento 1 de 3')), 'sin «✓ se destrabó»: ' + ultimas());
    chequeo(enviosDe(i1.id).length === 2 && mp4().length === 1, 'envíos ' + enviosDe(i1.id).length + ' (esperaba 2) · mp4 ' + mp4().length);
    sinFreno('B3');
    return 'aviso a ' + (v.toast && av[0] ? av[0].ms - v.toast : '?') + ' ms del toast · ' + (LOG().find((l) => /^👁/.test(l)) || '').slice(0, 90);
  },
  // B4. LÍMITE GENERAL sin nada nuestro en curso, en una cuenta que no es Ultra, con otra con saldo: 3 cortos y ROTA (sin enfriar);
  //     leannnroldan queda «en límite» de videos (storage + /estado), un solo cambio de cuenta en un punto limpio, y allá sale todo
  async 'bl-limite-rota'() {
    await montar(perfil());
    await cargar({ ugc: 2, aLaVez: 1 });
    const [i1, i2] = items();
    planPorItem((it, vez, info) => (it.id === i1.id && info.cuenta === CU[0] ? { nodos: LIMN, dura: 1500 } : null));
    const v = vigia();
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    v.parar();
    const a0 = videosE().filter((e) => e.cuenta === CU[0]);
    chequeo(a0.length === 4 && a0.every((e) => (deItem(e.prompt) || {}).id === i1.id), 'en leannnroldan (esperaba 4 de ' + i1.id + ': 1 + 3 sondas): ' + a0.map((e) => (deItem(e.prompt) || {}).id).join());
    const nc = navsCuenta();
    chequeo(nc.length === 1 && new URL(nc[0].url).pathname === '/u/1/project/' + PROY[1] && nc[0].enVuelo === 0 && nc[0].bajando === 0, 'cambios de cuenta (esperaba 1 a /u/1/, limpio): ' + JSON.stringify(nc));
    const lg = ((store.cuentas || {})[CU[0]] || {}).limite_general || {};
    chequeo(lg.video && lg.video.hasta > Date.now() + 200e3 && !lg.imagen, 'leannnroldan no quedó «en límite» de videos: ' + JSON.stringify(lg));
    const f = await SW.actual.ctx.foto();
    const c0 = (f.cuentas || []).find((c) => c.usuario === U0) || {};
    chequeo(c0.en_limite && /^\d{4}-\d\d-\d\d \d\d:\d\d:\d\d$/.test(c0.en_limite.video || '') && !c0.en_limite.imagen, '/estado no dice «en límite»: ' + JSON.stringify(c0));
    chequeo(logTiene(/^⏳ Flow dice «.+» en leannnroldan \(los videos\) y no hay nada nuestro en curso: no mando los videos ahí; reintento 1 de 3 a las \d\d:\d\d \(con /), 'sin el golpe del límite: ' + ultimas());
    chequeo(logTiene(/^⏳ Flow sigue con «.+» en leannnroldan \(los videos\) tras 3 reintentos: queda «en límite» hasta (mañana a )?las \d\d:\d\d y paso a leaaroldan apenas no quede nada que mandar ni en vuelo acá$/), 'sin el renglón de la rotación: ' + ultimas());
    chequeo(v.bloq().some((a) => /^En leannnroldan \(los videos\), sin nada nuestro en curso\. Reintento a las \d\d:\d\d \(1 de 3\)\. Si sigue, paso a leaaroldan\.$/.test(a.message)), 'el 1.er aviso no dice «Si sigue, paso a leaaroldan»: ' + JSON.stringify(v.bloq().map((a) => a.message)));
    chequeo(v.bloq().some((a) => /Paso a leaaroldan\.$/.test(a.message)), 'sin el aviso «Paso a leaaroldan»: ' + JSON.stringify(v.bloq().map((a) => a.message)));
    chequeo(!logTiene(/enfriada|Enfrío/), 'enfrió en vez de rotar: ' + ultimas());
    const a1 = videosE().filter((e) => e.cuenta === CU[1]);
    chequeo(a1.length === 2 && mp4().length === 2 && !run().bloqueo, 'en leaaroldan ' + a1.length + ' (esperaba 2) · mp4 ' + mp4().length + ' · run.bloqueo ' + JSON.stringify(run().bloqueo || null));
    sinFreno('B4');
    archivosOk();
    return 'A0 ' + a0.length + ' · A1 ' + a1.length + ' · ' + nc.map((n) => new URL(n.url).pathname).join() + ' · en límite hasta ' + c0.en_limite.video;
  },
  // B5. TODAS en límite: rota a la otra (4 en A0) y ahí, sin otra cuenta con saldo y sin límite, 3 cortos + 3 enfriadas → pausa
  //     sólo panel (7 en A1); nunca vuelve a la que quedó «en límite» (rotar en círculo). El tope por ítem (10) no la corta (CHOQUE)
  async 'bl-limite-todas'() {
    // (0.7.2 T8) Lea SIN el LP: con el LP a 0 la T8 la marca Ultra en su 1.er video y una Ultra no rota (eso es B6)
    await montar(perfil({ 1: { saldo: 500, vid: PAGA_SIN_LP } }), { cuentas: [CU[0], CU[1]] });
    await cargar({ ugc: 1, aLaVez: 1 });
    const [i1] = items();
    planPorItem(() => ({ nodos: LIMN, dura: 1500 }));
    const v = vigia();
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && run().soloPanel, 300e3, 'la pausa final del bloqueo (sólo panel)');
    await esperar(1500);
    v.parar();
    const a0 = videosE().filter((e) => e.cuenta === CU[0]).length;
    const a1 = videosE().filter((e) => e.cuenta === CU[1]).length;
    chequeo(a0 === 4 && a1 === 7, 'envíos A0 ' + a0 + ' (esperaba 4) · A1 ' + a1 + ' (esperaba 7)');
    chequeo(navsCuenta().length === 1 && /^\/u\/1\//.test(new URL((navsCuenta()[0] || {}).url || 'https://x/').pathname), 'cambios de cuenta (esperaba 1, a /u/1/): ' + JSON.stringify(navsCuenta().map((n) => n.url)));
    chequeo(logTiene(/enfriada 1 de 3 a las \d\d:\d\d \(la sonda volvió a fallar\) — no hay otra cuenta con saldo y sin límite$/), 'sin «— no hay otra cuenta con saldo y sin límite»: ' + ultimas());
    finalOk('B5');
    const b = run().bloqueo || {};
    chequeo(b.fase === 'pausa' && b.cuenta === CU[1] && b.clase === 'limite' && b.tipo === 'video', 'run.bloqueo: ' + JSON.stringify(b));
    chequeo(prog(i1.id).estado === 'pendiente', i1.id + ' quedó ' + prog(i1.id).estado + ' (el tope por ítem cortó la máquina): ' + String(prog(i1.id).error || '').slice(0, 160));
    chequeo(!(((store.cuentas || {})[CU[1]] || {}).limite_general || {}).video, 'leaaroldan quedó «en límite» sin rotar a ningún lado');
    sinFreno('B5');
    return 'A0 ' + a0 + ' · A1 ' + a1 + ' · ' + String(run().msg).slice(0, 110);
  },
  // B6. cuenta ULTRA en límite: no rota nunca (aunque haya otra con saldo) → 3 cortos + 3 enfriadas → pausa; con los avisos apagados
  //     el límite no notifica (sólo la pausa, que siempre avisa) y la cuenta NO queda «en límite»
  async 'bl-ultra'() {
    store.cuentas = { [CU[0]]: { ultra: true } };   // (la escribe la T8 al ver el LP a 0; acá también a mano)
    // (0.7.2 T8) la Ultra OFRECE el LP a 0: sin él, marcarUltra le borra la marca en el 1.er video (lo contrario visto) y rota
    await montar(perfil({ 0: { vid: PAGA } }), { avisos: false });
    await cargar({ ugc: 1, aLaVez: 1 });
    planPorItem(() => ({ nodos: LIMN, dura: 1500 }));
    const v = vigia();
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && run().soloPanel, 200e3, 'la pausa final del bloqueo (sólo panel)');
    await esperar(1500);
    v.parar();
    chequeo(videosE().length === 7 && videosE().every((e) => e.cuenta === CU[0]) && navsCuenta().length === 0, 'envíos ' + videosE().length + ' (esperaba 7, todos en leannnroldan) · cambios de cuenta ' + JSON.stringify(navsCuenta().map((n) => n.url)));
    chequeo(logTiene(/enfriada 1 de 3 a las \d\d:\d\d \(la sonda volvió a fallar\) — cuenta Ultra: no cambio de cuenta$/), 'sin «— cuenta Ultra: no cambio de cuenta»: ' + ultimas());
    finalOk('B6');
    const av = v.bloq();
    chequeo(av.length === 1 && av[0].title === 'Cola Flow se pausó (seguís vos)', 'avisos del bloqueo con los avisos apagados (esperaba sólo la pausa): ' + JSON.stringify(av.map((a) => a.title)));
    chequeo(!(((store.cuentas || {})[CU[0]] || {}).limite_general || {}).video, 'la Ultra quedó «en límite»: ' + JSON.stringify(store.cuentas[CU[0]]));
    sinFreno('B6');
    return 'envíos ' + videosE().length + ' · avisos ' + av.length + ' · ' + String(run().msg).slice(0, 100);
  },
  // B7. Seguir con el bloqueo en un CORTO (30 s): el del PUENTE se rechaza con la nota («ya reintento sola a las …») y no manda
  //     nada; el del PANEL vuelve a LIBRE y manda ya (bastante antes de los 30 s)
  async 'bl-seguir'() {
    await montar(perfil());
    await cargar({ ugc: 1, aLaVez: 1 });
    const [i1] = items();
    planPorItem((it, vez) => (vez === 1 ? { nodos: INUS, dura: 1500 } : null));
    await panel('empezar');
    if (!(await hasta(() => (run().bloqueo || {}).fase === 'corto', 60e3, 'el bloqueo en su 1.er corto'))) return ultimas();
    await esperar(500);
    const n0 = ENVIOS.length;
    const r = await puente('seguir');
    chequeo(r && r.ok === false && /^ya reintento sola a las \d\d:\d\d \(actividad inusual, reintento 1 de 3\)$/.test(r.nota || '') && /el Seguir del puente no adelanta el bloqueo de Flow \(lo adelanta Leandro, desde el panel\)$/.test(r.error || ''), 'el Seguir del PUENTE: ' + JSON.stringify(r));
    await esperar(3000);
    chequeo(ENVIOS.length === n0, 'el Seguir del puente mandó algo: ' + (ENVIOS.length - n0));
    const b = run().bloqueo || {};
    chequeo(b.clase === 'inusual' && b.fase === 'corto' && b.k === 1 && b.n === 3 && b.ms > Date.now() + 15e3, 'run.bloqueo tras el puente: ' + JSON.stringify(b));
    const t0 = Date.now();
    const rp = await panel('seguir');
    chequeo(rp && rp.ok, 'el Seguir del PANEL: ' + JSON.stringify(rp));
    await hasta(() => ENVIOS.length > n0, 20e3, 'el envío tras el Seguir del panel');
    const dt = ENVIOS.length > n0 ? TENV[ENVIOS[n0].g] - t0 : null;
    chequeo(dt !== null && dt < 12e3, 'tras el Seguir del panel tardó ' + dt + ' ms (el corto era de 30 s)');
    chequeo(logTiene(/^· Seguir del panel con el bloqueo: mando ya \(la actividad inusual, reintento 1 de 3\)$/), 'sin «· Seguir del panel con el bloqueo: mando ya (…)»: ' + ultimas());
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo(enviosDe(i1.id).length === 2 && mp4().length === 1, 'envíos ' + enviosDe(i1.id).length + ' · mp4 ' + mp4().length);
    sinFreno('B7');
    return 'puente: ' + (r && r.nota) + ' · panel → envío a ' + dt + ' ms';
  },
  // B8. LÍMITE de las IMÁGENES (sin nada en curso) con videos pendientes en la MISMA cuenta: la clave es por tipo (Leandro #3) →
  //     mientras las imágenes esperan su corto, el video UGC sale; después la sonda de la imagen sale bien → LIBRE. Sin rotar
  async 'bl-limite-tipo'() {
    await montar(perfil());
    await cargar({ broll: 1, ugc: 2, aLaVez: 1 });
    const br = items().find((i) => i.tipo === 'video_broll');
    const ug = items().find((i) => i.tipo === 'video_aroll');
    planPorItem((it, vez, info) => (it.id === br.id && !info.video && vez === 1 ? { nodos: LIMN, dura: 1500 } : null));
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 240e3, 'terminado');
    const iG = idxLog(/^⏳ Flow dice «.+» en leannnroldan \(las imágenes\) y no hay nada nuestro en curso: no mando las imágenes ahí; reintento 1 de 3/);
    const iV = idxLog(new RegExp('^Video enviado · ' + reEsc(ug.id) + ' · '));
    const iOk = idxLog(/^✓ se destrabó el límite de las imágenes en leannnroldan a las \d\d:\d\d: .+ terminó una tarjeta \(reintento 1 de 3/);
    chequeo(iG >= 0 && iV > iG && iOk > iV, 'el video no salió DURANTE el bloqueo de las imágenes (golpe ' + iG + ' · video ' + iV + ' · destrabó ' + iOk + '): ' + LOG().filter((l) => /^⏳ Flow dice|^Video enviado|^Imagen enviada|^✓ se destrabó/.test(l)).join(' | '));
    chequeo(ENVIOS.every((e) => e.cuenta === CU[0]) && navsCuenta().length === 0, 'cambió de cuenta: ' + JSON.stringify(navsCuenta().map((n) => n.url)));
    chequeo(enviosDe(br.id, false).length === 2 && mp4().length === 3, 'imágenes de ' + br.id + ' ' + enviosDe(br.id, false).length + ' (esperaba 2) · mp4 ' + mp4().length + ' (esperaba 3)');
    sinFreno('B8');
    archivosOk();
    return LOG().filter((l) => /^⏳ Flow dice|^Video enviado|^✓ se destrabó/.test(l)).map((l) => l.slice(0, 48)).join(' → ');
  },
  // B9. recargar la pestaña en ENFRIANDO: el aviso de la pausa lo nombra, el Seguir (del puente: la corrida cortada) recupera el
  //     bloqueo de bloqMem y la sonda NO sale antes de su hora
  async 'bl-recarga'() {
    await montar(perfil());
    await cargar({ ugc: 2, aLaVez: 1 });
    const [i1, i2] = items();
    planPorItem((it, vez) => (it.id === i1.id && vez <= 4 ? { nodos: INUS, dura: 1500 } : null));
    await panel('empezar');
    if (!(await hasta(() => (run().bloqueo || {}).fase === 'enfriando', 120e3, 'el bloqueo enfriando'))) return ultimas();
    const ms = run().bloqueo.ms;
    const n0 = ENVIOS.length;
    await esperar(1500);
    await recargar();
    await hasta(() => estado() === 'pausa', 10e3, 'la pausa tras recargar');
    chequeo(/ · había un bloqueo de Flow \(actividad inusual, reintento desde las \d\d:\d\d\): el Seguir lo respeta$/.test(run().msg || ''), 'la pausa tras recargar no nombra el bloqueo: ' + run().msg);
    const r = await puente('seguir');
    chequeo(r && r.ok, 'el Seguir del puente tras recargar: ' + JSON.stringify(r));
    await hasta(() => ENVIOS.length > n0, 60e3, 'la sonda tras recargar');
    const g = (ENVIOS[n0] || {}).g;
    chequeo(TENV[g] >= ms - 500, 'tras recargar la sonda salió ' + ((ms - TENV[g]) / 1000).toFixed(1) + ' s ANTES de su hora');
    chequeo(logTiene(/^⏳ recupero el bloqueo que había antes de cortar \(recarga · F5 · Frenar\): ⚠ Flow avisa actividad inusual en leannnroldan: no mando nada más ahí; enfriada 1 de 3 a las \d\d:\d\d — no mando nada de eso antes de hora$/), 'sin «⏳ recupero el bloqueo …»: ' + ultimas());
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo(enviosDe(i1.id).length === 5 && enviosDe(i2.id).length === 1 && mp4().length === 2, 'envíos ' + i1.id + ' ' + enviosDe(i1.id).length + ' (esperaba 5) · ' + i2.id + ' ' + enviosDe(i2.id).length + ' · mp4 ' + mp4().length);
    chequeo(logTiene(/^✓ se destrabó la actividad inusual en leannnroldan .*\(enfriada 1 de 3/), 'sin «✓ se destrabó … (enfriada 1 de 3»: ' + ultimas());
    sinFreno('B9');
    return 'sonda a ' + ((TENV[g] - ms) / 1000).toFixed(1) + ' s de su hora';
  },
  // R1 (§12.12). se decide ROTAR por límite y la imagen ELEGIDA del video pendiente no está en disco (en A ya no se ve su tarjeta):
  //     PAUSA en la cuenta de ORIGEN, antes de navegar (allá no se podría buscar), con el texto literal; ningún video en B
  async 'bl-imagen-disco'() {
    await montar(perfil({ 1: { lang: 'es' } }));
    await cargar({ broll: 1, aLaVez: 1 });
    const [it] = items();
    planPorItem((x, vez, info) => (info.video && info.cuenta === CU[0] ? { nodos: LIMN, dura: 1500 } : null));
    let quitada = null;
    FLOW.alLeer = (k) => {   // en cuanto se decide rotar, la tarjeta elegida deja de verse en A (como en escenarios_navorden.js)
      if (quitada || k !== 'prog' || !logTiene(/queda «en límite» hasta /)) return;
      const el = ((store.prog || {})[it.id] || {}).elegida;
      if (!el || !el.key) return;
      const id = String(el.key).replace(/^[a-z]:/, '');
      const img = [...d.querySelectorAll('#grilla img[data-media-id]')].find((i) => i.getAttribute('data-media-id') === id || claveDeSrc(i.src) === id);
      if (!img) return;
      quitada = id;
      img.closest('.tile').remove();
      NOTAS.push(seg() + ' QUITO la tarjeta elegida ' + id + ' (A)');
    };
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && /no tengo en disco la imagen elegida de/.test(run().msg || ''), 200e3, 'pausa «no tengo en disco la imagen elegida»');
    await esperar(1500);
    const msg = run().msg || '';
    chequeo(!!quitada, 'la prueba no quitó la tarjeta en A (no prueba nada)');
    chequeo(msg.startsWith('Voy a pasar a leaaroldan y no tengo en disco la imagen elegida de ' + it.id + ': bajala (o elegí otra) y tocá Seguir'), 'la pausa no lo dice literal: ' + msg);
    chequeo(navsCuenta().length === 0, 'navegó a la otra cuenta antes de pausar: ' + JSON.stringify(navsCuenta().map((n) => n.url)));
    chequeo(logTiene(new RegExp('^⚠ ' + reEsc(it.id) + ': no veo su imagen')), 'en A no anotó que no veía la imagen: ' + ultimas());
    chequeo(videosE().length === 4 && videosE().every((e) => e.cuenta === CU[0]), 'videos ' + videosE().length + ' (esperaba 4, todos en A): ' + videosE().map((e) => e.cuenta).join());
    sinFreno('R1');
    return msg.slice(0, 120);
  },
  // R2. la cuenta YA estaba «en límite» de videos en el storage (una recarga / F5 / Frenar tras decidir rotar: `rotar` vive en memoria):
  //     al Empezar no manda videos ahí, vuelve a armar la rotación (con su renglón) y cambia UNA vez, limpio; allá sale todo
  async 'bl-en-limite-guardado'() {
    const h0 = Date.now() + 300e3;
    store.cuentas = { [CU[0]]: { limite_general: { video: { hasta: h0, t: '05:00:00', s: 'alcanzaste el límite de uso' } } } };
    await montar(perfil());
    await cargar({ ugc: 2, aLaVez: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(videosE().length === 2 && videosE().every((e) => e.cuenta === CU[1]), 'videos (esperaba 2, los dos en leaaroldan): ' + videosE().map((e) => e.cuenta).join());
    const nc = navsCuenta();
    chequeo(nc.length === 1 && new URL(nc[0].url).pathname === '/u/1/project/' + PROY[1] && nc[0].enVuelo === 0 && nc[0].bajando === 0, 'cambios de cuenta (esperaba 1 a /u/1/, limpio): ' + JSON.stringify(nc));
    chequeo(logTiene(/^⏳ leannnroldan sigue «en límite» de los videos \(hasta (mañana a )?las \d\d:\d\d\): paso a leaaroldan apenas no quede nada que mandar ni en vuelo acá$/), 'sin el renglón «sigue en límite … paso a leaaroldan»: ' + ultimas());
    chequeo(((((store.cuentas || {})[CU[0]] || {}).limite_general || {}).video || {}).hasta === h0, 'se perdió el «en límite» guardado de leannnroldan: ' + JSON.stringify((store.cuentas || {})[CU[0]]));
    chequeo(mp4().length === 2 && !run().bloqueo, 'mp4 ' + mp4().length + ' (esperaba 2) · run.bloqueo ' + JSON.stringify(run().bloqueo || null));
    sinFreno('R2');
    return (LOG().find((l) => /sigue «en límite»/.test(l)) || '').slice(0, 120);
  },
  // R3. una sola cuenta y «en límite» de videos guardado (vence en 20 s): NO termina con el video pendiente; espera con el cartel
  //     «… no hay otra cuenta con saldo y sin límite; espero a que venza» y lo manda recién cuando vence
  async 'bl-en-limite-espera'() {
    const h0 = Date.now() + 20e3;
    store.cuentas = { [CU[0]]: { limite_general: { video: { hasta: h0, t: '05:00:00', s: 'alcanzaste el límite de uso' } } } };
    await montar(perfil(), { cuentas: [CU[0]] });
    await cargar({ ugc: 1, aLaVez: 1 });
    const [i1] = items();
    planPorItem(() => null);
    await panel('empezar');
    await esperar(6000);
    chequeo(estado() === 'espera' && /⏳ leannnroldan en límite de los videos \(hasta (mañana a )?las \d\d:\d\d\): no hay otra cuenta con saldo y sin límite; espero a que venza/.test(run().msg || ''), 'a los 6 s no espera con el cartel del límite: ' + estado() + ' · ' + run().msg);
    chequeo(ENVIOS.length === 0, 'mandó ' + ENVIOS.length + ' envío(s) con la cuenta «en límite»');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    const g = (enviosDe(i1.id)[0] || {}).g;
    chequeo(enviosDe(i1.id).length === 1 && TENV[g] >= h0, 'el video salió ' + (TENV[g] ? ((h0 - TENV[g]) / 1000).toFixed(1) + ' s ANTES de que venza' : '(no salió)'));
    chequeo(mp4().length === 1 && navsCuenta().length === 0, 'mp4 ' + mp4().length + ' · navs ' + JSON.stringify(navsCuenta()));
    sinFreno('R3');
    return 'salió a ' + (TENV[g] ? ((TENV[g] - h0) / 1000).toFixed(1) : '?') + ' s del vencimiento';
  },
  // ---- (0.7.2 T3, revisión T1-T3: REVISION-072-T1-T3.md) ----
  // RV1 (#1, GRAVE). ACTIVIDAD INUSUAL y la SONDA no se paga en esta cuenta (A0 paga un video y le quedan 2): el saldo pediría rotar,
  //     pero el inusual NUNCA rota (BRIEF:217 y :660): no se manda nada igual (ni en A0 ni en A1), el bloqueo avanza sin sonda y al final
  //     PAUSA sólo panel. Ninguna navegación, ningún envío en A1
  async 'bl-inusual-saldo'() {
    await montar(perfil({ 0: { saldo: 8 }, 1: { saldo: 500 } }), { cuentas: [CU[0], CU[1]] });
    await cargar({ ugc: 1, aLaVez: 1 });
    planPorItem((it, vez, info) => (info.cuenta === CU[0] ? { nodos: INUS, dura: 1500 } : null));
    await panel('empezar');
    if (!(await hasta(() => estado() === 'pausa' && run().soloPanel, 120e3, 'la pausa final del bloqueo (sólo panel)'))) return ultimas();
    const n0 = ENVIOS.length, v0 = NAVS.length;
    await esperar(3000);
    return inusualSinRotar('RV1', n0, v0);
  },
  // RV1b (#1, variante a). el saldo ya pidió rotar (el 2.º video no se paga, con el 1.º en vuelo) y DESPUÉS el 1.º vuelve con la tarjeta
  //     de actividad inusual: con la cola limpia, `rotar` 'saldo' NO cambia de cuenta; el bloqueo avanza y termina en la pausa final
  async 'bl-inusual-saldo-vuelo'() {
    await montar(perfil({ 0: { saldo: 8 }, 1: { saldo: 500 } }), { cuentas: [CU[0], CU[1]] });
    await cargar({ ugc: 2, aLaVez: 2 });
    planPorItem((it, vez, info) => (info.cuenta === CU[0] ? { nodos: INUS, dura: 12000 } : null));
    await panel('empezar');
    if (!(await hasta(() => estado() === 'pausa' && run().soloPanel, 150e3, 'la pausa final del bloqueo (sólo panel)'))) return ultimas();
    const n0 = ENVIOS.length, v0 = NAVS.length;
    await esperar(3000);
    const iS = idxLog(/^💳 leannnroldan: /), iI = idxLog(/^⚠ Flow avisa actividad inusual en leannnroldan: «/);
    chequeo(iS >= 0 && iI > iS, 'no es la variante (a): el «💳 … cambio de cuenta» tenía que salir ANTES del inusual (💳 ' + iS + ' · inusual ' + iI + ')');
    return inusualSinRotar('RV1b', n0, v0);
  },
  // RV2 (#4, MEDIA). una PAUSA del puente encima de la PAUSA final del bloqueo: queda la del bloqueo (su cartel, sólo panel); el Seguir
  //     del puente se rechaza sin decir «reintento sola»; UN Seguir del panel manda ya (antes: «Corriendo» sin mandar nada y un 2.º Seguir)
  async 'bl-pausa-encima'() {
    await montar(perfil());
    await cargar({ ugc: 2, aLaVez: 1 });
    const [i1, i2] = items();
    planPorItem((it, vez) => (it.id === i1.id && vez <= 7 ? { nodos: INUS, dura: 1500 } : null));
    await panel('empezar');
    if (!(await hasta(() => estado() === 'pausa' && run().soloPanel, 120e3, 'la pausa final del bloqueo (sólo panel)'))) return ultimas();
    finalOk('RV2');
    const rp = await puente('pausa');
    await esperar(600);
    chequeo(rp && rp.ok, 'la Pausa del puente: ' + JSON.stringify(rp));
    const ct = run().cartel || {};
    chequeo(estado() === 'pausa' && !!run().soloPanel && ct.clave === 'inusual' && ct.soloPanel, 'la Pausa del puente pisó la pausa del bloqueo: ' + estado() + ' · soloPanel ' + run().soloPanel + ' · cartel ' + JSON.stringify(ct).slice(0, 200));
    chequeo(logTiene(/^Pausa pedida: ya estoy en la pausa del bloqueo de Flow \(sigue Leandro, desde el panel\)$/), 'sin «Pausa pedida: ya estoy en la pausa del bloqueo …»: ' + ultimas());
    const rs = await puente('seguir');
    chequeo(rs && rs.ok === false && !/reintento sola/i.test(JSON.stringify(rs)), 'el Seguir del PUENTE en la pausa final (rechazado y sin «reintento sola»): ' + JSON.stringify(rs));
    const n0 = ENVIOS.length;
    const t0 = Date.now();
    const r2 = await panel('seguir');
    chequeo(r2 && r2.ok, 'el Seguir del PANEL: ' + JSON.stringify(r2));
    await hasta(() => ENVIOS.length > n0, 20e3, 'el envío tras UN Seguir del panel');
    const dt = ENVIOS.length > n0 ? TENV[ENVIOS[n0].g] - t0 : null;
    chequeo(dt !== null && dt < 12e3, 'tras UN Seguir del panel tardó ' + dt + ' ms (esperaba < 12 s)');
    chequeo(logTiene(/^· Seguir del panel con el bloqueo: mando ya \(la actividad inusual, /), 'sin «· Seguir del panel con el bloqueo: mando ya»: ' + ultimas());
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    chequeo(enviosDe(i1.id).length === 8 && enviosDe(i2.id).length === 1 && mp4().length === 2, 'envíos ' + i1.id + ' ' + enviosDe(i1.id).length + ' (esperaba 8) · ' + i2.id + ' ' + enviosDe(i2.id).length + ' · mp4 ' + mp4().length);
    chequeo(navsCuenta().length === 0, 'cambió de cuenta: ' + JSON.stringify(navsCuenta().map((n) => n.url)));
    sinFreno('RV2');
    return 'puente: ' + String((rs && (rs.nota || rs.error)) || '').slice(0, 90) + ' · panel → envío a ' + dt + ' ms';
  },
  // RV3 (#5, baja). RECARGAR en la PAUSA final del bloqueo: el aviso dice «sólo vos, desde el panel» (no invita a Claude) y nombra la
  //     pausa final; el Seguir del puente se rechaza; el del panel sigue (la pausa final no se restaura: sale ya)
  async 'bl-recarga-pausa'() {
    await montar(perfil());
    await cargar({ ugc: 1, aLaVez: 1 });
    const [i1] = items();
    planPorItem((it, vez) => (vez <= 7 ? { nodos: INUS, dura: 1500 } : null));
    await panel('empezar');
    if (!(await hasta(() => estado() === 'pausa' && run().soloPanel, 120e3, 'la pausa final del bloqueo (sólo panel)'))) return ultimas();
    await esperar(800);
    await recargar();
    await hasta(() => estado() === 'pausa' && /^Se recargó la pestaña: /.test(run().msg || ''), 10e3, 'la pausa tras recargar');
    const m = run().msg || '';
    chequeo(/^Se recargó la pestaña: Seguir \(sólo vos, desde el panel\) y retomo donde quedó/.test(m) && !/Claude por el puente/.test(m), 'el aviso tras recargar invita al puente: ' + m);
    chequeo(/ · venía de la pausa final del bloqueo de Flow \(actividad inusual en leannnroldan\): mirá Flow antes de seguir/.test(m), 'el aviso tras recargar no nombra la pausa final del bloqueo: ' + m);
    chequeo(((run().cartel || {}).soloPanel) === true, 'el cartel tras recargar no es «sólo panel»: ' + JSON.stringify(run().cartel || null).slice(0, 200));
    const n0 = ENVIOS.length;
    const rs = await puente('seguir');
    chequeo(rs && rs.ok === false, 'el Seguir del PUENTE tras recargar en la pausa final no se rechazó: ' + JSON.stringify(rs));
    await esperar(2500);
    chequeo(ENVIOS.length === n0, 'el Seguir del puente mandó algo');
    const r2 = await panel('seguir');
    chequeo(r2 && r2.ok, 'el Seguir del PANEL tras recargar: ' + JSON.stringify(r2));
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo(enviosDe(i1.id).length === 8 && mp4().length === 1, 'envíos ' + enviosDe(i1.id).length + ' (esperaba 8) · mp4 ' + mp4().length);
    sinFreno('RV3');
    return m.slice(0, 140);
  },
  // RV4 (#2, MEDIA). LÍMITE de las IMÁGENES y de los VIDEOS en la MISMA cuenta (A0: la imagen de i3 y el video de i1 siempre dan
  //     límite; A1 libre): con los dos tipos «en límite» no queda NADA que mandar en A0 → rota UNA vez, enseguida (no espera a que
  //     venza el primero: el «en límite» del arnés dura 60 s). En A1 sale la imagen de i3 y los videos; las imágenes hechas en A0
  //     bajan a disco y suben al proyecto de A1 (el puente / el drop falsos, como cu-imagen-otra-cuenta)
  async 'bl-limite-dos-tipos'() {
    puenteArchivoBl();
    prepararDropBl();
    await montar(perfil({ 1: { saldo: 500, lang: 'es' } }), { cuentas: [CU[0], CU[1]] });
    await cargar({ broll: 3, aLaVez: 1 });
    const [i1, , i3] = items();
    planPorItem((it, vez, info) => (info.cuenta === CU[0] && ((!info.video && it.id === i3.id) || (info.video && it.id === i1.id)) ? { nodos: LIMN, dura: 1500 } : null));
    let tDos = null, tNav = null;
    const iv = setInterval(() => {
      const lg = ((store.cuentas || {})[CU[0]] || {}).limite_general || {};
      if (!tDos && lg.imagen && lg.video && lg.imagen.hasta > Date.now() && lg.video.hasta > Date.now()) tDos = Date.now();
      if (!tNav && navsCuenta().length) tNav = Date.now();
    }, 50);
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 280e3, 'terminado');
    clearInterval(iv);
    const lg = ((store.cuentas || {})[CU[0]] || {}).limite_general || {};
    chequeo(!!tDos, 'A0 no quedó «en límite» de los DOS tipos (la prueba no prueba nada): ' + JSON.stringify(lg));
    const nc = navsCuenta();
    chequeo(nc.length === 1 && new URL(nc[0].url).pathname === '/u/1/project/' + PROY[1] && nc[0].enVuelo === 0 && nc[0].bajando === 0, 'cambios de cuenta (esperaba 1 a /u/1/, limpio): ' + JSON.stringify(nc));
    chequeo(tDos && tNav && tNav - tDos < 15e3, 'con los dos tipos en límite tardó ' + (tDos && tNav ? ((tNav - tDos) / 1000).toFixed(1) + ' s' : '(no rotó)') + ' en cambiar de cuenta (esperaba < 15 s; el «en límite» dura 60 s)');
    chequeo(enviosDe(i3.id, false).some((e) => e.cuenta === CU[1]), i3.id + ': su imagen no salió en leaaroldan: ' + enviosDe(i3.id, false).map((e) => e.cuenta).join());
    const tras = ENVIOS.filter((e) => TENV[e.g] && tNav && TENV[e.g] > tNav);
    chequeo(tras.length > 0 && tras.every((e) => e.cuenta === CU[1]), 'después de rotar salió algo en leannnroldan: ' + tras.map((e) => (e.video ? 'vid' : 'img') + '@' + CF.usuario(e.cuenta)).join(' · '));
    chequeo(DROPS_BL.length > 0 && DROPS_BL.every((x) => x.cuenta === CU[1] && x.proyecto === PROY[1]), 'las imágenes de A0 no subieron a A1: ' + JSON.stringify(DROPS_BL));
    chequeo(mp4().length === 3, 'mp4 ' + mp4().length + ' (esperaba 3)');
    chequeo(!logTiene(/venció el límite de .+ antes de cambiar de cuenta/), 'esperó a que venciera un límite: ' + ultimas());
    sinFreno('RV4');
    archivosOk();
    return 'dos en límite → nav a ' + (tDos && tNav ? ((tNav - tDos) / 1000).toFixed(1) : '?') + ' s · A1: ' + ENVIOS.filter((e) => e.cuenta === CU[1]).length + ' envíos · ' + DROPS_BL.length + ' drop(s)';
  },
  // ---- (0.7.2.17 A1) UNA sola cuenta en la lista (la de fábrica: CF.CUENTAS_DEF = leaaroldan) y el LÍMITE que sigue: los 3 cortos y
  //      las 3 enfriadas en ESA cuenta y PAUSA (sólo panel) SIN rotar: 0 cambios de cuenta, nada en otra (aunque el perfil tenga otra
  //      con saldo). Copia de bl-limite-todas (B5), con la pestaña en leaaroldan y `cuentas: []` (= la lista de fábrica)
  async 'bl-limite-unica'() {
    await montar(perfil({ 0: { email: CU[1], nombre: 'Lea' }, 1: { email: CU[0], nombre: 'Leandro', saldo: 500 } }), { cuentas: [], proyectos: { [CU[1]]: PROY[0], [CU[0]]: PROY[1] } });
    await cargar({ ugc: 1, aLaVez: 1 });
    const [i1] = items();
    planPorItem(() => ({ nodos: LIMN, dura: 1500 }));
    const v = vigia();
    await panel('empezar');
    // 220 s (como B6, una sola cuenta: 3 cortos + 3 enfriadas): debajo del tope de 300 s de la maqueta, así un cuelgue sale con su registro
    await hasta(() => estado() === 'pausa' && run().soloPanel, 220e3, 'la pausa final del bloqueo (sólo panel)');
    await esperar(1500);
    v.parar();
    const a1 = videosE().filter((e) => e.cuenta === CU[1]).length;
    const otras = videosE().filter((e) => e.cuenta !== CU[1]).length;
    chequeo(a1 >= 4 && otras === 0, 'envíos leaaroldan ' + a1 + ' (esperaba ≥ 4) · en otra cuenta ' + otras + ' (esperaba 0)');
    chequeo(navsCuenta().length === 0, 'cambió de cuenta (esperaba 0): ' + JSON.stringify(navsCuenta().map((n) => n.url)));
    chequeo(logTiene(/— no hay otra cuenta con saldo y sin límite$/), 'sin «— no hay otra cuenta con saldo y sin límite»: ' + ultimas());
    finalOk('A1');
    const b = run().bloqueo || {};
    chequeo(b.fase === 'pausa' && b.cuenta === CU[1] && b.clase === 'limite' && b.tipo === 'video', 'run.bloqueo: ' + JSON.stringify(b));
    chequeo(prog(i1.id).estado === 'pendiente', i1.id + ' quedó ' + prog(i1.id).estado);
    sinFreno('A1');
    return 'leaaroldan ' + a1 + ' · otras ' + otras + ' · ' + String(run().msg).slice(0, 110);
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
