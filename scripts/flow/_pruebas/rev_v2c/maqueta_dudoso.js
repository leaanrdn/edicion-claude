// Maqueta del grupo «dudoso» (G2, 26-10) — Cola Flow v2: H2 (un dudoso de CUALQUIER tipo frena todo envío), H10 (el vigía mira
// atributos), H13 (recarga entre «g sin clic» y el clic), H16 (SEQ y ventana tras reintentar). Une el arnés del revisor
// (arnes_v2c.js) con escenarios_dudoso.js. NO abre Flow ni ningún navegador; sin puerto (el puente apunta a 127.0.0.1:1).
//   node maqueta_dudoso.js todos [carpeta-extension-v2] --j 2
//   node maqueta_dudoso.js <esc>[,<esc>…] [carpeta-extension-v2]
// Escenario en FALLA = el hallazgo sigue abierto. «todos» corre SÓLO la lista de abajo (MAQ_ESCS), no la del revisor.
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'dudoso-cruce-v2d,dudoso-video-deriv,dudoso-video-llega,dudoso-vigia-attr,dudoso-vigia-estilo,dudoso-vigia-clase,dudoso-sin-clic,dudoso-seq';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_dudoso.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
