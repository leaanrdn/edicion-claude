import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
def lv(k): return np.fromfile(D+k+".raw",dtype=np.uint8).reshape(-1,192,108).astype(np.float32)
c, h, b = lv("compY"), lv("hookY"), lv("bodyY")
def stats(name,img,box):
    y0,y1,x0,x1=box; r=img[y0:y1,x0:x1]
    print(name,"mean %.1f"%r.mean(),"frac<50 %.2f"%(r<50).mean(),"frac>200 %.2f"%(r>200).mean(), "p10/50/90",np.percentile(r,[10,50,90]).round(0))
box=(128,180,10,100)
print("HOOK region f145 (4.83s)")
stats(" hook",h[145],box); stats(" comp",c[145],box)
# row profiles
print(" hook row means (y128..180 step 4)", [round(float(h[145][y:y+4,10:100].mean())) for y in range(128,180,4)])
print(" comp row means", [round(float(c[145][y:y+4,10:100].mean())) for y in range(128,180,4)])
# neighbour frame outside window for baseline
print(" hook f120 same rows", [round(float(h[120][y:y+4,10:100].mean())) for y in range(128,180,4)])
print("BODY region body f1310")
box=(110,180,10,100)
stats(" body",b[1310],box); stats(" comp",c[224+1310],box)
print(" body row means (y110..180 step 5)", [round(float(b[1310][y:y+5,10:100].mean())) for y in range(110,180,5)])
print(" comp row means", [round(float(c[224+1310][y:y+5,10:100].mean())) for y in range(110,180,5)])
print(" body f1250 rows", [round(float(b[1250][y:y+5,10:100].mean())) for y in range(110,180,5)])
