import subprocess,os,json,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
HERE='C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/f8189226-e16b-4676-8191-8298bfd07cdc/scratchpad/muestra'
AV='C:/Users/user/Downloads/FOUNDER/FOUNDER-H35/ad2/edit/av_nosubs.mp4'
FONT='C:/Users/user/Downloads/EdicionClaude/fonts/Poppins/Poppins-ExtraBold.ttf'
OUTD='C:/Users/user/Downloads/MUESTRA-APERTURAS-H35/'
os.makedirs(OUTD,exist_ok=True); os.makedirs(HERE+'/anim',exist_ok=True)
W,H=1080,1920; ANCHO=918; RATIO=0.6; GAP=0.16; FPS=30
SOMB=[(0.025,0.02,2.6),(0.06,0.035,2.6),(0.14,0.05,2.2)]   # 'fuerte'
L1,L2,CY='Después de','TRES SEMANAS',1380
def Fo(s): return ImageFont.truetype(FONT,s)
def bb(t,s): return Fo(s).getbbox(t,anchor='ls')
def aw(t,s): b=bb(t,s); return b[2]-b[0]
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
LY1=layer(L1,fs1,base1); LY2=layer(L2,fs2,base2)
C1=(W/2,base1-asc1/2); C2=(W/2,base2-cap2/2); CB=(W/2,CY)
def xf(ly,s,dy,al,c):
    cx,cy=c
    im=ly.convert('RGBa').transform((W,H),Image.AFFINE,(1/s,0,cx-cx/s,0,1/s,cy-cy/s-dy),Image.BICUBIC).convert('RGBA')
    if al<0.999:
        a=im.getchannel('A').point(lambda v:int(v*al)); im.putalpha(a)
    return im
eo=lambda p:1-(1-min(max(p,0),1))**3
def pop(j,N=6):          # 80 -> 106 (f0..f3) -> 100 (f5), ease-out cúbico
    if j>=N-1: return 1.0
    if j<=3: return 0.80+0.26*eo(j/3)
    return 1.06-0.06*eo((j-3)/2)
# cada variante: f(k) -> lista de capas ya transformadas (k = cuadro desde la entrada)
def comp(var,k):
    out=[]
    if var=='A': out=[(LY1,1,0,1,C1),(LY2,1,0,1,C2)]
    elif var=='B':
        s=pop(k); out=[(LY1,s,0,1,CB),(LY2,s,0,1,CB)]
    elif var=='C':
        p=min((k+1)/5,1); e=eo(p); out=[(LY1,1,40*(1-e),e if False else p,CB),(LY2,1,40*(1-e),p,CB)]
    elif var=='D':
        p=min((k+1)/4,1); out=[(LY1,1,30*(1-eo(p)),p,C1)]
        j=k-3
        if j>=0:
            s=pop(j); out.append((LY2,s,0,1,C2))
    elif var=='E':
        p=min((k+1)/4,1); out=[(LY1,1,0,p,CB),(LY2,1,0,p,CB)]
    elif var=='F':
        s=1.12-0.12*eo(min(k/5,1)); out=[(LY1,s,0,1,CB),(LY2,s,0,1,CB)]
    return out
def render(name,var,seg0,seg1,f0,f1,label):
    """cuadros absolutos del video: segmento [seg0,seg1), texto visible en [f0,f1)"""
    t0=(f0-0.5)/FPS; t1=(f1-0.5)/FPS
    fc=(f"[0:v]split[a][b];[a]ass=ad2.ass:fontsdir=f_ad2[A];[b]null[B];[A][B]overlay=enable='between(t,{t0},{t1})'[v]")
    n=seg1-seg0
    dec=subprocess.Popen(['ffmpeg','-v','error','-i',AV,'-filter_complex',fc,'-map','[v]','-ss',str(seg0/FPS),'-t',str(n/FPS),'-r','30','-pix_fmt','rgb24','-f','rawvideo','-'],cwd=HERE,stdout=subprocess.PIPE)
    out=OUTD+name+'.mp4'
    enc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-ss',str(seg0/FPS),'-t',str(n/FPS),'-i',AV,
        '-map','0:v','-map','1:a:0','-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','160k','-ar','48000','-ac','2','-shortest',out],stdin=subprocess.PIPE)
    fl=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',30)
    band=Image.new('RGBA',(W,56),(0,0,0,150)); ImageDraw.Draw(band).text((14,10),label,font=fl,fill=(255,255,255,255))
    dbg=[]
    for i in range(n):
        raw=dec.stdout.read(W*H*3)
        fr=Image.frombuffer('RGB',(W,H),raw,'raw','RGB',0,1).convert('RGBA')
        a=seg0+i
        if f0<=a<f1:
            for (ly,s,dy,al,c) in comp(var,a-f0): fr=Image.alpha_composite(fr,xf(ly,s,dy,al,c))
        fr.alpha_composite(band,(0,1850))
        if f0-1<=a<=f0+6 and name in DBG: dbg.append(fr.convert('RGB').crop((0,CY-230,W,CY+230)).resize((270,115)))
        enc.stdin.write(fr.convert('RGB').tobytes())
    enc.stdin.close(); enc.wait(); dec.wait()
    if dbg: DBGS[name]=dbg
DBG={'A-corte','B-pop','C-sube','D-escalonado','E-fundido','F-zoom','T1-ataque','T2-frase'}; DBGS={}
if __name__=='__main__':
    # preparar ass/fonts (ya copiados por muestra.py)
    base='FOUNDER-H35_ad2'
    for f in ('.ass',):
        if not os.path.exists(f'{HERE}/ad2.ass'):
            import shutil; shutil.copy(f'{HERE}/{base}.ass',f'{HERE}/ad2.ass')
    if not os.path.exists(f'{HERE}/f_ad2'):
        import shutil; shutil.copytree(f'{HERE}/f_{base}',f'{HERE}/f_ad2')
    V=[('A-corte','A',15,65,'A · CORTE SECO · 0 cuadros · sin curva'),
       ('B-pop','B',15,65,'B · POP · 6 cuadros · 80→106→100 % · ease-out cúbico con rebote'),
       ('C-sube','C',15,65,'C · SUBE · 5 cuadros · +40 px→0 + fundido 0→100 % · ease-out cúbico'),
       ('D-escalonado','D',15,65,'D · ESCALONADO · r1 sube 4 cuadros, r2 POP a +3 (6 cuadros) · cúbico'),
       ('E-fundido','E',15,65,'E · FUNDIDO · 4 cuadros · lineal 0→100 %'),
       ('F-zoom','F',15,65,'F · ZOOM-IN · 6 cuadros · 112→100 % · ease-out cúbico')]
    for n,v,f0,f1,lb in V: render(n,v,0,90,f0,f1,lb)
    # tempos (variante elegida = B POP): ataque 'tres' 2.84 s, -2 cuadros ; frase 'despues' 2.26 s ; salidas en minipausa
    render('T1-ataque','B',48,138,83,128,'T1 · POP al ATAQUE de «tres» (2,84 s) −2 cuadros · sale 4,27 s (minipausa)')
    render('T2-frase','B',48,138,68,101,'T2 · POP al EMPEZAR «después» (2,27 s) · sale 3,37 s (minipausa)')
    # hoja de control de entradas
    names=list(DBGS); S=Image.new('RGB',(270*8,115*len(names)))
    for r,n in enumerate(names):
        for c,im in enumerate(DBGS[n][:8]): S.paste(im,(c*270,r*115))
    S.save(HERE+'/entradas.png'); print(names)
    open(HERE+'/lista2.txt','w').write(''.join(f"file '{OUTD}{n}.mp4'\n" for n in ['A-corte','B-pop','C-sube','D-escalonado','E-fundido','F-zoom','T1-ataque','T2-frase']))
    r=subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','lista2.txt','-c','copy','C:/Users/user/Downloads/MUESTRA-APERTURAS-H35.mp4'],cwd=HERE,capture_output=True,text=True)
    print('concat',r.returncode,r.stderr[-300:])
