// ---------------- escenarios gfusion (28-10, fusión G de la 0.6.1 = v2q + G1-G4): las INTERACCIONES entre arreglos que ninguna
// prueba de un solo G ejerce (PEDIDOS-FUSION-G.md, A.6). Se cargan sobre arnes_v2s.js (arnes_v2c.js + puente REAL en un proceso
// propio, CASA y Downloads temporales). NADA toca Flow, Chrome, ~/.cola-flow ni Downloads real. FALLA = hallazgo abierto.
//   gf-sinfoto-cola-pegada  (G3 × G2) puente recién prendido SIN foto + `cola --estado` sobre una lista PEGADA con un listo en Flow:
//                           la CLI espera la 1.ª foto (G3), la extensión se niega a soltar la pegada y lo dice exacto (G2) → con
//                           --reemplazar carga y el listo queda anotado por firma; volver a pegarla lo repone. 0 envíos/clics.
//   gf-perdido-repegar      (G1 × G2) pegada con un envío PERDIDO por el límite → `cola --reemplazar` → re-pegar → F5 → Empezar:
//                           vuelve con su registro y NO se reenvía a ciegas (dudoso o toma las tardías; imagen ×1)
//   gf-perdido-vaciar       (G2 × G1) ídem con «Vaciar» del panel en vez de cargar otra lista
//   gf-perdido-cola-reemplazar (G1 × G2) cola de tanda: `cola <T> --reemplazar` de la MISMA tanda en plena espera
//   gf-limite-pedidos       (G4 × G1) reintentar encolado con Frenar (drenaje G4) + alternar ×2 con el límite abierto → nada sale
//                           mientras dura (0.7.2 T5: el BLOQUEO de las imágenes, que el Frenar guarda en bloqMem) y el perdido sigue anotado
//   gf-alternar-cerrando[-lento]   (G4 × G1 cerrando) alternar ENCOLADO + Frenar + Empezar del panel en el mismo tick: el Empezar
//                           espera el cierre (G1) y arranca justo cuando el drenaje (G4, sin await) aplica el pedido → lo contestado
//                           «saltear» no sale y nadie pisa lo escrito por el otro. -lento: la escritura del drenaje llega 4 s tarde
//   gf-reintentar-cerrando[-lento] ídem con reintentar (panel) de un rechazado en la ventana del fin normal: sale UNA vez
//   gf-seguir-cerrando-pagina  (G4 riesgo 2 × G1) Stop sin parar ni alarma (cambió la página) + Seguir del puente en el cierre:
//                           espera y sigue DE VERDAD (antes: ok:true sin hacer nada)
//   gf-seguir-cerrando-limite  ídem con un límite abierto (rama «ya espero sola»): sigue, retoma el límite y nada sale en la espera
//                           (0.7.2 T5: el bloqueo de la T3 —restaurarBloq— y la SONDA en vez del envío de PRUEBA del LIM de 0.7.1)
//   gf-seguir-cerrando-limite-cola  ídem con la COLA del cierre viejo lenta (3 s): su sinLimites() no le borra el límite a la nueva
// Los gf-perdido-* / gf-limite-* corren SIN puente (la extensión sola, como escenarios_g1/g4).
// Puerto del puente: COLA_FLOW_PRUEBA_PUERTO + 20 + n.º del escenario (correr_suites --puerto 10500 → 10521…; sin chocar con
// prueba_puente P+1 ni prueba_control P+11).
BAJAR_EN_ARRANQUE = 'no';   // «bajar videos» APAGADO explícito (la regla 03-11 lo prende por defecto; estas pruebas miden el «listo en Flow»)
const GF_ESCS = (process.env.MAQ_ESCS || MODO).split(',');
const GF_PUERTO = +(process.env.COLA_FLOW_PRUEBA_PUERTO || 8798) + 20 + Math.max(0, GF_ESCS.indexOf(MODO));
const GF_PY = 'C:/Program Files/Python312/python.exe';
const GF_PYDIR = path.dirname(path.resolve(EXT));   // …/scripts/flow (el puente de la MISMA versión que la extensión)
const GF = { procs: [], tmp: [], info: [] };
const gfInfo = (...a) => GF.info.push(a.join(' '));
const gfUno = (s) => String(s || '').replace(/\s+/g, ' ').trim();
function gfTmp(n) { const x = fs.mkdtempSync(path.join(require('os').tmpdir(), 'colaflow-gf-' + n + '-')); GF.tmp.push(x); return x; }
const gfResponde = (puerto) => new Promise((r) => { const q = http.get({ host: '127.0.0.1', port: puerto, path: '/' }, (rs) => { rs.resume(); r(true); }); q.on('error', () => r(false)); q.setTimeout(1500, () => { q.destroy(); r(false); }); });
// (0.7.1 parte B) con el id de instancia de la extensión (store.instanciaId): /api/pendientes es un pedido de la EXTENSIÓN y
// el puente 0.7.1 deja dueña a la primera que lo pide; sin id sería «una Cola Flow < 0.7.1» y la de la prueba recibiría 409
function gfPedir(P, metodo, ruta, cuerpo) {   // HTTP al puente con la clave (como la CLI): sólo para MIRAR
  return new Promise((ok) => {
    const datos = cuerpo ? JSON.stringify(cuerpo) : null;
    const rq = http.request({ host: '127.0.0.1', port: P.puerto, path: ruta, method: metodo, headers: { 'X-API-Key': P.clave(), 'X-Cola-Instancia': store.instanciaId || '', ...(datos ? { 'Content-Type': 'application/json', 'Content-Length': Buffer.byteLength(datos) } : {}) } }, (rs) => {
      let t = ''; rs.on('data', (x) => { t += x; }); rs.on('end', () => { let j = null; try { j = JSON.parse(t || 'null'); } catch (e) { j = { _crudo: t }; } ok({ st: rs.statusCode, j }); });
    });
    rq.on('error', (e) => ok({ st: 0, j: { error: String(e) } }));
    if (datos) rq.write(datos);
    rq.end();
  });
}
async function gfPuente() {
  if (await gfResponde(GF_PUERTO)) throw new Error('el puerto ' + GF_PUERTO + ' ya está ocupado (¿un puente huérfano de otra corrida?)');
  const casa = gfTmp('casa'), dl = gfTmp('dl');
  const env = { ...process.env, COLA_FLOW_PUERTO: String(GF_PUERTO), COLA_FLOW_HOME: casa, COLA_FLOW_DOWNLOADS: dl, COLA_FLOW_VENCE_S: '20', PYTHONUTF8: '1', PYTHONDONTWRITEBYTECODE: '1' };
  const script = path.join(GF_PYDIR, 'puente_flow.py');
  const srv = spawn(GF_PY, ['-I', '-B', '-X', 'utf8', script, 'servidor'], { env, windowsHide: true, stdio: ['ignore', 'pipe', 'pipe'] });
  let log = '';
  srv.stdout.on('data', (x) => { log += x; }); srv.stderr.on('data', (x) => { log += x; });
  const P = { srv, env, casa, dl, puerto: GF_PUERTO, log: () => log, parar: () => { try { srv.kill(); } catch (e) { /* ya salió */ } } };
  P.clave = () => { try { return fs.readFileSync(path.join(casa, 'clave.txt'), 'utf8').trim(); } catch (e) { return ''; } };
  // la CLI en un proceso aparte: `o.out` crece mientras corre (para ver «la espero» antes de que termine) · `o.fin` = {code, out}
  P.cli = (args, envExtra, ms) => {
    // -u: sin búfer (con -I, PYTHONUNBUFFERED no cuenta) → «la espero» se ve mientras la CLI espera
    const h = spawn(GF_PY, ['-I', '-B', '-u', '-X', 'utf8', script, ...args], { env: { ...env, ...(envExtra || {}) }, windowsHide: true, stdio: ['ignore', 'pipe', 'pipe'] });
    const o = { out: '', code: null };
    h.stdout.on('data', (x) => { o.out += x; }); h.stderr.on('data', (x) => { o.out += x; });
    o.fin = new Promise((ok) => { const tope = setTimeout(() => { try { h.kill(); } catch (e) { /* ya salió */ } }, ms || 90000); h.on('close', (c) => { clearTimeout(tope); o.code = c; ok(o); }); });
    return o;
  };
  GF.procs.push(P);
  process.on('exit', P.parar);
  for (let i = 0; i < 80 && !(await gfResponde(GF_PUERTO)); i++) await esperar(250);
  if (!(await gfResponde(GF_PUERTO))) throw new Error('el puente no levantó en ' + GF_PUERTO + ': ' + log.slice(-400));
  return P;
}
// la extensión (la de EXT) arranca de cero contra el puente real: SW + content script, reintento del puente a 2 s
async function gfArrancar() {
  v2sFuentes(EXT);
  V2J.puente.reintento_s = 2;
  CF = v2sCF();
  arrancarSW();
  if (!INST.actual) nuevaInstancia(); else await recargar();
  await esperar(800);
}
async function gfFoto(P, ms) {   // espera a que la extensión haya empujado su foto al puente
  const t = Date.now();
  while (Date.now() - t < (ms || 30e3)) {
    const r = await gfPedir(P, 'GET', '/api/estado');
    if (r.st === 200 && r.j && r.j.version && !r.j.sin_foto) return r.j;
    await esperar(500);
  }
  return null;
}
const gfNada = (que, e0, c0) => {
  chequeo(ENVIOS.length === e0, que + ': ' + (ENVIOS.length - e0) + ' envío(s) a Flow: ' + ENVIOS.slice(e0).map((x) => gfUno(x.prompt).slice(0, 30)).join(' | '));
  chequeo(CLICS.length === c0, que + ': ' + (CLICS.length - c0) + ' clic(s): ' + CLICS.slice(c0).map((x) => x.que).join(','));
  chequeo(BAJADO.length === 0, que + ': bajó ' + BAJADO.length + ' (los videos los baja Leandro)');
};
// una tanda falsa en el Downloads del puente: <dl>/<T>/_flow/cola.json (+ estado.json vacío: `--estado` lo lee)
function gfTanda(dl, T, n) {
  const f = path.join(dl, T, '_flow');
  fs.mkdirSync(f, { recursive: true });
  const its = Array.from({ length: n }, (_, k) => ({ id: `c6-P0${k + 1}-GF`, pieza: 'c6', carpeta: 'ad6', tipo: 'video_broll', prompt_imagen: `Imagen de la tanda ${T} número ${k + 1}.`, prompt_video: `Static camera, shot ${k + 1}.` }));
  fs.writeFileSync(path.join(f, 'cola.json'), JSON.stringify({ tanda: T, piezas: { c6: 'ad6' }, items: its }));
  fs.writeFileSync(path.join(f, 'estado.json'), JSON.stringify({ items: {} }));
  return its;
}
const EF = { n: 2, tarjetas: ['m:gf-a', 'm:gf-b'], favorito: null, t: '2026-10-28 12:00:00' };

// ---- G1 × G2 / G4: el ENVÍO PERDIDO por el límite (G1, prog[id].perdido_img) y el freno total, contra soltar/re-pegar la lista (G2)
// y los pedidos contestados con la corrida terminando (G4). Sin puente: la extensión sola (como escenarios_g1/g4), esperas cortas.
// (0.7.2 T5) sin LIM: la «espera de 25 s» es el 1.er corto del BLOQUEO (bloqueo_cortos_s, como escenarios_g1.js); enfriadas largas
// para que restaurarBloq (que recorta la hora a lo sumo a una enfriada) no la achique tras el Frenar / F5 / el cierre
const GF_LIM = { limite_nada_s: 4, recordatorio_generando_s: 4, vistazo_frenado_s: 1, bloqueo_cortos_s: [25, 50, 100], bloqueo_enfriar_s: [120, 120, 120] };
const GF_LIM_TXT = 'Has alcanzado tu límite de uso. Inténtalo de nuevo más tarde.';
const J = (x) => JSON.stringify(x);
const gfLog = (re) => (store.log || []).some((l) => re.test(l));
const gfT = (e) => parseFloat(e.t);
async function gfArnes() {   // la extensión de EXT sin puente (reintento 999): SW + content, límite con esperas cortas (G1)
  v2sFuentes(EXT);
  Object.assign(V2J, GF_LIM);
  CF = v2sCF();
  store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0] };
  arrancarSW();
  nuevaInstancia();
  await esperar(400);
}
let gfToast = null;
const gfSacarToast = () => { if (gfToast && gfToast.el.isConnected) gfToast.el.remove(); };
let gfClic = 0;   // seg() del clic del envío perdido
let gfGP = null;  // el envío perdido (arnés): .puestos = aparecieron sus tarjetas · .listo = terminaron
// el 1.er envío de ESE prompt sale con el toast de límite y SIN tarjetas (→ «no salió nada» → vuelve a la cola con perdido_img);
// sus 3 tarjetas aparecen TARDE (a `ponerA` ms del clic; 0 = nunca) y duran `dura` ms (mismo molde que escenarios_g1.js)
function gfPerdidoTarde(prompt, ponerA, dura) {
  let ya = false;
  FLOW.alEnviar = (g, info) => {
    if (ya || info.prompt !== prompt) return null;
    ya = true;
    return Object.assign({ marcadores: 'no', alClic: (G) => { gfGP = G; gfClic = parseFloat(seg()); gfSacarToast(); gfToast = aviso('', GF_LIM_TXT); setTimeout(gfSacarToast, 5000); if (ponerA) setTimeout(() => G.poner(), ponerA); } }, dura ? { dura } : {});
  };
}
const gfColaB = (tanda) => ({ tanda, piezas: { c9: {} }, items: [
  { id: 'c9-B01', pieza: 'c9', carpeta: 'c9', tipo: 'video_broll', prompt_imagen: BR[0].split('\n')[0].replace(/^Nanobanana Pro: /, ''), prompt_video: BR[0].split('\n')[1].replace(/^Veo 3\.1: /, '') },
] });
// arranca la corrida, el envío del ítem se pierde por el límite y sus tarjetas aparecen tarde y terminan CON LA CORRIDA FRENADA
async function gfPerdidoYFrenar(it) {
  gfPerdidoTarde(it.prompt_imagen, 13000, 3000);
  await panel('empezar');
  await hasta(() => gfLog(/↻ .*vuelve a la cola/), 40e3, '«↻ … vuelve a la cola» (no salió nada)');
  chequeo(!!(prog(it.id).perdido_img || {}).g, '(G1) el envío perdido no quedó en prog: ' + J(prog(it.id)).slice(0, 200));
  await panel('frenar');
  await hasta(() => estado() === 'frenado', 15e3, 'frenada');
  await hasta(() => gfGP && gfGP.listo, 30e3, 'las 3 tarjetas tardías aparecen y terminan (con la corrida frenada)');
}
// tras la vuelta de la lista: F5 (la RAM de la pestaña se vacía: sólo cuenta el registro del storage) y Empezar → al vencer la
// espera, el reenvío mira Flow: tardías → dudoso o las toma (+unica); NUNCA un 2.º envío del mismo prompt
async function gfF5YEmpezar(it, que) {
  FAV.add(it.prompt_imagen);
  await CF.ajustarCfg(S, { a_la_vez: 3 });
  await recargar();
  chequeo(parseFloat(seg()) - gfClic < 23, que + ': ya pasó casi toda la espera antes de Empezar (la prueba no prueba nada): ' + (parseFloat(seg()) - gfClic).toFixed(1) + ' s');
  const r = await panel('empezar');
  chequeo(r && r.ok, que + ': Empezar: ' + J(r));
  await hasta(() => prog(it.id).estado === 'dudoso' || (prog(it.id).g_img || {}).llegada || envDe(it) >= 2, 90e3, que + ': dudoso / las toma (con el arreglo) o el 2.º envío (sin él)');
  await esperar(2500);
  chequeo(envDe(it) === 1, que + ': la imagen salió ' + envDe(it) + ' veces (2 = el envío perdido + el reenvío a ciegas: Flow la generó DOS veces)');
  if (prog(it.id).estado === 'dudoso') {
    chequeo(/tras volver a la cola por «no salió nada»/.test(String(prog(it.id).error || '')), que + ': motivo del dudoso: ' + String(prog(it.id).error || '').slice(0, 200));
    await esperar(4000);
    chequeo(prog(it.id).estado === 'dudoso' && envDe(it) === 1 && envDe(it, true) === 0, que + ': con el dudoso salió algo: imagen ×' + envDe(it) + ' · video ×' + envDe(it, true));
    FLOW.alEnviar = null;
    return 'imagen ×' + envDe(it) + ' · dudoso para Leandro';
  }
  FLOW.alEnviar = null;
  gfSacarToast();
  if (estado() === 'pausa') { const s = await puente('seguir'); chequeo(s && s.ok, que + ': Seguir: ' + J(s)); }
  await hasta(() => estado() === 'terminado', 200e3, que + ': terminado');
  chequeo(envDe(it) === 1 && envDe(it, true) === 1, que + ': envíos: imagen ×' + envDe(it) + ' · video ×' + envDe(it, true) + ' (1 y 1)');
  return 'imagen ×' + envDe(it) + ' · video ×' + envDe(it, true) + ' · las tardías tomadas';
}
const gfCmd = (tipo, extra) => aContenido({ type: 'cmd', tipo, ...(extra || {}) });
const gfConTope = (p, ms) => Promise.race([p, esperar(ms || 15e3).then(() => 'COLGADO')]);
// (G4 × cerrando) el S.set del content que escribe run.estado = `est` RESUELVE `ms` después (una sola vez; el storage ya lo dice):
// la corrida queda «cerrando» (corriendo=true) ese rato — la ventana de escenarios_g4.js (atrasarEstado)
function gfAtrasarEstado(est, ms) {
  const L = W.__chromeInst.storage.local;
  const set0 = L.set.bind(L);
  let hecho = false;
  L.set = (o, ...r) => {
    const p = set0(o, ...r);
    if (!hecho && o && o.run && o.run.estado === est) { hecho = true; NOTAS.push(seg() + ' VENTANA: setRun «' + est + '» tarda ' + ms + ' ms'); return p.then(() => esperar(ms)); }
    return p;
  };
}
// (G4 × cerrando) la ESCRITURA que cumple `cond` LLEGA al storage `ms` después (una sola vez): un drenaje lento (storage lento o
// varios pedidos en fila). Lo que el drenaje leyó para armarla ya es viejo cuando llega.
function gfEscrituraLenta(cond, ms, que) {
  const L = W.__chromeInst.storage.local;
  const set0 = L.set.bind(L);
  let hecho = false;
  L.set = (o, ...r) => {
    if (!hecho && o && cond(o)) { hecho = true; NOTAS.push(seg() + ' LENTA: ' + que + ' llega ' + ms + ' ms tarde'); return esperar(ms).then(() => set0(o, ...r)); }
    return set0(o, ...r);
  };
}
// G4 × G1 (cerrando) ---- un `alternar` del puente ENCOLADO + Frenar + Empezar del panel en el mismo tick: el Empezar espera a que la
// corrida termine de frenar (G1: cerrando) y arranca la nueva JUSTO cuando el drenaje (G4, sin await) aplica el pedido. Lo contestado
// «saltear» no sale nunca y la corrida nueva no pierde lo que el drenaje escribe (ni el drenaje pisa lo que ella escribe).
async function gfAlternarCerrando(lentoMs) {
  await gfArnes();
  await cargar({ ugc: 3, aLaVez: 1 });
  const [u1, u2, u3] = items();
  FLOW.alEnviar = (g, info) => (info.video ? { dura: 3000 } : null);
  if (lentoMs) gfEscrituraLenta((o) => o.prog && (o.prog[u3.id] || {}).estado === 'saltear', lentoMs, 'el drenaje escribe el alternar de ' + u3.id);
  await panel('empezar');
  await hasta(() => !!(prog(u1.id).g_vid || {}).clic, 60e3, 'u1 enviado');
  await esperar(500);
  const pg = await gfConTope(gfCmd('ping'), 5000);
  chequeo(pg && pg !== 'COLGADO' && pg.corriendo === true, 'la corrida no estaba viva al pedir (la prueba no prueba nada): ' + J(pg));
  const t0 = Date.now();
  const [ra, rf, re] = await Promise.all([gfConTope(gfCmd('alternar', { item: u3.id, origen: 'puente' }), 20e3), gfCmd('frenar'), gfConTope(panel('empezar'), 20e3)]);
  const seg1 = ((Date.now() - t0) / 1000).toFixed(1);
  chequeo(rf && rf.ok, 'Frenar: ' + J(rf));
  chequeo(ra !== 'COLGADO', '(G4) alternar encolado con Frenar + Empezar: SIN RESPUESTA (colgado)');
  chequeo(ra && ra.ok && ra.estado === 'saltear', 'alternar de ' + u3.id + ' (pendiente → saltear): ' + J(ra));
  chequeo(re !== 'COLGADO' && re && re.ok, '(G1) Empezar del panel durante el cierre: ' + J(re));
  await hasta(() => estado() === 'terminado', 90e3, 'terminado (corrida nueva)');
  await esperar(1500);
  chequeo(envDe(u3, true) === 0, '(G4×G1) salió ' + u3.id + ' ×' + envDe(u3, true) + ' aunque el alternar contestó «saltear» (la corrida nueva lo leyó antes que el drenaje)');
  chequeo(envDe(u1, true) === 1 && envDe(u2, true) === 1, '(G4×G1) envíos u1 ×' + envDe(u1, true) + ' · u2 ×' + envDe(u2, true) + ' (1 y 1: el drenaje pisó lo que escribió la corrida nueva)');
  chequeo(['saltear', 'salteado'].includes(prog(u3.id).estado), u3.id + ' no quedó salteado: ' + J(prog(u3.id)).slice(0, 160));
  chequeo(prog(u1.id).estado === 'hecho' && prog(u2.id).estado === 'hecho', 'u1/u2 no quedaron hechos (escritura pisada): ' + J(prog(u1.id)).slice(0, 120) + ' · ' + J(prog(u2.id)).slice(0, 120));
  return 'alternar ' + J(ra).slice(0, 60) + ' · Empezar ' + J(re).slice(0, 30) + ' en ' + seg1 + ' s · u1 ×' + envDe(u1, true) + ' u2 ×' + envDe(u2, true) + ' u3 ×' + envDe(u3, true) + (lentoMs ? ' · drenaje ' + lentoMs + ' ms tarde' : '');
}
// G4 × G1 (cerrando) ---- ídem con `reintentar` (panel) de un rechazado en la ventana del fin NORMAL (setRun «terminado» tarda): la
// corrida nueva lo manda UNA vez; nunca contesta «ok» y termina sin mandarlo
async function gfReintentarCerrando(lentoMs) {
  await gfArnes();
  await cargar({ ugc: 3, aLaVez: 1 });
  const [u1, u2, u3] = items();
  let c = 0;
  FLOW.alEnviar = (g, info) => (info.prompt === u3.prompt_video && ++c <= 1 ? { rechazo: true } : null);
  gfAtrasarEstado('terminado', 2500);
  await panel('empezar');
  await hasta(() => estado() === 'terminado', 90e3, 'terminado 1');
  chequeo(prog(u3.id).rechazo, 'u3 no rechazado (la prueba no prueba nada)');
  const pg = await gfConTope(gfCmd('ping'), 5000);
  chequeo(pg && pg !== 'COLGADO' && pg.corriendo === true, 'la ventana NO estaba abierta (la prueba no prueba nada): ' + J(pg));
  if (lentoMs) gfEscrituraLenta((o) => o.prog && o.prog[u3.id] && !o.prog[u3.id].rechazo && !(o.prog[u3.id] || {}).g_vid, lentoMs, 'el drenaje escribe el reintentar de ' + u3.id);
  const [rr, re] = await Promise.all([gfConTope(gfCmd('reintentar', { items: [u3.id], origen: 'panel' }), 20e3), gfConTope(panel('empezar'), 20e3)]);
  chequeo(rr !== 'COLGADO', '(G4) reintentar en la ventana del cierre: SIN RESPUESTA (colgado)');
  chequeo(rr && rr.ok && (rr.reintentar || []).join() === u3.id, 'reintentar del panel: ' + J(rr));
  chequeo(re !== 'COLGADO' && re && re.ok, '(G1) Empezar del panel durante el cierre: ' + J(re));
  const t = Date.now();
  while (Date.now() - t < 40e3 && prog(u3.id).estado !== 'hecho') await esperar(250);
  chequeo(prog(u3.id).estado === 'hecho', '(G4×G1) el reintentar contestó ok y la corrida nueva NO mandó ' + u3.id + ' (lo leyó antes que el drenaje): ' + J(prog(u3.id)).slice(0, 160) + ' · run ' + estado());
  await hasta(() => estado() === 'terminado', 60e3, 'terminado 2');
  await esperar(1000);
  chequeo(envDe(u3, true) === 2 && envDe(u1, true) === 1 && envDe(u2, true) === 1, 'envíos u1 ×' + envDe(u1, true) + ' · u2 ×' + envDe(u2, true) + ' · u3 ×' + envDe(u3, true) + ' (1, 1 y 2: el rechazado + el reintento)');
  return 'reintentar ' + J(rr).slice(0, 60) + ' · Empezar ' + J(re).slice(0, 30) + ' · u3 ×' + envDe(u3, true) + ' ' + prog(u3.id).estado + (lentoMs ? ' · drenaje ' + lentoMs + ' ms tarde' : '');
}

const E = {
  // G3 × G2 ---- puente sin foto + `cola --estado` sobre una pegada con un LISTO EN FLOW
  async 'gf-sinfoto-cola-pegada'() {
    // 1. el storage: una lista PEGADA (2 b-roll); el 1.º salió en Flow y no se bajó (hecho + en_flow), el 2.º pendiente
    v2sFuentes(EXT); CF = v2sCF();
    await cargar({ broll: 2 });
    const [A, B] = items();
    await S.set({ prog: { [A.id]: { estado: 'hecho', fase: 'hecho', en_flow: EF, g_vid: { completo: true, n: 2 }, t_inicio: '2026-10-28 11:50:00' } } });
    const antes = clone({ cola: store.cola, prog: store.prog });
    // 2. el puente recién prendido (sin foto) y la CLI ANTES de que abra Chrome
    const P = await gfPuente();
    gfTanda(P.dl, 'H98', 2);
    const c1 = P.cli(['cola', 'H98', '--pieza', 'c6', '--estado', '--esperar', '30'], { COLA_FLOW_ESPERA_FOTO_S: '40' }, 120000);
    const t0 = Date.now();
    while (!/la espero/.test(c1.out) && c1.code === null && Date.now() - t0 < 15e3) await esperar(200);
    chequeo(/la espero/.test(c1.out), '(G3) la CLI sin foto no dijo «la espero»: ' + gfUno(c1.out).slice(0, 200));
    await esperar(1500);
    // (0.7.1 parte B) la sonda mira como la extensión que va a abrir (mismo id de instancia; ver gfPedir)
    await S.set({ instanciaId: 'gf-prueba-ext' });
    const pe = await gfPedir(P, 'GET', '/api/pendientes');
    chequeo(!((pe.j || {}).tareas || []).length, '(G3) sin foto, el puente encargó algo: ' + JSON.stringify(pe.j).slice(0, 200));
    // 3. abre Chrome: la extensión se empareja, manda su foto, la CLI reintenta y la extensión SE NIEGA (pegada con un listo en Flow)
    v2sProxyPuente(GF_PUERTO);
    await gfArrancar();
    const e0 = ENVIOS.length, k0 = CLICS.length;
    const r1 = await c1.fin;
    gfInfo('cola sin --reemplazar →', r1.code, gfUno(r1.out).slice(0, 400));
    chequeo(r1.code === 1, '(G2) `cola --estado` sobre la pegada con un listo en Flow no se negó (código ' + r1.code + '): ' + gfUno(r1.out).slice(-300));
    chequeo(/✗ cargar_cola/.test(r1.out) && /--reemplazar/.test(r1.out) && /1 listo en Flow sin bajar quedan ANOTADOS/.test(r1.out) && /1 sin terminar se sueltan/.test(r1.out),
      '(G2) el mensaje de la negativa no dice exacto qué se suelta y cómo seguir: ' + gfUno(r1.out).slice(-400));
    chequeo(JSON.stringify(store.cola) === JSON.stringify(antes.cola) && JSON.stringify(prog(A.id)) === JSON.stringify(antes.prog[A.id]),
      'la negativa tocó la lista pegada o el listo en Flow: ' + JSON.stringify(prog(A.id)).slice(0, 200));
    // 4. con --reemplazar: carga H98 y el listo en Flow queda ANOTADO por firma (enFlowGuardado), sin mandar nada
    const r2 = await P.cli(['cola', 'H98', '--pieza', 'c6', '--estado', '--reemplazar', '--esperar', '30'], null, 90000).fin;
    gfInfo('cola --reemplazar →', r2.code, gfUno(r2.out).slice(0, 300));
    chequeo(r2.code === 0 && store.cola && store.cola.origen === 'cola' && store.cola.tanda === 'H98', '`cola --estado --reemplazar` no cargó H98 (código ' + r2.code + '): ' + gfUno(r2.out).slice(-300));
    const gp = (store.enFlowGuardado || {})['(pegado)'] || {};
    const anot = Object.values(gp).filter((x) => x && x.id === A.id && x.p && x.p.en_flow);
    chequeo(anot.length === 1, '(G2) el listo en Flow de la pegada no quedó anotado por firma: ' + JSON.stringify(gp).slice(0, 300));
    // 5. volver a pegar los mismos bloques (desde el puente, con reemplazar): el listo vuelve «hecho en Flow», el otro pendiente
    const r3 = await puente('cargar_broll', { texto: BR.slice(0, 2).join('\n\n'), reemplazar: true });
    const A2 = items().find((i) => i.prompt_imagen === A.prompt_imagen), B2 = items().find((i) => i.prompt_imagen === B.prompt_imagen);
    chequeo(r3 && r3.ok && A2 && prog(A2.id).estado === 'hecho' && prog(A2.id).en_flow && (prog(B2.id).estado || 'pendiente') === 'pendiente',
      '(G2) re-pegar no repuso el listo en Flow: ' + JSON.stringify(r3).slice(0, 200) + ' · ' + JSON.stringify(A2 && prog(A2.id)).slice(0, 200));
    gfNada('sin foto → negativa → reemplazar → re-pegar', e0, k0);
    chequeo(!(store.cfg || {}).bajarVideos, 'bajar videos quedó prendido');
    return 'código sin --reemplazar ' + r1.code + ' · con --reemplazar ' + r2.code + ' · anotado ' + anot.length + ' · repuesto ' + (A2 && prog(A2.id).estado);
  },
  // G1 × G2 ---- lista PEGADA con un envío perdido por el límite → `cola --reemplazar` (otra lista) → volver a PEGAR los mismos
  // bloques (repone por firma) → F5 → Empezar: el perdido vuelve CON su registro y NO se reenvía a ciegas
  async 'gf-perdido-repegar'() {
    await gfArnes();
    await cargar({ broll: 1 });
    const it = items()[0];
    await gfPerdidoYFrenar(it);
    let r = await puente('cargar_cola', { cola: gfColaB('H98'), reemplazar: true });
    chequeo(r && r.ok, 'cargar_cola --reemplazar sobre la pegada: ' + J(r));
    // (RB M2) la cola H98 trae c9-B01 con la MISMA firma que el bloque pegado → el envío perdido pasa a ese ítem de la cola (cruce de
    // origen) y sale de «(pegado)»; si la cola no lo trajera, queda anotado en «(pegado)». Cualquiera de los dos = no se perdió.
    const gp = (store.enFlowGuardado || {})['(pegado)'] || {};
    const enGp = Object.values(gp).some((x) => x && x.perdido && x.id === it.id && (x.p.perdido_img || {}).g);
    const enCola = (r.perdidos || []).includes('c9-B01') && (prog('c9-B01').perdido_img || {}).g;
    chequeo(enGp || enCola, '(G2×G1) soltar la pegada no anotó el envío perdido (ni en «(pegado)» ni pasó por firma a c9-B01): ' + J(r).slice(0, 200) + ' · ' + J(gp).slice(0, 200));
    r = await puente('cargar_broll', { texto: BR.slice(0, 1).join('\n\n'), reemplazar: true });
    const it2 = items().find((i) => i.prompt_imagen === it.prompt_imagen);
    chequeo(r && r.ok && it2 && (r.perdidos || []).includes(it2.id) && (prog(it2.id).perdido_img || {}).g, '(G2×G1) re-pegar no repuso el envío perdido: ' + J(r).slice(0, 200) + ' · ' + J(it2 && prog(it2.id)).slice(0, 200));
    chequeo(gfLog(/repongo 1 bloque con un envío PERDIDO/), 'sin el renglón «repongo 1 bloque con un envío PERDIDO»');
    return await gfF5YEmpezar(it2 || it, 'cola --reemplazar + re-pegar + F5');
  },
  // G2 × G1 ---- «Vaciar» del panel con un envío perdido → re-pegar → F5 → Empezar: queda anotado y vuelve con su registro
  async 'gf-perdido-vaciar'() {
    await gfArnes();
    await cargar({ broll: 1 });
    const it = items()[0];
    await gfPerdidoYFrenar(it);
    let r = await CF.vaciar(S);
    chequeo(r && r.ok && r.perdidos === 1 && !r.anotados, '(G2×G1) Vaciar no anotó el envío perdido (o lo contó como listo en Flow): ' + J(r));
    r = await CF.cargarPegado(S, { tipo: 'broll', texto: BR.slice(0, 1).join('\n\n') });
    const it2 = items()[0];
    chequeo(r && r.ok && (r.perdidos || []).includes(it2.id) && (prog(it2.id).perdido_img || {}).g && (prog(it2.id).estado || 'pendiente') === 'pendiente', '(G2×G1) re-pegar tras Vaciar no repuso el envío perdido: ' + J(r).slice(0, 200) + ' · ' + J(prog(it2.id)).slice(0, 200));
    return await gfF5YEmpezar(it2, 'Vaciar + re-pegar + F5');
  },
  // G1 × G2 ---- cola de tanda: `cola <T> --reemplazar` de la MISMA tanda en plena espera (G1.md: «volvería a abrir el duplicado»)
  async 'gf-perdido-cola-reemplazar'() {
    await gfArnes();
    let r = await puente('cargar_cola', { cola: gfColaB('H98'), reemplazar: true });
    chequeo(r && r.ok, 'cargar_cola: ' + J(r));
    await CF.ajustarCfg(S, { a_la_vez: 3 });
    const it = items()[0];
    FAV.add(it.prompt_imagen);
    await gfPerdidoYFrenar(it);
    r = await puente('cargar_cola', { cola: gfColaB('H98'), pieza: 'c9', reemplazar: true });
    chequeo(r && r.ok && (r.perdidos || []).includes(it.id) && (prog(it.id).perdido_img || {}).g, '(G2×G1) `cola --reemplazar` de la misma tanda borró el envío perdido: ' + J(r).slice(0, 200) + ' · ' + J(prog(it.id)).slice(0, 200));
    return await gfF5YEmpezar(it, 'cola --reemplazar (misma tanda) + F5');
  },
  // G4 × G1 ---- con el límite abierto: `reintentar` encolado en el mismo tick que Frenar (lo contesta el drenaje de G4) y dos
  // `alternar` del puente (pendiente → saltear → pendiente = reenvío) con la corrida frenada → Empezar: NADA sale mientras dura el
  // límite (0.7.2 T5: el bloqueo de las imágenes; Frenar lo deja en bloqMem y el Empezar lo restaura) y el envío perdido sigue
  // anotado (el reenvío, la SONDA, a ≥ 25 s)
  async 'gf-limite-pedidos'() {
    await gfArnes();
    await cargar({ broll: 1 });
    const it = items()[0];
    gfPerdidoTarde(it.prompt_imagen, 0);   // toast y ninguna tarjeta, nunca → vuelve a la cola, espera 25 s
    await panel('empezar');
    await hasta(() => gfLog(/↻ .*vuelve a la cola/), 40e3, '«↻ … vuelve a la cola»');
    await hasta(() => !gfToast || !gfToast.el.isConnected, 10e3, 'Flow sacó el toast');
    const pg = await gfConTope(gfCmd('ping'), 5000);
    chequeo(pg && pg !== 'COLGADO' && pg.corriendo === true, 'la corrida no estaba viva al pedir (la prueba no prueba nada): ' + J(pg));
    const [rr, rf] = await Promise.all([gfConTope(gfCmd('reintentar', { items: [it.id], origen: 'puente' })), gfCmd('frenar')]);
    chequeo(rf && rf.ok, 'Frenar: ' + J(rf));
    chequeo(rr !== 'COLGADO', '(G4) reintentar encolado con el Frenar: SIN RESPUESTA (colgado)');
    chequeo(rr && rr.ok && (rr.reintentar || []).includes(it.id), '(G4) reintentar: ' + J(rr));
    await hasta(() => estado() === 'frenado', 20e3, 'frenado');
    const t0 = Date.now();
    let pf = null;
    while (Date.now() - t0 < 20e3) { pf = await gfConTope(gfCmd('ping'), 3000); if (pf && pf.corriendo === false) break; await esperar(200); }
    chequeo(pf && pf.corriendo === false, 'la pestaña sigue con corriendo=true: ' + J(pf));
    chequeo(!!(prog(it.id).perdido_img || {}).g, '(G1×G4) el reintentar borró el envío perdido: ' + J(prog(it.id)).slice(0, 200));
    const a1 = await gfConTope(gfCmd('alternar', { item: it.id, origen: 'puente' }));
    const a2 = await gfConTope(gfCmd('alternar', { item: it.id, origen: 'puente' }));
    chequeo(a1 && a1.ok && a1.estado === 'saltear' && a2 && a2.ok && a2.estado === 'pendiente', 'alternar ×2 (pendiente → saltear → pendiente): ' + J(a1) + ' · ' + J(a2));
    chequeo(!!(prog(it.id).perdido_img || {}).g, '(G1×G4) alternar borró el envío perdido: ' + J(prog(it.id)).slice(0, 200));
    chequeo(parseFloat(seg()) - gfClic < 18, 'ya pasó casi toda la espera (la prueba no prueba nada): ' + (parseFloat(seg()) - gfClic).toFixed(1) + ' s');
    const r = await panel('empezar');
    chequeo(r && r.ok, 'Empezar: ' + J(r));
    await esperar(Math.max(0, (gfClic + 22 - parseFloat(seg())) * 1000));
    const n = ENVIOS.filter((e) => gfT(e) > gfClic + 0.5 && gfT(e) < gfClic + 22);
    chequeo(!n.length, '(G1×G4) ' + n.length + ' envío(s) en plena espera por el límite tras reintentar/alternar: ' + n.map((e) => (e.video ? 'VIDEO' : 'IMAGEN') + ' a ' + (gfT(e) - gfClic).toFixed(1) + ' s').join(', '));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    const tras = ENVIOS.filter((e) => gfT(e) > gfClic + 0.5);
    chequeo(tras[0] && gfT(tras[0]) - gfClic >= 24, 'el reenvío salió a ' + (tras[0] ? (gfT(tras[0]) - gfClic).toFixed(1) : '?') + ' s del límite (debía esperar ≥ 25 s)');
    chequeo(envDe(it) === 2 && envDe(it, true) === 1, 'envíos: imagen ×' + envDe(it) + ' (2: la perdida + la prueba) · video ×' + envDe(it, true));
    chequeo(gfLog(/: SONDA de el límite de las imágenes/), '(T5) el reenvío no salió como la SONDA del bloqueo de las imágenes');
    chequeo(gfLog(/✓ se destrabó el límite de las imágenes/), 'sin «✓ se destrabó el límite de las imágenes»');
    chequeo(!store.frenoCuenta, 'FRENO DE CUENTA por un límite');
    return 'reintentar ' + J(rr).slice(0, 60) + ' · alternar ' + a1.estado + '→' + a2.estado + ' · reenvío a ' + (tras[0] ? (gfT(tras[0]) - gfClic).toFixed(1) : '?') + ' s';
  },
  // G4 × G1 (cerrando, pedido del coordinador tras RB): alternar / reintentar mientras la corrida está cerrando + Empezar del panel
  'gf-alternar-cerrando': () => gfAlternarCerrando(0),
  'gf-alternar-cerrando-lento': () => gfAlternarCerrando(4000),   // forzado: la escritura del drenaje llega 4 s tarde
  'gf-reintentar-cerrando': () => gfReintentarCerrando(0),
  'gf-reintentar-cerrando-lento': () => gfReintentarCerrando(4000),
  // G4 riesgo 2 × G1 (cerrando) ---- Stop SIN parar ni alarma (cambió la página) con el cierre abierto (setRun «frenado» tarda);
  // Leandro vuelve al proyecto y Claude pide Seguir por el puente EN la ventana: antes contestaba ok:true sin hacer nada (la
  // corrida terminaba frenada). Ahora espera el cierre y sigue DE VERDAD (cada ítem una vez)
  async 'gf-seguir-cerrando-pagina'() {
    await gfArnes();
    await cargar({ ugc: 3, aLaVez: 1 });
    const [u1, u2, u3] = items();
    FLOW.alEnviar = (g, info) => (info.video ? { dura: 3000 } : null);
    await panel('empezar');
    await hasta(() => !!(prog(u1.id).g_vid || {}).clic, 60e3, 'u1 enviado');
    await esperar(500);
    const url0 = W.location.pathname;
    gfAtrasarEstado('frenado', 2500);
    W.history.pushState({}, '', '/project/otro-proyecto');
    NOTAS.push(seg() + ' CAMBIÓ LA URL');
    await hasta(() => estado() === 'frenado', 15e3, 'frenado por cambio de página (storage)');
    const pg = await gfConTope(gfCmd('ping'), 5000);
    chequeo(pg && pg !== 'COLGADO' && pg.corriendo === true, 'la ventana de cierre NO estaba abierta (la prueba no prueba nada): ' + J(pg));
    W.history.pushState({}, '', url0);
    NOTAS.push(seg() + ' VOLVIÓ AL PROYECTO');
    const r = await gfConTope(puente('seguir'), 20e3);
    chequeo(r !== 'COLGADO' && r && r.ok, 'Seguir del puente durante el cierre: ' + J(r));
    const t = Date.now();
    while (Date.now() - t < 60e3 && estado() !== 'terminado') await esperar(250);
    chequeo(estado() === 'terminado', '(G4 riesgo 2) el Seguir contestó ' + J(r) + ' y la corrida quedó «' + estado() + '» (no hizo nada)');
    await esperar(1000);
    chequeo(envDe(u1, true) === 1 && envDe(u2, true) === 1 && envDe(u3, true) === 1, 'envíos u1 ×' + envDe(u1, true) + ' · u2 ×' + envDe(u2, true) + ' · u3 ×' + envDe(u3, true) + ' (1, 1, 1)');
    return 'Seguir ' + J(r).slice(0, 60) + ' · ' + estado() + ' · u1 ×' + envDe(u1, true) + ' u2 ×' + envDe(u2, true) + ' u3 ×' + envDe(u3, true);
  },
  // G4 riesgo 2 × G1 ---- ídem con un LÍMITE abierto (la rama «ya espero sola»): el Seguir del puente en la ventana de cierre no
  // devuelve «ya espero sola» con la corrida yéndose; espera el cierre, la corrida nueva retoma el límite (F1b) y nada sale en la espera
  // colaMs (gf-seguir-cerrando-limite-cola): además la COLA del cierre viejo (finally: S.set opciones:null → soltar → guardar el
  // límite y sinLimites()) tarda colaMs: la corrida nueva ya restauró el límite (F1b) y el sinLimites() viejo se lo BORRA → sale en
  // plena espera (riesgo 1 de G4, agrandado por la espera de cierre de G1). Arreglo de la fusión: CIERRE (principal espera el finally entero)
  async 'gf-seguir-cerrando-limite'(colaMs = 0, esperaS = 25) {
    // (revisión RC F6) con una espera de límite LARGA (70 s) se ve si el cierre viejo de > 10 s (el tope de CIERRE) le borra a la
    // corrida nueva el límite restaurado: el 2.º envío tiene que salir DESPUÉS de la espera y como PRUEBA (0.7.2 T5: la SONDA)
    const esp0 = [GF_LIM.bloqueo_cortos_s, GF_LIM.bloqueo_enfriar_s];
    Object.assign(GF_LIM, { bloqueo_cortos_s: [esperaS, 2 * esperaS, 4 * esperaS], bloqueo_enfriar_s: [4 * esperaS, 4 * esperaS, 4 * esperaS] });
    await gfArnes();
    await cargar({ broll: 1 });
    const it = items()[0];
    gfPerdidoTarde(it.prompt_imagen, 0);
    await panel('empezar');
    await hasta(() => gfLog(/↻ .*vuelve a la cola/), 40e3, '«↻ … vuelve a la cola»');
    await hasta(() => !gfToast || !gfToast.el.isConnected, 10e3, 'Flow sacó el toast');
    const url0 = W.location.pathname;
    gfAtrasarEstado('frenado', 2500);
    if (colaMs) gfEscrituraLenta((o) => 'opciones' in o && o.opciones === null, colaMs, 'la cola del cierre viejo (opciones:null → soltar → sinLimites)');
    W.history.pushState({}, '', '/project/otro-proyecto');
    NOTAS.push(seg() + ' CAMBIÓ LA URL');
    await hasta(() => estado() === 'frenado', 15e3, 'frenado por cambio de página (storage)');
    const pg = await gfConTope(gfCmd('ping'), 5000);
    chequeo(pg && pg !== 'COLGADO' && pg.corriendo === true, 'la ventana de cierre NO estaba abierta (la prueba no prueba nada): ' + J(pg));
    W.history.pushState({}, '', url0);
    NOTAS.push(seg() + ' VOLVIÓ AL PROYECTO');
    const r = await gfConTope(puente('seguir'), 20e3);
    chequeo(r !== 'COLGADO' && r && r.ok && !/ya espero sola/.test(r.nota || ''), '(G4 riesgo 2) Seguir del puente durante el cierre con el límite: ' + J(r));
    chequeo(parseFloat(seg()) - gfClic < 20, 'ya pasó casi toda la espera (la prueba no prueba nada): ' + (parseFloat(seg()) - gfClic).toFixed(1) + ' s');
    await esperar(1500 + colaMs);   // con la cola lenta la corrida nueva arranca recién cuando el cierre viejo terminó (CIERRE)
    chequeo(['corriendo', 'espera'].includes(estado()), '(G4 riesgo 2) tras el Seguir la corrida quedó «' + estado() + '» (no siguió)');
    await esperar(Math.max(0, (gfClic + esperaS - 3 - parseFloat(seg())) * 1000));
    const n = ENVIOS.filter((e) => gfT(e) > gfClic + 0.5 && gfT(e) < gfClic + esperaS - 3);
    chequeo(!n.length, '(G1) ' + n.length + ' envío(s) en plena espera por el límite tras el Seguir en el cierre: a ' + n.map((e) => (gfT(e) - gfClic).toFixed(1)).join(', ') + ' s');
    const t = Date.now();
    while (Date.now() - t < 200e3 && estado() !== 'terminado') await esperar(500);
    chequeo(estado() === 'terminado', 'la corrida nueva no terminó: «' + estado() + '»');
    const tras = ENVIOS.filter((e) => gfT(e) > gfClic + 0.5);
    chequeo(tras[0] && gfT(tras[0]) - gfClic >= esperaS - 1, 'el reenvío salió a ' + (tras[0] ? (gfT(tras[0]) - gfClic).toFixed(1) : '?') + ' s del límite (debía esperar ≥ ' + esperaS + ' s)');
    const prueba = gfLog(/: SONDA de el límite de las imágenes/);
    chequeo(prueba, '(G1 · T5) el reenvío tras el límite no salió como la SONDA del bloqueo de las imágenes');
    chequeo(envDe(it) === 2 && envDe(it, true) === 1, 'envíos: imagen ×' + envDe(it) + ' (2: la perdida + la prueba) · video ×' + envDe(it, true));
    chequeo(!store.frenoCuenta, 'FRENO DE CUENTA por un límite');
    Object.assign(GF_LIM, { bloqueo_cortos_s: esp0[0], bloqueo_enfriar_s: esp0[1] });
    return 'Seguir ' + J(r).slice(0, 60) + ' · espera ' + esperaS + ' s · reenvío a ' + (tras[0] ? (gfT(tras[0]) - gfClic).toFixed(1) : '?') + ' s' + (prueba ? ' (SONDA)' : ' (SIN sonda)') + ' · imagen ×' + envDe(it) + ' video ×' + envDe(it, true);
  },
  'gf-seguir-cerrando-limite-cola'() { return E['gf-seguir-cerrando-limite'](3000); },
  // (revisión RC F6) la cola del cierre viejo MÁS LARGA que el tope de 10 s de CIERRE, con una espera de límite de 70 s (RC_COLA /
  // RC_ESPERA la cambian). Sin el arreglo (el cierre viejo no toca el límite si la corrida nueva ya arrancó) sale a ~31 s y sin PRUEBA (T5: sin SONDA)
  'rc-seguir-cerrando-limite-cola-12s'() { return E['gf-seguir-cerrando-limite'](12000, +(process.env.RC_ESPERA || 70)); },
  'rc-seguir-cerrando-limite-cola-15s'() { return E['gf-seguir-cerrando-limite'](+(process.env.RC_COLA || 15000), +(process.env.RC_ESPERA || 70)); },
};

(async () => {
  let resumen = '';
  try {
    if (!E[MODO]) throw new Error('escenario desconocido: ' + MODO);
    resumen = await E[MODO]();
    chequeo(!NOTAS.some((x) => /NO REAL/.test(x)), 'clic no real');
  } catch (e) {
    FALLAS.push('EXCEPCIÓN ' + (e && e.stack));
  }
  if (GF.info.length) console.log('INFO\n  ' + GF.info.join('\n  '));
  if (FALLAS.length) {
    console.log('LOG\n  ' + (store.log || []).slice(-40).join('\n  '));
    console.log('NOTAS ' + NOTAS.join(' | ').slice(0, 1200));
    for (const P of GF.procs) console.log('PUENTE ' + P.puerto + ' log: ' + gfUno(P.log()).slice(-600));
  }
  console.log(`VEREDICTO ${MODO} ${FALLAS.length ? 'FALLA' : 'OK'} · ${resumen || ''}` + (FALLAS.length ? '\n  - ' + [...new Set(FALLAS)].slice(0, 10).join('\n  - ') : ''));
  GF.procs.forEach((p) => p.parar());
  setTimeout(() => { for (const x of GF.tmp) { try { fs.rmSync(x, { recursive: true, force: true }); } catch (e) { /* en uso */ } } process.exit(0); }, 400);
})();
