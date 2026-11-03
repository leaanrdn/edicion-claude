// maqueta_v2b.js — T2-bis (28-10): ENSAYO RE-CORRIBLE de la actualización de la «Cola Flow» del vivo (0.4.0) a una versión
// nueva, sobre el storage REAL de hoy (cola H29 c6 terminada + 8 b-roll FOUNDER cargados encima, escrito por el CÓDIGO 0.4.0).
// Une arnes_v2c.js (SIN tocar) + arnes_v2s.js (cambiar de carpeta en frío / en caliente, puente real) + escenarios_v2b.js.
// NO abre Flow, Chrome ni ningún navegador; los puentes son procesos propios en 9020-9029 con CASA y Downloads FALSOS.
//
//   node maqueta_v2b.js todos [--ext-nuevo <carpeta>] [--puente <carpeta>] [--ext-viejo <carpeta>] [--puente-viejo <carpeta>]
//                             [--storage <json>] [--salida <carpeta>] [--j 1]
//   node maqueta_v2b.js frio-founder,founder-sigue …        (algunos)
//   node maqueta_v2b.js gen  --storage <json>               (re-arma el storage con la 0.4.0; sólo lo escribe si salió bien)
// <carpeta> puede ser la de la extensión (con manifest.json), su scripts/flow (con extension-v2/) o la raíz de un árbol
// (con scripts/flow/extension-v2/). --puente default = el de --ext-nuevo · --puente-viejo default = el de --ext-viejo.
// Salida: <salida>/resultados.json + RESULTADO-AUTO.md (+ un .log por escenario). Código de salida: 0 todo OK · 1 alguno falla.
'use strict';
const fs = require('fs');
const path = require('path');
const { spawn, execFile } = require('child_process');

const RAIZ = path.resolve(__dirname, '..', '..', '..', '..');   // v2s-ensayo2 (o el árbol donde viva esta copia)
const ESCS = ['frio-founder', 'caliente-founder', 'ventana-mixta', 'founder-sigue', 'h29-encima-de-founder', 'c6-p04-despues', 'c1-tras-c6'];
// (0.6.1 G2+G3) --puerto-base N (G2) o V2B_PUERTO_BASE=N (G3): copias corriendo a la vez → otro rango de 10; la opción gana (default 9020-9029)
const PB = +((process.argv.indexOf('--puerto-base') > 0 && process.argv[process.argv.indexOf('--puerto-base') + 1]) || process.env.V2B_PUERTO_BASE || 9020) || 9020;
const PUERTOS = { gen: PB, 'frio-founder': PB + 1, 'caliente-founder': PB + 2, 'ventana-mixta': PB + 3, 'ventana-mixta-2': PB + 8, 'founder-sigue': PB + 4, 'h29-encima-de-founder': PB + 5, 'c6-p04-despues': PB + 6, 'c1-tras-c6': PB + 7, libre: PB + 9 };

if (process.env.V2B_HIJO === '1') {   // ---- un escenario (proceso hijo): arnés + extras + escenarios
  process.env.MAQ_ESCS = ESCS.join(',');
  const { fuente } = require('./arnes_v2s.js');
  const src = fuente() + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_v2b.js'), 'utf8');
  // eslint-disable-next-line no-new-func
  new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
} else {
  principal();
}

function opcion(n, def) { const i = process.argv.indexOf('--' + n); return i > 0 && process.argv[i + 1] ? process.argv[i + 1] : def; }
function existe(p) { try { fs.accessSync(p); return true; } catch (e) { return false; } }
function dirExt(d) {
  const c = [d, path.join(d, 'extension-v2'), path.join(d, 'scripts', 'flow', 'extension-v2')].find((x) => existe(path.join(x, 'manifest.json')) && existe(path.join(x, 'content.js')));
  if (!c) throw new Error('no encuentro una extensión (manifest.json + content.js) en ' + d);
  return path.resolve(c);
}
function dirPuente(d) {
  const c = [d, path.join(d, 'scripts', 'flow'), path.dirname(path.resolve(d))].find((x) => existe(path.join(x, 'puente_flow.py')));
  if (!c) throw new Error('no encuentro puente_flow.py en ' + d);
  return path.resolve(c);
}
function version(ext) { return JSON.parse(fs.readFileSync(path.join(ext, 'manifest.json'), 'utf8')).version; }

function principal() {
  const modo = process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : 'todos';
  const extViejo = dirExt(opcion('ext-viejo', 'C:/Users/user/Downloads/ESTRATEGIA-2026-10-26/v2rev/v2i/_base/flow'));
  const extNuevo = dirExt(opcion('ext-nuevo', 'C:/Users/user/Downloads/ESTRATEGIA-2026-10-26/v2rev/v2q/scripts/flow'));
  const pyNuevo = dirPuente(opcion('puente', extNuevo));
  const pyViejo = dirPuente(opcion('puente-viejo', extViejo));
  const storage = path.resolve(opcion('storage', path.join(RAIZ, '_ensayo2', 'storage-vivo-2810.json')));
  const insumos = path.resolve(opcion('insumos', path.join(RAIZ, '_ensayo2', 'insumos')));
  const sello = new Date().toISOString().replace(/[-:]/g, '').replace('T', '-').slice(0, 13);
  const salida = path.resolve(opcion('salida', path.join(RAIZ, '_ensayo2', 'corridas', sello + '-v' + version(extNuevo))));
  const J = Math.max(1, +opcion('j', '1') || 1);
  const lista = modo === 'todos' ? ESCS : modo.split(',');
  for (const m of lista) if (m !== 'gen' && !ESCS.includes(m)) throw new Error('escenario desconocido: ' + m + ' (hay: gen, ' + ESCS.join(', ') + ')');
  if (!lista.includes('gen') && !existe(storage)) throw new Error('falta el storage ' + storage + ' (correr primero: node maqueta_v2b.js gen)');
  fs.mkdirSync(salida, { recursive: true });
  const env = { ...process.env, V2B_HIJO: '1', V2B_EXT_VIEJO: extViejo, V2B_EXT_NUEVO: extNuevo, V2B_PUENTE: pyNuevo, V2B_PUENTE_VIEJO: pyViejo,
    V2B_STORAGE: storage, V2B_INSUMOS: insumos, V2B_SALIDA: salida, V2B_PUERTOS: JSON.stringify(PUERTOS) };
  const cab = `ext viejo v${version(extViejo)} ${extViejo}\next nuevo v${version(extNuevo)} ${extNuevo}\npuente nuevo ${pyNuevo}\npuente viejo ${pyViejo}\nstorage ${storage}\nsalida ${salida}`;
  console.log(cab);
  const res = {};
  let i = 0;
  const uno = () => {
    if (i >= lista.length) return Promise.resolve();
    const m = lista[i++];
    const t0 = Date.now();
    const logP = path.join(salida, m + '.log');
    return new Promise((ok) => {
      const h = spawn(process.execPath, [__filename, m, extNuevo], { env, windowsHide: true, stdio: ['ignore', 'pipe', 'pipe'] });
      let out = '';
      h.stdout.on('data', (x) => { out += x; });
      h.stderr.on('data', (x) => { out += x; });
      const tope = setTimeout(() => { out += '\nVEREDICTO ' + m + ' FALLA · ⏱ el escenario pasó ' + (m === 'gen' ? 30 : 20) + ' min (lo corté)'; try { execFile('taskkill', ['/T', '/F', '/PID', String(h.pid)], { windowsHide: true }, () => {}); } catch (e) { try { h.kill(); } catch (e2) { /* ya salió */ } } }, (m === 'gen' ? 30 : 20) * 60e3);
      h.on('close', () => {
        clearTimeout(tope);
        fs.writeFileSync(logP, out);
        const ve = (out.match(/^VEREDICTO .*$/m) || ['VEREDICTO ' + m + ' FALLA (sin veredicto)'])[0];
        let j = null;
        const mj = out.match(/^RESULTADO (\{.*\})$/m);
        try { j = mj ? JSON.parse(mj[1]) : null; } catch (e) { /* roto */ }
        res[m] = { veredicto: ve, ok: / OK/.test(ve.split('·')[0]), s: Math.round((Date.now() - t0) / 1000), ...(j || { esperado: '?', dio: out.slice(-1500), fallas: ['sin RESULTADO'] }) };
        console.log(ve + ` (${res[m].s} s)`);
        ok();
      });
    }).then(uno);
  };
  Promise.all(Array.from({ length: J }, uno)).then(() => {
    fs.writeFileSync(path.join(salida, 'resultados.json'), JSON.stringify({ cab, res }, null, 1));
    const fila = (m) => { const r = res[m]; return `| ${m} | ${r.ok ? 'ok' : 'FALLA'} | ${String(r.esperado || '').replace(/\|/g, '/').replace(/\n/g, ' ')} | ${String(r.dio || '').replace(/\|/g, '/').replace(/\n/g, ' ')}${r.ok ? '' : ' · FALLAS: ' + (r.fallas || []).join(' ; ').replace(/\|/g, '/').replace(/\n/g, ' ')} | ${r.s} s |`; };
    const md = '# Ensayo de la actualización (maqueta_v2b.js) — resultado automático\n\n```\n' + cab + '\n```\n\n| escenario | ok/falla | esperado | dio | tiempo |\n|---|---|---|---|---|\n' + lista.map(fila).join('\n') + '\n';
    fs.writeFileSync(path.join(salida, 'RESULTADO-AUTO.md'), md);
    const malos = lista.filter((m) => !res[m].ok);
    console.log(`\n${lista.length - malos.length}/${lista.length} OK` + (malos.length ? ' · FALLAN: ' + malos.join(', ') : '') + '\n→ ' + path.join(salida, 'RESULTADO-AUTO.md'));
    process.exit(malos.length ? 1 : 0);
  });
}
