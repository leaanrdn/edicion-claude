// Maqueta v2g (27-10, cola-flow-v2h): `puente_flow.py recargar` (recarga la extensión + F5, SÓLO sin nada en vuelo) y
// `subir` / la subida automática del producto. Une el arnés (arnes_v2c.js) con escenarios_v2g.js. Escenario en FALLA =
// hallazgo abierto. NO abre Flow ni ningún navegador; sin puerto (el puente lo finge FLOW.alFetch).
//   node maqueta_v2g.js todos [carpeta-extension-v2] --j 2
//   node maqueta_v2g.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'v2g-recargar-quieto,v2g-recargar-corriendo,v2g-recargar-pausa-generando,v2g-recargar-bajando,v2g-recargar-freno,v2g-producto-broll,v2g-producto-aroll,v2g-producto-espera,v2g-producto-no-aparece,v2g-producto-puente-niega,v2g-producto-dos-nuevas,v2g-producto-huella,v2g-subir-manual,v2g-subir-tras-frenar,v2g-json-ruta,v2g-derechos-acepta,v2g-derechos-sin-boton,v2g-derechos-subir,v2g-derechos-vuelve,v2g-derechos-vuelve-subir,v2g-cartel-novedades,v2g-cartel-desconocido,v2g-cartel-desconocido-subir,v2g-lista-tapa,v2g-cartel-fuera,v2g-cartel-desconocido-breve,v2g-cartel-novedades-arranque';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_v2g.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
