"""g4_face.py <video> <t> [<t>...] : ancho/centro de cara (Haar) en 1080 de ancho."""
import sys, subprocess, numpy as np, cv2
v = sys.argv[1]
c = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
for t in sys.argv[2:]:
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', t, '-i', v, '-frames:v', '1', '-vf', 'scale=1080:1920', '-f', 'image2pipe',
                        '-vcodec', 'png', '-'], capture_output=True)
    im = cv2.imdecode(np.frombuffer(p.stdout, np.uint8), 1)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    fs = c.detectMultiScale(g, 1.1, 5, minSize=(120, 120))
    fs = sorted(fs, key=lambda r: -r[2])[:1]
    print(t, [tuple(int(x) for x in r) for r in fs])
