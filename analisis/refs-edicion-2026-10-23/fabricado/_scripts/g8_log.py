"""G8: LOG cuadro a cuadro MEDIDO de nuestro.mp4 (30 fps): cuando entra/sale cada «NO», la pildora y cada palabra del sub (pixeles, no el script)."""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prof_lib import read_frames
from g8_x3 import POS, ink_w, ink_h, FAB, S0
V = FAB + 'v01b_REPETIDA-X3/nuestro.mp4'
prev = {}
ev = []
for n, fr in enumerate(read_frames(V, 0, 5.3)):
    st = {}
    wh = fr.min(2) > 250
    for k, (x0, y0) in enumerate(POS):
        st['NO%d' % (k + 1)] = wh[y0:y0 + ink_h, x0:x0 + ink_w].mean() > 0.12      # la tinta blanca llena ~ 30 % de la caja
    reg = fr[1366 - 50:1366 + 50, 400:700].astype(int)
    st['PILDORA'] = bool(((abs(reg[..., 0] - 44) < 10) & (abs(reg[..., 1] - 41) < 10) & (abs(reg[..., 2] - 170) < 12)).mean() > 0.2)
    s = wh[1250 - 45:1250 + 45, 150:930]
    st['SUB'] = int(s.sum()) > 150
    cols = np.nonzero(s.any(0))[0]
    st['SUBx'] = (int(cols.min() + 150), int(cols.max() + 150)) if st['SUB'] and len(cols) else None
    for k, v in st.items():
        if prev.get(k) != v and k != 'SUBx':
            ev.append('cuadro %3d (t_crudo %.3f): %s %s %s' % (n, S0 + n / 30, k, 'ENTRA' if v else 'SALE', st['SUBx'] if k == 'SUB' and v else ''))
    # el sub cambia de palabra sin apagarse: detecta cambio de ancho
    if st['SUB'] and prev.get('SUB') and st['SUBx'] != prev.get('SUBx'):
        ev.append('cuadro %3d (t_crudo %.3f): SUB cambia de palabra x=%s' % (n, S0 + n / 30, st['SUBx']))
    prev = st
print('\n'.join(ev))
