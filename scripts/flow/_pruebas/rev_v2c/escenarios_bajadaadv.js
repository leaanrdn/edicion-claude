
// ---------------- escenarios del VERIFICADOR ADVERSARIAL del grupo «bajada» (26-10, H1 + H7). Prefijo «bajadaadv-».
// Se concatena con arnes_v2c.js (maqueta_bajadaadv.js). Todo con los ganchos del arnés (FLOW.demoraBajada, FLOW.alCalidad,
// FLOW.alEnviar → {dura}, FLOW.alMenu) y parches locales a la página falsa; el código de la extensión NO se toca.
const apagarVigia = () => { W.MutationObserver = class { observe() {} disconnect() {} takeRecords() { return []; } }; };
function resumenBajadas() {   // qué archivo salió con qué nombre y DE QUÉ ítem es en verdad (verdad.prompt → ítem)
  const porV = new Map(items().map((i) => [i.prompt_video, i.id]));
  return BAJADO.map((b) => b.final.split('/').pop() + '←' + ((b.verdad && porV.get(b.verdad.prompt)) || '?').slice(0, 6)).join(' ');
}
function limpioAdv(esperados) {   // misma vara que limpio() del arreglador
  const claves = BAJADO.map((b) => (b.verdad || {}).clave);
  const rep = claves.filter((k, i) => k && claves.indexOf(k) !== i);
  chequeo(!rep.length, 'la MISMA tarjeta se bajó 2 veces: ' + rep.join(','));
  const sinNombre = BAJADO.filter((b) => !/__v\d+\.\w+$/.test(b.final));
  chequeo(!sinNombre.length, 'archivo SIN el nombre de la cola: ' + sinNombre.map((b) => b.final).join(','));
  chequeo(BAJADO.length === esperados, 'archivos ' + BAJADO.length + ' (esperaba ' + esperados + ')');
  verdadOk();
  return resumenBajadas();
}
// U1 (el 1.º de la lista) tarda en generarse; U2 termina antes y es el 1.º que se baja. Tras pulsar la calidad de U2 (1.ª descarga)
// Leandro toca Frenar; mientras está frenado U1 termina; Empezar enseguida.
async function cruceBase(demoraU2, que, extra) {
  await cargar({ ugc: 2, aLaVez: 2 });
  FLOW.alEnviar = (g) => (g === 1 ? { dura: 16000 } : { dura: 9000 });
  FLOW.demoraBajada = (k) => (k === 1 ? demoraU2 : 120);
  let fr = null;
  FLOW.alCalidad = (k) => { if (k === 1) setTimeout(() => { fr = panel('frenar'); }, 200); };
  await panel('empezar');
  await hasta(() => fr, 90e3, que + ': Frenar tras pulsar la calidad de U2');
  await hasta(() => estado() === 'frenado', 15e3, que + ': frenado');
  const U = items();
  chequeo(prog(U[1].id).g_vid && prog(U[1].id).g_vid.completo, que + ': U2 no estaba completo al frenar (' + JSON.stringify((prog(U[1].id).g_vid || {}).completo) + ')');
  chequeo(!(prog(U[0].id).g_vid || {}).completo, que + ': U1 ya estaba completo al frenar (el escenario no cruza el orden)');
  NOTAS.push(seg() + ' frenado; nombres ' + JSON.stringify((store.nombres || []).map((n) => n.name.split('/').pop() + (n.dlId == null ? ' (pend)' : ' (dl)'))));
  await hasta(() => GENS.get(1) && GENS.get(1).listo, 60e3, que + ': U1 listo en Flow (la extensión está frenada)');
  if (extra) await extra();
  const t0 = Date.now();
  const r = await panel('empezar');
  chequeo(r && r.ok, que + ': empezar: ' + JSON.stringify(r));
  return t0;
}
const E = {
  // A (H1, orden): la descarga de U2 pedida antes de frenar tarda en arrancar (14 s). Al Empezar el plan baja primero U1 (1.º de la lista, ya completo):
  // su descarga arranca ANTES que la de U2 y Chrome (cola FIFO de nombres del SW) le pone el nombre PENDIENTE más viejo = el de U2 → archivos cruzados.
  async 'bajadaadv-cruce-pendiente'() {
    await cruceBase(14000, 'cruce');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    return limpioAdv(6);
  },
  async 'bajadaadv-cruce-3s'() {
    await cruceBase(3000, 'cruce3');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    return limpioAdv(6);
  },
  async 'bajadaadv-cruce-6s'() {
    await cruceBase(6000, 'cruce6');
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    return limpioAdv(6);
  },
  // mismo cruce pero el freno es de CUENTA (aviso tras pulsar la calidad de U2; la descarga tarda 6 s); Leandro lo cierra y toca Seguir enseguida
  async 'bajadaadv-cruce-cuenta'() {
    await cargar({ ugc: 2, aLaVez: 2 });
    FLOW.alEnviar = (g) => (g === 1 ? { dura: 16000 } : { dura: 9000 });
    FLOW.demoraBajada = (k) => (k === 1 ? 6000 : 120);
    let a = null;
    FLOW.alCalidad = (k) => { if (k === 1) setTimeout(() => { a = aviso('status', 'Detectamos actividad inusual en tu cuenta. Verifica que eres tú.'); }, 200); };
    await panel('empezar');
    await hasta(() => a, 90e3, 'aviso puesto');
    await hasta(() => estado() === 'frenado' && store.frenoCuenta, 15e3, 'freno de cuenta');
    await hasta(() => GENS.get(1) && GENS.get(1).listo, 60e3, 'U1 listo en Flow');
    NOTAS.push(seg() + ' menú visible en el freno: ' + d.querySelectorAll('[role=menuitem]').length);
    a.el.remove();
    const r = await panel('seguir');
    chequeo(r && r.ok, 'seguir: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    return limpioAdv(6);
  },
  // B (H1, orden): igual pero la descarga de U2 NUNCA arranca (clic de calidad perdido / Flow la rechazó). El nombre conservado queda 5 min en el SW
  // y se lo queda la descarga de OTRO ítem. (En la BASE el nombre se olvida al frenar: no hay cruce.)
  async 'bajadaadv-cruce-muerto'() {
    SELJ.ext.timeout_descarga_s = 25;
    await recargar();
    await cruceBase(900e3, 'muerto');
    await hasta(() => estado() === 'terminado' || estado() === 'frenado', 150e3, 'terminado');
    const U = items();
    chequeo(prog(U[0].id).estado === 'hecho', 'U1 no quedó hecho: ' + prog(U[0].id).estado + ' · ' + String(prog(U[0].id).error || '').slice(0, 100));
    chequeo(prog(U[1].id).estado === 'hecho', 'U2 no quedó hecho: ' + prog(U[1].id).estado + ' · ' + String(prog(U[1].id).error || '').slice(0, 100));
    return limpioAdv(6);
  },
  // C (H7, hueco 120-400 ms): vigía APAGADO (misma técnica que los escenarios de texto del arreglador). El diálogo de cuenta aparece con el menú de la tarjeta
  // abierto y el paso falla por OTRA causa («Descargar» no está) → el finally manda Escape con `alarma` todavía null (escape() sólo mira `alarma`, no la página
  // como cuentaYa() en los textos y pulsar() en los clics) → cierra el diálogo y el freno de cuenta nunca se anota.
  async 'bajadaadv-escape-hueco'() {
    apagarVigia();
    await recargar();
    await cargar({ ugc: 2, aLaVez: 1 });
    let a = null;
    let n0 = 0;
    FLOW.alMenu = (t, k) => {
      if (k !== 1) return;
      n0 = TECLAS.length;
      a = aviso('dialog', '', { attrs: { 'aria-modal': 'true' }, html: '<h2>Verifica que eres tú</h2><p>Detectamos actividad inusual en tu cuenta.</p>' });
    };
    // el menú de la tarjeta (el 1.º es el de «Añadir a la petición» de la imagen del sujeto) sale SIN ese ítem visible y con otro ítem a la vista:
    // porMenu() no lo encuentra (5 s) y hace escape() directo, sin ningún pulsar() de por medio
    const proto = Object.getOwnPropertyDescriptor(W.Element.prototype, 'innerHTML');
    Object.defineProperty($('#mt'), 'innerHTML', { configurable: true, get() { return proto.get.call(this); },
      set(v) { proto.set.call(this, String(v).replace('id="an">', 'id="an" hidden>') + '<div role="menuitem">Compartir</div>'); } });
    d.addEventListener('keydown', (e) => { if (e.key === 'Escape' && a && a.el.isConnected) { a.el.remove(); NOTAS.push(seg() + ' Escape CERRÓ el diálogo de cuenta'); } });
    await panel('empezar');
    await hasta(() => a, 40e3, 'aviso puesto');
    if (!a) return '';
    await hasta(() => TECLAS.length > n0 || store.frenoCuenta || (store.log || []).some((l) => /✗/.test(l)), 30e3, 'el paso falla (sin «Descargar»)');
    await esperar(1500);
    chequeo(TECLAS.length === n0, (TECLAS.length - n0) + ' tecla(s) de la extensión con el diálogo de cuenta a la vista: ' + TECLAS.slice(n0).map((x) => x.key + '@' + x.t).join(','));
    chequeo(a.el.isConnected, 'la extensión CERRÓ el diálogo de cuenta (Escape) con el aviso ya a la vista');
    return 'LOG ' + (store.log || []).slice(-5).join(' | ').slice(0, 700) + ' · teclas ' + (TECLAS.length - n0) + ' · diálogo ' + (a.el.isConnected ? 'sigue' : 'CERRADO') + ' · frenoCuenta ' + !!store.frenoCuenta;
  },
  // control: la MISMA secuencia pero con el orden de la lista sin cruzar (U1 termina primero y es el que se baja y se frena)
  async 'bajadaadv-control-orden'() {
    await cargar({ ugc: 2, aLaVez: 2 });
    FLOW.alEnviar = (g) => (g === 1 ? { dura: 9000 } : { dura: 16000 });
    FLOW.demoraBajada = (k) => (k === 1 ? 14000 : 120);
    let fr = null;
    FLOW.alCalidad = (k) => { if (k === 1) setTimeout(() => { fr = panel('frenar'); }, 200); };
    await panel('empezar');
    await hasta(() => fr, 90e3, 'Frenar tras pulsar la calidad de U1');
    await hasta(() => estado() === 'frenado', 15e3, 'frenado');
    await hasta(() => GENS.get(2) && GENS.get(2).listo, 60e3, 'U2 listo en Flow');
    const r = await panel('empezar');
    chequeo(r && r.ok, 'empezar: ' + JSON.stringify(r));
    await hasta(() => estado() === 'terminado', 150e3, 'terminado');
    return limpioAdv(6);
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
    console.log('LOG\n  ' + (store.log || []).slice(-40).join('\n  '));
    console.log('NOTAS ' + NOTAS.join(' | ').slice(0, 1800));
  }
  console.log(`VEREDICTO ${MODO} ${FALLAS.length ? 'FALLA' : 'OK'} · ${resumen || ''}` + (FALLAS.length ? '\n  - ' + [...new Set(FALLAS)].slice(0, 12).join('\n  - ') : ''));
  process.exit(0);
})();
