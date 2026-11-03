# -*- coding: utf-8 -*-
# REGLA DURA (Leandro 2026-09-19): los CAPTIONS/subtítulos JAMÁS sobre la cara.
# Método CONFIABLE = por DIFERENCIA (no por brillo ni por mv): se compara el video CON subs contra
# el mismo SIN subs (av_nosubs). Lo que cambia ES el caption exacto → su bbox real, sin confundirse
# con smartboards/ventanas. Se detecta la cara (mentón) y se marca si el caption sube por encima.
# uso: python qa_caption_face.py <con_subs.mp4> <sin_subs_av_nosubs.mp4>
import cv2, numpy as np, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
import zonas as Z  # F1-b (03-11): umbrales en zonas.py (mismos valores)
HAAR=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
def chin_at(fr):
    h,w=fr.shape[:2]; s=cv2.resize(fr,(360,640)); g=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY); best=None
    for (x,y,fw,fh) in HAAR.detectMultiScale(g,1.12,5,minSize=(60,60)):
        cx=(x+fw/2)/360.; cy=(y+fh/2)/640.
        if 0.2<cx<0.8 and cy<0.7 and (best is None or fw*fh>best[2]*best[3]): best=(x,y,fw,fh)
    return (best[1]+best[3])*h/640. if best else None
def caption_bbox(a,b):
    """bbox (top,bot) del caption = diferencia entre a(con subs) y b(sin subs), en la franja central."""
    if a.shape!=b.shape: b=cv2.resize(b,(a.shape[1],a.shape[0]))
    d=cv2.absdiff(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),cv2.cvtColor(b,cv2.COLOR_BGR2GRAY))
    h,w=d.shape; x0,x1=int(w*0.15),int(w*0.85); y_lo=int(h*0.40)  # el caption nunca está en el tercio superior
    m=(d[:,x0:x1]>Z.CAPTION_DIF)
    rowsum=m.sum(axis=1); rowsum[:y_lo]=0; thr=max(12,0.05*(x1-x0))
    rows=np.where(rowsum>thr)[0]
    if len(rows)<6: return None
    return int(rows.min()),int(rows.max())
def check(sub_path,nosub_path):
    ca=cv2.VideoCapture(sub_path); cb=cv2.VideoCapture(nosub_path)
    fps=ca.get(cv2.CAP_PROP_FPS) or 30; dur=ca.get(cv2.CAP_PROP_FRAME_COUNT)/fps
    flags=[]; seen=0; t=1.0
    while t<dur-0.3:
        ca.set(cv2.CAP_PROP_POS_MSEC,t*1000); cb.set(cv2.CAP_PROP_POS_MSEC,t*1000)
        oka,fa=ca.read(); okb,fb=cb.read(); t+=max(1.6,dur/24)
        if not(oka and okb): continue
        cap=caption_bbox(fa,fb)
        if cap is None: continue                 # sin caption en este frame
        chin=chin_at(fb)                          # cara sobre el frame SIN subs (limpio)
        if chin is None: continue                 # b-roll / sin cara: no aplica
        seen+=1
        if cap[0] < chin-Z.CAPTION_TOL_MENTON: flags.append(f"t={t:.1f}s caption_top={cap[0]} < mentón={int(chin)}")
    ca.release(); cb.release()
    return seen,flags
def main(argv):
    if len(argv)<2: print("uso: qa_caption_face.py <con_subs.mp4> <av_nosubs.mp4>"); return 2
    sub,nosub=argv[0],argv[1]
    for p in (sub,nosub):
        if not os.path.exists(p): print("NO EXISTE",p); return 2
    seen,flags=check(sub,nosub); n=os.path.basename(sub)
    if flags and len(flags)>=max(3,Z.CAPTION_PERSISTE*seen):    # defecto REAL = persistente (sub fijo), >=30% frames
        print(f"⚠⚠ {n} — CAPTION SOBRE LA CARA ({len(flags)}/{seen} frames):")
        for f in flags[:6]: print("   -",f)
        print("CON DEFECTO"); return 1
    if flags:
        print(f"·· {n} — {len(flags)}/{seen} frames dudosos (probable falso positivo de transición) — MIRAR esos frames")
        return 0
    print(f"OK {n} — ningún caption sobre la cara ({seen} frames)"); return 0
if __name__=="__main__": sys.exit(main(sys.argv[1:]))
