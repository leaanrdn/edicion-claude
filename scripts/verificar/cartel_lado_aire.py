# -*- coding: utf-8 -*-
"""cartel_lado_aire.py — GATE del cierre NO DECLARABLE (22-10, Leandro «ESTA ES CLAVE»): el CARTEL / texto en pantalla va del
LADO DE LA CABEZA CON MÁS AIRE.

    .venv-voz/Scripts/python.exe scripts/verificar/cartel_lado_aire.py <proy> <adN> [--ratio 1.3] [--min-px 80] [--paso 0.5]
    (rc 0 verde · rc 1 ROJO · <proy> relativo a Downloads o absoluto)

MIDE, por cada cartel de `_edicion.json`/compose.json (con o sin fondo; `renglon` = titular apilado no aplica):
  · AIRE ARRIBA = borde de arriba del encuadre (y=0) → pelo del a-roll (`pelo_aroll`, YuNet; el más alto del tramo).
  · AIRE ABAJO  = mentón (`cartel_centro_hueco.menton_tramo`, el más bajo del tramo; MENTÓN COMÚN si hay ≥2 tandas) → 1920 (borde del cuadro; T1 22-10).
  · LADO DEL CARTEL = la caja de la diferencia final_txt − final (cuadro entero): su centro por debajo del medio de la cabeza = abajo.
ROJO si el cartel quedó en el lado con MENOS aire y el otro lado tiene ≥ RATIO (1,3×) Y ≥ MIN_PX (80 px) más.
Sin cartel / sin cara medible en el a-roll (b-roll a pantalla completa, split) = NO APLICA (OK con la línea). CPU sólo.
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cartel_hook_una_altura as CH   # noqa: E402
import cartel_centro_hueco as CC      # noqa: E402
import pelo_aroll as PA               # noqa: E402

W, H = CC.W, CC.H
RATIO, MIN_PX = 1.3, 80


def caja_cartel(con, sin, d0, d1, paso, margen=0.4):
    """bbox (x0,y0,x1,y1 en 1920) de final_txt − final en TODO el cuadro (mediana de las muestras) o None."""
    n = max(1, int((d1 - d0) / paso))
    A, B = CC.cuadros(con, d0, paso, n), CC.cuadros(sin, d0, paso, n)
    cajas = []
    for i in range(min(len(A), len(B))):
        t = d0 + i * paso
        if t < d0 + margen or t > d1 - margen:
            continue
        d = np.abs(A[i].astype(np.int16) - B[i].astype(np.int16)).max(2) > 60
        f, c = np.where(d.sum(1) >= 6)[0], np.where(d.sum(0) >= 6)[0]
        if len(f) and len(c):
            cajas.append((c.min() * 2, f.min() * 2, c.max() * 2, f.max() * 2))
    if not cajas:
        return None
    arr = np.array(cajas)
    return tuple(int(np.median(arr[:, k])) for k in range(4))


def subtramos(comp, d0, d1, splits=(), min_s=0.25):
    """Como `_sub_pips`, pero los planos de `split.json` (modo split) que tocan el cartel son sub-tramos 'split' con su plano."""
    sp = sorted(((max(d0, float(p["t0"])), min(d1, float(p["t1"])), p) for p in splits
                 if p.get("modo", "split") == "split" and float(p["t0"]) < d1 - 1e-3 and float(p["t1"]) > d0 + 1e-3),
                key=lambda z: z[0])
    out, cur = [], d0
    for a0, a1, p in sp:
        if a0 > cur + 1e-3:
            out += [s for s in _sub_pips(comp, cur, a0, min_s) if s[1] - s[0] >= min_s]
        if a1 - a0 >= min_s:
            ordn = p.get("orden")
            if ordn in ("clip_arriba", "clip_abajo"):
                out.append((a0, a1, "split", ordn))
            else:
                out.append((a0, a1, "noap", f"split con orden «{ordn}» no reconocido (no se sabe qué mitad es el a-roll)"))
        cur = max(cur, a1)
    if cur < d1 - 1e-3:
        out += _sub_pips(comp, cur, d1, min_s)
    return out or [(d0, d1, "full", None)]


def _sub_pips(comp, d0, d1, min_s=0.25):
    """26-10: parte [d0,d1] en sub-tramos por geometría -> [(s0, s1, estado, pip|motivo)]. 'full' = a-roll entero (sin pip) ·
    'pip' = ese PIP · 'noap' = PIP sin crop/alto/y (no se puede escalar). Pips contiguos de igual geometría se funden.
    Sub-tramos < min_s se descartan (no hay cara medible en 0,25 s). Manda el PEOR de los sub-tramos (lo decide main)."""
    def geo(q):
        return (tuple(q.get("crop") or ()), q.get("alto"), q.get("ancho"), q.get("x"), q.get("y"))
    ps = sorted((q for q in (comp.get("pips") or []) if float(q["t0"]) < d1 - 1e-3 and float(q["t1"]) > d0 + 1e-3),
                key=lambda q: float(q["t0"]))
    segs = []
    cur = d0
    for q in ps:
        a0, a1 = max(d0, float(q["t0"])), min(d1, float(q["t1"]))
        if a0 > cur + 1e-3:
            segs.append([cur, a0, None])
        if segs and segs[-1][2] is not None and geo(segs[-1][2]) == geo(q) and abs(segs[-1][1] - a0) < 0.06:
            segs[-1][1] = a1
        else:
            segs.append([max(cur, a0), a1, q])
        cur = max(cur, a1)
    if cur < d1 - 1e-3:
        segs.append([cur, d1, None])
    if not segs:
        segs = [[d0, d1, None]]
    out = []
    for s0, s1, q in segs:
        if s1 - s0 < min_s:
            continue
        if q is None:
            out.append((s0, s1, "full", None))
        elif not q.get("crop") or len(q["crop"]) != 4 or q.get("y") is None or not (q.get("alto") or q.get("ancho")):
            out.append((s0, s1, "noap", "PIP sin crop/alto/y en compose.json (no se puede escalar la cabeza)"))
        else:
            out.append((s0, s1, "pip", q))
    return out or [(d0, d1, "full", None)]


def a_salida_pip(q, y):
    """y (px de 1920 del a-roll entero) -> y en el cuadro de salida, según crop/alto|ancho/y del pip."""
    cx0, cy0, cx1, cy1 = [float(v) for v in q["crop"]]
    esc = (float(q["alto"]) * H / (cy1 - cy0)) if q.get("alto") else (float(q["ancho"]) / (cx1 - cx0))
    return int(round(float(q["y"]) + (y - cy0) * esc))


def medir_split(edit, s0, s1, costura, persona_abajo, paso=0.25):
    """26-10: pelo/mentón (px de SALIDA) de la persona en la mitad con a-roll de un SPLIT, YuNet sobre final.mp4 (sin cartel),
    sólo caras cuyo centro cae en esa mitad (la cara del clip de la otra mitad no cuenta). -> (pelo, mentón) o None."""
    import cv2
    src = Path(edit) / "final.mp4"
    if not src.exists() or not PA.MODELO.exists():
        return None
    yn = cv2.FaceDetectorYN.create(str(PA.MODELO), "", (W, H), 0.7, 0.3, 5000)
    n = max(1, int(round((s1 - s0) / paso)) + 1)
    pe, me = [], []
    for fr in PA._cuadros(src, max(0.0, s0), paso, n):
        _, caras = yn.detect(fr)
        if caras is None:
            continue
        for r in caras:
            x, y, w, h = [float(v) for v in r[:4]]
            cy = (y + h / 2) * 2
            if w >= 0.08 * W and ((cy > costura) if persona_abajo else (cy < costura)):
                pe.append((y - 0.10 * h) * 2); me.append((y + h) * 2)
    return (int(round(min(pe))), int(round(max(me)))) if pe else None


def evaluar(edit, d0, d1, caja, ratio=RATIO, min_px=MIN_PX, mc=None, pip=None, medido=None):
    """-> dict(aire_arriba, aire_abajo, lado, mejor, rojo:bool) o None si no hay cara medible. `medido`=(pelo, mentón) ya en salida."""
    if medido is not None:
        pelo, m = medido
    else:
        ph = PA.pelo_tramo(edit, d0, d1)
        if not ph:
            return None
        pelo = ph["pelo"]
        m = CC.menton_tramo(edit, d0, d1)
        if m is None:
            return None
    if medido is not None:
        pass
    elif pip is not None:          # 26-10: la persona en cuadro es la del PIP -> pelo/mentón en coordenadas de SALIDA
        pelo, m = a_salida_pip(pip, pelo), a_salida_pip(pip, m)
    elif mc is not None:
        m = max(m, mc)
    arr_, aba_ = max(0, pelo), max(0, CC.LIMITE_INF - m)
    cy = (caja[1] + caja[3]) / 2
    s = CC.centro_sidecar(edit, d0, d1)       # 22-10 noche: centro de MAYÚSCULA si el sidecar coincide con lo quemado
    if s and abs(s["tt"] - caja[1]) <= CC.TOL_SIDECAR and abs(s["tb"] - caja[3]) <= CC.TOL_SIDECAR:
        cy = s["c"]
    lado = "abajo" if cy > (pelo + m) / 2 else "arriba"
    chico, grande = (arr_, aba_) if lado == "arriba" else (aba_, arr_)
    rojo = grande >= ratio * max(chico, 1) and grande - chico >= min_px
    return {"pelo": pelo, "menton": m, "aire_arriba": arr_, "aire_abajo": aba_, "lado": lado,
            "mejor": "abajo" if aba_ > arr_ else "arriba", "rojo": rojo, "caja": caja}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda"); ap.add_argument("pieza")
    ap.add_argument("--ratio", type=float, default=RATIO)
    ap.add_argument("--min-px", type=int, default=MIN_PX)
    ap.add_argument("--paso", type=float, default=0.5)
    ap.add_argument("--json", action="store_true", help="última línea = json con los números (auditoría)")
    a = ap.parse_args()
    t = Path(a.tanda)
    tdir = t if t.is_absolute() else DL / a.tanda
    if not tdir.is_dir():
        sys.path.insert(0, str(EDIC / "scripts" / "comun"))
        import tanda_nombre as _TN
        tdir = _TN.dl_dir(a.tanda)
    nom = f"cartel_lado_aire {tdir.name} {a.pieza}"
    if not tdir.is_dir():
        print(f"{nom}: ROJO - no encuentro la carpeta de la tanda ({tdir})")
        return 1
    edit = tdir / a.pieza / "edit"
    try:     # 26-10: split.json (normal/invertido) -> sub-tramos 'split' con la cabeza medida en la mitad del a-roll
        spj = json.loads((edit / "split.json").read_text(encoding="utf-8")) if (edit / "split.json").exists() else {}
    except Exception:
        spj = {}
    splits = spj.get("planos") or []
    try:
        ed = json.loads((tdir / "_edicion.json").read_text(encoding="utf-8"))
    except Exception:
        ed = {}
    pc = ed.get(a.pieza) if isinstance(ed.get(a.pieza), dict) else {}
    try:
        comp = json.loads((edit / "compose.json").read_text(encoding="utf-8")) if (edit / "compose.json").exists() else {}
    except Exception:
        comp = {}
    cs = sorted((c for c in CH.carteles_de(pc, comp) if not c.get("renglon")), key=lambda c: c["desde"])
    if not cs:
        print(f"{nom}: OK - sin cartel (no aplica)")
        return 0
    con, sin = edit / "final_txt.mp4", edit / "final.mp4"
    if not (con.exists() and sin.exists()):
        print(f"{nom}: ROJO - NO VERIFICADO: faltan edit/final_txt.mp4 o edit/final.mp4")
        return 1
    mc = CC.menton_comun(edit)
    if mc is not None:
        print(f"   mentón COMÚN de las tandas del cartel (el más bajo): {mc} px")
    rojos, res, nomedible = [], [], []
    exp = []     # 26-10: cada cartel se parte en sub-tramos por geometría (full / cada PIP); manda el PEOR
    for c in cs:
        d0, d1 = c["desde"], c["hasta"]
        caja = caja_cartel(con, sin, d0, d1, min(a.paso, max(0.1, (d1 - d0) / 4)))
        if not caja:
            nomedible.append(f"{d0:g}-{d1:g} s: sin caja medible")
            print(f"   cartel {d0:g}-{d1:g} s «{c['texto']}»: NO APLICA - sin caja medible en final_txt−final")
            continue
        for s0, s1, est_, pq_ in subtramos(comp, d0, d1, splits):
            exp.append(dict(c, desde=s0, hasta=s1, _caja=caja, _est=est_, _pq=pq_))
    for c in exp:
        d0, d1, caja, est, pq = c["desde"], c["hasta"], c["_caja"], c["_est"], c["_pq"]
        if est == "noap":
            nomedible.append(f"{d0:g}-{d1:g} s: {pq}")
            print(f"   cartel {d0:g}-{d1:g} s «{c['texto']}»: NO APLICA - {pq}")
            continue
        if est == "split":
            cos = int(spj.get("costura_y", 1056))
            md = medir_split(edit, d0, d1, cos, pq == "clip_arriba")
            r = evaluar(edit, d0, d1, caja, a.ratio, a.min_px, mc, medido=md) if md else None
            if r is not None:
                print(f"   (SPLIT {pq}: a-roll en la mitad {'abajo' if pq == 'clip_arriba' else 'arriba'}, costura {cos}; "
                      f"cabeza medida en salida, pelo {r['pelo']} · mentón {r['menton']})")
        else:
            r = evaluar(edit, d0, d1, caja, a.ratio, a.min_px, mc, pq if est == "pip" else None)
        if r is not None and est == "pip":
            print(f"   (a-roll en PIP: cabeza en coordenadas de salida, pelo {r['pelo']} · mentón {r['menton']})")
        if r is None:
            nomedible.append(f"{d0:g}-{d1:g} s: sin cara medible en el a-roll")
            print(f"   cartel {d0:g}-{d1:g} s «{c['texto']}»: NO APLICA - sin cara medible en el a-roll (b-roll/split)")
            continue
        c["texto"] = " ".join(str(c["texto"]).split())
        r.update(desde=d0, hasta=d1, texto=c["texto"])
        res.append(r)
        print(f"   cartel {d0:g}-{d1:g} s «{c['texto']}»: aire ARRIBA {r['aire_arriba']} px · ABAJO {r['aire_abajo']} px · "
              f"cartel {r['lado'].upper()} (y {caja[1]}-{caja[3]})" + ("  <-- LADO CON MENOS AIRE" if r["rojo"] else ""))
        # 22-10 noche (Leandro: «es prioridad inicial o mayoritaria, PERO rige la diferenciación creativa»): el lado con MENOS
        # aire vale si el plan lo declara como VARIANTE (`_edicion.json[adN].cartel_lado_variante` = "arriba"|"abajo").
        if r["rojo"] and pc.get("cartel_lado_variante") == r["lado"]:
            print(f"     VARIANTE declarada (cartel_lado_variante={r['lado']}): diferenciación creativa, no es rojo")
        elif r["rojo"]:
            rojos.append(f"{d0:g}-{d1:g} s «{c['texto'][:30]}»: cartel {r['lado']} ({r['aire_' + r['lado']]} px) y el lado {r['mejor']} "
                         f"tiene {r['aire_' + r['mejor']]} px (≥{a.ratio:g}× y ≥{a.min_px} px más)")
    if a.json:
        print("JSON " + json.dumps([{k: v for k, v in r.items() if k != "caja"} for r in res], ensure_ascii=False))
    if rojos:
        for r in rojos:
            print("  ROJO: " + r)
        print(f"{nom}: ROJO (NO declarable) - el cartel va del lado de la cabeza con MÁS aire (texto_pantalla --lado abajo|arriba, o --y-manual en el lado grande)")
        return 1
    extra = (" · NO APLICA en %d: " % len(nomedible) + "; ".join(nomedible)) if nomedible else ""
    print(f"{nom}: OK" + (extra if res else " - nada medible" + extra))
    return 0


if __name__ == "__main__":
    sys.exit(main())
