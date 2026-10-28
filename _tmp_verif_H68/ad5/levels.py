import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
def lv(k): return np.fromfile(D+k+".raw",dtype=np.uint8).reshape(-1,192,108).astype(np.float32)
c, b, h = lv("compY"), lv("bodyY"), lv("hookY")
off=224
print("n",len(c),len(b),len(h))
# regression of comp Y on body Y over sampled frames
xs=[];ys=[]
for i in range(20,len(b),40):
    xs.append(b[i].ravel()); ys.append(c[off+i].ravel())
x=np.concatenate(xs); y=np.concatenate(ys)
A=np.vstack([x,np.ones_like(x)]).T
sl,ic=np.linalg.lstsq(A,y,rcond=None)[0]
print("body->comp Y fit: slope %.4f intercept %.2f"%(sl,ic))
for v in (16,40,80,128,180,235): print("  body Y",v,"-> comp",round(sl*v+ic,1))
print("mad raw", float(np.abs(x-y).mean()), "mad after fit", float(np.abs(sl*x+ic-y).mean()))
print("hook->comp mad raw", float(np.abs(h[:120]-c[:120]).mean()))
xh=np.concatenate([h[i].ravel() for i in range(5,120,10)]);yh=np.concatenate([c[i].ravel() for i in range(5,120,10)])
print("hook fit", np.linalg.lstsq(np.vstack([xh,np.ones_like(xh)]).T,yh,rcond=None)[0])
print("body Y min/max", b.min(), b.max(), "p0.5/99.5", np.percentile(b[::50],[0.5,99.5]))
print("comp body Y min/max", c[off:].min(), c[off:].max(), np.percentile(c[off::50],[0.5,99.5]))
# per-frame mean offsets over time
mm=[(round(float(c[off+i].mean()-b[i].mean()),2)) for i in range(0,len(b),100)]
print("mean(comp)-mean(body) over time", mm)
