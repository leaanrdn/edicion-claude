// Maqueta del grupo «clases» — Cola Flow 0.7.2 T1 (BRIEF-072 §5): E1-E8 (la clase del aviso de Flow, Queued, «NN %», la alarma del
// % quieto, el inusual viejo, el freno de cuenta que no cambia) y J1-J2 (literales en el json, regla 05-11 a). Une el arnés
// (arnes_v2c.js) con escenarios_clases.js. NO abre Flow ni ningún navegador; sin puerto (el puente apunta a 127.0.0.1:1).
//   node maqueta_clases.js todos [carpeta-extension-v2] --j 2
//   node maqueta_clases.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'clases-politicas-en,clases-politicas-es,clases-desconocida,clases-queued,clases-pct,clases-pct-quieto,clases-inusual-viejo,clases-freno-cuenta,clases-json-pasajero,clases-json-lp,clases-json-lp-marca,clases-pct-generando,clases-informativos';   // la lista de «todos» de ESTA maqueta
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_clases.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
