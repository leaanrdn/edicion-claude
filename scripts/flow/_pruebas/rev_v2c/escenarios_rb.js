// ---------------- escenarios RB (28-10, revisión Opus RB de los arreglos G1-G4): intentan REFUTAR G1/G2/G4. FALLA = hallazgo.
//  rb-otro-tipo-rafaga     límite de los VIDEOS; durante la espera Leandro elige la madre y se habilitan 3 derivadas → al vencer,
//                          ¿sale UNA prueba y lo demás espera su resultado, o las 3 imágenes en ráfaga sin prueba?
//                          (0.7.2 T5: el bloqueo es por tipo → las 3 derivadas salen EN el bloqueo; la sonda de video, sola)
//  rb-toast-sin-pendiente  el aviso de límite aparece con la ÚLTIMA imagen (que sale bien): límite de las imágenes sin ninguna
//                          imagen por mandar → al vencer, ¿los videos salen en ráfaga sin prueba? ¿el límite se cierra alguna vez?
//                          (0.7.2 T5, BRIEF C7: un aviso solo no hace nada → los videos salen ya, sin bloqueo ni cupos)
//  rb-pedidos-en-limite    G4×G1: reintentar / alternar del puente durante la espera de un límite → contestan y NO sale nada
//                          (0.7.2 T5: el BLOQUEO de las imágenes sin nada en curso; la sonda, a los 25 s; un UGC sale en él)
//  (0.7.2 T5) los dos primeros son los mismos cuerpos que g1-m1-* (escenarios_g1.js)
//  rb-perdido-reemplazar   G1×G2: envío perdido con tardías + Frenar + `cola --estado --reemplazar` (misma tanda) + Empezar → ¿2.º envío?
//  rb-perdido-vaciar       G1×G2: envío perdido con tardías + Frenar + Vaciar (panel) + volver a pegar la misma lista + Empezar → ¿2.º envío?
// (0.7.2 T5) sin LIM: la «espera de 25 s» es el 1.er corto del BLOQUEO (como escenarios_g1.js)
Object.assign(V2J, { limite_nada_s: 4, recordatorio_generando_s: 4, vistazo_frenado_s: 1, bloqueo_cortos_s: [25, 50, 100], bloqueo_enfriar_s: [60, 60, 60] });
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
const archivosOk = () => {   // verdadOk SIN la cuenta de reenvíos (en los de freno total el reenvío del límite es lo esperado)
  const porV = new Map(items().map((i) => [i.prompt_video, i.id]));
  const porI = new Map(items().map((i) => [i.prompt_imagen, i.id]));
  for (const b of BAJADO) {
    const id = (/([^/]+?)__v\d+\.\w+$/.exec(b.final) || [0, '?'])[1];
    const de = b.verdad && (b.verdad.video ? porV.get(b.verdad.prompt) : porI.get(b.verdad.prompt));
    chequeo(de === id, `ARCHIVO EQUIVOCADO ${b.final} es de ${de}`);
  }
};
// (0.7.2 T5) ningún envío NUEVO de ESE tipo entre esos segundos (el bloqueo es por tipo)
const quietoTipo = (video, desde, hasta, que) => {
  const n = ENVIOS.filter((e) => !!e.video === !!video && tDe(e) > desde && tDe(e) < hasta);
  chequeo(!n.length, que + ': ' + n.length + ' ' + (video ? 'video(s)' : 'imagen(es)') + ' en pleno bloqueo: ' + n.map((e) => (tDe(e) - tClic).toFixed(1) + ' s del límite').join(', '));
};
const sinCupos = (que) => {   // sin nada en curso es BLOQUEO, nunca un cupo
  const cs = ((store.cuentas || {})['leannnroldan@gmail.com'] || {}).cupos || {};
  chequeo(!Object.keys(cs).length && !logTiene(/▦ cupos: /), que + ': aprendió un cupo: ' + JSON.stringify(cs).slice(0, 200));
};
const bloqDe = (tipo, que) => {
  const b = run().bloqueo;
  chequeo(b && b.clase === 'limite' && b.tipo === tipo, que + ': run.bloqueo (esperaba el límite de ' + (tipo === 'video' ? 'los videos' : 'las imágenes') + '): ' + JSON.stringify(b || null).slice(0, 200));
};
// la imagen de MAD sale RÁPIDO (1,5 s): cuando sale el video de B ya terminó → nada nuestro en curso = BLOQUEO (no cupos)
function videoDeBPerdido(B, MAD) {
  perdidoTarde(B.prompt_video, 0);
  const f = FLOW.alEnviar;
  FLOW.alEnviar = (g, info) => (info.prompt === MAD.prompt_imagen ? { dura: 1500 } : f(g, info));
}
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
  // (0.7.2 T5) bloqueo de los VIDEOS (sin nada en curso: la imagen de MAD sale rápido) y 3 derivadas habilitadas en él → las 3 SALEN en
  // pleno bloqueo (antes, M1: esperaban la prueba y salían de a una); ningún video antes de la sonda (el de B, a ≥ 25 s), que destraba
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
    videoDeBPerdido(B, MAD);   // el video de B: toast y ninguna tarjeta → bloqueo de los VIDEOS (25 s)
    await panel('empezar');
    await hasta(() => logTiene(/↻ .*vuelve a la cola/), 60e3, '«↻ … vuelve a la cola» (el video de B no salió)');
    bloqDe('video', 'el límite de los videos');
    await hasta(() => ((store.opciones || {}).items || []).some((o) => o.id === MAD.id), 30e3, 'MAD espera la elección');
    r = await panel('elegir', { item: MAD.id, n: 1 });
    chequeo(r && r.ok, 'elegir MAD: ' + JSON.stringify(r));
    await hasta(() => !!prog(MAD.id).elegida, 20e3, 'MAD elegida (las 3 derivadas pueden salir)');
    chequeo(parseFloat(seg()) - tClic < 15, 'MAD se eligió tarde (la prueba no prueba nada)');
    await esperar(Math.max(0, (tClic + 22 - parseFloat(seg())) * 1000));
    quietoTipo(true, tClic + 0.5, tClic + 22, 'bloqueo de los videos');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    const sonda = videos().filter((e) => tDe(e) > tClic + 0.5)[0];
    const eds = Ds.map((x) => ENVIOS.find((e) => !e.video && e.prompt === x.prompt_imagen));
    chequeo(sonda && sonda.prompt === B.prompt_video && tDe(sonda) - tClic >= 24, 'la sonda (el video de B a ≥ 25 s): ' + lineaEnvios(trasEspera().slice(0, 8)));
    chequeo(sonda && eds.every((e) => e && tDe(e) < tDe(sonda)), 'las derivadas esperaron a la sonda de los videos: ' + lineaEnvios(trasEspera().slice(0, 8)));
    chequeo(envDe(B, true) === 2 && Ds.every((x) => envDe(x) === 1) && envDe(MAD) === 1, 'envíos: B video ×' + envDe(B, true) + ' (2: el perdido + la sonda) · derivadas ' + Ds.map((x) => envDe(x)).join('/') + ' · MAD ×' + envDe(MAD));
    chequeo(!run().bloqueo, 'quedó un bloqueo al terminar: ' + JSON.stringify(run().bloqueo).slice(0, 160));
    sinCupos('bloqueo de los videos');
    archivosOk();
    return 'tras el límite: ' + lineaEnvios(trasEspera().slice(0, 6));
  },
  // (0.7.2 T5, BRIEF C7) el aviso de límite aparece con la ÚLTIMA imagen y sus tarjetas salen bien: un aviso solo NO hace nada → ni
  // bloqueo ni cupos, los 2 videos salen apenas se eligen (antes, M1: esperaban 25 s y salía uno de prueba)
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
    await hasta(() => !!prog(i1.id).elegida && !!prog(i2.id).elegida, 40e3, 'las 2 imágenes elegidas (no queda ninguna imagen por mandar)');
    await hasta(() => videos().length >= 2, 60e3, 'los 2 videos');
    const v = videos();
    chequeo(v.length >= 2 && v.every((e) => tDe(e) < tClic + 20), 'los videos esperaron por el aviso solo (≥ 20 s del aviso): ' + lineaEnvios(v));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(!run().bloqueo && !logTiene(/no salió nada|⏳ Flow dice|vuelve a la cola/), 'el aviso solo abrió un bloqueo / reencoló: ' + (store.log || []).filter((l) => /no salió nada|⏳|vuelve a la cola/.test(l)).join(' | ').slice(0, 300));
    sinCupos('aviso solo');
    chequeo([i1, i2].every((i) => envDe(i) === 1 && envDe(i, true) === 1), 'envíos: ' + [i1, i2].map((i) => i.id + ' imagen ×' + envDe(i) + ' video ×' + envDe(i, true)).join(' · '));
    archivosOk();
    return 'videos ' + lineaEnvios(v);
  },
  // (0.7.2 T5) el BLOQUEO de las imágenes (nada en curso, a la vez 1): reintentar / alternar contestan, NO sale ninguna imagen antes
  // de la sonda (≥ 25 s) y el video del UGC sale igual (el bloqueo es por tipo). El UGC además mantiene viva la corrida: con el
  // b-roll solo, el alternar a «saltear» dejaba la cola sin nada que mandar y la corrida terminaba (LISTA TERMINADA · 0 ítems)
  async 'rb-pedidos-en-limite'() {
    await cargar({ broll: 1, ugc: 1, aLaVez: 1 });
    const i2 = items().find((i) => i.tipo === 'video_broll');
    const ug = items().find((i) => i.tipo !== 'video_broll');
    perdidoTarde(i2.prompt_imagen, 0);   // bloqueo de las imágenes por i2 (vuelve a la cola; la sonda a los 25 s)
    const f = FLOW.alEnviar;
    FLOW.alEnviar = (g, info) => (info.prompt === ug.prompt_video ? { dura: 30000 } : f(g, info));
    await panel('empezar');
    await hasta(() => logTiene(/↻ .*vuelve a la cola/), 40e3, '«↻ … vuelve a la cola» (la imagen de i2)');
    bloqDe('imagen', 'el límite de las imágenes');
    const t0 = Date.now();
    const r1 = await Promise.race([puente('reintentar', { items: [i2.id] }), esperar(15e3).then(() => ({ colgado: true }))]);
    const r2 = await Promise.race([puente('alternar', { item: i2.id }), esperar(15e3).then(() => ({ colgado: true }))]);
    const r3 = await Promise.race([puente('alternar', { item: i2.id }), esperar(15e3).then(() => ({ colgado: true }))]);
    chequeo(!(r1 && r1.colgado) && !(r2 && r2.colgado) && !(r3 && r3.colgado), 'pedido sin respuesta en 15 s: ' + JSON.stringify([r1, r2, r3]).slice(0, 300));
    chequeo(r1 && r1.ok && r2 && r2.ok && r2.estado === 'saltear' && r3 && r3.ok && r3.estado === 'pendiente', 'reintentar + alternar ×2 (pendiente → saltear → pendiente): ' + JSON.stringify([r1, r2, r3]).slice(0, 300));
    await esperar(Math.max(0, (tClic + 22 - parseFloat(seg())) * 1000));
    quietoTipo(false, tClic + 0.5, tClic + 22, 'reintentar/alternar durante el bloqueo de las imágenes');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado (la sonda destraba)');
    const sonda = imagenes().filter((e) => tDe(e) > tClic + 0.5)[0];
    const vU = videos().find((e) => e.prompt === ug.prompt_video);
    chequeo(sonda && sonda.prompt === i2.prompt_imagen && tDe(sonda) - tClic >= 24, 'la sonda (la imagen de i2 a ≥ 25 s del límite): ' + lineaEnvios(ENVIOS));
    chequeo(vU && sonda && tDe(vU) < tDe(sonda), 'el video del UGC esperó a la sonda de las imágenes (freno total): ' + lineaEnvios(ENVIOS));
    chequeo(logTiene(/✓ se destrabó el límite de las imágenes/), 'sin «✓ se destrabó el límite de las imágenes»');
    chequeo(envDe(i2) === 2 && envDe(i2, true) === 1 && envDe(ug, true) === 1, 'envíos: i2 imagen ×' + envDe(i2) + ' (2: la perdida + la sonda) · video ×' + envDe(i2, true) + ' · UGC video ×' + envDe(ug, true));
    sinCupos('bloqueo');
    archivosOk();
    return 'reintentar ' + JSON.stringify(r1).slice(0, 70) + ' · alternar ' + r2.estado + '→' + r3.estado + ' · sonda a ' + (sonda ? (tDe(sonda) - tClic).toFixed(1) : '?') + ' s · UGC a ' + (vU ? (tDe(vU) - tClic).toFixed(1) : '?') + ' s (' + ((Date.now() - t0) / 1000).toFixed(0) + ' s)';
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
