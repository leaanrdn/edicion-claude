import re,numpy as np
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
for f in ['ssim_src.txt','ssim_fc.txt']:
    v=[]
    for l in open(D+f):
        m=re.search(r'n:(\d+).*All:([0-9.]+)',l)
        if m: v.append((int(m.group(1)),float(m.group(2))))
    a=np.array([x[1] for x in v])
    print(f,'n',len(a),'mean %.4f min %.4f'%(a.mean(),a.min()))
    print(' frames <0.80:',[(n-1,round(s,3)) for n,s in v if s<0.80][:60])
    # endcard region body frames 1527+
    e=a[1527:]; print(' endcard frames mean %.4f min %.4f n %d'%(e.mean(),e.min(),len(e)))
    # every 3 frames last 6.2 s
    print(' tail ssim every 0.1s:',[round(float(a[i]),3) for i in range(len(a)-186,len(a),3)])
