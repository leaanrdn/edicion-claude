// ---------------- escenarios v2g (27-10, cola-flow-v2h): RECARGAR la extensión desde el puente + SUBIR archivos (el
// producto sube solo si falta). Misma forma que escenarios_lentepausa.js sobre el MISMO arnés (arnes_v2c.js, con
// chrome.runtime.reload / chrome.tabs.reload falsos y FLOW.alFetch para fingir el /api/archivo del puente).
// Se corren con maqueta_v2g.js; prefijo «v2g-». Escenario en FALLA = hallazgo abierto.
// (0.6.1 F3, R1) `recargar` mira las pestañas de Flow antes del F5 (control.js traba): como en la extensión real, la instancia carga
// también mirar.js (contesta «señales») y tabs.sendMessage llega a TODOS los listeners (mismos dos parches que escenarios_v2l.js)
const SRC_MIRAR = fs.existsSync(EXT + 'mirar.js') ? fs.readFileSync(EXT + 'mirar.js', 'utf8') : '';
const nuevaInstancia0 = nuevaInstancia;
nuevaInstancia = function () {   // eslint-disable-line no-func-assign
  const C = nuevaInstancia0();
  delete W.__colaFlowMirar;
  if (SRC_MIRAR) W.eval('(function (chrome, setTimeout, setInterval, clearTimeout, clearInterval) {\n' + SRC_MIRAR + '\n})(window.__chromeInst, window.__tInst.setTimeout, window.__tInst.setInterval, window.__tInst.clearTimeout, window.__tInst.clearInterval);');
  return C;
};
aContenido = function (msg) {   // eslint-disable-line no-func-assign
  const I = INST.actual;
  if (!I || I.muerta || !I.onMsg.length) return Promise.reject(new Error('Could not establish connection. Receiving end does not exist.'));
  return new Promise((res) => {
    let done = false;
    let espera = false;
    const cb = (x) => { if (!done) { done = true; res(x); } };
    for (const f of [...I.onMsg]) {
      let r;
      try { r = f(msg, {}, cb); } catch (e) { NOTAS.push(seg() + ' listener roto: ' + e.message); }
      if (r === true) espera = true;
    }
    if (!espera && !done) res(undefined);
  });
};
const PNG = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==';   // 1×1
const CUENTA_TXT = 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.';   // (27-10 v2k) señal de DESAFÍO (el límite ya no frena)
const BR_PROD = 'Nanobanana Pro: Frasco gotero Mentra sobre una mesa de luz junto a la cama, luz cálida de velador.\nVeo 3.1: Slow push-in on the bottle.';
const UGC_PROD = (n) => Array.from({ length: n }, (_, i) => `[UGC, FEMALE, 45, ARGENTINIAN.] Mujer en su cocina con el gotero Mentra en la mano, toma ${i + 1}. Audioline: "Frase número ${i + 1} del bloque, distinta de las otras."`).join('\n\n');
const ARCHIVO_PEDIDO = [];   // lo que la extensión le pidió al «puente» por /api/archivo
const DROPS = [];            // cada drop que llegó a la página

// el «puente»: da el archivo (200) o lo niega (403), como puente_flow.py /api/archivo
function puenteArchivo(o = {}) {
  FLOW.alFetch = (url, body) => {
    if (url !== '/api/archivo') return null;
    ARCHIVO_PEDIDO.push(body && body.ruta);
    if (o.niega) return respuesta(403, { error: 'fuera de la lista blanca: ' + (body && body.ruta) });
    const nombre = String((body && body.ruta) || 'x.png').split('/').pop();
    return respuesta(200, { nombre, mime: 'image/png', b64: PNG, bytes: 68 });
  };
}
// Flow falsa que recibe el drop. modo: 'ok' (1 tarjeta con el nombre del archivo, ~0,9 s) · 'nada' (no aparece nunca) ·
// 'dos' (dos tarjetas nuevas sin nombre) · 'huella' (la tarjeta + Flow pone SOLA en la petición un chip de OTRA imagen)
function prepararDrop(modo) {
  d.addEventListener('drop', (e) => {
    const f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
    const n = DROPS.length + 1;
    DROPS.push({ t: seg(), nombre: f && f.name, envios: ENVIOS.length, img1Lista: !!(GENS.get(1) && GENS.get(1).listo), img1: !!GENS.get(1) });
    NOTAS.push(seg() + ' DROP ' + (f && f.name));
    if (modo === 'nada') return;
    const tarjeta = (k, alt) => {
      const t = d.createElement('div');
      t.className = 'tile';
      t.innerHTML = `<img data-media-id="${k}" src="https://flow.google.com/asb/${k}=s512" alt="${alt}"><button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button>`;
      $('#grilla').prepend(t);
    };
    setTimeout(() => {
      if (modo === 'dos') { tarjeta('upA' + n, 'Generated image'); tarjeta('upB' + n, 'Generated image'); return; }
      tarjeta('up' + n, String(f && f.name).replace(/\.[^.]+$/, ''));
      if (modo === 'huella') chip('https://flow.google.com/asb/otra9=s512');
    }, 900);
  });
}
const sinProducto = () => { const i = $('img[data-media-id=prod1]'); if (i) i.closest('.tile').remove(); };
async function cargarTexto(tipo, texto, aLaVez) {
  const r = await CF.cargarPegado(S, tipo === 'ugc' ? { tipo, texto, imagen: 'sujeto' } : { tipo, texto });
  chequeo(r && r.ok, 'cargar ' + tipo + ': ' + JSON.stringify(r));
  items().filter((i) => i.prompt_imagen).forEach((i) => FAV.add(i.prompt_imagen));
  await CF.ajustarCfg(S, { a_la_vez: aLaVez || 3 });
}
const logTiene = (re) => (store.log || []).some((l) => re.test(l));
const proy = () => W.location.origin + W.location.pathname;
async function rechazaRecargar(que, re) {
  const n0 = RECARGAS.ext.length;
  const r = await puente('recargar');
  chequeo(r && !r.ok && Array.isArray(r.en_vuelo) && r.en_vuelo.length, que + ': recargar NO se rechazó: ' + JSON.stringify(r));
  if (re) chequeo(r && re.test(r.error || ''), que + ': el motivo no dice ' + re + ': ' + JSON.stringify(r && r.error));
  await esperar(2500);
  chequeo(RECARGAS.ext.length === n0, que + ': se recargó igual (' + RECARGAS.ext.length + ')');
  chequeo(!store.recarga || store.recarga.estado !== 'pedida', que + ': quedó una recarga «pedida»');
  return r;
}
async function recargarYEsperar(que) {
  const r = await puente('recargar');
  chequeo(r && r.ok && r.recargando, que + ': recargar: ' + JSON.stringify(r));
  await hasta(() => store.recarga && store.recarga.estado === 'hecha', 15e3, que + ': recarga hecha');
  await esperar(1200);   // el content script nuevo (F5) termina de arrancar
  return r;
}
async function manoYLeandro(que, re, src) {   // espera «tu mano» con ese mensaje y Leandro pone el ingrediente y sigue
  await hasta(() => run().mano && estado() === 'espera', 90e3, que + ': pide la mano');
  chequeo(re.test(run().msg || ''), que + ': el pedido de mano dice «' + run().msg + '»');
  await rechazaRecargar(que + ' (esperando la mano)', /mano/);
  chip(src || 'https://flow.google.com/asb/prodL=s512');
  const r = await panel('seguir');
  chequeo(r && r.ok, que + ': Seguir del panel con la mano: ' + JSON.stringify(r));
}

const E = {
  async 'v2g-recargar-quieto'() {   // nada en vuelo: recarga + F5; la lista queda; el Empezar del puente va (regla 27-10 13:40)
    await cargar({ ugc: 2 });
    const de = MANIF.version;
    FLOW.versionNueva = '9.9.9';
    let f = await SW.actual.ctx.foto();
    chequeo(Array.isArray(f.ocupado) && !f.ocupado.length, 'foto.ocupado con la lista quieta: ' + JSON.stringify(f.ocupado));
    const r = await puente('recargar');
    chequeo(r && r.ok && r.recargando && r.de === de && r.pestanas === 1, 'recargar: ' + JSON.stringify(r));
    let r1 = await puente('empezar');   // dentro del 1,5 s: no arranca nada
    chequeo(r1 && !r1.ok && /recargando/.test(r1.error || ''), 'Empezar del puente DURANTE la recarga: ' + JSON.stringify(r1));
    r1 = await panel('empezar');
    chequeo(r1 && !r1.ok && /recargando/.test(r1.error || ''), 'Empezar del panel DURANTE la recarga: ' + JSON.stringify(r1));
    await hasta(() => store.recarga && store.recarga.estado === 'hecha', 15e3, 'recarga hecha');
    await esperar(1200);
    chequeo(RECARGAS.ext.length === 1, 'recargas de la extensión: ' + RECARGAS.ext.length + ' (1)');
    chequeo(RECARGAS.f5.length === 1 && RECARGAS.f5[0].id === 7, 'F5: ' + JSON.stringify(RECARGAS.f5));
    chequeo(items().length === 2, 'la lista no quedó: ' + items().length + ' ítems');
    // (27-10 v2p) antes: tras recargar, sólo panel y el puente rechazado. Regla 27-10 13:40: tras una recarga el puente SIGUE / EMPIEZA
    chequeo(!run().soloPanel, 'run.soloPanel tras recargar (regla 13:40: no): ' + JSON.stringify(run().soloPanel));
    const h = (store.recarga || {}).hecha || {};
    chequeo(h.version === '9.9.9' && h.pestanas === 1, 'recarga.hecha: ' + JSON.stringify(h));
    f = await SW.actual.ctx.foto();
    chequeo(f.recarga && f.recarga.estado === 'hecha' && f.recarga.de === de, 'foto.recarga: ' + JSON.stringify(f.recarga));
    for (const acc of ['empezar', 'seguir']) {
      const rp = await puente(acc);
      chequeo(rp && rp.ok, 'el PUENTE no pudo ' + acc + ' tras recargar (regla 13:40: sigue): ' + JSON.stringify(rp));
    }
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    verdadOk();
    return 'de ' + de + ' → ' + h.version + ' · F5 ' + RECARGAS.f5.length + ' · envíos ' + ENVIOS.length;
  },
  async 'v2g-recargar-corriendo'() {   // corriendo: recargar y subir se rechazan; la corrida sigue sola hasta el final
    await cargar({ ugc: 2 });
    puenteArchivo();
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 40e3, '1 envío');
    await rechazaRecargar('corriendo', /corriendo/);
    const rs = await puente('subir', { ruta: 'AVATARS/productoMentra.png' });
    chequeo(rs && !rs.ok && /vuelo/.test(rs.error || ''), 'subir con la corrida corriendo: ' + JSON.stringify(rs));
    chequeo(ARCHIVO_PEDIDO.length === 0, 'pidió el archivo igual: ' + ARCHIVO_PEDIDO.length);
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    chequeo(RECARGAS.ext.length === 0 && RECARGAS.f5.length === 0, 'recargó durante la corrida');
    verdadOk();
    return 'envíos ' + ENVIOS.length;
  },
  async 'v2g-recargar-pausa-generando'() {   // pausa con un video generándose → no; pausa ya sin nada → sí, y sólo el panel sigue
    await cargar({ ugc: 2, aLaVez: 1 });
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 40e3, '1 envío');
    await panel('pausa');
    await hasta(() => estado() === 'pausa', 15e3, 'pausa');
    const id = ENVIOS.length && items().find((i) => i.prompt_video === ENVIOS[0].prompt);
    await hasta(() => id && CF.sinCompletar(prog(id.id)) === 'está generando', 20e3, 'el envío llegó y se genera');
    await rechazaRecargar('pausa generando', /está generando/);
    await hasta(() => id && prog(id.id).vid_bajado, 90e3, 'lo que generaba se bajó en la pausa');
    await esperar(1500);
    const f = await SW.actual.ctx.foto();
    chequeo(Array.isArray(f.ocupado) && !f.ocupado.length, 'foto.ocupado en pausa sin nada: ' + JSON.stringify(f.ocupado));
    const n0 = ENVIOS.length;
    await recargarYEsperar('pausa sin nada');
    chequeo(RECARGAS.f5.length === 1, 'F5: ' + RECARGAS.f5.length);
    const rp = await puente('seguir');
    chequeo(rp && !rp.ok && /Leandro/.test(rp.error || ''), 'el PUENTE siguió tras recargar en pausa: ' + JSON.stringify(rp));
    await esperar(2000);
    chequeo(ENVIOS.length === n0, 'envíos sin el panel: +' + (ENVIOS.length - n0));
    const r = await panel('seguir');
    chequeo(r && r.ok, 'Seguir del panel: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 120e3, 'terminado');
    chequeo(ENVIOS.length === 2, 'envíos ' + ENVIOS.length + ' (2)');
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
  },
  async 'v2g-recargar-bajando'() {   // pausa con una descarga en curso (el «complete» tarda) → no se recarga
    await cargar({ ugc: 1, aLaVez: 1 });
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 40e3, '1 envío');
    await panel('pausa');
    await hasta(() => estado() === 'pausa', 15e3, 'pausa');
    FLOW.demoraFin = 12000;
    await hasta(() => BAJADO.length >= 1, 60e3, 'empezó a bajar');
    const r = await rechazaRecargar('bajando', /descarga|bajar/);
    FLOW.demoraFin = 30;
    await hasta(() => prog(items()[0].id).vid_bajado, 120e3, 'bajado');
    return 'motivo: ' + String((r && r.error) || '').slice(0, 140);
  },
  async 'v2g-recargar-freno'() {   // freno de cuenta: ni recargar ni subir; Leandro sigue desde el panel
    await cargar({ ugc: 2 });
    puenteArchivo();
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 40e3, '1 envío');
    const a = aviso('status', CUENTA_TXT);
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, 'freno de cuenta');
    await esperar(1500);
    await rechazaRecargar('freno de cuenta', /freno de cuenta/);
    const rs = await puente('subir', { ruta: 'AVATARS/productoMentra.png' });
    chequeo(rs && !rs.ok && /freno de cuenta/i.test(rs.error || ''), 'subir con freno de cuenta: ' + JSON.stringify(rs));
    chequeo(ARCHIVO_PEDIDO.length === 0, 'pidió el archivo con freno de cuenta');
    await seguirPanelHastaFin(a, 'tras el freno', 150e3);
    chequeo(RECARGAS.f5.length === 0, 'F5 con freno de cuenta');
    verdadOk();
    return 'envíos ' + ENVIOS.length;
  },
  async 'v2g-producto-broll'() {   // b-roll con el producto y el producto NO está en el proyecto: lo sube solo y lo pone
    sinProducto();
    puenteArchivo();
    prepararDrop('ok');
    await cargarTexto('broll', BR_PROD + '\n\n' + BR[1]);
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(DROPS.length === 1, 'drops ' + DROPS.length + ' (1)');
    chequeo(ARCHIVO_PEDIDO.length === 1 && ARCHIVO_PEDIDO[0] === 'AVATARS/productoMentra.png', 'archivo pedido: ' + JSON.stringify(ARCHIVO_PEDIDO));
    chequeo(DROPS[0] && DROPS[0].nombre === 'productoMentra.png', 'nombre del drop: ' + JSON.stringify(DROPS[0]));
    const it = items().find((i) => /Mentra/.test(i.prompt_imagen || ''));
    const env = ENVIOS.find((e) => e.prompt === it.prompt_imagen);
    chequeo(env && env.chips.includes('up1'), 'la imagen con el producto salió sin up1: ' + JSON.stringify(env && env.chips));
    const otro = ENVIOS.find((e) => e.prompt === items().find((i) => i !== it).prompt_imagen);
    chequeo(otro && !otro.chips.includes('up1'), 'la otra imagen llevó el producto: ' + JSON.stringify(otro && otro.chips));
    const ps = (store.productoSubido || {})[proy()];
    chequeo(ps && ps.ref && /up1$/.test(ps.ref.key || '') && !ps.subiendo, 'productoSubido: ' + JSON.stringify(ps));
    chequeo(logTiene(/subida automática/), 'el log no dice «la subida automática»');
    chequeo(!logTiene(/Falta tu mano/), 'pidió la mano');
    verdadOk();
    return 'envíos ' + ENVIOS.length + ' · drops ' + DROPS.length;
  },
  async 'v2g-producto-aroll'() {   // a-roll (UGC, Ingredientes) con el producto: lo sube UNA vez; el 2.º lo encuentra por su tarjeta
    sinProducto();
    puenteArchivo();
    prepararDrop('ok');
    await cargarTexto('ugc', UGC_PROD(2));
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(DROPS.length === 1, 'drops ' + DROPS.length + ' (1)');
    chequeo(ENVIOS.length === 2 && ENVIOS.every((e) => e.chips.includes('suj0') && e.chips.includes('up1')), 'chips de los envíos: ' + JSON.stringify(ENVIOS.map((e) => e.chips)));
    chequeo(!logTiene(/Falta tu mano/), 'pidió la mano');
    verdadOk();
    return 'chips ' + JSON.stringify(ENVIOS.map((e) => e.chips));
  },
  async 'v2g-producto-espera'() {   // una imagen NUESTRA generándose: no sube (se confundiría); sube cuando termina
    sinProducto();
    puenteArchivo();
    prepararDrop('ok');
    FLOW.alEnviar = (g) => (g === 1 ? { dura: 30000 } : {});
    await cargarTexto('broll', BR[0] + '\n\n' + BR_PROD);
    await panel('empezar');
    await hasta(() => DROPS.length >= 1, 120e3, 'el drop del producto');
    chequeo(DROPS[0] && DROPS[0].img1 && DROPS[0].img1Lista, 'subió el producto con la imagen 1 generándose: ' + JSON.stringify(DROPS[0]));
    chequeo(logTiene(/lo subo cuando terminen/), 'el log no dice que espera');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(DROPS.length === 1, 'drops ' + DROPS.length + ' (1)');
    const it = items().find((i) => /Mentra/.test(i.prompt_imagen || ''));
    const env = ENVIOS.filter((e) => e.prompt === it.prompt_imagen);
    chequeo(env.length === 1 && env[0].chips.includes('up1'), 'la imagen con el producto: ' + JSON.stringify(env.map((e) => e.chips)));
    chequeo(!logTiene(/Falta tu mano/), 'pidió la mano');
    verdadOk();
    return 'drop en ' + (DROPS[0] && DROPS[0].t) + ' · envíos ' + ENVIOS.length;
  },
  async 'v2g-producto-no-aparece'() {   // la subida nunca aparece (espera 4 s) → «Poné el producto» (la mano), sin reintentar
    V2J.subida_espera_s = 4;
    await recargar();   // el content nuevo lee los selectores con la espera corta
    sinProducto();
    puenteArchivo();
    prepararDrop('nada');
    await cargarTexto('broll', BR_PROD);
    await panel('empezar');
    await manoYLeandro('no aparece', /^Poné el producto/);
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(DROPS.length === 1, 'drops ' + DROPS.length + ' (1: sin reintento en la misma corrida)');
    chequeo(logTiene(/no apareció en 4 s/), 'el log no dice «no apareció en 4 s»');
    chequeo(ENVIOS.length >= 1 && ENVIOS[0].chips.includes('prodL'), 'la imagen salió sin el producto de Leandro: ' + JSON.stringify(ENVIOS[0] && ENVIOS[0].chips));
    const ps = (store.productoSubido || {})[proy()];
    chequeo(!ps || !ps.subiendo, 'productoSubido quedó «subiendo»: ' + JSON.stringify(ps));
    verdadOk();
    return 'mano: ' + String(ENVIOS.length);
  },
  async 'v2g-producto-puente-niega'() {   // el puente no da el archivo (fuera de la lista blanca) → la mano, sin drop
    sinProducto();
    puenteArchivo({ niega: true });
    prepararDrop('ok');
    await cargarTexto('broll', BR_PROD);
    await panel('empezar');
    await manoYLeandro('puente niega', /^Poné el producto/);
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(DROPS.length === 0, 'drops ' + DROPS.length + ' (0)');
    chequeo(ARCHIVO_PEDIDO.length === 1, 'pedidos del archivo ' + ARCHIVO_PEDIDO.length + ' (1)');
    chequeo(logTiene(/no lo subí solo \(no pude traer/), 'el log no dice por qué no lo subió');
    verdadOk();
    return 'envíos ' + ENVIOS.length;
  },
  async 'v2g-producto-dos-nuevas'() {   // tras el drop aparecen DOS tarjetas sin nombre → no adivina: la mano
    sinProducto();
    puenteArchivo();
    prepararDrop('dos');
    await cargarTexto('broll', BR_PROD);
    await panel('empezar');
    await manoYLeandro('dos nuevas', /^Poné el producto/);
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(DROPS.length === 1, 'drops ' + DROPS.length + ' (1)');
    chequeo(logTiene(/aparecieron 2 imágenes nuevas/), 'el log no dice «aparecieron 2 imágenes nuevas»');
    const ps = (store.productoSubido || {})[proy()];
    chequeo(!ps || !ps.ref, 'guardó un producto adivinado: ' + JSON.stringify(ps));
    verdadOk();
    return 'envíos ' + ENVIOS.length;
  },
  async 'v2g-producto-huella'() {   // el chip que quedó en la petición NO es la imagen subida → «revisalo» (la mano)
    sinProducto();
    puenteArchivo();
    prepararDrop('huella');
    await cargarTexto('broll', BR_PROD);
    await panel('empezar');
    await hasta(() => run().mano && estado() === 'espera', 90e3, 'pide la mano');
    chequeo(/revisalo/.test(run().msg || ''), 'el pedido de mano no dice «revisalo»: «' + run().msg + '»');
    chequeo(logTiene(/no calza con la imagen subida/), 'el log no dice que el chip no calza');
    const r = await panel('seguir');   // Leandro mira y sigue (deja el chip como está)
    chequeo(r && r.ok, 'Seguir del panel: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(DROPS.length === 1, 'drops ' + DROPS.length + ' (1)');
    verdadOk();
    return 'envíos ' + ENVIOS.length;
  },
  async 'v2g-subir-manual'() {   // `puente_flow.py subir`: sin nada en vuelo sube y la corrida después usa ESA tarjeta (sin otro drop)
    sinProducto();
    puenteArchivo();
    prepararDrop('ok');
    const r = await puente('subir', { ruta: 'AVATARS/productoMentra.png' });
    chequeo(r && r.ok && r.por_nombre === true && r.titulo === 'productoMentra', 'subir: ' + JSON.stringify(r));
    chequeo(DROPS.length === 1, 'drops tras subir ' + DROPS.length + ' (1)');
    const ps = (store.productoSubido || {})[proy()];
    chequeo(ps && ps.ref && /up1$/.test(ps.ref.key || ''), 'productoSubido tras subir: ' + JSON.stringify(ps));
    const r2 = await puente('subir', { ruta: 'AVATARS/otra.png', nombre: 'otra.png' });
    chequeo(r2 && r2.ok && r2.titulo === 'otra', 'subir otra: ' + JSON.stringify(r2));
    await cargarTexto('broll', BR_PROD);
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(DROPS.length === 2, 'drops ' + DROPS.length + ' (2: la corrida no subió otra vez)');
    chequeo(ENVIOS.length >= 1 && ENVIOS[0].chips.includes('up1'), 'la imagen no usó la subida: ' + JSON.stringify(ENVIOS[0] && ENVIOS[0].chips));
    chequeo(!logTiene(/Falta tu mano/), 'pidió la mano');
    verdadOk();
    return 'subidas ' + DROPS.map((x) => x.nombre).join(',');
  },
  async 'v2g-subir-tras-frenar'() {   // «Poné el producto» → Leandro toca Frenar → Claude lo sube con `subir` → Seguir del panel lo usa
    sinProducto();
    puenteArchivo({ niega: true });
    prepararDrop('ok');
    await cargarTexto('broll', BR_PROD);
    await panel('empezar');
    await hasta(() => run().mano && estado() === 'espera', 90e3, 'pide la mano');
    const rf = await panel('frenar');
    chequeo(rf && rf.ok, 'Frenar del panel: ' + JSON.stringify(rf));
    await hasta(() => estado() === 'frenado', 20e3, 'frenado');
    await esperar(1500);
    puenteArchivo();
    const r = await puente('subir', { ruta: 'AVATARS/productoMentra.png' });
    chequeo(r && r.ok && /up1$/.test(((store.productoSubido || {})[proy()] || { ref: {} }).ref.key || ''), 'subir tras Frenar: ' + JSON.stringify(r));
    const rs = await panel('seguir');
    chequeo(rs && rs.ok, 'Seguir del panel: ' + JSON.stringify(rs));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(DROPS.length === 1, 'drops ' + DROPS.length + ' (1)');
    chequeo(ENVIOS.length >= 1 && ENVIOS[0].chips.includes('up1'), 'la imagen no usó la subida: ' + JSON.stringify(ENVIOS[0] && ENVIOS[0].chips));
    verdadOk();
    return 'subir ' + JSON.stringify(r).slice(0, 90);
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
