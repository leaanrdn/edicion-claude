# -*- coding: utf-8 -*-
"""cartel_hook_una_altura.py — GATE del cierre (16-10, R75-H19 ad5/ad6): el cartel del HOOK queda en UNA sola altura.

    python scripts/verificar/cartel_hook_una_altura.py <proy> <adN> [--sin-video] [--cfg-json X.json] [--tol-y 24] [--tol-x 60]
    (estilo `renglon` = titular apilado por renglones: no aplica) (rc 0 verde · rc 1 ROJO · NO declarable. <proy> relativo a Downloads o absoluto)

REGLA (reglas/SUBS-CARTELES-OVERLAYS.md § Cartel del hook, 16-10, Leandro: «el cartel inicial siempre persiste en la misma
altura»): el cartel del hook tiene UNA posición en todo su tramo, aunque cambien las tomas o b-roll debajo; nunca partido en
dos tramos a distinta y, y nunca «declarado». Una falsa cabeza (hojas, oído 3D) se confirma con `leer_frames` y va
`texto_vs_cara_final --visto`; el cartel NO se mueve para esquivarla.
MIDE (1) CONFIG: carteles de `_edicion.json` (str / lista {texto, opts}) o `edit/compose.json` `carteles`. Hook = los que
arrancan en ≤ 0,6 s y los que le siguen encadenados (hueco ≤ 0,35 s). Más de una posición (`--y`/`--y-manual`/`--x-manual`/
`--banda`, o cx/cy en compose) entre ellos = ROJO. (2) VIDEO (si existen edit/final_txt.mp4 y edit/final.mp4): la caja del
cartel (diferencia entre los dos, cada 0,25 s, sin 0,4 s de entrada/salida) no cambia de y > tol-y ni de x > tol-x.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
W, H = 1080, 1920
HOOK_ARRANCA = 0.6
HUECO = 0.35


def _num(o, flag, tipo=float):
    m = re.search(rf"{re.escape(flag)}\s+(-?[\d.]+)", o)
    return tipo(m.group(1)) if m else None


def _pos_opts(o):
    b = re.search(r"--banda\s+(\w+)", o)
    return (_num(o, "--y", int), _num(o, "--y-manual", int), _num(o, "--x-manual", int), b.group(1) if b else None)


def _item(texto, o):
    h = _num(o, "--hasta")
    return {"desde": _num(o, "--desde") or 0.0, "hasta": 3.0 if h is None else h,
            "pos": _pos_opts(o), "texto": str(texto)[:30], "renglon": "--estilo renglon" in o, "split": "--split" in o}


def carteles_de(ed_pieza, comp):
    """[{desde, hasta, pos, texto}] — pos = tupla comparable de la posición declarada."""
    if comp and comp.get("carteles"):
        return [{"desde": float(c.get("t0", 0.0)), "hasta": float(c.get("t1", 3.0)),
                 "pos": (c.get("cx"), c.get("cy")), "texto": str(c.get("texto", ""))[:30]} for c in comp["carteles"]]
    cv = (ed_pieza or {}).get("cartel")
    if isinstance(cv, list):
        # 22-10 noche (Leandro, H46 ad1 «3» agrandado): `"eventual": true` = TEXTO EVENTUAL, no cartel → los gates de cartel
        # no aplican (mismo trato que `renglon`)
        return [dict(_item(c.get("texto", ""), str(c.get("opts", ""))), **({"renglon": True} if c.get("eventual") else {}))
                for c in cv if isinstance(c, dict)]
    if cv:
        return [_item(cv, str((ed_pieza or {}).get("cartel_opts", "")))]
    return []


def tramo_hook(cs):
    # estilo `renglon` = titular en RENGLONES apilados (cada renglón tiene su y por diseño, FOUNDER-H35 ad7): no es un cartel partido
    cs = sorted((c for c in cs if not c.get("renglon")), key=lambda c: c["desde"])
    if not cs or cs[0]["desde"] > HOOK_ARRANCA:
        return []
    ch = [cs[0]]
    for c in cs[1:]:
        if c["desde"] <= ch[-1]["hasta"] + HUECO:
            ch.append(c)
        else:
            break
    return ch


def _centros_sidecars(edit):
    """[cy medido por fase] si hay >=2 final_txt*.json TODOS sin fondo (sombra/contorno) con y+tinta; si no, None."""
    cs = []
    try:
        scs = sorted(edit.glob("final_txt*.json"))
        if len(scs) < 2:
            return None
        for p in scs:
            d = json.loads(p.read_text(encoding="utf-8"))
            if d.get("estilo") not in ("sombra", "contorno"):
                return None
            for f in d.get("fases") or []:
                if f.get("y") is None or f.get("tinta_top") is None or f.get("tinta_bot") is None:
                    return None
                cs.append(f["y"] + (f["tinta_top"] + f["tinta_bot"]) / 2)
    except Exception:
        return None
    return cs if len(cs) >= 2 else None


def medir_video(edit, d0, d1, tol_y, tol_x):
    """-> (rojos[str], info[str]). Caja del cartel por diferencia final_txt − final."""
    con, sin = edit / "final_txt.mp4", edit / "final.mp4"
    if not (con.exists() and sin.exists()):
        return [], ["video: sin final_txt.mp4/final.mp4 (sólo config)"]
    import numpy as np
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from sub_vs_cabeza_pip import leer_video
    paso = 0.25
    n = max(1, int(round((d1 - d0) / paso)))
    A = leer_video(con, W, H, d0, paso, n, gris=True)
    B = leer_video(sin, W, H, d0, paso, n, gris=True)
    cajas = []
    # 22-10 TANDAS (varios final_txt*.json, una por apertura): umbral 30 (las palabras ROJAS en gris dan diff ~40 y
    # quedaban fuera de la caja) y no se miden los 0,4 s de entrada de cada tanda (fundido/slide a medias).
    umbral, arranques = 60, []
    try:
        import json as _j0
        _scs = sorted(edit.glob("final_txt*.json"))
        if len(_scs) > 1:
            umbral = 30
            arranques = [float(f["t0"]) for p in _scs for f in (_j0.loads(p.read_text(encoding="utf-8")).get("fases") or []) if f.get("t0") is not None]
    except Exception:
        pass
    for i in range(min(len(A), len(B))):
        t = d0 + i * paso
        if t < d0 + 0.4 or t > d1 - 0.4:
            continue
        if any(s + 0.01 < t < s + 0.4 + 0.01 for s in arranques):
            continue
        d = np.abs(A[i].astype(np.int16) - B[i].astype(np.int16)) > umbral
        f = np.where(d.sum(1) >= 12)[0]
        c = np.where(d.sum(0) >= 12)[0]
        if len(f) and len(c):
            cajas.append((t, int(f.min()), int(f.max()), int(c.min()), int(c.max())))
    if len(cajas) < 2:
        return [], [f"video: {len(cajas)} cuadro(s) con cartel medibles en {d0:.1f}-{d1:.1f} s"]
    y0s = [c[1] for c in cajas]
    x0s = [c[3] for c in cajas]
    try:   # 21-10: cartel EN FASES (texto_pantalla): las fases se reemplazan a la misma altura = MISMO CENTRO; cada fase tiene su alto y su ancho
        import json as _j
        en_fases = any(len(_j.loads(p.read_text(encoding="utf-8")).get("fases") or []) > 1 for p in sorted(edit.glob("final_txt*.json")))
    except Exception:
        en_fases = False
    # 22-10 (Leandro/coordinador): en X los carteles van CENTRADOS -> se compara el CENTRO x (cx), no el borde izquierdo
    # (tandas sin fondo de ancho distinto daban Δx de borde falso). La y sigue igual (centro si hay fases, tope si no).
    x0s = [(c[3] + c[4]) / 2 for c in cajas]
    try:
        en_fases = en_fases or len(list(edit.glob("final_txt*.json"))) > 1   # tandas = varios sidecars: mismo centro en y
    except Exception:
        pass
    if en_fases:
        y0s = [(c[1] + c[2]) / 2 for c in cajas]
    dy, dx = max(y0s) - min(y0s), max(x0s) - min(x0s)
    info = [f"video: {len(cajas)} cuadros {d0:.1f}-{d1:.1f} s · caja y {min(y0s)}-{max(y0s)} (Δ{dy}) · x {min(x0s)}-{max(x0s)} (Δ{dx})"]
    rojos = []
    if dy > tol_y or dx > tol_x:
        rojos.append(f"la caja del cartel del hook CAMBIA de lugar en el video (Δy {dy} px > {tol_y} o Δx {dx} px > {tol_x})")
    return rojos, info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--sin-video", action="store_true")
    ap.add_argument("--cfg-json", help="prueba: json {'cartel': …, 'cartel_opts': …} en vez de _edicion.json")
    ap.add_argument("--tol-y", type=int, default=24)
    ap.add_argument("--tol-x", type=int, default=60)
    a = ap.parse_args()
    t = Path(a.tanda)
    tdir = t if t.is_absolute() else DL / a.tanda
    if not tdir.is_dir():                         # 16-10: carpeta con el TIPO (H29-REF) -> resolvedor
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
        import tanda_nombre as _TN
        tdir = _TN.dl_dir(a.tanda)
    if not tdir.is_dir() and not a.cfg_json:      # 16-10: gate NO declarable: sin carpeta NO pasa en verde
        print(f"cartel_hook_una_altura {a.tanda} {a.pieza}: ROJO - no encuentro la carpeta de la tanda ({tdir})")
        return 1
    edit = tdir / a.pieza / "edit"
    if a.cfg_json:
        pc, comp = json.loads(Path(a.cfg_json).read_text(encoding="utf-8")), {}
    else:
        try:
            ed = json.loads((tdir / "_edicion.json").read_text(encoding="utf-8"))
        except Exception:
            ed = {}
        pc = ed.get(a.pieza) if isinstance(ed.get(a.pieza), dict) else {}
        try:
            comp = json.loads((edit / "compose.json").read_text(encoding="utf-8")) if (edit / "compose.json").exists() else {}
        except Exception:
            comp = {}
    ch = tramo_hook(carteles_de(pc, comp))
    if not ch:
        print(f"cartel_hook_una_altura {tdir.name} {a.pieza}: sin cartel de hook (no aplica)")
        return 0
    rojos, pos = [], []
    for c in ch:
        if c["pos"] not in pos:
            pos.append(c["pos"])
    # 22-10 TANDAS SIN FONDO (>=2 final_txt*.json, estilo sombra/contorno): cada tanda se centra en el mismo espacio con su
    # propio tamaño -> los --y-manual declarados difieren por construcción. Se compara el CENTRO Y MEDIDO del sidecar
    # (y + (tinta_top+tinta_bot)/2) con tol_y, no la posición declarada. Cartel único o con fondo: como antes.
    centros = _centros_sidecars(edit) if not a.cfg_json else None
    if centros:
        dyc = max(centros) - min(centros)
        pos = pos[:1]
        if dyc > a.tol_y:
            rojos.append(f"las tandas del cartel (sin fondo) tienen el CENTRO y medido en {len(centros)} alturas: "
                         f"{', '.join(f'{c:g}' for c in centros)} (Δy {dyc:g} px > {a.tol_y}) — UNA sola altura")
    if len(pos) > 1:
        rojos.append(f"el cartel del hook está en {len(ch)} tramos con {len(pos)} posiciones distintas: "
                     + "; ".join(f"{c['desde']:g}-{c['hasta']:g} s {c['pos']}" for c in ch)
                     + " — UNA sola altura; la falsa cabeza se confirma con leer_frames + texto_vs_cara_final --visto")
    d0, d1 = ch[0]["desde"], ch[-1]["hasta"]
    info = [f"config: {len(ch)} cartel(es) en el tramo del hook {d0:g}-{d1:g} s · {len(pos)} posición(es)"]
    if not a.sin_video and not a.cfg_json:
        r, i = medir_video(edit, d0, d1, a.tol_y, a.tol_x)
        rojos += r
        info += i
    for l in info:
        print("  " + l)
    if rojos:
        for r in rojos:
            print("  ROJO: " + r)
        print("cartel_hook_una_altura: ROJO (NO declarable)")
        return 1
    print("cartel_hook_una_altura: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
