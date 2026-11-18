// Maqueta del grupo «vista» — Cola Flow 0.7.2 H5 (coordinador 05-11): la vista de Leandro en Flow (la barra de la cuenta fuera de
// la vista, las insignias con el scroll, Flow que sube la grilla al enviar, Leandro que la mueve), la grilla incompleta y el armado
// del envío (⏱). Une el arnés (arnes_v2c.js) con escenarios_vista.js. NO abre Flow ni ningún navegador; sin puerto.
//   node maqueta_vista.js todos [carpeta-extension-v2] --j 1
//   node maqueta_vista.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'h5-saldo-barra,h5-insignias,h5-envio-vista,h5-leandro-scrollea,h5-grilla-borrada,h5-grilla-borrada-f5,h5-grilla-u,h5-grilla-recarga,h5-demora,h5-saldo-otro-scroller,h5-saldo-una-pausa,h5-saldo-una-mano,h5-insignias-quietas';   // la lista de «todos» de ESTA maqueta
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_vista.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
