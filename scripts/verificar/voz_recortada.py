# -*- coding: utf-8 -*-
"""¿El motor de VO sobre b-roll RECORTÓ VOZ? (sílabas finales o palabras sueltas bajas tomadas por silencio)

    python scripts/verificar/voz_recortada.py <TANDA> <pieza> [--umbral -46] [--min-ms 30]

Lee `<pieza>/edit/timeline.json` (lo escribe `build_av.py`: `audio` = la VO que entró y `removed` = los tramos
que se sacaron, en tiempo de esa VO) y mide cada tramo sacado sobre la VO cruda en cuadros de 5 ms: si hay
≥ `--min-ms` SEGUIDOS por encima de `--umbral` dBFS, ahí había voz (cola de palabra o palabra suelta) → ROJO.

Nació el 04-10 (R68-ad3): con `aire_bloques --vo`, `subs_vs_guion` y el cierre en VERDE, el entregable decía
«en los foros de Si pasaste» (se comió el «-tus» de tinnitus) y «el origen. Cada uno» (se comió la «y»), y
cortaba colas de 60-175 ms en carísimos, esperanza, estrés… El motor y el gate de pausas usan el MISMO
instrumento (`aire_bloques.costura`), que toma −35…−45 dB como silencio: por eso ninguno lo veía. Este gate
mide con otro criterio (nivel absoluto sobre la cruda), a propósito. Sale 1 si encuentra voz recortada.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
DL = Path(__file__).resolve().parents[3]
SR = 16000


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def audio(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32)


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__)
        return 2
    val = lambda f, d: float(a[a.index(f) + 1]) if f in a else d
    umbral, min_ms = val("--umbral", -46.0), val("--min-ms", 30.0)
    tl_p = _dlx(a[0], True) / a[1] / "edit" / "timeline.json"
    if not tl_p.exists():
        print(f"!! no existe {tl_p} — ¿la pieza se armó con build_av.py?")
        return 2
    tl = json.loads(tl_p.read_text(encoding="utf-8"))
    vo, rem = Path(tl["audio"]), tl.get("removed") or []
    x = audio(vo)
    hop = int(SR * 0.005)
    n = len(x) // hop
    db = 20 * np.log10(np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, axis=1)) + 1e-9)
    words = tl.get("words") or []

    def plano(i0, i1):
        """Planitud espectral media (0 = tono/voz, 1 = ruido/respiración) de los cuadros i0..i1."""
        f = []
        for k in range(i0, i1):
            w = x[max(0, k * hop - 128): k * hop + 128]
            if len(w) < 64:
                continue
            p = np.abs(np.fft.rfft(w * np.hanning(len(w)))) ** 2 + 1e-12
            f.append(np.exp(np.mean(np.log(p))) / np.mean(p))
        return float(np.mean(f)) if f else 1.0

    # ⚠ Sólo cuenta lo que TOCA el borde del tramo (cola de la palabra anterior / cabeza de la siguiente) y
    # suena con VOZ (planitud < 0,30). Una corrida en el medio del tramo es una respiración de ElevenLabs
    # (R68-ad4: «ruido. → …» con 120 ms a −40 dB empezando 0,36 s después del fin de la palabra).
    malos, resp = [], 0
    for s, e in rem:
        i0, i1 = int(s / 0.005), min(int(e / 0.005), n)
        seg = db[i0:i1] > umbral
        cola = next((k for k, v in enumerate(seg) if not v), len(seg))           # desde el inicio
        cabeza = next((k for k, v in enumerate(seg[::-1]) if not v), len(seg))  # hasta el final
        for nombre, largo, a0, a1 in (("cola", cola, i0, i0 + cola), ("cabeza", cabeza, i1 - cabeza, i1)):
            if largo * 5 >= min_ms:
                fl = plano(a0, a1)
                if fl < 0.30:
                    t = a0 * 0.005
                    cerca = min(words, key=lambda w: min(abs(w.get("oe", 0) - t), abs(w.get("os", 0) - t)), default=None)
                    malos.append((s, e, largo * 5, t, (cerca or {}).get("text", "?"), nombre, fl))
        run = best = 0
        for v in seg:
            run = run + 1 if v else 0
            best = max(best, run)
        resp += best * 5 >= min_ms and not any(m[0] == s for m in malos)
    print(f"{a[0]} {a[1]} · VO {vo.name} · {len(rem)} tramos recortados · umbral {umbral:.0f} dBFS, ≥{min_ms:.0f} ms")
    for s, e, ms, t, w, donde, fl in malos:
        print(f"   VOZ RECORTADA ({donde}): tramo {s:7.3f}-{e:7.3f} s · {ms:.0f} ms con voz desde {t:.3f} s "
              f"(cerca de «{w}», planitud {fl:.2f})")
    if resp:
        print(f"   ({resp} tramo(s) con sonido en el medio: respiraciones, no voz — no cuentan)")
    if malos:
        print(f"!! ROJO — {len(malos)} tramo(s) recortado(s) con voz adentro: el motor tomó una sílaba baja por silencio "
              "(arreglo de R68-ad3: subir +10 dB esos tramos en la VO de entrada y re-armar; IMPREVISTOS)")
        return 1
    print("OK — ningún tramo recortado tiene voz adentro")
    return 0


if __name__ == "__main__":
    sys.exit(main())
