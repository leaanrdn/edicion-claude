// ---------------- escenarios «vuelo2» (15-11, H77 ref6-aroll-V4r/V5r): DOS videos generandose a la vez y la grilla que Flow REDIBUJA
// al llegar las tarjetas del 2.o envio. Prefijo «vuelo2-». Se concatena con arnes_v2c.js (maqueta_vuelo2.js).
// Ejemplo copiado: escenarios_lentenombres.js ('lentenombres-parcial-tardio-cruza': FLOW.alEnviar -> {marcadores:'no', dura, alClic}
// y los marcadores puestos a mano) + la RECARGA del arnes (recargar(): cada celda clonada con replaceWith, GENS al dia).
// Real 15-11 23:03:46 V4r (x2) sale · ~23:04:30 V4r termina MIENTRAS se arma V5r (35 s de tipeo: observar() no corre) · 23:04:54 V5r
// sale, sus tarjetas llegan y Flow redibuja la grilla (las anclas de V4r mueren; sus claves nunca se anotaron) · 23:05:09 FRENO
// «Hay mas tarjetas nuevas de las 2 que faltan de ref6-aroll-V4r». Lo que reprodujo eso en la maqueta: mas tarjetas viejas
// «nuevas» para V4r (Flow monta tarjetas que no estaban en el DOM al enviarlo) = mas candidatas que las que le faltan.
function resumenV() {   // que archivo salio con que nombre y de QUE item es en verdad
  const porV = new Map(items().map((i) => [i.prompt_video, i.id]));
  return BAJADO.map((b) => b.final.split('/').pop() + '<-' + String((b.verdad && porV.get(b.verdad.prompt)) || (b.verdad && b.verdad.clave) || '?').slice(0, 14)).join(' ');
}
// la grilla REDIBUJADA: cada celda es un elemento nuevo (como recargar() del arnes, sin matar la extension). o.firma: los videos
// vuelven con OTRA url (la huella u: cambia; la clave de la maqueta, asb/<k>=, no). o.viejas: N tarjetas de video viejas que no
// estaban en el DOM (Flow monta otra pagina de la grilla) al final. o.mano: una tarjeta de video hecha A MANO (otra pestana) arriba.
function redibujar(o) {
  o = o || {};
  for (const t of [...d.querySelectorAll('#grilla > .tile')]) {
    const c = t.cloneNode(true);
    c.__prompt = t.__prompt; c.__g = t.__g; c.__i = t.__i;
    if (o.firma) for (const v of c.querySelectorAll('video[src]')) v.setAttribute('src', v.getAttribute('src').replace('/asb/', '/r' + o.firma + '/asb/'));
    t.replaceWith(c);
    for (const G of GENS.values()) G.tiles = G.tiles.map((x) => (x === t ? c : x));
  }
  for (let i = 0; i < (o.viejas || 0); i++) $('#grilla').appendChild(tarjetaVideo('vjo' + i));
  NOTAS.push(seg() + ' REDIBUJA la grilla' + (o.firma ? ' (urls nuevas)' : '') + (o.viejas ? ' + ' + o.viejas + ' viejas montadas' : ''));
}
function tarjetaVideo(k) {
  const t = d.createElement('div');
  t.className = 'tile';
  t.innerHTML = `<flow-video-tile><video src="https://flow.google.com/asb/${k}=s512"></video></flow-video-tile><button aria-label="${L.favNo}">favorite_border</button><button aria-label="Más opciones">more</button>`;
  t.__prompt = 'A MANO / VIEJA ' + k;
  return t;
}
// V1 sale y queda en curso; termina MIENTRAS se tipea el prompt de V2 (sin observar en el medio); V2 sale, sus marcadores llegan y
// a los 300 ms Flow redibuja (o.redibujo). o.mano: durante el armado de V2 aparece arriba una tarjeta hecha a mano (ya terminada).
function dosEnVuelo(o) {
  let G1 = null;
  FLOW.alEnviar = (g) => (g === 1
    ? { dura: 600000, alClic: (G) => { G1 = G; } }
    : { marcadores: 'no', dura: 20000, alClic: (G) => { G.puestos = true; G.tiles.forEach((t) => $('#grilla').prepend(t)); NOTAS.push(seg() + ' marcadores del envio ' + g); setTimeout(() => redibujar(o.redibujo), 300); setTimeout(() => completar(g), 20000); } });
  FLOW.alEscribir = () => {
    if (!G1 || G1.listo || ENVIOS.length !== 1) return;
    completar(1);
    NOTAS.push(seg() + ' V1 TERMINA mientras se arma V2');
    if (o.mano) { $('#grilla').prepend(tarjetaVideo('MANO_0')); NOTAS.push(seg() + ' tarjeta A MANO arriba'); }
  };
}
const msgRun = () => String(run().msg || '');
const E = {
  // el freno real del 15-11: Flow monta tarjetas viejas al redibujar. Hoy: «Hay mas tarjetas nuevas de las 3 que faltan de U1» (FALLA).
  // Bien: V1 se reconoce por las CLAVES de sus tarjetas (anotadas antes de la foto de V2) y los dos terminan sin frenar.
  async 'vuelo2-redibuja'() {
    await cargar({ ugc: 2, aLaVez: 2 });
    dosEnVuelo({ redibujo: { viejas: 3 } });
    await panel('empezar');
    const [A, B] = items();
    await hasta(() => estado() === 'terminado' || estado() === 'frenado', 150e3, 'terminado o frenado');
    await esperar(1500);
    NOTAS.push(seg() + ' atrib A ' + (prog(A.id).g_vid || {}).atrib + ' · B ' + (prog(B.id).g_vid || {}).atrib + ' · ' + estado() + ' ' + msgRun().slice(0, 120));
    chequeo(estado() === 'terminado', 'FRENO con 2 videos en vuelo: ' + msgRun().slice(0, 160));
    chequeo(!prog(A.id).ambiguo && !prog(B.id).ambiguo, 'quedo ambiguo: A ' + !!prog(A.id).ambiguo + ' · B ' + !!prog(B.id).ambiguo);
    chequeo(prog(A.id).estado === 'hecho' && prog(B.id).estado === 'hecho', 'estados A ' + prog(A.id).estado + ' · B ' + prog(B.id).estado);
    chequeo(BAJADO.length === 6, 'archivos ' + BAJADO.length + ' (esperaba 6)');
    verdadOk();
    return 'A ' + (prog(A.id).g_vid || {}).atrib + ' · B ' + (prog(B.id).g_vid || {}).atrib + ' · ' + resumenV();
  },
  // lo mismo, pero el redibujo trae OTRA url para cada video (la huella u: de V1 ya no sirve). Queda el ORDEN de llegada: las
  // tarjetas de V2 (ancladas) arriba de todo y, justo debajo, exactamente las 3 que le faltan a V1 (que al verlo por ultima vez
  // estaba primero). Hoy: el mismo freno (FALLA). Bien: V1 «+orden», sin frenar.
  async 'vuelo2-redibuja-urls'() {
    await cargar({ ugc: 2, aLaVez: 2 });
    dosEnVuelo({ redibujo: { viejas: 3, firma: 2 } });
    await panel('empezar');
    const [A, B] = items();
    await hasta(() => estado() === 'terminado' || estado() === 'frenado', 150e3, 'terminado o frenado');
    await esperar(1500);
    NOTAS.push(seg() + ' atrib A ' + (prog(A.id).g_vid || {}).atrib + ' · B ' + (prog(B.id).g_vid || {}).atrib + ' · ' + estado() + ' ' + msgRun().slice(0, 120));
    chequeo(estado() === 'terminado', 'FRENO con 2 videos en vuelo: ' + msgRun().slice(0, 160));
    chequeo(prog(A.id).estado === 'hecho' && prog(B.id).estado === 'hecho', 'estados A ' + prog(A.id).estado + ' · B ' + prog(B.id).estado);
    chequeo(BAJADO.length === 6, 'archivos ' + BAJADO.length + ' (esperaba 6)');
    verdadOk();
    return 'A ' + (prog(A.id).g_vid || {}).atrib + ' · B ' + (prog(B.id).g_vid || {}).atrib + ' · ' + resumenV();
  },
  // CONTROL (la informacion NO alcanza): como el anterior, pero mientras se armaba V2 aparecio arriba de V1 una tarjeta hecha a mano.
  // El orden ya no prueba nada (V1 no estaba primero al verlo por ultima vez) → tiene que FRENAR (ambiguo) y nunca bajar la de la
  // mano con el nombre de V1. OK antes y despues del arreglo.
  async 'vuelo2-redibuja-mano'() {
    await cargar({ ugc: 2, aLaVez: 2 });
    dosEnVuelo({ redibujo: { viejas: 3, firma: 2 }, mano: true });
    await panel('empezar');
    const [A, B] = items();
    await hasta(() => estado() === 'terminado' || estado() === 'frenado', 150e3, 'terminado o frenado');
    await esperar(2500);
    NOTAS.push(seg() + ' atrib A ' + (prog(A.id).g_vid || {}).atrib + ' · B ' + (prog(B.id).g_vid || {}).atrib + ' · ' + estado() + ' ' + msgRun().slice(0, 120));
    chequeo(estado() === 'frenado' && prog(A.id).ambiguo, 'con una tarjeta a mano entre los dos NO freno por ambiguo: ' + estado() + ' · A ' + prog(A.id).estado + ' ' + (prog(A.id).g_vid || {}).atrib);
    chequeo(!BAJADO.some((b) => (b.verdad || {}).clave === 'MANO_0'), 'bajo la tarjeta HECHA A MANO: ' + resumenV());
    verdadOk();
    return 'A ' + prog(A.id).estado + (prog(A.id).ambiguo ? ' ambiguo' : '') + ' · ' + msgRun().slice(0, 90) + ' · ' + resumenV();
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
