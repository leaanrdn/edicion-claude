// Maqueta del grupo «freno» — arreglo de la revisión Cola Flow v2c (26-10): H3 (recarga / URL / volver de Google), H4 (error desconocido),
// H15 (freno en memoria), H17 (costo en el último vistazo). Une el arnés (arnes_v2c.js) con escenarios_freno.js. Escenario en FALLA = hallazgo abierto.
// NO abre Flow ni ningún navegador; sin puerto (el puente apunta a 127.0.0.1:1). RAM: ≈ 150-250 MB por proceso.
//   node maqueta_freno.js todos [carpeta-extension-v2] --j 2
//   node maqueta_freno.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'freno-url,freno-desconocido,freno-alarma-puente,freno-costo,freno-referrer';   // la lista de «todos» de ESTA maqueta
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_freno.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
