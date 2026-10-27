// chrome.* FALSO + estados FALSOS para abrir el panel REAL de Cola Flow v2 (extension-v2/panel.*) sin la extensión,
// sin Flow y sin internet. Lo usan prueba_panel.js (jsdom) y muestras_panel.js (capturas, Chrome headless).
// Estado: window.__ESTADO_PANEL o el #hash de la URL → broll · ugc · freno · pausa3 · dudoso · terminado.
// Las órdenes que manda el panel quedan en window.__ORDENES; los confirm() en window.__CONFIRMS (siempre «sí»).
(function (W) {
  'use strict';
  const ahora = Date.now();
  const p2 = (n) => String(n).padStart(2, '0');
  const hora = (ms) => { const d = new Date(ms); return `${d.getFullYear()}-${p2(d.getMonth() + 1)}-${p2(d.getDate())} ${p2(d.getHours())}:${p2(d.getMinutes())}:${p2(d.getSeconds())}`; };
  const hace = (min) => hora(ahora - min * 60000);
  const tres = (id) => ({ 1: id + '__v1.mp4', 2: id + '__v2.mp4', 3: id + '__v3.mp4' });

  // ---------------------------------------------------------------- listas de ejemplo
  const BROLL = [
    ['bf-01-mujer-cocina-oido', 'Mujer cocina oído', 'Mujer argentina de 45 años en la cocina, se toca el oído con gesto de molestia, luz de mañana.', 'Apoya la taza y se frota el oído, cámara en mano, plano medio.'],
    ['bf-02-frasco-mentra-marmol', 'Frasco Mentra mármol', 'Frasco gotero Mentra sobre una mesada de mármol, luz natural lateral.', 'La mano toma el frasco y lo gira despacio hacia la cámara.'],
    ['bf-03-hombre-cama-insomnio', 'Hombre cama insomnio', 'Hombre argentino de 55 años despierto en la cama de noche, mira el techo.', 'Se da vuelta en la cama y se tapa el oído con la almohada.'],
    ['bf-04-gotero-bajo-lengua', 'Gotero bajo la lengua', 'Primer plano de una mano con el gotero Mentra frente a la boca.', 'Deja caer las gotas bajo la lengua, foco suave.'],
    ['bf-05-caminata-plaza', 'Caminata plaza', 'Mujer de 50 años camina por una plaza de Buenos Aires, sonríe.', 'Camina hacia la cámara, hojas que caen, cámara en mano.'],
  ].map(([id, titulo, pi, pv]) => ({ id, pieza: 'H29/ad2', carpeta: 'H29/ad2', tipo: 'video_broll', prompt_imagen: pi, prompt_video: pv, titulo, origen: 'broll' }));
  const UGC = [
    ['ugc-01-hace-tres-meses', 'Hace tres meses que escucho un pitido'],
    ['ugc-02-probe-de-todo', 'Probé de todo y nada me lo sacaba'],
    ['ugc-03-me-lo-recomendo', 'Me lo recomendó mi otorrino'],
    ['ugc-04-ahora-duermo', 'Ahora duermo de corrido'],
  ].map(([id, titulo]) => ({ id, pieza: 'H29/ad3', carpeta: 'H29/ad3', tipo: 'video_aroll', prompt_imagen: null, prompt_video: '[UGC, FEMALE, 45, ARGENTINIAN.] ' + titulo + '…', titulo, modo: 'Ingredientes', imagen: { titulo: 'mujer-cocina-45' }, origen: 'ugc' }));
  const listo = (id, m0) => ({ estado: 'hecho', fase: 'bajado', bajados: tres(id), t_img_enviada: hace(m0), t_img_listas: hace(m0 - 1), t_vid_enviada: hace(m0 - 2), t_vid_listos: hace(m0 - 7), t_bajado: hace(m0 - 8) });
  const LOG = (...l) => l.map((x, i) => hace(l.length - i).slice(11) + ' ' + x);
  const PEGADO_BROLL = 'Nanobanana Pro: Hombre de 60 años en el balcón, mira la ciudad al atardecer, se toca el oído.\nVeo 3.1: Gira la cabeza hacia la cámara con gesto de cansancio. [6s]\n\nNanobanana Pro: Taza de té y frasco Mentra sobre la mesa de luz, lámpara cálida.\nVeo 3.1: Travelling lento hacia el frasco.';
  const PEGADO_UGC = '[UGC, FEMALE, 45, ARGENTINIAN.] Mujer de 45 años a cámara en su cocina. Audioline: "Hace tres meses que escucho un pitido y no me deja dormir."\n\n[UGC, FEMALE, 45, ARGENTINIAN.] Misma mujer, misma cocina. Audioline: "Probé de todo y nada me lo sacaba."';
  const base = (o) => ({ cfg: { aLaVez: 3 }, puente: { ok: true }, opciones: null, resumen: null, frenoCuenta: undefined, log: [], ...o });
  const corrida = { origen: 'pegado', corrida: hora(ahora - 20 * 60000).slice(0, 16).replace(' ', '_').replace(':', '') };

  const ESTADOS = {
    // 1) B-ROLL corriendo con 3 a la vez (+ texto pegado para sumar)
    broll: () => base({
      borrador: { tab: 'broll', txtBroll: PEGADO_BROLL, carpeta: 'H29/ad2' },
      cola: { ...corrida, items: BROLL },
      prog: {
        'bf-01-mujer-cocina-oido': listo('bf-01-mujer-cocina-oido', 18),
        'bf-02-frasco-mentra-marmol': { estado: 'en curso', fase: 'vid_enviada', t_img_enviada: hace(15), t_img_listas: hace(14), t_vid_enviada: hace(3) },
        'bf-03-hombre-cama-insomnio': { estado: 'espera', fase: 'img_lista', t_img_enviada: hace(6), t_img_listas: hace(4) },
        'bf-04-gotero-bajo-lengua': { estado: 'en curso', fase: 'img_enviada', t_img_enviada: hace(1) },
      },
      opciones: { items: [{ id: 'bf-03-hombre-cama-insomnio', etiqueta: 'B03', n: 3 }] },
      run: { estado: 'corriendo', msg: '', vivo: ahora, tabId: 7 },
      log: LOG('Empieza · a la vez 3', 'B01 bajado (3)', 'B02 video enviado', 'B03: elegí 1, 2 o 3', 'B04 imagen enviada'),
    }),
    // 2) UGC IA corriendo
    ugc: () => base({
      borrador: { tab: 'ugc', txtUgc: PEGADO_UGC, ugcNombre: 'mujer-cocina-45', carpeta: 'H29/ad3' },
      cola: { ...corrida, items: UGC },
      prog: {
        'ugc-01-hace-tres-meses': { estado: 'hecho', fase: 'bajado', bajados: tres('ugc-01-hace-tres-meses'), t_vid_enviada: hace(12), t_vid_listos: hace(5), t_bajado: hace(4) },
        'ugc-02-probe-de-todo': { estado: 'en curso', fase: 'vid_enviada', t_vid_enviada: hace(4) },
        'ugc-03-me-lo-recomendo': { estado: 'en curso', fase: 'vid_enviada', t_vid_enviada: hace(2) },
      },
      run: { estado: 'corriendo', msg: '', vivo: ahora, tabId: 7 },
      log: LOG('Empieza · a la vez 3', 'U01 bajado (3)', 'U02 enviado', 'U03 enviado'),
    }),
    // 3) FRENO DE CUENTA (aviso de Flow): rojo, texto exacto, sólo Leandro sigue
    freno: () => base({
      borrador: { tab: 'broll' },
      cola: { ...corrida, items: BROLL },
      prog: {
        'bf-01-mujer-cocina-oido': listo('bf-01-mujer-cocina-oido', 18),
        'bf-02-frasco-mentra-marmol': listo('bf-02-frasco-mentra-marmol', 15),
        'bf-03-hombre-cama-insomnio': { estado: 'en curso', fase: 'vid_enviada', t_img_enviada: hace(9), t_img_listas: hace(8), t_vid_enviada: hace(5) },
      },
      frenoCuenta: { motivo: 'Flow dice «actividad inusual»', texto: 'Detectamos actividad inusual en tu cuenta. Vuelve a intentarlo más tarde.', t: hace(2), item: 'bf-04-gotero-bajo-lengua' },
      run: { estado: 'frenado', msg: 'FRENO DE CUENTA: Flow dice «actividad inusual» — no toco nada más; seguí vos desde el panel', vivo: ahora - 120000 },
      log: LOG('B02 bajado (3)', 'B03 video enviado', '⛔ FRENO DE CUENTA: Flow dice «actividad inusual» · texto de Flow: «Detectamos actividad inusual en tu cuenta. Vuelve a intentarlo más tarde.»'),
    }),
    // 4) PAUSA SÓLO PANEL por 3 rechazos en los últimos 5 envíos: ámbar
    pausa3: () => {
      const motivo = '3 rechazos de Flow en los últimos 5 envíos (el último: B05 «no se pudo generar: infringe nuestras políticas»): frené lo nuevo; seguí vos desde el panel';
      const rech = (m) => ({ estado: 'error', rechazo: true, fase: 'img_rechazada', error: 'Flow lo rechazó: «no se pudo generar: infringe nuestras políticas»', t_img_enviada: hace(m) });
      return base({
        borrador: { tab: 'broll' },
        cola: { ...corrida, items: BROLL },
        prog: {
          'bf-01-mujer-cocina-oido': listo('bf-01-mujer-cocina-oido', 18),
          'bf-02-frasco-mentra-marmol': rech(12),
          'bf-03-hombre-cama-insomnio': listo('bf-03-hombre-cama-insomnio', 11),
          'bf-04-gotero-bajo-lengua': rech(6),
          'bf-05-caminata-plaza': rech(2),
        },
        run: { estado: 'pausa', msg: motivo, soloPanel: motivo, vivo: ahora, tabId: 7 },
        log: LOG('B02 rechazado por Flow (sigue)', 'B04 rechazado por Flow (sigue)', 'B05 rechazado por Flow', 'Pausa: ' + motivo),
      });
    },
    // 5) DUDOSO esperando a Leandro: ámbar (se resuelve tocando su fila)
    dudoso: () => base({
      borrador: { tab: 'broll' },
      cola: { ...corrida, items: BROLL },
      prog: {
        'bf-01-mujer-cocina-oido': listo('bf-01-mujer-cocina-oido', 18),
        'bf-02-frasco-mentra-marmol': listo('bf-02-frasco-mentra-marmol', 15),
        'bf-03-hombre-cama-insomnio': { estado: 'dudoso', fase: 'vid_enviada', error: 'su envío salió y no se vio llegar: no lo reenvío', t_img_enviada: hace(14), t_img_listas: hace(13), t_vid_enviada: hace(7) },
        'bf-04-gotero-bajo-lengua': listo('bf-04-gotero-bajo-lengua', 10),
      },
      run: { estado: 'espera', mano: false, msg: 'Dudoso: B03 (video) — resolvelo en el panel', vivo: ahora, tabId: 7 },
      log: LOG('B03 video enviado', '⚠ DUDOSO bf-03-hombre-cama-insomnio: su envío salió y no se vio llegar', 'B04 bajado (3)'),
    }),
    // 6) TERMINADO con resumen
    terminado: () => base({
      borrador: { tab: 'broll' },
      cola: { ...corrida, items: BROLL },
      prog: Object.fromEntries(BROLL.map((it, i) => [it.id, listo(it.id, 30 - i * 4)])),
      resumen: { final: true, listos: BROLL.map((i) => i.id), errores: [], esperan: [], parados: [], dudosos: [], rechazados: [], minutos: 26.4, clips: 15 },
      run: { estado: 'terminado', msg: '5 listos · 0 con error · 0 esperan elección', vivo: ahora - 60000 },
      log: LOG('B04 bajado (3)', 'B05 bajado (3)', 'Terminó: 5 listos · 15 clips · 26.4 min'),
    }),
  };

  const nombre = W.__ESTADO_PANEL || String((W.location && W.location.hash) || '').slice(1) || 'broll';
  const datos = JSON.parse(JSON.stringify((ESTADOS[nombre] || ESTADOS.broll)()));
  for (const k of Object.keys(datos)) if (datos[k] === undefined || datos[k] === null) delete datos[k];
  const oyentes = [];
  const ordenes = (W.__ORDENES = []);
  const confirms = (W.__CONFIRMS = []);
  const copia = (v) => (v === undefined ? undefined : JSON.parse(JSON.stringify(v)));
  const avisar = (ch) => { if (Object.keys(ch).length) setTimeout(() => oyentes.forEach((f) => f(ch, 'local')), 0); };
  const local = {
    get: async (ks) => {
      const lista = ks == null ? Object.keys(datos) : Array.isArray(ks) ? ks : typeof ks === 'string' ? [ks] : Object.keys(ks);
      const out = {};
      for (const k of lista) if (k in datos) out[k] = copia(datos[k]);
      return out;
    },
    set: async (o) => {
      const ch = {};
      for (const [k, v] of Object.entries(o)) { ch[k] = { oldValue: copia(datos[k]), newValue: copia(v) }; datos[k] = copia(v); }
      avisar(ch);
    },
    remove: async (ks) => {
      const ch = {};
      for (const k of Array.isArray(ks) ? ks : [ks]) if (k in datos) { ch[k] = { oldValue: copia(datos[k]) }; delete datos[k]; }
      avisar(ch);
    },
  };
  W.chrome = {
    storage: { local, onChanged: { addListener: (f) => oyentes.push(f) } },
    runtime: {
      lastError: undefined,
      getURL: (f) => '../extension-v2/' + f,
      sendMessage: (msg, cb) => {
        if (msg && msg.type === 'orden') ordenes.push(copia(msg));
        const r = msg && msg.type === 'orden' && typeof W.__RESPUESTA === 'function' ? W.__RESPUESTA(msg) : { ok: true };
        setTimeout(() => cb && cb(r), 0);
      },
    },
  };
  W.confirm = (m) => { confirms.push(String(m)); return true; };
  // selectores-*.json: fetch no anda en file:// → los da quien arma la página (W.__ARCHIVOS) o se leen por XHR
  // (Chrome con --allow-file-access-from-files). Sin ellos el panel anda igual (modelo de imagen por defecto).
  if (!W.__ARCHIVOS && typeof W.XMLHttpRequest === 'function' && /^file:/.test(String(W.location && W.location.href))) {
    W.__ARCHIVOS = {};
    for (const f of ['selectores-v2.json', 'selectores.json']) {
      try { const x = new W.XMLHttpRequest(); x.open('GET', '../extension-v2/' + f, false); x.send(); W.__ARCHIVOS[f] = JSON.parse(x.responseText); } catch (e) { /* sin ese archivo */ }
    }
  }
  W.fetch = async (u) => {
    const f = String(u).split('/').pop();
    if (W.__ARCHIVOS && W.__ARCHIVOS[f]) return { ok: true, json: async () => copia(W.__ARCHIVOS[f]) };
    throw new Error('panel_falso: sin ' + f);
  };
  W.__PANEL_FALSO = { nombre, datos, estados: Object.keys(ESTADOS), local };
})(window);
