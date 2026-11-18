// Maqueta del grupo «bloqueo» — Cola Flow 0.7.2 T3 (BRIEF-072 §2.4, §2.7, §12.12 y §5): B1-B9 y R1, la máquina BLOQUEO de Flow
// (actividad inusual y límite general sin nada nuestro en curso: 3 cortos con sonda, rotar la cuenta en el límite, 3 enfriadas y
// pausa sólo panel; notificación de id fijo; Seguir del panel / del puente; bloqMem tras recargar; la imagen elegida fuera del
// disco al rotar). Une el arnés (arnes_v2c.js) con escenarios_bloqueo.js sobre la Flow MULTICUENTA. NO abre Flow ni ningún
// navegador; sin puerto (el puente apunta a 127.0.0.1:1).
//   node maqueta_bloqueo.js todos [carpeta-extension-v2] --j 2
//   node maqueta_bloqueo.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'bl-inusual,bl-inusual-ok,bl-toast,bl-limite-rota,bl-limite-todas,bl-ultra,bl-seguir,bl-limite-tipo,bl-recarga,bl-imagen-disco,bl-en-limite-guardado,bl-en-limite-espera,bl-inusual-saldo,bl-inusual-saldo-vuelo,bl-pausa-encima,bl-recarga-pausa,bl-limite-dos-tipos,bl-limite-unica';   // la lista de «todos» de ESTA maqueta
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_bloqueo.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
