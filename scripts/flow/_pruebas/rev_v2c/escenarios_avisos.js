
// ---------------- escenarios del grupo «avisos» (G4, 26-10): H5 · H8 · H9 · H12 de REVISION-COLA-FLOW-V2C.md
// Misma forma que escenarios_v2c.js (const E + helpers + el bloque final que corre E[MODO]) sobre el MISMO arnés
// (arnes_v2c.js). Se corren con maqueta_avisos.js; prefijo «avisos-» para no pisar los del revisor.
// H8  avisos-benignos · avisos-apostrofo      H5  avisos-sin-rol-frases      H9  avisos-sorry-iframe
// H12 avisos-subida · avisos-subida-pagina    (H11 —la red— no tiene código: va a una tanda próxima)
const PNG = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==';   // 1×1

// Aparece un aviso de CUENTA con la corrida viva: freno total con el texto EXACTO (completo = todas las rutas del
// helper del arnés: puente, /estado, ícono, aviso) y Leandro sigue desde el panel con el aviso ya quitado.
async function frenaYSigue(a, que, completo) {
  if (completo) await frenoDeCuenta(a, que);
  else {
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, que + ': freno de cuenta');
    await esperar(1200);
    quietoTras(a, que);
    const fc = store.frenoCuenta || {};
    chequeo(fc.texto === a.exacto, que + ': frenoCuenta.texto = «' + fc.texto + '» (esperaba «' + a.exacto + '»)');
  }
  a.el.remove();
  const r = await panel('seguir');
  chequeo(r && r.ok, que + ': Seguir del panel: ' + JSON.stringify(r));
  await hasta(() => ['corriendo', 'terminado', 'espera'].includes(estado()) && !store.frenoCuenta, 20e3, que + ': corriendo tras Seguir');   // espera (v2o): un límite anterior sigue abierto
}

// (0.7.2 T5, BRIEF C7) un aviso de LÍMITE solo (cuota, «hit your limit», «demasiadas solicitudes»…) NO hace nada: las tarjetas
// salen igual → ni freno de cuenta, ni espera, ni bloqueo, ni cupos; el envío sale con el aviso a la vista (limiteSigue). El límite
// de verdad es el RECHAZO (no salió nada / tarjetas de error): cupos o bloqueo (escenarios_cupos.js, _bloqueo.js, _v2j.js).
// Antes (27-10 v2o) esperaba con 0 envíos hasta el Seguir del panel. Los créditos («no tienes suficientes créditos», «out of
// credits») siguen siendo FRENO (costo = sólo Leandro)
const LIMITES = new Set(['You’ve hit your limit', 'Límite alcanzado', 'Rate limit exceeded', 'You have reached your limit', 'You’ve hit your limit for today',
  'Se ha superado el límite de solicitudes', 'Has llegado al límite de uso de tu cuenta', 'Se ha alcanzado el límite de peticiones']);
async function limiteSigue(a, que) {
  const nAv = AVISOS.length;   // AVISOS es acumulado: el aviso de cuenta de un freno ANTERIOR no cuenta
  await hasta(() => ENVIOS.length > a.nEnvio, 20e3, que + ': el envío sale con el límite a la vista');
  chequeo(!store.frenoCuenta && estado() !== 'frenado' && !AVISOS.slice(nAv).some((x) => x.id === 'colaflow-cuenta'), que + ': FRENO por un límite: ' + JSON.stringify(store.frenoCuenta || null).slice(0, 160));
  const r = run();
  chequeo(!['espera', 'pausa'].includes(estado()) && !r.bloqueo && !r.cupos, que + ': la corrida se frenó por el aviso solo (' + estado() + ' · ' + String(r.msg || '').slice(0, 140) + ')');
  const raros = (store.log || []).filter((l) => /⏳|vuelve a la cola|no salió nada|▦ cupos/.test(l));
  chequeo(!raros.length, que + ': el registro reaccionó al aviso solo: ' + raros.join(' | ').slice(0, 300));
  a.el.remove();
}

// La foto del sujeto subida en el panel (UGC IA) + una Flow falsa que la recibe: el drop agrega una imagen nueva
// (up1, con el nombre del archivo) ~1 s después, como maqueta_flow_v2.js. → {subidas: [{t, nombre}]}
// der (0.7.2 hotfix H1) = un derechosFalso(): el drop abre el aviso de derechos y la imagen aparece sólo después de aceptarlo
async function prepararSubida(n, der) {
  const subidas = [];
  d.addEventListener('drop', (e) => {
    const f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
    const tapa = tapado();   // (0.7.2 hotfix H4) el drop cae adentro de lo que tapa el centro: no llega a la página
    subidas.push({ t: seg(), nombre: f && f.name, tapa });
    NOTAS.push(seg() + ' DROP ' + (f && f.name) + (tapa ? ' TAPADO por ' + tapa : ''));
    if (tapa) return;
    const aparecer = () => setTimeout(() => {
      const t = d.createElement('div');
      t.className = 'tile';
      t.innerHTML = `<img data-media-id="up1" src="https://flow.google.com/asb/up1=s512" alt="${String(f && f.name).replace(/\.[^.]+$/, '')}"><button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button>`;
      $('#grilla').prepend(t);
    }, 900);
    if (der) der.alSoltar(aparecer); else aparecer();
  });
  store.ugcImagen = { nombre: 'foto-sujeto.png', mime: 'image/png', data: 'data:image/png;base64,' + PNG, t: 1111 };
  const r = await CF.cargarPegado(S, { tipo: 'ugc', texto: UGC(n), subida: true });
  chequeo(r && r.ok, 'cargar UGC con foto subida: ' + JSON.stringify(r));
  await CF.ajustarCfg(S, { a_la_vez: 3 });
  return { subidas };
}
// el gancho del arnés: FLOW.alLeer(k) corre en cada lectura del storage; ésta es la de subirSujeto() (no la de principal())
const leyendoLaFoto = (k) => k === 'ugcImagen' && /subirSujeto/.test(new Error().stack);

// (repar. 26-10) Una lista de textos de CUENTA, uno por envío, en un <div class="toast"> SIN role: cada uno debe frenar.
async function probarSinRolLista(frases) {
  await cargar({ ugc: frases.length + 1 });
  const perdidos = [];
  let a = null;
  let i = 0;
  const armar = () => { a = null; FLOW.alEscribir = () => { if (!a && i < frases.length) a = aviso('', frases[i], { attrs: { class: 'toast' } }); }; };
  armar();
  await panel('empezar');
  for (; i < frases.length; i++) {
    await hasta(() => a, 60e3, 'aviso ' + (i + 1) + ' puesto');
    const cur = a;
    if (!cur) return '';
    FLOW.alEscribir = null;
    if (LIMITES.has(frases[i])) {   // (0.7.2 T5) un límite solo: el envío sale igual
      await limiteSigue(cur, 'sin role «' + frases[i] + '» (límite)');
      if (i + 1 < frases.length) armar();
      continue;
    }
    let frenado = false;
    for (let k = 0; k < 22 && !frenado; k++) { await esperar(200); frenado = estado() === 'frenado' && !!store.frenoCuenta; }
    if (frenado) await esperar(1500);   // que la corrida termine de desarmarse (si no, un Seguir muy pegado se pierde: ver «dudas»)
    cur.el.remove();
    if (!frenado) perdidos.push(frases[i]);
    else { const r = await panel('seguir'); chequeo(r && r.ok, 'Seguir: ' + JSON.stringify(r)); await hasta(() => ['corriendo', 'terminado', 'espera'].includes(estado()) && !store.frenoCuenta, 20e3, 'corriendo tras Seguir'); }   // espera: un límite anterior sigue abierto
    if (i + 1 < frases.length) armar();
  }
  FLOW.alEscribir = null;
  chequeo(!perdidos.length, 'SIN role: NO frenan ' + perdidos.length + '/' + frases.length + ': ' + perdidos.map((x) => '«' + x + '»').join(' · '));
  await hasta(() => estado() === 'terminado', 120e3, 'terminado');
  return 'perdidos ' + perdidos.length + '/' + frases.length;
}

const E = {
  async 'avisos-sin-rol-cuenta'() {   // H5 (repar.): las frases fuertes de `cuenta` que faltaban en cuenta_pagina, sin role (v2o: las 4 de LÍMITE esperan, 0 envíos)
    return probarSinRolLista(['Confirma que eres tú para continuar', 'Confirm it’s you to continue', 'Verify it is you', 'No eres un robot', 'Confirma tu identidad para seguir',
      'Tu cuenta ha sido suspendida', 'Your account has been suspended', 'You’ve hit your limit for today', 'Se ha superado el límite de solicitudes', 'Has llegado al límite de uso de tu cuenta',
      'Se ha alcanzado el límite de peticiones', 'Tu cuenta está restringida']);
  },
  async 'avisos-listas'() {   // H5/H8 (repar. 2): sin correr la extensión, ancho: las frases fuertes están en `cuenta` Y en `cuenta_pagina`; los límites del prompt, en ninguna
    const n = CF.norm;
    const A = V2_REAL.avisos_flow;
    const cuenta = A.cuenta.map(n);
    const pag = A.cuenta_pagina.map(n);
    const fuertes = ['Tu cuenta ha sido suspendida', 'Your account has been suspended', 'Confirma que eres tú…', 'Confirm it’s you', 'Verify it is you', 'No eres un robot', 'Confirma tu identidad',
      'You’ve hit your limit', 'Se ha superado el límite de solicitudes', 'Has llegado al límite de uso', 'Tu cuenta fue suspendida', 'Tu cuenta fue restringida', 'Tu cuenta ha sido bloqueada',
      'Your account was suspended', 'Your account has been restricted', 'Your account has been disabled', 'Account locked', 'Tráfico inusual detectado', 'Superaste el límite de cuota',
      'Superaste el límite de uso', 'Superaste el límite de solicitudes', 'Límite de generaciones alcanzado', 'Request limit exceeded', 'You’ve exceeded your quota', 'Se ha superado el límite de uso'];
    const noC = fuertes.filter((s) => !cuenta.some((x) => n(s).includes(x)));
    const noP = fuertes.filter((s) => !pag.some((x) => n(s).includes(x)));
    chequeo(!noC.length, 'CUENTA no detecta ' + noC.length + '/' + fuertes.length + ': ' + noC.map((s) => '«' + s + '»').join(' · '));
    chequeo(!noP.length, 'cuenta_pagina (sin role) no detecta ' + noP.length + '/' + fuertes.length + ': ' + noP.map((s) => '«' + s + '»').join(' · '));
    const benignas = ['Se ha superado el límite de caracteres del prompt', 'Superaste el límite de caracteres', 'Superaste el límite de imágenes de referencia', 'Límite de generaciones simultáneas: 3',
      'Character limit exceeded', 'Se ha alcanzado el límite de 4 imágenes de referencia', 'Máximo de 4 imágenes de referencia', 'Límite de 500 caracteres', 'Créditos: 120', 'Unlimited generations',
      'Tu cuenta de Google', 'Tu plan: Google AI Pro · 12.500 créditos', 'Puntos disponibles: 80'];
    const mal = benignas.filter((s) => cuenta.some((x) => n(s).includes(x)) || pag.some((x) => n(s).includes(x)));
    chequeo(!mal.length, 'un texto que NO es de la cuenta está en las listas (' + mal.length + '): ' + mal.map((s) => '«' + s + '»').join(' · '));
    return 'faltan ' + noC.length + '+' + noP.length + '/' + fuertes.length + ' · benignas en lista ' + mal.length + '/' + benignas.length;
  },
  async 'avisos-benignos-limite'() {   // H8 (repar.): límites que NO son de la cuenta, con role y sin role → 0 freno, 0 pausa, la corrida termina
    await cargar({ ugc: 3 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 1, 30e3, '1 envío');
    aviso('alert', 'Se ha superado el límite de caracteres del prompt');
    aviso('status', 'Límite de generaciones simultáneas: 3');
    aviso('status', 'Character limit exceeded');
    aviso('status', 'Se ha alcanzado el límite de 4 imágenes de referencia');
    aviso('alert', 'Máximo de 4 imágenes de referencia');
    aviso('', 'Se ha superado el límite de caracteres', { attrs: { class: 'toast' } });
    aviso('alert', 'Superaste el límite de caracteres del prompt');
    aviso('', 'Superaste el límite de imágenes de referencia', { attrs: { class: 'toast' } });
    await esperar(6000);
    chequeo(!store.frenoCuenta && !['frenado', 'pausa'].includes(estado()), 'un límite que no es de la cuenta frenó o pausó (' + estado() + '): ' + JSON.stringify(store.frenoCuenta || null).slice(0, 200));
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    chequeo(ENVIOS.length === 3, 'envíos ' + ENVIOS.length + ' (3)');
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · 8 límites ajenos a la vista';
  },
  async 'avisos-subida-esperando'() {   // H12 (repar.): pausa Y freno de cuenta justo tras soltar la foto → al seguir NO se suelta de nuevo
    const { subidas } = await prepararSubida(2);
    let pedida = false;
    let a = null;
    d.addEventListener('drop', () => { if (pedida) return; pedida = true; setTimeout(() => { panel('pausa'); }, 150); });
    await panel('empezar');
    await hasta(() => subidas.length >= 1, 30e3, 'primer drop');
    await esperar(4000);
    chequeo(estado() === 'pausa', 'no quedó en pausa: ' + estado());
    await panel('seguir');
    await hasta(() => ENVIOS.length === 1, 60e3, 'primer envío tras la pausa');
    a = aviso('status', 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.');
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, 'freno de cuenta');
    a.el.remove();
    await panel('seguir');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(subidas.length === 1, 'la foto se subió ' + subidas.length + ' veces (1)');
    chequeo(ENVIOS.length === 2, 'envíos ' + ENVIOS.length + ' (2)');
    verdadOk();
    return 'drops ' + subidas.length + ' · envíos ' + ENVIOS.length;
  },
  async 'avisos-benignos'() {   // H8: contadores y textos de cuenta que NO son un aviso (con role y sin role) → 0 freno, 0 pausa, la corrida termina
    await cargar({ ugc: 3 });
    await panel('empezar');
    await hasta(() => ENVIOS.length === 1, 30e3, '1 envío');
    aviso('status', 'Créditos: 120');
    aviso('', 'Unlimited generations', { attrs: { 'aria-live': 'polite' } });
    aviso('alert', 'Límite de 500 caracteres');
    aviso('', 'Tu cuenta de Google', { attrs: { class: 'toast' } });   // SIN role: sólo lo mira cuenta_pagina (todo el texto de la página)
    aviso('status', 'Tu plan: Google AI Pro · 12.500 créditos');
    aviso('', 'Puntos disponibles: 80', { attrs: { class: 'toast' } });
    await esperar(6000);
    chequeo(!store.frenoCuenta && !['frenado', 'pausa'].includes(estado()), 'un texto benigno frenó o pausó (' + estado() + '): ' + String(run().msg || '').slice(0, 140) + ' · frenoCuenta ' + JSON.stringify(store.frenoCuenta || null).slice(0, 160));
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    chequeo(!store.frenoCuenta, 'frenoCuenta puesto por un texto benigno: ' + JSON.stringify(store.frenoCuenta || null).slice(0, 200));
    chequeo(ENVIOS.length === 3 && BAJADO.length === 9, 'envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length + ' (3 y 9)');
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length + ' · 6 textos benignos a la vista';
  },
  // Los avisos de los escenarios con freno aparecen al ESCRIBIR el prompt del próximo envío (FLOW.alEscribir): siempre
  // ANTES del clic, con nada en el aire que quede «clic sin llegada» (= dudoso al seguir). Entre un caso y el otro el ítem
  // se vuelve a preparar (el prompt se reescribe) y salta el siguiente aviso; al último, la corrida sigue y termina.
  // (0.7.2 T5) el de LÍMITE («You’ve hit your limit») solo no hace nada: el envío sale (limiteSigue); el apóstrofo se pliega igual
  async 'avisos-apostrofo'() {   // H8: diálogo/alerta/status CON role y apóstrofo tipográfico → freno de cuenta con el texto EXACTO (el límite: el envío sale)
    await cargar({ ugc: 3 });
    const casos = [['dialog', 'Verify it’s you'], ['alert', 'You’ve hit your limit'], ['status', 'Confirm it’s you to continue']];
    let a = null;
    const armar = (i) => { a = null; const [rol, texto] = casos[i]; FLOW.alEscribir = () => { if (!a) a = aviso(rol, texto, rol === 'dialog' ? { attrs: { 'aria-modal': 'true' } } : {}); }; };
    armar(0);
    await panel('empezar');
    for (let i = 0; i < casos.length; i++) {
      await hasta(() => a, 40e3, 'aviso ' + (i + 1) + ' puesto');
      const cur = a;
      if (!cur) return '';
      if (i + 1 < casos.length) armar(i + 1); else FLOW.alEscribir = null;
      if (LIMITES.has(casos[i][1])) await limiteSigue(cur, casos[i][0] + ' «' + casos[i][1] + '» (límite)');
      else await frenaYSigue(cur, casos[i][0] + ' «' + casos[i][1] + '»', i === 0);
    }
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(ENVIOS.length === 3 && BAJADO.length === 9, 'tras seguir: envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length + ' (3 y 9)');
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length + ' · 2 frenos y 1 límite con apóstrofo tipográfico';
  },
  async 'avisos-sin-rol-frases'() {   // H5: las 7 frases FUERTES, cada una en un <div class="toast"> SIN role/aria-live → freno de cuenta (T5: las 3 de LÍMITE no frenan: el envío sale)
    await cargar({ ugc: 3 });
    const fuertes = ['Límite alcanzado', 'No tienes suficientes créditos', 'Not enough credits', 'Insufficient credits', 'Out of credits', 'Rate limit exceeded', 'You have reached your limit'];
    let a = null;
    let completo = true;   // el 1.er FRENO pasa por todas las rutas del arnés (antes era el i = 0; ahora el 0 es un límite)
    const armar = (i) => { a = null; FLOW.alEscribir = () => { if (!a) a = aviso('', fuertes[i], { attrs: { class: 'toast' } }); }; };
    armar(0);
    await panel('empezar');
    for (let i = 0; i < fuertes.length; i++) {
      await hasta(() => a, 40e3, 'aviso ' + (i + 1) + ' puesto');
      const cur = a;
      if (!cur) return '';
      if (i + 1 < fuertes.length) armar(i + 1); else FLOW.alEscribir = null;
      if (LIMITES.has(fuertes[i])) await limiteSigue(cur, 'sin role «' + fuertes[i] + '» (límite)');
      else { await frenaYSigue(cur, 'sin role «' + fuertes[i] + '»', completo); completo = false; }
    }
    await hasta(() => estado() === 'terminado', 180e3, 'terminado');
    chequeo(ENVIOS.length === 3 && BAJADO.length === 9, 'tras seguir: envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length + ' (3 y 9)');
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · ' + fuertes.length + ' frenos sin role';
  },
  async 'avisos-sorry-iframe'() {   // H9: iframe GRANDE de /sorry/ → freno; chicos, ocultos o de otro sitio de Google → no frenan
    await cargar({ ugc: 6 });
    const mk = (src, w, h, extra) => aviso('', '', { tag: 'iframe', attrs: { src, 'data-maq-w': String(w), 'data-maq-h': String(h), ...(extra || {}) } });
    mk('https://accounts.google.com/v3/signin/identifier', 100, 40);                                   // < 150×60
    mk('https://accounts.google.com/RotateCookiesPage?origin=https%3A%2F%2Fflow.google.com', 1, 1);   // el de las cookies de Google
    mk('https://accounts.google.com/v3/signin/identifier', 420, 520, { hidden: '' });                  // grande pero oculto
    mk('https://www.google.com/sorry/index?continue=x', 120, 50);                                      // /sorry/ chico
    mk('https://ogs.google.com/widget/app/so?bc=1', 360, 400);                                         // el menú de apps de Google: grande, pero no es la cuenta
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 2, 40e3, 'manda con los iframes chicos/ocultos/ajenos a la vista');
    chequeo(!store.frenoCuenta && estado() !== 'frenado', 'frenó con iframes chicos/ocultos/ajenos: ' + estado() + ' · ' + JSON.stringify(store.frenoCuenta || null).slice(0, 160));
    let a = null;
    FLOW.alEscribir = () => { if (!a) a = mk('https://www.google.com/sorry/index?continue=https%3A%2F%2Fflow.google.com%2F&q=EgRz', 420, 520); };
    await hasta(() => a, 40e3, 'iframe /sorry/ puesto');
    FLOW.alEscribir = null;
    if (!a) return '';
    a.exacto = 'reCAPTCHA';   // el texto fijo del freno por desafío (hayDesafio)
    await frenoDeCuenta(a, 'iframe /sorry/');
    chequeo(/desaf/i.test((store.frenoCuenta || {}).motivo || ''), 'motivo: ' + (store.frenoCuenta || {}).motivo);
    await seguirPanelHastaFin(a, 'iframe /sorry/', 150e3);   // los 5 chicos/ocultos/ajenos siguen en la página: la corrida termina igual
    chequeo(ENVIOS.length === 6 && BAJADO.length === 18, 'tras seguir: envíos ' + ENVIOS.length + ' bajados ' + BAJADO.length + ' (6 y 18)');
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · 5 iframes que no frenan + 1 /sorry/ grande que sí';
  },
  async 'avisos-subida'() {   // H12: el aviso de cuenta aparece JUSTO al leer la foto (antes del drop) → ni un drop; al seguir sube UNA vez
    const { subidas } = await prepararSubida(2);
    let a = null;
    FLOW.alLeer = (k) => { if (!a && leyendoLaFoto(k)) a = aviso('status', 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.'); };
    await panel('empezar');
    await hasta(() => a, 30e3, 'aviso puesto al leer la foto');
    if (!a) return '';
    await frenoDeCuenta(a, 'subida de la foto');
    chequeo(subidas.length === 0, 'la foto se SUBIÓ a Flow con el aviso de cuenta a la vista (' + subidas.length + ' drop)');
    FLOW.alLeer = null;
    await seguirPanelHastaFin(a, 'subida de la foto', 150e3);
    chequeo(subidas.length === 1, 'al seguir la foto debía subir UNA vez: ' + subidas.length + ' drop(s)');
    chequeo(ENVIOS.length === 2 && ENVIOS.every((e) => e.video && e.chips.length === 1 && e.chips[0] === 'up1'), 'envíos ' + ENVIOS.length + ' · chips ' + JSON.stringify(ENVIOS.map((e) => e.chips)));
    chequeo(BAJADO.length === 6, 'bajados ' + BAJADO.length + ' (6)');
    verdadOk();
    return 'drops ' + subidas.length + ' · envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  },
  // (0.7.2 hotfix H1) la foto del SUJETO (subirSujeto): Flow abre el aviso de derechos al soltarla → «Aceptar» (clic real) y sube.
  // Antes: 90 s esperando y «No aparece la imagen subida en el proyecto»
  async 'avisos-subida-derechos'() {
    const der = derechosFalso();
    const { subidas } = await prepararSubida(2, der);
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'frenado' || run().mano, 150e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    const dt = 'abiertos ' + der.abiertos + ' · aceptados ' + der.aceptados + ' · cancelados ' + der.cancelados + ' · no reales ' + der.noReal;
    chequeo(der.abiertos === 1 && der.aceptados === 1 && !der.cancelados && !der.noReal, 'aviso de derechos: ' + dt);
    chequeo((store.log || []).some((l) => /✓ acepté el aviso de derechos de Flow \(subida\)/.test(l)), 'el registro no dice «✓ acepté el aviso de derechos de Flow (subida)»');
    chequeo(subidas.length === 1, 'drops ' + subidas.length + ' (1)');
    chequeo(ENVIOS.length === 2 && ENVIOS.every((e) => e.video && e.chips.length === 1 && e.chips[0] === 'up1'), 'envíos ' + ENVIOS.length + ' · chips ' + JSON.stringify(ENVIOS.map((e) => e.chips)));
    verdadOk();
    return dt + ' · envíos ' + ENVIOS.length;
  },
  // (0.7.2 hotfix H4) la foto del SUJETO (subirSujeto) con el cartel de NOVEDADES abierto desde antes (tapa el centro): «Empezar»
  // (clic real) ANTES de soltar y sube. Antes: el drop caía en el cartel y 90 s → «No aparece la imagen subida en el proyecto»
  // (0.7.2.13 BAJA 7) uno abierto ANTES de Empezar ahora se cierra al arrancar: éste sale cuando subirSujeto lee la foto (ya en la subida)
  async 'avisos-subida-novedades'() {
    const nov = cartelFalso({ titulo: 'Novedades de Flow', texto: 'Conocé lo nuevo de Flow. Ver todos los registros de cambios', boton: 'Empezar', tapa: true });
    let ab = false;
    FLOW.alLeer = (k) => { if (!ab && leyendoLaFoto(k)) { ab = true; nov.abrir(); } };
    const { subidas } = await prepararSubida(2);
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'frenado' || run().mano, 150e3, 'terminado');
    FLOW.alLeer = null;
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    chequeo(nov.abiertos === 1 && nov.cerrados === 1 && !nov.noReal && !nov.abierto(), 'cartel de novedades: ' + cartelTxt(nov));
    chequeo((store.log || []).some((l) => /✓ cerré el cartel de novedades de Flow \(subida\)/.test(l)), 'el registro no dice «✓ cerré el cartel de novedades de Flow (subida)»');
    chequeo(subidas.length === 1 && !subidas[0].tapa, 'drops ' + JSON.stringify(subidas.map((x) => x.tapa || 'ok')) + ' (1, sin tapar)');
    chequeo(ENVIOS.length === 2 && ENVIOS.every((x) => x.video && x.chips.length === 1 && x.chips[0] === 'up1'), 'envíos ' + ENVIOS.length + ' · chips ' + JSON.stringify(ENVIOS.map((x) => x.chips)));
    verdadOk();
    return cartelTxt(nov) + ' · envíos ' + ENVIOS.length;
  },
  // (0.7.2 hotfix H4) la foto del SUJETO con un cartel DESCONOCIDO al soltarla: la mano enseguida nombrándolo; cerrado → sube
  // (0.7.2 hotfix H4) el cartel desconocido sale A MITAD de la espera de subirSujeto (3 s después del drop): lo ve el chequeo de
  // adentro de esperar (el de antes de cada vuelta ya pasó; H1-M4 quedó verde porque el de derechos salía junto con el drop)
  async 'avisos-subida-desconocido'() {
    const des = cartelFalso({ titulo: 'Probá Escenas', texto: 'Ahora podés armar escenas con tus clips.', boton: 'Más tarde', tarde: 3000 });
    const { subidas } = await prepararSubida(2, des);
    await panel('empezar');
    await hasta(() => des.abiertos > 0, 60e3, 'el cartel desconocido abierto');
    const t0 = Date.now();
    await hasta(() => run().mano && estado() === 'espera', 25e3, 'la mano por el cartel desconocido');
    const tarde = Math.round((Date.now() - t0) / 1000);
    chequeo(tarde <= 15, 'la mano tardó ' + tarde + ' s (≤ 15)');
    chequeo(/^Flow muestra un cartel «Probá Escenas.*»: cerralo y tocá Seguir/.test(run().msg || ''), 'el pedido de mano dice «' + run().msg + '»');
    chequeo(!des.cerrados && !des.noReal && !des.tocados.length, 'tocó algo del cartel: ' + cartelTxt(des));
    await esperar(2000);   // (suites 0.7.2.12) Leandro tarda en cerrarlo: el vigía también lo ve (antes, a los ~100 ms, no llegaba)
    chequeo((store.log || []).some((l) => /· aviso de Flow: «Probá Escenas/.test(l)), '(precondición) el vigía no anotó el cartel mientras esperaba la mano');
    des.cerrarMano();
    const r = await panel('seguir');
    chequeo(r && r.ok, 'Seguir del panel: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado' || estado() === 'frenado' || (run().mano && !/cartel/.test(run().msg || '')), 150e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    chequeo(subidas.length === 1, 'drops ' + subidas.length + ' (1)');
    chequeo(ENVIOS.length === 2 && ENVIOS.every((x) => x.video && x.chips.length === 1 && x.chips[0] === 'up1'), 'envíos ' + ENVIOS.length + ' · chips ' + JSON.stringify(ENVIOS.map((x) => x.chips)));
    verdadOk();
    return cartelTxt(des) + ' · mano a los ' + tarde + ' s · envíos ' + ENVIOS.length;
  },
  async 'avisos-subida-pagina'() {   // H12 (la mitad del gate): la pestaña cambia de URL justo al leer la foto → frena y NO suelta la foto
    const { subidas } = await prepararSubida(2);
    let hecho = false;
    FLOW.alLeer = (k) => { if (!hecho && leyendoLaFoto(k)) { hecho = true; W.history.pushState({}, '', '/project/0d6f1a52-9c54-4e0e-8c4e-1b3c2a9f7e10'); NOTAS.push(seg() + ' CAMBIÓ LA URL'); } };
    await panel('empezar');
    await hasta(() => hecho, 30e3, 'URL cambiada al leer la foto');
    if (!hecho) return '';
    await hasta(() => estado() === 'frenado', 15e3, 'frenada por el cambio de página');
    await esperar(2500);
    chequeo(/Cambió la página/.test(run().msg || ''), 'el freno no dijo «Cambió la página»: ' + run().msg);
    chequeo(subidas.length === 0, 'la foto se SUBIÓ a Flow tras cambiar de página (' + subidas.length + ' drop)');
    chequeo(ENVIOS.length === 0, 'mandó ' + ENVIOS.length + ' envío(s) tras cambiar de página');
    return 'drops ' + subidas.length + ' · envíos ' + ENVIOS.length + ' · ' + String(run().msg || '').slice(0, 50);
  },
};

(async () => {
  let resumen = '';
  try {
    if (!E[MODO]) throw new Error('escenario desconocido: ' + MODO);
    CF = require(EXT + 'comun.js');
    store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0] };
    const soloListas = MODO === 'avisos-listas';   // sólo mira las listas: sin worker ni pestaña
    if (!soloListas) { arrancarSW(); nuevaInstancia(); await esperar(400); }
    resumen = await E[MODO]();
    if (!soloListas) chequeo(!NOTAS.some((x) => /NO REAL/.test(x)), 'clic no real');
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
