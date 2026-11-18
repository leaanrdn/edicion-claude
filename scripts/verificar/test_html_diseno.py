# -*- coding: utf-8 -*-
"""Batería del DISEÑO del gemelo .html en ORDEN DE FLUJO (07-11; rediseño aprobado por Leandro, «si, hazlo»; spec
`diseno_doc/project/Html.dc.html`). La de siempre (PDF ↔ .html, cuadros, visor, fábrica) es `test_html_produccion.py`.

    python scripts/verificar/test_html_diseno.py                    # H70 (con H70 · c2 en Omni, en la COPIA) + H73
    python scripts/verificar/test_html_diseno.py --sin-navegador    # sólo los datos
    python scripts/verificar/test_html_diseno.py --tmp <carpeta>    # misma --tmp que test_html_produccion = reusa cuadros

Python: `.venv-voz\\Scripts\\python.exe -P` (playwright). Sale con 1 si algo falla. NUNCA toca lo real: lee los configs
`analisis/_pdf-h70-produccion.json` y `_pdf-h73-produccion.json`, los copia en memoria, arma el .html en <tmp> (por
defecto %TEMP%/test_html_diseno/) y verifica que los configs no cambiaron (sha256).

Qué mide:
  1. orden de los pasos: H70 · c4 = Frasco → Frascocuenta → Frascoserio → Frascolink → Ventilador → Nube → Ginkgo;
     H73 · c4 = 1 madre + 4 derivadas; cada video cuelga de la imagen que dice su renglón del guión.
  2. «El video, en orden» = 1..N aunque la tabla de bloques venga partida; los bloques del riel son los mismos N.
  3. una pieza con `"omni"` = SÓLO el aviso (sin guión, sin pasos, sin botones).
  4. botones = `flujo_produccion.orden_copias` (los renglones del PDF), pieza por pieza, 0 diferencias; en el
     navegador, lo dibujado = el JSON y el clic copia ese texto exacto.
  5. «Copiar ruta» del frasco: copia la ruta, dice «Ruta copiada», NO cuenta en «N de M copiados» ni se guarda.
  6. nada inyectable: un config con <script>, onerror, </script>, javascript: y clases raras → no corre nada, el
     JSON no trae «<», #app sin <script>/on*/svg ajenos.
  7. diseño (navegador, file:// sin red): cuadro madre 44×78 · derivada 30×53 · video 28 px · línea de familia que
     termina en el último nodo · botones y chips ≥ 44 px · colores de la spec · copiado = blanco con borde verde y
     nodo verde · relleno rojo con tijera · frasco a la izquierda («Adjuntá») · 2 columnas a 1280 y 1 a 400 (riel
     48 px, bloque con 14 px, botones a todo el ancho, sin scroll lateral) · oscuro con fondo #111413 ·
     focus-visible 2 px verde · prefers-reduced-motion. Capturas en <tmp>/capturas/.
"""
import argparse
import copy
import contextlib
import hashlib
import io
import json
import os
import re
import sys
import tempfile
import time
from pathlib import Path

E = Path(os.environ.get("EDICION_DIR") or Path(__file__).resolve().parents[2])
for _p in (E / "scripts" / "pdf", E):
    sys.path.insert(0, str(_p))
if os.environ.get("HTML_PRODUCCION_DIR"):              # una copia en desarrollo de html_produccion.py + su plantilla
    sys.path.insert(0, os.environ["HTML_PRODUCCION_DIR"])

H70_C4 = ["Frasco", "Frascocuenta", "Frascoserio", "Frascolink", "Ventilador", "Nube", "Ginkgo"]
OMNI = {"doc": "Downloads/MENTRA-H70-10S-OMNI.pdf"}
FALLAS = []


def ok(cond, msg):
    print(("   ok  " if cond else "   XX  ") + msg)
    if not cond:
        FALLAS.append(msg)
    return cond


def _txt(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", str(s or ""))).strip()


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def config_real(t):
    return E / "analisis" / f"_pdf-{t}-produccion.json"


def pieza(D, nombre):
    return next((P for P in D["piezas"] if _txt(P["n"]) == nombre), None)


def copias_json(P):
    """Los botones de una pieza en orden de flujo, como los dibuja la plantilla: `antes` → familias → `despues`."""
    def sec(S):
        out = [(S["copia"]["tipo"], S["copia"]["c"])] if S.get("copia") else []
        for F in (S.get("tabla") or {}).get("filas", []):
            for celda in F["celdas"]:
                out += [(p["tipo"], p["c"]) for p in celda if p.get("tipo") and p.get("c")]
        return out
    FL, out = P["flujo"], []
    for S in FL.get("antes") or []:
        out += sec(S)
    for fam in FL.get("familias") or []:
        for R in fam["filas"]:
            if R["tipo"] == "imagen":
                out += [(R["copia"]["tipo"], R["copia"]["c"])] if R.get("copia") else []
            else:
                out += [(x["tipo"], x["c"]) for x in R.get("copias") or []]
    for S in FL.get("despues") or []:
        out += sec(S)
    return out


def botones_json(D):
    """Todos los botones que cuentan, en el orden de la plantilla (piezas viejas: cita con copia → tablas)."""
    out = []
    for P in D["piezas"]:
        if P.get("flujo"):
            if not P["flujo"].get("omni"):
                out += copias_json(P)
            continue
        for S in P["secciones"]:
            if S.get("copia"):
                out.append((S["copia"]["tipo"], S["copia"]["c"]))
            for F in (S.get("tabla") or {}).get("filas", []):
                for celda in F["celdas"]:
                    out += [(p["tipo"], p["c"]) for p in celda if p.get("tipo") and p.get("c")]
    return out


# ───────────────────────────── armado (sin PDF: sólo el .html) ─────────────────────────────

def armar(HP, cfg, out, cache):
    """config crudo → .html con la plantilla de desarrollo. → (D, avisos, html crudo)."""
    se = io.StringIO()
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(se):
        D, A = HP.datos(cfg, cache, fuente=out.name)
    s = HP.pagina(D)
    out.write_text(s, encoding="utf-8")
    return D, list(A.avisos), s


def legibles(PA, L, cfg):
    c = copy.deepcopy(cfg)
    c["cierre"] = PA.normalizar_cierre(c.get("cierre"))
    with contextlib.redirect_stderr(io.StringIO()):
        return L.legible(c)["videos"]


def datos_flujo(D, leg, FP, nombre_cfg, BANCO):
    """1-4 sobre los datos: orden de copias = FP.orden_copias pieza por pieza; guión 1..N; omni = sólo aviso."""
    nfl = nomni = dif = mal_g = mal_v = nruta = mal_r = 0
    primera = None
    for P, v in zip(D["piezas"], leg):
        FL = P.get("flujo")
        if not FL:
            mal_v += FP.usa_flujo(v) and not _pieza_no_cierra(FP, v)
            continue
        if FL.get("omni"):
            nomni += 1
            mal_v += bool(FL.get("familias") or FL.get("guion") or FL.get("antes") or FL.get("despues")
                          or P.get("secciones"))
            continue
        nfl += 1
        esperado = FP.orden_copias(FP.pieza(v))
        todo = copias_json(P)
        mio = [x for x in todo if x[0] != "ruta"]       # «Copiar ruta» del b-roll del BANCO: el PDF la escribe, no la pinta
        nruta += len(todo) - len(mio)
        mal_r += sum(1 for tp, c in todo if tp == "ruta" and not c.startswith(str(BANCO)))
        d = sum(1 for a, b in zip(mio, esperado) if tuple(a) != tuple(b)) + abs(len(mio) - len(esperado))
        if d and primera is None:
            i = next((i for i, (a, b) in enumerate(zip(mio, esperado)) if tuple(a) != tuple(b)), min(len(mio), len(esperado)))
            primera = f"{_txt(P['n'])} #{i}"
        dif += d
        ns = [g["n"] for g in FL["guion"]]
        bloques = [R["n"] for fam in FL["familias"] for R in fam["filas"] if R["tipo"] == "video"]
        mal_g += ns != list(range(1, len(ns) + 1)) or sorted(bloques) != ns
        # cada video cuelga de la imagen que dice su renglón del guión
        imagen = {g["n"]: g["imagen"] for g in FL["guion"]}
        for fam in FL["familias"]:
            actual = None
            for R in fam["filas"]:
                if R["tipo"] == "imagen":
                    actual = R["nombre"]
                elif _txt(imagen.get(R["n"])).lower() != _txt(actual).lower():
                    mal_g += 1
        pasos = [R["paso"] for fam in FL["familias"] for R in fam["filas"] if R["tipo"] == "imagen"]
        mal_g += pasos != list(range(1, len(pasos) + 1)) or FL.get("pasos") != len(pasos)
    ok(dif == 0, f"{nombre_cfg}: botones de {nfl} piezas en orden de flujo == flujo_produccion.orden_copias "
                 f"(los renglones del PDF): difieren {dif}" + (f" · primera en {primera}" if primera else ""))
    ok(mal_r == 0, f"{nombre_cfg}: «Copiar ruta» del b-roll DEL BANCO ({nruta}, la escribe el PDF, no la pinta) = ruta "
                   f"absoluta en el BANCO (fuera: {mal_r})")
    ok(mal_g == 0, f"{nombre_cfg}: guión 1..N = bloques del riel; cada video bajo la imagen de su renglón; pasos 1..M "
                   f"(fallan {mal_g})")
    ok(mal_v == 0, f"{nombre_cfg}: Omni = sólo el aviso ({nomni}); piezas viejas = las que no van en flujo (fallan {mal_v})")
    return nfl, nomni


def _pieza_no_cierra(FP, v):
    try:
        FP.pieza(v)
        return False
    except ValueError:
        return True


def casos(D70, D73):
    print("  · casos de la spec")
    P = pieza(D70, "H70 · c4")
    if ok(P is not None and P.get("flujo") and not P["flujo"].get("omni"), "H70 · c4 sale en orden de flujo"):
        FL = P["flujo"]
        orden = [R["nombre"] for fam in FL["familias"] for R in fam["filas"] if R["tipo"] == "imagen"]
        ok(orden == H70_C4, f"H70 · c4: pasos {' → '.join(orden)}")
        ns = [g["n"] for g in FL["guion"]]
        ok(ns == list(range(1, 8)), f"H70 · c4: «El video, en orden» = {ns}")
        ok(any("4 madres y 3 derivadas" in d["t"] for d in FL["datos"]), "H70 · c4: dato «4 madres y 3 derivadas»")
        ok(sum(1 for fam in FL["familias"] for R in fam["filas"] if R["tipo"] == "imagen" and R.get("ref")) >= 1,
           "H70 · c4: el prompt del frasco trae la foto para adjuntar")
    P = pieza(D73, "H73 · c4")
    if ok(P is not None and P.get("flujo") and not P["flujo"].get("omni"), "H73 · c4 sale en orden de flujo"):
        im = [R for fam in P["flujo"]["familias"] for R in fam["filas"] if R["tipo"] == "imagen"]
        m, d = sum(1 for R in im if R["madre"]), sum(1 for R in im if not R["madre"])
        ok((m, d) == (1, 4), f"H73 · c4: {m} madre y {d} derivadas")
        ok(all(R["madre_nombre"] == im[0]["nombre"] for R in im[1:]), "H73 · c4: las 4 derivadas cuelgan de la madre")
    P = pieza(D70, "H70 · c2")
    if ok(P is not None and (P.get("flujo") or {}).get("omni"), "H70 · c2 (con «omni» en la copia) = aviso de Omni"):
        ok(P["flujo"]["omni"].get("archivo") == "MENTRA-H70-10S-OMNI.pdf", "el aviso nombra MENTRA-H70-10S-OMNI.pdf")


# ───────────────────────────── 6 · inyección ─────────────────────────────

def cfg_inyectado(cfg):
    c = copy.deepcopy(cfg)
    c["titulo"] = str(c.get("titulo", "")) + ' <img src=x onerror="window.__pwned=1">'
    for v in c["videos"]:
        if _txt(v.get("n")) != "H70 · c4":
            continue
        v["meta"] = str(v.get("meta", "")) + ' <script>window.__pwned=2</script><span class="c-azul malo" style="x">ok</span>'
        v["archivo"] = str(v.get("archivo", "")) + ' <a href="javascript:window.__pwned=5">x</a>'
        for s in v["secciones"]:
            if str(s.get("t", "")).startswith("PROMPT DE IMAGEN") and s.get("cita"):
                s["cita"] += ' </script><script>window.__pwned=3</script> <svg onload="window.__pwned=4"></svg>'
                break
    return c


# ───────────────────────────── 7 · navegador ─────────────────────────────

def _ctx(br, **kw):
    ctx = br.new_context(**kw)
    ctx.grant_permissions(["clipboard-read", "clipboard-write"])
    ctx.route(re.compile(r"^(?!file:|data:)"), lambda r: r.abort())      # sin red: la fuente cae a la del sistema
    return ctx


def _abrir(ctx, html, errores):
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errores.append(str(e)))
    pg.on("console", lambda m: errores.append(m.text) if m.type == "error" and "ERR_FAILED" not in m.text else None)
    pg.goto(html.as_uri())
    pg.wait_for_selector(".pieza")
    return pg


MEDIDAS = """(pid) => {
  const q = (s) => document.querySelector('#p-' + pid + ' ' + s);
  const r = (e) => e ? [Math.round(e.getBoundingClientRect().width), Math.round(e.getBoundingClientRect().height)] : null;
  const fams = Array.from(document.querySelectorAll('#p-' + pid + ' .fam'));
  const finales = fams.every(f => { const ls = Array.from(f.querySelectorAll(':scope > .paso-fila > .rail > .ln'));
    return ls.length && ls.slice(0, -1).every(l => !l.classList.contains('end')) && ls[ls.length - 1].classList.contains('end'); });
  const visibles = (s) => Array.from(document.querySelectorAll(s)).filter(e => e.getClientRects().length);
  const bajos = visibles('#app .copiar, #indice .chip, .chico').filter(e => e.getBoundingClientRect().height < 43.5).length;
  const cs = (e, p) => e ? getComputedStyle(e)[p] : null;
  const gr = Array.from(document.querySelectorAll('#p-' + pid + ' a.gr'));
  return {madre: r(q('.rail .cu-l')), derivada: r(q('.rail .cu-m')), video: r(q('.vnode')), finales, bajos,
    nano: [cs(q('.copiar.t-nano'), 'backgroundColor'), cs(q('.copiar.t-nano'), 'color')],
    bloque: [cs(q('.copiar.t-bloque'), 'backgroundColor'), cs(q('.copiar.t-bloque'), 'color')],
    ruta: [cs(q('.copiar.t-ref'), 'backgroundColor'), cs(q('.copiar.t-ref'), 'borderTopColor')],
    rell: cs(q('.rell'), 'color'), tijera: !!q('.nota-rell .ico'),
    adjunta: q('.blk-in > .ref-frasco') ? q('.blk-in > .ref-frasco').textContent.indexOf('Adjuntá') === 0 : false,
    frasco_izq: !!(q('.blk-in > .ref-frasco') && q('.blk-in > .ref-frasco + .pr')),
    gr: gr.map(a => a.querySelector('.n').textContent), gr_rotos: gr.filter(a => !document.getElementById(a.getAttribute('href').slice(1))).length,
    pasos: Array.from(document.querySelectorAll('#p-' + pid + ' .bd .nom')).map(e => e.textContent),
    guion: r(q('.pf-guion')), trabajo: r(q('.pf-trabajo')),
    g_box: q('.pf-guion') && q('.pf-guion').getBoundingClientRect().toJSON(),
    t_box: q('.pf-trabajo') && q('.pf-trabajo').getBoundingClientRect().toJSON(),
    col_riel: cs(q('.paso-fila'), 'gridTemplateColumns'), pad_blk: cs(q('.blk'), 'paddingLeft'),
    ref_ancho: q('.blk-in > .ref-frasco') ? [r(q('.blk-in > .ref-frasco'))[0], r(q('.blk-in'))[0]] : null,
    boton_ancho: (() => { const a = Array.from(document.querySelectorAll('#p-' + pid + ' .acts')).find(x => x.children.length === 1);
      return a ? [r(a.firstElementChild)[0], r(a)[0]] : null; })(),
    sw: [document.documentElement.scrollWidth, document.documentElement.clientWidth],
    fondo: getComputedStyle(document.body).backgroundColor};
}"""

REGLAS = """() => {
  let quieto = false;
  const mira = (rs, media) => { for (const r of rs) {
    if (r.cssRules && r.media) mira(r.cssRules, r.media.mediaText);
    if (media && /prefers-reduced-motion:\\s*reduce/.test(media)) quieto = true; } };
  for (const s of document.styleSheets) { try { mira(s.cssRules, ''); } catch (e) { /* hoja ajena */ } }
  return {quieto};
}"""


def navegador(tmp, html70, D70, html_mal):
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # noqa: BLE001
        print(f"   ··  sin playwright ({e}) → pasada del navegador salteada")
        return
    caps = tmp / "capturas"
    caps.mkdir(exist_ok=True)
    P4 = pieza(D70, "H70 · c4")
    P2 = pieza(D70, "H70 · c2")
    pid, pid2 = P4["id"], P2["id"]
    esperado = botones_json(D70)
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        # ── 1280, claro ──
        errores = []
        ctx = _ctx(br, viewport={"width": 1280, "height": 900}, color_scheme="light", reduced_motion="reduce")
        pg = _abrir(ctx, html70, errores)
        dib = [(x["tipo"], x["texto"]) for x in pg.evaluate("window.__produccion.botones()")]
        ok(dib == esperado, f"navegador: botones dibujados = JSON ({len(dib)}/{len(esperado)})")
        n_dom = pg.locator(f"#p-{pid} .copiar:not(.t-ref)").count()
        ok(n_dom == len(copias_json(P4)), f"H70 · c4: {n_dom} botones en la pieza = {len(copias_json(P4))} copias")
        m = pg.evaluate(MEDIDAS, pid)
        ok(m["pasos"] == H70_C4, f"H70 · c4 dibujado: {' → '.join(m['pasos'])}")
        ok(m["gr"] == [str(i) for i in range(1, 8)] and m["gr_rotos"] == 0,
           f"«El video, en orden»: {m['gr']} · links rotos {m['gr_rotos']}")
        ok(m["madre"] == [44, 78] and m["derivada"] == [30, 53] and m["video"] == [28, 28],
           f"riel: madre {m['madre']} · derivada {m['derivada']} · video {m['video']} (44×78 · 30×53 · 28)")
        ok(m["finales"], "línea de familia: termina en el último nodo de cada familia (.ln.end)")
        ok(m["bajos"] == 0, f"botones y chips ≥ 44 px (más bajos: {m['bajos']})")
        ok(m["nano"] == ["rgb(255, 106, 0)", "rgb(26, 26, 26)"] and m["bloque"] == ["rgb(122, 0, 230)", "rgb(255, 255, 255)"]
           and m["ruta"] == ["rgb(255, 255, 255)", "rgb(174, 184, 179)"],
           f"colores: prompt {m['nano']} · bloque {m['bloque']} · ruta {m['ruta']}")
        ok(m["rell"] == "rgb(198, 40, 40)" and m["tijera"], f"relleno en rojo {m['rell']} + «se corta al editar» con tijera")
        ok(m["adjunta"] and m["frasco_izq"], "frasco a la IZQUIERDA del prompt, con «Adjuntá»")
        g, t = m["g_box"], m["t_box"]
        ok(g and t and g["right"] <= t["left"] and abs(g["top"] - t["top"]) < 2 and t["width"] >= 560,
           f"1280: dos columnas (guión {m['guion']} | trabajo {m['trabajo']})")
        ok(m["sw"][0] <= m["sw"][1], f"1280: sin scroll lateral {m['sw']}")
        # foco: el estilo calculado tras Tab (en el CSSOM, var() deja vacíos los longhands de «outline»)
        pg.evaluate("() => { document.activeElement && document.activeElement.blur(); window.scrollTo(0, 0); }")
        focos = []
        for _ in range(3):
            pg.keyboard.press("Tab")
            focos.append(pg.evaluate("""() => { const e = document.activeElement, c = getComputedStyle(e);
                return [e.tagName + (e.id ? '#' + e.id : '') + (e.className ? '.' + e.className : ''), e.matches(':focus-visible'),
                        c.outlineStyle, c.outlineWidth, c.outlineColor, c.outlineOffset]; }"""))
        ok(all(f[1:] == [True, "solid", "2px", "rgb(15, 110, 86)", "2px"] for f in focos),
           f"focus-visible (3 Tab: {', '.join(f[0] for f in focos)}) → {focos[-1][2:]} (spec: 2 px #0F6E56, offset 2)")
        ok(pg.evaluate(REGLAS)["quieto"], "hay reglas para prefers-reduced-motion: reduce")
        # omni: sólo el aviso
        om = pg.evaluate("""(p) => { const s = document.getElementById('p-' + p); return {aviso: !!s.querySelector('.omni-aviso'),
            txt: s.textContent, botones: s.querySelectorAll('.copiar').length, pasos: s.querySelectorAll('.paso-fila, .gr').length}; }""", pid2)
        ok(om["aviso"] and om["botones"] == 0 and om["pasos"] == 0 and "Google Omni" in om["txt"]
           and "MENTRA-H70-10S-OMNI.pdf" in om["txt"], f"H70 · c2 en Omni: sólo el aviso «{om['txt'].strip()[:70]}»")
        # copiar: el 1.er video → «Copiado», nodo verde, progreso
        total = pg.locator("#app .copiar:not(.t-ref)").count()
        vid = pg.locator(f"#p-{pid} .paso-fila:has(.vnode)").first
        bs = vid.locator(".copiar")
        R1 = next(R for fam in P4["flujo"]["familias"] for R in fam["filas"] if R["tipo"] == "video")
        bien = 0
        for i in range(bs.count()):
            b = bs.nth(i)
            b.scroll_into_view_if_needed()
            b.click()
            pg.wait_for_function("(b) => b.classList.contains('hecho')", arg=b.element_handle(), timeout=3000)
            texto = pg.evaluate("() => navigator.clipboard.readText()")
            bien += i < len(R1["copias"]) and texto == R1["copias"][i]["c"]
        est = pg.evaluate("""(p) => { const f = document.querySelector('#p-' + p + ' .paso-fila:has(.vnode)'), b = f.querySelector('.copiar');
            return {ok: f.classList.contains('ok'), nodo: getComputedStyle(f.querySelector('.vnode')).backgroundColor,
              b: [b.textContent, getComputedStyle(b).backgroundColor, getComputedStyle(b).color, getComputedStyle(b).borderTopColor],
              chk: !!f.querySelector('.vnode .i-ok') && getComputedStyle(f.querySelector('.vnode .i-ok')).display !== 'none',
              prog: document.getElementById('progreso').textContent, llena: document.getElementById('pista-llena').style.width}; }""", pid)
        ok(bien == bs.count() == len(R1["copias"]) and est["ok"] and est["nodo"] == "rgb(15, 110, 86)" and est["chk"],
           f"clic en el Bloque {R1['n']} ({bien}/{len(R1['copias'])} botones) → portapapeles = su texto, fila .ok y "
           f"nodo verde con tilde ({est['nodo']})")
        ok(est["b"] == ["Copiado", "rgb(255, 255, 255)", "rgb(15, 110, 86)", "rgb(15, 110, 86)"],
           f"botón copiado: {est['b']}")
        n_hechos = bs.count()
        ok(est["prog"] == f"{n_hechos} de {total} copiados" and est["llena"] not in ("", "0%"),
           f"progreso «{est['prog']}» · barra {est['llena']}")
        # la ruta del frasco: copia, «Ruta copiada», no cuenta, no se guarda
        rb = pg.locator(f"#p-{pid} .copiar.t-ref").first
        ruta = pg.locator(f"#p-{pid} .ref-ruta").first.text_content()
        rb.scroll_into_view_if_needed()
        rb.click()
        pg.wait_for_function("(b) => b.classList.contains('hecho')", arg=rb.element_handle(), timeout=3000)
        leido = pg.evaluate("() => navigator.clipboard.readText()")
        prog = pg.text_content("#progreso")
        etiquetas = set(pg.eval_on_selector_all(".copiar.t-ref", "bs => bs.map(b => b.textContent)"))
        ok(leido == ruta and prog == est["prog"] and etiquetas == {"Ruta copiada"},
           f"«Copiar ruta»: copia {Path(ruta).name} · «Ruta copiada» · NO cuenta («{prog}»)")
        pg.screenshot(path=str(caps / "diseno-1280-arriba.png"))
        pg.locator(f"#p-{pid}").scroll_into_view_if_needed()
        pg.evaluate("(p) => window.scrollTo(0, document.getElementById('p-' + p).getBoundingClientRect().top + scrollY - 70)", pid)
        pg.set_viewport_size({"width": 1280, "height": 1700})
        pg.screenshot(path=str(caps / "diseno-c4-1280.png"))
        pg.reload()
        pg.wait_for_selector(".pieza")
        tr = set(pg.eval_on_selector_all(".copiar.t-ref", "bs => bs.map(b => b.textContent)"))
        ok(pg.text_content("#progreso") == est["prog"] and tr == {"Copiar ruta"},
           f"tras recargar: «{pg.text_content('#progreso')}» y la ruta vuelve a «Copiar ruta» (no se guarda)")
        ok(not errores, f"sin errores de consola ({errores[:2]})")
        ctx.close()
        # ── 400, claro ──
        errores = []
        ctx = _ctx(br, viewport={"width": 400, "height": 860}, color_scheme="light", reduced_motion="reduce")
        pg = _abrir(ctx, html70, errores)
        m = pg.evaluate(MEDIDAS, pid)
        g, t = m["g_box"], m["t_box"]
        ok(g and t and t["top"] >= g["bottom"] - 1, "400: una columna (el guión arriba, el trabajo abajo)")
        ok(m["sw"][0] <= m["sw"][1], f"400: sin scroll lateral (scrollWidth {m['sw'][0]} ≤ {m['sw'][1]})")
        ok(str(m["col_riel"]).startswith("48px") and m["pad_blk"] == "14px",
           f"400: riel {m['col_riel']} · bloque con padding {m['pad_blk']}")
        ok(m["ref_ancho"] and m["ref_ancho"][0] >= m["ref_ancho"][1] - 1, f"400: el frasco a todo el ancho {m['ref_ancho']}")
        ok(m["boton_ancho"] and m["boton_ancho"][0] >= m["boton_ancho"][1] - 1, f"400: botón a todo el ancho {m['boton_ancho']}")
        ok(m["bajos"] == 0, f"400: botones y chips ≥ 44 px (más bajos: {m['bajos']})")
        pg.evaluate("(p) => window.scrollTo(0, document.querySelector('#p-' + p + ' .pf-trabajo').getBoundingClientRect().top + scrollY - 10)", pid)
        pg.set_viewport_size({"width": 400, "height": 1700})
        pg.screenshot(path=str(caps / "diseno-c4-400.png"))
        ok(not errores, f"400: sin errores de consola ({errores[:2]})")
        ctx.close()
        # ── oscuro ──
        errores = []
        ctx = _ctx(br, viewport={"width": 1280, "height": 1700}, color_scheme="dark", reduced_motion="reduce")
        pg = _abrir(ctx, html70, errores)
        m = pg.evaluate(MEDIDAS, pid)
        ok(m["fondo"] == "rgb(17, 20, 19)", f"oscuro: fondo {m['fondo']}")
        pg.evaluate("(p) => window.scrollTo(0, document.getElementById('p-' + p).getBoundingClientRect().top + scrollY - 70)", pid)
        pg.screenshot(path=str(caps / "diseno-c4-1280-oscuro.png"))
        ctx.close()
        # ── inyección ──
        errores = []
        ctx = _ctx(br, viewport={"width": 1280, "height": 900}, color_scheme="light", reduced_motion="reduce")
        pg = _abrir(ctx, html_mal, errores)
        pg.wait_for_timeout(300)
        x = pg.evaluate("""() => ({pwned: window.__pwned === undefined ? null : window.__pwned,
            scripts: document.querySelectorAll('#app script, #app iframe, #app object, #app embed, #app a[href]:not([href^="#"]), '
              + '#app img:not([src^="data:"]), [href^="javascript:" i], [src^="javascript:" i]').length,
            n_script: document.scripts.length,
            svg: document.querySelectorAll('#app svg:not(.ico)').length,
            on: Array.from(document.querySelectorAll('#app *')).filter(e => Array.from(e.attributes).some(a => /^on/i.test(a.name))).length,
            malo: document.querySelectorAll('#app .malo, #app [style="x"]').length,
            azul: document.querySelectorAll('#app span.c-azul').length,
            texto: document.getElementById('app').textContent.indexOf('window.__pwned=3') >= 0})""")
        ok(x["pwned"] is None and x["scripts"] == 0 and x["n_script"] == 2 and x["svg"] == 0 and x["on"] == 0 and x["malo"] == 0,
           f"inyección: no corre nada y #app queda limpio {x}")
        ok(x["azul"] >= 1 and x["texto"], "inyección: lo permitido queda (c-azul) y el texto peligroso se ve como texto")
        ctx.close()
        br.close()
    print(f"   ··  capturas en {caps}")


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tmp", default=str(Path(tempfile.gettempdir()) / "test_html_diseno"))
    ap.add_argument("--sin-navegador", action="store_true")
    a = ap.parse_args(argv)
    tmp = Path(a.tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    import pdf_auditoria as PA
    import legible as L
    import flujo_produccion as FP
    import html_produccion as HP
    print(f"  (html_produccion: {HP.__file__} · flujo_produccion: {FP.__file__})")
    shas = {t: _sha(config_real(t)) for t in ("h70", "h73")}
    Ds, htmls = {}, {}
    for t in ("h70", "h73"):
        print(f"· {t.upper()}")
        cfg = json.loads(config_real(t).read_text(encoding="utf-8"))
        if t == "h70":
            for v in cfg["videos"]:
                if _txt(v.get("n")) == "H70 · c2":
                    v["omni"] = dict(OMNI)
        out = tmp / f"DISENO-{t.upper()}.html"
        D, avisos, s = armar(HP, cfg, out, tmp / "cache" / f"_img-{t}" / "clips")
        m = re.search(r'<script type="application/json" id="datos-produccion">(.*?)</script>', s, re.S)
        ok(m and "<" not in m.group(1) and s.count('id="datos-produccion"') == 1, f"{out.name}: JSON sin «<» y un solo bloque")
        ok(not avisos, f"{out.name}: sin avisos del armado ({avisos[:2]})")
        datos_flujo(D, legibles(PA, L, cfg), FP, t.upper(), HP.BANCO)
        Ds[t], htmls[t] = D, out
    casos(Ds["h70"], Ds["h73"])
    print("· inyección")
    cfg = json.loads(config_real("h70").read_text(encoding="utf-8"))
    mal = tmp / "DISENO-INYECCION.html"
    D, avisos, s = armar(HP, cfg_inyectado(cfg), mal, tmp / "cache" / "_img-h70" / "clips")
    m = re.search(r'<script type="application/json" id="datos-produccion">(.*?)</script>', s, re.S)
    limpio = htmls["h70"].read_text(encoding="utf-8")
    ok(m and "<" not in m.group(1) and s.count("<script") == limpio.count("<script")
       and s.count("</script") == limpio.count("</script"),
       f"inyección: el JSON no trae «<» y el .html tiene los mismos <script>/</script> que el limpio "
       f"({s.count('<script')}/{s.count('</script')}; la plantilla nombra «<script» en la regex del visor)")
    datos_flujo(D, legibles(PA, L, cfg_inyectado(cfg)), FP, "INYECCIÓN", HP.BANCO)
    for t, sha in shas.items():
        ok(_sha(config_real(t)) == sha, f"config real {config_real(t).name} sin cambios")
    if not a.sin_navegador:
        print("· navegador")
        navegador(tmp, htmls["h70"], Ds["h70"], mal)
    print(f"\n{'VERDE' if not FALLAS else 'ROJO'} · {len(FALLAS)} fallas · {time.time() - t0:.0f} s · tmp {tmp}")
    for f in FALLAS:
        print("   XX  " + f)
    return 1 if FALLAS else 0


if __name__ == "__main__":
    sys.exit(main())
