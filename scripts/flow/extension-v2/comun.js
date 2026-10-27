// Cola Flow v2 — lo COMPARTIDO entre panel, service worker y content script (y las pruebas con node).
// Lee lo que pega Leandro (B-ROLL FACTORY · UGC IA), carga listas en chrome.storage.local y define los estados.
// Sin LLM: sólo reglas de texto. Si un bloque no se entiende, se marca y NO se corre.
(function (G) {
  'use strict';
  const CF = {};

  // ---------------------------------------------------------------- estados
  CF.ACTIVOS = ['corriendo', 'espera', 'pausa'];                       // run.estado con una corrida viva
  CF.SALTEAR = ['hecho', 'salteado', 'saltear', 'en disco', 'inválido']; // el ítem no se corre
  CF.CAMPOS = ['id', 'pieza', 'carpeta', 'tipo', 'prompt_imagen', 'prompt_video', 'depende_de', 'derivada_de',
    'destino', 'titulo'];
  CF.vivo = (run) => !!run && Date.now() - (run.vivo || 0) < 90e3;
  CF.corriendo = (run) => !!run && CF.ACTIVOS.includes(run.estado) && CF.vivo(run);

  // ---------------------------------------------------------------- texto
  CF.sinTildes = (s) => String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  // (26-10 v2c H8) tambien pliega apostrofos y comillas tipograficas (U+2018 U+2019 U+201B U+02BC U+00B4, la comilla inversa y U+201C U+201D): Verify it's you == verify it's you
  CF.norm = (s) => CF.sinTildes(s).replace(/[\u2010-\u2015\u2212]/g, '-').replace(/[\u2018\u2019\u201b\u02bc\u00b4`]/g, "'").replace(/[\u201c\u201d]/g, '"').toLowerCase().replace(/\s+/g, ' ').trim();
  const VACIAS = new Set(('ugc iphone shot close up closeup close-up macro cinematic static camera slow push in de la el ' +
    'los las un una unos unas y con sin del al en por para que se su sus a the an and of to with on at by is are it ' +
    'in no text dialogue plano medio corte render 3d estilo style shot. luz dia day light mujer hombre woman man ' +
    'argentina argentino argentinian anos years old audioline ugc, female male').split(' '));
  // «Mujer argentina 52 años sentada a la mesa» → «sentada-mesa»… (máx 3 palabras con contenido)
  CF.slug = (texto, max = 3) => {
    const ws = CF.sinTildes(texto).toLowerCase().replace(/\[[^\]]*\]/g, ' ').match(/[a-z0-9]+/g) || [];
    const buenas = ws.filter((w) => w.length > 2 && !VACIAS.has(w) && !/^\d+$/.test(w));
    return (buenas.length ? buenas : ws).slice(0, max).join('-').slice(0, 28).replace(/-+$/, '') || 'x';
  };
  const p2 = (n) => String(n).padStart(2, '0');
  CF.sello = (d = new Date()) => `${d.getFullYear()}-${p2(d.getMonth() + 1)}-${p2(d.getDate())}_${p2(d.getHours())}${p2(d.getMinutes())}`;
  CF.selloCompacto = (s) => String(s).replace(/-/g, '').replace('_', '-');   // 2026-10-26_1330 → 20261026-1330
  CF.hora = (d = new Date()) => `${d.getFullYear()}-${p2(d.getMonth() + 1)}-${p2(d.getDate())} ${p2(d.getHours())}:${p2(d.getMinutes())}:${p2(d.getSeconds())}`;

  // carpeta dentro de Descargas: «H29/ad2», «H29\ad2», «C:\Users\…\Downloads\H29\ad2» → «H29/ad2»
  CF.carpetaLimpia = (c) => {
    let s = String(c || '').trim().replace(/\\/g, '/').replace(/^["']|["']$/g, '');
    if (!s) return { ok: true, carpeta: '' };
    const i = s.toLowerCase().lastIndexOf('/downloads/');
    if (i >= 0) s = s.slice(i + '/downloads/'.length);
    else if (/^downloads\//i.test(s)) s = s.slice('downloads/'.length);
    if (/^[a-z]:/i.test(s) || s.startsWith('/')) return { ok: false, error: 'La carpeta va dentro de Descargas (ej. H29/ad2)' };
    const partes = s.split('/').map((x) => x.trim().replace(/[<>:"|?*\u0000-\u001f]/g, '')).filter((x) => x && x !== '.' && x !== '..');
    s = partes.join('/');
    if (/(^|\/)_variantes$/i.test(s)) return { ok: false, error: '«_variantes» es de la cola: elegí otra carpeta' };
    return { ok: true, carpeta: s };
  };

  // ---------------------------------------------------------------- B-ROLL FACTORY
  // Bloques = «Nanobanana Pro: <imagen>» + «Veo 3.1: <video>» (el formato de la tool de Flow). Un renglón sin rótulo
  // sigue el prompt de arriba; antes del 1.er rótulo de un bloque es su TÍTULO (sirve para el nombre del archivo).
  // «[4s]» / «[6s]» / «[8s]» en la línea de Veo = duración de ese bloque (si no, 4 s).
  const R_IMG = /^\s*(?:[-*•]\s*)?(?:\d+\s*[.)-]\s*)?(nano\s*-?\s*banana(?:\s*(?:pro|2(?:\.1)?|lite))*)\s*[:：]\s*(.*)$/i;
  const R_VID = /^\s*(?:[-*•]\s*)?(?:\d+\s*[.)-]\s*)?(veo(?:\s*3(?:\.\d)?)?(?:\s*-?\s*(?:lite|fast|quality))?)\s*[:：]\s*(.*)$/i;
  const R_DUR = /\[\s*([468])\s*(?:s|seg|sec)?\s*\]/i;
  const limpiar = (s) => String(s || '').replace(/\u00a0/g, ' ').replace(/[ \t]+/g, ' ').trim();
  function sacarDur(t) {
    const m = R_DUR.exec(t);
    return m ? { texto: limpiar(t.replace(R_DUR, ' ')), dur: m[1] + ' s' } : { texto: limpiar(t), dur: null };
  }
  CF.leerBroll = (texto) => {
    const lineas = String(texto || '').replace(/\r\n?/g, '\n').split('\n');
    const bloques = [];
    const invalidos = [];
    let b = null;          // bloque en armado
    let cur = null;        // 'img' | 'vid' | null
    let titulo = [];
    let blanco = false;
    const cerrar = () => {
      if (!b) return;
      const n = bloques.length + invalidos.length + 1;
      const img = limpiar(b.img.join(' '));
      const v = sacarDur(b.vid.join(' '));
      if (!img || !v.texto) {
        invalidos.push({ n, motivo: !img ? 'falta «Nanobanana Pro:»' : 'falta «Veo 3.1:»', muestra: (img || v.texto).slice(0, 60) });
      } else {
        bloques.push({ n, titulo: limpiar(b.titulo), prompt_imagen: img, prompt_video: v.texto, dur: v.dur });
      }
      b = null;
      cur = null;
    };
    for (const raw of lineas) {
      const l = raw.replace(/\u00a0/g, ' ');
      if (!l.trim()) { blanco = true; if (cur) cur = null; continue; }
      let m;
      if ((m = R_IMG.exec(l))) {
        if (b && (b.img.length || b.vid.length)) cerrar();
        if (!b) b = { titulo: titulo.join(' '), img: [], vid: [] };
        titulo = [];
        b.img.push(m[2]);
        cur = 'img';
      } else if ((m = R_VID.exec(l))) {
        if (!b) { b = { titulo: titulo.join(' '), img: [], vid: [] }; titulo = []; }
        else if (b.vid.length) cerrar(), (b = { titulo: '', img: [], vid: [] });
        b.vid.push(m[2]);
        cur = 'vid';
      } else if (cur && !blanco) {
        (cur === 'img' ? b.img : b.vid).push(l);
      } else {
        if (b && b.img.length && b.vid.length) cerrar();   // texto suelto después de un bloque completo = título del que sigue
        titulo.push(limpiar(l));
        cur = null;
      }
      blanco = false;
    }
    cerrar();
    return { bloques, invalidos };
  };

  // ---------------------------------------------------------------- UGC IA
  // Un párrafo = un prompt de Veo de 8 s YA HECHO («[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "…" …»).
  // Se quita un «Veo 3.1:» adelante. Renglón «Imagen: <nombre>» = imagen de ESE bloque; un párrafo que sea sólo
  // «Imagen: <nombre>» cambia la imagen de los que siguen. Un párrafo sin «[…]» ni «Audioline» no se corre (guión crudo).
  const R_IMAGEN = /^\s*imagen\s*[:：]\s*(.+)$/i;
  const R_VEO_PRE = /^\s*veo(?:\s*3(?:\.\d)?)?(?:\s*-?\s*(?:lite|fast|quality))?\s*[:：]\s*/i;
  CF.leerUgc = (texto) => {
    const parrafos = String(texto || '').replace(/\r\n?/g, '\n').split(/\n\s*\n/).map((p) => p.trim()).filter(Boolean);
    const bloques = [];
    const invalidos = [];
    let imagenDesde = null;
    let n = 0;
    for (const p of parrafos) {
      let imagen = null;
      const resto = [];
      for (const l of p.split('\n')) {
        const m = R_IMAGEN.exec(l.replace(/\u00a0/g, ' '));
        if (m) imagen = limpiar(m[1]); else if (l.trim()) resto.push(l);
      }
      if (!resto.length) { if (imagen) imagenDesde = imagen; continue; }   // «Imagen: X» suelto = desde acá
      n++;
      const d = sacarDur(resto.join(' ').replace(R_VEO_PRE, ''));
      const t = d.texto.replace(R_VEO_PRE, '');
      if (!/^\[/.test(t) && !/audioline\s*:/i.test(t)) {
        invalidos.push({ n, motivo: 'no parece un bloque de Veo (falta «[UGC…]» o «Audioline:»)', muestra: t.slice(0, 60) });
        continue;
      }
      const al = /audioline\s*:\s*["“«]?([^"”»]+)/i.exec(t);
      bloques.push({ n, prompt_video: t, dur: d.dur, imagen: imagen || imagenDesde, titulo: al ? limpiar(al[1]).slice(0, 80) : '' });
    }
    return { bloques, invalidos };
  };

  // ---------------------------------------------------------------- etiquetas cortas (insignias / panel)
  CF.etiqueta = (it) => {
    const id = String(it && it.id || '');
    let m;
    if ((m = /^(bf|ugc)-(\d+)/.exec(id))) return (m[1] === 'bf' ? 'B' : 'U') + m[2];
    const s = id.replace(/^c\d+-/, '');
    if (/^IMG-./.test(s)) return s.slice(0, 8);   // (lente nombres) c6-IMG-Cocina / c6-IMG-Patio: «IMG» a secas era igual para todas las imágenes de la tanda
    return (s.split('-')[0] || s).slice(0, 8);
  };

  // ---------------------------------------------------------------- cargar listas (panel y puente)
  const leer = async (S, ks) => S.get(ks);
  const terminal = (p) => CF.SALTEAR.includes((p || {}).estado);
  const vuela = (g) => !!g && !!g.llegada && !g.completo;   // una generación enviada que todavía no terminó
  const sinLlegada = (g) => !!g && !!g.clic && !g.llegada;   // el clic salió (o pudo salir) y no se vieron sus tarjetas
  // (hallazgo 2) ¿el ítem tiene un envío SIN COMPLETAR? Vale con la corrida viva o frenada: nunca se resetea uno así
  CF.sinCompletar = (p) => (vuela((p || {}).g_img) || vuela((p || {}).g_vid) ? 'está generando'
    : sinLlegada((p || {}).g_img) || sinLlegada((p || {}).g_vid) ? 'su envío pudo haber salido (dudoso)' : null);

  // cola.json de una tanda (+ estado.json opcional) — lo que la v1 cargaba desde el panel; en la v2 lo carga el puente
  // (H6) reemplazar la lista descartaría `prog`: un RECHAZADO (o DUDOSO) volvería a pendiente y el puente lo reenviaría.
  // Desde el puente (origen distinto de «panel») eso no pasa; la llamada directa del panel no trae origen.
  // (lente pausa) también un envío que SALIÓ y no se vio llegar (la recarga lo deja «en curso» hasta el próximo Seguir): borrarlo lo reenviaría
  const sueltaResueltos = (o, prog) => o.origen != null && o.origen !== 'panel'
    && Object.values(prog || {}).some((p) => p && (p.rechazo || p.estado === 'dudoso' || (!terminal(p) && CF.sinCompletar(p))));
  const ERR_RESUELTOS = { ok: false, error: 'hay rechazados/dudosos: los resuelve Leandro desde el panel' };

  // (27-10 v2g) ¿hay ALGO en vuelo? Recargar la extensión o subir una imagen va SÓLO sin nada: ni corrida viva corriendo
  // o esperando (tu mano, una elección, un dudoso), ni un envío generándose o dudoso, ni una subida, ni una descarga
  // pedida o en curso, ni un freno de cuenta. Lee lo que hay en chrome.storage → lista de motivos (vacía = se puede).
  CF.VIDA_NOMBRE_MS = 5 * 60e3;
  CF.ocupado = (o) => {
    const { run = {}, prog = {}, bajadas = {}, nombres = [], frenoCuenta = null, recarga = null, productoSubido = null } = o || {};
    const m = [];
    const ahora = Date.now();
    const corto = (s, n) => String(s || '').replace(/\s+/g, ' ').slice(0, n || 90);
    if (frenoCuenta) m.push('freno de cuenta puesto («' + corto(frenoCuenta.texto || frenoCuenta.motivo, 80) + '»): lo levanta Leandro, desde el panel');
    if (recarga && recarga.estado === 'pedida' && ahora - (recarga.t || 0) < 120e3) m.push('ya se está recargando la extensión');
    const vivo = CF.vivo(run || {});
    if (vivo && run.estado === 'corriendo') m.push('la corrida está corriendo (pausala y esperá a que termine lo que genera)');
    if (vivo && run.estado === 'espera') m.push((run.mano ? 'espera tu mano: ' : 'espera tu elección o un dudoso: ') + corto(run.msg));
    const porBajar = (p) => !!(p.g_vid && p.g_vid.completo && !p.g_vid.fallo && !p.vid_bajado);
    for (const [id, p] of Object.entries(prog || {})) {
      if (!p || typeof p !== 'object') continue;
      if (p.subiendo) { m.push(id + ': subiendo una imagen a Flow'); continue; }
      if (CF.SALTEAR.includes(p.estado)) continue;
      const sc = CF.sinCompletar(p);
      if (sc) { m.push(id + ': ' + sc); continue; }
      if (p.estado === 'dudoso') { m.push(id + ': dudoso (lo resuelve Leandro, desde el panel)'); continue; }
      if (vivo && run.estado === 'pausa' && !['error'].includes(p.estado) && porBajar(p)) m.push(id + ': listo para bajar (la pausa lo baja)');
    }
    for (const [proy, x] of Object.entries(productoSubido || {})) if (x && x.subiendo && ahora - (x.subiendo.t || 0) < 5 * 60e3) m.push('subiendo el producto (…' + String(proy).slice(-8) + ')');
    for (const [n, b] of Object.entries(bajadas || {})) if (b && b.estado === 'en curso' && ahora - (b.t || 0) < 30 * 60e3) m.push('descarga en curso: ' + String(n).split('/').pop());
    for (const n of nombres || []) if (n && ahora - (n.t || 0) < CF.VIDA_NOMBRE_MS) m.push('descarga pedida: ' + String(n.name).split('/').pop());
    return [...new Set(m)];
  };
  CF.CLAVES_OCUPADO = ['run', 'prog', 'bajadas', 'nombres', 'frenoCuenta', 'recarga', 'productoSubido'];

  CF.cargarCola = async (S, o) => {
    const { run, cola: previa, prog = {}, cfg = {} } = await leer(S, ['run', 'cola', 'prog', 'cfg']);
    if (CF.corriendo(run)) return { ok: false, error: 'Frená antes de cargar otra lista' };
    const set = {};
    let base = previa;
    let p = prog;
    const c = o.cola;
    if (c) {
      if (!Array.isArray(c.items) || !c.tanda) return { ok: false, error: 'eso no es una cola.json' };
      base = {
        origen: 'cola', tanda: c.tanda, corrida: CF.sello(), piezas: c.piezas || {}, cargada: CF.hora(),
        items: c.items.map((i) => {
          const it = Object.fromEntries(CF.CAMPOS.map((k) => [k, i[k] ?? null]));
          it.ruta = `${c.tanda}/${i.carpeta}/_variantes/${i.id}`;
          return it;
        }),
      };
      set.cola = base;
      if (!previa || previa.origen !== 'cola' || previa.tanda !== c.tanda || o.reemplazar) {
        if (sueltaResueltos(o, prog)) return ERR_RESUELTOS;
        p = {};
        // (H14) la pausa «sólo panel» sobrevive a cargar otra lista (si no, con la pestaña muerta el puente podía Empezar)
        Object.assign(set, { prog: p, log: [], run: { estado: 'inactivo', msg: '', ...(run && run.soloPanel ? { soloPanel: run.soloPanel } : {}) }, resumen: null, opciones: null });
      }
    }
    if (!base || base.origen !== 'cola') return { ok: false, error: 'Cargá también la cola.json' };
    let enDisco = 0;
    if (o.estado && typeof o.estado === 'object') {
      for (const [id, e] of Object.entries(o.estado)) {
        if (!e || typeof e !== 'object') continue;
        const ks = (e.variantes || []).map((v) => /__v(\d+)/.exec(String(v))).filter(Boolean).map((m) => +m[1]);
        const q = { ...(p[id] || {}) };
        q.k0 = Math.max(q.k0 || 0, ...ks, 0);
        if (['bajado', 'elegido'].includes(e.estado) && q.estado !== 'hecho') { q.estado = 'en disco'; enDisco++; }
        p[id] = q;
      }
      set.prog = p;
    }
    if (o.pieza !== undefined) set.cfg = { ...cfg, filtroPieza: o.pieza || '' };
    await S.set(set);
    const piezas = [...new Set(base.items.map((i) => i.pieza))];
    return { ok: true, lista: base.tanda, items: base.items.length, piezas, enDisco, pieza: o.pieza || '' };
  };

  // B-ROLL FACTORY / UGC IA pegados. Si la lista actual es «pegada» y no terminó, SE SUMA (así B-ROLL + UGC corren
  // juntos «a la vez»); si terminó (o no hay), arranca una lista nueva con su sello. Una cola de tanda se reemplaza
  // sólo con «reemplazar».
  CF.cargarPegado = async (S, o) => {
    const tipo = o.tipo === 'ugc' ? 'ugc' : 'broll';
    const { run, cola: previa, prog = {} } = await leer(S, ['run', 'cola', 'prog']);
    if (CF.corriendo(run)) return { ok: false, error: 'Frená antes de cargar' };
    const lc = CF.carpetaLimpia(o.carpeta);
    if (!lc.ok) return lc;
    const leido = tipo === 'ugc' ? CF.leerUgc(o.texto) : CF.leerBroll(o.texto);
    if (!leido.bloques.length) {
      return { ok: false, error: leido.invalidos.length ? 'Ningún bloque sirve: ' + leido.invalidos.map((i) => i.n + ' ' + i.motivo).join(' · ') : 'Pegá los bloques primero', invalidos: leido.invalidos };
    }
    if (previa && previa.origen === 'cola' && !o.reemplazar) {
      return { ok: false, error: 'Hay una cola de tanda (' + previa.tanda + ') cargada', pedirReemplazo: true };
    }
    const sigue = previa && previa.origen === 'pegado' && previa.items.some((i) => !terminal(prog[i.id]));
    if (!sigue && sueltaResueltos(o, prog)) return ERR_RESUELTOS;
    const cola = sigue ? { ...previa, items: previa.items.slice() } : { origen: 'pegado', tanda: '', corrida: CF.sello(), cargada: CF.hora(), piezas: {}, items: [] };
    const base = lc.carpeta || `COLA-FLOW/${cola.corrida}`;
    const pref = tipo === 'ugc' ? 'ugc' : 'bf';
    let num = Math.max(0, ...cola.items.map((i) => (new RegExp('^' + pref + '-(\\d+)').exec(i.id) || [0, 0])[1] * 1));
    const firma = (a, b) => CF.norm(a) + '|' + CF.norm(b);
    const ya = new Set(cola.items.map((i) => firma(i.prompt_imagen, i.prompt_video)));
    const ids = [];
    let duplicados = 0;
    const producto = ['siempre', 'nunca'].includes(o.producto) ? o.producto : 'auto';
    for (const b of leido.bloques) {
      const f = firma(tipo === 'ugc' ? null : b.prompt_imagen, b.prompt_video);
      if (ya.has(f)) { duplicados++; continue; }
      ya.add(f);
      num++;
      const id = `${pref}-${p2(num)}-${CF.slug(b.titulo || (tipo === 'ugc' ? b.prompt_video.replace(/^\[[^\]]*\]\s*/, '') : b.prompt_imagen))}`;
      const it = {
        id, pieza: base, carpeta: base, tipo: tipo === 'ugc' ? 'video_aroll' : 'video_broll',
        prompt_imagen: tipo === 'ugc' ? null : b.prompt_imagen, prompt_video: b.prompt_video,
        depende_de: [], derivada_de: null, destino: null, titulo: b.titulo || null,
        ruta: `${base}/${id}`, base, origen: tipo, bloque: b.n, dur: b.dur || null, producto,
      };
      if (tipo === 'broll') it.modelo_imagen = o.modeloImagen || null;
      else {
        it.modo = o.modo === 'Fotogramas' ? 'Fotogramas' : 'Ingredientes';
        it.imagen = b.imagen ? { titulo: b.imagen } : o.subida ? { subida: true } : o.imagen ? { titulo: String(o.imagen).trim() } : null;
        if (!it.imagen) return { ok: false, error: 'UGC: falta la imagen (nombre en Flow o Subir)' };
      }
      cola.items.push(it);
      ids.push(id);
    }
    if (!ids.length) return { ok: false, error: 'Esos bloques ya estaban en la lista', duplicados };
    const set = { cola };
    // (H14) igual que en cargarCola: la pausa «sólo panel» no se pierde al empezar una lista nueva
    if (!sigue) Object.assign(set, { prog: {}, log: [], run: { estado: 'inactivo', msg: '', ...(run && run.soloPanel ? { soloPanel: run.soloPanel } : {}) }, resumen: null, opciones: null, cfg: { ...((await leer(S, 'cfg')).cfg || {}), filtroPieza: '' } });
    await S.set(set);
    return { ok: true, lista: sigue ? 'sumada' : 'nueva', corrida: cola.corrida, carpeta: base, nuevos: ids.length, ids, duplicados, invalidos: leido.invalidos, items: cola.items.length };
  };

  // «reintentar sólo estas filas»: deja pendientes esos ítems (la numeración __vK sigue). Si ya tenía la imagen
  // elegida (b-roll), reintenta desde el VIDEO salvo «todo».
  // (H6) o.origen: un clip RECHAZADO por Flow (prog.rechazo) lo reintenta SÓLO Leandro, desde el panel; si no, va a `no`
  CF.reintentar = async (S, o) => {
    const { cola, prog = {} } = await leer(S, ['cola', 'prog']);
    if (!cola) return { ok: false, error: 'No hay lista' };
    const malos = ['error', 'parado', 'inválido'];   // 'en curso' y 'dudoso' NO: tienen (o pudieron tener) un envío vivo
    const ids = o.fallados ? cola.items.filter((i) => malos.includes((prog[i.id] || {}).estado)).map((i) => i.id) : (o.items || []);
    const hechos = [];
    const no = [];
    for (const id of ids) {
      const it = cola.items.find((i) => i.id === id);
      if (!it) { no.push(id + ' (no está)'); continue; }
      const p = prog[id] || {};
      if (p.rechazo && o.origen !== 'panel') { no.push(id + ' (rechazado por Flow: lo reintenta Leandro desde el panel)'); continue; }
      const sc = CF.sinCompletar(p);
      if (sc) { no.push(id + ' (' + sc + ')'); continue; }
      const k0 = Math.max(p.k0 || 0, ...Object.values(p.bajados || {}).map((a) => +((/__v(\d+)/.exec(a) || [0, 0])[1])));
      const q = { k0 };
      if (!o.todo && it.tipo === 'video_broll' && p.elegida) Object.assign(q, { elegida: p.elegida, fase: 'elegida', t_inicio: p.t_inicio, t_img_enviada: p.t_img_enviada, t_img_listas: p.t_img_listas, t_elegida: p.t_elegida, puntos_imagen: p.puntos_imagen });
      // lo YA GENERADO y sin bajar se conserva (se baja o se elige, no se vuelve a generar), salvo «todo» o rechazo
      if (!o.todo && p.g_vid && p.g_vid.completo && !p.g_vid.fallo && !p.vid_bajado && (p.elegida || it.tipo !== 'video_broll')) Object.assign(q, { g_vid: p.g_vid, fase: 'vid_lista', bajados: p.bajados, bajando: p.bajando, t_vid_enviada: p.t_vid_enviada, t_vid_listos: p.t_vid_listos, puntos_video: p.puntos_video, ...(p.elegida ? { elegida: p.elegida } : {}) });
      if (!o.todo && p.g_img && p.g_img.completo && !p.g_img.fallo && !p.elegida) Object.assign(q, { g_img: p.g_img, fase: 'img_lista', t_inicio: p.t_inicio, t_img_enviada: p.t_img_enviada, t_img_listas: p.t_img_listas, puntos_imagen: p.puntos_imagen });
      if (p.ref_aprendida) q.ref_aprendida = p.ref_aprendida;
      prog[id] = q;
      hechos.push(id);
    }
    await S.set({ prog });
    return { ok: true, reintentar: hechos, no };
  };

  // clic en una fila: pendiente ↔ saltear · espera/parado/error/hecho → pendiente de nuevo (K sigue: no pisa nada)
  // (H6) origen: un clip RECHAZADO por Flow lo toca SÓLO Leandro, desde el panel
  CF.alternar = async (S, id, origen) => {
    const { cola, prog = {} } = await leer(S, ['cola', 'prog']);
    if (!cola || !cola.items.some((i) => i.id === id)) return { ok: false, error: (id || '?') + ' no está en la lista' };
    const p = prog[id] || {};
    if (p.rechazo && origen !== 'panel') return { ok: false, error: id + ': Flow lo rechazó; lo reintenta o saltea Leandro desde el panel (mirá Flow)' };
    const sc = CF.sinCompletar(p);
    if (sc === 'está generando') return { ok: false, error: 'Ese ítem está generando: esperá a que termine' };
    const k0 = Math.max(p.k0 || 0, ...Object.values(p.bajados || {}).map((a) => +((/__v(\d+)/.exec(a) || [0, 0])[1])));
    // un DUDOSO nunca vuelve a «pendiente» de un toque: 1.º toque = saltear (2.º = pendiente → se reenvía)
    prog[id] = (p.estado || 'pendiente') === 'pendiente' || sc || p.estado === 'dudoso' ? { k0, estado: 'saltear' } : { k0 };
    if (p.ref_aprendida) prog[id].ref_aprendida = p.ref_aprendida;
    await S.set({ prog });
    return { ok: true, item: id, estado: prog[id].estado || 'pendiente' };
  };

  CF.ajustarCfg = async (S, o) => {
    const cfg = (await leer(S, 'cfg')).cfg || {};
    const rango = (r) => (Array.isArray(r) && r.length === 2 && r.every((x) => Number.isFinite(+x)) && +r[0] <= +r[1] ? [+r[0], +r[1]] : null);
    if (o.a_la_vez !== undefined) { const k = Math.round(+o.a_la_vez); if (k >= 1 && k <= 3) cfg.aLaVez = k; else return { ok: false, error: 'a la vez: 1 a 3' }; }
    if (o.pausa_envio !== undefined) { const r = rango(o.pausa_envio); if (!r) return { ok: false, error: 'pausa_envio: [desde, hasta]' }; cfg.pausaEnvio = r; }
    if (o.pausa_accion !== undefined) { const r = rango(o.pausa_accion); if (!r) return { ok: false, error: 'pausa_accion: [desde, hasta]' }; cfg.pausaAccion = r; }
    if (o.modelo_imagen !== undefined) cfg.modeloImagen = String(o.modelo_imagen || '');
    if (o.modelo_video !== undefined) cfg.modeloVideo = String(o.modelo_video || '');
    if (o.producto !== undefined) cfg.producto = ['siempre', 'nunca'].includes(o.producto) ? o.producto : 'auto';
    if (o.avisos !== undefined) cfg.avisos = !!o.avisos;
    if (o.pieza !== undefined) cfg.filtroPieza = String(o.pieza || '');
    await S.set({ cfg });
    return { ok: true, cfg };
  };

  G.ColaFlow = CF;
  if (typeof module !== 'undefined' && module.exports) module.exports = CF;
})(typeof self !== 'undefined' ? self : globalThis);
