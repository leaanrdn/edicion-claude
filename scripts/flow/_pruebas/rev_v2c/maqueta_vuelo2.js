// Maqueta «vuelo2» (15-11, freno H77 ref6-aroll-V4r): MISMO arnes (arnes_v2c.js) + escenarios_vuelo2.js. Dos videos en vuelo y
// la grilla que Flow redibuja al llegar las tarjetas del 2.o: ¿cada uno se atribuye a SU item sin frenar cuando la informacion
// alcanza, y frena (ambiguo) cuando no? Escenario en FALLA = camino abierto.
//   node maqueta_vuelo2.js todos [carpeta-extension-v2] --j 2
//   node maqueta_vuelo2.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'vuelo2-redibuja,vuelo2-redibuja-urls,vuelo2-redibuja-mano';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_vuelo2.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
