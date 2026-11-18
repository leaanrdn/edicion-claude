// arnes_v2s.js — envoltorio SOBRE arnes_v2c.js (que NO se toca) para el ENSAYO DE ACTUALIZACIÓN 0.4.0 → 0.6.1 (T2, 28-10).
// arnes_v2c.js lee la carpeta de la extensión UNA vez (EXT, SELJ, V2J, MANIF, EXT_ID, SRC_COMUN, SRC_CONTENT son `const`)
// y background.js en cada arrancarSW(). Acá se leen esas 7 como `let` (reemplazo de texto al cargar, el archivo queda igual) y se
// agregan: v2sFuentes(dir) · v2sCF() · v2sArranqueFrio(dir) (Chrome cerrado → archivos nuevos → Chrome abre: SW y content NUEVOS,
// storage VIEJO, página redibujada) · v2sProgramarRecarga(dir) (chrome.runtime.reload() en caliente carga `dir`) · v2sProxyPuente()
// (el `fetch` de la extensión del arnés habla con el puente_flow.py REAL de una carpeta, en un puerto 9010-9019).
// Uso: maqueta_v2s.js hace `new Function(...)(fuente() + escenarios_v2s.js)`. NO abre Flow ni ningún navegador.
'use strict';
const fs = require('fs');
const path = require('path');

const LETS = ['EXT', 'SELJ', 'V2J', 'V2_REAL', 'MANIF', 'EXT_ID', 'SRC_COMUN', 'SRC_CONTENT'];

function fuente() {
  let s = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8');
  for (const n of LETS) {
    const re = new RegExp('^const ' + n + ' = ', 'm');
    if (!re.test(s)) throw new Error('arnes_v2s: arnes_v2c.js ya no declara `const ' + n + '` (¿cambió el arnés?)');
    s = s.replace(re, 'let ' + n + ' = ');
  }
  return s + '\n' + EXTRAS + '\n';
}

const EXTRAS = String.raw`
// ================= arnes_v2s: extras (28-10) =================
const V2S = { siguiente: null, proxy: null, puertoProxy: 0 };
// Lee los 3 fuentes + manifest + selectores de dir (mismos parches de tiempo que arnes_v2c.js, líneas 41-50)
function v2sFuentes(dir) {
  EXT = path.resolve(dir) + path.sep;
  SELJ = JSON.parse(fs.readFileSync(EXT + 'selectores.json', 'utf8'));
  Object.assign(SELJ.tiempos, { poll_s: 1, pausa_entre_descargas_s: [0, 0], pausa_accion_s: [0, 0], pausa_entre_envios_s: [0, 0], timeout_imagen_s: 60, timeout_video_s: 60, timeout_selector_s: 6 });
  SELJ.ext.espera_arranque_s = 10;
  // (0.7.1 parte B) ídem arnes_v2c.js:57: los grupos viejos con video ×3 y sin la recarga ?hl=es (al releer los selectores de
  // dir se perdía, y gf-reintentar-cerrando[-lento] recargaba por hl en plena prueba)
  Object.assign(SELJ.ext, { variantes_video: 3, forzar_hl: false });
  V2J = JSON.parse(fs.readFileSync(EXT + 'selectores-v2.json', 'utf8'));
  V2_REAL = clone(V2J);
  Object.assign(V2J, { llegada_estable_ms: 150, llegada_parcial_s: 3, eleccion_aviso_s: 1, tarjeta_rara_s: 3, puente: { url: 'http://127.0.0.1:1', reintento_s: 999, tick_s: 1, empuje_s: 0.3 } });
  parchesV2J(V2J);   // (cierre T3) los de T2 / T3 de arnes_v2c.js: sin esto el límite iba por el BLOQUEO con las esperas reales
  MANIF = JSON.parse(fs.readFileSync(EXT + 'manifest.json', 'utf8'));
  EXT_ID = crypto.createHash('sha256').update(Buffer.from(MANIF.key, 'base64')).digest('hex').slice(0, 32).replace(/./g, (c) => String.fromCharCode(97 + parseInt(c, 16)));
  SRC_COMUN = fs.readFileSync(EXT + 'comun.js', 'utf8');
  SRC_CONTENT = fs.readFileSync(EXT + 'content.js', 'utf8');
  return MANIF.version;
}
// el comun.js de EXT como módulo FRESCO (el arnés lo usa del lado del escenario: CF.cargarPegado(S, …))
function v2sCF() {
  const f = EXT + 'comun.js';
  delete require.cache[require.resolve(f)];
  return require(f);
}
// ARRANQUE EN FRÍO: Chrome estaba cerrado (SW y content muertos, storage queda), se copiaron los archivos de dir, Chrome abre.
async function v2sArranqueFrio(dir) {
  const C = SW.actual;
  if (C && !C.muerta) { C.muerta = true; CTXS.delete(C); for (const p of [...C.pend]) p.fin(undefined, MSG_PERDIDO); }
  const I = INST.actual;
  if (I && !I.muerta) { I.muerta = true; CTXS.delete(I); }
  if (!INST.actual) INST.actual = { muerta: true, onMsg: [] };   // primera vez en este proceso: recargar() espera una instancia anterior
  const v = v2sFuentes(dir);
  CF = v2sCF();
  NOTAS.push(seg() + ' ARRANQUE EN FRÍO v' + v);
  arrancarSW();
  await recargar();   // pestaña abierta de cero: grilla redibujada + content script NUEVO (con SRC_* nuevos)
  return v;
}
// RECARGA EN CALIENTE: el próximo chrome.runtime.reload() de la extensión que corre carga los archivos de dir
function v2sProgramarRecarga(dir) { V2S.siguiente = dir; }
const v2sRecExtOrig = recargarExtension;
recargarExtension = function () {   // (declaración de función de arnes_v2c.js: en modo sloppy se puede reasignar; runtime.reload() la resuelve por nombre al llamar)
  if (V2S.siguiente) { v2sFuentes(V2S.siguiente); CF = v2sCF(); V2S.siguiente = null; }
  return v2sRecExtOrig();
};

// ---- el puente REAL (puente_flow.py de una carpeta) en un puerto 9010-9019, con CASA y Downloads propios
const http = require('http');
const { spawn, execFile: execFileV2s } = require('child_process');
function v2sPuenteProc(pyDir, puerto, casa, downloads) {
  const py = 'C:/Program Files/Python312/python.exe';
  const env = { ...process.env, COLA_FLOW_PUERTO: String(puerto), COLA_FLOW_HOME: casa, COLA_FLOW_DOWNLOADS: downloads, COLA_FLOW_VENCE_S: '20', PYTHONUTF8: '1' };
  const script = path.join(pyDir, 'puente_flow.py');
  const srv = spawn(py, ['-I', '-X', 'utf8', script, 'servidor'], { env, windowsHide: true, stdio: ['ignore', 'pipe', 'pipe'] });
  let log = '';
  srv.stdout.on('data', (d) => { log += d; }); srv.stderr.on('data', (d) => { log += d; });
  process.on('exit', () => { try { srv.kill(); } catch (e) { /* ya salió */ } });
  const cli = (args, ms) => new Promise((ok) => execFileV2s(py, ['-I', '-X', 'utf8', script, ...args], { env, windowsHide: true, timeout: ms || 90000, maxBuffer: 20e6 },
    (e, so, se) => ok({ code: e ? (typeof e.code === 'number' ? e.code : 1) : 0, out: String(so) + String(se) })));
  return { srv, cli, env, log: () => log, parar: () => { try { srv.kill(); } catch (e) { /* nada */ } } };
}
// FLOW.alFetch → HTTP real al puente (Origin = el de la extensión, como Chrome). Devuelve una Promesa (fetchFalso la aplana).
function v2sProxyPuente(puerto) {
  V2S.puertoProxy = puerto;
  FLOW.alFetch = (ruta, body, opts) => new Promise((ok, no) => {
    if (!/^\/api\//.test(ruta)) return ok(null);
    const datos = body ? JSON.stringify(body) : null;
    const rq = http.request({ host: '127.0.0.1', port: puerto, path: ruta, method: (opts && opts.method) || 'GET', headers: { ...((opts && opts.headers) || {}), Origin: 'chrome-extension://' + EXT_ID, ...(datos ? { 'Content-Type': 'application/json', 'Content-Length': Buffer.byteLength(datos) } : {}) } }, (rs) => {
      let t = '';
      rs.on('data', (d) => { t += d; });
      rs.on('end', () => ok({ ok: rs.statusCode < 400, status: rs.statusCode, json: async () => JSON.parse(t || 'null'), text: async () => t }));
    });
    rq.on('error', no);
    if (opts && opts.signal) opts.signal.addEventListener('abort', () => { rq.destroy(new Error('abort')); });
    if (datos) rq.write(datos);
    rq.end();
  });
}
`;

module.exports = { fuente };
