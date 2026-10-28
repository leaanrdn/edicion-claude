# -*- coding: utf-8 -*-
import json, numpy as np
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
audio = ns["audio"]; D = ns["D"]; SR = ns["SR"]
mj = json.load(open(f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/_musica.json"))
NH = {1: 248, 2: 153, 3: 202, 4: 207, 5: 224, 6: 223}
HW = 160
for i in range(1, 7):
    ac = audio(f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad{i}-completo.mp4")
    tr = audio(f"{D}/EdicionClaude/MUSIC/{mj[f'ad{i}']}")
    a0 = int((len(ac) / SR - 5.4) * SR); a1 = int((len(ac) / SR - 1.2) * SR)
    t = tr[a0 - 80:a1 - 80]
    g = np.dot(ac[a0:a1], t) / np.dot(t, t)
    music = np.zeros_like(ac); n = min(len(ac), len(tr) + 80)
    music[80:n] = g * tr[0:n - 80]
    voz = ac - music
    ec0 = NH[i] / 30 + 50.9
    s0 = int((ec0 + 0.05) * SR); s1 = len(voz) - int(1.2 * SR)
    seg = voz[s0:s1]
    nn = len(seg) // HW
    e = [20 * np.log10(max(np.sqrt(np.mean(seg[k * HW:(k + 1) * HW] ** 2)), 1e-7)) for k in range(nn)]
    # fin de voz en completo (voz envelope)
    w0 = int((ec0 - 3) * SR)
    seg2 = voz[w0:s0]
    n2 = len(seg2) // HW
    e2 = np.array([20 * np.log10(max(np.sqrt(np.mean(seg2[k * HW:(k + 1) * HW] ** 2)), 1e-7)) for k in range(n2)])
    lastv = (w0 / SR) + (len(e2) - np.argmax(e2[::-1] > -45)) * 0.01
    musica_db = 20 * np.log10(np.sqrt(np.mean(music[s0:s1] ** 2)))
    print(f"ad{i}: endcard arranca {ec0:.2f} s; voz residual en endcard: max {max(e):.1f} dBFS (10 ms), media {np.mean(e):.1f}; pista en endcard {musica_db:.1f} dBFS; última voz (>-45 dB) {lastv:.2f} s -> {ec0 - lastv:.2f} s antes del endcard; dur completo {len(ac) / SR:.2f}; endcard dura {len(ac) / SR - ec0:.2f} s")
