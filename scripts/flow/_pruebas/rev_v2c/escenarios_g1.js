// ---------------- escenarios G1 (28-10, cola-flow 0.6.1 · arreglo Opus G1 de la revisión): el LÍMITE de uso de Flow.
//  · H1 (alta) el anti-duplicado del envío que volvió a la cola por «no salió nada» (F1a, PERDIDOS) vivía sólo en RAM y atado a la
//    corrida: con un F5 en plena espera, o Frenar + `cola --estado` + Empezar (corrida nueva), unas tarjetas TARDÍAS del envío
//    perdido no frenaban el reenvío → el mismo prompt generaba dos veces. Ahora el envío perdido queda en prog[id].perdido_img|_vid.
//      g1-tardia-f5            las tardías aparecen y TERMINAN, F5, Seguir → al vencer la espera: dudoso (no 2.º envío) y las toma
//      g1-tardia-f5-curso      las tardías siguen EN CURSO al reenvío (tras el F5 no hay foto: se cuentan) → dudoso; las toma al terminar
//      g1-tardia-frenar-cola   Frenar + volver a cargar la cola con su estado (corrida nueva) + Empezar, tardías terminadas →
//                              dudoso para Leandro (criterio F1a en la misma página), no 2.º envío
//      g1-tardia-frenar-cola-curso   ídem con las tardías en curso → dudoso; las toma al terminar (identidad), un envío de cada uno
//  · H2 (media, 0.6.1) «límite de uso» = no mandar NADA mientras dura. (0.7.2 T3 · T5) YA NO: el límite sin nada nuestro en curso
//    es el BLOQUEO de SU tipo (clave limite:imagen|video@cuenta, Leandro #3) y con algo en curso son los CUPOS → el otro tipo SALE.
//      g1-freno-total-imagen   bloqueo de las IMÁGENES con un video UGC pendiente → el video sale en pleno bloqueo; ninguna imagen
//                              antes de la sonda (25 s)
//      g1-freno-total-video    bloqueo de los VIDEOS con una derivada recién habilitada → la derivada sale en pleno bloqueo
//  · revisión RB, M1 (una prueba para TODOS los límites abiertos): (T3 · T5) cada clave tiene SU sonda y el otro tipo no espera
//      g1-m1-otro-tipo-rafaga     bloqueo de los VIDEOS + 3 derivadas habilitadas → salen las 3 en pleno bloqueo; la sonda de video, sola
//      g1-m1-toast-sin-pendiente  el aviso con la ÚLTIMA imagen (sale bien): un aviso solo no hace nada (BRIEF C7) → los videos salen ya
//  · triaje rev2c: g1-frenar-empezar-ya   Frenar y Empezar SEGUIDOS con el bloqueo abierto → el Empezar espera a que termine de
//    frenar y arranca con el bloqueo de bloqMem (no «Seguir del panel con el bloqueo: mando ya»)
// Misma forma que escenarios_f1a.js sobre el MISMO arnés (arnes_v2c.js). Se corren con maqueta_g1.js. FALLA = hallazgo abierto.
// (0.7.2 T5) sin LIM: la «espera de 25 s» es el 1.er corto del BLOQUEO (bloqueo_cortos_s); enfriadas largas para que restaurarBloq
// (que recorta la hora a lo sumo a una enfriada) no la achique tras un F5 / Frenar
Object.assign(V2J, { limite_nada_s: 4, recordatorio_generando_s: 4, vistazo_frenado_s: 1, bloqueo_cortos_s: [25, 50, 100], bloqueo_enfriar_s: [60, 60, 60] });
const LIM_TXT = 'Has alcanzado tu límite de uso. Inténtalo de nuevo más tarde.';
const logTiene = (re) => (store.log || []).some((l) => re.test(l));
const imagenes = () => ENVIOS.filter((e) => !e.video);
const videos = () => ENVIOS.filter((e) => e.video);
const tDe = (e) => parseFloat(e.t);
const archivosOk = () => {   // verdadOk SIN la cuenta de reenvíos (en los de freno total el reenvío del límite es lo esperado)
  const porV = new Map(items().map((i) => [i.prompt_video, i.id]));
  const porI = new Map(items().map((i) => [i.prompt_imagen, i.id]));
  for (const b of BAJADO) {
    const id = (/([^/]+?)__v\d+\.\w+$/.exec(b.final) || [0, '?'])[1];
    const de = b.verdad && (b.verdad.video ? porV.get(b.verdad.prompt) : porI.get(b.verdad.prompt));
    chequeo(de === id, `ARCHIVO EQUIVOCADO ${b.final} es de ${de}`);
  }
};
let toast = null;   // el aviso de límite de Flow (toast SIN role, como el real)
const ponerToast = () => { if (toast && toast.el.isConnected) toast.el.remove(); toast = aviso('', LIM_TXT); return toast; };
const sacarToast = () => { if (toast && toast.el.isConnected) toast.el.remove(); };
let tClic = 0;     // seg() del clic del envío perdido / del que choca con el límite
let GP = null;     // el envío perdido (arnés): GP.puestos = aparecieron sus tarjetas · GP.listo = terminaron
// el 1.er envío de ESE prompt sale con el toast y SIN tarjetas (→ «no salió nada» a los 4 s → vuelve a la cola); sus 3 tarjetas
// aparecen TARDE (a `ponerA` ms del clic: después de volver a la cola y antes del reenvío, que espera 25 s) y duran `dura` ms
function perdidoTarde(prompt, ponerA, dura) {
  let ya = false;
  FLOW.alEnviar = (g, info) => {
    if (ya || info.prompt !== prompt) return null;
    ya = true;
    return Object.assign({ marcadores: 'no', alClic: (G) => { GP = G; tClic = parseFloat(seg()); ponerToast(); setTimeout(sacarToast, 5000); if (ponerA) setTimeout(() => G.poner(), ponerA); } }, dura ? { dura } : {});
  };
}
async function dudosoSinReenvio(it, que) {   // al vencer la espera: dudoso (con el arreglo) o el 2.º envío (sin él)
  await hasta(() => prog(it.id).estado === 'dudoso' || (prog(it.id).g_img || {}).llegada || envDe(it) >= 2, 90e3, que + ': dudoso (con el arreglo) o el 2.º envío (sin él)');
  await esperar(2500);
  chequeo(envDe(it) === 1, que + ': la imagen salió ' + envDe(it) + ' veces (2 = el envío perdido + el reenvío: Flow la generó DOS veces)');
  chequeo(prog(it.id).estado === 'dudoso' || (prog(it.id).g_img || {}).llegada, que + ': tras las tarjetas tardías el ítem no quedó dudoso ni las tomó: ' + prog(it.id).estado);
  if (prog(it.id).estado === 'dudoso') chequeo(/tras volver a la cola por «no salió nada»/.test(String(prog(it.id).error || '')), que + ': motivo del dudoso: ' + String(prog(it.id).error || '').slice(0, 220));
}
async function terminaUnaVez(it, que) {   // Seguir → toma las tardías como suyas → video → termina con UN envío de cada prompt
  FLOW.alEnviar = null;
  sacarToast();
  if (estado() === 'pausa') {
    const r = await puente('seguir');
    chequeo(r && r.ok, que + ': Seguir del PUENTE: ' + JSON.stringify(r));
  }
  await hasta(() => estado() === 'terminado', 200e3, que + ': terminado');
  chequeo(envDe(it) === 1 && envDe(it, true) === 1, que + ': envíos: imagen ×' + envDe(it) + ' · video ×' + envDe(it, true) + ' (1 y 1)');
  chequeo(!store.frenoCuenta, que + ': FRENO DE CUENTA por un límite: ' + JSON.stringify(store.frenoCuenta || null).slice(0, 200));
  verdadOk();
  return 'imagen ×' + envDe(it) + ' · video ×' + envDe(it, true) + ' · ' + ((prog(it.id).g_img || {}).atrib || '-');
}
const colaG1 = (tanda) => ({ tanda, piezas: { c9: {} }, items: [
  { id: 'c9-B01', pieza: 'c9', carpeta: 'c9', tipo: 'video_broll', prompt_imagen: BR[0].split('\n')[0].replace(/^Nanobanana Pro: /, ''), prompt_video: BR[0].split('\n')[1].replace(/^Veo 3\.1: /, '') },
] });
const colaFV = () => ({ tanda: 'H97', piezas: { c9: {} }, items: [
  { id: 'c9-B01', pieza: 'c9', carpeta: 'c9', tipo: 'video_broll', prompt_imagen: 'Primer plano de una oreja con luz cálida, fondo desenfocado de living.', prompt_video: 'Static camera. Slow push-in on the ear.' },
  { id: 'c9-MAD', pieza: 'c9', carpeta: 'c9', tipo: 'imagen', prompt_imagen: 'Hombre mayor en un sillón de cuero con los ojos cerrados, gesto de molestia por un zumbido.' },
  { id: 'c9-DER', pieza: 'c9', carpeta: 'c9', tipo: 'imagen', derivada_de: 'c9-MAD', prompt_imagen: 'El mismo hombre mayor sonriendo aliviado en su sillón, luz cálida de la tarde.' },
] });
async function frenarCola(curso) {
  const que = 'Frenar + cola --estado' + (curso ? ' (tardías en curso)' : ' (tardías terminadas)');
  let r = await puente('cargar_cola', { cola: colaG1('H98'), reemplazar: true });
  chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
  await CF.ajustarCfg(S, { a_la_vez: 3 });
  const it = items()[0];
  FAV.add(it.prompt_imagen);
  perdidoTarde(it.prompt_imagen, 13000, curso ? 32000 : 3000);   // aparecen a los 13 s; terminan a los 16 s o a los ~45 s
  await panel('empezar');
  await hasta(() => logTiene(/↻ .*vuelve a la cola/), 40e3, '«↻ … vuelve a la cola» (no salió nada a los ~10 s)');
  r = await panel('frenar');
  await hasta(() => estado() === 'frenado', 15e3, 'frenada');
  await hasta(() => GP && (curso ? GP.puestos : GP.listo), 30e3, 'las 3 tarjetas tardías aparecen' + (curso ? '' : ' y terminan') + ' (con la corrida frenada)');
  const c0 = (store.cola || {}).corrida;
  // la corrida es el sello del MINUTO (CF.sello): en la prueba todo pasa dentro del mismo minuto y la corrida quedaría igual (la
  // base pasaba o fallaba según el reloj). Leandro hace Frenar + `cola --estado` + Empezar un minuto (o más) después → corrida nueva
  const CFsw = SW.actual.ctx.ColaFlow;
  const sello0 = CFsw.sello;
  CFsw.sello = (d = new Date()) => sello0(new Date(d.getTime() + 60e3));
  try {
    r = await puente('cargar_cola', { cola: colaG1('H98'), pieza: 'c9', estado: { [it.id]: { estado: 'pendiente', variantes: [] } } });
  } finally { CFsw.sello = sello0; }
  chequeo(r && r.ok, 'cargar_cola --pieza c9 --estado: ' + JSON.stringify(r));
  chequeo((store.cola || {}).corrida && (store.cola || {}).corrida !== c0, 'la corrida no cambió al volver a cargar la cola (la prueba no prueba nada): ' + c0);
  chequeo(parseFloat(seg()) - tClic < 23, 'ya pasó casi toda la espera antes de Empezar (la prueba no prueba nada): ' + (parseFloat(seg()) - tClic).toFixed(1) + ' s');
  r = await panel('empezar');
  chequeo(r && r.ok, 'Empezar tras cargar la cola: ' + JSON.stringify(r));
  await dudosoSinReenvio(it, que);
  if (curso) {
    chequeo(!GP.listo || envDe(it) === 1, que + ': las tardías ya habían terminado al reenviar (la prueba no prueba «en curso»)');
    return await terminaUnaVez(it, que);
  }
  // terminadas: el dudoso frena todo (H2 v2d) y queda para Leandro; nada más sale
  await esperar(5000);
  chequeo(prog(it.id).estado === 'dudoso', que + ': no quedó dudoso: ' + prog(it.id).estado);
  chequeo(envDe(it) === 1 && envDe(it, true) === 0, que + ': con el dudoso salió algo: imagen ×' + envDe(it) + ' · video ×' + envDe(it, true));
  chequeo(!store.frenoCuenta, que + ': FRENO DE CUENTA por un límite: ' + JSON.stringify(store.frenoCuenta || null).slice(0, 200));
  FLOW.alEnviar = null;
  return 'imagen ×' + envDe(it) + ' · dudoso para Leandro';
}
const quietoEn = (desde, hasta, que) => {   // ningún envío NUEVO entre esos segundos (desde el clic que chocó con el límite)
  const n = ENVIOS.filter((e) => tDe(e) > desde && tDe(e) < hasta);
  chequeo(!n.length, que + ': ' + n.length + ' envío(s) en plena espera por el límite: ' + n.map((e) => (e.video ? 'VIDEO' : 'IMAGEN') + ' a ' + (tDe(e) - tClic).toFixed(1) + ' s del límite').join(', '));
};
const trasEspera = () => ENVIOS.filter((e) => tDe(e) > tClic + 0.5);   // (M1, como escenarios_rb.js) los envíos después del clic del límite
const lineaEnvios = (l) => l.map((e) => (e.video ? 'V' : 'I') + '@' + (tDe(e) - tClic).toFixed(1)).join(' ');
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

const E = {
  async 'g1-tardia-f5'() {   // H1: las tardías aparecen y terminan · F5 · Seguir del puente → al vencer la espera NO se reenvía
    await cargar({ broll: 1 });
    const it = items()[0];
    perdidoTarde(it.prompt_imagen, 13000, 3000);   // «no salió nada» a los ~10 s (espera_arranque_s del arnés); aparecen a los 13 s y terminan a los 16 s
    await panel('empezar');
    await hasta(() => logTiene(/↻ .*vuelve a la cola/), 40e3, '«↻ … vuelve a la cola» (no salió nada a los ~10 s)');
    await hasta(() => GP && GP.listo, 30e3, 'las 3 tarjetas tardías aparecen y terminan');
    await esperar(1000);
    chequeo(envDe(it) === 1, 'antes del F5 la imagen ya salió ' + envDe(it) + ' veces');
    chequeo(parseFloat(seg()) - tClic < 23, 'ya pasó casi toda la espera antes del F5 (la prueba no prueba nada): ' + (parseFloat(seg()) - tClic).toFixed(1) + ' s');
    await recargar();
    await hasta(() => estado() === 'pausa', 8e3, 'pausa tras el F5');
    const r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del PUENTE tras el F5: ' + JSON.stringify(r));
    await dudosoSinReenvio(it, 'F5 (tardías terminadas)');
    return await terminaUnaVez(it, 'F5 (tardías terminadas)');
  },
  async 'g1-tardia-f5-curso'() {   // H1: las tardías siguen EN CURSO cuando vence la espera (tras el F5 no hay foto de la grilla)
    await cargar({ broll: 1 });
    const it = items()[0];
    perdidoTarde(it.prompt_imagen, 13000, 32000);   // aparecen a los 13 s y terminan a los ~45 s (el reenvío, a los ~26-30 s)
    await panel('empezar');
    await hasta(() => logTiene(/↻ .*vuelve a la cola/), 40e3, '«↻ … vuelve a la cola» (no salió nada a los ~10 s)');
    await hasta(() => GP && GP.puestos, 30e3, 'las 3 tarjetas tardías aparecen (en curso)');
    await esperar(1000);
    await recargar();
    await hasta(() => estado() === 'pausa', 8e3, 'pausa tras el F5');
    const r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del PUENTE tras el F5: ' + JSON.stringify(r));
    await dudosoSinReenvio(it, 'F5 (tardías en curso)');
    chequeo(!GP.listo || envDe(it) === 1, 'las tardías ya habían terminado al vencer la espera (la prueba no prueba «en curso»)');
    return await terminaUnaVez(it, 'F5 (tardías en curso)');
  },
  // H1: Frenar + `cola <T> --pieza c9 --estado` (misma tanda: corrida NUEVA, prog conservado) + Empezar, en la MISMA página.
  // Tardías ya TERMINADAS al reenviar: dudoso y queda para Leandro (criterio F1a en la misma página: una terminada no se toma por
  // identidad) · tardías EN CURSO: dudoso y las toma al terminar (identidad) → un envío de cada prompt
  async 'g1-tardia-frenar-cola'() { return await frenarCola(false); },
  async 'g1-tardia-frenar-cola-curso'() { return await frenarCola(true); },
  // (0.7.2 T5 · T3 Leandro #3; era H2 «freno total») el límite de las IMÁGENES sin nada nuestro en curso = BLOQUEO de las imágenes:
  // el VIDEO del UGC (ninguna imagen que generar) SALE en pleno bloqueo; ninguna imagen sale antes de la sonda (25 s); la sonda destraba
  async 'g1-freno-total-imagen'() {
    await cargar({ broll: 1, ugc: 1, aLaVez: 1 });
    const br = items().find((i) => i.tipo === 'video_broll');
    const ug = items().find((i) => i.tipo !== 'video_broll');
    perdidoTarde(br.prompt_imagen, 0);   // la imagen del b-roll: toast y ninguna tarjeta → «no salió nada» sin nada en curso
    await panel('empezar');
    await hasta(() => logTiene(/↻ .*vuelve a la cola/), 40e3, '«↻ … vuelve a la cola» (la imagen del b-roll no salió)');
    bloqDe('imagen', 'el límite de las imágenes');
    await hasta(() => envDe(ug, true) >= 1, 30e3, 'el video del UGC sale en pleno bloqueo de las imágenes');
    await esperar(Math.max(0, (tClic + 22 - parseFloat(seg())) * 1000));
    quietoTipo(false, tClic + 0.5, tClic + 22, 'bloqueo de las imágenes');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    const sonda = imagenes().filter((e) => tDe(e) > tClic + 0.5)[0];
    const vU = videos().find((e) => e.prompt === ug.prompt_video);
    chequeo(sonda && sonda.prompt === br.prompt_imagen && tDe(sonda) - tClic >= 24, 'la sonda (la imagen del b-roll a ≥ 25 s): ' + lineaEnvios(ENVIOS));
    chequeo(vU && sonda && tDe(vU) < tDe(sonda), 'el video del UGC esperó a la sonda de las imágenes (freno total): ' + lineaEnvios(ENVIOS));
    chequeo(envDe(br) === 2 && envDe(br, true) === 1 && envDe(ug, true) === 1, 'envíos: b-roll imagen ×' + envDe(br) + ' (2: perdida + sonda) video ×' + envDe(br, true) + ' · UGC video ×' + envDe(ug, true));
    chequeo(logTiene(/✓ se destrabó el límite de las imágenes en leannnroldan/), 'sin «✓ se destrabó el límite de las imágenes …»');
    sinCupos('bloqueo de las imágenes');
    chequeo(!store.frenoCuenta, 'FRENO DE CUENTA por un límite');
    archivosOk();
    return 'video del UGC a ' + (vU ? (tDe(vU) - tClic).toFixed(1) : '?') + ' s · sonda a ' + (sonda ? (tDe(sonda) - tClic).toFixed(1) : '?') + ' s del límite';
  },
  // (0.7.2 T5 · T3 Leandro #3; era H2) el límite de los VIDEOS (B) sin nada nuestro en curso = BLOQUEO de los videos: la derivada
  // DER (se habilita al elegir MAD) SALE en pleno bloqueo; ningún video antes de la sonda (el de B, a ≥ 25 s)
  async 'g1-freno-total-video'() {
    let r = await puente('cargar_cola', { cola: colaFV(), reemplazar: true });
    chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
    await CF.ajustarCfg(S, { a_la_vez: 3 });
    const de = (id) => items().find((i) => i.id === id);
    const [B, MAD, DER] = ['c9-B01', 'c9-MAD', 'c9-DER'].map(de);
    FAV.add(B.prompt_imagen);
    FAV.add(DER.prompt_imagen);   // MAD la elige Leandro con el número
    videoDeBPerdido(B, MAD);   // el video de B: toast y ninguna tarjeta → bloqueo de los videos (25 s)
    r = await panel('empezar');
    await hasta(() => logTiene(/↻ .*vuelve a la cola/), 60e3, '«↻ … vuelve a la cola» (el video de B no salió)');
    bloqDe('video', 'el límite de los videos');
    await hasta(() => ((store.opciones || {}).items || []).some((o) => o.id === MAD.id), 30e3, 'MAD espera la elección');
    r = await panel('elegir', { item: MAD.id, n: 1 });
    chequeo(r && r.ok, 'elegir ' + MAD.id + ': ' + JSON.stringify(r));
    await hasta(() => !!prog(MAD.id).elegida, 20e3, MAD.id + ' elegida (DER ya puede salir)');
    chequeo(parseFloat(seg()) - tClic < 15, 'MAD se eligió tarde (la prueba no prueba nada): ' + (parseFloat(seg()) - tClic).toFixed(1) + ' s');
    await hasta(() => envDe(DER) >= 1, 20e3, 'la derivada sale en pleno bloqueo de los videos');
    await esperar(Math.max(0, (tClic + 22 - parseFloat(seg())) * 1000));
    quietoTipo(true, tClic + 0.5, tClic + 22, 'bloqueo de los videos');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    const sonda = videos().filter((e) => tDe(e) > tClic + 0.5)[0];
    const ed = ENVIOS.find((e) => !e.video && e.prompt === DER.prompt_imagen);
    chequeo(sonda && sonda.prompt === B.prompt_video && tDe(sonda) - tClic >= 24, 'la sonda (el video de B a ≥ 25 s): ' + lineaEnvios(ENVIOS));
    chequeo(ed && sonda && tDe(ed) < tDe(sonda), 'la derivada esperó a la sonda de los videos (freno total): ' + lineaEnvios(ENVIOS));
    chequeo(envDe(B) === 1 && envDe(MAD) === 1 && envDe(DER) === 1 && envDe(B, true) === 2, 'envíos: B imagen ×' + envDe(B) + ' video ×' + envDe(B, true) + ' (2: perdido + sonda) · MAD ×' + envDe(MAD) + ' · DER ×' + envDe(DER));
    chequeo(logTiene(/✓ se destrabó el límite de los videos en leannnroldan/), 'sin «✓ se destrabó el límite de los videos …»');
    sinCupos('bloqueo de los videos');
    chequeo(!store.frenoCuenta, 'FRENO DE CUENTA por un límite');
    archivosOk();
    return 'la derivada a ' + (ed ? (tDe(ed) - tClic).toFixed(1) : '?') + ' s · sonda a ' + (sonda ? (tDe(sonda) - tClic).toFixed(1) : '?') + ' s del límite';
  },
  // triaje de la rev2c (f1b-memoria-frenar-empezar / f1b-memoria-vieja rojas con carga): Frenar y Empezar SEGUIDOS con el límite
  // abierto. La corrida todavía se está desmontando (corriendo, parar puesto, LIM vivo) y el Empezar caía en la rama «Seguir del
  // panel con el límite: pruebo ya» → adelantaba la espera (hasta = ahora, y así quedaba guardada en limMem) y devolvía ok sin
  // arrancar nada: la corrida quedaba FRENADA y el próximo Empezar mandaba la prueba ya, en plena espera. (0.7.2 T5) lo mismo con
  // el BLOQUEO: la rama es «Seguir del panel con el bloqueo: mando ya» (limpiarBloq) y la memoria, bloqMem
  // ---- (revisión RB, M1) al VENCER la espera: UNA prueba (de cualquier tipo) para TODOS los límites abiertos. (0.7.2 T3 · T5) ya no:
  // cada clave del bloqueo (limite:imagen|video@cuenta) tiene SU sonda y el otro tipo no espera nada. Copiados de escenarios_rb.js
  // (v2t-revB, rb-otro-tipo-rafaga · rb-toast-sin-pendiente), reescritos para T5
  // (0.7.2 T5) bloqueo de los VIDEOS (sin nada en curso: la imagen de MAD sale rápido) y 3 derivadas habilitadas en él → las 3 SALEN en
  // pleno bloqueo (antes, M1: esperaban la prueba y salían de a una); ningún video antes de la sonda (el de B, a ≥ 25 s), que destraba
  async 'g1-m1-otro-tipo-rafaga'() {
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
  async 'g1-m1-toast-sin-pendiente'() {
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
  async 'g1-frenar-empezar-ya'() {
    await cargar({ broll: 1 });
    const it = items()[0];
    perdidoTarde(it.prompt_imagen, 0);   // toast y ninguna tarjeta → «no salió nada» → vuelve a la cola, espera 25 s
    await panel('empezar');
    await hasta(() => logTiene(/↻ .*vuelve a la cola/), 40e3, '«↻ … vuelve a la cola»');
    await hasta(() => !toast || !toast.el.isConnected, 10e3, 'Flow sacó el toast');
    chequeo(parseFloat(seg()) - tClic < 20, 'ya pasó casi toda la espera antes de Frenar (la prueba no prueba nada): ' + (parseFloat(seg()) - tClic).toFixed(1) + ' s');
    let r = await panel('frenar');
    chequeo(r && r.ok, 'Frenar: ' + JSON.stringify(r));
    r = await panel('empezar');   // sin esperar «frenado»: Leandro toca los dos seguidos
    chequeo(r && r.ok, 'Empezar en seguida tras Frenar: ' + JSON.stringify(r));
    chequeo(!logTiene(/Seguir del panel con el (límite: pruebo ya|bloqueo: mando ya)/), 'el Empezar tras Frenar se tomó como «Seguir del panel con el bloqueo: mando ya» (adelanta la sonda)');
    await hasta(() => imagenes().length >= 2, 60e3, '2.ª imagen (la corrida siguió tras el Empezar)');
    const dt = imagenes()[1] ? tDe(imagenes()[1]) - tClic : -1;
    chequeo(dt >= 24, 'la 2.ª imagen (la sonda) salió a ' + dt.toFixed(1) + ' s del límite (debía esperar ≥ 25 s)');
    chequeo(logTiene(/⏳ recupero el bloqueo que había antes de cortar \(recarga · F5 · Frenar\)/), 'el Empezar no recuperó el bloqueo de bloqMem');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(envDe(it) === 2 && envDe(it, true) === 1, 'envíos: imagen ×' + envDe(it) + ' (2: la perdida + la prueba) · video ×' + envDe(it, true));
    chequeo(!store.frenoCuenta, 'FRENO DE CUENTA por un límite');
    archivosOk();
    return 'la 2.ª imagen a ' + dt.toFixed(1) + ' s del límite';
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
    console.log('LOG\n  ' + (store.log || []).slice(-40).join('\n  '));
    console.log('NOTAS ' + NOTAS.join(' | ').slice(0, 1200));
  }
  console.log(`VEREDICTO ${MODO} ${FALLAS.length ? 'FALLA' : 'OK'} · ${resumen || ''}` + (FALLAS.length ? '\n  - ' + [...new Set(FALLAS)].slice(0, 10).join('\n  - ') : ''));
  process.exit(0);
})();
