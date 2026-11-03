// Maqueta G4 (28-10, cola-flow 0.6.1): un alternar / reintentar que entra a PEDIDOS con la corrida terminando (fin normal, Frenar,
// freno de cuenta, cambio de página) recibe respuesta SIEMPRE y se aplica como con la corrida terminada (nunca en el próximo
// arranque). Une el arnés (arnes_v2c.js) con escenarios_g4.js. Escenario en FALLA = hallazgo abierto. NO abre Flow ni navegador; sin puerto.
//   node maqueta_g4.js todos [carpeta-extension-v2] --j 2
//   node maqueta_g4.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'g4-alternar-al-terminar,g4-reintentar-al-terminar,g4-pedido-y-frenar,g4-pedido-y-desafio,g4-pedido-y-cambio-pagina';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_g4.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
