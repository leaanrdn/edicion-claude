# -*- coding: utf-8 -*-
"""test_venc_reintento.py — `venc.nvenc_ok()` reintenta la prueba de NVENC antes de caer a libx264 y AVISA si cae (24-10, E).

    python scripts/verificar/test_venc_reintento.py [--skill <carpeta edicion-aroll>]

Sin GPU ni ffmpeg: reemplaza `_prueba_nvenc` por una que falla N veces. Default de --skill: `$EDICION_AROLL` o la copia
`_skill_copia/edicion-aroll` del repo.
"""
import argparse
import contextlib
import importlib.util
import io
import os
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


def cargar(skill):
    spec = importlib.util.spec_from_file_location("venc_prueba", Path(skill) / "venc.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.NVENC_PAUSA_S = 0
    return m


def caso(skill, fallas, esperado_ok, esperado_aviso, no_nvenc=False):
    m = cargar(skill)
    llamadas = []

    def falsa():
        llamadas.append(1)
        return len(llamadas) > fallas
    m._prueba_nvenc = falsa
    viejo = os.environ.pop("EDICION_NO_NVENC", None)
    if no_nvenc:
        os.environ["EDICION_NO_NVENC"] = "1"
    err = io.StringIO()
    try:
        with contextlib.redirect_stderr(err):
            ok = m.nvenc_ok()
            ok2 = m.nvenc_ok()                       # caché: no vuelve a probar
            args = m.venc(18)
    finally:
        os.environ.pop("EDICION_NO_NVENC", None)
        if viejo is not None:
            os.environ["EDICION_NO_NVENC"] = viejo
    n = len(llamadas)
    aviso = "NVENC no disponible" in err.getvalue()
    codec = args[args.index("-c:v") + 1]
    bien = (ok == esperado_ok and ok2 == ok and aviso == esperado_aviso
            and codec == ("h264_nvenc" if esperado_ok else "libx264"))
    return bien, f"fallas={fallas} no_nvenc={no_nvenc}: ok={ok} pruebas={n} aviso={aviso} codec={codec}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skill", default=os.environ.get("EDICION_AROLL") or str(RAIZ / "_skill_copia" / "edicion-aroll"))
    a = ap.parse_args()
    casos = [
        (0, True, False, False),     # anda a la 1.ª
        (2, True, False, False),     # falla 2, anda a la 3.ª: antes caía a libx264 mudo
        (3, False, True, False),     # falla las 3: libx264 CON aviso
        (0, False, False, True),     # EDICION_NO_NVENC=1: libx264 sin probar ni avisar
    ]
    fallos = 0
    for fallas, ok, aviso, no_nvenc in casos:
        bien, txt = caso(a.skill, fallas, ok, aviso, no_nvenc)
        print(("PASA  " if bien else "FALLA ") + txt)
        fallos += not bien
    print(f"{len(casos) - fallos}/{len(casos)} PASA")
    sys.exit(1 if fallos else 0)


if __name__ == "__main__":
    main()
