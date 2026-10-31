# -*- coding: utf-8 -*-
"""sub_vs_cabeza_pip.py — GATE: el subtítulo QUEMADO contra la CABEZA+CUELLO de la persona, tramo por
tramo, en piezas que ALTERNAN persona chica (pip) y persona a su tamaño (full/orig).

    python scripts/verificar/sub_vs_cabeza_pip.py <carpeta pip>            # FOUNDER: adhN/pip
    python scripts/verificar/sub_vs_cabeza_pip.py <pip> --paso 0.1 --margen 30

⛔ POR QUÉ EXISTE (Leandro, 27-09: *«cuando varíes entre pip croma centro y pip croma al costado,
JAMÁS pero JAMÁS el subtítulo debe tapar la cabeza y cuello del talking-head a-roll. haz bien los
cálculos porque en lejo4 se te coló feo»*). `qa_caption_face` muestrea ~20 cuadros y su detector de
caras falla con la cara chica del PIP; el `y` por modo (`Y_POR_MODO`) se fijó a ojo, sin medir dónde
queda la cabeza con la escala y la posición reales del PIP.

QUÉ MIDE (todo en números, sin mirar imágenes)
  · SUB: píxeles donde `final.mp4` difiere de `av_nosubs.mp4` (la única capa entre los dos son los
    subs) → caja del subtítulo en cada cuadro.
  · CABEZA+CUELLO: del matte (`../edit/_compose/matte.mp4`, alfa de la persona) con la MISMA geometría
    que usa `hook_pip_founder.py` por modo: `pip` → escalado a {ancho} y pegado abajo-izq;
    `full`/`orig` → en su lugar (crop). La cabeza+cuello va desde la primera fila con alfa hasta la
    fila de los HOMBROS (el ancho del alfa supera 1,7× el ancho de la cabeza).
  · Choque = las dos cajas se tocan con menos de `--margen` px. Sale 1 si hay alguno.
"""
import argparse
import json
import os
import subprocess
import sys
import threading
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
W, H = 1080, 1920
# 31-10 (GATES-VELOCIDAD chat 3): 2 cuelgues de `capa_vs_persona` (27-10 H66-FR ad1 · 31-10 H69-R2 ad2; lo usan 11 scripts)
# con la MISMA foto del vigía: el ffmpeg `-f rawvideo -` quieto a 0 % de CPU tras escribir el 83-92 % de los cuadros, y
# python ya había leído todo lo escrito (se traba ffmpeg, no el lector); RAM al ~80 %; el reintento del cierre pasó.
# Tope SIN AVANCE: ffmpeg que no entrega un cuadro en este tiempo se mata y se relee UNA vez (env FFMPEG_TOPE_CUADRO_S).
TOPE_CUADRO_S = float(os.environ.get("FFMPEG_TOPE_CUADRO_S", "120"))


def _crudo(cmd, tam, n):
    """Corre `cmd` (ffmpeg → rawvideo por stdout) y llena un búfer reservado de UNA vez (n × tam): antes, `capture_output`
    hacía crecer un bytes de a pedazos (pico ~2× los cuadros). Sin teclado (stdin NUL; ffmpeg mira stdin en cada vuelta)
    y stderr descartado. Devuelve (búfer, cuadros enteros leídos), o (None, 0) si ffmpeg se colgó y se mató."""
    buf = np.empty(n * tam, np.uint8)
    mv = memoryview(buf)
    p = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    colgado = threading.Event()
    k = 0
    try:
        while k < n:
            t = threading.Timer(TOPE_CUADRO_S, lambda: (colgado.set(), p.kill()))
            t.start()
            try:
                got = p.stdout.readinto(mv[k * tam:(k + 1) * tam])
            finally:
                t.cancel()
            if colgado.is_set():
                return None, 0
            if got < tam:          # fin del video (como antes: un cuadro a medias no cuenta)
                break
            k += 1
    finally:
        try:
            p.stdout.close()
            p.kill()
        except Exception:  # noqa: BLE001
            pass
        p.wait()
    return buf, k


def leer_video(ruta, w, h, t0, paso, n, gris=False):
    """n cuadros desde t0 cada `paso` s, en UNA pasada (fps=1/paso).
    ⛔ 30-09 (R2-GON ad7): `fps=` a secas (round=near) devolvía el cuadro de t + ~paso/2 (medido: la muestra «38,5 s»
    era el cuadro 38,733 → el gate veía el cutaway que entraba en 38,7 y marcaba «subtítulo toca cabeza» en el fondo).
    `round=up` da el cuadro EXACTO de cada instante (medido cuadro a cuadro en 5 · 20 · 38,5 · 39,5 s)."""
    pix = "gray" if gris else "rgb24"
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t0:.3f}", "-i", str(ruta), "-vf",
           f"fps={1/paso:.4f}:round=up,scale={w}:{h}", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", pix, "-"]
    tam = w * h * (1 if gris else 3)
    for intento in (1, 2):
        buf, k = _crudo(cmd, tam, n)
        if buf is not None:
            break
        print(f"   !! ffmpeg colgado: {Path(ruta).name} desde {t0:.2f} s no entregó un cuadro en {TOPE_CUADRO_S:.0f} s "
              f"→ se mató" + (" y se relee" if intento == 1 else ""), file=sys.stderr, flush=True)
    else:
        raise RuntimeError(f"ffmpeg colgado 2 veces leyendo {ruta} (desde {t0:.2f} s, {n} cuadros): re-correr; "
                           f"si se repite, mirar RAM/GPU con quien_frena.py")
    a = buf[: k * tam]
    return a.reshape(k, h, w) if gris else a.reshape(k, h, w, 3)


def iter_video(ruta, w, h, t0, paso, n, gris=False):
    """12-10: lo mismo que `leer_video` pero en STREAMING — un cuadro por vez desde UNA sola pasada de ffmpeg (misma
    cadena de filtros: mismos cuadros). Memoria constante: `leer_video` + `.astype(int16)` pedía 8,9 GiB y
    reventaba con ArrayMemoryError con la RAM cargada (FOUNDER, 12-10)."""
    pix = "gray" if gris else "rgb24"
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t0:.3f}", "-i", str(ruta), "-vf",
           f"fps={1/paso:.4f}:round=up,scale={w}:{h}", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", pix, "-"]
    tam = w * h * (1 if gris else 3)
    p = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    try:
        while True:
            b = p.stdout.read(tam)
            if len(b) < tam:
                break
            a = np.frombuffer(b, np.uint8)
            yield a.reshape(h, w) if gris else a.reshape(h, w, 3)
    finally:
        try:
            p.stdout.close()
            p.kill()
        except Exception:  # noqa: BLE001
            pass
        p.wait()


def dur(ruta):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                 "csv=p=0", str(ruta)], capture_output=True, text=True).stdout.strip())


def cabeza_cuello(alfa):
    """(x0, y0, x1, y1) en coords del alfa, o None."""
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pip")
    ap.add_argument("--paso", type=float, default=0.1)
    ap.add_argument("--margen", type=int, default=30)
    a = ap.parse_args()
    PIP = Path(a.pip).resolve()
    EDIT = PIP.parent / "edit"
    C = json.load(open(EDIT / "compose.json", encoding="utf-8"))
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
    from pip_estandar import hook_pip_tam, pips_ancho
    # Dos formatos de compose.json: VIEJO (`matte`+`pip`+`fondos`, hook_pip_founder.py) y NUEVO
    # (`pips`[] con mask/crop/x/y/alto y SIN `matte`; H22 ad5 daba KeyError 'matte', 11-10).
    fuera = "pip"
    MULTI = None
    if "matte" in C:
        M, P = C["matte"], C.get("pip", {})
        fac = C.get("cadencia", 1.0)
        cx, cy, cw, ch = M["crop"]
        pw, ph = hook_pip_tam(P, cw, ch, W, H)
        px, py = P.get("x", 0), H - ph - P.get("abajo", 0)
        tramos, t0 = [], 0.0
        for f in C.get("fondos") or [{"t1": 1e9}]:
            tramos.append((t0, f["t1"], f.get("modo", "pip")))
            t0 = f["t1"]
        matte = EDIT / "_compose" / "matte.mp4"
    elif C.get("pips"):
        P0 = C["pips"][0]
        fac = 1.0
        cx, cy, cw, ch = P0.get("crop") or [0, 0, W, H]
        pw = pips_ancho(P0, cw, ch, H)
        ph = int(pw * ch / max(1, cw))
        px, py = P0.get("x", 0), P0.get("y", H - ph)
        tramos = sorted((q["t0"], q["t1"], "pip") for q in C["pips"])
        fuera = None          # fuera de un pip no hay persona de a-roll a la vista (cutaway/insert): no se mide
        matte = EDIT / P0["mask"]
        if not matte.exists():
            print(f"FALTA el matte {matte} (compose.json pips[0].mask)")
            return 2
        # 15-10 (H35 ad5, centro + esquina en el mismo hook): CADA pip con su propia geometría/máscara. Antes todos los
        # tramos usaban la de pips[0] y el tramo de esquina daba un ROJO falso (cabeza medida a tamaño centro).
        if len(C["pips"]) > 1:
            MULTI = []
            for q in C["pips"]:
                qcx, qcy, qcw, qch = q.get("crop") or [0, 0, W, H]
                qpw = pips_ancho(q, qcw, qch, H)
                qph = int(qpw * qch / max(1, qcw))
                qm = EDIT / q["mask"]
                if not qm.exists():
                    print(f"FALTA el matte {qm} (compose.json pips[].mask)")
                    return 2
                MULTI.append(dict(t0=q["t0"], t1=q["t1"], m=qm, cx=qcx, cy=qcy, cw=qcw, ch=qch, pw=qpw,
                                  px=q.get("x", 0), py=q.get("y", H - qph)))
    else:
        print("compose.json sin `matte` ni `pips`: no hay de dónde sacar el alfa de la persona")
        return 2
    fin, sub = PIP / "final.mp4", PIP / "av_nosubs.mp4"
    D = dur(fin)
    n = int(D / a.paso)
    # 12-10: STREAMING (un cuadro de cada video por vez) en vez de cargar los tres videos enteros en arrays
    # el matte está en tiempo de ORIGEN (antes de la cadencia): salida t → origen t*fac
    if MULTI:
        flujo = zip(iter_video(fin, W, H, 0, a.paso, n), iter_video(sub, W, H, 0, a.paso, n),
                    zip(*[iter_video(g["m"], g["cw"], g["ch"], 0, a.paso * fac, n, gris=True) for g in MULTI]))
    else:
        flujo = zip(iter_video(fin, W, H, 0, a.paso, n), iter_video(sub, W, H, 0, a.paso, n),
                    iter_video(matte, cw, ch, 0, a.paso * fac, n, gris=True))
    k = 0
    # las CARDS (lejo1, `pip/cards.json`) también difieren de av_nosubs: su tramo no se puede medir por
    # diferencia. Se dice, no se esconde; ahí el `y` del sub es el de `orig` (=full, que sí se mide).
    cards = None
    if (PIP / "cards.json").exists():
        tr = json.load(open(PIP / "cards.json", encoding="utf-8")).get("tramo", {})
        cards = (tr.get("t0", 0.0), tr.get("t1", 0.0))
        print(f"   ~ {cards[0]:.2f}-{cards[1]:.2f}s SIN MEDIR: hay cards (`cards.json`) en la diferencia")
    choques, filas = 0, []
    for i, (Ai, Bi, Mi) in enumerate(flujo):
        k = i + 1
        t = i * a.paso
        if cards and cards[0] <= t < cards[1]:
            continue
        modo = next((m for t0, t1, m in tramos if t0 <= t < t1), fuera)
        if modo is None:
            continue
        d = np.abs(Ai.astype(np.int16) - Bi.astype(np.int16)).max(2) > 60
        ys, xs = np.where(d)
        if len(ys) < 200:
            continue
        sb = (xs.min(), ys.min(), xs.max(), ys.max())
        if MULTI:      # el pip que está en pantalla en t: su máscara y su geometría
            gi = next((j for j, g in enumerate(MULTI) if g["t0"] <= t < g["t1"]), 0)
            g = MULTI[gi]
            Mi = Mi[gi]
            pw, cw, px, py = g["pw"], g["cw"], g["px"], g["py"]
        cc = cabeza_cuello(Mi)
        if cc is None:
            continue
        if modo == "pip":
            s = pw / cw
            hb = (px + cc[0] * s, py + cc[1] * s, px + cc[2] * s, py + cc[3] * s)
        else:
            hb = (cx + cc[0], cy + cc[1], cx + cc[2], cy + cc[3])
        hol_y = max(sb[1] - hb[3], hb[1] - sb[3])
        hol_x = max(sb[0] - hb[2], hb[0] - sb[2])
        hol = max(hol_y, hol_x)
        filas.append((t, modo, hb, sb, hol))
        if hol < a.margen:
            choques += 1
    # resumen por tramo
    print(f"===== {PIP.parent.name}  ({k} cuadros cada {a.paso}s · margen {a.margen}px)")
    for t0, t1, m in tramos:
        fs = [f for f in filas if t0 <= f[0] < min(t1, D)]
        if not fs:
            continue
        peor = min(fs, key=lambda f: f[4])
        hb, sb = peor[2], peor[3]
        marca = "!!" if peor[4] < a.margen else "ok"
        print(f"   {marca} {t0:6.2f}-{min(t1, D):6.2f}s {m:5} cabeza+cuello y {hb[1]:.0f}-{hb[3]:.0f} x {hb[0]:.0f}-{hb[2]:.0f}"
              f" · sub y {sb[1]}-{sb[3]} x {sb[0]}-{sb[2]} · holgura mín {peor[4]:.0f}px @ {peor[0]:.1f}s")
    if choques:
        print(f"   ROJO — {choques} cuadro(s) con el sub sobre cabeza/cuello (o a <{a.margen}px)")
        return 1
    print("   verde — el sub nunca toca cabeza ni cuello")
    return 0


if __name__ == "__main__":
    sys.exit(main())
