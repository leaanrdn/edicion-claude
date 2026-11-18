# -*- coding: utf-8 -*-
"""Batería del gemelo .html del PDF de producción (`scripts/pdf/html_produccion.py`, 07-11).

    python scripts/verificar/test_html_produccion.py                  # h70-h73 (las de la línea de base)
    python scripts/verificar/test_html_produccion.py h72 h73          # sólo ésas
    python scripts/verificar/test_html_produccion.py --sin-navegador  # sin la pasada de Chromium (playwright)
    python scripts/verificar/test_html_produccion.py --rebase         # reescribe la línea de base (cambio QUERIDO del PDF)

Python: `.venv-voz\\Scripts\\python.exe -P` (reportlab + fitz + PIL + playwright). Sale con 1 si algo falla.

Leandro 07-11: «lo mismo que los pdf, pero sin los renglones coloreados para copiar y un botón para copiar cada prompt
+ las referencias visuales posibles, y de guión»; «que sea un sistema, que no requiera de mucho uso de claude».
⛔ SE CORRE DESPUÉS DE TOCAR `pdf_auditoria.py` (texto_copiable / partes_celda / _celda), `legible.py`,
`html_produccion.py` o su plantilla. NUNCA toca lo real: copia los configs a una carpeta temporal (por defecto
%TEMP%/test_html_produccion/, se reusa: la caché de cuadros queda y la 2.ª corrida es rápida), arma ahí el PDF + .md +
.html con `"html_cache"` apuntando ahí, y verifica que el config real no cambió (sha256 antes/después).

Qué mide, por tanda:
  1. PDF = línea de base (`_base_html_produccion.json`, tomada ANTES de sacar `texto_copiable`): mismos renglones de
     copia y mismo texto por página. Config distinto al de la base → se saltea (no es una falla).
  2. el .html sale por el ENGANCHE de `pdf_auditoria.build` (no aparte) y su JSON es seguro (sin «</» adentro).
  3. mismas piezas, secciones (título y orden) y filas que el config legible que dibuja el PDF.
  4. botones: cada texto que el PDF pinta en sus 4 renglones (espía en `_renglones`) = el texto de un botón del .html,
     en el MISMO orden y del mismo color (naranja = Nanobanana/imagen, morado = Veo/bloque); ruta = BANCO/<rel>.
     07-11 (rediseño): una pieza en ORDEN DE FLUJO (`flujo_produccion.usa_flujo`) va con `antes` → familias (imagen →
     sus bloques…) → `despues` = `flujo_produccion.orden_copias`, y sus renglones con los colores nuevos (E35D00 /
     7A00E6); una pieza Omni no tiene botones. El diseño del .html se prueba aparte: `test_html_diseno.py`.
  5. cuadros: 3 por b-roll a generar, 1 por fila DEL BANCO, 1 por bloque; las filas sin cuadro, con su motivo.
  6. navegador (Chromium de playwright, servido en 127.0.0.1): sin errores de consola; los botones dibujados = los del
     JSON; clic → el portapapeles trae EXACTAMENTE el texto (también por la ruta de respaldo execCommand); a 400 px sin
     scroll horizontal; tema oscuro con fondo de token; marcas «copiado» que sobreviven al recargar; el VISOR (la
     plantilla sin datos) abre el .html soltado y rechaza otro archivo. Deja capturas en <tmp>/capturas/.
Además: `fabrica._copiar_produccion` lleva el .html a PRODUCCIÓN con la regla de no pisar (carpetas temporales) y
py_compile de lo tocado.
"""
import argparse
import contextlib
import copy
import hashlib
import io
import json
import os
import py_compile
import re
import shutil
import sys
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

E = Path(os.environ.get("EDICION_DIR") or Path(__file__).resolve().parents[2])   # EDICION_DIR: copia en staging
for _p in (E / "scripts" / "pdf", E):
    sys.path.insert(0, str(_p))
if os.environ.get("HTML_PRODUCCION_DIR"):              # una copia en desarrollo de html_produccion.py + su plantilla
    sys.path.insert(0, os.environ["HTML_PRODUCCION_DIR"])
BASE = Path(__file__).with_name("_base_html_produccion.json")
COLOR = {"nano": "ff6a00", "veo": "8b00ff", "bloque": "8b00ff"}
COLOR_FLUJO = {"nano": "e35d00", "veo": "7a00e6", "bloque": "7a00e6"}     # 07-11: piezas en orden de flujo

FALLAS = []


def ok(cond, msg):
    print(("   ok  " if cond else "   XX  ") + msg)
    if not cond:
        FALLAS.append(msg)
    return cond


def _h(x):
    return hashlib.sha256(x.encode("utf-8")).hexdigest()[:16]


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _txt(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", str(s or ""))).strip()


def config_real(t):
    return E / "analisis" / f"_pdf-{t}-produccion.json"


# ───────────────────────────── 1-2 · PDF (espía) + .html por el enganche ─────────────────────────────

def armar(PA, t, tmp):
    """build de una COPIA del config en `tmp` con el .html encendido. → (renglones, copias_base, páginas, D, salida)."""
    import fitz
    cfg = json.loads(config_real(t).read_text(encoding="utf-8"))
    out_pdf = tmp / Path(str(cfg["out"])).name
    cfg["out"] = str(out_pdf)
    cfg["html"] = True
    cfg["html_cache"] = str(tmp / "cache" / f"_img-{t}" / "clips")
    for x in (out_pdf, out_pdf.with_suffix(".html")):
        x.unlink(missing_ok=True)
    renglones, base = [], []
    orig = PA._renglones

    def espia(txt, ancho, color):
        r = orig(txt, ancho, color)
        ps = [p for p in r if hasattr(p, "text")]
        if ps:
            base.append(_h(json.dumps([color.hexval(), len(ps), sorted(set(p.text for p in ps))], ensure_ascii=False)))
            renglones.append((color.hexval().lower().replace("0x", ""), txt))
        return r

    PA._renglones = espia
    so, se = io.StringIO(), io.StringIO()
    t0 = time.time()
    try:
        with contextlib.redirect_stdout(so), contextlib.redirect_stderr(se):
            PA.build(cfg)
    finally:
        PA._renglones = orig
    seg = time.time() - t0
    with fitz.open(out_pdf) as d:
        paginas = [p.get_text() for p in d]
    html = out_pdf.with_suffix(".html")
    D = None
    if html.is_file():
        s = html.read_text(encoding="utf-8")
        m = re.search(r'<script type="application/json" id="datos-produccion">(.*?)</script>', s, re.S)
        D = json.loads(m.group(1)) if m else None
        ok(s.count('id="datos-produccion"') == 1 and m and "</" not in m.group(1),
           "JSON adentro del .html: un solo bloque y sin «</»")
        ok(s.startswith("<!doctype html>") and '<html lang="es">' in s and 'charset="utf-8"' in s,
           "documento local completo (doctype · lang=es · charset · viewport)")
    return SimpleNamespace(renglones=renglones, base=base, paginas=paginas, D=D, html=html, pdf=out_pdf,
                           salida=so.getvalue(), errores=se.getvalue(), seg=seg)


def contra_base(t, r, base, rebase):
    sha = _sha(config_real(t))
    b = base.get("tandas", {}).get(t)
    if rebase:
        base.setdefault("tandas", {})[t] = {"config_sha256": sha, "copias": r.base, "paginas": [_h(p) for p in r.paginas]}
        print(f"   ··  línea de base de {t} reescrita")
        return
    if not b:
        print(f"   ··  {t}: sin línea de base (correr con --rebase si el PDF de hoy es el bueno)")
        return
    if b["config_sha256"] != sha:
        print(f"   ··  {t}: el config cambió desde la línea de base → comparación del PDF salteada")
        return
    dc = sum(1 for x, y in zip(b["copias"], r.base) if x != y) + abs(len(b["copias"]) - len(r.base))
    hp = [_h(p) for p in r.paginas]
    dp = sum(1 for x, y in zip(b["paginas"], hp) if x != y) + abs(len(b["paginas"]) - len(hp))
    ok(dc == 0, f"PDF vs línea de base: renglones de copia {len(r.base)}/{len(b['copias'])} · difieren {dc}")
    ok(dp == 0, f"PDF vs línea de base: páginas {len(r.paginas)}/{len(b['paginas'])} · difieren {dp}")


# ───────────────────────────── 3-5 · el .html contra el PDF ─────────────────────────────

def _botones_sec(S, flujo):
    out = []
    if S.get("copia"):
        out.append((S["copia"]["tipo"], S["copia"]["c"], flujo))
    for F in (S.get("tabla") or {}).get("filas", []):
        for celda in F["celdas"]:
            for p in celda:
                if p.get("tipo") and p.get("c"):
                    out.append((p["tipo"], p["c"], flujo))
    return out


def secciones(P):
    """Las secciones «de siempre» de una pieza: las de la pieza vieja, o `antes` + `despues` de una en orden de flujo."""
    FL = P.get("flujo")
    if not FL:
        return list(P.get("secciones") or [])
    return list(FL.get("antes") or []) + list(FL.get("despues") or [])


def _botones(D):
    """[(tipo, texto, en_flujo)] en el orden en que la plantilla los dibuja: pieza vieja = cita con copia → tabla, fila
    por fila, casilla por casilla · pieza en flujo = `antes` → familias (imagen → sus bloques) → `despues` · Omni = nada."""
    out = []
    for P in D["piezas"]:
        FL = P.get("flujo")
        if not FL:
            for S in P["secciones"]:
                out += _botones_sec(S, False)
            continue
        if FL.get("omni"):
            continue
        for S in FL.get("antes") or []:
            out += _botones_sec(S, True)
        for fam in FL["familias"]:
            for R in fam["filas"]:
                if R["tipo"] == "imagen":
                    if R.get("copia"):
                        out.append((R["copia"]["tipo"], R["copia"]["c"], True))
                else:
                    out += [(x["tipo"], x["c"], True) for x in R.get("copias") or []]
        for S in FL.get("despues") or []:
            out += _botones_sec(S, True)
    return out


def botones_json(D):
    """Los botones en el orden en que la plantilla los dibuja: [(tipo, texto)]."""
    return [(tp, c) for tp, c, _ in _botones(D)]


def estructura(PA, L, t, D):
    cfg = json.loads(config_real(t).read_text(encoding="utf-8"))
    cfg["cierre"] = PA.normalizar_cierre(cfg.get("cierre"))
    with contextlib.redirect_stderr(io.StringIO()):
        leg = L.legible(copy.deepcopy(cfg))
    ok(len(D["piezas"]) == len(leg["videos"]), f"piezas {len(D['piezas'])}/{len(leg['videos'])}")
    import flujo_produccion as FP
    ns = nf = mal = nfl = 0
    for P, v in zip(D["piezas"], leg["videos"]):
        FL = P.get("flujo")
        if FL:                          # 07-11: en orden de flujo → sus secciones «de siempre» = las de flujo_produccion
            nfl += 1
            if FL.get("omni"):
                mal += not FP.es_omni(v)
                continue
            mias, suyas = secciones(P), FP.extras(FP.pieza(v))
        else:
            mias, suyas = P["secciones"], v["secciones"]
        if len(mias) != len(suyas):
            mal += 1
        for S, s in zip(mias, suyas):
            ns += 1
            mal += _txt(S.get("t")) != _txt(s.get("t"))
            tl = s.get("tabla")
            if tl:
                nf += len(tl["rows"])
                T = S.get("tabla") or {}
                mal += len(T.get("filas", [])) != len(tl["rows"]) or len(T.get("cols", [])) != len(tl["cols"])
    nc = sum(len(b.get("secciones") or []) for b in leg.get("cierre") or [])
    mal += sum(len(b["secciones"]) for b in D["cierre"]) != nc
    ok(mal == 0, f"secciones {ns} (título y orden) · filas {nf} · cierre {nc} secciones = las del PDF (difieren {mal})"
       f" · {nfl} piezas en orden de flujo")
    return leg


def titulos_en_pdf(D, paginas):
    """Los títulos de sección aparecen en el texto del PDF, en orden (lo que el PDF dibuja de verdad)."""
    import flujo_produccion as FP
    todo = re.sub(r"\s+", " ", " ".join(paginas))
    pos = hallados = total = 0
    faltan = []
    for P in D["piezas"]:
        for S in secciones(P):
            t = _txt(S.get("t"))
            if t and P.get("flujo"):       # el layout nuevo escribe «Clips superimportantes» (FP.visible)
                t = _txt(FP.visible(FP._sin_tags(S.get("t"))))
            if not t:
                continue
            total += 1
            i = todo.find(t[:40], pos)
            if i >= 0:
                hallados += 1
                pos = i
            else:
                faltan.append(f"{P['id']} «{t[:40]}»")
    ok(hallados == total, f"títulos de sección en el texto del PDF, en orden: {hallados}/{total}"
       + (f" · faltan {faltan[:4]}" if faltan else ""))


def botones_vs_pdf(r, D, banco):
    bt = _botones(D)
    bj = [(tp, c) for tp, c, _ in bt]
    sin_ruta = [((COLOR_FLUJO if fl else COLOR)[tp], c) for tp, c, fl in bt if tp != "ruta"]
    n = {k: sum(1 for tp, _ in bj if tp == k) for k in ("nano", "veo", "bloque", "ruta")}
    print(f"   ··  botones: {n['nano']} naranja (Nanobanana + imagen) · {n['veo']} morado Veo · {n['bloque']} morado "
          f"bloque · {n['ruta']} ruta  —  renglones del PDF: {len(r.renglones)}")
    dif = [i for i, (a, b) in enumerate(zip(sin_ruta, r.renglones)) if a != b]
    ok(len(sin_ruta) == len(r.renglones) and not dif,
       f"texto de cada botón == texto que copian los renglones del PDF (mismo orden y color): "
       f"{len(sin_ruta) - len(dif)}/{len(r.renglones)}" + (f" · primera diferencia #{dif[0]}" if dif else ""))
    rutas = [c for tp, c in bj if tp == "ruta"]
    ok(all(Path(c).is_absolute() and Path(c).is_relative_to(banco) for c in rutas),
       f"botones de ruta = ruta absoluta en {banco.name} ({len(rutas)})")
    return bj, n


def cuadros(D):
    gen = gen3 = bco = bco1 = blq = blq1 = 0
    rotas = sin_motivo = 0
    for P in D["piezas"]:
        for S in secciones(P):
            T = S.get("tabla") or {}
            if T.get("modo") != "plano":
                continue
            broll = _txt(S.get("t")).startswith("B-ROLL")
            for F in T["filas"]:
                cs = F.get("cuadros") or []
                rotas += sum(1 for c in cs if c["k"] not in D["imgs"])
                ultima = F["celdas"][-1]
                es_banco = any(p.get("tipo") == "ruta" for p in ultima) \
                    or _txt(ultima[0]["h"] if ultima else "").upper().startswith("DEL BANCO")
                if es_banco:
                    bco += 1
                    bco1 += len(cs) == 1
                    quiere = 1
                elif broll:
                    gen += 1
                    gen3 += len(cs) == 3
                    quiere = 3
                else:
                    blq += 1
                    blq1 += len(cs) == 1
                    quiere = 1
                sin_motivo += len(cs) != quiere and not F.get("falta")
    img_mal = sum(1 for v in D["imgs"].values() if not re.match(r"^data:image/jpeg;base64,[A-Za-z0-9+/=]+$", v))
    ok(rotas == 0 and img_mal == 0, f"cuadros: todas las claves están en imgs ({len(D['imgs'])} imágenes, data URI JPG)")
    sin = D["stats"].get("sin_cuadro_lista") or []
    print(f"   ··  b-roll a generar con 3 cuadros: {gen3}/{gen} · DEL BANCO con 1: {bco1}/{bco} · bloques con 1: {blq1}/{blq}"
          f" · filas sin cuadro: {len(sin)}")
    for x in sin:
        print(f"         sin cuadro → {x}")
    ok(sin_motivo == 0, f"toda fila con menos cuadros de los debidos dice por qué (sin motivo: {sin_motivo})")
    return gen, gen3, bco, bco1, blq, blq1


# ───────────────────────────── 6 · navegador ─────────────────────────────

def _ctx(br, **kw):
    """Contexto de Chromium SIN red: el .html se abre como archivo (file://, como lo abre Leandro con doble clic) y todo
    lo que no sea file:/data: se corta (la fuente de Google cae a la del sistema) → prueba que anda offline. 07-11: con
    un http.server local el .html de 8,9 MB llegaba cortado (ERR_CONNECTION_RESET, ¿el antivirus?) y `goto` no volvía."""
    ctx = br.new_context(**kw)
    ctx.grant_permissions(["clipboard-read", "clipboard-write"])
    ctx.route(re.compile(r"^(?!file:|data:)"), lambda r: r.abort())
    return ctx


def navegador(tmp, htmls, HP):
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # noqa: BLE001
        print(f"   ··  sin playwright ({e}) → pasada del navegador salteada")
        return
    caps = tmp / "capturas"
    caps.mkdir(exist_ok=True)
    (tmp / "visor.html").write_text(HP.envolver(HP.PLANTILLA.read_text(encoding="utf-8")), encoding="utf-8")
    (tmp / "otro.html").write_text("<!doctype html><title>x</title><p>nada</p>", encoding="utf-8")
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for html, esperado in htmls:
            t = html.stem
            print(f"  · navegador {html.name}")
            ctx = _ctx(br, viewport={"width": 400, "height": 860}, color_scheme="light")
            pg = ctx.new_page()
            errores = []
            pg.on("pageerror", lambda e: errores.append(str(e)))
            pg.on("console", lambda m: errores.append(m.text) if m.type == "error" and not re.search(
                r"fonts\.g|favicon", (m.location or {}).get("url", "")) else None)   # sin internet: cae la fuente
            pg.goto(html.as_uri())
            pg.wait_for_selector(".pieza")
            dib = [(x["tipo"], x["texto"]) for x in pg.evaluate("window.__produccion.botones()")]
            ok(dib == esperado, f"botones dibujados = JSON ({len(dib)}/{len(esperado)})")
            cuenta = pg.evaluate("""() => ({nano: document.querySelectorAll('.copiar.t-nano').length,
                veo: document.querySelectorAll('.copiar.t-veo').length,
                bloque: document.querySelectorAll('.copiar.t-bloque').length,
                ruta: document.querySelectorAll('.copiar.t-ruta').length,
                imgs: document.querySelectorAll('#app img').length,
                chips: document.querySelectorAll('#indice .chip').length})""")
            print(f"   ··  dibujado: {cuenta}")
            ancho = pg.evaluate("() => [document.documentElement.scrollWidth, window.innerWidth]")
            ok(ancho[0] <= ancho[1], f"400 px: sin scroll horizontal (scrollWidth {ancho[0]} ≤ {ancho[1]})")
            pg.screenshot(path=str(caps / f"{t}-400-arriba.png"))
            fila = pg.locator(".planos .fila").nth(1)
            fila.scroll_into_view_if_needed()
            fila.screenshot(path=str(caps / f"{t}-400-fila.png"))
            # clic → portapapeles, uno de cada tipo + varios más
            botones = pg.locator("#app .copiar:not(.t-ref)")   # 07-11: «Copiar ruta» del frasco no es un prompt
            idx = {}
            for i, (tp, _) in enumerate(dib):
                idx.setdefault(tp, i)
            elegidos = sorted(set(idx.values()) | set(range(0, len(dib), max(1, len(dib) // 8))))
            bien = 0
            for i in elegidos:
                b = botones.nth(i)
                b.scroll_into_view_if_needed()
                b.click()
                pg.wait_for_function("(b) => b.textContent !== b.dataset.txt", arg=b.element_handle(), timeout=3000)
                leido = pg.evaluate("() => navigator.clipboard.readText()")
                bien += (leido == dib[i][1] and b.text_content() == "Copiado")
            ok(bien == len(elegidos), f"clic → portapapeles == texto del botón y «Copiado»: {bien}/{len(elegidos)}"
               f" (tipos {sorted(idx)})")
            # respaldo: writeText rechaza → selección + execCommand('copy')
            pg.evaluate("() => navigator.clipboard.writeText('centinela')")
            pg.evaluate("() => { navigator.clipboard.writeText = () => Promise.reject(new Error('no')); }")
            i = idx.get("veo", 0)
            b = botones.nth(i)
            b.scroll_into_view_if_needed()
            pg.wait_for_timeout(1500)                 # que vuelva a decir «Copiar»
            b.click()
            pg.wait_for_function("(b) => b.textContent !== b.dataset.txt", arg=b.element_handle(), timeout=3000)
            leido = pg.evaluate("() => navigator.clipboard.readText()")
            ok(leido == dib[i][1] and b.text_content() == "Copiado",
               "respaldo execCommand('copy') (writeText rechazado): copia el mismo texto")
            prog = pg.text_content("#progreso")
            pg.reload()
            pg.wait_for_selector(".pieza")
            ok(pg.text_content("#progreso") == prog and pg.locator(".copiar.hecho").count() >= len(elegidos) - 2,
               f"marcas de copiado tras recargar: «{prog}»")
            ok(not errores, f"sin errores de consola ({errores[:2]})")
            pg.set_viewport_size({"width": 1280, "height": 900})
            ancho = pg.evaluate("() => [document.documentElement.scrollWidth, window.innerWidth]")
            ok(ancho[0] <= ancho[1], f"1280 px: sin scroll horizontal ({ancho[0]} ≤ {ancho[1]})")
            pg.screenshot(path=str(caps / f"{t}-1280-arriba.png"))
            ctx.close()
            # tema oscuro (sistema) y el botón que lo pisa
            ctx = _ctx(br, viewport={"width": 400, "height": 860}, color_scheme="dark")
            pg = ctx.new_page()
            pg.goto(html.as_uri())
            pg.wait_for_selector(".pieza")
            fondo = pg.evaluate("() => getComputedStyle(document.body).backgroundColor")
            ok(fondo == "rgb(17, 20, 19)", f"oscuro del sistema: fondo de token {fondo}")
            pg.locator(".planos .fila").nth(1).screenshot(path=str(caps / f"{t}-400-fila-oscuro.png"))
            pg.click("#b-tema")                        # auto → claro
            fondo = pg.evaluate("() => getComputedStyle(document.body).backgroundColor")
            ok(fondo == "rgb(255, 255, 255)", f"botón de tema → claro pisa al sistema oscuro ({fondo})")
            ctx.close()
        # visor: la plantilla sin datos + soltar el .html
        html = htmls[-1][0]
        ctx = _ctx(br, viewport={"width": 400, "height": 860})
        pg = ctx.new_page()
        errores = []
        pg.on("pageerror", lambda e: errores.append(str(e)))
        pg.goto((tmp / "visor.html").as_uri())
        ok(pg.is_visible("#visor") and not pg.is_visible("#app"), "visor sin datos: se ve la zona para soltar")
        pg.set_input_files("#archivo", str(tmp / "otro.html"))
        pg.wait_for_function("() => document.querySelector('#error').textContent.length > 0", timeout=5000)
        ok(True, f"visor: un .html cualquiera → «{pg.text_content('#error')[:60]}…»")
        pg.set_input_files("#archivo", str(html))
        pg.wait_for_selector(".pieza", timeout=15000)
        n = pg.locator("#app .copiar:not(.t-ref)").count()
        ok(n == len(htmls[-1][1]) and not errores, f"visor: abre {html.name} con sus {n} botones")
        pg.screenshot(path=str(caps / "visor-abierto.png"))
        ctx.close()
        br.close()
    print(f"   ··  capturas en {caps}")


# ───────────────────────────── fábrica: PRODUCCIÓN ─────────────────────────────

def fabrica_produccion(tmp):
    print("  · fabrica._copiar_produccion con carpetas temporales")
    d = tmp / "fabrica"
    shutil.rmtree(d, ignore_errors=True)
    (d / "dl").mkdir(parents=True)
    (d / "prod").mkdir()
    (d / "_fabrica").mkdir()
    os.environ["FABRICA_DIR"] = str(d / "_fabrica")
    sys.path.insert(0, str(E / "scripts"))
    import importlib
    import fabrica as FAB
    FAB = importlib.reload(FAB)
    pdf = d / "dl" / "MENTRA-H99-PRODUCCION.pdf"
    for suf, txt in ((".pdf", "pdf 1"), (".md", "md 1"), (".html", "html 1")):
        pdf.with_suffix(suf).write_text(txt, encoding="utf-8")
    t = SimpleNamespace(copia=d / "prod", pdf=pdf, fuente=d / "dl" / "_pdf-h99-produccion.json")
    st = {"copias": {}}
    antes = {str(p).lower(): FAB._hash([p]) for p in FAB._gemelos(pdf) if p.exists()}
    r = FAB._copiar_produccion(t, st, antes)
    ok((d / "prod" / pdf.with_suffix(".html").name).is_file(), f"1.ª vez: copia el .html también («{r}»)")
    antes = {str(p).lower(): FAB._hash([p]) for p in FAB._gemelos(pdf) if p.exists()}
    pdf.with_suffix(".html").write_text("html 2", encoding="utf-8")
    r = FAB._copiar_produccion(t, st, antes)
    ok((d / "prod" / pdf.with_suffix(".html").name).read_text(encoding="utf-8") == "html 2"
       and any((d / "prod" / "_backup").glob("*.html")), f"regenerado sin cambios a mano: lo pisa con respaldo («{r}»)")
    (d / "prod" / pdf.with_suffix(".html").name).write_text("html tocado a mano", encoding="utf-8")
    antes = {str(p).lower(): FAB._hash([p]) for p in FAB._gemelos(pdf) if p.exists()}
    pdf.with_suffix(".html").write_text("html 3", encoding="utf-8")
    r = FAB._copiar_produccion(t, st, antes)
    ok((d / "prod" / pdf.with_suffix(".html").name).read_text(encoding="utf-8") == "html tocado a mano"
       and r.startswith("⚠"), f".html cambiado a mano en PRODUCCIÓN: NO lo pisa («{r[:70]}…»)")


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tandas", nargs="*", help="h70 h71 … (por defecto, las de la línea de base)")
    ap.add_argument("--tmp", default=str(Path(tempfile.gettempdir()) / "test_html_produccion"))
    ap.add_argument("--sin-navegador", action="store_true")
    ap.add_argument("--rebase", action="store_true", help="reescribe la línea de base del PDF con lo de hoy")
    a = ap.parse_args(argv)
    tmp = Path(a.tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    base = json.loads(BASE.read_text(encoding="utf-8")) if BASE.is_file() else {"tandas": {}}
    tandas = [t.lower() for t in a.tandas] or sorted(base.get("tandas") or {}) or ["h72"]
    t_ini = time.time()

    print("· py_compile")
    hp = Path(os.environ["HTML_PRODUCCION_DIR"]) / "html_produccion.py" if os.environ.get("HTML_PRODUCCION_DIR") \
        else E / "scripts/pdf/html_produccion.py"
    def _de(nombre, defecto):         # el módulo que se va a usar (una copia en desarrollo ya importada, si la hay)
        m = sys.modules.get(nombre)
        return Path(m.__file__) if m is not None and getattr(m, "__file__", None) else defecto
    for f in (_de("pdf_auditoria", E / "pdf_auditoria.py"), hp, E / "scripts/pdf/fabrica.py",
              _de("legible", E / "scripts/pdf/legible.py"), _de("pdf_flujo", E / "scripts/pdf/pdf_flujo.py"),
              _de("flujo_produccion", E / "scripts/pdf/flujo_produccion.py"), E / "scripts/pdf/frames_clave.py",
              Path(__file__)):
        try:
            py_compile.compile(str(f), doraise=True, cfile=str(tmp / "pyc" / (f.stem + ".pyc")))
            ok(True, f.name)
        except (py_compile.PyCompileError, OSError) as e:
            ok(False, f"{f.name}: {e}")

    import pdf_auditoria as PA
    import legible as L
    import html_produccion as HP
    print(f"  (html_produccion: {HP.__file__} · pdf_auditoria: {PA.__file__})")
    shas = {t: _sha(config_real(t)) for t in tandas}
    htmls = []
    for t in tandas:
        print(f"· {t.upper()}")
        r = armar(PA, t, tmp)
        print(f"   ··  build {r.seg:.1f} s · PDF {len(r.paginas)} páginas")
        contra_base(t, r, base, a.rebase)
        if not ok(r.D is not None, f".html por el enganche de pdf_auditoria.build → {r.html}"):
            print("     " + r.errores[-800:])
            continue
        estructura(PA, L, t, r.D)
        titulos_en_pdf(r.D, r.paginas)
        bj, _ = botones_vs_pdf(r, r.D, HP.BANCO)
        cuadros(r.D)
        mb = r.html.stat().st_size / 1e6
        ok(mb < 25, f"peso del .html {mb:.1f} MB")
        htmls.append((r.html, bj))
    for t in tandas:
        ok(_sha(config_real(t)) == shas[t], f"config real {config_real(t).name} sin cambios (sha256 {shas[t][:12]}…)")
    if a.rebase:
        BASE.write_text(json.dumps(base, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
        print(f"→ {BASE}")
    fabrica_produccion(tmp)
    if htmls and not a.sin_navegador:
        print("· navegador")
        navegador(tmp, htmls[-2:], HP)
    print(f"\n{'VERDE' if not FALLAS else 'ROJO'} · {len(FALLAS)} fallas · {time.time() - t_ini:.0f} s · tmp {tmp}")
    for f in FALLAS:
        print("   XX  " + f)
    return 1 if FALLAS else 0


if __name__ == "__main__":
    sys.exit(main())
