// Cola Flow v2 — MIRAR (0.6.0, v2l): `puente_flow.py mirar` → la pestaña de Flow en TEXTO compacto (≤ 60 renglones): la
// forma BARATA de que Claude mire Flow (texto, no imagen). Sólo LEE: ningún clic, ningún cambio. Usa los MISMOS lectores
// que la cola (window.ColaFlowLeer, de content.js): tarjetas, avisos, desafío, costo. Nunca devuelve query strings ni
// URLs de medios (flow-content.google, blob:, data:). Todo vive dentro de esta IIFE (el mundo aislado es compartido
// con comun.js y content.js: ningún nombre de nivel superior).
(() => {
  'use strict';
  if (window.__colaFlowMirar) return;
  window.__colaFlowMirar = true;

  const MAX = 60;           // renglones de la respuesta
  const MAX_TARJETAS = 30;  // tarjetas listadas (el resto, sólo en la cuenta)
  const huerfano = () => { try { return !(chrome.runtime && chrome.runtime.id); } catch (e) { return true; } };
  const qsa = (sel, root) => { try { return Array.from((root || document).querySelectorAll(sel)); } catch (e) { return []; } };
  // URL de Flow → sólo origen + ruta; cualquier otra (medios firmados de flow-content.google, blob:, data:) → «[medio]»
  const URL_RX = /\b(?:https?:\/\/|blob:|data:)[^\s"'«»<>()]+/gi;
  const sinUrls = (s) => String(s == null ? '' : s).replace(URL_RX, (u) => {
    const m = /^https:\/\/flow\.google\.com(\/[^?#\s]*)?/i.exec(u);
    return m ? 'flow.google.com' + (m[1] || '/') : '[medio]';
  });
  const limpio = (s, n) => {
    const t = sinUrls(s).replace(/\s+/g, ' ').trim();
    return t.length > (n || 200) ? t.slice(0, (n || 200) - 1) + '…' : t;
  };
  const ruta = () => location.origin + location.pathname;

  function tipoDe(o, dueño) {
    if (o.clase === 'imagen' || o.clase === 'video') return o.clase;
    if (dueño) return dueño.split(':').pop();
    return o.root && o.root.querySelector && o.root.querySelector('video, flow-video-tile') ? 'video' : '?';
  }
  function estadoDe(L, o) {
    const t = L.textoSuelto(o.root) || L.txt(o.root);
    if (o.clase === 'curso') {
      const p = /(\d{1,3})\s?%/.exec(t);
      return p ? 'generando ' + p[1] + ' %' : /en cola/i.test(t) ? 'en cola' : 'generando';
    }
    if (o.clase === 'error') return 'error «' + limpio(t, 160) + '»';
    let fav = false;
    try { fav = L.esFavorito(o); } catch (e) { /* sin selector */ }
    return 'lista' + (fav ? ' ❤' : '');
  }
  function promptDe(L, o, dueño, items) {
    if (dueño) {
      const [id, tipo] = dueño.split(':');
      const it = items.find((x) => x.id === id);
      const p = it && (tipo === 'imagen' ? it.prompt_imagen : it.prompt_video);
      if (p) return limpio(p, 40);
    }
    const t = L.tituloTarjeta(o.root) || (o.clase === 'imagen' || o.clase === 'video' ? L.textoSuelto(o.root) : '');
    return limpio(t, 40);
  }

  // lo LIVIANO que mira control.js antes de una acción que ACTÚA (F5, enfocar): desafío visible y costo en pantalla
  function señales(L) {
    const s = L.señalAviso ? L.señalAviso() : L.señalCuenta();
    const cs = L.costos();
    return {
      desafio: !!(s && !s.limite), motivo: s && !s.limite ? limpio(s.motivo, 160) : null, desafio_texto: s && !s.limite ? limpio(s.texto, 200) : null,
      limite: s && s.limite ? limpio(s.texto, 200) : null,
      costo: cs.length ? Math.max(...cs) : null,
      unidad: cs.length && L.unidadCosto ? L.unidadCosto() : 'puntos',   // (0.7.0) la palabra de Flow: puntos (es) / créditos (es-419)
      // (0.7.1 ronda 2, §12.3) la opción que la cola eligió para el ítem que arma ({id, costo}); sólo la usa control.js (traba)
      elegida: L.elegida ? L.elegida() : null,
    };
  }

  async function mirar(L, id) {
    const out = [];
    const SEL = L.sel();
    const vis = L.vis;
    out.push('Flow · pestaña ' + (id == null ? '?' : id) + ' · ' + limpio(ruta(), 120) + ' · «' + limpio(document.title, 60) + '»'
      + (L.corriendo() ? ' · la cola CORRE acá' : ''));
    // compositor: modelo (si se ve sin abrir nada), costo, caja del prompt
    const mb = qsa(SEL.sel.modelo.css).find(vis);
    const aj = L.botonAjustes ? L.botonAjustes() : qsa(SEL.sel.ajustes.css).find(vis);   // (0.7.0) original o sustituto (es-419)
    const caja = qsa(SEL.sel.prompt.css).find(vis);
    const sn = señales(L);
    out.push('Compositor: modelo ' + (mb ? '«' + limpio(L.txt(mb), 60) + '»' : '(no se ve sin abrir los ajustes)')
      + (aj ? ' · ajustes «' + limpio(L.txt(aj), 60) + '»' : '')
      + ' · costo ' + (sn.costo == null ? 'SIN TEXTO de costo' : sn.costo + ' ' + sn.unidad + (sn.costo !== 0 ? ' ⚠ ≠ 0' : ''))
      + ' · caja ' + (caja ? (L.txt(caja) ? '«' + limpio(L.txt(caja), 40) + '»' : 'vacía') : '(no se ve)'));
    out.push('Desafío: ' + (sn.desafio ? 'SÍ — ' + sn.motivo + (sn.desafio_texto ? ' · «' + sn.desafio_texto + '»' : '') + ' (nada que ACTÚE pasa; lo mira Leandro)' : 'no'));
    if (sn.limite) out.push('Límite de Flow (espera, no es desafío): «' + sn.limite + '»');
    // avisos a la vista (toasts, banners, diálogos), TEXTUALES; no la grilla ni un «NN %»
    const ts = L.tiles();
    const raices = ts.map((t) => t.root);
    const avisos = [];
    for (const a of L.textosAviso(true)) {
      if (raices.some((R) => a.el.contains(R) || R.contains(a.el)) || /^\s*\d{1,3}\s?%\s*$/.test(a.crudo)) continue;
      const t = limpio(a.crudo, 200);
      if (t && !avisos.includes(t)) avisos.push(t);
    }
    out.push('Avisos: ' + (avisos.length ? avisos.length : 'ninguno'));
    for (const a of avisos.slice(0, 8)) out.push('  «' + a + '»');
    if (avisos.length > 8) out.push('  … y ' + (avisos.length - 8) + ' más');
    // tarjetas: primero lo que genera y los errores, después las nuestras, después el resto (en el orden de la grilla)
    let items = [];
    try { items = ((await chrome.storage.local.get('cola')).cola || {}).items || []; } catch (e) { /* huérfano */ }
    const filas = ts.map((o, i) => {
      const dueño = L.dueñoDe(o.root);
      return { o, i, dueño, pri: o.clase === 'curso' ? 0 : o.clase === 'error' ? 1 : dueño ? 2 : 3 };
    });
    const n = { curso: 0, error: 0, lista: 0, fav: 0 };
    for (const f of filas) {
      if (f.o.clase === 'curso') n.curso++;
      else if (f.o.clase === 'error') n.error++;
      else { n.lista++; try { if (L.esFavorito(f.o)) n.fav++; } catch (e) { /* nada */ } }
    }
    const lugar = MAX - out.length - 2;
    // (v2n) en el orden de la GRILLA (posición en la página): tiles() da primero las imágenes y después los videos, y
    // con muchas imágenes un video quedaba fuera de las 30
    const antes = (x, y) => (x === y ? 0 : x.compareDocumentPosition(y) & Node.DOCUMENT_POSITION_FOLLOWING ? -1 : 1);
    const muestro = filas.slice().sort((a, b) => a.pri - b.pri || antes(a.o.root, b.o.root) || a.i - b.i).slice(0, Math.max(0, Math.min(MAX_TARJETAS, lugar)));
    out.push(`Tarjetas: ${filas.length} (${n.curso} generando · ${n.lista} listas · ${n.error} con error · ${n.fav} ❤)` + (muestro.length < filas.length ? ` — muestro ${muestro.length}` : ''));
    muestro.forEach((f, k) => {
      const id2 = f.dueño ? f.dueño.split(':')[0] : '';
      out.push(`  ${String(k + 1).padStart(2)} ${tipoDe(f.o, f.dueño).padEnd(6)} ${estadoDe(L, f.o)}` + (id2 ? ' · ' + limpio(id2, 34) : '') + ' · «' + promptDe(L, f.o, f.dueño, items) + '»');
    });
    return out.slice(0, MAX);
  }

  chrome.runtime.onMessage.addListener((msg, sender, responder) => {
    if (!msg || msg.type !== 'cf_mirar' || huerfano()) return false;
    const L = window.ColaFlowLeer;
    if (!L || !L.listo()) { responder({ ok: false, error: 'Cola Flow todavía no cargó en esta pestaña (recargala: F5)' }); return false; }
    const que = msg.que || 'mirar';
    if (que === 'medidas') { responder({ ok: true, dpr: window.devicePixelRatio || 1, vw: window.innerWidth, vh: window.innerHeight }); return false; }
    if (que === 'señales') {
      try { responder({ ok: true, ...señales(L) }); } catch (e) { responder({ ok: false, error: 'no pude leer la página: ' + String((e && e.message) || e) }); }
      return false;
    }
    if (que !== 'mirar') { responder({ ok: false, error: 'mirar: pedido desconocido' }); return false; }
    mirar(L, msg.pestana).then((r) => responder({ ok: true, texto: r.join('\n'), renglones: r.length, ...señales(L) }),
      (e) => responder({ ok: false, error: 'no pude leer la página: ' + String((e && e.message) || e) }));
    return true;
  });
})();
