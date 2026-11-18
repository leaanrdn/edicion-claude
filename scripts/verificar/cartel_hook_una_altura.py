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
30-10 (H68-R2 ad4): los TEXTOS EVENTUALES de la lista (`"eventual": true` o `--eventual`) NO son cartel en ninguna de las
dos medidas: su sidecar (`final_txt*.json`, reconocido por texto + desde/hasta) no cuenta como tanda y sus filas se borran de
la diferencia en su tramo. Antes la caja unía cartel arriba + eventual abajo (Δy 657 = «partido»); en H66-R3 ad1 daba OK
de casualidad (el eventual tapaba TODOS los cuadros medidos y la caja unida no cambiaba).
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import zonas as Z  # noqa: E402  F1-b (03-11)
W, H = Z.W, Z.H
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


def es_eventual(c):
    """30-10: ítem de la lista `cartel` que es TEXTO EVENTUAL: `"eventual": true` o el flag EXPLÍCITO `--eventual` en opts
    (la regla implícita de texto_pantalla «--desde > 0 sin --cartel» NO se usa: un cartel encadenado sin --cartel seguiría
    contando como cartel acá, que es lo que el gate tiene que vigilar)."""
    return isinstance(c, dict) and (bool(c.get("eventual")) or bool(re.search(r"--eventual\b", str(c.get("opts", "")))))


def carteles_de(ed_pieza, comp):
    """[{desde, hasta, pos, texto}] — pos = tupla comparable de la posición declarada."""
    if comp and comp.get("carteles"):
        return [{"desde": float(c.get("t0", 0.0)), "hasta": float(c.get("t1", 3.0)),
                 "pos": (c.get("cx"), c.get("cy")), "texto": str(c.get("texto", ""))[:30]} for c in comp["carteles"]]
    cv = (ed_pieza or {}).get("cartel")
    if isinstance(cv, list):
        # 22-10 noche (Leandro, H46 ad1 «3» agrandado): `"eventual": true` = TEXTO EVENTUAL, no cartel → los gates de cartel
        # no aplican (mismo trato que `renglon`)
        return [dict(_item(c.get("texto", ""), str(c.get("opts", ""))), **({"renglon": True} if es_eventual(c) else {}))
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


def _norm_txt(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", str(s or ""))
    return "".join(ch for ch in s if ch.isalnum()).casefold()


def sidecars_eventuales(edit, cv):
    """30-10 (H68-R2 ad4): {Path} de los `final_txt*.json` que son de un TEXTO EVENTUAL de la lista `cartel` (cada capa de la
    lista escribe su sidecar: ítem i → final_txt_{i+1}.json, el último → final_txt.json). Se reconoce por `"eventual": true` en
    el sidecar o por texto + desde/hasta iguales a un ítem eventual de `_edicion.json`. Un eventual NUNCA es «otra altura del
    cartel»: sus sidecars no cuentan como tanda del cartel y su franja se saca de la caja medida en el video."""
    out = set()
    if not isinstance(cv, list):
        return out
    evs, noev = [], []
    for c in cv:
        if not isinstance(c, dict):
            continue
        o = str(c.get("opts", ""))
        fila = (_norm_txt(c.get("texto", "")), _num(o, "--desde") or 0.0, _num(o, "--hasta"))
        (evs if es_eventual(c) else noev).append(fila)
    try:
        scs = sorted(edit.glob("final_txt*.json"))
    except Exception:
        return out

    def _mismo_t(a, b):
        return (a is None and b is None) or (a is not None and b is not None and abs(float(a) - float(b)) <= 0.02)

    for p in scs:
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if d.get("eventual"):
            out.add(p)
            continue
        if not evs:
            continue
        tx, d0, d1 = _norm_txt(d.get("texto", "")), d.get("desde") or 0.0, d.get("hasta")
        mt = [e for e in evs if _mismo_t(e[1], d0) and _mismo_t(e[2], d1)]
        if any(e[0] == tx for e in mt):
            out.add(p)
        elif len(mt) == 1 and not any(_mismo_t(n[1], d0) and _mismo_t(n[2], d1) for n in noev):
            out.add(p)          # mismo tramo que UN eventual y ningún cartel en ese tramo (texto reescrito por el render)
    return out


def franjas_eventual(scs_ev):
    """[(t0, t1, y0, y1)] filas del video que ocupa cada eventual (PNG + margen por la entrada pop/nube) en su tramo."""
    fr = []
    for p in scs_ev:
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            y, alto = int(d["y"]), int(d["alto"])
        except Exception:
            continue
        m = int(0.25 * alto) + 20
        t0 = float(d.get("desde") or 0.0)
        t1 = float(d["hasta"]) if d.get("hasta") is not None else 1e9
        fr.append((t0 - 0.05, t1 + 0.2, max(0, y - m), min(H, y + alto + m)))
    return fr


def franjas_cartel(scs):
    """[(t0, t1, y0, y1)] filas de cada CARTEL (sidecar no eventual): nunca se borran al sacar un eventual."""
    fr = []
    for p in scs:
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            y, alto = int(d["y"]), int(d["alto"])
        except Exception:
            continue
        t0 = float(d.get("desde") or 0.0)
        t1 = float(d["hasta"]) if d.get("hasta") is not None else 1e9
        fr.append((t0, t1, max(0, y), min(H, y + alto)))
    return fr


def _sidecars_cartel(edit, excluir=()):
    try:
        return [p for p in sorted(edit.glob("final_txt*.json")) if p not in set(excluir)]
    except Exception:
        return []


def _centros_sidecars(edit, excluir=()):
    """[cy medido por fase] si hay >=2 final_txt*.json TODOS sin fondo (sombra/contorno) con y+tinta; si no, None.
    30-10: `excluir` = sidecars de TEXTO EVENTUAL (no son tandas del cartel)."""
    cs = []
    try:
        scs = _sidecars_cartel(edit, excluir)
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


def medir_video(edit, d0, d1, tol_y, tol_x, excluir=()):
    """-> (rojos[str], info[str]). Caja del cartel por diferencia final_txt − final.
    30-10 (H68-R2 ad4): `excluir` = sidecars de TEXTO EVENTUAL: no cuentan como tandas del cartel y sus filas (en su tramo)
    se borran de la diferencia antes de sacar la caja — sin esto la caja unía el cartel de arriba con el eventual de abajo
    (Δy 657 «partido»). Las filas de un cartel activo nunca se borran. Sin eventuales: idéntico a antes."""
    con, sin = edit / "final_txt.mp4", edit / "final.mp4"
    if not (con.exists() and sin.exists()):
        return [], ["video: sin final_txt.mp4/final.mp4 (sólo config)"]
    import numpy as np
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from sub_vs_cabeza_pip import iter_video
    paso = 0.25
    n = max(1, int(round((d1 - d0) / paso)))
    # 16-11 (HERRAMIENTA A1, test_cartel_hook_color.py): diferencia MÁXIMA POR CANAL (RGB), no en gris. En gris una CAJA DE COLOR
    # con el gris del fondo desaparecía y la caja medida pasaba a ser la de las letras: H72-LEAN ad7 naranja #F5821F sobre beige
    # Δy 28 (falso rojo ×2), H71-LEAN ad6 roja Δ24-25; y un salto real de esa caja daba OK. En streaming (RGB = 3× memoria).
    pares = zip(iter_video(con, W, H, d0, paso, n), iter_video(sin, W, H, d0, paso, n))
    cajas = []
    excluir = set(excluir or ())
    fr_ev = franjas_eventual(sorted(excluir))
    fr_ca = franjas_cartel(_sidecars_cartel(edit, excluir)) if fr_ev else []
    # 22-10 TANDAS (varios final_txt*.json, una por apertura): umbral 30 (las palabras ROJAS en gris dan diff ~40 y
    # quedaban fuera de la caja) y no se miden los 0,4 s de entrada de cada tanda (fundido/slide a medias).
    umbral, arranques = 60, []
    try:
        import json as _j0
        _scs = _sidecars_cartel(edit, excluir)
        if len(_scs) > 1:
            umbral = 30
            arranques = [float(f["t0"]) for p in _scs for f in (_j0.loads(p.read_text(encoding="utf-8")).get("fases") or []) if f.get("t0") is not None]
    except Exception:
        pass
    for i, (fa, fb) in enumerate(pares):
        t = d0 + i * paso
        if t < d0 + 0.4 or t > d1 - 0.4:
            continue
        if any(s + 0.01 < t < s + 0.4 + 0.01 for s in arranques):
            continue
        d = np.abs(fa.astype(np.int16) - fb.astype(np.int16)).max(axis=2) > umbral
        for (e0, e1, y0, y1) in fr_ev:            # 30-10: el eventual activo no es parte de la caja del cartel
            if e0 <= t <= e1:
                guarda = d[y0:y1].copy()
                d[y0:y1] = False
                for (c0, c1, cy0, cy1) in fr_ca:  # ... salvo las filas de un cartel activo (solapado = se mide unido)
                    if c0 <= t <= c1:
                        a_, b_ = max(y0, cy0), min(y1, cy1)
                        if a_ < b_:
                            d[a_:b_] = guarda[a_ - y0:b_ - y0]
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
        en_fases = any(len(_j.loads(p.read_text(encoding="utf-8")).get("fases") or []) > 1 for p in _sidecars_cartel(edit, excluir))
    except Exception:
        en_fases = False
    # 22-10 (Leandro/coordinador): en X los carteles van CENTRADOS -> se compara el CENTRO x (cx), no el borde izquierdo
    # (tandas sin fondo de ancho distinto daban Δx de borde falso). La y sigue igual (centro si hay fases, tope si no).
    x0s = [(c[3] + c[4]) / 2 for c in cajas]
    try:
        en_fases = en_fases or len(_sidecars_cartel(edit, excluir)) > 1   # tandas = varios sidecars: mismo centro en y
    except Exception:
        pass
    if en_fases:
        y0s = [(c[1] + c[2]) / 2 for c in cajas]
    dy, dx = max(y0s) - min(y0s), max(x0s) - min(x0s)
    info = [f"video: {len(cajas)} cuadros {d0:.1f}-{d1:.1f} s · caja y {min(y0s)}-{max(y0s)} (Δ{dy}) · x {min(x0s)}-{max(x0s)} (Δ{dx})"]
    if fr_ev:
        info.append(f"video: {len(fr_ev)} texto(s) EVENTUAL(es) fuera de la caja del cartel ("
                    + ", ".join(f"y {y0}-{y1} @ {max(0.0, e0):.2f}-{e1:.2f} s" for e0, e1, y0, y1 in fr_ev) + ")")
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
    ap.add_argument("--tol-y", type=int, default=Z.TOL_HOOK_Y)
    ap.add_argument("--tol-x", type=int, default=Z.TOL_HOOK_X)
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
    # 30-10 (H68-R2 ad4, Leandro: cartel + eventual simultáneos = falso positivo obvio): los TEXTOS EVENTUALES de la lista no son
    # «otra altura del cartel» — ni en la config (ya salían como `renglon`) ni en los sidecars ni en la caja medida del video.
    ev_scs = sidecars_eventuales(edit, (pc or {}).get("cartel")) if not a.cfg_json else set()
    n_ev = sum(1 for c in ((pc or {}).get("cartel") or []) if es_eventual(c)) if isinstance((pc or {}).get("cartel"), list) else 0
    centros = _centros_sidecars(edit, ev_scs) if not a.cfg_json else None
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
    if n_ev:
        info.append(f"config: {n_ev} texto(s) EVENTUAL(es) en la lista (no son cartel) · {len(ev_scs)} con sidecar reconocido"
                    + ("" if len(ev_scs) >= n_ev else " — ⚠ el resto se mide UNIDO a la caja del cartel (puede dar falso rojo)"))
    if not a.sin_video and not a.cfg_json:
        r, i = medir_video(edit, d0, d1, a.tol_y, a.tol_x, ev_scs)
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
