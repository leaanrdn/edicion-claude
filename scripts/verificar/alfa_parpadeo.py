"""alfa_parpadeo.py — gate: ¿algún elemento ENTRA o SALE del recorte? (Leandro 30-09: «lo que no quiero es que
la mesa, y cualquier otro elemento aparte en cualquier otro video, entre y salga a cada rato»).

    python scripts/verificar/alfa_parpadeo.py <video_fuente> <alfa.mp4> [--desde N]

Principio: la ALFA CAMBIA donde la IMAGEN NO CAMBIÓ. Si la mano se mueve cambian las dos (legítimo); si la
mesa entra al recorte, la mesa sigue igual y sólo cambia la alfa → incoherencia. Dos medidas:
  A · IDA Y VUELTA — la alfa cruza (histéresis <64 / >192, un borde de pelo en 127 no cuenta) y el color del
      píxel es el MISMO que en su cruce anterior. Zona con ≥10 idas y vueltas y >0,03 % del cuadro → ROJO.
  B · SE METE / SE VA — contra el cuadro 0: la alfa distinta de la del inicio con la imagen IGUAL a la del
      inicio, en ≥15 % de los cuadros (R68 gotero: la mesa entró en el cuadro ~60 y se quedó). >0,3 % → ROJO.
Zonas con bbox en coordenadas del video. Sin frames: todo en texto. `--desde` = el mismo de matte_matanyone.
"""
import subprocess
import sys

import numpy as np
from scipy import ndimage

A = [x for x in sys.argv[1:] if not x.startswith("--")]
SRC, ALFA = A[0], A[1]
DESDE = int(sys.argv[sys.argv.index("--desde") + 1]) if "--desde" in sys.argv else 0
o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                    "-of", "csv=p=0", ALFA], capture_output=True, text=True).stdout.strip().split(",")
W, H = int(o[0]), int(o[1])
s = 360 / min(W, H)
w, h = int(W * s) // 2 * 2, int(H * s) // 2 * 2


def lector(src, fmt, ch, desde=0):
    vf = (f"select=gte(n\\,{desde}),setpts=N/FRAME_RATE/TB," if desde else "") + f"scale={w}:{h}:flags=area"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf", vf, "-vsync", "0", "-f", "rawvideo",
                          "-pix_fmt", fmt, "-"], stdout=subprocess.PIPE)
    fb = w * h * ch
    while True:
        b = p.stdout.read(fb)
        if len(b) < fb:
            break
        yield np.frombuffer(b, np.uint8).reshape((h, w, ch) if ch > 1 else (h, w))


ida = np.zeros((h, w), np.int32)
meta = np.zeros((h, w), np.int32)
est = im0 = est0 = ref = None
n = 0
for im, al in zip(lector(SRC, "rgb24", 3, DESDE), lector(ALFA, "gray", 1)):
    im = ndimage.uniform_filter(im.astype(np.float32), size=(5, 5, 1))
    if est is None:
        est = al > 127
        im0, est0, ref = im, est.copy(), im.copy()
    else:
        nuevo = np.where(al > 192, True, np.where(al < 64, False, est))
        cambia = nuevo ^ est
        # A: el píxel cambia de estado con el MISMO color que tenía en su último cambio (la mesa que entra y sale
        # es siempre la mesa). ⛔ 30-09: antes se comparaba con el cuadro ANTERIOR y el borde de un founder que se
        # mueve despacio (LEJO F8) daba ~95 «idas y vueltas» falsas en el torso
        ida += cambia & (np.abs(im - ref).max(axis=2) < 6)
        ref[cambia] = im[cambia]
        meta += (nuevo ^ est0) & (np.abs(im - im0).max(axis=2) < 8)
        est = nuevo
    n += 1


GROSOR_MIN = 3  # px a 360: una MANCHA con cuerpo (mesa, techo) sí; una LÍNEA sobre el contorno (pelo) no


def zonas(mask, peso):
    base = ndimage.binary_opening(mask, iterations=1)
    grosor = ndimage.distance_transform_edt(ndimage.binary_closing(base, iterations=2))
    mask = ndimage.binary_dilation(base, iterations=2)
    lab, _ = ndimage.label(mask)
    z = []
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        m = lab[sl] == i
        z.append((m.sum() / (w * h) * 100, int(peso[sl][m].max()),
                  f"x{int(sl[1].start / s)}-{int(sl[1].stop / s)} y{int(sl[0].start / s)}-{int(sl[0].stop / s)}",
                  float(grosor[sl][m].max())))
    return sorted(z, reverse=True)


# A: sólo manchas con GROSOR. ⛔ 30-09 (LEJO F8): el borde del pelo titilando daba 92 «idas y vueltas» en una
# franja fina sobre el contorno de la cabeza; Leandro lo vio «decente» — el defecto real era el techo pegado
za = [z for z in zonas(ida >= 10, ida) if z[0] > 0.03 and z[3] >= GROSOR_MIN]
zb = [z for z in zonas(meta >= 0.15 * n, meta) if z[0] > 0.05]
print(f"{n} cuadros (medido a {w}x{h})")
for pct, mx, bb, gr in za[:6]:
    print(f"  A ida y vuelta  {bb}: {pct:.2f} % del cuadro · {mx} idas y vueltas · grosor {gr:.0f} px")
for pct, mx, bb, gr in zb[:6]:
    print(f"  B se mete/se va {bb}: {pct:.2f} % del cuadro · distinto del inicio en {mx} cuadros ({100 * mx / n:.0f} %)")
rojo = za or [z for z in zb if z[0] > 0.3]
print("!! PARPADEO: un elemento entra o sale del recorte con la imagen quieta" if rojo
      else "OK: nada entra ni sale del recorte")
sys.exit(1 if rojo else 0)
