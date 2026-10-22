# -*- coding: utf-8 -*-
"""BANCO B · ¿HABLA en cuadro o es VO? por plano con persona: boca (mediapipe, cache de banco_b_boca.py) contra la voz
(envolvente RMS del audio + palabras de Whisper de edit/transcripts). Sin Gemini.

    .venv-voz/Scripts/python.exe scripts/analisis/banco_b_habla.py [--tabla] [--eval]

Candidatos (cada uno da un puntaje por plano; el umbral es UNO solo para todas las referencias):
  jaw_corr    correlacion de Pearson entre jawOpen (blendshape) y la envolvente RMS (dB), mejor retraso +-0,25 s
  aper_corr   idem con la apertura de labios por landmarks
  mov_corr    idem con el movimiento (|dif. de cuadros|) dentro de la caja de la boca
  jaw_amp     p90-p10 de jawOpen en el plano (la boca se abre y cierra)
  mov_rel     mediana de (movimiento de la boca) / (movimiento de la frente + movimiento global): movimiento LOCALIZADO
  jaw_hab     media de jawOpen en habla menos en silencio (palabras de Whisper)
  combo       jaw_amp y mov_rel juntos (regla simple, ver `puntaje_combo`)
Verdad: quien == aroll -> habla = SI (persona principal que habla sola en cuadro);
        quien == broll con composicion full y persona -> NO (convencion de la verdad: VO; no probado con labios a 2 fps).
        split / insert / pip / placa: no se miden (la verdad no registra si la persona de adentro habla).
Un plano sin cara medible (< 40 % de cuadros) se predice NO.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from banco_b_comun import BANCO, CACHE, REFS, guardar, planos_verdad, transcript  # noqa: E402

MARGEN = 0.2
LAG = 0.25


def series(ref):
    d = json.loads((CACHE / f"{ref}_boca.json").read_text(encoding="utf8"))
    rms = json.loads((CACHE / f"{ref}_rms.json").read_text(encoding="utf8"))["rms"]
    return series_de(d, rms, transcript(ref))


def series_de(d, rms, words):
    """Series por cuadro desde los datos EN MEMORIA (sin rutas de R68): d = {"cuadros": [...], "_seg": {"fps": N}} de
    banco_b_boca.extraer, rms = envolvente a esos fps, words = palabras de Whisper [{start, end}] (o [])."""
    fps = d["_seg"]["fps"]
    b = d["cuadros"]
    rms = np.array(rms, np.float32)
    n = min(len(b), len(rms))
    g = lambda k: np.array([c.get(k, np.nan) for c in b[:n]], np.float32)  # noqa: E731
    habla = np.zeros(n, bool)
    for w in words:
        a, e = int((w["start"] - 0.05) * fps), int((w["end"] + 0.05) * fps) + 1
        habla[max(0, a):max(0, e)] = True
    return {"fps": fps, "t": np.array([c["t"] for c in b[:n]]), "ok": np.array([c["ok"] for c in b[:n]], bool),
            "jaw": g("jaw"), "aper": g("aper"), "mov": g("mov"), "movf": g("movf"), "gmov": g("gmov"),
            "rms": rms[:n], "habla": habla}


def suavizar(x, k=3):
    y = np.where(np.isnan(x), np.nanmedian(x) if np.any(~np.isnan(x)) else 0, x)
    return np.convolve(y, np.ones(k) / k, mode="same") if len(y) >= k else y


def corr_lag(a, b, fps):
    """Mejor correlacion de Pearson a retrasos +-LAG s (la voz y el cuadro no estan perfectamente alineados)."""
    best = None
    for L in range(-int(LAG * fps), int(LAG * fps) + 1):
        x, y = (a[L:], b[:len(b) - L]) if L >= 0 else (a[:L], b[-L:])
        m = ~(np.isnan(x) | np.isnan(y))
        if m.sum() < 8 or np.std(x[m]) < 1e-6 or np.std(y[m]) < 1e-6:
            continue
        c = float(np.corrcoef(x[m], y[m])[0, 1])
        best = c if best is None else max(best, c)
    return best


def medir_plano(S, t0, t1):
    a, b = t0 + MARGEN, t1 - MARGEN
    if b - a < 0.4:
        a, b = t0, t1
    m = (S["t"] >= a) & (S["t"] < b)
    n = int(m.sum())
    out = {"n": n, "cara_frac": float(S["ok"][m].mean()) if n else 0.0}
    if n < 6 or out["cara_frac"] < 0.4:
        return out
    fps = S["fps"]
    rd = 20 * np.log10(np.maximum(S["rms"][m], 1e-5))
    jaw, aper, mov, movf, gmov = S["jaw"][m], S["aper"][m], S["mov"][m], S["movf"][m], S["gmov"][m]
    out["jaw_corr"] = corr_lag(suavizar(jaw), suavizar(rd), fps)
    out["aper_corr"] = corr_lag(suavizar(aper), suavizar(rd), fps)
    out["mov_corr"] = corr_lag(suavizar(mov), suavizar(rd), fps)
    j = jaw[~np.isnan(jaw)]
    out["jaw_amp"] = float(np.percentile(j, 90) - np.percentile(j, 10)) if len(j) >= 6 else None
    mm = ~(np.isnan(mov) | np.isnan(movf) | np.isnan(gmov))
    out["mov_rel"] = float(np.median(mov[mm] / (movf[mm] + gmov[mm] + 0.5))) if mm.sum() >= 6 else None
    if out["jaw_amp"] is not None and out["mov_rel"] is not None:
        # combo: media de los dos puntajes normalizados a su mitad de rango (amp 0,2 ~ rel 1,0)
        out["combo"] = 0.5 * (out["jaw_amp"] / 0.2 + out["mov_rel"] / 1.0)
    h = S["habla"][m] & S["ok"][m]
    s = (~S["habla"][m]) & S["ok"][m]
    out["habla_frac"] = float(S["habla"][m].mean())
    out["jaw_hab"] = float(np.nanmean(jaw[h]) - np.nanmean(jaw[s])) if h.sum() >= 4 and s.sum() >= 4 else None
    return out


def verdad_habla(p):
    if p["quien"] == "aroll":
        return True
    if p["quien"] == "broll" and p["composicion"] == "full":
        return False
    return None


def filas():
    out = []
    for ref in REFS:
        S = series(ref)
        for k, p in enumerate(planos_verdad(ref)):
            m = medir_plano(S, p["t0"], p["t1"])
            out.append({"ref": ref, "k": k, "t0": p["t0"], "t1": p["t1"], "quien": p["quien"],
                        "comp": p["composicion"], "tipo": p["tipo_imagen"], "habla": verdad_habla(p), **m})
    return out


def auc(pos, neg):
    if not pos or not neg:
        return None
    s = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
    return s / (len(pos) * len(neg))


def mejor_umbral(F, campo):
    """Umbral unico que maximiza la exactitud sobre TODOS los planos con verdad (sin cara/sin puntaje = predice NO)."""
    vs = sorted({r[campo] for r in F if r.get(campo) is not None})
    cand = [(a + b) / 2 for a, b in zip(vs, vs[1:])]
    mejor = (-1, None)
    for u in cand:
        ok = sum((r.get(campo) is not None and r[campo] > u) == r["habla"] for r in F)
        if ok > mejor[0]:
            mejor = (ok, u)
    return mejor


def main():
    F = [r for r in filas() if r["habla"] is not None]
    f = lambda v: "  -  " if v is None else f"{v:5.2f}"  # noqa: E731
    if "--tabla" in sys.argv:
        for r in F:
            print(r["ref"][-3:], r["k"], f"{r['t0']:.1f}-{r['t1']:.1f}", "SI" if r["habla"] else "no", r["tipo"][:8],
                  "cf", f(r["cara_frac"]), "jc", f(r.get("jaw_corr")), "ac", f(r.get("aper_corr")),
                  "mc", f(r.get("mov_corr")), "amp", f(r.get("jaw_amp")), "rel", f(r.get("mov_rel")),
                  "jh", f(r.get("jaw_hab")))
    n = len(F)
    pos = sum(r["habla"] for r in F)
    print(f"planos con verdad HABLA: {n} (SI {pos}, no {n - pos})")
    res = {}
    for campo in ("jaw_corr", "aper_corr", "mov_corr", "jaw_amp", "mov_rel", "jaw_hab", "combo"):
        P = [r[campo] for r in F if r["habla"] and r.get(campo) is not None]
        N = [r[campo] for r in F if not r["habla"] and r.get(campo) is not None]
        ok, u = mejor_umbral(F, campo)
        # leave-one-ref-out: el umbral se elige SIN la referencia evaluada
        loo = 0
        for ref in REFS:
            tr = [r for r in F if r["ref"] != ref]
            te = [r for r in F if r["ref"] == ref]
            _, uu = mejor_umbral(tr, campo)
            loo += sum((r.get(campo) is not None and r[campo] > uu) == r["habla"] for r in te) if uu is not None else 0
        res[campo] = {"auc": auc(P, N), "umbral": u, "acierto": ok, "den": n, "loo": loo}
        print(f"{campo:10s} AUC {res[campo]['auc'] if res[campo]['auc'] is None else round(res[campo]['auc'], 3)}  "
              f"umbral {None if u is None else round(u, 3)}  acierto {ok}/{n}  LOO {loo}/{n}")
    guardar(BANCO / "habla_filas.json", {"filas": F, "res": res})


if __name__ == "__main__":
    main()
