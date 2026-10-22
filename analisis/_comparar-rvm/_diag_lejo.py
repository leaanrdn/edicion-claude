"""Diagnóstico LEJO F4: zona x630-804 y375-600 (video 1080x1920). Alfa por cuadro en la zona, viejo vs rápido, y RVM puro."""
import subprocess, sys
import numpy as np

R = r"C:\Users\user\Downloads\EdicionClaude\analisis\_comparar-rvm\LEJO-F4"
x0, x1, y0, y1 = 630 // 3, 804 // 3, 375 // 3, 600 // 3


def leer(p, fmt="gray", ch=1):
    cmd = ["ffmpeg", "-v", "error", "-i", p, "-vf", "scale=360:640", "-f", "rawvideo", "-pix_fmt", fmt, "-"]
    b = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, 640, 360, ch) if ch > 1 else np.frombuffer(b, np.uint8).reshape(-1, 640, 360)


v = leer(R + r"\tramo_alfa.mp4")
r = leer(R + r"\rapido\tramo_alfa.mp4")
rv = leer(R + r"\tramo_rvm_alfa.mp4") if __import__("os").path.exists(R + r"\tramo_rvm_alfa.mp4") else None
img = leer(R + r"\tramo.mp4", "rgb24", 3)
n = min(len(v), len(r))
print("cuadros", n)
for nombre, a in (("viejo", v), ("rapido", r)) + ((("rvm", rv),) if rv is not None else ()):
    z = a[:n, y0:y1, x0:x1] > 127
    por = z.mean(axis=(1, 2)) * 100
    print(nombre, "alfa>127 en zona % por cuadro (cada 15):", [round(float(p), 1) for p in por[::15]])
# imagen en la zona: cambia?
zi = img[:n, y0:y1, x0:x1].astype(np.float32)
d = np.abs(zi - zi[0]).mean(axis=(1, 2, 3))
print("imagen: dif media vs cuadro 0 (cada 15):", [round(float(p), 1) for p in d[::15]])
# diferencia viejo vs rapido en la zona
dd = ((v[:n, y0:y1, x0:x1] > 127) != (r[:n, y0:y1, x0:x1] > 127)).mean(axis=(1, 2)) * 100
print("viejo!=rapido % zona (cada 15):", [round(float(p), 1) for p in dd[::15]])
# alfa en cuadro 0 vs final: dónde
for nombre, a in (("viejo", v), ("rapido", r)):
    zz = (a[:n, y0:y1, x0:x1] > 127).astype(np.float32)
    print(nombre, "cuadro0 vs mediana: cuadro0=", round(float(zz[0].mean() * 100), 1), "mediana=", round(float(np.median(zz.mean(axis=(1, 2))) * 100), 1))
