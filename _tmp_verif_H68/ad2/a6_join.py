import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad2/"
SR = 48000
c = np.load(D+"a_comp.npy"); h = np.load(D+"a_hook.npy"); b = np.load(D+"a_body.npy")
def env(x, w=480):
    n = len(x)//w
    return 20*np.log10(np.sqrt((x[:n*w].reshape(n, w)**2).mean(1))+1e-9)
eh, eb, ec = env(h), env(b), env(c)
print("hook env 10ms, 4.80..5.12:"); print([round(float(v)) for v in eh[480:512]])
print("body env 10ms, 0..0.40:"); print([round(float(v)) for v in eb[0:40]])
print("comp env 10ms, 4.80..5.60:"); print([round(float(v)) for v in ec[480:560]])
# sample level peak at join
print("comp max abs 5.0-5.3:", np.abs(c[int(5.0*SR):int(5.3*SR)]).max())
# click detect: sample-to-sample diff big spikes in 4.9-5.4
seg = c[int(4.9*SR):int(5.4*SR)]; d = np.abs(np.diff(seg))
print("max |diff| in join %.3f at %.4f ; typical p99 %.4f" % (d.max(), 4.9+np.argmax(d)/SR, np.percentile(d,99)))
