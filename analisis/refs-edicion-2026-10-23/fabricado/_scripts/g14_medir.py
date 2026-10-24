"""G14: mide centrado del grupo de tarjetas y contraste del sub en el mp4 nuevo; guarda 2 recortes chicos."""
import sys, cv2, numpy as np
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from lote4 import CREMA, VERDE_APAG
B = 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/v08a_CARTEL-DETRAS/'


def lin(c):
    c = np.asarray(c, np.float32) / 255
    return np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def L(c):
    l = lin(c)
    return 0.2126 * l[0] + 0.7152 * l[1] + 0.0722 * l[2]


def wcag(a, b):
    la, lb = L(a), L(b)
    return (max(la, lb) + .05) / (min(la, lb) + .05)


def frame(p, i):
    cap = cv2.VideoCapture(p); cap.set(cv2.CAP_PROP_POS_FRAMES, i); ok, f = cap.read(); cap.release(); return f


new, old = frame(B + 'nuestro.mp4', 85), frame(B + 'nuestro_antes-g14.mp4', 85)
# tarjetas: pixeles que cambian respecto del mismo cuadro SIN tarjetas = cuadro 0 (u<0,86) ... se usa la banda y 1040-1320 y diferencia nuevo vs viejo
band = slice(1040, 1320)
d_new = np.abs(new[band].astype(int) - frame(B + 'nuestro.mp4', 20)[band].astype(int)).sum(2) > 40
cols = np.where(d_new.sum(0) > 40)[0]
print('tarjetas (dif vs cuadro 20): x', cols.min(), '-', cols.max(), 'centro', (cols.min() + cols.max()) / 2)
print('contraste sub: crema vs caja', round(wcag(CREMA, (31, 64, 50)), 2), '| apagado vs caja', round(wcag(VERDE_APAG, (31, 64, 50)), 2))
cv2.imwrite(B + '_g14_tarjetas.png', new[950:1560, 0:1080])
print('guardado recorte')
