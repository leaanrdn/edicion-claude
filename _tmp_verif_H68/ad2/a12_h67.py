import numpy as np, subprocess
from numpy.fft import rfft, irfft
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad2/"
B = "C:/Users/user/Downloads/FINAL CLAUDE/"
SR = 48000
def pcm(p):
    r = subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True)
    return np.frombuffer(r.stdout, np.float32)
def env(x, w=480):
    n = len(x)//w
    return 20*np.log10(np.sqrt((x[:n*w].reshape(n, w)**2).mean(1))+1e-9)
def xc(a, ref, lo, hi):
    seg = a[int(lo*SR): int(hi*SR)+len(ref)]
    n = 1 << (len(seg)+len(ref)).bit_length()
    cc = irfft(rfft(seg, n)*np.conj(rfft(ref, n)), n)[:len(seg)-len(ref)+1]
    k = int(np.argmax(cc)); return lo+k/SR
def gap(comp, hook, body, tag):
    h = pcm(hook); b = pcm(body); c = pcm(comp)
    # body offset
    ref = b[int(10*SR):int(13*SR)]
    ob = xc(c, ref, 12, 20) - 10
    oh = xc(c, h[int(1*SR):int(3*SR)], 0, 2) - 1
    eh, eb = env(h), env(b)
    out = []
    for thr in (-35, -30):
        ih = np.where(eh > thr)[0][-1]/100 + 0.01; ib = np.where(eb > thr)[0][0]/100
        out.append((thr, round(oh+ih,3), round(ob+ib,3), round(ob+ib-(oh+ih),3)))
    print(tag, "hook dur %.3f body dur %.3f comp dur %.3f | hook off %.3f body off %.3f | (thr, hook_last, body_first, gap):" % (len(h)/SR, len(b)/SR, len(c)/SR, oh, ob), out)
gap(B+"FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad2-completo.mp4", B+"FOUNDER-H68-R1-REVERTIR-ad2.mp4", B+"FOUNDER-CUERPO-H68-DD-ad1.mp4", "H68 ad2")
gap(B+"FOUNDER-H67-R1-SILENCIO/FOUNDER-H67-R1-SILENCIO-ad2-completo.mp4", B+"FOUNDER-H67-R1-SILENCIO-ad2.mp4", B+"FOUNDER-CUERPO-H67-SI-ad1.mp4", "H67 ad2")
gap(B+"FOUNDER-H67-R1-SILENCIO/FOUNDER-H67-R1-SILENCIO-ad1-completo.mp4", B+"FOUNDER-H67-R1-SILENCIO-ad1.mp4", B+"FOUNDER-CUERPO-H67-SI-ad1.mp4", "H67 ad1")
