import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
sr=48000
def la(k): return np.fromfile(D+k+".pcm",dtype=np.float32)
ac, ah, ab = la("comp"), la("hook"), la("body")
def env(x,w=0.01):
    n=int(w*sr); m=len(x)//n
    return np.sqrt((x[:m*n].reshape(m,n)**2).mean(axis=1)+1e-12)
def db(v): return 20*np.log10(v+1e-12)
eh, eb, ec = env(ah), env(ab), env(ac)
print("hook env dB percentiles 5/50/95", np.percentile(db(eh),[5,50,95]).round(1), "body", np.percentile(db(eb),[5,50,95]).round(1))
# voice thresholds: voice > -45 dB? print hook floor
def speech_segments(e,thr_db,min_gap=0.15,min_len=0.05):
    v=db(e)>thr_db
    segs=[];s=None
    for i,x in enumerate(v):
        if x and s is None: s=i
        if not x and s is not None: segs.append([s*0.01,i*0.01]); s=None
    if s is not None: segs.append([s*0.01,len(v)*0.01])
    # merge gaps
    out=[]
    for a,b in segs:
        if out and a-out[-1][1]<min_gap: out[-1][1]=b
        else: out.append([a,b])
    return [(round(a,2),round(b,2)) for a,b in out if b-a>=min_len]
for thr in (-50,-40):
    sh=speech_segments(eh,thr); sb=speech_segments(eb,thr)
    print("thr",thr,"hook segs first/last", sh[:2], sh[-3:], "n",len(sh))
    print("thr",thr,"body segs first/last", sb[:2], sb[-3:], "n",len(sb))
# precise: first speech of body, last of hook at thr -40
sh=speech_segments(eh,-40); sb=speech_segments(eb,-40)
hook_dur=len(ah)/sr
print("hook voice last end", sh[-1][1], "hook audio dur", hook_dur, "tail silence", round(hook_dur-sh[-1][1],3))
print("body first voice start", sb[0][0], "=> gap hook->body voice (completo, concat directo)", round(hook_dur-sh[-1][1]+sb[0][0],3), " (video hook 7.4667 -> use 7.4667)")
print("gap w/ video dur:", round(7.4667-sh[-1][1]+sb[0][0],3))
print("body last voice end", sb[-1][1], "endcard start at 50.9 -> silence between", round(50.9-sb[-1][1],2))
# check the last 2 voice segments of body
print("body last 5 segs", sb[-5:])
# hook head
print("hook first voice", sh[0])
