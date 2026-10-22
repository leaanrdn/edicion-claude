import subprocess,os,shutil,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
HERE='C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/f8189226-e16b-4676-8191-8298bfd07cdc/scratchpad/muestra'
FO='C:/Users/user/Downloads/FOUNDER/'
FONT='C:/Users/user/Downloads/EdicionClaude/fonts/Poppins/Poppins-ExtraBold.ttf'
OUTD='C:/Users/user/Downloads/MUESTRA-RENGLONES-H35/'
os.makedirs(OUTD,exist_ok=True)
W,H=1080,1920; ANCHO=918; RATIO=0.6; GAP=0.16; FPS=30
SOMB=[(0.025,0.02,2.6),(0.06,0.035,2.6),(0.14,0.05,2.2)]
def Fo(s): return ImageFont.truetype(FONT,s)
def bb(t,s): return Fo(s).getbbox(t,anchor='ls')
def aw(t,s): b=bb(t,s); return b[2]-b[0]
def build(L1,L2,CY):
    lo,hi=10.0,600.0
    for _ in range(40):
        m=(lo+hi)/2
        if max(aw(L2,m),aw(L1,m*RATIO))>ANCHO: hi=m
        else: lo=m
    fs2=lo; fs1=fs2*RATIO
    cap2=-bb('H',fs2)[1]; asc1=-bb(L1,fs1)[1]; gap=GAP*fs2
    top=CY-(asc1+gap+cap2)/2; base1=top+asc1; base2=base1+gap+cap2
    def layer(txt,fs,base):
        M=Image.new('L',(W,H),0); b=bb(txt,fs)
        ImageDraw.Draw(M).text(((W-(b[2]-b[0]))/2-b[0],base),txt,font=Fo(fs),fill=255,anchor='ls')
        La=np.asarray(M,np.float32)/255; sh=np.zeros((H,W),np.float32)
        for r,dy,g in SOMB:
            o=M.transform((W,H),Image.AFFINE,(1,0,0,0,1,-dy*fs2)).filter(ImageFilter.GaussianBlur(r*fs2))
            a=np.clip(np.asarray(o,np.float32)/255*g,0,1); sh=1-(1-sh)*(1-a*0.92)
        ao=La+sh*(1-La); c=np.where(ao>0,255*La/np.maximum(ao,1e-6),0)
        return Image.fromarray(np.clip(np.dstack([c,c,c,ao*255]),0,255).astype(np.uint8))
    info=dict(fs1=round(fs1,1),fs2=round(fs2,1),base2_base1=round(base2-base1,1))
    return layer(L1,fs1,base1),layer(L2,fs2,base2),(W/2,base1-asc1/2),(W/2,base2-cap2/2),info
def xf(ly,s,dy,al,c):
    cx,cy=c
    im=ly.convert('RGBa').transform((W,H),Image.AFFINE,(1/s,0,cx-cx/s,0,1/s,cy-cy/s-dy),Image.BICUBIC).convert('RGBA')
    if al<0.999: im.putalpha(im.getchannel('A').point(lambda v:int(v*al)))
    return im
eo=lambda p:1-(1-min(max(p,0),1))**3
def pop(j,N=6):
    if j>=N-1: return 1.0
    if j<=3: return 0.80+0.26*eo(j/3)
    return 1.06-0.06*eo((j-3)/2)
def ensure(key):
    if not os.path.exists(f'{HERE}/{key}.ass'):
        pr,ad=key.split('_'); shutil.copy(f'{FO}{pr}/{ad}/edit/master.ass',f'{HERE}/{key}.ass')
        shutil.copytree(f'{FO}{pr}/{ad}/edit/fonts',f'{HERE}/f_{key}',dirs_exist_ok=True)
DBGS={}
def render(name,proj,key,L1,L2,CY,var,seg0,r1,r2,ex,label):
    ensure(key)
    av=FO+proj+'/edit/av_nosubs.mp4'; n=90
    l1,l2,c1,c2,info=build(L1,L2,CY)
    t0=(r1-0.5)/FPS; t1=(ex-0.5)/FPS
    fc=(f"[0:v]split[a][b];[a]ass={key}.ass:fontsdir=f_{key}[A];[b]null[B];[A][B]overlay=enable='between(t,{t0},{t1})'[v]")
    dec=subprocess.Popen(['ffmpeg','-v','error','-i',av,'-filter_complex',fc,'-map','[v]','-ss',str(seg0/FPS),'-t',str(n/FPS),'-r','30','-pix_fmt','rgb24','-f','rawvideo','-'],cwd=HERE,stdout=subprocess.PIPE)
    out=OUTD+name+'.mp4'
    enc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-ss',str(seg0/FPS),'-t',str(n/FPS),'-i',av,
        '-map','0:v','-map','1:a:0','-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','160k','-ar','48000','-ac','2','-shortest',out],stdin=subprocess.PIPE)
    fl=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',25)
    band=Image.new('RGBA',(W,50),(0,0,0,150)); ImageDraw.Draw(band).text((12,10),label,font=fl,fill=(255,255,255,255))
    y0=min(max(CY-230,0),H-460); dbg={'r1':[],'r2':[]}
    for i in range(n):
        raw=dec.stdout.read(W*H*3)
        fr=Image.frombuffer('RGB',(W,H),raw,'raw','RGB',0,1).convert('RGBA'); a=seg0+i
        if r1<=a<ex:
            k1=a-r1
            if var=='V1':
                p=min((k1+1)/5,1); fr=Image.alpha_composite(fr,xf(l1,1,40*(1-eo(p)),p,c1))
            else:
                fr=Image.alpha_composite(fr,xf(l1,pop(k1),0,1,c1))
            if a>=r2:
                fr=Image.alpha_composite(fr,xf(l2,pop(a-r2),0,1,c2))
        fr.alpha_composite(band,(0,1860))
        rgb=fr.convert('RGB')
        for tag,rr in (('r1',r1),('r2',r2)):
            if rr-1<=a<=rr+5: dbg[tag].append(rgb.crop((0,y0,W,y0+460)).resize((200,85)))
        enc.stdin.write(rgb.tobytes())
    enc.stdin.close(); enc.wait(); dec.wait(); DBGS[name]=dbg
    return info
T=[ # id, proyecto, key, l1, l2, cy, seg0, r1, r2, exit
 (1,'FOUNDER-H35/ad2','FOUNDER-H35_ad2','Después de','TRES SEMANAS',1380,48,66,83,128),
 (2,'FOUNDER-H35/ad5','FOUNDER-H35_ad5','Hoy Mentra está','3X2',215,0,3,34,71),
 (3,'FOUNDER-H35/ad6','FOUNDER-H35_ad6','solo','SILENCIO',520,111,136,146,168),
 (4,'FOUNDER-CUERPO-EVALUACION/ad1','FOUNDER-CUERPO-EVALUACION_ad1','al','MES',960,390,400,406,432),
 (5,'FOUNDER-CUERPO-EVALUACION/ad1','FOUNDER-CUERPO-EVALUACION_ad1','a las','2 SEMANAS',380,234,252,261,301)]
if __name__=='__main__':
    s=lambda f:f"{f/FPS:.2f}".replace('.',',')
    names=[]
    for (i,pr,key,l1,l2,cy,s0,r1,r2,ex) in T:
        for var in ('V1','V2'):
            lb=f"{i} «{l1}»/«{l2}» · {var} · r1 {s(r1)} s (f{r1}) · r2 {s(r2)} s (f{r2}) · sale {s(ex)} s (f{ex})"
            info=render(f'{i}-{var}',pr,key,l1,l2,cy,var,s0,r1,r2,ex,lb); names.append(f'{i}-{var}')
            print(i,var,info,flush=True)
    for var in ('V1','V2'):
        ns=[n for n in names if n.endswith(var)]
        S=Image.new('RGB',(200*7,85*2*len(ns)))
        for r,n in enumerate(ns):
            for t,tag in enumerate(('r1','r2')):
                for c,im in enumerate(DBGS[n][tag][:7]): S.paste(im,(c*200,(r*2+t)*85))
        S.save(f'{HERE}/ren_{var}.png')
    open(HERE+'/lista3.txt','w').write(''.join(f"file '{OUTD}{n}.mp4'\n" for n in names))
    r=subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','lista3.txt','-c','copy','C:/Users/user/Downloads/MUESTRA-RENGLONES-H35.mp4'],cwd=HERE,capture_output=True,text=True)
    print('concat',r.returncode,r.stderr[-300:])
