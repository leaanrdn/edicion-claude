# -*- coding: utf-8 -*-
"""eventual_tipografia.py — TEXTO DINÁMICO (= texto eventual) BIEN DE ENTRADA: letra A / letra B (Leandro 02-11).

Regla (reglas/SUBS-CARTELES-OVERLAYS.md § TEXTO DINÁMICO: TIPOGRAFÍA A y B; datos en `decisiones/eventual_tipografia_a.json`):
  · A = una de las 54 de `fonts/EventualA/`: UNA por video (todos sus textos dinámicos) y VARÍA en la tanda.
  · B = Instrument Serif Italic, SÓLO mezclada con la A en un texto de 2+ renglones REALES (un renglón o una palabra).
  · una sola letra (sin B, B en 1 renglón, todo-B) → A en MAYÚSCULAS.
  · mayúsculas «como el video» (SONIDO-QUE-NO-EXISTE): renglón A como se escribe · palabra A dentro de un renglón B en
    MAYÚS · la B en oración, nunca en MAYÚS. Nunca DM Serif.
La A la ELIGE el sistema (`prellenar_edicion.py` / `ficha_pieza.py --decisiones-auto` → `"eventual_a"` en la pieza del
`_edicion.json`, determinista: una A ya asignada no cambia). El editor escribe SÓLO el texto y marca la B con «_»:
`¿Y si el silencio\\n_no existiera?_` (renglón) · `_sin fuente_ EXTERNA.` (palabras). Lo aplican `texto_pantalla.py`,
`eventual_barra.py`, `textos_renglones.py` y LUMINA: sin gate que corrija después (Leandro 02-11).

CLI:
    python scripts/comun/eventual_tipografia.py <TANDA>                                  # la A de cada pieza
    python scripts/comun/eventual_tipografia.py <TANDA> --asignar [--piezas ad1,ad3] [--seco] [--incluir-editadas]
`--asignar` sólo da A a las piezas que no la tienen y NO tienen `edit/final.mp4` (lo editado/entregado sigue con su letra
de antes; `--incluir-editadas` = también esas, sólo si se re-editan enteras). Escribe con backup en `<TANDA>/_backup/`.
"""
import hashlib
import json
import re
import shutil
import sys
import time
from functools import lru_cache
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
DATOS = EDIC / "scripts" / "comun" / "decisiones" / "eventual_tipografia_a.json"
CLAVE = "eventual_a"                       # clave de la pieza en `_edicion.json` (ruta relativa a EDIC del archivo A)
ARCH_B = "InstrumentSerif-Italic.ttf"
# Proporciones MEDIDAS en la referencia (scripts/sonido_que_no_existe/armar_video.py, TITULOS): A en oración 92 px ·
# A en MAYÚS dentro de un renglón B 84 px · B 118 px; la A de ahí es Red Hat Display (08 de la lista).
REF_A = "fonts/EventualA/08-red_hat_display.ttf"
REF_A_PX, REF_A_MAYUS_PX, REF_B_PX = 92.0, 84.0, 118.0
ESC_A_MAYUS_EN_B = round(REF_A_MAYUS_PX / REF_A_PX, 3)      # 0,913
PASO = 11                                  # coprimo con 54: recorre la lista entera saltando de grupo
_ABRE = re.compile(r"^([¿¡\"«(*'“]*)_")
_CIERRA = re.compile(r"_([.,;:!?…\"»)*'”]*)$")


# ─────────────────────────────── datos ───────────────────────────────
@lru_cache(maxsize=1)
def datos():
    return json.loads(DATOS.read_text(encoding="utf-8"))


def lista_a():
    return sorted(datos()["tipografia_a"], key=lambda e: int(e["n"]))


def archivo_b():
    return datos()["tipografia_b"]["archivo"]


def ruta(archivo):
    """Ruta absoluta de un archivo de la lista (relativo a EDIC)."""
    p = Path(str(archivo))
    return p if p.is_absolute() else EDIC / p


def es_b(nombre):
    return bool(nombre) and Path(str(nombre)).name.casefold() == ARCH_B.casefold()


def es_dm_serif(nombre):
    return bool(nombre) and "dmserif" in re.sub(r"[\s_\-]", "", Path(str(nombre)).name.casefold())


def resolver_a(valor):
    """Entrada de la lista A para `valor` = ruta (rel./abs.), nombre de archivo, n.º o nombre de la letra. None si no es A."""
    if valor is None or str(valor).strip() == "":
        return None
    v = str(valor).strip()
    if v.isdigit():
        return next((e for e in lista_a() if int(e["n"]) == int(v)), None)
    nom = Path(v.replace("\\", "/")).name.casefold()
    for e in lista_a():
        if Path(e["archivo"]).name.casefold() == nom:
            return e
    vc = v.casefold()
    return next((e for e in lista_a() if e["nombre"].casefold() == vc), None)


# ─────────────────────────────── elegir la A ───────────────────────────────
def _semilla(tanda):
    return int(hashlib.md5(str(tanda).encode("utf-8")).hexdigest(), 16) % len(lista_a())


def a_de_cfg(pc):
    """Entrada A de la config de UNA pieza (dict) o None."""
    return resolver_a(pc.get(CLAVE)) if isinstance(pc, dict) else None


def usadas_en_tanda(ecfg, excepto=None):
    """[archivo A] que ya usan las otras piezas: su `eventual_a` y toda ruta `fonts/EventualA/…` en sus opts."""
    out = []
    for p, v in (ecfg or {}).items():
        if p.startswith("_") or p == excepto or not isinstance(v, dict):
            continue
        e = a_de_cfg(v)
        if e:
            out.append(e["archivo"])
        for m in re.finditer(r"EventualA[\\/]+([\w.\-]+\.(?:ttf|otf))", json.dumps(v, ensure_ascii=False)):
            e2 = resolver_a(m.group(1))
            if e2 and e2["archivo"] not in out:
                out.append(e2["archivo"])
    return out


def elegir_a(usadas, tanda):
    """-> (entrada, por qué). Determinista: arranca en md5(tanda) y avanza de a PASO por la lista; toma la 1.ª que la tanda no
    usa, de OTRO grupo que la última asignada si se puede. Si las 54 están usadas: la menos usada (y lo dice)."""
    L = lista_a()
    s = _semilla(tanda)
    orden = [L[(s + PASO * k) % len(L)] for k in range(len(L))]
    libres = [e for e in orden if e["archivo"] not in usadas]
    if libres:
        ult = next((e for e in L if usadas and e["archivo"] == usadas[-1]), None)
        e = next((x for x in libres if not ult or x["grupo"] != ult["grupo"]), libres[0])
        return e, f"A sin repetir en la tanda ({len(usadas)} usada(s)) · grupo {e['grupo']}"
    cuenta = {e["archivo"]: usadas.count(e["archivo"]) for e in L}
    e = min(orden, key=lambda x: cuenta[x["archivo"]])
    return e, f"⚠ las {len(L)} A ya están usadas en la tanda: la menos usada ({cuenta[e['archivo']]} vez/veces)"


def asignar(ecfg, piezas, tanda, tdir=None, incluir_editadas=False):
    """-> ({pieza: (archivo, por qué)} a AGREGAR, avisos). No escribe. Una A ya escrita no cambia; pieza con `edit/final.mp4`
    (editada o entregada) no recibe A salvo `incluir_editadas`."""
    agrega, avisos = {}, []
    for p in piezas:
        pc = ecfg.get(p) if isinstance(ecfg.get(p), dict) else {}
        if pc.get(CLAVE):
            if not a_de_cfg(pc):
                avisos.append(f"{p}: `{CLAVE}` = «{pc.get(CLAVE)}» NO es de la lista A (fonts/EventualA/) — no se pisa; corregir a mano")
            continue
        if tdir is not None and not incluir_editadas and (Path(tdir) / p / "edit" / "final.mp4").exists():
            avisos.append(f"{p}: ya editada (edit/final.mp4) → sin A: sus textos dinámicos siguen con la letra de antes")
            continue
        usadas = usadas_en_tanda(ecfg, excepto=p) + [a for a, _ in agrega.values()]
        e, por = elegir_a(usadas, tanda)
        agrega[p] = (e["archivo"], f"{e['n']:02d} {e['nombre']} {e['peso']} · {por}")
    return agrega, avisos


def escribir(tdir, agrega):
    """Escribe las A en `<tdir>/_edicion.json` (backup en `_backup/`). Sólo agrega la clave; no toca nada más."""
    dst = Path(tdir) / "_edicion.json"
    if not agrega or not dst.exists():
        return None
    bk = Path(tdir) / "_backup"
    bk.mkdir(exist_ok=True)
    shutil.copy2(dst, bk / f"_edicion.{time.strftime('%m%d-%H%M%S')}.json")
    ecfg = json.loads(dst.read_text(encoding="utf-8"))
    for p, (arch, _) in agrega.items():
        ecfg.setdefault(p, {}).setdefault(CLAVE, arch)
    dst.write_text(json.dumps(ecfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return dst


def linea_ficha(e):
    """Renglón de la ficha / del plan para la A de la pieza."""
    if not e:
        return ("- **Texto dinámico (02-11):** SIN A asignada → `python scripts/comun/eventual_tipografia.py <T> --asignar "
                "--piezas <p>` antes de editar (sin A, `texto_pantalla` deja la letra de antes)")
    return (f"- **Texto dinámico (= eventual, 02-11):** letra A = **{e['n']:02d} {e['nombre']} {e['peso']}** (`{e['archivo']}`, "
            f"`\"{CLAVE}\"` de la pieza; la aplica `texto_pantalla.py` sola) · B = Instrument Serif Italic SÓLO en 2+ renglones: "
            "marcar el renglón o la palabra con `_…_` (p. ej. `¿Y si el silencio\\n_no existiera?_`) · NUNCA `--fuente` en un "
            "eventual · una sola letra → A en MAYÚS · renglón A como se escribe, palabra A en renglón B en MAYÚS, B en oración")


# ─────────────────────────────── A del video (por la ruta) ───────────────────────────────
def a_de_video(path):
    """(entrada A, tdir, pieza) de la pieza dueña de `path` (sube hasta el 1.er `_edicion.json`; la pieza = la carpeta de
    abajo). None si no hay tanda, pieza o A."""
    if not path:
        return None
    p = Path(str(path)).resolve()
    tope = DL.resolve()
    for d in [p] + list(p.parents):
        if d == tope or d == d.parent:
            break
        f = d / "_edicion.json"
        if f.exists() and d != p:
            try:
                rel = p.relative_to(d)
                ecfg = json.loads(f.read_text(encoding="utf-8"))
            except Exception:
                return None
            if not rel.parts:
                return None
            pieza = rel.parts[0]
            e = a_de_cfg(ecfg.get(pieza))
            return (e, d, pieza) if e else None
    return None


# ─────────────────────────────── marcas «_» y reglas A/B ───────────────────────────────
def parsear_marcas(texto):
    """-> (lineas [[(palabra, es_b)]], avisos). «_» al principio de una palabra abre la B, al final la cierra (puede cruzar
    renglones). Marcas desparejas → se ignoran todas (sin B) y se avisa. Los «_» nunca se dibujan."""
    lineas, en_b, mal = [], False, False
    for ln in str(texto).split("\n"):
        fila = []
        for tok in ln.split():
            abre, cierra = bool(_ABRE.match(tok)), bool(_CIERRA.search(tok)) and tok.strip("_") != ""
            limpio = tok.replace("_", "")
            if not limpio:
                continue
            if abre:
                mal = mal or en_b
                en_b = True
            fila.append((limpio, en_b))
            if cierra:
                mal = mal or not en_b
                en_b = False
        lineas.append(fila)
    lineas = [f for f in lineas if f]
    avisos = []
    if en_b or mal:
        lineas = [[(w, False) for w, _ in f] for f in lineas]
        avisos.append("marcas «_» desparejas: sin B (todo en la A del video)")
    return lineas, avisos


def hay_b(lineas):
    return any(b for f in lineas for _, b in f)


def sin_b(lineas):
    return [[(w, False) for w, _ in f] for f in lineas]


def marcar_b(lineas, renglones=(), palabras=()):
    """Marca B por renglón (índices 0-based) o por palabra normalizada (todas sus apariciones)."""
    norm = lambda w: w.replace("*", "").strip(".,;:¿?¡!\"«»()…").casefold()
    pal = {norm(p) for p in palabras}
    return [[(w, b or r in renglones or norm(w) in pal) for w, b in f] for r, f in enumerate(lineas)]


def partir(lineas, mayusculas=False):
    """Un solo renglón con B → se parte como el cartel (texto_estandar.partir_renglones) conservando qué palabra es B."""
    if len(lineas) != 1:
        return lineas
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    from texto_estandar import partir_renglones
    pal = lineas[0]
    lns, _ = partir_renglones(" ".join(w for w, _ in pal), mayusculas)
    out, k = [], 0
    for ln in lns:
        n = len(ln.split())
        out.append(pal[k:k + n])
        k += n
    return out if k == len(pal) else lineas


def decidir(lineas, renglones_reales=None):
    """-> (lineas, avisos). La B se anula si: todo el texto es B · menos de 2 renglones (los REALES si se pasan)."""
    if not hay_b(lineas):
        return lineas, []
    n = renglones_reales if renglones_reales is not None else len(lineas)
    if all(b for f in lineas for _, b in f):
        return sin_b(lineas), ["todo el texto en B (también con color): la B nunca va sola → A del video en MAYÚS"]
    if n < 2:
        return sin_b(lineas), [f"B en un texto de {n} renglón: la B sólo va mezclada en 2+ renglones → A del video en MAYÚS"]
    return lineas, []


def _inicio_oracion(prev):
    return prev is None or prev.rstrip("*»\"”)").endswith((".", "?", "!", "…"))


def _oracion(w, inicio):
    """Palabra B en oración: TODA MAYÚS → minúscula (con inicial mayúscula si abre oración)."""
    letras = [c for c in w if c.isalpha()]
    if not letras or not all(c.isupper() for c in letras):
        return w
    w = w.lower()
    if inicio:
        for i, c in enumerate(w):
            if c.isalpha():
                return w[:i] + c.upper() + w[i + 1:]
    return w


def es_renglon_b(fila):
    nb = sum(1 for _, b in fila if b)
    return nb > 0 and nb >= len(fila) - nb


def mayusculas(lineas):
    """Aplica las mayúsculas de la regla. Sin B → todo MAYÚS. Con B: renglón A como viene · palabra A en renglón B → MAYÚS ·
    palabra B en oración."""
    if not hay_b(lineas):
        return [[(w.upper(), False) for w, _ in f] for f in lineas]
    out, prev = [], None
    for f in lineas:
        rb = es_renglon_b(f)
        fila = []
        for w, b in f:
            if b:
                w2 = _oracion(w, _inicio_oracion(prev))
            else:
                w2 = w.upper() if rb else w
            fila.append((w2, b))
            prev = w2
        out.append(fila)
    return out


def texto_de(lineas):
    return "\n".join(" ".join(w for w, _ in f) for f in lineas)


def indices(lineas):
    """-> (índices B, índices A-en-renglón-B) por n.º de palabra del texto (la cuenta de `texto_pantalla._render_pal`)."""
    ib, iam, k = [], [], 0
    for f in lineas:
        rb = es_renglon_b(f)
        for _, b in f:
            if b:
                ib.append(k)
            elif rb:
                iam.append(k)
            k += 1
    return ib, iam


@lru_cache(maxsize=64)
def escala_b(a_archivo):
    """Tamaño de la B respecto de la A (× fs) para que guarde la proporción de la referencia (B 118 px / A 92 px con la A de
    la ref), corregida por la altura de mayúscula de ESTA A. Entre 1,0 y 1,6."""
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    from texto_estandar import cap_ratio
    try:
        k = (REF_B_PX / REF_A_PX) * cap_ratio(ruta(a_archivo)) / cap_ratio(ruta(REF_A))
    except Exception:
        k = REF_B_PX / REF_A_PX
    return round(min(1.6, max(1.0, k)), 3)


def armar(texto, a_archivo, renglones_extra=(), palabras_extra=(), mayus_partir=False):
    """Paso completo previo al render: marcas → (renglones/palabras B pedidas por flag) → partir si hace falta → decidir →
    mayúsculas. -> dict(texto, lineas, b, ib, iam, escala_b, avisos)."""
    lineas, av = parsear_marcas(texto)
    if renglones_extra or palabras_extra:
        lineas = marcar_b(partir(lineas, mayus_partir) if renglones_extra else lineas, renglones_extra, palabras_extra)
    if hay_b(lineas):
        lineas = partir(lineas, False)
    lineas, av2 = decidir(lineas)
    lineas = mayusculas(lineas)
    ib, iam = indices(lineas)
    return dict(texto=texto_de(lineas), lineas=lineas, b=bool(ib), ib=ib, iam=iam,
                escala_b=escala_b(a_archivo) if ib else None, avisos=av + av2)


# ─────────────────────────────── CLI ───────────────────────────────
def _tdir(T):
    p = Path(T)
    if p.is_absolute():
        return p
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    import tanda_nombre as _TN
    return _TN.dl_o(T, True)


def main(argv=None):
    import argparse
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="letra A del texto dinámico por pieza (02-11)")
    ap.add_argument("tanda")
    ap.add_argument("--asignar", action="store_true", help="dar A a las piezas sin A (y sin edit/final.mp4)")
    ap.add_argument("--piezas", help="ad1,ad3 (default: todas)")
    ap.add_argument("--seco", action="store_true", help="con --asignar: mostrar sin escribir")
    ap.add_argument("--incluir-editadas", action="store_true", help="también piezas con edit/final.mp4 (re-edición entera)")
    a = ap.parse_args(argv)
    tdir = _tdir(a.tanda)
    f = tdir / "_edicion.json"
    if not f.exists():
        print(f"!! {tdir.name}: no hay _edicion.json (correr prellenar_edicion.py primero)")
        return 1
    ecfg = json.loads(f.read_text(encoding="utf-8"))
    piezas = sorted({x.name for x in tdir.iterdir() if x.is_dir() and re.fullmatch(r"(ad|c)\d+", x.name)}
                    | {k for k, v in ecfg.items() if not k.startswith("_") and isinstance(v, dict)},
                    key=lambda p: (int(re.sub(r"\D", "", p) or 0), p))
    if a.piezas:
        piezas = [p for p in piezas if p in a.piezas.split(",")]
    agrega, avisos = asignar(ecfg, piezas, tdir.name, tdir, a.incluir_editadas) if a.asignar else ({}, [])
    print(f"# letra A del texto dinámico · {tdir.name} · {len(piezas)} pieza(s)")
    for p in piezas:
        e = a_de_cfg(ecfg.get(p))
        if e:
            print(f"- {p}: {e['n']:02d} {e['nombre']} {e['peso']} ({e['grupo']})")
        elif p in agrega:
            print(f"- {p}: + {agrega[p][1]} → `{agrega[p][0]}`")
        else:
            print(f"- {p}: sin A")
    for x in avisos:
        print(f"  ⚠ {x}")
    if agrega and not a.seco:
        print(f"OK -> {escribir(tdir, agrega)} (backup en {tdir / '_backup'})")
    elif agrega:
        print("(--seco: no se escribe nada)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
