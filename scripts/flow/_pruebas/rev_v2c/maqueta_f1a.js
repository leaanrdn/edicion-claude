// Maqueta F1a (28-10, cola-flow 0.6.1): reenvío tras LÍMITE y llegada de tarjetas — tarjeta ya terminada que no cuenta como «no salió
// nada», cartel viejo del OTRO tipo, tarjeta rara/de error con hermanas generando, tarjetas tardías antes del reenvío. Une el arnés
// (arnes_v2c.js) con escenarios_f1a.js. Escenario en FALLA = hallazgo abierto. NO abre Flow ni ningún navegador; sin puerto.
//   node maqueta_f1a.js todos [carpeta-extension-v2] --j 2
//   node maqueta_f1a.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'f1a-limite-tarjeta-terminada,f1a-cartel-otro-tipo,f1a-tarjeta-rara-hermanas,f1a-error-hermanas-generando,f1a-tarjeta-tardia-reenvio';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_f1a.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
