"""Perfil vertical de los pixeles de relleno del subtitulo quemado en un instante (para ver si hay TILDES).

Uso: python scripts/rehook/perfil_sub.py <video> <t> <y0> <y1> [--color #RRGGBB]
Imprime, por fila, cuantos pixeles estan cerca del color de relleno. Un cluster aislado sobre la altura de
mayuscula = tilde/acento en el texto quemado.
"""
import subprocess
import sys

import cv2
import numpy as np

v, t, y0, y1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
col = sys.argv[sys.argv.index("--color") + 1] if "--color" in sys.argv else "#EEBE11"
rgb = [int(col[i:i + 2], 16) for i in (1, 3, 5)]
bgr = np.array(rgb[::-1], np.float32)
p = subprocess.run(["ffmpeg", "-v", "error", "-ss", t, "-i", v, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                   capture_output=True)
img = cv2.imdecode(np.frombuffer(p.stdout, np.uint8), cv2.IMREAD_COLOR)
roi = img[y0:y1].astype(np.float32)
m = (np.linalg.norm(roi - bgr, axis=2) < 70)
for i, r in enumerate(m.sum(1)):
    print(y0 + i, int(r), "#" * min(60, int(r) // 4))
