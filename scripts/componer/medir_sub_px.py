"""medir_sub_px.py <final.mp4> <av_nosubs.mp4> <t> <y0> <y1> — cuenta px núcleo (>=235) y halo (<=70) del sub en una banda,
comparando el cuadro final con el a-roll sin subs (para declarar un falso positivo de qa_contraste_render 'sin texto medible')."""
import subprocess, sys
import numpy as np

fin, base, t, y0, y1 = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])


def frame(v):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", t, "-i", v, "-frames:v", "1", "-vf", "scale=1080:1920,format=gray",
                        "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(1920, 1080).astype(int)


a, b = frame(fin)[y0:y1], frame(base)[y0:y1]
diff = np.abs(a - b) > 40
print("px cambiados:", int(diff.sum()))
nuc = ((a >= 235) & diff).sum()
halo = ((a <= 70) & diff).sum()
print("nucleo>=235:", int(nuc), " halo<=70:", int(halo))
