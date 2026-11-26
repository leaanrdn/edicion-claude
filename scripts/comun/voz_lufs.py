# -*- coding: utf-8 -*-
"""voz_lufs.py — el MISMO LUFS de la voz en TODA mezcla que parte de `spine.wav` (25-11, Leandro: «los a-rolls deben tener
siempre el MISMO LUFS»). UNA sola copia de la cadena de voz y de música del motor; nadie la vuelve a escribir.

Nació sacando estas funciones de `~/.claude/skills/edicion-aroll/build.py` (no se puede importar build.py: al importarlo
lee `sys.argv[1]` como job y crea carpetas). Consumidores (nombrarlos al tocar algo de acá):
  · `build.py` (igualar_lufs_toma por toma + music_mux)
  · `scripts/componer/musica_cambiar.py` · `pausa_sfx.py` · `marco_pip.py` · `pegar_hook_solovoz.py`
  · `scripts/audio/voz_fv4_en_base.py` · `ruido_ventana.py` (sólo la música)

⛔ POR QUÉ. Los scripts de corrección re-mezclaban desde `spine.wav` con su PROPIA copia del `loudnorm` dinámico de una
pasada (un AGC de ventanas de 3 s): sobre un spine ya igualado por toma volvía a separar las tomas 0,3-0,4 LU (H80 ad2).
La voz va con ganancia LINEAL fija + `LIMITADOR` (sólo picos) → las tomas quedan como las dejó el spine.
"""
import re
import subprocess
import sys
from pathlib import Path

VOX_I = -14.0                                            # objetivo de la voz (integrado EBU R128)
VOX_TP = -1.5
VOX = "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000"    # la cadena VIEJA: sólo de respaldo si no hay voz medible
# `latency=1` compensa la anticipación del alimiter: 0 muestras de desfase y el mismo largo (medido 25-11).
LIMITADOR = f"alimiter=limit={10 ** (VOX_TP / 20):.4f}:attack=5:release=50:level=false:latency=1"


def _run(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        print("ERR:", r.stderr[-1400:])
        sys.exit(1)
    return r


def lufs_integrado(p):
    """(LUFS integrado, pico de muestra dBFS) de un archivo; (None, None) si no hay voz medible (= `prefijo_sufijo.lufs`).
    ⚠ `ebur128` imprime el integrado con UN decimal: la resolución es 0,1 LU."""
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(p), "-vn", "-af", "ebur128=peak=sample", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    i = re.findall(r"I:\s+(-?\d+\.\d+) LUFS", r.stderr)
    pk = re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", r.stderr)
    I = float(i[-1]) if i else None
    return (None if I is None or I <= -69.9 else I), (float(pk[-1]) if pk and pk[-1] != "-inf" else None)


def igualar_lufs_toma(wav, ref=VOX_I, vueltas=3):
    """Lleva `wav` (una toma del spine) a `ref` LUFS integrado — ganancia lineal + `LIMITADOR`, medido DESPUÉS del
    limitador —, en el lugar. -> (dB aplicados, LUFS final) o None si no hay voz medible / `ref` None (= apagado)."""
    if ref is None:
        return None
    I, _ = lufs_integrado(wav)
    if I is None:
        return None
    wav = Path(wav)
    src = wav.with_name(wav.stem + "_prelufs.wav")
    wav.replace(src)
    g = float(ref) - I
    for _ in range(vueltas):
        _run(["ffmpeg", "-y", "-i", str(src), "-af", f"volume={g:.3f}dB,{LIMITADOR}", "-c:a", "pcm_s16le", "-ac", "1",
              "-ar", "48000", str(wav)])
        I, _ = lufs_integrado(wav)
        if I is None or abs(float(ref) - I) < 0.05:
            break
        g += float(ref) - I
    src.unlink()
    return g, I


def vox_lineal(ain, I_obj=VOX_I):
    """Filtro de la VOZ total: mide el integrado de `ain` y devuelve ganancia fija a `I_obj` + `LIMITADOR`
    (determinístico, sin bombeo; con las tomas ya a −14, ganancia ≈ 0). Sin voz medible → el `VOX` de siempre."""
    I, _ = lufs_integrado(ain)
    if I is None:
        return VOX
    return f"volume={I_obj - I:.3f}dB,{LIMITADOR},aresample=48000"


def _dur(p):
    for _ in range(4):
        s = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                           capture_output=True, text=True).stdout.strip()
        if s:
            return float(s)
    raise RuntimeError(f"ffprobe no dio duración: {p}")


def fin_audible(p, umbral="-50dB", minimo=0.3):
    """✅ 04-10: el último instante AUDIBLE de una pista (silencedetect −50 dB): si el archivo termina en silencio,
    el degradé tiene que terminar donde termina el SONIDO, no en el último cuadro del archivo — si no, el fade
    cae sobre el silencio y no se oye (IMPREVISTOS «Música más corta: el degradé no se oye»)."""
    total = _dur(p)
    try:
        r = subprocess.run(["ffmpeg", "-v", "info", "-nostats", "-i", str(p), "-vn", "-ac", "1",
                            "-af", f"silencedetect=n={umbral}:d={minimo}", "-f", "null", "-"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        ini = [float(x) for x in re.findall(r"silence_start:\s*(-?[\d.]+)", r.stderr)]
        fin = [float(x) for x in re.findall(r"silence_end:\s*(-?[\d.]+)", r.stderr)]
    except Exception:
        return total
    if not ini:
        return total
    if len(fin) < len(ini) or fin[-1] >= total - 0.1:
        return max(0.5, min(total, ini[-1]))
    return total


def musica_cadena(musica, adur, lufs=-31, fade_s=3.0, desde=0.0):
    """Filtro de la MÚSICA (sin etiquetas de entrada/salida) = build.py::music_mux: recorte al largo de la voz, mono 48 k,
    `loudnorm` a `lufs` (la música SÍ sigue dinámica: es una cama), fade-in 0,5 s; si la pista es más corta que el video
    (Leandro 03-10) suena UNA vez con degradé de `fade_s` hasta su fin AUDIBLE, si no, degradé de 2 s al final;
    `desde` (24-11, job `music_desde`) = segundo en que entra la música. -> (filtro, corta: bool, fin)."""
    D = max(0.0, float(desde or 0))
    fin, fd = adur, 2.0
    aud = fin_audible(musica)
    corta = aud + D < adur - 0.05
    if corta:
        fin, fd = aud + D, float(fade_s)
    af = (f"atrim=0:{max(0.1, adur - D):.3f},asetpts=N/SR/TB,aformat=sample_rates=48000:channel_layouts=mono,"
          f"loudnorm=I={lufs}:TP=-2.0:LRA=11,aresample=48000,afade=t=in:st=0:d=0.5,afade=t=out:st={max(0, fin - D - fd):.3f}:d={fd:.3f}"
          f"{f',adelay={int(D * 1000)}:all=1' if D > 0 else ''}")
    return af, corta, fin


def musica_de_job(J, musdir, adur, lufs_default=-31):
    """(ruta, filtro, corta, fin) de la música del job (`music`, `music_lufs`, `music_fade_s`, `music_desde`); None sin música."""
    if not J.get("music"):
        return None
    m = Path(musdir) / J["music"]
    af, corta, fin = musica_cadena(m, adur, J.get("music_lufs", lufs_default), J.get("music_fade_s", 3.0),
                                   J.get("music_desde", 0))
    return m, af, corta, fin
