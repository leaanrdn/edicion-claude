// muestras_panel.js (26-10) — CAPTURAS del panel de Cola Flow v2 para que Leandro lo vea, sin la extensión y sin Flow.
// Chrome headless de puppeteer (el de ~/.cache/puppeteer, NUNCA el perfil de Leandro: userDataDir temporal) abre SÓLO
// file:// (panel_muestra.html = el panel REAL + chrome.* y estado FALSOS de panel_falso.js); todo pedido que no sea
// file:/data: se corta. Ancho ≈ side panel (400 px), página entera, deviceScaleFactor 2.
//   node scripts/flow/_pruebas/muestras_panel.js            → Downloads/MUESTRA-COLA-FLOW-<n>-<estado>.png + -TODAS.png
//   (COLA_FLOW_TMP=<carpeta> = dónde va el perfil temporal · COLA_FLOW_SALIDA=<carpeta> = dónde van las PNG)
// Verifica SIN mirarlas: el cartel que corresponde a cada estado (DOM), tamaño de archivo, ancho y varianza de píxeles.
'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const zlib = require('zlib');
const { pathToFileURL } = require('url');
const puppeteer = require('C:/Users/user/Downloads/EdicionClaude/hyperframes/node_modules/.bun/puppeteer@24.43.1+1fb4c65d43e298b9/node_modules/puppeteer');

const SALIDA = process.env.COLA_FLOW_SALIDA || path.resolve(__dirname, '..', '..', '..', '..');   // …/Downloads
const ENVOLTORIO = pathToFileURL(path.join(__dirname, 'panel_muestra.html')).href;
const ANCHO = 400;
const ESCALA = 2;
// estado → [n, nombre del archivo, rótulo de la hoja, cartel esperado: null | 'rojo' | 'ambar']
const MUESTRAS = [
  ['broll', 1, 'broll-corriendo', '1 · B-ROLL corriendo (3 a la vez)', null],
  ['ugc', 2, 'ugc-ia', '2 · UGC IA', null],
  ['freno', 3, 'freno-de-cuenta', '3 · Freno de cuenta', 'rojo'],
  ['pausa3', 4, 'pausa-3-de-5', '4 · Pausa: 3 rechazos de 5', 'ambar'],
  ['dudoso', 5, 'dudoso', '5 · Dudoso esperando a Leandro', 'ambar'],
  ['terminado', 6, 'terminado', '6 · Terminado con resumen', null],
  ['multicuenta', 7, 'multicuenta-corriendo', '7 · 0.7.1: corriendo en una cuenta', null],
  ['rota', 8, 'rota-de-cuenta', '8 · 0.7.1: cambia de cuenta por saldo', null],
  ['duracion', 9, 'pausa-duracion', '9 · 0.7.1: pausa «sin duración»', null],
  ['fuera', 10, 'fuera-de-flow', '10 · 0.7.1: quedó fuera de Flow', 'ambar'],
  // (0.7.2 T1, BRIEF §2.13 / §2.11) el cartel con título corto + texto de Flow + motivo largo, y la fila con el %
  ['duracion072', 11, 'pausa-duracion-072', '11 · 0.7.2: «⏸ Sin duración» con cartel', 'ambar'],
  ['fuera072', 12, 'fuera-de-flow-072', '12 · 0.7.2: «⏸ Fuera de Flow» con cartel', 'ambar'],
  ['pausa3c', 13, 'pausa-3-de-5-072', '13 · 0.7.2: «⏸ 3 rechazos de 5» + texto de Flow', 'ambar'],
  ['pedida', 14, 'pausa-pedida-072', '14 · 0.7.2: pausa pedida (sin cartel)', null],
  ['rara', 15, 'error-que-no-conozco-072', '15 · 0.7.2: «⏸ Error de Flow que no conozco»', 'ambar'],
  ['bloqueo', 16, 'bloqueo-inusual-072', '16 · 0.7.2: bloqueo por actividad inusual (T3)', 'ambar'],
  ['fila072', 17, 'filas-con-pct-072', '17 · 0.7.2: filas con «NN %», en cola, reintento y % quieto', null],
  ['enlimite072', 18, 'cuenta-en-limite-072', '18 · 0.7.2: una cuenta «en límite» de los videos (T3)', null],
];
const esperar = (ms) => new Promise((r) => setTimeout(r, ms));

// PNG → píxeles con zlib (8 bits, RGB o RGBA, sin entrelazar: lo que saca Chrome), para medir SIN mirar
function decodificarPng(buf) {
  if (buf.readUInt32BE(0) !== 0x89504e47) throw new Error('no es PNG');
  let p = 8; let ancho = 0; let alto = 0; let prof = 0; let tipo = 0;
  const idat = [];
  while (p < buf.length) {
    const len = buf.readUInt32BE(p);
    const t = buf.toString('ascii', p + 4, p + 8);
    const d = buf.subarray(p + 8, p + 8 + len);
    if (t === 'IHDR') { ancho = d.readUInt32BE(0); alto = d.readUInt32BE(4); prof = d[8]; tipo = d[9]; if (d[12]) throw new Error('PNG entrelazado'); }
    else if (t === 'IDAT') idat.push(d);
    else if (t === 'IEND') break;
    p += 12 + len;
  }
  if (prof !== 8 || ![2, 6].includes(tipo)) throw new Error(`PNG de ${prof} bits, tipo ${tipo}: no soportado`);
  const bpp = tipo === 6 ? 4 : 3;
  const crudo = zlib.inflateSync(Buffer.concat(idat));
  const fila = ancho * bpp;
  const px = Buffer.alloc(fila * alto);
  for (let y = 0; y < alto; y++) {
    const f = crudo[y * (fila + 1)];
    const src = crudo.subarray(y * (fila + 1) + 1, (y + 1) * (fila + 1));
    const out = px.subarray(y * fila, (y + 1) * fila);
    const ant = y ? px.subarray((y - 1) * fila, y * fila) : null;
    for (let x = 0; x < fila; x++) {
      const a = x >= bpp ? out[x - bpp] : 0;
      const b = ant ? ant[x] : 0;
      const c = ant && x >= bpp ? ant[x - bpp] : 0;
      let v = src[x];
      if (f === 1) v += a;
      else if (f === 2) v += b;
      else if (f === 3) v += (a + b) >> 1;
      else if (f === 4) { const pa = Math.abs(b - c); const pb = Math.abs(a - c); const pc = Math.abs(a + b - 2 * c); v += pa <= pb && pa <= pc ? a : pb <= pc ? b : c; }
      out[x] = v & 255;
    }
  }
  return { ancho, alto, bpp, px };
}
// desvío de luminancia y % de píxeles distintos del fondo (el color de la esquina): una PNG en blanco da ~0
function medir(png) {
  const { ancho, alto, bpp, px } = decodificarPng(png);
  let n = 0; let s = 0; let s2 = 0; let distintos = 0;
  const [r0, g0, b0] = [px[0], px[1], px[2]];
  for (let i = 0; i < px.length; i += bpp * 4) {   // 1 de cada 4 píxeles alcanza
    const y = 0.2126 * px[i] + 0.7152 * px[i + 1] + 0.0722 * px[i + 2];
    n++; s += y; s2 += y * y;
    if (Math.abs(px[i] - r0) + Math.abs(px[i + 1] - g0) + Math.abs(px[i + 2] - b0) > 30) distintos++;
  }
  const media = s / n;
  return { ancho, alto, desvio: Math.sqrt(Math.max(0, s2 / n - media * media)), pctDistinto: (100 * distintos) / n };
}

(async () => {
  const tmp = fs.mkdtempSync(path.join(process.env.COLA_FLOW_TMP || os.tmpdir(), 'colaflow-muestras-'));
  const fallas = [];
  const bloqueados = [];
  let browser;
  try {
    browser = await puppeteer.launch({
      headless: true, userDataDir: path.join(tmp, 'perfil'),
      args: ['--allow-file-access-from-files', '--no-first-run', '--no-default-browser-check', '--disable-extensions', '--disable-sync', '--mute-audio'],
    });
    const page = await browser.newPage();
    await page.setViewport({ width: ANCHO, height: 240, deviceScaleFactor: ESCALA });   // bajo: fullPage = el alto del contenido
    await page.emulateMediaFeatures([{ name: 'prefers-color-scheme', value: 'light' }]);
    await page.setRequestInterception(true);
    page.on('request', (r) => {
      const u = r.url();
      if (/^(file|data):/i.test(u)) return r.continue();
      bloqueados.push(u);
      return r.abort();
    });
    const errores = [];
    page.on('pageerror', (e) => errores.push(String(e && e.message || e)));
    const hechas = [];
    for (const [estado, n, archivo, rotulo, cartel] of MUESTRAS) {
      await page.goto(ENVOLTORIO + '?m=' + n + '#' + estado, { waitUntil: 'load' });   // ?m= fuerza carga nueva (sólo el #hash no recarga)
      await page.waitForFunction(() => window.ColaFlow && document.getElementById('estado') && document.getElementById('estado').textContent.length > 0, { timeout: 10000 });
      await esperar(400);   // pintar() + tipografías
      if (n >= 7) await page.evaluate(() => { const r = document.getElementById('registro'); if (r) r.open = true; });   // (0.7.1) el registro a la vista
      await esperar(150);
      const dom = await page.evaluate(() => {
        const c = document.getElementById('cartel');
        return {
          cartel: c.hidden ? null : c.classList.contains('rojo') ? 'rojo' : c.classList.contains('ambar') ? 'ambar' : '?',
          textoCartel: c.hidden ? '' : c.textContent.replace(/\s+/g, ' ').trim(), filas: document.querySelectorAll('#lista li').length,
          estado: document.getElementById('estado').textContent, falso: window.__PANEL_FALSO && window.__PANEL_FALSO.nombre,
          claude: (() => { const b = document.getElementById('claudeElige'); const r = b && b.getBoundingClientRect(); return b && r.width > 20 && r.height > 10 ? b.textContent : null; })(),
        };
      });
      if (dom.claude !== 'Claude elige: no') fallas.push(`${estado}: el botón «Claude elige» no se ve apagado (${dom.claude})`);
      if (dom.falso !== estado) fallas.push(`${estado}: el envoltorio cargó «${dom.falso}»`);
      if (dom.cartel !== cartel) fallas.push(`${estado}: cartel ${dom.cartel} (esperaba ${cartel}) «${dom.textoCartel}»`);
      if (!dom.filas) fallas.push(`${estado}: lista vacía`);
      const destino = path.join(SALIDA, `MUESTRA-COLA-FLOW-${n}-${archivo}.png`);
      const png = Buffer.from(await page.screenshot({ fullPage: true, type: 'png' }));   // puppeteer 24 da Uint8Array
      fs.writeFileSync(destino, png);
      const m = medir(png);
      const kb = png.length / 1024;
      if (m.ancho !== ANCHO * ESCALA) fallas.push(`${estado}: ancho ${m.ancho} px (esperaba ${ANCHO * ESCALA})`);
      if (kb < 20 || m.desvio < 12 || m.pctDistinto < 3) fallas.push(`${estado}: parece vacía (${kb.toFixed(0)} KB, desvío ${m.desvio.toFixed(1)}, ${m.pctDistinto.toFixed(1)} % distinto del fondo)`);
      hechas.push({ estado, rotulo, destino, png, ...m, kb, cartel: dom.cartel, textoCartel: dom.textoCartel, filas: dom.filas });
      console.log(`${n} ${estado.padEnd(11)} ${m.ancho}×${m.alto} px · ${kb.toFixed(0)} KB · desvío ${m.desvio.toFixed(1)} · ${m.pctDistinto.toFixed(1)} % ≠ fondo · ${dom.filas} filas · cartel ${dom.cartel || '—'}${dom.textoCartel ? ' «' + dom.textoCartel.slice(0, 70) + '»' : ''} → ${destino}`);
    }
    if (errores.length) fallas.push('errores de JS en la página: ' + errores.slice(0, 3).join(' | '));
    // ---------------------------------------------------------------- hoja con las 6 (3 × 2): HTML temporal file:// que
    // apunta a las PNG ya guardadas (data: tiene tope de 2 MB por URL en Chrome)
    const celdas = hechas.map((h) => `<figure><figcaption>${h.rotulo}</figcaption><img src="${pathToFileURL(h.destino).href}"></figure>`).join('');
    const hoja = path.join(tmp, 'hoja.html');
    fs.writeFileSync(hoja, `<!doctype html><html><head><meta charset="utf-8"><style>
      body{margin:0;padding:12px;background:#e9e9e9;font:600 15px/1.3 system-ui,sans-serif;color:#1a1a1a}
      main{display:grid;grid-template-columns:repeat(3,${ANCHO}px);gap:24px 24px;align-items:start}
      figure{margin:0} figcaption{margin:0 0 6px} img{width:${ANCHO}px;display:block;border-radius:8px;box-shadow:0 1px 4px rgba(0,0,0,.25)}
      </style></head><body><main>${celdas}</main></body></html>`, 'utf8');
    await page.setViewport({ width: 3 * (ANCHO + 24) + 24, height: 800, deviceScaleFactor: ESCALA });
    await page.goto(pathToFileURL(hoja).href, { waitUntil: 'load' });
    const cargadas = await page.evaluate(() => [...document.images].map((i) => (i.complete ? i.naturalWidth : 0)));
    if (cargadas.length !== hechas.length || cargadas.some((w) => w !== ANCHO * ESCALA)) fallas.push('hoja: imágenes sin cargar → anchos ' + cargadas.join(','));
    const todas = Buffer.from(await page.screenshot({ fullPage: true, type: 'png' }));
    const dTodas = path.join(SALIDA, 'MUESTRA-COLA-FLOW-TODAS.png');
    fs.writeFileSync(dTodas, todas);
    const mt = medir(todas);
    if (todas.length < 100 * 1024 || mt.desvio < 12) fallas.push(`hoja: parece vacía (${(todas.length / 1024).toFixed(0)} KB, desvío ${mt.desvio.toFixed(1)})`);
    console.log(`hoja      ${mt.ancho}×${mt.alto} px · ${(todas.length / 1024).toFixed(0)} KB · desvío ${mt.desvio.toFixed(1)} → ${dTodas}`);
  } catch (e) {
    fallas.push('excepción: ' + (e && e.stack || e));
  } finally {
    if (browser) await browser.close().catch(() => {});
    fs.rmSync(tmp, { recursive: true, force: true });
  }
  if (bloqueados.length) console.log('pedidos cortados (no file:/data:): ' + bloqueados.slice(0, 5).join(' · '));
  console.log('VEREDICTO muestras', fallas.length ? 'FALLA\n  - ' + fallas.join('\n  - ') : 'OK (' + MUESTRAS.length + ' + hoja)');
  process.exit(fallas.length ? 1 : 0);
})();
