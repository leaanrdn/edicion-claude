// Maqueta del REVISOR FINAL con la lente «cuenta» (26-10) — copia de maqueta_rev_v2c.js que une el MISMO arnés (arnes_v2c.js) con
// escenarios_lentecuenta.js. FALLA = hay un camino por el que, con una señal de CUENTA, la extensión manda / hace clic / escribe / baja
// o el PUENTE puede empezar / seguir / reintentar / alternar. NO abre Flow ni ningún navegador; sin puerto.
//   node maqueta_lentecuenta.js todos [carpeta-extension-v2] --j 2
//   node maqueta_lentecuenta.js <esc>[,<esc>…] [carpeta-extension-v2]
// Carpeta por defecto: la extensión del mismo repo (scripts/flow/extension-v2, dos carpetas arriba de ésta)
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_AZAR_UGC = process.env.MAQ_AZAR_UGC || '';
process.env.MAQ_AZAR_BROLL = process.env.MAQ_AZAR_BROLL || '';
const AZAR_U = process.env.MAQ_AZAR_UGC.split(',').filter(Boolean).map((k) => 'lentecuenta-azar-ugc-' + k);
const AZAR_B = process.env.MAQ_AZAR_BROLL.split(',').filter(Boolean).map((k) => 'lentecuenta-azar-broll-' + k);
process.env.MAQ_ESCS = ['lentecuenta-frases-con-rol', 'lentecuenta-contador-creditos', 'lentecuenta-429-envio-mudo', 'lentecuenta-429-rechazo-1', 'lentecuenta-429-rechazo-3',
  'lentecuenta-clic-en-vuelo-450', 'lentecuenta-clic-en-vuelo-200', 'lentecuenta-sw-reinicio-puente', 'lentecuenta-shadow-dom', 'lentecuenta-frenado-referrer',
  'lentecuenta-aviso-previo-empezar', 'lentecuenta-seguir-carrera', 'lentecuenta-ajustes-acelera', 'lentecuenta-pausa-de-leandro', 'lentecuenta-json-tras-freno',
  'lentecuenta-fase-ajustes', 'lentecuenta-fase-radio', 'lentecuenta-fase-modelo', 'lentecuenta-fase-chip', 'lentecuenta-fase-escribir', 'lentecuenta-fase-enviar',
  'lentecuenta-fase-envio2-en-vuelo', 'lentecuenta-fase-menu-descarga', ...AZAR_U, ...AZAR_B].join(',');   // la lista de «todos» (la lee el arnés)
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_lentecuenta.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
