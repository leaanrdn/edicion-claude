# -*- coding: utf-8 -*-
"""cartel_centro_hueco.py — GATE del cierre NO DECLARABLE (21-10, Leandro: «POSICIÓN DEL CARTEL = CENTRO-CENTRO del HUECO»).

    .venv-voz/Scripts/python.exe scripts/verificar/cartel_centro_hueco.py <proy> <adN> [--tol 12] [--paso 0.5] [--verbose]
    (rc 0 verde · rc 1 ROJO · <proy> relativo a Downloads o absoluto)

REGLA: el cartel va centrado en X y centrado en vertical en el HUECO entre el borde de arriba del encuadre (y=0) y el tope del
pelo de quien habla, con el MISMO aire arriba y abajo.
MIDE (sobre edit/final_txt.mp4 − edit/final.mp4; tramos = carteles de `_edicion.json`/compose.json como cartel_hook_una_altura):
  · CAJA del cartel = bbox de la diferencia final_txt − final en la mitad de arriba del cuadro (mediana de las muestras, sin
    0,4 s de entrada/salida).
  · PELO (21-10, cambio) = tope de la cabeza de quien habla medido sobre el A-ROLL (`pelo_aroll.py`: edit/av_nosubs_prebroll.mp4, o
    video_concat.mp4), NO sobre final.mp4: ahí el b-roll y el split movían o tapaban la cabeza (H36 ad1: 256 px falsos vs 429 reales).
    Misma estimación (YuNet, pelo ≈ 0,10 × alto de la cara sobre su borde de arriba), el MÁS ALTO del tramo del cartel entero.
  · CARTEL EN FASES: si un sidecar `edit/final_txt*.json` trae `fases` (texto_pantalla 21-10), se evalúa CADA fase en su ventana
    (aire arriba ≈ abajo, centro X); las fases comparten centro, no alto.
  · aire_arriba = caja.y0 − 0 · aire_abajo = pelo − caja.y1 · hueco = pelo.
  · 22-10 noche: el CENTRADO se mide sobre la MAYÚSCULA (1 renglón: línea base − cap/2; 2 renglones: centro del interlineado), no
    sobre la tinta (acentos, colas g/p/y y sombra la corrían): `centro_cap` del sidecar de texto_pantalla, si su tinta coincide
    (≤ 24 px) con la caja quemada; Δ = 2·|centro − centro del espacio|. Sidecar viejo/distinto → aires de tinta, como antes.
ROJO si Δ > tol (12 px) o el cartel pisa el pelo (aire_abajo < 0, por tinta). Centro X: se informa (Δ vs 540).
Sin cartel / sin cara medible = no aplica (OK con la línea). Estilo `renglon` (titular apilado) no aplica.
CPU sólo (YuNet + ffmpeg), nada de GPU. Aviso: es una estimación del pelo; un rojo dudoso se confirma con leer_frames.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cartel_hook_una_altura as CH   # noqa: E402
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
import zonas as Z                     # noqa: E402  03-11 (F1): MISMA geometría que texto_pantalla / cartel_lado_aire

W, H = 540, 960
MODELO = EDIC / "modelos" / "face_detection_yunet_2023mar.onnx"


def cuadros(video, t0, paso, n):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-i", str(video), "-vf",
           f"fps={1 / paso:.4f}:round=up,scale={W}:{H}", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    sz = W * H * 3
    out = []
    for _ in range(n):
        raw = p.stdout.read(sz)
        if len(raw) < sz:
            break
        out.append(np.frombuffer(raw, np.uint8).reshape(H, W, 3))
    p.stdout.close(); p.wait()
    return out


def medir(con, sin, d0, d1, paso, yunet=None, margen=0.4):
    """-> dict(caja=(x0,y0,x1,y1) 1080×1920, pelo=None, n_caja) o None. 21-10: el PELO ya no se mide acá (YuNet sobre el final,
    con b-roll y split encima, daba huecos falsos: H36 ad1 256 px vs 429 reales): lo mide `pelo_aroll` sobre el a-roll.
    `margen` = segundos sin contar al entrar/salir (0,4 para un cartel entero; menos para una FASE corta)."""
    n = max(1, int((d1 - d0) / paso))
    A, B = cuadros(con, d0, paso, n), cuadros(sin, d0, paso, n)
    cajas, pelos = [], []
    for i in range(min(len(A), len(B))):
        t = d0 + i * paso
        if t < d0 + margen or t > d1 - margen:
            continue
        d = np.abs(A[i].astype(np.int16) - B[i].astype(np.int16)).max(2) > 60
        d[int(H * 0.60):] = False                 # sólo la mitad de arriba (el sub vive abajo)
        f, c = np.where(d.sum(1) >= 6)[0], np.where(d.sum(0) >= 6)[0]
        if len(f) and len(c):
            cajas.append((c.min() * 2, f.min() * 2, c.max() * 2, f.max() * 2))
    if not cajas:
        return None
    cajas = np.array(cajas)
    caja = tuple(int(np.median(cajas[:, k])) for k in range(4))
    return {"caja": caja, "pelo": (min(pelos) if pelos else None), "n_caja": len(cajas), "n_cara": len(pelos)}


LIMITE_INF = Z.BORDE_INF   # 22-10 noche (T1): zona segura FUERA del sistema; el límite inferior es el borde del cuadro (era 1460), = Y1 de espacio_libre.py


def menton_tramo(edit, t0, t1, paso=0.25):
    """22-10: mentón (borde de abajo de la cara, YuNet sobre el a-roll) MÁS BAJO del tramo, en px de 1920; None si no hay cara."""
    import cv2
    import pelo_aroll as PA
    src = PA.fuente_aroll(edit)
    if src is None or not PA.MODELO.exists():
        return None
    yn = cv2.FaceDetectorYN.create(str(PA.MODELO), "", (W, H), 0.7, 0.3, 5000)
    n = max(1, int(round((t1 - t0) / paso)) + 1)
    ms = []
    for fr in PA._cuadros(src, max(0.0, t0), paso, n):
        _, caras = yn.detect(fr)
        if caras is None:
            continue
        for r in caras:
            x, y, w, h = [float(v) for v in r[:4]]
            if w >= 0.08 * W and (y + h / 2) < H * 0.6:
                ms.append((y + h) * 2)
    return int(round(max(ms))) if ms else None


def menton_comun(edit):
    """22-10 (ad4 H36): cartel de >=2 tandas (>=2 final_txt*.json con tinta) = UN espacio comun: mentón comun = el MAS BAJO de los
    mentones de todas las tandas. Con 1 tanda -> None (cada una con su mentón, como antes)."""
    ms, n = [], 0
    for js in sorted(Path(edit).glob("final_txt*.json")):
        try:
            sc = json.loads(js.read_text(encoding="utf-8"))
        except Exception:
            continue
        fs = [f_ for f_ in (sc.get("fases") or []) if f_.get("tinta_top") is not None and f_.get("y") is not None]
        if not fs:
            continue
        n += 1
        m = menton_tramo(edit, min(float(f_.get("t0", 0)) for f_ in fs), max(float(f_.get("t1", 99)) for f_ in fs))
        if m is not None:
            ms.append(m)
    return max(ms) if n >= 2 and ms else None


def caja_sidecar(edit, f0, f1):
    """(top, bot) absolutos de la tinta del cartel en la ventana según los sidecars final_txt*.json (y + tinta_top/bot), o None."""
    tops, bots = [], []
    for js in sorted(Path(edit).glob("final_txt*.json")):
        try:
            sc = json.loads(js.read_text(encoding="utf-8"))
        except Exception:
            continue
        for f_ in sc.get("fases") or []:
            if f_.get("y") is None or f_.get("tinta_top") is None or f_.get("tinta_bot") is None:
                continue
            if float(f_.get("t0", 0)) < f1 and float(f_.get("t1", 99)) > f0:
                tops.append(f_["y"] + f_["tinta_top"]); bots.append(f_["y"] + f_["tinta_bot"])
    return (min(tops), max(bots)) if tops else None


TOL_SIDECAR = Z.TOL_SIDECAR     # px: el sidecar vale si su tinta (y + tinta_top/bot) cae a ≤ 24 px de la caja medida en el quemado


def centro_sidecar(edit, f0, f1):
    """22-10 noche: {c: centro de MAYÚSCULA absoluto (y + centro_cap; 2 renglones = el del interlineado), tt, tb: tinta absoluta}
    del cartel (fase o cartel único) que cubre [f0, f1] según los sidecars final_txt*.json de texto_pantalla; None si es viejo."""
    for js in sorted(Path(edit).glob("final_txt*.json")):
        try:
            sc = json.loads(js.read_text(encoding="utf-8"))
        except Exception:
            continue
        fs_ = sc.get("fases") or []
        cands = fs_ if fs_ else [{**sc, "t0": sc.get("desde") or 0.0, "t1": sc.get("hasta") if sc.get("hasta") is not None else 1e9}]
        for f_ in cands:
            if None in (f_.get("y"), f_.get("centro_cap"), f_.get("tinta_top"), f_.get("tinta_bot")):
                continue
            if float(f_.get("t0") or 0) < f1 and float(f_.get("t1") if f_.get("t1") is not None else 1e9) > f0:
                return {"c": f_["y"] + float(f_["centro_cap"]), "tt": f_["y"] + f_["tinta_top"], "tb": f_["y"] + f_["tinta_bot"]}
    return None


def delta_centro(edit, f0, f1, z_top, z_bot, caja_y0, caja_y1, arriba, abajo):
    """-> (Δ comparable con --tol, cómo se midió). Con sidecar que coincide con lo quemado: Δ = 2·|centro de mayúscula − centro del
    espacio| (= diferencia de aires medida sobre la mayúscula, sin acentos, colas ni sombra). Si no: |aire arriba − aire abajo| de TINTA."""
    s = centro_sidecar(edit, f0, f1)
    if s and abs(s["tt"] - caja_y0) <= TOL_SIDECAR and abs(s["tb"] - caja_y1) <= TOL_SIDECAR:
        mid = (z_top + z_bot) / 2.0
        return Z.delta_centro(s["c"], z_top, z_bot), f"centro de MAYÚSCULA {s['c']:.0f} vs centro del espacio {mid:.0f}"
    return abs(arriba - abajo), "centro de la TINTA" + (" (sidecar distinto de lo quemado)" if s else " (sidecar sin centro_cap)")


_CF = {}


def sub_hueco(edit, sin, f0, f1, z0, z1, caja):
    """03-11 (Leandro, F1-b): las CARAS del FONDO/B-ROLL son obstáculo — el hueco [z0, z1] menos esas caras (con 30 px de aire)
    en la X de la capa medida = el sub-hueco donde texto_pantalla centra el cartel (zonas.caras_fondo + zonas.hueco_libre, la MISMA
    cuenta). Sin caras del fondo -> (z0, z1), como siempre. -> (a, b)."""
    k = (round(f0, 3), round(f1, 3))
    if k not in _CF:
        _CF[k] = Z.caras_fondo(edit, sin, f0, f1)
    # 16-11 (HERRAMIENTA A1): y la BANDA DEL SUB (master.ass) — texto_pantalla ya no centra el cartel abajo sobre el sub
    # (zonas.hueco_sin_sub, la MISMA cuenta); sin esto el cartel corrido daba «no centrado en el espacio inferior».
    try:
        sys.path.insert(0, str(EDIC))
        from texto_pantalla import subs_reales
        _hs = Z.hueco_sin_sub(int(z0), int(z1), caja[3] - caja[1], subs_reales(str(Path(edit) / "final.mp4"), None, f0, f1),
                              capa=(caja[1], caja[3]))     # el pedazo (arriba/abajo del sub) donde la capa ESTÁ: el cuello decide al armar
        if _hs is not None:
            z0, z1 = _hs
    except Exception:
        pass
    return Z.hueco_libre(int(z0), int(z1), caja[3] - caja[1], _CF[k], caja[0], caja[2])


def _pelo_menton_aroll(edit, t0, t1):
    import pelo_aroll as PA
    ph = PA.pelo_tramo(edit, t0, t1)
    m = menton_tramo(edit, t0, t1) if ph else None
    return (ph["pelo"], m) if ph and m is not None else None


def geometria_visible(edit, comp, spj, d0, d1):
    """26-10 / 03-11 (F1): pelo/mentón (px de SALIDA) de la persona que SE VE en [d0, d1] = `zonas.cabeza_visible` (la MISMA que usa
    texto_pantalla al armar). PIP/croma con matte -> YuNet sobre el frente × alfa (el 3D del fondo no da cabezas falsas: H67-R3 ad3,
    H69-R3 ad4) · PIP sin matte -> a_salida_pip del a-roll · split NO cuenta (decisión 26-10: el cartel de un tramo split se centra
    contra el pelo del a-roll). -> None (a-roll entero) · dict(pelo, menton, etq) · dict(noap=motivo) · dict(sin_datos=motivo)."""
    return Z.cabeza_visible(edit, comp, spj, d0, d1, con_split=False)


def cv2_bgr(rgb):
    import cv2
    return cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda"); ap.add_argument("pieza")
    ap.add_argument("--tol", type=int, default=Z.TOL_CENTRO)
    ap.add_argument("--paso", type=float, default=0.5)
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args()
    t = Path(a.tanda)
    tdir = t if t.is_absolute() else DL / a.tanda
    if not tdir.is_dir():
        sys.path.insert(0, str(EDIC / "scripts" / "comun"))
        import tanda_nombre as _TN
        tdir = _TN.dl_dir(a.tanda)
    nom = f"cartel_centro_hueco {tdir.name} {a.pieza}"
    if not tdir.is_dir():
        print(f"{nom}: ROJO - no encuentro la carpeta de la tanda ({tdir})")
        return 1
    edit = tdir / a.pieza / "edit"
    try:
        ed = json.loads((tdir / "_edicion.json").read_text(encoding="utf-8"))
    except Exception:
        ed = {}
    pc = ed.get(a.pieza) if isinstance(ed.get(a.pieza), dict) else {}
    try:
        comp = json.loads((edit / "compose.json").read_text(encoding="utf-8")) if (edit / "compose.json").exists() else {}
    except Exception:
        comp = {}
    # 21-10 (H36 ad5 v6): se miden TODOS los carteles (no sólo el que arranca ≤ 0,6 s); `renglon` (titular apilado) no aplica
    todos = CH.carteles_de(pc, comp)
    cs = sorted((c for c in todos if not c.get("renglon")), key=lambda c: c["desde"])
    for c in todos:
        if c.get("renglon"):
            print(f"   cartel {c['desde']:g}-{c['hasta']:g} s «{c['texto']}»: no aplica (estilo renglon = titular apilado, cada renglón con su y)")
    try:
        spj = json.loads((edit / "split.json").read_text(encoding="utf-8")) if (edit / "split.json").exists() else {}
    except Exception:
        spj = {}
    con, sin = edit / "final_txt.mp4", edit / "final.mp4"
    if not cs:
        print(f"{nom}: OK - sin cartel (no aplica)")
        return 0
    if not (con.exists() and sin.exists()):
        print(f"{nom}: ROJO - NO VERIFICADO: faltan edit/final_txt.mp4 o edit/final.mp4")
        return 1
    import pelo_aroll as PA          # 21-10: el pelo se mide en el A-ROLL (av_nosubs_prebroll), no en el final con b-roll/split
    if not PA.MODELO.exists():       # 03-11 (F1, pregunta 3 de F0): sin modelo NO se midió nada -> SIN DATOS (rc 2), nunca OK
        print(f"{nom}: SIN DATOS - falta el modelo YuNet ({PA.MODELO}): copiar modelos/ (es del ENTORNO, no de la pieza)")
        return 2
    rojos, hubo, sin_medir = [], False, []
    _mc = menton_comun(edit)
    if _mc is not None:
        print(f"   mentón COMÚN de las tandas del cartel (el más bajo): {_mc} px")
    fases_sc = []                     # fases del sidecar (texto_pantalla 21-10): [{t0,t1,texto}, …] de los carteles con >1 fase
    for js in sorted(edit.glob("final_txt*.json")):
        try:
            sc = json.loads(js.read_text(encoding="utf-8"))
        except Exception:
            continue
        if len(sc.get("fases") or []) > 1:
            fases_sc += [f_ for f_ in sc["fases"] if "t0" in f_ and "t1" in f_]
            for f_ in sc["fases"]:    # 21-10: plan ≠ render (H36 ad5: «PARA NO ESCUCHAR» 1 renglón en el plan, 2 en el render) = ROJO
                plan_ = f_.get("renglones_plan") or f_.get("renglones") or []     # sidecar viejo: `renglones` = el plan
                if f_.get("desfasaje") or (plan_ and f_.get("n_renglones") and len(plan_) != int(f_["n_renglones"])):
                    rojos.append(f"{js.name} fase «{f_.get('texto', '')}»: el plan decía {len(plan_)} renglón(es) y el render dio {f_.get('n_renglones')} (medida de wrap distinta)")
    for c in sorted(cs, key=lambda c: c["desde"]):
        d0, d1 = c["desde"], c["hasta"]
        if c.get("split"):
            # 22-10 noche (Leandro, H46 ad5): cartel de PANTALLA DIVIDIDA (`--split`) = su lugar lo manda la costura, no el hueco
            # sobre el pelo del a-roll full (que bajo el split no se ve); las caras las cubren capa_vs_persona y texto_vs_cara_final
            motivo = "cartel de split (--split): se mide contra la costura y las caras, no contra el pelo"
            print(f"   cartel {d0:g}-{d1:g} s «{c['texto']}»: NO APLICA - {motivo}")
            sin_medir.append(f"{d0:g}-{d1:g} s «{c['texto'][:20]}»: {motivo}")
            continue
        gv = geometria_visible(edit, comp, spj, d0, d1)       # 26-10: PIP/split encima -> la persona que SE VE
        if gv is not None and "sin_datos" in gv:
            print(f"{nom}: SIN DATOS - {gv['sin_datos']}")
            return 2
        if gv is not None and "noap" in gv:
            print(f"   cartel {d0:g}-{d1:g} s: NO APLICA - {gv['noap']}")
            sin_medir.append(f"{d0:g}-{d1:g} s «{c['texto'][:20]}»: {gv['noap']}")
            continue
        if gv is not None:
            ph = {"pelo": gv["pelo"], "fuente": f"cabeza visible en {gv['etq']}, coords de salida", "n": 1}
            mento_vis = gv["menton"]
        else:
            ph = PA.pelo_tramo(edit, d0, d1)
            mento_vis = None
        pelo = ph["pelo"] if ph else None
        ventanas = [(f_["t0"], f_["t1"], f"fase «{' / '.join(f_.get('renglones') or [f_.get('texto', '')])}»", 0.15)
                    for f_ in fases_sc if f_["t0"] >= d0 - 0.05 and f_["t1"] <= d1 + 0.05]
        if not ventanas:
            ventanas = [(d0, d1, "cartel", 0.4)]
        if pelo is None:
            motivo = "sin cara medible en el a-roll"
            try:
                if (edit / "split.json").exists():
                    motivo += " (pieza con split: no hay un pelo único)"
                elif any(float(p_.get("t0", 0)) < d1 and float(p_.get("t1", 0)) > d0 for p_ in (comp.get("pips") or []) + (comp.get("inserts") or [])):
                    motivo += " (tramo con pip/insert encima)"
            except Exception:
                pass
            print(f"   cartel {d0:g}-{d1:g} s «{c['texto']}»: NO APLICA - {motivo}")
            sin_medir.append(f"{d0:g}-{d1:g} s «{c['texto'][:20]}»: {motivo}")
            continue
        print(f"   pelo del a-roll {pelo} px ({ph['fuente']}, {ph['n']} muestras, tramo {d0:g}-{d1:g} s)")
        for (f0, f1, etq, mg) in ventanas:
            # 22-10 CARTEL ABAJO: si la tinta (sidecar) queda DEBAJO del mentón, se mide contra el ESPACIO LIBRE INFERIOR
            # (mentón ↔ LIMITE_INF), mismo umbral de aire; el hueco hasta el pelo no aplica.
            cs_ = caja_sidecar(edit, f0, f1)
            mento = (mento_vis if mento_vis is not None else menton_tramo(edit, f0, f1)) if cs_ else None
            if cs_ and mento is not None and cs_[0] > mento:
                hubo = True
                if _mc is not None:
                    mento = max(mento, _mc)
                arriba, abajo = cs_[0] - mento, LIMITE_INF - cs_[1]
                dl, como = delta_centro(edit, f0, f1, mento, LIMITE_INF, cs_[0], cs_[1], arriba, abajo)
                print(f"   {etq} {f0:g}-{f1:g} s: CARTEL ABAJO · espacio inferior {mento}-{LIMITE_INF} ({LIMITE_INF - mento} px) · "
                      f"aire de tinta arriba {arriba} · abajo {abajo} · Δ{dl:.0f} ({como}) · alto {cs_[1] - cs_[0]}")
                if abajo < 0:
                    rojos.append(f"{f0:g}-{f1:g} s: {etq} (abajo) pasa el límite inferior {LIMITE_INF} ({-abajo} px)")
                elif arriba < 0:
                    rojos.append(f"{f0:g}-{f1:g} s: {etq} (abajo) pisa el mentón ({-arriba} px)")
                elif dl > a.tol:
                    rojos.append(f"{f0:g}-{f1:g} s: {etq} (abajo) no está centrado en el espacio inferior (Δ{dl:.0f} > {a.tol}, {como})")
                continue
            # 22-10: cartel ÚNICO (sin fases en el sidecar) puesto ABAJO de la cabeza (texto_pantalla --lado auto): se mide contra
            # el espacio mentón↔LIMITE_INF, no contra el hueco del pelo (medir() sólo ve el 60 % de arriba: se mide el cuadro entero).
            try:
                import cartel_lado_aire as _LA
                _caj = _LA.caja_cartel(con, sin, f0, f1, min(a.paso, max(0.1, (f1 - f0) / 4)), mg)
                _mn = (mento_vis if mento_vis is not None else menton_tramo(edit, f0, f1)) if _caj else None
                if _mn is not None and _mc is not None:
                    _mn = max(_mn, _mc)
            except Exception:
                _caj, _mn = None, None
            if _caj and _mn is not None and _caj[1] > _mn:
                hubo = True
                _za, _zb = sub_hueco(edit, sin, f0, f1, _mn, LIMITE_INF, _caj)
                if (_za, _zb) != (int(_mn), LIMITE_INF):
                    print(f"   ~ caras del FONDO / banda del SUB en el espacio inferior {_mn}-{LIMITE_INF}: se mide contra el sub-hueco libre {_za}-{_zb} (03-11, 16-11)")
                    _mn = _za
                arriba, abajo = _caj[1] - _mn, _zb - _caj[3]
                dl, como = delta_centro(edit, f0, f1, _mn, _zb, _caj[1], _caj[3], arriba, abajo)
                print(f"   {etq} {f0:g}-{f1:g} s: CARTEL ABAJO · espacio inferior {_mn}-{_zb} ({_zb - _mn} px) · "
                      f"aire de tinta arriba {arriba} · abajo {abajo} · Δ{dl:.0f} ({como}) · alto {_caj[3] - _caj[1]}")
                if abajo < 0:
                    rojos.append(f"{f0:g}-{f1:g} s: {etq} (abajo) pasa el límite inferior {LIMITE_INF} ({-abajo} px)")
                elif arriba < 0:
                    rojos.append(f"{f0:g}-{f1:g} s: {etq} (abajo) pisa el mentón ({-arriba} px)")
                elif dl > a.tol:
                    rojos.append(f"{f0:g}-{f1:g} s: {etq} (abajo) no está centrado en el espacio inferior (Δ{dl:.0f} > {a.tol}, {como})")
                continue
            m = medir(con, sin, f0, f1, min(a.paso, max(0.1, (f1 - f0) / 4)), None, mg)
            if not m:
                print(f"   {etq} {f0:g}-{f1:g} s: NO APLICA - sin caja medible en final_txt−final (ventana muy corta o cartel no quemado)")
                sin_medir.append(f"{f0:g}-{f1:g} s {etq}: sin caja medible")
                continue
            x0, y0, x1, y1 = m["caja"]
            hubo = True
            _za, _zb = sub_hueco(edit, sin, f0, f1, 0, pelo, m["caja"])
            if (_za, _zb) != (0, int(pelo)):
                print(f"   ~ caras del FONDO en el hueco 0-{pelo:.0f}: se mide contra el sub-hueco libre {_za}-{_zb} (03-11)")
            arriba, abajo = y0 - _za, _zb - y1
            cx = (x0 + x1) / 2
            dl, como = delta_centro(edit, f0, f1, _za, _zb, y0, y1, arriba, abajo)
            print(f"   {etq} {f0:g}-{f1:g} s: hueco {pelo:.0f} px · aire de tinta arriba {arriba} · abajo {abajo:.0f} · "
                  f"Δ{dl:.0f} ({como}) · alto {y1 - y0} · centro X {cx:.0f} (Δ{abs(cx - 540):.0f})")
            if abajo < 0:
                rojos.append(f"{f0:g}-{f1:g} s: {etq} PISA el pelo ({-abajo:.0f} px; hueco {pelo:.0f} < alto {y1 - y0}) = NO ENTRA, pregunta 33")
            elif dl > a.tol:
                rojos.append(f"{f0:g}-{f1:g} s: {etq} no está centrado en el hueco (Δ{dl:.0f} > {a.tol}, {como})")
    if rojos:
        for r in rojos:
            print("  ROJO: " + r)
        print(f"{nom}: ROJO (NO declarable) - cartel centro-centro del hueco (centrar con --y-manual o fases si el hueco no alcanza = pregunta 33)")
        return 1
    extra = f" · NO APLICA en {len(sin_medir)}: " + "; ".join(sin_medir) if sin_medir else ""
    print(f"{nom}: OK" + (extra if hubo else " - nada medible" + extra))
    return 0


if __name__ == "__main__":
    sys.exit(main())
