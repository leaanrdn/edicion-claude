// prueba_panel.js (26-10) — el panel REAL de Cola Flow v2 (extension-v2/panel.html + comun.js + panel.js) en jsdom,
// con el chrome.* y los estados FALSOS de panel_falso.js. Verifica QUÉ CARTEL aparece y que Seguir/Pausa sigan
// mandando su orden: normal (sin cartel) · freno de cuenta (ROJO, texto exacto de Flow, hora, Seguir en el cartel) ·
// pausa sólo-panel (ÁMBAR «3 rechazos de 5», Seguir) · dudoso (ÁMBAR, se resuelve tocando su fila). Sin navegador.
//   node scripts/flow/_pruebas/prueba_panel.js        (COLA_FLOW_EXT=<otra carpeta extension-v2> = probar otra copia)
'use strict';
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('C:/Users/user/Downloads/EdicionClaude/hyperframes/node_modules/.bun/jsdom@29.1.1/node_modules/jsdom');

const EXT = path.resolve(process.env.COLA_FLOW_EXT || path.join(__dirname, '..', 'extension-v2')) + path.sep;
const HTML = fs.readFileSync(EXT + 'panel.html', 'utf8').replace(/<script\b[^>]*\bsrc="[^"]*"[^>]*><\/script>/g, '');
const CODIGO = ['panel_falso.js', EXT + 'comun.js', EXT + 'panel.js'].map((f) => fs.readFileSync(path.isAbsolute(f) ? f : path.join(__dirname, f), 'utf8'));
const ARCHIVOS = Object.fromEntries(['selectores-v2.json', 'selectores.json'].map((f) => [f, JSON.parse(fs.readFileSync(EXT + f, 'utf8'))]));
const fallas = [];
let chequeos = 0;
const ok = (cond, que) => { chequeos++; if (!cond) fallas.push(que); };
const esperar = (ms) => new Promise((r) => setTimeout(r, ms));
const abiertas = [];

async function abrir(estado) {
  const dom = new JSDOM(HTML, { runScripts: 'outside-only', url: 'file:///C:/cola-flow/panel.html#' + estado });
  const W = dom.window;
  abiertas.push(W);
  W.__ARCHIVOS = ARCHIVOS;
  for (const c of CODIGO) W.eval(c);
  await esperar(250);   // iniciar(): selectores falsos + pintar()
  const $ = (id) => W.document.getElementById(id);
  const cartel = () => ({
    visible: !$('cartel').hidden, rojo: $('cartel').classList.contains('rojo'), ambar: $('cartel').classList.contains('ambar'),
    texto: $('cartel').textContent.replace(/\s+/g, ' ').trim(), seguir: !$('cartelSeguir').hidden, accion: $('cartelAccion').textContent,
  });
  const ordenes = () => W.__ORDENES.map((o) => o.tipo + (o.item ? ':' + o.item : ''));
  const clic = async (el) => { el.click(); await esperar(30); };
  return { W, $, cartel, ordenes, clic };
}

(async () => {
  // ---------------------------------------------------------------- normal (corriendo, 3 a la vez): sin cartel
  {
    const { $, cartel, ordenes, clic, W } = await abrir('broll');
    const c = cartel();
    ok(!c.visible, 'normal: no hay cartel (' + c.texto + ')');
    ok($('estado').textContent.startsWith('Corriendo'), 'normal: estado «Corriendo» → ' + $('estado').textContent);
    ok(!$('pausa').disabled && $('seguir').disabled, 'normal: Pausa habilitada, Seguir no');
    await clic($('pausa'));
    ok(ordenes().includes('pausa'), 'normal: Pausa manda «pausa» → ' + ordenes());
    ok($('lista').querySelectorAll('li').length === 5, 'normal: 5 filas');
    ok($('aLaVez').value === '3', 'normal: a la vez 3');
    ok([...$('modeloImagen').options].map((o) => o.textContent)[0] === 'Nano Banana 2.1', 'normal: imagen por defecto Nano Banana 2.1');
    ok($('elegir').textContent.includes('B03'), 'normal: B03 espera elección');
    // la pausa llega (como la escribe content.js) → Seguir se habilita y manda «seguir»
    await W.chrome.storage.local.set({ run: { estado: 'pausa', msg: 'En pausa (pedida)', vivo: Date.now() } });
    await esperar(300);
    ok(!cartel().visible, 'pausa pedida: sin cartel (sólo lo que resuelve Leandro lleva cartel)');
    ok(!$('seguir').disabled && $('pausa').disabled, 'pausa pedida: Seguir habilitado, Pausa no');
    await clic($('seguir'));
    ok(ordenes().filter((o) => o === 'seguir').length === 1, 'pausa pedida: Seguir manda «seguir» → ' + ordenes());
    // «Claude elige» (26-10 v2d): APAGADO por defecto; el clic manda la orden (la cumple el service worker, sólo del panel)
    const ce = $('claudeElige');
    ok(ce && ce.textContent === 'Claude elige: no' && ce.getAttribute('aria-pressed') === 'false', 'Claude elige: apagado por defecto → ' + (ce && ce.textContent));
    await clic(ce);
    await esperar(50);
    const o1 = W.__ORDENES.filter((o) => o.tipo === 'claude_elige');
    ok(o1.length === 1 && o1[0].si === true, 'Claude elige: el clic manda «claude_elige» si:true → ' + JSON.stringify(o1));
    await W.chrome.storage.local.set({ claudeElige: true });   // lo que guarda el service worker
    await esperar(300);
    ok(ce.textContent === 'Claude elige: sí' && ce.getAttribute('aria-pressed') === 'true', 'Claude elige: prendido → ' + ce.textContent);
    await clic(ce);
    await esperar(50);
    const o2 = W.__ORDENES.filter((o) => o.tipo === 'claude_elige');
    ok(o2.length === 2 && o2[1].si === false, 'Claude elige: el 2.º clic lo apaga (si:false) → ' + JSON.stringify(o2));
    // (0.6.1 v2q) «Bajar videos»: APAGADO por defecto; el clic lo prende EN EL PANEL (con la corrida viva también) y otro lo apaga
    const bv = $('bajarVideos');
    ok(bv && bv.textContent === 'Bajar videos: no' && bv.getAttribute('aria-pressed') === 'false', 'Bajar videos: apagado por defecto → ' + (bv && bv.textContent));
    await clic(bv);
    await esperar(300);
    let cf = (await W.chrome.storage.local.get('cfg')).cfg || {};
    ok(cf.bajarVideos === true && bv.textContent === 'Bajar videos: sí' && bv.getAttribute('aria-pressed') === 'true', 'Bajar videos: el clic lo prende → ' + JSON.stringify(cf) + ' ' + bv.textContent);
    await clic(bv);
    await esperar(300);
    cf = (await W.chrome.storage.local.get('cfg')).cfg || {};
    ok(cf.bajarVideos === false && bv.textContent === 'Bajar videos: no', 'Bajar videos: el 2.º clic lo apaga → ' + JSON.stringify(cf) + ' ' + bv.textContent);
    ok(!W.__ORDENES.some((o) => /bajar/.test(o.tipo)), 'Bajar videos: no es una orden al service worker (lo guarda el panel)');
    // la fila de un ítem LISTO EN FLOW dice «en Flow» y no «bajado HH:MM»
    const pr = (await W.chrome.storage.local.get('prog')).prog || {};
    const id0 = Object.keys(pr)[0];
    await W.chrome.storage.local.set({ prog: { ...pr, [id0]: { ...pr[id0], bajados: {}, t_bajado: null, en_flow: { n: 3, tarjetas: ['m:a', 'm:b', 'm:c'], favorito: null, t: '2026-10-27 16:00:00' } } } });
    await esperar(300);
    const fila = $('lista').querySelector('li') ? $('lista').querySelector('li').textContent : '';
    ok(/en Flow/.test(fila) && !/bajado/.test(fila), 'fila listo en Flow: «en Flow» en vez de «bajado» → ' + fila.replace(/\s+/g, ' ').slice(0, 160));
  }
  // ---------------------------------------------------------------- freno de cuenta: ROJO
  {
    const { $, cartel, ordenes, clic, W } = await abrir('freno');
    const fc = W.__PANEL_FALSO.datos.frenoCuenta;
    const c = cartel();
    ok(c.visible && c.rojo && !c.ambar, 'freno: cartel ROJO → ' + JSON.stringify(c));
    ok(c.texto.includes('«' + fc.texto + '»'), 'freno: texto EXACTO de Flow en el cartel → ' + c.texto);
    ok(c.texto.includes(fc.t.slice(11, 16)), 'freno: la hora (' + fc.t.slice(11, 16) + ') en el cartel → ' + c.texto);
    ok(c.accion === 'Mirá Flow antes de seguir' && c.seguir, 'freno: «Mirá Flow antes de seguir» + Seguir en el cartel → ' + JSON.stringify(c));
    ok($('cartel').firstElementChild && $('cartel').previousElementSibling.tagName === 'HEADER', 'freno: el cartel está arriba (después del encabezado)');
    ok($('estado').textContent === 'Frenada', 'freno: la línea de estado no repite el detalle → ' + $('estado').textContent);
    ok(!$('seguir').disabled, 'freno: el Seguir de abajo también está habilitado');
    await clic($('cartelSeguir'));
    ok(ordenes().join() === 'seguir', 'freno: el Seguir del cartel manda «seguir» (del panel) → ' + ordenes());
    await clic($('seguir'));
    ok(ordenes().join() === 'seguir,seguir', 'freno: el Seguir de abajo manda «seguir» → ' + ordenes());
    // Leandro siguió: content.js borra frenoCuenta y vuelve a correr → el cartel se va
    await W.chrome.storage.local.remove('frenoCuenta');
    await W.chrome.storage.local.set({ run: { estado: 'corriendo', msg: '', vivo: Date.now() } });
    await esperar(300);
    ok(!cartel().visible, 'freno levantado: el cartel se va');
    ok(!$('pausa').disabled, 'freno levantado: Pausa habilitada');
    await clic($('pausa'));
    ok(ordenes().includes('pausa'), 'freno levantado: Pausa manda «pausa»');
    // una orden rechazada se muestra (no se traga el error)
    W.__RESPUESTA = () => ({ ok: false, error: 'No hay una pestaña de Flow abierta' });
    await clic($('pausa'));
    ok($('msg').textContent === 'No hay una pestaña de Flow abierta' && $('msg').classList.contains('mal'), 'orden rechazada: se muestra el error → ' + $('msg').textContent);
  }
  // ---------------------------------------------------------------- pausa sólo-panel (3 rechazos de 5): ÁMBAR
  {
    const { $, cartel, ordenes, clic } = await abrir('pausa3');
    const c = cartel();
    ok(c.visible && c.ambar && !c.rojo, 'pausa3: cartel ÁMBAR → ' + JSON.stringify(c));
    ok(c.texto.includes('3 rechazos de 5'), 'pausa3: «3 rechazos de 5» → ' + c.texto);
    ok(c.accion === 'Mirá Flow y tocá Seguir' && c.seguir, 'pausa3: acción + Seguir en el cartel → ' + JSON.stringify(c));
    ok(c.texto.length < 80, 'pausa3: pocas palabras en el cartel (' + c.texto.length + ' car.) → ' + c.texto);
    ok($('cartel').querySelector('[title*="últimos 5 envíos"]'), 'pausa3: el motivo largo queda en el title');
    const chips = [...$('lista').querySelectorAll('li.error .es')].map((e) => e.textContent);
    ok(chips.length === 3 && chips.every((t) => t === 'rechazado'), 'pausa3: 3 filas «rechazado» → ' + chips);
    ok(!$('seguir').disabled && $('pausa').disabled, 'pausa3: Seguir habilitado, Pausa no');
    await clic($('cartelSeguir'));
    await clic($('seguir'));
    ok(ordenes().join() === 'seguir,seguir', 'pausa3: los dos Seguir mandan «seguir» → ' + ordenes());
  }
  // ---------------------------------------------------------------- dudoso esperando a Leandro: ÁMBAR, se toca la fila
  {
    const { $, cartel, ordenes, clic, W } = await abrir('dudoso');
    const c = cartel();
    ok(c.visible && c.ambar && !c.rojo, 'dudoso: cartel ÁMBAR → ' + JSON.stringify(c));
    ok(c.texto.includes('Dudoso: B03') && c.texto.includes('Mirá Flow · tocá su fila'), 'dudoso: «Dudoso: B03» + acción → ' + c.texto);
    ok(!c.seguir, 'dudoso: sin botón Seguir en el cartel (se resuelve en su fila)');
    const li = $('lista').querySelector('li.dudoso');
    ok(li && li.querySelector('.es').textContent === 'dudoso', 'dudoso: la fila dice «dudoso»');
    ok(li && /saltear/.test(li.title), 'dudoso: la fila explica el toque → ' + (li && li.title));
    await clic(li);
    ok(W.__CONFIRMS.length === 1 && /¿saltear\? No se reenvía/.test(W.__CONFIRMS[0]), 'dudoso: pide OK para saltear → ' + W.__CONFIRMS);
    ok(ordenes().join() === 'alternar:bf-03-hombre-cama-insomnio', 'dudoso: el toque manda «alternar» de B03 → ' + ordenes());
    // con una pausa sólo-panel encima: las dos filas en el mismo cartel ámbar, Seguir visible
    await W.chrome.storage.local.set({ run: { estado: 'pausa', msg: '3 rechazos de Flow en los últimos 5 envíos', soloPanel: '3 rechazos de Flow en los últimos 5 envíos', vivo: Date.now() } });
    await esperar(300);
    const c2 = cartel();
    ok(c2.ambar && c2.texto.includes('3 rechazos de 5') && c2.texto.includes('Dudoso: B03') && c2.seguir, 'dudoso + pausa3: un cartel con las dos → ' + JSON.stringify(c2));
  }
  for (const W of abiertas) W.close();
  console.log('VEREDICTO panel', fallas.length ? 'FALLA\n  - ' + fallas.join('\n  - ') : 'OK (' + chequeos + ' chequeos)');
  process.exit(fallas.length ? 1 : 0);
})().catch((e) => { console.log('VEREDICTO panel FALLA (excepción)\n', e && e.stack || e); process.exit(1); });
