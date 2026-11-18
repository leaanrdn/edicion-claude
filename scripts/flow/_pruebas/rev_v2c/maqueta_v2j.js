// Maqueta v2j/v2k (27-10, cola-flow-v2k): «Cola Flow v2» 0.5.0 — el puente opera la generación (sigue tras recarga /
// cambio de página / error nuevo; NO con desafío ni costo), el «límite de uso» de Flow espera (no frena), uno POR TIPO (el
// de las imágenes no frena los videos) y `elegir --de-leandro`. Une el arnés (arnes_v2c.js) con escenarios_v2j.js.
// Escenario en FALLA = hallazgo abierto. NO abre Flow ni ningún navegador; sin puerto.
//   node maqueta_v2j.js todos [carpeta-extension-v2] --j 2
//   node maqueta_v2j.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'v2j-puente-tras-recarga,v2j-puente-cambio-pagina,v2j-puente-error-desconocido,v2j-puente-modal-cuenta,v2j-puente-modal-y-cuenta,v2j-puente-desafio,v2j-puente-costo,v2j-limite-con-tarjetas,v2j-limite-sin-tarjetas,v2j-limite-tarjetas-error,v2j-limite-no-se-va,v2j-ritmo,v2k-videos-siguen,v2k-toast-imagen-video-sale,v2j-elegir-de-leandro,v2j-fin-imagenes,v2m-dudoso-alternar,v2m-dudoso-reintentar-nada,v2m-dudoso-reintentar-salio,v2m-dudoso-desafio';
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_v2j.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
