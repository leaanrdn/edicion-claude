// ---------------- escenarios del grupo «vista» (0.7.2 H5, coordinador 05-11): la VISTA de Leandro en Flow y la grilla incompleta
// La grilla scrollea (scrActivar del arnés: un contenedor overflow-y:auto, la más nueva arriba, SIN scroll anchoring = el peor caso)
//   (a) h5-saldo-barra: la barra de arriba (el círculo de la cuenta) fuera de la vista → se sube, se lee el saldo SIN pausa y la
//       vista vuelve a la tarjeta que miraba Leandro
//   (b) h5-insignias: las insignias «ID·N» siguen a su tarjeta con el scroll (≤ 2 px de rect.top + 8 en el cuadro siguiente), se
//       esconden fuera de la ventana de la grilla y cuando su tarjeta se va
//   (c) h5-envio-vista: Flow sube la grilla al enviar → la misma primera tarjeta a la vista (por ancla) y UNA línea «↕»
//   (d) h5-leandro-scrollea: Leandro mueve la grilla durante el envío → no se la pisamos
//   h5-grilla-recarga: la grilla de Flow que no trae la última tanda tras recargar → dudoso, nunca un reenvío a ciegas
//   (0.7.2.13 MEDIA 1) h5-grilla-borrada / h5-grilla-borrada-f5 / h5-grilla-u: NO es una grilla incompleta (Leandro borró las
//       tarjetas de A, sin o con un F5 antes; o Flow le cambió el src al video de A) → B sin nada se reenvía UNA vez y sale
//   h5-demora: el ARMADO del envío por tramos (⏱) y la pausa entre envíos contada desde el último clic
//   (0.7.2.13 BAJA 4) h5-saldo-otro-scroller: el círculo de la cuenta adentro de OTRO contenedor que scrollea (ni grilla ni página) →
//       se sube ése, se lee el saldo sin pausa y vuelve a su posición
//   h5-saldo-una-pausa / h5-saldo-una-mano: el saldo NO se puede leer → UNA pausa (o UNA mano, si ni subiendo aparece el círculo) y
//       tras el Seguir manda igual, con UNA línea «sigo SIN leer el saldo»; nunca en bucle
//   (0.7.2.13 BAJA 5) h5-insignias-quietas: un resize sin cambios no reescribe las insignias (0 mutaciones) y el content script
//       huérfano (la extensión recargada) se las lleva

if (/^h5-grilla-/.test(MODO)) { V2J.reenvio_imagen_nada = true; V2J.vistazo_nada_s = 15; }
if (MODO === 'h5-demora') V2J.demora_aviso_s = 0;
// (0.7.2.14 E) h5-demora prueba la opción vieja (H5: la pausa desde el último clic); el default nuevo, m14-pausa-cupo-tarde
if (MODO === 'h5-demora') V2J.pausa_desde_ultimo_clic = true;

const LOG = () => (store.log || []).map((l) => String(l).replace(/^\d\d:\d\d:\d\d /, ''));
const ultimas = (n) => LOG().slice(-(n || 6)).join(' | ').slice(0, 900);
const deItem = (prompt) => items().find((i) => i.prompt_video === prompt || i.prompt_imagen === prompt) || null;
const TENV = {};
function planPorItem(fn) {
  const veces = {};
  FLOW.alEnviar = (g, info) => {
    TENV[g] = Date.now();
    const it = deItem(info.prompt);
    const id = it ? it.id : '?';
    veces[id] = (veces[id] || 0) + 1;
    return fn(it, veces[id], g, info) || null;
  };
}
const mid = (t) => { const i = t && t.querySelector('img'); return i ? i.getAttribute('data-media-id') : (t ? '¿' + (t.__g || '') + '?' : null); };
const movsTx = (desde) => SCR.movs.slice(desde || 0).map((m) => m.de + ':' + m.desde + '→' + m.a).join(' ');
const vistaTx = () => { const p = primeraVisible(); return p ? mid(p.el) + '@' + Math.round(p.off) : '—'; };
const fin = () => ['terminado', 'pausa', 'espera', 'frenado'].includes(estado());
// cada movimiento de la grilla guarda la vista que dejó (en el microtask: moverGrilla ya puso SCR.top)
function vistaPorMov() { const base = SCR.movs.push; SCR.movs.push = function (m) { const r = base.call(this, m); queueMicrotask(() => { m.vista = vistaTx(); }); return r; }; }
async function colaDe(tanda, its, aLaVez) {
  const r = await puente('cargar_cola', { cola: { tanda, piezas: { h5: {} }, items: its.map((x) => ({ pieza: 'h5', carpeta: 'h5', tipo: 'imagen', ...x })) }, reemplazar: true });
  chequeo(r && r.ok, 'cargar_cola: ' + JSON.stringify(r));
  await CF.ajustarCfg(S, { a_la_vez: aLaVez || 1 });
  return its.map((x) => items().find((i) => i.id === x.id));
}
// la 1.ª corrida (A sale, se elige y se baja) y la 2.ª con B en la MISMA tanda (sin reemplazar: A queda hecho con su envío)
async function grillaAB(a) {
  const a0 = a || { id: 'h5-GA', prompt_imagen: P_TE };   // (0.7.2.13) A puede ser un b-roll (imagen + video)
  const [A] = await colaDe('H5G', [a0]);
  FAV.add(A.prompt_imagen);
  await panel('empezar');
  await hasta(() => estado() === 'terminado' && prog(A.id).estado === 'hecho', a ? 150e3 : 90e3, 'A hecho');
  await esperar(1500);
  const its = [a0, { id: 'h5-GB', prompt_imagen: P_PLAZA }].map((x) => ({ pieza: 'h5', carpeta: 'h5', tipo: 'imagen', ...x }));
  const r = await puente('cargar_cola', { cola: { tanda: 'H5G', piezas: { h5: {} }, items: its } });
  chequeo(r && r.ok, 'cargar_cola (2.ª, la misma tanda): ' + JSON.stringify(r));
  const B = items().find((i) => i.id === 'h5-GB');
  FAV.add(B.prompt_imagen);
  chequeo(prog(A.id).estado === 'hecho' && B && !prog(B.id).estado, '(precondición) A hecho y B nuevo: ' + prog(A.id).estado + ' · ' + (B && prog(B.id).estado));
  return { A: items().find((i) => i.id === 'h5-GA'), B };
}
const sacarDe = (A) => { let n = 0; for (const G of GENS.values()) if (G.prompt === A.prompt_imagen) G.tiles.forEach((t) => { if (t.isConnected) { t.remove(); n++; } }); for (const t of [...d.querySelectorAll('#grilla > .tile')]) if (t.__prompt === A.prompt_imagen) { t.remove(); n++; } return n; };
async function grillaFin(A, B, quitadas, porque) {
  await hasta(() => fin() && (prog(B.id).estado === 'dudoso' || estado() === 'terminado'), 120e3, 'B dudoso');
  await esperar(6000);
  chequeo(quitadas() > 0, '(precondición) las tarjetas de A no salieron de la grilla');
  const nB = envDe(B);
  chequeo(nB === 1, 'envíos de B: ' + nB + ' (esperaba 1: con la grilla incompleta NO se reenvía)');
  chequeo(prog(B.id).estado === 'dudoso' && estado() === 'pausa', 'B ' + prog(B.id).estado + ' · ' + estado());
  chequeo(LOG().some((l) => l === '⚠ ' + B.id + ': la grilla vino incompleta (' + porque + '): no concluyo «no salió nada» y no la reenvío'), 'sin «⚠ ' + B.id + ': la grilla vino incompleta (' + porque + ')»: ' + ultimas(6));
  chequeo(LOG().some((l) => l.startsWith('⚠ DUDOSO ' + B.id + ': la grilla de Flow vino incompleta (' + porque + '): no sé si ' + B.id + ' salió. Mirá Flow (si dice «Cargando…», un F5) y tocá Seguir')), 'el DUDOSO no dice «la grilla de Flow vino incompleta…»: ' + ultimas(4));
  return 'B: ' + nB + ' envío · ' + prog(B.id).estado + ' · ' + (LOG().find((l) => /grilla vino incompleta/.test(l)) || '').slice(0, 160);
}
// (0.7.2.13 MEDIA 1) NO es una grilla incompleta: B sin nada → «no salió nada» → el reenvío solo de la imagen, UNA vez, y B sale
async function grillaReenvio(A, B, pre, que) {
  await hasta(() => estado() === 'terminado' || (fin() && prog(B.id).estado === 'dudoso'), 150e3, 'terminado (o el dudoso de antes)');
  await esperar(3000);
  chequeo(pre() > 0, '(precondición) ' + que);
  const inc = LOG().find((l) => /grilla vino incompleta/.test(l));
  chequeo(!inc, 'dijo que la grilla vino incompleta (es lo que tenía que dejar de pasar): ' + (inc || '').slice(0, 200));
  const nB = envDe(B);
  chequeo(nB === 2, 'envíos de B: ' + nB + ' (esperaba 2: el que no mostró nada y UN reenvío)');
  chequeo(LOG().some((l) => new RegExp('^↻ ' + B.id + ': la imagen no apareció en Flow \\(no salió nada').test(l)), 'sin «↻ ' + B.id + ': la imagen no apareció en Flow (no salió nada…»: ' + ultimas(8));
  chequeo(prog(B.id).estado === 'hecho' && estado() === 'terminado', 'B ' + prog(B.id).estado + ' · ' + estado());
  chequeo(prog(A.id).estado === 'hecho', 'A ' + prog(A.id).estado);
  return 'B: ' + nB + ' envíos · ' + prog(B.id).estado + ' · ' + (LOG().find((l) => l.startsWith('↻ ' + B.id)) || '').slice(0, 140);
}
// (0.7.2.13) el src de los videos de la grilla cambia (como la URL firmada nueva que trae un F5): su clave u: cambia; la m: no
const nuevoSrc = () => { let n = 0; for (const v of d.querySelectorAll('#grilla video')) { v.setAttribute('src', String(v.getAttribute('src')).replace(/=s512$/, '-f5=s512')); n++; } return n; };
const P_TE = 'Taza de té humeante sobre una mesa de madera junto a la ventana, luz de la mañana.';
const P_MENTRA = 'Frasco de Mentra sobre una mesa de luz junto a la cama, luz cálida de velador.';
const P_PLAZA = 'Hombre mayor caminando por una plaza al atardecer con palomas alrededor.';
const P_MATE = 'Mujer de 50 años tomando mate en el patio, mañana soleada, gesto tranquilo.';

// (0.7.2.13 BAJA 4) el saldo que no se puede leer: UNA parada (la mano si conMano: la grilla corrida y ni subiéndola aparece el
// círculo; si no, la pausa «Saldo sin leer … frené») y después manda igual. → {frenos: [{tipo, msg}], sigo: [renglones]}
async function saldoUnaVez(conMano) {
  d.querySelector('#barra-cuenta [aria-label="Información de la cuenta"]').style.display = 'none';
  if (conMano) { scrActivar({}); scrollLeandro(500); await esperar(1700); }
  const its = await colaDe('H5S', [{ id: 'h5-S1', prompt_imagen: P_TE }, { id: 'h5-S2', prompt_imagen: P_PLAZA }]);
  its.forEach((x) => FAV.add(x.prompt_imagen));
  await panel('empezar');
  const frenos = [];
  for (let k = 0; k < 5; k++) {
    await hasta(() => ['terminado', 'frenado', 'pausa'].includes(estado()) || run().mano, 150e3, 'terminado o una parada');
    if (estado() === 'terminado' || estado() === 'frenado') break;
    frenos.push({ tipo: run().mano ? 'mano' : estado(), msg: String(run().msg || '') });
    await panel('seguir');
    await hasta(() => estado() !== 'pausa' && estado() !== 'espera' && !run().mano, 30e3, 'que siga tras el Seguir');
  }
  await esperar(1000);
  const sigo = LOG().filter((l) => /sigo SIN leer el saldo/.test(l));
  chequeo(sigo.length === 1, 'la línea «sigo SIN leer el saldo» (esperaba UNA): ' + JSON.stringify(sigo));
  chequeo(ENVIOS.length === 2, 'envíos ' + ENVIOS.length + ' (2)');
  chequeo(estado() === 'terminado' && its.every((x) => prog(x.id).estado === 'hecho'), 'no terminó: ' + estado() + ' · ' + its.map((x) => prog(x.id).estado).join('/') + ' · ' + String(run().msg || '').slice(0, 160));
  return { frenos, sigo, its };
}
const frenosTx = (fs_) => fs_.map((f) => f.tipo + ': ' + f.msg.slice(0, 140)).join(' | ') || 'ninguna';

const E = {
  // (a) la barra de la cuenta fuera de la vista (Leandro bajó la grilla): la extensión sube, lee el saldo sin pausa, devuelve la vista
  async 'h5-saldo-barra'() {
    scrActivar({ barra: true });
    scrollLeandro(500);
    await esperar(1700);
    const antes = vistaTx();
    chequeo(antes === 'f6@0' && d.getElementById('barra-cuenta').style.display === 'none', '(precondición) la vista de Leandro / la barra escondida: ' + antes);
    const [it] = await colaDe('H5A', [{ id: 'h5-A1', prompt_imagen: P_TE }]);
    FAV.add(it.prompt_imagen);
    const i0 = SCR.movs.length;
    await panel('empezar');
    await hasta(fin, 90e3, 'terminado');
    await esperar(3500);
    const c = (store.cuentas || {})['leannnroldan@gmail.com'] || {};
    chequeo(c.saldo === 1000 && LOG().some((l) => /^💳 leannnroldan: 1000 (puntos|créditos)/.test(l)), 'saldo sin leer: ' + JSON.stringify(c).slice(0, 200) + ' · ' + ultimas(4));
    chequeo(!LOG().some((l) => /saldo sin leer/i.test(l)) && !LOG().some((l) => /^Falta tu mano/.test(l)), 'sin leer / la mano: ' + LOG().filter((l) => /saldo sin leer|Falta tu mano/i.test(l)).join(' | '));
    chequeo(estado() === 'terminado' && prog(it.id).estado === 'hecho', 'no terminó: ' + estado() + ' · ' + prog(it.id).estado + ' · ' + String(run().msg || '').slice(0, 160));
    const ms = SCR.movs.slice(i0);
    const k0 = ms.findIndex((m) => m.de === 'ext' && m.a === 0);
    chequeo(k0 >= 0 && ms.slice(k0 + 1).some((m) => m.de === 'ext' && m.a === 500), 'no subió y devolvió la grilla: ' + movsTx(i0));
    chequeo(LOG().some((l) => l === '↕ subí la página para ver «Información de la cuenta» y te devolví la vista'), 'sin la línea «↕ subí la página…»: ' + LOG().filter((l) => /^↕/.test(l)).join(' | '));
    const v = primeraVisible();
    chequeo(v && mid(v.el) === 'f6' && Math.abs(v.off) <= 2, 'la vista no volvió a f6@0: ' + vistaTx());
    return 'saldo ' + c.saldo + ' sin pausa · vista ' + antes + ' → ' + vistaTx() + ' · movs ' + movsTx(i0).slice(0, 160);
  },

  // (0.7.2.13 BAJA 4) el círculo de la cuenta adentro de OTRO contenedor que scrollea (una cabecera con su propio scroll): conBarra
  // sube ése, lee el saldo sin pausa y le devuelve su posición (antes: «saldo sin leer» y la pausa)
  async 'h5-saldo-otro-scroller'() {
    const barra = d.getElementById('barra-cuenta');
    const cab = d.createElement('div');
    cab.id = 'cabecera-scroll';
    barra.parentNode.insertBefore(cab, barra);
    cab.appendChild(barra);
    let top = 120;
    const movs = [];
    Object.defineProperty(cab, 'scrollTop', { configurable: true, get: () => top, set: (x) => { top = Math.max(0, Math.min(300, Math.round(+x || 0))); movs.push(top); barra.style.display = top > 0 ? 'none' : ''; } });
    Object.defineProperty(cab, 'scrollHeight', { configurable: true, get: () => 400 });
    Object.defineProperty(cab, 'clientHeight', { configurable: true, get: () => 100 });
    cab.style.overflowY = 'auto';
    barra.style.display = 'none';   // la cabecera corrida 120 px: el círculo no se ve
    const [it] = await colaDe('H5C', [{ id: 'h5-C1', prompt_imagen: P_TE }]);
    FAV.add(it.prompt_imagen);
    await panel('empezar');
    // (0.7.2.15) no corta en el «Esperan tu elección» de paso (el ❤ de la Flow falsa llega 600 ms después): con 1,5 s de margen
    // a veces la corrida todavía no había terminado (rojo intermitente, también en la 0.7.2.13: 2 de 5)
    await hasta(() => fin() && !/^Esperan tu elección/.test(run().msg || ''), 90e3, 'terminado');
    await esperar(1500);
    const c = (store.cuentas || {})['leannnroldan@gmail.com'] || {};
    chequeo(c.saldo === 1000 && LOG().some((l) => /^💳 leannnroldan: 1000 (puntos|créditos)/.test(l)), 'saldo sin leer: ' + JSON.stringify(c).slice(0, 200) + ' · ' + ultimas(4));
    chequeo(!LOG().some((l) => /saldo sin leer/i.test(l)) && !LOG().some((l) => /^Falta tu mano/.test(l)) && estado() !== 'pausa', 'sin leer / la mano / la pausa: ' + LOG().filter((l) => /saldo sin leer|Falta tu mano/i.test(l)).join(' | ') + ' · ' + estado());
    chequeo(movs.includes(0) && top === 120, 'la cabecera no subió y volvió a 120: ' + movs.join(',') + ' (ahora ' + top + ')');
    chequeo(LOG().some((l) => l === '↕ subí la página para ver «Información de la cuenta» y te devolví la vista'), 'sin la línea «↕ subí la página…»: ' + LOG().filter((l) => /^↕/.test(l)).join(' | '));
    chequeo(estado() === 'terminado' && prog(it.id).estado === 'hecho', 'no terminó: ' + estado() + ' · ' + prog(it.id).estado + ' · ' + String(run().msg || '').slice(0, 160));
    return 'saldo ' + c.saldo + ' sin pausa · cabecera ' + movs.join(',');
  },
  // (0.7.2.13 BAJA 4) el saldo no se puede leer (el círculo no está): UNA pausa clara y tras el Seguir manda igual (antes: la pausa
  // volvía con cada ítem, en bucle)
  async 'h5-saldo-una-pausa'() {
    const { frenos, sigo } = await saldoUnaVez(false);
    chequeo(frenos.length === 1 && frenos[0].tipo === 'pausa' && frenos[0].msg.includes('mando igual, sin leerlo'), 'esperaba UNA pausa «… mando igual, sin leerlo …»: ' + frenosTx(frenos));
    return 'paradas: ' + frenosTx(frenos) + ' · ' + sigo.length + ' «sigo SIN leer» · envíos ' + ENVIOS.length;
  },
  // (0.7.2.13 BAJA 4) la grilla corrida y ni subiéndola aparece el círculo: UNA mano y tras el Seguir manda igual (antes: la mano y
  // después la pausa, y la pausa otra vez con el ítem siguiente)
  async 'h5-saldo-una-mano'() {
    const { frenos, sigo } = await saldoUnaVez(true);
    chequeo(frenos.length === 1 && frenos[0].tipo === 'mano' && /Información de la cuenta/.test(frenos[0].msg), 'esperaba UNA mano «No veo «Información de la cuenta»…»: ' + frenosTx(frenos));
    return 'paradas: ' + frenosTx(frenos) + ' · ' + sigo.length + ' «sigo SIN leer» · envíos ' + ENVIOS.length;
  },
  // (0.7.2.13 BAJA 5) un resize sin cambios no reescribe nada de las insignias (0 mutaciones: escribe sólo lo distinto) y el content
  // script huérfano (la extensión se recargó) se las lleva (antes: quedaban pegadas en Flow hasta el F5)
  async 'h5-insignias-quietas'() {
    scrActivar({});
    const [it] = await colaDe('H5Q', [{ id: 'h5-Q1', prompt_imagen: P_PLAZA }]);   // sin ❤: espera la elección con sus insignias
    await panel('empezar');
    const insig = () => [...d.documentElement.children].filter((e) => e.hasAttribute('data-cola-flow') && /·\d+$/.test(e.textContent));
    await hasta(() => insig().filter((b) => b.style.display === 'block').length >= 3, 90e3, 'las insignias de ' + it.id);
    await esperar(1500);
    let RAF = 0, DIB = 0, MUT = 0;
    W.requestAnimationFrame = (f) => { RAF++; return W.setTimeout(() => { DIB++; f(); }, 16); };
    const det = [];
    const mo = new W.MutationObserver((ms) => { MUT += ms.length; for (const x of ms) if (det.length < 6) det.push(x.type + ':' + (x.attributeName || '') + ':' + String(x.target.textContent || '').slice(0, 12)); });
    for (const b of insig()) mo.observe(b, { attributes: true, childList: true, characterData: true, subtree: true });
    try {
      for (let k = 0; k < 6; k++) { W.dispatchEvent(new W.Event('resize')); await esperar(250); }
      await esperar(300);
    } finally { mo.disconnect(); }
    chequeo(DIB >= 3, '(precondición) el resize no redibujó las insignias: ' + RAF + ' pedidos · ' + DIB + ' dibujos');
    chequeo(MUT === 0, 'las insignias se reescribieron sin cambiar (' + MUT + ' mutaciones): ' + det.join(' · '));
    const n0 = insig().length;
    W.__chromeInst.runtime.id = undefined;   // la extensión se recargó: este content script queda huérfano
    const L = W.__chromeInst.storage.local;
    L.get = L.set = L.remove = () => new Promise(() => {});
    let n1 = n0;
    for (let k = 0; k < 32 && n1; k++) { await esperar(250); n1 = insig().length; }
    delete W.requestAnimationFrame;
    chequeo(n0 >= 3 && n1 === 0, 'huérfano: quedaron ' + n1 + ' de ' + n0 + ' insignias pegadas en Flow');
    return 'resize: ' + DIB + ' dibujos · ' + MUT + ' mutaciones · huérfano: insignias ' + n0 + ' → ' + n1;
  },

  // (b) las insignias siguen a su tarjeta con el scroll (cuadro siguiente), fuera de la ventana de la grilla no se ven y la de una
  // tarjeta que se fue se esconde
  async 'h5-insignias'() {
    scrActivar({});
    const [it] = await colaDe('H5B', [{ id: 'h5-B1', prompt_imagen: P_PLAZA }]);   // sin ❤: espera la elección con sus insignias
    await panel('empezar');
    const insig = () => [...d.documentElement.children].filter((e) => e.hasAttribute('data-cola-flow') && /·\d+$/.test(e.textContent));
    const Gs = () => [...GENS.values()].filter((G) => G.prompt === it.prompt_imagen && G.listo);
    await hasta(() => insig().filter((b) => b.style.display === 'block').length >= 3, 90e3, 'las insignias de h5-B1');
    await esperar(1500);
    const imgs = () => Gs().flatMap((G) => G.tiles).map((t) => t.querySelector('img')).filter(Boolean);
    let malas = 0;
    const det = [];
    const mirar = (que) => {
      const esp = imgs().filter((im) => im.isConnected).map((im) => im.getBoundingClientRect()).filter((r) => r.width > 0 && r.bottom > SCR.y0 && r.top < SCR.y0 + SCR.alto).map((r) => Math.round(r.top + 8)).sort((a, b) => a - b);
      const ven = insig().filter((b) => b.style.display === 'block').map((b) => parseInt(b.style.top, 10)).sort((a, b) => a - b);
      const ok = esp.length === ven.length && esp.every((y, k) => Math.abs(y - ven[k]) <= 2);
      if (!ok) malas++;
      det.push(que + (ok ? ' ok' : ' MAL esperaba [' + esp.join(',') + '] vi [' + ven.join(',') + ']'));
    };
    mirar('quieta');
    for (const y of [40, 150, 75, 260, 0]) {
      scrollLeandro(y);
      await esperar(50);
      mirar('scroll ' + y);
      await esperar(400);
    }
    const t0 = Gs()[0] && Gs()[0].tiles[0];
    if (t0) t0.remove();
    await esperar(50);
    mirar('se fue una tarjeta');
    chequeo(!malas, 'insignias fuera de lugar: ' + det.join(' · '));
    return det.join(' · ');
  },

  // (c) Flow sube la grilla al enviar: la vista vuelve POR ANCLA a la misma primera tarjeta (las nuevas aparecen arriba y corren todo)
  async 'h5-envio-vista'() {
    scrActivar({ subeAlEnviar: true, menuHover: true });
    vistaPorMov();
    scrollLeandro(200);
    await esperar(1700);
    const antes = vistaTx();
    chequeo(antes === 'f3@0', '(precondición) la vista de Leandro: ' + antes);
    const [it] = await colaDe('H5C', [{ id: 'h5-C1', prompt_imagen: P_MENTRA }]);
    FAV.add(it.prompt_imagen);
    planPorItem(() => null);
    const i0 = SCR.movs.length;
    await panel('empezar');
    await hasta(() => ENVIOS.length >= 1, 60e3, 'el envío');
    const g = ENVIOS[0] && ENVIOS[0].g;
    await hasta(() => GENS.get(g) && GENS.get(g).listo, 30e3, 'las tarjetas del envío');
    await esperar(1500);
    await hasta(fin, 90e3, 'terminado');
    await esperar(3500);
    const ms = SCR.movs.slice(i0);
    const kf = ms.findIndex((m) => m.de === 'Flow');
    chequeo(kf >= 0, '(precondición) Flow no subió la grilla: ' + movsTx(i0));
    const dev = ms[kf + 1];   // lo que vino después de la subida de Flow: tiene que ser nuestra devolución (por ancla), enseguida
    const tras = dev ? dev.de + ' ' + ((dev.ms - ms[kf].ms) / 1000).toFixed(1) + ' s → ' + dev.vista : 'nada';
    chequeo(dev && dev.de === 'ext' && dev.vista === 'f3@0' && dev.ms - ms[kf].ms < 3000, 'tras la subida de Flow la vista no volvió a f3@0: ' + tras + ' · ' + movsTx(i0).slice(0, 300));
    chequeo(vistaTx() === 'f3@0', 'al terminar la vista quedó en ' + vistaTx() + ' (esperaba f3@0)');
    const sal = LOG().filter((l) => /^↕ la vista saltó \d+ px en «/.test(l));
    chequeo(sal.length >= 1 && sal.some((l) => /\(Flow\): la devolví a donde estaba$/.test(l)), 'sin la línea «↕ la vista saltó … (Flow)»: ' + LOG().filter((l) => /^↕/.test(l)).join(' | '));
    chequeo(!LOG().some((l) => /inestable/.test(l)), 'grilla inestable: ' + LOG().filter((l) => /inestable/.test(l)).join(' | '));
    chequeo(estado() === 'terminado' && prog(it.id).estado === 'hecho', 'no terminó: ' + estado() + ' · ' + prog(it.id).estado + ' · ' + String(run().msg || '').slice(0, 160));
    return 'vista ' + antes + ' → tras el envío ' + tras + ' → al final ' + vistaTx() + ' · ' + sal.join(' | ').slice(0, 160);
  },

  // (d) Leandro mueve la grilla 0,5 s después del clic (con Flow que la sube y nosotros que la devolvemos): la suya queda
  async 'h5-leandro-scrollea'() {
    scrActivar({ subeAlEnviar: true });
    scrollLeandro(200);
    await esperar(1700);
    const [it] = await colaDe('H5D', [{ id: 'h5-D1', prompt_imagen: P_MATE }]);
    FAV.add(it.prompt_imagen);
    let tL = 0;
    // las tarjetas tardan 1,5 s en aparecer: la rueda de Leandro (a 0,5 s del clic) cae ADENTRO del paso de envío, antes de que
    // termine y devuelva la vista (si cae después, lo cuida la vigía: no prueba la guarda del final del paso)
    planPorItem(() => ({ marcadores: 1500, alClic: () => setTimeout(() => { scrollLeandro(350); tL = SCR.movs.length; NOTAS.push(seg() + ' Leandro mueve la grilla a 350'); }, 500) }));
    const i0 = SCR.movs.length;
    await panel('empezar');
    await hasta(() => tL > 0, 60e3, 'el envío y la rueda de Leandro');
    await esperar(4000);
    const tras = SCR.top;
    const vista = vistaTx();
    await hasta(fin, 90e3, 'terminado');
    await esperar(3500);
    const pisa = SCR.movs.slice(tL).filter((m) => m.de === 'ext' && m.a === 500);
    chequeo(tras === 350 && !pisa.length, 'le pisamos la grilla a Leandro (350): quedó en ' + tras + ' · ' + movsTx(i0));
    chequeo(vistaTx() === vista, 'al terminar la vista quedó en ' + vistaTx() + ' (Leandro la dejó en ' + vista + ')');
    chequeo(estado() === 'terminado' && prog(it.id).estado === 'hecho', 'no terminó: ' + estado() + ' · ' + prog(it.id).estado);
    return 'Leandro → 350: quedó ' + tras + ' (' + vista + ') · al final ' + vistaTx() + ' · movs ' + movsTx(i0).slice(0, 200);
  },

  // (0.7.2.13 MEDIA 1, era h5-grilla-incompleta) A sale y se baja (1.ª corrida); B (2.ª corrida, la misma tanda) no muestra nada y a
  // 1 s del clic Leandro BORRA las tarjetas de A (la más nueva que había al enviar). Sin recargar, la grilla es la que se vio: no
  // vino incompleta → «no salió nada» → B se reenvía UNA vez y sale (antes: DUDOSO y todo frenado)
  async 'h5-grilla-borrada'() {
    const { A, B } = await grillaAB();
    let quitadas = 0;
    planPorItem((x, n) => (x && x.id === B.id && n === 1 ? { sinNada: true, alClic: () => setTimeout(() => { quitadas = sacarDe(A); NOTAS.push(seg() + ' Leandro borra las ' + quitadas + ' tarjetas de A'); }, 1000) } : null));
    await panel('empezar');
    return grillaReenvio(A, B, () => quitadas, 'las tarjetas de A no salieron de la grilla');
  },
  // lo mismo con un F5 ANTES (la grilla nueva SÍ trae las de A y se ven): borrarlas después del clic de B tampoco es grilla incompleta
  async 'h5-grilla-borrada-f5'() {
    const { A, B } = await grillaAB();
    await recargar();
    await esperar(1500);
    let quitadas = 0;
    planPorItem((x, n) => (x && x.id === B.id && n === 1 ? { sinNada: true, alClic: () => setTimeout(() => { quitadas = sacarDe(A); NOTAS.push(seg() + ' Leandro borra las ' + quitadas + ' tarjetas de A'); }, 1000) } : null));
    await panel('empezar');
    return grillaReenvio(A, B, () => quitadas, 'las tarjetas de A no salieron de la grilla');
  },
  // A es un b-roll (su último envío, el video, tiene clave u: = su src). F5 y el src del video cambia (URL firmada nueva): B sin nada
  // → lo último de A con clave m: (su imagen) está → no es grilla incompleta → reenvío UNA vez (antes: «no veo las tarjetas de A»)
  async 'h5-grilla-u'() {
    const { A, B } = await grillaAB({ id: 'h5-GA', tipo: 'video_broll', prompt_imagen: P_TE, prompt_video: 'Static camera. Steam rises slowly from the cup.' });
    chequeo((prog(A.id).g_vid || {}).keys && prog(A.id).g_vid.keys.some((k) => k.startsWith('u:')), '(precondición) el video de A sin clave u:: ' + JSON.stringify((prog(A.id).g_vid || {}).keys));
    await recargar();
    const cambiados = nuevoSrc();
    NOTAS.push(seg() + ' el src de ' + cambiados + ' video(s) cambió (F5)');
    await esperar(1500);
    planPorItem((x, n) => (x && x.id === B.id && n === 1 ? { sinNada: true } : null));
    await panel('empezar');
    return grillaReenvio(A, B, () => cambiados, 'no había videos en la grilla para cambiarles el src');
  },
  // lo mismo TRAS RECARGAR: la pestaña se recarga y la grilla vuelve sin las tarjetas de A (lo último que salió): B sin nada →
  // «no veo las tarjetas de h5-GA, lo último que salió» → dudoso, sin reenvío
  async 'h5-grilla-recarga'() {
    const { A, B } = await grillaAB();
    const quitadas = sacarDe(A);
    await recargar();
    await esperar(1500);
    planPorItem((x) => (x && x.id === B.id ? { sinNada: true } : null));
    await panel('empezar');
    return grillaFin(A, B, () => quitadas, 'no veo las tarjetas de h5-GA, lo último que salió');
  },

  // el ARMADO por tramos: con demora_aviso_s 0 cada envío deja su «⏱»; la pausa entre envíos (6 s) se cuenta desde el último clic.
  // En es el compositor NO muestra el costo (está en los ajustes, como un compositor de imagen sin texto de costo): leerCosto lo
  // busca con el ratón y abriendo los ajustes. Se mide el hueco de «la imagen en «Inicio»» al clic del video del b-roll
  async 'h5-demora'() {
    const ES = !L.nueva;
    if (ES) {   // el texto del costo FUERA de la página mientras los ajustes están cerrados (jsdom no tiene innerText: escondido no alcanza)
      const c = d.getElementById('costo');
      const aj = d.getElementById('aj');
      c.remove();
      const poner = () => { if (!aj.hidden) { if (!c.isConnected) aj.appendChild(c); c.textContent = L.costo(costoAhora()); } else if (c.isConnected) c.remove(); };
      new W.MutationObserver(poner).observe(aj, { attributes: true, attributeFilter: ['hidden'] });
    }
    store.cfg.pausaEnvio = [6, 6];
    const its = await colaDe('H5T', [{ id: 'h5-T1', prompt_imagen: P_MENTRA }, { id: 'h5-T2', prompt_imagen: 'Caja de Mentra abierta sobre la mesa de la cocina, luz de la tarde.' },
      { id: 'h5-T3', tipo: 'video_broll', prompt_imagen: P_TE, prompt_video: 'Static camera. Steam rises slowly from the cup.' }]);
    its.forEach((x) => FAV.add(x.prompt_imagen));
    planPorItem(() => null);
    await panel('empezar');
    await hasta(() => ['terminado', 'pausa', 'frenado'].includes(estado()) || run().mano, 240e3, 'terminado');
    chequeo(estado() === 'terminado' && its.every((x) => prog(x.id).estado === 'hecho'), 'no terminó: ' + estado() + ' · ' + its.map((x) => x.id + ' ' + prog(x.id).estado).join(' · ') + ' · ' + String(run().msg || '').slice(0, 160));
    const arm = [];
    for (const x of its) for (const c of ['g_img', 'g_vid']) { const g = prog(x.id)[c]; if (g && g.clicMs) arm.push({ id: x.id, c, clic: g.clicMs, a: g.armado || null }); }
    arm.sort((p, q) => p.clic - q.clic);
    const pz = (o) => ((o.a && o.a.tramos.find((t) => t.que === 'pausa')) || {}).ms;
    chequeo(arm.length === 4 && arm.every((o) => o.a && o.a.tramos.length), 'sin el armado por tramos: ' + JSON.stringify(arm.map((o) => [o.id, o.c, o.a])).slice(0, 300));
    chequeo(arm.length && pz(arm[0]) >= 5500, 'la pausa del 1.er envío (sin clic anterior) no fue entera: ' + (arm[0] ? pz(arm[0]) : '?'));
    const largas = arm.slice(1).filter((o) => !(pz(o) < 1000));
    chequeo(!largas.length, 'la pausa entre envíos no se contó desde el último clic: ' + largas.map((o) => o.id + ' ' + o.c + ' ' + pz(o) + ' ms').join(' · '));
    const lin = LOG().filter((l) => /^⏱ h5-T\d · (imagen|video): \d+(,\d)? s del armado al clic \(/.test(l));
    chequeo(lin.length === 4, 'líneas ⏱: ' + lin.length + ' (esperaba 4) · ' + lin.join(' | ').slice(0, 300));
    const v = arm.find((o) => o.c === 'g_vid');
    const ini = v && v.a ? v.a.total : null;
    const cst = arm.map((o) => ((o.a && o.a.tramos.find((t) => t.que === 'costo')) || {}).ms);
    return (ES ? 'es (costo en los ajustes)' : '0311') + ' · pausas ' + arm.map((o) => pz(o)).join('/') + ' ms · costo ' + cst.join('/') + ' ms · «Inicio»→clic del video ' + ini + ' ms · ' + (lin[3] || lin[0] || '').slice(0, 140);
  },
};

(async () => {
  let resumen = '';
  try {
    if (!E[MODO]) throw new Error('escenario desconocido: ' + MODO);
    CF = require(EXT + 'comun.js');
    store.cfg = { pausaAccion: [0, 0], pausaEnvio: [0, 0] };
    arrancarSW();
    nuevaInstancia();
    await esperar(400);
    resumen = await E[MODO]();
    chequeo(!NOTAS.some((x) => /NO REAL/.test(x)), 'clic no real');
  } catch (e) {
    FALLAS.push('EXCEPCIÓN ' + (e && e.stack));
  }
  if (FALLAS.length) {
    console.log('LOG\n  ' + (store.log || []).slice(-30).join('\n  '));
    console.log('NOTAS ' + NOTAS.join(' | ').slice(0, 1200));
    console.log('MOVS ' + movsTx(0).slice(0, 1200));
  }
  console.log(`VEREDICTO ${MODO} ${FALLAS.length ? 'FALLA' : 'OK'} · ${resumen || ''}` + (FALLAS.length ? '\n  - ' + [...new Set(FALLAS)].slice(0, 10).join('\n  - ') : ''));
  process.exit(0);
})();
