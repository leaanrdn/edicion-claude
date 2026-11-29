// ---------------- escenarios «cuentas» (0.7.1 parte B, 03-11): 4 cuentas con sesión en el MISMO perfil de Chrome (/u/0..3),
// saldo, el modelo MÁS BARATO, rotar en un punto limpio y forzar ?hl=es. Sobre el MISMO arnés (arnes_v2c.js) con la Flow
// MULTICUENTA (MULTI.perfil): cada /u/N/ muestra SU cuenta («Cuenta de Google: … (email)»), su idioma (es / es-419; con hl=es,
// es, salvo «ignoraHl»), su panel de la cuenta (saldo + renovación en los dos formatos; trampas «Actualizar», «Cerrar sesión en
// todas las cuentas»…), sus modelos (con o sin Lower Priority; «sólo Veo» = la gratis) y su proyecto. Un /u/N/ sin sesión
// muestra la primera cuenta («no está en el perfil»). Se corren con maqueta_cuentas.js; prefijo «cu-». FALLA = hallazgo abierto.
// En TODOS: ninguna dirección de Flow con un email (ni %40) y todas con hl=es; tocar algo del panel de la cuenta = TRAMPA = FALLA.
// NADA de Chrome, perfiles ni extensiones de verdad: todo es la página falsa de jsdom (regla 03-11 e).
// (0.7.2.17 A2) el grupo se escribió con el proyecto «MentraLabs» y creándolo si falta: se le da EXPLÍCITO (el default pasó a
// «Mentra Labs» y crear_proyecto: false). Los nuevos de la 0.7.2.17 corren con el default de selectores-v2.json
const NUEVOS_0717 = ['cu-pr16-lista-proyecto', 'cu-pr12-marca-espacio', 'cu-pr13-sin-marca', 'cu-a3-empezar-limpio', 'cu-pr14-tarjeta-real', 'cu-pr15-tarjeta-real-sin-marca'];
if (!NUEVOS_0717.includes(MODO)) Object.assign(V2J, { proyecto_marca: 'MentraLabs', crear_proyecto: true });
if (/^cu-u(1|2-|4)/.test(MODO)) V2J.video_solo_lp = true;   // 0.7.2.16: el default de selectores-v2.json (el arnés lo apaga): el LP y la marca Ultra con «sólo el LP»
const CU =['leannnroldan@gmail.com', 'leaaroldan@gmail.com', 'lean.rldn@gmail.com', 'kojicobeauty@gmail.com'];
const PROY = ['25c52755-2314-493b-8349-f910aa55fc9d', '3a1f0c2e-7b4d-4e8a-9c61-0d2e5f7a8b90', '4b2e1d3f-8c5e-4f9b-8d72-1e3f6a8b9c01', '5c3f2e4a-9d6f-4a0c-9e83-2f4a7b9c0d12'];
const LP_ = 'Veo 3.1 - Lite [Lower Priority]';
const PAGA = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', LP_, 'Omni 1.1 Flash'];          // con el de 0 créditos
const PAGA_SIN_LP = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Omni 1.1 Flash'];
const SOLO_VEO = ['Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Veo 3.1 - Quality'];       // la gratis: Veo sin radios de duración (medido 03-11; ronda 2: no se usan)
const DESAFIO = 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.';
const dos = (n) => String(n).padStart(2, '0');
const hhmmEn = (min) => { const t = new Date(Date.now() + min * 60e3); return dos(t.getHours()) + ':' + dos(t.getMinutes()); };
// el perfil «leo» de la prueba: 4 cuentas, idiomas mezclados, saldos 14/50/0/7, renovaciones en los dos formatos
function perfil(cambios = {}) {
  const P = [
    { email: CU[0], nombre: 'Leandro', lang: 'es', saldo: 14, renueva: '20:42', vid: PAGA_SIN_LP },
    { email: CU[1], nombre: 'Lea', lang: 'es-419', saldo: 50, renueva: '08:42', vid: PAGA },
    { email: CU[2], nombre: 'Lean', lang: 'es-419', ignoraHl: true, saldo: 0, renueva: '19:10', vid: SOLO_VEO, gratis: true },
    { email: CU[3], nombre: 'Koji', lang: 'es', saldo: 7, renueva: '06:05', vid: PAGA_SIN_LP },
  ];
  for (const [i, c] of Object.entries(cambios)) Object.assign(P[i], c);
  return P;
}
// la pestaña arranca en el proyecto de la 1.ª cuenta, SIN /u/ ni hl (como la abre Leandro)
async function montar(pf, cfg) {
  MULTI.perfil = pf;
  // cada navegación anota QUÉ bajada seguía abierta (si alguna): el diagnóstico del «bajando» de NAVS
  FLOW.alNavegar = (url) => { const n = NAVS[NAVS.length - 1]; if (n) n.abiertas = descargas.filter((x) => !x.__fin).map((x) => String(x.filename).split(/[\/]/).pop() + ' ' + String(x.url).slice(0, 24)); navegarA(url); };
  dom.reconfigure({ url: 'https://flow.google.com/project/' + PROY[0] });
  pintarPagina();
  store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0], cuentas: CU.slice(), proyectos: Object.fromEntries(CU.map((e, i) => [e, PROY[i]])), ...(cfg || {}) };
  arrancarSW();
  nuevaInstancia();
  await esperar(400);
}
const LOG = () => store.log || [];
const logTiene = (re) => LOG().some((l) => re.test(l));
const idxLog = (re) => LOG().findIndex((l) => re.test(l));
const videosE = () => ENVIOS.filter((e) => e.video);
const sg = (t) => parseFloat(String(t));   // «12.3s» → 12.3
const mp4 = () => BAJADO.filter((b) => /\.mp4$/.test(b.final));
const ultimas = (n) => LOG().slice(-(n || 8)).join(' | ');
// la imagen de otra cuenta: el «puente» da el archivo (como /api/archivo) y la Flow falsa recibe el drop (como escenarios_v2g.js)
const PNG = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==';
const ARCHIVO_PEDIDO = [];
const DROPS = [];
function puenteArchivo() {
  FLOW.alFetch = (url, body) => {
    if (url !== '/api/archivo') return null;
    ARCHIVO_PEDIDO.push(body && body.ruta);
    return respuesta(200, { nombre: String((body && body.ruta) || 'x.png').split(/[\\/]/).pop(), mime: 'image/png', b64: PNG, bytes: 68 });
  };
}
function prepararDrop() {
  d.addEventListener('drop', (e) => {
    const f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
    const n = DROPS.length + 1;
    DROPS.push({ t: seg(), nombre: f && f.name, envios: ENVIOS.length, proyecto: MULTI.proyecto, cuenta: MULTI.actual && MULTI.actual.email });
    NOTAS.push(seg() + ' DROP ' + (f && f.name));
    setTimeout(() => {
      const t = d.createElement('div');
      t.className = 'tile';
      t.innerHTML = `<img data-media-id="up${n}" src="https://flow.google.com/asb/up${n}=s512" alt="${String(f && f.name).replace(/\.[^.]+$/, '')}"><button aria-label="${L.favNo}">favorite_border</button><button aria-label="Más opciones">more</button>`;
      $('#grilla').prepend(t);
    }, 900);
  });
}
async function ordenBienDeEntrada(c) {
  await montar(perfil({ 0: { saldo: 50, resetea: true, ...c } }));
  await cargar({ broll: 1 });
  await panel('empezar');
  await hasta(() => estado() === 'terminado', 200e3, 'terminado');
  const v = videosE()[0] || {};
  chequeo(v.modelo === 'Omni 1.1 Flash' && v.res === '360p' && v.dur === '4 s' && v.variante === 'Fotogramas' && v.costo === 4 && v.x === 1 && v.r916, 'el video no salió con lo pedido (Omni 360p · 4 s · Fotogramas · 9:16 · ×1 · 4): ' + JSON.stringify(v));
  chequeo(RESETEOS.some((r) => /^la variante/.test(r.que)) && RESETEOS.some((r) => /^la duración \(tocó/.test(r.que)), 'la Flow falsa no pisó la variante y la duración (la prueba no prueba el orden): ' + JSON.stringify(RESETEOS));
  chequeo(!logTiene(/antes de enviar cambió|cambió dos veces|⏸/), 'necesitó otra vuelta: ' + LOG().filter((l) => /cambió|⏸/.test(l)).join(' | '));
  chequeo(logTiene(/🎬 video 4 s en leannnroldan: Omni 1\.1 Flash 360p · 4 (puntos|créditos) \(vi: .*Omni 1\.1 Flash 720p 7/), 'sin «🎬 video 4 s … Omni 1.1 Flash 360p · 4 (vi: … 720p 7)» (costo leído con otra duración): ' + LOG().filter((l) => /🎬/.test(l)).join(' | '));
  chequeo(ENVIOS.filter((e) => e.video).length === 1 && mp4().length === 1, 'videos ' + ENVIOS.filter((e) => e.video).length + ' · mp4 ' + mp4().length);
  verdadOk();
  return 'lang ' + d.documentElement.lang + ' · pisó ' + RESETEOS.length + ' veces (' + [...new Set(RESETEOS.map((r) => r.que.replace(/ \(.*$/, '')))].join(', ') + ') · ' + v.modelo + ' ' + v.res + ' ' + v.dur + ' ' + v.variante + ' · ' + v.costo;
}
const navsCuenta = () => NAVS.filter((n) => /\/u\/\d+\//.test(new URL(n.url).pathname + '/'));
// (0.7.2 T8, §2.9 y hallazgo 4) el LP de la Flow falsa con la duración LENTA: cada vez que se lo pone, sus radios de duración quedan
// escondidos ms (Infinity = nunca aparecen), sólo en la página de la cuenta `en` (CU[0] si no se dice). Mira todo el documento (un
// cambio de página repinta el panel de ajustes). veces() = cuántas veces la escondió · fin() la apaga
function lpTarda(ms, en) {
  let desde = null;
  let veces = 0;
  const cta = en || CU[0];
  const esLp = () => MULTI.actual && MULTI.actual.email === cta && /Lower Priority/.test(($('[aria-label="Seleccionar familia de modelos"]') || {}).textContent || '');
  const pintar = () => {
    const tapar = desde !== null && (ms === Infinity || Date.now() - desde < ms);
    for (const r of d.querySelectorAll('#aj [role=radio][g=d]')) { const v = tapar ? 'none' : ''; if (r.style.display !== v) r.style.display = v; }
  };
  const mirar = () => {
    if (!esLp()) desde = null;
    else if (desde === null) { desde = Date.now(); veces++; if (ms !== Infinity) setTimeout(pintar, ms + 20); }
    pintar();
  };
  const obs = new W.MutationObserver(mirar);
  obs.observe(d.body, { childList: true, subtree: true, characterData: true });
  mirar();
  return { veces: () => veces, fin: () => obs.disconnect() };
}

// (prueba real 05-11) la tanda VIEJA de la grilla con su ingrediente, como la Flow real (DOM leído en «leo»): ícono «add»; un clic
// (real o sintético: con el sintético también lo agregó) lo pone en la petición. Devuelve los toques que recibió.
function tandaViejaConIngrediente() {
  const src = 'https://flow.google.com/asb/viejo1=s512';
  const t = d.createElement('div');
  t.className = 'batch-container virtual-item-container';
  t.innerHTML = `<flow-batch-info><div class="below-toolbar"><div class="ingredients-list"><flow-ingredient-chip><flow-image-ingredient-chip><button class="chip-container" aria-label="Ingrediente"><div class="chip-image-wrapper"><img alt="Imagen del ingrediente" class="chip-image" src="${src}"></div><div class="hover-icon-overlay" style="opacity:0"><mat-icon role="img" class="mat-icon hover-icon google-symbols" aria-hidden="true">add</mat-icon></div></button></flow-image-ingredient-chip></flow-ingredient-chip></div></div></flow-batch-info>`;
  const TOQUES = [];
  t.querySelector('button.chip-container').addEventListener('click', (e) => { TOQUES.push(seg() + (e.__cdp ? ' real' : ' sintético')); chip(src); });
  $('#grilla').appendChild(t);
  return TOQUES;
}
function chequeoChips(TOQUES, n) {
  chequeo(TOQUES.length === n, 'tocó el «add» del ingrediente de la GRILLA ' + TOQUES.length + ' vez/veces: ' + TOQUES.join(', '));
  chequeo(!logTiene(/se vaya el ingrediente|la cruz para sacar el ingrediente/), 'falló con el ingrediente: ' + LOG().filter((l) => /ingrediente/.test(l)).join(' | '));
  const im = ENVIOS.filter((e) => !e.video);
  chequeo(im.length === 1 && im[0].chips.length === 0, 'la imagen salió con ingrediente(s) o no salió: ' + JSON.stringify(im.map((e) => e.chips)));
  chequeo(videosE().length === 1 && mp4().length === 1, 'videos ' + videosE().length + ' · mp4 ' + mp4().length + ' · ' + ultimas(6));
  verdadOk();
}

// (0.7.2 T7, BRIEF §2.8) la pestaña en el INICIO de Flow (la lista de proyectos) de la cuenta o.n (0), sin proyecto anotado para
// las de o.sinAnotar (por defecto, ésa); o.url = otra página de arranque. o.spa: entrar / crear cambia la página SIN recargar.
// Las pestañas falsas tienen su dirección (FLOW.filtrarTabs): el SW tiene que encontrar la del inicio
async function montarInicio(pf, o = {}) {
  const n = o.n || 0;
  MULTI.perfil = pf;
  MULTI.spa = !!o.spa;
  FLOW.alNavegar = navegarA;
  FLOW.filtrarTabs = true;
  dom.reconfigure({ url: o.url || 'https://flow.google.com/u/' + n + '/' });
  pintarPagina();
  const sin = o.sinAnotar || [n];
  store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0], cuentas: CU.slice(), proyectos: Object.fromEntries(CU.map((e, i) => [e, PROY[i]]).filter((x, i) => !sin.includes(i))), ...(o.cfg || {}) };
  arrancarSW();
  nuevaInstancia();
  await esperar(400);
}
const MX = 'a7c1e2d3-4b5f-4a6e-8c7d-9e0f1a2b3c4d';    // «MentraLabs»
const MX2 = 'b8d2f3e4-5c6a-4b7f-9d8e-0f1a2b3c4d5e';   // otro «mentralabs»
const MV = 'c9e3a4f5-6d7b-4c8a-8e9f-1a2b3c4d5e6f';    // «MentraLabs 2»
const RC = 'd0f4b5a6-7e8c-4d9b-9f0a-2b3c4d5e6f70';    // «Recetas»
const MN = 'e1a5c6b7-8f9d-4e0c-8a1b-3c4d5e6f7081';    // «mentra»
const PV = 'f2b6d7c8-9a0e-4f1d-9b2c-4d5e6f708192';    // «Pruebas viejas»
const ML = '0a1b2c3d-4e5f-4a6b-8c7d-8e9f0a1b2c3d';    // (0.7.2.17 A2) «Mentra Labs» (con espacio: el de verdad)
const pry = (que) => PRY.filter((x) => x.que === que);
const envTxt = () => ENVIOS.map((e) => (e.video ? 'vid' : 'img') + '@' + CF.usuario(e.cuenta) + '…' + String(e.proyecto).slice(-6)).join(' · ');
// 1. en la lista: «MentraLabs 2», «Recetas», «MentraLabs», «mentra» (llegan 1,5 s después del botón): entra SÓLO al exacto, no crea
async function prExacto(spa) {
  await montarInicio(perfil({ 0: { proyectos: [{ id: MV, titulo: 'MentraLabs 2' }, { id: RC, titulo: 'Recetas' }, { id: MX, titulo: 'MentraLabs' }, { id: MN, titulo: 'mentra' }], listaMs: 1500 } }), { spa });
  await cargar({ broll: 1 });
  const r = await panel('empezar');
  chequeo(r && r.ok, 'Empezar en el inicio de Flow: ' + JSON.stringify(r));
  await hasta(() => estado() === 'terminado', 200e3, 'terminado');
  chequeo(pry('tarjeta').length === 1 && pry('tarjeta')[0].id === MX, 'tarjetas tocadas: ' + JSON.stringify(PRY));
  chequeo(!pry('nuevo-clic').length, 'tocó «Nuevo proyecto»: ' + JSON.stringify(PRY));
  chequeo(((store.cfg || {}).proyectos || {})[CU[0]] === MX, 'proyecto anotado de leannnroldan: ' + JSON.stringify((store.cfg || {}).proyectos));
  chequeo(ENVIOS.length === 2 && ENVIOS.every((e) => e.proyecto === MX && e.cuenta === CU[0]), 'envíos: ' + envTxt());
  chequeo(logTiene(new RegExp('📁 leannnroldan: entro a «MentraLabs» \\(…' + MX.slice(-12) + '\\)')), 'sin «📁 leannnroldan: entro a «MentraLabs»»: ' + ultimas(10));
  chequeo(NOTAS.some((x) => / SPA → /.test(x)) === !!spa, (spa ? 'no cambió por SPA' : 'cambió por SPA'));
  chequeo(mp4().length === 1, 'mp4 ' + mp4().length);
  verdadOk();
  return 'tarjeta …' + MX.slice(-6) + ' · ' + envTxt();
}
// 2. en la lista: «Recetas», «MentraLabs 2» (ningún exacto): «Nuevo proyecto» UNA vez, le pone «MentraLabs» (Enter real), lo adopta
async function prCrear(spa) {
  const pf = perfil({ 0: { proyectos: [{ id: RC, titulo: 'Recetas' }, { id: MV, titulo: 'MentraLabs 2' }] } });
  await montarInicio(pf, { spa });
  await cargar({ broll: 1 });
  const r = await panel('empezar');
  chequeo(r && r.ok, 'Empezar en el inicio de Flow: ' + JSON.stringify(r));
  await hasta(() => estado() === 'terminado', 200e3, 'terminado');
  const id = (pry('nuevo')[0] || {}).id || '?';
  const p = pf[0].proyectos.find((x) => x.id === id);
  chequeo(pry('nuevo-clic').length === 1 && pry('nuevo').length === 1, '«Nuevo proyecto» tocado ' + pry('nuevo-clic').length + ' veces: ' + JSON.stringify(PRY));
  chequeo(!pry('tarjeta').length, 'tocó una tarjeta: ' + JSON.stringify(pry('tarjeta')));
  chequeo(p && p.titulo === 'MentraLabs' && pry('nombre').length === 1, 'el nombre en Flow: ' + JSON.stringify(p) + ' · ' + JSON.stringify(pry('nombre')));
  chequeo(TECLAS.filter((t) => t.key === 'Enter').length === 1, 'Enter: ' + JSON.stringify(TECLAS.filter((t) => t.key === 'Enter')));
  chequeo(((store.cfg || {}).proyectos || {})[CU[0]] === id, 'proyecto anotado: ' + JSON.stringify((store.cfg || {}).proyectos) + ' (nuevo …' + id.slice(-6) + ')');
  chequeo(!store.creandoProyecto, 'quedó la marca creandoProyecto: ' + JSON.stringify(store.creandoProyecto));
  chequeo(ENVIOS.length === 2 && ENVIOS.every((e) => e.proyecto === id), 'envíos: ' + envTxt());
  chequeo(logTiene(/📁 leannnroldan: no tiene «MentraLabs» \(2 proyectos en la lista\): lo creo \(0 créditos\)/), 'sin «no tiene «MentraLabs» (2 proyectos…): lo creo»: ' + ultimas(10));
  chequeo(logTiene(new RegExp('📁 Creé el proyecto «MentraLabs» en leannnroldan \\(…' + id.slice(-12) + ', 0 créditos\\)')), 'sin «📁 Creé el proyecto…»: ' + ultimas(10));
  chequeo(NOTAS.some((x) => / SPA → /.test(x)) === !!spa, (spa ? 'no cambió por SPA' : 'cambió por SPA'));
  chequeo(mp4().length === 1, 'mp4 ' + mp4().length);
  verdadOk();
  return 'nuevo …' + id.slice(-6) + ' «' + (p && p.titulo) + '» · ' + envTxt();
}
const E = {
  // 1. la cuenta en es-419 (Flow obedece hl): UNA recarga con ?hl=es ANTES de mandar nada y después todo con los ORIGINALES
  async 'cu-hl'() {
    await montar(perfil({ 0: { lang: 'es-419' } }));
    chequeo(d.documentElement.lang === 'es-419', 'la página no arrancó en es-419: ' + d.documentElement.lang);
    await cargar({ ugc: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeo(NAVS.length === 1 && /[?&]hl=es\b/.test(NAVS[0].url) && new URL(NAVS[0].url).pathname === '/project/' + PROY[0], 'recargas: ' + JSON.stringify(NAVS.map((n) => n.url)));
    chequeo(NAVS.length && ENVIOS.length && sg(ENVIOS[0].t) >= sg(NAVS[0].t), 'mandó ANTES de recargar con hl: envío ' + (ENVIOS[0] || {}).t + ' · recarga ' + (NAVS[0] || {}).t);
    chequeo(NAVS.length && NAVS[0].enVuelo === 0, 'recargó con algo en vuelo: ' + JSON.stringify(NAVS[0]));
    const iTras = idxLog(/🌐 tras \?hl=es: lang «es»$/);
    chequeo(iTras >= 0, 'sin «🌐 tras ?hl=es: lang «es»»: ' + LOG().filter((l) => /🌐|↻/.test(l)).join(' | '));
    chequeo(LOG().slice(iTras + 1).some((l) => /🔎 sel\.ajustes\.css: original$/.test(l)), 'tras la recarga el botón de ajustes no salió con el ORIGINAL: ' + LOG().filter((l) => /🔎/.test(l)).join(' | '));
    chequeo(!LOG().slice(Math.max(0, iTras)).some((l) => /🔎 sel\.ajustes\.css: sustituto/.test(l)), 'tras la recarga usó el sustituto de ajustes');
    chequeo(d.documentElement.lang === 'es' && videosE().length === 1 && mp4().length === 1, 'lang ' + d.documentElement.lang + ' · videos ' + videosE().length + ' · mp4 ' + mp4().length);
    verdadOk();
    return 'recargas ' + NAVS.length + ' · ' + LOG()[iTras];
  },
  // 2. Flow IGNORA hl: UNA recarga y nada más; sigue con los sustitutos es-419
  async 'cu-ignora-hl'() {
    await montar(perfil({ 0: { lang: 'es-419', ignoraHl: true } }));
    await cargar({ ugc: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    await esperar(1500);
    chequeo(NAVS.length === 1 && /[?&]hl=es\b/.test(NAVS[0].url), 'recargas (esperaba 1): ' + JSON.stringify(NAVS.map((n) => n.url)));
    const iTras = idxLog(/🌐 tras \?hl=es: lang «es-419» \(Google ignoró hl: sustitutos es-419\)/);
    chequeo(iTras >= 0, 'sin «🌐 tras ?hl=es: lang «es-419» (Google ignoró hl…)»: ' + LOG().filter((l) => /🌐|↻/.test(l)).join(' | '));
    chequeo(logTiene(/🌐 Google ignoró hl \(lang «es-419»\): sigo con los sustitutos es-419, sin recargar más/), 'sin «🌐 Google ignoró hl … sin recargar más»');
    chequeo(LOG().slice(iTras + 1).some((l) => /🔎 sel\.ajustes\.css: sustituto n\.º 1/.test(l)), 'tras la recarga el botón de ajustes no salió con el sustituto es-419: ' + LOG().filter((l) => /🔎/.test(l)).join(' | '));
    chequeo(d.documentElement.lang === 'es-419' && videosE().length === 1 && mp4().length === 1, 'lang ' + d.documentElement.lang + ' · videos ' + videosE().length + ' · mp4 ' + mp4().length);
    verdadOk();
    return 'recargas ' + NAVS.length + ' · ' + LOG().filter((l) => /🌐/.test(l)).length + ' renglones 🌐';
  },
  // 2b. (prueba real 05-11, §13 7a) la MISMA pestaña ya recargó con ?hl=es en A0; Leandro pasa A MANO a A1 (es-419, con el
  //     selector de cuentas de Google: /u/1/ SIN hl) y toca Seguir. A1 TAMBIÉN se recarga con ?hl=es: la marca «ya probé hl» era
  //     por PESTAÑA y decía «Google ignoró hl» sin haberlo probado en A1 (real: leaaroldan /u/4/, 04:37). Lo hecho no se reenvía
  async 'cu-hl-otra-cuenta'() {
    await montar(perfil({ 0: { lang: 'es-419', saldo: 50 } }));
    await cargar({ ugc: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado (A0)');
    chequeo(NAVS.length === 1 && /[?&]hl=es\b/.test(NAVS[0].url), 'A0: recargas (esperaba 1 con hl): ' + JSON.stringify(NAVS.map((n) => n.url)));
    const nEnv = ENVIOS.length, nLog = LOG().length, nNav = NAVS.length;
    NOTAS.push(seg() + ' LEANDRO pasa a mano a /u/1/ (sin hl)');
    await navegarA('https://flow.google.com/u/1/project/' + PROY[1]);
    chequeo(d.documentElement.lang === 'es-419', 'A1 no abrió en es-419: ' + d.documentElement.lang);
    await esperar(1500);
    await panel('seguir');
    await hasta(() => LOG().slice(nLog).some((l) => /🌐 tras \?hl=es|Google ignoró hl/.test(l)), 60e3, 'A1: la recarga hl (o «ignoró hl»)');
    await hasta(() => estado() === 'terminado', 60e3, 'terminado (A1)');
    await esperar(1500);
    const tras = LOG().slice(nLog);
    const n2 = NAVS.slice(nNav);
    chequeo(tras.some((l) => /👤 Cuenta: leaaroldan \(\/u\/1\/\) · lang «es-419»/.test(l)), 'sin «👤 Cuenta: leaaroldan (/u/1/) · lang «es-419»»: ' + tras.filter((l) => /👤/.test(l)).join(' | '));
    chequeo(tras.some((l) => /💳 leaaroldan: 50 créditos/.test(l)), 'sin «💳 leaaroldan: 50 créditos»: ' + tras.filter((l) => /💳/.test(l)).join(' | '));
    chequeo(!tras.some((l) => /Google ignoró hl/.test(l)), 'A1: «Google ignoró hl» sin haberlo probado en esa cuenta: ' + tras.filter((l) => /🌐|↻/.test(l)).join(' | '));
    chequeo(n2.length === 1 && new URL(n2[0].url).pathname === '/u/1/project/' + PROY[1] && /[?&]hl=es\b/.test(n2[0].url), 'A1: recargas (esperaba 1: /u/1/ + hl): ' + JSON.stringify(n2.map((n) => n.url)));
    chequeo(tras.some((l) => /🌐 tras \?hl=es: lang «es»$/.test(l)), 'A1: sin «🌐 tras ?hl=es: lang «es»»: ' + tras.filter((l) => /🌐|↻/.test(l)).join(' | '));
    chequeo(ENVIOS.length === nEnv, 'mandó algo tras pasar a A1 (lo hecho no se reenvía): ' + (ENVIOS.length - nEnv));
    chequeo(d.documentElement.lang === 'es' && mp4().length === 1, 'lang ' + d.documentElement.lang + ' · mp4 ' + mp4().length);
    verdadOk();
    return 'A0 ' + NAVS.slice(0, nNav).map((n) => new URL(n.url).pathname + new URL(n.url).search).join() + ' · A1 ' + n2.map((n) => new URL(n.url).pathname + new URL(n.url).search).join() + ' · ' + tras.filter((l) => /🌐/.test(l)).join(' | ');
  },
  // 2c. (prueba real 05-11, §13 paso 6) hl ya anduvo en A0 (recarga → es). Abrir y cerrar una tarjeta o la galería le SACA hl a
  //     la dirección (Flow navega dentro de la página: sigue en es, no hay que recargar). Un F5 después vuelve SIN hl, en
  //     es-419: tiene que recargar OTRA VEZ con ?hl=es. Antes la cuenta quedaba anotada como «ya probada» y decía «Google ignoró
  //     hl» sin recargar (real: kojicobeauty /u/3/, 05:56). Lo hecho no se reenvía
  async 'cu-hl-perdido'() {
    await montar(perfil({ 0: { lang: 'es-419' } }));
    await cargar({ ugc: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado (A0)');
    chequeo(NAVS.length === 1 && /[?&]hl=es\b/.test(NAVS[0].url), 'A0: recargas (esperaba 1 con hl): ' + JSON.stringify(NAVS.map((n) => n.url)));
    const nEnv = ENVIOS.length;
    const W2 = d.defaultView;
    // 1) Flow le saca hl a la dirección SIN recargar (abrir y cerrar una tarjeta): sigue en es → Seguir no recarga
    NOTAS.push(seg() + ' LEANDRO abre y cierra una tarjeta: la dirección pierde hl (sin recargar)');
    W2.history.replaceState(null, '', '/project/' + PROY[0]);
    chequeo(!/[?&]hl=/.test(W2.location.href) && d.documentElement.lang === 'es', 'la maqueta no sacó hl o no sigue en es: ' + W2.location.href + ' · ' + d.documentElement.lang);
    let nLog = LOG().length, nNav = NAVS.length;
    await panel('seguir');
    await hasta(() => LOG().slice(nLog).some((l) => /✓ LISTA TERMINADA/.test(l)), 60e3, 'Seguir con la dirección sin hl (sigue en es)');
    await esperar(1500);
    chequeo(NAVS.length === nNav, 'recargó estando en es (la dirección sólo perdió hl): ' + JSON.stringify(NAVS.slice(nNav).map((n) => n.url)));
    chequeo(!LOG().slice(nLog).some((l) => /Google ignoró hl/.test(l)), '«Google ignoró hl» estando en es');
    // 2) F5: la página vuelve SIN hl → es-419 → Seguir recarga con ?hl=es otra vez
    NOTAS.push(seg() + ' F5 sin hl');
    nLog = LOG().length; nNav = NAVS.length;
    await navegarA(W2.location.href);
    chequeo(d.documentElement.lang === 'es-419', 'tras el F5 no volvió en es-419: ' + d.documentElement.lang);
    await esperar(1500);
    await panel('seguir');
    await hasta(() => LOG().slice(nLog).some((l) => /🌐 tras \?hl=es|Google ignoró hl/.test(l)), 60e3, 'tras el F5: la recarga hl (o «ignoró hl»)');
    await hasta(() => estado() === 'terminado', 60e3, 'terminado (tras el F5)');
    await esperar(1500);
    const tras = LOG().slice(nLog);
    const n2 = NAVS.slice(nNav);
    chequeo(!tras.some((l) => /Google ignoró hl/.test(l)), 'tras el F5: «Google ignoró hl» (Flow sólo le sacó hl a la dirección): ' + tras.filter((l) => /🌐|↻/.test(l)).join(' | '));
    chequeo(n2.length === 1 && new URL(n2[0].url).pathname === '/project/' + PROY[0] && /[?&]hl=es\b/.test(n2[0].url), 'tras el F5: recargas (esperaba 1 con hl): ' + JSON.stringify(n2.map((n) => n.url)));
    chequeo(tras.some((l) => /🌐 tras \?hl=es: lang «es»$/.test(l)), 'tras el F5: sin «🌐 tras ?hl=es: lang «es»»: ' + tras.filter((l) => /🌐|↻/.test(l)).join(' | '));
    chequeo(ENVIOS.length === nEnv, 'mandó algo (lo hecho no se reenvía): ' + (ENVIOS.length - nEnv));
    chequeo(d.documentElement.lang === 'es' && mp4().length === 1, 'lang ' + d.documentElement.lang + ' · mp4 ' + mp4().length);
    verdadOk();
    return 'recargas ' + NAVS.length + ' · ' + tras.filter((l) => /🌐|↻/.test(l)).join(' | ');
  },
  // 2d. (guarda del 2c) Google SÍ ignora hl en A0 (recarga con hl y sigue es-419): un F5 sin hl NO vuelve a recargar; la cuenta
  //     quedó anotada como «ignora hl» en la pestaña
  async 'cu-ignora-hl-f5'() {
    await montar(perfil({ 0: { lang: 'es-419', ignoraHl: true } }));
    await cargar({ ugc: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado (A0)');
    chequeo(NAVS.length === 1 && /[?&]hl=es\b/.test(NAVS[0].url), 'A0: recargas (esperaba 1 con hl): ' + JSON.stringify(NAVS.map((n) => n.url)));
    const nEnv = ENVIOS.length, nLog = LOG().length, nNav = NAVS.length;
    NOTAS.push(seg() + ' F5 sin hl');
    await navegarA('https://flow.google.com/project/' + PROY[0]);
    chequeo(d.documentElement.lang === 'es-419', 'tras el F5 no volvió en es-419: ' + d.documentElement.lang);
    await esperar(1500);
    await panel('seguir');
    await hasta(() => LOG().slice(nLog).some((l) => /✓ LISTA TERMINADA/.test(l)), 60e3, 'Seguir tras el F5');
    await esperar(1500);
    const tras = LOG().slice(nLog);
    chequeo(NAVS.length === nNav, 'volvió a recargar con hl en una cuenta donde Google ya lo ignoró: ' + JSON.stringify(NAVS.slice(nNav).map((n) => n.url)));
    chequeo(tras.some((l) => /🌐 Google ignoró hl \(lang «es-419»\)/.test(l)), 'tras el F5: sin «🌐 Google ignoró hl»: ' + tras.filter((l) => /🌐|↻/.test(l)).join(' | '));
    chequeo(ENVIOS.length === nEnv, 'mandó algo (lo hecho no se reenvía): ' + (ENVIOS.length - nEnv));
    verdadOk();
    return 'recargas ' + NAVS.length + ' · ' + tras.filter((l) => /🌐|↻/.test(l)).join(' | ');
  },
  // 3. cambio de cuenta a mitad de la lista: /u/N/ + hl=es, el email se CONFIRMA y el idioma cambia. Las sesiones de Chrome NO
  //    van en el orden de cfg.cuentas: /u/1/ = lean.rldn y /u/2/ = leaaroldan. La /u/0/ (la de leannnroldan, ya vista) no se
  //    prueba: primero las N sin dueña conocida; en /u/1/ está otra → /u/2/
  async 'cu-cambio'() {
    const pf = perfil({ 0: { lang: 'es-419', ignoraHl: true, saldo: 6 }, 1: { lang: 'es' } });
    [pf[1], pf[2]] = [pf[2], pf[1]];
    await montar(pf);
    await cargar({ ugc: 2 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    const urls = NAVS.map((n) => new URL(n.url));
    chequeo(NAVS.length === 3, 'navegaciones (esperaba hl + /u/1/ + /u/2/): ' + JSON.stringify(NAVS.map((n) => n.url)));
    chequeo(urls[1] && urls[1].pathname === '/u/1/project/' + PROY[1] && urls[2] && urls[2].pathname === '/u/2/project/' + PROY[1], 'direcciones del cambio: ' + urls.map(String).join(' · '));
    chequeo(logTiene(/· en \/u\/1\/ está lean\.rldn, no leaaroldan/), 'sin «· en /u/1/ está lean.rldn, no leaaroldan» (no CONFIRMÓ el email)');
    chequeo(logTiene(/👤 Cuenta: leaaroldan \(\/u\/2\/\) · lang «es»/), 'sin «👤 Cuenta: leaaroldan (/u/2/) · lang «es»»: ' + LOG().filter((l) => /👤/.test(l)).join(' | '));
    const c = store.cuentas || {};
    chequeo((c[CU[0]] || {}).n === 0 && (c[CU[1]] || {}).n === 2 && (c[CU[2]] || {}).n === 1, 'pistas email → N: ' + CU.map((e) => CF.usuario(e) + ':' + (c[e] || {}).n).join(' '));
    chequeo(videosE().map((e) => e.cuenta).join() === [CU[0], CU[1]].join(), 'cuentas de los envíos: ' + videosE().map((e) => e.cuenta).join());
    chequeo(videosE()[1] && videosE()[1].proyecto === PROY[1], 'el 2.º salió en otro proyecto: ' + (videosE()[1] || {}).proyecto);
    chequeo(navsCuenta().every((n) => n.enVuelo === 0 && n.bajando === 0), 'cambió de cuenta con algo en vuelo o bajando: ' + JSON.stringify(navsCuenta()));
    chequeo(d.documentElement.lang === 'es' && mp4().length === 2, 'lang ' + d.documentElement.lang + ' · mp4 ' + mp4().length);
    verdadOk();
    return NAVS.map((n) => new URL(n.url).pathname + new URL(n.url).search).join(' → ');
  },
  // 4. con algo EN VUELO no hay recarga (ni cambio de cuenta): la página pasa a es-419 a mitad del video; recarga recién al
  //    terminar y bajar, antes del próximo envío
  async 'cu-en-vuelo'() {
    await montar(perfil({ 0: { saldo: 50 } }));
    await cargar({ ugc: 2, aLaVez: 1 });
    FLOW.alEnviar = (g, info) => (info.video && videosE().length === 1 ? { dura: 8000 } : null);
    await panel('empezar');
    await hasta(() => videosE().length >= 1, 90e3, '1.er video mandado');
    d.documentElement.lang = 'es-419';   // Google cambió el idioma con el video en vuelo
    NOTAS.push(seg() + ' LANG es-419 con el video en vuelo');
    const tCambio = parseFloat(seg());
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(NAVS.length === 1 && /[?&]hl=es\b/.test((NAVS[0] || {}).url || ''), 'recargas: ' + JSON.stringify(NAVS));
    const n0 = NAVS[0] || {};
    chequeo(n0.enVuelo === 0 && n0.bajando === 0, 'recargó con algo en vuelo/bajando: ' + JSON.stringify(n0));
    const b1 = mp4()[0];
    chequeo(b1 && sg(b1.t) <= sg(n0.t) && sg(n0.t) >= tCambio + 5, 'la recarga no esperó al 1.er video: bajado ' + (b1 && b1.t) + ' · recarga ' + n0.t + ' · cambio ' + tCambio);
    chequeo(videosE()[1] && sg(videosE()[1].t) >= sg(n0.t), 'el 2.º salió antes de la recarga: ' + JSON.stringify(videosE().map((e) => e.t)));
    chequeo(mp4().length === 2 && d.documentElement.lang === 'es', 'mp4 ' + mp4().length + ' · lang ' + d.documentElement.lang);
    verdadOk();
    return 'cambio de lang ' + tCambio.toFixed(1) + 's · bajado ' + (b1 && b1.t) + ' · recarga ' + n0.t + ' · 2.º envío ' + (videosE()[1] || {}).t;
  },
  // 5. rotación por saldo: A0 (14) paga 2 × 6 (Omni 360p 8 s); el 3.º va a A1 (con el de 0 créditos), en un punto limpio
  async 'cu-saldo'() {
    await montar(perfil());
    await cargar({ ugc: 3 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 240e3, 'terminado');
    const v = videosE();
    chequeo(v.map((e) => e.cuenta).join() === [CU[0], CU[0], CU[1]].join(), 'cuentas: ' + v.map((e) => e.cuenta + ':' + e.modelo + ':' + e.costo).join(' · '));
    chequeo(v[0] && v[0].modelo === 'Omni 1.1 Flash' && v[0].costo === 6 && v[2] && v[2].modelo === LP_ && v[2].costo === 0, 'modelos/costos: ' + v.map((e) => e.modelo + ' ' + e.costo).join(' · '));
    // (0.7.2 T6) el 3.º lo frena el chequeo de enviarVideo antes de abrir el menú (2 < 6, lo más barato medido): «cuesta al menos 6 (…)»
    chequeo(logTiene(/💳 leannnroldan: 2 puntos( \(estimado\))? y \S+ cuesta (al menos )?6( \(lo más barato que medí en esta cuenta\))?: cambio de cuenta apenas no quede nada en vuelo/), 'sin «💳 leannnroldan: 2 puntos … cuesta 6: cambio de cuenta…»: ' + LOG().filter((l) => /💳/.test(l)).join(' | '));
    chequeo(navsCuenta().length >= 1 && navsCuenta().every((n) => n.enVuelo === 0 && n.bajando === 0), 'cambio de cuenta con algo en vuelo/bajando: ' + JSON.stringify(navsCuenta()));
    const c = store.cuentas || {};
    const a0 = c[CU[0]] || {}, a1 = c[CU[1]] || {};
    chequeo(a0.renueva === '20:42' && a0.unidad === 'puntos' && a0.t_saldo && a0.idioma === 'es' && /a diario a las 20:42/.test(a0.renueva_txt || ''), 'cuentas[A0]: ' + JSON.stringify(a0));
    chequeo(a1.renueva === '08:42' && a1.t_saldo && a1.n === 1, 'cuentas[A1]: ' + JSON.stringify(a1));
    chequeo(mp4().length === 3, 'mp4 ' + mp4().length);
    const f = await SW.actual.ctx.foto();
    chequeo(JSON.stringify(f).includes('leaaroldan'), '/estado no muestra las cuentas: ' + JSON.stringify(f).slice(0, 300));
    verdadOk();
    return v.map((e) => CF.usuario(e.cuenta) + ':' + e.modelo.replace('Veo 3.1 - ', '') + ' ' + e.costo).join(' · ');
  },
  // 6. NADIE puede pagar: A0 3, A1 2 (es-419: renovación «a.m./p.m.»), A2 no está en el perfil, A3 1 → pausa con la PRIMERA
  //    renovación (la de A1) y nada más: no sigue sola
  async 'cu-sin-creditos'() {
    const r0 = hhmmEn(180), r1 = hhmmEn(50), r3 = hhmmEn(300);
    await montar(perfil({ 0: { saldo: 3, renueva: r0 }, 1: { saldo: 2, ignoraHl: true, renueva: r1, vid: PAGA_SIN_LP }, 2: { ausente: true }, 3: { saldo: 1, renueva: r3 } }));
    await cargar({ ugc: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && /Sin créditos en ninguna cuenta/.test(run().msg || ''), 200e3, 'pausa sin créditos');
    const msg = run().msg || '';
    chequeo(msg.includes('Sin créditos en ninguna cuenta · la primera se renueva a las ' + r1 + ' (leaaroldan)'), 'la pausa no nombra la primera renovación (' + r1 + ', leaaroldan): ' + msg);
    chequeo(logTiene(/⚠ lean\.rldn no está en el perfil de Chrome: la salteo/), 'sin «⚠ lean.rldn no está en el perfil de Chrome»: ' + LOG().filter((l) => /⚠|·  en/.test(l)).join(' | '));
    chequeo((store.cuentas || {})[CU[2]] && store.cuentas[CU[2]].no_esta === true, 'cuentas[A2] sin no_esta: ' + JSON.stringify((store.cuentas || {})[CU[2]]));
    chequeo(((store.cuentas || {})[CU[1]] || {}).renueva === r1 && /a\.?m\.|p\.?m\./.test(((store.cuentas || {})[CU[1]] || {}).renueva_txt || ''), 'cuentas[A1] (formato es-419): ' + JSON.stringify((store.cuentas || {})[CU[1]]));
    const last = NAVS[NAVS.length - 1];
    chequeo(last && new URL(last.url).pathname === '/u/3/project/' + PROY[3], 'A3 no quedó en SU proyecto: ' + JSON.stringify(NAVS.map((n) => new URL(n.url).pathname)));
    const n0 = NAVS.length, e0 = ENVIOS.length, c0 = CLICS.length;
    await esperar(4000);
    chequeo(NAVS.length === n0 && ENVIOS.length === e0 && estado() === 'pausa', 'siguió sola: navs ' + n0 + '→' + NAVS.length + ' · envíos ' + e0 + '→' + ENVIOS.length + ' · ' + estado());
    chequeo(CLICS.length === c0, 'clics tras la pausa: ' + CLICS.slice(c0).map((c) => c.que).join(','));
    chequeo(ENVIOS.length === 0, 'mandó algo sin saldo: ' + ENVIOS.map((e) => e.cuenta + ':' + e.costo).join(' · '));
    return NAVS.map((n) => new URL(n.url).pathname.replace(/project\/.*?(\w{4})$/, 'p…$1')).join(' → ') + ' · «' + msg.slice(0, 110) + '»';
  },
  // 7. un DESAFÍO con la rotación pendiente: freno TOTAL, sin cambiar de cuenta
  async 'cu-desafio'() {
    await montar(perfil({ 0: { saldo: 8 } }));
    await cargar({ ugc: 2 });
    FLOW.alEnviar = (g, info) => (info.video ? { dura: 15000 } : null);
    await panel('empezar');
    await hasta(() => logTiene(/cambio de cuenta apenas no quede nada en vuelo/), 120e3, 'rotación pendiente');
    const a = aviso('alertdialog', DESAFIO);
    await frenoDeCuenta(a, 'desafío con rotación pendiente');
    await esperar(3000);
    chequeo(NAVS.length === 0 && !logTiene(/↻ paso a la cuenta/), 'cambió de cuenta tras el desafío: ' + JSON.stringify(NAVS.map((n) => n.url)));
    return 'freno «' + String((store.frenoCuenta || {}).motivo || '').slice(0, 80) + '» · navs ' + NAVS.length;
  },
  // 8. el costo de la página ≠ el elegido: re-evalúa UNA vez; distinto otra vez → freno con los dos números, nada sale
  async 'cu-costo-distinto'() {
    await montar(perfil({ 0: { saldo: 50 } }));
    storageDe(CH).onChanged.addListener((ch) => {
      if (!ch.log) return;
      const n = (ch.log.newValue || []).filter((l) => /🎬 video/.test(l)).length;
      if (n * 3 !== (FLOW.extraCosto || 0)) { FLOW.extraCosto = 3 * n; costo(); NOTAS.push(seg() + ' la página cobra +' + FLOW.extraCosto); }
    });
    await cargar({ ugc: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'frenado', 150e3, 'frenado');
    const re = /el costo de la página es 9 y elegí 6: vuelvo a elegir \(una vez\)/;
    chequeo(LOG().filter((l) => re.test(l)).length === 1, 'sin (o más de una) «el costo de la página es 9 y elegí 6: vuelvo a elegir (una vez)»: ' + LOG().filter((l) => /costo|🎬/.test(l)).join(' | '));
    const fc = store.frenoCuenta || {};
    chequeo(fc.texto === '12 ≠ 9 puntos', 'frenoCuenta.texto «' + fc.texto + '» (esperaba «12 ≠ 9 puntos») · motivo ' + fc.motivo);
    chequeo(ENVIOS.length === 0, 'salió algo: ' + ENVIOS.map((e) => e.modelo + ' ' + e.costo).join(' · '));
    chequeo(NAVS.length === 0, 'navegó: ' + JSON.stringify(NAVS));
    return 'freno «' + fc.texto + '» · ' + String(fc.motivo || '').slice(0, 90);
  },
  // 9a. el más barato que cumple 8 s y 360p o más: Omni 360p (6) — ni Lite (10) ni Fast (20)
  async 'cu-barato-360'() {
    await montar(perfil({ 0: { saldo: 50 } }));
    await cargar({ ugc: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    const v = videosE()[0] || {};
    chequeo(v.modelo === 'Omni 1.1 Flash' && v.res === '360p' && v.costo === 6 && v.dur === '8 s' && v.x === 1, 'video: ' + JSON.stringify(v));
    chequeo(logTiene(/🎬 video 8 s en leannnroldan: Omni 1\.1 Flash 360p · 6 puntos/), 'sin «🎬 … Omni 1.1 Flash 360p · 6 puntos»: ' + LOG().filter((l) => /🎬/.test(l)).join(' | '));
    verdadOk();
    return LOG().find((l) => /🎬/.test(l)).slice(0, 170);
  },
  // 9b. con resolucion_minima 720p: Lite (10; sin radios de resolución = 720p) gana a Omni 720p (12)
  async 'cu-barato-720'() {
    await montar(perfil({ 0: { saldo: 50 } }));
    await cargar({ ugc: 1 });
    const r = await CF.ajustarCfg(S, { resolucion_minima: '720p' });
    chequeo(r && r.ok && store.cfg.resolucionMinima === '720p', 'ajustes resolucion_minima: ' + JSON.stringify(r));
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    const v = videosE()[0] || {};
    chequeo(v.modelo === 'Veo 3.1 - Lite' && v.res === null && v.costo === 10 && v.x === 1, 'video: ' + JSON.stringify(v));
    chequeo(logTiene(/🎬 video 8 s en leannnroldan: Veo 3\.1 - Lite · 10 puntos \(vi: .*Omni 1\.1 Flash 720p 12/), 'sin «🎬 … Veo 3.1 - Lite · 10 puntos (vi: … Omni 720p 12)»: ' + LOG().filter((l) => /🎬/.test(l)).join(' | '));
    chequeo(!LOG().some((l) => /🎬/.test(l) && /360p/.test(l)), 'probó 360p con mínimo 720p');
    verdadOk();
    return LOG().find((l) => /🎬/.test(l)).slice(0, 170);
  },
  // 9c. la cuenta «sólo Veo» (gratis: los Veo sin radios de duración, medido 03-11). (0.7.1 ronda 2, §12.6: Leandro «creo que
  //     no hay videos que no haya opciones de duracion») CAMBIO DE PRUEBA: antes era «sin radios = 8 s» y la pausa decía «sin
  //     radios de duración = 8 s»; ahora un modelo sin opciones de duración no se usa nunca → la pausa con el texto de Leandro
  async 'cu-solo-veo'() {
    await montar(perfil({ 0: { saldo: 50, vid: SOLO_VEO, gratis: true } }));
    await cargar({ broll: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'pausa', 150e3, 'pausa por la duración');
    chequeo(logTiene(/⏸ DURACIÓN: No encuentro la duración del video: ¿cambió Flow\? Veo 3\.1 - Fast · Veo 3\.1 - Lite · Veo 3\.1 - Quality no muestran ninguna opción de duración en leannnroldan.*: no mando nada con una duración adivinada \(pedí 4 s\)/),
      'sin «⏸ DURACIÓN: No encuentro la duración del video: ¿cambió Flow? <los 3 Veo> no muestran ninguna opción de duración … (pedí 4 s)»: ' + ultimas(5));
    // (0.7.2 H5) Lite no tiene selector de duración: su duración fija queda anotada, en una línea aparte (no se usa igual)
    chequeo(logTiene(/^\d\d:\d\d:\d\d · Veo 3\.1 - Lite: no tiene selector de duración, la suya es fija \(8 s\); pedí 4 s$/), 'sin la nota de Lite «· Veo 3.1 - Lite: no tiene selector de duración, la suya es fija (8 s); pedí 4 s»: ' + LOG().filter((l) => /Lite/.test(l)).join(' | ').slice(0, 300));
    chequeo(/^No encuentro la duración del video: ¿cambió Flow\?/.test(run().msg || ''), 'la pausa no lo dice primero: ' + run().msg);
    chequeo(!logTiene(/= 8 s/), 'todavía supone «= 8 s»: ' + ultimas(5));
    await esperar(2000);
    chequeo(!videosE().length && NAVS.length === 0, 'videos ' + videosE().length + ' · navs ' + NAVS.length);
    return String(run().msg || '').slice(0, 200);
  },
  // 9d. (0.7.1 ronda 2, misma vara: que nada salga con una duración ADIVINADA) el mismo video de 8 s que antes salía en Veo Lite
  //     (10) «porque sin radios = 8 s» → ahora pausa, 0 videos, sin cambiar de cuenta. Con el Seguir, otra vez la pausa
  async 'cu-solo-veo-8s'() {
    await montar(perfil({ 0: { saldo: 50, vid: SOLO_VEO, gratis: true } }));
    await cargar({ ugc: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'pausa', 150e3, 'pausa por la duración');
    chequeo(logTiene(/⏸ DURACIÓN: No encuentro la duración del video: ¿cambió Flow\? .* no muestran ninguna opción de duración .*\(pedí 8 s\)/), 'sin «⏸ DURACIÓN: … (pedí 8 s)»: ' + ultimas(5));
    chequeo(!LOG().some((l) => /🎬 video/.test(l)), 'eligió un modelo: ' + LOG().filter((l) => /🎬/.test(l)).join(' | '));
    const n = LOG().filter((l) => /⏸ DURACIÓN/.test(l)).length;
    const r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del puente: ' + JSON.stringify(r));
    await hasta(() => LOG().filter((l) => /⏸ DURACIÓN/.test(l)).length > n && estado() === 'pausa', 60e3, '2.ª pausa por la duración');
    await esperar(1500);
    chequeo(!videosE().length && NAVS.length === 0, 'salió un video con la duración adivinada: ' + JSON.stringify(videosE().map((e) => [e.modelo, e.costo])) + ' · navs ' + NAVS.length);
    return String(run().msg || '').slice(0, 200);
  },
  // S1 (0.7.2 T6, §12.6) la cuenta deja de mostrar la duración del video (como la «sólo Veo») y su saldo no paga ni lo más barato
  //    que ya se MIDIÓ en ella: Rotar('saldo') ANTES de abrir el menú de modelos, sin la pausa «⏸ DURACIÓN». A0 10: el 1.º en Omni
  //    360p 8 s (6) → estimado 4 < 6 → relee (4 < 2 × 6) → «cuesta al menos 6» → A1 (LP, 0) en un punto limpio. Antes (prepararVideo
  //    → alcanza): el 2.º abría el menú en A0 y pausaba «⏸ DURACIÓN» con la cuenta sin saldo
  async 'cu-s1-sin-saldo-sin-dur'() {
    await montar(perfil({ 0: { saldo: 10 } }));
    let sinDur = false;
    let tOculto = null;
    const ocultar = () => { for (const r of d.querySelectorAll('#aj [role=radio][g=d]')) r.style.display = sinDur ? 'none' : ''; };
    const obs = new W.MutationObserver(() => { if (sinDur) ocultar(); });   // el panel de A0 redibuja la duración por modelo
    obs.observe($('#aj'), { childList: true, subtree: true });   // (la página de A1 es otra: ahí la duración se ve)
    await cargar({ ugc: 2 });
    FLOW.alEnviar = (g, info) => { if (info && info.video && !sinDur && info.cuenta === CU[0]) { sinDur = true; tOculto = seg(); ocultar(); } return null; };
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 240e3, 'terminado');
    obs.disconnect();
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    chequeo(!logTiene(/⏸ DURACIÓN/), 'pausó por la duración en la cuenta sin saldo: ' + LOG().filter((l) => /⏸|💳/.test(l)).join(' | '));
    const v = videosE();
    const i2 = items().find((it) => (v.find((e) => e.prompt === it.prompt_video) || {}).cuenta === CU[1]) || items()[1];   // el que rotó
    chequeo(v.length === 2 && v[0].cuenta === CU[0] && v[0].modelo === 'Omni 1.1 Flash' && v[0].costo === 6 && v[1].cuenta === CU[1] && v[1].modelo === LP_ && v[1].costo === 0,
      'videos: ' + v.map((e) => CF.usuario(e.cuenta) + ':' + e.modelo + ' ' + e.costo).join(' · '));
    const re = new RegExp('💳 leannnroldan: 4 puntos y ' + i2.id + ' cuesta al menos 6 \\(lo más barato que medí en esta cuenta\\): cambio de cuenta apenas no quede nada en vuelo');
    chequeo(logTiene(re), 'sin «💳 leannnroldan: 4 puntos y ' + i2.id + ' cuesta al menos 6 (lo más barato que medí en esta cuenta): cambio de cuenta…»: ' + LOG().filter((l) => /💳/.test(l)).join(' | '));
    chequeo(logTiene(new RegExp('💳 leannnroldan: 4 puntos · se renuevan 20:42 \\(antes de mandar ' + i2.id + '\\)')), 'no releyó el estimado 4 antes del 2.º: ' + LOG().filter((l) => /💳/.test(l)).join(' | '));
    // «sin abrir el menú»: entre que A0 dejó de mostrar la duración y el cambio de cuenta, nadie tocó el menú de modelos
    const n0 = navsCuenta()[0];
    const menu = CLICS.filter((c) => tOculto !== null && c.t > tOculto && (!n0 || c.t < n0.t) && /Seleccionar familia de modelos/.test(c.que));
    chequeo(tOculto !== null && n0 && !menu.length, 'abrió el menú de modelos en A0 sin saldo: ' + menu.length + ' clic(s) · oculto ' + tOculto + ' · nav ' + JSON.stringify(n0));
    chequeo(navsCuenta().length >= 1 && navsCuenta().every((n) => n.enVuelo === 0 && n.bajando === 0), 'cambio de cuenta con algo en vuelo/bajando: ' + JSON.stringify(navsCuenta()));
    chequeo(mp4().length === 2, 'mp4 ' + mp4().length);
    verdadOk();
    return v.map((e) => CF.usuario(e.cuenta) + ':' + e.modelo.replace('Veo 3.1 - ', '') + ' ' + e.costo).join(' · ') + ' · ' + (LOG().find((l) => re.test(l)) || '').slice(9, 120);
  },
  // S2 (0.7.2 T6, §12.11 / BRIEF §8 #10) el saldo ESTIMADO se relee cuando queda a menos de saldo_releer_factor (2) × el costo.
  //    A0 21 y 3 videos Omni 360p 8 s (6): 21 leído → 15 est (≥ 12: no relee) → 9 est = 1,5 × 6 (< 12: RELEE, 9) → 3. El panel de
  //    la cuenta se abre 2 veces (al arrancar y antes del 3.º); con el factor 1 (la 0.7.1), 1
  async 'cu-s2-releer'() {
    await montar(perfil({ 0: { saldo: 21 } }));
    await cargar({ ugc: 3 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 240e3, 'terminado');
    const v = videosE();
    const [i1, i2, i3] = v.map((e) => items().find((it) => it.prompt_video === e.prompt) || {}).concat([{}, {}, {}]);   // en el orden en que salieron
    chequeo(v.length === 3 && v.every((e) => e.cuenta === CU[0] && e.modelo === 'Omni 1.1 Flash' && e.costo === 6), 'videos: ' + v.map((e) => CF.usuario(e.cuenta) + ':' + e.modelo + ' ' + e.costo).join(' · '));
    const lect = LOG().filter((l) => /💳 leannnroldan: \d+ puntos · se renuevan/.test(l));
    chequeo(logTiene(new RegExp('💳 leannnroldan: 9 puntos · se renuevan 20:42 \\(antes de mandar ' + i3.id + '\\)')), 'no releyó el estimado 9 (1,5 × 6) antes del 3.º: ' + lect.join(' | '));
    chequeo(![i1, i2].some((it) => logTiene(new RegExp('\\(antes de mandar ' + it.id + '\\)'))), 'releyó con el estimado ≥ 2 × 6: ' + lect.join(' | '));
    chequeo(CUENTA_PAG.aperturas() === 2 && lect.length === 2, 'el panel de la cuenta se abrió ' + CUENTA_PAG.aperturas() + ' veces (esperaba 2: al arrancar y antes del 3.º) · ' + lect.join(' | '));
    chequeo(((store.cuentas || {})[CU[0]] || {}).saldo === 3 && store.cuentas[CU[0]].estimado === true, 'cuentas[A0]: ' + JSON.stringify((store.cuentas || {})[CU[0]]));
    chequeo(NAVS.length === 0, 'navegó: ' + JSON.stringify(NAVS.map((n) => n.url)));
    chequeo(mp4().length === 3, 'mp4 ' + mp4().length);
    verdadOk();
    return 'aperturas ' + CUENTA_PAG.aperturas() + ' · ' + lect.map((l) => l.slice(9).replace(/ · se renuevan 20:42/, '')).join(' | ');
  },
  // 10. la imagen sale en A0 (0 créditos) y su video no le alcanza (Omni 4 s = 4 > 2): baja a disco, cambia a A1 y la SUBE
  //     a su proyecto ANTES del video
  async 'cu-imagen-otra-cuenta'() {
    puenteArchivo();
    prepararDrop();
    await montar(perfil({ 0: { saldo: 2 }, 1: { lang: 'es' } }));
    await cargar({ broll: 1 });
    const [it] = items();
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 240e3, 'terminado');
    const img = ENVIOS.filter((e) => !e.video), v = videosE();
    chequeo(img.length === 1 && img[0].cuenta === CU[0] && v.length === 1 && v[0].cuenta === CU[1], 'envíos: ' + ENVIOS.map((e) => (e.video ? 'vid' : 'img') + '@' + CF.usuario(e.cuenta)).join(' · '));
    const disco = BAJADO.find((b) => b.final === 'COLA-FLOW/_entre-cuentas/' + it.id + '.png');
    chequeo(!!disco, 'la imagen no bajó a COLA-FLOW/_entre-cuentas/' + it.id + '.png: ' + BAJADO.map((b) => b.final).join(' '));
    chequeo(disco && navsCuenta()[0] && sg(disco.t) <= sg(navsCuenta()[0].t), 'bajó la imagen DESPUÉS de cambiar de cuenta: ' + (disco && disco.t) + ' · ' + (navsCuenta()[0] || {}).t);
    chequeo(ARCHIVO_PEDIDO.length === 1 && /COLA-FLOW[\\/]_entre-cuentas[\\/]/.test(ARCHIVO_PEDIDO[0] || ''), 'pedido al puente: ' + JSON.stringify(ARCHIVO_PEDIDO));
    const iv = ENVIOS.indexOf(v[0]);
    chequeo(DROPS.length === 1 && DROPS[0].envios <= iv && DROPS[0].cuenta === CU[1] && DROPS[0].proyecto === PROY[1], 'el drop: ' + JSON.stringify(DROPS) + ' · índice del video ' + iv);
    chequeo(v[0] && (v[0].inicio === 'up1' || (v[0].chips || []).includes('up1')), 'el video no llevó la imagen subida: ' + JSON.stringify(v[0]));
    chequeo(logTiene(new RegExp('· ' + it.id + ': subí su imagen \\(generada en leannnroldan\\) a este proyecto, antes del video')), 'sin «subí su imagen (generada en leannnroldan)…»: ' + ultimas(6));
    chequeo(mp4().length === 1, 'mp4 ' + mp4().length);
    return 'disco ' + (disco && disco.final) + ' · drop ' + (DROPS[0] && DROPS[0].nombre) + ' · video ' + (v[0] && v[0].modelo) + ' en ' + (v[0] && CF.usuario(v[0].cuenta));
  },
  // (0.7.2.13) la imagen elegida NO se baja (viene apagado): una imagen suelta y un b-roll en leannnroldan (saldo 2) → el video rota
  //     a leaaroldan y SÓLO la imagen del b-roll baja a disco (COLA-FLOW/_entre-cuentas/, una vez) para subirla allá; la suelta queda
  //     en Flow sin bajar («✓ Listo · … no la bajo», en_flow)
  async 'cu-img-rota-sin-bajar'() {
    BAJAR_IMG_EN_ARRANQUE = false;
    puenteArchivo();
    prepararDrop();
    await montar(perfil({ 0: { saldo: 2 }, 1: { lang: 'es' } }));
    chequeo(store.cfg.bajarImagenes === undefined, '(precondición) «bajar imágenes» no está como viene: ' + JSON.stringify(store.cfg));
    const cola = { tanda: 'CUR', piezas: { r1: {} }, items: [
      { id: 'r1-IMG', pieza: 'r1', carpeta: 'r1', tipo: 'imagen', prompt_imagen: 'Plano detalle de un reloj despertador que marca las tres de la mañana sobre una mesa de luz.' },
      { id: 'r1-BR', pieza: 'r1', carpeta: 'r1', tipo: 'video_broll', prompt_imagen: 'Ventana de un dormitorio con cortinas que se mueven con la brisa, luna llena afuera.', prompt_video: 'Static camera. The curtains sway gently in the breeze.' },
    ] };
    const r = await puente('cargar_cola', { cola, reemplazar: true });
    chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
    items().forEach((i) => FAV.add(i.prompt_imagen));
    await CF.ajustarCfg(S, { a_la_vez: 3 });
    await panel('empezar');
    // (06-11) LOG() de este grupo trae la hora adelante («02:56:49 ✓ Listo · …»): se compara sin ella
    const listoIMG = () => LOG().filter((l) => String(l).replace(/^\d\d:\d\d:\d\d /, '') === '✓ Listo · r1-IMG · imagen elegida en Flow — no la bajo').length;
    await hasta(() => ['terminado', 'pausa', 'frenado'].includes(estado()) || listoIMG() > 2, 240e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 200) + '»');
    const img = ENVIOS.filter((e) => !e.video), v = videosE();
    chequeo(img.length === 2 && img.every((e) => e.cuenta === CU[0]) && v.length === 1 && v[0].cuenta === CU[1], 'envíos: ' + ENVIOS.map((e) => (e.video ? 'vid' : 'img') + '@' + CF.usuario(e.cuenta)).join(' · '));
    // (0.7.2.35 B) la copia de la elegida que queda en Flow (CUR/_flow/elegidas/r1-IMG.png) no cuenta como «a disco»
    const png = BAJADO.filter((b) => /\.(png|jpe?g|webp)$/i.test(b.final) && b.final !== 'CUR/_flow/elegidas/r1-IMG.png');
    chequeo(png.length === 1 && png[0].final === 'COLA-FLOW/_entre-cuentas/r1-BR.png', 'imágenes a disco: ' + (png.map((b) => b.final).join(' ') || 'ninguna') + ' (esperaba SÓLO COLA-FLOW/_entre-cuentas/r1-BR.png)');
    chequeo(ARCHIVO_PEDIDO.length === 1 && /COLA-FLOW[\\/]_entre-cuentas[\\/]r1-BR\.png$/.test(ARCHIVO_PEDIDO[0] || ''), 'pedido al puente: ' + JSON.stringify(ARCHIVO_PEDIDO));
    chequeo(v[0] && (v[0].inicio === 'up1' || (v[0].chips || []).includes('up1')), 'el video no llevó la imagen subida: ' + JSON.stringify(v[0]));
    const p = prog('r1-IMG') || {};
    chequeo(p.estado === 'hecho' && p.en_flow && p.en_flow.imagen === true && !Object.keys(p.bajados || {}).length, 'r1-IMG: ' + JSON.stringify(p).slice(0, 300));
    chequeo(listoIMG() === 1, listoIMG() + ' veces «✓ Listo · r1-IMG · imagen elegida en Flow — no la bajo» (esperaba una): ' + ultimas(6));
    chequeo(!logTiene(/no tengo en disco la imagen elegida/), 'pausó por la imagen en disco: ' + ultimas(6));
    chequeo(mp4().length === 1, 'mp4 ' + mp4().length);
    return 'disco ' + png.map((b) => b.final).join(' ') + ' · r1-IMG en Flow · video ' + (v[0] && v[0].modelo) + ' en ' + (v[0] && CF.usuario(v[0].cuenta));
  },
  // 12. (regla 03-11 f) elegir el MODELO resetea la variante y la duración (y la resolución, la duración): el ORDEN de los clics
  //     (modelo → resolución → duración → variante → …) deja lo pedido de una, en los dos idiomas. Un b-roll: Fotogramas · 4 s →
  //     Omni 360p (4). Sin re-preparar, sin una vuelta extra, y la Flow falsa TIENE que haber pisado algo (si no, no prueba nada)
  // (BAJA c) el proyecto abierto como /u/N/project/<id> (la Flow real con varias cuentas): ext.url_proyecto_regex lo reconoce
  //     con el ORIGINAL (antes, en cada corrida, «🔎 ext.url_proyecto_regex: sustituto n.º 1»); la corrida sale igual
  async 'cu-url-cuenta'() {
    await montar(perfil());
    await navegarA('https://flow.google.com/u/0/project/' + PROY[0]);
    await esperar(600);
    chequeo(new URL(W.location.href).pathname === '/u/0/project/' + PROY[0], '(precondición) la página no está en /u/0/project/: ' + W.location.href);
    await cargar({ broll: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa' || estado() === 'frenado', 150e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    const us = LOG().filter((l) => /🔎 ext\.url_proyecto_regex: /.test(l));
    chequeo(us.length && us.every((l) => /: original$/.test(l)), 'la URL /u/0/project/ no salió con el ORIGINAL: ' + JSON.stringify(us));
    chequeo(ENVIOS.length === 2 && mp4().length === 1, 'envíos ' + ENVIOS.length + ' · mp4 ' + mp4().length);
    verdadOk();
    return us.join(' | ') + ' · ' + ENVIOS.length + ' envíos';
  },
  async 'cu-orden-es'() { return ordenBienDeEntrada({ lang: 'es' }); },
  async 'cu-orden-419'() { return ordenBienDeEntrada({ lang: 'es-419', ignoraHl: true }); },
  // 13. (punto 7) dos Cola Flow contra un puente: el 409 del puente → «otra Cola Flow» en el storage (lo pinta el panel), SIN
  //     clave ni pendientes y sin martillar (reintento_s); con la clave ya guardada, el 409 de pendientes NO la borra (no es
  //     «clave vieja»). Cuando vuelve a ser la dueña, el aviso se va. El MISMO id de instancia en cada pedido (el del storage).
  //     Se detecta SÓLO por el puente: el escenario no tiene otra cosa que mirar (regla 03-11 e)
  async 'cu-dos-instancias'() {
    const OTRA = 'Hay otra Cola Flow conectada (otro perfil de Chrome): apagá una';
    const CLAVE = 'k'.repeat(40);
    const PED = [];
    let duena = false;
    FLOW.alFetch = (url, body, opts) => {
      if (!/^\/api\/(emparejar|pendientes|estado|resultado)$/.test(url)) return null;
      const h = (opts && opts.headers) || {};
      PED.push({ t: seg(), url, inst: h['X-Cola-Instancia'] || null, clave: !!h['X-API-Key'] });
      if (!duena) return respuesta(409, { error: OTRA, otra_instancia: true, detalle: 'la otra consultó hace menos de 120 s' });
      if (url === '/api/emparejar') return respuesta(200, { clave: CLAVE });
      if (url === '/api/pendientes') return respuesta(200, { tareas: [] });
      return respuesta(200, { ok: true });
    };
    const ya = () => new Promise((r) => aSW({ type: 'puente_ya' }, {}, () => r()));
    await montar(perfil());
    await ya();
    await hasta(() => store.otraInstancia, 20e3, 'el aviso de otra Cola Flow');
    chequeo(store.otraInstancia.msg === OTRA, 'el aviso no es el del puente: ' + JSON.stringify(store.otraInstancia));
    chequeo(store.puente && store.puente.ok === false && store.puente.error === OTRA, 'el puente no quedó apagado con el aviso: ' + JSON.stringify(store.puente));
    chequeo(!store.puenteClave, 'guardó una clave con el 409');
    chequeo(!PED.some((x) => x.url === '/api/pendientes'), 'pidió pendientes sin ser la dueña: ' + JSON.stringify(PED));
    const n1 = PED.length;
    await esperar(2500);
    chequeo(PED.length === n1, 'martilló al puente después del 409 (' + (PED.length - n1) + ' pedidos más en 2.5 s)');
    // vuelve a ser la dueña (la otra se apagó)
    duena = true;
    await ya();
    await hasta(() => !store.otraInstancia && store.puente && store.puente.ok, 20e3, 'dueña otra vez');
    chequeo(store.puenteClave === CLAVE, 'no guardó la clave al emparejar');
    await hasta(() => PED.some((x) => x.url === '/api/estado'), 15e3, 'la foto');
    // otra Cola Flow se adueña con la clave YA guardada: 409 en pendientes → aviso, la clave se queda
    duena = false;
    await ya();
    await hasta(() => store.otraInstancia, 20e3, 'el 2.º aviso');
    chequeo(store.puenteClave === CLAVE, 'el 409 de pendientes borró la clave (lo trató como «clave vieja»)');
    chequeo(!LOG().some((l) => /clave vieja/.test(l)) && !/clave vieja/.test(String(store.puente && store.puente.error)), 'lo trató como clave vieja: ' + JSON.stringify(store.puente));
    duena = true;
    await ya();
    await hasta(() => !store.otraInstancia && store.puente && store.puente.ok, 20e3, 'dueña otra vez (2)');
    const ids = [...new Set(PED.map((x) => x.inst))];
    chequeo(ids.length === 1 && ids[0] && ids[0] === store.instanciaId, 'el id de instancia no es UNO y el del storage: ' + JSON.stringify(ids) + ' · ' + store.instanciaId);
    chequeo(PED.filter((x) => x.url !== '/api/emparejar').every((x) => x.clave), 'un pedido de latido sin la clave');
    return PED.length + ' pedidos · ' + PED.map((x) => x.url.slice(5)).filter((u, i, a) => u !== a[i - 1]).join('→') + ' · id ' + String(ids[0]).slice(0, 8);
  },
  // 11. «bajar videos» viene PRENDIDO: el video ×1 de una cola de tanda con destino baja DIRECTO a su lugar final
  async 'cu-destino'() {
    await montar(perfil({ 0: { saldo: 50, vid: PAGA } }));
    chequeo(store.cfg.bajarVideos === undefined, 'la prueba no arrancó con «bajar videos» como viene: ' + JSON.stringify(store.cfg));
    const ID = 'ad1-P01-oreja';
    const TANDA = { tanda: 'H99', piezas: {}, items: [{ id: ID, pieza: 'ad1', carpeta: 'ad1', tipo: 'video_broll',
      prompt_imagen: 'Primer plano de una oreja con luz cálida, fondo desenfocado de living.', prompt_video: 'Static camera. Slow push-in on the ear.',
      depende_de: [], derivada_de: null, destino: 'Downloads/H99/ad1/' + ID + '.mp4' }] };
    const r = await CF.cargarCola(S, { cola: TANDA, origen: 'puente', estado: {} });
    chequeo(r && r.ok, 'cargarCola: ' + JSON.stringify(r).slice(0, 200));
    FAV.add(TANDA.items[0].prompt_imagen);
    await CF.ajustarCfg(S, { a_la_vez: 3 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    const v = videosE()[0] || {};
    chequeo(v.x === 1 && v.modelo === LP_, 'el video: ' + JSON.stringify(v));
    const b = mp4();
    chequeo(b.length === 1 && b[0].final === 'H99/ad1/' + ID + '.mp4', 'no bajó directo a destino: ' + BAJADO.map((x) => x.final).join(' '));
    chequeo(b[0] && b[0].verdad && b[0].verdad.prompt === TANDA.items[0].prompt_video, 'el archivo no es de su video: ' + JSON.stringify(b[0] && b[0].verdad));
    chequeo(prog(ID).directo === 'H99/ad1/' + ID + '.mp4' && prog(ID).vid_bajado, 'prog: ' + JSON.stringify(prog(ID)).slice(0, 300));
    return 'bajado ' + (b[0] && b[0].final) + ' · ×' + v.x;
  },
  // 18. (PRUEBA REAL 05-11, leannnroldan es-419) la grilla tiene una tanda VIEJA con su ingrediente: la Flow real lo muestra
  //     debajo de la tarjeta (flow-batch-info › .ingredients-list › flow-ingredient-chip › flow-image-ingredient-chip) con el
  //     ícono «add», y tocarlo lo AGREGA a la petición (DOM leído en «leo»). La caja está vacía: la imagen ×3 sale sin ingrediente
  //     y ese chip no se toca. La 0.7.1 instalada: «✗ … No aparece que se vaya el ingrediente» (tocó el «add» como si fuera la cruz).
  async 'cu-chip-grilla'() {
    await montar(perfil({ 0: { lang: 'es-419', saldo: 50 } }));
    const TOQUES = tandaViejaConIngrediente();
    await cargar({ broll: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeoChips(TOQUES, 0);
    return 'toques al «add» ' + TOQUES.length + ' · imagen chips ' + JSON.stringify((ENVIOS.find((e) => !e.video) || {}).chips) + ' · mp4 ' + mp4().length;
  },
  // 19. lo mismo + un ingrediente que QUEDÓ en la petición (lo que el «add» dejó en la pestaña real): se saca con SU «cancel»
  //     (el de la caja) y el de la grilla sigue sin tocarse
  async 'cu-chip-grilla-y-caja'() {
    await montar(perfil({ 0: { saldo: 50 } }));
    const TOQUES = tandaViejaConIngrediente();
    chip('https://flow.google.com/asb/viejo1=s512');
    chequeo(d.querySelectorAll('#chips flow-image-ingredient-chip').length === 1, 'no quedó el ingrediente de prueba en la caja');
    await cargar({ broll: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    chequeoChips(TOQUES, 0);
    chequeo(!d.querySelectorAll('#chips flow-image-ingredient-chip').length || ENVIOS.length > 1, 'el de la caja sigue ahí');
    return 'toques al «add» ' + TOQUES.length + ' · imagen chips ' + JSON.stringify((ENVIOS.find((e) => !e.video) || {}).chips) + ' · mp4 ' + mp4().length;
  },
  // ---------------- (0.7.2 T7, BRIEF §2.8) el proyecto «MentraLabs» de cada cuenta (la lista de proyectos de Flow: SIN VER la real)
  async 'cu-pr1-exacto'() { return prExacto(false); },
  async 'cu-pr1b-exacto-spa'() { return prExacto(true); },
  async 'cu-pr2-crear'() { return prCrear(false); },
  async 'cu-pr2b-crear-spa'() { return prCrear(true); },
  // 3. dos «MentraLabs» (sin tildes ni mayúsculas son el mismo nombre): pausa, no elige ni crea
  async 'cu-pr3-dos'() {
    await montarInicio(perfil({ 0: { proyectos: [{ id: MX, titulo: 'MentraLabs' }, { id: RC, titulo: 'Recetas' }, { id: MX2, titulo: 'mentralabs' }] } }));
    await cargar({ broll: 1 });
    const r = await panel('empezar');
    chequeo(r && r.ok, 'Empezar en el inicio de Flow: ' + JSON.stringify(r));
    await hasta(() => estado() === 'pausa', 60e3, 'pausa');
    await esperar(1500);
    chequeo(/^Hay 2 proyectos «MentraLabs» en leannnroldan: no elijo uno/.test(run().msg || ''), 'msg: ' + run().msg);
    chequeo(!PRY.length, 'tocó la lista: ' + JSON.stringify(PRY));
    chequeo(!ENVIOS.length && !CLICS.length, 'envíos ' + ENVIOS.length + ' · clics ' + CLICS.map((c) => c.que).join(','));
    chequeo(!((store.cfg || {}).proyectos || {})[CU[0]], 'anotó un proyecto: ' + JSON.stringify((store.cfg || {}).proyectos));
    chequeo(!!run().cartel && AVISOS.some((x) => /proyecto/.test(x.id)), 'sin cartel / aviso: ' + JSON.stringify(run().cartel) + ' · ' + AVISOS.map((x) => x.id).join(','));
    chequeo(logTiene(/PAUSA: Hay 2 proyectos «MentraLabs»/), 'sin «PAUSA: Hay 2…» en el registro: ' + ultimas(6));
    return String(run().msg).slice(0, 110);
  },
  // 4. la página se recarga a mitad de la creación (el proyecto nuevo, sin la marca de navegación): «Se recargó» → Seguir del puente →
  //    está en «Proyecto sin título» con creandoProyecto puesta → a la lista → no hay «MentraLabs» → PAUSA, no crea otro
  async 'cu-pr4-creando'() {
    await montarInicio(perfil({ 0: { proyectos: [{ id: RC, titulo: 'Recetas' }] } }));
    FLOW.alNuevo = (id, url) => { delete store.navegacion; NOTAS.push(seg() + ' (escenario) el proyecto nuevo carga SIN la marca de navegación'); navegarA(url); return true; };
    await cargar({ broll: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'pausa' && /Se recarg/.test(run().msg || ''), 60e3, 'la pausa «Se recargó»');
    const r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del puente: ' + JSON.stringify(r));
    await hasta(() => estado() === 'pausa' && /Empecé a crear/.test(run().msg || ''), 90e3, 'la pausa «Empecé a crear»');
    await esperar(1500);
    chequeo(/^Empecé a crear «MentraLabs» en leannnroldan \(\d\d:\d\d\) y no lo encuentro en la lista/.test(run().msg || ''), 'msg: ' + run().msg);
    chequeo(pry('nuevo-clic').length === 1, '«Nuevo proyecto» tocado ' + pry('nuevo-clic').length + ' veces');
    chequeo(!ENVIOS.length, 'envió ' + ENVIOS.length);
    chequeo(store.creandoProyecto && store.creandoProyecto.cuenta === CU[0], 'la marca: ' + JSON.stringify(store.creandoProyecto));
    chequeo(!((store.cfg || {}).proyectos || {})[CU[0]], 'anotó: ' + JSON.stringify((store.cfg || {}).proyectos));
    chequeo(logTiene(/📁 leannnroldan: la pestaña está en «Proyecto sin título» \(…[0-9a-f]{12}\), no en «MentraLabs»: lo busco en la lista de proyectos/), 'sin «la pestaña está en «Proyecto sin título»…»: ' + ultimas(10));
    return String(run().msg).slice(0, 110);
  },
  // 5. es-419 con los textos en inglés (sustitutos): «New project» y el nombre «Editable text»
  async 'cu-pr5-new-project'() {
    const pf = perfil({ 1: { proyectos: [{ id: RC, titulo: 'Recetas' }], nuevoTxt: 'New project', tituloAria: 'Editable text' } });
    await montarInicio(pf, { n: 1 });
    await cargar({ broll: 1 });
    const r = await panel('empezar');
    chequeo(r && r.ok, 'Empezar en el inicio de Flow: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    const id = (pry('nuevo')[0] || {}).id || '?';
    const p = pf[1].proyectos.find((x) => x.id === id);
    chequeo(pry('nuevo-clic').length === 1 && p && p.titulo === 'MentraLabs', '«New project» ' + pry('nuevo-clic').length + ' · ' + JSON.stringify(p));
    chequeo(((store.cfg || {}).proyectos || {})[CU[1]] === id, 'proyecto anotado: ' + JSON.stringify((store.cfg || {}).proyectos));
    chequeo(ENVIOS.length === 2 && ENVIOS.every((e) => e.proyecto === id && e.cuenta === CU[1]), 'envíos: ' + envTxt());
    chequeo(mp4().length === 1, 'mp4 ' + mp4().length);
    verdadOk();
    return 'nuevo …' + id.slice(-6) + ' «' + (p && p.titulo) + '» · ' + envTxt();
  },
  // 6. Empezar en «Pruebas viejas» (no anotado): no trabaja ahí; a la lista y entra a «MentraLabs»
  async 'cu-pr6-otro-proyecto'() {
    await montarInicio(perfil({ 0: { proyectos: [{ id: PV, titulo: 'Pruebas viejas' }, { id: MX, titulo: 'MentraLabs' }] } }), { url: 'https://flow.google.com/u/0/project/' + PV });
    await cargar({ broll: 1 });
    const r = await panel('empezar');
    chequeo(r && r.ok, 'Empezar: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(pry('tarjeta').length === 1 && pry('tarjeta')[0].id === MX, 'tarjetas: ' + JSON.stringify(PRY));
    chequeo(((store.cfg || {}).proyectos || {})[CU[0]] === MX, 'proyecto anotado: ' + JSON.stringify((store.cfg || {}).proyectos));
    chequeo(ENVIOS.length === 2 && ENVIOS.every((e) => e.proyecto === MX), 'envíos: ' + envTxt());
    chequeo(logTiene(new RegExp('📁 leannnroldan: la pestaña está en «Pruebas viejas» \\(…' + PV.slice(-12) + '\\), no en «MentraLabs»: lo busco en la lista de proyectos')), 'sin «la pestaña está en «Pruebas viejas»…»: ' + ultimas(10));
    chequeo(NAVS.length >= 1 && new URL(NAVS[0].url).pathname === '/u/0/', 'la 1.ª navegación: ' + JSON.stringify(NAVS.map((n) => n.url)));
    verdadOk();
    return envTxt();
  },
  // 7. rotación: A0 sin saldo para el video y A1 SIN proyecto anotado → A1 cae en su inicio → crea «MentraLabs» y sigue (antes:
  //    pausa «Abrí un proyecto de leaaroldan…»). La imagen de A0 se sube al proyecto nuevo antes del video
  async 'cu-pr7-rota-crear'() {
    puenteArchivo();
    prepararDrop();
    const pf = perfil({ 0: { saldo: 2 }, 1: { lang: 'es', proyectos: [{ id: RC, titulo: 'Recetas' }] } });
    await montar(pf, { proyectos: { [CU[0]]: PROY[0], [CU[2]]: PROY[2], [CU[3]]: PROY[3] } });
    await cargar({ broll: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado', 240e3, 'terminado');
    const id = (pry('nuevo')[0] || {}).id || '?';
    const p = pf[1].proyectos.find((x) => x.id === id);
    const img = ENVIOS.filter((e) => !e.video), v = videosE();
    chequeo(img.length === 1 && img[0].cuenta === CU[0] && v.length === 1 && v[0].cuenta === CU[1] && v[0].proyecto === id, 'envíos: ' + envTxt());
    chequeo(pry('nuevo-clic').length === 1 && p && p.titulo === 'MentraLabs', '«Nuevo proyecto» ' + pry('nuevo-clic').length + ' · ' + JSON.stringify(p));
    chequeo(((store.cfg || {}).proyectos || {})[CU[1]] === id, 'proyecto anotado de leaaroldan: ' + JSON.stringify((store.cfg || {}).proyectos));
    chequeo(DROPS.length === 1 && DROPS[0].cuenta === CU[1] && DROPS[0].proyecto === id, 'el drop: ' + JSON.stringify(DROPS));
    chequeo(!logTiene(/Abrí un proyecto/), 'pausó «Abrí un proyecto»: ' + ultimas(8));
    chequeo(logTiene(/📁 leaaroldan: no tiene «MentraLabs» \(1 proyecto en la lista\): lo creo/), 'sin «📁 leaaroldan: no tiene «MentraLabs»…»: ' + ultimas(10));
    // (como cu-imagen-otra-cuenta: el archivo de _entre-cuentas no pasa verdadOk) la imagen bajó a disco y el puente la dio
    const it = items().find((x) => x.prompt_imagen && img[0] && img[0].prompt === x.prompt_imagen) || items()[0];
    chequeo(BAJADO.some((x) => x.final === 'COLA-FLOW/_entre-cuentas/' + it.id + '.png'), 'la imagen no bajó a _entre-cuentas: ' + BAJADO.map((x) => x.final).join(' '));
    chequeo(ARCHIVO_PEDIDO.length === 1 && /COLA-FLOW[\\/]_entre-cuentas[\\/]/.test(ARCHIVO_PEDIDO[0] || ''), 'pedido al puente: ' + JSON.stringify(ARCHIVO_PEDIDO));
    chequeo(mp4().length === 1, 'mp4 ' + mp4().length);
    return envTxt() + ' · drop ' + (DROPS[0] && DROPS[0].nombre);
  },
  // 8. Empezar en el inicio con el proyecto ANOTADO (se llame como se llame): va directo a ése, sin tocar la lista
  async 'cu-pr8-anotado-inicio'() {
    await montarInicio(perfil({ 0: { proyectos: [{ id: PROY[0], titulo: 'Campaña vieja' }, { id: MX, titulo: 'MentraLabs' }] } }), { sinAnotar: [] });
    await cargar({ broll: 1 });
    const r = await panel('empezar');
    chequeo(r && r.ok, 'Empezar en el inicio de Flow: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(!PRY.length, 'tocó la lista: ' + JSON.stringify(PRY));
    chequeo(NAVS.length >= 1 && new URL(NAVS[0].url).pathname === '/u/0/project/' + PROY[0], 'la 1.ª navegación: ' + JSON.stringify(NAVS.map((n) => n.url)));
    chequeo(ENVIOS.length === 2 && ENVIOS.every((e) => e.proyecto === PROY[0]), 'envíos: ' + envTxt());
    chequeo(logTiene(new RegExp('📁 leannnroldan: la pestaña está en la lista de proyectos: voy a su proyecto \\(…' + PROY[0].slice(-12) + '\\)')), 'sin «voy a su proyecto»: ' + ultimas(10));
    verdadOk();
    return envTxt();
  },
  // 9. (revisión M2) el nombre no se puede poner (la caja del nombre con otro aria-label) → pausa «Proyecto sin nombre» SIN «(o
  //    borralo)» → Seguir en ese proyecto: está en la lista con «Proyecto sin título» → pausa «Renombralo» (otra, no la misma) → la
  //    Flow falsa lo BORRA (Leandro) y vuelve a la lista → Seguir: el creado ya no está y no hay ninguno nuevo → borra la marca y crea
  //    «MentraLabs» de nuevo (antes: cada Seguir caía en «Empecé a crear… dejá un solo «MentraLabs»», para siempre)
  async 'cu-pr9-borrado'() {
    const pf = perfil({ 0: { proyectos: [{ id: RC, titulo: 'Recetas' }], tituloAria: 'Nombre del proyecto' } });
    await montarInicio(pf);
    await cargar({ broll: 1 });
    const r = await panel('empezar');
    chequeo(r && r.ok, 'Empezar en el inicio de Flow: ' + JSON.stringify(r));
    await hasta(() => estado() === 'pausa' && /^Creé un proyecto/.test(run().msg || ''), 90e3, 'la pausa «Creé un proyecto… no pude ponerle el nombre»');
    await esperar(1000);
    const id1 = (pry('nuevo')[0] || {}).id || '?';
    const p1 = String(run().msg || '');
    chequeo(/^Creé un proyecto en leannnroldan y no pude ponerle el nombre «MentraLabs» \(no veo la caja del nombre\): ponéselo vos \(«MentraLabs»\) y tocá Seguir$/.test(p1), 'la 1.ª pausa: ' + p1);
    chequeo(!/borr/i.test(p1), 'la 1.ª pausa pide borrar: ' + p1);
    const cp = store.creandoProyecto || {};
    chequeo(cp.cuenta === CU[0] && cp.id === id1 && JSON.stringify(cp.ids) === JSON.stringify([RC]), 'la marca no guardó el creado y la lista del clic: ' + JSON.stringify(cp) + ' (nuevo …' + id1.slice(-6) + ')');
    // Seguir sin tocar nada (en el proyecto sin nombre): a la lista; el creado está → pausa «Renombralo» (no crea otro)
    let s = await panel('seguir');
    chequeo(s && s.ok, 'el 1.er Seguir: ' + JSON.stringify(s));
    await hasta(() => estado() === 'pausa' && /^Creé un proyecto en leannnroldan \(/.test(run().msg || ''), 90e3, 'la pausa «Renombralo»');
    await esperar(1000);
    const p2 = String(run().msg || '');
    chequeo(new RegExp('^Creé un proyecto en leannnroldan \\(…' + id1.slice(-12) + ', a las \\d\\d:\\d\\d\\) y quedó con el nombre «Proyecto sin título», no «MentraLabs»: no creo otro\\. Renombralo «MentraLabs» y tocá Seguir \\(a las \\d\\d:\\d\\d esta marca vence y un Seguir lo crea solo\\)$').test(p2), 'la 2.ª pausa: ' + p2);
    chequeo(pry('nuevo-clic').length === 1 && !ENVIOS.length, 'tras el 1.er Seguir: «Nuevo proyecto» ' + pry('nuevo-clic').length + ' · envíos ' + ENVIOS.length);
    // Leandro lo borra en Flow y queda en la lista (recargada, sin él); la caja del nombre vuelve a ser la de siempre
    pf[0].proyectos = pf[0].proyectos.filter((x) => x.id !== id1);
    delete pf[0].tituloAria;
    NOTAS.push(seg() + ' (escenario) Leandro borra el proyecto …' + id1.slice(-6) + ' y queda en la lista');
    await navegarA('https://flow.google.com/u/0/');
    await esperar(1500);
    s = await panel('seguir');
    chequeo(s && s.ok, 'el 2.º Seguir: ' + JSON.stringify(s));
    await hasta(() => estado() === 'terminado' || (estado() === 'pausa' && run().msg !== p2), 200e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 200) + '»');
    const id2 = (pry('nuevo')[1] || {}).id || '?';
    const p = pf[0].proyectos.find((x) => x.id === id2);
    chequeo(pry('nuevo-clic').length === 2 && p && p.titulo === 'MentraLabs', '«Nuevo proyecto» ' + pry('nuevo-clic').length + ' · ' + JSON.stringify(p));
    chequeo(LOG().filter((l) => /PAUSA: Creé un proyecto en leannnroldan y no pude/.test(l)).length === 1 && LOG().filter((l) => /PAUSA: Creé un proyecto en leannnroldan \(/.test(l)).length === 1, 'las pausas no fueron una de cada: ' + LOG().filter((l) => /PAUSA/.test(l)).join(' | '));
    chequeo(!logTiene(/Empecé a crear|borralo/), 'pausó «Empecé a crear» / pidió borrar: ' + LOG().filter((l) => /Empecé|borr/.test(l)).join(' | '));
    chequeo(logTiene(new RegExp('📁 leannnroldan: el proyecto que empecé a crear a las \\d\\d:\\d\\d \\(…' + id1.slice(-12) + '\\) ya no está en la lista \\(ni ninguno nuevo\\): creo «MentraLabs» de nuevo')), 'sin «el proyecto que empecé a crear… ya no está en la lista»: ' + ultimas(12));
    chequeo(!store.creandoProyecto, 'quedó la marca: ' + JSON.stringify(store.creandoProyecto));
    chequeo(((store.cfg || {}).proyectos || {})[CU[0]] === id2, 'proyecto anotado: ' + JSON.stringify((store.cfg || {}).proyectos) + ' (nuevo …' + id2.slice(-6) + ')');
    chequeo(ENVIOS.length === 2 && ENVIOS.every((e) => e.proyecto === id2 && e.cuenta === CU[0]), 'envíos: ' + envTxt());
    chequeo(mp4().length === 1, 'mp4 ' + mp4().length);
    verdadOk();
    return 'pausas 2 distintas · borrado …' + id1.slice(-6) + ' → nuevo …' + id2.slice(-6) + ' «' + (p && p.titulo) + '» · ' + envTxt();
  },
  // 4b. (revisión M2) una marca creandoProyecto de hace 20 min (sin terminar, sin ids: como la deja la 0.7.2.11) VENCE: Empezar en el
  //     inicio sin «MentraLabs» → su línea «venció» y crea (antes: pausa «Empecé a crear…» en cada Seguir, para siempre)
  async 'cu-pr4b-vencida'() {
    const pf = perfil({ 0: { proyectos: [{ id: RC, titulo: 'Recetas' }] } });
    await montarInicio(pf);
    const ms = Date.now() - 20 * 60e3;
    store.creandoProyecto = { cuenta: CU[0], t: CF.hora(new Date(ms)), ms };
    await cargar({ broll: 1 });
    const r = await panel('empezar');
    chequeo(r && r.ok, 'Empezar en el inicio de Flow: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 200e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 200) + '»');
    const id = (pry('nuevo')[0] || {}).id || '?';
    const p = pf[0].proyectos.find((x) => x.id === id);
    chequeo(pry('nuevo-clic').length === 1 && p && p.titulo === 'MentraLabs', '«Nuevo proyecto» ' + pry('nuevo-clic').length + ' · ' + JSON.stringify(p));
    chequeo(logTiene(new RegExp('📁 leannnroldan: la creación de «MentraLabs» de las ' + CF.hora(new Date(ms)).slice(11, 16) + ' venció \\(más de 15 min sin terminar\\): la doy por perdida; si no hay «MentraLabs», lo creo de nuevo')), 'sin «la creación de «MentraLabs» de las … venció»: ' + ultimas(10));
    chequeo(!logTiene(/PAUSA/), 'pausó: ' + LOG().filter((l) => /PAUSA/.test(l)).join(' | '));
    chequeo(!store.creandoProyecto, 'quedó la marca: ' + JSON.stringify(store.creandoProyecto));
    chequeo(((store.cfg || {}).proyectos || {})[CU[0]] === id, 'proyecto anotado: ' + JSON.stringify((store.cfg || {}).proyectos));
    chequeo(ENVIOS.length === 2 && ENVIOS.every((e) => e.proyecto === id), 'envíos: ' + envTxt());
    chequeo(mp4().length === 1, 'mp4 ' + mp4().length);
    verdadOk();
    return 'vencida → nuevo …' + id.slice(-6) + ' «' + (p && p.titulo) + '» · ' + envTxt();
  },
  // 10. (revisión M3) la lista LENTA: el botón «Nuevo proyecto» enseguida y las tarjetas («Recetas», «MentraLabs») a los 8 s (un
  //     fetch lento, la RAM al 90 %). 0 tarjetas quietas 5 s ya no es «no hay MentraLabs»: espera el tope (15 s) y entra al que hay
  //     (antes: creaba un «MentraLabs» repetido, sin vuelta)
  async 'cu-pr10-lista-lenta'() {
    await montarInicio(perfil({ 0: { proyectos: [{ id: RC, titulo: 'Recetas' }, { id: MX, titulo: 'MentraLabs' }], listaMs: 8000 } }));
    await cargar({ broll: 1 });
    const r = await panel('empezar');
    chequeo(r && r.ok, 'Empezar en el inicio de Flow: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 200e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 200) + '»');
    chequeo(!pry('nuevo-clic').length, 'tocó «Nuevo proyecto» (creó uno repetido): ' + JSON.stringify(PRY));
    chequeo(pry('tarjeta').length === 1 && pry('tarjeta')[0].id === MX, 'tarjetas tocadas: ' + JSON.stringify(PRY));
    chequeo(((store.cfg || {}).proyectos || {})[CU[0]] === MX, 'proyecto anotado: ' + JSON.stringify((store.cfg || {}).proyectos));
    chequeo(ENVIOS.length === 2 && ENVIOS.every((e) => e.proyecto === MX), 'envíos: ' + envTxt());
    chequeo(logTiene(new RegExp('📁 leannnroldan: entro a «MentraLabs» \\(…' + MX.slice(-12) + '\\)')), 'sin «📁 leannnroldan: entro a «MentraLabs»»: ' + ultimas(10));
    chequeo(mp4().length === 1, 'mp4 ' + mp4().length);
    verdadOk();
    return 'tarjetas a los 8 s → …' + MX.slice(-6) + ' · ' + envTxt();
  },
  // 11. (revisión B5) el foco se va de la caja del nombre MIENTRAS se adjunta el depurador (un autofocus de Flow al prompt, un tour):
  //     NO hay Enter (caería en el prompt); pausa «perdió el foco antes del Enter». Leandro le pone el nombre en Flow, vuelve a la
  //     lista y toca Seguir: entra a ESE (no crea otro), sin la marca, y todo sale ahí
  async 'cu-pr11-foco'() {
    const pf = perfil({ 0: { proyectos: [{ id: RC, titulo: 'Recetas' }] } });
    await montarInicio(pf);
    await cargar({ broll: 1 });
    let movido = false;
    FLOW.alMensajeSW = (m) => {
      if (movido || !m || m.type !== 'adjuntar' || !pry('nuevo').length) return;
      movido = true;
      const pr = $('.ProseMirror');
      if (pr) { pr.setAttribute('tabindex', '-1'); pr.focus(); }
      if (d.activeElement && d.activeElement.tagName === 'INPUT') d.activeElement.blur();
      NOTAS.push(seg() + ' (escenario) Flow mueve el foco al prompt mientras se adjunta el depurador');
    };
    const r = await panel('empezar');
    chequeo(r && r.ok, 'Empezar en el inicio de Flow: ' + JSON.stringify(r));
    await hasta(() => estado() === 'pausa' || estado() === 'terminado', 90e3, 'la pausa del nombre');
    await esperar(1000);
    FLOW.alMensajeSW = null;
    const id1 = (pry('nuevo')[0] || {}).id || '?';
    const p1 = String(run().msg || '');
    chequeo(movido, '(precondición) el foco no se movió: «adjuntar» no pasó con el proyecto nuevo');
    chequeo(/^Creé un proyecto en leannnroldan y no pude ponerle el nombre «MentraLabs» \(la caja del nombre perdió el foco antes del Enter: no aprieto Enter\): ponéselo vos \(«MentraLabs»\) y tocá Seguir$/.test(p1), 'la pausa: «' + p1 + '» (estado ' + estado() + ')');
    chequeo(!TECLAS.some((t) => t.key === 'Enter'), 'hubo un Enter: ' + JSON.stringify(TECLAS.filter((t) => t.key === 'Enter')));
    chequeo(!ENVIOS.length && pry('nuevo-clic').length === 1, 'envíos ' + ENVIOS.length + ' · «Nuevo proyecto» ' + pry('nuevo-clic').length);
    const pr1 = pf[0].proyectos.find((x) => x.id === id1);
    chequeo(pr1 && pr1.titulo === 'Proyecto sin título' && !pry('nombre').length, 'el nombre en Flow: ' + JSON.stringify(pr1) + ' · ' + JSON.stringify(pry('nombre')));
    chequeo((store.creandoProyecto || {}).id === id1, 'la marca: ' + JSON.stringify(store.creandoProyecto));
    // Leandro le pone el nombre en Flow, vuelve a la lista y toca Seguir
    if (pr1) pr1.titulo = 'MentraLabs';
    NOTAS.push(seg() + ' (escenario) Leandro le pone «MentraLabs» al proyecto …' + id1.slice(-6) + ' y vuelve a la lista');
    await navegarA('https://flow.google.com/u/0/');
    await esperar(1500);
    const s = await panel('seguir');
    chequeo(s && s.ok, 'el Seguir: ' + JSON.stringify(s));
    await hasta(() => estado() === 'terminado' || (estado() === 'pausa' && run().msg !== p1), 200e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 200) + '»');
    chequeo(pry('nuevo-clic').length === 1 && pry('tarjeta').length === 1 && pry('tarjeta')[0].id === id1, 'proyectos tocados: ' + JSON.stringify(PRY));
    chequeo(!store.creandoProyecto, 'quedó la marca: ' + JSON.stringify(store.creandoProyecto));
    chequeo(((store.cfg || {}).proyectos || {})[CU[0]] === id1, 'proyecto anotado: ' + JSON.stringify((store.cfg || {}).proyectos) + ' (…' + id1.slice(-6) + ')');
    chequeo(ENVIOS.length === 2 && ENVIOS.every((e) => e.proyecto === id1), 'envíos: ' + envTxt());
    chequeo(mp4().length === 1, 'mp4 ' + mp4().length);
    verdadOk();
    return 'sin Enter (foco en el prompt) → pausa → Leandro lo nombra → …' + id1.slice(-6) + ' · ' + envTxt();
  },
  // U1 (0.7.2 T8, §2.9 y hallazgo 4) el LP (0 créditos) tarda 3 s en redibujar la duración (la Flow falsa la esconde 3 s cada vez
  //    que se lo pone): con lp_durs_s 5 se le espera y GANA, a 0. Antes (1,5 s) se salteaba («sin opciones de duración, no lo uso») y
  //    el video salía en un modelo PAGO (Omni 360p 4 s: 4). La cuenta queda Ultra (cuentas[e].ultra: el LP ofrecido, costo leído 0)
  async 'cu-u1-lp-tarda'() {
    await montar(perfil({ 0: { saldo: 50, vid: PAGA } }));
    const lp = lpTarda(3000);
    await cargar({ broll: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 200e3, 'terminado');
    lp.fin();
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    chequeo(lp.veces() >= 1, 'la Flow falsa no escondió la duración del LP (la prueba no prueba la espera)');
    const v = videosE();
    chequeo(v.length === 1 && v[0].cuenta === CU[0] && v[0].modelo === LP_ && v[0].costo === 0, 'videos: ' + v.map((e) => CF.usuario(e.cuenta) + ':' + e.modelo + ' ' + e.costo).join(' · '));
    chequeo(logTiene(/🎬 video 4 s en leannnroldan: Veo 3\.1 - Lite \[Lower Priority\] · 0 (puntos|créditos)/), 'sin «🎬 video 4 s en leannnroldan: Veo 3.1 - Lite [Lower Priority] · 0»: ' + LOG().filter((l) => /🎬/.test(l)).join(' | '));
    chequeo(!logTiene(/Lower Priority\]: sin opciones de duración/), 'salteó el LP: ' + LOG().filter((l) => /🎬/.test(l)).join(' | '));
    chequeo(((store.cuentas || {})[CU[0]] || {}).ultra === true, 'la cuenta no quedó Ultra: ' + JSON.stringify((store.cuentas || {})[CU[0]]));
    chequeo(logTiene(/⭐ leannnroldan es Ultra: Veo 3\.1 - Lite \[Lower Priority\] a 0 /), 'sin «⭐ leannnroldan es Ultra: … a 0»: ' + ultimas(8));
    chequeo(mp4().length === 1, 'mp4 ' + mp4().length);
    verdadOk();
    return v.map((e) => CF.usuario(e.cuenta) + ':' + e.modelo.replace('Veo 3.1 - ', '') + ' ' + e.costo).join(' · ') + ' · escondida ' + lp.veces() + ' vez/veces 3 s';
  },
  // U1b (0.7.2 T8, §2.9) el ELEGIDO de antes (prepararVideo sin masBarato) también le espera la duración al LP: 2 videos de 4 s; tras
  //    el 1.º la Flow falsa vuelve el modelo a «Veo 3.1 - Fast» (como si Flow lo hubiera cambiado): el 2.º pone el LP otra vez, que
  //    tarda 3 s → radiosVideo espera lp_durs_s y sale a 0. Antes (1,5 s ahí): «⏸ DURACIÓN» con el LP ya elegido
  async 'cu-u1b-lp-tarda-elegido'() {
    await montar(perfil({ 0: { saldo: 50, vid: PAGA } }));
    const lp = lpTarda(3000);
    let vuelto = false;
    FLOW.alEnviar = (g, info) => {
      if (info && info.video && !vuelto) { vuelto = true; setTimeout(() => { modelo = 'Veo 3.1 - Fast'; const b = $('[aria-label="Seleccionar familia de modelos"]'); if (b) b.textContent = modelo; NOTAS.push(seg() + ' VOLVIÓ el modelo a Fast'); }, 500); }
      return null;
    };
    await cargar({ broll: 2 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 240e3, 'terminado');
    lp.fin();
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 200) + '»');
    chequeo(vuelto && lp.veces() >= 2, 'la Flow falsa no escondió la duración del LP en los 2 videos: ' + lp.veces() + ' · vuelto ' + vuelto);
    const v = videosE();
    chequeo(v.length === 2 && v.every((e) => e.cuenta === CU[0] && e.modelo === LP_ && e.costo === 0), 'videos: ' + v.map((e) => CF.usuario(e.cuenta) + ':' + e.modelo + ' ' + e.costo).join(' · '));
    chequeo(!logTiene(/⏸ DURACIÓN/), 'pausó por la duración: ' + LOG().filter((l) => /⏸/.test(l)).join(' | '));
    chequeo(LOG().filter((l) => /🎬 video/.test(l)).length === 1, 'masBarato corrió más de una vez (el 2.º no fue por el elegido): ' + LOG().filter((l) => /🎬/.test(l)).join(' | '));
    chequeo(mp4().length === 2, 'mp4 ' + mp4().length);
    verdadOk();
    return v.map((e) => e.modelo.replace('Veo 3.1 - ', '') + ' ' + e.costo).join(' · ') + ' · escondida ' + lp.veces() + ' veces 3 s';
  },
  // U2 (0.7.2 T8, §2.9) el LP NUNCA muestra la duración → PAUSA «⏸ DURACIÓN» (le esperé 5 s) y no sale nada en un modelo pago. Antes
  //    se salteaba y el video salía en Omni (4). Con el Seguir, otra vez la pausa (nunca el pago); sin costo leído, no se marca Ultra
  async 'cu-u2-lp-sin-dur'() {
    await montar(perfil({ 0: { saldo: 50, vid: PAGA } }));
    const lp = lpTarda(Infinity);
    await cargar({ broll: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'pausa' || estado() === 'terminado', 150e3, 'pausa por la duración');
    const re = /⏸ DURACIÓN: No encuentro la duración del video: ¿cambió Flow\? Veo 3\.1 - Lite \[Lower Priority\] no muestra ninguna opción de duración en leannnroldan \(le esperé 5 s: el de 0 créditos no se saltea\): no mando nada con una duración adivinada \(pedí 4 s\)/;
    chequeo(logTiene(re), 'sin «⏸ DURACIÓN: … Veo 3.1 - Lite [Lower Priority] no muestra ninguna opción de duración en leannnroldan (le esperé 5 s: el de 0 créditos no se saltea) … (pedí 4 s)»: ' + ultimas(6));
    chequeo(estado() === 'pausa' && /^No encuentro la duración del video: ¿cambió Flow\?/.test(run().msg || ''), 'la pausa no lo dice primero: ' + estado() + ' · ' + run().msg);
    chequeo(!LOG().some((l) => /🎬 video/.test(l)), 'eligió un modelo: ' + LOG().filter((l) => /🎬/.test(l)).join(' | '));
    const n = LOG().filter((l) => /⏸ DURACIÓN/.test(l)).length;
    const r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del puente: ' + JSON.stringify(r));
    await hasta(() => LOG().filter((l) => /⏸ DURACIÓN/.test(l)).length > n && estado() === 'pausa', 60e3, '2.ª pausa por la duración');
    await esperar(1500);
    lp.fin();
    chequeo(lp.veces() >= 1, 'la Flow falsa no escondió la duración del LP (la prueba no prueba la pausa)');
    chequeo(!videosE().length && NAVS.length <= 1, 'salió un video en un modelo pago: ' + JSON.stringify(videosE().map((e) => [e.modelo, e.costo])) + ' · navs ' + NAVS.length);
    chequeo(!((store.cuentas || {})[CU[0]] || {}).ultra, 'marcó Ultra sin leer el costo del LP: ' + JSON.stringify((store.cuentas || {})[CU[0]]));
    return String(run().msg || '').slice(0, 200);
  },
  // U2b (revisión T5-T8, bajo 9) la cuenta ya se vio NO Ultra (cuentas[e].ultra === false, la anotó marcarUltra) y su menú muestra
  //    un «Lower Priority» que nunca trae la duración: ese LP cobra (no es «el de 0 créditos»), así que NO pausa «⏸ DURACIÓN»: se
  //    saltea y el video sale en el siguiente más barato. Antes: la pausa de U2 en cada Seguir
  async 'cu-u2b-lp-no-ultra'() {
    store.cuentas = { [CU[0]]: { ultra: false } };   // (la anotó marcarUltra en otra corrida: su LP no salió a 0)
    await montar(perfil({ 0: { saldo: 50, vid: PAGA } }));
    const lp = lpTarda(Infinity);
    await cargar({ broll: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 200e3, 'terminado');
    lp.fin();
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 200) + '»');
    chequeo(lp.veces() >= 1, 'la Flow falsa no escondió la duración del LP (la prueba no prueba nada)');
    chequeo(!logTiene(/⏸ DURACIÓN/), 'pausó por la duración (cuenta no Ultra): ' + LOG().filter((l) => /⏸/.test(l)).join(' | ').slice(0, 300));
    chequeo(logTiene(/Lower Priority\]: sin opciones de duración/), 'sin «… Lower Priority]: sin opciones de duración»: ' + LOG().filter((l) => /🎬|Lower/.test(l)).join(' | ').slice(0, 300));
    const v = videosE();
    chequeo(v.length === 1 && v[0].cuenta === CU[0] && v[0].modelo !== LP_ && v[0].costo > 0, 'videos: ' + v.map((e) => CF.usuario(e.cuenta) + ':' + e.modelo + ' ' + e.costo).join(' · '));
    chequeo(((store.cuentas || {})[CU[0]] || {}).ultra === false, 'la marca no Ultra cambió: ' + JSON.stringify((store.cuentas || {})[CU[0]]));
    chequeo(mp4().length === 1, 'mp4 ' + mp4().length);
    verdadOk();
    return v.map((e) => CF.usuario(e.cuenta) + ':' + e.modelo.replace('Veo 3.1 - ', '') + ' ' + e.costo).join(' · ') + ' · LP escondido ' + lp.veces() + ' vez/veces';
  },
  // U3 (0.7.2 T8, §2.9) la rotación por saldo pone la Ultra PRIMERO para los videos: A0 (10) manda el 1.º en Omni 360p 8 s (6) y el
  //    2.º no le alcanza → Koji (A3), anotada Ultra de antes (cuentas[e].ultra, con su LP), en vez de Lea (A1, la siguiente en el orden).
  //    Antes: Lea. En Koji el 2.º sale a 0 (el LP) y Koji sigue Ultra
  async 'cu-u3-ultra-primero'() {
    store.cuentas = { [CU[3]]: { ultra: true } };   // (la anotó marcarUltra en otra corrida)
    await montar(perfil({ 0: { saldo: 10 }, 3: { vid: PAGA } }));
    await cargar({ ugc: 2 });
    await panel('empezar');
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 240e3, 'terminado');
    chequeo(estado() === 'terminado', 'no terminó: ' + estado() + ' · «' + String(run().msg || '').slice(0, 160) + '»');
    const v = videosE();
    chequeo(v.length === 2 && v[0].cuenta === CU[0] && v[0].costo === 6 && v[1].cuenta === CU[3] && v[1].modelo === LP_ && v[1].costo === 0,
      'videos: ' + v.map((e) => CF.usuario(e.cuenta) + ':' + e.modelo + ' ' + e.costo).join(' · '));
    chequeo(!ENVIOS.some((e) => e.cuenta === CU[1]) && run().cuenta === CU[3], 'mandó en Lea o no quedó en Koji: ' + JSON.stringify(ENVIOS.map((e) => CF.usuario(e.cuenta || '?'))) + ' · cuenta ' + run().cuenta);
    chequeo(logTiene(/💳 leannnroldan: 4 puntos y .* cuesta al menos 6/), 'sin el «💳 … cuesta al menos 6»: ' + LOG().filter((l) => /💳/.test(l)).join(' | '));
    chequeo(((store.cuentas || {})[CU[3]] || {}).ultra === true, 'Koji dejó de ser Ultra: ' + JSON.stringify((store.cuentas || {})[CU[3]]));
    chequeo(navsCuenta().length >= 1 && navsCuenta().every((n) => n.enVuelo === 0 && n.bajando === 0), 'cambio de cuenta con algo en vuelo/bajando: ' + JSON.stringify(navsCuenta()));
    chequeo(mp4().length === 2, 'mp4 ' + mp4().length);
    verdadOk();
    return v.map((e) => CF.usuario(e.cuenta) + ':' + e.modelo.replace('Veo 3.1 - ', '') + ' ' + e.costo).join(' · ');
  },
  // U4 (0.7.2.16, Leandro 12-11 «para video que use siempre veo ilimitado (Lite Low Priority)») con video_solo_lp (el default) el LP
  //    que COBRA (10) no sale, ni otro modelo (Lite 10, Omni 360p 4): PAUSA «⏸ MODELO: Sólo Veo 3.1 - Lite [Lower Priority] (regla de
  //    Leandro 12-11): … cuesta 10 …» y cero videos, también tras un Seguir. marcarUltra sigue: la cuenta anotada Ultra deja de serlo
  async 'cu-u4-lp-cobra'() {
    store.cuentas = { [CU[0]]: { ultra: true } };   // (la anotó marcarUltra en otra corrida: su LP salía a 0)
    await montar(perfil({ 0: { saldo: 50, vid: PAGA, precios: { lp: 10 } } }));
    await cargar({ broll: 1 });
    await panel('empezar');
    await hasta(() => estado() === 'pausa' || estado() === 'terminado', 150e3, 'pausa por el modelo');
    const re = /⏸ MODELO: Sólo Veo 3\.1 - Lite \[Lower Priority\] \(regla de Leandro 12-11\): Veo 3\.1 - Lite \[Lower Priority\]( \d+p)? cuesta 10 (puntos|créditos)/;
    chequeo(logTiene(re), 'sin «⏸ MODELO: Sólo Veo 3.1 - Lite [Lower Priority] (regla de Leandro 12-11): … cuesta 10»: ' + ultimas(6));
    chequeo(estado() === 'pausa' && /^Sólo Veo 3\.1 - Lite \[Lower Priority\] \(regla de Leandro 12-11\)/.test(run().msg || ''), 'la pausa no lo dice primero: ' + estado() + ' · ' + run().msg);
    chequeo(((store.cuentas || {})[CU[0]] || {}).ultra === false, 'marcarUltra no la desmarcó (el LP cobra 10): ' + JSON.stringify((store.cuentas || {})[CU[0]]));
    chequeo(logTiene(/· leannnroldan ya no es Ultra \(Veo 3\.1 - Lite \[Lower Priority\] cuesta 10 /), 'sin «· leannnroldan ya no es Ultra (… cuesta 10 …)»: ' + ultimas(8));
    const n = LOG().filter((l) => /⏸ MODELO/.test(l)).length;
    const r = await puente('seguir');
    chequeo(r && r.ok, 'Seguir del puente: ' + JSON.stringify(r));
    await hasta(() => LOG().filter((l) => /⏸ MODELO/.test(l)).length > n && estado() === 'pausa', 60e3, '2.ª pausa por el modelo');
    chequeo(!videosE().length && !LOG().some((l) => /🎬 video/.test(l)), 'salió un video: ' + JSON.stringify(videosE().map((e) => [e.modelo, e.costo])) + ' · ' + LOG().filter((l) => /🎬/.test(l)).join(' | '));
    return String(run().msg || '').slice(0, 200);
  },
  // ---- (0.7.2.17 A2) PR12. «MentraLabs» (sin espacio, el de antes) y «Mentra Labs» en la lista: entra SÓLO a «Mentra Labs» (la
  //      comparación sigue normalizada, pero sin el espacio es OTRO proyecto). Copia de prExacto (cu-pr1-exacto), con el default
  async 'cu-pr12-marca-espacio'() {
    await montarInicio(perfil({ 0: { proyectos: [{ id: MX, titulo: 'MentraLabs' }, { id: RC, titulo: 'Recetas' }, { id: ML, titulo: 'Mentra Labs' }], listaMs: 1500 } }));
    await cargar({ broll: 1 });
    const r = await panel('empezar');
    chequeo(r && r.ok, 'Empezar en el inicio de Flow: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 200e3, 'terminado');
    chequeo(pry('tarjeta').length === 1 && pry('tarjeta')[0].id === ML, 'tarjetas tocadas (esperaba sólo «Mentra Labs» …' + ML.slice(-6) + '): ' + JSON.stringify(PRY));
    chequeo(!pry('nuevo-clic').length, 'tocó «Nuevo proyecto»: ' + JSON.stringify(PRY));
    chequeo(((store.cfg || {}).proyectos || {})[CU[0]] === ML, 'proyecto anotado de leannnroldan: ' + JSON.stringify((store.cfg || {}).proyectos));
    chequeo(ENVIOS.length === 2 && ENVIOS.every((e) => e.proyecto === ML && e.cuenta === CU[0]), 'envíos: ' + envTxt());
    chequeo(logTiene(new RegExp('📁 leannnroldan: entro a «Mentra Labs» \\(…' + ML.slice(-12) + '\\)')), 'sin «📁 leannnroldan: entro a «Mentra Labs»»: ' + ultimas(10));
    verdadOk();
    return 'tarjeta …' + ML.slice(-6) + ' · ' + envTxt();
  },
  // ---- (0.7.2.17 A2) PR13. Sin «Mentra Labs» en la lista (sólo «Recetas» y el viejo «MentraLabs»): PAUSA «no encuentro el proyecto»,
  //      0 envíos, NUNCA lo crea (crear_proyecto: false, el default). Copia de prCrear (cu-pr2-crear) con la pausa de cu-pr3-dos
  async 'cu-pr13-sin-marca'() {
    const pf = perfil({ 0: { proyectos: [{ id: RC, titulo: 'Recetas' }, { id: MX, titulo: 'MentraLabs' }] } });
    await montarInicio(pf);
    await cargar({ broll: 1 });
    const r = await panel('empezar');
    chequeo(r && r.ok, 'Empezar en el inicio de Flow: ' + JSON.stringify(r));
    await hasta(() => estado() === 'pausa', 60e3, 'la pausa «no encuentro el proyecto»');
    await esperar(1500);
    chequeo(/^No encuentro el proyecto «Mentra Labs» en leannnroldan/.test(run().msg || ''), 'la pausa: ' + estado() + ' · ' + run().msg);
    chequeo(!pry('nuevo-clic').length && !pry('nuevo').length && pf[0].proyectos.length === 2, 'CREÓ un proyecto: ' + JSON.stringify(PRY) + ' · ' + JSON.stringify(pf[0].proyectos));
    chequeo(!pry('tarjeta').length, 'entró a una tarjeta: ' + JSON.stringify(pry('tarjeta')));
    chequeo(ENVIOS.length === 0, 'envíos: ' + envTxt());
    chequeo(!store.creandoProyecto, 'quedó la marca creandoProyecto: ' + JSON.stringify(store.creandoProyecto));
    return String(run().msg).slice(0, 120);
  },
  // ---- (0.7.2.18, Flow REAL 13-11) PR14. La tarjeta como en la Flow de verdad (arnes ct.tarjetaReal): el <a> es un overlay
  //      «Abrir proyecto» sin texto y el nombre va en un div hermano. La 0.7.2.17 leía «Abrir proyecto» como título de las 21 tarjetas
  //      y pausaba «No encuentro el proyecto» (prueba real 13-11 16:25, 0 envíos). Copia de cu-pr12-marca-espacio con tarjetaReal
  async 'cu-pr14-tarjeta-real'() {
    await montarInicio(perfil({ 0: { proyectos: [{ id: MX, titulo: 'MentraLabs' }, { id: RC, titulo: 'Recetas' }, { id: ML, titulo: 'Mentra Labs' }], listaMs: 1500, tarjetaReal: true } }));
    await cargar({ broll: 1 });
    const r = await panel('empezar');
    chequeo(r && r.ok, 'Empezar en el inicio de Flow: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 200e3, 'terminado (o la pausa del bug)');
    chequeo(estado() === 'terminado', 'quedó en ' + estado() + ': ' + run().msg);
    chequeo(pry('tarjeta').length === 1 && pry('tarjeta')[0].id === ML, 'tarjetas tocadas (esperaba sólo «Mentra Labs» …' + ML.slice(-6) + '): ' + JSON.stringify(PRY));
    chequeo(!pry('boton-tarjeta').length && !pry('nuevo-clic').length, 'tocó un botón de tarjeta o «Nuevo proyecto»: ' + JSON.stringify(PRY));
    chequeo(ENVIOS.length === 2 && ENVIOS.every((e) => e.proyecto === ML && e.cuenta === CU[0]), 'envíos: ' + envTxt());
    chequeo(logTiene(new RegExp('📁 leannnroldan: entro a «Mentra Labs» \\(…' + ML.slice(-12) + '\\)')), 'sin «📁 leannnroldan: entro a «Mentra Labs»»: ' + ultimas(10));
    verdadOk();
    return 'tarjeta …' + ML.slice(-6) + ' · ' + envTxt();
  },
  // ---- (0.7.2.18) PR15. Tarjetas reales SIN «Mentra Labs»: la pausa nombra los títulos que leyó («MentraLabs», «Recetas»), nunca
  //      «Abrir proyecto» (así la próxima pausa de la Flow real dice qué vio). 0 envíos, no crea. Copia de cu-pr13-sin-marca
  async 'cu-pr15-tarjeta-real-sin-marca'() {
    const pf = perfil({ 0: { proyectos: [{ id: RC, titulo: 'Recetas' }, { id: MX, titulo: 'MentraLabs' }], tarjetaReal: true } });
    await montarInicio(pf);
    await cargar({ broll: 1 });
    const r = await panel('empezar');
    chequeo(r && r.ok, 'Empezar en el inicio de Flow: ' + JSON.stringify(r));
    await hasta(() => estado() === 'pausa', 60e3, 'la pausa «no encuentro el proyecto»');
    await esperar(1500);
    const msg = String(run().msg || '');
    chequeo(/^No encuentro el proyecto «Mentra Labs» en leannnroldan/.test(msg), 'la pausa: ' + estado() + ' · ' + msg);
    chequeo(/«Recetas»/.test(msg) && /«MentraLabs»/.test(msg) && !/Abrir proyecto/.test(msg), 'la pausa no nombra los títulos leídos: ' + msg);
    chequeo(!pry('nuevo-clic').length && !pry('tarjeta').length && !pry('boton-tarjeta').length, 'tocó algo: ' + JSON.stringify(PRY));
    chequeo(ENVIOS.length === 0, 'envíos: ' + envTxt());
    return msg.slice(0, 160);
  },
  // ---- (0.7.2.17 A3) Empezar LIMPIO: corrida 1 en leannnroldan (/u/0/) que Leandro PAUSA con la lista a medias; pasa la pestaña a
  //      leaaroldan (/u/1/) y toca Empezar SOBRE LA MISMA LISTA (una lista nueva ya borra run: CF.cargarPegado). Desde ese Empezar,
  //      run.cuenta es la de la pestaña (nunca la de la 1) y lo que queda sale en leaaroldan. Copia de cu-cambio (montar + cargar +
  //      Empezar + terminado) con la Pausa a mitad de frenoadv-ventana-recarga y la navegación de la pestaña de navegarA
  // ---- (29-11, HERRAMIENTA Chiara) PR16. Una lista con `proyecto` (cola.proyecto = «Chiara V5») corre SÓLO en ese proyecto aunque
  //      la pestaña esté en «Mentra Labs» (el anotado de la cuenta): va ahí, manda ahí y la cuenta NO lo adopta (su anotado sigue ML).
  //      Después, una lista SIN proyecto (el uso de siempre, MAYLEN) vuelve a «Mentra Labs». Copia de cu-pr12-marca-espacio
  async 'cu-pr16-lista-proyecto'() {
    const CH = '1b2c3d4e-5f60-4a7b-8c9d-0e1f2a3b4c5d';   // «Chiara V5»
    await montarInicio(perfil({ 0: { proyectos: [{ id: ML, titulo: 'Mentra Labs' }, { id: CH, titulo: 'Chiara V5' }] } }),
      { sinAnotar: [], cfg: { proyectos: { [CU[0]]: ML } } });
    await cargar({ broll: 1 });
    Object.assign(store.cola, { proyecto: CH, ignorar_ajenas: true });
    const r = await panel('empezar');
    chequeo(r && r.ok, 'Empezar (lista con proyecto): ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 200e3, 'terminado (lista Chiara)');
    // (el 1.er ítem de una lista en esta maqueta puede caer en «El prompt con menciones no quedó bien escrito», el ENGANCHE de la
    //  maqueta; también en cu-pr8 de base): se mide DÓNDE sale, no cuántos salen
    const env1 = ENVIOS.slice();
    chequeo(env1.length >= 1 && env1.every((e) => e.proyecto === CH), 'envíos de la lista Chiara fuera de «Chiara V5»: ' + envTxt());
    chequeo(((store.cfg || {}).proyectos || {})[CU[0]] === ML, 'la cuenta ADOPTÓ el proyecto de la lista: ' + JSON.stringify((store.cfg || {}).proyectos));
    chequeo(logTiene(new RegExp('📁 leannnroldan: esta lista va a su proyecto \\(…' + CH.slice(-12) + '\\)')), 'sin «📁 … esta lista va a su proyecto»: ' + ultimas(10));
    // 2) la de siempre (lista nueva SIN proyecto, como `cola` de MAYLEN): la pestaña quedó en «Chiara V5» → vuelve a «Mentra Labs»
    store.cola = null; store.prog = {};
    await cargar({ broll: 2 });
    chequeo(!store.cola.proyecto, 'la lista nueva heredó el proyecto: ' + store.cola.proyecto);
    const r2 = await panel('empezar');
    chequeo(r2 && r2.ok, 'Empezar (lista de siempre): ' + JSON.stringify(r2));
    await hasta(() => estado() === 'terminado' || estado() === 'pausa', 240e3, 'terminado (lista de siempre)');
    const env2 = ENVIOS.slice(env1.length);
    chequeo(env2.length >= 1 && env2.every((e) => e.proyecto === ML), 'la lista de siempre no salió en «Mentra Labs»: ' + envTxt());
    return 'Chiara …' + CH.slice(-6) + ' ×' + env1.length + ' · después Mentra …' + ML.slice(-6) + ' ×' + env2.length;
  },
  async 'cu-a3-empezar-limpio'() {
    await montar(perfil({ 1: { saldo: 500 } }));
    await cargar({ ugc: 3, aLaVez: 1 });
    const [i1] = items();
    let r = await panel('empezar');
    chequeo(r && r.ok, 'Empezar 1: ' + JSON.stringify(r));
    await hasta(() => ENVIOS.some((e) => e.video), 120e3, 'el 1.er video (corrida 1)');
    await panel('pausa');   // nada nuevo; lo que vuela termina
    await hasta(() => estado() === 'pausa' && prog(i1.id).estado === 'hecho', 120e3, 'pausa con el 1.º hecho (corrida 1)');
    await esperar(1500);
    chequeo(run().cuenta === CU[0] && ENVIOS.length > 0 && ENVIOS.every((e) => e.cuenta === CU[0]), 'corrida 1: run.cuenta ' + run().cuenta + ' · ' + envTxt());
    chequeo(items().some((i) => prog(i.id).estado !== 'hecho'), 'corrida 1: no quedó nada pendiente para la 2');
    const n1 = ENVIOS.length;
    await navegarA('https://flow.google.com/u/1/project/' + PROY[1] + '?hl=es');
    await esperar(1500);
    r = await panel('empezar');
    chequeo(r && r.ok, 'Empezar 2: ' + JSON.stringify(r));
    const vistas = new Set([run().cuenta]);
    const vig = setInterval(() => vistas.add(run().cuenta), 20);
    await hasta(() => estado() === 'terminado', 200e3, 'terminado (corrida 2)');
    clearInterval(vig);
    chequeo(!vistas.has(CU[0]), 'la corrida 2 arrastró run.cuenta de la 1 (leannnroldan) después del Empezar: vi ' + [...vistas].join(', '));
    chequeo(run().cuenta === CU[1] && !run().cuentaPendiente, 'corrida 2: run.cuenta ' + run().cuenta + ' · cuentaPendiente ' + run().cuentaPendiente);
    chequeo(ENVIOS.length > n1 && ENVIOS.slice(n1).every((e) => e.cuenta === CU[1]), 'corrida 2: envíos ' + envTxt());
    chequeo(navsCuenta().length === 0, 'corrida 2: cambió de cuenta sola: ' + JSON.stringify(navsCuenta().map((n) => n.url)));
    return 'run.cuenta tras el Empezar 2: ' + [...vistas].map((e) => CF.usuario(e || '?')).join(', ') + ' · ' + envTxt();
  },
};

(async () => {
  let resumen = '';
  try {
    if (!E[MODO]) throw new Error('escenario desconocido: ' + MODO);
    CF = require(EXT + 'comun.js');
    Object.assign(SELJ.ext, { variantes_video: 1, forzar_hl: true });   // los de fábrica (el arnés los pone en ×3 / sin hl para los viejos)
    BAJAR_EN_ARRANQUE = false;   // «bajar videos» como viene: PRENDIDO (regla 03-11)
    resumen = await E[MODO]();
    chequeo(!NOTAS.some((x) => /NO REAL/.test(x)), 'clic no real');
    for (const n of NAVS) {   // regla 03-11 d: nunca un email en la dirección; siempre hl=es; nunca AccountChooser ni otra página
      const u = new URL(n.url);
      chequeo(!/@|%40/i.test(n.url), 'EMAIL en la dirección: ' + n.url);
      chequeo(u.origin === 'https://flow.google.com' && u.searchParams.get('hl') === 'es' && !u.searchParams.has('authuser'), 'dirección rara: ' + n.url);
    }
    chequeo(!CUENTA_PAG || !CUENTA_PAG.abierto(), 'quedó abierto el panel de la cuenta');
  } catch (e) {
    FALLAS.push('EXCEPCIÓN ' + (e && e.stack));
  }
  if (FALLAS.length) {
    console.log('LOG\n  ' + LOG().slice(-40).join('\n  '));
    console.log('NOTAS ' + NOTAS.join(' | ').slice(-2500));
  }
  console.log(`VEREDICTO ${MODO} ${FALLAS.length ? 'FALLA' : 'OK'} · ${resumen || ''}` + (FALLAS.length ? '\n  - ' + [...new Set(FALLAS)].slice(0, 12).join('\n  - ') : ''));
  process.exit(0);
})();
