# -*- coding: utf-8 -*-
"""Mide un completo contra su hook (final_sinmusica) y el cuerpo. SOLO LECTURA."""
import subprocess, sys, json
import numpy as np

SR = 16000
D = "C:/Users/user/Downloads"
BODY = f"{D}/FINAL CLAUDE/FOUNDER-CUERPO-H68-DD-ad1.mp4"
OUT = f"{D}/EdicionClaude/_tmp_verif_H68/costura"


def audio(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32).astype(np.float64)


def frames(p, w=36, h=64):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-an", "-vf", f"fps=30,scale={w}:{h}:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True)
    a = np.frombuffer(r.stdout, dtype=np.uint8)
    return a.reshape(-1, h, w).astype(np.float64)


def db(x):
    return 20 * np.log10(max(x, 1e-9))


def main(i):
    hook = f"{D}/FOUNDER/FOUNDER-H68-R1-REVERTIR/ad{i}/edit/final_sinmusica.mp4"
    comp = f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad{i}-completo.mp4"
    res = {"ad": i}
    # ---- video
    fc, fh, fb = frames(comp), frames(hook), frames(BODY)
    nh = len(fh)
    res["frames"] = dict(comp=len(fc), hook=nh, body=len(fb), suma=nh + len(fb))
    # hook parte
    n = min(nh, len(fc))
    dh = np.abs(fc[:n] - fh[:n]).mean(axis=(1, 2))
    res["hook_mad_med"] = float(dh.mean())
    res["hook_mad_max"] = float(dh.max())
    res["hook_cuadros_mad>4"] = [int(k) for k in np.where(dh > 4)[0]][:30]
    # cuerpo: alineo por offset nh (y vecinos)
    best = None
    for off in range(nh - 6, nh + 7):
        m = min(len(fb), len(fc) - off)
        if m <= 0:
            continue
        d = np.abs(fc[off:off + m] - fb[:m]).mean(axis=(1, 2))
        if best is None or d[:200].mean() < best[1]:
            best = (off, d[:200].mean(), d)
    off, _, d = best
    res["cuerpo_offset_cuadros"] = off
    res["cuerpo_offset_esperado"] = nh
    res["cuerpo_mad_med"] = float(d.mean())
    res["cuerpo_mad_max"] = float(d.max())
    res["cuerpo_cuadros_mad>4"] = [int(k) for k in np.where(d > 4)[0]][:40]
    res["cuerpo_len_cmp"] = int(len(d))
    # ---- audio
    ac, ah, ab = audio(comp), audio(hook), audio(BODY)
    res["dur_audio"] = dict(comp=len(ac) / SR, hook=len(ah) / SR, body=len(ab) / SR)
    # voz: ajuste por minimos cuadrados hook + body concatenado en offset
    # offset del cuerpo en audio por correlación cruzada fina cerca de nh/30
    ctr = int(round(nh / 30 * SR))
    seg = ab[: SR * 8]
    bestc = None
    for sh in range(-int(0.25 * SR), int(0.25 * SR) + 1, 16):
        s0 = ctr + sh
        if s0 < 0 or s0 + len(seg) > len(ac):
            continue
        c = np.dot(ac[s0:s0 + len(seg)], seg)
        if bestc is None or c > bestc[0]:
            bestc = (c, s0)
    s0 = bestc[1]
    # afino a 1 muestra
    bestc = None
    for sh in range(-20, 21):
        c = np.dot(ac[s0 + sh:s0 + sh + len(seg)], seg)
        if bestc is None or c > bestc[0]:
            bestc = (c, s0 + sh)
    s_body = bestc[1]
    res["cuerpo_offset_audio_s"] = s_body / SR
    res["cuerpo_offset_audio_esperado_s"] = nh / 30
    # hook offset (0)
    sh_h = 0
    seg_h = ah[: SR * 5]
    bh = None
    for sh in range(-int(0.1 * SR), int(0.1 * SR) + 1, 4):
        if sh < 0:
            continue
        c = np.dot(ac[sh:sh + len(seg_h)], seg_h)
        if bh is None or c > bh[0]:
            bh = (c, sh)
    res["hook_offset_audio_s"] = bh[1] / SR
    # resta: voz alineada
    voz = np.zeros_like(ac)
    nh_s = len(ah)
    # ganancia hook
    a0 = bh[1]
    mh = min(nh_s, len(ac) - a0)
    gh = np.dot(ac[a0:a0 + mh], ah[:mh]) / np.dot(ah[:mh], ah[:mh])
    voz[a0:a0 + mh] = gh * ah[:mh]
    mb = min(len(ab), len(ac) - s_body)
    gb = np.dot(ac[s_body:s_body + mb], ab[:mb]) / np.dot(ab[:mb], ab[:mb])
    # evitar pisar hook si se solapan
    vb = np.zeros_like(ac)
    vb[s_body:s_body + mb] = gb * ab[:mb]
    voz = voz + vb
    res["ganancia_hook"] = float(gh)
    res["ganancia_cuerpo"] = float(gb)
    mus = ac - voz
    # RMS por ventana de 0.5 s
    w = SR // 2
    n_w = len(mus) // w
    rms = [db(np.sqrt(np.mean(mus[k * w:(k + 1) * w] ** 2))) for k in range(n_w)]
    rms_c = [db(np.sqrt(np.mean(ac[k * w:(k + 1) * w] ** 2))) for k in range(n_w)]
    res["musica_rms_db_0.5s"] = [round(x, 1) for x in rms]
    res["completo_rms_db_0.5s"] = [round(x, 1) for x in rms_c]
    np.save(f"{OUT}/mus_ad{i}.npy", mus.astype(np.float32))
    # voz residual en hook/cuerpo: correlacion entre completo y voz
    json.dump(res, open(f"{OUT}/medir_ad{i}.json", "w"), indent=1)
    # resumen consola
    print(f"== ad{i}: frames {res['frames']}")
    print(f"  hook MAD med {res['hook_mad_med']:.2f} max {res['hook_mad_max']:.2f} cuadros>4 {res['hook_cuadros_mad>4']}")
    print(f"  cuerpo offset {off} (esp {nh}) MAD med {res['cuerpo_mad_med']:.2f} max {res['cuerpo_mad_max']:.2f} >4: {res['cuerpo_cuadros_mad>4']}")
    print(f"  audio offset cuerpo {s_body / SR:.3f}s (esp {nh / 30:.3f}); hook offset {bh[1] / SR:.3f}; gain h {gh:.3f} b {gb:.3f}")
    print(f"  dur audio comp {len(ac) / SR:.3f} hook {len(ah) / SR:.3f} body {len(ab) / SR:.3f}")


main(int(sys.argv[1]))
