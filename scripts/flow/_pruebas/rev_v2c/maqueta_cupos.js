// Maqueta del grupo «cupos» — Cola Flow 0.7.2 T5 (BRIEF-072 §2.5): los CUPOS DE FLOW. «Has alcanzado tu límite de uso» con algo
// nuestro en curso = Flow no acepta más generaciones a la vez en ESA cuenta: el tope se aprende (lo que estaba en curso al clic),
// lo que no entra espera a que termine algo nuestro (la corrida sigue «corriendo») y se olvida a las cupos_olvido_s. Sin nada en
// curso es la máquina BLOQUEO (T3). Un aviso de límite solo, sin tarjetas de error, no hace nada.
// Une el arnés (arnes_v2c.js) con escenarios_cupos.js sobre la Flow MULTICUENTA (FLOW.cupos = los cupos de la Flow falsa). NO abre
// Flow ni ningún navegador; sin puerto (el puente apunta a 127.0.0.1:1).
//   node maqueta_cupos.js todos [carpeta-extension-v2] --j 2
//   node maqueta_cupos.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'cu-imagenes,cu-videos,cu-por-tipo,cu-cero-bloqueo,cu-tope-item,cu-olvido,cu-aviso-solo,cu-tope-chico,cu-total,cu-indep-siguen,cu-traba-imagenes,cu-total-viejo';   // la lista de «todos» de ESTA maqueta
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_cupos.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
