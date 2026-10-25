"""overlays_chicos.py - detector de elementos CHICOS superpuestos (logos, stickers, iconos, flechas) sobre un video en movimiento.

Nace 25-10 (analisis de refs de edicion): `eventos_video.py` (islas quietas) encontro 0 de 4 logos que entran con un pop sobre un
talking-head (v16). Por que no: el logo entra con EASING y solo queda QUIETO ~0,3 s, y sobre ropa oscura el contraste en gris es bajo.
Aca NO se pide quietud larga ni contraste fuerte: se pide la FIRMA de un overlay rigido sobre una escena que se mueve:
  una caja donde el movimiento entre cuadros (a 2 cuadros) es ~0 mientras el ANILLO que la rodea se mueve (isla), con tamanio de
  logo (60-380 px a 1080), que dura >= 0,2 s, que ANTES no estaba quieta (entro algo) y que no es subtitulo, ni la persona,
  ni un cambio de plano, ni algo que `eventos.json` ya reporto.
⚠ EXPERIMENTAL, NO ENCHUFADO (25-10): 0/4 logos de v16 y 6 falsos positivos en H62 (ver IMPREVISTO: los logos NO quedan quietos, la caja
se mueve 20-45 niveles/2 cuadros por easing/flote + manos de la persona; la firma «isla quieta» no sirve). No usar en prep_refs.
No toca el comportamiento de `eventos_video.py` (la replica lo usa): es un script aparte, lo llama prep_refs (paso `eventos`).

Uso (.venv-voz/Scripts/python.exe, PYTHONUTF8=1):
    python scripts/verificar/overlays_chicos.py <video> [--dir <carpeta con ocr/words/pose/cuts/eventos .json>] [--out chicos.json]
Salida: lista `chicos[]` {tipo, t0, t1, plateau, caja_px [x0,y0,x1,y1] (px del video), caja (0-1), entrada, salida, ...}.
Se mide cada 2 cuadros (regla de Leandro para el analisis de recursos de edicion)."""
import json
import re
import subprocess
import sys
import time
import unicodedata
from pathlib import Path

import numpy as np
from scipy import ndimage as ndi

QW = 270                    # ancho de analisis (alto proporcional): 1080 -> /4
BL = 5                      # lado del bloque (px de analisis) = 20 px a 1080
M = 2                       # anillo en bloques
TAM = (3, 4, 6, 9, 13, 19)  # lados de caja en bloques: 60..380 px a 1080
T_IN = 2.0                  # movimiento interior maximo (niveles de gris, a 2 cuadros)
T_RING = 6.0                # movimiento minimo del anillo
RATIO = 3.0                 # anillo / interior
DUR_MIN = 0.2               # s: un overlay chico vive al menos esto
DUR_MAX = 4.0               # s: mas que esto es una cosa de la escena que esta quieta, no un sello
CAMBIO_MIN = 0.35           # fraccion de pixeles de la caja que cambian (>20) entre la meseta y 0,5 s antes / despues
FPS_PASO = 2                # medir cada 2 cuadros


def _probe(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate",
                        "-of", "default=nw=1:nk=1", str(video)], capture_output=True, text=True)
    w, h, fr = r.stdout.split()[:3]
    a, b = fr.split("/")
    return int(w), int(h), float(a) / float(b)


def decodificar(video, w, h):
    qh = int(round(QW * h / w / 2) * 2)
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-an", "-vf", f"scale={QW}:{qh}:flags=area,format=gray",
                        "-f", "rawvideo", "-"], capture_output=True)
    a = np.frombuffer(p.stdout, np.uint8)
    n = len(a) // (QW * qh)
    return a[:n * QW * qh].reshape(n, qh, QW), qh


def _iou(a, b):
    ix = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    iy = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    i = ix * iy
    u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i
    return i / u if u > 0 else 0.0


def _cajas_cuadro(blk, gh, gw):
    """-> lista de (score, inner, ring, (x0,y0,x1,y1) en bloques) cuadro flaggeado (NMS por IoU)."""
    P = np.pad(blk, M, mode="edge")
    I = np.zeros((P.shape[0] + 1, P.shape[1] + 1), np.float64)
    I[1:, 1:] = P.cumsum(0).cumsum(1)
    out = []
    for bh in TAM:
        for bw in TAM:
            if not (1 / 3 <= bw / bh <= 3) or bh > gh - 2 or bw > gw - 2:
                continue
            ny, nx = gh - bh + 1, gw - bw + 1
            ys = np.arange(ny)[:, None]
            xs = np.arange(nx)[None, :]
            def S(y0, x0, y1, x1):
                return I[y1, x1] - I[y0, x1] - I[y1, x0] + I[y0, x0]
            si = S(ys + M, xs + M, ys + M + bh, xs + M + bw)
            se = S(ys, xs, ys + bh + 2 * M, xs + bw + 2 * M)
            ai = bh * bw
            ae = (bh + 2 * M) * (bw + 2 * M)
            inn = si / ai
            rin = (se - si) / (ae - ai)
            ok = (inn <= T_IN) & (rin >= T_RING) & (rin >= RATIO * np.maximum(inn, 0.5))
            if not ok.any():
                continue
            yy, xx = np.where(ok)
            for y, x in zip(yy, xx):
                sc = (rin[y, x] - inn[y, x]) * np.sqrt(ai)
                out.append((float(sc), float(inn[y, x]), float(rin[y, x]), (int(x), int(y), int(x + bw), int(y + bh))))
    out.sort(reverse=True)
    keep = []
    for c in out:
        if all(_iou(c[3], k[3]) < 0.3 for k in keep):
            keep.append(c)
        if len(keep) >= 6:
            break
    return keep


def _norm(s):
    s = unicodedata.normalize("NFD", str(s).lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def _cargar(d, nombre):
    f = Path(d) / nombre if d else None
    if f and f.exists():
        try:
            return json.load(open(f, encoding="utf-8"))
        except Exception:
            return None
    return None


def _seguir(frames, fps):
    """frames: {i: [(score,inn,rin,box)]} -> pistas [{i0,i1,boxes:[...],n}]"""
    pistas, activas = [], []
    for i in sorted(frames):
        usados = set()
        for pz in activas:
            if i - pz["ult"] > FPS_PASO * 2:
                continue
            mejor, bi = 0.4, None
            for k, c in enumerate(frames[i]):
                if k in usados:
                    continue
                v = _iou(pz["boxes"][-1][1], c[3])
                if v > mejor:
                    mejor, bi = v, k
            if bi is not None:
                usados.add(bi)
                pz["boxes"].append((i, frames[i][bi][3], frames[i][bi][1], frames[i][bi][2]))
                pz["ult"] = i
        activas = [pz for pz in activas if i - pz["ult"] <= FPS_PASO * 2]
        for k, c in enumerate(frames[i]):
            if k not in usados:
                pz = {"boxes": [(i, c[3], c[1], c[2])], "ult": i}
                activas.append(pz)
                pistas.append(pz)
    return pistas


def detectar(video, dir_datos=None, verbose=False):
    t_ini = time.time()
    w, h, fps = _probe(video)
    a, qh = decodificar(video, w, h)
    n = len(a)
    gh, gw = qh // BL, QW // BL
    esc = w / QW
    cuts = _cargar(dir_datos, "cuts.json") or []
    cortes = [c[0] if isinstance(c, (list, tuple)) else c for c in cuts]
    ev = _cargar(dir_datos, "eventos.json") or {}
    if not cortes:
        cortes = ev.get("cortes", [])
    ocr = _cargar(dir_datos, "ocr.json") or []
    words = (_cargar(dir_datos, "words.json") or {}).get("words", [])
    pose = _cargar(dir_datos, "pose.json") or []
    # 1) cajas "isla" por cuadro (cada FPS_PASO cuadros)
    frames = {}
    for i in range(FPS_PASO, n, FPS_PASO):
        d = np.abs(a[i].astype(np.int16) - a[i - FPS_PASO].astype(np.int16)).astype(np.float32)
        blk = d[:gh * BL, :gw * BL].reshape(gh, BL, gw, BL).mean((1, 3))
        c = _cajas_cuadro(blk, gh, gw)
        if c:
            frames[i] = c
    # 2) pistas
    pistas = _seguir(frames, fps)
    min_n = max(3, int(round(DUR_MIN * fps / FPS_PASO)))
    cand = []
    for pz in pistas:
        if len(pz["boxes"]) < min_n:
            continue
        i0, i1 = pz["boxes"][0][0], pz["boxes"][-1][0]
        dur = (i1 - i0) / fps
        if dur < DUR_MIN or dur > DUR_MAX:
            continue
        bx = np.array([b[1] for b in pz["boxes"]], float)
        box = [int(np.median(bx[:, k])) for k in range(4)]
        cand.append({"i0": i0, "i1": i1, "box": box, "inn": float(np.mean([b[2] for b in pz["boxes"]])),
                     "ring": float(np.mean([b[3] for b in pz["boxes"]])), "n": len(pz["boxes"])})
    # 3) refinar caja con pixeles, entrada/salida, filtros
    res, desc = [], []
    for c in cand:
        x0, y0, x1, y1 = [v * BL for v in c["box"]]
        ia, ib = c["i0"], c["i1"]
        im = (ia + ib) // 2
        # antes: el interior no estaba quieto (entro algo) -> mide movimiento en [ia-0.6 s, ia-0.15 s]
        ja, jb = max(FPS_PASO, ia - int(0.6 * fps)), max(FPS_PASO, ia - int(0.15 * fps))
        mov_antes = float(np.mean([np.abs(a[j, y0:y1, x0:x1].astype(np.int16) - a[j - FPS_PASO, y0:y1, x0:x1].astype(np.int16)).mean()
                                   for j in range(ja, jb + 1, FPS_PASO)])) if jb > ja else 99.0
        # pixeles del logo: quietos durante la pista Y distintos de 0,5 s antes de la pista
        jr = max(0, ia - int(0.5 * fps))
        X0, Y0, X1, Y1 = max(x0 - BL, 0), max(y0 - BL, 0), min(x1 + BL, QW), min(y1 + BL, qh)
        sub = a[ia:ib + 1:FPS_PASO, Y0:Y1, X0:X1].astype(np.int16)
        quieto = (np.abs(np.diff(sub, axis=0)).max(0) <= 8) if len(sub) > 1 else np.ones(sub.shape[1:], bool)
        cambia = np.abs(a[im, Y0:Y1, X0:X1].astype(np.int16) - a[jr, Y0:Y1, X0:X1].astype(np.int16)) > 10
        m = ndi.binary_opening(ndi.binary_closing(quieto & cambia, np.ones((5, 5))), np.ones((3, 3)))
        lab, k = ndi.label(m)
        rb = [x0, y0, x1, y1]
        if k:
            tam = ndi.sum(m, lab, range(1, k + 1))
            q = int(np.argmax(tam)) + 1
            if tam[q - 1] >= 0.25 * (x1 - x0) * (y1 - y0):
                ys, xs = np.where(lab == q)
                rb = [X0 + int(xs.min()), Y0 + int(ys.min()), X0 + int(xs.max()) + 1, Y0 + int(ys.max()) + 1]
        fill = float(m[(rb[1] - Y0):(rb[3] - Y0), (rb[0] - X0):(rb[2] - X0)].mean()) if rb[2] > rb[0] and rb[3] > rb[1] else 0.0
        # entrada / salida: serie de media y desvio de la caja contra su base previa / posterior
        def serie(j0, j1):
            return np.array([[a[j, rb[1]:rb[3], rb[0]:rb[2]].mean(), a[j, rb[1]:rb[3], rb[0]:rb[2]].std()] for j in range(j0, j1)], float)
        t_a = max(0, ia - int(1.0 * fps))
        s_in = serie(t_a, ia + 1)
        base_a = np.median(s_in[: max(2, int(0.3 * fps))], axis=0)
        fin = np.median(serie(ia, ib + 1), axis=0)
        t_b = min(n, ib + int(1.0 * fps))
        s_out = serie(ib, t_b)
        base_b = np.median(s_out[-max(2, int(0.3 * fps)):], axis=0)

        def umbral(ser, base, fin_, desde_fin):
            sal = np.abs(ser - base)
            ref = np.abs(fin_ - base)
            fr = np.zeros(len(ser))
            for k in range(2):
                if ref[k] > 3:
                    fr = np.maximum(fr, sal[:, k] / ref[k]) if k == 0 else np.maximum(fr, np.minimum(sal[:, k] / ref[k], 1.5))
            return fr
        fr_in = umbral(s_in, base_a, fin, False)
        # t0 = ultimo cuadro (yendo hacia atras desde la meseta) con la caja aun cerca de la base previa
        k0 = len(fr_in) - 1
        while k0 > 0 and fr_in[k0] > 0.2:
            k0 -= 1
        t0_i = t_a + k0
        fr_out = umbral(s_out, base_b, fin, True)
        k1 = 0
        while k1 < len(fr_out) - 1 and fr_out[k1] > 0.2:
            k1 += 1
        t1_i = ib + k1
        d_in = (ia - t0_i) / fps
        d_out = (t1_i - ib) / fps

        def tipo(ser_fr, d, entrada=True):
            if d <= 0.08:
                return "seco"
            seg = ser_fr if entrada else ser_fr[::-1]
            i_hi = len(seg) - 1
            # fraccion del cambio hecha en el primer tercio de la rampa: >=0,6 -> pop/escala (ease-out); si no, fundido lineal
            k_ini = max(0, i_hi - int(d * fps))
            rampa = np.clip(seg[k_ini:], 0, 1) if entrada else np.clip(ser_fr[:max(2, int(d * fps))], 0, 1)
            if len(rampa) < 3:
                return "seco"
            if not entrada:
                rampa = 1 - rampa
                rampa = rampa[::-1] if False else rampa
            tercio = rampa[max(1, len(rampa) // 3)]
            return "pop/escala" if (entrada and tercio >= 0.6) or (not entrada and tercio >= 0.6) else "fundido"
        ent = tipo(fr_in, d_in, True)
        sal = tipo(fr_out, d_out, False)
        t0, t1 = round(t0_i / fps, 2), round(t1_i / fps, 2)
        pl = [round(ia / fps, 2), round(ib / fps, 2)]
        caja_px = [int(rb[0] * esc), int(rb[1] * esc), int(rb[2] * esc), int(rb[3] * esc)]
        ancho_px, alto_px = caja_px[2] - caja_px[0], caja_px[3] - caja_px[1]
        e = {"tipo": "overlay_chico", "t0": t0, "t1": t1, "plateau": pl, "caja_px": caja_px,
             "caja": [round(caja_px[0] / w, 3), round(caja_px[1] / h, 3), round(caja_px[2] / w, 3), round(caja_px[3] / h, 3)],
             "entrada": ent, "salida": sal, "dur_entrada_s": round(d_in, 2), "dur_salida_s": round(d_out, 2),
             "interior_mov": round(c["inn"], 2), "anillo_mov": round(c["ring"], 2), "mov_antes": round(mov_antes, 1),
             "relleno": round(fill, 2), "n": c["n"]}
        # ---- filtros
        # contenido de la caja: distinto de antes Y de despues (un sello entra y sale; una pared quieta no cambia)
        ja2 = max(0, ia - int(0.5 * fps))
        jb2 = min(n - 1, ib + int(0.5 * fps))
        bb = (slice(rb[1], rb[3]), slice(rb[0], rb[2]))
        cam_a = float((np.abs(a[im][bb].astype(np.int16) - a[ja2][bb].astype(np.int16)) > 20).mean())
        cam_b = float((np.abs(a[im][bb].astype(np.int16) - a[jb2][bb].astype(np.int16)) > 20).mean())
        e["cambio_antes"], e["cambio_despues"] = round(cam_a, 2), round(cam_b, 2)
        motivo = None
        if min(cam_a, cam_b) < CAMBIO_MIN:
            motivo = f"el contenido no cambia antes/despues ({cam_a:.2f}/{cam_b:.2f}): es parte de la escena"
        elif min(ancho_px, alto_px) < 0.04 * w:
            motivo = "demasiado chico"
        elif ancho_px * alto_px > 0.12 * w * h:
            motivo = "demasiado grande (no es chico)"
        elif mov_antes < 3.0 and max(abs(fin[0] - base_a[0]), abs(fin[1] - base_a[1])) < 6:
            motivo = "ya estaba quieto antes (parte de la escena)"
        elif max(abs(fin[0] - base_a[0]), abs(fin[1] - base_a[1])) < 4 and max(abs(fin[0] - base_b[0]), abs(fin[1] - base_b[1])) < 4:
            motivo = "no cambia la caja entre antes/durante/despues (no entro nada)"
        elif any(abs(t0 - cc) < 0.2 or abs(t1 - cc) < 0.2 or abs(pl[0] - cc) < 0.15 for cc in cortes):
            motivo = "coincide con un cambio de plano"
        else:
            # subtitulo / texto dicho: cajas OCR (px del video) dentro de la caja que coinciden con palabras dichas
            ocr_en = []
            for tt, ls in ocr:
                if t0 - 0.3 <= tt <= t1 + 0.3:
                    for L in ls:
                        cx, cy = (L[0] + L[2]) / 2, (L[1] + L[3]) / 2
                        if caja_px[0] - 20 <= cx <= caja_px[2] + 20 and caja_px[1] - 20 <= cy <= caja_px[3] + 20:
                            ocr_en.append(L[4])
            if ocr_en and words:
                dichas = {_norm(x["text"]) for x in words if x.get("type") == "word" and t0 - 1.5 <= x.get("start", 0) <= t1 + 1.5}
                tok = [_norm(t) for s in ocr_en for t in str(s).split()]
                tok = [t for t in tok if len(t) >= 2]
                if tok and sum(t in dichas for t in tok) / len(tok) >= 0.6:
                    motivo = "es texto dicho (subtitulo): " + " ".join(ocr_en)[:40]
            if not motivo and pose:
                # la persona recortada (pip / founder): la caja casi coincide con el cuadro de la persona
                tp = min(pose, key=lambda p: abs(p[0] - (t0 + t1) / 2))
                bpx = tp[1].get("box") if isinstance(tp[1], dict) else None
                if bpx and (bpx[2] - bpx[0]) < 0.8 * w:   # persona chica en cuadro = pip
                    if _iou(caja_px, bpx) > 0.5:
                        motivo = "es la persona (pip)"
            if not motivo:
                for x in ev.get("elementos", []):
                    xb = [x["caja"][0] * w, x["caja"][1] * h, x["caja"][2] * w, x["caja"][3] * h]
                    if min(x["t1"], t1) - max(x["t0"], t0) > 0.1 and (_iou(caja_px, xb) > 0.3 or
                            (caja_px[0] >= xb[0] - 20 and caja_px[2] <= xb[2] + 20 and caja_px[1] >= xb[1] - 20 and caja_px[3] <= xb[3] + 20)):
                        motivo = f"ya esta en eventos.json ({x['tipo']} {x['t0']}-{x['t1']})"
                        break
        if motivo:
            e["descartado"] = motivo
            desc.append(e)
        else:
            res.append(e)
    # fusionar duplicados (misma zona y tiempo)
    res.sort(key=lambda e: e["t0"])
    fin_l = []
    for e in res:
        dup = next((f for f in fin_l if min(f["t1"], e["t1"]) - max(f["t0"], e["t0"]) > 0 and _iou(f["caja_px"], e["caja_px"]) > 0.3), None)
        if dup:
            if e["interior_mov"] < dup["interior_mov"]:
                fin_l[fin_l.index(dup)] = e
            continue
        fin_l.append(e)
    return {"chicos": fin_l, "descartados": desc, "fps": fps, "tam": [w, h], "_s": round(time.time() - t_ini, 1)}


def main():
    A = sys.argv[1:]
    if not A:
        print(__doc__)
        return 2
    video = A[0]
    out = A[A.index("--out") + 1] if "--out" in A else None
    d = A[A.index("--dir") + 1] if "--dir" in A else None
    r = detectar(video, d)
    if out:
        json.dump(r, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for e in r["chicos"]:
        print(f"CHICO t {e['t0']}-{e['t1']} caja {e['caja_px']} entra {e['entrada']} ({e['dur_entrada_s']}s) sale {e['salida']} ({e['dur_salida_s']}s) in {e['interior_mov']} anillo {e['anillo_mov']}")
    print(f"{len(r['chicos'])} chicos, {len(r['descartados'])} descartados, {r['_s']} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
