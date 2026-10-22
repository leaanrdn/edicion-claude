"""Detector DETERMINISTA (ffmpeg + numpy/scipy, sin modelos) de transiciones de un video de referencia.

Uso: python scripts/verificar/transiciones_video.py <video> [--planos json] [--out json]

  sin --planos : imprime/escribe {"transiciones": [...], "cortes_falsos_scene": [...], "cortes": [...]}
  con --planos : copia ese JSON (salida del analisis de planos, esquema de analisis/verdad-referencias/README.md)
                 y le PISA `transiciones` y `cortes_falsos_scene` con lo detectado (marca `_meta_trans`).

Perfil por cuadro (gris 160x90): luminancia media, luminancia por 16 columnas, diferencia con el cuadro
anterior (d), nitidez (varianza del Laplaciano). Umbrales RELATIVOS a la mediana local del propio video;
nada por video, por nombre ni por tiempo.

Tipos (esquema `transiciones[]`):
  luz        pico de luminancia de TODO el cuadro (colmin sube), por encima de antes Y despues
  barra_luz  pico saturado en algunas columnas con el resto oscuro (barra que barre), transitorio
  apertura   corte seguido de una rampa de movimiento que se aquieta CON caida de nitidez (desenfoque)
  zoom       corte seguido de la misma rampa SIN caida de nitidez (el elemento asienta acercandose)
  disolvencia mezcla lineal A->B (ajuste por minimos cuadrados) entre dos imagenes distintas, residuo bajo
LIMITE MEDIDO (R68): una disolvencia entre renders 3D oscuros de poco contraste no se distingue de
movimiento suave con estas medidas (todo umbral que la ve agrega falsos positivos) -> no se emite.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.ndimage import median_filter

W, H = 160, 90

# Umbrales. NORMAL = los afinados sobre R68 (alta precision). BAJO = version permisiva que SOLO sirve para
# proponer CANDIDATOS a la segunda lectura (scripts/verificar/segunda_lectura.py): mete 2-8 falsos por video, que
# el modelo de imagenes descarta; nunca se emite como resultado.
NORMAL = {"exL": 35, "colmargen": 25, "exC": 45, "cmmin": 235, "corte_d": 12, "corte_x": 5, "ap_d": 15, "ap_post": 8,
          "dis_dist": 8, "dis_corr": 0.5, "dis_res": 0.12}
BAJO = {"exL": 20, "colmargen": 12, "exC": 30, "cmmin": 215, "corte_d": 8, "corte_x": 3, "ap_d": 10, "ap_post": 5,
        "dis_dist": 5, "dis_corr": 0.8, "dis_res": 0.25}
# Un corte seco es un IMPULSO de diferencia entre cuadros (>= RATIO_IMPULSO veces la mediana local, ventana de 2
# cuadros por los duplicados de 30 fps). Un cambio de plano SIN impulso (mezcla lenta, disolvencia entre renders)
# es candidato aunque ningun detector lo vea.
RATIO_IMPULSO = 12.0


def perfil(video):
    """(fps, L, cols, d, lap, frames uint8[n,H,W]) en un solo paso de ffmpeg."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=r_frame_rate", "-of", "csv=p=0", str(video)], capture_output=True, text=True)
    a, b = r.stdout.strip().split("/")
    fps = float(a) / float(b)
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-an", "-vf",
                        f"fps={fps},scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"],
                       capture_output=True)
    x = np.frombuffer(p.stdout, np.uint8)
    n = len(x) // (W * H)
    u8 = x[:n * W * H].reshape(n, H, W)
    # Por TRAMOS de cuadros (02-10): el cálculo entero en float32 pedía varios arrays de ~500 MB para un video de 5 min
    # y moría con MemoryError en una máquina compartida. Mismos valores por cuadro (cada medida es por cuadro).
    L = np.zeros(n, np.float32)
    cols = np.zeros((n, 16), np.float32)
    d = np.zeros(n, np.float32)
    lap = np.zeros(n, np.float32)
    PASO = 400
    for a in range(0, n, PASO):
        b = min(a + PASO, n)
        f = u8[max(a - 1, 0):b].astype(np.float32)          # un cuadro antes: la diferencia con el anterior
        o = a - max(a - 1, 0)                                # 0 en el primer tramo, 1 en los demás
        g = f[o:]
        L[a:b] = g.mean((1, 2))
        cols[a:b] = g.reshape(b - a, H, 16, W // 16).mean((1, 3))
        if len(f) > 1:
            d[a + (1 - o):b] = np.abs(f[1:] - f[:-1]).mean((1, 2))
        lp = (g[:, 1:-1, 1:-1] * 4 - g[:, :-2, 1:-1] - g[:, 2:, 1:-1] - g[:, 1:-1, :-2] - g[:, 1:-1, 2:])
        lap[a:b] = lp.reshape(b - a, -1).var(1)
    return fps, L, cols, d, lap, u8


def _grupos(mask, hueco=3):
    """Rachas de True separadas por <= hueco falsos -> [(i0, i1)]."""
    idx = np.where(mask)[0]
    out = []
    for i in idx:
        if out and i - out[-1][1] <= hueco + 1:
            out[-1][1] = int(i)
        else:
            out.append([int(i), int(i)])
    return out


def _mezcla(f, i, w):
    """Ajusta f[i+k] ~ A + alfa_k (B - A), A=f[i], B=f[i+w]. -> (alfa, residuo relativo, distancia, correlacion A-B)."""
    A, B = f[i], f[i + w]
    D = B - A
    nd = float((D * D).sum())
    if nd < 1:
        return None
    X = f[i + 1:i + w] - A
    al = (X * D).reshape(w - 1, -1).sum(1) / nd
    r = X - al[:, None, None] * D
    res = np.sqrt((r * r).reshape(w - 1, -1).sum(1) / nd)
    a, b = A - A.mean(), B - B.mean()
    corr = float((a * b).sum() / (np.sqrt((a * a).sum() * (b * b).sum()) + 1e-6))
    return al, res, float(np.sqrt(nd / D.size)), corr


def detectar(video, U=NORMAL, prof=None):
    fps, L, cols, d, lap, u8 = prof or perfil(video)
    n = len(L)
    seg = lambda i: round(i / fps, 2)
    base = np.maximum(median_filter(d, size=int(fps * 3), mode="nearest"), 0.5)
    ev = []      # (i0, i1, tipo)

    def antes_despues(v, i, a=6, b=12):
        lo = np.median(v[max(i - b, 0):max(i - a, 1)]) if i > 1 else v[0]
        hi = np.median(v[min(i + a, n - 1):min(i + b, n)]) if i + a < n else v[-1]
        return float(lo), float(hi)

    # --- luz / barra de luz --------------------------------------------------------------
    cm = cols.max(1)
    cn = cols.min(1)
    Lb = median_filter(L, size=int(fps * 0.9) * 2 + 1, mode="nearest")
    cmb = median_filter(cm, size=int(fps * 0.9) * 2 + 1, mode="nearest")
    # excesos contra la mediana de una ventana ancha (la transitoria dura < 0,5 s)
    exL = np.array([L[i] - max(*antes_despues(L, i)) for i in range(n)])
    exC = np.array([cm[i] - max(*antes_despues(cm, i)) for i in range(n)])
    for g in _grupos((exL >= U["exL"]), 2):
        pk = g[0] + int(np.argmax(exL[g[0]:g[1] + 1]))
        lo, hi = antes_despues(L, pk)
        if g[1] - g[0] + 1 <= 20 and cn[pk] >= max(lo, hi) + U["colmargen"]:
            pico = exL[pk]
            ini = next((i for i in range(g[0], pk + 1) if exL[i] >= pico / 2), pk)
            ev.append((ini, g[1], "luz"))
    for g in _grupos((exC >= U["exC"]) & (cm >= U["cmmin"]), 2):
        if any(not (g[1] < e[0] - 6 or g[0] > e[1] + 6) for e in ev):
            continue
        pk = g[0] + int(np.argmax(exC[g[0]:g[1] + 1]))
        lo, hi = antes_despues(L, pk)
        if 3 <= g[1] - g[0] + 1 <= 20 and cn[pk] < max(lo, hi) + U["colmargen"]:
            ev.append((g[0], g[1], "barra_luz"))

    # --- corte + rampa (apertura / zoom) ----------------------------------------------
    cortes = []
    for s in range(3, n - 8):
        if d[s] >= max(U["corte_d"], U["corte_x"] * base[s]) and d[s] >= d[s - 1] and d[s] >= d[s + 1]:
            cortes.append(s)
    for s in cortes:
        if any(e[0] - 3 <= s <= e[1] + 6 for e in ev):
            continue
        post = d[s + 1:s + 7]
        if (d[s] >= max(U["ap_d"], 3 * float(d[s - 3:s].mean())) and post.mean() >= max(U["ap_post"], U["corte_x"] * base[s])
                and post[0] > post[-1]):
            fin = s + 1
            while fin < n - 1 and d[fin] >= max(3, 3 * base[s]):
                fin += 1
            borr = float(lap[s:s + 6].min() / max(float(np.median(lap[max(s - 4, 0):s])), 1))
            ev.append((s, fin, "apertura" if borr <= 0.65 else "zoom"))

    # --- disolvencia (mezcla lineal estricta) ------------------------------------------
    dd = np.maximum(d, np.r_[d[1:], 0])
    hot = dd >= np.maximum(3, 3 * base)
    cand = np.where(np.convolve(hot.astype(int), np.ones(7, int), "same") > 0)[0]
    f = u8[:, ::2, ::2].astype(np.float32)
    for i in cand:
        if i < 3 or i + 22 >= n:
            continue
        if any(not (i + 22 < e[0] - 3 or i > e[1] + 6) for e in ev):
            continue
        mejor = None
        for w in range(5, 22):
            m = _mezcla(f, int(i), w)
            if m is None:
                continue
            al, res, dist, corr = m
            if dist < U["dis_dist"] or corr > U["dis_corr"]:
                continue
            dentro = ((al > 0.15) & (al < 0.85)).sum()
            if dentro >= 3 and np.all(np.diff(al) > -0.12) and res.mean() <= U["dis_res"] and (mejor is None or res.mean() < mejor[0]):
                mejor = (float(res.mean()), int(i), int(i) + w)
        if mejor and not any(abs(mejor[1] - e[0]) < 12 and e[2] == "disolvencia" for e in ev):
            ev.append((mejor[1], mejor[2], "disolvencia"))

    ev.sort()
    trans = [{"t": seg(a), "tipo": tp, "dur": round(max(b - a, 1) / fps, 2)} for a, b, tp in ev]
    falsos = []
    for a, b, tp in ev:
        extra = [s for s in cortes if a < s <= b + 6]
        if extra and tp in ("luz", "barra_luz"):
            falsos.append([seg(extra[0]), seg(extra[-1])])
    return {"transiciones": trans, "cortes_falsos_scene": falsos, "cortes": [seg(s) for s in cortes], "fps": fps}


def candidatos(video, planos=None, tol=0.8):
    """CANDIDATOS a transicion para la segunda lectura (modelo de imagenes): lo que el detector con umbrales BAJOS
    ve y el NORMAL no, mas los cambios de plano (`planos[].t0`) sin impulso de diferencia entre cuadros.
    -> {"fps", "dur", "normales": [...], "candidatos": [{"t", "dur", "origen", "tipo_detector"}]}"""
    prof = perfil(video)
    fps, d = prof[0], prof[3]
    n = len(d)
    norm = detectar(video, NORMAL, prof)["transiciones"]
    bajo = detectar(video, BAJO, prof)["transiciones"]
    cerca = lambda t, lst: any(abs(t - x["t"]) <= tol for x in lst)
    cand = []
    for x in bajo:
        if not cerca(x["t"], norm):
            cand.append({"t": x["t"], "dur": x["dur"], "origen": "umbral_bajo", "tipo_detector": x["tipo"]})
    if planos:
        base = np.maximum(median_filter(d, size=int(fps * 3), mode="nearest"), 0.5)
        for p in planos[1:]:
            s = int(round(p["t0"] * fps))
            if s < 2 or s >= n - 2 or cerca(p["t0"], norm) or any(abs(p["t0"] - c["t"]) <= tol for c in cand):
                continue
            r = float(d[max(s - 2, 0):s + 3].max() / base[s])
            if r < RATIO_IMPULSO:
                cand.append({"t": round(p["t0"], 2), "dur": 0.4, "origen": "sin_impulso", "tipo_detector": None,
                             "ratio_impulso": round(r, 1)})
    L = prof[1]
    for c in cand:
        # medida fisica para comprobar una respuesta «luz»: cuanto sube la luminancia media sobre antes Y despues
        a, b = int(max(c["t"] - 0.1, 0) * fps), min(int((c["t"] + c["dur"] + 0.1) * fps) + 1, n)
        lo = np.median(L[max(a - int(0.9 * fps), 0):max(a - int(0.3 * fps), 1)])
        hi = np.median(L[min(b + int(0.3 * fps), n - 1):min(b + int(0.9 * fps), n)]) if b + 1 < n else lo
        c["pico_luz"] = round(float(L[a:b].max() - max(lo, hi)), 1)
    cand.sort(key=lambda c: c["t"])
    return {"fps": fps, "dur": round(n / fps, 2), "normales": norm, "candidatos": cand}


def main(argv):
    a = list(argv)
    pl = out = None
    if "--planos" in a:
        i = a.index("--planos"); pl = a[i + 1]; del a[i:i + 2]
    if "--out" in a:
        i = a.index("--out"); out = a[i + 1]; del a[i:i + 2]
    res = detectar(a[0])
    if pl:
        d = json.loads(Path(pl).read_text(encoding="utf-8"))
        d["transiciones"] = res["transiciones"]
        d["cortes_falsos_scene"] = res["cortes_falsos_scene"]
        d["_meta_trans"] = "transiciones_video.py (determinista, sin modelo)"
        res = d
    txt = json.dumps(res, ensure_ascii=False, indent=1)
    if out:
        Path(out).parent.mkdir(parents=True, exist_ok=True)
        Path(out).write_text(txt, encoding="utf-8")
    else:
        print(txt)


if __name__ == "__main__":
    main(sys.argv[1:])
