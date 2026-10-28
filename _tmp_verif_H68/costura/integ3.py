# -*- coding: utf-8 -*-
import sys, json, numpy as np
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
audio = ns["audio"]; D = ns["D"]; BODY = ns["BODY"]; SR = ns["SR"]
mj = json.load(open(f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/_musica.json"))
NH = {1: 248, 2: 153, 3: 202, 4: 207, 5: 224, 6: 223}
ab = audio(BODY)
for i in (1, 2, 3):
    comp = f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad{i}-completo.mp4"
    ac = audio(comp); tr = audio(f"{D}/EdicionClaude/MUSIC/{mj[f'ad{i}']}")
    L0 = -80
    a0 = int((len(ac) / SR - 5.4) * SR); a1 = int((len(ac) / SR - 1.2) * SR)
    t = tr[a0 + L0:a1 + L0]
    g = np.dot(ac[a0:a1], t) / np.dot(t, t)
    music = np.zeros_like(ac); n = min(len(ac), len(tr) - L0); music[80:n] = g * tr[0:n + L0 - 80 + 80 - 80 + 0][:n - 80] if False else 0
    music[80:n] = g * tr[0:n - 80]
    voz = ac - music
    off = int(round(NH[i] / 30 * SR)) + 160
    print("== ad", i, "g", round(g, 3))
    for tt in (10.0, 20.0, 30.0):
        s = int(tt * SR); W = 2 * SR
        r = ab[s:s + W]; c = voz[off + s:off + s + W]
        cm = ac[off + s:off + s + W]
        print(f" t={tt}: corr voz-vs-body {np.dot(r, c) / np.sqrt(np.dot(r, r) * np.dot(c, c)):.3f} | corr comp(sin restar)-vs-body {np.dot(r, cm) / np.sqrt(np.dot(r, r) * np.dot(cm, cm)):.3f} | ganancia {np.dot(r, c) / np.dot(r, r):.3f} | rms body {np.sqrt(np.mean(r**2)):.4f} voz {np.sqrt(np.mean(c**2)):.4f} musica_est {np.sqrt(np.mean(music[off+s:off+s+W]**2)):.4f} | resto (voz - gain*body) rms {np.sqrt(np.mean((c - np.dot(r,c)/np.dot(r,r)*r)**2)):.4f}")
