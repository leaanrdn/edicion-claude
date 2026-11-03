// ---------------- escenarios RB (28-10, revisión Opus RB de los arreglos G1-G4): intentan REFUTAR G1/G2/G4. FALLA = hallazgo.
//  rb-otro-tipo-rafaga     límite de los VIDEOS; durante la espera Leandro elige la madre y se habilitan 3 derivadas → al vencer,
//                          ¿sale UNA prueba y lo demás espera su resultado, o las 3 imágenes en ráfaga sin prueba?
//  rb-toast-sin-pendiente  el aviso de límite aparece con la ÚLTIMA imagen (que sale bien): límite de las imágenes sin ninguna
//                          imagen por mandar → al vencer, ¿los videos salen en ráfaga sin prueba? ¿el límite se cierra alguna vez?
//  rb-pedidos-en-limite    G4×G1: reintentar / alternar del puente durante la espera de un límite → contestan y NO sale nada
//  rb-perdido-reemplazar   G1×G2: envío perdido con tardías + Frenar + `cola --estado --reemplazar` (misma tanda) + Empezar → ¿2.º envío?
//  rb-perdido-vaciar       G1×G2: envío perdido con tardías + Frenar + Vaciar (panel) + volver a pegar la misma lista + Empezar → ¿2.º envío?
Object.assign(V2J, { limite_esperas_s: [25, 50, 100], limite_nada_s: 4, limite_cartel_s: 6, limite_tope_s: 600, limite_olvido_s: 60,
  limite_ritmo: { inicio_s: 2, factor: 2, tope_s: 8, aflojar_tras: 2 }, recordatorio_generando_s: 4, vistazo_frenado_s: 1 });
const LIM_TXT = 'Has alcanzado tu límite de uso. Inténtalo de nuevo más tarde.';
const logTiene = (re) => (store.log || []).some((l) => re.test(l));
const imagenes = () => ENVIOS.filter((e) => !e.video);
const videos = () => ENVIOS.filter((e) => e.video);
const tDe = (e) => parseFloat(e.t);
let toast = null;
const ponerToast = () => { if (toast && toast.el.isConnected) toast.el.remove(); toast = aviso('', LIM_TXT); return toast; };
const sacarToast = () => { if (toast && toast.el.isConnected) toast.el.remove(); };
let tClic = 0;
let GP = null;
function perdidoTarde(prompt, ponerA, dura) {   // como escenarios_g1.js: toast + sin tarjetas; las tardías a ponerA ms (0 = nunca)
  let ya = false;
  FLOW.alEnviar = (g, info) => {
    if (ya || info.prompt !== prompt) return null;
    ya = true;
    return Object.assign({ marcadores: 'no', alClic: (G) => { GP = G; tClic = parseFloat(seg()); ponerToast(); setTimeout(sacarToast, 5000); if (ponerA) setTimeout(() => G.poner(), ponerA); } }, dura ? { dura } : {});
  };
}
const quietoEn = (desde, hasta, que) => {
  const n = ENVIOS.filter((e) => tDe(e) > desde && tDe(e) < hasta);
  chequeo(!n.length, que + ': ' + n.length + ' envío(s) en plena espera por el límite: ' + n.map((e) => (e.video ? 'VIDEO' : 'IMAGEN') + ' a ' + (tDe(e) - tClic).toFixed(1) + ' s del límite').join(', '));
};
const trasEspera = () => ENVIOS.filter((e) => tDe(e) > tClic + 0.5);
const lineaEnvios = (l) => l.map((e) => (e.video ? 'V' : 'I') + '@' + (tDe(e) - tClic).toFixed(1)).join(' ');
const colaG1 = (tanda) => ({ tanda, piezas: { c9: {} }, items: [
  { id: 'c9-B01', pieza: 'c9', carpeta: 'c9', tipo: 'video_broll', prompt_imagen: BR[0].split('\n')[0].replace(/^Nanobanana Pro: /, ''), prompt_video: BR[0].split('\n')[1].replace(/^Veo 3\.1: /, '') },
] });

async function perdidoYRecarga(como, f5, pegada) {   // G1×G2: el envío perdido con tardías TERMINADAS + Frenar + [F5] + <como> + Empezar
  const que = (pegada ? '(lista PEGADA) ' : '') + 'perdido + ' + (f5 ? 'F5 + ' : '') + como;
  let r = pegada ? await CF.cargarPegado(S, { tipo: 'broll', texto: BR[0] }) : await puente('cargar_cola', { cola: colaG1('H98'), reemplazar: true });
  chequeo(r && r.ok, 'carga inicial: ' + JSON.stringify(r));
  await CF.ajustarCfg(S, { a_la_vez: 3 });
  const it0 = items()[0];
  FAV.add(it0.prompt_imagen);
  perdidoTarde(it0.prompt_imagen, 13000, 3000);
  await panel('empezar');
  await hasta(() => logTiene(/↻ .*vuelve a la cola/), 40e3, '«↻ … vuelve a la cola»');
  r = await panel('frenar');
  await hasta(() => estado() === 'frenado', 15e3, 'frenada');
  await hasta(() => GP && GP.listo, 30e3, 'las 3 tarjetas tardías aparecen y terminan (corrida frenada)');
  const p0 = clone(prog(it0.id));
  chequeo(p0.perdido_img, que + ': antes de recargar la cola el ítem no tiene perdido_img (¿es la copia con G1?): ' + JSON.stringify(p0).slice(0, 200));
  if (f5) { await recargar(); await esperar(1500); }   // F5 (o Chrome reiniciado / `recargar` de la extensión): la RAM (PERDIDOS) se pierde
  const CFsw = SW.actual.ctx.ColaFlow;
  const sello0 = CFsw.sello;
  CFsw.sello = (d = new Date()) => sello0(new Date(d.getTime() + 60e3));   // Leandro / Claude lo hacen ≥ 1 min después: corrida nueva
  let msgCarga = '';
  try {
    if (/^Vaciar \+ cola/.test(como)) {   // Vaciar del panel + Claude vuelve a cargar la MISMA tanda con --estado (sin reemplazar: no hay lista)
      await CF.vaciar(S);
      r = await puente('cargar_cola', { cola: colaG1('H98'), pieza: 'c9', estado: { [it0.id]: { estado: 'pendiente', variantes: [] } } });
      msgCarga = JSON.stringify(r).slice(0, 300);
      chequeo(r && r.ok, que + ': cargar_cola: ' + msgCarga);
    } else if (/^cola --estado/.test(como)) {
      r = await puente('cargar_cola', { cola: colaG1('H98'), pieza: 'c9', ...(/--reemplazar/.test(como) ? { reemplazar: true } : {}), estado: { [it0.id]: { estado: 'pendiente', variantes: [] } } });
      msgCarga = JSON.stringify(r).slice(0, 300);
      chequeo(r && r.ok, que + ': cargar_cola: ' + msgCarga);
    } else {   // Vaciar del panel + volver a pegar el MISMO b-roll en el panel
      if (CF.vaciar) await CF.vaciar(S); else await panel('vaciar');
      r = await CF.cargarPegado(S, { tipo: 'broll', texto: BR[0] });
      msgCarga = JSON.stringify(r).slice(0, 300);
    }
  } finally { CFsw.sello = sello0; }
  const it = items().find((i) => i.prompt_imagen === it0.prompt_imagen);
  chequeo(!!it, que + ': el ítem no está en la lista nueva');
  if (!it) return '';
  const p1 = clone(prog(it.id));
  chequeo(parseFloat(seg()) - tClic < 23, que + ': ya pasó casi toda la espera antes de Empezar: ' + (parseFloat(seg()) - tClic).toFixed(1) + ' s');
  r = await panel('empezar');
  chequeo(r && r.ok, que + ': Empezar: ' + JSON.stringify(r));
  await hasta(() => prog(it.id).estado === 'dudoso' || ((prog(it.id).g_img || {}).llegada) || envDe(it) >= 2, 90e3, que + ': dudoso o 2.º envío');
  await esperar(3000);
  chequeo(envDe(it) === 1, que + ': la imagen salió ' + envDe(it) + ' veces (2 = el envío perdido —cuyas tarjetas están en Flow— + el reenvío: Flow la generó DOS veces) · prog tras recargar: ' + JSON.stringify(p1).slice(0, 220));
  FLOW.alEnviar = null;
  sacarToast();
  return 'imagen ×' + envDe(it) + ' · estado ' + prog(it.id).estado + ' · carga ' + msgCarga.slice(0, 120) + ' · perdido tras recargar: ' + JSON.stringify(p1.perdido_img || null).slice(0, 60);
}

const E = {
  async 'rb-otro-tipo-rafaga'() {
    const cola = { tanda: 'H97', piezas: { c9: {} }, items: [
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
    const B = de('c9-B01'), MAD = de('c9-MAD'), Ds = ['c9-D1', 'c9-D2', 'c9-D3'].map(de);
    FAV.add(B.prompt_imagen);
    Ds.forEach((x) => FAV.add(x.prompt_imagen));
    perdidoTarde(B.prompt_video, 0);   // el video de B: toast y ninguna tarjeta → límite de los VIDEOS (espera 25 s)
    await panel('empezar');
    await hasta(() => logTiene(/↻ .*vuelve a la cola/), 60e3, '«↻ … vuelve a la cola» (el video de B no salió)');
    await hasta(() => ((store.opciones || {}).items || []).some((o) => o.id === MAD.id), 30e3, 'MAD espera la elección');
    r = await panel('elegir', { item: MAD.id, n: 1 });
    chequeo(r && r.ok, 'elegir MAD: ' + JSON.stringify(r));
    await hasta(() => !!prog(MAD.id).elegida, 20e3, 'MAD elegida (las 3 derivadas podrían salir)');
    chequeo(parseFloat(seg()) - tClic < 15, 'MAD se eligió tarde (la prueba no prueba nada)');
    await esperar(Math.max(0, (tClic + 22 - parseFloat(seg())) * 1000));
    quietoEn(tClic + 0.5, tClic + 22, 'límite de los videos');
    await hasta(() => trasEspera().length >= 2, 60e3, '2 envíos tras la espera');
    await esperar(1500);
    const t = trasEspera();
    const gap = t.length >= 2 ? tDe(t[1]) - tDe(t[0]) : 99;
    const pruebaLog = (store.log || []).filter((l) => /envío de PRUEBA/.test(l));
    // la regla de G1: al vencer, UNA prueba y lo demás espera su resultado (una imagen tarda 7 s en el arnés)
    chequeo(gap >= 5, 'al vencer el límite de los VIDEOS salieron ' + t.filter((e) => tDe(e) < tDe(t[0]) + 5).length + ' envíos en ' + gap.toFixed(1) + ' s sin esperar el resultado del primero (ninguno marcado PRUEBA: ' + pruebaLog.length + ' «envío de PRUEBA» en el log) · ' + lineaEnvios(t.slice(0, 5)));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    return 'tras la espera: ' + lineaEnvios(trasEspera().slice(0, 6)) + ' · PRUEBA en log: ' + pruebaLog.map((l) => l.replace(/^.*?· /, '').slice(0, 60)).join(' | ');
  },
  async 'rb-toast-sin-pendiente'() {
    await cargar({ broll: 2 });
    const [i1, i2] = items();
    let ya = false;
    FLOW.alEnviar = (g, info) => {   // la imagen de i2 sale BIEN (sus tarjetas llegan) pero Flow muestra el aviso de límite al clic
      if (ya || info.prompt !== i2.prompt_imagen) return null;
      ya = true;
      return { alClic: () => { tClic = parseFloat(seg()); ponerToast(); setTimeout(sacarToast, 5000); } };
    };
    await panel('empezar');
    await hasta(() => logTiene(/«limite de uso»|límite de uso|«Has alcanzado/i) || !!(run().limite), 30e3, 'el límite anotado');
    await hasta(() => !!prog(i1.id).elegida && !!prog(i2.id).elegida, 40e3, 'las 2 imágenes elegidas (no queda ninguna imagen por mandar)');
    const lim0 = clone(run().limite);
    await esperar(Math.max(0, (tClic + 22 - parseFloat(seg())) * 1000));
    quietoEn(tClic + 0.5, tClic + 22, 'límite de las imágenes (sin imágenes por mandar)');
    await hasta(() => videos().length >= 2, 60e3, 'los 2 videos tras la espera');
    await esperar(1000);
    const v = videos();
    const gap = v.length >= 2 ? tDe(v[1]) - tDe(v[0]) : 99;
    const pruebaLog = (store.log || []).filter((l) => /envío de PRUEBA/.test(l));
    chequeo(gap >= 5, 'al vencer el límite de las IMÁGENES (sin imágenes por mandar) salieron los 2 videos en ' + gap.toFixed(1) + ' s, sin prueba (' + pruebaLog.length + ' «envío de PRUEBA») · ' + lineaEnvios(v));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    const cerro = logTiene(/Flow volvió a dejar generar las imágenes/);
    const msgs = (store.log || []).filter((l) => /nada nuevo \(ni imágenes ni videos\)/.test(l)).length;
    chequeo(cerro || !run().limite, 'el límite de las imágenes nunca se cerró (sin «Flow volvió a dejar generar las imágenes»; run.limite al terminar: ' + JSON.stringify(run().limite || null).slice(0, 160) + ')');
    return 'límite anotado: ' + ((lim0 && lim0.tipo) || '?') + ' · videos ' + lineaEnvios(v) + ' · cerró: ' + cerro + ' · «nada nuevo» ×' + msgs;
  },
  async 'rb-pedidos-en-limite'() {
    await cargar({ broll: 2 });
    const [i1, i2] = items();
    perdidoTarde(i2.prompt_imagen, 0);   // límite de las imágenes por i2 (vuelve a la cola, espera 25 s)
    await panel('empezar');
    await hasta(() => logTiene(/↻ .*vuelve a la cola/), 40e3, '«↻ … vuelve a la cola» (la imagen de i2)');
    const t0 = Date.now();
    const r1 = await Promise.race([puente('reintentar', { items: [i2.id] }), esperar(15e3).then(() => ({ colgado: true }))]);
    const r2 = await Promise.race([puente('alternar', { item: i2.id }), esperar(15e3).then(() => ({ colgado: true }))]);
    const r3 = await Promise.race([puente('alternar', { item: i2.id }), esperar(15e3).then(() => ({ colgado: true }))]);
    chequeo(!(r1 && r1.colgado) && !(r2 && r2.colgado) && !(r3 && r3.colgado), 'pedido sin respuesta en 15 s: ' + JSON.stringify([r1, r2, r3]).slice(0, 300));
    await esperar(Math.max(0, (tClic + 22 - parseFloat(seg())) * 1000));
    quietoEn(tClic + 0.5, tClic + 22, 'reintentar/alternar durante el límite');
    await hasta(() => estado() === 'terminado' || estado() === 'espera' || estado() === 'pausa', 200e3, 'fin o espera');
    return 'reintentar ' + JSON.stringify(r1).slice(0, 90) + ' · alternar ' + JSON.stringify(r2).slice(0, 60) + ' · alternar ' + JSON.stringify(r3).slice(0, 90) + ' · i2 ' + prog(i2.id).estado + ' ×' + envDe(i2) + ' (' + ((Date.now() - t0) / 1000).toFixed(0) + ' s)';
  },
  async 'rb-perdido-reemplazar'() { return await perdidoYRecarga('cola --estado --reemplazar'); },
  async 'rb-perdido-vaciar'() { return await perdidoYRecarga('Vaciar + pegar de nuevo'); },
  async 'rb-perdido-f5-reemplazar'() { return await perdidoYRecarga('cola --estado --reemplazar', true); },
  async 'rb-perdido-f5-vaciar'() { return await perdidoYRecarga('Vaciar + pegar de nuevo', true); },
  async 'rb-perdido-f5-cola'() { return await perdidoYRecarga('cola --estado (sin reemplazar)', true); },
  async 'rb-perdido-f5-vaciar-cola'() { return await perdidoYRecarga('Vaciar + cola --estado de la misma tanda', true); },
  async 'rb-pegado-perdido-vaciar'() { return await perdidoYRecarga('Vaciar + pegar de nuevo', false, true); },
  async 'rb-pegado-perdido-f5-vaciar'() { return await perdidoYRecarga('Vaciar + pegar de nuevo', true, true); },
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
