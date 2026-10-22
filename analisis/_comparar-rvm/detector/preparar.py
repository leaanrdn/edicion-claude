"""Cachea alfa RVM y placa de fondo de los 6 clips (una vez)."""
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
for k in CLIPS:
    t = time.time(); a = rvm_alfa(k); t1 = time.time() - t
    t = time.time(); fo = fondo(k); print(k, a.shape, f"rvm {t1:.1f}s fondo {time.time()-t:.1f}s placa={'si' if fo is not None else 'None'}", flush=True)
