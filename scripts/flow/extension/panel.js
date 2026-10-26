// Cola Flow — panel lateral. Carga la cola, muestra el estado (chrome.storage.local) y le manda las órdenes a la
// pestaña de Flow que corre (chrome.tabs.sendMessage). La cola corre en content.js.
'use strict';
const S = chrome.storage.local;
const $ = (id) => document.getElementById(id);
const CAMPOS = ['id', 'pieza', 'carpeta', 'tipo', 'prompt_imagen', 'prompt_video', 'depende_de', 'derivada_de', 'destino', 'titulo'];
const ACTIVOS = ['corriendo', 'espera', 'pausa'];
const ETQ = { inactivo: 'listo', corriendo: 'corriendo', pausa: 'en pausa', espera: 'te espera', frenado: 'frenado', terminado: 'terminado', cortado: 'cortado' };
const TIPO = { imagen: 'img', video_broll: 'b-roll', video_aroll: 'a-roll', imagen_fija: 'fija' };
let SELJ = null;

async function selectores() {
  if (!SELJ) SELJ = await (await fetch(chrome.runtime.getURL('selectores.json'))).json();
  return SELJ;
}
const vivo = (run) => !!run && Date.now() - (run.vivo || 0) < 90e3;
function estadoVisible(run) {
  const st = (run && run.estado) || 'inactivo';
  return ['corriendo', 'espera'].includes(st) && !vivo(run) ? 'cortado' : st;
}
function aviso(m) {
  $('aviso').textContent = m || '';
  if (m) setTimeout(() => { if ($('aviso').textContent === m) $('aviso').textContent = ''; }, 7000);
}

// la pestaña que corre; si no hay, la de Flow activa de esta ventana; si no, la única de Flow abierta
async function pestana() {
  const { run } = await S.get('run');
  if (run && run.tabId && vivo(run)) {
    try { await chrome.tabs.get(run.tabId); return run.tabId; } catch (e) { /* se cerró */ }
  }
  const [act] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (act && /^https:\/\/flow\.google\.com\//.test(act.url || '')) return act.id;
  const flows = await chrome.tabs.query({ url: 'https://flow.google.com/*' });
  return flows.length === 1 ? flows[0].id : null;
}
async function orden(tipo, extra) {
  const tab = await pestana();
  if (!tab) return aviso('Abrí Flow en esta ventana');
  try {
    const r = await chrome.tabs.sendMessage(tab, { type: 'cmd', tipo, ...(extra || {}) });
    if (!r || !r.ok) aviso((r && r.error) || 'Flow no contestó');
  } catch (e) {
    aviso('Recargá la pestaña de Flow');
  }
}

// ---------------------------------------------------------------- cargar cola.json (+ estado.json opcional)
$('archivo').addEventListener('change', async (ev) => {
  const files = Array.from(ev.target.files || []);
  ev.target.value = '';
  const { run, cola: previa, prog = {} } = await S.get(['run', 'cola', 'prog']);
  if (run && ACTIVOS.includes(run.estado) && vivo(run)) return aviso('Frená antes de cargar otra cola');
  let cola = null;
  let estado = null;
  for (const f of files) {
    try {
      const d = JSON.parse(await f.text());
      if (d && Array.isArray(d.items) && d.tanda) cola = d;
      else if (d && typeof d === 'object' && Object.values(d).some((v) => v && typeof v === 'object' && 'estado' in v)) estado = d;
      else aviso(f.name + ': no es cola ni estado');
    } catch (e) {
      aviso(f.name + ': JSON roto');
    }
  }
  const set = {};
  let base = previa;
  let p = prog;
  if (cola) {
    base = { tanda: cola.tanda, piezas: cola.piezas || {}, items: cola.items.map((i) => Object.fromEntries(CAMPOS.map((c) => [c, i[c] ?? null]))) };
    set.cola = base;
    if (!previa || previa.tanda !== cola.tanda) {
      p = {};
      Object.assign(set, { prog: p, log: [], run: { estado: 'inactivo', msg: '' }, cfg: { ...((await S.get('cfg')).cfg || {}), filtroPieza: '' } });
    }
  }
  if (estado) {
    if (!base) return aviso('Cargá también la cola.json');
    let n = 0;
    for (const [id, e] of Object.entries(estado)) {
      if (!e || typeof e !== 'object') continue;
      const ks = (e.variantes || []).map((v) => /__v(\d+)/.exec(String(v))).filter(Boolean).map((m) => +m[1]);
      const q = { ...(p[id] || {}) };
      q.k0 = Math.max(q.k0 || 0, ...ks, 0);   // las variantes nuevas siguen la numeración (__v4…)
      if (['bajado', 'elegido'].includes(e.estado) && q.estado !== 'hecho') { q.estado = 'en disco'; n++; }
      p[id] = q;
    }
    set.prog = p;
    aviso(n + ' ya en disco');
  }
  await S.set(set);
});

$('pieza').addEventListener('change', async () => {
  const cfg = (await S.get('cfg')).cfg || {};
  cfg.filtroPieza = $('pieza').value;
  await S.set({ cfg });
});
$('principal').onclick = () => orden($('principal').dataset.tipo || 'empezar');
$('frenar').onclick = () => orden('frenar');
$('limpiar').onclick = async () => {
  const { run } = await S.get('run');
  if (run && ACTIVOS.includes(run.estado) && vivo(run)) return aviso('Frená primero');
  if (confirm('¿Borrar el progreso de esta cola?')) await S.set({ prog: {}, log: [], run: { estado: 'inactivo', msg: '' }, opciones: null });
};

// clic en un ítem: pendiente ↔ saltear · parado/error → reiniciar · hecho/en disco → generar de nuevo
async function alternar(it) {
  if (it.tipo === 'imagen_fija') return;
  const { run, prog = {} } = await S.get(['run', 'prog']);
  if (run && run.itemId === it.id && ACTIVOS.includes(run.estado) && vivo(run)) return aviso('Ese ítem está corriendo');
  const p = prog[it.id] || {};
  const est = p.estado || 'pendiente';
  const limpio = { k0: p.k0 || 0 };
  if (est === 'pendiente') prog[it.id] = { ...limpio, estado: 'saltear' };
  else if (est === 'saltear') prog[it.id] = limpio;
  else if (['parado', 'error', 'en curso', 'inválido'].includes(est)) {
    if (!confirm('¿Reiniciar ' + it.id + '? (se reenvía a Flow)')) return;
    prog[it.id] = limpio;
  } else if (!confirm('¿Generar de nuevo ' + it.id + '?')) return;
  else prog[it.id] = limpio;
  await S.set({ prog });
}

// ---------------------------------------------------------------- ritmo
async function guardarRitmo() {
  const cfg = (await S.get('cfg')).cfg || {};
  const n = (id) => parseFloat($(id).value);
  const a = [n('a0'), n('a1')];
  const e = [n('e0'), n('e1')];
  if (a.every(Number.isFinite) && a[0] <= a[1]) cfg.pausaAccion = a; else aviso('Acciones: desde ≤ hasta');
  if (e.every(Number.isFinite) && e[0] <= e[1]) cfg.pausaEnvio = e; else aviso('Envíos: desde ≤ hasta');
  cfg.modeloImagen = $('mi').value.trim();
  cfg.modeloVideo = $('mv').value.trim();
  await S.set({ cfg });
}
['a0', 'a1', 'e0', 'e1', 'mi', 'mv'].forEach((id) => $(id).addEventListener('change', guardarRitmo));

// ---------------------------------------------------------------- pintar
async function pintar() {
  const { cola, prog = {}, run = {}, log = [], cfg = {}, opciones } = await S.get(['cola', 'prog', 'run', 'log', 'cfg', 'opciones']);
  const sel = await selectores();
  const st = estadoVisible(run);
  $('tanda').textContent = cola ? cola.tanda : 'Sin cola';
  $('estado').textContent = ETQ[st] || st;
  $('estado').className = 'chip ' + st;
  $('msg').textContent = st === 'cortado' ? 'La pestaña dejó de responder: Seguir retoma' : run.msg || '';

  const pr = $('principal');
  const [lbl, tipo] = st === 'corriendo' ? ['Pausa', 'pausa'] : ['pausa', 'espera', 'cortado'].includes(st) ? ['Seguir', 'seguir'] : ['Empezar', 'empezar'];
  pr.textContent = lbl;
  pr.dataset.tipo = tipo;

  const sp = $('pieza');
  const piezas = cola ? [...new Set(cola.items.map((i) => i.pieza))].sort() : [];
  if (sp.options.length - 1 !== piezas.length) {
    sp.textContent = '';
    sp.appendChild(new Option('Todas', ''));
    piezas.forEach((p) => sp.appendChild(new Option(p, p)));
  }
  sp.value = cfg.filtroPieza || '';

  const ul = $('lista');
  ul.textContent = '';
  let total = 0;
  let hechos = 0;
  let malos = 0;
  for (const it of cola ? cola.items : []) {
    if (cfg.filtroPieza && it.pieza !== cfg.filtroPieza) continue;
    const p = prog[it.id] || {};
    const est = p.estado || (it.tipo === 'imagen_fija' ? 'salteado' : 'pendiente');
    if (!['salteado', 'saltear'].includes(est)) total++;
    if (['hecho', 'en disco'].includes(est)) hechos++;
    if (['error', 'inválido'].includes(est)) malos++;
    const li = document.createElement('li');
    if (run.itemId === it.id && ACTIVOS.includes(st)) li.className = 'actual';
    li.title = p.error ? it.id + ' — ' + p.error : it.id;
    const a = document.createElement('span');
    a.className = 'id';
    a.textContent = it.id.replace(/^c\d+-/, '');
    const t = document.createElement('span');
    t.className = 'tipo';
    t.textContent = TIPO[it.tipo] || it.tipo;
    a.appendChild(t);
    const b = document.createElement('span');
    b.className = 'est ' + est.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/\s+/g, '-');
    b.textContent = est === 'en curso' && p.fase ? 'en curso · ' + p.fase.replace(/_/g, ' ') : est;
    li.append(a, b);
    li.onclick = () => alternar(it);
    ul.appendChild(li);
  }
  $('cuenta').textContent = cola ? `${hechos}/${total}` + (malos ? ` · ${malos} con error` : '') : '';

  const ec = $('eleccion');
  const bs = $('botones');
  if (opciones && opciones.n > 0) {
    ec.hidden = false;
    if (bs.childElementCount !== opciones.n) {
      bs.textContent = '';
      for (let i = 1; i <= opciones.n; i++) {
        const btn = document.createElement('button');
        btn.textContent = String(i);
        btn.onclick = () => orden('elegir', { n: i });
        bs.appendChild(btn);
      }
    }
  } else {
    ec.hidden = true;
    bs.textContent = '';
  }

  const tm = sel.tiempos || {};
  const setv = (id, v) => { if (document.activeElement !== $(id)) $(id).value = v; };
  const pa = cfg.pausaAccion || tm.pausa_accion_s || [1.2, 3.5];
  const pe = cfg.pausaEnvio || tm.pausa_entre_envios_s || [8, 25];
  setv('a0', pa[0]); setv('a1', pa[1]); setv('e0', pe[0]); setv('e1', pe[1]);
  setv('mi', cfg.modeloImagen || ''); setv('mv', cfg.modeloVideo || '');
  $('mi').placeholder = (sel.ext || {}).modelo_imagen || '';
  $('mv').placeholder = (sel.ext || {}).modelo_video || '';
  $('log').textContent = log.slice(-14).join('\n');
}

let pendiente = null;
chrome.storage.onChanged.addListener(() => { clearTimeout(pendiente); pendiente = setTimeout(pintar, 80); });
setInterval(pintar, 15000);   // para que «cortado» aparezca aunque no cambie nada
pintar();
