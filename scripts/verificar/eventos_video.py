"""eventos_video.py - linea de tiempo de EVENTOS de un video de referencia (sin Claude, sin API externa).

Uso (PYTHONUTF8=1, `.venv-voz/Scripts/python.exe`):
    python scripts/verificar/eventos_video.py <video> [--out json] [--planos json] [--sin-ocr]
En codigo:  from scripts.verificar.eventos_video import analizar_completo
            res = analizar_completo(video, planos=None, cache_dir=None, ocr=True)
Prueba permanente con clips sinteticos de verdad conocida: `scripts/verificar/sondas_sinteticas.py` (correrla ANTES y DESPUES de
tocar un umbral de este archivo: R68 tiene pocos casos de cada tipo y un umbral afinado solo con R68 se sobreajusta).

PASADA 1 (barata, UNA decodificacion de cuadros chicos en gris, sin OCR):
  (a) cambios de plano   -> `cortes` (reusa transiciones_video.detectar sobre los MISMOS cuadros)
  (b) ENTRADA / SALIDA de elementos parciales -> `elementos[]` con t0, t1, caja:
      - insert / pip / split: lo que QUEDA y lo que CAMBIA en cada corte (`composicion_en_corte`). El PIP sale de la SILUETA que persiste
        (union de las regiones quietas de varios cortes), no de un rectangulo; un insert se busca por estados incluso dentro de un split.
      - overlay SIN corte (cartel, sello, flecha, forma): el PLATEAU de una region (la serie media de sus bloques queda quieta) contra
        su entorno en el tiempo. Dos casos que se resuelven igual: fondo QUIETO (el plateau difiere del fondo de antes y de despues, y los
        dos fondos se parecen) y fondo en MOVIMIENTO (la region queda quieta mientras sus vecinos se mueven: «isla»). t0 / t1 son el
        principio de la rampa de entrada y el fin de la de salida (un fundido de 1,6 s no corre el tiempo). Puede salir con el corte.
  (c) banda del SUBTITULO POR TRAMO (una por cada tramo de planos donde el subtitulo esta a la misma altura); un cartel con la misma
      letra en otra altura NO la ensancha. Del subtitulo sale estilo/y_centro/altura_fija de pocos cuadros (OCR).
PASADA 2 (fina, solo donde hace falta): movimiento por plano (fijo / zoom_paneo / video / indeterminado), actividad_tramos,
  apertura / salida de cada plano y de cada elemento = efecto SOLO del que entra / sale que se asienta (desenfoque / zoom / fundido /
  deslizamiento; seco si nada; si toca a los dos planos: tipo None + `transicion`, ver `apertura_elemento`) y OCR
  dirigido: 1 cuadro por plano, uno al final de cada plano y uno despues de cada cambio compacto (texto que aparece a destiempo).
"""
import json
import subprocess
import sys
import time
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(RAIZ))
import transiciones_video as tv  # noqa: E402

# decodificacion: cuadro CHICO en gris (la mitad de un video de 360x640). Se mantienen TODOS en memoria como uint8.
W, H = 180, 320
BL = 10                    # lado del bloque (px) -> grilla 32 x 18
GH, GW = H // BL, W // BL
VENT = 8                   # cuadros de cada ventana del escalon (~0,27 s a 30 fps)
GAP = 2                    # cuadros entre las dos ventanas
VENT_L, GAP_L, DEC_L = 8, 2, 3   # escala larga (fundidos de hasta ~2 s): ventanas de 8 muestras tomadas cada 3 cuadros (~0,8 s)
DEC_ISLAS = 3              # semillas de overlay de `islas_quietas`: 1 de cada N cuadros. 24-10 (Leandro): el análisis de RECURSOS DE
                           # EDICIÓN (analisis/refs-edicion-*/prep_refs.py) pasa `--dec-islas 2`; la réplica sigue con 3


def decodificar(video):
    """-> (fps, u8[n,H,W]) gris. Una sola llamada a ffmpeg; los cuadros se leen DIRECTO a un arreglo ya reservado (la RAM libre de esta maquina
    compartida es poca: `capture_output` junta todo en un `bytes` y dio MemoryError en un video de 5 min con 1,3 GB libres)."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate:format=duration",
                        "-of", "default=nw=1:nk=1", str(video)], capture_output=True, text=True)
    t = r.stdout.split()
    a, b = t[0].split("/")
    fps = float(a) / float(b)
    n_est = int(float(t[1]) * fps) + 8 if len(t) > 1 else 0
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(video), "-an", "-vf",
                          f"fps={fps},scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, bufsize=W * H * 4)
    chunks, n = [], 0
    if n_est:
        arr = np.empty((n_est, H, W), np.uint8)
        while n < n_est and p.stdout.readinto(memoryview(arr[n]).cast("B")) == W * H:
            n += 1
        extra = p.stdout.read()                       # si ffprobe subestimo la duracion: lo que quede
        p.stdout.close()
        p.wait()
        if len(extra) >= W * H:
            e = np.frombuffer(extra, np.uint8)[:len(extra) // (W * H) * W * H].reshape(-1, H, W)
            arr = np.concatenate([arr[:n], e])
            n = len(arr)
        return fps, arr[:n]
    x = np.frombuffer(p.stdout.read(), np.uint8)
    p.wait()
    n = len(x) // (W * H)
    return fps, x[:n * W * H].reshape(n, H, W)


def perfil_desde(u8, fps):
    """El `perfil` de transiciones_video (gris 160x90) calculado desde los cuadros ya decodificados (sin 2a decodificacion)."""
    s = np.empty((len(u8), tv.H, tv.W), np.uint8)          # reservado de una vez (np.stack de una lista duplica el pico de memoria)
    for i, f in enumerate(u8):
        s[i] = cv2.resize(f, (tv.W, tv.H), interpolation=cv2.INTER_AREA)
    n = len(s)
    L = np.zeros(n, np.float32)
    cols = np.zeros((n, 16), np.float32)
    d = np.zeros(n, np.float32)
    lap = np.zeros(n, np.float32)
    PASO = 400
    for a in range(0, n, PASO):
        b = min(a + PASO, n)
        f = s[max(a - 1, 0):b].astype(np.float32)
        o = a - max(a - 1, 0)
        g = f[o:]
        L[a:b] = g.mean((1, 2))
        cols[a:b] = g.reshape(b - a, tv.H, 16, tv.W // 16).mean((1, 3))
        if len(f) > 1:
            d[a + (1 - o):b] = np.abs(f[1:] - f[:-1]).mean((1, 2))
        lp = (g[:, 1:-1, 1:-1] * 4 - g[:, :-2, 1:-1] - g[:, 2:, 1:-1] - g[:, 1:-1, :-2] - g[:, 1:-1, 2:])
        lap[a:b] = lp.reshape(b - a, -1).var(1)
    return fps, L, cols, d, lap, s


def caracteristicas_bloque(u8):
    """-> (media[n,GH*GW], contraste[n,GH*GW]) por bloque de BL x BL px."""
    n = len(u8)
    M = np.zeros((n, GH * GW), np.float32)
    S = np.zeros((n, GH * GW), np.float32)
    PASO = 300
    for a in range(0, n, PASO):
        b = min(a + PASO, n)
        f = u8[a:b, :GH * BL, :GW * BL].astype(np.float32).reshape(b - a, GH, BL, GW, BL)
        M[a:b] = f.mean((2, 4)).reshape(b - a, -1)
        S[a:b] = f.std((2, 4)).reshape(b - a, -1)
    return M, S


def escalon(Y, vent=VENT, gap=GAP):
    """Diferencia entre la mediana de la ventana siguiente y la anterior, para cada cuadro t (n, B)."""
    n = len(Y)
    med = ndi.median_filter(Y, size=(vent, 1), mode="nearest")      # med[t] ~ mediana centrada en t
    k = vent // 2 + gap
    st = np.zeros_like(Y)
    if n > 2 * k:
        st[k:n - k] = med[2 * k:] - med[:n - 2 * k]
    return st


def vara_local(st, fps):
    """Cuanto cambia un bloque NORMALMENTE (mediana de |escalon| en +-1,5 s, submuestreada): sube con el movimiento de fondo."""
    a = np.abs(st)
    sub = a[::3]
    m = ndi.median_filter(sub, size=(max(int(fps), 3), 1), mode="nearest")
    return np.repeat(m, 3, axis=0)[:len(st)]


# ---------------------------------------------------------------------------------------------------------------
# escalones -> grupos compactos por cuadro -> eventos (seguimiento en el tiempo)
T_M, T_S, K_VARA = 16.0, 12.0, 4.0     # escalon minimo (niveles de gris) y multiplo de la vara local del bloque
T_M_L, T_S_L = 12.0, 9.0               # idem en escala larga (un fundido reparte el escalon en ~1 s)
AMIN = 5                               # bloques minimos de un grupo (0,9 % del cuadro)
COMPACTO = 0.30                        # bloques / area de su caja
CORTE_FRAC = 0.55                      # un grupo que cubre >= esta fraccion de la grilla es un CORTE, no un elemento


def mapa_escalones(M, S, fps, calm=None):
    """Bloques con escalon en cada cuadro: escala corta (cortes, fundidos de <0,3 s) U escala larga (fundidos lentos). En la escala
    larga solo se marca el MAXIMO del escalon en el tiempo (la mitad de la rampa): un fundido no ensancha el evento. Un fundido lento es
    una rafaga de escalon de ~2 s que la vara local (mediana de |escalon| alrededor) tomaria por «fondo que siempre cambia»: en la escala
    larga no se usa la vara; en su lugar el bloque tiene que estar QUIETO 1,2 s antes y 1,2 s despues (`calm`), que es lo que un fondo
    en movimiento no cumple."""
    sm, ss = escalon(M), escalon(S)
    vm, vs = vara_local(sm, fps), vara_local(ss, fps)
    F = (np.abs(sm) >= np.maximum(T_M, K_VARA * vm)) | (np.abs(ss) >= np.maximum(T_S, K_VARA * vs))
    Md, Sd = M[::DEC_L], S[::DEC_L]
    sml, ssl = escalon(Md, VENT_L, GAP_L), escalon(Sd, VENT_L, GAP_L)
    FL = (np.abs(sml) >= T_M_L) | (np.abs(ssl) >= T_S_L)
    sc = np.maximum(np.abs(sml) / T_M_L, np.abs(ssl) / T_S_L)
    kl = VENT_L // 2 + GAP_L
    FL &= sc >= ndi.maximum_filter1d(sc, size=2 * kl + 1, axis=0, mode="nearest")
    if calm is None:
        calm = calma_bloques(M, S, fps)[0]
    cd = calm.reshape(len(M), -1)[::DEC_L]
    k = max(int(1.0 * fps / DEC_L), 2)
    antes, despues = np.zeros_like(cd), np.zeros_like(cd)
    antes[k:] = cd[:-k]
    despues[:-k] = cd[k:]
    FL &= antes & despues
    F |= np.repeat(FL, DEC_L, axis=0)[:len(M)]
    return F.reshape(len(M), GH, GW), sm, ss


def _iou(a, b):
    ix = max(0, min(a[1], b[1]) - max(a[0], b[0]))
    iy = max(0, min(a[3], b[3]) - max(a[2], b[2]))
    i = ix * iy
    u = (a[1] - a[0]) * (a[3] - a[2]) + (b[1] - b[0]) * (b[3] - b[2]) - i
    return i / u if u > 0 else 0.0


def grupos_por_cuadro(F, amin=AMIN):
    """-> lista por cuadro de (n_bloques, (c0,c1,r0,r1)) de los grupos conectados >= amin y compactos."""
    out = []
    for i in range(len(F)):
        f = F[i]
        if f.sum() < amin:
            out.append([])
            continue
        lab, k = ndi.label(f)
        gs = []
        for j, sl in enumerate(ndi.find_objects(lab), 1):
            nb = int((lab[sl] == j).sum())
            if nb < amin:
                continue
            r0, r1, c0, c1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
            if nb / ((r1 - r0) * (c1 - c0)) < COMPACTO:
                continue
            gs.append((nb, (c0, c1, r0, r1)))
        out.append(gs)
    return out


def seguir(grupos, fps, hueco=3, iou_min=0.3):
    """Une los grupos de cuadros vecinos (misma zona) en eventos {i0,i1,caja(bloques),nmax,corte}."""
    activos, listos = [], []
    for i, gs in enumerate(grupos):
        usados = set()
        for e in activos:
            mejor, bj = 0.0, None
            for j, (nb, bx) in enumerate(gs):
                if j in usados:
                    continue
                o = _iou(e["caja"], bx)
                if o > mejor:
                    mejor, bj = o, j
            if bj is not None and mejor >= iou_min:
                nb, bx = gs[bj]
                usados.add(bj)
                e["i1"] = i
                e["caja"] = (min(e["caja"][0], bx[0]), max(e["caja"][1], bx[1]), min(e["caja"][2], bx[2]), max(e["caja"][3], bx[3]))
                e["nmax"] = max(e["nmax"], nb)
                e["serie"].append((i, nb))
        for j, (nb, bx) in enumerate(gs):
            if j not in usados:
                activos.append({"i0": i, "i1": i, "caja": bx, "nmax": nb, "serie": [(i, nb)]})
        nuevos = []
        for e in activos:
            (nuevos if i - e["i1"] <= hueco else listos).append(e)
        activos = nuevos
    listos += activos
    for e in listos:
        c0, c1, r0, r1 = e["caja"]
        e["corte"] = e["nmax"] >= CORTE_FRAC * GH * GW
        pico = [i for i, nb in e["serie"] if nb >= 0.8 * e["nmax"]]
        e["t"] = round((e["i0"] + e["i1"]) / 2 / fps, 2)
        e["t_pico"] = round((pico[0] + pico[-1]) / 2 / fps, 2)
        e["t_ini"] = round(e["i0"] / fps, 2)
        e["t_fin"] = round(e["i1"] / fps, 2)
        e["caja_f"] = [round(c0 / GW, 3), round(r0 / GH, 3), round(c1 / GW, 3), round(r1 / GH, 3)]
    listos.sort(key=lambda e: e["i0"])
    return listos


# ---------------------------------------------------------------------------------------------------------------
# OCR de POCOS cuadros (RapidOCR, GPU si se puede) y subtitulo
import texto_en_video as tev  # noqa: E402

_MOTOR = {}
ERRORES_OCR = []      # tiempos de cuadros que el OCR no pudo leer tras 3 intentos (memoria): se anotan, no se pierden en silencio


def _motor(gpu_ok):
    k = "gpu" if gpu_ok else "cpu"
    if k not in _MOTOR:
        from rapidocr_onnxruntime import RapidOCR
        m = None
        if gpu_ok:
            try:
                import torch  # noqa: F401  (trae las DLL de cuDNN/cuBLAS que onnxruntime-gpu necesita)
                m = RapidOCR(det_use_cuda=True, cls_use_cuda=True, rec_use_cuda=True)
            except Exception:  # noqa: BLE001
                m = None
        _MOTOR[k] = m or RapidOCR(intra_op_num_threads=4, inter_op_num_threads=1)
    return _MOTOR[k]


def iter_cuadros(video, tiempos):
    """Genera (t, cuadro BGR a tamano original) de los tiempos pedidos, en orden y en UNA pasada secuencial, sin guardarlos (cientos de cuadros
    de un video de 5 min no caben juntos en memoria: 'bad allocation' del OCR en una corrida de prueba)."""
    cap = cv2.VideoCapture(str(video))
    vfps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    idx = {}
    for t in tiempos:
        idx.setdefault(min(n - 1, max(0, int(round(t * vfps)))), []).append(t)
    if not idx:
        cap.release()
        return
    last = max(idx)
    i = 0
    while i <= last:
        if not cap.grab():
            break
        if i in idx:
            ok, fr = cap.retrieve()
            if ok:
                for t in idx[i]:
                    yield t, fr
        i += 1
    cap.release()


def leer_cuadros(video, tiempos):
    """{t: cuadro} (solo para pocos cuadros; para muchos usar `iter_cuadros`)."""
    return dict(iter_cuadros(video, tiempos))


def ocr_cuadros(cuadros):
    """OCR de {t: cuadro} o de un iterable de (t, cuadro) -> lineas como las de texto_en_video (t, txt, sc, x0,y0,x1,y1, con). Va dentro de gpu()."""
    import contextlib
    import os
    from scripts.comun import gpu_lock       # si el candado no se puede importar, FALLA (sin no-op silencioso)
    lineas = []
    # GPU SOLO dentro de gpu(); si otro trabajo ya la tiene (candado vigente) NO se espera: OCR en CPU (pocos cuadros).
    usar_gpu = os.environ.get("OCR_GPU", "1") != "0" and not gpu_lock.LOCK.exists()
    with (gpu_lock.gpu("eventos_video ocr") if usar_gpu else contextlib.nullcontext()):
        motor = _motor(usar_gpu)
        for t, fr in (sorted(cuadros.items()) if isinstance(cuadros, dict) else cuadros):
            h0, w0 = fr.shape[:2]
            if h0 > tev.MAX_ALTO:
                fr = cv2.resize(fr, (int(w0 * tev.MAX_ALTO / h0), tev.MAX_ALTO), interpolation=cv2.INTER_AREA)
            h, w = fr.shape[:2]
            g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
            res = None
            for intento in range(3):
                try:
                    res, _ = motor(fr)
                    break
                except Exception as e:  # noqa: BLE001
                    # la maquina se comparte: con < 1 GB libres onnxruntime da «bad allocation»; se espera y se reintenta, no se pierde el video
                    if "alloc" not in str(e).lower() and "memory" not in str(e).lower():
                        raise
                    import gc
                    gc.collect()
                    time.sleep(4 * (intento + 1))
            else:
                ERRORES_OCR.append(round(float(t), 2))
                continue
            for box, txt, sc in res or []:
                txt = txt.strip()
                if float(sc) < tev.MIN_CONF or len(txt) < 2:
                    continue
                xs, ys = [p[0] for p in box], [p[1] for p in box]
                x0, x1, y0, y1 = min(xs) / w, max(xs) / w, min(ys) / h, max(ys) / h
                reg = g[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]
                con = float(np.percentile(reg, 90) - np.percentile(reg, 10)) if reg.size else 0.0
                lineas.append({"t": round(float(t), 3), "txt": txt, "sc": round(float(sc), 3), "x0": round(x0, 4),
                               "y0": round(y0, 4), "x1": round(x1, 4), "y1": round(y1, 4), "con": round(con, 1)})
    return lineas


def _obs_subtitulo(lineas):
    """Del OCR de pocos cuadros: bloques candidatos a subtitulo (centrados, de poca altura de letra, texto valido) y la FAMILIA de altura
    de letra con mas observaciones. -> dict(bl, fam_h, obs) o None si hay < 3 candidatos."""
    bl = tev.a_bloques(lineas)
    cand = [b for b in bl if abs((b["x0"] + b["x1"]) / 2 - 0.5) <= tev.CENTRO_TOL and b["x1"] - b["x0"] >= tev.ANCHO_MIN
            and b["n"] <= tev.MAX_LINEAS and b["h"] <= tev.MAX_H_SUB and tev.texto_valido(b["txt"])]
    if len(cand) < 3:
        return {"bl": bl, "cand": cand, "obs": [], "fam_h": None}
    fams = []
    for b in sorted(cand, key=lambda b: b["h"]):
        for f in fams:
            if abs(b["h"] - f["h"]) / f["h"] <= tev.H_TOL:
                f["b"].append(b)
                f["h"] = float(np.median([x["h"] for x in f["b"]]))
                break
        else:
            fams.append({"h": b["h"], "b": [b]})
    fam = max(fams, key=lambda f: len({x["t"] for x in f["b"]}))
    obs = [b for b in fam["b"] if abs(b["h"] - fam["h"]) / fam["h"] <= tev.H_TOL]
    return {"bl": bl, "cand": cand, "obs": obs, "fam_h": fam["h"]}


def subtitulo_de(lineas):
    """El subtitulo es texto CENTRADO, de poca altura de letra, que se repite en la misma banda.
    -> {hay, y_centro, altura_fija, n_obs, y0, y1, h_letra, mayusculas} (y en fraccion del alto). Familia = altura de letra.
    y0/y1 son de la ZONA PRINCIPAL (un cartel con la misma letra en otra altura no ensancha la banda)."""
    base = _obs_subtitulo(lineas)
    bl, cand, obs = base["bl"], base["cand"], base["obs"]
    if not obs:
        return {"hay": False, "y_centro": None, "altura_fija": None, "n_obs": len(cand)}
    fam_h = base["fam_h"]
    ys = np.array([(b["y0"] + b["y1"]) / 2 for b in obs])
    # zona principal: el pico de y (ventana 0,12) con mas observaciones
    pico = max(ys, key=lambda y: int((np.abs(ys - y) <= 0.06).sum()))
    prin = ys[np.abs(ys - pico) <= 0.06]
    y_med = float(np.median(prin))
    # altura fija: en un cuadro hay UN subtitulo. Un bloque fuera de la banda cuenta como «se movio» solo si en ese cuadro no
    # hay otro bloque en la banda (seria otro texto) ni un texto mas grande (placa / lamina). Medido sobre R68: 1 caso basta.
    por_t = {}
    for b in obs:
        por_t.setdefault(b["t"], []).append(b)
    grandes = {b["t"] for b in bl if b["h"] >= 1.3 * fam_h and b["x1"] - b["x0"] >= tev.ANCHO_MIN}
    # un subtitulo de 1, 2 o 3 renglones puede estar anclado arriba, al centro o abajo: «en su sitio» = UNA de las tres aristas coincide
    prin_b = [b for b in obs if abs((b["y0"] + b["y1"]) / 2 - y_med) <= 0.06]
    anc = [float(np.median([b[k] for b in prin_b])) for k in ("y0", "y1")] + [y_med]

    def en_sitio_b(b):
        return min(abs(b["y0"] - anc[0]), abs(b["y1"] - anc[1]), abs((b["y0"] + b["y1"]) / 2 - anc[2])) <= tev.FIJA_TOL
    fuera = []
    for t, bs in por_t.items():
        if any(en_sitio_b(b) for b in bs) or t in grandes:
            continue
        fuera.append(float(np.median([(b["y0"] + b["y1"]) / 2 for b in bs])))
    coherente = len(fuera) >= 1
    en_sitio = 1.0 - len(fuera) / max(len(por_t), 1)
    letras = [c for b in obs for c in b["txt"] if c.isalpha()]
    may = sum(c.isupper() for c in letras) / max(1, len(letras))
    return {"hay": True, "y_centro": round(y_med, 3), "altura_fija": not coherente,
            "frac_en_sitio": round(en_sitio, 3), "n_obs": len(obs), "fuera_de_banda": [round(y, 3) for y in fuera], "h_letra": round(fam_h, 4),
            "mayusculas": bool(may >= 0.8), "y0": round(float(np.percentile([b["y0"] for b in prin_b], 10)), 3),
            "y1": round(float(np.percentile([b["y1"] for b in prin_b], 90)), 3)}


# ---------------------------------------------------------------------------------------------------------------
# banda del subtitulo POR TRAMO
ANCHO_SUB = 5               # columnas minimas de un cambio de subtitulo
ALTO_SUB = 9                # filas maximas
ZONA_Y = 0.07               # dos observaciones del subtitulo a menos de esto en y (fraccion del alto) son la misma zona
SIM_TXT = 0.75              # dos lecturas con esta similitud son el MISMO texto


def _yc(b):
    return (b["y0"] + b["y1"]) / 2


def _distintos(obs):
    """Cuantos textos distintos hay entre las observaciones (similitud < SIM_TXT = otro texto)."""
    import difflib
    grupos = []
    for b in obs:
        nb = tev.norm(b["txt"])
        for g in grupos:
            if difflib.SequenceMatcher(None, nb, g).ratio() >= SIM_TXT:
                break
        else:
            grupos.append(nb)
    return len(grupos)


def bandas_subtitulo(lineas, cuts, dur):
    """Banda del subtitulo POR TRAMO -> [{t0,t1,filas:[r0,r1],y0,y1,n_obs}] (filas de la grilla).
    Un tramo = planos consecutivos donde las observaciones del subtitulo (misma familia de letra) estan a la misma altura (+-ZONA_Y). Una
    zona con el MISMO texto en >= 2 momentos no es subtitulo (es un cartel que se queda): no genera banda. Con una sola lectura se supone
    subtitulo (la letra es la del subtitulo del video). Medido por sonda sintetica: un cartel con la letra del subtitulo en otra altura
    ensanchaba la banda unica de 5 a 20 filas."""
    base = _obs_subtitulo(lineas)
    obs = base["obs"]
    if not obs:
        return []
    lim = [0.0] + list(cuts) + [dur]

    def plano_de(t):
        k = 0
        for i in range(len(lim) - 1):
            if lim[i] <= t + 1e-6:
                k = i
        return k
    por_plano = {}
    for b in obs:
        por_plano.setdefault(plano_de(b["t"]), []).append(b)
    zonas = []
    for p in sorted(por_plano):
        bs = sorted(por_plano[p], key=_yc)
        g = [bs[0]]
        for b in bs[1:]:
            if _yc(b) - _yc(g[-1]) <= ZONA_Y:
                g.append(b)
            else:
                zonas.append((p, g))
                g = [b]
        zonas.append((p, g))
    cadenas = []
    for p, g in sorted(zonas, key=lambda z: z[0]):
        yc = float(np.median([_yc(b) for b in g]))
        for c in cadenas:
            if 1 <= p - c["ult"] <= 2 and abs(c["yc"] - yc) <= ZONA_Y:
                c["obs"] += g
                c["planos"].append(p)
                c["ult"] = p
                c["yc"] = float(np.median([_yc(b) for b in c["obs"]]))
                break
        else:
            cadenas.append({"obs": list(g), "planos": [p], "ult": p, "yc": yc})
    out = []
    for c in cadenas:
        obs_c = c["obs"]
        nd = _distintos(obs_c)
        if len(obs_c) >= 2 and nd == 1:
            continue                    # el mismo texto varias veces en la misma zona: cartel / titulo, no subtitulo
        y0 = float(np.percentile([b["y0"] for b in obs_c], 10))
        y1 = float(np.percentile([b["y1"] for b in obs_c], 90))
        r0, r1 = max(int(y0 * GH) - 1, 0), min(int(y1 * GH) + 2, GH)
        if r1 - r0 > ALTO_SUB + 2:       # una banda de subtitulo es baja: se recorta alrededor de su centro
            mid = int(c["yc"] * GH)
            r0, r1 = max(mid - (ALTO_SUB + 2) // 2, 0), min(mid + (ALTO_SUB + 2) // 2 + 1, GH)
        out.append({"t0": round(lim[min(c["planos"])], 2), "t1": round(lim[max(c["planos"]) + 1], 2), "filas": [r0, r1], "y0": round(y0, 3),
                    "y1": round(y1, 3), "n_obs": len(obs_c), "textos_distintos": nd})
    return sorted(out, key=lambda b: b["t0"])


def _banda_en(bandas, t0, t1):
    """Banda (r0, r1) vigente en [t0, t1]. `bandas` = None | (r0, r1) fija | lista de {t0,t1,filas}. Une las que solapan el intervalo."""
    if not bandas:
        return None
    if isinstance(bandas, (tuple, list)) and len(bandas) == 2 and not isinstance(bandas[0], dict):
        return (int(bandas[0]), int(bandas[1]))
    rs = [b["filas"] for b in bandas if min(b["t1"], t1) - max(b["t0"], t0) > 0.02]
    if not rs:
        return None
    return (min(r[0] for r in rs), max(r[1] for r in rs))


def es_subtitulo(e, bandas):
    banda = _banda_en(bandas, e["t_ini"] - 0.05, e["t_fin"] + 0.05)
    if banda is None or e["corte"]:
        return False
    c0, c1, r0, r1 = e["caja"]
    dentro = max(0, min(r1, banda[1]) - max(r0, banda[0])) / max(r1 - r0, 1)
    return dentro >= 0.85 and (r1 - r0) <= ALTO_SUB


# ---------------------------------------------------------------------------------------------------------------
# COMPOSICION EN CADA CORTE: lo que NO cambia entre antes y despues de un corte dice si el plano es parcial
# (insert / split: el a-roll queda; pip: la persona queda). Un corte total no deja nada igual.
IG_M, IG_S = 10.0, 8.0          # un bloque «igual» cambia menos que esto (media / contraste)
PARCIAL_IG, PARCIAL_CH = 0.06, 0.08    # fraccion minima de la grilla: region que queda / region que cambia
INSERT_MIN_S = 0.8              # un insert dura al menos esto (medido R68: el mas corto 1,4 s)
PIP_FILL = 0.40                 # un PIP es una silueta o un recuadro: bloques / area de su caja (la silueta de un busto llena ~0,55)
PIP_TEX = 10.0                  # textura minima (contraste medio de los bloques): una region PLANA igual antes y despues no es un PIP
FLAT_S = 3.0                    # un bloque con contraste < esto antes Y despues del corte es plano: «igual» por casualidad, no cuenta
PIP_CH_MIN = 0.3                # fraccion de la grilla que CAMBIA en cada corte de un PIP (el fondo cambia casi entero)
PIP_MAX = 0.25                  # si lo que queda es <= esto de la grilla, lo que queda ES el elemento (pip)
DIST_BASE = 14.0                # una region cuyo contenido dista de la base mas que esto es un elemento
ES_SPLIT_ANCHO = 0.9            # una region que cubre >= esto del ancho (o alto) es un split, no un insert


def _mediana(X, a, b):
    return np.median(X[a:b], 0)


def _mayor_comp(mask):
    lab, k = ndi.label(mask)
    if k == 0:
        return None, 0
    tam = ndi.sum(mask, lab, range(1, k + 1))
    j = int(np.argmax(tam)) + 1
    m = lab == j
    r = np.where(m.any(1))[0]
    c = np.where(m.any(0))[0]
    return (int(c[0]), int(c[-1]) + 1, int(r[0]), int(r[-1]) + 1), m


def composicion_en_corte(M, S, fps, c, previo=None, siguiente=None, banda=None):
    """Compara el estado de cada bloque ANTES y DESPUES del corte `c`. Ventanas proporcionales al largo de los planos vecinos
    (la apertura de un insert dura ~0,3 s: la ventana de despues arranca pasada ella, salvo que el plano sea corto).
    `banda` = (r0, r1) filas del subtitulo o lista por tramo: no cuentan (el subtitulo sigue entre planos); se interpolan de las filas vecinas."""
    banda = _banda_en(banda, c - 0.4, c + 0.4)
    n = len(M)
    i = int(round(c * fps))
    Lp = (c - previo) if previo is not None else c
    Ls = (siguiente - c) if siguiente is not None else (n / fps - c)
    a0, a1 = max(i - int(min(0.5, 0.85 * Lp) * fps), 0), max(i - int(0.1 * fps), 1)
    b0 = min(i + int(min(0.35, 0.35 * Ls) * fps), n - 1)
    b1 = min(i + int(min(0.65, 0.9 * Ls) * fps) + 1, n)
    if a1 - a0 < 2 or b1 - b0 < 2:
        return None
    Ma, Sa, Mb, Sb = _mediana(M, a0, a1), _mediana(S, a0, a1), _mediana(M, b0, b1), _mediana(S, b0, b1)
    ig = ((np.abs(Ma - Mb) < IG_M) & (np.abs(Sa - Sb) < IG_S)).reshape(GH, GW)
    # un bloque PLANO antes y despues (fondo negro, pared lisa) es «igual» por casualidad: no prueba que haya un elemento que queda.
    # Para el PIP solo cuentan los bloques CON textura («tex»); `ig` (split / insert) sigue como siempre.
    plano = ((Sa < FLAT_S) & (Sb < FLAT_S)).reshape(GH, GW)
    # «parecido» (el doble de tolerancia): la persona de un PIP se mueve y sus bloques de borde no quedan estrictamente iguales
    igl = ((np.abs(Ma - Mb) < 2.2 * IG_M) & (np.abs(Sa - Sb) < 2.2 * IG_S)).reshape(GH, GW) & ~plano
    libre = np.ones((GH, GW), bool)
    if banda:
        r0, r1 = max(banda[0], 0), banda[1]
        libre[r0:r1, :] = False
        if r0 > 0 and r1 < GH:      # la banda hereda lo que pasa justo encima y justo debajo (un PIP la cruza)
            arriba, abajo = ig[r0 - 1, :].copy(), ig[r1, :].copy()
            ig[r0:r1, :] = (arriba & abajo)[None, :]
            chmask = ~ig
            chmask[r0:r1, :] = (~arriba & ~abajo)[None, :]
            ig = ndi.binary_opening(ig, np.ones((2, 2)))
            cb_ig, m_ig = _mayor_comp(ig)
            cb_ch, m_ch = _mayor_comp(ndi.binary_opening(chmask, np.ones((2, 2))))
            return _empaca(c, ig, cb_ig, m_ig, cb_ch, m_ch, Ma, Sa, Mb, Sb, igl, ndi.binary_opening(ig & ~plano, np.ones((2, 2))))
    ig = ndi.binary_opening(ig & libre, np.ones((2, 2)))
    cb_ig, m_ig = _mayor_comp(ig)
    cb_ch, m_ch = _mayor_comp(ndi.binary_opening(~(ig | ~libre), np.ones((2, 2))))
    return _empaca(c, ig, cb_ig, m_ig, cb_ch, m_ch, Ma, Sa, Mb, Sb, igl, ndi.binary_opening(ig & ~plano & libre, np.ones((2, 2))))


def _empaca(c, ig, cb_ig, m_ig, cb_ch, m_ch, Ma, Sa, Mb, Sb, igl=None, igt=None):
    tot = GH * GW
    cb_t, m_t = _mayor_comp(igt) if igt is not None else (None, None)
    f = lambda cb: [round(cb[0] / GW, 3), round(cb[2] / GH, 3), round(cb[1] / GW, 3), round(cb[3] / GH, 3)] if cb else None
    fill = lambda cb, m: float(m.sum()) / max((cb[1] - cb[0]) * (cb[3] - cb[2]), 1) if cb else 0.0
    return {"t": round(c, 2), "ig_frac": round(float(ig.mean()), 3), "ig_big": round(float(m_ig.sum()) / tot, 3) if cb_ig else 0.0,
            "ch_big": round(float(m_ch.sum()) / tot, 3) if cb_ch else 0.0, "ig_caja": f(cb_ig), "ch_caja": f(cb_ch),
            "ig_fill": round(fill(cb_ig, m_ig), 2), "ch_fill": round(fill(cb_ch, m_ch), 2),
            "tex_big": round(float(m_t.sum()) / tot, 3) if cb_t else 0.0, "tex_caja": f(cb_t),
            "_ch_mask": m_ch, "_ig_mask": m_ig, "_ig_tex": m_t if cb_t else None, "_ig_loose": igl if igl is not None else ig, "_a": (Ma, Sa), "_b": (Mb, Sb)}


def _iou_f(a, b):
    if not a or not b:
        return 0.0
    return _iou((a[0], a[2], a[1], a[3]), (b[0], b[2], b[1], b[3]))


def _tipo_corte_parcial(x):
    """En ESTE corte, la region que cambia es una franja de lado a lado (split) o un recuadro (insert)."""
    cb = x["ch_caja"]
    return "split" if (cb[2] - cb[0] >= ES_SPLIT_ANCHO or cb[3] - cb[1] >= ES_SPLIT_ANCHO) else "insert"


def _pip(ch, previo, sig):
    """PIP = la SILUETA con textura que queda quieta en los cortes de la racha (bloques presentes en >= la mitad de los cortes), no la
    mediana de cajas. Una region plana (fondo negro igual en dos planos) no es PIP: pide textura. Un solo corte basta si la silueta toca
    un borde del cuadro y es muy texturada. -> elemento o None."""
    ms = np.stack([x["_ig_tex"] for x in ch])
    nuc = ms.mean(0) >= 0.5
    ls = np.stack([x["_ig_loose"] for x in ch]).mean(0) >= 0.5
    # el nucleo estricto (lo que queda IGUAL) crece por lo que queda PARECIDO: la cabeza que se mueve completa la silueta; el fondo, que
    # cambia por completo en cada corte, no entra
    pers = ndi.binary_propagation(nuc, mask=(ls & ndi.binary_dilation(nuc, np.ones((3, 3)), iterations=6)) | nuc)       # crece <= 6 bloques
    pers = ndi.binary_closing(pers, np.ones((3, 3)))
    cb, m = _mayor_comp(pers)
    if cb is None:
        return None
    area = (cb[1] - cb[0]) * (cb[3] - cb[2])
    fill = float(m.sum()) / max(area, 1)
    tex = float(np.mean(ch[0]["_a"][1].reshape(GH, GW)[m]))
    # con UN solo corte (sin otro que confirme) la silueta tiene que ser del tamano de una persona (>= 12 % de la grilla), muy texturada y apoyada
    # en el borde de abajo (un PIP es una persona recortada en la esquina); medido en R68: una placa fija y una region de a-roll daban «PIP» con un corte
    solo_uno_ok = float(m.sum()) / (GH * GW) >= 0.12 and tex >= 1.4 * PIP_TEX and cb[3] >= GH - 1
    if fill < PIP_FILL or tex < PIP_TEX or not (len(ch) >= 2 or solo_uno_ok):
        return None
    # un PIP es CHICO frente al fondo (que cambia casi por completo en cada corte); una region que ocupa casi todo el ancho o el alto es un a-roll
    # (split / insert), y si lo de alrededor casi no cambia es una placa fija, no una persona sobre fondos distintos
    if cb[1] - cb[0] >= ES_SPLIT_ANCHO * GW or cb[3] - cb[2] >= ES_SPLIT_ANCHO * GH or float(np.median([x["ch_big"] for x in ch])) < PIP_CH_MIN:
        return None
    caja = [round(cb[0] / GW, 3), round(cb[2] / GH, 3), round(cb[1] / GW, 3), round(cb[3] / GH, 3)]
    return {"tipo": "pip", "t0": round(previo, 2), "t1": round(sig, 2), "caja": caja, "fuente": "corte_parcial", "cortes": [x["t"] for x in ch],
            "relleno": round(fill, 2), "textura": round(tex, 1)}


def _pips(info, dur):
    """Rachas de cortes consecutivos donde una region CON textura (ni plana ni a todo lo ancho / alto) queda igual: PIP. -> (elementos, indices
    de los cortes que explican). Aparte de la cadena split / insert: un fondo oscuro igual en dos planos no la confunde."""
    cand = []
    for i, x in enumerate(info):
        cb = x.get("tex_caja")
        if cb is None or not (0.04 <= x["tex_big"] <= PIP_MAX) or cb[2] - cb[0] >= ES_SPLIT_ANCHO or cb[3] - cb[1] >= ES_SPLIT_ANCHO:
            continue
        cand.append(i)
    runs = []
    for i in cand:
        if runs and i == runs[-1][-1] + 1 and _iou_f(info[i]["tex_caja"], info[runs[-1][-1]]["tex_caja"]) >= 0.5:
            runs[-1].append(i)
        else:
            runs.append([i])
    els, usados = [], set()
    for run in runs:
        previo = info[run[0] - 1]["t"] if run[0] > 0 else 0.0
        sig = info[run[-1] + 1]["t"] if run[-1] + 1 < len(info) else dur
        e = _pip([info[i] for i in run], previo, sig)
        if e:
            if els and e["t0"] <= els[-1]["t1"] + 0.05 and _iou_f(e["caja"], els[-1]["caja"]) >= 0.5:      # el mismo PIP en rachas contiguas
                els[-1]["t1"] = max(els[-1]["t1"], e["t1"])
                els[-1]["cortes"] += e["cortes"]
                els[-1]["caja"] = [min(a, b) if q < 2 else max(a, b) for q, (a, b) in enumerate(zip(els[-1]["caja"], e["caja"]))]
            else:
                els.append(e)
            usados.update(run)
    return els, usados


def elementos_por_cortes(info, dur):
    """De la composicion de cada corte (lista ordenada por t) -> (elementos insert/pip, composiciones split)."""
    pips, usados = _pips(info, dur)
    els, splits = list(pips), []
    info = [x for k, x in enumerate(info) if k not in usados]
    i = 0
    while i < len(info):
        c = info[i]
        if not (c["ig_big"] >= PARCIAL_IG and c["ch_big"] >= PARCIAL_CH):
            i += 1
            continue
        j = i
        while j + 1 < len(info):
            d = info[j + 1]
            if (d["ig_big"] >= PARCIAL_IG and d["ch_big"] >= PARCIAL_CH and d["t"] - info[j]["t"] <= 60
                    and (_iou_f(d["ch_caja"], info[j]["ch_caja"]) >= 0.4 or _iou_f(d["ig_caja"], info[j]["ig_caja"]) >= 0.4)):
                j += 1
            else:
                break
        ch = info[i:j + 1]
        ig_med = float(np.median([x["ig_big"] for x in ch]))
        if ig_med <= PIP_MAX:           # lo que queda es poco y no es un PIP (lo vio `_pips`): no es un insert ni un split
            i = j + 1
            continue
        # cada corte es un cambio de franja (split) o de recuadro (insert): una secuencia de splits puede llevar un insert encima
        tipos = [_tipo_corte_parcial(x) for x in ch]
        k = 0
        while k < len(ch):
            m = k
            while m + 1 < len(ch) and tipos[m + 1] == tipos[k]:
                m += 1
            sub = ch[k:m + 1]
            previo = info[i + k - 1]["t"] if i + k > 0 else 0.0
            sig = info[i + m + 1]["t"] if i + m + 1 < len(info) else dur
            cb = [float(np.median([x["ch_caja"][q] for x in sub])) for q in range(4)]
            if tipos[k] == "split":
                ig = [float(np.median([x["ig_caja"][q] for x in sub])) for q in range(4)] if all(x["ig_caja"] for x in sub) else None
                h_ = cb[2] - cb[0] >= ES_SPLIT_ANCHO and cb[3] - cb[1] < ES_SPLIT_ANCHO
                if h_ or (cb[3] - cb[1] >= ES_SPLIT_ANCHO and cb[2] - cb[0] < ES_SPLIT_ANCHO):
                    ori = "h" if h_ else "v"
                else:
                    ori = "h" if (cb[2] - cb[0]) >= (cb[3] - cb[1]) else "v"
                est = None
                if ig:        # la costura es el borde de la region que QUEDA (a-roll), mas fino que el borde de la que cambia
                    if ori == "h":
                        est = ig[3] if ig[1] <= 0.02 else (ig[1] if ig[3] >= 0.98 else None)
                    else:
                        est = ig[2] if ig[0] <= 0.02 else (ig[0] if ig[2] >= 0.98 else None)
                if est is None:
                    est = (cb[1] if ori == "h" else cb[0])
                splits.append({"t0": round(previo, 2), "t1": round(sig, 2), "caja_cambia": [round(v, 3) for v in cb], "cortes": [x["t"] for x in sub],
                               "orientacion": ori, "costura": round(float(est), 3), "fuente": "corte_parcial"})
            else:
                # estados entre cortes: elemento = contenido de la region que dista de la BASE (lo que habia antes del 1er corte)
                reg = sub[0]["_ch_mask"].reshape(-1)
                base = (sub[0]["_a"][0][reg], sub[0]["_a"][1][reg])
                for q, x in enumerate(sub):
                    dm = np.abs(x["_b"][0][reg] - base[0]).mean() + np.abs(x["_b"][1][reg] - base[1]).mean()
                    da = np.abs(x["_a"][0][reg] - base[0]).mean() + np.abs(x["_a"][1][reg] - base[1]).mean()
                    # elemento = lejos de la base Y no mucho mas cerca de ella que el estado anterior (si no, es la SALIDA)
                    fin = sub[q + 1]["t"] if q + 1 < len(sub) else sig
                    if dm >= DIST_BASE and dm >= 0.6 * da and fin - x["t"] >= INSERT_MIN_S:
                        els.append({"tipo": "insert", "t0": x["t"], "t1": round(fin, 2), "caja": [round(v, 3) for v in cb],
                                    "fuente": "corte_parcial", "dist_base": round(float(dm), 1),
                                    "encadenado": bool(q > 0 and els and els[-1].get("t1") == x["t"] and els[-1]["tipo"] == "insert")})
            k = m + 1
        i = j + 1
    # splits contiguos o solapados (la secuencia interrumpida por un insert) = UN split
    splits.sort(key=lambda s: s["t0"])
    fus = []
    for s in splits:
        if fus and s["orientacion"] == fus[-1]["orientacion"] and s["t0"] <= fus[-1]["t1"] + 0.05 and abs(s["costura"] - fus[-1]["costura"]) <= 0.06:
            fus[-1]["t1"] = max(fus[-1]["t1"], s["t1"])
            fus[-1]["cortes"] += s["cortes"]
        else:
            fus.append(s)
    return els, fus


def unir_cortes(*listas, tol=0.35):
    """Une listas de tiempos de corte; los que distan <= tol son el mismo (queda el ULTIMO: ya asentado)."""
    ts = sorted(t for l in listas for t in l)
    out = []
    for t in ts:
        if out and t - out[-1] <= tol:
            out[-1] = t
        else:
            out.append(t)
    return out


def refinar_costura(u8, fps, t0, t1, ori, est):
    """Costura de un split al pixel: el pico de energia de borde (|fila[r+1]-fila[r]|, mediana en el tiempo) cerca de la estimacion de
    bloques. Una costura es un borde de lado a lado que no se mueve aunque cambie el contenido. -> fraccion o la estimacion."""
    i0, i1 = int(t0 * fps), min(int(t1 * fps), len(u8))
    if i1 - i0 < 3 or est is None:
        return est
    idx = np.linspace(i0, i1 - 1, min(24, i1 - i0)).astype(int)
    X = u8[idx].astype(np.float32)
    if ori == "h":
        g = np.abs(X[:, 1:, :] - X[:, :-1, :]).mean(2)          # (k, H-1)
        n = H
    else:
        g = np.abs(X[:, :, 1:] - X[:, :, :-1]).mean(1)          # (k, W-1)
        n = W
    prof = np.median(g, 0)
    a, b = max(int((est - 0.06) * n), 1), min(int((est + 0.06) * n), n - 2)
    if b - a < 3:
        return est
    seg = prof[a:b]
    r = int(np.argmax(seg)) + a
    ref = float(np.median(prof[max(a - 12, 0):min(b + 12, len(prof))]))
    if seg.max() < 1.8 * max(ref, 1.0):
        return est
    return round((r + 1) / n, 3)


SEAM_RATIO, SEAM_ABS = 2.5, 8.0       # una costura: pico de borde >= 2,5x lo de alrededor y >= 8 niveles de media a lo largo del cuadro
SEAM_POS_TOL = 0.015                  # la costura cae en el MISMO sitio (fraccion) en los planos de una racha
SEAM_CAMBIA = 12.0                    # entre planos de la racha el contenido cambia al menos esto (si no, es una linea del propio fondo)


def _pico_costura(u8, fps, t0, t1):
    """Por eje, el pico de energia de borde de lado a lado del plano [t0, t1] (mediana en el tiempo). -> {'h': (pos, fuerza), 'v': (...)}"""
    i0, i1 = int(t0 * fps) + 2, int(t1 * fps) - 2
    if i1 - i0 < 3:
        return {}
    idx = np.linspace(i0, i1, min(16, i1 - i0 + 1)).astype(int)
    X = u8[idx].astype(np.float32)
    out = {}
    for eje, g, n in (("h", np.abs(X[:, 1:, :] - X[:, :-1, :]), H), ("v", np.abs(X[:, :, 1:] - X[:, :, :-1]), W)):
        prof = np.median(g.mean(2 if eje == "h" else 1), 0)                      # (n-1,)
        r = int(np.argmax(prof[3:-3])) + 3
        vec = np.concatenate([prof[max(r - 18, 0):max(r - 2, 0)], prof[r + 3:r + 19]])
        if len(vec) < 8 or prof[r] < SEAM_ABS or prof[r] < SEAM_RATIO * (float(np.median(vec)) + 1e-6):
            continue
        # el borde tiene que cruzar TODO el cuadro: el tercio mas flojo conserva buena parte de la fuerza
        fila = g[:, r, :] if eje == "h" else g[:, :, r]                           # (k, ancho)
        tercios = np.array_split(np.median(fila, 0), 3)
        if min(float(t.mean()) for t in tercios) < 0.4 * float(prof[r]):
            continue
        out[eje] = ((r + 1) / n, float(prof[r]))
    return out


def costuras_persistentes(u8, fps, cuts, dur, cubiertos):
    """Split SIN a-roll (cambian las dos mitades en cada corte: no queda region igual): la costura es un borde de lado a lado que cae en el
    mismo sitio en planos consecutivos aunque el contenido cambie. `cubiertos` = intervalos ya explicados como split (no se repiten).
    -> composiciones como las de `elementos_por_cortes` con `fuente='costura_persistente'`."""
    lim = [0.0] + list(cuts) + [dur]
    planos = []
    for a, b in zip(lim[:-1], lim[1:]):
        if b - a < 0.6 or any(min(b, c1) - max(a, c0) >= 0.5 * (b - a) for c0, c1 in cubiertos):
            planos.append(None)
        else:
            planos.append((a, b, _pico_costura(u8, fps, a, b)))
    out = []
    for eje in ("h", "v"):
        k = 0
        while k < len(planos):
            if planos[k] is None or eje not in planos[k][2]:
                k += 1
                continue
            m = k
            while m + 1 < len(planos) and planos[m + 1] is not None and eje in planos[m + 1][2] \
                    and abs(planos[m + 1][2][eje][0] - planos[k][2][eje][0]) <= SEAM_POS_TOL:
                m += 1
            if m > k:
                cambia = 0
                for q in range(k, m):
                    a0, a1 = planos[q][0], planos[q][1]
                    b0, b1 = planos[q + 1][0], planos[q + 1][1]
                    xa, xb = u8[max(int(a1 * fps) - 4, 0):int(a1 * fps) - 1], u8[int(b0 * fps) + 1:int(b0 * fps) + 4]
                    if len(xa) and len(xb) and float(np.abs(xa.astype(np.float32).mean(0) - xb.astype(np.float32).mean(0)).mean()) >= SEAM_CAMBIA:
                        cambia += 1
                if cambia >= max(1, (m - k) // 2):
                    pos = float(np.median([planos[q][2][eje][0] for q in range(k, m + 1)]))
                    out.append({"t0": round(planos[k][0], 2), "t1": round(planos[m][1], 2), "orientacion": eje, "costura": round(pos, 3),
                                "caja_cambia": [0.0, round(pos, 3), 1.0, 1.0] if eje == "h" else [round(pos, 3), 0.0, 1.0, 1.0],
                                "cortes": [round(planos[q][0], 2) for q in range(k + 1, m + 1)], "fuente": "costura_persistente", "sin_aroll": True})
            k = m + 1
    return sorted(out, key=lambda s: s["t0"])


# ---------------------------------------------------------------------------------------------------------------
# elementos SIN corte (cartel, sello, flecha, forma): el PLATEAU de una region contra su entorno en el tiempo
NMIN_OV = 5             # bloques minimos de la semilla (~0,9 % del cuadro; un cartel chico de 70x52 px a 360x640 son ~9 y media flecha ~5)
FANT_S = 0.3            # un grupo a <= esto de un corte es su «fantasma»
CALM_M, CALM_S = 4.0, 5.0       # un bloque esta QUIETO si el rango de su media / contraste en la ventana es <= esto
W_CALM_S = 0.23         # ventana (s) de ese rango
TAU_R = 4.0             # rango maximo (niveles) de la serie media de una REGION para llamarla estable
L_PLAT_S = 0.3          # un plateau (cartel ya asentado) dura al menos esto, sin contar la rampa (un fundido de 1,6 s deja ~0,4 s a pleno)
L_PLAT_MOV_S = 0.5      # sobre fondo en movimiento, que ademas no se quede quieto por casualidad
L_CTX_S = 0.25          # tramo estable previo / posterior minimo para tomarlo como nivel de fondo
RAMPA_MAX_S = 2.0       # el hueco entre el fondo estable y el plateau (el fundido) no pasa de esto
STEP_PAR = 24.0         # distancia (|dmedia| + |dcontraste|) minima entre el plateau y el fondo
VUELVE = 0.4            # fondo de antes y fondo de despues distan <= VUELVE x la distancia al plateau (un cartel VUELVE al mismo fondo)
FILL_MIN = 0.4          # bloques del cambio / area de su caja (un recuadro llena; una flecha ~0,5)
MAX_REQ_OCR = 40        # candidatos de overlay que piden texto y se leen con OCR (el resto se descarta por cupo)
AREA_CHICA = 12         # bloques: por debajo, el elemento solo se acepta con texto leido por el OCR en su caja
FILL_SOLIDO_Q = 0.9     # idem sobre fondo quieto
FILL_SOLIDO = 0.85      # un recuadro macizo: sobre fondo en movimiento se acepta sin texto (una region plana irregular de la escena no llena asi)
RING_MOV = 0.5          # fraccion del anillo de bloques en movimiento que prueba «el fondo se mueve y el cartel no»
MAX_OV_S = 8.0          # un cartel / forma sin corte propio dura a lo sumo esto (si no, es el plano)
DUR_MIN_EL = 0.4        # un elemento dura al menos esto
AMIN_ISL = 8            # bloques minimos de una isla quieta


def calma_bloques(M, S, fps):
    """-> (calm[n,GH,GW] bool, en[n,GH,GW] energia = rango de media + de contraste en la ventana). Un bloque esta quieto si ambos rangos
    son bajos; con camara en mano o un 3D que gira casi ningun bloque lo esta, y un cartel puesto encima SI."""
    w = max(5, int(round(W_CALM_S * fps)) | 1)
    rm = ndi.maximum_filter1d(M, w, axis=0, mode="nearest") - ndi.minimum_filter1d(M, w, axis=0, mode="nearest")
    rs = ndi.maximum_filter1d(S, w, axis=0, mode="nearest") - ndi.minimum_filter1d(S, w, axis=0, mode="nearest")
    return ((rm <= CALM_M) & (rs <= CALM_S)).reshape(-1, GH, GW), (rm + rs).reshape(-1, GH, GW).astype(np.float32)


def islas_quietas(calm, fps, bandas):
    """Regiones compactas que SE CALMAN (estaban en movimiento 0,5 s antes y ahora quietas) con el entorno en movimiento: el cartel que
    aparece sobre un fondo que se mueve. Mirar solo lo recien calmado separa el cartel de una region plana de la escena que esta quieta desde
    siempre y puede tocarlo. Semillas de overlay; se muestrea 1 de cada DEC_ISLAS cuadros. -> eventos (seguir) con su caja."""
    n = len(calm)
    dec = DEC_ISLAS
    d = max(int(0.5 * fps), 3)
    grupos = []
    est = ndi.generate_binary_structure(2, 1)
    for i in range(0, n, dec):
        if i < d:
            grupos.append([])
            continue
        c = calm[i]
        libre = np.ones((GH, GW), bool)
        bd = _banda_en(bandas, i / fps - 0.1, i / fps + 0.1)
        if bd:
            libre[bd[0]:bd[1], :] = False
        mov = (~c) & libre
        nuevo = c & ~calm[i - d] & libre
        if mov.sum() < 0.25 * libre.sum() or nuevo.sum() < AMIN_ISL:
            grupos.append([])
            continue
        lab, k = ndi.label(nuevo, structure=est)
        gs = []
        for j, sl in enumerate(ndi.find_objects(lab), 1):
            nb = int((lab[sl] == j).sum())
            if nb < AMIN_ISL or nb > 0.33 * GH * GW:
                continue
            r0, r1, c0, c1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
            if nb / ((r1 - r0) * (c1 - c0)) < 0.5:
                continue
            full = lab == j
            anillo = ndi.binary_dilation(full, est, iterations=2) & ~full & libre
            if anillo.sum() < 6 or mov[anillo].mean() < 0.4:
                continue
            gs.append((nb, (c0, c1, r0, r1)))
        grupos.append(gs)
    return seguir(grupos, fps / dec, hueco=2, iou_min=0.5)


def _corridas(xm, xs, w, tau, quieta):
    """Tramos [a, b) donde las series xm / xs de la region quedan dentro de +-tau en toda ventana de w cuadros Y la region esta QUIETA
    (casi todos sus bloques lo estan: una media estable por casualidad, con movimiento adentro, no es un plateau)."""
    n = len(xm)
    if n < w:
        return []
    rm = ndi.maximum_filter1d(xm, w, mode="nearest") - ndi.minimum_filter1d(xm, w, mode="nearest")
    rs = ndi.maximum_filter1d(xs, w, mode="nearest") - ndi.minimum_filter1d(xs, w, mode="nearest")
    ok = (rm <= tau) & (rs <= tau) & quieta
    lab, k = ndi.label(ok)
    h = w // 2
    out = []
    for j in range(1, k + 1):
        idx = np.where(lab == j)[0]
        out.append((max(int(idx[0]) - h, 0), min(int(idx[-1]) + h + 1, n)))
    return out


def _dist(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


def _anillo(box, banda=None):
    r0, r1, c0, c1 = box
    m = np.zeros((GH, GW), bool)
    m[r0:r1, c0:c1] = True
    a = ndi.binary_dilation(m, ndi.generate_binary_structure(2, 1), iterations=2) & ~m
    if banda:
        a[banda[0]:banda[1], :] = False
    return a


def _t0_energia(en, a, fps):
    """Principio de la rampa de entrada sobre fondo en movimiento: yendo hacia atras desde que la region se calma, mientras su energia
    este por debajo de la del fondo (el fundido la va apagando)."""
    ref = float(np.percentile(en[max(0, a - int(2.5 * fps)):max(a, 1)], 90)) if a > 1 else 0.0
    k = a
    while k > 0 and en[k - 1] < 0.85 * ref:
        k -= 1
    return k


def _t1_energia(en, b, fps):
    n = len(en)
    ref = float(np.percentile(en[min(b, n - 1):min(n, b + int(2.5 * fps))], 90)) if b < n - 1 else 0.0
    k = b
    while k < n and en[k] < 0.85 * ref:
        k += 1
    return k


def _crecer(d, box):
    """Region de bloques CONECTADA a la caja semilla cuya diferencia (plateau - fondo) es >= 40 % de la de adentro: la caja real del
    cartel aunque la semilla se haya quedado corta. -> (caja, relleno, mascara) o None."""
    r0, r1, c0, c1 = box
    dentro = d[r0:r1, c0:c1]
    alto = dentro[dentro >= np.median(dentro)]
    ref = float(np.median(alto)) if alto.size else 0.0
    m = d >= max(8.0, 0.4 * ref)
    lab, _ = ndi.label(m)
    ids = np.unique(lab[r0:r1, c0:c1][m[r0:r1, c0:c1]])
    ids = ids[ids > 0]
    if not len(ids):
        return None
    g = np.isin(lab, ids)
    rr, cc = np.where(g.any(1))[0], np.where(g.any(0))[0]
    nb = (int(rr[0]), int(rr[-1]) + 1, int(cc[0]), int(cc[-1]) + 1)
    return nb, float(g.sum()) / ((nb[1] - nb[0]) * (nb[3] - nb[2])), g


def _cerrado(M3, S3, ia, a, b, ref, box, banda):
    """Sobre fondo quieto: el cambio plateau - fondo queda DENTRO de la caja (grande adentro, casi nulo en el anillo). Un cartel lo cumple;
    una persona que se mueve, un b-roll que cambia o una luz que se enciende cambian tambien lo de alrededor. -> dict o None."""
    d = (np.abs(np.median(M3[ia + a:ia + b], 0) - np.median(M3[ia + ref[0]:ia + ref[1]], 0))
         + np.abs(np.median(S3[ia + a:ia + b], 0) - np.median(S3[ia + ref[0]:ia + ref[1]], 0)))
    cr = _crecer(d, box)
    if cr is None:
        return None
    nb, fill, g = cr
    anillo = ndi.binary_dilation(g, ndi.generate_binary_structure(2, 1), iterations=2) & ~g
    if banda:
        anillo[banda[0]:banda[1], :] = False
    ring_d = float(d[anillo].mean()) if anillo.sum() >= 4 else 0.0
    dentro_d = float(d[g].mean())
    area = (nb[1] - nb[0]) * (nb[3] - nb[2])
    r0, r1, c0, c1 = box
    ok = ring_d <= 0.3 * dentro_d and area <= 0.45 * GH * GW and area <= 4 * (r1 - r0) * (c1 - c0) + 4
    return {"box": nb, "fill": fill, "dentro": dentro_d, "anillo": ring_d, "cerrado": bool(ok)}


def _evaluar_caja(M3, S3, CAL, EN, ia, ib, fps, box, fill, banda):
    """Overlays que explica el plateau de la caja `box` (bloques r0,r1,c0,c1) dentro del plano [ia, ib) (cuadros)."""
    r0, r1, c0, c1 = box
    xm = M3[ia:ib, r0:r1, c0:c1].mean((1, 2))
    xs = S3[ia:ib, r0:r1, c0:c1].mean((1, 2))
    n = ib - ia
    w = max(5, int(round(W_CALM_S * fps)) | 1)
    quieta = CAL[ia:ib, r0:r1, c0:c1].mean((1, 2)) >= 0.8
    runs = _corridas(xm, xs, w, TAU_R, quieta)
    anillo = _anillo(box, banda)
    en = EN[ia:ib, r0:r1, c0:c1].mean((1, 2))
    out = []
    L_ctx, ramp = int(L_CTX_S * fps), int(RAMPA_MAX_S * fps)
    for idx, (a, b) in enumerate(runs):
        if b - a < L_PLAT_S * fps or b - a > MAX_OV_S * fps:
            continue
        P = (float(np.median(xm[a:b])), float(np.median(xs[a:b])))
        prev = next(((a0, b0) for (a0, b0) in reversed(runs[:idx]) if b0 <= a), None)
        nxt = next(((a1, b1) for (a1, b1) in runs[idx + 1:] if a1 >= b), None)
        ctx_a = ("quieto", prev) if prev and prev[1] - prev[0] >= L_ctx and a - prev[1] <= ramp else (("movil", None) if a >= int(0.4 * fps) else ("ausente", None))
        ctx_d = ("quieto", nxt) if nxt and nxt[1] - nxt[0] >= L_ctx and nxt[0] - b <= ramp else (("movil", None) if n - b >= int(0.4 * fps) else ("ausente", None))
        ring_mov = 0.0
        if anillo.sum() >= 6:
            ring_mov = float(1.0 - CAL[ia + a:ia + b][:, anillo].mean())
        ka, kd = ctx_a[0], ctx_d[0]
        if "movil" in (ka, kd) and b - a < L_PLAT_MOV_S * fps:
            continue
        L0 = (float(np.median(xm[prev[0]:prev[1]])), float(np.median(xs[prev[0]:prev[1]]))) if ka == "quieto" else None
        L1 = (float(np.median(xm[nxt[0]:nxt[1]])), float(np.median(xs[nxt[0]:nxt[1]]))) if kd == "quieto" else None
        d0 = _dist(L0, P) if L0 else None
        d1 = _dist(L1, P) if L1 else None
        kind = None
        t0f = t1f = None
        step = 0.0
        caja_f, fill_f = box, fill
        ref = prev if ka == "quieto" else (nxt if kd == "quieto" else None)
        if ref is not None:             # fondo quieto: el cambio tiene que quedar CERRADO en su caja (y la caja real sale del cambio)
            ce = _cerrado(M3, S3, ia, a, b, ref, box, banda)
            if ce is None or not ce["cerrado"]:
                continue
            caja_f, fill_f = ce["box"], ce["fill"]
            area_g = (caja_f[1] - caja_f[0]) * (caja_f[3] - caja_f[2])
            if area_g < AREA_CHICA:
                # un elemento CHICO (flecha, sello) diluye su paso en la media de la caja: se mide sobre los bloques que cambiaron, pero una
                # region tan chica tambien la produce una persona que se mueve -> solo se acepta si el OCR lee texto en ella
                d0 = max(d0, ce["dentro"]) if d0 is not None else None
                d1 = max(d1, ce["dentro"]) if d1 is not None else None
        fill = fill_f
        if ka == "quieto" and kd == "quieto":
            if d0 >= STEP_PAR and d1 >= STEP_PAR and _dist(L0, L1) <= VUELVE * min(d0, d1) and fill >= FILL_MIN:
                kind, t0f, t1f, step = "par_quieto", prev[1], nxt[0], min(d0, d1)
        elif ka == "movil" and kd == "movil":
            if ring_mov >= RING_MOV and fill >= FILL_MIN:
                kind, t0f, t1f, step = "par_movil", _t0_energia(en, a, fps), _t1_energia(en, b, fps), 99.0
        elif ka == "quieto" and kd == "ausente":
            if d0 >= STEP_PAR and fill >= FILL_MIN:
                kind, t0f, t1f, step = "solo_entrada", prev[1], b, d0
        elif ka == "ausente" and kd == "quieto":
            if d1 >= STEP_PAR and fill >= FILL_MIN:
                kind, t0f, t1f, step = "solo_salida", a, nxt[0], d1
        elif ka == "movil" and kd == "ausente":
            if ring_mov >= RING_MOV and fill >= FILL_MIN:
                kind, t0f, t1f, step = "solo_entrada_movil", _t0_energia(en, a, fps), b, 99.0
        elif ka == "ausente" and kd == "movil":
            if ring_mov >= RING_MOV and fill >= FILL_MIN:
                kind, t0f, t1f, step = "solo_salida_movil", a, _t1_energia(en, b, fps), 99.0
        if kind is None:
            continue
        t0, t1 = (ia + t0f) / fps, (ia + t1f) / fps
        if not (DUR_MIN_EL <= t1 - t0 <= MAX_OV_S + 2 * RAMPA_MAX_S):
            continue
        gr0, gr1, gc0, gc1 = caja_f
        # evidencia que pide cada caso: sobre fondo QUIETO el par (el cambio vuelve al fondo y queda cerrado en su caja) basta; sin su par, o sobre
        # fondo en MOVIMIENTO (una region plana de la propia escena se confunde con un cartel) hace falta texto leido por el OCR en la caja,
        # salvo un recuadro MACIZO con su par (quieto: relleno >= 0,9, >= 20 bloques, paso >= 40; en movimiento: relleno >= 0,85, >= 24 bloques,
        # plateau >= 1 s). Una persona que se mueve en un fondo quieto o una region plana de la escena tambien «vuelven al fondo» y son
        # irregulares (relleno < 0,75): sin texto no se aceptan (medido en R68: sin esta exigencia salian ~120 falsos en un video de 5 min)
        area_c = (gr1 - gr0) * (gc1 - gc0)
        solido = (kind == "par_quieto" and fill >= FILL_SOLIDO_Q and area_c >= 20 and step >= 40) or \
                 (kind == "par_movil" and fill >= FILL_SOLIDO and area_c >= 24 and (b - a) >= fps)
        req = not solido or area_c < AREA_CHICA
        out.append({"tipo": "overlay", "t0": round(t0, 2), "t1": round(t1, 2), "caja": [round(gc0 / GW, 3), round(gr0 / GH, 3), round(gc1 / GW, 3), round(gr1 / GH, 3)],
                    "fuente": kind, "paso": round(step, 1), "relleno": round(fill, 2), "anillo_en_movimiento": round(ring_mov, 2), "requiere_texto": bool(req),
                    "plateau": [round((ia + a) / fps, 2), round((ia + b) / fps, 2)], "_box": caja_f})
    # el fondo de antes / despues de un cartel tambien es un tramo estable y distinto de su vecino: no es otro overlay
    pares = [o for o in out if o["fuente"] in ("par_quieto", "par_movil")]
    return [o for o in out if o["fuente"] in ("par_quieto", "par_movil") or not any(
        (o["plateau"][1] <= p["plateau"][0] and p["plateau"][0] - o["plateau"][1] <= RAMPA_MAX_S + 0.1)
        or (o["plateau"][0] >= p["plateau"][1] and o["plateau"][0] - p["plateau"][1] <= RAMPA_MAX_S + 0.1) for p in pares)]


def overlays_sin_corte(E, M, S, fps, cuts, bandas, CAL=None, islas=None):
    """Overlays (cartel, sello, flecha, forma) sin corte propio. Semillas = eventos de escalon (escala corta y larga) e islas quietas; cada
    semilla se evalua con el plateau de su caja dentro de SU plano. -> (overlays, candidatos)."""
    n = len(M)
    dur = n / fps
    M3, S3 = M.reshape(n, GH, GW), S.reshape(n, GH, GW)
    if CAL is None:
        CAL = calma_bloques(M, S, fps)
    calm, EN = CAL
    lim = [0.0] + list(cuts) + [dur]
    semillas = []
    for e in E:
        if e["corte"] or es_subtitulo(e, bandas) or e["nmax"] < NMIN_OV:
            continue
        if any(abs(e["t_pico"] - c) <= FANT_S for c in cuts):
            continue
        c0, c1, r0, r1 = e["caja"]
        if (c1 - c0) * (r1 - r0) > 0.45 * GH * GW or c1 - c0 < 2 or r1 - r0 < 2:
            continue
        semillas.append({"box": (r0, r1, c0, c1), "t": e["t_pico"], "fill": e["nmax"] / ((c1 - c0) * (r1 - r0)), "origen": "escalon"})
    for e in islas if islas is not None else islas_quietas(calm, fps, bandas):
        c0, c1, r0, r1 = e["caja"]
        if c1 - c0 < 2 or r1 - r0 < 2:
            continue
        semillas.append({"box": (r0, r1, c0, c1), "t": e["t"], "fill": e["nmax"] / ((c1 - c0) * (r1 - r0)), "origen": "isla"})
    # semillas repetidas (misma caja en el mismo plano) se evaluan una vez
    vistos, unicas = [], []
    for s in sorted(semillas, key=lambda s: -s["fill"]):
        k = max(i for i in range(len(lim) - 1) if lim[i] <= s["t"] + 1e-6) if s["t"] < dur else len(lim) - 2
        s["plano"] = k
        r0, r1, c0, c1 = s["box"]
        if any(v[0] == k and _iou((c0, c1, r0, r1), v[1]) >= 0.5 for v in vistos):
            continue
        vistos.append((k, (c0, c1, r0, r1)))
        unicas.append(s)
    cand = []
    for s in unicas:
        k = s["plano"]
        ia, ib = int(lim[k] * fps) + 2, int(lim[k + 1] * fps) - 2
        if ib - ia < int(1.0 * fps):
            continue
        banda = _banda_en(bandas, lim[k], lim[k + 1])
        cand += _evaluar_caja(M3, S3, calm, EN, ia, ib, fps, s["box"], s["fill"], banda)
    # un mismo overlay lo explican varias semillas: queda el de mejor evidencia (par > solo) y mayor paso
    prio = {"par_quieto": 0, "par_movil": 1, "solo_entrada": 2, "solo_salida": 2, "solo_entrada_movil": 3, "solo_salida_movil": 3}
    cand.sort(key=lambda c: (prio[c["fuente"]], -c["paso"]))
    out = []
    for c in cand:
        r0, r1 = c["_box"][0], c["_box"][1]
        if c["_box"][3] - c["_box"][2] >= 0.95 * GW:         # de lado a lado: es una mitad del cuadro (split / plano), no un cartel
            continue
        bd = _banda_en(bandas, c["t0"], c["t1"])
        if bd and max(0, min(r1, bd[1]) - max(r0, bd[0])) >= 0.6 * (r1 - r0):       # la caja crecida cae en la banda del subtitulo: es el subtitulo
            continue
        cb = (c["_box"][2], c["_box"][3], c["_box"][0], c["_box"][1])
        if any(min(c["t1"], o["t1"]) - max(c["t0"], o["t0"]) >= 0.5 * min(c["t1"] - c["t0"], o["t1"] - o["t0"])
               and _iou(cb, (o["_box"][2], o["_box"][3], o["_box"][0], o["_box"][1])) >= 0.4 for o in out):
            continue
        out.append(c)
    for o in out:
        o["_caja_b"] = o.pop("_box")
    return sorted(out, key=lambda o: o["t0"]), cand


# ---------------------------------------------------------------------------------------------------------------
def _es_del_subtitulo(b, sub, bandas=None):
    """Una lectura de OCR es del subtitulo si tiene su letra y esta en su altura (la general o la de su tramo)."""
    if not sub.get("hay"):
        return False
    yc = (b["y0"] + b["y1"]) / 2
    if abs(b["h"] - sub["h_letra"]) / sub["h_letra"] > tev.H_TOL or abs((b["x0"] + b["x1"]) / 2 - 0.5) > tev.CENTRO_TOL:
        return False
    if bandas is not None:
        # con las bandas POR TRAMO ya calculadas manda la banda: un cartel que es el unico texto del video (el mismo texto muchas veces) no
        # genera banda y no es subtitulo, aunque la altura general lo parezca
        return any(bd["t0"] - 0.05 <= b["t"] <= bd["t1"] + 0.05 and bd["y0"] - 0.04 <= yc <= bd["y1"] + 0.04 for bd in bandas)
    return abs(yc - sub["y_centro"]) <= 0.12


def difflib_ratio(a, b):
    import difflib
    return difflib.SequenceMatcher(None, tev.norm(a), tev.norm(b)).ratio()


def tiempos_dirigidos(E, cuts, dur, fps, bandas, ya, tope=40):
    """Cuadros de OCR que la muestra uniforme no cubre: el FINAL de cada plano y el instante ASENTADO despues de cada cambio compacto
    (un titulo que aparece a los 2 s de un plano largo no estaba en el cuadro de +0,35 s). Solo fuera de la banda del subtitulo."""
    ts = []
    ini = [0.0] + list(cuts)
    fin = list(cuts) + [dur]
    for a, b in zip(ini, fin):
        if b - a >= 1.2:
            ts.append((10.0, round(b - 0.2, 2)))
    for e in E:
        if e["corte"] or es_subtitulo(e, bandas) or e["nmax"] < 8:
            continue
        c0, c1, r0, r1 = e["caja"]
        if (c1 - c0) * (r1 - r0) > 0.6 * GH * GW or e["t_fin"] - e["t_ini"] > 3.0:
            continue
        t = e["t_fin"] + 0.2
        k = max(i for i in range(len(ini)) if ini[i] <= e["t_fin"] + 1e-6)
        ts.append((float(e["nmax"]), round(min(t, fin[k] - 0.1), 2)))
    ts.sort(key=lambda x: -x[0])
    out = []
    for _, t in ts:
        if t < 0 or t >= dur - 0.02:
            continue
        if any(abs(t - u) < 0.8 for u in ya) or any(abs(t - u) < 0.8 for u in out):
            continue
        out.append(t)
        if len(out) >= tope:
            break
    return sorted(out)


def textos_en_elementos(video, res, cache=None, extra_ts=()):
    """OCR de 1-2 cuadros por elemento + los cuadros DIRIGIDOS (`extra_ts`). Pone `textos` en cada elemento, arma `res['textos']` (toda lectura que
    no es subtitulo, con su tiempo) y descarta los overlay `solo_*` sobre fondo quieto que no leen texto (no se distinguen de un cambio de
    escena: se anota en `_descartados`). Devuelve cuantos cuadros paso por OCR."""
    els = res["elementos"]
    res["_descartados"] = []
    # cupo de OCR: los candidatos que SIN texto no valen (requiere_texto) son los mas numerosos; se leen los MAX_REQ_OCR de mejor evidencia
    req = sorted((e for e in els if e["tipo"] == "overlay" and e.get("requiere_texto")), key=lambda e: -(e.get("relleno", 0) * min(e.get("paso", 0), 100)))
    for e in req[MAX_REQ_OCR:]:
        res["_descartados"].append({"t0": e["t0"], "t1": e["t1"], "motivo": "sin cupo de OCR (pide texto y hay mas de %d candidatos)" % MAX_REQ_OCR, "fuente": e.get("fuente")})
    fuera = {id(e) for e in req[MAX_REQ_OCR:]}
    els = [e for e in els if id(e) not in fuera]
    res["elementos"] = els
    todos = []
    for e in els:
        d = e["t1"] - e["t0"]
        if e["tipo"] == "overlay" and e.get("plateau"):        # el cartel esta a pleno en su plateau: se lee ahi, no en la rampa
            p0, p1 = e["plateau"]
            fr = [p0 + 0.5 * (p1 - p0)] + ([p0 + 0.85 * (p1 - p0)] if p1 - p0 >= 1.5 else [])
            e["_ts"] = [round(min(max(f, e["t0"]), e["t1"] - 0.05), 2) for f in fr]
        else:
            fr = [0.35, 0.75] if d >= 0.9 else [0.5]
            e["_ts"] = [round(min(e["t0"] + max(0.25, f * d), e["t1"] - 0.05), 2) for f in fr]
        todos += e["_ts"]
    todos += list(extra_ts)
    todos = sorted(set(todos))
    cp = Path(cache) if cache else None
    if cp and cp.exists() and json.loads(cp.read_text(encoding="utf8")).get("ts") == todos:
        cj = json.loads(cp.read_text(encoding="utf8"))
        lineas = cj["lineas"]
        res["_seg_ocr_elementos"] = cj.get("seg", 0.0)
    else:
        t0 = time.time()
        lineas = ocr_cuadros(iter_cuadros(video, todos)) if todos else []
        res["_seg_ocr_elementos"] = round(time.time() - t0, 2)
        if cp:
            cp.parent.mkdir(parents=True, exist_ok=True)
            cp.write_text(json.dumps({"ts": todos, "lineas": lineas, "seg": res["_seg_ocr_elementos"]}, ensure_ascii=False), encoding="utf8")
    sub = res.get("subtitulo") or {}
    bandas = res.get("bandas_subtitulo") or []
    bl = [b for b in tev.a_bloques(lineas) if tev.texto_valido(b["txt"]) and not _es_del_subtitulo(b, sub, bandas)]
    res["_lineas_ocr_dirigido"] = lineas
    res["textos_dirigidos"] = [{"texto": b["txt"], "t": b["t"], "caja": [round(b["x0"], 3), round(b["y0"], 3), round(b["x1"], 3), round(b["y1"], 3)],
                                "h": round(b["h"], 4), "contraste": round(b["con"], 1)} for b in bl]
    vivos = []
    for e in els:
        cx = e["caja"]
        tx = []
        for b in bl:
            if not (e["t0"] - 0.05 <= b["t"] <= e["t1"] + 0.05):
                continue
            xc, yc = (b["x0"] + b["x1"]) / 2, (b["y0"] + b["y1"]) / 2
            if cx and not (cx[0] - 0.03 <= xc <= cx[2] + 0.03 and cx[1] - 0.03 <= yc <= cx[3] + 0.03):
                continue
            if not any(difflib_ratio(b["txt"], u["texto"]) >= 0.7 for u in tx):
                tx.append({"t": b["t"], "texto": b["txt"], "caja": [round(b["x0"], 3), round(b["y0"], 3), round(b["x1"], 3), round(b["y1"], 3)],
                           "contraste": round(b["con"], 1), "h": round(b["h"], 4)})
        e["textos"] = tx
        if e["tipo"] == "overlay" and e.get("requiere_texto") and not tx:
            res["_descartados"].append({"t0": e["t0"], "t1": e["t1"], "motivo": "overlay que pide texto y no lee ninguno en su caja", "fuente": e.get("fuente")})
            continue
        vivos.append(e)
    # texto DENTRO de un insert que entra y sale con el (+-0,3 s) es texto DEL insert (atributo), no un overlay aparte (convencion de la verdad:
    # las pastillas «Celulas Danadas / Reparadas» de jj6 van con su insert)
    ins = [e for e in vivos if e["tipo"] == "insert"]
    final = []
    for e in vivos:
        if e["tipo"] == "overlay":
            dueno = next((i for i in ins if abs(e["t0"] - i["t0"]) <= 0.3 and abs(e["t1"] - i["t1"]) <= 0.3), None)
            if dueno is not None:
                dueno.setdefault("textos_del_insert", []).extend(e.get("textos", []))
                res["_descartados"].append({"t0": e["t0"], "t1": e["t1"], "motivo": "texto del insert (entra y sale con el)", "fuente": e.get("fuente")})
                continue
        final.append(e)
    res["elementos"] = final
    return len(todos)


def tiempos_ocr_planos(cortes, dur, k_extra):
    """Cuadros a leer con OCR: UNO por plano (0,35 s despues de su inicio, o a la mitad si es mas corto) + k_extra repartidos."""
    ini = [0.0] + list(cortes)
    fin = list(cortes) + [dur]
    ts = [round(a + min(0.35, 0.5 * (b - a)), 2) for a, b in zip(ini, fin)]
    ts += [round(dur * (k + 0.5) / k_extra, 2) for k in range(k_extra)]
    return sorted(set(ts))


def analizar(video, ocr=True, cache_ocr=None, cache_el=None):
    """PASADA 1 + OCR de pocos cuadros. -> dict con cortes, subtitulo, bandas por tramo, elementos, composiciones parciales, tiempos."""
    T = {}
    t = time.time()
    fps, u8 = decodificar(video)
    dur = len(u8) / fps
    T["decodificar_s"] = round(time.time() - t, 2)
    t = time.time()
    prof = perfil_desde(u8, fps)
    r = tv.detectar(None, tv.NORMAL, prof)
    del prof                    # los cuadros 160x90 (130 MB en un video de 5 min) no se vuelven a usar: la maquina se comparte y la RAM libre es poca
    M, S = caracteristicas_bloque(u8)
    CAL = calma_bloques(M, S, fps)
    F, sm, ss = mapa_escalones(M, S, fps, CAL[0])
    E = seguir(grupos_por_cuadro(F), fps)
    cuts = unir_cortes(r["cortes"], [e["t"] for e in E if e["corte"]])
    T["pasada1_s"] = round(time.time() - t, 2)
    res = {"fps": fps, "dur_s": round(dur, 2), "cortes": cuts, "transiciones": r["transiciones"], "_n_cuadros": len(u8)}
    sub, bandas, lineas = {"hay": False, "y_centro": None, "altura_fija": None}, [], []
    if ocr:
        t = time.time()
        ts = tiempos_ocr_planos(cuts, dur, min(24, max(10, int(dur / 10))))
        cp = Path(cache_ocr) if cache_ocr else None
        if cp and cp.exists() and json.loads(cp.read_text(encoding="utf8")).get("ts") == ts:
            cj = json.loads(cp.read_text(encoding="utf8"))
            lineas = cj["lineas"]
            T["ocr_subtitulo_s"] = cj.get("seg", 0.0)       # tiempo MEDIDO cuando se hizo el OCR (el cache no lo paga)
            T["leer_cuadros_s"] = cj.get("seg_leer", 0.0)
            res["_ocr_de_cache"] = True
            res["_ocr_cuadros"] = len(ts)
        else:
            cu = leer_cuadros(video, ts)
            T["leer_cuadros_s"] = round(time.time() - t, 2)
            t = time.time()
            lineas = ocr_cuadros(cu)
            T["ocr_subtitulo_s"] = round(time.time() - t, 2)
            res["_ocr_cuadros"] = len(cu)
            if cp:
                cp.parent.mkdir(parents=True, exist_ok=True)
                cp.write_text(json.dumps({"ts": ts, "lineas": lineas, "seg": T["ocr_subtitulo_s"], "seg_leer": T["leer_cuadros_s"]},
                                         ensure_ascii=False), encoding="utf8")
        sub = subtitulo_de(lineas)
        if sub["hay"]:
            bandas = bandas_subtitulo(lineas, cuts, dur)
    res["subtitulo"] = sub
    res["bandas_subtitulo"] = bandas
    dom = max(bandas, key=lambda b: b["n_obs"]) if bandas else None
    res["banda_subtitulo_filas"] = list(dom["filas"]) if dom else None          # compat: la del tramo con mas lecturas
    t = time.time()
    info = [x for x in (composicion_en_corte(M, S, fps, c, cuts[k - 1] if k else None, cuts[k + 1] if k + 1 < len(cuts) else None, bandas)
                        for k, c in enumerate(cuts)) if x]
    els, splits = elementos_por_cortes(info, dur)
    for s in splits:
        s["costura"] = refinar_costura(u8, fps, s["t0"], s["t1"], s["orientacion"], s["costura"])
    splits = sorted(splits + costuras_persistentes(u8, fps, cuts, dur, [(s["t0"], s["t1"]) for s in splits]), key=lambda s: s["t0"])
    ovs, cand = overlays_sin_corte(E, M, S, fps, cuts, bandas, CAL)
    T["elementos_s"] = round(time.time() - t, 2)
    res["elementos"] = sorted(els + ovs, key=lambda o: o["t0"])
    res["composiciones_parciales"] = splits
    res["textos"] = []
    if ocr:
        t = time.time()
        extra = tiempos_dirigidos(E, cuts, dur, fps, bandas, ts)
        res["_ocr_cuadros_elementos"] = textos_en_elementos(video, res, cache_el, extra)
        T["ocr_elementos_s"] = res.pop("_seg_ocr_elementos", round(time.time() - t, 2))
        res["_ocr_cuadros_dirigidos"] = len(extra)
        # TODA lectura que no es subtitulo, con su tiempo: la del OCR de planos + la del OCR dirigido
        bl = [b for b in tev.a_bloques(lineas) if tev.texto_valido(b["txt"]) and not _es_del_subtitulo(b, sub, bandas)]
        res["textos"] = sorted([{"texto": b["txt"], "t": b["t"], "caja": [round(b["x0"], 3), round(b["y0"], 3), round(b["x1"], 3), round(b["y1"], 3)],
                                 "h": round(b["h"], 4), "contraste": round(b["con"], 1)} for b in bl] + res.get("textos_dirigidos", []), key=lambda x: x["t"])
    res["_ocr_errores"] = list(ERRORES_OCR)
    del ERRORES_OCR[:]
    res["_candidatos_escalon"] = len(cand)
    res["_cand"] = cand
    res["_tiempos"] = T
    res["_lineas_ocr"] = lineas
    res["_cache"] = {"u8": u8, "M": M, "S": S, "info": info, "E": E}
    return res


# ---------------------------------------------------------------------------------------------------------------
# PASADA 2 (fina, solo donde hace falta): movimiento por plano, actividad, apertura/salida de planos y de elementos
ACT_FIJO = 0.12         # actividad entre cuadros a 10 fps (niveles de gris) por debajo de la cual el interior esta quieto
DSE_FIJO = 0.5          # diferencia principio-fin por debajo de la cual «principio ~ fin» (medido: fotos <= 0,1; video casi quieto >= 1,2)
RHO1_MAX, RHO2_MAX = 0.15, 0.20   # residuo tras UNA transformacion global RELATIVO a lo que cambia (foto con zoom: <= 0,15; video: >= 0,165)
RES_LENTO, DSE_LENTO = 1.0, 12.0  # zoom lentisimo: cambia tan poco que manda el piso de ruido -> residuo absoluto
MARGEN_REL = 0.12       # apertura/salida excluidas: fraccion del largo del plano (nunca 0,3 s fijos)
CUADROS_MIN = 3         # con menos cuadros comparables (a 100 ms) el plano es `indeterminado`
PARES_MIN = 6           # para CERTIFICAR fijo / foto hacen falta 6 muestras a 100 ms (A y B sin solape)
SPIKE_REL, SPIKE_ABS = 2.2, 2.5   # un corte seco es UN salto entre dos cuadros: >= 2,2x el mayor cambio a 2-4 cuadros de cada lado y >= 2,5 niveles mas
# apertura / salida (03-10): efecto SOLO del plano que entra / sale, que dura AP_MIN_S..AP_MAX_S y despues SE ASIENTA, relativo al plano
AP_MIN_S, AP_MAX_S = 0.15, 1.2    # duracion del efecto
AP_ASIENTA_S = 0.3                # despues del efecto, el plano queda al menos esto en su propio nivel
AP_VENT_S = 2.0                   # cuanto del plano se mira (su nivel propio = lo que queda despues de AP_MAX_S, o su ultimo AP_ASIENTA_S)
AP_NIT = 0.65                     # desenfoque: nitidez normalizada del 1er cuadro <= esto x la propia del plano
AP_BRILLO = 14.0                  # fundido: el 1er cuadro dista >= esto (niveles de gris) del brillo propio del plano
AP_RUIDO = 4.0                    # toda amplitud >= esto x la variacion propia (MAD) del plano asentado
AP_MOV = 3.0                      # zoom / deslizamiento: movimiento del efecto >= esto x el propio del plano (+1 nivel) y que frena
AP_ESC, AP_TRAS = 0.05, 0.06      # |log escala| / traslacion (fraccion del cuadro) minima del efecto (ECC 1er cuadro -> asentado)
AP_RHO = 0.5                      # la transformacion explica el cambio: residuo tras alinear / diferencia <= esto
AP_OTRO = 0.10                    # el OTRO plano con un efecto pegado al limite de >= esto (hasta AP_MAX_S) -> transicion
AP_SIGMAS = (0.6, 0.9, 1.2, 1.6, 2.0, 2.5, 3.0, 4.0)   # radios (px a 180x320) con que se busca el desenfoque equivalente del 1er cuadro
AP_SIGMA = 0.0                    # desenfoque de EDICION: radio equivalente minimo (solo diagnostico: a 180x320 satura en 1-1,6 px)
AP_NIT_GRUESA = 0.5               # desenfoque de EDICION: nitidez a escala gruesa (cuadro a 90x160) del 1er cuadro <= esto x la propia
                                  # (medido 03-10: edicion 0,24-0,45 en sondas y R68; cuadro blando del codec / clip generado 0,59-0,72)
AP_FUNDIDO_CONTRASTE = 0.5        # fundido: el 1er cuadro conserva <= esto del contraste propio (el corte cae en un cuadro casi plano)
AP_FUNDIDO_PASO = 0.6             # fundido: ningun paso cuadro a cuadro hace mas de esto del cambio total (rampa, no un cuadro suelto)
AP_HUELLA = 18.0                  # niveles: un pixel de la caja es del elemento si difiere asi del otro plano pegado al limite


def _mascara(h, w, caja=None, afuera=False, banda=None):
    m = np.ones((h, w), bool)
    if banda:
        m[int(banda[0] / GH * h):int(banda[1] / GH * h), :] = False
    if caja:
        x0, y0, x1, y1 = caja
        c = np.zeros((h, w), bool)
        c[int(y0 * h):max(int(y1 * h), int(y0 * h) + 2), int(x0 * w):max(int(x1 * w), int(x0 * w) + 2)] = True
        m &= (~c if afuera else c)
    return m


def _ecc(A, B, mask, ini_t=(0.0, 0.0)):
    h, w = A.shape
    warp = np.eye(2, 3, dtype=np.float32)
    warp[:, 2] = ini_t
    for f in (4, 2, 1):             # de grueso a fino: un paneo de varios pixeles no converge de golpe
        a, b = cv2.resize(A, (w // f, h // f), interpolation=cv2.INTER_AREA), cv2.resize(B, (w // f, h // f), interpolation=cv2.INTER_AREA)
        m = cv2.resize(mask.astype(np.uint8), (w // f, h // f), interpolation=cv2.INTER_NEAREST)
        ini = warp.copy()
        ini[:, 2] /= f
        try:
            _, ini = cv2.findTransformECC(b, a, ini, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 80, 1e-4), m, 5)
        except cv2.error:
            return None
        warp = ini.copy()
        warp[:, 2] *= f
    Aw = cv2.warpAffine(A, warp, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
    # solo donde la imagen alineada tiene pixeles reales (los bordes que entran/salen por el zoom o el paneo no cuentan)
    val = cv2.warpAffine(np.ones((h, w), np.uint8), warp, (w, h), flags=cv2.INTER_NEAREST | cv2.WARP_INVERSE_MAP, borderValue=0)
    val = cv2.erode(val, np.ones((7, 7), np.uint8)).astype(bool) & mask
    if val.sum() < 40:
        return None
    esc = float(np.sqrt(abs(np.linalg.det(warp[:, :2]))))
    return (float(np.abs(Aw - B)[val].mean()), {"escala": round(esc, 3), "tx": round(float(warp[0, 2]) / w, 3), "ty": round(float(warp[1, 2]) / h, 3)},
            _cola_residuo(Aw, B, val))


def _cola_residuo(Aw, B, val):
    """Que parte del residuo tras alinear NO se explica por un desalineamiento chico: |Aw - B| / (gradiente de B + 3). En una FOTO movida por la
    camara el error es proporcional al gradiente (interpolacion: cociente << 1 en casi todo el cuadro); si ADENTRO hay algo que se mueve (una
    persona, un objeto) el residuo aparece donde el gradiente no lo justifica. -> fraccion de pixeles validos con cociente > 1,5."""
    gx = cv2.Sobel(B, cv2.CV_32F, 1, 0, ksize=3) / 8.0
    gy = cv2.Sobel(B, cv2.CV_32F, 0, 1, ksize=3) / 8.0
    rn = np.abs(Aw - B) / (np.hypot(gx, gy) + 3.0)
    return float((rn[val] > 1.5).mean())


def _alinea(A, B, mask):
    """ECC afin A -> B desde la identidad y, si no converge o queda alto, desde la traslacion que da la correlacion de fase (un paneo grande
    no converge de golpe). Devuelve (residuo medio tras alinear, parametros) o None."""
    mejor = _ecc(A, B, mask)
    if mejor is not None and mejor[0] < 0.8:
        return mejor
    try:
        win = cv2.createHanningWindow((A.shape[1], A.shape[0]), cv2.CV_32F)
        (dx, dy), _ = cv2.phaseCorrelate(B.copy(), A.copy(), win)      # OJO: phaseCorrelate MODIFICA sus entradas (les aplica la ventana)
    except cv2.error:
        return mejor
    for sg in (1, -1):
        r = _ecc(A, B, mask, (sg * dx, sg * dy))
        if r is not None and (mejor is None or r[0] < mejor[0]):
            mejor = r
    return mejor


def _muestras(u8, fps, a, b, h, w):
    paso = max(1, int(round(fps / 10)))
    idx = list(range(a, b + 1, paso))
    G = [cv2.GaussianBlur(cv2.resize(u8[i], (w, h), interpolation=cv2.INTER_AREA), (5, 5), 0).astype(np.float32) for i in idx]
    return idx, G, paso


def _margenes(i0, i1, apertura_s, salida_s, fps):
    L = i1 - i0 + 1
    m = max(2, int(round(MARGEN_REL * L)))
    ml = max(m, int(np.ceil(apertura_s * fps))) if apertura_s else m
    mr = max(m, int(np.ceil(salida_s * fps))) if salida_s else m
    tope = max(L // 3, 1)
    return min(ml, tope), min(mr, tope)


def movimiento_plano(u8, fps, t0, t1, caja=None, afuera=False, banda=None, apertura_s=None, salida_s=None):
    """fijo / zoom_paneo / video / indeterminado de un plano (o de su caja). Compara PRINCIPIO con FIN sin contar la apertura NI la salida
    (margen proporcional al largo, o la transicion medida si es mayor) y mide la quietud del INTERIOR: un 3D que da una vuelta completa
    vuelve a su pose pero su interior se mueve -> video. FOTO con zoom/paneo = UNA transformacion global explica principio->fin y
    principio->medio con residuo RELATIVO a lo que cambia (rho <= 0,15; un video real queda >= 0,165); con menos de 3 cuadros a 100 ms ->
    `indeterminado`; fijo / foto se certifican con >= 6 muestras. La actividad se expresa SIEMPRE a 10 fps."""
    i0, i1 = int(np.ceil(t0 * fps)), int(np.floor(t1 * fps)) - 1
    i1 = min(i1, len(u8) - 1)
    ml, mr = _margenes(i0, i1, apertura_s, salida_s, fps)
    a, b = i0 + ml, i1 - mr
    paso = max(1, int(round(fps / 10)))
    n_pares = (b - a) // paso + 1 if b >= a else 0
    if n_pares < CUADROS_MIN:
        return {"movimiento": "indeterminado", "motivo": f"{n_pares} cuadros comparables a 100 ms", "n_cuadros": max(b - a + 1, 0), "n_pares": n_pares}
    h, w = u8.shape[1] // 2, u8.shape[2] // 2
    mask = _mascara(h, w, caja, afuera, banda)
    if mask.sum() < 40:
        return {"movimiento": "indeterminado", "motivo": "region vacia", "n_cuadros": b - a + 1, "n_pares": n_pares}
    idx, G, paso = _muestras(u8, fps, a, b, h, w)
    esc_t = 0.1 / (paso / fps)
    act = float(np.median([np.abs(G[k + 1] - G[k])[mask].mean() for k in range(len(G) - 1)])) * esc_t if len(G) > 1 else 0.0
    largo = len(G) >= PARES_MIN
    A = np.mean(G[:3], 0) if largo else G[0]
    B = np.mean(G[-3:], 0) if largo else G[-1]
    dse = float(np.abs(A - B)[mask].mean())
    r = {"act_10fps": round(act, 2), "dif_principio_fin": round(dse, 2), "n_cuadros": b - a + 1, "n_pares": n_pares, "margen_cuadros": [ml, mr]}
    if act < ACT_FIJO and dse < DSE_FIJO:
        if largo:
            r["movimiento"] = "fijo"
        else:
            r.update({"movimiento": "indeterminado", "motivo": f"quieto en {n_pares} muestras: no se certifica"})
        return r
    # una sola transformacion de escala/traslacion explica principio -> fin Y principio -> medio, con residuo bajo relativo a lo que cambia
    if dse >= DSE_FIJO and len(G) >= 3:
        mid = G[len(G) // 2]
        e1, e2 = _alinea(A, B, mask), _alinea(A, mid, mask)
        d_mid = float(np.abs(A - mid)[mask].mean())
        if e1 and e2 and 0.6 <= e1[1]["escala"] <= 1.7:
            rho1, rho2 = e1[0] / max(dse, 1e-6), e2[0] / max(d_mid, 1e-6)
            r.update({"residuo": round(e1[0], 2), "rho1": round(rho1, 3), "rho2": round(rho2, 3), "transformacion": e1[1],
                      "cola": round(e1[2], 3), "cola2": round(e2[2], 3)})
            tope1, tope2 = (RHO1_MAX, RHO2_MAX) if largo else (0.10, 0.12)
            foto = (rho1 <= tope1 and rho2 <= tope2) or (largo and e1[0] <= RES_LENTO and e2[0] <= RES_LENTO and dse <= DSE_LENTO)
            if foto:
                r["movimiento"] = "zoom_paneo"
                return r
            if not largo and rho1 < 0.3:
                r.update({"movimiento": "indeterminado", "motivo": f"{n_pares} muestras: ni foto ni video claro"})
                return r
        elif e1:
            r["residuo"] = round(e1[0], 2)
    r["movimiento"] = "video"
    return r


def actividad_tramos(u8, fps, t0, t1, caja=None, afuera=False, banda=None, apertura_s=None, salida_s=None):
    """Para un plano de VIDEO: a lo sumo 2 tramos (un punto de cambio en el perfil de movimiento por zonas 3x2). Sin apertura ni salida,
    y a 10 fps (nunca otra escala). -> [{t0, t1, zona, energia, activo}]"""
    i0, i1 = int(np.ceil(t0 * fps)), min(int(np.floor(t1 * fps)) - 1, len(u8) - 1)
    ml, mr = _margenes(i0, i1, apertura_s, salida_s, fps)
    a, b = i0 + ml, i1 - mr
    h, w = u8.shape[1] // 2, u8.shape[2] // 2
    paso = max(1, int(round(fps / 10)))
    idx = list(range(a, b + 1, paso)) if b >= a else []
    if len(idx) < PARES_MIN:
        return [{"t0": round(a / fps, 2), "t1": round(b / fps, 2), "zona": None, "energia": None, "activo": None}] if b > a else []
    esc_t = 0.1 / (paso / fps)
    mask = _mascara(h, w, caja, afuera, banda)
    G = [cv2.GaussianBlur(cv2.resize(u8[i], (w, h), interpolation=cv2.INTER_AREA), (5, 5), 0).astype(np.float32) for i in idx]
    zonas = [(r, c) for r in range(3) for c in range(2)]
    nombres = {(0, 0): "arriba-izq", (0, 1): "arriba-der", (1, 0): "centro-izq", (1, 1): "centro-der", (2, 0): "abajo-izq", (2, 1): "abajo-der"}
    Z = np.zeros((len(G) - 1, 6), np.float32)
    for k in range(len(G) - 1):
        d = np.abs(G[k + 1] - G[k]) * esc_t
        for j, (r, c) in enumerate(zonas):
            mm = mask[r * h // 3:(r + 1) * h // 3, c * w // 2:(c + 1) * w // 2]
            Z[k, j] = d[r * h // 3:(r + 1) * h // 3, c * w // 2:(c + 1) * w // 2][mm].mean() if mm.sum() > 20 else 0.0
    n = len(Z)
    X = Z / (Z.mean() + 1e-6)
    sse0 = float(((X - X.mean(0)) ** 2).sum())
    mejor = None
    for c in range(3, n - 2):
        s = float(((X[:c] - X[:c].mean(0)) ** 2).sum() + ((X[c:] - X[c:].mean(0)) ** 2).sum())
        if mejor is None or s < mejor[0]:
            mejor = (s, c)
    cortar = mejor is not None and sse0 > 0 and mejor[0] <= 0.65 * sse0 and \
        abs(float(Z[:mejor[1]].mean()) - float(Z[mejor[1]:].mean())) >= 0.4 * float(Z.mean())
    tramos = [(0, n)] if not cortar else [(0, mejor[1]), (mejor[1], n)]
    out = []
    for s, e in tramos:
        zm = Z[s:e].mean(0)
        out.append({"t0": round(idx[s] / fps, 2), "t1": round(idx[min(e, len(idx) - 1)] / fps, 2),
                    "zona": nombres[zonas[int(np.argmax(zm))]], "energia": round(float(zm.mean()), 2),
                    "activo": bool(zm.mean() >= ACT_FIJO)})
    return out


def _conc(e, frac=0.75):
    """Ancho (fraccion) de la ventana mas angosta que reune `frac` de la energia del perfil `e`."""
    tot = float(e.sum())
    if tot <= 0:
        return 1.0
    cs = np.concatenate([[0.0], np.cumsum(e) / tot])
    mejor, j = len(e), 0
    for i in range(len(cs)):
        while j < len(cs) and cs[j] - cs[i] < frac:
            j += 1
        if j >= len(cs):
            break
        mejor = min(mejor, j - i)
    return mejor / len(e)


def _centroide(e):
    tot = float(e.sum())
    return float((np.arange(len(e)) * e).sum() / tot / len(e)) if tot > 0 else 0.5


def _nitidez(f, zona=None):
    """Nitidez NORMALIZADA: |laplaciano| medio / contraste. Un fundido escala brillo y contraste juntos (no la mueve); un desenfoque si.
    `zona` (mascara) = medirla solo ahi."""
    lap = np.abs(cv2.Laplacian(f, cv2.CV_32F, ksize=3))
    if zona is None:
        return float(lap.mean() / (float(f.std()) + 2.0))
    return float(lap[zona].mean() / (float(f[zona].std()) + 2.0))


def _caja_de(mask):
    ys, xs = np.nonzero(mask)
    if len(xs) < 20:
        return None
    return int(np.percentile(xs, 2)), int(np.percentile(ys, 2)), int(np.percentile(xs, 98)) + 1, int(np.percentile(ys, 98)) + 1


def _mad(x):
    x = np.asarray(x, np.float32)
    return float(np.median(np.abs(x - np.median(x)))) if len(x) else 0.0


def _asienta(x, lo, hi, kas, hasta):
    """Primer k <= `hasta` desde el que x[k:k+kas] queda ENTERO dentro de [lo, hi] (la senal llego al nivel propio del plano). None si no."""
    for k in range(0, hasta + 1):
        seg = x[k:k + kas]
        if len(seg) >= kas and bool(np.all((seg >= lo) & (seg <= hi))):
            return k
    return None


def _recorte(f, caja):
    if not caja:
        return f
    h, w = f.shape
    x0, y0 = int(caja[0] * w), int(caja[1] * h)
    return f[y0:max(int(caja[3] * h), y0 + 8), x0:max(int(caja[2] * w), x0 + 8)]


def _efecto_lado(u8, fps, idx, caja, tmin, tmax, ref=None):
    """¿El plano tiene un EFECTO pegado al limite que despues SE ASIENTA? `idx` = cuadros del plano desde el limite hacia adentro (para una
    salida, en orden inverso). Cada senal se mide RELATIVA al nivel y a la variacion propia del plano (lo que queda despues de `tmax`):
      desenfoque  nitidez normalizada del 1er cuadro <= AP_NIT x la propia y sube hasta asentarse
      fundido     brillo del 1er cuadro a >= AP_BRILLO niveles (y AP_RUIDO x la variacion propia) del propio, y llega a el
      zoom / deslizamiento  energia de movimiento >= AP_MOV x la propia que FRENA; el cambio 1er cuadro -> asentado lo explica UNA
                  transformacion (ECC: residuo / diferencia <= AP_RHO) de escala (zoom) o de traslacion (deslizamiento)
    El efecto dura tmin..tmax y el plano queda >= AP_ASIENTA_S en su nivel. Un plano con camara en mano / zoom lento de foto no frena: no
    dispara. Tipo = la senal DOMINANTE (fuerza / su umbral). -> {"tipo", "duracion_s", "senal"} o {"tipo": None, "motivo"}"""
    kmin, kmax = max(int(round(tmin * fps)), 1), int(round(tmax * fps))
    kas = max(int(round(AP_ASIENTA_S * fps)), 3)
    m = len(idx)
    late0 = min(kmax, m - kas)
    if m < kmin + kas + 2 or late0 < kmin:
        return {"tipo": None, "motivo": "plano corto: no se confirma"}
    F = [_recorte(u8[k], caja).astype(np.float32) for k in idx]
    S = [cv2.GaussianBlur(f, (5, 5), 0) for f in F]
    cands = {}
    diag = {}
    # ELEMENTO parcial (insert en su caja): su HUELLA = lo que difiere del otro plano pegado al limite. Una huella compacta que crece hasta
    # asentarse es su zoom (o su deslizamiento si el centro se corre); la nitidez se mide DENTRO de la huella (sin su borde, que es nitido
    # aunque el contenido entre desenfocado, ni el a-roll de alrededor, que diluye la senal)
    zona = None
    if caja and ref is not None:
        Rb = cv2.GaussianBlur(_recorte(u8[ref], caja).astype(np.float32), (5, 5), 0)
        H_ = [np.abs(s - Rb) > AP_HUELLA for s in S]
        a = np.array([float(x.mean()) for x in H_])
        a_late = float(np.median(a[late0:]))
        hl = np.median(np.stack(H_[late0:]), 0) > 0.5
        diag["huella0"] = round(float(a[0]) / max(a_late, 1e-3), 2)
        if a_late >= 0.15:
            zona = cv2.erode(hl.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool)
            if zona.sum() < 200:
                zona = None
            b0, bl = _caja_de(H_[0]), _caja_de(hl)
            if b0 and bl and a[0] <= 0.75 * a_late:
                fill0 = float(H_[0][b0[1]:b0[3], b0[0]:b0[2]].mean())
                ar = (b0[2] - b0[0]) * (b0[3] - b0[1]) / max((bl[2] - bl[0]) * (bl[3] - bl[1]), 1)
                ke = _asienta(a, a_late - 0.06, a_late + 0.06, kas, late0)
                diag["huella"] = {"fill0": round(fill0, 2), "area0": round(ar, 2), "ke": ke}
                if fill0 >= 0.5 and ar <= 0.75 and ke is not None and kmin <= ke <= kmax:
                    corr = np.hypot((b0[0] + b0[2] - bl[0] - bl[2]) / 2, (b0[1] + b0[3] - bl[1] - bl[3]) / 2) / max(bl[2] - bl[0], bl[3] - bl[1])
                    cands["deslizamiento" if corr > 0.25 else "zoom"] = ((1 - ar) / 0.25, ke)
    nit = np.array([_nitidez(f if zona is None else f, zona) for f in F])
    br = np.array([float(f.mean()) for f in F])
    sd = np.array([float(f.std()) for f in F])
    me = np.array([float(np.abs(S[k + 1] - S[k]).mean()) for k in range(m - 1)])
    L = nit[late0:]
    med, mad = float(np.median(L)), _mad(L)
    tol = max(0.15 * med, 3 * mad)
    diag["nit0"] = round(float(nit[0]) / med, 2) if med > 0 else None
    if med > 0 and nit[0] <= AP_NIT * med and med - nit[0] >= AP_RUIDO * max(mad, 0.01 * med):
        # RADIO del desenfoque: el sigma con que hay que desenfocar el cuadro ASENTADO para que pierda la misma nitidez. Un desenfoque de
        # edicion arranca ancho; el del codec (cuadro I despues del corte, que se completa en 4-8 cuadros) solo borra el detalle fino
        fa = F[min(late0 + kas // 2, m - 1)]
        n_a = _nitidez(fa, zona)
        sig0 = next((s for s in AP_SIGMAS if _nitidez(cv2.GaussianBlur(fa, (0, 0), s), zona) <= float(nit[0]) / med * n_a), AP_SIGMAS[-1] * 1.5)
        diag["sigma0"] = sig0
        # la misma nitidez a ESCALA GRUESA (cuadro a la mitad): el desenfoque de edicion es ancho y la baja tambien ahi; el del codec / el de
        # un clip generado que arranca blando solo borra el detalle fino y a escala gruesa casi no la mueve
        zc = None if zona is None else cv2.resize(zona.astype(np.uint8), (zona.shape[1] // 2, zona.shape[0] // 2), interpolation=cv2.INTER_NEAREST).astype(bool)
        gr = lambda f: _nitidez(cv2.resize(f, (f.shape[1] // 2, f.shape[0] // 2), interpolation=cv2.INTER_AREA), zc if zc is not None and zc.sum() >= 50 else None)
        nc0 = gr(F[0]) / max(float(np.median([gr(F[k]) for k in range(late0, m, max(1, (m - late0) // 4))])), 1e-6)
        diag["nit_gruesa0"] = round(nc0, 2)
        ke = _asienta(nit, med - tol, med + tol, kas, late0)
        diag["nit_ke"] = ke
        if ke is not None and kmin <= ke <= kmax and sig0 >= AP_SIGMA and nc0 <= AP_NIT_GRUESA:
            cands["desenfoque"] = ((med - nit[0]) / med / (1 - AP_NIT), ke)
    L = br[late0:]
    med, mad = float(np.median(L)), _mad(L)
    amp = abs(float(br[0]) - med)
    sd_rel = float(sd[0]) / max(float(np.median(sd[late0:])), 1e-3)
    diag["brillo0"], diag["contraste0"] = round(amp, 1), round(sd_rel, 2)
    # un FUNDIDO lleva el cuadro hacia un color plano: baja el brillo (o sube) Y el contraste; si el contraste no baja es la luz / el
    # contenido del propio plano que cambia (exposicion, algo que entra), no una apertura
    if amp >= max(AP_BRILLO, AP_RUIDO * max(mad, 0.5)) and sd_rel <= AP_FUNDIDO_CONTRASTE:
        tol = max(3.0, 3 * mad)
        ke = _asienta(br, med - tol, med + tol, kas, late0)
        diag["br_ke"] = ke
        # un fundido es una RAMPA (el brillo va por pasos parejos); un cuadro suelto gris / negro y despues el plano es un SALTO
        paso_max = float(np.abs(np.diff(br[:ke + 1])).max()) / max(abs(float(br[ke]) - float(br[0])), 1e-3) if ke else 1.0
        diag["br_paso_max"] = round(paso_max, 2)
        if ke is not None and kmin <= ke <= kmax and paso_max <= AP_FUNDIDO_PASO:
            cands["fundido"] = (amp / AP_BRILLO, ke)
    L = me[late0:]
    medm = float(np.median(L)) if len(L) else 0.0
    ke = _asienta(me, -1.0, max(2 * medm, medm + 1.0), kas - 1, late0)
    diag["mov_ke"] = ke
    if ke is not None and kmin <= ke <= kmax and float(me[:ke].mean()) >= AP_MOV * medm + 1.0:
        # ECC sobre las dos imagenes PASADAS POR UN PASO BAJO: un zoom rapido entra con desenfoque de movimiento y el 1er cuadro no alinea fino
        P0, P1 = cv2.GaussianBlur(S[0], (0, 0), 3), cv2.GaussianBlur(S[ke], (0, 0), 3)
        dif = float(np.abs(P0 - P1).mean())
        e = _alinea(P0, P1, np.ones(S[0].shape, bool)) if dif > 0 else None
        if (e is None or e[0] / dif > AP_RHO) and ke >= 4:
            e = _ecc_encadenado(S[:ke + 1]) or e        # un zoom grande no converge de una: pasos cortos encadenados
        rho = None if e is None else (e[0] if e[1].get("encadenado") else e[0] / dif)
        if e is not None:
            diag["geo"] = {**e[1], "rho": round(rho, 2), "mov_rel": round(float(me[:ke].mean()) / (medm + 1e-3), 1)}
        if e is not None and rho <= AP_RHO:
            fz = abs(float(np.log(max(e[1]["escala"], 1e-3)))) / AP_ESC
            fs = float(np.hypot(e[1]["tx"], e[1]["ty"])) / AP_TRAS
            if max(fz, fs) >= 1.0:
                cands["zoom" if fz >= fs else "deslizamiento"] = (max(fz, fs), ke)
    if not cands:
        return {"tipo": None, "diag": diag}
    # dominante = fuerza / su umbral; un fundido NO desenfoca (la nitidez es relativa al contraste): si hay desenfoque y el cuadro no
    # quedo casi plano (contraste >= 0,35 del propio) la senal es el desenfoque
    if "desenfoque" in cands and "fundido" in cands and sd_rel > 0.35:
        del cands["fundido"]
    tipo = max(cands, key=lambda k: cands[k][0])
    return {"tipo": tipo, "duracion_s": round(cands[tipo][1] / fps, 2), "senal": {k: round(float(v[0]), 2) for k, v in cands.items()}, "diag": diag}


def _ecc_encadenado(S, paso=2):
    """Transformacion 1er -> ultimo cuadro como CADENA de pasos cortos (ECC desde la identidad, sin correlacion de fase): escala =
    producto, traslacion = suma. Residuo relativo = el mayor de los pasos. -> (rho * dif ficticio = rho, params, 0) o None."""
    esc, tx, ty, rhos = 1.0, 0.0, 0.0, []
    m = np.ones(S[0].shape, bool)
    for k in range(0, len(S) - 1, paso):
        a, b = cv2.GaussianBlur(S[k], (0, 0), 2), cv2.GaussianBlur(S[min(k + paso, len(S) - 1)], (0, 0), 2)
        d = float(np.abs(a - b).mean())
        if d < 0.3:
            continue
        r = _ecc(a, b, m)
        if r is None:
            return None
        esc *= r[1]["escala"]
        tx, ty = tx + r[1]["tx"], ty + r[1]["ty"]
        rhos.append(r[0] / d)
    if not rhos:
        return None
    return (max(rhos), {"escala": round(esc, 3), "tx": round(tx, 3), "ty": round(ty, 3), "encadenado": True}, 0.0)


def _tras_corte(u8, fps, c_a, c_b, entrada, caja, lim):
    """Corte DURO entre c_a (ultimo cuadro del que sale) y c_b (primero del que entra): apertura (o salida) = efecto SOLO del plano propio.
    Si el OTRO plano tambien cambia pegado al limite (>= AP_OTRO s) el efecto toca a los dos: es TRANSICION (luz / barra / disolvencia, de
    transiciones_video), no apertura -> tipo None + `transicion`."""
    n = len(u8)
    if entrada:
        fin = n if lim is None else max(min(n, int(np.floor(lim * fps))), c_b + 1)
        lado = list(range(c_b, min(c_b + int(AP_VENT_S * fps), fin)))
        otro = list(range(c_a, max(c_a - int(AP_VENT_S * fps), -1), -1))
    else:
        ini = 0 if lim is None else min(max(0, int(np.ceil(lim * fps))), c_a)
        lado = list(range(c_a, max(c_a - int(AP_VENT_S * fps), ini - 1), -1))
        otro = list(range(c_b, min(c_b + int(AP_VENT_S * fps), n)))
    seco = {"tipo": "seco", "duracion_s": round(1 / fps, 2), "antes_s": 0.0, "despues_s": 0.0}
    ef = _efecto_lado(u8, fps, lado, caja, AP_MIN_S, AP_MAX_S, ref=otro[0] if otro else None)
    if ef.get("tipo") is None:
        return seco | {k: ef[k] for k in ("motivo", "diag") if ef.get(k)}
    # el otro plano se mide igual (mismo tope; basta un efecto de AP_OTRO s pegado al limite): la decision es simetrica
    eo = _efecto_lado(u8, fps, otro, caja, AP_OTRO, AP_MAX_S, ref=lado[0] if lado else None)
    d = ef["duracion_s"]
    if eo.get("tipo") is not None:
        do = eo["duracion_s"]
        return {"tipo": None, "transicion": ef["tipo"], "duracion_s": round(d + do, 2), "antes_s": do if entrada else d,
                "despues_s": d if entrada else do, "motivo": f"el otro plano tambien cambia ({eo['tipo']} {do} s): transicion, no apertura"}
    return {"tipo": ef["tipo"], "duracion_s": d, "antes_s": 0.0 if entrada else d, "despues_s": d if entrada else 0.0, "senal": ef["senal"],
            "diag": ef.get("diag")}


def _quien_se_mueve(fr, pts, eje):
    """Deslizamiento (costura que avanza): ¿se mueve el que ENTRA (lo tapa: apertura), el que SALE (lo destapa: salida) o los dos (empuje:
    transicion)? El que entra es el lado que CRECE. Un lado se mueve si su contenido del cuadro siguiente se explica mejor CORRIDO lo que
    avanzo la costura que quieto (el movimiento propio de un clip es mucho mas lento que una costura que cruza el cuadro)."""
    vot = {"a": [], "b": []}
    run = _corrida_costura(pts)
    for (k, pos), (k2, pos2) in zip(run, run[1:]):
        if k + 1 >= len(fr) or k2 != k + 1:
            continue
        f, g = (fr[k], fr[k2]) if eje == "x" else (fr[k].T, fr[k2].T)
        L = f.shape[1]
        c1, c2, dlt = int(pos * L), int(pos2 * L), int(round((pos2 - pos) * L))
        if dlt == 0:
            continue
        mrg = max(3, L // 30)
        izq, der = slice(0, max(min(c1, c2) - mrg, 1)), slice(min(max(c1, c2) + mrg, L - 1), L)
        f_c = np.roll(f, dlt, axis=1)
        for lado, sl in (("izq", izq), ("der", der)):
            if g[:, sl].size < 40:
                continue
            e_corr, e_quieto = float(np.abs(g[:, sl] - f_c[:, sl]).mean()), float(np.abs(g[:, sl] - f[:, sl]).mean())
            entra = (lado == "der") == (dlt < 0)          # la costura va hacia la izquierda: crece el lado derecho
            vot["b" if entra else "a"].append(e_corr < 0.7 * e_quieto)
    mov = {q: (bool(np.mean(v) >= 0.5) if v else None) for q, v in vot.items()}
    return mov["a"], mov["b"]


def _corrida_costura(pts):
    """La corrida mas larga de cuadros SEGUIDOS en que la costura avanza para el mismo lado a paso parejo (0,025-0,3 del cuadro por cuadro)."""
    if not pts:
        return []
    runs, cur = [], [pts[0]]
    for a, b in zip(pts, pts[1:]):
        d = b[1] - a[1]
        if b[0] - a[0] == 1 and 0.025 <= abs(d) <= 0.3 and (len(cur) < 2 or np.sign(d) == np.sign(cur[-1][1] - cur[-2][1])):
            cur.append(b)
        else:
            runs.append(cur)
            cur = [b]
    runs.append(cur)
    return max(runs, key=len)


def apertura_elemento(u8, fps, t, entrada=True, dur_ventana=0.8, caja=None, lim=None):
    """Como entra (o sale) el plano / elemento en `t` (criterio Leandro 02-10): un efecto que modifica SOLO al plano que entra (sale) es su
    APERTURA (SALIDA): desenfoque / zoom / fundido / deslizamiento; si modifica a LOS DOS es TRANSICION (tipo None + `transicion`: la mide
    transiciones_video); `seco` si no hay nada. Corte DURO (un salto que domina a los 2-4 cuadros de cada lado) -> se mira el plano propio
    (`_efecto_lado`: 0,15-1,2 s que se ASIENTA, relativo al movimiento propio) y el otro (si tambien cambia: transicion). Sin salto (cambio
    gradual a traves del limite) -> transicion, salvo un deslizamiento en que solo se mueve uno (lo tapa / lo destapa).
    `duracion_s` = total; `antes_s` / `despues_s` = la parte a cada lado de `t` (el plano que termina descuenta `antes_s`, el que empieza
    `despues_s`, tambien en una transicion). `caja` mide solo esa region (un overlay, un insert); `lim` = el otro extremo del plano."""
    n = len(u8)
    i = int(round(t * fps))
    pre, post = int(0.5 * fps), int(dur_ventana * fps)
    lo, hi = max(i - pre, 1), min(i + post, n)
    if hi - lo < 8:
        return {"tipo": None, "motivo": "pocos cuadros"}
    h, w = u8.shape[1] // 2, u8.shape[2] // 2
    fr = [cv2.GaussianBlur(cv2.resize(u8[k], (w, h), interpolation=cv2.INTER_AREA), (3, 3), 0).astype(np.float32) for k in range(lo - 1, hi)]
    if caja:
        x0, y0, x1, y1 = int(caja[0] * w), int(caja[1] * h), max(int(caja[2] * w), int(caja[0] * w) + 4), max(int(caja[3] * h), int(caja[1] * h) + 4)
        fr = [f[y0:y1, x0:x1] for f in fr]
    D = np.array([float(np.abs(fr[j + 1] - fr[j]).mean()) for j in range(len(fr) - 1)])      # D[j]: cuadro lo+j contra el anterior
    m = len(D)
    j0 = i - lo
    zona = range(max(j0 - 3, 0), min(j0 + 4, m))
    jp = max(zona, key=lambda j: D[j])
    pico = float(D[jp])
    # corte DURO: el salto domina a lo que pasa PEGADO a cada lado (2-4 cuadros: el movimiento propio de los clips, aunque sea rapido, o la
    # apertura del que entra no llegan); el codec a veces reparte el salto en dos cuadros seguidos: se cuentan como un solo golpe
    cerca = [float(D[j]) for j in list(range(jp - 4, jp - 1)) + list(range(jp + 2, jp + 5)) if 0 <= j < m]
    m_cerca = max(cerca) if cerca else 0.0
    d_izq, d_der = (float(D[jp - 1]) if jp > 0 else 0.0), (float(D[jp + 1]) if jp + 1 < m else 0.0)
    vec = max(d_izq, d_der)
    doble = vec >= 0.5 * pico
    if pico >= max(SPIKE_REL * m_cerca, m_cerca + SPIKE_ABS) and (not doble or vec >= SPIKE_REL * m_cerca):
        c = lo + jp                                        # primer cuadro del que entra
        if doble and d_der >= d_izq:
            c_a, c_b = c - 1, c + 1                       # el cuadro c es la mezcla del codec: no es de ninguno
        elif doble:
            c_a, c_b = c - 2, c
        else:
            c_a, c_b = c - 1, c
        return _tras_corte(u8, fps, max(c_a, 0), min(c_b, n - 1), entrada, caja, lim)
    ant = np.median(fr[:max(3, int(0.2 * fps))], 0)
    des = np.median(fr[-max(3, int(0.2 * fps)):], 0)
    tot = float(np.abs(des - ant).mean())
    if tot < 3.0:
        return {"tipo": None, "motivo": "sin cambio medible"}
    p = np.array([float(np.abs(f - ant).mean()) / tot for f in fr[1:]])
    p = np.minimum(p, 1.5)
    k0 = next((k for k, v in enumerate(p) if v > 0.12), None)
    if k0 is None:
        return {"tipo": None, "motivo": "sin entrada"}
    k1 = next((k for k in range(k0, len(p)) if p[k] >= 0.88), len(p) - 1)
    if k0 == 0 and p[0] > 0.5:
        return {"tipo": None, "motivo": "el cambio empieza fuera de la ventana"}
    T = (k1 - k0 + 1) / fps
    res = {"duracion_s": round(T, 2), "antes_s": round(max(0.0, (i - (lo + k0)) / fps), 2), "despues_s": round(max(0.0, (lo + k1 + 1 - i) / fps), 2)}
    if T <= 0.12:
        res["tipo"] = "seco"
        return res
    # cambio GRADUAL a traves del limite: el plano que sale ya cambia -> toca a los DOS (transicion). Excepcion: un deslizamiento en que
    # solo se mueve uno (el que entra TAPA al otro = su apertura; el que sale DESTAPA al otro = su salida).
    # un deslizamiento deja en CADA cuadro una franja angosta de cambio (el borde que avanza); un fundido cambia todo el cuadro parejo.
    ks = list(range(1, len(fr)))              # toda la ventana: la costura avanza solo durante la transicion y la corrida de cuadros seguidos la aisla
    xs_, ys_ = [], []
    for k in ks:
        f = fr[k]
        for perfil, dest in ((np.abs(f[:, 1:] - f[:, :-1]).mean(0), xs_), (np.abs(f[1:, :] - f[:-1, :]).mean(1), ys_)):
            if perfil.max() >= 2.0 * (np.median(perfil) + 1e-6) and perfil.max() >= 6.0:      # una COSTURA: borde de lado a lado entre dos imagenes
                dest.append((k, int(np.argmax(perfil)) / len(perfil)))
    eje = "x" if _costura_que_avanza(xs_) else ("y" if _costura_que_avanza(ys_) else None)
    if eje:
        mov_a, mov_b = _quien_se_mueve(fr, xs_ if eje == "x" else ys_, eje)
        if mov_b and not mov_a:
            return res | ({"tipo": "deslizamiento"} if entrada else {"tipo": None, "motivo": "lo tapa el plano que entra (su apertura)"})
        if mov_a and not mov_b:
            return res | ({"tipo": "deslizamiento"} if not entrada else {"tipo": None, "motivo": "lo destapa el plano que sale (su salida)"})
        return res | {"tipo": None, "transicion": "deslizamiento", "motivo": "se mueven los dos planos: transicion"}
    return res | {"tipo": None, "transicion": "fundido", "motivo": "el plano anterior ya cambia (mezcla de los dos): transicion, no apertura"}


def _costura_que_avanza(pts):
    """pts = [(cuadro, posicion de la costura)]. Deslizamiento = >= 4 cuadros SEGUIDOS en que la costura avanza para el mismo lado a paso
    parejo (0,025-0,3 del cuadro por cuadro) y recorre >= 0,2 del cuadro. Un fundido no deja costura; un borde natural no se mueve parejo."""
    if len(pts) < 4:
        return False
    runs, cur = [], [pts[0]]
    for a, b in zip(pts, pts[1:]):
        d = b[1] - a[1]
        if b[0] - a[0] == 1 and 0.025 <= abs(d) <= 0.3 and (len(cur) < 2 or np.sign(d) == np.sign(cur[-1][1] - cur[-2][1])):
            cur.append(b)
        else:
            runs.append(cur)
            cur = [b]
    runs.append(cur)
    r = max(runs, key=len)
    return len(r) >= 4 and abs(r[-1][1] - r[0][1]) >= 0.2


def medir_planos(u8, fps, planos, banda=None):
    """Pasada 2 sobre cada plano del JSON de planos: movimiento, actividad_tramos (solo video), apertura y salida del plano.
    No toca los campos que ya traen los planos; devuelve una lista paralela con los campos nuevos. `banda` = (r0,r1) fija o la lista
    `bandas_subtitulo` (la vigente en cada plano). Un plano partido (split_h / split_v con `costura`) se mide POR MITAD."""
    dur = len(u8) / fps
    out = []
    for k, p in enumerate(planos):
        t0, t1 = float(p["t0"]), min(float(p["t1"]), dur)
        comp = p.get("composicion")
        caja = p.get("caja") if comp in ("insert", "pip") else None
        bd = _banda_en(banda, t0, t1)
        r = {}
        cj_ap = caja if comp == "insert" else None        # un insert entra / sale en SU caja (el a-roll de alrededor sigue)
        ap = apertura_elemento(u8, fps, t0, True, caja=cj_ap, lim=t1) if t0 > 0.3 else {"tipo": None, "motivo": "inicio del video"}
        sa = apertura_elemento(u8, fps, t1, False, caja=cj_ap, lim=t0) if t1 < dur - 0.3 else {"tipo": None, "motivo": "fin del video"}
        # lo que dura la apertura / transicion a cada lado se descuenta (con holgura: la curva mide del 12 al 88 %, no la rampa entera)
        a_s = round(1.3 * ap["despues_s"] + 0.05, 2) if (ap.get("tipo") not in (None, "seco") or ap.get("transicion")) and ap.get("despues_s") else None
        s_s = round(1.3 * sa["antes_s"] + 0.05, 2) if (sa.get("tipo") not in (None, "seco") or sa.get("transicion")) and sa.get("antes_s") else None
        if p.get("quien") == "aroll":
            r["movimiento"] = {"movimiento": "video", "motivo": "a-roll (la persona habla): no se mide"}
        elif comp in ("split_h", "split_v") and p.get("costura"):
            r["movimiento"], r["movimiento_mitades"] = _movimiento_split(u8, fps, planos, k, bd, a_s, s_s)
            if r["movimiento"]["movimiento"] == "video":
                r["actividad_tramos"] = []
        else:
            r["movimiento"] = movimiento_plano(u8, fps, t0, t1, caja=caja, afuera=(comp == "pip"), banda=bd, apertura_s=a_s, salida_s=s_s)
            if r["movimiento"]["movimiento"] == "video":
                r["actividad_tramos"] = actividad_tramos(u8, fps, t0, t1, caja=caja, afuera=(comp == "pip"), banda=bd, apertura_s=a_s, salida_s=s_s)
        r["apertura"], r["salida"] = ap, sa
        out.append(r)
    return out


def _mitades(comp, c):
    """Cajas de las dos mitades de un split, sin el borde de la costura."""
    m = 0.03
    if comp == "split_h":
        return [0.0, 0.0, 1.0, max(c - m, 0.05)], [0.0, min(c + m, 0.95), 1.0, 1.0]
    return [0.0, 0.0, max(c - m, 0.05), 1.0], [min(c + m, 0.95), 0.0, 1.0, 1.0]


def _region_media(u8, fps, t, caja, n=3, atras=False):
    i = int(round(t * fps))
    a = max(i - n, 0) if atras else min(i, len(u8) - n)
    f = u8[a:a + n].astype(np.float32).mean(0)
    x0, y0, x1, y1 = int(caja[0] * W), int(caja[1] * H), int(caja[2] * W), int(caja[3] * H)
    return f[y0:y1, x0:x1]


def _movimiento_split(u8, fps, planos, k, banda, a_s, s_s):
    """Movimiento de un plano partido MEDIDO EN CADA MITAD. La mitad de a-roll (la que queda igual al pasar al plano vecino que tambien es
    split) no cuenta: el b-roll es la que cambia. Sin a-roll (cambian las dos) o sin vecino: si las mitades discrepan, `indeterminado`."""
    p = planos[k]
    comp, c = p["composicion"], float(p["costura"])
    cajas = _mitades(comp, c)
    mv = [movimiento_plano(u8, fps, p["t0"], p["t1"], caja=cj, banda=banda, apertura_s=a_s, salida_s=s_s) for cj in cajas]
    persiste = [False, False]
    for dv, nb, atras_nb in ((-1, k - 1, True), (1, k + 1, False)):
        if 0 <= nb < len(planos) and planos[nb].get("composicion") == comp and abs(float(planos[nb].get("costura") or 0) - c) <= 0.06:
            for q, cj in enumerate(cajas):
                if dv < 0:
                    x, y = _region_media(u8, fps, p["t0"], cj, atras=False), _region_media(u8, fps, p["t0"], cj, atras=True)
                else:
                    x, y = _region_media(u8, fps, p["t1"], cj, atras=True), _region_media(u8, fps, p["t1"], cj, atras=False)
                if x.shape == y.shape and x.size and float(np.abs(x - y).mean()) <= 8.0:
                    persiste[q] = True
    det = {"mitad_a": mv[0], "mitad_b": mv[1], "persiste": persiste}
    if persiste[0] != persiste[1]:
        broll = mv[1] if persiste[0] else mv[0]
        det["broll"] = "b" if persiste[0] else "a"
        return {**broll, "motivo": "mitad de b-roll (la otra queda igual al vecino: a-roll)"}, det
    cl = {m["movimiento"] for m in mv}
    if "video" in cl:
        return {"movimiento": "video", "motivo": "split sin mitad de a-roll identificable: una mitad es video"}, det
    if cl <= {"fijo", "zoom_paneo"}:
        return {**mv[0], "movimiento": "zoom_paneo" if "zoom_paneo" in cl else "fijo"}, det
    return {"movimiento": "indeterminado", "motivo": "split: las mitades no se pueden decidir"}, det


def refinar_elementos(u8, fps, res):
    dur = len(u8) / fps
    bandas = res.get("bandas_subtitulo")
    for e in res["elementos"]:
        en_caja = e["tipo"] in ("overlay", "insert") and e.get("caja")
        e["apertura"] = apertura_elemento(u8, fps, e["t0"], True, caja=e["caja"] if en_caja else None, lim=e["t1"])
        e["salida"] = apertura_elemento(u8, fps, e["t1"], False, caja=e["caja"] if en_caja else None, lim=e["t0"]) if e["t1"] < dur - 0.3 else {"tipo": None, "motivo": "fin del video"}
        c = e.get("caja")
        if c and e["tipo"] in ("insert", "pip"):
            ap, sa = e["apertura"], e["salida"]
            mv = movimiento_plano(u8, fps, e["t0"], e["t1"], caja=c, afuera=(e["tipo"] == "pip"), banda=_banda_en(bandas, e["t0"], e["t1"]),
                                  apertura_s=ap.get("despues_s") if (ap.get("tipo") not in (None, "seco") or ap.get("transicion")) else None,
                                  salida_s=sa.get("antes_s") if (sa.get("tipo") not in (None, "seco") or sa.get("transicion")) else None)
            e["interior"] = mv["movimiento"]
            e["medio"] = "foto" if mv["movimiento"] in ("fijo", "zoom_paneo") else ("video" if mv["movimiento"] == "video" else None)


def analizar_completo(video, planos=None, cache_dir=None, ocr=True):
    """Pasada 1 + pasada 2. `planos` = lista [{t0,t1,quien?,composicion?,caja?,costura?}] (esquema de analisis/verdad-referencias/README.md);
    sin ellos se usan los cortes detectados. -> dict JSON-able (ver README del script):
      cortes, transiciones, subtitulo{y_centro, altura_fija, ...}, bandas_subtitulo[] (por tramo), banda_subtitulo_filas, elementos[],
      overlays[] (los elementos de tipo overlay), composiciones_parciales[], textos[] (lectura con su tiempo), planos_medidos[] (paralelo a
      `planos`: movimiento, actividad_tramos, apertura, salida), _tiempos, _ocr_cuadros*."""
    nombre = Path(video).stem
    c1 = Path(cache_dir) / f"{nombre}_sub.json" if cache_dir else None
    c2 = Path(cache_dir) / f"{nombre}_el.json" if cache_dir else None
    res = analizar(video, ocr, c1, c2)
    cache = res.pop("_cache")
    u8, fps = cache["u8"], res["fps"]
    t = time.time()
    refinar_elementos(u8, fps, res)
    res["overlays"] = [e for e in res["elementos"] if e["tipo"] == "overlay"]
    if planos is None:
        ini = [0.0] + res["cortes"]
        fin = res["cortes"] + [res["dur_s"]]
        planos = [{"t0": a, "t1": b} for a, b in zip(ini, fin)]
        for p in planos:          # un plano dentro de un insert / pip / split medido se mide en su caja / por mitad
            for e in res["elementos"]:
                if e["tipo"] in ("insert", "pip") and min(p["t1"], e["t1"]) - max(p["t0"], e["t0"]) >= 0.7 * (p["t1"] - p["t0"]):
                    p["composicion"], p["caja"] = e["tipo"], e["caja"]
            if "composicion" not in p:
                for s in res["composiciones_parciales"]:
                    if min(p["t1"], s["t1"]) - max(p["t0"], s["t0"]) >= 0.7 * (p["t1"] - p["t0"]):
                        p["composicion"], p["costura"] = ("split_h" if s["orientacion"] == "h" else "split_v"), s["costura"]
        res["planos_de_cortes"] = planos
    res["planos_medidos"] = medir_planos(u8, fps, planos, res.get("bandas_subtitulo"))
    res["_tiempos"]["pasada2_s"] = round(time.time() - t, 2)
    res.pop("_cand", None)
    return res


def _json_np(o):
    if hasattr(o, "item"):
        return o.item()
    if isinstance(o, (np.ndarray, tuple)):
        return list(o)
    return str(o)


def main(argv):
    global DEC_ISLAS
    import argparse
    ap = argparse.ArgumentParser(description="Linea de tiempo de eventos de un video de referencia")
    ap.add_argument("video")
    ap.add_argument("--out")
    ap.add_argument("--planos", help="JSON con 'planos' (esquema de verdad-referencias): mide movimiento/apertura sobre ellos")
    ap.add_argument("--sin-ocr", action="store_true")
    ap.add_argument("--cache-dir")
    ap.add_argument("--dec-islas", type=int, default=DEC_ISLAS, help="semillas de overlay: 1 de cada N cuadros (default 3)")
    a = ap.parse_args(argv)
    DEC_ISLAS = max(1, a.dec_islas)
    planos = None
    if a.planos:
        d = json.loads(Path(a.planos).read_text(encoding="utf-8"))
        planos = d["planos"] if isinstance(d, dict) else d
    t = time.time()
    res = analizar_completo(a.video, planos, a.cache_dir, ocr=not a.sin_ocr)
    res["_tiempo_total_s"] = round(time.time() - t, 2)
    txt = json.dumps(res, ensure_ascii=False, indent=1, default=_json_np)
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(txt, encoding="utf-8")
    s = res["subtitulo"]
    print(f"{Path(a.video).name}: {len(res['cortes'])} cortes · sub y={s.get('y_centro')} fija={s.get('altura_fija')} · "
          f"{len(res['elementos'])} elementos · OCR {res.get('_ocr_cuadros', 0)}+{res.get('_ocr_cuadros_elementos', 0)} cuadros · "
          f"{res['_tiempo_total_s']} s")
    if not a.out:
        print(txt)


if __name__ == "__main__":
    main(sys.argv[1:])
