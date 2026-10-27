// Maqueta ADVERSARIAL del grupo «avisos» (verificador, 26-10): MISMO arnés (arnes_v2c.js) + escenarios_avisosadv.js.
//   node maqueta_avisosadv.js todos [carpeta-extension-v2] --j 2
//   node maqueta_avisosadv.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'avisosadv-subida-pausa-esperando,avisosadv-subida-freno-esperando,avisosadv-subida-pausa-antes,avisosadv-sin-rol-resto-a,avisosadv-sin-rol-resto-b,avisosadv-iframe-estilos,avisosadv-benignos-limite';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_avisosadv.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
