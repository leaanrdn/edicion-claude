// Maqueta del grupo «avisos» (G4, 26-10) — copia de maqueta_rev_v2c.js que une el MISMO arnés (arnes_v2c.js, con 2 ganchos
// de G4: FLOW.alLeer en storageDe().get y los shims W.DataTransfer / W.DragEvent) con escenarios_avisos.js. Prueba H5 · H8 ·
// H9 · H12 de Downloads/ESTRATEGIA-2026-10-26/REVISION-COLA-FLOW-V2C.md. NO abre Flow ni ningún navegador; sin puerto.
//   node maqueta_avisos.js todos [carpeta-extension-v2] --j 2
//   node maqueta_avisos.js <esc>[,<esc>…] [carpeta-extension-v2]
// Carpeta por defecto: la extensión del mismo repo (scripts/flow/extension-v2, dos carpetas arriba de ésta)
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'avisos-benignos,avisos-apostrofo,avisos-sin-rol-frases,avisos-sorry-iframe,avisos-subida,avisos-subida-pagina,avisos-sin-rol-cuenta,avisos-benignos-limite,avisos-subida-esperando,avisos-listas,avisos-subida-derechos,avisos-subida-novedades,avisos-subida-desconocido';   // la lista de «todos» (la lee el arnés)
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_avisos.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
