# -*- coding: utf-8 -*-
"""tramos_minipausa.py — TRAMOS POR MINIPAUSA: presets, b-roll, zooms, splits y pantallas verdes rigen DENTRO de un tramo.

    python scripts/verificar/tramos_minipausa.py <proy> <pieza> [--db 20] [--min-ms 50] [--tol 0.08] [--tramos] [--json]
    python scripts/verificar/tramos_minipausa.py FOUNDER/FOUNDER-R4-MADRE ad1          (<proy> relativo a Downloads o absoluto)
    exit 0 = limpio · 1 = violaciones · 2 = no aplica (VO/slideshow, sin timeline de a-roll)

Regla (Leandro 07-10): «Los presets, b-rolls, uso de zooms, croma pip (pantalla verde), cada uno rige dentro de un tramo limitado
por una mini-pausa. Ej.: 'Si a vos también te bajó' | 'no lo cortes'. Para no saturar, en oraciones con 2 minipausas o más,
2 de sus tramos compartan algo: preset o subtítulo, mismo encuadre, o modalidad b-roll (no el mismo b-roll).»
Interpretación (coordinador):
  TRAMO = habla entre dos BORDES. Borde = una minipausa real entre dos palabras (`pausas_audio.py`: ≥ --min-ms y ≥ --db dB bajo el
  p90 de la voz, medida en la onda de `edit/spine_fv4.wav`, la voz sola en tiempo de salida), un corte de toma, o el fin de oración
  (. ? ! …). Cada recurso EMPIEZA y TERMINA en un borde (tolerancia --tol, 0,08 s) o en 0 / el fin del video; puede cubrir varios
  tramos enteros seguidos. «EN PLENA VOZ» = un borde de recurso que cae dentro de un tramo.
  Recursos medidos (los que existan): presets de oportunidad GDR ≥ 2 (`edit/_remotion/presets_meta.json`; la base GDR 1 va siempre),
  b-roll/cutaways/planos de split/pantallas verdes (`broll_vs_reglas.broll_pantalla`: split_modos/split/compose/_broll_extra/job) y
  zooms (`edit/zooms.json`).
  COMPARTIR: oración con ≥ 3 tramos → al menos 2 tramos comparten tratamiento: mismo preset, o AMBOS sólo subtítulo (sin preset),
  o el mismo encuadre (modo a-roll/split/full/pip/verde + zoom sí/no), o ambos b-roll full (no el mismo clip).
En `cierre_pieza.py` corre como AVISO hasta probarlo sobre las piezas entregadas (07-10).
03-11 (F2 «controles bien de entrada», OK de Leandro): la regla de los BORDES DE B-ROLL vive en el que arma/compone (`plan_broll.py`
ancla al borde · `split_aroll.py` / `anclar_broll.py` al cuadro y al corte); acá queda la ALARMA. `--alarma` (lo que corre el cierre):
sale 1 SÓLO si un borde de B-ROLL cae en plena voz; zooms / presets / «sin compartir» se imprimen como info y no ensucian el cierre.
17-11 (Leandro «si, pasalo», ritmo Magic Clean): el borde de B-ROLL se ancla a PALABRAS, no a la minipausa → «en plena voz» =
el borde PARTE una palabra (dentro de [s + tol, e − tol]); en cualquier hueco entre dos palabras está bien. Zooms / presets siguen
con el borde de minipausa / corte / fin de oración.
Los RECORTES internos de una toma (silencio quitado por el build = la minipausa que la onda ya no muestra) son borde «corte»
(`cortes_aroll.cortes`, la misma lista que `bordes_broll`): antes daban «en plena voz» b-rolls que entraban justo en el salto.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
sys.path.insert(0, str(EDIC / "scripts" / "cerebro"))
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.path.insert(0, str(EDIC / "scripts" / "presets"))
import linea_tiempo as LT  # noqa: E402
import pausas_audio as PA  # noqa: E402
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
import cortes_aroll as CA  # noqa: E402
import tope_broll as TB  # noqa: E402


def _tanda(proy):
    """`<proy>` → ruta relativa a Downloads (LT.raiz hace DL / T)."""
    p = Path(proy)
    if p.is_absolute():
        try:
            return str(p.resolve().relative_to(DL.resolve())).replace("\\", "/")
        except ValueError:
            return str(p)
    return str(proy).replace("\\", "/")


def _audio_voz(r, vo=False):
    e = r / "edit"
    # (11-10) VO sobre b-roll: la voz sola en tiempo de salida es voice_trimmed.wav (build_av); av_nosubs trae la música
    for n in (("voice_trimmed.wav",) if vo else ()) + ("spine_fv4.wav", "spine.wav", "av_nosubs.mp4"):
        if (e / n).exists():
            return e / n
    return None


def fin_oracion(txt):
    return txt.rstrip('"»”)\'').endswith((".", "?", "!", "…"))


def bordes(T, p, db=20.0, min_ms=50.0, vo=False, W=None, recortes=False):
    """→ (palabras, lista de bordes [{lo, hi, tipo, i}] con i = índice de la palabra tras la que cae, tl).
    `vo=True` / `W` (11-10, editor MODO VO): pieza VO sobre b-roll y/o palabras ya armadas (texto del guión); sin ellos, igual que antes.
    `recortes=True` (03-11, F2): suma los recortes internos de toma como borde (lo piden la alarma y plan_broll; el resto, igual)."""
    W = W if W is not None else LT.palabras(T, p, vo)
    tl = LT._tl(T, p, vo)
    o = LT._off(tl)
    r = LT.raiz(T, p)
    av = _audio_voz(r, vo)
    ps = []
    if av is not None:
        ps, _ = PA.pausas(PA.envolvente(av), min_ms, db)
    B = {}                                   # i -> borde (se queda el de mayor prioridad: oración/corte/pausa)

    def _gap(t):                              # índice i de la palabra tras la cual cae el instante t
        best, bd = None, 9.0
        for i in range(len(W) - 1):
            m = (W[i]["e"] + W[i + 1]["s"]) / 2
            d = max(W[i]["e"] - t, t - W[i + 1]["s"], 0.0)
            if d < bd - 1e-9 or (abs(d - bd) < 1e-9 and abs(m - t) < 9):
                best, bd = i, d
        # 08-10 (R4-ANG ad6): Whisper ESTIRA las palabras sobre las pausas («que» 22,88-23,42 contiene la pausa real
        # 23,04-23,15, a 0,21 s del hueco «igual|que»); con tope 0,15 la pausa se perdía y `pausas_audio` sí la veía.
        # Se asigna al borde más cercano de la palabra que la contiene, hasta 0,30 s.
        return (best, bd) if bd <= 0.30 else (None, bd)
    for s, e, ms, _ in ps:
        i, _d = _gap((s + e) / 2)
        if i is not None:
            B[i] = {"lo": s, "hi": e, "tipo": "minipausa", "i": i}
    for t in tl["takes"]:
        if float(t.get("out0", 0)) > 0.05:
            i, _d = _gap(float(t["out0"]) + o)
            if i is not None:
                B[i] = {"lo": min(W[i]["e"], t["out0"] + o), "hi": max(W[i + 1]["s"], t["out0"] + o), "tipo": "corte", "i": i}
    # 03-11 (F2): RECORTE interno de una toma = el a-roll SALTA ahí (el build quitó la pausa): es borde igual que un corte de toma
    try:
        rec_ = [c["t"] for c in CA.cortes(r / "edit") if c["tipo"] == "recorte"] if recortes and (r / "edit" / "timeline.json").exists() and not vo else []
    except Exception:  # noqa: BLE001
        rec_ = []
    for tc in rec_:
        i, _d = _gap(tc + o)
        if i is not None and B.get(i, {}).get("tipo") in (None, "minipausa"):
            B[i] = {"lo": min(W[i]["e"], tc + o), "hi": max(W[i + 1]["s"], tc + o), "tipo": "recorte", "i": i}
    con_punto = [i for i, w in enumerate(W[:-1]) if fin_oracion(w["text"])]
    for i in con_punto:
        B[i] = {"lo": W[i]["e"], "hi": W[i + 1]["s"], "tipo": "oración", "i": i}
    if len(con_punto) >= 2:
        for b in B.values():
            b["fuerte"] = b["tipo"] == "oración"
    else:
        # Whisper no puso puntos (p. ej. R4-MADRE ad1): «punto y aparte» = minipausa ≥ 0,28 s o corte de toma
        for b in B.values():
            b["fuerte"] = b["tipo"] == "corte" or (b["hi"] - b["lo"]) >= 0.28
    return W, [B[k] for k in sorted(B)], tl


def tramos_de(W, Bs):
    """tramos = [{i0, i1, t0, t1, texto, oracion}] — partidos en cada borde; `oracion` = índice de oración."""
    cortes = {b["i"] for b in Bs}
    fuertes = {b["i"] for b in Bs if b.get("fuerte")}
    tr, a, orac = [], 0, 0
    for i, w in enumerate(W):
        if i in cortes or i == len(W) - 1:
            tr.append({"i0": a, "i1": i, "t0": W[a]["s"], "t1": W[i]["e"], "oracion": orac,
                       "texto": " ".join(x["text"] for x in W[a:i + 1])})
            a = i + 1
        if i in fuertes:
            orac += 1
    return tr


def _en_borde(t, Bs, fin, tol):
    if t <= tol or t >= fin - tol:
        return True
    return any(b["lo"] - tol <= t <= b["hi"] + tol for b in Bs)


def _cercano(t, Bs):
    if not Bs:
        return None
    return min(Bs, key=lambda b: 0 if b["lo"] <= t <= b["hi"] else min(abs(b["lo"] - t), abs(b["hi"] - t)))


def recursos(T, p, o, presets=None):
    """[{k: kind, t0, t1, nombre, modo}] de lo que haya en disco. `presets` = [(t0, t1, nombre)] pisa lo de presets_meta
    (lo usa `ugc_dinamico.py --plan`, que todavía no quemó nada)."""
    r = LT.raiz(T, p)
    e = r / "edit"
    out = []
    # presets de oportunidad
    meta = None
    for c in (e / "_remotion" / "presets_meta.json", e / "presets_meta.json"):
        if c.exists():
            meta = LT._j(c)
            break
    if presets is not None:
        meta = [{"preset": n, "palabras": [[None, a, a], [None, b, b]]} for a, b, n in presets]
    gdr = {}
    try:
        import presets_texto as PT
        gdr = {m["preset"]: PT.catalogo(m["preset"])["gdr"] for m in (meta or [])}
    except Exception:
        pass
    for m in meta or []:
        if m.get("detras") or not m.get("palabras"):
            continue
        if gdr.get(m["preset"], 2) < 2:
            continue                                         # la base GDR 1 acompaña a todo el video
        out.append({"k": "preset", "t0": m["palabras"][0][1], "t1": m["palabras"][-1][2], "nombre": m["preset"], "modo": ""})
    # b-roll / split / verdes
    import broll_vs_reglas as BR
    for b in BR.broll_pantalla(T, p):
        out.append({"k": "broll", "t0": b["t0"], "t1": b["t1"], "nombre": b["clip"][:34], "modo": b["formato"]})
    # zooms
    z = LT._j(e / "zooms.json")
    for x in (z if isinstance(z, list) else (z or {}).get("zooms", [])):
        if "t0" in x and "t1" in x:
            out.append({"k": "zoom", "t0": x["t0"] + o, "t1": x["t1"] + o, "nombre": f"zoom×{x.get('f', '')}", "modo": ""})
    return out


def _tratamiento(tr, rec):
    ov = lambda x: max(0.0, min(tr["t1"], x["t1"]) - max(tr["t0"], x["t0"]))  # noqa: E731
    d = max(tr["t1"] - tr["t0"], 1e-6)
    pre = next((x["nombre"] for x in rec if x["k"] == "preset" and ov(x) > 0.5 * d), None)
    modo = "aroll"
    for x in rec:
        if x["k"] == "broll" and ov(x) > 0.5 * d:
            modo = {"insert": "full"}.get(x["modo"], x["modo"])
            break
    zoom = any(x["k"] == "zoom" and ov(x) > 0.5 * d for x in rec)
    clip = next((x["nombre"] for x in rec if x["k"] == "broll" and ov(x) > 0.5 * d), None)
    return {"preset": pre, "modo": modo, "zoom": zoom, "clip": clip}


def comparten(a, b):
    if a["preset"] == b["preset"]:
        return "mismo preset" if a["preset"] else "ambos sólo subtítulo"
    if (a["modo"], a["zoom"]) == (b["modo"], b["zoom"]):
        return f"mismo encuadre ({a['modo']}{' + zoom' if a['zoom'] else ''})"
    if a["modo"] == b["modo"] == "full" and a["clip"] != b["clip"]:
        return "ambos b-roll full"
    return None


def analizar(proy, pieza, db=20.0, min_ms=50.0, tol=0.08, presets=None):
    T = _tanda(proy)
    W, Bs, tl = bordes(T, pieza, db, min_ms, recortes=True)
    o = LT._off(tl)
    fin = float(tl.get("out_end") or W[-1]["e"]) + o
    tr = tramos_de(W, Bs)
    rec = recursos(T, pieza, o, presets)
    viol, viol_broll = [], []
    for x in rec:
        for t, lado in ((x["t0"], "entra"), (x["t1"], "sale")):
            if x["k"] == "broll":
                # 17-11 (Leandro «si, pasalo», ritmo Magic Clean): el b-roll se ancla a PALABRAS (entra 0,04 s antes de la 1.ª,
                # sale 0,10 s después de la última — `tope_broll.ventana_ancla`), no a la minipausa → «en plena voz» SÓLO si el
                # borde PARTE una palabra (`tope_broll.parte_palabra`); en el hueco entre dos palabras está bien
                pw = TB.parte_palabra(t, W, tol)
                if pw is not None and tol < t < fin - tol:
                    viol.append(f"broll «{x['nombre']}»{(' [' + x['modo'] + ']') if x['modo'] else ''} {lado} en {t:.2f} s EN PLENA VOZ "
                                f"(parte «{pw['text']}» {pw['s']:.2f}-{pw['e']:.2f})")
                    viol_broll.append(viol[-1])
                continue
            if not _en_borde(t, Bs, fin, tol):
                c = _cercano(t, Bs)
                dd = 0 if c is None else (0 if c["lo"] <= t <= c["hi"] else min(abs(c["lo"] - t), abs(c["hi"] - t)))
                viol.append(f"{x['k']} «{x['nombre']}»{(' [' + x['modo'] + ']') if x['modo'] else ''} {lado} en {t:.2f} s EN PLENA VOZ"
                            + (f" (borde más cercano a {dd * 1000:.0f} ms)" if c else ""))
                if x["k"] == "broll":
                    viol_broll.append(viol[-1])
    por_or = {}
    for t in tr:
        por_or.setdefault(t["oracion"], []).append(t)
    sin_compartir = []
    n_multi = 0
    for oi, ts in por_or.items():
        if len(ts) < 3:
            continue
        n_multi += 1
        sig = [_tratamiento(t, rec) for t in ts]
        if not any(comparten(sig[a], sig[b]) for a in range(len(ts)) for b in range(a + 1, len(ts))):
            sin_compartir.append(f"oración {oi + 1} «{' | '.join(t['texto'][:22] for t in ts)}»: {len(ts)} tramos y ninguno comparte "
                                 f"tratamiento ({'; '.join((s['preset'] or 'sub') + '/' + s['modo'] + ('+zoom' if s['zoom'] else '') for s in sig)})")
    return {"pieza": f"{T}/{pieza}", "palabras": len(W), "bordes": len(Bs), "pausas": sum(1 for b in Bs if b["tipo"] == "minipausa"),
            "tramos": tr, "recursos": rec, "plena_voz": viol, "plena_voz_broll": viol_broll, "sin_compartir": sin_compartir, "oraciones_multi": n_multi,
            "n_bordes_recurso": 2 * len(rec)}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("proy")
    ap.add_argument("pieza", nargs="+")
    ap.add_argument("--db", type=float, default=20.0)
    ap.add_argument("--min-ms", type=float, default=50.0)
    ap.add_argument("--tol", type=float, default=0.08)
    ap.add_argument("--tramos", action="store_true", help="lista los tramos (texto + t0/t1)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--alarma", action="store_true",
                    help="03-11 (lo corre el cierre): sale 1 SÓLO por bordes de B-ROLL en plena voz; lo demás es info")
    a = ap.parse_args()
    rc, res = 0, []
    for pz in a.pieza:
        try:
            R = analizar(a.proy, pz, a.db, a.min_ms, a.tol)
        except LT.NoAplica as e:
            print(f"tramos_minipausa: {pz} no aplica ({e})")
            rc = max(rc, 2) if rc != 1 else 1
            continue
        res.append(R)
        v = len(R["plena_voz_broll"]) if a.alarma else len(R["plena_voz"]) + len(R["sin_compartir"])
        print(f"tramos_minipausa {R['pieza']}: {len(R['tramos'])} tramos ({R['pausas']} minipausas) · {len(R['recursos'])} recursos "
              f"({R['n_bordes_recurso']} bordes) · en plena voz {len(R['plena_voz'])} · oraciones ≥3 tramos {R['oraciones_multi']} "
              f"sin compartir {len(R['sin_compartir'])}")
        if a.tramos:
            for t in R["tramos"]:
                print(f"   {t['t0']:6.2f}-{t['t1']:6.2f} o{t['oracion'] + 1:<2} «{t['texto'][:60]}»")
        for l in R["plena_voz"] + R["sin_compartir"]:
            print(("   !! " if not a.alarma or l in R["plena_voz_broll"] else "   · (info) ") + l)
        if v:
            rc = 1
    if a.json:
        print(json.dumps([{k: v for k, v in R.items() if k not in ("tramos", "recursos")} for R in res], ensure_ascii=False))
    return rc


if __name__ == "__main__":
    sys.exit(main())
