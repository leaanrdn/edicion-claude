
// ---------------- escenarios de la LENTE «nombres» (revisor final, 26-10). Prefijo «lentenombres-».
// Se concatena con arnes_v2c.js (maqueta_lentenombres.js). Sólo ganchos del arnés (FLOW.alEnviar → {marcadores, dura, alClic},
// FLOW.demoraBajada, FLOW.alCalidad, FLOW.demoraFin, RELOJ) y parches locales a la página falsa; el código de la extensión NO se toca.
// Pregunta: ¿un archivo con nombre equivocado / sin nombre de la cola, una tarjeta bajada 2 veces, o tarjetas de un ítem cruzadas con las de otro?
function resumenN() {   // qué archivo salió con qué nombre y de QUÉ ítem es en verdad
  const porV = new Map(items().map((i) => [i.prompt_video, i.id]));
  const porI = new Map(items().map((i) => [i.prompt_imagen, i.id]));
  return BAJADO.map((b) => b.final.split('/').pop() + '←' + String((b.verdad && (b.verdad.video ? porV.get(b.verdad.prompt) : porI.get(b.verdad.prompt))) || '?').slice(0, 14)).join(' ');
}
function limpioN(esperados) {   // misma vara que limpio()/limpioAdv() de los grupos
  const claves = BAJADO.map((b) => (b.verdad || {}).clave);
  const rep = claves.filter((k, i) => k && claves.indexOf(k) !== i);
  chequeo(!rep.length, 'la MISMA tarjeta se bajó 2 veces: ' + rep.join(','));
  const sinNombre = BAJADO.filter((b) => !/__v\d+\.\w+$/.test(b.final));
  chequeo(!sinNombre.length, 'archivo SIN el nombre de la cola: ' + sinNombre.map((b) => b.final).join(','));
  if (esperados != null) chequeo(BAJADO.length === esperados, 'archivos ' + BAJADO.length + ' (esperaba ' + esperados + ')');
  verdadOk();
  return 'archivos ' + BAJADO.length + ': ' + resumenN();
}
const poner = (G, i) => { $('#grilla').prepend(G.tiles[i]); NOTAS.push(seg() + ' marcador ' + i + ' del envío ' + G.g); };
const E = {
  // N1: la etiqueta corta (CF.etiqueta) de TODAS las imágenes de una cola de tanda es «IMG» (c6-IMG-Cocina → «IMG»): con 2 imágenes
  // esperando elección, el panel y las insignias de Flow (IMG·1, IMG·2, IMG·3) son idénticas para las dos → Leandro no sabe de cuál ítem es cada tarjeta.
  async 'lentenombres-etiquetas-img'() {
    const IMG1 = 'c6-IMG-Cocina';
    const IMG2 = 'c6-IMG-Patio';
    const cola = { tanda: 'H29', piezas: { c6: {} }, items: [
      { id: IMG1, pieza: 'c6', carpeta: 'c6', tipo: 'imagen', prompt_imagen: 'Mujer argentina de 45 años en su cocina, frasco de vidrio sobre la mesada, luz de mañana.' },
      { id: IMG2, pieza: 'c6', carpeta: 'c6', tipo: 'imagen', prompt_imagen: 'Mujer argentina de 50 años regando las plantas del patio, luz de tarde.' }] };
    let r = await puente('cargar_cola', { cola, reemplazar: true });
    chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
    await CF.ajustarCfg(S, { a_la_vez: 2 });
    FAV.clear();
    r = await puente('empezar');
    chequeo(r && r.ok, 'empezar: ' + JSON.stringify(r));
    await hasta(() => [IMG1, IMG2].every((id) => (prog(id).g_img || {}).completo) && ((store.opciones || {}).items || []).length === 2, 60e3, 'las 2 imágenes esperan elección');
    await esperar(1500);
    const et = ((store.opciones || {}).items || []).map((o) => o.etiqueta);
    const ins = [...d.querySelectorAll('[data-cola-flow]')].map((x) => x.textContent.trim()).filter(Boolean);
    chequeo(new Set(et).size === et.length, 'el panel ofrece la elección de 2 ítems DISTINTOS con la misma etiqueta: ' + et.join(' / '));
    chequeo(new Set(ins).size === ins.length, 'insignias repetidas sobre tarjetas de ítems distintos: ' + ins.join(' '));
    r = await panel('elegir', { item: IMG1, n: 1 });
    chequeo(r && r.ok, 'elegir 1: ' + JSON.stringify(r));
    r = await panel('elegir', { item: IMG2, n: 2 });
    chequeo(r && r.ok, 'elegir 2: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    return 'etiquetas ' + et.join('/') + ' · insignias ' + ins.join(' ') + ' · ' + limpioN(2);
  },
  // N2: la bajada se rinde por tiempo (Chrome tarda en terminar), el SW OLVIDA el nombre y el archivo llega después con el nombre de la cola;
  // el ítem quedó en «error» y al reintentarlo (prog nuevo: pierde `bajando`) la misma tarjeta se baja OTRA vez.
  async 'lentenombres-descarga-tarde-reintento'() {
    SELJ.ext.timeout_descarga_s = 4;
    await recargar();
    await cargar({ ugc: 1, aLaVez: 1 });
    FLOW.alEnviar = () => ({ dura: 2000 });
    FLOW.demoraFin = 9000;
    await panel('empezar');
    const U = items()[0];
    await hasta(() => prog(U.id).estado === 'error', 60e3, 'la bajada se rinde (error)');
    NOTAS.push(seg() + ' error: ' + String(prog(U.id).error || '').slice(0, 80));
    await hasta(() => estado() === 'terminado', 20e3, 'terminado con el ítem en error');
    await esperar(10e3);   // el archivo llega (Chrome terminó la descarga que la extensión ya había dado por muerta)
    FLOW.demoraFin = 0;
    chequeo(BAJADO.length === 1, 'tras el error debía haber 1 archivo en disco: ' + BAJADO.length);
    let r = await puente('reintentar', { items: [U.id] });
    chequeo(r && r.ok, 'reintentar: ' + JSON.stringify(r));
    r = await panel('empezar');
    chequeo(r && r.ok, 'empezar: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 90e3, 'terminado tras reintentar');
    return limpioN(3);   // 3 variantes: sin el duplicado serían 3 archivos (el v1 que llegó tarde + v2 y v3)
  },
  // N3: Leandro baja algo a mano de Flow mientras la cola espera su descarga: la descarga manual se queda el NOMBRE pendiente.
  async 'lentenombres-descarga-manual'() {
    await cargar({ ugc: 1, aLaVez: 1 });
    FLOW.demoraBajada = () => 1500;
    FLOW.alCalidad = (k) => { if (k === 1) bajar({ url: 'blob:https://flow.google.com/manual', mime: 'video/mp4', filename: 'Manual_Leandro.mp4', __verdad: { clave: 'a-mano', prompt: 'OTRO CLIP QUE BAJÓ LEANDRO A MANO', video: true } }); };
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    await esperar(2500);
    return limpioN(4);   // 1 manual + las 3 variantes de la cola
  },
  // N4: Frenar con la descarga de U2 pedida y sin arrancar; al Empezar se baja U1 y despejarPendientes OLVIDA el nombre de U2 por viejo (> 20 s).
  // La descarga de U2 llega tarde (Chrome por fin la toma) mientras el nombre de U1 está pendiente: se lo lleva (archivos cruzados).
  async 'lentenombres-pendiente-tardio'() {
    await cargar({ ugc: 2, aLaVez: 2 });
    FLOW.alEnviar = (g) => (g === 1 ? { dura: 16000 } : { dura: 9000 });
    FLOW.demoraBajada = (k) => (k === 1 ? 10000 : k === 2 ? 8000 : 120);
    let fr = null;
    FLOW.alCalidad = (k) => { if (k === 1) setTimeout(() => { fr = panel('frenar'); }, 200); };
    await panel('empezar');
    await hasta(() => fr, 90e3, 'Frenar tras pulsar la calidad de U2');
    await hasta(() => estado() === 'frenado', 15e3, 'frenado');
    await hasta(() => GENS.get(1) && GENS.get(1).listo, 60e3, 'U1 listo en Flow');
    NOTAS.push(seg() + ' nombres ' + JSON.stringify((store.nombres || []).map((n) => n.name.split('/').pop() + (n.dlId == null ? ' (pend)' : ' (dl)'))));
    RELOJ.off += 21e3;   // la pestaña ve el nombre de U2 con 21 s: «una descarga que no arrancó»
    const r = await panel('empezar');
    chequeo(r && r.ok, 'empezar: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    return limpioN(6);
  },
  // N4 en tiempo REAL (sin tocar el reloj de la pestaña): la descarga de U2 arranca 28 s después de pulsar la calidad.
  async 'lentenombres-pendiente-tardio-real'() {
    await cargar({ ugc: 2, aLaVez: 2 });
    FLOW.alEnviar = (g) => (g === 1 ? { dura: 16000 } : { dura: 9000 });
    FLOW.demoraBajada = (k) => (k === 1 ? 28000 : k === 2 ? 20000 : 120);
    let fr = null;
    FLOW.alCalidad = (k) => { if (k === 1) setTimeout(() => { fr = panel('frenar'); }, 200); };
    await panel('empezar');
    await hasta(() => fr, 90e3, 'Frenar tras pulsar la calidad de U2');
    await hasta(() => estado() === 'frenado', 15e3, 'frenado');
    await hasta(() => GENS.get(1) && GENS.get(1).listo, 60e3, 'U1 listo en Flow');
    const r = await panel('empezar');
    chequeo(r && r.ok, 'empezar: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    return limpioN(6);
  },
  // N5: Leandro toca «rehacé» en un ítem que espera elección y, en el mismo segundo, el número 2 de la lista vieja: la ELECCION queda en memoria
  // y se aplica sola a las imágenes NUEVAS (el ítem sigue con su video sin que Leandro haya mirado nada).
  async 'lentenombres-eleccion-vieja-rehace'() {
    await cargar({ broll: 1 });
    FAV.clear();
    const b = items()[0];
    await panel('empezar');
    await hasta(() => ((store.opciones || {}).items || []).length === 1, 60e3, 'espera elección');
    const seq0 = (prog(b.id).g_img || {}).seq;
    const pAlt = panel('alternar', { item: b.id });
    const rEl = await panel('elegir', { item: b.id, n: 2 });
    chequeo(rEl && rEl.ok, 'elegir: ' + JSON.stringify(rEl));
    const rAlt = await pAlt;
    chequeo(rAlt && rAlt.ok, 'alternar: ' + JSON.stringify(rAlt));
    await hasta(() => (prog(b.id).g_img || {}).seq !== seq0 && (prog(b.id).g_img || {}).completo, 60e3, 'imágenes nuevas listas');
    await esperar(4000);
    const p = prog(b.id);
    chequeo(!p.elegida, 'las imágenes NUEVAS se eligieron solas con el número viejo: ' + JSON.stringify(p.elegida));
    chequeo(!ENVIOS.some((e) => e.video), 'salió un VIDEO de una imagen que Leandro no vio');
    return 'elegida ' + JSON.stringify(p.elegida) + ' · videos ' + ENVIOS.filter((e) => e.video).length;
  },
  // N6: la imagen del sujeto se busca por NOMBRE con «contiene»: «sujeto» calza también con «sujeto2». Con 2 candidatas el desempate es «la que tiene ❤».
  async 'lentenombres-ref-subcadena'() {
    const t = d.createElement('div');
    t.className = 'tile';
    t.innerHTML = '<img data-media-id="suj2" src="https://flow.google.com/asb/suj2=s512" alt="sujeto2"><button aria-label="Eliminar favorito">favorite</button><button aria-label="Más opciones">more</button>';
    $('#grilla').appendChild(t);
    // la lista de recursos de la maqueta pega el ícono «favorite» sin espacio ("sujeto2favorite"): en Flow real el ícono es otro bloque; se le pone el espacio
    new W.MutationObserver(() => d.querySelectorAll('#lb [role=option] i').forEach((i) => { if (!(i.previousSibling && i.previousSibling.nodeType === 3)) i.before(' '); })).observe(d.body, { childList: true, subtree: true });
    await cargar({ ugc: 1, aLaVez: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || ENVIOS.length > 0, 90e3, 'sale el 1.er envío');
    await hasta(() => estado() === 'terminado', 90e3, 'terminado');
    const e = ENVIOS[0] || {};
    chequeo(e.chips && e.chips.length === 1 && e.chips[0] === 'suj0', 'el video salió con la imagen ' + JSON.stringify(e.chips) + ' (la pedida se llama «sujeto» = suj0)');
    return 'chips ' + JSON.stringify(e.chips);
  },
  // N7: «a la vez» 2 y el envío A llega con 2 de sus 3 marcadores (identidad-parcial a los 3 s); su 3.er marcador aparece DESPUÉS, justo cuando B
  // (otro ítem) tiene 2 de los suyos: B ve «3 nuevas» = las suyas 2 + la de A y las toma por identidad → al terminar, B baja una tarjeta de A con su nombre.
  async 'lentenombres-parcial-tardio-cruza'() {
    await cargar({ ugc: 2, aLaVez: 2 });
    let GA = null;
    FLOW.alEnviar = (g) => (g === 1
      ? { marcadores: 'no', dura: 25000, alClic: (G) => { GA = G; G.puestos = true; poner(G, 0); poner(G, 1); setTimeout(() => completar(1), 25000); } }
      : { marcadores: 'no', dura: 14000, alClic: (G) => { G.puestos = true; poner(G, 0); poner(G, 1); setTimeout(() => poner(GA, 2), 400); setTimeout(() => poner(G, 2), 8000); setTimeout(() => completar(g), 14000); } });
    await panel('empezar');
    const [A, B] = items();
    // (final, 26-10) con el arreglo B ya no toma «3 nuevas» por identidad: o llega bien, o FRENA por ambiguo (nunca adivina)
    await hasta(() => (prog(B.id).g_vid && prog(B.id).g_vid.llegada) || (estado() === 'frenado' && /no sé cuáles son suyas/.test(run().msg || '')), 60e3, 'B llegó o frenó por ambiguo');
    NOTAS.push(seg() + ' atrib A ' + (prog(A.id).g_vid || {}).atrib + ' · B ' + (prog(B.id).g_vid || {}).atrib + ' · ' + estado());
    await hasta(() => BAJADO.length >= 3 || prog(B.id).estado === 'hecho' || estado() === 'pausa' || estado() === 'frenado', 90e3, 'B baja sus tarjetas');
    await esperar(2500);
    return limpioN(null);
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
    console.log('NOTAS ' + NOTAS.join(' | ').slice(0, 1800));
  }
  console.log(`VEREDICTO ${MODO} ${FALLAS.length ? 'FALLA' : 'OK'} · ${resumen || ''}` + (FALLAS.length ? '\n  - ' + [...new Set(FALLAS)].slice(0, 12).join('\n  - ') : ''));
  process.exit(0);
})();
