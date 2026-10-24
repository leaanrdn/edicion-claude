import sys
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from prof_lib import *
AL = DL + '_PRUEBA-SISTEMA-22-10/ad4/edit/_compose/video_concat_alfa.mp4'
rows = []
for i, m in enumerate(read_frames(AL, 0, 8.1, gray=True)):
    b = m > 128
    ys = np.where(b.sum(axis=1) > 6)[0]
    top = int(ys.min())
    # ancho de la cabeza a top+40, top+150, top+300 ; x centro de cabeza
    def span(y):
        xs = np.where(b[y])[0]
        return (int(xs.min()), int(xs.max())) if len(xs) else None
    if i % 15 == 0:
        print(i / 30, 'top', top, 'sp+60', span(top + 60), 'sp+250', span(top + 250), 'sp+500', span(min(top + 500, H - 1)), 'sp+800', span(min(top + 800, H - 1)))
