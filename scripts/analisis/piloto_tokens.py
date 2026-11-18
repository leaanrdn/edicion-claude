#!/usr/bin/env python3
"""Piloto del «plan de tokens» (09-10): se MIDE y se REGISTRA solo al cerrar una tanda, y dice QUE HACER.

Por que existe (Leandro 09-10: «lo que necesites registrar dejalo sistematizado para que se registre y que se
debe hacer con ello»): el plan (~/.claude/plans/te-pregunto-por-las-piped-kazoo.md) bajo el piso de contexto
(CLAUDE.md 100 -> 11,8 KB, editor.md podado, plugins apagados, cortes de contexto nuevos). Si la medicion queda
a mano, nadie la hace. Ahora `costo_edicion_tanda.py R<NN> --cerrar` llama a este script y deja:
  - analisis/_costos/R<NN>-piloto-tokens.md   (comparacion contra la BASE + veredicto + ACCION)
  - una fila en analisis/OPTIMIZACIONES-LEDGER.md («piloto plan de tokens R<NN>»; idempotente)

Uso:
    python scripts/analisis/piloto_tokens.py R72          # mide, escribe el .md y la fila del ledger
    python scripts/analisis/piloto_tokens.py R72 --seco   # solo imprime, no escribe nada

Entrada: analisis/_costos/R<NN>-costo-edicion.md (lo escribe costo_edicion_tanda.py --cerrar) y
Downloads/R<NN>/<pieza>/_INFORME.json (veredicto_cierre).
BASE medida (R70 16,2 M/pieza, R71 23,9 M/pieza); objetivo <= 13 M/pieza. Sin pasos: el parseo es del .md.
Correcciones de Leandro: no hay forma confiable de contarlas desde el disco -> campo «sin medir».
"""
import argparse, json, os, re, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
import tanda_nombre as tn  # noqa: E402  (16-10: H<NN> y R<NN>; R76 == H29)
COSTOS = Path(os.environ.get("EDICION_COSTOS_DIR") or RAIZ / "analisis/_costos")   # el env es para probar sin tocar el árbol
LEDGER = COSTOS.parent / "OPTIMIZACIONES-LEDGER.md"
REG = COSTOS / "registro-edicion.json"
DOWNLOADS = Path.home() / "Downloads"
BASES = ("R70", "R71")          # tandas ANTERIORES al plan: son la base, no el piloto
OBJETIVO_M = 13.0
CORTE_PLAN = "2026-10-09"       # el plan se aplico el 09-10: edicion iniciada desde ahi = bajo el plan

# que hacer segun la categoria que domina (coordinador / agentes)
ACCION = {
    "OTRO": "comandos sueltos (ffmpeg/ffprobe/python -c): mirar analisis/_costos/mediciones-a-mano.md y convertir los repetidos en flags de scripts/estado/pieza_info.py",
    "LEER_DOC": "se lee demasiado doc/ficha: recortar la ficha o la cola de esa tanda, y revisar que el recordatorio automatico no vuelva a inflar el piso",
    "CONTROL": "gates corridos de mas: usar editar.py --seguir y --solo cierre, no 13-22 corridas sueltas",
    "CONFIG": "edicion manual de json/py: pasarla a prellenar_edicion.py / armar_storyboard.py (regla: 2+ piezas a mano = default de un script)",
    "TEXTO": "respuestas largas sin herramientas: el coordinador explica de mas; salidas cortas",
    "PIPELINE": "es el trabajo real (editar.py/render): no se baja por reglas; mirar si hay re-renders completos evitables (parche_ventana)",
}


def leer_costo(t):
    r = tn.resolver(t)
    f = next((COSTOS / f"{n}-costo-edicion.md" for n in [t] + (r.nombres if r else [])     # el nombre exacto primero (24-10)
              if (COSTOS / f"{n}-costo-edicion.md").exists()), COSTOS / f"{t}-costo-edicion.md")
    if not f.exists():
        return None
    s = f.read_text(encoding="utf-8")
    d = {}
    m = re.search(r"TOTAL ([\d.]+) M.*?· (\d+) piezas → \*\*([\d.]+) M por pieza", s)
    if not m:
        return None
    d["total"], d["piezas"], d["por_pieza"] = float(m[1]), int(m[2]), float(m[3])
    m = re.search(r"- AGENTES: ([\d.]+) M .*?· (\d+) agentes · (\d+) pasos", s)
    d["ag_M"], d["ag_pasos"] = (float(m[1]), int(m[3])) if m else (0.0, 0)
    m = re.search(r"- COORDINADOR: ([\d.]+) M .*?· (\d+) pasos", s)
    d["co_M"], d["co_pasos"] = (float(m[1]), int(m[2])) if m else (0.0, 0)
    for clave, rotulo in (("ag", "AGENTES"), ("co", "COORDINADOR")):
        bloque = s.split(f"- {rotulo}:")[1].split("\n- ")[0].split("\n\n")[0] if f"- {rotulo}:" in s else ""
        m = re.search(r"en qué: (.*)", bloque)
        cats = {k: (float(v), int(p)) for k, v, p in re.findall(r"([A-Z_]+) ([\d.]+) M \((\d+) %\)", m[1])} if m else {}
        d[clave + "_cat"] = cats
    d["pasos_pieza"] = round((d["ag_pasos"] + d["co_pasos"]) / max(d["piezas"], 1))
    d["pct_co"] = round(100 * d["co_M"] / d["total"]) if d["total"] else 0
    return d


def calidad_estado(t):
    """(11-11, COORDINADOR H29) La fase de cada pieza sale de `estado_reno.py <t> --json` (fuente vigente).
    El `_INFORME.json` ya no trae `veredicto_cierre` y vive en `<pieza>/edit/`, y las piezas verdes a veces
    no lo escriben: con la lectura vieja H29 (7/7 entregadas) daba «⛔ revertir». «sin material» no cuenta."""
    import subprocess
    try:
        out = subprocess.run([sys.executable, "-P", str(RAIZ / "scripts/estado/estado_reno.py"), t, "--json"],
                             capture_output=True, text=True, encoding="utf-8", timeout=120,
                             env={**os.environ, "PYTHONIOENCODING": "utf-8"}, cwd=str(RAIZ)).stdout
        filas = json.loads(out[out.index("{"):])["piezas"]
    except Exception:
        return None
    piezas = ok = 0
    mal = []
    for r in filas:
        fase = str(r.get("fase", ""))
        if fase == "sin material":
            continue
        piezas += 1
        if fase.startswith("entregada") and "ROJO" not in fase:
            ok += 1
        else:
            mal.append(f"{r.get('pieza')}:{fase or 'SIN FASE'}")
    return piezas, ok, mal


def calidad(t):
    """(piezas, ok, rojas_o_sin_cierre, nombres): por estado_reno; si falla, lo viejo por _INFORME.json."""
    est = calidad_estado(t)
    if est is not None:
        return est
    base = tn.dl_dir(t)
    piezas = ok = 0
    mal = []
    if base.exists():
        for inf in sorted(list(base.glob("*/_INFORME.json")) + list(base.glob("*/edit/_INFORME.json"))):
            piezas += 1
            try:
                v = str(json.loads(inf.read_text(encoding="utf-8")).get("veredicto_cierre", "")).upper()
            except Exception:
                v = ""
            if v.startswith("OK") or v.startswith("VERDE"):
                ok += 1
            else:
                mal.append(f"{(inf.parent.parent if inf.parent.name == 'edit' else inf.parent).name}:{v or 'SIN CIERRE'}")
        # piezas con carpeta pero sin informe = sin cierre
        for p in sorted(base.glob("ad*")):
            if p.is_dir() and not ((p / "_INFORME.json").exists() or (p / "edit" / "_INFORME.json").exists()):
                piezas += 1
                mal.append(f"{p.name}:SIN INFORME")
    return piezas, ok, mal


def es_piloto(t):
    """El piloto = la PRIMERA tanda cuya edicion empezo desde el 09-10 (registro-edicion.json)."""
    try:
        reg = json.loads(REG.read_text(encoding="utf-8"))
    except Exception:
        return False, False
    posteriores = sorted((v.get("inicio", ""), k) for k, v in reg.items() if v.get("inicio", "") >= CORTE_PLAN)
    return (bool(posteriores) and (posteriores[0][1] == t or tn.mismos(posteriores[0][1], t)),
            any(k == t or tn.mismos(k, t) for _, k in posteriores))


def veredicto(t, d, cal, cal_base):
    if t in BASES:
        return "BASE (tanda anterior al plan: sirve de referencia)", ""
    bajo_plan = es_piloto(t)[1]
    peor = len(cal[2]) > cal_base
    if peor:
        return ("⛔ revertir (calidad peor: " + ", ".join(cal[2]) + ")",
                "Copiar de analisis/_respaldo-tokens-2026-10-09/ (CLAUDE.md, RUNBOOK-EDITAR-ADN.md, control_contexto.py) y avisar a Leandro; "
                "revisar que regla movida a reglas/ se dejo de aplicar.")
    # (09-10, COORDINADOR) sin _INFORME.json no hay guarda de calidad: nunca «adoptar» a ciegas (NO FALLAR > tokens).
    if cal[0] == 0:
        return ("⚠ sin medir calidad (0 piezas con _INFORME.json)",
                "No se adopta hasta medir la calidad: ver que cada pieza tenga Downloads/<T>/<pieza>/_INFORME.json "
                "(lo escribe el editor, paso 9) y re-correr piloto_tokens.py <T>.")
    if d["por_pieza"] <= OBJETIVO_M:
        return "✅ adoptar","Nada que hacer: el plan queda. Seguir midiendo en la serie; si 2 tandas seguidas se mantienen, cerrar el piloto en el ledger."
    dom_co = max(d["co_cat"].items(), key=lambda kv: kv[1][0])[0] if d["co_cat"] else "?"
    dom_ag = max(d["ag_cat"].items(), key=lambda kv: kv[1][0])[0] if d["ag_cat"] else "?"
    acc = f"Coordinador domina {dom_co}: {ACCION.get(dom_co, 'revisar')}. Agentes dominan {dom_ag}: {ACCION.get(dom_ag, 'revisar')}."
    if not bajo_plan:
        acc += " (OJO: esta tanda no figura iniciada desde el 09-10; puede no reflejar el plan.)"
    return f"⚠ parcial (baja pero {d['por_pieza']:.1f} M > {OBJETIVO_M:.0f} M por pieza)", acc


def reporte(t):
    d = leer_costo(t)
    if not d:
        return None, f"{t}: sin analisis/_costos/{t}-costo-edicion.md (correr costo_edicion_tanda.py {t} --cerrar primero)"
    cal = calidad(t)
    cal_base = max([len(calidad(b)[2]) for b in BASES] or [0])
    ver, acc = veredicto(t, d, cal, cal_base)
    piloto, _ = es_piloto(t)
    b = {x: leer_costo(x) for x in BASES}
    L = [f"# {t} — piloto del plan de tokens (09-10){' · ESTA ES LA TANDA PILOTO' if piloto else ''}", "",
         f"**VEREDICTO: {ver}**", ""]
    if acc:
        L += [f"**QUE HACER:** {acc}", ""]
    L += ["| tanda | M/pieza | piezas | % coordinador | pasos/pieza | OTRO coord. | OTRO agentes |", "|---|---|---|---|---|---|---|"]
    for x, dd in [(t, d)] + [(k, v) for k, v in b.items() if v and k != t]:
        L.append(f"| {x}{' (base)' if x in BASES else ''} | {dd['por_pieza']:.1f} | {dd['piezas']} | {dd['pct_co']} % | {dd['pasos_pieza']} | "
                 f"{dd['co_cat'].get('OTRO', (0, 0))[1]} % | {dd['ag_cat'].get('OTRO', (0, 0))[1]} % |")
    L += ["", f"Objetivo: <= {OBJETIVO_M:.0f} M/pieza (base 16,2 / 23,9). Contexto del 1.er paso (objetivo <= 55 k; base coord 108 k, editor 98 k): "
          "medirlo a mano en una sesion nueva, no sale de este informe.",
          f"Calidad: {cal[1]}/{cal[0]} piezas con veredicto_cierre OK" + (f" · mal: {', '.join(cal[2])}" if cal[2] else "") +
          " · correcciones de Leandro: sin medir (no hay registro confiable)."]
    return d, "\n".join(L), ver, cal


def fila_ledger(t, d, ver, cal, piloto):
    return (f"| 09-10 | **piloto plan de tokens {t}**{' (PILOTO)' if piloto else ''} | <= {OBJETIVO_M:.0f} M/pieza (base R70 16,2 · R71 23,9) | "
            f"{d['por_pieza']:.1f} M/pieza · coord {d['pct_co']} % · {d['pasos_pieza']} pasos/pieza · OTRO coord {d['co_cat'].get('OTRO', (0, 0))[1]} % | "
            f"cierres OK {cal[1]}/{cal[0]}; correcciones sin medir | {ver} · detalle analisis/_costos/{t}-piloto-tokens.md |")


def escribir_ledger(t, fila):
    lineas = LEDGER.read_text(encoding="utf-8").rstrip("\n").split("\n")
    marca = f"piloto plan de tokens {t}**"
    lineas = [x for x in lineas if marca not in x]
    lineas.append(fila)
    LEDGER.write_text("\n".join(lineas) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tanda")
    ap.add_argument("--seco", action="store_true", help="no escribe el .md ni el ledger")
    a = ap.parse_args()
    # (24-10) NOMBRE EXACTO primero: «FOUNDER-H61-RENOVADA-5» tiene su propio -costo-edicion.md; canon() lo recortaba a
    # FOUNDER-H61 y el piloto no encontraba el informe (o medía otra tanda: -RENOVADA-4 y -7 compartían prefijo)
    if (COSTOS / f"{a.tanda.upper()}-costo-edicion.md").exists():
        t = a.tanda.upper()
    else:
        t = tn.canon(a.tanda).upper() if tn.resolver(a.tanda) else a.tanda.upper()
    r = reporte(t)
    if r[0] is None:
        print(r[1]); sys.exit(1)
    d, txt, ver, cal = r
    print(txt if a.seco else "\n".join(txt.split("\n")[:5]))
    if a.seco:
        print("\n(--seco: nada escrito)")
        return
    (COSTOS / f"{t}-piloto-tokens.md").write_text(txt + "\n", encoding="utf-8")
    escribir_ledger(t, fila_ledger(t, d, ver, cal, es_piloto(t)[0]))
    print(f"\nguardado: analisis/_costos/{t}-piloto-tokens.md · fila en OPTIMIZACIONES-LEDGER.md")


if __name__ == "__main__":
    main()
