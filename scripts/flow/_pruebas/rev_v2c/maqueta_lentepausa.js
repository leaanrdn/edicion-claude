// Maqueta de la lente «pausa» (revisor final, 26-10): Pausa / Seguir / Frenar / recarga / SW / reinicio de Chrome. Une el arnés
// (arnes_v2c.js) con escenarios_lentepausa.js. Escenario en FALLA = hallazgo abierto. NO abre Flow ni ningún navegador; sin puerto.
//   node maqueta_lentepausa.js todos [carpeta-extension-v2] --j 2
//   node maqueta_lentepausa.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'lentepausa-restart-menos90,lentepausa-seguir-fallido,lentepausa-pausa-panel-puente,lentepausa-cancelo-depuracion,lentepausa-carga-borra-dudoso,lentepausa-rechazos-recarga,lentepausa-seguir-desmontaje,lentepausa-alternar-dudoso-potencial,lentepausa-seguir-con-aviso,lentepausa-freno-recarga-sw';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_lentepausa.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
