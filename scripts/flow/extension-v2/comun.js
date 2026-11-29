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
    'destino', 'titulo', 'bajar',   // (0.7.2.13) bajar: true = esta imagen elegida se baja (por defecto queda en Flow)
    // (0.7.2.18, 13-11) la cola desde el doc (cola.py --doc): ren = nombre que se le pone en Flow a la elegida · adjuntos = por
    // nombre («Buscar activos») · iniciar = el fotograma «Iniciar» por nombre · copias (a-roll 2, b-roll 1, pizarra 1) ·
    // modelo ('lp' | 'omni') · dur ('8 s' | '10 s')
    'ren', 'adjuntos', 'iniciar', 'copias', 'modelo', 'dur', 'etiqueta',
    // (23-11, FORMATOS-13: todos los Omni salieron en Fotogramas) modo = 'Ingredientes' en un Omni (CF.modoVideo, regla H77) · ingredientes
    // = la lista que trae una cola hecha a mano en vez de `adjuntos` (CF.adjuntosDe la pasa a adjuntos). Antes se perdían al cargar
    'modo', 'ingredientes',
    // (23-11, CHIARA ch-IMG-CHIARA: pidió «Nano Banana Pro» y salió con 2.1, el default) el modelo de imagen POR ÍTEM: se perdía al
    // cargar la cola (sólo la lista pegada lo copiaba). Lo leen modeloImagenPara / modelosDe / modeloNoOfrecido (content.js)
    'modelo_imagen',
    // (29-11, HERRAMIENTA Chiara) calidad_imagen POR ÍTEM («Medio» del Nivel de pensamiento de 2.1): calidadImagen (content.js) la lee
    // del ítem, pero sin esto se perdía al cargar la cola y quedaba la de selectores
    'calidad_imagen',
    // (27-11 LAUCA) animar_imagen: true = b-roll que anima una imagen YA elegida (❤ de Leandro) por depende_de/iniciar → Fotogramas
    'animar_imagen'];
  const nomAdj = (s) => CF.norm(String(s || '').replace(/\.(png|jpe?g|webp)$/i, ''));   // sin «.png»: como itemDeAdjunto (content.js)
  // (23-11) los adjuntos de un ítem de la cola: `adjuntos` si trae; si no, `ingredientes` SIN el `iniciar` (enviarVideo ya lo pone
  // como «la imagen de la pieza»; comparado sin «.png», como itemDeAdjunto). Test: verificar/test_aroll_ingredientes.py
  CF.adjuntosDe = (i) => {
    if (Array.isArray(i && i.adjuntos) && i.adjuntos.length) return i.adjuntos;
    const ing = Array.isArray(i && i.ingredientes) ? i.ingredientes.filter((n) => typeof n === 'string' && n.trim()) : [];
    if (!ing.length) return (i && i.adjuntos) ?? null;
    return ing.filter((n) => !i.iniciar || nomAdj(n) !== nomAdj(i.iniciar));
  };
  // (23-11, CHIARA ch-B1..B10, en vivo 2 veces) «LA IMAGEN DE LA PIEZA»: la que enviarImagen / enviarVideo ponen ANTES de los adjuntos
  // → {id (el ítem de la cola, o null si va por nombre), nombre (su `ren` / el `iniciar`)} o null. Imagen: su derivada_de · video
  // (refVideo, mismo orden): el `iniciar` por nombre si no es el `ren` de una dependencia; si no, depende_de[0] · b-roll / UGC: null
  // (su imagen no es de la cola). Única fuente: refVideo (content.js) y CF.adjuntosSinLaPieza
  CF.imagenDeLaPieza = (i, items) => {
    if (!i) return null;
    const lista = (Array.isArray(items) ? items : []).filter((o) => o && typeof o === 'object');
    const deLaCola = (id) => { const o = lista.find((x) => x.id === id); return { id, nombre: (o && o.ren) || null }; };
    if (i.tipo === 'imagen') return i.derivada_de ? deLaCola(i.derivada_de) : null;
    if (i.tipo === 'video_broll') return null;
    const deps = Array.isArray(i.depende_de) ? i.depende_de : [];
    if (i.iniciar && !lista.some((o) => o.ren === i.iniciar && deps.includes(o.id))) return { id: null, nombre: i.iniciar };
    if (i.origen === 'ugc' || !deps[0]) return null;
    return deLaCola(deps[0]);
  };
  // (23-11, CHIARA) los adjuntos SIN la imagen de la pieza: la madre que entra por depende_de[0] (sin `iniciar`) y además viene en
  // `ingredientes`/`adjuntos` se ponía 2 veces; la 2.ª, la lista de Flow ya no la ofrece (está en la petición) → la mano «No encuentro
  // «CH MADRE FAMILIA»… agregalo vos» con la tarjeta ahí. Misma causa que H77 (15-11), que se había arreglado sólo en la cola
  // (armar_cola_h77.py); ahora en la extensión, para toda cola. Consumidor: ponerAdjuntos (content.js). Test: test_aroll_ingredientes.py
  CF.adjuntosSinLaPieza = (i, items) => {
    const adj = Array.isArray(i && i.adjuntos) ? i.adjuntos : [];
    const p = CF.imagenDeLaPieza(i, items);
    if (!p || !p.nombre) return adj;
    return adj.filter((n) => nomAdj(n) !== nomAdj(p.nombre));
  };
  // (0.7.2.39, Leandro 26-11 ~21:0x: «no debes de apretar en el signo + de la caja del prompt. debes poner @[nombre de la imagen…]»)
  // Las imágenes de referencia entran como MENCIÓN «@nombre» en la caja del prompt (Flow: «@» abre «Buscar activos», el clic en la
  // opción deja un span.mention-chip + el ingrediente). Esto decide DÓNDE va cada una → {segs: [{t: texto} | {m: nombre}], citasSueltas}:
  //  · «@[nombre]» en el prompt = mención ahí (el nombre de `nombres` si calza sin «.png/.jpg»; si no, el escrito)
  //  · «…» cuyo contenido es una de `nombres` = mención ahí, SIN las comillas (CHIARA V4 26-11: Flow PINTÓ «CH4 CAFE VIDRIERA» en el
  //    vidrio y «CH4 CAFE BARRA2» en un delantal porque el prompt los citaba así). Cada vez que aparece (Flow reusa la misma
  //    mención: medido, no duplica el ingrediente). Otro «…» (un diálogo) queda texto
  //  · las de `nombres` que el prompt no cita van AL PRINCIPIO, en su orden
  //  · citasSueltas = «…» que es el nombre de una imagen de la cola (o.otros) y NO va adjunta: queda texto (Flow la puede pintar) → aviso
  // Flow pone un espacio después de cada mención: el texto que sigue pierde el suyo. Consumidor: escribirPromptConMenciones (content.js)
  // Test: scripts/verificar/test_flow_menciones.py
  CF.mencionesDelPrompt = (prompt, nombres, o) => {
    const lista = [];
    for (const n of Array.isArray(nombres) ? nombres : []) {
      const s = String(n || '').trim();
      if (s && !lista.some((x) => nomAdj(x) === nomAdj(s))) lista.push(s);
    }
    const otros = ((o && o.otros) || []).map((n) => nomAdj(n)).filter(Boolean);
    const deLista = (s) => lista.find((x) => nomAdj(x) === nomAdj(s)) || null;
    const enLinea = [];
    const citasSueltas = [];
    const re = /@\[([^\]\n]{1,160})\]|«([^»\n]{1,160})»/g;
    const texto = String(prompt == null ? '' : prompt);
    let ult = 0;
    let m;
    while ((m = re.exec(texto))) {
      let nom = null;
      if (m[1] != null) nom = deLista(m[1]) || m[1].trim();
      else if (deLista(m[2])) nom = deLista(m[2]);
      else { if (otros.includes(nomAdj(m[2])) && !citasSueltas.includes(m[2].trim())) citasSueltas.push(m[2].trim()); continue; }
      if (!nom) continue;
      enLinea.push({ t: texto.slice(ult, m.index) }, { m: nom });
      ult = m.index + m[0].length;
    }
    enLinea.push({ t: texto.slice(ult) });
    const citadas = enLinea.filter((s) => s.m).map((s) => nomAdj(s.m));
    const segs = lista.filter((n) => !citadas.includes(nomAdj(n))).map((n) => ({ m: n })).concat(enLinea);
    for (let k = 1; k < segs.length; k++) if (segs[k].t != null && segs[k - 1].m) segs[k].t = segs[k].t.replace(/^ /, '');
    return { segs: segs.filter((s) => s.m || s.t), citasSueltas };
  };
  CF.mismoNombre = (a, b) => !!String(a || '').trim() && nomAdj(a) === nomAdj(b);
  // (0.6.0 v2l, Leandro 27-10 14:25: «siempre pero siempre Veo 3.1 Lite [Lower Priority]») el modelo de VIDEO es FIJO y
  // vive SÓLO acá (el puente lo lee de este archivo). cfg.modeloVideo se ignora; nunca hay otro (ni Fast, ni Quality, ni Lite a secas)
  CF.MODELO_VIDEO = 'Veo 3.1 - Lite [Lower Priority]';
  // (0.7.2.18, 13-11) el RITMO de UNA pestaña (PROCEDIMIENTO §3b; selectores-v2.json ritmo_video = cupos_flow.UNA_PESTANA): un envío
  // de video de `copias` sale si, con él, quedan ≤ en_curso_x2 (envío ×2) o ≤ en_curso_x1 (×1) videos nuestros en curso; con
  // `desde` ≥ pausa_cada videos enviados desde la última pausa (un ×2 cuenta 2), antes va la pausa (pausa_s). Las imágenes no cuentan
  CF.ritmo = (r, enCurso, copias, desde) => {
    if (!r || !Number.isFinite(r.en_curso_x2) || !Number.isFinite(r.en_curso_x1)) return { sale: true, pausa: false, tope: null };
    if (Number.isFinite(r.pausa_cada) && desde >= r.pausa_cada) return { sale: false, pausa: true, tope: null };
    const tope = copias >= 2 ? r.en_curso_x2 : r.en_curso_x1;
    return { sale: enCurso + copias <= tope, pausa: false, tope };
  };
  // (0.7.2.42, Leandro 29-11 «cada minuto 1 tanda de 3 videos, se mandan seguidos» + aparte 1 tanda de 3 imágenes) el RITMO POR
  // MINUTO de un tipo. r = ext.ritmo_minuto ({videos, imagenes, cada_s, pausa_s, vuelo_max}) · st = {inicio, n} la tanda en curso de
  // ese tipo · vuelo = copias de ESE tipo generándose · copias = las de este envío · tipo 'video' | 'imagen'. → {sale, nueva, espera_ms}
  // Una tanda = hasta N envíos dentro de cada_s desde el 1.º; llena → espera al minuto. Videos: ≤ vuelo_max copias en vuelo (tope de
  // seguridad: 12 = tanda 4 × a-roll ×3). (0.7.2.45, Leandro 29-11, 2.º cambio: la tanda siguiente sale apenas la anterior TERMINA
  // DE GENERARSE; la bajada 1080p corre en paralelo; pisa el «esperar la bajada» de la 0.7.2.44): sinGenerar = envíos de ESE tipo
  // todavía generándose; con r.esperar_generacion, una tanda NUEVA sale sólo con sinGenerar 0 → {sale: false, generacion: true}.
  // Llenar la tanda en curso no espera. Sin r = como antes (sale). Test: verificar/test_cola_flow_trabas.py
  CF.ritmoMinuto = (r, st, ahora, vuelo, copias, tipo, sinGenerar) => {
    if (!r || !(r.videos || r.imagenes)) return { sale: true, nueva: false, espera_ms: 0 };
    const N = Math.max(1, +(tipo === 'imagen' ? r.imagenes : r.videos) || 3);
    const cada = Math.max(1, +r.cada_s || 60) * 1000;
    const tope = tipo === 'imagen' ? Infinity : Math.max(1, +r.vuelo_max || 6);
    if ((vuelo || 0) + (copias || 1) > tope) return { sale: false, nueva: false, espera_ms: 0, vuelo: true };
    st = st || {};
    const nueva = !st.inicio || ahora - st.inicio >= cada;
    if (nueva && r.esperar_generacion && (sinGenerar || 0) > 0) return { sale: false, nueva: true, espera_ms: 0, generacion: true };
    if (nueva || (st.n || 0) < N) return { sale: true, nueva, espera_ms: 0 };
    return { sale: false, nueva: false, espera_ms: st.inicio + cada - ahora };
  };
  // (0.7.2.44, Leandro 29-11: Lite b-roll ×2 · a-roll ×3) los nombres de bajada de las `n` copias de un `destino`: «{j}» → 1..n
  // (a-roll: ad1-b2-1..3) · «{-j}» → la 1.ª SIN sufijo (el principal: ad2-B3.mp4, lo que esperan vigilar_bajadas y ordenar_ads) y
  // la j.ª «-j» (ad2-B3-2.mp4 → ordenar_ads la deja en _variantes/) · ×1 tal cual · ×N sin marcador → null. Consumidor: destinoDirecto
  CF.nombresCopias = (d, n) => {
    d = String(d || '');
    if (n > 1 && !/\{-?j\}/.test(d)) return null;
    return Array.from({ length: Math.max(1, n || 1) }, (_, j) => d.split('{-j}').join(j ? '-' + (j + 1) : '').split('{j}').join(String(j + 1)));
  };
  CF.tandaAnotar = (st, ahora, r, tipo) => {
    const d = CF.ritmoMinuto(r, st, ahora, 0, 1, tipo);
    return d.nueva || !st || !st.inicio ? { inicio: ahora, n: 1 } : { inicio: st.inicio, n: (st.n || 0) + 1 };
  };
  // (0.7.2.42, Leandro: ninguna acción en Flow > 5 min) un envío DUDOSO (clic hecho, sus tarjetas sin ver) frena los envíos nuevos
  // sólo sus primeros tope_s (300): sus tarjetas tardías no se cruzan con otro envío. Después ocupa SÓLO su lugar (27 y 28-11: un
  // dudoso frenaba TODO 20-40 min). Sin clicMs (no se sabe desde cuándo) no frena. Consumidores: hayDudoso / el aviso (content.js)
  CF.dudosoFrena = (g, ahora, tope_s) => !!(g && g.clic && !g.llegada && Number.isFinite(g.clicMs) && ahora - g.clicMs < (Number(tope_s) || 300) * 1000);
  // (0.7.2.46, Leandro 29-11: la bajada 1080p corre EN PARALELO; ejemplo = flow_rapido.js mirarBajando) la 1080p pedida y soltada
  // (BAJANDO_1080 = {t0, intento, bajada: lo que el SW tiene en `bajadas[nombre]`}) → 'esperar' | 'listo' | 'reintentar' | 'bajar720'.
  // Lista en el SW = 'listo' aunque haya vencido (tras una recarga: se anota, nunca se re-pide). Vence a cfg.timeout_descarga_mejorada_s
  // (270) o la descarga se interrumpió → la 1.ª vez se re-pide (mismo nombre), la 2.ª se baja la 720p. Con Chrome ya bajándola al vencer,
  // se le da cfg.timeout_descarga_s (120) más: pedir otra duplicaría el archivo. Consumidor: vigia1080 (content.js)
  CF.bajada1080 = (e, ahora, cfg) => {
    cfg = cfg || {};
    const b = (e && e.bajada) || null;
    if (b && b.estado === 'listo' && b.ok) return 'listo';
    const tope = (Number(cfg.timeout_descarga_mejorada_s) || 270) * 1000;
    const pasado = ahora - ((e && e.t0) || 0);
    const falla = (b && b.estado === 'listo' && !b.ok)
      || (pasado > tope && !(b && b.estado !== 'listo' && pasado <= tope + (Number(cfg.timeout_descarga_s) || 120) * 1000));
    if (!falla) return 'esperar';
    return ((e && e.intento) || 1) < 2 ? 'reintentar' : 'bajar720';
  };
  // (0.7.2.42, Leandro 26-11 «BAJAR en 720p, siempre») la calidad de bajada entre los textos NORMALIZADOS del submenú → índice o -1.
  // Video: ext.descarga_calidad_video_regex (+ sustitutos); nunca lo que REESCALA o cobra (ext.descarga_excluir_video_regex: 1080p,
  // 4K, «Resolución mejorada», «Reescalado»: ~45-60 s por clip que frenaban el envío siguiente) y el respaldo «la más alta» nunca
  // pasa de 720p. Imagen: como siempre (original|1k|2k, la más alta). Consumidor: calidadDescarga (content.js)
  CF.calidadBajada = (textos, esImagen, X) => {
    X = X || {};
    const rx = (s) => new RegExp(s, 'i');
    const campo = esImagen ? 'descarga_calidad_imagen_regex' : 'descarga_calidad_video_regex';
    const lista = [X[campo] || (esImagen ? 'original' : 'tamano original'), ...(Array.isArray(X[campo + '_sustitutos']) ? X[campo + '_sustitutos'] : [])];
    const malo = rx(X.descarga_excluir_regex || 'punto|credito|gif|actualizar');
    const maloV = esImagen ? null : rx(X.descarga_excluir_video_regex || 'mejorad|reescal|upscal|\\b1080p\\b|\\b4k\\b');
    const ok = (t) => !malo.test(t) && !/punto/.test(t) && !(maloV && maloV.test(t));
    const ts = (textos || []).map((t) => String(t || ''));
    for (const l of lista) { const i = ts.findIndex((t) => ok(t) && rx(l).test(t)); if (i >= 0) return i; }
    const alto = (t) => { const m = /\b(\d{3,4})p\b/.exec(t) || /\b(\d)k\b/.exec(t); return !m ? 0 : /k$/.test(m[0]) ? +m[1] * 1000 : +m[1]; };
    const techo = esImagen ? Infinity : 720;
    let best = -1;
    ts.forEach((t, i) => { const a = alto(t); if (ok(t) && a > 0 && a <= techo && (best < 0 || a > alto(ts[best]))) best = i; });
    return best;
  };
  CF.ERR_MODELO_VIDEO = 'el modelo de video es fijo: ' + CF.MODELO_VIDEO + ' (regla de Leandro)';
  // (0.7.0) el MISMO proyecto abre como /project/<id> y como /u/N/project/<id> (N = orden de inicio de sesión en Chrome; FLOW-MAPA
  // § 03-11). La cola lo guarda siempre como /project/<id> (igual que la 0.6.1: las corridas viejas siguen calzando). ENGANCHE
  // parte B: la identidad de verdad = email de la cuenta + <id>; el email se suma acá, no en cada comparación
  CF.URLS_PROYECTO = ['https://flow.google.com/project/*', 'https://flow.google.com/u/*/project/*'];
  CF.proyectoDe = (u) => String(u || '').split(/[?#]/)[0].replace(/^(https:\/\/flow\.google\.com)\/u\/\d+(\/project\/)/, '$1$2');
  // (0.7.1 parte B, regla 03-11 d) LA ÚNICA que arma una dirección de Flow (proyecto, cambio de cuenta /u/N/, recarga con hl):
  // o = { base: una dirección de Flow (la de ahora), n: número de cuenta (/u/N/; null = el de base), proyecto: <id> (null = la
  // ruta de base) }. Suma hl=es a la query que ya haya SIN duplicarlo, saca authuser (el /u/N/ manda) y JAMÁS pone un email:
  // si algo trae una «@», tira (mejor no navegar que mandar un email en la dirección)
  CF.urlFlow = (o) => {
    o = o || {};
    const u = new URL(String(o.base || 'https://flow.google.com/'));
    if (u.origin !== 'https://flow.google.com') throw new Error('urlFlow: sólo flow.google.com');
    let ruta = u.pathname.replace(/^\/u\/\d+(?=\/|$)/, '') || '/';
    if (o.inicio) ruta = '/';                                   // la página de inicio de la cuenta (lista de proyectos)
    if (o.proyecto) {
      if (!/^[0-9a-f-]{36}$/.test(String(o.proyecto))) throw new Error('urlFlow: id de proyecto raro');
      ruta = '/project/' + o.proyecto;
    }
    const n = o.n === undefined || o.n === null ? (/^\/u\/(\d+)(?=\/|$)/.exec(u.pathname) || [0, null])[1] : o.n;
    if (n !== null && !(Number.isInteger(+n) && +n >= 0 && +n <= 9)) throw new Error('urlFlow: /u/N/ con N de 0 a 9');
    const q = new URLSearchParams(u.search);
    q.delete('hl');
    q.delete('authuser');
    q.append('hl', 'es');
    const fin = 'https://flow.google.com' + (n !== null ? '/u/' + (+n) : '') + (ruta === '/' && n !== null ? '/' : ruta) + '?' + q.toString();
    if (fin.includes('@') || /%40/i.test(fin)) throw new Error('urlFlow: nunca un email en la dirección');
    return fin;
  };
  // (0.7.1 parte B) las cuentas, en orden (Leandro 03-11). Se editan en el panel y con `puente_flow.py ajustes --cuentas`
  // (0.7.2.17 A1, Leandro 13-11: UNA cuenta) sin lista en los ajustes, sólo leaaroldan. La pestaña en otra = PAUSA (content.js
  // fueraDeLista); la rotación entre cuentas sigue para quien ponga varias (Avanzado › Cuentas). Antes: leannnroldan, leaaroldan,
  // lean.rldn, kojicobeauty
  CF.CUENTAS_DEF = ['leaaroldan@gmail.com'];
  // (17-11, HERRAMIENTA I) el proyecto «Mentra Labs» de leaaroldan: adonde va `abrir` SIN url (control.js) cuando la cuenta no
  // tiene uno ANOTADO (cfg.proyectos, el que la cola adopta). puente_control.py lo lee de acá (regex, como CF.MODELO_VIDEO)
  CF.PROYECTO_MENTRA = '909da10e-2bbb-4588-99c0-b3ee45161f45';
  CF.cuentasDe = (cfg) => (Array.isArray((cfg || {}).cuentas) && cfg.cuentas.length ? cfg.cuentas : CF.CUENTAS_DEF).map((e) => String(e).trim().toLowerCase()).filter(Boolean);
  CF.usuario = (email) => String(email || '').split('@')[0];   // «leaaroldan»: lo que se muestra (sin el dominio)
  CF.RESOLUCIONES = ['360p', '720p'];
  // (29-11, HERRAMIENTA Chiara) el proyecto propio de una LISTA (cola.proyecto): un id de Flow (uuid), o la dirección de un proyecto
  // (…/project/<id>) → el id en minúsculas · cualquier otra cosa (o nada) → null (= la lista corre donde siempre)
  CF.proyectoLista = (p) => {
    const m = /([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\s*$/i.exec(String(p || '').split(/[?#]/)[0].replace(/\/+$/, ''));
    return m && (/^[0-9a-f-]{36}$/i.test(String(p).trim()) || /\/project\/[0-9a-f-]{36}$/i.test(String(p).split(/[?#]/)[0].replace(/\/+$/, ''))) ? m[1].toLowerCase() : null;
  };
  CF.vivo =(run) => !!run && Date.now() - (run.vivo || 0) < 90e3;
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

  // (0.7.2.38, CHIARA 23-11) el prefijo de las variantes de un ítem de cola: «carpeta»: "." (o vacía) = la raíz de la tanda.
  // Antes `${tanda}/${carpeta}/_variantes/…` → «T/./_variantes/…»: Chrome rechaza el «./» y la bajada caía en la raíz de
  // Descargas con el nombre de Flow, sin aviso
  CF.rutaItem = (tanda, carpeta, id) => {
    const t = CF.carpetaLimpia(tanda).carpeta || String(tanda || '');
    const lc = CF.carpetaLimpia(carpeta);
    const c = lc.ok ? lc.carpeta : '';
    return [t, c, '_variantes', id].filter(Boolean).join('/');
  };
  // la misma limpieza sobre una ruta ya armada (una cola cargada antes de 0.7.2.38 guarda «T/./_variantes/…» en el storage)
  CF.rutaLimpia = (r) => String(r || '').replace(/\\/g, '/').split('/').filter((x) => x && x !== '.').join('/');
  // (0.7.2.38) ¿la bajada quedó donde se pidió? pedida = relativa a Descargas («T/_variantes/x__v1.mp4»); real = la ruta absoluta
  // que da Chrome. → {fuera, archivo}: archivo = la real relativa a Descargas (si se puede), para anotar DÓNDE está de verdad.
  // Sólo compara la CARPETA (el nombre puede cambiar por uniquify « (1)» o por la extensión de la imagen)
  CF.bajadaFuera = (pedida, real) => {
    const r = String(real || '').replace(/\\/g, '/');
    if (!r) return { fuera: false, archivo: null };
    const i = r.toLowerCase().lastIndexOf('/downloads/');
    const rel = i >= 0 ? r.slice(i + '/downloads/'.length) : null;
    const dirDe = (s) => { const k = s.lastIndexOf('/'); return k < 0 ? '' : s.slice(0, k); };
    const dp = dirDe(String(pedida || '').replace(/\\/g, '/')).toLowerCase();
    const dr = dirDe(r).toLowerCase();
    const fuera = !(dp ? dr === dp || dr.endsWith('/' + dp) : true);
    return { fuera, archivo: rel };
  };

  // ---------------------------------------------------------------- B-ROLL FACTORY
  // Bloques = «Nanobanana Pro: <imagen>» + «Veo 3.1: <video>» (el formato de la tool de Flow). Un renglón sin rótulo
  // sigue el prompt de arriba; antes del 1.er rótulo de un bloque es su TÍTULO (sirve para el nombre del archivo).
  // «[4s]» / «[6s]» / «[8s]» en la línea de Veo = duración de ese bloque (si no, la de duracion_broll: 8 s desde 0.7.2.17; antes 4 s).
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
    // (13-11 H76) la cola del doc (cola.py): «c1-broll-B12» → «c1B12». Antes «broll»: las insignias de las candidatas de B12, B16
    // y B17 decían todas «broll·1-3» y no se sabía de quién era cada fila. Prueba: test_ver_candidatas.py
    if ((m = /^(c\d+)-(?:broll|aroll)-([A-Za-z]\d+)$/.exec(id))) return m[1] + m[2];
    const s = id.replace(/^c\d+-/, '');
    if (/^IMG-./.test(s)) return s.slice(0, 8);   // (lente nombres) c6-IMG-Cocina / c6-IMG-Patio: «IMG» a secas era igual para todas las imágenes de la tanda
    return (s.split('-')[0] || s).slice(0, 8);
  };
  // (0.7.2.20, Leandro 15-11 «acceso completo») el id CORTO de un ítem (`puente_flow.py elegir P01 1`): el entero; si no, un pedazo
  // ENTERO entre guiones («P01» por «c9-P01-OREJA», «Profe» por «c1-IMG-Profe»), varios seguidos desde una punta («IMG-Profe») o su
  // etiqueta del panel («B02», «c1B12»). `lista`: objetos con id (y etiqueta). → { it } · { ambiguos: [ids] } (nunca se adivina) · {}
  CF.idCorto = (lista, q) => {
    const L = (lista || []).filter((o) => o && o.id);
    const exacto = L.find((o) => o.id === q);
    if (exacto || !q) return exacto ? { it: exacto } : {};
    const n = CF.norm(String(q));
    const c = L.filter((o) => { const i = CF.norm(String(o.id)); return i === n || i.split('-').includes(n) || i.startsWith(n + '-') || i.endsWith('-' + n) || CF.norm(String(o.etiqueta || CF.etiqueta(o))) === n; });
    return c.length > 1 ? { ambiguos: c.map((o) => o.id) } : c.length ? { it: c[0] } : {};
  };

  // ---------------------------------------------------------------- cargar listas (panel y puente)
  const leer = async (S, ks) => S.get(ks);
  const terminal = (p) => CF.SALTEAR.includes((p || {}).estado);
  const vuela = (g) => !!g && !!g.llegada && !g.completo;   // una generación enviada que todavía no terminó
  const sinLlegada = (g) => !!g && !!g.clic && !g.llegada;   // el clic salió (o pudo salir) y no se vieron sus tarjetas
  // (hallazgo 2) ¿el ítem tiene un envío SIN COMPLETAR? Vale con la corrida viva o frenada: nunca se resetea uno así
  // (15-11 H77 V4r, Leandro «tenes que hacerlo vos… como mcp») un AMBIGUO (sus tarjetas llegaron y no se pueden atribuir) ya NO «está
  // generando»: el loop no lo sigue (content.js `corre`/`terminal`), nadie le pone `completo` y quedaba trabado para siempre (reintentar,
  // alternar —también el toque del panel que el freno pide—, recargar y cola --reemplazar). Sin llegada sigue siendo dudoso (mirada).
  // Consumidores: CF.ocupado · CF.reintentar · CF.alternar · resueltoDeLeandro/motivoDeLeandro · background `alternar` · content cargar
  // con filtro. Test: scripts/verificar/test_ambiguo_parado_reenviable.py
  CF.sinCompletar = (p) => (!(p || {}).ambiguo && (vuela((p || {}).g_img) || vuela((p || {}).g_vid)) ? 'está generando'
    : sinLlegada((p || {}).g_img) || sinLlegada((p || {}).g_vid) ? 'su envío pudo haber salido (dudoso)' : null);
  // (28-11 MAYLEN may1383-P21) HUÉRFANO = «está generando» pero NINGUNA tarjeta suya se ve hace > CF.HUERFANO_MS: g.sinVer lo anota
  // content.js observar() (el ms en que dejó de ver sus tarjetas; null al volver a verlas). Caso real: la tarjeta salió en ERROR
  // («actividad inusual»), se recargó la pestaña y se perdió la atribución → generando para siempre, ocupaba cupo y trababa
  // alternar y recargar. Consumidores: CF.ocupado (no cuenta como «en vuelo») · CF.alternar (`--forzar` lo suelta) · content
  // 'ocupado'. Prueba: scripts/verificar/test_huerfano_generando.py
  CF.HUERFANO_MS = 4 * 60e3;
  CF.huerfanoG = (g, ahora) => vuela(g) && Number.isFinite(g.sinVer) && (ahora || Date.now()) - g.sinVer > CF.HUERFANO_MS;
  CF.huerfano = (p, ahora) => {
    const gs = ['g_img', 'g_vid'].map((c) => (p || {})[c]).filter(vuela);
    return !(p || {}).ambiguo && gs.length > 0 && gs.every((g) => CF.huerfanoG(g, ahora));
  };
  // (27-10 v2m) el envío DUDOSO de un ítem (clic hecho, sus tarjetas sin ver) o el de un dudoso ya SALTEADO (exDudoso: el
  // 1.er toque lo guarda): es lo que el puente mira en Flow antes de reenviarlo · → {campo, g, ex} o null
  CF.dudosoG = (p) => {
    p = p || {};
    if (['saltear', 'salteado'].includes(p.estado) && p.exDudoso) return { campo: p.exDudoso.campo || null, g: p.exDudoso.g || null, ex: true };
    // (0.6.1 F2b) un AMBIGUO (parado) con el clic hecho y sin llegada TAMBIÉN es un envío dudoso: antes `p.ambiguo` daba null → el
    // 1.er `alternar` del puente no guardaba exDudoso y el 2.º lo reenviaba sin mirar Flow (la 0.4.0 lo bloqueaba)
    if (CF.SALTEAR.includes(p.estado) || p.rechazo) return null;
    for (const campo of ['g_vid', 'g_img']) if (sinLlegada(p[campo]) && !p[campo].fallo) return { campo, g: p[campo], ex: false };
    return p.estado === 'dudoso' ? { campo: null, g: null, ex: false } : null;
  };
  // (0.7.2.36, en vivo 23-11 FORMATOS-13: `reintentar`/`regenerar` dejan `prog[id]` nuevo y sus tarjetas de antes —g_img/g_vid.keys—
  // quedaban SIN DUEÑO en la grilla: «hay 6-9 tarjeta(s) más nueva(s) que su envío que no son de ningún otro ítem» frenaba para
  // siempre a los dudosos) TODAS las claves de tarjeta anotadas en un registro → [[clave, clicMs del envío (0 si no se sabe)]]: sus
  // envíos, el dudoso salteado (exDudoso), el perdido por el límite, lo que dejó en Flow (en_flow, en_flow_antes, elegida) y lo que
  // ya traía de antes (keys_antes). Consumidores: CF.reintentar y CF.alternar (las guardan en keys_antes al rehacer el registro) ·
  // content.js clavesConocidas (miradaSinMemoria: reintentar, autoDudosos, regenerar)
  CF.clavesDe = (p) => {
    p = p || {};
    const out = [];
    for (const g of [p.g_img, p.g_vid, (p.exDudoso || {}).g, (p.perdido_img || {}).g, (p.perdido_vid || {}).g]) if (g && Array.isArray(g.keys)) g.keys.forEach((k) => out.push([k, g.clicMs || 0]));
    for (const ef of [p.en_flow, ...(Array.isArray(p.en_flow_antes) ? p.en_flow_antes : [])]) if (ef) [...(ef.tarjetas || []), (ef.elegida || {}).key].forEach((k) => out.push([k, 0]));
    if (p.elegida && p.elegida.key) out.push([p.elegida.key, 0]);
    (Array.isArray(p.keys_antes) ? p.keys_antes : []).forEach((k) => out.push([k, 0]));
    return out.filter(([k]) => typeof k === 'string' && /^[mu]:/.test(k));   // sólo claves firmes (la e: es de una carga)
  };
  const keysAntes = (p) => { const ks = [...new Set(CF.clavesDe(p).map(([k]) => k))]; return ks.length ? { keys_antes: ks.slice(-60) } : {}; };
  // (0.7.2.36, Leandro 23-11 «Monje = la 1, rehacé») los que USAN la imagen de `id`, en cadena (la derivada de la derivada, el video
  // de la derivada): depende_de · derivada_de · y por NOMBRE su `ren` en adjuntos / ingredientes / iniciar (sin «.png»: como
  // content.js itemDeAdjunto). En el orden de la cola. Consumidores: content.js reelegirPuente · gemelo en Python:
  // autonomia_flow.dependientes (puente_flow.py reelegir mueve sus archivos viejos a _old/) — los dos se prueban con la misma cola
  CF.dependientesDe = (items, id) => {
    const L = Array.isArray(items) ? items : [];
    const nom = (s) => CF.norm(String(s || '').replace(/\.(png|jpe?g|webp)$/i, ''));
    const ya = new Set([id]);
    let frente = [id];
    while (frente.length) {
      const sig = [];
      for (const f of frente) {
        const fi = L.find((i) => i.id === f);
        const ren = fi && fi.ren ? nom(fi.ren) : '';
        for (const i of L) {
          if (!i || ya.has(i.id)) continue;
          const usa = (i.depende_de || []).includes(f) || i.derivada_de === f
            || (!!ren && [i.iniciar, ...(i.adjuntos || []), ...(i.ingredientes || [])].some((n) => typeof n === 'string' && nom(n) === ren));
          if (usa) { ya.add(i.id); sig.push(i.id); }
        }
      }
      frente = sig;
    }
    return L.filter((i) => i && i.id !== id && ya.has(i.id)).map((i) => i.id);
  };
  // una línea al registro desde fuera de la pestaña (el service worker, sin Flow abierto)
  CF.anotar = async (S, m) => {
    const { log = [] } = await S.get('log');
    log.push(CF.hora().slice(11) + ' ' + m);
    await S.set({ log: log.slice(-200) });
  };

  // ---------------------------------------------------------------- (27-10 v2i) QUÉ PASA EN FLOW, en palabras
  // Leandro 27-10: «el registro tambien debe decir si está generando o si está frenado, y si terminó la generación de
  // manera correcta». UNA lectura para el registro, el panel y la foto del puente: nunca un «en curso» pelado.
  CF.hhmm = (s) => (s ? String(s).slice(11, 16) : '-');
  // (revisión T4 #5) el DÍA de una hora futura en palabras: '' (hoy) · 'mañana' · 'el DD/MM'. Con el límite diario de un Nano Banana
  // (24 h) la hora sola («vuelve a las 11:40», a las 11:41) se lee como pasada
  CF.diaTxt = (ms) => {
    if (!Number.isFinite(ms)) return '';
    const f = CF.hora(new Date(ms)).slice(0, 10);
    if (f === CF.hora().slice(0, 10)) return '';
    const m = new Date();
    m.setDate(m.getDate() + 1);
    return f === CF.hora(m).slice(0, 10) ? 'mañana' : 'el ' + f.slice(8, 10) + '/' + f.slice(5, 7);
  };
  // «11:40» · «mañana 11:40» · «07/11 11:40» (el panel)
  CF.cuandoTxt = (ms) => { if (!Number.isFinite(ms)) return ''; const d = CF.diaTxt(ms); return (d ? d.replace(/^el /, '') + ' ' : '') + CF.hora(new Date(ms)).slice(11, 16); };
  // «a las 11:40» · «mañana a las 11:40» · «el 07/11 a las 11:40»; con hasta: «hasta las 11:40» · «hasta mañana a las 11:40» (el registro)
  CF.aLasTxt = (ms, hasta) => { const d = CF.diaTxt(ms), h = CF.hora(new Date(ms)).slice(11, 16); return hasta ? 'hasta ' + (d ? d + ' a las ' : 'las ') + h : (d ? d + ' ' : '') + 'a las ' + h; };
  // (0.7.2 T1) una duración corta en palabras: «45 s» / «5 min»
  CF.durTexto = (ms) => { const s = Math.max(0, Math.round((ms || 0) / 1000)); return s < 90 ? s + ' s' : Math.round(s / 60) + ' min'; };
  // (0.7.2 T1, BRIEF §2.11) el «NN %» de cada tarjeta en curso (g.pcts: null = sin número), «en cola de Flow» (g.cola: todas en
  // «Queued») y la alarma del % quieto (g.quieto = {pct, desde}: nunca pausa; sólo avisa y marca la fila)
  const textoVuelo = (g) => {
    if (g.cola) return 'en cola de Flow';
    const ps = (Array.isArray(g.pcts) ? g.pcts : []).filter((x) => Number.isFinite(x));
    return 'generándose' + (ps.length ? ' · ' + ps.map((x) => x + ' %').join(' · ') : '')
      + (g.quieto && Number.isFinite(g.quieto.desde) ? ' · ⚠ ' + CF.durTexto(Date.now() - g.quieto.desde) + ' en ' + g.quieto.pct + ' %' : '');
  };
  // (0.7.2 T1, BRIEF §2.13) el motivo CORTO del cartel ámbar de cada pausa automática (textos nuestros) · clave = la de pausarSuave
  CF.CORTO_PAUSA = {
    aviso: 'Aviso de Flow', falla: 'Falla repetida (¿cambió Flow?)', ajuste: 'Falta un ajuste', modelo: 'Modelo no disponible',
    duracion: 'Sin duración', mano: 'Dudoso: mirá Flow', rara: 'Error de Flow que no conozco', tarde: 'No terminó a tiempo',
    rechazo: 'Rechazo', descarga: 'Sin calidad de descarga', sin_cuenta: 'No veo la cuenta de Google', cuenta_fuera: 'Cuenta fuera de la lista', saldo: 'Saldo sin leer',
    nav: 'No pude cambiar de página', creditos: 'Sin créditos en ninguna cuenta', imagen_disco: 'Falta la imagen en disco',
    fuera: 'Fuera de Flow', recarga: 'Se recargó la pestaña', limite: 'Límite de uso', inusual: 'Actividad inusual',
    modelos: 'Los 3 Nano Banana con límite', proyecto: 'Proyecto Mentra Labs', pausa: 'Pausa automática',
  };
  // la pausa que pidió Leandro desde el panel (content.js la escribe en run.soloPanel): NO lleva cartel (la levanta el Seguir de abajo)
  CF.SOLO_PANEL_PAUSA = 'Pausaste vos desde el panel: seguí vos (tocá Seguir)';
  // → null (nada en vuelo) o {que: 'generando' | 'sin_confirmar', tipo, n (pedidas), desde (el clic), ms, texto}
  CF.vueloDe = (p) => {
    p = p || {};
    if (CF.SALTEAR.includes(p.estado) || p.ambiguo) return null;   // (un ambiguo queda parado: no se toma al seguir)
    for (const campo of ['g_vid', 'g_img']) {
      const g = p[campo];
      if (!g || g.fallo) continue;
      const img = campo === 'g_img';
      const base = { tipo: img ? 'imagen' : 'video', n: g.pedidas || g.n || null, desde: g.clic || p[img ? 't_img_enviada' : 't_vid_enviada'] || null, ms: g.clicMs || null };
      if (vuela(g)) return { ...base, que: 'generando', llegaron: g.nAnclas || null, llegada: g.t_llegada || null, texto: textoVuelo(g), pcts: g.pcts || null, cola: !!g.cola, quieto: g.quieto || null };
      if (sinLlegada(g)) return { ...base, que: 'sin_confirmar', texto: 'enviado, sin confirmar' };
    }
    // sin el objeto del envío (una foto vieja o de prueba): la fase «…_enviada» no prueba que se genere → no se afirma
    if (p.estado === 'en curso' && /_enviada$/.test(p.fase || '')) {
      const img = p.fase === 'img_enviada';
      return { tipo: img ? 'imagen' : 'video', n: null, desde: (img ? p.t_img_enviada : p.t_vid_enviada) || null, ms: null, que: 'sin_confirmar', texto: 'enviado, sin confirmar' };
    }
    return null;
  };
  // la palabra de la FILA (panel y `estado`): el estado del ítem y, si está «en curso», QUÉ pasa de verdad
  CF.estadoTexto = (p, it) => {
    p = p || {};
    const e = p.estado || (it && it.tipo === 'imagen_fija' ? 'salteado' : 'pendiente');
    // (0.7.2 T1 → T2) el reintento del fallo pasajero: «⏳ fallo pasajero de Flow (no cobra): reintento k de n a las HH:MM»
    if (e === 'pendiente' && p.reintento && p.reintento.k) return '⏳ fallo pasajero de Flow (no cobra): reintento ' + p.reintento.k + ' de ' + (p.reintento.n || 10) + (p.reintento.ms ? ' a las ' + CF.hora(new Date(p.reintento.ms)).slice(11, 16) : '');
    if (e === 'pendiente' && p.limite) return p.limite;   // (27-10 v2j) «⏳ límite de Flow (no se cobró): lo reenvío a las HH:MM (intento k)»
    if (e !== 'en curso') return e;
    const v = CF.vueloDe(p);
    if (v) return v.texto;
    const gi = p.g_img;
    const gv = p.g_vid;
    if (gv && gv.completo && !gv.fallo) return 'listo, bajando';
    if (gi && gi.completo && !gi.fallo) return !p.elegida ? 'listo, falta elegir' : it && it.tipo === 'imagen' ? 'listo, bajando' : 'imagen elegida, falta el video';
    return 'preparando (no salió nada)';
  };
  // lo que sigue (o quedó) en Flow → {generando: [...], sinConfirmar: [...]} · ids: filtro opcional (la pieza)
  CF.enFlow = (prog, ids) => {
    const out = { generando: [], sinConfirmar: [] };
    for (const id of ids || Object.keys(prog || {})) {
      const v = CF.vueloDe((prog || {})[id]);
      if (v) out[v.que === 'generando' ? 'generando' : 'sinConfirmar'].push({ id, ...v });
    }
    return out;
  };
  const enviadaDe = (v) => v.id + ' (' + v.tipo + (v.n ? ' ×' + v.n : '') + ', enviad' + (v.tipo === 'imagen' ? 'a ' : 'o ') + CF.hhmm(v.desde) + ')';
  // una línea del registro: accion 'pausa' = lo que vuela se sigue mirando y se baja · otra = frenada (no miro hasta Seguir)
  CF.enFlowTexto = (ef, accion) => {
    const g = ef.generando;
    const partes = [];
    const varios = g.length > 1;
    if (g.length) {
      partes.push('en Flow se sigue' + (varios ? 'n' : '') + ' generando ' + g.map(enviadaDe).join(', ') + ': '
        + (accion === 'pausa' ? (varios ? 'los sigo mirando y los bajo' : 'lo sigo mirando y lo bajo') : (varios ? 'los tomo al seguir' : 'lo tomo al seguir')));
    }
    for (const v of ef.sinConfirmar) partes.push('⚠ no sé si ' + v.id + ' salió (clic ' + CF.hhmm(v.desde) + '): mirá Flow');
    return partes.length ? partes.join(' · ') : 'no quedó nada generándose';
  };
  // la línea corta del panel (debajo del estado) · parada: 'frenada' | 'pausa' | '' (corriendo)
  CF.enFlowCorto = (ef, parada) => {
    const et = (v) => CF.etiqueta({ id: v.id });
    const p = [];
    if (ef.generando.length) {
      p.push((parada ? 'En Flow se genera: ' : 'Generando: ') + ef.generando.map((v) => et(v) + ' ' + CF.hhmm(v.desde)).join(', ')
        + (parada === 'pausa' ? ' (lo bajo)' : parada ? ' (lo tomo al seguir)' : ''));
    }
    if (ef.sinConfirmar.length) p.push('⚠ ¿Salió ' + ef.sinConfirmar.map(et).join(', ') + '? Mirá Flow');
    return p.length ? p.join(' · ') : parada ? 'Nada generándose en Flow' : '';
  };
  // ¿un ítem HECHO terminó bien? Mira su último envío: pedidas (g.pedidas, 0.4.1+) contra las que salieron (g.n)
  CF.finDe = (p) => {
    p = p || {};
    const g = p.g_vid || p.g_img;
    if (!g) return { bien: true, salieron: null, pedidas: null, motivo: '', tipo: null };
    const pedidas = g.pedidas || g.n || null;
    const salieron = g.fallo ? 0 : g.n != null ? g.n : pedidas;
    const corto = pedidas != null && salieron != null && salieron < pedidas;
    const motivo = g.fallo ? 'Flow lo rechazó: «' + String(g.fallo).slice(0, 120) + '»' : g.parcial ? 'Flow: «' + String(g.parcial).slice(0, 120) + '»'
      : corto ? (g.atrib === 'identidad-parcial' ? 'aparecieron ' + (g.nAnclas || salieron) + ' tarjetas de ' + pedidas : 'llegaron ' + salieron + ' de ' + pedidas + ' (seguiste tras el aviso)') : '';
    return { bien: !g.fallo && !g.parcial && !corto, salieron, pedidas, motivo, tipo: p.g_vid ? 'video' : 'imagen' };
  };
  CF.finTexto = (id, p) => {
    const f = CF.finDe(p);
    const nb = Object.keys((p || {}).bajados || {}).length;
    const img = f.tipo !== 'video';
    const cuantas = f.salieron != null ? f.salieron + ' de ' + (f.pedidas || f.salieron) + (img ? ' imágenes' : ' videos') : (img ? 'imagen' : 'videos');
    const bajado = f.salieron === 0 ? '' : img ? (nb ? ' · bajé la elegida' : (p || {}).en_flow ? ' · la elegida queda en Flow (no la bajo)' : '')   // (0.7.2.13)
      : (p || {}).en_flow && !nb ? ' listos en Flow (los bajás vos)'   // (0.6.1 v2q)
      : f.salieron != null && nb === f.salieron ? ' listos y bajados' : ' listos · ' + nb + ' bajados';
    return (f.bien ? '✓ TERMINÓ BIEN · ' : '⚠ TERMINÓ CON FALLAS · ') + id + ': ' + cuantas + bajado + (f.motivo ? ' (' + f.motivo + ')' : '');
  };
  // el cierre de la LISTA (registro, run.msg y `estado`): ✓ si todo terminó bien; si no, ⚠ y qué quedó mal
  CF.finLista = (r) => {
    const ids = (xs) => { const l = xs.map((x) => (typeof x === 'string' ? x : x.id)); return l.slice(0, 4).join(', ') + (l.length > 4 ? '…' : ''); };
    const cf = r.con_fallas || [];
    const rech = r.rechazados || [];
    const errs = (r.errores || []).filter((e) => !rech.includes(e.id));
    const fallas = [];
    if (cf.length) fallas.push(cf.length + ' con fallas (' + cf.slice(0, 3).map((x) => x.id + ': ' + x.motivo).join(' · ') + (cf.length > 3 ? '…' : '') + ')');
    if (rech.length) fallas.push(rech.length + ' rechazados por Flow (' + ids(rech) + ')');
    if (errs.length) fallas.push(errs.length + ' con error (' + ids(errs) + ')');
    for (const [k, que] of [['dudosos', 'dudosos'], ['parados', 'parados'], ['invalidos', 'no sirven'], ['esperan', 'esperan elección'], ['en_curso', 'sin terminar'], ['pendientes', 'sin enviar']]) {
      const xs = r[k] || [];
      if (xs.length) fallas.push(xs.length + ' ' + que + ' (' + ids(xs) + ')');
    }
    const ef = (r.en_flow || []).length;   // (0.6.1 v2q) los que quedaron en Flow sin bajar (los baja Leandro)
    const nc = r.clips || 0;   // (BAJA 5) «1 clip» / «N imágenes» (una lista sólo de imágenes: r.unidad 'imagen')
    const cola = ' · ' + nc + ' ' + (r.unidad === 'imagen' ? (nc === 1 ? 'imagen' : 'imágenes') : nc === 1 ? 'clip' : 'clips') + (ef ? ' (' + ef + ' ítem' + (ef === 1 ? '' : 's') + ' en Flow: los bajás vos)' : '') + (r.minutos ? ' · ' + r.minutos + ' min' : '');
    const listos = (r.listos || []).length;
    return fallas.length ? '⚠ LISTA TERMINADA CON FALLAS · ' + (listos - cf.length) + ' bien · ' + fallas.join(' · ') + cola
      : '✓ LISTA TERMINADA BIEN · ' + listos + ' ítem' + (listos === 1 ? '' : 's') + cola;
  };

  // cola.json de una tanda (+ estado.json opcional) — lo que la v1 cargaba desde el panel; en la v2 lo carga el puente
  // (H6) reemplazar la lista descartaría `prog`: un RECHAZADO (o DUDOSO) volvería a pendiente y el puente lo reenviaría.
  // Desde el puente (origen distinto de «panel») eso no pasa; la llamada directa del panel no trae origen.
  // (lente pausa) también un envío que SALIÓ y no se vio llegar (la recarga lo deja «en curso» hasta el próximo Seguir): borrarlo lo reenviaría
  // (0.6.1 F2a) el predicado suelto: ¿este ítem lo resuelve Leandro (rechazo, dudoso o un envío sin terminar)? Lo usa también content.js (puedoArrancar)
  CF.resueltoDeLeandro = (p) => !!p && !!(p.rechazo || p.estado === 'dudoso' || (!terminal(p) && CF.sinCompletar(p)));
  const sueltaResueltos = (o, prog) => o.origen != null && o.origen !== 'panel'
    && Object.values(prog || {}).some(CF.resueltoDeLeandro);
  const ERR_RESUELTOS = { ok: false, error: 'hay rechazados/dudosos: los resuelve Leandro desde el panel' };
  // (0.6.1 F2a) un ítem HECHO cuyos videos quedaron en Flow SIN bajar (los baja Leandro): su `prog` es el ÚNICO rastro (en el disco no hay nada)
  const enFlowSinBajar = (p) => !!p && p.estado === 'hecho' && !!p.en_flow;
  // (0.7.2.13) qué quedó en Flow, para los textos: la imagen elegida (no se baja) o N videos (los baja Leandro)
  const queEnFlow = (ef) => (ef && ef.imagen ? 'la imagen elegida, que queda en Flow: no se baja' : ((ef && ef.n) || '?') + ' videos que baja Leandro');
  // «x: motivo · y: motivo» de los ítems que resuelve Leandro (para el error de cambiar de pieza)
  const motivoDeLeandro = (p) => (p.rechazo ? 'rechazado' : p.estado === 'dudoso' ? 'dudoso' : CF.sinCompletar(p));
  // (0.6.1 G2) un ítem A MEDIAS: lo generado espera el paso siguiente (imagen lista para elegir · imagen ELEGIDA sin su video, también
  // re-encolado por un límite · video listo sin bajar ni anotar). Su `prog` —y la imagen, que vive en el proyecto de Flow donde salió—
  // es lo único que lo ata a lo generado: soltarlo (`reemplazar`, otra lista) lo genera de nuevo (cuota) y Leandro vuelve a elegir
  const aMedias = (p) => !!p && !terminal(p) && !p.rechazo && !!(p.elegida || (p.g_img && p.g_img.completo && !p.g_img.fallo)
    || (p.g_vid && p.g_vid.completo && !p.g_vid.fallo && !p.vid_bajado));
  const queAMedias = (p) => (p.g_vid && p.g_vid.completo && !p.g_vid.fallo && !p.vid_bajado ? 'video listo sin bajar'
    : p.elegida ? 'imagen elegida, falta el video' : 'imagen lista, falta elegir') + (p.limite ? ' (⏳ límite)' : '');
  // (0.6.1 G2) lista PEGADA: sus ids cambian en cada pegada → un LISTO EN FLOW se anota por la FIRMA de lo pedido (tipo, prompts,
  // producto, modelo de imagen; UGC: la imagen por su nombre en Flow). Una imagen SUBIDA no se reconoce: ése no se anota
  CF.PEGADO_GUARDADO = '(pegado)';
  CF.TOPE_PEGADO_GUARDADO = 300;
  const firmaPegado = (it) => (!it || (it.tipo === 'video_aroll' && !(it.imagen && it.imagen.titulo)) ? null
    : [it.tipo || '', CF.norm(it.prompt_imagen), CF.norm(it.prompt_video), it.producto || 'auto', it.modelo_imagen || '',
      it.tipo === 'video_aroll' ? CF.norm(it.imagen.titulo) + '|' + (it.modo || '') : ''].join('|'));
  // (0.6.1 fusión G, G1×G2) el ENVÍO PERDIDO de G1 (prog[id].perdido_img|perdido_vid = {g, prompt, t}: volvió a la cola por «no salió
  // nada» con el límite y, antes de reenviarlo, content.js mira si aparecieron tarjetas tardías) vive sólo en `prog`. Soltar la lista
  // (reemplazar, otra lista, Vaciar) o reintentar/alternar el ítem lo borraba → el reenvío salía SIN mirar (el mismo prompt dos veces)
  CF.PERDIDO_CAMPOS = ['perdido_img', 'perdido_vid'];
  const perdidoDe = (p) => {
    if (!p || typeof p !== 'object') return null;
    const o = {};
    for (const k of CF.PERDIDO_CAMPOS) if (p[k] && typeof p[k] === 'object' && p[k].g) o[k] = p[k];
    return Object.keys(o).length ? o : null;
  };
  CF.perdidoDe = perdidoDe;
  // lo que se repone de un ítem con un envío perdido: SÓLO su registro (+ numeración y tope de reenvíos), como pendiente; lo demás
  // (imagen elegida en otro proyecto, etc.) sigue la regla de siempre de la lista que se suelta
  const sóloPerdido = (p) => ({ k0: p.k0 || 0, ...perdidoDe(p), ...(p.reintentos_limite ? { reintentos_limite: p.reintentos_limite } : {}), ...(p.ref_aprendida ? { ref_aprendida: p.ref_aprendida } : {}) });
  const conPerdido = (p) => !enFlowSinBajar(p) && !!perdidoDe(p);
  // (0.6.1 G2) antes de SOLTAR una lista (cargar otra, «reemplazar», Vaciar) sus LISTOS EN FLOW sin bajar quedan anotados en
  // enFlowGuardado (cola: por tanda e id, F2a · pegada: por firma) → si vuelve, se reponen en vez de generarse de nuevo
  // (0.6.1 fusión G) también los que tienen un ENVÍO PERDIDO (G1), marcados `perdido: true`: si vuelven, vuelven con su registro
  // y content.js mira Flow antes de reenviarlos. Devuelve {n, ef, per} (anotados en total, listos en Flow, con envío perdido)
  // (0.6.1 fusión G, RB M2) CRUCE de origen: lo de una COLA se anota por tanda+id Y TAMBIÉN por firma (en «(pegado)», con `tanda`
  // e `id` del gemelo): si Leandro vacía la cola y PEGA los mismos bloques en el panel (o al revés: pega, vacía y Claude carga la cola
  // de la tanda con esos bloques), se reponen igual. Antes cada origen buscaba sólo en lo suyo → se pedía de nuevo (cuota; y un envío
  // perdido salía otra vez sin mirar Flow). Al reponerse por una llave se borra el gemelo (quitarGemelo): nunca se repone dos veces
  const podarPegado = (g) => {
    const ks = Object.keys(g).sort((a, b) => String(g[a].t || '').localeCompare(String(g[b].t || '')));
    for (const k of ks.slice(0, Math.max(0, ks.length - CF.TOPE_PEGADO_GUARDADO))) delete g[k];
    return g;
  };
  const guardarPrevia = (previa, prog, guardado, run) => {
    const r = { n: 0, ef: 0, per: 0 };
    if (!previa || !Array.isArray(previa.items)) return r;
    const anotar = (p) => { const per = conPerdido(p); r.n++; r[per ? 'per' : 'ef']++; return per ? { p: sóloPerdido(p), perdido: true } : { p }; };
    const g = { ...(guardado[CF.PEGADO_GUARDADO] || {}) };
    const porFirma = (it, x, extra) => {
      const f = firmaPegado(it);
      if (f) g[f] = { ...x, id: it.id, carpeta: it.carpeta || null, corrida: previa.corrida || null, t: CF.hora(), ...extra, ...(run && run.proyecto ? { proyecto: run.proyecto } : {}) };
      return f;
    };
    if (previa.origen === 'cola' && previa.tanda) {
      const mios = {};
      for (const it of previa.items) {
        if (!(enFlowSinBajar(prog[it.id]) || conPerdido(prog[it.id]))) continue;
        const x = { ...anotar(prog[it.id]), pv: it.prompt_video || null, pi: it.prompt_imagen || null };
        const f = porFirma(it, x, { tanda: previa.tanda });
        mios[it.id] = f ? { ...x, f } : x;
      }
      if (r.n) guardado[previa.tanda] = { ...(guardado[previa.tanda] || {}), ...mios };
    } else if (previa.origen === 'pegado') {
      for (const it of previa.items) if (enFlowSinBajar(prog[it.id]) || conPerdido(prog[it.id])) { if (firmaPegado(it)) porFirma(it, anotar(prog[it.id]), {}); }
    }
    if (Object.keys(g).length) guardado[CF.PEGADO_GUARDADO] = podarPegado(g);
    return r;
  };
  // (0.6.1 fusión G, RB M2) un anotado de COLA se repuso por su FIRMA (pegando el mismo bloque): se borra su gemelo de tanda+id
  // (sólo si es el mismo: misma firma), así la cola de esa tanda no lo repone otra vez
  const quitarDeTanda = (guardado, tanda, id, f) => {
    const t0 = tanda && guardado[tanda];
    if (!t0 || !t0[id] || (t0[id].f || null) !== (f || null)) return;
    const t = { ...t0 };
    delete t[id];
    if (Object.keys(t).length) guardado[tanda] = t; else delete guardado[tanda];
  };
  // (0.6.1 G2) QUÉ se suelta al reemplazar `previa`, contado exacto (lo dicen la traba y el aviso; nada de «se conserva» genérico)
  const loQueSuelta = (previa, prog) => {
    const its = (previa && previa.items) || [];
    const ef = its.filter((i) => enFlowSinBajar(prog[i.id]));
    const efNo = previa && previa.origen === 'pegado' ? ef.filter((i) => !firmaPegado(i)) : [];
    const med = its.filter((i) => aMedias(prog[i.id]));
    // (0.6.1 fusión G) los que esperan reenviarse tras un envío perdido por el límite (G1): quedan anotados con su registro
    const per = its.filter((i) => conPerdido(prog[i.id]) && !aMedias(prog[i.id]));
    const perNo = previa && previa.origen === 'pegado' ? per.filter((i) => !firmaPegado(i)) : [];
    const sin = its.filter((i) => !terminal(prog[i.id]) && !aMedias(prog[i.id]) && !per.includes(i));
    const t = [];
    if (ef.length > efNo.length) t.push((ef.length - efNo.length) + ' listo' + (ef.length - efNo.length === 1 ? '' : 's') + ' en Flow sin bajar quedan ANOTADOS (los baja Leandro de Flow; si la lista vuelve, no se piden de nuevo)');
    if (efNo.length) t.push(efNo.length + ' listo' + (efNo.length === 1 ? '' : 's') + ' en Flow de UGC con imagen SUBIDA no se pueden anotar (si la volvés a pegar, se generan de nuevo): ' + efNo.slice(0, 4).map((i) => i.id).join(', '));
    if (med.length) t.push(med.length + ' A MEDIAS se pierden (lo generado queda en Flow y, si vuelve, se genera de nuevo y Leandro vuelve a elegir): ' + med.slice(0, 4).map((i) => i.id + ' (' + queAMedias(prog[i.id]) + ')').join(' · ') + (med.length > 4 ? '…' : ''));
    if (per.length > perNo.length) t.push((per.length - perNo.length) + ' con un envío PERDIDO por el límite quedan ANOTADOS (si la lista vuelve, antes de reenviarlos miro Flow: si salió tarde, queda dudoso)');
    if (perNo.length) t.push(perNo.length + ' con un envío PERDIDO por el límite, de UGC con imagen SUBIDA, no se pueden anotar (si la volvés a pegar, se reenvían sin mirar Flow): ' + perNo.slice(0, 4).map((i) => i.id).join(', '));
    if (sin.length) t.push(sin.length + ' sin terminar se sueltan (' + (previa && previa.origen === 'pegado' ? 'volvé a pegarla para correrlos' : 'vuelven con la cola') + ')');
    return { ef, efNo, med, per, perNo, sin, texto: t.join(' · ') };
  };
  // (0.6.1 G2) la traba de un reinicio desde el PUENTE: con ítems A MEDIAS no se suelta la lista (el panel sí, con su confirmación)
  const trabaAMedias = (o, previa, prog) => {
    if (o.origen == null || o.origen === 'panel' || !previa) return null;
    const med = (previa.items || []).filter((i) => aMedias(prog[i.id]));
    if (!med.length) return null;
    return { ok: false, aMedias: med.map((i) => i.id), error: med.length + ' ítem' + (med.length === 1 ? '' : 's') + ' A MEDIAS en la lista cargada (' + (previa.tanda || 'pegada') + '): '
      + med.slice(0, 6).map((i) => i.id + ' (' + queAMedias(prog[i.id]) + ')').join(' · ') + (med.length > 6 ? '…' : '')
      + '. Soltarla los generaría de nuevo y Leandro volvería a elegir: terminalos primero (`empezar`' + (previa.origen === 'cola' ? ' con --pieza ' + [...new Set(med.map((i) => i.pieza).filter(Boolean))].join(' / ') : '') + ', en el proyecto de Flow donde salieron; un límite espera solo) o que Leandro los saltee en el panel' };
  };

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
      if (sc === 'está generando' && CF.huerfano(p, ahora)) continue;   // (28-11) huérfano: no es «en vuelo» (sus tarjetas no se ven hace > 4 min)
      if (sc) { m.push(id + ': ' + sc); continue; }
      if (p.estado === 'dudoso') { m.push(id + ': dudoso (saltealo o reintentalo: su fila en el panel o `alternar`/`reintentar` del puente)'); continue; }
      if (vivo && run.estado === 'pausa' && !['error'].includes(p.estado) && porBajar(p)) m.push(id + ': listo para bajar (la pausa lo baja)');
    }
    for (const [proy, x] of Object.entries(productoSubido || {})) if (x && x.subiendo && ahora - (x.subiendo.t || 0) < 5 * 60e3) m.push('subiendo el producto (…' + String(proy).slice(-8) + ')');
    for (const [n, b] of Object.entries(bajadas || {})) if (b && b.estado === 'en curso' && ahora - (b.t || 0) < 30 * 60e3) m.push('descarga en curso: ' + String(n).split('/').pop());
    for (const n of nombres || []) if (n && ahora - (n.t || 0) < CF.VIDA_NOMBRE_MS) m.push('descarga pedida: ' + String(n.name).split('/').pop());
    return [...new Set(m)];
  };
  CF.CLAVES_OCUPADO = ['run', 'prog', 'bajadas', 'nombres', 'frenoCuenta', 'recarga', 'productoSubido'];
  // (29-11, Leandro «arreglá y dejá clean el re-sizing de las ventanas») MUDAR la pestaña a la ventana propia (Empezar / Seguir) NO
  // es recargar: misma pestaña, sin F5, Flow sigue generando y las descargas siguen. Sólo la frenan los CLICS en curso (la corrida
  // 'corriendo') y una subida (arrastrar a otra ventana la cortaría). Con CF.ocupado (lo de recargar) casi nunca se mudaba: tras una
  // pausa siempre hay algo «generando» / «listo para bajar» y la pausa misma contaba como en vuelo → la ventana nunca quedaba fija.
  CF.noMudar = (o) => {
    const { run = {}, prog = {}, productoSubido = null } = o || {};
    const m = [];
    const ahora = Date.now();
    if (CF.vivo(run || {}) && (run || {}).estado === 'corriendo') m.push('la corrida está corriendo (clics en curso)');
    for (const [id, p] of Object.entries(prog || {})) if (p && typeof p === 'object' && p.subiendo) m.push(id + ': subiendo una imagen a Flow');
    for (const [proy, x] of Object.entries(productoSubido || {})) if (x && x.subiendo && ahora - (x.subiendo.t || 0) < 5 * 60e3) m.push('subiendo el producto (…' + String(proy).slice(-8) + ')');
    return m;
  };

  CF.cargarCola = async (S, o) => {
    const { run, cola: previa, prog = {}, cfg = {}, enFlowGuardado = {} } = await leer(S, ['run', 'cola', 'prog', 'cfg', 'enFlowGuardado']);
    if (CF.corriendo(run)) return { ok: false, error: 'Frená antes de cargar otra lista' };
    const set = {};
    let base = previa;
    let p = prog;
    let reinicio = false;
    const conservados = [];
    const perdidos = [];   // (0.6.1 fusión G) repuestos con su envío perdido (G1)
    const cambiaron = [];
    const c = o.cola;
    if (c) {
      if (!Array.isArray(c.items) || !c.tanda) return { ok: false, error: 'eso no es una cola.json' };
      // (29-11, HERRAMIENTA Chiara) PROYECTO DE LA LISTA: `proyecto` = id (uuid) del proyecto de Flow donde corre ESTA lista (p. ej.
      // «Chiara V5»); sin él, como siempre («Mentra Labs» / el anotado de la cuenta). `ignorar_ajenas` (por defecto: sí con proyecto) =
      // los textos de error dentro de tarjetas de la grilla que NO son de esta lista (las viejas del proyecto) no pausan.
      // `resolucion_minima` = la de generación para ESTA lista (pisa la del panel; p. ej. Omni 720p)
      const lp = CF.proyectoLista(c.proyecto);
      if (c.proyecto != null && c.proyecto !== '' && !lp) return { ok: false, error: 'cola.proyecto no es un id de proyecto de Flow (uuid): ' + String(c.proyecto).slice(0, 60) };
      if (c.resolucion_minima != null && !CF.RESOLUCIONES.includes(String(c.resolucion_minima))) return { ok: false, error: 'cola.resolucion_minima: ' + CF.RESOLUCIONES.join(' o ') };
      // (T2-bis 28-10) una lista PEGADA (b-roll/UGC) sin terminar no se pisa en silencio con una cola de tanda: sus ítems hechos en
      // Flow y no bajados se perderían y, al volver a pegarla, se reenviarían. Igual que cargarPegado sobre una cola: pide «reemplazar».
      // (0.6.1 G2) también si sólo le quedan LISTOS EN FLOW sin bajar: su `prog` es el único rastro (antes se borraba en silencio y,
      // al volver a pegarla, se generaban de nuevo). Con «reemplazar» quedan anotados por firma (enFlowGuardado) y la traba dice qué se suelta
      if (previa && previa.origen === 'pegado' && !o.reemplazar && previa.items.some((i) => !terminal(prog[i.id]) || enFlowSinBajar(prog[i.id]))) {
        const q = loQueSuelta(previa, prog);
        return { ok: false, error: 'Hay una lista pegada (' + previa.items.length + ' ítems) cargada. Con «reemplazar» (--reemplazar): ' + q.texto, pedirReemplazo: true };
      }
      base = {
        origen: 'cola', tanda: c.tanda, corrida: CF.sello(), piezas: c.piezas || {}, cargada: CF.hora(),
        bajarImagenes: c.bajarImagenes === true,   // (0.7.2.13) la cola pide bajar las imágenes elegidas (por defecto quedan en Flow)
        proyecto: lp, ignorar_ajenas: c.ignorar_ajenas === undefined ? !!lp : c.ignorar_ajenas === true,   // (29-11 Chiara)
        resolucion_minima: c.resolucion_minima != null ? String(c.resolucion_minima) : null,
        items: c.items.map((i) => {
          const it = Object.fromEntries(CF.CAMPOS.map((k) => [k, i[k] ?? null]));
          it.adjuntos = CF.adjuntosDe(i);   // (23-11) `ingredientes` → adjuntos (sin el iniciar)
          it.ruta = CF.rutaItem(c.tanda, i.carpeta, i.id);   // (0.7.2.38) «carpeta»: "." = la raíz de la tanda (antes «T/./_variantes»)
          return it;
        }),
      };
      set.cola = base;
      if (!previa || previa.origen !== 'cola' || previa.tanda !== c.tanda || o.reemplazar) {
        if (sueltaResueltos(o, prog)) return ERR_RESUELTOS;
        // (0.6.1 G2) un ítem A MEDIAS (imagen elegida esperando su video, p. ej. re-encolado por un límite) NO se suelta desde el puente:
        // su imagen vive en el proyecto de Flow donde salió y `reemplazar` lo generaría de nuevo (y Leandro volvería a elegir)
        const tm = trabaAMedias(o, previa, prog);
        if (tm) return tm;
        reinicio = true;
        // (0.6.1 F2a) los HECHOS con sus videos en Flow sin bajar NO se pierden al reiniciar (otra tanda o `reemplazar`): se
        // guardan por tanda (enFlowGuardado) con los prompts con que salieron, y al volver a cargar esa tanda se reponen si el
        // prompt es el mismo (si cambió, el video de Flow ya no es el pedido: el ítem vuelve a pendiente). Sin esto se regeneraban (cuota).
        // (0.6.1 G2) los de una lista PEGADA, también: por firma (guardarPrevia)
        const guardado = { ...enFlowGuardado };
        guardarPrevia(previa, prog, guardado, run);
        p = {};
        const viejos = { ...(guardado[c.tanda] || {}) };
        const gp = { ...(guardado[CF.PEGADO_GUARDADO] || {}) };
        for (const it of base.items) {
          const x = viejos[it.id];
          if (x) {
            // (0.6.1 fusión G) un ítem con un envío PERDIDO (G1) vuelve con su registro (si el prompt cambió, es otro envío: no cuenta)
            if ((x.pv || null) === (it.prompt_video || null) && (x.pi || null) === (it.prompt_imagen || null)) {
              p[it.id] = x.p; (x.perdido ? perdidos : conservados).push(it.id); delete viejos[it.id];
              if (x.f && gp[x.f] && gp[x.f].tanda === c.tanda && gp[x.f].id === it.id) delete gp[x.f];   // (RB M2) su gemelo por firma
            } else cambiaron.push(it.id);
            continue;
          }
          // (0.6.1 fusión G, RB M2) CRUCE: el mismo bloque se anotó al soltar una lista PEGADA (por firma) → se repone igual (listo en
          // Flow: no se pide de nuevo · envío perdido: vuelve con su registro). Lo anotado de la cola de OTRA tanda no cruza (F2a: por tanda)
          const f = firmaPegado(it);
          const y = f && gp[f];
          if (y && y.p && !y.tanda) { p[it.id] = y.p; (y.perdido ? perdidos : conservados).push(it.id); delete gp[f]; }
        }
        if (Object.keys(viejos).length) guardado[c.tanda] = viejos; else delete guardado[c.tanda];
        if (Object.keys(gp).length) guardado[CF.PEGADO_GUARDADO] = gp; else delete guardado[CF.PEGADO_GUARDADO];
        set.enFlowGuardado = guardado;
        const logR = [];
        if (conservados.length) logR.push(CF.hora().slice(11) + ' · conservo ' + conservados.length + ' ítem' + (conservados.length === 1 ? '' : 's') + ' listo' + (conservados.length === 1 ? '' : 's') + ' en Flow sin bajar (no se piden de nuevo): ' + conservados.slice(0, 6).join(', ') + (conservados.length > 6 ? '…' : ''));
        if (perdidos.length) logR.push(CF.hora().slice(11) + ' · repongo ' + perdidos.length + ' envío' + (perdidos.length === 1 ? '' : 's') + ' PERDIDO' + (perdidos.length === 1 ? '' : 'S') + ' por el límite (antes de reenviarlo' + (perdidos.length === 1 ? '' : 's') + ' miro Flow): ' + perdidos.slice(0, 6).join(', ') + (perdidos.length > 6 ? '…' : ''));
        // (H14) la pausa «sólo panel» sobrevive a cargar otra lista (si no, con la pestaña muerta el puente podía Empezar)
        Object.assign(set, { prog: p, log: logR, run: { estado: 'inactivo', msg: '', ...(run && run.soloPanel ? { soloPanel: run.soloPanel } : {}) }, resumen: null, opciones: null });
      }
    }
    if (!base || base.origen !== 'cola') return { ok: false, error: 'Cargá también la cola.json' };
    // (0.6.1 F2a) PASAR a otra pieza (`--pieza c1`) sin reiniciar: lo de las OTRAS piezas queda fuera de la vista (ITEMS filtrado) y ni
    // hayDudoso ni `estado` lo ven → lo que resuelve Leandro (rechazo, dudoso, envío sin terminar) frena igual que un `reemplazar`
    if (!reinicio && o.pieza && o.pieza !== (cfg.filtroPieza || '')) {
      const fuera = {};
      for (const it of base.items) if (it.pieza !== o.pieza && p[it.id]) fuera[it.id] = p[it.id];
      if (sueltaResueltos(o, fuera)) {
        const malos = Object.keys(fuera).filter((id) => CF.resueltoDeLeandro(fuera[id]));
        return { ok: false, error: 'hay rechazados/dudosos o envíos sin terminar en otra pieza (' + malos.slice(0, 4).map((id) => id + ': ' + motivoDeLeandro(fuera[id])).join(' · ') + (malos.length > 4 ? '…' : '') + '): los resuelve Leandro desde el panel antes de pasar a ' + o.pieza };
      }
    }
    // (0.6.1 F2a) AVISO (no traba): la pieza nueva va a salir en el proyecto de Flow donde ya salió otra (la pestaña sigue ahí)
    let aviso = null;
    if (!reinicio && o.pieza && run && run.proyecto) {
      const salio = (x) => !!x && !!(x.g_img || x.g_vid || x.t_inicio);
      const antes = [...new Set(base.items.filter((it) => it.pieza !== o.pieza && it.pieza && salio(p[it.id])).map((it) => it.pieza))];
      if (antes.length && !base.items.some((it) => it.pieza === o.pieza && salio(p[it.id]))) {
        // (0.6.1 G2) el aviso dice EXACTO qué queda tras un --reemplazar (antes: «lo que ya está en Flow se conserva», falso para lo a medias)
        const q = loQueSuelta(base, p);
        aviso = o.pieza + ' va a salir en el MISMO proyecto de Flow donde ya salió ' + antes.join(', ') + ' (…' + String(run.proyecto).slice(-12) + ') si la pestaña sigue ahí. Para otro proyecto: abrilo y cargá con --estado --reemplazar: lo bajado vuelve con --estado'
          + (q.ef.length ? ' · ' + q.ef.length + ' listo' + (q.ef.length === 1 ? '' : 's') + ' en Flow sin bajar quedan anotados (no se piden de nuevo)' : '')
          + (q.med.length ? ' · ⛔ ' + q.med.length + ' A MEDIAS (' + q.med.slice(0, 4).map((i) => i.id).join(', ') + ') frenan el --reemplazar hasta terminarlos' : '')
          + ' · lo que no se terminó vuelve a pendiente';
      }
    }
    let enDisco = 0;
    const enFlowManif = [];
    if (o.estado && typeof o.estado === 'object') {
      for (const [id, e] of Object.entries(o.estado)) {
        if (!e || typeof e !== 'object') continue;
        const ks = (e.variantes || []).map((v) => /__v(\d+)/.exec(String(v))).filter(Boolean).map((m) => +m[1]);
        const q = { ...(p[id] || {}) };
        q.k0 = Math.max(q.k0 || 0, ...ks, 0);
        if (['bajado', 'elegido'].includes(e.estado) && q.estado !== 'hecho') { q.estado = 'en disco'; enDisco++; }
        // (0.6.1 G2) «en flow» (lo arma `cola --estado` con el manifiesto <T>/_flow/extension/<id>.json): sus videos quedaron en Flow
        // sin bajar → «hecho» + en_flow (no se generan de nuevo; los baja Leandro). Sólo si este `prog` no anda con nada propio
        else if (e.estado === 'en flow' && e.en_flow && typeof e.en_flow === 'object' && (q.estado || 'pendiente') === 'pendiente'
          && !q.g_img && !q.g_vid && !q.elegida && !q.t_inicio && !q.rechazo && !q.en_flow_antes) {   // en_flow_antes: Leandro lo volvió a pendiente a propósito
          Object.assign(q, { estado: 'hecho', fase: 'hecho', en_flow: e.en_flow, desde: 'manifiesto' });
          enFlowManif.push(id);
        }
        p[id] = q;
      }
      set.prog = p;
    }
    if (o.pieza !== undefined) set.cfg = { ...cfg, filtroPieza: o.pieza || '' };
    await S.set(set);
    const piezas = [...new Set(base.items.map((i) => i.pieza))];
    return { ok: true, lista: base.tanda, items: base.items.length, piezas, enDisco, pieza: o.pieza || '',
      ...(enFlowManif.length ? { en_flow: enFlowManif } : {}), ...(conservados.length ? { conservados } : {}), ...(perdidos.length ? { perdidos } : {}), ...(cambiaron.length ? { cambiaron_de_prompt: cambiaron } : {}), ...(aviso ? { aviso } : {}) };
  };

  // B-ROLL FACTORY / UGC IA pegados. Si la lista actual es «pegada» y no terminó, SE SUMA (así B-ROLL + UGC corren
  // juntos «a la vez»); si terminó (o no hay), arranca una lista nueva con su sello. Una cola de tanda se reemplaza
  // sólo con «reemplazar».
  CF.cargarPegado = async (S, o) => {
    const tipo = o.tipo === 'ugc' ? 'ugc' : 'broll';
    const { run, cola: previa, prog = {}, enFlowGuardado = {} } = await leer(S, ['run', 'cola', 'prog', 'enFlowGuardado']);
    if (CF.corriendo(run)) return { ok: false, error: 'Frená antes de cargar' };
    const lc = CF.carpetaLimpia(o.carpeta);
    if (!lc.ok) return lc;
    const leido = tipo === 'ugc' ? CF.leerUgc(o.texto) : CF.leerBroll(o.texto);
    if (!leido.bloques.length) {
      return { ok: false, error: leido.invalidos.length ? 'Ningún bloque sirve: ' + leido.invalidos.map((i) => i.n + ' ' + i.motivo).join(' · ') : 'Pegá los bloques primero', invalidos: leido.invalidos };
    }
    if (previa && previa.origen === 'cola' && !o.reemplazar) {
      // (0.6.1 G2) el panel muestra este texto en su «¿La reemplazo?»: dice exacto qué queda y qué se pierde
      const q = loQueSuelta(previa, prog);
      return { ok: false, error: 'Hay una cola de tanda (' + previa.tanda + ') cargada' + (q.texto ? '. Si la reemplazo: ' + q.texto : ''), pedirReemplazo: true };
    }
    const sigue = previa && previa.origen === 'pegado' && previa.items.some((i) => !terminal(prog[i.id]));
    if (!sigue && sueltaResueltos(o, prog)) return ERR_RESUELTOS;
    if (!sigue) { const tm = trabaAMedias(o, previa, prog); if (tm) return tm; }
    // (0.6.1 G2) lo que se suelta: sus LISTOS EN FLOW quedan anotados (antes, una pegada nueva sobre una terminada los borraba)
    const guardado = { ...enFlowGuardado };
    let cambioGuardado = !sigue && guardarPrevia(previa, prog, guardado, run).n > 0;
    const gp = { ...(guardado[CF.PEGADO_GUARDADO] || {}) };
    const repuestos = {};
    const conservados = [];
    const perdidos = [];   // (0.6.1 fusión G) bloques repuestos con su envío perdido por el límite (G1)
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
        it.modo = 'Ingredientes';   // (0.7.2.19, Leandro 15-11) a-roll UGC SIEMPRE Ingredientes; el panel ya no ofrece Fotogramas
        it.imagen = b.imagen ? { titulo: b.imagen } : o.subida ? { subida: true } : o.imagen ? { titulo: String(o.imagen).trim() } : null;
        if (!it.imagen) return { ok: false, error: 'UGC: falta la imagen (nombre en Flow o Subir)' };
      }
      cola.items.push(it);
      ids.push(id);
      // (0.6.1 G2) el mismo bloque ya salió en Flow (anotado al soltar su lista) → vuelve «listo en Flow»: no se pide de nuevo
      const fp = firmaPegado(it);
      // (0.6.1 fusión G) o tuvo un envío PERDIDO por el límite (G1) → vuelve pendiente CON su registro: antes de reenviarlo, content.js
      // mira Flow (unas tarjetas tardías serían suyas → dudoso, nunca un 2.º envío del mismo prompt)
      // (0.6.1 fusión G, RB M2) lo anotado al soltar una COLA también está acá por firma (con su `tanda`): se repone y se borra su gemelo
      if (fp && gp[fp] && gp[fp].p) {
        const y = gp[fp];
        repuestos[id] = y.p; (y.perdido ? perdidos : conservados).push(id); delete gp[fp]; cambioGuardado = true;
        if (y.tanda) quitarDeTanda(guardado, y.tanda, y.id, fp);
      }
    }
    if (!ids.length) return { ok: false, error: 'Esos bloques ya estaban en la lista', duplicados };
    const set = { cola };
    if (cambioGuardado) {
      if (Object.keys(gp).length) guardado[CF.PEGADO_GUARDADO] = gp; else delete guardado[CF.PEGADO_GUARDADO];
      set.enFlowGuardado = guardado;
    }
    const logC = conservados.length ? [CF.hora().slice(11) + ' · repongo ' + conservados.length + ' bloque' + (conservados.length === 1 ? '' : 's') + ' que ya salió en Flow sin bajar (no se piden de nuevo; los baja Leandro): ' + conservados.slice(0, 6).join(', ') + (conservados.length > 6 ? '…' : '')] : [];
    if (perdidos.length) logC.push(CF.hora().slice(11) + ' · repongo ' + perdidos.length + ' bloque' + (perdidos.length === 1 ? '' : 's') + ' con un envío PERDIDO por el límite (antes de reenviarlo' + (perdidos.length === 1 ? '' : 's') + ' miro Flow): ' + perdidos.slice(0, 6).join(', ') + (perdidos.length > 6 ? '…' : ''));
    // (H14) igual que en cargarCola: la pausa «sólo panel» no se pierde al empezar una lista nueva
    if (!sigue) Object.assign(set, { prog: repuestos, log: logC, run: { estado: 'inactivo', msg: '', ...(run && run.soloPanel ? { soloPanel: run.soloPanel } : {}) }, resumen: null, opciones: null, cfg: { ...((await leer(S, 'cfg')).cfg || {}), filtroPieza: '' } });
    else if (conservados.length || perdidos.length) set.prog = { ...prog, ...repuestos };
    await S.set(set);
    return { ok: true, lista: sigue ? 'sumada' : 'nueva', corrida: cola.corrida, carpeta: base, nuevos: ids.length, ids, duplicados, invalidos: leido.invalidos, items: cola.items.length,
      ...(conservados.length ? { conservados } : {}), ...(perdidos.length ? { perdidos } : {}) };
  };

  // (0.6.1 G2) «Vaciar» del panel: antes de borrar la lista, sus LISTOS EN FLOW sin bajar quedan anotados (enFlowGuardado, que
  // Vaciar NO borra: es lo único que evita generarlos de nuevo si la lista vuelve). Devuelve cuántos anotó
  // (0.6.1 fusión G) + los que tenían un envío PERDIDO por el límite (G1): `perdidos` (si vuelven, se mira Flow antes de reenviarlos)
  CF.vaciar = async (S) => {
    const { run, cola, prog = {}, enFlowGuardado = {} } = await leer(S, ['run', 'cola', 'prog', 'enFlowGuardado']);
    if (CF.corriendo(run)) return { ok: false, error: 'Frená antes de vaciar' };
    const guardado = { ...enFlowGuardado };
    const r = guardarPrevia(cola, prog, guardado, run);
    if (r.n) await S.set({ enFlowGuardado: guardado });
    await S.remove(['cola', 'prog', 'run', 'log', 'resumen', 'opciones', 'ugcImagen']);
    return { ok: true, anotados: r.ef, ...(r.per ? { perdidos: r.per } : {}) };
  };

  // «reintentar sólo estas filas»: deja pendientes esos ítems (la numeración __vK sigue). Si ya tenía la imagen
  // elegida (b-roll), reintenta desde el VIDEO salvo «todo».
  // (H6) o.origen: un clip RECHAZADO por Flow (prog.rechazo) lo reintenta SÓLO Leandro, desde el panel; si no, va a `no`
  // (27-10 v2m) `mirados`: ids DUDOSOS que la pestaña acaba de mirar en Flow con «no salió nada» (el 2.º toque del panel =
  // reenviar). Es un 3.er argumento a propósito: el cuerpo del puente (o) no puede traerlo. Sin él, un dudoso no se toca.
  // (0.7.2.18 PROCEDIMIENTO «Generar videos sin sonido»; 13-11 Leandro: «ese error sale cuando el clip tiene predisposición a
  // generarse sin sonido … activar la opción que habilita generar clips sin sonido») a-roll → APAGADO · b-roll cuyo fallo anterior
  // fue el error de AUDIO (fallo pasajero vivo, o el que guardó CF.reintentar, también el del panel) → PRENDIDO · si no, null = no se toca
  // (0.7.2.19, Leandro 15-11 en mayúsculas: «los a-roll SIEMPRE PERO SIEMPRE, con INGREDIENTS; NUNCA FOTOGRAMA CON A-ROLL»)
  // Modo de Video de un ítem: a-roll → «Ingredientes» SIEMPRE (la madre/derivada de `iniciar` o la imagen UGC va como
  // INGREDIENTE, nunca en «Iniciar»), aunque el ítem traiga modo «Fotogramas» · b-roll → «Fotogramas» (su imagen en «Iniciar»).
  // Pizarra faceless (modelo «omni», Omni 10 s ×1): sigue en Fotogramas hasta que Leandro confirme (choque abierto 15-11).
  // Única fuente: enviarVideo y el reporte la leen (test: scripts/verificar/test_aroll_ingredientes.py).
  CF.modoVideo = (it) => {
    if (!it || it.tipo === 'imagen') return null;
    if (it.tipo === 'video_broll') return 'Fotogramas';
    // (27-11 LAUCA, Leandro: «lo que yo le di me gusta, generalo en clip») la imagen ❤ ya hecha va en «Inicio», no de ingrediente.
    // Campo propio (no `modo`): un a-roll con modo Fotogramas sigue en Ingredientes (regla 15-11)
    if (it.animar_imagen === true) return 'Fotogramas';
    // (15-11 H77 VELIA, Leandro: «los vas a generar con OMNI INGREDIENTS estos videos ugc») Omni con modo «Ingredientes» explícito
    // en el ítem → Ingredientes; sin modo (la pizarra faceless) sigue en Fotogramas
    if (CF.norm(String(it.modelo || '')) === 'omni') return CF.norm(String(it.modo || '')) === CF.norm('Ingredientes') ? 'Ingredientes' : 'Fotogramas';
    return 'Ingredientes';
  };
  CF.sinSonidoQuiero = (item, p, rxAudio) => {
    if (item.tipo === 'video_aroll') return false;
    const t = (p && ((p.reintento && p.reintento.motivo) || p.fallo_previo)) || '';
    return item.tipo === 'video_broll' && t && new RegExp(rxAudio || 'no se pudo generar el audio', 'i').test(CF.norm(t)) ? true : null;
  };
  // (13-11 H76 c1-B18/B21) qué tocar para sacar un ingrediente de la petición: su cruz (img[alt=cancel] o el mat-icon «cancel», como
  // antes) → {el, como:'cruz'}; sin cruz (el que quedó en un FOTOGRAMA de Vídeo), el ingrediente mismo → {el: ch, como:'tocar'}
  // (Leandro 13-11: «si apretás en el ingrediente que está, se quita. sólo debés apretar en él»). Un «add» NUNCA (lo AGREGA);
  // ext.chip_quitar_tocando: false = sólo la cruz (null, el error de antes). X = SEL.ext. Prueba: test_quitar_ingrediente_fotograma.py
  CF.quitarDeChip = (ch, X) => {
    const t = (x) => (x.textContent || '').trim();
    const cands = [...ch.querySelectorAll(X.chip_quitar_css || 'img[alt=cancel]')];
    const cruz = cands.find((x) => x.tagName === 'IMG' || (X.chip_quitar_textos || ['cancel']).includes(t(x)));
    if (cruz) return { el: cruz, como: 'cruz' };
    if (X.chip_quitar_tocando === false || t(ch) === 'add' || cands.some((x) => t(x) === 'add')) return null;
    return { el: ch, como: 'tocar' };
  };
  // (28-11 MAYLEN, b-roll con madre adjunta: «No encuentro la cruz para sacar el ingrediente» ~40 %, el reintento anda) quitarChips
  // miraba SÓLO chips()[0] una vez: si ése era un «add» (un hueco/botón de agregar, no un ingrediente de la petición) o el chip
  // todavía no tenía su cruz (Flow lo redibuja al pasar de motor), cortaba. Ahora: (1) un «add» no es un ingrediente: no se cuenta
  // ni se toca (CF.chipEsAgregar) · (2) entre TODOS los chips, el primero con cruz · (3) sin cruz, quitarChips espera y vuelve a
  // mirar (ext.chip_quitar_esperas_ms) y recién en la última vuelta (respaldo) toca el ingrediente. → {el, como, ch} o null
  // Consumidor: content.js quitarChips. Prueba: scripts/verificar/test_quitar_ingrediente_fotograma.py (casos lista_*)
  CF.chipEsAgregar = (ch, X) => {
    const t = (x) => (x.textContent || '').trim();
    return t(ch) === 'add' || [...ch.querySelectorAll((X || {}).chip_quitar_css || 'img[alt=cancel]')].some((x) => t(x) === 'add');
  };
  CF.quitarDeChips = (chs, X, respaldo) => {
    const ok = (chs || []).filter((c) => c && !CF.chipEsAgregar(c, X));
    for (const c of ok) { const q = CF.quitarDeChip(c, X); if (q && q.como === 'cruz') return { ...q, ch: c }; }
    if (!respaldo) return null;
    for (const c of ok) { const q = CF.quitarDeChip(c, X); if (q) return { ...q, ch: c }; }
    return null;
  };
  CF.CHIP_ESPERAS_MS = [600, 1200, 2500];
  // (13-11, Leandro 23:10) MEMORIA DE LA CAJA: «que la extensión tenga conciencia de la configuración de la caja de prompt que hay y
  // no tenga que estar constantemente verificando … no cambia a menos que vos lo cambies» (y 03-11: «si ya lo selecciona
  // correctamente que no lo vuelva a chequear»). content.js recuerda lo que DEJÓ puesto (motor, variante, proporción, duración,
  // resolución, ×N, modelo, los ingredientes que puso y el resumen del botón cerrado al irse); acá, sin DOM, se decide si hace falta
  // abrir el panel de ajustes y qué cambiar. Pruebas: verificar/test_memoria_caja.py · maqueta `cola-v2-caja` (aperturas por envío)
  // el grupo de una etiqueta de ajuste (como clase() de content.js, más el motor y la variante)
  CF.cajaGrupo = (et, variantes) => {
    const t = CF.norm(et);
    if (/^(imagen|image|video)$/.test(t)) return 'motor';
    if ((variantes || ['fotogramas', 'ingredientes']).map(CF.norm).includes(t)) return 'variante';
    if (/^\d{1,2} ?s$/.test(t)) return 'd';
    if (/^\d{3,4}p$/.test(t)) return 'p';
    if (/^x\d$/.test(t)) return 'x';
    if (/^\d{1,2}:\d{1,2}$/.test(t)) return 'r';
    return 'otro:' + t;
  };
  CF.cajaGrupos = (etiquetas, variantes) => {
    const o = {};
    for (const e of etiquetas || []) o[CF.cajaGrupo(e, variantes)] = CF.norm(e).replace(/^image$/, 'imagen').replace(/^(\d+)s$/, '$1 s');
    return o;
  };
  // el botón de ajustes CERRADO (Flow real 13-11 23:15: «Vídeo · 720p · 8 s · ▯ · x1»; el ▯ es el ícono crop_9_16) → lo que dice.
  // Lectura PASIVA (no abre nada): es la alarma de un cambio que no hizo la extensión. El modelo y Fotogramas/Ingredientes NO salen acá
  CF.cajaResumen = (texto) => {
    const t = CF.norm(texto);
    const o = {};
    let m;
    if ((m = /\b(imagen|image|video)\b/.exec(t))) o.motor = m[1] === 'image' ? 'imagen' : m[1];
    if ((m = /\b(\d{3,4})p\b/.exec(t))) o.res = m[1] + 'p';
    if ((m = /\b(\d{1,2}) ?s\b/.exec(t))) o.dur = m[1] + ' s';
    if ((m = /\bx(\d)\b/.exec(t))) o.x = 'x' + m[1];
    if ((m = /\bcrop_(\d{1,2})_(\d{1,2})\b/.exec(t) || /\b(\d{1,2}):(\d{1,2})\b/.exec(t))) o.rel = m[1] + ':' + m[2];
    return o;
  };
  // lo que el botón dice AHORA contra lo que decía cuando la extensión cerró el panel (mem.resumen): los campos distintos. El botón
  // que antes decía algo y ahora nada = ['resumen'] (no se sabe). Si nunca dijo nada, no hay alarma (queda sólo la memoria)
  CF.cajaContradice = (mem, leido) => {
    const antes = (mem && mem.resumen) || {};
    if (!Object.keys(antes).length) return [];
    const ahora = leido || {};
    if (!Object.keys(ahora).length) return ['resumen'];
    return ['motor', 'res', 'dur', 'rel', 'x'].filter((k) => (antes[k] || '') !== (ahora[k] || ''));
  };
  // (23-11, FORMATOS-13: pedido 11 s, el botón «Vídeo · 720p · 14 s · x1» y el video de 14 s) gemelo de cajaContradice, pero contra
  // LO PEDIDO: los campos que el botón cerrado dice DISTINTO de las etiquetas (sólo los que dicen los dos). [] = de acuerdo o no se sabe
  CF.cajaDesacuerdo = (etiquetas, leido, variantes) => {
    const g = CF.cajaGrupos(etiquetas, variantes);
    const quiero = { motor: g.motor, res: g.p, dur: g.d, rel: g.r, x: g.x };
    const ahora = leido || {};
    return ['motor', 'res', 'dur', 'rel', 'x'].filter((k) => quiero[k] && ahora[k] && quiero[k] !== ahora[k]);
  };
  // ¿abrir el panel? mem = lo que dejó la extensión (null = no se sabe: F5, otro proyecto, la mano, un aviso, un envío fallado…);
  // q = {etiquetas, modelo, chips (huellas de AHORA), leido (cajaResumen del botón), variantes}. → {abrir, completa, cambia,
  // contradice, chips, motivo}. completa = revisión entera (como antes de la memoria). chips: null (no hay) · 'quitar' (son todos de
  // la extensión y se sabe el motor: se sacan directo) · 'por-imagen' (alguno no lo puso ella o no se sabe el motor: lo de C7, por
  // Imagen, donde tienen su cruz)
  CF.cajaPlan = (mem, q) => {
    q = q || {};
    const et = q.etiquetas || [];
    const ahora = (q.chips || []).map(String);
    const mios = () => {
      const r = ((mem && mem.chips) || []).map(String);
      return ahora.every((h) => { const i = h === '?' ? -1 : r.indexOf(h); if (i < 0) return false; r.splice(i, 1); return true; });
    };
    const chips = (motor) => (!ahora.length ? null : motor && mios() ? 'quitar' : 'por-imagen');
    if (!mem) return { abrir: true, completa: true, cambia: et.slice(), contradice: [], chips: chips(false), motivo: 'no sé cómo está la caja' };
    const contradice = CF.cajaContradice(mem, q.leido);
    if (contradice.length) {
      return { abrir: true, completa: true, cambia: et.slice(), contradice, chips: chips(!contradice.includes('motor') && !contradice.includes('resumen')),
        motivo: 'el botón dice otra cosa (' + contradice.join(', ') + ')' };
    }
    const g = mem.grupos || {};
    const cambia = et.filter((e) => g[CF.cajaGrupo(e, q.variantes)] !== CF.cajaGrupos([e], q.variantes)[CF.cajaGrupo(e, q.variantes)]);
    if (q.modelo && CF.norm(q.modelo) !== CF.norm(mem.modelo || '')) cambia.push('modelo');
    return { abrir: cambia.length > 0, completa: false, cambia, contradice: [], chips: chips(true), motivo: cambia.length ? 'cambia ' + cambia.join(' · ') : 'la misma caja' };
  };
  CF.reintentar = async (S, o, mirados) => {
    const mir = new Set(Array.isArray(mirados) ? mirados : []);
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
      // (13-11 H76 c2-B12, Leandro «solo reintenta c2-B12 tú») `reintentar --lo-pidio-leandro` (true de verdad): Leandro lo pidió en
      // el chat → pasa, como del panel. Saltearlo (CF.alternar) sigue siendo sólo suyo. Prueba: test_reintento_rechazado_pedido.py
      if (p.rechazo && o.origen !== 'panel' && o.lo_pidio_leandro !== true) { no.push(id + ' (rechazado por Flow: lo reintenta Leandro desde el panel)'); continue; }
      // el PUENTE no reenvía un dudoso (ni uno ya salteado que fue dudoso) sin la mirada; el panel, como siempre
      const dg = o.origen !== 'panel' && !mir.has(id) ? CF.dudosoG(p) : null;
      if (dg) { no.push(id + ' (' + (dg.ex ? 'fue dudoso: antes de reenviarlo miro Flow (`reintentar` con la pestaña de Flow abierta)' : CF.sinCompletar(p) || 'dudoso') + ')'); continue; }
      const sc = mir.has(id) ? (CF.sinCompletar(p) === 'está generando' ? 'está generando' : null) : CF.sinCompletar(p);
      if (sc) { no.push(id + ' (' + sc + ')'); continue; }
      // (0.7.2.35 E, `puente_flow.py rebajar-1080 --aplicar`) un video ya BAJADO por debajo de 1080 se vuelve a BAJAR de sus tarjetas
      // (las mismas: no se genera nada) → «vid_lista» con bajados vacío; la numeración __vK sigue (lo bajado antes no se pisa)
      if (o.rebajar) {
        if (!(p.g_vid && p.g_vid.completo && !p.g_vid.fallo)) { no.push(id + ' (no tiene videos generados que volver a bajar)'); continue; }
        const k = Math.max(p.k0 || 0, ...Object.values(p.bajados || {}).map((a) => +((/__v(\d+)/.exec(a) || [0, 0])[1])));
        prog[id] = { k0: k, g_vid: p.g_vid, fase: 'vid_lista', bajados: {}, rebajar: true, t_vid_enviada: p.t_vid_enviada, t_vid_listos: p.t_vid_listos, puntos_video: p.puntos_video, ...(p.elegida ? { elegida: p.elegida } : {}), ...(p.g_img ? { g_img: p.g_img } : {}) };
        hechos.push(id);
        continue;
      }
      // (0.6.1 G2) LISTO EN FLOW desde el puente = generarlo DE NUEVO (videos duplicados en Flow, cuota): sólo con «de_nuevo»
      // explícito (`--todo --de-nuevo`, si Leandro lo pide); y las huellas de lo que ya está en Flow quedan en `en_flow_antes`.
      // (fusión G, revisión RC F1) también SIN `--todo`: uno repuesto del manifiesto (G2 `cola --estado`) no tiene nada que conservar
      // y volvía a pendiente entero. 2.ª llave: traba_puente (puente_flow.py)
      if (p.en_flow && o.origen !== 'panel' && !o.de_nuevo) { no.push(id + ' (listo en Flow: ' + queEnFlow(p.en_flow) + '; está terminado. Generarlo DE NUEVO, sólo si Leandro lo pide: `reintentar ' + id + ' --todo --de-nuevo`)'); continue; }
      const k0 = Math.max(p.k0 || 0, ...Object.values(p.bajados || {}).map((a) => +((/__v(\d+)/.exec(a) || [0, 0])[1])));
      const q = { k0, ...keysAntes(p) };   // (0.7.2.36) sus tarjetas de antes no quedan «sin dueño» en la grilla
      if (p.en_flow || p.en_flow_antes) q.en_flow_antes = [...(p.en_flow_antes || []), ...(p.en_flow ? [p.en_flow] : [])].slice(-5);
      if (!o.todo && it.tipo === 'video_broll' && p.elegida) Object.assign(q, { elegida: p.elegida, fase: 'elegida', t_inicio: p.t_inicio, t_img_enviada: p.t_img_enviada, t_img_listas: p.t_img_listas, t_elegida: p.t_elegida, puntos_imagen: p.puntos_imagen });
      // lo YA GENERADO y sin bajar se conserva (se baja o se elige, no se vuelve a generar), salvo «todo» o rechazo
      if (!o.todo && p.g_vid && p.g_vid.completo && !p.g_vid.fallo && !p.vid_bajado && (p.elegida || it.tipo !== 'video_broll')) Object.assign(q, { g_vid: p.g_vid, fase: 'vid_lista', bajados: p.bajados, bajando: p.bajando, t_vid_enviada: p.t_vid_enviada, t_vid_listos: p.t_vid_listos, puntos_video: p.puntos_video, ...(p.elegida ? { elegida: p.elegida } : {}) });
      if (!o.todo && p.g_img && p.g_img.completo && !p.g_img.fallo && !p.elegida) Object.assign(q, { g_img: p.g_img, fase: 'img_lista', t_inicio: p.t_inicio, t_img_enviada: p.t_img_enviada, t_img_listas: p.t_img_listas, puntos_imagen: p.puntos_imagen });
      if (p.ref_aprendida) q.ref_aprendida = p.ref_aprendida;
      // (13-11, H76 c2-B12) el texto del fallo sigue: CF.sinSonidoQuiero prende «vídeos silenciosos» si fue el error de AUDIO
      const fp = p.error || (p.reintento && p.reintento.motivo);
      if (fp) q.fallo_previo = String(fp).slice(0, 300);
      // (0.6.1 fusión G) el envío PERDIDO por el límite (G1) sigue: el reenvío mira Flow antes (tarjetas tardías → dudoso, no un 2.º envío)
      Object.assign(q, perdidoDe(p) || {});
      prog[id] = q;
      hechos.push(id);
    }
    await S.set({ prog });
    return { ok: true, reintentar: hechos, no };
  };

  // clic en una fila: pendiente ↔ saltear · espera/parado/error/hecho → pendiente de nuevo (K sigue: no pisa nada)
  // (H6) origen: un clip RECHAZADO por Flow lo toca SÓLO Leandro, desde el panel
  // (0.7.2.20) `o` (opcional): lo_pidio_leandro → un RECHAZADO también desde el puente (copia de la llave de CF.reintentar, 13-11);
  // sinEnvio → el ítem está «en curso» SIN ningún envío (la pestaña lo preparaba y paró a pedir la mano): el toque lo SALTEA
  // (antes volvía a «pendiente» y el loop lo preparaba de nuevo → la misma mano otra vez). Lo dice sólo la pestaña (content.js)
  CF.alternar = async (S, id, origen, o = {}) => {
    const { cola, prog = {} } = await leer(S, ['cola', 'prog']);
    if (!cola || !cola.items.some((i) => i.id === id)) return { ok: false, error: (id || '?') + ' no está en la lista' };
    const p = prog[id] || {};
    if (p.rechazo && origen !== 'panel' && o.lo_pidio_leandro !== true) return { ok: false, error: id + ': Flow lo rechazó; lo reintenta o saltea Leandro desde el panel (mirá Flow), o Claude con --lo-pidio-leandro si Leandro se lo pidió en el chat' };
    const sc = CF.sinCompletar(p);
    // (28-11) `alternar <id> --forzar` (o.forzar): un HUÉRFANO (CF.huerfano: generando sin tarjetas a la vista hace > 4 min) vuelve a
    // PENDIENTE sin perder lo hecho (la elegida de un b-roll queda: fase 'elegida'), como reencolar() de content.js; el envío
    // soltado queda en huerfano_soltado y sus claves en keys_antes. Sin --forzar, o sin ser huérfano, como siempre
    if (sc === 'está generando') {
      const huer = CF.huerfano(p);
      if (!(o.forzar === true && huer)) {
        const g0 = [p.g_vid, p.g_img].find((g) => vuela(g) && Number.isFinite(g.sinVer));
        const pista = huer ? ' (sus tarjetas no se ven hace ' + CF.durTexto(Date.now() - g0.sinVer) + ': `alternar ' + id + ' --forzar` lo suelta y lo vuelve a la cola)'
          : g0 ? ' (sus tarjetas no se ven hace ' + CF.durTexto(Date.now() - g0.sinVer) + '; --forzar recién pasados ' + CF.durTexto(CF.HUERFANO_MS) + ')' : '';
        return { ok: false, error: 'Ese ítem está generando: esperá a que termine' + pista };
      }
      const campos = ['g_img', 'g_vid'].filter((c) => vuela(p[c]));
      const fase = campos.includes('g_img') ? null : p.elegida ? 'elegida' : null;
      prog[id] = { ...p, ...Object.fromEntries(campos.map((c) => [c, null])), fase, estado: 'pendiente', error: null,
        huerfano_soltado: { campos, g: campos.map((c) => ({ campo: c, clic: p[c].clic || null, sinVer: p[c].sinVer, seq: p[c].seq })), t: CF.hora(), por: origen === 'panel' ? 'panel' : 'puente' }, ...keysAntes(p) };
      await S.set({ prog });
      return { ok: true, item: id, estado: 'pendiente', huerfano_soltado: true };
    }
    // (0.6.1 F2b) un LISTO EN FLOW (hecho + en_flow: los videos están en Flow y no se bajaron) vive sólo acá: volverlo a pendiente
    // borra su registro y lo GENERA DE NUEVO (videos duplicados en Flow). Desde el puente no; el panel sí (Leandro confirma)
    if (origen !== 'panel' && p.en_flow) return { ok: false, error: id + ': ya está listo en Flow (' + queEnFlow(p.en_flow) + '): está terminado (tocarlo lo volvería a pendiente y lo generaría DE NUEVO sin recordar los que ya están). Generarlo de nuevo lo decide Leandro (en el panel, confirma; o, si lo pidió, `reintentar ' + id + ' --todo --de-nuevo`)' };   // (fusión G, RC F1) sin el «Para volver a tomarlo: reintentar» (no conserva nada)
    // (27-10 v2m) el 2.º toque (salteado → pendiente = REENVÍO) de un ítem que FUE dudoso: desde el puente, sólo con la mirada
    if (origen !== 'panel' && p.exDudoso && ['saltear', 'salteado'].includes(p.estado)) return { ok: false, error: id + ': fue DUDOSO (salteado): para reenviarlo, `reintentar ' + id + '` (antes miro Flow: si no salió nada, lo reenvío)' };
    const k0 = Math.max(p.k0 || 0, ...Object.values(p.bajados || {}).map((a) => +((/__v(\d+)/.exec(a) || [0, 0])[1])));
    // un DUDOSO nunca vuelve a «pendiente» de un toque: 1.º toque = saltear (2.º = pendiente → se reenvía)
    const dg = sc || p.estado === 'dudoso' ? CF.dudosoG(p) : null;
    const sinEnvio = o.sinEnvio === true && p.estado === 'en curso' && !sc;
    prog[id] = { ...((p.estado || 'pendiente') === 'pendiente' || sc || p.estado === 'dudoso' || sinEnvio ? { k0, estado: 'saltear' } : { k0 }), ...keysAntes(p) };   // (0.7.2.36) keys_antes
    // (27-10 v2m) el salteado guarda su envío dudoso: el puente lo mira en Flow antes de un reenvío (el panel no lo necesita)
    if (dg && dg.g) prog[id].exDudoso = { campo: dg.campo, g: dg.g, t: CF.hora(), por: origen === 'panel' ? 'panel' : 'puente' };
    if (p.ref_aprendida) prog[id].ref_aprendida = p.ref_aprendida;
    Object.assign(prog[id], perdidoDe(p) || {});   // (0.6.1 fusión G) el envío PERDIDO por el límite (G1) sigue: el reenvío mira Flow antes
    // (0.6.1 G2) volver a pendiente a un LISTO EN FLOW (el panel, con su confirmación) no borra el rastro de lo que ya está en Flow
    if (p.en_flow || p.en_flow_antes) prog[id].en_flow_antes = [...(p.en_flow_antes || []), ...(p.en_flow ? [p.en_flow] : [])].slice(-5);
    await S.set({ prog });
    return { ok: true, item: id, estado: prog[id].estado || 'pendiente', ...(dg ? { era_dudoso: true } : {}) };
  };

  CF.ajustarCfg = async (S, o) => {
    const cfg = (await leer(S, 'cfg')).cfg || {};
    const rango = (r) => (Array.isArray(r) && r.length === 2 && r.every((x) => Number.isFinite(+x)) && +r[0] <= +r[1] ? [+r[0], +r[1]] : null);
    if (o.a_la_vez !== undefined) { const k = Math.round(+o.a_la_vez); if (k >= 1 && k <= 4) cfg.aLaVez = k; else return { ok: false, error: 'a la vez: 1 a 4' }; }   // (0.7.2.41) tope 4
    if (o.pausa_envio !== undefined) { const r = rango(o.pausa_envio); if (!r) return { ok: false, error: 'pausa_envio: [desde, hasta]' }; cfg.pausaEnvio = r; }
    if (o.pausa_accion !== undefined) { const r = rango(o.pausa_accion); if (!r) return { ok: false, error: 'pausa_accion: [desde, hasta]' }; cfg.pausaAccion = r; }
    if (o.modelo_imagen !== undefined) cfg.modeloImagen = String(o.modelo_imagen || '');
    if (o.modelo_video !== undefined) {   // (0.6.0 v2l) FIJO: otro nombre se rechaza; el mismo (o vacío) sólo borra lo viejo
      if (String(o.modelo_video || '').trim() && CF.norm(o.modelo_video) !== CF.norm(CF.MODELO_VIDEO)) return { ok: false, error: CF.ERR_MODELO_VIDEO };
      delete cfg.modeloVideo;
    }
    if (o.producto !== undefined) cfg.producto = ['siempre', 'nunca'].includes(o.producto) ? o.producto : 'auto';
    if (o.avisos !== undefined) cfg.avisos = !!o.avisos;
    // (0.6.1 v2q) «bajar videos» · (0.7.1 parte B, regla 03-11) PRENDIDO por defecto: «los videos los BAJA LA EXTENSIÓN». El interruptor sigue
    if (o.bajar_videos !== undefined) { if (typeof o.bajar_videos !== 'boolean') return { ok: false, error: 'bajar_videos: true o false' }; cfg.bajarVideos = o.bajar_videos; }
    // (0.7.1 parte B) las cuentas en orden (emails; nunca van en una dirección) · la resolución mínima del video · proyecto por cuenta
    if (o.cuentas !== undefined) {
      const l = (Array.isArray(o.cuentas) ? o.cuentas : String(o.cuentas || '').split(/[\s,;]+/)).map((e) => String(e).trim().toLowerCase()).filter(Boolean);
      const malo = l.find((e) => !/^[a-z0-9._%+-]+@[a-z0-9-]+(\.[a-z0-9-]+)+$/.test(e));
      if (!l.length || malo) return { ok: false, error: 'cuentas: emails separados por coma' + (malo ? ' («' + malo + '» no es un email)' : '') };
      if (new Set(l).size !== l.length) return { ok: false, error: 'cuentas: hay un email repetido' };
      cfg.cuentas = l;
    }
    if (o.resolucion_minima !== undefined) {
      if (!CF.RESOLUCIONES.includes(String(o.resolucion_minima))) return { ok: false, error: 'resolucion_minima: ' + CF.RESOLUCIONES.join(' o ') };
      cfg.resolucionMinima = String(o.resolucion_minima);
    }
    if (o.olvidar_proyecto !== undefined) { const e = String(o.olvidar_proyecto || '').trim().toLowerCase(); if (cfg.proyectos) delete cfg.proyectos[e]; }
    if (o.pieza !== undefined) cfg.filtroPieza = String(o.pieza || '');
    // (0.7.2.23/24, Leandro 20-11) la ventana PROPIA de Flow SIEMPRE arriba, a la derecha 1/3 + 100 px (sí por defecto): la ubica el PUENTE
    // (ventana_flow.py, user32 sin activar); acá sólo vive el interruptor. Se cambia también con la corrida viva (no está en `toca`)
    if (o.ventana_fija !== undefined) { if (typeof o.ventana_fija !== 'boolean') return { ok: false, error: 'ventana_fija: true o false' }; cfg.ventanaFija = o.ventana_fija; }
    await S.set({ cfg });
    return { ok: true, cfg };
  };

  G.ColaFlow = CF;
  if (typeof module !== 'undefined' && module.exports) module.exports = CF;
})(typeof self !== 'undefined' ? self : globalThis);
