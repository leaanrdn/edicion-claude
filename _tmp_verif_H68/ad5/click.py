import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
sr=48000
ac=np.fromfile(D+"comp.pcm",dtype=np.float32)
d=np.abs(np.diff(ac))
print("diff p99.9 %.4f max overall %.4f"%(np.percentile(d,99.9),d.max()))
u=int(7.4667*sr)
w=d[u-int(0.05*sr):u+int(0.05*sr)]
print("max |dx| within +-50ms of union: %.4f at %.4f s"%(w.max(), (u-int(0.05*sr)+int(w.argmax()))/sr))
# top 8 spikes whole file
idx=np.argsort(d)[-10:]
print("top spikes:",sorted([(round(i/sr,3),round(float(d[i]),3)) for i in idx]))
# local ratio: spike vs surrounding 5 ms rms of dx
ratio=[]
for i in range(2400,len(d)-2400,1):
    pass
# vectorized: dx / rolling rms of dx (2.5ms window)
k=120
r=np.sqrt(np.convolve(d**2,np.ones(2*k+1)/(2*k+1),mode='same'))+1e-6
q=d/r
ix=np.argsort(q)[-8:]
print("highest dx/rolling-rms:",sorted([(round(i/sr,3),round(float(q[i]),1),round(float(d[i]),3)) for i in ix]))
print("at union:", round(float(q[u-200:u+200].max()),1))
# clipping count
print("samples >=0.999:", int((np.abs(ac)>=0.999).sum()), "peak", float(np.abs(ac).max()))
# 20 ms around union envelope
print("env around union 7.40-7.60 per 10ms dB:", [round(20*np.log10(np.sqrt((ac[i:i+480]**2).mean())+1e-9),0) for i in range(int(7.40*sr),int(7.60*sr),480)])
