// flow_rapido.js — generar en Google Flow con Claude in Chrome a RITMO (29-11, Leandro): cada minuto 1 tanda de ≤4 videos
// lanzada, generada y BAJADA + aparte 1 tanda de ≤3 imágenes; la tanda siguiente sale recién con la anterior BAJADA (29-11 ~02:00).
// Especificación: scripts/flow/FLOW-RAPIDO.md (52 sesiones).
//
// Se inyecta en la pestaña de Flow con UNA llamada de javascript_tool (servido por `flow_rapido.py servir`):
//   for (const f of ['extension-v2/comun.js','flow_rapido.js']) eval(await (await fetch('http://127.0.0.1:8767/'+f)).text());
//   (o tras un F5, sin servidor: eval(localStorage.FR_code))
//
// Qué hace sola (tick cada 3 s, setInterval): atribuye cada tarjeta nueva a su id (foto de tarjetas antes del envío + texto
// del prompt; nunca por orden ni por título: medido 29-11, dos clips del mismo prompt salieron con el MISMO título), detecta
// terminado/error, reintenta (actividad inusual en tarjeta, «No se pudo generar el audio») con el botón ↻ de la tarjeta, da por
// perdida la que pasa 5 min y la reenvía, y BAJA cada clip apenas termina: «Más opciones» → «Descargar» → «720p Tamaño original»
// con el archivo ya llamado `<id>.mp4` (parche de HTMLAnchorElement.prototype.click: Flow baja con `<a download>.click()`
// sobre un blob; MEDIDO 29-11: cae en Downloads como `<id>.mp4`). ≥ 2 s entre bajadas.
// Qué NO puede (MEDIDO 29-11): ENVIAR. Flow ignora el clic por JS en «Iniciar generación» (.click(), secuencia pointer*/mouse*)
// y el Enter sintético en la caja (también Ctrl/Meta+Enter). Sí envía el Enter REAL del computer tool con la caja enfocada.
// → FR.armar() deja el prompt, las menciones y los ajustes listos y la caja con el FOCO; Claude aprieta `key Return`.
//   Si no hay nada para armar, armar() VACÍA la caja y le saca el foco: ese Enter no manda nada.
// El estado vive en localStorage (FR_estado): sobrevive un F5. Freno total SÓLO con desafío/captcha o costo ≠ 0.
(function (G) {
  'use strict';
  const VERSION = 'fr-1.0 (29-11)';
  const L = {};   // lo PURO (probado con node: scripts/verificar/test_flow_rapido.py)

  // ------------------------------------------------------------------ constantes (FLOW-RAPIDO.md § 1 y § 3)
  L.CFG = {
    tanda: 3,                 // prompts por tanda (imagen; y video si no hay tanda_video)
    tanda_video: 4,           // 29-11 Leandro «que ese sea el estándar»: 4 videos DISTINTOS por minuto (medido 3,2 clips/min)
    ventana_ms: 60000,        // una tanda por tipo cada 60 s
    // (29-11 ~02:00 Leandro, pisa «2 tandas superpuestas / 8 en vuelo»): la tanda siguiente sale recién con la anterior BAJADA
    // (imagen sin bajar: terminada en Flow) → L.puedeEnviar; sin tope de vuelo propio (en vuelo ≤ la tanda)
    perdida_ms: 5 * 60000,    // tarjeta sin terminar a los 5 min (99 % trabado) = perdida → se reenvía
    sin_tarjeta_ms: 45000,    // envío que no mostró tarjeta en 45 s = no salió → se reenvía
    confirmar_ms: 5000,       // armar() espera hasta 5 s que el envío anterior muestre su tarjeta
    entre_bajadas_ms: 2000,
    bajada_espera_ms: 30000,  // el <a download> de una IMAGEN tiene que llegar en 30 s
    bajada_1080_espera_ms: 270000,   // la 1080p: Flow reescala antes de bajar (~42-60 s medido 22-11; Cola Flow timeout_descarga_mejorada_s)
    sin_tarjeta_bajar: 5,     // (29-11 tarde) «listo» cuya tarjeta no está dibujada 5 ticks seguidos (~15 s, la grilla arriba cada
                              // tick) → SIN BAJAR (queda en Flow; FR.rebajar). Nunca se recorre la grilla (23-11 02:09 = inusual)
    reintentos: 1,            // inusual / audio / genérico: UNA vez y si vuelve, ERROR
    reenvios: 2,              // perdida / no salió: hasta 2 reenvíos
    tick_ms: 3000,
    modelo_video: 'Veo 3.1 - Lite [Lower Priority]',   // el ÚNICO de 0 créditos (Cola Flow CF.MODELO_VIDEO)
    modelo_imagen: 'Nano Banana 2.1',   // 29-11 Leandro: ESTÁNDAR de imagen (pisa Nano Banana Pro); cambia si él lo dice
    calidad_imagen: 'Medio',            // 29-11: «medium» = «Nivel de pensamiento» «Medio» de Nano Banana 2.1 (MEDIDO en vivo: radios
                                        // «Bajo» · «Medio» · «Alto», default Alto; Pro y 2 Lite no lo tienen) → calidad() en ajustar
  };

  L.norm = (s) => String(s == null ? '' : s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9ñ]+/g, ' ').trim();

  // la «huella» de texto de un prompt para reconocer su tarjeta mientras se genera (Flow muestra el prompt en la tarjeta y en su
  // aria-label hasta que le pone título): hasta 40 caracteres normalizados del 1.er tramo de TEXTO del prompt sin menciones (con ≥ 12;
  // si no, el tramo siguiente). (MEDIDO 29-11, frp-i2: con la huella «…woman from holding…» —la mención sacada del medio— la tarjeta
  // no calzaba, porque la tarjeta muestra «…woman from MAY1437 M1N holding…»: la huella no puede cruzar una mención)
  L.huellaPrompt = (prompt) => {
    const tramos = String(prompt || '').split(/@\[[^\]]*\]/).map((s) => L.norm(s)).filter(Boolean);
    return (tramos.find((s) => s.length >= 12) || tramos[0] || '').slice(0, 40);
  };

  // ítem de la cola → normalizado. Campos: id, tipo imagen|video, prompt, menciones [nombres] (además de las @[nombre] del
  // prompt), modo Fotogramas|Ingredientes (video), inicio (nombre de la imagen de inicio, Fotogramas), destino, dur ('4 s'|'6 s'|
  // '8 s'), modelo, bajar (imagen: por defecto queda en Flow)
  L.normItem = (o) => {
    const tipo = /^im/i.test(o.tipo || '') ? 'imagen' : 'video';
    const it = {
      id: String(o.id || '').trim(), tipo, prompt: String(o.prompt || ''),
      menciones: Array.isArray(o.menciones) ? o.menciones.map(String) : [],
      modo: tipo === 'video' ? (/^ing/i.test(o.modo || '') ? 'Ingredientes' : 'Fotogramas') : null,
      inicio: o.inicio ? String(o.inicio) : null, destino: o.destino || null,
      dur: tipo === 'video' ? (String(o.dur || '8').replace(/\s*s$/, '') + ' s') : null,
      modelo: o.modelo || (tipo === 'video' ? L.CFG.modelo_video : L.CFG.modelo_imagen),
      calidad: tipo === 'imagen' ? (o.calidad || L.CFG.calidad_imagen || null) : null,
      bajar: tipo === 'video' ? o.bajar !== false : o.bajar === true,
      st: 'pendiente', intentos: 0, reenvios: 0, hist: [],
    };
    if (!it.id || !/^[\w.\-]+$/.test(it.id)) throw new Error('id inválido (letras, números, . _ -): ' + JSON.stringify(o.id));
    if (!it.prompt.trim()) throw new Error('prompt vacío: ' + it.id);
    if (tipo === 'video' && it.modelo !== L.CFG.modelo_video) throw new Error(it.id + ': el modelo de video es fijo, ' + L.CFG.modelo_video);
    return it;
  };

  L.EN_VUELO = ['armado', 'enviado', 'generando', 'reintento'];
  L.enVuelo = (st, tipo) => st.cola.filter((i) => i.tipo === tipo && L.EN_VUELO.includes(i.st)).length;

  // TANDA (29-11, 2.º cambio de Leandro: la tanda siguiente sale apenas la anterior TERMINA DE GENERARSE; la bajada 1080p corre en
  // paralelo; pisa el «esperar la bajada» de ~02:00): st.tandas[tipo] = {t0, ids} la tanda en curso de cada tipo. Se llena hasta
  // tanda_video/tanda envíos dentro de ventana_ms desde el 1.º; la siguiente sale con la ventana vencida Y cada ítem de la anterior
  // GENERADO (listo / bajado / hecho; error / salteado / dudoso no traban: esperan la mano de Claude). Se anota al ARMAR.
  L.TERMINADO = ['listo', 'bajado', 'hecho', 'error', 'salteado', 'dudoso', 'sin_bajar'];
  L.tamTanda = (tipo, cfg) => (tipo === 'video' && cfg.tanda_video ? cfg.tanda_video : cfg.tanda);
  const abierta = (t, tipo, ahora, cfg) => !!t && t.ids.length < L.tamTanda(tipo, cfg) && ahora - t.t0 < cfg.ventana_ms;
  L.anotarEnTanda = (st, it, ahora, cfg) => {
    cfg = cfg || L.CFG;
    st.tandas = st.tandas || {};
    const t = st.tandas[it.tipo];
    if (t && t.ids.includes(it.id)) return t;   // reenvío: ya es de esta tanda
    if (abierta(t, it.tipo, ahora, cfg)) { t.ids.push(it.id); return t; }
    st.tandas[it.tipo] = { t0: ahora, ids: [it.id] };
    return st.tandas[it.tipo];
  };
  // CADENCIA: ¿sale otro envío de este tipo ahora? → {sale, item} | {sale: false, motivo[, espera]}
  L.puedeEnviar = (st, tipo, ahora, cfg) => {
    cfg = cfg || L.CFG;
    if (st.freno) return { sale: false, motivo: 'FRENO: ' + st.freno };
    const t = (st.tandas || {})[tipo];
    // el reenvío (perdida / sin tarjeta / reintentar) de un ítem de la tanda en curso: sale ya, ocupa su propio lugar
    const re = t && st.cola.find((i) => i.tipo === tipo && i.st === 'pendiente' && t.ids.includes(i.id));
    if (re) return { sale: true, item: re };
    const sig = st.cola.find((i) => i.tipo === tipo && i.st === 'pendiente');
    if (!sig) return { sale: false, motivo: 'no quedan ' + tipo + 's pendientes' };
    if (!t || abierta(t, tipo, ahora, cfg)) return { sale: true, item: sig };
    if (ahora - t.t0 < cfg.ventana_ms) {
      const espera = Math.ceil((cfg.ventana_ms - (ahora - t.t0)) / 1000);
      return { sale: false, motivo: 'tanda de ' + tipo + ' completa, la próxima en ' + espera + ' s', espera };
    }
    const falta = t.ids.filter((id) => { const i = st.cola.find((x) => x.id === id); return i && !L.TERMINADO.includes(i.st); });
    if (falta.length) return { sale: false, motivo: 'tanda anterior de ' + tipo + ' sin terminar de generar: ' + falta.join(', ') };
    return { sale: true, item: sig };
  };

  // RENGLÓN DE BAJADA (29-11, Leandro: BAJADA ESTÁNDAR = 1080p, nunca 4K; pisa la 720p del 26-11) entre los textos del submenú
  // «Descargar» → {i} | {error[, costo]}. VIDEO = el renglón que EMPIEZA con «1080p» (es «1080p Resolución mejorada», es-419 «1080p
  // Reescalado»; el 4K también dice «Reescalado» y cobra: nunca). Si la 1080p muestra un costo ≠ 0 → no se baja (aviso). IMAGEN =
  // «Tamaño original» o 1K, nunca lo que cobra.
  L.renglonBajada = (textos, tipo) => {
    const ts = (textos || []).map((t) => String(t || '').replace(/\s+/g, ' ').trim());
    const costo = (t) => { const m = t.match(/(\d+)\s*(cr[ée]ditos?|puntos?)/i); return m ? Number(m[1]) : 0; };
    if (tipo === 'video') {
      const i = ts.findIndex((t) => /^1080p\b/i.test(t));
      if (i < 0) return { error: 'sin el renglón 1080p (' + ts.map((t) => t.slice(0, 20)).join('/') + ')' };
      if (costo(ts[i])) return { error: 'la 1080p cobra («' + ts[i] + '»): no la bajo', costo: costo(ts[i]) };
      return { i };
    }
    let i = ts.findIndex((t) => /tama[nñ]o original/i.test(t) && !costo(t));
    if (i < 0) i = ts.findIndex((t) => /\b1K\b/.test(t) && !costo(t));
    return i < 0 ? { error: 'sin el renglón tamaño original/1K (' + ts.map((t) => t.slice(0, 20)).join('/') + ')' } : { i };
  };

  // QUÉ SE BAJA AHORA (29-11 tarde; IMPREVISTOS 22/23-11: la grilla es virtual, ~7 tarjetas dibujadas) entre los «listo», con
  // tiene(it) = ¿su tarjeta está dibujada? → el 1.º CON tarjeta (uno sin tarjeta ya no frena a los demás: antes `find` tomaba el
  // 1.º «listo» y, sin su nodo, cortaba las bajadas del tick) · cada «listo» sin tarjeta suma it.sin_tarjeta (con tarjeta vuelve
  // a 0) y a los cfg.sin_tarjeta_bajar → st 'sin_bajar' (⚠; queda en Flow, FR.rebajar lo reintenta; nunca se regenera). Llamar
  // UNA vez por tick (cuenta ticks). → {item | null, sinBajar: [ids que pasaron a sin_bajar]}
  L.elegirBajada = (cola, tiene, cfg) => {
    cfg = cfg || L.CFG;
    let elegido = null;
    const sinBajar = [];
    for (const it of cola.filter((i) => i.st === 'listo')) {
      if (tiene(it)) { it.sin_tarjeta = 0; if (!elegido) elegido = it; continue; }
      it.sin_tarjeta = (it.sin_tarjeta || 0) + 1;
      if (it.sin_tarjeta >= cfg.sin_tarjeta_bajar) {
        it.st = 'sin_bajar';
        it.error = 'su tarjeta no está dibujada en la grilla: queda en Flow SIN BAJAR (FR.rebajar)';
        sinBajar.push(it.id);
      }
    }
    return { item: elegido, sinBajar };
  };

  // ATRIBUCIÓN: la tarjeta de un envío = una que NO estaba en la foto de antes, sin dueño, cuyo texto trae la huella del prompt.
  // tarjetas = [{k (clave estable de la tarjeta en esta página), texto, duenio}] en el orden de la grilla (las nuevas arriba).
  // → la k elegida | null (ninguna) | 'AMBIGUA' (>1 y ningún criterio desempata: nunca se elige por orden)
  L.atribuir = (antes, tarjetas, huella, copias) => {
    const prev = new Set(antes || []);
    const c = tarjetas.filter((t) => !prev.has(t.k) && !t.duenio && L.norm(t.texto).includes(huella));
    if (!c.length) return null;
    if (c.length <= (copias || 1)) return c[0].k;
    return 'AMBIGUA';
  };

  // ERRORES por tarjeta (FLOW-RAPIDO § 3) → {clase, accion} | null. accion: reintentar (↻ de la tarjeta, una vez) · error (seguir)
  L.clasificar = (texto) => {
    const t = L.norm(texto);
    if (/actividad inusual|unusual activity/.test(t)) return { clase: 'inusual', accion: 'reintentar' };
    if (/no se pudo generar el audio|audio generation|no se ha podido generar el audio/.test(t)) return { clase: 'audio', accion: 'reintentar' };
    if (/menores|minor/.test(t)) return { clase: 'politica-menores', accion: 'error' };
    if (/terceros|third.party|proveedores de contenido/.test(t)) return { clase: 'politica-terceros', accion: 'error' };
    if (/danino|harmful|politica|policy|infring|no cumple/.test(t)) return { clase: 'politica', accion: 'error' };
    if (/no se pudo|no se ha podido|error|fallo|failed/.test(t)) return { clase: 'generico', accion: 'reintentar' };
    return null;
  };

  // FRENO DE CUENTA (lo único que frena todo): desafío / captcha en la página o costo ≠ 0 en los ajustes
  L.frenoPagina = (textoPagina, hayRecaptchaVisible) => {
    if (hayRecaptchaVisible) return 'captcha/desafío visible';
    const t = L.norm(textoPagina);
    if (/captcha|no soy un robot|not a robot|verifica que eres|confirma que eres|unusual traffic|trafico inusual/.test(t)) return 'desafío/captcha en la página';
    return null;
  };
  L.costo = (textoAjustes) => {   // «La generación usará 0 créditos» (es-419) · «consumirá 0 puntos» (es) → número | null
    const m = String(textoAjustes || '').match(/(?:usar[áa]|consumir[áa])\s+([\d.,]+)\s+(?:cr[ée]ditos|puntos)/i);
    return m ? Number(m[1].replace(/[.,]/g, '')) : null;
  };

  // el reloj de cada ítem tras un tick → la acción a tomar (pura, para la cadencia de errores y pérdidas)
  L.vencido = (it, ahora, cfg) => {
    cfg = cfg || L.CFG;
    if (it.st === 'enviado' && !it.k && ahora - it.t_envio > cfg.sin_tarjeta_ms) return it.reenvios < cfg.reenvios ? 'reenviar' : 'error';
    if (['generando', 'reintento'].includes(it.st) && ahora - (it.t_reintento || it.t_envio) > cfg.perdida_ms) return it.reenvios < cfg.reenvios ? 'reenviar' : 'error';
    return null;
  };

  // UNA línea para Claude (pocos tokens)
  L.resumen = (st, ahora) => {
    const c = (f) => st.cola.filter(f).length;
    const n = (s) => c((i) => i.st === s);
    const bajados = st.cola.filter((i) => i.t_bajado).map((i) => i.t_bajado).sort((a, b) => a - b);
    const t0 = Math.min(...st.cola.filter((i) => i.t_envio).map((i) => i.t_envio_1 || i.t_envio), ahora);
    const min = (ahora - t0) / 60000;
    const ritmo = bajados.length && min > 0.2 ? (bajados.length / min).toFixed(2) : '0';
    const err = st.cola.filter((i) => i.st === 'error').map((i) => i.id + ':' + (i.error || '?')).slice(0, 4);
    const falta = c((i) => i.st === 'pendiente');
    const pv = L.puedeEnviar(st, 'video', ahora);
    const pi = L.puedeEnviar(st, 'imagen', ahora);
    return [st.freno ? '⛔ FRENO ' + st.freno + ' ·' : '',
      'env ' + c((i) => !!i.t_envio) + '/' + st.cola.length, 'gen ' + c((i) => L.EN_VUELO.includes(i.st)),
      'listo ' + n('listo'), 'bajados ' + n('bajado'), 'en Flow ' + n('hecho'),
      n('sin_bajar') ? '⚠ sin bajar ' + n('sin_bajar') + ' [' + st.cola.filter((i) => i.st === 'sin_bajar').map((i) => i.id).slice(0, 4).join(', ') + '] → FR.rebajar(id)' : '', 'err ' + n('error') + (err.length ? ' [' + err.join(', ') + ']' : ''),
      'dudosos ' + n('dudoso'), 'faltan ' + falta, ritmo + ' clips/min',
      'próx: video ' + (pv.sale ? 'YA' : pv.motivo) + ' · imagen ' + (pi.sale ? 'YA' : pi.motivo)].filter(Boolean).join(' · ');
  };

  // las menciones en orden (reusa Cola Flow: CF.mencionesDelPrompt, comun.js) → [{t} | {m}]
  L.segmentos = (CF, prompt, menciones) => {
    if (CF && CF.mencionesDelPrompt) return CF.mencionesDelPrompt(prompt, menciones || []).segs;
    // sin comun.js: «@[nombre]» en su lugar y las menciones no citadas al principio (misma regla)
    const segs = [];
    const re = /@\[([^\]\n]{1,160})\]/g;
    let ult = 0; let m; const cit = [];
    while ((m = re.exec(prompt))) { segs.push({ t: prompt.slice(ult, m.index) }, { m: m[1].trim() }); cit.push(L.norm(m[1])); ult = m.index + m[0].length; }
    segs.push({ t: prompt.slice(ult) });
    return (menciones || []).filter((n) => !cit.includes(L.norm(n))).map((n) => ({ m: n })).concat(segs).filter((s) => s.m || s.t);
  };

  if (typeof module !== 'undefined' && module.exports && typeof document === 'undefined') { module.exports = L; return; }

  // ================================================================== lado PÁGINA
  const CF = G.ColaFlow || null;
  const S = (ms) => new Promise((r) => setTimeout(r, ms));
  const LS = 'FR_estado';
  const qsa = (s, r) => [...(r || document).querySelectorAll(s)];
  const vis = (e) => !!e && e.getBoundingClientRect().width > 0;
  const btn = (l) => document.querySelector('button[aria-label="' + l + '"]');
  const txt = (e) => (e ? (e.innerText || e.textContent || '') : '');
  const caja = () => document.querySelector('.ProseMirror');

  if (G.FR && G.FR.parar) G.FR.parar();   // reinyección: el timer viejo se corta
  let st = (() => { try { return JSON.parse(localStorage.getItem(LS)) || null; } catch (e) { return null; } })()
    || { cola: [], envios: [], log: [], freno: null, armado: null };
  const guardar = () => { try { localStorage.setItem(LS, JSON.stringify(st)); } catch (e) { /* lleno: sigue en memoria */ } };
  const log = (s) => { st.log.push(new Date().toTimeString().slice(0, 8) + ' ' + s); if (st.log.length > 200) st.log.splice(0, st.log.length - 200); };
  const item = (id) => st.cola.find((i) => i.id === id);

  // ------------------------------------------------------------------ tarjetas
  const tarjetas = () => qsa('flow-grid-tile-container');
  const esImagen = (t) => !!t.querySelector('img[data-media-id]');
  // clave ESTABLE de una tarjeta terminada: data-media-id (imagen) o el src de la miniatura sin query (video). En curso: ninguna
  const claveTerminada = (t) => {
    const i = t.querySelector('img[data-media-id]');
    if (i) return 'm:' + i.dataset.mediaId;
    const p = t.querySelector('img[src*="/asb/"], video[poster]');
    return p ? 'p:' + String(p.src || p.poster).split(/[?#]/)[0].slice(-60) : null;
  };
  const enCurso = (t) => /\b\d{1,3}\s*%/.test(txt(t)) || (!t.querySelector('img') && !L.clasificar(txt(t)));
  const textoTarjeta = (t) => (t.getAttribute('aria-label') || '') + ' ' + txt(t);
  let NODOS = new WeakSet();   // la foto de antes del envío (nodos)
  const tarjetaDe = (it) => {
    const ts = tarjetas();
    let t = ts.find((x) => x.getAttribute('data-fr') === it.id);
    if (t) return t;
    if (it.k) t = ts.find((x) => claveTerminada(x) === it.k);   // tras un F5: por su clave estable
    if (t) { t.setAttribute('data-fr', it.id); return t; }
    return null;
  };

  function arriba() {   // el contenedor que scrollea la grilla, al principio (las tarjetas nuevas están arriba)
    let e = document.querySelector('flow-grid-tile-container');
    while (e && e !== document.body) { const s = getComputedStyle(e); if (/auto|scroll/.test(s.overflowY) && e.scrollHeight > e.clientHeight) { if (e.scrollTop > 0) e.scrollTop = 0; return; } e = e.parentElement; }
  }

  // ------------------------------------------------------------------ freno de cuenta
  function mirarFreno() {
    const rc = qsa('iframe[src*="recaptcha"], iframe[title*="recaptcha" i]').some((f) => vis(f) && f.getBoundingClientRect().height > 100);
    const f = L.frenoPagina(document.body ? document.body.innerText.slice(0, 20000) : '', rc);
    if (f && !st.freno) { st.freno = f + ' ' + new Date().toTimeString().slice(0, 8); log('⛔ FRENO ' + st.freno); guardar(); }
    return st.freno;
  }

  // ------------------------------------------------------------------ ajustes (modo, modelo, duración, 9:16, x1) + costo
  const radio = (t) => qsa('button[role=radio]').find((b) => txt(b).replace(/\s+/g, ' ').trim().endsWith(t));
  const ajustesAbiertos = () => !!radio('Imagen');
  async function abrirAjustes() { if (!ajustesAbiertos()) { btn('Botón de configuración').click(); await S(600); } }
  async function cerrarAjustes() { if (ajustesAbiertos()) { btn('Botón de configuración').click(); await S(350); } }
  const marcado = (b) => b && b.getAttribute('aria-checked') === 'true';
  async function elegir(t) { const b = radio(t); if (!b) throw new Error('no veo «' + t + '» en los ajustes'); if (!marcado(b)) { b.click(); await S(350); } }
  let ULT_CFG = null;
  let AVISO_CALIDAD = false;
  // (29-11) «Nivel de pensamiento» de Nano Banana 2.1 (MEDIDO en vivo: 3 [role=radio] de texto exacto «Bajo» · «Medio» · «Alto»):
  // se marca el pedido y se verifica aria-checked; sólo con 2.1 (Pro y 2 Lite no lo muestran). Si no queda, ⚠ una vez y sigue
  async function calidad(c, modelo) {
    if (!/nano banana 2\.1/i.test(modelo || '')) return;
    const b = qsa('[role=radio]').filter(vis).find((x) => txt(x).replace(/\s+/g, ' ').trim() === c);
    if (b && !marcado(b)) { b.click(); await S(350); }
    if (!(b && marcado(b)) && !AVISO_CALIDAD) { AVISO_CALIDAD = true; log('⚠ no pude marcar «' + c + '» (Nivel de pensamiento de ' + modelo + '): sale con lo que tenga Flow'); }
  }
  async function ajustar(it) {
    const firma = [it.tipo, it.modo, it.dur, it.modelo, it.calidad].join('|');
    const resumen = txt(btn('Botón de configuración')).replace(/\s+/g, ' ');
    if (ULT_CFG === firma && /x1/.test(resumen)) return;   // ya puesto (el resumen lo confirma)
    await abrirAjustes();
    try {
      await elegir(it.tipo === 'video' ? 'Video' : 'Imagen');
      const fam = btn('Seleccionar familia de modelos');
      if (fam && !txt(fam).includes(it.modelo.replace(/\]$/, ''))) {
        fam.click(); await S(600);
        const op = qsa('[role=menuitem]').filter(vis).find((m) => txt(m).replace(/\s+/g, ' ').includes(it.modelo) && (it.tipo !== 'video' || txt(m).includes('[Lower Priority]')));
        if (!op) { document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); throw new Error('no veo el modelo «' + it.modelo + '»'); }
        op.click(); await S(600);
      }
      if (it.tipo === 'video') { await elegir(it.modo); await elegir(it.dur); }
      if (it.tipo === 'imagen' && it.calidad) await calidad(it.calidad, it.modelo);
      await elegir('9:16');
      await elegir('x1');
      await S(250);
      const pane = qsa('.cdk-overlay-pane').map(txt).join(' ');
      const c = L.costo(pane);
      if (c === null) log('⚠ no leí el costo en los ajustes');
      if (c !== null && c !== 0) { st.freno = 'costo ' + c + ' (no es 0) con ' + it.modelo; log('⛔ FRENO ' + st.freno); guardar(); throw new Error(st.freno); }
      ULT_CFG = firma;
    } finally { await cerrarAjustes(); }
  }

  // ------------------------------------------------------------------ prompt + menciones (como Cola Flow escribirPromptConMenciones)
  const ins = (s) => document.execCommand('insertText', false, s);
  function alFinal(ed) {   // dentro del último párrafo, antes de sus <br> (Cola Flow alFinal, MEDIDO 26-11)
    if (!(document.activeElement === ed || ed.contains(document.activeElement))) ed.focus();
    const s = getSelection(); const p = ed.lastElementChild || ed;
    let n = p.childNodes.length; while (n > 0 && p.childNodes[n - 1].nodeName === 'BR') n--;
    const r = document.createRange(); r.setStart(p, n); r.collapse(true); s.removeAllRanges(); s.addRange(r);
  }
  const buscador = () => qsa("flow-add-menu-popover-content input, input[aria-label='Buscar activos'], input[placeholder*='Buscar activos']").find(vis) || null;
  const opciones = () => qsa('[role=listbox] [role=option], button[role=option]').filter(vis);
  const sinExt = (s) => String(s || '').replace(/\.(png|jpe?g|webp)$/i, '').trim();
  function opcionExacta(nombre) {   // SÓLO la opción con un texto igual al nombre (con o sin extensión); empate de imagen/video → la imagen
    const quiero = [nombre, sinExt(nombre)].map(L.norm);
    // 29-11 noche: Flow titula la imagen SUBIDA con su extensión («GIALLO-H14.jpeg») → el texto también se compara sin extensión
    const igual = (o) => [o, ...qsa('*', o)].some((e) => (!e.children.length && (quiero.includes(L.norm(e.textContent)) || quiero.includes(L.norm(sinExt(e.textContent))))) || quiero.includes(L.norm(e.getAttribute('aria-label') || '')) || quiero.includes(L.norm(sinExt(e.getAttribute('alt') || ''))));
    let m = opciones().filter(igual);
    if (m.length > 1) { const f = m.filter((o) => !qsa('*', o).some((e) => !e.children.length && /^v[ií]deo$/i.test(e.textContent.trim()))); if (f.length) m = f; }
    return m.length === 1 ? m[0] : null;
  }
  async function esperar(f, ms, paso = 120) { const t0 = Date.now(); let v; while (!(v = f()) && Date.now() - t0 < ms) await S(paso); return v || null; }
  async function mencionar(nombre) {   // «@» abre «Buscar activos»; se filtra; clic en la opción EXACTA → span.mention-chip
    const ed = caja(); alFinal(ed);
    const p = ed.lastElementChild || ed;
    if ((ed.innerText || '').trim() && !/\s$/.test(p.textContent || '')) ins(' ');   // sin espacio antes, el «@» no abre (medido)
    const n0 = qsa('span.mention-chip', ed).length;
    let inp = null;
    for (let k = 0; k < 2 && !inp; k++) {
      if (k) { ed.blur(); await S(300); alFinal(ed); }
      ins('@'); inp = await esperar(buscador, 4000);
      if (!inp && /@$/.test(ed.innerText.trim())) { alFinal(ed); document.execCommand('delete'); }
    }
    if (!inp) return 'el «@» no abrió «Buscar activos»';
    inp.focus(); inp.select && inp.select(); ins(sinExt(nombre));
    if (inp.value !== sinExt(nombre)) { Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(inp, sinExt(nombre)); inp.dispatchEvent(new Event('input', { bubbles: true })); }
    await S(700);
    const op = await esperar(() => opcionExacta(nombre), 5000);
    if (!op) { document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); inp.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); await S(400); const e2 = caja(); if (e2 && /@$/.test(e2.innerText.trim())) { alFinal(e2); document.execCommand('delete'); } return 'no hay una imagen llamada exactamente «' + nombre + '»'; }
    op.click();
    const ok = await esperar(() => qsa('span.mention-chip', caja()).length > n0, 4000);
    return ok ? '' : 'toqué «' + nombre + '» y no apareció la mención';
  }
  async function ponerInicio(nombre) {   // Fotogramas: el botón «Inicio»/«Iniciar» (NUNCA «Iniciar generación») → la imagen exacta
    const b = qsa('button').filter(vis).find((x) => /^(\S+ )?inici(o|ar)$/i.test(txt(x).replace(/\s+/g, ' ').trim()) && x.getAttribute('aria-label') !== 'Iniciar generación');
    if (!b) return 'no veo el botón «Inicio» del fotograma';
    b.click(); await S(800);
    const busc = qsa("input[placeholder*='Buscar']").filter(vis).find((i) => i.closest('.cdk-overlay-pane,[role=dialog],flow-add-menu-popover-content'));
    if (busc) { busc.focus(); Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(busc, sinExt(nombre)); busc.dispatchEvent(new Event('input', { bubbles: true })); await S(900); }
    const op = await esperar(() => opcionExacta(nombre), 5000);
    if (!op) { document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); return 'no encuentro la imagen de inicio «' + nombre + '»'; }
    op.click(); await S(600);
    const a = qsa('button').filter(vis).find((x) => /agregar a la instrucci|anadir a (la )?peticion|añadir a (la )?petición/i.test(txt(x)));
    if (a) { a.click(); await S(600); }
    return '';
  }
  async function escribir(it) {
    const b = btn('Borrar instrucción'); if (b) { b.click(); await S(400); }   // saca texto e ingredientes del envío anterior
    const ed = caja(); if (!ed) throw new Error('no veo la caja del prompt (.ProseMirror)');
    ed.focus(); document.execCommand('selectAll'); document.execCommand('delete');
    if (it.tipo === 'video' && it.modo === 'Fotogramas' && it.inicio) { const e = await ponerInicio(it.inicio); if (e) throw new Error(e); }
    const fallas = [];
    for (const s of L.segmentos(CF, it.prompt, it.menciones)) {
      if (s.t != null) { alFinal(caja()); ins(s.t); continue; }
      const e = await mencionar(s.m); if (e) fallas.push(e);
    }
    if (fallas.length) throw new Error(fallas.join(' · '));
    const quedo = L.norm(caja().innerText);
    if (!quedo.includes(L.huellaPrompt(it.prompt).slice(0, 25))) throw new Error('el prompt no quedó en la caja');
    alFinal(caja());   // el FOCO queda en la caja: el Enter real de Claude envía
  }

  // ------------------------------------------------------------------ candado (armar y bajar no se pisan los menús)
  let OCUPADO = null;
  async function conCandado(quien, f) { const t0 = Date.now(); while (OCUPADO && Date.now() - t0 < 20000) await S(150); OCUPADO = quien; try { return await f(); } finally { OCUPADO = null; } }

  // ------------------------------------------------------------------ envío: armar → (Enter real de Claude) → confirmar
  function confirmarArmado() {   // ¿salió el armado? → la tarjeta nueva con su huella
    const a = st.armado && item(st.armado.id);
    if (!a) { st.armado = null; return 'nada'; }
    const ts = tarjetas();
    const lista = ts.map((t, k) => ({ k, t, texto: textoTarjeta(t), duenio: t.getAttribute('data-fr') || (NODOS.has(t) ? 'antes' : '') }));
    const k = L.atribuir([], lista, st.armado.huella, 1);
    if (k === null) return 'sin tarjeta';
    if (k === 'AMBIGUA') { a.st = 'dudoso'; a.error = 'atribución ambigua (2+ tarjetas nuevas con su texto)'; log('❓ ' + a.id + ' ' + a.error); st.armado = null; guardar(); return 'ambigua'; }
    const t = lista[k].t;
    t.setAttribute('data-fr', a.id);
    const ahora = Date.now();
    a.st = 'enviado'; a.t_envio = st.armado.t; a.t_envio_1 = a.t_envio_1 || a.t_envio; a.t_tarjeta = ahora;
    st.envios.push({ tipo: a.tipo, t: a.t_envio, id: a.id }); if (st.envios.length > 300) st.envios.splice(0, 100);
    log('→ ' + a.id + ' enviado (tarjeta en ' + ((ahora - st.armado.t) / 1000).toFixed(1) + ' s)');
    st.armado = null; guardar();
    return 'ok';
  }
  async function armar(tipo) {
    return conCandado('armar', async () => {
      if (mirarFreno()) { soltarCaja(); return 'FRENO ' + st.freno; }
      if (st.armado) {   // el Enter anterior: se espera su tarjeta hasta 5 s
        await esperar(() => confirmarArmado() !== 'sin tarjeta', L.CFG.confirmar_ms, 250);
        if (st.armado) {   // no apareció: queda «enviado sin tarjeta»; el tick lo reenvía a los 45 s si sigue sin aparecer
          const a = item(st.armado.id);
          a.st = 'enviado'; a.t_envio = st.armado.t; a.t_envio_1 = a.t_envio_1 || a.t_envio; a.huella = st.armado.huella;
          st.envios.push({ tipo: a.tipo, t: a.t_envio, id: a.id });
          log('⚠ ' + a.id + ': no vi su tarjeta en 5 s (¿no entró el Enter?)'); st.armado = null; guardar();
        }
      }
      const tipos = tipo ? [tipo] : ['video', 'imagen'];
      let motivo = '';
      for (const tp of tipos) {
        const p = L.puedeEnviar(st, tp, Date.now());
        if (!p.sale) { motivo += (motivo ? ' · ' : '') + p.motivo; continue; }
        const it = p.item;
        try {
          await ajustar(it);
          await escribir(it);
        } catch (e) {
          if (st.freno) { soltarCaja(); return 'FRENO ' + st.freno; }
          it.st = 'error'; it.error = 'armar: ' + e.message; log('✖ ' + it.id + ' ' + it.error); guardar(); soltarCaja();
          return 'ERROR ' + it.id + ': ' + e.message + ' (sigue con el próximo en el próximo armar)';
        }
        NODOS = new WeakSet(tarjetas());
        L.anotarEnTanda(st, it, Date.now());   // (29-11) entra en la tanda de su tipo (un reenvío ya estaba)
        it.st = 'armado'; it.huella = L.huellaPrompt(it.prompt);
        st.armado = { id: it.id, t: Date.now(), huella: it.huella };
        guardar();
        return 'LISTO ' + it.id + ' (' + tp + ') → Enter';
      }
      soltarCaja();
      return 'NADA: ' + motivo;
    });
  }
  function soltarCaja() {   // sin nada armado: caja vacía y sin foco → un Enter de Claude no manda nada
    const ed = caja();
    if (ed) { ed.focus(); document.execCommand('selectAll'); document.execCommand('delete'); ed.blur(); }
    if (document.activeElement && document.activeElement !== document.body) document.activeElement.blur();
  }

  // ------------------------------------------------------------------ bajada con el nombre <id>.<ext>
  if (!HTMLAnchorElement.prototype.__frParche) {
    const orig = HTMLAnchorElement.prototype.click;
    HTMLAnchorElement.prototype.click = function () {
      try {
        if (G.__frNombre && this.hasAttribute('download')) {
          const ext = (String(this.download || '').match(/\.(mp4|webm|mov|png|jpe?g|webp|gif)$/i) || [, ''])[1];
          let n = G.__frNombre; if (ext && !/\.[a-z0-9]{2,4}$/i.test(n)) n += '.' + ext.toLowerCase();
          G.__frFlow = this.download; this.download = n; G.__frUsado = n; G.__frNombre = null;
        }
      } catch (e) { /* nunca rompe la bajada de Flow */ }
      return orig.call(this);
    };
    HTMLAnchorElement.prototype.__frParche = true;
  }
  const esc = () => document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true }));
  // (29-11 tarde, IMPREVISTOS 22-11: el submenú de la tarjeta ANTERIOR seguía abierto → leyó el costo de otra) ¿hay un menú abierto?
  const menuAbierto = () => qsa('[role=menu], [role=menuitem]').some(vis);
  async function bajar(it, t) {
    if (menuAbierto()) { esc(); await S(200); esc(); await S(300); }
    if (menuAbierto()) return 'quedó abierto un menú de otra tarjeta: no abro el de ésta (leería su costo)';
    t.scrollIntoView({ block: 'center' }); await S(300);
    for (const ev of ['pointerover', 'pointerenter', 'mouseover', 'mouseenter', 'mousemove']) t.dispatchEvent(new MouseEvent(ev, { bubbles: true }));
    await S(300);
    const m = t.querySelector('button[aria-label="Más opciones"]');
    if (!m) return 'sin «Más opciones»';
    m.click(); await S(450);
    const d = qsa('[role=menuitem]').find((x) => /Descargar/.test(txt(x)));
    if (!d) { esc(); return 'sin «Descargar»'; }
    d.click(); await S(500);
    const ops = qsa('[role=menuitem]').filter(vis);
    // (29-11) video: el renglón que EMPIEZA con «1080p» (nunca 720p ni 4K; costo ≠ 0 → no) · imagen: «Tamaño original» o 1K (L.renglonBajada)
    const r = L.renglonBajada(ops.map(txt), it.tipo);
    if (r.error) { esc(); esc(); return (r.costo ? 'COSTO ' : '') + r.error; }
    G.__frUsado = null; G.__frNombre = it.id;
    ops[r.i].click();
    // la 1080p tarda (Flow reescala ~1 min): NO se espera acá con el candado puesto; el tick mira BAJANDO y el envío sigue
    BAJANDO = { id: it.id, t0: Date.now(), tope: it.tipo === 'video' ? L.CFG.bajada_1080_espera_ms : L.CFG.bajada_espera_ms };
    await S(400);
    if (qsa('[role=menuitem]').filter(vis).length) { esc(); await S(150); esc(); }
    return '';
  }
  let ULT_BAJADA = 0;
  let BAJANDO = null;   // {id, t0, tope}: la bajada pedida (UNA a la vez: el nombre <id> va en G.__frNombre) que todavía no llegó
  function mirarBajando() {   // → true si sigue pendiente
    if (!BAJANDO) return false;
    const ab = item(BAJANDO.id);
    if (G.__frUsado) {
      if (ab) { ab.st = 'bajado'; ab.t_bajado = Date.now(); ab.archivo = G.__frUsado; ab.nombre_flow = G.__frFlow; log('⬇ ' + ab.id + ' → ' + ab.archivo + ' (' + ((Date.now() - BAJANDO.t0) / 1000).toFixed(0) + ' s)'); }
      BAJANDO = null; G.__frNombre = null; G.__frUsado = null; guardar();
      return false;
    }
    if (Date.now() - BAJANDO.t0 > BAJANDO.tope) {
      // (29-11 tarde) vencida: el ítem sigue «listo» (se re-pide si su tarjeta está a la vista; si no, L.elegirBajada → sin_bajar);
      // a la 3.ª, SIN BAJAR (no «error»: FR.reintentar lo regeneraría; FR.rebajar lo baja de nuevo)
      if (ab) { ab.fallas_bajada = (ab.fallas_bajada || 0) + 1; log('⚠ bajar ' + ab.id + ': Flow no bajó nada en ' + BAJANDO.tope / 1000 + ' s'); if (ab.fallas_bajada >= 3) { ab.st = 'sin_bajar'; ab.error = 'bajada: no llegó (3 veces) — queda en Flow, FR.rebajar'; } }
      BAJANDO = null; G.__frNombre = null; guardar();
      return false;
    }
    return true;
  }

  // ------------------------------------------------------------------ TICK
  async function tick() {
    if (OCUPADO) return;
    if (mirarFreno()) return;
    const ahora = Date.now();
    if (st.armado) confirmarArmado();
    // la grilla dibuja ~80 tarjetas: las nuevas van ARRIBA. Si falta el nodo de alguna en vuelo, la grilla vuelve al principio
    const vuelo = st.cola.filter((i) => ['enviado', 'generando', 'reintento', 'listo'].includes(i.st));
    if (vuelo.some((i) => !tarjetaDe(i))) arriba();
    // reconocer tarjetas de los «enviado sin tarjeta» (llegaron tarde) y tras un F5 los que no tienen nodo marcado
    for (const it of st.cola.filter((i) => ['enviado', 'generando', 'reintento'].includes(i.st))) {
      let t = tarjetaDe(it);
      if (!t && !it.k) {
        const lista = tarjetas().map((x, k) => ({ k, t: x, texto: textoTarjeta(x), duenio: x.getAttribute('data-fr') || '' }));
        const k = L.atribuir([], lista, L.huellaPrompt(it.prompt), 1);
        if (k !== null && k !== 'AMBIGUA') { t = lista[k].t; t.setAttribute('data-fr', it.id); }
        if (k === 'AMBIGUA') { it.st = 'dudoso'; it.error = 'tras un F5: 2+ tarjetas con su texto'; log('❓ ' + it.id + ' ' + it.error); continue; }
      }
      if (t) {
        if (it.st === 'enviado') { it.st = 'generando'; it.t_tarjeta = it.t_tarjeta || ahora; }
        const k = claveTerminada(t);
        const err = L.clasificar(txt(t));
        if (err && !t.querySelector('img[src*="/asb/"], img[data-media-id]')) {
          if (err.accion === 'reintentar' && it.intentos < L.CFG.reintentos) {
            const r = qsa('button', t).find((b) => /refresh/.test(txt(b)) || /reintentar|volver a intentar/i.test(b.getAttribute('aria-label') || ''));
            if (r) { r.click(); it.intentos++; it.st = 'reintento'; it.t_reintento = ahora; log('↻ ' + it.id + ' ' + err.clase + ' (reintento ' + it.intentos + ')'); continue; }
          }
          it.st = 'error'; it.error = err.clase; it.texto_error = txt(t).replace(/\s+/g, ' ').slice(0, 160); log('✖ ' + it.id + ' ' + err.clase);
          continue;
        }
        if (k && !enCurso(t)) {
          it.k = k; it.titulo = t.getAttribute('aria-label') || ''; it.t_listo = it.t_listo || ahora;
          it.st = it.bajar ? 'listo' : 'hecho';
          log('✓ ' + it.id + ' listo en ' + ((it.t_listo - it.t_envio) / 1000).toFixed(0) + ' s');
          continue;
        }
      }
      const v = L.vencido(it, ahora);
      if (v === 'reenviar') {
        if (t) t.removeAttribute('data-fr');
        it.reenvios++; it.st = 'pendiente'; it.k = null; it.t_envio = null; it.intentos = 0;
        log('⟲ ' + it.id + ' sin terminar/sin tarjeta: vuelve a la cola (reenvío ' + it.reenvios + ')');
      } else if (v === 'error') { it.st = 'error'; it.error = 'perdida (sin terminar tras ' + L.CFG.reenvios + ' reenvíos)'; log('✖ ' + it.id + ' ' + it.error); }
    }
    // tras un F5 la tarjeta que TERMINÓ durante la recarga ya no muestra el prompt (sólo su título): se reconoce por la FOTO de
    // claves del tick anterior (persistida). Una sola terminada nueva sin dueño de un tipo + un solo ítem de ese tipo sin tarjeta
    // = es ésa; si hay más de una de cada lado, DUDOSO (nunca por orden). MEDIDO 29-11: frp-i2 terminó durante un F5 y se perdía
    const top = tarjetas().slice(0, 40);
    if (st.conocidas && st.conocidas.length) {
      const con = new Set(st.conocidas);
      for (const tipo of ['video', 'imagen']) {
        const huerf = st.cola.filter((i) => i.tipo === tipo && ['enviado', 'generando', 'reintento'].includes(i.st) && !tarjetaDe(i));
        const nuevas = top.filter((t) => !t.getAttribute('data-fr') && esImagen(t) === (tipo === 'imagen') && claveTerminada(t) && !enCurso(t) && !con.has(claveTerminada(t)));
        if (huerf.length === 1 && nuevas.length === 1) {
          const it = huerf[0]; const t = nuevas[0];
          t.setAttribute('data-fr', it.id); it.k = claveTerminada(t); it.titulo = t.getAttribute('aria-label') || ''; it.t_listo = Date.now();
          it.st = it.bajar ? 'listo' : 'hecho'; log('✓ ' + it.id + ' reconocido tras la recarga (la única terminada nueva)');
        } else if (huerf.length && nuevas.length) {
          for (const it of huerf) if (it.st !== 'dudoso') { it.st = 'dudoso'; it.error = nuevas.length + ' terminadas nuevas tras la recarga para ' + huerf.length + ' ítems: bajar a mano por su texto'; log('❓ ' + it.id + ' ' + it.error); }
        }
      }
    }
    st.conocidas = top.map(claveTerminada).filter(Boolean);
    guardar();
    // UNA bajada por tick, ≥ 2 s de la anterior, apenas termina cada clip
    // (MEDIDO 29-11: con 1 por tick salían cada ~11 s) hasta 3 por tick, siempre ≥ 2 s entre una y otra
    // (29-11) la 1080p se pide y se sigue: mirarBajando() la cierra cuando llega; mientras, no se pide otra (un solo nombre en vuelo)
    // (29-11 tarde) un «listo» sin su tarjeta dibujada ya no frena a los demás ni se busca recorriendo la grilla: L.elegirBajada
    // (una vez por tick) lo cuenta y a los sin_tarjeta_bajar ticks lo deja SIN BAJAR con ⚠ (FR.rebajar)
    const eb = L.elegirBajada(st.cola, (i) => !!tarjetaDe(i));
    for (const id of eb.sinBajar) log('⚠ ' + id + ' SIN BAJAR: su tarjeta no está dibujada en la grilla (queda en Flow; FR.rebajar(\'' + id + '\'))');
    if (eb.sinBajar.length) guardar();
    for (let n = 0; n < 3; n++) {
      if (mirarBajando()) break;
      const ab = n === 0 ? eb.item : st.cola.find((i) => i.st === 'listo' && !!tarjetaDe(i));
      if (!ab || st.armado) break;   // con un envío armado no se tocan menús: el Enter de Claude va a la caja
      const falta = L.CFG.entre_bajadas_ms - (Date.now() - ULT_BAJADA);
      if (falta > 0) await S(falta);
      const ok = await conCandado('bajar', async () => {
        const t = tarjetaDe(ab);
        if (!t) return false;   // se des-dibujó entre medio: lo cuenta L.elegirBajada en el tick siguiente
        const e = await bajar(ab, t);
        ULT_BAJADA = Date.now();
        if (e) { ab.fallas_bajada = (ab.fallas_bajada || 0) + 1; log('⚠ bajar ' + ab.id + ': ' + e); if (ab.fallas_bajada >= 3) { ab.st = 'error'; ab.error = 'bajada: ' + e; } }
        // (29-11 tarde) pedida, NO bajada: la anota mirarBajando cuando llega (antes quedaba «bajado» sin archivo y, si la 1080p
        // vencía, nunca se re-pedía)
        else log('⏳ ' + ab.id + ' bajada pedida');
        guardar();
        return !e;
      });
      if (!ok) break;
    }
  }

  // ------------------------------------------------------------------ API
  let TIMER = null;
  const FR = {
    __v: VERSION, L,
    async cargar(fuente, o) {   // fuente: array | url | texto JSON. o.reemplazar: borra la cola anterior
      let arr = fuente;
      if (typeof fuente === 'string') arr = /^https?:/.test(fuente) ? await (await fetch(fuente, { cache: 'no-store' })).json() : JSON.parse(fuente);
      if (arr && !Array.isArray(arr)) arr = arr.items || arr.cola || [];
      const nuevos = arr.map(L.normItem);
      if (o && o.reemplazar) { st.cola = []; st.envios = []; st.tandas = {}; st.armado = null; }
      let n = 0;
      for (const it of nuevos) { if (item(it.id)) continue; st.cola.push(it); n++; }
      guardar(); this.correr();
      return 'cola: +' + n + ' (' + (nuevos.length - n) + ' ya estaban) · ' + L.resumen(st, Date.now());
    },
    armar, // (tipo?) → 'LISTO <id> → Enter' | 'NADA: …' | 'ERROR …' | 'FRENO …'
    estado: () => L.resumen(st, Date.now()),
    log: (n) => st.log.slice(-(n || 10)).join('\n'),
    items: (f) => st.cola.filter((i) => !f || i.st === f).map((i) => i.id + ' ' + i.st + (i.error ? ' (' + i.error + ')' : '') + (i.archivo ? ' ' + i.archivo : '')).join('\n'),
    reintentar(id) { const i = item(id); if (!i) return 'no existe ' + id; i.st = 'pendiente'; i.error = null; i.k = null; i.intentos = 0; const t = tarjetas().find((x) => x.getAttribute('data-fr') === id); if (t) t.removeAttribute('data-fr'); guardar(); return id + ' → pendiente'; },
    rebajar(id) { const i = item(id); if (!i || !i.k) return 'sin tarjeta conocida'; i.st = 'listo'; i.fallas_bajada = 0; i.sin_tarjeta = 0; i.error = null; guardar(); this.correr(); return id + ' → se baja de nuevo'; },
    saltear(id) { const i = item(id); if (!i) return 'no existe'; i.st = 'salteado'; guardar(); return id + ' salteado'; },
    levantarFreno() { st.freno = null; guardar(); return 'freno levantado (sólo con el OK de Leandro)'; },
    // coordenadas del botón «Iniciar generación» (si alguna vez el Enter real no alcanza): centro en px CSS + tamaño de la ventana
    boton() { const b = btn('Iniciar generación'); if (!b) return null; const r = b.getBoundingClientRect(); return { x: Math.round(r.x + r.width / 2), y: Math.round(r.y + r.height / 2), vw: innerWidth, vh: innerHeight }; },
    correr() { if (!TIMER) TIMER = setInterval(() => { tick().catch((e) => log('tick: ' + e.message)); }, L.CFG.tick_ms); return 'tick cada ' + L.CFG.tick_ms / 1000 + ' s'; },
    parar() { if (TIMER) clearInterval(TIMER); TIMER = null; return 'parado'; },
    tick,
    borrarEstado() { st = { cola: [], envios: [], tandas: {}, log: [], freno: null, armado: null }; guardar(); return 'estado vacío'; },
    exportar: () => JSON.stringify(st.cola.map((i) => ({ id: i.id, st: i.st, t_envio: i.t_envio_1 || i.t_envio, t_listo: i.t_listo, t_bajado: i.t_bajado, archivo: i.archivo, error: i.error, reenvios: i.reenvios, intentos: i.intentos }))),
  };
  G.FR = FR;
  if (st.cola.some((i) => !['bajado', 'hecho', 'error', 'salteado', 'sin_bajar'].includes(i.st))) FR.correr();
})(typeof window !== 'undefined' ? window : globalThis);
