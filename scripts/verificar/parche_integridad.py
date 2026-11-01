# -*- coding: utf-8 -*-
"""parche_integridad.py — GATES NO DECLARABLES del parche por ventana (Leandro 07-10: «lo que no debe de ninguna manera pasar
y debes asegurarte es: desfase/bug de corte/recorte y desfase de música»). Todo se compara por ÍNDICE DE CUADRO ENTERO
(0, 1, 2 … n−1 del decodificado): nunca segundos redondeados. Rojo = el parche no se entrega.

    python scripts/verificar/parche_integridad.py --viejo <final_anterior.mp4> --nuevo <final_parchado.mp4> --ventana F0 F1
        [--cambio C0 C1]            cuadros que el parche CAMBIÓ A PROPÓSITO (default: toda la ventana). Los bordes de la
                                    ventana tienen que quedar FUERA de esto para que el solape sea comparable.
        [--edit <proy>/adN/edit]    para la música (job.json) y el AV de la voz (av_nosubs.mp4)
        [--musica <archivo>] [--musica-offset S|auto] [--av <av_nosubs.mp4>] [--lufs -32]
        [--bordes <proy rel. a Downloads> <adN> [--base <prebroll>]]      corre bordes_broll.py (CORTE DESFASADO incluido)
        [--psnr-solape 45] [--sin-audio]

a) CORTES (por cuadro)
   a1  mismo nº de cuadros que el anterior (+ `--delta` sólo si cambió el habla, declarado)
   a2  FUERA de la ventana: cada AU H.264 idéntica byte a byte (el stream se COPIÓ) y cada cuadro decodificado idéntico
       (54×96 gris, igualdad exacta)
   a3  los 3 cuadros de solape a cada lado del empalme (dentro de la ventana, fuera de `--cambio`): PSNR(nuevo, viejo) ≥ umbral
       en luma a resolución completa → ni un cuadro corrido. 01-11: si la ventana es el VIDEO ENTERO (no hay solape posible: hook
       con el cartel de punta a punta) → «a3 alineación»: ningún vecino ±1/±2 le gana al cuadro propio (`alineacion_entera`)
   a4  empalme sin cuadro duplicado ni perdido: diferencia consecutiva en F0−3…F0+3 y F1−3…F1+3 ≈ la del viejo, y ningún par
       idéntico donde el viejo no lo era
   a5  `bordes_broll.py` entero (A-ROLL ASOMA / B-ROLL AUSENTE / CORTE DESFASADO)
b) MÚSICA y VOZ (audio re-mezclado entero)
   b1  la música del final se localiza en el archivo de música por ventanas de 2 s (GCC-PHAT, resolución de muestra): el
       desfase tiene que ser CONSTANTE (±1 ms) en todo el video e igual al declarado (o, con `auto`, al del final anterior)
   b2  nivel de la música −32 LUFS ±1 (estimado por regresión sobre la pista alineada) y degradé final presente
   b3  la VOZ/mezcla del nuevo vs el AV (`av_nosubs.mp4`): desfase 0 ±1 ms en todas las ventanas (sincronía voz↔imagen)
   b4  nuevo vs anterior: mismo desfase 0 ±1 ms por ventana (nada se corrió en la re-mezcla)
c) largo del audio = largo del video (±1 cuadro)
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comun"))
import video_au as VA  # noqa: E402

DL = Path(__file__).resolve().parents[3]
MUSDIR = AQUI.parents[1] / "MUSIC"
FPS = 30
SR = 48000
W, H = 54, 96


# ───────────────────────────────────────────────────────────── video
def leer_gris(video, w=W, h=H):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-an", "-vf", f"scale={w}:{h}:flags=area,format=gray",
                          "-f", "rawvideo", "-"], capture_output=True).stdout
    n = len(raw) // (w * h)
    return np.frombuffer(raw[:n * w * h], np.uint8).reshape(n, h, w)


def leer_cuadros(video, idx, w=270, h=480):
    """Luma de los cuadros `idx` (índices enteros de decodificación) reducida por AREA a w×h (default 1/4: promedia el ruido de
    cuantización de dos codificaciones independientes, que a resolución completa deja el PSNR en ~35 dB aunque el cuadro sea el
    mismo; un cuadro CORRIDO sigue distinguiéndose por el vecino, ver a3)."""
    idx = sorted(set(int(i) for i in idx))
    if len(idx) > 40:
        # 01-11: ffmpeg no arma un `select` con ~100+ términos eq() («Error initializing filters / Cannot allocate memory») →
        # de a 40 (antes devolvía None = «no pude decodificar» en ventanas largas)
        out = {}
        for j in range(0, len(idx), 40):
            parte = leer_cuadros(video, idx[j:j + 40], w, h)
            if parte is None:
                return None
            out.update(parte)
        return out
    sel = "+".join(f"eq(n\\,{i})" for i in idx)
    esc = "" if (w, h) == (1080, 1920) else f"scale={w}:{h}:flags=area,"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-an", "-vf", f"select='{sel}',{esc}format=gray",
                          "-fps_mode", "passthrough", "-f", "rawvideo", "-"], capture_output=True).stdout
    tam = w * h
    n = len(raw) // tam
    if n != len(idx):
        return None
    a = np.frombuffer(raw[:n * tam], np.uint8).reshape(n, h, w).astype(np.float32)
    return {i: a[k] for k, i in enumerate(idx)}


def alineacion_entera(viejo, nuevo, na, R):
    """01-11 a3 cuando la ventana es el VIDEO ENTERO (hook de ~6 s con el cartel de punta a punta: H66-R4 ad2) y por eso no hay
    cuadros de solape: el cambio de texto baja el PSNR por igual contra el cuadro propio y contra los vecinos, pero un CORRIMIENTO
    hace que un vecino gane. Verde = en ningún cuadro muestreado un vecino (±1, ±2) le gana al propio por > 0,3 dB y el propio gana
    en ≥ 50 % de los cuadros no quietos. Medido ad2: correcto 51/56 gana el propio, máx. margen de un vecino 0,00 dB · corrido 1
    cuadro: 0/56, el vecino gana por hasta 23,4 dB."""
    paso = max(3, na // 120)
    ks = list(range(2, na - 2, paso))
    vec = sorted({k + d for k in ks for d in (-2, -1, 0, 1, 2) if 0 <= k + d < na})
    pa, pb = leer_cuadros(viejo, vec), leer_cuadros(nuevo, ks)
    if pa is None or pb is None or not ks:
        R("a3 alineación (ventana = video entero)", False, "no pude decodificar los cuadros")
        return
    gana, mov, malos = 0, 0, []
    for k in ks:
        v0 = psnr(pb[k], pa[k])
        vd = {d: psnr(pb[k], pa[k + d]) for d in (-2, -1, 1, 2) if k + d in pa}
        if all(psnr(pa[k], pa[k + d]) > 50 for d in (-1, 1) if k + d in pa):
            continue                     # cuadro quieto: un corrimiento no se ve
        mov += 1
        d_m, v_m = max(vd.items(), key=lambda x: x[1])
        if v_m > v0 + 0.3:
            malos.append((k, d_m, round(v_m, 1), round(v0, 1)))
        elif v0 > v_m + 0.05:
            gana += 1
    ok = not malos and (mov == 0 or gana >= 0.5 * mov)
    R("a3 alineación (ventana = video entero, sin solape): cada cuadro nuevo se parece más a su cuadro viejo que a los vecinos",
      ok, f"{len(ks)} cuadros muestreados · {mov} con movimiento · el propio gana en {gana}"
      + (f" · CORRIDOS (k, desfase, psnr vecino, psnr propio): {malos[:8]}" if malos else "")
      + (" · todo quieto: un corrimiento no se vería" if mov == 0 else ""))


def psnr(a, b):
    mse = float(np.mean((a - b) ** 2))
    return 99.0 if mse == 0 else 10 * np.log10(255.0 ** 2 / mse)


def gates_video(viejo, nuevo, f0, f1, cambio, delta, psnr_min, R):
    A, B = leer_gris(viejo), leer_gris(nuevo)
    na, nb = len(A), len(B)
    R("a1 cuadros", nb == na + delta, f"viejo {na} · nuevo {nb} · delta declarado {delta}")
    if nb != na + delta:
        return
    # a2 · bit-exacto por AU fuera de la ventana + decodificado idéntico
    _, au_a = VA.leer_au(viejo)
    dn, au_b = VA.leer_au(nuevo)
    da, _ = VA.leer_au(viejo)
    mal_au = []
    for k in list(range(0, f0)) + list(range(f1, na)):
        k2 = k + delta if k >= f1 else k
        if k2 >= len(au_b) or da[au_a[k][0]:au_a[k][1]] != dn[au_b[k2][0]:au_b[k2][1]]:
            mal_au.append(k)
    R("a2 fuera de la ventana: AUs idénticas (stream copiado)", not mal_au,
      f"{na - (f1 - f0)} AUs comparadas; distintas: {mal_au[:12]}")
    fuera = [k for k in range(na) if k < f0 or k >= f1]
    dif = [k for k in fuera if not np.array_equal(A[k], B[k + (delta if k >= f1 else 0)])]
    R("a2 fuera de la ventana: cuadros decodificados idénticos", not dif, f"cuadros distintos fuera: {dif[:12]}")
    # a3 · solape
    c0, c1 = cambio if cambio else (f0, f1)
    sol = [k for k in list(range(f0, min(f0 + 3, f1))) + list(range(max(f1 - 3, f0), f1)) if not (c0 <= k < c1)]
    if not sol and f0 == 0 and f1 == na and delta == 0:
        alineacion_entera(viejo, nuevo, na, R)
    elif not sol:
        R("a3 solape PSNR", False, "los bordes de la ventana caen dentro de lo que se cambió: no hay cuadros de solape comparables")
    else:
        vec = sorted({k + d for k in sol for d in (-2, -1, 0, 1, 2) if 0 <= k + d < na})
        pa, pb = leer_cuadros(viejo, vec), leer_cuadros(nuevo, sol)
        if pa is None or pb is None:
            R("a3 solape PSNR", False, "no pude decodificar los cuadros de solape")
        else:
            val, malos3, det = {}, [], []
            for k in sol:
                v0 = psnr(pb[k], pa[k]); val[k] = v0
                # ni un cuadro corrido: el cuadro nuevo k se parece MÁS al viejo k que a sus vecinos k±1, k±2 (si los vecinos son
                # casi idénticos entre sí —cuadro quieto— un corrimiento no se ve y no se exige)
                for d in (-2, -1, 1, 2):
                    if 0 <= k + d < na and k + d in pa:
                        vd = psnr(pb[k], pa[k + d])
                        quieto = psnr(pa[k], pa[k + d]) > 50
                        if vd >= v0 - 0.05 and not quieto:
                            malos3.append((k, d, round(vd, 1), round(v0, 1)))
                det.append(f"{k}:{v0:.1f}")
            R(f"a3 solape: PSNR ≥ {psnr_min:g} dB (a 1/4 de resolución) y cada cuadro nuevo = su cuadro viejo, no un vecino (cuadros {sol})",
              min(val.values()) >= psnr_min and not malos3,
              " · ".join(det) + (f" · CORRIDOS (k, desfase, psnr vecino, psnr propio): {malos3}" if malos3 else ""))
    # a4 · duplicados / perdidos en el empalme
    def dc(X):
        return np.abs(X[1:].astype(np.int16) - X[:-1].astype(np.int16)).mean(axis=(1, 2))
    da_, db_ = dc(A), dc(B)
    malos, vals = [], []
    for borde in (f0, f1):
        for k in range(max(0, borde - 4), min(len(da_), borde + 3)):
            k2 = k + (delta if k >= f1 else 0)
            if k2 >= len(db_):
                continue
            if c0 <= k < c1 or c0 <= k + 1 < c1:
                continue
            if db_[k2] == 0 and da_[k] > 0:
                malos.append((k, "duplicado"))
            elif abs(db_[k2] - da_[k]) > 1.5 + 0.2 * da_[k]:
                malos.append((k, f"salto {db_[k2]:.2f} vs {da_[k]:.2f}"))
            vals.append(f"{k}:{db_[k2]:.2f}/{da_[k]:.2f}")
    R("a4 empalme sin cuadro duplicado/perdido (dif. consecutiva nuevo/viejo)", not malos,
      (str(malos) if malos else " ".join(vals[:14])))
    # en TODO el nuevo: ningún par idéntico donde el viejo no lo era (fuera de lo cambiado)
    z = [k for k in range(min(len(da_), len(db_))) if db_[k] == 0 and da_[k] > 0 and not (c0 <= k < c1)]
    R("a4 ningún cuadro duplicado nuevo en todo el video", not z, f"pares idénticos nuevos en: {z[:12]}")


# ───────────────────────────────────────────────────────────── audio
def audio_mono(mp4, ss=None, t=None):
    cmd = ["ffmpeg", "-v", "error"]
    cmd += ["-i", str(mp4), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def dur_stream(p, tipo):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", tipo, "-show_entries", "stream=duration",
                        "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.split()
    return float(r[0]) if r else 0.0


def gcc(x, y, maxlag):
    """x = segmento LARGO con `maxlag` muestras de margen a cada lado; y = ventana. Devuelve (desfase en muestras —fraccional—
    de y dentro de x respecto de «centrada» (0 = alineadas), fuerza del pico = pico / mediana). GCC-PHAT 300-9000 Hz."""
    n = 1 << int(np.ceil(np.log2(len(x) + len(y))))
    X, Y = np.fft.rfft(x, n), np.fft.rfft(y, n)
    f = np.fft.rfftfreq(n, 1 / SR)
    G = X * np.conj(Y)
    G = G / (np.abs(G) + 1e-12)
    G[(f < 300) | (f > 9000)] = 0
    cc = np.fft.irfft(G, n)
    lags = np.arange(0, 2 * maxlag + 1)            # y empieza en p ∈ [0, 2·maxlag] dentro de x; centrada = maxlag
    c = cc[lags]
    k = int(np.argmax(np.abs(c)))
    fr = 0.0
    if 0 < k < len(c) - 1:
        a, b, d_ = abs(c[k - 1]), abs(c[k]), abs(c[k + 1])
        d = a - 2 * b + d_
        fr = 0.5 * (a - d_) / d if d else 0.0
    return k - maxlag + fr, float(abs(c[k]) / (np.median(np.abs(cc[:n // 2])) + 1e-12))


def ventanas_lag(x, y, t_ini, t_fin, paso=2.0, maxlag_ms=150, off_y=0.0):
    """para cada ventana de `paso` s de x: lag (ms) de y [con y(t − off_y)] y fuerza. y alineada por su índice."""
    out = []
    ml = int(SR * maxlag_ms / 1000)
    t = t_ini
    while t + paso <= t_fin + 1e-9:
        a = int(round(t * SR)); b = a + int(paso * SR)
        ya, yb = int(round((t - off_y) * SR)) - ml, int(round((t - off_y) * SR)) + int(paso * SR) + ml
        if ya < 0 or yb > len(y) or b > len(x):
            t += paso; continue
        seg_y = np.zeros(b - a + 2 * ml); seg_y[:] = y[ya:yb][:len(seg_y)]
        # x = ventana exacta; y = ventana con margen. lag = posición de x dentro de seg_y − ml
        lag, fuerza = gcc(seg_y, x[a:b], ml)
        out.append((t, lag / SR * 1000, fuerza))
        t += paso
    return out


def gates_audio(viejo, nuevo, edit, musica, mus_off, av, lufs, R, sin_av=False, copiado=False):
    dv, da = dur_stream(nuevo, "v:0"), dur_stream(nuevo, "a:0")
    ok_c = abs(dv - da) <= 1 / FPS + 1e-4
    det_c = f"video {dv:.4f} s · audio {da:.4f} s"
    if not ok_c and copiado:
        # 01-11 (H66-R4 ad1): con el audio COPIADO del entregable (b0) la diferencia de largo, si ya la traía el entregable, NO la
        # puso el parche → verde si los dos largos son los del anterior (se informa; antes: rojo y ruta completa por algo ajeno)
        dvo, dao = dur_stream(viejo, "v:0"), dur_stream(viejo, "a:0")
        if abs(dv - dvo) < 1e-3 and abs(da - dao) < 1e-3:
            ok_c = True
            det_c += f" · ⓘ ya lo traía el entregable anterior (video {dvo:.4f} · audio {dao:.4f}): el parche copió el audio, no lo cambió"
    R("c largo del audio = largo del video (±1 cuadro)", ok_c, det_c)
    xn = audio_mono(nuevo)
    xo = audio_mono(viejo)
    # b4 · nuevo vs anterior
    r4 = ventanas_lag(xn, xo, 0.5, min(len(xn), len(xo)) / SR - 0.2)
    ok4 = [v for v in r4 if v[2] > 6]
    mal4 = [(round(t, 1), round(l, 3)) for t, l, f in ok4 if abs(l) > 1.0]
    R("b4 audio nuevo vs anterior: desfase 0 ±1 ms en cada ventana de 2 s", bool(ok4) and not mal4 and len(ok4) >= 0.7 * len(r4),
      f"{len(ok4)}/{len(r4)} ventanas medibles · peor |lag| {max((abs(l) for _, l, _ in ok4), default=0):.3f} ms · fuera: {mal4[:6]}")
    # b3 · voz vs AV
    if av and Path(av).exists() and not sin_av:
        xa = audio_mono(av)
        r3 = ventanas_lag(xn, xa, 0.5, min(len(xn), len(xa)) / SR - 0.2)
        ok3 = [v for v in r3 if v[2] > 6]
        mal3 = [(round(t, 1), round(l, 3)) for t, l, f in ok3 if abs(l) > 1.0]
        l3 = [l for _, l, _ in ok3]
        const3 = (max(l3) - min(l3)) if l3 else 99
        R("b3 voz/mezcla vs audio del AV (sincronía voz↔imagen): CONSTANTE ±1 ms y dentro de 1 cuadro, en todo el video",
          bool(ok3) and const3 <= 1.0 and max(abs(x) for x in l3) <= 1000 / FPS and len(ok3) >= 0.7 * len(r3),
          f"{len(ok3)}/{len(r3)} ventanas · lag {np.median(l3) if l3 else 0:.3f} ms (1 generación AAC más que el AV ≈ −5 ms) · "
          f"dispersión {const3:.3f} ms")
    # b1/b2 · música
    if not musica:
        R("b1 música", True, "(sin música declarada: no se mide)")
        return
    ym = audio_mono(musica)

    def estimar_offset(x):
        """offset GRUESO de la música (s): en qué instante del video está el 0 del archivo (negativo = adelantada). Correlación de
        ventanas de 3 s del video contra el archivo ENTERO; sirve cuando la música entra tarde (ad5: «entra en Eliminarlo…»)."""
        mejor = None
        for t in np.arange(max(2.0, len(x) / SR * 0.3), len(x) / SR - 3.5, 3.0):
            a = int(t * SR); w = x[a:a + 3 * SR]
            if len(ym) < len(w) + 4:
                continue
            ml = (len(ym) - len(w)) // 2
            lag, f = gcc(ym[:len(w) + 2 * ml], w, ml)
            if mejor is None or f > mejor[1]:
                mejor = (t - (ml + lag) / SR, f)
        return mejor[0] if mejor and mejor[1] > 8 else 0.0
    o_val = estimar_offset(xo) if mus_off == "auto" else (0.0 if mus_off in (None,) else float(mus_off))

    def medir(x):
        # lag medido contra el archivo alineado con el offset (estimado en el final ANTERIOR, o el declarado)
        res = []
        ml = int(SR * 0.150)
        t = 0.5
        paso = 2.0
        while t + paso <= len(x) / SR - 0.2:
            a = int(round(t * SR)); b = a + int(paso * SR)
            o = o_val
            ya = int(round((t - o) * SR)) - ml
            yb = int(round((t - o) * SR)) + int(paso * SR) + ml
            if ya >= 0 and yb <= len(ym):
                lag, f = gcc(ym[ya:yb], x[a:b], ml)
                res.append((t, lag / SR * 1000, f))
            t += paso
        return res
    mn, mo = medir(xn), medir(xo)
    val_n = [(t, l, f) for t, l, f in mn if f > 6]
    if not val_n:
        R("b1 música localizada en el archivo", False, "ninguna ventana con pico claro: no pude medir el desfase (¿offset declarado mal?)")
        return
    # offset medido = (declarado) + lag(ms); constante ±1 ms
    lags = np.array([l for _, l, _ in val_n])
    spread = float(lags.max() - lags.min())
    ref = float(np.median([l for _, l, f in mo if f > 6])) if any(f > 6 for _, _, f in mo) else 0.0
    declarado = 0.0 if mus_off == "auto" else None
    Rok = spread <= 1.0
    detalle = (f"{len(val_n)}/{len(mn)} ventanas con pico · desfase por ventana {lags.round(3).tolist()[:16]} ms · "
               f"dispersión {spread:.3f} ms")
    R("b1 música: desfase CONSTANTE ±1 ms en todo el video", Rok, detalle)
    med = float(np.median(lags))
    # El residual ABSOLUTO no es 0: cada generación AAC + loudnorm del pipeline mueve el audio ~5 ms (medido: −4,98 ms por
    # generación; ad4 final = −9,96 ms contra el archivo). Lo que no puede pasar es que el parche lo CAMBIE: igual al del
    # final anterior ±1 ms (y constante ±1 ms en todo el video, arriba). Offset grueso declarado = alineación, no tolerancia.
    R(f"b1 música: igual a la del final anterior (±1 ms) — offset de la pista {o_val:+.4f} s",
      abs(med - ref) <= 1.0, f"nuevo {med:.3f} ms · anterior {ref:.3f} ms (residual contra el offset de la pista)")
    R("b1 música: residual absoluto dentro de 1 cuadro (33 ms)", abs(med) <= 1000 / FPS, f"{med:.3f} ms")
    # b2 · nivel y degradé: la música del final se estima por regresión sobre el archivo alineado (la voz no correlaciona).
    # El estimador tiene un sesgo propio (≈ −2 dB medido sobre ad4), por eso el nivel se COMPARA contra el mismo estimador
    # aplicado al AV (build: música a −32 LUFS exactos) y al final anterior: |Δ| ≤ 1 LU. Y el degradé: amplitud proyectada
    # en los últimos 0,35 s ≤ 55 % de la del cuerpo.
    o = o_val

    def nivel(x, lag_ms):
        sh = int(round(lag_ms / 1000 * SR))
        D = len(x) / SR

        def proy(t0, t1):
            a, b = int(t0 * SR), int(t1 * SR)
            ya = int(round((t0 - o) * SR)) + sh; yb = ya + (b - a)
            if ya < 0 or yb > len(ym) or b > len(x):
                return None
            m = ym[ya:yb]
            return float(np.dot(x[a:b], m) / (np.sqrt(np.dot(m, m)) + 1e-12)), float(np.dot(x[a:b], m) / (np.dot(m, m) + 1e-12))
        cuerpo = [p for p in (proy(t, t + 2) for t in np.arange(max(1.0, o + 1.0), D - 4, 2.0)) if p]
        if not cuerpo:
            return None
        gm = float(np.median([g for _, g in cuerpo])); pm = float(np.median([abs(p) for p, _ in cuerpo]))
        a0 = max(0, int(o * SR) + sh)
        seg = ym[a0:a0 + int((D - o) * SR)] * gm
        tmp = Path(tempfile.mkdtemp()) / "m.wav"
        raw = (np.clip(seg, -1, 1) * 32767).astype("<i2").tobytes()
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "pipe:0", str(tmp)],
                       input=raw, capture_output=True)
        e = subprocess.run(["ffmpeg", "-nostats", "-i", str(tmp), "-af", "ebur128", "-f", "null", "-"],
                           capture_output=True, text=True).stderr
        mm = re.findall(r"I:\s+(-?[\d.]+) LUFS", e)
        tmp.unlink(missing_ok=True)
        fin = proy(D - 0.4, D - 0.05)
        return {"I": float(mm[-1]) if mm else None, "g": gm, "fin": (abs(fin[0]) / pm) if (fin and pm) else None}
    nn, no = nivel(xn, med), nivel(xo, ref)
    na_ = None
    if av and Path(av).exists() and not sin_av:
        xa2 = audio_mono(av)
        ma = [(t, l, f) for t, l, f in medir(xa2) if f > 6]
        if ma:
            na_ = nivel(xa2, float(np.median([l for _, l, _ in ma])))
    if nn and nn["I"] is not None:
        refs = [(n, v) for n, v in (("final anterior", no), ("AV", na_)) if v and v["I"] is not None]
        ok = all(abs(nn["I"] - v["I"]) <= 1.0 for _, v in refs)
        R(f"b2 nivel de la música ≈ {lufs:g} LUFS ±1 (nuevo vs mismo estimador sobre {', '.join(n for n, _ in refs)})", ok and bool(refs),
          f"nuevo {nn['I']:.1f} · " + " · ".join(f"{n} {v['I']:.1f}" for n, v in refs) + f" LUFS (estimador con sesgo propio; ref. nominal {lufs:g})")
        if nn["fin"] is not None:
            R("b2 degradé final de la música presente", nn["fin"] < 0.55,
              f"amplitud en los últimos 0,35 s = {nn['fin']:.2f} × la del cuerpo" + (f" (anterior {no['fin']:.2f})" if no and no['fin'] is not None else ""))


def audio_identico(viejo, nuevo):
    """(ok, detalle): los paquetes de audio de `nuevo` son los de `viejo` byte a byte (mismo nº, mismo tamaño, mismo contenido)."""
    import av as pyav
    def pk(f):
        c = pyav.open(str(f))
        out = [bytes(p) for p in c.demux(c.streams.audio[0]) if p.size]
        c.close()
        return out
    pv, pn = pk(viejo), pk(nuevo)
    if len(pv) != len(pn):
        return False, f"paquetes {len(pv)} (anterior) ≠ {len(pn)} (nuevo)"
    dist = [i for i, (x, y) in enumerate(zip(pv, pn)) if x != y]
    return not dist, f"{len(pv)} paquetes AAC comparados · distintos: {dist[:8]}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--viejo", required=True); ap.add_argument("--nuevo", required=True)
    ap.add_argument("--ventana", nargs=2, type=int, required=True)
    ap.add_argument("--cambio", nargs=2, type=int)
    ap.add_argument("--delta", type=int, default=0)
    ap.add_argument("--edit"); ap.add_argument("--musica"); ap.add_argument("--musica-offset", default=None)
    ap.add_argument("--av"); ap.add_argument("--lufs", type=float, default=-32.0)
    ap.add_argument("--bordes", nargs=2); ap.add_argument("--base")
    ap.add_argument("--psnr-solape", type=float, default=37.0,
                    help="PSNR mínimo (luma, a 1/4 de resolución) del solape; 37 = piso medido (ad4: 39,3-40,4 entre una ventana de 3 "
                         "codificaciones y vecinos de 5-6); el control que NO deja pasar un corrimiento es el del cuadro vecino")
    ap.add_argument("--sin-audio", action="store_true")
    ap.add_argument("--audio-copiado", action="store_true",
                    help="(19-10) el parche COPIÓ los paquetes de audio del entregable anterior: exige que sean idénticos byte a byte (b0)")
    ap.add_argument("--sin-musica", action="store_true",
                    help="(19-10) entregable SIN música (voz FV4 sola, `-sinmusica`): b1/b2 no aplican; el audio se verifica con b0/b3/b4")
    a = ap.parse_args()
    res = []

    def R(nombre, ok, detalle=""):
        res.append((nombre, bool(ok), detalle))
        print(f"   {'verde' if ok else 'ROJO '}  {nombre} — {detalle}")
    f0, f1 = a.ventana
    print(f"== parche_integridad · ventana cuadros [{f0}, {f1}) · {a.nuevo}")
    gates_video(a.viejo, a.nuevo, f0, f1, tuple(a.cambio) if a.cambio else None, a.delta, a.psnr_solape, R)
    if a.bordes:
        def bordes(video):
            cmd = [sys.executable, str(AQUI / "bordes_broll.py"), a.bordes[0], a.bordes[1], "--video", str(video)]
            if a.base:
                cmd += ["--base", a.base]
            r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
            return r, {l.strip() for l in r.stdout.splitlines() if l.strip().startswith("!!")}
        rn, malos_n = bordes(a.nuevo)
        # lo que el gate ya marcaba en el entregable ANTERIOR (fuera de lo que el parche tocó) no lo causó el parche: se informa
        # aparte; un problema NUEVO de bordes es rojo sin declaración posible
        ro, malos_o = bordes(a.viejo) if malos_n else (None, set())
        nuevos = sorted(malos_n - malos_o)
        previos = sorted(malos_n & malos_o)
        R("a5 bordes_broll (A-ROLL ASOMA / AUSENTE / CORTE DESFASADO): nada NUEVO respecto del entregable anterior",
          not nuevos and (rn.returncode == 0 or bool(previos)),
          (f"NUEVOS: {nuevos[:4]}" if nuevos else "verde") + (f" · ⚠ {len(previos)} ya estaban en el anterior (no los causó el parche; "
                                                            f"arreglarlos por la ruta de la pieza): {[p[:110] for p in previos[:3]]}" if previos else ""))
    musica, mo, lufs = a.musica, a.musica_offset, a.lufs
    if a.edit and not musica:
        try:
            j = json.loads((Path(a.edit) / "job.json").read_text(encoding="utf-8"))
            if j.get("music"):
                musica = str(MUSDIR / j["music"]); lufs = float(j.get("music_lufs", lufs))
        except Exception:
            pass
    av = a.av or (str(Path(a.edit) / "av_nosubs.mp4") if a.edit else None)
    if a.sin_musica:
        musica = None
    if a.audio_copiado and not a.sin_audio:
        ok0, det0 = audio_identico(a.viejo, a.nuevo)
        R("b0 audio del nuevo = el del anterior, paquete por paquete (el parche lo copió; no se re-mezcló)", ok0, det0)
    if not a.sin_audio:
        gates_audio(a.viejo, a.nuevo, a.edit, musica, mo, av, lufs, R,
                    copiado=bool(a.audio_copiado and res and any(r[0].startswith("b0") and r[1] for r in res)))
    rojos = [r for r in res if not r[1]]
    print(f"== {'ROJO: ' + str(len(rojos)) + ' control(es) — NO se entrega el parche' if rojos else 'VERDE: ' + str(len(res)) + ' controles'}")
    sys.exit(1 if rojos else 0)


if __name__ == "__main__":
    main()
