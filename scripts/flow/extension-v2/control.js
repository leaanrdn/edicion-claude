// Cola Flow v2 — CONTROL desde el puente (0.6.0, v2l). Lo importa background.js (importScripts: service worker clásico)
// y usa sus funciones (pestana, aTab, ocupadoAhora, adjuntar, soltar, enSerie) y su storage (S) en el momento de cada
// orden. Todo dentro de esta IIFE: un nombre de nivel superior acá chocaría con los de background.js.
//   · Comandos CON NOMBRE (lista blanca), nunca código que venga de afuera: mirar · captura · pestanas · f5 · enfocar · abrir.
//   · Sólo pestañas de https://flow.google.com. Las URLs salen SIN query; las de medios (flow-content.google) nunca salen.
//   · Lo que ACTÚA (f5, enfocar, abrir; y `recargar`, background.js) se rechaza con un freno de cuenta (nunca, ni con --forzar), con
//     un DESAFÍO a la vista en cualquier pestaña de Flow, con un costo ≠ 0 en la pestaña (0.7.1 ronda 2: salvo el de la opción
//     que la cola eligió para su ítem en curso, ahí mismo) o (0.6.1 F3) si la pestaña sobre la que
//     se actúa no contesta (no se pudo mirar; 0.6.1 G3: una DESCARTADA por Chrome no cuenta — no muestra nada — y lo suyo en
//     vuelo lo dice el storage). mirar, captura y estado siguen andando.
//     Claude NUNCA resuelve ni esquiva un desafío.
//   · HUELLAS (SHA-256) de los archivos de la extensión en la foto: `puente_flow.py estado` avisa si Chrome corre otra carpeta.
//   · (17-11, HERRAMIENTA I) `abrir` SIN url = el proyecto «Mentra Labs» · (0.7.2.24, Leandro 20-11) SIEMPRE en una VENTANA PROPIA
//     nueva, sin foco, en el lugar del puente; nunca una pestaña en una ventana ya abierta · `cerrar_huerfanas`: tras abrir, cierra las pestañas de Flow cuyo content no contesta, SÓLO con
//     nada en vuelo y con la nueva contestando sin desafío. Con la extensión sin consultar, puente_control lanza Brave SÓLO con el perfil fijado a mano en
//     navegador_flow.json (Leandro 17-11, opción A): nadie lee ni lista perfiles (regla 03-11 e, punto 7).
(function (G) {
  'use strict';
  const ACCIONES = new Set(['mirar', 'captura', 'pestanas', 'f5', 'enfocar', 'abrir']);
  const ARCHIVOS = ['background.js', 'comun.js', 'content.js', 'control.js', 'mirar.js', 'panel.html', 'panel.js', 'panel.css', 'selectores.json', 'selectores-v2.json'];
  const ANCHO_MAX = 1280;
  const ES_FLOW = (u) => /^https:\/\/flow\.google\.com(\/|$)/.test(String(u || ''));
  const sinQuery = (u) => String(u || '').split(/[?#]/)[0];
  const sinUrls = (s) => String(s == null ? '' : s).replace(/\b(?:https?:\/\/|blob:|data:)[^\s"'«»<>()]+/gi, (u) => (ES_FLOW(u) ? sinQuery(u) : '[medio]'));
  const corta = (u) => sinQuery(u).replace(/^https:\/\/flow\.google\.com/, '') || '/';
  const nombre = (t) => 'la pestaña ' + t.id + ' ' + corta(t.url);
  const hasta = (p, ms, def) => Promise.race([p, new Promise((ok) => setTimeout(() => ok(def), ms))]);
  // (0.7.2.34) capturas seguidas sin respuesta de Chrome (n se pone en 0 con una que sale). En memoria del SW: si se reinicia, cuenta de nuevo
  const noDibuja = { n: 0, t: null, que: null };
  // (0.7.2.35, Leandro 23-11 «Cola Flow AUTÓNOMA») lo resuelve el PUENTE solo (autonomia_flow.Vigia): mata sólo el proceso de GPU y hace F5
  const NO_DIBUJA = 'Brave no dibuja (¿GPU colgada?): la grilla queda en «Cargando…» y los clics no salen. Lo resuelve el puente solo: '
    + 'mata sólo el proceso de GPU de Brave (brave --type=gpu; Brave lo vuelve a crear) y hace F5 de la pestaña de la corrida '
    + '(selectores.json autonomia.gpu_auto=false = sólo este aviso; a mano: Shift+Esc › «Proceso de GPU» › Finalizar proceso)';

  async function preguntar(tabId, que, extra, ms) {   // a mirar.js de esa pestaña (null = no contestó)
    try { return await hasta(chrome.tabs.sendMessage(tabId, { ...(extra || {}), que, type: 'cf_mirar' }), ms || 4000, null); } catch (e) { return null; }
  }
  async function flowTabs() {
    const ts = await chrome.tabs.query({ url: 'https://flow.google.com/*' }).catch(() => []);
    return (ts || []).filter((t) => ES_FLOW(t.url));
  }
  // la pestaña pedida (el id que da `pestanas`) o, sin número, la de la corrida / la única / la activa (como el resto)
  async function tabDe(d, obligatoria) {
    const p = d.pestana;
    if (p !== undefined && p !== null && p !== '') {
      const id = Number(p);
      if (!Number.isInteger(id) || id < 0) return { error: 'pestaña inválida: ' + String(p).slice(0, 20) };
      const t = await chrome.tabs.get(id).catch(() => null);
      if (!t) return { error: 'no existe la pestaña ' + id + ' (mirá `puente_flow.py pestanas`)' };
      if (!ES_FLOW(t.url)) return { error: 'la pestaña ' + id + ' no es de Flow: sólo pestañas de https://flow.google.com' };
      return { tab: t };
    }
    if (obligatoria) return { error: 'falta el número de pestaña (mirá `puente_flow.py pestanas`)' };
    const id = await pestana();
    const t = id ? await chrome.tabs.get(id).catch(() => null) : null;
    if (!t || !ES_FLOW(t.url)) return { error: 'No hay una pestaña de Flow clara: abrí el proyecto o pasá --pestana <id> (`puente_flow.py pestanas`)' };
    return { tab: t };
  }
  const registrar = (m) => enSerie(async () => {   // al registro de la cola (el mismo del panel y de `estado`)
    const { log = [] } = await S.get('log');
    log.push(CF.hora().slice(11) + ' ' + m);
    await S.set({ log: log.slice(-200) });
  }).catch(() => {});

  // (0.7.1 ronda 2, §12.3: Leandro «dale») un costo ≠ 0 a la vista se ACEPTA sólo si es el de la opción que la cola eligió
  // para el ítem que está armando EN ESA pestaña: el mismo número, la corrida viva de esa pestaña y el ítem «en curso» en el
  // storage. Otro costo, sin corrida, otra pestaña o el ítem ya hecho → la traba de siempre
  async function costoElegido(tabId, s) {
    const e = s && s.elegida;
    if (!e || !e.id || typeof e.costo !== 'number' || e.costo !== s.costo) return false;
    const { run, prog = {} } = await S.get(['run', 'prog']);
    return !!(run && run.tabId === tabId && CF.vivo(run) && (prog[e.id] || {}).estado === 'en curso');
  }
  // lo que traba TODO lo que actúa. objetivos = ids de las pestañas que se tocan (para el costo)
  async function traba(objetivos) {
    const { frenoCuenta } = await S.get('frenoCuenta');
    if (frenoCuenta) return 'FRENO DE CUENTA puesto (' + (frenoCuenta.motivo || 'aviso de Flow') + '): nada que actúe pasa, ni con --forzar. Lo levanta Leandro, desde el panel';
    const sinMirar = [];
    const descartadas = [];
    for (const t of await flowTabs()) {
      // (0.6.1 G3) una pestaña DESCARTADA por Chrome (ahorro de memoria) no tiene página ni content script: nada a la vista que
      // mirar (ningún desafío) y se recarga sola al activarla → no traba (antes: «no pude MIRAR» frenaba `recargar` y `f5 --todas`).
      // Lo que tenga en vuelo se decide por el storage (ocupadoAhora en `recargar`; enVuelo en f5)
      if (t.discarded) { descartadas.push(t.id); continue; }
      const s = await preguntar(t.id, 'señales', null, 3000);
      if (!s || !s.ok) { sinMirar.push(t.id); continue; }
      if (s.desafio) return 'DESAFÍO a la vista en ' + nombre(t) + ' (' + (s.motivo || '') + '): nada que actúe pasa. Lo mira y lo resuelve Leandro (Claude nunca)';
      // (0.7.0) la palabra de Flow (puntos / créditos) viene con las señales; un content viejo no la manda → «puntos»
      if (objetivos.includes(t.id) && s.costo && !(await costoElegido(t.id, s))) {
        return nombre(t) + ' muestra un COSTO de ' + s.costo + ' ' + (s.unidad || 'puntos') + ': eso lo decide Leandro, en Flow / el panel';
      }
    }
    // (0.6.1 F3, R1) una pestaña SOBRE LA QUE SE ACTÚA que no contesta (content script huérfano tras recargar la extensión, o sin cargar)
    // puede tener un desafío que no se ve: sin mirar no se actúa (antes: F5 igual, con una nota). Las pestañas que no se tocan
    // y no contestan sólo van en la nota
    const ciegas = sinMirar.filter((id) => objetivos.includes(id));
    if (ciegas.length) return 'no pude MIRAR la pestaña ' + ciegas.join(', ') + ' (el content script no contesta: huérfano tras recargar la extensión, o sin cargar) y podría tener un desafío a la vista: no actúo a ciegas. Que Leandro la recargue (F5), mirala con `captura --pestana ' + ciegas[0] + '` o (17-11) abrí una nueva y cerrá la huérfana: `puente_flow.py abrir --cerrar-huerfanas` (sólo con nada en vuelo)';
    return sinMirar.length || descartadas.length ? { sinMirar, descartadas } : null;
  }
  // en vuelo = lo de la corrida si se toca SU pestaña (ocupadoAhora + corrida viva) · si no, lo que esa pestaña tiene en memoria
  async function enVuelo(ids) {
    const { run } = await S.get('run');
    const viva = run && CF.corriendo(run) ? run.tabId : null;
    let m = [];
    if (viva !== null && ids.includes(viva)) {
      m = await ocupadoAhora();
      if (!m.length && ['corriendo', 'espera'].includes(run.estado)) m.push('la corrida está ' + run.estado + (run.msg ? ': ' + String(run.msg).slice(0, 120) : ''));
    } else {
      for (const id of ids) {
        const r = await hasta(aTab(id, { tipo: 'ocupado' }), 3000, null);
        if (r && r.ok && Array.isArray(r.motivos)) m.push(...r.motivos);
      }
    }
    // (0.6.1 G3) una pestaña DESCARTADA no tiene memoria que preguntar: lo suyo en vuelo (g_img/g_vid enviados, corrida, subidas,
    // descargas) sólo está en el storage → también decide (nunca «nada en vuelo» porque no contestó)
    let desc = false;
    for (const id of ids) { const t = await chrome.tabs.get(id).catch(() => null); if (t && t.discarded) desc = true; }
    if (desc) m.push(...CF.ocupado(await S.get(CF.CLAVES_OCUPADO)));
    return [...new Set(m)];
  }
  // (17-11, HERRAMIENTA I) adonde va `abrir` SIN url: el proyecto ANOTADO de la cuenta (cfg.proyectos — el que la cola adoptó —; uno
  // raro no se usa) o CF.PROYECTO_MENTRA; con el /u/N/ de una pestaña que ya esté en ese proyecto. Lo arma CF.urlFlow (la única)
  const ID_PROYECTO = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;
  async function urlMentra() {
    const { cfg } = await S.get('cfg');
    const anot = String(((cfg || {}).proyectos || {})[CF.cuentasDe(cfg)[0]] || '');
    const id = ID_PROYECTO.test(anot) ? anot : CF.PROYECTO_MENTRA;
    const ya = (await flowTabs()).find((t) => CF.proyectoDe(t.url) === 'https://flow.google.com/project/' + id);
    return CF.urlFlow({ base: ya ? sinQuery(ya.url) : 'https://flow.google.com/', proyecto: id });
  }
  // ---- (0.7.2.24, Leandro 20-11 «que la pestaña de Flow sea en una ventana particular. NUNCA agarrar una ventana ya abierta»)
  // VENTANAS PROPIAS = las que creó Cola Flow (abrir / aPropia), anotadas en storage `ventanasPropias` [{id, t}]; los id de Chrome no
  // sobreviven a un reinicio de Brave (background.js las olvida en onStartup). Sólo ésas se ubican y se fijan (puente: ventana_flow.py)
  const hayVentanas = () => !!(chrome.windows && chrome.windows.get && chrome.windows.create);
  async function propias() {   // ids de las propias VIVAS, la más nueva primero (las cerradas se borran de la lista)
    if (!hayVentanas()) return [];
    const { ventanasPropias: vp } = await S.get('ventanasPropias');
    if (!Array.isArray(vp) || !vp.length) return [];
    const vivas = [];
    for (const x of vp) if (x && Number.isInteger(x.id) && (await chrome.windows.get(x.id).catch(() => null))) vivas.push(x);
    if (vivas.length !== vp.length) await S.set({ ventanasPropias: vivas });
    return vivas.sort((a, b) => (b.t || 0) - (a.t || 0)).map((x) => x.id);
  }
  // (29-11, Leandro «ventana ÚNICA de Cola Flow») UNA sola propia anotada: la nueva reemplaza a las de antes (que quedan como
  // cualquier otra ventana: no se cierran ni se tocan; el puente suelta la que tenía fija). Antes eran hasta 10 y con `abrir` + una
  // mudanza quedaban dos «propias»: la del abrir flotando a la derecha y la de la corrida.
  async function anotarPropia(id) {
    await S.set({ ventanasPropias: [{ id, t: Date.now() }] });
  }
  // dónde nace: el lugar que calcula el puente (ventana_flow.objetivo, DIP con los bordes invisibles; /api/pendientes →
  // `ventanaObjetivo`). Con --ventana-fija no o sin dato: donde Chrome quiera ({}). state 'normal' sí se combina con bounds
  async function limites() {
    const { cfg = {}, ventanaObjetivo: o } = await S.get(['cfg', 'ventanaObjetivo']);
    if ((cfg || {}).ventanaFija === false || !o || ![o.left, o.top, o.width, o.height].every(Number.isFinite) || o.width < 300 || o.height < 300) return {};
    return { left: o.left, top: o.top, width: o.width, height: o.height };
  }
  // la pestaña de la corrida a LA ventana PROPIA (Empezar / Seguir): si ya está sola en la propia, nada. Si no, salvo clics en curso
  // o una subida (CF.noMudar, 29-11: mudar no recarga; antes pedía «nada en vuelo» como recargar y tras una pausa nunca mudaba):
  //  · hay una propia viva con SÓLO pestañas de Flow (las abrió `abrir`) → la de la corrida ENTRA ahí (tabs.move, mismo id, sin
  //    recargar) y esas otras se cierran (son de Cola Flow; nunca una de Leandro): una sola ventana, la de siempre.
  //  · si no, chrome.windows.create({tabId}) la MUDA a una nueva (sin foco, en el lugar del puente); la ventana vieja queda con lo suyo.
  // Devuelve null (lista) o el motivo por el que no la mudó (va al registro)
  async function aPropia(tabId) {
    if (!hayVentanas()) return null;
    const t = await chrome.tabs.get(tabId).catch(() => null);
    if (!t || !ES_FLOW(t.url)) return null;
    const pv = await propias();
    if (pv.includes(t.windowId) && (await chrome.tabs.query({ windowId: t.windowId })).length === 1) return null;
    const m = CF.noMudar(await S.get(CF.CLAVES_OCUPADO));
    if (m.length) return 'no mudé ' + nombre(t) + ' a una ventana propia: hay algo en vuelo — ' + [...new Set(m)].join(' · ').slice(0, 300);
    for (const wid of pv) {
      if (wid === t.windowId) continue;
      const otras = await chrome.tabs.query({ windowId: wid });
      if (!otras.length || !otras.every((x) => ES_FLOW(x.url))) continue;
      await chrome.tabs.move(t.id, { windowId: wid, index: -1 });
      for (const x of otras) await chrome.tabs.remove(x.id).catch(() => {});
      await anotarPropia(wid);
      await registrar('Mudé ' + nombre(t) + ' a la ventana propia (' + wid + ') y cerré ' + (otras.length === 1 ? 'su otra pestaña de Flow ' + otras[0].id : 'sus otras ' + otras.length + ' pestañas de Flow') + ' (abiertas por Cola Flow) (Claude)');
      return null;
    }
    const w = await chrome.windows.create({ tabId: t.id, focused: false, type: 'normal', state: 'normal', ...(await limites()) });
    await anotarPropia(w.id);
    await registrar('Mudé ' + nombre(t) + ' a una ventana propia (' + w.id + ') (Claude)');
    return null;
  }
  // (17-11) «abrir una nueva y cerrar la huérfana» (Leandro: SÓLO con nada en vuelo). Huérfana = pestaña de Flow cuyo content no
  // contesta (tras recargar la extensión): no se la puede mirar ni le llega una orden. Se cierra recién cuando la NUEVA contesta sin
  // desafío y sin freno, y si al volver a preguntarle sigue callada. Nunca la de la corrida viva ni una descartada por Chrome
  async function cerrarHuerfanas(tr, nueva) {
    const ids = ((tr && tr.sinMirar) || []).filter((id) => id !== nueva);
    if (!ids.length) return { cerradas: [] };
    const { run } = await S.get('run');
    const m = [...(await ocupadoAhora())];
    if (run && CF.corriendo(run)) m.push('la corrida está ' + run.estado);
    if (m.length) return { cerradas: [], no_cerre: 'no cierro la(s) huérfana(s) ' + ids.join(', ') + ': hay algo en vuelo — ' + [...new Set(m)].join(' · ').slice(0, 300) };
    let s = null;
    for (const fin = Date.now() + 20e3; Date.now() < fin;) {
      s = nueva ? await preguntar(nueva, 'señales', null, 3000) : null;
      if (s && s.ok) break;
      await new Promise((ok) => setTimeout(ok, 1000));
    }
    if (!s || !s.ok) return { cerradas: [], no_cerre: 'no cierro la(s) huérfana(s) ' + ids.join(', ') + ': la pestaña nueva no contestó en 20 s' };
    if (s.desafio) return { cerradas: [], no_cerre: 'no cierro nada: la pestaña nueva muestra un DESAFÍO (' + (s.motivo || '') + '). Lo resuelve Leandro (Claude nunca)' };
    if ((await S.get('frenoCuenta')).frenoCuenta) return { cerradas: [], no_cerre: 'no cierro nada: se puso el FRENO DE CUENTA' };
    const cerradas = [];
    for (const id of ids) {
      const t = await chrome.tabs.get(id).catch(() => null);
      if (!t || !ES_FLOW(t.url) || t.discarded || (run && run.tabId === id && CF.vivo(run))) continue;
      if (await preguntar(id, 'señales', null, 3000)) continue;   // volvió a contestar: no es huérfana
      try {
        await chrome.tabs.remove(id);
        cerradas.push(id);
        await registrar('Cerré la pestaña huérfana ' + id + ' ' + corta(t.url) + ' (no contestaba; nada en vuelo) (Claude, puente)');
      } catch (e) { /* ya no estaba */ }
    }
    return { cerradas };
  }
  const nota = (tr) => {
    const o = {};
    if (tr && tr.sinMirar && tr.sinMirar.length) Object.assign(o, { sin_mirar: tr.sinMirar, nota: 'no pude mirar la(s) pestaña(s) ' + tr.sinMirar.join(', ') + ' (content script viejo o sin cargar)' });
    if (tr && tr.descartadas && tr.descartadas.length) o.descartadas = tr.descartadas;   // (0.6.1 G3) dormidas por Chrome: no se miran
    return o;
  };

  // ---------------------------------------------------------------- las órdenes
  async function ejecutar(t) {
    const d = (t && t.datos) || {};
    switch (t.accion) {
      case 'pestanas': {
        const { run } = await S.get('run');
        const ts = await flowTabs();
        return {
          ok: true,
          pestanas: ts.map((x) => ({
            id: x.id, titulo: sinUrls(x.title || '').slice(0, 80), ruta: sinQuery(x.url), activa: !!x.active, ventana: x.windowId,
            proyecto: (/\/project\/([\w-]+)/.exec(sinQuery(x.url)) || [])[1] || null, corrida: !!(run && run.tabId === x.id && CF.vivo(run)),
          })),
        };
      }
      case 'mirar': {
        const r = await tabDe(d);
        if (r.error) return { ok: false, error: r.error };
        const m = await preguntar(r.tab.id, 'mirar', { pestana: r.tab.id }, 8000);
        if (!m) return { ok: false, error: nombre(r.tab) + ' no contestó (¿content script viejo tras recargar la extensión? Mirala con `captura --pestana ' + r.tab.id + '`; recargarla (F5) a ciegas no: puede tener un desafío — que la recargue Leandro)' };
        if (!m.ok) return m;
        return { ok: true, pestana: r.tab.id, texto: m.texto, renglones: m.renglones, desafio: !!m.desafio, costo: m.costo == null ? null : m.costo };
      }
      case 'captura': {   // por el chrome.debugger que la extensión ya usa para el clic real (sin permisos nuevos)
        const r = await tabDe(d);
        if (r.error) return { ok: false, error: r.error };
        const id = r.tab.id;
        const ya = adjuntas.has(id);
        try {
          await adjuntar(id);
          const cdp = async (m, p) => { const x = await hasta(chrome.debugger.sendCommand({ tabId: id }, m, p), 10000, '__tarde'); if (x === '__tarde') throw new Error(m + ' no contestó en 10 s (¿pestaña en segundo plano? `puente_flow.py enfocar ' + id + '`)'); return x; };
          // (0.7.2.35) la SONDA del puente (cada ~2 min con la corrida corriendo): sólo getLayoutMetrics, sin imagen; cuenta igual
          if (d.sonda) { await cdp('Page.getLayoutMetrics', {}); noDibuja.n = 0; return { ok: true, pestana: id, sonda: true }; }
          const med = await preguntar(id, 'medidas', null, 1500);
          const lm = (await cdp('Page.getLayoutMetrics', {})) || {};
          const vv = lm.cssVisualViewport || lm.visualViewport || {};
          const w = vv.clientWidth || (med && med.vw) || ANCHO_MAX;
          const h = vv.clientHeight || (med && med.vh) || 800;
          const dpr = (med && med.dpr) || (lm.visualViewport && lm.cssVisualViewport && lm.cssVisualViewport.clientWidth ? lm.visualViewport.clientWidth / lm.cssVisualViewport.clientWidth : 1) || 1;
          const scale = Math.min(1, ANCHO_MAX / (w * dpr));
          const shot = await cdp('Page.captureScreenshot', { format: 'jpeg', quality: 70, clip: { x: vv.pageX || 0, y: vv.pageY || 0, width: w, height: h, scale }, captureBeyondViewport: false });
          if (!shot || !shot.data) throw new Error('Chrome no dio la imagen');
          noDibuja.n = 0;
          return { ok: true, pestana: id, jpg_b64: shot.data, ancho: Math.round(w * dpr * scale), alto: Math.round(h * dpr * scale) };
        } catch (e) {
          const msg = String((e && e.message) || e);
          // (0.7.2.34, en vivo 23-11) GPU de Brave colgada: getLayoutMetrics / captureScreenshot no contestan → `estado` avisa a las 2
          // seguidas (puente_control.avisos_estado). Sólo el AVISO: matar el proceso de GPU lo hace Leandro (nunca automático)
          if (/^Page\.(getLayoutMetrics|captureScreenshot) no contestó/.test(msg)) Object.assign(noDibuja, { n: noDibuja.n + 1, t: Date.now(), que: msg.split(' ')[0] });
          if (noDibuja.n >= 2) return { ok: false, error: 'captura: ' + msg + ' · ' + NO_DIBUJA, gpu_colgada: true };
          return { ok: false, error: 'captura: ' + msg };
        } finally {
          if (!ya) await soltar(id);
        }
      }
      case 'f5': {
        let objetivos;
        if (d.todas) objetivos = await flowTabs();
        else { const r = await tabDe(d); if (r.error) return { ok: false, error: r.error }; objetivos = [r.tab]; }
        if (!objetivos.length) return { ok: false, error: 'No hay pestañas de Flow abiertas' };
        const ids = objetivos.map((x) => x.id);
        const tr = await traba(ids);
        if (typeof tr === 'string') return { ok: false, error: 'No hago F5: ' + tr, traba: true };
        const m = await enVuelo(ids);
        if (m.length && !d.forzar) return { ok: false, error: 'No hago F5: hay algo en vuelo — ' + m.join(' · ').slice(0, 500) + ' (con --forzar igual lo hago: lo que salió y no se vio llegar queda DUDOSO, nunca se reenvía)', en_vuelo: m };
        const hechas = [];
        for (const x of objetivos) {
          try {
            await chrome.tabs.reload(x.id);
            hechas.push(x.id);
            await registrar('F5 de ' + nombre(x) + ' (Claude, puente)' + (m.length ? ' · FORZADO con algo en vuelo: ' + m.join(' · ').slice(0, 160) : ''));
          } catch (e) { /* esa pestaña se cerró */ }
        }
        return hechas.length ? { ok: true, f5: hechas, forzado: !!m.length, ...nota(tr) } : { ok: false, error: 'no pude recargar ninguna pestaña' };
      }
      case 'enfocar': {
        const r = await tabDe(d, true);
        if (r.error) return { ok: false, error: r.error };
        const tr = await traba([r.tab.id]);
        if (typeof tr === 'string') return { ok: false, error: 'No enfoco: ' + tr, traba: true };
        const { run } = await S.get('run');
        if (run && CF.corriendo(run) && run.tabId !== r.tab.id && !d.forzar) {
          const rt = await chrome.tabs.get(run.tabId).catch(() => null);
          if (rt && rt.windowId === r.tab.windowId) return { ok: false, error: 'No enfoco: la cola corre en la pestaña ' + run.tabId + ' de la misma ventana y quedaría atrás (con --forzar igual lo hago)' };
        }
        await chrome.tabs.update(r.tab.id, { active: true });
        await chrome.windows.update(r.tab.windowId, { focused: true }).catch(() => {});
        await registrar('Al frente ' + nombre(r.tab) + ' (Claude, puente)');
        return { ok: true, pestana: r.tab.id, ...nota(tr) };
      }
      case 'abrir': {   // (17-11) sin url = «Mentra Labs» (urlMentra); url vacía ≠ sin url: se rechaza como siempre
        let u = null;
        try { u = new URL(d.url === undefined || d.url === null ? await urlMentra() : String(d.url)); } catch (e) { /* inválida */ }
        if (!u || u.protocol !== 'https:' || u.hostname !== 'flow.google.com' || u.username || u.password || u.port) return { ok: false, error: 'Sólo abro https://flow.google.com/… (otro host, http, puerto o usuario: no)' };
        const tr = await traba([]);
        if (typeof tr === 'string') return { ok: false, error: 'No abro: ' + tr, traba: true };
        // (0.7.2.24, Leandro 20-11 «ventana particular · NUNCA agarrar una ventana ya abierta · nunca robar el foco») SIEMPRE una
        // ventana PROPIA nueva (d.ventana queda por compatibilidad), en el lugar del puente, SIN foco: al frente sólo con --forzar
        const alFrente = !!d.forzar;
        let t2 = null;
        let w = null;
        if (hayVentanas()) {
          w = await chrome.windows.create({ url: u.href, focused: alFrente, type: 'normal', state: 'normal', ...(await limites()) });
          t2 = (w && w.tabs && w.tabs[0]) || null;
          if (w && Number.isInteger(w.id)) await anotarPropia(w.id);
        } else t2 = await chrome.tabs.create({ url: u.href, active: alFrente });   // sin la API de ventanas (no pasa en Brave)
        await registrar('Abrí ' + u.origin + u.pathname + (w ? ' en una ventana propia nueva' : '') + (alFrente ? ' (al frente)' : ' (sin foco)') + ' (Claude, puente)');
        const res = { ok: true, pestana: t2 && t2.id, ruta: u.origin + u.pathname, al_frente: alFrente, ...(w ? { ventana_nueva: true, ventana: w.id } : {}), ...nota(tr) };
        return d.cerrar_huerfanas ? { ...res, ...(await cerrarHuerfanas(tr, t2 && t2.id)) } : res;
      }
      default:
        return { ok: false, error: 'acción desconocida: ' + t.accion };
    }
  }

  // ---------------------------------------------------------------- huellas de los archivos (una vez por arranque del SW)
  let huellas = null;
  async function sha(f) {
    const r = await fetch(chrome.runtime.getURL(f), { cache: 'no-store' });
    if (!r || !r.ok) return null;
    const h = await crypto.subtle.digest('SHA-256', await r.arrayBuffer());
    return Array.from(new Uint8Array(h)).map((x) => x.toString(16).padStart(2, '0')).join('');
  }
  async function foto() {
    if (!huellas) {
      huellas = (async () => {
        const o = {};
        for (const f of ARCHIVOS) { try { o[f] = await sha(f); } catch (e) { o[f] = null; } }
        return o;
      })();
    }
    let archivos = null;
    try { archivos = await huellas; } catch (e) { /* sin huellas */ }
    return { archivos, ...(noDibuja.n >= 2 ? { no_dibuja: { n: noDibuja.n, t: noDibuja.t, que: noDibuja.que, aviso: NO_DIBUJA } } : {}) };
  }

  // (0.6.1 F3) traba: también la usa `recargar` · (0.7.2.24) aPropia (Empezar / Seguir) y propias (pestana, ventanaCorrida): background.js
  G.ColaFlowControl = Object.freeze({ ACCIONES, ejecutar, foto, traba, aPropia, propias });
})(typeof self !== 'undefined' ? self : globalThis);
