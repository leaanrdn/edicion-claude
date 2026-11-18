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
MARGEN_CAPA_CUELLO = 20                 # 14-11 (Leandro, Dec 1 B): capa ENTERA debajo de cabeza+cuello → 20 px (zonas.margen_capa)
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
# F1-b (03-11): constantes de los controles que no estaban acá (mismos valores: el control NO se afloja)
MARGEN_TEXTO = 20                       # texto_vs_cara_final --margen-texto (texto contra texto)
CARA_MIN_CONF = 0.5                     # texto_vs_cara_final MIN_CONF (YuNet)
TOL_HOOK_X = 60                         # cartel_hook_una_altura --tol-x
CAPTION_DIF = 28                        # qa_caption_face: |con − sin| > 28 = píxel del caption
CAPTION_TOL_MENTON = 8                  # qa_caption_face: caption_top < mentón − 8 = sobre la cara
CAPTION_PERSISTE = 0.3                  # qa_caption_face: defecto real si ≥ 30 % de los cuadros (y ≥ 3)
PERSONA_MIN_AREA = 15000                # capa_vs_persona --min-area (px² de una persona en 540×960)
PERSONA_PASO = 0.25                     # capa_vs_persona --paso
CARA_FONDO_SCORE = 0.6                  # capa_vs_persona CARA_SCORE: YuNet mínimo de una cara del FONDO (01-11)
CARA_FONDO_SEGURA = 0.85                # capa_vs_persona CARA_SEGURA: cuenta aunque rembg no vea la silueta
CARA_FONDO_MIN_PX = 40                  # capa_vs_persona CARA_MIN_PX: lado menor mínimo (1080×1920)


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


def intencion_recurso(caja, cabezas, pantalla=0.95):
    """INTENCIÓN DEL RECURSO (Leandro 03-11, reglas/BROLL.md § INSERTS): caja (x0, y0, x1, y1) de un insert/card/placa en su tramo
    contra cabeza+cuello de la persona que habla en ESE tramo (la caja de `cabeza_cuello`, px de 1080×1920: una o una lista, una
    por instante) -> (modo, solape_px). 'espacio' = no la pisa (modo A: pegado, hueco ≤ INSERT_HUECO_MAX, ROJO declarable) ·
    'superpuesto' = pisa cabeza+cuello en algún instante (modo B, foco: lo mide el tope de foco, ⏳ pendiente de Leandro) ·
    'pantalla' = fullscreen (fuera de los dos modos). Cualquier solape cuenta (conservador). Sin persona -> 'espacio'."""
    x0, y0, x1, y1 = (int(v) for v in caja)
    if x1 - x0 >= pantalla * W and y1 - y0 >= pantalla * H:
        return "pantalla", 0
    if cabezas and not isinstance(cabezas[0], (tuple, list)):
        cabezas = [cabezas]
    sol = 0
    for c in cabezas or []:
        sx = min(x1, int(c[2])) - max(x0, int(c[0]))
        sy = min(y1, int(c[3])) - max(y0, int(c[1]))
        if sx > 0 and sy > 0:
            sol = max(sol, sy)
    return ("superpuesto" if sol else "espacio"), sol


def sub_oculto(estilo, eventual=False, con_sub=False, split=False):
    """UNA lectura por tramo, del lado de la HERRAMIENTA (editar.ocultar_sub_carteles y subs.py): ¿el sub se apaga mientras está este
    cartel? Sí si es split (regla dura), eventual (reemplaza al sub) o no tiene fondo propio; `con_sub` (variante declarada, fuera de
    split) y el `renglon` (lo dibuja subs.py junto al sub) no lo apagan."""
    if estilo == "renglon" or (con_sub and not split):
        return False
    return bool(split or eventual or estilo not in CON_FONDO)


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


def a_salida_pip_x(q, x):
    """x (px de 1080 del a-roll entero) -> x en el cuadro de salida (misma escala que `a_salida_pip`)."""
    cx0, cy0, cx1, cy1 = [float(v) for v in q["crop"]]
    esc = (float(q["alto"]) * H / (cy1 - cy0)) if q.get("alto") else (float(q["ancho"]) / (cx1 - cx0))
    return int(round(float(q.get("x") or 0) + (x - cx0) * esc))


def pips_con_matte(edit):
    """Los pips de compose.json con matte (`mask`) y geometría completa; [] sin compose.json."""
    import json
    try:
        comp = json.loads((Path(edit) / "compose.json").read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return []
    return [q for q in (comp.get("pips") or []) if q.get("mask") and q.get("crop") and len(q["crop"]) == 4
            and q.get("y") is not None and (q.get("alto") or q.get("ancho")) and q.get("t0") is not None and q.get("t1") is not None]


def cabeza_cuello_matte(edit, q, t):
    """Caja cabeza+cuello (px de SALIDA) de la persona del pip `q` en el instante `t` de salida, medida en su MATTE (la misma
    `cabeza_cuello`), o None si falta el matte / no hay silueta."""
    import numpy as np
    msk = Path(q["mask"])
    msk = msk if msk.is_absolute() else Path(edit) / msk
    if not msk.exists():
        return None
    al = _cuadros_gris(msk, float(q.get("src_t0", 0.0)) + (t - float(q["t0"])), 1.0, 1, gris=True)
    if not al:
        return None
    cc = cabeza_cuello(np.where(al[0] > 128, 255, 0).astype(np.uint8))
    if cc is None:
        return None
    x0, y0, x1, y1 = (int(v) * 2 for v in cc)
    return a_salida_pip_x(q, x0), a_salida_pip(q, y0), a_salida_pip_x(q, x1), a_salida_pip(q, y1)


def a_salida_pip(q, y):
    """y (px de 1920 del a-roll entero) -> y en el cuadro de salida, según crop/alto|ancho/y del pip."""
    cx0, cy0, cx1, cy1 = [float(v) for v in q["crop"]]
    esc = (float(q["alto"]) * H / (cy1 - cy0)) if q.get("alto") else (float(q["ancho"]) / (cx1 - cx0))
    return int(round(float(q["y"]) + (y - cy0) * esc))


# ── CABEZA+CUELLO: UNA sola fuente (F1-b, 03-11) ──────────────────────────────────────────────────────────────────────────
def cabeza_cuello(alfa):
    """(x0, y0, x1, y1) en coords del alfa, o None: del tope de la silueta hasta la fila de los HOMBROS (ancho > 1,7 × el de la
    cabeza). Era `sub_vs_cabeza_pip.cabeza_cuello` (allá queda el alias): la miden capa_vs_persona, sub_vs_cabeza_pip,
    texto_vs_cara_final, espacio_insert, mv_cara y la herramienta del cartel."""
    import numpy as np
    m = alfa > 128
    filas = np.where(m.any(1))[0]
    if len(filas) < 10:
        return None
    top = filas[0]
    anchos = m.sum(1)
    # ancho de la cabeza: mediana de las filas 10 %-20 % de la altura de la persona
    alto = filas[-1] - top
    cab = anchos[top + int(alto * 0.05): top + int(alto * 0.15) + 1]
    ac = float(np.median(cab[cab > 0])) if (cab > 0).any() else float(anchos[top:top + 20].max())
    hombros = top + int(alto * 0.45)
    for y in range(top + int(alto * 0.12), top + int(alto * 0.6)):
        if anchos[y] > 1.7 * ac:
            hombros = y
            break
    cols = np.where(m[top:hombros + 1].any(0))[0]
    return (cols[0], top, cols[-1], hombros)


def cabezas_de_alfa(alfa, min_area=PERSONA_MIN_AREA):
    """alfa 540×960 (rembg o matte) -> [(x0, y0, x1, y1)] cabeza+cuello en px de 1080×1920, una por persona (componente conexo
    ≥ min_area). Es la medida por cuadro de capa_vs_persona."""
    import cv2
    import numpy as np
    out = []
    nlab, lab, st, _ = cv2.connectedComponentsWithStats((alfa > 128).astype(np.uint8))
    for c in range(1, nlab):
        if st[c, cv2.CC_STAT_AREA] < min_area:
            continue
        cc = cabeza_cuello(np.where(lab == c, 255, 0).astype(np.uint8))
        if cc is not None:
            out.append(tuple(v * 2 for v in cc))
    return out


def _cuellos_rembg(sin_capa, d0, d1, techo=None, paso=PERSONA_PASO, min_area=PERSONA_MIN_AREA):
    """[fondo de cabeza+cuello] (px de 1920) de cada persona de rembg (isnet-general-use) sobre `sin_capa` en d0 + i·paso: la medida
    de capa_vs_persona, mismo video e instantes. Lanza si rembg/onnxruntime no anda en este python."""
    import numpy as np
    from PIL import Image
    from rembg import new_session, remove
    n = max(1, int((d1 - d0) / paso))
    ses = new_session("isnet-general-use")
    out = []
    for fr in _cuadros_gris(sin_capa, d0, paso, n, w=W, h=H):
        rgb = np.ascontiguousarray(fr[:, :, ::-1])
        alfa = np.array(remove(Image.fromarray(rgb).resize((540, 960)), session=ses, only_mask=True))
        out += [int(hb[3]) for hb in cabezas_de_alfa(alfa, min_area) if techo is None or hb[1] < techo]
    return out


PY_REMBG = Path(r"C:\Program Files\Python312\python.exe")   # el python del cierre (capa_vs_persona); .venv-voz no corre rembg


def cuello_persona(sin_capa, d0, d1, cuello_matte=None, techo=None, paso=PERSONA_PASO, min_area=PERSONA_MIN_AREA):
    """El CUELLO (px de 1920) contra el que se arma una capa ABAJO = UNA sola fuente para herramienta y control:
    max(cabeza+cuello de rembg sobre `sin_capa` — el mismo video, los mismos instantes d0 + i·paso y la misma medida que
    capa_vs_persona —, cuello del matte). Cuando las dos fuentes no coinciden gana la que OCUPA MÁS (conservadora: el control
    no se afloja; H69-R3 ad4: rembg 1278 vs matte ≈1200). `techo` = sólo cabezas que arrancan arriba de esa y (la persona
    que habla, no un cuerpo que la capa ya tapa). Si rembg no anda en este python (.venv-voz), lo corre el del cierre.
    -> (cuello | None, fuente)."""
    import sys
    vals = [(int(cuello_matte), "matte")] if cuello_matte is not None else []
    if Path(sin_capa).exists():
        try:
            vals += [(c, "rembg") for c in _cuellos_rembg(sin_capa, d0, d1, techo, paso, min_area)]
        except Exception as ex:  # noqa: BLE001
            import json
            import subprocess
            if PY_REMBG.exists() and Path(sys.executable).resolve() != PY_REMBG.resolve():
                r = subprocess.run([str(PY_REMBG), str(Path(__file__).resolve()), "--cuellos", str(sin_capa), str(d0), str(d1),
                                    str(-1 if techo is None else int(techo))], capture_output=True, text=True, encoding="utf-8",
                                   errors="replace")
                try:
                    vals += [(int(c), "rembg") for c in json.loads(r.stdout.strip().splitlines()[-1])]
                except Exception:  # noqa: BLE001
                    print(f"   ~ zonas.cuello_persona: rembg no corrió ({type(ex).__name__}; {r.stderr.strip()[-160:]})")
            else:
                print(f"   ~ zonas.cuello_persona: rembg no corrió ({type(ex).__name__}: {ex})")
    if not vals:
        return None, "sin persona"
    v = max(vals)
    return v[0], v[1]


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
    (`cabeza_cuello`, la medida de capa_vs_persona) o None. None si no hay cara o falta algo."""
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
    pe, me, cu = [], [], []
    for f, a in zip(fr, al):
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


def caja_pip(q):
    """Caja (x0, y0, x1, y1) de SALIDA de un pip de compose.json (crop escalado por alto|ancho en x/y)."""
    cx0, cy0, cx1, cy1 = [float(v) for v in q["crop"]]
    esc = (float(q["alto"]) * H / (cy1 - cy0)) if q.get("alto") else (float(q["ancho"]) / (cx1 - cx0))
    x, y = float(q.get("x") or 0), float(q["y"])
    return int(x), int(y), int(round(x + (cx1 - cx0) * esc)), int(round(y + (cy1 - cy0) * esc))


def caras_fondo(edit, video, d0, d1, paso=PERSONA_PASO):
    """03-11 (Leandro, F1-b): las CARAS de las personas del FONDO/B-ROLL son OBSTÁCULO al ubicar una capa (caso H69-R3 ad5).
    Cajas (x0, y0, x1, y1) en 1080×1920 de `video` en d0 + i·paso: YuNet >= CARA_FONDO_SCORE y lado >= CARA_FONDO_MIN_PX, centro en
    un tramo de fondo (capa_vs_persona.fondos_de_edit) y fuera de los pips activos — la lectura de capa_vs_persona, sin su chequeo
    de silueta (rembg no corre en .venv-voz): cuenta IGUAL o MÁS caras que el control (más estricto, nunca más flojo). [] sin
    modelo, sin tramos de fondo o sin video."""
    import json
    import sys
    try:
        import cv2
    except ImportError:
        return []
    vdir = str(Path(__file__).resolve().parents[1] / "verificar")
    if vdir not in sys.path:
        sys.path.insert(0, vdir)
    import capa_vs_persona as CP
    fondos = CP.fondos_de_edit(Path(edit))
    if not fondos or not MODELO.exists() or not Path(video).exists():
        return []
    try:
        comp = json.loads((Path(edit) / "compose.json").read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        comp = {}
    pips = [caja_pip(q) + (float(q["t0"]), float(q["t1"])) for q in (comp.get("pips") or [])
            if q.get("crop") and len(q["crop"]) == 4 and q.get("y") is not None and (q.get("alto") or q.get("ancho"))
            and q.get("t0") is not None and q.get("t1") is not None]
    yn = cv2.FaceDetectorYN.create(str(MODELO), "", (W, H), CARA_FONDO_SCORE, 0.3, 5000)
    out = []
    n = max(1, int(round((d1 - d0) / paso)))
    for i, fr in enumerate(_cuadros_gris(video, d0, paso, n, w=W, h=H)):
        t = d0 + i * paso
        zs = CP.zonas_en(fondos, pips, t)
        pt = [p[:4] for p in pips if CP.activo(p[4], p[5], t, 0.0)]
        _, cs = yn.detect(fr)
        for f in (cs if cs is not None else []):
            x0, y0, x1, y1 = float(f[0]), float(f[1]), float(f[0] + f[2]), float(f[1] + f[3])
            if float(f[14]) >= CARA_FONDO_SCORE and min(f[2], f[3]) >= CARA_FONDO_MIN_PX and CP.de_fondo((x0 + x1) / 2, (y0 + y1) / 2, zs, pt):
                out.append((int(x0), int(y0), int(x1), int(y1)))
    return out


# ── CARA DEL QUE HABLA: UNA geometría para el que UBICA (mv_cara/espacio_insert → texto_pantalla, subs.py) y el que MIDE
# (texto_vs_cara_final) — 16-11 (HERRAMIENTA E, gate 12,5 % rojo). Antes el placer medía el «cuello» con los HOMBROS de rembg
# (`cabeza_cuello`) y el gate con la caja YuNet (que baja ~0,2×alto más allá del mentón): el sub quedaba a 32 px del hombro y
# el gate veía −2…−29 px sobre el «cuello» (H70-LEAN ad6, H71-LEAN ad6…). Y el gate contaba como «cabeza» cualquier componente
# de rembg ≥ 15000 px² SIN cara (el vaso/la mano que sostiene: H77 ad2 54,6 s, x758-1000 y1254-1526) aunque la persona se viera.
# Consumidores: texto_vs_cara_final (caja cara/cuello/cabeza), espacio_insert.medir_persona (→ mv_cara y texto_pantalla),
# qa_caption_face / capa_vs_persona (leen medir_persona/cabezas_de_alfa: heredan por medir_persona).
CARA_MAX_ANCHO = 0.50                   # texto_vs_cara_final --cara-max: más ancho = falso de YuNet en luces
CARA_SCORE = 0.7                        # YuNet score_threshold del gate
CARA_BAJA_MENTON = 0.85                 # la caja YuNet baja ~0,2×alto de MÁS del mentón: «cara» llega hasta 0,85×alto
CUELLO_ANCHO = 0.70                     # franja del cuello = 0,7×ancho de la cara
PISO_LECTURA = 0.024                    # tamano_texto --piso: ningún texto de EDICIÓN baja de 0,024×alto (46 px a 1920)
ALTO_MIN_TEXTO = 50                     # texto_vs_cara_final --alto-min (caja OCR, px de 1920) ≥ piso: más chico = escena, no es rojo


def cajas_de_cara(f, cuello_alto=0.0, margen_cara=MARGEN_CARA, margen_cuello=MARGEN_CUELLO):
    """[(nombre, (x0,y0,x1,y1), margen)] de UNA cara YuNet `f` = (x0,y0,x1,y1) en 1080×1920: «cara» hasta 0,85×alto (+margen_cara)
    y «cuello» (franja de 0,7×ancho de 0,85×alto a alto×(1+cuello_alto), +margen_cuello). LA definición del gate."""
    w, h = f[2] - f[0], f[3] - f[1]
    cx = (f[0] + f[2]) / 2
    yb = f[1] + h * CARA_BAJA_MENTON
    return [("cara", (f[0], f[1], f[2], yb), margen_cara),
            ("cuello", (cx - CUELLO_ANCHO / 2 * w, yb, cx + CUELLO_ANCHO / 2 * w, f[1] + h * (1 + cuello_alto)), margen_cuello)]


def cuello_con_cara(cuello, caras):
    """Fondo del cuello contra el que el que ubica pone el sub/cartel: el MÁS BAJO entre el de rembg (hombros) y el fondo de la
    caja YuNet de cada cara (`caras` = cajas 1080×1920) — el mismo que mide el gate (`cajas_de_cara`, margen 5 < gap 32)."""
    return max([int(cuello)] + [int(round(f[3])) for f in caras])


def cabeza_es_de_persona(hb, caras, pieza_con_cara=True):
    """¿el componente de rembg `hb` (x0,y0,x1,y1; 1080×1920) cuenta como CABEZA? Sí si una cara YuNet cae adentro
    (`dentro`, la misma lectura de siempre), o si en la muestra NO hay ninguna cara pero la PIEZA sí tiene persona con cara en
    otros cuadros (de perfil/de espaldas un instante: rembg es lo único). No si hay una cara en otro lado (vaso/mano/objeto de la
    misma persona, H77 ad2 54,6 s), ni si la pieza entera no tiene ninguna cara (pizarra FACELESS, POV de manos: el «muñeco»
    dibujado o la mano no es una cabeza, H70-LEAN ad2: 8 choques). `caras` = las del que habla en la muestra."""
    if not caras:
        return bool(pieza_con_cara)
    return any(hb[0] - 20 <= (f[0] + f[2]) / 2 <= hb[2] + 20 and hb[1] - 20 <= (f[1] + f[3]) / 2 <= hb[3] for f in caras)


def pieza_con_persona(n_con_cara, n_total, minimo=0.10):
    """¿la pieza tiene una persona con cara? ≥ `minimo` de los cuadros sondeados (1/s) con una cara YuNet grande."""
    return n_total <= 0 or n_con_cara >= max(1, minimo * n_total)


def detector_caras(w=540, h=960):
    """YuNet con los parámetros del gate (score CARA_SCORE, nms 0,3). None sin cv2/modelo."""
    try:
        import cv2
        return cv2.FaceDetectorYN.create(str(MODELO), "", (w, h), CARA_SCORE, 0.3, 5000) if MODELO.exists() else None
    except Exception:  # noqa: BLE001
        return None


def caras_grandes(det, rgb540, min_ancho=CARA_MIN_ANCHO, max_ancho=CARA_MAX_ANCHO):
    """Caras (x0,y0,x1,y1) en 1080×1920 de un cuadro RGB 540×960: ancho entre min_ancho y max_ancho del cuadro (el gate)."""
    import cv2
    if det is None:
        return []
    _, cs = det.detect(cv2.cvtColor(rgb540, cv2.COLOR_RGB2BGR))
    return [(c[0] * 2, c[1] * 2, (c[0] + c[2]) * 2, (c[1] + c[3]) * 2) for c in (cs if cs is not None else [])
            if min_ancho * W <= c[2] * 2 <= max_ancho * W]


def hueco_libre(z0, z1, alto, obst, x0=0, x1=W, margen=MARGEN_CARA):
    """El hueco [z0, z1] MENOS las caras del fondo (`obst`, cajas) que se cruzan en X con la capa [x0, x1], con `margen` de aire →
    el sub-hueco donde se CENTRA la capa: el que contiene el centro del hueco si entra `alto`; si no, el más grande en el que entra.
    Sin obstáculos, o si no entra en ninguno → (z0, z1) (como antes; el control avisa). Lo usan texto_pantalla (al armar) y
    cartel_centro_hueco (al medir). -> (a, b)."""
    blo = sorted((max(z0, o[1] - margen), min(z1, o[3] + margen)) for o in obst
                 if o[0] < x1 and o[2] > x0 and o[1] - margen < z1 and o[3] + margen > z0)
    if not blo:
        return z0, z1
    libres, cur = [], z0
    for a, b in blo:
        if a > cur:
            libres.append((cur, a))
        cur = max(cur, b)
    if cur < z1:
        libres.append((cur, z1))
    entran = [l_ for l_ in libres if l_[1] - l_[0] >= alto]
    if not entran:
        return z0, z1
    mid = (z0 + z1) / 2
    con = [l_ for l_ in entran if l_[0] <= mid <= l_[1]]
    a, b = con[0] if con else max(entran, key=lambda l_: l_[1] - l_[0])
    return int(a), int(b)


def hueco_sin_sub(z0, z1, alto, banda, margen=MARGEN_TEXTO, piso=None, capa=None, tol=TOL_CENTRO):
    """16-11 (HERRAMIENTA A1; 27-09 «los elementos de edición no se tapan entre sí»): el hueco [z0, z1] MENOS la BANDA del sub
    visible en la ventana (`banda` = (top, bot) de texto_pantalla.subs_reales; None o (H, H) = sin sub) con `margen` de aire
    (el MARGEN_TEXTO de texto_vs_cara_final). El sub no se mueve (una altura por formato): se corre la capa. Pedazo ARRIBA del
    sub si entra `alto` («cartel arriba, sub al medio», 18-10); si no, el de ABAJO. Sin cruce → (z0, z1). No entra en ninguno →
    None (ese lado no sirve). Lo usan texto_pantalla (al armar) y cartel_centro_hueco (al medir). -> (a, b) | None.
    `piso` (herramienta, lado ABAJO) = cuello + MARGEN_CAPA_CUELLO: el pedazo de arriba sólo gana si la capa centrada en él queda
    a ≤ tol/2 del piso (lo que ajuste_cuello corre sin descentrar); si no, el de abajo (H70-LEAN ad6: 8 px al cuello · H73-LEAN
    ad1: −146); si el de abajo no entra, el de arriba igual (texto_pantalla avisa capa_vs_persona).
    `capa` (control) = (y0, y1) MEDIDOS: el pedazo donde la capa ESTÁ; si pisa la banda, el hueco entero (choque = texto_vs_cara_final)."""
    if not banda or banda[0] >= H or banda[1] + margen <= z0 or banda[0] - margen >= z1:
        return z0, z1
    arr, aba = (int(z0), int(banda[0] - margen)), (int(banda[1] + margen), int(z1))
    if capa is not None:
        return arr if capa[1] <= arr[1] else aba if capa[0] >= aba[0] else (z0, z1)
    entra = [p for p in (arr, aba) if p[1] - p[0] >= alto]
    if piso is not None and len(entra) == 2 and (arr[0] + arr[1] - alto) / 2 + tol // 2 < piso:
        return aba
    return entra[0] if entra else None


def margen_capa(cb, ob, et, margen=MARGEN_CAPA):
    """Aire que pide capa_vs_persona entre la capa `cb` y el obstáculo `ob` (x0, y0, x1, y1) de etiqueta `et`. 14-11 (Leandro,
    Dec 1 B): la capa ENTERA debajo de cabeza+cuello (su tope ≥ el fondo del cuello) → MARGEN_CAPA_CUELLO; arriba o al costado de
    la cabeza y la CARA de un b-roll → `margen` (30). Un `--margen` menor manda también abajo."""
    if et == "cabeza+cuello" and cb[1] >= ob[3]:
        return min(margen, MARGEN_CAPA_CUELLO)
    return margen


def ajuste_cuello(y_top, cuello, margen=MARGEN_CAPA_CUELLO, tol=TOL_CENTRO):
    """Cartel ABAJO centrado cuyo borde de arriba queda a < `margen` del cuello (capa_vs_persona): se corre hacia abajo lo que
    falta, hasta tol/2 px (Δ = 2·corrimiento ≤ tol: cartel_centro_hueco sigue verde). -> corrimiento en px (0 si no hace falta)."""
    if cuello is None:
        return 0
    falta = int(cuello) + margen - int(y_top)
    return max(0, min(falta, tol // 2))


if __name__ == "__main__":       # python zonas.py --cuellos <video> <d0> <d1> <techo|-1>  (lo llama cuello_persona desde .venv-voz)
    import json
    import sys
    if len(sys.argv) == 6 and sys.argv[1] == "--cuellos":
        _t = int(sys.argv[5])
        print(json.dumps(_cuellos_rembg(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), None if _t < 0 else _t)))
