// Maqueta del grupo «modelos» — Cola Flow 0.7.2 T4 (BRIEF-072 §2.6, decisiones #4 y #5 de Leandro): el LÍMITE DIARIO DE UN
// MODELO de imagen (Nano Banana Pro / 2.1 / 2 Lite) → el mismo ítem sale con el modelo siguiente, sin rechazo, sin «3 de 5», sin
// tope y sin espera; los 3 limitados en una cuenta → rotar (o pausa, según limite_modelo_todos); un video con ese aviso sigue
// como límite general (nunca pasa a un modelo más caro). + (revisión T1-T3 #7) el bloqueo que golpea antes de ver la cuenta.
// Une el arnés (arnes_v2c.js) con escenarios_modelos.js sobre la Flow MULTICUENTA. NO abre Flow ni ningún navegador; sin puerto
// (el puente apunta a 127.0.0.1:1).
//   node maqueta_modelos.js todos [carpeta-extension-v2] --j 2
//   node maqueta_modelos.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'md-cuenta-tarde,md-cuenta-sin,md-cuenta-seguir,md-sigue-otro,md-todos-pausa,md-todos-rotar,md-sin-nombre,md-video-general,md-aviso-otro,md-inusual-modelo,md-toast-modelo,md-no-ofrece,md-pausa-video,md-cuenta-choque';   // la lista de «todos» de ESTA maqueta
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_modelos.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
