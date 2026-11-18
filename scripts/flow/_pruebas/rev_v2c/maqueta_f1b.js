// Maqueta F1b (28-10, cola-flow 0.6.1 · arreglos de la revisión R1/R3 · 0.7.2 T5): la ESPERA POR LÍMITE sobrevive a recargar / F5 forzado /
// Frenar+Empezar (T5: la memoria del BLOQUEO, bloqMem, en chrome.storage) y un ítem que sigue chocando con «límite de uso» tiene
// un TOPE de reenvíos (pasa a «error», no se reenvía para siempre). Une el arnés (arnes_v2c.js) con escenarios_f1b.js.
// Escenario en FALLA = hallazgo abierto. NO abre Flow ni ningún navegador; sin puerto.
//   node maqueta_f1b.js todos [carpeta-extension-v2] --j 2
//   node maqueta_f1b.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'f1b-memoria-f5-forzado,f1b-memoria-frenar-empezar,f1b-memoria-tarjetas,f1b-memoria-vieja,f1b-tope-por-item';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_f1b.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
