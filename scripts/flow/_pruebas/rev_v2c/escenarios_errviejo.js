// ---------------- escenarios «errviejo» (28-11 MAYLEN may4613-P01…P23 / may1383-P21…P36): un VIDEO x1 sale con una tarjeta de
// ERROR VIEJA en la grilla («No se ha podido generar el audio…», de un envío anterior) y Flow la vuelve a dibujar (elemento nuevo) al
// llegar el marcador. Real 28-11 22:13-22:30: CADA video frenaba con «Tras enviar may4613-Pxx aparecieron 2 tarjetas nuevas y pedí 1
// — no adivino» (evaluarLlegada contaba la tarjeta de error redibujada como «nueva»: no es final, no tiene clave y no estaba en
// cursoFoto). Prefijo «errviejo-». Se concatena con arnes_v2c.js (maqueta_errviejo.js).
// Ejemplo copiado: escenarios_vuelo2.js (FLOW.alEnviar → {alClic} y el redibujo con cloneNode + replaceWith).
const ERR_AUDIO = ['Error', 'No se ha podido generar el audio. Prueba con otra petición o envíanos tus comentarios.'];
function tarjetaError(nodos) {
  const t = d.createElement('div');
  t.className = 'tile';
  t.innerHTML = htmlNodos(nodos);
  t.__prompt = 'ERROR VIEJO';
  return t;
}
// o.donde: 'arriba' = la de error es la más nueva de la grilla (queda PEGADA al marcador nuevo) · 'abajo' = al fondo · 'montada' = no
// estaba en el DOM al enviar y Flow la monta al fondo (otra página de la grilla). o.redibujo: a los ms del clic, cada celda de la
// grilla vuelve como elemento nuevo (cloneNode + replaceWith)
function conErrorViejo(o) {
  if (o.donde !== 'montada') {
    const t = tarjetaError(ERR_AUDIO);
    if (o.donde === 'arriba') $('#grilla').prepend(t); else $('#grilla').appendChild(t);
  }
  FLOW.alEnviar = (g, info) => (!info.video ? null : { alClic: () => setTimeout(() => {
    for (const t of [...d.querySelectorAll('#grilla > .tile')]) {
      const c = t.cloneNode(true);
      c.__prompt = t.__prompt; c.__g = t.__g; c.__i = t.__i;
      t.replaceWith(c);
      for (const G of GENS.values()) G.tiles = G.tiles.map((x) => (x === t ? c : x));
    }
    if (o.donde === 'montada') $('#grilla').appendChild(tarjetaError(ERR_AUDIO));
    NOTAS.push(seg() + ' REDIBUJA la grilla (con la tarjeta de error vieja' + (o.donde === 'montada' ? ' montada al fondo' : '') + ')');
  }, o.redibujo || 300) });
}
const msgRunE = () => String(run().msg || '');
async function unVideo(o) {
  await cargar({ broll: 1, aLaVez: 3 });   // video_broll: imagen ×3 → elegida (❤) → video ×1 con la imagen en «Inicio» (como MAYLEN)
  conErrorViejo(o);
  await panel('empezar');
  const [A] = items();
  await hasta(() => estado() === 'terminado' || estado() === 'frenado', 90e3, 'terminado o frenado');
  await esperar(1500);
  NOTAS.push(seg() + ' atrib ' + (prog(A.id).g_vid || {}).atrib + ' · ' + estado() + ' ' + msgRunE().slice(0, 160) + ' · error del ítem: ' + String(prog(A.id).error || '').slice(0, 200) + ' · envíos ' + ENVIOS.length);
  chequeo(estado() === 'terminado', 'FRENÓ con UN video y una tarjeta de error vieja: ' + msgRunE().slice(0, 200));
  chequeo(!prog(A.id).ambiguo, 'quedó ambiguo');
  chequeo(prog(A.id).estado === 'hecho', 'estado ' + prog(A.id).estado);
  chequeo(BAJADO.length === 1, 'archivos ' + BAJADO.length + ' (esperaba 1)');
  verdadOk();
  return (prog(A.id).g_vid || {}).atrib + ' · ' + estado();
}
const E = {
  // la tarjeta de error vieja PEGADA al marcador nuevo, redibujada: hoy «aparecieron 2 tarjetas nuevas y pedí 1» (FALLA)
  async 'errviejo-arriba'() { return unVideo({ donde: 'arriba' }); },
  // la de error al fondo, redibujada
  async 'errviejo-abajo'() { return unVideo({ donde: 'abajo' }); },
  // la de error no estaba en el DOM al enviar: Flow la monta al fondo (separada del marcador por tarjetas viejas)
  async 'errviejo-montada'() { return unVideo({ donde: 'montada' }); },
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
