// Maqueta del grupo «bajada» — arreglo de la revisión Cola Flow v2c (26-10): H1 (descarga + freno) y H7 (sin Escape/texto con aviso de cuenta).
// Une arnes_v2c.js con escenarios_bajada.js (misma forma que maqueta_rev_v2c.js). `todos` corre la lista de MAQ_ESCS.
// NO abre Flow ni ningún navegador; sin puerto (el puente apunta a 127.0.0.1:1).
//   node maqueta_bajada.js todos <carpeta-extension-v2> --j 2
//   node maqueta_bajada.js <esc>[,<esc>…] <carpeta-extension-v2>
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'bajada-parar-pendiente,bajada-sw-reinicio,bajada-pendiente-vencido,bajada-cambio-url,bajada-antes-calidad,bajada-texto-prompt,bajada-texto-sondeo,bajada-texto-lista';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_bajada.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
