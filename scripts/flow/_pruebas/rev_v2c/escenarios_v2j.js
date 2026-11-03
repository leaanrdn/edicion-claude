// ---------------- escenarios v2j/v2k (27-10, cola-flow-v2k): «Cola Flow v2» 0.5.0 — la GENERACIÓN la opera Claude (Leandro
// 27-10 ~13:40): el PUENTE sigue tras una recarga, un cambio de página o un error nuevo; NO con desafío ni con costo · el
// «límite de uso» de Flow = IMPEDIMENTO TEMPORAL (toast o tarjetas de ERROR: espera, reenvía por la caja, espacia) · v2k:
// un límite POR TIPO (el de las imágenes no frena los videos de lo ya elegido, otro modelo) · `elegir --de-leandro`.
// Datos reales 27-10: 13:14 CocinaFrasco ×3 toast «Has alcanzado tu límite de uso…» y las 3 salieron · 13:44 P02 toast, OK ·
// 13:46/13:56 P04 ×3 las 3 tarjetas en ERROR «… No se te ha cobrado por esta generación» · desde 13:46 NINGUNA imagen pasa.
// Misma forma que escenarios_v2g.js sobre el MISMO arnés (arnes_v2c.js). Se corren con maqueta_v2j.js. FALLA = hallazgo abierto.
Object.assign(V2J, { limite_esperas_s: [2, 4, 8], limite_nada_s: 4, limite_cartel_s: 6, limite_tope_s: 40, limite_olvido_s: 30,
  limite_ritmo: { inicio_s: 2, factor: 2, tope_s: 8, aflojar_tras: 2 }, recordatorio_generando_s: 4, vistazo_frenado_s: 1 });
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
  async 'v2j-puente-costo'() {   // costo ≠ 0 justo antes del clic → FRENO DE CUENTA sin clic: el puente NO sigue
    await cargar({ ugc: 2 });
    const b = $('[aria-label="Iniciar generación"]');
    let tocado = false;
    b.addEventListener('mousemove', (e) => { if (!e.__cdp || tocado) return; tocado = true; $('#costo').textContent = 'La generación consumirá 20 puntos'; });
    await panel('empezar');
    await hasta(() => tocado, 40e3, 'costo cambiado');
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, 'freno por el costo');
    await esperar(1000);
    chequeo(ENVIOS.length === 0, 'el clic salió con costo 20: envíos ' + ENVIOS.length);
    for (const acc of ['seguir', 'empezar']) {
      const r = await puente(acc);
      chequeo(r && !r.ok && /Leandro/.test(r.error || ''), 'el PUENTE pudo ' + acc + ' con costo 20: ' + JSON.stringify(r));
    }
    await esperar(1500);
    chequeo(ENVIOS.length === 0, 'envíos tras el puente: ' + ENVIOS.length);
    $('#costo').textContent = 'La generación consumirá 0 puntos';
    await seguirPanelHastaFin(null, 'costo', 120e3);
    verdadOk();
    return 'costo 20 → 0 envíos · puente rechazado ×2 · panel sigue · ' + ENVIOS.length + ' envíos';
  },
  // ---- el LÍMITE de Flow: espera, no freno
  async 'v2j-limite-con-tarjetas'() {   // 13:14: el toast aparece con el clic Y sus tarjetas igual → sin freno, espera, sigue
    await cargar({ broll: 2 });
    let quitado = null;
    FLOW.alEnviar = (g) => (g === 1 ? { alClic: () => { ponerToast(); setTimeout(() => { sacarToast(); quitado = { t: Date.now(), imgs: imagenes().length }; }, 3000); } } : null);
    await panel('empezar');
    await hasta(() => logTiene(/⏳ Flow dice «/), 15e3, 'el registro dice «⏳ Flow dice»');
    sinFrenoCuenta('13:14');
    chequeo(estado() !== 'frenado', 'frenó con el límite: ' + estado());
    chequeo(run().limite && run().limite.tipos && run().limite.tipos.imagen && !run().limite.tipos.video, 'run.limite: ' + JSON.stringify(run().limite).slice(0, 300));
    await hasta(() => quitado, 10e3, 'Flow sacó el toast');
    chequeo(quitado && quitado.imgs === 1, 'salieron imágenes con el toast a la vista: ' + (quitado && quitado.imgs));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    sinFrenoCuenta('13:14 (fin)');
    chequeo(logTiene(/espacio los envíos a 2 s/), 'sin «espacio los envíos a 2 s» (ritmo)');
    chequeo(logTiene(/✓ Flow volvió a dejar generar las imágenes/), 'sin «✓ Flow volvió a dejar generar las imágenes»');
    verdadOk();
    finBien('13:14');
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  },
  async 'v2j-limite-sin-tarjetas'() {   // el clic + toast y NO aparece nada → «no salió nada» → vuelve a la cola → 2.º envío (nunca 3)
    await cargar({ broll: 1 });
    FLOW.alEnviar = (g) => (g === 1 ? { marcadores: 'no', alClic: () => { ponerToast(); setTimeout(sacarToast, 5000); } } : null);
    await panel('empezar');
    await hasta(() => logTiene(/👁 .*no salió nada/), 40e3, '«👁 no salió nada»');
    await hasta(() => logTiene(/↻ .*vuelve a la cola/), 10e3, '«↻ … vuelve a la cola»');
    sinFrenoCuenta('sin tarjetas');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    const it = items()[0];
    chequeo(envDe(it) === 2, 'la imagen salió ' + envDe(it) + ' veces (2: la del límite + el reenvío)');
    chequeo(envDe(it, true) === 1, 'el video salió ' + envDe(it, true) + ' veces');
    chequeo(prog(it.id).reintentos_limite === 1, 'reintentos_limite: ' + prog(it.id).reintentos_limite);
    archivosOk();
    finBien('sin tarjetas');
    return 'imagen ×' + envDe(it) + ' · video ×' + envDe(it, true);
  },
  async 'v2j-limite-tarjetas-error'() {   // 13:46: las 3 tarjetas en ERROR «límite… No se te ha cobrado» → NO es rechazo: reenvío
    await cargar({ broll: 2 });
    FLOW.alEnviar = (g) => (g === 1 ? { rechazo: LIM_TARJ, dura: 1500 } : null);
    await panel('empezar');
    await hasta(() => logTiene(/⏳ límite de Flow \(no se cobró\)/), 40e3, '«⏳ límite de Flow (no se cobró)»');
    sinFrenoCuenta('13:46');
    chequeo(!logTiene(/RECHAZO/), 'lo contó como RECHAZO');
    chequeo(!(run().ventana || []).some((x) => x.rechazo), 'cuenta para «3 rechazos de 5»: ' + JSON.stringify(run().ventana).slice(0, 200));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    const [i1, i2] = items();
    chequeo(envDe(i1) === 2 && envDe(i2) === 1, 'envíos de imagen: ' + envDe(i1) + ' / ' + envDe(i2) + ' (2 / 1)');
    const errores = [...d.querySelectorAll('#grilla > .tile')].filter((t) => /No se te ha cobrado/.test(t.textContent)).length;
    chequeo(errores === 3, 'tarjetas de error en la grilla: ' + errores + ' (3: quedan, nunca se borran)');
    chequeo(!CLICS.some((c) => /eliminar|borrar|delete|reintentar|retry/i.test(c.que)), 'tocó ↻ o la basura: ' + CLICS.map((c) => c.que).filter((q) => /elimin|borr|retry|reint/i.test(q)).join(','));
    archivosOk();
    finBien('13:46');
    return 'img ' + envDe(i1) + '/' + envDe(i2) + ' · tarjetas de error ' + errores;
  },
  async 'v2j-limite-no-se-va'() {   // el toast vuelve en CADA envío y no sale nada: espera creciente → tope (40 s) → pausa NORMAL → el puente sigue
    await cargar({ broll: 1 });
    FLOW.alEnviar = (g, info) => (!info.video ? { marcadores: 'no', alClic: () => ponerToast() } : null);
    await panel('empezar');
    await hasta(() => estado() === 'pausa', 120e3, 'pausa por el tope del límite');
    chequeo(!run().soloPanel && !store.frenoCuenta, 'la pausa del tope es sólo-panel / freno: ' + JSON.stringify([run().soloPanel, store.frenoCuenta]));
    chequeo(/pausa normal/.test(run().msg || ''), 'msg de la pausa: ' + run().msg);
    const nImg = imagenes().length;
    chequeo(nImg >= 2 && nImg <= 5, 'intentos de la imagen en 40 s: ' + nImg + ' (2 a 5: esperas crecientes)');
    FLOW.alEnviar = null;
    sacarToast();
    const r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del PUENTE tras el tope: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    sinFrenoCuenta('no se va');
    archivosOk();
    finBien('no se va');
    return 'intentos antes de la pausa ' + nImg + ' · total imágenes ' + imagenes().length;
  },
  async 'v2j-ritmo'() {   // tras un límite, las imágenes salen espaciadas (2 s) y, tras 2 sin límite, vuelve el ritmo normal
    await cargar({ broll: 3 });
    FLOW.alEnviar = (g) => (g === 1 ? { alClic: () => { ponerToast(); setTimeout(sacarToast, 800); } } : null);
    await panel('empezar');
    await hasta(() => imagenes().length >= 3, 90e3, '3 imágenes');
    const t = imagenes().map((e) => parseFloat(e.t));
    chequeo(t[2] - t[1] >= 1.8, 'imágenes 2→3 a ' + (t[2] - t[1]).toFixed(1) + ' s (ritmo 2 s)');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(logTiene(/espacio los envíos a 2 s/), 'sin «espacio los envíos a 2 s»');
    chequeo(logTiene(/vuelvo al ritmo normal/), 'sin «vuelvo al ritmo normal»');
    verdadOk();
    finBien('ritmo');
    return 'imágenes a ' + t.map((x) => x.toFixed(1)).join(' / ') + ' s';
  },
  // ---- (v2k) un límite POR TIPO (su espera, su prueba, su cuenta) · (0.6.1 G1, revisión H2) pero el FRENO es TOTAL: con el
  // límite de las imágenes tampoco salen los videos de lo ya elegido (antes «los videos siguen»), ni al revés
  async 'v2k-videos-siguen'() {   // desde 13:46 NINGUNA imagen pasa: (G1) los videos de las ya elegidas ESPERAN; al tope, pausa normal; el Seguir manda todo
    await cargar({ broll: 3 });
    let primerError = null;
    FLOW.alEnviar = (g, info) => (!info.video && g >= 3 ? { rechazo: LIM_TARJ, dura: 800, alClic: () => { if (!primerError) primerError = Date.now(); } } : null);
    await panel('empezar');
    await hasta(() => primerError && logTiene(/⏳ límite de Flow/), 60e3, 'la 3.ª imagen vuelve con tarjetas de límite');
    const [i1, i2, i3] = items();
    await hasta(() => prog(i1.id).elegida && prog(i2.id).elegida, 60e3, 'las 2 imágenes que pasaron, elegidas (sus videos quedan listos para salir)');
    // (0.6.1 G1, triaje) no un chequeo instantáneo: la prueba se da por buena al LLEGAR sus tarjetas («✓ volvió a dejar generar» →
    // límite cerrado) y ~1 s después pasan a error y el límite se reabre (intento k+1); si las elegidas caen en ese hueco, fallaba
    await hasta(() => LIMITE_ABIERTO(), 6e3, 'el límite de imágenes sigue abierto tras elegir las otras dos (si no, la prueba no prueba nada): ' + JSON.stringify(run().limite).slice(0, 200));
    await hasta(() => estado() === 'pausa' || videos().length > 0, 120e3, 'pausa normal (tope del límite) o un video');
    chequeo(!videos().length, '(G1 freno total) salieron ' + videos().length + ' video(s) con las imágenes en límite');
    chequeo(!logTiene(/\(los videos\): no mando/), 'abrió un límite de VIDEOS');
    sinFrenoCuenta('videos esperan');
    chequeo(!run().soloPanel && /pausa normal/.test(run().msg || '') && /imágenes/.test(run().msg || ''), 'pausa: ' + JSON.stringify([run().soloPanel, run().msg]));
    chequeo(envDe(i3) >= 2, 'la imagen limitada no se volvió a probar: ' + envDe(i3));
    FLOW.alEnviar = null;
    const r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del PUENTE: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(envDe(i1, true) === 1 && envDe(i2, true) === 1 && envDe(i3, true) === 1, 'videos: ' + [i1, i2, i3].map((i) => envDe(i, true)).join('/'));
    archivosOk();
    finBien('videos esperan');
    return 'imagen 3 ×' + envDe(i3) + ' · videos ' + videos().length + ' · bajados ' + BAJADO.length;
  },
  async 'v2k-toast-imagen-video-sale'() {   // el toast de una IMAGEN sigue a la vista: (G1) el video de la ya elegida sale recién tras la PRUEBA de la imagen, con el toast a la vista y sin abrir un límite de VIDEOS
    await cargar({ broll: 2 });
    let quitar = false;
    let tToast = 0;
    FLOW.alEnviar = (g, info) => (!info.video && g === 2 ? { marcadores: 'no', alClic: () => { tToast = parseFloat(seg()); ponerToast(); } } : null);
    await panel('empezar');
    await hasta(() => toast && toast.el.isConnected && logTiene(/⏳ Flow dice «/), 30e3, 'toast de la 2.ª imagen');
    await hasta(() => videos().length >= 1, 90e3, 'el video de la 1.ª sale (tras la prueba de la imagen) con el toast a la vista');
    const i2 = items()[1];
    const v0 = parseFloat(videos()[0].t);
    const antesDelVideo = imagenes().filter((e) => e.prompt === i2.prompt_imagen && parseFloat(e.t) < v0).length;
    chequeo(antesDelVideo >= 2, '(G1 freno total) el video salió antes de la PRUEBA de la imagen limitada (envíos de la 2.ª imagen antes del video: ' + antesDelVideo + ')');
    chequeo(v0 - tToast >= 5, '(G1 freno total) el video salió a ' + (v0 - tToast).toFixed(1) + ' s del toast: en plena espera del límite de las imágenes');
    chequeo(toast.el.isConnected, 'el toast ya no estaba (la prueba no prueba nada)');
    chequeo(!run().limite || !run().limite.tipos || !run().limite.tipos.video, 'el toast de la imagen abrió un límite de VIDEOS: ' + JSON.stringify(run().limite).slice(0, 250));
    await hasta(() => prog(items()[0].id).vid_bajado, 60e3, 'video 1 bajado');
    quitar = true;
    FLOW.alEnviar = null;
    sacarToast();
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    sinFrenoCuenta('toast imagen');
    archivosOk();
    finBien('toast imagen');
    return 'quitado ' + quitar + ' · imágenes ' + imagenes().length + ' · videos ' + videos().length;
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
function LIMITE_ABIERTO() { const l = run().limite; return !!(l && (!l.tipos || l.tipos.imagen)); }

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
