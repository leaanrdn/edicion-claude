// ---------------- escenarios v2j/v2k (27-10, cola-flow-v2k): «Cola Flow v2» 0.5.0 — la GENERACIÓN la opera Claude (Leandro
// 27-10 ~13:40): el PUENTE sigue tras una recarga, un cambio de página o un error nuevo; NO con desafío ni con costo · el
// «límite de uso» de Flow = IMPEDIMENTO TEMPORAL (toast o tarjetas de ERROR: espera, reenvía por la caja, espacia) · v2k:
// un límite POR TIPO (el de las imágenes no frena los videos de lo ya elegido, otro modelo) · `elegir --de-leandro`.
// Datos reales 27-10: 13:14 CocinaFrasco ×3 toast «Has alcanzado tu límite de uso…» y las 3 salieron · 13:44 P02 toast, OK ·
// 13:46/13:56 P04 ×3 las 3 tarjetas en ERROR «… No se te ha cobrado por esta generación» · desde 13:46 NINGUNA imagen pasa.
// Misma forma que escenarios_v2g.js sobre el MISMO arnés (arnes_v2c.js). Se corren con maqueta_v2j.js. FALLA = hallazgo abierto.
// (0.7.2 T5, BRIEF-072 §2.5) se fue la máquina LIM (espera por reloj, prueba, ritmo, tope de la espera): el «límite de uso» CON algo
// nuestro en curso es un CUPO (grupo «cupos»), SIN nada nuestro en curso es la máquina BLOQUEO (T3: 3 cortos + 3 enfriadas con una
// sonda cada uno → pausa sólo panel; el arnés: cortos 1 s, enfriadas 2 s) y un aviso de límite solo, con las tarjetas saliendo, no
// hace NADA. Los escenarios v2j-limite-* / v2j-ritmo / v2k-* de abajo prueban ESO con los mismos datos del 27-10
Object.assign(V2J, { limite_nada_s: 4, recordatorio_generando_s: 4, vistazo_frenado_s: 1 });
const LIM_TXT = 'Has alcanzado tu límite de uso. Inténtalo de nuevo más tarde.';
const LIM_TARJ = 'Error Has alcanzado tu límite de uso. Inténtalo de nuevo más tarde. No se te ha cobrado por esta generación.';
const DESAFIO = 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.';
const logTiene = (re) => (store.log || []).some((l) => re.test(l));
const sinFrenoCuenta = (que) => chequeo(!store.frenoCuenta && !AVISOS.some((x) => x.id === 'colaflow-cuenta'), que + ': FRENO DE CUENTA por un límite: ' + JSON.stringify(store.frenoCuenta || null).slice(0, 200));
const archivosOk = () => {   // verdadOk SIN la cuenta de reenvíos (acá el reenvío del límite es lo esperado)
  const porV = new Map(items().map((i) => [i.prompt_video, i.id]));
  const porI = new Map(items().map((i) => [i.prompt_imagen, i.id]));
  for (const b of BAJADO) {
    const id = (/([^/]+?)__v\d+\.\w+$/.exec(b.final) || [0, '?'])[1];
    const de = b.verdad && (b.verdad.video ? porV.get(b.verdad.prompt) : porI.get(b.verdad.prompt));
    chequeo(de === id, `ARCHIVO EQUIVOCADO ${b.final} es de ${de}`);
  }
};
const finBien = (que) => {
  chequeo(logTiene(/✓ TERMINÓ BIEN/), que + ': sin «✓ TERMINÓ BIEN» en el registro');
  chequeo(/✓ LISTA TERMINADA BIEN/.test(run().msg || '') && logTiene(/✓ LISTA TERMINADA BIEN/), que + ': la lista no terminó BIEN: ' + String(run().msg || '').slice(0, 200));
};
const imagenes = () => ENVIOS.filter((e) => !e.video);
const videos = () => ENVIOS.filter((e) => e.video);
let toast = null;   // el aviso de límite de Flow (toast SIN role, como el real)
const ponerToast = () => { if (toast && toast.el.isConnected) toast.el.remove(); toast = aviso('', LIM_TXT); return toast; };
const sacarToast = () => { if (toast && toast.el.isConnected) toast.el.remove(); };
// (0.7.2 T5) lo que se ve en el storage cada 100 ms: los estados de la corrida, el 1.er run.bloqueo, el 1.er run.cupos, el
// reintentos_limite más alto de cada ítem y los textos de cada «espera»
function vigiaLim() {
  const o = { estados: new Set(), bloqueo: null, cupos: null, reint: {}, esperas: new Set() };
  const iv = setInterval(() => {
    const r = run();
    o.estados.add(r.estado);
    if (r.estado === 'espera') o.esperas.add(String(r.msg || '').slice(0, 120));
    if (r.bloqueo && !o.bloqueo) o.bloqueo = { ...r.bloqueo, ms: Date.now() };
    if (r.cupos && !o.cupos) o.cupos = { ...r.cupos, msg: String(r.msg || ''), ms: Date.now() };
    for (const [id, p] of Object.entries(store.prog || {})) if (p && p.reintentos_limite > (o.reint[id] || 0)) o.reint[id] = p.reintentos_limite;
  }, 100);
  o.parar = () => clearInterval(iv);
  return o;
}
const LOGS = () => (store.log || []).map((l) => String(l).replace(/^\d\d:\d\d:\d\d /, ''));   // sin la hora del renglón
// (0.7.2 T5) las únicas «espera» permitidas son la del BLOQUEO (T3: su corto / enfriada, «⏳ Flow dice «…» en <cuenta> …») y la de
// una elección («Esperan tu elección: …», la del corazón de la maqueta): ninguna espera por reloj de otra clase (el LIM de 0.7.1)
function soloEsperaBloq(v, que) {
  const otras = [...v.esperas].filter((x) => !/^Esperan tu elección: /.test(x) && !/^⏳ Flow dice «.+» en \S+ /.test(x));
  chequeo(!otras.length, que + ': esperó por reloj fuera del bloqueo (estado «espera»): ' + JSON.stringify(otras).slice(0, 400));
}
// (0.7.2 T5) UNA cuenta (la de la página): tras los 3 cortos del límite, el bloqueo ROTA si hay otra cuenta configurada con saldo
// (T3 b) y en esta Flow de una sola cuenta eso termina en «Sin créditos en ninguna cuenta». Con una, enfría acá (3 + 3 → pausa)
const unaCuenta = () => CF.ajustarCfg(S, { cuentas: ['leannnroldan@gmail.com'] });
const cuposLog = () => LOGS().filter((l) => /^▦ cupos: /.test(l));
const cuposDe = () => ((store.cuentas || {})['leannnroldan@gmail.com'] || {}).cupos || {};
// el aviso de límite solo (las tarjetas salen igual) no hizo NADA: ni bloqueo, ni cupos, ni espera, ni ritmo, ni reenvío
function sinNadaLim(v, que) {
  chequeo(!v.bloqueo && !v.cupos && !['espera', 'pausa', 'frenado'].some((e) => v.estados.has(e)), que + ': la corrida se frenó por el aviso (estados ' + [...v.estados].join(',') + ' · bloqueo ' + JSON.stringify(v.bloqueo) + ' · cupos ' + JSON.stringify(v.cupos) + ')');
  chequeo(!cuposLog().length && !Object.keys(cuposDe()).length, que + ': aprendió un cupo: ' + JSON.stringify(cuposLog()));
  const raros = LOGS().filter((l) => /^⏳|^⚠ Flow avisa|SONDA|vuelve a la cola|espacio los envíos|ritmo normal|no salió nada/.test(l));
  chequeo(!raros.length, que + ': el registro reaccionó al aviso: ' + raros.join(' | ').slice(0, 400));
  chequeo(!Object.keys(v.reint).length, que + ': sumó al tope por ítem: ' + JSON.stringify(v.reint));
}
async function cargarSinElegir(n) {   // b-roll SIN «favorito» automático: la elección la hace la prueba (elegir del puente)
  await CF.cargarPegado(S, { tipo: 'broll', texto: BR.slice(0, n).join('\n\n') });
  await CF.ajustarCfg(S, { a_la_vez: 3 });
}

const E = {
  // ---- el PUENTE (Claude) opera la generación
  async 'v2j-puente-tras-recarga'() {   // F5 con la corrida viva → pausa (cortada, SIN sólo-panel) → el puente sigue y termina
    await cargar({ ugc: 3, aLaVez: 1 });   // (con 2+ en vuelo, tras el F5 las tarjetas pierden su envío → ambiguo: otro tema)
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 30e3, '1 envío');
    await esperar(800);
    await recargar();
    await hasta(() => estado() === 'pausa', 8e3, 'pausa tras recargar');
    chequeo(!run().soloPanel, 'soloPanel tras recargar: ' + JSON.stringify(run().soloPanel));
    const f = await SW.actual.ctx.foto();
    chequeo(!f.solo_panel && !f.freno_cuenta, '/estado con solo_panel/freno tras recargar: ' + JSON.stringify([f.solo_panel, f.freno_cuenta]));
    const r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del PUENTE tras recargar: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    verdadOk();
    finBien('tras recargar');
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  },
  async 'v2j-puente-cambio-pagina'() {   // la pestaña se va a otra ruta → frena SIN sólo-panel; al volver, el puente sigue
    await cargar({ ugc: 3 });
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 30e3, '1 envío');
    await esperar(1200);
    const url0 = W.location.pathname;
    W.history.pushState({}, '', url0 + '/edit');
    await hasta(() => estado() === 'frenado', 15e3, 'frenada por el cambio de página');
    chequeo(/Cambió la página/.test(run().msg || ''), 'msg: ' + run().msg);
    chequeo(!run().soloPanel, 'soloPanel tras el cambio de página: ' + JSON.stringify(run().soloPanel));
    W.history.pushState({}, '', url0);   // vuelve al proyecto
    await esperar(800);
    const r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del PUENTE al volver al proyecto: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · seguir del puente ' + JSON.stringify(r).slice(0, 80);
  },
  async 'v2j-puente-error-desconocido'() {   // una ventana de Flow que nadie conoce → pausa normal: el puente la levanta
    await cargar({ ugc: 3 });
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 30e3, '1 envío');
    // (0.6.1 F3) sin «mañana»: es raíz de cuenta_sospecha («vuelve mañana» = cuota) y ahora un modal con raíces de cuenta es SÓLO PANEL
    const a = aviso('dialog', '', { attrs: { 'aria-modal': 'true' }, html: '<h2>Mantenimiento</h2><p>Flow se reinicia a las 3 AM.</p><button>Entendido</button>' });
    await hasta(() => estado() === 'pausa', 15e3, 'pausa por el error desconocido');
    chequeo(!run().soloPanel && !store.frenoCuenta, 'el error desconocido quedó sólo-panel / freno: ' + JSON.stringify([run().soloPanel, store.frenoCuenta]));
    const n0 = ENVIOS.length;
    await esperar(2000);
    chequeo(ENVIOS.length === n0, 'mandó con la pausa puesta');
    a.el.remove();
    const r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del PUENTE tras el error desconocido: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    verdadOk();
    return 'envíos ' + ENVIOS.length;
  },
  // (0.6.1 F3, R3) una ventana MODAL cuyo texto suena a cuenta (verificación, restringido, «human»…) con una frase que ninguna lista sabe
  // = 'aviso que suena a cuenta' = pausa SÓLO PANEL (el puente no sigue). Antes: 'ventana de Flow' → el puente seguía con el modal puesto.
  async 'v2j-puente-modal-cuenta'() {
    await cargar({ ugc: 3 });
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 30e3, '1 envío');
    const a = aviso('dialog', '', { attrs: { 'aria-modal': 'true' }, html: '<h2>Un paso más</h2><p>Tu acceso a Flow fue limitado temporalmente.</p><button>Continuar</button>' });   // (frase que NINGUNA lista conoce; sí 2 raíces de cuenta_sospecha: acceso, limitad)
    await hasta(() => estado() === 'pausa', 15e3, 'pausa por el modal que suena a cuenta');
    chequeo(!!run().soloPanel && !store.frenoCuenta, 'el modal con palabras de cuenta tiene que quedar SÓLO PANEL (sin freno de cuenta): ' + JSON.stringify([run().soloPanel, store.frenoCuenta]));
    const n0 = ENVIOS.length;
    const r = await puente('seguir');
    chequeo(r && !r.ok && /Leandro/.test(r.error || ''), 'el PUENTE siguió con un modal de verificación puesto: ' + JSON.stringify(r));
    await esperar(2000);
    chequeo(ENVIOS.length === n0, 'mandó con la pausa puesta');
    a.el.remove();
    const rp = await panel('seguir');
    chequeo(rp && rp.ok, 'Seguir del PANEL: ' + JSON.stringify(rp));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · puente rechazado';
  },
  async 'v2j-puente-modal-y-cuenta'() {   // en el MISMO vistazo: un modal sin palabras de cuenta («Mantenimiento») + un aviso que suena a cuenta → gana el de cuenta (sólo panel)
    await cargar({ ugc: 3 });
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 30e3, '1 envío');
    const m = aviso('dialog', '', { attrs: { 'aria-modal': 'true' }, html: '<h2>Mantenimiento</h2><p>Flow se reinicia a las 3 AM.</p><button>Entendido</button>' });
    const c = aviso('status', 'Tu acceso a Flow fue limitado temporalmente.');
    await hasta(() => estado() === 'pausa', 15e3, 'pausa');
    chequeo(!!run().soloPanel && !store.frenoCuenta, 'un aviso de cuenta junto a un modal desconocido tiene que quedar SÓLO PANEL: ' + JSON.stringify([run().soloPanel, store.frenoCuenta]));
    const r = await puente('seguir');
    chequeo(r && !r.ok && /Leandro/.test(r.error || ''), 'el PUENTE siguió: ' + JSON.stringify(r));
    m.el.remove();
    c.el.remove();
    const rp = await panel('seguir');
    chequeo(rp && rp.ok, 'Seguir del PANEL: ' + JSON.stringify(rp));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    verdadOk();
    return 'envíos ' + ENVIOS.length;
  },
  async 'v2j-puente-desafio'() {   // desafío de Google → FRENO DE CUENTA: el puente NO sigue ni empieza (sólo Leandro, panel)
    await cargar({ ugc: 2 });
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 30e3, '1 envío');
    const a = aviso('status', DESAFIO);
    await frenoDeCuenta(a, 'desafío');
    const rr = await puente('reintentar', { fallados: true });
    await esperar(1500);
    quietoTras(a, 'desafío (tras reintentar del puente: ' + JSON.stringify(rr).slice(0, 60) + ')');
    await seguirPanelHastaFin(a, 'desafío', 150e3);
    verdadOk();
    return 'envíos ' + ENVIOS.length;
  },
  // (revisión, bajo 10) en 0311 (es-419) el costo vive DENTRO del panel de ajustes: con el panel cerrado (y tiene que estarlo
  // para clicar «Iniciar generación») no se ve. Lo que cambia entre la lectura del panel y el clic, es-419 no lo puede ver: ahí
  // la cuenta cobra 20 DESDE el arranque (FLOW.extraCosto) y la cola es de imágenes (sólo 0; un video vuelve a elegir, T8)
  async 'v2j-puente-costo'() {   // costo ≠ 0 justo antes del clic → FRENO DE CUENTA sin clic: el puente NO sigue
    if (L.nueva) {
      await cargar({ broll: 2 });
      FLOW.extraCosto = 20;
      await panel('empezar');
      await hasta(() => estado() === 'frenado' && store.frenoCuenta, 40e3, 'freno por el costo');
      const fc = store.frenoCuenta || {};
      chequeo(fc.texto === '20 créditos', 'frenoCuenta.texto = «' + fc.texto + '» (esperaba «20 créditos»)');
    } else {
      await cargar({ ugc: 2 });
      const b = $('[aria-label="Iniciar generación"]');
      let tocado = false;
      b.addEventListener('mousemove', (e) => { if (!e.__cdp || tocado) return; tocado = true; $('#costo').textContent = 'La generación consumirá 20 puntos'; });
      await panel('empezar');
      await hasta(() => tocado, 40e3, 'costo cambiado');
      await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, 'freno por el costo');
    }
    await esperar(1000);
    chequeo(ENVIOS.length === 0, 'el clic salió con costo 20: envíos ' + ENVIOS.length);
    for (const acc of ['seguir', 'empezar']) {
      const r = await puente(acc);
      chequeo(r && !r.ok && /Leandro/.test(r.error || ''), 'el PUENTE pudo ' + acc + ' con costo 20: ' + JSON.stringify(r));
    }
    await esperar(1500);
    chequeo(ENVIOS.length === 0, 'envíos tras el puente: ' + ENVIOS.length);
    if (L.nueva) { FLOW.extraCosto = 0; costoTxt(0); }   // la página redibuja el costo (sin ct sólo lo hace al tocar un radio)
    else $('#costo').textContent = 'La generación consumirá 0 puntos';
    await seguirPanelHastaFin(null, 'costo', 120e3);
    verdadOk();
    return 'costo 20 → 0 envíos · puente rechazado ×2 · panel sigue · ' + ENVIOS.length + ' envíos';
  },
  // ---- (0.7.2 T5) el LÍMITE de Flow: cupos o bloqueo, nunca una espera por reloj
  async 'v2j-limite-con-tarjetas'() {   // 13:14: el toast aparece con el clic Y sus tarjetas igual → NO pasa nada (ni bloqueo, ni cupos, ni espera): la 2.ª imagen sale con el toast a la vista
    await cargar({ broll: 2 });
    let quitado = null;
    FLOW.alEnviar = (g) => (g === 1 ? { alClic: () => { ponerToast(); setTimeout(() => { sacarToast(); quitado = { t: Date.now(), imgs: imagenes().length }; }, 12000); } } : null);
    const v = vigiaLim();
    await panel('empezar');
    await hasta(() => quitado, 40e3, 'Flow sacó el toast');
    chequeo(quitado && quitado.imgs === 2, 'con el toast a la vista no salió la 2.ª imagen: ' + (quitado && quitado.imgs));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    v.parar();
    sinNadaLim(v, '13:14');
    sinFrenoCuenta('13:14 (fin)');
    verdadOk();
    finBien('13:14');
    return 'imágenes con el toast ' + (quitado && quitado.imgs) + ' · envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  },
  async 'v2j-limite-sin-tarjetas'() {   // el clic + toast y NO aparece nada → «no salió nada» SIN nada nuestro en curso → BLOQUEO (no cupos): vuelve a la cola sin sumar al tope por ítem, la sonda del 1.er corto sale bien y destraba → 2 envíos (nunca 3)
    await cargar({ broll: 1 });
    FLOW.alEnviar = (g) => (g === 1 ? { marcadores: 'no', alClic: () => { ponerToast(); setTimeout(sacarToast, 5000); } } : null);
    const v = vigiaLim();
    await panel('empezar');
    await hasta(() => logTiene(/👁 .*no salió nada/), 40e3, '«👁 no salió nada»');
    sinFrenoCuenta('sin tarjetas');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    v.parar();
    const it = items()[0];
    chequeo(v.bloqueo && v.bloqueo.clase === 'limite' && v.bloqueo.tipo === 'imagen', 'run.bloqueo (esperaba el límite de las imágenes): ' + JSON.stringify(v.bloqueo));
    chequeo(LOGS().some((l) => /^⏳ Flow dice «.+» en leannnroldan \(las imágenes\) y no hay nada nuestro en curso: no mando las imágenes ahí; reintento 1 de 3 a las \d\d:\d\d/.test(l)), 'sin el golpe del bloqueo: ' + LOGS().slice(-12).join(' | ').slice(0, 900));
    chequeo(LOGS().some((l) => /^✓ se destrabó .+ en leannnroldan a las \d\d:\d\d: /.test(l)), 'sin «✓ se destrabó …»: ' + LOGS().filter((l) => /destrab/.test(l)).join(' | '));
    chequeo(!v.cupos && !cuposLog().length, 'aprendió un cupo sin nada en curso: ' + JSON.stringify(cuposLog()));
    chequeo(!v.reint[it.id], 'el bloqueo sumó al tope por ítem (reintentos_limite ' + v.reint[it.id] + ')');
    soloEsperaBloq(v, 'el límite');
    chequeo(envDe(it) === 2, 'la imagen salió ' + envDe(it) + ' veces (2: la del límite + la sonda)');
    chequeo(envDe(it, true) === 1, 'el video salió ' + envDe(it, true) + ' veces');
    archivosOk();
    finBien('sin tarjetas');
    return 'imagen ×' + envDe(it) + ' · video ×' + envDe(it, true) + ' · bloqueo ' + (v.bloqueo ? v.bloqueo.clase + '/' + v.bloqueo.tipo : '-');
  },
  async 'v2j-limite-tarjetas-error'() {   // 13:46: las 3 tarjetas en ERROR «límite… No se te ha cobrado» con NADA nuestro en curso → BLOQUEO, NO rechazo (ni 3 de 5): la sonda reenvía por la caja y destraba; las 3 tarjetas de error quedan
    await cargar({ broll: 2 });
    FLOW.alEnviar = (g) => (g === 1 ? { rechazo: LIM_TARJ, dura: 1500 } : null);
    const v = vigiaLim();
    await panel('empezar');
    await hasta(() => v.bloqueo, 40e3, 'el bloqueo del límite');
    sinFrenoCuenta('13:46');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    v.parar();
    chequeo(v.bloqueo && v.bloqueo.clase === 'limite' && v.bloqueo.tipo === 'imagen', 'run.bloqueo (esperaba el límite de las imágenes): ' + JSON.stringify(v.bloqueo));
    chequeo(!logTiene(/RECHAZO/), 'lo contó como RECHAZO');
    chequeo(!(run().ventana || []).some((x) => x.rechazo), 'cuenta para «3 rechazos de 5»: ' + JSON.stringify(run().ventana).slice(0, 200));
    chequeo(!v.cupos && !cuposLog().length, 'aprendió un cupo sin nada en curso: ' + JSON.stringify(cuposLog()));
    const [i1, i2] = items();
    chequeo(envDe(i1) === 2 && envDe(i2) === 1, 'envíos de imagen: ' + envDe(i1) + ' / ' + envDe(i2) + ' (2 / 1: la sonda es SÓLO el rechazado)');
    const errores = [...d.querySelectorAll('#grilla > .tile')].filter((t) => /No se te ha cobrado/.test(t.textContent)).length;
    chequeo(errores === 3, 'tarjetas de error en la grilla: ' + errores + ' (3: quedan, nunca se borran)');
    chequeo(!CLICS.some((c) => /eliminar|borrar|delete|reintentar|retry/i.test(c.que)), 'tocó ↻ o la basura: ' + CLICS.map((c) => c.que).filter((q) => /elimin|borr|retry|reint/i.test(q)).join(','));
    archivosOk();
    finBien('13:46');
    return 'img ' + envDe(i1) + '/' + envDe(i2) + ' · tarjetas de error ' + errores;
  },
  async 'v2j-limite-no-se-va'() {   // el toast vuelve en CADA envío y no sale nada: BLOQUEO → 3 cortos + 3 enfriadas (una sonda cada uno) → pausa SÓLO PANEL (el Seguir del puente se rechaza); con Flow ya bien, el Seguir del panel termina
    await cargar({ broll: 1 });
    await unaCuenta();
    FLOW.alEnviar = (g, info) => (!info.video ? { marcadores: 'no', alClic: () => ponerToast() } : null);
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && run().soloPanel, 200e3, 'la pausa final del bloqueo (sólo panel)');
    chequeo(/^Flow sigue con «.+» en .+ tras 3 reintentos y 3 enfriadas \(~\d+ s\)\. Mirá Flow y tocá Seguir$/.test(run().msg || ''), 'msg de la pausa: ' + run().msg);
    chequeo(!store.frenoCuenta, 'la pausa del bloqueo es un freno de cuenta: ' + JSON.stringify(store.frenoCuenta || null).slice(0, 200));
    const nImg = imagenes().length;
    chequeo(nImg === 7, 'intentos de la imagen: ' + nImg + ' (7: 1 + 3 cortos + 3 enfriadas)');
    FLOW.alEnviar = null;
    sacarToast();
    const r0 = await puente('seguir');
    chequeo(r0 && r0.ok === false, 'el Seguir del PUENTE en la pausa del bloqueo no se rechazó: ' + JSON.stringify(r0));
    await esperar(1500);
    chequeo(imagenes().length === nImg, 'mandó con el Seguir del puente rechazado: ' + (imagenes().length - nImg));
    const r = await panel('seguir');
    chequeo(r && r.ok, 'Seguir del PANEL tras el bloqueo: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    sinFrenoCuenta('no se va');
    archivosOk();
    finBien('no se va');
    return 'intentos antes de la pausa ' + nImg + ' · total imágenes ' + imagenes().length;
  },
  async 'v2j-ritmo'() {   // (0.7.2 T5) SIN ritmo: tras un toast de límite con las tarjetas saliendo, las otras imágenes salen al paso normal (nada de «espacio los envíos»)
    await cargar({ broll: 3 });
    FLOW.alEnviar = (g) => (g === 1 ? { alClic: () => { ponerToast(); setTimeout(sacarToast, 800); } } : null);
    const v = vigiaLim();
    await panel('empezar');
    await hasta(() => imagenes().length >= 3, 90e3, '3 imágenes');
    const t = imagenes().map((e) => parseFloat(e.t));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    v.parar();
    sinNadaLim(v, 'ritmo');
    verdadOk();
    finBien('ritmo');
    return 'imágenes a ' + t.map((x) => x.toFixed(1)).join(' / ') + ' s';
  },
  // ---- (v2k) un límite POR TIPO · (0.7.2 T5) los cupos son por cuenta Y tipo: con las imágenes trabadas, los videos de lo ya
  // elegido SALEN (antes, G1: el freno era total y esperaban); la imagen trabada termina en el bloqueo (o PARADO por su tope)
  async 'v2k-videos-siguen'() {   // desde 13:46 NINGUNA imagen pasa: los videos de las 2 ya elegidas salen igual; la 3.ª imagen termina en la pausa del bloqueo / PARADO; con Flow bien, el Seguir del panel / reintentar manda todo
    await cargar({ broll: 3 });
    await unaCuenta();
    const [i1, i2, i3] = items();
    FLOW.alEnviar = (g, info) => (!info.video && info.prompt === i3.prompt_imagen ? { rechazo: LIM_TARJ, dura: 800 } : null);
    const v = vigiaLim();
    await panel('empezar');
    const fin = () => (estado() === 'pausa' && run().soloPanel) || prog(i3.id).estado === 'error' || estado() === 'terminado';
    await hasta(() => (envDe(i1, true) === 1 && envDe(i2, true) === 1) || fin(), 120e3, 'los videos de las 2 elegidas');
    chequeo(envDe(i1, true) === 1 && envDe(i2, true) === 1, 'los videos de las elegidas no salieron con las imágenes trabadas: ' + envDe(i1, true) + '/' + envDe(i2, true) + ' · ' + estado());
    chequeo(!(prog(i3.id).g_img || {}).completo, '(la prueba no prueba nada) la 3.ª imagen ya había salido');
    await hasta(fin, 200e3, 'la pausa del bloqueo (sólo panel) o la 3.ª PARADA');
    v.parar();
    soloEsperaBloq(v, 'el límite');
    chequeo(!Object.keys(cuposDe()).some((k) => k === 'video'), 'aprendió un cupo de VIDEOS por las imágenes: ' + JSON.stringify(cuposDe()));
    chequeo(!LOGS().some((l) => /\(los videos\) y no hay (nada nuestro|ningún video nuestro) en curso/.test(l)), 'abrió un bloqueo de VIDEOS');   // (revisión M1) con o sin imágenes en curso
    sinFrenoCuenta('videos siguen');
    chequeo(envDe(i3) >= 2, 'la imagen trabada no se volvió a probar: ' + envDe(i3));
    const como = prog(i3.id).estado === 'error' ? 'parado' : estado() === 'pausa' ? 'bloqueo' : estado();
    FLOW.alEnviar = null;
    if (como === 'parado') {
      const r = await puente('reintentar', { items: [i3.id] });
      chequeo(r && r.ok, 'reintentar del parado: ' + JSON.stringify(r).slice(0, 200));
      await hasta(() => estado() !== 'corriendo', 30e3, 'la corrida se cerró');
      await panel('empezar');
    } else if (como === 'bloqueo') {
      const r = await panel('seguir');
      chequeo(r && r.ok, 'Seguir del PANEL tras el bloqueo: ' + JSON.stringify(r));
    }
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(envDe(i1, true) === 1 && envDe(i2, true) === 1 && envDe(i3, true) === 1, 'videos: ' + [i1, i2, i3].map((i) => envDe(i, true)).join('/'));
    archivosOk();
    finBien('videos siguen');
    return 'imagen 3 ×' + envDe(i3) + ' (' + como + ') · cupos ' + JSON.stringify(cuposLog().map((l) => l.slice(28, 80))) + ' · videos ' + videos().length;
  },
  async 'v2k-toast-imagen-video-sale'() {   // el toast de una IMAGEN sigue a la vista y su envío no saca nada (con la 1.ª imagen en curso → cupo de imágenes): el video de la ya elegida sale igual, con el toast a la vista, sin cupo ni bloqueo de VIDEOS
    await cargar({ broll: 2 });
    let tToast = 0;
    FLOW.alEnviar = (g, info) => (!info.video && g === 2 ? { marcadores: 'no', alClic: () => { tToast = parseFloat(seg()); ponerToast(); } } : null);
    const v = vigiaLim();
    await panel('empezar');
    await hasta(() => toast && toast.el.isConnected && logTiene(/👁 .*no salió nada/), 40e3, 'toast de la 2.ª imagen + «no salió nada»');
    await hasta(() => videos().length >= 1, 90e3, 'el video de la 1.ª sale con el toast a la vista');
    chequeo(toast.el.isConnected, 'el toast ya no estaba (la prueba no prueba nada)');
    const vk = cuposDe();
    chequeo(!vk.video && !v.estados.has('espera') && !(v.bloqueo && v.bloqueo.tipo === 'video'), 'el toast de la imagen trabó los VIDEOS: cupos ' + JSON.stringify(vk) + ' · bloqueo ' + JSON.stringify(v.bloqueo) + ' · estados ' + [...v.estados].join(','));
    await hasta(() => prog(items()[0].id).vid_bajado, 60e3, 'video 1 bajado');
    FLOW.alEnviar = null;
    sacarToast();
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    v.parar();
    const i2 = items()[1];
    chequeo(envDe(i2) === 2, 'la 2.ª imagen salió ' + envDe(i2) + ' veces (2: la que no sacó nada + el reenvío)');
    sinFrenoCuenta('toast imagen');
    archivosOk();
    finBien('toast imagen');
    return 'video a ' + (parseFloat(videos()[0].t) - tToast).toFixed(1) + ' s del toast · ' + (v.cupos ? 'cupos ' + v.cupos.k + ' ' + v.cupos.tope : v.bloqueo ? 'bloqueo ' + v.bloqueo.tipo : 'nada') + ' · imágenes ' + imagenes().length + ' · videos ' + videos().length;
  },
  // ---- `elegir --de-leandro`
  async 'v2j-elegir-de-leandro'() {   // «Claude elige» APAGADO: `elegir` pelado → no; con de_leandro → sí, y el registro dice «Leandro, por chat»
    // (0.6.1 F3, R1) y la PROCEDENCIA queda durable: --de-leandro lo declara Claude (nadie lo verifica) → prog.elegida.como lo dice y
    // NO es 'panel' (el número que tocó Leandro); el número del panel sigue siendo 'panel'. Va por la foto (estado) y el manifiesto.
    await cargarSinElegir(2);
    await panel('empezar');
    const [id, id2] = items().map((i) => i.id);
    await hasta(() => store.opciones && (store.opciones.items || []).some((o) => o.id === id), 60e3, 'espera la elección');
    let r = await puente('elegir', { item: id, n: 2 });
    chequeo(r && !r.ok && /Claude elige/.test(r.error || ''), 'elegir pelado con «Claude elige» apagado: ' + JSON.stringify(r));
    r = await puente('elegir', { item: id, n: 2, de_leandro: true });
    chequeo(r && r.ok, 'elegir --de-leandro: ' + JSON.stringify(r));
    await hasta(() => logTiene(/Elegida \(Leandro, por chat\)/), 30e3, 'registro «Elegida (Leandro, por chat)»');
    await hasta(() => store.opciones && (store.opciones.items || []).some((o) => o.id === id2), 60e3, 'espera la elección 2');
    r = await panel('elegir', { item: id2, n: 1 });
    chequeo(r && r.ok, 'elegir del panel: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(videos().length === 2, 'videos ' + videos().length);
    const c1 = (prog(id).elegida || {}).como || '';
    const c2 = (prog(id2).elegida || {}).como || '';
    chequeo(/chat/.test(c1) && /Claude/.test(c1) && c1 !== 'panel', 'prog.elegida.como de un --de-leandro: «' + c1 + '» (tiene que decir que lo declaró Claude, no «panel»)');
    chequeo(c2 === 'panel', 'prog.elegida.como del número del panel: «' + c2 + '» (panel)');
    chequeo(logTiene(/Elegida \(Leandro, por chat\).*declarada por Claude/), 'el registro no dice «declarada por Claude»: ' + (store.log || []).filter((l) => /Elegida/.test(l)).join(' | '));
    const f = await SW.actual.ctx.foto();
    const fe = (id3) => ((f.items || []).find((i) => i.id === id3) || {}).elegida || {};
    chequeo(/chat/.test(fe(id).como || '') && fe(id2).como === 'panel', 'foto.items[].elegida.como: ' + JSON.stringify([fe(id), fe(id2)]));
    verdadOk();
    return (store.log || []).find((l) => /Elegida \(Leandro/.test(l)) || '?';
  },
  // ---- (27-10 v2m) DUDOSO resuelto desde el PUENTE: alternar = saltear · reintentar = reenviar SÓLO si la mirada dice «no salió nada»
  async 'v2m-dudoso-alternar'() {   // A (imagen) dudoso que nunca llega + B (video) frenado → `alternar A` del puente = saltear; B sale; un 2.º alternar NO lo reenvía
    const [A, B] = await dudosoEnEspera('nunca', true);
    const r = await puente('alternar', { item: A.id });
    chequeo(r && r.ok && r.estado === 'saltear', 'alternar del puente sobre el dudoso: ' + JSON.stringify(r));
    await hasta(() => logTiene(new RegExp('Dudoso ' + A.id + ' salteado \\(Claude, puente\\)')), 15e3, 'registro «Dudoso A salteado (Claude, puente)»');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    chequeo(envDe(A, false) === 1 && envDe(B, true) === 1 && BAJADO.length === 3, 'tras saltear A: A ×' + envDe(A, false) + ' · B ×' + envDe(B, true) + ' · bajados ' + BAJADO.length);
    chequeo(['saltear', 'salteado'].includes(prog(A.id).estado) && prog(A.id).exDudoso && prog(B.id).estado === 'hecho', 'A ' + prog(A.id).estado + ' (exDudoso ' + !!prog(A.id).exDudoso + ') · B ' + prog(B.id).estado);
    const r2 = await puente('alternar', { item: A.id });   // el 2.º toque del puente (salteado → pendiente = REENVÍO) sin mirar Flow: NO
    chequeo(r2 && !r2.ok && /fue DUDOSO/.test(r2.error || '') && ['saltear', 'salteado'].includes(prog(A.id).estado), '2.º alternar del puente sobre el ex dudoso: ' + JSON.stringify(r2) + ' · A ' + prog(A.id).estado);
    const r4 = await puente('reintentar', { items: [A.id], mirados: [A.id] });   // «mirados» en el cuerpo no vale: la pestaña mira; sin RELOJ, < 60 s → «no sé»
    chequeo(r4 && !r4.ok && !['pendiente', undefined].includes(prog(A.id).estado), 'reintentar del puente con «mirados» en el cuerpo: ' + JSON.stringify(r4).slice(0, 300) + ' · A ' + prog(A.id).estado);
    await esperar(1500);
    chequeo(envDe(A, false) === 1, 'A se reenvió sin la mirada: ×' + envDe(A, false));
    archivosOk();
    return 'A ' + prog(A.id).estado + ' · 2.º alternar ' + (r2 && r2.ok) + ' · ' + String((r4 && r4.error) || '').slice(0, 90);
  },
  async 'v2m-dudoso-reintentar-nada'() {   // A dudoso, corrida en «espera»: `reintentar A` antes de 60 s = «no sé» (rechazo); pasado 1 min sin tarjetas = «no salió nada» → reenvío (una vez) y termina bien
    const [A, B] = await dudosoEnEspera('nunca', false);
    let r = await puente('reintentar', { items: [A.id] });
    chequeo(r && !r.ok && /no sé/.test(r.error || '') && prog(A.id).estado === 'dudoso', 'reintentar con < 60 s desde el clic: ' + JSON.stringify(r).slice(0, 300));
    await esperar(1500);
    chequeo(envDe(A, false) === 1, 'reenvió con «no sé»: A ×' + envDe(A, false));
    RELOJ.off += 2 * 60e3;   // pasa el minuto: ninguna tarjeta nueva desde el clic
    r = await puente('reintentar', { items: [A.id] });
    chequeo(r && r.ok && (r.reintentar || []).includes(A.id) && /no salió nada/.test((r.miradas || {})[A.id] || ''), 'reintentar tras 1 min sin tarjetas: ' + JSON.stringify(r).slice(0, 300));
    await hasta(() => logTiene(new RegExp('Dudoso ' + A.id + ' reenviado \\(Claude, puente\\): miré Flow: no salió nada')), 15e3, 'registro «Dudoso A reenviado (Claude, puente): miré Flow: no salió nada…»');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(envDe(A, false) === 2 && envDe(A, true) === 1 && envDe(B, true) === 1, 'envíos: A img ×' + envDe(A, false) + ' (esperaba 2: el dudoso + el reenvío) · A video ×' + envDe(A, true) + ' · B ×' + envDe(B, true));
    chequeo(prog(A.id).estado === 'hecho' && prog(B.id).estado === 'hecho', 'A ' + prog(A.id).estado + ' · B ' + prog(B.id).estado);
    archivosOk();
    return 'A img ×' + envDe(A, false) + ' · ' + String((r.miradas || {})[A.id] || '').slice(0, 70);
  },
  async 'v2m-dudoso-reintentar-salio'() {   // A dudoso; sus tarjetas aparecen tarde: `reintentar` en el acto = «no sé» (hay tarjetas nuevas) y, ya tomadas, «salieron … no lo reenvío»; nunca 2 envíos
    const [A, B] = await dudosoEnEspera('manual', false);
    RELOJ.off += 2 * 60e3;
    GENS.get(ENVIOS.find((e) => !e.video).g).poner();   // por fin aparecen sus 3 tarjetas
    let r = await puente('reintentar', { items: [A.id] });
    const sinTomar = !(prog(A.id).g_img || {}).llegada;
    chequeo(r && !r.ok && (sinTomar ? /no sé \(hay \d tarjeta/.test(r.error || '') : /salieron/.test(r.error || '')), 'reintentar con sus tarjetas a la vista: ' + JSON.stringify(r).slice(0, 300));
    await hasta(() => (prog(A.id).g_img || {}).llegada, 20e3, 'la corrida tomó sus tarjetas (tarde)');
    if ((prog(A.id).g_img || {}).completo) NOTAS.push(seg() + ' (la imagen terminó antes del 2.º reintentar: sólo se mira el 1.º)');
    else {
      r = await puente('reintentar', { items: [A.id] });
      chequeo(r && !r.ok && /salieron y son suyas/.test(r.error || ''), 'reintentar con sus tarjetas ya tomadas: ' + JSON.stringify(r).slice(0, 300));
    }
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(envDe(A, false) === 1 && envDe(A, true) === 1 && envDe(B, true) === 1, 'envíos: A img ×' + envDe(A, false) + ' (esperaba 1) · A video ×' + envDe(A, true) + ' · B ×' + envDe(B, true));
    chequeo(/tarde/.test((prog(A.id).g_img || {}).atrib || '') && prog(A.id).estado === 'hecho', 'A ' + prog(A.id).estado + ' · atribución ' + (prog(A.id).g_img || {}).atrib);
    verdadOk();
    return 'A ' + prog(A.id).estado + ' · ' + (prog(A.id).g_img || {}).atrib;
  },
  async 'v2m-dudoso-desafio'() {   // A dudoso, corrida FRENADA (nadie vigila) + un DESAFÍO a la vista sin freno anotado: ni alternar ni reintentar del puente lo tocan
    const [A] = await dudosoEnEspera('nunca', true);
    await puente('frenar');
    await hasta(() => estado() === 'frenado', 20e3, 'frenada');
    RELOJ.off += 2 * 60e3;
    const a = aviso('status', DESAFIO);
    chequeo(!store.frenoCuenta, 'condición de la prueba: sin freno de cuenta anotado (la mirada lo tiene que ver en pantalla)');
    const r1 = await puente('alternar', { item: A.id });
    const r2 = await puente('reintentar', { items: [A.id] });
    chequeo(r1 && !r1.ok && /Leandro/.test(r1.error || ''), 'alternar con un desafío: ' + JSON.stringify(r1).slice(0, 300));
    chequeo(r2 && !r2.ok && /Leandro/.test(r2.error || ''), 'reintentar con un desafío: ' + JSON.stringify(r2).slice(0, 300));
    await esperar(2500);
    chequeo(envDe(A, false) === 1 && !['saltear', 'salteado', 'pendiente', undefined].includes(prog(A.id).estado), 'A tocado con un desafío: ×' + envDe(A, false) + ' · ' + prog(A.id).estado);
    a.el.remove();
    return 'alternar ' + String(r1 && r1.error).slice(0, 60) + ' · reintentar ' + String(r2 && r2.error).slice(0, 60);
  },
  // (BAJA 5) el cierre de una lista SÓLO de imágenes: «N imágenes», no «N clips»; y el singular («1 clip», «1 imagen»)
  async 'v2j-fin-imagenes'() {
    const cola = { tanda: 'FINI', piezas: { fi: {} }, items: [
      { id: 'fi-I1', pieza: 'fi', carpeta: 'fi', tipo: 'imagen', prompt_imagen: 'Plano detalle de un reloj despertador que marca las tres de la mañana sobre una mesa de luz.' },
      { id: 'fi-I2', pieza: 'fi', carpeta: 'fi', tipo: 'imagen', prompt_imagen: 'Taza de té de manzanilla humeante sobre una mesa de cocina, luz cálida.' },
    ] };
    const r = await puente('cargar_cola', { cola, reemplazar: true });
    chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
    items().forEach((i) => FAV.add(i.prompt_imagen));
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 200e3, 'terminado');
    const msg = String(run().msg || '');
    chequeo(/^✓ LISTA TERMINADA BIEN · 2 ítems · 2 imágenes( · |$)/.test(msg), 'el cierre de la lista de imágenes: «' + msg.slice(0, 160) + '»');
    chequeo(!/clip/.test(msg) && logTiene(/✓ LISTA TERMINADA BIEN · 2 ítems · 2 imágenes/), 'el registro: ' + (store.log || []).slice(-3).join(' | '));
    const uno = CF.finLista({ listos: ['a'], clips: 1, unidad: 'clip' });
    const una = CF.finLista({ listos: ['a'], clips: 1, unidad: 'imagen' });
    const sin = CF.finLista({ listos: ['a', 'b'], clips: 6 });
    chequeo(uno === '✓ LISTA TERMINADA BIEN · 1 ítem · 1 clip' && una === '✓ LISTA TERMINADA BIEN · 1 ítem · 1 imagen' && sin === '✓ LISTA TERMINADA BIEN · 2 ítems · 6 clips', 'singular / sin unidad: «' + uno + '» · «' + una + '» · «' + sin + '»');
    verdadOk();
    return msg.slice(0, 60) + ' · «' + uno.slice(-16) + '»';
  },
};
// A (b-roll: su IMAGEN) dudosa con «marc» ('nunca' / 'manual') y B (UGC: un video) frenado por ella; la corrida en «espera»
async function dudosoEnEspera(marc, sinFav) {
  await cargar({ broll: 1, ugc: 1 });
  if (sinFav) FAV.clear();
  FLOW.alEnviar = (g) => (g === 1 ? { marcadores: marc } : null);
  const [A, B] = items();
  await panel('empezar');
  await hasta(() => prog(A.id).estado === 'dudoso' && estado() === 'pausa', 40e3, 'A dudoso + pausa');
  const r = await puente('seguir');
  chequeo(r && r.ok, 'seguir del puente: ' + JSON.stringify(r));
  await hasta(() => estado() === 'espera' && /Dudoso: /.test(run().msg || ''), 30e3, '«espera» por el dudoso');
  chequeo(envDe(B, true) === 0, 'B salió con una imagen dudosa');
  return [A, B];
}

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
