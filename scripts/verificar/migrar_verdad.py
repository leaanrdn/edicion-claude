#!/usr/bin/env python
"""migrar_verdad.py — pasa la verdad de prueba (R68, R69) al esquema v2 (`scripts/comun/esquema_referencia.py`).

Uso:  python scripts/verificar/migrar_verdad.py [--dir analisis/verdad-referencias] [--dry]
- Copia los originales a `<dir>/_v1/` (una sola vez; nunca se pisan) y parte SIEMPRE de ahi (idempotente).
- Escribe `<dir>/_migracion.md`: cada cambio (ref, plano, campo, de -> a, regla) y los `revisar`.
- Reglas MECANICAS (texto del desc / vocabulario) para toda referencia; las correcciones puntuales decididas por
  Leandro (R68) van como DATOS en CORRECCIONES, cada una con su motivo. R69 es control ciego: solo reglas mecanicas.
- Valida cada JSON con el esquema; los errores de formato se imprimen.
"""
import json
import os
import re
import shutil
import sys
import unicodedata

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
import esquema_referencia as E  # noqa: E402

# Correcciones puntuales de Leandro (02-10). (ref, t0 del plano o None, campo, valor, motivo)
CORRECCIONES = [
    ("R68-jj4", 0.0, "estilo", "ultrarrealista", "Leandro: render 3D con personajes = «render 3d ultrarrealista»"),
    ("R68-jj3", 143.87, "medio", "animada", "Leandro: endcard con cosas que entran = animada (fondo quieto, se mueven textos+producto)"),
    ("R68-jj3", 139.8, "quitar_overlay:sello", "30 DIAS", "Leandro lo miro: no hay sello, producto girando sobre fondo blanco"),
    ("R68-jj2", 0.8, "apertura", {"tipo": "desenfoque", "t0": 0.67, "t1": 0.97},
     "Leandro (video): solo desenfoque del 2º b-roll, el 1º no cambia = apertura del plano que entra, NO transicion"),
]
# Confirmaciones sin cambio (se anotan): jj3 22,0 y 118,7 = disolvencia entre clips (Leandro vio los videos).
CONFIRMADAS = [("R68-jj3", 22.0, "disolvencia"), ("R68-jj3", 118.7, "disolvencia")]


def plano_txt(s):
    s = unicodedata.normalize("NFD", (s or "").lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


RE_MANOS = re.compile(r"^(?:[^:]{0,30}:\s*)?(?:close-up\s+)?(?:dos\s+)?manos?\b")
RE_MANOS_EN_TEXTO = re.compile(r"\bmanos?\b")


def accion_manos(desc):
    t = re.sub(r"^(?:[^:]{0,30}:\s*)?(?:close-up\s+)?(?:dos\s+)?manos?\s*(?:de persona\s+)?", "", desc.strip(), flags=re.I)
    t = re.sub(r"\s*\([^)]*\)", "", t).strip(" ,;.")
    return t or "en cuadro"


def estilo_3d(desc):
    t = plano_txt(desc)
    if "pixar" in t:
        return "pixar"
    if "medic" in t or "anatomic" in t:
        return "medico"
    if "ultrarreal" in t or "realista" in t:
        return "ultrarrealista"
    return None


TANDAS_DIR = os.path.join(os.path.expanduser("~"), "Downloads")
RE_RANGO = re.compile(r"(\d+(?:[.,]\d+)?)\s*-\s*(\d+(?:[.,]\d+)?)\s*s\b")


def voz_de(ref):
    """-> (hay_voz, n_palabras) con `clasificar_texto.voz_real` sobre <Downloads>/<T>/_referencias/edit/transcripts/<ref>.json,
    o None si no hay transcripción (entonces R8 no decide)."""
    tanda, r = ref.split("-", 1)
    p = os.path.join(TANDAS_DIR, tanda, "_referencias", "edit", "transcripts", r + ".json")
    if not os.path.exists(p):
        return None
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import clasificar_texto as CT  # noqa: E402  (necesita cv2: correr con .venv-voz)
    with open(p, encoding="utf8") as f:
        w = json.load(f)
    words = w.get("words") or [x for s in w.get("segments") or [] for x in s.get("words") or []]
    hay, _, n = CT.voz_real(words)
    return hay, n


def r8_sin_voz(ref, d, reg):
    """R8 (03-10, regla de Leandro): SIN VOZ REAL => todo texto quemado es CARTEL (no hay subtítulo). Mecánica: si la transcripción
    no tiene voz real (`voz_real`) y la verdad anotó `subtitulo.hay`, el subtítulo pasa a hay=False y sus textos a `overlays` tipo
    cartel: uno por plano si la nota dice «por plano» (sin los planos placa ni los que ya tienen texto_insert), si no los rangos
    «a-b s» de la nota; sin ninguno de los dos queda [REVISAR] (no se inventa)."""
    sub = d.get("subtitulo") or {}
    if not sub.get("hay"):
        return
    v = voz_de(ref)
    if v is None:
        reg("-", "subtitulo", "hay", "?", "R8 sin transcripción: no se decide si hay voz", True)
        return
    if v[0]:
        return
    nota = str(sub.get("nota") or "")
    T = d.get("auditado_hasta_s")
    nuevos = []
    if "por plano" in plano_txt(nota):
        for p in d.get("planos") or []:
            if p.get("quien") == "placa" or p.get("tipo_imagen") == "placa" or p.get("texto_insert") or (T and p["t0"] >= T):
                continue
            nuevos.append({"t0": p["t0"], "t1": p["t1"], "tipo": "cartel", "texto": None,
                           "nota": "R8: rótulo del plano (la verdad lo anotó como subtítulo «uno por plano»; sin voz = cartel)"})
    else:
        for a, b in RE_RANGO.findall(nota):
            nuevos.append({"t0": float(a.replace(",", ".")), "t1": float(b.replace(",", ".")), "tipo": "cartel", "texto": None,
                           "nota": "R8: rango del subtítulo en la nota de la verdad; sin voz = cartel"})
    if not nuevos:
        reg("-", "subtitulo", "hay", "?", f"R8 sin voz ({v[1]} palabras) pero la nota no da planos ni rangos", True)
        return
    d["subtitulo"] = dict(sub, hay=False, nota=f"R8 (sin voz real, {v[1]} palabras distintas): los rótulos pasan a overlays "
                                                 f"cartel. Nota original: {nota}")
    ov = list(d.get("overlays") or []) + nuevos
    d["overlays"] = sorted(ov, key=lambda o: o["t0"])
    reg("-", "subtitulo", "hay=True", "hay=False", f"R8 sin voz real ({v[1]} palabras distintas)")
    for o in nuevos:
        reg(o["t0"], "overlays", None, f"cartel {o['t0']}-{o['t1']}", "R8 texto quemado sin voz = cartel")


def migrar(ref, doc, log):
    d = json.loads(json.dumps(doc))
    ctl = ref.startswith("R69")

    def reg(t0, campo, de, a, regla, revisar=False):
        log.append((ref, t0, campo, de, a, regla + (" [REVISAR]" if revisar else "")))

    if ref[:3] not in ("R68", "R69"):       # R70+ ya nacieron en v2: sólo la regla R8
        r8_sin_voz(ref, d, reg)
        return d

    for p in d.get("planos") or []:
        t0 = p["t0"]
        ti = p.get("tipo_imagen")
        desc = p.get("desc") or ""
        # R1 manos (mecanica, sobre el texto del desc)
        es_manos = ti in ("persona_muda", "pov", "producto", "habla_a_camara", "selfie", "otro") and bool(RE_MANOS.match(plano_txt(desc)))
        if es_manos:
            nd = f"{E.PREFIJO_MANOS} {accion_manos(desc)}"
            reg(t0, "tipo_imagen", ti, "manos", "R1 plano de solo manos (desc empieza con «mano(s)»)")
            reg(t0, "desc", desc, nd, "R1")
            if ti in E.MAPEO_TOMA:
                p["toma"] = E.MAPEO_TOMA[ti]
            p["tipo_imagen"], p["desc"] = "manos", nd
            continue
        # R1b (Leandro 02-10): un POV que no es de SOLO manos queda `pov` (no pasa a manos)
        # R2/R3/R4 vocabulario
        if ti in E.MAPEO_TIPO_IMAGEN:
            nuevo = E.MAPEO_TIPO_IMAGEN[ti]
            if ti == "otro":
                reg(t0, "tipo_imagen", ti, nuevo, "R2 «otro» -> render_3d (imagen rara/IA = render 3d)", ctl)
            else:
                if nuevo != ti:
                    reg(t0, "tipo_imagen", ti, nuevo, "R3 vocabulario")
            if ti in E.MAPEO_TOMA:
                p["toma"] = E.MAPEO_TOMA[ti]
            p["tipo_imagen"] = nuevo
            if nuevo == "render_3d" and not p.get("estilo"):
                est = estilo_3d(desc)
                if est:
                    p["estilo"] = est
                    reg(t0, "estilo", None, est, "R4 estilo 3D por palabra del desc")
        for campo in ("medio",):
            v = p.get(campo)
            if v in E.MAPEO_MEDIO and E.MAPEO_MEDIO[v] != v:
                reg(t0, campo, v, E.MAPEO_MEDIO[v], "R3 vocabulario")
                p[campo] = E.MAPEO_MEDIO[v]
        o = p.get("orientacion")
        if o in E.MAPEO_ORIENTACION and E.MAPEO_ORIENTACION[o] != o:
            reg(t0, "orientacion", o, E.MAPEO_ORIENTACION[o], "R5 diagonal -> no_mira_a_camara")
            p["orientacion"] = E.MAPEO_ORIENTACION[o]
    # R6 transiciones que son aperturas -> plano.apertura
    planos = d.get("planos") or []
    nt = []
    for x in d.get("transiciones") or []:
        t = str(x.get("tipo", "")).lower()
        if t in E.TRANS_QUE_ES_APERTURA:
            alvo = min(planos, key=lambda p: abs(p["t0"] - x["t"]), default=None)
            if alvo is not None and abs(alvo["t0"] - x["t"]) <= 0.4:
                nuevo = {"tipo": E.MAPEO_APERTURA[t], "t": x["t"]}
                reg(alvo["t0"], "apertura", None, nuevo["tipo"], f"R6 transicion «{t}» a {x['t']} = efecto del plano que entra")
                alvo["apertura"] = nuevo
                continue
            reg(x["t"], "transiciones", t, t, "R6 apertura sin plano cercano", True)
        nt.append(x)
    if d.get("transiciones") is not None:
        d["transiciones"] = nt
    # R7 rotulo dentro de un insert/split que entra y sale con el (±0,3 s) -> texto_insert del plano
    ov = []
    for o in d.get("overlays") or []:
        mov = False
        if o.get("tipo") in ("rotulo", "cartel", "pastilla") and o.get("texto"):
            for p in planos:
                if p.get("composicion") in ("insert", "split_h", "split_v") and o["t0"] >= p["t0"] - 0.3 and o["t1"] <= p["t1"] + 0.3 \
                        and (p["t1"] - p["t0"]) <= 6:
                    p.setdefault("texto_insert", []).append({"texto": o["texto"], "t0": o["t0"], "t1": o["t1"]})
                    reg(p["t0"], "overlays->texto_insert", o["texto"], "texto_insert",
                        "R7 texto que entra y sale con su insert (±0,3 s)")
                    mov = True
                    break
        if not mov:
            ov.append(o)
    if d.get("overlays") is not None:
        d["overlays"] = ov
    # correcciones puntuales (datos)
    for r, t0, campo, valor, motivo in CORRECCIONES:
        if r != ref:
            continue
        if campo.startswith("quitar_overlay:"):
            tipo = campo.split(":", 1)[1]
            antes = len(d["overlays"])
            d["overlays"] = [o for o in d["overlays"] if not (o.get("tipo") == tipo and abs(o["t0"] - t0) < 0.3)]
            if len(d["overlays"]) < antes:
                reg(t0, "overlays", f"{tipo} «{valor}»", "(quitado)", "C " + motivo)
            continue
        p = next((p for p in planos if abs(p["t0"] - t0) < 0.05), None)
        if p is None:
            reg(t0, campo, None, None, "C SIN PLANO (no aplicada)", True)
            continue
        reg(t0, campo, p.get(campo), valor, "C " + motivo)
        p[campo] = valor
    for r, t, tipo in CONFIRMADAS:
        if r == ref:
            hay = any(abs(x["t"] - t) < 0.05 and x["tipo"] == tipo for x in d.get("transiciones") or [])
            reg(t, "transiciones", tipo, tipo, "C confirmada por Leandro (video): " + ("queda" if hay else "NO ESTA en el JSON"), not hay)
    r8_sin_voz(ref, d, reg)
    return d


def main(argv):
    base = argv[argv.index("--dir") + 1] if "--dir" in argv else "analisis/verdad-referencias"
    dry = "--dry" in argv
    v1 = os.path.join(base, "_v1")
    os.makedirs(v1, exist_ok=True)
    nombres = sorted(f for f in os.listdir(base) if re.match(r"R\d\d-\w+\.json$", f))
    log, errores = [], {}
    for fn in nombres:
        dst = os.path.join(v1, fn)
        if not os.path.exists(dst):
            shutil.copy2(os.path.join(base, fn), dst)
            md = os.path.join(base, fn[:-5] + ".md")
            if os.path.exists(md):
                shutil.copy2(md, os.path.join(v1, fn[:-5] + ".md"))
        with open(dst, encoding="utf8") as f:
            doc = json.load(f)
        ref = fn[:-5]
        nuevo = migrar(ref, doc, log)
        errores[ref] = E.validar(nuevo, verdad=True)
        for x in errores[ref]:   # lo que el texto no decide: queda tal cual y marcado
            log.append((ref, "-", "formato", x[:60], "(sin tocar)", "V valor fuera de lista [REVISAR]"))
        if not dry:
            with open(os.path.join(base, fn), "w", encoding="utf8") as f:
                json.dump(nuevo, f, ensure_ascii=False, indent=1)
    # informe
    por_regla = {}
    for ref, t0, campo, de, a, regla in log:
        por_regla.setdefault((ref[:3], regla.split(" ")[0]), []).append(1)
    L = ["# Migracion de la verdad v1 -> v2 (esquema `scripts/comun/esquema_referencia.py`)", "",
         "Originales en `_v1/`. Reglas mecanicas R1-R7 (texto/vocabulario) + correcciones puntuales C (datos en `migrar_verdad.py`).",
         "R69 = control ciego: solo mecanicas; lo que el texto no decide queda `[REVISAR]` sin tocar a mano.",
         "R8 (03-10, todas las tandas; R70+ sólo esta): SIN VOZ REAL (`clasificar_texto.voz_real` sobre la transcripción) => el texto"
         " quemado es CARTEL: `subtitulo.hay` pasa a False y sus rótulos a overlays cartel (uno por plano si la nota dice «por"
         " plano», si no los rangos «a-b s» de la nota). R71 G11-G12 no tienen verdad.", "",
         "## Resumen por tanda y regla", ""]
    for (tanda, r), v in sorted(por_regla.items()):
        L.append(f"- {tanda} {r}: {len(v)}")
    L += ["", "## Errores de formato tras migrar", ""]
    for ref, e in errores.items():
        L.append(f"- {ref}: {'OK' if not e else str(len(e)) + ' errores'}")
        L += [f"    - {x}" for x in e[:10]]
    L += ["", "## Cambios", "", "| ref | plano t0 | campo | de | a | regla |", "|---|---|---|---|---|---|"]
    for ref, t0, campo, de, a, regla in log:
        c = lambda v: str(v).replace("|", "/")[:70]  # noqa: E731
        L.append(f"| {ref} | {t0} | {campo} | {c(de)} | {c(a)} | {c(regla)} |")
    if not dry:
        with open(os.path.join(base, "_migracion.md"), "w", encoding="utf8") as f:
            f.write("\n".join(L) + "\n")
    print("\n".join(L[:L.index("## Cambios")]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
