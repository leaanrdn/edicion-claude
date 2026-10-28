# -*- coding: utf-8 -*-
import sys, json, subprocess, numpy as np
SR = 16000
D = "C:/Users/user/Downloads"
OUT = f"{D}/EdicionClaude/_tmp_verif_H68/costura"
mj = json.load(open(f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/_musica.json"))
NH = {1: 248, 2: 153, 3: 202, 4: 207, 5: 224, 6: 223}


def audio(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32).astype(np.float64)


for i in range(1, 7):
    mus = np.load(f"{OUT}/mus_ad{i}.npy").astype(np.float64)
    tr = audio(f"{D}/EdicionClaude/MUSIC/{mj[f'ad{i}']}")
    L0 = -80
    W = SR // 4
    g = []
    for s in range(0, len(mus) - W + 1, W):
        p = s + L0
        if p < 0:
            g.append(np.nan); continue
        t = tr[p:p + W]; seg = mus[s:s + W]
        g.append(np.dot(seg, t) / (np.dot(t, t) + 1e-12))
    g = np.array(g)
    ref = np.nanmedian(g[int(20 / 0.25):int(40 / 0.25)])
    gdb = 20 * np.log10(np.maximum(g / ref, 1e-4))
    t = np.arange(len(g)) * 0.25
    # primeros 4 s
    print(f"== ad{i} ganancia música rel (dB) ref=1.0 en 20-40 s (g={ref:.3f})")
    print("  inicio 0-4 s:", " ".join(f"{x:.1f}" for x in gdb[:16]))
    nh = NH[i] / 30
    a = int(nh / 0.25)
    print(f"  seam {nh:.2f}s ±1.5 s:", " ".join(f"{t[k]:.2f}:{gdb[k]:.1f}" for k in range(a - 6, a + 7)))
    print("  final (últimos 8 s, 0.25 s):", " ".join(f"{t[k]:.2f}:{gdb[k]:.1f}" for k in range(len(g) - 32, len(g))))
    # nivel absoluto: musica en endcard (últimos 5 s) vs voz-LUFS: rms
    seg = mus[int((len(mus) / SR - 5.6) * SR):int((len(mus) / SR - 1.0) * SR)]
    print("  RMS música endcard (-5.6…-1.0 s):", round(20 * np.log10(np.sqrt(np.mean(seg ** 2))), 1), "dBFS; RMS 20-40 s residual:", round(20 * np.log10(np.sqrt(np.mean(mus[20 * SR:40 * SR] ** 2))), 1))
    # fade: RMS 0.1 s últimos 3 s del completo
    ac = audio(f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad{i}-completo.mp4")
    w = SR // 10
    n = len(ac) // w
    r = [20 * np.log10(max(np.sqrt(np.mean(ac[k * w:(k + 1) * w] ** 2)), 1e-9)) for k in range(n - 30, n)]
    print("  RMS dBFS últimos 3 s (0.1 s):", " ".join(f"{x:.0f}" for x in r))
