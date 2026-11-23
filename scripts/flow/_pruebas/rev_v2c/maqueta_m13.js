// Maqueta del grupo «m13» — Cola Flow 0.7.2.13 (coordinador 05-11): lo nuevo de la 0.7.2.13 (la imagen elegida NO se baja: queda en
// Flow y la derivada y los videos la toman de ahí; el opt-in; la madre repuesta del manifiesto; el orden de ponerImagen sin mover la
// vista y el respaldo «Favoritos» de la lista; «↕»: el renglón, un clic no es un scroll, la barra, el rebase; el clic con la pestaña oculta; Chrome minimizado: el tic, autoDiscardable, el descarte). Une el arnés (arnes_v2c.js) con
// escenarios_m13.js. NO abre Flow ni ningún navegador; sin puerto.
//   node maqueta_m13.js todos [carpeta-extension-v2] --j 1
//   node maqueta_m13.js <esc>[,<esc>…] [carpeta-extension-v2]
'use strict';
const fs = require('fs');
const path = require('path');
process.env.MAQ_ESCS = 'm13-img-sin-bajar,m13-img-opt-item,m13-img-opt-cola,m13-img-repuesta,m13-img-lista-fuera,m13-img-lista-visible,m13-img-lista-favoritos,m13-img-abajo-perezosa,m13-img-abajo-larga,m13-orden-por-pieza,m13-vista-hover,m13-vista-clic-corazon,m13-vista-barra,m13-vista-rebase,m13-oculto-rapido,m13-oculto-falla,m13-oculto-eco,m13-min-tic,m13-min-descarte,m13-inestable-quieto,m13-baja-ya-costo,m13-dudoso-f5-reintentar,m13-dudoso-f5-salio,m13-img-dep-de-nuevo-salteada,m13-img-dep-solo-id,m13-img-abajo-tope,m13-dudoso-auto-ajenas,m13-img-elegida-resube,m13-dudoso-f5-restos,m13-dudoso-f5-regenerar,m13-dudoso-f5-curso-ajeno,m13-img-reelegir';   // la lista de «todos» de ESTA maqueta
const src = fs.readFileSync(path.join(__dirname, 'arnes_v2c.js'), 'utf8') + '\n' + fs.readFileSync(path.join(__dirname, 'escenarios_m13.js'), 'utf8');
// eslint-disable-next-line no-new-func
new Function('require', '__filename', '__dirname', 'process', 'module', src)(require, __filename, __dirname, process, module);
