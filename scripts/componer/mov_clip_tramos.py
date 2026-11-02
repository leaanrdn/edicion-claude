"""mov_clip_tramos.py <clip.mp4> [--paso 0.25] — movimiento medio (diferencia de cuadros) por tramo, para elegir el 'in' de un clip."""
import subprocess, sys
import numpy as np

clip = sys.argv[1]
paso = float(sys.argv[sys.argv.index("--paso") + 1]) if "--paso" in sys.argv else 0.25
w, h, fps = 90, 160, 12
r = subprocess.run(["ffmpeg", "-v", "error", "-i", clip, "-vf", f"fps={fps},scale={w}:{h},format=gray",
                    "-f", "rawvideo", "-"], capture_output=True).stdout
a = np.frombuffer(r, np.uint8).reshape(-1, h, w).astype(float)
d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))
n = max(1, int(round(paso * fps)))
print(f"{len(a)/fps:.2f} s")
for i in range(0, len(d), n):
    print(f"{i/fps:5.2f}  {d[i:i+n].mean():5.2f}")
