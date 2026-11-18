# -*- coding: utf-8 -*-
"""«HABLA A CÁMARA» por plano de una referencia = la persona MIRA de frente a cámara Y HABLA (07-11, Leandro).

Antes de esto el análisis decía «habla a cámara» por SUPOSICIÓN cuando `quien == "aroll"` (geometría contra un
a-roll «limpio»), y eso perdía 189 de 298 planos donde la persona habla (PR09, O05, O09, S11, PR03 enteros como
«broll»). Las piezas ya se medían pero sueltas: la boca contra la voz (`_hablando`, banco_b_habla.combo), la mirada
de Gemma (`persona.mirada`, 1 cuadro) y el yaw de la cara a 20 fps (`banco_b_boca`, no se usaba en ningún lado).
Acá se cruzan. CPU, 0 tokens, sin GPU (lee las cachés `_work_sin_gemini/<ref>/b_boca.json` y `b_clasif.json`).

Modos por plano (`p["habla_camara"] = {"modo", "seguro", "por", ...señales}`):
  habla_a_camara   boca hablando + (Gemma «mira a cámara» o cara de frente, |yaw| mediano < U_YAW)
  habla_sin_mirar  boca hablando de perfil / mirando a otro → ENTREVISTA, diálogo, podcast (habla, NO a cámara)
  mira_sin_hablar  mira o de frente con la boca quieta → SELFIE MUDA = VO encima (la trampa de R67-c1 / R68-c2)
  persona_muda     cara medible, ni habla ni mira
  sin_cara         cara en < 40 % de los cuadros del plano: no se puede medir (placa, manos, 3D, de espaldas)
`seguro: false` (DUDOSO, el agente mira ESE cuadro) cuando las señales chocan: Gemma «mira» con la cara de perfil,
la boca cerca del umbral, poca cara, boca que se mueve sin voz.

    python -P scripts/analisis/habla_camara.py <Downloads/TANDA> [refs]     resumen por ref (no escribe nada)
    python -P scripts/analisis/habla_camara.py --eval                       calibración contra H70–H73 (REPLICAS-LEAN)
"""
import json
import re
import sys
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]

U_YAW = 0.12          # |yaw| mediano por debajo = cara de frente (07-11, 26 refs REPLICAS-LEAN; ver --eval)
U_PERFIL = 0.30       # por encima = de perfil: Gemma «mira» + perfil = choque → DUDOSO
U_HABLA = 0.835       # = banco_b_quien_comp.U_HABLA (combo de la boca); ± MARGEN_COMBO = zona de duda
MARGEN_COMBO = 0.12
CARA_MIN = 0.4        # = banco_b_habla: plano sin cara en el 40 % de los cuadros → no se mide la boca
MARGEN_T = 0.2        # se ignoran los bordes del plano (los cuadros del corte mezclan dos planos)
VOZ_MIN = 0.2         # boca hablando con voz en menos del 20 % del plano = mueve la boca SIN voz (VO encima)

MODOS = ("habla_a_camara", "habla_sin_mirar", "mira_sin_hablar", "persona_muda", "sin_cara")
SIGLA = {"habla_a_camara": "HC", "habla_sin_mirar": "HP", "mira_sin_hablar": "MC", "persona_muda": "", "sin_cara": ""}


def _ventana(t0, t1):
    a, b = t0 + MARGEN_T, t1 - MARGEN_T
    return (a, b) if b - a >= 0.4 else (t0, t1)


def medir(cuadros, t0, t1, words=None, u_yaw=U_YAW):
    """Señales de cara del plano [t0, t1) con los cuadros de `banco_b_boca.extraer` (t, ok, yaw, pitch, ojo_h…)."""
    a, b = _ventana(t0, t1)
    cs = [c for c in cuadros if a <= c["t"] < b]
    ok = [c for c in cs if c.get("ok") and c.get("yaw") is not None]
    m = {"n": len(cs), "cara_frac": round(len(ok) / len(cs), 3) if cs else 0.0}
    if ok:
        yaw = np.abs(np.array([c["yaw"] for c in ok], np.float32))
        m["yaw_med"] = round(float(np.median(yaw)), 3)
        m["frontal_frac"] = round(float((yaw < u_yaw).mean()), 3)
        m["pitch_med"] = round(float(np.median([c.get("pitch", 0) for c in ok])), 3)
        oh = [c["ojo_h"] for c in ok if c.get("ojo_h") is not None]
        if oh:
            m["ojo_h_med"] = round(float(np.median(np.abs(oh))), 3)
    if words is not None:
        dur = max(t1 - t0, 1e-6)
        voz = sum(max(0.0, min(w["end"], t1) - max(w["start"], t0)) for w in words)
        m["voz_frac"] = round(min(1.0, voz / dur), 3)
    return m


def decidir(p, m, combo=None, u_yaw=U_YAW):
    """-> {"modo", "seguro", "por": [razones]} con las señales del plano `p` (análisis) y `m` (`medir`)."""
    pe = p.get("persona") or {}
    mira = pe.get("mirada")
    habla = bool(p.get("_hablando"))
    cf = m.get("cara_frac", 0.0)
    yaw = m.get("yaw_med")
    frente = yaw is not None and yaw < u_yaw
    por, dudas = [], []
    if cf < CARA_MIN and not habla:
        modo = "sin_cara"
        por.append(f"cara en {cf:.0%} de los cuadros")
        if p.get("quien") == "aroll":
            dudas.append("la geometría dice a-roll pero la cara no se mide")
    elif habla:
        por.append("boca hablando" + (f" (combo {combo:.2f})" if combo is not None else ""))
        if mira is True or frente:
            modo = "habla_a_camara"
            por.append("Gemma: mira a cámara" if mira is True else f"cara de frente (|yaw| {yaw:.2f})")
            if mira is True and yaw is not None and yaw > U_PERFIL:
                dudas.append(f"Gemma dice que mira pero la cara está de perfil (|yaw| {yaw:.2f})")
        else:
            modo = "habla_sin_mirar"
            por.append("de perfil / mira a otro" + (f" (|yaw| {yaw:.2f})" if yaw is not None else ""))
            if mira is None and yaw is not None and yaw < u_yaw + 0.06:
                dudas.append(f"cara casi de frente (|yaw| {yaw:.2f}) sin mirada de Gemma")
        if p.get("composicion") in ("insert", "split_h", "split_v", "pip"):
            # S17: la médica habla a cámara DEBAJO de un insert → a-roll + entrada de b-roll para lo de encima
            por.append(f"con {p['composicion']} encima (a-roll + b-roll para lo de encima)")
        if m.get("voz_frac") is not None and m["voz_frac"] < VOZ_MIN:
            dudas.append(f"boca que se mueve con voz sólo en el {m['voz_frac']:.0%} del plano (¿VO encima?)")
    else:
        if mira is True or frente:
            modo = "mira_sin_hablar"
            por.append("boca quieta" + ("; Gemma: mira a cámara" if mira is True else f"; cara de frente (|yaw| {yaw:.2f})"))
        else:
            modo = "persona_muda"
            por.append("boca quieta, no mira")
        if p.get("quien") == "aroll":
            dudas.append("la geometría dice a-roll pero la boca no habla")
    if combo is not None and abs(combo - U_HABLA) < MARGEN_COMBO and modo != "sin_cara":
        dudas.append(f"boca en la zona de duda (combo {combo:.2f}, umbral {U_HABLA})")
    if CARA_MIN <= cf < 0.55 and modo != "sin_cara":
        dudas.append(f"cara sólo en {cf:.0%} de los cuadros")
    out = {"modo": modo, "seguro": not dudas, "por": por + [f"DUDA: {d}" for d in dudas]}
    out.update({k: m[k] for k in ("cara_frac", "yaw_med", "frontal_frac", "voz_frac") if k in m})
    return out


def aplicar(planos, cuadros, words=None, combos=None, u_yaw=U_YAW):
    """Agrega `p["habla_camara"]` a cada plano (en el lugar). `combos[i]` = `_combo` de `clasificar_b` (o None)."""
    for i, p in enumerate(planos):
        m = medir(cuadros, float(p["t0"]), float(p["t1"]), words, u_yaw)
        c = (combos[i] if combos and i < len(combos) else None)
        if c is None:
            c = p.get("_combo")
        p["habla_camara"] = decidir(p, m, c, u_yaw)
    return planos


def resumen(planos, dur):
    """Segundos y % por modo + planos DUDOSOS (para `formato_de`, el .md y los DUDOSOS del análisis)."""
    s = {k: 0.0 for k in MODOS}
    for p in planos:
        h = p.get("habla_camara")
        if h:
            s[h["modo"]] += float(p["t1"]) - float(p["t0"])
    dur = max(float(dur or 0), 0.1)
    return {"segundos": {k: round(v, 1) for k, v in s.items()},
            "pct": {k: round(v / dur, 2) for k, v in s.items()},
            "planos": {k: [i + 1 for i, p in enumerate(planos) if (p.get("habla_camara") or {}).get("modo") == k]
                       for k in MODOS[:3]},
            "dudosos": [i + 1 for i, p in enumerate(planos)
                        if p.get("habla_camara") and not p["habla_camara"]["seguro"]]}


def formato(res):
    """Veredicto de formato por lo MEDIDO: «HABLA A CÁMARA» / «ENTREVISTA» / «VO» (+ % y DUDOSOS)."""
    pc = res["pct"]
    hc, hp = pc["habla_a_camara"], pc["habla_sin_mirar"]
    if hc >= 0.15 and hc >= hp:
        v, ya = f"HABLA A CÁMARA {hc:.0%}", "habla_a_camara"
    elif hp >= 0.15:
        v, ya = f"ENTREVISTA / HABLA SIN MIRAR A CÁMARA {hp:.0%}", "habla_sin_mirar"
    else:
        v, ya = "VO (nadie habla a cámara)", None
    nombre = {"habla_a_camara": "habla a cámara", "habla_sin_mirar": "habla sin mirar", "mira_sin_hablar": "mira sin hablar"}
    extra = [f"{nombre[k]} {pc[k]:.0%}" for k in ("habla_a_camara", "habla_sin_mirar", "mira_sin_hablar")
             if pc[k] >= 0.03 and k != ya]
    return v + (" · " + " · ".join(extra) if extra else "")


def linea_md(res):
    """Una línea del `<ref>.md`: planos por modo (números desde 1, los de `_PLANOS.json`) + DUDOSOS."""
    pl = res["planos"]
    f = lambda ns: (", ".join(map(str, ns[:14])) + (" …" if len(ns) > 14 else "")) if ns else "—"  # noqa: E731
    out = (f"Habla a cámara (medido: boca + mirada/yaw): {formato(res)}. HC planos {f(pl['habla_a_camara'])}"
           f" · habla sin mirar {f(pl['habla_sin_mirar'])} · MIRA MUDA (= VO, no es a-roll) {f(pl['mira_sin_hablar'])}")
    if res["dudosos"]:
        out += f" · DUDOSOS (mirar el cuadro) {f(res['dudosos'])}"
    return out


# ------------------------------------------------------------------------------------------------ cachés
def cargar_cache(work):
    """(cuadros de b_boca.json, combos de b_clasif.json) de `_work_sin_gemini/<ref>/` o (None, None)."""
    work = Path(work)
    bb = work / "b_boca.json"
    if not bb.exists():
        return None, None
    cuadros = json.loads(bb.read_text(encoding="utf-8"))["cuadros"]
    combos = None
    bc = work / "b_clasif.json"
    if bc.exists():
        combos = [c.get("_combo") for c in json.loads(bc.read_text(encoding="utf-8")).get("clasif", [])]
    return cuadros, combos


def palabras(ref_dir, ref):
    tp = Path(ref_dir) / "edit" / "transcripts" / f"{ref}.json"
    if not tp.exists():
        return None
    return [w for w in json.loads(tp.read_text(encoding="utf-8")).get("words", []) if w.get("type", "word") == "word"]


def desde_analisis(T, ref, u_yaw=U_YAW):
    """Planos del `_analisis/<ref>.json` con `habla_camara` (calculado desde la caché si el análisis es viejo)."""
    R = Path(T) / "_referencias"
    d = json.loads((R / "_analisis" / f"{ref}.json").read_text(encoding="utf-8"))
    planos = d["planos"]
    if all(p.get("habla_camara") for p in planos) and u_yaw == U_YAW:
        return d, planos
    cuadros, combos = cargar_cache(R / "_analisis" / "_work_sin_gemini" / ref)
    if cuadros is None:
        return d, planos
    if combos is not None and len(combos) != len(planos):
        combos = None
    aplicar(planos, cuadros, palabras(R, ref), combos, u_yaw)
    return d, planos


# ------------------------------------------------------------------------------------------------ calibración
TANDAS_LEAN = {"H70": ["P01", "P03", "S01", "S03", "S05", "S07", "S09"],
               "H71": ["S11", "S13", "S15", "S17", "S19", "S21", "S23"],
               "H72": ["PR01", "PR03", "PR05", "PR07", "PR09", "PR11", "PR13"],
               "H73": ["O01", "O03", "O05", "O07", "O09"]}
# planos donde la persona HABLA pero NO a cámara (entrevista / habla a la pareja): verdad de los agentes de H71/H72
NO_A_CAMARA = {"S11", "S13", "PR03"}
# a-roll que la ref TIENE pero el agente no usó (lo dice el propio PLANO FUERA de S07)
EXTRA = {"S07": {27, 31, 34, 38, 40, 51, 55, 57}}


def verdad_lean():
    """{ref: set(planos que HABLAN en cuadro)} desde los PLANO FUERA de `guiones/H70..H73/_raw/aroll-cK.md`."""
    sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
    from planos_vs_prompts import _ids  # noqa: E402
    out = {}
    for T, refs in TANDAS_LEAN.items():
        for k, ref in enumerate(refs, 1):
            f = RAIZ / "guiones" / T / "_raw" / f"aroll-c{k}.md"
            ln = next((x for x in f.read_text(encoding="utf-8").splitlines() if x.startswith("PLANO FUERA")), "")
            m = re.search(rf"\b{ref}\s+planos?\s+(.*?)\s+—", ln)
            s = set()
            if m:
                s = {z for z in _ids(re.sub(r"\([^)]*\)", " ", m.group(1))) if isinstance(z, int)}
            out[ref] = s | EXTRA.get(ref, set())
    return out


def filas_eval(u_yaw=U_YAW):
    T = RAIZ.parent / "REPLICAS-LEAN"
    V = verdad_lean()
    F = []
    for ref, hab in V.items():
        d, planos = desde_analisis(T, ref, u_yaw)
        for i, p in enumerate(planos):
            h = p.get("habla_camara") or {}
            F.append({"ref": ref, "n": i + 1, "habla": (i + 1) in hab,
                      "a_camara": (i + 1) in hab and ref not in NO_A_CAMARA,
                      "modo": h.get("modo"), "seguro": h.get("seguro"), "aroll": p.get("quien") == "aroll",
                      "comp": p.get("composicion"), "tipo": p.get("tipo_imagen"),
                      "yaw": h.get("yaw_med"), "dur": round(float(p["t1"]) - float(p["t0"]), 2)})
    return F


def _tabla(F, pred, verdad):
    tp = sum(1 for r in F if pred(r) and verdad(r))
    fp = sum(1 for r in F if pred(r) and not verdad(r))
    fn = sum(1 for r in F if not pred(r) and verdad(r))
    return tp, fp, fn, (len(F) - fp - fn) / max(len(F), 1)


def evaluar():
    out = {}
    print("verdad: PLANO FUERA de H70–H73 (+ S07 extra); «a cámara» excluye", ", ".join(sorted(NO_A_CAMARA)))
    # 1) U_YAW: barrido + leave-one-ref-out (el umbral se elige SIN la ref evaluada)
    cand = [0.08, 0.10, 0.12, 0.15, 0.18, 0.22]
    por_u = {u: filas_eval(u) for u in cand}
    hc = lambda r: r["modo"] == "habla_a_camara"  # noqa: E731
    ac = lambda r: r["a_camara"]  # noqa: E731
    for u in cand:
        tp, fp, fn, acc = _tabla(por_u[u], hc, ac)
        print(f"U_YAW {u:.2f}: habla a cámara TP {tp} FP {fp} FN {fn} acierto {acc:.3f}")
    refs = sorted({r["ref"] for r in por_u[U_YAW]})
    loo_ok, loo_n = 0, 0
    for ref in refs:
        mejor = max(cand, key=lambda u: _tabla([r for r in por_u[u] if r["ref"] != ref], hc, ac)[3])
        te = [r for r in por_u[mejor] if r["ref"] == ref]
        loo_ok += sum(hc(r) == ac(r) for r in te)
        loo_n += len(te)
    print(f"LOO (U_YAW elegido sin la ref): {loo_ok}/{loo_n} = {loo_ok / loo_n:.3f}")
    F = por_u[U_YAW]
    # 2) contra lo de hoy
    filas_cmp = {
        "hoy: quien == aroll  (verdad: habla en cuadro)": _tabla(F, lambda r: r["aroll"], lambda r: r["habla"]),
        "nuevo: habla_a_camara + habla_sin_mirar  (verdad: habla en cuadro)":
            _tabla(F, lambda r: r["modo"] in ("habla_a_camara", "habla_sin_mirar"), lambda r: r["habla"]),
        "nuevo: habla_a_camara  (verdad: habla A CÁMARA)": _tabla(F, hc, ac),
        "nuevo: habla_a_camara SEGURO  (verdad: habla A CÁMARA)":
            _tabla([r for r in F if r["seguro"]], hc, ac),
    }
    for k, (tp, fp, fn, acc) in filas_cmp.items():
        print(f"{k:70s} TP {tp:3d} FP {fp:3d} FN {fn:3d} acierto {acc:.3f}")
    # 3) por modo: cuántos de cada modo son verdad «habla» / «a cámara»
    print("modo              planos  habla  a_cámara  dudosos")
    for mo in MODOS:
        rs = [r for r in F if r["modo"] == mo]
        print(f"{mo:17s} {len(rs):6d} {sum(r['habla'] for r in rs):6d} {sum(r['a_camara'] for r in rs):9d} "
              f"{sum(not r['seguro'] for r in rs):8d}")
    # los FP con algo ENCIMA (insert/split/pip) suelen ser la persona hablando debajo: la verdad (PLANO FUERA) sólo
    # lista los planos que el agente usó como a-roll LIMPIO (S17: 1, 5, 6, 12, 14 = la médica con un insert encima)
    fp = [r for r in F if hc(r) and not ac(r)]
    from collections import Counter
    print("FP por composición:", dict(Counter(r["comp"] for r in fp)), "· por tipo:", dict(Counter(r["tipo"] for r in fp)))
    du = [r for r in F if not r["seguro"]]
    err_seg = [r for r in F if r["seguro"] and hc(r) != ac(r)]
    print(f"DUDOSOS: {len(du)} de {len(F)} planos ({len(du) / len(F):.0%}); errores en los SEGUROS: {len(err_seg)}")
    print("errores seguros (ref plano modo verdad):",
          "; ".join(f"{r['ref']} p{r['n']} {r['modo']} {'HC' if r['a_camara'] else ('habla' if r['habla'] else 'no')}"
                    for r in err_seg[:40]))
    out = {"U_YAW": U_YAW, "comparacion": {k: dict(zip(("tp", "fp", "fn", "acierto"), v)) for k, v in filas_cmp.items()},
           "loo": [loo_ok, loo_n], "dudosos": len(du), "planos": len(F), "filas": F}
    dst = RAIZ / "analisis" / "_banco" / "habla-camara"
    dst.mkdir(parents=True, exist_ok=True)
    (dst / "eval.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("->", dst / "eval.json")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if "--eval" in sys.argv:
        return evaluar()
    T = Path(sys.argv[1])
    refs = set(sys.argv[2:])
    an = T / "_referencias" / "_analisis"
    for js in sorted(an.glob("*.json")):
        ref = js.stem
        if ref.startswith("_") or ref.endswith(("_PLANOS", "_ESPACIOS")) or (refs and ref not in refs):
            continue
        d, planos = desde_analisis(T, ref)
        if not any(p.get("habla_camara") for p in planos):
            print(f"{ref}: sin caché b_boca.json (re-analizar)")
            continue
        print(f"{ref}: {linea_md(resumen(planos, d.get('dur_s')))}")


if __name__ == "__main__":
    main()
