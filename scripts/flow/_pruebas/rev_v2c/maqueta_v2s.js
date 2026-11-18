// Maqueta v2s (28-10, T2 ensayo de la actualización 0.4.0 → 0.6.1): une el arnés (arnes_v2c.js, SIN tocar) + arnes_v2s.js (cambiar
// de carpeta de extensión: arranque en frío / recarga en caliente / puente real) + escenarios_v2s.js. NO abre Flow ni ningún navegador.
//   node maqueta_v2s.js gen-c6                 → genera _ensayo/storage-c6-*.json CON LA 0.4.0 (una vez; ~5 min)
//   node maqueta_v2s.js todos --j 2            → los 8 escenarios (+ sus variantes)
//   node maqueta_v2s.js <esc>[,<esc>…]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'frio-c6,p04-tarjetas-quietas,p04-sin-tarjetas,p04-tarjetas-ajenas,caliente-con-dudoso,caliente-limpio,ventana-mixta,c1-tras-c6';
const { fuente } = require('./arnes_v2s.js');
const src = fuente() + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_v2s.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
