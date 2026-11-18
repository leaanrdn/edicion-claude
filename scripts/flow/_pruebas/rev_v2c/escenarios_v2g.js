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
// der (0.7.2 hotfix H1) = un derechosFalso(): el drop abre el aviso de derechos y la tarjeta aparece sólo después de aceptarlo
function prepararDrop(modo, der) {
  d.addEventListener('drop', (e) => {
    const f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
    const n = DROPS.length + 1;
    const tapa = tapado();   // (0.7.2 hotfix H4) el drop cae adentro de lo que tapa el centro: no llega a la página
    DROPS.push({ t: seg(), nombre: f && f.name, envios: ENVIOS.length, img1Lista: !!(GENS.get(1) && GENS.get(1).listo), img1: !!GENS.get(1), tapa });
    NOTAS.push(seg() + ' DROP ' + (f && f.name) + (tapa ? ' TAPADO por ' + tapa : ''));
    if (modo === 'nada' || tapa) return;
    const tarjeta = (k, alt) => {
      const t = d.createElement('div');
      t.className = 'tile';
      t.innerHTML = `<img data-media-id="${k}" src="https://flow.google.com/asb/${k}=s512" alt="${alt}"><button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button>`;
      $('#grilla').prepend(t);
    };
    const aparecer = () => setTimeout(() => {
      if (modo === 'dos') { tarjeta('upA' + n, 'Generated image'); tarjeta('upB' + n, 'Generated image'); return; }
      tarjeta('up' + n, String(f && f.name).replace(/\.[^.]+$/, ''));
      if (modo === 'huella') chip('https://flow.google.com/asb/otra9=s512');
    }, 900);
    if (der) der.alSoltar(aparecer); else aparecer();
  });
}
const derTxt = (der) => 'abiertos ' + der.abiertos + ' · aceptados ' + der.aceptados + ' · cancelados ' + der.cancelados + ' · no reales ' + der.noReal;
const sinProducto = () => { const i = $('img[data-media-id=prod1]'); if (i) i.closest('.tile').remove(); };
async function cargarTexto(tipo, texto, aLaVez) {
  const r = await CF.cargarPegado(S, tipo === 'ugc' ? { tipo, texto, imagen: 'sujeto' } : { tipo, texto });
  chequeo(r && r.ok, 'cargar ' + tipo + ': ' + JSON.stringify(r));
  items().filter((i) => i.prompt_imagen).forEach((i) => FAV.add(i.prompt_imagen));
  await CF.ajustarCfg(S, { a_la_vez: aLaVez || 3 });
}
const logTiene = (re) => (store.log || []).some((l) => re.test(l));
const proy = () => CF.proyectoDe(W.location.origin + W.location.pathname);   // (0.7.2 hotfix H1) sin el /u/N/, como la extensión (0311)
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
  // (0.7.2 hotfix H1, prueba real 05-11 16:00) el producto: al soltarlo Flow abre el aviso de derechos y la subida no aparece hasta
  // aceptarlo → la extensión toca «Aceptar» (clic real, sólo dentro del diálogo) y sigue. Antes: «· aviso de Flow» y a los N s «Poné
  // el producto» (acá N = 20: sin el arreglo pide la mano a los 20 s)
  // (0.7.2 hotfix H2, prueba real 05-11) los JSON de la extensión (data:, sin origen Flow: el manifiesto de cada ítem y el de la
  //    corrida: en una lista pegada, `<carpeta>/_cola-flow-<sello>.json`; los de ítem, `<T>/_flow/extension/<id>.json`, salen
  //    sólo con cola de tanda y acá van directos) quedan en la ruta que se pidió. El arnés baja como Chrome/Brave (el listener ve «descarga.json»; si no sugiere un
  //    nombre queda «descarga (N).json»). Antes: suggest() sin nombre → «descarga (N).json» sueltos en Descargas. Y dos JSON IGUALES
  //    a rutas distintas, a la vez (por el puerto de la pestaña): cada uno en la suya
  async 'v2g-json-ruta'() {
    await cargar({ broll: 2 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    const propios = () => descargas.filter((x) => x.__pedido);
    await hasta(() => propios().length && propios().every((x) => x.__fin), 10e3, 'los JSON de la corrida bajados');
    const aSWp = (msg) => new Promise((ok) => aSW(msg, { tab: { id: 1 } }, (r, err) => ok(r || { ok: false, error: String(err) })));
    const [r1, r2] = await Promise.all([
      aSWp({ type: 'json', path: 'PRUEBA-H2/_flow/extension/uno.json', data: { igual: 1 } }),
      aSWp({ type: 'json', path: 'PRUEBA-H2/otra/dos.json', data: { igual: 1 } }),
    ]);
    chequeo(r1 && r1.ok && r2 && r2.ok, 'json directo: ' + JSON.stringify([r1, r2]));
    await hasta(() => propios().every((x) => x.__fin), 10e3, 'los JSON directos bajados');
    const enDl = (x) => 'C:\\Users\\user\\Downloads\\' + String(x.__pedido).replace(/\//g, '\\');
    const js = propios();
    const mal = js.filter((x) => x.filename !== enDl(x));
    const deCorrida = js.filter((x) => /\/_cola-flow-[^/]+\.json$/.test(x.__pedido));
    chequeo(deCorrida.length >= 1, 'sin el manifiesto de la corrida (<carpeta>/_cola-flow-<sello>.json): ' + js.map((x) => x.__pedido).join(' · '));
    chequeo(js.some((x) => /^PRUEBA-H2\/otra\/dos\.json$/.test(x.__pedido)) && js.some((x) => /^PRUEBA-H2\/_flow\/extension\/uno\.json$/.test(x.__pedido)), 'faltan los JSON directos: ' + js.map((x) => x.__pedido).join(' · '));
    chequeo(!mal.length, 'JSON fuera de su ruta: ' + mal.map((x) => x.__pedido + ' → ' + String(x.filename).split('\\').pop()).join(' · '));
    chequeo(!descargas.some((x) => /[\\/]descarga( \(\d+\))?\.json$/.test(String(x.filename))), 'quedaron «descarga (N).json»: ' + descargas.filter((x) => /descarga/.test(String(x.filename))).map((x) => String(x.filename).split('\\').pop()).join(' · '));
    verdadOk();
    return js.length + ' JSON en su ruta (' + deCorrida.length + ' de la corrida)';
  },
  // (0.7.2 hotfix H4, lean.rldn 16:59) el cartel de NOVEDADES ya estaba al abrir el proyecto y tapa el centro: antes, el drop caía
  //    adentro y 90 s a ciegas. Ahora: antes de soltar, «Empezar» (clic real), «✓ cerré el cartel de novedades de Flow (subida)» y sube
  async 'v2g-cartel-novedades'() {
    V2J.subida_espera_s = 20;
    await recargar();
    sinProducto();
    puenteArchivo();
    const nov = cartelFalso({ titulo: 'Novedades de Flow', texto: 'Conocé lo nuevo de Flow. Ver todos los registros de cambios', boton: 'Empezar', tapa: true });
    // (0.7.2.13 BAJA 7) uno abierto ANTES de Empezar ahora se cierra al arrancar (v2g-cartel-novedades-arranque): éste sale cuando la
    // subida le pide el archivo al puente, ya en la subida
    const f0 = FLOW.alFetch;
    let ab = false;
    FLOW.alFetch = (url, body, opts) => { if (!ab && url === '/api/archivo') { ab = true; nov.abrir(); } return f0(url, body, opts); };
    prepararDrop('ok');
    await cargarTexto('broll', BR_PROD + '\n\n' + BR[1]);
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || run().mano, 200e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    chequeo(nov.abiertos === 1 && nov.cerrados === 1 && !nov.noReal && !nov.abierto(), 'cartel de novedades: ' + cartelTxt(nov));
    chequeo(logTiene(/✓ cerré el cartel de novedades de Flow \(subida\)/), 'el registro no dice «✓ cerré el cartel de novedades de Flow (subida)»');
    chequeo(DROPS.length === 1 && !DROPS[0].tapa, 'drops ' + JSON.stringify(DROPS.map((x) => x.tapa || 'ok')) + ' (1, sin tapar)');
    const it = items().find((i) => /Mentra/.test(i.prompt_imagen || ''));
    const env = ENVIOS.find((x) => x.prompt === it.prompt_imagen);
    chequeo(env && env.chips.includes('up1'), 'la imagen con el producto salió sin up1: ' + JSON.stringify(env && env.chips));
    chequeo(!logTiene(/Falta tu mano/), 'pidió la mano');
    verdadOk();
    return cartelTxt(nov) + ' · envíos ' + ENVIOS.length;
  },
  // (0.7.2 hotfix H4) un cartel que la extensión NO conoce sale al soltar la imagen: lo anota enseguida con su texto y pide la mano
  //    nombrándolo (no espera los 60 s de la subida a ciegas), no toca nada de adentro; Leandro lo cierra, Seguir → sube y lo usa
  async 'v2g-cartel-desconocido'() {
    V2J.subida_espera_s = 60;
    await recargar();
    sinProducto();
    puenteArchivo();
    const des = cartelFalso({ titulo: 'Probá Escenas', texto: 'Ahora podés armar escenas con tus clips.', boton: 'Más tarde', otros: ['Probar ahora'] });
    prepararDrop('ok', des);
    await cargarTexto('broll', BR_PROD);
    await panel('empezar');
    await hasta(() => des.abiertos > 0, 60e3, 'el cartel desconocido abierto');
    const t0 = Date.now();
    await hasta(() => run().mano && estado() === 'espera', 25e3, 'la mano por el cartel desconocido');
    const tarde = Math.round((Date.now() - t0) / 1000);
    chequeo(tarde <= 15, 'la mano tardó ' + tarde + ' s (≤ 15)');
    chequeo(/^Flow muestra un cartel «Probá Escenas.*»: cerralo y tocá Seguir/.test(run().msg || ''), 'el pedido de mano dice «' + run().msg + '»');
    chequeo(DROPS.length === 1 && des.abierto() && !des.cerrados && !des.noReal && !des.tocados.length, 'tocó algo del cartel: ' + cartelTxt(des));
    await esperar(2000);   // (suites 0.7.2.12) Leandro tarda en cerrarlo: el vigía también lo ve
    chequeo(logTiene(/· Flow muestra un cartel que no conozco durante la subida: «Probá Escenas.*Más tarde.*» \(botones: «Probar ahora», «Más tarde»/), 'el registro no anota el cartel con su texto y sus botones');
    des.cerrarMano();
    const r = await panel('seguir');
    chequeo(r && r.ok, 'Seguir del panel: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado' || (run().mano && !/cartel/.test(run().msg || '')), 200e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    chequeo(des.cerrados === 1 && !des.tocados.length, 'cartel: ' + cartelTxt(des));
    chequeo(DROPS.length === 1, 'drops ' + DROPS.length + ' (1)');
    chequeo(ENVIOS.length >= 1 && ENVIOS[0].chips.includes('up1'), 'la imagen no usó la subida: ' + JSON.stringify(ENVIOS[0] && ENVIOS[0].chips));
    chequeo(!logTiene(/Poné el producto/), 'pidió «Poné el producto»');
    chequeo(!logTiene(/Flow dice/), 'además pausó por «Flow dice…» (el cartel ya lo resolvió la mano)');
    verdadOk();
    return cartelTxt(des) + ' · mano a los ' + tarde + ' s · envíos ' + ENVIOS.length;
  },
  // (0.7.2 hotfix H4) `puente_flow.py subir` (sin corrida) con un cartel desconocido al soltar: error ENSEGUIDA nombrándolo
  async 'v2g-cartel-desconocido-subir'() {
    V2J.subida_espera_s = 60;
    await recargar();
    sinProducto();
    puenteArchivo();
    const des = cartelFalso({ titulo: 'Probá Escenas', texto: 'Ahora podés armar escenas con tus clips.', boton: 'Más tarde' });
    prepararDrop('ok', des);
    const t0 = Date.now();
    const r = await puente('subir', { ruta: 'AVATARS/productoMentra.png' });
    const tarde = Math.round((Date.now() - t0) / 1000);
    chequeo(r && !r.ok && /^Flow muestra un cartel «Probá Escenas.*»: cerralo en Flow/.test(r.error || ''), 'subir: ' + JSON.stringify(r));
    chequeo(tarde <= 15, 'tardó ' + tarde + ' s (≤ 15)');
    chequeo(!des.cerrados && !des.noReal && !des.tocados.length, 'tocó algo del cartel: ' + cartelTxt(des));
    chequeo(logTiene(/· Flow muestra un cartel que no conozco durante la subida: «Probá Escenas.*: no subo/), 'el registro no anota el cartel');
    return 'subir ' + JSON.stringify(r).slice(0, 120) + ' · ' + tarde + ' s';
  },
  // (0.7.2 hotfix H4, lean.rldn 17:02) el proyecto sin imágenes: la lista de recursos abre VACÍA, porLista esperaba 15 s y la
  //    dejaba ABIERTA (capaAbierta() no la ve sin opciones); abierta tapa el centro y el drop del producto caía adentro.
  //    Ahora se cierra (Escape; en 0311 el fondo) y el drop llega
  async 'v2g-lista-tapa'() {
    V2J.subida_espera_s = 20;
    FLOW.listaTapa = true;
    await recargar();
    for (const t of [...d.querySelectorAll('#grilla .tile')]) t.remove();   // el proyecto vacío (como el de las 17:02)
    puenteArchivo();
    prepararDrop('ok');
    await cargarTexto('broll', BR_PROD);
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || run().mano, 200e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    chequeo(DROPS.length === 1 && !DROPS[0].tapa, 'drops ' + JSON.stringify(DROPS.map((x) => x.tapa || 'ok')) + ' (1, sin tapar)');
    chequeo(!$('#lb'), 'la lista de recursos quedó abierta');
    chequeo(ENVIOS.length >= 1 && ENVIOS[0].chips.includes('up1'), 'la imagen no usó la subida: ' + JSON.stringify(ENVIOS[0] && ENVIOS[0].chips));
    chequeo(!logTiene(/Falta tu mano/), 'pidió la mano');
    verdadOk();
    return 'drops ' + DROPS.length + ' · envíos ' + ENVIOS.length + ' · ' + NOTAS.filter((x) => /LISTA cerrada/.test(x)).map((x) => x.replace(/^\S+ /, '')).join(', ');
  },
  // (0.7.2 hotfix H4) el cartel de novedades FUERA de una subida (sale entre dos envíos): nadie lo cierra solo y taparía los clics
  //    de la cola → es una ventana de Flow como cualquier otra: pausa «Flow dice «Novedades…»» (antes del H4 era igual), no toca
  //    el cartel; Leandro lo cierra, Seguir → termina. (Con el H4 sin `enSubida` el vigía lo callaba siempre)
  async 'v2g-cartel-fuera'() {
    const nov = cartelFalso({ titulo: 'Novedades de Flow', texto: 'Conocé lo nuevo de Flow. Ver todos los registros de cambios', boton: 'Empezar' });
    await cargar({ broll: 2 });
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 90e3, 'el 1.er envío');
    nov.abrir();
    await hasta(() => estado() === 'pausa' || estado() === 'terminado' || run().mano, 150e3, 'la pausa por el cartel');
    chequeo(estado() === 'pausa' && /^Flow dice «Novedades de Flow/.test(run().msg || ''), 'no pausó por el cartel: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    chequeo(nov.abierto() && !nov.cerrados && !nov.noReal, 'tocó el cartel: ' + cartelTxt(nov));
    const enPausa = ENVIOS.length;
    nov.cerrarMano();
    const r = await panel('seguir');
    chequeo(r && r.ok, 'Seguir del panel: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado' || (estado() === 'pausa' && !/Novedades/.test(run().msg || '')), 200e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    verdadOk();
    return cartelTxt(nov) + ' · envíos ' + enPausa + ' → ' + ENVIOS.length;
  },
  // (0.7.2.13 BAJA 6) un cartel que la extensión NO conoce sale con el drop y se va SOLO a los ~1,3 s (antes de los 2 s de
  //    cartel_desconocido_ms): ni mano ni pausa «Flow dice…»; UNA línea «se fue solo» y la subida sigue y se usa
  async 'v2g-cartel-desconocido-breve'() {
    V2J.subida_espera_s = 60;
    await recargar();
    sinProducto();
    puenteArchivo();
    const des = cartelFalso({ titulo: 'Probá Escenas', texto: 'Ahora podés armar escenas con tus clips.', boton: 'Ok' });   // (sin «Más tarde»: suena a cuenta)
    const breve = { alSoltar: (seguir) => { des.abrir(); setTimeout(() => { if (des.el) { des.el.remove(); des.el = null; NOTAS.push(seg() + ' CARTEL se fue solo'); } seguir(); }, 1300); } };
    prepararDrop('ok', breve);
    await cargarTexto('broll', BR_PROD);
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa' || run().mano, 200e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    chequeo(!logTiene(/Falta tu mano/) && !logTiene(/Flow dice/), 'pidió la mano o pausó por «Flow dice…»');
    const solo = (store.log || []).filter((l) => /· Flow mostró un cartel que no conozco durante la subida y se fue solo \(\d+ s\): «Probá Escenas/.test(l));
    chequeo(solo.length === 1, 'la línea «se fue solo» (esperaba UNA): ' + JSON.stringify(solo));
    chequeo(logTiene(/· aviso de Flow: «Probá Escenas/), '(precondición) el vigía no vio el cartel');
    chequeo(DROPS.length === 1, 'drops ' + DROPS.length + ' (1)');
    chequeo(ENVIOS.length >= 1 && ENVIOS[0].chips.includes('up1'), 'la imagen no usó la subida: ' + JSON.stringify(ENVIOS[0] && ENVIOS[0].chips));
    verdadOk();
    return cartelTxt(des) + ' · ' + solo.map((l) => l.replace(/^\S+ /, '').slice(0, 90)).join('') + ' · envíos ' + ENVIOS.length;
  },
  // (0.7.2.13 BAJA 7) el cartel de NOVEDADES ya abierto al Empezar (lean.rldn 16:59, tapa el centro) y una cola SIN subidas: se
  //    cierra al arrancar con su botón (clic real) ANTES del primer envío; ni mano ni pausa «Flow dice…» (antes: quedaba abierto)
  async 'v2g-cartel-novedades-arranque'() {
    const nov = cartelFalso({ titulo: 'Novedades de Flow', texto: 'Conocé lo nuevo de Flow. Ver todos los registros de cambios', boton: 'Empezar', tapa: true });
    let enviosAlCerrar = null;
    nov.abrir(() => { enviosAlCerrar = ENVIOS.length; });
    await cargar({ broll: 2 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa' || run().mano, 200e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    chequeo(nov.cerrados === 1 && !nov.noReal && !nov.abierto(), 'cartel de novedades: ' + cartelTxt(nov));
    chequeo(enviosAlCerrar === 0, 'se cerró con ' + enviosAlCerrar + ' envíos hechos (esperaba antes del 1.º)');
    chequeo(logTiene(/✓ cerré el cartel de novedades de Flow \(al arrancar\)/), 'el registro no dice «✓ cerré el cartel de novedades de Flow (al arrancar)»');
    chequeo(!logTiene(/Flow dice/) && !logTiene(/Falta tu mano/), 'pausó por «Flow dice…» o pidió la mano');
    verdadOk();
    return cartelTxt(nov) + ' · envíos al cerrar ' + enviosAlCerrar + ' → ' + ENVIOS.length;
  },
  async 'v2g-derechos-acepta'() {
    V2J.subida_espera_s = 20;
    await recargar();
    sinProducto();
    puenteArchivo();
    const der = derechosFalso();
    prepararDrop('ok', der);
    await cargarTexto('broll', BR_PROD + '\n\n' + BR[1]);
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || run().mano, 200e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    chequeo(der.abiertos === 1 && der.aceptados === 1 && !der.cancelados && !der.noReal, 'aviso de derechos: ' + derTxt(der));
    chequeo(!der.abierto(), 'el aviso de derechos quedó abierto');
    chequeo(logTiene(/✓ acepté el aviso de derechos de Flow \(subida\)/), 'el registro no dice «✓ acepté el aviso de derechos de Flow (subida)»');
    chequeo(DROPS.length === 1, 'drops ' + DROPS.length + ' (1)');
    const it = items().find((i) => /Mentra/.test(i.prompt_imagen || ''));
    const env = ENVIOS.find((e) => e.prompt === it.prompt_imagen);
    chequeo(env && env.chips.includes('up1'), 'la imagen con el producto salió sin up1: ' + JSON.stringify(env && env.chips));
    chequeo(!logTiene(/Falta tu mano/), 'pidió la mano');
    verdadOk();
    return derTxt(der) + ' · envíos ' + ENVIOS.length;
  },
  // (0.7.2 hotfix H1) el aviso de derechos SIN un botón que la extensión conozca: no toca NADA del diálogo (ni «Cancelar») y pide la
  // mano enseguida con el motivo (no espera los 60 s de la subida a ciegas); Leandro lo acepta en Flow, Seguir → sube y lo usa
  async 'v2g-derechos-sin-boton'() {
    V2J.subida_espera_s = 60;
    await recargar();
    sinProducto();
    puenteArchivo();
    const der = derechosFalso({ boton: 'Sí, tengo los derechos' });
    prepararDrop('ok', der);
    await cargarTexto('broll', BR_PROD);
    await panel('empezar');
    await hasta(() => run().mano && estado() === 'espera', 40e3, 'la mano por el aviso de derechos');
    chequeo(/^Flow pide aceptar el aviso de derechos: tocá Aceptar en Flow y Seguir/.test(run().msg || ''), 'el pedido de mano dice «' + run().msg + '»');
    chequeo(DROPS.length === 1 && der.abierto() && !der.aceptados && !der.cancelados && !der.noReal, 'tocó algo del diálogo: ' + derTxt(der));
    chequeo(logTiene(/el aviso de derechos de Flow no tiene un botón que conozca \(vi «Cancelar», «Sí, tengo los derechos»/), 'el registro no dice qué botones vio');
    der.aceptarMano();
    const r = await panel('seguir');
    chequeo(r && r.ok, 'Seguir del panel: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado' || (run().mano && !/derechos/.test(run().msg || '')), 200e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    chequeo(der.aceptados === 1, 'aviso de derechos: ' + derTxt(der));
    chequeo(DROPS.length === 1, 'drops ' + DROPS.length + ' (1)');
    chequeo(ENVIOS.length >= 1 && ENVIOS[0].chips.includes('up1'), 'la imagen no usó la subida: ' + JSON.stringify(ENVIOS[0] && ENVIOS[0].chips));
    chequeo(!logTiene(/Poné el producto/), 'pidió «Poné el producto»');
    verdadOk();
    return derTxt(der) + ' · envíos ' + ENVIOS.length;
  },
  // (0.7.2 hotfix H1) `puente_flow.py subir` (sin corrida) con el aviso de derechos: lo acepta y la subida sale bien
  async 'v2g-derechos-subir'() {
    V2J.subida_espera_s = 15;
    await recargar();
    sinProducto();
    puenteArchivo();
    const der = derechosFalso();
    prepararDrop('ok', der);
    const r = await puente('subir', { ruta: 'AVATARS/productoMentra.png' });
    chequeo(r && r.ok && r.titulo === 'productoMentra', 'subir: ' + JSON.stringify(r));
    chequeo(der.abiertos === 1 && der.aceptados === 1 && !der.cancelados && !der.noReal, 'aviso de derechos: ' + derTxt(der));
    chequeo(logTiene(/✓ acepté el aviso de derechos de Flow \(subida\)/), 'el registro no dice «✓ acepté…»');
    const ps = (store.productoSubido || {})[proy()];
    chequeo(ps && ps.ref && /up1$/.test(ps.ref.key || ''), 'productoSubido tras subir: ' + JSON.stringify(ps));
    // (revisión B6) el «Aceptar» adjuntó el depurador: sin corrida, el `subir` lo suelta al terminar (no queda la barra amarilla)
    await esperar(500);
    chequeo(DBG.att >= 1 && !DBG.pegado, 'el depurador quedó adjuntado tras el subir sin corrida: ' + JSON.stringify(DBG));
    return 'subir ' + JSON.stringify(r).slice(0, 90) + ' · ' + derTxt(der) + ' · depurador ' + JSON.stringify(DBG);
  },
  // (revisión B7) el aviso de derechos VUELVE después de cada «Aceptar» (no quedó): 2 aceptaciones y a la 3.ª no lo toca, pide la
  // mano «El aviso de derechos vuelve después de «Aceptar» (2 veces en esta subida)…»; Leandro lo acepta en Flow, Seguir → sube y
  // lo usa (antes: aceptaba sin fin y la espera de 20 s nunca vencía)
  async 'v2g-derechos-vuelve'() {
    V2J.subida_espera_s = 20;
    await recargar();
    sinProducto();
    puenteArchivo();
    const der = derechosFalso({ vuelve: true });
    prepararDrop('ok', der);
    await cargarTexto('broll', BR_PROD + '\n\n' + BR[1]);
    await panel('empezar');
    await hasta(() => (run().mano && estado() === 'espera') || estado() === 'terminado' || estado() === 'pausa' || der.aceptados > 6, 120e3, 'la mano por el aviso que vuelve');
    chequeo(run().mano && /^El aviso de derechos vuelve después de «Aceptar» \(2 veces en esta subida\): mirá Flow, cerralo y tocá Seguir$/.test(run().msg || ''), 'no pidió la mano por el aviso que vuelve: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '» · ' + derTxt(der));
    await esperar(2000);
    chequeo(der.aceptados === 2 && der.abierto() && !der.cancelados && !der.noReal, 'lo tocó de más (o de menos): ' + derTxt(der));
    chequeo(logTiene(/· El aviso de derechos vuelve después de «Aceptar» \(2 veces en esta subida\): mirá Flow: no lo toco más, te pido la mano/), 'sin «· El aviso de derechos vuelve…: no lo toco más»: ' + (store.log || []).slice(-8).join(' | '));
    der.basta();
    der.aceptarMano();
    const r = await panel('seguir');
    chequeo(r && r.ok, 'Seguir del panel: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado' || (run().mano && !/derechos/.test(run().msg || '')), 200e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    chequeo(der.aceptados === 3, 'aviso de derechos: ' + derTxt(der));
    chequeo(DROPS.length === 1, 'drops ' + DROPS.length + ' (1)');
    const it = items().find((i) => /Mentra/.test(i.prompt_imagen || ''));
    const env = ENVIOS.find((e) => e.prompt === it.prompt_imagen);
    chequeo(env && env.chips.includes('up1'), 'la imagen con el producto salió sin up1: ' + JSON.stringify(env && env.chips));
    verdadOk();
    return derTxt(der) + ' · envíos ' + ENVIOS.length;
  },
  // (revisión B7 + B6) lo mismo por `puente_flow.py subir` (sin corrida): 2 aceptaciones y a la 3.ª error (no hay mano que pedir),
  // con el depurador suelto al terminar
  async 'v2g-derechos-vuelve-subir'() {
    V2J.subida_espera_s = 15;
    await recargar();
    sinProducto();
    puenteArchivo();
    const der = derechosFalso({ vuelve: true });
    prepararDrop('ok', der);
    // (con la versión de antes el subir no vuelve nunca: se corta a los 60 s)
    const r = await Promise.race([puente('subir', { ruta: 'AVATARS/productoMentra.png' }), esperar(60e3).then(() => ({ ok: false, error: '⏱ el subir no volvió en 60 s · ' + derTxt(der) }))]);
    chequeo(r && !r.ok && /^El aviso de derechos vuelve después de «Aceptar» \(2 veces en esta subida\): mirá Flow \(si la imagen no aparece en el proyecto, subila de nuevo\)$/.test(r.error || ''), 'subir: ' + JSON.stringify(r));
    await esperar(1500);
    chequeo(der.aceptados === 2 && !der.cancelados && !der.noReal, 'aviso de derechos: ' + derTxt(der));
    chequeo(DBG.att >= 1 && !DBG.pegado, 'el depurador quedó adjuntado: ' + JSON.stringify(DBG));
    chequeo(!(store.productoSubido || {})[proy()], 'anotó el producto subido: ' + JSON.stringify(store.productoSubido));
    return 'subir ' + JSON.stringify(r).slice(0, 140) + ' · ' + derTxt(der) + ' · depurador ' + JSON.stringify(DBG);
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
