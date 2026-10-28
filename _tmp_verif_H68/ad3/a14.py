import numpy as np, wave, subprocess, sys
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad3/'
F='C:/Users/user/Downloads/FINAL CLAUDE/'
sr=48000
def ext(p,out):
    subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-vn','-ac','1','-ar','48000',D+out],check=True)
def rd(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
ext(F+'FOUNDER-H67-R1-SILENCIO-ad3.mp4','hook67.wav'); ext(F+'FOUNDER-CUERPO-H67-SI-ad1.mp4','cuerpo67.wav')
def env(x,a,b,step=0.01):
    return [round(20*np.log10(np.sqrt((x[int(t*sr):int((t+step)*sr)]**2).mean())+1e-9)) for t in np.arange(a,b,step)]
for lab,h,c in (('H68 ad3',rd('hook'),rd('cuerpo')),('H67 ad3',rd('hook67'),rd('cuerpo67'))):
    Th=len(h)/sr
    print(lab,'hook len',round(Th,3),'last 0.30 s per 10 ms dB:',env(h,Th-0.30,Th-0.005))
    print(lab,'cuerpo first 0.30 s per 10 ms dB:',env(c,0.0,0.30))
    for thr in (-50,-45,-40,-35):
        ah=np.array(env(h,0,Th-0.005)); ac=np.array(env(c,0,3.0))
        he=(np.where(ah>thr)[0][-1]+1)*0.01; cs=np.where(ac>thr)[0][0]*0.01
        print('  thr',thr,'hook voice end',round(he,2),'(file end',round(Th,3),') cuerpo voice start',round(cs,2),' dead air hook-tail+cuerpo-head',round(Th-he+cs,3))
