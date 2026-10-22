"""limites_plano.py - LIMITES DE PLANO de un video de referencia (sin Claude, sin API, CPU). Prioridad de Leandro (02-10): un plano perdido
= un clip que no se genera ni se edita en la replica -> RECALL primero, precision despues.

Uso (PYTHONUTF8=1, HF_HUB_OFFLINE=1, `.venv-voz/Scripts/python.exe`):
    python scripts/verificar/limites_plano.py <video> [--out json]            # detecta
    python scripts/verificar/limites_plano.py --evaluar <carpeta_videos> <carpeta_verdad> [--out carpeta]   # R68: P/R por candidato
En codigo:  from limites_plano import detectar;  detectar(video) -> [{t, tipo: seco|gradual|parcial, confianza, senales}]

UNA sola decodificacion (ffmpeg, rgb 180x320 por cuadro, en streaming: no se guarda el video grande). De cada cuadro salen: gris 160x90
(perfil de transiciones_video), rasgos por bloque 10x10 (eventos_video), firma de color 9x16x3 + histograma, mapa de bordes, y 48x27 rgb
para TransNetV2. Candidatos (cada uno con su tiempo, tipo y evidencia):
  tv      transiciones_video.detectar (impulso de diferencia entre cuadros; luz/barra/apertura/zoom/disolvencia)
  gem     «ventana gemela»: la firma media de k cuadros ANTES contra la de k DESPUES, dividida por la dispersion interna de cada ventana
          (k = 3, 6, 10, 16). Un limite es un escalon entre dos mesetas; un movimiento de camara no (la dispersion interna sube con el).
  ecr     cambio de bordes (edge change ratio) entre ventanas; ve el cambio de estructura cuando el color/luz no cambia (renders oscuros)
  parcial grilla de bloques: un grupo COMPACTO de bloques cambia de nivel y el resto no (insert / pip / split que entra o sale)
  tn      TransNetV2 (pytorch, CPU; pesos incluidos en el wheel): cortes y graduales
Fusion: union de candidatos; un candidato se CONFIRMA con la evidencia minima de su tipo (ver REGLAS). Nada por video, nombre ni tiempo.
"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

os.environ.setdefault("HF_HUB_OFFLINE", "1")
import cv2  # noqa: E402
import numpy as np  # noqa: E402
from scipy import ndimage as ndi  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(RAIZ))
import transiciones_video as tv  # noqa: E402
import eventos_video as ev  # noqa: E402

W, H = 180, 320
SW, SH = 160, 90                  # gris pequeno (el de transiciones_video)
SIGW, SIGH = 16, 9                # firma de color (9 filas x 16 columnas x 3)
TNW, TNH = 48, 27


# ---------------------------------------------------------------------------------------------------------------
# decodificacion unica
def decodificar(video):
    """-> dict(fps, n, gris[n,SH,SW] u8, M[n,B], S[n,B], sig[n,SIGH,SIGW,3] f32, tn[n,27,48,3] u8). En streaming."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate:format=duration",
                        "-of", "default=nw=1:nk=1", str(video)], capture_output=True, text=True)
    t = r.stdout.split()
    a, b = t[0].split("/")
    fps = float(a) / float(b)
    n_est = int(float(t[1]) * fps) + 12
    gris = np.empty((n_est, SH, SW), np.uint8)
    M = np.empty((n_est, ev.GH * ev.GW), np.float32)
    S = np.empty((n_est, ev.GH * ev.GW), np.float32)
    sig = np.empty((n_est, SIGH, SIGW, 3), np.float32)
    tnf = np.empty((n_est, TNH, TNW, 3), np.uint8)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(video), "-an", "-vf", f"fps={fps},scale={W}:{H}:flags=area,format=rgb24",
                          "-f", "rawvideo", "-"], stdout=subprocess.PIPE, bufsize=W * H * 3 * 2)
    buf = np.empty((H, W, 3), np.uint8)
    n = 0
    GHB, GWB, BL = ev.GH, ev.GW, ev.BL
    while n < n_est and p.stdout.readinto(memoryview(buf).cast("B")) == W * H * 3:
        g = cv2.cvtColor(buf, cv2.COLOR_RGB2GRAY)
        gris[n] = cv2.resize(g, (SW, SH), interpolation=cv2.INTER_AREA)
        f = g[:GHB * BL, :GWB * BL].astype(np.float32).reshape(GHB, BL, GWB, BL)
        M[n] = f.mean((1, 3)).ravel()
        S[n] = f.std((1, 3)).ravel()
        sig[n] = cv2.resize(buf, (SIGW, SIGH), interpolation=cv2.INTER_AREA).astype(np.float32)
        tnf[n] = cv2.resize(buf, (TNW, TNH), interpolation=cv2.INTER_AREA)
        n += 1
    p.stdout.close()
    p.wait()
    return {"fps": fps, "n": n, "gris": gris[:n], "M": M[:n], "S": S[:n], "sig": sig[:n], "tn": tnf[:n]}


def perfil_tv(D):
    """El `perfil` de transiciones_video desde el gris pequeno ya decodificado."""
    s, fps = D["gris"], D["fps"]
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


# ---------------------------------------------------------------------------------------------------------------
# senales
def _picos(x, umbral, sep):
    """Maximos locales de x >= umbral separados >= sep cuadros (gana el mayor). -> lista de indices."""
    if len(x) == 0:
        return []
    mx = ndi.maximum_filter1d(x, size=2 * sep + 1, mode="nearest")
    idx = np.where((x >= umbral) & (x >= mx))[0]
    out = []
    for i in idx:
        if out and i - out[-1] <= sep:
            if x[i] > x[out[-1]]:
                out[-1] = int(i)
        else:
            out.append(int(i))
    return out


def ventana_gemela(F, ks=(3, 6, 10, 16)):
    """F[n, D] (firma por cuadro). Para cada cuadro t y cada k: escalon = |media(F[t:t+k]) - media(F[t-k:t])| (media sobre D) y
    dispersion interna = max(media |F[i]-media ventana|) de las dos ventanas. -> razon[len(ks), n] = escalon / (dispersion + piso)."""
    n = len(F)
    F = F.reshape(n, -1)
    C = np.concatenate([np.zeros((1, F.shape[1]), np.float64), np.cumsum(F, 0, dtype=np.float64)])
    out = np.zeros((len(ks), n), np.float32)
    esc = np.zeros((len(ks), n), np.float32)
    for j, k in enumerate(ks):
        if n < 2 * k + 1:
            continue
        ts = np.arange(k, n - k + 1)
        A = (C[ts] - C[ts - k]) / k
        B = (C[ts + k] - C[ts]) / k
        e = np.abs(B - A).mean(1)
        # dispersion interna: desvio medio de la ventana respecto de su media (por tramos para ahorrar memoria)
        wa = np.empty(len(ts), np.float32)
        wb = np.empty(len(ts), np.float32)
        for a in range(0, len(ts), 2000):
            sl = slice(a, min(a + 2000, len(ts)))
            tt = ts[sl]
            ia = tt[:, None] + np.arange(-k, 0)[None, :]
            ib = tt[:, None] + np.arange(0, k)[None, :]
            wa[sl] = np.abs(F[ia] - A[sl][:, None, :]).mean((1, 2))
            wb[sl] = np.abs(F[ib] - B[sl][:, None, :]).mean((1, 2))
        w = np.maximum(wa, wb)
        out[j, ts] = e / (w + 1.5)       # piso 1.5 niveles: el ruido de compresion no crea razones infinitas
        esc[j, ts] = e
    return out, esc


def bordes(gris):
    """Mapa de bordes por cuadro (Canny sobre el gris pequeno) -> bool[n,SH,SW] empaquetado como uint8 0/1."""
    n = len(gris)
    E = np.empty((n, SH, SW), np.uint8)
    for i in range(n):
        E[i] = cv2.Canny(gris[i], 60, 140) > 0
    return E


def ecr_ventana(E, k):
    """Edge change ratio entre la union de bordes de los k cuadros anteriores y de los k siguientes (dilatados 2 px): max(entrando, saliendo).
    Un movimiento mueve los bordes poco (cae dentro de la dilatacion); un cambio de imagen los reemplaza. -> ecr[n], densidad[n]"""
    n = len(E)
    dens = E.reshape(n, -1).mean(1)
    ker = np.ones((5, 5), np.uint8)
    Ed = np.empty_like(E)
    for i in range(n):
        Ed[i] = cv2.dilate(E[i], ker)
    ecr = np.zeros(n, np.float32)
    for t in range(k, n - k + 1):
        a = E[t - k:t].max(0)
        b = E[t:t + k].max(0)
        ad, bd = Ed[t - k:t].min(0), Ed[t:t + k].min(0)   # bordes presentes en TODA la ventana (estables)
        na, nb = float(a.sum()), float(b.sum())
        if min(na, nb) < 30:
            continue
        # bordes de B que no estan (dilatados) en A, y al reves
        ent = float((b & (1 - ad)).sum()) / max(nb, 1.0)
        sal = float((a & (1 - bd)).sum()) / max(na, 1.0)
        ecr[t] = max(ent, sal)
    return ecr, dens


def parcial_grilla(M, S, fps):
    """Cambio PARCIAL: un grupo compacto de bloques cambia de nivel entre dos ventanas cortas y el resto no. -> lista [(t, frac, comp)]"""
    n = len(M)
    k = 4
    medM = ndi.median_filter(M, size=(2 * k, 1), mode="nearest")
    medS = ndi.median_filter(S, size=(2 * k, 1), mode="nearest")
    stM = np.zeros_like(M)
    stS = np.zeros_like(S)
    stM[k + 1:n - k] = medM[2 * k + 1:] - medM[:n - 2 * k - 1]
    stS[k + 1:n - k] = medS[2 * k + 1:] - medS[:n - 2 * k - 1]
    F = (np.abs(stM) >= 18) | (np.abs(stS) >= 14)
    frac = F.mean(1)
    out = np.zeros((n, 2), np.float32)
    cand = np.where((frac >= 0.04))[0]
    for t in cand:
        m = F[t].reshape(ev.GH, ev.GW)
        lab, nl = ndi.label(m, structure=np.ones((3, 3)))
        if nl == 0:
            continue
        sz = ndi.sum(m, lab, range(1, nl + 1))
        j = int(np.argmax(sz))
        out[t, 0] = frac[t]
        out[t, 1] = sz[j] / max(m.sum(), 1)       # que parte del cambio es UN solo bloque conexo
    return out


def correr_tn(tn, fps):
    """TransNetV2 en CPU. -> (corte[n], gradual[n]) probabilidades (single_frame, many_hot)."""
    import torch
    from transnetv2_pytorch import TransNetV2
    torch.set_num_threads(max(1, min(4, (os.cpu_count() or 2) // 2)))
    m = TransNetV2(device="cpu")
    m.eval()
    fr = torch.from_numpy(tn)
    s, a = m.predict_frames(fr, quiet=True)
    return s.numpy().astype(np.float32), a.numpy().astype(np.float32)


# ---------------------------------------------------------------------------------------------------------------
def rasgos(video, con_tn=True, D=None):
    """Todas las senales por cuadro (una decodificacion). -> dict con fps, n y arreglos."""
    t0 = time.time()
    D = D or decodificar(video)
    t_dec = time.time() - t0
    fps, n = D["fps"], D["n"]
    prof = perfil_tv(D)
    R = {"fps": fps, "n": n, "d": prof[3], "t_dec": round(t_dec, 1)}
    t1 = time.time()
    tr = tv.detectar(video, tv.NORMAL, prof)
    R["tv"] = tr
    R["t_tv"] = round(time.time() - t1, 1)
    t1 = time.time()
    R["gem"], R["gem_esc"] = ventana_gemela(D["sig"])
    # solo estructura: la misma ventana gemela sobre el gris pequeno submuestreado (no depende del color)
    g8 = np.stack([cv2.resize(x, (32, 18), interpolation=cv2.INTER_AREA) for x in D["gris"]]).astype(np.float32)
    R["gemg"], R["gemg_esc"] = ventana_gemela(g8)
    R["t_gem"] = round(time.time() - t1, 1)
    t1 = time.time()
    E = bordes(D["gris"])
    R["ecr"] = {}
    for k in (3, 6, 10):
        R["ecr"][k], R["dens"] = ecr_ventana(E, k)
    R["t_ecr"] = round(time.time() - t1, 1)
    t1 = time.time()
    R["par"] = parcial_grilla(D["M"], D["S"], fps)
    R["t_par"] = round(time.time() - t1, 1)
    if con_tn:
        t1 = time.time()
        R["tn_s"], R["tn_a"] = correr_tn(D["tn"], fps)
        R["t_tn"] = round(time.time() - t1, 1)
    R["L"] = prof[1]
    return R


# ---------------------------------------------------------------------------------------------------------------
# fusion
# REGLAS (todas generales, ningun umbral por video, nombre ni tiempo). Cada senal aporta PUNTOS de evidencia a un candidato; se CONFIRMA con
# PUNTOS_MIN. Los puntos salen de la separacion medida en R68 entre limites de la verdad y el fondo (p99,9 del fondo en la columna `fondo`):
#   señal          umbral  puntos   fondo p99,9 / max en R68
#   imp   (d/base)  >= 12    1.0      11,3 / 29,8   (impulso de diferencia entre cuadros; >= 6 da 0,5)
#   gem3            >= 4     1.0       2,8 / 5,3    (escalon entre dos mesetas de 3 cuadros / dispersion interna)
#   gem6/10/16      >= 3     1.0       2,7-2,8 / 4,1-4,5   (idem, ventanas largas: ve fundidos de 0,2-0,6 s)
#   tn_s            >= 0.3   1.5       0,05 / 0,44   (TransNetV2: probabilidad de corte; >= 0.15 da 0,75)
#   tn_a            >= 0.5   0.5       0,23 / 0,78   (TransNetV2: «many hot», cuadros dentro de una transicion)
#   ecr6            >= 0.5   1.0       0,60 / 0,69   (cambio de bordes entre ventanas de 6 cuadros). PROBADO Y DESCARTADO: ecr6 >= 0.75 como
#                                          evidencia suficiente SOLA (en R68 el fondo no pasa de 0,69, pero en las sondas con render girando
#                                          el fondo da 0,8: 8 falsos por clip)
#   par (compacto)  >= 0.3   0.5       0,59 / 0,68   (grupo compacto de bloques que cambia: insert / pip / split)
# Candidatos: picos de cada senal por encima de su piso (mas bajo que el umbral de confirmacion: la union es amplia, recall primero).
PISO = {"imp": 6.0, "gem3": 4.0, "gem6": 3.0, "gem10": 3.0, "gem16": 3.0, "tn_s": 0.15, "ecr6": 0.5, "par": 0.45}
PUNTOS = [("imp", 12.0, 1.0), ("imp", 6.0, 0.5), ("gem3", 4.0, 1.0), ("gem6", 3.0, 1.0), ("gem10", 3.0, 1.0), ("gem16", 3.0, 1.0),
          ("tn_s", 0.3, 1.5), ("tn_s", 0.15, 0.75), ("tn_a", 0.5, 0.5), ("ecr6", 0.5, 1.0), ("par", 0.3, 0.5)]
PUNTOS_MIN = 2.0           # confirmado
PUNTOS_AMPLIO = 1.0        # candidato de baja confianza (recall maximo)
T_INICIO = 0.25            # 03-10: antes 0,12. Un «limite» en los primeros ~6 cuadros es el arranque del video (fundido de entrada,
                           # cuadro I blando), no un plano: un plano de < 0,25 s al empezar no se genera ni se edita. R68: el
                           # primer limite real esta en >= 0,8 s (verdad); ningun plano de la verdad empieza antes de 0,25 s.


def series(R):
    """Series por cuadro con el limite en el cuadro i = primer cuadro del plano nuevo (misma convencion que transiciones_video)."""
    n, fps = R["n"], R["fps"]
    d = R["d"]
    base = np.maximum(ndi.median_filter(d, size=int(fps * 3), mode="nearest"), 0.5)
    S = {"imp": np.maximum(d, np.r_[d[1:], 0]) / base, "gem3": R["gem"][0], "gem6": R["gem"][1], "gem10": R["gem"][2], "gem16": R["gem"][3],
         "ecr6": R["ecr"][6], "par": np.where(R["par"][:, 1] >= 0.6, R["par"][:, 0], 0),
         "parfrac": R["par"][:, 0]}
    if "tn_s" in R:
        S["tn_s"] = np.r_[0, R["tn_s"][:-1]]          # TransNet predice entre i e i+1 -> limite en i+1
        S["tn_a"] = R["tn_a"]
    return S


def candidatos(R, S=None, sep_s=0.2, span_s=0.5):
    """Union de picos de cada senal, agrupados (cadena de <= sep_s, ancho <= span_s). -> [{t, i0, i1, fuentes, ev{senal: max}}]"""
    S = S or series(R)
    fps, n = R["fps"], R["n"]
    pts = [(float(t), "tv") for t in R["tv"]["cortes"]]
    pts += [(float(x["t"]), "tv") for x in R["tv"]["transiciones"] if x["tipo"] == "disolvencia"]
    pts += [(float(x["t"]), "trans") for x in R["tv"]["transiciones"] if x["tipo"] in ("luz", "barra_luz")]   # el limite de una luz = su inicio
    for nm, thr in PISO.items():
        if nm in S:
            sep = {"gem10": 6, "gem16": 8, "gem6": 4, "ecr6": 4}.get(nm, 3)
            pts += [(i / fps, nm) for i in _picos(S[nm], thr, sep)]
    pts.sort()
    grupos = []
    for t, s in pts:
        if grupos and t - grupos[-1][-1][0] <= sep_s and t - grupos[-1][0][0] <= span_s:
            grupos[-1].append((t, s))
        else:
            grupos.append([(t, s)])
    out = []
    for g in grupos:
        t0, t1 = g[0][0], g[-1][0]
        i0, i1 = max(int(round(t0 * fps)) - 3, 0), min(int(round(t1 * fps)) + 4, n)
        ev_ = {k: float(v[i0:i1].max()) for k, v in S.items()}
        fu = sorted({s for _, s in g})
        # tiempo: el del detector mas preciso presente (tv: cuadro del impulso; tn; el pico mas alto de la ventana gemela)
        for pref in ("trans", "tv", "tn_s", "gem3", "imp", "gem6", "ecr6", "par", "gem10", "gem16"):
            ts = [t for t, s in g if s == pref]
            if ts:
                ser = S[{"tv": "imp", "trans": "imp"}.get(pref, pref)]
                t = max(ts, key=lambda x: ser[min(int(round(x * fps)), n - 1)]) if pref != "trans" else ts[0]   # el pico MAS FUERTE del grupo, no el primero
                break
        out.append({"t": round(t, 3), "i0": i0, "i1": i1, "fuentes": fu, "ev": ev_})
    return out


def puntos(ev_):
    p = 0.0
    visto = set()
    for nm, thr, pt in PUNTOS:
        fam = "gem" if nm.startswith("gem") else nm       # gem3/6/10/16 miden lo mismo con otra ventana: cuentan UNA vez
        if nm in ev_ and ev_[nm] >= thr and fam not in visto:
            p += pt
            visto.add(fam)
    # R2 (03-10, _diagnostico-cortes): salto en seco con encuadre igual (jump cut, mismo fondo): la gemela y TransNet no lo ven,
    # pero los bordes de la persona se reemplazan en UN cuadro -> impulso fuerte + ECR medio suman 1 punto
    if ev_.get("imp", 0) >= 12.0 and 0.15 <= ev_.get("ecr6", 0) < 0.5:
        p += 1.0
    # R4: disolvencia bajo capas quietas (PIP/subtítulo inmóviles bajan la gemela): con `tn_a` sostenido, `tn_s` desde 0,25 vale 1,5
    if ev_.get("tn_a", 0) >= 0.7 and 0.25 <= ev_.get("tn_s", 0) < 0.3:
        p += 0.75
    return p


def capa_sin_corte(ev_):
    """R1 (03-10, _diagnostico-cortes): ni TransNet (< 0,30) ni los bordes (ECR < 0,15) ven un corte -> es una CAPA que entra o sale
    (subtítulo, recuadro chico, animación de placa sobre fondo quieto), no un plano; salvo un escalón CORTO de área grande
    (gemela 3-6 cuadros >= 3 y >= 20 % de la grilla: un insert que entra). Sin TransNet (`--sin-tn`) no se aplica."""
    if "tn_s" not in ev_:
        return False
    if ev_["tn_s"] >= 0.30 or ev_.get("ecr6", 0) >= 0.15:
        return False
    return not (max(ev_.get("gem3", 0), ev_.get("gem6", 0)) >= 3.0 and ev_.get("parfrac", 0) >= 0.20)


def tipo_de(ev_):
    """seco (impulso fuerte, cambio de todo el cuadro) / parcial (cambia una zona compacta) / gradual (sin impulso: mezcla)."""
    if ev_["imp"] < 8.0 and (ev_.get("tn_s", 0) >= 0.15 or ev_["gem6"] >= 2.5 or ev_["gem10"] >= 2.5 or ev_["ecr6"] >= 0.5):
        return "gradual"
    if 0.04 <= ev_["parfrac"] < 0.6:        # cambia menos del 60 % del cuadro (R68: parciales 0,23-0,5; secos >= 0,54, casi todos >= 0,79)
        return "parcial"
    return "seco"


def detectar(video, R=None, modo="confirmado"):
    """-> [{t, tipo: seco|gradual|parcial, confianza 0-1, senales{...}, puntos, fuentes}] ordenado por tiempo.
    modo `confirmado`: puntos >= PUNTOS_MIN; `amplio`: puntos >= PUNTOS_AMPLIO (recall maximo; cada uno trae su confianza)."""
    R = R or rasgos(video)
    S = series(R)
    out = []
    dur = R["n"] / R["fps"]
    for c in candidatos(R, S):
        if c["t"] < T_INICIO or c["t"] > dur - 0.12:      # el primer / ultimo cuadro no son un limite (artefacto de borde)
            continue
        p = puntos(c["ev"])
        if p < (PUNTOS_MIN if modo == "confirmado" else PUNTOS_AMPLIO):
            continue
        if modo == "confirmado" and capa_sin_corte(c["ev"]):
            continue
        out.append({"t": c["t"], "tipo": tipo_de(c["ev"]), "confianza": round(min(p / 4.0, 1.0), 2), "puntos": p, "fuentes": c["fuentes"],
                    "senales": {k: round(v, 2) for k, v in c["ev"].items()}})
    return out


def main(a):
    import argparse
    ap = argparse.ArgumentParser(description="Limites de plano de un video")
    ap.add_argument("video")
    ap.add_argument("--out")
    ap.add_argument("--amplio", action="store_true")
    ap.add_argument("--sin-tn", action="store_true")
    x = ap.parse_args(a)
    t = time.time()
    L = detectar(x.video, R=rasgos(x.video, con_tn=not x.sin_tn), modo="amplio" if x.amplio else "confirmado")
    txt = json.dumps({"video": str(x.video), "segundos": round(time.time() - t, 1), "limites": L}, ensure_ascii=False, indent=1)
    if x.out:
        Path(x.out).write_text(txt, encoding="utf-8")
    else:
        print(txt)


if __name__ == "__main__":
    main(sys.argv[1:])
