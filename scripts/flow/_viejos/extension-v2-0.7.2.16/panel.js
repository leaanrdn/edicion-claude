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
    pendiente: 'pendiente', 'en curso': 'en curso', espera: 'elegí', hecho: 'listo', error: 'error', parado: 'parado',
    // (27-10 v2i) «en curso» lo dice CF.estadoTexto · (revisión UI 05-11) este comentario se tragaba hecho/error/parado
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
  // «Claude elige» (Leandro 26-10): APAGADO por defecto; se prende o apaga acá y (0.7.2.16, Leandro 12-11) también por el puente (`claude-elige si|no`)
  $('claudeElige').addEventListener('click', async () => {
    const { claudeElige } = await S.get('claudeElige');
    const r = await orden('claude_elige', { si: !claudeElige });
    aviso(r.ok ? '' : r.error, !r.ok);
  });
  $('aLaVez').addEventListener('change', () => CF.ajustarCfg(S, { a_la_vez: +$('aLaVez').value }));
  $('avisos').addEventListener('change', () => CF.ajustarCfg(S, { avisos: $('avisos').checked }));
  // (0.6.1 v2q) «Bajar videos»: desde el panel se cambia siempre (con la corrida viva, sólo acá) · (0.7.1 parte B) PRENDIDO por defecto
  $('bajarVideos').addEventListener('click', async () => {
    const { cfg = {} } = await S.get('cfg');
    const r = await CF.ajustarCfg(S, { bajar_videos: cfg.bajarVideos === false });
    aviso(r.ok ? '' : r.error, !r.ok);
  });
  // (0.7.1 parte B) las cuentas (en orden) y la resolución mínima: con la corrida parada (cambian a qué cuenta se pasa y qué cuesta)
  $('guardarCuentas').addEventListener('click', async () => {
    const r = await CF.ajustarCfg(S, { cuentas: $('cuentasCfg').value, resolucion_minima: $('resMin').value });
    aviso(r.ok ? 'Cuentas guardadas: ' + CF.cuentasDe(r.cfg).map(CF.usuario).join(' · ') + ' · ' + r.cfg.resolucionMinima : r.error, !r.ok);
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
    const l = p.t_vid_enviada ? p.t_vid_listos : p.t_img_listas;   // (revisión UI 05-11) de la misma fase que «envío»
    const cu = p.cuenta_video || p.cuenta_imagen;   // (0.7.1 parte B) en qué cuenta salió
    return [e && 'envío ' + hhmm(e), l && 'listo ' + hhmm(l), p.t_bajado ? 'bajado ' + hhmm(p.t_bajado) : p.en_flow && 'en Flow' /* (0.6.1 v2q) sin bajar: los baja Leandro */,
      cu && '👤 ' + CF.usuario(cu) + (p.cuenta_imagen && p.cuenta_video && p.cuenta_imagen !== p.cuenta_video ? ' (img ' + CF.usuario(p.cuenta_imagen) + ')' : '')].filter(Boolean).join(' · ');
  }
  // (0.7.1 parte B) una fila por cuenta, en el orden de cfg.cuentas (▸ = la de esta pestaña)
  function pintarCuentas(cfg, run, cuentas, otra) {
    const caja = $('cuentas');
    caja.textContent = '';
    if (otra) {   // 409 del puente: otra Cola Flow (otro perfil de Chrome) es la dueña
      const d = document.createElement('div');
      d.className = 'mal';
      d.textContent = '⚠ ' + (otra.msg || 'Hay otra Cola Flow conectada (otro perfil de Chrome): apagá una');
      caja.appendChild(d);
    }
    const res = cfg.resolucionMinima || '360p';
    for (const e of CF.cuentasDe(cfg)) {
      const c = cuentas[e] || {};
      const d = document.createElement('div');
      const pr = (cfg.proyectos || {})[e];
      // (0.7.2 T3.5, maqueta-072 C) «en límite» de un tipo (la rotación por límite, BRIEF §2.7): primero, hasta cuándo
      const lim = ['imagen', 'video'].map((t) => { const L = (c.limite_general || {})[t]; return L && Number.isFinite(L.hasta) && L.hasta > Date.now() ? '⏳ límite (' + (t === 'video' ? 'videos' : 'imágenes') + ') hasta ' + CF.cuandoTxt(L.hasta) : ''; });   // (revisión T4 #5) con su día
      // (0.7.2 T4) los Nano Banana con su límite diario en esa cuenta: «🍌 Pro agotado hasta 11:40» · (revisión T4 #5) con su día y,
      // con varios, la hora de CADA uno («🍌 agotados: 2 Lite hasta 14:00 · Pro hasta mañana 11:40»; antes, sólo la del primero)
      const ml = Object.entries(c.modelos_limitados || {}).filter(([, h]) => Number.isFinite(h) && h > Date.now()).sort((a, b) => a[1] - b[1]);
      const corto = (m) => m.replace(/^Nano Banana\s*/i, '');
      const mod = ml.length === 1 ? '🍌 ' + corto(ml[0][0]) + ' agotado hasta ' + CF.cuandoTxt(ml[0][1])
        : ml.length ? '🍌 agotados: ' + ml.map(([m, h]) => corto(m) + ' hasta ' + CF.cuandoTxt(h)).join(' · ') : '';
      // (0.7.2 T5) los CUPOS de Flow aprendidos (vigentes): «cupos: 3 img · 2 vid» (revisión M1: sin el 'total' viejo)
      const cu = ['imagen', 'video'].map((k) => [k, (c.cupos || {})[k]]).filter(([, x]) => x && Number.isFinite(x.tope) && Number.isFinite(x.hasta) && x.hasta > Date.now());
      const cup = cu.length ? 'cupos: ' + cu.map(([k, x]) => x.tope + (k === 'video' ? ' vid' : k === 'imagen' ? ' img' : ' en total')).join(' · ') : '';
      // (0.7.2 T8, §2.9) la cuenta Ultra (el LP a 0 créditos: va primera para los videos al cambiar de cuenta)
      const det = c.no_esta ? 'no está en el perfil de Chrome' : [c.ultra ? 'Ultra · 0 créditos' : '', ...lim, mod, cup, c.idioma || '',
        c.saldo == null ? 'saldo sin leer' : c.saldo + ' ' + (c.unidad || 'puntos') + (c.estimado ? ' (estimado)' : ''),
        c.renueva && 'se renuevan ' + c.renueva, pr ? 'proyecto …' + String(pr).slice(-6) : 'sin proyecto'].filter(Boolean).join(' · ');
      d.textContent = (run.cuenta === e ? '▸ ' : '  ') + CF.usuario(e) + ': ' + det;
      if (c.no_esta) d.className = 'mal';
      else if (run.cuenta === e) d.className = 'actual';   // (revisión UI 05-11) la de esta pestaña se lee primero
      caja.appendChild(d);
    }
    caja.title = 'Resolución mínima del video: ' + res;
  }
  // cartel fijo arriba, con pocas palabras: ROJO = freno de cuenta (texto EXACTO de Flow + hora + Seguir) · ÁMBAR =
  // pausa automática (Seguir) y/o dudosos (se resuelven tocando su fila).
  // (0.7.2 T1, BRIEF §2.13) el ámbar de una pausa sale de run.cartel = {corto, largo, flow, t, clave, soloPanel} (lo escribe quien
  // pausa): «⏸ <corto> · HH:MM», el «texto de Flow» y el motivo largo VISIBLE (hasta LARGO_CARTEL); Seguir del panel vale siempre.
  // La pausa que pidió Leandro (soloPanel = CF.SOLO_PANEL_PAUSA, sin cartel) NO lleva cartel. Una pausa sólo-panel sin cartel (0.7.1,
  // un estado viejo) cae al parseo de antes. (0.7.2 T3) run.bloqueo (inusual / límite esperando su reintento) = ámbar con el estado
  const LARGO_CARTEL = 160;
  const recortar = (s, n) => (s.length > n ? s.slice(0, n - 1).trimEnd() + '…' : s);
  const horaMs = (ms) => (Number.isFinite(ms) ? CF.hora(new Date(ms)).slice(11, 16) : '');
  function filaBloqueo(b) {
    const quien = b.cuenta ? CF.usuario(b.cuenta) : '';
    // (0.7.2 T3, revisión T1-T3 #4) en su PAUSA final nadie reintenta: espera a Leandro (sin hora ni «Reintento sola»)
    const enPausa = b.fase === 'pausa';
    const paso = enPausa ? 'pausa (espera tu Seguir)' : b.fase === 'enfriando' ? 'enfrío ' + (b.k || 1) + '/' + (b.n || 3) : b.fase === 'avisado' ? 'aviso' : 'reintento ' + (b.k || 1) + '/' + (b.n || 3);
    const cuando = enPausa ? '' : horaMs(b.ms);
    const tit = (b.clase === 'limite' ? '⏳ Límite de uso' : '⚠ Actividad inusual') + (quien ? ' · ' + quien : '')
      + (b.clase === 'limite' && b.tipo ? ' · ' + (b.tipo === 'video' ? 'videos' : 'imágenes') : '') + ' · ' + paso + (cuando ? ' a las ' + cuando : '');
    return { tit, flow: b.flow || '', acc: enPausa ? 'Mirá Flow y tocá Seguir' : 'Reintento sola · Seguir = mandá ya', boton: true, ayuda: b.msg || tit };
  }
  function pintarCartel(frenoCuenta, run, dudosos) {
    const filas = [];
    if (frenoCuenta) {
      filas.push({ tit: '⛔ Frenó' + (frenoCuenta.t ? ' · ' + hhmm(frenoCuenta.t) : ''), flow: frenoCuenta.texto || '',
        acc: 'Mirá Flow antes de seguir', boton: true, ayuda: frenoCuenta.motivo || '' });
    } else {
      const ct = run.cartel && typeof run.cartel === 'object' ? run.cartel : null;
      const bq = run.bloqueo && typeof run.bloqueo === 'object' && run.bloqueo.fase && run.bloqueo.fase !== 'libre' ? run.bloqueo : null;
      if (bq && !(run.estado === 'pausa' && ct)) filas.push(filaBloqueo(bq));
      else if (run.estado === 'pausa' && ct) {
        if (!(ct.clave === 'mano' && dudosos.length)) {   // la pausa ES un dudoso: queda su fila (no se repite)
          const largo = String(ct.largo || '');
          filas.push({ tit: '⏸ ' + (ct.corto || 'Pausa') + (ct.t ? ' · ' + hhmm(ct.t) : ''), flow: ct.flow || '', largo: recortar(largo, LARGO_CARTEL),
            acc: 'Mirá Flow y tocá Seguir', boton: true, ayuda: largo });
        }
      } else if (!ct && run.soloPanel && run.soloPanel !== CF.SOLO_PANEL_PAUSA) {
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
      if (f.largo) { const l = document.createElement('div'); l.className = 'largo'; l.textContent = f.largo; d.appendChild(l); }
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
    const { cola, prog = {}, run = {}, log = [], cfg = {}, opciones, resumen, puente, frenoCuenta, claudeElige, cuentas = {}, otraInstancia } =
      await S.get(['cola', 'prog', 'run', 'log', 'cfg', 'opciones', 'resumen', 'puente', 'frenoCuenta', 'claudeElige', 'cuentas', 'otraInstancia']);
    const ce = $('claudeElige');
    ce.textContent = 'Claude elige: ' + (claudeElige ? 'sí' : 'no');
    ce.setAttribute('aria-pressed', String(!!claudeElige));
    const pu = $('puente');
    pu.textContent = otraInstancia ? 'puente: otra Cola Flow' : puente && puente.ok ? 'puente ✓' : 'puente apagado';   // (0.7.1) 409
    pu.className = 'chip' + (puente && puente.ok && !otraInstancia ? ' on' : '');
    pu.title = (otraInstancia && otraInstancia.msg) || (puente && puente.error) || '';
    pintarCuentas(cfg, run, cuentas, otraInstancia);
    $('aLaVez').value = String(cfg.aLaVez || V.a_la_vez || 3);
    $('avisos').checked = cfg.avisos !== false;
    const bv = $('bajarVideos');
    bv.textContent = 'Bajar videos: ' + (cfg.bajarVideos !== false ? 'sí' : 'no');   // (0.7.1 parte B) prendido por defecto
    bv.setAttribute('aria-pressed', String(cfg.bajarVideos !== false));

    const vivo = CF.corriendo(run);
    let est = run.estado || 'inactivo';
    if (['corriendo', 'espera', 'pausa'].includes(est) && !CF.vivo(run)) est = 'cortado';
    const nombre = {
      inactivo: cola ? 'Lista cargada: Empezar' : 'Pegá bloques y Cargar', corriendo: 'Corriendo',
      espera: run.mano ? 'Falta tu mano' : 'Esperando', pausa: 'En pausa', frenado: 'Frenada', terminado: 'Terminó',
      cortado: 'Se cortó: recargá la pestaña de Flow y Seguir',
    }[est] || est;
    const e = $('estado');
    // con freno de cuenta, el detalle está en el cartel · (revisión UI 05-11) la palabra del estado y el motivo van en
    // dos renglones; el «: » queda sólo para el lector de pantalla, así textContent sigue siendo «En pausa: …»
    const det = run.msg && !frenoCuenta ? run.msg : '';
    e.textContent = '';
    const pe = (c, t) => { const s = document.createElement('span'); s.className = c; s.textContent = t; e.appendChild(s); };
    pe('nombre', nombre);
    if (det) { pe('sep', ': '); pe('motivo', det); }
    e.className = 'estado' + (est === 'espera' ? ' espera' : est === 'frenado' && run.msg ? ' frenado' : '') + ' est-' + est + (run.msg ? ' con-msg' : '');
    document.body.classList.toggle('vivo', vivo);   // (revisión UI 05-11) con la corrida viva Cargar está apagado: la caja se achica
    $('empezar').disabled = vivo || !cola;
    $('pausa').disabled = !vivo || run.estado === 'pausa';
    $('seguir').disabled = vivo ? !(run.estado === 'pausa' || run.mano) : !cola;
    $('frenar').disabled = !vivo;
    for (const id of ['cargar', 'vaciar', 'guardarCuentas']) if ($(id)) $(id).disabled = vivo;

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
      ? `${resumen.final ? 'Final' : 'Hasta ahora'}: ${resumen.listos.length} listos` +   // (revisión UI 05-11) sin los «0 …», coma decimal
        (resumen.errores.length ? ` · ${resumen.errores.length} con error` : '') + (resumen.esperan.length ? ` · ${resumen.esperan.length} esperan` : '') +
        (resumen.parados.length ? ` · ${resumen.parados.length} parados` : '') +
        (resumen.minutos ? ` · ${String(resumen.minutos).replace('.', ',')} min` +
          (resumen.clips ? ` · ${(resumen.minutos / resumen.clips).toFixed(1).replace('.', ',')} min/${resumen.unidad === 'imagen' ? 'imagen' : 'clip'}` : '') : '')   // (BAJA 5)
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
      // (0.7.2 T1) también «pendiente» con su reintento (pasajero) o su espera de límite: CF.estadoTexto dice cuándo
      const conTexto = es === 'en curso' || (es === 'pendiente' && (p.reintento || p.limite));
      parte('es', (p.rechazo && es === 'error' ? 'rechazado' : conTexto ? CF.estadoTexto(p, it) : ESTADOS[es] || es) + (n ? ' ' + n : ''));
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
    $('cuentasCfg').value = CF.cuentasDe(cfg).join(', ');   // (0.7.1 parte B)
    $('resMin').value = CF.RESOLUCIONES.includes(cfg.resolucionMinima) ? cfg.resolucionMinima : '360p';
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
