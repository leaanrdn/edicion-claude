# -*- coding: utf-8 -*-
"""audio_agregado.py — ¿el entregable lleva audio que NO es la voz ni lo declarado (un tono, un pitido, el audio propio de un b-roll)?

    python scripts/verificar/audio_agregado.py <TANDA> <pieza> [--umbral-tono 15] [--db-residuo -30]
    python scripts/verificar/audio_agregado.py FOUNDER/FOUNDER-CUERPO-H68-DD ad1

Nació el 28-10 (H68-DD ad1, editor): la ficha de todo CUERPO FOUNDER dice «sin tono de tinnitus y ningún b-roll suena con un tono propio»
(en H67 se coló en #7/#10) y no había cómo comprobarlo sin abrir el audio a mano. Comparar contra `edit/spine.wav` NO sirve: el procesado
del fx deja un residuo de ~−12 dB de la voz en todas partes.

Cómo mide (todo en mono 16 kHz, hasta `timeline.out_end`):
  1. RESIDUO: entregable − `edit/_sonido_broll_base.mp4` (el audio de ANTES de `sonido_broll`), alineado por correlación cruzada (0-12 s) y
     con UNA ganancia por mínimos cuadrados. Por ventana de 0,5 s, si el residuo queda a más de `--db-residuo` dB (default −30) bajo la voz es
     audio agregado; sólo se acepta dentro de una ventana de `edit/_sonido_broll.json` (±0,6 s: ambiente, ruido blanco, tinnitus declarado).
  2. TONOS: bin espectral ESTABLE ≥ 0,3 s con prominencia > `--umbral-tono` dB (default 15) sobre su entorno, en el entregable y en el
     residuo. Un tono que también está en `edit/spine.wav` (la voz sola: vocal sostenida, armónico) se descarta como voz. Control positivo
     interno: el mismo detector tiene que ver un seno de 4 kHz a −26 dBFS agregado; si no lo ve, el resultado vale «NO VERIFICADO».
     01-11: un tono que es la LÍNEA de un tinnitus DECLARADO en `_sonido_broll.json` (±60 Hz de sus `lineas_hz`: 4 kHz, o el grillo
     4,6/6,3 kHz) y cae DENTRO de su ventana (±0,6 s) se acepta (antes era rojo aunque estuviera declarado); fuera de ella sigue rojo.
Sale 1 si hay residuo fuera de lo declarado o un tono que no es la voz. Sólo lee; no escribe nada.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
SR = 16000
NFFT, HOP = 4096, 1024


def _dlx(n):
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, True)


def audio(path, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    if dur:
        cmd[3:3] = ["-t", f"{dur:.3f}"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32)


def alinear(a, b):
    """retardo (muestras) y signo de máxima correlación cruzada en los primeros 12 s, ±1,5 s."""
    k0 = min(int(12 * SR), len(a), len(b))
    L = 1 << int(np.ceil(np.log2(2 * k0)))
    cc = np.fft.irfft(np.fft.rfft(a[:k0], L) * np.conj(np.fft.rfft(b[:k0], L)), L)
    mx = int(1.5 * SR)
    cand = np.concatenate([cc[:mx + 1], cc[-mx:]])
    i = int(np.argmax(np.abs(cand)))
    return (i if i <= mx else i - (2 * mx + 1)), (1 if cand[i] > 0 else -1)


def tonos(x, umbral):
    """[(t0, t1, hz, prominencia)] de bins estables >= 0,3 s entre 300 y 7500 Hz."""
    if len(x) < NFFT * 2:
        return []
    ven = np.hanning(NFFT)
    f = np.arange(NFFT // 2 + 1) * SR / NFFT
    sel = (f > 300) & (f < 7500)
    pk = []
    for j in range((len(x) - NFFT) // HOP):
        Sd = 20 * np.log10(np.abs(np.fft.rfft(x[j * HOP:j * HOP + NFFT] * ven)) + 1e-9)
        prom = Sd - np.convolve(Sd, np.ones(61) / 61, mode="same")
        prom[~sel] = -99
        b0 = int(prom.argmax())
        pk.append((b0, float(prom[b0])))
    out, j = [], 0
    while j < len(pk):
        b0, p = pk[j]
        if p > umbral:
            k = j
            while k + 1 < len(pk) and abs(pk[k + 1][0] - b0) <= 1 and pk[k + 1][1] > umbral:
                k += 1
            if (k - j + 1) * HOP / SR >= 0.3:
                out.append((j * HOP / SR, (k * HOP + NFFT) / SR, float(f[b0]), p))
            j = k + 1
        else:
            j += 1
    return out


def lineas_de(s):
    """Hz de las líneas de un tinnitus de _sonido_broll.json: `lineas_hz` (lo escribe tinnitus_en_clip desde el 01-11), si no las
    del `sonido` en scripts/comun/decisiones/sonidos_tinnitus.json; sin nada = el tono de siempre (4 kHz)."""
    if s.get("lineas_hz"):
        return [float(x) for x in s["lineas_hz"]]
    try:
        _c = Path(__file__).resolve().parents[1] / "comun"
        if str(_c) not in sys.path:
            sys.path.append(str(_c))
        import sonido_tinnitus as ST
        return [float(x) for x in ST.lineas(s.get("sonido"))]
    except Exception:   # noqa: BLE001
        return [4000.0]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    def opc(n, d):
        return float(sys.argv[sys.argv.index(n) + 1]) if n in sys.argv else d
    umbral, dbres = opc("--umbral-tono", 15.0), opc("--db-residuo", -30.0)
    if len(args) < 2:
        sys.exit(__doc__)
    proy = _dlx(args[0]).resolve()
    ad = args[1]
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from _ruta import entregable_proy
    ent = Path(entregable_proy(proy, ad))
    e = proy / ad / "edit"
    base, spine = e / "_sonido_broll_base.mp4", e / "spine.wav"
    if not ent.exists() or not base.exists():
        print(f"== {ad}: NO VERIFICADO — falta {'el entregable' if not ent.exists() else 'edit/_sonido_broll_base.mp4 (el paso fx no corrió sonido_broll)'}")
        sys.exit(1)
    try:
        dur = float(json.loads((e / "timeline.json").read_text(encoding="utf-8")).get("out_end") or 0) or None
    except Exception:   # noqa: BLE001
        dur = None
    A, B = audio(ent, dur), audio(base, dur)
    lag, sg = alinear(A, B)
    if lag > 0:
        A = A[lag:]
    elif lag < 0:
        B = B[-lag:]
    n = min(len(A), len(B))
    A, B = A[:n] * sg, B[:n]
    k = min(int(12 * SR), n)
    g = float(np.dot(A[:k], B[:k]) / max(1e-9, np.dot(B[:k], B[:k])))
    R = A - g * B
    decl, lin_decl = [], []
    try:
        for s in json.loads((e / "_sonido_broll.json").read_text(encoding="utf-8")).get("sonidos", []):
            decl.append((float(s["t0"]) - 0.6, float(s["t1"]) + 0.6, s.get("tipo", "?")))
            if s.get("tipo") == "tinnitus":           # 01-11: sus líneas (4 kHz, o las del sonido elegido: grillo 4,6/6,3 kHz)
                lin_decl.append((float(s["t0"]) - 0.6, float(s["t1"]) + 0.6, s.get("sonido") or "4000", lineas_de(s)))
    except Exception:   # noqa: BLE001
        pass
    rojos = []
    w = int(0.5 * SR)
    for i in range(0, n - w, w):
        t = i / SR
        dv = 20 * np.log10(np.sqrt(np.mean((g * B[i:i + w]) ** 2) + 1e-12))
        dr = 20 * np.log10(np.sqrt(np.mean(R[i:i + w] ** 2) + 1e-12))
        if dv > -70 and dr - dv > dbres and not any(a <= t and t + 0.5 <= b for a, b, _ in decl):
            rojos.append(f"residuo {dr - dv:+.1f} dB de la voz en {t:.1f}-{t + 0.5:.1f} s, fuera de lo declarado en _sonido_broll.json")
    voz = tonos(audio(spine, dur), umbral) if spine.exists() else []
    t_ent = tonos(A, umbral) + [("residuo",) + x for x in tonos(R, umbral)]
    aceptados = []
    for x in t_ent:
        quien, (a0, a1, hz, p) = ("entregable", x) if x[0] != "residuo" else ("residuo", x[1:])
        if any(abs(hz - v[2]) <= 40 and a0 < v[1] and v[0] < a1 for v in voz):
            continue
        dl = next((d for d in lin_decl if d[0] <= a0 and a1 <= d[1] and any(abs(hz - L) <= 60 for L in d[3])), None)
        if dl:                                         # el tinnitus DECLARADO (su línea, dentro de su ventana): no es un rojo
            aceptados.append(f"{dl[2]} {hz:.0f} Hz {a0:.2f}-{a1:.2f} s ({quien})")
            continue
        rojos.append(f"tono estable de {hz:.0f} Hz ({p:.0f} dB) en {a0:.2f}-{a1:.2f} s en el {quien}, que no está en la voz sola")
    # control positivo: un seno de 4 kHz a −26 dBFS agregado se tiene que ver
    ctl = A + 0.05 * np.sin(2 * np.pi * 4000 * np.arange(len(A)) / SR).astype(np.float32)
    ok_ctl = any(abs(hz - 4000) <= 40 for _, _, hz, _ in tonos(ctl[:int(6 * SR)], umbral))
    print(f"== {ad}: entregable vs _sonido_broll_base · retardo {lag / SR * 1000:+.0f} ms · ganancia {20 * np.log10(abs(g) + 1e-9):+.1f} dB · "
          f"declarado: {', '.join(f'{t} {a + 0.6:.1f}-{b - 0.6:.1f}' for a, b, t in decl) or 'nada'}")
    if aceptados:
        print(f"   tinnitus declarado (tono aceptado): {len(aceptados)} tramo(s) · " + " · ".join(aceptados[:6]))
    for r in rojos:
        print("   !!", r)
    if not ok_ctl:
        print("   !! NO VERIFICADO — el detector no vio el seno de control (4 kHz, −26 dBFS)")
        sys.exit(1)
    print("   verde — sin audio agregado fuera de lo declarado ni tonos que no sean la voz" if not rojos else f"   ROJO — {len(rojos)} hallazgo(s)")
    sys.exit(1 if rojos else 0)


if __name__ == "__main__":
    main()
