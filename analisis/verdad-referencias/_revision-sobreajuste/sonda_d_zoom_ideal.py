"""Sonda D (revision de sobreajuste, CPU): zoom PERFECTO (afin exacto, sin codec) sobre stills de R68 -> movimiento_plano().
Aisla si el fallo foto-con-zoom->video viene del codec o de la medida (ECC a 90x160 + RES_ABS).
Uso: .venv-voz/Scripts/python.exe <este archivo> <png1> [<png2> ...]   (stills de 720x1280; los deja la sonda B en sint/)
Sin rutas dentro.
"""
import sys
from pathlib import Path

import cv2
import numpy as np

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
import eventos_video as ev  # noqa: E402


def clip(img, total, n=40, centro=(0.5, 0.5), desp=(0.0, 0.0)):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    g = cv2.resize(g, (ev.W, ev.H), interpolation=cv2.INTER_AREA)
    out = []
    for k in range(n):
        z = 1.0 + (total - 1.0) * k / (n - 1)
        cx, cy = centro[0] * ev.W + desp[0] * ev.W * k / (n - 1), centro[1] * ev.H + desp[1] * ev.H * k / (n - 1)
        M = np.array([[z, 0, cx - z * cx], [0, z, cy - z * cy]], np.float32)
        out.append(cv2.warpAffine(g, M, (ev.W, ev.H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT))
    return np.array(out, np.uint8)


def main(argv):
    for p in argv:
        img = cv2.imread(p)
        for total in (1.03, 1.06, 1.12, 1.2, 1.3, 1.6):
            u8 = clip(img, total)
            m = ev.movimiento_plano(u8, 30.0, 0.0, len(u8) / 30.0)
            print(Path(p).stem, f"zoom perfecto {total:.2f}x en 1,33 s ->", m["movimiento"], {k: m.get(k) for k in ("act_10fps", "dif_principio_fin", "residuo")}, flush=True)
        u8 = clip(img, 1.0, desp=(0.12, 0.0))
        # paneo puro (traslacion) con zoom 1.0: desplazamiento del centro de zoom no mueve nada; usar warp de traslacion
        g = cv2.resize(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), (ev.W, ev.H), interpolation=cv2.INTER_AREA)
        tr = []
        for k in range(40):
            M = np.array([[1, 0, 0.12 * ev.W * k / 39], [0, 1, 0]], np.float32)
            tr.append(cv2.warpAffine(g, M, (ev.W, ev.H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT))
        m = ev.movimiento_plano(np.array(tr, np.uint8), 30.0, 0.0, 40 / 30.0)
        print(Path(p).stem, "paneo perfecto 12 % ancho ->", m["movimiento"], {k: m.get(k) for k in ("act_10fps", "dif_principio_fin", "residuo")}, flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
