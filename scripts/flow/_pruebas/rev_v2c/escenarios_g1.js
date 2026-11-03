// ---------------- escenarios G1 (28-10, cola-flow 0.6.1 · arreglo Opus G1 de la revisión): el LÍMITE de uso de Flow.
//  · H1 (alta) el anti-duplicado del envío que volvió a la cola por «no salió nada» (F1a, PERDIDOS) vivía sólo en RAM y atado a la
//    corrida: con un F5 en plena espera, o Frenar + `cola --estado` + Empezar (corrida nueva), unas tarjetas TARDÍAS del envío
//    perdido no frenaban el reenvío → el mismo prompt generaba dos veces. Ahora el envío perdido queda en prog[id].perdido_img|_vid.
//      g1-tardia-f5            las tardías aparecen y TERMINAN, F5, Seguir → al vencer la espera: dudoso (no 2.º envío) y las toma
//      g1-tardia-f5-curso      las tardías siguen EN CURSO al reenvío (tras el F5 no hay foto: se cuentan) → dudoso; las toma al terminar
//      g1-tardia-frenar-cola   Frenar + volver a cargar la cola con su estado (corrida nueva) + Empezar, tardías terminadas →
//                              dudoso para Leandro (criterio F1a en la misma página), no 2.º envío
//      g1-tardia-frenar-cola-curso   ídem con las tardías en curso → dudoso; las toma al terminar (identidad), un envío de cada uno
//  · H2 (media) el límite iba POR TIPO: con el de las imágenes salían videos (y al revés). Regla de Leandro: «límite de uso» =
//    esperar y reintentar SIN mandar NADA mientras dura → con un límite de cualquier tipo no sale ningún envío nuevo; al vencer, la prueba.
//      g1-freno-total-imagen   límite de las IMÁGENES con el video de una ya elegida listo → 0 envíos durante la espera; después la prueba
//      g1-freno-total-video    límite de los VIDEOS con una imagen (derivada recién habilitada) lista → 0 envíos durante la espera
//  · revisión RB, M1: al VENCER la espera salía el OTRO tipo en ráfaga sin prueba (y un límite sin nada de su tipo por mandar no se
//    cerraba nunca) → UNA prueba para todos los límites abiertos, lo demás espera su resultado (terminada)
//      g1-m1-otro-tipo-rafaga     límite de los VIDEOS + 3 derivadas habilitadas en la espera → al vencer, una a la vez (≥ 5 s)
//      g1-m1-toast-sin-pendiente  el aviso con la ÚLTIMA imagen (sale bien) → al vencer, un video de prueba; el límite se cierra
//  · triaje rev2c: g1-frenar-empezar-ya   Frenar y Empezar SEGUIDOS con el límite abierto → el Empezar espera a que termine de
//    frenar y arranca (antes: «pruebo ya», ok sin arrancar nada, la corrida frenada y la espera adelantada en limMem)
// Misma forma que escenarios_f1a.js sobre el MISMO arnés (arnes_v2c.js). Se corren con maqueta_g1.js. FALLA = hallazgo abierto.
Object.assign(V2J, { limite_esperas_s: [25, 50, 100], limite_nada_s: 4, limite_cartel_s: 6, limite_tope_s: 600, limite_olvido_s: 60,
  limite_ritmo: { inicio_s: 2, factor: 2, tope_s: 8, aflojar_tras: 2 }, recordatorio_generando_s: 4, vistazo_frenado_s: 1 });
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
  async 'g1-freno-total-imagen'() {   // H2: límite de las IMÁGENES (i2) con el video de i1 (ya elegida) listo → 0 envíos mientras dura
    await cargar({ broll: 2 });
    const [i1, i2] = items();
    perdidoTarde(i2.prompt_imagen, 0);   // i2: toast y ninguna tarjeta (nunca aparecen) → límite de las imágenes, espera 25 s
    await panel('empezar');
    await hasta(() => logTiene(/↻ .*vuelve a la cola/), 40e3, '«↻ … vuelve a la cola» (la imagen de i2 no salió)');
    await hasta(() => !!prog(i1.id).elegida, 30e3, 'la imagen de i1 elegida: su video queda listo para salir');
    chequeo(parseFloat(seg()) - tClic < 15, 'i1 se eligió tarde (la prueba no prueba nada): ' + (parseFloat(seg()) - tClic).toFixed(1) + ' s');
    await esperar(Math.max(0, (tClic + 22 - parseFloat(seg())) * 1000));
    quietoEn(tClic + 0.5, tClic + 22, 'límite de las imágenes');
    chequeo(!videos().length, 'el video de i1 salió con las imágenes en límite: ' + videos().map((e) => (tDe(e) - tClic).toFixed(1) + ' s').join(', '));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    const tras = ENVIOS.filter((e) => tDe(e) > tClic + 0.5);
    chequeo(tras[0] && !tras[0].video && tras[0].prompt === i2.prompt_imagen, 'al vencer la espera no salió primero la PRUEBA (la imagen de i2): ' + tras.slice(0, 3).map((e) => (e.video ? 'video' : 'imagen') + '@' + (tDe(e) - tClic).toFixed(1)).join(', '));
    chequeo(envDe(i1) === 1 && envDe(i2) === 2 && envDe(i1, true) === 1 && envDe(i2, true) === 1, 'envíos: i1 imagen ×' + envDe(i1) + ' video ×' + envDe(i1, true) + ' · i2 imagen ×' + envDe(i2) + ' (2: perdida + prueba) video ×' + envDe(i2, true));
    chequeo(logTiene(/Flow volvió a dejar generar las imágenes/), 'sin «Flow volvió a dejar generar las imágenes»');
    chequeo(!store.frenoCuenta, 'FRENO DE CUENTA por un límite');
    archivosOk();
    return 'primer video a ' + (videos()[0] ? (tDe(videos()[0]) - tClic).toFixed(1) : '?') + ' s del límite · envíos ' + ENVIOS.length;
  },
  async 'g1-freno-total-video'() {   // H2: límite de los VIDEOS (B) y la derivada DER se habilita (Leandro elige MAD) → 0 envíos mientras dura
    let r = await puente('cargar_cola', { cola: colaFV(), reemplazar: true });
    chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
    await CF.ajustarCfg(S, { a_la_vez: 3 });
    const de = (id) => items().find((i) => i.id === id);
    const [B, MAD, DER] = ['c9-B01', 'c9-MAD', 'c9-DER'].map(de);
    FAV.add(B.prompt_imagen);
    FAV.add(DER.prompt_imagen);   // MAD la elige Leandro con el número
    perdidoTarde(B.prompt_video, 0);   // el video de B: toast y ninguna tarjeta → límite de los videos, espera 25 s
    r = await panel('empezar');
    await hasta(() => logTiene(/↻ .*vuelve a la cola/), 60e3, '«↻ … vuelve a la cola» (el video de B no salió)');
    await hasta(() => ((store.opciones || {}).items || []).some((o) => o.id === MAD.id), 30e3, 'MAD espera la elección');
    r = await panel('elegir', { item: MAD.id, n: 1 });
    chequeo(r && r.ok, 'elegir ' + MAD.id + ': ' + JSON.stringify(r));
    await hasta(() => !!prog(MAD.id).elegida, 20e3, MAD.id + ' elegida (DER ya podría salir)');
    chequeo(parseFloat(seg()) - tClic < 15, 'MAD se eligió tarde (la prueba no prueba nada): ' + (parseFloat(seg()) - tClic).toFixed(1) + ' s');
    await esperar(Math.max(0, (tClic + 22 - parseFloat(seg())) * 1000));
    quietoEn(tClic + 0.5, tClic + 22, 'límite de los videos');
    chequeo(envDe(DER) === 0, 'la derivada salió con los videos en límite');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(envDe(B) === 1 && envDe(MAD) === 1 && envDe(DER) === 1 && envDe(B, true) === 2, 'envíos: B imagen ×' + envDe(B) + ' video ×' + envDe(B, true) + ' (2: perdido + prueba) · MAD ×' + envDe(MAD) + ' · DER ×' + envDe(DER));
    chequeo(logTiene(/Flow volvió a dejar generar los videos/), 'sin «Flow volvió a dejar generar los videos»');
    chequeo(!store.frenoCuenta, 'FRENO DE CUENTA por un límite');
    archivosOk();
    const ed = ENVIOS.find((e) => !e.video && e.prompt === DER.prompt_imagen);
    return 'la derivada a ' + (ed ? (tDe(ed) - tClic).toFixed(1) : '?') + ' s del límite · envíos ' + ENVIOS.length;
  },
  // triaje de la rev2c (f1b-memoria-frenar-empezar / f1b-memoria-vieja rojas con carga): Frenar y Empezar SEGUIDOS con el límite
  // abierto. La corrida todavía se está desmontando (corriendo, parar puesto, LIM vivo) y el Empezar caía en la rama «Seguir del
  // panel con el límite: pruebo ya» → adelantaba la espera (hasta = ahora, y así quedaba guardada en limMem) y devolvía ok sin
  // arrancar nada: la corrida quedaba FRENADA y el próximo Empezar mandaba la prueba ya, en plena espera
  // ---- (revisión RB, M1) al VENCER la espera: UNA prueba (de cualquier tipo) para TODOS los límites abiertos y lo demás espera su
  // RESULTADO (sus tarjetas terminan); el límite de un tipo sin nada de ese tipo por mandar se cierra con esa prueba. Copiados de
  // escenarios_rb.js (v2t-revB, rb-otro-tipo-rafaga · rb-toast-sin-pendiente) con los mismos chequeos
  async 'g1-m1-otro-tipo-rafaga'() {   // límite de los VIDEOS; durante la espera se habilitan 3 derivadas → al vencer, ¿UNA prueba o 3 imágenes en ráfaga?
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
    // la regla: al vencer, UNA prueba y lo demás espera su resultado (una imagen tarda 7 s en el arnés)
    chequeo(gap >= 5, 'al vencer el límite de los VIDEOS salieron ' + t.filter((e) => tDe(e) < tDe(t[0]) + 5).length + ' envíos en ' + gap.toFixed(1) + ' s sin esperar el resultado del primero (ninguno marcado PRUEBA: ' + pruebaLog.length + ' «envío de PRUEBA» en el log) · ' + lineaEnvios(t.slice(0, 5)));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(envDe(B, true) === 2 && Ds.every((x) => envDe(x) === 1) && envDe(MAD) === 1, 'envíos: B video ×' + envDe(B, true) + ' (2: el perdido + el reenvío) · derivadas ' + Ds.map((x) => envDe(x)).join('/') + ' · MAD ×' + envDe(MAD));
    chequeo(!run().limite, 'quedó un límite abierto al terminar: ' + JSON.stringify(run().limite).slice(0, 160));
    return 'tras la espera: ' + lineaEnvios(trasEspera().slice(0, 6)) + ' · PRUEBA en log: ' + pruebaLog.length;
  },
  async 'g1-m1-toast-sin-pendiente'() {   // el aviso aparece con la ÚLTIMA imagen (que sale bien): límite de las imágenes sin imágenes por mandar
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
    const cerro = logTiene(/Flow volvió a dejar generar las imágenes|cierro el límite de las imágenes/);
    chequeo(cerro || !run().limite, 'el límite de las imágenes nunca se cerró (run.limite al terminar: ' + JSON.stringify(run().limite || null).slice(0, 160) + ')');
    archivosOk();
    return 'límite anotado: ' + ((lim0 && lim0.tipo) || '?') + ' · videos ' + lineaEnvios(v) + ' · cerró: ' + cerro;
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
    chequeo(!logTiene(/Seguir del panel con el límite: pruebo ya/), 'el Empezar tras Frenar se tomó como «Seguir del panel con el límite: pruebo ya» (adelanta la espera y no arranca nada)');
    await hasta(() => imagenes().length >= 2, 60e3, '2.ª imagen (la corrida siguió tras el Empezar)');
    const dt = imagenes()[1] ? tDe(imagenes()[1]) - tClic : -1;
    chequeo(dt >= 24, 'la 2.ª imagen salió a ' + dt.toFixed(1) + ' s del límite (debía esperar ≥ 25 s)');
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
