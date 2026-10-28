import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
c = np.load(D+"comp_gray709.npy").astype(np.float64)
h = np.load(D+"hook_gray.npy").astype(np.float64)
r = np.load(D+"cuerRoot_gray709.npy").astype(np.float64)
def ncc(a, b):
    a = a-a.mean(); b = b-b.mean()
    return float((a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1e-9))
print("frame t lum | ncc vs hook[-1] | ncc vs cuerpo[0] | ncc vs cuerpo[8] | ncc vs hook[-30]")
for i in range(214, 236):
    print(i, round(i/30,3), round(c[i].mean(),1), "|", round(ncc(c[i], h[-1]),3), "|", round(ncc(c[i], r[0]),3), "|", round(ncc(c[i], r[8]),3), "|", round(ncc(c[i], h[-30]),3))
# luma por cuadro en todo comp: picos de luz
L = c.mean(axis=(1,2))
d = L[1:]-L[:-1]
idx = np.where(d > 12)[0]
print("saltos de luma >+12 entre cuadros consecutivos (cuadro, t, delta):", [(int(i+1), round((i+1)/30,2), round(float(d[i]),1)) for i in idx])
# cuadros 'extraños': ncc con vecino
nn = np.array([ncc(c[i], c[i+1]) for i in range(len(c)-1)])
low = np.where(nn < 0.5)[0]
print("pares con NCC<0.5 (cortes de plano/luz):", [(int(i+1), round((i+1)/30,2), round(float(nn[i]),2)) for i in low])
# intruso: cuadro cuyo ncc con i-1 e i+1 es bajo pero ncc(i-1,i+1) alto
for i in range(1, len(c)-1):
    if ncc(c[i-1], c[i+1]) > 0.97 and ncc(c[i-1], c[i]) < 0.8 and ncc(c[i+1], c[i]) < 0.8:
        print("CUADRO INTRUSO candidato", i, round(i/30,3))
# endcard doble: ncc del cuadro 61 s (1830) con todos los cuadros de 0..1740
e = c[1830]
vals = np.array([ncc(e, c[i]) for i in range(0, 1740)])
print("endcard 61 s vs cuadros 0-58.0 s: max ncc", round(float(vals.max()),3), "en t", round(float(vals.argmax())/30,2), "| n cuadros >0.9:", int((vals>0.9).sum()))
e2 = c[1760]
vals = np.array([ncc(e2, c[i]) for i in range(0, 1740)])
print("endcard 58.7 s vs 0-58.0 s: max", round(float(vals.max()),3), "t", round(float(vals.argmax())/30,2))
# micro planos: duracion de cada plano por cortes (ncc<0.5)
cuts = [0]+[int(i+1) for i in low]+[len(c)]
durs = [(cuts[k], round((cuts[k+1]-cuts[k])/30,3)) for k in range(len(cuts)-1)]
print("planos <0.5 s:", [(round(a/30,2), d) for a, d in durs if d < 0.5])
