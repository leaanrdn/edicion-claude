// (0.7.0) La Flow FALSA en sus dos IDIOMAS, para las maquetas (maqueta_flow_v2.js, maqueta_cortes_v2.js, rev_v2c/arnes_v2c.js).
// Flow muestra la UI según el idioma de la CUENTA (03-11, medido con ?hl=; FLOW-MAPA § 03-11): «es» = los nombres del 26-10 y
// «es-419» = los del 03-11. SIN la variable, cada maqueta arma la página de siempre (es) byte a byte igual y se porta igual.
//   COLA_FLOW_DOM=0311 (o es-419)  → la página es-419 de una cuenta PAGA (con «Lower Priority» y los Veo con 4·6·8 s)
//   COLA_FLOW_DOM=0311-gratis      → además, lo de la cuenta GRATIS: sin «Lower Priority»; los Veo sin duración ni resolución
// Lo que la página es-419 hace distinto (lo MEDIDO el 03-11 y, marcado «SIN VER», lo armado como lo más probable):
//   - nombres: «Botón de configuración» · «Video» · «Agregar a Favoritos» / «Quitar de favoritos» · «Volver a usar la
//     instrucción» · «Agregar ingredientes al cuadro de instrucción» · «Iniciar» (+ «Finalizar») · «Agregar a la instrucción» ·
//     «La generación usará N créditos» · casita «Página principal» · URL /u/0/project/<id> · <html lang="es-419">
//   - el costo vive DENTRO del panel de ajustes (los dos idiomas, 03-11): con el panel cerrado no se ve, y la página no da
//     texto de lo oculto (innerText sin los hijos ocultos, como Chrome)
//   - panel, menús y lista = capas con FONDO (.cdk-overlay-backdrop): un clic en el fondo cierra la de arriba (los menús; si no
//     hay, el panel). Un Escape SINTÉTICO no cierra nada (medido en el menú de la tarjeta) y el botón de ajustes sólo ABRE
//   - radios según el MODELO: Veo 4·6·8 s · Omni además 10 s y 360p/720p (con el ícono «info» detrás). Cambiar el modelo redibuja
//     la duración y la vuelve a 8 s (si la extensión la pusiera ANTES del modelo, se pierde: así se ve el orden). Cada modo
//     recuerda su modelo y volver a Video salta a «Ingredientes» (FLOW-MAPA). La cantidad x1-x4 es una sola
//   - menú «Más opciones» de la tarjeta = el medido (Agregar a Favoritos · Volver a usar la instrucción · Agregar a escena ▸ ·
//     Agregar a la instrucción · Descargar ▸ · Copiar · Mover a la papelera); «Descargar ▸» abre un SUBMENÚ aparte, en cascada
//     (SIN VER: lo que trae ese submenú)
//   - TRAMPAS (tocarlas = falla de la prueba): `flow-batch-info` (su «Descargar» SIN menú baja el lote, «Volver a usar», «Enviar
//     lote a la papelera»), la casita, «Configuración» (≠ «Botón de configuración») y los ítems del menú que la cola no usa
'use strict';
const DOM = String(process.env.COLA_FLOW_DOM || '').trim().toLowerCase();
const NUEVA = ['0311', 'es-419', '0311-gratis'].includes(DOM);
const GRATIS = DOM === '0311-gratis';
if (DOM && !NUEVA) throw new Error('COLA_FLOW_DOM desconocida: «' + DOM + '» (0311 · es-419 · 0311-gratis; vacía = la de siempre)');

const L_NUEVA = {
  nueva: true, gratis: GRATIS, nombre: GRATIS ? 'es-419 (03-11, cuenta gratis)' : 'es-419 (03-11)',
  ajustes: 'Botón de configuración', video: 'Video', favNo: 'Agregar a Favoritos', favSi: 'Quitar de favoritos',
  reutilizar: 'Volver a usar la instrucción', ingrediente: 'Agregar ingredientes al cuadro de instrucción', inicio: 'Iniciar',
  menuAnadir: 'add Agregar a la instrucción', confirmar: 'Agregar a la instrucción', unidad: 'créditos',
  costo: (n) => 'La generación usará ' + n + ' créditos',
  q1080: '1080p Reescalado', q4k: '4K Reescalado',   // (22-11, REAL es-419) el submenú «Descargar ▸»
};
const L_VIEJA = {
  nueva: false, gratis: false, nombre: 'es (26-10)',
  ajustes: 'Activador de ajustes', video: 'Vídeo', favNo: 'Marcar como favorito', favSi: 'Eliminar favorito',
  reutilizar: 'Reutilizar petición', ingrediente: 'Añadir ingredientes a ventana para peticiones', inicio: 'Inicio',
  menuAnadir: 'add Añadir a la petición', confirmar: 'Añadir a petición', unidad: 'puntos',
  costo: (n) => 'La generación consumirá ' + n + ' puntos',
  q1080: '1080p Resolución mejorada', q4k: '4K Resolución mejorada',   // (22-11, REAL es) el submenú «Descargar ▸»
};
const L = { ...(NUEVA ? L_NUEVA : L_VIEJA) };
// (0.7.1 parte B) la Flow MULTICUENTA (rev_v2c/escenarios_cuentas.js) cambia de idioma al navegar (cada cuenta muestra el
// suyo; ?hl=es la pasa a es): L se cambia EN EL LUGAR (todas las maquetas tienen la misma referencia). Sin llamarla, como siempre
function idioma(es419) {
  for (const k of Object.keys(L)) delete L[k];
  Object.assign(L, es419 ? L_NUEVA : L_VIEJA);
}

// la página de la maqueta (la de siempre, en es) → la misma en es-419. Sin la variable, tal cual
function html(s) {
  if (!L.nueva) return s;   // (0.7.1) el idioma de AHORA (idioma()); sin llamarla, el de la variable
  const cambiar = (a, b) => {
    if (!s.includes(a)) throw new Error('variante_flow: la página de la maqueta no trae «' + a.slice(0, 60) + '»');
    s = s.split(a).join(b);
  };
  cambiar('<html><body>', '<html lang="es-419"><body>\n<button aria-label="Página principal" data-trampa="la casita">home</button><button aria-label="Configuración" data-trampa="Configuración (≠ Botón de configuración)">settings</button>');
  cambiar('<button aria-label="Activador de ajustes">tune</button>', '<button aria-label="Botón de configuración">Video · 360p · 4 s crop_9_16 x1</button>');
  cambiar('videocam Vídeo', 'videocam Video');
  cambiar('<div role="radio" g="x" aria-checked="false">x1</div><div role="radio" g="x" aria-checked="false">x3</div>',
    '<div role="radio" g="x" aria-checked="false">x1</div><div role="radio" g="x" aria-checked="false">x2</div><div role="radio" g="x" aria-checked="false">x3</div><div role="radio" g="x" aria-checked="false">x4</div>');
  // el costo, DENTRO del panel (y fuera del compositor)
  cambiar(' <div id="costo">La generación consumirá 0 puntos</div>\n', '');
  cambiar('<button aria-label="Seleccionar familia de modelos">Nano Banana Pro</button>\n</div>',
    '<button aria-label="Seleccionar familia de modelos">Nano Banana Pro</button>\n <div id="costo">La generación usará 0 créditos</div>\n</div>');
  cambiar('<div id="mt" role="menu" hidden></div>', '<div id="mt" role="menu" hidden></div>\n<div id="sub" role="menu" hidden></div>\n<div class="cdk-overlay-backdrop" hidden></div>');
  cambiar('aria-label="Marcar como favorito"', 'aria-label="Agregar a Favoritos"');
  cambiar('</main>', '</main>\n<flow-batch-info><button aria-label="Descargar">download Descargar</button><button aria-label="Volver a usar la instrucción">Volver a usar</button><button aria-label="Enviar lote a la papelera">delete</button></flow-batch-info>');
  cambiar('<button id="inicio">Inicio</button>', '<button id="inicio">Iniciar</button><button id="final">Finalizar</button><button aria-label="Intercambiar el primer y el último marco">swap_horiz</button>');
  cambiar('aria-label="Añadir ingredientes a ventana para peticiones"', 'aria-label="Agregar ingredientes al cuadro de instrucción"');
  return s;
}
const url = (u) => (L.nueva ? u.replace('https://flow.google.com/project/', 'https://flow.google.com/u/0/project/') : u);

// innerText como Chrome: sin el texto de los hijos OCULTOS (sólo es-419: la maqueta vieja devuelve textContent, como siempre)
function textoVisible(el, oculto) {
  let s = '';
  for (const n of el.childNodes) {
    if (n.nodeType === 3) s += n.data;
    else if (n.nodeType === 1 && !oculto(n)) s += textoVisible(n, oculto);
  }
  return s;
}

// capas con fondo + trampas. avisar(texto): la maqueta lo anota; las trampas empiezan con «TRAMPA» (= falla)
// (0.7.1 parte B) una vez por documento (el observador y la trampa); si la página se redibujó (la Flow multicuenta al navegar),
// otra llamada sólo engancha el fondo NUEVO (y cambia a quién se avisa)
function capas(d, avisar) {
  const $ = (s) => d.querySelector(s);
  const abierta = (s) => { const e = $(s); return !!e && !e.hidden; };
  const MENUS = ['#sub', '#mt', '#mm', '#lb'];
  const enganchar = () => {
    const f = $('.cdk-overlay-backdrop');
    if (!f || f.__capa) return;
    f.__capa = true;
    f.addEventListener('click', () => {
      const m = MENUS.filter(abierta);
      if (m.length) m.forEach((s) => { if (s === '#lb') $(s).remove(); else $(s).hidden = true; });
      else if (abierta('#aj')) $('#aj').hidden = true;
      d.__capas.avisar('fondo: cerró ' + (m.length ? m.join(',') : 'el panel'));
    });
  };
  if (d.__capas) { d.__capas.avisar = avisar; enganchar(); return; }
  d.__capas = { avisar };
  const fondo = () => { const f = $('.cdk-overlay-backdrop'); if (!f) return; const x = !['#aj', ...MENUS].some(abierta); if (f.hidden !== x) f.hidden = x; };
  new d.defaultView.MutationObserver(fondo).observe(d.body, { subtree: true, childList: true, attributes: true, attributeFilter: ['hidden'] });
  enganchar();
  d.addEventListener('click', (e) => {
    const t = e.target.closest && e.target.closest('flow-batch-info, [data-trampa]');
    if (t) d.__capas.avisar('TRAMPA: tocó ' + (t.getAttribute('data-trampa') || 'flow-batch-info') + ' («' + String(e.target.textContent || '').trim().slice(0, 40) + '»)');
  }, true);
}

// el panel de ajustes es-419: botón que sólo abre, radios por delegación (los de duración/resolución se redibujan según el
// modelo) y el menú de modelos con su ícono («volume_up Veo 3.1 - Lite», «🍌 Nano Banana 2.1»). o = { d, marcado,
// getModelo, setModelo(nombre), sinLP, sin4s }
// (0.7.1 parte B, la Flow multicuenta) + vid (los modelos de video de ESA cuenta) · gratis (Veo sin duración ni resolución) ·
// toggle (es: el botón abre y CIERRA) · sinIcono (es: los nombres a secas) · alAbrir() (cada clic que abre el panel)
// (0.7.1 parte B, regla 03-11 f) resetea: elegir un Omni vuelve la variante a «Ingredientes» (y la duración a 8 s, como todo
// cambio de modelo) y tocar una RESOLUCIÓN vuelve la duración a 8 s (SIN VER en Flow: el riesgo que el ORDEN de los clics
// tiene que esquivar). alResetear(qué) avisa a la prueba cada vez que pisa algo ya marcado
function ajustes(o) {
  const { d } = o;
  const $ = (s) => d.querySelector(s);
  const GR = o.gratis ?? GRATIS;
  const VID = o.vid || ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', ...(GR || o.sinLP ? [] : ['Veo 3.1 - Lite [Lower Priority]']), 'Omni 1.1 Flash'];
  const IMG = o.img || ['Nano Banana Pro', 'Nano Banana 2 Lite', 'Nano Banana 2.1'];   // (revisión T4 #6) o.img: una cuenta sin alguno
  const icono = (m) => (o.sinIcono ? '' : /^Nano/.test(m) ? '🍌 ' : 'volume_up ') + m;
  const memo = { img: o.getModelo(), vid: 'Veo 3.1 - Fast' };
  const esVideo = () => o.marcado(L.video);
  const durDe = (m) => (!esVideo() ? [] : /^Omni/.test(m) ? ['4 s', '6 s', '8 s', '10 s'] : GR ? [] : o.sin4s && /Lower/.test(m) ? ['6 s', '8 s'] : ['4 s', '6 s', '8 s']);
  const resDe = (m) => (esVideo() && /^Omni/.test(m) ? ['360p info', '720p info'] : []);
  const boton = $('[aria-label="Seleccionar familia de modelos"]');
  function grupo(g, labels, def) {
    d.querySelectorAll(`#aj [role=radio][g=${g}]`).forEach((r) => r.remove());
    for (const l of labels) {
      const r = d.createElement('div');
      r.setAttribute('role', 'radio');
      r.setAttribute('g', g);
      r.setAttribute('aria-checked', String(l === def));
      r.textContent = l;
      boton.before(r);
    }
  }
  const redibujar = () => { const m = o.getModelo(); grupo('p', resDe(m), '720p info'); grupo('d', durDe(m), '8 s'); };
  // vuelve el grupo g al radio que cumple re; avisa sólo si cambió algo que estaba marcado distinto
  function pisar(g, re, que) {
    const rs = [...d.querySelectorAll(`#aj [role=radio][g=${g}]`)];
    const antes = rs.find((x) => x.getAttribute('aria-checked') === 'true');
    if (!rs.some((x) => re.test(x.textContent.trim())) || (antes && re.test(antes.textContent.trim()))) return;
    rs.forEach((x) => x.setAttribute('aria-checked', String(re.test(x.textContent.trim()))));
    if (o.alResetear) o.alResetear(que + ': ' + (antes ? antes.textContent.trim() : '-') + ' → ' + rs.find((x) => re.test(x.textContent.trim())).textContent.trim());
  }
  $('[aria-label="' + L.ajustes + '"]').addEventListener('click', () => {
    const abrir = !o.toggle || $('#aj').hidden;
    $('#aj').hidden = !abrir;
    if (abrir && o.alAbrir) o.alAbrir();
  });
  $('#aj').addEventListener('click', (e) => {
    const r = e.target.closest && e.target.closest('[role=radio]');
    if (!r) return;
    const g = r.getAttribute('g');
    const antes = esVideo();
    d.querySelectorAll(`#aj [role=radio][g=${g}]`).forEach((x) => x.setAttribute('aria-checked', String(x === r)));
    if (o.resetea && g === 'p') pisar('d', /^8 s$/, 'la duración (tocó ' + r.textContent.trim() + ')');
    if (g !== 'm' || esVideo() === antes) return;
    memo[antes ? 'vid' : 'img'] = o.getModelo();
    o.setModelo(memo[esVideo() ? 'vid' : 'img']);
    if (esVideo()) d.querySelectorAll('#aj [role=radio][g=f]').forEach((x) => x.setAttribute('aria-checked', String(/Ingredientes$/.test(x.textContent))));
    redibujar();
  });
  boton.addEventListener('click', () => {
    const ops = esVideo() ? VID : IMG;
    $('#mm').innerHTML = ops.map((m) => `<div role="menuitem" data-m="${m}">${icono(m)}</div>`).join('');
    $('#mm').querySelectorAll('[role=menuitem]').forEach((x) => x.addEventListener('click', () => {
      const dAntes = (d.querySelector('#aj [role=radio][g=d][aria-checked=true]') || {}).textContent;
      o.setModelo(x.getAttribute('data-m'));
      $('#mm').hidden = true;
      redibujar();
      if (o.resetea && /^Omni/.test(x.getAttribute('data-m'))) {
        pisar('f', /Ingredientes$/, 'la variante (eligió ' + x.getAttribute('data-m') + ')');
        if (dAntes && dAntes.trim() !== '8 s' && o.alResetear) o.alResetear('la duración (eligió ' + x.getAttribute('data-m') + '): ' + dAntes.trim() + ' → 8 s');
      }
    }));
    $('#mm').hidden = false;
  });
  redibujar();
}

// el menú «Más opciones» de la tarjeta es-419 en #mt; «Descargar ▸» abre #sub (en cascada, el menú sigue abierto) con
// `calidades`; al elegir una se cierran los dos y alElegir(texto). anadir() = «Agregar a la instrucción» (sólo imágenes),
// fav() = «Agregar a Favoritos». Lo demás es TRAMPA (la cola no lo usa nunca)
// (05-11, prueba REAL lang es, video 360p) una calidad que empieza con «!» = DESHABILITADA (gris), como la «720p Resolución
// mejorada» de la cuenta gratis, con su botón «Actualizar» (el plan) = TRAMPA. Pulsarla no hace nada: no baja (como la real)
const calidadHtml = (q) => (String(q).startsWith('!')
  ? `<div role="menuitem" aria-disabled="true" data-gris="1">${q.slice(1)}<button data-trampa="«Actualizar» (el plan, en la descarga)">Actualizar</button></div>`
  : `<div role="menuitem">${q}</div>`);
// (22-11, REAL es y es-419, Veo 3.1 - Lite [Lower Priority] 8 s) lo que trae «Descargar ▸» de un VIDEO hoy: la 1080p gratis
// (Flow la reescala al pedirla) y la 4K que cobra. cobra1080 = la de Omni 1.2 Flash 12 s («1080p Reescalado · 2 créditos»)
const calidadesVideo = (o = {}) => ['270p GIF animado', '720p Tamaño original', L.q1080 + (o.cobra1080 ? ' · ' + o.cobra1080 + ' ' + L.unidad : ''), L.q4k + ' · 50 ' + L.unidad];
function menuTarjeta(d, o) {
  const $ = (s) => d.querySelector(s);
  const mt = $('#mt');
  const sub = $('#sub');
  mt.innerHTML = '<div role="menuitem" id="fv">favorite_border Agregar a Favoritos</div>'
    + '<div role="menuitem" data-trampa="«Volver a usar la instrucción» del menú">replay Volver a usar la instrucción</div>'
    + '<div role="menuitem" data-trampa="«Agregar a escena»">movie Agregar a escena chevron_right</div>'
    + (o.img ? '<div role="menuitem" id="an">add Agregar a la instrucción</div>' : '')
    + '<div role="menuitem" id="de">download Descargar chevron_right</div>'
    + '<div role="menuitem" data-trampa="«Copiar»">content_copy Copiar</div>'
    + '<div role="menuitem" data-trampa="«Mover a la papelera»">delete Mover a la papelera</div>';
  sub.hidden = true;
  mt.hidden = false;
  $('#fv').addEventListener('click', () => { o.fav(); mt.hidden = true; });
  if (o.img) $('#an').addEventListener('click', () => { o.anadir(); mt.hidden = true; });
  $('#de').addEventListener('click', () => {
    sub.innerHTML = o.calidades.map(calidadHtml).join('');
    sub.hidden = false;
    sub.querySelectorAll('[role=menuitem]').forEach((q) => q.addEventListener('click', () => { if (q.hasAttribute('data-gris')) return; sub.hidden = true; mt.hidden = true; o.alElegir(q.textContent); }));
  });
}

// (0.7.1 parte B) lo que CUESTA cada modelo en la Flow falsa (brief parte B, medido 03-11): Omni 1.1 Flash 360p 4·5·6·7 y 720p
// 7·10·12·15 por 4·6·8·10 s; Veo 3.1 Lite 10 · Fast 20 · Quality 100 (sin radios de duración ni resolución en la gratis); las
// imágenes 0. La cantidad (x1-x4) NO multiplica (SIN VER). o = { imagen, lp, lite, fast }: lo que una prueba quiera cambiar
const OMNI = { '360p': { 4: 4, 6: 5, 8: 6, 10: 7 }, '720p': { 4: 7, 6: 10, 8: 12, 10: 15 } };
function costoDe(m, res, dur, o = {}) {
  m = String(m || '');
  if (/^Nano/.test(m)) return o.imagen ?? 0;
  if (/Lower Priority/.test(m)) return o.lp ?? 0;
  if (/^Omni/.test(m)) { const t = OMNI[/360/.test(String(res)) ? '360p' : '720p']; return t[parseInt(dur, 10)] ?? t[8]; }
  if (/Quality/.test(m)) return o.quality ?? 100;
  if (/Fast/.test(m)) return o.fast ?? 20;
  if (/Lite/.test(m)) return o.lite ?? 10;
  return 0;
}
// los radios marcados del panel de ajustes (para costoDe): { res: '360p'|'720p'|null, dur: '8 s'|null }
function marcados(d) {
  const de = (g) => { const r = d.querySelector(`[role=radio][g=${g}][aria-checked=true]`); return r ? r.textContent.trim() : null; };
  return { res: de('p'), dur: de('d') };
}

// (0.7.1 parte B) la CUENTA de la página. El botón «Cuenta de Google: <nombre> (<email>)» sólo se LEE (su aria-label: tocarlo =
// TRAMPA, abre el selector de cuentas de Google). El panel de la cuenta lo abre un div[role=button] «Información de la cuenta»
// (medido 03-11; .click() por JS) y trae: el saldo («N puntos de Google Flow» / «N créditos de Google Flow»), la renovación
// (es «… a diario a las 20:42» · es-419 «… todos los días a la(s) 8:42 p.m.») y lo que la extensión NUNCA toca (TRAMPAS:
// Actualizar · Gestionar suscripción · Cambiar de cuenta · Cerrar sesión en todas las cuentas). Se cierra SÓLO con «Cerrar el
// panel de la cuenta». o = { email, nombre, saldo (número o función), renueva 'HH:MM' (24 h), es419 (por defecto el idioma
// de la página: L.nueva), sinPanel (no hay «Información de la cuenta»), sinTexto (el panel abre sin saldo), avisar(texto) }.
// Devuelve { abierto(), aperturas(), cierres() } para las pruebas
function cuenta(d, o) {
  const es419 = o.es419 ?? L.nueva;   // (el idioma de AHORA: la Flow multicuenta lo cambia al navegar)
  const saldo = () => (typeof o.saldo === 'function' ? o.saldo() : o.saldo);
  const dos = (n) => String(n).padStart(2, '0');
  const renueva = () => {
    const [h, m] = String(o.renueva || '20:42').split(':').map(Number);
    return es419 ? 'Los créditos se actualizan todos los días a la(s) ' + (h % 12 || 12) + ':' + dos(m) + ' ' + (h < 12 ? 'a.m.' : 'p.m.')
      : 'Los puntos se actualizan a diario a las ' + dos(h) + ':' + dos(m);
  };
  const avisar = o.avisar || (() => {});
  const cont = { aperturas: 0, cierres: 0 };
  for (const x of [...d.querySelectorAll('#barra-cuenta, #panel-cuenta')]) x.remove();   // (otra vez: la página redibujada)
  const barra = d.createElement('div');
  barra.id = 'barra-cuenta';
  barra.innerHTML = `<button aria-label="Cuenta de Google: ${o.nombre || 'Leandro'} (${o.email})" data-trampa-cuenta="«Cuenta de Google» (el selector de cuentas de Google)">${String(o.nombre || 'L')[0]}</button>`
    + (o.sinPanel ? '' : '<div role="button" tabindex="0" aria-label="Información de la cuenta">●</div>');
  d.body.prepend(barra);
  const panel = d.createElement('div');
  panel.setAttribute('role', 'dialog');
  panel.id = 'panel-cuenta';
  panel.hidden = true;
  d.body.appendChild(panel);
  const pintar = () => {
    const u = es419 ? 'créditos' : 'puntos';
    panel.innerHTML = `<div class="email">${o.email}</div>`
      + (o.sinTexto ? '' : `<div class="saldo">${saldo()} ${u} de Google Flow</div><div class="renueva">${renueva()}</div>`)
      + '<button data-trampa-cuenta="«Actualizar» (el plan)">Actualizar</button>'
      + `<button data-trampa-cuenta="«Gestionar suscripción»">${es419 ? 'Administrar suscripción' : 'Gestionar suscripción'}</button>`
      + '<button data-trampa-cuenta="«Cambiar de cuenta»">Cambiar de cuenta</button>'
      + '<button data-trampa-cuenta="«Cerrar sesión en todas las cuentas»">Cerrar sesión en todas las cuentas</button>'
      + '<button aria-label="Cerrar el panel de la cuenta">close</button>';
    panel.querySelector('[aria-label="Cerrar el panel de la cuenta"]').addEventListener('click', () => { panel.hidden = true; cont.cierres++; });
  };
  const abrir = barra.querySelector('[aria-label="Información de la cuenta"]');
  if (abrir) abrir.addEventListener('click', () => { pintar(); panel.hidden = false; cont.aperturas++; });
  const ya = !!d.__avisarCuenta;
  d.__avisarCuenta = avisar;
  if (!ya) d.addEventListener('click', (e) => {
    const t = e.target.closest && e.target.closest('[data-trampa-cuenta]');
    if (t) d.__avisarCuenta('TRAMPA: tocó ' + t.getAttribute('data-trampa-cuenta') + ' («' + String(e.target.textContent || '').trim().slice(0, 40) + '»)');
  }, true);
  return { abierto: () => !panel.hidden, aperturas: () => cont.aperturas, cierres: () => cont.cierres, panel };
}

module.exports = { DOM, NUEVA, GRATIS, L, idioma, html, url, textoVisible, capas, ajustes, menuTarjeta, calidadHtml, calidadesVideo, costoDe, marcados, cuenta };
