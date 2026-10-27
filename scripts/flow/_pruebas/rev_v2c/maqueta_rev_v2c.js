// Maqueta del REVISOR — Cola Flow v2c (26-10). Une el arnés (arnes_v2c.js = scripts/flow/_pruebas/maqueta_cortes_v2.js
// l.9-475 con 4 ganchos más: demoraBajada, alCalidad, demoraFin, TECLAS) con escenarios_v2c.js, que prueba los
// hallazgos NUEVOS de Downloads/ESTRATEGIA-2026-10-26/REVISION-COLA-FLOW-V2C.md. Escenario en FALLA = hallazgo abierto.
// NO abre Flow ni ningún navegador; sin puerto (el puente apunta a 127.0.0.1:1). RAM: ≈ 150-250 MB por proceso.
//   node maqueta_rev_v2c.js todos [carpeta-extension-v2] --j 2
//   node maqueta_rev_v2c.js <esc>[,<esc>…] [carpeta-extension-v2]
// Carpeta por defecto: la extensión del mismo repo (scripts/flow/extension-v2, dos carpetas arriba de ésta)
// «todos» corre 9 de los 10: «dudoso-cruce» quedó OBSOLETO con v2d (una imagen dudosa frena también los videos y su espera
// «B enviado» no ocurre nunca; falla siempre por diseño) y lo reemplaza «dudoso-cruce-v2d» de maqueta_dudoso.js.
// Sigue en escenarios_v2c.js, por si se quiere correr por nombre.
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'frases-v2c,freno-bajando,frenar-bajando,puente-tras-recarga,desconocido-cuenta,aviso-sin-rol,reenvio-rechazado-puente,escape-tras-freno,iframe-cuenta';   // la lista de «todos» (la lee el arnés)
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_v2c.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
