// ---------------- escenarios del grupo «m13» (0.7.2.13, coordinador 05-11 ~23:00): lo nuevo de la 0.7.2.13 que no es de un grupo viejo
//   m13-img-sin-bajar: (Leandro: «no es necesario descargar la imagen, no lo hagas») 2 imágenes + 1 derivada + 1 b-roll + 1 a-roll de
//       la madre, con el ❤ de Leandro: 0 bajadas, 0 hover a una tarjeta, 0 «Descargar»; la derivada y los videos toman la madre por
//       el menú de la tarjeta («Más opciones» › «Añadir a la petición»); todo «hecho»; cada imagen deja su «✓ Listo · … no la bajo»
//       UNA vez (tope de vueltas: si se repite, es el bucle) y su manifiesto con en_flow
//   m13-img-opt-item / m13-img-opt-cola: el opt-in («"bajar": true» en el ítem · «bajarImagenes: true» en la cola, con un
//       «"bajar": false» que la apaga igual): baja SÓLO la que lo pide, una vez
//   m13-img-repuesta: la madre quedó en Flow en una corrida anterior y su `prog` se repuso del manifiesto (sólo en_flow, sin
//       `elegida`, como `cola --estado` en otra lista): la derivada la toma por su tarjeta (clave de en_flow.elegida), sin archivo
//   (coordinador 05-11 ~23:30: el ORDEN de ponerImagen, para no mover la vista de Leandro; la grilla scrollea: scrActivar)
//   m13-img-lista-fuera: la madre quedó FUERA de la vista (Leandro bajó la grilla) → la derivada la toma por «la lista», sin mover la
//       grilla (0 movimientos antes del envío, 0 hover) y la vista de Leandro queda donde estaba
//   m13-img-lista-visible: la madre A LA VISTA → los 3 puntitos («el menú de la tarjeta», con su hover), sin mover la grilla
//   m13-img-lista-favoritos: (captura de Leandro) dos «Glass of water with ice», sólo una con ❤, ninguna entre las que trae la lista
//       ni a la vista en la grilla → el respaldo ordena por «Favoritos» + pestaña «Imágenes», elige la del ❤ SIN escribir en la
//       búsqueda, y el orden y la pestaña vuelven a «Recientes» / «Todo»
//   («↕», coordinador 05-11) la bajada de una imagen (el arnés prende «bajar imágenes») con la grilla que scrollea y la elegida FUERA
//       de la vista de Leandro: el hover de la bajada la trae (centrar, 250-300 px)
//   m13-vista-hover: el renglón «↕ … (nosotros: acercar el ratón): la devolví…» (antes: sólo más de 300 px) y la vista vuelve
//   m13-vista-clic-corazon: Leandro aprieta el ❤ de otra tarjeta mientras el ratón de la bajada está en la suya → un clic NO es un
//       scroll: el renglón y la vista vuelven igual
//   m13-vista-barra: Leandro ARRASTRA la barra de la grilla en ese momento → eso sí es suyo: la vista queda donde la dejó él
//   m13-vista-rebase: Leandro mueve la rueda justo antes de que la bajada traiga la tarjeta → vuelve a SU vista nueva, con el renglón
//       de lo nuestro (antes: «la moviste vos, no la toco» y quedaba donde la dejó el hover)
//   (el clic con la pestaña OCULTA, coordinador 05-11) dos imágenes: la 1.ª a la vista (confirma la escala del ratón), la 2.ª con la
//       pestaña oculta desde que se escribe su prompt y cada timer del content script ≥ 1 s (como Chrome)
//   m13-oculto-rapido: el clic de envío oculto sale sin esperas (centrar + ratón + clic < 0,5 s, sin «eco»; antes ≥ 2 s) y la 1.ª
//       deja sus tramos foto · centrar · ratón · eco; 2 envíos
//   m13-oculto-falla: el mousedown del clic rápido cae en un cartel encima del botón → «no salió nada», UNA vez por el camino normal:
//       2 envíos, ni dudoso ni «↻»
//   (Chrome minimizado, coordinador 05-11)
//   m13-min-tic: la pestaña oculta DESDE ANTES de Empezar y cada timer del content script ≥ 60 s (Chrome tras 5 min oculta): con el
//       tic del SW (tic_oculta_ms 100) una imagen termina en < 150 s (sin el tic: una espera por minuto)
//   m13-min-descarte: autoDiscardable false al arrancar y true al terminar; Chrome descarta la pestaña y la recarga en plena corrida
//       → la pausa lo dice («Chrome descartó la pestaña de Flow (memoria) y la recargó») con run.descartada, y sigue sin descartarse
//   m13-oculto-eco: clic_oculto_rapido false (como antes) y el eco del ratón 30 ms tarde → el eco se espera por EVENTO (< 0,6 s; con
//       las vueltas de raw(25) era ≥ 1 s con la pestaña oculta)
//   (0.7.2.13, arreglo de la PRUEBA 06-11) fin() ya no toma 'espera' como el final; en oculto / min el ❤ llega EN REACCIÓN a
//       «Esperan tu elección» (corazonAlPedir) y la vista de Leandro se compara por su ancla (anclaVista), no por un nombre
//   (0.7.2.13 BAJA 3) m13-inestable-quieto: el centrar del clic que NO mueve nada (la tarjeta «no se ve» y scrollIntoView no cambia
//       ninguna posición) no es «lo movimos nosotros»: Flow reemplaza una tarjeta de Q1 mientras se escribe Q2 → «grilla inestable»
// Sobre el arnés de siempre (arnes_v2c.js), sin puerto. NADA de Chrome, perfiles ni extensiones de verdad.

if (/^m13-(img|oculto)-/.test(MODO)) BAJAR_IMG_EN_ARRANQUE = false;   // «bajar imágenes» como viene: APAGADO
if (MODO === 'm13-inestable-quieto') BAJAR_IMG_EN_ARRANQUE = false;
if (MODO === 'm13-min-tic') V2J.tic_oculta_ms = 100;
// (0.7.2.14 A) el clic con la pestaña OCULTA y Chrome minimizado de 0.7.2.13 son con mandar_oculta true (el default nuevo no manda nada oculto)
if (/^m13-(oculto|min)-/.test(MODO)) V2J.mandar_oculta = true;
// (0.7.2.13, 06-11) m13-oculto-eco con el SW «dormido» (TIC_N.apagado): con el tic (500 ms) cada espera oculta se despierta antes de
// 1 s y el eco «por vueltas» también bajaría de 600 ms → no distinguiría el eco por EVENTO (el caso: Chrome durmió el SW)
if (MODO === 'm13-oculto-eco') TIC_N.apagado = true;
if (MODO === 'm13-oculto-eco') { V2J.clic_oculto_rapido = false; FLOW.ecoTarde = 30;   /* < el raw(40) del acercamiento: el eco del 1.er mover llega antes del ultimoMov = null */ }
if (MODO === 'm13-img-sin-bajar' || MODO === 'm13-img-repuesta' || MODO === 'm13-img-lista-favoritos') BAJAR_EN_ARRANQUE = 'no';   // los videos también quedan en Flow: 0 bajadas en toda la corrida

const LOG = () => (store.log || []).map((l) => String(l).replace(/^\d\d:\d\d:\d\d /, ''));
const ultimas = (n) => LOG().slice(-(n || 8)).join(' | ').slice(0, 1400);
// (0.7.2.13, coordinador 06-11) 'espera' NO es el final: «Esperan tu elección» es Leandro por poner el ❤ (el ❤ del arnés llega 600 ms
// después de la tanda y la extensión, más rápida, ya pasó por 'espera'). El final: terminado, o parado de verdad (pausa, frenado,
// error, un dudoso: 'espera' con «Dudoso: …»)
const fin = () => ['terminado', 'pausa', 'frenado', 'error'].includes(estado()) || (estado() === 'espera' && /^Dudoso/.test(run().msg || ''));
// (0.7.2.13, coordinador 06-11) el ❤ como lo pone Leandro: EN REACCIÓN a «Esperan tu elección», en la 2.ª tarjeta de la tanda del
// ítem que espera (la misma que el ❤ del arnés), sin el timer de 600 ms (FAV) que le corre una carrera a la extensión.
// CORAZON.pedidos: cada ❤ que la extensión pidió (pasó por 'espera'), con el id y cuándo. Devuelve con qué pararlo
const CORAZON = { pedidos: [] };
function corazonAlPedir() {
  const puestos = new Set();
  const iv = setInterval(() => {
    if (estado() !== 'espera' || !/^Esperan tu elección/.test(run().msg || '')) return;
    const ids = new Set((((store.opciones || {}).items) || []).map((o) => o.id));
    for (const it of items()) if ((prog(it.id) || {}).estado === 'espera') ids.add(it.id);
    for (const id of ids) {
      if (puestos.has(id)) continue;
      const it = items().find((i) => i.id === id);
      const G = it && [...GENS.values()].find((x) => x.listo && !x.video && x.prompt === it.prompt_imagen);
      const b = G && G.tiles[1] && G.tiles[1].querySelector('[aria-label="' + L.favNo + '"]');
      if (!b) continue;
      puestos.add(id);
      CORAZON.pedidos.push({ t: seg(), id });
      MAQ++; b.click(); MAQ--;
    }
  }, 100);
  if (iv.unref) iv.unref();
  return () => clearInterval(iv);
}
const pedidosTx = () => CORAZON.pedidos.map((p) => p.t + ' ' + p.id).join(' · ') || 'ninguno';
const LISTO = (id) => '✓ Listo · ' + id + ' · imagen elegida en Flow — no la bajo';
const nListo = (id) => LOG().filter((l) => l === LISTO(id)).length;
const imgsBajadas = () => BAJADO.filter((b) => /\.(png|jpe?g|webp)$/i.test(b.final));
// el manifiesto <T>/_flow/extension/<id>.json (el último que bajó: data:application/json)
function manif(id) {
  const x = [...descargas].reverse().find((y) => String(y.url || '').startsWith('data:application/json') && String(y.filename || y.__pedido || '').replace(/\\/g, '/').endsWith('/_flow/extension/' + id + '.json'));
  if (!x) return null;
  try { return JSON.parse(decodeURIComponent(String(x.url).slice(String(x.url).indexOf(',') + 1))); } catch (e) { return { error: String(e) }; }
}
async function colaM13(tanda, its, extra, aLaVez) {
  const cola = { tanda, piezas: { m13: {} }, items: its.map((x) => ({ pieza: 'm13', carpeta: 'm13', tipo: 'imagen', ...x })), ...(extra || {}) };
  const r = await puente('cargar_cola', { cola, reemplazar: true });
  chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
  await CF.ajustarCfg(S, { a_la_vez: aLaVez || 1 });
  return its.map((x) => items().find((i) => i.id === x.id));
}
const P_MAD = 'Mujer de 50 años sentada en la cama de noche, se tapa un oído con la mano, gesto cansado.';
const P_I2 = 'Plano detalle de un reloj despertador que marca las tres de la mañana sobre una mesa de luz.';
const P_DER = 'La misma mujer durmiendo tranquila en su cama, luz tenue de velador.';
const P_BR = 'Ventana de un dormitorio con cortinas que se mueven con la brisa, luna llena afuera.';
const V_BR = 'Static camera. The curtains sway gently in the breeze.';
const V_AR = '[UGC, FEMALE, 50, ARGENTINIAN.] Sentada en la cama, habla a cámara. Audioline: "Hace meses que no duermo una noche entera por este zumbido."';
const clave = (id) => String(((prog(id) || {}).elegida || {}).key || '').replace(/^m:/, '');
// las comprobaciones de una imagen elegida que quedó en Flow
function enFlowOk(id) {
  const p = prog(id) || {};
  chequeo(p.estado === 'hecho' && p.fase === 'hecho', id + ': ' + p.estado + '/' + p.fase + ' (esperaba hecho)');
  chequeo(p.en_flow && p.en_flow.imagen === true && p.en_flow.n === 1, id + ': en_flow ' + JSON.stringify(p.en_flow));
  chequeo(p.en_flow && Array.isArray(p.en_flow.tarjetas) && p.en_flow.tarjetas.length === 1 && /^m:/.test(p.en_flow.tarjetas[0]), id + ': sin la clave firme en en_flow.tarjetas: ' + JSON.stringify(p.en_flow && p.en_flow.tarjetas));
  chequeo(!Object.keys(p.bajados || {}).length, id + ': bajados ' + JSON.stringify(p.bajados));
  chequeo(nListo(id) === 1, id + ': «' + LISTO(id) + '» ' + nListo(id) + ' vez/veces (esperaba 1: más es el bucle)');
  chequeo(LOG().some((l) => l.startsWith('✓ TERMINÓ BIEN · ' + id) && l.includes('la elegida queda en Flow (no la bajo)')), id + ': sin «✓ TERMINÓ BIEN · … la elegida queda en Flow (no la bajo)»: ' + LOG().filter((l) => l.includes(id)).slice(-3).join(' | '));
  const m = manif(id);
  chequeo(m && m.en_flow && m.en_flow.imagen === true && Array.isArray(m.variantes) && !m.variantes.length, id + ': el manifiesto ' + JSON.stringify(m).slice(0, 300));
}

const mid = (t) => { const i = t && t.querySelector('img'); return i ? i.getAttribute('data-media-id') : (t ? '¿' + (t.__g || '') + '?' : null); };
const vistaTx = () => { const p = primeraVisible(); return p ? mid(p.el) + '@' + Math.round(p.off) : '—'; };
// (0.7.2.13, coordinador 06-11) la vista de Leandro por su ANCLA: la 1.ª tarjeta a la vista con clave estable (data-media-id) y su
// distancia al borde de arriba, + el NODO de la 1.ª visible y la suya. El nombre de la 1.ª visible no sirve: puede estar generándose
// («¿1?») cuando se toma y llamarse «g1_0» al final. anclaIgual: la misma tarjeta en el mismo lugar ±2 px (y el mismo nodo arriba ±2 px)
function anclaVista() {
  const p = primeraVisible();
  for (const t of filasScr()) {
    const r = rectScr(t);
    if (r.height > 0 && r.bottom > SCR.y0 + 1 && r.top < SCR.y0 + SCR.alto && t.querySelector('img[data-media-id]')) return { key: mid(t), off: Math.round(r.top - SCR.y0), el0: p ? p.el : null, off0: p ? Math.round(p.off) : null };
  }
  return null;
}
const offDe = (key) => { const t = filasScr().find((x) => mid(x) === key); return t ? Math.round(rectScr(t).top - SCR.y0) : null; };
function anclaIgual(a) {
  if (!a) return false;
  const o = offDe(a.key);
  const p = primeraVisible();
  return o != null && Math.abs(o - a.off) <= 2 && !!p && p.el === a.el0 && Math.abs(Math.round(p.off) - a.off0) <= 2;
}
const anclaTx = (a) => (a ? a.key + '@' + a.off + ' (ahora @' + offDe(a.key) + ')' : 'sin ancla');
const movsTx = (ms) => ms.map((x) => x.de + ':' + x.desde + '→' + x.a).join(' ');
// la madre en la grilla que scrollea: la 1.ª corrida M (se elige con el ❤, no se baja); entre corridas Leandro deja la grilla en
// yLeandro; la 2.ª corrida, en la MISMA tanda, la derivada D → {vista de Leandro antes, desde dónde mirar movs / hovers / envíos,
// iEnv = SCR.movs al clic de envío de D}
async function madreYDerivada(yLeandro) {
  scrActivar({ menuHover: true });
  const its = [{ id: 'm13-M', prompt_imagen: P_MAD }, { id: 'm13-D', derivada_de: 'm13-M', prompt_imagen: P_DER }].map((x) => ({ pieza: 'm13', carpeta: 'm13', tipo: 'imagen', ...x }));
  await colaM13('M13L', [its[0]]);
  FAV.add(P_MAD);
  await panel('empezar');
  await hasta(() => fin() || nListo('m13-M') > 2, 150e3, 'la madre hecha');
  await esperar(1500);
  chequeo(estado() === 'terminado' && prog('m13-M').estado === 'hecho', '(precondición) la madre: ' + estado() + ' · ' + JSON.stringify(prog('m13-M')).slice(0, 200));
  if (yLeandro) { scrollLeandro(yLeandro); await esperar(2000); }   // > 1,5 s: ya no es «Leandro moviendo ahora»
  const tM = clave('m13-M') && d.querySelector('#grilla img[data-media-id="' + clave('m13-M') + '"]');
  const o = { vista: vistaTx(), i0: SCR.movs.length, h0: HOVERS.length, e0: ENVIOS.length, iEnv: null, madreTop: tM ? Math.round(rectScr(tM.closest('.tile')).top - SCR.y0) : null };
  FLOW.alEnviar = (g, info) => { if (info.prompt === P_DER && o.iEnv == null) o.iEnv = SCR.movs.length; return null; };
  const r = await puente('cargar_cola', { cola: { tanda: 'M13L', piezas: { m13: {} }, items: its } });
  chequeo(r && r.ok, 'cargar_cola (2.ª, la misma tanda): ' + JSON.stringify(r));
  FAV.add(P_DER);
  await panel('empezar');
  await hasta(() => fin() || nListo('m13-D') > 2, 150e3, 'la derivada');
  await esperar(3500);   // + el vigía de la vista (3 s)
  chequeo(estado() === 'terminado' && prog('m13-D').estado === 'hecho', 'no terminó: ' + estado() + ' · D ' + prog('m13-D').estado + ' · ' + ultimas(6));
  const eD = ENVIOS.slice(o.e0).find((e) => !e.video && e.prompt === P_DER);
  chequeo(eD && clave('m13-M') && eD.chips.includes(clave('m13-M')), 'la derivada no salió con la madre: ' + JSON.stringify(eD && eD.chips) + ' · madre ' + clave('m13-M'));
  chequeo(o.iEnv != null, 'sin el clic de envío de la derivada');
  o.antesEnvio = SCR.movs.slice(o.i0, o.iEnv == null ? undefined : o.iEnv);
  o.siv = SCR.movs.slice(o.i0).filter((x) => x.de === 'ext-siv');
  o.madre = LOG().filter((l) => /^· la imagen madre/.test(l));
  return o;
}

// (0.7.2.13 ↕) una imagen que sale y se BAJA con la grilla que scrollea; mientras se genera, Leandro baja la grilla hasta dejar la
// que va a tener el ❤ (FAV: tiles[1]) FUERA de su vista, a 250-300 px del hover. o.antesDeCentrar(r0): «Leandro» justo antes de
// que la extensión mire si la tarjeta se ve (el 1.er elementFromPoint en la grilla) · o.alHover(r0): cuando el ratón de la bajada
// llega a la tarjeta (el 1.er HOVERS)
async function bajadaFuera(o = {}) {
  scrActivar({ menuHover: true });
  let G = null;
  FLOW.alEnviar = (g, info) => (info.video || G ? null : { dura: 12000, alClic: (x) => { G = x; } });
  await colaM13('M13V', [{ id: 'm13-V', prompt_imagen: P_MAD }]);
  FAV.add(P_MAD);
  await panel('empezar');
  await hasta(() => !!G, 60e3, 'el envío');
  await esperar(6000);   // el paso del envío y su vigía (3 s) ya pasaron; las tarjetas salen a los 12 s
  const r = filasScr().indexOf(G.tiles[1]);
  const T = r <= 2 ? 250 : r * 100 + 50;
  scrollLeandro(T);
  const r0 = { T, r, vista: vistaTx(), ancla: anclaVista(), i0: SCR.movs.length };
  chequeo(!!r0.ancla, '(precondición) ninguna tarjeta con clave a la vista de Leandro: ' + r0.vista);
  if (o.antesDeCentrar) {
    const efp = d.elementFromPoint;
    let armado = true;
    d.elementFromPoint = (x, y) => { if (armado && x >= SCR.x0 - 10) { armado = false; o.antesDeCentrar(r0); } return efp(x, y); };
  }
  if (o.alHover) {
    const push = HOVERS.push;
    let una = true;
    HOVERS.push = function (...a) { const n = push.apply(this, a); if (una) { una = false; o.alHover(r0); } return n; };
  }
  await hasta(() => fin() || imgsBajadas().length > 0, 90e3, 'la bajada');
  await hasta(fin, 60e3, 'terminado');
  await esperar(3500);   // + la vigía de la vista (3 s)
  chequeo(estado() === 'terminado' && prog('m13-V').estado === 'hecho', 'no terminó: ' + estado() + ' · ' + prog('m13-V').estado + ' · ' + ultimas(6));
  chequeo(imgsBajadas().length === 1, 'imágenes bajadas: ' + (imgsBajadas().map((b) => b.final).join(' ') || 'ninguna'));
  r0.movs = SCR.movs.slice(r0.i0);
  r0.siv = r0.movs.filter((x) => x.de === 'ext-siv');
  r0.salto = LOG().filter((l) => /^↕ la vista saltó \d+ px en «/.test(l));
  chequeo(r0.siv.length >= 1, '(precondición) la bajada no trajo la tarjeta (scrollIntoView): ' + movsTx(r0.movs));
  return r0;
}
// un clic de Leandro (mousedown/mouseup/click de verdad: isTrusted por el proxy) · x/y = offsetX/offsetY (la barra: más allá de clientWidth)
function clicLeandro(el, ty, x) {
  MAQ++;
  try {
    for (const t of ty || ['mousedown', 'mouseup', 'click']) {
      const e = new W.MouseEvent(t, { bubbles: true, cancelable: true, button: 0 });
      e.__cdp = true;
      if (x != null) Object.defineProperty(e, 'offsetX', { value: x });
      el.dispatchEvent(e);
    }
  } finally { MAQ--; }
}
const RE_NOS = /\(nosotros: acercar el ratón\): la devolví a donde estaba$/;
// (0.7.2.13) el clic con la pestaña OCULTA: m13-O1 a la vista, m13-O2 oculta desde su prompt (timers ≥ 1 s) → {its, t1, t2} (tramos)
const P_O2 = 'Vaso de agua con hielo sobre una mesa de madera, luz de la mañana.';
const RE_CAYO = /^· el clic de «Iniciar generación» \(pestaña oculta, sin esperas\) cayó en «(.+)», no en el botón: no salió nada — lo repito una vez por el camino normal$/;
async function dosOcultas(tanda) {
  const its = await colaM13(tanda, [{ id: 'm13-O1', prompt_imagen: P_I2 }, { id: 'm13-O2', prompt_imagen: P_O2 }]);
  const parar = corazonAlPedir();   // (0.7.2.13, coordinador 06-11) el ❤ cuando la extensión lo pide, no con un timer
  let tOc = null;
  FLOW.alEscribir = (val) => { if (tOc == null && val === P_O2) { tOc = seg(); pestanaOculta(true, 1000); } };
  try {
    await panel('empezar');
    await hasta(() => fin(), 300e3, 'terminado');
    await esperar(500);
  } finally { parar(); }
  chequeo(its.every((x) => CORAZON.pedidos.some((p) => p.id === x.id)), 'no pasó por «Esperan tu elección» de cada imagen (el ❤ no se pidió): ' + pedidosTx());
  chequeo(tOc != null, '(precondición) no se escribió el prompt de m13-O2');
  chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 200) + '» · ' + ultimas(6));
  for (const x of its) chequeo(prog(x.id).estado === 'hecho', x.id + ': ' + prog(x.id).estado);
  const tr = (id) => { const A = (prog(id).g_img || {}).armado; return A ? Object.fromEntries(A.tramos.map((t) => [t.que, t.ms])) : null; };
  const t1 = tr('m13-O1'), t2 = tr('m13-O2');
  chequeo(t1 && t2, 'sin el armado por tramos: ' + JSON.stringify({ t1, t2 }));
  chequeo(!LOG().some((l) => /pudo haber salido/.test(l)), 'quedó un dudoso: ' + LOG().filter((l) => /pudo haber salido/.test(l)).join(' | '));
  chequeo(!LOG().some((l) => /^↻ /.test(l)), 'reenvío por «no apareció»: ' + LOG().filter((l) => /^↻ /.test(l)).join(' | '));
  chequeo(ENVIOS.length === 2, ENVIOS.length + ' envíos (esperaba 2): ' + ENVIOS.map((x) => String(x.prompt).slice(0, 20)).join(' · '));
  return { its, t1: t1 || {}, t2: t2 || {} };
}
const trTx = (t) => Object.entries(t).map(([k, v]) => k + ' ' + v).join(' · ');
const clicMs = (t) => (t.centrar || 0) + (t['ratón'] || 0) + (t.eco || 0) + (t.clic || 0);

const E = {
  async 'm13-img-sin-bajar'() {
    const its = await colaM13('M13A', [
      { id: 'm13-M', prompt_imagen: P_MAD },
      { id: 'm13-I2', prompt_imagen: P_I2 },
      { id: 'm13-D', derivada_de: 'm13-M', prompt_imagen: P_DER },
      { id: 'm13-B', tipo: 'video_broll', prompt_imagen: P_BR, prompt_video: V_BR },
      { id: 'm13-A', tipo: 'video_aroll', depende_de: ['m13-M'], prompt_video: V_AR },
    ]);
    chequeo(store.cfg.bajarImagenes === undefined, '(precondición) «bajar imágenes» no está como viene: ' + JSON.stringify(store.cfg));
    its.filter((x) => x.prompt_imagen).forEach((x) => FAV.add(x.prompt_imagen));   // el ❤ de Leandro en su tarjeta 2
    await panel('empezar');
    // tope de vueltas: una imagen que vuelve a «✓ Listo» es el bucle (no se espera al tope de tiempo)
    await hasta(() => fin() || ['m13-M', 'm13-I2', 'm13-D'].some((id) => nListo(id) > 2), 300e3, 'terminado');
    await esperar(1500);
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 200) + '» · ' + ultimas(6));
    for (const x of its) chequeo(prog(x.id).estado === 'hecho', x.id + ': ' + prog(x.id).estado);
    for (const id of ['m13-M', 'm13-I2', 'm13-D']) enFlowOk(id);
    chequeo(!imgsBajadas().length, 'bajó imágenes: ' + imgsBajadas().map((b) => b.final).join(' '));
    chequeo(!BAJADO.length, 'bajó algo (los videos también quedan en Flow): ' + BAJADO.map((b) => b.final).join(' '));
    const desc = CLICS.filter((c) => /descargar|download/i.test(c.que));
    chequeo(!desc.length, 'tocó «Descargar»: ' + desc.map((c) => c.t + ' ' + c.que).join(' · '));
    chequeo(!HOVERS.length, HOVERS.length + ' hover(s) a una tarjeta (esperaba 0: no hay nada que bajar): ' + HOVERS.slice(0, 5).map((h) => h.t + ' ' + h.que).join(' · '));
    chequeo(!LOG().some((l) => /^Bajado /.test(l)), 'renglón «Bajado …»: ' + LOG().filter((l) => /^Bajado /.test(l)).join(' | '));
    // la derivada y los dos videos toman la madre (o su imagen) por el menú de la tarjeta, sin archivo en disco
    chequeo(LOG().includes('· la imagen madre: por el menú de la tarjeta'), 'la derivada no tomó la madre por el menú: ' + LOG().filter((l) => /^· la imagen madre/.test(l)).join(' | '));
    const eD = ENVIOS.find((e) => !e.video && e.prompt === P_DER);
    chequeo(eD && clave('m13-M') && eD.chips.includes(clave('m13-M')), 'la derivada no salió con la madre: ' + JSON.stringify(eD && eD.chips) + ' · madre ' + clave('m13-M'));
    const ini = LOG().filter((l) => /^· la imagen (en «Inicio»|de la pieza): por el menú de la tarjeta$/.test(l));
    chequeo(ini.length === 2, 'los videos no tomaron su imagen por el menú (' + ini.length + '): ' + LOG().filter((l) => /^· la imagen (en «Inicio»|de la pieza)/.test(l)).join(' | '));
    const eA = ENVIOS.find((e) => e.video && e.prompt === V_AR);
    chequeo(eA && (eA.inicio === clave('m13-M') || eA.chips.includes(clave('m13-M'))), 'el a-roll no salió con la madre: ' + JSON.stringify(eA && { inicio: eA.inicio, chips: eA.chips }));
    const r = store.resumen || {};
    chequeo(!(r.en_flow || []).some((id) => ['m13-M', 'm13-I2', 'm13-D'].includes(id)), 'el resumen cuenta una imagen como «los bajás vos»: ' + JSON.stringify(r.en_flow));
    return its.map((x) => x.id.slice(4) + ' ' + prog(x.id).estado).join(' · ') + ' · bajadas ' + BAJADO.length + ' · hovers ' + HOVERS.length + ' · ' + ini.length + ' «Inicio» por el menú';
  },

  // el opt-in del ÍTEM: «"bajar": true» baja ésa (una vez); la otra queda en Flow
  async 'm13-img-opt-item'() {
    const its = await colaM13('M13B', [{ id: 'm13-X', prompt_imagen: P_MAD, bajar: true }, { id: 'm13-Y', prompt_imagen: P_I2 }]);
    its.forEach((x) => FAV.add(x.prompt_imagen));
    await panel('empezar');
    await hasta(() => fin() || nListo('m13-Y') > 2, 200e3, 'terminado');
    await esperar(1500);
    return optFin('m13-X', 'm13-Y');
  },
  // el opt-in de la COLA: «bajarImagenes: true» las baja; «"bajar": false» en un ítem la apaga igual
  async 'm13-img-opt-cola'() {
    const its = await colaM13('M13C', [{ id: 'm13-X', prompt_imagen: P_MAD }, { id: 'm13-Y', prompt_imagen: P_I2, bajar: false }], { bajarImagenes: true });
    chequeo(store.cola && store.cola.bajarImagenes === true, '(precondición) la cola no guardó bajarImagenes: ' + JSON.stringify(store.cola && store.cola.bajarImagenes));
    its.forEach((x) => FAV.add(x.prompt_imagen));
    await panel('empezar');
    await hasta(() => fin() || nListo('m13-Y') > 2, 200e3, 'terminado');
    await esperar(1500);
    return optFin('m13-X', 'm13-Y');
  },

  // la madre en Flow de una corrida anterior, repuesta del manifiesto (sin `elegida`): la derivada la toma por su tarjeta
  async 'm13-img-repuesta'() {
    const [M] = await colaM13('M13R', [{ id: 'm13-M', prompt_imagen: P_MAD }]);
    FAV.add(M.prompt_imagen);
    await panel('empezar');
    await hasta(() => fin() || nListo('m13-M') > 2, 150e3, 'la madre hecha');
    await esperar(1500);
    chequeo(estado() === 'terminado' && prog('m13-M').estado === 'hecho' && prog('m13-M').en_flow, '(precondición) la madre no quedó en Flow: ' + estado() + ' · ' + JSON.stringify(prog('m13-M')).slice(0, 200));
    const ef = JSON.parse(JSON.stringify(prog('m13-M').en_flow || {}));
    const k = clave('m13-M');
    // otra lista: el `prog` se borra y vuelve del manifiesto (como `cola --estado`): estado «en flow» + en_flow, sin elegida
    store.prog = {};
    store.enFlowGuardado = {};
    const cola = { tanda: 'M13R', piezas: { m13: {} }, items: [{ id: 'm13-M', prompt_imagen: P_MAD }, { id: 'm13-D', derivada_de: 'm13-M', prompt_imagen: P_DER }].map((x) => ({ pieza: 'm13', carpeta: 'm13', tipo: 'imagen', ...x })) };
    const r = await CF.cargarCola(S, { cola, origen: 'puente', reemplazar: true, estado: { 'm13-M': { estado: 'en flow', en_flow: ef } } });
    chequeo(r && r.ok, 'cargarCola con el estado: ' + JSON.stringify(r).slice(0, 300));
    const pm = prog('m13-M') || {};
    chequeo(pm.estado === 'hecho' && pm.en_flow && !pm.elegida, '(precondición) la madre no volvió como del manifiesto: ' + JSON.stringify(pm).slice(0, 300));
    FAV.add(P_DER);
    const e0 = ENVIOS.length;
    await panel('empezar');
    await hasta(() => fin() || nListo('m13-D') > 2, 150e3, 'la derivada');
    await esperar(1500);
    chequeo(estado() === 'terminado' && prog('m13-D').estado === 'hecho', 'no terminó: ' + estado() + ' · D ' + prog('m13-D').estado + ' · «' + String(run().msg || '').slice(0, 200) + '»');
    chequeo(!LOG().some((l) => /^Falta tu mano/.test(l)) && !run().mano, 'pidió la mano: ' + ultimas(6));
    chequeo(LOG().includes('· la imagen madre: por el menú de la tarjeta'), 'la derivada no tomó la madre por su tarjeta: ' + LOG().filter((l) => /^· la imagen madre/.test(l)).join(' | '));
    const eD = ENVIOS.slice(e0).find((e) => !e.video && e.prompt === P_DER);
    chequeo(eD && k && eD.chips.includes(k), 'la derivada no salió con la madre (' + k + '): ' + JSON.stringify(eD && eD.chips));
    chequeo(ENVIOS.slice(e0).every((e) => e.prompt !== P_MAD), 'la madre salió DE NUEVO: ' + ENVIOS.slice(e0).map((e) => e.prompt.slice(0, 20)).join(' · '));
    chequeo(!imgsBajadas().length, 'bajó imágenes: ' + imgsBajadas().map((b) => b.final).join(' '));
    return 'madre ' + k + ' (repuesta sin elegida) → D chips ' + JSON.stringify(eD && eD.chips) + ' · ' + prog('m13-D').estado;
  },

  // (0.7.2.13) la madre FUERA de la vista → «la lista», sin mover la grilla
  async 'm13-img-lista-fuera'() {
    const o = await madreYDerivada(500);
    chequeo(o.madreTop != null && o.madreTop + SCR.fila <= 0, '(precondición) la madre debía quedar FUERA de la vista: a ' + o.madreTop + ' px del borde de arriba de la grilla · vista ' + o.vista);
    chequeo(o.madre.length === 1 && o.madre[0] === '· la imagen madre: por la lista', 'la madre (fuera de la vista) no entró por «la lista»: ' + o.madre.join(' | '));
    chequeo(!o.antesEnvio.length, 'la grilla se movió antes del envío de la derivada (esperaba 0 px): ' + movsTx(o.antesEnvio));
    chequeo(!o.siv.length, 'la extensión centró una tarjeta (scrollIntoView): ' + movsTx(o.siv));
    chequeo(HOVERS.length === o.h0, (HOVERS.length - o.h0) + ' hover(s) a una tarjeta en la 2.ª corrida (esperaba 0): ' + HOVERS.slice(o.h0, o.h0 + 4).map((h) => h.t + ' ' + h.que).join(' · '));
    chequeo(vistaTx() === o.vista, 'la vista de Leandro: ' + o.vista + ' → ' + vistaTx());
    return 'vista ' + o.vista + ' → ' + vistaTx() + ' · ' + o.madre.join(' | ') + ' · movs antes del envío ' + o.antesEnvio.length + ' · hovers ' + (HOVERS.length - o.h0);
  },
  // (0.7.2.13) la madre A LA VISTA → los 3 puntitos, como siempre (sin mover la grilla)
  async 'm13-img-lista-visible'() {
    const o = await madreYDerivada(0);
    chequeo(o.madreTop != null && o.madreTop >= 0 && o.madreTop + SCR.fila <= SCR.alto, '(precondición) la madre debía quedar A LA VISTA: a ' + o.madreTop + ' px · vista ' + o.vista);
    chequeo(o.madre.length === 1 && o.madre[0] === '· la imagen madre: por el menú de la tarjeta', 'la madre (a la vista) no entró por el menú de la tarjeta: ' + o.madre.join(' | '));
    chequeo(!o.antesEnvio.length, 'la grilla se movió antes del envío de la derivada (esperaba 0 px): ' + movsTx(o.antesEnvio));
    chequeo(!o.siv.length, 'la extensión centró una tarjeta (scrollIntoView): ' + movsTx(o.siv));
    chequeo(HOVERS.length > o.h0, 'sin el hover de los 3 puntitos en la 2.ª corrida');
    return 'vista ' + o.vista + ' → ' + vistaTx() + ' · ' + o.madre.join(' | ') + ' · hovers ' + (HOVERS.length - o.h0);
  },
  // (0.7.2.13, captura de Leandro) el respaldo «Favoritos» de la lista: elige la del ❤ sin escribir y devuelve el orden y la pestaña
  async 'm13-img-lista-favoritos'() {
    scrActivar({ menuHover: true });
    FLOW.ordenLista = true;
    FLOW.listaMax = 4;   // la lista trae f1…f4: ninguna de las dos «Glass of water with ice» (f7, f9)
    const T = 'Glass of water with ice';
    const img = (k) => d.querySelector('#grilla img[data-media-id="' + k + '"]');
    for (const k of ['f7', 'f9']) img(k).setAttribute('alt', T);
    const b9 = img('f9').closest('.tile').querySelector('[aria-label="' + L.favNo + '"]');
    MAQ++; b9.click(); MAQ--;   // el ❤ de Leandro, sólo en f9
    chequeo(!!img('f9').closest('.tile').querySelector('[aria-label="' + L.favSi + '"]') && !img('f7').closest('.tile').querySelector('[aria-label="' + L.favSi + '"]'), '(precondición) el ❤ sólo en f9');
    const BUSCO = [];
    const exec = d.execCommand;
    d.execCommand = (cmd, ui, val) => { const x = d.activeElement; if (x && x.matches && x.matches('input[placeholder*="Buscar recursos"]')) BUSCO.push(String(val)); return exec(cmd, ui, val); };
    let iEnv = null;
    FLOW.alEnviar = (g, info) => { if (info.video && iEnv == null) iEnv = SCR.movs.length; return null; };
    const n0 = NOTAS.length;
    await CF.cargarPegado(S, { tipo: 'ugc', texto: UGC(1), imagen: T });
    await CF.ajustarCfg(S, { a_la_vez: 1 });
    await panel('empezar');
    await hasta(() => iEnv != null || fin(), 120e3, 'el envío del video');
    await esperar(1000);
    const e = ENVIOS.find((x) => x.video);
    chequeo(e && (e.inicio === 'f9' || (e.chips || []).includes('f9')) && e.inicio !== 'f7' && !(e.chips || []).includes('f7'), 'el video no salió con la del ❤ (f9): ' + JSON.stringify(e && { inicio: e.inicio, chips: e.chips }));
    const ln = LOG().filter((l) => /^· la imagen (en «Inicio»|de la pieza): /.test(l));
    chequeo(ln.length === 1 && /: por la lista \(filtrada por «Favoritos»\)$/.test(ln[0]), 'no entró por la lista filtrada: ' + ln.join(' | ') + ' · ' + ultimas(5));
    const nn = NOTAS.slice(n0).filter((x) => / (ORDEN|PESTAÑA) /.test(x)).map((x) => x.replace(/^\S+ /, ''));
    chequeo(nn.join(' > ') === 'ORDEN Favoritos > PESTAÑA Imágenes > PESTAÑA Todo > ORDEN Recientes', 'el orden de la lista: ' + (nn.join(' > ') || 'nunca cambió'));
    chequeo(LISTA.orden === 'Recientes' && LISTA.pestana === 'Todo', 'la lista quedó en «' + LISTA.orden + '» / «' + LISTA.pestana + '» (esperaba Recientes / Todo)');
    chequeo(!BUSCO.length, 'escribió en «Buscar recursos»: ' + BUSCO.join(' | '));
    const antes = SCR.movs.slice(0, iEnv == null ? undefined : iEnv);
    chequeo(!antes.length, 'la grilla se movió antes del envío: ' + movsTx(antes));
    return (ln[0] || '—') + ' · ' + nn.join(' > ') + ' · inicio ' + (e && e.inicio) + ' · búsqueda ' + BUSCO.length;
  },

  // (0.7.2.13 ↕) el hover de la bajada trae la tarjeta 250-300 px: el renglón (antes: sólo más de 300) y la vista vuelve
  async 'm13-vista-hover'() {
    const o = await bajadaFuera();
    const px = Math.abs(o.siv[0].a - o.siv[0].desde);
    chequeo(px >= 150 && px <= 300, '(precondición) el salto del hover: ' + px + ' px (esperaba 150-300)');
    chequeo(o.salto.length === 1 && RE_NOS.test(o.salto[0]), 'el renglón «↕»: ' + (o.salto.join(' | ') || 'NINGUNO') + ' · movs ' + movsTx(o.movs));
    chequeo(SCR.top === o.T && anclaIgual(o.ancla), 'la vista de Leandro: ' + o.vista + ' (' + o.T + ') → ' + vistaTx() + ' (' + SCR.top + ') · ancla ' + anclaTx(o.ancla));
    return 'fila ' + o.r + ' · Leandro en ' + o.T + ' · hover ' + px + ' px · ' + o.salto.join(' | ') + ' · al final ' + SCR.top + ' · ancla ' + anclaTx(o.ancla);
  },
  // (0.7.2.13 ↕) Leandro aprieta el ❤ de OTRA tarjeta mientras el ratón de la bajada está en la suya: un clic no es un scroll
  async 'm13-vista-clic-corazon'() {
    let b = null;
    const o = await bajadaFuera({ alHover: () => {
      b = d.querySelector('#grilla img[data-media-id="f2"]').closest('.tile').querySelector('[aria-label="' + L.favNo + '"]');
      if (b) clicLeandro(b);
    } });
    chequeo(b && b.getAttribute('aria-label') === L.favSi, '(precondición) el ❤ de Leandro en f2: ' + (b ? b.getAttribute('aria-label') : 'sin el botón'));
    chequeo(o.salto.length === 1 && RE_NOS.test(o.salto[0]), 'el renglón «↕»: ' + (o.salto.join(' | ') || 'NINGUNO') + ' · movs ' + movsTx(o.movs));
    chequeo(SCR.top === o.T && anclaIgual(o.ancla), 'la vista no volvió (¿el clic contó como scroll?): ' + o.vista + ' (' + o.T + ') → ' + vistaTx() + ' (' + SCR.top + ') · ancla ' + anclaTx(o.ancla));
    return 'Leandro en ' + o.T + ' · ❤ en f2 durante el hover · ' + o.salto.join(' | ') + ' · al final ' + SCR.top + ' · ancla ' + anclaTx(o.ancla);
  },
  // (0.7.2.13 ↕) Leandro ARRASTRA la barra de la grilla mientras el ratón de la bajada está en la tarjeta: eso sí es suyo
  async 'm13-vista-barra'() {
    let T3 = null;
    const o = await bajadaFuera({ alHover: () => {
      const G = d.getElementById('grilla');
      Object.defineProperty(G, 'clientWidth', { configurable: true, get: () => 500 });
      T3 = Math.min(filasScr().length * SCR.fila - SCR.alto, SCR.top + 200);
      clicLeandro(G, ['mousedown'], 510);   // en la barra (offsetX > clientWidth)
      moverGrilla(T3, 'Leandro');           // la arrastra (el 'scroll' sale en el tick siguiente)
      setTimeout(() => clicLeandro(G, ['mouseup']), 60);
    } });
    chequeo(T3 != null && T3 !== o.T, '(precondición) la barra: ' + T3);
    chequeo(SCR.top === T3, 'le pisamos la barra a Leandro: quedó en ' + SCR.top + ' (la dejó en ' + T3 + ') · movs ' + movsTx(o.movs));
    chequeo(!SCR.movs.slice(o.i0).some((x) => x.de === 'ext' && x.a === o.T), 'la devolvimos a ' + o.T + ' (lo de antes de la barra): ' + movsTx(o.movs));
    return 'Leandro en ' + o.T + ' → barra a ' + T3 + ' · al final ' + SCR.top + ' · ' + (o.salto.join(' | ') || 'sin renglón');
  },
  // (0.7.2.13 ↕) Leandro mueve la rueda justo antes de que la bajada traiga la tarjeta: vuelve a SU vista nueva (rebase), con el
  // renglón de lo nuestro
  async 'm13-vista-rebase'() {
    let T2 = null;
    const o = await bajadaFuera({ antesDeCentrar: (r0) => { T2 = r0.r <= 2 ? 400 : r0.r * 100 + 200; scrollLeandro(T2); } });
    chequeo(T2 != null, '(precondición) la extensión no miró si la tarjeta se veía');
    chequeo(SCR.top === T2, 'la vista quedó en ' + SCR.top + ' (Leandro la movió a ' + T2 + ' durante el paso; antes ' + o.T + ') · movs ' + movsTx(o.movs));
    chequeo(o.salto.length === 1 && RE_NOS.test(o.salto[0]), 'el renglón «↕»: ' + (o.salto.join(' | ') || 'NINGUNO') + ' · movs ' + movsTx(o.movs));
    return 'Leandro ' + o.T + ' → ' + T2 + ' (rueda en el paso) · al final ' + SCR.top + ' · ' + o.salto.join(' | ');
  },

  // la pestaña OCULTA con la escala confirmada: el clic de envío sin esperas
  async 'm13-oculto-rapido'() {
    const { t1, t2 } = await dosOcultas('M13O');
    for (const k of ['foto', 'centrar', 'ratón', 'eco', 'clic']) chequeo(k in t1, 'm13-O1 (a la vista) sin el tramo «' + k + '»: ' + trTx(t1));
    chequeo('foto' in t2 && 'centrar' in t2 && 'ratón' in t2, 'm13-O2 sin los tramos del clic: ' + trTx(t2));
    chequeo(!('eco' in t2), 'm13-O2 (oculta) esperó el eco del ratón: ' + trTx(t2));
    chequeo(clicMs(t2) < 500, 'el clic oculto tardó ' + clicMs(t2) + ' ms (esperaba < 500, sin esperas): ' + trTx(t2));
    chequeo(!LOG().some((l) => RE_CAYO.test(l)), 'dijo que el clic cayó fuera: ' + LOG().filter((l) => RE_CAYO.test(l)).join(' | '));
    chequeo(NOTAS.some((x) => /PESTAÑA OCULTA/.test(x)), '(precondición) la pestaña no se ocultó');
    return 'O1 ' + trTx(t1) + ' | O2 (oculta) ' + trTx(t2) + ' · clic ' + clicMs(t2) + ' ms';
  },

  // el mousedown del clic rápido cae en un cartel encima del botón: UNA vez por el camino normal
  async 'm13-oculto-falla'() {
    let tapa = null, n = 0;
    FLOW.alRaton = (p, el) => {
      if (!PEST.oculta || n >= 2 || !(p.type === 'mousePressed' || p.type === 'mouseReleased')) return null;
      if (!(el && el.closest && el.closest('[aria-label="Iniciar generación"]'))) return null;
      if (!tapa) { tapa = d.createElement('div'); tapa.setAttribute('aria-label', 'Sugerencia de Flow'); d.body.appendChild(tapa); }
      n++;
      return tapa;
    };
    const { t2 } = await dosOcultas('M13F');
    chequeo(n === 2, '(precondición) el cartel no tapó el clic oculto (' + n + ' eventos)');
    const cayo = LOG().filter((l) => RE_CAYO.test(l));
    chequeo(cayo.length === 1 && RE_CAYO.exec(cayo[0])[1] === 'Sugerencia de Flow', 'el renglón «cayó en …»: ' + (cayo.join(' | ') || 'NINGUNO') + ' · ' + ultimas(6));
    const ct = CLICS.filter((c) => c.que === 'Sugerencia de Flow').length;
    chequeo(ct === 1, ct + ' clic(s) en el cartel (esperaba 1)');
    chequeo('eco' in t2, 'el reintento no fue por el camino normal (sin «eco»): ' + trTx(t2));
    return 'O2 ' + trTx(t2) + ' · ' + cayo[0];
  },

  // Chrome minimizado desde antes de Empezar, con los timers a 1/min: el tic del SW la hace avanzar
  async 'm13-min-tic'() {
    await colaM13('M13T', [{ id: 'm13-T1', prompt_imagen: P_I2 }]);
    const parar = corazonAlPedir();   // (0.7.2.13, coordinador 06-11) el ❤ cuando la extensión lo pide, no con un timer
    pestanaOculta(true, 60e3);
    const t0 = Date.now();
    try {
      await panel('empezar');
      await hasta(() => fin(), 150e3, 'terminado con la pestaña oculta (timers ≥ 60 s)');
    } finally { parar(); }
    const ms = Date.now() - t0;
    chequeo(CORAZON.pedidos.some((p) => p.id === 'm13-T1'), 'no pasó por «Esperan tu elección» (el ❤ no se pidió): ' + pedidosTx());
    chequeo(estado() === 'terminado' && prog('m13-T1').estado === 'hecho', 'no terminó: ' + estado() + ' · m13-T1 ' + prog('m13-T1').estado + ' · ' + ultimas(6));
    chequeo(ENVIOS.length === 1, ENVIOS.length + ' envíos (esperaba 1)');
    chequeo(NOTAS.some((x) => / PESTAÑA OCULTA \(timers ≥ 60000 ms\)/.test(x)), 'precondición: la pestaña no quedó oculta con los timers frenados');
    const n1 = TIC_N.n;
    await esperar(1500);
    chequeo(n1 > 0, 'el SW no mandó ningún tic');
    chequeo(TIC_N.n - n1 <= 2, 'el tic sigue con la corrida terminada: ' + n1 + ' → ' + TIC_N.n);
    return 'terminó en ' + Math.round(ms / 100) / 10 + ' s con la pestaña oculta (timers ≥ 60 s) · ' + n1 + ' tics · ❤ pedido ' + pedidosTx() + ' · autoDiscardable ' + DESCARTE.map((x) => x.v).join('→');
  },

  // autoDiscardable: false mientras corre, true al terminar · la recarga tras un DESCARTE lo dice
  async 'm13-min-descarte'() {
    await colaM13('M13D', [{ id: 'm13-D1', prompt_imagen: P_I2 }]);
    const parar = corazonAlPedir();   // (0.7.2.13, coordinador 06-11) el ❤ cuando la extensión lo pide, no con un timer
    let rec = false;
    FLOW.alEscribir = (val) => { if (!rec && val === P_I2) { rec = true; FLOW.descartada = true; setTimeout(() => { recargar().catch((e) => FALLAS.push('recargar: ' + e)); }, 0); } };
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && /^Chrome descartó/.test(run().msg || ''), 30e3, 'la pausa tras el descarte');
    const m = run().msg || '';
    chequeo(/^Chrome descartó la pestaña de Flow \(memoria\) y la recargó: Seguir /.test(m), 'la pausa no dice el descarte: «' + m.slice(0, 200) + '»');
    chequeo(!!run().descartada, 'sin run.descartada: ' + JSON.stringify(run()).slice(0, 300));
    chequeo(LOG().includes('Chrome descartó la pestaña de Flow (memoria) y la recargó · en pausa hasta Seguir'), 'el registro no dice el descarte: ' + ultimas(6));
    chequeo(DESCARTE.length && DESCARTE[0].v === false && DESCARTE[DESCARTE.length - 1].v === false, 'autoDiscardable al arrancar / en la pausa: ' + JSON.stringify(DESCARTE));
    FLOW.descartada = false;
    const r = await panel('seguir');
    chequeo(r && r.ok, 'Seguir: ' + JSON.stringify(r));
    try {
      await hasta(() => fin() && estado() !== 'pausa', 120e3, 'terminado tras Seguir');
      await esperar(800);
    } finally { parar(); }
    chequeo(estado() === 'terminado' && prog('m13-D1').estado === 'hecho', 'no terminó: ' + estado() + ' · ' + prog('m13-D1').estado + ' · ' + ultimas(6));
    chequeo(CORAZON.pedidos.some((p) => p.id === 'm13-D1'), 'no pasó por «Esperan tu elección» (el ❤ no se pidió): ' + pedidosTx());
    chequeo(DESCARTE.length >= 2 && DESCARTE[DESCARTE.length - 1].v === true, 'autoDiscardable al terminar: ' + JSON.stringify(DESCARTE));
    return 'autoDiscardable ' + DESCARTE.map((x) => x.t + ' ' + x.v).join(' → ') + ' · «' + m.slice(0, 90) + '»';
  },

  // como antes (clic_oculto_rapido false) y el eco 30 ms tarde: se espera por EVENTO
  async 'm13-oculto-eco'() {
    const { t1, t2 } = await dosOcultas('M13E');
    chequeo('eco' in t1 && 'eco' in t2, 'sin el tramo «eco»: ' + trTx(t1) + ' | ' + trTx(t2));
    chequeo(t2.eco < 600, 'el eco (oculta, 30 ms tarde) tardó ' + t2.eco + ' ms (esperaba < 600: por evento)');
    chequeo(t2['ratón'] >= 900, '(precondición) la pestaña oculta no frenó el raw(40) del acercamiento: ratón ' + t2['ratón'] + ' ms');
    chequeo(TIC_N.n === 0 && TIC_N.perdidos > 0, '(precondición) el SW «dormido»: ' + TIC_N.n + ' tic llegaron, ' + TIC_N.perdidos + ' perdidos (esperaba 0 y > 0)');
    return 'O1 ' + trTx(t1) + ' | O2 (oculta, como antes, SW dormido: ' + TIC_N.perdidos + ' tic perdidos) ' + trTx(t2);
  },
  // (0.7.2.13 BAJA 3) centrar sin mover nada NO es «lo movimos nosotros»: Flow reemplaza una tarjeta de Q1 (la celda rehecha) mientras
  // se escribe Q2 y el clic de Q2 centra sin mover nada → la vuelta siguiente ve la tarjeta perdida y la grilla queda «inestable»
  // (antes: el movNuestro++ del centrar la tapaba como un scroll nuestro)
  async 'm13-inestable-quieto'() {
    const its = await colaM13('M13Q', [{ id: 'm13-Q1', prompt_imagen: P_MAD }, { id: 'm13-Q2', prompt_imagen: P_I2 }], null, 2);
    its.forEach((x) => FAV.add(x.prompt_imagen));
    let G1 = null, REEMPL = 0, NULOS = 0;
    FLOW.alEnviar = (g, info) => (info.prompt === P_MAD ? { dura: 20000, alClic: (G) => { G1 = G; } } : null);
    FLOW.alEscribir = (val) => {
      if (val !== P_I2 || !G1 || REEMPL || !G1.tiles[0] || !G1.tiles[0].isConnected) return;
      const t = G1.tiles[0];
      const c = t.cloneNode(true);
      c.__g = t.__g; c.__i = t.__i; c.__prompt = t.__prompt;
      t.replaceWith(c);
      G1.tiles[0] = c;
      REEMPL++;
      NOTAS.push(seg() + ' REEMPLAZO de una tarjeta de Q1');
    };
    const efp = d.elementFromPoint;
    d.elementFromPoint = function (x, y) { if (/\bcentrar\b/.test(new Error().stack || '')) { NULOS++; return null; } return efp.call(d, x, y); };   // «no se ve»: centrar llega al scrollIntoView
    try {
      await panel('empezar');
      await hasta(fin, 150e3, 'terminado');
      await esperar(1500);
    } finally { d.elementFromPoint = efp; FLOW.alEscribir = null; FLOW.alEnviar = null; }
    chequeo(REEMPL === 1, '(precondición) no se reemplazó la tarjeta de Q1');
    chequeo(NULOS > 0, '(precondición) centrar no llegó al scrollIntoView');
    const r = store.resumen || {};
    chequeo(r.grilla === 'inestable (de a 1 por tipo)', 'grilla «' + r.grilla + '» (esperaba «inestable (de a 1 por tipo)»): ' + ultimas(6));
    chequeo(!LOG().some((l) => /no adivino/.test(l)) && !/no adivino/.test(run().msg || ''), 'ambiguo: ' + ultimas(6));
    chequeo(!['m13-Q1', 'm13-Q2'].some((id) => prog(id).ambiguo), 'prog ambiguo: ' + JSON.stringify(['m13-Q1', 'm13-Q2'].map((id) => prog(id).estado)));
    return 'grilla ' + r.grilla + ' · ' + estado() + ' · ' + ['m13-Q1', 'm13-Q2'].map((id) => prog(id).estado).join('/') + ' · centrar sin ver ' + NULOS;
  },
};
// X baja (UNA vez, su .png) e Y queda en Flow
function optFin(x, y) {
  chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 200) + '»');
  const px = prog(x) || {};
  const bx = imgsBajadas().filter((b) => b.final.includes('/' + x + '__v'));
  chequeo(bx.length === 1 && Object.keys(px.bajados || {}).length === 1 && px.estado === 'hecho' && !px.en_flow, x + ' (lo pide): ' + bx.length + ' bajada(s) · ' + JSON.stringify(px.bajados) + ' · ' + px.estado + ' · en_flow ' + JSON.stringify(px.en_flow));
  chequeo(nListo(x) === 0, x + ': dijo «no la bajo» y la pidieron');
  enFlowOk(y);
  chequeo(imgsBajadas().length === 1, 'imágenes bajadas: ' + imgsBajadas().map((b) => b.final).join(' ') + ' (esperaba sólo la de ' + x + ')');
  return x + ' bajó ' + (bx[0] && bx[0].final) + ' · ' + y + ' en Flow (' + JSON.stringify(prog(y).en_flow.tarjetas) + ')';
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
    console.log('LOG\n  ' + (store.log || []).slice(-30).join('\n  '));
    console.log('NOTAS ' + NOTAS.join(' | ').slice(0, 1200));
  }
  console.log(`VEREDICTO ${MODO} ${FALLAS.length ? 'FALLA' : 'OK'} · ${resumen || ''}` + (FALLAS.length ? '\n  - ' + [...new Set(FALLAS)].slice(0, 12).join('\n  - ') : ''));
  process.exit(0);
})();
