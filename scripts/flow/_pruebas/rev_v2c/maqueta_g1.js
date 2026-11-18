// Maqueta G1 (28-10, cola-flow 0.6.1 · arreglo Opus G1 de la revisión): el LÍMITE de uso de Flow.
// H1: el envío que volvió a la cola por «no salió nada» se recuerda en el storage (prog[id].perdido_img|_vid): unas tarjetas
// tardías tras un F5 o tras Frenar + `cola --estado` + Empezar lo vuelven DUDOSO, nunca un 2.º envío del mismo prompt.
// H2: con un límite de CUALQUIER tipo no sale ningún envío nuevo mientras dura (al vencer, la prueba, como siempre).
// M1 (revisión RB): al vencer la espera, UNA prueba para todos los límites abiertos y lo demás espera su resultado.
// Triaje: Frenar + Empezar seguidos con el límite abierto → el Empezar espera a que termine de frenar y sigue (no «pruebo ya»).
// Une el arnés (arnes_v2c.js) con escenarios_g1.js. Escenario en FALLA = hallazgo abierto. NO abre Flow ni ningún navegador; sin puerto.
//   node maqueta_g1.js todos [carpeta-extension-v2] --j 1
//   node maqueta_g1.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'g1-tardia-f5,g1-tardia-f5-curso,g1-tardia-frenar-cola,g1-tardia-frenar-cola-curso,g1-freno-total-imagen,g1-freno-total-video,g1-frenar-empezar-ya,g1-m1-otro-tipo-rafaga,g1-m1-toast-sin-pendiente';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_g1.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
