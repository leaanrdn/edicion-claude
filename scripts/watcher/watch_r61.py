# -*- coding: utf-8 -*-
# Vigila R61: sale (exit 0) apenas aparece un mp4 NUEVO y ESTABLE (tamaño quieto). Al salir, re-invoca
# la sesión -> se regenera _ESTADO.md y se edita la(s) pieza(s) nueva(s), y se re-arma el watcher.
import time, os, glob
R61=r"C:/Users/user/Downloads/R61"
def snap(): return {f:os.path.getsize(f) for f in glob.glob(R61+"/**/*.mp4",recursive=True)}
prev=snap()
POLL=20
while True:
    time.sleep(POLL)
    cur=snap()
    new=[f for f in cur if f not in prev and cur[f]>0]
    if new:
        time.sleep(10); cur2=snap()                     # confirmar estabilidad
        stable=[f for f in new if cur2.get(f)==cur.get(f)]
        if stable:
            for f in stable: print("NUEVO:", os.path.relpath(f,R61).replace("\\","/"))
            break
        prev=cur2; continue
    prev=cur
