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
const CF_CUENTAS = () => ['leannnroldan@gmail.com', 'leaaroldan@gmail.com', 'lean.rldn@gmail.com', 'kojicobeauty@gmail.com'];   // (0.7.2.17 A1) CF.CUENTAS_DEF quedó con UNA (leaaroldan): las 4 de antes, explícitas (antes: las 4 de comun.js)
const abiertas = [];
const p2 = (n) => String(n).padStart(2, '0');
const hace0 = () => { const d = new Date(); return `${d.getFullYear()}-${p2(d.getMonth() + 1)}-${p2(d.getDate())} ${p2(d.getHours())}:${p2(d.getMinutes())}:${p2(d.getSeconds())}`; };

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
    // (0.6.1 v2q) «Bajar videos»: el clic lo cambia EN EL PANEL (con la corrida viva también) y otro lo vuelve atrás.
    // (0.7.1 parte B) CAMBIO DE PRUEBA: la regla 03-11 lo PRENDE por defecto → el 1.er clic lo apaga y el 2.º lo prende
    const bv = $('bajarVideos');
    ok(bv && bv.textContent === 'Bajar videos: sí' && bv.getAttribute('aria-pressed') === 'true', 'Bajar videos: prendido por defecto → ' + (bv && bv.textContent));
    await clic(bv);
    await esperar(300);
    let cf = (await W.chrome.storage.local.get('cfg')).cfg || {};
    ok(cf.bajarVideos === false && bv.textContent === 'Bajar videos: no' && bv.getAttribute('aria-pressed') === 'false', 'Bajar videos: el clic lo apaga → ' + JSON.stringify(cf) + ' ' + bv.textContent);
    await clic(bv);
    await esperar(300);
    cf = (await W.chrome.storage.local.get('cfg')).cfg || {};
    ok(cf.bajarVideos === true && bv.textContent === 'Bajar videos: sí', 'Bajar videos: el 2.º clic lo prende → ' + JSON.stringify(cf) + ' ' + bv.textContent);
    ok(!W.__ORDENES.some((o) => /bajar/.test(o.tipo)), 'Bajar videos: no es una orden al service worker (lo guarda el panel)');
    // la fila de un ítem LISTO EN FLOW dice «en Flow» y no «bajado HH:MM»
    const pr = (await W.chrome.storage.local.get('prog')).prog || {};
    const id0 = Object.keys(pr)[0];
    await W.chrome.storage.local.set({ prog: { ...pr, [id0]: { ...pr[id0], bajados: {}, t_bajado: null, en_flow: { n: 3, tarjetas: ['m:a', 'm:b', 'm:c'], favorito: null, t: '2026-10-27 16:00:00' } } } });
    await esperar(300);
    const fila = $('lista').querySelector('li') ? $('lista').querySelector('li').textContent : '';
    ok(/en Flow/.test(fila) && !/bajado/.test(fila), 'fila listo en Flow: «en Flow» en vez de «bajado» → ' + fila.replace(/\s+/g, ' ').slice(0, 160));
    // (0.7.1 parte B, puntos 6 y 7) las cuentas: una fila por cuenta en el orden de cfg.cuentas, ▸ = la de la pestaña, saldo
    // (estimado), renovación, proyecto o «sin proyecto», «no está en el perfil de Chrome». Y el 409 del puente (otra Cola Flow)
    const CU = CF_CUENTAS(W);
    await W.chrome.storage.local.set({ cfg: { ...cf, cuentas: CU, proyectos: { [CU[0]]: '25c52755-2314-493b-8349-f910aa55fc9d' } },
      cuentas: { [CU[0]]: { saldo: 14, unidad: 'puntos', renueva: '20:42', idioma: 'es' }, [CU[1]]: { saldo: 43, unidad: 'créditos', estimado: true, idioma: 'es-419' }, [CU[3]]: { no_esta: true } },
      run: { estado: 'corriendo', msg: '', vivo: Date.now(), cuenta: CU[0] } });
    await esperar(300);
    const filas = [...$('cuentas').children].map((x) => x.textContent);
    const u = (e) => e.split('@')[0];
    ok(filas.length === 4 && filas.every((t, i) => t.includes(u(CU[i]) + ':')), 'cuentas: 4 filas en el orden de cfg.cuentas → ' + JSON.stringify(filas));
    ok(/^▸ /.test(filas[0] || '') && !filas.slice(1).some((t) => /^▸/.test(t)), 'cuentas: ▸ sólo en la de la pestaña → ' + JSON.stringify(filas));
    ok(/14 puntos/.test(filas[0] || '') && /se renuevan 20:42/.test(filas[0] || '') && /proyecto …55fc9d/.test(filas[0] || ''), 'cuentas: saldo · renovación · proyecto → ' + filas[0]);
    ok(/43 créditos \(estimado\)/.test(filas[1] || '') && /sin proyecto/.test(filas[1] || ''), 'cuentas: estimado + «sin proyecto» → ' + filas[1]);
    ok(/saldo sin leer/.test(filas[2] || ''), 'cuentas: «saldo sin leer» → ' + filas[2]);
    ok(/no está en el perfil de Chrome/.test(filas[3] || '') && $('cuentas').children[3].className === 'mal', 'cuentas: «no está en el perfil de Chrome» en rojo → ' + filas[3]);
    ok(!filas.some((t) => /@/.test(t)), 'cuentas: el panel muestra el usuario, sin el dominio → ' + JSON.stringify(filas));
    await W.chrome.storage.local.set({ puente: { ok: false, error: 'Hay otra Cola Flow conectada (otro perfil de Chrome): apagá una', t: Date.now() },
      otraInstancia: { msg: 'Hay otra Cola Flow conectada (otro perfil de Chrome): apagá una', t: Date.now() } });
    await esperar(300);
    ok($('puente').textContent === 'puente: otra Cola Flow' && !$('puente').classList.contains('on') && /apagá una/.test($('puente').title), 'dos instancias: el chip dice «puente: otra Cola Flow» → ' + $('puente').textContent + ' · ' + $('puente').title);
    const c0 = $('cuentas').children[0];
    ok(c0 && c0.className === 'mal' && c0.textContent === '⚠ Hay otra Cola Flow conectada (otro perfil de Chrome): apagá una', 'dos instancias: el aviso arriba de las cuentas → ' + (c0 && c0.textContent));
    await W.chrome.storage.local.remove('otraInstancia');
    await W.chrome.storage.local.set({ puente: { ok: true, error: null, t: Date.now() } });
    await esperar(300);
    ok($('puente').textContent === 'puente ✓' && $('cuentas').children.length === 4, 'dos instancias: al volver a ser la dueña el aviso se va → ' + $('puente').textContent);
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
  // ---------------------------------------------------------------- (0.7.2 T1, BRIEF §2.13 / §5 «Panel») K1-K8: run.cartel y la fila
  const largoDe = ($) => ($('cartel').querySelector('.largo') || {}).textContent || '';
  const hm = (t) => String(t || '').slice(11, 16);
  // K1 · «Sin duración» (pausa suave automática SIN soloPanel): ámbar, «⏸ Sin duración · HH:MM», el motivo largo VISIBLE, Seguir
  {
    const { $, cartel, ordenes, clic, W } = await abrir('duracion072');
    const ct = W.__PANEL_FALSO.datos.run.cartel;
    const c = cartel();
    ok(c.visible && c.ambar && !c.rojo, 'K1: cartel ÁMBAR con una pausa sin soloPanel → ' + JSON.stringify(c));
    ok(c.texto.startsWith('⏸ Sin duración · ' + hm(ct.t)), 'K1: título «⏸ Sin duración · HH:MM» → ' + c.texto.slice(0, 80));
    const lg = largoDe($);
    ok(lg.length > 40 && lg.length <= 160 && /No encuentro la duración del video/.test(lg), 'K1: el motivo largo VISIBLE en el cartel (≤160) → «' + lg + '»');
    ok(c.accion === 'Mirá Flow y tocá Seguir' && c.seguir, 'K1: «Mirá Flow y tocá Seguir» + Seguir → ' + JSON.stringify(c));
    await clic($('cartelSeguir'));
    ok(ordenes().join() === 'seguir', 'K1: el Seguir del cartel manda «seguir» → ' + ordenes());
    // K8 · Seguir → content.js borra run.cartel (orden 'seguir') → el cartel se va
    await W.chrome.storage.local.set({ run: { ...W.__PANEL_FALSO.datos.run, estado: 'corriendo', msg: '', cartel: null } });
    await esperar(300);
    ok(!cartel().visible, 'K8: sin run.cartel (tras Seguir) el cartel se va → ' + JSON.stringify(cartel()));
    // el estado 0.7.1 (sin run.cartel) sigue sin cartel: lo que se ve en la muestra 9
    const v = await abrir('duracion');
    ok(!v.cartel().visible, 'K1: el estado viejo sin run.cartel no inventa cartel → ' + JSON.stringify(v.cartel()));
  }
  // K2 · FUERA DE FLOW (sólo panel, cartel de background.js): «⏸ Fuera de Flow», no «⏸ Pausa»
  {
    const { $, cartel } = await abrir('fuera072');
    const c = cartel();
    ok(c.visible && c.ambar && /^⏸ Fuera de Flow · \d\d:\d\d/.test(c.texto) && !/⏸ Pausa/.test(c.texto), 'K2: «⏸ Fuera de Flow · HH:MM» → ' + c.texto.slice(0, 90));
    ok(/La pestaña quedó fuera de Flow/.test(largoDe($)) && c.seguir, 'K2: el motivo largo visible + Seguir → ' + largoDe($));
  }
  // K3 · «3 rechazos de 5» con run.cartel (el corto lo pone content.js) y el texto de Flow; el viejo (pausa3) ya se probó arriba
  {
    const { $, cartel } = await abrir('pausa3c');
    const c = cartel();
    ok(c.visible && c.ambar && /^⏸ 3 rechazos de 5 · \d\d:\d\d/.test(c.texto), 'K3: «⏸ 3 rechazos de 5 · HH:MM» → ' + c.texto.slice(0, 90));
    ok(c.texto.includes('«no se pudo generar: infringe nuestras políticas»') && c.seguir, 'K3: el texto de Flow + Seguir → ' + c.texto.slice(0, 160));
    const chips = [...$('lista').querySelectorAll('li.error .es')].map((e) => e.textContent);
    ok(chips.length === 3 && chips.every((t) => t === 'rechazado'), 'K3: 3 filas «rechazado» → ' + chips);
  }
  // K4 · la pausa que pidió Leandro con el botón (soloPanel = CF.SOLO_PANEL_PAUSA, sin cartel): SIN cartel; Seguir de abajo habilitado
  {
    const { $, cartel, ordenes, clic, W } = await abrir('pedida');
    ok(W.__PANEL_FALSO.datos.run.soloPanel === W.ColaFlow.SOLO_PANEL_PAUSA, 'K4: el estado falso usa el texto de comun.js → ' + W.__PANEL_FALSO.datos.run.soloPanel);
    ok(!cartel().visible, 'K4: la pausa pedida no lleva cartel → ' + JSON.stringify(cartel()));
    ok(!$('seguir').disabled && $('pausa').disabled, 'K4: Seguir de abajo habilitado, Pausa no');
    await clic($('seguir'));
    ok(ordenes().join() === 'seguir', 'K4: Seguir manda «seguir» → ' + ordenes());
  }
  // K5 · tarjeta con un error que no conozco: «⏸ Error de Flow que no conozco» + el texto EXACTO de Flow
  {
    const { $, cartel, W } = await abrir('rara');
    const ct = W.__PANEL_FALSO.datos.run.cartel;
    const c = cartel();
    ok(c.visible && c.ambar && c.texto.startsWith('⏸ Error de Flow que no conozco · ' + hm(ct.t)), 'K5: título → ' + c.texto.slice(0, 90));
    ok(c.texto.includes('«' + ct.flow + '»'), 'K5: el texto EXACTO de Flow → ' + c.texto);
    ok($('cartel').querySelector('.flow') && $('cartel').querySelector('.largo'), 'K5: el texto de Flow y el motivo, cada uno en su renglón');
    // si la pausa ES un dudoso (clave «mano»), queda la fila del dudoso (no se repite)
    const pr = (await W.chrome.storage.local.get('prog')).prog;
    await W.chrome.storage.local.set({
      prog: { ...pr, 'bf-03-hombre-cama-insomnio': { estado: 'dudoso', fase: 'vid_enviada', error: 'no se vio llegar' } },
      run: { estado: 'pausa', msg: 'Dudoso: B03', vivo: Date.now(), cartel: { corto: 'Dudoso: mirá Flow', largo: 'Dudoso: B03', flow: null, t: hace0(), clave: 'mano', soloPanel: false } },
    });
    await esperar(300);
    const c2 = cartel();
    ok(c2.ambar && c2.texto.includes('Dudoso: B03') && !c2.texto.includes('⏸ Dudoso: mirá Flow'), 'K5: pausa «mano» + dudoso = sólo la fila del dudoso → ' + c2.texto);
  }
  // K6 · BLOQUEO (inusual, CORTO 1): ámbar «⚠ Actividad inusual · <cuenta> · reintento 1/3 a las HH:MM» + texto de Flow; Seguir = «seguir»
  {
    const { $, cartel, ordenes, clic, W } = await abrir('bloqueo');
    const b = W.__PANEL_FALSO.datos.run.bloqueo;
    const c = cartel();
    const hh = W.ColaFlow.hora(new Date(b.ms)).slice(11, 16);
    ok(c.visible && c.ambar && !c.rojo, 'K6: BLOQUEO = ÁMBAR, nunca rojo → ' + JSON.stringify(c));
    ok(c.texto.startsWith('⚠ Actividad inusual · leaaroldan · reintento 1/3 a las ' + hh), 'K6: título → ' + c.texto.slice(0, 90));
    ok(c.texto.includes('«' + b.flow + '»') && c.seguir, 'K6: el texto de Flow + Seguir → ' + c.texto);
    await clic($('cartelSeguir'));
    ok(ordenes().join() === 'seguir', 'K6: Seguir del cartel manda «seguir» (del panel) → ' + ordenes());
    // límite general (T3): «⏳ Límite de uso · <cuenta> · imágenes · reintento 2/3 a las HH:MM»
    await W.chrome.storage.local.set({ run: { ...W.__PANEL_FALSO.datos.run, bloqueo: { ...b, clase: 'limite', clave: 'limite:imagen', tipo: 'imagen', k: 2, flow: 'Has alcanzado tu límite de uso' } } });
    await esperar(300);
    ok(cartel().texto.startsWith('⏳ Límite de uso · leaaroldan · imágenes · reintento 2/3 a las ' + hh), 'K6: límite → ' + cartel().texto.slice(0, 90));
    // la PAUSA final del bloqueo es un run.cartel (gana el cartel de la pausa)
    await W.chrome.storage.local.set({ run: { estado: 'pausa', msg: 'x', vivo: Date.now(), bloqueo: { ...b, fase: 'pausa' }, cartel: { corto: 'Actividad inusual', largo: 'Flow sigue con «…» en leaaroldan tras 3 reintentos y 3 enfriadas', flow: b.flow, t: hace0(), clave: 'inusual', soloPanel: true } } });
    await esperar(300);
    ok(/^⏸ Actividad inusual · \d\d:\d\d/.test(cartel().texto) && !/reintento 1\/3/.test(cartel().texto), 'K6: la pausa final dice «⏸ Actividad inusual» → ' + cartel().texto.slice(0, 90));
    // (0.7.2 T3, revisión T1-T3 #4) la clave en su PAUSA final sin la pausa en el run (otra pausa la pisó y un Seguir la levantó):
    // la fila no promete «Reintento sola» ni una hora (nadie reintenta: espera a Leandro)
    await W.chrome.storage.local.set({ run: { estado: 'corriendo', msg: '', vivo: Date.now(), bloqueo: { ...b, fase: 'pausa' } } });
    await esperar(300);
    const cp = cartel();
    ok(cp.visible && cp.ambar && cp.texto.startsWith('⚠ Actividad inusual · leaaroldan · pausa (espera tu Seguir)') && !/Reintento sola| a las \d\d:\d\d/.test(cp.texto) && /Mirá Flow y tocá Seguir/.test(cp.accion) && cp.seguir,
      'K6: la fila del bloqueo en su pausa final → ' + cp.texto.slice(0, 120) + ' · acción «' + cp.accion + '»');
  }
  // K7 · la fila: «generándose · 37 % · 12 % · 55 %», «en cola de Flow», «reintento 3 de 10 a las HH:MM», «⚠ 5 min en 37 %»
  {
    const { $, W } = await abrir('fila072');
    const es = [...$('lista').querySelectorAll('li .es')].map((e) => e.textContent);
    const r = W.__PANEL_FALSO.datos.prog['bf-03-hombre-cama-insomnio'].reintento;
    ok(es[0] === 'generándose · 37 % · 12 % · 55 %', 'K7: % por tarjeta → ' + es[0]);
    ok(es[1] === 'en cola de Flow', 'K7: Queued → ' + es[1]);
    ok(es[2] === '⏳ fallo pasajero de Flow (no cobra): reintento 3 de 10 a las ' + W.ColaFlow.hora(new Date(r.ms)).slice(11, 16), 'K7: reintento con su hora → ' + es[2]);
    ok(/^generándose · 37 % · ⚠ 5 min en 37 %$/.test(es[3] || ''), 'K7: ⚠ del % quieto → ' + es[3]);
    ok(es[4] === 'pendiente', 'K7: un pendiente sin reintento dice «pendiente» → ' + es[4]);
  }
  // K9 · (0.7.2 T3.5: revisión UI 05-11 portada) la fila de la cuenta «en límite» de un tipo dice hasta cuándo (el vencido no);
  // la de esta pestaña es .actual; el estado en dos renglones (nombre / motivo) con el mismo textContent; «listo 3»; el resumen sin «0 …»
  {
    const { $, W } = await abrir('enlimite072');
    const filas = [...$('cuentas').children];
    const L = W.__PANEL_FALSO.datos.cuentas['leannnroldan@gmail.com'].limite_general.video;
    const hh = W.ColaFlow.cuandoTxt(L.hasta);   // (revisión T4 #5) con su día (cerca de medianoche, «mañana HH:MM»)
    const fl = filas.find((d) => /leannnroldan:/.test(d.textContent)) || { textContent: '' };
    ok(fl.textContent.startsWith('  leannnroldan: ⏳ límite (videos) hasta ' + hh + ' · es-419 · '), 'K9: la cuenta en límite de los videos lo dice primero, con su hora → ' + fl.textContent);
    ok(!/límite \(imágenes\)/.test($('cuentas').textContent), 'K9: el límite VENCIDO (imágenes) no se muestra → ' + $('cuentas').textContent);
    const fa = filas.find((d) => /leaaroldan:/.test(d.textContent)) || {};
    ok(fa.className === 'actual' && /^▸ leaaroldan: es · 46 créditos/.test(fa.textContent || '') && !/límite/.test(fa.textContent || ''), 'K9: la de esta pestaña es .actual y sin límite → ' + fa.className + ' · ' + fa.textContent);
    const es = [...$('lista').querySelectorAll('li .es')].map((e) => e.textContent);
    ok(es[0] === 'listo 3', 'K9: un ítem hecho con 3 clips dice «listo 3» (ESTADOS.hecho fuera del comentario) → ' + es[0]);
    ok($('resumen').textContent === 'Hasta ahora: 1 listos · 9,5 min · 3,2 min/clip', 'K9: resumen sin «0 con error · 0 esperan» y con coma decimal → ' + $('resumen').textContent);
    ok(W.document.body.classList.contains('vivo'), 'K9: con la corrida viva el body lleva .vivo');
    // el estado con motivo: <span.nombre> + <span.sep> + <span.motivo>; textContent igual que antes («Corriendo: …»)
    await W.chrome.storage.local.set({ run: { ...W.__PANEL_FALSO.datos.run, msg: '⏳ leannnroldan en límite de los videos (hasta las ' + hh + '): paso a otra cuenta…' } });
    await esperar(300);
    const e = $('estado');
    ok(e.querySelector('.nombre') && e.querySelector('.nombre').textContent === 'Corriendo' && e.querySelector('.motivo') && /en límite de los videos/.test(e.querySelector('.motivo').textContent), 'K9: estado = nombre + motivo → ' + e.innerHTML.slice(0, 160));
    ok(e.textContent.startsWith('Corriendo: ⏳ leannnroldan en límite') && e.classList.contains('est-corriendo') && e.classList.contains('con-msg'), 'K9: textContent «Corriendo: …» y .est-corriendo.con-msg → ' + e.className + ' · ' + e.textContent.slice(0, 60));
  }
  // K10 · (0.7.2 T4, BRIEF §2.6 y §3 panel.js) la fila de una cuenta con Nano Banana con su límite diario: «🍌 Pro agotado hasta
  // HH:MM» (el vencido no se muestra) · (revisión T4 #5) con dos, la hora de CADA uno, del primero que vuelve al último
  // («🍌 agotados: 2 Lite hasta HH:MM · Pro hasta HH:MM»); a 24 h, «mañana HH:MM» (antes, la hora sola parecía pasada)
  {
    const { $, W } = await abrir('enlimite072');
    const fila = (u) => ([...$('cuentas').children].find((d) => d.textContent.includes(u + ':')) || { textContent: '' }).textContent;
    const ctas = JSON.parse(JSON.stringify(W.__PANEL_FALSO.datos.cuentas));
    const h1 = Date.now() + 3600e3, h2 = Date.now() + 7200e3;
    ctas['leaaroldan@gmail.com'] = { ...(ctas['leaaroldan@gmail.com'] || {}), modelos_limitados: { 'Nano Banana Pro': h1, 'Nano Banana 2.1': Date.now() - 1000 } };
    await W.chrome.storage.local.set({ cuentas: ctas });
    await esperar(300);
    const hh1 = W.ColaFlow.cuandoTxt(h1);
    const f1 = fila('leaaroldan');
    ok(f1.includes('🍌 Pro agotado hasta ' + hh1) && !/2\.1/.test(f1), 'K10: un Nano Banana con su límite diario (el vencido no) → ' + f1);
    ctas['leaaroldan@gmail.com'].modelos_limitados = { 'Nano Banana Pro': h2, 'Nano Banana 2 Lite': h1 };
    await W.chrome.storage.local.set({ cuentas: ctas });
    await esperar(300);
    const f2 = fila('leaaroldan');
    ok(f2.includes('🍌 agotados: 2 Lite hasta ' + hh1 + ' · Pro hasta ' + W.ColaFlow.cuandoTxt(h2)), 'K10: dos Nano Banana → «agotados» y la hora de cada uno, el primero que vuelve primero → ' + f2);
    const h3 = Date.now() + 86400e3 + 60e3;
    ctas['leaaroldan@gmail.com'].modelos_limitados = { 'Nano Banana Pro': h3 };
    await W.chrome.storage.local.set({ cuentas: ctas });
    await esperar(300);
    const f3 = fila('leaaroldan');
    ok(f3.includes('🍌 Pro agotado hasta mañana ' + W.ColaFlow.hora(new Date(h3)).slice(11, 16)), 'K10: a 24 h → «hasta mañana HH:MM» → ' + f3);
    const C = W.ColaFlow;
    ok(C.aLasTxt(Date.now() + 60e3).replace(/^mañana /, '') === 'a las ' + C.hora(new Date(Date.now() + 60e3)).slice(11, 16) && C.aLasTxt(h3) === 'mañana a las ' + C.hora(new Date(h3)).slice(11, 16)
      && C.aLasTxt(h3, true) === 'hasta mañana a las ' + C.hora(new Date(h3)).slice(11, 16) && /^el \d\d\/\d\d a las \d\d:\d\d$/.test(C.aLasTxt(h3 + 86400e3)), 'K10: CF.aLasTxt → ' + [C.aLasTxt(h3), C.aLasTxt(h3, true), C.aLasTxt(h3 + 86400e3)].join(' | '));
  }
  // K11 · (0.7.2 T8, BRIEF §2.9) la fila de la cuenta Ultra (el LP a 0 créditos) lo dice primero: «Ultra · 0 créditos»; sin la
  // marca, nada
  {
    const { $, W } = await abrir('enlimite072');
    const fila = (u) => ([...$('cuentas').children].find((d) => d.textContent.includes(u + ':')) || { textContent: '' }).textContent;
    const ctas = JSON.parse(JSON.stringify(W.__PANEL_FALSO.datos.cuentas));
    ok(!/Ultra/.test($('cuentas').textContent), 'K11: sin la marca no dice Ultra → ' + $('cuentas').textContent);
    ctas['leaaroldan@gmail.com'] = { ...(ctas['leaaroldan@gmail.com'] || {}), ultra: true };
    await W.chrome.storage.local.set({ cuentas: ctas });
    await esperar(300);
    const f1 = fila('leaaroldan');
    ok(/^▸ leaaroldan: Ultra · 0 créditos · es · 46 créditos/.test(f1), 'K11: la Ultra lo dice primero → ' + f1);
    ctas['leaaroldan@gmail.com'].ultra = false;
    await W.chrome.storage.local.set({ cuentas: ctas });
    await esperar(300);
    ok(!/Ultra/.test(fila('leaaroldan')), 'K11: ultra false → sin «Ultra» → ' + fila('leaaroldan'));
  }
  for (const W of abiertas) W.close();
  console.log('VEREDICTO panel', fallas.length ? 'FALLA\n  - ' + fallas.join('\n  - ') : 'OK (' + chequeos + ' chequeos)');
  process.exit(fallas.length ? 1 : 0);
})().catch((e) => { console.log('VEREDICTO panel FALLA (excepción)\n', e && e.stack || e); process.exit(1); });
