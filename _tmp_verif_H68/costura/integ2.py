# -*- coding: utf-8 -*-
"""Voz del completo (menos la pista) vs voz del hook y del cuerpo, ventana a ventana."""
import sys, json, numpy as np
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
audio = ns["audio"]; D = ns["D"]; BODY = ns["BODY"]; SR = ns["SR"]
mj = json.load(open(f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/_musica.json"))
NH = {1: 248, 2: 153, 3: 202, 4: 207, 5: 224, 6: 223}
ab = audio(BODY)
W = SR // 2
for i in range(1, 7):
    comp = f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad{i}-completo.mp4"
    hook = f"{D}/FOUNDER/FOUNDER-H68-R1-REVERTIR/ad{i}/edit/final_sinmusica.mp4"
    ac = audio(comp); ah = audio(hook)
    tr = audio(f"{D}/EdicionClaude/MUSIC/{mj[f'ad{i}']}")
    L0 = -80
    # ganancia de pista: endcard (últimos 5.6 -> 1.0 s) donde no hay voz
    a0 = int((len(ac) / SR - 5.4) * SR); a1 = int((len(ac) / SR - 1.2) * SR)
    t = tr[a0 + L0:a1 + L0]
    g = np.dot(ac[a0:a1], t) / np.dot(t, t)
    n = min(len(ac), len(tr) - L0)
    music = np.zeros_like(ac)
    music[-L0:n] = g * tr[0:n + L0] if False else 0
    # música estimada: ac[s] ~ g*tr[s+L0]
    s0 = max(0, -L0)
    music[s0:n] = g * tr[s0 + L0:n + L0]
    voz = ac - music
    # control: residuo en endcard
    res_end = np.sqrt(np.mean(voz[a0:a1] ** 2))
    rows_h = []
    off_h = 160 // 16  # hook offset 0.010 s -> 160 muestras
    for off, ref, lab in ((160, ah, "hook"), (int(round(NH[i] / 30 * SR)) + 160, ab, "cuerpo")):
        out = []
        for s in range(0, len(ref) - W + 1, W):
            r = ref[s:s + W]
            rr = np.sqrt(np.dot(r, r) / W)
            if rr < 0.03:
                continue
            p = off + s - 160 if lab == "hook" else off + s
            if lab == "hook":
                p = s + 160
            best = (-1, 0)
            for sh in range(-480, 481, 8):
                q = p + sh
                if q < 0 or q + W > len(voz):
                    continue
                c = voz[q:q + W]
                cc = np.dot(r, c) / (np.sqrt(np.dot(r, r) * np.dot(c, c)) + 1e-12)
                if cc > best[0]:
                    best = (cc, sh)
            out.append((s / SR, best[0], best[1] / SR))
        rows_h.append((lab, out))
    print(f"== ad{i} g_pista={g:.3f} residuo endcard={20 * np.log10(res_end + 1e-9):.1f} dBFS")
    for lab, out in rows_h:
        cs = np.array([o[1] for o in out]); shs = np.array([o[2] for o in out])
        low = [(round(o[0], 1), round(o[1], 2)) for o in out if o[1] < 0.9]
        print(f"   {lab}: ventanas con voz {len(out)} corr min {cs.min():.2f} med {np.median(cs):.3f}; desfase mediano {np.median(shs) * 1000:.0f} ms (rango {shs.min() * 1000:.0f}..{shs.max() * 1000:.0f}); corr<0.9: {low}")
