import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
c = np.load(D+"comp_gray709.npy").astype(np.float64)
q = np.load(D+"cuer_gray709.npy").astype(np.float64)
def ncc(a, b):
    a = a-a.mean(); b = b-b.mean()
    return float((a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1e-9))
OFF = 223
print("NCC comp[i] vs cuerpo[i-223+s], s=-6..6  (cada 3 cuadros, ultimos 6 s)")
print("frame_comp t_comp | mejor s | ncc s=0 | ncc mejor")
for i in range(len(c)-180, len(c), 3):
    j0 = i-OFF
    vals = {}
    for s in range(-6, 7):
        j = j0+s
        if 0 <= j < len(q): vals[s] = ncc(c[i], q[j])
    sb = max(vals, key=vals.get)
    print(i, round(i/30,3), "|", sb, "|", round(vals.get(0, float('nan')),4), "|", round(vals[sb],4), "| cuerpo idx0", j0 if j0 < len(q) else "FUERA")
# frames finales de comp: si j0 >= len(q)
print("largo comp", len(c), "largo cuerpo+off", len(q)+OFF)
