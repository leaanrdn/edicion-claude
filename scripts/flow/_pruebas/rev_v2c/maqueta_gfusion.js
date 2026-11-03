// Maqueta gfusion (28-10, cola-flow 0.6.1, fusión G = v2q + G1-G4): las INTERACCIONES entre arreglos (PEDIDOS-FUSION-G.md A.6).
// Une el arnés (arnes_v2c.js vía arnes_v2s.js: + puente REAL en un proceso propio) con escenarios_gfusion.js. NO abre Flow ni
// ningún navegador; el puente usa CASA y Downloads temporales en COLA_FLOW_PRUEBA_PUERTO + 20 + n.º de escenario.
//   node maqueta_gfusion.js todos [carpeta-extension-v2] --j 1
//   node maqueta_gfusion.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'gf-sinfoto-cola-pegada,gf-perdido-repegar,gf-perdido-vaciar,gf-perdido-cola-reemplazar,gf-limite-pedidos,gf-alternar-cerrando,gf-alternar-cerrando-lento,gf-reintentar-cerrando,gf-reintentar-cerrando-lento,gf-seguir-cerrando-pagina,gf-seguir-cerrando-limite,gf-seguir-cerrando-limite-cola,rc-seguir-cerrando-limite-cola-12s,rc-seguir-cerrando-limite-cola-15s';
const { fuente } = require('./arnes_v2s.js');
const src = fuente() + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_gfusion.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
