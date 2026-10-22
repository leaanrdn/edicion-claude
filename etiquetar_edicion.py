# -*- coding: utf-8 -*-
"""Etiqueta cada carpeta de EDICIÓN de video con _QUE-ES.md + índice maestro.
NO mueve ni borra: solo escribe _QUE-ES.md (inerte) y Downloads/_PROYECTOS-EDICION.md.
Reproducible: re-correr cuando cambie el estado."""
import os, re, json, glob, time
DL = r"C:/Users/user/Downloads"

SKIP_EXACT = {"EdicionClaude","BANCO CLIPS MENTRA LABS","STOCK IMAGES MENTRA","VIDEOS REFERENCIA",
              "comments","comentarios","_puente-frames","_frames-faltantes","analisis","models",
              "__pycache__","skills","SKILLS (TK,MEM,CNTX)","CLAUDE-APP-PACK","produccion skills",
              "mentra-doc-de-produccion","voces","voces_processed","locución-porteña"}
def skip(n):
    if n in SKIP_EXACT: return True
    if n.upper().endswith(" B-ROLL"): return True
    low = n.lower()
    return any(k in low for k in ["extension","turboflow","veo-","steam","shrine","esteroides","train",
        "landing","finanzas","app","node","icons","collector","builder","backup","_a-drive","_briefs",
        "whatsapp","drive-download","1782436","mla2753","combos","muestra","transicion","flossi","clario",
        "dht","colageno","higaplus","lumea","meo ","neurocare","oregano","oxilumea","pelú","splash",
        "vélia","xception","xx ","visionpure","oreg","mascot"])

# lo que SÉ con certeza (esta sesión + sistema)
KNOWN = {
 "FINAL CLAUDE": ("ENTREGABLES", "Videos finales de TODAS las tandas. ⛔ NO mover ni borrar: los job.json de cada proyecto apuntan acá y las cards/subs se re-queman sobre estos."),
 "Videos Lejo": ("RENOVADA ALEJO (nueva)", "Clips crudos hook+cuerpo de la renovada de Alejo — en transcripción/verificación de coherencia."),
 "R60-cuerpos": ("R61/R62/R63 (reuso)", "Cuerpos+CTA reusados (uno por avatar) que se concatenan tras cada hook. Fuente del modelo de reuso."),
 "cuerpo+cta AU12": ("R61/R62/R63 (reuso)", "10 clips crudos del cuerpo+CTA de AU12; compuesto → R60-cuerpos/AU12."),
 "bloques puente": ("R62/R63 (reuso)", "Bloques puente hook→cuerpo cuando el hook no llega al piso de 7,5 s."),
 "avatarssemana": ("R61/R62/R63 (reuso)", "Clips de avatar de la semana (posiciones AU8–AU12)."),
 "RENO 26-7 MIMOPET": ("MimoPet (otro cliente)", "Renovación MimoPet del 26/7."),
 "VINTTI": ("Vintti (otro cliente)", "Proyecto de edición de Vintti (G5/G6)."),
 "FOUNDER": ("Founder (otro formato)", "Piezas founder/EGC — no es croma, no se re-matea (halo en el borde)."),
}
for i in list(range(1,10))+[" 8"]:
    KNOWN[f"avatar{i}"] = ("R61/R62/R63 (reuso)", f"Clips del avatar {str(i).strip()} del reuso.")

DIAS_TXT = {"activo":"🟢 activo","reciente":"🟡 reciente","viejo":"⚪ viejo"}
def cat(age): return "activo" if age<=3 else ("reciente" if age<=20 else "viejo")

def newest(path):
    t=0
    for r,_,fs in os.walk(path):
        for f in fs:
            if f=="_QUE-ES.md": continue          # no contar la etiqueta que este script escribe
            try: t=max(t,os.path.getmtime(os.path.join(r,f)))
            except OSError: pass
    return t
def tanda_de(path,name):
    m=re.match(r"^([RH])(\d+)",name,re.I); guess=f"{m.group(1).upper()}{m.group(2)}" if m else None   # 16-10: H<NN> y R<NN>
    for j in glob.glob(os.path.join(path,"**","job.json"),recursive=True)[:3]:
        try:
            v=json.load(open(j,encoding="utf-8")).get("md","")
            mm=re.search(r"[RH]\d+(?:-[A-Z]+)?",v)
            if mm: return mm.group(0)
        except Exception: pass
    return guess

rows=[]
for n in sorted(os.listdir(DL)):
    p=os.path.join(DL,n)
    if not os.path.isdir(p) or skip(n): continue
    mp4=glob.glob(os.path.join(p,"**","*.mp4"),recursive=True)
    jobs=glob.glob(os.path.join(p,"**","job.json"),recursive=True)
    if not mp4 and not jobs: continue
    adn=[d for d in glob.glob(os.path.join(p,"ad*")) if os.path.isdir(d)]
    age=(time.time()-newest(p))/86400
    kn=KNOWN.get(n)
    tanda = kn[0] if kn else (tanda_de(p,n) or "identidad a confirmar")
    desc = kn[1] if kn else "Proyecto/scratch de edición — identidad inferida por nombre; confirmar mirando el contenido."
    rows.append(dict(n=n,mp4=len(mp4),job=len(jobs),adn=len(adn),tanda=tanda,age=age,desc=desc,cat=cat(age)))
    # escribir _QUE-ES.md (inerte, no rompe nada)
    body=(f"# {n} → **{tanda}**\n\n{desc}\n\n"
          f"- Contenido: {len(mp4)} clips .mp4 · {len(jobs)} job.json · {len(adn)} proyectos adN\n"
          f"- Última actividad: hace {age:.0f} días ({DIAS_TXT[cat(age)]})\n\n"
          f"> Proyecto de EDICIÓN. ⛔ No renombrar la carpeta ni los `adN`: los `job.json` guardan rutas\n"
          f"> absolutas. Guiones/papeleo de la tanda: `EdicionClaude/guiones/<R..>/` · índice de tandas:\n"
          f"> `guiones/_RENOVACIONES.md` · índice de proyectos: `Downloads/_PROYECTOS-EDICION.md`.\n")
    open(os.path.join(p,"_QUE-ES.md"),"w",encoding="utf-8").write(body)

rows.sort(key=lambda r:(r["age"],))
order={"activo":0,"reciente":1,"viejo":2}
L=["# PROYECTOS DE EDICIÓN — índice","",
   "> Generado por `EdicionClaude/etiquetar_edicion.py` (re-correr cuando cambie el estado). Cada carpeta tiene su `_QUE-ES.md`.",
   "> ⛔ NO se mueven ni renombran (los `job.json` guardan rutas absolutas). Los clips y videos viven",
   "> en `Downloads/`; el papeleo en `EdicionClaude/guiones/`.",""]
for c in ("activo","reciente","viejo"):
    L+=[f"## {DIAS_TXT[c]}","","| Carpeta | Tanda / qué es | mp4 | job | adN | últ. |","|---|---|---:|---:|---:|---:|"]
    for r in [x for x in rows if x["cat"]==c]:
        L.append(f"| `{r['n']}` | {r['tanda']} | {r['mp4']} | {r['job']} | {r['adn']} | {r['age']:.0f}d |")
    L.append("")
open(os.path.join(DL,"_PROYECTOS-EDICION.md"),"w",encoding="utf-8").write("\n".join(L))
print(f"_QUE-ES.md escritos: {len(rows)}")
print(f"índice: Downloads/_PROYECTOS-EDICION.md")
print("activos:",sum(1 for r in rows if r['cat']=='activo'),
      "· recientes:",sum(1 for r in rows if r['cat']=='reciente'),
      "· viejos:",sum(1 for r in rows if r['cat']=='viejo'))
