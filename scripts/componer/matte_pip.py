"""matte_pip.py — máscara de la PERSONA (rembg) para un PIP de alguien que NO está en croma.

Nació con R64-c3 (réplica de `tinn5`): la doctora 3D habla delante de una farmacia y en la
referencia va recortada, sin fondo, abajo-izquierda sobre el b-roll. Sin croma no hay key: se
matea cuadro por cuadro con rembg y `marco_pip.py` la aplica con `alphamerge`.

    python scripts/componer/matte_pip.py <carpeta edit/>

Lee la sección `matte` de `<edit>/compose.json`:
  matte : {src, crop:[x,y,w,h], modelo, escala}
          src    — el video a matear (default video_concat.mp4, la salida del build)
          crop   — la región que después va al PIP (la máscara sale de ESE recorte)
          modelo — rembg (default u2net_human_seg: 0,17 s/frame a media res; isnet es 3× más lento)
          escala — se matea a esta fracción del crop y la máscara se re-escala (default 0.5)
Escribe `<edit>/_compose/matte.mp4` (gris, mismo fps y MISMA cantidad de cuadros que `src`, así el
cuadro i de la máscara es el cuadro i del video). Se cachea: si existe y es más nueva que `src`, no
se rehace (`--rehacer` la fuerza).
"""
import json, subprocess, sys, time
from pathlib import Path
import numpy as np
from PIL import Image
from rembg import remove, new_session

EDIT = Path(sys.argv[1]).resolve()
C = json.load(open(EDIT / "compose.json", encoding="utf-8"))
M = C["matte"]
SRC = EDIT / M.get("src", "video_concat.mp4")
x, y, w, h = M["crop"]
esc = M.get("escala", 0.5)
mw, mh = int(w * esc) // 2 * 2, int(h * esc) // 2 * 2
OUT = EDIT / "_compose" / "matte.mp4"; OUT.parent.mkdir(exist_ok=True)
if OUT.exists() and OUT.stat().st_mtime > SRC.stat().st_mtime and "--rehacer" not in sys.argv:
    sys.exit(f"matte al día: {OUT}")

fps = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                      "-of", "csv=p=0", str(SRC)], capture_output=True, text=True).stdout.strip().rstrip(",")
sess = new_session(M.get("modelo", "u2net_human_seg"))
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(SRC), "-vf", f"crop={w}:{h}:{x}:{y},scale={mw}:{mh}",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{mw}x{mh}",
                        "-r", fps, "-i", "-", "-vf", f"scale={w}:{h}:flags=bicubic", "-c:v", "libx264", "-crf", "12",
                        "-pix_fmt", "yuv420p", str(OUT)], stdin=subprocess.PIPE)
n, t0, fb = 0, time.time(), mw * mh * 3
while True:
    buf = dec.stdout.read(fb)
    if len(buf) < fb: break
    im = Image.frombuffer("RGB", (mw, mh), buf)
    a = remove(im, session=sess, only_mask=True)
    enc.stdin.write(np.asarray(a.convert("L"), np.uint8).tobytes()); n += 1
    if n % 300 == 0: print(f"  {n} cuadros · {(time.time()-t0)/n:.2f} s/cuadro", flush=True)
enc.stdin.close(); enc.wait(); dec.wait()
print(f"OK -> {OUT}  ({n} cuadros, {time.time()-t0:.0f} s)")
