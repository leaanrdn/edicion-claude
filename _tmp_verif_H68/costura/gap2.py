# -*- coding: utf-8 -*-
import numpy as np
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
audio = ns["audio"]; D = ns["D"]; BODY = ns["BODY"]; SR = ns["SR"]
HW = 160
def env(x, a, b):
    return [round(20 * np.log10(max(np.sqrt(np.mean(x[k * HW:(k + 1) * HW] ** 2)), 1e-7)), 0) for k in range(a, b)]
ab = audio(BODY)
print("cuerpo primeros 10 cuadros de 10 ms:", env(ab, 0, 10))
print("cuerpo fin de voz (50.6-50.95):", env(ab, 5060, 5095))
for i in range(1, 7):
    ah = audio(f"{D}/FOUNDER/FOUNDER-H68-R1-REVERTIR/ad{i}/edit/final_sinmusica.mp4")
    n = len(ah) // HW
    print(f"ad{i} hook últimos 12 cuadros 10 ms:", env(ah, n - 12, n), " primeros 6:", env(ah, 0, 6))
