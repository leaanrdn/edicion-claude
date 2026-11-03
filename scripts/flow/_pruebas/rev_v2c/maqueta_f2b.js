// Maqueta F2b (28-10, cola-flow 0.6.1): «dudoso: alternar y mirada» — alternar ×2 de un ambiguo sin mirar Flow, la mirada con un
// detector ciego, alternar del puente sobre un «listo en Flow». Une el arnés (arnes_v2c.js) con escenarios_f2b.js.
// Escenario en FALLA = hallazgo abierto. NO abre Flow ni ningún navegador.
//   node maqueta_f2b.js todos [carpeta-extension-v2] --j 2
//   node maqueta_f2b.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'f2b-alternar-ambiguo,f2b-mirada-ciega,f2b-mirada-reciclada,f2b-alternar-en-flow';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_f2b.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
