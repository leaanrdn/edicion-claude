# -*- coding: utf-8 -*-
# Regenera R61/_ESTADO.md: por cada folder adN -> pieza mapeada, nº de clips, y si ya está editada
# (existe FINAL CLAUDE/R61-<PID>.mp4). Se corre cada vez que entra contenido nuevo.
import os, glob, json, datetime
R61=r"C:/Users/user/Downloads/R61"
FIN=r"C:/Users/user/Downloads/FINAL CLAUDE"
# mapa folder -> (PID, avatar, cuerpo, estilo karaoke). DÍA confirmado; NOCHE se completa al llegar.
MAPA={
 "ad1":("MA-1","AU10","AU10","amarillo"),  "ad2":("MA-2","AU4","AU4","naranja"),
 "ad3":("MA-3","AU7","AU7","naranja"),      "ad4":("MA-4","AU5","AU5","amarillo"),
 "ad5":("MA-5","AU1","AU1","naranja"),      "ad6":("MA-6","A8fono","A8fono","amarillo"),
 "ad7":("MA-7","AU2","AU2","naranja"),
}
# permite override/agregado desde R61/_mapa.json (para la noche u otros ajustes)
mp=os.path.join(R61,"_mapa.json")
if os.path.exists(mp):
    try: MAPA.update({k:tuple(v) for k,v in json.load(open(mp,encoding="utf-8")).items()})
    except Exception: pass

rows=[]; total_gen=total_ed=0
for d in sorted(os.listdir(R61)):
    dd=os.path.join(R61,d)
    if not os.path.isdir(dd): continue
    clips=glob.glob(dd+"/*.mp4")
    if not clips: continue
    pid,av,cu,est = MAPA.get(d, ("?","?","?","?"))
    edited = os.path.exists(f"{FIN}/R61-{pid}.mp4") if pid!="?" else False
    total_gen+=1; total_ed+= 1 if edited else 0
    rows.append((d,pid,av,est,len(clips),edited))

lines=[f"# R61 — ESTADO DE EDICIÓN  ({datetime.datetime.now():%Y-%m-%d %H:%M})",""]
lines.append("| folder | pieza | avatar | karaoke | clips | editada |")
lines.append("|---|---|---|---|---|---|")
for d,pid,av,est,nc,ed in rows:
    lines.append(f"| {d} | {pid} | {av} | {est} | {nc} | {'✅' if ed else '⏳ FALTA'} |")
lines.append("")
lines.append(f"**Generadas: {total_gen} · Editadas: {total_ed} · Pendientes: {total_gen-total_ed}**")
falt=[pid for d,pid,av,est,nc,ed in rows if not ed]
if falt: lines.append(f"⏳ A editar: {', '.join(falt)}")
open(os.path.join(R61,"_ESTADO.md"),"w",encoding="utf-8").write("\n".join(lines))
print("\n".join(lines))
