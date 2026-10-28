# -*- coding: utf-8 -*-
import sys, json, subprocess, numpy as np
from numpy.fft import rfft, irfft
SR = 16000
D = "C:/Users/user/Downloads"
OUT = f"{D}/EdicionClaude/_tmp_verif_H68/costura"
mj = json.load(open(f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/_musica.json"))


def audio(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32).astype(np.float64)


def xcorr_best(seg, track):
    n = len(track) + len(seg)
    nf = 1 << (n - 1).bit_length()
    A = rfft(track, nf); B = rfft(seg, nf)
    c = irfft(A * np.conj(B), nf)[: len(track) - len(seg) + 1]
    # normalizar por energía local del track
    cs = np.concatenate([[0], np.cumsum(track ** 2)])
    e = cs[len(seg):len(seg) + len(c)] - cs[:len(c)]
    nc = c / np.sqrt(e * np.dot(seg, seg) + 1e-12)
    k = int(np.argmax(nc))
    return k, float(nc[k])


i = int(sys.argv[1])
mus = np.load(f"{OUT}/mus_ad{i}.npy").astype(np.float64)
tr = audio(f"{D}/EdicionClaude/MUSIC/{mj[f'ad{i}']}")
print(f"== ad{i} pista {mj[f'ad{i}']} dur {len(tr) / SR:.2f}s; completo {len(mus) / SR:.2f}s")
W = 4 * SR
rows = []
for s in range(0, len(mus) - W + 1, 2 * SR):
    seg = mus[s:s + W]
    k, sc = xcorr_best(seg, tr)
    rows.append((s / SR, (k - s) / SR, sc))
print("  t_comp  lag(pista-comp) score")
print("  " + " | ".join(f"{t:.0f}:{l:.2f}:{sc:.2f}" for t, l, sc in rows))
lags = np.array([r[1] for r in rows]); scs = np.array([r[2] for r in rows])
ok = scs > 0.15
print("  lag mediano (score>.15):", np.median(lags[ok]) if ok.any() else None, "desvio max:", np.abs(lags[ok] - np.median(lags[ok])).max() if ok.any() else None)
json.dump(rows, open(f"{OUT}/music_ad{i}.json", "w"))
# lag fino por ventana de 1.5 s, +-0.4 s alrededor del lag mediano
L0 = int(round(np.median(lags[ok]) * SR))
W2 = int(1.5 * SR)
fine = []
for s in range(0, len(mus) - W2 + 1, SR // 2):
    seg = mus[s:s + W2]
    best = (-1, 0)
    for sh in range(-int(0.4 * SR), int(0.4 * SR) + 1, 8):
        p = s + L0 + sh
        if p < 0 or p + W2 > len(tr):
            continue
        t = tr[p:p + W2]
        sc = np.dot(seg, t) / np.sqrt(np.dot(seg, seg) * np.dot(t, t) + 1e-12)
        if sc > best[0]:
            best = (sc, sh)
    fine.append((s / SR, best[1] / SR, best[0]))
print("  fino (t:desvio_s:score):")
print("  " + " ".join(f"{t:.1f}:{d:+.2f}:{sc:.2f}" for t, d, sc in fine))
bad = [(t, d, sc) for t, d, sc in fine if abs(d) > 0.03 and sc > 0.3]
print("  ventanas con desvío >0.03 s y score>0.3:", bad)
ts = np.array([f[0] for f in fine]); dv = np.array([f[1] for f in fine]); scf = np.array([f[2] for f in fine])
print("  score min (t>=0):", scf.min(), "en t=", ts[scf.argmin()], " score medio", scf.mean())
