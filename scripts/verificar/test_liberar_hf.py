# -*- coding: utf-8 -*-
"""test_liberar_hf.py — `hf_sin_uso()` no ofrece borrar la caché HF de programas FUERA del repo (25-11).

24-11 19:3x `liberar_disco.py --aplicar temp hf-sin-uso` borró la caché HF de RVC (repo lj1995, en
C:/Users/user/code/RVC-WebUI): ningún .py del repo lo nombra, pero RVC no es del repo. Leandro 25-11: «recupera lo
posible». Copia la forma de test_liberar_protegidos.py. HOME falso en una carpeta temporal.
"""
import os
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
HOME = Path(tempfile.mkdtemp(prefix="test_hf_"))
os.environ["USERPROFILE"] = str(HOME)
os.environ["HOME"] = str(HOME)
sys.path.insert(0, str(EDIC / "scripts" / "sistema"))
import liberar_disco as L  # noqa: E402

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


hub = HOME / ".cache" / "huggingface" / "hub"
# los nombres se arman por partes: hf_sin_uso() lee todo .py de scripts/ (este test incluido) y un nombre literal
# acá contaría como «en uso» (el 1.er intento del test pasaba por eso, falso verde)
RVC = "models--lj1995--" + "VoiceConversion" + "WebUI"
HUERFANO = "models--alguien--" + "huerfano" + "-zz9"
for m in (RVC, HUERFANO):
    (hub / m).mkdir(parents=True)
    (hub / m / "x.bin").write_bytes(b"0" * 10)
nombres = [Path(p).name for p, _ in L.hf_sin_uso()]
chk("la caché de RVC NO se ofrece para borrar", RVC not in nombres, f"({nombres})")
chk("un modelo que nadie usa SÍ se ofrece", HUERFANO in nombres, f"({nombres})")
print("\n" + ("OK" if not fallas else f"{len(fallas)} FALLA(S)"))
sys.exit(1 if fallas else 0)
