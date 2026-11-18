# -*- coding: utf-8 -*-
"""capa_vs_persona.py — GATE: una CAPA de edición (cartel, insert, placa, card) contra la CABEZA+CUELLO de
TODAS las personas en cuadro (a-roll, PIP, b-roll de fondo), cuadro a cuadro, en números.

    python scripts/verificar/capa_vs_persona.py <con_capa.mp4> <sin_capa.mp4> --desde 0 --hasta 3.5
    python scripts/verificar/capa_vs_persona.py R67/c4/edit/final_txt.mp4 R67/c4/edit/final.mp4 --hasta 3.5

`con_capa` y `sin_capa` son dos capas CONSECUTIVAS del pipeline (p. ej. `final_txt.mp4` con el cartel y
`final.mp4` sin él): la diferencia es la capa. Las personas salen de `rembg` (isnet-general-use) sobre
`sin_capa`, separadas por componente conexo; de cada una se mide cabeza+cuello como en
`sub_vs_cabeza_pip.py` (del tope del alfa hasta la fila de los hombros). Choque = la caja de la capa y
alguna cabeza+cuello a < `--margen` px. Sale 1 si hay choque.
14-11 (Leandro, Dec 1 B): capa ENTERA debajo de cabeza+cuello → alcanzan `zonas.MARGEN_CAPA_CUELLO` (20) px; arriba/al costado de
la cabeza y la cara de un b-roll siguen con `--margen` (30). Una sola regla: `zonas.margen_capa` (la usa texto_pantalla al ubicar).
`--por-franja 160` (30-10, H68-R2 ad4): capas SEPARADAS (cartel arriba + texto eventual abajo, a >= 160 px) se miden cada
una sola; sin el flag, una sola caja con todo lo que difiere (como siempre).

⛔ POR QUÉ (27-09): R67-c4 — el cartel del hook sobre un b-roll de paciente en primer plano. El agente
midió «40 px al cuello» con una caja de cara Haar y un modelo de visión de respaldo decía «toca la
cabeza» en tres posiciones distintas: nadie lo sabía. Gemini sin cupo, frames prohibidos → hace falta
una medida en números que no dependa de un detector de caras (Haar no ve perfiles ni caras chicas).

⛔ 01-11 (Leandro, PERMANENTE; H68-R3 ad3 y H69-R3 ad5 — rojo por el PELO de la mujer de la siesta del fondo): con
`--pisa-pelo` (modo CARTEL) las personas del B-ROLL / FONDO cuentan SÓLO por la CARA (caja YuNet, frente → mentón): el cartel
puede rozar o tapar su pelo, la cabeza de espaldas, las manos o el cuerpo. El que HABLA (a-roll, pip, croma) sigue igual
(pelo libre, se mide desde frente/cejas + cuello). Qué es FONDO sale solo de `edit/` (`texto_vs_cara_final.tramos_comp`):
plano `full` (cutaway, prefijo/sufijo) = todo · `split` = debajo de la costura · `split-inv` = arriba · `verde`/`verde-esq`
= todo lo que queda FUERA de la caja del pip (`--cortar-caja` / `--sin-caja`); sin caja de pip, croma o a-roll → todo es el
que habla (como antes). `--fondo x0,y0,x1,y1@t0-t1` suma una zona a mano; `--sin-fondo` apaga la lectura (vuelve a lo viejo).
Una cara del fondo cuenta con YuNet >= CARA_SCORE y >= CARA_MIN_PX, sobre la silueta de rembg (o >= CARA_SEGURA aunque rembg
no vea a la persona). La cabeza sin cara del fondo se informa con «~» (permitido) y NO es rojo. Inserts/placas (sin
`--pisa-pelo`): sin cambios.
"""
import argparse
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
from sub_vs_cabeza_pip import cabeza_cuello, leer_video  # noqa: E402,F401
import zonas as Z  # noqa: E402  F1-b (03-11): cabeza+cuello = UNA fuente (zonas.py) para la herramienta y este control

sys.stdout.reconfigure(encoding="utf-8")
W, H = 1080, 1920
# 01-11: la cara de una persona del FONDO (b-roll) — umbrales medidos en H68-R3 ad3 / H69-R3 ad5 (caras reales 0,62-0,88;
# falsas sobre el fósil ≤ 0,5 y de 12-18 px)
CARA_SCORE = Z.CARA_FONDO_SCORE        # YuNet mínimo para una cara del fondo
CARA_SEGURA = Z.CARA_FONDO_SEGURA      # desde acá cuenta aunque rembg no vea la silueta
CARA_MIN_PX = Z.CARA_FONDO_MIN_PX        # lado menor mínimo (1080×1920) de una cara del fondo
CARA_HABLA = 0.7        # YuNet del que habla (13-10, como siempre)
_YUNET = "face_detection_yunet_2023mar.onnx"
MODELOS = (Path(__file__).resolve().parents[2] / "modelos" / _YUNET,          # el repo (o un worktree que lo tenga)
           Path.home() / "Downloads" / "EdicionClaude" / "modelos" / _YUNET)    # el checkout principal (worktrees sin modelos/)


def modelo_yunet():
    for m in MODELOS:
        if m.exists():
            return m
    sys.exit(f"!! falta el modelo YuNet ({_YUNET}) en: " + " · ".join(str(m) for m in MODELOS))


def leer_zona(s):
    """«x0,y0,x1,y1[@t0-t1]» (1080×1920) -> (x0, y0, x1, y1, t0, t1) a resolución COMPLETA."""
    caja, _, tt = str(s).partition("@")
    x0, y0, x1, y1 = (int(float(v)) for v in caja.split(","))
    t0, t1 = (float(v) for v in tt.split("-", 1)) if tt else (float("-inf"), float("inf"))
    return x0, y0, x1, y1, t0, t1


def fondos_de_edit(e):
    """01-11: [(x0, y0, x1, y1, t0, t1, modo)] (1080×1920) donde lo que hay en cuadro es B-ROLL/FONDO, de los tramos de
    composición de la pieza (`texto_vs_cara_final.tramos_comp`: split.json, cutaways del job, compose.json inserts,
    _broll_extra.json, prefijo/sufijo). `verde`/`verde-esq` = fondo de un pip: valen sólo con una caja de pip activa
    (ver `zonas_en`). Sin `edit/` legible -> []."""
    try:
        from texto_vs_cara_final import tramos_comp
        tr, cost = tramos_comp(Path(e))
    except Exception:  # noqa: BLE001
        return []
    cost = int(cost or 1056)
    out = []
    for t0, t1, m in tr:
        caja = {"full": (0, 0, W, H), "split": (0, cost, W, H), "split-inv": (0, 0, W, cost),
                "verde": (0, 0, W, H), "verde-esq": (0, 0, W, H)}.get(m)
        if caja:
            out.append(caja + (float(t0), float(t1), m))
    return out


def activo(t0, t1, t, tol=0.05):
    return t0 - tol <= t <= t1 + tol


def zonas_en(fondos, pips, t):
    """Zonas de FONDO activas en `t` (1080×1920). Un `verde*` sin pip activo NO es fondo (croma: el que habla está en el medio)."""
    hay_pip = any(activo(p[4], p[5], t, 0.0) for p in pips)
    return [f[:4] for f in fondos if activo(f[4], f[5], t) and (hay_pip or not f[6].startswith("verde"))]


def dentro(cx, cy, caja):
    return caja[0] <= cx <= caja[2] and caja[1] <= cy <= caja[3]


def de_fondo(cx, cy, zonas, pips_t):
    """¿un punto (1080×1920) es de una persona del FONDO? Dentro de un pip activo = el que habla (False) aunque caiga en una
    zona; si no, True si cae en alguna zona de fondo."""
    if any(dentro(cx, cy, p) for p in pips_t):
        return False
    return any(dentro(cx, cy, z) for z in zonas)


def sobre_silueta(alfa, cx, cy, r=6):
    """¿hay persona (rembg, alfa a media resolución) alrededor de (cx, cy) en 1080×1920?"""
    h, w = alfa.shape[:2]
    x, y = int(cx) // 2, int(cy) // 2
    v = alfa[max(0, y - r):min(h, y + r + 1), max(0, x - r):min(w, x + r + 1)]
    return v.size > 0 and int(v.max()) > 128


def caras_de_fondo(caras, alfa, zonas, pips_t, score=CARA_SCORE, segura=CARA_SEGURA, min_px=CARA_MIN_PX):
    """caras = [(x0, y0, x1, y1, score)] (1080×1920) -> las que son de una persona del FONDO: score y tamaño mínimos, centro
    fuera de los pips y dentro de una zona de fondo, sobre la silueta de rembg (o score >= `segura`)."""
    out = []
    for x0, y0, x1, y1, s in caras:
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        if s < score or min(x1 - x0, y1 - y0) < min_px or not de_fondo(cx, cy, zonas, pips_t):
            continue
        if s >= segura or (alfa is not None and sobre_silueta(alfa, cx, cy)):
            out.append((int(x0), int(y0), int(x1), int(y1), float(s)))
    return out


def holgura(cb, ob):
    """px entre la caja de la capa y un obstáculo (x0, y0, x1, y1); < 0 = se pisan."""
    return max(cb[1] - ob[3], ob[1] - cb[3], cb[0] - ob[2], ob[0] - cb[2])


def leer_corte(s):
    """«x0,y0,x1,y1[@t0-t1]» (1080×1920) -> (x0, y0, x1, y1 a media resolución, t0, t1)."""
    caja, _, tt = str(s).partition("@")
    x0, y0, x1, y1 = (int(float(v)) // 2 for v in caja.split(","))
    t0, t1 = (float(v) for v in tt.split("-", 1)) if tt else (float("-inf"), float("inf"))
    return x0, y0, x1, y1, t0, t1


def cortar_cajas(alfa, cortes, t, ancho=2):
    """Pone en 0 el BORDE (ancho px) de cada caja activa en `t`: separa en componentes distintos lo de adentro y lo de afuera."""
    h, w = alfa.shape[:2]
    for x0, y0, x1, y1, t0, t1 in cortes:
        if not (t0 <= t <= t1):
            continue
        for ya, yb, xa, xb in ((y0 - ancho, y0 + ancho, x0, x1), (y1 - ancho, y1 + ancho, x0, x1),
                               (y0, y1, x0 - ancho, x0 + ancho), (y0, y1, x1 - ancho, x1 + ancho)):
            alfa[max(0, ya):min(h, yb), max(0, xa):min(w, xb)] = 0
    return alfa


def franjas(d, hueco=160, min_px=150):
    """30-10 (H68-R2 ad4): la máscara de la capa (bool H×W) partida en FRANJAS de filas separadas por >= `hueco` px vacíos ->
    [(x0, y0, x1, y1)] una caja por franja. Cartel arriba + eventual abajo = DOS capas, cada una se mide sola contra la persona
    (la caja unida y 184-1638 tapaba la cabeza que está ENTRE las dos). Las manchas chicas (< min_px, ruido de codificación) se
    suman a la franja que tienen a < hueco; lejos de todo, se descartan. Sin manchas grandes -> [caja de todo] (como antes)."""
    n, _, st, _ = cv2.connectedComponentsWithStats(d.astype(np.uint8), connectivity=8)
    comps = [(int(st[i, cv2.CC_STAT_TOP]), int(st[i, cv2.CC_STAT_TOP] + st[i, cv2.CC_STAT_HEIGHT] - 1),
              int(st[i, cv2.CC_STAT_LEFT]), int(st[i, cv2.CC_STAT_LEFT] + st[i, cv2.CC_STAT_WIDTH] - 1),
              int(st[i, cv2.CC_STAT_AREA])) for i in range(1, n)]
    grandes = sorted((c for c in comps if c[4] >= min_px), key=lambda c: c[0])
    if not grandes:
        ys, xs = np.where(d)
        return [(int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))] if len(ys) else []
    fr = []                                    # [y0, y1, x0, x1]
    for y0, y1, x0, x1, _a in grandes:
        if fr and y0 - fr[-1][1] < hueco:
            f = fr[-1]
            f[1], f[2], f[3] = max(f[1], y1), min(f[2], x0), max(f[3], x1)
        else:
            fr.append([y0, y1, x0, x1])
    for y0, y1, x0, x1, _a in (c for c in comps if c[4] < min_px):
        cerca = [f for f in fr if y0 - f[1] < hueco and f[0] - y1 < hueco]
        if cerca:
            f = min(cerca, key=lambda f: max(0, y0 - f[1], f[0] - y1))
            f[0], f[1], f[2], f[3] = min(f[0], y0), max(f[1], y1), min(f[2], x0), max(f[3], x1)
    return [(f[2], f[0], f[3], f[1]) for f in fr]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("con")
    ap.add_argument("sin")
    ap.add_argument("--desde", type=float, default=0.0)
    ap.add_argument("--hasta", type=float, default=3.5)
    ap.add_argument("--paso", type=float, default=Z.PERSONA_PASO)
    ap.add_argument("--margen", type=int, default=Z.MARGEN_CAPA)
    ap.add_argument("--min-area", type=int, default=Z.PERSONA_MIN_AREA, help="px² mínimos de una persona (en 540×960)")
    ap.add_argument("--sin-caja", action="append", default=[],
                    help="x0,y0,x1,y1 (1080×1920) que se BORRA del alfa antes de separar personas — p. ej. "
                         "el PIP de croma, que queda pegado a la persona de fondo y el componente conexo las "
                         "fundía en una sola con «hombros» falsos (R67-c4, 27-09). El PIP se mide aparte.")
    ap.add_argument("--cortar-caja", action="append", default=[],
                    help="28-10: x0,y0,x1,y1[@t0-t1] (1080×1920): CORTA el alfa en el BORDE de la caja (no la borra), sólo en "
                         "ese tramo — el PIP de esquina (`compose.json` pips[]) y la persona del fondo se miden como DOS "
                         "personas (fundidas daban «hombros» falsos: H66 cuerpo 22,3 s). Lo pasa cierre_pieza.")
    ap.add_argument("--pisa-pelo", action="store_true",
                    help="13-10 (Leandro, H32 ad7): el CARTEL/titular PUEDE pisar el pelo; la «cabeza» pasa a ser la "
                         "caja de la CARA (YuNet, de las cejas para abajo) + cuello. Sin cara detectada rige la "
                         "silueta completa. SÓLO para el cartel (cierre_pieza lo pasa); inserts/placas no.")
    ap.add_argument("--por-franja", type=int, default=0, metavar="PX",
                    help="30-10 (H68-R2 ad4): capas separadas por >= PX filas vacías (p. ej. 160) se miden CADA UNA SOLA contra la "
                         "persona, nunca la caja unida (cartel arriba + texto eventual abajo). Lo pasa cierre_pieza cuando la lista "
                         "`cartel` trae un `\"eventual\": true`. 0 = una sola caja (como siempre).")
    ap.add_argument("--edit", default=None,
                    help="24-10: carpeta edit/ de la pieza (lee `_desenfoque.json`); por defecto la carpeta de `con`. Los cuadros dentro de un "
                         "DESENFOQUE (`desenfoque_tramo.py`, cara ilegible) NO cuentan como capa sobre la persona: «NO APLICA». "
                         "01-11: de acá salen también las zonas de B-ROLL/FONDO (con --pisa-pelo).")
    ap.add_argument("--fondo", action="append", default=[],
                    help="01-11: x0,y0,x1,y1[@t0-t1] (1080×1920) que es B-ROLL/FONDO aunque `edit/` no lo diga: sus personas cuentan "
                         "SÓLO por la CARA (con --pisa-pelo). Se suma a lo leído de edit/.")
    ap.add_argument("--sin-fondo", action="store_true",
                    help="01-11: no leer las zonas de fondo de edit/ (todas las personas como el que habla: lo de antes del 01-11)")
    a = ap.parse_args()
    from desenfoque_ventanas import avisos as _av_desenf, cubierto as _en_desenf, tramos_aplicados as _tr_desenf
    e_dir = Path(a.edit) if a.edit else Path(a.con).resolve().parent
    vent_desenf = _tr_desenf(e_dir)
    yunet = None
    fondos, pips = [], []
    if a.pisa_pelo:
        # 01-11: UNA pasada de YuNet por cuadro a CARA_SCORE; el que habla usa >= CARA_HABLA (mismo resultado que el 0,7 de antes)
        yunet = cv2.FaceDetectorYN.create(str(modelo_yunet()), "", (W, H), CARA_SCORE, 0.3, 5000)
        fondos = ([] if a.sin_fondo else fondos_de_edit(e_dir)) + [leer_zona(s) + ("manual",) for s in a.fondo]
        pips = [leer_zona(s) for s in a.cortar_caja] + [leer_zona(s) for s in a.sin_caja]
        if fondos:
            print(f"   (01-11: personas del B-ROLL/fondo = sólo la CARA; {len(fondos)} tramo(s) de fondo"
                  f"{', ' + str(len(pips)) + ' caja(s) de pip = el que habla' if pips else ''})")
    from rembg_cache import mascara as _mascara, resumen as _resumen_vision  # 04-11: caché por cuadro idéntico (VISION_SIN_CACHE=1 la apaga)
    from rembg_cache import sesion_en_fondo
    from PIL import Image
    # 05-11 (HERRAMIENTA sesion-rembg-0511): `from rembg import new_session` + `new_session` (~1,4 s medidos) en un HILO APARTE
    # mientras se leen los dos videos; se recoge apenas terminan (`finally`: si la creación falló sale SU excepción, antes de
    # cualquier otra salida, como antes). Misma llamada, misma sesión: la clave de la caché sale de la sesión REAL.
    ses = sesion_en_fondo("isnet-general-use")
    try:
        n = max(1, int((a.hasta - a.desde) / a.paso))
        A = leer_video(a.con, W, H, a.desde, a.paso, n).astype(np.int16)
        B = leer_video(a.sin, W, H, a.desde, a.paso, n)
    finally:
        ses = ses.result()
    k = min(len(A), len(B))
    cortes = [leer_corte(s) for s in a.cortar_caja]
    if cortes:
        print(f"   (pip de esquina separado del fondo: {len(cortes)} caja(s) cortada(s) en su tramo)")
    if a.por_franja:
        print(f"   (por franja: capas separadas por >= {a.por_franja} px vacíos se miden cada una sola — cartel y eventual aparte)")
    # F1-b (03-11): PIP/croma con matte -> su cabeza+cuello del MATTE se SUMA a las de rembg (gana la que ocupa más: la misma
    # fuente que usa la herramienta, zonas.cuello_persona; el control nunca queda más flojo que antes)
    mattes = Z.pips_con_matte(e_dir)
    choques, peor = 0, None
    pelo_fondo = []             # 01-11: (t, holgura) de la capa contra cabeza/cuerpo SIN cara de una persona del fondo (permitido)
    print(f"===== {Path(a.con).parent.parent.name}/{Path(a.con).name}  {a.desde:.2f}-{a.hasta:.2f}s · {k} cuadros")
    for i in range(k):
        t = a.desde + i * a.paso
        if _en_desenf(vent_desenf, t):
            continue            # 24-10: desenfoque = cara ilegible, la capa encima no choca (se avisa abajo)
        d = np.abs(A[i] - B[i].astype(np.int16)).max(2) > 60
        # apertura 3×3: borra píxeles SUELTOS de ruido de codificación. Sin esto, sobre un b-roll
        # oscuro/ruidoso unos pocos puntos >60 lejos del cartel estiraban la caja (R67-c4, 27-09:
        # cartel real y 250-479, el gate medía 250-1058 → «holgura −516 px», falso ROJO).
        d = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
        ys, xs = np.where(d)
        if len(ys) < 300:
            continue
        cbs = franjas(d, a.por_franja) if a.por_franja else [(xs.min(), ys.min(), xs.max(), ys.max())]
        # personas a media resolución (rembg es caro)
        chico = Image.fromarray(B[i]).resize((540, 960))
        alfa = np.array(_mascara(chico, ses, "isnet-general-use"))   # = remove(…, only_mask=True), con caché (04-11)
        for cj in a.sin_caja:
            x0, y0, x1, y1 = (int(v) // 2 for v in cj.split(","))
            alfa[y0:y1, x0:x1] = 0
        cortar_cajas(alfa, cortes, t)
        zonas = zonas_en(fondos, pips, t) if yunet is not None else []
        pips_t = [p[:4] for p in pips if activo(p[4], p[5], t, 0.0)]
        for f in fondos:          # 01-11: en un split, la COSTURA separa al que habla del b-roll (componentes distintos)
            if f[6] in ("split", "split-inv") and activo(f[4], f[5], t):
                fila = (f[1] if f[6] == "split" else f[3]) // 2
                alfa[max(0, fila - 2):fila + 2, :] = 0
        caras = []
        if yunet is not None:
            _, cs_ = yunet.detect(cv2.cvtColor(B[i], cv2.COLOR_RGB2BGR))
            caras = [(float(f[0]), float(f[1]), float(f[0] + f[2]), float(f[1] + f[3]), float(f[14]))
                     for f in (cs_ if cs_ is not None else [])]
        obst = []                 # (etiqueta, caja) contra las que se mide la capa
        cabezas = Z.cabezas_de_alfa(alfa, a.min_area)
        cabezas += [m for m in (Z.cabeza_cuello_matte(e_dir, q, t) for q in mattes if activo(float(q["t0"]), float(q["t1"]), t, 0.0)) if m]
        for hb in cabezas:
            if zonas and de_fondo((hb[0] + hb[2]) / 2, (hb[1] + hb[3]) / 2, zonas, pips_t):
                # 01-11: persona del B-ROLL/fondo → su pelo/cabeza/cuerpo NO cuenta; su cara entra abajo (caras_de_fondo)
                pelo_fondo.append((t, min(holgura(cb, hb) for cb in cbs)))
                continue
            if yunet is not None:
                for fx0, fy0, fx1, fy1, sc in caras:
                    if sc < CARA_HABLA:
                        continue
                    if hb[0] - 20 <= (fx0 + fx1) / 2 <= hb[2] + 20 and hb[1] - 20 <= (fy0 + fy1) / 2 <= hb[3]:
                        hb = (hb[0], max(hb[1], fy0), hb[2], hb[3])      # el pelo queda libre: arranca la CARA
                        break
            obst.append(("cabeza+cuello", hb))
        if zonas:
            obst += [("CARA del b-roll", (x0, y0, x1, y1)) for x0, y0, x1, y1, _s in caras_de_fondo(caras, alfa, zonas, pips_t)]
        for et, ob in obst:
            for cb in cbs:            # 30-10: con --por-franja, cada capa (franja) sola; sin él, la caja de todo (una)
                hol = holgura(cb, ob)
                if peor is None or hol < peor[0]:
                    peor = (hol, t, ob, cb, et)
                if hol < Z.margen_capa(cb, ob, et, a.margen):     # 14-11 Dec 1 B: debajo del cuello 20, cabeza/cara 30
                    choques += 1
                    # números SIN reformatear (como antes): `rojos_entrega.json` acepta la línea exacta a ±0,034
                    print(f"   !! {t:5.2f}s capa y {cb[1]}-{cb[3]} x {cb[0]}-{cb[2]} · {et} y {ob[1]}-{ob[3]}"
                          f" x {ob[0]}-{ob[2]} · holgura {hol:.0f}px")
    print(_resumen_vision())
    for l_ in _av_desenf(vent_desenf, a.desde, a.hasta):
        print(l_)
    toca = [p for p in pelo_fondo if p[1] < a.margen]
    if toca:
        tp, hp = min(toca, key=lambda p: p[1])
        print(f"   ~ {len({round(p[0], 3) for p in toca})} cuadro(s): la capa roza/tapa pelo, cabeza o cuerpo de una persona del B-ROLL/fondo SIN taparle "
              f"la cara (peor {hp:.0f}px @ {tp:.2f}s) — PERMITIDO, regla Leandro 01-11: del fondo cuenta sólo la cara")
    if peor:
        hol, t, ob, cb, et = peor
        print(f"   peor holgura {hol:.0f}px @ {t:.2f}s (capa y {cb[1]}-{cb[3]} · {et} y {ob[1]}-{ob[3]})")
    if choques:
        print(f"   ROJO — {choques} cuadro(s) con la capa sobre cabeza/cuello o una cara del b-roll (o a <{a.margen}px; "
              f"<{min(a.margen, Z.MARGEN_CAPA_CUELLO)}px si va entera debajo del cuello)")
        return 1
    print("   verde — la capa no toca ninguna cabeza ni cuello" + (" ni cara del b-roll" if fondos else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
