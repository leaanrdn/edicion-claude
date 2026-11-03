// Cola Flow v2 — panel lateral. Carga B-ROLL / UGC (o la cola de una tanda, en Avanzado), manda las órdenes por el
// service worker (las MISMAS que usa el puente) y muestra el estado. Con el puente apagado, el panel anda igual.
(() => {
  'use strict';
  const CF = window.ColaFlow;
  const S = chrome.storage.local;
  const $ = (id) => document.getElementById(id);
  let tab = 'broll';
  let V = {};
  let X = {};
  const ESTADOS = {
    pendiente: 'pendiente', 'en curso': 'en curso', espera: 'elegí',   // (27-10 v2i) «en curso» lo dice CF.estadoTexto hecho: 'listo', error: 'error', parado: 'parado',
    'inválido': 'no sirve', saltear: 'saltear', salteado: 'salteado', 'en disco': 'en disco', dudoso: 'dudoso',
  };
  const AYUDA_DUDOSO = 'Mirá Flow. Si no salió nada, tocá su fila (1 toque = saltear, 2 = reenviar). Si sus tarjetas llegan solas, las toma la extensión. Mientras tanto, un dudoso (de imagen o de video) frena todo envío nuevo: imágenes y videos.';

  function aviso(msg, malo) {
    const e = $('msg');
    e.textContent = msg || '';
    e.className = 'nota' + (malo ? ' mal' : '');
  }
  const orden = (tipo, extra) => new Promise((res) => {
    chrome.runtime.sendMessage({ type: 'orden', tipo, ...(extra || {}) }, (r) => {
      void chrome.runtime.lastError;
      res(r || { ok: false, error: 'La extensión no contestó: reabrí el panel' });
    });
  });

  // ---------------------------------------------------------------- pestañas y borrador (lo pegado no se pierde)
  const BORR = ['txtBroll', 'txtUgc', 'carpeta', 'ugcNombre'];
  let tb = null;
  function guardarBorrador() {
    clearTimeout(tb);
    tb = setTimeout(() => S.set({ borrador: { ...Object.fromEntries(BORR.map((k) => [k, $(k).value])), tab } }), 400);
  }
  function irA(t) {
    tab = t === 'ugc' ? 'ugc' : 'broll';
    document.querySelectorAll('.tabs button').forEach((x) => x.classList.toggle('on', x.dataset.tab === tab));
    $('tab-broll').hidden = tab !== 'broll';
    $('tab-ugc').hidden = tab !== 'ugc';
  }
  document.querySelectorAll('.tabs button').forEach((b) => b.addEventListener('click', () => { irA(b.dataset.tab); guardarBorrador(); }));
  BORR.forEach((k) => $(k).addEventListener('input', guardarBorrador));

  // ---------------------------------------------------------------- UGC: subir la foto del sujeto
  async function pintarSubida() {
    const { ugcImagen } = await S.get('ugcImagen');
    $('ugcSubida').textContent = ugcImagen ? '✓ ' + ugcImagen.nombre : '';
  }
  $('ugcArchivo').addEventListener('change', async (e) => {
    const f = e.target.files[0];
    e.target.value = '';
    if (!f) return;
    if (f.size > 15e6) return aviso('La imagen pesa más de 15 MB', true);
    const data = await new Promise((res, rej) => {
      const r = new FileReader();
      r.onload = () => res(r.result);
      r.onerror = rej;
      r.readAsDataURL(f);
    });
    await S.set({ ugcImagen: { nombre: f.name, mime: f.type || 'image/png', data, t: Date.now() } });
    $('ugcNombre').value = '';
    guardarBorrador();
    pintarSubida();
    aviso('Foto lista: se sube a Flow al arrancar');
  });

  // ---------------------------------------------------------------- Cargar
  async function cargar(reemplazar) {
    const ugc = tab === 'ugc';
    const caja = $(ugc ? 'txtUgc' : 'txtBroll');
    const o = {
      tipo: ugc ? 'ugc' : 'broll', texto: caja.value, carpeta: $('carpeta').value.trim(),
      producto: $(ugc ? 'productoUgc' : 'producto').value, reemplazar: !!reemplazar,
    };
    if (ugc) {
      const { ugcImagen } = await S.get('ugcImagen');
      const nombre = $('ugcNombre').value.trim();
      Object.assign(o, { imagen: nombre || null, subida: !nombre && !!ugcImagen, modo: $('modo').value });
    } else {
      o.modeloImagen = $('modeloImagen').value || null;
    }
    const r = await CF.cargarPegado(S, o);
    if (!r.ok && r.pedirReemplazo && confirm(r.error + '. ¿La reemplazo por esto?')) return cargar(true);
    if (!r.ok) return aviso(r.error, true);
    const inv = (r.invalidos || []).length ? ` · no sirven: ${r.invalidos.map((i) => '#' + i.n + ' ' + i.motivo).join(' · ')}` : '';
    aviso(`${r.lista === 'sumada' ? 'Sumé' : 'Cargué'} ${r.nuevos} → ${r.carpeta}` + (r.duplicados ? ` · ${r.duplicados} repetidos` : '') + inv, !!inv);
    caja.value = '';
    guardarBorrador();
  }
  $('cargar').addEventListener('click', () => cargar(false));

  // ---------------------------------------------------------------- mando (el Seguir del cartel es el mismo Seguir)
  const mandar = async (t) => {
    const r = await orden(t);
    aviso(r.ok ? '' : r.error, !r.ok);
  };
  for (const t of ['empezar', 'pausa', 'seguir', 'frenar']) $(t).addEventListener('click', () => mandar(t));
  $('cartelSeguir').addEventListener('click', () => mandar('seguir'));
  // «Claude elige» (Leandro 26-10): APAGADO por defecto; se prende o apaga SÓLO acá (el puente nunca)
  $('claudeElige').addEventListener('click', async () => {
    const { claudeElige } = await S.get('claudeElige');
    const r = await orden('claude_elige', { si: !claudeElige });
    aviso(r.ok ? '' : r.error, !r.ok);
  });
  $('aLaVez').addEventListener('change', () => CF.ajustarCfg(S, { a_la_vez: +$('aLaVez').value }));
  $('avisos').addEventListener('change', () => CF.ajustarCfg(S, { avisos: $('avisos').checked }));
  // (0.6.1 v2q) «Bajar videos»: APAGADO por defecto; desde el panel se cambia siempre (con la corrida viva, sólo acá)
  $('bajarVideos').addEventListener('click', async () => {
    const { cfg = {} } = await S.get('cfg');
    const r = await CF.ajustarCfg(S, { bajar_videos: cfg.bajarVideos !== true });
    aviso(r.ok ? '' : r.error, !r.ok);
  });
  $('guardarRitmo').addEventListener('click', async () => {
    const par = (s) => {
      const m = /^\s*([\d.,]+)\s*[-–]\s*([\d.,]+)\s*$/.exec(s || '');
      return m ? [+m[1].replace(',', '.'), +m[2].replace(',', '.')] : 'x';
    };
    const o = {};   // (0.6.0 v2l) el modelo de video es FIJO (CF.MODELO_VIDEO): el panel ya no lo manda
    if ($('pEnvio').value.trim()) o.pausa_envio = par($('pEnvio').value);
    if ($('pAccion').value.trim()) o.pausa_accion = par($('pAccion').value);
    const r = await CF.ajustarCfg(S, o);
    aviso(r.ok ? 'Guardado' : r.error, !r.ok);
  });

  // ---------------------------------------------------------------- Avanzado: cola de tanda, reintentar, vaciar, clave
  const leerJson = (input) => new Promise((res, rej) => {
    const f = input.files[0];
    if (!f) return res(null);
    const r = new FileReader();
    r.onload = () => { try { res(JSON.parse(r.result)); } catch (e) { rej(new Error(f.name + ' no es JSON')); } };
    r.onerror = rej;
    r.readAsText(f);
  });
  // (26-10, Leandro) el cola.json de una tanda entra SÓLO por el puente (`puente_flow.py cola …`): el panel no lo carga
  $('reintentar').addEventListener('click', async () => {
    const r = await orden('reintentar', { fallados: true });
    aviso(r.ok ? 'Vuelven a pendiente: ' + ((r.reintentar || []).join(', ') || 'ninguno') + ((r.no || []).length ? ' · no: ' + r.no.join(', ') : '') : r.error, !r.ok);
  });
  $('vaciar').addEventListener('click', async () => {
    const { run } = await S.get('run');
    if (CF.corriendo(run)) return aviso('Frená antes de vaciar', true);
    if (!confirm('¿Vacío la lista? (lo bajado queda en el disco; lo listo en Flow sin bajar y los envíos perdidos por el límite quedan anotados: no se piden de nuevo a ciegas)')) return;
    const r = await CF.vaciar(S);   // (0.6.1 G2) anota los listos en Flow antes de borrar · (fusión G) y los envíos perdidos (G1)
    aviso(r.ok ? 'Lista vacía' + (r.anotados ? ' · ' + r.anotados + ' listos en Flow anotados' : '') + (r.perdidos ? ' · ' + r.perdidos + ' envíos perdidos anotados' : '') : r.error, !r.ok);
  });
  $('guardarClave').addEventListener('click', async () => {
    const c = $('clave').value.trim();
    if (c) await S.set({ puenteClave: c });
    else await S.remove('puenteClave');
    $('clave').value = '';
    chrome.runtime.sendMessage({ type: 'puente_ya' }, () => void chrome.runtime.lastError);
    aviso(c ? 'Clave guardada' : 'Clave borrada: se vuelve a emparejar sola');
  });

  // ---------------------------------------------------------------- pintar
  const hhmm = (s) => (s ? String(s).slice(11, 16) : '');
  function horas(p) {
    const e = p.t_vid_enviada || p.t_img_enviada;
    const l = p.t_vid_listos || p.t_img_listas;
    return [e && 'envío ' + hhmm(e), l && 'listo ' + hhmm(l), p.t_bajado ? 'bajado ' + hhmm(p.t_bajado) : p.en_flow && 'en Flow' /* (0.6.1 v2q) sin bajar: los baja Leandro */].filter(Boolean).join(' · ');
  }
  // cartel fijo arriba, con pocas palabras: ROJO = freno de cuenta (texto EXACTO de Flow + hora + Seguir) · ÁMBAR =
  // pausa sólo-panel (Seguir) y/o dudosos (se resuelven tocando su fila). El detalle largo queda en el «title».
  function pintarCartel(frenoCuenta, run, dudosos) {
    const filas = [];
    if (frenoCuenta) {
      filas.push({ tit: '⛔ Frenó' + (frenoCuenta.t ? ' · ' + hhmm(frenoCuenta.t) : ''), flow: frenoCuenta.texto || '',
        acc: 'Mirá Flow antes de seguir', boton: true, ayuda: frenoCuenta.motivo || '' });
    } else {
      if (run.soloPanel) {
        const m = /(\d+)\s+rechazos?\b.*?(\d+)\s+envíos/i.exec(run.soloPanel);
        filas.push({ tit: '⏸ ' + (m ? m[1] + ' rechazos de ' + m[2] : 'Pausa'), acc: 'Mirá Flow y tocá Seguir', boton: true, ayuda: run.soloPanel });
      }
      if (dudosos.length) {
        filas.push({ tit: '❓ ' + (dudosos.length === 1 ? 'Dudoso: ' : dudosos.length + ' dudosos: ') + dudosos.join(' · '),
          acc: 'Mirá Flow · tocá su fila', ayuda: AYUDA_DUDOSO });
      }
    }
    const caja = $('cartelFilas');
    caja.textContent = '';
    for (const f of filas) {
      const d = document.createElement('div');
      d.title = f.ayuda || '';
      const b = document.createElement('b');
      b.className = 'tit';
      b.textContent = f.tit;
      d.appendChild(b);
      if (f.flow) { const q = document.createElement('div'); q.className = 'flow'; q.textContent = '«' + f.flow + '»'; d.appendChild(q); }
      if (!f.boton) { const a = document.createElement('div'); a.className = 'acc'; a.textContent = f.acc; d.appendChild(a); }
      caja.appendChild(d);
    }
    const fb = filas.find((f) => f.boton);
    $('cartelAccion').textContent = fb ? fb.acc : '';
    $('cartelSeguir').hidden = !fb;
    $('cartelAccion').parentElement.hidden = !fb;
    const c = $('cartel');
    c.hidden = !filas.length;
    c.className = 'cartel' + (frenoCuenta ? ' rojo' : filas.length ? ' ambar' : '');
  }

  let pintando = null;
  const pintarPronto = () => { if (!pintando) pintando = setTimeout(() => { pintando = null; pintar(); }, 150); };
  async function pintar() {
    const { cola, prog = {}, run = {}, log = [], cfg = {}, opciones, resumen, puente, frenoCuenta, claudeElige } =
      await S.get(['cola', 'prog', 'run', 'log', 'cfg', 'opciones', 'resumen', 'puente', 'frenoCuenta', 'claudeElige']);
    const ce = $('claudeElige');
    ce.textContent = 'Claude elige: ' + (claudeElige ? 'sí' : 'no');
    ce.setAttribute('aria-pressed', String(!!claudeElige));
    const pu = $('puente');
    pu.textContent = puente && puente.ok ? 'puente ✓' : 'puente apagado';
    pu.className = 'chip' + (puente && puente.ok ? ' on' : '');
    pu.title = (puente && puente.error) || '';
    $('aLaVez').value = String(cfg.aLaVez || V.a_la_vez || 3);
    $('avisos').checked = cfg.avisos !== false;
    const bv = $('bajarVideos');
    bv.textContent = 'Bajar videos: ' + (cfg.bajarVideos === true ? 'sí' : 'no');
    bv.setAttribute('aria-pressed', String(cfg.bajarVideos === true));

    const vivo = CF.corriendo(run);
    let est = run.estado || 'inactivo';
    if (['corriendo', 'espera', 'pausa'].includes(est) && !CF.vivo(run)) est = 'cortado';
    const nombre = {
      inactivo: cola ? 'Lista cargada: Empezar' : 'Pegá bloques y Cargar', corriendo: 'Corriendo',
      espera: run.mano ? 'Falta tu mano' : 'Esperando', pausa: 'En pausa', frenado: 'Frenada', terminado: 'Terminó',
      cortado: 'Se cortó: recargá la pestaña de Flow y Seguir',
    }[est] || est;
    const e = $('estado');
    e.textContent = nombre + (run.msg && !frenoCuenta ? ': ' + run.msg : '');   // con freno de cuenta, el detalle está en el cartel
    e.className = 'estado' + (est === 'espera' ? ' espera' : est === 'frenado' && run.msg ? ' frenado' : '');
    $('empezar').disabled = vivo || !cola;
    $('pausa').disabled = !vivo || run.estado === 'pausa';
    $('seguir').disabled = vivo ? !(run.estado === 'pausa' || run.mano) : !cola;
    $('frenar').disabled = !vivo;
    for (const id of ['cargar', 'vaciar']) if ($(id)) $(id).disabled = vivo;

    const el = $('elegir');
    el.textContent = '';
    for (const o of (opciones && opciones.items) || []) {
      const d = document.createElement('div');
      d.className = 'op';
      const b0 = document.createElement('b');
      b0.textContent = o.etiqueta;
      d.appendChild(b0);
      for (let n = 1; n <= o.n; n++) {
        const b = document.createElement('button');
        b.textContent = n;
        b.title = 'Elegir la ' + n + ' de ' + o.id;
        b.addEventListener('click', async () => {
          const r = await orden('elegir', { item: o.id, n });
          aviso(r.ok ? o.etiqueta + ' → ' + n : r.error, !r.ok);
        });
        d.appendChild(b);
      }
      el.appendChild(d);
    }

    $('resumen').textContent = resumen
      ? `${resumen.final ? 'Final' : 'Hasta ahora'}: ${resumen.listos.length} listos · ${resumen.errores.length} con error · ${resumen.esperan.length} esperan` +
        (resumen.parados.length ? ` · ${resumen.parados.length} parados` : '') +
        (resumen.minutos ? ` · ${resumen.minutos} min` + (resumen.clips ? ` · ${(resumen.minutos / resumen.clips).toFixed(1)} min/clip` : '') : '')
      : '';

    const ul = $('lista');
    ul.textContent = '';
    const items = cola ? cola.items.filter((it) => !cfg.filtroPieza || it.pieza === cfg.filtroPieza) : [];
    pintarCartel(frenoCuenta, run, items.filter((it) => (prog[it.id] || {}).estado === 'dudoso').map((it) => CF.etiqueta(it)));
    // (27-10 v2i) qué pasa en Flow, en una línea: corriendo = qué se genera · frenada / en pausa / cortada = qué quedó en vuelo
    const parada = est === 'pausa' ? 'pausa' : ['frenado', 'cortado'].includes(est) ? 'frenada' : '';
    const lf = items.length && (parada || ['corriendo', 'espera'].includes(est)) ? CF.enFlowCorto(CF.enFlow(prog, items.map((it) => it.id)), parada) : '';
    $('enFlow').textContent = lf;
    $('enFlow').hidden = !lf;
    for (const it of items) {
      const p = prog[it.id] || {};
      const es = p.estado || (it.tipo === 'imagen_fija' ? 'salteado' : 'pendiente');
      const n = Object.keys(p.bajados || {}).length;
      const li = document.createElement('li');
      li.className = CF.sinTildes(es).replace(/\s/g, '');
      const parte = (c, t) => { const s = document.createElement('span'); s.className = c; s.textContent = t; li.appendChild(s); return s; };
      parte('et', CF.etiqueta(it));
      parte('tx', it.titulo || it.id).title = [it.prompt_imagen && 'Imagen: ' + it.prompt_imagen, it.prompt_video && 'Video: ' + it.prompt_video].filter(Boolean).join('\n');
      // (27-10 v2i) «en curso» dice QUÉ pasa: generándose · enviado, sin confirmar · listo, falta elegir · preparando…
      parte('es', (p.rechazo && es === 'error' ? 'rechazado' : es === 'en curso' ? CF.estadoTexto(p, it) : ESTADOS[es] || es) + (n ? ' ' + n : ''));
      parte('hs', [p.error && '⚠ ' + p.error, horas(p)].filter(Boolean).join(' · '));
      li.title = es === 'pendiente' ? 'Clic: saltear' : es === 'dudoso' ? AYUDA_DUDOSO : 'Clic: volver a pendiente';
      li.addEventListener('click', async () => {
        // un DUDOSO: 1.er toque = saltear (no se reenvía; destraba su tipo) · los demás vuelven a pendiente (se generan)
        if (es === 'dudoso' && !confirm(CF.etiqueta(it) + ': ¿saltear? No se reenvía.')) return;
        if (!['pendiente', 'saltear', 'dudoso'].includes(es) && !confirm(CF.etiqueta(it) + ' vuelve a pendiente y se genera de nuevo. ¿Sí?')) return;
        const r = await orden('alternar', { item: it.id });
        if (!r.ok) aviso(r.error, true);
      });
      ul.appendChild(li);
    }
    $('log').textContent = log.slice(-60).join('\n');
  }

  // ---------------------------------------------------------------- arranque
  async function iniciar() {
    try { V = await (await fetch(chrome.runtime.getURL('selectores-v2.json'))).json(); } catch (e) { V = {}; }
    try { X = (await (await fetch(chrome.runtime.getURL('selectores.json'))).json()).ext || {}; } catch (e) { X = {}; }
    const sel = $('modeloImagen');
    const def = X.modelo_imagen || 'Nano Banana 2.1';
    for (const m of [def, ...(V.modelos_imagen || []).filter((x) => x !== def)]) {
      const o = document.createElement('option');
      o.value = m === def ? '' : m;
      o.textContent = m;
      sel.appendChild(o);
    }
    const { cfg = {}, borrador = {} } = await S.get(['cfg', 'borrador']);
    $('modeloVideo').value = CF.MODELO_VIDEO;   // (0.6.0 v2l) sólo lectura: fijo, regla de Leandro
    $('modeloVideo').readOnly = true;
    if (cfg.pausaEnvio) $('pEnvio').value = cfg.pausaEnvio.join('-');
    if (cfg.pausaAccion) $('pAccion').value = cfg.pausaAccion.join('-');
    for (const k of BORR) if (borrador[k] != null) $(k).value = borrador[k];
    irA(borrador.tab);
    await pintarSubida();
    chrome.storage.onChanged.addListener((ch, area) => {
      if (area !== 'local') return;
      if (ch.ugcImagen) pintarSubida();
      if (Object.keys(ch).some((k) => k !== 'borrador')) pintarPronto();
    });
    pintar();
    // mientras el panel está abierto, despierta al service worker (así consulta al puente aunque Flow esté cerrado)
    const tick = () => chrome.runtime.sendMessage({ type: 'tick' }, () => void chrome.runtime.lastError);
    tick();
    setInterval(tick, 1000 * ((V.puente && V.puente.tick_s) || 3));
    setInterval(pintarPronto, 5000);   // «se cortó» aparece aunque nada cambie
  }
  iniciar();
})();
