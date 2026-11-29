// Maqueta v2l (27-10, cola-flow-v2n): la 0.6.0 «control total» — mirar, captura, pestanas, f5, enfocar, abrir, huellas,
// content huérfano y el modelo de video FIJO (Veo 3.1 - Lite [Lower Priority]). Une el arnés (arnes_v2c.js) con
// escenarios_v2l.js. Escenario en FALLA = hallazgo abierto. NO abre Flow ni ningún navegador; sin puerto.
//   node maqueta_v2l.js todos [carpeta-extension-v2] --j 2
//   node maqueta_v2l.js <esc>[,<esc>…] [carpeta-extension-v2]
// (0.6.0 v2r, fusionada con la 0.5.0) v2l-limite-postfusion ya está en «todos» (señalAviso de la 0.5.0 presente).
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'v2l-mirar-tarjetas,v2l-mirar-corrida,v2l-desafio,v2l-url-query,v2l-f5-en-vuelo,v2l-f5-sin-contestar,v2l-recargar-desafio,v2l-descartada,v2l-f5-freno,v2l-enfocar-corriendo,v2l-abrir,v2l-abrir-mentra,v2l-abrir-ventana,v2l-abrir-traba,v2l-abrir-huerfana,v2l-abrir-huerfana-vuelo,v2l-ventana-ajena,v2l-seguir-a-propia,v2l-corrida-ventana,v2l-costo,v2l-costo-elegido,v2l-sin-duracion,v2l-huellas,v2l-huerfano,v2l-modelo-cfg-viejo,v2l-modelo-ajustes,v2l-modelo-no-esta,v2l-modelo-no-confirma,v2l-modelo-reintento,v2l-limite-postfusion,v2l-captura-no-dibuja';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_v2l.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
