// Maqueta RB (28-10, revisión Opus RB de los arreglos G1-G4): arnes_v2c.js + escenarios_rb.js. FALLA = hallazgo. Sin Flow, sin navegador, sin puerto.
//   node maqueta_rb.js todos [carpeta-extension-v2] --j 1
//   node maqueta_rb.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'rb-otro-tipo-rafaga,rb-toast-sin-pendiente,rb-pedidos-en-limite,rb-perdido-reemplazar,rb-perdido-vaciar,rb-perdido-f5-reemplazar,rb-perdido-f5-vaciar,rb-perdido-f5-cola,rb-perdido-f5-vaciar-cola,rb-pegado-perdido-vaciar,rb-pegado-perdido-f5-vaciar';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_rb.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
