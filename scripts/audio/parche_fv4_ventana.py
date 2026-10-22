"""parche_fv4_ventana.py - el FV4 (voz aislada) se come una FRICATIVA ("nés" de "Tenés" en MADRE ad6): en una ventana
[t0, t1] del entregable se usa el audio CRUDO (sin FV4) del clip fuente, con el mismo nivel y crossfade corto en los bordes.

    python scripts/audio/parche_fv4_ventana.py <PROYECTO> <adN> <clip.mp4> <t0> <t1> [--xf 0.008] [--aplicar]

  <clip.mp4> = el crudo de la toma (p. ej. ad6/05.mp4); t0 t1 = segundos del ENTREGABLE (salida).
  Sin --aplicar sólo mide (offset salida->crudo por correlación, ganancia, energía antes/después).
  Con --aplicar: respalda edit/spine.wav y edit/av_nosubs.mp4 en edit/_old/pre-parche-fv4/, reescribe spine.wav (voz) y
  suma el MISMO delta de voz al audio mezclado de av_nosubs.mp4 (la música y su offset NO se tocan; video por stream copy).
  Después: editar.py <T> <adN> --desde subs --hasta fx --seguir y el cierre.
"""
import sys, subprocess, wave, shutil, tempfile, os
from pathlib import Path
import numpy as np

SR = 48000


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def leer_wav(p):
    w = wave.open(str(p))
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    return (x.reshape(-1, w.getnchannels()).mean(1) if w.getnchannels() > 1 else x), w.getparams()


def decodificar(src, dst):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vn", "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", str(dst)], check=True)


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    xf = float(sys.argv[sys.argv.index("--xf") + 1]) if "--xf" in sys.argv else 0.008
    for fl in ("--xf", "--offset"):
        if fl in sys.argv: a.remove(sys.argv[sys.argv.index(fl) + 1])
    proy, ad, clip, t0, t1 = a[0], a[1], Path(a[2]), float(a[3]), float(a[4])
    P = Path(proy) if Path(proy).is_absolute() else _dlx(proy, True)
    E = P / ad / "edit"
    tmp = Path(tempfile.mkdtemp())
    crudo = tmp / "crudo.wav"; decodificar(clip, crudo)
    raw, _ = leer_wav(crudo)
    voz, params = leer_wav(E / "spine.wav")
    # offset salida->crudo: correlación sobre la voz que el FV4 sí conserva (alrededor de la ventana)
    a0, a1 = int((t0 - 0.12) * SR), int((t1 + 0.20) * SR)
    seg = voz[a0:a1]
    # búsqueda: offset = t_salida - t_crudo, el crudo del clip empieza en algún punto: probamos con xcorr FFT
    n = len(seg)
    sub = raw[: min(len(raw), int(12 * SR))]
    corr = np.fft.irfft(np.fft.rfft(sub, len(sub) + n) * np.conj(np.fft.rfft(seg, len(sub) + n)))
    # el motor corta la toma cerca de su `start`: el offset salida->crudo es ~(inicio de la toma en la salida − start); se busca ±0,3 s
    # de la estimación --offset (default: lo que dé el pico global)
    if "--offset" in sys.argv:
        est = float(sys.argv[sys.argv.index("--offset") + 1]); lo = int((a0 / SR - est - 0.3) * SR); hi = int((a0 / SR - est + 0.3) * SR)
        # el FV4 deforma la forma de onda (el pico de la onda cae ~47 ms corrido, medido): se alinea por ENVOLVENTE (5 ms)
        ker = np.ones(int(0.005 * SR)) / int(0.005 * SR)
        env = lambda y: np.convolve(np.abs(y), ker, "same")
        es, er = env(seg), env(raw[: len(sub)])
        ce = np.fft.irfft(np.fft.rfft(er, len(er) + n) * np.conj(np.fft.rfft(es, len(er) + n)))
        k = lo + int(np.argmax(ce[lo:hi]))
        corr = ce
    else:
        k = int(np.argmax(np.abs(corr[: len(sub)])))   # posición en el crudo donde calza seg
    src0 = k                                       # muestra del crudo que corresponde a salida a0
    off = a0 - src0                                # salida = crudo + off (muestras)
    if "--fijo" in sys.argv and "--offset" in sys.argv:   # offset medido por ATAQUES (la onda del FV4 no calza con la cruda)
        off = int(round(float(sys.argv[sys.argv.index("--offset") + 1]) * SR))
    i0, i1 = int(t0 * SR), int(t1 * SR)
    cr = raw[i0 - off: i1 - off]
    # ganancia: mínimos cuadrados en los bordes donde el FV4 conserva la voz
    bordes = [(int((t0 - 0.10) * SR), i0), (i1, int((t1 + 0.12) * SR))]
    num = den = 0.0
    for b0, b1 in bordes:   # ganancia por energía (la fase del FV4 no calza con la cruda)
        v = voz[b0:b1]; r = raw[b0 - off: b1 - off]
        num += float((v * v).sum()); den += float((r * r).sum())
    g = (num / den) ** 0.5
    n_xf = int(xf * SR)
    w = np.ones(i1 - i0); ramp = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, n_xf))
    w[:n_xf] = ramp; w[-n_xf:] = ramp[::-1]
    nuevo = voz.copy(); nuevo[i0:i1] = voz[i0:i1] * (1 - w) + cr * g * w
    def db(x): return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
    print(f"offset salida-crudo {off / SR:.4f} s (corr pico {abs(corr[k]):.1f}) · ganancia {g:.3f} · energía ventana: FV4 {db(voz[i0:i1]):.1f} dB · crudo {db(raw[i0 - off:i1 - off]):.1f} dB · nuevo {db(nuevo[i0:i1]):.1f} dB")
    if "--aplicar" not in sys.argv:
        return
    bak = E / "_old" / "pre-parche-fv4"; bak.mkdir(parents=True, exist_ok=True)
    for f in ("spine.wav", "av_nosubs.mp4"):
        if not (bak / f).exists(): shutil.copy2(E / f, bak / f)
    delta = nuevo - voz
    pcm = np.clip(nuevo * 32768, -32768, 32767).astype(np.int16)
    with wave.open(str(E / "spine.wav"), "wb") as o:
        o.setparams(params); o.writeframes(pcm.tobytes())
    # audio mezclado: ganancia de la voz dentro de la mezcla (regresión en los bordes) + delta
    avn = tmp / "avn.wav"; decodificar(bak / "av_nosubs.mp4", avn)
    mix, _ = leer_wav(avn)
    # la voz dentro de la mezcla llega corrida unas muestras (retardo del AAC/filtros: 239 muestras = 5 ms en ad6): se mide
    seg0, seg1 = int(26.0 * SR) if t0 > 27 else int((t0 - 1.0) * SR), int((t1 + 1.0) * SR)
    s = voz[seg0:seg1]; sg = mix[seg0 - 4000: seg1 + 4000]
    cc = np.fft.irfft(np.fft.rfft(sg, len(sg) + len(s)) * np.conj(np.fft.rfft(s, len(sg) + len(s))))
    lag = int(np.argmax(np.abs(cc[:8000]))) - 4000
    num = den = 0.0
    for b0, b1 in bordes:
        num += float((mix[b0 + lag: b1 + lag] * voz[b0:b1]).sum()); den += float((voz[b0:b1] ** 2).sum())
    kmix = num / den
    mix2 = mix.copy()
    d = delta[: len(mix) - lag] * kmix
    mix2[lag: lag + len(d)] += d
    print(f"retardo de la voz en la mezcla {lag} muestras")
    print(f"ganancia voz en la mezcla {kmix:.3f}")
    out_wav = tmp / "mix2.wav"
    with wave.open(str(out_wav), "wb") as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR)
        o.writeframes(np.clip(mix2 * 32768, -32768, 32767).astype(np.int16).tobytes())
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(bak / "av_nosubs.mp4")], capture_output=True, text=True).stdout.strip()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(bak / "av_nosubs.mp4"), "-i", str(out_wav), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", dur, str(E / "av_nosubs.mp4")], check=True)
    print("OK: spine.wav y av_nosubs.mp4 parchados (respaldo en", bak, ")")


if __name__ == "__main__":
    main()
