import sys; sys.path.insert(0, '.')
from prof_lib import *
import numpy as np
A = 'C:/Users/user/Downloads/_PRUEBA-SISTEMA-22-10/ad4/edit/_compose/video_concat_alfa.mp4'
ms = [m for m in read_frames(A, 6.64, 1.2, gray=True)]
M = np.median(np.stack(ms), 0) > 128
top = np.where(M.sum(1) > 6)[0].min(); print('pelo', top)
for off in range(0, 720, 40):
    y = top + off; c = np.where(M[y])[0]
    print(off, y, (c.min(), c.max(), len(c)) if len(c) else None)
