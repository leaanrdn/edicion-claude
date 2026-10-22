"""sesion 5: ¿mas prompts de caja (el acierto de mayor conf. de cada ventana de V cuadros) mejoran el frasco en H4-D?
uso: python sam_multi.py <V> [thr]   (V=0 -> solo la caja de arranque, como el default)"""
import sys, os, time, tempfile, shutil
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
sys.path.insert(0, CR + r"\_verdad")
import capa_objeto as co
from pathlib import Path
from yolo_tramo import aciertos
from sam_caja import evaluar_h4d

V = int(sys.argv[1])
R = pickle.load(open(os.path.join(CACHE, "yolo_yolov8s_crop640.pkl"), "rb"))
ac = aciertos(R, "H4D", rvm_alfa("H4D"), 0.25, 3)
ent, sal = ac[0][0], ac[-1][0]
ini, fin = max(0, ent - 15), min(180, sal + 3 + 15)
b = max(ac[:4], key=lambda r: r[1])
prom = [(b[0], b[2])]
if V:
    for w in range(ent, sal + 1, V):
        c = [r for r in ac if w <= r[0] < w + V]
        if c:
            m = max(c, key=lambda r: r[1])
            if m[0] != b[0]:
                prom.append((m[0], m[2]))
print("prompts en cuadros:", [p[0] for p in prom], "tramo", ini, fin)
from scipy import ndimage
video = CLIPS["H4D"][0]
W, H, _ = mm.probe(video)
pw, ph = co.dims(W, H, 720)
tmp = Path(tempfile.mkdtemp(prefix="sam_multi_"))
try:
    n = co.cuadros_a_jpg(video, ini, fin, pw, ph, tmp)
    pred = co.predictor("cuda")
    T = np.zeros((n, ph, pw), bool)
    co.STATS.clear()
    with torch.inference_mode(), torch.autocast("cuda", dtype=torch.bfloat16):
        st = pred.init_state(video_path=str(tmp), offload_video_to_cpu=True)
        for k, caja in prom:
            pred.add_new_points_or_box(st, frame_idx=k - ini, obj_id=1, box=np.array(caja, np.float32))
        k0 = min(p[0] for p in prom) - ini
        co._propagar(pred, st, k0, T, 1)
        co._propagar_atras(pred, st, k0, T, k0)
    for i in range(n):
        if T[i].any():
            T[i] = ndimage.binary_fill_holes(T[i])
finally:
    shutil.rmtree(tmp, ignore_errors=True)
evaluar_h4d((T * 255).astype(np.uint8), ini, f"multi V={V}")
