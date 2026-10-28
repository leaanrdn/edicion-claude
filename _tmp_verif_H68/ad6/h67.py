import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
SR = 48000
g = np.load(D+"h67_gray.npy").astype(np.float64)
a = np.load(D+"h67_aud.npy").astype(np.float64)
c = np.load(D+"comp_aud.npy").astype(np.float64)
def ncc(x, y):
    x = x-x.mean(); y = y-y.mean(); return float((x*y).sum()/np.sqrt((x*x).sum()*(y*y).sum()+1e-9))
L = g.mean(axis=(1,2))
nn = np.array([ncc(g[i], g[i+1]) for i in range(len(g)-1)])
first = [(int(i+1), round((i+1)/30,2), round(float(nn[i]),2)) for i in np.where(nn<0.5)[0]][:8]
print("H67 primeros cortes/luz (cuadro,t,ncc):", first)
j = first[0][0]
print("H67 luma alrededor del primer corte:", [round(float(x)) for x in L[j-4:j+14]])
print("H68 luma alrededor de la union    :", [round(float(x)) for x in np.load(D+'comp_gray709.npy').astype(np.float64).mean(axis=(1,2))[219:237]])
def env(x, t0, t1, w=0.25):
    return [round(20*np.log10(np.sqrt((x[int(t*SR):int((t+w)*SR)]**2).mean())+1e-9),1) for t in np.arange(t0, t1, w)]
print("H67 audio final 4 s dB/0.25 s:", env(a, len(a)/SR-4, len(a)/SR-0.25))
print("H68 audio final 4 s dB/0.25 s:", env(c, len(c)/SR-4, len(c)/SR-0.25))
