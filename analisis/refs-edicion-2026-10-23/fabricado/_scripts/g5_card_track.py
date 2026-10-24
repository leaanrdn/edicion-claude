"""g5_card_track.py: sigue la ventana (reel) de la ref v13 cuadro a cuadro a 30 fps con matchTemplate multiescala.
Plantilla = ventana en estado pleno (11.60). Salida: t, escala, cx, cy (en 1080x1920), score."""
import sys, numpy as np, cv2
S = 'C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/0e53d610-dc9a-49f9-95d9-cc99186653d0/scratchpad/refs/v13.mp4'
cap = cv2.VideoCapture(S)
vf = cap.get(cv2.CAP_PROP_FPS)


def fr(t):
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * vf)))
    ok, f = cap.read()
    return f


ref = fr(11.60)
# ventana estado pleno: x 70..200 de 270 => en 720: 187..533 ; y (570-480)=.. se mide: recortamos el centro del reel (sin textos)
H, W = ref.shape[:2]
x0, x1, y0, y1 = int(.27 * W), int(.74 * W), int(.17 * H), int(.50 * H)
tpl = cv2.cvtColor(ref[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY)
cx0, cy0 = (x0 + x1) / 2 / W * 1080, (y0 + y1) / 2 / H * 1920
print('plantilla', x0, x1, y0, y1, 'centro1080', round(cx0), round(cy0))
for i in range(0, 40):
    t = 11.00 + i / 30
    g = cv2.cvtColor(fr(t), cv2.COLOR_BGR2GRAY)
    best = (-1, 1, 0, 0)
    for s in np.arange(0.6, 1.5, 0.04):
        tp = cv2.resize(tpl, None, fx=s, fy=s)
        if tp.shape[0] >= g.shape[0] or tp.shape[1] >= g.shape[1]:
            continue
        r = cv2.matchTemplate(g, tp, cv2.TM_CCOEFF_NORMED)
        _, mx, _, loc = cv2.minMaxLoc(r)
        if mx > best[0]:
            best = (mx, s, loc[0] + tp.shape[1] / 2, loc[1] + tp.shape[0] / 2)
    print('%.2f  esc %.2f  c=(%4d,%4d)  score %.2f' % (t, best[1], best[2] / W * 1080, best[3] / H * 1920, best[0]))
