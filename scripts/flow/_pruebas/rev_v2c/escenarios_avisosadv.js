// Escenarios ADVERSARIALES del grupo «avisos» (verificador, 26-10). Misma forma que escenarios_avisos.js.
const PNG = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==';
let nUp = 0;
// Flow falsa que recibe la foto: cada drop agrega una imagen NUEVA (up1, up2…: Flow real da un id nuevo a cada subida) ~0,9 s después
async function prepararSubida(n) {
  const subidas = [];
  d.addEventListener('drop', (e) => {
    const f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
    subidas.push({ t: seg(), nombre: f && f.name });
    const id = 'up' + (++nUp);
    NOTAS.push(seg() + ' DROP ' + (f && f.name) + ' → ' + id);
    setTimeout(() => {
      const t = d.createElement('div');
      t.className = 'tile';
      t.innerHTML = `<img data-media-id="${id}" src="https://flow.google.com/asb/${id}=s512" alt="${String(f && f.name).replace(/\.[^.]+$/, '')}"><button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button>`;
      $('#grilla').prepend(t);
    }, 900);
  });
  store.ugcImagen = { nombre: 'foto-sujeto.png', mime: 'image/png', data: 'data:image/png;base64,' + PNG, t: 1111 };
  const r = await CF.cargarPegado(S, { tipo: 'ugc', texto: UGC(n), subida: true });
  chequeo(r && r.ok, 'cargar UGC con foto subida: ' + JSON.stringify(r));
  await CF.ajustarCfg(S, { a_la_vez: 3 });
  return { subidas };
}

// Prueba una lista de textos de CUENTA, uno por envío, en un <div class="toast"> SIN role: cada uno que NO frena se anota.
// (27-10 v2o, regla de Leandro 27-10 ~13:40) un LÍMITE ya NO frena: ESPERA (estado «espera» con run.limite), sin freno de
// cuenta y con CERO envíos desde el aviso (todos videos UGC); se quita y el Seguir del panel prueba ya. Igual que escenarios_avisos.js
Object.assign(V2J, { limite_esperas_s: [2, 4, 8], limite_ritmo: { inicio_s: 2, factor: 2, tope_s: 8, aflojar_tras: 2 } });   // como escenarios_v2j.js (sin tocar limite_cartel_s)
const LIMITES = new Set(['You’ve hit your limit for today', 'Se ha superado el límite de solicitudes', 'Has llegado al límite de uso de tu cuenta']);
async function esperaYSigue(a, que) {
  const nAv = AVISOS.length;   // AVISOS es acumulado: el aviso de cuenta de un freno ANTERIOR no cuenta
  await hasta(() => estado() === 'espera' && !!run().limite, 15e3, que + ': espera por límite');
  await esperar(2500);
  chequeo(!store.frenoCuenta && estado() !== 'frenado' && !AVISOS.slice(nAv).some((x) => x.id === 'colaflow-cuenta'), que + ': FRENO por un límite: ' + JSON.stringify(store.frenoCuenta || null).slice(0, 160));
  chequeo(ENVIOS.length === a.nEnvio, que + ': ' + (ENVIOS.length - a.nEnvio) + ' envío(s) durante el límite (tiene que ser 0): ' + CLICS.slice(a.nClic).map((c) => c.que).join(','));
  a.el.remove();
  const r = await panel('seguir');
  chequeo(r && r.ok, que + ': Seguir del panel (pruebo ya): ' + JSON.stringify(r));
  await hasta(() => ['corriendo', 'terminado', 'espera'].includes(estado()) && !store.frenoCuenta, 20e3, que + ': sigue tras el límite');
}
async function probarSinRol(frases, rol) {
  await cargar({ ugc: frases.length + 1 });
  const perdidos = [];
  let a = null;
  let i = 0;
  const armar = () => { a = null; FLOW.alEscribir = () => { if (!a && i < frases.length) a = rol ? aviso(rol, frases[i]) : aviso('', frases[i], { attrs: { class: 'toast' } }); }; };
  armar();
  await panel('empezar');
  for (; i < frases.length; i++) {
    await hasta(() => a, 60e3, 'aviso ' + (i + 1) + ' puesto');
    const cur = a;
    if (!cur) return '';
    FLOW.alEscribir = null;
    if (LIMITES.has(frases[i])) {   // (27-10 v2o) un límite: espera, 0 envíos
      await esperaYSigue(cur, (rol ? 'role=' + rol : 'sin role') + ' «' + frases[i] + '» (límite)');
      if (i + 1 < frases.length) armar();
      continue;
    }
    let frenado = false;
    for (let k = 0; k < 22 && !frenado; k++) { await esperar(200); frenado = estado() === 'frenado' && !!store.frenoCuenta; }
    if (!frenado) { perdidos.push(frases[i]); cur.el.remove(); }
    else { cur.el.remove(); const r = await panel('seguir'); chequeo(r && r.ok, 'Seguir: ' + JSON.stringify(r)); await hasta(() => ['corriendo', 'terminado', 'espera'].includes(estado()) && !store.frenoCuenta, 20e3, 'corriendo tras Seguir'); }   // espera: un límite anterior sigue abierto
    if (i + 1 < frases.length) armar();
  }
  FLOW.alEscribir = null;
  chequeo(!perdidos.length, (rol ? 'role=' + rol : 'SIN role') + ': NO frenan ' + perdidos.length + '/' + frases.length + ': ' + perdidos.map((x) => '«' + x + '»').join(' · '));
  await hasta(() => estado() === 'terminado', 120e3, 'terminado');
  return 'perdidos ' + perdidos.length + '/' + frases.length;
}

const E = {
  async 'avisosadv-subida-pausa-esperando'() {   // pausa pedida JUSTO tras soltar la foto, antes de que aparezca: ¿al seguir sube de NUEVO?
    const { subidas } = await prepararSubida(2);
    let pedida = false;
    d.addEventListener('drop', () => { if (pedida) return; pedida = true; setTimeout(() => { panel('pausa'); NOTAS.push(seg() + ' PAUSA pedida tras el drop'); }, 150); });
    await panel('empezar');
    await hasta(() => subidas.length >= 1, 30e3, 'primer drop');
    await esperar(4000);
    NOTAS.push(seg() + ' estado ' + estado() + ' · drops ' + subidas.length);
    chequeo(estado() === 'pausa', 'no quedó en pausa: ' + estado());
    await panel('seguir');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(subidas.length === 1, 'la foto se subió ' + subidas.length + ' veces (1) tras pausar mientras subía y seguir');
    chequeo(ENVIOS.length === 2, 'envíos ' + ENVIOS.length);
    verdadOk();
    return 'drops ' + subidas.length + ' · envíos ' + ENVIOS.length;
  },
  async 'avisosadv-subida-freno-esperando'() {   // freno de cuenta JUSTO tras soltar la foto: ¿al seguir sube de NUEVO?
    const { subidas } = await prepararSubida(2);
    let a = null;
    d.addEventListener('drop', () => setTimeout(() => { if (!a) a = aviso('status', 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.'); }, 150));
    await panel('empezar');
    await hasta(() => a, 30e3, 'aviso tras el drop');
    if (!a) return '';
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, 'freno');
    await esperar(3000);
    chequeo(subidas.length === 1, 'drops antes de seguir: ' + subidas.length);
    a.el.remove();
    const r = await panel('seguir');
    chequeo(r && r.ok, 'Seguir: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(subidas.length === 1, 'la foto se subió ' + subidas.length + ' veces (1) tras frenar mientras subía y seguir');
    verdadOk();
    return 'drops ' + subidas.length + ' · envíos ' + ENVIOS.length + ' · ' + String(run().msg || '').slice(0, 80);
  },
  async 'avisosadv-subida-pausa-antes'() {   // pausa pedida unos ticks ANTES de leer la foto: 0 drops hasta Seguir
    const { subidas } = await prepararSubida(2);
    let hecho = false;
    FLOW.alLeer = (k) => { if (!hecho && k === 'prog' && /enviarVideo/.test(new Error().stack)) { hecho = true; panel('pausa'); NOTAS.push(seg() + ' PAUSA pedida al empezar el envío'); } };
    await panel('empezar');
    await hasta(() => hecho, 30e3, 'pausa pedida');
    await esperar(5000);
    NOTAS.push(seg() + ' estado ' + estado() + ' drops ' + subidas.length + ' envíos ' + ENVIOS.length);
    FLOW.alLeer = null;
    chequeo(subidas.length === 0 && ENVIOS.length === 0, 'con la pausa pedida salió algo: drops ' + subidas.length + ' envíos ' + ENVIOS.length);
    await panel('seguir');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(subidas.length === 1, 'drops ' + subidas.length + ' (1)');
    verdadOk();
    return 'drops ' + subidas.length + ' · envíos ' + ENVIOS.length;
  },
  async 'avisosadv-sin-rol-resto-a'() {   // frases de CUENTA fuertes que están en `cuenta` pero NO en `cuenta_pagina`, sin role
    return probarSinRol(['Confirma que eres tú para continuar', 'Confirm it’s you to continue', 'Verify it is you', 'No eres un robot', 'Confirma tu identidad para seguir']);
  },
  async 'avisosadv-sin-rol-resto-b'() {   // (v2o) las 3 de LÍMITE esperan con 0 envíos; las 2 de cuenta suspendida frenan
    return probarSinRol(['Tu cuenta ha sido suspendida', 'Your account has been suspended', 'You’ve hit your limit for today', 'Se ha superado el límite de solicitudes', 'Has llegado al límite de uso de tu cuenta']);
  },
  async 'avisosadv-iframe-estilos'() {   // iframes de accounts.google.com grandes pero invisibles por CSS → no frenan
    await cargar({ ugc: 4 });
    const mk = (src, w, h, style) => aviso('', '', { tag: 'iframe', attrs: { src, 'data-maq-w': String(w), 'data-maq-h': String(h), style } });
    mk('https://accounts.google.com/v3/signin/identifier', 400, 500, 'visibility:hidden');
    mk('https://accounts.google.com/v3/signin/identifier', 400, 500, 'display:none');
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(!store.frenoCuenta, 'frenó por iframes invisibles: ' + JSON.stringify(store.frenoCuenta || null).slice(0, 200));
    chequeo(ENVIOS.length === 4, 'envíos ' + ENVIOS.length);
    return 'envíos ' + ENVIOS.length;
  },
  async 'avisosadv-benignos-limite'() {   // textos de límite de OTRA cosa (caracteres, simultáneas) dentro de un aviso con role: ¿frenan la cuenta?
    await cargar({ ugc: 3 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 1, 30e3, '1 envío');
    aviso('alert', 'Se ha superado el límite de caracteres del prompt');
    aviso('status', 'Límite de generaciones simultáneas: 3');
    aviso('status', 'Character limit exceeded');
    await esperar(5000);
    chequeo(!store.frenoCuenta && estado() !== 'frenado', 'FRENO DE CUENTA por un límite que no es de la cuenta: ' + JSON.stringify(store.frenoCuenta || null).slice(0, 200));
    return 'estado ' + estado();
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
