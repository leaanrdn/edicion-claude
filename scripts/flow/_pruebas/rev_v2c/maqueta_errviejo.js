// Maqueta «errviejo» (28-11, MAYLEN: cada video frenaba con «aparecieron 2 tarjetas nuevas y pedí 1»): MISMO arnes (arnes_v2c.js) +
// escenarios_errviejo.js. Un video x1 con una tarjeta de ERROR vieja en la grilla que Flow redibuja (o monta) al llegar el marcador:
// ¿se atribuye solo, sin frenar? Escenario en FALLA = camino abierto. Ejemplo copiado: maqueta_vuelo2.js.
//   node maqueta_errviejo.js todos [carpeta-extension-v2] --j 2
//   node maqueta_errviejo.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'errviejo-arriba,errviejo-abajo,errviejo-montada';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_errviejo.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
