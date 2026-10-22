# -*- coding: utf-8 -*-
# Estado de edición GENÉRICO por tanda de reuso. Reemplaza estado_r61.py (que era R61-only).
# uso: python estado_tanda.py R61   (o R62, R63…)  -> regenera Downloads/R<NN>/_ESTADO.md
# Lee Downloads/R<NN>/_mapa.json  (folder -> [PID, avatar, cuerpo, karaoke]) y marca editada si
# existe FINAL CLAUDE/R<NN>-<PID>.mp4.
import os, glob, json, datetime, sys
DL=r"C:/Users/user/Downloads"; FIN=DL+"/FINAL CLAUDE"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
import tanda_nombre as TN  # (16-10) H29 nuevo / R61 viejo
def estado(tanda):
    base=str(TN.dl_dir(tanda)); tanda=TN.canon(tanda)   # FINAL CLAUDE/<canon>-<pieza>.mp4
    if not os.path.isdir(base): return None
    mp=os.path.join(base,"_mapa.json")
    MAPA=json.load(open(mp,encoding="utf-8")) if os.path.exists(mp) else {}
    rows=[]; gen=ed=0
    for d in sorted(os.listdir(base)):
        dd=os.path.join(base,d)
        if not os.path.isdir(dd): continue
        clips=glob.glob(dd+"/*.mp4")
        if not clips: continue
        pid,av,cu,est=(MAPA.get(d,["?","?","?","?"])+["?"]*4)[:4]
        edited=os.path.exists(f"{FIN}/{tanda}-{pid}.mp4") if pid!="?" else False
        gen+=1; ed+=1 if edited else 0
        rows.append((d,pid,av,est,len(clips),edited))
    L=[f"# {tanda} — ESTADO DE EDICIÓN  ({datetime.datetime.now():%Y-%m-%d %H:%M})",""]
    L+=["| folder | pieza | avatar | karaoke | clips | editada |","|---|---|---|---|---|---|"]
    for d,pid,av,est,nc,e in rows:
        L.append(f"| {d} | {pid} | {av} | {est} | {nc} | {'OK' if e else 'FALTA'} |")
    L+=["",f"**Generadas: {gen} · Editadas: {ed} · Pendientes: {gen-ed}**"]
    falt=[pid for d,pid,av,est,nc,e in rows if not e]
    if falt: L.append("A editar: "+", ".join(falt))
    txt="\n".join(L)
    open(os.path.join(base,"_ESTADO.md"),"w",encoding="utf-8").write(txt)
    return txt
if __name__=="__main__":
    for t in (sys.argv[1:] or ["R61"]):
        r=estado(t)
        print(r if r else f"{t}: no existe"); print()
