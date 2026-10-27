// Maqueta del VERIFICADOR ADVERSARIAL del grupo «bajada» — H1 (descarga + freno) y H7 (sin Escape/texto con aviso de cuenta). Prefijo «bajadaadv-».
// Une arnes_v2c.js con escenarios_bajadaadv.js (misma forma que maqueta_bajada.js). `todos` corre la lista de MAQ_ESCS.
// NO abre Flow ni ningún navegador; sin puerto (el puente apunta a 127.0.0.1:1).
//   node maqueta_bajadaadv.js todos <carpeta-extension-v2> --j 2
//   node maqueta_bajadaadv.js <esc>[,<esc>…] <carpeta-extension-v2>
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'bajadaadv-cruce-pendiente,bajadaadv-cruce-muerto,bajadaadv-escape-hueco,bajadaadv-control-orden,bajadaadv-cruce-3s,bajadaadv-cruce-6s,bajadaadv-cruce-cuenta';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_bajadaadv.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
