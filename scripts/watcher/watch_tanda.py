# -*- coding: utf-8 -*-
# Vigila una o más tandas: sale (exit 0) apenas aparece un mp4 NUEVO y ESTABLE (tamaño quieto).
# Al salir, re-invoca la sesión -> regenerar _ESTADO.md, editar la(s) pieza(s) nueva(s), re-armar.
# uso: python watch_tanda.py R61 R62 R63   (default R61 R62 R63)
import time, os, glob, sys
DL=r"C:/Users/user/Downloads"
TANDAS=sys.argv[1:] or ["R61","R62","R63"]
DIRS=[os.path.join(DL,t) for t in TANDAS if os.path.isdir(os.path.join(DL,t))]
# ⛔ NO mirar lo que produce el PROPIO build (2026-09-22). El glob recursivo incluía
# `<pieza>/edit/segs/*.mp4` y `av_nosubs.mp4`, así que cada build despertaba al watcher con
# «NUEVO: …/edit/segs/v_02_0.mp4» y moría sin que hubiera llegado un solo clip del cliente.
# Se vigila SÓLO lo que sube Leandro: mp4 dentro de la carpeta de pieza, fuera de `edit/`.
IGNORAR=("/edit/","\\edit\\","/_slowbak/","/_ct/","/_FINAL/")
def snap():
    s={}
    for d in DIRS:
        for f in glob.glob(d+"/**/*.mp4",recursive=True):
            if any(x in f for x in IGNORAR): continue
            s[f]=os.path.getsize(f)
    return s
prev=snap(); POLL=20
while True:
    time.sleep(POLL)
    cur=snap()
    new=[f for f in cur if f not in prev and cur[f]>0]
    if new:
        time.sleep(10); cur2=snap()
        stable=[f for f in new if cur2.get(f)==cur.get(f)]
        if stable:
            for f in stable: print("NUEVO:", os.path.relpath(f,DL).replace("\\","/"))
            break
        prev=cur2; continue
    prev=cur
