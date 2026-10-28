import numpy as np, wave
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad3/'
sr=48000
w=wave.open(D+'comp.wav'); r=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
i=np.where(np.abs(r)>=0.97)[0]
print('samples >=0.97 FS at t:',[round(float(k/sr),3) for k in i[:20]],'count',len(i))
# 3 dB-below-peak count
print('samples >=0.9 FS',int((np.abs(r)>=0.9).sum()))
