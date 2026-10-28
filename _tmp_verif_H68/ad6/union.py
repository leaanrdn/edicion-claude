import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
SR = 48000
c = np.load(D+"comp_aud.npy").astype(np.float64)
h = np.load(D+"hook_aud.npy").astype(np.float64)
q = np.load(D+"cuer_aud.npy").astype(np.float64)
m = np.load(D+"music.npy").astype(np.float64)
def rms_db(x, w=SR//100):
    n = len(x)//w
    return 20*np.log10(np.sqrt((x[:n*w].reshape(n, w)**2).mean(1))+1e-9)
def runs(db, thr, minlen):  # tramos por debajo del umbral
    s = db < thr; out = []; i = 0
    while i < len(s):
        if s[i]:
            j = i
            while j < len(s) and s[j]: j += 1
            if j-i >= minlen: out.append((i/100, j/100))
            i = j
        else: i += 1
    return out
hdb = rms_db(h); qdb = rms_db(q)
for thr in (-45, -40, -35):
    ph = np.where(hdb > thr)[0]; pq = np.where(qdb > thr)[0]
    print(f"thr {thr}: hook ultimo ruido {ph.max()/100+0.01:.2f} s (largo hook {len(h)/SR:.3f}) | cuerpo primer ruido {pq.min()/100:.2f} s")
    print(f"   hueco en comp = {7.443+pq.min()/100 - (0.015+ph.max()/100+0.01):.3f} s")
# tramos silenciosos de cada uno cerca de la union
print("hook tramos < -40 dB, >=0.08 s:", runs(hdb, -40, 8))
print("cuerpo primeros tramos < -40 dB:", [r for r in runs(qdb, -40, 8) if r[0] < 6])
# voz en comp = c - 1.063*music(lag)
LAG = -239; gm = 1.0632
vc = c.copy()
i0 = -LAG
vc[i0:] = c[i0:] - gm*m[0:len(c)-i0]
np.save(D+"voz_comp.npy", vc.astype(np.float32))
vdb = rms_db(vc[int(5*SR):int(10*SR)])
print("voz comp (sin musica) dB por 0.1 s entre 6.0 y 9.0 s:")
print([round(float(x),0) for x in rms_db(vc[int(6*SR):int(9*SR)], SR//10)])
# click: maximo salto muestra a muestra en 7.0-7.8 comparado con el resto
d = np.abs(np.diff(c))
w = slice(int(6.8*SR), int(8.0*SR));
print("max |diff| union", d[w].max(), "en t", (d[w].argmax()+w.start)/SR, "| p99.9 resto", np.percentile(d, 99.9), "max global", d.max(), "en", d.argmax()/SR)
# nivel de pico por 0.5 s alrededor
print("pico por 0.1 s 7.0-7.8:", [round(float(np.abs(c[int(t*SR):int((t+0.1)*SR)]).max()),3) for t in np.arange(7.0,7.8,0.1)])
