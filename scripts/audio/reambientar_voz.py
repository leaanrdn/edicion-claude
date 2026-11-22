"""reambientar_voz.py — mete una voz convertida (RVC) en el AMBIENTE del audio original.

Paso 3 de la cadena «voz de otro en el mismo lugar» (22-11, Leandro):
  1. aislar_voz.py original --motor voz --resto   -> voz seca + resto (ambiente)
  2. RVC sobre la voz seca                          -> voz convertida (seca)
  3. ESTE script: copia el color de micrófono (EQ) y el volumen de la voz original,
     le pone una sala chica (reverb) y mezcla el resto por debajo.

Uso:
  .venv-voz/Scripts/python.exe scripts/audio/reambientar_voz.py \
      --ref voz_original_seca.wav --voz voz_convertida.wav --resto resto.wav --out final.wav
  [--sala 0.30] (RT60 en s; 0 = sin reverb)  [--humedo 0.12]  [--resto-db 0]
"""
import argparse
from math import gcd

import numpy as np
import soundfile as sf
from scipy import signal

SR = 44100


def leer(ruta):
    x, sr = sf.read(ruta, always_2d=True)
    x = x.mean(axis=1)
    if sr != SR:
        g = gcd(sr, SR)
        x = signal.resample_poly(x, SR // g, sr // g)
    return x.astype(np.float64)


def espectro(x):
    f, p = signal.welch(x, SR, nperseg=4096)
    return f, np.sqrt(p) + 1e-12


def suavizar_octava(f, mag, fraccion=3):
    out = np.empty_like(mag)
    for i, fc in enumerate(f):
        if fc <= 0:
            out[i] = mag[i]
            continue
        lo, hi = fc * 2 ** (-1 / (2 * fraccion)), fc * 2 ** (1 / (2 * fraccion))
        m = (f >= lo) & (f <= hi)
        out[i] = np.sqrt(np.mean(mag[m] ** 2))
    return out


def igualar_eq(voz, ref, tope_db=12.0):
    f, mv = espectro(voz)
    _, mr = espectro(ref)
    g = suavizar_octava(f, mr) / suavizar_octava(f, mv)
    gdb = np.clip(20 * np.log10(g), -tope_db, tope_db)
    gdb[f < 60] = np.minimum(gdb[f < 60], 0)  # no inflar graves bajo la voz
    fir = signal.firwin2(2047, f / (SR / 2), 10 ** (gdb / 20))
    return signal.fftconvolve(voz, fir, mode="same")


def rms_activo(x):
    win = int(0.05 * SR)
    e = np.sqrt(np.convolve(x ** 2, np.ones(win) / win, mode="same"))
    act = e > (e.max() * 0.1)
    return np.sqrt(np.mean(x[act] ** 2)) if act.any() else np.sqrt(np.mean(x ** 2))


def calcar_tiempos(voz, ref, umbral_db=-40.0, margen=0.02, fundido=0.01):
    """Silencia la voz convertida donde la original calla: cada palabra empieza y
    termina donde la original (RVC deja colas de hasta +70 ms, medido 22-11)."""
    n = int(0.01 * SR)
    e = np.sqrt(np.convolve(ref ** 2, np.ones(n) / n, mode="same"))
    act = (20 * np.log10(e / e.max() + 1e-12) > umbral_db).astype(float)
    m = int(margen * SR)
    act = np.convolve(act, np.ones(2 * m + 1), mode="same") > 0
    f = int(fundido * SR)
    mascara = np.convolve(act.astype(float), np.hanning(2 * f + 1) / np.hanning(2 * f + 1).sum(), mode="same")
    return voz * mascara


def seguir_envolvente(voz, ref, holgura_db=3.0, ventana=0.01, suavizado=0.012):
    """La convertida nunca suena más fuerte que la original (+holgura) en el mismo
    instante: sus ataques y caídas siguen a los de la original (corta las colas de RVC)."""
    n = int(ventana * SR)
    k = np.ones(n) / n
    er = np.sqrt(np.convolve(ref ** 2, k, mode="same"))
    ev = np.sqrt(np.convolve(voz ** 2, k, mode="same"))
    g = np.clip(er * 10 ** (holgura_db / 20) / np.maximum(ev, 1e-9), 0, 1)
    s = int(suavizado * SR)
    h = np.hanning(2 * s + 1)
    g = np.convolve(g, h / h.sum(), mode="same")
    return voz * g


def sala(rt60, semilla=7):
    n = int(rt60 * 1.2 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(semilla)
    ir = rng.standard_normal(n) * np.exp(-6.9 * t / rt60)
    b, a = signal.butter(2, [200 / (SR / 2), 6000 / (SR / 2)], btype="band")
    ir = signal.lfilter(b, a, ir)
    ir[: int(0.008 * SR)] *= np.linspace(0, 1, int(0.008 * SR))  # pre-delay suave
    return ir / np.sqrt(np.sum(ir ** 2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", required=True, help="voz original aislada (seca)")
    ap.add_argument("--voz", required=True, help="voz convertida por RVC")
    ap.add_argument("--resto", help="ambiente que sacó aislar_voz --resto")
    ap.add_argument("--out", required=True)
    ap.add_argument("--sala", type=float, default=0.30, help="RT60 en s (0 = sin reverb)")
    ap.add_argument("--humedo", type=float, default=0.12)
    ap.add_argument("--resto-db", type=float, default=0.0)
    ap.add_argument("--sin-calcar", action="store_true", help="no recortar a los tiempos de la original")
    ap.add_argument("--holgura", type=float, default=0.0, help="dB que la convertida puede pasar a la original")
    a = ap.parse_args()

    ref, voz = leer(a.ref), leer(a.voz)
    n = len(ref)
    voz = np.pad(voz, (0, max(0, n - len(voz))))[:n]

    if not a.sin_calcar:
        voz = calcar_tiempos(voz, ref)
    voz = igualar_eq(voz, ref)
    voz *= rms_activo(ref) / max(rms_activo(voz), 1e-9)
    if not a.sin_calcar:
        voz = seguir_envolvente(voz, ref, holgura_db=a.holgura)
        voz *= rms_activo(ref) / max(rms_activo(voz), 1e-9)
    if a.sala > 0:
        mojada = signal.fftconvolve(voz, sala(a.sala))[:n]
        mojada *= rms_activo(voz) / max(rms_activo(mojada), 1e-9)
        voz = voz * (1 - a.humedo) + mojada * a.humedo
    if a.resto:
        r = leer(a.resto)
        r = np.pad(r, (0, max(0, n - len(r))))[:n]
        voz = voz + r * 10 ** (a.resto_db / 20)

    pico = np.abs(voz).max()
    if pico > 0.98:
        voz *= 0.98 / pico
    sf.write(a.out, voz.astype(np.float32), SR)
    print(f"OK -> {a.out} ({n / SR:.2f} s, pico {20 * np.log10(max(pico, 1e-9)):.1f} dBFS)")


if __name__ == "__main__":
    main()
