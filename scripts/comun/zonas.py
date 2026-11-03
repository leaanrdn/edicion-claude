# -*- coding: utf-8 -*-
"""zonas.py — LAS ZONAS PERMITIDAS del cuadro, UNA sola geometría para herramientas y controles (F1 «controles bien de
entrada», 03-11; regla Leandro 02-11: «la regla vive en la herramienta, el control es sólo la alarma»).

    from zonas import Z            # o: import zonas as Z  (scripts/comun en sys.path)

Las HERRAMIENTAS lo consultan AL ARMAR (texto_pantalla, cartel_auto, mv_cara, aplicar_zonas_pip, espacio_insert, subs.py) y
los CONTROLES lo usan PARA MEDIR (cartel_centro_hueco, cartel_lado_aire, capa_vs_persona, sub_vs_cabeza_pip, texto_vs_cara_final,
sub_vs_texto, cartel_hook_una_altura, qa_caption_face, insert_cerca): mismos números, misma cabeza, no se contradicen.

Reglas (reglas/SUBS-CARTELES-OVERLAYS.md): sin zona segura (bordes 0 / 1920) · cartel ARRIBA = centro del hueco 0→pelo, ABAJO =
centro mentón→1920 (2 renglones: el centro del interlineado) · lado = el de MÁS aire si el otro no gana por ≥1,3× y ≥80 px ·
sub PEGADO a cabeza+cuello del lado con más aire · cartel del hook en UNA altura · cartel al 75 % del ancho · UNA lectura por
tramo (cartel sin fondo / eventual / renglón = sin sub) · insert PEGADO a cuello/sub/pelo (nunca un hueco > 80 px en el medio).

CABEZA VISIBLE (`cabeza_visible`): la persona que SE VE en [d0, d1]. Prioridad: (1) PIP/croma con matte (`mask` en compose.json)
= YuNet sobre el frente RECORTADO por su alfa (el 3D/b-roll del fondo no puede dar una «cabeza» falsa: H67-R3 ad3, H69-R3 ad4)
· (2) PIP sin matte = YuNet del a-roll llevado a coordenadas de salida · (3) split = YuNet en la mitad del a-roll de final.mp4
· (4) a-roll entero = None (el que llama usa pelo_aroll/menton_tramo de siempre). Sin el modelo YuNet = {"sin_datos": …}.
"""
from pathlib import Path

W, H = 1080, 1920
BORDE_SUP, BORDE_INF = 0, 1920          # 22-10 (T1): sin zona segura
LADO_RATIO, LADO_MIN_PX = 1.3, 80       # cartel_lado_aire / texto_pantalla --lado auto
TOL_CENTRO = 12                         # cartel_centro_hueco --tol
TOL_SIDECAR = 24                        # sidecar centro_cap válido si su tinta cae a ≤ 24 px de lo quemado
TOL_HOOK_Y = 24                         # cartel_hook_una_altura --tol-y
GAP_SUB = 32                            # mv_cara: sub pegado a pelo/cuello
MARGEN_CARA = 30                        # texto_vs_cara_final (cara) · capa_vs_persona · sub_vs_cabeza_pip
MARGEN_CUELLO = 5                       # texto_vs_cara_final (cuello)
MARGEN_CAPA = 30
MARGEN_PIP = 30
CARTEL_ANCHO = 0.75                     # el cartel al 75 % del ancho
PELO_SOBRE_CARA = 0.10                  # pelo ≈ y_cara − 0,10 × alto de cara (YuNet)
CARA_MIN_ANCHO = 0.08                   # cara de ≥ 8 % del ancho
CAJA_QUEMADA = 60                       # |con − sin| > 60 = píxel de una capa quemada
INSERT_GAP_ABAJO, INSERT_GAP_ARRIBA, INSERT_GAP_CARTEL = 35, 24, 24
INSERT_HUECO_MAX = 80                   # insert_cerca --aviso-px
# estilos de cartel CON FONDO propio (caja/banda): pueden convivir con el sub en el mismo tramo (sub_vs_texto)
CON_FONDO = frozenset({"blanca", "invertida", "tintada", "amarillo", "roja", "verde", "negra", "amarilla"})
MODELO = Path(__file__).resolve().parents[2] / "modelos" / "face_detection_yunet_2023mar.onnx"


# ── reglas puras (números) ─────────────────────────────────────────────────────────────────────────────────────────────────
def holgura(a, b):
    """Separación entre dos cajas (x0,y0,x1,y1): > 0 = aire, < 0 = se pisan (la mayor de las 4 separaciones)."""
    return max(a[1] - b[3], b[1] - a[3], a[0] - b[2], b[0] - a[2])


def aires(pelo, menton):
    """(aire arriba 0→pelo, aire abajo mentón→1920), nunca negativos."""
    return max(0, int(pelo) - BORDE_SUP), max(0, BORDE_INF - int(menton))


def lado_es_rojo(lado, pelo, menton, ratio=LADO_RATIO, min_px=LADO_MIN_PX):
    """True si `lado` es el de MENOS aire y el otro gana por ≥ ratio× Y ≥ min_px (el ROJO de cartel_lado_aire)."""
    arr_, aba_ = aires(pelo, menton)
    chico, grande = (arr_, aba_) if lado == "arriba" else (aba_, arr_)
    return grande >= ratio * max(chico, 1) and grande - chico >= min_px


def lado_cartel(pelo, menton, pedido="auto", ratio=LADO_RATIO, min_px=LADO_MIN_PX):
    """Lado del cartel. `pedido` arriba|abajo manda SÓLO si no es rojo (o si `variante` lo declara el que llama); auto = abajo
    sólo si abajo gana por el umbral del gate (diferencia chica = arriba, como siempre)."""
    if menton is None:
        return "arriba"
    if pedido in ("arriba", "abajo"):
        return pedido
    return "abajo" if lado_es_rojo("arriba", pelo, menton, ratio, min_px) else "arriba"


def espacio_cartel(lado, pelo, menton):
    """(z0, z1) del espacio donde se centra el cartel: arriba 0→pelo · abajo mentón→1920."""
    return (int(menton), BORDE_INF) if lado == "abajo" else (BORDE_SUP, int(pelo))


def delta_centro(centro, z0, z1):
    """Δ del gate cartel_centro_hueco con centro de mayúscula/interlineado: 2·|centro − centro del espacio|."""
    return 2 * abs(float(centro) - (z0 + z1) / 2.0)


def y_centrado(alto, z0, z1, off=0.0):
    """Tope del PNG para que (tope + off) caiga en el centro de (z0, z1); off = fila del centro de mayúscula dentro del PNG
    (sidecar `centro_cap`) o alto/2 si no se sabe."""
    return int(round((z0 + z1) / 2.0 - (off if off else alto / 2.0)))


def zona_sub(pelo, cuello, alto, lado="auto", gap=GAP_SUB):
    """Sub PEGADO a cabeza+cuello del lado con más aire. -> (lado, y_top, y_bot) de la caja del sub, o (None, …) si no entra en
    ninguno. abajo: tope = cuello + gap · arriba: fondo = pelo − gap."""
    ab_top, ar_bot = int(cuello) + gap, int(pelo) - gap
    ok_ab, ok_ar = ab_top + alto <= BORDE_INF, ar_bot - alto >= BORDE_SUP
    aire_ab, aire_ar = BORDE_INF - int(cuello), int(pelo) - BORDE_SUP
    if lado == "abajo" or (lado == "auto" and ok_ab and (aire_ab >= aire_ar or not ok_ar)):
        return ("abajo", ab_top, ab_top + alto) if ok_ab else (None, None, None)
    if lado in ("arriba", "auto") and ok_ar:
        return "arriba", ar_bot - alto, ar_bot
    return None, None, None


def insert_pegado(pelo, cuello, alto, sub=None, cartel_fondo=None, modo="auto"):
    """y del INSERT pegado (regla de espacio_insert, la que mide insert_cerca). sub=(top,bot) si está en la mitad de abajo.
    -> (y | None, info). abajo = max(cuello, fondo del sub) + 35 · arriba = pelo − 24 − alto (bajo el cartel) · auto = el lado
    con más aire que entre."""
    ancla = int(cuello)
    if sub and sub[1] > ancla:
        ancla = int(sub[1])
    y_ab = ancla + INSERT_GAP_ABAJO
    ok_ab = y_ab + alto <= BORDE_INF
    aire_ab = BORDE_INF - ancla
    techo = max(BORDE_SUP, (int(cartel_fondo) + INSERT_GAP_CARTEL) if cartel_fondo else BORDE_SUP)
    y_ar = int(pelo) - INSERT_GAP_ARRIBA - alto
    ok_ar = y_ar >= techo
    aire_ar = int(pelo) - techo
    info = dict(y_abajo=y_ab, ok_abajo=ok_ab, aire_abajo=aire_ab, y_arriba=y_ar, ok_arriba=ok_ar, aire_arriba=aire_ar)
    if modo == "abajo":
        y = y_ab if ok_ab else None
    elif modo == "arriba":
        y = y_ar if ok_ar else None
    else:
        cand = ([(aire_ar, y_ar, "arriba")] if ok_ar else []) + ([(aire_ab, y_ab, "abajo")] if ok_ab else [])
        y = None
        if cand:
            _, y, info["lado"] = max(cand)
    info["y"] = y
    return y, info


def insert_hueco(y, alto, obst):
    """obst = {nombre: (top, bot)} -> (más cercano, hueco px). Hueco > INSERT_HUECO_MAX = hueco muerto (insert_cerca)."""
    it, ib = int(y), int(y) + int(alto)
    gaps = {k: max(it - b, a_ - ib) for k, (a_, b) in obst.items()}
    k = min(gaps, key=gaps.get)
    return k, gaps[k]


def sub_convive(estilo, eventual=False, renglon=False):
    """UNA lectura por tramo: el sub convive sólo con un cartel CON FONDO propio que no sea eventual ni renglón (sub_vs_texto)."""
    return (estilo in CON_FONDO) and not eventual and not renglon and estilo != "renglon"


# ── geometría (de compose.json / split.json, sin medir) ───────────────────────────────────────────────────────────────────
def _geo(q):
    return (tuple(q.get("crop") or ()), q.get("alto"), q.get("ancho"), q.get("x"), q.get("y"))


def sub_pips(comp, d0, d1, min_s=0.25):
    """[d0,d1] en sub-tramos por geometría -> [(s0, s1, 'full'|'pip'|'noap', pip|motivo)] (pips contiguos iguales se funden;
    < min_s se descartan)."""
    ps = sorted((q for q in (comp.get("pips") or []) if float(q["t0"]) < d1 - 1e-3 and float(q["t1"]) > d0 + 1e-3),
                key=lambda q: float(q["t0"]))
    segs, cur = [], d0
    for q in ps:
        a0, a1 = max(d0, float(q["t0"])), min(d1, float(q["t1"]))
        if a0 > cur + 1e-3:
            segs.append([cur, a0, None])
        if segs and segs[-1][2] is not None and _geo(segs[-1][2]) == _geo(q) and abs(segs[-1][1] - a0) < 0.06:
            segs[-1][1] = a1
        else:
            segs.append([max(cur, a0), a1, q])
        cur = max(cur, a1)
    if cur < d1 - 1e-3:
        segs.append([cur, d1, None])
    out = []
    for s0, s1, q in segs or [[d0, d1, None]]:
        if s1 - s0 < min_s:
            continue
        if q is None:
            out.append((s0, s1, "full", None))
        elif not q.get("crop") or len(q["crop"]) != 4 or q.get("y") is None or not (q.get("alto") or q.get("ancho")):
            out.append((s0, s1, "noap", "PIP sin crop/alto/y en compose.json (no se puede escalar la cabeza)"))
        else:
            out.append((s0, s1, "pip", q))
    return out or [(d0, d1, "full", None)]


def subtramos(comp, d0, d1, splits=(), min_s=0.25):
    """Como `sub_pips`, pero los planos split de split.json que tocan [d0,d1] son sub-tramos 'split' con su orden."""
    sp = sorted(((max(d0, float(p["t0"])), min(d1, float(p["t1"])), p) for p in splits
                 if p.get("modo", "split") == "split" and float(p["t0"]) < d1 - 1e-3 and float(p["t1"]) > d0 + 1e-3),
                key=lambda z: z[0])
    out, cur = [], d0
    for a0, a1, p in sp:
        if a0 > cur + 1e-3:
            out += [s for s in sub_pips(comp, cur, a0, min_s) if s[1] - s[0] >= min_s]
        if a1 - a0 >= min_s:
            ordn = p.get("orden")
            if ordn in ("clip_arriba", "clip_abajo"):
                out.append((a0, a1, "split", ordn))
            else:
                out.append((a0, a1, "noap", f"split con orden «{ordn}» no reconocido (no se sabe qué mitad es el a-roll)"))
        cur = max(cur, a1)
    if cur < d1 - 1e-3:
        out += sub_pips(comp, cur, d1, min_s)
    return out or [(d0, d1, "full", None)]


def a_salida_pip(q, y):
    """y (px de 1920 del a-roll entero) -> y en el cuadro de salida, según crop/alto|ancho/y del pip."""
    cx0, cy0, cx1, cy1 = [float(v) for v in q["crop"]]
    esc = (float(q["alto"]) * H / (cy1 - cy0)) if q.get("alto") else (float(q["ancho"]) / (cx1 - cx0))
    return int(round(float(q["y"]) + (y - cy0) * esc))


# ── medición (YuNet; cv2 sólo en .venv-voz) ──────────────────────────────────────────────────────────────────────────────
def _cuadros_gris(video, t0, paso, n, w=540, h=960, gris=False):
    import subprocess
    import numpy as np
    pf, c = ("gray", 1) if gris else ("bgr24", 3)
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{max(0.0, t0):.3f}", "-i", str(video), "-vf",
           f"fps={1 / paso:.4f}:round=up,scale={w}:{h}", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", pf, "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    sz, out = w * h * c, []
    for _ in range(n):
        raw = p.stdout.read(sz)
        if len(raw) < sz:
            break
        a = np.frombuffer(raw, np.uint8)
        out.append(a.reshape(h, w) if gris else a.reshape(h, w, 3))
    p.stdout.close(); p.wait()
    return out


def cabeza_matte(edit, q, s0, s1, paso=0.25):
    """(pelo, mentón, cuello) en px de SALIDA de la persona del PIP/croma `q` (con `mask`), YuNet sobre el frente × alfa: lo que no
    es la persona queda negro (ni el 3D ni el b-roll del fondo pueden dar una cabeza). cuello = fondo de cabeza+cuello del alfa
    (`sub_vs_cabeza_pip.cabeza_cuello`, la medida de capa_vs_persona) o None. None si no hay cara o falta algo."""
    import cv2
    import numpy as np
    if not MODELO.exists() or not q.get("mask") or not q.get("src"):
        return None
    src, msk = Path(q["src"]), Path(q["mask"])
    src = src if src.is_absolute() else Path(edit) / src
    msk = msk if msk.is_absolute() else Path(edit) / msk
    if not (src.exists() and msk.exists()):
        return None
    t_src = float(q.get("src_t0", 0.0)) + (s0 - float(q["t0"]))
    n = max(1, int(round((s1 - s0) / paso)) + 1)
    fr, al = _cuadros_gris(src, t_src, paso, n), _cuadros_gris(msk, t_src, paso, n, gris=True)
    yn = cv2.FaceDetectorYN.create(str(MODELO), "", (540, 960), 0.7, 0.3, 5000)
    import sys
    vdir = str(Path(__file__).resolve().parents[1] / "verificar")
    if vdir not in sys.path:
        sys.path.insert(0, vdir)
    try:
        from sub_vs_cabeza_pip import cabeza_cuello
    except Exception:  # noqa: BLE001
        cabeza_cuello = None
    pe, me, cu = [], [], []
    for f, a in zip(fr, al):
        if cabeza_cuello is not None:
            cc = cabeza_cuello(np.where(a > 128, 255, 0).astype(np.uint8))
            if cc is not None:
                cu.append(int(cc[3]) * 2)
        f = (f * (a[:, :, None] > 128)).astype(np.uint8)
        _, caras = yn.detect(f)
        if caras is None:
            continue
        for r in caras:
            x, y, w, h = [float(v) for v in r[:4]]
            if w >= CARA_MIN_ANCHO * 540:
                pe.append((y - PELO_SOBRE_CARA * h) * 2); me.append((y + h) * 2)
    if not pe:
        return None
    return a_salida_pip(q, min(pe)), a_salida_pip(q, max(me)), (a_salida_pip(q, max(cu)) if cu else None)


def cabeza_visible(edit, comp, spj, d0, d1, con_split=False):
    """`con_split` False = los planos split no cuentan (decisión 26-10 de cartel_centro_hueco: el cartel de un tramo split se
    centra contra el pelo del a-roll); True = como cartel_lado_aire. pelo/mentón (px de SALIDA) de la persona que SE VE en [d0, d1]; manda el PEOR sub-tramo (pelo más alto, mentón más bajo).
    -> None (a-roll entero: el que llama mide como siempre) · dict(pelo, menton, etq) · dict(noap=motivo) · dict(sin_datos=motivo)."""
    import sys
    vdir = Path(__file__).resolve().parents[1] / "verificar"
    if str(vdir) not in sys.path:
        sys.path.insert(0, str(vdir))
    if not MODELO.exists():
        return {"sin_datos": f"falta el modelo YuNet ({MODELO.name})"}
    subs = subtramos(comp, d0, d1, ((spj or {}).get("planos") or []) if con_split else [])
    if all(e == "full" for _, _, e, _ in subs):
        return None
    pelos, mentos, cuellos, etqs = [], [], [], set()
    for s0, s1, est, pq in subs:
        if est == "noap":
            return {"noap": pq}
        if est == "split":
            import cartel_lado_aire as LA
            md = LA.medir_split(edit, s0, s1, int((spj or {}).get("costura_y", 1056)), pq == "clip_arriba")
            if md is None:
                return {"noap": "split sin cara medible en la mitad del a-roll"}
            pe, me = md
            etqs.add("split")
        elif est == "pip" and pq.get("mask"):
            md = cabeza_matte(edit, pq, s0, s1)
            if md is None:
                return {"noap": "PIP/croma sin cara medible en su matte"}
            pe, me, cu = md
            if cu is not None:
                cuellos.append(cu)
            etqs.add("matte")
        else:
            import pelo_aroll as PA
            import cartel_centro_hueco as CC
            ph = PA.pelo_tramo(edit, s0, s1)
            m = CC.menton_tramo(edit, s0, s1) if ph else None
            if ph is None or m is None:
                return {"noap": "sin cara medible en el a-roll"}
            pe, me = ph["pelo"], m
            if est == "pip":
                pe, me = a_salida_pip(pq, pe), a_salida_pip(pq, me)
                etqs.add("PIP")
        pelos.append(pe); mentos.append(me)
    return {"pelo": int(min(pelos)), "menton": int(max(mentos)), "cuello": (int(max(cuellos)) if cuellos else None),
            "etq": "+".join(sorted(etqs)) or "full"}


def ajuste_cuello(y_top, cuello, margen=MARGEN_CAPA, tol=TOL_CENTRO):
    """Cartel ABAJO centrado cuyo borde de arriba queda a < `margen` del cuello (capa_vs_persona): se corre hacia abajo lo que
    falta, hasta tol/2 px (Δ = 2·corrimiento ≤ tol: cartel_centro_hueco sigue verde). -> corrimiento en px (0 si no hace falta)."""
    if cuello is None:
        return 0
    falta = int(cuello) + margen - int(y_top)
    return max(0, min(falta, tol // 2))
