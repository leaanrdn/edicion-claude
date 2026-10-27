// Maqueta ADVERSARIA del grupo «freno» (verificador, 26-10): une el arnés (arnes_v2c.js) con escenarios_frenoadv.js.
// NO abre Flow ni ningún navegador; sin puerto (el puente apunta a 127.0.0.1:1).
//   node maqueta_frenoadv.js todos [carpeta-extension-v2] --j 2
//   node maqueta_frenoadv.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'frenoadv-ventana-recarga,frenoadv-ruta-otra,frenoadv-upgrade-error,frenoadv-error-juntos,frenoadv-carrera-iniciar,frenoadv-costo-broll';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_frenoadv.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
