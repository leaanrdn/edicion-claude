# -*- coding: utf-8 -*-
import json, numpy as np
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
audio = ns["audio"]; D = ns["D"]; BODY = ns["BODY"]; SR = ns["SR"]
NH = {1: 248, 2: 153, 3: 202, 4: 207, 5: 224, 6: 223}
HW = 160  # 10 ms
def env(x):
    n = len(x) // HW
    return np.array([20 * np.log10(max(np.sqrt(np.mean(x[k * HW:(k + 1) * HW] ** 2)), 1e-7)) for k in range(n)])
ab = audio(BODY); eb = env(ab)
print("cuerpo: piso de ruido (p10) dB", round(np.percentile(eb, 10), 1), "mediana", round(np.median(eb), 1))
# inicio de voz del cuerpo: primer cuadro > -45 dB y > piso+12
def first(e, th):
    k = np.argmax(e > th); return k * 0.01
def last(e, th):
    k = len(e) - 1 - np.argmax(e[::-1] > th); return (k + 1) * 0.01
for th in (-50, -45, -40):
    print(f"  cuerpo th {th}: inicio voz {first(eb, th):.2f} s, fin de voz (última > th) {last(eb[:int(50.9*100)], th):.2f} s; resto tras 50.9 (endcard): max {eb[int(50.9*100):].max():.1f} dB")
ec = eb[int(50.9 * 100):]
print("  endcard sonido en cuerpo (muda?):", "max", round(ec.max(), 1), "mediana", round(np.median(ec), 1))
for i in range(1, 7):
    hook = f"{D}/FOUNDER/FOUNDER-H68-R1-REVERTIR/ad{i}/edit/final_sinmusica.mp4"
    ah = audio(hook); eh = env(ah)
    out = []
    for th in (-50, -45, -40):
        he = last(eh, th); bs = first(eb, th)
        out.append((th, round(he, 2), round(bs, 2), round(len(ah) / SR - he, 2)))
    hs = first(eh, -45)
    print(f"ad{i}: hook dur {len(ah) / SR:.3f}; inicio voz hook (th -45) {hs:.2f} s; [th, fin voz hook, inicio voz cuerpo, cola muda del hook]:", out)
    # hueco entre última palabra del hook y primera del cuerpo en el completo: cola muda hook + inicio voz cuerpo
    for th, he, bs, tail in out:
        print(f"      th {th}: hueco voz->voz en completo = cola hook {tail:.2f} + inicio cuerpo {bs:.2f} = {tail + bs:.2f} s")
