# -*- coding: utf-8 -*-
"""alargar_musica.py <ref.wav> <hasta_s> <salida.wav> [--fin-musica S] — alarga la música de una ref repitiendo
compases enteros (A→B, múltiplo de 8 beats, el par con chroma más parecido), crossfade 50 ms. Correr con .venv-voz.
--fin-musica: segundo donde termina la música en la ref (lo de después es silencio/VO): B se busca antes de eso."""
import sys
import librosa, numpy as np, soundfile as sf

src, hasta, dst = sys.argv[1], float(sys.argv[2]), sys.argv[3]
y, sr = librosa.load(src, sr=None, mono=False)
Y = y if y.ndim == 2 else y[None]
mono = librosa.to_mono(y)
fin = float(sys.argv[sys.argv.index("--fin-musica") + 1]) if "--fin-musica" in sys.argv else len(mono) / sr - 1.2
tempo, beats = librosa.beat.beat_track(y=mono, sr=sr, units="samples")
ch = librosa.feature.chroma_cqt(y=mono, sr=sr, hop_length=512)


def feat(s):
    i = s // 512
    return ch[:, i:i + int(2 * sr / 512)].mean(1)


best = None
for bi, B in enumerate(beats):
    if not ((fin - 6) * sr <= B <= fin * sr):
        continue
    for ai, A in enumerate(beats):
        if not (4 * sr <= A <= (fin - 12) * sr) or (bi - ai) % 8:
            continue
        fa, fb = feat(A), feat(B)
        s = float(np.dot(fa, fb) / (np.linalg.norm(fa) * np.linalg.norm(fb) + 1e-9))
        if best is None or s > best[0]:
            best = (s, A, B)
s, A, B = best
xf = int(0.05 * sr)
out = Y[:, :B]
while out.shape[1] < hasta * sr:
    seg = Y[:, A:B]
    f = np.linspace(0, 1, xf)
    out = np.concatenate([out[:, :-xf], out[:, -xf:] * (1 - f) + seg[:, :xf] * f, seg[:, xf:]], axis=1)
sf.write(dst, out.T, sr)
print(f"tempo {float(np.atleast_1d(tempo)[0]):.1f} · bucle {A/sr:.2f}→{B/sr:.2f} s (sim {s:.3f}) · {dst} {out.shape[1]/sr:.1f} s")
