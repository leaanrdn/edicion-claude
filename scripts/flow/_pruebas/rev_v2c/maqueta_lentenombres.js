// Maqueta de la LENTE «nombres» (revisor final, 26-10): MISMO arnés (arnes_v2c.js) + escenarios_lentenombres.js.
// ¿Algún camino por el que un archivo salga con nombre equivocado o sin nombre de la cola, se baje 2 veces, o las tarjetas
// de un ítem se crucen con las de otro?  Escenario en FALLA = camino abierto.
//   node maqueta_lentenombres.js todos [carpeta-extension-v2] --j 2
//   node maqueta_lentenombres.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
// (final, 26-10) 'lentenombres-descarga-manual' (N3) queda FUERA de «todos»: no tiene arreglo fiable en código (la extensión no distingue
// quién descarga); se corre a mano con su nombre y es una regla de uso: durante una corrida Leandro no descarga nada en esa pestaña.
process.env.MAQ_ESCS = 'lentenombres-etiquetas-img,lentenombres-descarga-tarde-reintento,lentenombres-pendiente-tardio,lentenombres-pendiente-tardio-real,lentenombres-eleccion-vieja-rehace,lentenombres-ref-subcadena,lentenombres-parcial-tardio-cruza';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_lentenombres.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
