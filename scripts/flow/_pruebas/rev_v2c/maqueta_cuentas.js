// Maqueta del grupo «cuentas» — Cola Flow 0.7.1 parte B (03-11): 4 cuentas con sesión en el mismo perfil (/u/N/), saldo, el
// modelo más barato, rotar en un punto limpio y forzar ?hl=es, sobre la Flow MULTICUENTA de arnes_v2c.js (MULTI.perfil).
// Une arnes_v2c.js con escenarios_cuentas.js (misma forma que maqueta_bajada.js). `todos` corre la lista de MAQ_ESCS.
// NO abre Flow, Chrome ni ningún navegador; sin puerto (el puente apunta a 127.0.0.1:1; /api/archivo lo finge FLOW.alFetch).
//   node maqueta_cuentas.js todos <carpeta-extension-v2> --j 2
//   node maqueta_cuentas.js <esc>[,<esc>…] <carpeta-extension-v2>
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'cu-hl,cu-ignora-hl,cu-hl-otra-cuenta,cu-hl-perdido,cu-ignora-hl-f5,cu-cambio,cu-en-vuelo,cu-saldo,cu-sin-creditos,cu-desafio,cu-costo-distinto,cu-barato-360,cu-barato-720,cu-solo-veo,cu-solo-veo-8s,cu-imagen-otra-cuenta,cu-img-rota-sin-bajar,cu-destino,cu-orden-es,cu-orden-419,cu-dos-instancias,cu-chip-grilla,cu-chip-grilla-y-caja,cu-s1-sin-saldo-sin-dur,cu-s2-releer,cu-pr1-exacto,cu-pr1b-exacto-spa,cu-pr2-crear,cu-pr2b-crear-spa,cu-pr3-dos,cu-pr4-creando,cu-pr5-new-project,cu-pr6-otro-proyecto,cu-pr7-rota-crear,cu-pr8-anotado-inicio,cu-pr9-borrado,cu-pr4b-vencida,cu-pr10-lista-lenta,cu-pr11-foco,cu-url-cuenta,cu-u1-lp-tarda,cu-u1b-lp-tarda-elegido,cu-u2-lp-sin-dur,cu-u2b-lp-no-ultra,cu-u3-ultra-primero,cu-u4-lp-cobra,cu-pr12-marca-espacio,cu-pr13-sin-marca,cu-a3-empezar-limpio,cu-pr16-lista-proyecto';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_cuentas.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
