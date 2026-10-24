"""g5_cam.py video t_ref t1 t2 ...: escala/desplazamiento de camara (ORB sobre el fondo, mascara = sin la franja de texto ni la ventana) de cada t contra t_ref.
Uso: python g5_cam.py ref.mp4 10.8 11.0 11.4 12.9 13.3  [--mask x0,y0,x1,y1 en fraccion: zona a EXCLUIR, varias separadas por ;]"""
import sys, numpy as np, cv2
v = sys.argv[1]
ts = [float(a) for a in sys.argv[2:] if not a.startswith('--')]
excl = []
for a in sys.argv[2:]:
    if a.startswith('--mask'):
        for z in a.split('=')[1].split(';'):
            excl.append([float(q) for q in z.split(',')])
cap = cv2.VideoCapture(v)
vf = cap.get(cv2.CAP_PROP_FPS)


def fr(t):
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * vf)))
    return cap.read()[1]


orb = cv2.ORB_create(2000)
g0 = cv2.cvtColor(fr(ts[0]), cv2.COLOR_BGR2GRAY)
H, W = g0.shape
mask = np.full((H, W), 255, np.uint8)
for x0, y0, x1, y1 in excl:
    mask[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)] = 0
k0, d0 = orb.detectAndCompute(g0, mask)
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
for t in ts[1:]:
    g = cv2.cvtColor(fr(t), cv2.COLOR_BGR2GRAY)
    k, d = orb.detectAndCompute(g, mask)
    if d is None or d0 is None:
        print(t, 'sin puntos'); continue
    m = bf.match(d0, d)
    if len(m) < 8:
        print(t, 'pocos', len(m)); continue
    a = np.float32([k0[x.queryIdx].pt for x in m]); b = np.float32([k[x.trainIdx].pt for x in m])
    M, inl = cv2.estimateAffinePartial2D(a, b, ransacReprojThreshold=3)
    if M is None:
        print(t, 'sin modelo'); continue
    s = float(np.hypot(M[0, 0], M[1, 0]))
    print('%.2f  escala %.3f  dx %.1f dy %.1f (px de %dx%d)  inliers %d/%d' % (t, s, M[0, 2], M[1, 2], W, H, int(inl.sum()), len(m)))
