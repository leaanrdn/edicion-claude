# -*- coding: utf-8 -*-
"""Replica el metodo que ya uso una sesion previa ("measure_box.py ad hoc, pixel-diff del bbox
de color por frame"): en vez de clasificar color absoluto, resta frame(n) - frame(n-1) dentro de
un ROI chico alrededor de la linea de subtitulo. Lo que cambia mucho de un frame al otro (aparte
del ruido de fondo) es la caja/borde que crece. Da bbox de la caja por frame, sin depender de
adivinar un color fijo.

    python kbold_diff_frame_by_frame.py <video.mp4> --roi x0 x1 y0 y1 --t0 14.5 --t1 15.1 [--thr 25]
"""
import sys, cv2, numpy as np

def main():
    path = sys.argv[1]
    i = sys.argv.index("--roi")
    rx0, rx1, ry0, ry1 = map(int, sys.argv[i+1:i+5])
    t0 = float(sys.argv[sys.argv.index("--t0")+1])
    t1 = float(sys.argv[sys.argv.index("--t1")+1])
    thr = int(sys.argv[sys.argv.index("--thr")+1]) if "--thr" in sys.argv else 25

    cap = cv2.VideoCapture(path)
    fps = cap.get(cv2.CAP_PROP_FPS)
    f0 = int(round(t0*fps)); f1 = int(round(t1*fps))
    cap.set(cv2.CAP_PROP_POS_FRAMES, max(0,f0-1))

    prev = None
    print(f"# ROI x[{rx0}:{rx1}] y[{ry0}:{ry1}] thr={thr} fps={fps}")
    print("frame\tt\tdiff_area\tx0\tx1\ty0\ty1\twidth\theight\tcx\tcy")
    for f in range(f0-1, f1+1):
        ok, frame = cap.read()
        if not ok:
            break
        roi = cv2.cvtColor(frame[ry0:ry1, rx0:rx1], cv2.COLOR_BGR2GRAY).astype(np.int16)
        if prev is not None and f >= f0:
            d = np.abs(roi - prev)
            mask = d > thr
            n = int(mask.sum())
            if n > 20:
                ys, xs = np.where(mask)
                x0,x1,y0,y1 = int(xs.min()),int(xs.max()),int(ys.min()),int(ys.max())
                cx,cy = (x0+x1)/2, (y0+y1)/2
                print(f"{f}\t{f/fps:.4f}\t{n}\t{x0}\t{x1}\t{y0}\t{y1}\t{x1-x0}\t{y1-y0}\t{cx:.1f}\t{cy:.1f}")
            else:
                print(f"{f}\t{f/fps:.4f}\t{n}\t-\t-\t-\t-\t-\t-\t-\t-")
        prev = roi
    cap.release()

if __name__ == "__main__":
    main()
