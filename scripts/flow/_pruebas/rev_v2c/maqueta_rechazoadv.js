// Maqueta ADVERSARIA del grupo «rechazo» (verificador, H6/H14). Une arnes_v2c.js con escenarios_rechazoadv.js. NO abre Flow ni navegador.
//   node maqueta_rechazoadv.js todos [carpeta-extension-v2] --j 2
//   node maqueta_rechazoadv.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'rechazoadv-reemplazar,rechazoadv-enflow-reemplazar,rechazoadv-pieza-otra,rechazoadv-pieza-aviso,rechazoadv-pegado,rechazoadv-tipo-elegir,rechazoadv-tipo-alternar,rechazoadv-doble-rechazo,rechazoadv-recarga-pierde,rechazoadv-fallados-viva-puente';   // la lista de «todos»
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_rechazoadv.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
