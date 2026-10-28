# -*- coding: utf-8 -*-
import glob, numpy as np
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
audio = ns["audio"]; D = ns["D"]; SR = ns["SR"]
def prof(p):
    a = audio(p)
    dur = len(a) / SR
    W = SR // 10
    n = len(a) // W
    r = np.array([20 * np.log10(max(np.sqrt(np.mean(a[k * W:(k + 1) * W] ** 2)), 1e-7)) for k in range(n)])
    base = r[n - 50:n - 20].mean()   # música de endcard antes del fade (-5 a -2 s)
    tail = r[n - 15:] - base
    # último valor audible: última muestra
    last = 20 * np.log10(max(np.sqrt(np.mean(a[-160:] ** 2)), 1e-7))
    return dur, base, tail, last
for lab, pat in (("H68", f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/*completo.mp4"), ("H67", f"{D}/FINAL CLAUDE/FOUNDER-H67-R1-SILENCIO/*completo.mp4")):
    for p in sorted(glob.glob(pat)):
        dur, base, tail, last = prof(p)
        print(lab, p.split("/")[-1][-22:], f"dur {dur:.2f} base {base:.1f} dBFS; últimos 1.5 s rel (0.1 s): " + " ".join(f"{x:.0f}" for x in tail), f"| últimos 10 ms {last:.0f} dBFS")
