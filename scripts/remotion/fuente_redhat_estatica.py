# -*- coding: utf-8 -*-
"""fuente_redhat_estatica.py — crea fonts/RedHatDisplay/static/RedHatDisplay-Bold.ttf (instancia estática wght 700 de la
variable de fonts-tools/gfonts) para que `subs.py` (job "font": "RedHatDisplay") la encuentre en el banco. Idempotente.
    python scripts/remotion/fuente_redhat_estatica.py
"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

RAIZ = Path(__file__).resolve().parents[2]
SRC = RAIZ / "fonts-tools" / "gfonts" / "Red_Hat_Display" / "RedHatDisplay_wght.ttf"
DST = RAIZ / "fonts" / "RedHatDisplay" / "static" / "RedHatDisplay-Bold.ttf"

if DST.exists():
    print("ya existe:", DST)
else:
    DST.parent.mkdir(parents=True, exist_ok=True)
    f = instantiateVariableFont(TTFont(SRC), {"wght": 700}, updateFontNames=False)
    f.save(DST)
    print("creada:", DST)
