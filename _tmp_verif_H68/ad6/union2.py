import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
SR = 48000
h = np.load(D+"hook_aud.npy").astype(np.float64)
q = np.load(D+"cuer_aud.npy").astype(np.float64)
c = np.load(D+"comp_aud.npy").astype(np.float64)
def rms_db(x, w=SR//200):
    n = len(x)//w
    return 20*np.log10(np.sqrt((x[:n*w].reshape(n, w)**2).mean(1))+1e-9)
hdb = rms_db(h); qdb = rms_db(q)
print("hook ultimos 0.4 s (5 ms):", [round(float(x)) for x in hdb[-80:]])
print("cuerpo primeros 0.4 s (5 ms):", [round(float(x)) for x in qdb[:80]])
print("hook 5.0-6.0 s ref:", [round(float(x)) for x in hdb[int(5.2*200):int(5.5*200)]])
# comp alrededor de la union, 5 ms, 7.2 a 7.7
cdb = rms_db(c[int(7.2*SR):int(7.7*SR)])
print("comp 7.2-7.7 (5 ms):", [round(float(x)) for x in cdb])
