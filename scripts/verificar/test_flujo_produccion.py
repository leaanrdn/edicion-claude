# -*- coding: utf-8 -*-
"""Batería del LAYOUT NUEVO del doc de producción (`scripts/pdf/flujo_produccion.py` + `scripts/pdf/pdf_flujo.py`, 07-11).

    python scripts/verificar/test_flujo_produccion.py                  # todo; arma h70 y h73 en %TEMP%
    python scripts/verificar/test_flujo_produccion.py h72              # arma ésa (la clasificación mira siempre h70-h73)
    python scripts/verificar/test_flujo_produccion.py --rapido         # sin armar PDFs (pieza / legible / compile)
    python scripts/verificar/test_flujo_produccion.py --tmp <carpeta>  # dónde arma (nunca adentro de Downloads)

Python: `.venv-voz\\Scripts\\python.exe -P` (reportlab + fitz + numpy). Sale con 1 si algo falla.

Leandro 07-11 aprobó el rediseño (`Main.dc.html`): cada pieza de producción en el ORDEN EN QUE SE GENERA — «El video,
en orden» y el «Orden de trabajo» (cada imagen y, enseguida, los bloques que salen de ella; madre = cuadro verde con su
número, derivada = cuadro con borde). ⛔ SE CORRE DESPUÉS DE TOCAR `pdf_auditoria.py` (build / _piezas_flujo /
_renglones), `legible.py`, `flujo_produccion.py` o `pdf_flujo.py`. NUNCA toca lo real: lee los configs de `analisis/`
(sha256 antes/después) y arma copias con `out` en la carpeta temporal y el .html apagado (el .html lo mide
`test_html_produccion.py`).

Qué mide:
  1. clasificación de la fábrica (h70-h73, cerradas): 22 piezas con el layout nuevo y 4 con el de siempre (las VO
     sobre b-roll: H70 c2, H70 c5, H72 c1, H72 c3), cada una con su motivo; ninguna candidata cae por ValueError.
     Además H70 c2 en bloques de 10 s (su config aparte): layout nuevo, 1 madre + 6 derivadas.
  2. orden de trabajo de TODAS las piezas nuevas: pasos 1..N, cada familia arranca por su madre, cada bloque una sola
     vez y debajo de la imagen que lleva, guión 1..N. Casos fijos: H70 c4 = 4 madres + 3 derivadas (Frasco →
     Frascocuenta → Frascoserio → Frascolink → Ventilador → Nube → Ginkgo) · H73 c4 = 1 madre + 4 derivadas.
  3. numeración: la tabla de BLOQUES partida en dos (por pasos) → `legible._guion`, el resto de `legible` (b-roll «va
     en el BLOQUE n») y `pieza()` salen IGUAL que sin partir (antes del arreglo volvía a contar desde 1).
  4. Omni: la pieza con `"omni": {doc, nota}` = cabecera + aviso + nota; sin familias ni copias; su fila del índice
     dice «Va en Google Omni: <archivo>»; el .md trae el aviso.
  5. espía en `_renglones` (build de h70 / h73): los textos de las franjas de copia = `orden_copias(p)` uno a uno, en
     naranja #E35D00 (imagen) / violeta #7A00E6 (bloque, Veo) y a ≤ 4,125 pt; las piezas viejas del MISMO doc, con
     `copias_seccion` y sus colores de siempre (#FF6A00 / #8B00FF); sin «~~ flujo:» en la salida; el .md con los
     pasos en el mismo orden que el PDF.
  6. un config que NO es de producción (h39-broll, h70-10s-omni) sale IDÉNTICO al motor de antes
     (`_backup-motor/2026-11-07-diseno-doc/`): páginas, texto por página, píxeles a 72 dpi y .md byte a byte. Sin el
     backup, se saltea (no es falla).
  7. py_compile + LF de lo tocado; los configs reales no cambiaron.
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
import subprocess
import sys
import tempfile
import time
from pathlib import Path

E = Path(__file__).resolve().parents[2]                     # el motor (el real o una copia de staging)
DATOS = Path(os.environ.get("EDICION_DATOS") or (E if (E / "analisis").is_dir()
                                                  else Path.home() / "Downloads" / "EdicionClaude"))
BK = DATOS / "_backup-motor" / "2026-11-07-diseno-doc"      # el motor de ANTES del rediseño (sólo lo tocado)
for _p in (E / "scripts" / "comun", E / "scripts" / "pdf", E):
    sys.path.insert(0, str(_p))

TANDAS = ("h70", "h71", "h72", "h73")
VIEJAS = ["H70 · c2", "H70 · c5", "H72 · c1", "H72 · c3"]
H70C4 = ["Frasco", "Frascocuenta", "Frascoserio", "Frascolink", "Ventilador", "Nube", "Ginkgo"]
H73C4 = ["Lucia", "Luciacuenta", "Luciacafe", "Luciagarantia", "Luciaboton"]
NUEVO = {"nano": "e35d00", "veo": "7a00e6", "bloque": "7a00e6"}
VIEJO = {"nano": "ff6a00", "veo": "8b00ff", "bloque": "8b00ff"}
TOPE = 5.5 * 0.75                                            # cuerpo de la franja en la spec (5,5 px)
NO_PROD = ("_pdf-h39-broll.json", "_pdf-h70-10s-omni.json")
TOCADOS = ("pdf_auditoria.py", "scripts/pdf/legible.py", "scripts/pdf/flujo_produccion.py", "scripts/pdf/pdf_flujo.py",
           "scripts/verificar/test_flujo_produccion.py")

FALLAS = []


def ok(cond, msg):
    print(("   ok  " if cond else "   XX  ") + msg)
    if not cond:
        FALLAS.append(msg)
    return cond


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _plano(s):
    return re.sub(r"\s+", " ", str(s or "")).strip()


def config_real(t):
    return DATOS / "analisis" / f"_pdf-{t}-produccion.json"


def cargar(t):
    return json.loads(config_real(t).read_text(encoding="utf-8"))


@contextlib.contextmanager
def callado():
    so, se = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(so), contextlib.redirect_stderr(se):
        yield so, se


def _imgs(p):
    return [f["nombre"] for fam in p["familias"] for f in fam["filas"] if f["tipo"] == "imagen"]


def _resumen(p):
    """Lo que tiene que dar igual entre dos armados de la misma pieza."""
    return (p["datos"], [(g["n"], g["imagen"], g["parte"], g["dur"], g["habla"]) for g in p["guion"]],
            [(f["tipo"], f.get("nombre"), f.get("n"), f.get("paso"), f.get("es_madre")) for fam in p["familias"]
             for f in fam["filas"]])


# ───────────────────────────── 1 · clasificación ─────────────────────────────

def clasificacion(FP, Ls):
    print("\n── 1 · fábrica h70-h73: layout nuevo / de siempre")
    nuevas, viejas = [], []
    for t in TANDAS:
        for v in Ls[t]["videos"]:
            m = FP.motivo_viejo(v)
            (viejas if m else nuevas).append((v["n"], m))
    ok(len(nuevas) == 22 and len(viejas) == 4, f"{len(nuevas)} piezas con el layout nuevo y {len(viejas)} con el de "
                                                "siempre (22 / 4)")
    ok([n for n, _ in viejas] == VIEJAS, f"las de siempre = {VIEJAS}")
    ok(all(m.startswith("sin BLOQUES DE PRODUCCIÓN ni PROMPT DE IMAGEN") for _, m in viejas),
       "su motivo: «sin BLOQUES DE PRODUCCIÓN ni PROMPT DE IMAGEN» (VO sobre b-roll), ninguna por ValueError")
    for n, m in viejas:
        print(f"        de siempre: {n} — {m}")
    return [n for n, _ in nuevas]


# ───────────────────────────── 2 · orden de trabajo ─────────────────────────────

def orden_de_trabajo(FP, Ls, nuevas):
    print("\n── 2 · orden de trabajo")
    malas = []
    piezas = {}
    for t in TANDAS:
        for v in Ls[t]["videos"]:
            if v["n"] not in nuevas:
                continue
            p = piezas[v["n"]] = FP.pieza(v)
            n_guion = [g["n"] for g in p["guion"]]
            img_de = {g["n"]: g["imagen"] for g in p["guion"]}
            pasos, vistos, actual, debajo, familia = [], [], None, True, True
            for fam in p["familias"]:
                f0 = fam["filas"][0]
                familia &= (f0["tipo"] == "imagen" and f0["es_madre"] and f0["nombre"] == fam["madre_nombre"]
                            and sum(1 for f in fam["filas"] if f.get("es_madre")) == 1)
                for f in fam["filas"]:
                    if f["tipo"] == "imagen":
                        actual = f["nombre"]
                        pasos.append(f["paso"])
                        familia &= f["madre_n"] == fam["madre_n"]
                    else:
                        vistos.append(f["n"])
                        debajo &= img_de.get(f["n"]) == actual
            todo = (n_guion == list(range(1, len(n_guion) + 1)) and sorted(vistos) == n_guion
                    and pasos == list(range(1, len(pasos) + 1)) and debajo and familia
                    and p["datos"]["bloques"] == len(n_guion)
                    and p["datos"]["madres"] + p["datos"]["derivadas"] == len(pasos))
            if not todo:
                malas.append(v["n"])
    ok(not malas, f"{len(piezas)} piezas: pasos 1..N, familia = madre primero, cada bloque una vez y debajo de su "
                  "imagen, guión 1..N" + (f" — fallan: {malas}" if malas else ""))
    a, b = piezas["H70 · c4"], piezas["H73 · c4"]
    ok(_imgs(a) == H70C4 and (a["datos"]["madres"], a["datos"]["derivadas"]) == (4, 3),
       f"H70 c4: 4 madres + 3 derivadas, {' → '.join(_imgs(a))}")
    ok(_imgs(b) == H73C4 and (b["datos"]["madres"], b["datos"]["derivadas"]) == (1, 4),
       f"H73 c4: 1 madre + 4 derivadas, {' → '.join(_imgs(b))}")
    der = [f for fam in a["familias"] for f in fam["filas"] if f["tipo"] == "imagen" and not f["es_madre"]]
    ok([(f["nombre"], f["madre_nombre"]) for f in der] == [("Frascocuenta", "Frasco"), ("Frascoserio", "Frasco"),
                                                          ("Frascolink", "Frasco")],
       "H70 c4: las 3 derivadas cuelgan de Frasco (madre 1)")
    c10 = DATOS / "analisis" / "_pdf-h70-c2-10s-produccion.json"
    if c10.is_file():
        import legible as LG
        with callado():
            w = LG.legible(json.loads(c10.read_text(encoding="utf-8")))["videos"][0]
        p = FP.pieza(w) if FP.usa_flujo(w) else None
        ok(p is not None and (p["datos"]["madres"], p["datos"]["derivadas"], p["datos"]["bloques"]) == (1, 6, 6)
           and [g["n"] for g in p["guion"]] == list(range(1, 7)),
           "H70 c2 de 10 s (config aparte): layout nuevo, 1 madre + 6 derivadas, 6 bloques"
           + (f" — {p['datos']}" if p else " — no entra"))
    return piezas


# ───────────────────────────── 3 · numeración con la tabla partida ─────────────────────────────

def numeracion(FP, LG, crudo70):
    print("\n── 3 · numeración: tabla de BLOQUES partida en dos")
    v0 = next(v for v in crudo70["videos"] if v["n"] == "H70 · c4")
    j = next(i for i, s in enumerate(v0["secciones"]) if str(s.get("t", "")).startswith(FP.T_BLOQUES))
    filas = v0["secciones"][j]["tabla"]["rows"]
    a, b = copy.deepcopy(v0["secciones"][j]), copy.deepcopy(v0["secciones"][j])
    a["tabla"]["rows"], b["tabla"]["rows"] = filas[:3], filas[3:]
    v1 = copy.deepcopy(v0)
    v1["secciones"][j:j + 1] = [a, b]
    g0, g1 = LG._guion(v0["secciones"]), LG._guion(v1["secciones"])
    ok([n for n, _ in g1] == list(range(1, len(filas) + 1)) and g1 == g0,
       f"legible._guion partida → {[n for n, _ in g1]}, igual que sin partir")
    with callado():
        w0 = LG.legible({**crudo70, "videos": [v0]})["videos"][0]
        w1 = LG.legible({**crudo70, "videos": [v1]})["videos"][0]

    def sin_b(w):
        return json.dumps([s for s in w["secciones"] if not str(s.get("t", "")).startswith(FP.T_BLOQUES)],
                          ensure_ascii=False, sort_keys=True)

    def filas_b(w):
        return [r for s in w["secciones"] if str(s.get("t", "")).startswith(FP.T_BLOQUES) for r in s["tabla"]["rows"]]
    ok(sin_b(w0) == sin_b(w1), "legible: el resto de la pieza (b-roll «va en el BLOQUE n», guión) sale igual")
    ok(filas_b(w0) == filas_b(w1) and all(FP.num_bloque(r[0]) == i for i, r in enumerate(filas_b(w1), 1)),
       "legible: las filas de BLOQUES (n.º grande en la casilla) iguales, 1..N")
    p0, p1 = FP.pieza(w0), FP.pieza(w1)
    ok(_resumen(p0) == _resumen(p1), "pieza(): con la tabla partida da lo mismo (guión, familias, pasos)")
    leg_bk = BK / "scripts" / "pdf" / "legible.py"
    if leg_bk.is_file():
        import importlib.util
        spec = importlib.util.spec_from_file_location("legible_antes", leg_bk)
        LB = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(LB)
        antes = [n for n, _ in LB._guion(v1["secciones"])]
        print(f"        el legible de antes daba {antes} (por eso el arreglo)")


# ───────────────────────────── 4 · Omni ─────────────────────────────

def omni(FP, PA, LG, crudo70, tmp, armar):
    print("\n── 4 · pieza en Google Omni")
    doc, nota = "Downloads/PRUEBA-OMNI.pdf", "Nota de prueba: todo sale de ese doc."
    c2 = copy.deepcopy(next(v for v in crudo70["videos"] if v["n"] == "H70 · c2"))
    c4 = next(v for v in crudo70["videos"] if v["n"] == "H70 · c4")
    c2["omni"] = {"doc": doc, "nota": nota}
    cfg = {**crudo70, "videos": [c2, c4]}
    with callado():
        L = LG.legible(cfg)
    p = FP.pieza(L["videos"][0])
    ok(FP.usa_flujo(L["videos"][0]) and p["omni"] == {"doc": doc, "nota": nota} and not p["familias"]
       and not p["guion"] and FP.orden_copias(p) == [], "pieza(): omni = aviso + nota, sin familias, guión ni copias")
    if not armar:
        return
    viejas = [t for s in L["videos"][0]["secciones"] for _tipo, t in FP.copias_seccion(s)]
    r = armar(cfg, tmp / "omni.pdf")
    if r is None:
        return
    todo = " ".join(r.paginas)
    ok(_plano(f"Va en Google Omni: {doc}") in todo and _plano(nota) in todo, "PDF: «Va en Google Omni: <doc>» + la nota")
    ok(_plano(f"Va en Google Omni: {Path(doc).name}") in r.paginas[0], "índice: la fila dice «Va en Google Omni: "
                                                                       f"{Path(doc).name}»")
    titulos = [_plano(s["t"])[:30] for s in L["videos"][0]["secciones"] if not str(s["t"]).startswith("REFERENCIA")]
    pag = next((x for x in r.paginas[1:] if _plano(f"Va en Google Omni: {doc}") in x), "")
    tramo = pag.split("H70 · c4")[0]
    ok(not any(t in tramo for t in titulos), "la pieza omni no dibuja sus secciones (" + " · ".join(titulos)[:80] + ")")
    ok(viejas and not set(viejas) & {t for _c, t, _f in r.renglones}, f"ninguno de sus {len(viejas)} prompts de b-roll "
                                                                   "aparece en una franja de copia")
    ok(f"**Va en Google Omni:** `{doc}` — {nota}" in r.md, ".md: «**Va en Google Omni:** `<doc>` — <nota>»")


# ───────────────────────────── 5 · espía en _renglones ─────────────────────────────

def hacer_armar(PA, nombres_pdf):
    def armar(cfg, out_pdf):
        import fitz
        cfg = copy.deepcopy(cfg)
        cfg["out"], cfg["html"] = str(out_pdf), False
        cfg["html_cache"] = str(Path(out_pdf).parent / "_cache_html")
        for x in (out_pdf, out_pdf.with_suffix(".md")):
            x.unlink(missing_ok=True)
        renglones = []
        orig = PA._renglones

        def espia(txt, ancho, color):
            r = orig(txt, ancho, color)
            ps = [q for q in r if hasattr(q, "text")]
            if ps:
                renglones.append((color.hexval().lower().replace("0x", ""), txt, ps[0].style.fontSize))
            return r
        PA._renglones = espia
        t0 = time.time()
        try:
            with callado() as (so, se):
                PA.build(cfg)
        except Exception as e:  # noqa: BLE001
            ok(False, f"build de {out_pdf.name}: {type(e).__name__}: {e}")
            return None
        finally:
            PA._renglones = orig
        with fitz.open(out_pdf) as d:
            paginas = [_plano(pg.get_text()) for pg in d]
        nombres_pdf.append(out_pdf)
        md = out_pdf.with_suffix(".md")
        return type("R", (), {"renglones": renglones, "paginas": paginas, "salida": so.getvalue(),
                              "errores": se.getvalue(), "seg": time.time() - t0,
                              "md": md.read_text(encoding="utf-8") if md.is_file() else ""})
    return armar


def _pasos_md(md):
    """{pieza: [nombre de cada «#### Paso k · … — <nombre> (Nanobanana)»]} en el orden del .md."""
    out, actual = {}, None
    for ln in md.splitlines():
        m = re.match(r"## (H\d+ · c\d+) · ", ln)
        if m:
            actual = m.group(1)
        m = re.match(r"#### Paso (\d+) · .* — (.+) \(Nanobanana\)$", ln)
        if m and actual:
            out.setdefault(actual, []).append(m.group(2))
    return out


def espia(FP, PA, LG, t, tmp, armar):
    print(f"\n── 5 · {t}: franjas de copia (espía en _renglones) + .md")
    crudo = cargar(t)
    with callado():
        L = LG.legible(crudo)
        piezas = PA._piezas_flujo(L, avisar=False)
    esperado, viejas = [], []
    for v in L["videos"]:
        p = piezas.get(id(v))
        if p is not None:
            esperado += [(NUEVO[tp], tx) for tp, tx in FP.orden_copias(p)]
        else:
            viejas.append(v["n"])
            for s in v.get("secciones") or []:
                esperado += [(VIEJO[tp], tx) for tp, tx in FP.copias_seccion(s)]
    r = armar(crudo, tmp / f"{t}.pdf")
    if r is None:
        return
    vistos = [(c, tx) for c, tx, _fs in r.renglones]
    k = next((i for i, (x, y) in enumerate(zip(vistos, esperado)) if x != y), min(len(vistos), len(esperado)))
    ok(vistos == esperado, f"{len(vistos)} franjas = orden_copias / copias_seccion, una a una y con su color"
                           + ("" if vistos == esperado else
                              f" — 1.ª distinta en {k}: PDF {vistos[k:k + 1]} · esperado {esperado[k:k + 1]}"[:400]))
    nuevas = [fs for c, _tx, fs in r.renglones if c in NUEVO.values()]
    n_n = sum(1 for c, *_ in r.renglones if c == NUEVO["nano"])
    n_v = sum(1 for c, *_ in r.renglones if c == NUEVO["veo"])
    ok(nuevas and max(nuevas) <= TOPE + 1e-6, f"layout nuevo: {n_n} naranjas #E35D00 + {n_v} violetas #7A00E6, cuerpo "
                                              f"≤ {TOPE} pt (máx {max(nuevas or [0]):.3f})")
    if viejas:
        n_old = sum(1 for c, *_ in r.renglones if c in VIEJO.values())
        ok(all(n in " ".join(r.paginas) for n in viejas),
           f"piezas de siempre en el mismo doc ({', '.join(viejas)}): se dibujan, {n_old} franjas #FF6A00/#8B00FF")
    ok("~~ flujo:" not in r.errores + r.salida, "ninguna pieza candidata vuelve al layout viejo («~~ flujo:»)")
    pasos = _pasos_md(r.md)
    malas = [v["n"] for v in L["videos"] if id(v) in piezas and not piezas[id(v)]["omni"]
             and pasos.get(v["n"]) != _imgs(piezas[id(v)])]
    ok(not malas and pasos, f".md: los pasos de {len(pasos)} piezas en el orden del PDF"
                            + (f" — distintos: {malas}" if malas else ""))
    print(f"        {len(r.paginas)} págs · {r.seg:.1f} s · {tmp / (t + '.pdf')}")


# ───────────────────────────── 6 · lo que no es de producción, idéntico ─────────────────────────────

CORRER = r'''
import json, sys
from pathlib import Path
motor, cfgp, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
sys.path[:0] = [str(p) for p in [motor, motor / "scripts" / "pdf"] + [Path(x) for x in sys.argv[4:]] if p.exists()]
import pdf_auditoria as PA
assert Path(PA.__file__).resolve().parent == motor.resolve(), PA.__file__
cfg = json.loads(cfgp.read_text(encoding="utf-8"))
cfg["out"], cfg["html"] = str(out), False
PA.build(cfg)
'''


def identico(tmp):
    print("\n── 6 · lo que NO es de producción sale idéntico al motor de antes")
    if not (BK / "pdf_auditoria.py").is_file():
        print(f"        salteado: no está el backup {BK}")
        return
    import fitz
    import numpy as np
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "HF_HUB_OFFLINE": "1", "PYTHONDONTWRITEBYTECODE": "1"}
    comun = [str(E / "scripts" / "pdf"), str(E / "scripts" / "comun")]
    for nombre in NO_PROD:
        cfgp = DATOS / "analisis" / nombre
        if not cfgp.is_file():
            print(f"        salteado: no está {cfgp}")
            continue
        outs = {}
        for rot, motor, resto in (("antes", BK, comun), ("ahora", E, comun[1:])):
            out = tmp / "identico" / rot / nombre.replace(".json", ".pdf")
            out.parent.mkdir(parents=True, exist_ok=True)
            r = subprocess.run([sys.executable, "-P", "-c", CORRER, str(motor), str(cfgp), str(out)] + resto,
                               cwd=str(DATOS), env=env, capture_output=True, text=True, encoding="utf-8",
                               errors="replace")
            if r.returncode or not out.is_file():
                ok(False, f"{nombre} ({rot}): no armó — {r.stderr.strip()[-300:]}")
                break
            outs[rot] = out
        else:
            a, b = (fitz.open(outs[x]) for x in ("antes", "ahora"))
            with a, b:
                txt = [_plano(p.get_text()) for p in a] == [_plano(p.get_text()) for p in b]
                px = len(a) == len(b) and all(
                    np.array_equal(np.frombuffer(pa.get_pixmap(dpi=72).samples, np.uint8),
                                   np.frombuffer(pb.get_pixmap(dpi=72).samples, np.uint8)) for pa, pb in zip(a, b))
                n = (len(a), len(b))
            md = outs["antes"].with_suffix(".md").read_bytes() == outs["ahora"].with_suffix(".md").read_bytes()
            ok(n[0] == n[1] and txt and px and md, f"{nombre}: {n[1]} págs, mismo texto, 0 píxeles distintos a 72 dpi, "
                                                   ".md byte a byte" + ("" if txt and px and md else
                                                                        f" (págs {n} texto {txt} px {px} md {md})"))


# ───────────────────────────── 7 · compile + LF ─────────────────────────────

def compilar(tmp):
    print("\n── 7 · py_compile + LF")
    for rel in TOCADOS:
        f = E / rel
        if not f.is_file():
            ok(False, f"falta {rel}")
            continue
        try:
            py_compile.compile(str(f), cfile=str(tmp / "_pyc" / (f.stem + ".pyc")), doraise=True)
            comp = True
        except py_compile.PyCompileError as e:
            comp = False
            print(e)
        ok(comp and b"\r\n" not in f.read_bytes(), f"{rel}: compila y es LF")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("tandas", nargs="*", default=["h70", "h73"])
    ap.add_argument("--rapido", action="store_true", help="sin armar PDFs")
    ap.add_argument("--tmp", default=str(Path(tempfile.gettempdir()) / "test_flujo_produccion"))
    a = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    tmp = Path(a.tmp).resolve()
    dl = (Path.home() / "Downloads").resolve()
    if tmp == dl or dl in tmp.parents or tmp == DATOS.resolve() or DATOS.resolve() in tmp.parents:
        sys.exit(f"--tmp {tmp} cae adentro de Downloads / EdicionClaude: no")
    tmp.mkdir(parents=True, exist_ok=True)
    print(f"motor: {E}\ndatos: {DATOS}\nsalida: {tmp}")

    import pdf_auditoria as PA
    import flujo_produccion as FP
    import legible as LG
    ok(Path(PA.__file__).resolve().parent == E and Path(FP.__file__).resolve().parent == E / "scripts" / "pdf"
       and Path(LG.__file__).resolve().parent == E / "scripts" / "pdf", "pdf_auditoria / flujo_produccion / legible "
                                                                          "son los de este motor")
    reales = sorted({config_real(t) for t in TANDAS + tuple(a.tandas)} | {DATOS / "analisis" / n for n in NO_PROD})
    sha0 = {p: _sha(p) for p in reales if p.is_file()}

    crudos = {t: cargar(t) for t in TANDAS}
    with callado():
        Ls = {t: LG.legible(crudos[t]) for t in TANDAS}
    nuevas = clasificacion(FP, Ls)
    orden_de_trabajo(FP, Ls, nuevas)
    numeracion(FP, LG, crudos["h70"])
    pdfs = []
    armar = None if a.rapido else hacer_armar(PA, pdfs)
    omni(FP, PA, LG, crudos["h70"], tmp, armar)
    if not a.rapido:
        for t in a.tandas:
            espia(FP, PA, LG, t, tmp, armar)
        identico(tmp)
    compilar(tmp)
    ok(all(_sha(p) == s for p, s in sha0.items()), f"los {len(sha0)} configs reales no cambiaron (sha256)")

    print("\n" + ("TODO VERDE" if not FALLAS else f"{len(FALLAS)} FALLA(S):\n  - " + "\n  - ".join(FALLAS)))
    return 1 if FALLAS else 0


if __name__ == "__main__":
    sys.exit(main())
