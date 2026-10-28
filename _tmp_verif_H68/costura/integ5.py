# -*- coding: utf-8 -*-
import sys, json, numpy as np
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
audio = ns["audio"]; D = ns["D"]; BODY = ns["BODY"]; SR = ns["SR"]
mj = json.load(open(f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/_musica.json"))
NH = {1: 248, 2: 153, 3: 202, 4: 207, 5: 224, 6: 223}
ab = audio(BODY)
W = SR
for i in range(1, 7):
    comp = f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad{i}-completo.mp4"
    hook = f"{D}/FOUNDER/FOUNDER-H68-R1-REVERTIR/ad{i}/edit/final_sinmusica.mp4"
    ac = audio(comp); ah = audio(hook)
    tr = audio(f"{D}/EdicionClaude/MUSIC/{mj[f'ad{i}']}")
    a0 = int((len(ac) / SR - 5.4) * SR); a1 = int((len(ac) / SR - 1.2) * SR)
    t = tr[a0 - 80:a1 - 80]
    g = np.dot(ac[a0:a1], t) / np.dot(t, t)
    music = np.zeros_like(ac); n = min(len(ac), len(tr) + 80)
    music[80:n] = g * tr[0:n - 80]
    voz = ac - music
    res = {}
    for lab, ref, off in (("hook", ah, 0), ("cuerpo", ab, int(round(NH[i] / 30 * SR)))):
        rows = []
        for s in range(0, len(ref) - W // 2, W // 2):
            r = ref[s:s + W]
            if len(r) < W // 2:
                break
            if np.sqrt(np.dot(r, r) / len(r)) < 0.03:
                continue
            best = (-1, 0)
            for sh in range(-400, 401, 2):
                q = off + s + sh
                if q < 0 or q + len(r) > len(voz):
                    continue
                c = voz[q:q + len(r)]
                cc = np.dot(r, c) / (np.sqrt(np.dot(r, r) * np.dot(c, c)) + 1e-12)
                if cc > best[0]:
                    best = (cc, sh)
            rows.append((s / SR, best[0], best[1] / SR * 1000))
        res[lab] = rows
    print(f"== ad{i} g={g:.3f}")
    for lab, rows in res.items():
        cs = np.array([r[1] for r in rows]); sh = np.array([r[2] for r in rows])
        low = [(round(r[0], 1), round(r[1], 2)) for r in rows if r[1] < 0.88]
        print(f"   {lab}: {len(rows)} ventanas con voz; corr min {cs.min():.2f} med {np.median(cs):.2f}; desfase ms med {np.median(sh):.1f} min {sh.min():.1f} max {sh.max():.1f}; corr<0.88: {low}")
