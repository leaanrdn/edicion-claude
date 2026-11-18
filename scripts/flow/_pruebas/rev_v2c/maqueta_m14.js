// Maqueta del grupo «m14» — Cola Flow 0.7.2.14 (coordinador 06-11): G (al PRIMER «actividad inusual», FRENO TOTAL: ni sonda, ni
// reintento, ni enfriada, ni cambio de cuenta solo), E (la pausa entre envíos contada desde que el ítem puede salir) y A (con la
// pestaña de Flow oculta no sale nada nuevo; sigue sola al volver). Une el arnés (arnes_v2c.js) con escenarios_m14.js.
// NO abre Flow ni ningún navegador; sin puerto.
//   node maqueta_m14.js todos [carpeta-extension-v2] --j 1
//   node maqueta_m14.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'm14-inusual-freno,m14-inusual-cuenta,m14-inusual-2h,m14-pausa-cupo-tarde,m14-oculta-retiene,m14-oculta-vuelve,m14-oculta-armando,m14-oculta-sonda,m14-ajustes-reintento';   // la lista de «todos» de ESTA maqueta
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_m14.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
