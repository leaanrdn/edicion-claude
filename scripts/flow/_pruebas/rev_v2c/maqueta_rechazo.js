// Maqueta del grupo «rechazo» — Cola Flow v2c (26-10): H6 (un clip RECHAZADO por Flow lo reintenta/saltea SÓLO Leandro, desde el panel;
// sus tarjetas de error no son un «error nuevo» al reenviarlo) y H14 (cargar una lista no borra la pausa «sólo panel»).
// Une el arnés (arnes_v2c.js) con escenarios_rechazo.js. NO abre Flow ni ningún navegador; sin puerto.
//   node maqueta_rechazo.js todos [carpeta-extension-v2] --j 2
//   node maqueta_rechazo.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'rechazo-panel-reintenta,rechazo-viva,rechazo-fallados-puente,rechazo-carga-muerta';   // la lista de «todos»
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_rechazo.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
