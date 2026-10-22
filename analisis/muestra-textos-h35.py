import subprocess,io,os,shutil,json,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter

HERE='C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/f8189226-e16b-4676-8191-8298bfd07cdc/scratchpad/muestra'
FOUNDER='C:/Users/user/Downloads/FOUNDER/'
FONT='C:/Users/user/Downloads/EdicionClaude/fonts/Poppins/Poppins-ExtraBold.ttf'
OUT='C:/Users/user/Downloads/'
W,H=1080,1920
ANCHO=round(0.85*W)   # 918
RATIO=0.6             # renglon 1 = 3/5 del 2
GAP_BASE=0.16         # baseline1 -> tope mayuscula 2 = 0.16*fs2
# sombra por nivel: lista de (radio/fs, desplazamiento y/fs, ganancia)
SOMBRA={
 'normal':[(0.05,0.035,2.2)],
 'fuerte':[(0.025,0.02,2.6),(0.06,0.035,2.6),(0.14,0.05,2.2)],
}

def F(sz): return ImageFont.truetype(FONT,sz)
def ink(txt,sz):
    b=F(sz).getbbox(txt,anchor='ls'); return b  # l,t,r,b respecto de la linea base
def ancho_ink(txt,sz):
    b=ink(txt,sz); return b[2]-b[0]

def solve(l1,l2):
    lo,hi=10.0,600.0
    for _ in range(40):
        m=(lo+hi)/2
        w=max(ancho_ink(l2,m),ancho_ink(l1,m*RATIO) if l1 else 0)
        if w>ANCHO: hi=m
        else: lo=m
    return lo

def capa(l1,l2,cy,nivel):
    """RGBA 1080x1920 con el texto centrado en x, bloque centrado verticalmente en cy"""
    fs2=solve(l1,l2); fs1=fs2*RATIO if l1 else 0
    cap2=-ink('H',fs2)[1]               # altura de mayuscula (px)
    gap=GAP_BASE*fs2
    if l1:
        asc1=-ink(l1,fs1)[1]
        alto=asc1+gap+cap2
    else:
        asc1=0; alto=cap2
    top=cy-alto/2
    base1=top+asc1
    base2=top+(asc1+gap if l1 else 0)+cap2
    L=Image.new('L',(W,H),0)   # mascara del texto
    d=ImageDraw.Draw(L)
    info={'fs2':round(fs2,1),'fs1':round(fs1,1),'cap2':round(cap2,1),'base1':round(base1,1),'base2':round(base2,1)}
    def linea(txt,sz,base):
        b=F(sz).getbbox(txt,anchor='ls'); wl=b[2]-b[0]
        x=(W-wl)/2-b[0]
        d.text((x,base),txt,font=F(sz),fill=255,anchor='ls')
        return wl
    w1=linea(l1,fs1,base1) if l1 else 0
    w2=linea(l2,fs2,base2)
    info['w1']=round(w1,1); info['w2']=round(w2,1); info['ancho']=round(max(w1,w2),1)
    info['interlinea_baseline_px']=round(base2-base1,1) if l1 else 0
    info['gap_ink_px']=round(GAP_BASE*fs2,1)
    # sombra
    sh=np.zeros((H,W),np.float32)
    La=np.asarray(L,np.float32)/255
    for r,dy,g in SOMBRA[nivel]:
        o=Image.fromarray((La*255).astype(np.uint8)).transform((W,H),Image.AFFINE,(1,0,0,0,1,-dy*fs2))
        o=o.filter(ImageFilter.GaussianBlur(r*fs2))
        a=np.clip(np.asarray(o,np.float32)/255*g,0,1)
        sh=1-(1-sh)*(1-a*0.92)
    # capa RGBA: sombra negra + texto blanco
    rgba=np.zeros((H,W,4),np.float32)
    rgba[...,3]=sh      # negro
    # texto blanco encima (alpha compuesto)
    t=La
    a_out=t+sh*(1-t)
    col=np.where(a_out[...,None]>0,(255*t[...,None])/np.maximum(a_out[...,None],1e-6),0)
    c0=col[...,0]
    rgba=np.dstack([c0,c0,c0,a_out*255]).astype(np.float32)
    return Image.fromarray(np.clip(rgba,0,255).astype(np.uint8)),L,info

def frame(path,t):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',path,'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True)
    return Image.open(io.BytesIO(r.stdout)).convert('RGB')

def lum(a):
    a=a/255.0
    a=np.where(a<=0.03928,a/12.92,((a+0.055)/1.055)**2.4)
    return 0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2]

def contraste(base,over,L):
    """ratio WCAG del texto blanco contra el anillo de fondo (tras sombra) y contra el fondo crudo"""
    comp=Image.alpha_composite(base.convert('RGBA'),over).convert('RGB')
    m=np.asarray(L)>128
    from scipy import ndimage
    dil=ndimage.binary_dilation(m,iterations=14)
    ring=dil&~ndimage.binary_dilation(m,iterations=2)
    cl=lum(np.asarray(comp,np.float32))[ring]
    bl=lum(np.asarray(base,np.float32))[ring]
    rt=lambda l:(1.05)/(l+0.05)
    return round(float(rt(np.percentile(cl,90))),1),round(float(rt(np.mean(cl))),1),round(float(rt(np.percentile(bl,90))),1)

# ---- situaciones ----
# (id, rotulo, proyecto/ad, texto l1, l2, cy, nivel, t_ini_texto, t_fin_texto, seg_ini, seg_fin, t_frame)
S=[
 (1,'1 a-roll full (H35 ad2)','FOUNDER-H35/ad2','Después de','TRES SEMANAS',1380,'fuerte',0.5,2.2,0.0,3.0,1.3),
 (2,'2 pip centro sobre 3D (H35 ad5)','FOUNDER-H35/ad5','Hoy Mentra está','3X2',215,'normal',2.0,4.1,1.3,4.8,3.0),
 (3,'3 pip esquina sobre b-roll (H35 ad6)','FOUNDER-H35/ad6','solo','SILENCIO',520,'normal',2.95,4.85,2.3,5.5,3.9),
 (4,'4 b-roll CLARO (cuerpo)','FOUNDER-CUERPO-EVALUACION/ad1','Después de','UN MES',330,'fuerte',21.45,22.8,20.8,23.5,22.1),
 (5,'5 pantalla dividida (cuerpo)','FOUNDER-CUERPO-EVALUACION/ad1','a las','2 SEMANAS',1400,'fuerte',1.5,4.0,0.9,4.1,2.8),
 (6,'6 UN SOLO renglon (mismo cuadro que 1)','FOUNDER-H35/ad2','','TRES SEMANAS',1380,'fuerte',0.5,2.2,0.0,3.0,1.3),
]
os.makedirs(OUT+'MUESTRA-TEXTOS-H35',exist_ok=True)
os.makedirs(HERE+'/seg',exist_ok=True)
res=[]
for (i,rot,proj,l1,l2,cy,niv,t0,t1,s0,s1,tf) in S:
    av=FOUNDER+proj+'/edit/av_nosubs.mp4'
    over,L,info=capa(l1,l2,cy,niv)
    over.save(f'{HERE}/capa{i}.png')
    base=frame(av,tf)
    # contraste en 3 cuadros de la ventana (peor caso)
    cs=[]
    for tt in (t0+0.1,(t0+t1)/2,t1-0.1):
        cs.append(contraste(frame(av,tt),over,L))
    peor=min(c[0] for c in cs)
    comp=Image.alpha_composite(base.convert('RGBA'),over).convert('RGB')
    comp.save(f'{OUT}MUESTRA-TEXTOS-H35/{i}.png')
    comp.save(f'{HERE}/p{i}.png')
    info.update(i=i,rot=rot,contraste_p90_ring_peor=peor,contr=cs,niv=niv)
    res.append(info); print(json.dumps(info,ensure_ascii=False))
    # --- video: segmento con sub antes/despues, sin sub durante el texto
    ad=proj.split('/')[-1]; pr=proj.split('/')[0]
    edit=FOUNDER+proj+'/edit/'
    key=f'{pr}_{ad}'
    if not os.path.exists(f'{HERE}/{key}.ass'):
        shutil.copy(edit+'master.ass',f'{HERE}/{key}.ass')
        shutil.copytree(edit+'fonts',f'{HERE}/f_{key}',dirs_exist_ok=True)
    fc=(f"[0:v]split[a][b];[a]ass={key}.ass:fontsdir=f_{key}[A];"
        f"[b][1:v]overlay=0:0[B];[A][B]overlay=enable='between(t,{t0},{t1})'[v]")
    seg=f'seg/s{i}.mp4'
    cmd=['ffmpeg','-y','-v','error','-i',av,'-i',f'capa{i}.png','-filter_complex',fc,'-map','[v]','-map','0:a:0',
         '-ss',str(s0),'-t',str(round(s1-s0,3)),'-r','30','-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p',
         '-c:a','aac','-b:a','160k','-ar','48000','-ac','2',seg]
    r=subprocess.run(cmd,cwd=HERE,capture_output=True,text=True)
    if r.returncode: print('ERR',i,r.stderr[-600:])
json.dump(res,open(HERE+'/res.json','w'),ensure_ascii=False,indent=1)
# concat
open(HERE+'/lista.txt','w').write(''.join(f"file 'seg/s{k}.mp4'\n" for k in range(1,7)))
r=subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','lista.txt','-c','copy',OUT+'MUESTRA-TEXTOS-H35.mp4'],cwd=HERE,capture_output=True,text=True)
print('concat',r.returncode,r.stderr[-300:])
# hoja de contacto
cw=360; ch=640; lab=34
sheet=Image.new('RGB',(3*cw,2*(ch+lab)),(20,20,20))
dr=ImageDraw.Draw(sheet); fl=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',15)
for k,(i,rot,*_) in enumerate(S):
    im=Image.open(f'{HERE}/p{i}.png').resize((cw,ch),Image.LANCZOS)
    x=(k%3)*cw; y=(k//3)*(ch+lab)
    sheet.paste(im,(x,y)); dr.text((x+6,y+ch+8),rot,font=fl,fill=(255,255,255))
sheet.save(OUT+'MUESTRA-TEXTOS-H35.png')
