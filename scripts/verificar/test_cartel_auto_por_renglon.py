# -*- coding: utf-8 -*-
"""test_cartel_auto_por_renglon.py — 28-10 (H66 #71): `cartel_auto.py` (modo texto_pantalla) ya NO escribe `--ancho-pct 0 --fs`:
el cartel sale por el TAMAÑO POR RENGLÓN de texto_pantalla (default) y cartel_auto mide la caja con ESE tamaño (`info_cartel`,
renglones incluidos) para buscar la posición. Sin rembg ni OCR: se simulan `personas`, `subtitulo` y `ocr`; el PNG de verificación
sí sale del CLI real de texto_pantalla. Uso: python scripts/verificar/test_cartel_auto_por_renglon.py   (exit 0 = pasa)"""
import contextlib
import io
import json
import shutil
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "componer"))
sys.path.insert(0, str(EDIC))
import cartel_auto as CA  # noqa: E402
import texto_pantalla as TP  # noqa: E402

fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


CA.personas = lambda base, d0, d1, paso, sin_caja: [(d0, [(380, 700, 700, 1300)])]     # cabeza+cuello en el medio
CA.subtitulo = lambda *a, **k: (None, "sin subs (test)")
CA.ocr = lambda spec: {"pngs": [[{"txt": "X", "h": 0.05, "sc": 0.9}]]} if spec.get("pngs") else {}
CA.referencia = lambda *a, **k: None


def correr(texto, opts, aplicar=False):
    T = Path(tempfile.mkdtemp(prefix="test_cartel_auto_"))
    try:
        (T / "ad1" / "edit").mkdir(parents=True)
        (T / "ad1" / "edit" / "av_nosubs.mp4").write_bytes(b"x")       # sólo tiene que existir (personas está simulado)
        (T / "_edicion.json").write_text(json.dumps({"ad1": {"cartel": [{"texto": texto, "opts": opts}]}}), encoding="utf-8")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = CA.main([str(T), "ad1"] + (["--aplicar"] if aplicar else []))
        ed = json.loads((T / "_edicion.json").read_text(encoding="utf-8"))
        return rc, out.getvalue(), ed["ad1"]["cartel"][0]
    finally:
        shutil.rmtree(T, ignore_errors=True)


for texto, estilo in (("6 ACTIVOS MÁS", "sombra"), ("Pero sí lo frena", "sombra"), ("TAPA EL ZUMBIDO PERO NO LO BAJA", "negra")):
    rc, out, cart = correr(texto, f"--estilo {estilo} --desde 0 --hasta 3", aplicar=True)
    o = cart["opts"]
    ttf = TP.FONTS / TP.FUENTE_ESTILO[estilo] if estilo in TP.FUENTE_ESTILO else TP.FONTS / "Poppins" / "Poppins-Bold.ttf"
    inf = TP.info_cartel(texto, ttf, mayusculas=estilo in TP.MAYUSCULAS, con_fondo=TP.ESTILOS[estilo][0] is not None)
    chk(f"«{texto}»: rc 0", rc == 0, out[-500:])
    chk(f"«{texto}»: opts SIN --fs ni --ancho-pct", "--fs" not in o and "--ancho-pct" not in o, o)
    chk(f"«{texto}»: opts con --y y --tapar-cabeza", "--y " in o and "--tapar-cabeza" in o, o)
    chk(f"«{texto}»: mide con el fs del tamaño por renglón ({inf['fs']})", f"fs {inf['fs']} " in out, out[-500:])
    chk(f"«{texto}»: el texto de la config no se reescribe", cart["texto"] == texto, cart["texto"])

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
