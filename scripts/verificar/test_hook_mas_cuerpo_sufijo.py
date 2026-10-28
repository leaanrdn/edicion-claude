"""test_hook_mas_cuerpo_sufijo.py -- el envoltorio hook_mas_cuerpo_sufijo.py corre el fin de voz del CUERPO al fin del archivo
(b_fin = db) y no toca los limites del hook. Sin ffmpeg: se reemplaza `_orig_voz_limites`. ~1 s.

    python scripts/verificar/test_hook_mas_cuerpo_sufijo.py
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "componer"))
import hook_mas_cuerpo_sufijo as W  # noqa: E402

n = 0


def chk(cond, msg):
    global n
    n += 1
    if not cond:
        print(f"FALLA {n}: {msg}")
        sys.exit(1)


# 1) --cuerpo en la linea de comandos (con espacio y con "=")
chk(W.cuerpo_de_argv(["P", "ad1", "--cuerpo", "C:/x/cuerpo.mp4", "--musica", "m"]) == "C:/x/cuerpo.mp4", "--cuerpo X")
chk(W.cuerpo_de_argv(["P", "--cuerpo=C:/x/c.mp4"]) == "C:/x/c.mp4", "--cuerpo=X")
chk(W.cuerpo_de_argv(["P", "ad1"]) is None, "sin --cuerpo")

# 2) el cuerpo: b1 sube a d - 0.25 (=> b_fin = min(d, b1 + 0.25) = d); el hook queda igual
W._orig_voz_limites = lambda p, d: (0.10, 39.43)
W._CUERPOS.clear()
W._CUERPOS.add(Path("C:/x/cuerpo.mp4").resolve())
W.HMC.CUERPO_VOZ = None
d = 45.467
b0, b1 = W.voz_limites_con_sufijo("C:/x/cuerpo.mp4", d)
chk(b0 == 0.10, "b0 intacto")
chk(min(d, b1 + W.COLA) >= d - 1e-9, f"b_fin llega al fin del archivo (b1={b1})")
b0h, b1h = W.voz_limites_con_sufijo("C:/x/hook/final_sinmusica.mp4", 5.0)
chk((b0h, b1h) == (0.10, 39.43), "el hook no se toca")

# 3) CUERPO_VOZ (final_sinmusica del cuerpo) tambien cuenta como "del cuerpo"
W.HMC.CUERPO_VOZ = Path("C:/x/cuerpo/edit/final_sinmusica.mp4")
b0v, b1v = W.voz_limites_con_sufijo(W.HMC.CUERPO_VOZ, d)
chk(min(d, b1v + W.COLA) >= d - 1e-9, "CUERPO_VOZ tambien llega al fin")

# 4) si la voz ya llega al fin (cuerpo sin sufijo), no se achica nunca
W._orig_voz_limites = lambda p, d_: (0.0, d_ - 0.02)
b0x, b1x = W.voz_limites_con_sufijo("C:/x/cuerpo.mp4", d)
chk(b1x == d - 0.02, "no achica el fin de voz de un cuerpo sin sufijo")

print(f"OK {n} casos")
