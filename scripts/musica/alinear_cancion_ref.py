# -*- coding: utf-8 -*-
"""La música de una referencia es una canción ACELERADA (y quizá con un SFX al inicio): encontrar la
VELOCIDAD y el PUNTO de la canción completa, y armar la pista larga igual a la de la referencia.

    .venv-voz/Scripts/python scripts/musica/alinear_cancion_ref.py <musica_ref.wav> <cancion_completa> \
        [--desde 6] [--salida X.wav] [--largo 90] [--intro auto|N]

Para qué (Leandro 04-10, R68-c7): la música separada de jj7 dura 30 s y es «Dilemma» (Nelly) ACELERADA, con
un pitido de tinnitus en los primeros segundos; nuestra pieza dura más. Leandro trae la canción completa
(instrumental) y la pista se arma como la de la referencia: el sonido del inicio de la ref + la canción a la
MISMA velocidad, desde el MISMO punto, hasta `--largo` s (el motor la corta y le pone el degradé al final).

Cómo:
  1. VELOCIDAD + PUNTO: chroma CENS de la ref (desde `--desde` s, donde ya suena la canción) contra la canción
     acelerada por remuestreo (velocidad y tono juntos, como un «变速版»/nightcore) de 1,00× a 1,50×; gana la
     velocidad × desplazamiento con mayor similitud media. Si ninguna pasa 0,80, prueba estirar SIN cambiar
     el tono (time_stretch).
  2. INTRO: desde qué segundo de la ref la canción coincide (similitud local por ventanas de 1 s); lo de antes
     es el SFX del inicio (el pitido) y se copia TAL CUAL de la ref (`--intro N` lo fija a mano).
  3. ARMA: ref[0:intro] + canción acelerada desde el punto que corresponde a `intro`, crossfade 60 ms en la
     unión, y la escribe con el nivel de la ref (el motor la normaliza a −32 igual).
"""
import argparse
import sys
from pathlib import Path

import numpy as np
import librosa
import soundfile as sf

sys.stdout.reconfigure(encoding="utf-8")
SR = 22050
HOP = 512


def cens(y):
    c = librosa.feature.chroma_cens(y=y, sr=SR, hop_length=HOP)
    return c / (np.linalg.norm(c, axis=0, keepdims=True) + 1e-9)


def mejor_desplazamiento(R, S):
    """(score, k): k = cuadro de S donde empieza R; score = coseno medio a lo largo de R."""
    m, n = R.shape[1], S.shape[1]
    if n < m:
        return -1.0, 0
    sim = S.T @ R                                  # n × m
    acc = np.zeros(n - m + 1)
    for j in range(m):
        acc += sim[j:j + n - m + 1, j]
    k = int(np.argmax(acc))
    return float(acc[k] / m), k


def acelerar(y, r, modo):
    if abs(r - 1.0) < 1e-6:
        return y
    if modo == "tono":       # velocidad y tono juntos
        return librosa.resample(y, orig_sr=int(round(SR * r)), target_sr=SR)
    return librosa.effects.time_stretch(y, rate=r)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ref")
    ap.add_argument("cancion")
    ap.add_argument("--desde", type=float, default=6.0)
    ap.add_argument("--salida")
    ap.add_argument("--largo", type=float, default=90.0)
    ap.add_argument("--intro", default="auto")
    a = ap.parse_args()

    ref, _ = librosa.load(a.ref, sr=SR, mono=True)
    song, _ = librosa.load(a.cancion, sr=SR, mono=True)
    R = cens(ref[int(a.desde * SR):])
    # ⚠ (04-10, R68-c7) CENS solo engaña: dio 1,00× con 0,835 cuando la ref iba a 103 BPM y la canción a 83
    # (1,24×, MISMO tono = estirada sin cambiar el tono). Primero se mide el TEMPO de las dos y se busca
    # alrededor de esa relación; el tono decide el modo (misma tónica → «tempo», si no → «tono»).
    tr = float(np.atleast_1d(librosa.beat.beat_track(y=ref[int(a.desde * SR):], sr=SR)[0])[0])
    mid = len(song) // 2
    ts = float(np.atleast_1d(librosa.beat.beat_track(y=song[max(0, mid - 20 * SR):mid + 20 * SR], sr=SR)[0])[0])
    pista = min((tr / ts * f for f in (0.5, 1.0, 2.0)), key=lambda x: abs(x - 1.15))
    tonica = lambda y: int(np.argmax(librosa.feature.chroma_cqt(y=y, sr=SR).mean(1)))
    misma = tonica(ref[int(a.desde * SR):]) == tonica(song[max(0, mid - 20 * SR):mid + 20 * SR])
    modos = ("tempo", "tono") if misma else ("tono", "tempo")
    print(f"   tempo ref {tr:.1f} · canción {ts:.1f} → relación ≈ {pista:.2f}× · "
          f"{'misma tónica → estirada sin cambiar tono' if misma else 'otra tónica → velocidad+tono'}")
    mejor = None
    for modo in modos:
        for r in np.round(np.arange(max(1.0, pista - 0.06), pista + 0.065, 0.01), 2):
            s = acelerar(song, r, modo)
            sc, k = mejor_desplazamiento(R, cens(s))
            if mejor is None or sc > mejor[0]:
                mejor = (sc, r, k, modo)
        print(f"   {modo}: mejor hasta ahora {mejor[0]:.3f} a {mejor[1]:.2f}×")
        if mejor[0] >= 0.90:
            break
    sc, r, k, modo = mejor
    s = acelerar(song, r, modo)
    t_s = k * HOP / SR                              # en la canción ACELERADA, donde cae ref[desde]
    t_orig = t_s * (r if modo == "tono" else r)     # en la canción ORIGINAL
    print(f"VELOCIDAD {r:.2f}× ({'velocidad+tono' if modo == 'tono' else 'tempo sin tono'}) · similitud {sc:.3f}")
    print(f"ref {a.desde:.1f} s = canción acelerada {t_s:.2f} s = canción original {t_orig:.2f} s "
          f"({int(t_orig // 60)}:{t_orig % 60:05.2f})")

    # 2. intro: desde dónde coincide la canción en la ref
    S = cens(s)
    off0 = k - int(a.desde * SR / HOP)              # cuadro de S que corresponde a ref t=0
    Rall = cens(ref)
    fps = SR / HOP
    if a.intro == "auto":
        intro = 0.0
        for t in np.arange(0, a.desde, 0.25):
            i0, i1 = int(t * fps), int((t + 1.0) * fps)
            if off0 + i0 < 0 or off0 + i1 > S.shape[1]:
                continue
            loc = float(np.mean(np.sum(Rall[:, i0:i1] * S[:, off0 + i0:off0 + i1], axis=0)))
            if loc >= 0.75:
                intro = float(t)
                break
            intro = float(t + 0.25)
    else:
        intro = float(a.intro)
    print(f"INTRO (SFX de la ref antes de la canción): 0,00-{intro:.2f} s")

    if a.salida:
        i_ref = int(intro * SR)
        i_song = (off0 + int(intro * fps)) * HOP
        largo = int(a.largo * SR)
        cola = s[max(0, i_song):max(0, i_song) + largo - i_ref]
        xf = int(0.06 * SR)
        a1 = ref[:i_ref].copy()
        if len(a1) > xf and len(cola) > xf:
            g = np.linspace(1, 0, xf)
            a1[-xf:] = a1[-xf:] * g + cola[:xf] * (1 - g)
            out = np.concatenate([a1, cola[xf:]])
        else:
            out = np.concatenate([a1, cola])
        # nivel de la canción ≈ el de la ref (RMS de la parte con canción)
        rr = np.sqrt(np.mean(ref[i_ref:] ** 2)) + 1e-9
        rs_ = np.sqrt(np.mean(cola[:len(ref) - i_ref] ** 2)) + 1e-9
        out[i_ref:] *= rr / rs_
        out = np.clip(out, -1, 1)
        sf.write(a.salida, out, SR)
        print(f"→ {a.salida} · {len(out) / SR:.1f} s")


if __name__ == "__main__":
    main()
