// Maqueta del grupo «navorden» — Cola Flow 0.7.1 ronda 3 (04-11): los hallazgos de REVISION-071.md (1: Pausa / Frenar durante un
// cambio de página propio; 2: masBarato; 3: imagen de otra cuenta sin disco; 5: avatar lento; 6: panel de la cuenta; 7: fuera de
// Flow) sobre la Flow MULTICUENTA de arnes_v2c.js (MULTI.perfil). Une arnes_v2c.js con escenarios_navorden.js (misma forma que
// maqueta_cuentas.js). `todos` corre la lista de MAQ_ESCS.
// NO abre Flow, Chrome ni ningún navegador; sin puerto (el puente apunta a 127.0.0.1:1; /api/archivo lo finge FLOW.alFetch).
//   node maqueta_navorden.js todos <carpeta-extension-v2> --j 2
//   node maqueta_navorden.js <esc>[,<esc>…] <carpeta-extension-v2>
'use strict';
const fs = require('fs');
const path = require('path');
const NAV = [];
for (const nav of ['hl', 'cuenta', 'volver']) for (const tipo of ['pausa', 'frenar']) for (const mom of ['a', 'b', 'c']) NAV.push('no-' + nav + '-' + tipo + '-' + mom);
process.env.MAQ_ESCS = [...NAV, 'no-pausa-sin-corrida', 'no-barato-720-gratis', 'no-imagen-sin-disco', 'no-avatar-tarde', 'no-avatar-nunca', 'no-panel-frenar', 'no-panel-tarde', 'no-panel-tarde-oculto', 'no-panel-alarma', 'no-fuera-de-flow', 'no-sin-tab', 'no-empezar-tras-orden', 'no-sin-tab-b', 'no-empezar-tras-orden-b'].join(',');
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_navorden.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
