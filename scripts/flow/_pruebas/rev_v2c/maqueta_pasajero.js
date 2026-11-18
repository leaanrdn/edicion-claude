// Maqueta del grupo «pasajero» — Cola Flow 0.7.2 T2 (BRIEF-072 §2.2 y §5): P1-P7, el reintento del FALLO PASAJERO de Flow (hasta 10,
// por la caja del prompt, espera desde que se vio la falla, no suma en 3 de 5 salvo el rechazo final, no traba a los demás, el ×3
// parcial no se reintenta, el k sobrevive a la recarga). Une el arnés (arnes_v2c.js) con escenarios_pasajero.js. NO abre Flow ni
// ningún navegador; sin puerto (el puente apunta a 127.0.0.1:1).
//   node maqueta_pasajero.js todos [carpeta-extension-v2] --j 2
//   node maqueta_pasajero.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'pas-uno,pas-diez,pas-ventana,pas-sigue,pas-parcial,pas-recarga,pas-video-sorry,pas-rara,pas-nada-imagen,pas-nada-imagen-dos,pas-nada-video';   // la lista de «todos» de ESTA maqueta
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_pasajero.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
