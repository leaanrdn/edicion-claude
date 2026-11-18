// Maqueta v2q (27-10, cola-flow-v2q): la 0.6.1 — «bajar videos» APAGADO por defecto (los videos los baja Leandro):
// listo en Flow + huellas, sin reenvíos, el puente no la cambia con la corrida viva, prendida = lo de siempre. Une el
// arnés (arnes_v2c.js) con escenarios_v2q.js. Escenario en FALLA = hallazgo abierto. NO abre Flow ni ningún navegador.
//   node maqueta_v2q.js todos [carpeta-extension-v2] --j 2
//   node maqueta_v2q.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'v2q-defecto,v2q-panel-prende,v2q-prendida';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_v2q.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
