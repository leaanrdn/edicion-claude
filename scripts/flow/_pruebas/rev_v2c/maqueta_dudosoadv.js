// Maqueta ADVERSARIAL del verificador del grupo «dudoso» (26-10). Une arnes_v2c.js con escenarios_dudosoadv.js. Sin Flow ni navegador.
//   node maqueta_dudosoadv.js todos [carpeta-extension-v2] --j 2
//   node maqueta_dudosoadv.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'dudosoadv-sinclic-img,dudosoadv-sinclic-broll,dudosoadv-3vuelo,dudosoadv-reenviar,dudosoadv-dudoso-recarga,dudosoadv-seq-2,dudosoadv-vigia-datastate';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_dudosoadv.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
