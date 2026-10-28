# -*- coding: utf-8 -*-
"""Integridad de voz e imagen del completo vs hook (final_sinmusica) y cuerpo entregado."""
import sys, json, numpy as np
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
frames = ns["frames"]; audio = ns["audio"]; D = ns["D"]; BODY = ns["BODY"]; SR = ns["SR"]
OUT = ns["OUT"]
NH = {1: 248, 2: 153, 3: 202, 4: 207, 5: 224, 6: 223}
fb_all = frames(BODY, 54, 96)
ab = audio(BODY)
for i in range(1, 7):
    comp = f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad{i}-completo.mp4"
    hook = f"{D}/FOUNDER/FOUNDER-H68-R1-REVERTIR/ad{i}/edit/final_sinmusica.mp4"
    nh = NH[i]
    fc, fh = frames(comp, 54, 96), frames(hook, 54, 96)
    # imagen hook
    n = len(fh)
    dh = np.abs((fc[:n] - fc[:n].mean(axis=(1, 2), keepdims=True)) - (fh - fh.mean(axis=(1, 2), keepdims=True))).mean(axis=(1, 2))
    # cuerpo
    m = len(fb_all)
    a = fc[nh:nh + m]
    db_ = np.abs((a - a.mean(axis=(1, 2), keepdims=True)) - (fb_all[:len(a)] - fb_all[:len(a)].mean(axis=(1, 2), keepdims=True))).mean(axis=(1, 2))
    bad_h = [int(k) for k in np.where(dh > 2.5)[0]]
    bad_b = [int(k) for k in np.where(db_ > 2.5)[0]]
    print(f"== ad{i} IMAGEN  hook cuadros>2.5 (sin sesgo): {bad_h} | cuerpo cuadros>2.5: {bad_b[:30]}{'...' if len(bad_b) > 30 else ''} (n={len(bad_b)}) | MAD hook med {dh.mean():.2f} cuerpo med {db_.mean():.2f}")
    # voz: correlación por ventana de 0.5 s
    ac = audio(comp); ah = audio(hook)
    W = SR // 2
    def corr_win(ref, off, label):
        rows = []
        for s in range(0, len(ref) - W + 1, W):
            r = ref[s:s + W]
            p = off + s
            if p + W > len(ac):
                break
            c = ac[p:p + W]
            # tolerancia de +-0.02 s
            best = -1
            for sh in range(-320, 321, 16):
                if p + sh < 0 or p + sh + W > len(ac):
                    continue
                c2 = ac[p + sh:p + sh + W]
                den = np.sqrt(np.dot(r, r) * np.dot(c2, c2)) + 1e-12
                best = max(best, np.dot(r, c2) / den)
            rows.append((s / SR, np.sqrt(np.dot(r, r) / W), best))
        return rows
    rh = corr_win(ah, 0, "hook")
    off_b = int(round(nh / 30 * SR)) + 160  # +0.010 s medido
    rb = corr_win(ab, off_b, "cuerpo")
    def resumen(rows):
        # sólo ventanas con voz (rms > 0.01)
        v = [(t, c) for t, r, c in rows if r > 0.01]
        low = [(round(t, 1), round(c, 2)) for t, c in v if c < 0.85]
        return len(v), low
    print(f"   VOZ hook: ventanas con voz/low-corr<0.85 {resumen(rh)} | cuerpo {resumen(rb)}")
    print(f"   VOZ corr mín hook {min(c for t, r, c in rh if r > 0.01):.2f} cuerpo {min(c for t, r, c in rb if r > 0.01):.2f}")
