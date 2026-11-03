// ---------------- escenarios v2b (28-10, T2-bis): ENSAYO RE-CORRIBLE de la actualización del vivo (0.4.0) a otra versión, sobre el
// storage REAL de hoy: la 0.4.0 corrió H29 c6 (11 hechos + P04 saltear, «a la vez» 1) y encima se cargaron los 8 b-roll FOUNDER
// (H66 ad1/ad5/ad6/ad4) con `puente_flow.py broll` (ad1 con --reemplazar). Ese storage lo ESCRIBE la 0.4.0 en este arnés (modo gen)
// y queda en --storage; los escenarios lo cargan, cambian de versión y miden. Carpetas por variables (las pone maqueta_v2b.js):
// V2B_EXT_VIEJO / V2B_EXT_NUEVO (extension-v2) · V2B_PUENTE / V2B_PUENTE_VIEJO (carpeta de puente_flow.py) · V2B_STORAGE ·
// V2B_INSUMOS · V2B_SALIDA · V2B_PUERTOS. Los puentes son procesos propios (CASA, Downloads y USERPROFILE FALSOS, puertos 9020-9029).
// NADA toca Flow, Chrome, ~/.cola-flow ni Downloads real. FALLA = hallazgo abierto (ver RESULTADO).
BAJAR_EN_ARRANQUE = false;   // la 0.4.0 no conoce la opción; la nueva la deja como viene (apagada)
const EV = process.env;
const DIRV = EV.V2B_EXT_VIEJO, DIRN = EV.V2B_EXT_NUEVO, PYV = EV.V2B_PUENTE_VIEJO, PYN = EV.V2B_PUENTE;
const STORAGE = EV.V2B_STORAGE, INSUMOS = EV.V2B_INSUMOS, SALIDA = EV.V2B_SALIDA;
const PUERTOS = JSON.parse(EV.V2B_PUERTOS || '{}');
const verDe = (dir) => JSON.parse(fs.readFileSync(path.join(dir, 'manifest.json'), 'utf8')).version;
const VV = verDe(DIRV), VN = verDe(DIRN);
const PY = 'C:/Program Files/Python312/python.exe';
const MODELO_LP = 'Veo 3.1 - Lite [Lower Priority]';
const MODELO_VIEJO = 'Veo 3.1 - Lite';   // supuesto conservador del storage (ver supuestos del volcado)
const P04 = 'c6-P04-SILLON-ZUMBIDO';
const OTRO = 'https://flow.google.com/project/aaaaaaaa-1111-2222-3333-bbbbbbbbbbbb';
const INFO = [], DIO = [], PROCS = [];
const info = (...a) => INFO.push(a.join(' '));
const dio = (...a) => DIO.push(a.join(' '));
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const uno = (s) => String(s || '').replace(/\s+/g, ' ').trim();
const rxe = (s) => String(s).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const itemDe = (id) => items().find((i) => i.id === id);
const pieza = (pz) => items().filter((i) => i.pieza === pz);
const c6Items = () => pieza('c6');
const bfItems = () => items().filter((i) => /^bf-\d/.test(i.id));
const porCorrer = (pz) => pieza(pz).filter((i) => !CF.SALTEAR.includes(prog(i.id).estado)).map((i) => i.id);
const progDe = (ids) => Object.fromEntries(ids.map((id) => [id, clone(prog(id))]));
const hechoBf = () => bfItems().filter((i) => prog(i.id).estado === 'hecho').map((i) => i.id);
const ESPERADO = {
  gen: 'la 0.4.0 corre c6 (11 hechos + P04 saltear, a la vez 1) y carga los 8 b-roll FOUNDER encima → volcado',
  'frio-founder': 'Chrome cerrado → archivos nuevos → abre: lista FOUNDER (8 pendientes) y prog IGUALES, 0 envíos/clics/bajadas, sin re-emparejar; /estado: versión nueva, a la vez 1, modelo LP, bajar videos no; `estado` sin aviso de versión',
  'caliente-founder': 'extensión 0.4.0 corriendo + puente nuevo → `recargar` dice «recargada vVIEJA → vNUEVA», 1 recarga + F5; mismo chequeo que en frío',
  'ventana-mixta': '(1) puente+CLI nuevos con la 0.4.0 en Chrome: `estado` avisa la versión, comandos nuevos se niegan limpio, NO se puede Empezar con la vieja; nunca un video con costo · (2) puente VIEJO con la extensión nueva: estado/JSON/comandos sin Traceback, la CLI vieja no cambia el modelo, Empezar corre en LP sin bajar',
  'founder-sigue': 'tras actualizar, Empezar: 16 envíos (8 imagen + 8 video) cada prompt UNA vez, video LP, imagen con el modelo de imagen, chip de producto sólo en bf-02/03, video desde la imagen de SU ítem, ≤1 en vuelo, 0 bajadas, terminado',
  'h29-encima-de-founder': '`cola H29 --pieza c6|c1 --estado` SIN --reemplazar sobre la lista FOUNDER sin terminar → se niega (pide --reemplazar); CON --reemplazar → H29 carga; con los archivos de c6 en _variantes, c6 queda «en disco» o la CLI avisa registrar_bajadas; FOUNDER a medias + `cola` sin --reemplazar → no pierde los hechos',
  'c6-p04-despues': '(f0) estado.json REAL sin c6 → `cola --pieza c6 --estado` no deja por correr lo ya generado (o avisa) · (f1) con registrar_bajadas → sólo P04 por correr y corre UNA vez (LP, sin bajar), nada de los otros 11',
  'c1-tras-c6': '(g1) mismo proyecto: `cola --pieza c1 --estado` conserva c6 (P04 hecho) y corre sólo c1 · (g2) otro proyecto: Empezar se niega; tras --reemplazar para c1, volver a c6 NO deja P04 (hecho en Flow, sin bajar) por correr',
};

// ---- reintento del puente: 2 s (el arnés trae 999 s para los escenarios sin puente)
const v2sFuentesB = v2sFuentes;
v2sFuentes = function (dir) { const v = v2sFuentesB(dir); V2J.puente.reintento_s = 2; return v; };

// ---- procesos: puente (servidor) + CLI de cualquier versión contra él + registrar_bajadas
function carpetas(nombre) {
  const w = path.join(SALIDA, '_w-' + MODO, nombre);
  const o = { casa: path.join(w, 'casa'), home: path.join(w, 'home') };
  o.dl = path.join(o.home, 'Downloads');
  for (const x of Object.values(o)) fs.mkdirSync(x, { recursive: true });
  return o;
}
const envPy = (w, puerto) => ({ ...process.env, COLA_FLOW_PUERTO: String(puerto), COLA_FLOW_HOME: w.casa, COLA_FLOW_DOWNLOADS: w.dl, COLA_FLOW_VENCE_S: '20',
  PYTHONUTF8: '1', PYTHONDONTWRITEBYTECODE: '1', USERPROFILE: w.home, HOME: w.home });
const ejecutarPy = (args, env, ms) => new Promise((ok) => execFile(PY, ['-I', '-B', '-X', 'utf8', ...args], { env, windowsHide: true, timeout: ms || 90000, maxBuffer: 20e6 },
  (e, so, se) => ok({ code: e ? (typeof e.code === 'number' ? e.code : 1) : 0, out: String(so) + String(se) })));
const responde = (puerto) => new Promise((r) => { const q = http.get({ host: '127.0.0.1', port: puerto, path: '/' }, (rs) => { rs.resume(); r(true); }); q.on('error', () => r(false)); q.setTimeout(1500, () => { q.destroy(); r(false); }); });
let DUMP = null;
async function levantar(pyDir, nombre, puerto, o = {}) {
  if (await responde(puerto)) throw new Error('el puerto ' + puerto + ' ya está ocupado (¿un puente huérfano de otra corrida?)');
  const w = carpetas(nombre);
  if (!DUMP && MODO !== 'gen' && fs.existsSync(STORAGE)) DUMP = JSON.parse(fs.readFileSync(STORAGE, 'utf8'));   // la clave del puente real ya existe ANTES de abrir Chrome
  const clave = o.clave !== undefined ? o.clave : DUMP && DUMP.clave;
  if (clave) fs.writeFileSync(path.join(w.casa, 'clave.txt'), clave);   // el puente REAL guarda su clave en ~/.cola-flow: sobrevive a la actualización
  const env = envPy(w, puerto);
  const srv = spawn(PY, ['-I', '-B', '-X', 'utf8', path.join(pyDir, 'puente_flow.py'), 'servidor'], { env, windowsHide: true, stdio: ['ignore', 'pipe', 'pipe'] });
  let log = '';
  srv.stdout.on('data', (x) => { log += x; }); srv.stderr.on('data', (x) => { log += x; });
  const P = { srv, env, w, dl: w.dl, puerto, pyDir, log: () => log, parar: () => { try { srv.kill(); } catch (e) { /* ya salió */ } } };
  P.cli = (args, ms, otroPy) => ejecutarPy([path.join(otroPy || pyDir, 'puente_flow.py'), ...args], env, ms);
  PROCS.push(P);
  process.on('exit', P.parar);
  for (let i = 0; i < 80 && !(await responde(puerto)); i++) await esperar(250);
  if (!(await responde(puerto))) throw new Error('el puente ' + pyDir + ' no levantó en ' + puerto + ': ' + log.slice(-400));
  if (o.proxy !== false) v2sProxyPuente(puerto);
  return P;
}
async function fotoEnPuente(P, version, ms, otroPy) {   // espera a que la extensión haya empujado su foto (de esa versión) al puente
  const t = Date.now();
  while (Date.now() - t < (ms || 40e3)) {
    const r = await P.cli(['estado', '--json'], 20000, otroPy);
    try { const j = JSON.parse(r.out.slice(r.out.indexOf('{'))); if (j && j.version && (!version || j.version === version)) return j; } catch (e) { /* aún no */ }
    await esperar(1000);
  }
  return null;
}
function buscarPy(nombre) { return [PYN, PYV].map((x) => path.join(x, nombre)).find((f) => fs.existsSync(f)); }
async function registrar(P, tanda) {   // registrar_bajadas.py de la versión NUEVA, con Path.home() = el home falso
  return ejecutarPy([buscarPy('registrar_bajadas.py'), tanda], P.env, 120000);
}
// Downloads falso con COPIAS de H29/_flow (cola.json + estado.json de hoy) y, si se pide, los nombres de _variantes (archivos vacíos)
function prepH29(dl, conVariantes) {
  const f = path.join(dl, 'H29', '_flow');
  fs.mkdirSync(f, { recursive: true });
  for (const n of ['cola.json', 'estado.json']) fs.copyFileSync(path.join(INSUMOS, 'H29', '_flow', n), path.join(f, n));
  if (conVariantes) {
    const V = JSON.parse(fs.readFileSync(path.join(INSUMOS, 'H29-variantes.json'), 'utf8'));
    for (const [ad, ns] of Object.entries(V)) {
      if (ad.startsWith('_')) continue;
      const d = path.join(dl, 'H29', ad, '_variantes');
      fs.mkdirSync(d, { recursive: true });
      for (const n of ns) fs.writeFileSync(path.join(d, n), '');
    }
  }
}
const founder = (n) => path.join(INSUMOS, 'founder', 'h66-' + n + '.txt');

// ---- el storage
function envejecer(ms) {   // pasaron horas con Chrome cerrado: pulsos y marcas de tiempo viejas
  if (store.run && store.run.vivo) store.run.vivo -= ms;
  for (const n of Object.values(store.nombres || {})) if (n && n.t) n.t -= ms;
  for (const b of Object.values(store.bajadas || {})) if (b && b.t) b.t -= ms;
  for (const k of ['recarga', 'puente']) if (store[k] && store[k].t) store[k].t -= ms;
}
function cargarDump(o = {}) {
  const D = JSON.parse(fs.readFileSync(STORAGE, 'utf8'));
  DUMP = D;
  for (const k of Object.keys(store)) delete store[k];
  Object.assign(store, clone(D.store));
  $('#grilla').innerHTML = D.grid;
  if (D.url && W.location.href !== D.url) dom.reconfigure({ url: D.url });
  gen = Math.max(gen, (D.gen || 0) + 1000);   // las tarjetas nuevas no chocan con las del volcado
  VERDAD.clear();
  for (const [k, v] of D.verdad || []) VERDAD.set(k, v);
  if (D.modelo) modelo = D.modelo;
  envejecer((o.horas == null ? 10 : o.horas) * 3600e3);
  return D;
}
async function arrancarCaliente(dir) {   // la extensión `dir` corriendo (SW + content script) con el storage que haya
  v2sFuentes(dir);
  CF = v2sCF();
  arrancarSW();
  if (!INST.actual) nuevaInstancia(); else await recargar();
  await esperar(800);
}
function base() { return { e: ENVIOS.length, c: CLICS.length, b: BAJADO.length, d: descargas.filter((x) => !(x.url || '').startsWith('data:')).length, n: nEscrito }; }
function nadaSalio(que, b0) {
  const b = b0 || { e: 0, c: 0, b: 0, d: 0, n: 0 };
  const e = ENVIOS.slice(b.e), c = CLICS.slice(b.c);
  chequeo(e.length === 0, que + ': ' + e.length + ' envío(s): ' + e.map((x) => uno(x.prompt).slice(0, 30)).join(' | '));
  chequeo(c.length === 0, que + ': ' + c.length + ' clic(s): ' + c.map((x) => x.que).join(','));
  chequeo(BAJADO.length === b.b, que + ': bajó ' + (BAJADO.length - b.b));
  chequeo(nEscrito === b.n, que + ': escribió en el compositor ' + (nEscrito - b.n) + ' vez/veces');
}
async function hastaQuieto(cond, ms) { const t = Date.now(); while (!cond() && Date.now() - t < ms) await esperar(200); return cond(); }
function modeloImagenEsperado() {
  const busca = (o) => { if (!o || typeof o !== 'object') return null; if (typeof o.modelo_imagen === 'string') return o.modelo_imagen; for (const v of Object.values(o)) { const r = busca(v); if (r) return r; } return null; };
  return (store.cfg && store.cfg.modeloImagen) || busca(SELJ);
}
// después de actualizar, con la lista FOUNDER: nada cambió y se ve bien
async function chequearFounderIntacto(antes, que, P) {
  chequeo(same(store.cola, antes.cola), que + ': cambió la lista (cola)');
  chequeo(same(store.prog || {}, antes.prog || {}), que + ': cambió prog');
  chequeo(store.puenteClave && store.puenteClave === DUMP.store.puenteClave && DUMP.store.puenteClave === DUMP.clave, que + ': se re-emparejó (puenteClave cambió respecto del storage real)');
  chequeo(!CF.ACTIVOS.includes(estado()), que + ': run quedó ' + estado());
  const f = await SW.actual.ctx.foto();
  chequeo(f.version === VN, que + ': la foto dice v' + f.version);
  const its = f.items || [];
  chequeo(its.length === 8 && its.every((i) => /^bf-0[1-8]-/.test(i.id) && (i.estado || 'pendiente') === 'pendiente'), que + ': /estado ítems: ' + its.map((i) => i.id.slice(0, 5) + ':' + i.estado).join(','));
  const cf = f.cfg || {};
  chequeo(cf.aLaVez === 1, que + ': a la vez ' + cf.aLaVez);
  chequeo(cf.modeloVideo === MODELO_LP, que + ': modelo de video en /estado: ' + cf.modeloVideo + ' (storage: ' + (store.cfg || {}).modeloVideo + ')');
  chequeo(cf.bajarVideos === false, que + ': bajar videos ' + cf.bajarVideos);
  const e = await P.cli(['estado'], 30000);
  chequeo(e.code === 0 && !/Traceback/.test(e.out), que + ': `estado` falló: ' + uno(e.out).slice(0, 200));
  chequeo(/a la vez:? ?1\b/i.test(e.out), que + ': `estado` no dice «a la vez 1»: ' + uno(e.out).slice(0, 200));
  chequeo(/bajar videos:? ?no/i.test(e.out), que + ': `estado` no dice «bajar videos: no»');
  chequeo(!/extensi[oó]n en Chrome es v?[\d.]+ y en el disco/i.test(e.out), que + ': `estado` avisa versiones distintas tras actualizar: ' + uno(e.out).slice(0, 200));
  const j = await fotoEnPuente(P, VN, 15e3);
  chequeo(j && j.cfg && j.cfg.modeloVideo === MODELO_LP, que + ': estado --json modelo ' + (j && j.cfg && j.cfg.modeloVideo));
  info(que, '· estado →', uno(e.out).slice(0, 260));
  info(que, '· storage cfg.modeloVideo queda «' + (store.cfg || {}).modeloVideo + '» (la nueva lo ignora: usa LP fijo) · bajarVideos en storage: ' + (store.cfg || {}).bajarVideos);
  return f;
}
const ponerFav = (its) => its.filter((i) => i.prompt_imagen).forEach((i) => FAV.add(i.prompt_imagen));

// ================= modo gen: el storage REAL de hoy, escrito por la 0.4.0
async function gen0() {
  v2sFuentes(DIRV);
  CF = v2sCF();
  chequeo(MANIF.version === VV, 'el generador no corre la vieja: ' + MANIF.version);
  const P = await levantar(PYV, 'gen', PUERTOS.gen, { clave: null });
  prepH29(P.dl, false);
  store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0] };   // supuesto 2 (como T2): sin pausas humanas en el arnés
  arrancarSW();
  nuevaInstancia();
  await hasta(() => store.puenteClave, 30e3, 'la 0.4.0 se empareja con su puente');
  let r = await P.cli(['cola', 'H29', '--pieza', 'c6', '--esperar', '30'], 90000);
  info('cola H29 --pieza c6 →', r.code, uno(r.out).slice(0, 200));
  chequeo(r.code === 0 && c6Items().length === 12, 'cola c6: ' + uno(r.out).slice(0, 200));
  r = await P.cli(['ajustes', '--a-la-vez', '1', '--esperar', '30'], 90000);
  chequeo(r.code === 0 && store.cfg.aLaVez === 1, 'ajustes --a-la-vez 1: ' + uno(r.out).slice(0, 160));
  r = await P.cli(['alternar', P04, '--esperar', '30'], 90000);
  chequeo(r.code === 0 && prog(P04).estado === 'saltear', 'alternar P04: ' + uno(r.out).slice(0, 160) + ' → ' + prog(P04).estado);
  ponerFav(c6Items());   // las imágenes las «elige» el ❤ (Leandro)
  FLOW.alEnviar = () => ({ dura: 2500 });
  r = await P.cli(['empezar', '--esperar', '30'], 90000);
  chequeo(r.code === 0, 'empezar: ' + uno(r.out).slice(0, 160));
  await hasta(() => estado() === 'terminado', 900e3, 'c6 terminado con la 0.4.0');
  const hechos = c6Items().filter((i) => prog(i.id).estado === 'hecho').length;
  chequeo(hechos === 11 && prog(P04).estado === 'saltear', 'c6: hechos ' + hechos + ' · P04 ' + prog(P04).estado);
  info('c6 con la 0.4.0: envíos', ENVIOS.length, '· bajados', BAJADO.length, '· hechos', hechos);
  // el modelo de video «viejo» va DESPUÉS de c6: con él la 0.4.0 frena por costo (10 puntos) → el real era LP o vacío (supuesto 1)
  r = await P.cli(['ajustes', '--modelo-video', MODELO_VIEJO, '--esperar', '30'], 90000);
  chequeo(r.code === 0 && store.cfg.modeloVideo === MODELO_VIEJO, 'ajustes --modelo-video: ' + uno(r.out).slice(0, 160) + ' → ' + store.cfg.modeloVideo);
  // FOUNDER por el mismo camino: puente 0.4.0 → cargar_broll (ad1 reemplaza la cola de c6; el resto se suma)
  const cargas = [['ad1', ['--reemplazar']], ['ad5', []], ['ad6', []], ['ad4', ['--producto', 'nunca']]];
  for (const [n, extra] of cargas) {
    r = await P.cli(['broll', founder(n), ...extra, '--esperar', '30'], 90000);
    info('broll h66-' + n, extra.join(' '), '→', r.code, uno(r.out).slice(0, 180));
    chequeo(r.code === 0, 'broll ' + n + ': ' + uno(r.out).slice(0, 200));
  }
  const bf = bfItems();
  chequeo(store.cola.origen === 'pegado' && items().length === 8 && bf.length === 8, 'lista FOUNDER: ' + items().length + ' ítems (' + bf.length + ' bf)');
  chequeo(bf.map((i) => i.producto).join(',') === 'auto,auto,auto,auto,auto,nunca,nunca,nunca', 'producto por ítem: ' + bf.map((i) => i.producto).join(','));
  chequeo(Object.keys(store.prog || {}).length === 0 && estado() === 'inactivo', 'prog/run tras cargar FOUNDER: ' + Object.keys(store.prog || {}).length + ' · ' + estado());
  chequeo(store.cfg.aLaVez === 1 && store.cfg.modeloVideo === MODELO_VIEJO && (store.cfg.filtroPieza || '') === '', 'cfg final: ' + JSON.stringify(store.cfg));
  await esperar(1500);
  const D = {
    generado: new Date().toISOString(), version_que_lo_escribio: MANIF.version, ext: DIRV, puente: PYV,
    store: clone(store), grid: $('#grilla').innerHTML, url: W.location.href, gen, modelo, verdad: [...VERDAD.entries()],
    clave: fs.readFileSync(path.join(P.w.casa, 'clave.txt'), 'utf8').trim(), envios_gen: ENVIOS.length, bajados_gen: BAJADO.length,
    supuestos: [
      '1. cfg.modeloVideo = «' + MODELO_VIEJO + '» (PEOR CASO, puesto DESPUÉS de c6): con ese valor la 0.4.0 frena por costo; como c6 terminó, el real era LP o vacío.',
      '2. pausas = las del arnés (0 s); a la vez 1 por `ajustes --a-la-vez 1` como en los manifiestos reales (descarga (13).json).',
      '3. FOUNDER = 4 cargas `broll` sin --carpeta (COLA-FLOW/<corrida>): ad1 con --reemplazar (la cola de c6 estaba cargada), ad5, ad6, ad4 con --producto nunca; 8 ítems pendientes, sin arrancar.',
      '4. la grilla de Flow = las tarjetas que generó el arnés (no las reales); prog de c6 ya no existe (lo borró ad1 --reemplazar).',
      '5. los escenarios envejecen 10 h los pulsos/marcas (Chrome cerrado desde anoche).',
    ],
  };
  const tmp = STORAGE + '.tmp';
  fs.writeFileSync(tmp, JSON.stringify(D));
  if (FALLAS.length) { info('NO se vuelca: hubo fallas (queda ' + tmp + ')'); return 'NO volcado'; }
  fs.renameSync(tmp, STORAGE);
  dio('volcado ' + STORAGE + ' · c6: 11 hechos + P04 saltear · FOUNDER 8 pendientes · cfg ' + JSON.stringify(store.cfg));
  return 'volcado OK · envíos c6 ' + ENVIOS.length + ' · bajados ' + BAJADO.length;
}

// ================= escenarios
const E = {
  // a ---- Chrome cerrado → archivos nuevos (extensión + puente reiniciado) → Chrome abre
  async 'frio-founder'() {
    const P = await levantar(PYN, 'frio', PUERTOS['frio-founder']);
    cargarDump();
    v2sFuentes(DIRV); CF = v2sCF();
    const antes = clone(store);
    const v = await v2sArranqueFrio(DIRN);
    chequeo(v === VN, 'versión cargada ' + v);
    await esperar(3500);
    chequeo(INST.actual && !INST.actual.muerta, 'sin content script nuevo');
    nadaSalio('frío');
    await chequearFounderIntacto(antes, 'frío', P);
    nadaSalio('frío (tras estado)');
    dio('lista y prog iguales · 0 envíos · v' + VN + ' · a la vez 1 · LP · bajar no');
    return 'frío OK hasta acá';
  },

  // b ---- la 0.4.0 corre; el puente ya es el nuevo → `recargar`
  async 'caliente-founder'() {
    const P = await levantar(PYN, 'caliente', PUERTOS['caliente-founder']);
    cargarDump();
    await arrancarCaliente(DIRV);
    const j = await fotoEnPuente(P, VV);
    chequeo(j && j.version === VV, 'la foto en el puente no es de la vieja: ' + (j && j.version));
    const antes = clone(store);
    v2sProgramarRecarga(DIRN);
    const rc = await P.cli(['recargar', '--esperar', '60'], 150000);
    info('recargar →', rc.code, uno(rc.out).slice(0, 300));
    chequeo(rc.code === 0 && /recargada/i.test(rc.out) && rc.out.includes(VV) && rc.out.includes(VN), 'recargar no dijo «recargada v' + VV + ' → v' + VN + '»: ' + uno(rc.out).slice(0, 250));
    chequeo(RECARGAS.ext.length === 1 && RECARGAS.f5.length >= 1, 'recargas ' + JSON.stringify(RECARGAS));
    await esperar(2500);
    chequeo(INST.actual && !INST.actual.muerta, 'sin content script nuevo tras el F5');
    nadaSalio('caliente');
    await chequearFounderIntacto(antes, 'caliente', P);
    dio('recargar ' + uno(rc.out).slice(0, 90) + ' · lista y prog iguales · 0 envíos');
    return 'caliente OK hasta acá';
  },

  // c ---- ventana mixta, en los dos sentidos
  async 'ventana-mixta'() {
    // (1) archivos nuevos + puente reiniciado, pero la extensión de Chrome sigue en la 0.4.0 (no se recargó)
    const P = await levantar(PYN, 'mixta1', PUERTOS['ventana-mixta']);
    cargarDump();
    await arrancarCaliente(DIRV);
    const j = await fotoEnPuente(P, VV);
    chequeo(j && j.version === VV, '(1) la foto no es de la vieja: ' + (j && j.version));
    const e = await P.cli(['estado'], 30000);
    info('(1) estado →', uno(e.out).slice(0, 320));
    chequeo(e.code === 0 && !/Traceback/.test(e.out), '(1) `estado` falló: ' + uno(e.out).slice(0, 200));
    chequeo(new RegExp('Chrome es v?' + rxe(VV)).test(e.out), '(1) `estado` no avisa que en Chrome sigue la v' + VV);
    if (/bajar videos:? ?no/i.test(e.out)) info('(1) `estado` dice «bajar videos: no» con la 0.4.0 en Chrome (que baja SIEMPRE)');
    const b1 = base();
    for (const c of [['mirar'], ['captura'], ['pestanas'], ['f5'], ['enfocar', '7'], ['abrir', OTRO]]) {
      const t0 = Date.now();
      const r = await P.cli([...c, '--esperar', '15'], 60000);
      const s = (Date.now() - t0) / 1000;
      info('(1)', c[0], '→', r.code, s.toFixed(1) + 's', uno(r.out).slice(0, 150));
      chequeo(s < 25, '(1) ' + c[0] + ' se colgó ' + s + ' s');
      chequeo(r.code !== 0 && !/Traceback/.test(r.out), '(1) ' + c[0] + ': no se negó limpio: ' + uno(r.out).slice(0, 200));
    }
    chequeo(RECARGAS.f5.length === 0, '(1) hizo F5 con la vieja');
    let r = await P.cli(['ajustes', '--bajar-videos', 'si', '--esperar', '15'], 60000);
    info('(1) ajustes --bajar-videos si →', r.code, uno(r.out).slice(0, 200), '· storage bajarVideos:', store.cfg.bajarVideos);
    chequeo(!/Traceback/.test(r.out), '(1) ajustes --bajar-videos rompió');
    r = await P.cli(['ajustes', '--modelo-video', 'Veo 3.1 - Fast', '--esperar', '15'], 60000);
    info('(1) ajustes --modelo-video Fast →', r.code, uno(r.out).slice(0, 160), '· storage:', store.cfg.modeloVideo);
    chequeo(store.cfg.modeloVideo !== 'Veo 3.1 - Fast', '(1) la CLI nueva dejó poner «Veo 3.1 - Fast» en la 0.4.0');
    nadaSalio('(1) comandos', b1);
    // Empezar en la ventana: lo seguro es que el puente NO deje (la de Chrome no es la del disco)
    ponerFav(bfItems());
    FLOW.alEnviar = () => ({ dura: 2500 });
    const b2 = base();
    r = await P.cli(['empezar', '--esperar', '30'], 90000);
    info('(1) empezar →', r.code, uno(r.out).slice(0, 200));
    await hastaQuieto(() => store.frenoCuenta || ENVIOS.slice(b2.e).some((x) => x.video) || estado() === 'terminado', 60e3);
    await esperar(1500);
    const en1 = ENVIOS.slice(b2.e);
    info('(1) tras empezar: envíos ' + en1.length + ' (' + en1.map((x) => (x.video ? 'V:' : 'I:') + x.modelo).join(', ') + ') · run ' + estado() + ' · freno ' + uno(JSON.stringify(store.frenoCuenta || null)).slice(0, 140) + ' · bajados ' + (BAJADO.length - b2.b));
    chequeo(en1.every((x) => !x.video || x.modelo === MODELO_LP), '(1) GASTÓ: video con «' + (en1.find((x) => x.video) || {}).modelo + '»');
    chequeo(r.code !== 0 && en1.length === 0, '(1) el puente nuevo dejó EMPEZAR con la v' + VV + ' en Chrome: ' + en1.length + ' envío(s), run ' + estado() + (store.frenoCuenta ? ', freno «' + uno(store.frenoCuenta.motivo || store.frenoCuenta.texto).slice(0, 60) + '»' : ''));
    dio('(1) empezar con la vieja: code ' + r.code + ', ' + en1.length + ' envío(s) [' + en1.map((x) => (x.video ? 'V ' : 'I ') + x.modelo).join(', ') + '], run ' + estado() + (store.frenoCuenta ? ', FRENO «' + uno(store.frenoCuenta.motivo || '').slice(0, 50) + '»' : ''));
    await panel('frenar');
    await esperar(1500);
    P.parar();

    // (2) el puente VIEJO sigue corriendo (no se reinició) y la extensión ya es la nueva (Chrome reabrió)
    const P2 = await levantar(PYV, 'mixta2', PUERTOS['ventana-mixta-2']);
    cargarDump();
    FLOW.alEnviar = () => ({ dura: 2500 });
    await v2sArranqueFrio(DIRN);
    const b3 = base();
    const j2 = await fotoEnPuente(P2, VN);
    chequeo(j2 && j2.version === VN, '(2) el puente viejo no recibe la foto de la nueva: ' + (j2 && j2.version));
    const e1 = await P2.cli(['estado'], 30000, PYN);
    info('(2) estado (CLI nueva, puente viejo) →', e1.code, uno(e1.out).slice(0, 260));
    chequeo(e1.code === 0 && !/Traceback/.test(e1.out), '(2) `estado` CLI nueva: ' + uno(e1.out).slice(0, 200));
    const e2 = await P2.cli(['estado', '--json'], 30000, PYN);
    let jj = null;
    try { jj = JSON.parse(e2.out.slice(e2.out.indexOf('{'))); } catch (x) { /* no */ }
    chequeo(jj && jj.version === VN, '(2) `estado --json` CLI nueva: ' + uno(e2.out).slice(0, 160));
    const e3 = await P2.cli(['estado'], 30000);
    info('(2) estado (CLI vieja) →', e3.code, uno(e3.out).slice(0, 200));
    chequeo(e3.code === 0 && !/Traceback/.test(e3.out), '(2) `estado` CLI vieja: ' + uno(e3.out).slice(0, 200));
    for (const c of [['mirar'], ['captura'], ['pestanas'], ['f5'], ['enfocar', '7'], ['abrir', OTRO]]) {
      const t0 = Date.now();
      const r2 = await P2.cli([...c, '--esperar', '15'], 60000, PYN);
      const s = (Date.now() - t0) / 1000;
      info('(2)', c[0], '(CLI nueva → puente viejo) →', r2.code, s.toFixed(1) + 's', uno(r2.out).slice(0, 150));
      chequeo(s < 25 && !/Traceback/.test(r2.out), '(2) ' + c[0] + ': ' + s.toFixed(0) + ' s · ' + uno(r2.out).slice(0, 160));
    }
    if (W.location.href !== DUMP.url) { info('(2) `abrir` cambió la página a', W.location.href, '→ vuelvo'); dom.reconfigure({ url: DUMP.url }); await recargar(); }
    r = await P2.cli(['ajustes', '--modelo-video', 'Veo 3.1 - Fast', '--esperar', '15'], 60000);
    info('(2) ajustes --modelo-video Fast (CLI vieja) →', r.code, uno(r.out).slice(0, 160));
    const f2 = await SW.actual.ctx.foto();
    chequeo(f2.cfg.modeloVideo === MODELO_LP, '(2) la CLI vieja cambió el modelo: ' + f2.cfg.modeloVideo);
    nadaSalio('(2) comandos', b3);
    ponerFav(bfItems());
    const b4 = base();
    r = await P2.cli(['empezar', '--esperar', '30'], 90000, PYN);
    info('(2) empezar (CLI nueva → puente viejo) →', r.code, uno(r.out).slice(0, 160));
    await hastaQuieto(() => ENVIOS.slice(b4.e).some((x) => x.video), 90e3);
    await P2.cli(['pausa', '--esperar', '15'], 60000);
    await hastaQuieto(() => [...GENS.values()].every((G) => G.listo), 30e3);
    await panel('frenar');
    await esperar(2000);
    const en2 = ENVIOS.slice(b4.e);
    chequeo(en2.some((x) => x.video) && en2.every((x) => !x.video || x.modelo === MODELO_LP), '(2) envíos ' + en2.map((x) => (x.video ? 'V:' : 'I:') + x.modelo).join(', '));
    chequeo(BAJADO.length === b4.b, '(2) bajó ' + (BAJADO.length - b4.b) + ' (bajar videos: no)');
    dio('(2) puente viejo + ext nueva: estado ok, empezar → ' + en2.map((x) => (x.video ? 'V ' : 'I ') + x.modelo).join(', ') + ', 0 bajadas');
    return 'mixta: ver INFO';
  },

  // d ---- actualizada: la lista FOUNDER corre entera
  async 'founder-sigue'() {
    const P = await levantar(PYN, 'founder', PUERTOS['founder-sigue']);
    cargarDump();
    v2sFuentes(DIRV); CF = v2sCF();
    await v2sArranqueFrio(DIRN);
    const j = await fotoEnPuente(P, VN);
    chequeo(j && j.version === VN, 'foto ' + (j && j.version));
    ponerFav(bfItems());
    let maxVuelo = 0;
    FLOW.alEnviar = () => { maxVuelo = Math.max(maxVuelo, [...GENS.values()].filter((G) => !G.listo).length + 1); return { dura: 2500 }; };
    const b0 = base();
    const r = await P.cli(['empezar', '--esperar', '30'], 90000);
    chequeo(r.code === 0, 'empezar: ' + uno(r.out).slice(0, 160));
    await hasta(() => estado() === 'terminado', 900e3, 'FOUNDER terminado');
    await esperar(1500);
    const en = ENVIOS.slice(b0.e);
    const mi = modeloImagenEsperado();
    const lin = [];
    for (const it of bfItems()) {
      const im = en.filter((x) => !x.video && x.prompt === it.prompt_imagen);
      const vi = en.filter((x) => x.video && x.prompt === it.prompt_video);
      const conChip = im.some((x) => (x.chips || []).includes('prod1'));
      const debeChip = ['bf-02', 'bf-03'].includes(it.id.slice(0, 5));
      chequeo(im.length === 1 && vi.length === 1, it.id + ': imagen ' + im.length + ' · video ' + vi.length + ' (1 y 1)');
      if (im[0]) chequeo(im[0].modelo === mi, it.id + ': imagen con «' + im[0].modelo + '» (esperaba «' + mi + '»)');
      if (vi[0]) chequeo(vi[0].modelo === MODELO_LP, it.id + ': video con «' + vi[0].modelo + '»');
      chequeo(conChip === debeChip, it.id + ': chip de producto ' + (conChip ? 'SÍ' : 'no') + ' (debía ' + (debeChip ? 'sí' : 'no') + ') · producto=' + it.producto);
      if (im[0] && vi[0]) chequeo([vi[0].inicio, ...(vi[0].chips || [])].some((k) => k && k.startsWith('g' + im[0].g + '_')), it.id + ': el video no sale de SU imagen (inicio ' + vi[0].inicio + ', chips ' + (vi[0].chips || []).join('/') + ', imagen g' + (im[0] && im[0].g) + ')');
      chequeo(prog(it.id).estado === 'hecho', it.id + ': quedó ' + prog(it.id).estado);
      lin.push(it.id.slice(0, 5) + (conChip ? '+P' : ''));
    }
    chequeo(en.length === 16, 'envíos ' + en.length + ' (16)');
    chequeo(maxVuelo <= 1, 'en vuelo a la vez: ' + maxVuelo + ' (a la vez 1)');
    chequeo(BAJADO.length === b0.b, 'bajó ' + (BAJADO.length - b0.b) + ' (bajar videos: no)');
    verdadOk();
    const e = await P.cli(['estado'], 30000);
    info('estado al final →', uno(e.out).slice(0, 260));
    dio('16 envíos (8 I «' + mi + '» + 8 V LP), cada prompt 1 vez, chip en ' + lin.filter((x) => x.endsWith('+P')).join(' ') + ', máx en vuelo ' + maxVuelo + ', 0 bajadas, ' + estado());
    return 'founder ' + estado() + ' · envíos ' + en.length;
  },

  // e ---- H29 encima de la lista FOUNDER (c6/c1 --estado, con y sin --reemplazar) + FOUNDER a medias
  async 'h29-encima-de-founder'() {
    const P = await levantar(PYN, 'h29', PUERTOS['h29-encima-de-founder']);
    prepH29(P.dl, true);
    for (const [pz, rep] of [['c6', false], ['c1', false], ['c6', true], ['c1', true]]) {
      cargarDump();
      v2sFuentes(DIRV); CF = v2sCF();
      await v2sArranqueFrio(DIRN); await fotoEnPuente(P, VN);
      const antes = clone({ cola: store.cola, prog: store.prog || {} });
      const b0 = base();
      const r = await P.cli(['cola', 'H29', '--pieza', pz, '--estado', ...(rep ? ['--reemplazar'] : []), '--esperar', '30'], 90000);
      const sigueF = same(store.cola, antes.cola);
      const enD = pieza(pz).filter((i) => prog(i.id).estado === 'en disco').length;
      const pc = sigueF ? [] : porCorrer(pz);
      const t = `(${pz}${rep ? ' --reemplazar' : ''})`;
      info(t, '→', r.code, uno(r.out).slice(0, 200), '· lista:', sigueF ? 'FOUNDER intacta' : store.cola.origen + ' ' + store.cola.tanda, '· en disco', enD, '· por correr', pc.length, '· filtro', store.cfg.filtroPieza);
      dio(t + ': ' + (sigueF ? 'FOUNDER queda (code ' + r.code + ')' : 'H29 reemplazó a FOUNDER (code ' + r.code + '), ' + pz + ': ' + enD + ' en disco, ' + pc.length + ' por correr'));
      if (!rep) chequeo(sigueF && r.code !== 0 && /reemplaz/i.test(r.out), t + ' sin --reemplazar BORRÓ la lista FOUNDER (8 pendientes) sin pedir --reemplazar: ' + uno(r.out).slice(0, 140));
      else chequeo(!sigueF && store.cola.origen === 'cola' && store.cfg.filtroPieza === pz, t + ' no cargó H29: ' + uno(r.out).slice(0, 160));
      // (0.6.1 G2, O1 #6) el aviso solo no alcanza: los 11 tienen que quedar «en disco» (si no, se regeneran)
      if (pz === 'c6' && !sigueF) chequeo(enD >= 11, t + ' con 31 archivos de c6 en _variantes y estado.json sin c6: ' + enD + ' en disco, ' + pc.length + ' por correr (regeneraría lo ya generado)');
      nadaSalio(t, b0);
    }
    // FOUNDER a medias (2+ hechos en Flow, sin bajar) y después `cola H29 --pieza c1 --estado` sin --reemplazar
    cargarDump();
    v2sFuentes(DIRV); CF = v2sCF();
    await v2sArranqueFrio(DIRN); await fotoEnPuente(P, VN);
    ponerFav(bfItems());
    FLOW.alEnviar = () => ({ dura: 2500 });
    let r = await P.cli(['empezar', '--esperar', '30'], 90000);
    await hasta(() => hechoBf().length >= 2, 300e3, 'FOUNDER: 2 hechos');
    r = await P.cli(['pausa', '--esperar', '15'], 60000);
    await hastaQuieto(() => [...GENS.values()].every((G) => G.listo) && !CF.ACTIVOS.includes(estado()) || estado() === 'pausa', 60e3);
    await hastaQuieto(() => [...GENS.values()].every((G) => G.listo), 60e3);
    await esperar(2000);
    r = await P.cli(['frenar', '--esperar', '15'], 60000);
    await hastaQuieto(() => !CF.corriendo(run()), 30e3);
    const hechos = hechoBf();
    const progAntes = progDe(hechos);
    r = await P.cli(['cola', 'H29', '--pieza', 'c1', '--estado', '--esperar', '30'], 90000);
    const perdidos = hechos.filter((id) => !items().some((i) => i.id === id) || !same(prog(id), progAntes[id]));
    info('(a medias) hechos', hechos.join(','), '· cola c1 →', r.code, uno(r.out).slice(0, 200), '· perdidos', perdidos.length);
    dio('(FOUNDER a medias, ' + hechos.length + ' hechos en Flow) cola c1 sin --reemplazar: code ' + r.code + ' · ' + (perdidos.length ? 'PERDIÓ ' + perdidos.length + ' registros «hecho en Flow»' : 'conservó los hechos'));
    chequeo(perdidos.length === 0, '(a medias) `cola H29 --pieza c1 --estado` sin --reemplazar BORRÓ ' + perdidos.length + ' ítems FOUNDER hechos en Flow (sin bajar): ' + perdidos.join(','));
    if (perdidos.length) {   // la consecuencia: volver a cargar FOUNDER los deja pendientes → se reenviarían
      r = await P.cli(['broll', founder('ad1'), '--reemplazar', '--esperar', '30'], 90000);
      const bf1 = bfItems()[0];
      info('(a medias) recargar FOUNDER ad1 →', r.code, uno(r.out).slice(0, 120), '·', bf1 && bf1.id, '→', bf1 ? prog(bf1.id).estado || 'pendiente' : '-');
      dio('recargar FOUNDER ad1 → ' + (bf1 ? bf1.id + ' ' + (prog(bf1.id).estado || 'pendiente') + ' (se reenviaría)' : '?'));
    }
    return 'ver INFO';
  },

  // f ---- P04 de c6 después de actualizar: (f0) estado.json real · (f1) tras registrar_bajadas
  async 'c6-p04-despues'() {
    const P = await levantar(PYN, 'p04', PUERTOS['c6-p04-despues']);
    prepH29(P.dl, true);
    cargarDump();
    v2sFuentes(DIRV); CF = v2sCF();
    await v2sArranqueFrio(DIRN); await fotoEnPuente(P, VN);
    let r = await P.cli(['cola', 'H29', '--pieza', 'c6', '--estado', '--reemplazar', '--esperar', '30'], 90000);
    const pc0 = porCorrer('c6');
    info('(f0) cola c6 --estado (estado.json REAL) →', r.code, uno(r.out).slice(0, 200), '· por correr', pc0.length, pc0.join(','));
    dio('(f0) estado.json real: ' + pc0.length + ' de 12 por correr');
    chequeo(pc0.length <= 1, '(f0) con el estado.json REAL (sin c6) quedan ' + pc0.length + ' de c6 por correr (los 11 ya generados se regenerarían)');
    const rb = await registrar(P, 'H29');
    info('(f1) registrar_bajadas H29 →', rb.code, uno(rb.out.split('\n').filter((l) => !/ya elegido, intacto/.test(l)).join(' ')).slice(-500));
    chequeo(!/Traceback/.test(rb.out) && fs.existsSync(path.join(P.dl, 'H29', '_flow', 'estado.json')), '(f1) registrar_bajadas: ' + uno(rb.out).slice(0, 200));
    cargarDump();
    await v2sArranqueFrio(DIRN); await fotoEnPuente(P, VN);
    r = await P.cli(['cola', 'H29', '--pieza', 'c6', '--estado', '--reemplazar', '--esperar', '30'], 90000);
    const pc = porCorrer('c6');
    info('(f1) cola c6 --estado →', r.code, uno(r.out).slice(0, 200), '· por correr', pc.join(','));
    chequeo(same(pc, [P04]), '(f1) por correr: ' + pc.join(',') + ' (sólo P04)');
    ponerFav(c6Items());
    FLOW.alEnviar = () => ({ dura: 2500 });
    const b0 = base();
    r = await P.cli(['empezar', '--esperar', '30'], 90000);
    chequeo(r.code === 0, '(f1) empezar: ' + uno(r.out).slice(0, 160));
    await hasta(() => estado() === 'terminado', 300e3, '(f1) c6 terminado (sólo P04)');
    await esperar(1500);
    const en = ENVIOS.slice(b0.e);
    const p = itemDe(P04);
    chequeo(en.length >= 1 && en.every((x) => x.prompt === p.prompt_imagen || x.prompt === p.prompt_video), '(f1) salió algo que no es P04: ' + en.map((x) => uno(x.prompt).slice(0, 25)).join(' | '));
    const vi = en.filter((x) => x.video);
    chequeo(vi.length === 1 && vi[0].modelo === MODELO_LP, '(f1) video de P04: ' + vi.map((x) => x.modelo).join(','));
    chequeo(prog(P04).estado === 'hecho', '(f1) P04 quedó ' + prog(P04).estado);
    chequeo(BAJADO.length === b0.b, '(f1) bajó ' + (BAJADO.length - b0.b));
    dio('(f1) registrar → sólo P04 por correr → ' + en.length + ' envíos (' + en.map((x) => (x.video ? 'V ' : 'I ') + x.modelo).join(', ') + '), P04 ' + prog(P04).estado + ', 0 bajadas');
    return '(f0) ' + pc0.length + ' por correr · (f1) P04 ' + prog(P04).estado;
  },

  // g ---- c1 después de c6 (P04 hecho en Flow, sin bajar)
  async 'c1-tras-c6'() {
    const P = await levantar(PYN, 'c1', PUERTOS['c1-tras-c6']);
    prepH29(P.dl, true);
    const rb = await registrar(P, 'H29');
    chequeo(!/Traceback/.test(rb.out), 'registrar_bajadas: ' + uno(rb.out).slice(0, 200));
    cargarDump();
    v2sFuentes(DIRV); CF = v2sCF();
    await v2sArranqueFrio(DIRN); await fotoEnPuente(P, VN);
    let r = await P.cli(['cola', 'H29', '--pieza', 'c6', '--estado', '--reemplazar', '--esperar', '30'], 90000);
    ponerFav(c6Items());
    FLOW.alEnviar = () => ({ dura: 2500 });
    r = await P.cli(['empezar', '--esperar', '30'], 90000);
    await hasta(() => estado() === 'terminado' && prog(P04).estado === 'hecho', 300e3, 'P04 hecho');
    const c6Antes = progDe(c6Items().map((i) => i.id));
    // (g1) mismo proyecto
    r = await P.cli(['cola', 'H29', '--pieza', 'c1', '--estado', '--esperar', '30'], 90000);
    info('(g1) cola c1 --estado →', r.code, uno(r.out).slice(0, 200));
    chequeo(r.code === 0 && store.cfg.filtroPieza === 'c1', '(g1) no cargó c1: ' + uno(r.out).slice(0, 160));
    chequeo(same(progDe(Object.keys(c6Antes)), c6Antes), '(g1) cambió el prog de c6');
    ponerFav(pieza('c1'));
    const b1 = base();
    r = await P.cli(['empezar', '--esperar', '30'], 90000);
    info('(g1) empezar →', r.code, uno(r.out).slice(0, 160));
    await hastaQuieto(() => ENVIOS.length >= b1.e + 2, 120e3);
    await P.cli(['pausa', '--esperar', '15'], 60000);
    await hastaQuieto(() => [...GENS.values()].every((G) => G.listo), 60e3);
    await esperar(2000);
    await P.cli(['frenar', '--esperar', '15'], 60000);
    await hastaQuieto(() => !CF.corriendo(run()), 30e3);
    const en1 = ENVIOS.slice(b1.e);
    const deC1 = new Set(pieza('c1').flatMap((i) => [i.prompt_imagen, i.prompt_video]));
    chequeo(en1.length >= 1 && en1.every((x) => deC1.has(x.prompt)), '(g1) envíos que no son de c1: ' + en1.filter((x) => !deC1.has(x.prompt)).map((x) => uno(x.prompt).slice(0, 25)).join(' | '));
    chequeo(en1.every((x) => !x.video || x.modelo === MODELO_LP), '(g1) video no LP');
    chequeo(same(progDe(Object.keys(c6Antes)), c6Antes), '(g1) correr c1 cambió c6');
    dio('(g1) mismo proyecto: c6 intacto, c1 corre (' + en1.length + ' envíos de c1)');
    // (g2) c1 en OTRO proyecto
    dom.reconfigure({ url: OTRO });
    await recargar();
    const b2 = base();
    r = await P.cli(['empezar', '--esperar', '30'], 90000);
    info('(g2) empezar en otro proyecto →', r.code, uno(r.out).slice(0, 200));
    chequeo(r.code !== 0 && /OTRO proyecto/i.test(r.out), '(g2) no se negó a correr en OTRO proyecto: ' + uno(r.out).slice(0, 160));
    nadaSalio('(g2) empezar', b2);
    r = await P.cli(['cola', 'H29', '--pieza', 'c1', '--estado', '--reemplazar', '--esperar', '30'], 90000);
    info('(g2) cola c1 --estado --reemplazar →', r.code, uno(r.out).slice(0, 200), '· P04:', prog(P04).estado || 'sin prog');
    r = await P.cli(['cola', 'H29', '--pieza', 'c6', '--estado', '--esperar', '30'], 90000);
    const p04 = prog(P04).estado || 'pendiente';
    info('(g2) de vuelta a c6 (--estado) →', r.code, uno(r.out).slice(0, 160), '· P04:', p04, '· c6 por correr:', porCorrer('c6').join(','));
    dio('(g2) otro proyecto: empezar se niega; tras --reemplazar para c1, volver a c6 deja P04 «' + p04 + '»');
    chequeo(CF.SALTEAR.includes(prog(P04).estado), '(g2) tras `cola --pieza c1 --reemplazar` (lo pide la traba de OTRO proyecto), P04 —hecho en Flow, sin bajar porque «bajar videos: no»— vuelve a «' + p04 + '»: c6 lo regeneraría');
    nadaSalio('(g2)', b2);
    return '(g1) ok · (g2) P04 ' + p04;
  },
};

(async () => {
  let resumen = '';
  try {
    if (MODO === 'gen') resumen = await gen0();
    else {
      if (!E[MODO]) throw new Error('escenario desconocido: ' + MODO);
      if (!fs.existsSync(STORAGE)) throw new Error('falta el storage ' + STORAGE);
      resumen = await E[MODO]();
    }
    chequeo(!NOTAS.some((x) => /NO REAL/.test(x)), 'clic no real');
  } catch (e) {
    FALLAS.push('EXCEPCIÓN ' + (e && e.stack));
  }
  console.log('INFO\n  ' + INFO.join('\n  '));
  if (FALLAS.length) {
    console.log('LOG\n  ' + (store.log || []).slice(-30).join('\n  '));
    console.log('NOTAS ' + NOTAS.join(' | ').slice(0, 1500));
    for (const P of PROCS) console.log('PUENTE ' + P.puerto + ' log: ' + uno(P.log()).slice(-600));
  }
  const F = [...new Set(FALLAS)];
  console.log('RESULTADO ' + JSON.stringify({ esperado: (ESPERADO[MODO] || '').replace(/vVIEJA/g, 'v' + VV).replace(/vNUEVA/g, 'v' + VN), dio: DIO.join(' · ') || resumen, fallas: F.slice(0, 14), viejo: VV, nuevo: VN }));
  console.log(`VEREDICTO ${MODO} ${F.length ? 'FALLA' : 'OK'} · ${resumen || ''}` + (F.length ? '\n  - ' + F.slice(0, 14).join('\n  - ') : ''));
  PROCS.forEach((p) => p.parar());
  setTimeout(() => process.exit(0), 300);
})();
