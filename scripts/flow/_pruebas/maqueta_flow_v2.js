// Maqueta v2 (26-10): Flow FALSO (DOM medido) + chrome.* falso + el PUENTE real (python) → corre comun.js,
// background.js y content.js de la v2 de punta a punta con VARIOS envíos a la vez, y verifica con la VERDAD de la
// maqueta que cada archivo bajado sea de SU envío. NO abre Flow ni ningún navegador.
//   node scripts/flow/_pruebas/maqueta_flow_v2.js todos | <modo>
// modos: paralelo (puente + CLI: B-ROLL + UGC con foto subida, a la vez 3) · cola (cola de tanda: madre → a-roll) ·
//   abajo (tarjetas nuevas al FINAL de la grilla) · rehace (Flow rehace cada celda al terminar; hay «Reutilizar
//   petición») · rehace-prompt (el prompt está en la tarjeta) · rehace-sin (sin nada: tiene que FRENAR, nunca
//   adivinar) · costo (la IMAGEN cobra 10: frena; 0.7.1 parte B: antes era el video LP, que hoy sale si el saldo alcanza)
//   · error (Flow falla una imagen: frena)
// (0.7.0) COLA_FLOW_DOM=0311 → la MISMA Flow falsa pero en es-419 (los nombres del 03-11; variante_flow.js). Sin la variable,
//   la de siempre (es), igual byte a byte. Modos nuevos (corren en los dos idiomas): sin-modelo (la cuenta no tiene «Lower
//   Priority»: pausa con los que sí hay) · sin-4s (el modelo no ofrece «4 s»: pausa) · descarga-alta (sin «720p» ni «Tamaño
//   original»: la más alta, sin costo) · descarga-nada (ninguna calidad sirve: pausa con lo que vio) · iniciar (botonInicio:
//   jamás «Iniciar generación» ni la casita)
// (0.7.1 parte B) la página trae la CUENTA (V.cuenta: «Cuenta de Google: … (leannnroldan@gmail.com)» + su panel, saldo 1000) y
//   los costos de V.costoDe (Omni según resolución y duración, Lite 10, Fast 20). Las pruebas viejas siguen ×3 y sin recargar con
//   ?hl=es (SELJ.ext.variantes_video = 3 · forzar_hl = false: su tabs.update no navega). Cambiados A PROPÓSITO (el modelo más
//   barato que cumple, regla 03-11): sin-modelo MANDA con el más barato (es: Veo 3.1 - Lite 10 · es-419: Omni 1.1 Flash 360p) y
//   sin-4s en es-419 manda el b-roll con Omni 360p 4 s (en es, ningún modelo tiene 4 s: pausa «Ninguna opción de video cumple…»)
// (0.7.2.16, Leandro 12-11 «siempre veo ilimitado (Lite Low Priority)») video_solo_lp (el default): el video sale SÓLO con el LP →
//   sin-modelo y sin-4s terminan en PAUSA «Sólo Veo 3.1 - Lite [Lower Priority] (regla de Leandro 12-11): …» en los dos idiomas,
//   con CERO videos en otro modelo. El más barato de 0.7.1 (cuentas gratis, video_solo_lp false) se prueba en rev_v2c
// (0.7.2.16) la revisión del prompt ESPERA a que la caja lo tenga entero (tope tiempos.timeout_prompt_s; acá 10 s). Modos nuevos:
//   caja-lenta (llega de a tercios en ~3 s: sale ENTERO; antes, 400 ms y una mirada = error) · caja-trunca (queda a medias: 0 envíos
//   y, al 2.º igual, PAUSA «El prompt no quedó bien escrito»). El execCommand falso, como el navegador (selectAll → reemplaza; si no, agrega)
// (13-11) caja-error: el ENGANCHE ponerPromptEnCaja (la parte de Leandro) cambiado SÓLO en la copia que se evalúa por uno que tira
//   un Error (gancho.js, misma cantidad de renglones): ítem a error, 0 envíos y, al 2.º igual, PAUSA con ese error; la corrida no se cae
// (0.7.2.19, Leandro 15-11) a-roll SIEMPRE en Vídeo · «Ingredientes» (su `iniciar` = chip en la caja, «Inicio» vacío); b-roll y pizarra
//   (omni) en «Fotogramas». Chequeo R1 en los 7 modos cola-v2*; cola-v2-inicio suma una pizarra para la puerta «Inicio» por nombre exacto
'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const vm = require('vm');
const http = require('http');
const crypto = require('crypto');
const { execFile, spawn } = require('child_process');
const { JSDOM } = require('C:/Users/user/Downloads/EdicionClaude/hyperframes/node_modules/.bun/jsdom@29.1.1/node_modules/jsdom');
const V = require('./variante_flow.js');   // (0.7.0) es / es-419 según COLA_FLOW_DOM
const L = V.L;
const EXT = path.join(__dirname, '..', 'extension-v2') + path.sep;
const PUENTE = path.join(__dirname, '..', 'puente_flow.py');
const MODO = process.argv[2] || 'paralelo';
const MODOS = ['paralelo', 'cola', 'abajo', 'rehace', 'rehace-prompt', 'rehace-sin', 'costo', 'error', 'cola-en-flow', 'sin-modelo', 'sin-4s', 'descarga-alta', 'descarga-nada', 'iniciar', 'descarga-360', 'descarga-mejorada', 'caja-lenta', 'caja-trunca', 'caja-error', 'cuenta-fuera', 'panel-abierto', 'cola-v2', 'cola-v2-falta', 'cola-v2-inicio', 'cola-v2-caja', 'cola-v2-419', 'cola-v2-angosto', 'cola-v2-tarjeta', 'cola-v2-mano', 'cola-v2-ren', 'descarga-1080-cobra', 'descarga-1080-gris', 'descarga-1080-lenta', 'descarga-sin-1080', 'cola-v2-omni1080', 'cola-v2-omni1080-caro', 'cola-v2-omni-lon', 'cola-v2-omni-madre', 'cola-v2-modelo-no'];   // (23-11, FORMATOS-13) cola-v2-omni-lon: Omni Ingredientes 11 s con `ingredientes` y la «Longitud» cuyo value no es lo que dice   // (0.7.2.26, Leandro 22-11 18:15) cola-v2-omni1080: la pizarra Omni con su 1080p «· 2» → BAJA (autorizado) · -caro: «· 3» → pausa   // (0.7.2.25, Leandro 22-11 «1080p y no 720») descarga-1080-*: la 1080p que cobra / gris → pausa · la que tarda (Flow la reescala) → se espera · descarga-sin-1080: con descarga_video_sin_preferida = original, el original + ⚠   // (0.7.2.20) cola-v2-mano: la mano + el puente (deadlock 15-11) · cola-v2-ren: el ✓ no guarda y el renombre sube la tarjeta   // (14-11) cola-v2-419/-angosto/-tarjeta: las 3 puertas al «sin sonido» · (0.7.2.18, captura 13-11) cola-v2-inicio: «Inicio» por su nombre EXACTO (la búsqueda es por pedazo) · (13-11 23:10) cola-v2-caja: la memoria de la caja
// (0.7.2.18) cola-v2 (la cola del doc: adjuntos por nombre, renombrar, Iniciar, ×2/×1, pizarra Omni, sin sonido, ritmo, nombres de bajada) y cola-v2-falta (el adjunto que no está: mano, sin subir) · (0.7.2.17) cuenta-fuera (A1) y panel-abierto (A4) · (0.6.1 v2q) cola-en-flow: «bajar videos» apagado (0.7.1: a mano; viene prendido) · (0.7.0) los 5 del final · (0.7.2.16) caja-lenta y caja-trunca: la revisión del prompt

if (MODO === 'todos') {
  (async () => {
    let malos = 0;
    for (const m of MODOS) {
      const t0 = Date.now();
      const out = await new Promise((res) => execFile(process.execPath, [__filename, m], { windowsHide: true, timeout: 240e3, maxBuffer: 20e6 }, (e, so, se) => res(String(so) + String(se))));
      const v = (out.match(/^VEREDICTO .*$/m) || ['VEREDICTO ' + m + ' FALLA (sin veredicto)\n' + out.slice(-1500)])[0];
      if (!/ OK/.test(v)) malos++;
      // (27-10 v2p) con FALLA, también sus renglones «  - …» (antes se perdían: el log de la suite no decía el motivo)
      const det = / OK/.test(v) ? '' : (out.match(/^ {2}- .*$/gm) || []).slice(0, 12).join('\n');
      console.log(v + ` (${((Date.now() - t0) / 1000).toFixed(0)} s)` + (det ? '\n' + det : ''));
    }
    process.exit(malos ? 1 : 0);
  })();
  return;
}

const REHACE = MODO.startsWith('rehace');
const REUT = MODO === 'rehace' || MODO === 'paralelo';
const CORTOS = ['error', 'costo', 'sin-modelo', 'sin-4s', 'descarga-alta', 'descarga-nada', 'descarga-360', 'descarga-mejorada', 'caja-lenta', 'cuenta-fuera', 'panel-abierto', 'descarga-1080-cobra', 'descarga-1080-gris', 'descarga-1080-lenta', 'descarga-sin-1080'];   // (0.7.0) un b-roll + un UGC
const PAUSA = ['descarga-nada', 'sin-modelo', 'caja-trunca', 'caja-error', 'cuenta-fuera', 'descarga-1080-cobra', 'descarga-1080-gris', 'descarga-360', 'descarga-mejorada', 'cola-v2-omni1080-caro', 'cola-v2-modelo-no'].includes(MODO);   // (0.7.2.25) sin 1080p sin costo = pausa   // (0.7.2.17 A5: b-roll 8 s, Leandro/procedimiento 10-11) sin-4s ya no pausa: TERMINA   // (0.7.0) terminan en PAUSA (a propósito) · (0.7.2.16) sin-modelo y sin-4s, en los dos idiomas: sólo el LP · caja-trunca (con los 3 b-roll: con 2 ítems la lista TERMINA tras la pausa)
const V2C = MODO.startsWith('cola-v2');   // (0.7.2.18) la cola armada desde el doc (cola.py --doc)
const FALTA = MODO === 'cola-v2-falta';
// (0.7.2.20, deadlock real 15-11 esp11-CASA: la corrida pidió la mano, el puente mandó `alternar esp11-CASA` y después `pausa`/`seguir`
// y todo quedó «en_cola» para siempre) cola-v2-mano: la mano por el adjunto que no está (como cola-v2-falta) y, con el PUENTE de verdad
// (como paralelo), `alternar` de OTRO ítem (espera al loop: contesta igual), `alternar` del ítem de la mano (la resuelve ya) y `pausa`
const MANO_PU = MODO === 'cola-v2-mano';
// (0.7.2.20, real 15-11 esp11 HABITACION) cola-v2-ren: en «Cambiar nombre» el ✓ NO guarda (sólo el Enter) y el renombre SUBE la
// tarjeta arriba de la grilla REUSANDO los nodos: el nodo de antes sigue conectado y muestra OTRA imagen (la de arriba)
const REN = MODO === 'cola-v2-ren';
const OMNI1080 = MODO.startsWith('cola-v2-omni1080');   // (0.7.2.26) la cola de cola-v2-inicio (a-roll LP ×2 + pizarra Omni ×1); el menú de la pizarra cobra la 1080p
const INI = MODO === 'cola-v2-inicio';
// (23-11, FORMATOS-13 real: pedido 11 s, el botón «Vídeo · 720p · 14 s · x1», el mp4 de 14 s; ffprobe: TODOS los Omni salieron +3 s)
// cola-v2-omni-lon: la «Longitud» de Omni dice (el «N s» de al lado y el botón cerrado) value + 3: lo que vale es lo que DICE. Y el
// ítem como el de la cola hecha a mano: modo «Ingredientes» (regla H77) e `ingredientes` en vez de `adjuntos`
const LON = MODO === 'cola-v2-omni-lon';
// (23-11, CHIARA ch-B1..B10 en vivo, 2 veces) cola-v2-omni-madre: la cola de armar_cola.py (Chiara): la madre (hoja de personajes)
// con `ren` y `modelo_imagen` «Nano Banana 2 Lite» (ni el del botón ni el default: si sale con él es porque se aplicó) y el Omni
// «Ingredientes» con depende_de = [madre], SIN `iniciar` e `ingredientes` = [el ren de la madre]. Antes: la madre entraba como «la
// imagen de la pieza» y otra vez como adjunto → «No encuentro «… MADRE FAMILIA»… agregalo vos»; y el modelo de la imagen salía con
// el default (CF.CAMPOS tiraba `modelo_imagen` al cargar la cola). cola-v2-modelo-no: el `modelo_imagen` que el menú NO ofrece →
// PAUSA con el aviso (nunca otro modelo en silencio), 0 imágenes enviadas
const OMADRE = MODO === 'cola-v2-omni-madre';
const MNO = MODO === 'cola-v2-modelo-no';
const LON_OFF = LON ? 3 : 0;   // (captura 13-11) un a-roll con «Iniciar» = un recurso del proyecto que no es de esta cola
// (Leandro 13-11 23:10 «que la extensión tenga conciencia de la configuración de la caja de prompt … no cambia a menos que vos lo
// cambies») cola-v2-caja: cuántas veces se ABRE el panel de ajustes por envío. Como la Flow real (captura 23:15): el costo vive DENTRO
// del panel y el botón cerrado resume la caja («Vídeo · 720p · 8 s · ▯ · x1»). 2 imágenes + 4 a-roll (el 4.º ×2), una recarga (F5:
// otra instancia del content script), 1 a-roll, un cambio A MANO de la duración (8 s → 6 s, sólo el botón lo dice) y otro a-roll
const CAJA_M = MODO === 'cola-v2-caja';
// (14-11, H76 c2-B12 real: «⚠ No veo el ⚙ «Ajustes»» y el b-roll volvió a fallar sin audio) la puerta al «sin sonido» según el Flow:
// cola-v2: ⚙ «Ajustes» · «Interruptor de Proporcionar vídeos silenciosos» (es, captura 13-11) · cola-v2-419: ⚙ «Configuración» ·
// «Botón de activación de Generar videos sin sonido» (es-419, MEDIDO con Claude in Chrome el 14-11) · cola-v2-tarjeta: sin ⚙ y el ⋮ de
// arriba SIN él (MEDIDO el 14-11, ancho y angosto): la única puerta es el link «configuración» de la tarjeta del error de audio
// (captura 01:09); el interruptor viene APAGADO (como en Flow real el 14-11) · cola-v2-angosto: Brave ANGOSTO como el REAL de las
// 01:34 del 14-11 (registro): sin ⚙, el ⋮ de arriba con lo que trae de verdad (sin «Ajustes») y la tarjeta del error SIN link (la
// extensión no lo encontró; SIN MEDIR por qué) → la mano. Leandro AGRANDA Brave (aparece el ⚙) y toca Seguir SIN tocar el interruptor
// (01:36: la extensión lo dio por PRENDIDO y el b-roll salió con sonido). Fase 2: otra vez angosto, F5 y un a-roll: el interruptor
// quedó PRENDIDO de la corrida anterior → la mano (nunca un a-roll mudo)
const CFG419 = MODO === 'cola-v2-419';
const ANGOSTO = MODO === 'cola-v2-angosto';
const TARJ = MODO === 'cola-v2-tarjeta';
const SW_PRE = CFG419 ? 'Botón de activación de ' : 'Interruptor de ';
const SW_TXT = CFG419 ? 'Generar videos sin sonido' : 'Proporcionar vídeos silenciosos';
const SWS = (CFG419 ? ['Activar sonido al colocar el cursor sobre un elemento|true', SW_TXT + '|true', 'Mostrar detalles del mosaico|false', 'Borrar la instrucción al enviar|false']
  : ['Sonido al colocar el cursor sobre un elemento|true', SW_TXT + '|' + (TARJ || ANGOSTO ? 'false' : 'true'), 'Mostrar detalles del recuadro|false', 'Borrar petición al enviar|false']);
const AVISO_TARDE = +process.env.COLA_FLOW_AVISO_TARDE_MS || 0;   // (28-10 F0) para REPRODUCIR la carrera: el aviso llega N ms después (como bajo carga: content.js avisa tras log(fin) + manifiestosCorrida y bg() va al SW)
const PUERTO = +process.env.COLA_FLOW_MAQUETA_PUERTO || 8799;   // copias corriendo a la vez: otro puerto por copia
const TMP = fs.mkdtempSync(path.join(os.tmpdir(), 'colaflow-maq-'));
const DESCARGAS = path.join(TMP, 'Downloads');
const CASA = path.join(TMP, 'casa');
const clone = (v) => (v === undefined ? undefined : JSON.parse(JSON.stringify(v)));
const esperar = (ms) => new Promise((r) => setTimeout(r, ms));
let semilla = 7;
const azar = () => { semilla = (semilla * 1103515245 + 12345) % 2147483648; return semilla / 2147483648; };

// ---------------- configuración de prueba (rápida)
const SELJ = JSON.parse(fs.readFileSync(EXT + 'selectores.json', 'utf8'));
Object.assign(SELJ.tiempos, { poll_s: 1, pausa_entre_descargas_s: [0, 0], pausa_accion_s: [0, 0], pausa_entre_envios_s: [0, 0], timeout_imagen_s: 60, timeout_video_s: 60, timeout_prompt_s: 10 });
SELJ.ext.espera_arranque_s = 10;
Object.assign(SELJ.ext, { variantes_video: 3, forzar_hl: false });   // (0.7.1 parte B) las pruebas viejas: video ×3 y sin la recarga ?hl=es
const V2J = JSON.parse(fs.readFileSync(EXT + 'selectores-v2.json', 'utf8'));
Object.assign(V2J, { llegada_estable_ms: 150, llegada_parcial_s: 3, eleccion_aviso_s: 1, puente: { url: 'http://127.0.0.1:' + PUERTO, reintento_s: 1, tick_s: 1, empuje_s: 0.3 } });
if (V2C) {   // (0.7.2.18) video ×1 por defecto (como viene); el ritmo con pausa cada 3 videos de 1 s; el fallo pasajero se reintenta al segundo
  SELJ.ext.variantes_video = 1;
  Object.assign(V2J, { ritmo_video: { ...V2J.ritmo_video, pausa_cada: 3, pausa_s: [1, 1] }, pasajero_esperas_s: [1, 1, 1] });
}
const MANIF = JSON.parse(fs.readFileSync(EXT + 'manifest.json', 'utf8'));
const EXT_ID = crypto.createHash('sha256').update(Buffer.from(MANIF.key, 'base64')).digest('hex').slice(0, 32).replace(/./g, (c) => String.fromCharCode(97 + parseInt(c, 16)));

// ---------------- chrome falso
const store = {};
const chLs = [];
const storage = { local: {
  async get(k) { const ks = k == null ? Object.keys(store) : [].concat(k); const o = {}; ks.forEach((x) => { if (x in store) o[x] = clone(store[x]); }); return o; },
  async set(o) { const ch = {}; for (const [k, v] of Object.entries(o)) { ch[k] = { oldValue: store[k], newValue: clone(v) }; store[k] = clone(v); } chLs.forEach((f) => setTimeout(() => f(ch, 'local'), 0)); },
  async remove(k) { const ch = {}; for (const x of [].concat(k)) { ch[x] = { oldValue: store[x] }; delete store[x]; } chLs.forEach((f) => setTimeout(() => f(ch, 'local'), 0)); },
} };
const ev = () => { const ls = []; return { addListener: (f) => ls.push(f), ls }; };
const bgMsg = ev(), ctMsg = ev(), detEv = ev(), detNombre = ev(), dlCambio = ev(), alarmas = ev(), notifClic = ev();
const descargas = [];
const BAJADO = [];        // {final, verdad}
const AVISOS = [];        // notificaciones
const BADGE = [];         // textos del ícono (en orden, sin repetir seguidos)
const TITULO = { v: '' };
let dlId = 0;
function bajar(item) {
  item.id = ++dlId;
  descargas.push(item);
  const fin = (s) => {
    const rel = ((s && s.filename) || item.filename).replace(/\\/g, '/');
    item.filename = 'C:\\Users\\user\\Downloads\\' + rel.replace(/\//g, '\\');
    if (item.url && item.url.startsWith('data:')) {
      const dst = path.join(DESCARGAS, rel);
      fs.mkdirSync(path.dirname(dst), { recursive: true });
      fs.writeFileSync(dst, decodeURIComponent(item.url.slice(item.url.indexOf(',') + 1)));
    } else BAJADO.push({ final: rel, verdad: item.__verdad });
    setTimeout(() => dlCambio.ls.forEach((f) => f({ id: item.id, state: { current: 'complete' } })), 30);
  };
  if (!detNombre.ls.length) { fin(); return item.id; }
  let r = false;
  const sug = (s) => { if (!r) { r = true; fin(s); } };
  const ret = detNombre.ls[0](item, sug);
  if (ret !== true && !r) sug();
  return item.id;
}
function fetchFalso(url, o = {}) {
  if (String(url).startsWith('ext://')) {
    const f = String(url).slice(6);
    const data = f === 'selectores.json' ? SELJ : f === 'selectores-v2.json' ? V2J : null;
    return Promise.resolve({ ok: !!data, status: data ? 200 : 404, json: async () => clone(data), text: async () => JSON.stringify(data) });
  }
  return new Promise((res, rej) => {   // la extensión → el puente real (con el Origin que pone Chrome)
    const u = new URL(url);
    const req = http.request({ host: u.hostname, port: u.port, path: u.pathname, method: o.method || 'GET', headers: { ...(o.headers || {}), Origin: 'chrome-extension://' + EXT_ID } }, (r) => {
      let b = '';
      r.setEncoding('utf8');
      r.on('data', (c) => (b += c));
      r.on('end', () => res({ ok: r.statusCode < 300, status: r.statusCode, text: async () => b, json: async () => JSON.parse(b) }));
    });
    req.on('error', rej);
    if (o.signal) o.signal.addEventListener('abort', () => req.destroy(new Error('abort')));
    if (o.body) req.setHeader('Content-Length', Buffer.byteLength(o.body));   // como Chrome con un cuerpo de texto
    if (o.body) req.write(o.body);
    req.end();
  });
}
let win;
function chromeDe(ctx) {
  return {
    storage: { local: storage.local, onChanged: { addListener: (f) => chLs.push(f) } },
    runtime: {
      id: EXT_ID, lastError: undefined, getManifest: () => ({ version: MANIF.version }), getURL: (p) => 'ext://' + p,
      onInstalled: ev(), onStartup: ev(), onMessage: ctx === 'bg' ? bgMsg : ctMsg,
      sendMessage(msg, cb) {   // content (o panel) → service worker
        let done = false;
        const resp = (r) => { if (!done) { done = true; setTimeout(() => cb && cb(r), 0); } };
        const ret = bgMsg.ls[0](msg, ctx === 'panel' ? {} : { tab: { id: 7 } }, resp);
        if (ret !== true && !done) resp(undefined);
      },
    },
    tabs: {
      async sendMessage(tab, msg) { return new Promise((res) => { const ret = ctMsg.ls[0](msg, {}, res); if (ret !== true) res(undefined); }); },
      async get(id) { return { id, windowId: 1, active: true }; },
      async query() { return [{ id: 7, windowId: 1, active: true, url: V.url('https://flow.google.com/project/x') }]; },
      async update() {},
    },
    windows: { async update() {} },
    action: { async setBadgeText(o) { if (BADGE[BADGE.length - 1] !== o.text) BADGE.push(o.text); }, async setBadgeBackgroundColor() {}, async setTitle(o) { TITULO.v = o.title; } },
    sidePanel: { setPanelBehavior: async () => {} },
    alarms: { get: async () => null, create: () => {}, onAlarm: alarmas },
    notifications: { create: async (id, o) => { if (AVISO_TARDE) await esperar(AVISO_TARDE); AVISOS.push({ id, ...o }); return id; }, clear: async () => true, onClicked: notifClic },
    debugger: {
      onDetach: detEv, async attach() {}, async detach() {},
      async sendCommand(t, m, p) {
        const d = win.document;
        if (m === 'Input.dispatchKeyEvent') {   // (0.7.2.18) el Enter real (bg «tecla»), al foco: copiado de rev_v2c/arnes_v2c.js teclaCdp
          if (p.type === 'char') return;
          const ek = new win.KeyboardEvent(p.type === 'keyUp' ? 'keyup' : 'keydown', { key: p.key, code: p.code, keyCode: p.windowsVirtualKeyCode, bubbles: true, cancelable: true });
          ek.__cdp = true;
          (d.activeElement || d.body).dispatchEvent(ek);
          return;
        }
        const el = d.elementFromPoint(p.x, p.y) || d.body;
        const mk = (type) => { const e = new win.MouseEvent(type, { bubbles: true, cancelable: true, clientX: p.x, clientY: p.y }); e.__cdp = true; el.dispatchEvent(e); };
        if (p.type === 'mouseMoved') mk('mousemove');
        if (p.type === 'mousePressed') mk('mousedown');
        if (p.type === 'mouseReleased') { mk('mouseup'); mk('click'); }
      },
    },
    downloads: {
      onDeterminingFilename: detNombre, onChanged: dlCambio,
      async search(q) { if (q.id) return descargas.filter((d) => d.id === q.id); const re = new RegExp(q.filenameRegex); return descargas.filter((d) => re.test(d.filename)); },
      async download(o) { return bajar({ url: o.url, filename: o.filename, byExtensionId: EXT_ID, mime: 'application/json' }); },
    },
  };
}
// (13-11) cola-v2-caja: el content script en su INSTANCIA (copia de maqueta_cortes_v2.js nuevaInstancia/recargar). La recarga (F5)
// la mata: runtime.id se va (su revisaHuerfano → morir()), sus oyentes de storage y de mensajes salen y su storage ya no contesta
const INST = { n: 0, actual: null };
function nuevaInstancia(src) {
  const base = chromeDe('ct');
  const I = { muerta: false, ls: [], msg: [] };
  const nunca = () => new Promise(() => {});
  const rt = { ...base.runtime, id: EXT_ID, onMessage: { addListener: (f) => { I.msg.push(f); ctMsg.ls.push(f); } },
    sendMessage(msg, cb) { if (I.muerta) throw new Error('Extension context invalidated.'); return base.runtime.sendMessage(msg, cb); } };
  const local = { get: (k) => (I.muerta ? nunca() : storage.local.get(k)), set: (o) => (I.muerta ? nunca() : storage.local.set(o)), remove: (k) => (I.muerta ? nunca() : storage.local.remove(k)) };
  I.chrome = { ...base, storage: { local, onChanged: { addListener: (f) => { I.ls.push(f); chLs.push(f); } } }, runtime: rt };
  const sacar = (arr, f) => { const i = arr.indexOf(f); if (i >= 0) arr.splice(i, 1); };
  I.matar = () => { I.muerta = true; rt.id = undefined; I.ls.forEach((f) => sacar(chLs, f)); I.msg.forEach((f) => sacar(ctMsg.ls, f)); };
  W.__chromeInst = I.chrome;
  W.eval('(function (chrome) {\n' + src + '\n})(window.__chromeInst);');
  INST.n++;
  INST.actual = I;
  return I;
}

// ---------------- service worker
const bgCtx = { chrome: chromeDe('bg'), console, setTimeout, clearTimeout, setInterval, clearInterval, URL, AbortController, fetch: fetchFalso };
bgCtx.self = bgCtx;
bgCtx.importScripts = (f) => vm.runInContext(fs.readFileSync(EXT + f, 'utf8'), bgCtx);
vm.createContext(bgCtx);
vm.runInContext(fs.readFileSync(EXT + 'background.js', 'utf8'), bgCtx);

// ---------------- la página de Flow
const dom = new JSDOM(V.html(`<!doctype html><html><body>
<button aria-label="Activador de ajustes">tune</button>
<div id="aj" hidden>
 <div role="radio" g="m" aria-checked="true">image Imagen</div><div role="radio" g="m" aria-checked="false">videocam Vídeo</div>
 <div role="radio" g="f" aria-checked="false">crop_free Fotogramas</div><div role="radio" g="f" aria-checked="true">chrome_extension Ingredientes</div>
 <div role="radio" g="r" aria-checked="false">crop_16_9 16:9</div><div role="radio" g="r" aria-checked="false">crop_9_16 9:16</div>
 <div role="radio" g="d" aria-checked="false">4 s</div><div role="radio" g="d" aria-checked="false">6 s</div><div role="radio" g="d" aria-checked="true">8 s</div>
 <div role="radio" g="x" aria-checked="false">x1</div><div role="radio" g="x" aria-checked="false">x3</div>${V2C ? '<div role="radio" g="x" aria-checked="false">x2</div>' : ''}
 ${V2C ? '<div class="om" role="radio" g="p" aria-checked="false" hidden>360p info</div><div class="om" role="radio" g="p" aria-checked="true" hidden>720p</div><div class="om" hidden><input type="range" aria-label="Longitud" min="4" max="15" step="1" value="' + (LON ? 10 : 8) + '"><span id="lon">' + (LON ? 10 + LON_OFF : 8) + ' s</span></div>' : ''}
 <button aria-label="Seleccionar familia de modelos">Nano Banana Pro</button>
 ${CAJA_M ? '<div id="costo">La generación consumirá 0 puntos</div>' : ''}
</div>${V2C ? `${ANGOSTO || TARJ ? '<button aria-label="Más opciones" id="masTop">more_vert</button><div id="mtop" role="menu" hidden></div>' : `<button aria-label="${CFG419 ? 'Configuración' : 'Ajustes'}">settings</button>`}<div id="cfgp" hidden>${SWS.map((s) => s.split('|')).map(([t, v]) => `<button role="switch" aria-label="${SW_PRE}${t}" aria-checked="${v}">${t}</button>`).join('')}</div>` : ''}
<div id="mm" role="menu" hidden></div>
<div id="mt" role="menu" hidden></div>
<main id="grilla">
 <div class="tile"><img data-media-id="prod1" src="https://flow.google.com/asb/prod1=s512" alt="productoMentra"><button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button></div>
 <div class="tile"><img data-media-id="suj0" src="https://flow.google.com/asb/suj0=s512" alt="sujeto"><button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button></div>
 <div class="tile"><flow-video-tile><video src="https://flow.google.com/asb/viejo=s512"></video></flow-video-tile><button aria-label="Marcar como favorito">favorite_border</button><button aria-label="Más opciones">more</button></div>
</main>
<div id="composer">
 <div id="chips"></div>
 <button id="inicio">Inicio</button>
 <button aria-label="Añadir ingredientes a ventana para peticiones">add</button>
 <div class="ProseMirror" contenteditable="true"></div>
 ${CAJA_M ? '' : '<div id="costo">La generación consumirá 0 puntos</div>'}
 <button aria-label="Iniciar generación">arrow_forward</button>
</div></body></html>`), { pretendToBeVisual: true, runScripts: 'outside-only', url: V.url('https://flow.google.com/project/25c52755-2314-493b-8349-f910aa55fc9d') });
win = dom.window;
const W = win;
const d = W.document;
const $ = (s) => d.querySelector(s);
const pos = new W.WeakMap();
const porCentro = new Map();
let celda = 0;
const oculto = (el) => { for (let e = el; e && e.nodeType === 1; e = e.parentElement) if (e.hasAttribute('hidden') || e.style.display === 'none') return true; return false; };
W.Element.prototype.getBoundingClientRect = function () {
  if (!this.isConnected || oculto(this)) return { left: 0, top: 0, right: 0, bottom: 0, width: 0, height: 0, x: 0, y: 0 };
  if (!pos.has(this)) { const i = celda++; const r = { left: (i % 40) * 25 + 2, top: Math.floor(i / 40) * 25 + 2, width: 20, height: 20 }; pos.set(this, r); porCentro.set((r.left + 10) + ',' + (r.top + 10), new W.WeakRef(this)); }
  const r = pos.get(this);
  return { ...r, right: r.left + r.width, bottom: r.top + r.height, x: r.left, y: r.top };
};
d.elementFromPoint = (x, y) => { const w = porCentro.get(Math.round(x) + ',' + Math.round(y)); const el = w && w.deref(); return el && el.isConnected && !oculto(el) ? el : null; };
// (0.7.2.17 A4) panel-abierto: el panel de la cuenta ABIERTO tapa todo lo de afuera (la caja, el botón de enviar): elementFromPoint
// (el del clic real también) da el panel. Se abre al escribir cada prompt en la caja (execCommand, abajo), como si lo abriera Leandro
const PANEL_TAPA = { n: 0 };
if (MODO === 'panel-abierto') {
  const efp = d.elementFromPoint;
  d.elementFromPoint = (x, y) => { const el = efp(x, y); const p = d.getElementById('panel-cuenta'); return el && p && !p.hidden && !p.contains(el) ? p : el; };
}
W.Element.prototype.scrollIntoView = function () {};
Object.defineProperty(W.HTMLElement.prototype, 'innerText', { get() { return oculto(this) ? '' : L.nueva || CAJA_M ? V.textoVisible(this, oculto) : this.textContent; } });   // (0.7.0) es-419: sin lo oculto, como Chrome · (13-11) cola-v2-caja también (el costo está dentro del panel oculto)
// (0.7.2.16) execCommand como el NAVEGADOR: después de selectAll (en un input, también su select()), insertText REEMPLAZA; si no,
// AGREGA al final (el ENGANCHE ponerPromptEnCaja de content.js puede cambiar de método). caja-lenta: el prompt llega de a tercios
// en ~3 s · caja-trunca: queda a medias (sólo en la caja del prompt)
let selTodo = null, nCaja = 0;
d.execCommand = (cmd, ui, val) => {
  const a = d.activeElement;
  if (cmd === 'selectAll') { selTodo = a; return true; }
  if (cmd !== 'insertText' || !a) return true;
  const inp = 'value' in a;
  const leer = () => (inp ? a.value : a.textContent);
  const poner = (t) => { if (inp) a.value = t; else a.textContent = t; };
  const antes = selTodo === a || (inp && a.selectionStart === 0 && a.selectionEnd === leer().length) ? '' : leer();
  selTodo = null;
  const n = ++nCaja;
  const caja = !inp && a.classList.contains('ProseMirror') && val;
  if (caja && MODO === 'caja-lenta') {
    const k = Math.ceil(val.length / 3);
    poner(antes + val.slice(0, k));
    [1, 2].forEach((i) => setTimeout(() => { if (n === nCaja) poner(leer() + val.slice(i * k, (i + 1) * k)); }, i * 1500));
  } else poner(antes + (caja && MODO === 'caja-trunca' ? val.slice(0, Math.ceil(val.length / 2)) : val));
  if (inp && V2C) a.dispatchEvent(new W.Event('input', { bubbles: true }));   // (0.7.2.18) como el navegador: la búsqueda de activos filtra al escribir
  if (caja && MODO === 'panel-abierto' && !CUENTA_MAQ.abierto()) { PANEL_TAPA.n++; d.querySelector('[aria-label="Información de la cuenta"]').click(); }   // (0.7.2.17 A4)
  return true;
};
W.DataTransfer = class { constructor() { const files = []; this.files = files; this.items = { add: (f) => files.push(f) }; } };
W.DragEvent = class extends W.Event { constructor(t, o = {}) { super(t, o); this.dataTransfer = o.dataTransfer; } };
const add = W.EventTarget.prototype.addEventListener;
W.EventTarget.prototype.addEventListener = function (t, f, o) {   // los eventos del CDP falso llegan con isTrusted
  const g = typeof f === 'function' ? (e) => f(e.__cdp ? new Proxy(e, { get: (x, p) => (p === 'isTrusted' ? true : (typeof x[p] === 'function' ? x[p].bind(x) : x[p])) }) : e) : f;
  return add.call(this, t, g, o);
};

// ---------------- comportamiento de la maqueta + VERDAD
const radioDe = (l) => [...d.querySelectorAll('[role=radio]')].find((r) => r.textContent.trim().endsWith(l));
const marcado = (l) => { const r = radioDe(l); return !!r && r.getAttribute('aria-checked') === 'true'; };   // (0.7.0) el radio puede no estar (duración según el modelo)
let modelo = 'Nano Banana Pro';
// (0.7.1 parte B) el costo según modelo, resolución y duración (V.costoDe; en `costo`, la IMAGEN cobra 10). Diferido: el panel
// es-419 redibuja duración y resolución DESPUÉS de cambiar el modelo; también se repinta con cada radio
// (0.7.2.18, captura 13-11) cola-v2: Omni 1.2 Flash = «Longitud» (deslizador 4–15 s) en vez de radios; 360p cobra 4 s=4 · 10 s=10 ·
// 15 s=20 (lo del medio y 720p, SIN VER: la maqueta los inventa crecientes)
const OMNI12 = (res, s) => { const c = s <= 10 ? s : 10 + (s - 10) * 2; return /360/.test(String(res)) ? c : c * 2; };
const omniV2 = () => V2C && /^Omni/.test(modelo);
const costo = () => setTimeout(() => { const r = V.marcados(d); if (omniV2()) r.dur = LON ? $('#lon').textContent : $('[aria-label=Longitud]').value + ' s';
  $('#costo').textContent = L.costo(V2C && /^Omni 1\.2/.test(modelo) ? OMNI12(r.res, +r.dur.split(' ')[0]) : V.costoDe(modelo, r.res, r.dur, { imagen: MODO === 'costo' ? 10 : 0 })); }, 0);
d.addEventListener('click', (e) => { if (e.target.closest && e.target.closest('[role=radio]')) costo(); });
// (0.7.1 parte B) la cuenta de la pestaña y su panel (saldo de sobra: estas pruebas no rotan); tocar lo prohibido = TRAMPA
// (0.7.2.17 A1) la de producción (CF.CUENTAS_DEF = leaaroldan); cuenta-fuera: una que NO está en la lista (leannnroldan)
const CUENTA_MAQ = V.cuenta(d, { email: MODO === 'cuenta-fuera' ? 'leannnroldan@gmail.com' : 'leaaroldan@gmail.com', nombre: 'Leandro', saldo: 1000, renueva: '20:42', avisar: (t) => NOTAS.push(t) });
const NOTAS = [];
const nota = (s) => NOTAS.push(s);
const VERDAD = new Map();   // clave del medio → {prompt, g, i, video}
const ENVIOS = [];          // {g, video, prompt, modo, dur, modelo, chips: [clave], x3, r916}
const APER = [], RCLIC = [];   // (13-11) cola-v2-caja: cada APERTURA del panel de ajustes y cada clic en un radio, con el n.º del envío que viene (= ENVIOS.length)
const GENS = new Map();     // g → {tiles: [el], prompt, video}
let vuelo = 0, maxVuelo = 0, gen = 0;
const FAV = new Set();      // prompts de imagen a los que «Leandro» les pone ❤ (a la 2.ª)
const ELEGIDA = new Map();  // prompt de imagen → clave elegida con ❤
const claveDeSrc = (s) => (/asb\/([\w-]+)=/.exec(s || '') || [0, ''])[1];
if (!L.nueva) {   // la de siempre (es)
  $('[aria-label="Activador de ajustes"]').addEventListener('click', () => { $('#aj').toggleAttribute('hidden'); if (!$('#aj').hidden) APER.push(ENVIOS.length); });
  if (MODO === 'sin-4s') [...d.querySelectorAll('[role=radio][g=d]')].filter((x) => x.textContent === '4 s').forEach((x) => x.remove());   // (0.7.0) el modelo no ofrece 4 s
  d.querySelectorAll('[role=radio]').forEach((r) => r.addEventListener('click', () => {
    RCLIC.push({ n: ENVIOS.length, l: r.textContent.trim() });
    d.querySelectorAll(`[role=radio][g=${r.getAttribute('g')}]`).forEach((o) => o.setAttribute('aria-checked', String(o === r)));
  }));
  $('[aria-label="Seleccionar familia de modelos"]').addEventListener('click', () => {
    // (0.7.2.18, captura 13-11) cola-v2: el menú real, en su orden (Omni 1.1 trae un 2.º renglón «Dejará de estar disponible el 5 dic»)
    const ops = marcado('Imagen') ? ['Nano Banana Pro', 'Nano Banana 2 Lite', 'Nano Banana 2.1'] : (V2C ? ['Omni 1.2 Flash', 'Omni 1.1 Flash|Dejará de estar disponible el 5 dic', 'Veo 3.1 - Lite', 'Veo 3.1 - Fast', 'Veo 3.1 - Quality', 'Veo 3.1 - Lite [Lower Priority]'] : ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Veo 3.1 - Lite [Lower Priority]']).filter((m) => MODO !== 'sin-modelo' || !m.includes('Lower'));   // (0.7.0) sin-modelo: la cuenta no lo tiene
    $('#mm').innerHTML = ops.map((o) => `<div role="menuitem">${o.split('|').map((x) => '<span>' + x + '</span>').join(' ')}</div>`).join('');
    $('#mm').querySelectorAll('[role=menuitem]').forEach((m) => m.addEventListener('click', () => {
      modelo = m.querySelector('span').textContent; $('[aria-label="Seleccionar familia de modelos"]').textContent = modelo; $('#mm').hidden = true;
      if (V2C) { d.querySelectorAll('#aj .om').forEach((e) => { e.hidden = !omniV2(); }); d.querySelectorAll('#aj [role=radio][g=d]').forEach((e) => { e.hidden = omniV2(); }); }
      costo();
    }));
    $('#mm').hidden = false;
  });
} else {   // (0.7.0) es-419: panel que sólo abre, radios según el modelo, menús con ícono y capas con fondo (variante_flow.js)
  V.ajustes({ d, marcado, getModelo: () => modelo, setModelo: (m) => { modelo = m; $('[aria-label="Seleccionar familia de modelos"]').textContent = m; costo(); }, sinLP: MODO === 'sin-modelo', sin4s: MODO === 'sin-4s' });
  V.capas(d, nota);
}
// (0.7.0) es-419: un Escape SINTÉTICO no cierra nada (medido en el menú de la tarjeta); la tecla real, sí
d.addEventListener('keydown', (e) => { if (e.key === 'Escape' && (!L.nueva || e.isTrusted)) { $('#mm').hidden = true; $('#mt').hidden = true; if ($('#cfgp')) $('#cfgp').hidden = true; if ($('#mtop')) $('#mtop').hidden = true; } });
// (0.7.2.18, captura 13-11) ⚙ «Ajustes» arriba → menú con 4 interruptores (button role=switch, aria «Interruptor de <texto>»).
// «Proporcionar vídeos silenciosos» viene PRENDIDO (otra tanda lo dejó así: la extensión lo apaga antes del 1.er a-roll). Sólo clic real
const SILENCIO = SW_PRE + SW_TXT;
const SIN_SONIDO = () => !!$('#cfgp') && $('[aria-label="' + SILENCIO + '"]').getAttribute('aria-checked') === 'true';
const otrosInterruptores = () => [...d.querySelectorAll('#cfgp [role=switch]')].filter((s) => s.getAttribute('aria-label') !== SILENCIO).map((s) => s.getAttribute('aria-checked')).join(',');
const OTROS0 = V2C ? otrosInterruptores() : '';
const clicRueda = (e) => { if (!e.__cdp) return nota('⚙: CLIC NO REAL'); $('#cfgp').toggleAttribute('hidden'); };
// (14-11 01:36, cola-v2-angosto) Leandro agranda Brave: aparece el ⚙ «Ajustes» (y achicarla lo saca). El interruptor no se toca
const anchar = (si) => {
  const r = $('#ruedaMano');
  if (si && !r) { const b = d.createElement('button'); b.id = 'ruedaMano'; b.setAttribute('aria-label', 'Ajustes'); b.textContent = 'settings'; b.addEventListener('click', clicRueda); $('#cfgp').before(b); }
  if (!si && r) r.remove();
};
if (V2C) {
  const rueda = $('[aria-label="Ajustes"],[aria-label="Configuración"]');
  if (rueda) rueda.addEventListener('click', clicRueda);
  // (14-11) el ⋮ «Más opciones» de ARRIBA (como el de las tarjetas: abre con cualquier clic), con lo que trae en Flow real (registro
  // 01:34 del 14-11, Brave angosto; en ancho tampoco trae «Ajustes»). La extensión ya NO lo abre: abrirlo = nota (no debe pasar)
  if ($('#masTop')) $('#masTop').addEventListener('click', () => {
    $('#mtop').innerHTML = ['download Descargar proyecto', 'help Ayuda del producto', 'help Centro de Ayuda de Flow', 'list_alt Ver todos los registros', 'Flow Music', 'tv Flow TV', 'info Información sobre Flow']
      .map((t) => `<div role="menuitem">${t}</div>`).join('');
    $('#mtop').hidden = false;
    nota('abrió el ⋮ de arriba');
    $('#mtop').querySelectorAll('[role=menuitem]').forEach((m) => m.addEventListener('click', () => { $('#mtop').hidden = true; nota('tocó «' + m.textContent + '» del ⋮'); }));
  });
  // (captura 01:09) el link «configuración» de la tarjeta del error de audio abre el MISMO panel (clic real)
  d.addEventListener('click', (e) => {
    const a = e.target && e.target.closest && e.target.closest('.cfglink');
    if (!a) return;
    e.preventDefault();
    if (!e.__cdp) return nota('link configuración: CLIC NO REAL');
    $('#cfgp').hidden = false;
    nota('⚙ por la tarjeta');
  });
  d.querySelectorAll('#cfgp [role=switch]').forEach((s) => s.addEventListener('click', (e) => {
    if (!e.__cdp) return nota('interruptor: CLIC NO REAL');
    s.setAttribute('aria-checked', String(s.getAttribute('aria-checked') !== 'true'));
    nota(s.getAttribute('aria-label') === SILENCIO ? 'sin sonido ' + (SIN_SONIDO() ? 'ON' : 'OFF') : 'tocó ' + s.getAttribute('aria-label'));
  }));
  // «Longitud» (Omni 1.2): el clic real le da el foco (y, en la pista, lo mueve: acá a 9 s, SIN VER en Flow); ←/→ reales, de a 1 s
  const sl = $('[aria-label=Longitud]');
  const poner = (v) => { sl.value = String(Math.max(4, Math.min(15, v))); $('#lon').textContent = (+sl.value + LON_OFF) + ' s'; costo(); if (LON) pintarResumen(); };
  sl.addEventListener('click', (e) => { if (!e.__cdp) return nota('longitud: CLIC NO REAL'); sl.focus(); poner(9); });
  sl.addEventListener('keydown', (e) => {
    if (!/^Arrow(Left|Right)$/.test(e.key)) return;
    if (!e.isTrusted) return nota('longitud: TECLA NO REAL');
    poner(+sl.value + (e.key === 'ArrowRight' ? 1 : -1));
    nota('longitud ' + sl.value);
  });
  $('img[data-media-id=prod1]').alt = 'productoMentra.png';   // (captura 13-11) los nombres reales llevan la extensión
}
// (0.7.2.18) los activos de «Mentra Labs» que NO están a la vista en la grilla: la lista del «+» los muestra sólo al buscarlos por nombre.
// (captura 13-11) la búsqueda es por PEDAZO y preselecciona la 1.ª fila: el señuelo va ANTES del bueno («Copia de h DANIEL(36).png»,
// «H75c4 B50», «H75c4 B5 copia»): sólo vale la opción cuyo nombre es IGUAL
const ACTIVOS = V2C ? [{ src: 'https://flow.google.com/asb/dan36c=s512', t: 'Copia de h DANIEL(36).png' }, { src: 'https://flow.google.com/asb/dan36=s512', t: 'h DANIEL(36).png' },
  { src: 'https://flow.google.com/asb/b50=s512', t: 'H75c4 B50' }, { src: 'https://flow.google.com/asb/b5c=s512', t: 'H75c4 B5 copia' },
  // (22-11, Flow nueva) la lista del «+» trae también VIDEOS: el video de ese a-roll se llama IGUAL que su imagen y sale antes
  { src: 'https://flow.google.com/asb/b5v=s512', t: 'H75c4 B5', tipo: L.video },
  { src: 'https://flow.google.com/asb/b5=s512', t: 'H75c4 B5' }] : [];
function chip(src) {
  const c = d.createElement('flow-image-ingredient-chip');
  // 27-10: como la Flow real (la «×» es un mat-icon «cancel» transparente hasta el hover, no un img[alt=cancel])
  c.innerHTML = `<button class="chip-container" aria-label="Ingrediente"><div class="chip-image-wrapper"><img alt="Imagen del ingrediente" class="chip-image" src="${src}"></div><div class="hover-icon-overlay" style="opacity:0"><mat-icon role="img" class="mat-icon hover-icon google-symbols" aria-hidden="true">cancel</mat-icon></div></button>`;
  c.querySelector('mat-icon.hover-icon').addEventListener('click', (e) => { if (e.__cdp) { c.remove(); if ($('#inicio')) $('#inicio').innerHTML = L.inicio; } });
  // (13-11) el ingrediente que quedó en un FOTOGRAMA (sin cruz) se va tocándolo (Leandro «si apretás en el ingrediente que está, se quita»)
  c.addEventListener('click', (e) => { if (e.__cdp && c.dataset.fotograma) { c.remove(); nota('fotograma: lo tocó y se fue'); } });
  $('#chips').appendChild(c);
}
// (captura 13-11 22:50, H76 c1-B18/B21) Flow no borra la caja al enviar: los ingredientes de la imagen que siguen ahí al pasar de
// Imagen a Vídeo caen en los fotogramas («Inicio ⇄» y el final) SIN cruz → «No encuentro la cruz para sacar el ingrediente». De vuelta
// en Imagen recuperan la cruz (Leandro «con únicamente cambiar a imagen nanobanana 2.1 ya está»). Sólo cola-v2
let enVideo = false;
if (V2C) d.addEventListener('click', () => setTimeout(() => {
  const v = marcado(L.video);
  if (v === enVideo) return;
  enVideo = v;
  for (const c of d.querySelectorAll('#chips flow-image-ingredient-chip')) {
    const ov = c.querySelector('.hover-icon-overlay');
    if (v && ov) { c.__cruz = ov; ov.remove(); c.dataset.fotograma = '1'; nota('arrastró un ingrediente a Vídeo'); }
    else if (!v && c.__cruz) { c.querySelector('button').appendChild(c.__cruz); delete c.__cruz; delete c.dataset.fotograma; }
  }
}, 0));
// (13-11, captura 23:15) cola-v2-caja: el botón CERRADO resume la caja como la Flow real («Vídeo · 720p · 8 s · ▯ · x1»; el ▯ es el
// ícono crop_9_16). Sin el modelo ni Fotogramas/Ingredientes (la Flow real tampoco los dice). Se repinta tras cada clic
const resumenCaja = () => {
  const rel = marcado('9:16') ? 'crop_9_16' : marcado('16:9') ? 'crop_16_9' : '';
  const x = ['x1', 'x2', 'x3'].find(marcado) || '';
  if (!marcado(L.video)) return ['Imagen', rel, x].filter(Boolean).join(' · ');
  const dur = omniV2() ? $('#lon').textContent : ['4 s', '6 s', '8 s'].find(marcado) || '';
  const res = marcado('720p') ? '720p' : marcado('360p info') ? '360p' : '';
  return ['Vídeo', res, dur, rel, x].filter(Boolean).join(' · ');
};
const pintarResumen = () => { if (CAJA_M || LON) $('[aria-label="Activador de ajustes"]').textContent = resumenCaja(); };
pintarResumen();
d.addEventListener('click', () => setTimeout(pintarResumen, 0));
function abrirLista(e) {
  if (!e.__cdp) return nota('lista: CLIC NO REAL');
  const recursos = [...d.querySelectorAll('#grilla img[data-media-id]')].map((i) => ({ src: i.src, t: i.alt, fav: !!i.closest('.tile').querySelector('[aria-label="' + L.favSi + '"]') }));
  let lb = $('#lb');
  if (lb) lb.remove();
  lb = d.createElement('div');
  lb.id = 'lb';
  lb.setAttribute('role', 'listbox');
  // (captura 13-11) cola-v2: cada opción = un genérico con el NOMBRE entero y otro con el tipo («Imagen»/«Vídeo»)
  const fila = (r) => (V2C ? `<div role="option"><img src="${r.src.replace('=s512', '=s128')}"><div><div>${r.t}</div>
<div>${r.tipo || 'Imagen'}</div></div>${r.fav ? '<i>favorite</i>' : ''}</div>`
    : `<div role="option"><img src="${r.src.replace('=s512', '=s128')}"><span>${r.t}</span>${r.fav ? '<i>favorite</i>' : ''}</div>`);
  lb.innerHTML = `<input placeholder="Buscar recursos">` + recursos.map(fila).join('');
  d.body.appendChild(lb);
  // (captura 13-11) cola-v2: la 1.ª fila viene PRESELECCIONADA (con su vista previa) y «Añadir a petición» agrega LA SELECCIONADA
  let sel = null, conf = null;
  const elegir = (o) => { sel = o; lb.querySelectorAll('[role=option]').forEach((x) => x.setAttribute('aria-selected', String(x === o))); if (o && !conf) ponerConf(); };
  function ponerConf() {
    conf = d.createElement('button');
    conf.textContent = L.confirmar;
    lb.appendChild(conf);
    conf.addEventListener('click', (ev3) => {
      if (!ev3.__cdp || !sel) return;
      const src = sel.querySelector('img').src;
      chip(src);
      if (marcado('Fotogramas') && marcado(L.video)) $('#inicio').innerHTML = `<img src="${src}">${L.inicio}`;
      lb.remove();
    });
  }
  // (0.7.2.18) cola-v2: la búsqueda («Buscar recursos», captura 13-11) filtra por PEDAZO de lo escrito (y trae los ACTIVOS que no se ven en la grilla)
  if (V2C) lb.querySelector('input').addEventListener('input', (ev) => {
    const q = ev.target.value.toLowerCase();
    nota('buscó «' + ev.target.value + '»');
    lb.querySelectorAll('[role=option]').forEach((o) => o.remove());
    (conf || lb.querySelector('input')).insertAdjacentHTML(conf ? 'beforebegin' : 'afterend', recursos.concat(ACTIVOS).filter((r) => r.t.toLowerCase().includes(q)).map(fila).join(''));
    lb.querySelectorAll('[role=option]').forEach(conOpcion);
    elegir(lb.querySelector('[role=option]'));
  });
  lb.querySelectorAll('[role=option]').forEach(conOpcion);
  if (V2C) elegir(lb.querySelector('[role=option]'));
  function conOpcion(o) { o.addEventListener('click', (ev2) => {
    if (!ev2.__cdp) return nota('opción: CLIC NO REAL');
    if (V2C) return elegir(o);
    const b = d.createElement('button');
    b.textContent = L.confirmar;
    d.body.appendChild(b);
    b.addEventListener('click', (ev3) => {
      if (!ev3.__cdp) return;
      const src = o.querySelector('img').src;
      chip(src);
      if (marcado('Fotogramas') && marcado(L.video)) $('#inicio').innerHTML = `<img src="${src}">${L.inicio}`;
      b.remove();
      lb.remove();
    });
  }); }
}
// (0.7.2.19) en la Flow real «Inicio» existe sólo en Vídeo · Fotogramas (en Ingredientes los chips van en la caja): tocarlo fuera = nota (no debe pasar)
$('#inicio').addEventListener('click', (e) => { if (V2C && e.__cdp && !(marcado('Fotogramas') && marcado(L.video))) nota('tocó «Inicio» fuera de Vídeo · Fotogramas'); abrirLista(e); });
$('[aria-label="' + L.ingrediente + '"]').addEventListener('click', abrirLista);
// (0.7.0) lo que trae «Descargar»: como siempre · descarga-alta = sin «720p» ni «Tamaño original» (la más alta sin costo:
// 1080p) · descarga-nada = sólo GIF y la que cobra. es-419 (SIN VER): el video dice «Tamaño original» sin «720p»
const CALIDADES = (img, omni) => (img ? ['1K Tamaño original', '4K 50 ' + L.unidad]
  : OMNI1080 && omni ? V.calidadesVideo({ cobra1080: MODO === 'cola-v2-omni1080-caro' ? 3 : 2 })   // (0.7.2.26) la pizarra Omni
  : MODO === 'descarga-alta' ? ['270p GIF animado', '480p', '1080p', '4K 50 ' + L.unidad]
    : MODO === 'descarga-nada' ? ['270p GIF animado', '4K 50 ' + L.unidad]
      // (05-11, REAL lang es, video 360p) descarga-360 = lo medido: la 720p GRIS con «Actualizar» (V.calidadHtml: «!» = gris)
      // · descarga-mejorada = la misma 720p HABILITADA (una cuenta que sí la tenga): igual va el ORIGINAL, «Tamaño original»
      : MODO === 'descarga-360' ? ['270p GIF animado', '360p Tamaño original', '!720p Resolución mejorada']
      : MODO === 'descarga-mejorada' ? ['270p GIF animado', '360p Tamaño original', '720p Resolución mejorada']
      // (22-11, REAL es y es-419) la de hoy (V.calidadesVideo): 270p GIF · 720p Tamaño original · 1080p (gratis en Veo Lite LP) ·
      // 4K que cobra · descarga-1080-cobra = la de Omni 1.2 Flash 12 s («· 2 créditos») · -gris = deshabilitada con «Actualizar»
      : MODO === 'descarga-1080-cobra' ? V.calidadesVideo({ cobra1080: 2 })
      : MODO === 'descarga-1080-gris' ? ['270p GIF animado', '720p Tamaño original', '!' + L.q1080]
      : MODO === 'descarga-sin-1080' ? ['270p GIF animado', '720p Tamaño original', '4K 50 ' + L.unidad]
      : V.calidadesVideo());
// (22-11, REAL) la 1080p no baja en el acto: Flow la REESCALA (~42 s en 8 s Veo Lite LP); acá 4 s, y en descarga-1080-lenta
// timeout_descarga_s = 2: si la extensión no espera timeout_descarga_mejorada_s, la da por fallada
const DEMORA_1080_MS = 4000;
if (MODO === 'descarga-1080-lenta') SELJ.ext.timeout_descarga_s = 2;
if (MODO === 'descarga-sin-1080') SELJ.ext.descarga_video_sin_preferida = 'original';
function menuTarjeta(tile) {
  const img = tile.querySelector('img[data-media-id]');
  const vid = tile.querySelector('video');
  const vOmni = !img && vid && /^Pizarra/.test(String((VERDAD.get(claveDeSrc(vid.getAttribute('src'))) || {}).prompt || ''));   // (0.7.2.26)
  const elegir = (q) => {   // la calidad pulsada → la descarga (con la VERDAD de la tarjeta)
    nota('calidad ' + (img ? 'img ' : 'vid ') + q);
    const k = claveDeSrc(img ? img.src : vid && vid.getAttribute('src'));
    const es1080 = !img && /1080p/.test(q);
    setTimeout(() => bajar({ url: 'blob:https://flow.google.com/abc', mime: img ? 'image/png' : 'video/mp4', filename: img ? 'Woman.png' : es1080 ? 'Woman_4556f33d_1080p.mp4' : 'Woman_20261026.mp4', __verdad: { clave: k, ...(VERDAD.get(k) || {}) } }), es1080 ? DEMORA_1080_MS : 120);
  };
  const anadir = () => {
    chip(img.src);
    if (marcado('Fotogramas') && marcado(L.video)) $('#inicio').innerHTML = `<img src="${img.src}">${L.inicio}`;
  };
  if (L.nueva) {   // (0.7.0) es-419: el menú medido; «Descargar ▸» abre un SUBMENÚ aparte (variante_flow.js)
    V.menuTarjeta(d, { img: !!img, calidades: CALIDADES(!!img, vOmni), anadir, alElegir: elegir,
      fav: () => { const b = tile.querySelector('[aria-label="' + L.favNo + '"]'); if (b) b.click(); } });
    return;
  }
  $('#mt').innerHTML = (img ? '<div role="menuitem" id="an">add Añadir a la petición</div>' : '') + (img && V2C ? '<div role="menuitem" id="cn">edit Cambiar nombre</div>' : '') + '<div role="menuitem" id="de">download Descargar</div>';
  $('#mt').hidden = false;
  // (0.7.2.18) «Cambiar nombre»: el título pasa a una caja con el foco; el nombre queda con el Enter REAL (CDP), nunca con uno sintético
  if (img && V2C) $('#cn').addEventListener('click', () => {
    $('#mt').hidden = true;
    const inp = d.createElement('input');
    inp.setAttribute('aria-label', 'Nombre del recurso');
    inp.value = img.alt;
    tile.appendChild(inp);
    // (0.7.2.20, real 15-11 esp11 HABITACION) cola-v2-ren: al lado de la caja, el ✓ de Flow: cierra SIN guardar (sólo el Enter guarda)
    const ok = REN ? d.createElement('button') : null;
    if (ok) {
      ok.textContent = 'check';
      tile.appendChild(ok);
      ok.addEventListener('click', () => { inp.remove(); ok.remove(); nota('renombrar: tocó el ✓ (no guarda)'); });
    }
    inp.focus();
    inp.addEventListener('keydown', (ek) => {
      if (ek.key !== 'Enter') return;
      if (!ek.isTrusted) return nota('renombrar: ENTER NO REAL');
      img.alt = inp.value;
      inp.remove();
      if (ok) ok.remove();
      nota('renombrada ' + img.alt);
      if (REN) subirRenombrada(tile);
    });
  });
  if (img) $('#an').addEventListener('click', () => {
    anadir();
    $('#mt').hidden = true;
  });
  $('#de').addEventListener('click', () => {
    $('#mt').innerHTML = CALIDADES(!!img, vOmni).map(V.calidadHtml).join('');
    $('#mt').querySelectorAll('[role=menuitem]').forEach((q) => q.addEventListener('click', () => {
      if (q.hasAttribute('data-gris')) return;   // (05-11) la gris no hace nada
      $('#mt').hidden = true;
      elegir(q.textContent);
    }));
  });
}
// (0.7.2.20, real 15-11) cola-v2-ren: la renombrada SUBE arriba de la grilla y Flow REUSA los nodos: el contenido rota entre las tarjetas
// de su generación (la de arriba muestra la renombrada; la de antes, la que estaba encima) y ese nodo de arriba pasa a ser el 1.º de la
// grilla. Sólo las de SU generación: el ❤ de las otras (a los 1,2 s de llegar, por GENS) no se toca
function subirRenombrada(tile) {
  const mismas = [...d.querySelectorAll('#grilla > .tile')].filter((t) => t.__prompt === tile.__prompt && t.querySelector('img[data-media-id]'));
  const i = mismas.indexOf(tile);
  if (i <= 0) { if (i === 0) $('#grilla').prepend(tile); return; }
  const htmls = mismas.slice(0, i + 1).map((t) => t.innerHTML);
  mismas.slice(0, i + 1).forEach((t, j) => { t.innerHTML = htmls[(j + i) % (i + 1)]; });   // 0 ← la renombrada · j ← la de j-1
  $('#grilla').prepend(mismas[0]);
  nota('renombre: la tarjeta subió (nodos reusados)');
}
d.addEventListener('click', (e) => { const b = e.target.closest && e.target.closest('[aria-label="Más opciones"]'); if (b) menuTarjeta(b.closest('.tile')); });
d.addEventListener('click', (e) => { const b = e.target.closest && e.target.closest('[aria-label="' + L.favNo + '"]'); if (b) { b.setAttribute('aria-label', L.favSi); b.textContent = 'favorite'; } });
d.addEventListener('click', (e) => {   // «Reutilizar petición»: pone el prompt de ESA tarjeta en la caja (no envía)
  const b = e.target.closest && e.target.closest('[aria-label="' + L.reutilizar + '"]');
  if (b && b.closest('.tile')) { $('.ProseMirror').textContent = b.closest('.tile').__prompt || ''; nota('reutilizar'); }
});
d.addEventListener('drop', (e) => {   // subir por arrastre: aparece una imagen nueva con el nombre del archivo
  const f = e.dataTransfer && e.dataTransfer.files[0];
  if (!f) return;
  nota('drop ' + f.name);
  setTimeout(() => { const t = d.createElement('div'); t.className = 'tile'; t.innerHTML = `<img data-media-id="up1" src="https://flow.google.com/asb/up1=s512" alt="${f.name.replace(/\.[^.]+$/, '')}"><button aria-label="${L.favNo}">favorite_border</button><button aria-label="Más opciones">more</button>`; $('#grilla').prepend(t); }, 900);
});
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
const botones = () => `<button aria-label="${L.favNo}">favorite_border</button><button aria-label="Más opciones">more</button>` + (REUT ? `<button aria-label="${L.reutilizar}">reuse</button>` : '');
$('[aria-label="Iniciar generación"]').addEventListener('click', (e) => {
  if (!e.__cdp) return nota('CLIC NO REAL ignorado');
  const video = marcado(L.video);
  const prompt = $('.ProseMirror').textContent;
  const g = ++gen;
  ENVIOS.push({ g, video, prompt, modo: marcado('Fotogramas') ? 'Fotogramas' : 'Ingredientes', dur: ['4 s', '6 s', '8 s', '10 s'].find(marcado), res: ['360p', '720p'].find((r) => marcado(r + ' info')) || null, modelo, x3: marcado('x3'), r916: marcado('9:16'), chips: [...d.querySelectorAll('#chips img:not([alt=cancel])')].map((i) => claveDeSrc(i.src)), inicio: claveDeSrc(($('#inicio img') || {}).src) });
  // (0.7.2.18) cola-v2: cuántas tarjetas = la variante marcada (x1/x2/x3) · el interruptor «sin sonido» al enviar · un b-roll mudo
  // («push-in on the ear») enviado con «sin sonido» APAGADO falla entero con «No se pudo generar el audio» (lo de H72, procedimiento)
  const xs = V2C ? (['x1', 'x2', 'x3'].find(marcado) || 'x3') : 'x3';
  // (captura 13-11) con «Proporcionar vídeos silenciosos» APAGADO falla SIEMPRE (el reintento sale sólo si la extensión lo prende)
  const sinAudio = V2C && video && /push-in on the ear/.test(prompt) && !SIN_SONIDO();
  // (captura 13-11) Omni 1.2: la duración es la «Longitud» (el texto «N s» de al lado) y la resolución, la marcada (360p trae «ⓘ»)
  if (V2C) Object.assign(ENVIOS[ENVIOS.length - 1], { x: xs, sinSonido: SIN_SONIDO(), audioFalla: sinAudio, otros: otrosInterruptores(),
    ...(omniV2() ? { dur: $('#lon').textContent, lonValue: $('[aria-label=Longitud]').value, res:marcado('360p info') ? '360p' : marcado('720p') ? '720p' : null } : {}) });
  // (13-11) cola-v2-caja: LEANDRO cambia la duración A MANO justo después de la toma 5 (8 s → 6 s). Sin clic de la extensión: lo único
  // que lo dice, con el panel cerrado, es el resumen del botón. La toma 6 tiene que salir igual a 8 s
  if (CAJA_M && /Toma 5 de la caja/.test(prompt)) {
    d.querySelectorAll('#aj [role=radio][g=d]').forEach((o) => o.setAttribute('aria-checked', String(o.textContent.trim() === '6 s')));
    nota('mano: 8 s → 6 s');
    costo();
    pintarResumen();
  }
  vuelo++;
  maxVuelo = Math.max(maxVuelo, vuelo);
  const tiles = Array.from({ length: +xs.slice(1) }, () => 0).map(() => { const t = d.createElement('div'); t.className = 'tile'; t.innerHTML = '<span>12 %</span><button aria-label="Más opciones">more</button>'; if (MODO === 'abajo') $('#grilla').append(t); else $('#grilla').prepend(t); return t; });
  GENS.set(g, { tiles, prompt, video });
  // más largo que un envío (≈2-3 s con las pausas en 0): así hay varios en vuelo, como en Flow (img ≈1 min, video ≈5)
  const dura = (video ? 9000 + azar() * 4000 : 6000 + azar() * 3000);
  setTimeout(() => tiles.forEach((t) => { const s = t.querySelector('span'); if (s) s.textContent = '57 %'; }), dura / 2);
  setTimeout(() => {
    vuelo--;
    GENS.get(g).tiles = tiles.map((t, i) => {
      const k = (video ? 'v' : 'g') + g + '_' + i;
      VERDAD.set(k, { prompt, g, i, video });
      const tit = MODO === 'rehace-prompt' ? esc(prompt) : 'Generated image';
      const falla = MODO === 'error' && g === 1;   // Flow RECHAZA el envío 1 entero (las 3)
      // (captura 01:09 del 14-11) la tarjeta trae además «Puedes actualizar la configuración para generar vídeos silenciosos» (link)
      // (cola-v2-angosto, 01:34 real) la extensión no encontró ese link: acá la tarjeta sin él
      const html = sinAudio ? '<span>No se pudo generar el audio</span><p>Puedes actualizar la ' + (ANGOSTO ? 'configuración' : '<a href="#" class="cfglink">configuración</a>') + ' para generar vídeos silenciosos.</p><button aria-label="Más opciones">more</button>'
        : falla ? '<span>No se pudo generar: infringe nuestras políticas</span><button aria-label="Más opciones">more</button>'
        : video ? `<flow-video-tile><video src="https://flow.google.com/asb/${k}=s512" title="${MODO === 'rehace-prompt' ? tit : ''}"></video></flow-video-tile>${botones()}`
          : `<img data-media-id="${k}" src="https://flow.google.com/asb/${k}=s512" alt="${tit}">${botones()}`;
      let el = t;
      if (REHACE) { el = d.createElement('div'); el.className = 'tile'; el.innerHTML = html; t.replaceWith(el); } else t.innerHTML = html;
      el.__prompt = prompt;
      return el;
    });
    if (!video && FAV.has(prompt)) setTimeout(() => { const b = GENS.get(g).tiles[1].querySelector('[aria-label="' + L.favNo + '"]'); if (b) { b.click(); ELEGIDA.set(prompt, 'g' + g + '_1'); } }, 1200);
  }, dura);
});

// ---------------- listas de prueba
const BROLL = `Nanobanana Pro: Primer plano de una oreja con luz cálida, fondo desenfocado de living.
Veo 3.1: Static camera. Slow push-in on the ear. Warm light flickers.

Frasco gotero
Nanobanana Pro: Frasco gotero Mentra sobre una mesa de madera, luz de ventana.
Veo 3.1: Slow orbit around the bottle. Dust particles float.

Nanobanana Pro: Hombre mayor caminando por una plaza al atardecer.
Veo 3.1: Tracking shot, the man walks toward the camera. [6s]`;
const UGC = `[UGC, FEMALE, 45, ARGENTINIAN.] Mujer en su cocina mirando a cámara. Audioline: "Hace meses que escucho un pitido."

[UGC, FEMALE, 45, ARGENTINIAN.] La misma mujer sonríe. Audioline: "Probé el gotero de Mentra y cambió todo."`;
const COLA = { tanda: 'H99', piezas: { c9: 'ad9' }, items: [
  { id: 'c9-P00-IMG-MADRE', pieza: 'c9', carpeta: 'ad9', tipo: 'imagen', prompt_imagen: 'Mujer argentina de 45 años en su cocina, luz natural de la mañana.', depende_de: [], derivada_de: null, destino: 'x' },
  { id: 'c9-HOOK', pieza: 'c9', carpeta: 'ad9', tipo: 'video_aroll', prompt_imagen: null, prompt_video: '[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "¿Escuchás ese pitido?"', depende_de: ['c9-P00-IMG-MADRE'], derivada_de: null, destino: 'x' },
  { id: 'c9-P01-OREJA', pieza: 'c9', carpeta: 'ad9', tipo: 'video_broll', prompt_imagen: 'Oreja en primer plano con luz cálida de atardecer.', prompt_video: 'Static camera, slow push-in on the ear.', depende_de: [], derivada_de: null, destino: 'x' },
  { id: 'c9-P02-FRASCO', pieza: 'c9', carpeta: 'ad9', tipo: 'video_broll', prompt_imagen: 'Frasco gotero Mentra sobre la mesa de la cocina.', prompt_video: 'Slow orbit around the bottle on the table.', depende_de: [], derivada_de: null, destino: 'x' },
  { id: 'c9-P25-ENDCARD', pieza: 'c9', carpeta: 'ad9', tipo: 'imagen_fija', destino: 'x' },
] };
// (0.7.2.18) la cola como la arma `cola.py --doc` (cola_desde_doc: H75 ad1 recortada): madre con adjuntos por NOMBRE + derivada, a-roll
// ×2 LP 8 s con «Iniciar» = la madre renombrada, un bloque de pizarra faceless (Omni 10 s ×1) y un b-roll ×1 (imagen → video)
// (0.7.2.19, Leandro 15-11 «los a-roll SIEMPRE PERO SIEMPRE, con INGREDIENTS; NUNCA FOTOGRAMA CON A-ROLL») el a-roll b1 va en Vídeo ·
// «Ingredientes»: su `iniciar` (la madre) es un INGREDIENTE en la caja, «Inicio» vacío; su prompt nombra el gotero de Mentra → también el
// producto (ext.producto_en_aroll). La pizarra (omni) y el b-roll siguen en «Fotogramas» con su «Inicio»
const BAJ = 'Downloads/H98/_flow/bajadas-1311/';
const COLA_V2 = { tanda: 'H98', origen: 'doc', piezas: { c1: 'ad1' }, bajarVideos: true, items: [
  { id: 'c1-IMG-Profe', pieza: 'c1', carpeta: 'ad1', tipo: 'imagen', titulo: 'Profe', etiqueta: 'img1', prompt_imagen: 'Profe argentino de 48 años frente a la pizarra, luz de aula.', ren: 'H98c1 Profe MADRE', adjuntos: [FALTA || MANO_PU ? 'h NADIE(99).png' : 'h DANIEL(36).png', 'productoMentra.png'], depende_de: [], derivada_de: null, destino: 'Downloads/H98/ad1/c1-IMG-Profe.jpg' },
  { id: 'c1-IMG-Sangre', pieza: 'c1', carpeta: 'ad1', tipo: 'imagen', titulo: 'Sangre', etiqueta: 'img2', prompt_imagen: 'Sobre «Profe»: misma aula, la pizarra con el dibujo de la sangre.', ren: 'H98c1 Sangre', adjuntos: [], depende_de: ['c1-IMG-Profe'], derivada_de: 'c1-IMG-Profe', destino: 'Downloads/H98/ad1/c1-IMG-Sangre.jpg' },
  { id: 'c1-aroll-b1', pieza: 'c1', carpeta: 'ad1', tipo: 'video_aroll', titulo: 'b1', etiqueta: 'b1', prompt_imagen: null, prompt_video: '[UGC, MALE, 48, ARGENTINIAN.] Holds the Mentra dropper. Audioline: "Hace meses que escucho un pitido."', iniciar: 'H98c1 Profe MADRE', copias: 2, modelo: 'lp', dur: '8 s', adjuntos: [], depende_de: ['c1-IMG-Profe'], derivada_de: null, destino: BAJ + 'aroll/ad1-b1-{j}.mp4' },
  { id: 'c1-aroll-b2', pieza: 'c1', carpeta: 'ad1', tipo: 'video_aroll', titulo: 'b2', etiqueta: 'b2', prompt_imagen: null, prompt_video: 'Pizarra: la mano señala el dibujo de la sangre. VO: "La sangre llega al oído."', iniciar: 'H98c1 Sangre', copias: 1, modelo: 'omni', dur: '10 s', adjuntos: [], depende_de: ['c1-IMG-Sangre'], derivada_de: null, destino: BAJ + 'aroll/ad1-b2-1.mp4' },
  { id: 'c1-broll-B1', pieza: 'c1', carpeta: 'ad1', tipo: 'video_broll', titulo: 'B1', etiqueta: 'B1', prompt_imagen: 'Oreja en primer plano con luz cálida de atardecer.', prompt_video: 'Static camera, slow push-in on the ear.', ren: 'H98c1 B1', iniciar: 'H98c1 B1', copias: 1, modelo: 'lp', dur: '8 s', adjuntos: [], depende_de: [], derivada_de: null, destino: BAJ + 'broll/ad1-B1.mp4' },
] };
// (captura 13-11) cola-v2-inicio: «Iniciar» = «H75c4 B5», un recurso de «Mentra Labs» que no está a la vista: «Inicio» → buscar
// «H75c4 B5» trae también «H75c4 B50» (primero y preseleccionado) y «H75c4 B5 copia»: tiene que quedar el B5
// (0.7.2.19) el a-roll b5 va en «Ingredientes»: la MISMA búsqueda por nombre exacto, por el «+» de ingredientes (el chip = b5, nunca b50
// ni b5c). La pizarra b6 (omni: sigue en Fotogramas) cuida la otra puerta, «Inicio», con el mismo nombre y los mismos señuelos
const COLA_V2I = { tanda: 'H98', origen: 'doc', piezas: { c4: 'ad4' }, bajarVideos: true, items: [
  { id: 'c4-aroll-b5', pieza: 'c4', carpeta: 'ad4', tipo: 'video_aroll', titulo: 'b5', etiqueta: 'b5', prompt_imagen: null, prompt_video: '[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Y el pitido se fue."', iniciar: 'H75c4 B5', copias: 1, modelo: 'lp', dur: '8 s', adjuntos: [], depende_de: [], derivada_de: null, destino: BAJ + 'aroll/ad4-b5-1.mp4' },
  { id: 'c4-aroll-b6', pieza: 'c4', carpeta: 'ad4', tipo: 'video_aroll', titulo: 'b6', etiqueta: 'b6', prompt_imagen: null, prompt_video: 'Pizarra: la mano señala el oído dibujado. VO: "El pitido nace en el oído."', iniciar: 'H75c4 B5', copias: 1, modelo: 'omni', dur: '10 s', adjuntos: [], depende_de: [], derivada_de: null, destino: BAJ + 'aroll/ad4-b6-1.mp4' },
] };
// (23-11) cola-v2-omni-lon (copia de COLA_V2I b6, como p03-V1-aroll / p02-b3 de FORMATOS-13): Omni con modo «Ingredientes», 11 s y la
// lista `ingredientes` (cola hecha a mano, sin `adjuntos`): la 1.ª = su `iniciar`
const COLA_V2L = { tanda: 'H98', origen: 'doc', piezas: { c6: 'ad6' }, bajarVideos: true, items: [
  { id: 'c6-aroll-o1', pieza: 'c6', carpeta: 'ad6', tipo: 'video_aroll', titulo: 'o1', etiqueta: 'o1', prompt_imagen: null, prompt_video: '[UGC, FEMALE, 40, ARGENTINIAN.] Audioline: "Esto me cambió las noches."', iniciar: 'H75c4 B5', ingredientes: ['H75c4 B5', 'productoMentra.png'], adjuntos: [], copias: 1, modelo: 'omni', modo: 'Ingredientes', dur: '11 s', depende_de: [], derivada_de: null, destino: BAJ + 'aroll/ad6-o1-1.mp4' },
] };
// (23-11, CHIARA) cola-v2-omni-madre / cola-v2-modelo-no: copia de ch-IMG-FAMILIA + ch-B1 (Downloads/CHIARA-…/_flow/cola.json)
const COLA_V2M = { tanda: 'H98', origen: 'doc', piezas: { c7: 'ad7' }, bajarVideos: true, items: [
  { id: 'c7-IMG-FAMILIA', pieza: 'c7', carpeta: 'ad7', tipo: 'imagen', titulo: 'H98c7 MADRE FAMILIA', etiqueta: 'c7-IMG-FAMILIA', prompt_imagen: 'Hoja de personajes vertical: tres personajes de cuerpo entero sobre fondo gris.', ren: 'H98c7 MADRE FAMILIA', modelo_imagen: MNO ? 'Nano Banana 9 Ultra' : 'Nano Banana 2 Lite', adjuntos: [], depende_de: [], derivada_de: null, destino: 'Downloads/H98/ad7/c7-IMG-FAMILIA.jpg' },
  { id: 'c7-B1', pieza: 'c7', carpeta: 'ad7', tipo: 'video_aroll', titulo: 'c7 B1', etiqueta: 'B1', prompt_imagen: null, prompt_video: 'Living de noche. SHOT 1: el papá furioso con el celular: «¿Dos mil dólares?» HARD CUT. perfect lipsync.', iniciar: null, ingredientes: ['H98c7 MADRE FAMILIA'], adjuntos: [], copias: 1, modelo: 'omni', modo: 'Ingredientes', dur: '10 s', depende_de: ['c7-IMG-FAMILIA'], derivada_de: null, destino: BAJ + 'aroll/ad7-B1-1.mp4' },
] };
// (13-11) cola-v2-caja (copia de COLA_V2I): 2 imágenes iguales (con productoMentra.png) y 4 a-roll LP 8 s con «Iniciar» (el 4.º ×2;
// 0.7.2.19: en «Ingredientes», el `iniciar` = el ingrediente b5);
// después de la recarga, COLA_V2C2: 2 a-roll ×2 (entre los dos, Leandro cambia la duración a mano)
const aCaja = (n, copias) => ({ id: 'c5-aroll-v' + n, pieza: 'c5', carpeta: 'ad5', tipo: 'video_aroll', titulo: 'v' + n, etiqueta: 'v' + n, prompt_imagen: null,
  prompt_video: '[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Toma ' + n + ' de la caja."', iniciar: 'H75c4 B5', copias, modelo: 'lp', dur: '8 s', adjuntos: [], depende_de: [], derivada_de: null,
  destino: BAJ + 'aroll/ad5-v' + n + (copias > 1 ? '-{j}' : '-1') + '.mp4' });
const iCaja = (k, txt) => ({ id: 'c5-IMG-' + k, pieza: 'c5', carpeta: 'ad5', tipo: 'imagen', titulo: k, etiqueta: 'img' + k, prompt_imagen: txt, adjuntos: ['productoMentra.png'], depende_de: [], derivada_de: null, destino: 'Downloads/H98/ad5/c5-IMG-' + k + '.jpg' });
const COLA_V2C = { tanda: 'H98', origen: 'doc', piezas: { c5: 'ad5' }, bajarVideos: true, items: [
  iCaja('A', 'Frasco gotero Mentra sobre la mesa de la cocina, luz de mañana.'), iCaja('B', 'Frasco gotero Mentra en la mesa de luz, de noche.'),
  aCaja(1, 1), aCaja(2, 1), aCaja(3, 1), aCaja(4, 2)] };
const COLA_V2C2 = { tanda: 'H97', origen: 'doc', piezas: { c5: 'ad5' }, bajarVideos: true, items: [aCaja(5, 2), aCaja(6, 2)] };
// (14-11) cola-v2-angosto, fase 2: un a-roll en Brave angosto con el interruptor PRENDIDO de la corrida anterior
const COLA_V2A2 = { tanda: 'H97', origen: 'doc', piezas: { c5: 'ad5' }, bajarVideos: true, items: [aCaja(7, 1)] };
const CF = require(EXT + 'comun.js');
const ENV ={ ...process.env, COLA_FLOW_PUERTO: String(PUERTO), COLA_FLOW_HOME: CASA };
const cli = (...args) => new Promise((res) => execFile('python', ['-I', '-X', 'utf8', PUENTE, ...args], { env: ENV, windowsHide: true, timeout: 90e3, maxBuffer: 10e6 }, (e, so, se) => res({ code: e ? e.code || 1 : 0, out: String(so) + String(se) })));
const panel = (tipo, extra) => new Promise((res) => bgMsg.ls[0]({ type: 'orden', tipo, ...(extra || {}) }, {}, res));
const TODO_LOG = new Set();   // (0.7.0) cada renglón que pasó por store.log (el aviso llega en un setTimeout: todoLog() suma el de ahora)
chLs.push((ch) => { if (ch.log) (ch.log.newValue || []).forEach((l) => TODO_LOG.add(l)); });
const todoLog = () => [...new Set([...TODO_LOG, ...(store.log || [])])];
// (14-11 01:36 real, cola-v2-angosto) la mano por «sin sonido»: Leandro AGRANDA Brave y toca Seguir, sin tocar el interruptor (una vez
// por pedido: si la extensión vuelve a pedir con el ⚙ ya a la vista, no se contesta y la prueba se cae por tiempo)
const MANOS = [];
const manoMaqueta = async () => {
  const r = store.run || {};
  if (!ANGOSTO || r.estado !== 'espera' || !r.mano || !/silenciosos/.test(r.msg || '') || $('#ruedaMano')) return;
  MANOS.push(r.msg);
  anchar(true);
  nota('Leandro agrandó Brave');
  await esperar(300);
  const s = await panel('seguir');
  if (!(s && s.ok)) MANOS.push('seguir tras la mano: ' + JSON.stringify(s));   // (chequeo vive adentro de la corrida: sale en A1)
};

// ---------------- corrida
(async () => {
  let srv = null;
  const fallas = [];
  const chequeo = (ok, que) => { if (!ok) fallas.push(que); };
  try {
    if (MODO === 'paralelo' || MANO_PU) {   // (0.7.2.20) cola-v2-mano también: el puente de verdad
      srv = spawn('python', ['-I', '-X', 'utf8', PUENTE, 'servidor'], { env: ENV, windowsHide: true, stdio: 'ignore' });
      for (let i = 0; i < 40 && !(await cli('estado')).out.includes('Puente'); i++) await esperar(250);
    }
    // (0.6.1 v2q) los modos viejos prueban el camino de BAJAR: la opción, prendida · `cola-en-flow` = como viene (apagada)
    // (0.7.1 parte B) viene PRENDIDA (regla 03-11): cola-en-flow la APAGA a mano (el camino «los bajás vos» sigue igual)
    store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0], bajarVideos: MODO !== 'cola-en-flow', bajarImagenes: true };   // (0.7.2.13) también el camino de BAJAR la imagen elegida (viene apagado)
    W.chrome = chromeDe('ct');
    W.eval(fs.readFileSync(EXT + 'comun.js', 'utf8'));
    const SRC_CONTENT = fs.readFileSync(EXT + 'content.js', 'utf8');
    const SRC_TIRA = MODO === 'caja-error' ? require('./gancho.js').conGancho(SRC_CONTENT, require('./gancho.js').GANCHOS.tira) : null;   // (13-11)
    if (MODO === 'caja-error' && !SRC_TIRA) throw new Error('caja-error: content.js sin el ENGANCHE ponerPromptEnCaja');
    if (CAJA_M || ANGOSTO) nuevaInstancia(SRC_CONTENT);   // (13-11) en su instancia: la recarga (F5) de la fase 2 la mata y arranca otra
    else W.eval(SRC_TIRA || SRC_CONTENT);
    await esperar(400);
    const S = storage.local;
    const promptsImg = () => (store.cola ? store.cola.items : []).filter((i) => i.prompt_imagen).map((i) => i.prompt_imagen);
    if (MODO === 'iniciar') {   // (0.7.0) ⚠ «Iniciar» (fotograma, es-419) ≠ «Iniciar generación» (ENVIAR: gasta) ≠ la casita
      for (let i = 0; i < 40 && !(W.ColaFlowLeer && W.ColaFlowLeer.listo()); i++) await esperar(100);
      const LEER = W.ColaFlowLeer;
      const env = $('[aria-label="Iniciar generación"]');
      const cual = () => { const b = LEER.botonInicio(); return b ? '«' + b.textContent + '»' + (b.getAttribute('aria-label') ? ' (aria-label «' + b.getAttribute('aria-label') + '»)' : '') : 'ninguno'; };
      let ini = $('#inicio');
      chequeo(LEER.botonInicio() === ini, '«' + L.inicio + '» vacío: tomó ' + cual());
      ini.innerHTML = `<img src="https://flow.google.com/asb/prod1=s128">${L.inicio}`;
      chequeo(LEER.botonInicio() === ini, '«' + L.inicio + '» con su imagen: tomó ' + cual());
      // sin el del fotograma: el de ENVIAR no sale con NINGÚN texto (ni el del fotograma), ni otro botón que diga «Iniciar generación»
      ini.remove();
      for (const t of ['arrow_forward', 'Inicio', 'Iniciar', 'arrow_forward Inicio', 'arrow_forward Iniciar', 'Iniciar generación', 'arrow_forward Iniciar generación']) {
        env.textContent = t;
        chequeo(LEER.botonInicio() === null, `el botón de ENVIAR con el texto «${t}»: tomó ${cual()}`);
      }
      env.textContent = 'arrow_forward';
      for (const t of ['Iniciar generación', 'arrow_forward Iniciar generación', 'send Iniciar generación', 'Iniciar ahora', 'Inicio de la escena']) {
        const b = d.createElement('button');
        b.textContent = t;
        $('#composer').append(b);
        chequeo(LEER.botonInicio() === null, `un botón «${t}» (sin aria-label): tomó ${cual()}`);
        b.remove();
      }
      // la casita: aria-label «Inicio» (es) / «Página principal» (es-419), innerText «home» (y, por si un día, «home Inicio»)
      const CASAS = [['Inicio', 'home'], ['Página principal', 'home'], ['Inicio', 'home Inicio'], ['Página principal', 'home Iniciar']];
      for (const [a, t] of CASAS) {
        const b = d.createElement('button');
        b.setAttribute('aria-label', a);
        b.textContent = t;
        d.body.prepend(b);
        chequeo(LEER.botonInicio() === null, `la casita (aria-label «${a}», «${t}»): tomó ${cual()}`);
        b.remove();
      }
      const fb = d.createElement('flow-batch-info');   // ext.no_tocar_css
      fb.innerHTML = `<button>${L.inicio}</button>`;
      d.body.append(fb);
      chequeo(LEER.botonInicio() === null, 'el «' + L.inicio + '» de flow-batch-info: tomó ' + cual());
      // y con TODO eso a la vez (la casita primero, el de enviar diciendo «Iniciar») vuelve el del fotograma: es ése y no otro
      const casa = d.createElement('button');
      casa.setAttribute('aria-label', CASAS[2][0]);
      casa.textContent = 'home ' + L.inicio;
      d.body.prepend(casa);
      env.textContent = 'arrow_forward ' + L.inicio;
      ini = d.createElement('button');
      ini.id = 'inicio';
      ini.textContent = L.inicio;
      $('#chips').after(ini);
      chequeo(LEER.botonInicio() === ini, 'con la casita, el de enviar y flow-batch-info a la vez: tomó ' + cual());
      chequeo(ENVIOS.length === 0 && !NOTAS.some((n) => /NO REAL|TRAMPA/.test(n)), 'se tocó algo: ' + ENVIOS.length + ' envíos · ' + NOTAS.join(' | '));
      if (L.nueva) console.log('DOM', L.nombre);
      console.log(`VEREDICTO ${MODO} ${fallas.length ? 'FALLA' : 'OK'} · botonInicio (${L.inicio})` + (fallas.length ? '\n  - ' + [...new Set(fallas)].slice(0, 12).join('\n  - ') : ''));
      return;
    }
    let carpeta = '';
    if (MODO === 'paralelo') {
      for (let i = 0; i < 40 && !store.puenteClave; i++) await esperar(250);
      chequeo(store.puenteClave && store.puenteClave === fs.readFileSync(path.join(CASA, 'clave.txt'), 'utf8').trim(), 'emparejar: la clave no llegó a la extensión');
      fs.writeFileSync(path.join(TMP, 'broll.txt'), BROLL);
      fs.writeFileSync(path.join(TMP, 'ugc.txt'), UGC);
      fs.writeFileSync(path.join(TMP, 'sujeto.png'), Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==', 'base64'));
      let r = await cli('broll', path.join(TMP, 'broll.txt'), '--esperar', '20');
      chequeo(r.code === 0 && r.out.includes('✓ cargar_broll'), 'CLI broll: ' + r.out.trim().slice(0, 200));
      r = await cli('ugc', path.join(TMP, 'ugc.txt'), '--subir', path.join(TMP, 'sujeto.png'), '--esperar', '20');
      chequeo(r.code === 0 && r.out.includes('sumada'), 'CLI ugc (sumada): ' + r.out.trim().slice(0, 200));
      r = await cli('ajustes', '--a-la-vez', '3', '--esperar', '20');
      chequeo(r.code === 0, 'CLI ajustes: ' + r.out.trim().slice(0, 200));
      const items = store.cola.items;
      [items[0], items[2]].forEach((i) => FAV.add(i.prompt_imagen));
      r = await cli('empezar', '--esperar', '20');
      chequeo(r.code === 0, 'CLI empezar: ' + r.out.trim().slice(0, 200));
    } else {
      if (MODO === 'cola' || MODO === 'cola-en-flow' || V2C) {
        await CF.cargarCola(S, { cola: OMADRE || MNO ? COLA_V2M : LON ? COLA_V2L : INI || OMNI1080 ? COLA_V2I : CAJA_M ? COLA_V2C : V2C ? COLA_V2 : COLA });
      } else {
        await CF.cargarPegado(S, { tipo: 'broll', texto: CORTOS.includes(MODO) ? BROLL.split('\n\n')[0] : BROLL, carpeta: MODO === 'abajo' ? 'H29/ad2' : '' });
        await CF.cargarPegado(S, { tipo: 'ugc', texto: UGC.split('\n\n')[0], imagen: 'sujeto', carpeta: MODO === 'abajo' ? 'H29/ad2' : '' });
      }
      promptsImg().forEach((p, i) => { if (MODO !== 'abajo' || i !== 1) FAV.add(p); });
      await CF.ajustarCfg(S, { a_la_vez: 3 });
      const r = await panel('empezar');
      chequeo(r && r.ok, 'empezar: ' + JSON.stringify(r));
    }
    carpeta = store.cola.items[0].base || '';
    // esperar el final; la elección que no es ❤ va por el puente (paralelo) o por el panel (abajo)
    const t0 = Date.now();
    let eligio = false;
    let insignia = false;
    while (!['terminado', 'frenado', ...(PAUSA ? ['pausa'] : []), ...(FALTA || MANO_PU ? ['espera'] : [])].includes((store.run || {}).estado) && Date.now() - t0 < 170e3) {
      await esperar(400);
      await manoMaqueta();
      if ([...d.documentElement.querySelectorAll('[data-cola-flow]')].some((b) => /·\d/.test(b.textContent) && b.style.display !== 'none')) insignia = true;
      const ops = ((store.opciones || {}).items || []).filter((o) => !FAV.has((store.cola.items.find((i) => i.id === o.id) || {}).prompt_imagen));
      if (ops.length && !eligio) {
        eligio = true;
        if (MODO === 'paralelo') {
          // «Claude elige» APAGADO (estándar): el CLI no elige; (0.7.2.16, Leandro 12-11 «claude hace todo») Claude lo prende con la CLI
          let r = await cli('elegir', ops[0].id, '3', '--esperar', '20');
          chequeo(r.code === 1 && r.out.includes('Claude elige: apagado en el panel'), 'CLI elegir con el botón apagado: ' + r.out.trim().slice(0, 200));
          r = await cli('claude-elige', 'si', '--esperar', '20');
          chequeo(r.code === 0 && r.out.includes('✓ claude_elige') && store.claudeElige === true, '0.7.2.16: la CLI no prendió «Claude elige»: ' + r.out.trim().slice(0, 200));
          for (let i = 0; i < 30; i++) { try { if (JSON.parse((await cli('estado', '--json')).out).claude_elige) break; } catch (e) { /* sin foto */ } await esperar(300); }
          // (0.7.2.20, Leandro 15-11) por su id CORTO (la etiqueta del panel, «B02»): el ✓ dice el id entero
          const corto = CF.etiqueta(ops[0]);
          r = await cli('elegir', corto, '3', '--esperar', '20');
          chequeo(r.code === 0 && corto !== ops[0].id && r.out.includes('"item": "' + ops[0].id + '"'), 'CLI elegir «' + corto + '» (id corto, botón prendido): ' + r.out.trim().slice(0, 200));
        } else {
          const r = await panel('elegir', { item: ops[0].id, n: 3 });
          chequeo(r && r.ok, 'elegir por el panel: ' + JSON.stringify(r));
        }
      }
    }
    // (0.7.2.20) cola-v2-mano: con la corrida PARADA en la mano, todo lo del puente contesta (antes: «en_cola» para siempre y `estado`
    // sólo decía «tareas en cola N»). Lo de esp11-CASA (15-11): `alternar` del ítem de la mano y después `pausa`
    if (MANO_PU) {
      for (let i = 0; i < 40 && !store.puenteClave; i++) await esperar(250);
      for (let i = 0; i < 50 && !(store.run || {}).mano; i++) await esperar(200);
      const r0 = store.run || {};
      chequeo(r0.estado === 'espera' && r0.mano === true && /h NADIE\(99\)\.png/.test(r0.msg || ''), 'M0 la corrida no pidió la mano por el adjunto: ' + r0.estado + ' · ' + (r0.msg || ''));
      const corto = (r) => 'código ' + r.code + ' · ' + r.out.trim().slice(0, 300);
      const seg = (t) => ((Date.now() - t) / 1000).toFixed(1) + ' s';
      // M1 `alternar` de OTRO ítem: va a la cola de pedidos, que espera al loop (parado en la mano) → contesta igual, con la verdad
      let t = Date.now();
      let r = await cli('alternar', 'c1-aroll-b2', '--esperar', '25');
      const m1 = seg(t);
      chequeo(r.code === 0 && r.out.includes('✓ alternar') && r.out.includes('aceptada, se aplica cuando el loop vuelva'), 'M1 `alternar` de otro ítem durante la mano (' + m1 + '): ' + corto(r));
      // M2 `alternar` del ítem de la mano (lo de esp11-CASA): se saltea y la mano queda resuelta, ya
      t = Date.now();
      r = await cli('alternar', 'c1-IMG-Profe', '--esperar', '25');
      const m2 = seg(t);
      chequeo(r.code === 0 && r.out.includes('✓ alternar') && r.out.includes('"mano_resuelta": true'), 'M2 `alternar` del ítem de la mano (' + m2 + '): ' + corto(r));
      for (let i = 0; i < 25 && (store.run || {}).mano; i++) await esperar(200);
      chequeo(!(store.run || {}).mano && ['saltear', 'salteado'].includes(((store.prog || {})['c1-IMG-Profe'] || {}).estado), 'M2 la mano no quedó resuelta: run ' + JSON.stringify(store.run || {}).slice(0, 200) + ' · Profe ' + JSON.stringify((store.prog || {})['c1-IMG-Profe'] || {}).slice(0, 200));
      chequeo(todoLog().some((l) => l.includes('c1-IMG-Profe → saltear mientras esperaba tu mano (Claude, puente)')), 'M2 sin el renglón «… mientras esperaba tu mano (Claude, puente)» en el registro');
      // M3 `pausa` (lo 2.º de esp11-CASA): contesta y la corrida queda en pausa
      r = await cli('pausa', '--esperar', '25');
      chequeo(r.code === 0 && r.out.includes('✓ pausa'), 'M3 `pausa` tras la mano: ' + corto(r));
      for (let i = 0; i < 100 && (store.run || {}).estado !== 'pausa'; i++) await esperar(300);
      chequeo((store.run || {}).estado === 'pausa', 'M3 la corrida no quedó en pausa: ' + JSON.stringify(store.run || {}).slice(0, 200));
      // M4 el `alternar` de M1 se aplicó cuando el loop volvió, y lo dice el registro
      chequeo(['saltear', 'salteado'].includes(((store.prog || {})['c1-aroll-b2'] || {}).estado) && todoLog().some((l) => l.includes('↳ alternar c1-aroll-b2 (aceptada antes) se aplicó: ok')), 'M4 el `alternar` aceptado durante la mano no se aplicó después: ' + JSON.stringify((store.prog || {})['c1-aroll-b2'] || {}).slice(0, 160) + ' · ' + todoLog().filter((l) => l.includes('↳')).join(' | '));
      // M5 `estado`: ninguna tarea trabada, nada en cola (la foto llega en el próximo tick)
      await esperar(2500);
      r = await cli('estado', '--json');
      let fe = {};
      try { fe = JSON.parse(r.out); } catch (e) { /* lo dice el chequeo */ }
      chequeo(fe.puente && !fe.puente.tarea_trabada && fe.puente.tareas_en_cola === 0, 'M5 `estado` con algo trabado o en cola: ' + (fe.puente ? JSON.stringify(fe.puente).slice(0, 300) : r.out.slice(0, 300)));
      // (0.7.2.20, Leandro 15-11 «acceso completo») P1–P5: los controles del panel por la CLI de verdad. Sin la llave ✗; con
      // `--lo-pidio-leandro` ✓ y su renglón «(Claude, puente, lo pidió Leandro)» en el registro
      // P1 «Bajar videos» con la corrida viva (en pausa): sin la llave, no (las dos llaves: el puente y la extensión)
      r = await cli('ajustes', '--bajar-videos', 'no', '--esperar', '20');
      chequeo(r.code !== 0 && r.out.includes('✗') && store.cfg.bajarVideos === true, 'P1 `ajustes --bajar-videos no` SIN la llave con la corrida viva: ' + corto(r) + ' · cfg ' + JSON.stringify(store.cfg));
      // P2 con la llave: «Bajar videos» y «A la vez» (los dos los cambia el panel en vivo)
      r = await cli('ajustes', '--bajar-videos', 'no', '--a-la-vez', '2', '--lo-pidio-leandro', '--esperar', '20');
      chequeo(r.code === 0 && r.out.includes('✓ ajustes') && store.cfg.bajarVideos === false && store.cfg.aLaVez === 2, 'P2 `ajustes --bajar-videos no --a-la-vez 2 --lo-pidio-leandro`: ' + corto(r) + ' · cfg ' + JSON.stringify(store.cfg));
      chequeo(todoLog().some((l) => l.includes('⬇ Bajar videos: no · ⚙ A la vez: 2 (Claude, puente, lo pidió Leandro)')), 'P2 sin el renglón «⬇ Bajar videos: no · ⚙ A la vez: 2 (Claude, puente, lo pidió Leandro)»');
      // P3 la pausa del puente la levanta el puente (sin llave); después Leandro toca Pausa en el PANEL (sólo panel) → `seguir` ✗
      r = await cli('seguir', '--esperar', '25');
      chequeo(r.code === 0 && r.out.includes('✓ seguir'), 'P3 `seguir` tras la pausa del puente: ' + corto(r));
      for (let i = 0; i < 50 && (store.run || {}).estado === 'pausa'; i++) await esperar(200);
      const rp = await panel('pausa');
      for (let i = 0; i < 50 && !(store.run || {}).soloPanel; i++) await esperar(200);
      await esperar(2500);   // la foto con `solo_panel` (la 2.ª llave, la del puente)
      r = await cli('seguir', '--esperar', '20');
      chequeo((store.run || {}).soloPanel && r.code !== 0 && r.out.includes('PAUSA SÓLO PANEL'), 'P3 `seguir` SIN la llave sobre la Pausa del panel: ' + corto(r) + ' · panel ' + JSON.stringify(rp) + ' · run ' + JSON.stringify(store.run || {}).slice(0, 200));
      // P4 con la llave: sigue, y el registro lo dice
      r = await cli('seguir', '--lo-pidio-leandro', '--esperar', '25');
      chequeo(r.code === 0 && r.out.includes('✓ seguir'), 'P4 `seguir --lo-pidio-leandro` sobre la Pausa del panel: ' + corto(r));
      for (let i = 0; i < 50 && (store.run || {}).soloPanel; i++) await esperar(200);
      chequeo(!(store.run || {}).soloPanel && todoLog().some((l) => /Seguir tras: .*\(Claude, puente, lo pidió Leandro\)/.test(l)), 'P4 la pausa sólo-panel no se levantó o sin «Seguir tras: … (Claude, puente, lo pidió Leandro)»: ' + JSON.stringify(store.run || {}).slice(0, 200));
      // M6 `frenar`
      r = await cli('frenar', '--esperar', '25');
      chequeo(r.code === 0 && r.out.includes('✓ frenar'), 'M6 `frenar`: ' + corto(r));
      for (let i = 0; i < 100 && (store.run || {}).estado !== 'frenado'; i++) await esperar(300);
      chequeo((store.run || {}).estado === 'frenado', 'M6 no quedó frenada: ' + JSON.stringify(store.run || {}).slice(0, 200));
      chequeo(!NOTAS.some((n) => /^drop /.test(n)), 'M subió un archivo (nunca)');
      // P5 «Vaciar lista» (frenada): sin la llave ✗; con la llave ✓ (la lista, el progreso y el registro se van; queda su renglón)
      await esperar(2500);   // la foto con la corrida frenada
      r = await cli('vaciar', '--esperar', '20');
      chequeo(r.code !== 0 && r.out.includes('✗') && store.cola, 'P5 `vaciar` SIN la llave: ' + corto(r));
      r = await cli('vaciar', '--lo-pidio-leandro', '--esperar', '20');
      chequeo(r.code === 0 && r.out.includes('✓ vaciar') && !store.cola && !store.prog, 'P5 `vaciar --lo-pidio-leandro`: ' + corto(r) + ' · cola ' + !!store.cola);
      chequeo((store.log || []).some((l) => l.includes('🗑 Lista vaciada') && l.includes('(Claude, puente, lo pidió Leandro)')), 'P5 sin «🗑 Lista vaciada … (Claude, puente, lo pidió Leandro)»: ' + JSON.stringify(store.log || []).slice(0, 200));
      console.log('MANO: `alternar` de otro ítem ' + m1 + ' · `alternar` del de la mano ' + m2);
    }
    // (13-11) cola-v2-caja, fase 2: la RECARGA (F5). La instancia vieja muere; la página queda como la deja Flow (la caja vacía, los
    // ajustes como estaban) y arranca otra instancia (sin memoria). Otra cola (2 a-roll ×2): entre los dos, Leandro cambia la duración
    const FASE1 = { estado: (store.run || {}).estado, envios: ENVIOS.length, prog: clone(store.prog || {}), items: clone((store.cola || {}).items || []) };
    if ((CAJA_M || ANGOSTO) && FASE1.estado === 'terminado') {
      const viejo = W.ColaFlowLeer;
      if (ANGOSTO) { anchar(false); nota('Brave angosto otra vez'); }
      INST.actual.matar();
      $('.ProseMirror').textContent = '';
      $('#chips').innerHTML = '';
      $('#inicio').innerHTML = L.inicio;
      for (const s of ['#aj', '#mm', '#mt', '#panel-cuenta']) if ($(s)) $(s).hidden = true;
      [...d.querySelectorAll('#lb, [data-cola-flow]')].forEach((x) => x.remove());
      nota('RECARGA (F5)');
      await esperar(2500);   // su revisaHuerfano (cada 2 s) la da por muerta
      delete W.__colaFlow2;
      nuevaInstancia(SRC_CONTENT);
      for (let i = 0; i < 80 && !(W.ColaFlowLeer && W.ColaFlowLeer !== viejo && W.ColaFlowLeer.listo()); i++) await esperar(100);
      const rc = await CF.cargarCola(S, { cola: ANGOSTO ? COLA_V2A2 : COLA_V2C2 });
      chequeo(rc && rc.ok, 'fase 2: cargarCola: ' + JSON.stringify(rc));
      let re = null;
      for (let i = 0; i < 20 && !(re && re.ok); i++) { re = await panel('empezar'); if (!(re && re.ok)) await esperar(500); }
      chequeo(re && re.ok, 'fase 2: empezar: ' + JSON.stringify(re));
      const t1 = Date.now();
      await esperar(1500);
      while (!['terminado', 'frenado', 'pausa'].includes((store.run || {}).estado) && Date.now() - t1 < 120e3) { await esperar(400); await manoMaqueta(); }
    }
    const run = store.run || {};
    const prog = store.prog || {};
    const items = ((store.cola || {}).items || []).filter((i) => i.tipo !== 'imagen_fija');   // (0.7.2.20) cola-v2-mano termina con `vaciar`
    // ---- VERDAD: cada archivo es de SU envío; cada video salió de SU imagen elegida
    const porPromptV = new Map(items.map((i) => [i.prompt_video, i.id]));
    const porPromptI = new Map(items.map((i) => [i.prompt_imagen, i.id]));
    let malos = 0;
    for (const b of V2C ? [] : BAJADO) {   // (0.7.2.18) cola-v2: sus nombres finales se miran abajo
      const id = (/([^/]+?)__v\d+\.\w+$/.exec(b.final) || [0, '?'])[1];
      const deVerdad = b.verdad && (b.verdad.video ? porPromptV.get(b.verdad.prompt) : porPromptI.get(b.verdad.prompt));
      if (deVerdad !== id) { malos++; fallas.push(`ARCHIVO EQUIVOCADO ${b.final} es de ${deVerdad}`); }
    }
    for (const e of ENVIOS.filter((x) => x.video && !V2C)) {
      const it = items.find((i) => i.prompt_video === e.prompt);
      if (!it) { fallas.push('video enviado con un prompt desconocido: ' + e.prompt.slice(0, 40)); continue; }
      // (0.7.2.16, Leandro 12-11) SÓLO el LP (antes, 0.7.1 parte B: el más barato que cumple, que con el LP a 0 también era el LP)
      const esp = 'Veo 3.1 - Lite [Lower Priority]';
      chequeo(e.modelo === esp && e.x3 && e.r916, `${it.id}: video ${e.modelo} ${e.res || ''} x3=${e.x3} 9:16=${e.r916} (esperaba ${esp})`);
      if (it.tipo === 'video_broll') {
        const v = VERDAD.get(e.inicio) || {};
        chequeo(e.modo === 'Fotogramas' && v.prompt === it.prompt_imagen, `${it.id}: «Inicio» = ${e.inicio} (${(v.prompt || '?').slice(0, 30)}), modo ${e.modo}`);
        if (ELEGIDA.has(it.prompt_imagen)) chequeo(e.inicio === ELEGIDA.get(it.prompt_imagen), `${it.id}: «Inicio» no es la del ❤`);
        chequeo(e.dur === (it.dur || '8 s'), `${it.id}: duración ${e.dur} (pedí ${it.dur || '8 s'})`);   // (0.7.2.17 A5: b-roll 8 s, Leandro/procedimiento 10-11)
      } else {
        chequeo(e.modo === 'Ingredientes' && e.dur === '8 s', `${it.id}: a-roll ${e.modo} ${e.dur}`);
        const suj = it.origen === 'ugc' ? (it.imagen && it.imagen.subida ? 'up1' : 'suj0') : ELEGIDA.get((COLA.items[0] || {}).prompt_imagen);
        chequeo(e.chips[0] === suj, `${it.id}: imagen del sujeto ${e.chips[0]} (esperaba ${suj})`);
        chequeo(e.chips.length === (/mentra|gotero/i.test(it.prompt_video) ? 2 : 1), `${it.id}: ${e.chips.length} ingredientes`);
      }
    }
    const nEnvios = (v) => ENVIOS.filter((e) => e.video === v).length;
    const resumenLinea = `envíos img ${nEnvios(false)} vid ${nEnvios(true)} · a la vez máx ${maxVuelo} · ${BAJADO.length} archivos · ${malos} equivocados`;
    if (['paralelo', 'cola', 'abajo', 'rehace', 'rehace-prompt'].includes(MODO)) {
      chequeo(run.estado === 'terminado', 'no terminó: ' + run.estado + ' ' + (run.msg || ''));
      for (const it of items) chequeo((prog[it.id] || {}).estado === 'hecho', `${it.id}: ${(prog[it.id] || {}).estado} ${(prog[it.id] || {}).error || ''}`);
      const esperados = items.reduce((n, i) => n + (i.tipo === 'imagen' ? 1 : 3), 0);
      chequeo(BAJADO.length === esperados, `bajó ${BAJADO.length} de ${esperados}`);
      chequeo(nEnvios(true) === items.filter((i) => i.tipo !== 'imagen').length, 'videos enviados de más o de menos');
      chequeo(nEnvios(false) === items.filter((i) => i.prompt_imagen).length, 'imágenes enviadas de más o de menos');
      if (!REHACE) chequeo(maxVuelo >= 3, 'nunca hubo 3 a la vez (máx ' + maxVuelo + ')');
      // (28-10 F0) el aviso sale DESPUÉS de estado=terminado (content.js: setRun → log(fin) → manifiestosCorrida → avisar → bg() al SW): bajo carga (suite con --j 2) llegaba tarde → se ESPERA (10 s)
      for (let i = 0; i < 40 && !AVISOS.some((a) => a.id === 'colaflow-terminado'); i++) await esperar(250);
      chequeo(AVISOS.some((a) => a.id === 'colaflow-terminado'), 'sin aviso de «terminó»');
      for (const it of items) { const p = prog[it.id] || {}; chequeo(p.t_inicio && p.t_fin && (p.t_vid_enviada || p.t_img_enviada) && p.t_bajado, it.id + ': faltan horas'); }
    }
    if (MODO === 'paralelo') {
      chequeo(insignia, 'no vi las insignias «B0N·k»');
      chequeo(AVISOS.some((a) => a.id === 'colaflow-eleccion'), 'sin aviso de «elegí»');
      chequeo(NOTAS.includes('drop sujeto.png'), 'no subió la foto del sujeto');
      await esperar(2500);   // la última foto llega al puente en el próximo tick
      const st = await cli('estado', '--json');
      let f = {};
      try { f = JSON.parse(st.out); } catch (e) { fallas.push('estado --json no es JSON: ' + st.out.slice(0, 200)); }
      chequeo((f.items || []).length === 5 && (f.items || []).every((i) => i.horas && i.horas.envio_video && i.horas.videos_listos && i.horas.bajado && i.variantes.length === 3), '/estado: faltan horas o variantes');
      const man = fs.readdirSync(path.join(DESCARGAS, carpeta)).filter((x) => x.startsWith('_cola-flow-'));
      chequeo(man.length === 1, 'manifiesto de la corrida: ' + man.join(','));
      if (man.length) {
        const m = JSON.parse(fs.readFileSync(path.join(DESCARGAS, carpeta, man[0]), 'utf8'));
        chequeo(m.archivos.length === 15 && m.archivos.every((a) => a.prompt_video && (a.tipo === 'video_aroll' || a.prompt_imagen)), 'manifiesto sin los 15 archivos con su prompt completo');
      }
      const ti = await cli('tiempos', carpeta, '--raiz', DESCARGAS);
      chequeo(/min por clip/.test(ti.out), 'tiempos: ' + ti.out.slice(-300));
      console.log(ti.out.trim().split('\n').slice(-2).join('\n'));
    }
    if (MODO === 'cola') {
      chequeo(BAJADO.every((b) => /^H99\/ad9\/_variantes\/c9-[\w-]+__v\d\.(mp4|png)$/.test(b.final)), 'nombres de cola: ' + BAJADO.map((b) => b.final).join(' '));
      const dir = path.join(DESCARGAS, 'H99', '_flow', 'extension');
      const ms = fs.existsSync(dir) ? fs.readdirSync(dir) : [];
      chequeo(items.every((i) => ms.includes(i.id + '.json')) && ms.some((x) => x.startsWith('_corrida-')), 'manifiestos de cola: ' + ms.join(','));
      if (ms.includes('c9-HOOK.json')) {
        const m = JSON.parse(fs.readFileSync(path.join(dir, 'c9-HOOK.json'), 'utf8'));
        chequeo(m.variantes.length === 3 && m.horas.envio_video && m.horas.videos_listos && m.a_la_vez === 3, 'manifiesto c9-HOOK sin horas/variantes');
      }
    }
    // (0.7.2.19, Leandro 15-11 «NUNCA FOTOGRAMA CON A-ROLL») R1 en TODO envío de video de la cola del doc (los 7 modos cola-v2*): a-roll
    // (no omni) → Vídeo · «Ingredientes», «Inicio» vacío y su imagen como chip en la caja · b-roll y pizarra (omni) → «Fotogramas» con su
    // imagen en «Inicio» · «Inicio» no se toca fuera de Vídeo · Fotogramas. La regla escrita acá, no la de CF.modoVideo (la que se prueba)
    if (V2C) {
      const deCola = new Map([COLA_V2, COLA_V2I, COLA_V2C, COLA_V2C2, COLA_V2A2, COLA_V2L, COLA_V2M].flatMap((c) => c.items).filter((i) => i.prompt_video).map((i) => [i.prompt_video, i]));
      for (const e of ENVIOS.filter((x) => x.video)) {
        const it = deCola.get(e.prompt);
        if (!it) { chequeo(false, 'R1 un video que no es de la cola: ' + JSON.stringify(e).slice(0, 200)); continue; }
        // (15-11 H77 VELIA) Omni con modo «Ingredientes» = Ingredientes; sin modo (la pizarra faceless), Fotogramas
        const fotos = it.tipo === 'video_broll' || (CF.norm(String(it.modelo || '')) === 'omni' && CF.norm(String(it.modo || '')) !== 'ingredientes');
        chequeo(fotos ? e.modo === 'Fotogramas' && !!e.inicio : e.modo === 'Ingredientes' && !e.inicio && e.chips.length > 0,
          'R1 ' + it.id + (fotos ? ' (b-roll/pizarra: Fotogramas con «Inicio»)' : ' (a-roll: Ingredientes, chip en la caja, «Inicio» vacío)') + ': ' + JSON.stringify(e).slice(0, 260));
      }
      chequeo(!NOTAS.includes('tocó «Inicio» fuera de Vídeo · Fotogramas'), 'R1 tocó «Inicio» fuera de Vídeo · Fotogramas ×' + NOTAS.filter((n) => n === 'tocó «Inicio» fuera de Vídeo · Fotogramas').length);
    }
    if (V2C && !FALTA && !INI && !OMNI1080 && !CAJA_M && !MANO_PU && !LON && !OMADRE && !MNO) {   // (0.7.2.18) la cola del doc, de punta a punta (0.7.2.20: cola-v2-ren también)
      const I = Object.fromEntries(COLA_V2.items.map((i) => [i.id.split('-').slice(-1)[0], i]));   // Profe, Sangre, b1, b2, B1
      // (14-11) cola-v2-angosto: esto mira la FASE 1 (la cola del doc); la fase 2 (el a-roll tras la recarga) se mira aparte (A2)
      const [runF, progF, itemsF] = ANGOSTO ? [{ estado: FASE1.estado, msg: '' }, FASE1.prog, FASE1.items.filter((i) => i.tipo !== 'imagen_fija')] : [run, prog, items];
      chequeo(runF.estado === 'terminado', 'no terminó: ' + runF.estado + ' ' + (runF.msg || ''));
      for (const it of itemsF) chequeo((progF[it.id] || {}).estado === 'hecho', `${it.id}: ${(progF[it.id] || {}).estado} ${(progF[it.id] || {}).error || ''}`);
      chequeo(!NOTAS.some((n) => /^drop /.test(n)), 'C1 subió un archivo (nunca): ' + NOTAS.filter((n) => /^drop /.test(n)).join(' '));
      // (13-11 H76 c1-B18/B21) los ingredientes de la imagen se sacan con el motor en IMAGEN, antes de pasar a Vídeo: nunca caen en un fotograma
      chequeo(!NOTAS.includes('arrastró un ingrediente a Vídeo'), 'C7 un ingrediente de la imagen cayó en un fotograma de Vídeo (×'
        + NOTAS.filter((n) => n === 'arrastró un ingrediente a Vídeo').length + ')');
      const img = (it) => ENVIOS.find((e) => !e.video && e.prompt === it.prompt_imagen) || {};
      // (captura 13-11) por su nombre ENTERO (con la extensión) y la opción IGUAL, no la 1.ª preseleccionada («Copia de h DANIEL(36).png»)
      chequeo(NOTAS.includes('buscó «h DANIEL(36).png»') && (img(I.Profe).chips || []).includes('dan36') && !(img(I.Profe).chips || []).includes('dan36c') && (img(I.Profe).chips || []).includes('prod1'), 'C1 adjuntos por nombre EXACTO (la búsqueda de recursos): madre con ' + JSON.stringify(img(I.Profe).chips) + ' · ' + NOTAS.filter((n) => /^buscó/.test(n)).join(' '));
      chequeo((img(I.Sangre).chips || [])[0] === ELEGIDA.get(I.Profe.prompt_imagen), 'C3 la derivada no salió de la madre elegida: ' + JSON.stringify(img(I.Sangre).chips));
      for (const it of [I.Profe, I.Sangre, I.B1]) chequeo(todoLog().some((l) => l.includes(it.id) && l.includes('«' + it.ren + '»')), 'C2 no dice el nombre que le falta a ' + it.id + ' («' + it.ren + '»)');
      for (const it of [I.Profe, I.Sangre, I.B1]) chequeo(NOTAS.includes('renombrada ' + it.ren), 'C2 sin renombrar a «' + it.ren + '»: ' + NOTAS.filter((n) => /renombr/.test(n)).join(' | '));
      chequeo(((progF[I.Profe.id] || {}).elegida || {}).titulo === I.Profe.ren, 'C2 la elegida no quedó con su nombre: ' + JSON.stringify((progF[I.Profe.id] || {}).elegida));
      const vids = (it) => ENVIOS.filter((e) => e.video && e.prompt === it.prompt_video);
      const LP = 'Veo 3.1 - Lite [Lower Priority]';
      const [b1] = vids(I.b1);
      // (0.7.2.19) en «Ingredientes»: la madre (su `iniciar`) como chip en la caja + el producto (el prompt nombra el gotero de Mentra y
      // ext.producto_en_aroll lo pide), en ese orden y nada más; «Inicio» vacío
      const prodB1 = SELJ.ext.producto_en_aroll && new RegExp(SELJ.ext.producto_regex || 'mentra', 'i').test(I.b1.prompt_video) ? ['prod1'] : [];
      const chipsB1 = JSON.stringify([ELEGIDA.get(I.Profe.prompt_imagen), ...prodB1]);
      chequeo(b1 && b1.modo === 'Ingredientes' && b1.inicio === '' && JSON.stringify(b1.chips) === chipsB1 && b1.x === 'x2' && b1.modelo === LP && b1.dur === '8 s' && vids(I.b1).length === 1, 'C5 a-roll b1 (Ingredientes · ' + chipsB1 + ' en la caja · «Inicio» vacío · ×2 · LP · 8 s): ' + JSON.stringify(vids(I.b1)));
      const iOff = todoLog().findIndex((l) => /🔇 «Proporcionar vídeos silenciosos» APAGADO/.test(l));
      const iB1 = todoLog().findIndex((l) => /Video enviado · c1-aroll-b1/.test(l));
      if (!TARJ && !ANGOSTO) {
        chequeo(iOff >= 0 && iB1 >= 0 && iOff < iB1, 'C4 no decidió «sin sonido» APAGADO antes del 1.er a-roll: ' + todoLog().filter((l) => /sin sonido|Video enviado/.test(l)).join(' | ').slice(0, 300));
        chequeo(b1 && b1.sinSonido === false && NOTAS.indexOf('sin sonido OFF') >= 0, 'C4 «sin sonido» APAGADO en Flow antes del 1.er a-roll: ' + JSON.stringify(b1) + ' · ' + NOTAS.filter((n) => /sonido|interruptor|⚙/.test(n)).join(' | '));
      } else {   // (14-11) sin ninguna puerta antes del error (venía APAGADO y ninguna corrida lo prendió): el a-roll sale como está, con UN aviso
        chequeo(b1 && b1.sinSonido === false && todoLog().filter((l) => /No veo el ⚙/.test(l)).length === 1, 'T1 a-roll sin puerta: sale APAGADO con UN aviso: ' + JSON.stringify(b1) + ' · ' + todoLog().filter((l) => /No veo el ⚙/.test(l)).length + ' avisos');
      }
      // (14-11, registro 01:34) el ⋮ de arriba NO trae «Ajustes» (angosto y ancho): no se abre nunca (era un clic de más en Flow)
      chequeo(!NOTAS.includes('abrió el ⋮ de arriba'), 'T2 abrió el ⋮ de arriba (no trae «Ajustes»): ×' + NOTAS.filter((n) => n === 'abrió el ⋮ de arriba').length);
      chequeo(!NOTAS.some((n) => /^tocó «.*» del ⋮$|^(⚙|link configuración|interruptor): CLIC NO REAL/.test(n)), 'P0 tocó otro ítem del ⋮ o un clic no real: ' + NOTAS.filter((n) => /del ⋮|NO REAL/.test(n)).join(' | '));
      if (CFG419) chequeo(NOTAS.includes('sin sonido OFF') && NOTAS.includes('sin sonido ON'), 'P1 es-419: ⚙ «Configuración» y «Generar videos sin sonido» (APAGADO y PRENDIDO): ' + NOTAS.filter((n) => /sonido|⚙/.test(n)).join(' | '));
      if (ANGOSTO) {   // (14-11 01:34–01:39 real) sin puerta → la mano; Leandro agranda Brave SIN tocar el interruptor → se VERIFICA por el ⚙
        const manoOn = MANOS.filter((m) => /«Proporcionar vídeos silenciosos» PRENDIDO/.test(m)).length;
        const iOn = NOTAS.indexOf('sin sonido ON');
        chequeo(manoOn === 1 && iOn > NOTAS.indexOf('Leandro agrandó Brave') && NOTAS.indexOf('Leandro agrandó Brave') >= 0, 'A1 tras la mano (PRENDIDO ×' + manoOn + ') lo PRENDIÓ la extensión por el ⚙, no lo dio por hecho: ' + NOTAS.filter((n) => /sonido|⚙|Brave/.test(n)).join(' | '));
        // fase 2: otra vez angosto, F5 y un a-roll con el interruptor PRENDIDO de la corrida anterior → la mano (APAGADO) y se verifica
        const [v7] = ENVIOS.filter((e) => e.video && /Toma 7 de la caja/.test(e.prompt));
        const manoOff = MANOS.filter((m) => /«Proporcionar vídeos silenciosos» APAGADO/.test(m)).length;
        chequeo(run.estado === 'terminado' && (prog['c5-aroll-v7'] || {}).estado === 'hecho', 'A2 fase 2 no terminó: ' + run.estado + ' ' + (run.msg || '') + ' · ' + JSON.stringify(prog['c5-aroll-v7'] || {}).slice(0, 160));
        chequeo(v7 && v7.sinSonido === false && manoOff === 1 && NOTAS.lastIndexOf('sin sonido OFF') > NOTAS.lastIndexOf('Brave angosto otra vez'), 'A2 a-roll en angosto con «sin sonido» PRENDIDO de la corrida anterior: la mano (APAGADO ×' + manoOff + ') y sale APAGADO, nunca mudo: ' + JSON.stringify(v7 || null) + ' · ' + NOTAS.filter((n) => /sonido|⚙|Brave/.test(n)).join(' | '));
      }
      if (TARJ) chequeo(NOTAS.includes('⚙ por la tarjeta') && NOTAS.includes('sin sonido ON'), 'P3 tarjeta: el link «configuración» del error de audio → PRENDIDO: ' + NOTAS.filter((n) => /sonido|⚙|⋮/.test(n)).join(' | '));
      chequeo(!(V2C && $('#cfgp') && !$('#cfgp').hidden), 'P4 el panel de ⚙ quedó ABIERTO al terminar');
      chequeo(ENVIOS.every((e) => !e.otros || e.otros === OTROS0) && !NOTAS.some((n) => /^tocó /.test(n)), 'C4 tocó otro interruptor de ⚙: ' + NOTAS.filter((n) => /^tocó /.test(n)).join(' | '));
      const [b2] = vids(I.b2);
      chequeo(b2 && b2.modo === 'Fotogramas' && b2.inicio === ELEGIDA.get(I.Sangre.prompt_imagen) && b2.x === 'x1' && b2.modelo === 'Omni 1.2 Flash' && b2.res === '360p' && b2.dur === '10 s' && NOTAS.includes('longitud 10'), 'C6 pizarra (Omni 1.2 Flash · 360p · Longitud 10 s ×1, Iniciar = «Sangre»): ' + JSON.stringify(vids(I.b2)));
      const br = vids(I.B1);
      chequeo(br.length === 2 && br[0].audioFalla && !br[1].audioFalla && br.every((e) => e.x === 'x1' && e.modelo === LP && e.dur === '8 s' && e.inicio === ELEGIDA.get(I.B1.prompt_imagen)) && todoLog().some((l) => /🔇 «Proporcionar vídeos silenciosos» PRENDIDO/.test(l)), 'C4 b-roll con «No se pudo generar el audio» → PRENDIDO y otra vez (×1 LP 8 s): ' + JSON.stringify(br));
      chequeo(br.length === 2 && br[1].sinSonido, 'C4 «sin sonido» PRENDIDO en Flow para reintentar el b-roll');
      const mp4 = BAJADO.filter((b) => /\.mp4$/.test(b.final) && !/\/ad5-v7-/.test(b.final));   // (cola-v2-angosto) sin el a-roll de la fase 2
      const quiero = { 'aroll/ad1-b1-1.mp4': I.b1, 'aroll/ad1-b1-2.mp4': I.b1, 'aroll/ad1-b2-1.mp4': I.b2, 'broll/ad1-B1.mp4': I.B1 };
      chequeo(mp4.length === 4 && mp4.every((b) => { const k = b.final.replace('H98/_flow/bajadas-1311/', ''); return quiero[k] && b.verdad && b.verdad.prompt === quiero[k].prompt_video; }), 'D nombres de bajada (aroll/ad1-b1-1·2, ad1-b2-1, broll/ad1-B1): ' + mp4.map((b) => b.final + '=' + ((b.verdad || {}).prompt || '?').slice(0, 12)).join(' '));
      chequeo(todoLog().some((l) => /⏸ ritmo/.test(l)), 'D sin la pausa del ritmo (cada 3 videos, en la prueba)');
    }
    if (REN) {   // (0.7.2.20, real 15-11) el ✓ nunca se toca; con la tarjeta que SUBE (nodos reusados) el nombre se confirma igual
      chequeo(NOTAS.filter((n) => n === 'renombre: la tarjeta subió (nodos reusados)').length === 3, 'R0 la maqueta no subió las 3 renombradas: ' + NOTAS.filter((n) => /renombr/.test(n)).join(' | '));
      chequeo(!NOTAS.includes('renombrar: tocó el ✓ (no guarda)'), 'R1 tocó el ✓ de «Cambiar nombre» (no guarda: sólo el Enter)');
      chequeo(!todoLog().some((l) => /no la renombré/.test(l)), 'R2 «⚠ no la renombré» con el nombre puesto (miró la tarjeta equivocada): ' + todoLog().filter((l) => /renombr/.test(l)).join(' | ').slice(0, 500));
      for (const it of COLA_V2.items.filter((i) => i.ren)) chequeo(((prog[it.id] || {}).elegida || {}).titulo === it.ren, 'R3 ' + it.id + ': la elegida no quedó con su nombre «' + it.ren + '»: ' + JSON.stringify((prog[it.id] || {}).elegida || null).slice(0, 200));
    }
    if (INI) {   // (captura 13-11) «Inicio» por el nombre EXACTO: «H75c4 B5», no «H75c4 B50» (1.ª y preseleccionada)
      // (0.7.2.19) el a-roll en «Ingredientes»: el INGREDIENTE puesto es el exacto (b5) · la pizarra (omni, Fotogramas): «Inicio» = b5
      const [v] = ENVIOS.filter((e) => e.video && e.prompt === COLA_V2I.items[0].prompt_video);
      const [pz] = ENVIOS.filter((e) => e.video && e.prompt === COLA_V2I.items[1].prompt_video);
      const busc = NOTAS.filter((n) => /^buscó/.test(n)).join(' ');
      chequeo(run.estado === 'terminado', 'no terminó: ' + run.estado + ' ' + (run.msg || ''));
      chequeo(ENVIOS.length === 2 && NOTAS.filter((n) => n === 'buscó «H75c4 B5»').length >= 2, 'C1 dos envíos, cada uno buscando «H75c4 B5»: ' + ENVIOS.length + ' envíos · ' + busc);
      chequeo(v && v.modo === 'Ingredientes' && v.inicio === '' && JSON.stringify(v.chips) === '["b5"]', 'C1 a-roll: el ingrediente por su nombre exacto (H75c4 B5, no «H75c4 B50» ni «H75c4 B5 copia»; Ingredientes, «Inicio» vacío): ' + JSON.stringify(v || null) + ' · ' + busc);
      chequeo(pz && pz.modo === 'Fotogramas' && pz.inicio === 'b5' && JSON.stringify(pz.chips) === '["b5"]', 'C1 pizarra (omni, Fotogramas): «Inicio» por su nombre exacto (H75c4 B5): ' + JSON.stringify(pz || null) + ' · ' + busc);
      chequeo(!NOTAS.some((n) => /^drop /.test(n)), 'C1 subió un archivo (nunca)');
    }
    if (LON) {   // (23-11, FORMATOS-13) el Omni Ingredientes de la cola hecha a mano sale como se pidió: Ingredientes con sus 2 imágenes, 11 s
      const [o] = ENVIOS.filter((e) => e.video && e.prompt === COLA_V2L.items[0].prompt_video);
      chequeo(run.estado === 'terminado', 'no terminó: ' + run.estado + ' ' + (run.msg || ''));
      chequeo(ENVIOS.filter((e) => e.video).length === 1, 'L0 un solo envío de video: ' + ENVIOS.length);
      chequeo(o && o.modo === 'Ingredientes' && o.inicio === '', 'L1 modo «Ingredientes» (H77: Omni con modo Ingredientes), «Inicio» vacío: ' + JSON.stringify(o || null).slice(0, 300));
      chequeo(o && JSON.stringify([...o.chips].sort()) === '["b5","prod1"]', 'L2 los 2 ingredientes de `ingredientes` (H75c4 B5 + productoMentra), nada más: ' + JSON.stringify(o ? o.chips : null));
      chequeo(o && o.dur === '11 s', 'L3 la «Longitud» DICE 11 s al enviar (pedido 11 s; el value no es lo que manda Flow): dur ' + (o && o.dur) + ' · value ' + (o && o.lonValue));
      chequeo(o && o.modelo === 'Omni 1.2 Flash', 'L4 Omni 1.2 Flash: ' + (o && o.modelo));
    }
    if (OMADRE) {   // (23-11, CHIARA) la madre entra UNA vez (la imagen de la pieza) y la imagen sale con SU modelo_imagen
      const [M, B] = COLA_V2M.items;
      const im = ENVIOS.find((e) => !e.video && e.prompt === M.prompt_imagen);
      const [o] = ENVIOS.filter((e) => e.video && e.prompt === B.prompt_video);
      chequeo(run.estado === 'terminado', 'no terminó: ' + run.estado + ' ' + (run.msg || ''));
      chequeo(!todoLog().some((l) => /^Falta tu mano|No encuentro «H98c7 MADRE FAMILIA»/.test(l)), 'M1 pidió la mano por la madre: ' + todoLog().filter((l) => /mano|No encuentro/.test(l)).join(' | ').slice(0, 300));
      chequeo(im && im.modelo === M.modelo_imagen, 'M2 la imagen salió con ' + (im && im.modelo) + ' (pedí `modelo_imagen` ' + M.modelo_imagen + ')');
      chequeo(o && o.modo === 'Ingredientes' && JSON.stringify(o.chips) === JSON.stringify([ELEGIDA.get(M.prompt_imagen)]), 'M3 el Omni con la madre UNA vez como ingrediente: ' + JSON.stringify(o ? o.chips : null) + ' (elegida ' + ELEGIDA.get(M.prompt_imagen) + ')');
      chequeo(ENVIOS.filter((e) => e.video).length === 1, 'M4 un solo video: ' + ENVIOS.length);
    }
    if (MNO) {   // (23-11, CHIARA ch-IMG-CHIARA: pidió Pro y salió con 2.1) el modelo_imagen que Flow no ofrece → PAUSA, nada con otro
      chequeo(run.estado === 'pausa' && /Nano Banana 9 Ultra/.test(run.msg || ''), 'N1 sin pausa nombrando el modelo pedido: ' + run.estado + ' ' + (run.msg || ''));
      chequeo(!ENVIOS.some((e) => !e.video), 'N2 mandó la imagen con otro modelo: ' + ENVIOS.filter((e) => !e.video).map((e) => e.modelo).join(','));
    }
    if (OMNI1080) {   // (0.7.2.26, Leandro 22-11 18:15 «1-si») la 1080p de la pizarra Omni «· 2» se BAJA (autorizado) · «· 3» → pausa
      const cal = NOTAS.filter((n) => n.startsWith('calidad vid'));
      const mp4 = BAJADO.filter((b) => /\.mp4$/.test(b.final)).length;
      if (MODO === 'cola-v2-omni1080') {
        chequeo(run.estado === 'terminado' && mp4 === 2 && cal.length === 2 && cal.every((n) => n.startsWith('calidad vid ' + L.q1080)), 'omni1080: ' + run.estado + ' ' + (run.msg || '') + ' · ' + mp4 + ' mp4 · ' + cal.join(','));
        chequeo(cal.some((n) => / 2 /.test(n)) && todoLog().some((l) => l.includes('1080p · 2 créditos (Omni, autorizado 22-11)')), 'omni1080: no bajó la 1080p «· 2» de la pizarra con el aviso «1080p · 2 créditos (Omni, autorizado 22-11)» · ' + cal.join(','));
      } else {
        chequeo(run.estado === 'pausa' && /la 1080p COBRA \(«[^»]*3 [^»]*»\) y no es lo autorizado \(Omni 2\)/.test(run.msg || ''), 'omni1080-caro: ' + run.estado + ' ' + (run.msg || ''));
        chequeo(!cal.some((n) => / 3 /.test(n)), 'omni1080-caro: pidió la 1080p que cobra 3: ' + cal.join(','));
      }
    }
    if (CAJA_M) {   // (13-11, Leandro 23:10) la MEMORIA de la caja: el panel de ajustes se abre sólo si algo tiene que cambiar (o no se sabe)
      const LP = 'Veo 3.1 - Lite [Lower Priority]';
      const ab = (i) => (i < 0 ? NaN : APER.filter((n) => n === i).length);   // aperturas antes del envío i (desde el envío anterior)
      const rc = (i) => RCLIC.filter((r) => r.n === i).map((r) => r.l);
      const iA = ENVIOS.findIndex((e) => !e.video && /cocina/.test(e.prompt));
      const iB = ENVIOS.findIndex((e) => !e.video && /mesa de luz/.test(e.prompt));
      const iV = [1, 2, 3, 4, 5, 6].map((n) => ENVIOS.findIndex((e) => e.video && e.prompt.includes('Toma ' + n + ' de la caja')));
      const cuenta = [['IMG-A', iA], ['IMG-B', iB], ...iV.map((i, k) => ['v' + (k + 1), i])].map(([t, i]) => t + '=' + (i < 0 ? 'no salió' : ab(i))).join(' · ');
      console.log('APERTURAS del panel por envío: ' + cuenta + ' · total ' + APER.length + ' en ' + ENVIOS.length + ' envíos');
      const hechos = (its, pr) => its.every((it) => (pr[it.id] || {}).estado === 'hecho');
      chequeo(FASE1.estado === 'terminado' && hechos(FASE1.items, FASE1.prog), 'fase 1 no terminó: ' + FASE1.estado + ' · ' + FASE1.items.map((it) => it.id + ' ' + (FASE1.prog[it.id] || {}).estado).join(' · '));
      chequeo(run.estado === 'terminado' && hechos(items, prog), 'fase 2 (tras la recarga) no terminó: ' + run.estado + ' ' + (run.msg || '') + ' · ' + items.map((it) => it.id + ' ' + (prog[it.id] || {}).estado + ' ' + ((prog[it.id] || {}).error || '')).join(' · '));
      chequeo(ENVIOS.length === 8 && iA >= 0 && iB >= 0 && iV.every((i) => i >= 0), 'envíos (esperaba 2 imágenes + 6 a-roll): ' + ENVIOS.map((e) => (e.video ? 'vid ' : 'img ') + e.prompt.slice(-24)).join(' | '));
      chequeo(ab(iA) <= 1 && ab(iB) === 0, 'M1 dos imágenes con la MISMA caja: IMG-A ' + ab(iA) + ' (≤1) · IMG-B ' + ab(iB) + ' (0) aperturas');
      chequeo(ab(iV[0]) <= 1 && ab(iV[1]) === 0 && ab(iV[2]) === 0, 'M1 a-roll con la MISMA caja: v1 ' + ab(iV[0]) + ' (≤1) · v2 ' + ab(iV[1]) + ' · v3 ' + ab(iV[2]) + ' (0) aperturas');
      chequeo(ab(iV[3]) === 1 && JSON.stringify(rc(iV[3])) === '["x2"]', 'M2 v4 cambia sólo ×1 → ×2: ' + ab(iV[3]) + ' aperturas (1) · radios tocados ' + JSON.stringify(rc(iV[3])) + ' (sólo «x2»)');
      chequeo(ab(iV[4]) === 1, 'M3 tras la recarga (F5), UNA revisión entera: v5 ' + ab(iV[4]) + ' aperturas');
      chequeo(ab(iV[5]) === 1 && (ENVIOS[iV[5]] || {}).dur === '8 s' && todoLog().some((l) => /la caja cambió sin mí/.test(l)), 'M4 la duración cambiada A MANO (8 s → 6 s) la ve el botón cerrado: v6 ' + ab(iV[5]) + ' aperturas (1) · sale a ' + (ENVIOS[iV[5]] || {}).dur + ' (8 s) · registro «la caja cambió sin mí»: ' + todoLog().some((l) => /la caja cambió sin mí/.test(l)));
      // (0.7.2.19) a-roll en «Ingredientes»: b5 (su `iniciar`) es el único chip de la caja y «Inicio» queda vacío. Las aperturas de arriba
      // no cambian con el modo: la revisión entera ya abría el panel para pasar de Imagen a Vídeo, y Ingredientes es un radio más de ella
      iV.forEach((i, k) => { const e = ENVIOS[i] || {}; chequeo(e.modo === 'Ingredientes' && e.inicio === '' && e.x === (k >= 3 ? 'x2' : 'x1') && e.modelo === LP && e.dur === '8 s' && JSON.stringify(e.chips) === '["b5"]', 'v' + (k + 1) + ' salió mal (Ingredientes · sólo b5 en la caja · «Inicio» vacío · ' + (k >= 3 ? 'x2' : 'x1') + ' · LP · 8 s): ' + JSON.stringify(e)); });
      [iA, iB].forEach((i) => { const e = ENVIOS[i] || {}; chequeo(e.x === 'x3' && e.r916 && JSON.stringify(e.chips) === '["prod1"]', 'imagen salió mal (x3 · 9:16 · sólo productoMentra): ' + JSON.stringify(e)); });
      chequeo(!NOTAS.includes('arrastró un ingrediente a Vídeo'), 'C7 un ingrediente de la imagen cayó en un fotograma de Vídeo');
      chequeo(!NOTAS.some((n) => /^drop /.test(n)), 'C1 subió un archivo (nunca)');
      chequeo(INST.n === 2, 'la recarga no arrancó otra instancia (' + INST.n + ')');
    }
    if (FALTA) {   // (0.7.2.18) el adjunto que no está en «Mentra Labs»: PAUSA con la mano nombrándolo; nunca se sube
      chequeo(run.estado === 'espera' && run.mano === true && /h NADIE\(99\)\.png/.test(run.msg || '') && /Mentra Labs/.test(run.msg || ''), 'C1 falta: ' + run.estado + ' · ' + (run.msg || ''));
      chequeo(!NOTAS.some((n) => /^drop /.test(n)), 'C1 subió un archivo (nunca): ' + NOTAS.join(' '));
      chequeo(ENVIOS.length === 0, 'mandó algo sin el adjunto: ' + ENVIOS.length);
    }
    if (MODO === 'cola-en-flow') {   // (0.6.1 v2q) POR DEFECTO: 0 videos bajados, la IMAGEN elegida sí; listo en Flow + huellas
      chequeo(store.cfg.bajarVideos === false, 'la prueba tiene que arrancar con la opción APAGADA (0.7.1: viene prendida): ' + JSON.stringify(store.cfg));
      chequeo(run.estado === 'terminado' && /✓ LISTA TERMINADA BIEN/.test(run.msg || '') && /en Flow: los bajás vos/.test(run.msg || ''), 'no terminó bien: ' + run.estado + ' ' + (run.msg || ''));
      for (const it of items) chequeo((prog[it.id] || {}).estado === 'hecho', `${it.id}: ${(prog[it.id] || {}).estado} ${(prog[it.id] || {}).error || ''}`);
      chequeo(!BAJADO.some((b) => /\.mp4$/.test(b.final)), 'bajó videos con la opción apagada: ' + BAJADO.map((b) => b.final).join(' '));
      const imgs = items.filter((i) => i.tipo === 'imagen');
      chequeo(BAJADO.length === imgs.length && imgs.every((i) => BAJADO.some((b) => b.final === `H99/ad9/_variantes/${i.id}__v1.png`)), 'la imagen elegida no bajó con su nombre: ' + BAJADO.map((b) => b.final).join(' '));
      chequeo(nEnvios(true) === items.filter((i) => i.tipo !== 'imagen').length && nEnvios(false) === items.filter((i) => i.prompt_imagen).length, 'envíos de más o de menos: ' + resumenLinea);
      const dir = path.join(DESCARGAS, 'H99', '_flow', 'extension');
      for (const it of items.filter((i) => i.tipo !== 'imagen')) {
        const p = prog[it.id] || {};
        const ef = p.en_flow || {};
        chequeo(ef.n === 3 && (ef.tarjetas || []).length === 3 && new Set(ef.tarjetas).size === 3 && !p.vid_bajado && !Object.keys(p.bajados || {}).length && !p.t_bajado, `${it.id}: en_flow ${JSON.stringify(ef)} · bajados ${JSON.stringify(p.bajados || {})}`);
        chequeo((store.log || []).some((l) => l.includes('✓ Listo · ' + it.id + ' · 3 videos en Flow — los bajás vos')), it.id + ': sin «✓ Listo · … en Flow — los bajás vos» en el registro');
        const mf = path.join(dir, it.id + '.json');
        const txt = fs.existsSync(mf) ? fs.readFileSync(mf, 'utf8') : '';
        const m = txt ? JSON.parse(txt) : {};
        chequeo(m.variantes && m.variantes.length === 0 && m.en_flow && JSON.stringify(m.en_flow.tarjetas) === JSON.stringify(ef.tarjetas), it.id + ': manifiesto sin en_flow/huellas: ' + txt.slice(0, 300));
        chequeo(!/https?:|cookie|token/i.test(txt) && !/https?:|flow\.google|=s\d/i.test(JSON.stringify(ef)), it.id + ': una URL/cookie/token en el manifiesto o en las huellas');
      }
      const f = await bgCtx.foto();
      chequeo(f.cfg.bajarVideos === false && f.items.filter((i) => i.en_flow).length === 3, '/estado: cfg.bajarVideos o en_flow: ' + JSON.stringify(f.cfg) + ' ' + f.items.map((i) => i.id + ':' + JSON.stringify(i.en_flow)).join(' '));
      // sin reenvíos: `reintentar --fallados` no lo toma y un Empezar de nuevo no manda nada
      const rf = await CF.reintentar(S, { fallados: true, origen: 'puente' });
      chequeo(rf.ok && rf.reintentar.length === 0, 'reintentar --fallados tomó un «listo en Flow»: ' + JSON.stringify(rf));
      const n0 = ENVIOS.length;
      const re = await panel('empezar');
      await esperar(3000);
      chequeo(ENVIOS.length === n0 && !BAJADO.some((b) => /\.mp4$/.test(b.final)), 'tras otro Empezar se mandó/bajó algo: ' + (ENVIOS.length - n0) + ' envíos · ' + JSON.stringify(re));
      // la opción por el puente con la corrida viva → rechazo; quieta → pasa
      store.run = { ...(store.run || {}), estado: 'corriendo', vivo: Date.now() };
      const rv = await bgCtx.ejecutar({ accion: 'ajustes', datos: { bajar_videos: true }, origen: 'puente' });
      chequeo(rv && !rv.ok && /panel/.test(rv.error || '') && store.cfg.bajarVideos !== true, 'ajustes bajar_videos del puente con la corrida viva: ' + JSON.stringify(rv));
      store.run = { ...(store.run || {}), estado: 'terminado' };
      const rq = await bgCtx.ejecutar({ accion: 'ajustes', datos: { bajar_videos: true }, origen: 'puente' });
      chequeo(rq && rq.ok && store.cfg.bajarVideos === true, 'ajustes bajar_videos del puente quieta: ' + JSON.stringify(rq));
      // (0.7.2.20, Leandro 15-11) con la corrida viva y la llave (Leandro lo pidió en el chat) → pasa, con su renglón
      store.run = { ...(store.run || {}), estado: 'corriendo', vivo: Date.now() };
      const rk = await bgCtx.ejecutar({ accion: 'ajustes', datos: { bajar_videos: false, lo_pidio_leandro: true }, origen: 'puente' });
      chequeo(rk && rk.ok && store.cfg.bajarVideos === false && todoLog().some((l) => l.includes('⬇ Bajar videos: no (Claude, puente, lo pidió Leandro)')), 'ajustes bajar_videos del puente CON la llave y la corrida viva: ' + JSON.stringify(rk) + ' · cfg ' + JSON.stringify(store.cfg));
      // el modelo y las cuentas siguen sin llave con la corrida viva (el panel también apaga las cuentas)
      const rc = await bgCtx.ejecutar({ accion: 'ajustes', datos: { cuentas: ['a@b.com'], lo_pidio_leandro: true }, origen: 'puente' });
      chequeo(rc && !rc.ok && /cuentas/.test(rc.error || ''), 'ajustes cuentas del puente con la llave y la corrida viva (tiene que negarse): ' + JSON.stringify(rc));
      store.run = { ...(store.run || {}), estado: 'terminado' };
    }
    if (MODO === 'abajo') chequeo(BAJADO.every((b) => b.final.startsWith('H29/ad2/')), 'carpeta del panel: ' + BAJADO.map((b) => b.final).join(' '));
    if (MODO === 'rehace-sin') {
      chequeo(malos === 0, 'adivinó mal');
      chequeo(run.estado === 'terminado' || /no adivino|no sé/i.test(run.msg || ''), 'rehace-sin: ' + run.estado + ' ' + run.msg);
      chequeo(run.estado === 'terminado' || AVISOS.some((a) => a.id === 'colaflow-frenado'), 'sin aviso de «frenó»');
    }
    if (MODO === 'costo') {
      chequeo(run.estado === 'frenado' && new RegExp('cuesta 10 ' + L.unidad).test(run.msg || ''), 'costo: ' + run.estado + ' ' + run.msg);
      chequeo(nEnvios(true) === 0, 'mandó un video que cobra');
      chequeo(AVISOS.some((a) => a.id === 'colaflow-frenado'), 'sin aviso de «frenó»');
    }
    if (MODO === 'error') {   // 26-10 (Leandro): un rechazo de Flow marca ESE clip y la cola sigue; nunca se reenvía
      const b1 = items.find((i) => i.origen === 'broll');
      const u1 = items.find((i) => i.origen === 'ugc');
      const p1 = prog[b1.id] || {};
      chequeo(run.estado === 'terminado', 'error: no terminó: ' + run.estado + ' ' + run.msg);
      chequeo(p1.estado === 'error' && p1.rechazo && /no se pudo generar/i.test(p1.error || ''), 'error: el rechazado quedó ' + p1.estado + ' ' + p1.error);
      chequeo(ENVIOS.filter((e) => e.prompt === b1.prompt_imagen).length === 1 && nEnvios(true) === 1, 'error: reenvió el rechazado o mandó su video');
      chequeo((prog[u1.id] || {}).estado === 'hecho' && BAJADO.length === 3, 'error: el resto no siguió (' + (prog[u1.id] || {}).estado + ', ' + BAJADO.length + ' archivos)');
      chequeo(AVISOS.some((a) => a.id === 'colaflow-rechazo'), 'error: sin aviso de rechazo');
      // (0.7.0) como el aviso de F0 (28-10): el ícono se pinta DESPUÉS de estado=terminado (storage.onChanged → insignia() en el SW);
      // bajo carga (las dos corridas completas a la vez, RAM 88 %) llegó tarde una vez → se ESPERA (10 s). El ícono tiene que decir OK igual
      for (let i = 0; i < 40 && !BADGE.includes('OK'); i++) await esperar(250);
      chequeo(BADGE.some((b) => b === 'OK'), 'error: el ícono no dijo OK al terminar (' + BADGE.join(',') + ')');
      // (0.7.2.20, Leandro 15-11 «acceso completo») el RECHAZADO por el puente: sin la llave no; con la llave (Leandro lo pidió en
      // el chat) sí, como el toque del panel (error → pendiente), con su renglón. Después «Vaciar lista»: sin la llave no; con, sí
      const ra = await bgCtx.ejecutar({ accion: 'alternar', datos: { item: b1.id }, origen: 'puente' });
      chequeo(ra && !ra.ok && /rechaz/.test(ra.error || '') && (store.prog[b1.id] || {}).rechazo, 'error: `alternar` del rechazado SIN la llave: ' + JSON.stringify(ra));
      const rb = await bgCtx.ejecutar({ accion: 'alternar', datos: { item: b1.id, lo_pidio_leandro: true }, origen: 'puente' });
      chequeo(rb && rb.ok && todoLog().some((l) => l.includes('↷ ' + b1.id + ' (rechazado por Flow) → ' + rb.estado + ' (Claude, puente, lo pidió Leandro)')), 'error: `alternar` del rechazado CON la llave: ' + JSON.stringify(rb) + ' · ' + todoLog().filter((l) => l.includes('↷')).join(' | '));
      const rv0 = await bgCtx.ejecutar({ accion: 'vaciar', datos: {}, origen: 'puente' });
      chequeo(rv0 && !rv0.ok && store.cola, 'error: `vaciar` SIN la llave: ' + JSON.stringify(rv0));
      const rv1 = await bgCtx.ejecutar({ accion: 'vaciar', datos: { lo_pidio_leandro: true }, origen: 'puente' });
      chequeo(rv1 && rv1.ok && !store.cola && (store.log || []).some((l) => l.includes('🗑 Lista vaciada') && l.includes('(Claude, puente, lo pidió Leandro)')), 'error: `vaciar` CON la llave: ' + JSON.stringify(rv1) + ' · ' + JSON.stringify(store.log || []).slice(0, 200));
    }
    // (0.7.0) el modelo pedido, la duración pedida y la calidad de descarga: si Flow no los ofrece → PAUSA, nunca otro
    const msg = run.msg || '';
    // (0.7.2.16, Leandro 12-11 «para video que use siempre veo ilimitado (Lite Low Priority)») video_solo_lp: sin el LP que cumpla a 0,
    // PAUSA nombrando la regla y CERO videos en otro modelo, en los dos idiomas (antes, 0.7.1 parte B: el MÁS BARATO que cumple)
    const SOLO_LP = 'Sólo Veo 3.1 - Lite [Lower Priority] (regla de Leandro 12-11): ';
    if (MODO === 'sin-modelo') {   // la cuenta sin «Lower Priority» (antes: es Veo 3.1 - Lite 10 · es-419 Omni 1.1 Flash 360p)
      chequeo(run.estado === 'pausa' && msg.includes(SOLO_LP), 'sin-modelo: ' + run.estado + ' ' + msg);
      chequeo(nEnvios(true) === 0, 'sin-modelo: mandó ' + nEnvios(true) + ' videos (esperaba 0)');
      chequeo(todoLog().some((l) => l.includes('⏸ MODELO: ' + SOLO_LP)), 'sin-modelo: sin «⏸ MODELO: ' + SOLO_LP + '…» en el registro');
      chequeo(!todoLog().some((l) => l.includes('🎬 video')), 'sin-modelo: eligió un modelo: ' + todoLog().filter((l) => l.includes('🎬 video')).join(' | '));
      chequeo($('#mm').hidden, 'sin-modelo: el menú de modelos quedó abierto');
    }
    // (0.7.2.17 A5: b-roll 8 s, Leandro/procedimiento 10-11) antes: el LP sin «4 s» PAUSABA el b-roll («…: sin 4 s (6 s·8 s)»). Con el
    // b-roll de 8 s el LP sin «4 s» ya no frena nada: los dos videos salen con el LP a 8 s y la lista TERMINA (nunca otro modelo)
    if (MODO === 'sin-4s') {
      const b1 = items.find((i) => i.origen === 'broll');
      chequeo(run.estado === 'terminado', 'sin-4s: no terminó: ' + run.estado + ' ' + msg);
      chequeo(ENVIOS.some((e) => e.video && e.prompt === b1.prompt_video), 'sin-4s: el b-roll no salió');
      chequeo(nEnvios(true) === 2 && ENVIOS.filter((e) => e.video).every((e) => e.dur === '8 s' && e.modelo === 'Veo 3.1 - Lite [Lower Priority]'), 'sin-4s: un video con otra duración u otro modelo: ' + JSON.stringify(ENVIOS.filter((e) => e.video).map((e) => [e.dur, e.modelo])));
      chequeo(!todoLog().some((l) => l.includes('⏸ MODELO: ')), 'sin-4s: pausó por el modelo: ' + todoLog().filter((l) => l.includes('⏸ MODELO: ')).join(' | '));
    }
    if (MODO === 'cuenta-fuera') {   // (0.7.2.17 A1) copia de sin-modelo (PAUSA: el motivo + 0 envíos): la pestaña en leannnroldan, fuera de la lista (CF.CUENTAS_DEF)
      chequeo(run.estado === 'pausa' && msg.includes('no está en tu lista de cuentas') && msg.includes('leannnroldan'), 'cuenta-fuera: ' + run.estado + ' ' + msg);
      chequeo(ENVIOS.length === 0, 'cuenta-fuera: mandó ' + ENVIOS.length + ' (esperaba 0)');
      chequeo(!store.navegacion && !todoLog().some((l) => /cambio a|→ \/u\//.test(l)), 'cuenta-fuera: intentó cambiar de cuenta: ' + JSON.stringify(store.navegacion || null));
    }
    if (MODO === 'panel-abierto') {   // (0.7.2.17 A4) copia de caja-lenta (CORTOS que TERMINA + lo propio): el panel de la cuenta tapa la caja/el botón y el envío sale igual
      chequeo(PANEL_TAPA.n >= 1, 'panel-abierto: la maqueta nunca abrió el panel');
      chequeo(run.estado === 'terminado' && items.every((i) => (prog[i.id] || {}).estado === 'hecho'), 'panel-abierto: no terminó: ' + run.estado + ' ' + msg + ' · ' + items.map((i) => i.id + ' ' + (prog[i.id] || {}).estado + ' ' + ((prog[i.id] || {}).error || '')).join(' · '));
      chequeo(nEnvios(false) === 1 && nEnvios(true) === 2, 'panel-abierto: envíos img ' + nEnvios(false) + ' vid ' + nEnvios(true) + ' (esperaba 1 y 2)');
      chequeo(!CUENTA_MAQ.abierto() && CUENTA_MAQ.cierres() >= CUENTA_MAQ.aperturas(), 'panel-abierto: el panel quedó abierto o no se cerró con su X (' + CUENTA_MAQ.aperturas() + ' aperturas · ' + CUENTA_MAQ.cierres() + ' cierres)');
    }
    // (0.7.2.16) la revisión del prompt: caja-lenta con la forma de descarga-alta (CORTOS que TERMINA + lo propio) y caja-trunca con la
    // de sin-modelo (PAUSA: el motivo + 0 envíos), con los 3 b-roll + el UGC: así la pausa queda (con 2 la lista termina «con fallas»)
    if (MODO === 'caja-lenta') {   // el prompt llega de a tercios en ~3 s: se espera y sale ENTERO
      const pedidos = items.flatMap((i) => [i.prompt_imagen, i.prompt_video]).filter(Boolean);
      chequeo(run.estado === 'terminado' && items.every((i) => (prog[i.id] || {}).estado === 'hecho'), 'caja-lenta: no terminó: ' + run.estado + ' ' + msg + ' · ' + items.map((i) => i.id + ' ' + (prog[i.id] || {}).estado + ' ' + ((prog[i.id] || {}).error || '')).join(' · '));
      chequeo(nEnvios(false) === 1 && nEnvios(true) === 2, 'caja-lenta: envíos img ' + nEnvios(false) + ' vid ' + nEnvios(true) + ' (esperaba 1 y 2)');
      chequeo(ENVIOS.every((e) => pedidos.includes(e.prompt)), 'caja-lenta: salió un prompt a medias: ' + ENVIOS.filter((e) => !pedidos.includes(e.prompt)).map((e) => '«' + e.prompt + '»').join(' '));
    }
    if (MODO === 'caja-trunca') {   // el prompt queda a medias: nada sale y, al 2.º igual, PAUSA (registrarFallo); los otros 2 esperan
      chequeo(run.estado === 'pausa' && msg.includes('El prompt no quedó bien escrito'), 'caja-trunca: ' + run.estado + ' ' + msg);
      chequeo(ENVIOS.length === 0, 'caja-trunca: mandó ' + ENVIOS.length + ' (esperaba 0)');
    }
    if (MODO === 'caja-error') {   // (13-11) el ENGANCHE tira un Error: el ítem a error, la cola sigue y, al 2.º igual, PAUSA nombrándolo
      const TIRA = 'gancho de prueba: falla adentro de ponerPromptEnCaja';
      chequeo(run.estado === 'pausa' && msg.includes(TIRA), 'caja-error: ' + run.estado + ' ' + msg);
      chequeo(ENVIOS.length === 0, 'caja-error: mandó ' + ENVIOS.length + ' (esperaba 0)');
      const conError = items.filter((i) => (prog[i.id] || {}).estado === 'error');
      chequeo(conError.length >= 1 && conError.every((i) => ((prog[i.id] || {}).error || '').includes(TIRA)), 'caja-error: ítems en error: ' + items.map((i) => i.id + ' ' + (prog[i.id] || {}).estado + ' ' + ((prog[i.id] || {}).error || '')).join(' · '));
    }
    if (MODO === 'descarga-nada') {   // el submenú no trae una calidad que sirva: PAUSA con lo que vio; ningún video bajado
      chequeo(run.estado === 'pausa' && /No hay una calidad de descarga que sirva/.test(msg) && msg.includes('«270p GIF animado»') && msg.includes('«4K 50 ' + L.unidad + '»'), 'descarga-nada: ' + run.estado + ' ' + msg);
      chequeo(!BAJADO.some((b) => /\.mp4$/.test(b.final)) && !NOTAS.some((n) => n.startsWith('calidad vid')), 'descarga-nada: bajó/tocó ' + NOTAS.filter((n) => n.startsWith('calidad')).join(','));
    }
    if (MODO === 'descarga-alta') {   // sin «720p» ni «Tamaño original»: la 1080p (0.7.2.25: la PREFERIDA), nunca el GIF ni la 4K que cobra
      const cal = NOTAS.filter((n) => n.startsWith('calidad vid'));
      chequeo(run.estado === 'terminado', 'descarga-alta: no terminó: ' + run.estado + ' ' + msg);
      chequeo(BAJADO.filter((b) => /\.mp4$/.test(b.final)).length === 6 && cal.length === 6 && cal.every((n) => n === 'calidad vid 1080p'), 'descarga-alta: ' + cal.join(',') + ' · ' + BAJADO.length + ' archivos');
      chequeo(todoLog().some((l) => l.includes('ext.descarga_video_preferida_regex: original')), 'descarga-alta: la 1080p no salió por ext.descarga_video_preferida_regex');
    }
    // (0.7.2.25, Leandro 22-11 «1080p y no 720») el submenú sin una 1080p que sirva (360p de la cuenta gratis 05-11; la que cobra; la gris):
    // PAUSA nombrando lo que vio, CERO videos bajados y ninguna calidad pulsada (antes: el original 360p/720p, en silencio)
    const SIN1080 = { 'descarga-360': /No hay una calidad de descarga que sirva \(1080p sin costo\)/, 'descarga-mejorada': /No hay una calidad de descarga que sirva \(1080p sin costo\)/,
      'descarga-1080-cobra': /la 1080p COBRA \(«[^»]*2 (puntos|créditos)»\)/, 'descarga-1080-gris': /la 1080p está deshabilitada/ };
    if (SIN1080[MODO]) {
      chequeo(run.estado === 'pausa' && SIN1080[MODO].test(msg) && msg.includes('«270p GIF animado»'), MODO + ': ' + run.estado + ' ' + msg);
      chequeo(!BAJADO.some((b) => /\.mp4$/.test(b.final)) && !NOTAS.some((n) => n.startsWith('calidad vid')), MODO + ': bajó/tocó ' + NOTAS.filter((n) => n.startsWith('calidad')).join(','));
    }
    if (MODO === 'descarga-1080-lenta') {   // Flow tarda 4 s en reescalar y timeout_descarga_s = 2: igual baja la 1080p (espera timeout_descarga_mejorada_s)
      const cal = NOTAS.filter((n) => n.startsWith('calidad vid'));
      chequeo(run.estado === 'terminado' && BAJADO.filter((b) => /\.mp4$/.test(b.final)).length === 6 && cal.length === 6 && cal.every((n) => n === 'calidad vid ' + L.q1080 || (OMNI1080 && n.startsWith('calidad vid ' + L.q1080 + ' · 2 '))), MODO + ': ' + run.estado + ' ' + msg + ' · ' + cal.join(','));
      chequeo(todoLog().some((l) => /⏳ 1080p: Flow mejora la resolución/.test(l)) && todoLog().some((l) => /Bajado .*\(1080p, \d+ s\)/.test(l)), MODO + ': sin «⏳ 1080p…» o sin «Bajado … (1080p, N s)» en el registro');
    }
    if (MODO === 'descarga-sin-1080') {   // descarga_video_sin_preferida = original: el original de siempre, CON el ⚠ en el registro (nunca en silencio)
      const cal = NOTAS.filter((n) => n.startsWith('calidad vid'));
      chequeo(run.estado === 'terminado' && cal.length === 6 && cal.every((n) => n === 'calidad vid 720p Tamaño original'), MODO + ': ' + run.estado + ' ' + msg + ' · ' + cal.join(','));
      chequeo(todoLog().filter((l) => /⚠ DESCARGA: .* sin 1080p: bajo «720p Tamaño original»/.test(l)).length === 6, MODO + ': sin el ⚠ por cada video');
    }
    // (0.7.0) ORIGINAL primero: en es, ningún sustituto; en es-419, el idioma anotado UNA vez y los sustitutos que tocan
    const LOGS = todoLog();
    const idioma = LOGS.filter((l) => l.includes('🌐 Flow en lang'));
    chequeo(idioma.length === 1 && idioma[0].includes(L.nueva ? '«es-419»' : '«(sin lang)»'), 'el idioma se anotó ' + idioma.length + ' veces: ' + idioma.join(' | '));
    // (14-11) cola-v2-419: el ⚙ y el interruptor van con sus nombres es-419 A PROPÓSITO (sustitutos de v2.sin_sonido); el resto, no
    const sust = (l) => /🔎 .*sustituto/.test(l) && !(CFG419 && /🔎 v2\.sin_sonido\./.test(l));
    if (!L.nueva) chequeo(!LOGS.some(sust), 'es: se usó un sustituto: ' + LOGS.filter(sust).join(' | '));
    else {
      if (MODO !== 'cuenta-fuera') chequeo(LOGS.some((l) => l.includes('🔎 sel.ajustes.css: sustituto n.º 1')), 'es-419: el botón de ajustes no salió por su sustituto');   // (0.7.2.17 A1) cuenta-fuera no abre los ajustes
      if (ENVIOS.length) chequeo(LOGS.some((l) => l.includes('🔎 ext.costo_regex: sustituto n.º 1')), 'es-419: el costo no salió por su sustituto');
      if (BAJADO.some((b) => /\.mp4$/.test(b.final)) && !['descarga-alta', 'descarga-sin-1080'].includes(MODO)) chequeo(NOTAS.filter((n) => n.startsWith('calidad vid')).every((n) => n === 'calidad vid ' + L.q1080 || (OMNI1080 && n.startsWith('calidad vid ' + L.q1080 + ' · 2 '))), 'es-419: calidad ' + NOTAS.filter((n) => n.startsWith('calidad vid')).join(','));
    }
    // (0.7.2.25) en es, todo video bajado por la vía de siempre sale en 1080p («1080p Resolución mejorada»), nunca «720p Tamaño original»
    if (!L.nueva && BAJADO.some((b) => /\.mp4$/.test(b.final)) && !['descarga-alta', 'descarga-sin-1080'].includes(MODO)) chequeo(NOTAS.filter((n) => n.startsWith('calidad vid')).every((n) => n === 'calidad vid ' + L.q1080 || (OMNI1080 && n.startsWith('calidad vid ' + L.q1080 + ' · 2 '))), 'es: calidad ' + NOTAS.filter((n) => n.startsWith('calidad vid')).join(','));
    chequeo(!NOTAS.some((n) => /^TRAMPA/.test(n)), 'tocó una trampa: ' + NOTAS.filter((n) => /^TRAMPA/.test(n)).join(' | '));
    chequeo(!NOTAS.some((n) => /NO REAL/.test(n)), 'clic no real: ' + NOTAS.filter((n) => /NO REAL/.test(n)).join(','));
    chequeo(malos === 0, malos + ' archivos equivocados');
    if (fallas.length) console.log('DEPURAR descargas', descargas.length, 'bajado', BAJADO.length, '\n  ' + items.map((i) => i.id + ' ' + JSON.stringify(Object.fromEntries(Object.entries(prog[i.id] || {}).filter(([k]) => /^t_|estado|fase|bajados|error/.test(k))))).join('\n  ').slice(0, 2500));
    console.log('RUN', run.estado, (run.msg || '').slice(0, 160));
    console.log('LOG\n  ' + (store.log || []).slice(fallas.length ? -45 : -14).join('\n  '));
    if (fallas.length) console.log('NOTAS', NOTAS.join(' | ').slice(0, 800), '\nOPCIONES', JSON.stringify(store.opciones), '\nFAVS', [...d.querySelectorAll('[aria-label="' + L.favSi + '"]')].map((b) => claveDeSrc((b.closest('.tile').querySelector('img') || {}).src)).join(','), 'ELEGIDA', JSON.stringify([...ELEGIDA]));
    if (L.nueva) console.log('DOM', L.nombre);
    console.log(`VEREDICTO ${MODO} ${fallas.length ? 'FALLA' : 'OK'} · ${resumenLinea}` + (fallas.length ? '\n  - ' + [...new Set(fallas)].slice(0, 12).join('\n  - ') : ''));
  } catch (e) {
    console.log('VEREDICTO ' + MODO + ' FALLA (excepción) ' + (e && e.stack));
  } finally {
    if (srv) { await cli('apagar'); srv.kill(); }
    try { fs.rmSync(TMP, { recursive: true, force: true }); } catch (e) { /* windows */ }
    process.exit(0);
  }
})();
